# 第 2 章 哈迪–温伯格定律

**地位：已验证（作为零模型）。** 在一个随机交配、足够大且没有选择、突变和迁移的群体中，基因型频率经过一代就达到 p²、2pq、q² 并保持不变。这一代数关系是精确的。它在实际研究中充当零模型。真实群体出现偏离属于常态，偏离本身往往反映交配系统、群体结构、选择或基因型检测错误。

本仓库相关条目：[inbreeding-depression](../../theories/inbreeding-depression/THEORY.md)、[baker-law](../../theories/baker-law/THEORY.md)、[hardy-weinberg-equilibrium](../../theories/hardy-weinberg-equilibrium/THEORY.md)。

## 2.1 内容与历史

### 2.1.1 理论的陈述

哈迪–温伯格平衡（HWE）描述了一个无限大群体经过一代离散随机交配后的基因型分布。在常染色体位点上，设两个等位基因 A 和 a 的频率分别为 p 和 q = 1 − p，则等位基因频率保持为 p 和 q，基因型 AA、Aa 和 aa 的频率分别为 p²、2pq 和 q² [1, 5, 70]。推导很短。把亲代基因型 AA、Aa 和 aa 的频率记为 D、H 和 R，配子中 A 的频率就是 p = D + H/2。配子随机结合后，无论亲代 D、H 和 R 取何值，子代频率都变为 p²、2pq 和 q²。第二代仍维持这一比例，因为子代的等位基因频率依然是 p。这组比例可以画成 de Finetti 图上的一条抛物线，每个样本对应图中的一个点，坐标为三种基因型频率 [74]。随机交配只是充分条件，并非必要条件。Li 证明，在具有两个或多个等位基因的常染色体与性连锁系统中，被称为伪随机交配（pseudo-random mating）的特定非随机交配模式也能产生哈迪–温伯格比例 [63]。这一平衡常被用作检测选择、连锁、突变、近交和随机性的参照点 [5]。

### 2.1.2 历史与关键论文

1903 年，Castle 纠正了 Yule 的一项计算，并证明在随机交配且适合度相等时，群体会停留在选择停止时的基因型比例；这一论证已触及孟德尔基因型频率的稳定性，但尚未给出一般的双等位基因公式 [69]。1908 年，数学家 G. H. Hardy 回答了生物学家的一个疑问：为什么显性等位基因不会一直扩散到群体的四分之三？他从亲代基因型比例 p : 2q : r 出发，证明下一代为 (p+q)² : 2(p+q)(q+r) : (q+r)²，且当 q² = pr 时分布稳定 [1]。同年 1 月 13 日，Wilhelm Weinberg 在一次讲演中独立得到同一平衡，讲稿以 *Über den Nachweis der Vererbung beim Menschen* 发表 [70]。Stern 指出了 Weinberg 的优先权 [2]。Crow 和 Edwards 梳理了这段早期历史，涵盖 Castle、Yule 和 Pearson 的先前尝试 [3, 4]；Crow 还专门讨论了 Hardy、Weinberg 与“语言障碍” [62]。Edwards 后来强调，等位基因频率不变源于孟德尔分离本身，Hardy 的随机交配步骤才决定了基因型比例 [4]。Mayo 总结了这一定律百年来的内容与用途 [5]。

这一定律很快被推广。Jennings 讨论了多种繁育系统的数值结果，Robbins 把同一套代数引入性连锁因子 [122, 123]。Wright 证明，近交在无选择时仅把等位基因重新分配到不同基因型中，等位基因频率不变；他随后定义了近交系数 F，杂合度随之降为 2pq(1−F) [6, 71]。1951 年，他把这种偏离拆分为 FIS、FST 和 FIT，说明杂合子不足可以发生在局部、群体之间，或两者兼有 [105]。Wahlund 证明，把等位基因频率不同的亚群体样本混合后，会出现表观杂合子不足 [7]。Nei 后来将同一拆分表述为群体内和群体间的基因多样性 [106]。Haldane 推导了同源多倍体的配子系列和平衡条件，此时二倍体公式不再适用 [8]。Muller 此前已描述过四倍体报春花的一种新分离方式，Mather 则讨论了同源四倍体的分离与连锁 [126, 114]。Fisher 在多体遗传的基因型频率计算中计入了双减数，Geiringer 分析了四倍体和六倍体的染色单体分离 [112, 113]。在统计检验方面，Levene 和 Haldane 在给定观察等位基因计数的条件下，推导了随机交配的精确检验 [72, 73]。Lewontin 和 Cockerham 指出，在随机交配群体中用基因型频率做拟合优度检验来检测自然选择，功效很低 [92]。由于样本量或基因型频率较小时大样本近似易产生假阳性，Guo 和 Thompson 提出了多等位基因精确检验的快速算法 [64]，Wigginton、Cutler 和 Abecasis 则给出了适用于全基因组数据的高效双等位基因实现 [10]。

## 2.2 预测

### 2.2.1 对常染色体位点，无论起始基因型频率如何，一代随机交配就恢复 p²、2pq、q²

在等位基因频率为 p 和 q 的常染色体位点上，无限大群体只需一代离散随机交配，就能从任意起始基因型频率恢复为 p²、2pq 和 q² [1, 5]。若亲代基因型频率为 D、H 和 R，配子中 A 的频率为 p = D + H/2，下一代即达到 p²、2p(1−p) 和 (1−p)²。这一结论假定两性等位基因频率相等。Graffelman 和 Weir 表明，如果雌雄等位基因频率不同，第一代随机交配仅使等位基因频率等于二者均值，基因型频率要到第二代才达到哈迪–温伯格比例 [77]。他们还指出，常规的哈迪–温伯格检验假定两性等位基因频率相等，而常规的两性频率差异检验又假定符合哈迪–温伯格比例，并据此提出了将两个假设分开的精确检验和似然比方法 [77]。X 连锁位点无法一代到位，雌雄等位基因频率以阻尼振荡方式收敛，如图 2.4b 所示 [11, 123]。

### 2.2.2 没有漂变、选择、突变和迁移时，等位基因频率不变

孟德尔遗传本身就能保存变异。在没有演化驱动力时，p 和 q 保持恒定，显性等位基因不会仅仅因为显性而扩散 [1, 4, 5]。Hardy 自己关于短指症的数值例子也说明了这一点：经过一代随机交配后，显性表型的频率基本不变 [1]。

### 2.2.3 近交或自交按 (1−F) 的比例降低杂合子比例，但不改变等位基因频率

近交或自交将杂合度降为 2pq(1−F)，其中 F 为 Wright 的近交系数 [6]。此时基因型频率变为 p² + Fpq、2pq(1−F) 和 q² + Fpq。Wright 指出，在随机交配、近交或选型交配下，遗传因子的相对频率保持不变，只有选择才会永久改变这些频率 [71]。因此在没有选择和漂变时，近交只把等位基因重新分配到纯合子中，不改变等位基因频率 [6, 71]。在自交率为 s、其余交配随机的部分自交模型下，近交系数满足递推式 F_{t+1} = (s/2)(1 + F_t)，最终稳定在 FIS = s/(2−s) [109, 111]。图 2.5 展示了这一平衡及其趋近过程。当 s = 0.20、0.50、0.80、0.95 和 1.00 时，平衡值依次为 0.111、0.333、0.667、0.905 和 1.000。从 F = 0 出发，16 代后 s = 0.20 处达到 0.111111，s = 0.50 处达到 0.333333，s = 0.99 处达到 0.980185（平衡值为 0.980198）。Lande 和 Schemske 讨论了自交与近交衰退的共同演化，Ritland 给出了交配系统的多位点估计量 [109, 111]。Goodwillie、Kalisz 和 Eckert 综述了植物中的混合交配 [110]。Charlesworth 和 Willis 综述了使高自交率付出代价的近交衰退遗传学 [108]。Robertson 和 Hill 推导了偏离哈迪–温伯格比例的抽样方差，并说明了它们在估计近交系数中的用途 [95]。在 de Finetti 图上，这类偏离表现为落在抛物线下方的点，即 FIS > 0 的区域（图 2.4a）[74]。

### 2.2.4 结构化群体的混合样本出现杂合子不足（Wahlund 效应）

将等位基因频率不同的亚群体合并后，观测杂合度会低于按合并频率计算的期望值 [7]。即便每个亚群体自身都处于平衡状态，标记也可能无法通过标准的 HWE 检验 [33]。设两个等大群体的等位基因频率分别为 p1 和 p2，合并后的杂合度为 2p1(1−p1) 与 2p2(1−p2) 的均值，它比 2p̄(1−p̄) 小两倍的群体频率方差。Wahlund 不足是导致 FIS > 0 的另一条路径。单位点检验本身无法将其与群体内近交区分开（图 2.4a）[7, 15]。一旦识别出亚群体，层级 F 统计量就能拆分这两部分：FIS 度量局部随机交配的偏离，FST 度量亚群体间分化，FIT 则合并二者 [88, 104, 105]。Weir 和 Cockerham 给出了如今广泛使用的 F 统计量估计量 [104]。Holsinger 和 Weir 综述了在地理结构化群体中定义、估计和解释 FST 的方法 [107]。

![图 2.7](../figures/ch02/fig02_7_wahlund_effect_pooled_populations.png)

**图 2.7. Wahlund 效应：合并结构化的亚群体会造成杂合子不足。** (1) 两个亚群体各自处于哈迪–温伯格平衡。亚群体 1 的 p1 = 0.8，基因型频率为 AA = 0.64、Aa = 0.32、aa = 0.04；亚群体 2 的 p2 = 0.2，基因型频率为 AA = 0.04、Aa = 0.32、aa = 0.64。(2) 两者等量合并后，合并的等位基因频率为 p̄ = 0.5。(3) 合并样本中观察到的频率为 AA = 0.34、Aa = 0.32、aa = 0.34，即两个亚群体的平均值。若在 p̄ = 0.5 下符合哈迪–温伯格平衡，预期应为 AA = 0.25、Aa = 0.50、aa = 0.25。因此合并后的杂合度比 2p̄(1 − p̄) 低 2 Var(p) = 0.18，两类纯合子各过剩 Var(p) = 0.09，所以即使每个亚群体都处于平衡，标记也可能无法通过标准的哈迪–温伯格检验 [7, 33]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [7, 33]。

### 2.2.5 克隆繁殖冻结基因型

克隆繁殖会冻结现有基因型，使杂合度可能高于 2pq [13]。部分克隆性会减缓 FIS 向零渐近收敛的速度，即使在中等克隆率下，正负 FIS 值也能短暂持续 [55]。模拟研究表明，只有当克隆率超过 0.95 时，FIS 和连锁不平衡才会出现明显响应 [56]。Arnaud-Haond 等给出了在克隆群体研究中识别重复基因型的方法 [128]。没有克隆性时同样可能出现杂合子过剩。Workman 证明，部分负选型交配可以使杂合度维持在哈迪–温伯格期望之上 [130]。隔离打破（原先分开的群体开始交配）以及造成假杂合子的基因型检测错误，也能产生同样的过剩 [117, 118]。因此，负的 FIS 本身不能直接作为选择的证据。

### 2.2.6 X 连锁位点、多倍体和受选择的位点各自需要不同的期望

在 X 连锁位点上，半合子雄性携带重要信息，两性间等位基因频率的差异本身就提示偏离 [11]。儿子的单条 X 染色体来自母亲，因此下一代雄性频率等于当前雌性频率，即 p_m,t+1 = p_f,t；女儿从父母各得一条 X，故 p_f,t+1 = (p_f,t + p_m,t)/2。两性频率之差每代变号并减半：(p_f,t+1 − p_m,t+1) = −(1/2)(p_f,t − p_m,t)。雌雄等位基因频率以阻尼振荡方式趋向共同值，雌性基因型频率也要等振荡减弱后才达到哈迪–温伯格比例（图 2.4b）[11, 123]。Graffelman 和 Weir 据此发展了同时纳入两性的卡方、似然比、精确和置换检验 [11]。Clayton 讨论了 X 染色体上的关联检验，说明了雄性半合子对基因型编码的影响 [124]。在多倍体中，多体遗传、四体遗传和双减数都会改变平衡期望 [8, 52, 54]。无双减数的四体遗传下，随机染色体分离产生的配子等位基因计数服从二项分布，五种四倍体基因型由这些配子随机结合形成。双减数把姐妹染色单体片段放进同一配子，使纯合度高于上述染色体期望 [112, 113, 116]。Stift 等构建了涵盖二体、四体和中间遗传的分离模型 [115]。Huang 等推导了偶数倍性下存在双减数时的平衡基因型频率 [116]。对于两个以上等位基因，哈迪–温伯格比例推广为纯合子 pi² 和杂合子 2pi pj，精确检验需枚举或抽取与观察等位基因计数相容的基因型阵列 [64, 72]。选择同样会引起偏离，例如隐性有害变异在纯合子中被清除或在杂合子中受青睐 [16]。Lachance 表明，在现实的选择系数下，这类偏离幅度很小，需要大样本才能检出 [121]。

## 2.3 支持证据

### 2.3.1 在大型随机交配样本中的拟合

这一定律是孟德尔传递的数学推论。只要假设成立，推导必然成立。大型随机交配群体（例如人类基因分型研究中的对照组）在绝大多数检测良好的位点上都符合这一比例，偏离哈迪–温伯格比例也因此被用作基因型数据的质控过滤条件 [9, 10]。Wellcome Trust Case Control Consortium 对七种常见病的 14,000 个病例和 3,000 个共享对照进行了基因分型；随后的全基因组资源扩展到人类遗传变异的全球参考面板，以及 ExAC 中的 60,706 个外显子组 [101, 102, 103]。对 X 染色体而言，雄性样本同样提供信息，两性等位基因频率差异即可提示偏离 [11]。

### 2.3.2 已验证的推广：自交与群体结构（F 与 Wahlund 公式）

推广形式同样得到了验证。自交和群体结构造成的杂合子不足符合 F 和 Wahlund 公式，小规模、部分克隆群体中 FIS 的分布也已有精确理论 [12, 13]。图 2.5 展示了部分自交情形：平衡值 FIS = s/(2−s) 从 F = 0 开始趋近，中等自交时收敛很快，s 接近 1 时则很慢。

## 2.4 反面证据与局限

这一定律本身并未被推翻，但它的统计检验常被误用。

### 2.4.1 功效不足

Salanti 等发现，2002 年的多数遗传关联研究样本太小，连中等程度的近交都检不出，且对照组中的部分偏离未被报告 [14]。Lewontin 和 Cockerham 早已指出，在随机交配群体中用基因型频率做拟合优度检验来检测自然选择，功效很低 [92]。图 2.6a 给出了近交情形下的具体数值。在次要等位基因频率 0.20、2,000 次重复、种子 20261126、双侧精确检验 α = 0.05 的条件下，FIS = 0.05 时的拒绝率在 n = 50 时为 0.0460，n = 200 时为 0.0955，n = 1,600 时为 0.4890。当 FIS = 0.20 时，拒绝率在 n = 50 时为 0.2315，n = 200 时为 0.7260，n = 800 时为 1.0000。因此，几百个个体的样本即使 FIS 达到 0.05 或 0.10，也常常无法拒绝哈迪–温伯格比例。不拒绝零假设，不能证明交配随机，也不能排除选择 [92, 121]。Lachance 同样证实，现实选择系数引起的偏离非常微弱 [121]。

### 2.4.2 检验方法不对

简单卡方检验在次要等位基因计数较少时会导致 I 类错误率膨胀，即使样本量达到 1,000 个个体、次要等位基因约 100 份拷贝也不例外。精确检验解决了这一问题 [10]。给定等位基因计数时，杂合子计数的精确零分布由 Levene 和 Haldane 导出 [72, 73]。Emigh 比较了多种哈迪–温伯格检验，发现若干方法功效相近，但稀有等位基因会使部分检验无法检出远交 [94]。Rousset 和 Raymond 将杂合子过剩与不足分别作为不同的备择假设处理 [96]。Rohlfs 和 Weir 推导了检验统计量的分布 [97]。Graffelman 和 Moreno 后来证明，标准精确 P 值偏保守（在次要等位基因频率较低时尤甚），而中位 P 值（mid P value）能使 I 类错误更接近名义水平并提高功效 [76]。图 2.6b 展示了 n = 200、哈迪–温伯格零假设下的对比。次要等位基因频率为 0.02 时，卡方、精确检验和中位 P 值的拒绝率分别为 0.0695、0.0105 和 0.0415；频率为 0.50 时，三者分别为 0.0530、0.0475 和 0.0475。针对多等位基因位点，Guo 和 Thompson 的算法无需大样本近似即可估计精确显著性水平 [64]。Engels 将精确条件检验类比于 Fisher 精确检验，并为大样本提供了完全枚举和蒙特卡洛算法 [91]。

### 2.4.3 原因混淆

Waples 指出，许多研究混淆了统计显著与生物学意义，也没有区分基因型检测错误与群体结构、选择及交配系统 [15]。在 ExAC 数据中，Chen 等发现杂合度增加多提示基因型检测错误，而杂合度丢失则指向群体亚结构或常见缺失多态性 [31]。Wittke-Thompson、Pluzhnikov 和 Cox 说明了如何在不同疾病模型下，把病例、对照或二者中的偏离解读为检测错误、选择或关联 [93]。Zou 和 Donner 论证，哈迪–温伯格检验不应被用来识别基因型检测错误；在非匹配病例–对照数据中，在关联检验前先做 HWE 检验既无必要，也可能有害 [131]。Nielsen、Ehm 和 Weir 则提出，可利用标记位点上的哈迪–温伯格不平衡来检测标记–疾病关联 [125]。无效等位基因也会造成表观杂合子不足。Chakraborty 等在 DNA 分型数据中讨论了这一现象，De Meeûs 后来表明无效等位基因和 Wahlund 效应对 FIS 与 FST 的影响并不相同 [119, 87]。

### 2.4.4 杂合子过剩

Abramovs 等在 137,842 个人类基因组中找到了 161 个杂合子过剩变异。受限于分型质量和样本量，这一筛选并不完备，但检出的变异富集于隐性遗传病基因，涵盖 HBB 和 CFTR 上已知的杂合子优势位点 [16]。负选型交配、克隆冻结基因型、隔离打破以及假杂合子检出，同样会造成杂合度过剩 [13, 117, 118, 130]。遇到显著的杂合子过剩，应先排查交配系统、近期混合与分型质量，再考虑平衡选择。

### 2.4.5 旁系同源位点

被合并的重复位点常表现为杂合子过多且读段比例偏斜。McKinney 等正是利用这两个特征，在简化基因组测序数据中标记出旁系同源位点 [17]。拷贝数变异会产生类似假象：缺失会丢掉一个等位基因并造成表观杂合度丢失，而被合并到同一参考位点的重复旁系同源基因则会造成表观杂合度增加 [30, 31, 127]。

### 2.4.6 多倍体

多倍体测序读段的基因型检测容易受到等位基因偏差、过度离散和离群值干扰 [18]。同源多倍体的平衡检验还必须纳入双减数 [19]。低覆盖度进一步促使研究者开发适用于同源和异源多倍体的基因型似然模型 [50]，以及用于经验贝叶斯基因分型的中等灵活性先验 [51]。若直接对四倍体数据套用二倍体哈迪–温伯格过滤，检验的就是错误的零模型 [8, 19, 116]。

## 2.5 地位与理由

### 2.5.1 地位标签及其理由

**作为零模型已验证。** 推导本身精确无误，在其假设成立处均获确认。自然群体几乎不可能满足全部假设，因此偏离提供的是信息，并不构成反驳。真正有用的问题在于“哪条假设不成立”，答案取决于偏离方向、有多少位点共享这一偏离，以及偏离是否随读段深度变化（图 2.3）。检验结果不显著同样只反映统计功效，无法证明每条假设都成立（图 2.6）[14, 92]。

### 2.5.2 什么结果会改变判断

Hardy 的推导以孟德尔分离为前提，即杂合子将每个等位基因传给一半配子 [1, 4]。Hartl 讨论了非孟德尔分离的群体后果，证明减数分裂驱动会相对于孟德尔零模型改变等位基因频率和基因型频率 [75]。如果分离本身在全基因组范围内系统偏离 1:1 传递，核心定理作为全基因组描述就会失效。从经验上看，若大型、无结构、随机交配且分型准确的样本在无生物学或技术原因时，持续表现出方向一致的全基因组偏离，其零模型地位也会动摇。实际研究中需要调整的是零模型本身。面对结构化群体、存在双减数的同源多倍体或部分克隆物种，需要采用扩展的零模型，无需放弃这一框架 [19, 33, 55]。

## 2.6 植物、作物与葡萄

### 2.6.1 自交作物

自交作物在全基因组范围内表现出由自交率决定的杂合子不足。如果杂合子数恰好等于 2pq，反而值得怀疑 [6, 81]。在部分自交下，预期不足对应图 2.5 中的平衡 FIS = s/(2−s)，不宜套用通用的远交过滤 [109, 110]。Pavan 等指出，自花授粉作物的自然群体和自交系群体高度纯合，即使杂合度不高也可能存在问题，并建议用近交系数 FIT 过滤这类位点，无需原样套用远交群体的哈迪–温伯格过滤 [81]。

### 2.6.2 克隆和部分克隆物种

Balloux 等表明，高比例克隆繁殖会提高杂合度并降低 FST [13]；Stoeckel 和 Masson 给出了部分无性繁殖下 FIS 的完整分布（图 2.1）[12]。多位点 FIS 为负是克隆性的典型标志。Halkett 等综述了在以克隆繁殖为主的生物中检测偶发有性生殖的方法 [20]。模拟显示，现实样本量会系统性低估克隆率，往往低估一到两个数量级，作者因此建议重新评估主要依赖基因型丰富度的解读 [56]。在 241 份木薯材料中，驯化瓶颈和克隆繁殖固定了许多有害氨基酸改变，有限的重组使有害突变难以被清除，育种则通过将最具破坏性的隐性突变掩蔽在杂合状态中来维持产量 [57]。

### 2.6.3 葡萄

栽培葡萄靠扦插繁殖，种质圃中常见克隆和同物异名。一个品种实际上就是一个二倍体基因型。Laucou 等用 20 个 SSR 标记分析了 4,370 份材料，得到 2,836 个不同指纹，酿酒葡萄品种平均杂合度达 0.76，并设定了区分克隆变异与不同品种的阈值 [21]。Lacombe 等用同一套标记解析了 828 个品种的完整亲本 [22]。Myles 等在 1,000 多份栽培和野生样本中发现遗传多样性高、连锁不平衡衰减快，且存在复杂的近亲系谱网络 [23, 24]。法国野生葡萄（sylvestris）的 LD 衰减比栽培品种快得多 [25]。Dong 等分析了 3,525 份栽培和野生材料，提出约 11,000 年前的两次同时驯化 [26]。用于关联分析的群体必须先处理结构和亲缘关系，哈迪–温伯格检验才有意义 [27]。驯化葡萄比野生祖先携带更多杂合有害突变，部分归因于克隆庇护效应 [67]；结构变异在克隆谱系中以隐性杂合子形式积累，霞多丽（Chardonnay）中七分之一的基因处于半合子状态 [68]。Xiao 等在黑皮诺系谱中比较了杂交、自交和克隆：自交降低杂合度，克隆提高杂合度，连续自交后在有害变异处于互斥相的区域仍保留杂合 [28]。

### 2.6.4 实际做法

先去除克隆和同物异名，再合并不相关的品种。把样本当作结构化群体处理，并预期克隆种质中许多位点的杂合度会高于随机交配的期望。

## 2.7 用公开数据检验

### 2.7.1 数据

作物多样性群体的公开变异集，例如 [26] 或 [29] 中的葡萄重测序群体，以及样本来源和用途元数据。

### 2.7.2 工具

二倍体可用 PLINK `--hardy` 或 VCFtools `--hardy` 做精确检验 [98, 99, 100]。X 连锁标记可用 R 包 `HardyWeinberg` [11]。同源多倍体可用 `updog` 和 `hwep` 进行基因型检测和平衡检验 [18, 19]。其他常用工具包括用于双等位基因标记的 `HardyWeinberg` 包 [66]、用于原始测序数据或基因型似然分析的 `ANGSD` [59]，以及用于 GWAS 质量控制的 PLINK 和 R 教程 [34]。Laurie 等整理了全基因组基因型数据的质量控制与质量保证流程，覆盖关联检验前的各项检查 [120]。

### 2.7.3 分析

分析按以下七步展开。(1) 按状态同一性去除克隆和同物异名。(2) 按遗传类群拆分。(3) 在每个类群内做精确检验并计算每位点的 FIS。(4) 将 FIS 对读段深度、对杂合子读段比例偏差作图：杂合子过多且读段比例偏斜的位点是旁系同源位点候选 [17]。(5) 把全基因组 FIS 分布与自交或克隆的期望比较，包括图 2.5 中的部分自交平衡。(6) 将每个位点投射到 de Finetti 图上；对 X 连锁标记，比较样本中雌雄等位基因频率（图 2.4）。(7) 在每个不显著的检验旁报告样本量和次要等位基因频率，因为图 2.6 显示，在 n = 200 且 FIS = 0.05 时，功效仍低于 0.10。脚本 [`scripts/ch02_hwe_figures.py`](../scripts/ch02_hwe_figures.py) 模拟了杂合度偏离（图 2.2）。脚本 [`scripts/fig02_4_definetti_xlinked_hwe.py`](../scripts/fig02_4_definetti_xlinked_hwe.py) 绘制 de Finetti 图和 X 连锁递推（图 2.4）。脚本 [`scripts/fig02_5_selfing_fis_equilibrium.py`](../scripts/fig02_5_selfing_fis_equilibrium.py) 绘制部分自交平衡（图 2.5）。脚本 [`scripts/fig02_6_hwe_test_power.py`](../scripts/fig02_6_hwe_test_power.py) 绘制精确检验的功效和 I 类错误（图 2.6）。

### 2.7.4 什么结果会推翻它

一个随机交配、无结构、分型良好的样本中，大量位点朝同一方向偏离，却找不到任何选择、交配系统或技术原因。目前尚未发现这种情况。

## 2.8 近年新发现（2015–2026）

### 2.8.1 生物样本库规模和泛基因组基因分型中以偏离 Hardy–Weinberg 作质量控制

2004 年，Hosking 等在来自 443 个 SNP 的 107,000 个基因型中发现，313 个次要等位基因频率高于 0.05 的检测中有 36 个（11.5%）偏离 HWE（P < 0.05），其中 21 个存在基因型检测错误，5 个为非特异性检测 [65]。2015 年至 2026 年间，人类基因组数据规模大幅跃升。UK Biobank 纳入了约 500,000 名参与者 [35]；gnomAD 汇集了 125,748 个外显子组和 15,708 个基因组，在过滤测序和注释伪影后鉴定出高置信度的预测失活变异 [36]；TOPMed 则包含 53,831 个全基因组和超过 4 亿个变异，其中 97% 频率低于 1% [37]。

在千人基因组计划（1000 Genomes Project）数据中，Graffelman 等发现所有染色体上的不平衡均超出随机预期，其中约 60% 源于杂合子过剩 [30]。不平衡随极端读段深度变化，且在片段重复和简单串联重复区域高出 11 倍，显著不平衡的变异正集中于此 [30]。Sudmant 等发表了 2,504 个人类基因组的结构变异整合图谱；若忽略拷贝数，这类变异也会模拟哈迪–温伯格偏离 [127]。在 3,204 个 ExAC 基因型分布中，Chen 等观察到 134 处 HWE 偏离，其中 41 处（1.3%）为杂合度丢失，93 处（2.9%）为杂合度增加。杂合度增加与低基因分型率、插入/缺失变异和高次要等位基因频率相关，与插入/缺失的关联及易交叉杂交区域的杂合子过剩在千人基因组数据中得到证实，而杂合度丢失则指向群体亚结构或常见缺失多态性等自然变异 [31]。

HWE 过滤可能扭曲下游推断。在 RADseq 数据集中，Pearman 等表明将样本合并后移除偏离 HWE 的位点会显著降低推断出的群体结构 [32]。Hao 和 Storey 引入了结构化 HWE 检验（structural HWE）以纳入群体结构 [33]。Hsu 综述了群体基因组学中的哈迪–温伯格过滤，主张将其作为结合假设的决定，不应视作默认的质量控制步骤 [129]。在 150,119 个 UK Biobank 基因组中，Halldorsson 等排除了哈迪–温伯格 P 值低于 10⁻³⁰、或杂合子过剩超出 0.5–1.5 的 SNP 和 indel 变异，并报告了 895,055 个结构变异 [78]。Shyr 等指出，对 60,545 个多族群全基因组直接套用同质样本的 HWE 检验在统计上无效，他们先预测同质祖源分组再在组内评估 HWE；在 P 值阈值 10⁻⁵ 下，分组检验仅去除 0.3% 的变异，而两种较粗的祖源划分分别去除了 19% 和 22% [84]。针对结构变异，Hickey 等表明 vg 工具包中的变异图能有效支持短读长结构变异基因分型 [39]。Sirén 等提出了 Giraffe，可在标准计算资源下改进包含 SNP 和结构变异的多态性区域的泛基因组比对 [38]。与基于 GRCh38 的流程相比，由 47 个分相二倍体组装构建的人类泛基因组参考草案将小变异发现错误降低了 34%，并将每个单倍型的结构变异检出率提高了 104% [40]。Ebler 等用 PanGenie 根据泛基因组单倍型和短读长 k-mer 计数对结构变异进行基因分型，并检验预测基因型是否符合 HWE [85]。Ma 和 Chaisson 用泛基因组对拷贝数可变基因进行基因分型，报告 99.25% 的亚组处于哈迪–温伯格平衡，少数较短或标记不足的基因则表现出广泛不平衡 [86]。

### 2.8.2 从古基因组读取纯合片段和近交

古基因组学能够利用适应事件之前、期间和之后的样本直接观测自然选择。相关研究包括对生活于公元前 6500 年至公元前 300 年间的 230 名西欧亚人的全基因组扫描 [41]，对公元前 12000 年至公元前 500 年间东南欧及周边地区 225 个个体的祖源动态分析 [44]，以及覆盖所有有人居住大洲的人群变迁综述 [42]。纯合片段（ROH）是父母双方传递相同单倍型时产生的长纯合区段，反映了个体的人口历史 [47]。即使在远交人类基因组中，ROH 也十分常见 [47]。在千人基因组计划最终阶段 26 个群体的 2,500 多名个体中，近四分之一存在近交，约 4% 的个体表现出相当于或高于表亲后代的近交系数 [48]。

在古 DNA 中，Ringbauer 等利用现代分相参考面板，在 ≥0.3× 覆盖度下稳健检出了长于 4 厘摩（centimorgans）的 ROH [45]。在过去 45,000 年的 1,785 名古人类中，大多数群体中表亲或更近亲属通婚的比例很低，背景父母亲缘关系在定居农业出现的同时或不久后显著下降，这可能与局部群体规模扩大有关 [45]。这一发现与约 34,000 年前相近合葬于俄罗斯西部的四名早期人类一致。他们来自有效群体规模较小的群体，但彼此并非极近亲属，作者推测他们属于更大交配网络中的单一社会群体 [43]。将单倍型共享扩展到个体之间后，Ringbauer 等引入了 ancIBD，可在 >0.25× 全基因组或 >1× 1240k 捕获覆盖度下检测 >8 cM 的同源一致（IBD）片段，在 4,248 名古欧亚人中识别出远至六级的亲属，并揭示了颜那亚（Yamnaya）与绳纹陶文化（Corded Ware）人群之间的近期共祖关系 [46]。

## 2.9 常见错误

1. 在结构化或克隆样本中用 HWE 做过滤，从而丢掉真实位点。
2. 在排除旁系同源位点和分型错误之前，就把杂合子过剩解读为平衡选择。
3. 用毫无功效的检验报告“符合 HWE”。在图 2.6a 中，n = 200 且 FIS = 0.05 时，精确检验的功效仅为 0.0955。
4. 在次要等位基因频率较低时使用卡方检验。在图 2.6b 中，n = 200 且次要等位基因频率为 0.02 时，零假设下卡方拒绝率为 0.0695，精确检验的拒绝率为 0.0105。
5. 用哈迪–温伯格 P 值过滤病例，或过滤合并后的病例–对照样本，从而丢掉偏离本身就是关联信号的标记 [93, 125, 131]。
6. 把二倍体哈迪–温伯格零模型用于同源四倍体基因型检测，忽略双减数 [19, 116]。
7. 仅在雌性中检验 X 连锁标记，忽略半合子雄性，从而漏掉两性等位基因频率差异和基因型检测错误 [11]。
8. 在 RADseq 数据集中应用未经详细记录的合并 HWE 过滤，显著降低推断出的群体结构 [32]。

## 2.10 未解决的问题

### 2.10.1 在低深度测序的多倍体作物中，如何让平衡检验可靠？

二倍体方法通常不适用于多倍体。重复染色体、等位基因偏差、过度离散、离群值及不确定的等位基因剂量都会扭曲基因型检测，低测序深度下尤甚 [18, 50]。在同源多倍体中，双减数指减数分裂期间姐妹染色单体片段共同迁移至同一配子的现象，会进一步改变平衡期望 [19]。现有工具解决了部分环节：采用中等灵活性先验的经验贝叶斯方法（`updog`）改进了多倍体基因分型 [18, 51]，基因型似然模型（`EBG`）降低了同源和异源多倍体在低覆盖度下的估计误差 [50]，似然与 U 统计量自助法检验则纳入了双减数和基因型不确定性 [19]。Cooke、Wedge 和 Lunter 在由 Genome in a Bottle 二倍体构建的合成四倍体和六倍体真值集上比较了多倍体小变异检测工具，发现在 30× 深度下，四倍体约每 11 个基因型检测有 1 个错误，六倍体约每 6 个有 1 个错误，而二倍体约每 200 个有 1 个错误 [79]。Clark 等表明，带有群体结构先验的贝叶斯基因型检测可降低四倍体在低深度下的错误 [80]。这些基准衡量的是基因型错误，尚未涉及平衡检验。要解决这一问题，仍需将考虑双减数的平衡检验直接与低深度基因型似然模型结合，并在多倍体作物系谱或高深度真值集上验证 [19, 79, 80]。

### 2.10.2 克隆作物中的杂合子过剩，有多少来自对连锁有害变异纯合子的选择，而不仅是克隆性？

克隆繁殖会冻结杂合基因型 [13]。在木薯中，有限的重组使有害突变难以被有效清除 [57]，因此杂合子过剩可能同时反映中性克隆保存以及对隐性有害等位基因纯合子的选择。木薯的驯化瓶颈和克隆繁殖共同使有害等位基因数量增加了 26%，育种则将最具破坏性的隐性突变掩蔽在杂合状态中 [57]。在葡萄中，驯化品种比野生祖先携带更多杂合有害突变 [67]，结构变异在克隆谱系中以隐性杂合子形式积累 [68]，黑皮诺经过九代连续自交后，基因组仍有 4.3% 保持杂合，大效应有害变异和结构变异在这些区域处于互斥相 [28]。Gilbert 等表明，当互补的有害单倍型掩蔽隐性突变时，多位点关联超显性可以在低重组区域维持多样性 [82]。Kistler 等分析了 573 个木薯基因组，发现子代杂合度高于根据亲本基因型的预期，他们将其解释为克隆繁殖下对全基因组杂合度的选择，用以掩蔽隐性有害突变 [83]。这些研究记录了杂合度富集，但并未在克隆作物中把中性克隆冻结与关联超显性分开。要完成拆分，仍需要多代自交或杂交系谱，并结合分相组装和适合度测定 [28, 82, 83]。

### 2.10.3 在混有克隆、野生样本和杂种的群体中，HWE 过滤阈值该怎么设，才能去除错误而不去掉真实的生物学信号？

HWE 过滤常用于去除基因型检测错误。然而 Pearman 等在 RADseq 数据集中发现，过滤方案很少被详细记录到可重复的程度，且在 HWE 过滤前合并样本会显著降低推断出的群体结构 [32]。在葡萄等作物多样性群体中，种质集合同时包含克隆繁殖的栽培品种、野生近缘种和种间杂种 [21, 27]，单一的合并 HWE 阈值可能不成比例地丢弃反映真实克隆性或群体分化的位点。按遗传类群拆分、按状态同一性去除克隆以及区分杂合度增加与丢失偏离虽有帮助 [17, 31]，但本文引用的文献均未在混合的克隆、野生和杂种群体中检验此类方案。Migicovsky 等在分析野生和栽培葡萄育种材料时，在合并样本后去除了未通过 P < 0.001 哈迪–温伯格检验的 SNP [90]。Pavan 等警告，当作物群体有结构或含有自交个体时，哈迪–温伯格过滤并不安全，真实位点可能被误删 [81]。这两项研究均未在混合克隆、野生和杂种群体中对错误去除与多样性保留进行基准测试，仍需后续的模拟和经验比较 [32, 81, 90]。

### 2.10.4 基因型为概率性或拷贝数可变时，应如何检验 Hardy–Weinberg？

大多数二代测序方法将 HWE 用作先验。但许多驯化、部分自交和无性繁殖生物强烈偏离 HWE，对于这类物种和低覆盖度数据，应在基因型检测前先估计近交系数 [58]。最大似然法对测序错误和双亲染色体抽样进行建模 [49]，`ANGSD` 则直接基于原始读段或基因型似然进行分析 [59]。拷贝数变异带来了另一重挑战：在千人基因组数据中，片段重复和简单串联重复区域的哈迪–温伯格不平衡高出 11 倍 [30]；ExAC 中的杂合度丢失偏离更常出现在缺失多态性区域内 [31]；低覆盖度多倍体模型也必须处理重复染色体 [50]。现有文献分别处理了基因型不确定性 [49, 58] 和拷贝数变异 [30, 31]，尚无研究将二者结合到同一个平衡检验中。泛基因组基因分型工具如今可输出基因型似然或拷贝数检测结果，随后再做常规的哈迪–温伯格检查 [85, 86]。这类流程仍把基因型不确定性和结构变异状态当作分开的步骤。要解决这一问题，需将基因型似然与泛基因组解析的结构变异状态纳入同一平衡模型，并在长读长解析的真值数据集上验证 [49, 85, 86]。

### 2.10.5 多倍体、克隆和部分自交样本的合适零模型是什么？

二倍体期望不能直接套用于多倍体 [52, 53]。混合交配和克隆性会进一步改变这些期望 [54, 55, 56]。在同源多倍体中，混合交配和双减数共同影响平衡期望；Hardy 推导了多体遗传下近交和同一性不平衡的矩估计量，并在模拟中发现基于同一性不平衡的自交率估计量对双减数保持稳健 [54]。在部分克隆二倍体中，Reichel 等表明 FIS 向零收敛缓慢，即使在中等克隆率下，正负 FIS 值也能短暂持续 [55]；Stoeckel 等发现只有当克隆率超过 0.95 时，遗传指标才会出现明显响应 [56]。选择合适的零模型依赖于已知的交配系统和倍性，而这两者本身往往正是数据所要推断的对象。要解决这一问题，需要结合基因型指标、多位点分布和时间序列数据的联合推断框架，并在模拟和经验混合交配群体中加以检验 [55, 56]。

### 2.10.6 表观纯合过剩中，Wahlund 效应与近交各占多少？

群体亚结构（Wahlund 效应）和近交都会导致杂合子不足。单位点 HWE 检验本身无法区分二者 [6, 7, 33]。Weir 和 Goudet 将群体结构、亲缘关系和近交重新定义为明确相对于参考等位基因集合的参数 [60]，Hao 和 Storey 则通过结构化 HWE 检验将 HWE 检验推广到结构化群体 [33]。在个体水平上，纯合片段（ROH）可将近期父母亲缘关系与背景人口历史区分开来 [45, 47]；模拟显示，F ROH 给出了准确的近交估计，而在基础群体等位基因频率已知时，基于标记频率的估计量与同源一致近交高度相关 [61]。FSuite 对混合保持稳健 [48]，期望最大化方法则可从低覆盖度测序数据中估计个体近交 [58]。De Meeûs 和 Goudet 给出了用于嵌套群体结构的层级 F 统计量 [88]；De Meeûs 后来表明，在单个混合样本中，Wahlund 效应和无效等位基因对 FIS 与 FST 的影响不同，因此 FIS–FST 正相关本身并不能干净地诊断 Wahlund 效应 [87]。Kardos 和 Waples 表明，低覆盖度测序以及合并已分化的狼群体，会偏倚近交和杂合度估计 [89]。这些研究提供了拆分所需的部分工具，但尚未在同一组混合数据集上同时比较结构化 HWE、ROH 长度分布和层级 F 统计量 [33, 87, 88, 89]。

## 图

![图 2.1](../figures/ch02/published/stoeckel2014_fig1.png)

**图 2.1.** 平衡时 FIS 的离散概率分布随无性繁殖率 c 的变化（c = 0，黑；0.3，灰；0.5，紫；0.7，蓝；0.9，绿；0.99，黄；0.999，浅橙；0.9999，深橙）。原样转载自 Stoeckel S, Masson J-P (2014) The exact distributions of FIS under partial asexuality in small finite populations with mutation. *PLoS ONE* 9:e85228, Figure 1. https://doi.org/10.1371/journal.pone.0085228。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 2.2](../figures/ch02/fig02_2_heterozygosity_departures_sim.png)

**图 2.2.** 随机交配与四种偏离（自交、Wahlund 混合、克隆、合并的旁系同源位点）下观测杂合度与等位基因频率的关系。模拟数据（每个位点 200 个个体）；由 [`scripts/ch02_hwe_figures.py`](../scripts/ch02_hwe_figures.py) 生成。

![图 2.3](../figures/ch02/fig02_3_reading_departures_schematic.png)

**图 2.3.** 如何解读偏离哈迪–温伯格比例。本书绘制的示意图，步骤参照 [15]。

![图 2.4](../figures/ch02/fig02_4_definetti_xlinked_hwe.png)

**图 2.4.** （a）基因型频率的 de Finetti 图。黑线是哈迪–温伯格抛物线。曲线下方的点 FIS > 0，符合近交或 Wahlund 混合的预期；曲线上方的点 FIS < 0，符合杂合子过剩的预期，包括被合并的旁系同源位点。绿色三角是等位基因频率分别为 0.20 和 0.80 的两个哈迪–温伯格群体的等量混合。（b）从雌性等位基因频率 0.15、雄性等位基因频率 0.85 出发的确定性 X 连锁递推。等位基因频率振荡趋向共同值，雌性杂合度趋向哈迪–温伯格期望 2pq。本书绘制；由 [`scripts/fig02_4_definetti_xlinked_hwe.py`](../scripts/fig02_4_definetti_xlinked_hwe.py) 生成，种子 20261126。几何关系参照 [74]；X 连锁递推参照 [11]。

![图 2.5](../figures/ch02/fig02_5_selfing_fis_equilibrium.png)

**图 2.5.** 部分自交平衡及其趋近过程。（a）平衡 FIS = s/(2−s) 随自交率 s 的变化。标出的值为：s = 0 时 0.000，s = 0.20 时 0.111，s = 0.50 时 0.333，s = 0.80 时 0.667，s = 0.95 时 0.905，s = 1 时 1.000。（b）从 F_0 = 0 出发、s = 0.20、0.50、0.90 和 0.99 的确定性递推 F_{t+1} = (s/2)(1 + F_t)。16 代后的值分别为 0.111111、0.333333、0.818180 和 0.980185，对应平衡值 0.111111、0.333333、0.818182 和 0.980198。本书绘制；由 [`scripts/fig02_5_selfing_fis_equilibrium.py`](../scripts/fig02_5_selfing_fis_equilibrium.py) 生成。递推遵循 [109, 111] 中的混合交配论证。

![图 2.6](../figures/ch02/fig02_6_hwe_test_power.png)

**图 2.6.** 哈迪–温伯格检验的功效与 I 类错误。种子 20261126；2,000 次重复；α = 0.05。（a）次要等位基因频率 0.20 时，双侧精确检验的功效随样本量变化，FIS = 0.05、0.10 和 0.20。n = 50 时拒绝率为 0.0460、0.0905 和 0.2315。n = 200 时为 0.0955、0.2575 和 0.7260。n = 800 时为 0.2820、0.7535 和 1.0000。n = 1,600 时为 0.4890、0.9645 和 1.0000。虚线标出功效 0.80。（b）n = 200、哈迪–温伯格比例下，卡方检验、标准精确检验和中位 P 值精确检验的 I 类错误。次要等位基因频率为 0.02 时，拒绝率为 0.0695、0.0105 和 0.0415。次要等位基因频率为 0.50 时，为 0.0530、0.0475 和 0.0475。虚线标出 0.05。本书绘制；由 [`scripts/fig02_6_hwe_test_power.py`](../scripts/fig02_6_hwe_test_power.py) 生成。精确检验遵循 [10, 72, 73]；中位 P 值遵循 [76]。

## 参考文献

1. Hardy GH (1908) Mendelian Proportions in a Mixed Population. *Science* 28:49-50. https://doi.org/10.1126/science.28.706.49
2. Stern C (1943) The Hardy-Weinberg Law. *Science* 97:137-138. https://doi.org/10.1126/science.97.2510.137
3. Crow JF (1988) Eighty years ago: the beginnings of population genetics. *Genetics* 119:473-476. https://doi.org/10.1093/genetics/119.3.473
4. Edwards AWF (2008) G. H. Hardy (1908) and Hardy–Weinberg Equilibrium. *Genetics* 179:1143-1150. https://doi.org/10.1534/genetics.104.92940
5. Mayo O (2008) A Century of Hardy–Weinberg Equilibrium. *Twin Research and Human Genetics* 11:249-256. https://doi.org/10.1375/twin.11.3.249
6. Wright S (1922) Coefficients of Inbreeding and Relationship. *The American Naturalist* 56:330-338. https://doi.org/10.1086/279872
7. Wahlund S (1928) Zusammensetzung von Populationen und Korrelationserscheinungen vom Standpunkt der Vererbungslehre aus betrachtet. *Hereditas* 11:65-106. https://doi.org/10.1111/j.1601-5223.1928.tb02483.x
8. Haldane JBS (1930) Theoretical genetics of autopolyploids. *Journal of Genetics* 22:359-372. https://doi.org/10.1007/BF02984197
9. Anderson CA, Pettersson FH, Clarke GM, et al. (2010) Data quality control in genetic case-control association studies. *Nature Protocols* 5:1564-1573. https://doi.org/10.1038/nprot.2010.116
10. Wigginton JE, Cutler DJ, Abecasis GR (2005) A Note on Exact Tests of Hardy-Weinberg Equilibrium. *The American Journal of Human Genetics* 76:887-893. https://doi.org/10.1086/429864
11. Graffelman J, Weir BS (2016) Testing for Hardy–Weinberg equilibrium at biallelic genetic markers on the X chromosome. *Heredity* 116:558-568. https://doi.org/10.1038/hdy.2016.20
12. Stoeckel S, Masson JP (2014) The Exact Distributions of FIS under Partial Asexuality in Small Finite Populations with Mutation. *PLoS ONE* 9:e85228. https://doi.org/10.1371/journal.pone.0085228
13. Balloux F, Lehmann L, de Meeûs T (2003) The Population Genetics of Clonal and Partially Clonal Diploids. *Genetics* 164:1635-1644. https://doi.org/10.1093/genetics/164.4.1635
14. Salanti G, Amountza G, Ntzani EE, et al. (2005) Hardy–Weinberg equilibrium in genetic association studies: an empirical evaluation of reporting, deviations, and power. *European Journal of Human Genetics* 13:840-848. https://doi.org/10.1038/sj.ejhg.5201410
15. Waples RS (2015) Testing for Hardy–Weinberg Proportions: Have We Lost the Plot? *Journal of Heredity* 106:1-19. https://doi.org/10.1093/jhered/esu062
16. Abramovs N, Brass A, Tassabehji M (2020) Hardy-Weinberg Equilibrium in the Large Scale Genomic Sequencing Era. *Frontiers in Genetics* 11:210. https://doi.org/10.3389/fgene.2020.00210
17. McKinney GJ, Waples RK, Seeb LW, et al. (2017) Paralogs are revealed by proportion of heterozygotes and deviations in read ratios in genotyping‐by‐sequencing data from natural populations. *Molecular Ecology Resources* 17:656-669. https://doi.org/10.1111/1755-0998.12613
18. Gerard D, Ferrão LFV, Garcia AAF, et al. (2018) Genotyping Polyploids from Messy Sequencing Data. *Genetics* 210:789-807. https://doi.org/10.1534/genetics.118.301468
19. Gerard D (2023) Double Reduction Estimation and Equilibrium Tests in Natural Autopolyploid Populations. *Biometrics* 79:2143-2156. https://doi.org/10.1111/biom.13722
20. Halkett F, Simon J, Balloux F (2005) Tackling the population genetics of clonal and partially clonal organisms. *Trends in Ecology & Evolution* 20:194-201. https://doi.org/10.1016/j.tree.2005.01.001
21. Laucou V, Lacombe T, Dechesne F, et al. (2011) High throughput analysis of grape genetic diversity as a tool for germplasm collection management. *Theoretical and Applied Genetics* 122:1233-1245. https://doi.org/10.1007/s00122-010-1527-y
22. Lacombe T, Boursiquot JM, Laucou V, et al. (2013) Large-scale parentage analysis in an extended set of grapevine cultivars (Vitis vinifera L.). *Theoretical and Applied Genetics* 126:401-414. https://doi.org/10.1007/s00122-012-1988-2
23. Myles S, Chia JM, Hurwitz B, et al. (2010) Rapid Genomic Characterization of the Genus Vitis. *PLoS ONE* 5:e8219. https://doi.org/10.1371/journal.pone.0008219
24. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
25. Barnaud A, Laucou V, This P, et al. (2010) Linkage disequilibrium in wild French grapevine, Vitis vinifera L. subsp. silvestris. *Heredity* 104:431-437. https://doi.org/10.1038/hdy.2009.143
26. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
27. Nicolas SD, Péros JP, Lacombe T, et al. (2016) Genetic diversity, linkage disequilibrium and power of a large grapevine (Vitis vinifera L) diversity panel newly designed for association studies. *BMC Plant Biology* 16:74. https://doi.org/10.1186/s12870-016-0754-z
28. Xiao H, Wang Y, Liu W, et al. (2025) Impacts of reproductive systems on grapevine genome and breeding. *Nature Communications* 16:2031. https://doi.org/10.1038/s41467-025-56817-7
29. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
30. Graffelman J, Jain D, Weir B (2017) A genome-wide study of Hardy–Weinberg equilibrium with next generation sequence data. *Human Genetics* 136:727-741. https://doi.org/10.1007/s00439-017-1786-7
31. Chen B, Cole JW, Grond-Ginsbach C (2017) Departure from Hardy Weinberg Equilibrium and Genotyping Error. *Frontiers in Genetics* 8:167. https://doi.org/10.3389/fgene.2017.00167
32. Pearman WS, Urban L, Alexander A (2022) Commonly used Hardy–Weinberg equilibrium filtering schemes impact population structure inferences using RADseq data. *Molecular Ecology Resources* 22:2599-2613. https://doi.org/10.1111/1755-0998.13646
33. Hao W, Storey JD (2019) Extending Tests of Hardy–Weinberg Equilibrium to Structured Populations. *Genetics* 213:759-770. https://doi.org/10.1534/genetics.119.302370
34. Marees AT, de Kluiver H, Stringer S, et al. (2018) A tutorial on conducting genome‐wide association studies: Quality control and statistical analysis. *International Journal of Methods in Psychiatric Research* 27:e1608. https://doi.org/10.1002/mpr.1608
35. Bycroft C, Freeman C, Petkova D, et al. (2018) The UK Biobank resource with deep phenotyping and genomic data. *Nature* 562:203-209. https://doi.org/10.1038/s41586-018-0579-z
36. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
37. Taliun D, Harris DN, Kessler MD, et al. (2021) Sequencing of 53,831 diverse genomes from the NHLBI TOPMed Program. *Nature* 590:290-299. https://doi.org/10.1038/s41586-021-03205-y
38. Sirén J, Monlong J, Chang X, et al. (2021) Pangenomics enables genotyping of known structural variants in 5202 diverse genomes. *Science* 374:abg8871. https://doi.org/10.1126/science.abg8871
39. Hickey G, Heller D, Monlong J, et al. (2020) Genotyping structural variants in pangenome graphs using the vg toolkit. *Genome Biology* 21:35. https://doi.org/10.1186/s13059-020-1941-7
40. Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
41. Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
42. Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
43. Sikora M, Seguin-Orlando A, Sousa VC, et al. (2017) Ancient genomes show social and reproductive behavior of early Upper Paleolithic foragers. *Science* 358:659-662. https://doi.org/10.1126/science.aao1807
44. Mathieson I, Alpaslan-Roodenberg S, Posth C, et al. (2018) The genomic history of southeastern Europe. *Nature* 555:197-203. https://doi.org/10.1038/nature25778
45. Ringbauer H, Novembre J, Steinrücken M (2021) Parental relatedness through time revealed by runs of homozygosity in ancient DNA. *Nature Communications* 12:5425. https://doi.org/10.1038/s41467-021-25289-w
46. Ringbauer H, Huang Y, Akbari A, et al. (2024) Accurate detection of identity-by-descent segments in human ancient DNA. *Nature Genetics* 56:143-151. https://doi.org/10.1038/s41588-023-01582-w
47. Ceballos FC, Joshi PK, Clark DW, et al. (2018) Runs of homozygosity: windows into population history and trait architecture. *Nature Reviews Genetics* 19:220-234. https://doi.org/10.1038/nrg.2017.109
48. Gazal S, Sahbatou M, Babron MC, et al. (2015) High level of inbreeding in final phase of 1000 Genomes Project. *Scientific Reports* 5:17453. https://doi.org/10.1038/srep17453
49. Maruki T, Lynch M (2015) Genotype-Frequency Estimation from High-Throughput Sequencing Data. *Genetics* 201:473-486. https://doi.org/10.1534/genetics.115.179077
50. Blischak PD, Kubatko LS, Wolfe AD (2018) SNP genotyping and parameter estimation in polyploids using low-coverage sequencing data. *Bioinformatics* 34:407-415. https://doi.org/10.1093/bioinformatics/btx587
51. Gerard D, Ferrão LFV (2020) Priors for genotyping polyploids. *Bioinformatics* 36:1795-1800. https://doi.org/10.1093/bioinformatics/btz852
52. Meirmans PG, Liu S, van Tienderen PH (2018) The Analysis of Polyploid Genetic Data. *Journal of Heredity* 109:283-296. https://doi.org/10.1093/jhered/esy006
53. Dufresne F, Stift M, Vergilino R, et al. (2014) Recent progress and challenges in population genetics of polyploid organisms: an overview of current state‐of‐the‐art molecular and statistical tools. *Molecular Ecology* 23:40-69. https://doi.org/10.1111/mec.12581
54. Hardy OJ (2016) Population genetics of autopolyploids under a mixed mating model and the estimation of selfing rate. *Molecular Ecology Resources* 16:103-117. https://doi.org/10.1111/1755-0998.12431
55. Reichel K, Masson JP, Malrieu F, et al. (2016) Rare sex or out of reach equilibrium? The dynamics of FIS in partially clonal organisms. *BMC Genetics* 17:76. https://doi.org/10.1186/s12863-016-0388-z
56. Stoeckel S, Porro B, Arnaud‐Haond S (2021) The discernible and hidden effects of clonality on the genotypic and genetic states of populations: Improving our estimation of clonal rates. *Molecular Ecology Resources* 21:1068-1084. https://doi.org/10.1111/1755-0998.13316
57. Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845
58. Vieira FG, Fumagalli M, Albrechtsen A, et al. (2013) Estimating inbreeding coefficients from NGS data: Impact on genotype calling and allele frequency estimation. *Genome Research* 23:1852-1861. https://doi.org/10.1101/gr.157388.113
59. Korneliussen TS, Albrechtsen A, Nielsen R (2014) ANGSD: Analysis of Next Generation Sequencing Data. *BMC Bioinformatics* 15:356. https://doi.org/10.1186/s12859-014-0356-4
60. Weir BS, Goudet J (2017) A Unified Characterization of Population Structure and Relatedness. *Genetics* 206:2085-2103. https://doi.org/10.1534/genetics.116.198424
61. Caballero A, Fernández A, Villanueva B, et al. (2022) A comparison of marker-based estimators of inbreeding and inbreeding depression. *Genetics Selection Evolution* 54:82. https://doi.org/10.1186/s12711-022-00772-0
62. Crow JF (1999) Hardy, Weinberg and Language Impediments. *Genetics* 152:821-825. https://doi.org/10.1093/genetics/152.3.821
63. Li CC (1988) Pseudo-random mating populations. In celebration of the 80th anniversary of the Hardy-Weinberg law. *Genetics* 119:731-737. https://doi.org/10.1093/genetics/119.3.731
64. Guo SW, Thompson EA (1992) Performing the Exact Test of Hardy-Weinberg Proportion for Multiple Alleles. *Biometrics* 48:361. https://doi.org/10.2307/2532296
65. Hosking L, Lumsden S, Lewis K, et al. (2004) Detection of genotyping errors by Hardy–Weinberg equilibrium testing. *European Journal of Human Genetics* 12:395-399. https://doi.org/10.1038/sj.ejhg.5201164
66. Graffelman J (2015) Exploring Diallelic Genetic Markers: The HardyWeinberg Package. *Journal of Statistical Software* 64. https://doi.org/10.18637/jss.v064.i03
67. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
68. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
69. Castle WE (1903) The Laws of Heredity of Galton and Mendel, and Some Laws Governing Race Improvement by Selection. *Proceedings of the American Academy of Arts and Sciences* 39:223-242. https://doi.org/10.2307/20021870
70. Weinberg W (1908) Über den Nachweis der Vererbung beim Menschen. *Jahreshefte des Vereins für vaterländische Naturkunde in Württemberg* 64:368-382. No DOI. Bibliographic details checked against Stern 1943 [2].
71. Wright S (1921) Systems of Mating. V. General Considerations. *Genetics* 6:167-178. https://doi.org/10.1093/genetics/6.2.167
72. Levene H (1949) On a Matching Problem Arising in Genetics. *The Annals of Mathematical Statistics* 20:91-94. https://doi.org/10.1214/aoms/1177730093
73. Haldane JBS (1954) An exact test for randomness of mating. *Journal of Genetics* 52:631-635. https://doi.org/10.1007/BF02985085
74. Cannings C, Edwards AWF (1968) Natural selection and the de Finetti diagram. *Annals of Human Genetics* 31:421-428. https://doi.org/10.1111/j.1469-1809.1968.tb00575.x
75. Hartl DL (1970) Population Consequences of Non-Mendelian Segregation Among Multiple Alleles. *Evolution* 24:415-423. https://doi.org/10.1111/j.1558-5646.1970.tb01772.x
76. Graffelman J, Moreno V (2013) The mid p-value in exact tests for Hardy-Weinberg equilibrium. *Statistical Applications in Genetics and Molecular Biology* 12(4). https://doi.org/10.1515/sagmb-2012-0039
77. Graffelman J, Weir BS (2018) On the testing of Hardy-Weinberg proportions and equality of allele frequencies in males and females at biallelic genetic markers. *Genetic Epidemiology* 42:34-48. https://doi.org/10.1002/gepi.22079
78. Halldorsson BV, Eggertsson HP, Moore KHS, et al. (2022) The sequences of 150,119 genomes in the UK Biobank. *Nature* 607:732-740. https://doi.org/10.1038/s41586-022-04965-x
79. Cooke DP, Wedge DC, Lunter G (2022) Benchmarking small-variant genotyping in polyploids. *Genome Research* 32:403-408. https://doi.org/10.1101/gr.275579.121
80. Clark LV, Lipka AE, Sacks EJ (2019) polyRAD: Genotype Calling with Uncertainty from Sequencing Data in Polyploids and Diploids. *G3: Genes, Genomes, Genetics* 9:663-673. https://doi.org/10.1534/g3.118.200913
81. Pavan S, Delvento C, Ricciardi L, et al. (2020) Recommendations for Choosing the Genotyping Method and Best Practices for Quality Control in Crop Genome-Wide Association Studies. *Frontiers in Genetics* 11:447. https://doi.org/10.3389/fgene.2020.00447
82. Gilbert KJ, Pouyet F, Excoffier L, et al. (2020) Transition from Background Selection to Associative Overdominance Promotes Diversity in Regions of Low Recombination. *Current Biology* 30:101-107. https://doi.org/10.1016/j.cub.2019.11.063
83. Kistler L, de Oliveira Freitas F, Gutaker RM, et al. (2025) Historic manioc genomes illuminate maintenance of diversity under long-lived clonal cultivation. *Science* 387:eadq0018. https://doi.org/10.1126/science.adq0018
84. Shyr D, Dey R, Li X, et al. (2024) Semi-supervised machine learning method for predicting homogeneous ancestry groups to assess Hardy-Weinberg equilibrium in diverse whole-genome sequencing studies. *The American Journal of Human Genetics* 111:2129-2138. https://doi.org/10.1016/j.ajhg.2024.08.018
85. Ebler J, Ebert P, Clarke WE, et al. (2022) Pangenome-based genome inference allows efficient and accurate genotyping across a wide spectrum of variant classes. *Nature Genetics* 54:518-525. https://doi.org/10.1038/s41588-022-01043-w
86. Ma W, Chaisson MJP (2025) Genotyping sequence-resolved copy number variation using pangenomes reveals paralog-specific global diversity and expression divergence of duplicated genes. *Nature Genetics* 57:2909-2919. https://doi.org/10.1038/s41588-025-02346-4
87. De Meeûs T (2018) Revisiting FIS, FST, Wahlund Effects, and Null Alleles. *Journal of Heredity* 109:446-456. https://doi.org/10.1093/jhered/esx106
88. de Meeûs T, Goudet J (2007) A step-by-step tutorial to use HierFstat to analyse populations hierarchically structured at multiple levels. *Infection, Genetics and Evolution* 7:731-735. https://doi.org/10.1016/j.meegid.2007.07.005
89. Kardos M, Waples RS (2025) Low-coverage sequencing and Wahlund effect severely bias estimates of inbreeding, heterozygosity and effective population size in North American wolves. *Molecular Ecology* 34:e17415. https://doi.org/10.1111/mec.17415
90. Migicovsky Z, Sawler J, Money D, et al. (2016) Genomic ancestry estimation quantifies use of wild species in grape breeding. *BMC Genomics* 17:478. https://doi.org/10.1186/s12864-016-2834-8
91. Engels WR (2009) Exact Tests for Hardy–Weinberg Proportions. *Genetics* 183:1431-1441. https://doi.org/10.1534/genetics.109.108977
92. Lewontin RC, Cockerham CC (1959) The Goodness-of-Fit Test for Detecting Natural Selection in Random Mating Populations. *Evolution* 13:561-564. https://doi.org/10.1111/j.1558-5646.1959.tb03043.x
93. Wittke-Thompson JK, Pluzhnikov A, Cox NJ (2005) Rational Inferences about Departures from Hardy-Weinberg Equilibrium. *The American Journal of Human Genetics* 76:967-986. https://doi.org/10.1086/430507
94. Emigh TH (1980) A Comparison of Tests for Hardy-Weinberg Equilibrium. *Biometrics* 36:627-642. https://doi.org/10.2307/2556115
95. Robertson A, Hill WG (1984) Deviations from Hardy-Weinberg Proportions: Sampling Variances and Use in Estimation of Inbreeding Coefficients. *Genetics* 107:703-718. https://doi.org/10.1093/genetics/107.4.703
96. Rousset F, Raymond M (1995) Testing Heterozygote Excess and Deficiency. *Genetics* 140:1413-1419. https://doi.org/10.1093/genetics/140.4.1413
97. Rohlfs RV, Weir BS (2008) Distributions of Hardy–Weinberg Equilibrium Test Statistics. *Genetics* 180:1609-1616. https://doi.org/10.1534/genetics.108.088005
98. Purcell S, Neale B, Todd-Brown K, et al. (2007) PLINK: A Tool Set for Whole-Genome Association and Population-Based Linkage Analyses. *The American Journal of Human Genetics* 81:559-575. https://doi.org/10.1086/519795
99. Chang CC, Chow CC, Tellier LC, et al. (2015) Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience* 4:7. https://doi.org/10.1186/s13742-015-0047-8
100. Danecek P, Auton A, Abecasis G, et al. (2011) The variant call format and VCFtools. *Bioinformatics* 27:2156-2158. https://doi.org/10.1093/bioinformatics/btr330
101. Wellcome Trust Case Control Consortium (2007) Genome-wide association study of 14,000 cases of seven common diseases and 3,000 shared controls. *Nature* 447:661-678. https://doi.org/10.1038/nature05911
102. 1000 Genomes Project Consortium (2015) A global reference for human genetic variation. *Nature* 526:68-74. https://doi.org/10.1038/nature15393
103. Lek M, Karczewski KJ, Minikel EV, et al. (2016) Analysis of protein-coding genetic variation in 60,706 humans. *Nature* 536:285-291. https://doi.org/10.1038/nature19057
104. Weir BS, Cockerham CC (1984) Estimating F-Statistics for the Analysis of Population Structure. *Evolution* 38:1358-1370. https://doi.org/10.1111/j.1558-5646.1984.tb05657.x
105. Wright S (1951) The Genetical Structure of Populations. *Annals of Eugenics* 15:323-354. https://doi.org/10.1111/j.1469-1809.1949.tb02451.x
106. Nei M (1973) Analysis of Gene Diversity in Subdivided Populations. *Proceedings of the National Academy of Sciences* 70:3321-3323. https://doi.org/10.1073/pnas.70.12.3321
107. Holsinger KE, Weir BS (2009) Genetics in geographically structured populations: defining, estimating and interpreting FST. *Nature Reviews Genetics* 10:639-650. https://doi.org/10.1038/nrg2611
108. Charlesworth D, Willis JH (2009) The genetics of inbreeding depression. *Nature Reviews Genetics* 10:783-796. https://doi.org/10.1038/nrg2664
109. Lande R, Schemske DW (1985) The Evolution of Self-Fertilization and Inbreeding Depression in Plants. I. Genetic Models. *Evolution* 39:24-40. https://doi.org/10.1111/j.1558-5646.1985.tb04077.x
110. Goodwillie C, Kalisz S, Eckert CG (2005) The Evolutionary Enigma of Mixed Mating Systems in Plants: Occurrence, Theoretical Explanations, and Empirical Evidence. *Annual Review of Ecology, Evolution, and Systematics* 36:47-79. https://doi.org/10.1146/annurev.ecolsys.36.091704.175539
111. Ritland K (2002) Extensions of models for the estimation of mating systems using n independent loci. *Heredity* 88:221-228. https://doi.org/10.1038/sj.hdy.6800029
112. Fisher RA (1943) Allowance for Double Reduction in the Calculation of Genotype Frequencies with Polysomic Inheritance. *Annals of Eugenics* 12:169-171. https://doi.org/10.1111/j.1469-1809.1943.tb02320.x
113. Geiringer H (1949) Chromatid Segregation of Tetraploids and Hexaploids. *Genetics* 34:665-684. https://doi.org/10.1093/genetics/34.6.665
114. Mather K (1936) Segregation and linkage in autotetraploids. *Journal of Genetics* 32:287-314. https://doi.org/10.1007/BF02982683
115. Stift M, Berenos C, Kuperus P, et al. (2008) Segregation Models for Disomic, Tetrasomic and Intermediate Inheritance in Tetraploids: A General Procedure Applied to Rorippa (Yellow Cress) Microsatellite Data. *Genetics* 179:2113-2123. https://doi.org/10.1534/genetics.107.085027
116. Huang K, Wang T, Dunn DW, et al. (2019) Genotypic Frequencies at Equilibrium for Polysomic Inheritance Under Double-Reduction. *G3: Genes, Genomes, Genetics* 9:1693-1706. https://doi.org/10.1534/g3.119.400132
117. Pompanon F, Bonin A, Bellemain E, et al. (2005) Genotyping errors: causes, consequences and solutions. *Nature Reviews Genetics* 6:847-859. https://doi.org/10.1038/nrg1707
118. Bonin A, Bellemain E, Bronken Eidesen P, et al. (2004) How to track and assess genotyping errors in population genetics studies. *Molecular Ecology* 13:3261-3273. https://doi.org/10.1111/j.1365-294X.2004.02346.x
119. Chakraborty R, De Andrade M, Daiger SP, et al. (1992) Apparent heterozygote deficiencies observed in DNA typing data and their implications in forensic applications. *Annals of Human Genetics* 56:45-57. https://doi.org/10.1111/j.1469-1809.1992.tb01128.x
120. Laurie CC, Doheny KF, Mirel DB, et al. (2010) Quality control and quality assurance in genotypic data for genome-wide association studies. *Genetic Epidemiology* 34:591-602. https://doi.org/10.1002/gepi.20516
121. Lachance J (2009) Detecting selection-induced departures from Hardy-Weinberg proportions. *Genetics Selection Evolution* 41:15. https://doi.org/10.1186/1297-9686-41-15
122. Jennings HS (1916) The Numerical Results of Diverse Systems of Breeding. *Genetics* 1:53-89. https://doi.org/10.1093/genetics/1.1.53
123. Robbins RB (1918) Some Applications of Mathematics to Breeding Problems III. *Genetics* 3:375-389. https://doi.org/10.1093/genetics/3.4.375
124. Clayton D (2008) Testing for association on the X chromosome. *Biostatistics* 9:593-600. https://doi.org/10.1093/biostatistics/kxn007
125. Nielsen DM, Ehm MG, Weir BS (1998) Detecting Marker-Disease Association by Testing for Hardy-Weinberg Disequilibrium at a Marker Locus. *The American Journal of Human Genetics* 63:1531-1540. https://doi.org/10.1086/302114
126. Muller HJ (1914) A New Mode of Segregation in Gregory's Tetraploid Primulas. *The American Naturalist* 48:508-512. https://doi.org/10.1086/279426
127. Sudmant PH, Rausch T, Gardner EJ, et al. (2015) An integrated map of structural variation in 2,504 human genomes. *Nature* 526:75-81. https://doi.org/10.1038/nature15394
128. Arnaud-Haond S, Duarte CM, Alberto F, et al. (2007) Standardizing methods to address clonality in population studies. *Molecular Ecology* 16:5115-5139. https://doi.org/10.1111/j.1365-294X.2007.03535.x
129. Hsu YH (2026) Hardy–Weinberg Equilibrium Filtering in Population Genomics: Empirical Review and Decision Framework for Improved Practice. *Ecology and Evolution* 16:e72688. https://doi.org/10.1002/ece3.72688
130. Workman PL (1964) The Maintenance of Heterozygosity by Partial Negative Assortative Mating. *Genetics* 50:1369-1382. https://doi.org/10.1093/genetics/50.6.1369
131. Zou GY, Donner A (2006) The Merits of Testing Hardy-Weinberg Equilibrium in the Analysis of Unmatched Case-Control Data: A Cautionary Note. *Annals of Human Genetics* 70:923-933. https://doi.org/10.1111/j.1469-1809.2006.00267.x
