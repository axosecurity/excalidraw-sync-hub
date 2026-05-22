# 🎨 Excalidraw GitHub Auto-Sync with AI-Powered Conflict Resolution

> **Automatically sync your Excalidraw drawings to GitHub with intelligent conflict resolution powered by AI**

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [How It Works](#how-it-works)
- [System Architecture](#system-architecture)
- [Usage Guide](#usage-guide)
- [Conflict Resolution](#conflict-resolution)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Architecture Deep Dive](#architecture-deep-dive)

---

## 🎯 Overview

This project automatically syncs your Excalidraw drawings (`.excalidraw` files) to GitHub while handling complex git conflicts intelligently using AI. It's designed for teams and individuals who want real-time collaboration with automatic conflict resolution.

### The Problem It Solves

- 🔴 **Divergent branches**: When local and remote histories diverge, git fails
- 🔴 **Manual intervention**: Usually requires running git rebase/merge manually
- 🔴 **Data loss**: Wrong merge strategies can lose work
- 🔴 **Slow collaboration**: Conflicts block syncing

### The Solution

This tool **automatically detects conflicts and uses AI to resolve them intelligently**, trying the best strategy first and falling back gracefully.

---

## ✨ Features

### 🔄 Smart Auto-Sync
- **File Watcher**: Detects changes to your `.excalidraw` files in real-time
- **Debounced Pushes**: Waits 3 minutes after your last edit before pushing (configurable)
- **Background Puller**: Checks remote for new commits every 10 seconds
- **Smart Merge**: Intelligently merges JSON content by element ID, not by lines

### 🤖 AI-Powered Conflict Resolution
- **3-Level Retry System**: Tries 2 automatic fixes before calling AI
- **Intelligent Recovery**: Uses git reset and rebase between retries
- **AI Escalation**: Calls OpenCode with Google Gemini AI agent
- **Three Resolution Strategies**: Rebase → Fast-forward → Merge

### 🔒 Lock File System
- **Prevents Race Conditions**: Lock file ensures only one user pushes at a time
- **Automatic Timeout**: Stale locks expire after 60 seconds
- **Non-blocking**: Other users can pull while someone else has the lock

### 🛡️ Safety First
- **Pre-push Verification**: Always pulls before pushing
- **Atomic Operations**: Lock acquired before commit/push
- **Automatic Recovery**: Releases lock even on errors (finally block)
- **Status Reporting**: Clear console output at every step

---

## 🚀 Quick Start

### 1. Prerequisites
```bash
# Check/install dependencies
bash installer.sh

# Or do it manually:
pip install watchdog gitpython
npm install -g opencode
opencode models list | grep "gemini-2.5-flash"
```

### 2. Clone This Repository
```bash
git clone <this-repo>
cd self_hosted_exceldraw
```

### 3. Run the Sync
```bash
python3 excalidraw_sync.py

# You'll be asked for:
# - Path to your .excalidraw file
# - Your username (for tracking lock ownership)
```

### 4. Start Editing!
Open your `.excalidraw` file in Excalidraw, make edits, and changes automatically push to GitHub within 3 minutes (or instantly if you type 'p').

---

## 📦 Installation

### Option A: Automated (Recommended)
```bash
bash installer.sh
```

This script:
- ✅ Checks if OpenCode is installed
- ✅ Lists available models
- ✅ Verifies Gemini 2.5 Flash model is available
- ✅ Checks Python dependencies (watchdog, gitpython)
- ✅ Provides setup instructions if anything is missing

### Option B: Manual Installation

#### 1. Install OpenCode
```bash
npm install -g opencode

# Verify:
opencode --version
```

#### 2. Verify AI Model
```bash
# List available models
opencode models list

# Check for Gemini 2.5 Flash
opencode models list | grep "gemini-2.5-flash"
```

If not available, set up credentials:
```bash
# For Google Gemini:
export GOOGLE_API_KEY="your-api-key"

# Or configure via:
opencode config set provider.google.apiKey "your-api-key"
```

#### 3. Install Python Dependencies
```bash
pip3 install watchdog gitpython
```

#### 4. Verify Everything
```bash
python3 excalidraw_sync.py --help
```

---

## 🔍 How It Works: The Big Picture

### The Workflow

```
User Edits Excalidraw
        ↓
File Watcher Detects Change
        ↓
Debounce Timer Starts (3 min)
        ↓
More Edits? → Restart Timer
No More Edits? ↓
        ↓
Trigger Push Sequence
        ↓
├─→ Pull from Remote (Check for conflicts)
├─→ Acquire Lock (Wait for others)
├─→ Commit Changes
├─→ Push to GitHub
└─→ Release Lock (Let others push)
        ↓
Success or AI Escalation?
        ↓
Continue Syncing
```

### The Three Components

#### 1️⃣ **File Watcher** (Real-time Detection)
- Uses `watchdog` library
- Monitors `.excalidraw` file for changes
- Debounces rapid changes (groups edits together)
- Flags changes for the pusher thread

#### 2️⃣ **Pusher Thread** (Background Auto-Push)
- Runs continuously in background
- Waits for debounce timer
- Initiates push sequence when ready
- Can be manually triggered with 'p' command

#### 3️⃣ **Puller Thread** (Background Auto-Pull)
- Checks remote every 10 seconds
- Respects locks from other users
- Pulls new commits automatically
- Merges remote changes with smart merge logic

#### 4️⃣ **AI Conflict Resolver** (Smart Recovery)
- Triggered on repeated git failures
- Diagnoses divergent branches
- Applies best resolution strategy
- Verifies the fix before returning

---

## 🏗️ System Architecture

### Directory Structure
```
self_hosted_exceldraw/
├── README.md                                    # This file
├── README_AI_SETUP.md                          # AI setup details
├── FLOWCHART.excalidraw                        # Visual flowchart (see with Excalidraw)
├── installer.sh                                # Automated setup script
├── excalidraw_sync.py                          # Main sync script
├── teset.excalidraw                            # Example file
├── opencode.json                               # OpenCode config
├── @prompt.md                                  # AI agent prompt
└── .opencode/
    ├── agents/
    │   └── git_conflict_resolver.md            # AI agent instructions
    └── skills/
        └── git-conflict-resolver/
            └── SKILL.md                        # Skill documentation
```

### Configuration Files Explained

#### `opencode.json`
```json
{
  "$schema": "https://opencode.ai/config.json",
  "agent": {
    "git_conflict_resolver": {
      "model": "google/gemini-2.5-flash",
      "mode": "subagent",
      "description": "Resolves git divergent branch conflicts"
    }
  }
}
```
Defines the AI agent that will be used for conflict resolution.

#### `.opencode/agents/git_conflict_resolver.md`
Contains detailed instructions for how the AI should approach conflict resolution, including:
- Diagnosis steps
- Three resolution strategies
- Verification procedures

#### `@prompt.md`
The exact prompt sent to the AI agent when conflicts occur. Contains:
- Problem statement
- Current situation
- Task breakdown
- Success criteria

---

## 💻 Usage Guide

### Starting the Sync

```bash
python3 excalidraw_sync.py
```

**First Run Prompts:**
```
════════════════════════════════════════════════════
   🎨  Excalidraw GitHub Sync Tool
════════════════════════════════════════════════════

📁  Path to your .excalidraw file: my_drawing.excalidraw
👤  Your username (e.g. alice):    alice

  Watching : /Users/alice/project/my_drawing.excalidraw
  Username : alice
  Debounce : 180s  |  Pull every : 10s

🟢  Sync is live! Edit your file and changes will auto-sync.
    Press Ctrl+C to stop.
```

### Commands While Running

| Command | Effect |
|---------|--------|
| `p` or `push` | Trigger immediate push (don't wait for debounce) |
| `exit` | Save final changes and quit |
| `Ctrl+C` | Emergency stop (still performs final push) |

### Example Session

```bash
$ python3 excalidraw_sync.py
📁  Path to your .excalidraw file: drawing.excalidraw
👤  Your username (e.g. alice):    alice

🟢  Sync is live! Edit your file and changes will auto-sync.

# [You edit the file in Excalidraw...]

  📝 Change detected in drawing.excalidraw — debouncing 180s...
  
  # [Wait 3 minutes with no changes...]
  
🚀 Push sequence starting for 'drawing.excalidraw'...
  ⬇️  Checking for remote changes...
  ✅ Pushed successfully!

# [Continue editing, changes auto-sync every 3 minutes]

>> p
  🚀 Manual push triggered...
  [immediately pushes without waiting]

>> exit
  📝 Final changes detected, pushing...
  ✅ Pushed successfully!
👋  Bye!
```

---

## 🤖 Conflict Resolution

### When Does It Trigger?

The AI conflict resolver activates when:

1. Git pull fails with **"divergent branches"** error
2. Git push fails with **"divergent branches"** error
3. After **2 automatic retry attempts** have failed

### The Resolution Process

#### Stage 1: Initial Failure
```
User edits → Push triggered → Git pull fails
  ⚠️  Divergent branch detected (attempt 1/2)
```

#### Stage 2: Automatic Recovery (Attempt 1)
```
  🔄 Retrying pull after reset...
  [git reset --hard origin/main]
  [retry pull]
```

#### Stage 3: Second Attempt (Attempt 2)
```
  ⚠️  Divergent branch detected (attempt 2/2)
```

#### Stage 4: AI Escalation
```
  ⚠️  Pull failed twice, escalating to AI agent...
  🤖 Calling OpenCode git_conflict_resolver agent...
```

#### Stage 5: AI Resolution
The AI agent will:
1. **Diagnose** current git state
2. **Try Rebase** (prefers linear history)
3. If that fails, **Try Fast-forward only** (safest)
4. If that fails, **Try Merge** (creates merge commit)
5. **Verify** the fix works
6. **Return** to sync script

#### Stage 6: Resume Syncing
```
  ✅ AI agent completed successfully
  ✅ Conflict resolved, retrying pull...
  ✅ Sync successful
🚀 Push sequence starting...
```

### The Three AI Strategies

```
┌─────────────────────────────────────────┐
│      Strategy 1: REBASE (Preferred)     │
│                                         │
│  Command: git config pull.rebase true   │
│  Effect: Linear history, no merge commit│
│  Speed: Fast                            │
│  Use when: Personal/feature branches    │
│  Risk: May rewrite commits              │
└─────────────────────────────────────────┘
           ↓ (if fails)
┌─────────────────────────────────────────┐
│    Strategy 2: FAST-FORWARD (Safest)    │
│                                         │
│  Command: git config pull.ff only       │
│  Effect: Only allows clean merges       │
│  Speed: Instant or fails                │
│  Use when: Want maximum safety          │
│  Risk: Will fail if conflict exists     │
└─────────────────────────────────────────┘
           ↓ (if fails)
┌─────────────────────────────────────────┐
│       Strategy 3: MERGE (Fallback)      │
│                                         │
│  Command: git config pull.rebase false  │
│  Effect: Creates merge commit           │
│  Speed: Normal                          │
│  Use when: Need to preserve history     │
│  Risk: Creates extra commits            │
└─────────────────────────────────────────┘
```

---

## ⚙️ Configuration

### Adjustable Settings (in `excalidraw_sync.py`)

```python
# Line 35-38
DEBOUNCE_SECONDS = 180    # Wait 3 min after last change before pushing
PULL_INTERVAL    = 10     # Check remote every N seconds
LOCK_TIMEOUT     = 60     # Treat a lock as stale after N seconds
LOCK_FILE        = "lock.txt"
```

**Recommendations:**
- **Slower machines?** Increase `DEBOUNCE_SECONDS` to 300 (5 min)
- **Faster pushes?** Decrease to 60 (1 min)
- **Remote repo slow?** Increase `PULL_INTERVAL` to 30 seconds
- **Team of 5+ people?** Increase `LOCK_TIMEOUT` to 120 seconds

### Changing AI Model

Edit `opencode.json`:

```json
{
  "agent": {
    "git_conflict_resolver": {
      "model": "google/gemini-2.5-pro"  // Change here
    }
  }
}
```

Available models:
- `google/gemini-2.5-flash` (default, fastest)
- `google/gemini-2.5-pro` (more capable)
- `anthropic/claude-opus` (most powerful)
- Others in your OpenCode setup

---

## 🐛 Troubleshooting

### "OpenCode not found"
```bash
npm install -g opencode
```

### "Model not available"
```bash
# List all available models
opencode models list

# If Gemini not available, set up credentials:
export GOOGLE_API_KEY="your-key-from-https://aistudio.google.com"

# Test:
opencode models list | grep gemini-2.5-flash
```

### "watchdog not installed"
```bash
pip3 install watchdog gitpython
```

### "File not found" error
```bash
# Use absolute path:
python3 excalidraw_sync.py -f "/absolute/path/to/file.excalidraw"

# Or relative from repo root:
python3 excalidraw_sync.py -f "drawings/my_file.excalidraw"
```

### Sync seems stuck
```bash
# Check git status
git status

# Check for stale lock
git log --oneline -5

# Manually check if lock exists
git show origin/main:lock.txt
```

### Pull keeps failing with divergent branches
```bash
# Check what the AI agent did:
git log --oneline -5

# Check git config:
git config pull.rebase
git config pull.ff

# If AI didn't fix it, try manually:
git config pull.rebase true
git pull origin main
```

### "Sync failed - skipping push"
This happens when:
1. Pull failed due to conflicts
2. AI couldn't resolve it
3. Push was skipped to prevent data loss

**Solution:**
```bash
# Manually resolve:
git status
# Follow git's merge/rebase instructions
git add .
git commit -m "Resolved conflicts"
git push origin main
```

---

## 🏛️ Architecture Deep Dive

### Threading Model

```
Main Thread (User Input)
    ├─→ Gets file path and username
    ├─→ Starts file watcher
    ├─→ Spawns pusher thread (daemon)
    ├─→ Spawns puller thread (daemon)
    └─→ Waits for user commands

Pusher Thread (Background Auto-Push)
    ├─→ Waits for file change detection
    ├─→ Debounces (groups edits)
    ├─→ Calls run_push_sequence()
    │   ├─→ pull(filepath)
    │   ├─→ acquire_lock(username)
    │   ├─→ git commit
    │   ├─→ git push
    │   └─→ release_lock(username)
    └─→ Reports status to main thread

Puller Thread (Background Auto-Pull)
    ├─→ Checks every PULL_INTERVAL seconds
    ├─→ Respects locks from other users
    ├─→ Calls pull(filepath)
    │   ├─→ git fetch
    │   ├─→ Smart merge JSON
    │   ├─→ git rebase or AI escalation
    │   └─→ Retry logic
    └─→ Reports status to main thread
```

### Lock File System

```
Timeline of Lock Lifecycle:

User A starts    User B tries     2 seconds later   60+ seconds later
   ↓                 ↓                 ↓                  ↓
[Lock created]   [Lock exists]    [Lock exists]     [Lock stale]
                 [Wait 5s]        [Wait 5s]         [Take over]
                 [Retry]          [Retry]
```

**Lock file format:**
```
owner: alice
since: 2024-05-22 14:30:45
```

### Smart Merge Algorithm

```python
Local Elements:   {id1, id2, id3}
Remote Elements: {id2, id3, id4}
                      ↓
         Merged IDs = {id1, id2, id3, id4}
                      ↓
For each element:
  ├─→ Both have it? Use higher version
  ├─→ Only local? Keep local
  ├─→ Only remote? Add remote
  └─→ Conflict? Higher version wins
```

---

## 📊 Visual Flowchart

**See `FLOWCHART.excalidraw` for a detailed visual representation of the entire flow.**

Open it with: https://excalidraw.com or the Excalidraw app.

---

## 🔐 Security Notes

1. **Git Credentials**: Uses your local git credentials (SSH or HTTPS)
2. **Lock Files**: Stored in git repo, not sensitive
3. **AI Model Access**: Your edits sent to Google Gemini (read TOS)
4. **Lock Timeout**: Automatically recovers if someone crashes

---

## 📈 Performance

- **File Change Detection**: < 100ms (watchdog)
- **Debounce Wait**: 180s (configurable)
- **Remote Check**: Every 10s (configurable)
- **Lock Acquisition**: Usually < 1s
- **Push to GitHub**: 2-5s (depends on file size)
- **AI Resolution**: 30-60s (depends on model)

---

## 🤝 Contributing

Found a bug or want to improve? 
1. Check the flowchart (`FLOWCHART.excalidraw`)
2. Review the code with `opencode explore`
3. Test changes thoroughly
4. Submit a pull request

---

## 📄 License

This project is open source. Feel free to use and modify.

---

## 🆘 Getting Help

1. **Read the flowchart**: `FLOWCHART.excalidraw`
2. **Check the README_AI_SETUP.md** for AI setup details
3. **Run the installer**: `bash installer.sh`
4. **Check git status**: `git status` and `git log --oneline -5`
5. **Enable debug**: Look for ⚠️ and ❌ icons in output

---

## 🎓 Learn More

- **Excalidraw**: https://excalidraw.com
- **OpenCode**: https://opencode.ai
- **Git Rebase**: https://git-scm.com/book/en/v2/Git-Branching-Rebasing
- **Watchdog Docs**: https://watchdog.readthedocs.io

---

**Happy drawing and syncing! 🎨**
