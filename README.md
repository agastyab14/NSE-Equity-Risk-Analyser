# Measuring and Hedging Downside Risk in an Indian Equity Portfolio

This project measures the downside risk of an equal-weighted portfolio of ten large NSE stocks against the NIFTY 50. Value-at-Risk and Expected Shortfall are estimated with historical, parametric (normal), Monte Carlo and Student-t methods. The VaR models are then backtested on rolling 500-day windows with the Kupiec and Christoffersen tests. Stress tests cover the 2008 financial crisis, the 2016 demonetisation and the 2020 COVID crash. The final part hedges the portfolio's market exposure with NIFTY futures using a rolling beta and measures how much of the risk the hedge removes. All of the analysis is in one notebook, `Risk_Analysis.ipynb`.

## Research question

> How well do standard VaR and Expected Shortfall models measure the downside risk of an NSE equity portfolio, and how much of that risk can a beta hedge with NIFTY futures remove?

## How to run

1. Create and activate a virtual environment (the project was built with Python 3.15):

   ```
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # macOS / Linux
   ```

2. Install the pinned packages:

   ```
   pip install -r requirements.txt
   ```

3. Edit `config.py` if needed. It holds every parameter: the portfolio and its weights, start date, portfolio value, VaR and beta windows, confidence levels and stress scenarios. `RF`, `DIV_YIELD` and `LOT_SIZE` are marked VERIFY; check them against the sources named in their comments before relying on the results.

4. Open `Risk_Analysis.ipynb`, select the `.venv` kernel and run all cells from top to bottom. The notebook downloads prices from Yahoo Finance, creates `data/` and `figures/` if they are missing, and saves every chart to `figures/` as a PNG.

PNG export uses kaleido 1.x, which renders through Google Chrome. If Chrome is not installed, run `plotly_get_chrome` once.

## Repository structure

```
NSE-Equity-Risk-Analyser/
├── Risk_Analysis.ipynb   the analysis: data, risk measures, backtests, stress tests, hedging
├── config.py             all parameters (portfolio, dates, windows, scenarios, rates)
├── requirements.txt      pinned package versions
├── figures/              charts saved by the notebook
├── data/                 prices.csv, written by the notebook (not tracked by git)
└── README.md
```

## Key results

From the run on 2 December 2026, using Yahoo Finance data from 18 September 2007 to 2 December 2026 and a portfolio value of ₹10 lakh. A rerun on a later date downloads newer data, so these numbers will move slightly.

| Measure | Result |
|---|---|
| Historical VaR, 99%, 1-day | ₹40,254 |
| Historical ES, 99%, 1-day | ₹55,030 |
| 99% VaR exceptions, historical (4,211 backtest days, 7 Oct 2009 to 2 Dec 2026) | 47 vs 42.1 expected |
| 99% VaR exceptions, normal | 51 vs 42.1 expected |
| 99% VaR exceptions, EWMA-normal | 60 vs 42.1 expected |
| CAPM β (Newey–West errors) | 1.063 |
| CAPM R² | 0.909 |
| Hedge effectiveness, rolling hedge | 0.915 |
| ES 99% reduction, rolling hedge [95% block-bootstrap CI] | 0.750 [0.688, 0.793] |
| Max drawdown, unhedged vs rolling hedge (from 23 Sep 2008) | -43.6% vs -14.0% |
