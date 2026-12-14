# Stock Portfolio Analyzer

Week 1 project for Mastering Agentic AI — Path A: Data Analysis with Vibe Coding.

A Python Streamlit dashboard built with pandas and Plotly using AI-assisted development in Cursor.

## Features

- Total invested, current value, profit or loss, and overall return.
- Holdings table sorted by profit, loss, or ticker.
- Sector allocation donut chart and profit or loss bar chart.

## Run on macOS

From the project folder, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed in the terminal. Press Control+C to stop.

## Files

- `app.py`: dashboard and calculations.
- `portfolio.csv`: sample holdings and fictional USD prices.
- `requirements.txt`: Python dependencies.

## Calculations

Invested amount = shares × average purchase price. Current value = shares × current price. Profit or loss = current value − invested amount. Return = profit or loss ÷ invested amount × 100. Overall return uses portfolio totals.

All holdings and prices are simulated for educational use. The app does not fetch live market data. CSV comment lines beginning with `#` are ignored.
