# UChicago CS 负责教授一览：计算机视觉 / 人机交互 / 机器学习 / 理论

整理时间：2026-12-16（第二版：按负责教授整理）

**来源**：
- 教授名单：UChicago CS 官网的 [Labs & Groups](https://www.computerscience.uchicago.edu/research/labs-groups/) 和各方向页面。
- 职称：CS 系[全职教职名单](https://www1-prod.cs.uchicago.edu/people/uchicago-faculty/full-time-faculty)和教授个人页。这个名单可能没有及时更新，最近的升职不一定反映出来。
- 论文：教授或实验室主页、ML Anthology、alphaXiv、arXiv，以及 STOC/FOCS 2026 录用列表。

**写法**：每位教授一节，包括职称、所属实验室、研究方向和最新论文。没有单一负责人的 Theory Group 和 Machine Learning Group，已经拆到每位教授。标 ⚠ 的是没能核实到近期论文的地方。

---

## 速览

| 方向 | 教授 | 职称 | 实验室 | 一句话 |
|---|---|---|---|---|
| CV | Rana Hanocka | 助理教授 | 3DL | 3D 几何 + 深度学习 |
| CV | Michael Maire | 副教授 | — | 视觉表示、层次化扩散模型 |
| HCI | Pedro Lopes | 副教授 | Human-Computer Integration Lab | 肌肉电刺激、和身体融合的设备 |
| HCI | Ken Nakagaki | 助理教授 | AxLab | 可变形、可驱动的实体界面 |
| HCI | Mina Lee | 助理教授 | AI & Me | AI 对写作和思考的影响 |
| HCI | Marshini Chetty | 教授 | AIR Lab | 可信互联网、可用隐私、诈骗 |
| HCI | Blase Ur | 副教授 | SUPERgroup | 安全、隐私 × HCI |
| HCI | Sarah Sebo | 研究助理教授 | HRI Lab | 社交机器人 |
| HCI | Alex Kale | 助理教授 | Data Cognition Lab | 可视化、不确定性 |
| ML | Chenhao Tan | 副教授 | CHAI | 人与 AI 协作、LLM 推理 |
| ML | Ari Holtzman | 助理教授 | — | 语言模型行为与可解释性 |
| ML | Rebecca Willett | 讲席教授 | ML Group | 统计 ML、科学 ML、校准 |
| ML | Haifeng Xu | 副教授 | SIGMA Lab | 博弈、机制设计、预测市场 × ML |
| ML | Tian Li | 助理教授 | — | 联邦学习、分布式优化 |
| ML | Yuxin Chen | 助理教授 | — | 交互式机器学习 |
| ML / 安全 | Ben Y. Zhao, Heather Zheng | 讲席教授 | SAND Lab | ML 安全，Glaze / Nightshade |
| 理论 | Aaron Potechin | 副教授 | Theory Group | 平方和（SoS）层级、近似算法 |
| 理论 | Haotian Jiang | 助理教授 | Theory Group | 优化、差异理论 |
| 理论 | William Hoza | 助理教授 | Theory Group | 伪随机性、空间复杂度 |
| 理论 | William Fefferman | 副教授 | Theory Group | 量子计算复杂性 |
| 理论 | Robert Rand | 助理教授 | Theory Group | 量子程序的形式化验证 |
| 理论 | Aloni Cohen | 助理教授 | Theory Group | 密码学、隐私与法律 |
| 理论 | Lorenzo Orecchia | 助理教授 | Orecchia Group | 凸优化、图算法 |
| 理论 | László Babai | 讲席教授 | Theory Group | 图同构、群论算法 |
| 理论 | Alexander Razborov | 讲席教授 | Theory Group | 电路复杂度、证明复杂度 |

"讲席教授"指 Distinguished Service Professor 或其他冠名教授（named professor）。

---

## 一、计算机视觉 / 图形

### Rana Hanocka：3DL
- **职称**：Assistant Professor of Computer Science
- **实验室主页**：https://threedle.cs.uchicago.edu/
- **研究方向**：3D 图形与深度学习，包括网格变形、3D 形状理解、2D 与 3D 的对应，以及文本生成 3D。
- **最新论文**：
  1. **RADmesh: Remesh-Aware Mesh Deformation**，ECCV 2026 Oral。[arXiv](https://arxiv.org/abs/2608.17182)
  2. **MeshFM: 2D Features Are All You Need for 3D Shape Understanding**，ECCV 2026。[arXiv](https://arxiv.org/abs/2607.27592)
  3. **Best Segmentation Buddies for Image-Shape Correspondence**，CVPR 2026。[arXiv](https://arxiv.org/abs/2605.18193)
  4. **Deep Feature Deformation Weights**，CVPR 2026 Highlight。[arXiv](https://arxiv.org/abs/2601.12527)
  5. **WIR3D: Visually-Informed and Geometry-Aware 3D Shape Abstraction**，ICCV 2025 Oral。[arXiv](https://arxiv.org/abs/2505.04813)

### Michael Maire
- **职称**：Associate Professor of Computer Science
- **研究方向**：深度学习的视觉表示、层次化扩散模型，以及用于科学模拟的神经模拟器。他和 Willett 合作很多。
- **最新论文**（来源：[ML Anthology](https://mlanthology.org/authors/m/maire-michael/)）：
  1. **Hierarchical Implicit Neural Emulators**（与 Willett 等合作），NeurIPS 2025。[链接](https://mlanthology.org/neurips/2025/jiang2025neurips-hierarchical/)
  2. **Nested Diffusion Models Using Hierarchical Latent Priors**（Zhang, Jiang, Willett, Maire），CVPR 2025。[链接](https://mlanthology.org/cvpr/2025/zhang2025cvpr-nested/)
  3. **PROGRESSOR: A Perceptually Guided Reward Estimator with Self-Supervised Online Refinement**，ICCV 2025。[链接](https://mlanthology.org/iccv/2025/ayalew2025iccv-progressor/)
  4. **Deciphering 'What' and 'Where' Visual Pathways from Spectral Clustering of Layer-Distributed Neural Representations**，CVPR 2024。[链接](https://mlanthology.org/cvpr/2024/zhang2024cvpr-deciphering/)
- ⚠ ML Anthology 只收录到 2025 年，2026 年的论文可能还没有收进去。

---

## 二、人机交互（HCI）

### Pedro Lopes：Human-Computer Integration Lab
- **职称**：Associate Professor of Computer Science
- **实验室主页**：https://lab.plopes.org/
- **研究方向**：把交互设备和人的身体直接结合，包括电肌肉刺激（EMS）、神经刺激、触觉和温度反馈。
- **最新论文**：
  1. **Electrotactile Improves Thermal Referral**，UIST 2026。[PDF](https://lab.plopes.org/published/2026-UIST-ElectrotactileThermalReferral.pdf)
  2. **RingIO: An Eyes-Free Smart Ring with Inputs via Touch and Outputs via Touch**，UIST 2026。[PDF](https://lab.plopes.org/published/2026-UIST-RingIO.pdf)
  3. **AppetiteCheck: Feasibility of Momentary Vagus Nerve Stimulation as an Implicit Intervention for Eating Behavior**，IMWUT 2026。[PDF](https://lab.plopes.org/published/IMWUT2026-VagusStim.pdf)
  4. **HapCompass: A Rotational Haptic Device for Contact-Rich Robotic Teleoperation**，ICRA 2026。[arXiv](https://arxiv.org/pdf/2603.30042)
  5. **Generative Muscle Stimulation: Providing Users with Physical Assistance by Constraining Multimodal-AI with Embodied Knowledge**，CHI 2026，🏆 Best Paper。[PDF](https://lab.plopes.org/published/2026-CHI-GenerativeMuscleStimulation.pdf)
  6. **My(o) Action: Accelerating Voluntary Actions via Electromyography and Muscle Stimulation**，CHI 2026。[PDF](https://lab.plopes.org/published/2026-CHI-MyoAction.pdf)

### Ken Nakagaki：AxLab
- **职称**：Assistant Professor of Computer Science
- **实验室主页**：https://www.axlab.cs.uchicago.edu/publications
- **研究方向**：可变形、可驱动的实体用户界面（actuated TUI）和群体机器人界面。
- **最新论文**：
  1. **Granular I/O: Enabling Bi-directional Malleable Interaction for Actuated TUIs with Magnetic Particles**，UIST 2026。[DOI](https://doi.org/10.1145/3830398.3830589)
  2. **NodeBots: Physicalizing Network-Based Data with SwarmUIs**，UIST 2026 Demo。[DOI](https://doi.org/10.1145/3830397.3842445)
  3. **Attention Nooks: Situated Frictions to Foster Intentional Technology Use**，CHI 2026。[DOI](https://doi.org/10.1145/3772318.3790517)
  4. **BloomBeacon: Blooming Physical Touch Display Surfaces via Persistence-of-Vision Motion**，CHI 2026。[DOI](https://doi.org/10.1145/3772318.3790357)
  5. **Exploring Textural Mark-Making with penPal, a Novel Handheld Actuated Drawing Tool**，CHI 2026。[DOI](https://doi.org/10.1145/3772318.3790391)

### Mina Lee：AI & Me Group
- **职称**：Assistant Professor（计算机科学与数据科学）
- **主页**：https://minalee-research.github.io/
- **研究方向**：AI 如何影响写作、思考和审美，横跨 HCI、NLP 和教育。
- **最新论文**：
  1. **AI 'slop' is a social judgement**，*Nature Human Behaviour* 2026。[链接](https://www.nature.com/articles/s41562-026-02639-6)
  2. **Writing with AI Can Reduce Gender Bias in Hiring Evaluations**，CHI 2026，🏆 Best Paper。
  3. **Helping Me Versus Doing It for Me: Designing for Agency in LLM-Infused Writing Tools for Science Journalism**，CHI 2026。
  4. **Investigating the Effects of LLM Use on Critical Thinking Under Time Constraints**，CHI 2026。
  5. **What Does AI Do for Cultural Interpretation? A Randomized Experiment on Close Reading Poems**，CHI 2026。

### Marshini Chetty：AIR Lab
- **职称**：Professor of Computer Science
- **研究方向**：让互联网更可信、更包容，研究可用的隐私与安全、暗模式（dark patterns）、诈骗和 AI 内容治理。
- **最新论文**（CHI 2026，来源：[CS 系新闻稿](https://computerscience.uchicago.edu/news/incredible-showing-of-uchicago-cs-researchers-to-chi-2026/)）：
  1. **Water On My Block: Reflections on Building a Participatory AI System for Precision Weather With Scientists and an Urban Community**
  2. **A Systematic Review of User Experiments on the Effects of Dark Patterns**
  3. **Governance of AI-Generated Content: A Case Study on Social Media Platforms**
  4. **"It didn't feel right but I needed a job so desperately": Understanding People's Emotions and Help Needs During Scams**

### Blase Ur：SUPERgroup
- **职称**：Associate Professor of Computer Science
- **实验室主页**：https://super.cs.uchicago.edu/pubs.html
- **研究方向**：安全、隐私和 AI 伦理与 HCI 的交叉。
- **最新论文**：
  1. **How Much Do You Want to Play God in Controlling The Dataset? Data Scientists' Perspectives on Modifying Data to Address Fairness Concerns**，AIES 2026。[PDF](https://www.blaseur.com/papers/aies26-datamodification.pdf)
  2. **Security and Privacy Considerations for Confirming Payments in Rwandan Mobile Money Systems**，USENIX Security 2026。[PDF](https://www.blaseur.com/papers/sec26-momo.pdf)
  3. **Can Foundation LLMs Accurately Estimate Password Strength and Provide Appropriate Password Feedback?**，IEEE S&P 2026。[PDF](https://www.blaseur.com/papers/passllm-sp2026.pdf)
  4. **Depictions of Privacy Invasion and Surveillance in Artworks and Potential Lessons For Privacy Communication**，CHI 2026。[PDF](https://www.blaseur.com/papers/chi26-privacyart.pdf)

### Sarah Sebo：Human-Robot Interaction Lab
- **职称**：Research Assistant Professor of Computer Science
- **实验室主页**：https://hri.cs.uchicago.edu/
- **研究方向**：设计能支持人际连接、帮助人们日常生活的社交机器人。
- **最新论文**：**Fictional vs. Factual Robot Tutor Dialogue Can Shape Child Social-Emotional Learning**，HRI 2026，🏆 Best Paper（用户研究类）。
- ⚠ 实验室在 HRI 2026 一共发表了 3 篇论文，但官网只列出了这一篇的题目。

### Alex Kale：Data Cognition Lab
- **职称**：Assistant Professor of Computer Science, Data Science
- **研究方向**：数据可视化、对不确定性的推理，以及人们如何使用和报告 AI。
- **最新论文**：
  1. **Underreporting of AI Use: The Role of Social Desirability Bias**，CHI 2026。
  2. **How Much Do You Want to Play God in Controlling The Dataset?**（与 Ur 合作），AIES 2026。[PDF](https://www.blaseur.com/papers/aies26-datamodification.pdf)

---

## 三、机器学习

### Chenhao Tan：CHAI（Chicago Human + AI Lab）
- **职称**：Associate Professor of Computer Science, Data Science
- **实验室主页**：https://chicagohai.github.io/
- **研究方向**：以人为中心的 AI，近期关注 AI 安全、AI 辅助科学发现和 LLM 的因果推理。
- **最新论文**（来源：[ML Anthology](https://mlanthology.org/authors/t/tan-chenhao/)）：
  1. **Executable Counterfactuals: Improving LLMs' Causal Reasoning Through Code**，ICLR 2026。[链接](https://mlanthology.org/iclr/2026/vashishtha2026iclr-executable/)
  2. **AbsenceBench: Language Models Can't See What's Missing**，NeurIPS 2025。[链接](https://mlanthology.org/neurips/2025/fu2025neurips-absence/)
  3. **Concept Incongruence: An Exploration of Time and Death in Role Playing**，NeurIPS 2025。[链接](https://mlanthology.org/neurips/2025/bai2025neurips-concept/)
  4. **Prompting as Scientific Inquiry**（与 Holtzman 合作），NeurIPS 2025。[链接](https://mlanthology.org/neurips/2025/holtzman2025neurips-prompting/)
- ⚠ 实验室在 NeurIPS 2026 有 8 篇论文被录用，但官网还没有公布题目。

### Ari Holtzman
- **职称**：Assistant Professor of Computer Science, Data Science
- **研究方向**：语言模型的行为、生成和可解释性，研究模型"知道什么、在做什么"。
- **最新论文**（来源：[ML Anthology](https://mlanthology.org/authors/h/holtzman-ari/)）：
  1. **Dynamic Weight Grafting: Localizing Finetuned Factual Knowledge in Transformers**，ICLR 2026。[链接](https://mlanthology.org/iclr/2026/nief2026iclr-dynamic/)
  2. **Mapping Overlaps in Benchmarks Through Perplexity in the Wild**（与 James Evans 等合作），ICLR 2026。[链接](https://mlanthology.org/iclr/2026/wu2026iclr-mapping/)
  3. **AbsenceBench**，NeurIPS 2025（与 Tan 合作，见上）。

### Rebecca Willett：Machine Learning Group
- **职称**：Worah Family Professor in the Wallman Society of Fellows，同时在计算机科学系和统计系任职
- **研究方向**：统计机器学习、科学机器学习（神经模拟器、气候）、校准和模型选择。
- **最新论文**（来源：[ML Anthology](https://mlanthology.org/authors/w/willett-rebecca/)）：
  1. **Can a Calibration Metric Be Both Testable and Actionable?**，COLT 2025。[链接](https://mlanthology.org/colt/2025/rossellini2025colt-calibration/)
  2. **Hierarchical Implicit Neural Emulators**，NeurIPS 2025。[链接](https://mlanthology.org/neurips/2025/jiang2025neurips-hierarchical/)
  3. **Sketch-Augmented Features Improve Learning Long-Range Dependencies in Graph Neural Networks**，NeurIPS 2025。[链接](https://mlanthology.org/neurips/2025/hosseini2025neurips-sketchaugmented/)
  4. **Quality Measures for Dynamic Graph Generative Models**，ICLR 2025。[链接](https://mlanthology.org/iclr/2025/hosseini2025iclr-quality/)

### Haifeng Xu：SIGMA Lab
- **职称**：Associate Professor of Computer Science, Data Science
- **主页**：https://www.haifeng-xu.com/
- **研究方向**：计算经济学、多智能体学习、信息与数据的经济学、机制设计，以及预测市场。**和金融最接近的一位 ML 教授**。
- **最新论文**：
  1. **When do prophets profit in prediction markets?**（Gu, Kagan, Sun, Wu, Xu），arXiv 2026.07，2026.12 修订。[arXiv](https://arxiv.org/abs/2607.06166)
     讲的是：在预测市场里，用"恰当评分规则"下注，可以把预测准确度转化为正的期望收益。作者还在 Kalshi 上做了一个月的实盘试验。
  2. **LLM-as-a-Prophet: Understanding Predictive Intelligence with Prophet Arena**，2025.10。[链接](https://www.alphaxiv.org/abs/2510.17638)
  3. **Is Learning Effective in Dynamic Strategic Interactions? Evidence from Stackelberg Games**，2025.04。[链接](https://www.alphaxiv.org/abs/2504.15568)
  4. **Data-Driven Mechanism Design: Jointly Eliciting Preferences and Information**（与 Bergemann 等合作），2024.12。[链接](https://www.alphaxiv.org/abs/2412.16132)

### Tian Li
- **职称**：Assistant Professor of Computer Science, Data Science
- **研究方向**：联邦学习、分布式和可扩展的优化。
- **最新论文**（来源：[ML Anthology](https://mlanthology.org/authors/l/li-tian/)）：
  1. **Efficient Adaptive Federated Optimization**（Lee, Sharma, Zaheer, Li），NeurIPS 2025。[链接](https://mlanthology.org/neurips/2025/lee2025neurips-efficient/)
  2. **Efficient Distributed Optimization Under Heavy-Tailed Noise**（Lee, Zaheer, Li），ICML 2025。[链接](https://mlanthology.org/icml/2025/lee2025icml-efficient/)

### Yuxin Chen
- **职称**：Assistant Professor of Computer Science
- **研究方向**：交互式机器学习、主动学习和机器教学（machine teaching）。
- ⚠ ML Anthology 把好几位同名作者 "Yuxin Chen" 的论文混在一起，我没法确定哪些是他的，所以这次没有列论文。

### Ben Y. Zhao 和 Heather Zheng：SAND Lab
- **职称**：两人都是 Neubauer Professor of Computer Science
- **实验室主页**：https://sandlab.cs.uchicago.edu/
- **研究方向**：ML 安全与隐私、对抗攻击、帮艺术家对抗生成式 AI 的工具（Glaze、Nightshade），以及无线和移动系统。
- **官网列出的近期论文**：GenAI 图像检测（ACM CCS 2024）、Robust Model Versioning（IEEE SaTML 2024）、**Nightshade**（IEEE S&P 2024）、**Glaze**（USENIX Security）。
- ⚠ 官网只写了简称，没有完整题目，而且停留在 2024 年。

---

## 四、理论计算机科学

所有成员都属于 Theoretical Computer Science Group（http://theory.cs.uchicago.edu/），这个组和 TTIC 的理论组联系紧密。

### Aaron Potechin
- **职称**：Associate Professor of Computer Science
- **主页**：http://www.potechin.org/aaronpotechin/
- **研究方向**：平方和（Sum-of-Squares）层级、半定规划，以及组合优化的近似算法与下界。
- **最新论文**：
  1. **Sharp Lovász-Theta Bounds on Random Graphs**（Potechin, Jeff Xu），FOCS 2026。
  2. **Improved Approximation Algorithms for Multiway Cut by Large Mixtures of New and Old Rounding Schemes**（Brakensiek, Huang, Potechin, Zwick），STOC 2026。

### Haotian Jiang
- **职称**：Assistant Professor of Computer Science
- **研究方向**：连续和离散优化的算法设计，以及差异理论（discrepancy theory）。
- **最新论文**：**Decoupling via Affine Spectral-Independence: Beck-Fiala and Komlós Bounds Beyond Banaszczyk**（Bansal, Jiang），STOC 2026。

### William Hoza
- **职称**：Assistant Professor of Computer Science
- **主页**：https://williamhoza.com/research/
- **研究方向**：时间、空间和随机性之间的关系，包括去随机化、伪随机生成器和电路复杂度。
- **最新论文**：
  1. **NL = UL**（独著），2026 手稿。[链接](https://williamhoza.com/research/papers/H8)
  2. **Multi-Access Randomness Saves Space, Even for Halting Algorithms**（独著），2026 手稿。[链接](https://williamhoza.com/research/papers/H7)
  3. **The BRRY Analysis of the INW Pseudorandom Generator is Optimal**（与 Shalunov 合作），ITCS 2027。[链接](https://williamhoza.com/research/papers/HS2)
  4. **Deterministic, Oblivious Isolation for Space-Bounded Computation Requires Large Weights**（独著），2026 手稿。[链接](https://williamhoza.com/research/papers/H6)

### William (Bill) Fefferman
- **职称**：Associate Professor of Computer Science
- **主页**：https://www.billfefferman.com/publications/
- **研究方向**：量子计算复杂性、量子优越性（BosonSampling）和量子证明系统。
- **最新论文**：
  1. **Exponential improvements to the average-case hardness of BosonSampling**（与 Bouland 等合作），FOCS 2025。[arXiv](https://arxiv.org/abs/2411.04566)
  2. **Classical algorithm for simulating experimental Gaussian boson sampling**，*Nature Physics* 2024。[链接](https://www.nature.com/articles/s41567-024-02535-8)
  3. **On Quantum Merlin-Arthur and Proofs Without Relative Phase**，ITCS 2024。[arXiv](https://arxiv.org/abs/2306.13247)

### Robert Rand
- **职称**：Assistant Professor of Computer Science
- **主页**：http://rand.cs.uchicago.edu/
- **研究方向**：量子编程语言和形式化验证，包括验证过的量子编译器、纠错和类型系统。
- **最新论文**：
  1. **TensorRocq: Enabling Diagrammatic Reasoning in Rocq**
  2. **Hoare meets Heisenberg: A Lightweight Logic for Quantum Programs**
  3. **VyZX: Formal Verification of a Graphical Quantum Language**，被 *TOPLAS* 接收。
- ⚠ 主页上没有写这几篇的年份和合作者。

### Aloni Cohen
- **职称**：Assistant Professor of Computer Science, Data Science
- **研究方向**：密码学、差分隐私，以及隐私与法律、政策的交叉。他获得了 2026 年 Sloan Fellowship。
- **最新论文**：**Protecting the Undeleted in Machine Unlearning**（Cohen, Kohen, Nissim, Stemmer），arXiv 2026.02。[arXiv](https://arxiv.org/abs/2602.16697)
  这篇指出，如果机器遗忘（machine unlearning）完全模仿重新训练，反而会泄露没有被删除的数据，作者为此提出了新的安全定义。

### Lorenzo Orecchia：Orecchia Group
- **职称**：Assistant Professor of Computer Science
- **主页**：https://orecchia.net/
- **研究方向**：用凸优化和一阶方法设计简单、高效的算法，覆盖组合优化、机器学习和数值分析。
- **最新论文**：
  1. **Atlas-based Manifold Representations for Interpretable Riemannian Machine Learning**，AISTATS 2026。[链接](https://orecchia.net/publication/rmrro-aistats26/)
  2. **Submodular Hypergraph Partitioning: Metric Relaxations and Fast Algorithms via an Improved Cut-Matching Game**，ICALP 2025。[链接](https://orecchia.net/publication/cot-icalp25/)
  3. **Training Binary Neural Networks via Gaussian Variational Inference and Low-Rank Semidefinite Programming**，NeurIPS 2024。[链接](https://orecchia.net/publication/o-neurips24/)

### László Babai
- **职称**：Bruce V. and Diana M. Rauner Distinguished Service Professor，同时在计算机科学系和数学系任职
- **主页**：https://people.cs.uchicago.edu/~laci
- **研究方向**：计算复杂性、算法、组合和有限群。他最有名的成果是图同构的拟多项式时间算法，并获得了 STOC 2026 的 10 年时间检验奖。
- ⚠ 他的主页这次没能打开，我也没有找到他署名的 2025–26 年新论文。

### Alexander Razborov
- **职称**：Andrew MacLeish Distinguished Service Professor，同时在计算机科学系和数学系任职
- **主页**：https://people.cs.uchicago.edu/~razborov/
- **研究方向**：电路复杂度、证明复杂度、通信复杂度和极值组合，他是 Nevanlinna 奖得主。
- ⚠ 他的主页这次没能打开，我也没有找到他署名的 2025–26 年新论文。

### 其他理论方向教授
- **Ketan Mulmuley**（Professor）：几何复杂性理论（GCT）。
- **David Cash**（Professor）：应用密码学。
- **Janos Simon**（Professor）：复杂性理论。
- 他们的近期论文这次没有展开。
- 另外，TTIC 的 Julia Chuzhoy、Yury Makarychev、Madhur Tulsiani 也被列为相关教授，他们在 STOC/FOCS 2026 都有论文：
  - Chuzhoy：*A Faster Deterministic Algorithm for Fully Dynamic Maximal Matching*
  - Makarychev：*Approximation algorithms for satisfiable and nearly satisfiable ordering CSPs*
  - Tulsiani：*Optimal Single-Pass Streaming Lower Bounds for Approximating CSPs*

---

## 跟你方向最相关的几位

- **Haifeng Xu**：做预测市场和机制设计，和金融、组合管理最近。
- **Lorenzo Orecchia**：做凸优化，RBMV 本身就是一个凸规划。
- **Rebecca Willett**：做统计 ML 和校准。
- **Aaron Potechin、Haotian Jiang**：做优化理论，偏理论方向。
