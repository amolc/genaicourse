# Git & GitHub Guide

## MODULE 1: Introduction to Version Control

### Topic: What is Version Control?

Explanation:
- Version Control is a system that records changes to a file or set of files over time so that you can recall specific versions later.
- It allows you to revert files to a previous state, revert the entire project to a previous state, compare changes over time, see who last modified something that might be causing a problem, who introduced an issue and when, and more.

Code snippets:
```bash
# No code snippet for this concept.
# Think of it as a "Save Game" feature for your code project.
```

Snippet explanation:
- Conceptual understanding: You can save the state of your project at any point and return to it later.

---

### Topic: Why Version Control is Important?

Explanation:
- **Collaboration**: Multiple people can work on the same project without overwriting each other's changes.
- **Backup**: Every version is saved. If you break something, you can easily go back.
- **History**: You can see the history of changes (who changed what and when).
- **Experimentation**: You can try new features in a separate branch without affecting the main code.

Code snippets:
```bash
# No code snippet.
# Key Benefit: "It works on my machine" -> "It works on everyone's machine with tracked history."
```

Snippet explanation:
- Ensures code integrity and team collaboration.

---

### Topic: Problems Without Version Control

Explanation:
- **Overwriting work**: If two people edit the same file, the last one to save wins.
- **No Undo**: Once you save and close a file, you can't easily go back to how it was yesterday.
- **Naming chaos**: `final.py`, `final_v2.py`, `final_final_REAL.py`.

Code snippets:
```text
project/
    script.py
    script_backup.py
    script_final.py
    script_final_v2.py
```

Snippet explanation:
- Without version control, you end up with messy file copies to keep backups.

---

### Topic: What is Git?

Explanation:
- Git is a **Distributed Version Control System (DVCS)**.
- It is the tool that tracks changes in your code.
- It runs locally on your machine.
- Created by Linus Torvalds (creator of Linux) in 2005.

Code snippets:
```bash
git --version
```

Snippet explanation:
- Checks if Git is installed and running on your local machine.

---

### Topic: What is GitHub?

Explanation:
- GitHub is a cloud-based hosting service for Git repositories.
- It is a website where you upload your Git repositories to share with others.
- It adds social features like Pull Requests, Issues, and Wikis.

Code snippets:
```text
Git = The Tool (Local)
GitHub = The Website (Remote Storage)
```

Snippet explanation:
- You use Git to use GitHub. You can use Git without GitHub, but you cannot use GitHub without Git.

---

### Topic: Difference Between Git and GitHub

Explanation:
- **Git**: Installed on your computer. Handles version control. Offline.
- **GitHub**: Website on the internet. Hosts your code. Online.

Code snippets:
```text
Analogy:
Git : GitHub  ::  MP3 Player : SoundCloud
Git : GitHub  ::  Word : Google Drive
```

Snippet explanation:
- Git is the technology; GitHub is the platform built on top of it.

---

### Topic: Centralized vs Distributed Version Control

Explanation:
- **Centralized (CVCS)**: One central server has the history. If the server goes down, no one can work. (e.g., SVN).
- **Distributed (DVCS)**: Every developer has a full copy of the repository and history. If the server dies, any client can restore it. (e.g., Git).

Code snippets:
```text
Centralized: Client <--> Server
Distributed: Client <--> Server <--> Client
```

Snippet explanation:
- Distributed systems are more robust and allow offline work.

---

## MODULE 2: Installing & Setting Up Git

### Topic: Installing Git

Explanation:
- **Windows**: Download from git-scm.com.
- **Mac**: `brew install git` or via Xcode.
- **Linux**: `sudo apt install git`.

Code snippets:
```bash
# Windows (via winget if available)
winget install --id Git.Git -e --source winget
```

Snippet explanation:
- Installs the Git software on your machine.

---

### Topic: Configuring Git (username & email)

Explanation:
- You must tell Git who you are. This information is attached to every commit you make.

Code snippets:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

Snippet explanation:
- `--global` applies these settings to all repositories on your system.

---

### Topic: Checking Git Version

Explanation:
- Verifies that Git is installed correctly and shows the installed version.

Code snippets:
```bash
git --version
```

Snippet explanation:
- Output example: `git version 2.43.0.windows.1`

---

### Topic: Basic Git Commands Overview

Explanation:
- `git init`: Start a new repo.
- `git add`: Stage changes.
- `git commit`: Save changes.
- `git push`: Upload to GitHub.
- `git pull`: Download from GitHub.

Code snippets:
```bash
# Common workflow
git add .
git commit -m "Message"
git push
```

Snippet explanation:
- These are the 3 most used commands in the daily workflow.

---

## MODULE 3: Git Basics (Core Commands)

### Topic: What is a Repository?

Explanation:
- A Repository (Repo) is a folder that Git is tracking.
- It contains all your project files and the entire history of changes (hidden in a `.git` folder).

Code snippets:
```bash
ls -a
# You will see a .git folder in a repository
```

Snippet explanation:
- The `.git` folder contains the database of all changes.

---

### Topic: Initializing Repository (git init)

Explanation:
- Turns a regular folder into a Git repository.

Code snippets:
```bash
mkdir my-project
cd my-project
git init
```

Snippet explanation:
- Creates the hidden `.git` folder. Now Git is watching this folder.

---

### Topic: Git Status

Explanation:
- Checks the state of the working directory and staging area.
- Shows which files are modified, staged, or untracked.

Code snippets:
```bash
git status
```

Snippet explanation:
- Always run this before committing to see what's going on.

---

### Topic: Staging Area (git add)

Explanation:
- The Staging Area is a "waiting room" for changes before they are committed.
- You choose which changes you want to include in the next snapshot.

Code snippets:
```bash
git add file.py      # Stage a specific file
git add .            # Stage all changes in the current directory
```

Snippet explanation:
- Moves files from "Working Directory" to "Staging Area".

---

### Topic: Committing Changes (git commit)

Explanation:
- Saves the changes in the staging area to the local repository history.
- Requires a descriptive message.

Code snippets:
```bash
git commit -m "Initial commit"
```

Snippet explanation:
- `-m` allows you to write the message inline. This creates a "snapshot" of your project.

---

### Topic: Viewing Commit History (git log)

Explanation:
- Shows the list of commits in reverse chronological order.
- Shows commit hash (ID), author, date, and message.

Code snippets:
```bash
git log
git log --oneline    # Condensed view
```

Snippet explanation:
- Use `q` to exit the log view if it's long.

---

### Topic: Difference Between Working Directory, Staging Area & Repository

Explanation:
- **Working Directory**: The files you see and edit in your folder.
- **Staging Area**: The index file that stores what will go into your next commit.
- **Repository (.git)**: The database storing all committed snapshots.

Code snippets:
```text
Edit File -> git add -> Staged -> git commit -> Repository
```

Snippet explanation:
- The 3-stage architecture gives you control over exactly what you save.

---

## MODULE 4: Branching & Merging

### Topic: What is a Branch?

Explanation:
- A parallel version of your repository.
- Allows you to work on a feature independently from the main code (usually `main` or `master` branch).

Code snippets:
```bash
# Visualize branches
git branch
```

Snippet explanation:
- Lists all local branches. The current branch is highlighted with an asterisk (*).

---

### Topic: Creating Branch (git branch)

Explanation:
- Creates a new pointer to the current commit.

Code snippets:
```bash
git branch feature-login
```

Snippet explanation:
- Creates a branch named `feature-login` but does not switch to it yet.

---

### Topic: Switching Branch (git checkout / git switch)

Explanation:
- Moves your "HEAD" pointer to another branch and updates your working directory files.

Code snippets:
```bash
git checkout feature-login
# OR (Newer command)
git switch feature-login
```

Snippet explanation:
- Now any commits you make will be on the `feature-login` branch.

---

### Topic: Merging Branch (git merge)

Explanation:
- Combines changes from one branch into the current branch.

Code snippets:
```bash
# First switch to the branch you want to merge INTO (e.g., main)
git switch main
# Then merge the feature branch
git merge feature-login
```

Snippet explanation:
- Takes the history of `feature-login` and adds it to `main`.

---

### Topic: Resolving Merge Conflicts

Explanation:
- Happens when Git can't automatically merge changes (e.g., same line changed in both branches).
- You must manually edit the file to choose the correct code.

Code snippets:
```text
<<<<<<< HEAD
print("Hello Main")
=======
print("Hello Feature")
>>>>>>> feature-login
```

Snippet explanation:
- Git marks the conflict. You delete the markers (`<<<<`, `====`, `>>>>`) and keep the code you want, then `git add` and `git commit`.

---

### Topic: Deleting Branch

Explanation:
- Removes the branch pointer after it has been merged.

Code snippets:
```bash
git branch -d feature-login
```

Snippet explanation:
- `-d` is safe delete (only if merged). `-D` is force delete.

---

## MODULE 5: Remote Repositories (GitHub)

### Topic: Creating GitHub Account

Explanation:
- Go to github.com and sign up.
- Free for public and private repositories.

Code snippets:
```text
Visit https://github.com/join
```

Snippet explanation:
- Required to host your code remotely.

---

### Topic: Creating Repository on GitHub

Explanation:
- Click the "+" icon -> "New repository".
- Name it, choose Public/Private, and click "Create repository".

Code snippets:
```text
Web Interface Action (No command)
```

Snippet explanation:
- Creates an empty remote repository waiting for your code.

---

### Topic: Connecting Local Repo to GitHub

Explanation:
- Link your local Git repo to the remote GitHub repo.

Code snippets:
```bash
git remote add origin https://github.com/username/repo-name.git
git branch -M main
```

Snippet explanation:
- `origin` is the alias for the URL. `branch -M main` renames master to main.

---

### Topic: Pushing Code (git push)

Explanation:
- Uploads your local commits to the remote repository.

Code snippets:
```bash
git push -u origin main
```

Snippet explanation:
- `-u` sets the upstream link so you can just type `git push` next time.

---

### Topic: Pulling Code (git pull)

Explanation:
- Downloads changes from GitHub and merges them into your local branch.

Code snippets:
```bash
git pull origin main
```

Snippet explanation:
- Essential when working in a team to get teammates' changes.

---

### Topic: Cloning Repository (git clone)

Explanation:
- Downloads an existing repository from GitHub to your local machine.
- Automatically sets up the remote `origin`.

Code snippets:
```bash
git clone https://github.com/username/repo-name.git
```

Snippet explanation:
- Creates a folder with the repo name and downloads all files and history.

---

### Topic: Forking Repository

Explanation:
- Creating a personal copy of someone else's project on your GitHub account.
- Used to contribute to open source.

Code snippets:
```text
Click "Fork" button on GitHub repository page.
```

Snippet explanation:
- You own the fork and can experiment freely.

---

### Topic: Pull Requests (PR)

Explanation:
- Proposing changes you've made in a fork (or branch) to be merged into the original repository.
- The repository owner can review and discuss the changes.

Code snippets:
```text
GitHub Interface: "Compare & pull request" button.
```

Snippet explanation:
- The standard way to contribute code in teams and open source.

---

### Topic: Code Review

Explanation:
- Teammates review your PR code, leave comments, and request changes before merging.

Code snippets:
```text
GitHub Interface: "Files changed" tab in a PR.
```

Snippet explanation:
- Ensures code quality and knowledge sharing.

---

### Topic: Issues

Explanation:
- Tracking bugs, tasks, and feature requests.

Code snippets:
```text
GitHub Interface: "Issues" tab.
```

Snippet explanation:
- Project management built into GitHub.

---

### Topic: GitHub README

Explanation:
- The `README.md` file is the front page of your repository.
- Written in Markdown (like this file).

Code snippets:
```markdown
# Project Title
## Installation
## Usage
```

Snippet explanation:
- Tells users what your project is and how to use it.

---

### Topic: .gitignore File

Explanation:
- A text file that tells Git which files or folders to ignore (not track).
- Useful for temporary files, build artifacts, secrets, etc.

Code snippets:
```text
# .gitignore content
__pycache__/
*.log
.env
```

Snippet explanation:
- These files will not be added when you run `git add .`.

---

## MODULE 6: Advanced Git Concepts

### Topic: Undoing Changes (git restore, git reset)

Explanation:
- `git restore`: Discard uncommitted changes in working directory.
- `git reset`: Unstage files or move the HEAD pointer back to a previous commit.

Code snippets:
```bash
git restore file.py          # Discard local changes
git reset HEAD~1             # Undo last commit, keep changes staged
git reset --hard HEAD~1      # Undo last commit, DELETE changes
```

Snippet explanation:
- Use with caution, especially `--hard`.

---

### Topic: Git Rebase (Basic idea)

Explanation:
- An alternative to merging. Moves your branch to start from the latest commit of the base branch.
- Keeps history linear (cleaner).

Code snippets:
```bash
git rebase main
```

Snippet explanation:
- "Re-plays" your commits on top of the main branch.

---

### Topic: Stashing (git stash)

Explanation:
- Temporarily shelves (hides) your changes so you can switch branches without committing unfinished work.

Code snippets:
```bash
git stash        # Save changes
git stash pop    # Restore changes
```

Snippet explanation:
- Useful when you need to quickly fix a bug on another branch but aren't ready to commit.

---

### Topic: Tags

Explanation:
- Markers for specific points in history. Usually used for releases (v1.0, v2.0).

Code snippets:
```bash
git tag v1.0
git push origin v1.0
```

Snippet explanation:
- Tags are static; they don't change like branches.

---

### Topic: Git Workflow (Feature Branch Workflow)

Explanation:
- 1. Pull latest `main`.
- 2. Create new branch `feature-x`.
- 3. Work and commit.
- 4. Push branch to GitHub.
- 5. Open Pull Request.
- 6. Merge after review.

Code snippets:
```bash
git checkout -b feature-new-ui
# ... work ...
git push -u origin feature-new-ui
```

Snippet explanation:
- Standard professional workflow.

---

### Topic: GitHub Actions (Basic idea)

Explanation:
- CI/CD (Continuous Integration/Deployment) platform built into GitHub.
- Automates workflows (e.g., run tests when code is pushed).

Code snippets:
```yaml
# .github/workflows/main.yml
name: CI
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - run: echo "Hello, world!"
```

Snippet explanation:
- Defines a pipeline that runs automatically on GitHub servers.
