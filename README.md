# Bot Detector Demo

A small Flask teaching app shows how a hidden field contributes to form screening. The results panel explains the signal and its limits. Autofill can trigger a false positive.

## Run locally

From the repository root, run

```sh
cd Bot-Detector-demo
python -m pip install -r requirements.txt
python app.py
```

Open [the form](http://127.0.0.1:5000). Use a fictional display name. The app renders the result without storing submissions.

## Check the behavior

Run `python bot_test.py`. The suite uses the in-process Flask client, so it can run without a server. It verifies keyboard navigation, escaped names, the flagged state and request limits.

| Result | HTTP status |
|---|---:|
| Accepted sample | 200 |
| Invalid name | 400 |
| Flagged sample | 403 |
| Form larger than 16 KiB | 413 |
