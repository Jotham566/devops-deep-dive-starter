# Assignment 2: break the build

**Time:** about 45 minutes
**Hand in:** a link to a pull request whose check went red, then green

## What you'll learn

- How to write a **GitHub Actions workflow** that lints and tests your code on every push and pull request.
- What a **failing check** looks like on a pull request, and how to read its log to find the problem.

## Words you'll need

| Word | Meaning |
|---|---|
| CI (continuous integration) | Automatically checking every change: lint, test, build. On a clean machine, every time |
| Workflow | A YAML file in `.github/workflows/` that tells GitHub Actions what to run and when |
| Trigger | The event that starts a workflow, such as a push or a pull request (`on:` in the file) |
| Job | A group of steps that runs on one fresh machine, called a runner |
| Step | One action or command inside a job. Steps run in order |
| Lint | A tool that checks code for style problems and obvious mistakes, without running it |
| Branch | A separate line of work, so you can change code without touching `main` |
| Pull request | A request to merge a branch into `main`. Checks run on it and teammates review it |

## Steps

### 1. Write the workflow

Copy [ci.yml](ci.yml) to `.github/workflows/ci.yml` at the **root** of your repo. GitHub only looks in that exact folder.

```bash
mkdir -p .github/workflows
cp assignments/02-break-the-build/ci.yml .github/workflows/ci.yml
```

Then fill in the TODOs for your track.

YAML tips:

- Indentation matters, and it must be spaces, not tabs.
- `key: value` sets a value. A line starting with `- ` is one item in a list.

### 2. Push and watch it go green

```bash
git add .github
git commit -m "Add CI workflow"
git push
```

Open the **Actions** tab of your repo on GitHub. You'll see your workflow running. Click into it to watch each step. Wait for a green tick.

### 3. Break it on a branch

Create a branch and make a deliberate mistake:

```bash
git checkout -b break-the-build
```

- Python: in `services/sentiment-model/tests/test_api.py`, change `"positive"` to `"Positive"`.
- JavaScript: in `services/api-gateway/src/utils.js`, change `"UGX "` to `"USh "`.

```bash
git commit -am "Change the label"
git push -u origin break-the-build
```

On GitHub, open a pull request from `break-the-build` into `main`.

### 4. Read the red check

The check on your pull request will fail. Click **Details** and find:

1. Which job failed
2. Which step failed
3. The line that says what was **expected** and what was **received**

### 5. Fix it and merge

Undo your change, commit and push to the same branch. The check runs again and goes green. Then merge the pull request.

Hand in the link to the pull request. It shows both the red and the green runs.

## Check your work

- [ ] Your workflow runs on both `push` to `main` and `pull_request`.
- [ ] You can point to the exact line in the log that explains the failure.
- [ ] The pull request ends green and merged.

## Stuck?

- **Nothing appears in the Actions tab.** The file isn't in `.github/workflows/` at the repo root, or your email isn't verified on GitHub.
- **"Invalid workflow file".** Usually indentation. Compare yours with [the reference](../../solutions/.github/workflows/ci.yml) line by line.
- **The job fails at "install".** Check the `working-directory` points at your service's folder.

## Going further

Look at [the full reference workflow](../../solutions/.github/workflows/ci.yml). It adds a third job that builds the Docker images and scans them for known vulnerabilities, and it only runs once both test jobs pass. Can you work out which line makes it wait?
