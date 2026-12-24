# 第 9 章 硬扫荡与软扫荡

**地位：选择清除的存在已验证；硬扫荡与软扫荡各占多少有争议。** 强正选择会在局部留下多样性降低、频率谱偏斜和长单倍型的足迹；乳糖酶持续性和玉米驯化基因 tb1 等经典例子已由功能研究确认。理论还表明，来自现存变异或反复突变的适应会产生足迹较弱的软扫荡。软扫荡是否主导人类、果蝇或作物的适应仍有争议，因为群体历史和背景选择可以产生同样的模式。

本仓库相关条目：[hitchhiking-sweeps](../../theories/hitchhiking-sweeps/THEORY.md)、[soft-sweep](../../theories/soft-sweep/THEORY.md)、[kaplan-coalescent-hitchhiking](../../theories/kaplan-coalescent-hitchhiking/THEORY.md)、[braverman-hitchhiking-sfs](../../theories/braverman-hitchhiking-sfs/THEORY.md)、[wiehe-stephan-hitchhiking-alpha-v](../../theories/wiehe-stephan-hitchhiking-alpha-v/THEORY.md)、[genetic-draft](../../theories/genetic-draft/THEORY.md)、[fay-wu-h](../../theories/fay-wu-h/THEORY.md)。

## 9.1 内容与历史

### 9.1.1 理论的陈述

群体通过对新突变或预先存在的遗传变异的选择来适应新环境 [44]。在硬扫荡中，单个新突变上升至固定，使连锁中性位点的杂合度随重组距离的函数而降低 [1, 9]。在软扫荡中，来自现存变异、反复突变或迁移的多个拷贝共同参与，留下较弱的足迹 [9, 10, 11]。Hermisson 和 Pennings 把软扫荡定义为多个受选择等位基因拷贝共同参与的替代，并表明这类清除在连锁中性变异上留下较弱的足迹 [9]。

在大型随机交配群体中，具有杂合优势 s 的新加性突变固定概率约为 2s，因此多数有利突变在稀有时即丢失 [102]。这里的 s 是杂合优势，与 9.2.3 节现存变异所用的纯合优势 s_b 不同。在最终固定的条件下，受选择等位基因从 1 个拷贝上升到固定，所经历的时间约为 (2/s) log(2N) 代。在这段时间里，重组可以把连锁的中性谱系移出受选择背景。因此，一条谱系仍被困在该背景上的概率，随重组分数 r 相对 s 的增大而下降 [1, 2, 93]。Barton 的溯祖处理把清除产生的一致性写成 h[r/s] (2 N s)^(−2 r/s)，其中前因子 h[r/s] 在紧密连锁时趋于 1 [93]。因此，清除的自然空间坐标是无量纲比值 r/s，而不只是物理距离（图 9.6）。

软扫荡改变这一谱系。若适应性等位基因有 m 个独立拷贝参与，紧密连锁的中性谱系仍可追溯到 m 条祖先单倍型，因此选择位点上的残留多样性不会降到零 [9, 10]。对于反复突变，Pennings 和 Hermisson 表明，样本中独立祖先单倍型的数目服从参数为 Θ = 2 Ne u 的 Ewens 抽样公式 [10, 94]。把 Θ 换成 M = 2 Ne m 后，同一公式描述反复迁移 [10]。

### 9.1.2 历史与关键论文

Maynard Smith 和 Haigh 表明，当一个有利替代发生时，连锁中性位点的杂合度会降低，降低程度随与选择位点的重组距离增大而减弱 [1]。Kaplan、Hudson 和 Langley 用溯祖描述了这种搭便车效应，并表明在低交换区，强选择替代可大幅减少多态位点数 [2]。Hudson 和 Kaplan 此前已表明，与受选择位点连锁的中性位点上的谱系过程，是完全连锁过程的修正 [103]。Stephan、Wiehe 和 Lenz 用扩散近似导出强选择替代后杂合度的降低；对单次替代，该降低取决于 s、重组分数和 α = 2 N s [97]。Barton 随后在不假定受选择等位基因从第一代起确定性上升的情况下，处理了搭便车对中性谱系的效应，并发现注定固定的等位基因往往比指数增长更快，从而加强搭便车，而清除留下的一致性仍保持同样的 r/s 形式 [93]。Durrett 和 Schweinsberg 表明，用逻辑斯蒂曲线代替早期随机阶段会产生可观误差，而折棒分割能更准确地近似清除 [96]。Tajima 提出了一个统计量，现称 Tajima’s D，它比较分离位点数与两两核苷酸差异的平均数，并仅用多态数据检验中性突变假说 [60]。Braverman、Hudson、Kaplan、Langley 和 Stephan 随后量化了搭便车对位点频率谱的效应：在简单的反复搭便车模型下，Tajima’s D 的期望值为很大的负值。他们还发现一些多样性降低的 Drosophila 位点，其频率谱缺少这种偏斜 [61]。Wiehe 和 Stephan 把反复搭便车当作稳态过程，其特征参数为 αv，即选择强度 α = 2Ns 与有利突变频率 v 的乘积，并把该模型用于 Drosophila melanogaster 的 DNA 多态数据 [62]。Fay 和 Wu 表明搭便车还会造成高频衍生变异过多，并用统计量 H 来度量 [3]。Kim 和 Stephan，以及后来的 Nielsen 等，把多样性降低和频率谱偏斜的空间模式变成复合似然检验，同时估计选择的位置和强度 [4, 5]。Kim 和 Stephan 后来表明，部分连锁的有利等位基因之间的干扰会降低其固定概率，并略微减弱给定替代的搭便车效应，在重组率相对较低的区域效应最大 [63]。另一类检验寻找围绕某个等位基因的长单倍型：该等位基因频率上升太快，重组来不及把单倍型打断 [6, 7, 8]。

这些模型描述的是硬扫荡。Ewens 此前已给出中性无限等位基因模型下等位基因计数的抽样分布；Pennings 和 Hermisson 后来把该分布用于来自反复突变的清除的祖先单倍型 [10, 94]。Hermisson 和 Pennings 追问，如果选择作用于群体中已有的等位基因会怎样。他们分析二倍体群体，并把标度的有利突变率定义为 Θ_u = 4 Ne u。他们用扩散理论发现，当选择较弱、或选择系数和突变率都较高时，来自现存变异的适应占优；有多个拷贝共同参与的清除（他们称为软扫荡）足迹更弱，并且在突变率和/或选择系数较高时很可能出现 [9]。Orr 和 Betancourt 表明，当适应从突变–选择平衡开始时，Haldane 筛——即不利于隐性有利突变建成的偏倚——不再成立，因为先前有害的等位基因已经以杂合子形式存在 [98]。Innan 和 Kim 模拟了驯化过程中的强人工选择，并表明先前为中性的等位基因固定后，连锁变异不一定被清除；降低程度强烈依赖于该等位基因的初始频率 [64]。Pennings 和 Hermisson 随后分析单倍体群体，定义 Θ = 2 Ne u 和 M = 2 Ne m，并用溯祖理论表明，选择阶段中的反复突变或迁移在现实突变率下也可使软扫荡的可能性变大 [10]。在一篇姊妹论文中，他们表明，在生物学上现实的反复有利突变率下，多态水平和频率谱对中性的偏离远弱于经典的单一起源清除，而连锁不平衡信号可以更强 [65]。Przeworski、Coop 和 Wall 表明，对现存变异的选择可能留下较弱的信号，且常常使稀有等位基因减少，这与基因组扫描原本要找的模式不同 [11]。Messer 和 Petrov 综述了产生软扫荡的机制，并认为软扫荡可能是许多物种中适应的主要方式 [66]。后来的批评对这类全基因组结论提出异议，理由是现实群体历史下的硬扫荡和中性模型可以产生同样的汇总统计量 [23, 24]。Coop 和 Ralph 把反复完全清除模型推广到并不扫荡至固定的受选择等位基因，并发现在大型群体中，只有受选择等位基因最初的快速上升主导连锁谱系 [99]。Barton 综述了来自单个有利突变的搭便车，以及来自松散连锁位点上可遗传适合度变异的搭便车 [100]。Gillespie 的伪搭便车模型把连锁替代的随机效应当作遗传拖曳，其溯祖过程可以出现多重合并 [101]。

## 9.2 预测

### 9.2.1 硬扫荡的足迹

硬扫荡会产生以选择位点为中心的多样性降低，附近稀有和高频衍生等位基因过多，以及一条高频长单倍型 [3, 4, 7]。当频率谱偏向稀有变异时，预期 Tajima’s D 为负 [60, 61]；当高频衍生等位基因过多时，预期 Fay 和 Wu 的 H 为负 [3]。低谷宽度随选择系数增大而增加，随局部重组率增大而缩小 [1, 4]。Kim 和 Nielsen 表明，清除还会在选择位点两侧各自产生强连锁不平衡，而两侧之间的连锁不平衡较弱 [95]。McVean 导出清除如何随受选择位点与中性位点的相对位置而增强、减弱甚至消除连锁不平衡 [104]。图 9.4 示意硬扫荡和软扫荡的这些空间信号。图 9.6 把同类信号绘在标度距离 r/s 上。

图 9.4 和图 9.6 所用的标准搭便车近似是：一条谱系留在受选择背景上的概率为 p_nr(r/s) = (4 N s)^(−r/s)，因此完全硬扫荡后残留的两两多样性为 π/π_0 = 1 − p_nr²。在 4 N s = 1000 时，该近似在 r/s = 0.05 给出 π/π_0 = 0.4988。把 4 N s 提高到 10,000，同一点升至 0.6019；把 4 N s 降到 100，同一点降至 0.3690（图 9.6a）。在选择位点本身，硬扫荡近似把 π/π_0 设为 0，Tajima’s D 设为 −0.8780，H12 设为 1.0000，H2/H1 设为 0.0000（图 9.6）。这些曲线是对该近似的计算示意，不是已发表的基因组扫描。

### 9.2.2 软扫荡的足迹

软扫荡会留下几条高频单倍型，每条都携带适应性等位基因，因此多样性降低较少，单倍型纯合度分散在两条或更多单倍型上（图 9.1）[10, 12]。对于不完全清除和来自现存变异的清除，单倍型统计量 nSL 保留了至少与经典单群体方法相当的检测功效，同时对重组率变异具有稳健性 [49]。Pennings 和 Hermisson 发现，反复突变会减弱清除在多样性和频率谱上的足迹，而选择位点周围的连锁不平衡仍可保持较强 [65]。Garud 等设计 H12，使检测硬扫荡和软扫荡的功效接近，并用 H2/H1 帮助区分两者，因为 H2 排除最常见单倍型，在多条单倍型仍存时更大 [12]。

Schrider、Mendes、Hahn 和 Kern 表明，硬扫荡侧翼上的重组可以产生与软扫荡附近预期十分相似的模式，并且硬扫荡的肩部很难与不完全清除的中心区分 [67]。图 9.4 示意这些空间信号，包括硬扫荡的软肩部。图 9.6 在 r/s 轴上显示同一对照。在该示意中，具有 m = 3 条奠基单倍型的软扫荡在 r/s = 0 处有 π/π_0 = 0.6667、Tajima’s D = −0.3512、H12 = 0.5556 和 H2/H1 = 0.6667。硬扫荡肩部取在 r/s = 0.0605、且 0.25 < π/π_0 < 0.75 处，那里 π/π_0 = 0.5665、Tajima’s D = −0.3806、H12 = 0.2777、H2/H1 = 0.3369。因此肩部相对硬扫荡中心恢复了多样性并提高了 H2/H1，这也是侧翼窗口可以类似于软扫荡或不完全清除的原因 [67]。知道选择位点的位置只能部分缓解这一问题，因为随机性可使扫描峰值离开真实目标，而且这种偏移在软扫荡中更严重 [67]。

![图 9.6](../figures/ch09/fig09_6_spatial_rs_footprints.png)

**图 9.6.** 标度轴 r/s 上的示意性空间足迹；除曲线另行标明外，4 N s = 1000。(a) 硬扫荡、具有 m = 3 条奠基单倍型的软扫荡，以及 4 N s = 100 和 10,000 的硬扫荡，相对中性基线的核苷酸多样性。在 r/s = 0.05 处，4 N s = 100、1000 和 10,000 的硬扫荡取值分别为 0.3690、0.4988 和 0.6019。(b) Tajima’s D。在 r/s = 0 处，硬扫荡取值为 −0.8780，软扫荡取值为 −0.3512。(c) H12。在 r/s = 0 处，硬扫荡取值为 1.0000，软扫荡取值为 0.5556。(d) H2/H1。在 r/s = 0 处，硬扫荡取值为 0.0000，软扫荡取值为 0.6667。灰色条带标出硬扫荡肩部，那里 0.25 < π/π_0 < 0.75；在 r/s = 0.0605 处，该肩部有 π/π_0 = 0.5665 和 H2/H1 = 0.3369。曲线为计算示意，不是经验数据集。由 [`scripts/fig09_6_spatial_rs_footprints.py`](../scripts/fig09_6_spatial_rs_footprints.py) 生成。

![图 9.7](../figures/ch09/fig09_7_hard_vs_soft_sweep_haplotypes.png)

**图 9.7. 硬选择性清除与软选择性清除的基因组特征。** 每个面板比较选择之前或选择初期（上）与清除后 8 条采样染色体（中）的单倍型结构。(a) 在硬选择性清除中，单个新发有利突变（蓝色星标）出现在一条单倍型背景上并清除至固定。8 条采样染色体都携带同一条蓝色单倍型，因此只留下一条清除单倍型背景、一个深而尖锐的核苷酸多样性（π）低谷、高连锁不平衡（LD），以及明显过多的稀有等位基因 [3, 4, 7]。(b) 在来自既有遗传变异（SGV）的软清除中，有利等位基因（金色星标）在选择开始前已经在几条既有单倍型背景上分离。选择前的面板画出了带金色星标的紫色、琥珀色和青绿色背景，清除后同样这三种背景一起升高（紫色 2 条、琥珀色 3 条、青绿色 3 条），因此清除区域内保留了原有的多样性。多样性下降较浅，侧翼的中频等位基因得以保留 [9, 10, 12]。(c) 在来自反复新发突变的软清除中，当突变供给很高时（θ = 4N_e μ ≫ 1），独立的有利突变出现在不同的祖先背景上并同时清除。样本中因此有几条高频单倍型（紫色 2 条、绿色 2 条、珊瑚色 4 条），使 H12 和 H2/H1 升高，而偏向稀有等位基因的程度较弱或没有 [9, 10, 12]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [3, 4, 7, 9, 10, 12]。

### 9.2.3 何时预期软扫荡

源论文中出现两种群体标度突变率，必须分开使用。Hermisson 和 Pennings（2005）分析二倍体群体，定义 Θ_u = 4 Ne u，其中 Ne 为有效群体大小，u 为有利突变率 [9]。他们发现，当选择较弱、或选择系数和突变率都较高时，来自现存变异的适应占优；当突变率和/或选择系数较高时，软扫荡很可能出现 [9]。Pennings 和 Hermisson（2006）分析单倍体群体，定义 Θ = 2 Ne u 和 M = 2 Ne m [10]。他们给出的一阶概率是：含 n 个拷贝的样本中适应性等位基因有多于一个起源的概率为 P(soft) = 1 − ∏ i / (i + Θ)，其中 i = 1 … n − 1 [10]。他们写明，来自反复突变的软扫荡在 Θ < 0.01 时很少见，在 Θ 介于 0.01 与 0.02 之间时约出现于 5% 的情形，在 0.01 < Θ < 1 时处于过渡范围，在 Θ > 1 时几乎全部为软扫荡；若有利等位基因经反复迁移进入，把 Θ 换成 M 后有类似结果 [10]。在一阶近似下，该概率取决于 Θ 和样本量，并且与选择强度无关 [10]。

图 9.2 绘制同一 Ewens 乘积。其横轴标为 θ = 4Neu。该标签使用 Hermisson 和 Pennings（2005）的二倍体式 4 Ne u 标度。所绘曲线取决于代入乘积的标度突变率数值。因为 Θ_u = 2 Θ，4 Ne u 轴上的一个数值是对应 2006 年单倍体 Θ 的两倍。图 9.3 使用 2006 年的单倍体定义 Θ = 2 Ne u 以及该文给出的区间边界（图 9.3）[9, 10]。

![图 9.3](../figures/ch09/fig09_3_soft_sweep_regimes.png)

**图 9.3.** 软扫荡的计算区间。(a) Ewens 公式给出的 P(soft) 和 P(hard) 随 Pennings 和 Hermisson（2006）单倍体速率 Θ = 2 Ne u 的变化，样本量为 n = 20 和 n = 50。条带标出 Θ < 0.01（很少见）、0.01 < Θ < 1（过渡）和 Θ > 1（几乎全部为软）。对 n = 20，P(soft) 在 Θ = 0.01 时为 0.035，在 Θ = 0.02 时为 0.068，在 Θ = 1 时为 0.950。(b) 现存变异的示意性二项建成模型，条件为至少有一个拷贝建成；p_est 取值为示意性参数，不是经验估计。(c) 在示意性输入下比较突变、现存变异和迁移；突变和迁移使用同一 Ewens 映射。曲线为计算示意，不是经验数据集。由 [`scripts/fig09_3_soft_sweep_regimes.py`](../scripts/fig09_3_soft_sweep_regimes.py) 生成。

![图 9.4](../figures/ch09/fig09_4_spatial_sweep_signatures.png)

**图 9.4.** 示意性搭便车扫描，参数为 s = 0.01、4Ns = 1000、每碱基重组率 1 × 10^−8。(a) 相对中性基线的核苷酸多样性。(b) Tajima’s D。(c) Fay 和 Wu 的 H。(d) 单倍型纯合度统计量 H12 和 H2/H1。硬扫荡曲线在目标位点显示深的多样性低谷、负的 Tajima’s D 和 Fay–Wu H、高 H12 和低 H2/H1。软扫荡曲线显示较浅的低谷和较高的 H2/H1。灰色条带标出硬扫荡的软肩部，那里多样性部分恢复。曲线为计算示意，不是经验数据集，也不是已发表的基因组扫描。由 [`scripts/fig09_4_spatial_sweep_signatures.py`](../scripts/fig09_4_spatial_sweep_signatures.py) 生成。

Ewens 公式还给出完整的单倍型数目分布，而不只是 P(soft)。对含 n 个拷贝的样本，
Pr(K = k | n, Θ) = Θ^k |S_n^(k)| / [Θ (Θ+1) … (Θ+n−1)]，
其中 S_n^(k) 是第一类无符号斯特林数，且 E[K] = Σ_{i=0}^{n−1} Θ/(Θ+i) [10, 94]。对 n = 20，计算值为：Θ = 0.01 时 P(K = 1) = 0.9652，Θ = 0.10 时为 0.7067，Θ = 1 时为 0.0500；在同样三个速率下，E[K] 分别为 1.0353、1.3399 和 3.5977（图 9.5a,b）。在 Θ = 1 时，P(K ≥ 4) = 0.4978，因此样本常常携带四条或更多祖先单倍型。更大的样本提高 E[K]：在 Θ = 1 时，n = 50 的 E[K] = 4.4992（图 9.5b）。

![图 9.5](../figures/ch09/fig09_5_ewens_standing_transition.png)

**图 9.5.** Ewens 单倍型数目分布与现存变异建成。(a) 样本量为 n = 20 时，祖先单倍型数 K = 1、2、3 以及 K ≥ 4 的 Ewens 概率，横轴为 Pennings 和 Hermisson（2006）的单倍体速率 Θ = 2 Ne u。上轴给出 Hermisson 和 Pennings（2005）的二倍体标度 Θ_u = 4 Ne u = 2Θ。对 n = 20，P(K = 1) 在 Θ = 0.01 时为 0.9652，在 Θ = 0.10 时为 0.7067，在 Θ = 1 时为 0.0500。(b) n = 20 和 n = 50 的祖先单倍型期望数目。在 Θ = 1 时，n = 20 的 E[K] 为 3.5977，n = 50 的 E[K] 为 4.4992。(c) Hermisson 和 Pennings（2005）对现存变异的泊松近似；加性选择下，建成拷贝数的均值为 λ = 2 Ne s x。曲线是多于一个拷贝建成的无条件概率。在 2 Ne s = 200 且 x = 0.010 时，λ = 2.000，P(k > 1) = 0.5940。(d) n = 20 的过渡区间：P(K = 1)、P(K = 2) 和 P(K ≥ 3)，并标出 2006 年的区间 Θ < 0.01、0.01 < Θ < 1 和 Θ > 1。曲线由所引公式计算，不是经验样本。由 [`scripts/fig09_5_ewens_standing_transition.py`](../scripts/fig09_5_ewens_standing_transition.py) 生成。

如果选择开始前等位基因已经存在，当多个拷贝逃过随机丢失时，也预期出现软扫荡 [9, 11]。Hermisson 和 Pennings 把该过程近似为：建成拷贝数服从均值为 λ = 2 h α_b x 的泊松分布，其中 α_b = 2 Ne s_b，x 是选择开始时的频率 [9]。对加性选择，h = 1/2，因此 λ = 2 Ne s x。多于一个拷贝建成的无条件概率为 1 − (1 + λ) exp(−λ)。在 2 Ne s = 200 且 x = 0.010 时，λ = 2.000，该概率为 0.5940；在 2 Ne s = 50 且 x = 0.050 时，λ = 2.500，该概率为 0.7127（图 9.5c）。这类第二型软扫荡中，参与的拷贝血缘同一；即使突变率很低，只要现存等位基因的相对优势较高，这类软扫荡也已经常见 [9]。与新突变相比，来自现存变异的适应很可能导致更快的演化、更多小效应等位基因的固定以及更多隐性等位基因的扩散 [44]。Innan 和 Kim 表明，在强人工选择下，固定后留下的连锁变异量取决于先前为中性的等位基因的初始频率 [64]。Wilson、Petrov 和 Messer 把反复突变理论扩展到群体大小变化，并表明瓶颈可以从起初的软扫荡中清除除一条以外的全部适应性谱系，从而使清除变硬 [109]。

### 9.2.4 扫描的可靠性

经验基因组扫描应会漏掉许多选择目标，当受青睐的等位基因是隐性的、或原本是中性的现存变异时漏得更多 [13]。包括 nSL 在内的单倍型检验仍然对群体历史假设敏感 [49]，因此区分来自现存变异的清除与新发突变的清除，依赖于在显式模型下组合多种统计量 [45]。Booker、Jackson 和 Keightley 综述了用分歧、多样性和单倍型结构检测正选择的方法，并指出这些检验的应用已在多个物种中报告普遍的适应性分子演化 [76]。Cutter 和 Payseur 认为，硬扫荡与软扫荡、群体历史以及混杂的基因组变量，都可以造成物种间连锁选择信号的差异 [77]。软肩部效应还意味着，被归为软扫荡或不完全清除的窗口可能位于硬扫荡的侧翼 [67]。

## 9.3 支持证据

### 9.3.1 人类个案

长程单倍型检验找到了强的候选清除，包括与皮肤色素和毛囊发育有关的基因，以及同一群体中受选择的同一通路的成对基因 [8]。Enattah 等把成人型低乳糖酶活性定位到 47 kb 区间，并发现位于 LCT 上游约 14 kb 的变异 C/T−13910，在芬兰家系以及来自四个群体的 236 名个体中，与生化证实的乳糖酶非持续完全关联 [115]。Bersaglieri 等在 LCT 周围 3.2 Mb 内分型了 101 个 SNP，发现与乳糖酶持续性相关的两个等位基因标记一条常见单倍型，在北欧来源群体中频率约 77%，并且在超过 1 Mb 的范围内基本未被打断；他们估计强选择发生在过去 5,000–10,000 年内 [116]。东非的乳糖酶持续性来自与欧洲不同的突变，位于不同的单倍型背景上，非洲等位基因显示延伸的单倍型纯合度，符合过去约 7,000 年内的一次清除 [14]。Itan 等用欧洲新石器时代的群体扩散模拟推断，乳糖酶持续性与乳业可以共演化，并且 −13,910*T 等位基因在早期新石器时代中欧人中很少或缺失 [117]。Voight 等在尚未固定的等位基因上发现了广泛的近期选择信号 [7]。Pickrell 等扫描了人类基因组多样性–CEPH 群体中的 53 个群体，细化了已知清除的地理分布，并报告了先前未被认识的候选位点，包括非非洲群体中 NRG–ERBB4 发育通路的基因 [69]。Barreiro 等分析了 280 万个 HapMap 二期 SNP，发现正选择提高了基因区域的群体分化，主要发生在非同义和 5′-UTR 变异上 [70]。Grossman 等提出多重信号复合（CMS），把多种清除足迹的检验结合起来，把群体特异的选择信号定位到中位数 55 千碱基，并识别已知和新的候选因果变异 [68]。

Peter、Huerta-Sanchez 和 Nielsen 对人类七个强清除使用近似贝叶斯计算（Approximate Bayesian Computation，ABC），推断 ADH1B、LCT 和 EDAR 似乎由新突变引发清除，ASPM 和 PSCA 最可能受现存变异影响，TRPV6 显示出选择信号，而 G6PD 既不符合中性模型也不符合清除模型，大概归因于平衡选择 [45]。Ferrer-Admetlla 等在 HapMap3 约鲁巴人数据上使用 nSL，发现了脂质代谢基因受选择的强证据 [49]。CLUES 后来推断了欧洲人中 MCM6 和汉族人中 EDAR 的频率轨迹，发现 EDAR 比先前声称的古老得多 [57]。Stephens 等根据单倍型溯祖估计 CCR5-Δ32 等位基因约在 700 年前起源，范围为 275–1,875 年，并把欧亚频率梯度解释为与历史上的选择事件相一致 [122]。Sabeti 等后来用更密的图谱和全基因组对照重新评估该结论，发现 CCR5-Δ32 上的变异相对其他位点并不突出 [123]。Tishkoff 等发现，与疟疾抗性相关的 G6PD A− 和 Med 等位基因独立起源，并且频率上升快于漂变所能解释的速度；A− 被标定在过去 3,840–11,760 年，Med 被标定在过去 1,600–6,640 年 [124]。

### 9.3.2 果蝇中的软扫荡

在 D. melanogaster 的杀虫剂抗性位点 Ace 上，多个抗性等位基因在群体内迅速且反复地产生，这意味着有效群体足够大，适应不受突变限制 [15]。Mutero 等鉴定出五个与杀虫剂敏感性降低相关的 Ace 点突变，并发现多个突变可以组合在同一个蛋白上 [120]。Menozzi 等后来发现四个广泛分布的 Ace 突变 I161V、G265A、F330Y 和 G368A，它们单独或组合出现，并且大多数自然群体携带等位基因混合物 [121]。Daborn 等表明，D. melanogaster 的 DDT 抗性与 Cyp6g1 的过转录相关，并且仅该基因的过转录就足以且必要地产生抗性；抗性等位基因在 Cyp6g1 的 5′ 端携带 Accord 转座子插入，并已在全球扩散 [118]。Schmidt 等后来描述了 Cyp6g1 上涉及拷贝数变异和另外两个转座子插入的自然等位基因系列，更衍生的等位基因带来更强的 DDT 抗性 [119]。Garud 等提出了 H12 和 H2/H1 统计量，发现北美果蝇中排名前 50 的峰更容易由软扫荡而不是硬扫荡产生（图 9.1）[12]。他们还指出，所综述的 D. melanogaster 三个已确认的近期适应案例都产生了软扫荡 [12]。Garud、Messer 和 Petrov 后来重述了该单倍型分类，并报告同一北美扫描把 Ace、Cyp6g1 和 CHKov1 恢复为软扫荡位点 [110]。Harris、Sackman 和 Jensen 后来重新检查了该研究，以及一项人类分类器研究和一项病毒分析，发现在现实群体历史下，硬扫荡和中性模型的假阳性率都非常高 [24]。

### 9.3.3 机器学习

S/HIC 及其适用于未定相数据的后继方法 diploS/HIC 把窗口分为硬扫荡、软扫荡、连锁或中性，对群体历史设定错误不敏感 [16, 17]。用于六个人类群体时，S/HIC 提示软扫荡占近期适应的大部分 [18]。Elhaik 和 Graur 认为，这一监督分类器是在模拟数据上训练的，因为该研究缺少事先已知按中性、硬扫荡或软扫荡演化的基因组片段 [78]。对来自非洲和美洲的 Aedes aegypti 样本所做的机器学习扫描报告，软扫荡比硬扫荡更常见 [79]。

### 9.3.4 理论综述

Stephan，以及 Hermisson 和 Pennings，总结了清除模型如何扩展到群体结构、清除之间的干扰和来自现存变异的适应 [19, 20]。Messer 和 Petrov 综述了经由软扫荡的快速适应，并认为软扫荡可能在许多物种中占主导 [66]。Booker、Jackson 和 Keightley 综述了检测正选择的全基因组方法 [76]。Cutter 和 Payseur 综述了跨物种的连锁选择信号，并把硬扫荡与软扫荡列为可造成类群间差异的特征之一 [77]。

## 9.4 反面证据与难点

### 9.4.1 人类中硬扫荡可能很少

在 179 个人类基因组中，人类特有氨基酸替代周围的多样性低谷并不比同义替代周围更深，提示在过去约 25 万年里经典清除不是人类适应的主要方式 [21]。Pritchard、Pickrell 和 Coop 认为不留下经典清除信号的多基因适应可能更重要 [22]。他们还写道，数据显示强选择使新突变在特定群体中迅速固定的情形并不常见 [22]。

### 9.4.2 软扫荡的结论有争议

Jensen 认为现有的经验和实验证据还不支持适应不受突变限制的模型 [23]。Harris、Sackman 和 Jensen 重新检查了三项报告软扫荡普遍存在的研究，发现在现实群体历史下，这些方法在硬扫荡和中性模型下的假阳性率都非常高 [24]。Harris 和 Jensen 后来论证，选择的基因组扫描应被当作溯祖模型选择问题，因为现有方法在现实群体历史下往往真阳性率低或假阳性率高 [107]。Johri 等建议推断应从已经包含突变、重组、群体历史、纯化选择和背景选择的基线模型出发 [105]。Elhaik 和 Graur 认为，人类 S/HIC 分析缺少用于训练的、有经验标签的基因组片段，因此来自模拟训练分类器的推断依赖于训练模拟 [78]。软肩部模拟表明，简单汇总统计量可能无法把硬扫荡与软扫荡分开，因为硬扫荡的侧翼可以类似于软扫荡 [67]。波动选择也可以在不固定的情况下维持多态性：在一个北美果园中，Bergland 等在 D. melanogaster 中发现了数百个呈季节性振荡的多态位点，这与平衡选择维持可能有数百万年之久的等位基因相一致 [55]。

### 9.4.3 群体历史

经验离群值扫描会漏掉许多、有时是大部分选择目标；在瓶颈之后、对隐性等位基因以及对现存变异的选择，假发现率更高，因此找到的位点是有偏的子集 [13]。Jensen、Kim、DuMont、Aquadro 和 Bustamante 表明，Kim 和 Stephan 的复合似然比检验对未被发现的群体结构或近期瓶颈并不稳健，某些参数组合下假阳性率接近 90% [112]。Harris 等发现，在拟合良好的群体历史下，硬扫荡就能解释原先被读作软扫荡的数据 [24]。Cutter 和 Payseur 同样把群体历史视为比较物种间连锁选择信号时的遮蔽因素 [77]。

### 9.4.4 背景选择

连锁位点上的纯化选择同样降低多样性并使频率谱偏斜，因此清除扫描需要包含它的零模型（第 8 章）[19]。Charlesworth 和 Jensen 综述了选择清除、背景选择、联合超显性和 Hill–Robertson 干扰，并强调把这些足迹与群体历史分开的困难 [106]。Schrider 论证，背景选择并不模仿选择清除所产生的多样性、频率谱和连锁不平衡模式，因此这两种过程不能互相替代，用来解释局部低谷 [108]。Ewing 和 Jensen 发现，忽略背景选择可以使近似贝叶斯群体历史推断产生偏倚 [113]。Johri、Charlesworth 和 Jensen 表明，在评估适应过程之前，需要一个联合推断群体历史和纯化选择的零模型 [114]。因此，SweepFinder 通常只使用变异位点；Huber 等在模拟中表明，加入不变位点、外类群固定差异以及用于体现背景选择的局部降低的有效群体大小，能够在控制突变率变异的同时提高检测功效和定位精度 [59]。Braverman 等此前已发现一些多样性降低的 Drosophila 位点，其频率谱缺少简单搭便车所预期的稀有变异偏斜，这也是单凭多样性低谷不足以作出诊断的原因之一 [61]。

## 9.5 地位与理由

### 9.5.1 地位标签及其理由

**选择清除已验证；硬扫荡与软扫荡的相对频率有争议。** 个别清除已由功能和表型研究确认 [14, 25]，软扫荡理论也已确立 [9, 10]。关于哪种方式在全基因组上占主导的结论相互冲突 [18, 21, 24]，答案取决于本身就不确定的群体历史模型。Messer 和 Petrov 认为软扫荡可能是许多物种中的主要方式 [66]，而 Harris、Sackman 和 Jensen 以及 Elhaik 和 Graur 对支持该结论的全基因组证据提出异议 [24, 78]。

### 9.5.2 什么结果会改变判断

解决硬扫荡与软扫荡相对频率的问题，需要在不依赖脆弱群体历史假设的情况下区分不同的选择模式。分类器需要在现实群体历史模型 [24] 下通过低假阳性率验证，这些模型还应包含突变率变异和背景选择 [59]。来自古 DNA [30, 56] 的时间序列和演化重测序（evolve-and-resequence，E&R）实验 [51] 可以在选择过程中直接追踪等位基因轨迹，不过古代数据集仍受限于死后损伤、片段化、低覆盖度以及通常较低的样本量 [56]。若干类群中现已有经验研究，但它们并不共用一套硬扫荡与软扫荡流程。Booker、Jackson 和 Keightley 综述了跨物种应用的检测方法 [76]，Cutter 和 Payseur 综述了连锁选择信号为何在物种间不同，其中包括硬扫荡与软扫荡可能存在的差异 [77]。Colosimo 等表明，同一主效位点解释了两个相距很远的刺鱼群体中平行的骨板减少 [80]。同一团队后来的研究把该位点鉴定为 EDA，并发现全球低骨板淡水群体反复使用来自一条祖先低骨板单倍型的 EDA 等位基因；该单倍型已超过二百万年，并且仍以低频率存在于海洋鱼中，这是通向平行适应的现存变异途径 [128]。Jones 等测序了海洋和淡水刺鱼，并得出结论：全球共享现存变异的再利用，包括染色体倒位，促成了反复的海洋–淡水分化 [129]。Hohenlohe 等用测序 RAD 标签扫描海洋和淡水刺鱼群体，发现独立起源的淡水群体之间存在平行分化的基因组区域 [81]。Huang 等在水稻驯化中识别出 55 个选择清除 [84]。Lai 等推断，24 个非编码区域中的现存变异是一种鸣禽高低海拔适应的主要遗传来源 [82]。Ketchum、Matute 和 Schrider 对 Aedes aegypti 做了机器学习扫描，并报告软扫荡比硬扫荡更常见 [79]。目前还没有一套共同流程，在植物、动物和微生物之间报告硬扫荡与软扫荡的频率。

## 9.6 植物、作物与葡萄

### 9.6.1 玉米

Wang 等发现，玉米驯化中对 teosinte branched1（tb1）的选择效应只限于该基因的调控区，在蛋白编码区检测不到；高重组率和漫长的驯化期可能限制了这一效应 [26]。Studer、Zhao、Ross-Ibarra 和 Doebley 后来表明，该调控区中的一个 Hopscotch 转座子插入增强了 tb1 的表达，部分解释了玉米更强的顶端优势；该插入比驯化早至少 1 万年，因此选择作用于现存变异 [25]。在全基因组层面，Hufford 等发现了驯化后多样性恢复、可能来自野生近缘种的渐渗，以及驯化期的选择强于改良期的证据 [27]。Innan 和 Kim 此前已表明，对先前为中性的等位基因发生的驯化清除不一定清除连锁变异，残留多样性取决于该等位基因的初始频率 [64]。

水稻提供了另一种作物的全基因组驯化扫描。Huang 等测序了 446 份野生 Oryza rufipogon 材料和 1,083 份栽培籼稻与粳稻品种，并识别出驯化期间发生的 55 个选择清除 [84]。Wang 等克隆了大豆持绿 G 基因，表明它控制种子休眠并在大豆驯化中带有选择证据，并报告水稻和番茄中的直系同源基因在驯化中也显示选择证据 [85]。水稻扫描和大豆基因研究识别出候选驯化目标。要估计水稻驯化清除中有多大比例始于现存变异，需要等位基因年龄或祖先证据 [64, 84]。大豆基因研究是单独的候选驯化目标 [85]。

### 9.6.2 葡萄

在 472 份 Vitis 材料中，Liang 等发现了与浆果可食性和抗逆性有关的选择清除 [28]。在 345 份野生和栽培葡萄中，Xiao 等用机器学习推断软扫荡是人工选择的主要信号，并发现芳香化合物合成基因富集在既受选择又来自欧洲野生葡萄渐渗的区域 [29]。Myles 等对 1,000 多份栽培葡萄及其野生近缘种样本做了基因分型，支持 vinifera 起源于近东，并发现葡萄进入欧洲时来自当地 sylvestris 的渐渗 [86]。Dong 等分析了 3,525 份栽培和野生材料，推断约 1.1 万年前在西亚和高加索发生了两次驯化，并报告了对浆果适口性、雌雄同花、麝香风味和果皮颜色的选择 [87]。

### 9.6.3 克隆作物

在克隆繁殖的作物中，一个品种就是一个基因型，所以清除随着育种者选择亲本而在品种之间发生。葡萄重测序扫描混合了选择、系谱结构和渐渗 [28, 29]。这类扫描需要包含选择、系谱结构和渐渗的群体历史零模型。Balloux、Lehmann 和 de Meeûs 表明，高比例的克隆繁殖会提高杂合度以及一个位点上可维持的等位基因数，而基因型多样性随克隆程度升高而下降 [88]。Myles 等发现，vinifera 内部的多样性包含在由优良品种杂交产生的近缘系谱网络中，并伴随营养繁殖 [86]。Dong 等的 3,525 份材料群体同样记录了驯化、扩散和性状选择历史下的栽培多样性 [87]。

## 9.7 用公开数据检验

### 9.7.1 数据

清除扫描所用的公开数据包括用 SweeD 扫描的千人基因组计划 1 号染色体 [48]、果蝇遗传参考群体（Drosophila Genetic Reference Panel）[12]、对 75 份野生、地方品种和改良玉米品系的全基因组重测序 [27]，以及已发表的葡萄重测序群体 [28, 29]。更大的样本量可提高检测精度 [48]。实验 Pool-Seq [52] 和古 DNA 时间断面 [30] 提供了时间数据。刺鱼 RAD 标签群体 [81]、野生和栽培材料的水稻重测序 [84]，以及鸣禽基因组 [82]，把经验选择扫描扩展到人类、果蝇和已点名的作物群体之外。

### 9.7.2 工具

对于频率谱的复合似然扫描 [5]，SweepFinder2 提高了灵敏度、对突变率变异和背景选择的稳健性以及对重组图谱的支持 [47]，而 SweeD 提供了并行化、支持检查点的扩展版本，单线程顺序运行速度比 SweepFinder 最高快 22 倍，可扩展至数千条序列，并能从群体历史模型计算中性频率谱 [48]。Vy 和 Kim 提出了一种检测不完全清除的复合似然方法，利用携带有利等位基因的染色体与不携带该等位基因的染色体之间的对比 [111]。Selscan 计算 iHS [7]；nSL 无需遗传图谱即可检测不完全硬扫荡和软扫荡，并对重组率变异具有稳健性 [49]。H12 和 H2/H1 针对软扫荡结构 [12]，diploS/HIC 对未定相数据进行分类 [17]，而 CLUES 在祖先重组图上近似计算全似然 [57]。Relate 估计数千个样本的全基因组谱系，并应用于千人基因组计划单倍型 [71]。tsinfer 在大型群体数据集中推断全基因组历史，并应用于千人基因组、西蒙斯基因组多样性计划和英国生物样本库 [72]。Wohns 等推断了现代和古代基因组的统一谱系 [73]。VolcanoFinder 根据受体物种的多态性扫描适应性渐渗 [91]。Lee 和 Coop 提出了一种复合似然方法，把独立突变、共享现存变异和基因流区分为趋同适应的不同方式 [83]。零模型模拟使用 msprime 或 discoal [74, 75]。msprime 为大样本模拟带重组的溯祖过程 [74]。discoal 在非平衡群体历史下模拟硬扫荡和软扫荡，包括对适应性等位基因反复突变的清除 [75]。

### 9.7.3 分析

用远离基因的假定中性位点拟合群体历史模型，然后在该模型下模拟中性数据以及硬扫荡和软扫荡。在真实和模拟数据上计算扫描统计量，并按模拟而不是经验百分位设定阈值 [13]。只有当模拟表明在你的样本量和群体历史下两类可以区分时，才把窗口归为硬扫荡或软扫荡 [24]。外类群固定差异和局部有效群体大小降低可以控制突变率变异和背景选择 [59]。应纳入模拟硬扫荡侧翼上的窗口，因为这些肩部可以类似于软扫荡或不完全清除 [67]。脚本 [`scripts/ch09_sweeps_figures.py`](../scripts/ch09_sweeps_figures.py) 计算样本中适应性等位基因有多于一个起源的概率（图 9.2）。脚本 [`scripts/fig09_3_soft_sweep_regimes.py`](../scripts/fig09_3_soft_sweep_regimes.py) 绘制 2006 年单倍体区间（图 9.3）。脚本 [`scripts/fig09_4_spatial_sweep_signatures.py`](../scripts/fig09_4_spatial_sweep_signatures.py) 绘制示意性空间扫描（图 9.4）。脚本 [`scripts/fig09_5_ewens_standing_transition.py`](../scripts/fig09_5_ewens_standing_transition.py) 绘制 Ewens 单倍型数目分布和现存变异建成曲线（图 9.5）。脚本 [`scripts/fig09_6_spatial_rs_footprints.py`](../scripts/fig09_6_spatial_rs_footprints.py) 绘制 r/s 轴上的示意性足迹（图 9.6）。

### 9.7.4 什么结果会推翻这一理论

在重组正常的区域中，一个功能已确认的强适应性等位基因周围既没有连锁多样性降低，也没有单倍型结构，这将会推翻这一理论 [1, 9]。

## 9.8 近年新发现（2015–2026）

### 9.8.1 时间序列和演化重测序数据直接观察到选择清除

2010 年，Burke 等在超过 600 代的加速发育（快约 20%）实验室选择之后对 D. melanogaster 进行了重测序，在 688,520 个中等频率 SNP 中发现了几十个区域的分化，但未出现使新的无条件有利突变固定的经典清除，这指向不完全清除或软扫荡 [32]。自 2015 年以来，直接的时间序列已在全基因组范围内追踪选择 [30, 56]。Mathieson 等扫描了 230 个古代欧亚大陆西部个体（公元前 6500 年至公元前 300 年；其中 163 个为新报道，包括安纳托利亚新石器时代农民和公元前 5600 年至公元前 300 年的萨马拉草原时间断面），检出了作用于饮食、色素沉着、免疫的选择以及两次作用于身高的选择事件 [30]。Skoglund 和 Mathieson 综述了史前人类基因组如何记录非洲、欧洲和大洋洲的农业扩张以及塑造表型多样性的自然选择，尽管亚洲和非洲的研究仍然不足 [31]。Dehasque 等指出，古 DNA 时间序列能够在等位基因变化之前、期间和之后量化选择，但死后损伤、片段化、低覆盖度以及通常较低的样本量仍然是限制因素 [56]。

在实验演化中，Long 等综述了涵盖 RNA、细菌、酵母和 D. melanogaster 的演化重测序研究，将结果差异主要归因于起始群体大小、预先存在的变异、重组率和适应性景观 [51]。在对 12 个 E. coli 群体每隔 500 代测序一次、持续 6 万代的研究中，Good 等观察到持续而快速的分子适应，伴随相互竞争的有利变异、大多数群体中的准稳定共存，以及由上位性和历史偶然性导致的选择目标转移 [50]。Barghi 等将 10 个 D. simulans 重复群体暴露于新的温度环境中，发现了趋同表型和 99 个受选择等位基因（平均选择系数 s = 0.059），每个等位基因只在部分重复群体中频率上升，这比独立清除更符合冗余和数量性状模型 [33]。Buffalo 和 Coop 通过解析推导表明，数十代间中性等位基因频率变化的时间自协方差可以估计加性适合度方差、漂变有效群体大小以及连锁选择方差所占比例 [54]。基于现代基因组，CLUES 在模拟中相对于 nSL 和 SDS 提高了检测选择的功效，推断了欧洲人中 MCM6 和汉族人中 EDAR 的频率轨迹（发现 EDAR 比先前声称的古老得多），并在 ASIP、KITLG 和 TYR 上发现了强选择的证据（尤其是在过去 5,000 年内），在 OCA2/HERC2 上发现了古老得多的选择，而在 TYRP1 上未发现选择证据 [57]。

谱系方法现在能在早期推断无法处理的样本量上恢复树。Speidel 等提出 Relate，可扩展到超过 10,000 条序列，估计枝长、突变年龄和历史群体大小，并应用于来自 26 个人类群体的千人基因组计划单倍型 [71]。Kelleher 等提出 tsinfer，以与早期方法相当的精度推断全基因组历史，同时处理多得多的序列，并应用于千人基因组、西蒙斯基因组多样性计划和英国生物样本库 [72]。Wohns 等推断了现代和古代基因组的统一谱系，并用古代样本约束和标定亲缘关系 [73]。Relate 估计突变年龄 [71]。tsinfer 以及 Wohns 等推断谱系 [72, 73]。CLUES 推断选择和等位基因频率轨迹 [57]。

Lai 等重测序了 80 个鸣禽基因组，并推断 24 个非编码区域中的现存变异是高低海拔适应的主要来源 [82]。Lee 和 Coop 提供了一种基于模型的检验，把独立突变、共享现存变异和基因流区分为趋同适应的途径 [83]。Linnen 等研究了内布拉斯加沙丘上的浅色鹿鼠，并推断衍生的 Agouti 等位基因在沙丘形成之后重新起源，这是来自新突变的近期局部适应案例 [130]。Wootton 等发现 pfcrt 周围存在广泛连锁不平衡，并且至少有四次氯喹抗性奠基事件，其中一条抗性单倍型在亚洲和非洲大部分地区达到高频 [125]。Ariey 等把 K13 螺旋桨结构域中的突变与体外和体内青蒿素抗性联系起来 [126]。Anderson 等随后在 2001 年至 2014 年间追踪泰国西部的 kelch13，描述了 32 个独立编码突变，并把抗性上升解释为由较大突变目标和较高群体突变供给驱动的、仍在进行的软扫荡 [127]。

### 9.8.2 机器学习检测选择清除及其局限

Schrider 和 Kern 将监督式机器学习综述为群体基因组学中的新兴范式，其近期应用优于竞争方法，但仍未得到充分利用 [35]。S/HIC 和 diploS/HIC 将窗口分类为硬扫荡、软扫荡、连锁或中性，同时对群体历史设定错误具有稳健性 [16, 17]；用于六个人类群体时，S/HIC 提示软扫荡占近期适应的大部分 [18]。在汇总统计量之外，Flagel、Brandvain 和 Schrider 将序列比对编码为图像，供无似然卷积神经网络（convolutional neural network，CNN）应用于多个演化问题，发现 CNN 往往达到或超过现有方法的准确度，包括在尚无详细理论处理的问题上 [42]。

其他框架直接对相关统计量建模。Sugden 等提出了 SWIF(r)，这是一种在群体历史模拟上训练的概率方法，对选择统计量的联合分布建模并计算每个位点的后验清除概率；在南部非洲 45 名 ‡Khomani San 狩猎采集者中，SWIF(r) 发现代谢和肥胖基因存在适应性富集 [43]。Mughal 和 DeGiorgio 提出了 Trendsetter，这是一种使用趋势滤波和正则化处理空间相关统计量的惩罚回归方法；Trendsetter 可以分类硬扫荡和软扫荡，对大量缺失数据和强背景选择具有稳健性，功效与现有同类方法相当，并检出了欧洲人中的 LCT、东亚人中的 EDAR 以及新的人类候选位点 [58]。然而，分类器仍然对训练假设敏感：Harris、Sackman 和 Jensen 重新检查了软扫荡的结论，发现在现实群体历史的中性和硬扫荡模型下假阳性率都非常高 [24]。Elhaik 和 Graur 认为，人类 S/HIC 研究缺少有经验标签的基因组片段，因此是在模拟数据上训练的 [78]。Ketchum、Matute 和 Schrider 把一种能检测硬扫荡和软扫荡的机器学习方法用于来自非洲和美洲的 Aedes aegypti 样本，并报告软扫荡比硬扫荡更常见 [79]。软肩部模拟仍是另一项限制：训练用于识别软扫荡的分类器，也可能在硬扫荡的侧翼上给出阳性 [67]。

### 9.8.3 多基因适应信号弱于最初的报道

2014 年，Berg 和 Coop 将加性全基因组关联研究（genome-wide association study，GWAS）效应值与跨群体的中性遗传值漂变模型相结合，在人类基因组多样性计划（Human Genome Diversity Panel）中报道了身高及另外若干性状的假定局部多基因适应信号，同时也指出了注意事项 [36]。2016 年，Field 等提出了单例密度评分（singleton density score，SDS），并分析了 3195 个 UK10K 基因组。SDS 反映现代英国人祖先在过去约 2000 至 3000 年间的等位基因频率变化。对 3000 个样本，SDS 的时间尺度约为 75 代。SDS 对在 100 多代以前就已停止的选择几乎检测不到信号。他们报告乳糖酶和主要组织相容性复合体有强选择信号，并有利于金发和蓝眼，还发现近期对身高增加的选择推动了几乎全基因组的等位基因频率变化 [39]。

在同质生物样本库数据中进行的重新分析削弱了关于身高的结论 [37, 38]。早期研究依赖于 GIANT 联盟荟萃分析的效应值；Sohail 等在英国生物样本库（UK Biobank）中重复这些分析时表明，由大量未达显著性阈值的 SNP 构建的多基因适应信号对未经校正的群体分层极为敏感，这意味着对典型的多基因评分应谨慎解读 [37]。Berg 等独立在英国生物样本库中发现，欧洲人多基因身高信号大幅减弱或消失，提供了先前分析受群体分层混淆的证据，并得出结论：身高上的强多基因适应目前缺乏支持，而且 GWAS 中的分层校正未必总是充分 [38]。Novembre 和 Barton 建议在解读多基因选择检验时保持审慎 [40]，Barton、Hermisson 和 Nordborg 强调在解读基于 GWAS 的关于人类变异的论断时需格外谨慎 [41]。Barghi、Hermisson 和 Schlötterer 在对多基因适应的广泛综述中认为，大多数适应过程是多基因的，并指出位点异质性和重复群体之间的非平行性是冗余的标志 [34]。Pritchard、Pickrell 和 Coop 此前已论证，多基因适应可以在没有经典清除信号的情况下实现快速表型变化 [22]。

## 9.9 常见错误

- 不用模拟的中性分布，就把经验离群值当作选择的确凿证据 [13]。
- 因为看到几条单倍型就称之为软扫荡，而不检查古老的硬扫荡或瓶颈能否给出同样结果 [24]。
- 把硬扫荡侧翼上的窗口当作软扫荡或不完全清除，因为这些肩部上的重组可以模仿两者 [67]。
- 只凭多样性降低就认定清除；背景选择 [19, 59]、突变率变异 [59] 和重组率变异 [49] 也会混淆多样性和清除统计量。
- 在阅读软扫荡概率曲线时，把 Hermisson 和 Pennings（2005）的二倍体标度 Θ_u = 4 Ne u 与 Pennings 和 Hermisson（2006）的单倍体标度 Θ = 2 Ne u 混用 [9, 10]。
- 鉴于经验扫描的假发现率 [13] 以及 tb1 等目标所需的功能研究 [25]，在没有功能或关联证据的情况下就把离群值候选基因报告为驯化基因。
- 把克隆作物群体当作随机有性样本来扫描，而不使用包含系谱和营养繁殖的零模型。

## 9.10 未解决的问题

### 9.10.1 在不同物种中，适应有多大比例经由硬扫荡、软扫荡或多基因变化完成 [18, 22, 24]？

即便在同一个物种内，各种估计也存在分歧。在人类中，氨基酸替代周围的多样性提示经典清除很少 [21]，多基因适应被提出为更主要的贡献者 [22]，而 S/HIC 推断软扫荡占近期适应的大部分 [18]，Harris、Sackman 和 Jensen 则表明现实群体历史下的硬扫荡会模仿软扫荡 [24]。人类和 Drosophila 已有基因组群体数据集 [12, 18, 21]，同时还有实验室研究表明 15 代后出现近 5,000 个偏离 SNP（假发现率 < 0.005%）[53]、超过 600 代的不完全清除或软扫荡 [32]，以及冗余的多基因变化 [33]。在这两个系统之外，刺鱼研究记录了平行适应：同一刺鱼主效位点解释了平行的骨板减少 [80]，刺鱼 RAD 扫描恢复了平行分化 [81]。水稻重测序识别出 55 个驯化清除 [84]，一项鸣禽研究把高低海拔适应主要归因于现存变异 [82]，一项 Aedes aegypti 机器学习扫描报告软扫荡比硬扫荡更常见 [79]。在时间数据和自然群体数据集中联合推断群体历史、背景选择和选择，将能厘清不同物种中各类方式所占的比例 [24, 51, 56]。

### 9.10.2 当群体历史、背景选择和清除年龄都不确定时，还能区分硬扫荡和软扫荡吗？

瓶颈和古老的硬扫荡可能留下多条单倍型，从而模仿软扫荡 [24]，而背景选择 [19, 59] 和突变率变异 [59] 会扭曲多样性和频率谱。软肩部增加了一个空间混杂因素：硬扫荡侧翼上的重组可以类似于软扫荡或不完全清除 [67]。模拟表明，nSL 等统计量仍然对群体历史假设敏感 [49]，对人类、果蝇和病毒研究的重新分析报道，在现实群体历史下软扫荡判定的假阳性率非常高 [24]。较新的方法纳入了背景选择 [59]、对其具有稳健性 [58]，或在祖先重组图上进行积分 [57]。在数千个现代和古代基因组的尺度上推断谱系，可为这些比较提供局部树 [71, 72, 73]。以直接观察轨迹的古 DNA 或实验时间序列为锚点，在群体历史、背景选择和清除年龄存在较大不确定性的范围内对分类器进行基准评估，将能显示硬扫荡和软扫荡在哪些条件下仍可区分 [24, 56, 57]。

### 9.10.3 在只有育种杂交时才发生重组的克隆多年生作物中，清除扫描应该怎么做？

搭便车模型描述了在有性繁殖群体中重组和交换如何限制连锁足迹 [1, 2]，而在克隆繁殖的作物中，每个品种就是一个基因型，清除是随着育种者选择亲本而在品种之间发生的。克隆和部分克隆繁殖会改变杂合度和基因型多样性：高比例克隆会提高杂合度，而基因型多样性下降 [88]。葡萄群体显示近缘系谱关系和营养繁殖 [86]。Dong 等的 3,525 份栽培和野生材料群体记录了对驯化性状的选择 [87]。葡萄已有重测序群体数据，包括 472 份 Vitis 材料 [28] 和 345 份野生与栽培葡萄 [29]，其中的扫描将选择与系谱结构和渐渗混合在一起 [28, 29]。专门为克隆多年生作物育种校准的清除扫描框架仍然缺乏。模拟代表克隆繁殖、间歇性杂交和野生渐渗的群体历史与系谱零模型，并用功能已确认的目标加以检验，将能确立可靠的扫描流程。

### 9.10.4 在人类和作物中，来自现存变异的选择清除有多常见？

与新突变相比，来自现存变异的适应很可能进展更快、固定更多小效应等位基因并扩散更多隐性等位基因 [44]，但其较弱的足迹和稀有等位基因的丢失会导致扫描漏掉许多目标 [11, 13]。Innan 和 Kim 表明，对先前为中性的等位基因的驯化选择不一定清除连锁变异，这取决于初始频率 [64]。在人类中，对七个强清除的近似贝叶斯计算推断，ASPM 和 PSCA 最可能受现存变异影响，而 ADH1B、LCT 和 EDAR 似乎由新突变引发清除 [45]。在玉米中，tb1 位点的 Hopscotch 插入比驯化早至少 1 万年 [25]。作物研究识别出驯化清除，包括栽培稻中的 55 个清除 [84] 以及玉米驯化和改良的全基因组扫描 [27]，但作物清除中始于现存变异的比例，其全基因组估计仍然稀少。利用古 DNA、野生祖先和基于谱系的轨迹估计等位基因年龄，将能量化来自现存变异的清除频率 [25, 45, 56, 57]。

### 9.10.5 如何区分同一位点上的选择清除与多基因变化？

多基因适应会在许多位点上微弱地改变等位基因频率 [36, 54]，但效应较大的位点可能类似于清除，而未经校正的群体分层也可能夸大多基因检验的信号 [37, 38]。在英国生物样本库的重新分析中，欧洲人多基因身高评分上的选择信号大幅减弱或消失，这指示存在群体分层混淆 [37, 38]。D. simulans 中的实验演化表明，遗传冗余会产生位点异质性和重复群体之间的非平行性 [33, 34]，同时时间自协方差在数十代尺度上估计由多基因适合度变异产生的连锁选择方差 [54]。在同一位点上区分选择清除与多基因变化，需要将控制群体分层后的效应估计与时间轨迹及重复群体比较结合起来 [34, 37, 38, 54]。

### 9.10.6 适应性渐渗中有多少是选择清除？

从近缘谱系获得的有利等位基因可能会加速在新环境中的适应，这就引出一个问题：渐渗变异有多大频率会留下清除足迹，又有多大频率以多态形式持续存在 [46]。适应性渐渗已在人类 [46]、动物 [89] 和植物 [90] 中得到记录。Hedrick 把适应性渐渗与新突变和现存变异作为适应性变异来源加以比较，并综述了动物例子 [89]。Suarez-Gonzalez、Lexer 和 Cronk 从植物角度综述了适应性渐渗，并要求同时具备渐渗、选择、表型和适合度证据 [90]。VolcanoFinder 根据受体多态性扫描渐渗清除，并应用于欧洲和撒哈拉以南非洲人类群体 [91]。在人类中，现代和古代基因组利用检测渐渗片段并检验正选择的统计方法，已识别出多个具有古人类适应性渐渗强证据的区域 [46]。在作物中，野生近缘种的渐渗促进了玉米多样性的恢复 [27]，Hufford 等发现了高原玉米中适应性 mexicana 等位基因的提示性证据 [92]，葡萄的芳香化合物基因则富集在既受选择又来自欧洲野生葡萄渐渗的区域 [29]。跨物种关于适应性渐渗事件中有多大比例产生经典清除的估计仍然稀少。在现代和古代基因组中联合建模混合时间、供体分化和选择，将能度量渐渗变异引发清除的频率 [46, 56]。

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
