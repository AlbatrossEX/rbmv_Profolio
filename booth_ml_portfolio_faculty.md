# Chicago Booth：机器学习 / AI / 组合管理相关教授一览

整理时间：2026-12-16
用途：配合 RBMV（Risk-Budgeted Mean-Variance Portfolios）复现项目，了解 Booth 在 ML/AI 与资产定价、组合管理方向的研究者。

**名单来源**：Booth 应用 AI 中心（CAAI）[教职名单](https://www.chicagobooth.edu/research/center-for-applied-artificial-intelligence/who-we-are/faculty)，并补充了金融系中与组合管理相关的教授。

**核实说明**：论文都取自教授个人主页、CV、NBER、SSRN、Booth 官网或 arXiv。标 ⚠ 的条目是没能找到公开论文列表、信息不完整的情况。

---

## 速览

| # | 教授 | 职位 / 系 | 研究方向一句话 | 与 RBMV 的相关度 |
|---|---|---|---|---|
| 1 | Dacheng Xiu 修大成 | 计量、统计与金融教授 | 金融机器学习、弱因子、高维资产定价 | ★★★ |
| 2 | Stefan Nagel | 金融教授 | 资产定价、投资者预期、ML 预测的陷阱 | ★★★ |
| 3 | Lubos Pastor | 金融教授 | 投资管理、贝叶斯组合、可持续投资 | ★★ |
| 4 | Ralph Koijen | 金融与应用 AI 教授 | 需求系统资产定价、机构持仓、资产 embedding | ★★ |
| 5 | Taisiya Sikorskaya | 金融助理教授 | 资产管理、机构投资者对价格的影响 | ★★ |
| 6 | Nicholas Polson | 计量与统计教授 | 贝叶斯统计、金融深度学习 | ★★ |
| 7 | Leland Bybee | 金融助理教授 | 用 ML/NLP 度量投资者预期 | ★ |
| 8 | Suproteem Sarkar | 金融与应用 AI 助理教授 | 语言模型做经济预测，算法与行为 | ★ |
| 9 | Bradford Levy | 会计与应用 AI 助理教授 | LLM 的财务应用与前视偏差 | ★ |
| 10 | Tengyuan Liang | 计量、统计与应用 AI 教授 | 学习理论、生成模型、分布收缩 | ★（方法） |
| 11 | Christian Hansen | 计量、统计与应用 AI 教授 | 高维计量、double/debiased ML | ★（方法） |
| 12 | Veronika Rockova | 计量与统计教授 | 贝叶斯机器学习、高维变量选择 | ★（方法） |
| 13 | Bryon Aragam | 计量与统计副教授 | 图模型、因果机器学习 | ☆ |

已经离开 Booth、没有列入的：Bryan Kelly（现在在 Yale），他和 Xiu 合作的论文放在 Xiu 名下。

---

## 一、和组合管理最相关

### 1. Dacheng Xiu 修大成
- **职位**：Joseph Sondheimer Professor of Econometrics, Statistics, and Finance
- **主页**：https://dachxiu.chicagobooth.edu/
- **研究方向**：金融机器学习、高维因子模型、弱因子和弱信号下的推断、文本和图像数据在资产定价中的应用、高频计量。
- **近期论文**：
  | 年份 | 论文 | 合作者 | 状态 | 链接 |
  |---|---|---|---|---|
  | 2026 | Completions, Not Convictions: Can LLM Outputs Proxy for Human Beliefs? | Nagel, Tseng | 工作论文 | [PDF](https://voices.uchicago.edu/stefannagel/files/2026/08/LLM.pdf) |
  | 2026 | Expected Returns and Large Language Models | Chen, Kelly | 工作论文 | [主页](https://dachxiu.chicagobooth.edu/) |
  | 2026 | Recurrent Neural Networks for Nonlinear Time Series | Chen, Chen, Shen | 工作论文 | [主页](https://dachxiu.chicagobooth.edu/) |
  | 2026 | Fixed-Order PCA: Spectral Theory for Overestimated Factor Models | Liao, Tong, Wang | 工作论文 | [主页](https://dachxiu.chicagobooth.edu/) |
  | 2026 | Can Machines Learn Weak Signals? | Shen | 期刊要求修改 | [Booth](https://www.chicagobooth.edu/research/fama-miller/finance-research/working-papers/2026/can-machines-learn-weak-signals) |
  | 2025 | Deep Autoencoders for Nonlinear Factor Models: Theory and Applications | Shen | 工作论文 | [主页](https://dachxiu.chicagobooth.edu/) |
  | 2025 | Continuous-Time Fama-MacBeth Regressions | Aït-Sahalia, Jacod | *RFS* 38(12) | [主页](https://dachxiu.chicagobooth.edu/) |
  | 2025 | Test Assets and Weak Factors | Giglio, Zhang | *JF* 80(1) | [主页](https://dachxiu.chicagobooth.edu/) |
  | 2024 | The Statistical Limit of Arbitrage | Da, Nagel | 期刊要求修改 | [NBER w33070](https://www.nber.org/papers/w33070) |
  | 2024 | Business News and Business Cycles | Bybee, Kelly, Manela | *JF* 79(5) | [主页](https://dachxiu.chicagobooth.edu/) |
  | 2023 | (Re-)Imag(in)ing Price Trends | Jiang, Kelly | *JF* 78(6) | [主页](https://dachxiu.chicagobooth.edu/) |
  | 2023 | Financial Machine Learning（综述） | Kelly | *Found. & Trends in Finance* 13(3–4) | [now](https://nowpublishers.com/article/DownloadSummary/FIN-064) |
- **和 RBMV 的关系**：*The Statistical Limit of Arbitrage* 从理论上说明，当 alpha 又弱又稀疏时，估计误差会让可实现的 Sharpe 远低于理论最大值。这正是 RBMV 不完全相信 μ、要用风险预算来约束均值-方差的动机。

### 2. Stefan Nagel
- **职位**：Fama Family Distinguished Service Professor of Finance
- **主页**：https://voices.uchicago.edu/stefannagel/research/
- **研究方向**：资产定价、投资者预期形成（经验学习）、因子模型与 SDF、ML 收益预测的评估、银行风险。
- **近期论文**：
  | 年份 | 论文 | 合作者 | 状态 | 链接 |
  |---|---|---|---|---|
  | 2026 | Seemingly Virtuous Complexity in Return Prediction | — | NBER w34104，2026.11 修订 | [NBER](https://www.nber.org/papers/w34104) / [PDF](https://voices.uchicago.edu/stefannagel/files/2026/11/Complexity_3.pdf) |
  | 2026 | Completions, not Convictions | Tseng, Xiu | 工作论文 | [PDF](https://voices.uchicago.edu/stefannagel/files/2026/08/LLM.pdf) |
  | 2026 | Leaning against Inflation Experiences | — | 工作论文 | [PDF](https://voices.uchicago.edu/stefannagel/files/2026/10/RealRateExperience_3.pdf) |
  | 2026 | Movements in Yields, not the Equity Premium: Bernanke-Kuttner Redux | Xu | *JF* 即将发表 | [PDF](https://voices.uchicago.edu/stefannagel/files/2026/07/MPEffects.pdf) |
  | 2026 | Seemingly Anchored Inflation Expectations | Malmendier | *JME* | [DOI](https://doi.org/10.1016/j.jmoneco.2026.103979) |
  | 2025 | Optimal Factor Timing in a High-Dimensional Setting | Lehnherr, Mehta | *FAJ* | [DOI](https://doi.org/10.1080/0015198X.2025.2474385) |
  | 2025 | Risk-adjusted Returns of Private Equity Funds: A New Approach | Korteweg | *RFS* | [DOI](https://doi.org/10.1093/rfs/hhae067) |
  | 2025 | The Statistical Limit of Arbitrage | Da, Xiu | 工作论文 | [PDF](https://voices.uchicago.edu/stefannagel/files/2025/06/StatLimArb.pdf) |
  | 2024 | When do Cross-Sectional Asset Pricing Factors Span the SDF? | Kozak | 工作论文 | [PDF](https://voices.uchicago.edu/stefannagel/files/2024/11/CharCovEquiv_11.pdf) |
  | 2024 | Real-time Discovery of Return-Based Anomalies | Marrow | 工作论文 | [PDF](https://voices.uchicago.edu/stefannagel/files/2024/10/PastReturnPred.pdf) |
- **和 RBMV 的关系**：*Optimal Factor Timing* 在高维情况下用收缩来控制均值-方差权重的估计误差，和 RBMV 关心的样本外稳健性是同一个问题。*Seemingly Virtuous Complexity* 则提醒：如果给 RBMV 换上 ML 预测的 μ，要警惕只是碰巧有效的结果。

### 3. Lubos Pastor
- **职位**：Charles P. McQuaid Distinguished Service Professor of Finance
- **主页**：https://faculty.chicagobooth.edu/lubos-pastor
- **研究方向**：投资管理、主动与被动基金、贝叶斯组合选择（早期经典工作），近年转向可持续投资和 ESG 定价。
- **近期论文**（取自[研究页](https://faculty.chicagobooth.edu/lubos-pastor/research)）：
  | 年份 | 论文 | 合作者 | 状态 |
  |---|---|---|---|
  | 2026 | Democratizing private markets: Equilibrium predictions | Stambaugh, Taylor | 工作论文 |
  | 2026 | The hidden cost of stock market concentration: When funds hit regulatory limits | Sikorskaya, Wang | 工作论文 |
  | 2026 | Carbon burden | Stambaugh, Taylor | 工作论文 |
  | 2025 | Green tilts | Stambaugh, Taylor | *JFE* 174 |
  | 2025 | Steering a ship in illiquid waters: Active management of passive funds | Koont, Ma, Zeng | *RFS* 38 |
  | 2025 | Sustainable investing | Stambaugh, Taylor | *Annual Review of Financial Economics* 17 |
- **和 RBMV 的关系**：他早期的贝叶斯组合研究，是处理 μ 估计误差的经典思路之一；*Green tilts* 研究的是组合在基准上做倾斜，和 RBMV 在风险预算组合基础上加收益约束的思路相近。

### 4. Ralph Koijen
- **职位**：AQR Capital Management Distinguished Service Professor of Finance and Applied AI
- **研究方向**：需求系统资产定价（demand system asset pricing）、机构持仓、无弹性市场假说，以及用 AI embedding 表示资产。
- **近期论文**：
  | 年份 | 论文 | 合作者 | 状态 | 链接 |
  |---|---|---|---|---|
  | 2025 | Asset Embeddings | Gabaix, Richmond, Yogo | NBER w33651 | [NBER](https://www.nber.org/papers/w33651) |
  | 2025 | Limited Risk Transfer Between Investors: A New Benchmark for Macro-Finance Models | Gabaix, Mainardi, Oh, Yogo | BFI WP 2025-03 | [PDF](https://bfi.uchicago.edu/wp-content/uploads/2025/01/BFI_WP_2025-03.pdf) |
- **和 RBMV 的关系**：*Asset Embeddings* 从持仓里学资产之间的相似性，可以作为协方差或聚类结构的另一种来源，适合配合层次化风险平价一类的方法。

### 5. Taisiya Sikorskaya
- **职位**：Assistant Professor of Finance and Fama Faculty Fellow
- **主页**：https://www.chicagobooth.edu/faculty/directory/s/taisiya-sikorskaya
- **研究方向**：资产定价与资产管理，包括机构投资者对资产价格的影响、散户的期权参与和套利限制。她获得了 2025 年 JFE Fama-DFA 奖。
- **近期论文**：
  | 年份 | 论文 | 合作者 | 状态 | 链接 |
  |---|---|---|---|---|
  | 2026 | Sparse Portfolios and Benchmarking in Corporate Bond Markets | — | Fama-Miller 工作论文 | [Booth](https://www.chicagobooth.edu/research/fama-miller/finance-research/working-papers/asset-pricing) |
  | 2026 | The hidden cost of stock market concentration | Pastor, Wang | 工作论文 | [Pastor 研究页](https://faculty.chicagobooth.edu/lubos-pastor/research) |
- ⚠ Booth 页面上没有列出她获奖论文的题目，需要去她的个人主页补全。

### 6. Nicholas Polson
- **职位**：Professor of Econometrics and Statistics
- **主页**：https://faculty.chicagobooth.edu/nicholas.polson/research/papers.html
- **研究方向**：贝叶斯计算、MCMC、深度学习在金融中的应用。
- **代表论文**：*Deep Portfolio Theory*（2016，与 Heaton、Witte 合作）；*Deep Learning in Finance*（2017，与 Heaton、Witte 合作）。
- ⚠ 他主页上的论文列表只到 2019 年，较新的论文需要去 Google Scholar 查。Booth Review 报道过他与 Feng、Xu 合作的深度学习多空组合研究，但报道里没有给出论文题目。

---

## 二、金融 + AI/NLP

### 7. Leland Bybee
- **职位**：Assistant Professor of Finance
- **主页**：https://www.chicagobooth.edu/faculty/directory/b/leland-bybee
- **研究方向**：用机器学习和自然语言处理来度量信念与预期，并应用到资产定价和行为经济学。
- **近期论文**：
  | 年份 | 论文 | 合作者 | 状态 | 链接 |
  |---|---|---|---|---|
  | 2025 | The Ghost in the Machine: Generating Beliefs with Large Language Models | — | 工作论文 | [讨论稿 PDF](https://chaudhryaditya.github.io/files/Bybee__2025__Discussion.pdf) |
  | 2024 | Business News and Business Cycles | Kelly, Manela, Xiu | *JF* 79(5) | [Xiu 主页](https://dachxiu.chicagobooth.edu/) |
- 简介：*Ghost in the Machine* 用 ChatGPT 把华尔街日报的标题转成对经济方向的预期，再聚合成情绪因子，用来预测行业股价崩盘。

### 8. Suproteem Sarkar
- **职位**：Assistant Professor of Finance and Applied AI
- **主页**：https://www.chicagobooth.edu/faculty/directory/s/suproteem-sarkar
- **研究方向**：算法如何与人的行为、生产率和创新相互作用；训练语言模型做经济预测；研究市场参与者如何认知公司和技术。
- ⚠ Booth 和 NBER 的页面都没有列出具体论文，需要去他的个人主页（suproteem.cc/booth）补全。

### 9. Bradford Levy
- **职位**：Assistant Professor of Accounting and Applied AI
- **主页**：https://www.chicagobooth.edu/faculty/directory/l/bradford-levy
- **研究方向**：LLM 和 AI 在财务分析中的应用，以及 AI 模型的数值推理能力和前视偏差。
- **近期论文**：
  | 年份 | 论文 | 状态 | 链接 |
  |---|---|---|---|
  | 2025 | Caution Ahead: Numerical Reasoning and Look-ahead Bias in AI Models | Fama-Miller 工作论文 | [Booth](https://www.chicagobooth.edu/research/fama-miller/finance-research/working-papers/2025/caution-ahead) |
- **和 RBMV 的关系**：如果以后用 LLM 生成 μ 再放进 RBMV 做回测，前视偏差是必须排除的问题。

---

## 三、方法论方向（计量、统计、ML）

### 10. Tengyuan Liang
- **职位**：JP Gan Professor of Econometrics, Statistics, and Applied AI
- **主页**：https://chicagobooth.edu/faculty/directory/l/tengyuan-liang
- **研究方向**：现代 AI 的数学基础，包括分布收缩、生成模型（扩散模型和最优传输）、因果实验设计，以及过参数化下的插值。
- **近期论文**（取自 [CV](https://tyliang.github.io/Liang-CV-short.pdf)）：
  | 年份 | 论文 | 合作者 | 状态 |
  |---|---|---|---|
  | 2026 | Denoising Diffusions with Optimal Transport: Localization, Curvature, and Multi-Scale Complexity | Dharmakeerthi, Koriyama | *TMLR* |
  | 2026 | Gaussianized Design Optimization for Covariate Balance in Randomized Experiments | Guo, Toulis | *JRSS-B* |
  | 2025 | Distributional Shrinkage I: Universal Denoiser Beyond Tweedie's Formula | — | arXiv 2511.09500 |
  | 2025 | Distributional Shrinkage II: Higher-Order Scores Encode Brenier Map | — | arXiv 2512.09295 |
  | 2025 | No-Regret Generative Modeling via Parabolic Monge-Ampère PDE | Deb | arXiv 2504.09279 |
  | 2025 | Detecting Weak Distribution Shifts via Displacement Interpolation | Hur | *JBES* 43(1) |
  | 2025 | Randomization Inference When N Equals One | Recht | *Biometrika* 112(2) |
  | 2024 | Blessings and Curses of Covariate Shifts | — | *JMLR* 25 |
- **和 RBMV 的关系**：他关于收缩（shrinkage）的理论工作，和 μ、Σ 的收缩估计在思路上相通，但偏纯理论。

### 11. Christian B. Hansen
- **职位**：Wallace W. Booth Distinguished Service Professor of Econometrics, Statistics and Applied AI
- **研究方向**：高维计量、double/debiased machine learning、工具变量和因果推断。
- **近期论文**：
  | 年份 | 论文 | 合作者 | 状态 | 链接 |
  |---|---|---|---|---|
  | 2025 | Model Averaging and Double Machine Learning | Ahrens, Schaffer, Wiemann | *J. Applied Econometrics* | [PDF](https://knowledge.uchicago.edu/record/14438/files/Model-Averaging-and-Double-Machine-Learning.pdf) |

### 12. Veronika Rockova
- **职位**：Bruce Lindsay Professor of Econometrics and Statistics
- **主页**：https://www.chicagobooth.edu/faculty/directory/r/veronika-rockova
- **研究方向**：贝叶斯机器学习，包括 spike-and-slab 先验、贝叶斯树模型（BART）和高维变量选择。
- **近期工作**：*Minimax Bayesian Predictive Inference with the Horseshoe Prior*，JSM 2025 报告，她是合作者。
- ⚠ 这次没有拿到她完整的近期论文列表，需要去 Google Scholar 补全。

### 13. Bryon Aragam
- **职位**：Associate Professor of Econometrics and Statistics
- **研究方向**：图模型、因果结构学习、深度生成模型的可识别性。
- ⚠ 这次没有核实到他具体的近期论文，需要去他的个人主页补全。

---

## 补充：非 Booth、但和 RBMV 高度相关

- **Machine Learning Meets Markowitz**，作者 Wang, Gao, Harvey（Duke）, Liu, Tao，SSRN 2025.12。[SSRN](https://papers.ssrn.com/abstract=5947774)
  把收益预测和组合优化放在一起做端到端学习，让模型重点预测对组合最重要的那些资产。

## 如果要找方向对口的导师或跟读

组合管理、估计误差和 ML 方向，最对口的是**修大成、Nagel、Pastor**。
