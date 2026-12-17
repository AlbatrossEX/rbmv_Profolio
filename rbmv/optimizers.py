"""组合优化：最小波动、MVO、风险预算（RP）、RBMV。

全部是凸问题，用 cvxpy + Clarabel 求解。
输入的 mu、sigma 都应是"年化"的超额收益均值和协方差矩阵。
"""
from __future__ import annotations

import numpy as np
import cvxpy as cp

SOLVER = "CLARABEL"


def _chol(sigma: np.ndarray) -> np.ndarray:
    """返回 L，满足 sigma = L @ L.T（必要时加一点对角扰动保证正定）。"""
    sigma = 0.5 * (sigma + sigma.T)
    try:
        return np.linalg.cholesky(sigma)
    except np.linalg.LinAlgError:
        eps = 1e-10 * np.trace(sigma) / len(sigma)
        return np.linalg.cholesky(sigma + eps * np.eye(len(sigma)))


def _solve(prob: cp.Problem) -> None:
    try:
        prob.solve(solver=SOLVER)
    except cp.SolverError:
        prob.solve(solver="SCS", eps=1e-9, max_iters=200000)


def _normalize(x: np.ndarray) -> np.ndarray:
    x = np.maximum(np.asarray(x, dtype=float).ravel(), 0.0)
    return x / x.sum()


# ---------------------------------------------------------------- 基础指标
def port_vol(w: np.ndarray, sigma: np.ndarray) -> float:
    return float(np.sqrt(w @ sigma @ w))


def risk_shares(w: np.ndarray, sigma: np.ndarray) -> np.ndarray:
    """归一化风险贡献 RC_i / sigma_p = w_i (Σw)_i / (w'Σw)，和为 1。"""
    sw = sigma @ w
    return w * sw / (w @ sw)


def budget_distance(w: np.ndarray, sigma: np.ndarray, b: np.ndarray | None = None) -> float:
    """论文的 D：风险占比到风险预算的 L2 距离。"""
    if b is None:
        b = np.full(len(w), 1.0 / len(w))
    return float(np.linalg.norm(risk_shares(w, sigma) - b))


def gini(x: np.ndarray) -> float:
    """论文脚注 3 的（未调整）Gini：sum_i sum_j |x_i - x_j| / (2 n sum x)。"""
    x = np.abs(np.asarray(x, dtype=float))
    n = len(x)
    return float(np.abs(x[:, None] - x[None, :]).sum() / (2 * n * x.sum()))


# ---------------------------------------------------------------- 组合
def min_vol(sigma: np.ndarray) -> np.ndarray:
    """长仓满仓最小波动组合。"""
    d = len(sigma)
    L = _chol(sigma)
    w = cp.Variable(d, nonneg=True)
    prob = cp.Problem(cp.Minimize(cp.sum_squares(L.T @ w)), [cp.sum(w) == 1])
    _solve(prob)
    return _normalize(w.value)


def mean_variance(mu: np.ndarray, sigma: np.ndarray, sigma_max: float) -> np.ndarray:
    """MVO：波动上限内最大化预期收益（论文 5.2 节的写法）。"""
    d = len(mu)
    L = _chol(sigma)
    w = cp.Variable(d, nonneg=True)
    prob = cp.Problem(
        cp.Maximize(mu @ w),
        [cp.sum(w) == 1, cp.norm(L.T @ w, 2) <= sigma_max],
    )
    _solve(prob)
    return _normalize(w.value)


def risk_budget(sigma: np.ndarray, b: np.ndarray | None = None) -> np.ndarray:
    """风险预算组合（Proposition 1，对数约束写法）。b 默认等权 = 风险平价。

    min v'Σv  s.t.  sum_i b_i log v_i >= 0，然后把 v 归一化成权重。
    """
    d = len(sigma)
    if b is None:
        b = np.full(d, 1.0 / d)
    L = _chol(sigma)
    v = cp.Variable(d, pos=True)
    prob = cp.Problem(cp.Minimize(cp.sum_squares(L.T @ v)), [b @ cp.log(v) >= 0])
    _solve(prob)
    return _normalize(v.value)


def rbmv(
    mu: np.ndarray,
    sigma: np.ndarray,
    mu_min: float,
    sigma_max: float,
    b: np.ndarray | None = None,
) -> np.ndarray | None:
    """RBMV（论文 Definition 3，式 12）。

    min  v'Σv
    s.t. sum_i b_i log v_i >= 0                 （风险预算结构）
         mu'v >= mu_min * sum(v)                （收益下限）
         sqrt(v'Σv) <= sigma_max * sum(v)       （波动上限）

    不可行或求解失败时返回 None。
    """
    d = len(mu)
    if b is None:
        b = np.full(d, 1.0 / d)
    L = _chol(sigma)
    v = cp.Variable(d, pos=True)
    cons = [
        b @ cp.log(v) >= 0,
        mu @ v >= mu_min * cp.sum(v),
        cp.norm(L.T @ v, 2) <= sigma_max * cp.sum(v),
    ]
    prob = cp.Problem(cp.Minimize(cp.sum_squares(L.T @ v)), cons)
    _solve(prob)
    if prob.status not in ("optimal", "optimal_inaccurate") or v.value is None:
        return None
    return _normalize(v.value)
