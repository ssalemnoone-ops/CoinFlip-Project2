# Coin Toss with Session Statistics

A Python coin-toss game with terminal and Streamlit interfaces. This iteration extends the [original project](https://github.com/ssalemnoone-ops/Coin-Flip-Project-1) with outcome history and running totals.

## Features

- Simulated heads/tails outcomes with immediate guess feedback.
- Terminal interface with color output, toss history, and final heads/tails totals.
- Streamlit interface with session-based history, heads/tails counts, and win/loss counts.
- Reset control in the web interface.

## Run locally

Requires Python 3. Clone this repository and open its folder.

**Terminal**
```bash
cd "Project 2 - coin toss 2"
python3 coin_toss_2_terminal.py
```

**Web interface** — from the repository root:
```bash
python3 -m pip install -r requirements.txt
python3 -m streamlit run "Project 2 - coin toss 2/web_2.py"
```

## Project structure

All application files are in `Project 2 - coin toss 2/`.

| File | Purpose |
| --- | --- |
| `game_logic_2.py` | Shared random coin-toss function |
| `coin_toss_2_terminal.py` | Terminal interaction and session totals |
| `web_2.py` | Streamlit interface and session state |

## Technical focus

Random sampling, incremental counting, list-based history, and state management across Streamlit interactions.

## Scope

An introductory probability simulation. Session data is held in memory; it is not saved to a database. This project does not implement trading, financial forecasting, or statistical inference.
