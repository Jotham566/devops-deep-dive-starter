# Lab 2: break the build (30 minutes, pairs)

1. Copy [ci.yml](ci.yml) to `.github/workflows/ci.yml` at the root of the repo, and fill in the TODOs for your track.
2. Commit and push to `main`. Open the **Actions** tab and watch it go green.
3. Create a branch, break something on purpose, and open a pull request:
   - Python: in `services/sentiment-model/tests/test_api.py`, change `"positive"` to `"Positive"`
   - JavaScript: in `services/api-gateway/src/utils.js`, change `"UGX "` to `"USh "`
4. Watch the check on your pull request go red. Open the log and find the failing line.
5. Fix it, push again, and merge once it's green.

**Actions didn't start?** Check the file is in `.github/workflows/` at the repo root, and check the YAML indentation.

The full pipeline, with image builds and a security scan, is in [solutions/.github/workflows/ci.yml](../../solutions/.github/workflows/ci.yml).
