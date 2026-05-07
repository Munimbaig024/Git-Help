#!/usr/bin/env python3

import click

CHEATSHEET = {
    "save": {
        "title": "Saving Work (Add + Commit + Push)",
        "commands": [
            ("git add .", "Stage all changed files"),
            ("git add filename.py", "Stage a specific file"),
            ("git add -p", "Stage changes interactively (chunk by chunk)"),
            ("git commit -m \"message\"", "Commit with a message"),
            ("git commit --amend -m \"new msg\"", "Edit the last commit message"),
            ("git push", "Push commits to GitHub"),
            ("git push -u origin main", "Push for the first time (sets upstream)"),
        ]
    },
    "status": {
        "title": "Checking Status",
        "commands": [
            ("git status", "Show what changed and what is staged"),
            ("git diff", "Show unstaged changes in detail"),
            ("git diff --staged", "Show staged changes before committing"),
            ("git log --oneline", "Show commit history in one line each"),
            ("git log --oneline --graph", "Show history as a branch graph"),
            ("git log --oneline -10", "Show last 10 commits only"),
        ]
    },
    "branch": {
        "title": "Branches",
        "commands": [
            ("git branch", "List all local branches"),
            ("git branch -a", "List local and remote branches"),
            ("git branch feature-x", "Create a new branch"),
            ("git checkout feature-x", "Switch to a branch"),
            ("git checkout -b feature-x", "Create and switch in one step"),
            ("git merge feature-x", "Merge a branch into current"),
            ("git branch -d feature-x", "Delete a branch (safe)"),
            ("git branch -D feature-x", "Force delete a branch"),
        ]
    },
    "undo": {
        "title": "Undoing Things",
        "commands": [
            ("git restore filename.py", "Discard changes in a file"),
            ("git restore .", "Discard ALL uncommitted changes"),
            ("git reset HEAD~1", "Undo last commit, keep changes"),
            ("git reset --hard HEAD~1", "Undo last commit, delete changes"),
            ("git revert <commit>", "Create a new commit that undoes a commit"),
            ("git stash", "Temporarily shelve current changes"),
            ("git stash pop", "Bring back stashed changes"),
            ("git stash list", "See all stashes"),
            ("git stash drop", "Delete the latest stash"),
        ]
    },
    "remote": {
        "title": "Remote / GitHub",
        "commands": [
            ("git remote -v", "Show connected remotes"),
            ("git remote add origin <url>", "Connect repo to GitHub"),
            ("git remote remove origin", "Remove remote connection"),
            ("git pull", "Fetch and merge latest from GitHub"),
            ("git fetch", "Fetch latest but do not merge"),
            ("git clone <url>", "Clone a repo from GitHub"),
            ("git push origin --delete feature-x", "Delete a remote branch"),
        ]
    },
    "setup": {
        "title": "First Time Setup",
        "commands": [
            ("git init", "Initialize a new repo"),
            ("git config --global user.name \"Name\"", "Set your name"),
            ("git config --global user.email \"email\"", "Set your email"),
            ("git config --list", "See all config values"),
            ("ssh-keygen -t ed25519 -C \"email\"", "Generate SSH key for GitHub"),
            ("cat ~/.ssh/id_ed25519.pub", "Print your SSH public key"),
            ("ssh -T git@github.com", "Test GitHub SSH connection"),
        ]
    },
    "init": {
        "title": "Create & Push a New Repo to GitHub",
        "commands": [
            ("cd your-project-folder", "Go into your project folder"),
            ("git init", "Initialize git in the folder"),
            ("git add .", "Stage all files"),
            ("git commit -m \"first commit\"", "Make your first commit"),
            ("git branch -M main", "Rename branch to main"),
            ("git remote add origin git@github.com:username/repo-name.git", "Connect to your GitHub repo"),
            ("git push -u origin main", "Push code to GitHub for the first time"),
        ]
    },
    "commit": {
        "title": "Commits",
        "commands": [
            ("git commit -m \"message\"", "Commit staged files"),
            ("git commit -am \"message\"", "Stage tracked files and commit together"),
            ("git commit --amend -m \"new msg\"", "Fix last commit message"),
            ("git commit --amend --no-edit", "Add changes to last commit silently"),
            ("git log --oneline", "See commit history"),
            ("git show <commit>", "See details of a specific commit"),
            ("git diff <commit1> <commit2>", "Compare two commits"),
        ]
    },
}

CATEGORIES = list(CHEATSHEET.keys())

def print_section(key):
    section = CHEATSHEET[key]
    click.echo("")
    click.echo(click.style(f"  {section['title']}", fg='white', bold=True))
    click.echo(click.style("  " + "-" * 40, fg='bright_black'))
    for cmd, desc in section['commands']:
        click.echo(f"  {click.style(cmd, fg='cyan')}")
        click.echo(f"    {click.style(desc, fg='white')}")
    click.echo("")

@click.command()
@click.argument('topic', required=False)
def cli(topic):
    """
    githelp — Git command reference in your terminal.

    \b
    Usage:
      githelp              Show full cheatsheet
      githelp commit       Show commit commands
      githelp branch       Show branch commands
      githelp undo         Show undo commands
      githelp save         Show add/commit/push commands
      githelp status       Show status/log commands
      githelp remote       Show GitHub/remote commands
      githelp setup        Show first time setup commands
    """

    if topic is None:
        click.echo(click.style("\n  githelp — Full Git Cheatsheet", fg='white', bold=True))
        click.echo(click.style("  " + "=" * 40, fg='bright_black'))
        for key in CATEGORIES:
            print_section(key)
        click.echo(click.style("  Tip: type 'githelp <topic>' for a specific section.", fg='bright_black'))
        click.echo(click.style(f"  Topics: {', '.join(CATEGORIES)}\n", fg='bright_black'))

    elif topic in CHEATSHEET:
        print_section(topic)

    else:
        click.echo(click.style(f"\n  Unknown topic: '{topic}'", fg='red'))
        click.echo(click.style(f"  Available topics: {', '.join(CATEGORIES)}\n", fg='yellow'))

if __name__ == '__main__':
    cli()
