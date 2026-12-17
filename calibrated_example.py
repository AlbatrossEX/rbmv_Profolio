"""复现论文第 3、4 节的 5 资产标定例子（表 1 与图 4），用来检验优化器是否写对。

运行：python calibrated_example.py
论文表 1 的目标值：
  1/n        9.20%  8.49%  Sharpe 1.083  wGini 0.000  rGini 0.238
  MinVol     5.80%  6.51%  Sharpe 0.890  wGini 0.568  rGini 0.568
  RiskParity 8.11%  7.48%  Sharpe 1.084  wGini 0.184  rGini 0.000
  Tangency  10.66%  8.62%  Sharpe 1.236  wGini 0.533  rGini 0.624
"""
import numpy as np
import pandas as pd
import cvxpy as cp

from rbmv.optimizers import (min_vol, risk_budget, rbmv, mean_variance, gini,
                             risk_shares, port_vol, budget_distance)

MU = np.array([0.05, 0.12, 0.09, 0.05, 0.15])
S = np.array([0.10, 0.20, 0.15, 0.08, 0.13])
C = np.array([
    [1.00, 0.20, 0.40, 0.25, 0.50],
    [0.20, 1.00, -0.20, 0.40, 0.60],
    [0.40, -0.20, 1.00, -0.10, 0.30],
    [0.25, 0.40, -0.10, 1.00, 0.30],
    [0.50, 0.60, 0.30, 0.30, 1.00],
])
SIGMA = np.diag(S) @ C @ np.diag(S)


def frontier_portfolio(mu_target):
    w = cp.Variable(5, nonneg=True)
    cp.Problem(cp.Minimize(cp.quad_form(w, SIGMA)),
               [cp.sum(w) == 1, MU @ w >= mu_target]).solve(solver="CLARABEL")
    return np.maximum(w.value, 0) / np.maximum(w.value, 0).sum()


def describe(name, w):
    r, s = MU @ w, port_vol(w, SIGMA)
    return dict(portfolio=name, ret=r, vol=s, sharpe=r / s,
                weight_gini=gini(w), risk_gini=gini(risk_shares(w, SIGMA)))


def main():
    w_mv0 = min_vol(SIGMA)
    w_rp = risk_budget(SIGMA)
    # 切点组合：在 300 个前沿组合里取夏普最高者（同论文）
    grid = np.linspace(MU @ w_mv0, MU.max() - 1e-6, 300)
    front = [frontier_portfolio(m) for m in grid]
    w_tan = max(front, key=lambda w: (MU @ w) / port_vol(w, SIGMA))
    rows = [describe("1/n", np.full(5, 0.2)), describe("Minimum volatility", w_mv0),
            describe("Risk Parity", w_rp), describe("Tangency", w_tan)]
    print("表 1 复现：")
    print(pd.DataFrame(rows).round(4).to_string(index=False))

    # 图 4：RBMV 路径 vs 线性插值（sigma_max = 10%）
    w_10 = mean_variance(MU, SIGMA, 0.10)
    mins = np.linspace(MU @ w_rp, MU @ w_10, 35)
    print("\n图 4 复现（部分点）：mu_min, RBMV 波动, RBMV 的 D, 插值的 D")
    for m in mins[::5].tolist() + [mins[-2]]:
        w = rbmv(MU, SIGMA, m, 0.10)
        t = (m - MU @ w_rp) / (MU @ w_10 - MU @ w_rp)
        w_lin = (1 - t) * w_rp + t * w_10
        if w is None:
            print(f"{m:.4f}  不可行")
            continue
        print(f"{m:.4f}  {port_vol(w, SIGMA):.4f}  {budget_distance(w, SIGMA):.4f}"
              f"  {budget_distance(w_lin, SIGMA):.4f}")


if __name__ == "__main__":
    main()
