# Risk-Budgeted Mean-Variance (RBMV) Portfolios: A Replication

A Python replication of **"Risk-Budgeted Mean-Variance Portfolios"** by Bernardo Freitas Paulo da Costa, Raul Riva and Rodrigo Targino (FGV, version of October 2026).

The paper proposes a portfolio that sits between two classic extremes:

| Approach | Uses expected returns? | Controls how risk is shared? | Typical problem |
| --- | --- | --- | --- |
| Mean-variance (MVO) | Yes | No | Concentrated, unstable weights, high turnover |
| Risk parity / risk budgeting (RP) | No | Yes | Ignores any return forecast |
| **RBMV** | **Yes** | **Yes** | Convex, unique solution, nests RP as a special case |

This repo implements all four optimizers from scratch with `cvxpy`, reproduces the paper's calibrated five-asset example exactly, and provides the monthly-rebalanced backtest engine for the paper's three empirical examples.

> Code comments and console output are in Chinese; function names, the CLI and this README are in English.

---

## The model in one minute

**Risk budgeting.** Each asset's share of portfolio risk is

```math
\mathrm{RS}_i(w) = \frac{w_i\,(\Sigma w)_i}{w^\top \Sigma w}, \qquad \sum_i \mathrm{RS}_i = 1 .
```

A risk-budget portfolio makes the shares equal to target budgets $b_i$ (risk parity is $b_i = 1/d$). Following Proposition 1 of the paper it is found by solving a convex problem and normalizing:

```math
\min_{v > 0}\; v^\top \Sigma v \quad \text{s.t.} \quad \sum_i b_i \log v_i \ge 0, \qquad w = v / \textstyle\sum_i v_i .
```

**RBMV** (Definition 3) adds a return floor and a volatility cap to the same problem:

```math
\begin{aligned}
\min_{v > 0}\quad & v^\top \Sigma v \\
\text{s.t.}\quad & \textstyle\sum_i b_i \log v_i \ge 0 && \text{(risk-budget structure)}\\
& \mu^\top v \ge \mu_{\min} \textstyle\sum_i v_i && \text{(minimum expected return)}\\
& \sqrt{v^\top \Sigma v} \le \sigma_{\max} \textstyle\sum_i v_i && \text{(maximum volatility)}
\end{aligned}
```

The return floor interpolates between risk parity and mean-variance:

```math
\mu_{\min} = \alpha\,\mu^\top w_{\mathrm{MV}} + (1-\alpha)\,\mu^\top w_{\mathrm{RP}}, \qquad \alpha \in \{0.8,\ 0.5,\ 0.3\}.
```

How far a portfolio strays from its risk budget is measured by the distance

```math
D(w) = \lVert \mathrm{RS}(w) - b \rVert_2 ,
```

and plotting $D$ against $\mu_{\min}$ gives the paper's "cost curve": how much risk diversification you give up per extra unit of expected return.

---

## What is replicated

| Paper section | Script | Status |
| --- | --- | --- |
| §3–4 calibrated 5-asset example (Table 1, Figure 4) | `calibrated_example.py` | ✅ Table 1 matches to every reported digit |
| §5 Example 3: multi-asset ETFs (SPY, IWM, IEF, TLT, GLD, GSG), 2008-08 → 2026-07 | `run_backtest.py etf` | Implemented, downloads data from Yahoo Finance |
| §5 Example 2: Fama-French 10 industries + market, 1946-02 → 2026-06 | `run_backtest.py industry` | Implemented, downloads data from Ken French's library |
| §5 Example 1: 50 largest S&P 500 stocks | `run_backtest.py sp500 --crsp file.csv` | Implemented, needs your own CRSP extract (WRDS) |
| Robustness: Ledoit-Wolf shrinkage | `--cov lw_linear` | Linear shrinkage only (the paper also uses the 2020 nonlinear version) |

### Calibrated example (Table 1)

Output of `python calibrated_example.py`, identical to the paper's Table 1:

| Portfolio | Expected return | Volatility | Sharpe | Weight Gini | Risk Gini |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1/n | 9.20% | 8.49% | 1.083 | 0.000 | 0.238 |
| Minimum volatility | 5.80% | 6.51% | 0.890 | 0.568 | 0.568 |
| Risk parity | 8.11% | 7.48% | 1.084 | 0.184 | 0.000 |
| Tangency | 10.66% | 8.62% | 1.236 | 0.533 | 0.624 |

The script also traces Figure 4 (volatility cap of 10%): along the RBMV path the distance $D$ stays well below that of a naive linear blend of the RP and MVO weights at every return target, e.g. at $\mu_{\min} = 9.92\%$, $D_{\text{RBMV}} = 0.25$ versus $D_{\text{blend}} = 0.37$.

### Empirical examples

The backtest engine is complete and tested end-to-end on synthetic data (`run_backtest.py synthetic`). Results on the real ETF and industry data will be added here once they are compared against the paper's Table 2.

---

## Backtest design (follows §5.2 of the paper)

- **Rebalancing:** monthly, at the last observation of each month. Weights drift with prices inside the month.
- **Estimation:** annualized sample mean and covariance of **excess** returns over the last 504 daily (Examples 1 and 3) or 120 monthly (Example 2) observations. No tuning, no shrinkage in the baseline.
- **MVO:** maximize expected return subject to a volatility cap, with $\sigma_{\max} = \max\{20\%,\ \sigma_{\text{min-vol}} + 2\%\}$.
- **Risk parity:** equal budgets $b_i = 1/d$.
- **RBMV:** the three return floors $\alpha = 0.8,\ 0.5,\ 0.3$ (labelled 80/20, 50/50, 30/70), same $\sigma_{\max}$ as MVO.
- **Benchmarks:** 1/n.
- **Metrics:** annualized return, volatility and Sharpe ratio; monthly turnover $\tfrac12 \sum_i \lvert w_i^{\text{target}} - w_i^{\text{drifted}} \rvert$; Gini of target weights; maximum drawdown; average distance $D$; and the break-even transaction cost against risk parity

```math
c^\ast = \frac{\bar r_s - \bar r_{\mathrm{RP}}}{2\,(\bar\tau_s - \bar\tau_{\mathrm{RP}})} ,
```

  where $\bar r$ is average return and $\bar\tau$ is average turnover.

### Assumptions the paper leaves open

1. If RBMV is infeasible or the solver fails, the strategy falls back to the risk-parity weights for that month. The number of fallbacks is printed at the end of each run.
2. The initial investment (cash to fully invested) is excluded from average turnover.
3. Example 1 universe: a company without a complete return history over the estimation window is skipped and the next-largest company is used.
4. Example 1 data are aggregated to the company level (share classes combined, weighted by previous-day market cap). The expected CSV format is documented in `rbmv/data.py`.
5. Only linear Ledoit-Wolf shrinkage is implemented for the robustness check.

---

## Installation

Python 3.10 or newer.

```bash
git clone https://github.com/AlbatrossEX/rbmv_Profolio.git
cd rbmv_Profolio
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python calibrated_example.py                    # check the optimizers against Table 1 (offline, seconds)
python run_backtest.py synthetic                # offline smoke test of the full backtest pipeline
python run_backtest.py etf                      # Example 3: 6 ETFs (downloads from Yahoo Finance)
python run_backtest.py industry                 # Example 2: FF 10 industries + market (downloads from Ken French)
python run_backtest.py sp500 --crsp my.csv      # Example 1: needs a CRSP extract, see rbmv/data.py
python run_backtest.py etf --cov lw_linear      # robustness: Ledoit-Wolf linear shrinkage
```

Each run writes to `output/`:

- `<example>_<cov>_summary.csv`: the performance table
- `<example>_<cov>_monthly_returns.csv`, `_turnover.csv`, `_distance.csv`: time series per strategy
- `<example>_<cov>_charts.png`: NAV (log scale), drawdown and the distance $D$

Downloaded data are cached in `data/`.

---

## Repository structure

```
.
├── rbmv/
│   ├── optimizers.py        # min-vol, MVO, risk budgeting, RBMV; risk shares, distance D, Gini
│   ├── backtest.py          # rolling estimation, target weights, drift, turnover, performance stats
│   └── data.py              # Ken French and Yahoo downloaders, CRSP loader, S&P 500 universe
├── calibrated_example.py    # §3–4 five-asset example (Table 1, Figure 4)
├── run_backtest.py          # §5 empirical examples (CLI)
├── Paper/                   # reading notes on the paper
├── scripts/readme_guard.py  # Claude Code hook that keeps this README in sync with the code
├── .githooks/pre-commit     # warns when code changes are committed without a README update
└── requirements.txt
```

## Tech stack

`numpy`, `pandas`, `cvxpy` with the `Clarabel` conic solver (SCS as fallback), `scikit-learn` (Ledoit-Wolf), `yfinance`, `matplotlib`.

## Reference

Freitas Paulo da Costa, B., Riva, R. and Targino, R. *Risk-Budgeted Mean-Variance Portfolios.* Working paper, FGV EMAp / FGV EPGE, October 2026.

This is an independent replication for learning purposes and is not affiliated with the authors. The paper itself is not redistributed here.
