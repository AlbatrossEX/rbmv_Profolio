"""月度调仓回测框架（论文 5.2 节）。

输入：
  returns : DataFrame，index 为日期（日度或月度），列为资产，简单收益率
  rf      : Series，与 returns 同 index 的无风险收益（同频率）
  window  : 估计窗口长度（日度 504，月度 120）
  periods_per_year : 年化因子（日度 252，月度 12）
  universe_fn : 可选，给定调仓日返回当期可投资产列表（S&P 例子用）

每个月末：用最近 window 期超额收益估计年化 mu、Sigma，算各策略目标权重，
按月末收盘调仓；下个月内权重随价格漂移。
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

import numpy as np
import pandas as pd

from . import optimizers as opt

STRATEGIES = ["MV", "RBMV 80/20", "RBMV 50/50", "RBMV 30/70", "Risk Parity", "1/n"]
ALPHAS = {"RBMV 80/20": 0.8, "RBMV 50/50": 0.5, "RBMV 30/70": 0.3}


# ---------------------------------------------------------------- 协方差估计
def sample_cov(x: np.ndarray) -> np.ndarray:
    return np.cov(x, rowvar=False, ddof=1)


def ledoit_wolf_linear(x: np.ndarray) -> np.ndarray:
    """Ledoit-Wolf (2004) 线性收缩到单位阵倍数（稳健性检验用）。"""
    from sklearn.covariance import LedoitWolf
    return LedoitWolf().fit(x).covariance_ * len(x) / (len(x) - 1)


COV_ESTIMATORS = {"sample": sample_cov, "lw_linear": ledoit_wolf_linear}


def target_weights(mu: np.ndarray, sigma: np.ndarray, d: int) -> tuple[dict, dict]:
    """给定年化 mu、Sigma，返回各策略目标权重和诊断信息。"""
    s_minvol = opt.port_vol(opt.min_vol(sigma), sigma)
    sigma_max = max(0.20, s_minvol + 0.02)          # 论文：max{20%, 最小波动 + 2%}
    w_mv = opt.mean_variance(mu, sigma, sigma_max)
    w_rp = opt.risk_budget(sigma)
    out = {"MV": w_mv, "Risk Parity": w_rp, "1/n": np.full(d, 1.0 / d)}
    info = {"sigma_max": sigma_max, "rbmv_failed": []}
    for name, a in ALPHAS.items():
        mu_min = a * mu @ w_mv + (1 - a) * mu @ w_rp
        w = opt.rbmv(mu, sigma, mu_min, sigma_max)
        if w is None:                               # 论文未说明的兜底：退回 RP
            info["rbmv_failed"].append(name)
            w = w_rp
        out[name] = w
    return out, info


@dataclass
class BacktestResult:
    monthly_returns: pd.DataFrame          # 各策略月度收益
    turnover: pd.DataFrame                 # 各调仓日单边换手
    gini: pd.DataFrame                     # 目标权重 Gini
    distance: pd.DataFrame                 # 事前到等风险预算的距离 D
    rf_monthly: pd.Series
    weights: dict = field(default_factory=dict)   # {date: {strategy: Series}}
    failures: int = 0


def run_backtest(
    returns: pd.DataFrame,
    rf: pd.Series,
    window: int,
    periods_per_year: int,
    start: str | None = None,
    end: str | None = None,
    universe_fn: Callable[[pd.Timestamp], list] | None = None,
    cov: str = "sample",
    verbose: bool = True,
) -> BacktestResult:
    returns = returns.sort_index()
    rf = rf.reindex(returns.index).fillna(0.0)
    excess = returns.sub(rf, axis=0)
    cov_fn = COV_ESTIMATORS[cov]

    # 每个月最后一个观测日 = 调仓日
    month_end = returns.groupby(returns.index.to_period("M")).apply(lambda g: g.index[-1])
    rebal_dates = [d for d in month_end.values if returns.index.get_loc(d) + 1 >= window]
    rebal_dates = [pd.Timestamp(d) for d in rebal_dates]
    if start:
        rebal_dates = [d for d in rebal_dates if d >= pd.Timestamp(start)]
    if end:
        rebal_dates = [d for d in rebal_dates if d < pd.Timestamp(end)]
    rebal_dates = rebal_dates[:-1] if rebal_dates[-1] == returns.index[-1] else rebal_dates

    held = {s: pd.Series(dtype=float) for s in STRATEGIES}  # 漂移后的持仓权重
    rets, tos, ginis, dists, rfs, weights = {}, {}, {}, {}, {}, {}
    failures = 0

    for k, t in enumerate(rebal_dates):
        loc = returns.index.get_loc(t)
        assets = universe_fn(t) if universe_fn else list(returns.columns)
        hist = excess.iloc[loc - window + 1: loc + 1][assets].dropna(axis=1)
        assets = list(hist.columns)
        d = len(assets)
        mu = hist.mean().values * periods_per_year
        sigma = cov_fn(hist.values) * periods_per_year

        tw, info = target_weights(mu, sigma, d)
        failures += len(info["rbmv_failed"])
        weights[t] = {s: pd.Series(w, index=assets) for s, w in tw.items()}

        # 下一个持有期：t 之后到下一个月末
        nxt = rebal_dates[k + 1] if k + 1 < len(rebal_dates) else returns.index[-1]
        if nxt == t:
            break
        period = returns.loc[(returns.index > t) & (returns.index <= nxt)]
        month = period.index[-1]
        rfs[month] = float(np.prod(1 + rf.loc[period.index]) - 1)

        for s in STRATEGIES:
            target = weights[t][s]
            prev = held[s]
            all_assets = target.index.union(prev.index)
            tos.setdefault(s, {})[t] = 0.5 * float(
                (target.reindex(all_assets, fill_value=0) - prev.reindex(all_assets, fill_value=0)).abs().sum()
            ) if len(prev) else 1.0
            ginis.setdefault(s, {})[t] = opt.gini(target.values)
            dists.setdefault(s, {})[t] = opt.budget_distance(target.values, sigma)

            # 持有期内权重漂移，NAV 按日复利
            w = target.values.copy()
            r = period[target.index].fillna(0.0).values
            growth = 1.0
            for row in r:
                pr = w @ row
                growth *= 1 + pr
                w = w * (1 + row) / (1 + pr)
            rets.setdefault(s, {})[month] = growth - 1
            held[s] = pd.Series(w, index=target.index)

        if verbose and (k % 24 == 0):
            print(f"  {t.date()}  资产数 {d}  sigma_max {info['sigma_max']:.3f}  "
                  f"RBMV 失败 {info['rbmv_failed'] or '无'}")

    df = lambda x: pd.DataFrame(x)[STRATEGIES]
    return BacktestResult(df(rets), df(tos), df(ginis), df(dists),
                          pd.Series(rfs), weights, failures)


# ---------------------------------------------------------------- 绩效统计
def max_drawdown(r: pd.Series) -> float:
    nav = (1 + r).cumprod()
    nav = pd.concat([pd.Series([1.0]), nav.reset_index(drop=True)])
    return float((1 - nav / nav.cummax()).max())


def summarize(res: BacktestResult) -> pd.DataFrame:
    r = res.monthly_returns
    ex = r.sub(res.rf_monthly.reindex(r.index), axis=0)
    # 第一次建仓的换手（从现金到满仓）不计入平均，和论文"调仓换手"口径一致
    to = res.turnover.iloc[1:]
    stats = pd.DataFrame({
        "Average Return": 12 * r.mean(),
        "Volatility": np.sqrt(12) * r.std(),
        "Sharpe Ratio": np.sqrt(12) * ex.mean() / ex.std(),
        "Monthly Turnover": to.mean(),
        "Target-Weight Gini": res.gini.mean(),
        "Max Drawdown": r.apply(max_drawdown),
        "Avg Distance D": res.distance.mean(),
        "Terminal NAV": (1 + r).prod(),
    }).T
    # 盈亏平衡交易成本（bp），相对 Risk Parity（论文 5.4 节）
    rp = "Risk Parity"
    be = {}
    for s in STRATEGIES:
        dt = to[s].mean() - to[rp].mean()
        be[s] = (r[s].mean() - r[rp].mean()) / (2 * dt) * 1e4 if s not in (rp, "1/n") and dt > 0 else np.nan
    stats.loc["Break-even Cost (bp)"] = pd.Series(be)
    return stats


def format_table(stats: pd.DataFrame) -> pd.DataFrame:
    pct = ["Average Return", "Volatility", "Monthly Turnover", "Max Drawdown"]
    out = stats.copy().astype(object)
    for row in stats.index:
        for c in stats.columns:
            v = stats.loc[row, c]
            if pd.isna(v):
                out.loc[row, c] = "—"
            elif row in pct:
                out.loc[row, c] = f"{v:.2%}"
            elif row in ("Terminal NAV", "Break-even Cost (bp)"):
                out.loc[row, c] = f"{v:,.1f}"
            else:
                out.loc[row, c] = f"{v:.2f}"
    return out
