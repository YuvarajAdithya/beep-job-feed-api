# Beep Job Feed API

A Python API for searching the starter job feed by city and title. It returns fresher roles by default, newest first.

## Live demo

[Try the Pune analyst search on Render](https://beep-job-feed-api-lh1d.onrender.com/jobs?city=Pune&q=analyst). The free instance can take about a minute to wake up after inactivity.

## Run locally

    python api.py

Open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst` in your browser. No extra packages are needed to run the API.

## Run tests

    python -m pip install pytest
    python -m pytest -q

All three starter tests pass. See `NOTES.md` for what changed.
