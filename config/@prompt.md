# Resolve Git Divergent Branch Conflict

## Problem Statement
The excalidraw sync script is experiencing repeated git pull failures with this error:
```
fatal: Need to specify how to reconcile divergent branches.
```

This is happening in the directory: `/Users/solaman/ai-project/self_hosted_exceldraw`

The script is trying to sync Excalidraw files to GitHub, but the git configuration doesn't specify how to handle divergent branches (rebase vs merge vs fast-forward).

## Current Situation
- **Repository**: https://github.com/chat2cart-ai/excaldraw-contributor
- **Branch**: main
- **Issue**: Local main branch and remote main branch have diverged
- **Error**: `git pull` fails without explicit pull strategy configuration

## Your Task

1. **Change directory** to `/Users/solaman/ai-project/self_hosted_exceldraw`

2. **Diagnose the situation**:
   - Run `git fetch origin` to see latest remote state
   - Check divergent commits with: `git log --oneline -5 HEAD` and `git log --oneline -5 origin/main`
   - Confirm the current branch with: `git branch --show-current`
   - Check if there are uncommitted changes: `git status`

3. **Configure the pull strategy** (choose one):
   - **RECOMMENDED - Rebase**: `git config pull.rebase true` (keeps linear history)
   - **SAFE - Fast-forward only**: `git config pull.ff only` (fails on conflicts)
   - **Alternative - Merge**: `git config pull.rebase false` (creates merge commits)

4. **Resolve conflicts if they occur**:
   - If rebase/merge fails, try: `git rebase --abort` or `git merge --abort`
   - Then try the next strategy from step 3

5. **Verify the fix**:
   - Run: `git pull origin main`
   - Should succeed with "Already up to date" or merge/rebase output
   - Confirm clean working tree: `git status` should show clean

6. **Test the sync script**:
   - Exit and run: `python3 excalidraw_sync.py` again
   - Should now proceed past the pull phase

## Success Criteria
✅ `git pull origin main` completes without errors
✅ `git status` shows clean working tree  
✅ No divergent branches warning
✅ Sync script can proceed to normal operation

## Important
- Do NOT force push or reset hard unless absolutely necessary
- Preserve the lock.txt file if it exists in the repo
- If uncertain between strategies, choose Rebase (strategy 1)
