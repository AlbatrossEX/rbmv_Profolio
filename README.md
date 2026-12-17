# RBMV 论文复现（Risk-Budgeted Mean-Variance Portfolios）

## 安装
```
pip install -r requirements.txt
```

## 文件
| 文件 | 内容 |
| --- | --- |
| `rbmv/optimizers.py` | 最小波动、MVO、风险预算（RP）、RBMV 四个凸优化，以及风险占比、距离 D、Gini |
| `rbmv/backtest.py` | 月度调仓回测：滚动估计、目标权重、月内权重漂移、换手、绩效统计、盈亏平衡成本 |
| `rbmv/data.py` | 数据：Ken French（行业、无风险利率）自动下载；Yahoo ETF；CRSP 读取接口 |
| `calibrated_example.py` | 论文第 3、4 节 5 资产标定例子，检验优化器（表 1 已逐位对上） |
| `run_backtest.py` | 跑第 5 节三个实证例子 |

## 运行
```
python calibrated_example.py              # 先跑这个，确认和论文表 1 一致
python run_backtest.py synthetic          # 模拟数据，不联网，检查流程
python run_backtest.py etf                # 例 3：6 只 ETF，2008.08–2026.07
python run_backtest.py industry           # 例 2：FF 10 行业 + 市场，1946.02–2026.06
python run_backtest.py sp500 --crsp xxx.csv   # 例 1：需要 CRSP（WRDS），格式见 data.py
python run_backtest.py etf --cov lw_linear    # 稳健性：Ledoit-Wolf 线性收缩
```
结果写到 `output/`：汇总表、月度收益、换手、距离 D 的 CSV，以及净值/回撤/D 三联图。

## 与论文一致的设定
- 每月末用最近 504 个日度（例 1、3）或 120 个月度（例 2）**超额收益**估计 μ、Σ（年化）。
- MVO：波动上限内最大化预期收益，上限 σmax = max{20%, 最小波动 + 2%}。
- RP：min v'Σv，s.t. Σ b_i log v_i ≥ 0，b 等权，再归一化。
- RBMV：在 RP 问题上加 μ'v ≥ μmin·Σv 和 √(v'Σv) ≤ σmax·Σv；μmin = α·μ'w_MV + (1−α)·μ'w_RP，α = 0.8 / 0.5 / 0.3。
- 换手 = ½Σ|目标 − 漂移后|；收益 ×12、波动 ×√12 年化；夏普用超额收益。
- 盈亏平衡成本 c* = (r̄_s − r̄_RP) / (2(τ̄_s − τ̄_RP))。

## 论文没写清楚、这里自己定的假设（汇报时请注明）
1. RBMV 不可行或求解失败时退回 RP 权重，运行时会打印失败次数。
2. 第一次建仓（从现金到满仓）的换手不计入平均换手。
3. 例 1 股票池：窗口内收益不完整的公司跳过，顺延到下一家。
4. 例 1 需要你自己从 WRDS 整理公司层面日度数据（多股份类别按前一日市值加权合成）。
5. 论文还用了 Ledoit-Wolf (2020) 非线性收缩，这里只实现了线性收缩。

## 尚未在真实数据上跑过
写代码的环境访问不了 Ken French 和 Yahoo，所以只验证了：标定例子（表 1 完全一致）、模拟数据回测、French CSV 解析。
第一次在自己电脑上跑 `etf` 和 `industry` 时，请把结果和论文表 2 对比。
