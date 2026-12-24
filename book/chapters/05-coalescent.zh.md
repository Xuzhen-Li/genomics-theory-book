# 第 5 章 溯祖理论

**地位：已验证（数学框架）。** 溯祖是标准繁殖模型在大群体下的极限。随机交配、大小恒定群体中的中性变异预测，都能由此直接推导。大多数模拟和群体历史推断都建立在这一框架之上。悬而未决的是真实物种多大程度上满足这些假设：群体结构、连锁选择、后代数偏斜和无性繁殖都会改变谱系，而在设定错误的模型下推断出的历史可能既精确又错误。

本仓库相关条目：[coalescent](../../theories/coalescent/THEORY.md)、[infinite-sites-watterson](../../theories/infinite-sites-watterson/THEORY.md)、[tajima-1983-nucleon-genealogy](../../theories/tajima-1983-nucleon-genealogy/THEORY.md)、[ewens-sampling-formula](../../theories/ewens-sampling-formula/THEORY.md)、[tajima-d](../../theories/tajima-d/THEORY.md)、[stepping-stone-model](../../theories/stepping-stone-model/THEORY.md)。

## 5.1 内容与历史

### 5.1.1 理论的陈述

溯祖把群体遗传学倒过来看。经典理论向前追踪等位基因频率的演变；溯祖则从 n 个采样基因拷贝出发，向过去回溯它们的祖先，直至所有谱系汇合到同一个共同祖先。规模为 N 的二倍体群体有 2N 个基因拷贝。每对谱系（lineage）每代合并（溯祖）的概率约为 1/(2N)，由此得到两两溯祖速率 1/(2N)。当还剩 k 条谱系时，两两组合共有 k(k−1)/2 对；若以 2N 代为单位衡量时间，到下一次合并的等待时间服从速率为 k(k−1)/2 的指数分布。树形确定后，再把突变放到各条枝上。只要后代数相对于群体大小的方差较小，Wright–Fisher 模型及若干相关可交换模型在大群体下都会收敛到同一谱系极限 [3, 4]。

遗传多态数据记录了一段独特、不可重复的演化历史，溯祖为分析这类数据提供了统一的统计框架 [8]。在扩散时间尺度上，谱系（genealogy）过程和血统线过程简化并统一了经典的选择中性模型，涵盖多等位基因单基因座 Wright–Fisher 模型、无限位点模型和无限等位基因模型 [28]。落在谱系上的突变分为外枝和内枝两类。两类突变的统计性质对选择中性的依赖方式不同，据此可以检验某一基因座上的突变是否中性 [30]。

### 5.1.2 历史与关键论文

更早的抽样理论已经提出了问题。Ewens 推导了选择中性位点等位基因计数的抽样分布，并用它检验中性 [1]。Watterson 随后在有反复突变、无重组的群体中，求出了样本分离位点数的分布 [2]。1982 年，Kingman 正式把溯祖定义为随机过程 [3]，后来还回顾了这些想法在 1974–1982 年间的形成历程 [4]。1983 年，Hudson 研究了带交换的无限位点模型，推导了有重组时分离位点数的方差 [5]；同年，Tajima 建立了突变与漂变下抽样 DNA 序列之间预期关系的理论，包括序列间核苷酸差异数 [6]。1984 年，Tavaré 综述了谱系过程和血统线过程，阐明了谱系马尔可夫链与扩散时间尺度近似在经典中性模型中的基础作用 [28]。Tajima 接着对比分离位点数和两两差异这两种变异估计量，构建了中性突变假说的检验 [7]。1993 年，Fu 和 Li 将突变划分为谱系的外枝和内枝两类，根据它们与 θ 估计值的关系推导了中性统计检验 [30]。1994 年，Griffiths 和 Tavaré 建立了群体大小确定性变化下的溯祖抽样理论，给出无限等位基因、无限位点和有限位点模型的递推式与蒙特卡洛近似，并以一个北美印第安部落的线粒体控制区数据作为实例 [29]。此后，Rosenberg 和 Nordborg 把溯祖概括为分析多态数据的统一统计框架 [8]，Nordborg 和 Tavaré 则综述了连锁不平衡如何记录同一段谱系历史 [77]。

## 5.2 预测

### 5.2.1 Kingman n-溯祖

Kingman n-溯祖是定义在样本划分上的连续时间马尔可夫链 [3]。还剩 k 条谱系时，任意一对独立合并；当时间以 2N 代为单位时，到下一次合并的等待时间 T_k 服从速率为 k(k−1)/2 的指数分布，期望为 E[T_k] = 2/(k(k−1))。各段等待时间彼此独立。以样本 n = 10 为例，E[T_10] = 2/90 ≈ 0.022，E[T_3] = 2/6 ≈ 0.333，E[T_2] = 1，九段等待时间累加为 1.8（图 5.4a）。仅最后一段等待，就占到最近共同祖先期望时间的 1/1.8 ≈ 0.556。

![图 5.6](../figures/ch05/fig05_6_kingman_coalescent_genealogy_mrca.png)

**图 5.6. Kingman n-溯祖：把采样谱系沿时间向过去追溯到最近共同祖先（MRCA）。** (a) 5 个现存基因拷贝（1–5，t = 0）沿时间向过去追溯。谱系两两合并（k = 5 → 4 → 3 → 2 → 1），直到所有谱系在 MRCA 汇合。还剩 k 条谱系时，到下一次合并的等待时间 T_k 的均值为 E[T_k] = 4N_e / [k(k − 1)] 代，因此早期的等待（T_5、T_4、T_3）较短，最后一段等待（T_2）平均约占整棵树高的一半。中性突变（M1–M4，红色圆点）落在各条枝上 [3, 6]。(b) 只有某个现存样本是突变所在枝的后代时，它才携带该突变：M1 见于样本 1 和 2，M2 只见于样本 3，M3 见于样本 4 和 5，M4 见于样本 1、2 和 3。因此，深层内部枝上的突变产生中频变异，末端枝上的突变产生单例变异 [2, 6, 7, 30]。时间轴标注为以 2N_e 代为单位缩放的代数；在这种单位下，平均等待时间为 E[T_k] = 2 / [k(k − 1)]，与 5.2.1 节一致 [3]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [2, 3, 6, 7, 30]。

### 5.2.2 树高与总枝长

到最近共同祖先的时间是从 n 条谱系一路合并到 1 条的各段等待时间之和，即 E[T_MRCA] = 2(1 − 1/n)。这一期望先迅速上升，随后趋近于 2：n = 2 时为 1.0，n = 10 时为 1.8，n = 40 时达到 1.95（图 5.4b）。继续增加序列，对树的期望深度贡献很小。总枝长的变化规律截然不同。还剩 k 条谱系时，突变在 k 条枝上同时积累，期望总长度为 E[T_total] = 2 Σ_{i=1}^{n−1} 1/i；当 n = 10 时，它等于 2 × 2.828968… ≈ 5.66，并且继续按 2 log n 增长（图 5.4b）。多出来的长度大部分落在短的外枝上。

### 5.2.3 Watterson 的 θ_W 与 Tajima 的 π

在无限位点模型下，每个突变至多发生一次，突变率只通过参数 θ 进入模型。二倍体群体常用标度为 θ = 4 N_e μ。由于总枝长的每个单位以速率 θ/2 贡献突变，且 E[T_total] = 2 a_n，分离位点数的期望为 E[S] = θ a_n，其中 a_n = Σ_{i=1}^{n−1} 1/i [2]。由此给出 Watterson 估计量 θ_W = S / a_n。Tajima 的 π 是两两核苷酸差异的平均数，其期望同样为 θ [6]。标准中性下，两者期望相同，方差不同。Tajima 的理论表明，平均核苷酸差异数和核子多样性的估计值具有较大的随机方差，单纯增大样本量并不能显著降低这一方差 [6]。

### 5.2.4 位点频率谱

设 ξ_i 为衍生等位基因在 n 个抽样拷贝中恰好出现在 i 个拷贝上的位点数。在标准中性溯祖下，E[ξ_i] = θ/i，其中 i = 1, …, n−1（图 5.2b）。频谱以稀有等位基因为主。例如 n = 20 且 θ = 1 时，单例的期望计数为 1，频率为 10 的期望计数只有 0.1。群体扩张会增加单例，群体下降或结构则会增加中频变异，Tajima’s D 概括了 θ_W 与 π 的差异 [7]。在选择中性下，无论样本量大小，外枝突变数的期望恒等于 θ = 4 N_e μ；在自然选择作用下，这一数目很可能偏离期望，而内枝突变受影响较小 [30]。

### 5.2.5 变化的群体大小与 IICR

若群体大小随时间确定性变化，溯祖的底层过程不变，只是时钟速度与 N_e(t) 成反比 [29]。群体经历瓶颈变小，溯祖速率随之提高；扩张则降低该速率，使近期溯祖变少，较早的溯祖集中在较小的祖先群体中（图 5.5a）。时间 t 处的两两溯祖速率与当时群体大小成反比，一个基因组中溯祖时间的分布因而带有过去群体大小的信息 [10]。逆瞬时溯祖速率（IICR）是该两两速率的倒数。在随机交配群体中，IICR 等于相对大小轨迹，瓶颈、扩张和恒定大小各自产生不同的 IICR 曲线（图 5.5b）。但同一条曲线未必只对应大小变化。群体结构同样能重现它，因此 IICR 曲线只汇总了样本的溯祖特征，不能等同于普查历史 [19, 20]。

### 5.2.6 重组、ARG 与 SMC

沿染色体移动时，谱系会在重组断点处改变，因此一个基因组包含许多彼此相关的局部树 [5]。Griffiths 和 Marjoram 建立了带重组样本的祖先推断 [73]，Wiuf 和 Hein 则把重组描述为沿序列切开祖先材料的点过程 [74]。由溯祖事件和重组事件构成的图就是祖先重组图（ARG）。完整 ARG 对长序列极难处理。序贯马尔可夫溯祖（SMC）只保留局部树，让它沿序列按马尔可夫过程演化 [9]。通过禁止没有重叠祖先材料的谱系之间发生合并，这一近似产生的过程与完整的带重组溯祖非常相似 [9]。Marjoram 和 Wall 实现了该算法，并加入称为 SMC′ 的修改：先加入新的重组谱系，再删除旧谱系 [75]。这一改动恢复了原 SMC 排除的一类重组，即重组产生的两条谱系在与任何其他谱系合并之前先彼此合并，从而略微改善了近似与完整溯祖的吻合度 [75]。随后，Chen、Marjoram 和 Wall 建立了快速、灵活的 DNA 序列数据模拟器 [76]。

### 5.2.7 结构溯祖与不完全谱系分选

在地理结构群体中，两条谱系只有处于同一 deme 时才能合并，迁移则把谱系在 deme 之间移动 [85, 86]。Wakeley 推导了 Wright 岛模型中分离位点的分布 [87]，Wilkinson-Herbots 比较了若干结构模型下的谱系与分化 [88]。当 deme 较大且迁移不算稀少时，会出现时间尺度分离：谱系很快散布到各 deme，随后这些已散布谱系的合并近似于一个有效大小重新标度后的 Kingman 溯祖 [86]。物种间的同一逻辑构成多物种溯祖。当祖先多态性跨越物种形成间隔保留下来时，基因树可以与物种树不一致，即不完全谱系分选 [89, 90]。祖先群体越大、物种形成间隔越短，不一致的概率越高 [91]。把不一致的位点串联起来建树，会使标准系统发育估计量失去一致性 [97]。

### 5.2.8 多重合并溯祖

Kingman 溯祖假定没有任何一个个体能贡献下一代中不可忽略的比例。当后代数高度偏斜时，三条或更多谱系可以同时合并。针对这类情形，Pitman 构造了带多重碰撞的 Λ-溯祖 [31]，Sagitov 得到了一般的异步多重合并溯祖 [98]，Schweinsberg 处理了同时发生多重碰撞的 Ξ-溯祖 [99]。Möhle 和 Sagitov 对单倍体可交换模型的溯祖生成元作了分类 [32]。反复出现的有利突变也会留下特殊谱系，Durrett 和 Schweinsberg 推导了相应的溯祖 [100]。这类过程的谱系树更不平衡。与 Kingman 溯祖相比，它们的外枝占总枝长的比例更大、内枝更短，位点频率谱也不再与 1/i 成正比 [105]。

## 5.3 支持证据

### 5.3.1 它是极限定理

溯祖源于数学推导，和经验拟合不同。群体规模 N 很大时，Wright–Fisher 及相关模型的谱系必然收敛于这一极限 [3, 4]。它对分离位点数、两两差异和等位基因计数的预测，也已由正向理论独立得到 [1, 2, 6]。

### 5.3.2 模拟

ms 长期作为检验统计量的参照。这一由 Hudson 编写的程序在无限位点 Wright–Fisher 中性模型下生成样本，涵盖重组、基因转换、迁移和群体大小变化 [11]。此后，Kelleher 等让数百万样本的精确溯祖模拟变得可行，并提出了沿基因组存储相关树的紧凑格式 [12]。依托简洁树序列数据结构和 tskit 库，msprime 1.0 实现了祖先与突变模拟，其速度和内存效率通常比专门的替代工具高出许多倍 [34]。

### 5.3.3 从全基因组推断

PSMC 仅用单个二倍体基因组，就推断了约一万到一百万年前的人类群体大小 [10]。MSMC 利用多个基因组之间的第一次溯祖，将推断延伸到更近的时期并估计群体分离，发现非洲以外祖先与约鲁巴祖先的分离早在 5 万年前之前就已开始 [13]。MSMC2 是这一多重序贯马尔可夫分析的后续实现 [82]。SMC++ 则可分析数百个未定相基因组 [14]。另一类方法基于位点频率谱或同源相同片段：dadi 用多个群体的联合频率谱拟合群体历史模型 [80]，fastsimcoal2 用频率谱拟合复合似然 [81]，同源相同片段的长度分布记录着精细尺度的近期大小历史 [83]。大样本也支持直接从基因组变异推断大小历史和位点特异突变率 [84]。2021 年的一篇综述指出，下一代测序将可用于重建群体历史的数据，从 2000 年代的数千至数十万个 SNP 扩展到了 2020 年代的数千个完整基因组 [69]。病毒谱系有自己的溯祖汇总方法。skyline 图从重建的树估计过去群体大小 [78]，贝叶斯 skyline 方法为这段历史加上先验 [79]，谱系动力学模型则追问当传播偏斜时“有效感染数”意味着什么 [114]。

### 5.3.4 大规模谱系

现在已经能推断全基因组树序列。tsinfer 可处理的序列数比早期精确方法多出四个数量级 [15]，Relate 也能为超过 10,000 条序列估计谱系、枝长和突变年龄 [16]。这些方法均以溯祖为基础，并能恢复模拟的历史，构成了有力的内部检验。更早的似然方法从群体遗传数据和基因序列估计重组率 [106, 107]，Li 和 Stephens 则从 SNP 数据建模连锁不平衡并识别重组热点 [108]。在局部树与 ARG 推断上，ARGweaver 通过抽样局部树推断全基因组祖先重组图 [109]，RENT+ 从带重组的单倍型重建局部树 [110]，ARGinfer 直接在带重组的溯祖下抽样 ARG，免去了 SMC 近似 [120]。2024 年提出的一种表示法改进了 ARG 存储，使同一谱系无需重复共享枝即可被查询 [111]。

### 5.3.5 非模式物种中的应用

在非模式生物领域，Beichman 等概述了基于溯祖的群体历史推断 [17]，Mather 等给出了 SMC 方法的实用指南 [18]。多物种溯祖现已成为物种树的标准模型。Rannala 和 Yang 用多个位点的 DNA 序列估计物种分歧时间和祖先群体大小 [92]，Edwards 综述了基于溯祖的分子系统学理论是否正在形成 [93]。随后一批实用估计方法陆续出现：物种树的最大伪似然方法 [94]、面向基因组规模基因树的 ASTRAL [95]，以及面向部分分辨基因树的 ASTRAL-III [96]。

## 5.4 反面证据与难点

### 5.4.1 结构模仿群体大小变化

仅群体结构就能制造大小变化的信号。Mazet 等证明，若在随机交配模型下分析 n 岛模型数据，推断出的瓶颈可能精确却没有意义 [19]。Chikhi 等借助逆瞬时溯祖速率（IICR）推广了这一结论：同一个大小恒定的结构群体，只要两条基因的采样位置不同，表观历史就不同（图 5.1）[20]。针对这一混淆，利用单个二倍体个体的最大似然和模型选择可以区分瞬时群体大小变化与对称岛模型 [66]，非平稳结构溯祖则允许在基因流和 deme 大小变化的情况下计算 IICR [67]。

### 5.4.2 后代数偏斜

后代数高度偏斜会改写谱系极限。当少数个体贡献了下一代的大部分时，谱系须由另一类带多重合并的极限过程描述。Eldon 和 Wakeley 找到五种可能的极限过程，只有一种对应常规模型，其余四种对多样性的预测差别很大 [21]。数学上，Pitman 构造了带多重碰撞的 Λ-溯祖 [31]，Möhle 和 Sagitov 对单倍体可交换群体模型的溯祖生成元作了分类，允许同时发生多重合并 [32]。在无限位点下，多重碰撞溯祖的似然可通过递推计算 [101]，Λ-溯祖的位点频率谱也拥有独立的期望、方差和协方差 [105]。高繁殖力的海洋鱼类和贝类是偏斜繁殖（sweepstakes reproduction）的经典候选对象 [102]，2020 年的一篇综述讨论了从病毒到鳕类的高繁殖力演化基因组学 [103]。在大西洋鳕鱼的 Ckma 基因上，多重合并模型解释了单例位点的高频率并表明存在繁殖偏斜，同一位点也显示出平衡选择的信号 [104]。在 45 个全基因组频率谱中，多数物种用多重合并模型比用 Kingman 溯祖拟合更好，包括拟南芥（*Arabidopsis thaliana*）和玉米（*Zea mays*），尽管等位基因方向误判、群体结构和扩张同样可以产生 U 形频率谱 [117]。在结核分枝杆菌（*Mycobacterium tuberculosis*）中，11 个局部暴发数据集里有 10 个用多重合并模型拟合优于 Kingman 溯祖 [115]。

### 5.4.3 连锁选择

背景选择和偏向性基因转换合起来影响多达 95% 的人类变异，同义位点和非转录区也受波及，用它们推断群体历史可能产生严重偏差 [22]。连锁选择详见第 8 章。模拟同样表明，连锁选择性清除会使群体历史参数估计产生往往很严重的偏差，并可能导致错误的模型选择 [64]；若未能考虑背景选择，近似贝叶斯群体历史推断会受到实质性误导 [65]。

### 5.4.4 近似

完整的带重组溯祖很难用于似然推断。SMC 用更简单的模型代替它，但这种近似的准确性仍需检验 [9, 75]。此外，定相切换错误会严重扭曲从已定相基因组推断出的历史 [14]。

### 5.4.5 解读

SMC 曲线很容易被过度解读。它的时间轴与大小轴取决于突变率和世代时间，曲线形状则直接取决于样本选择 [18]。

## 5.5 地位与理由

### 5.5.1 地位标签及其理由

**作为数学框架已验证。** 溯祖是其出发模型的精确推论，它的中性预测得到模拟以及独立统计量之间一致性的确认 [3, 11, 12]。落到具体物种上则是另一回事。只要存在群体结构、连锁选择、偏斜繁殖或无性繁殖，在标准模型下推断出的历史都应作为待检假说，不能直接当作结论 [19, 20, 21, 22]。

### 5.5.2 什么结果会改变判断

溯祖是从明确繁殖模型推导出的极限定理，任何经验数据集都无法证伪它的数学本身 [3, 4]。真正产生影响的是假设失效的证据。这类证据会改变框架的应用方式，甚至把某一具体物种原本被接受的群体历史推断重新拉入争议。只要证据表明群体结构可以解释观测到的 IICR 轨迹 [19, 20, 67]，或者背景选择、偏向性基因转换与连锁选择性清除扭曲了用于推断的位点 [22, 64, 65]，又或者高繁殖力偏斜繁殖（sweepstakes reproduction）用多重合并过程（如 Durrett–Schweinsberg 溯祖）拟合得比 Kingman 溯祖更好 [21, 58]，就需要用具有生物学相关性的基线模型取代标准中性基线 [63]。

## 5.6 植物、作物与葡萄

### 5.6.1 自交与结构

拟南芥（*Arabidopsis thaliana*）1001 基因组计划第一阶段测序了来自不同生境的 80 个株系 [23]。自交和群体结构都很强烈。受此影响，独立谱系的有效数量少于采样植株数。随后对 1,135 个自然自交系绘制的图谱识别出了主要位于伊比利亚半岛的孑遗群体，它们与一支从未知冰期避难所向北纬扩散的谱系发生了混合 [70]。

### 5.6.2 驯化历史

在玉米中，驯化瓶颈降低了纯化选择的效率；但由于现今群体非常大，年轻等位基因反而显示出更强的纯化选择，说明近期的群体变化可能产生与仅基于长期 Ne 的预期相矛盾的效应 [24]。对 31 份玉米农家种和 4 个野生大刍草个体（*Zea mays* ssp. *parviglumis*）的高深度重测序进一步揭示，漫长的驯化瓶颈和连续奠基者效应导致有效群体大小下降，同时高原地区来自 *Zea mays* ssp. *mexicana* 的基因渗入可能降低了有害等位基因的流行率 [71]。在上述 45 物种比较中，玉米全基因组频率谱用多重合并模型比用 Kingman 溯祖拟合更好，因此 Kingman 驯化历史不能作为该频率谱的唯一解读 [117]。种子库也会让植物偏离标准溯祖。在两个野生番茄物种中，种子库参数由生态和遗传数据共同推断 [112]。向自交的转变同样可以与群体历史一起，从全基因组序列联合定年 [113]。

### 5.6.3 葡萄

Zhou 等推断葡萄在驯化前经历了长期的群体下降，并提出这反映了低强度的栽培 [25]。Liang 等在 472 份葡萄属（*Vitis*）材料中推断，栽培葡萄近期有效群体大小先扩张后收缩，环黑海地区品种有独特的历史 [26]。关于驯化次数，现有分析尚存分歧。Dong 等把两次同时发生的驯化定在约 11,000 年前的西亚和高加索 [27]；相比之下，一项对 204 个 *Vitis vinifera* 基因组的分析支持西亚的单一驯化事件，随后发生了来自欧洲野生群体的广泛基因渗入 [72]。所有这些历史都依赖突变率和世代时间（第 6 章）。由于葡萄样本存在结构且部分为克隆，SMC 曲线中的下降和扩张应先与结构模型对照，再解读为群体大小变化 [19, 20]。

### 5.6.4 无性繁殖

一个克隆会增加许多不经减数分裂的有丝分裂世代。溯祖计数的是有性世代。体细胞世代增加突变却没有重组，因此一个繁殖了几百年的品种并不等于群体谱系中多出一代。在植物中，体细胞突变很常见，可能会积累并传递给配子，具体取决于植物体内的选择、从合子到配子之间的细胞分裂次数以及茎尖分生组织结构 [62]。

## 5.7 用公开数据检验

### 5.7.1 数据

检验选用带群体标签的公开重测序数据。例如 1001 基因组数据 [23]，或已发表的葡萄群体数据 [26, 27]。

### 5.7.2 工具

各分析环节均有成熟工具。溯祖模拟常用 msprime 和 ms [11, 12]，群体大小历史推断可用 PSMC、MSMC、MSMC2 和 SMC++ [10, 13, 14, 82]。频率谱拟合常用 dadi 和 fastsimcoal2 [80, 81]，谱系重建则依托 tsinfer 和 Relate [15, 16]。

### 5.7.3 分析

整个检验分四步进行。(1) 在远离基因的推测中性区域计算位点频率谱、Watterson θ、π（见[附录 B](appendix-b-methods-distances-gene-flow-frequency-spectrum.zh.md)，B.3.1 节）和 Tajima’s D。(2) 对来自不同亚群的若干个体运行 SMC 方法。(3) 模拟推断出的历史以及一个大小恒定的结构模型，检查二者能否都重现观察到的 SFS 和 IICR [20]。(4) 报告所用的突变率和世代时间。在检验适应性假说之前，建议先定义一个刻画非适应性过程、具有生物学相关性的基线模型 [63]。本章配套的三个脚本用于生成相关图示：[`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py) 模拟溯祖树和频率谱（图 5.2）；[`scripts/fig05_4_kingman_waiting_times.py`](../scripts/fig05_4_kingman_waiting_times.py) 绘制 Kingman 等待时间以及 T_MRCA 和总枝长的期望（图 5.4）；[`scripts/fig05_5_iicr_demography_structure.py`](../scripts/fig05_5_iicr_demography_structure.py) 绘制相对大小历史，以及随机交配和大小恒定的两 deme 模型下的两两 IICR（图 5.5）。

### 5.7.4 什么结果会推翻这一框架

数据无法证伪数学本身。数据能显示的是某个物种偏离了它的假设，例如没有任何单群体历史能拟合的频率谱。

## 5.8 近年新发现（2015–2026）

### 5.8.1 树序列和祖先重组图，含生物样本库规模的推断

2024 年和 2025 年的综述梳理了重建与模拟祖先重组图（ARG）的最新进展 [38]，以及 ARG 在群体遗传学中的应用 [39]。树序列编码大幅提升了计算效率。Ralph 等利用简洁树序列编码定义了序列统计量与谱系树之间的一般对偶性，按位点、枝或节点计算统计量的速度比优化的矩阵方法快数个数量级，内存占用也更低 [40]。Wohns 等提出了推断现代与古代人类统一谱系的非参数方法，利用古样本约束和定年亲缘关系，并提出了一种祖先地理位置的非参数估计量 [33]。

ARG 推断已拓展至生物样本库规模。面向生物样本库基因分型芯片数据，Zhang 等开发了 ARG-Needle，为 337,464 名 UK Biobank 个体推断了全基因组谱系 [35]。在七个复杂性状上，基于谱系的关联分析检测到了更多罕见和超罕见信号（N = 134，频率范围 0.0007–0.1%），超过使用约 65,000 条测序单倍型进行基因型填充的结果（N = 64）；在 138,039 个外显子组测序样本中，这些关联标记了潜在的测序变异（平均 r = 0.72），且功能丧失变异富集了 4.8 倍 [35]。

不同工具在精度与规模之间各有权衡。在中性溯祖模拟下评测两两溯祖时间时，Brandt 等发现，每个基因座上推断的溯祖时间在 ARGweaver 中最准确，在 Relate 中也常常比 tsinfer+tsdate 更准确；这三种方法都倾向于高估较小的溯祖时间、低估较大的溯祖时间，而且 ARGweaver 的后验比 Relate 更接近预期后验，代价是可扩展性大幅下降 [37]。为了在中等规模下处理不确定性，Deng 等提出了 SINGER，将数百个全基因组序列的后验 ARG 抽样速度提高了两个数量级，并提升了对模型误设的稳健性 [36]。

### 5.8.2 面向群体遗传推断的深度学习，含群体历史推断

深度学习正逐步进入群体遗传推断领域。2018 年、2023 年和 2024 年的综述相继将监督机器学习（特别是深度学习）描述为群体遗传推断的一种途径 [41, 47, 48]。Flagel 等把 DNA 序列比对表示为图像，应用卷积神经网络（CNN）来推断群体历史事件、重组图谱和近期适应，发现即使在不存在似然方法的情况下，CNN 的准确性也经常达到或超过现有方法 [44]。

具体到群体历史方面，Sanchez 等设计了置换不变人工神经网络，直接以单个群体的 SNP 为输入来推断过去的有效群体大小历史，无需手工构造汇总统计量 [42]。他们的方法与基于手工特征的近似贝叶斯计算（ABC）方法表现相当，与 ABC 结合时性能得到提升，并被用于重建牛品种的有效群体大小历史 [42]。Wang 等提出了生成对抗网络 pg-gan，通过学习生成逼真的合成数据，能够在模拟的隔离伴迁移模型中恢复参数，并重现 1000 基因组计划人类数据的特征 [43]。深度学习也已与 ARG 直接结合。Hejase 等基于长短期记忆循环神经网络构建了 SIA，用于推断选择系数、等位基因频率轨迹和选择起始时间，重现了 LCT 位点的选择，并在欧洲（CEU）样本的 MC1R 和 ABCC11 位点检测到了新信号 [46]。

模型比较需要统一的模拟基准。Adrion 等创建了社区维护的已发表群体遗传模拟模型库 stdpopsim，并给出了用它系统比较群体历史推断方法的示例 [45]。一篇 2023 年的综述指出，深度学习在经验数据集上的应用大多重复了模式生物中群体历史重建和自然选择信号的既有发现 [47]。该综述与一篇 2024 年的综述都讨论了可解释性与稳健性，2024 年的综述还将效率一并列为有待进一步研究的领域 [47, 48]。

### 5.8.3 古基因组作为带时间戳的样本，用于群体历史与选择推断

古 DNA 是带时间戳的直接样本。它使祖先群体中的等位基因频率得以直接测定 [53]，并将谱系锚定在直接观测到的历史遗传变异上 [51]。2015 年，Mathieson 等分析了 230 名年代在公元前 6500 年至公元前 300 年之间的欧亚西部个体，表明安纳托利亚新石器时代农民是欧洲最早农民的来源，识别出至少两个外部来源对萨马拉草原的混合，并在与饮食、色素沉着、免疫相关的位点以及与身高相关的两次事件中检测到了选择 [49]。Skoglund 和 Mathieson 在 2018 年的综述中指出，史前人类基因组细化了走出非洲扩张以及非洲、欧洲和大洋洲农业扩张的时间与结构，但对亚洲和非洲仍有大量未知 [50]。

针对古基因组特征，专用算法陆续问世。Schiffels 等测序了剑桥附近从铁器时代晚期到盎格鲁-撒克逊中期的 10 名个体，通过与数百个现代样本比较共享罕见变异，估计当代英格兰东部人群平均有 38% 的祖源来自盎格鲁-撒克逊迁徙，并提出了用于从罕见变异推断群体历史和精细尺度祖源的 rarecoal [52]。Speidel 等提出了 Colate，无需定相或填充即可从低覆盖度古基因组推断溯祖速率，同时提出了面向深度测序古基因组的 Relate 扩展版 [51]。将其应用于 278 个现代样本和 430 个古样本（平均覆盖度 >0.5×）后，该方法识别出早期农民与欧洲狩猎采集者之间的定向基因流，并将升高的 TCC/TTC 突变率信号定位到晚冰期（约 10,000–15,000 年前），在新石器时代农民中最强 [51]。对于等位基因频率时间序列，Schraiber 等开发了一种贝叶斯路径增广方法，并在马毛色数据中发现，忽略群体历史会显著偏倚选择推断 [53]。Dehasque 等指出，古基因组数据可能受到死后损伤、片段化、低覆盖度和通常较小样本量的影响 [54]。

## 5.9 常见错误

1. 把 PSMC 曲线读作普查群体大小。样本若来自结构物种，也不能将其读作单一群体的大小。
2. 用基因区或低重组区推断群体历史，却不考虑连锁选择。这会混淆选择与群体历史。
3. 直接比较不同研究的年代结果。不同研究使用的突变率或世代时间往往并不一致。
4. 把负的 Tajima’s D 当作扩张的充分证据。选择和抽样同样会产生负值。
5. 把 IICR 曲线直接读作普查历史。当样本来自大小恒定的结构群体时，这一解读并不成立 [19, 20]。
6. 只用 Kingman 零模型。对高繁殖力物种，必须同时检查多重合并的替代模型 [21, 117]。
7. 拟合群体历史模型时忽略连锁选择。遗漏背景选择或连锁选择性清除，会使参数估计和群体历史模型选择产生偏差 [64, 65]。
8. 撇开非平衡群体历史去推断繁殖偏斜。这种处理会严重偏倚所推断的溯祖模型 [57]。

## 5.10 未解决的问题

### 5.10.1 作物群体历史中表观的瓶颈有多少反映的是结构和选择而非群体大小？

在随机交配模型下，仅群体结构就能产生类似瓶颈的 IICR 轨迹 [19, 20]，而连锁选择性清除、背景选择和偏向性基因转换会严重偏倚群体历史参数估计和模型选择 [22, 64, 65]。在驯化玉米中，驯化瓶颈导致纯化选择效率下降 [24]，来自野生大刍草（*Zea mays* ssp. *mexicana*）的基因渗入则可能降低了有害等位基因的流行率 [71]。新框架拓宽了结构建模的能力。非平稳结构溯祖和分段平稳 n 岛 IICR 拟合现在允许显式建模连通性和 deme 大小的变化 [67, 68]。虽然从全基因组序列联合推断自交转变和群体历史已经可行 [113]，但该分析本身并不能把驯化瓶颈与结构和连锁选择分开。要理清三者的贡献，需要对作物及其野生近缘种的重测序数据集联合拟合结构溯祖模型和连锁选择基线 [63, 67]。

### 5.10.2 对高繁殖力、繁殖偏斜的物种（包括许多树木和海洋生物），哪种溯祖模型合适？

当少数个体产生下一代的很大一部分时，谱系收敛于多重合并溯祖（如 Λ-溯祖和 Ξ-溯祖），不再遵循 Kingman 溯祖 [21, 31, 32, 59]。2023 年的一项研究指出，高繁殖力生物究竟是否经历偏斜繁殖（sweepstakes），以及一旦发生时中性与选择性偏斜繁殖各自的相对作用，目前仍有待厘清 [58]。对单个物种的研究报道了不同结果：太平洋牡蛎数据提示存在罕见事件，其中约 8% 的群体被单个个体的后代所取代 [21]；日本沙丁鱼数据表明繁殖方差很大且近期扩张迹象很少 [57]；大西洋鳕鱼基因组数据用 Durrett–Schweinsberg 选择性偏斜繁殖溯祖比用 Kingman 或 Xi-Beta 模型解释得更好 [58]。一项 45 物种比较纳入了拟南芥和玉米，二者的频率谱用多重合并模型都比用 Kingman 溯祖拟合更好 [117]。该比较没有纳入林木。下一步应在多样的海洋生物和林木之间开展全基因组比较，明确检验中性和选择性多重合并模型 [58, 59, 103]。

### 5.10.3 克隆作物的体细胞世代应如何加入谱系？

体细胞突变在植物中很常见。它们可能会积累并传递给配子，受植物体内选择、分隔合子与配子的细胞分裂次数以及茎尖分生组织结构和分枝的影响 [62]。然而，学界对体细胞突变的总速率、植物体内的选择效应分布以及生殖系免受体细胞突变影响的程度仍知之甚少 [62]。在栽培葡萄中，基因组数据显示杂合状态下的有害突变比野生祖先更多，部分原因是无性繁殖庇护了隐性等位基因 [25]。要补齐这一缺口，需要对跨细胞谱系和整株植物的体细胞突变率与适合度效应进行经验估计（包括冠层内突变溯祖研究），并将体细胞突变纳入植物演化遗传学的理论模型 [62]。

### 5.10.4 多重合并谱系在常规推断中应如何处理？

群体扩张和多重合并都会产生过量的单例，未能考虑群体历史会严重偏倚所推断的多重合并模型 [55, 57]。尽管时间变换 Λ-溯祖已被构造为具有任意时间变换的 Cannings 模型的极限 [56]，但一篇 2014 年的综述指出，大多数统计检验是在 Kingman 溯祖下开发的 [59]。针对这一难题，已有若干方法提出。当分离位点足够多时，使用归一化位点频率谱的近似似然、最小距离统计量和 ABC 可以区分指数或代数增长与多重合并溯祖 [55]，时间非齐次 psi-溯祖下的近似似然框架则能从全基因组数据联合估计溯祖和增长参数 [57]。多位点数据同样可以区分群体扩张与多重合并溯祖 [116]。MMC-ABC 在 Ψ-溯祖下联合推断群体历史和选择，并应用于甲型流感演化实验 [118]。SMβC 把 MSMC 计算扩展到 Beta-溯祖，支持以 ARG 或序列数据作为输入，目前适用于较小规模的同时分析样本 [119]。常规应用仍需要可扩展的推断工具，在全基因组范围内联合估计多重合并参数、群体历史和选择 [57, 58, 119]。

### 5.10.5 如何为克隆和部分自交生物构建谱系？

部分自交可以通过重新标度参数纳入中性祖先重组图，预测出比随机交配下更广泛的连锁不平衡 [60]。兼性有性生殖的二倍体则复杂得多。除简单情形外，目前对这类生物所知甚少；当有性生殖罕见时，基因转换成为降低个体内多样性的重要力量，并可能减弱或完全逆转罕见有性生殖的预期基因组特征 [61]。如今，解析两样本溯祖时间和多样本溯祖算法已经可以容纳兼性有性生殖、基因转换、自交、群体细分以及有性生殖速率的异质性 [61]。未来还需发展综合谱系重建方法，将部分自交、兼性有性生殖、基因转换和体细胞突变联合纳入同一模型 [60, 61, 62]。

## 图

![图 5.1](../figures/ch05/published/chikhi2018_fig1.jpg)

**图 5.1.** 大小恒定的一维和二维踏脚石模型的推断群体大小变化（IICR）。a 和 b 中两条基因取自同一个 deme；c 和 d 中取自不同 deme。a、c：一维模型；b、d：二维模型。各图同时给出可比的 n 岛模型（模拟与理论 IICR）作对照。原样转载自 Chikhi L, Rodríguez W, Grusea S, et al. (2018) The IICR (inverse instantaneous coalescence rate) as a summary of genomic diversity: insights into demographic inference and model choice. *Heredity* 120:13–24, Figure 1. https://doi.org/10.1038/s41437-017-0005-6。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 5.2](../figures/ch05/fig05_2_coalescent_times_sfs_sim.png)

**图 5.2.** (a) 20,000 棵模拟溯祖树中 n = 10 时到最近共同祖先的时间；虚线为期望值 2(1 − 1/n)。(b) 按衍生等位基因计数划分的分离位点比例：恒定大小，对比最近 0.5 个 2N 代单位内群体大十倍；点为与 1/i 成正比的中性期望。模拟；由 [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py) 生成。

![图 5.3](../figures/ch05/fig05_3_coalescent_assumptions_schematic.png)

**图 5.3.** 标准溯祖的假设，以及每一项不成立时看到的现象。示意图；由 [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py) 生成。

![图 5.4](../figures/ch05/fig05_4_kingman_waiting_times.png)

**图 5.4.** 以 2N 代为单位的 Kingman 期望。(a) 样本 n = 10 时，还剩 k 条谱系的期望等待时间 E[T_k] = 2/(k(k−1))。这些等待时间之和为 E[T_MRCA] = 1.80，最后一段等待为 1.00。(b) E[T_MRCA] = 2(1 − 1/n) 与 E[T_total] = 2 Σ_{i=1}^{n−1} 1/i 随样本量的变化。虚线标出 2，即 E[T_MRCA] 的极限。点标出 n = 10，此时 E[T_MRCA] = 1.80，E[T_total] = 5.66。由 [`scripts/fig05_4_kingman_waiting_times.py`](../scripts/fig05_4_kingman_waiting_times.py) 生成。

![图 5.5](../figures/ch05/fig05_5_iicr_demography_structure.png)

**图 5.5.** 群体大小变化和结构下的两两逆瞬时溯祖速率（IICR）。时间以 2 N_0 代为单位向过去推进。(a) 恒定群体、t = 0.5 到 t = 1.0 之间相对大小为 0.2 的瓶颈，以及 N(t)/N_0 = exp(−t) 的扩张，三者的相对大小 N(t)/N_0。(b) 这三种随机交配历史的两两 IICR，以及大小恒定、标度迁移率 M = 4Nm = 1、两条抽样谱系起初位于同一 deme 的两个 deme。在随机交配情形中，IICR 等于相对大小。岛模型的 IICR 从 t = 0 时的 1.00 上升到 t = 1 时的 2.13 和 t = 4 时的 2.62，尽管 deme 大小不变。岛模型曲线由脚本计算，不是对图 5.1 的重绘。由 [`scripts/fig05_5_iicr_demography_structure.py`](../scripts/fig05_5_iicr_demography_structure.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 5.7](../figures/external/GAP_ch05_incomplete_lineage_sorting_gene_tree_species_tree.png)

**图 5.7.** 不完全谱系分选（ILS）：基因树的拓扑与物种树不一致。 作者：Sun Jiao (Interaccoonale)。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Incomplete_Lineage_Sorting.svg（由 SVG 渲染）。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 5.8](../figures/external/SCH_ch05_arg_recombination_events.png)

**图 5.8.** 祖先重组图（ARG）中重组事件的示例。 原样转载自人类祖先模拟与推断的 ARG 方法综述，*Frontiers in Bioinformatics* 6:1878981 (2026), Figure 2. https://doi.org/10.3389/fbinf.2026.1878981。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 5.9](../figures/external/singer2025_fig2_arg_benchmark_tmrca.png)

**图 5.9.** SINGER 与 ARGweaver、Relate、tsinfer+tsdate 在模拟数据上的比较，包括推断的两两溯祖时间与真实值的对照。 原样转载自 Deng Y, Nielsen R, Song YS (2025) Robust and accurate Bayesian inference of genome-wide genealogies for hundreds of genomes. *Nature Genetics* 57:2124–2135, Fig. 2. https://doi.org/10.1038/s41588-025-02317-9。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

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
73. Griffiths RC, Marjoram P (1996) Ancestral Inference from Samples of DNA Sequences with Recombination. *Journal of Computational Biology* 3:479-502. https://doi.org/10.1089/cmb.1996.3.479
74. Wiuf C, Hein J (1999) Recombination as a Point Process along Sequences. *Theoretical Population Biology* 55:248-259. https://doi.org/10.1006/tpbi.1998.1403
75. Marjoram P, Wall JD (2006) Fast "coalescent" simulation. *BMC Genetics* 7:16. https://doi.org/10.1186/1471-2156-7-16
76. Chen GK, Marjoram P, Wall JD (2009) Fast and flexible simulation of DNA sequence data. *Genome Research* 19:136-142. https://doi.org/10.1101/gr.083634.108
77. Nordborg M, Tavaré S (2002) Linkage disequilibrium: what history has to tell us. *Trends in Genetics* 18:83-90. https://doi.org/10.1016/S0168-9525(02)02557-X
78. Pybus OG, Rambaut A, Harvey PH (2000) An Integrated Framework for the Inference of Viral Population History From Reconstructed Genealogies. *Genetics* 155:1429-1437. https://doi.org/10.1093/genetics/155.3.1429
79. Drummond AJ, Rambaut A, Shapiro B, et al. (2005) Bayesian Coalescent Inference of Past Population Dynamics from Molecular Sequences. *Molecular Biology and Evolution* 22:1185-1192. https://doi.org/10.1093/molbev/msi103
80. Gutenkunst RN, Hernandez RD, Williamson SH, et al. (2009) Inferring the Joint Demographic History of Multiple Populations from Multidimensional SNP Frequency Data. *PLOS Genetics* 5:e1000695. https://doi.org/10.1371/journal.pgen.1000695
81. Excoffier L, Dupanloup I, Huerta-Sánchez E, et al. (2013) Robust Demographic Inference from Genomic and SNP Data. *PLOS Genetics* 9:e1003905. https://doi.org/10.1371/journal.pgen.1003905
82. Schiffels S, Wang K (2020) MSMC and MSMC2: The Multiple Sequentially Markovian Coalescent. *Methods in Molecular Biology* 2090:147-166. https://doi.org/10.1007/978-1-0716-0199-0_7
83. Palamara PF, Lencz T, Darvasi A, et al. (2012) Length Distributions of Identity by Descent Reveal Fine-Scale Demographic History. *The American Journal of Human Genetics* 91:809-822. https://doi.org/10.1016/j.ajhg.2012.08.030
84. Bhaskar A, Wang YXR, Song YS (2015) Efficient inference of population size histories and locus-specific mutation rates from large-sample genomic variation data. *Genome Research* 25:268-279. https://doi.org/10.1101/gr.178756.114
85. Notohara M (1990) The coalescent and the genealogical process in geographically structured population. *Journal of Mathematical Biology* 29:59-75. https://doi.org/10.1007/BF00173909
86. Nordborg M (1997) Structured Coalescent Processes on Different Time Scales. *Genetics* 146:1501-1514. https://doi.org/10.1093/genetics/146.4.1501
87. Wakeley J (1998) Segregating Sites in Wright's Island Model. *Theoretical Population Biology* 53:166-174. https://doi.org/10.1006/tpbi.1997.1355
88. Wilkinson-Herbots HM (1998) Genealogy and subpopulation differentiation under various models of population structure. *Journal of Mathematical Biology* 37:535-585. https://doi.org/10.1007/s002850050140
89. Pamilo P, Nei M (1988) Relationships between gene trees and species trees. *Molecular Biology and Evolution* 5:568-583. https://doi.org/10.1093/oxfordjournals.molbev.a040517
90. Maddison WP (1997) Gene Trees in Species Trees. *Systematic Biology* 46:523-536. https://doi.org/10.1093/sysbio/46.3.523
91. Degnan JH, Rosenberg NA (2009) Gene tree discordance, phylogenetic inference and the multispecies coalescent. *Trends in Ecology & Evolution* 24:332-340. https://doi.org/10.1016/j.tree.2009.01.009
92. Rannala B, Yang Z (2003) Bayes Estimation of Species Divergence Times and Ancestral Population Sizes Using DNA Sequences From Multiple Loci. *Genetics* 164:1645-1656. https://doi.org/10.1093/genetics/164.4.1645
93. Edwards SV (2009) Is a new and general theory of molecular systematics emerging? *Evolution* 63:1-19. https://doi.org/10.1111/j.1558-5646.2008.00549.x
94. Liu L, Yu L, Edwards SV (2010) A maximum pseudo-likelihood approach for estimating species trees under the coalescent model. *BMC Evolutionary Biology* 10:302. https://doi.org/10.1186/1471-2148-10-302
95. Mirarab S, Reaz R, Bayzid MS, et al. (2014) ASTRAL: genome-scale coalescent-based species tree estimation. *Bioinformatics* 30:i541-i548. https://doi.org/10.1093/bioinformatics/btu462
96. Zhang C, Rabiee M, Sayyari E, et al. (2018) ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees. *BMC Bioinformatics* 19:153. https://doi.org/10.1186/s12859-018-2129-y
97. Kubatko LS, Degnan JH (2007) Inconsistency of Phylogenetic Estimates from Concatenated Data under Coalescence. *Systematic Biology* 56:17-24. https://doi.org/10.1080/10635150601146041
98. Sagitov S (1999) The general coalescent with asynchronous mergers of ancestral lines. *Journal of Applied Probability* 36:1116-1125. https://doi.org/10.1239/jap/1032374759
99. Schweinsberg J (2000) Coalescents with Simultaneous Multiple Collisions. *Electronic Journal of Probability* 5:1-50. https://doi.org/10.1214/EJP.v5-68
100. Durrett R, Schweinsberg J (2005) A coalescent model for the effect of advantageous mutations on the genealogy of a population. *Stochastic Processes and their Applications* 115:1628-1657. https://doi.org/10.1016/j.spa.2005.04.009
101. Birkner M, Blath J (2008) Computing likelihoods for coalescents with multiple collisions in the infinitely many sites model. *Journal of Mathematical Biology* 57:435-465. https://doi.org/10.1007/s00285-008-0170-6
102. Hedgecock D, Pudovkin AI (2011) Sweepstakes Reproductive Success in Highly Fecund Marine Fish and Shellfish: A Review and Commentary. *Bulletin of Marine Science* 87:971-1002. https://doi.org/10.5343/bms.2010.1051
103. Eldon B (2020) Evolutionary Genomics of High Fecundity. *Annual Review of Genetics* 54:213-236. https://doi.org/10.1146/annurev-genet-021920-095932
104. Árnason E, Halldórsdóttir K (2015) Nucleotide variation and balancing selection at the Ckma gene in Atlantic cod: analysis with multiple merger coalescent models. *PeerJ* 3:e786. https://doi.org/10.7717/peerj.786
105. Birkner M, Blath J, Eldon B (2013) Statistical Properties of the Site-Frequency Spectrum Associated with Λ-Coalescents. *Genetics* 195:1037-1053. https://doi.org/10.1534/genetics.113.156612
106. Fearnhead P, Donnelly P (2001) Estimating Recombination Rates From Population Genetic Data. *Genetics* 159:1299-1318. https://doi.org/10.1093/genetics/159.3.1299
107. McVean G, Awadalla P, Fearnhead P (2002) A Coalescent-Based Method for Detecting and Estimating Recombination From Gene Sequences. *Genetics* 160:1231-1241. https://doi.org/10.1093/genetics/160.3.1231
108. Li N, Stephens M (2003) Modeling Linkage Disequilibrium and Identifying Recombination Hotspots Using Single-Nucleotide Polymorphism Data. *Genetics* 165:2213-2233. https://doi.org/10.1093/genetics/165.4.2213
109. Rasmussen MD, Hubisz MJ, Gronau I, et al. (2014) Genome-Wide Inference of Ancestral Recombination Graphs. *PLOS Genetics* 10:e1004342. https://doi.org/10.1371/journal.pgen.1004342
110. Mirzaei S, Wu Y (2017) RENT+: an improved method for inferring local genealogical trees from haplotypes with recombination. *Bioinformatics* 33:1021-1030. https://doi.org/10.1093/bioinformatics/btw735
111. Wong Y, Ignatieva A, Koskela J, et al. (2024) A general and efficient representation of ancestral recombination graphs. *Genetics* 228:iyae100. https://doi.org/10.1093/genetics/iyae100
112. Tellier A, Laurent SJY, Lainer H, et al. (2011) Inference of seed bank parameters in two wild tomato species using ecological and genetic data. *Proceedings of the National Academy of Sciences* 108:17052-17057. https://doi.org/10.1073/pnas.1111266108
113. Strütt S, Sellinger T, Glémin S, et al. (2023) Joint inference of evolutionary transitions to self-fertilization and demographic history using whole-genome sequences. *eLife* 12:e82384. https://doi.org/10.7554/eLife.82384
114. Frost SDW, Volz EM (2010) Viral phylodynamics and the search for an ‘effective number of infections’. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:1879-1890. https://doi.org/10.1098/rstb.2010.0060
115. Menardo F, Gagneux S, Freund F (2021) Multiple Merger Genealogies in Outbreaks of Mycobacterium tuberculosis. *Molecular Biology and Evolution* 38:290-306. https://doi.org/10.1093/molbev/msaa179
116. Koskela J (2018) Multi-locus data distinguishes between population growth and multiple merger coalescents. *Statistical Applications in Genetics and Molecular Biology* 17:20170011. https://doi.org/10.1515/sagmb-2017-0011
117. Freund F, Kerdoncuff E, Matuszewski S, et al. (2023) Interpreting the pervasive observation of U-shaped Site Frequency Spectra. *PLOS Genetics* 19:e1010677. https://doi.org/10.1371/journal.pgen.1010677
118. Sackman AM, Harris RB, Jensen JD (2019) Inferring Demography and Selection in Organisms Characterized by Skewed Offspring Distributions. *Genetics* 211:1019-1028. https://doi.org/10.1534/genetics.118.301684
119. Korfmann K, Sellinger TPP, Freund F, et al. (2024) Simultaneous Inference of Past Demography and Selection from the Ancestral Recombination Graph under the Beta Coalescent. *Peer Community Journal* 4:e33. https://doi.org/10.24072/pcjournal.397
120. Mahmoudi A, Koskela J, Kelleher J, et al. (2022) Bayesian inference of ancestral recombination graphs. *PLOS Computational Biology* 18:e1009960. https://doi.org/10.1371/journal.pcbi.1009960
