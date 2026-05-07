# Git-Help

A personal Git reference tool that runs in your terminal. No more searching the internet for Git commands — just type `githelp` and get what you need instantly.

Built with Python and Click.

---

## Why

When learning Git, you constantly forget commands and end up searching the same things over and over. This tool keeps everything in one place, right in your terminal. Over time, you stop needing it — which is the whole point.

---

## Installation

**1. Clone the repo**
```bash
git clone git@github.com:Munimbaig024/Git-Help.git
cd Git-Help
```

**2. Install dependencies**
```bash
pip3 install click
```

**3. Make it a global command**
```bash
chmod +x githelp.py
sudo cp githelp.py /usr/local/bin/githelp
```

**4. Verify**
```bash
githelp --help
```

---

## Usage

```bash
githelp              # show full cheatsheet
githelp init         # create and push a new repo to GitHub
githelp save         # add, commit and push commands
githelp commit       # all commit related commands
githelp branch       # branch commands
githelp undo         # how to undo things
githelp status       # status and log commands
githelp remote       # GitHub and remote commands
githelp setup        # first time Git setup
```

---

## Topics

### `githelp init`
Shows the exact steps to create a new repo and push it to GitHub.
```
cd your-project-folder
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin git@github.com:username/repo-name.git
git push -u origin main
```

---

### `githelp save`
Shows how to stage, commit and push your work.
```
git add .
git add filename.py
git commit -m "message"
git push
git push -u origin main
```

---

### `githelp commit`
Shows all commit related commands including editing and comparing commits.

---

### `githelp branch`
Shows how to create, switch, merge and delete branches.

---

### `githelp undo`
Shows how to undo commits, discard changes, stash and restore work.

---

### `githelp status`
Shows how to check what has changed, view diffs and read commit history.

---

### `githelp remote`
Shows how to connect, push, pull and manage GitHub remotes.

---

### `githelp setup`
Shows first time Git configuration and SSH key setup for GitHub.

---

## Quick Reference

| Command | What it shows |
|---|---|
| `githelp` | Full cheatsheet |
| `githelp init` | Create and push a new repo |
| `githelp save` | Add + commit + push |
| `githelp commit` | Commit commands |
| `githelp branch` | Branch commands |
| `githelp undo` | Undo commands |
| `githelp status` | Status and log |
| `githelp remote` | GitHub and remote |
| `githelp setup` | First time setup |

---

## Project Structure

```
Git-Help/
├── githelp.py      # Main tool
└── README.md       # This file
```

---

## Built With

- [Python 3](https://www.python.org/)
- [Click](https://click.palletsprojects.com/)

---

## Author

Made by **Munimbaig024** — for personal use and learning.

> *"Writing something you use yourself is the fastest way to learn what good code actually feels like."*
> — Programming Hub
