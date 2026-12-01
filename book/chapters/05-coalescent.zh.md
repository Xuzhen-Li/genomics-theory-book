# 第 5 章 溯祖理论

**地位：已验证（数学框架）。** 溯祖是标准繁殖模型在大群体下的极限，它对随机交配、大小恒定群体中性变异的预测可以直接推导出来。大多数模拟和群体历史推断都建立在它之上。尚未解决的是真实物种多大程度上满足它的假设：群体结构、连锁选择、后代数偏斜和无性繁殖都会改变谱系，而在设定错误的模型下推断出的历史可能既精确又错误。

本仓库相关条目：[coalescent](../../theories/coalescent/THEORY.md)、[infinite-sites-watterson](../../theories/infinite-sites-watterson/THEORY.md)、[tajima-1983-nucleon-genealogy](../../theories/tajima-1983-nucleon-genealogy/THEORY.md)、[ewens-sampling-formula](../../theories/ewens-sampling-formula/THEORY.md)、[tajima-d](../../theories/tajima-d/THEORY.md)、[stepping-stone-model](../../theories/stepping-stone-model/THEORY.md)。

## 5.1 内容与历史

### 5.1.1 理论的陈述

溯祖把群体遗传学倒过来看。它不追踪等位基因频率向前的变化，而是追踪 n 个基因拷贝样本的祖先，直到它们汇合到一个共同祖先。在 2N 个基因拷贝的群体中，每对谱系（lineage）每代合并（溯祖）的概率约为 1/(2N)，因此有 k 条谱系时，到下一次合并的等待时间近似服从速率为 k(k−1)/2 的指数分布（时间单位为 2N 代）。然后把突变放到树的枝上。

多态数据反映了一段独特、不可重复的演化历史，而溯祖为分析遗传多态性提供了一个统一的统计框架 [8]。在扩散时间尺度上，谱系（genealogy）过程和血统线过程简化并统一了经典的选择中性模型，包括多等位基因单基因座 Wright–Fisher 模型、无限位点模型和无限等位基因模型 [28]。放到所得谱系上的突变可以划分为外枝突变和内枝突变，二者的统计性质对选择中性的依赖方式不同，为检验某一基因座上的突变是否中性提供了基础 [30]。

### 5.1.2 历史与关键论文

更早的抽样理论提出了问题。Ewens 推导了选择中性位点等位基因计数的抽样分布，并用它检验中性 [1]。Watterson 得到了在有反复突变、无重组的群体中样本分离位点数的分布 [2]。Kingman 在 1982 年把溯祖定义为一个随机过程 [3]，后来回顾了这些想法在 1974–1982 年间如何形成 [4]。1983 年，Hudson 研究了带交换的无限位点模型，推导了有重组时分离位点数的方差 [5]；Tajima 建立了在突变与漂变下抽样 DNA 序列之间预期关系的理论，包括序列间核苷酸差异数 [6]。1984 年，Tavaré 综述了谱系过程和血统线过程，阐明了谱系马尔可夫链和扩散时间尺度近似在经典中性模型中的核心作用 [28]。Tajima 随后比较了分离位点数和两两差异这两种变异估计，构建了中性突变假说的检验 [7]。1993 年，Fu 和 Li 将突变划分为谱系的外枝和内枝两类，并根据它们与 θ 估计值之间的关系推导了中性统计检验 [30]。1994 年，Griffiths 和 Tavaré 建立了群体大小确定性变化下的溯祖抽样理论，给出了无限等位基因、无限位点和有限位点模型的递推式与蒙特卡洛近似，并以一个北美印第安部落的线粒体控制区数据为例加以说明 [29]。Rosenberg 和 Nordborg 把溯祖概括为分析多态数据的统一统计框架 [8]。

## 5.2 预测

### 5.2.1 树的形状

n = 10 时，到最近共同祖先的期望时间为 2(1 − 1/n) = 1.8 个 2N 代单位，其中一半以上花在等待最后两条谱系合并上（图 5.2a）。

### 5.2.2 变异量

在无限位点模型下，分离位点数的期望为 θ 乘以 i = 1 到 n − 1 的 1/i 之和，两两差异的期望为 θ [2, 6]。Tajima 的理论表明，平均核苷酸差异数和核子多样性的估计值具有较大的随机方差，因此增大样本量并不能显著降低该方差 [6]。

### 5.2.3 位点频率谱

含 i 个衍生拷贝的位点数期望与 1/i 成正比（图 5.2b）。群体扩张增加单例；下降或结构增加中频变异；Tajima’s D 概括了这种差异 [7]。在选择中性下，无论样本量大小，外枝突变数的期望均等于 θ = 4Ne·μ，而且这一数目在选择作用下很可能偏离期望，而内枝突变受影响较小 [30]。

### 5.2.4 重组

沿染色体，谱系在重组断点处改变，因此一个基因组带有许多相关的局部树 [5]。这是序贯马尔可夫近似的基础 [9]。通过禁止没有重叠祖先材料的谱系之间发生合并，该近似沿序列产生了一个马尔可夫过程，其性质与完整的带重组的溯祖非常相似 [9]。

### 5.2.5 群体历史留下痕迹

时间 t 处的溯祖速率与当时群体大小成反比，因此一个基因组中溯祖时间的分布带有过去群体大小的信息 [10]。

## 5.3 支持证据

### 5.3.1 它是极限定理

溯祖是推导出来的，不是拟合出来的：N 很大时，Wright–Fisher 及相关模型的谱系收敛于它 [3, 4]。它对分离位点数、两两差异和等位基因计数的预测也由正向理论独立得到 [1, 2, 6]。

### 5.3.2 模拟

Hudson 的 ms 程序在无限位点 Wright–Fisher 中性模型下生成样本，可包含重组、基因转换、迁移和群体大小变化，成为检验统计量的参照 [11]。Kelleher 等使对数百万样本的精确溯祖模拟变得可行，并提出了沿基因组存储相关树的紧凑格式 [12]。基于简洁树序列数据结构和 tskit 库，msprime 1.0 实现了祖先与突变模拟，其速度和内存效率通常比专门的替代工具高出许多倍 [34]。

### 5.3.3 从全基因组推断

PSMC 用单个二倍体基因组推断了约一万到一百万年前的人类群体大小 [10]。MSMC 利用多个基因组之间的第一次溯祖，延伸到更近的时间并估计群体分离，发现非洲以外祖先与约鲁巴祖先的分离早在 5 万年前之前就已开始 [13]。SMC++ 可分析数百个未定相基因组 [14]。一篇 2021 年的综述指出，下一代测序将可用于重建群体历史的数据从 2000 年代的数千至数十万个 SNP 扩展到了 2020 年代的数千个完整基因组 [69]。

### 5.3.4 大规模谱系

现在可以为全基因组推断树序列：tsinfer 能处理的序列数比早期精确方法多四个数量级 [15]，Relate 可为超过 10,000 条序列估计谱系、枝长和突变年龄 [16]。这些方法都以溯祖为基础，并能恢复模拟的历史，这是有力的内部检验。

### 5.3.5 非模式物种中的应用

Beichman 等概述了非模式生物中基于溯祖的群体历史推断 [17]，Mather 等给出了 SMC 方法的实用指南 [18]。

## 5.4 反面证据与难点

### 5.4.1 结构模仿群体大小变化

Mazet 等表明，仅群体结构就能产生群体大小变化的信号；在随机交配模型下分析 n 岛模型数据，推断出的瓶颈可能精确却没有意义 [19]。Chikhi 等用逆瞬时溯祖速率（IICR）推广了这一点：同一个大小恒定的结构群体，两条基因取自哪里不同，表观历史就不同（图 5.1）[20]。利用单个二倍体个体，最大似然和模型选择可以区分瞬时群体大小变化与对称岛模型 [66]，而非平稳结构溯祖允许在基因流和 deme 大小变化的情况下计算 IICR [67]。

### 5.4.2 后代数偏斜

当少数个体贡献了下一代的大部分时，谱系由另一种带多重合并的极限过程描述。Eldon 和 Wakeley 找到五种可能的极限过程，只有一种对应常规模型，其余对多样性的预测差别很大 [21]。在数学上，Pitman 构造了具有多重碰撞的 Λ-溯祖 [31]，Möhle 和 Sagitov 对单倍体可交换群体模型的溯祖生成元进行了分类，允许同时发生多重合并 [32]。

### 5.4.3 连锁选择

背景选择和偏向性基因转换合起来影响多达 95% 的人类变异；同义位点和非转录区也受影响，用它们推断群体历史可能产生严重偏差 [22]。连锁选择见第 8 章。模拟也表明，连锁选择性清除会使群体历史参数估计产生偏差，往往很严重，并可能导致错误的模型选择 [64]，而未能考虑背景选择会实质性地误导近似贝叶斯群体历史推断 [65]。

### 5.4.4 近似

完整的带重组的溯祖很难用于似然推断；SMC 用更简单的模型代替它，其准确性需要检验 [9]。定相切换错误会严重扭曲从已定相基因组推断的历史 [14]。

### 5.4.5 解读

SMC 曲线容易被过度解读；时间轴和大小轴取决于突变率和世代时间，形状取决于样本选择 [18]。

## 5.5 地位与理由

### 5.5.1 地位标签及其理由

**作为数学框架已验证。** 溯祖是其出发模型的精确推论，其中性预测得到模拟以及独立统计量之间一致性的确认 [3, 11, 12]。把它用于某个具体物种是另一回事：只要存在结构、连锁选择、偏斜繁殖或无性繁殖，在标准模型下推断的历史都应作为假说而非结论 [19, 20, 21, 22]。

### 5.5.2 什么结果会改变判断

由于溯祖是从明确的繁殖模型推导出来的极限定理，任何经验数据集都无法证伪其数学本身 [3, 4]。真正会改变这一框架的应用方式——或者把某一具体物种的群体历史推断从被接受变为有争议——的，是表明标准假设在该系统中不成立的证据。表明群体结构可以解释观测到的 IICR 轨迹 [19, 20, 67]，表明背景选择、偏向性基因转换或连锁选择性清除扭曲了用于推断的位点 [22, 64, 65]，或者表明高繁殖力偏斜繁殖（sweepstakes reproduction）用多重合并过程（如 Durrett–Schweinsberg 溯祖）拟合得比 Kingman 溯祖更好 [21, 58]，都需要用具有生物学相关性的基线模型来取代标准中性基线 [63]。

## 5.6 植物、作物与葡萄

### 5.6.1 自交与结构

拟南芥（*Arabidopsis thaliana*）1001 基因组计划第一阶段测序了来自不同生境的 80 个株系 [23]；强烈的结构和自交意味着独立谱系的有效数量少于采样植株数。随后对 1,135 个自然自交系绘制的图谱识别出了主要位于伊比利亚半岛的孑遗群体，它们与一支从未知冰期避难所向北纬扩散的谱系发生了混合 [70]。

### 5.6.2 驯化历史

在玉米中，驯化瓶颈降低了纯化选择的效率，而年轻等位基因显示更强的纯化选择，因为现今群体非常大；近期的群体变化可能产生与仅基于长期 Ne 的预期相矛盾的效应 [24]。对 31 份玉米农家种和 4 个野生大刍草个体（*Zea mays* ssp. *parviglumis*）的高深度重测序进一步揭示，漫长的驯化瓶颈和连续奠基者效应导致了有效群体大小的下降，同时高原地区来自 *Zea mays* ssp. *mexicana* 的基因渗入可能降低了有害等位基因的流行率 [71]。

### 5.6.3 葡萄

Zhou 等推断葡萄在驯化前经历了长期的群体下降，并提出这反映了低强度的栽培 [25]。Liang 等在 472 份葡萄属（*Vitis*）材料中推断栽培葡萄近期有效群体大小先扩张后收缩，环黑海地区品种有独特的历史 [26]。Dong 等把两次同时发生的驯化定在约 11,000 年前的西亚和高加索 [27]。相比之下，一项对 204 个 *Vitis vinifera* 基因组的分析支持西亚的单一驯化事件，随后发生了来自欧洲野生群体的广泛基因渗入 [72]，因此这两项分析在驯化事件次数上存在分歧。所有这些历史都依赖突变率和世代时间（第 6 章），而葡萄样本有结构且部分为克隆，因此 SMC 曲线中的下降和扩张应先与结构模型对照，再解读为群体大小变化 [19, 20]。

### 5.6.4 无性繁殖

一个克隆增加了许多不经减数分裂的有丝分裂世代。溯祖计数的是有性世代；体细胞世代增加突变但没有重组，因此一个繁殖了几百年的品种并不等于群体谱系中多出一代。在植物中，体细胞突变很常见，可能会积累并传递给配子，这取决于植物体内的选择、从合子到配子之间的细胞分裂次数以及茎尖分生组织结构 [62]。

## 5.7 用公开数据检验

### 5.7.1 数据

带群体标签的公开重测序数据，例如 1001 基因组数据 [23] 或已发表的葡萄群体数据 [26, 27]。

### 5.7.2 工具

模拟用 msprime 和 ms [11, 12]；群体大小历史用 PSMC、MSMC 和 SMC++ [10, 13, 14]；谱系用 tsinfer 和 Relate [15, 16]。

### 5.7.3 分析

分析分四步进行：(1) 在远离基因的推测中性区域计算位点频率谱、Watterson θ、π（见[附录 B](appendix-b-methods-distances-gene-flow-frequency-spectrum.zh.md)，B.3.1 节）和 Tajima’s D。(2) 对来自不同亚群的若干个体运行 SMC 方法。(3) 模拟推断出的历史以及一个大小恒定的结构模型，检查二者能否都重现观察到的 SFS 和 IICR [20]。(4) 报告所用突变率和世代时间。在检验适应性假说之前，建议先定义一个刻画非适应性过程的、具有生物学相关性的基线模型 [63]。脚本 [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py) 模拟溯祖树和频率谱（图 5.2）。

### 5.7.4 什么结果会推翻这一框架

数据不能证伪数学本身；数据能显示的是某个物种偏离了它的假设，例如没有任何单群体历史能拟合的频率谱。

## 5.8 近年新发现（2015–2026）

### 5.8.1 树序列和祖先重组图，含生物样本库规模的推断

2024 年和 2025 年的综述描述了重建与模拟祖先重组图（ARG）的最新进展 [38] 以及 ARG 在群体遗传学中的应用 [39]。Ralph 等利用简洁树序列编码定义了序列统计量与谱系树之间的一般对偶性，按位点、枝或节点计算统计量的速度比优化的矩阵方法快数个数量级且内存占用更低 [40]。Wohns 等提出了非参数方法来推断现代与古代人类的统一谱系，利用古样本约束和定年亲缘关系，并提出了一种祖先地理位置的非参数估计量 [33]。

为了扩展到生物样本库基因分型芯片规模，Zhang 等开发了 ARG-Needle，并为 337,464 名 UK Biobank 个体推断了全基因组谱系 [35]。在七个复杂性状上，基于谱系的关联分析比使用约 65,000 条测序单倍型进行基因型填充（N = 64）检测到了更多罕见和超罕见信号（N = 134，频率范围 0.0007–0.1%），而且在 138,039 个外显子组测序样本中，这些关联标记了潜在的测序变异（平均 r = 0.72），且功能丧失变异富集了 4.8 倍 [35]。

在中性溯祖模拟下评测两两溯祖时间时，Brandt 等发现，每个基因座上推断的溯祖时间在 ARGweaver 中最准确，在 Relate 中也常常比 tsinfer+tsdate 更准确；这三种方法都倾向于高估较小的溯祖时间并低估较大的溯祖时间，而且 ARGweaver 的后验比 Relate 更接近预期后验，但以可扩展性的大幅下降为代价 [37]。为了在中等规模下处理不确定性，Deng 等提出了 SINGER，将数百个全基因组序列的后验 ARG 抽样速度提高了两个数量级，并提升了对模型误设的稳健性 [36]。

### 5.8.2 面向群体遗传推断的深度学习，含群体历史推断

2018 年、2023 年和 2024 年的综述将监督机器学习——特别是深度学习——描述为群体遗传推断的一种途径 [41, 47, 48]。Flagel 等将 DNA 序列比对表示为图像，并应用卷积神经网络（CNN）来推断群体历史事件、重组图谱和近期适应，发现即使在不存在似然方法的情况下，CNN 的准确性也经常达到或超过现有方法 [44]。

具体到群体历史方面，Sanchez 等设计了置换不变人工神经网络，直接以单个群体的 SNP 为输入来推断过去的有效群体大小历史，无需手工构造汇总统计量 [42]。他们的方法与基于手工特征的近似贝叶斯计算（ABC）方法表现相当，与 ABC 结合时性能得到提升，并被用于重建牛品种的有效群体大小历史 [42]。Wang 等提出了 pg-gan，一种学习生成逼真合成数据的生成对抗网络，能够在模拟的隔离伴迁移模型中恢复参数，并重现 1000 基因组计划人类数据的特征 [43]。深度学习也已直接与 ARG 结合：Hejase 等基于长短期记忆循环神经网络构建了 SIA，用于推断选择系数、等位基因频率轨迹和选择起始时间，重现了 LCT 位点的选择，并在欧洲（CEU）样本的 MC1R 和 ABCC11 位点检测到了新信号 [46]。

Adrion 等创建了社区维护的已发表群体遗传模拟模型库 stdpopsim，并给出了用它系统比较群体历史推断方法的示例 [45]。一篇 2023 年的综述指出，深度学习在经验数据集上的应用大多重复了模式生物中群体历史重建和自然选择信号的既有发现 [47]；该综述和一篇 2024 年的综述都讨论了可解释性与稳健性，而 2024 年的综述还讨论了效率，将其列为有待进一步研究的领域 [47, 48]。

### 5.8.3 古基因组作为带时间戳的样本，用于群体历史与选择推断

古 DNA 使祖先群体中的等位基因频率得以直接测定 [53]，并将谱系锚定在直接观测到的历史遗传变异上 [51]。2015 年，Mathieson 等分析了 230 名年代在公元前 6500 年至公元前 300 年之间的欧亚西部个体，表明安纳托利亚新石器时代农民是欧洲最早农民的来源，识别出至少两个外部来源对萨马拉草原的混合，并在与饮食、色素沉着、免疫相关的位点以及与身高相关的两次事件中检测到了选择 [49]。Skoglund 和 Mathieson 在 2018 年的综述中指出，史前人类基因组细化了走出非洲扩张以及非洲、欧洲和大洋洲农业扩张的时间与结构，但对亚洲和非洲仍有大量未知 [50]。

Schiffels 等对剑桥附近从铁器时代晚期到盎格鲁-撒克逊中期的 10 名个体进行了测序，通过与数百个现代样本比较共享罕见变异，估计当代英格兰东部人群平均有 38% 的祖源来自盎格鲁-撒克逊迁徙；他们还提出了 rarecoal，用于从罕见变异推断群体历史和精细尺度祖源 [52]。Speidel 等提出了 Colate，无需定相或填充即可从低覆盖度古基因组推断溯祖速率，同时提出了面向深度测序古基因组的 Relate 扩展版 [51]。将其应用于 278 个现代样本和 430 个古样本（平均覆盖度 >0.5×），该方法识别出早期农民与欧洲狩猎采集者之间的定向基因流，并将升高的 TCC/TTC 突变率信号定位到晚冰期（约 10,000–15,000 年前），在新石器时代农民中最强 [51]。对于等位基因频率时间序列，Schraiber 等开发了一种贝叶斯路径增广方法，并在马毛色数据中发现，忽略群体历史会显著偏倚选择推断 [53]。Dehasque 等指出，古基因组数据可能受到死后损伤、片段化、低覆盖度和通常较小样本量的影响 [54]。

## 5.9 常见错误

- 把 PSMC 曲线读作普查群体大小，或在样本来自结构物种时把它读作单一群体的大小。
- 用基因区或低重组区推断群体历史而不考虑连锁选择。
- 不同研究使用不同的突变率或世代时间，然后直接比较年代。
- 把负的 Tajima’s D 当作扩张的证明；选择和抽样也会产生它。
- 在拟合群体历史模型时忽略背景选择或连锁选择性清除，这会使参数估计和群体历史模型选择产生偏差 [64, 65]。
- 在未考虑非平衡群体历史的情况下推断繁殖偏斜，这会严重偏倚所推断的溯祖模型 [57]。

## 5.10 未解决的问题

### 5.10.1 作物群体历史中表观的瓶颈有多少反映的是结构和选择而非群体大小？

仅群体结构就能产生在随机交配模型下类似瓶颈的 IICR 轨迹 [19, 20]，而连锁选择性清除、背景选择和偏向性基因转换会严重偏倚群体历史参数估计和模型选择 [22, 64, 65]。在驯化玉米中，驯化瓶颈导致纯化选择效率下降 [24]，而来自野生大刍草（*Zea mays* ssp. *mexicana*）的基因渗入可能降低了有害等位基因的流行率 [71]。新框架——包括非平稳结构溯祖和分段平稳 n 岛 IICR 拟合——现在允许显式建模连通性和 deme 大小的变化 [67, 68]。解决这一问题需要对作物及其野生近缘种的重测序数据集联合拟合结构溯祖模型和连锁选择基线 [63, 67] [需补引: empirical studies applying non-stationary structured coalescent or joint structure-selection inference directly to crop domestication bottlenecks]。

### 5.10.2 对高繁殖力、繁殖偏斜的物种（包括许多树木和海洋生物），哪种溯祖模型合适？

当少数个体产生下一代的很大一部分时，谱系收敛于多重合并溯祖（如 Λ-溯祖和 Ξ-溯祖）而非 Kingman 溯祖 [21, 31, 32, 59]。一项 2023 年的研究指出，高繁殖力生物是否通过偏斜繁殖（sweepstakes）进行繁殖，以及如果确实如此，中性和选择性偏斜繁殖各自的相对作用如何，仍有待确定 [58]。对单个物种的研究报道了不同的结果：太平洋牡蛎数据提示存在罕见事件，其中约 8% 的群体被单个个体的后代所取代 [21]；日本沙丁鱼数据表明繁殖方差很大且近期扩张迹象很少 [57]；大西洋鳕鱼基因组数据用 Durrett–Schweinsberg 选择性偏斜繁殖溯祖比用 Kingman 或 Xi-Beta 模型解释得更好 [58]。解决这一问题需要在多样的海洋生物和林木之间开展全基因组比较，明确检验中性和选择性多重合并模型 [58, 59] [需补引: empirical multiple-merger coalescent tests in forest trees]。

### 5.10.3 克隆作物的体细胞世代应如何加入谱系？

体细胞突变在植物中很常见，可能会积累并传递给配子，受植物体内选择、分隔合子与配子的细胞分裂次数以及茎尖分生组织结构和分枝的影响 [62]。然而，体细胞突变的总速率、植物体内的选择效应分布以及生殖系免受体细胞突变影响的程度仍知之甚少 [62]。在栽培葡萄中，基因组数据显示杂合状态下的有害突变比野生祖先更多，部分原因是无性繁殖庇护了隐性等位基因 [25]。解决这一问题需要对跨细胞谱系和整株植物的体细胞突变率与适合度效应进行经验估计——包括冠层内突变溯祖研究——并将体细胞突变纳入植物演化遗传学的理论模型 [62]。

### 5.10.4 多重合并谱系在常规推断中应如何处理？

群体扩张和多重合并都会产生过量的单例，未能考虑群体历史会严重偏倚所推断的多重合并模型 [55, 57]。尽管时间变换 Λ-溯祖已被构造为具有任意时间变换的 Cannings 模型的极限 [56]，但一篇 2014 年的综述指出，大多数统计检验是在 Kingman 溯祖下开发的 [59]。已有若干方法被提出：当分离位点足够多时，使用归一化位点频率谱的近似似然、最小距离统计量和 ABC 可以区分指数或代数增长与多重合并溯祖 [55]，而时间非齐次 psi-溯祖下的近似似然框架可以从全基因组数据联合估计溯祖和增长参数 [57]。解决这一问题需要可扩展的推断工具，能够在全基因组范围内联合估计多重合并参数、群体历史和选择 [57, 58] [需补引: general-purpose ARG or tree-sequence inference tools supporting multiple-merger coalescents]。

### 5.10.5 如何为克隆和部分自交生物构建谱系？

部分自交可以通过重新标度参数纳入中性祖先重组图，预测比随机交配下更广泛的连锁不平衡 [60]。相比之下，在具有兼性有性生殖的二倍体生物中，除简单情形外所知甚少；当有性生殖罕见时，基因转换成为降低个体内多样性的重要力量，并可能减弱或完全逆转罕见有性生殖的预期基因组特征 [61]。解析两样本溯祖时间和多样本溯祖算法现在可以容纳兼性有性生殖、基因转换、自交、群体细分以及有性生殖速率的异质性 [61]。解决这一问题需要能够联合纳入部分自交、兼性有性生殖、基因转换和体细胞突变的谱系重建方法 [60, 61, 62] [需补引: ARG inference methods explicitly incorporating facultative sex and gene conversion]。

## 图

![图 5.1](../figures/ch05/published/chikhi2018_fig1.jpg)

**图 5.1.** 大小恒定的一维和二维踏脚石模型的推断群体大小变化（IICR）。a 和 b 中两条基因取自同一个 deme；c 和 d 中取自不同 deme。a、c：一维模型；b、d：二维模型。各图同时给出可比的 n 岛模型（模拟与理论 IICR）作对照。原样转载自 Chikhi L, Rodríguez W, Grusea S, et al. (2018) The IICR (inverse instantaneous coalescence rate) as a summary of genomic diversity: insights into demographic inference and model choice. *Heredity* 120:13–24, Figure 1. https://doi.org/10.1038/s41437-017-0005-6。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 5.2](../figures/ch05/fig05_2_coalescent_times_sfs_sim.png)

**图 5.2.** (a) 20,000 棵模拟溯祖树中 n = 10 时到最近共同祖先的时间；虚线为期望值 2(1 − 1/n)。(b) 按衍生等位基因计数划分的分离位点比例：恒定大小，对比最近 0.5 个 2N 代单位内群体大十倍；点为与 1/i 成正比的中性期望。模拟；由 [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py) 生成。

![图 5.3](../figures/ch05/fig05_3_coalescent_assumptions_schematic.png)

**图 5.3.** 标准溯祖的假设，以及每一项不成立时看到的现象。示意图；由 [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py) 生成。

## 参考文献

1. Ewens WJ (1972) The sampling theory of selectively neutral alleles. *Theoretical Population Biology* 3:87-112. https://doi.org/10.1016/0040-5809(72)90035-4
2. Watterson GA (1975) On the number of segregating sites in genetical models without recombination. *Theoretical Population Biology* 7:256-276. https://doi.org/10.1016/0040-5809(75)90020-9
3. Kingman JFC (1982) The coalescent. *Stochastic Processes and their Applications* 13:235-248. https://doi.org/10.1016/0304-4149(82)90011-4
4. Kingman JFC (2000) Origins of the Coalescent: 1974-1982. *Genetics* 156:1461-1463. https://doi.org/10.1093/genetics/156.4.1461
5. Hudson RR (1983) Properties of a neutral allele model with intragenic recombination. *Theoretical Population Biology* 23:183-201. https://doi.org/10.1016/0040-5809(83)90013-8
6. Tajima F (1983) Evolutionary relationship of DNA sequences in finite populations. *Genetics* 105:437-460. https://doi.org/10.1093/genetics/105.2.437
7. Tajima F (1989) Statistical method for testing the neutral mutation hypothesis by DNA polymorphism. *Genetics* 123:585-595. https://doi.org/10.1093/genetics/123.3.585
8. Rosenberg NA, Nordborg M (2002) Genealogical trees, coalescent theory and the analysis of genetic polymorphisms. *Nature Reviews Genetics* 3:380-390. https://doi.org/10.1038/nrg795
9. McVean GAT, Cardin NJ (2005) Approximating the coalescent with recombination. *Philosophical Transactions of the Royal Society B: Biological Sciences* 360:1387-1393. https://doi.org/10.1098/rstb.2005.1673
10. Li H, Durbin R (2011) Inference of human population history from individual whole-genome sequences. *Nature* 475:493-496. https://doi.org/10.1038/nature10231
11. Hudson RR (2002) Generating samples under a Wright–Fisher neutral model of genetic variation. *Bioinformatics* 18:337-338. https://doi.org/10.1093/bioinformatics/18.2.337
12. Kelleher J, Etheridge AM, McVean G (2016) Efficient Coalescent Simulation and Genealogical Analysis for Large Sample Sizes. *PLOS Computational Biology* 12:e1004842. https://doi.org/10.1371/journal.pcbi.1004842
13. Schiffels S, Durbin R (2014) Inferring human population size and separation history from multiple genome sequences. *Nature Genetics* 46:919-925. https://doi.org/10.1038/ng.3015
14. Terhorst J, Kamm JA, Song YS (2017) Robust and scalable inference of population history from hundreds of unphased whole genomes. *Nature Genetics* 49:303-309. https://doi.org/10.1038/ng.3748
15. Kelleher J, Wong Y, Wohns AW, et al. (2019) Inferring whole-genome histories in large population datasets. *Nature Genetics* 51:1330-1338. https://doi.org/10.1038/s41588-019-0483-y
16. Speidel L, Forest M, Shi S, et al. (2019) A method for genome-wide genealogy estimation for thousands of samples. *Nature Genetics* 51:1321-1329. https://doi.org/10.1038/s41588-019-0484-x
17. Beichman AC, Huerta-Sanchez E, Lohmueller KE (2018) Using Genomic Data to Infer Historic Population Dynamics of Nonmodel Organisms. *Annual Review of Ecology, Evolution, and Systematics* 49:433-456. https://doi.org/10.1146/annurev-ecolsys-110617-062431
18. Mather N, Traves SM, Ho SYW (2020) A practical introduction to sequentially Markovian coalescent methods for estimating demographic history from genomic data. *Ecology and Evolution* 10:579-589. https://doi.org/10.1002/ece3.5888
19. Mazet O, Rodríguez W, Grusea S, et al. (2016) On the importance of being structured: instantaneous coalescence rates and human evolution—lessons for ancestral population size inference? *Heredity* 116:362-371. https://doi.org/10.1038/hdy.2015.104
20. Chikhi L, Rodríguez W, Grusea S, et al. (2018) The IICR (inverse instantaneous coalescence rate) as a summary of genomic diversity: insights into demographic inference and model choice. *Heredity* 120:13-24. https://doi.org/10.1038/s41437-017-0005-6
21. Eldon B, Wakeley J (2006) Coalescent Processes When the Distribution of Offspring Number Among Individuals Is Highly Skewed. *Genetics* 172:2621-2633. https://doi.org/10.1534/genetics.105.052175
22. Pouyet F, Aeschbacher S, Thiéry A, et al. (2018) Background selection and biased gene conversion affect more than 95% of the human genome and bias demographic inferences. *eLife* 7:e36317. https://doi.org/10.7554/eLife.36317
23. Cao J, Schneeberger K, Ossowski S, et al. (2011) Whole-genome sequencing of multiple Arabidopsis thaliana populations. *Nature Genetics* 43:956-963. https://doi.org/10.1038/ng.911
24. Beissinger TM, Wang L, Crosby K, et al. (2016) Recent demography drives changes in linked selection across the maize genome. *Nature Plants* 2:16084. https://doi.org/10.1038/nplants.2016.84
25. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
26. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
27. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
28. Tavaré S (1984) Line-of-descent and genealogical processes, and their applications in population genetics models. *Theoretical Population Biology* 26:119-164. https://doi.org/10.1016/0040-5809(84)90027-3
29. Griffiths RC, Tavare S (1994) Sampling theory for neutral alleles in a varying environment. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 344:403-410. https://doi.org/10.1098/rstb.1994.0079
30. Fu YX, Li WH (1993) Statistical tests of neutrality of mutations. *Genetics* 133:693-709. https://doi.org/10.1093/genetics/133.3.693
31. Pitman J (1999) Coalescents With Multiple Collisions. *The Annals of Probability* 27:1870-1902. https://doi.org/10.1214/aop/1022874819
32. Möhle M, Sagitov S (2001) A Classification of Coalescent Processes for Haploid Exchangeable Population Models. *The Annals of Probability* 29:1547-1562. https://doi.org/10.1214/aop/1015345761
33. Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375:eabi8264. https://doi.org/10.1126/science.abi8264
34. Baumdicker F, Bisschop G, Goldstein D, et al. (2022) Efficient ancestry and mutation simulation with msprime 1.0. *Genetics* 220:iyab229. https://doi.org/10.1093/genetics/iyab229
35. Zhang BC, Biddanda A, Gunnarsson ÁF, et al. (2023) Biobank-scale inference of ancestral recombination graphs enables genealogical analysis of complex traits. *Nature Genetics* 55:768-776. https://doi.org/10.1038/s41588-023-01379-x
36. Deng Y, Nielsen R, Song YS (2025) Robust and accurate Bayesian inference of genome-wide genealogies for hundreds of genomes. *Nature Genetics* 57:2124-2135. https://doi.org/10.1038/s41588-025-02317-9
37. Y. C. Brandt D, Wei X, Deng Y, et al. (2022) Evaluation of methods for estimating coalescence times using ancestral recombination graphs. *Genetics* 221:iyac044. https://doi.org/10.1093/genetics/iyac044
38. Lewanski AL, Grundler MC, Bradburd GS (2024) The era of the ARG: An introduction to ancestral recombination graphs and their significance in empirical evolutionary genomics. *PLOS Genetics* 20:e1011110. https://doi.org/10.1371/journal.pgen.1011110
39. Nielsen R, Vaughn AH, Deng Y (2025) Inference and applications of ancestral recombination graphs. *Nature Reviews Genetics* 26:47-58. https://doi.org/10.1038/s41576-024-00772-4
40. Ralph P, Thornton K, Kelleher J (2020) Efficiently Summarizing Relationships in Large Samples: A General Duality Between Statistics of Genealogies and Genomes. *Genetics* 215:779-797. https://doi.org/10.1534/genetics.120.303253
41. Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
42. Sanchez T, Cury J, Charpiat G, et al. (2021) Deep learning for population size history inference: Design, comparison and combination with approximate Bayesian computation. *Molecular Ecology Resources* 21:2645-2660. https://doi.org/10.1111/1755-0998.13224
43. Wang Z, Wang J, Kourakos M, et al. (2021) Automatic inference of demographic parameters using generative adversarial networks. *Molecular Ecology Resources* 21:2689-2705. https://doi.org/10.1111/1755-0998.13386
44. Flagel L, Brandvain Y, Schrider DR (2019) The Unreasonable Effectiveness of Convolutional Neural Networks in Population Genetic Inference. *Molecular Biology and Evolution* 36:220-238. https://doi.org/10.1093/molbev/msy224
45. Adrion JR, Cole CB, Dukler N, et al. (2020) A community-maintained standard library of population genetic models. *eLife* 9:e54967. https://doi.org/10.7554/elife.54967
46. Hejase HA, Mo Z, Campagna L, et al. (2022) A Deep-Learning Approach for Inference of Selective Sweeps from the Ancestral Recombination Graph. *Molecular Biology and Evolution* 39:msab332. https://doi.org/10.1093/molbev/msab332
47. Korfmann K, Gaggiotti OE, Fumagalli M (2023) Deep Learning in Population Genetics. *Genome Biology and Evolution* 15:evad008. https://doi.org/10.1093/gbe/evad008
48. Huang X, Rymbekova A, Dolgova O, et al. (2024) Harnessing deep learning for population genetic inference. *Nature Reviews Genetics* 25:61-78. https://doi.org/10.1038/s41576-023-00636-3
49. Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
50. Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
51. Speidel L, Cassidy L, Davies RW, et al. (2021) Inferring Population Histories for Ancient Genomes Using Genome-Wide Genealogies. *Molecular Biology and Evolution* 38:3497-3511. https://doi.org/10.1093/molbev/msab174
52. Schiffels S, Haak W, Paajanen P, et al. (2016) Iron Age and Anglo-Saxon genomes from East England reveal British migration history. *Nature Communications* 7:10408. https://doi.org/10.1038/ncomms10408
53. Schraiber JG, Evans SN, Slatkin M (2016) Bayesian Inference of Natural Selection from Allele Frequency Time Series. *Genetics* 203:493-511. https://doi.org/10.1534/genetics.116.187278
54. Dehasque M, Ávila-Arcos MC, Díez-del-Molino D, et al. (2020) Inference of natural selection from ancient DNA. *Evolution Letters* 4:94-108. https://doi.org/10.1002/evl3.165
55. Eldon B, Birkner M, Blath J, et al. (2015) Can the Site-Frequency Spectrum Distinguish Exponential Population Growth from Multiple-Merger Coalescents? *Genetics* 199:841-856. https://doi.org/10.1534/genetics.114.173807
56. Freund F (2020) Cannings models, population size changes and multiple-merger coalescents. *Journal of Mathematical Biology* 80:1497-1521. https://doi.org/10.1007/s00285-020-01470-5
57. Matuszewski S, Hildebrandt ME, Achaz G, et al. (2018) Coalescent Processes with Skewed Offspring Distributions and Nonequilibrium Demography. *Genetics* 208:323-338. https://doi.org/10.1534/genetics.117.300499
58. Árnason E, Koskela J, Halldórsdóttir K, et al. (2023) Sweepstakes reproductive success via pervasive and recurrent selective sweeps. *eLife* 12:e80781. https://doi.org/10.7554/elife.80781
59. Tellier A, Lemaire C (2014) Coalescence 2.0: a multiple branching of recent theoretical developments and their applications. *Molecular Ecology* 23:2637-2652. https://doi.org/10.1111/mec.12755
60. Nordborg M (2000) Linkage Disequilibrium, Gene Trees and Selfing: An Ancestral Recombination Graph With Partial Self-Fertilization. *Genetics* 154:923-929. https://doi.org/10.1093/genetics/154.2.923
61. Hartfield M, Wright SI, Agrawal AF (2016) Coalescent Times and Patterns of Genetic Diversity in Species with Facultative Sex: Effects of Gene Conversion, Population Structure, and Heterogeneity. *Genetics* 202:297-312. https://doi.org/10.1534/genetics.115.178004
62. Schoen DJ, Schultz ST (2019) Somatic Mutation and Evolution in Plants. *Annual Review of Ecology, Evolution, and Systematics* 50:49-73. https://doi.org/10.1146/annurev-ecolsys-110218-024955
63. Johri P, Aquadro CF, Beaumont M, et al. (2022) Recommendations for improving statistical inference in population genomics. *PLOS Biology* 20:e3001669. https://doi.org/10.1371/journal.pbio.3001669
64. Schrider DR, Shanku AG, Kern AD (2016) Effects of Linked Selective Sweeps on Demographic Inference and Model Selection. *Genetics* 204:1207-1223. https://doi.org/10.1534/genetics.116.190223
65. Ewing GB, Jensen JD (2016) The consequences of not accounting for background selection in demographic inference. *Molecular Ecology* 25:135-141. https://doi.org/10.1111/mec.13390
66. Mazet O, Rodríguez W, Chikhi L (2015) Demographic inference using genetic data from a single individual: Separating population size variation from population structure. *Theoretical Population Biology* 104:46-58. https://doi.org/10.1016/j.tpb.2015.06.003
67. Rodríguez W, Mazet O, Grusea S, et al. (2018) The IICR and the non-stationary structured coalescent: towards demographic inference with arbitrary changes in population structure. *Heredity* 121:663-678. https://doi.org/10.1038/s41437-018-0148-0
68. Arredondo A, Mourato B, Nguyen K, et al. (2021) Inferring number of populations and changes in connectivity under the n-island model. *Heredity* 126:896-912. https://doi.org/10.1038/s41437-021-00426-9
69. Marchi N, Schlichta F, Excoffier L (2021) Demographic inference. *Current Biology* 31:R276-R279. https://doi.org/10.1016/j.cub.2021.01.053
70. Alonso-Blanco C, Andrade J, Becker C, et al. (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063
71. Wang L, Beissinger TM, Lorant A, et al. (2017) The interplay of demography and selection during maize domestication and expansion. *Genome Biology* 18:215. https://doi.org/10.1186/s13059-017-1346-4
72. Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12:7240. https://doi.org/10.1038/s41467-021-27487-y
