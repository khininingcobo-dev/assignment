# How to Clone and Push This Project to GitHub

This document records the commands used to put this project in the GitHub repository:

`https://github.com/khininingcobo-dev/assignment.git`

## Commands used

```bash
# Check whether Git is installed
git --version

# From an empty or new clone location, verify the remote repository

git ls-remote https://github.com/khininingcobo-dev/assignment.git HEAD

# Clone the GitHub repository into a temporary folder
git clone https://github.com/khininingcobo-dev/assignment.git /tmp/assignment-repo

# Enter the cloned repository
cd /tmp/assignment-repo

# Check the branch and repository state
git status --short --branch

# Copy the cloned repository's .git folder and structure into the practice folder
cp -a /tmp/assignment-repo/. '/Users/mac/Desktop/PRACTICE 2026/'

# Enter the project folder
cd '/Users/mac/Desktop/PRACTICE 2026'

# Review all files that Git sees
git status

# Add every project file to the commit
git add -A

# Check what will be committed
git status

# Create the first commit

git -c user.name='Khin Iningcobo' -c user.email='<YOUR_GITHUB_EMAIL>' commit -m 'Initial commit: add Python practice files'

# Rename the branch to main if needed
git branch -M main

# Push the commit and set the upstream branch
git push -u origin main
```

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
