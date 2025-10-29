# eToro Trading Automation (personal notes)

A small collection of personal Selenium/undetected_chromedriver scripts for experimenting with automating interactions on the eToro web platform, focused on monitoring and placing simulated EURUSD trades using simple peak/dip heuristics.

Purpose
-------
This repository is an experimental playground for me to prototype web-driven trading ideas and UI automation patterns.

What it is
---------
- A few short Python scripts that log into eToro (real or virtual), switch accounts, read price text from the watchlist, and attempt to place/cancel trades through the web UI.
- The code is intentionally minimal and exploratory: quick heuristics for detecting local peaks and dips drive buy/sell logic.

Key files
---------
- `etoro_10min.py`  — short-interval variant that checks prices often and uses a gradient-based dip/peak strategy.
- `etoro.py`        — the main/older script with similar strategy and slightly different timing and DOM interactions.
- `new etoro.py`    — a refactored class-based attempt (`Selenitoro`) that centralizes login, navigation, randomized delays, and safer order placement helpers.

Notes & caveats
---------------
- This is for personal experimentation. The scripts directly interact with a live web UI and are fragile: DOM changes on eToro will break them quickly.
- No production safety, error handling, or rate-limiting is implemented. Treat this as a lab, not a deployable trading system.
- Credentials are intentionally left out of source control. Use local environment variables or a secure vault if you ever re-enable automation.

Tech stack
----------
- Python 3
- Selenium + undetected_chromedriver

Future ideas
------------
- Add structured logging and small unit tests for parsing utilities.
- Replace brittle XPath usage with more resilient selectors and add retries/timeouts.
- Add a local simulator or replay mode so I can iterate without hitting the real site.

Disclaimer
----------
For my personal use only. Not intended as trading advice or a turnkey automation product.
