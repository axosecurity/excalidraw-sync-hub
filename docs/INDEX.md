# 📋 Documentation Index

Welcome! This file helps you find what you need quickly.

---

## 🚀 First Time? Start Here

### I have 5 minutes
👉 **Read**: `QUICK_START.md`
- Get it running in 5 minutes
- Minimal reading, maximum action
- Learn the basics

### I have 20 minutes  
👉 **Read**: `QUICK_START.md` + `README.md` (Overview section)
👉 **View**: `FLOWCHART.excalidraw`
- Get running + understand basics
- See visual diagram
- Know what's happening

### I have 1 hour
👉 **Read**: All documentation in this order:
1. QUICK_START.md (5 min)
2. README.md - Overview + Features (10 min)
3. FLOWCHART.excalidraw (10 min)
4. README.md - Architecture + Usage (20 min)
5. README.md - Troubleshooting (10 min)

---

## 📚 All Documentation Files

### Getting Started
| File | Time | Content |
|------|------|---------|
| **QUICK_START.md** | 5 min | Run in 5 minutes |
| **SETUP_GUIDE.md** | 15 min | Complete guide (this covers everything) |

### Understanding the System
| File | Time | Content |
|------|------|---------|
| **README.md** | 30 min | Main reference, all topics |
| **FLOWCHART.excalidraw** | 10 min | Visual diagram |
| **README_AI_SETUP.md** | 10 min | AI conflict resolution |

### Setup & Configuration
| File | Time | Content |
|------|------|---------|
| **installer.sh** | 2 min | Automated dependency check |
| **opencode.json** | 1 min | AI agent configuration |
| **.opencode/agents/git_conflict_resolver.md** | 5 min | Detailed AI instructions |

### Application Code
| File | Time | Content |
|------|------|---------|
| **excalidraw_sync.py** | 15 min | Main application |

---

## 🎯 Find What You Need

### Setup Questions

**"How do I install this?"**
- Short: QUICK_START.md → Step 1 & 2
- Detailed: README.md → Installation section

**"How do I run it?"**
- Short: QUICK_START.md → Step 3
- Detailed: README.md → Usage Guide section

**"What if something is missing?"**
- Run: `bash installer.sh`
- Read: Output messages

**"What are the requirements?"**
- Read: README.md → Installation section
- Or: QUICK_START.md → Step 1

---

### Understanding Questions

**"How does this system work?"**
- Read: README.md → How It Works section
- Then: FLOWCHART.excalidraw
- Deep: README.md → Architecture Deep Dive

**"What are the three threads?"**
- Quick: FLOWCHART.excalidraw → "THREE PARALLEL THREADS"
- Detailed: README.md → System Architecture section

**"How does the conflict resolution work?"**
- Quick: README.md → Conflict Resolution section
- Detailed: README_AI_SETUP.md
- Code: .opencode/agents/git_conflict_resolver.md

**"What's the lock file system?"**
- Read: README.md → Architecture Deep Dive section
- Code: Look for `lock.txt` in excalidraw_sync.py

**"How does smart merge work?"**
- Read: README.md → Architecture Deep Dive section
- Code: `smart_merge()` function in excalidraw_sync.py

---

### Configuration Questions

**"How can I speed up pushes?"**
- Edit: excalidraw_sync.py line 35
- Change: `DEBOUNCE_SECONDS = 180` to lower number
- Read: README.md → Configuration section

**"How can I change the AI model?"**
- Edit: opencode.json line 7
- Change: `"model": "google/gemini-2.5-flash"` to another model
- List: Available models with `opencode models list`

**"What are all the settings?"**
- Read: README.md → Configuration section
- Code: excalidraw_sync.py lines 35-38

---

### Troubleshooting Questions

**"Something's not working!"**
1. Run: `bash installer.sh`
2. Read: Output - it tells you what's wrong
3. Check: README.md → Troubleshooting section

**"OpenCode not found"**
- Fix: `npm install -g opencode`
- Read: README.md → Troubleshooting

**"Gemini model not available"**
- Fix: `export GOOGLE_API_KEY="your-key"`
- Read: README_AI_SETUP.md

**"watchdog/gitpython not installed"**
- Fix: `pip3 install watchdog gitpython`
- Read: QUICK_START.md → Step 2

**"File not found error"**
- Fix: Use absolute path
- Read: README.md → Troubleshooting

**"Sync keeps failing"**
- Debug: `git status`
- Read: README.md → Troubleshooting

---

### Advanced Questions

**"How do I customize this?"**
- Code: excalidraw_sync.py - it's well-commented
- Config: opencode.json for AI agent settings
- Docs: README.md → Configuration section

**"Can I use a different AI model?"**
- Edit: opencode.json line 7
- List: `opencode models list`
- Read: README.md → Configuration

**"How do I extend this for multiple files?"**
- Code: Look at file watcher in excalidraw_sync.py
- Could: Run multiple instances with different files
- Chat: Ask me for help!

**"What if there's a real git conflict?"**
- Auto: AI agent resolves it
- Manual: Read: README.md → Conflict Resolution
- Deep: Read: .opencode/agents/git_conflict_resolver.md

---

## 📖 Document Relationships

```
START HERE:
    ↓
    QUICK_START.md (5 min)
    ↓
    ├─→ Want to understand? → README.md + FLOWCHART
    ├─→ Something broken? → installer.sh + Troubleshooting
    └─→ Need help? → SETUP_GUIDE.md (this file)

UNDERSTAND THE SYSTEM:
    README.md (Overview + How It Works)
    ↓
    FLOWCHART.excalidraw (Visual)
    ↓
    README.md (Architecture + Usage + Config)

CONFLICTS/AI:
    README.md (Conflict Resolution section)
    ↓
    README_AI_SETUP.md
    ↓
    .opencode/agents/git_conflict_resolver.md

SETUP:
    QUICK_START.md
    ↓
    installer.sh (Run this)
    ↓
    excalidraw_sync.py (Run this)

CUSTOMIZE:
    README.md (Configuration section)
    ↓
    excalidraw_sync.py (Edit this)
    ↓
    opencode.json (Edit this)
```

---

## 🔍 File Size Reference

| File | Size | Type | Read Time |
|------|------|------|-----------|
| QUICK_START.md | 3 KB | Guide | 5 min |
| README.md | 18 KB | Reference | 30 min |
| SETUP_GUIDE.md | 10 KB | Navigation | 15 min |
| README_AI_SETUP.md | 5.5 KB | Details | 10 min |
| FLOWCHART.excalidraw | 54 KB | Diagram | 10 min |
| installer.sh | 11 KB | Script | 2 min |
| excalidraw_sync.py | 20 KB | Code | 20 min |

---

## 🎓 Learning Paths

### Path 1: Just Make It Work (10 minutes)
```
1. QUICK_START.md (5 min)
2. bash installer.sh (2 min)
3. python3 excalidraw_sync.py (30 sec)
4. Start editing! (2 min)
```

### Path 2: Understand & Use (40 minutes)
```
1. QUICK_START.md (5 min)
2. README.md - Overview (5 min)
3. FLOWCHART.excalidraw (10 min)
4. bash installer.sh (2 min)
5. python3 excalidraw_sync.py (1 min)
6. README.md - Usage Guide (15 min)
```

### Path 3: Master It (90 minutes)
```
1. QUICK_START.md (5 min)
2. README.md - Overview + Features (10 min)
3. FLOWCHART.excalidraw (10 min)
4. bash installer.sh (2 min)
5. python3 excalidraw_sync.py (1 min)
6. README.md - All sections (30 min)
7. README_AI_SETUP.md (10 min)
8. excalidraw_sync.py - Code review (15 min)
9. .opencode/agents/git_conflict_resolver.md (5 min)
```

### Path 4: Customize for Team (120 minutes)
```
1. Path 3 (90 min)
2. SETUP_GUIDE.md (15 min)
3. Modify excalidraw_sync.py (10 min)
4. Test thoroughly (5 min)
```

---

## 🆘 Emergency Help

### System won't start
1. Run: `bash installer.sh`
2. Check: The output tells you what's wrong
3. Fix: Follow the installer's suggestions
4. Read: README.md → Troubleshooting

### Conflicts happening
- Auto: AI should handle it
- Check: README.md → Conflict Resolution
- Details: README_AI_SETUP.md

### Need manual help
```bash
git status                          # See current state
git log --oneline -5               # See recent commits
git config pull.rebase             # Check current strategy
opencode models list               # Check AI models
```

---

## 📞 Documentation Maintainers Notes

Files should be kept in sync:
- QUICK_START.md - High-level quick path
- README.md - Complete reference (source of truth)
- FLOWCHART.excalidraw - Visual representation
- README_AI_SETUP.md - AI-specific details
- SETUP_GUIDE.md - This navigation guide

When updating:
1. Update README.md first
2. Sync FLOWCHART.excalidraw
3. Update other files accordingly
4. Check all cross-references

---

## ✅ Verification Checklist

- [ ] installer.sh runs without errors
- [ ] All imports in excalidraw_sync.py available
- [ ] Can start with: `python3 excalidraw_sync.py`
- [ ] Can connect to git repo
- [ ] Can read/write .excalidraw file
- [ ] OpenCode installed and working
- [ ] Google Gemini model available (or chosen alt model)

---

## 🎯 Recommended Reading Order

**For Everyone:**
1. This index (you're reading it!)
2. QUICK_START.md
3. Run: `bash installer.sh`
4. Run: `python3 excalidraw_sync.py`

**Then Choose Your Path:**
- Visual learner? → Open FLOWCHART.excalidraw
- Reference style? → Read README.md sections as needed
- Deep diver? → Read README.md cover-to-cover
- AI interested? → Read README_AI_SETUP.md

---

## 🚀 Next Steps

Pick one:

1. **Get it running NOW**: Read QUICK_START.md
2. **Understand everything**: Read SETUP_GUIDE.md
3. **Specific question?**: Search above for your topic
4. **Just start**: Run `bash installer.sh`

---

**Happy learning and syncing! 🎨✨**

*Last Updated: May 22, 2026*
