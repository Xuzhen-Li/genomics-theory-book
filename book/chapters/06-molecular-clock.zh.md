# 第 6 章 分子钟

**地位：部分验证。** 就同一基因和相关谱系而言，分子分化大致随时间按比例积累，分子定年由此可行。严格且普适的分子钟已被否定。替代速率因基因、谱系和生活史而异，替代计数常比泊松过程更为分散，表观速率还会随测量的时间尺度变化。现代定年因此依赖宽松分子钟与审慎校准。植物证据提示，世代时间与生长方式共同影响每年速率，具体机制仍在研究中。

本仓库相关条目：[molecular-clock](../../theories/molecular-clock/THEORY.md)、[ohta-1972-population-size-rate](../../theories/ohta-1972-population-size-rate/THEORY.md)、[kimura-ohta-1971-polymorphism-phase](../../theories/kimura-ohta-1971-polymorphism-phase/THEORY.md)、[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)。

## 6.1 内容与历史

### 6.1.1 理论的陈述

20 世纪 60 年代初，细胞色素 c 等蛋白质序列的跨物种比较提示，两物种间氨基酸差异数随分化时间增加 [1]。1962 年，Zuckerkandl 和 Pauling 比较血红蛋白链，按大致恒定的氨基酸变化速率估算了 α 珠蛋白与 β 珠蛋白重复的年代 [83]。1965 年，分子钟假说正式提出。两人论证，许多氨基酸替代大体不改变结构和功能，能够随时间积累 [84]，并将分子视作进化历史的文献，用以构建分子系统发育 [2]。纤维蛋白肽序列同样表明，哺乳动物间的差异随分类距离增加 [123]；免疫学距离则被用于给出人科进化的时间尺度 [122]。此后，Fitch 和 Margoliash 用细胞色素 c 序列构建系统发育树，把序列差异当作分化的记录 [136]。

Kimura 经测算指出，哺乳动物的核苷酸替代速率极高，其中大量突变必定是中性的，否则有利替代带来的替代负荷将无法承受 [32]。1969 年，他从群体遗传学重述了分子进化速率：中性条件下的替代速率等于中性突变率，且与群体大小无关 [134]。太田和木村进一步指出，不同谱系间氨基酸替代速率的均一性，与中性或极轻微有害突变的随机固定相容 [3]。在严格中性下，替代速率等于单位时间的中性突变率。分子钟由此获得理论基础（第 3 章）。按 dos Reis 等的概括，该假说认定分子进化速率在时间上和物种间恒定，从而能够估计分化的地质年代 [38]。Kumar 和 Hedges 则将分化时间估计方法归为四代，涵盖 20 世纪 60 至 80 年代的严格分子钟，直至分支特异的速率变异 [39]。

### 6.1.2 历史与关键论文

Bromham 和 Penny 概述了中性理论如何解释速率恒定性，并列出理论预测的速率变异来源 [4]。Kumar 回顾了四十年来分子钟作为时间尺度工具以及进化速率、突变率零模型的应用 [5]。Ho 后来综述了分子钟如何从严格速率假设，演变为允许速率在谱系间和时间尺度间变化的一组模型 [129]。早期理论工作将分子速率与中性和近中性进化联系起来：Kimura 考察了分子水平上的进化速率 [32]，King 和 Jukes 提出非达尔文进化 [33]，Kimura 和 Ohta 将蛋白质多态性视为分子进化的一个阶段 [35]。Ohta 随后提出，具有不同选择强度的近中性突变在分布于较少变化环境中的较小群体中替代更快 [36]，并考察了轻微有害突变体的替代 [37]。实证检验很快动摇了恒定假设。Langley 和 Fitch 在四种蛋白质的系统发育树上检验了分子进化速率的恒定性，否定了恒定速率的泊松模型 [34]。Gillespie 和 Langley 随后追问进化速率是否真的可变，把平均速率的改变与围绕恒定均值的额外方差区分开 [135]。

在等长谱系上，严格的泊松分子钟预测替代数的离散指数 R = Var / Mean 等于 1。实际数据常偏离这一预期。R 大于 1 即定义了过离散分子钟（图 6.3）。Gillespie 论证，分子钟表面上的恒定性可能是单个氨基酸进化缓慢造成的假象，并认为蛋白质进化呈阵发式：短暂的快速变化之后是长期的缓慢变化 [85]。他随后将分子钟刻画为滴答速率随机变化的泊松过程，得出结论称变化环境中的自然选择同样能产生阵发格局 [86, 88]。校正谱系效应后，他估计哺乳动物三个目的 20 个位点上，替换替代的平均 R 为 7.75，沉默替代的平均 R 为 3.3 [87]。针对过离散现象，Takahata 建立了中性突变率本身波动的过离散分子钟模型 [91]，Cutler 综述了 R > 1 的平稳与非平稳解释 [92]。Ohta 则在近中性理论框架下，分别考察了同义替代和非同义替代的世代时间效应 [89, 90]。

## 6.2 预测

### 6.2.1 线性

对给定基因，两谱系间替代数的期望随分化时间线性增加，最严格模型下的方差服从泊松过程（图 6.2a）。速率恒定的泊松过程满足 R = 1。严格分子钟可通过两种途径失效：一是平均速率在谱系之间不同，二是即使平均速率恒定，方差仍大于均值 [92, 135]。阵发式的爆发会抬高方差，无需长期均值发生持久改变 [85, 86]。

### 6.2.2 世代时间

若突变主要在生殖系 DNA 复制时产生，世代时间短的谱系每年进化应更快，同义位点尤其如此 [6]。Ohta 预测，世代时间效应在同义替代上强于非同义替代，因为轻微有害的氨基酸变化在常与长世代相伴的较小群体中更易固定，从而部分抵消每年较低的突变输入 [89, 90]。代谢假说提供了另一思路。Gillooly 等通过单位质量代谢能量，将核苷酸替代速率与体型和温度联系起来 [44]。Martin 和 Palumbi 亦发现，动物线粒体 DNA 速率与体型、代谢率和世代时间相关 [121]。

![图 6.5](../figures/ch06/fig06_5_generation_time_vs_time_clock_plants.png)

**图 6.5. 植物中的世代时间分子钟与绝对时间分子钟。** 同一条 100 年绝对时间轴上，三种植物生活史的突变积累。(a) 一年生草本的世代时间约 1 年。每世纪完成约 100 个有性世代。每年频繁的生殖系 DNA 复制使复制驱动的突变每年快速积累，因此年均替代速率更快（明显的世代时间效应）[6, 16, 17]。(b) 长寿乔木的世代时间约为 20–50 年，每世纪只完成约 2–5 个有性世代。但体细胞突变仍会随绝对时间在茎尖分生组织中积累，枝条上的体细胞变异可以进入配子和种子，因此年均速率低于一年生草本，而每一世代的突变率更高 [21, 24]。(c) 无性繁殖的多年生植物，例如葡萄（Vitis vinifera）的一个克隆，不经过任何有性世代，但体细胞突变仍以杂合状态随绝对时间积累，产生果色芽变等品种内体细胞变异 [27]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [6, 16, 17, 21, 24, 27]。

### 6.2.3 群体大小

按近中性理论，轻微有害替代在小群体中固定更快，非同义速率应比同义速率更依赖 Ne [3]。这一预测得到了实证支持。在 70 组岛屿与大陆的比较中，岛屿谱系的非同义与同义替代比率显著更高，尽管总体速率没有显著差异 [46]。Bedford 等同样发现，蛋白质分子钟的过离散在哺乳动物中强于果蝇或酵母，在 X 连锁基因上强于常染色体基因，并将其归因于较小的有效群体大小 [93]。

### 6.2.4 校准

如果分子钟成立，一个年代可靠的节点就能确定速率并推算其他所有节点的年代。实际校准面临多重限制。Parham 等提出了论证化石校准的最佳实践 [42]，Warnock 等表明贝叶斯后验年代对校准先验敏感 [43]。化石仅给出类群的最小年代，无法确定分歧的确切日期，校准因此必须写成界限或概率分布，不能设为固定点 [128, 112]。dos Reis 和 Yang 表明，即使采用基因组规模的数据，后验年代依然对校准先验和宽松分子钟模型敏感 [110]。此外，少数世代上测得的速率包含纯化选择日后会清除的突变，物种间测得的速率才更接近长期替代速率。严格分子钟原本预测同一速率可从系谱搬到深层系统发育，时间依赖的速率估计却不支持这一预测：表观速率随校准年代增加而下降（图 6.4）[19, 49]。

## 6.3 支持证据

### 6.3.1 近似分子钟确实存在

在许多基因和类群中，分子分化确实随时间增加，分子钟因此仍可用作定年工具与零模型 [4, 5]。早期蛋白质比较已给出佐证。血红蛋白、细胞色素 c 和纤维蛋白肽的数据表明，在同一种蛋白质和同一分类群内，序列差异能够跟踪分化时间 [1, 83, 123]。

### 6.3.2 宽松分子钟有效

允许速率沿树演化的模型使不假设等速率的定年得以实现：速率本身演化的贝叶斯模型 [7]、速率的惩罚似然平滑 [8]、在速率和校准不确定时同时估计树和年代的宽松系统发育 [9]，以及使用多个位点和软化石边界的贝叶斯定年 [10]。其中，自相关与非相关是两条主线。Thorne、Kishino 和 Painter 建立了速率的进化速率模型，使相邻分支的速率相关 [7]；Kishino、Thorne 和 Bruno 检验了这一自相关方法 [106]，Thorne 和 Kishino 又将其扩展到多个位点 [107]。Drummond 等则提出非相关宽松分子钟，其中包括非相关对数正态模型（UCLN），并在三个大型数据集中未发现显著的速率自相关 [9]。此后，Drummond 和 Suchard 提出贝叶斯随机局部钟，将共享速率赋予成组分支，无需每一分支独立抽取速率 [109]；Rannala 和 Yang 在阵发分子钟下估计了物种形成时间 [108]。在方法评估方面，Ho 和 Duchêne 比较了这些模型及其选择策略 [11]；Lepage 等在三个蛋白质数据集上发现，自相关的 CIR 和对数正态模型优于非相关模型 [41]；Ho 也综述了速率自相关检验如何影响相关钟与非相关钟之间的取舍 [129]。

### 6.3.3 直接测得的突变率

突变积累系直接给出每代速率。在拟南芥（*Arabidopsis thaliana*）中，五个单粒传 30 代的品系测得每位点每代 7 × 10⁻⁹ 个碱基替代，多数为 G:C 到 A:T 转换 [12]；另一项 25 代后的研究给出 6.95 × 10⁻⁹，且突变在转座元件和着丝粒区更频繁 [13]。拟南芥、水稻和蜜蜂的亲本与子代测序表明，杂合子中的突变率约为纯合子的 3.5 倍 [52]。在 *A. thaliana* 中，基因体内的突变频率降低了一半，必需基因中则降低了三分之二 [54]。桃树低杂合度杂交的亲本与子代测序测得每碱基对每代 7.77 × 10⁻⁹ 个点突变，与拟南芥相近；因桃的世代更长，折算后的每年速率更低 [99]。

### 6.3.4 植物定年实例

贝叶斯分子钟定年将葡萄科蛇葡萄（*Ampelopsis*）类群的冠群定在 41.2 Ma（95% HPD 23.4–61.0 Ma）[14]，全叶绿体基因组也被用于解析葡萄属（*Vitis*）内的关系 [15]。更大尺度的研究聚焦被子植物起源。Magallón 等利用覆盖 87% 被子植物科的五个标记和 137 个校准点，估计被子植物冠群年代为早白垩世 [82]。Smith、Beaulieu 和 Donoghue 将非相关宽松分子钟用于开花植物，所得起源年代早于部分严格分子钟分析 [117]。不过，Barba-Montoya 等表明，被子植物的时间尺度仍对化石校准的表示方式敏感 [118]。

## 6.4 反面证据与难点

### 6.4.1 谱系效应

Wu 和 Li 发现，啮齿类的替代速率高于人类，同义位点的差异大于非同义位点，较短的世代时间提供了简单解释 [6]。Ohta 在 17 个哺乳动物基因中得到同样的对照：世代时间效应在同义替代上强于非同义替代，且灵长类谱系中被接受的氨基酸替代比例约为啮齿类谱系的两倍 [89]。扩展至 49 个基因后，平均格局再次支持同义位点上更强的世代时间效应，同义和非同义替代的离散指数仍均超过泊松期望 [90]。同类效应也见于无脊椎动物。Thomas 等在无脊椎动物中发现分子进化速率存在世代时间效应 [120]。在哺乳动物中，Nabholz、Glémin 和 Galtier 报道线粒体突变率相差约两个数量级，体重、寿命和雌性性成熟年龄解释了其中一部分变异 [133]。

### 6.4.2 植物生活史

在五个大的被子植物类群中，乔木和灌木的分子进化速率一致低于相关草本，草本的速率方差也更大 [16]。单基因比较印证了这一差距。Gaut 等发现，棕榈在核基因 *Adh* 同义位点上的进化慢于禾草，与棕榈较慢的质体 *rbcL* 速率平行：棕榈为每同义位点每年 2.61 × 10⁻⁹ 个替代，禾草 *Adh* 约快 2.5 倍 [94]。Andreasen 和 Baldwin 发现 *Sidalcea* 的一年生与多年生谱系速率不等 [95]。Kay、Whittall 和 Hodges 汇编了被子植物中 28 个独立校准的核核糖体 ITS 速率，范围为每位点每年 0.38 × 10⁻⁹ 至 8.34 × 10⁻⁹ 个替代，草本谱系的平均速率几乎是木本植物的两倍 [96]。Yue 等比较拟南芥、蒺藜苜蓿、葡萄和毛果杨后发现，两个一年生物种在多数核基因和叶绿体基因上速率更高，同义位点和非同义位点皆然 [97]。跨大类群看，De La Torre 等报道裸子植物的分子进化慢于开花植物 [119]；Gaut 等概述了位点、基因和植物谱系间的速率变异，指出多年生植物比一年生植物进化慢 [17]。在机制分析方面，Lanfear 等介绍了测量速率及其与物种性状相关性的方法 [18]，并在 138 个开花植物科中表明植株高度解释了约五分之一的谱系间速率变异，据此提出有丝分裂速率假说 [48]。

### 6.4.3 时间依赖性

Ho 等发现，短时间尺度估计的速率高于长期速率，跨时间尺度外推因而无效，影响波及群体、驯化和保护研究 [19]。在鸟类和灵长类线粒体数据中，表观速率从较高的短期水平回落至较低的长期水平，下降大体在约 100 万至 200 万年内完成，作者将其主要归因于纯化选择 [19]。后续分析支持速率估计的时间依赖性 [101]，基于古 DNA 序列估计的速率同样高于长期系统发育水平 [102]。多篇综述总结了动物、细菌和病毒中的时间依赖速率 [49, 50]；针对 239 个后生动物线粒体速率估计值的荟萃分析表明，速率与年代之间的负相关在广泛的时间范围内持续存在 [51]。病毒呈现了同样的趋势。时间依赖偏倚妨碍了对病毒进化动态的估计 [103]；Aiewsakun 和 Katzourakis 在病毒类群中记录到同样的速率下降 [104]；Ghafari 等则用进化速率不同的位点相继饱和，解释了斜率为 −0.65 的幂律速率衰减 [105]。Ho 和 Larson 总结了实际后果：在一个时间尺度上校准的分子钟，不能原样搬到另一个时间尺度 [100]。

### 6.4.4 校准冲突

Scally 和 Durbin 讨论了直接测得的人类突变率低于预期这一发现，分析其如何改变人类进化的时间尺度 [20]。系谱或突变积累速率与系统发育速率测量的是不同对象。两类速率不可混为一谈。在化石校准方面，Warnock 等表明事后交叉验证可能选出错误的校准点，多个校准点组合后有效时间先验也会随之变化 [43]。Ho 和 Phillips 强调，校准不确定性必须在分析中保留，不能压缩成单一年代 [113]。校准先验的形式直接影响结果：Warnock、Yang 和 Donoghue 发现校准分布的形状会改变后验年代 [114]，Inoue、Donoghue 和 Yang 表明硬边界、软边界和截断分布会从同一批化石给出不同的后验时间 [112]，Barba-Montoya、dos Reis 和 Yang 则比较了将化石校准转化为时间先验的不同策略 [115]。在灵长类中，dos Reis 等发现宽松分子钟的选择和校准策略都会移动分化年代 [116]。即便采用基因组规模的数据，dos Reis、Thawornwattana 等仍表明校准和速率模型会留下定年不确定性的下限 [111]。Langergraber 等还发现，野生黑猩猩和大猩猩的世代时间长于分子定年中常用的数值，这会把大猿和人类的分化时间推得更早 [132]。

### 6.4.5 严格分子钟在实践中被否定

Drummond 等将严格分子钟和无钟的无根树视作两个生物学上不现实的极端，认为真实进化介于二者之间 [9]。更早之前，Langley 和 Fitch 已考察了分子进化速率的恒定性 [34]。即便计入谱系效应，过离散依然存在 [87]，且过离散的程度在酵母、果蝇和哺乳动物之间各不相同 [93]。严格分子钟在实践中难以成立。在这类数据上假定严格分子钟做定年分析，即使平均速率有用，也会低估不确定性。

## 6.5 地位与理由

### 6.5.1 地位标签及其理由

**部分验证。** 分子分化随时间积累，校准可靠时，宽松分子钟定年是可靠的工具 [9, 10, 11]。严格分子钟则不成立。速率随谱系、生活史和时间尺度变化 [6, 16, 19]，替代计数相对于泊松分子钟也常常过离散 [34, 87, 93]。植物中的情形尚未明朗，突变究竟跟随世代、细胞分裂还是绝对时间还不清楚，近年的树木数据指向不同方向（6.6 节）。从其他物种借用每年速率时，必须将其作为假设明确说明。

### 6.5.2 什么结果会改变判断

若要将判断由部分验证改为被否定，需要证明即使校正突变饱和之后，同一基因、同一类群内的分子分化与时间依然没有关系（6.7.4 节）。严格普适分子钟已无回归可能。跨谱系、生活史和时间尺度记录到的速率变异已经排除了这一假说 [6, 16, 19, 60]。反过来看，如果第三代和第四代方法在大型系统发育树上得到检验，并表明对先验误设具有稳健性 [39]，同时化石校准经过事前论证与忠实执行 [42, 43]，且定年模型纳入性别特异的生活史和突变谱偏移 [45, 63]，对宽松分子钟定年的信心就会提高。若用于某一节点的速率恰好测自同一时间尺度，所得年代也会更可靠 [19, 49, 100]。

## 6.6 植物、作物与葡萄

### 6.6.1 长寿树木

一棵 234 年的栎树仅带有少数固定的体细胞单核苷酸变异，其出现顺序可沿嵌套枝条追踪，说明茎尖分生组织干细胞受到良好保护 [21]。在一棵两根主干独立演化 330 年的毛果杨（*Populus trichocarpa*）中，每年的体细胞突变率和表观突变率低于一年生植物 [22]。一棵比拟南芥大 100 倍的桉树（*Eucalyptus*），每代突变率只高十倍 [23]。发育隔离提供了部分线索。腋芽分生组织（axillary meristem）仅经历 7–9 次细胞分裂即被早期分离留出 [77]。20 棵老龄北美云杉（*Picea sitchensis*）显示，其单代体细胞突变率为每碱基对 2.7 × 10⁻⁸，但每年速率很低 [78]。在桃中，与拟南芥相近的每代突变率因世代时间更长，同样对应更低的每年速率 [99]。

### 6.6.2 时间还是生长？

在两种娑罗双属（*Shorea*）树木中，每米生长的体细胞突变率在生长较慢的物种中是生长较快物种的 3.7 倍，因而每年速率相同，作者认为体细胞突变随绝对时间积累 [24]。Johannes 整合树木研究，发现每年速率与世代时间成反比（μY ∝ G⁻¹），与哺乳动物的幂律相同 [25]。两项结果并不严格冲突。前者比较生长速度，后者比较世代时间，但它们指向不同的每年分子钟（图 6.2b）。在拟南芥中，Watson 等发现生殖系 DNA 复制次数及传递给子代的体细胞突变，几乎与营养生长寿命无关 [98]。这一结果支持该一年生植物的每代生殖系分子钟，却不足以判定长寿树木跟随的是年份、世代还是细胞分裂。

### 6.6.3 同一植株内部

Wang 等测序了八个物种不同组织的 754 个基因组，发现多年生植物茎尖分生组织单位时间的突变积累慢于根，一年生植物则没有这种差异（图 6.1）[26]。同一植株内速率也并不均一。Schoen 和 Schultz 指出，体细胞突变的积累取决于机体内选择、细胞分裂次数和茎尖分生组织结构 [79]。

### 6.6.4 葡萄克隆

克隆在几百年繁殖中积累体细胞突变。在霞多丽中，1,620 个标记可区分 15 个克隆 [27]；15 个仙粉黛克隆中，体细胞突变分别积累于单个克隆和部分克隆 [28]；23 个黑比诺克隆检出的体细胞变异（67,277 个 SNP 和 4,037 个结构变异）以稀有变异为主并在编码区减少，约 12% 的基因组位于长纯合片段 [29]。Carrier 等发现，转座元件是葡萄（*Vitis vinifera*）体细胞多态的主要原因 [131]。Zhou 等指出，葡萄中虽存在针对结构变异的强烈纯化选择，结构变异仍会在克隆谱系中以隐性杂合子形式积累 [81]。这些变异度量克隆时间，与有性世代无关。Yue 等将葡萄列入多年生模式植物，其核基因和叶绿体速率均低于一年生模式植物拟南芥和蒺藜苜蓿 [97]。

### 6.6.5 驯化定年

葡萄驯化年代 [30, 31] 取决于所选的每代突变率和世代时间。参数选择直接影响结论。用一年生植物的每代速率搭配短世代时间，得到的年代可能与用树木参数得出的相差很远，分析时必须报告两者并展示其影响。Myles 等依据大型基因分型面板描述了葡萄的遗传结构和驯化历史 [130]。驯化历史本身也存争议：204 个 *Vitis vinifera* 基因组支持西亚单一驯化并伴随欧洲野生渗入 [80]，3,525 份种质则支持约 11,000 年前的双重驯化 [31]。

## 6.7 用公开数据检验

### 6.7.1 数据

检验需用到两类公开数据。定年分析采用具备化石校准类群的编码序列或叶绿体基因组；速率方面则使用已发表的突变积累或体细胞突变数据 [12, 13, 22]。

### 6.7.2 工具

常用定年工具涵盖两类框架。贝叶斯方法包括 BEAST 类宽松分子钟 [9, 124]、BEAST 2 [125] 与 PAML 中的 MCMCTree [10, 126]，惩罚似然法则包括 r8s 和 treePL [8, 127]。

### 6.7.3 分析

分析分四步进行。(1) 拟合严格和宽松分子钟，用边际似然比较。(2) 检查速率与生活史（草本与木本）的关系 [16]。(3) 逐个加入和去掉校准点定年，找出冲突。(4) 对群体层面的定年，展示年代如何随合理的突变率和世代时间变化。脚本 [`scripts/ch06_molecular_clock_figures.py`](../scripts/ch06_molecular_clock_figures.py) 模拟严格和宽松分子钟（图 6.2）。脚本 [`scripts/fig06_3_overdispersed_clock.py`](../scripts/fig06_3_overdispersed_clock.py) 比较泊松分子钟与过离散分子钟（图 6.3）。脚本 [`scripts/fig06_4_time_dependent_rates.py`](../scripts/fig06_4_time_dependent_rates.py) 示意时间依赖速率，以及把速率用在错误时间尺度上造成的定年误差（图 6.4）。

### 6.7.4 什么结果会推翻这一理论

分子钟的证伪标准很明确。校正饱和后，同一基因、同一类群内的分化与时间没有关系。

## 6.8 近年新发现（2015–2026）

### 6.8.1 直接测得的生殖系突变率及亲代年龄效应

2012 年，对 78 个冰岛三人核心家系的测序估计人类新发突变率为每核苷酸每代 1.20 × 10⁻⁸（父亲平均年龄 29.7 岁），父亲年龄每年约增加两个突变 [56]。2017 年，1,548 个冰岛三人核心家系（108,778 个新发突变）进一步量化了亲代年龄效应：母源突变每年增加 0.37 个（95% CI 0.32–0.43），是父源每年增加 1.51 个（95% CI 1.45–1.57）的四分之一，同时伴随与母亲年龄相关的 CpG>TpG（每年 −0.26%）和 C>G（每年 +0.33%）突变偏移 [57]。复制假说随之受到挑战。Gao 等表明，人类雄性突变偏向并不由精子发生驱动，发现了非复制性突变的证据，并揭示了母亲年龄对早期胚胎突变的潜在效应 [58]。

在东非狒狒（*Papio anubis*）中，Wu 等估计每碱基对每代为 0.57 × 10⁻⁸，雄性偏向约为 4:1，对细胞分裂追踪提出了质疑 [59]。在南美夜猴（*Aotus nancymaae*）中，Thomas 等估计每位点每代为 0.81 × 10⁻⁸，并表明生殖寿命模型能够预测灵长类速率 [61]。Besenbacher 等估计，黑猩猩、大猩猩和猩猩的每年速率是基于人类三人核心家系每年速率（约 0.43 × 10⁻⁹）的 1.48 ± 0.08 倍，提示人类近期速率放缓 [62]。在 10 个灵长类基因组中，Moorjani 等发现 CpG 转换比其他替代更符合分子钟特征 [63]。跨脊椎动物的变异幅度更大。在 68 个脊椎动物物种（151 个三人核心家系）中，Bergeron 等报道了 40 倍的每代速率变异：哺乳动物和鸟类存在雄性偏向速率，爬行动物和鱼类则没有，且长期有效群体大小（Ne）越高则速率越低，支持漂变屏障假说 [60]。

### 6.8.2 突变特征作为致突变过程的记录

2013 年，对来自 7,042 例人类癌症的 4,938,362 个体细胞突变的分析提取出 20 多种突变特征 [65]。2020 年，Alexandrov 等分析了 4,645 个全基因组和 19,184 个外显子组癌症序列中的 84,729,690 个体细胞突变，鉴定出 49 种单碱基替代、11 种双碱基替代、4 种成簇碱基替代和 17 种小片段插入与缺失特征；这些特征与暴露因素和 DNA 维持缺陷相关，但许多特征的成因仍不明确 [64]。高精度测序随后拓展至正常组织。利用纳米率测序（NanoSeq，每十亿碱基对错误少于五个），Abascal 等表明分化的血液和结肠细胞在突变负荷和特征上与其干细胞一致，而有丝分裂后神经元在没有细胞分裂的情况下仍以恒定速率积累体细胞突变 [66]。

在 29 种人类体细胞和生殖系细胞类型中，Moore 等发现 SBS1 和 SBS5/40 占大多数细胞类型所获突变的大部分，其中精原细胞表现出最低速率 [67]。跨物种肠隐窝数据揭示了寿命标度律。在 16 种哺乳动物（208 个肠隐窝）中，Cagan 等检出包括 5-甲基胞嘧啶脱氨和氧化损伤在内的内源过程，每年体细胞速率与寿命之间存在强烈的负相关：尽管寿命相差约 30 倍、体重相差约 40,000 倍，寿命终末期的突变负荷仅相差约 3 倍 [68]。在人类生殖系中，Seplyarskiy 等从群体数据中鉴定出九种突变组分，并为其中七种提出机制 [69]。在 *Arabidopsis thaliana* 中，Monroe 等表明表观基因组和物理特征解释了基因周围突变偏向中超过 90% 的方差 [54]。

### 6.8.3 用古基因组和校准钟进行端点定年

分子定年历史上将化石或生物地理校准赋予内部节点，端点定年（tip-dating）则将采样年代直接关联到末端序列 [70]。古 DNA 拓宽了其适用范围。Rieux 和 Balloux 综述了古 DNA 如何将端点校准系统发育从病毒和细菌扩展到人类、已灭绝的巨型动物以及化石记录稀少的微生物，从而推断分化时间、替代速率、群体动态和突变年代 [70]。由于采样跨度并不总是足够，Duchêne 等在模拟病毒数据和禾谷黄矮病毒上评估了日期随机化检验，发现真实日期与随机日期的 95% 可信区间不重叠可减少时间信号的假阳性检测，非均匀采样则需要改进的随机化方案 [71]。

古基因组还能在经过校准的历史时间间隔内追踪等位基因频率轨迹与群体历史。Mathieson 等分析了 230 名古代西欧亚人群（公元前 6500–300 年），确定安纳托利亚新石器时代农民是欧洲最早农民的来源，并在饮食、色素沉着、免疫和身高位点检测到选择 [72]。Skoglund 和 Mathieson 综述了史前现代人基因组如何提高走出非洲扩张、农业扩张和选择的分辨率，同时指出亚洲和非洲仍有许多未知之处 [73]。家养动植物研究同样产出时间序列。在马中，Fages 等汇编了 149 匹古代马的时间序列（129 个基因组覆盖度 ≥1 倍），鉴定出伊比利亚和西伯利亚的两个已灭绝早期谱系，并表明包括 *MSTN* 位点在内的精英赛马等位基因在近一千年内上升 [74]。在作物中，Ramos-Madrigal 等测序了来自墨西哥特瓦坎谷地的一根 5,310 年前的玉米穗轴，发现它在遗传上比大刍草更接近现代玉米，但在许多驯化位点仍保留了祖先等位基因 [75]。

## 6.9 常见错误

1. 对一年生植物、树木和克隆作物使用同一个每年速率。
2. 将深层系统发育校准得到的速率用于几千年内的群体分化，或反向跨尺度套用 [19]。
3. 报告年代时不给区间，也不说明速率和世代时间。
4. 将克隆间体细胞变异误作群体多态。
5. 仅凭事后交叉验证选择化石校准点，未对内在的古生物学、地层学、地质年代学和系统发育证据进行事前评估 [43]。
6. 在相对速率检验后便将泊松分子钟视为足够，忽略了平均速率相近的数据仍可能过离散 [92, 135]。

## 6.10 未解决的问题

### 6.10.1 植物突变是随细胞分裂、年份还是世代积累？不同分生组织类型的答案是否不同？

现有树木研究指向不同的标度关系。在 *Shorea laevis* 和 *S. leprosula* 中，生长较慢物种每米生长的体细胞突变率是生长较快物种的 3.7 倍，从而给出恒定的每年速率 [24]；另一项树木综合研究则发现每年速率与世代时间成反比（μY ∝ G⁻¹）[25]。多项观察指向发育保护：栎树中固定的突变数较少 [21]，*Populus* 的每年速率偏低 [22]，*Eucalyptus* 体型比拟南芥大 100 倍而每代突变率只高十倍 [23]，腋芽分生组织在经历 7–9 次细胞分裂后即被早期分离留出 [77]，多年生植物茎尖分生组织的突变积累也慢于根部 [26]。北美云杉却表现出每碱基对 2.7 × 10⁻⁸ 的每代体细胞速率 [78]。在拟南芥中，生殖系复制和传递的体细胞突变几乎与营养生长寿命无关 [98]。此处引用的研究尚未在树木中给出联合测量，后续需要在不同分生组织类型和物种间对年龄、生长、细胞分裂次数与突变积累进行配对测定。

### 6.10.2 克隆作物的体细胞突变应如何进入群体层面的分子钟？

克隆繁殖的作物在营养繁殖过程中持续积累体细胞 SNP、结构变异和甲基化多态性，霞多丽 [27]、仙粉黛 [28] 与黑比诺 [29] 均记录了这一现象，克隆繁殖同时在杂合状态下庇护了有害隐性突变和结构变异 [30, 81]。转座元件是葡萄体细胞多态的主要原因 [131]。这些变异追踪克隆时间，与有性世代无关。对它们套用有性世代分子钟会扭曲群体动态和驯化估计（见 6.6.5 节）。Schoen 和 Schultz 指出，体细胞突变的总速率、植物体内的选择效应分布与命运以及生殖系庇护机制仍知之甚少 [79]。将体细胞突变纳入群体层面分子钟，有赖于将其写入理论模型，并实证估计生殖系在多大程度上免受体细胞突变影响 [79]。

### 6.10.3 植物核基因组的时间依赖效应有多大？

短期表观速率常高于深层校准。这种时间依赖的速率估计在动物、细菌和病毒中已有记录 [19, 49, 50]，一项针对 239 个后生动物线粒体速率估计值的荟萃分析表明，速率与校准年代之间的负相关在广泛的时间范围内持续存在 [51]。在植物中，*Arabidopsis thaliana* 突变积累系的直接核突变率（单粒传 30 代给出每位点每代 7 × 10⁻⁹ [12]；25 代后的研究给出 6.95 × 10⁻⁹ [13]）以及定殖谱系 HPG1 的标本馆时间序列 [53]，共同提供了短期核基因组基准。Kay、Whittall 和 Hodges 发现，在生活史类别之内，被子植物 ITS 速率的大小和方差均倾向于随校准年代下降 [96]。此处引用的来源均未量化植物在中间时间尺度上的核速率衰减曲线，这需要跨越数百年至数百万年的一年生和多年生植物谱系时间结构化核数据集。

### 6.10.4 系谱法与系统发育法的替换速率为何不同，差异持续多久？

人类系谱测序得出的每年突变率约为 0.43 × 10⁻⁹，大约是间接系统发育估计值（每年约 1 × 10⁻⁹）的一半 [20, 62]；按狒狒系谱速率（每碱基对每代 0.57 × 10⁻⁸）推算，猿类与旧世界猴分化时间达 6,500 万年，相对化石记录过于古老 [59]。导致这一落差的因素尚无定论。现有解释包括：其他大猿每年速率为人类 1.48 ± 0.08 倍所支持的人类近期放缓 [62]、性别特异的生活史 [45]、生殖寿命 [61]、漂变屏障进化 [55, 60]、CpG 转换之外的非分子钟样突变谱偏移 [63]，以及时间依赖的纯化选择和校准误差 [19, 49, 50]。厘清上述因素的相对作用与持续时间，仍需跨越更深系统发育跨度的系谱速率、生活史数据和突变谱 [60, 62, 63]。

### 6.10.5 在长寿植物中，世代时间和年龄效应如何起作用？

开花植物系统发育显示，乔木和灌木的速率低于草本 [16]，多年生植物低于一年生植物 [17]，植株高度解释了 138 个科中约五分之一的速率变异 [48]。树木中的实证却呈现多条线索。栎树的体细胞突变会积累并传递 [76]，腋芽分生组织经历 7–9 次细胞分裂 [77]，北美云杉表现出高每代但低每年的体细胞速率 [78]，*Shorea* 表现出恒定的每年速率 [24]，一项树木综合研究则报道了 μY ∝ G⁻¹ [25]。不同于哺乳动物中 16 个物种已确立的体细胞速率与寿命反比关系 [68]，此处引用的研究尚未在长寿植物中区分年龄、世代时间和分生组织静止（meristem quiescence）的相对作用，尚待在已知年龄、世代时间和分枝结构的树木中开展比较性的体细胞与生殖系速率估计。

### 6.10.6 克隆繁殖的葡萄谱系中体细胞突变率是多少？

葡萄克隆积累了丰富的体细胞多样性。现有测序记录包括：区分 15 个霞多丽克隆的 1,620 个标记 [27]，15 个仙粉黛克隆中的基因间和内含子体细胞突变 [28]，以及 23 个黑比诺克隆中的 67,277 个 SNP、4,037 个结构变异和丰富的甲基化多态性 [29]；克隆谱系中还积累了隐性结构变异 [81]，克隆之间也有转座元件多态 [131]。将克隆变异数换算为每年或每繁殖周期的速率，必须依托有年代记录的克隆系谱，而此处引用的葡萄研究均未报道绝对的每年体细胞突变率 [27, 28, 29, 80, 81]。正如 Schoen 和 Schultz 就植物总体指出的，体细胞突变率及其命运仍然知之甚少 [79]，后续须对繁殖历史明确、有历史年代记录的葡萄克隆谱系开展测序。

## 图

![图 6.1](../figures/ch06/published/wang2019_fig1.png)

**图 6.1.** 一棵桃树枝条叶片和根中的体细胞突变格局。(A) 叶片中鉴定的体细胞突变；每个突变用一个数字表示，首次出现处以黄色标出，闪电符号表示共享突变的推测位置。(B) 根中鉴定的体细胞突变。(C) 用枝条（绿）和根（蓝）中全部突变构建的个体发育树。原样转载自 Wang L, Ji Y, Hu Y, et al. (2019) The architecture of intra-organism mutation rate variation in plants. *PLoS Biology* 17:e3000191, Figure 1. https://doi.org/10.1371/journal.pbio.3000191。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 6.2](../figures/ch06/fig06_2_clock_models.png)

**图 6.2.** (a) 150 对模拟谱系的两两距离与分化时间：严格分子钟（仅泊松变异）与宽松分子钟（对数正态谱系速率，σ = 0.5）。(b) 三种模型下每年突变率与世代时间的关系：突变跟随世代（斜率 −1）、跟随年份（水平）或部分补偿。图中曲线仅为示意。参考速率为每位点每代 7 × 10⁻⁹。由 [`scripts/ch06_molecular_clock_figures.py`](../scripts/ch06_molecular_clock_figures.py) 生成。

![图 6.3](../figures/ch06/fig06_3_overdispersed_clock.png)

**图 6.3.** 等长谱系上的泊松分子钟与过离散分子钟。(a) 48 条模拟谱系上的替代计数。泊松分子钟从均值为 12 的泊松分布抽取每个计数。过离散分子钟先抽取均值为 1、形状为 2 的伽马速率乘数，再抽取泊松计数。虚线标出均值 12。(b) 同一对模拟的离散指数 R = Var / Mean。虚线标出泊松期望 R = 1。本次运行中，泊松分子钟的 R = 0.85，过离散分子钟的 R = 7.62。该图来自模拟，未重绘已发表计数。Gillespie [87] 以及 Bedford、Wapinski 和 Hartl [93] 报告了大于 1 的 R 值。由 [`scripts/fig06_3_overdispersed_clock.py`](../scripts/fig06_3_overdispersed_clock.py) 生成，种子 20261126。

![图 6.4](../figures/ch06/fig06_4_time_dependent_rates.png)

**图 6.4.** 时间依赖的分子速率。(a) 表观速率随校准年代下降的示意，rate(t) = 1 + 7 exp(−t / 1.2)，单位为任意单位。虚线标出长期速率。该曲线示意 Ho 等所述从高短期速率到较低长期速率的下降 [19, 49]，并未拟合原始数据。(b) 把速率用在错误时间尺度上造成的定年误差。把长期速率用于近期分歧会高估年代，把短期速率用于深层分歧会低估年代。年代是示意值。由 [`scripts/fig06_4_time_dependent_rates.py`](../scripts/fig06_4_time_dependent_rates.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 6.6](../figures/external/P_linus_pauling_1962.jpg)

**图 6.6.** 莱纳斯·鲍林（Linus Pauling）。他与 Zuckerkandl 一起提出了分子钟的概念。 诺贝尔基金会肖像。来源：Wikimedia Commons。许可：公有领域。

![图 6.7](../figures/external/beastx2025_fig1_phylodynamic.png)

**图 6.7.** BEAST X 的系统发育动力学分析示例，用带时间标定的谱系树推断进化速率和群体历史。 原样转载自 Baele G, Ji X, Hassler GW 等 (2025) BEAST X for Bayesian phylogenetic, phylogeographic and phylodynamic inference. *Nature Methods* 22:1653–1656, Fig. 1. https://doi.org/10.1038/s41592-025-02751-x。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Margoliash E (1963) Primary structure and evolution of cytochrome c. *Proceedings of the National Academy of Sciences* 50:672-679. https://doi.org/10.1073/pnas.50.4.672
2. Zuckerkandl E, Pauling L (1965) Molecules as documents of evolutionary history. *Journal of Theoretical Biology* 8:357-366. https://doi.org/10.1016/0022-5193(65)90083-4
3. Ohta T, Kimura M (1971) On the constancy of the evolutionary rate of cistrons. *Journal of Molecular Evolution* 1:18-25. https://doi.org/10.1007/BF01659391
4. Bromham L, Penny D (2003) The modern molecular clock. *Nature Reviews Genetics* 4:216-224. https://doi.org/10.1038/nrg1020
5. Kumar S (2005) Molecular clocks: four decades of evolution. *Nature Reviews Genetics* 6:654-662. https://doi.org/10.1038/nrg1659
6. Wu CI, Li WH (1985) Evidence for higher rates of nucleotide substitution in rodents than in man. *Proceedings of the National Academy of Sciences* 82:1741-1745. https://doi.org/10.1073/pnas.82.6.1741
7. Thorne JL, Kishino H, Painter IS (1998) Estimating the rate of evolution of the rate of molecular evolution. *Molecular Biology and Evolution* 15:1647-1657. https://doi.org/10.1093/oxfordjournals.molbev.a025892
8. Sanderson MJ (2002) Estimating Absolute Rates of Molecular Evolution and Divergence Times: A Penalized Likelihood Approach. *Molecular Biology and Evolution* 19:101-109. https://doi.org/10.1093/oxfordjournals.molbev.a003974
9. Drummond AJ, Ho SYW, Phillips MJ, et al. (2006) Relaxed Phylogenetics and Dating with Confidence. *PLoS Biology* 4:e88. https://doi.org/10.1371/journal.pbio.0040088
10. Yang Z, Rannala B (2006) Bayesian Estimation of Species Divergence Times Under a Molecular Clock Using Multiple Fossil Calibrations with Soft Bounds. *Molecular Biology and Evolution* 23:212-226. https://doi.org/10.1093/molbev/msj024
11. Ho SYW, Duchêne S (2014) Molecular‐clock methods for estimating evolutionary rates and timescales. *Molecular Ecology* 23:5947-5965. https://doi.org/10.1111/mec.12953
12. Ossowski S, Schneeberger K, Lucas-Lledó JI, et al. (2010) The Rate and Molecular Spectrum of Spontaneous Mutations in Arabidopsis thaliana. *Science* 327:92-94. https://doi.org/10.1126/science.1180677
13. Weng ML, Becker C, Hildebrandt J, et al. (2019) Fine-Grained Analysis of Spontaneous Mutation Spectrum and Frequency in Arabidopsis thaliana. *Genetics* 211:703-714. https://doi.org/10.1534/genetics.118.301721
14. Nie ZL, Sun H, Manchester SR, et al. (2012) Evolution of the intercontinental disjunctions in six continents in the Ampelopsis clade of the grape family (Vitaceae). *BMC Evolutionary Biology* 12:17. https://doi.org/10.1186/1471-2148-12-17
15. Wen J, Harris A, Kalburgi Y, et al. (2018) Chloroplast phylogenomics of the New World grape species (Vitis, Vitaceae). *Journal of Systematics and Evolution* 56:297-308. https://doi.org/10.1111/jse.12447
16. Smith SA, Donoghue MJ (2008) Rates of Molecular Evolution Are Linked to Life History in Flowering Plants. *Science* 322:86-89. https://doi.org/10.1126/science.1163197
17. Gaut B, Yang L, Takuno S, et al. (2011) The Patterns and Causes of Variation in Plant Nucleotide Substitution Rates. *Annual Review of Ecology, Evolution, and Systematics* 42:245-266. https://doi.org/10.1146/annurev-ecolsys-102710-145119
18. Lanfear R, Welch JJ, Bromham L (2010) Watching the clock: Studying variation in rates of molecular evolution between species. *Trends in Ecology & Evolution* 25:495-503. https://doi.org/10.1016/j.tree.2010.06.007
19. Ho SYW, Phillips MJ, Cooper A, et al. (2005) Time Dependency of Molecular Rate Estimates and Systematic Overestimation of Recent Divergence Times. *Molecular Biology and Evolution* 22:1561-1568. https://doi.org/10.1093/molbev/msi145
20. Scally A, Durbin R (2012) Revising the human mutation rate: implications for understanding human evolution. *Nature Reviews Genetics* 13:745-753. https://doi.org/10.1038/nrg3295
21. Schmid-Siegert E, Sarkar N, Iseli C, et al. (2017) Low number of fixed somatic mutations in a long-lived oak tree. *Nature Plants* 3:926-929. https://doi.org/10.1038/s41477-017-0066-9
22. Hofmeister BT, Denkena J, Colomé-Tatché M, et al. (2020) A genome assembly and the somatic genetic and epigenetic mutation rate in a wild long-lived perennial Populus trichocarpa. *Genome Biology* 21:259. https://doi.org/10.1186/s13059-020-02162-5
23. Orr AJ, Padovan A, Kainer D, et al. (2020) A phylogenomic approach reveals a low somatic mutation rate in a long-lived plant. *Proceedings of the Royal Society B: Biological Sciences* 287:20192364. https://doi.org/10.1098/rspb.2019.2364
24. Satake A, Imai R, Fujino T, et al. (2024) Somatic mutation rates scale with time not growth rate in long-lived tropical trees. *eLife* 12:RP88456. https://doi.org/10.7554/elife.88456.3
25. Johannes F (2024) Allometric scaling of somatic mutation and epimutation rates in trees. *Evolution* 79:1-5. https://doi.org/10.1093/evolut/qpae150
26. Wang L, Ji Y, Hu Y, et al. (2019) The architecture of intra-organism mutation rate variation in plants. *PLOS Biology* 17:e3000191. https://doi.org/10.1371/journal.pbio.3000191
27. Roach MJ, Johnson DL, Bohlmann J, et al. (2018) Population sequencing reveals clonal diversity and ancestral inbreeding in the grapevine cultivar Chardonnay. *PLOS Genetics* 14:e1007807. https://doi.org/10.1371/journal.pgen.1007807
28. Vondras AM, Minio A, Blanco-Ulate B, et al. (2019) The genomic diversification of grapevine clones. *BMC Genomics* 20:972. https://doi.org/10.1186/s12864-019-6211-2
29. Callipo P, Robinson H, Schmidt M, et al. (2026) A dual genome-methylome map of clonal evolution in grapevine. *Genome Biology* 27:221. https://doi.org/10.1186/s13059-026-04184-x
30. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
31. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
[32] Kimura M (1968) Evolutionary Rate at the Molecular Level. *Nature* 217:624-626. https://doi.org/10.1038/217624a0
[33] King JL, Jukes TH (1969) Non-Darwinian Evolution. *Science* 164:788-798. https://doi.org/10.1126/science.164.3881.788
[34] Langley CH, Fitch WM (1974) An examination of the constancy of the rate of molecular evolution. *Journal of Molecular Evolution* 3:161-177. https://doi.org/10.1007/bf01797451
[35] Kimura M, Ohta T (1971) Protein Polymorphism as a Phase of Molecular Evolution. *Nature* 229:467-469. https://doi.org/10.1038/229467a0
[36] Ohta T (1972) Population size and rate of evolution. *Journal of Molecular Evolution* 1:305-314. https://doi.org/10.1007/bf01653959
[37] Ohta T (1973) Slightly Deleterious Mutant Substitutions in Evolution. *Nature* 246:96-98. https://doi.org/10.1038/246096a0
[38] dos Reis M, Donoghue PCJ, Yang Z (2016) Bayesian molecular clock dating of species divergences in the genomics era. *Nature Reviews Genetics* 17:71-80. https://doi.org/10.1038/nrg.2015.8
[39] Kumar S, Hedges SB (2016) Advances in Time Estimation Methods for Molecular Data. *Molecular Biology and Evolution* 33:863-869. https://doi.org/10.1093/molbev/msw026
[41] Lepage T, Bryant D, Philippe H, et al. (2007) A General Comparison of Relaxed Molecular Clock Models. *Molecular Biology and Evolution* 24:2669-2680. https://doi.org/10.1093/molbev/msm193
[42] Parham JF, Donoghue PCJ, Bell CJ, et al. (2012) Best Practices for Justifying Fossil Calibrations. *Systematic Biology* 61:346-359. https://doi.org/10.1093/sysbio/syr107
[43] Warnock RCM, Parham JF, Joyce WG, et al. (2015) Calibration uncertainty in molecular dating analyses: there is no substitute for the prior evaluation of time priors. *Proceedings of the Royal Society B: Biological Sciences* 282:20141013. https://doi.org/10.1098/rspb.2014.1013
[44] Gillooly JF, Allen AP, West GB, et al. (2005) The rate of DNA evolution: Effects of body size and temperature on the molecular clock. *Proceedings of the National Academy of Sciences* 102:140-145. https://doi.org/10.1073/pnas.0407735101
[45] Amster G, Sella G (2016) Life history effects on the molecular clock of autosomes and sex chromosomes. *Proceedings of the National Academy of Sciences* 113:1588-1593. https://doi.org/10.1073/pnas.1515798113
[46] Woolfit M, Bromham L (2005) Population size and molecular evolution on islands. *Proceedings of the Royal Society B: Biological Sciences* 272:2277-2282. https://doi.org/10.1098/rspb.2005.3217
[48] Lanfear R, Ho SYW, Jonathan Davies T, et al. (2013) Taller plants have lower rates of molecular evolution. *Nature Communications* 4:1879. https://doi.org/10.1038/ncomms2836
[49] Ho SYW, Lanfear R, Bromham L, et al. (2011) Time-dependent rates of molecular evolution. *Molecular Ecology* 20:3087-3101. https://doi.org/10.1111/j.1365-294x.2011.05178.x
[50] Ho SYW, Duchêne S, Molak M, et al. (2015) Time‐dependent estimates of molecular evolutionary rates: evidence and causes. *Molecular Ecology* 24:6007-6012. https://doi.org/10.1111/mec.13450
[51] Molak M, Ho SYW (2015) Prolonged decay of molecular rate estimates for metazoan mitochondrial DNA. *PeerJ* 3:e821. https://doi.org/10.7717/peerj.821
[52] Yang S, Wang L, Huang J, et al. (2015) Parent–progeny sequencing indicates higher mutation rates in heterozygotes. *Nature* 523:463-467. https://doi.org/10.1038/nature14649
[53] Exposito-Alonso M, Becker C, Schuenemann VJ, et al. (2018) The rate and potential relevance of new mutations in a colonizing plant lineage. *PLOS Genetics* 14:e1007155. https://doi.org/10.1371/journal.pgen.1007155
[54] Monroe JG, Srikant T, Carbonell-Bejerano P, et al. (2022) Mutation bias reflects natural selection in Arabidopsis thaliana. *Nature* 602:101-105. https://doi.org/10.1038/s41586-021-04269-6
[55] Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
[56] Kong A, Frigge ML, Masson G, et al. (2012) Rate of de novo mutations and the importance of father’s age to disease risk. *Nature* 488:471-475. https://doi.org/10.1038/nature11396
[57] Jónsson H, Sulem P, Kehr B, et al. (2017) Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature* 549:519-522. https://doi.org/10.1038/nature24018
[58] Gao Z, Moorjani P, Sasani TA, et al. (2019) Overlooked roles of DNA damage and maternal age in generating human germline mutations. *Proceedings of the National Academy of Sciences* 116:9491-9500. https://doi.org/10.1073/pnas.1901259116
[59] Wu FL, Strand AI, Cox LA, et al. (2020) A comparison of humans and baboons suggests germline mutation rates do not track cell divisions. *PLOS Biology* 18:e3000838. https://doi.org/10.1371/journal.pbio.3000838
[60] Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291. https://doi.org/10.1038/s41586-023-05752-y
[61] Thomas GWC, Wang RJ, Puri A, et al. (2018) Reproductive Longevity Predicts Mutation Rates in Primates. *Current Biology* 28:3193-3197.e5. https://doi.org/10.1016/j.cub.2018.08.050
[62] Besenbacher S, Hvilsom C, Marques-Bonet T, et al. (2019) Direct estimation of mutations in great apes reconciles phylogenetic dating. *Nature Ecology & Evolution* 3:286-292. https://doi.org/10.1038/s41559-018-0778-x
[63] Moorjani P, Amorim CEG, Arndt PF, et al. (2016) Variation in the molecular clock of primates. *Proceedings of the National Academy of Sciences* 113:10607-10612. https://doi.org/10.1073/pnas.1600374113
[64] Alexandrov LB, Kim J, Haradhvala NJ, et al. (2020) The repertoire of mutational signatures in human cancer. *Nature* 578:94-101. https://doi.org/10.1038/s41586-020-1943-3
[65] Alexandrov LB, Nik-Zainal S, Wedge DC, et al. (2013) Signatures of mutational processes in human cancer. *Nature* 500:415-421. https://doi.org/10.1038/nature12477
[66] Abascal F, Harvey LMR, Mitchell E, et al. (2021) Somatic mutation landscapes at single-molecule resolution. *Nature* 593:405-410. https://doi.org/10.1038/s41586-021-03477-4
[67] Moore L, Cagan A, Coorens THH, et al. (2021) The mutational landscape of human somatic and germline cells. *Nature* 597:381-386. https://doi.org/10.1038/s41586-021-03822-7
[68] Cagan A, Baez-Ortega A, Brzozowska N, et al. (2022) Somatic mutation rates scale with lifespan across mammals. *Nature* 604:517-524. https://doi.org/10.1038/s41586-022-04618-z
[69] Seplyarskiy VB, Soldatov RA, Koch E, et al. (2021) Population sequencing data reveal a compendium of mutational processes in the human germ line. *Science* 373:1030-1035. https://doi.org/10.1126/science.aba7408
[70] Rieux A, Balloux F (2016) Inferences from tip‐calibrated phylogenies: a review and a practical guide. *Molecular Ecology* 25:1911-1924. https://doi.org/10.1111/mec.13586
[71] Duchêne S, Duchêne D, Holmes EC, et al. (2015) The Performance of the Date-Randomization Test in Phylogenetic Analyses of Time-Structured Virus Data. *Molecular Biology and Evolution* 32:1895-1906. https://doi.org/10.1093/molbev/msv056
[72] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[73] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[74] Fages A, Hanghøj K, Khan N, et al. (2019) Tracking Five Millennia of Horse Management with Extensive Ancient Genome Time Series. *Cell* 177:1419-1435.e31. https://doi.org/10.1016/j.cell.2019.03.049
[75] Ramos-Madrigal J, Smith BD, Moreno-Mayar JV, et al. (2016) Genome Sequence of a 5,310-Year-Old Maize Cob Provides Insights into the Early Stages of Maize Domestication. *Current Biology* 26:3195-3201. https://doi.org/10.1016/j.cub.2016.09.036
[76] Plomion C, Aury JM, Amselem J, et al. (2018) Oak genome reveals facets of long lifespan. *Nature Plants* 4:440-452. https://doi.org/10.1038/s41477-018-0172-3
[77] Burian A, Barbier de Reuille P, Kuhlemeier C (2016) Patterns of Stem Cell Divisions Contribute to Plant Longevity. *Current Biology* 26:1385-1394. https://doi.org/10.1016/j.cub.2016.03.067
[78] Hanlon VCT, Otto SP, Aitken SN (2019) Somatic mutations substantially increase the per-generation mutation rate in the conifer Picea sitchensis. *Evolution Letters* 3:348-358. https://doi.org/10.1002/evl3.121
[79] Schoen DJ, Schultz ST (2019) Somatic Mutation and Evolution in Plants. *Annual Review of Ecology, Evolution, and Systematics* 50:49-73. https://doi.org/10.1146/annurev-ecolsys-110218-024955
[80] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12:7240. https://doi.org/10.1038/s41467-021-27487-y
[81] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[82] Magallón S, Gómez‐Acevedo S, Sánchez‐Reyes LL, et al. (2015) A metacalibrated time‐tree documents the early rise of flowering plant phylogenetic diversity. *New Phytologist* 207:437-453. https://doi.org/10.1111/nph.13264
[83] Zuckerkandl E, Pauling L (1962) Molecular disease, evolution, and genic heterogeneity. In: Kasha M, Pullman B (eds) Horizons in Biochemistry. Academic Press, New York, pp 189-225.
[84] Zuckerkandl E, Pauling L (1965) Evolutionary divergence and convergence in proteins. In: Bryson V, Vogel HJ (eds) Evolving Genes and Proteins. Academic Press, New York, pp 97-166. https://doi.org/10.1016/B978-1-4832-2734-4.50017-6
[85] Gillespie JH (1984) The molecular clock may be an episodic clock. *Proceedings of the National Academy of Sciences* 81:8009-8013. https://doi.org/10.1073/pnas.81.24.8009
[86] Gillespie JH (1986) Natural selection and the molecular clock. *Molecular Biology and Evolution* 3:138-155. https://doi.org/10.1093/oxfordjournals.molbev.a040382
[87] Gillespie JH (1989) Lineage effects and the index of dispersion of molecular evolution. *Molecular Biology and Evolution* 6:636-647. https://doi.org/10.1093/oxfordjournals.molbev.a040576
[88] Gillespie JH (1991) The Causes of Molecular Evolution. Oxford University Press, New York.
[89] Ohta T (1993) An examination of the generation-time effect on molecular evolution. *Proceedings of the National Academy of Sciences* 90:10676-10680. https://doi.org/10.1073/pnas.90.22.10676
[90] Ohta T (1995) Synonymous and nonsynonymous substitutions in mammalian genes and the nearly neutral theory. *Journal of Molecular Evolution* 40:56-63. https://doi.org/10.1007/BF00166595
[91] Takahata N (1987) On the overdispersed molecular clock. *Genetics* 116:169-179. https://doi.org/10.1093/genetics/116.1.169
[92] Cutler DJ (2000) Understanding the overdispersed molecular clock. *Genetics* 154:1403-1417. https://doi.org/10.1093/genetics/154.3.1403
[93] Bedford T, Wapinski I, Hartl DL (2008) Overdispersion of the molecular clock varies between yeast, Drosophila and mammals. *Genetics* 179:977-984. https://doi.org/10.1534/genetics.108.089185
[94] Gaut BS, Morton BR, McCaig BC, et al. (1996) Substitution rate comparisons between grasses and palms: synonymous rate differences at the nuclear gene Adh parallel rate differences at the plastid gene rbcL. *Proceedings of the National Academy of Sciences* 93:10274-10279. https://doi.org/10.1073/pnas.93.19.10274
[95] Andreasen K, Baldwin BG (2001) Unequal evolutionary rates between annual and perennial lineages of checker mallows (Sidalcea, Malvaceae): evidence from 18S-26S rDNA internal and external transcribed spacers. *Molecular Biology and Evolution* 18:936-944. https://doi.org/10.1093/oxfordjournals.molbev.a003894
[96] Kay KM, Whittall JB, Hodges SA (2006) A survey of nuclear ribosomal internal transcribed spacer substitution rates across angiosperms: an approximate molecular clock with life history effects. *BMC Evolutionary Biology* 6:36. https://doi.org/10.1186/1471-2148-6-36
[97] Yue JX, Li J, Wang D, et al. (2010) Genome-wide investigation reveals high evolutionary rates in annual model plants. *BMC Plant Biology* 10:242. https://doi.org/10.1186/1471-2229-10-242
[98] Watson JM, Platzer A, Kazda A, et al. (2016) Germline replications and somatic mutation accumulation are independent of vegetative life span in Arabidopsis. *Proceedings of the National Academy of Sciences* 113:12226-12231. https://doi.org/10.1073/pnas.1609686113
[99] Xie Z, Wang L, Wang L, et al. (2016) Mutation rate analysis via parent-progeny sequencing of the perennial peach. I. A low rate in woody perennials and a higher mutagenicity in hybrids. *Proceedings of the Royal Society B: Biological Sciences* 283:20161016. https://doi.org/10.1098/rspb.2016.1016
[100] Ho SYW, Larson G (2006) Molecular clocks: when times are a-changin'. *Trends in Genetics* 22:79-83. https://doi.org/10.1016/j.tig.2005.11.006
[101] Ho SYW, Shapiro B, Phillips MJ, et al. (2007) Evidence for time dependency of molecular rate estimates. *Systematic Biology* 56:515-522. https://doi.org/10.1080/10635150701435401
[102] Ho SYW, Kolokotronis SO, Allaby RG (2007) Elevated substitution rates estimated from ancient DNA sequences. *Biology Letters* 3:702-705. https://doi.org/10.1098/rsbl.2007.0377
[103] Duchêne S, Holmes EC, Ho SYW (2014) Analyses of evolutionary dynamics in viruses are hindered by a time-dependent bias in rate estimates. *Proceedings of the Royal Society B: Biological Sciences* 281:20140732. https://doi.org/10.1098/rspb.2014.0732
[104] Aiewsakun P, Katzourakis A (2016) Time-dependent rate phenomenon in viruses. *Journal of Virology* 90:7184-7195. https://doi.org/10.1128/JVI.00593-16
[105] Ghafari M, Simmonds P, Pybus OG, et al. (2021) A mechanistic evolutionary model explains the time-dependent pattern of substitution rates in viruses. *Current Biology* 31:4689-4696.e5. https://doi.org/10.1016/j.cub.2021.08.020
[106] Kishino H, Thorne JL, Bruno WJ (2001) Performance of a divergence time estimation method under a probabilistic model of rate evolution. *Molecular Biology and Evolution* 18:352-361. https://doi.org/10.1093/oxfordjournals.molbev.a003811
[107] Thorne JL, Kishino H (2002) Divergence time and evolutionary rate estimation with multilocus data. *Systematic Biology* 51:689-702. https://doi.org/10.1080/10635150290102456
[108] Rannala B, Yang Z (2007) Inferring speciation times under an episodic molecular clock. *Systematic Biology* 56:453-466. https://doi.org/10.1080/10635150701420643
[109] Drummond AJ, Suchard MA (2010) Bayesian random local clocks, or one rate to rule them all. *BMC Biology* 8:114. https://doi.org/10.1186/1741-7007-8-114
[110] dos Reis M, Yang Z (2013) The unbearable uncertainty of Bayesian divergence time estimation. *Journal of Systematics and Evolution* 51:30-43. https://doi.org/10.1111/j.1759-6831.2012.00236.x
[111] dos Reis M, Thawornwattana Y, Angelis K, et al. (2015) Uncertainty in the timing of origin of animals and the limits of precision in molecular timescales. *Current Biology* 25:2939-2950. https://doi.org/10.1016/j.cub.2015.09.066
[112] Inoue J, Donoghue PCJ, Yang Z (2010) The impact of the representation of fossil calibrations on Bayesian estimation of species divergence times. *Systematic Biology* 59:74-89. https://doi.org/10.1093/sysbio/syp078
[113] Ho SYW, Phillips MJ (2009) Accounting for calibration uncertainty in phylogenetic estimation of evolutionary divergence times. *Systematic Biology* 58:367-380. https://doi.org/10.1093/sysbio/syp035
[114] Warnock RCM, Yang Z, Donoghue PCJ (2012) Exploring uncertainty in the calibration of the molecular clock. *Biology Letters* 8:156-159. https://doi.org/10.1098/rsbl.2011.0710
[115] Barba-Montoya J, dos Reis M, Yang Z (2017) Comparison of different strategies for using fossil calibrations to generate the time prior in Bayesian molecular clock dating. *Molecular Phylogenetics and Evolution* 114:386-400. https://doi.org/10.1016/j.ympev.2017.07.005
[116] dos Reis M, Gunnell GF, Barba-Montoya J, et al. (2018) Using phylogenomic data to explore the effects of relaxed clocks and calibration strategies on divergence time estimation: primates as a test case. *Systematic Biology* 67:594-615. https://doi.org/10.1093/sysbio/syy001
[117] Smith SA, Beaulieu JM, Donoghue MJ (2010) An uncorrelated relaxed-clock analysis suggests an earlier origin for flowering plants. *Proceedings of the National Academy of Sciences* 107:5897-5902. https://doi.org/10.1073/pnas.1001225107
[118] Barba-Montoya J, dos Reis M, Schneider H, et al. (2018) Constraining uncertainty in the timescale of angiosperm evolution and the veracity of a Cretaceous Terrestrial Revolution. *New Phytologist* 218:819-834. https://doi.org/10.1111/nph.15011
[119] De La Torre AR, Li Z, Van de Peer Y, et al. (2017) Contrasting rates of molecular evolution and patterns of selection among gymnosperms and flowering plants. *Molecular Biology and Evolution* 34:1363-1377. https://doi.org/10.1093/molbev/msx069
[120] Thomas JA, Welch JJ, Lanfear R, et al. (2010) A generation time effect on the rate of molecular evolution in invertebrates. *Molecular Biology and Evolution* 27:1173-1180. https://doi.org/10.1093/molbev/msq009
[121] Martin AP, Palumbi SR (1993) Body size, metabolic rate, generation time, and the molecular clock. *Proceedings of the National Academy of Sciences* 90:4087-4091. https://doi.org/10.1073/pnas.90.9.4087
[122] Sarich VM, Wilson AC (1967) Immunological time scale for hominid evolution. *Science* 158:1200-1203. https://doi.org/10.1126/science.158.3805.1200
[123] Doolittle RF, Blombäck B (1964) Amino-acid sequence investigations of fibrinopeptides from various mammals: evolutionary implications. *Nature* 202:147-152. https://doi.org/10.1038/202147a0
[124] Drummond AJ, Rambaut A (2007) BEAST: Bayesian evolutionary analysis by sampling trees. *BMC Evolutionary Biology* 7:214. https://doi.org/10.1186/1471-2148-7-214
[125] Bouckaert R, Heled J, Kühnert D, et al. (2014) BEAST 2: a software platform for Bayesian evolutionary analysis. *PLoS Computational Biology* 10:e1003537. https://doi.org/10.1371/journal.pcbi.1003537
[126] Yang Z (2007) PAML 4: phylogenetic analysis by maximum likelihood. *Molecular Biology and Evolution* 24:1586-1591. https://doi.org/10.1093/molbev/msm088
[127] Smith SA, O'Meara BC (2012) treePL: divergence time estimation using penalized likelihood for large phylogenies. *Bioinformatics* 28:2689-2690. https://doi.org/10.1093/bioinformatics/bts492
[128] Donoghue PCJ, Benton MJ (2007) Rocks and clocks: calibrating the Tree of Life using fossils and molecules. *Trends in Ecology & Evolution* 22:424-431. https://doi.org/10.1016/j.tree.2007.05.005
[129] Ho SYW (2014) The changing face of the molecular evolutionary clock. *Trends in Ecology & Evolution* 29:496-503. https://doi.org/10.1016/j.tree.2014.07.004
[130] Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
[131] Carrier G, Le Cunff L, Dereeper A, et al. (2012) Transposable elements are a major cause of somatic polymorphism in Vitis vinifera L. *PLoS ONE* 7:e32973. https://doi.org/10.1371/journal.pone.0032973
[132] Langergraber KE, Prüfer K, Rowney C, et al. (2012) Generation times in wild chimpanzees and gorillas suggest earlier divergence times in great ape and human evolution. *Proceedings of the National Academy of Sciences* 109:15716-15721. https://doi.org/10.1073/pnas.1211740109
[133] Nabholz B, Glémin S, Galtier N (2008) Strong variations of mitochondrial mutation rate across mammals—the longevity hypothesis. *Molecular Biology and Evolution* 25:120-130. https://doi.org/10.1093/molbev/msm248
[134] Kimura M (1969) The rate of molecular evolution considered from the standpoint of population genetics. *Proceedings of the National Academy of Sciences* 63:1181-1188. https://doi.org/10.1073/pnas.63.4.1181
[135] Gillespie JH, Langley CH (1979) Are evolutionary rates really variable? *Journal of Molecular Evolution* 13:27-34. https://doi.org/10.1007/BF01732751
[136] Fitch WM, Margoliash E (1967) Construction of phylogenetic trees. *Science* 155:279-284. https://doi.org/10.1126/science.155.3760.279
