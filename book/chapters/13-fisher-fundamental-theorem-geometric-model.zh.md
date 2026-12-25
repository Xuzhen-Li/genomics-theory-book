# 第 13 章 Fisher 基本定理与几何模型

**地位：基本定理已验证（作为关于选择所致变化的精确陈述）；几何模型部分验证。** 按 Price 和 Ewens 的理解，自然选择引起的平均适合度部分变化，等于适合度的加性遗传方差。这是一条纯粹的数学结果。如今，植物与动物野外群体的估计显示，该方差常明显大于零。几何模型准确预测了大多数突变有害、突变越大越难有利，以及群体靠近最适点时有利效应常近似指数分布。至于强烈的“复杂性代价”，以及将其当作上位性的一般模型，只得到部分支持。

本仓库相关条目：[fisher-geometric-model](../../theories/fisher-geometric-model/THEORY.md)、[orr-exponential-factors](../../theories/orr-exponential-factors/THEORY.md)、[price-equation](../../theories/price-equation/THEORY.md)、[rockman-qtn-versus-polygenes](../../theories/rockman-qtn-versus-polygenes/THEORY.md)、[berg-coop-polygenic-adaptation](../../theories/berg-coop-polygenic-adaptation/THEORY.md)、[infinitesimal-polygenic](../../theories/infinitesimal-polygenic/THEORY.md)、[haldane-cost-of-selection](../../theories/haldane-cost-of-selection/THEORY.md)、[fisher-fundamental-theorem](../../theories/fisher-fundamental-theorem/THEORY.md)。

## 13.1 内容与历史

### 13.1.1 理论的陈述

R. A. Fisher 在 1930 年的《自然选择的遗传理论》中，提出了两个深刻影响适应遗传学的思想 [88]。第一个是自然选择基本定理。按他本人的表述：“任何生物在任何时刻适合度的增长速率，等于它在该时刻适合度的遗传方差。”Price 和随后的 Ewens 澄清，Fisher 谈的是一种部分变化：将各基因型的适合度替换为加性遗传值，并在基因频率变动时令这些值保持恒定，由此算出的平均适合度改变量 [1, 2, 41]。其余变动统统被 Fisher 归为“环境”恶化。按此界定，定理对交配系统、适合度参数和位点数均不设限，但也只刻画这一部分变化 [2]。在单个世代内，选择引起的平均绝对适合度部分变化为 VA(W)/W̄，其中 VA(W) 是绝对适合度的加性遗传方差，W̄ 为平均绝对适合度 [1]。不过总平均适合度未必上升，因为环境、显性和上位性都在同步改变 [4, 5]。

该拆分可由 Price 方程直接推出。设 z 为性状，w 为绝对适合度，Δz 为子代与亲代之差，则有 W̄ Δz̄ = Cov(w, z) + E[w Δz] [89]。令 z 取适合度，并只保留加性分量，即得部分变化 Δ_NS W̄ = VA(W)/W̄。Robertson 自然选择第二定理给出，任意性状的进化改变量等于它与相对适合度的加性遗传协方差，写作 Δz̄ = Cov_A(w/W̄, z) [90, 4]。当性状即适合度本身，该协方差就退化为相对适合度的加性方差，正是 Fisher 的部分项。若进一步假定育种值能预测选择差，第二定理便化作育种者方程；推广到多个相关性状，则成为 Lande 方程 Δz̄ = Gβ [96, 97]。Fisher 早年区分平均超额与平均效应，正是这套加性核算在单位点上的雏形 [98]。

第二个思想是适应的几何模型。模型把生物看作 n 个独立性状空间中的一个点，空间内存在唯一最适点，突变则是长度为 r 的随机位移。Fisher 推算出，极小的一步几乎有 50% 的概率提高适合度；但只要 r 相对至最适点的距离变大，或维度 n 增加，有利概率便急剧下降（图 13.2）。他据此断定，适应依赖效应极小的突变。设表型距最适点为 d，Fisher 的大 n 近似给出有利概率 1 − Φ(x)，其中 x = r√n/(2d)，Φ 为标准正态累积分布函数。当 n = 2 时该近似偏差较大，且长度超过 2d 的突变绝无可能有利（图 13.2）。按本章绘图所用计算，Fisher 公式在 x = 0.05 时给出 P_ben = 0.4801，在 x = 1 时为 0.1587，在 x = 2 时降至 0.0228（图 13.3）。

Kimura 为此补上了固定过程。在大群体里，选择优势为 s 的新有利突变，固定概率约为 2s，绝大多数微效有利突变都会丢失 [94, 95]。一旦用 min(1, 2s) 给每个突变加权，真正推动适应的步长就不再是最微小的那一批。在 20 个性状的模拟中（距最适点距离为 1，适合度函数为 exp(−z²/2)），期望贡献在中等标度大小 x = 0.682 处见顶，峰值为 0.02156，对应的有利概率为 0.2575（图 13.3a）。同一套几何结构还会带来复杂性代价：固定突变大小 r/d = 0.40 时，模拟有利概率在 n = 2 时为 0.4330，n = 10 时降至 0.2748，到 n = 50 时只剩 0.0820（图 13.3b）。

![图 13.3](../figures/ch13/fig13_3_kimura_fixation_cost_complexity.png)

**图 13.3.** 加入 Kimura 固定加权后的 Fisher 几何模型，以及复杂性代价。(a) 随机突变有利的概率，横轴为标度大小 x = r√n/(2d)。黑线是 Fisher 的大 n 结果 1 − Φ(x)；蓝点是 n = 20 维中每个 x 上 20,000 个突变。橙线是适合度为 exp(−z²/2)、表型从离最适点距离 1 出发时的期望贡献 E[min(1, 2s)]。该贡献在 x = 0.682 处达到峰值，等于 0.02156，此时模拟的有利概率为 0.2575。Fisher 公式在 x = 0.05 时给出 0.4801，在 x = 1 时为 0.1587，在 x = 2 时为 0.0228。(b) 三种固定突变大小下，有利概率随性状数 n 的变化，每点 20,000 个突变。r/d = 0.40 时，概率从 n = 2 的 0.4330 降到 n = 10 的 0.2748，再降到 n = 50 的 0.0820。用 [`scripts/fig13_3_kimura_fixation_cost_complexity.py`](../scripts/fig13_3_kimura_fixation_cost_complexity.py) 生成，随机种子 20261126。

### 13.1.2 历史与关键论文

此后数十年，定理的含义一直模糊。人们既不清楚 Fisher 如何推导，也吃不准他究竟指什么，因为平均适合度显然并不总在上升 [1]。Moran 证明，在存在上位性的双位点系统中，可供平均适合度攀爬的适应地形未必存在，即便各基因型适合度恒定，平均适合度也可能下滑 [92]。Ewens 证实，只有当适合度满足可加性时平均适合度才会上升，这正是部分定理拆出来的那一块 [91]。Karlin 在两位点选择综述中也记录了同样结果：一旦介入重组与上位性，平均适合度便与选择所致变化脱节 [93]。1989 年，Ewens 给出系统阐释，确认多位点下平均适合度纵使下降，定理在数学上依然成立，但他判断其生物学价值不及 Fisher 宣称的那样高 [41]。Frank 和 Slatkin 也指出，“平均适合度总在上升”只是教科书误读，偏离了 Fisher 本意，这种误解一定程度上源于 Fisher 与 Wright 进化观的对立 [3]。

Price 方程把相关理论串了起来。Frank 用 Price 方程重新推导基本定理，理清了它与 Robertson 协方差定理、Lande–Arnold 选择回归分析以及 Hamilton 法则的联系 [4, 99]。Queller 进而把 Price 方程称作进化中最基本的定理，由此可统一导出 Fisher 基本定理、Fisher 平均超额方程、Robertson 自然选择第二定理和育种者方程 [38]。Bijma 也将同一条 Robertson–Price 恒等式视作动物育种学与进化生物学之间的桥梁 [100]。Morrissey、Kruuk 和 Wilson 则提醒，育种者方程依赖因果解释，观测性野外数据往往难以满足，Robertson–Price 恒等式才是更稳妥的经验表述 [101]。Grafen 将该定理放回 Fisher 的总适合度框架，补上环境恶化与密度依赖项，说明它只刻画底层性状的定向选择，稳定选择和新增突变方差另有对应项 [5]。更早的 2015 年，Grafen 已借助繁殖值的非遗传定义及个体对群体统计规模的贡献，给出过另一种推导 [37]。

漂变会清除多数微效有利突变 [6]。最终被固定的步长比 Fisher 预想得更大。Orr 追踪群体走向最适点的整个适应性行走，得出固定替换效应大致呈指数递减的规律：少数效应大，多数效应小，且对适合度函数与突变效应分布都不敏感 [7, 8]。他还计算了适应速率，证明突变大小相同时，独立性状越多的复杂生物适应越慢，速率至少按 1/n 下降，复杂性代价比 Fisher 当初设想的更大 [9]。

## 13.2 预测

### 13.2.1 适应速率由适合度的加性方差决定

单代中，选择引起的平均绝对适合度部分变化为 VA(W)/W̄，其中 VA(W) 是绝对适合度的加性遗传方差 [5, 92, 93]。环境、显性和上位性同时在变，总平均适合度未必上升 [4, 5]。总改变量写成 ΔW̄ = VA(W)/W̄ + Δ_E W̄，余项 Δ_E W̄ 囊括显性、上位性、重组、频率依赖、密度依赖以及适合度受到的任何外部变动。VA(W)/W̄ 永不为负。平均适合度下降时，下降量全部来自余项。

图 13.4a 给出一个算例。设两个单倍体位点自由重组，四种单倍型适合度分别为 AB 1.00、Ab 1.25、aB 1.25、ab 0.85，起始频率依次为 0.05、0.45、0.45、0.05。此时两个有利单突变都很常见，且处于互斥连锁。起始平均适合度为 1.2175，过了一代便跌至 1.156863，净降 0.060637；但起初的部分项 VA/W̄ 为 0.000462，此后始终为正。到第 12 代，平均适合度降到 1.116982。重组拆开高适合度单突变，产生低适合度双突变，使环境余项呈负值且压过部分增益。当适合度依赖频率或密度时，同一套算术照样成立：选择推高加性部分，总平均适合度却在下滑 [5, 92, 93]。

![图 13.4](../figures/ch13/fig13_4_ftns_split_orr_steps.png)

**图 13.4.** Price–Ewens 拆分与被固定步子的递减。(a) 自由重组的单倍体两位点群体。适合度为 AB 1.00、Ab 1.25、aB 1.25、ab 0.85；起始频率为 0.05、0.45、0.45、0.05。平均适合度在第一代从 1.2175 降到 1.156863，下降 0.060637，而部分变化 VA/W̄ 从 0.000462 开始并保持为正。第 12 代平均适合度为 1.116982。(b) 12 维中 800 次适应性行走里，每一步被固定突变的平均适合度优势。平均值从第 1 步的 0.09041 降到第 10 步的 0.01590。(c) 合并的 7,996 个被固定优势，均值为 0.04551，中位数为 0.03113，并叠加上具有同一均值的指数密度。用 [`scripts/fig13_4_ftns_split_orr_steps.py`](../scripts/fig13_4_ftns_split_orr_steps.py) 生成，随机种子 20261126。

### 13.2.2 大多数突变有害，大突变很少有利

在几何模型里，群体距最适点为 d 时，随机突变有利的概率约为 1 − Φ(x)，其中 x = r√n/(2d)（图 13.2）。突变越大，有利机会越低。叠加上 Kimura 的固定权重 min(1, 2s) 后，真正贡献于适应的突变便向中等步长偏移（图 13.3a）[94, 95]。Bataillon 和 Bailey 在 2014 年的综述中总结道，表型适合度景观模型可依据初始适应水平和稳定选择强度，预测全体突变的适合度效应分布 [65]。Waxman 和 Welch 证明，各性状所受选择不等时，Fisher 球面会变形为 Haldane 椭球，但有利概率随突变增大而衰减的规律照旧成立 [106]。Hartl 和 Taubes 将这套几何突变模型引入突变–选择–漂变平衡，算得群体距最适点的平均绝对偏差随 n 的平方根增长 [107]。Poon 和 Otto 则将其用于小群体的补偿机制，说明有利突变能够抵消有害突变的固定 [136]。

![图 13.5](../figures/ch13/fig13_5_fisher_geometric_model_adaptive_walk.png)

**图 13.5. Fisher 几何模型：突变大小、多效性与适应性行走。** (a) 二维性状表型空间中的随机多效突变。群体位于当前表型 P，P 与适合度最适点 O 的距离为 z（本章把这一距离记为 d）。落入以 O 为圆心、半径为 z 的圆内的突变使表型更接近 O，因此是有利突变。极小的随机突变（r ≪ z，即 P 周围的小圆）约有一半落在有利区内。r > 2z 的大突变（P 周围的外层虚线圆）在任何方向上都会越过最适点，总是有害的，因此没有一个是有利的 [8, 22]。性状数 n 越多，给定大小的突变有利的机会下降得越快 [9]。(b) 从祖先表型走向 O 的适应性行走呈 Orr 所述的近似指数步长模式：远离最适点的最初几步可以较大，随后随着接近最适点，步长逐步缩小为微调，因为多效性使接近最适点时的大跳跃风险很高 [7, 8]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [7, 8, 9, 22]。

### 13.2.3 被固定的效应近似指数分布

群体走向固定最适点时，固定因子的表型效应大致服从指数分布 [7]。其他模型也给出相近结果。Gillespie 的突变景观模型同样将适应刻画为极端突变效应的相继固定 [108]。Orr 的几何行走模拟印证了相继步长递减的趋势 [109]。此后，他把 DNA 序列适应抽象为从效应分布极端尾部抽取有利步子的行走过程 [110]，并推导出有利突变的适合度效应分布 [111]。实验方面，Bataillon、Zhang 和 Kassen 在 *Pseudomonas fluorescens* 中实测了适应代价与有利突变效应 [137]。

2006 年，Orr 证明几何模型中罕见有利突变服从渐近指数分布 [48]。指数分布其实只是特例。Martin 和 Lenormand 针对最适点附近的稳定选择，推导出有利效应与固定效应的贝塔分布，并在其中还原出指数分布 [49]。后来 Martin 还证明，各向同性几何模型可视为复杂表型网络的局部近似 [113]。

图 13.4b–c 展示了 12 维空间中的 800 次模拟行走：起点距最适点为 1，突变步长服从尺度 0.35 的半正态分布，固定概率取 min(1, 2s)。固定突变的优势逐步缩小。第 1 步固定突变的平均优势高达 0.09041，到第 10 步只剩 0.01590。汇总全部 7,996 个固定优势，均值为 0.04551，中位数为 0.03113。同均值指数分布的速率参数为 21.9736，曲线走势贴近右偏直方图，但两者并不完全重合（图 13.4c）。

### 13.2.4 复杂性有代价

独立性状数 n 越多，适应速率越低 [9]。这正是模型推导出的复杂性代价。当突变大小固定时，Orr 界限至少按 1/n 衰减，原因是 n 增大同时压缩了有利概率以及有利步长中的有效分量 [9]。图 13.3b 直观呈现了前一种效应：在 r/d = 0.80 条件下，模拟有利概率于 n = 2 时为 0.3674，到 n = 50 时降至 0.0020。更早之前，Haldane 提出的选择代价属于另一类约束，衡量的是替换单个等位基因所需付出的选择死亡数 [104]。Barton 和 Partridge 曾综述这两类限制，并一并讨论了连锁与可用变异供给的影响 [105]。

### 13.2.5 上位性来自几何形状

适合度是表型的弯曲函数。因此，两个单独有利的突变合在一起，增益可能缩水，甚至转为有害，上位性的正负取决于群体距最适点的远近 [11]。临近最适点时，有利突变常呈报酬递减上位性；一旦某个突变把表型推过最适点，组合还会显现符号上位性 [11, 114]。Martin 和 Lenormand 的移位分布进一步预测，背景适合度越高，有利突变的显性程度越低，有害突变则越显性 [21, 49]。Gros 等在 2009 年的表型模型中证明，正、负上位性皆可能受正选择青睐，结果取决于生物复杂性以及选择效率与漂变的权衡 [50]。

### 13.2.6 杂种适合度

同一套适合度景观也能解释杂交表现。它同时预测了近交系杂交的杂种优势、后续世代的杂种衰退以及 Haldane 法则 [12, 13]。

## 13.3 支持证据

### 13.3.1 作为数学的定理

这部分变化界定清楚后，定理并无争议。Price、Ewens、Lessard、Frank 和 Grafen 已在极宽泛的条件下完成推导 [14]。

### 13.3.2 适合度的加性方差真实存在且常常较大

野外群体并不缺乏适合度加性方差。Sheth 等在山扁豆 *Chamaecrista fasciculata* 的原产地及分布区外样地均测出可观的 VA(W)，足以支撑持续适应，同时检测到基因型与环境互作 [14]。Kulbaba 等连续三年追踪该物种三个带系谱的野外群体，所有群体和年份的 VA(W) 全部显著，据此推算单株平均适合度可增加 0.83 至 6.12 粒种子，其中两个衰退群体甚至有望获得进化拯救 [15]。在动物方面，Bonnet 等分析了 19 个野生鸟类和哺乳动物的长期数据集，测得相对适合度加性方差常相当可观，均值达到早期估计的两倍 [16]。早先汇总估计选择令平均适合度每代上升 0.1–30%，多集中在 1–10% [17]；近期基于适合度加性方差的估计则几乎全在 20% 以下，通常不足 10% [18]。

### 13.3.3 微生物中有利突变的表现符合几何模型

微生物实验进化为几何模型提供了最直接的证据。在 60 个补偿抗生素抗性代价的大肠杆菌群体中，有利突变出现率约为每基因组每代 10⁻⁵，平均效应取决于距最适点的距离，吻合模型预测 [19]。Schoustra 等追踪构巢曲霉的适应轨迹，观察到行走较短、相继增益递减，符合趋近最适点的走势 [124]。Burch 和 Chao 记录了 RNA 噬菌体 φ6 在崎岖景观上的小步适应 [125]。有利突变本来就不多。Sanjuán、Moya 和 Elena 测定了水泡性口炎病毒单核苷酸替换的适合度效应分布，有利效应只占少数 [126]；Eyre-Walker 和 Keightley 的综述也证实，有利突变远少于有害突变 [127]。Elena 和 Lenski 总结微生物进化实验时写道，适应通常迅速发生，且遗传基础在基因水平上频繁平行 [128]。

重复进化实验同样检验了趋同与上位性。Tenaillon 等在 42.2 °C 下培养 115 个大肠杆菌群体，在基因与蛋白质复合体层面看到广泛趋同，且上位性分出了至少两条适应路径 [129]。Lang 等监测 40 个酵母进化群体，记录到普遍的搭车效应与克隆干涉 [130]。Bank、Hietpas、Jensen 和 Bolon 扫描基因内景观，同样测出氨基酸替换间广泛的上位性 [131]。野生型适合度处于中等或较高水平时，铜绿假单胞菌的有利利福平抗性突变呈指数分布 [20]。不过，已固定有利突变的分布众数为正，因为漂变与克隆干涉清除了绝大多数微效突变 [6]。在 *Pseudomonas fluorescens* 的 665 个单步突变中，不同环境下的有利效应均与指数分布难以区分 [62]。若尽量削弱谱系竞争，大肠杆菌有利突变的出现率落在每基因组每代 10⁻⁵ 数量级，平均选择优势约 1% [64]。

### 13.3.4 实际有效性状数少

现实生物的有效维度远低于基因数。只要性状间存在任意互作，突变效应分布就酷似独立性状少得多的几何模型；跨物种比较基因数不同的生物时，较复杂生物的突变确实更偏向有害、方差和偏度也更小，符合理论方向，只是差距有限 [21]。Tenaillon 曾系统梳理实验进化数据对该模型的定性与定量支持 [22]。此前，Tenaillon 等还构建过联系平衡漂变负荷与表型复杂性的模型，并在病毒进化实验中对比了噬菌体 X174 和水泡性口炎病毒 [55]。

### 13.3.5 杂种

几何景观在杂交数据中拟合良好。类似图 13.1 的杂种基因型模型成功拟合了 *Mytilus* 贻贝的基因组数据，以及 *Zea*、*Populus*、*Senecio*、*Mus*、*Teleogryllus* 和 *Drosophila* 的已发表数据，涵盖了近交玉米杂交的杂种优势 [13]。

## 13.4 反面证据与难点

### 13.4.1 定理容易被误读

基本定理从未断言平均适合度只升不降。它所刻画的部分变化无法直接观测，因为所谓“环境”项已经把群体自身造成的改变算了进去 [3, 5]。图 13.4a 正是反例：部分项始终为正，总平均适合度却在第一代下滑 0.060637。Okasha 提出，定理究竟有无实质生物学意义仍无定论，答案取决于学界愿不愿意接受 Fisher 对“环境变化”的非常规定义 [39]。在频率依赖选择下，只要选择偏好的频率偏离平均适合度极大点，拆分结果就呈现同样性质 [5, 93]。教科书中常见的“进化使适合度最大化”一说，无法从该定理推出 [3, 92]。

### 13.4.2 测量 VA(W) 很难

在野外准确估计 VA(W) 历来棘手。Shaw 和 Shaw 分析，相关估计值稀缺有两大原因：学界长期以为 VA(W) 微不足道，且统计估计本身难度极大 [10]。Bonnet 等进一步说明，多数既有研究套用了不契合适合度数据的高斯假设；他们的模拟支持对数正态对应形式，在该形式下，平均相对适合度的代际变化会超出潜在加性方差 [43]。

### 13.4.3 复杂性代价没有被清楚看到

复杂性代价在自然界很难看清。Welch 和 Waxman 算过，模块化多效性对 Orr 代价的缓解微弱，但野外既缺证实证据，也缺证伪证据 [23]。Martin 和 Lenormand 对比复杂程度悬殊的物种，只看到有限的突变效应差异 [21]。在小鼠骨骼 QTL 研究中，大多数位点仅影响极少数性状，且单个性状的效应量随多效性提高而增大，提示不存在复杂性代价 [57]。Wagner 和 Altenberg 主张，复杂适应离不开特殊的基因型–表型映射，即修改一项功能时不至于破坏其余功能 [133]。Hansen 考察模块性对可进化性的作用后得出结论：中等程度的整合，可进化性可能胜过普遍多效性，也胜过完全独立 [134]。Guillaume 和 Otto 为多效性本身的进化建模，说明一旦联合功能触发强烈权衡，基因往往会走向专门化 [135]。各向同性高斯景观与普遍多效性只是几何模型的充分假设，未必符合每一种真实生物 [106, 113]。

### 13.4.4 并非都是指数分布

指数近似在部分体系中并不成立。当野生型远离最适点时，铜绿假单胞菌的有利突变偏向大效应，背后原因在于利福平结合的生化机制，群体遗传理论解释不了这一点 [20]。在两种病毒里，Rokyta 等排除了指数尾分布，结果更支持带上界的右截断分布，有利适合度效应与均匀分布相符 [63]。

### 13.4.5 上位性取决于细节

经验景观里上位性很常见，却随细节而变。适合度测量方式、所选突变与环境条件都会改变它的面貌 [24]。几何模型在最适点附近自发形成带符号上位性的崎岖景观；这种灵活性使它能拟合多种模式，反过来增加了证伪难度 [11]。Weinreich、Watson 和 Chao 将符号上位性界定为突变效应正负随遗传背景翻转，并证明它会堵死通往高适合度基因型的部分最短路径 [114]。随后 Weinreich 等在 β-内酰胺酶中证实，通向高适合度等位基因的突变路径里，选择上可通行的只有寥寥几条 [115]。不过 Poelwijk 等重建的另一经验景观中，多条路径均可通行 [116]。De Visser 和 Krug 综述各类经验景观后总结，崎岖性与报酬递减相当常见，单一平滑峰远非通例 [117]。Fragata 等将这些结果纳入更广义的适合度景观理论 [118]，Phillips 则主张把上位性看作遗传系统的固有结构，不将其视作加性模型的残差 [119]。

报酬递减在微生物进化中屡见不鲜。Chou 等和 Khan 等都在微生物进化群体中观察到有利突变间的报酬递减上位性 [120, 121]，MacLean、Perron 和 Gardner 在铜绿假单胞菌的利福平抗性演化中也测得同一规律 [122]。Kryazhimskiy 等进一步证实，即便不同品系积累的突变各异，全局上位性仍让适合度增益保持可预测 [123]。若跳出几何模型，Kauffman 和 Levin 的 NK 景观提供了离散的崎岖替代方案：景观崎岖度由互作位点数决定，与到表型最适点的距离无关 [132]。另一方面，跨性状、跨物种的经验方差成分汇总显示，纵使基因层面互作普遍，加性方差仍多占总遗传方差的一半以上，常常逼近 100% [46]。

### 13.4.6 移动的最适点

现实中的最适点很少原地不动。环境变动时，固定效应分布除了受景观影响，还取决于环境变化速率与群体适应潜力之比 [25]。Martin 和 Lenormand 把 Fisher 模型推广至多个环境峰后证明，在高迁移率的双生境集合群体里，替换速率和适应速率极大程度上取决于表型–适合度景观的几何结构 [52]。

### 13.4.7 大效应还是小效应？

已报道的因果变异往往偏大。在 331 个已鉴定进化变异中，约 22% 属于顺式调控改变 [26]。Rockman 反驳称，这类易被检出的大效应等位基因缺乏代表性，进化其实常靠大量微效变异推进 [27]。实验同样支持多基因路径：有性繁殖的 *Drosophila* 经历 600 多代人工选择后，基因组内并未出现新有利突变引发的经典选择性清除 [28]。

## 13.5 地位与理由

### 13.5.1 地位标签及其理由

**基本定理：作为精确结果已验证；几何模型：部分验证。** 限定在选择所致部分变化这一表述下，基本定理是精确恒等式。关键量 VA(W) 可以实测，且在动植物野外群体中常明显大于零 [15, 16]。几何模型则是有用的近似。它对有利突变比例、最适点附近效应分布及杂种适合度的预测，已在微生物与杂交体系中获得印证 [13, 19, 20]；相比之下，复杂性代价与固定因子的指数分布只获部分支持 [20, 21, 23]。

### 13.5.2 什么结果会改变判断

作为数学恒等式，经验数据无法推翻基本定理的“已验证”地位。任何不符只说明那部分变化没测准。不过，它的实用价值仍受观测限制：Shaw 和 Shaw 提到，严重统计困难导致 VA(W) 的实测值长期稀缺 [10]；“环境”项又包含了群体对自身的影响 [3, 5]。若这些统计障碍始终难破，定理的实际地位便会打折扣。Frank 曾澄清，外界对 Price 方程应用的批评，瞄准的是略去第二个进化分量的做法，等价关系本身并无过错 [36]。至于几何模型，若实验证实有利突变的发生率与效应量不随距最适点远近改变，或与多效性毫不相干，模型即告证伪；眼下复杂性代价既未清晰显现 [21, 23]，模型又因拟合弹性过大而难以证伪 [11]。

## 13.6 植物、作物与葡萄

### 13.6.1 野生植物

植物界最扎实的 VA(W) 直接估计来自 *Chamaecrista fasciculata*，不同群体、年份和地点均测出显著的终生适合度加性方差 [14, 15]。田间全基因组试验同样测出强选择。在西班牙与德国不同降水环境下种植 517 个拟南芥株系，炎热干燥地点选择最强，63% 的株系死亡，全基因组约 5% 的变异频率随之改变 [29]。

### 13.6.2 玉米驯化

teosinte branched1（tb1）是控制顶端优势的大效应 QTL。玉米等位基因表达量为大刍草等位基因的两倍 [30]。上游起增强子作用的 Hopscotch 转座子插入早于驯化至少 10,000 年，选择动用的是既有变异 [31]。tb1 符合适应性行走的头几步。在 18 个驯化性状里，地方品种的遗传力低于大刍草，加性方差损失大于显性方差 [32]。

### 13.6.3 杂种优势

几何模型也能解释作物杂种优势。Simon 等利用该模型，成功拟合了已发表的近交玉米杂交产量数据 [13]。

### 13.6.4 葡萄与无性繁殖的多年生作物

基本定理适用于有性世代。无性繁殖的葡萄品种在代际间没有选择响应，选择主要发生在罕见的实生世代，集中于少数优良品种之间的杂交，这些品种构成了密集的系谱网络 [33]。栽培葡萄比野生葡萄携带更多杂合状态的有害突变，部分原因在于无性繁殖庇护了隐性突变 [34]。按几何模型的视角来解读，一个成功的杂合品种靠近最适点，而它的自交或实生后代会偏离到更远处。

## 13.7 用公开数据检验

### 13.7.1 数据

公开检验可从三类数据入手。第一类是含终生适合度（结实与存活）记录的有系谱野外研究，如已发表的 *Chamaecrista* 数据 [15]；第二类是全基因组选择实验，如拟南芥降水实验 [29]；第三类则是微生物实验进化中的单突变体与双突变体适合度测定 [19, 24]。

### 13.7.2 工具

对应分析已有成熟软件可用。估计 VA(W) 可采用 aster 模型或动物模型（MCMCglmm、ASReml、brms）[10, 16]；推断适合度效应分布可用 polyDFE 及同类程序；几何模型则可直接用简单模拟验证。

### 13.7.3 分析

1. 先估计 VA(W) 与 W̄，算出平均适合度部分变化预测值 VA(W)/W̄，再与实测变化对照。两者差值归入余项 Δ_E W̄。这不代表部分定理失效。
2. 用单、双突变体适合度拟合几何模型。由此可估算有效维度 n 及群体到最适点的距离 [11, 22]。
3. 核对固定替换的分布形态。把适应品系中已固定替换的效应量与指数分布对比 [7]。

本章附带三个复现脚本。[`scripts/ch13_fisher_geometric_figures.py`](../scripts/ch13_fisher_geometric_figures.py) 将 Fisher 近似公式与模拟突变对比（图 13.2）；[`scripts/fig13_3_kimura_fixation_cost_complexity.py`](../scripts/fig13_3_kimura_fixation_cost_complexity.py) 叠加 Kimura 固定权重并绘制复杂性代价（图 13.3）；[`scripts/fig13_4_ftns_split_orr_steps.py`](../scripts/fig13_4_ftns_split_orr_steps.py) 计算两位点拆分及适应性行走步长（图 13.4）。

解读野外结果时须留意三项口径问题。Hereford、Hansen 和 Houle 证明，野外选择梯度若未标准化便难以横向比较，这也是实测 VA(W) 未必等于平均适合度实际变化的原因之一 [102]。Kruuk 等在野生马鹿群体中测得较低的适合度遗传力，说明哪怕适合度本身变异不小，VA(W) 仍可能很低 [103]。Orr 在综述相关计算所需的适合度定义时也强调，恰当的适合度指标取决于物种生活史 [112]。

### 13.7.4 什么结果会推翻这一理论

经验数据推翻不了基本定理。它属于数学恒等式，若与实测不符，问题出在部分变化的测量上。几何模型则可证伪：一旦有利突变的出现率和效应量不随距最适点远近变化，或多效性与突变效应毫无关联，模型即告失效。

## 13.8 近年新发现（2015–2026）

### 13.8.1 饱和 GWAS 的效应量分布与几何模型

1998 年，Orr 推导出 Fisher 几何模型中走向固定最适点时，固定替换的表型效应大致呈指数分布 [7]。大样本人类 GWAS 提供了对照证据。Yengo 等汇总跨祖先背景 540 万人的身高 GWAS 数据，定位出 12,111 个独立单核苷酸多态性（SNPs），几乎囊括全部常见 SNP 遗传力；这些位点聚在 7,209 个基因组区段内，覆盖约 21% 的基因组 [78]。样本外检验显示，这 12,111 个 SNPs 在欧洲祖先群体中解释 40% 的表型方差（全部 HapMap 3 SNPs 为 45%），但在其他祖先群体里仅解释约 10–20%（HapMap 3 为 14–24%），定位尚远未饱和 [78]。基于 25,465 名无亲缘关系欧洲祖先个体的全基因组序列，Wainschtein 等估算出人类身高遗传力为 0.68（标准误 0.10），体重指数为 0.30（标准误 0.10），且遗传力富集在低频、低连锁不平衡、尤其是改变蛋白质序列的变异中，与负选择预期吻合 [79]。

选择信号在大样本队列中同样清晰。在 UK Biobank（N = 126,752）的 28 个人类复杂性状里，Zeng 等在其中 23 个性状检出显著选择信号（P < 0.05/28），效应量与等位基因频率的关系指向负选择 [80]。O’Connor 等分析 33 个性状（平均 N = 361k）后测得，遗传力在常见 SNPs 中的分布比低频 SNPs 均匀约 4 倍；他们推论，负选择清除了关键区段的大效应突变，把常见变异的关联信号拉平了 [81]。此外，Boyle 等提出“全基因”模型，假定相互连接的调控网络让核心通路以外的基因承担了大部分遗传力 [84]。针对多维稳定选择，Simons 等建立的遗传结构模型给出单参数 GWAS 方差分布，与身高和体重指数实测数据拟合良好 [82]；Hayward 和 Sella 则将最适点移动后的多基因适应刻画为先快速微调等位基因频率，再转入长期稳定选择 [86]。将这类受负选择与稳定选择塑造的遗传结构，同 Fisher 几何模型的指数固定效应预测相对照，有助于厘清适应何时走多基因微调路径，何时走固定替换路径。

### 13.8.2 长期实验中的适应进化

恒定环境中的适应可以延续数万代。2013 年，Wiser 等报告，长期进化实验中的大肠杆菌历经 20 年、50,000 代后，适合度增速并未见顶，总体沿一条受上位性与克隆干涉支配的幂律轨迹攀升 [68]。Tenaillon 等解析这 12 个群体横跨 50,000 代的 264 个完整基因组，证实保持祖先突变率的群体符合以下模式：固定突变大多有利，有利占比随适合度升高逐步回落，中性突变则匀速累积 [77]。Good 等进一步每隔 500 代对这 12 个群体做宏基因组测序直至第 60,000 代，观察到有利变异持续竞争，且多数群体自发形成准稳定共存；上位性与历史偶然性不断改写各基因所受选择，选择靶点随之漂移 [69]。

起点越适合，提升空间越小。Couce 和 Tenaillon 重新分析涵盖病毒、细菌与酵母的数据集，在适应能力与初始适合度之间测出稳定的负相关 [71]。针对沿同一轨迹起步的大肠杆菌群体，Wünsche 等证实，适应能力衰减最宜归因于负互作压缩了有利效应量，且负互作改变效应幅度的力度大于改变可用突变种类 [72]。但在出芽酵母里，Bakerlee 等在六种环境下穷举了 10 个错义突变的全部组合，证明表面上全局性的适合度相关趋势，实则来自具体位点间的个别互作 [76]。Johnson 等追踪了在三种环境中演化约 10,000 代的 205 个 *Saccharomyces cerevisiae* 群体（含 124 个单倍体与 81 个二倍体），同样看到可重复的适应能力下滑和历史偶然性，却未像大肠杆菌那样出现长期共存或突变率剧增 [73]。Kinsler 等在细微环境扰动下测定数百个适应性酵母突变体，提出突变在原进化条件附近呈局部模块化，挪到较远环境时则显露全局多效性 [75]。

## 13.9 常见错误

- 将定理误读为平均适合度必升 [3]。
- 把平均适合度下降当成部分定理的反例。余项 Δ_E W̄ 可为负，VA(W)/W̄ 仍为正（图 13.4a）。
- 忽略 Kimura 固定权重。这会把 Fisher 几何模型误读成“被固定的一定是最小有利突变”（图 13.3a）[94, 95]。
- 混淆单性状加性方差与适合度加性方差。
- 把固定因子的指数分布当成新突变分布。该分布只针对固定替换 [7]。
- 文献中大效应因果等位基因占比高。不能据此衡量它们在进化中的作用 [27]。
- 把基因数直接等同于几何模型中的复杂性 n。二者不能画等号 [21]。

## 13.10 未解决的问题

### 13.10.1 VA(W) 在年份和地点之间变化多大？它能多大程度上预测平均适合度的实际变化？

*Chamaecrista fasciculata* 三个野外群体连续三年的测定均检出显著 VA(W) [15]；近期跨研究汇总则显示，由适合度加性方差推动的平均适合度每代改变量几乎全低于 20%，多在 10% 以下 [18]。然而，野外观测往往对不上预测。作者将这种落差归因于统计参数估计偏差，以及干扰选择响应的生物学机制 [44]；况且不少既有估计沿用了不适合适合度数据的高斯假设 [43]。

### 13.10.2 真实生物的有效性状数 n 是多少？植物和动物是否不同？

有效性状数 n 至今没有统一标尺。Orr 模型中复杂性代价按独立性状数 n 标度 [9]，但 Martin 和 Lenormand 对比基因数悬殊的物种时，只测得有限的突变效应差异 [21]。Lourenço 等阐明，只要普遍多效性不成立，不同方法给出矛盾的复杂性估计不足为奇：突变累积实验测的是单个突变平均波及的性状数，漂变负荷反映的则是总性状数 [54]。

### 13.10.3 什么时候驯化 QTL 这样的大效应等位基因主导适应，什么时候是许多小效应变异？

大效应位点与微效多基因何时各占上风，学界仍无定论 [27, 35]。Rockman 主张，易被定位的大效应等位基因缺乏代表性，进化常经由大量微效变异推进 [27]。人类身高正是多基因架构的典型。12,111 个独立常见 SNPs 捕获了几乎全部常见变异遗传力 [78]，全基因组测序提示罕见变异是剩余遗传力的主要来源之一 [79]；Barghi 等也把重复群体间的位点异质性与非平行性视作多基因适应的标志 [87]。

### 13.10.4 几何模型能否预测葡萄等无性繁殖作物的杂种优势和近交衰退？

几何模型拟合了多种杂交数据。Simon 等用该模型拟合了多套经验数据集的杂种适合度与杂种优势，涵盖近交玉米杂交 [13]。在无性繁殖作物里，情况更复杂：栽培葡萄比野生葡萄积累了更多杂合状态的有害突变，部分原因在于无性繁殖庇护了隐性突变 [34]。若用杂交后代与自交实生苗的适合度数据拟合几何景观，即可直接检验它能否预测无性繁殖多年生作物系谱中的杂种优势与近交衰退。

### 13.10.5 适应性突变的效应量分布是否如几何模型所言为指数型？

在 Fisher 几何模型里，适应性行走中固定替换的表型效应大致呈指数分布 [7]，罕见有利突变则服从渐近指数分布 [48]。针对最适点附近的稳定选择，Martin 和 Lenormand 推导出有利效应与固定效应的贝塔分布，仅当有中等至大量弱相关性状受选择时，才退化为指数特例 [49]。经验数据却呈现分歧。*Pseudomonas fluorescens* 的有利效应与指数分布难以区分 [62]；两种病毒中却排除了指数尾分布，结果偏向右截断分布，有利效应贴近均匀分布 [63]。人类复杂性状中，身高 GWAS 关联到 12,111 个常见 SNPs [78]，UK Biobank 分析则在 23 个性状里检出符合负选择的选择信号 [80]。

### 13.10.6 考虑多效性，表型有多少有效维度？

在 Orr 模型中，适应速率随独立性状数 n 上升而走低 [9]，不少学者据此提出多效性会拖慢进化，称作复杂性代价 [57]。实测估计却长期对立。小鼠骨骼 QTL [57] 以及酵母、线虫和小鼠缺失突变体 [56] 均显示多效性受限，Wagner 和 Zhang 因而判断，定量结果更偏向变异模块性，偏离普遍多效性 [58]。Hill 和 Zhang 反驳称，对全性状赋予可变多效性效应的模型，在不同显著性阈值下同样能产生表观模块性 [59]；Paaby 和 Rockman 也提醒，多效性定义不统一直接妨碍了经验检验 [60]。Kinsler 等在酵母中的测定给出折中结果：适应性突变在原进化条件附近呈局部模块化，放到较远环境中就暴露出全局多效性 [75]。

### 13.10.7 基本定理的“部分变化”解读能否有实证用途？

限定在“选择所致平均适合度部分变化”的口径下，Fisher 基本定理在数学上完全精确，Grafen 认为它精确量化了孟德尔体系中的自然选择 [37]。野生动物的长期研究也测出可观的相对适合度加性遗传方差 [16]，跨性状方差成分数据显示，复杂性状的加性方差常占总遗传方差一半以上 [46]。但在实证预测上仍存在障碍。Frank 提到，套用 Price 方程时省去第二个进化分量，在动态分析中屡遭质疑 [36]；野外群体本就常不见预期的选择响应 [44]；统计建模上，广义线性模型也往往比高斯假设更贴合适合度数据 [43]。

## 图

![图 13.1](../figures/ch13/published/simon2018_fig2.jpg)

**图 13.1.** Fisher 几何模型为杂种基因型生成一系列灵活的适合度景观。左侧为模型示意图，有 n = 2 个性状，各自受强度不同的最适化选择。右侧显示不同杂种指数 h 和群体间杂合度 p12 的杂种的期望适合度。(A) 亲本间的全部分化都是不适应的，等位基因之间没有协同适应；杂种适合度随杂合度增加。(B) 亲本系处于最适点；杂种指数受到对称的分歧选择。(C) 只有一个亲本系不适应。原样转载自 Simon A, Bierne N, Welch JJ (2018) Coadapted genomes and selection on hybrids: Fisher’s geometric model explains a variety of empirical patterns. *Evolution Letters* 2:472-498, Figure 2. https://doi.org/10.1002/evl3.66。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 13.2](../figures/ch13/fig13_2_fisher_geometric_model.png)

**图 13.2.** (a) 在 n 维空间中，离最适点距离为 d 的表型受到大小为 r 的随机突变时，突变有利的概率，横轴为标度后的大小 x = r√n/(2d)。点：n = 2、10 和 50 时每点 20,000 个随机突变；线：Fisher 的大 n 结果 1 − Φ(x)。n = 2 时近似较差，任何大于 2d 的突变都不可能有利。(b) 曲线的含义及其遗漏之处；漂变清除了大多数效应小的有利突变，所以最终被固定的步子比 Fisher 预想的大。用 [`scripts/ch13_fisher_geometric_figures.py`](../scripts/ch13_fisher_geometric_figures.py) 生成，随机种子 20261126。

## 补充图（开放来源）

以下插图取自开放获取论文、Wikimedia Commons 与公有领域。每条图注均标明出处与许可。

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
