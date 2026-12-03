# Optional take-home practice

These are optional. They follow on from the deep dive session, for anyone who wants hands-on practice. Do them in order: each one builds on the last. Nothing is graded or handed in.

| # | Take-home | Time | You'll end up with |
|---|---|---|---|
| 1 | [Containerise a service](01-containerise-a-service/) | about 45 min | A service running in a container you built |
| 2 | [Break the build](02-break-the-build/) | about 45 min | A pull request whose check went red, then green |
| 3 | [Run both services with Compose](03-run-both-with-compose/) | about 30 min | Two containers talking to each other |
| 4 | [Add CI to your own project](04-ci-for-your-own-project/) | about 1 hour | A green CI run on your own code |

There's also a short warm-up from the session, [spot the bugs](00-warm-up-spot-the-bug/), if you want to try it again.

## Before you start

1. Sign in to GitHub. Make sure your email address is verified, or GitHub Actions won't run.
2. On the starter repo's page, click **Use this template**, then **Create a new repository** under your own account.
3. In your new repo, click **Code**, then **Codespaces**, then **Create codespace on main**.

A codespace is a computer in the cloud that opens in your browser. This one comes with Python, Node and Docker installed, so you don't need to install anything on your laptop. The first one takes a few minutes to start.

Check everything works by running this in the codespace's terminal:

```bash
make train test
```

You should see the tests pass for both services.

## Pick a track

Each take-home has a **Python track** (`services/sentiment-model`) and a **JavaScript track** (`services/api-gateway`). Pick the one you use day to day. If you finish early, try the other one.

## Stuck?

1. Read the error message from the top. The first error is usually the real one.
2. Check the "Stuck?" section of the take-home.
3. Compare with the reference answers in [`solutions/`](../solutions/). Try on your own first: you learn more from fixing it than from copying it.
4. Ask in the group. Paste the command you ran and the full error.
