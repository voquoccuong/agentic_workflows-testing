---
description: Create a new GitHub repository and push initial code
---
# Create New GitHub Repository

## Steps

1. Initialize git repository (if not already initialized)
// turbo
```bash
git init
```

2. Create .gitignore file if not exists
// turbo
- Add common ignores (node_modules, .env, __pycache__, etc.)

3. Add all files to staging
// turbo
```bash
git add .
```

4. Make initial commit
// turbo
```bash
git commit -m "Initial commit"
```

5. Create new repository on GitHub using gh CLI
```bash
gh repo create <repo-name> --public --source=. --remote=origin --push
```
- Replace `<repo-name>` with desired repository name
- Use `--private` instead of `--public` for private repos
- Options:
  - `--public` / `--private`: Set visibility
  - `--description "Your description"`: Add repo description
  - `--source=.`: Use current directory as source
  - `--remote=origin`: Set remote name
  - `--push`: Push commits immediately

## Alternative: Manual GitHub + Remote Add

If `gh` CLI is not installed, create repo manually on github.com, then:
// turbo
```bash
git remote add origin https://github.com/<username>/<repo-name>.git
git branch -M main
git push -u origin main
```

## Prerequisites
- Git installed
- GitHub CLI (`gh`) installed for automated creation
- Authenticated with `gh auth login`
