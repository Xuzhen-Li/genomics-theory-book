# 第 13 章 Fisher 基本定理与几何模型

**地位：基本定理已验证（作为关于选择所致变化的精确陈述）；几何模型部分验证。** 按 Price 和 Ewens 的理解，基本定理是一个数学结果：平均适合度中由自然选择引起的那部分变化，等于适合度的加性遗传方差。如今对植物和动物野外群体的估计表明，这一方差常常明显大于零。几何模型正确地预测了大多数突变有害、突变越大越难有利、群体接近最适点时有利效应常近似指数分布；它关于强烈的“复杂性代价”的预测，以及把它当作上位性的一般模型，只得到部分支持。

本仓库相关条目：[fisher-geometric-model](../../theories/fisher-geometric-model/THEORY.md)、[orr-exponential-factors](../../theories/orr-exponential-factors/THEORY.md)、[price-equation](../../theories/price-equation/THEORY.md)、[rockman-qtn-versus-polygenes](../../theories/rockman-qtn-versus-polygenes/THEORY.md)、[berg-coop-polygenic-adaptation](../../theories/berg-coop-polygenic-adaptation/THEORY.md)、[infinitesimal-polygenic](../../theories/infinitesimal-polygenic/THEORY.md)、[haldane-cost-of-selection](../../theories/haldane-cost-of-selection/THEORY.md)、[fisher-fundamental-theorem](../../theories/fisher-fundamental-theorem/THEORY.md)。

## 13.1 内容与历史

### 13.1.1 理论的陈述

R. A. Fisher 在《自然选择的遗传理论》（1930）中提出了两个影响适应遗传学的思想 [88]。第一个是自然选择基本定理，用他的话说：“任何生物在任何时刻适合度的增长速率，等于它在该时刻适合度的遗传方差。”Price 以及随后的 Ewens 阐明，Fisher 指的是一种部分变化：把各基因型的适合度换成它们的加性遗传值，并在基因频率变化时保持这些值不变，由此得到的平均适合度变化 [1, 2, 41]。其余的变化被 Fisher 归入“环境”的恶化。这样理解时，该定理不需要对交配系统、适合度参数或位点数作限制性假设，但它只描述那部分变化 [2]。一代中，由选择引起的平均绝对适合度的那部分变化是 VA(W)/W̄，其中 VA(W) 是绝对适合度的加性遗传方差，W̄ 是平均绝对适合度 [1]；总平均适合度整体上不一定上升，因为环境、显性和上位性也在变化 [4, 5]。

同一种拆分是 Price 方程的一个应用。若 z 是性状，w 是绝对适合度，Δz 是子代与亲代之差，则 W̄ Δz̄ = Cov(w, z) + E[w Δz] [89]。令 z 等于适合度，并只保留适合度的加性部分，就得到部分变化 Δ_NS W̄ = VA(W)/W̄。Robertson 的第二定理说，任何性状的进化变化等于该性状与相对适合度之间的加性遗传协方差，Δz̄ = Cov_A(w/W̄, z) [90, 4]。当性状就是适合度本身时，这一协方差就是相对适合度的加性方差，也就是 Fisher 的部分项。若再假定育种值能够预测选择差，第二定理就化为育种者方程；对多个相关性状，则化为 Lande 的 Δz̄ = Gβ [96, 97]。Fisher 早先对平均超额与平均效应的区分，是同一套加性核算在单个位点上的前身 [98]。

第二个思想是适应的几何模型。生物是 n 个独立性状空间中的一个点，只有一个最适点；突变是长度为 r 的随机一步。Fisher 表明，极小的一步几乎有 50% 的机会提高适合度，但随着 r 相对于到最适点的距离增大、随着 n 增大，这一机会迅速下降（图 13.2）。他得出结论，适应利用的是效应极小的突变。对于离最适点距离为 d 的表型，Fisher 的大 n 近似给出随机突变有利的概率为 1 − Φ(x)，其中 x = r√n/(2d)，Φ 是标准正态分布的累积分布函数；n = 2 时近似较差，任何大于 2d 的突变都不可能有利（图 13.2）。在本章绘制的计算中，Fisher 公式在 x = 0.05 时给出 P_ben = 0.4801，在 x = 1 时为 0.1587，在 x = 2 时为 0.0228（图 13.3）。

Kimura 的修正加入了固定。在大群体中，优势为 s 的新有利突变的固定概率约为 2s，因此大多数效应小的有利突变会丢失 [94, 95]。用 min(1, 2s) 给每个突变加权，就会把对适应有贡献的突变从最小的步子移开。在离最适点距离为 1、适合度为 exp(−z²/2) 的 20 个性状模拟中，这一期望贡献在中间标度大小 x = 0.682 处达到峰值，等于 0.02156，此时有利概率为 0.2575（图 13.3a）。同一几何还产生复杂性代价：在固定突变大小 r/d = 0.40 时，模拟的有利概率从 n = 2 时的 0.4330 降到 n = 10 时的 0.2748，再降到 n = 50 时的 0.0820（图 13.3b）。

![图 13.3](../figures/ch13/fig13_3_kimura_fixation_cost_complexity.png)

**图 13.3.** 加入 Kimura 固定加权后的 Fisher 几何模型，以及复杂性代价。(a) 随机突变有利的概率，横轴为标度大小 x = r√n/(2d)。黑线是 Fisher 的大 n 结果 1 − Φ(x)；蓝点是 n = 20 维中每个 x 上 20,000 个突变。橙线是适合度为 exp(−z²/2)、表型从离最适点距离 1 出发时的期望贡献 E[min(1, 2s)]。该贡献在 x = 0.682 处达到峰值，等于 0.02156，此时模拟的有利概率为 0.2575。Fisher 公式在 x = 0.05 时给出 0.4801，在 x = 1 时为 0.1587，在 x = 2 时为 0.0228。(b) 三种固定突变大小下，有利概率随性状数 n 的变化，每点 20,000 个突变。r/d = 0.40 时，概率从 n = 2 的 0.4330 降到 n = 10 的 0.2748，再降到 n = 50 的 0.0820。用 [`scripts/fig13_3_kimura_fixation_cost_complexity.py`](../scripts/fig13_3_kimura_fixation_cost_complexity.py) 生成，随机种子 20261126。

### 13.1.2 历史与关键论文

几十年里，人们不清楚 Fisher 是怎样推出它的，也不清楚他究竟指什么，因为平均适合度显然并不总在上升 [1]。Moran 表明，在有上位性的两个位点上，不一定存在平均适合度可以攀爬的适应地形，而且在基因型适合度不变时平均适合度也可以下降 [92]。Ewens 表明，当适合度可加时平均适合度上升，而这正是部分定理所分离出的情形 [91]。Karlin 对两位点选择的综述记录了同一现象：一旦有重组和上位性，平均适合度就不再跟随选择所造成的变化 [93]。1989 年，Ewens 提出一种解释，在这一解释下，尽管在多位点情形中平均适合度可能下降，该定理在数学上仍是正确的，同时他认为该定理的生物学价值低于 Fisher 所宣称的 [41]。Frank 和 Slatkin 认为，教科书式的理解，即平均适合度总在增加，并不是 Fisher 的原意，误解部分来自 Fisher 与 Wright 进化观的对立 [3]。Frank 用 Price 方程推导出该定理，并说明了它与 Robertson 协方差定理、Lande–Arnold 选择回归分析和 Hamilton 法则的关系 [4, 99]。Queller 后来提出，Price 方程是进化中最基本的定理，因为由它可以推导出 Fisher 基本定理，以及 Fisher 的平均超额方程、Robertson 自然选择第二定理和育种者方程 [38]。Bijma 后来把同一 Robertson–Price 恒等式写成动物育种与进化生物学之间的桥梁 [100]。Morrissey、Kruuk 和 Wilson 认为，育种者方程需要一种因果解释，而观察性野外数据常常给不出这种解释，Robertson–Price 恒等式才是更稳妥的经验陈述 [101]。Grafen 把定理放回 Fisher 的总适合度模型中，加入环境恶化和密度依赖项，并表明它只涉及对底层性状的定向选择，稳定选择和新的突变方差另有对应的项 [5]。此前在 2015 年，Grafen 曾利用繁殖值的非遗传定义以及个体对群体统计规模的贡献推导过该定理 [37]。

然而大多数效应小的有利突变会因漂变而丢失 [6]，所以最终被固定的步子比 Fisher 预想的大。Orr 追踪了群体走向最适点的整个适应性行走，发现替换的效应大致按指数递减，少数效应大、多数效应小，而且这一结果对适合度函数和突变效应分布都不敏感 [7, 8]。Orr 还计算了适应速率，发现当突变大小相同时，独立性状更多的复杂生物适应慢得多，至少按 1/n 下降，这一复杂性代价比 Fisher 设想的更大 [9]。

## 13.2 预测

### 13.2.1 适应速率由适合度的加性方差决定

一代中由选择引起的平均绝对适合度变化是 VA(W)/W̄，其中 VA(W) 是绝对适合度的加性遗传方差 [1, 10]。由于环境、显性和上位性也在变化，平均适合度总体上不一定上升 [4, 5]。因此总变化是 ΔW̄ = VA(W)/W̄ + Δ_E W̄，其中余项包括显性、上位性、重组、频率依赖、密度依赖，以及适合度本身的任何外部变化 [1, 5, 41]。因为 VA(W)/W̄ 不能为负，平均适合度的下降总是由这一余项承担。

图 13.4a 是这一拆分的一个算例。两个单倍体位点自由重组。单倍型适合度为 AB 1.00、Ab 1.25、aB 1.25、ab 0.85，起始频率为 0.05、0.45、0.45、0.05，因此两个有利的单突变常见且处于互斥连锁。平均适合度从 1.2175 开始。一代之后为 1.156863，下降 0.060637，而起始时的部分项 VA/W̄ 为 0.000462，并且保持为正。到第 12 代，平均适合度为 1.116982。重组拆开高适合度的单突变，并生成低适合度的双突变，所以环境余项为负，而且大于部分增益。当适合度本身依赖频率或密度时，同样的算术也适用：选择可以提高加性部分，同时平均适合度下降 [5, 92, 93]。

![图 13.4](../figures/ch13/fig13_4_ftns_split_orr_steps.png)

**图 13.4.** Price–Ewens 拆分与被固定步子的递减。(a) 自由重组的单倍体两位点群体。适合度为 AB 1.00、Ab 1.25、aB 1.25、ab 0.85；起始频率为 0.05、0.45、0.45、0.05。平均适合度在第一代从 1.2175 降到 1.156863，下降 0.060637，而部分变化 VA/W̄ 从 0.000462 开始并保持为正。第 12 代平均适合度为 1.116982。(b) 12 维中 800 次适应性行走里，每一步被固定突变的平均适合度优势。平均值从第 1 步的 0.09041 降到第 10 步的 0.01590。(c) 合并的 7,996 个被固定优势，均值为 0.04551，中位数为 0.03113，并叠加上具有同一均值的指数密度。用 [`scripts/fig13_4_ftns_split_orr_steps.py`](../scripts/fig13_4_ftns_split_orr_steps.py) 生成，随机种子 20261126。

### 13.2.2 大多数突变有害，大突变很少有利

在几何模型中，对于离最适点距离为 d 的群体，随机突变有利的概率约为 1 − Φ(x)，其中 x = r√n/(2d)（图 13.2）。Kimura 的固定权重 min(1, 2s) 随后使对适应有贡献的突变偏向中间大小的步子（图 13.3a）[94, 95]。在一篇 2014 年的综述中，Bataillon 和 Bailey 指出，表型适合度景观模型根据初始适应水平和稳定选择的强度，预测所有突变的适合度效应分布 [65]。Waxman 和 Welch 表明，性状所受选择不相等时，Fisher 的球面变成 Haldane 的椭球，但有利机会随突变大小下降这一性质不变 [106]。Hartl 和 Taubes 把同一几何突变模型放进突变–选择–漂变平衡，发现离最适点的平均绝对偏差随 n 的平方根增大 [107]。Poon 和 Otto 对小群体使用了相关的补偿论证：有利突变可以抵消有害突变的固定 [136]。

![图 13.5](../figures/ch13/fig13_5_fisher_geometric_model_adaptive_walk.png)

**图 13.5. Fisher 几何模型：突变大小、多效性与适应性行走。** (a) 二维性状表型空间中的随机多效突变。群体位于当前表型 P，P 与适合度最适点 O 的距离为 z（本章把这一距离记为 d）。落入以 O 为圆心、半径为 z 的圆内的突变使表型更接近 O，因此是有利突变。极小的随机突变（r ≪ z，即 P 周围的小圆）约有一半落在有利区内。r > 2z 的大突变（P 周围的外层虚线圆）在任何方向上都会越过最适点，总是有害的，因此没有一个是有利的 [8, 22]。性状数 n 越多，给定大小的突变有利的机会下降得越快 [9]。(b) 从祖先表型走向 O 的适应性行走呈 Orr 所述的近似指数步长模式：远离最适点的最初几步可以较大，随后随着接近最适点，步长逐步缩小为微调，因为多效性使接近最适点时的大跳跃风险很高 [7, 8]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [7, 8, 9, 22]。

### 13.2.3 被固定的效应近似指数分布

走向固定最适点的适应性行走中，被固定因子的表型效应大致服从指数分布 [7]。Gillespie 的突变景观模型同样把适应看作突变效应分布中较极端抽值的相继固定 [108]。Orr 对几何行走的模拟发现相继因子同样递减 [109]。Orr 后来把 DNA 序列的适应处理为从效应分布极端尾部抽出的有利步子所构成的行走 [110]，并推导了有利突变的适合度效应分布 [111]。Bataillon、Zhang 和 Kassen 测量了 *Pseudomonas fluorescens* 中适应的代价和有利突变的效应 [137]。2006 年，Orr 表明模型中罕见的有利突变服从渐近指数分布 [48]；在最适点附近的稳定选择下，Martin 和 Lenormand 推导出有利效应和被固定效应的贝塔分布，并将指数分布作为其中的特例还原出来 [49]。Martin 后来把各向同性的几何模型推导为复杂表型网络的局部近似 [113]。

图 13.4b–c 追踪了 12 维中从距离 1 出发的 800 次行走，突变长度服从尺度 0.35 的半正态分布，固定概率为 min(1, 2s)。第 1 步被固定突变的平均优势为 0.09041；到第 10 步为 0.01590。合并的 7,996 个被固定优势均值为 0.04551，中位数为 0.03113。具有该均值的指数密度，速率为 21.9736，跟随右偏的直方图，但并不与之完全相同（图 13.4c）。

### 13.2.4 复杂性有代价

适应速率随独立性状数 n 增加而下降 [9]。当突变大小固定时，Orr 的界限至少按 1/n 下降，因为随着 n 增大，有利机会和有利步子中有用的那一部分都会缩小 [9]。图 13.3b 显示了其中第一个效应：r/d = 0.80 时，模拟的有利概率在 n = 2 时为 0.3674，在 n = 50 时为 0.0020。Haldane 更早提出的选择代价是另一种限制：替换一个等位基因所需的选择死亡数 [104]。Barton 和 Partridge 综述了这两类限制，以及连锁和有用变异的供应 [105]。

### 13.2.5 上位性来自几何形状

由于适合度是表型的弯曲函数，单独有利的突变组合起来可能不那么有利甚至有害；上位性的正负取决于群体离最适点有多远 [11]。在最适点附近，有利突变往往表现报酬递减的上位性；当一个突变把性状推过最适点时，组合可以表现符号上位性 [11, 114]。Martin 和 Lenormand 的移位分布还预测：随着背景适合度上升，有利突变变得不那么显性，有害突变变得更显性 [21, 49]。在一个 2009 年的表型模型中，Gros 等表明，正上位性或负上位性都可能受到正向选择，这取决于生物的复杂性以及选择效率与漂变之间的平衡 [50]。

### 13.2.6 杂种适合度

同一景观预测近交系杂交的杂种优势、后代世代的杂种衰退和 Haldane 法则 [12, 13]。

## 13.3 支持证据

### 13.3.1 作为数学的定理

Price、Ewens、Lessard、Frank 和 Grafen 在非常一般的条件下给出了推导；一旦定义了这部分变化，结果本身没有争议 [1, 2, 4, 5]。

### 13.3.2 适合度的加性方差真实存在且常常较大

Sheth 等在山扁豆 *Chamaecrista fasciculata* 中发现，在原产地和分布区外的一个地点，都存在可供持续适应的可观 VA(W)，并有基因型与环境互作 [14]。Kulbaba 等在野外三年内研究了同一植物的三个有系谱的群体，所有群体和年份的 VA(W) 都显著，预测平均适合度每个体增加 0.83 到 6.12 粒种子，并在两个例子中预测衰退群体可被进化拯救 [15]。Bonnet 等对 19 个野生鸟类和哺乳动物的长期研究发现，相对适合度的加性方差常常可观，平均为早先估计的两倍 [16]。较早的汇总认为选择使平均适合度每代提高 0.1–30%，通常为 1–10% [17]；近期基于适合度加性方差的估计几乎都低于 20%，通常低于 10% [18]。

### 13.3.3 微生物中有利突变的表现符合几何模型

在 60 个补偿抗生素抗性代价的大肠杆菌群体中，有利突变的出现率约为每基因组每代 10⁻⁵，其平均效应取决于离最适点的距离，与模型预期一致 [19]。Schoustra 等追踪了构巢曲霉的适应性行走，发现行走较短，相继的适合度增益变小，与走向最适点的行走相符 [124]。Burch 和 Chao 发现，RNA 噬菌体 φ6 的适应以小步在崎岖景观上进行 [125]。Sanjuán、Moya 和 Elena 测量了水泡性口炎病毒单核苷酸替换的适合度效应分布，发现有利效应只占少数 [126]。Eyre-Walker 和 Keightley 综述了适合度效应分布，认为有利突变相对于有害突变并不常见 [127]。Elena 和 Lenski 把微生物进化实验概括为快速适应，其遗传基础在基因水平上常常平行 [128]。Tenaillon 等在 42.2 °C 下进化了 115 个大肠杆菌群体，发现基因和蛋白质复合体水平上的趋同，上位性塑造了至少两条适应路径 [129]。Lang 等追踪了 40 个进化中的酵母群体，发现普遍的搭车和克隆干涉 [130]。Bank、Hietpas、Jensen 和 Bolon 调查了一个基因内景观，发现氨基酸替换之间存在广泛的上位性 [131]。在铜绿假单胞菌中，当野生型适合度中等或较高时，有利的利福平抗性突变服从指数分布 [20]。被固定的有利突变的分布众数为正，因为漂变和克隆干涉清除了大多数效应小的突变 [6]。在 665 个 *Pseudomonas fluorescens* 单步突变中，有利效应在不同环境下与指数分布无法区分 [62]。在大肠杆菌中，当谱系竞争被尽量减少时，有利突变的出现率为每基因组每代 10⁻⁵ 数量级，平均选择优势为 1% [64]。

### 13.3.4 实际有效性状数少

当性状之间存在任意相互作用时，突变效应的分布看起来像独立性状少得多的模型；在基因数不同的物种间比较，较复杂生物的突变往往更有害、变异更小、偏斜更小，与预测一致，但差别有限 [21]。Tenaillon 总结了实验进化数据对模型的定性和定量支持 [22]。Tenaillon 等利用一个将平衡漂变负荷与表型复杂性联系起来的模型，比较了病毒进化实验中的噬菌体 X174 和水泡性口炎病毒 [55]。

### 13.3.5 杂种

类似图 13.1 的杂种基因型几何景观拟合了 *Mytilus* 贻贝的基因组数据以及 *Zea*、*Populus*、*Senecio*、*Mus*、*Teleogryllus* 和 *Drosophila* 的已发表数据，包括近交玉米杂交的杂种优势 [13]。

## 13.4 反面证据与难点

### 13.4.1 定理容易被误读

它并不说平均适合度总在增加；它描述的那部分变化无法直接观察，因为“环境”项包括群体对自身的影响 [3, 5]。图 13.4a 是一个数值例子：部分项保持为正，而平均适合度在第一代下降 0.060637。Okasha 认为，该定理是否具有真正的生物学意义仍未解决，并且取决于是否接受 Fisher 对环境变化的非标准概念 [39]。当选择所偏好的频率并不是使平均适合度最大的频率时，频率依赖选择给出同样性质的拆分 [5, 93]。因此，教科书中“进化使适合度最大化”这句话并不是该定理的推论 [3, 92]。

### 13.4.2 测量 VA(W) 很难

Shaw 和 Shaw 认为，人们预期 VA(W) 可以忽略，再加上估计它的严重统计困难，是估计值如此之少的原因 [10]。Bonnet 等指出，大多数现有估计依赖不适用于适合度数据的高斯假设，并通过模拟支持了一个对数正态对应形式：在该情形下，平均相对适合度的代际变化超过潜在的加性方差 [43]。

### 13.4.3 复杂性代价没有被清楚看到

Welch 和 Waxman 发现模块化多效性只能稍稍减轻 Orr 的代价，但自然界中支持或否定这一代价的证据都很少 [23]。Martin 和 Lenormand 发现，复杂程度差别很大的物种之间，突变效应只有有限的差别 [21]。在小鼠中，大多数骨骼 QTL 只影响很少几个性状，而单个性状的效应量随多效性增加而增大，提示不存在复杂性代价 [57]。Wagner 和 Altenberg 认为，复杂适应需要一种基因型–表型映射，能够改变一种功能而不破坏其他功能 [133]。Hansen 询问模块性是否为可进化性所必需，并得出结论：中等程度的整合可能比普遍多效性或完全独立都更可进化 [134]。Guillaume 和 Otto 对多效性本身的进化建模，发现当联合功能带来强烈权衡时，基因常常走向专门化 [135]。因此，几何模型的各向同性高斯景观和普遍多效性是充分假设，并不是每个生物都满足的描述 [106, 113]。

### 13.4.4 并非都是指数分布

当野生型离最适点较远时，铜绿假单胞菌的有利突变偏向大效应，这由利福平结合的生化机制而不是群体遗传理论解释 [20]。在两种病毒中，Rokyta 等否定了指数尾分布，转而支持具有上界的右截断分布，并发现有利适合度效应与均匀分布一致 [63]。

### 13.4.5 上位性取决于细节

经验适合度景观表明上位性很常见，但取决于适合度的测量方式、所选突变和环境 [24]。在最适点附近，几何模型本身就会产生带符号上位性的崎岖景观，所以它能拟合很多模式，也就可能难以被证伪 [11]。Weinreich、Watson 和 Chao 把符号上位性定义为突变效应的正负随背景改变，并表明它会去掉通往高适合度基因型的一些最短路径 [114]。Weinreich 等发现，通往更适合的 β-内酰胺酶等位基因的突变路径中，只有少数在选择上可及 [115]。Poelwijk 等重建了一个经验景观，其中有多条路径可及 [116]。De Visser 和 Krug 综述了经验景观，发现崎岖性和报酬递减都很常见，因此单一平滑峰并不是普遍情形 [117]。Fragata 等把这些景观放进更广的适合度景观理论 [118]。Phillips 把上位性视为遗传系统的结构特征，而不是加性模型的残差 [119]。Chou 等和 Khan 等都在进化中的微生物里发现有利突变之间的报酬递减上位性 [120, 121]。MacLean、Perron 和 Gardner 在铜绿假单胞菌的利福平抗性中发现同样的模式 [122]。Kryazhimskiy 等发现，即使各品系的突变不同，全局上位性仍使适合度增益可以预测 [123]。Kauffman 和 Levin 的 NK 景观是离散的崎岖替代：适应行走所在景观的崎岖程度由相互作用的位点数决定，而不是由到表型最适点的距离决定 [132]。此外，跨性状和跨物种的经验方差成分研究表明，即使存在基因水平的互作，加性方差通常也占总遗传方差的一半以上，且常常接近 100% [46]。

### 13.4.6 移动的最适点

环境变化时，被固定效应的分布取决于变化速率与群体适应潜力之比，而不只取决于景观 [25]。将 Fisher 模型扩展到多个环境峰后，Martin 和 Lenormand 表明，在具有高迁移率的双生境集合群体中，替换速率和适应速率关键取决于表型–适合度景观的几何结构 [52]。

### 13.4.7 大效应还是小效应？

许多已鉴定的因果变异效应较大，331 个已鉴定变化中约 22% 是顺式调控变化 [26]；Rockman 认为这些容易被发现的等位基因并不具代表性，进化常常通过许多小效应变异进行 [27]。在经过 600 多代选择的有性繁殖 *Drosophila* 中，适应并不伴随新的有利突变的经典清除 [28]。

## 13.5 地位与理由

### 13.5.1 地位标签及其理由

**基本定理：作为精确结果已验证；几何模型：部分验证。** 正确表述为选择所致部分变化的定理是一个精确的恒等式 [1, 2, 5]，其关键量 VA(W) 可以测量，并且在植物和动物中常明显大于零 [15, 16]。几何模型是有用的近似：它关于有利突变比例、最适点附近效应分布和杂种适合度的预测在微生物和杂交中得到支持 [13, 19, 20]，而复杂性代价和被固定因子的指数分布只得到部分支持 [20, 21, 23]。

### 13.5.2 什么结果会改变判断

对基本定理而言，没有经验结果会推翻其作为数学恒等式的“已验证”地位，因为任何失败都说明那部分变化测错了。Shaw 和 Shaw 认为，估计 VA(W) 的严重统计困难是估计值如此之少的原因 [10]；“环境”项包括群体对自身的影响 [3, 5]。如果这些统计障碍持续存在，它的实际地位可能会减弱。Frank 指出，对 Price 方程应用的批评针对的是略去第二个进化分量，而不是针对等价关系本身 [36]。对几何模型而言，证伪取决于有利突变的出现率和效应不随离最适点的距离变化，或与多效性没有关系；复杂性代价没有被清楚看到 [21, 23]，而且它能拟合很多模式，可能难以被证伪 [11]。更清晰的证据可能会改变其“部分验证”地位。

## 13.6 植物、作物与葡萄

### 13.6.1 野生植物

植物中对 VA(W) 最好的直接估计来自 *Chamaecrista fasciculata*，在不同群体、年份和地点都发现了终生适合度的显著加性方差 [14, 15]。在西班牙和德国以不同降水量种植的 517 个拟南芥株系中，选择在炎热干燥的地点最强，63% 的株系死亡，选择改变了全基因组约 5% 变异的频率 [29]。

### 13.6.2 玉米驯化

teosinte branched1（tb1）位点是控制顶端优势的大效应 QTL；玉米等位基因的表达量是大刍草等位基因的两倍 [30]，一个起增强子作用的 Hopscotch 转座子插入比驯化早至少 10,000 年，所以选择利用的是现有变异 [31]。tb1 这样的大效应位点符合适应性行走的最初几步；在 18 个驯化性状中，地方品种的遗传力低于大刍草，加性方差的损失大于显性方差 [32]。

### 13.6.3 杂种优势

Simon 等表明，几何模型解释了已发表的近交玉米杂交产量数据中的杂种优势 [13]。

### 13.6.4 葡萄与无性繁殖的多年生作物

基本定理适用于有性世代。无性繁殖的葡萄品种在代与代之间没有选择响应，所以葡萄中的选择主要发生在少有的实生世代，发生在少数优良品种之间的杂交中，这些品种组成了密集的系谱网络 [33]。栽培葡萄比野生葡萄携带更多杂合状态的有害突变，部分原因是无性繁殖庇护了隐性突变 [34]。用几何模型的话说，一种解读是：一个成功的杂合品种靠近最适点，而它的自交或实生后代会离得更远。

## 13.7 用公开数据检验

### 13.7.1 数据

适用的数据集包括带有终生适合度（结实与存活）的有系谱野外研究，如已发表的 *Chamaecrista* 数据 [15]；全基因组选择实验，如拟南芥降水实验 [29]；以及微生物实验进化中单突变体和双突变体的适合度测量数据 [19, 24]。

### 13.7.2 工具

有用的工具包括用于估计 VA(W) 的 aster 模型或动物模型（MCMCglmm、ASReml、brms） [10, 16]、用于估计适合度效应分布的 polyDFE 或类似工具，以及几何模型的简单模拟。

### 13.7.3 分析

(1) 估计 VA(W) 和 W̄，预测平均适合度的部分变化 VA(W)/W̄，再把这一预测与观察到的变化比较；差距是余项 Δ_E W̄，而不是部分定理的失败 [10, 1]。(2) 用单突变体和双突变体适合度拟合几何模型，估计 n 和到最适点的距离 [11, 22]。(3) 把适应品系中被固定替换的效应大小与指数分布比较 [7]。脚本 [`scripts/ch13_fisher_geometric_figures.py`](../scripts/ch13_fisher_geometric_figures.py) 把 Fisher 公式与模拟突变比较（图 13.2）。脚本 [`scripts/fig13_3_kimura_fixation_cost_complexity.py`](../scripts/fig13_3_kimura_fixation_cost_complexity.py) 加入 Kimura 的固定权重和复杂性代价（图 13.3）。脚本 [`scripts/fig13_4_ftns_split_orr_steps.py`](../scripts/fig13_4_ftns_split_orr_steps.py) 计算两位点拆分和适应性行走的步子（图 13.4）。Hereford、Hansen 和 Houle 表明，野外选择梯度若不标准化就很难比较，这也是测得的 VA(W) 不一定等于平均适合度实际变化的原因之一 [102]。Kruuk 等在野生马鹿群体中发现适合度遗传力较低，提醒人们即使适合度有变异，VA(W) 也可以很小 [103]。Orr 综述了这些计算所需要的适合度，并指出正确的适合度度量取决于生活史 [112]。

### 13.7.4 什么结果会推翻这一理论

对定理而言，没有经验结果可以推翻它：它是恒等式，失败说明那部分变化测错了。对几何模型而言，若有利突变的出现率和效应不随离最适点的距离变化，或多效性与突变效应毫无关系，就会将其证伪。

## 13.8 近年新发现（2015–2026）

### 13.8.1 饱和 GWAS 的效应量分布与几何模型

1998 年，Orr 表明，在 Fisher 几何模型中走向固定最适点的适应性行走期间，被固定的替换具有大致呈指数分布的表型效应 [7]。在对不同祖先背景的 540 万人进行的人类身高全基因组关联研究（GWAS）中，Yengo 等发现 12,111 个独立的单核苷酸多态性（SNPs）解释了几乎全部基于常见 SNP 的遗传力，它们聚集在覆盖约 21% 基因组的 7,209 个区段中 [78]。在样本外，这 12,111 个 SNPs 在欧洲祖先背景群体中解释了 40% 的表型方差（全部 HapMap 3 SNPs 为 45%），但在其他祖先背景群体中解释了约 10–20%（HapMap 3 为 14–24%），在这些群体中定位仍未饱和 [78]。Wainschtein 等利用 25,465 名无亲缘关系的欧洲祖先背景个体的全基因组序列，估计身高的遗传力为 0.68（标准误 0.10），体重指数的遗传力为 0.30（标准误 0.10），且遗传力富集于低频、低连锁不平衡、尤其是改变蛋白质的变异中，这与负选择一致 [79]。在 UK Biobank（N = 126,752）的 28 个人类复杂性状中，Zeng 等在 23 个性状中检测到显著（P < 0.05/28）的选择信号，其效应量与等位基因频率的关系与负选择一致 [80]。在 33 个性状（平均 N = 361k）中，O’Connor 等发现遗传力在常见 SNPs 中的分布比在低频 SNPs 中均匀约 4 倍，并提出负选择清除了关键区域的大效应突变，使常见变异的关联变得平缓 [81]。另外，Boyle 等提出了一个“全基因”模型，在该模型中，相互关联的调控网络使核心通路之外的基因能够解释大部分遗传力 [84]。Simons 等对多维稳定选择下性状的遗传结构进行建模，报道其预测的单参数 GWAS 方差分布与身高和体重指数数据拟合良好 [82]；而 Hayward 和 Sella 将最适点移动后的多基因适应建模为快速的微小频率偏移，随后是较长时间的稳定选择 [86]。如果负选择和稳定选择如上述研究所提示的那样塑造了这些遗传结构，那么将它们与 Fisher 几何模型关于被固定效应呈指数分布的预测相比较，可能有助于阐明适应何时采用多基因偏移而非被固定的步子。

### 13.8.2 长期实验中的适应进化

2013 年，Wiser 等表明，在恒定环境中经历 20 年间 50,000 代之后，来自长期进化实验的大肠杆菌群体的适合度增长没有趋于平缓的迹象，而是遵循一条取决于上位性和克隆干涉的幂律轨迹 [68]。Tenaillon 等分析了这 12 个大肠杆菌群体跨越 50,000 代的 264 个完整基因组，发现保持祖先突变率的群体支持这样一个模型：大多数被固定的突变都是有利的，有利比例随适合度上升而下降，中性突变则稳步累积 [77]。通过对这 12 个群体直至 60,000 代、每 500 代间隔进行的宏基因组测序，Good 等报道了有利变异之间的持续竞争和大多数群体中自发的准稳定共存，还报道随着上位性和历史偶然性改变对不同基因的选择，选择靶点也在变化 [69]。重新分析涵盖病毒、细菌和酵母的微生物进化数据集后，Couce 和 Tenaillon 发现适应能力与初始适合度之间存在一致的反向关系 [71]。在沿单一轨迹起始的大肠杆菌群体中，Wünsche 等发现，适应能力的下降最好由负互作下更小的有利效应量来解释，这种负互作对可用突变效应大小的影响大于对其种类的影响 [72]。然而在出芽酵母中，Bakerlee 等在六种环境下构建了 10 个错义突变的全部组合，并表明全局性的适合度相关趋势源自特定的个别互作 [76]。在三种环境中进化了约 10,000 代的 205 个 *Saccharomyces cerevisiae* 群体（124 个单倍体和 81 个二倍体）中，Johnson 等同样发现了可重复的适应能力下降和历史偶然性，但与大肠杆菌不同，既没有出现长期共存，也没有出现大幅升高的突变率 [73]。通过在细微环境变化中测定数百个适应性酵母突变体，Kinsler 等提出，适应性突变在其进化条件附近表现为局部模块化，而在较远环境中则表现为全局多效性 [75]。

## 13.9 常见错误

- 说定理意味着平均适合度总在增加 [3]。
- 把平均适合度下降当作部分定理的反例；余项 Δ_E W̄ 可以为负，而 VA(W)/W̄ 仍为正（图 13.4a）[1, 92]。
- 把 Fisher 几何模型读成“被固定的突变就是最小的有利突变”，而不加入 Kimura 的固定权重（图 13.3a）[94, 95]。
- 把某个性状的加性方差当作适合度的加性方差。
- 把被固定因子的指数分布当作新突变的分布 [7]。
- 用文献中大效应因果等位基因比例高来衡量它们在进化中的作用 [27]。
- 以为基因数就是几何模型中的复杂性 n [21]。

## 13.10 未解决的问题

### 13.10.1 VA(W) 在年份和地点之间变化多大？它能多大程度上预测平均适合度的实际变化？

对 *Chamaecrista fasciculata* 的野外估计在三个群体和三年中均发现了显著的 VA(W) [15]，而近期对由适合度加性方差引起的平均适合度每代变化的估计几乎都低于 20%，通常低于 10% [18]。野生群体中往往缺乏响应与预测相符的证据，作者认为这可由统计参数估计问题以及干扰响应的生物学机制来解释 [44]；许多估计依赖不适用于适合度数据的高斯假设 [43]。将非高斯模型与观察到的平均适合度变化相结合的多年、多地点有系谱研究，可能有助于阐明 VA(W) 能在多大程度上可靠地预测实际进化。

### 13.10.2 真实生物的有效性状数 n 是多少？植物和动物是否不同？

在 Orr 的模型中，复杂性代价与独立性状数 n 呈标度关系 [9]，但 Martin 和 Lenormand 在基因数不同的物种间仅发现有限的突变效应差别 [21]。Lourenço 等表明，当普遍多效性不成立时，相互矛盾的复杂性估计是意料之中的，而且突变累积实验只测量每个突变所影响的平均性状数，而漂变负荷只反映总性状数 [54]。比较植物和动物类群中有效性状数的标准化估计，可能有助于阐明两者之间的 n 是否存在系统性差异。

### 13.10.3 什么时候驯化 QTL 这样的大效应等位基因主导适应，什么时候是许多小效应变异？

大效应等位基因或许多小效应变异何时主导适应，这一问题仍未解决 [27, 35]；Rockman 认为容易被发现的大效应等位基因并不具代表性，进化常常通过许多小效应变异进行 [27]。在人类身高中，12,111 个独立的常见 SNPs 捕获了几乎全部常见变异遗传力 [78]，而全基因组序列数据提示罕见变异是剩余遗传力的主要来源之一 [79]，Barghi 等还将重复群体之间的位点异质性和非平行性描述为多基因适应的标志 [87]。比较驯化和自然选择模式下完整的效应量结构，可能有助于阐明大效应等位基因何时占主导地位。

### 13.10.4 几何模型能否预测葡萄等无性繁殖作物的杂种优势和近交衰退？

Simon 等表明，Fisher 几何模型拟合了多个经验数据集中的杂种适合度和杂种优势，包括近交玉米杂交 [13]。栽培葡萄比野生葡萄携带更多杂合状态的有害突变，部分原因是无性繁殖庇护了隐性突变 [34]。检验用杂交后代和自交实生苗适合度数据拟合的几何景观能否预测无性繁殖多年生作物系谱中的杂种优势和近交衰退，可能有助于阐明该模型在这类作物中的适用范围。

### 13.10.5 适应性突变的效应量分布是否如几何模型所言为指数型？

在 Fisher 几何模型下，适应性行走期间被固定的替换其表型效应大致服从指数分布 [7]，而罕见的有利突变服从渐近指数分布 [48]。在最适点附近的稳定选择下，Martin 和 Lenormand 推导出有利效应和被固定效应的贝塔分布，当有中等至大量弱相关性状受到选择时，指数分布作为其中的特例被还原出来 [49]。*Pseudomonas fluorescens* 中的有利效应与指数分布无法区分 [62]，而在两种病毒中，指数尾分布被否定，右截断分布更受支持，其有利效应与均匀分布一致 [63]。在人类中，身高 GWAS 提示 12,111 个常见 SNPs 与之有关 [78]，而 UK Biobank 分析在 23 个性状中检测到与负选择一致的选择信号 [80]。在离最适点距离已知的群体之间，比较现有变异结构与被固定替换的效应，可能有助于解决适应性效应何时呈指数分布的问题。

### 13.10.6 考虑多效性，表型有多少有效维度？

在 Orr 的模型中，适应速率随独立性状数 n 增加而下降 [9]，一些作者曾提出多效性可能阻碍进化进程，即所谓的复杂性代价 [57]。对小鼠骨骼 QTL [57] 以及酵母、线虫和小鼠缺失突变体 [56] 的分析报道了受限的多效性，Wagner 和 Zhang 得出结论认为，定量估计更支持变异模块性而非普遍多效性 [58]。相比之下，Hill 和 Zhang 表明，对所有性状都具有可变多效性效应的模型可能模拟出表观模块性，这取决于显著性阈值 [59]；而 Paaby 和 Rockman 指出，多效性的不同定义妨碍了经验检验 [60]。在酵母中，Kinsler 等提出，适应性突变在其进化条件附近表现为局部模块化，而在较远环境中则表现为全局多效性 [75]。将多环境突变体测定与不依赖阈值的统计模型相结合，可能有助于解决有多少有效表型维度支配适应的问题。

### 13.10.7 基本定理的“部分变化”解读能否有实证用途？

作为选择所致的平均适合度部分变化来理解，Fisher 基本定理在数学上是精确的 [1, 2]，Grafen 认为它量化了孟德尔系统中的自然选择 [37]。野外研究报道了野生动物相对适合度中可观的加性遗传方差 [16]，方差成分数据表明，对于复杂性状，加性方差通常超过总遗传方差的一半 [46]。然而 Frank 指出，在 Price 方程应用中略去进化变化的第二个分量会在动态分析中招致批评 [36]；野外常常缺乏对选择的响应 [44]；而且广义线性模型往往比高斯假设更适合适合度数据 [43]。将非高斯 VA(W) 估计与跨世代的环境变化测量相结合，可能有助于阐明“部分变化”解读是否具有实际的预测用途。

## 图

![图 13.1](../figures/ch13/published/simon2018_fig2.jpg)

**图 13.1.** Fisher 几何模型为杂种基因型生成一系列灵活的适合度景观。左侧为模型示意图，有 n = 2 个性状，各自受强度不同的最适化选择。右侧显示不同杂种指数 h 和群体间杂合度 p12 的杂种的期望适合度。(A) 亲本间的全部分化都是不适应的，等位基因之间没有协同适应；杂种适合度随杂合度增加。(B) 亲本系处于最适点；杂种指数受到对称的分歧选择。(C) 只有一个亲本系不适应。原样转载自 Simon A, Bierne N, Welch JJ (2018) Coadapted genomes and selection on hybrids: Fisher’s geometric model explains a variety of empirical patterns. *Evolution Letters* 2:472-498, Figure 2. https://doi.org/10.1002/evl3.66。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 13.2](../figures/ch13/fig13_2_fisher_geometric_model.png)

**图 13.2.** (a) 在 n 维空间中，离最适点距离为 d 的表型受到大小为 r 的随机突变时，突变有利的概率，横轴为标度后的大小 x = r√n/(2d)。点：n = 2、10 和 50 时每点 20,000 个随机突变；线：Fisher 的大 n 结果 1 − Φ(x)。n = 2 时近似较差，任何大于 2d 的突变都不可能有利。(b) 曲线的含义及其遗漏之处；漂变清除了大多数效应小的有利突变，所以最终被固定的步子比 Fisher 预想的大。用 [`scripts/ch13_fisher_geometric_figures.py`](../scripts/ch13_fisher_geometric_figures.py) 生成，随机种子 20261126。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 13.6](../figures/external/P_darwin_cameron_1868.jpg)

**图 13.6.** 朱莉娅·玛格丽特·卡梅伦约 1868 年拍摄的查尔斯·达尔文。 芝加哥艺术博物馆 Alfred Stieglitz 收藏，Adam Cuerden 修复。来源：Wikimedia Commons。许可：公有领域。

![图 13.7](../figures/external/P_ch13_ronald_fisher_portrait_1953.jpg)

**图 13.7.** 1953 年的罗纳德·费希尔。他提出了自然选择基本定理和几何模型。 摄影者不详；阿德莱德大学 Barr Smith 图书馆。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Fisher_1953.jpg。许可：公有领域。

![图 13.8](../figures/external/P_hms_beagle_conrad_martens.jpg)

**图 13.8.** 小猎犬号（HMS Beagle）在火地岛的水道中。Conrad Martens 绘于贝格尔号航行期间（1831–1836）。 来源：Wikimedia Commons。许可：公有领域。

## 参考文献

1. Price GR (1972) Fisher’s ‘fundamental theorem’ made clear. *Annals of Human Genetics* 36:129-140. https://doi.org/10.1111/j.1469-1809.1972.tb00764.x
2. Lessard S (1997) Fisher’s Fundamental Theorem of Natural Selection Revisited. *Theoretical Population Biology* 52:119-136. https://doi.org/10.1006/tpbi.1997.1324
3. Frank SA, Slatkin M (1992) Fisher’s fundamental theorem of natural selection. *Trends in Ecology & Evolution* 7:92-95. https://doi.org/10.1016/0169-5347(92)90248-A
4. Frank SA (1997) The Price equation, Fisher’s fundamental theorem, kin selection, and causal analysis. *Evolution* 51:1712-1729. https://doi.org/10.1111/j.1558-5646.1997.tb05096.x
5. Grafen A (2021) A simple completion of Fisher’s fundamental theorem of natural selection. *Ecology and Evolution* 11:735-742. https://doi.org/10.1002/ece3.6918
6. Rozen DE, de Visser JAGM, Gerrish PJ (2002) Fitness Effects of Fixed Beneficial Mutations in Microbial Populations. *Current Biology* 12:1040-1045. https://doi.org/10.1016/s0960-9822(02)00896-5
7. Orr HA (1998) The population genetics of adaptation: the distribution of factors fixed during adaptive evolution. *Evolution* 52:935-949. https://doi.org/10.1111/j.1558-5646.1998.tb01823.x
8. Orr HA (2005) The genetic theory of adaptation: a brief history. *Nature Reviews Genetics* 6:119-127. https://doi.org/10.1038/nrg1523
9. Orr HA (2000) Adaptation and the cost of complexity. *Evolution* 54:13-20. https://doi.org/10.1111/j.0014-3820.2000.tb00002.x
10. Shaw RG, Shaw FH (2014) Quantitative genetic study of the adaptive process. *Heredity* 112:13-20. https://doi.org/10.1038/hdy.2013.42
11. Blanquart F, Achaz G, Bataillon T, et al. (2014) Properties of selected mutations and genotypic landscapes under Fisher’s geometric model. *Evolution* 68:3537-3554. https://doi.org/10.1111/evo.12545
12. Fraïsse C, Gunnarsson PA, Roze D, et al. (2016) The genetics of speciation: Insights from Fisher’s geometric model. *Evolution* 70:1450-1464. https://doi.org/10.1111/evo.12968
13. Simon A, Bierne N, Welch JJ (2018) Coadapted genomes and selection on hybrids: Fisher’s geometric model explains a variety of empirical patterns. *Evolution Letters* 2:472-498. https://doi.org/10.1002/evl3.66
14. Sheth SN, Kulbaba MW, Pain RE, et al. (2018) Expression of additive genetic variance for fitness in a population of partridge pea in two field sites. *Evolution* 72:2537-2545. https://doi.org/10.1111/evo.13614
15. Kulbaba MW, Sheth SN, Pain RE, et al. (2019) Additive genetic variance for lifetime fitness and the capacity for adaptation in an annual plant. *Evolution* 73:1746-1758. https://doi.org/10.1111/evo.13830
16. Bonnet T, Morrissey MB, de Villemereuil P, et al. (2022) Genetic variance in fitness indicates rapid contemporary adaptive evolution in wild animals. *Science* 376:1012-1016. https://doi.org/10.1126/science.abk0853
17. Burt A (1995) The evolution of fitness. *Evolution* 49:1-8. https://doi.org/10.1111/j.1558-5646.1995.tb05954.x
18. Hendry AP, Schoen DJ, Wolak ME, et al. (2018) The Contemporary Evolution of Fitness. *Annual Review of Ecology, Evolution, and Systematics* 49:457-476. https://doi.org/10.1146/annurev-ecolsys-110617-062358
19. Sousa A, Magalhães S, Gordo I (2012) Cost of Antibiotic Resistance and the Geometry of Adaptation. *Molecular Biology and Evolution* 29:1417-1428. https://doi.org/10.1093/molbev/msr302
20. MacLean RC, Buckling A (2009) The Distribution of Fitness Effects of Beneficial Mutations in Pseudomonas aeruginosa. *PLoS Genetics* 5:e1000406. https://doi.org/10.1371/journal.pgen.1000406
21. Martin G, Lenormand T (2006) A general multivariate extension of Fisher’s geometrical model and the distribution of mutation fitness effects across species. *Evolution* 60:893-907. https://doi.org/10.1111/j.0014-3820.2006.tb01169.x
22. Tenaillon O (2014) The Utility of Fisher’s Geometric Model in Evolutionary Genetics. *Annual Review of Ecology, Evolution, and Systematics* 45:179-201. https://doi.org/10.1146/annurev-ecolsys-120213-091846
23. Welch JJ, Waxman D (2003) Modularity and the cost of complexity. *Evolution* 57:1723-1734. https://doi.org/10.1111/j.0014-3820.2003.tb00581.x
24. Bank C (2022) Epistasis and Adaptation on Fitness Landscapes. *Annual Review of Ecology, Evolution, and Systematics* 53:457-479. https://doi.org/10.1146/annurev-ecolsys-102320-112153
25. Matuszewski S, Hermisson J, Kopp M (2014) Fisher’s geometric model with a moving optimum. *Evolution* 68:2571-2588. https://doi.org/10.1111/evo.12465
26. Stern DL, Orgogozo V (2008) The loci of evolution: how predictable is genetic evolution? *Evolution* 62:2155-2177. https://doi.org/10.1111/j.1558-5646.2008.00450.x
27. Rockman MV (2012) The QTN program and the alleles that matter for evolution: all that’s gold does not glitter. *Evolution* 66:1-17. https://doi.org/10.1111/j.1558-5646.2011.01486.x
28. Burke MK, Dunham JP, Shahrestani P, et al. (2010) Genome-wide analysis of a long-term evolution experiment with Drosophila. *Nature* 467:587-590. https://doi.org/10.1038/nature09352
29. Exposito-Alonso M, 500 Genomes Field Experiment Team, Burbano HA, et al. (2019) Natural selection on the Arabidopsis thaliana genome in present and future climates. *Nature* 573:126-129. https://doi.org/10.1038/s41586-019-1520-9
30. Doebley J, Stec A, Hubbard L (1997) The evolution of apical dominance in maize. *Nature* 386:485-488. https://doi.org/10.1038/386485a0
31. Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
32. Yang CJ, Samayoa LF, Bradbury PJ, et al. (2019) The genetic architecture of teosinte catalyzed and constrained maize domestication. *Proceedings of the National Academy of Sciences* 116:5643-5652. https://doi.org/10.1073/pnas.1820997116
33. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
34. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape ( Vitis vinifera ssp. vinifera ) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
35. Bomblies K, Peichel CL (2022) Genetics of adaptation. *Proceedings of the National Academy of Sciences* 119:e2122152119. https://doi.org/10.1073/pnas.2122152119
[36] Frank SA (2012) Natural selection. IV. The Price equation *. *Journal of Evolutionary Biology* 25:1002-1019. https://doi.org/10.1111/j.1420-9101.2012.02498.x
[37] Grafen A (2015) Biological Fitness and the Fundamental Theorem of Natural Selection. *The American Naturalist* 186:1-14. https://doi.org/10.1086/681585
[38] Queller DC (2017) Fundamental Theorems of Evolution. *The American Naturalist* 189:345-353. https://doi.org/10.1086/690937
[39] Okasha S (2008) Fisher's Fundamental Theorem of Natural Selection—A Philosophical Analysis. *The British Journal for the Philosophy of Science* 59:319-351. https://doi.org/10.1093/bjps/axn010
[41] Ewens WJ (1989) An interpretation and proof of the fundamental theorem of natural selection. *Theoretical Population Biology* 36:167-180. https://doi.org/10.1016/0040-5809(89)90028-2
[43] Bonnet T, Morrissey MB, Kruuk LEB (2019) Estimation of Genetic Variance in Fitness, and Inference of Adaptation, When Fitness Follows a Log-Normal Distribution. *Journal of Heredity* 110:383-395. https://doi.org/10.1093/jhered/esz018
[44] Pujol B, Blanchet S, Charmantier A, et al. (2018) The Missing Response to Selection in the Wild. *Trends in Ecology & Evolution* 33:337-346. https://doi.org/10.1016/j.tree.2018.02.007
[46] Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008
[48] Orr HA (2006) The distribution of fitness effects among beneficial mutations in Fisher's geometric model of adaptation. *Journal of Theoretical Biology* 238:279-285. https://doi.org/10.1016/j.jtbi.2005.05.001
[49] Martin G, Lenormand T (2008) The Distribution of Beneficial and Fixed Mutation Fitness Effects Close to an Optimum. *Genetics* 179:907-916. https://doi.org/10.1534/genetics.108.087122
[50] Gros PA, Le Nagard H, Tenaillon O (2009) The Evolution of Epistasis and Its Links With Genetic Robustness, Complexity and Drift in a Phenotypic Model of Adaptation. *Genetics* 182:277-293. https://doi.org/10.1534/genetics.108.099127
[52] Martin G, Lenormand T (2015) The fitness effect of mutations across environments: Fisher's geometrical model with multiple optima. *Evolution* 69:1433-1447. https://doi.org/10.1111/evo.12671
[54] Lourenço J, Galtier N, Glémin S (2011) COMPLEXITY, PLEIOTROPY, AND THE FITNESS EFFECT OF MUTATIONS. *Evolution* 65:1559-1571. https://doi.org/10.1111/j.1558-5646.2011.01237.x
[55] Tenaillon O, Silander OK, Uzan JP, et al. (2007) Quantifying Organismal Complexity using a Population Genetic Approach. *PLoS ONE* 2:e217. https://doi.org/10.1371/journal.pone.0000217
[56] Wang Z, Liao BY, Zhang J (2010) Genomic patterns of pleiotropy and the evolution of complexity. *Proceedings of the National Academy of Sciences* 107:18034-18039. https://doi.org/10.1073/pnas.1004666107
[57] Wagner GP, Kenney-Hunt JP, Pavlicev M, et al. (2008) Pleiotropic scaling of gene effects and the ‘cost of complexity’. *Nature* 452:470-472. https://doi.org/10.1038/nature06756
[58] Wagner GP, Zhang J (2011) The pleiotropic structure of the genotype–phenotype map: the evolvability of complex organisms. *Nature Reviews Genetics* 12:204-213. https://doi.org/10.1038/nrg2949
[59] Hill WG, Zhang XS (2012) On the Pleiotropic Structure of the Genotype–Phenotype Map and the Evolvability of Complex Organisms. *Genetics* 190:1131-1137. https://doi.org/10.1534/genetics.111.135681
[60] Paaby AB, Rockman MV (2013) The many faces of pleiotropy. *Trends in Genetics* 29:66-73. https://doi.org/10.1016/j.tig.2012.10.010
[62] Kassen R, Bataillon T (2006) Distribution of fitness effects among beneficial mutations before selection in experimental populations of bacteria. *Nature Genetics* 38:484-488. https://doi.org/10.1038/ng1751
[63] Rokyta DR, Beisel CJ, Joyce P, et al. (2008) Beneficial Fitness Effects Are Not Exponential for Two Viruses. *Journal of Molecular Evolution* 67:368-376. https://doi.org/10.1007/s00239-008-9153-x
[64] Perfeito L, Fernandes L, Mota C, et al. (2007) Adaptive Mutations in Bacteria: High Rate and Small Effects. *Science* 317:813-815. https://doi.org/10.1126/science.1142284
[65] Bataillon T, Bailey SF (2014) Effects of new mutations on fitness: insights from models and data. *Annals of the New York Academy of Sciences* 1320:76-92. https://doi.org/10.1111/nyas.12460
[68] Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
[69] Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
[71] Couce A, Tenaillon OA (2015) The rule of declining adaptability in microbial evolution experiments. *Frontiers in Genetics* 6. https://doi.org/10.3389/fgene.2015.00099
[72] Wünsche A, Dinh DM, Satterwhite RS, et al. (2017) Diminishing-returns epistasis decreases adaptability along an evolutionary trajectory. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-016-0061
[73] Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10. https://doi.org/10.7554/elife.63910
[75] Kinsler G, Geiler-Samerotte K, Petrov DA (2020) Fitness variation across subtle environmental perturbations reveals local modularity and global pleiotropy of adaptation. *eLife* 9. https://doi.org/10.7554/elife.61271
[76] Bakerlee CW, Nguyen Ba AN, Shulgina Y, et al. (2022) Idiosyncratic epistasis leads to global fitness–correlated trends. *Science* 376:630-635. https://doi.org/10.1126/science.abm4774
[77] Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
[78] Yengo L, Vedantam S, Marouli E, et al. (2022) A saturated map of common genetic variants associated with human height. *Nature* 610:704-712. https://doi.org/10.1038/s41586-022-05275-y
[79] Wainschtein P, Jain D, Zheng Z, et al. (2022) Assessing the contribution of rare variants to complex trait heritability from whole-genome sequence data. *Nature Genetics* 54:263-273. https://doi.org/10.1038/s41588-021-00997-7
[80] Zeng J, de Vlaming R, Wu Y, et al. (2018) Signatures of negative selection in the genetic architecture of human complex traits. *Nature Genetics* 50:746-753. https://doi.org/10.1038/s41588-018-0101-4
[81] O'Connor LJ, Schoech AP, Hormozdiari F, et al. (2019) Extreme Polygenicity of Complex Traits Is Explained by Negative Selection. *The American Journal of Human Genetics* 105:456-476. https://doi.org/10.1016/j.ajhg.2019.07.003
[82] Simons YB, Bullaughey K, Hudson RR, et al. (2018) A population genetic interpretation of GWAS findings for human quantitative traits. *PLOS Biology* 16:e2002985. https://doi.org/10.1371/journal.pbio.2002985
[84] Boyle EA, Li YI, Pritchard JK (2017) An Expanded View of Complex Traits: From Polygenic to Omnigenic. *Cell* 169:1177-1186. https://doi.org/10.1016/j.cell.2017.05.038
[86] Hayward LK, Sella G (2022) Polygenic adaptation after a sudden change in environment. *eLife* 11. https://doi.org/10.7554/elife.66697
[87] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z
88. Fisher RA (1930) The Genetical Theory of Natural Selection. Clarendon Press, Oxford. https://doi.org/10.5962/bhl.title.27468
89. Price GR (1970) Selection and Covariance. *Nature* 227:520-521. https://doi.org/10.1038/227520a0
90. Robertson A (1966) A mathematical model of the culling process in dairy cattle. *Animal Science* 8:95-108. https://doi.org/10.1017/S0003356100037752
91. Ewens WJ (1969) Mean Fitness Increases when Fitnesses are Additive. *Nature* 221:1076. https://doi.org/10.1038/2211076a0
92. Moran PAP (1963) On the nonexistence of adaptive topographies. *Annals of Human Genetics* 27:383-393. https://doi.org/10.1111/j.1469-1809.1963.tb01535.x
93. Karlin S (1975) General two-locus selection models: Some objectives, results and interpretations. *Theoretical Population Biology* 7:364-398. https://doi.org/10.1016/0040-5809(75)90025-8
94. Kimura M (1962) On the probability of fixation of mutant genes in a population. *Genetics* 47:713-719. https://doi.org/10.1093/genetics/47.6.713
95. Kimura M (1983) The Neutral Theory of Molecular Evolution. Cambridge University Press, Cambridge. https://doi.org/10.1017/CBO9780511623486
96. Lande R (1979) Quantitative Genetic Analysis of Multivariate Evolution, Applied to Brain: Body Size Allometry. *Evolution* 33:402-416. https://doi.org/10.2307/2407630
97. Lande R, Arnold SJ (1983) The Measurement of Selection on Correlated Characters. *Evolution* 37:1210-1226. https://doi.org/10.2307/2408842
98. Fisher RA (1941) Average excess and average effect of a gene substitution. *Annals of Eugenics* 11:53-63. https://doi.org/10.1111/j.1469-1809.1941.tb02272.x
99. Frank SA (1995) George Price’s contributions to evolutionary genetics. *Journal of Theoretical Biology* 175:373-388. https://doi.org/10.1006/jtbi.1995.0148
100. Bijma P (2020) The Price equation as a bridge between animal breeding and evolutionary biology. *Philosophical Transactions of the Royal Society B* 375:20190360. https://doi.org/10.1098/rstb.2019.0360
101. Morrissey MB, Kruuk LEB, Wilson AJ (2010) The danger of applying the breeder’s equation in observational studies of natural populations. *Journal of Evolutionary Biology* 23:2277-2288. https://doi.org/10.1111/j.1420-9101.2010.02084.x
102. Hereford J, Hansen TF, Houle D (2004) Comparing strengths of directional selection: how strong is strong? *Evolution* 58:2133-2143. https://doi.org/10.1111/j.0014-3820.2004.tb01592.x
103. Kruuk LEB, Clutton-Brock TH, Slate J, et al. (2000) Heritability of fitness in a wild mammal population. *Proceedings of the National Academy of Sciences* 97:698-703. https://doi.org/10.1073/pnas.97.2.698
104. Haldane JBS (1957) The cost of natural selection. *Journal of Genetics* 55:511-524. https://doi.org/10.1007/BF02984069
105. Barton NH, Partridge L (2000) Limits to natural selection. *BioEssays* 22:1075-1084. https://doi.org/10.1002/1521-1878(200012)22:12<1075::AID-BIES5>3.0.CO;2-M
106. Waxman D, Welch JJ (2005) Fisher’s Microscope and Haldane’s Ellipse. *The American Naturalist* 166:447-457. https://doi.org/10.1086/444404
107. Hartl DL, Taubes CH (1998) Towards a theory of evolutionary adaptation. *Genetica* 102-103:525-533. https://doi.org/10.1023/A:1017071901530
108. Gillespie JH (1984) Molecular Evolution Over the Mutational Landscape. *Evolution* 38:1116-1129. https://doi.org/10.1111/j.1558-5646.1984.tb00380.x
109. Orr HA (1999) The evolutionary genetics of adaptation: a simulation study. *Genetical Research* 74:207-214. https://doi.org/10.1017/S0016672399004164
110. Orr HA (2002) The population genetics of adaptation: the adaptation of DNA sequences. *Evolution* 56:1317-1330. https://doi.org/10.1111/j.0014-3820.2002.tb01446.x
111. Orr HA (2003) The Distribution of Fitness Effects Among Beneficial Mutations. *Genetics* 163:1519-1526. https://doi.org/10.1093/genetics/163.4.1519
112. Orr HA (2009) Fitness and its role in evolutionary genetics. *Nature Reviews Genetics* 10:531-539. https://doi.org/10.1038/nrg2603
113. Martin G (2014) Fisher’s Geometrical Model Emerges as a Property of Complex Integrated Phenotypic Networks. *Genetics* 197:237-255. https://doi.org/10.1534/genetics.113.160325
114. Weinreich DM, Watson RA, Chao L (2005) Perspective: Sign Epistasis and Genetic Constraint on Evolutionary Trajectories. *Evolution* 59:1165-1174. https://doi.org/10.1111/j.0014-3820.2005.tb01768.x
115. Weinreich DM, Delaney NF, DePristo MA, et al. (2006) Darwinian Evolution Can Follow Only Very Few Mutational Paths to Fitter Proteins. *Science* 312:111-114. https://doi.org/10.1126/science.1123539
116. Poelwijk FJ, Kiviet DJ, Weinreich DM, et al. (2007) Empirical fitness landscapes reveal accessible evolutionary paths. *Nature* 445:383-386. https://doi.org/10.1038/nature05451
117. de Visser JAGM, Krug J (2014) Empirical fitness landscapes and the predictability of evolution. *Nature Reviews Genetics* 15:480-490. https://doi.org/10.1038/nrg3744
118. Fragata I, Blanckaert A, Dias Louro MA, et al. (2019) Evolution in the light of fitness landscape theory. *Trends in Ecology & Evolution* 34:69-82. https://doi.org/10.1016/j.tree.2018.10.009
119. Phillips PC (2008) Epistasis — the essential role of gene interactions in the structure and evolution of genetic systems. *Nature Reviews Genetics* 9:855-867. https://doi.org/10.1038/nrg2452
120. Chou HH, Chiu HC, Delaney NF, et al. (2011) Diminishing Returns Epistasis Among Beneficial Mutations Decelerates Adaptation. *Science* 332:1190-1192. https://doi.org/10.1126/science.1203799
121. Khan AI, Dinh DM, Schneider D, et al. (2011) Negative Epistasis Between Beneficial Mutations in an Evolving Bacterial Population. *Science* 332:1193-1196. https://doi.org/10.1126/science.1203801
122. MacLean RC, Perron GG, Gardner A (2010) Diminishing Returns From Beneficial Mutations and Pervasive Epistasis Shape the Fitness Landscape for Rifampicin Resistance in Pseudomonas aeruginosa. *Genetics* 186:1345-1354. https://doi.org/10.1534/genetics.110.123083
123. Kryazhimskiy S, Rice DP, Jerison ER, et al. (2014) Global epistasis makes adaptation predictable despite sequence-level stochasticity. *Science* 344:1519-1522. https://doi.org/10.1126/science.1250939
124. Schoustra SE, Bataillon T, Gifford DR, et al. (2009) The Properties of Adaptive Walks in Evolving Populations of Fungus. *PLoS Biology* 7:e1000250. https://doi.org/10.1371/journal.pbio.1000250
125. Burch CL, Chao L (1999) Evolution by Small Steps and Rugged Landscapes in the RNA Virus φ6. *Genetics* 151:921-927. https://doi.org/10.1093/genetics/151.3.921
126. Sanjuán R, Moya A, Elena SF (2004) The distribution of fitness effects caused by single-nucleotide substitutions in an RNA virus. *Proceedings of the National Academy of Sciences* 101:8396-8401. https://doi.org/10.1073/pnas.0400146101
127. Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
128. Elena SF, Lenski RE (2003) Evolution experiments with microorganisms: the dynamics and genetic bases of adaptation. *Nature Reviews Genetics* 4:457-469. https://doi.org/10.1038/nrg1088
129. Tenaillon O, Rodríguez-Verdugo A, Gaut RL, et al. (2012) The Molecular Diversity of Adaptive Convergence. *Science* 335:457-461. https://doi.org/10.1126/science.1212986
130. Lang GI, Rice DP, Hickman MJ, et al. (2013) Pervasive genetic hitchhiking and clonal interference in forty evolving yeast populations. *Nature* 500:571-574. https://doi.org/10.1038/nature12344
131. Bank C, Hietpas RT, Jensen JD, et al. (2015) A Systematic Survey of an Intragenic Epistatic Landscape. *Molecular Biology and Evolution* 32:229-238. https://doi.org/10.1093/molbev/msu301
132. Kauffman S, Levin S (1987) Towards a general theory of adaptive walks on rugged landscapes. *Journal of Theoretical Biology* 128:11-45. https://doi.org/10.1016/S0022-5193(87)80029-2
133. Wagner GP, Altenberg L (1996) Perspective: Complex Adaptations and the Evolution of Evolvability. *Evolution* 50:967-976. https://doi.org/10.1111/j.1558-5646.1996.tb02339.x
134. Hansen TF (2003) Is modularity necessary for evolvability? Remarks on the relationship between pleiotropy and evolvability. *Biosystems* 69:83-94. https://doi.org/10.1016/S0303-2647(02)00132-6
135. Guillaume F, Otto SP (2012) Gene Functional Trade-Offs and the Evolution of Pleiotropy. *Genetics* 192:1389-1409. https://doi.org/10.1534/genetics.112.143214
136. Poon A, Otto SP (2000) Compensating for our load of mutations: freezing the meltdown of small populations. *Evolution* 54:1467-1479. https://doi.org/10.1111/j.0014-3820.2000.tb00693.x
137. Bataillon T, Zhang T, Kassen R (2011) Cost of Adaptation and Fitness Effects of Beneficial Mutations in Pseudomonas fluorescens. *Genetics* 189:939-949. https://doi.org/10.1534/genetics.111.130468
