# Beep Job Feed API

A Python API for searching the starter job feed by city and title. It returns fresher roles by default, newest first.

## Run locally

    python api.py

Open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst` in your browser. No extra packages are needed to run the API.

## Run tests

    python -m pip install pytest
    python -m pytest -q

All three starter tests pass. See `NOTES.md` for what changed.