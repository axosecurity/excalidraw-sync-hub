# Excalidraw Sync - AI-Powered Git Conflict Resolution

## Setup Complete ✅

Your repository now has intelligent git conflict resolution built in!

### What was configured:

1. **OpenCode Configuration** (`opencode.json`)
   - Defined `git_conflict_resolver` agent
   - Configured with Google Gemini 2.5 Flash model
   - Full permissions for bash, edit, read operations

2. **Git Conflict Resolver Agent** (`.opencode/agents/git_conflict_resolver.md`)
   - Diagnoses git divergent branch issues
   - Automatically configures appropriate pull strategy
   - Handles rebase, merge, or fast-forward options
   - Resolves conflicts if they occur

3. **AI Resolution Prompt** (`@prompt.md`)
   - Detailed instructions for the AI agent
   - Guides through diagnosis and resolution steps
   - Documents success criteria

4. **Enhanced Sync Script** (`excalidraw_sync.py`)
   - Retry logic: Attempts pull/push 2 times before escalating
   - AI escalation: Calls git_conflict_resolver agent on repeated failures
   - Automatic recovery: Resets git state between retries
   - Status tracking: Shows attempt count to user

5. **Git Conflict Resolver Skill** (`.opencode/skills/git-conflict-resolver/SKILL.md`)
   - Documentation of the skill system
   - Explains the three resolution strategies
   - Common issues and fixes guide

## How it Works

### Normal Flow (No Conflict)
```
User edits file → File changes synced → Push succeeds
```

### With Divergent Branches Error

```
First attempt fails → Print: "Divergent branch detected (attempt 1/2)"
                  ↓
Second attempt fails → Print: "Divergent branch detected (attempt 2/2)"
                   ↓
AI agent triggered → opencode run "@prompt.md" --agent git_conflict_resolver
                  ↓
Agent resolves conflict → Script retries
                       ↓
Success → Sync continues normally
```

## Usage

### Start the sync normally:
```bash
python3 excalidraw_sync.py
# Provide file path and username as usual
```

### What you'll see if there's a git conflict:

```
⬇️  1 new commit(s) from remote, pulling...
⚠️  Divergent branch detected (attempt 1/2)
🔄 Retrying pull after reset...
⚠️  Divergent branch detected (attempt 2/2)
⚠️  Pull failed twice with divergent branches, escalating to AI agent...
🤖 Calling OpenCode git_conflict_resolver agent...
✅ AI agent completed successfully
✅ AI agent resolved the conflict, retrying pull...
✅ Sync successful
```

### Or manually invoke the agent:
```bash
opencode run "@prompt.md" --agent git_conflict_resolver
```

## The Three Resolution Strategies

The AI agent will try these in order:

### 1. **Rebase** (Recommended - Linear History)
```bash
git config pull.rebase true
git pull origin main
```
- ✅ Keeps a clean, linear commit history
- ✅ Best for personal/feature branches
- ❌ May rewrite local commits

### 2. **Fast-forward Only** (Safe - Fails on Conflict)
```bash
git config pull.ff only
git pull origin main
```
- ✅ Safest option, won't modify history
- ✅ Fails clearly if conflict exists
- ❌ Doesn't auto-resolve conflicts

### 3. **Merge** (Fallback - Creates Merge Commit)
```bash
git config pull.rebase false
git pull origin main
```
- ✅ Preserves both branch histories
- ✅ Standard git merge behavior
- ❌ Creates extra merge commits

## Configuration Files

| File | Purpose |
|------|---------|
| `opencode.json` | Main OpenCode config with agent definition |
| `.opencode/agents/git_conflict_resolver.md` | Detailed agent instructions |
| `@prompt.md` | Prompt template for AI resolution |
| `.opencode/skills/git-conflict-resolver/SKILL.md` | Skill documentation |
| `excalidraw_sync.py` | Enhanced sync script with retry & AI logic |

## Restart Required

**Important**: Quit and restart opencode for the new configuration to take effect:
```bash
# Press Ctrl+C to exit current opencode session
# Then start a new session
opencode
```

## Testing the Setup

To test if everything is configured correctly:

1. Create a conflicting scenario (optional - happens naturally)
2. Run the sync script: `python3 excalidraw_sync.py`
3. Make edits that trigger a push
4. If you see the divergent branch error, the AI agent will auto-trigger

## Troubleshooting

### "OpenCode not found" error
Install: `npm install -g opencode`

### Agent not triggering
- Verify `opencode.json` exists in repo root
- Check `.opencode/agents/git_conflict_resolver.md` exists
- Restart opencode: quit and start fresh

### Agent fails to resolve
- Check internet connection (needs Google Gemini API)
- Verify you have credentials configured for the model
- Check `.opencode` directory has proper permissions

### Still having issues?
- Run: `opencode run "@prompt.md" --agent git_conflict_resolver` manually
- Review `.opencode/agents/git_conflict_resolver.md` for detailed steps
- Check git status: `git status`

## Model Configuration

Currently configured for **Google Gemini 2.5 Flash**:
```bash
opencode run "@prompt.md" --agent git_conflict_resolver --model google/gemini-2.5-flash
```

To use a different model, either:
1. Edit `opencode.json` and change the `model` field
2. Pass `--model` flag when invoking manually

Supported models:
- `google/gemini-2.5-flash` (default - fast, good for this task)
- `google/gemini-2.5-pro` (more capable)
- `anthropic/claude-opus` (most capable)
- Others configured in your OpenCode setup

## Next Steps

1. ✅ Configuration is complete
2. Test by running: `python3 excalidraw_sync.py`
3. Edit your excalidraw file to trigger a push
4. Monitor output - AI agent will handle any git conflicts automatically
5. Enjoy conflict-free syncing!
