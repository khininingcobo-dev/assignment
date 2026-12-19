# How to Clone and Push This Project to GitHub

This document records the commands used to put this project in the GitHub repository:

`https://github.com/khininingcobo-dev/assignment.git`

## Commands used

```bash
# Check whether Git is installed
git --version

# Verify the remote repository
git ls-remote https://github.com/khininingcobo-dev/assignment.git HEAD

# Clone the GitHub repository into a temporary folder
git clone https://github.com/khininingcobo-dev/assignment.git /tmp/assignment-repo

# Inspect the cloned repository
cd /tmp/assignment-repo
git status --short --branch

# Copy the cloned repository metadata and structure into the practice folder
cp -a /tmp/assignment-repo/. '/Users/mac/Desktop/PRACTICE 2026/'

# Enter the project folder
cd '/Users/mac/Desktop/PRACTICE 2026'

# Confirm the remote points to the assignment repository
git remote -v

# Configure this repository's commit identity
git config user.name 'khininingcobo-dev'
git config user.email 'khininingcobo-dev@users.noreply.github.com'

# Stage every file
git add -A

# Review the files staged for the commit
git diff --cached --stat
git status

# Create the first commit
git commit -m 'Initial commit: add Python practice files'

# Make the current branch main
git branch -M main

# Push the commit and set main as the upstream branch
git push -u origin main
```

The first push created commit `19dcf58` on branch `main`.

## Notes

- A repository URL ending in `.git` is the URL Git uses for cloning and pushing.
- The `.git` folder contains local Git history and remote configuration.
- `git add -A` stages all new, modified, and deleted files.
- `git commit` saves a snapshot locally.
- `git push` uploads that snapshot to GitHub.
- `git push -u origin main` also remembers that `main` is the default upstream branch, so later pushes can use only `git push`.

## Manual workflow for future changes

```bash
cd '/Users/mac/Desktop/PRACTICE 2026'

# See changed files
git status

# Stage one file
git add lesson3of100.py

# Or stage every change
git add -A

# Save the staged changes locally
git commit -m 'Describe the change'

# Upload the commit to GitHub
git push
```

## Useful commands

```bash
# Show the configured GitHub remote
git remote -v

# Download remote information without merging
git fetch origin

# Show commit history
git log --oneline

# Check branch and working-tree state
git status --short --branch
```
