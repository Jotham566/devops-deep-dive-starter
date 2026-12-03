# Warm-up: spot the bugs (3 minutes, pairs)

The [Dockerfile](Dockerfile) in this folder builds and runs, but it has at least five problems.

Find them with your partner. Think about:

- What happens when the base image publishes a new version?
- What gets rebuilt when you change one line of code?
- What ends up inside the image that shouldn't?
- Which user does the app run as?

Compare with [the reference Dockerfile](../../solutions/services/sentiment-model/Dockerfile) once we've gone through the answers.
