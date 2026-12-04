# 第 9 章 硬扫荡与软扫荡

**地位：选择清除的存在已验证；硬扫荡与软扫荡各占多少有争议。** 强正选择会在局部留下多样性降低、频率谱偏斜和长单倍型的足迹；乳糖酶持续性和玉米驯化基因 tb1 等经典例子已由功能研究确认。理论还表明，来自现存变异或反复突变的适应会产生足迹较弱的软扫荡。软扫荡是否主导人类、果蝇或作物的适应仍有争议，因为群体历史和背景选择可以产生同样的模式。

本仓库相关条目：[hitchhiking-sweeps](../../theories/hitchhiking-sweeps/THEORY.md)、[soft-sweep](../../theories/soft-sweep/THEORY.md)、[kaplan-coalescent-hitchhiking](../../theories/kaplan-coalescent-hitchhiking/THEORY.md)、[braverman-hitchhiking-sfs](../../theories/braverman-hitchhiking-sfs/THEORY.md)、[wiehe-stephan-hitchhiking-alpha-v](../../theories/wiehe-stephan-hitchhiking-alpha-v/THEORY.md)、[genetic-draft](../../theories/genetic-draft/THEORY.md)、[fay-wu-h](../../theories/fay-wu-h/THEORY.md)。

## 9.1 内容与历史

### 9.1.1 理论的陈述

群体通过对新突变或预先存在的遗传变异的选择来适应新环境 [44]。在硬扫荡中，单个新突变上升至固定，使连锁中性位点的杂合度随重组距离的函数而降低 [1, 9]。在软扫荡中，来自现存变异、反复突变或迁移的多个拷贝共同参与，留下较弱的足迹 [9, 10, 11]。

### 9.1.2 历史与关键论文

Maynard Smith 和 Haigh 表明，当一个有利替代发生时，连锁中性位点的杂合度会降低，降低程度随与选择位点的重组距离增大而减弱 [1]。Kaplan、Hudson 和 Langley 用溯祖描述了这种搭便车效应，并表明在低交换区，强选择替代可大幅减少多态位点数 [2]。Fay 和 Wu 表明搭便车还会造成高频衍生变异过多，并用统计量 H 来度量 [3]。Kim 和 Stephan，以及后来的 Nielsen 等，把多样性降低和频率谱偏斜的空间模式变成复合似然检验，同时估计选择的位置和强度 [4, 5]。另一类检验寻找围绕某个等位基因的长单倍型：该等位基因频率上升太快，重组来不及把单倍型打断 [6, 7, 8]。

这些模型描述的是硬扫荡。Hermisson 和 Pennings 追问，如果选择作用于群体中已有的等位基因会怎样。他们用扩散理论发现，当选择较弱、或选择系数和突变率都较高时，来自现存变异的适应占优；有多个拷贝共同参与的清除（他们称为软扫荡）足迹更弱 [9]。Pennings 和 Hermisson 随后用溯祖理论表明，选择阶段中的反复突变或迁移在现实突变率下也可使软扫荡的可能性变大 [10]。Przeworski、Coop 和 Wall 表明，对现存变异的选择可能留下较弱的信号，且常常使稀有等位基因减少，这与基因组扫描原本要找的模式不同 [11]。

## 9.2 预测

### 9.2.1 硬扫荡的足迹

硬扫荡会产生以选择位点为中心的多样性降低，附近稀有和高频衍生等位基因过多，以及一条高频长单倍型 [3, 4, 7]。

### 9.2.2 软扫荡的足迹

软扫荡会留下几条高频单倍型，每条都携带适应性等位基因，因此多样性降低较少，单倍型纯合度分散在两条或更多单倍型上（图 9.1）[10, 12]。对于不完全清除和来自现存变异的清除，单倍型统计量 nSL 保留了至少与经典单群体方法相当的检测功效，同时对重组率变异具有稳健性 [49]。

### 9.2.3 何时预期软扫荡

在反复突变下，当群体标度的有利突变率 θ = 4Neu（其中 Ne 为有效群体大小，u 为有利突变率）接近 0.1 时，样本中软扫荡变得常见，θ 大于 1 时占主导（图 9.2a）；如果选择开始前等位基因已经存在，也预期出现软扫荡 [9, 10]。与新突变相比，来自现存变异的适应很可能导致更快的演化、更多小效应等位基因的固定以及更多隐性等位基因的扩散 [44]。

### 9.2.4 扫描的可靠性

经验基因组扫描应会漏掉许多选择目标，当受青睐的等位基因是隐性的、或原本是中性的现存变异时漏得更多 [13]。包括 nSL 在内的单倍型检验仍然对群体历史假设敏感 [49]，因此区分来自现存变异的清除与新发突变的清除，依赖于在显式模型下组合多种统计量 [45]。

## 9.3 支持证据

### 9.3.1 人类个案

长程单倍型检验找到了强的候选清除，包括与皮肤色素和毛囊发育有关的基因，以及同一群体中受选择的同一通路的成对基因 [6, 8]。东非的乳糖酶持续性来自与欧洲不同的突变，位于不同的单倍型背景上，非洲等位基因显示延伸的单倍型纯合度，符合过去约 7,000 年内的一次清除 [14]。Voight 等在尚未固定的等位基因上发现了广泛的近期选择信号 [7]。Peter、Huerta-Sanchez 和 Nielsen 对人类七个强清除使用近似贝叶斯计算（Approximate Bayesian Computation，ABC），推断 ADH1B、LCT 和 EDAR 似乎由新突变引发清除，ASPM 和 PSCA 最可能受现存变异影响，TRPV6 显示出选择信号，而 G6PD 既不符合中性模型也不符合清除模型，大概归因于平衡选择（balancing selection）[45]。Ferrer-Admetlla 等在 HapMap3 约鲁巴人数据上使用 nSL，发现了脂质代谢基因受选择的强证据 [49]。

### 9.3.2 果蝇中的软扫荡

在 D. melanogaster 的杀虫剂抗性位点 Ace 上，多个抗性等位基因在群体内迅速且反复地产生，这意味着有效群体足够大，适应不受突变限制 [15]。Garud 等提出了 H12 和 H2/H1 统计量，发现北美果蝇中排名前 50 的峰更容易由软扫荡而不是硬扫荡产生（图 9.1）[12]。

### 9.3.3 机器学习

S/HIC 及其适用于未定相数据的后继方法 diploS/HIC 把窗口分为硬扫荡、软扫荡、连锁或中性，对群体历史设定错误不敏感 [16, 17]。用于六个人类群体时，S/HIC 提示软扫荡占近期适应的大部分 [18]。

### 9.3.4 理论综述

Stephan，以及 Hermisson 和 Pennings，总结了清除模型如何扩展到群体结构、清除之间的干扰和来自现存变异的适应 [19, 20]。

## 9.4 反面证据与难点

### 9.4.1 人类中硬扫荡可能很少

在 179 个人类基因组中，人类特有氨基酸替代周围的多样性低谷并不比同义替代周围更深，提示在过去约 25 万年里经典清除不是人类适应的主要方式 [21]。Pritchard、Pickrell 和 Coop 认为不留下经典清除信号的多基因适应可能更重要 [22]。

### 9.4.2 软扫荡的结论有争议

Jensen 认为现有的经验和实验证据还不支持适应不受突变限制的模型 [23]。Harris、Sackman 和 Jensen 重新检查了三项报告软扫荡普遍存在的研究，发现在现实群体历史下，这些方法在硬扫荡和中性模型下的假阳性率都非常高 [24]。波动选择也可以在不固定的情况下维持多态性：在一个北美果园中，Bergland 等在 D. melanogaster 中发现了数百个呈季节性振荡（seasonally oscillating）的多态位点，这与平衡选择维持可能有数百万年之久的等位基因相一致 [55]。

### 9.4.3 群体历史

经验离群值扫描会漏掉许多、有时是大部分选择目标；在瓶颈之后、对隐性等位基因以及对现存变异的选择，假发现率更高，因此找到的位点是有偏的子集 [13]。Harris 等发现，在拟合良好的群体历史下，硬扫荡就能解释原先被读作软扫荡的数据 [24]。

### 9.4.4 背景选择

连锁位点上的纯化选择同样降低多样性并使频率谱偏斜，因此清除扫描需要包含它的零模型（第 8 章）[19]。因此，SweepFinder 通常只使用变异位点；Huber 等在模拟中表明，加入不变位点（invariable sites）、外类群固定差异（outgroup fixed differences）以及用于体现背景选择的局部降低的有效群体大小，能够在控制突变率变异（mutation rate variation）的同时提高检测功效和定位精度 [59]。

## 9.5 地位与理由

### 9.5.1 地位标签及其理由

**选择清除已验证；硬扫荡与软扫荡的相对频率有争议。** 个别清除已由功能和表型研究确认 [14, 25]，软扫荡理论也已确立 [9, 10]。关于哪种方式在全基因组上占主导的结论相互冲突 [18, 21, 24]，答案取决于本身就不确定的群体历史模型。

### 9.5.2 什么结果会改变判断

解决硬扫荡与软扫荡相对频率的问题，需要在不依赖脆弱群体历史假设的情况下区分不同的选择模式。分类器需要在现实群体历史模型 [24] 下通过低假阳性率验证，这些模型还应包含突变率变异和背景选择 [59]。来自古 DNA（ancient DNA）[30, 56] 的时间序列（time series）和演化重测序（evolve-and-resequence，E&R）实验 [51] 可以在选择过程中直接追踪等位基因轨迹，不过古代数据集仍受限于死后损伤（postmortem damage）、片段化、低覆盖度以及通常较低的样本量 [56]。在人类和 Drosophila 之外，还需要有功能依据的基准数据 [需补引: cross-taxon empirical benchmarks comparing hard and soft sweep frequencies across plants, animals and microbes]。

## 9.6 植物、作物与葡萄

### 9.6.1 玉米

Wang 等发现，玉米驯化中对 teosinte branched1（tb1）的选择效应只限于该基因的调控区，在蛋白编码区检测不到；高重组率和漫长的驯化期可能限制了这一效应 [26]。Studer、Zhao、Ross-Ibarra 和 Doebley 后来表明，该调控区中的一个 Hopscotch 转座子插入增强了 tb1 的表达，部分解释了玉米更强的顶端优势；该插入比驯化早至少 1 万年，因此选择作用于现存变异 [25]。在全基因组层面，Hufford 等发现了驯化后多样性恢复、可能来自野生近缘种的渐渗，以及驯化期的选择强于改良期的证据 [27]。

### 9.6.2 葡萄

在 472 份 Vitis 材料中，Liang 等发现了与浆果可食性和抗逆性有关的选择清除 [28]。在 345 份野生和栽培葡萄中，Xiao 等用机器学习推断软扫荡是人工选择的主要信号，并发现芳香化合物合成基因富集在既受选择又来自欧洲野生葡萄渐渗的区域 [29]。

### 9.6.3 克隆作物

在克隆繁殖的作物中，一个品种就是一个基因型，所以清除是通过育种者选择亲本在品种之间发生的，而不是在一个群体之内发生。因此跨品种的扫描混合了选择、系谱结构和渐渗，需要包含它们的群体历史零模型 [28, 29]。

## 9.7 用公开数据检验

### 9.7.1 数据

定相群体基因组来自公开资源，包括人类的千人基因组计划、果蝇遗传参考群体（Drosophila Genetic Reference Panel）、玉米 HapMap 群体，以及已发表的葡萄重测序群体 [28, 29]。更大的样本量可提高检测精度 [48]。实验 Pool-Seq [52] 和古 DNA 时间断面 [30] 提供了时间数据。

### 9.7.2 工具

对于频率谱的复合似然扫描 [5]，SweepFinder2 提高了灵敏度、对突变率变异和背景选择的稳健性以及对重组图谱的支持 [47]，而 SweeD 提供了并行化、支持检查点的扩展版本，单线程顺序运行速度比 SweepFinder 最高快 22 倍，可扩展至数千条序列，并能从群体历史模型计算中性频率谱 [48]。Selscan 计算 iHS [7]；nSL 无需遗传图谱即可检测不完全硬扫荡和软扫荡，并对重组率变异具有稳健性 [49]。H12 和 H2/H1 针对软扫荡结构 [12]，diploS/HIC 对未定相数据进行分类 [17]，而 CLUES 在祖先重组图（ancestral recombination graph）上近似计算全似然 [57]。零模型模拟使用 msprime 或 discoal。

### 9.7.3 分析

用远离基因的假定中性位点拟合群体历史模型，然后在该模型下模拟中性数据以及硬扫荡和软扫荡。在真实和模拟数据上计算扫描统计量，并按模拟而不是经验百分位设定阈值 [13]。只有当模拟表明在你的样本量和群体历史下两类可以区分时，才把窗口归为硬扫荡或软扫荡 [24]。外类群固定差异和局部有效群体大小降低可以控制突变率变异和背景选择 [59]。脚本 [`scripts/ch09_sweeps_figures.py`](../scripts/ch09_sweeps_figures.py) 计算样本中适应性等位基因有多于一个起源的概率（图 9.2）。

### 9.7.4 什么结果会推翻这一理论

在重组正常的区域中，一个功能已确认的强适应性等位基因周围既没有连锁多样性降低，也没有单倍型结构，这将会推翻这一理论。

## 9.8 近年新发现（2015–2026）

### 9.8.1 时间序列和演化重测序数据直接观察到选择清除

2010 年，Burke 等在超过 600 代的加速发育（快约 20%）实验室选择之后对 D. melanogaster 进行了重测序，在 688,520 个中等频率 SNP 中发现了几十个区域的分化，但未出现使新的无条件有利突变固定的经典清除，这指向不完全清除或软扫荡 [32]。自 2015 年以来，直接的时间序列已在全基因组范围内追踪选择 [30, 56]。Mathieson 等扫描了 230 个古代欧亚大陆西部个体（公元前 6500 年至公元前 300 年；其中 163 个为新报道，包括安纳托利亚新石器时代农民和公元前 5600 年至公元前 300 年的萨马拉草原时间断面），检出了作用于饮食、色素沉着、免疫的选择以及两次作用于身高的选择事件 [30]。Skoglund 和 Mathieson 综述了史前人类基因组如何记录非洲、欧洲和大洋洲的农业扩张以及塑造表型多样性的自然选择，尽管亚洲和非洲的研究仍然不足 [31]。Dehasque 等指出，古 DNA 时间序列能够在等位基因变化之前、期间和之后量化选择，但死后损伤、片段化、低覆盖度以及通常较低的样本量仍然是限制因素 [56]。

在实验演化（experimental evolution）中，Long 等综述了涵盖 RNA、细菌、酵母和 D. melanogaster 的演化重测序研究，将结果差异主要归因于起始群体大小、预先存在的变异、重组率和适应性景观 [51]。在对 12 个 E. coli 群体每隔 500 代测序一次、持续 6 万代的研究中，Good 等观察到持续而快速的分子适应，伴随相互竞争的有利变异、大多数群体中的准稳定共存，以及由上位性（epistasis）和历史偶然性（contingency）导致的选择目标转移 [50]。Barghi 等将 10 个 D. simulans 重复群体暴露于新的温度环境中，发现了趋同表型和 99 个受选择等位基因（平均选择系数 s = 0.059），每个等位基因只在部分重复群体中频率上升，这比独立清除更符合冗余（redundancy）和数量性状模型 [33]。Buffalo 和 Coop 通过解析推导表明，数十代间中性等位基因频率变化的时间自协方差可以估计加性适合度方差、漂变有效群体大小（drift-effective population size）以及连锁选择方差所占比例 [54]。基于现代基因组，CLUES 在模拟中相对于 nSL 和 SDS 提高了检测选择的功效，推断了欧洲人中 MCM6 和汉族人中 EDAR 的频率轨迹（发现 EDAR 比先前声称的古老得多），并在 ASIP、KITLG 和 TYR 上发现了强选择的证据（尤其是在过去 5,000 年内），在 OCA2/HERC2 上发现了古老得多的选择，而在 TYRP1 上未发现选择证据 [57]。

### 9.8.2 机器学习检测选择清除及其局限

Schrider 和 Kern 将监督式机器学习（supervised machine learning）综述为群体基因组学中的新兴范式，其近期应用优于竞争方法，但仍未得到充分利用 [35]。S/HIC 和 diploS/HIC 将窗口分类为硬扫荡、软扫荡、连锁或中性，同时对群体历史设定错误具有稳健性 [16, 17]；用于六个人类群体时，S/HIC 提示软扫荡占近期适应的大部分 [18]。在汇总统计量之外，Flagel、Brandvain 和 Schrider 将序列比对编码为图像，供无似然（likelihood-free）卷积神经网络（convolutional neural network，CNN）应用于多个演化问题，发现 CNN 往往达到或超过现有方法的准确度，包括在尚无详细理论处理的问题上 [42]。

其他框架直接对相关统计量建模。Sugden 等提出了 SWIF(r)，这是一种在群体历史模拟上训练的概率方法，对选择统计量的联合分布建模并计算每个位点的后验清除概率；在南部非洲 45 名 ‡Khomani San 狩猎采集者中，SWIF(r) 发现代谢和肥胖基因存在适应性富集 [43]。Mughal 和 DeGiorgio 提出了 Trendsetter，这是一种使用趋势滤波（trend filtering）和正则化处理空间相关统计量的惩罚回归（penalised regression）方法；Trendsetter 可以分类硬扫荡和软扫荡，对大量缺失数据和强背景选择具有稳健性，功效与现有同类方法相当，并检出了欧洲人中的 LCT、东亚人中的 EDAR 以及新的人类候选位点 [58]。然而，分类器仍然对训练假设敏感：Harris、Sackman 和 Jensen 重新检查了软扫荡的结论，发现在现实群体历史的中性和硬扫荡模型下假阳性率都非常高 [24]。

### 9.8.3 多基因适应信号弱于最初的报道

2014 年，Berg 和 Coop 将加性全基因组关联研究（genome-wide association study，GWAS）效应值与跨群体的中性遗传值漂变模型相结合，在人类基因组多样性计划（Human Genome Diversity Panel）中报道了身高及另外若干性状的假定局部多基因适应信号，同时也指出了注意事项 [36]。2016 年，Field 等提出了单例密度评分（singleton density score，SDS），并将其应用于超过 3,000 个人类基因组，报道欧洲人在过去约 100 代（2,000 至 3,000 年）内很可能在皮肤和毛发色素沉着以及身高上经历了选择 [39]。

在同质生物样本库数据中进行的重新分析削弱了关于身高的结论 [37, 38]。早期研究依赖于 GIANT 联盟荟萃分析的效应值；Sohail 等在英国生物样本库（UK Biobank）中重复这些分析时表明，由大量未达显著性阈值的 SNP 构建的多基因适应信号对未经校正的群体分层（population stratification）极为敏感，这意味着对典型的多基因评分（polygenic score）应谨慎解读 [37]。Berg 等独立在英国生物样本库中发现，欧洲人多基因身高信号大幅减弱或消失，提供了先前分析受群体分层混淆的证据，并得出结论：身高上的强多基因适应目前缺乏支持，而且 GWAS 中的分层校正未必总是充分 [38]。Novembre 和 Barton 建议在解读多基因选择检验时保持审慎 [40]，Barton、Hermisson 和 Nordborg 强调在解读基于 GWAS 的关于人类变异的论断时需格外谨慎 [41]。Barghi、Hermisson 和 Schlötterer 在对多基因适应的广泛综述中认为，大多数适应过程是多基因的，并指出位点异质性（locus heterogeneity）和重复群体之间的非平行性（replicate non-parallelism）是冗余的标志 [34]。

## 9.9 常见错误

- 不用模拟的中性分布，就把经验离群值当作选择的证明 [13]。
- 因为看到几条单倍型就称之为软扫荡，而不检查古老的硬扫荡或瓶颈能否给出同样结果 [24]。
- 只凭多样性降低就认定清除；背景选择 [19, 59]、突变率变异 [59] 和重组率变异 [49] 也会混淆多样性和清除统计量。
- 鉴于经验扫描的假发现率 [13] 以及 tb1 等目标所需的功能研究 [25]，在没有功能或关联证据的情况下就把离群值候选基因报告为驯化基因。

## 9.10 未解决的问题

### 9.10.1 在不同物种中，适应有多大比例经由硬扫荡、软扫荡或多基因变化完成 [18, 22, 24]？

即便在同一个物种内，各种估计也存在分歧。在人类中，氨基酸替代周围的多样性提示经典清除很少 [21]，多基因适应被提出可能是更主要的贡献者 [22]，而 S/HIC 推断软扫荡占近期适应的大部分 [18]，Harris、Sackman 和 Jensen 则表明现实群体历史下的硬扫荡会模仿软扫荡 [24]。人类和 Drosophila 已有基因组群体数据集 [12, 18, 21]，同时还有实验室研究表明 15 代后出现近 5,000 个偏离 SNP（假发现率 < 0.005%）[53]、超过 600 代的不完全清除或软扫荡 [32]，以及冗余的多基因变化 [33]。在时间数据和自然群体数据集中联合推断群体历史、背景选择和选择，将能厘清不同物种中各类方式所占的比例 [24, 51, 56]。

### 9.10.2 当群体历史、背景选择和清除年龄都不确定时，还能区分硬扫荡和软扫荡吗？

瓶颈和古老的硬扫荡可能留下多条单倍型，从而模仿软扫荡 [24]，而背景选择 [19, 59] 和突变率变异 [59] 会扭曲多样性和频率谱。模拟表明，nSL 等统计量仍然对群体历史假设敏感 [49]，对人类、果蝇和病毒研究的重新分析报道，在现实群体历史下软扫荡判定的假阳性率非常高 [24]。较新的方法纳入了背景选择 [59]、对其具有稳健性 [58]，或在祖先重组图上进行积分 [57]。以直接观察轨迹的古 DNA 或实验时间序列为锚点，在群体历史、背景选择和清除年龄存在较大不确定性的范围内对分类器进行基准评估，将能显示硬扫荡和软扫荡在哪些条件下仍可区分 [24, 56, 57]。

### 9.10.3 在只有育种杂交时才发生重组的克隆多年生作物中，清除扫描应该怎么做？

搭便车模型描述了在有性繁殖群体中重组和交换如何限制连锁足迹 [1, 2]，而在克隆繁殖的作物中，每个品种就是一个基因型，清除是随着育种者选择亲本而在品种之间发生的 [28, 29]。葡萄已有重测序群体数据，包括 472 份 Vitis 材料 [28] 和 345 份野生与栽培葡萄 [29]，其中的扫描将选择与系谱结构和渐渗混合在一起 [28, 29]。针对克隆多年生作物育种校准的清除扫描框架仍不完善 [需补引: dedicated sweep-scan methodology for clonal perennial crops]。模拟代表克隆繁殖、间歇性杂交和野生渐渗的群体历史与系谱零模型，并用功能已确认的目标加以检验，将能确立可靠的扫描流程。

### 9.10.4 在人类和作物中，来自现存变异的选择清除有多常见？

与新突变相比，来自现存变异的适应很可能进展更快、固定更多小效应等位基因并扩散更多隐性等位基因 [44]，但其较弱的足迹和稀有等位基因的丢失会导致扫描漏掉许多目标 [11, 13]。在人类中，对七个强清除的近似贝叶斯计算推断，ASPM 和 PSCA 最可能受现存变异影响，而 ADH1B、LCT 和 EDAR 似乎由新突变引发清除 [45]。在玉米中，tb1 位点的 Hopscotch 插入比驯化早至少 1 万年 [25]，而作物全基因组层面的估计仍然稀少 [需补引: genome-wide estimates of standing-variation sweep frequency in crops]。利用古 DNA、野生祖先和基于谱系的轨迹估计等位基因年龄，将能量化来自现存变异的清除比率 [25, 45, 56, 57]。

### 9.10.5 如何区分同一位点上的选择清除与多基因变化？

多基因适应会在许多位点上微弱地改变等位基因频率 [36, 54]，但效应较大的位点可能类似于清除，而未经校正的群体分层也可能夸大多基因检验的信号 [37, 38]。在英国生物样本库的重新分析中，欧洲人多基因身高评分上的选择信号大幅减弱或消失，这指示存在群体分层混淆 [37, 38]。D. simulans 中的实验演化表明，遗传冗余（genetic redundancy）会产生位点异质性和重复群体之间的非平行性，而非一致的清除 [33, 34]，同时时间自协方差可以在数十代尺度上估计由多基因适合度变异产生的连锁选择方差 [54]。在同一位点上区分选择清除与多基因变化，需要将控制群体分层后的效应估计与时间轨迹及重复群体比较结合起来 [34, 37, 38, 54]。

### 9.10.6 适应性渐渗中有多少是选择清除？

从近缘谱系获得的有利等位基因可能会加速在新环境中的适应，这就引出一个问题：渐渗变异有多大频率会留下清除足迹，而不是以多态形式持续存在 [46]。在人类中，现代和古代基因组利用检测渐渗片段并检验正选择的统计方法，已识别出多个具有古人类适应性渐渗强证据的区域 [46]。在作物中，野生近缘种的渐渗促进了玉米多样性的恢复 [27]，葡萄的芳香化合物基因则富集在既受选择又来自欧洲野生葡萄渐渗的区域 [29]；跨物种关于清除所占比例的估计仍然稀少 [需补引: cross-species estimates of the fraction of adaptive introgression producing selective sweeps]。在现代和古代基因组中联合建模混合时间、供体分化和选择，将能度量渐渗变异引发清除的频率 [46, 56]。

## 图

![图 9.1](../figures/ch09/published/garud2015_fig4.png)

**图 9.1.** 硬扫荡（红色，上排）和软扫荡（蓝色，下排）的单倍型纯合度统计量。每个正方形的边代表从 0 到 1 的单倍型频率。H1 是单倍型频率平方之和（着色面积）；H12 先把最常见的两条单倍型合并再求平方，因此检测硬扫荡和软扫荡的功效更接近；H2 排除最常见的单倍型，在软扫荡中更大，所以 H2/H1 有助于区分两者。原样转载自 Garud NR, Messer PW, Buzbas EO, Petrov DA (2015) Recent selective sweeps in North American Drosophila melanogaster show signatures of soft sweeps. *PLoS Genetics* 11:e1005004, Figure 4. https://doi.org/10.1371/journal.pgen.1005004。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 9.2](../figures/ch09/fig09_2_soft_sweep_probability.png)

**图 9.2.** (a) 来自反复突变的适应性等位基因达到固定时取 n 个拷贝的样本，其中该等位基因有多于一个独立起源的概率随 θ = 4Neu 的变化，按 Ewens 抽样公式 1 − ∏ i / (i + θ)（i = 1 … n − 1）计算，依照 Pennings 和 Hermisson (2006)。(b) 硬扫荡和软扫荡的足迹以及能模仿它们的因素。计算值；由 [`scripts/ch09_sweeps_figures.py`](../scripts/ch09_sweeps_figures.py) 生成。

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
[37] Sohail M, Maier RM, Ganna A, et al. (2019) Polygenic adaptation on height is overestimated due to uncorrected stratification in genome-wide association studies. *eLife* 8. https://doi.org/10.7554/elife.39702
[38] Berg JJ, Harpak A, Sinnott-Armstrong N, et al. (2019) Reduced signal for polygenic adaptation of height in UK Biobank. *eLife* 8. https://doi.org/10.7554/elife.39725
[39] Field Y, Boyle EA, Telis N, et al. (2016) Detection of human adaptation during the past 2000 years. *Science* 354:760-764. https://doi.org/10.1126/science.aag0776
[40] Novembre J, Barton NH (2018) Tread Lightly Interpreting Polygenic Tests of Selection. *Genetics* 208:1351-1355. https://doi.org/10.1534/genetics.118.300786
[41] Barton N, Hermisson J, Nordborg M (2019) Why structure matters. *eLife* 8. https://doi.org/10.7554/elife.45380
[42] Flagel L, Brandvain Y, Schrider DR (2018) The Unreasonable Effectiveness of Convolutional Neural Networks in Population Genetic Inference. *Molecular Biology and Evolution* 36:220-238. https://doi.org/10.1093/molbev/msy224
[43] Sugden LA, Atkinson EG, Fischer AP, et al. (2018) Localization of adaptive variants in human genomes using averaged one-dependence estimation. *Nature Communications* 9. https://doi.org/10.1038/s41467-018-03100-7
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
