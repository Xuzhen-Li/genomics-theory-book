# 第 9 章 硬扫荡与软扫荡

**地位：选择清除的存在已验证；硬扫荡与软扫荡各占多少有争议。** 强正选择会在基因组局部留下多样性低谷、频率谱偏斜和长单倍型。乳糖酶持续性与玉米驯化基因 tb1 等经典案例已获功能研究证实。理论工作也表明，来自现存变异或反复突变的适应会产生足迹较弱的软扫荡。不过，软扫荡是否主导人类、果蝇或作物的适应，学界仍有分歧。群体历史和背景选择同样能产生这类模式。

本仓库相关条目：[hitchhiking-sweeps](../../theories/hitchhiking-sweeps/THEORY.md)、[soft-sweep](../../theories/soft-sweep/THEORY.md)、[kaplan-coalescent-hitchhiking](../../theories/kaplan-coalescent-hitchhiking/THEORY.md)、[braverman-hitchhiking-sfs](../../theories/braverman-hitchhiking-sfs/THEORY.md)、[wiehe-stephan-hitchhiking-alpha-v](../../theories/wiehe-stephan-hitchhiking-alpha-v/THEORY.md)、[genetic-draft](../../theories/genetic-draft/THEORY.md)、[fay-wu-h](../../theories/fay-wu-h/THEORY.md)。

## 9.1 内容与历史

### 9.1.1 理论的陈述

群体适应新环境有两条途径：选择新发突变，或利用预先存在的遗传变异 [44]。在硬扫荡中，单个新突变迅速升至固定，连锁中性位点的杂合度随之下降，降幅由重组距离决定 [1, 9]。软扫荡则不同。它涉及来自现存变异、反复突变或迁移的多个拷贝，留下的足迹更弱 [9, 10, 11]。Hermisson 和 Pennings 将软扫荡定义为多个受选择等位基因拷贝共同参与的替代，并证明这类清除对连锁中性变异的削弱程度低于硬扫荡 [9]。

在大型随机交配群体中，具有杂合优势 s 的新加性突变固定概率约为 2s，多数有利突变在稀有时即丢失 [102]。这里的 s 指杂合优势，区别于 9.2.3 节分析现存变异所用的纯合优势 s_b。若该等位基因最终固定，它从 1 个拷贝升至固定约需 (2/s) log(2N) 代。重组能把连锁中性谱系带离选择背景。重组分数 r 相对 s 越大，一条谱系仍困在受选择背景上的概率就越低 [1, 2, 93]。Barton 的溯祖推导将清除产生的一致性写作 h[r/s] (2 N s)^(−2 r/s)，其中前因子 h[r/s] 在紧密连锁时趋近于 1 [93]。因此，刻画清除范围的自然空间坐标是无量纲比值 r/s，并不单纯取决于物理距离（图 9.6）。

软扫荡会改变这一谱系。若适应性等位基因有 m 个独立拷贝参与，紧密连锁的中性谱系仍可追溯至 m 条祖先单倍型，选择位点上的残留多样性也不会降为零 [9, 10]。针对反复突变，Pennings 和 Hermisson 证明，样本中独立祖先单倍型的数目服从参数为 Θ = 2 Ne u 的 Ewens 抽样公式 [10, 94]。将 Θ 换作 M = 2 Ne m 后，同一公式即可描述反复迁移 [10]。

### 9.1.2 历史与关键论文

硬扫荡理论始于搭便车效应的提出。Maynard Smith 和 Haigh 证明，有利替代发生时，连锁中性位点的杂合度会降低，降幅随与选择位点的重组距离增大而减弱 [1]。Kaplan、Hudson 和 Langley 随后用溯祖理论刻画搭便车效应，表明在低交换区，强选择替代可大幅压缩多态位点数 [2]。Hudson 和 Kaplan 此前已证明，与受选择位点连锁的中性位点谱系过程，是完全连锁过程的修正 [103]。Stephan、Wiehe 和 Lenz 用扩散近似导出强选择替代后的杂合度降幅，结果显示单次替代的效应取决于 s、重组分数及 α = 2 N s [97]。Barton 随后放宽了受选择等位基因从第一代起确定性上升的假设，发现注定固定的等位基因通常比指数增长更快，这会加强搭便车，但清除留下的一致性仍保持 r/s 形式 [93]。Durrett 和 Schweinsberg 则证明，用逻辑斯蒂曲线替代早期随机阶段会带来可观误差，折棒分割能给出更准确的近似 [96]。

随后，学界发展出多类清除统计检验。Tajima 提出后来称为 Tajima’s D 的统计量，通过比较分离位点数与两两核苷酸差异均值，仅凭多态数据检验中性突变假说 [60]。Braverman、Hudson、Kaplan、Langley 和 Stephan 量化了搭便车对位点频率谱的效应：在简单反复搭便车模型下，Tajima’s D 的期望值为很大的负值；他们也发现，Drosophila 中部分多样性降低的位点缺少这种频率谱偏斜 [61]。Wiehe 和 Stephan 将反复搭便车视作稳态过程，特征参数为 αv，即选择强度 α = 2Ns 与有利突变频率 v 的乘积，并将该模型用于 Drosophila melanogaster 的 DNA 多态数据 [62]。Fay 和 Wu 表明搭便车还会造成高频衍生变异过多，并用统计量 H 度量 [3]。Kim 和 Stephan 及随后的 Nielsen 等将多样性低谷与频率谱偏斜的空间模式转化为复合似然检验，同时估计选择的位置和强度 [4, 5]。Kim 和 Stephan 后来还表明，部分连锁的有利等位基因之间会产生干扰，降低其固定概率，并略微减弱给定替代的搭便车效应，在重组率偏低的区域效应最大 [63]。另一类检验则聚焦单倍型结构，搜寻围绕某个等位基因的长单倍型：该等位基因频率上升太快，重组来不及将单倍型打断 [6, 7, 8]。

上述模型描述的都是硬扫荡。Ewens 此前已给出中性无限等位基因模型下等位基因计数的抽样分布，Pennings 和 Hermisson 后来将该分布用于反复突变清除的祖先单倍型分析 [10, 94]。Hermisson 和 Pennings 考察了选择作用于群体已有等位基因的情形。他们分析二倍体群体，定义标度有利突变率 Θ_u = 4 Ne u，并通过扩散理论发现，当选择较弱，或选择系数与突变率都较高时，来自现存变异的适应占优；多个拷贝共同参与的清除（他们称为软扫荡）足迹更弱，在突变率和/或选择系数较高时很可能出现 [9]。Orr 和 Betancourt 证明，当适应始于突变–选择平衡时，Haldane 筛（即不利于隐性有利突变建成的偏倚）不再成立，因为先前有害的等位基因已经以杂合子形式存在 [98]。Innan 和 Kim 模拟了驯化过程中的强人工选择，发现原本中性的等位基因固定后未必清除连锁变异，降幅强烈依赖于该等位基因的初始频率 [64]。Pennings 和 Hermisson 随后分析单倍体群体，定义 Θ = 2 Ne u 和 M = 2 Ne m，并用溯祖理论证明，选择阶段中的反复突变或迁移在现实突变率下也能提高软扫荡的发生概率 [10]。在一篇姊妹论文中他们进一步证明，在符合生物学实际的反复有利突变率下，多态水平与频率谱对中性的偏离远弱于经典单一起源清除，连锁不平衡信号却可能更强 [65]。Przeworski、Coop 和 Wall 同样指出，作用于现存变异的选择信号较弱，且常使稀有等位基因减少，偏离了基因组扫描原本搜寻的模式 [11]。

围绕软扫荡的普遍性，学界很快产生争议。Messer 和 Petrov 综述了软扫荡的形成机制，认为它可能是许多物种适应的主要方式 [66]。后续批评对这类全基因组结论提出异议，理由是在现实群体历史下，硬扫荡和中性模型同样能产生一致的汇总统计量 [23, 24]。在理论推广方面，Coop 和 Ralph 将反复完全清除模型扩展至不扫荡至固定的受选择等位基因，发现在大群体中，主导连锁谱系的只是受选择等位基因最初的快速上升阶段 [99]。Barton 综述了单个有利突变引发的搭便车，以及松散连锁位点上可遗传适合度变异引发的搭便车 [100]。Gillespie 的伪搭便车模型把连锁替代的随机效应当作遗传拖曳，其溯祖过程可出现多重合并 [101]。

## 9.2 预测

### 9.2.1 硬扫荡的足迹

硬扫荡会以选择位点为中心造成多样性低谷，周边伴随稀有和高频衍生等位基因过剩，并形成一条高频长单倍型 [3, 4, 7]。当频率谱偏向稀有变异时，Tajima’s D 预期为负 [60, 61]；当高频衍生等位基因过多时，Fay 和 Wu 的 H 预期为负 [3]。低谷宽度随选择系数增大而加宽，随局部重组率升高而变窄。Kim 和 Nielsen 表明，清除还会在选择位点两侧各自产生强连锁不平衡，两侧之间的连锁不平衡则较弱 [95]。McVean 进一步推导了受选择位点与中性位点的相对位置如何增强、减弱乃至消除连锁不平衡 [104]。图 9.4 示意硬扫荡与软扫荡的这些空间信号。图 9.6 将其绘在 r/s 轴上。

图 9.4 和图 9.6 采用标准搭便车近似：一条谱系留在受选择背景上的概率为 p_nr(r/s) = (4 N s)^(−r/s)，完全硬扫荡后残留的两两多样性为 π/π_0 = 1 − p_nr²。当 4 N s = 1000 时，该近似在 r/s = 0.05 处给出 π/π_0 = 0.4988。把 4 N s 提高到 10,000，同一点升至 0.6019；把 4 N s 降到 100，同一点降至 0.3690（图 9.6a）。在选择位点本身，硬扫荡近似将 π/π_0 设为 0，Tajima’s D 设为 −0.8780，H12 设为 1.0000，H2/H1 设为 0.0000（图 9.6）。这些曲线仅作计算示意。它们并非已发表的基因组扫描。

### 9.2.2 软扫荡的足迹

软扫荡会留下几条高频单倍型。每条单倍型都携带适应性等位基因，因此多样性降幅较小，单倍型纯合度分散在两条或更多单倍型上（图 9.1）[10, 12]。对于不完全清除和来自现存变异的清除，单倍型统计量 nSL 保留了至少与经典单群体方法相当的检测功效，同时对重组率变异保持稳健 [49]。Pennings 和 Hermisson 发现，反复突变会减弱清除在多样性和频率谱上的足迹，但选择位点周边的连锁不平衡仍可维持较强 [65]。Garud 等设计的 H12 对硬扫荡与软扫荡具有相近检测功效，并辅以 H2/H1 加以区分：H2 排除最常见单倍型，在多条单倍型共存时取值更大 [12]。

Schrider、Mendes、Hahn 和 Kern 表明，硬扫荡侧翼上的重组会产生与软扫荡周边高度相似的模式，硬扫荡肩部也极难与不完全清除的中心区分 [67]。图 9.4 示意包括硬扫荡软肩部在内的空间信号。图 9.6 在 r/s 轴上给出对照。在该示意中，具有 m = 3 条奠基单倍型的软扫荡在 r/s = 0 处对应 π/π_0 = 0.6667、Tajima’s D = −0.3512、H12 = 0.5556 和 H2/H1 = 0.6667。硬扫荡肩部取在 r/s = 0.0605 且满足 0.25 < π/π_0 < 0.75 处，那里 π/π_0 = 0.5665、Tajima’s D = −0.3806、H12 = 0.2777、H2/H1 = 0.3369。相对硬扫荡中心，肩部的多样性有所回升，H2/H1 同步提高，侧翼窗口因而类似于软扫荡或不完全清除 [67]。已知选择位点位置只能部分缓解该问题，因为随机性会使扫描峰值偏离真实目标，且这种偏移在软扫荡中更为明显 [67]。

![图 9.6](../figures/ch09/fig09_6_spatial_rs_footprints.png)

**图 9.6.** 标度轴 r/s 上的示意性空间足迹；除曲线另行标明外，4 N s = 1000。(a) 硬扫荡、具有 m = 3 条奠基单倍型的软扫荡，以及 4 N s = 100 和 10,000 的硬扫荡，相对中性基线的核苷酸多样性。在 r/s = 0.05 处，4 N s = 100、1000 和 10,000 的硬扫荡取值分别为 0.3690、0.4988 和 0.6019。(b) Tajima’s D。在 r/s = 0 处，硬扫荡取值为 −0.8780，软扫荡取值为 −0.3512。(c) H12。在 r/s = 0 处，硬扫荡取值为 1.0000，软扫荡取值为 0.5556。(d) H2/H1。在 r/s = 0 处，硬扫荡取值为 0.0000，软扫荡取值为 0.6667。灰色条带标出硬扫荡肩部，那里 0.25 < π/π_0 < 0.75；在 r/s = 0.0605 处，该肩部有 π/π_0 = 0.5665 和 H2/H1 = 0.3369。曲线为计算示意，不是经验数据集。由 [`scripts/fig09_6_spatial_rs_footprints.py`](../scripts/fig09_6_spatial_rs_footprints.py) 生成。

![图 9.7](../figures/ch09/fig09_7_hard_vs_soft_sweep_haplotypes.png)

**图 9.7. 硬选择性清除与软选择性清除的基因组特征。** 每个面板比较选择之前或选择初期（上）与清除后 8 条采样染色体（中）的单倍型结构。(a) 在硬选择性清除中，单个新发有利突变（蓝色星标）出现在一条单倍型背景上并清除至固定。8 条采样染色体都携带同一条蓝色单倍型，因此只留下一条清除单倍型背景、一个深而尖锐的核苷酸多样性（π）低谷、高连锁不平衡（LD），以及明显过多的稀有等位基因 [3, 4, 7]。(b) 在来自既有遗传变异（SGV）的软清除中，有利等位基因（金色星标）在选择开始前已经在几条既有单倍型背景上分离。选择前的面板画出了带金色星标的紫色、琥珀色和青绿色背景，清除后同样这三种背景一起升高（紫色 2 条、琥珀色 3 条、青绿色 3 条），因此清除区域内保留了原有的多样性。多样性下降较浅，侧翼的中频等位基因得以保留 [9, 10, 12]。(c) 在来自反复新发突变的软清除中，当突变供给很高时（θ = 4N_e μ ≫ 1），独立的有利突变出现在不同的祖先背景上并同时清除。样本中因此有几条高频单倍型（紫色 2 条、绿色 2 条、珊瑚色 4 条），使 H12 和 H2/H1 升高，而偏向稀有等位基因的程度较弱或没有 [9, 10, 12]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [3, 4, 7, 9, 10, 12]。

### 9.2.3 何时预期软扫荡

原文献有两种标度突变率，须分开使用。Hermisson 和 Pennings（2005）分析二倍体群体，定义 Θ_u = 4 Ne u，其中 Ne 为有效群体大小，u 为有利突变率 [9]。他们发现，当选择较弱，或选择系数和突变率都较高时，来自现存变异的适应占优；在突变率和/或选择系数较高时，软扫荡很可能出现 [9]。Pennings 和 Hermisson（2006）分析单倍体群体，定义 Θ = 2 Ne u 和 M = 2 Ne m [10]。其一阶概率为：含 n 个拷贝的样本中，适应性等位基因具有多于一个起源的概率为 P(soft) = 1 − ∏ i / (i + Θ)，其中 i = 1 … n − 1 [10]。他们指明，来自反复突变的软扫荡在 Θ < 0.01 时很少见，Θ 介于 0.01 与 0.02 之间时约出现于 5% 的情形，0.01 < Θ < 1 处于过渡区间，Θ > 1 时几乎全部为软扫荡；若有利等位基因经反复迁移引入，把 Θ 换为 M 后结果类似 [10]。在一阶近似下，该概率仅取决于 Θ 和样本量，与选择强度无关 [10]。

图 9.2 绘制的是同一 Ewens 乘积，横轴标为 θ = 4Neu，采用 Hermisson 和 Pennings（2005）的二倍体式 4 Ne u 标度。曲线形状取决于代入的标度突变率数值。因为 Θ_u = 2 Θ，4 Ne u 轴上的同一数值等于 2006 年单倍体 Θ 值的两倍。图 9.3 则沿用 2006 年的单倍体定义 Θ = 2 Ne u 及该文给出的区间边界（图 9.3）[9, 10]。

![图 9.3](../figures/ch09/fig09_3_soft_sweep_regimes.png)

**图 9.3.** 软扫荡的计算区间。(a) Ewens 公式给出的 P(soft) 和 P(hard) 随 Pennings 和 Hermisson（2006）单倍体速率 Θ = 2 Ne u 的变化，样本量为 n = 20 和 n = 50。条带标出 Θ < 0.01（很少见）、0.01 < Θ < 1（过渡）和 Θ > 1（几乎全部为软）。对 n = 20，P(soft) 在 Θ = 0.01 时为 0.035，在 Θ = 0.02 时为 0.068，在 Θ = 1 时为 0.950。(b) 现存变异的示意性二项建成模型，条件为至少有一个拷贝建成；p_est 取值为示意性参数，不是经验估计。(c) 在示意性输入下比较突变、现存变异和迁移；突变和迁移使用同一 Ewens 映射。曲线为计算示意，不是经验数据集。由 [`scripts/fig09_3_soft_sweep_regimes.py`](../scripts/fig09_3_soft_sweep_regimes.py) 生成。

![图 9.4](../figures/ch09/fig09_4_spatial_sweep_signatures.png)

**图 9.4.** 示意性搭便车扫描，参数为 s = 0.01、4Ns = 1000、每碱基重组率 1 × 10^−8。(a) 相对中性基线的核苷酸多样性。(b) Tajima’s D。(c) Fay 和 Wu 的 H。(d) 单倍型纯合度统计量 H12 和 H2/H1。硬扫荡曲线在目标位点显示深的多样性低谷、负的 Tajima’s D 和 Fay–Wu H、高 H12 和低 H2/H1。软扫荡曲线显示较浅的低谷和较高的 H2/H1。灰色条带标出硬扫荡的软肩部，那里多样性部分恢复。曲线为计算示意，不是经验数据集，也不是已发表的基因组扫描。由 [`scripts/fig09_4_spatial_sweep_signatures.py`](../scripts/fig09_4_spatial_sweep_signatures.py) 生成。

Ewens 公式不仅给出 P(soft)，还能给出完整的单倍型数目分布。对含 n 个拷贝的样本，
Pr(K = k | n, Θ) = Θ^k |S_n^(k)| / [Θ (Θ+1) … (Θ+n−1)]，
其中 S_n^(k) 是第一类无符号斯特林数，且 E[K] = Σ_{i=0}^{n−1} Θ/(Θ+i) [10, 94]。对 n = 20，计算结果为：Θ = 0.01 时 P(K = 1) = 0.9652，Θ = 0.10 时为 0.7067，Θ = 1 时为 0.0500；在这三个速率下，E[K] 分别为 1.0353、1.3399 和 3.5977（图 9.5a,b）。在 Θ = 1 时，P(K ≥ 4) = 0.4978，样本常常携带四条或更多祖先单倍型。更大样本会提高 E[K]。在 Θ = 1 时，n = 50 的 E[K] 达到 4.4992（图 9.5b）。

![图 9.5](../figures/ch09/fig09_5_ewens_standing_transition.png)

**图 9.5.** Ewens 单倍型数目分布与现存变异建成。(a) 样本量为 n = 20 时，祖先单倍型数 K = 1、2、3 以及 K ≥ 4 的 Ewens 概率，横轴为 Pennings 和 Hermisson（2006）的单倍体速率 Θ = 2 Ne u。上轴给出 Hermisson 和 Pennings（2005）的二倍体标度 Θ_u = 4 Ne u = 2Θ。对 n = 20，P(K = 1) 在 Θ = 0.01 时为 0.9652，在 Θ = 0.10 时为 0.7067，在 Θ = 1 时为 0.0500。(b) n = 20 和 n = 50 的祖先单倍型期望数目。在 Θ = 1 时，n = 20 的 E[K] 为 3.5977，n = 50 的 E[K] 为 4.4992。(c) Hermisson 和 Pennings（2005）对现存变异的泊松近似；加性选择下，建成拷贝数的均值为 λ = 2 Ne s x。曲线是多于一个拷贝建成的无条件概率。在 2 Ne s = 200 且 x = 0.010 时，λ = 2.000，P(k > 1) = 0.5940。(d) n = 20 的过渡区间：P(K = 1)、P(K = 2) 和 P(K ≥ 3)，并标出 2006 年的区间 Θ < 0.01、0.01 < Θ < 1 和 Θ > 1。曲线由所引公式计算，不是经验样本。由 [`scripts/fig09_5_ewens_standing_transition.py`](../scripts/fig09_5_ewens_standing_transition.py) 生成。

若选择启动前等位基因已存在于群体中，只要多个拷贝逃过随机丢失，同样预期产生软扫荡 [9, 11]。Hermisson 和 Pennings 将该过程近似为泊松分布：建成拷贝数的均值为 λ = 2 h α_b x，其中 α_b = 2 Ne s_b，x 是选择开始时的频率 [9]。加性选择下有 h = 1/2。此时 λ = 2 Ne s x，多于一个拷贝建成的无条件概率为 1 − (1 + λ) exp(−λ)。当 2 Ne s = 200 且 x = 0.010 时，λ = 2.000，该概率为 0.5940；当 2 Ne s = 50 且 x = 0.050 时，λ = 2.500，概率升至 0.7127（图 9.5c）。在这类第二型软扫荡中，参与拷贝彼此血缘同一；即便突变率很低，只要现存等位基因相对优势较高，这类软扫荡依然常见 [9]。相较新突变，来自现存变异的适应往往演进更快，固定更多小效应等位基因，也更容易推动隐性等位基因扩散 [44]。Innan 和 Kim 证明，强人工选择下，原本中性的等位基因固定后残留多少连锁变异，取决于其初始频率 [64]。Wilson、Petrov 和 Messer 将反复突变理论扩展至群体大小变化的情形，证明瓶颈可从最初的软扫荡中清除除一条以外的全部适应性谱系，使清除变硬 [109]。

### 9.2.4 扫描的可靠性

经验基因组扫描往往会漏掉大量选择目标。当受正选择的等位基因呈隐性，或源自原本中性的现存变异时，漏检比例更高 [13]。包括 nSL 在内的单倍型检验仍对群体历史假设敏感 [49]，因此区分现存变异清除与新发突变清除，必须在显式模型下组合多种统计量 [45]。Booker、Jackson 和 Keightley 综述了基于分歧、多样性与单倍型结构的正选择检测方法，指出相关检验已在多个物种中报告普遍的适应性分子演化 [76]。Cutter 和 Payseur 认为，硬扫荡与软扫荡、群体历史以及混杂的基因组变量，都可能造成物种间连锁选择信号的差异 [77]。软肩部效应还意味着，被归为软扫荡或不完全清除的窗口实际可能位于硬扫荡的侧翼 [67]。

## 9.3 支持证据

### 9.3.1 人类个案

长程单倍型检验在人类基因组中找出了多处强候选清除，涉及皮肤色素和毛囊发育相关基因，以及同一群体中同通路受选择的成对基因 [8]。乳糖酶持续性是最经典的案例。Enattah 等将成人型低乳糖酶活性定位至 47 kb 区间，并在 LCT 上游约 14 kb 处发现变异 C/T−13910；在芬兰家系和来自四个群体的 236 名个体中，该位点与生化证实的乳糖酶非持续完全关联 [115]。Bersaglieri 等在 LCT 周边 3.2 Mb 内分型 101 个 SNP，发现与乳糖酶持续性相关的两个等位基因标记了一条常见单倍型，在北欧来源群体中频率约 77%，在逾 1 Mb 范围内基本未被打断，强选择估计发生于过去 5,000–10,000 年内 [116]。东非人群的乳糖酶持续性源于与欧洲不同的突变与单倍型背景，非洲等位基因同样呈现延伸的单倍型纯合度，符合过去约 7,000 年内的一次清除 [14]。Itan 等借助欧洲新石器时代群体扩散模拟推断，乳糖酶持续性与乳业可共同演化，且 −13,910*T 等位基因在早期新石器时代中欧人群中极少或缺失 [117]。

全基因组扫描又找出一批候选位点。Voight 等在尚未固定的等位基因上发现了广泛的近期选择信号 [7]。Pickrell 等扫描人类基因组多样性–CEPH 群体中的 53 个群体，细化了已知清除的地理分布，并报告先前未被认识的候选位点，包括非非洲群体中 NRG–ERBB4 发育通路的基因 [69]。Barreiro 等分析 280 万个 HapMap 二期 SNP 发现，正选择提升了基因区域的群体分化，主要发生在非同义变异和 5′-UTR 变异上 [70]。Grossman 等提出多重信号复合（CMS），整合多种清除足迹检验，将群体特异选择信号定位至中位数 55 千碱基，并识别出已知及新的候选因果变异 [68]。

针对具体位点的起源与年代，不同方法得出的判断也有所分化。Peter、Huerta-Sanchez 和 Nielsen 对人类七个强清除应用近似贝叶斯计算（Approximate Bayesian Computation，ABC），推断 ADH1B、LCT 和 EDAR 似乎由新突变引发清除，ASPM 和 PSCA 最可能源于现存变异，TRPV6 显示选择信号，G6PD 则既不符合中性模型也不符合清除模型，大概率归因于平衡选择 [45]。Ferrer-Admetlla 等在 HapMap3 约鲁巴人数据上使用 nSL，检出脂质代谢基因受选择的强证据 [49]。CLUES 随后推断了欧洲人 MCM6 和汉族人 EDAR 的频率轨迹，发现 EDAR 远比先前声称的古老 [57]。争议案例同样存在。Stephens 等根据单倍型溯祖估计 CCR5-Δ32 起源于约 700 年前（范围 275–1,875 年），并将欧亚频率梯度解读为符合历史选择事件 [122]；但 Sabeti 等用更密集的图谱与全基因组对照重估后，发现 CCR5-Δ32 上的变异相对其他位点并不突出 [123]。此外，Tishkoff 等证明与疟疾抗性相关的 G6PD A− 和 Med 等位基因独立起源，频率增速快于漂变预期；A− 定年在过去 3,840–11,760 年，Med 定年在过去 1,600–6,640 年 [124]。

### 9.3.2 果蝇中的软扫荡

果蝇杀虫剂抗性位点提供了典型例证。在 D. melanogaster 的 Ace 位点上，多个抗性等位基因在群体内迅速且反复产生，意味着有效群体足够大，适应不受突变限制 [15]。Mutero 等鉴定出五个降低杀虫剂敏感性的 Ace 点突变，并发现多个突变可组合在同一蛋白上 [120]。Menozzi 等后来检出四个广泛分布的 Ace 突变（I161V、G265A、F330Y 和 G368A），它们单独或组合出现，多数自然群体携带多种等位基因混合 [121]。在另一抗性基因上，Daborn 等证明 D. melanogaster 的 DDT 抗性与 Cyp6g1 过转录相关，仅该基因过转录便足以且必要地产生抗性；抗性等位基因在 Cyp6g1 的 5′ 端携带 Accord 转座子插入，并已扩散至全球 [118]。Schmidt 等随后描述了 Cyp6g1 上涉及拷贝数变异和另两个转座子插入的自然等位基因系列，衍生程度更高的等位基因带来更强的 DDT 抗性 [119]。

基于这些线索，Garud 等提出 H12 和 H2/H1 统计量，发现北美果蝇排名前 50 的峰由软扫荡产生的可能性高于硬扫荡（图 9.1）[12]。他们也指出，所综述的三个已确认 D. melanogaster 近期适应案例均表现为软扫荡 [12]。Garud、Messer 和 Petrov 后来重述了该单倍型分类框架，报告同一北美扫描将 Ace、Cyp6g1 和 CHKov1 均识别为软扫荡位点 [110]。这一结论随后遭到质疑。Harris、Sackman 和 Jensen 重新检查了该研究，以及一项人类分类器研究和一项病毒分析，发现在现实群体历史下，硬扫荡和中性模型的假阳性率都非常高 [24]。

### 9.3.3 机器学习

机器学习分类器也被引入清除判别。S/HIC 及其适用于未定相数据的后继方法 diploS/HIC 将窗口分为硬扫荡、软扫荡、连锁或中性四类，不易受群体历史设错干扰 [16, 17]。应用于六个人类群体时，S/HIC 提示近期适应大部分属于软扫荡 [18]。Elhaik 和 Graur 则指出，由于研究缺少事先已知按中性、硬扫荡或软扫荡演化的实测基因组片段，该监督分类器完全在模拟数据上训练 [78]。对非洲和美洲 Aedes aegypti 样本开展的机器学习扫描同样报告，软扫荡比硬扫荡更常见 [79]。

### 9.3.4 理论综述

已有几篇综述总结了清除理论进展。Stephan 以及 Hermisson 和 Pennings 总结了清除模型如何扩展至群体结构、清除间干扰和现存变异适应 [19, 20]。Messer 和 Petrov 综述了经由软扫荡发生的快速适应，认为软扫荡可能在许多物种中占主导 [66]。Booker、Jackson 和 Keightley 综述了检测正选择的全基因组方法 [76]。Cutter 和 Payseur 综述了跨物种的连锁选择信号，并将硬扫荡与软扫荡列为可造成类群间差异的特征之一 [77]。

## 9.4 反面证据与难点

### 9.4.1 人类中硬扫荡可能很少

人类近期演化中的经典清除可能很少。在 179 个人类基因组中，人类特有氨基酸替代周边的多样性低谷并不比同义替代周边更深，提示过去约 25 万年里经典清除并非人类适应的主要方式 [21]。Pritchard、Pickrell 和 Coop 认为，不留下经典清除信号的多基因适应可能作用更突出 [22]。他们还写道，数据显示强选择使新突变在特定群体中迅速固定的情形并不常见 [22]。

### 9.4.2 软扫荡的结论有争议

软扫荡占主导的论断面临方法学质疑。Jensen 认为，现有经验和实验证据尚不支持适应不受突变限制的模型 [23]。Harris、Sackman 和 Jensen 重新检查了三项报告软扫荡普遍存在的研究，发现在现实群体历史下，这些方法在硬扫荡和中性模型下的假阳性率都非常高 [24]。Harris 和 Jensen 后来论证，选择的基因组扫描应作为溯祖模型选择问题来处理，因为现有方法在现实群体历史下常表现为真阳性率低或假阳性率高 [107]。Johri 等建议，统计推断应从同时包含突变、重组、群体历史、纯化选择和背景选择的基线模型出发 [105]。

训练集偏差与其他演化过程也会干扰判定。Elhaik 和 Graur 指出，人类 S/HIC 分析缺少供训练的经验标签片段，因此模拟训练分类器的推断直接依赖训练模拟 [78]。软肩部模拟显示，简单汇总统计量未必能分开硬扫荡与软扫荡，因为硬扫荡的侧翼常呈现出与软扫荡相似的模式 [67]。此外，波动选择也能在不固定的情况下维持多态性：Bergland 等在一个北美果园的 D. melanogaster 群体中发现数百个呈季节性振荡的多态位点，符合平衡选择维持可能长达数百万年的等位基因 [55]。

### 9.4.3 群体历史

群体历史是选择扫描的主要干扰源。经验离群值扫描会漏掉许多甚至大部分选择目标；在瓶颈之后、针对隐性等位基因或现存变异选择时，假发现率进一步升高，检出的位点只是有偏子集 [13]。Jensen、Kim、DuMont、Aquadro 和 Bustamante 表明，Kim 和 Stephan 的复合似然比检验对未被察觉的群体结构或近期瓶颈并不稳健，部分参数组合下假阳性率接近 90% [112]。Harris 等发现，在拟合良好的群体历史下，硬扫荡足以解释原先被归作软扫荡的数据 [24]。Cutter 和 Payseur 同样将群体历史视作比较物种间连锁选择信号时的遮蔽因素 [77]。

### 9.4.4 背景选择

连锁位点上的纯化选择同样降低多样性并使频率谱偏斜，因此清除扫描需要纳入背景选择的零模型（第 8 章）[19]。Charlesworth 和 Jensen 综述了选择清除、背景选择、联合超显性与 Hill–Robertson 干扰，强调将这些足迹与群体历史区分开来的困难 [106]。关于混淆程度，学界看法并不一致。Schrider 论证，背景选择并不模仿选择清除所产生的多样性、频率谱与连锁不平衡组合模式，两者不能互相替代来解释局部低谷 [108]。Ewing 和 Jensen 则发现，忽略背景选择会使近似贝叶斯群体历史推断产生偏倚 [113]。Johri、Charlesworth 和 Jensen 进一步证明，评估适应过程之前，需要先建立联合推断群体历史与纯化选择的零模型 [114]。正因如此，SweepFinder 通常只利用变异位点；Huber 等在模拟中证明，加入不变位点、外类群固定差异以及体现背景选择的局部有效群体大小降低，能在控制突变率变异的同时提升检测功效与定位精度 [59]。Braverman 等此前也发现，Drosophila 中部分多样性降低的位点缺少简单搭便车预期的稀有变异偏斜，单凭多样性低谷不足以作出诊断 [61]。

## 9.5 地位与理由

### 9.5.1 地位标签及其理由

**选择清除已验证；硬扫荡与软扫荡的相对频率有争议。** 个别清除已获功能和表型研究证实 [14, 25]，软扫荡理论也已确立 [9, 10]。全基因组层面的主导模式却结论冲突 [18, 21, 24]。答案取决于本身并不确定的群体历史模型。Messer 和 Petrov 认为软扫荡可能是许多物种的主要方式 [66]，Harris、Sackman 和 Jensen 以及 Elhaik 和 Graur 则对支持该结论的全基因组证据提出异议 [24, 78]。

### 9.5.2 什么结果会改变判断

厘清两类清除的相对频率，需要摆脱脆弱的群体历史假设。分类器须在现实群体历史模型下 [24] 通过低假阳性率验证，这些模型还应纳入突变率变异与背景选择 [59]。时间序列数据可提供直接观测。古 DNA [30, 56] 和演化重测序（evolve-and-resequence，E&R）实验 [51] 能在选择过程中追踪等位基因轨迹，只是古代数据集仍受死后损伤、片段化、低覆盖度和通常偏低的样本量限制 [56]。

跨类群经验研究尚无统一流程。Booker、Jackson 和 Keightley 综述了跨物种应用的检测方法 [76]，Cutter 和 Payseur 探讨了连锁选择信号为何在物种间存在差异，其中包括硬扫荡与软扫荡的可能分化 [77]。Colosimo 等表明，同一主效位点解释了两个相距很远的刺鱼群体中平行的骨板减少 [80]。该团队后续将该位点鉴定为 EDA，发现全球低骨板淡水群体反复使用来自一条祖先低骨板单倍型的 EDA 等位基因；该单倍型已超过二百万年，至今仍以低频存在于海洋鱼中，构成了现存变异通向平行适应的途径 [128]。Jones 等测序海洋和淡水刺鱼后得出结论：包括染色体倒位在内的全球共享现存变异再利用，促成了反复的海洋–淡水分化 [129]。Hohenlohe 等用测序 RAD 标签扫描海洋与淡水刺鱼群体，在独立起源的淡水群体间发现平行分化的基因组区段 [81]。此外，Huang 等在水稻驯化中识别出 55 个选择清除 [84]，Lai 等推断 24 个非编码区的现存变异是一种鸣禽高低海拔适应的主要遗传来源 [82]，Ketchum、Matute 和 Schrider 对 Aedes aegypti 的机器学习扫描报告软扫荡比硬扫荡更常见 [79]。目前仍缺乏一套共同流程，用来在植物、动物和微生物之间统一报告硬扫荡与软扫荡的频率。

## 9.6 植物、作物与葡萄

### 9.6.1 玉米

玉米驯化研究提供了经典清除案例。Wang 等发现，玉米驯化中对 teosinte branched1（tb1）的选择效应局限于调控区，蛋白编码区检测不到信号，高重组率和漫长驯化期可能限制了清除范围 [26]。Studer、Zhao、Ross-Ibarra 和 Doebley 后来证实，该调控区中的 Hopscotch 转座子插入增强了 tb1 表达，部分解释了玉米更强的顶端优势；该插入早于驯化至少 1 万年，说明选择作用于现存变异 [25]。在全基因组层面，Hufford 等发现了驯化后多样性恢复、可能来自野生近缘种的渐渗，以及驯化期选择强于改良期的证据 [27]。Innan 和 Kim 此前也证明，对原本中性等位基因发生的驯化清除不一定清空连锁变异，残留多样性取决于初始频率 [64]。

水稻与大豆提供了其他作物的驯化对照。Huang 等测序了 446 份野生 Oryza rufipogon 材料和 1,083 份栽培籼稻与粳稻品种，识别出驯化期发生的 55 个选择清除 [84]。Wang 等克隆了大豆持绿 G 基因，表明其控制种子休眠并在大豆驯化中带有选择证据，同时报告水稻和番茄的直系同源基因在驯化中也显示选择证据 [85]。水稻扫描与大豆单基因研究均锁定了候选驯化目标，其中大豆基因研究属于单独的候选驯化目标 [85]；要估计水稻驯化清除中有多大比例始于现存变异，仍需等位基因年龄或祖先证据 [64, 84]。

### 9.6.2 葡萄

葡萄基因组扫描检出了多类驯化性状选择。在 472 份 Vitis 材料中，Liang 等发现了与浆果可食性和抗逆性相关的选择清除 [28]。在 345 份野生和栽培葡萄中，Xiao 等用机器学习推断软扫荡是人工选择的主要信号，并发现芳香化合物合成基因富集于既受选择又来自欧洲野生葡萄渐渗的区域 [29]。群体分型与重测序也查明了渐渗来源。Myles 等对 1,000 多份栽培葡萄及其野生近缘种分型，支持 vinifera 起源于近东，并检出葡萄进入欧洲时来自当地 sylvestris 的渐渗 [86]。Dong 等分析 3,525 份栽培和野生材料，推断约 1.1 万年前在西亚和高加索发生了两次驯化，并报告了对浆果适口性、雌雄同花、麝香风味和果皮颜色的选择 [87]。

### 9.6.3 克隆作物

克隆作物中，单个品种就是一个基因型。清除随育种者选择亲本而在品种间发生。葡萄重测序扫描常混杂选择、系谱结构和渐渗 [28, 29]，因此需要包含这三项因素的群体历史零模型。Balloux、Lehmann 和 de Meeûs 表明，高比例克隆繁殖会提高杂合度以及单个位点可维持的等位基因数，基因型多样性则随克隆程度升高而下降 [88]。Myles 等发现，vinifera 内部的多样性包含在由优良品种杂交产生的近缘系谱网络中，并伴随营养繁殖 [86]。Dong 等的 3,525 份材料群体同样记录了驯化、扩散和性状选择历史下的栽培多样性 [87]。

## 9.7 用公开数据检验

### 9.7.1 数据

清除扫描可用的公开数据包括用 SweeD 扫描的千人基因组计划 1 号染色体 [48]、果蝇遗传参考群体（Drosophila Genetic Reference Panel）[12]、75 份野生、地方品种和改良玉米品系的全基因组重测序 [27]，以及已发表的葡萄重测序群体 [28, 29]。样本量越大，检测精度越高 [48]。实验 Pool-Seq [52] 与古 DNA 时间断面 [30] 提供了纵向时间数据。刺鱼 RAD 标签群体 [81]、野生和栽培材料的水稻重测序 [84] 以及鸣禽基因组 [82]，则将经验选择扫描扩展至人类、果蝇和上述作物群体之外。

### 9.7.2 工具

检测工具按统计思路分为几类。在频率谱复合似然扫描方面 [5]，SweepFinder2 提高了灵敏度、对突变率变异和背景选择的稳健性以及对重组图谱的支持 [47]；SweeD 提供并行化、支持检查点的扩展版本，单线程顺序运行速度比 SweepFinder 最高快 22 倍，可扩展至数千条序列，并能依据群体历史模型计算中性频率谱 [48]。Vy 和 Kim 提出一种检测不完全清除的复合似然方法，利用携带与不携带有利等位基因的染色体之间的对比 [111]。单倍型与分类工具中，Selscan 计算 iHS [7]；nSL 无需遗传图谱即可检测不完全硬扫荡和软扫荡，并对重组率变异稳健 [49]；H12 和 H2/H1 针对软扫荡结构 [12]；diploS/HIC 面向未定相数据分类 [17]；CLUES 则在祖先重组图上近似计算全似然 [57]。

谱系推断与模拟工具同样常用。Relate 估计数千个样本的全基因组谱系，已应用于千人基因组计划单倍型 [71]。tsinfer 在大型群体数据集中推断全基因组历史，已用于千人基因组、西蒙斯基因组多样性计划和英国生物样本库 [72]。Wohns 等推断了现代和古代基因组的统一谱系 [73]。在专项扫描上，VolcanoFinder 依据受体物种多态性扫描适应性渐渗 [91]；Lee 和 Coop 提出复合似然方法，将独立突变、共享现存变异和基因流区分为趋同适应的不同方式 [83]。零模型模拟多使用 msprime 或 discoal [74, 75]：msprime 为大样本模拟带重组的溯祖过程 [74]，discoal 则在非平衡群体历史下模拟硬扫荡和软扫荡，包括针对适应性等位基因反复突变的清除 [75]。

### 9.7.3 分析

清除扫描应从零模型构建起步。先用远离基因的假定中性位点拟合群体历史模型，再在该模型下模拟中性数据、硬扫荡和软扫荡。在实测和模拟数据上计算扫描统计量，并按模拟分布（避免取经验百分位）设定阈值 [13]。只有模拟表明在当前样本量和群体历史下两类可分，才将窗口归为硬扫荡或软扫荡 [24]。外类群固定差异和局部有效群体大小降低可控制突变率变异与背景选择 [59]。模拟还应纳入硬扫荡侧翼窗口，因为这些肩部可能类似于软扫荡或不完全清除 [67]。

本章配套脚本均已提供。脚本 [`scripts/ch09_sweeps_figures.py`](../scripts/ch09_sweeps_figures.py) 计算样本中适应性等位基因有多于一个起源的概率（图 9.2）；[`scripts/fig09_3_soft_sweep_regimes.py`](../scripts/fig09_3_soft_sweep_regimes.py) 绘制 2006 年单倍体区间（图 9.3）；[`scripts/fig09_4_spatial_sweep_signatures.py`](../scripts/fig09_4_spatial_sweep_signatures.py) 绘制示意性空间扫描（图 9.4）；[`scripts/fig09_5_ewens_standing_transition.py`](../scripts/fig09_5_ewens_standing_transition.py) 绘制 Ewens 单倍型数目分布和现存变异建成曲线（图 9.5）；[`scripts/fig09_6_spatial_rs_footprints.py`](../scripts/fig09_6_spatial_rs_footprints.py) 绘制 r/s 轴上的示意性足迹（图 9.6）。

### 9.7.4 什么结果会推翻这一理论

证伪该理论的标准很直接。在重组正常的区域中，若一个功能已确认的强适应性等位基因周围既无连锁多样性降低，也无单倍型结构，这一理论将被推翻 [35]。

## 9.8 近年新发现（2015–2026）

### 9.8.1 时间序列和演化重测序数据直接观察到选择清除

时间序列数据可直接观测选择清除。2010 年，Burke 等对经历超过 600 代加速发育（快约 20%）实验室选择的 D. melanogaster 群体进行重测序，在 688,520 个中等频率 SNP 中发现几十个分化区段，但未出现使新无条件有利突变固定的经典清除，指向不完全清除或软扫荡 [32]。自 2015 年起，直接的时间序列已在全基因组尺度追踪选择 [30, 56]。Mathieson 等扫描了公元前 6500 年至公元前 300 年的 230 个古代欧亚大陆西部个体（其中 163 个为新报道，包括安纳托利亚新石器时代农民和公元前 5600 年至公元前 300 年的萨马拉草原时间断面），检出作用于饮食、色素沉着和免疫的选择，以及两次作用于身高的选择事件 [30]。Skoglund 和 Mathieson 综述了史前人类基因组如何记录非洲、欧洲与大洋洲的农业扩张以及塑造表型多样性的自然选择，指出亚洲和非洲的研究依然不足 [31]。Dehasque 等总结，古 DNA 时间序列能在等位基因变化之前、期间和之后量化选择，但死后损伤、片段化、低覆盖度及通常较低的样本量仍是限制因素 [56]。

实验演化提供了另一类时间数据。Long 等综述了涵盖 RNA、细菌、酵母和 D. melanogaster 的演化重测序研究，将结果差异主要归因于起始群体大小、预先存在的变异、重组率和适应性景观 [51]。Good 等每 500 代对 12 个 E. coli 群体测序一次、持续 6 万代，观察到持续而快速的分子适应，伴随相互竞争的有利变异、多数群体中的准稳定共存，以及上位性和历史偶然性引起的选择目标转移 [50]。Barghi 等将 10 个 D. simulans 重复群体暴露于新温度环境中，记录到趋同表型和 99 个受选择等位基因（平均选择系数 s = 0.059），每个等位基因只在部分重复群体中频率上升，更契合冗余和数量性状模型，偏离独立清除预期 [33]。Buffalo 和 Coop 通过解析推导表明，数十代间中性等位基因频率变化的时间自协方差可估计加性适合度方差、漂变有效群体大小及连锁选择方差所占比例 [54]。基于现代基因组，CLUES 在模拟中的选择检测功效高于 nSL 和 SDS，推断了欧洲人 MCM6 和汉族人 EDAR 的频率轨迹（发现 EDAR 比先前声称的古老得多），在 ASIP、KITLG 和 TYR 上发现强选择证据（尤其集中在过去 5,000 年内），在 OCA2/HERC2 上发现古老得多的选择，在 TYRP1 上则未见选择证据 [57]。

新方法已能在大样本上重建谱系。Speidel 等提出的 Relate 可扩展至超过 10,000 条序列，估计枝长、突变年龄和历史群体大小，并应用于来自 26 个人类群体的千人基因组计划单倍型 [71]。Kelleher 等提出的 tsinfer 以与早期方法相当的精度推断全基因组历史，同时处理规模大得多的序列集，已应用于千人基因组、西蒙斯基因组多样性计划和英国生物样本库 [72]。Wohns 等推断了现代与古代基因组的统一谱系，并用古代样本约束和标定亲缘关系 [73]。三者各有侧重：Relate 估计突变年龄 [71]，tsinfer 与 Wohns 等推断谱系 [72, 73]，CLUES 则推断选择和等位基因频率轨迹 [57]。

野生动物和病原体中也有明确记录。Lai 等重测序 80 个鸣禽基因组，推断 24 个非编码区中的现存变异是高低海拔适应的主要来源 [82]。Lee 和 Coop 提供了基于模型的检验，将独立突变、共享现存变异和基因流区分为趋同适应的不同途径 [83]。Linnen 等研究内布拉斯加沙丘浅色鹿鼠，推断衍生 Agouti 等位基因在沙丘形成后重新起源，属于新突变驱动的近期局部适应案例 [130]。Wootton 等在 pfcrt 周边发现广泛连锁不平衡和至少四次氯喹抗性奠基事件，其中一条抗性单倍型在亚洲和非洲大部分地区达到高频 [125]。Ariey 等将 K13 螺旋桨结构域中的突变与体外和体内青蒿素抗性联系起来 [126]。Anderson 等随后于 2001 年至 2014 年间追踪泰国西部的 kelch13，描述了 32 个独立编码突变，并将抗性上升解释为由较大突变目标和较高群体突变供给驱动的、仍在进行的软扫荡 [127]。

### 9.8.2 机器学习检测选择清除及其局限

监督式机器学习已用于检测清除。Schrider 和 Kern 将其综述为群体基因组学的新兴范式，指出近期应用优于竞争方法，但整体仍未得到充分利用 [35]。S/HIC 和 diploS/HIC 将窗口分类为硬扫荡、软扫荡、连锁或中性，对群体历史设定错误具有稳健性 [16, 17]；用于六个人类群体时，S/HIC 提示软扫荡占近期适应的大部分 [18]。在汇总统计量之外，Flagel、Brandvain 和 Schrider 将序列比对编码为图像，供无似然卷积神经网络（convolutional neural network，CNN）应用于多个演化问题，发现 CNN 往往达到或超过现有方法的准确度，包括尚无详细理论处理的问题 [42]。

另有若干框架直接对相关统计量建模。Sugden 等提出在群体历史模拟上训练的概率方法 SWIF(r)，对选择统计量的联合分布建模并计算各位点的后验清除概率；在南部非洲 45 名 ‡Khomani San 狩猎采集者中，SWIF(r) 发现代谢和肥胖基因存在适应性富集 [43]。Mughal 和 DeGiorgio 提出结合趋势滤波与正则化的惩罚回归方法 Trendsetter，用于处理空间相关统计量；Trendsetter 可分类硬扫荡和软扫荡，对大量缺失数据和强背景选择保持稳健，功效与现有同类方法相当，并检出了欧洲人中的 LCT、东亚人中的 EDAR 及新的人类候选位点 [58]。然而，分类器仍对训练假设敏感。Harris、Sackman 和 Jensen 重审软扫荡结论，发现在现实群体历史的中性和硬扫荡模型下假阳性率均很高 [24]。Elhaik 和 Graur 指出，人类 S/HIC 研究缺少有经验标签的基因组片段，因此完全在模拟数据上训练 [78]。Ketchum、Matute 和 Schrider 将能检测硬扫荡和软扫荡的机器学习方法用于非洲和美洲的 Aedes aegypti 样本，报告软扫荡比硬扫荡更常见 [79]。软肩部模拟构成另一项限制：训练用于识别软扫荡的分类器，同样可能在硬扫荡侧翼给出阳性判定 [67]。

### 9.8.3 多基因适应信号弱于最初的报道

早期研究曾报告多基因适应信号。2014 年，Berg 和 Coop 将加性全基因组关联研究（genome-wide association study，GWAS）效应值与跨群体中性遗传值漂变模型相结合，在人类基因组多样性计划（Human Genome Diversity Panel）中报告了身高及另外若干性状的假定局部多基因适应信号，同时也指出了注意事项 [36]。2016 年，Field 等提出单例密度评分（singleton density score，SDS），分析了 3195 个 UK10K 基因组。SDS 反映现代英国人祖先在过去约 2000 至 3000 年间的等位基因频率变化；对 3000 个样本而言，SDS 的时间尺度约为 75 代，SDS 对 100 多代以前就已停止的选择几乎检测不到信号。他们报告乳糖酶和主要组织相容性复合体有强选择信号，选择有利于金发和蓝眼，并认为近期对身高增加的选择推动了近乎全基因组的等位基因频率变化 [39]。

同质生物样本库的复检削弱了身高结论 [37, 38]。早期研究依赖 GIANT 联盟荟萃分析的效应值；Sohail 等在英国生物样本库（UK Biobank）中重复这些分析时表明，由大量未达显著性阈值的 SNP 构建的多基因适应信号对未经校正的群体分层极为敏感，典型多基因评分应谨慎解读 [37]。Berg 等独立在英国生物样本库中发现，欧洲人多基因身高信号大幅减弱或消失，证实先前分析受群体分层混淆，目前身高上的强多基因适应缺乏支持，GWAS 中的分层校正也未必总是充分 [38]。学界对多基因检验随之趋于审慎。Novembre 和 Barton 建议谨慎解读多基因选择检验 [40]，Barton、Hermisson 和 Nordborg 强调解读基于 GWAS 的人类变异论断时须格外小心 [41]。Barghi、Hermisson 和 Schlötterer 在广泛综述中则认为多数适应过程是多基因的，并指出位点异质性和重复群体间的非平行性是冗余的标志 [34]。Pritchard、Pickrell 和 Coop 此前已论证，多基因适应可在没有经典清除信号的情况下实现快速表型变化 [22]。

## 9.9 常见错误

1. 跳过中性模拟分布，直接将经验离群值当作选择的确凿证据 [13]。经验分布不能替代零模型校准。
2. 见到几条单倍型就判定为软扫荡。古老硬扫荡或瓶颈同样可能给出一致结果 [24]。
3. 把硬扫荡侧翼误判为软扫荡或不完全清除。硬扫荡肩部上的重组可以模仿这两类信号 [67]。
4. 单凭多样性降低就认定选择清除。背景选择 [19, 59]、突变率变异 [59] 和重组率变异 [49] 都会混淆多样性与清除统计量。
5. 阅读软扫荡概率曲线时混用标度定义。Hermisson 和 Pennings（2005）采用二倍体标度 Θ_u = 4 Ne u，Pennings 和 Hermisson（2006）采用单倍体标度 Θ = 2 Ne u [9, 10]。
6. 缺乏功能或关联证据就宣布驯化基因。经验扫描存在假发现率 [13]，tb1 等目标都需要功能研究加以确认 [25]。
7. 把克隆作物群体当作随机有性样本来扫描。这类分析必须采用包含系谱和营养繁殖的零模型。

## 9.10 未解决的问题

### 9.10.1 在不同物种中，适应有多大比例经由硬扫荡、软扫荡或多基因变化完成 [18, 22, 24]？

同一物种内的估计也常常分歧。在人类中，氨基酸替代周边的多样性提示经典清除很少 [21]，多基因适应被提出为更主要的贡献者 [22]，S/HIC 却推断软扫荡占近期适应的大部分 [18]，而 Harris、Sackman 和 Jensen 表明现实群体历史下的硬扫荡会模仿软扫荡 [24]。人类和 Drosophila 均已有群体基因组数据集 [12, 18, 21]；实验室研究则记录了 15 代后近 5,000 个偏离 SNP（假发现率 < 0.005%）[53]、超过 600 代的不完全清除或软扫荡 [32]，以及冗余的多基因变化 [33]。在这两个系统之外，刺鱼研究记录了平行适应：同一主效位点解释了平行的骨板减少 [80]，刺鱼 RAD 扫描也检出平行分化 [81]。水稻重测序识别出 55 个驯化清除 [84]，一项鸣禽研究将高低海拔适应主要归因于现存变异 [82]，一项 Aedes aegypti 机器学习扫描则报告软扫荡比硬扫荡更常见 [79]。在时间数据和自然群体数据集中联合推断群体历史、背景选择和选择，将能厘清不同物种中各类方式所占的比例 [24, 51, 56]。

### 9.10.2 当群体历史、背景选择和清除年龄都不确定时，还能区分硬扫荡和软扫荡吗？

多个混杂因素会模糊两类清除的界线。瓶颈和古老硬扫荡都可能留下多条单倍型以模仿软扫荡 [24]，背景选择 [19, 59] 和突变率变异 [59] 也会扭曲多样性和频率谱。软肩部增加了空间混杂因素：硬扫荡侧翼的重组可类似于软扫荡或不完全清除 [67]。模拟表明，nSL 等统计量仍对群体历史假设敏感 [49]，对人类、果蝇和病毒研究的重分析则报告，在现实群体历史下软扫荡判定的假阳性率非常高 [24]。较新方法已纳入背景选择 [59]、对其保持稳健 [58]，或在祖先重组图上进行积分 [57]。在数千个现代和古代基因组的尺度上推断谱系，可为这些比较提供局部树 [71, 72, 73]。以直接观察轨迹的古 DNA 或实验时间序列为锚点，在群体历史、背景选择和清除年龄高度不确定的范围内对分类器做基准评估，将能明确硬扫荡和软扫荡在哪些条件下仍可区分 [24, 56, 57]。

### 9.10.3 在只有育种杂交时才发生重组的克隆多年生作物中，清除扫描应该怎么做？

搭便车模型描述的是有性繁殖群体中重组和交换如何限制连锁足迹。克隆作物则不同。每个品种就是一个基因型，清除随育种者选择亲本而在品种之间发生。克隆和部分克隆繁殖会改变杂合度与基因型多样性：高比例克隆提高杂合度，同时降低基因型多样性 [88]。葡萄群体显示近缘系谱关系和营养繁殖 [86]，Dong 等的 3,525 份栽培和野生材料群体也记录了对驯化性状的选择 [87]。葡萄现有重测序群体涵盖 472 份 Vitis 材料 [28] 和 345 份野生与栽培葡萄 [29]，其中的扫描把选择、系谱结构和渐渗混在了一起 [28, 29]。专门为克隆多年生作物育种校准的清除扫描框架仍然缺乏。模拟兼具克隆繁殖、间歇性杂交和野生渐渗的群体历史与系谱零模型，并用功能已确认的目标加以检验，将能确立可靠的扫描流程。

### 9.10.4 在人类和作物中，来自现存变异的选择清除有多常见？

与新突变相比，来自现存变异的适应很可能进展更快、固定更多小效应等位基因并扩散更多隐性等位基因 [44]。但这类清除常难以检出。其较弱的足迹和稀有等位基因的丢失会导致扫描漏掉许多目标 [11, 13]。Innan 和 Kim 表明，驯化选择作用于原本中性的等位基因时，是否清除连锁变异取决于初始频率 [64]。在人类中，对七个强清除的近似贝叶斯计算推断，ASPM 和 PSCA 最可能受现存变异影响，ADH1B、LCT 和 EDAR 则似乎由新突变引发清除 [45]。在玉米中，tb1 位点的 Hopscotch 插入比驯化早至少 1 万年 [25]。作物研究已识别出包括栽培稻 55 个清除 [84] 及玉米驯化与改良全基因组扫描 [27] 在内的驯化清除，但作物清除中始于现存变异比例的全基因组估计仍很稀少。利用古 DNA、野生祖先和基于谱系的轨迹估计等位基因年龄，将能量化来自现存变异的清除频率 [25, 45, 56, 57]。

### 9.10.5 如何区分同一位点上的选择清除与多基因变化？

多基因适应会在许多位点上微弱地改变等位基因频率 [36, 54]，但效应较大的位点可能类似于清除，未经校正的群体分层也会夸大多基因检验的信号 [37, 38]。英国生物样本库的复检证实了这一风险。复检中，欧洲人多基因身高评分上的选择信号大幅减弱或消失，指示存在群体分层混淆 [37, 38]。D. simulans 中的实验演化表明，遗传冗余会产生位点异质性和重复群体间的非平行性 [33, 34]，时间自协方差则在数十代尺度上估计多基因适合度变异产生的连锁选择方差 [54]。在同一位点上区分选择清除与多基因变化，需要将控制群体分层后的效应估计与时间轨迹及重复群体比较结合起来 [34, 37, 38, 54]。

### 9.10.6 适应性渐渗中有多少是选择清除？

从近缘谱系获得的有利等位基因可能加速新环境适应，但渐渗变异多大频率留下清除足迹、多大频率以多态形式存续，尚待厘清 [46]。适应性渐渗已在人类 [46]、动物 [89] 和植物 [90] 中得到记录。Hedrick 将适应性渐渗与新突变、现存变异并列比较，并综述了动物实例 [89]。Suarez-Gonzalez、Lexer 和 Cronk 从植物角度综述了适应性渐渗，要求同时具备渐渗、选择、表型和适合度证据 [90]。VolcanoFinder 依据受体多态性扫描渐渗清除，并已应用于欧洲和撒哈拉以南非洲人类群体 [91]。在人类中，现代与古代基因组研究利用渐渗片段检测与正选择统计检验，识别出多个具有古人类适应性渐渗强证据的区域 [46]。作物中同样存在明确案例。野生近缘种的渐渗促进了玉米多样性恢复 [27]，Hufford 等发现了高原玉米中适应性 mexicana 等位基因的提示性证据 [92]，葡萄的芳香化合物基因则富集在既受选择又来自欧洲野生葡萄渐渗的区域 [29]。跨物种关于适应性渐渗事件产生经典清除比例的估计依然稀少。在现代与古代基因组中联合建模混合时间、供体分化和选择，将能度量渐渗变异引发清除的频率 [46, 56]。

## 图

![图 9.1](../figures/ch09/published/garud2015_fig4.png)

**图 9.1.** 硬扫荡（红色，上排）和软扫荡（蓝色，下排）的单倍型纯合度统计量。每个正方形的边代表从 0 到 1 的单倍型频率。H1 是单倍型频率平方之和（着色面积）；H12 先把最常见的两条单倍型合并再求平方，因此检测硬扫荡和软扫荡的功效更接近；H2 排除最常见的单倍型，在软扫荡中更大，所以 H2/H1 有助于区分两者。原样转载自 Garud NR, Messer PW, Buzbas EO, Petrov DA (2015) Recent selective sweeps in North American Drosophila melanogaster show signatures of soft sweeps. *PLoS Genetics* 11:e1005004, Figure 4. https://doi.org/10.1371/journal.pgen.1005004。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 9.2](../figures/ch09/fig09_2_soft_sweep_probability.png)

**图 9.2.** (a) 来自反复突变的适应性等位基因达到固定时取 n 个拷贝的样本，其中该等位基因有多于一个独立起源的概率，按 Ewens 抽样公式 1 − ∏ i / (i + θ)（i = 1 … n − 1）计算，依照 Pennings 和 Hermisson (2006)。Pennings 和 Hermisson（2006）分析单倍体群体，定义 Θ = 2 Ne u。Hermisson 和 Pennings（2005）分析二倍体群体，定义 Θ_u = 4 Ne u。图 (a) 的横轴标为 θ = 4Neu，即二倍体式标度。所绘 Ewens 曲线取决于代入乘积的标度速率数值。图 9.3 使用 2006 年的单倍体 Θ = 2 Ne u 以及该文给出的区间边界。(b) 硬扫荡和软扫荡的足迹以及能模仿它们的因素。计算值；由 [`scripts/ch09_sweeps_figures.py`](../scripts/ch09_sweeps_figures.py) 生成。

![图 9.3](../figures/ch09/fig09_3_soft_sweep_regimes.png)

**图 9.3.** 软扫荡的计算区间。(a) Ewens 公式给出的 P(soft) 和 P(hard) 随 Pennings 和 Hermisson（2006）单倍体速率 Θ = 2 Ne u 的变化，样本量为 n = 20 和 n = 50。条带标出 Θ < 0.01（很少见）、0.01 < Θ < 1（过渡）和 Θ > 1（几乎全部为软）。对 n = 20，P(soft) 在 Θ = 0.01 时为 0.035，在 Θ = 0.02 时为 0.068，在 Θ = 1 时为 0.950。(b) 现存变异的示意性二项建成模型，条件为至少有一个拷贝建成；p_est 取值为示意性参数，不是经验估计。(c) 在示意性输入下比较突变、现存变异和迁移；突变和迁移使用同一 Ewens 映射。曲线为计算示意，不是经验数据集。由 [`scripts/fig09_3_soft_sweep_regimes.py`](../scripts/fig09_3_soft_sweep_regimes.py) 生成。

![图 9.4](../figures/ch09/fig09_4_spatial_sweep_signatures.png)

**图 9.4.** 示意性搭便车扫描，参数为 s = 0.01、4Ns = 1000、每碱基重组率 1 × 10^−8。(a) 相对中性基线的核苷酸多样性。(b) Tajima’s D。(c) Fay 和 Wu 的 H。(d) 单倍型纯合度统计量 H12 和 H2/H1。硬扫荡曲线在目标位点显示深的多样性低谷、负的 Tajima’s D 和 Fay–Wu H、高 H12 和低 H2/H1。软扫荡曲线显示较浅的低谷和较高的 H2/H1。灰色条带标出硬扫荡的软肩部，那里多样性部分恢复。曲线为计算示意，不是经验数据集，也不是已发表的基因组扫描。由 [`scripts/fig09_4_spatial_sweep_signatures.py`](../scripts/fig09_4_spatial_sweep_signatures.py) 生成。

![图 9.5](../figures/ch09/fig09_5_ewens_standing_transition.png)

**图 9.5.** Ewens 单倍型数目分布与现存变异建成。(a) 样本量为 n = 20 时，祖先单倍型数 K = 1、2、3 以及 K ≥ 4 的 Ewens 概率，横轴为 Pennings 和 Hermisson（2006）的单倍体速率 Θ = 2 Ne u。上轴给出 Hermisson 和 Pennings（2005）的二倍体标度 Θ_u = 4 Ne u = 2Θ。对 n = 20，P(K = 1) 在 Θ = 0.01 时为 0.9652，在 Θ = 0.10 时为 0.7067，在 Θ = 1 时为 0.0500。(b) n = 20 和 n = 50 的祖先单倍型期望数目。在 Θ = 1 时，n = 20 的 E[K] 为 3.5977，n = 50 的 E[K] 为 4.4992。(c) Hermisson 和 Pennings（2005）对现存变异的泊松近似；加性选择下，建成拷贝数的均值为 λ = 2 Ne s x。曲线是多于一个拷贝建成的无条件概率。在 2 Ne s = 200 且 x = 0.010 时，λ = 2.000，P(k > 1) = 0.5940。(d) n = 20 的过渡区间：P(K = 1)、P(K = 2) 和 P(K ≥ 3)，并标出 2006 年的区间 Θ < 0.01、0.01 < Θ < 1 和 Θ > 1。曲线由所引公式计算，不是经验样本。由 [`scripts/fig09_5_ewens_standing_transition.py`](../scripts/fig09_5_ewens_standing_transition.py) 生成。

![图 9.6](../figures/ch09/fig09_6_spatial_rs_footprints.png)

**图 9.6.** 标度轴 r/s 上的示意性空间足迹；除曲线另行标明外，4 N s = 1000。(a) 硬扫荡、具有 m = 3 条奠基单倍型的软扫荡，以及 4 N s = 100 和 10,000 的硬扫荡，相对中性基线的核苷酸多样性。在 r/s = 0.05 处，4 N s = 100、1000 和 10,000 的硬扫荡取值分别为 0.3690、0.4988 和 0.6019。(b) Tajima’s D。在 r/s = 0 处，硬扫荡取值为 −0.8780，软扫荡取值为 −0.3512。(c) H12。在 r/s = 0 处，硬扫荡取值为 1.0000，软扫荡取值为 0.5556。(d) H2/H1。在 r/s = 0 处，硬扫荡取值为 0.0000，软扫荡取值为 0.6667。灰色条带标出硬扫荡肩部，那里 0.25 < π/π_0 < 0.75；在 r/s = 0.0605 处，该肩部有 π/π_0 = 0.5665 和 H2/H1 = 0.3369。曲线为计算示意，不是经验数据集。由 [`scripts/fig09_6_spatial_rs_footprints.py`](../scripts/fig09_6_spatial_rs_footprints.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 9.8](../figures/external/akbari2026_fig2_ancient_dna_selection_scan.png)

**图 9.8.** 利用古 DNA 时间序列对西欧亚人群进行的定向选择全基因组扫描。 原样转载自 Akbari A, Perry A, Barton AR 等 (2026) Ancient DNA reveals pervasive directional selection across West Eurasia. *Nature* 654:419–428, Fig. 2. https://doi.org/10.1038/s41586-026-10358-1。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Maynard Smith J, Haigh J (1974) The hitch-hiking effect of a favourable gene. *Genetical Research* 23:23-35. https://doi.org/10.1017/s0016672300014634
2. Kaplan NL, Hudson RR, Langley CH (1989) The "hitchhiking effect" revisited. *Genetics* 123:887-899. https://doi.org/10.1093/genetics/123.4.887
3. Fay JC, Wu CI (2000) Hitchhiking Under Positive Darwinian Selection. *Genetics* 155:1405-1413. https://doi.org/10.1093/genetics/155.3.1405
4. Kim Y, Stephan W (2002) Detecting a Local Signature of Genetic Hitchhiking Along a Recombining Chromosome. *Genetics* 160:765-777. https://doi.org/10.1093/genetics/160.2.765
5. Nielsen R, Williamson S, Kim Y, et al. (2005) Genomic scans for selective sweeps using SNP data. *Genome Research* 15:1566-1575. https://doi.org/10.1101/gr.4252305
6. Sabeti PC, Reich DE, Higgins JM, et al. (2002) Detecting recent positive selection in the human genome from haplotype structure. *Nature* 419:832-837. https://doi.org/10.1038/nature01140
7. Voight BF, Kudaravalli S, Wen X, et al. (2006) A Map of Recent Positive Selection in the Human Genome. *PLoS Biology* 4:e72. https://doi.org/10.1371/journal.pbio.0040072
8. Sabeti PC, Varilly P, Fry B, et al. (2007) Genome-wide detection and characterization of positive selection in human populations. *Nature* 449:913-918. https://doi.org/10.1038/nature06250
9. Hermisson J, Pennings PS (2005) Soft Sweeps. *Genetics* 169:2335-2352. https://doi.org/10.1534/genetics.104.036947
10. Pennings PS, Hermisson J (2006) Soft Sweeps II—Molecular Population Genetics of Adaptation from Recurrent Mutation or Migration. *Molecular Biology and Evolution* 23:1076-1084. https://doi.org/10.1093/molbev/msj117
11. Przeworski M, Coop G, Wall JD (2005) THE SIGNATURE OF POSITIVE SELECTION ON STANDING GENETIC VARIATION. *Evolution* 59:2312-2323. https://doi.org/10.1111/j.0014-3820.2005.tb00941.x
12. Garud NR, Messer PW, Buzbas EO, et al. (2015) Recent Selective Sweeps in North American Drosophila melanogaster Show Signatures of Soft Sweeps. *PLOS Genetics* 11:e1005004. https://doi.org/10.1371/journal.pgen.1005004
13. Teshima KM, Coop G, Przeworski M (2006) How reliable are empirical genomic scans for selective sweeps? *Genome Research* 16:702-712. https://doi.org/10.1101/gr.5105206
14. Tishkoff SA, Reed FA, Ranciaro A, et al. (2007) Convergent adaptation of human lactase persistence in Africa and Europe. *Nature Genetics* 39:31-40. https://doi.org/10.1038/ng1946
15. Karasov T, Messer PW, Petrov DA (2010) Evidence that Adaptation in Drosophila Is Not Limited by Mutation at Single Sites. *PLoS Genetics* 6:e1000924. https://doi.org/10.1371/journal.pgen.1000924
16. Schrider DR, Kern AD (2016) S/HIC: Robust Identification of Soft and Hard Sweeps Using Machine Learning. *PLOS Genetics* 12:e1005928. https://doi.org/10.1371/journal.pgen.1005928
17. Kern AD, Schrider DR (2018) diploS/HIC: An Updated Approach to Classifying Selective Sweeps. *G3 Genes|Genomes|Genetics* 8:1959-1970. https://doi.org/10.1534/g3.118.200262
18. Schrider DR, Kern AD (2017) Soft Sweeps Are the Dominant Mode of Adaptation in the Human Genome. *Molecular Biology and Evolution* 34:1863-1877. https://doi.org/10.1093/molbev/msx154
19. Stephan W (2019) Selective Sweeps. *Genetics* 211:5-13. https://doi.org/10.1534/genetics.118.301319
20. Hermisson J, Pennings PS (2017) Soft sweeps and beyond: understanding the patterns and probabilities of selection footprints under rapid adaptation. *Methods in Ecology and Evolution* 8:700-716. https://doi.org/10.1111/2041-210x.12808
21. Hernandez RD, Kelley JL, Elyashiv E, et al. (2011) Classic Selective Sweeps Were Rare in Recent Human Evolution. *Science* 331:920-924. https://doi.org/10.1126/science.1198878
22. Pritchard JK, Pickrell JK, Coop G (2010) The Genetics of Human Adaptation: Hard Sweeps, Soft Sweeps, and Polygenic Adaptation. *Current Biology* 20:R208-R215. https://doi.org/10.1016/j.cub.2009.11.055
23. Jensen JD (2014) On the unfounded enthusiasm for soft selective sweeps. *Nature Communications* 5:5281. https://doi.org/10.1038/ncomms6281
24. Harris RB, Sackman A, Jensen JD (2018) On the unfounded enthusiasm for soft selective sweeps II: Examining recent evidence from humans, flies, and viruses. *PLOS Genetics* 14:e1007859. https://doi.org/10.1371/journal.pgen.1007859
25. Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
26. Wang RL, Stec A, Hey J, et al. (1999) The limits of selection during maize domestication. *Nature* 398:236-239. https://doi.org/10.1038/18435
27. Hufford MB, Xu X, van Heerwaarden J, et al. (2012) Comparative population genomics of maize domestication and improvement. *Nature Genetics* 44:808-811. https://doi.org/10.1038/ng.2309
28. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
29. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
[30] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[31] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[32] Burke MK, Dunham JP, Shahrestani P, et al. (2010) Genome-wide analysis of a long-term evolution experiment with Drosophila. *Nature* 467:587-590. https://doi.org/10.1038/nature09352
[33] Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128
[34] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z
[35] Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
[36] Berg JJ, Coop G (2014) A Population Genetic Signal of Polygenic Adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412
[37] Sohail M, Maier RM, Ganna A, et al. (2019) Polygenic adaptation on height is overestimated due to uncorrected stratification in genome-wide association studies. *eLife* 8:e39702. https://doi.org/10.7554/elife.39702
[38] Berg JJ, Harpak A, Sinnott-Armstrong N, et al. (2019) Reduced signal for polygenic adaptation of height in UK Biobank. *eLife* 8:e39725. https://doi.org/10.7554/elife.39725
[39] Field Y, Boyle EA, Telis N, et al. (2016) Detection of human adaptation during the past 2000 years. *Science* 354:760-764. https://doi.org/10.1126/science.aag0776
[40] Novembre J, Barton NH (2018) Tread Lightly Interpreting Polygenic Tests of Selection. *Genetics* 208:1351-1355. https://doi.org/10.1534/genetics.118.300786
[41] Barton N, Hermisson J, Nordborg M (2019) Why structure matters. *eLife* 8:e45380. https://doi.org/10.7554/elife.45380
[42] Flagel L, Brandvain Y, Schrider DR (2018) The Unreasonable Effectiveness of Convolutional Neural Networks in Population Genetic Inference. *Molecular Biology and Evolution* 36:220-238. https://doi.org/10.1093/molbev/msy224
[43] Sugden LA, Atkinson EG, Fischer AP, et al. (2018) Localization of adaptive variants in human genomes using averaged one-dependence estimation. *Nature Communications* 9:703. https://doi.org/10.1038/s41467-018-03100-7
[44] Barrett R, Schluter D (2008) Adaptation from standing genetic variation. *Trends in Ecology & Evolution* 23:38-44. https://doi.org/10.1016/j.tree.2007.09.008
[45] Peter BM, Huerta-Sanchez E, Nielsen R (2012) Distinguishing between Selective Sweeps from Standing Variation and from a De Novo Mutation. *PLoS Genetics* 8:e1003011. https://doi.org/10.1371/journal.pgen.1003011
[46] Racimo F, Sankararaman S, Nielsen R, et al. (2015) Evidence for archaic adaptive introgression in humans. *Nature Reviews Genetics* 16:359-371. https://doi.org/10.1038/nrg3936
[47] DeGiorgio M, Huber CD, Hubisz MJ, et al. (2016) SweepFinder2: increased sensitivity, robustness and flexibility. *Bioinformatics* 32:1895-1897. https://doi.org/10.1093/bioinformatics/btw051
[48] Pavlidis P, Živković D, Stamatakis A, et al. (2013) SweeD: Likelihood-Based Detection of Selective Sweeps in Thousands of Genomes. *Molecular Biology and Evolution* 30:2224-2234. https://doi.org/10.1093/molbev/mst112
[49] Ferrer-Admetlla A, Liang M, Korneliussen T, et al. (2014) On Detecting Incomplete Soft or Hard Selective Sweeps Using Haplotype Structure. *Molecular Biology and Evolution* 31:1275-1291. https://doi.org/10.1093/molbev/msu077
[50] Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
[51] Long A, Liti G, Luptak A, et al. (2015) Elucidating the molecular architecture of adaptation via evolve and resequence experiments. *Nature Reviews Genetics* 16:567-582. https://doi.org/10.1038/nrg3937
[52] Schlötterer C, Kofler R, Versace E, et al. (2014) Combining experimental evolution with next-generation sequencing: a powerful tool to study adaptation from standing genetic variation. *Heredity* 114:431-440. https://doi.org/10.1038/hdy.2014.86
[53] OROZCO‐terWENGEL P, Kapun M, Nolte V, et al. (2012) Adaptation of Drosophila to a novel laboratory environment reveals temporally heterogeneous trajectories of selected alleles. *Molecular Ecology* 21:4931-4941. https://doi.org/10.1111/j.1365-294x.2012.05673.x
[54] Buffalo V, Coop G (2019) The Linked Selection Signature of Rapid Adaptation in Temporal Genomic Data. *Genetics* 213:1007-1045. https://doi.org/10.1534/genetics.119.302581
[55] Bergland AO, Behrman EL, O'Brien KR, et al. (2014) Genomic Evidence of Rapid and Stable Adaptive Oscillations over Seasonal Time Scales in Drosophila. *PLoS Genetics* 10:e1004775. https://doi.org/10.1371/journal.pgen.1004775
[56] Dehasque M, Ávila-Arcos MC, Díez-del-Molino D, et al. (2020) Inference of natural selection from ancient DNA. *Evolution Letters* 4:94-108. https://doi.org/10.1002/evl3.165
[57] Stern AJ, Wilton PR, Nielsen R (2019) An approximate full-likelihood method for inferring selection and allele frequency trajectories from DNA sequence data. *PLOS Genetics* 15:e1008384. https://doi.org/10.1371/journal.pgen.1008384
[58] Mughal MR, DeGiorgio M (2018) Localizing and Classifying Adaptive Targets with Trend Filtered Regression. *Molecular Biology and Evolution* 36:252-270. https://doi.org/10.1093/molbev/msy205
[59] Huber CD, DeGiorgio M, Hellmann I, et al. (2015) Detecting recent selective sweeps while controlling for mutation rate and background selection. *Molecular Ecology* 25:142-156. https://doi.org/10.1111/mec.13351
[60] Tajima F (1989) Statistical method for testing the neutral mutation hypothesis by DNA polymorphism. *Genetics* 123:585-595. https://doi.org/10.1093/genetics/123.3.585
[61] Braverman JM, Hudson RR, Kaplan NL, Langley CH, Stephan W (1995) The hitchhiking effect on the site frequency spectrum of DNA polymorphisms. *Genetics* 140:783-796. https://doi.org/10.1093/genetics/140.2.783
[62] Wiehe TH, Stephan W (1993) Analysis of a genetic hitchhiking model, and its application to DNA polymorphism data from Drosophila melanogaster. *Molecular Biology and Evolution* 10:842-854. https://doi.org/10.1093/oxfordjournals.molbev.a040046
[63] Kim Y, Stephan W (2003) Selective sweeps in the presence of interference among partially linked loci. *Genetics* 164:389-398. https://doi.org/10.1093/genetics/164.1.389
[64] Innan H, Kim Y (2004) Pattern of polymorphism after strong artificial selection in a domestication event. *Proceedings of the National Academy of Sciences* 101:10667-10672. https://doi.org/10.1073/pnas.0401720101
[65] Pennings PS, Hermisson J (2006) Soft Sweeps III: The Signature of Positive Selection from Recurrent Mutation. *PLoS Genetics* 2:e186. https://doi.org/10.1371/journal.pgen.0020186
[66] Messer PW, Petrov DA (2013) Population genomics of rapid adaptation by soft selective sweeps. *Trends in Ecology & Evolution* 28:659-669. https://doi.org/10.1016/j.tree.2013.08.003
[67] Schrider DR, Mendes FK, Hahn MW, Kern AD (2015) Soft Shoulders Ahead: Spurious Signatures of Soft and Partial Selective Sweeps Result from Linked Hard Sweeps. *Genetics* 200:267-284. https://doi.org/10.1534/genetics.115.174912
[68] Grossman SR, Shlyakhter I, Karlsson EK, et al. (2010) A Composite of Multiple Signals Distinguishes Causal Variants in Regions of Positive Selection. *Science* 327:883-886. https://doi.org/10.1126/science.1183863
[69] Pickrell JK, Coop G, Novembre J, et al. (2009) Signals of recent positive selection in a worldwide sample of human populations. *Genome Research* 19:826-837. https://doi.org/10.1101/gr.087577.108
[70] Barreiro LB, Laval G, Quach H, et al. (2008) Natural selection has driven population differentiation in modern humans. *Nature Genetics* 40:340-345. https://doi.org/10.1038/ng.78
[71] Speidel L, Forest M, Shi S, et al. (2019) A method for genome-wide genealogy estimation for thousands of samples. *Nature Genetics* 51:1321-1329. https://doi.org/10.1038/s41588-019-0484-x
[72] Kelleher J, Wong Y, Wohns AW, et al. (2019) Inferring whole-genome histories in large population datasets. *Nature Genetics* 51:1330-1338. https://doi.org/10.1038/s41588-019-0483-y
[73] Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375:eabi8264. https://doi.org/10.1126/science.abi8264
[74] Kelleher J, Etheridge AM, McVean G (2016) Efficient Coalescent Simulation and Genealogical Analysis for Large Sample Sizes. *PLoS Computational Biology* 12:e1004842. https://doi.org/10.1371/journal.pcbi.1004842
[75] Kern AD, Schrider DR (2016) Discoal: flexible coalescent simulations with selection. *Bioinformatics* 32:3839-3841. https://doi.org/10.1093/bioinformatics/btw556
[76] Booker TR, Jackson BC, Keightley PD (2017) Detecting positive selection in the genome. *BMC Biology* 15:98. https://doi.org/10.1186/s12915-017-0434-y
[77] Cutter AD, Payseur BA (2013) Genomic signatures of selection at linked sites: unifying the disparity among species. *Nature Reviews Genetics* 14:262-274. https://doi.org/10.1038/nrg3425
[78] Elhaik E, Graur D (2021) On the Unfounded Enthusiasm for Soft Selective Sweeps III: The Supervised Machine Learning Algorithm That Isn't. *Genes* 12:527. https://doi.org/10.3390/genes12040527
[79] Ketchum RN, Matute DR, Schrider DR (2026) Soft Selective Sweeps Predominate in the Yellow Fever Mosquito Aedes aegypti. *Molecular Biology and Evolution* 43:msag068. https://doi.org/10.1093/molbev/msag068
[80] Colosimo PF, Peichel CL, Nereng K, et al. (2004) The Genetic Architecture of Parallel Armor Plate Reduction in Threespine Sticklebacks. *PLoS Biology* 2:e109. https://doi.org/10.1371/journal.pbio.0020109
[81] Hohenlohe PA, Bassham S, Etter PD, et al. (2010) Population Genomics of Parallel Adaptation in Threespine Stickleback using Sequenced RAD Tags. *PLoS Genetics* 6:e1000862. https://doi.org/10.1371/journal.pgen.1000862
[82] Lai YT, Yeung CKL, Omland KE, et al. (2019) Standing genetic variation as the predominant source for adaptation of a songbird. *Proceedings of the National Academy of Sciences* 116:2152-2157. https://doi.org/10.1073/pnas.1813597116
[83] Lee KM, Coop G (2017) Distinguishing Among Modes of Convergent Adaptation Using Population Genomic Data. *Genetics* 207:1591-1619. https://doi.org/10.1534/genetics.117.300417
[84] Huang X, Kurata N, Wei X, et al. (2012) A map of rice genome variation reveals the origin of cultivated rice. *Nature* 490:497-501. https://doi.org/10.1038/nature11532
[85] Wang M, Li W, Fang C, et al. (2018) Parallel selection on a dormancy gene during domestication of crops from multiple families. *Nature Genetics* 50:1435-1441. https://doi.org/10.1038/s41588-018-0229-2
[86] Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
[87] Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
[88] Balloux F, Lehmann L, de Meeûs T (2003) The Population Genetics of Clonal and Partially Clonal Diploids. *Genetics* 164:1635-1644. https://doi.org/10.1093/genetics/164.4.1635
[89] Hedrick PW (2013) Adaptive introgression in animals: examples and comparison to new mutation and standing variation as sources of adaptive variation. *Molecular Ecology* 22:4606-4618. https://doi.org/10.1111/mec.12415
[90] Suarez-Gonzalez A, Lexer C, Cronk QCB (2018) Adaptive introgression: a plant perspective. *Biology Letters* 14:20170688. https://doi.org/10.1098/rsbl.2017.0688
[91] Setter D, Mousset S, Cheng X, et al. (2020) VolcanoFinder: Genomic scans for adaptive introgression. *PLoS Genetics* 16:e1008867. https://doi.org/10.1371/journal.pgen.1008867
[92] Hufford MB, Lubinksy P, Pyhäjärvi T, et al. (2013) The Genomic Signature of Crop-Wild Introgression in Maize. *PLoS Genetics* 9:e1003477. https://doi.org/10.1371/journal.pgen.1003477
[93] Barton NH (1998) The effect of hitch-hiking on neutral genealogies. *Genetical Research* 72:123-133. https://doi.org/10.1017/s0016672398003462
[94] Ewens WJ (1972) The sampling theory of selectively neutral alleles. *Theoretical Population Biology* 3:87-112. https://doi.org/10.1016/0040-5809(72)90035-4
[95] Kim Y, Nielsen R (2004) Linkage Disequilibrium as a Signature of Selective Sweeps. *Genetics* 167:1513-1524. https://doi.org/10.1534/genetics.103.025387
[96] Durrett R, Schweinsberg J (2004) Approximating selective sweeps. *Theoretical Population Biology* 66:129-138. https://doi.org/10.1016/j.tpb.2004.04.002
[97] Stephan W, Wiehe THE, Lenz MW (1992) The effect of strongly selected substitutions on neutral polymorphism: Analytical results based on diffusion theory. *Theoretical Population Biology* 41:237-254. https://doi.org/10.1016/0040-5809(92)90045-u
[98] Orr HA, Betancourt AJ (2001) Haldane's Sieve and Adaptation From the Standing Genetic Variation. *Genetics* 157:875-884. https://doi.org/10.1093/genetics/157.2.875
[99] Coop G, Ralph P (2012) Patterns of Neutral Diversity Under General Models of Selective Sweeps. *Genetics* 192:205-224. https://doi.org/10.1534/genetics.112.141861
[100] Barton NH (2000) Genetic hitchhiking. *Philosophical Transactions of the Royal Society B* 355:1553-1562. https://doi.org/10.1098/rstb.2000.0716
[101] Gillespie JH (2000) Genetic Drift in an Infinite Population: The Pseudohitchhiking Model. *Genetics* 155:909-919. https://doi.org/10.1093/genetics/155.2.909
[102] Kimura M (1962) On the probability of fixation of mutant genes in a population. *Genetics* 47:713-719. https://doi.org/10.1093/genetics/47.6.713
[103] Hudson RR, Kaplan NL (1988) The coalescent process in models with selection and recombination. *Genetics* 120:831-840. https://doi.org/10.1093/genetics/120.3.831
[104] McVean G (2007) The Structure of Linkage Disequilibrium Around a Selective Sweep. *Genetics* 175:1395-1406. https://doi.org/10.1534/genetics.106.062828
[105] Johri P, Aquadro CF, Beaumont M, et al. (2022) Recommendations for improving statistical inference in population genomics. *PLOS Biology* 20:e3001669. https://doi.org/10.1371/journal.pbio.3001669
[106] Charlesworth B, Jensen JD (2021) Effects of Selection at Linked Sites on Patterns of Genetic Variability. *Annual Review of Ecology, Evolution, and Systematics* 52:177-197. https://doi.org/10.1146/annurev-ecolsys-010621-044528
[107] Harris RB, Jensen JD (2020) Considering Genomic Scans for Selection as Coalescent Model Choice. *Genome Biology and Evolution* 12:871-877. https://doi.org/10.1093/gbe/evaa093
[108] Schrider DR (2020) Background Selection Does Not Mimic the Patterns of Genetic Diversity Produced by Selective Sweeps. *Genetics* 216:499-519. https://doi.org/10.1534/genetics.120.303469
[109] Wilson BA, Petrov DA, Messer PW (2014) Soft Selective Sweeps in Complex Demographic Scenarios. *Genetics* 198:669-684. https://doi.org/10.1534/genetics.114.165571
[110] Garud NR, Messer PW, Petrov DA (2021) Detection of hard and soft selective sweeps from Drosophila melanogaster population genomic data. *PLOS Genetics* 17:e1009373. https://doi.org/10.1371/journal.pgen.1009373
[111] Vy HMT, Kim Y (2015) A Composite-Likelihood Method for Detecting Incomplete Selective Sweep from Population Genomic Data. *Genetics* 200:633-649. https://doi.org/10.1534/genetics.115.175380
[112] Jensen JD, Kim Y, DuMont VB, et al. (2005) Distinguishing Between Selective Sweeps and Demography Using DNA Polymorphism Data. *Genetics* 170:1401-1410. https://doi.org/10.1534/genetics.104.038224
[113] Ewing GB, Jensen JD (2016) The consequences of not accounting for background selection in demographic inference. *Molecular Ecology* 25:135-141. https://doi.org/10.1111/mec.13390
[114] Johri P, Charlesworth B, Jensen JD (2020) Toward an Evolutionarily Appropriate Null Model: Jointly Inferring Demography and Purifying Selection. *Genetics* 215:173-192. https://doi.org/10.1534/genetics.119.303002
[115] Enattah NS, Sahi T, Savilahti E, et al. (2002) Identification of a variant associated with adult-type hypolactasia. *Nature Genetics* 30:233-237. https://doi.org/10.1038/ng826
[116] Bersaglieri T, Sabeti PC, Patterson N, et al. (2004) Genetic Signatures of Strong Recent Positive Selection at the Lactase Gene. *American Journal of Human Genetics* 74:1111-1120. https://doi.org/10.1086/421051
[117] Itan Y, Powell A, Beaumont MA, et al. (2009) The Origins of Lactase Persistence in Europe. *PLoS Computational Biology* 5:e1000491. https://doi.org/10.1371/journal.pcbi.1000491
[118] Daborn PJ, Yen JL, Bogwitz MR, et al. (2002) A Single P450 Allele Associated with Insecticide Resistance in Drosophila. *Science* 297:2253-2256. https://doi.org/10.1126/science.1074170
[119] Schmidt JM, Good RT, Appleton B, et al. (2010) Copy Number Variation and Transposable Elements Feature in Recent, Ongoing Adaptation at the Cyp6g1 Locus. *PLoS Genetics* 6:e1000998. https://doi.org/10.1371/journal.pgen.1000998
[120] Mutero A, Pralavorio M, Bride JM, et al. (1994) Resistance-associated point mutations in insecticide-insensitive acetylcholinesterase. *Proceedings of the National Academy of Sciences* 91:5922-5926. https://doi.org/10.1073/pnas.91.13.5922
[121] Menozzi P, Shi MA, Brisson-Lougarre A, et al. (2004) Mutations of acetylcholinesterase which confer insecticide resistance in Drosophila melanogaster populations. *BMC Evolutionary Biology* 4:4. https://doi.org/10.1186/1471-2148-4-4
[122] Stephens JC, Reich DE, Goldstein DB, et al. (1998) Dating the Origin of the CCR5-Δ32 AIDS-Resistance Allele by the Coalescence of Haplotypes. *American Journal of Human Genetics* 62:1507-1515. https://doi.org/10.1086/301867
[123] Sabeti PC, Walsh E, Schaffner SF, et al. (2005) The Case for Selection at CCR5-Δ32. *PLoS Biology* 3:e378. https://doi.org/10.1371/journal.pbio.0030378
[124] Tishkoff SA, Varkonyi R, Cahinhinan N, et al. (2001) Haplotype Diversity and Linkage Disequilibrium at Human G6PD: Recent Origin of Alleles That Confer Malarial Resistance. *Science* 293:455-462. https://doi.org/10.1126/science.1061573
[125] Wootton JC, Feng X, Ferdig MT, et al. (2002) Genetic diversity and chloroquine selective sweeps in Plasmodium falciparum. *Nature* 418:320-323. https://doi.org/10.1038/nature00813
[126] Ariey F, Witkowski B, Amaratunga C, et al. (2014) A molecular marker of artemisinin-resistant Plasmodium falciparum malaria. *Nature* 505:50-55. https://doi.org/10.1038/nature12876
[127] Anderson TJC, Nair S, McDew-White M, et al. (2017) Population Parameters Underlying an Ongoing Soft Sweep in Southeast Asian Malaria Parasites. *Molecular Biology and Evolution* 34:131-144. https://doi.org/10.1093/molbev/msw228
[128] Colosimo PF, Hosemann KE, Balabhadra S, et al. (2005) Widespread Parallel Evolution in Sticklebacks by Repeated Fixation of Ectodysplasin Alleles. *Science* 307:1928-1933. https://doi.org/10.1126/science.1107239
[129] Jones FC, Grabherr MG, Chan YF, et al. (2012) The genomic basis of adaptive evolution in threespine sticklebacks. *Nature* 484:55-61. https://doi.org/10.1038/nature10944
[130] Linnen CR, Kingsley EP, Jensen JD, et al. (2009) On the Origin and Spread of an Adaptive Allele in Deer Mice. *Science* 325:1095-1098. https://doi.org/10.1126/science.1175826
