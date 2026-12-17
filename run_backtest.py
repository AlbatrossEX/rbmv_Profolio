"""运行论文第 5 节的三个实证例子。

用法：
  python run_backtest.py etf                       # 例 3，多资产 ETF（2008.08–）
  python run_backtest.py industry                  # 例 2，FF 10 行业 + 市场（1946.02–2026.06）
  python run_backtest.py sp500 --crsp my_crsp.csv  # 例 1，需要 CRSP 数据
  python run_backtest.py synthetic                 # 不联网的模拟数据，用来检查流程
  加 --cov lw_linear 做 Ledoit-Wolf 线性收缩的稳健性检验

结果写到 output/<例子>_<协方差>_*.csv，并画净值、回撤、距离 D 三张图。
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from rbmv.backtest import run_backtest, summarize, format_table
from rbmv import data

OUT = Path(__file__).resolve().parent / "output"


def synthetic():
    rng = np.random.default_rng(0)
    idx = pd.bdate_range("2010-01-01", "2016-12-31")
    d = 6
    vol = np.array([0.18, 0.22, 0.07, 0.14, 0.17, 0.22]) / np.sqrt(252)
    mu = np.array([0.08, 0.09, 0.03, 0.04, 0.05, 0.02]) / 252
    corr = 0.3 * np.ones((d, d)) + 0.7 * np.eye(d)
    cov = np.outer(vol, vol) * corr
    r = rng.multivariate_normal(mu, cov, len(idx))
    rets = pd.DataFrame(r, index=idx, columns=data.ETF_TICKERS)
    return rets, pd.Series(0.0, index=idx), dict(window=504, periods_per_year=252)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("example", choices=["etf", "industry", "sp500", "synthetic"])
    p.add_argument("--cov", default="sample", choices=["sample", "lw_linear"])
    p.add_argument("--crsp", help="例 1 的 CRSP 公司日度数据 CSV")
    args = p.parse_args()

    kw, uni = {}, None
    if args.example == "etf":
        rets, rf = data.etf_data()
        kw = dict(window=504, periods_per_year=252, start="2008-07-01", end="2026-08-01")
    elif args.example == "industry":
        rets, rf = data.industry_data()
        kw = dict(window=120, periods_per_year=12, start="1946-01-01", end="2026-07-01")
    elif args.example == "sp500":
        if not args.crsp:
            p.error("例 1 需要 --crsp 指向 CRSP 数据，见 rbmv/data.py 的 sp500_data 说明")
        rets, cap, member = data.sp500_data(args.crsp)
        rf = data.french_factors("daily")["RF"].reindex(rets.index).fillna(0.0)
        uni = data.sp500_universe_fn(rets, cap, member)
        kw = dict(window=504, periods_per_year=252, start="1946-01-01", end="2024-01-01")
    else:
        rets, rf, kw = synthetic()

    print(f"运行 {args.example}（协方差：{args.cov}）...")
    res = run_backtest(rets, rf, universe_fn=uni, cov=args.cov, **kw)
    stats = summarize(res)
    r = res.monthly_returns
    print(f"\n回测区间 {r.index[0]:%Y-%m} 至 {r.index[-1]:%Y-%m}，共 {len(r)} 个月；"
          f"RBMV 求解失败（退回 RP）次数：{res.failures}\n")
    print(format_table(stats).to_string())

    OUT.mkdir(exist_ok=True)
    tag = f"{args.example}_{args.cov}"
    stats.to_csv(OUT / f"{tag}_summary.csv")
    r.to_csv(OUT / f"{tag}_monthly_returns.csv")
    res.turnover.to_csv(OUT / f"{tag}_turnover.csv")
    res.distance.to_csv(OUT / f"{tag}_distance.csv")
    plot(res, tag)
    print(f"\n结果已保存到 {OUT}")


def plot(res, tag):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    r = res.monthly_returns
    nav = (1 + r).cumprod()
    fig, ax = plt.subplots(3, 1, figsize=(10, 11), sharex=False)
    nav.plot(ax=ax[0], logy=True, title="NAV (log scale)")
    (nav / nav.cummax() - 1).plot(ax=ax[1], title="Drawdown", legend=False)
    res.distance.rolling(6).mean().plot(ax=ax[2], title="Distance to equal risk budget D (6-month avg)", legend=False)
    for a in ax:
        a.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / f"{tag}_charts.png", dpi=120)


if __name__ == "__main__":
    main()
