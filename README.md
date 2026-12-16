# PhishGuard
Phishing URL detector: Flask, SQLite, HTML/CSS/JavaScript.

## Run (Python 3.9+)
Windows:
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python app.py

macOS / Linux:
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python app.py

Open :- http://127.0.0.1:5000/

## Scoring
0-29 Safe, 30-59 Suspicious, 60-100 Phishing. Rules are in detector.py.

## Limitations
Heuristics can give false positives and miss real attacks. The brand list
and blocklist are small samples. Built for learning, not production use.

## Problem statement (Online Safety)
Users often fail to identify phishing websites, leading to data theft and scams.

## Pages
/ scanner and dashboard, /learn real vs fake, /quiz, /tips
