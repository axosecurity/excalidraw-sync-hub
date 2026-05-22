# 🚀 Quick Start Guide

Welcome to **Excalidraw GitHub Auto-Sync with AI-Powered Conflict Resolution**!

This guide will get you up and running in 5 minutes.

---

## ✅ Step 1: Check Dependencies (2 minutes)

```bash
bash installer.sh
```

This script checks for:
- ✅ Git
- ✅ Python 3 & pip3
- ✅ watchdog & GitPython libraries
- ✅ OpenCode CLI
- ✅ Google Gemini AI model access

**If something is missing**, the installer will tell you exactly what to install.

---

## 📦 Step 2: Install Missing Dependencies (1 minute)

If the installer found missing items:

```bash
# Install Python libraries
pip3 install watchdog gitpython

# Install OpenCode (if needed)
npm install -g opencode

# Set up Google Gemini API key (if needed)
export GOOGLE_API_KEY="your-key-from-https://aistudio.google.com"
```

Re-run installer to verify:
```bash
bash installer.sh
```

---

## 🎨 Step 3: Start Using It! (2 minutes)

### Option A: Using Command Line Arguments
```bash
python3 excalidraw_sync.py -f your_drawing.excalidraw -u your_username
```

### Option B: Interactive (Recommended for First Time)
```bash
python3 excalidraw_sync.py
```

You'll be prompted for:
- **Path to your .excalidraw file**: `~/my-project/diagram.excalidraw`
- **Your username**: `alice` (for tracking lock ownership)

---

## 🔄 What Happens Next

```
You edit the file in Excalidraw
        ↓
File watcher detects change (real-time)
        ↓
Debounce waits 3 minutes for more edits
        ↓
If no more edits, automatically pushes to GitHub
        ↓
If there are conflicts, AI agent resolves them
        ↓
Repeat!
```

---

## 📊 View the Flowchart

To understand the entire process visually:

1. Open `FLOWCHART.excalidraw` file with:
   - Excalidraw.com (online)
   - Excalidraw app (desktop)
   - Or any Excalidraw-compatible tool

2. This shows:
   - ✅ The 3 parallel threads
   - ✅ Push sequence step-by-step
   - ✅ Pull flow with conflict resolution
   - ✅ AI strategies

---

## 📖 Read the Full README

For detailed information:

```bash
cat README.md
```

Covers:
- Complete feature list
- System architecture
- Configuration options
- Troubleshooting guide
- Performance tuning

---

## 🤖 How AI Conflict Resolution Works

When git pull/push fails with divergent branches:

1. **Attempt 1**: Auto-retry with `git reset --hard origin/main`
2. **Attempt 2**: Final auto-retry
3. **Attempt 3**: Call AI agent (Google Gemini)

AI tries 3 strategies:
- **Strategy 1**: `git config pull.rebase true` (linear history)
- **Strategy 2**: `git config pull.ff only` (safest)
- **Strategy 3**: `git config pull.rebase false` (merge)

You'll see:
```
⚠️  Divergent branch detected (attempt 1/2)
🔄 Retrying pull after reset...
⚠️  Divergent branch detected (attempt 2/2)
🤖 Calling OpenCode git_conflict_resolver agent...
✅ AI agent completed successfully
✅ Conflict resolved, retrying pull...
✅ Sync successful
```

---

## 💡 Common Commands While Running

| Command | Effect |
|---------|--------|
| `p` | Push immediately (don't wait for debounce) |
| `exit` | Save final changes and quit |
| `Ctrl+C` | Emergency stop |

Example:
```
>> p
🚀 Manual push triggered...
✅ Pushed successfully!
```

---

## 🐛 Troubleshooting Quick Reference

### Issue: "OpenCode not found"
```bash
npm install -g opencode
```

### Issue: "Gemini model not available"
```bash
export GOOGLE_API_KEY="your-key"
opencode models list | grep gemini-2.5-flash
```

### Issue: "watchdog not installed"
```bash
pip3 install watchdog gitpython
```

### Issue: "File not found"
```bash
# Use absolute path
python3 excalidraw_sync.py -f "/Users/you/project/drawing.excalidraw" -u you
```

### Issue: Sync keeps failing
Check git status:
```bash
git status
git log --oneline -5
```

Read the full troubleshooting section in README.md.

---

## 📋 File Structure

```
self_hosted_exceldraw/
├── README.md                          ← Full documentation
├── README_AI_SETUP.md                 ← AI setup details
├── QUICK_START.md                     ← This file
├── FLOWCHART.excalidraw               ← Visual diagram
├── installer.sh                       ← Setup checker
├── excalidraw_sync.py                 ← Main script
├── opencode.json                      ← AI agent config
├── @prompt.md                         ← AI prompt template
└── .opencode/
    ├── agents/git_conflict_resolver.md
    └── skills/git-conflict-resolver/SKILL.md
```

---

## 🎯 Next Steps

1. **Run the installer**: `bash installer.sh`
2. **Start syncing**: `python3 excalidraw_sync.py`
3. **View flowchart**: Open `FLOWCHART.excalidraw`
4. **Read full docs**: `cat README.md`
5. **Enjoy!** 🎉

---

## ❓ Questions?

- **How does it work?** → Read README.md or FLOWCHART.excalidraw
- **Setup issues?** → Run installer.sh
- **Git conflicts?** → AI agent handles them automatically
- **Performance?** → Adjust DEBOUNCE_SECONDS in excalidraw_sync.py

---

**Happy drawing and syncing! 🎨✨**
