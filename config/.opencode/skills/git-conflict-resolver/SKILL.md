---
name: git-conflict-resolver
description: Resolves git divergent branch conflicts in Excalidraw sync workflows. Use when git pull/push fails with "divergent branches" or "Need to specify how to reconcile" errors.
license: MIT
---

# Git Conflict Resolver Skill

This skill is automatically triggered by the Excalidraw sync script when git operations fail due to divergent branches.

## When it's used

The `excalidraw_sync.py` script will automatically invoke this skill when:
1. A git pull fails with divergent branches error
2. A git push fails with divergent branches error
3. After 2 failed retry attempts

## What it does

1. **Diagnoses** the git state (current branch, divergent commits, lock files)
2. **Configures** the appropriate pull strategy:
   - **Rebase** (preferred): `git config pull.rebase true`
   - **Fast-forward only** (safe): `git config pull.ff only`
   - **Merge** (fallback): `git config pull.rebase false`
3. **Resolves** conflicts if they occur during rebase/merge
4. **Verifies** the fix works before returning

## The three strategies

### Strategy 1: Rebase (Linear History)
```bash
git config pull.rebase true
git pull origin <branch>
```
**Best for**: Personal branches, linear workflow, clean history
**Fails if**: Complex merge scenarios

### Strategy 2: Fast-forward only (Safe)
```bash
git config pull.ff only
git pull origin <branch>
```
**Best for**: Safety, want conflicts to be reported
**Fails if**: Any divergence exists

### Strategy 3: Merge (Creates commit)
```bash
git config pull.rebase false
git pull origin <branch>
```
**Best for**: Preserving branch history, multiple collaborators
**Fails if**: Unresolvable conflicts in files

## Integration with sync script

The sync script tracks pull/push retry counts:
- Attempt 1: Automatic retry with git reset
- Attempt 2: Final retry before AI escalation
- Attempt 3+: AI agent takes over (this skill)

After successful resolution, the sync script resumes normally.

## Common issues and fixes

| Error | Solution |
|-------|----------|
| `fatal: Not a git repository` | Ensure you're in the repo directory |
| `fatal: Path X not in merge` | Try `git rebase --abort` then retry |
| `CONFLICT` during rebase | Manually resolve, then `git rebase --continue` |
| Stale lock from another user | Removes after 60s timeout |

## Restoration on failure

If all strategies fail:
1. The script reverts to the last known good state
2. Lock is released to prevent deadlock
3. Sync pauses - manual intervention may be needed
4. Logs show what was attempted

## See also

- `.opencode/agents/git_conflict_resolver.md` - Detailed agent instructions
- `@prompt.md` - The prompt template used when invoking the agent
- `excalidraw_sync.py` - The main sync script that triggers this
