"""
Excalidraw GitHub Sync Tool
============================
Auto-syncs your .excalidraw file with a shared GitHub repo.
Features: file watcher, debounced push, lock file system, stale lock recovery.

Requirements:
    pip install watchdog gitpython

Usage:
    python excalidraw_sync.py
"""

import os
import sys
import time
import json
import glob
import argparse
import subprocess
import threading
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Try to import readline for tab-completion (Unix-only)
try:
    import readline
    readline.set_completer_delims(' \t\n;')
    readline.parse_and_bind("tab: complete")
except ImportError:
    readline = None

# Retry tracking
pull_retry_count = {}
push_retry_count = {}

# ─── CONFIG ───────────────────────────────────────────────────────────────────
DEBOUNCE_SECONDS = 180    # Wait 3 minutes after last change before pushing
PULL_INTERVAL    = 10     # Check remote for new commits every N seconds
LOCK_TIMEOUT     = 60     # Treat a lock as stale after N seconds
LOCK_FILE        = "lock.txt"
# ──────────────────────────────────────────────────────────────────────────────

pending_push     = False
last_change_time = 0
state_lock       = threading.Lock()   # protects the two vars above


# ─── INPUT HELPERS ────────────────────────────────────────────────────────────

def path_completer(text, state):
    """Tab-completion for file paths."""
    # Expand ~ to user home
    line = readline.get_line_buffer() if readline else text
    matches = glob.glob(os.path.expanduser(text) + '*')
    return matches[state] if state < len(matches) else None

def input_with_completion(prompt, completer=None):
    if readline and completer:
        old_completer = readline.get_completer()
        readline.set_completer(completer)
        try:
            return input(prompt)
        finally:
            readline.set_completer(old_completer)
    return input(prompt)


# ─── SMART MERGE ──────────────────────────────────────────────────────────────

def smart_merge(filepath, remote_content):
    """Merges local JSON with remote JSON content safely."""
    try:
        if not os.path.exists(filepath):
            with open(filepath, "w") as f:
                f.write(remote_content)
            return True

        with open(filepath, "r") as f:
            local_data = json.load(f)
        
        remote_data = json.loads(remote_content)
        
        # Create element maps by ID
        local_elements = {el["id"]: el for el in local_data.get("elements", [])}
        remote_elements = {el["id"]: el for el in remote_data.get("elements", [])}
        
        # Merge elements
        merged_ids = set(local_elements.keys()) | set(remote_elements.keys())
        final_elements = []
        
        for eid in merged_ids:
            if eid in local_elements and eid in remote_elements:
                # Keep the one with higher version
                if local_elements[eid].get("version", 0) >= remote_elements[eid].get("version", 0):
                    final_elements.append(local_elements[eid])
                else:
                    final_elements.append(remote_elements[eid])
            elif eid in local_elements:
                final_elements.append(local_elements[eid])
            else:
                final_elements.append(remote_elements[eid])
        
        local_data["elements"] = final_elements
        
        # Merge files dictionary
        if "files" not in local_data: local_data["files"] = {}
        local_data["files"].update(remote_data.get("files", {}))
        
        with open(filepath, "w") as f:
            json.dump(local_data, f, indent=2)
        
        print(f"  ✨ Smart merge completed for {os.path.basename(filepath)}")
        return True
    except Exception as e:
        print(f"  ❌ Smart merge failed: {e}")
        return False


# ─── GIT HELPERS ──────────────────────────────────────────────────────────────

def git(args, capture=True):
    # Ensure git commands are non-interactive
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_EDITOR"] = "true"
    return subprocess.run(
        ["git"] + args,
        capture_output=capture,
        text=True,
        cwd=os.getcwd(),
        env=env
    )

def get_current_branch():
    r = git(["branch", "--show-current"])
    return r.stdout.strip() or "main"

def get_repo_root():
    r = git(["rev-parse", "--show-toplevel"])
    return r.stdout.strip() if r.returncode == 0 else None

def commits_behind(branch):
    """How many commits is local behind origin?"""
    git(["fetch", "origin", branch])
    r = git(["rev-list", f"HEAD..origin/{branch}", "--count"])
    try:
        return int(r.stdout.strip())
    except ValueError:
        return 0

def pull(filepath=None):
    """Fetch and merge changes, using smart merge for the excalidraw file.
    Retries up to 2 times, then escalates to AI agent if divergent branch detected."""
    branch = get_current_branch()
    pull_key = f"pull_{branch}_{os.path.basename(filepath) if filepath else 'root'}"
    
    # Track retries
    if pull_key not in pull_retry_count:
        pull_retry_count[pull_key] = 0
    
    git(["fetch", "origin", branch])
    
    if filepath and os.path.exists(filepath):
        root = get_repo_root()
        rel_path = os.path.relpath(filepath, root) if root else os.path.basename(filepath)
        
        # 1. Try Smart Merge first
        r = git(["show", f"origin/{branch}:{rel_path}"])
        if r.returncode == 0:
            if smart_merge(filepath, r.stdout):
                git(["add", filepath])
                status = git(["status", "--porcelain", filepath])
                if status.stdout.strip():
                    git(["commit", "-m", f"🔄 Smart merge of {rel_path}"], capture=True)

    # 2. Rebase our work on top of origin
    r = git(["rebase", "--autostash", f"origin/{branch}"])
    if r.returncode == 0:
        print("  ✅ Sync successful")
        pull_retry_count[pull_key] = 0  # Reset on success
        return True
    else:
        # Check if this is a divergent branch error
        if "divergent branches" in r.stderr or "Need to specify how to reconcile" in r.stderr:
            print(f"  ⚠️  Divergent branch detected (attempt {pull_retry_count[pull_key] + 1}/2)")
            pull_retry_count[pull_key] += 1
            
            if pull_retry_count[pull_key] < 2:
                # Retry with abort and reset
                git(["rebase", "--abort"])
                time.sleep(2)
                git(["reset", "--hard", f"origin/{branch}"])
                print("  🔄 Retrying pull after reset...")
                return pull(filepath)  # Recursive retry
            else:
                # Escalate to AI agent
                print("  ⚠️  Pull failed twice with divergent branches, escalating to AI agent...")
                if trigger_ai_conflict_resolver():
                    print("  ✅ AI agent resolved the conflict, retrying pull...")
                    pull_retry_count[pull_key] = 0
                    return pull(filepath)
                else:
                    print("  ❌ AI agent could not resolve the conflict")
                    pull_retry_count[pull_key] = 0
                    return False
        else:
            # Standard rebase failure recovery
            git(["rebase", "--abort"])
            git(["reset", "--soft", f"origin/{branch}"])
            if filepath:
                git(["add", filepath])
                git(["commit", "-m", f"✏️  Synced state of {os.path.basename(filepath)}"])
            print("  ✅ Sync recovered and successful")
            pull_retry_count[pull_key] = 0
            return True


def trigger_ai_conflict_resolver():
    """Trigger OpenCode git conflict resolver agent."""
    try:
        print("\n  🤖 Calling OpenCode git_conflict_resolver agent...")
        result = subprocess.run(
            ["opencode", "run", "@prompt.md", "--agent", "git_conflict_resolver"],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode == 0:
            print("  ✅ AI agent completed successfully")
            return True
        else:
            print(f"  ⚠️  AI agent reported: {result.stderr[:200]}")
            return False
    except FileNotFoundError:
        print("  ⚠️  OpenCode not found. Install with: npm install -g opencode")
        return False
    except subprocess.TimeoutExpired:
        print("  ⚠️  AI agent timeout (5 min)")
        return False
    except Exception as e:
        print(f"  ⚠️  Error calling AI agent: {e}")
        return False


# ─── LOCK FILE HELPERS ────────────────────────────────────────────────────────

def read_remote_lock(branch):
    """Read lock.txt directly from remote without merging into local."""
    git(["fetch", "origin", branch])
    r = git(["show", f"origin/{branch}:{LOCK_FILE}"])
    return r.stdout.strip() if r.returncode == 0 else None

def parse_lock(content):
    owner, since = None, None
    if not content:
        return owner, since
    for line in content.splitlines():
        if line.startswith("owner:"):
            owner = line.split(":", 1)[1].strip()
        elif line.startswith("since:"):
            since = line.split(":", 1)[1].strip()
    return owner, since

def is_stale(since_str):
    try:
        since = datetime.strptime(since_str, "%Y-%m-%d %H:%M:%S")
        return (datetime.now() - since).total_seconds() > LOCK_TIMEOUT
    except Exception:
        return True   # unparseable → treat as stale

def write_lock_file(username):
    with open(LOCK_FILE, "w") as f:
        f.write(f"owner: {username}\n")
        f.write(f"since: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

def push_lock(username, branch):
    """Create and push lock.txt. Returns True on success."""
    write_lock_file(username)
    git(["add", LOCK_FILE])
    git(["commit", "-m", f"🔒 Lock by {username}"])
    r = git(["push", "origin", branch])
    return r.returncode == 0

def release_lock(username, branch):
    """Delete lock.txt and push. Always called in finally blocks."""
    if os.path.exists(LOCK_FILE):
        os.remove(LOCK_FILE)
    git(["add", LOCK_FILE])
    git(["commit", "-m", f"🔓 Unlock by {username}"])
    git(["push", "origin", branch])
    print("  🔓 Lock released")

def acquire_lock(username, branch):
    """
    Block until we successfully own the remote lock.
    Handles: no lock, stale lock, race condition.
    """
    while True:
        content = read_remote_lock(branch)
        owner, since = parse_lock(content)

        if owner is None:
            # No lock — try to grab it
            print("  🔒 No lock found, acquiring...")
            if not push_lock(username, branch):
                print("  ⚠️  Push failed, retrying in 3s...")
                time.sleep(3)
                continue

            # Race-condition check: wait 2s then re-read
            time.sleep(2)
            content2 = read_remote_lock(branch)
            owner2, _ = parse_lock(content2)
            if owner2 == username:
                print(f"  🔒 Lock acquired!")
                return
            else:
                print(f"  ⚠️  Race: {owner2} got it first. Waiting...")
                time.sleep(5)

        elif owner == username:
            print("  🔒 Already our lock")
            return

        elif is_stale(since):
            print(f"  ⏰ Stale lock from '{owner}' ({since}), taking over...")
            # Sync to remote state then retry
            git(["fetch", "origin", branch])
            git(["reset", "--hard", f"origin/{branch}"])
            # Loop again — lock.txt from remote is now gone locally so next
            # iteration will see owner=None and try to acquire

        else:
            print(f"  ⏳ Locked by '{owner}' since {since}. Waiting 5s...")
            time.sleep(5)


# ─── FILE WATCHER ─────────────────────────────────────────────────────────────

class ExcalidrawHandler(FileSystemEventHandler):
    def __init__(self, watched_path):
        self.watched_path = os.path.abspath(watched_path)

    def on_modified(self, event):
        global pending_push, last_change_time
        if os.path.abspath(event.src_path) == self.watched_path:
            with state_lock:
                pending_push     = True
                last_change_time = time.time()
            name = os.path.basename(self.watched_path)
            print(f"\n  📝 Change detected in {name} — debouncing {DEBOUNCE_SECONDS}s...")


# ─── PUSHER LOGIC ─────────────────────────────────────────────────────────────

def run_push_sequence(username, filepath):
    """Executes the full pull-lock-push-unlock sequence.
    Retries push up to 2 times, then escalates to AI agent if divergent branch detected."""
    filename = os.path.basename(filepath)
    branch = get_current_branch()
    push_key = f"push_{branch}_{filename}"
    
    # Track retries
    if push_key not in push_retry_count:
        push_retry_count[push_key] = 0
    
    print(f"\n🚀 Push sequence starting for '{filename}'...")

    # 1. Pull latest before doing anything
    print("  ⬇️  Checking for remote changes...")
    behind = commits_behind(branch)
    if behind > 0:
        print(f"  ⬇️  {behind} new commit(s), pulling first...")
        if not pull(filepath):
            print("  ❌ Sync failed — skipping push to avoid conflict")
            push_retry_count[push_key] = 0
            return False

    # 2. Acquire lock (blocks until we own it)
    acquire_lock(username, branch)

    try:
        # 3. Stage the .excalidraw file
        git(["add", filepath])
        status = git(["status", "--porcelain", filepath])
        if not status.stdout.strip():
            print("  ℹ️  Nothing new to commit")
            push_retry_count[push_key] = 0
            return True

        # 4. Commit
        ts = datetime.now().strftime("%H:%M:%S")
        git(["commit", "-m", f"✏️  {username} updated {filename} at {ts}"])

        # 5. Push with retry logic
        r = git(["push", "origin", branch])
        if r.returncode == 0:
            print(f"  ✅ Pushed successfully!")
            push_retry_count[push_key] = 0
            return True
        else:
            # Check if this is a divergent branch error
            if "divergent branches" in r.stderr or "Need to specify how to reconcile" in r.stderr:
                print(f"  ⚠️  Divergent branch detected on push (attempt {push_retry_count[push_key] + 1}/2)")
                push_retry_count[push_key] += 1
                
                if push_retry_count[push_key] < 2:
                    print("  🔄 Retrying push after git reset...")
                    git(["reset", "--hard", f"origin/{branch}"])
                    time.sleep(2)
                    push_retry_count[push_key] = 0
                    return run_push_sequence(username, filepath)  # Recursive retry
                else:
                    # Escalate to AI agent
                    print("  ⚠️  Push failed twice with divergent branches, escalating to AI agent...")
                    if trigger_ai_conflict_resolver():
                        print("  ✅ AI agent resolved the conflict, retrying push...")
                        push_retry_count[push_key] = 0
                        return run_push_sequence(username, filepath)
                    else:
                        print("  ❌ AI agent could not resolve the conflict")
                        push_retry_count[push_key] = 0
                        return False
            else:
                print(f"  ❌ Push failed: {r.stderr.strip()}")
                push_retry_count[push_key] = 0
                return False

    finally:
        # 6. ALWAYS release lock — even on error
        release_lock(username, branch)


def pusher_thread(username, filepath):
    global pending_push
    while True:
        time.sleep(1)
        with state_lock:
            ready = pending_push and (time.time() - last_change_time >= DEBOUNCE_SECONDS)
        if ready:
            with state_lock:
                pending_push = False
            run_push_sequence(username, filepath)


# ─── PULLER THREAD ────────────────────────────────────────────────────────────

def puller_thread(username, filepath):
    branch = get_current_branch()
    while True:
        time.sleep(PULL_INTERVAL)

        # Don't interrupt an imminent push
        with state_lock:
            push_soon = pending_push and (time.time() - last_change_time < DEBOUNCE_SECONDS + 3)
        if push_soon:
            continue

        # Respect active locks from others
        content = read_remote_lock(branch)
        owner, since = parse_lock(content)
        if owner and owner != username and not is_stale(since):
            print(f"\n  ⏳ '{owner}' is pushing — skipping pull")
            continue

        behind = commits_behind(branch)
        if behind > 0:
            print(f"\n  ⬇️  {behind} new commit(s) from remote, syncing...")
            pull(filepath)


# ─── MAIN ─────────────────────────────────────────────────────────────────────

def banner():
    print("\n" + "═" * 52)
    print("   🎨  Excalidraw GitHub Sync Tool")
    print("═" * 52)

def main():
    banner()

    if not get_repo_root():
        print("\n❌  Not inside a git repository!")
        print("    cd into your repo first, then run this script.")
        sys.exit(1)

    parser = argparse.ArgumentParser(description="Excalidraw GitHub Sync Tool")
    parser.add_argument("-f", "--file", help="Path to your .excalidraw file")
    parser.add_argument("-u", "--username", help="Your username for sync")
    args = parser.parse_args()

    # 1. Get Filepath
    filepath = args.file
    if not filepath:
        filepath = input_with_completion("\n📁  Path to your .excalidraw file: ", path_completer).strip()
    
    if not os.path.isfile(filepath):
        # Allow typing just the filename if it exists in current dir
        if os.path.isfile(os.path.join(os.getcwd(), filepath)):
            filepath = os.path.join(os.getcwd(), filepath)
        else:
            print(f"\n❌  File not found: {filepath}")
            sys.exit(1)

    # 2. Get Username
    username = args.username
    if not username:
        username = input("👤  Your username (e.g. alice):    ").strip()
    
    if not username:
        print("\n❌  Username cannot be empty.")
        sys.exit(1)

    abs_path = os.path.abspath(filepath)
    watch_dir = os.path.dirname(abs_path)

    print(f"\n  Watching : {abs_path}")
    print(f"  Username : {username}")
    print(f"  Debounce : {DEBOUNCE_SECONDS}s  |  Pull every : {PULL_INTERVAL}s")
    
    # 1. Startup Sync
    print("\n  ⬇️  Startup sync...")
    pull(abs_path)

    print("\n🟢  Sync is live! Edit your file and changes will auto-sync.")
    print("💡  Commands: [p] Push now | [exit] Save & Quit")

    # Start file watcher
    handler  = ExcalidrawHandler(abs_path)
    observer = Observer()
    observer.schedule(handler, path=watch_dir, recursive=False)
    observer.start()

    # Start background threads
    threading.Thread(target=pusher_thread, args=(username, abs_path), daemon=True).start()
    threading.Thread(target=puller_thread, args=(username, abs_path), daemon=True).start()

    try:
        while True:
            cmd = input(">> ").strip().lower()
            if cmd in ["p", "push"]:
                global pending_push, last_change_time
                with state_lock:
                    pending_push     = True
                    last_change_time = 0
                print("  🚀 Manual push triggered...")
            elif cmd == "exit":
                break
    except KeyboardInterrupt:
        pass
    finally:
        print("\n\n🛑  Stopping sync...")
        observer.stop()
        branch = get_current_branch()

        # Final push check
        status = git(["status", "--porcelain", abs_path])
        if status.stdout.strip():
            print("  📝 Final changes detected, pushing...")
            run_push_sequence(username, abs_path)
        else:
            # Check if we still own the lock and release it
            content = read_remote_lock(branch)
            owner, _ = parse_lock(content)
            if owner == username:
                print("  🔓 Releasing lock before exit...")
                release_lock(username, branch)

        print("👋  Bye!\n")

    observer.join()


if __name__ == "__main__":
    main()
