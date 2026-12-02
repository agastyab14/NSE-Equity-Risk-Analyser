# Edit this file to analyse a different portfolio.
# Weights can be in any units; they are rescaled to sum to 1.

PORTFOLIO = {
    "ICICIBANK.NS": 10, "KOTAKBANK.NS": 10, "BHARTIARTL.NS": 10,
    "HDFCBANK.NS": 10,  "SBIN.NS": 10,      "INFY.NS": 10,
    "ITC.NS": 10,       "AXISBANK.NS": 10,  "RELIANCE.NS": 10,
    "LT.NS": 10,
}
BENCHMARK = "^NSEI"
START = "2007-01-01"
V = 10_00_000
HEDGE_NOTIONAL = 1_00_00_000
VAR_WINDOW, BETA_WINDOW = 500, 252
ALPHAS = [0.95, 0.99]
SEED = 42
RF = 0.0557  # annual; 91-day T-bill yield, VERIFY on RBI DBIE and note the date

N_SIMS = 10_000
LAMBDA = 0.94
SCENARIOS = {
    "GFC 2008": ("2008-01-01", "2009-03-31"),
    "Demonetisation 2016": ("2016-11-01", "2016-12-31"),
    "COVID 2020": ("2020-02-01", "2020-04-30"),
}
SHOCK, TARGET_LOSS = -0.10, 1_50_000
DIV_YIELD = 0.012  # illustrative; VERIFY against the NIFTY 50 dividend yield published by NSE Indices
LOT_SIZE = 75  # illustrative; VERIFY against current NSE F&O contract specifications
BREAK_DATES = ["2008-09-15", "2020-03-01"]
BOOT_B, BLOCK_LEN = 2000, 20
