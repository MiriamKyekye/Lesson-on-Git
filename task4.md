# Task 4 — Undoing Commits

## What This Task Is About

You committed something wrong. Maybe broken code. Maybe the wrong file.
Maybe a message that does not make sense.

This task covers two ways to undo a commit depending on whether you
have already pushed it to GitHub or not.

---

## The Two Options

### git reset — for commits that have NOT been pushed yet

Moves your branch backwards and removes the commit.
Think of it as rewinding a tape.

```bash
git reset --soft HEAD~1    # remove commit, keep changes staged
git reset --mixed HEAD~1   # remove commit, unstage changes (keep files)
git reset --hard HEAD~1    # remove commit AND delete the changes permanently
```

`HEAD~1` means one commit behind where you are now.
`HEAD~2` means two commits back. And so on.

### git revert — for commits that HAVE been pushed

Creates a new commit that undoes the previous one.
The history is preserved — you can still see the original commit and the undo.

```bash
git revert HEAD
```

---

## The Rule

```
Not pushed yet  →  git reset
Already pushed  →  git revert
```

Never use `git reset` on commits that have already been pushed.
It will cause serious problems for anyone else working on the same repo.

---

## Your Task

---

### Part A — Undo a local commit with git reset

**Step 1 — Start fresh**

```bash
git checkout main
git pull
```

**Step 2 — Make two commits**

Open `task4_undo_commits/analysis.py` and add a comment at the top:

```python
# Updated by Your Name
```

Stage and commit:

```bash
git add task4_undo_commits/analysis.py
git commit -m "task4: Add my name to analysis.py"
```

Now add another line to the file — anything at all:

```python
# This second change was a mistake
```

Stage and commit again:

```bash
git add task4_undo_commits/analysis.py
git commit -m "task4: Oops — this commit was wrong"
```

Check the log:

```bash
git log --oneline
```

You should see both commits at the top.

---

**Step 3 — Remove the last commit but keep the changes**

```bash
git reset --soft HEAD~1
```

Check the log again:

```bash
git log --oneline
```

The wrong commit is gone. But check status:

```bash
git status
```

The file is still staged. The commit is removed but the change to the
file is still there, ready to be committed again when you are ready.

---

**Step 4 — Remove from staging too**

```bash
git restore --staged task4_undo_commits/analysis.py
git status
```

The file is still changed on your disk but it is no longer staged.

---

**Step 5 — Discard the change completely**

If you decide you do not want the change at all:

```bash
git restore task4_undo_commits/analysis.py
```

The file goes back to exactly how it was before you touched it.
Warning — this is permanent. There is no undo for this.

---

**Step 6 — Push what you have**

```bash
git push
```

---

### Part B — Undo a pushed commit with git revert

**Step 1 — Make a bad commit and push it**

Add this line to `task4_undo_commits/analysis.py`:

```python
# THIS LINE SHOULD NOT BE HERE
```

Stage, commit, and push:

```bash
git add task4_undo_commits/analysis.py
git commit -m "task4: Accidentally committed wrong change"
git push
```

Go to GitHub and confirm the bad change is there.

---

**Step 2 — Revert it**

```bash
git revert HEAD
```

Git will open a text editor for the commit message.

- If it opens in **VS Code** — close the tab. Git will use the default message.
- If it opens in **Vim** — press `Escape`, type `:wq`, press Enter.

---

**Step 3 — Push the revert**

```bash
git push
```

---

**Step 4 — Check GitHub**

Go to your repository on GitHub and look at the commit history.

You will see the original bad commit AND the revert commit directly after it.

The bad change is gone from the file but the history shows what happened
and that you fixed it. That transparency is why teams use revert instead
of reset for pushed commits.

---

## Quick Summary

| Situation | Command |
|---|---|
| Remove last commit, keep changes staged | `git reset --soft HEAD~1` |
| Remove last commit, keep files but unstage | `git reset --mixed HEAD~1` |
| Remove last commit and delete all changes | `git reset --hard HEAD~1` |
| Undo a pushed commit safely | `git revert HEAD` |
| Unstage a file | `git restore --staged filename` |
| Discard changes to a file | `git restore filename` |
