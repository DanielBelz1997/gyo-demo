# Gyo demo

A small full-stack app (FastAPI + Alembic + React Query) with [Gyo](https://github.com/DanielBelz1997) installed in its CI.

On every pull request, the `Gyo card` workflow posts one card that says what the PR really changes: doors (who can reach what), data (migrations), contracts (API fields), destinations (outside services), packages, UI and tests. Every line points at the code. No AI: the same PR always gives the same card.

Open the pull requests in this repo to see it.

`.github/actions/gyo/bin/gyo` is a pinned demo build of Gyo; the action checks its SHA-256 before running it.
