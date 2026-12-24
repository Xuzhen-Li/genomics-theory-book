# 第 31 章 数量遗传学与选择响应

**地位：自然选择进化部分验证（现代证据 [33, 35, 48, 57]）；Price 方程作为进化变化的一般分解已验证（数学恒等式）（现代证据 [8, 10, 11]）；多元选择响应与数量遗传学作为短期数学框架部分验证，作为长期进化轨迹部分验证（现代证据 [23, 27, 45, 52]）。**

本仓库相关条目：[price-equation](../../theories/price-equation/THEORY.md)、[multivariate-response-breeder-equation](../../theories/multivariate-response-breeder-equation/THEORY.md)。

## 31.1 内容与历史

### 31.1.1 理论的陈述

自然选择进化由 Charles Darwin 和 Alfred Russel Wallace 于 1858 年提出 [1]，并由 Darwin 于 1859 年完整阐述 [2]。个体在性状上存在变异，其中一部分变异是可遗传的，且个体在存活和繁殖上存在差异 [1, 2]。有利于存活或繁殖的可遗传变异在世代间变得更加普遍，从而改变群体并导致分化 [1, 2]。Darwin 将自然选择与驯化物种中的人工选择相提并论，认为两者都会移动群体均值 [2]。

### 31.1.2 历史与关键论文

1918 年，R. A. Fisher 调和了生物统计学派与孟德尔遗传，引入方差将变异性分解为各个组成原因 [7]。Sewall Wright 和 Fisher 将遗传力定义为无量纲群体参数，Jay Lush 将其应用于家畜育种 [16, 20]。

1970 年，George R. Price 将性状均值的变化分解为适合度–性状协方差和亲代–子代差异 [5]。1972 年，Price 将其应用于 Fisher 基本定理（见第 13 章；第 1 章讨论孟德尔遗传），表明该定理描述的是由选择引起的部分适合度变化 [6]。Price 的工作也为亲缘选择和群体选择奠定了基础 [8]。

1979 年，Russell Lande 将多元单代响应表示为加性遗传方差–协方差矩阵与选择梯度向量的乘积 [3]。1983 年，Lande 和 Stevan J. Arnold 使用多元回归将直接选择与间接选择区分开来 [4]。

## 31.2 预测

### 31.2.1 Price 方程：对变化的精确分解

在自然选择下，提高存活或繁殖的可遗传性状在世代间均值会发生移动 [1, 2]。Price 将这种单代变化形式化 [5]。设 z 为性状值，w 为绝对适合度，w̄ 为祖先平均适合度，Δz 为子代–亲代性状差异。则有

Δz̄ = Cov(w, z)/w̄ + E(wΔz)/w̄

其中 Cov(w, z)/w̄ 是相对适合度（w/w̄）与性状值之间的协方差（选择），E(wΔz)/w̄ 是经适合度加权的亲代–子代差异（传递偏差，包括突变、重组或环境变化）[5, 6]。当 E(wΔz) = 0 时，Δz̄ 等于 Cov(w, z)/w̄ [5]。Queller 提出 Price 方程是进化最基本的定理，从中推导出 Fisher 的平均超额方程、Robertson 第二定理（secondary theorem）、育种家方程和 Fisher 基本定理 [11]；而 Frank 表明，选择与传递偏差的比值为包括多层次选择在内的多种问题提供了统一框架 [10]。

![图 31.1](../figures/ch31/fig31_1_price_equation_partition.png)

**图 31.1. Price 方程对进化变化的分解。** 两幅子图组成的示意图，将性状均值的单代变化（Δz̄）分解为选择项（Cov(w, z)/w̄，由繁殖成功率的差异驱动）和传递项（E(wΔz)/w̄，由突变、重组或环境变化等非零亲代–子代偏差驱动）。 本书绘制的示意图（图中文字为英文）；由 [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py) 生成。
数据来源：概念模型，据 Price（1970）与 Price（1972）。

### 31.2.2 育种家方程与 Lande 的多元响应

Lande 方程预测 m 个相关性状的单代响应 [3]，其中表型均值为 z̄，m × m 加性遗传矩阵为 G，选择梯度为 β：

Δz̄ = Gβ

其中 β = P⁻¹s，P 为表型矩阵，s 为选择差 [3, 4]。G 的非对角线元素会加速、减缓进化或使进化偏离 β 的方向，使 βᵢ = 0 的性状也能通过相关性发生进化 [3, 4]。Lande 和 Arnold 加入了二次梯度（γ），用于描述稳定化选择、分裂选择和相关选择 [4]。

Barton、Etheridge 和 Véber 证明，当加性位点数 M → ∞ 时，家系内遗传值服从正态分布，其方差与祖先性状无关，误差阶为 1∕M，模拟表明在某些情况下收敛速度可快至 1∕M [21]。Houle 认为狭义遗传力几乎总是不适合作为比较可进化性的度量，并提出经均值标准化的加性遗传变异系数；在 842 项估计中，与适合度相关的性状具有更高的加性遗传变异性和非遗传变异性 [12]。Hansen 和 Houle 从 Lande 方程推导出多元可进化性和条件可进化性 [13]。Lande 的连锁位点模型（*Drosophila*、玉米、小鼠）得出结论，在稳定化选择下突变可以维持大量变异 [17]，而 Turelli 表明平衡方差取决于突变率、效应大小和选择强度，认为 Lande 的假说未被推翻，但其有效性只能通过更多数据和数学分析来确定 [18]。

![图 31.2](../figures/ch31/fig31_2_g_matrix_deflection.png)

**图 31.2. 双性状进化中的直接选择梯度与遗传协方差偏转。** 二维性状空间示意图，展示加性遗传方差–协方差椭圆（G）、定向选择梯度向量（β）以及由此产生的单代响应向量（Δz̄ = Gβ），说明强烈的正或负遗传协方差如何使进化轨迹偏离 β。 本书绘制的示意图（图中文字为英文）；由 [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py) 生成。
数据来源：概念模型，据 Lande（1979）与 Lande 和 Arnold（1983）。

![图 31.5](../figures/ch31/fig31_5_g_matrix_response_deflection_concept.png)

**图 31.5. 多元选择响应：G 矩阵与进化偏转。** (a) 二维性状空间（z₁, z₂）中的 Lande 多元育种家方程 Δz̄ = Gβ [3, 4]。加性遗传方差–协方差矩阵（G，青绿色椭圆）的长轴对应加性遗传方差最大的方向，即遗传最小阻力线（g_max）；当选择梯度（β，珊瑚红箭头）偏离 g_max 时，性状间遗传协方差会使进化响应向量（Δz̄，深蓝箭头）向 g_max 偏转角度 θ。(b) 受约束与无约束响应的对比 [3, 4]。强遗传协方差与选择方向不一致时，进化响应慢且偏转明显（上）；当选择与 g_max 一致或性状相互独立（近似圆形 G 矩阵）时，群体沿选择方向快速响应（下）。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[3, 4]。

### 31.2.3 G 矩阵与沿最小阻力线的进化

G 的几何结构描述了多元加性遗传方差，并可能使进化产生偏向 [28]；Schluter 考察了沿遗传最小阻力线的适应性辐射 [22]。Walsh 和 Blows 认为，多元几何视角通过显著的多元约束，调和了丰富的单性状变异与强烈选择之间的矛盾 [25]。

将观测到的 G 与零协方差 G 进行比较，Agrawal 和 Stinchcombe 发现协方差并没有约束适应的净趋势，因为约束与促进相互抵消，不过数据的异质性限制了结论的确定性 [26]。相反，Bolstad 等在 24 个 *Dalechampia scandens* 群体的花部形态中发现了明显的约束，尤其是在整合性状中，尽管可进化性对于简单约束而言似乎过大 [29]。在超过 50,000 只果蝇科（Drosophilid）翅的样本中，Houle 等发现突变变异、现存变异与 4000 万年的分化之间存在强烈的正相关，但相对于可用变异而言，进化速率非常低，这对简单约束提出了挑战 [30]。

## 31.3 支持证据

### 31.3.1 作物和家畜对人工选择的响应

Darwin 和 Wallace 汇集了来自自然史、形态学、生物地理学和驯化物种的证据，Darwin 尤其强调人工选择带来的一致性变化 [1, 2]。现代动物育种证实了持续快速的遗传变化（常伴有适合度效应），并表明数量性状通常是高度多基因的，可以用无穷小模型充分建模 [15]。基因组选择使某些主要家畜物种的遗传进展提高了一倍以上 [66]。在玉米（*Zea mays*）中，伊利诺伊长期选择实验进行了 103 个周期，产生了九个具有极端籽粒蛋白质和油分含量的相关群体 [54]。

### 31.3.2 野生群体中的选择梯度（Lande–Arnold 回归）

Lande 将 Δz̄ = Gβ 应用于哺乳动物脑–体异速生长 [3]，Lande 和 Arnold 在自然界中将直接梯度（β、γ）与选择差（s）区分开来 [4]。在 63 项研究（62 个物种，>2,500 项估计，>80% 为形态性状）中，Kingsolver 等发现 |β|（中位数 0.16）和 |γ|（中位数 0.10，关于 0 对称）呈指数分布 [33]。Hoekstra 等发现大多数 |β| < 0.15，且在数月和数年的尺度上性选择强于生存选择 [34]。Siepielski、DiBattista 和 Carlson（5,519 个时间重复，89 项研究）报告了显著的年际变异和频繁的方向逆转 [35]，但 Morrissey 和 Hadfield 表明，考虑抽样误差后，定向选择具有显著的恒定性 [37]。在空间上（3,937 项估计，60 项研究），选择主要在强度上存在差异 [36]；Kingsolver 和 Diamond（>4,600 项估计，143 项研究）发现几乎没有证据表明权衡或方向波动在大多数系统中强烈削弱了定向选择，尽管相关选择常会削弱对体型的选择 [38]。

### 31.3.3 长期系谱与重复选择系

长达数十年的个体追踪研究使得估计终身适合度与连接世代成为可能 [46]，并利用动物模型将遗传方差与环境方差分离开来 [44, 45]。在野生马鹿（*Cervus elaphus*）中，Kruuk 等未发现总适合度具有显著遗传力的证据，部分原因是寿命的环境方差较大 [47]。在 19 个野生鸟类和哺乳动物群体中，Bonnet 等发现相对适合度通常具有可观的加性遗传方差，平均为先前估计的两倍，这可能影响群体动态 [52]。在达尔文地雀（*Geospiza fortis*、*G. scandens*；1972–2001）中，Grant 和 Grant 表明短期进化具有可预测性，但由于环境波动和罕见杂交，30 年尺度的进化不可预测 [48]。

在 *Drosophila melanogaster* 中，对翅尖高度进行 55 代选择，在小（40）、中（200）和大（1,000）群体品系中分别产生了 8.6 ± 1.8、15.1 ± 1.3 和 19.8 ± 1.5 mils 的响应 [55]；超过 600 代的加速发育选择通过不完全或软选择清扫使发育速度加快了 ∼20% [56]。在 *Drosophila simulans*（10 个重复）中，热适应涉及 99 个受选择的等位基因（平均 s = 0.059），它们在不同重复子集中频率上升，证明了多基因冗余 [57]。

![图 31.3](../figures/ch31/published/barghi2019_fig2.jpg)

**图 31.3.** 进化重复群体中的适应响应与表型趋同。(A) 祖先群体与进化重复群体中雌性和雄性的甘油三酯含量，(B) 静息代谢率（CO2 排放量）；(C) 10 个进化重复群体各自雌性的甘油三酯含量和 (D) 静息代谢率，并与祖先群体比较（深卡其色条带：祖先群体最小二乘均值的 95% 置信区间）。柱表示最小二乘均值，误差棒表示 95% 置信区间。原样转载自 Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128, Figure 2. https://doi.org/10.1371/journal.pbio.3000128。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 31.4 反面证据与难点

### 31.4.1 G 矩阵跨代不稳定

Lande 方程假设多元正态性、弱选择或恒定选择以及稳定的 G，然而有限群体大小、强选择、连锁不平衡和等位基因频率变化都会改变 G [3, 4]。Arnold 等在 2008 年指出，尚未推导出将 G 的稳定性与选择、群体大小、迁移和遗传结构联系起来的方程 [23]。Roff 认为仅靠漂变就能按比例改变 G，且一项综述无法排除漂变是 G 变异的主要来源 [24]。

在 25 年间（近 7,000 次白领姬鹟 *Ficedula albicollis* 的繁殖记录），Björklund、Husby 和 Gustafsson 发现 G 发生了显著且不可预测的变化 [27]。Merilä、Sheldon 和 Kruuk 强调了停滞悖论：尽管存在遗传力和强选择，野生群体却很少表现出预期的微进化 [32]。在超过 8,000 项脊椎动物体型测量中，Uyeda 等发现了有界波动（<1 Myr）和罕见的爆发（1–360 Myr）[31]。

![图 31.4](../figures/ch31/fig31_4_predicted_vs_observed_response.png)

**图 31.4. 实证系统中多元选择响应的预测值与观测值对比。** 比较多个相关性状上观测到的表型变化与 Δz̄ = Gβ 的预测值，突出短期响应的一致性以及由环境协方差或 G 矩阵变化引起的差异。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py) 生成。
数据来源：[需补引: 含 G 矩阵、选择梯度和多性状观测响应估计的公开经验数据集]。

### 31.4.2 遗漏性状与环境协方差使选择梯度产生偏差

当被遗漏的相关性状影响适合度，或环境协方差在没有遗传响应的情况下造成表观选择时，野外的 β 估计就会产生偏差 [4, 40]。在圣基尔达（St Kilda）索艾羊（*Ovis aries*）中，Ozgul 等表明 25 年间体型下降反映的是受气候调节的密度依赖性，进化贡献很小 [49]；Wilson 等发现严酷环境将强烈的出生体重选择与较低的遗传方差耦合在一起，从而限制了微进化 [50]。

Morrissey、Kruuk 和 Wilson 警告称，在野生群体的观察性研究中，育种家方程的因果假设很可能被违背，并提倡使用 Robertson–Price 恒等式 [42]；Morrissey 区分了直接梯度与扩展梯度 [41]。Stinchcombe 等发现，在 33 篇 *Evolution* 论文（2002–2007）中，≥78% 未将二次回归系数乘以 2 以得到 γ [39]。Hadfield 等表明，使用最佳线性无偏预测（BLUP）的点估计常会使进化变化检验产生偏差，并发现先前报告的索艾羊和大山雀（*Parus major*）趋势缺乏支持 [43]。

### 31.4.3 Price 方程是恒等式，而不是动力学模型

Price 方程是一个精确的核算恒等式，而不是动力学上充分的模型 [5, 6]。它对任何祖先–后代映射都成立，不对遗传或交配作任何假设，因此进行多代预测需要关于 Cov(w, z) 和 E(wΔz) 的外部模型 [5, 6]。Ewens 认为 Fisher 基本定理在数学上是精确的，但在多位点系统中平均适合度下降时其生物学价值较低 [9]；Queller 指出，基本定理是以牺牲精确性来换取简洁性 [11]。

## 31.5 地位与理由

### 31.5.1 地位标签及其理由

**自然选择进化：部分验证（现代证据 [33, 35, 48, 57]）。** 基于 Darwin 和 Wallace [1, 2]、野生选择综合分析 [33, 35]、达尔文地雀 [48] 和实验进化 [57]，它仍保持部分验证，因为其动力学在不同情境和遗传结构下存在差异。

**Price 方程作为进化变化的一般分解：已验证（数学恒等式）（现代证据 [8, 10, 11]）。** Price [5, 6] 建立了 Δz̄ 的代数分解，现代理论证实了其统一作用 [8, 10, 11]，但由于它不是动力学模型，因此定为已验证（数学恒等式）。

**多元选择响应与数量遗传学：作为短期数学框架部分验证；作为长期进化轨迹部分验证（现代证据 [23, 27, 45, 52]）。** Lande [3]、Lande 和 Arnold [4] 以及野生适合度方差研究 [45, 52] 支持其短期应用；长期外推依赖于难以验证的 G 稳定性和环境协方差 [3, 4, 23, 27, 32, 37]，因此保持部分验证。

### 31.5.2 什么结果会改变判断

将长期多元预测从部分验证升级为已验证，需要有重复的多代野生研究证明观测轨迹在数十至数百代内符合 Δz̄ = Gβ，同时需要解析理论预测 G 在有限群体大小、选择和迁移下如何进化 [23, 27]。相反，如果在考虑了环境协方差、遗漏性状和估计不确定性的对照研究中，观测结果持续不符合单代预测，短期框架就会被削弱 [32, 42, 43]。

## 31.6 植物、作物与葡萄

### 31.6.1 基因组选择与多性状育种指数

驯化植物支撑了 Darwin 关于定向选择改变可遗传性状的论点 [2]，将农业与第 10 章中的驯化代价联系起来。Hazel 建立了多性状选择指数 [60]。对于标记辅助选择，Bernardo 指出，已定位 QTL 的成功应用远少于报告的关联，且复杂性状的 QTL 效应估计往往不一致 [65]。Meuwissen、Hayes 和 Goddard 提出了全基因组标记预测，在模拟中取得了 0.73（BLUP）和 0.85（贝叶斯）的准确度，而最大最小二乘效应仅为 0.32 [61]。Heffner、Sorrells 和 Jannink 概述了作物基因组选择 [62]，综述报告了玉米中切实的遗传进展，同时也指出了基因型与环境互作及非加性效应带来的挑战 [63, 64]。

### 31.6.2 葡萄性状的遗传力与遗传相关

葡萄（*Vitis vinifera* L.）是具有较长童期的多年生植物 [72, 74]。在一个 279 个品种的群体（法国 Vassal）中，Nicolas 等发现连锁不平衡在 9–458 kb 范围内达到 0.2，当广义遗传力 >0.7 时，对解释 >10% 方差的位点具有检测效能 [72]。在 127 个性状和 63k 个 SNP 中，Flutre 等检测到 489 个可靠 QTL，且 50% 变量的预测准确度 >0.42 [68]。

对于花青素，Fournier-Level 等在 Syrah × Grenache 中定位了一个解释高达 62% 变异的 QTL，并在 141 个品种中发现三个 *VvMybA* 基因的五个多态性解释了 84% 的变异 [71]。Duchêne 等在 120 个 Riesling × Gewurztraminer 后代中检测到六个物候 QTL（萌芽、开花、转色），其中 *VvFT* 和一个类 *CONSTANS* 基因位于开花 QTL 处 [70]。Costantini 等在 163 个鲜食葡萄 F1 后代中定位了成熟期、果粒大小和种子 QTL，并注意到无核性与果实大小之间存在负相关 [73]。跨群体预测十个杂交组合（15 个性状）的平均预测能力为 0.6（杂交组合均值）和 0.26（组合内）[67]。在 64 个杂交种中，*V. vinifera* 祖先成分比例跨度为 11%–76% [69]；将基因组选择与多倍体化相结合的方案也已被提出 [74]。

## 31.7 用公开数据检验

### 31.7.1 数据

检验数量遗传学预测需要匹配的表型、适合度组分和亲缘关系（系谱或标记）[3, 4, 53]。UK Biobank 为约 500,000 名个体提供了公开的全基因组基因型和表型数据 [111]。在列出具体名称之前，仍须查明公开的系谱或同质园数据集 [需补引: 用于估计 G 矩阵和选择梯度的公开系谱或同质园数据集]。

### 31.7.2 工具

使用系谱或基因组亲缘关系的动物模型可估计 G 和方差组分 [44, 51, 53, 98]；在索艾羊中，37,037 个 SNP 给出的遗传力与系谱结果相符，且标准误更低 [53]。相关软件包括 `MCMCglmm` [103]、`lme4` [105]、`sommer` [106]、`BGLR` [107]、`rrBLUP` [108]、`GCTA` [104] 以及 LD Score 回归 [109]。

### 31.7.3 分析

选择梯度（β、γ）采用 Lande–Arnold 回归计算，并将二次系数乘以 2 [4, 39]。G 矩阵在贝叶斯框架下通过随机斜率法（random skewers）、共同子空间分析和四阶协方差张量进行比较 [28]，避免使用点估计 BLUP 进行趋势检验 [43]。基因组多基因选择检验利用全基因组关联研究（GWAS）汇总统计量、重测序、古 DNA 或同质园数据——包括过度离散检验 [82]、单例密度分数 [85]、古代时间序列 [86]、亲缘关系矩阵检验 [87] 和溯祖树 [89]——并控制群体分层 [83, 84, 109]（第 8、9、30 章）。

### 31.7.4 什么结果会推翻这一框架

如果在准确测量 G、β 和环境效应的情况下，观测到的单代变化系统性地偏离 Gβ，那么多元育种家方程（Δz̄ = Gβ）就会失效 [3, 4]。Price 方程作为恒等式无法被证伪；只有当非零的 E(wΔz)/w̄ 被忽略时，它才会被误用 [5, 6]。

## 31.8 近年新发现（2015–2026）

### 31.8.1 基因组预测与多基因分数：SNP 尺度上的数量遗传学

全基因组关联研究（GWAS）和基因组预测已将数量遗传学推向数百万单核苷酸多态性（SNP）的尺度 [76]。Wray 等指出，家畜基因组估计育种值与人类多基因风险评分（PRS）共享相同的数量遗传学概念，主要区别在于家畜较小的有效群体大小和较大的家系导致了更长的连锁不平衡和更高的亲缘关系，而人类样本通常为无亲缘关系个体 [75]。Yang 等使用 GREML-LDMS 对 44,126 名无亲缘关系个体的 ∼1700 万个填补变异进行分析，估计填补变异解释了人类身高表型方差的 56%（s.e. = 2.3%）和体重指数（BMI）的 27%（s.e. = 2.5%），认为缺失遗传力很小 [77]。

Yengo 等分析了 540 万不同祖先成分的个体，在 7,209 个不重叠基因组区段（约占基因组的 21%）中鉴定出 12,111 个与身高独立相关的 SNP，解释了几乎所有基于常见 SNP 的遗传力 [78]。在样本外检验中，这 12,111 个 SNP 在欧洲祖先成分群体中解释了 40% 的方差（HapMap 3 SNP 为 45%），但在其他祖先成分中尽管效应大小相似，却仅解释了 10–20%（14–24%）[78]。Martin 等表明，由于以欧洲为中心的 GWAS 偏差，当前的 PRS 在欧洲祖先成分个体中的准确度高出数倍，存在加剧临床健康不平等的风险 [79]。在 UK Biobank 内（245 个性状，九个祖先成分组），Privé 等表明预测准确度在欧洲祖先成分内部即已下降，并在全球范围内随遗传距离增加而降低 [80]。

### 31.8.2 对多基因性状选择的基因组估计

2014 年，Berg 和 Coop 提出了将 GWAS 效应大小与跨群体等位基因频率相结合的群体遗传学检验，以检测多基因适应 [82]。随后的研究报告了人类身高的近期选择，包括在 230 名古代西欧亚人群（公元前 6500–300 年）中发现的两次选择事件 [86]，以及在超过 3,000 个基因组中使用单例密度分数检测到的跨越 ∼100 代（2,000–3,000 年）的变化 [85]。然而，当 Sohail 等和 Berg 等在更为同质的 UK Biobank 而非 GIANT 荟萃分析中重复欧洲身高分析时，先前的信号大幅减弱或消失，表明使用次显著 SNP 的多基因分数对未校正的群体分层高度敏感 [83, 84]。

Edge 和 Coop 开发了溯祖树方法来重建历史多基因分数轨迹 [89]，而 Josephs 等提出了结合玉米基因组数据和同质园性状的条件亲缘关系矩阵检验 [87]。Yair 和 Coop 从理论上表明，围绕共同最适值的稳定化选择会消耗共享 GWAS 位点上的方差，降低可移植性，并且多基因分数可能大幅高估群体间的遗传差异 [88]。在 28 个 UK Biobank 性状（N = 126,752）中，Zeng 等在 23 个性状中检测到显著的选择信号，与负选择一致，平均 6% 的 SNP 具有非零效应并解释了 22% 的方差 [90]。*D. simulans* 的实验进化以及 Barghi、Hermisson 和 Schlötterer 的适应性结构框架强调，位点间的异质性和重复间的非平行性是多基因适应的标志 [57, 59]。

### 31.8.3 上位性及其在性状方差中的份额

2008 年，Hill、Goddard 和 Visscher 根据实证数据和理论得出结论：即使基因之间存在互作，加性方差通常也占总遗传方差的一半以上，甚至常接近 100% [19]。在 6,715 名无亲缘关系欧裔美国人的 79 个性状中，Zhu 等发现平均显性方差为 0.03，而加性方差为 0.15，且在 11,965 名个体中未复现出显著的显性方差 [95]。在 254,679 名无亲缘关系 UK Biobank 个体（110 万个 SNP）的 70 个性状中，Hivert 等发现平均加性方差为 0.208，显性方差可忽略不计（0.001），平均加性–加性上位方差为 0.055，但由于抽样方差较大而与零无显著差异，认为需要数百万无亲缘关系个体才能精确估计上位性 [92]。

相反，Huang 和 Mackay 表明，遗传效应的其他参数化方式可以捕获大部分遗传方差，认为方差组分无法推断底层的遗传结构 [93]。在一个大型酵母杂交群体中，Forsberg 等鉴定出赋能互作网络（capacitating interaction networks），其中个体的加性方差强烈依赖于互作等位基因的频率，且纳入互作常能改善表型建模 [94]。另外，对 25,465 名无亲缘关系欧洲祖先成分个体的全基因组测序得出，身高的遗传力估计为 0.68（s.e. = 0.10），BMI 为 0.30（s.e. = 0.10），提示低 LD 区域的稀有变异是缺失遗传力的一个主要来源 [81]；而 394,783 份 UK Biobank 外显子组显示，在 22 个性状中，稀有编码变异负荷平均仅解释了 1.3%（s.e. = 0.03%）的方差 [96]。

## 31.9 常见错误

- 将 Price 方程视为动力学预测定律，而不是需要传递模型的单代恒等式 [5, 6]。
- 将选择差（s）与选择梯度（β）混淆，或从相关变化中推断直接选择 [4]。
- 假设 G 长期保持恒定，或认为高单性状遗传力在存在相反遗传协方差的情况下仍能保证快速进化 [3, 4, 27]。
- 在未考虑遗漏性状或环境协方差的情况下，将育种家方程应用于野外观察性研究 [40, 42]。
- 在性状间比较狭义遗传力来衡量可进化性，而不是使用经均值标准化的加性遗传方差 [12, 14]。
- 计算 γ 时未将二次回归系数乘以 2 [39]，或在未考虑不确定性和漂变的情况下用点估计 BLUP 检验进化趋势 [43]。

## 31.10 未解决的问题

### 31.10.1 G 是否能在长时间尺度上被预测地进化？

G 在数百至数千代内有多稳定，以及宏观进化分化在多大程度上反映遗传约束而非适应性景观的移动，目前仍未解决 [3, 23]。截至 2008 年，尚无解析理论将 G 的稳定性与选择、群体大小、迁移和遗传结构联系起来 [23]。实证结果相互矛盾：白领姬鹟的 G 矩阵在 25 年内发生了不可预测的变化 [27]，而突变变异和现存变异预测了果蝇科翅 4000 万年的分化 [30]，脊椎动物体型数据则显示出有界的短期波动 [31]。可进化性本身是受选择塑造的还是副产物，目前也仍悬而未决 [97]。解决这一问题需要将长期的比较 G 估计与已知的选择历史相结合 [23, 28]。

### 31.10.2 稀有变异和上位性对选择响应有多大贡献？

尽管在异交群体中加性方差主导了估计的遗传方差 [19, 92]，但稀有变异和上位性对多代选择响应的贡献仍不确定。低 LD 区域的稀有变异被提示为缺失遗传力的一个主要来源 [81]，但稀有编码变异负荷平均仅解释了 1.3% 的方差 [96]。人类 GWAS 中的统计上位方差即使在 254,679 名个体中也与零无法区分 [92]，而酵母杂交群体表明互作等位基因频率会改变个体的加性效应 [94]，模式生物综述也认为上位性创造了隐藏变异 [91]。解决这一问题需要在数百万个体或重复杂交中进行多代基因组追踪 [92, 94]。

### 31.10.3 选择响应在多世代之后还能预测吗？

短期进化可以根据选择和遗传加以预测，如达尔文地雀所示 [48]。在更长的时间尺度上，环境波动会改变选择 [48]，G 矩阵发生不可预测的变化 [27]，且许多野生群体持续处于停滞状态 [32]。即使在恒定环境中，大肠杆菌（*Escherichia coli*）的适合度增长在上位性和克隆干扰下经过 50,000 代仍无趋平的迹象 [58]。此外，植物中的体细胞突变可能传递给配子，但其速率、选择效应和命运仍知之甚少 [110]，因此克隆繁殖、体细胞变异和长寿命如何改变 Price 方程中的选择项和传递项仍悬而未决 [5] [需补引: 克隆繁殖或多年生植物中 G 矩阵或选择响应的估计]。确定可预测性的时间边界需要追踪表型、环境和基因组的重复长期研究 [48, 57]。

### 31.10.4 野外的选择梯度能否与具体基因对应起来？

在野生群体中将环境协方差和遗漏性状与直接选择梯度分离开来仍然很困难 [4, 42]。野外 GWAS 能在自然界中鉴定与性状相关的区域，但面临空间和时间群体结构的挑战 [101]。Rockman 认为，可发现的大效应数量性状核苷酸可能无法代表通常驱动进化的小效应多基因 [99]，Barrett 和 Hoekstra 也警告在未于基因组背景下检验适合度后果之前不要将位点标记为适应性的 [100]。尽管从头发生的 *Agouti* 突变驱动了鹿鼠毛色的快速适应 [102]，但大多数适应性性状是多基因的 [57]。弥合这一差距需要将野外基因组数量遗传学 [98] 与单个等位基因的实验适合度检验 [100] 结合起来。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 31.6](../figures/external/P_alfred_russel_wallace_bhl.jpg)

**图 31.6.** 阿尔弗雷德·拉塞尔·华莱士（Alfred Russel Wallace），与达尔文同时提出自然选择学说。 出自 Wallace 书信与回忆录，Biodiversity Heritage Library。来源：Wikimedia Commons。许可：公有领域。

![图 31.7](../figures/external/wang2026_fig2_pgs_portability.png)

**图 31.7.** 多基因评分跨群体可移植性随与 GWAS 样本遗传距离的变化，按身高、体重和白细胞计数分别显示。 原样转载自 Wang JY, Lin N, Zietz M 等 (2026) Three open questions in polygenic score portability. *Nature Communications* 17:942, Fig. 2. https://doi.org/10.1038/s41467-026-68565-3。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Darwin C, Wallace AR (1858) On the tendency of species to form varieties; and on the perpetuation of varieties and species by natural means of selection. *Journal of the Proceedings of the Linnean Society of London. Zoology* 3:45-62. https://doi.org/10.1111/j.1096-3642.1858.tb02500.x

[2] Darwin C (1859) *On the Origin of Species by Means of Natural Selection*. John Murray, London. https://doi.org/10.5962/bhl.title.68064

[3] Lande R (1979) Quantitative Genetic Analysis of Multivariate Evolution, Applied to Brain: Body Size Allometry. *Evolution* 33:402-416. https://doi.org/10.2307/2407630

[4] Lande R, Arnold SJ (1983) The Measurement of Selection on Correlated Characters. *Evolution* 37:1210-1226. https://doi.org/10.2307/2408842

[5] Price GR (1970) Selection and Covariance. *Nature* 227:520-521. https://doi.org/10.1038/227520a0

[6] Price GR (1972) Fisher's ‘fundamental theorem’ made clear. *Annals of Human Genetics* 36:129-140. https://doi.org/10.1111/j.1469-1809.1972.tb00764.x

[7] Fisher RA (1918) XV.—The Correlation between Relatives on the Supposition of Mendelian Inheritance. *Transactions of the Royal Society of Edinburgh* 52:399-433. https://doi.org/10.1017/s0080456800012163

[8] Frank SA (1995) George Price’s contributions to evolutionary genetics. *Journal of Theoretical Biology* 175:373-388. https://doi.org/10.1006/jtbi.1995.0148

[9] Ewens WJ (1989) An interpretation and proof of the fundamental theorem of natural selection. *Theoretical Population Biology* 36:167-180. https://doi.org/10.1016/0040-5809(89)90028-2

[10] Frank SA (2012) Natural selection. III. Selection versus transmission and the levels of selection. *Journal of Evolutionary Biology* 25:227-243. https://doi.org/10.1111/j.1420-9101.2011.02431.x

[11] Queller DC (2017) Fundamental Theorems of Evolution. *The American Naturalist* 189:345-353. https://doi.org/10.1086/690937

[12] Houle D (1992) Comparing evolvability and variability of quantitative traits. *Genetics* 130:195-204. https://doi.org/10.1093/genetics/130.1.195

[13] Hansen TF, Houle D (2008) Measuring and comparing evolvability and constraint in multivariate characters. *Journal of Evolutionary Biology* 21:1201-1219. https://doi.org/10.1111/j.1420-9101.2008.01573.x

[14] Hansen TF, Pélabon C, Houle D (2011) Heritability is not Evolvability. *Evolutionary Biology* 38:258-277. https://doi.org/10.1007/s11692-011-9127-6

[15] Hill WG, Kirkpatrick M (2010) What Animal Breeding Has Taught Us about Evolution. *Annual Review of Ecology, Evolution, and Systematics* 41:1-19. https://doi.org/10.1146/annurev-ecolsys-102209-144728

[16] Hill WG (2014) Applications of Population Genetics to Animal Breeding, from Wright, Fisher and Lush to Genomic Prediction. *Genetics* 196:1-16. https://doi.org/10.1534/genetics.112.147850

[17] Lande R (1975) The maintenance of genetic variability by mutation in a polygenic character with linked loci. *Genetical Research* 26:221-235. https://doi.org/10.1017/s0016672300016037

[18] Turelli M (1984) Heritable genetic variation via mutation-selection balance: Lerch's zeta meets the abdominal bristle. *Theoretical Population Biology* 25:138-193. https://doi.org/10.1016/0040-5809(84)90017-0

[19] Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008

[20] Visscher PM, Hill WG, Wray NR (2008) Heritability in the genomics era — concepts and misconceptions. *Nature Reviews Genetics* 9:255-266. https://doi.org/10.1038/nrg2322

[21] Barton NH, Etheridge AM, Véber A (2017) The infinitesimal model: Definition, derivation, and implications. *Theoretical Population Biology* 118:50-73. https://doi.org/10.1016/j.tpb.2017.06.001

[22] Schluter D (1996) Adaptive Radiation Along Genetic Lines of Least Resistance. *Evolution* 50:1766. https://doi.org/10.2307/2410734

[23] Arnold SJ, Bürger R, Hohenlohe PA, et al. (2008) Understanding the evolution and stability of the G-matrix. *Evolution* 62:2451-2461. https://doi.org/10.1111/j.1558-5646.2008.00472.x

[24] Roff D (2000) The evolution of the G matrix: selection or drift? *Heredity* 84:135-142. https://doi.org/10.1046/j.1365-2540.2000.00695.x

[25] Walsh B, Blows MW (2009) Abundant Genetic Variation + Strong Selection = Multivariate Genetic Constraints: A Geometric View of Adaptation. *Annual Review of Ecology, Evolution, and Systematics* 40:41-59. https://doi.org/10.1146/annurev.ecolsys.110308.120232

[26] Agrawal AF, Stinchcombe JR (2009) How much do genetic covariances alter the rate of adaptation? *Proceedings of the Royal Society B: Biological Sciences* 276:1183-1191. https://doi.org/10.1098/rspb.2008.1671

[27] Björklund M, Husby A, Gustafsson L (2013) Rapid and unpredictable changes of the G‐matrix in a natural bird population over 25 years. *Journal of Evolutionary Biology* 26:1-13. https://doi.org/10.1111/jeb.12044

[28] Aguirre JD, Hine E, McGuigan K, et al. (2014) Comparing G: multivariate analysis of genetic variation in multiple populations. *Heredity* 112:21-29. https://doi.org/10.1038/hdy.2013.12

[29] Bolstad GH, Hansen TF, Pélabon C, et al. (2014) Genetic constraints predict evolutionary divergence in Dalechampia blossoms. *Philosophical Transactions of the Royal Society B: Biological Sciences* 369:20130255. https://doi.org/10.1098/rstb.2013.0255

[30] Houle D, Bolstad GH, van der Linde K, et al. (2017) Mutation predicts 40 million years of fly wing evolution. *Nature* 548:447-450. https://doi.org/10.1038/nature23473

[31] Uyeda JC, Hansen TF, Arnold SJ, et al. (2011) The million-year wait for macroevolutionary bursts. *Proceedings of the National Academy of Sciences* 108:15908-15913. https://doi.org/10.1073/pnas.1014503108

[32] Merilä J, Sheldon BC, Kruuk LEB (2001) Explaining stasis: microevolutionary studies in natural populations. *Genetica* 112-113:199-222. https://doi.org/10.1023/a:1013391806317

[33] Kingsolver JG, Hoekstra HE, Hoekstra JM, et al. (2001) The Strength of Phenotypic Selection in Natural Populations. *The American Naturalist* 157:245-261. https://doi.org/10.1086/319193

[34] Hoekstra HE, Hoekstra JM, Berrigan D, et al. (2001) Strength and tempo of directional selection in the wild. *Proceedings of the National Academy of Sciences* 98:9157-9160. https://doi.org/10.1073/pnas.161281098

[35] Siepielski AM, DiBattista JD, Carlson SM (2009) It’s about time: the temporal dynamics of phenotypic selection in the wild. *Ecology Letters* 12:1261-1276. https://doi.org/10.1111/j.1461-0248.2009.01381.x

[36] Siepielski AM, Gotanda KM, Morrissey MB, et al. (2013) The spatial patterns of directional phenotypic selection. *Ecology Letters* 16:1382-1392. https://doi.org/10.1111/ele.12174

[37] Morrissey MB, Hadfield JD (2012) Directional selection in temporally replicated studies is remarkably consistent. *Evolution* 66:435-442. https://doi.org/10.1111/j.1558-5646.2011.01444.x

[38] Kingsolver JG, Diamond SE (2011) Phenotypic Selection in Natural Populations: What Limits Directional Selection? *The American Naturalist* 177:346-357. https://doi.org/10.1086/658341

[39] Stinchcombe JR, Agrawal AF, Hohenlohe PA, et al. (2008) Estimating nonlinear selection gradients using quadratic regression coefficients: double or nothing? *Evolution* 62:2435-2440. https://doi.org/10.1111/j.1558-5646.2008.00449.x

[40] Rausher MD (1992) The Measurement of Selection on Quantitative Traits: Biases Due to Environmental Covariances between Traits and Fitness. *Evolution* 46:616. https://doi.org/10.2307/2409632

[41] Morrissey MB (2014) Selection and evolution of causally covarying traits. *Evolution* 68:1748-1761. https://doi.org/10.1111/evo.12385

[42] Morrissey MB, Kruuk LEB, Wilson AJ (2010) The danger of applying the breeder's equation in observational studies of natural populations. *Journal of Evolutionary Biology* 23:2277-2288. https://doi.org/10.1111/j.1420-9101.2010.02084.x

[43] Hadfield JD, Wilson AJ, Garant D, et al. (2010) The Misuse of BLUP in Ecology and Evolution. *The American Naturalist* 175:116-125. https://doi.org/10.1086/648604

[44] Kruuk LEB (2004) Estimating genetic parameters in natural populations using the ‘animal model’. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 359:873-890. https://doi.org/10.1098/rstb.2003.1437

[45] Kruuk LEB, Slate J, Wilson AJ (2008) New Answers for Old Questions: The Evolutionary Quantitative Genetics of Wild Animal Populations. *Annual Review of Ecology, Evolution, and Systematics* 39:525-548. https://doi.org/10.1146/annurev.ecolsys.39.110707.173542

[46] Clutton-Brock T, Sheldon BC (2010) Individuals and populations: the role of long-term, individual-based studies of animals in ecology and evolutionary biology. *Trends in Ecology & Evolution* 25:562-573. https://doi.org/10.1016/j.tree.2010.08.002

[47] Kruuk LEB, Clutton-Brock TH, Slate J, et al. (2000) Heritability of fitness in a wild mammal population. *Proceedings of the National Academy of Sciences* 97:698-703. https://doi.org/10.1073/pnas.97.2.698

[48] Grant PR, Grant BR (2002) Unpredictable Evolution in a 30-Year Study of Darwin's Finches. *Science* 296:707-711. https://doi.org/10.1126/science.1070315

[49] Ozgul A, Tuljapurkar S, Benton TG, et al. (2009) The Dynamics of Phenotypic Change and the Shrinking Sheep of St. Kilda. *Science* 325:464-467. https://doi.org/10.1126/science.1173668

[50] Wilson AJ, Pemberton JM, Pilkington JG, et al. (2006) Environmental Coupling of Selection and Heritability Limits Evolution. *PLoS Biology* 4:e216. https://doi.org/10.1371/journal.pbio.0040216

[51] Wilson AJ, Réale D, Clements MN, et al. (2010) An ecologist’s guide to the animal model. *Journal of Animal Ecology* 79:13-26. https://doi.org/10.1111/j.1365-2656.2009.01639.x

[52] Bonnet T, Morrissey MB, de Villemereuil P, et al. (2022) Genetic variance in fitness indicates rapid contemporary adaptive evolution in wild animals. *Science* 376:1012-1016. https://doi.org/10.1126/science.abk0853

[53] Bérénos C, Ellis PA, Pilkington JG, et al. (2014) Estimating quantitative genetic parameters in wild populations: a comparison of pedigree and genomic approaches. *Molecular Ecology* 23:3434-3451. https://doi.org/10.1111/mec.12827

[54] Moose SP, Dudley JW, Rocheford TR (2004) Maize selection passes the century mark: a unique resource for 21st century genomics. *Trends in Plant Science* 9:358-364. https://doi.org/10.1016/j.tplants.2004.05.005

[55] Weber KE (1990) Increased selection response in larger populations. I. Selection for wing-tip height in Drosophila melanogaster at three population sizes. *Genetics* 125:579-584. https://doi.org/10.1093/genetics/125.3.579

[56] Burke MK, Dunham JP, Shahrestani P, et al. (2010) Genome-wide analysis of a long-term evolution experiment with Drosophila. *Nature* 467:587-590. https://doi.org/10.1038/nature09352

[57] Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128

[58] Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357

[59] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z

[60] Hazel LN (1943) The genetic basis for constructing selection indexes. *Genetics* 28:476-490. https://doi.org/10.1093/genetics/28.6.476

[61] Meuwissen THE, Hayes BJ, Goddard ME (2001) Prediction of Total Genetic Value Using Genome-Wide Dense Marker Maps. *Genetics* 157:1819-1829. https://doi.org/10.1093/genetics/157.4.1819

[62] Heffner EL, Sorrells ME, Jannink J (2009) Genomic Selection for Crop Improvement. *Crop Science* 49:1-12. https://doi.org/10.2135/cropsci2008.08.0512

[63] Crossa J, Pérez-Rodríguez P, Cuevas J, et al. (2017) Genomic Selection in Plant Breeding: Methods, Models, and Perspectives. *Trends in Plant Science* 22:961-975. https://doi.org/10.1016/j.tplants.2017.08.011

[64] Voss-Fels KP, Cooper M, Hayes BJ (2019) Accelerating crop genetic gains with genomic selection. *Theoretical and Applied Genetics* 132:669-686. https://doi.org/10.1007/s00122-018-3270-8

[65] Bernardo R (2008) Molecular Markers and Selection for Complex Traits in Plants: Learning from the Last 20 Years. *Crop Science* 48:1649-1664. https://doi.org/10.2135/cropsci2008.03.0131

[66] Georges M, Charlier C, Hayes B (2019) Harnessing genomic information for livestock improvement. *Nature Reviews Genetics* 20:135-156. https://doi.org/10.1038/s41576-018-0082-2

[67] Brault C, Segura V, This P, et al. (2022) Across-population genomic prediction in grapevine opens up promising prospects for breeding. *Horticulture Research* 9:uhac041. https://doi.org/10.1093/hr/uhac041

[68] Flutre T, Le Cunff L, Fodor A, et al. (2022) A genome-wide association and prediction study in grapevine deciphers the genetic architecture of multiple traits and identifies genes under many new QTLs. *G3 Genes|Genomes|Genetics* 12:jkac103. https://doi.org/10.1093/g3journal/jkac103

[69] Migicovsky Z, Sawler J, Money D, et al. (2016) Genomic ancestry estimation quantifies use of wild species in grape breeding. *BMC Genomics* 17:478. https://doi.org/10.1186/s12864-016-2834-8

[70] Duchêne E, Butterlin G, Dumas V, et al. (2012) Towards the adaptation of grapevine varieties to climate change: QTLs and candidate genes for developmental stages. *Theoretical and Applied Genetics* 124:623-635. https://doi.org/10.1007/s00122-011-1734-1

[71] Fournier-Level A, Le Cunff L, Gomez C, et al. (2009) Quantitative Genetic Bases of Anthocyanin Variation in Grape (Vitis vinifera L. ssp. sativa) Berry: A Quantitative Trait Locus to Quantitative Trait Nucleotide Integrated Study. *Genetics* 183:1127-1139. https://doi.org/10.1534/genetics.109.103929

[72] Nicolas SD, Péros JP, Lacombe T, et al. (2016) Genetic diversity, linkage disequilibrium and power of a large grapevine (Vitis vinifera L) diversity panel newly designed for association studies. *BMC Plant Biology* 16:74. https://doi.org/10.1186/s12870-016-0754-z

[73] Costantini L, Battilana J, Lamaj F, et al. (2008) Berry and phenology-related traits in grapevine (Vitis vinifera L.): From Quantitative Trait Loci to underlying genes. *BMC Plant Biology* 8:38. https://doi.org/10.1186/1471-2229-8-38

[74] Bharati R, Sen MK, Severová L, et al. (2023) Polyploidization and genomic selection integration for grapevine breeding: a perspective. *Frontiers in Plant Science* 14:1248978. https://doi.org/10.3389/fpls.2023.1248978

[75] Wray NR, Kemper KE, Hayes BJ, et al. (2019) Complex Trait Prediction from Genome Data: Contrasting EBV in Livestock to PRS in Humans. *Genetics* 211:1131-1141. https://doi.org/10.1534/genetics.119.301859

[76] Visscher PM, Wray NR, Zhang Q, et al. (2017) 10 Years of GWAS Discovery: Biology, Function, and Translation. *The American Journal of Human Genetics* 101:5-22. https://doi.org/10.1016/j.ajhg.2017.06.005

[77] The LifeLines Cohort Study, Yang J, Bakshi A, et al. (2015) Genetic variance estimation with imputed variants finds negligible missing heritability for human height and body mass index. *Nature Genetics* 47:1114-1120. https://doi.org/10.1038/ng.3390

[78] Yengo L, Vedantam S, Marouli E, et al. (2022) A saturated map of common genetic variants associated with human height. *Nature* 610:704-712. https://doi.org/10.1038/s41586-022-05275-y

[79] Martin AR, Kanai M, Kamatani Y, et al. (2019) Clinical use of current polygenic risk scores may exacerbate health disparities. *Nature Genetics* 51:584-591. https://doi.org/10.1038/s41588-019-0379-x

[80] Privé F, Aschard H, Carmi S, et al. (2022) Portability of 245 polygenic scores when derived from the UK Biobank and applied to 9 ancestry groups from the same cohort. *The American Journal of Human Genetics* 109:12-23. https://doi.org/10.1016/j.ajhg.2021.11.008

[81] Wainschtein P, Jain D, Zheng Z, et al. (2022) Assessing the contribution of rare variants to complex trait heritability from whole-genome sequence data. *Nature Genetics* 54:263-273. https://doi.org/10.1038/s41588-021-00997-7

[82] Berg JJ, Coop G (2014) A Population Genetic Signal of Polygenic Adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412

[83] Sohail M, Maier RM, Ganna A, et al. (2019) Polygenic adaptation on height is overestimated due to uncorrected stratification in genome-wide association studies. *eLife* 8:e39702. https://doi.org/10.7554/elife.39702

[84] Berg JJ, Harpak A, Sinnott-Armstrong N, et al. (2019) Reduced signal for polygenic adaptation of height in UK Biobank. *eLife* 8:e39725. https://doi.org/10.7554/elife.39725

[85] Field Y, Boyle EA, Telis N, et al. (2016) Detection of human adaptation during the past 2000 years. *Science* 354:760-764. https://doi.org/10.1126/science.aag0776

[86] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152

[87] Josephs EB, Berg JJ, Ross-Ibarra J, et al. (2019) Detecting Adaptive Differentiation in Structured Populations with Genomic Data and Common Gardens. *Genetics* 211:989-1004. https://doi.org/10.1534/genetics.118.301786

[88] Yair S, Coop G (2022) Population differentiation of polygenic score predictions under stabilizing selection. *Philosophical Transactions of the Royal Society B* 377:20200416. https://doi.org/10.1098/rstb.2020.0416

[89] Edge MD, Coop G (2019) Reconstructing the History of Polygenic Scores Using Coalescent Trees. *Genetics* 211:235-262. https://doi.org/10.1534/genetics.118.301687

[90] Zeng J, de Vlaming R, Wu Y, et al. (2018) Signatures of negative selection in the genetic architecture of human complex traits. *Nature Genetics* 50:746-753. https://doi.org/10.1038/s41588-018-0101-4

[91] Mackay TFC (2014) Epistasis and quantitative traits: using model organisms to study gene–gene interactions. *Nature Reviews Genetics* 15:22-33. https://doi.org/10.1038/nrg3627

[92] Hivert V, Sidorenko J, Rohart F, et al. (2021) Estimation of non-additive genetic variance in human complex traits from a large sample of unrelated individuals. *The American Journal of Human Genetics* 108:786-798. https://doi.org/10.1016/j.ajhg.2021.02.014

[93] Huang W, Mackay TFC (2016) The Genetic Architecture of Quantitative Traits Cannot Be Inferred from Variance Component Analysis. *PLOS Genetics* 12:e1006421. https://doi.org/10.1371/journal.pgen.1006421

[94] Forsberg SKG, Bloom JS, Sadhu MJ, et al. (2017) Accounting for genetic interactions improves modeling of individual quantitative trait phenotypes in yeast. *Nature Genetics* 49:497-503. https://doi.org/10.1038/ng.3800

[95] Zhu Z, Bakshi A, Vinkhuyzen AAE, et al. (2015) Dominance Genetic Variation Contributes Little to the Missing Heritability for Human Complex Traits. *The American Journal of Human Genetics* 96:377-385. https://doi.org/10.1016/j.ajhg.2015.01.001

[96] Weiner DJ, Nadig A, Jagadeesh KA, et al. (2023) Polygenic architecture of rare coding variation across 394,783 exomes. *Nature* 614:492-499. https://doi.org/10.1038/s41586-022-05684-z

[97] Pigliucci M (2008) Is evolvability evolvable? *Nature Reviews Genetics* 9:75-82. https://doi.org/10.1038/nrg2278

[98] Gienapp P, Fior S, Guillaume F, et al. (2017) Genomic Quantitative Genetics to Study Evolution in the Wild. *Trends in Ecology & Evolution* 32:897-908. https://doi.org/10.1016/j.tree.2017.09.004

[99] Rockman MV (2012) The QTN program and the alleles that matter for evolution: all that's gold does not glitter. *Evolution* 66:1-17. https://doi.org/10.1111/j.1558-5646.2011.01486.x

[100] Barrett RDH, Hoekstra HE (2011) Molecular spandrels: tests of adaptation at the genetic level. *Nature Reviews Genetics* 12:767-780. https://doi.org/10.1038/nrg3015

[101] Santure AW, Garant D (2018) Wild GWAS—association mapping in natural populations. *Molecular Ecology Resources* 18:729-738. https://doi.org/10.1111/1755-0998.12901

[102] Linnen CR, Kingsley EP, Jensen JD, et al. (2009) On the Origin and Spread of an Adaptive Allele in Deer Mice. *Science* 325:1095-1098. https://doi.org/10.1126/science.1175826

[103] Hadfield JD (2010) MCMC Methods for Multi-Response Generalized Linear Mixed Models: The MCMCglmm R Package. *Journal of Statistical Software* 33. https://doi.org/10.18637/jss.v033.i02

[104] Yang J, Lee SH, Goddard ME, et al. (2011) GCTA: A Tool for Genome-wide Complex Trait Analysis. *The American Journal of Human Genetics* 88:76-82. https://doi.org/10.1016/j.ajhg.2010.11.011

[105] Bates D, Mächler M, Bolker B, et al. (2015) Fitting Linear Mixed-Effects Models Using lme4. *Journal of Statistical Software* 67. https://doi.org/10.18637/jss.v067.i01

[106] Covarrubias-Pazaran G (2016) Genome-Assisted Prediction of Quantitative Traits Using the R Package sommer. *PLOS ONE* 11:e0156744. https://doi.org/10.1371/journal.pone.0156744

[107] Pérez P, de los Campos G (2014) Genome-Wide Regression and Prediction with the BGLR Statistical Package. *Genetics* 198:483-495. https://doi.org/10.1534/genetics.114.164442

[108] Endelman JB (2011) Ridge Regression and Other Kernels for Genomic Selection with R Package rrBLUP. *The Plant Genome* 4:250-255. https://doi.org/10.3835/plantgenome2011.08.0024

[109] Schizophrenia Working Group of the Psychiatric Genomics Consortium, Bulik-Sullivan BK, Loh PR, et al. (2015) LD Score regression distinguishes confounding from polygenicity in genome-wide association studies. *Nature Genetics* 47:291-295. https://doi.org/10.1038/ng.3211

[110] Schoen DJ, Schultz ST (2019) Somatic Mutation and Evolution in Plants. *Annual Review of Ecology, Evolution, and Systematics* 50:49-73. https://doi.org/10.1146/annurev-ecolsys-110218-024955

[111] Bycroft C, Freeman C, Petkova D, et al. (2018) The UK Biobank resource with deep phenotyping and genomic data. *Nature* 562:203-209. https://doi.org/10.1038/s41586-018-0579-z
