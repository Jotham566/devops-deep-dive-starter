# Spot the bugs: this Dockerfile builds and runs, but it has at least five problems.
# Find them with your partner. Answers are in the session.

FROM python:latest
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
ENV OPENAI_API_KEY=sk-live-1234567890abcdef
EXPOSE 8000
CMD uvicorn app.main:app --host 0.0.0.0
