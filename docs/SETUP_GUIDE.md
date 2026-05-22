# 📚 Complete Setup & Documentation Guide

> **All-in-one guide** for understanding and using Excalidraw GitHub Auto-Sync

---

## 📖 Documentation Files

This project includes comprehensive documentation to help you at every step:

| File | Purpose | Read When |
|------|---------|-----------|
| **QUICK_START.md** | Get running in 5 minutes | **Start here first!** |
| **README.md** | Full documentation & features | Want to understand everything |
| **FLOWCHART.excalidraw** | Visual diagram of the system | Visual learner |
| **README_AI_SETUP.md** | AI agent configuration details | Setting up conflict resolution |
| **installer.sh** | Automated setup checker | Before first run |
| **This file** | Ties it all together | Confused about where to go |

---

## 🎯 Your Path to Success

### 👶 I'm completely new to this
1. Read: **QUICK_START.md** (5 minutes)
2. Run: `bash installer.sh` (2 minutes)
3. Start: `python3 excalidraw_sync.py` (30 seconds)

### 🎓 I want to understand how it works
1. Read: **README.md** - Overview & System Architecture sections
2. Open: **FLOWCHART.excalidraw** - Visual reference
3. Review: **README_AI_SETUP.md** - AI agent details

### 🔧 I'm setting it up for my team
1. Read: **README.md** - Configuration section
2. Run: `bash installer.sh` - Check team's setup
3. Review: **.opencode/agents/git_conflict_resolver.md** - AI behavior
4. Share: **QUICK_START.md** with team

### 🐛 Something's not working
1. Run: `bash installer.sh` - Check dependencies
2. Check: **README.md** - Troubleshooting section
3. Review: **FLOWCHART.excalidraw** - Visual debugging

---

## 📁 File Organization Explained

### 📄 Core Documentation
```
README.md                    # Main reference - 18KB
                            # Topics: Overview, Features, Architecture,
                            #         Usage, Config, Troubleshooting

QUICK_START.md              # Getting started - 3KB
                            # Fast path to first run

README_AI_SETUP.md          # AI details - 5.5KB
                            # Model setup, strategies, recovery
```

### 🎨 Visual Flowchart
```
FLOWCHART.excalidraw        # Diagram - 54KB (JSON format)
                            # Shows: threads, push/pull sequences,
                            #        conflict resolution, AI strategies
                            #
                            # Open with: excalidraw.com or Excalidraw app
```

### 🛠️ Setup & Configuration
```
installer.sh                # Dependency checker - 11KB (executable)
                            # Verifies: Git, Python, OpenCode, Models

opencode.json               # AI agent config - 486B
                            # Defines: git_conflict_resolver agent

@prompt.md                  # AI prompt template - 2.3KB
                            # Sent to AI when conflicts occur

.opencode/agents/git_conflict_resolver.md
                            # Detailed agent instructions
                            # Specifies resolution strategies

.opencode/skills/git-conflict-resolver/SKILL.md
                            # Skill documentation
                            # Integration details
```

### 💻 Application Code
```
excalidraw_sync.py          # Main application - 478 lines
                            # Features: File watcher, Pusher/Puller threads,
                            #           Lock system, AI escalation,
                            #           Smart JSON merge
```

---

## 🚀 Getting Started: Three Levels

### Level 1: Just Start (5 minutes)
```bash
bash installer.sh           # Check dependencies
python3 excalidraw_sync.py  # Start syncing
```

**Result**: Your drawings sync to GitHub automatically!

### Level 2: Understand the System (20 minutes)
1. Read **QUICK_START.md**
2. Skim **README.md** - Overview, Features, How It Works
3. Open **FLOWCHART.excalidraw** in browser

**Result**: You understand what's happening under the hood

### Level 3: Full Mastery (45 minutes)
1. Read entire **README.md**
2. Study **FLOWCHART.excalidraw** in detail
3. Review **.opencode/agents/git_conflict_resolver.md**
4. Examine **excalidraw_sync.py** code comments
5. Tune **DEBOUNCE_SECONDS**, **PULL_INTERVAL**, etc.

**Result**: Expert understanding, ready to extend/customize

---

## 📊 The System at a Glance

```
┌─────────────────────────────────────────────────────────────┐
│  You Edit Drawing in Excalidraw                             │
└────────────────┬────────────────────────────────────────────┘
                 │
┌────────────────▼─────────────────┐
│  FILE WATCHER (Real-time)        │ ← Detects changes
└────────────────┬─────────────────┘
                 │
┌────────────────▼─────────────────┐
│  DEBOUNCE (180 seconds = 3 min)  │ ← Groups edits
└────────────────┬─────────────────┘
                 │
┌────────────────▼─────────────────────────────────────────────┐
│  PUSH SEQUENCE                                               │
│  1. Check remote (git fetch)                                │
│  2. Pull from remote (with smart merge)                     │
│  3. Acquire lock (block others)                             │
│  4. Commit changes                                          │
│  5. Push to GitHub                                          │
│  6. Release lock                                            │
└────────────────┬─────────────────────────────────────────────┘
                 │
                 ├─ ✅ SUCCESS
                 │
                 └─ ❌ CONFLICT DETECTED
                    │
                    ├─ Attempt 1: Auto-retry
                    ├─ Attempt 2: Auto-retry
                    └─ Attempt 3: 🤖 AI Agent
                       │
                       ├─ Try: git rebase
                       ├─ Try: git ff-only
                       └─ Try: git merge
                          │
                          └─ ✅ RESOLVED
```

---

## 🤖 AI Conflict Resolution Flow

```
Git operation fails with "divergent branches"
                ↓
Count failures:
- 1st failure → Auto-recovery (git reset --hard)
- 2nd failure → Final auto-recovery
- 3rd failure → Escalate to AI agent
                ↓
🤖 AI AGENT ACTIVATED
                ↓
Strategy 1: REBASE (preferred - linear history)
  └─ If fails → Strategy 2
                ↓
Strategy 2: FAST-FORWARD (safest - no merges)
  └─ If fails → Strategy 3
                ↓
Strategy 3: MERGE (fallback - creates merge commit)
  └─ If succeeds → ✅ Return to sync
                ↓
✅ Sync resumes from where it left off
```

---

## ⚙️ Configuration Points

| Setting | File | Default | Effect |
|---------|------|---------|--------|
| Debounce time | excalidraw_sync.py:35 | 180s | Wait time after last edit |
| Pull interval | excalidraw_sync.py:36 | 10s | Check remote frequency |
| Lock timeout | excalidraw_sync.py:37 | 60s | Stale lock detection |
| AI model | opencode.json | gemini-2.5-flash | Which model to use |

---

## 🔍 Reading the Flowchart

**FLOWCHART.excalidraw** contains:

### Section 1: Three Parallel Threads
```
FILE WATCHER     PUSHER          PULLER
(monitors)       (pushes)        (pulls)
   │               │               │
   └───────────────┴───────────────┘
    (all running simultaneously)
```

### Section 2: Push Sequence (Detailed)
Shows all 6 steps from checking remote to releasing lock

### Section 3: Pull Flow (With Conflicts)
Shows pull process and what happens on divergent branches

### Section 4: AI Conflict Resolver
Shows the 3 resolution strategies tried in order

---

## 💡 Key Concepts

### File Watcher
- Uses `watchdog` library (OS-level file monitoring)
- Detects changes in real-time (< 100ms)
- Example: You type in Excalidraw → Detected immediately

### Debounce
- Groups rapid edits together
- Default: 180 seconds (3 minutes)
- Why? Don't push after every keystroke
- Example: Type for 2 min → Wait 3 min → Push once

### Lock File System
- Prevents two users pushing simultaneously
- Stored as `lock.txt` in git repo
- Format: owner name + timestamp
- Automatic timeout: 60 seconds (stale lock recovery)

### Smart Merge
- Understands JSON structure (not line-by-line merge)
- Merges by element ID, not file lines
- Keeps higher version of conflicting elements
- Example: You draw square, teammate draws circle → Both kept

### AI Escalation
- After 2 failed automatic retries
- Calls OpenCode with Google Gemini
- 30-60 seconds to resolve
- Fully automatic - you don't need to do anything

---

## 🎓 Learning Path

### Day 1: Get It Running
- [ ] Read QUICK_START.md (5 min)
- [ ] Run installer.sh (2 min)
- [ ] Start python3 excalidraw_sync.py (30 sec)
- [ ] Edit file & watch sync happen (2 min)

### Day 2: Understand the System
- [ ] Read README.md - "Overview" and "How It Works" (10 min)
- [ ] Open FLOWCHART.excalidraw (5 min)
- [ ] Review the 3 threads concept (5 min)

### Day 3: Master the Details
- [ ] Read README.md - all sections (30 min)
- [ ] Study .opencode/agents/git_conflict_resolver.md (10 min)
- [ ] Review excalidraw_sync.py code (20 min)

### Day 4+: Customize
- [ ] Adjust DEBOUNCE_SECONDS for your workflow
- [ ] Change pull.rebase strategy preference
- [ ] Add custom git hooks if needed
- [ ] Monitor and optimize for your team

---

## 🔗 File Cross-References

### From README.md:
- See "How It Works" → Check FLOWCHART.excalidraw
- See "Configuration" → Edit values in excalidraw_sync.py
- See "Troubleshooting" → Run installer.sh to diagnose

### From QUICK_START.md:
- See "Flowchart" → Open FLOWCHART.excalidraw
- See "Full docs" → Read README.md
- See "Conflicts" → Review README_AI_SETUP.md

### From FLOWCHART.excalidraw:
- See "Push Sequence" → Read README.md - "Usage Guide"
- See "AI Strategies" → Read README_AI_SETUP.md - "Three Solutions"
- See "Thread Details" → Read README.md - "Architecture Deep Dive"

---

## ✅ Checklist: First-Time Setup

- [ ] Run `bash installer.sh`
- [ ] All checks passed?
  - [ ] If NO → Follow installer suggestions
  - [ ] If YES → Continue
- [ ] Run `python3 excalidraw_sync.py`
- [ ] Provide file path and username
- [ ] See "Sync is live!" message
- [ ] Open file in Excalidraw and edit something
- [ ] Wait 180 seconds or press 'p' for manual push
- [ ] See "Pushed successfully!" message
- [ ] Check GitHub repo - file is there! ✅

---

## 🎯 Common Tasks

### "I want to understand the conflict resolution"
1. Read: README.md - "Conflict Resolution" section
2. Read: README_AI_SETUP.md - "The Three Strategies"
3. View: FLOWCHART.excalidraw - AI section
4. Code: Review .opencode/agents/git_conflict_resolver.md

### "I want to make syncing faster"
1. Edit: excalidraw_sync.py line 35
2. Change: `DEBOUNCE_SECONDS = 60` (from 180)
3. Result: Files push every 1 minute instead of 3

### "I want to understand the architecture"
1. Read: README.md - "System Architecture" section
2. View: FLOWCHART.excalidraw - "Three Threads"
3. Code: Review threading.Thread calls in excalidraw_sync.py

### "Something's broken, help!"
1. Run: `bash installer.sh`
2. Check: Error messages from script
3. Read: README.md - "Troubleshooting" section
4. Try: Listed solutions

---

## 📞 Getting Help

| Question | Where to Find Answer |
|----------|---------------------|
| How do I start? | QUICK_START.md |
| How does it work? | README.md + FLOWCHART.excalidraw |
| What if it breaks? | README.md - Troubleshooting |
| How do I customize? | README.md - Configuration |
| What's the AI doing? | README_AI_SETUP.md |
| Setup issues? | Run installer.sh |
| Want code details? | Read excalidraw_sync.py |

---

## 🎉 You're Ready!

You now have:
- ✅ Complete documentation
- ✅ Visual flowchart
- ✅ Automated installer
- ✅ AI conflict resolution
- ✅ Production-ready sync system

**Start here**: `bash installer.sh`

**Then**: `python3 excalidraw_sync.py`

**Happy drawing and syncing! 🎨✨**

---

## 📚 Quick Reference

```bash
# Check dependencies
bash installer.sh

# Start syncing
python3 excalidraw_sync.py

# View full documentation
cat README.md

# View quick start
cat QUICK_START.md

# Open flowchart
open FLOWCHART.excalidraw  # macOS
# Or use: https://excalidraw.com and import FLOWCHART.excalidraw

# Check git status
git status
git log --oneline -5

# Configure sync timing
# Edit excalidraw_sync.py lines 35-38
nano excalidraw_sync.py
```

---

**Last Updated**: May 22, 2026
**System Version**: 1.0.0
**Status**: Production Ready ✅
