# Assignment 4: add CI to your own project

**Time:** about 1 hour
**Hand in:** a link to a green Actions run in your own project (your Turing project, your Refactory apprenticeship project, or a portfolio project)

## What you'll learn

How to take what you did in assignment 2 and apply it to real code that you'll keep working on. This is the part that sticks.

## Steps

### 1. Pick the checks

Start small. Every project can have these two:

| Check | Python | JavaScript |
|---|---|---|
| Lint | `ruff check .` | `npm run lint` (add ESLint if the project has none) |
| Test | `pytest` | `npm test` |

No tests yet? Write one. Even a single test that calls your main function and checks the result is worth having.

### 2. Add the workflow

Create `.github/workflows/ci.yml` in your project. Start from your assignment 2 workflow and change:

- `working-directory` to wherever your code lives
- the install command, if your project uses something else (for example `pip install -r requirements.txt`, or `npm ci`)

### 3. Push and get it green

Push, open the **Actions** tab, and fix whatever fails. It's normal for the first run to fail on a real project: tests that only passed on your laptop, a missing dependency in `requirements.txt`, a lint rule you've been breaking. That's CI doing its job.

### 4. Protect main (if it's your repo)

In your repo, go to **Settings**, then **Branches**, then add a rule for `main`: require a pull request and require your CI check to pass. Now nobody can merge red code. That includes you.

## Check your work

- [ ] The workflow runs on pushes and pull requests.
- [ ] It lints and tests.
- [ ] The latest run on `main` is green.

## Going further

- Add a Dockerfile to your project, like in assignment 1, and a job that builds it.
- Add [Dependabot](../../solutions/.github/dependabot.yml) to get pull requests when your dependencies need updating.
