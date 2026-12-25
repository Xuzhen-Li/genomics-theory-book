# 第 14 章 群体结构：距离隔离与转移平衡

**地位：距离隔离已验证；转移平衡有争议。** 植物、动物和人类中都普遍存在遗传分化随地理距离增大的现象。在拥有扩散直接估计的案例里，Rousset 用 FST/(1 − FST) 对距离做回归，结果比早期各类间接方法更贴合实测。Wright 的转移平衡理论主张，小亚群内的漂变叠加亚群间的选择，能够推动物种从一个适应峰跃迁到更高的峰。这套机制在模型里走得通。但在自然界中，很少有观察非靠它才能解释，更简单的过程往往同样说得通，而且它的第三阶段面临很强的理论障碍。

本仓库相关条目：[isolation-by-distance](../../theories/isolation-by-distance/THEORY.md)、[stepping-stone-model](../../theories/stepping-stone-model/THEORY.md)、[island-model](../../theories/island-model/THEORY.md)、[rousset-ibd-from-pairwise-fst](../../theories/rousset-ibd-from-pairwise-fst/THEORY.md)、[weir-cockerham-fst](../../theories/weir-cockerham-fst/THEORY.md)、[whitlock-fluctuating-fst](../../theories/whitlock-fluctuating-fst/THEORY.md)、[shifting-balance](../../theories/shifting-balance/THEORY.md)、[metapopulation](../../theories/metapopulation/THEORY.md)、[wade-mccauley-extinction-recolonization](../../theories/wade-mccauley-extinction-recolonization/THEORY.md)、[slatkin-ibd-from-pairwise-m](../../theories/slatkin-ibd-from-pairwise-m/THEORY.md)。

## 14.1 内容与历史

### 14.1.1 理论的陈述

1943 年，Sewall Wright 在《距离隔离》中先构建了最简单的结构模型，即岛屿模型：每个亚群内部随机交配，只有一部分迁入者随机来自整个物种 [2]。他随即拿它去对照连续分布的群体。在连续群体里，个体只与邻近个体交配，遗传分化不会在整个分布区保持均匀，会随着空间分隔逐步累积。Wright 看重这类局部分化，认为它们给亚群间的选择打下了基础，“比随机交配下唯一可能发生的混合选择（mass selection），更有效地推动整个物种的适应进步” [2]。他提出的转移平衡理论分为三个阶段：(I) 小亚群中的漂变使其跨过适合度较低的低谷；(II) 选择将其推向新的更高的峰；(III) 该亚群通过迁移输出新的基因组合，带动整个物种移向更高的峰 [5]。

Rousset 推导了一维模型中的 F 统计量和二维模型中的溯祖时间，提出线状生境用成对 FST/(1 − FST) 对距离回归，二维生境则对距离的对数回归（图 14.2） [8]。斜率估计的是 D 与 σ² 的乘积。这里 D 记作群体密度，σ² 记作亲代扩散距离的二阶矩，回归由此将 FST/(1 − FST) 直接与局部群体统计特征和扩散联系起来 [8]。

### 14.1.2 历史与关键论文

1931 年，Sewall Wright 在《孟德尔群体中的进化》中阐述了分成亚群的物种如何进化 [1]。随后他在《群体的遗传结构》中提出 F 统计量。这套指标可分层次度量结构 [3]。Kimura 和 Weiss 将踏脚石模型形式化，限定群体只与相邻群体交换迁入者，并推导出群体间遗传相关随距离衰减的规律 [4]。群体结构的现代估计则始于 Weir 和 Cockerham 的 F 统计量估计量 [6]。

1987 年，Slatkin 将地理变异综述为突变、漂变、局部选择与基因流之间的平衡，并对比了直接监测个体移动与基于空间基因频率做间接推断两条路线 [35]。他进一步推算了岛屿模型隐含的基因流 M̂ = (1/FST − 1)/4，发现在平衡和非平衡群体中它都随地理距离规则下降，突变率较小时几乎不受突变率影响 [7]。2008 年，固定指数遭到质疑。Jost 指出，基因多样性较高时，固定指数 GST 及其相关指标必然趋近于零，即使亚群间不共享任何等位基因也不例外，而且它们与分化没有单调关系 [37]。2013 年，Bhatia 等对比了基因分型芯片数据与测序数据上已发表的成对 HapMap 群体 FST，发现同一群体对的估计值变动很大（在某些情况下超过两倍），很大程度上源于估计方法不同 [36]。

### 14.1.3 F 统计量、估计量以及 FST 并不度量什么

Wright 的 F 统计量刻画三个层次的基因相关 [3, 91]。FIS 度量个体内基因相对于所在亚群的相关，FST 度量亚群内基因相对于总体的相关，FIT 用 (1 − FIT) = (1 − FIS)(1 − FST) 把两者合在一起。Nei 把基因多样性分成亚群内平均多样性 HS 和总多样性 HT，定义 GST = (HT − HS)/HT；按通常的杂合度定义，两个等位基因时它等于 FST [85]。Cockerham 将同一统计量改写成组内相关，并指出它只能以样本中亲缘最远的基因为参照来估计 [98]。随后，Weir 和 Cockerham 给出 FST、FIT 和 FIS 的矩估计量，把样本量、群体数和多等位基因都纳入计算 [6]。Weir 和 Hill 后来允许群体特异的共祖先系数和群体间共祖先系数，但基准仍是群体对间的平均共祖先系数 [96]。1984 年的估计量假设各群体独立。迁移打破了这一前提，Weir 和 Goudet 于是改用一组参照等位基因，重新表述了群体结构、亲缘关系和近交 [97]。

Hudson、Slatkin 和 Maddison 从多态位点的频率估计 FST，逐位点计算，再与基因树上迁移事件的分支分类计数相比较 [86]。两种方法各有胜场。没有重组时，分支分类计数表现更好；重组率接近真核生物核基因时，FST 占优；而在极低迁移下（Nm = 0.1），所检验的每一种重组率都是 FST 更好 [86]。如今常称的 Hudson 估计量取的是跨位点平均值之比；Bhatia 等测试发现，改成对比值求平均、分别对分子和分母求平均，或过滤稀有变异，都能让成对 FST 变动超过两倍 [36]。Slatkin 则把 FST 表述为平均溯祖时间之比：两个基因进入同一亚群的耗时由迁移矩阵决定，同处一亚群后发生溯祖的耗时由个体总数决定 [87]。这一解读同时给出有限岛屿模型、一维和二维踏脚石模型中的 FST，也给出 FST 接近平衡态的速率 [87]。

FST 只是个相对指标。只要群体内多样性升高，哪怕群体之间不共享等位基因，FST 也会下降 [88, 89, 37]。Charlesworth 指出，FST 强烈受群体内多样性左右；当连锁选择在某些位点比另一些位点更剧烈地压低变异时，位点间的 FST 差异可能完全源自这种多样性落差 [88]。Hedrick 注意到，GST 的最大值低于群体内平均纯合度，高变位点即使亚群间不共享等位基因，GST 也可以很低；他据此把标准化 GST 定义为观测值除以该最大值 [89, 90]。对于 k 个群体，这一最大值为 (k − 1)(1 − HS)/((k − 1) + HS) [90, 92]。Jost 的 D 采用有效等位基因数的乘性分割：D = [n/(n − 1)] (HT − HS)/(1 − HS) [37]。只要两个群体不共享等位基因，D 在每一个 HS 上都等于 1，而 GST 会随 HS 升高趋向于零（图 14.3a） [37]。

替代指标也绕不开频率约束。Jakobsson、Edge 和 Rosenberg 证明，最常见等位基因的频率 M 限制了 FST 的取值上限；当 M 在 0 与 1 之间均匀抽取时，平均最大 FST 约为 0.3585（图 14.3b） [94]。Alcala 和 Rosenberg 后来发现，GST′ 和 Jost 的 D 同样受等位基因频率约束，作为 M 的函数时最大值同样远低于 1 [95]。Whitlock 反对用 G′ST 和 D 取代 FST：两者都强烈依赖突变率，而且 D 只针对所测量的位点，对群体动态的指示很差 [93]。Ryman 和 Leimar 回应说 GST 仍然有用，Verity 和 Nichols 也认可 GST 度量分化的能力，只是有时需要把 D 或 G′ST 放在一旁对照 [130, 131]。Meirmans 和 Hedrick 则建议同时报告 FST，再配上 F′ST 或 D 之一 [92]。

## 14.2 预测

### 14.2.1 距离隔离

扩散受限时，成对分化随距离上升。一维空间下 FST/(1 − FST) 随距离线性增长，二维空间下则随距离对数线性增长，斜率分别为 1/(4Dσ²) 和 1/(4πDσ²)（图 14.2） [8]。在带密度依赖调节的二维连续体模型中，邻域大小较小时经典的 Malécot 公式会失效；邻域较大时，该公式借助有效扩散率 σe、有效密度 ρe 和局部相互作用尺度 κ，仍能准确近似基因相同性 [38]。

### 14.2.2 岛屿模型是特例

迁入者若随机来自全物种，距离便不起作用。所有群体对的分化相同 [2, 7]。

![图 14.5](../figures/ch14/fig14_5_population_structure_models_island_stepping_stone_ibd.png)

**图 14.5. 群体结构与基因流的经典空间模型。** (a) 在 Wright 岛屿模型中，每个亚群体都以相同的迁移率 m 通过共享的迁移库交换迁移个体，与亚群体之间的距离无关。空间距离不起作用，在理想化假设下，平衡时 F_ST ≈ 1 / (4N_e m + 1) [1, 2, 20]。(b) 在踏脚石模型中，基因流只发生在相邻亚群体之间，图中分别画出一维（如河流或海岸线）和二维（斑块网格）的情形。一维图中每个箭头标为 m/2，即一个亚群体从一侧邻居获得的迁移个体份额。分化随距离增大，在一维情形下最明显 [4]。(c) 连续空间的距离隔离：连续空间中有限的扩散（σ）形成平滑的祖先梯度。局部邻域大小为 4πDσ²，成对之间的遗传距离 F_ST / (1 − F_ST) 随地理距离增大 [2, 8]。(d) 大陆—岛屿模型：来自大型源群体（该等位基因频率为 p_0）的单向迁入以速率 m 到达小岛，岛上局部选择强度为 s。除非 s > m，单向基因流会淹没岛上的局部适应。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [1, 2, 4, 8, 20]。

### 14.2.3 植物因交配方式和扩散而不同

异交和木本物种的分化通常较小。母系遗传标记的空间结构则主要取决于种子扩散 [9, 10]。

### 14.2.4 转移平衡

前提是第三阶段可行。在这一条件下，由许多小而部分隔离的亚群组成的群体，在崎岖景观上的适应速度应快于大的随机交配群体，新适应会从局部亚群扩散到整个分布区 [5, 11]。在第三阶段的确定性数值模型中（大多包含 2–9 个位点），即使对于显性等位基因迁移比选择低两个数量级，或对于隐性等位基因低一个数量级，有利组合通常仍会固定，双向迁移下亦是如此 [48]。

### 14.2.5 岛屿模型、踏脚石模型、距离隔离与环境隔离

四种空间模型对成对分化作出不同预测。岛屿模型中，每个亚群从同一个库抽取迁入者，FST 只取决于迁入个体数，与地理距离无关 [1, 2]。踏脚石模型中，亚群只与相邻亚群交换迁入者，遗传相关随步数下降 [4]。距离隔离是这一思路的连续形式：配偶来自附近，遗传相似性随距离衰减 [2]。Wright 后来比较了连续群体中的自交、兄妹交配和亲代扩散不对称，并将邻域大小与密度及亲代扩散的标准差联系起来 [132]。Barton 和 Wilson 把谱系与地理结合起来，指出邻域大小较大时，只有一小部分基因对亲缘很近，当前基因流的信息也只来自这一小部分配对 [101]。

环境隔离提出了另一条机制：基因流在不相似的生境之间减弱，计入地理距离后，分化追随生态距离 [22, 103, 104]。Shafer 和 Wolf 对 106 项研究做荟萃分析，估计环境隔离的平均效应为 0.34（95% CI 0.24–0.42），控制空间自相关后为 0.26（95% CI 0.13–0.37），同时发现空间自相关降低了分化与环境变量的相关，却不降低与表型的相关 [103]。Orsini 等区分了扩散限制造成的隔离、适应造成的隔离和垄断化，并将这些过程对应到距离隔离和环境隔离的格局上 [104]。物种间的基因流跨度极大。Slatkin 在 1985 年的综述中将迁移、配子移动、灭绝与再定殖以及核外 DNA 的移动统归为基因流，确认其水平在物种间差异很大 [99]。Slatkin 和 Barton 比较了 FST、稀有等位基因和最大似然三种 Nm 或邻域大小的间接估计量，发现群体动态稳定时，FST 与稀有等位基因给出的估计相当接近 [100]。Rousset 则将回归推向个体水平，用于在最小尺度采样的连续群体中估计邻域大小；在一个 *Dipodomys spectabilis*（kangaroo rat）群体中，遗传估计与群体统计估计相差不到两倍 [102]。

### 14.2.6 主成分：几何与解读陷阱

主成分分析把基因型矩阵中的个体投射到捕获最大份额协方差的轴上 [105, 107]。Patterson、Price 和 Reich 补齐了这一方法的统计基础，并描述了一种相变：面对固定的大型数据集，低于某一阈值的分化基本检不出，稍高于该阈值则很容易检出 [105]。主成分与溯祖理论同样相通。McVean 推导出，对 SNP 数据而言，样本在主成分上的投影可直接由成对单倍体基因组之间的平均溯祖时间得到，主成分分析由此与迁移、隔离、混合和 FST 联系起来 [107]。Engelhardt 和 Stephens 则把混合模型和主成分分析放进同一个矩阵分解框架：两者都用两个较低秩矩阵的乘积近似基因型矩阵，差别只在于约束不同 [109]。

在距离隔离下，排在前面的主成分本就是地理位置的正弦函数，画在地图上很像一次迁移浪潮，实则未必发生过迁移（图 14.4） [34]。François 等模拟范围扩张与混合后发现，在很宽的条件下，第一主成分地图上的梯度垂直于扩张轴，并未顺着扩张轴延伸 [108]。采样与连锁也会扭曲投影。不均匀采样会改变个体在这些轴上的间距，连锁不平衡还会把某条轴拉向单个长单倍型区块，偏离全基因组祖先成分 [34, 110]。van Waaij 等提出，把主成分分析视作由顶部成分张成的模型，用观测基因型与预测基因型之间残差的协方差来检查拟合 [110]。Price 等用主成分校正关联研究中的群体分层，这套校正和把某条主成分读作历史迁移路线完全是两码事 [106]。

### 14.2.7 STRUCTURE、ADMIXTURE 与可识别性的限度

STRUCTURE 假定每个聚类内部都满足哈迪–温伯格平衡和连锁平衡，据此把个体分入 K 个聚类；混合模型允许每个个体从多个聚类抽取祖先成分 [30]。Falush、Stephens 和 Pritchard 把模型扩展到连锁位点和相关的等位基因频率，从而能推断更古老的混合及沿染色体的局部祖先成分 [111]。ADMIXTURE 用更快的分块松弛算法拟合同一个似然 [31]。这些模型都预设存在 K 个内部同质且样本里有代表的祖先群体。条形图本身不等于历史。Lawson、van Dorp 和 Falush 指出，距离隔离、幽灵混合、不平衡采样或 K 值选错，都能生成工整的 STRUCTURE 和 ADMIXTURE 条形图 [32]。Evanno、Regnaut 和 Goudet 发现，数据的估计对数概率常常恢复不了真实的 K，他们提出的临时统计量 ΔK 在测试情景下也只恢复出最顶层的层次 [112]。

采样和先验同样会改写分群结果。Kalinowski 发现，当 STRUCTURE 被迫把来自许多群体的个体塞进极少数聚类时，聚类常与层次历史背道而驰，样本量甚至能主导聚类 [114]。Puechmaille 和 Wang 都观察到不平衡采样会扭曲分配和对 K 的估计，Wang 还将许多失败追溯到默认的祖先先验，因为它默认各来源群体贡献均等 [28, 116]。数据有限时，Hubisz 等借助样本分组信息，检出了原始模型和主成分分析都抓不到的微弱结构 [113]。复现性也有隐忧：Gilbert 等重新运行已发表的 STRUCTURE 分析，在 30% 的案例中未能重现原报告的聚类数 [115]。后续工具从标记和速度两端推进：fineSTRUCTURE 改用单倍型片段取代非连锁标记，能恢复更细的结构 [117]；fastSTRUCTURE 和 sNMF 则大幅提速，用以估计同类祖先系数 [118, 119]。Garcia-Erill 和 Albrechtsen 提出用残差相关检验混合拟合：如果模型设错，历史相似的个体会有相关的残差 [120]。归根结底，拟合出的 Q 矩阵只是在既定假设下对数据的描述，不能直接当成业已识别的祖先群体 [32, 120]。

### 14.2.8 f 统计量、TreeMix 与 D 统计量

分化呈树状时，等位基因频率协方差沿着树枝分布。混合会添出树无法表示的新路径。Reich 等引入无需准确祖先群体即可估计祖先成分的方法，并用它们重建印度群体历史 [121]。Patterson 等在 ADMIXTOOLS 中发布了 f2、f3 和 f4 统计量：f3 和 f4 检验无混合的树能否解释协方差，f4 比率在指定系统发育下估计混合比例 [124]。负的 f3 或偏离零的 f4 足以反对简单树，但数值为零并不说明混合未发生 [124, 126]。Peter 把 f 统计量解释为系统发育上的枝长或路径，补上了溯祖推导，并指出亚结构会使检验复杂化 [126]。Lipson 综述了 f4 统计量和混合图能够支持什么、不能支持什么 [128]。MixMapper 先建立支架树，再由等位基因频率矩接入混合群体 [127]。TreeMix 则把群体分裂和混合图直接拟合到全基因组等位基因频率上；在 55 个人类群体以及 82 个犬品种和野生犬科动物中，二分树都无法完整描述数据 [125]。

D 统计量从位点模式切入。它在有序集合 (P1, P2, P3, O) 上比较不一致的位点模式 ABBA 和 BABA [122, 123]。Durand 等指出，D 对祖先群体大小不敏感，却假定祖先群体随机交配，一旦祖先存在亚分化，照样会产生酷似近期混合的 D 信号 [123]。第 12 章把 D 和相关的 fd 统计量当作物种间渐渗的检验，放到物种内部，它们问的是群体结构究竟呈树状还是网状 [123, 129]。Martin、Davey 和 Jiggins 发现，窗口化的 D 会在多样性低的地方被抬高，fd 才是扫描渐渗位点的更好统计量 [129]。树、条形图和主成分地图可以同时拟合同一批基因组，f 统计量和 D 追问的则是更直接的一点：等位基因频率协方差到底需不需要一条混合边。

## 14.3 支持证据

### 14.3.1 距离隔离普遍存在

Slatkin 早在海鸥和囊鼠的等位酶数据中检出了距离隔离 [7]。在 51 个东部领蜥群体中，研究者用成对 FST 对距离作图，以检验区域平衡并权衡基因流与漂变。结果与各区域的历史吻合 [12]。在佛罗里达丛鸦（*Aphelocoma coerulescens*）中，全基因组 SNP 和系谱数据在约 10 km 范围内测出了距离隔离，且雄性–雄性和雄性–雌性比较中的信号强于雌性–雌性比较，这与观察到的扩散性别差异一致，也被参数化溯祖模拟准确重现 [40]。

### 14.3.2 人类

欧洲人群的平均分化其实很低。但在 3,000 名用超过 50 万个位点分型的欧洲人中，遗传变异的前两个轴直接拼出一张欧洲地图 [13]。有效迁移曲面标出了相似性衰减快于预期的屏障位置，大象、人类和拟南芥都是现成例子 [14]。基于人群参考样本（POPRES）中 2,257 名欧洲人的 190 万个共享长基因组片段，相邻群体中的一对个体在过去 1,500 年里约共享 2–12 个遗传共同祖先，数量随地理距离呈指数下降 [39]。

### 14.3.3 植物

Sharbel 等在来自欧亚大陆的 142 个拟南芥材料中检出高度显著的距离隔离 [15]。在 1,135 个测序的拟南芥株系中，孑遗谱系的遗传距离在全分布区随地理距离上升，非孑遗谱系只在短距离内如此，且各区域的增长速率不同（图 14.1） [16]。细尺度研究也印证了二维理论。在植物群体里，亲缘关系随距离对数下降，斜率（Sp 统计量）可直接用于物种间比较 [17]。

### 14.3.4 植物生活史

在等位酶调查中，异交和木本物种的群体内多样性更高、群体间分化更低 [9]。经系统发育校正后，规律依然清晰。核基因结构主要关联交配系统，细胞器结构则关联种子扩散和分布范围 [10]。Loveless 和 Hamrick 早就指出，传粉和种子扩散的生态决定了植物的遗传结构 [18]。

### 14.3.5 模型中的转移平衡

在一个空间显式、以离散个体局部随机迁移构建的模型中，第三阶段可行的条件比早先模型宽得多 [19]。Wade 和 Goodnight 认为局部灭绝和再定殖很常见，亚群内的漂变把非加性方差转化为加性方差，提升了局部适应潜力 [11]。实验室阵列同样测出了响应。在赤拟谷盗 *Tribolium castaneum* 阵列中，研究者让高适合度亚群向低适合度亚群差异扩散以施加亚群间选择，平均适合度相对随机迁移对照显著提高，且每两代施加一次时响应最大 [49]。

## 14.4 反面证据与难点

### 14.4.1 FST 很少能给出 Nm

岛屿模型公式 FST ≈ 1/(4Nm + 1) 依赖许多不现实的假设，因此 FST 能很好地度量结构，却极少能准确给出迁入个体数 [20]。基因多样性较高时，即使群体间不共享等位基因，GST 及相关固定指数也会趋近于零 [37, 88]。单 SNP 估计方式、跨 SNP 合并方法和 SNP 筛选稍有差异，FST 估计值就能相差悬殊 [36]。换算迁移率由此失灵。低 FST 本身不代表群体可以自由共享祖先成分，低多样性位点上的高 FST 也不说明迁移稀少 [88, 91, 94]。如果不报告 HS 或等位基因频率谱，就跨位点、跨标记类型或跨物种比较 FST，等于把相对统计量当成了绝对距离 [92, 93]。

### 14.4.2 距离不是唯一原因

环境同样能隔开群体。遗传分化有时追随生态距离，与地理距离关系不大；偏 Mantel 检验处理不好这一点，BEDASSLE 等基于模型的方法才将两者分开 [21, 22]。模拟显示，偏 Mantel 检验在空间自相关下存在很强的偏差 [45]。对 70 项梯度研究的调查则发现，74.3% 存在显著的环境隔离（37.1% 仅存在环境隔离，37.1% 同时存在环境与距离隔离），仅存在距离隔离的只占 20.0% [47]。

### 14.4.3 平衡问题

自然群体常常远离平衡态。近期定殖留下的格局不同于平衡态的距离隔离 [7, 12]；拟南芥的非孑遗谱系正是近期扩散而来，只在短距离内显示距离隔离（图 14.1） [16]。连续空间模拟进一步显示，大多数常用汇总统计量都大幅偏离充分混合预期，当 Wright 邻域大小 < 100 且采用空间聚集采样时更甚；低扩散伴随聚集采样，还会让基于位点频率谱的推断得出更为动荡的群体历史 [43]。

### 14.4.4 转移平衡缺乏决定性证据

Coyne、Barton 和 Turelli 对转移平衡提出系统批评：第一、第二阶段固然可以发生，但在峰之间移动往往不需要漂变；非靠漂变才能固定的适应常被基因流屏障挡住扩散；把不同亚群的峰转移拼装成复杂适应十分困难；自然界里很少有观察用 Wright 的三阶段过程能比用其他机制解释得更好 [5]。这场争论此后延续多年，始终没有达成一致 [23, 24]。理论模型又给出了更省力的途径。轻微的环境波动比漂变更容易驱动确定性峰转移 [51]，大群体单靠混合选择，在单基因图距尺度上同时固定共同有利的突变，同样能逃离局部适合度峰 [54]。

### 14.4.5 主成分和聚类不是历史

正弦形的主成分本就是距离隔离的预期几何，地图上的颜色梯度当不了迁移浪潮的证据 [34, 108]。两个离散群体在第一轴上分开，距离隔离则在前两个主成分平面上画出一段弧（图 14.4）。STRUCTURE 和 ADMIXTURE 预设离散的祖先群体；即便前提落空，条形图照样能看起来整齐 [32, 109]。条形图整齐不代表假设成立。不均匀采样、被迫取较小的 K，以及假设来源贡献相等的默认祖先先验，都会改写推断出的聚类 [28, 114, 116]。残差检查往往能暴露失配：主成分分析或混合拟合一旦留下相关误差，就说明当前模型描述不了这些基因型 [110, 120]。

### 14.4.6 树是零模型，不是默认历史

f 统计量和 D 统计量检验等位基因频率协方差是否符合一棵树 [123, 124, 126]。它们识别不出基因流的地理路径，祖先亚分化也能模仿近期混合 [123]。窗口化的 D 不适合定位渐渗片段，因为它在多样性低的地方会被抬高 [129]。TreeMix 图则取决于纳入了哪些群体以及允许几条迁移边 [125]。零模型失败不等于完整历史。它只能作为网状进化或树被误设的证据，无法给出一部完整的群体史 [126, 128]。

## 14.5 地位与理由

### 14.5.1 地位标签及其理由

**距离隔离：已验证。转移平衡：有争议。** 分化随距离增长的预测在各大类群中反复得到验证，斜率也有精确解释 [8, 13, 16]。转移平衡的处境大不相同。模型显示它在某些条件下可行 [19]，但它比其他过程更能解释适应的经验证据很弱 [5]，争论至今未决 [11, 23, 24]。

### 14.5.2 什么结果会改变判断

如果扩散受限的平衡群体一再未表现出分化随距离增长，距离隔离的已验证地位就会被削弱。连续空间模拟也提示，大多数常用汇总统计量与充分混合预期相差甚远，当 Wright 邻域大小 < 100 且采样空间聚集时尤为明显 [43]。转移平衡的判断同样可能改变。自然界中一旦出现能排除更简单跨谷途径的案例，它就有望摆脱有争议的地位。不过，理论已提出不少替代机制和延迟因素：除非选择放松，否则等待补偿突变（第零阶段）需要数万至数十万代 [53]；瓶颈诱导的方差增加能驱动确定性峰转移，速度比单靠转移平衡更快 [50]；中间型接近中性时，大型无性群体也能快速跨越宽阔的低谷 [55]。

## 14.6 植物、作物与葡萄

### 14.6.1 野生植物

花粉和种子扩散叠加交配系统，共同决定了植物的群体结构 [10, 18]。拟南芥是现成的对照。这一自交物种在孑遗谱系中表现出很强的距离隔离，在末次冰期后扩散的谱系中则弱得多（图 14.1） [16]。

### 14.6.2 玉米

古代玉米与 *Zea mays* ssp. *mexicana* 之间混合比例的变化，是玉米单个位点多样性和农艺性状加性变异的关键组成部分 [25]。单靠离散群体或纯距离模型远远不够。

### 14.6.3 葡萄

Myles 等在 1,000 多份葡萄样品中找到了近东起源的支持证据，并检测到栽培向欧洲推进时来自当地野生葡萄的渐渗 [26]。Dong 等用 3,525 份材料推断，更新世的严酷气候经生境破碎化隔开了野生葡萄生态型，驯化大约同时发生在西亚和高加索 [27]。然而，204 个 *Vitis vinifera* 基因组却支持单一的西亚驯化，并伴随广泛的欧洲野生葡萄渐渗 [57]。品种层面受地理距离影响很小。结构主要由人的迁移以及优良品种间密集的亲子关系网络决定 [26]；同一基因型的克隆被种在许多地区，打断了地理与基因型的对应关系。28 粒考古葡萄种子中，有一粒测年约公元 1100 年，遗传上与‘Savagnin Blanc’匹配，作者将其作为 900 年不间断营养繁殖的证据 [58]。

### 14.6.4 无性繁殖的多年生植物

克隆由人传播，对同一品种取多个植株会夸大表观聚类。分析前必须去重 [26, 28]。更一般地，克隆植物的群体遗传学研究普遍面临重复采集相同遗传个体与克隆多样性指数不一致带来的偏差，研究者为此提出了经模拟和海草（*Posidonia oceanica* 和 *Cymodocea nodosa*）微卫星检验的标准化框架 [59]。

## 14.7 用公开数据检验

### 14.7.1 数据

检验需要带地理坐标的基因组。常用数据包括 1,135 个拟南芥株系 [16]、有采集地点的野生葡萄材料 [27] 和人类样本 [13]。

### 14.7.2 工具

度量分化可用 Weir 和 Cockerham 的 FST 估计量 [6]，也可用 Bhatia 等比较过的 Hudson 位点频率估计量 [36, 86]。分析空间格局可选 Mantel 检验和 Rousset 回归 [8]，也可用 EEMS [14]。复杂结构需要专用工具。同时处理连续和离散结构用 conStruct [29]，区分环境与距离用 BEDASSLE [21]。做主成分分析前须确认未把距离隔离读成迁移 [34, 107]，使用 STRUCTURE 或 ADMIXTURE 也要保持谨慎 [30, 31, 32]。如果要检验分化是否呈树状，则采用 f 统计量、TreeMix 或 D [123, 124, 125]。

### 14.7.3 分析

(1) 计算采样点之间的成对 FST/(1 − FST)，对距离或距离对数回归 [8]。(2) 报告 HS、等位基因频率谱和估计量，没有这些背景就不要跨标记类型比较原始 FST [36, 92, 94]。(3) 命名聚类前，先拟合同时含连续和离散结构的模型 [29]。(4) 检验环境与地理效应 [21]。(5) 把主成分对地理坐标作图，别只拿主成分彼此对画 [34]。(6) 如果拟合了聚类，检查残差相关，不要把条形图当成历史 [32, 120]。(7) 若问题是混合，画图前先用 f 统计量或 D 检验树零模型 [124, 126]。

本章的数值图由三个脚本生成。[`scripts/ch14_population_structure_figures.py`](../scripts/ch14_population_structure_figures.py) 计算踏脚石模型和岛屿模型的平衡 FST/(1 − FST)（图 14.2）。[`scripts/fig14_3_fst_heterozygosity_jost_d.py`](../scripts/fig14_3_fst_heterozygosity_jost_d.py) 绘制 GST 对 HS 以及对最常见等位基因频率的依赖（图 14.3）。[`scripts/fig14_4_pca_ibd_sinusoids.py`](../scripts/fig14_4_pca_ibd_sinusoids.py) 模拟距离隔离下的主成分（图 14.4）。

### 14.7.4 什么结果会推翻这一理论

在扩散有限且平衡的物种中，若遗传距离与地理距离毫无关系，距离隔离理论便会失效。转移平衡理论的检验标准更直白。它需要一个有记录的案例：某个适应必须先靠小亚群中的漂变固定，随后扩散到整个物种。

## 14.8 近年新发现（2015–2026）

### 14.8.1 结构化群体中的倒位和超基因

倒位能把局部分化锁进大片段区块。2006 年，Kirkpatrick 和 Barton 在理论模型中推导出，在交换基因或杂交的群体间，捕获局部适应等位基因的倒位靠抑制重组即可扩散，无需漂变或上位性；若同时捕获隐性有害突变，还能稳定在中间频率 [61]。近年综述整理了跨类群发现：倒位分布广泛，往往古老且片段较大，常与交配系统、社会组织、环境适应和生殖隔离等表型相关，多由平衡选择促进维持 [62]。倒位还会经由新突变、倒位排列内部重组及不同排列间的基因通量继续进化；维持其多态性的力量可以是分歧选择、平衡选择或两者共同作用，具体效应随倒位年龄和分布范围变化 [63]。

对三个物种（*Helianthus annuus*、*H. petiolaris* 和 *H. argophyllus*）共 1,506 份野生向日葵的重测序，识别出 37 个长 1–100 Mbp 的非重组单倍型区块，关联生态性状、土壤和气候，其中包括 *H. argophyllus* 中 77 天的开花时间差异 [67]。在鹿鼠（*Peromyscus maniculatus*）中，一个与尾长和毛色相关的 41 兆碱基倒位在森林生态型中频率达 90%，跨越生境过渡带下降，在草原生态型中缺失；即便基因流很高，研究仍提示分歧选择与该格局有关 [68]。在蝴蝶 *Heliconius numata* 中，拟态超等位基因起源于一次渐渗而来的染色体倒位，并以平衡多态性维持下来 [70]。在 *Solenopsis* 火蚁中，365 只单倍体雄蚁的系统发育显示，一个蚁群组织超基因变异在一个物种中进化产生，再经渐渗杂交多次扩散到其他物种 [69]。但倒位分化未必都源于适应。模拟发现，两种倒位排列各自私有的隐性有害突变能制造超显性和非适应性分化，同时压低同核型纯合体的适合度 [66]。

### 14.8.2 由古基因组读出的空间结构

古 DNA 补上了时间维度。史前现代人基因组现已记录下所有有人类居住的大洲上的群体转变，非洲、欧洲和大洋洲的农业扩张尤为突出，也记录了塑造当今表型多样性的选择作用 [75]。对 230 名古代欧亚西部人（公元前 6500 年至前 300 年）的全基因组扫描显示，安纳托利亚的新石器时代农耕者属于欧洲最早农耕者的来源群体，研究还在饮食、色素沉着、免疫和身高相关位点上检出了选择 [74]。随后，超过 1,600 份填充的古基因组勾勒出一条从黑海延伸至波罗的海的基因组边界，隔开彼此分化的中石器时代狩猎采集者；农耕在该边界以西的许多地区几乎彻底取代了狩猎采集者，边界以东则直到约 5,000 BP 时 Yamnaya 相关祖先成分在欧亚大陆西部扩散开来，才发生实质性的祖先成分转变 [83]。利用同一套超过 1,600 份填充古基因组及超过 400,000 份 UK Biobank 样本，祖先成分特异的多基因风险评分显示，北欧与南欧之间的身高差异源于草原祖先成分的差异，和选择无关 [84]。

对欧洲全新世古 DNA 的地统计学制图检出了新石器时代农耕者的双路扩张，向西的 Yamnaya 迁徙速度至少快两倍，并与阔叶林减少同步发生 [80]。亲缘结构同样随农业兴起改变。在跨越 45,000 年的 1,785 名古代人中，长度超过 4 厘摩的纯合片段显示，大多数群体里表亲或更近亲属的婚配比例很低，背景亲本亲缘关系在定居农业出现的同时或不久之后明显衰减 [81]。非参数方法现已能推断现代和古代人类基因组的统一谱系，用以约束亲缘关系并估计祖先的地理位置 [82]。

## 14.9 常见错误

- 直接把 FST 换算成每代迁入个体数 [20]。
- 不报告 HS 或等位基因频率谱，就比较位点或物种间的 FST [88, 94]。
- 问题是迁移或漂变时，把 Jost 的 D 或 G′ST 当作 FST 的替代 [93]。
- 数据反映的是距离隔离或漂变，却把 STRUCTURE 或 ADMIXTURE 的聚类当成真实群体 [29, 32]。
- 忽略不均匀采样对聚类数的影响 [28, 116]。
- 存在距离隔离时，仍用非空间的岛屿模型作为层次结构检验（见[附录 B](appendix-b-methods-distances-gene-flow-frequency-spectrum.zh.md)，B.4.2 节）或离群位点检验（B.4.5 节）的零模型 [33, 133]。
- 把主成分上的梯度解读为过去迁移的证据，忘了连续空间变异本身也会产生类似图案 [34, 108]。
- 把一条 TreeMix 边或非零的 D 读成完整历史，或把为零的 D 读成混合未曾发生 [123, 125, 126]。

## 14.10 未解决的问题

### 14.10.1 在空间上采样不均匀的物种中，如何把连续结构和离散结构分开？

当采样不均匀时，STRUCTURE 无法可靠恢复正确的群体结构 [28]，conStruct 则同时对连续和离散结构建模 [29]。低扩散下的聚集采样会改变常用汇总统计量，在踏脚石模型中把景观离散化也会引入假象，有时分辨率越高假象反而越重 [43]。现有工具仍有明显缺口。一篇综述专门梳理了空间群体遗传学统计工具箱中的这些短板 [44]。

### 14.10.2 分化中有多少来自环境而不是距离？

生态变异能独立于地理距离隔离群体 [22]。对 70 项梯度研究的调查发现，74.3% 存在显著的环境隔离，其中 37.1% 同时存在环境和距离效应，仅显示距离效应的为 20.0%；不过适应性和非适应性过程都能产生非随机基因流 [47]。方法本身也存在盲区。面对有偏基因流时，阻力距离法容易产生误导，不如基于溯祖的推断可靠 [46]。

### 14.10.3 自然界中是否存在完整的转移平衡过程？

双方至今各执一词。质疑者指出，自然界中很少有观察用 Wright 的三阶段过程能比用更简单的机制解释得更好 [5]；辩护者则强调集合群体结构以及漂变驱动的非加性方差转化 [11]。确定性模型显示第三阶段未必是薄弱环节 [48]，实验室 *Tribolium castaneum* 阵列也确实对施加的亚群间选择产生了响应 [49]，但微小的环境变化比漂变更容易驱动确定性峰转移 [51]。

### 14.10.4 在葡萄这类由人而不是扩散移动基因型的无性繁殖作物中，应如何为结构建模？

栽培葡萄的结构很难用常规扩散解释。它交织着人类迁移、优良品种间密集的亲子关系网络和野生葡萄渐渗 [26]；基因组研究推断出的既有西亚和高加索的双重驯化 [27]，也有单一的西亚驯化伴随广泛的欧洲野生葡萄渐渗 [57]。在用 20 个微卫星分型的 2,096 个品种中，聚类同时映射出人类用途、地理分布、亲缘家系和混合 [56]。重复采集同一遗传个体还会让克隆植物的群体遗传学研究产生偏差 [59]。

### 14.10.5 解释适应是否需要转移平衡？

空间显式模型算出了 Wright 过程可行的条件 [19]，确定性模型确认了第三阶段可行 [48]，实验室 *Tribolium castaneum* 阵列在亚群间选择下也获得了适合度提升 [49]，但自然适应究竟需不需要这一过程仍有争议 [5]。跨越适合度低谷不止漂变一条路。轻微的环境波动比漂变更容易促成确定性峰转移 [51]；瓶颈诱导的方差增加能产生更快的方差诱导峰转移 [50]；大群体中处于单基因图距上的共同有利突变，靠混合选择就能同时固定 [54]；中间型接近中性时，大型无性群体可以跨越宽阔的低谷 [55]。等待补偿突变本身也可能需要数万至数十万代 [53]。

### 14.10.6 波动环境对群体结构的塑造有多大？

群体参数在时空上都在变化。群体大小、迁移率、灭绝和再定殖无一恒定 [52]。理论推算显示，群体动态参数的波动通常会提高物种的 FST，其中空间上的群体动态变异对 FST 的影响远大于时间上的变异，这使得某些物种不适合采用迁移的间接遗传度量 [52]。这进一步放大了岛屿模型假设失效时 FST ≈ 1/(4Nm + 1) 的失灵 [20]。环境波动还能改变适合度函数，在无需漂变的情况下允许确定性峰转移 [51]；改变表型方差的瓶颈也能以确定性方式移动平均适合度峰 [50]。

### 14.10.7 如何由基因组可靠地估计扩散？

Rousset 的回归斜率估计的是密度与亲代扩散距离二阶矩的乘积 [8]。长片段共享提供了新思路。在 POPRES 欧洲人中，共享遗传祖先的数量随地理距离呈指数下降 [39]；东欧 POPRES 样本里，近几个世纪伴随加速增长的扩散（σ≈50–100 km/gen）正好能解释区段共享随距离的指数衰减 [41]。不同长度的共享区段能在模拟中追踪随时间变化的迁移和群体大小，也给出了 POPRES 群体约 3,000 年结构与增长的综合分析 [42]。以观察到的扩散曲线、密度和迁入率参数化的佛罗里达丛鸦溯祖模拟，准确重现了性别特异的距离隔离格局 [40]。但在连续地理模拟中，低扩散伴随聚集采样虽只有很小的平均系统偏差，却让基于位点频率谱的推断得出了更为动荡的历史 [43]。这些模拟表明，学界仍需要能显式建模连续、异质地理空间的方法 [46]。

## 图

![图 14.1](../figures/ch14/published/genomes2016_fig3.jpg)

**图 14.1.** 材料之间的遗传距离和地理距离。(A) 材料间成对遗传距离的三峰分布。(B) 欧亚大陆和北非孑遗（红色）与非孑遗（蓝色）材料的地理位置，相距至少 1 km 的几乎相同材料对用绿线相连。(C) 孑遗材料对的遗传距离。(D) 孑遗材料的遗传距离在全球尺度上随地理距离增加，非孑遗材料只在短距离内如此。(E) 在区域尺度上，非孑遗材料遗传距离随地理距离增长的速率在不同地区差别很大。原样转载自 Alonso-Blanco C, Andrade J, Becker C, et al. (1001 Genomes Consortium) (2016) 1,135 genomes reveal the global pattern of polymorphism in *Arabidopsis thaliana*. *Cell* 166:481-491, Figure 3. https://doi.org/10.1016/j.cell.2016.05.063。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 14.2](../figures/ch14/fig14_2_isolation_by_distance.png)

**图 14.2.** (a) 由精确的同源相同递推得到的平衡 FST/(1 − FST) 与亚群间距离的关系，模型为环上 2,000 个各含 50 个二倍体的亚群：向相邻亚群迁移的踏脚石模型，m = 0.1，突变率为 10⁻⁶ 或 5 × 10⁻⁴；以及 m 相同的岛屿模型。点线的斜率为 Rousset 的 1/(4Dσ²) = 0.05。突变率较高时，曲线在距离接近 σ/√(2u)（约 10 步）处弯曲。(b) 如何解读斜率。用 [`scripts/ch14_population_structure_figures.py`](../scripts/ch14_population_structure_figures.py) 生成；计算是确定性的。

![图 14.3](../figures/ch14/fig14_3_fst_heterozygosity_jost_d.png)

**图 14.3.** 即使分化已经完全，FST 仍随群体内多样性升高而下降。(a) 两个大小相等、不共享等位基因的群体，每个群体有 m 个频率相等的等位基因，因此 HS = 1 − 1/m。Nei 的 GST 从 m = 1 时的 1，降到 HS = 0.500 时的 0.333 和 HS = 0.938 时的 0.032，而 Jost 的 D 保持为 1。虚线是 Hedrick 对两个群体给出的最大 GST，(1 − HS)/(1 + HS)；私有等位基因序列落在该最大值上 [37, 85, 90]。(b) 双等位基因 GST 对较常见等位基因频率 M 的关系。灰线是两个群体在该 M 下可达到的最大 GST。p = 0.50 的相同群体 GST = 0。频率为 0.90 和 0.10 的群体 GST = 0.640。频率为 0.95 和 0.55 的群体 M = 0.75，GST = 0.213。频率为 0.99 和 0.81 的群体 M = 0.90，GST = 0.090，低于 M = 0.90 时的最大值 0.111 [94]。用 [`scripts/fig14_3_fst_heterozygosity_jost_d.py`](../scripts/fig14_3_fst_heterozygosity_jost_d.py) 生成；计算是确定性的。

![图 14.4](../figures/ch14/fig14_4_pca_ibd_sinusoids.png)

**图 14.4.** 距离隔离下的主成分。(a) 在 240 个单倍体基因组和 800 个位点的示意性一维样本中，PC1 和 PC2 是位置的波形函数。PC1 解释方差的 0.0305，PC2 解释 0.0260。(b) 同样这些个体在 PC1 和 PC2 平面上形成一段弧，并按位置着色：左三分之一、中三分之一和右三分之一。(c) 当 70% 的样本取自左三分之一时，波形仍然存在，但点的间距改变。(d) 两个离散群体在 PC1 上分成两团云。模拟使用种子 20261126，并不是对已发表基因型矩阵的拟合。几何格局遵循 Novembre 和 Stephens（2008） [34]。用 [`scripts/fig14_4_pca_ibd_sinusoids.py`](../scripts/fig14_4_pca_ibd_sinusoids.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源。每条图注都写明了出处和许可。

![图 14.6](../figures/external/gone2_2025_fig2_demographic_inference.png)

**图 14.6.** GONE2 在模拟情景下对历史有效群体大小的估计，显示群体结构、低测序深度和基因分型错误会扭曲基于连锁不平衡的群体历史推断。 原样转载自 Santiago E, Köpke C, Caballero A (2025) Accounting for population structure and data quality in demographic inference with linkage disequilibrium methods. *Nature Communications* 16:6054, Fig. 2. https://doi.org/10.1038/s41467-025-61378-w。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Wright S (1931) Evolution in Mendelian populations. *Genetics* 16:97-159. https://doi.org/10.1093/genetics/16.2.97
2. Wright S (1943) Isolation by distance. *Genetics* 28:114-138. https://doi.org/10.1093/genetics/28.2.114
3. Wright S (1949) The genetical structure of populations. *Annals of Eugenics* 15:323-354. https://doi.org/10.1111/j.1469-1809.1949.tb02451.x
4. Kimura M, Weiss GH (1964) The stepping stone model of population structure and the decrease of genetic correlation with distance. *Genetics* 49:561-576. https://doi.org/10.1093/genetics/49.4.561
5. Coyne JA, Barton NH, Turelli M (1997) Perspective: a critique of Sewall Wright’s shifting balance theory of evolution. *Evolution* 51:643-671. https://doi.org/10.1111/j.1558-5646.1997.tb03650.x
6. Weir BS, Cockerham CC (1984) Estimating F-statistics for the analysis of population structure. *Evolution* 38:1358-1370. https://doi.org/10.1111/j.1558-5646.1984.tb05657.x
7. Slatkin M (1993) Isolation by distance in equilibrium and non-equilibrium populations. *Evolution* 47:264-279. https://doi.org/10.1111/j.1558-5646.1993.tb01215.x
8. Rousset F (1997) Genetic differentiation and estimation of gene flow from F-statistics under isolation by distance. *Genetics* 145:1219-1228. https://doi.org/10.1093/genetics/145.4.1219
9. Hamrick JL, Godt MJW (1996) Effects of life history traits on genetic diversity in plant species. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 351:1291-1298. https://doi.org/10.1098/rstb.1996.0112
10. Duminil J, Fineschi S, Hampe A, et al. (2007) Can Population Genetic Structure Be Predicted from Life‐History Traits? *The American Naturalist* 169:662-672. https://doi.org/10.1086/513490
11. Wade MJ, Goodnight CJ (1998) Perspective: the theories of Fisher and Wright in the context of metapopulations: when nature does many small experiments. *Evolution* 52:1537-1553. https://doi.org/10.1111/j.1558-5646.1998.tb02235.x
12. Hutchison DW, Templeton AR (1999) Correlation of pairwise genetic and geographic distance measures: inferring the relative influences of gene flow and drift on the distribution of genetic variability. *Evolution* 53:1898-1914. https://doi.org/10.1111/j.1558-5646.1999.tb04571.x
13. Novembre J, Johnson T, Bryc K, et al. (2008) Genes mirror geography within Europe. *Nature* 456:98-101. https://doi.org/10.1038/nature07331
14. Petkova D, Novembre J, Stephens M (2016) Visualizing spatial population structure with estimated effective migration surfaces. *Nature Genetics* 48:94-100. https://doi.org/10.1038/ng.3464
15. Sharbel TF, Haubold B, Mitchell‐Olds T (2000) Genetic isolation by distance in Arabidopsis thaliana: biogeography and postglacial colonization of Europe. *Molecular Ecology* 9:2109-2118. https://doi.org/10.1046/j.1365-294X.2000.01122.x
16. Alonso-Blanco C, Andrade J, Becker C, et al. (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063
17. Vekemans X, Hardy OJ (2004) New insights from fine‐scale spatial genetic structure analyses in plant populations. *Molecular Ecology* 13:921-935. https://doi.org/10.1046/j.1365-294X.2004.02076.x
18. Loveless MD, Hamrick JL (1984) Ecological Determinants of Genetic Structure in Plant Populations. *Annual Review of Ecology and Systematics* 15:65-95. https://doi.org/10.1146/annurev.es.15.110184.000433
19. Peck SL, Ellner SP, Gould F (1998) A spatially explicit stochastic model demonstrates the feasibility of Wright’s shifting balance theory. *Evolution* 52:1834-1839. https://doi.org/10.1111/j.1558-5646.1998.tb02260.x
20. Whitlock MC, McCauley DE (1999) Indirect measures of gene flow and migration: FST≠1/(4Nm+1). *Heredity* 82:117-125. https://doi.org/10.1038/sj.hdy.6884960
21. Bradburd GS, Ralph PL, Coop GM (2013) Disentangling the effects of geographic and ecological isolation on genetic differentiation. *Evolution* 67:3258-3273. https://doi.org/10.1111/evo.12193
22. Wang IJ, Bradburd GS (2014) Isolation by environment. *Molecular Ecology* 23:5649-5662. https://doi.org/10.1111/mec.12938
23. Coyne JA, Barton NH, Turelli M (2000) Is Wright’s shifting balance process important in evolution? *Evolution* 54:306-317. https://doi.org/10.1111/j.0014-3820.2000.tb00033.x
24. Goodnight CJ, Wade MJ (2000) The ongoing synthesis: a reply to Coyne, Barton, and Turelli. *Evolution* 54:317-324. https://doi.org/10.1111/j.0014-3820.2000.tb00034.x
25. Yang N, Wang Y, Liu X, et al. (2023) Two teosintes made modern maize. *Science* 382:eadg8940. https://doi.org/10.1126/science.adg8940
26. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
27. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
28. Puechmaille SJ (2016) The program structure does not reliably recover the correct population structure when sampling is uneven: subsampling and new estimators alleviate the problem. *Molecular Ecology Resources* 16:608-627. https://doi.org/10.1111/1755-0998.12512
29. Bradburd GS, Coop GM, Ralph PL (2018) Inferring Continuous and Discrete Population Genetic Structure Across Space. *Genetics* 210:33-52. https://doi.org/10.1534/genetics.118.301333
30. Pritchard JK, Stephens M, Donnelly P (2000) Inference of Population Structure Using Multilocus Genotype Data. *Genetics* 155:945-959. https://doi.org/10.1093/genetics/155.2.945
31. Alexander DH, Novembre J, Lange K (2009) Fast model-based estimation of ancestry in unrelated individuals. *Genome Research* 19:1655-1664. https://doi.org/10.1101/gr.094052.109
32. Lawson DJ, van Dorp L, Falush D (2018) A tutorial on how not to over-interpret STRUCTURE and ADMIXTURE bar plots. *Nature Communications* 9:3258. https://doi.org/10.1038/s41467-018-05257-7
33. Meirmans PG (2012) The trouble with isolation by distance. *Molecular Ecology* 21:2839-2846. https://doi.org/10.1111/j.1365-294X.2012.05578.x
34. Novembre J, Stephens M (2008) Interpreting principal component analyses of spatial population genetic variation. *Nature Genetics* 40:646-649. https://doi.org/10.1038/ng.139
[35] Slatkin M (1987) Gene Flow and the Geographic Structure of Natural Populations. *Science* 236:787-792. https://doi.org/10.1126/science.3576198
[36] Bhatia G, Patterson N, Sankararaman S, et al. (2013) Estimating and interpreting F ST : The impact of rare variants. *Genome Research* 23:1514-1521. https://doi.org/10.1101/gr.154831.113
[37] Jost L (2008) G ST and its relatives do not measure differentiation. *Molecular Ecology* 17:4015-4026. https://doi.org/10.1111/j.1365-294x.2008.03887.x
[38] Barton NH, Depaulis F, Etheridge AM (2002) Neutral Evolution in Spatially Continuous Populations. *Theoretical Population Biology* 61:31-48. https://doi.org/10.1006/tpbi.2001.1557
[39] Ralph P, Coop G (2013) The Geography of Recent Genetic Ancestry across Europe. *PLoS Biology* 11:e1001555. https://doi.org/10.1371/journal.pbio.1001555
[40] Aguillon SM, Fitzpatrick JW, Bowman R, et al. (2017) Deconstructing isolation-by-distance: The genomic consequences of limited dispersal. *PLOS Genetics* 13:e1006911. https://doi.org/10.1371/journal.pgen.1006911
[41] Ringbauer H, Coop G, Barton NH (2017) Inferring Recent Demography from Isolation by Distance of Long Shared Sequence Blocks. *Genetics* 205:1335-1351. https://doi.org/10.1534/genetics.116.196220
[42] Al-Asadi H, Petkova D, Stephens M, et al. (2019) Estimating recent migration and population-size surfaces. *PLOS Genetics* 15:e1007908. https://doi.org/10.1371/journal.pgen.1007908
[43] Battey CJ, Ralph PL, Kern AD (2020) Space is the Place: Effects of Continuous Spatial Structure on Analysis of Population Genetic Data. *Genetics* 215:193-214. https://doi.org/10.1534/genetics.120.303143
[44] Bradburd GS, Ralph PL (2019) Spatial Population Genetics: It's About Time. *Annual Review of Ecology, Evolution, and Systematics* 50:427-449. https://doi.org/10.1146/annurev-ecolsys-110316-022659
[45] Guillot G, Rousset F (2013) Dismantling the Mantel tests. *Methods in Ecology and Evolution* 4:336-344. https://doi.org/10.1111/2041-210x.12018
[46] Lundgren E, Ralph PL (2019) Are populations like a circuit? Comparing isolation by resistance to a new coalescent‐based method. *Molecular Ecology Resources* 19:1388-1406. https://doi.org/10.1111/1755-0998.13035
[47] Sexton JP, Hangartner SB, Hoffmann AA (2014) GENETIC ISOLATION BY ENVIRONMENT OR DISTANCE: WHICH PATTERN OF GENE FLOW IS MOST COMMON? *Evolution* 68:1-15. https://doi.org/10.1111/evo.12258
[48] Crow JF, Engels WR, Denniston C (1990) PHASE THREE OF WRIGHT'S SHIFTING-BALANCE THEORY. *Evolution* 44:233-247. https://doi.org/10.1111/j.1558-5646.1990.tb05194.x
[49] Wade MJ, Goodnight CJ (1991) Wright's Shifting Balance Theory: An Experimental Study. *Science* 253:1015-1018. https://doi.org/10.1126/science.1887214
[50] Whitlock MC (1995) VARIANCE-INDUCED PEAK SHIFTS. *Evolution* 49:252-259. https://doi.org/10.1111/j.1558-5646.1995.tb02237.x
[51] Whitlock MC (1997) FOUNDER EFFECTS AND PEAK SHIFTS WITHOUT GENETIC DRIFT: ADAPTIVE PEAK SHIFTS OCCUR EASILY WHEN ENVIRONMENTS FLUCTUATE SLIGHTLY. *Evolution* 51:1044-1048. https://doi.org/10.1111/j.1558-5646.1997.tb03951.x
[52] Whitlock MC (1992) TEMPORAL FLUCTUATIONS IN DEMOGRAPHIC PARAMETERS AND THE GENETIC VARIANCE AMONG POPULATIONS. *Evolution* 46:608-615. https://doi.org/10.1111/j.1558-5646.1992.tb02069.x
[53] Phillips PC (1996) Waiting for a compensatory mutation: phase zero of the shifting-balance process. *Genetical Research* 67:271-283. https://doi.org/10.1017/s0016672300033759
[54] Weinreich DM, Chao L (2005) RAPID EVOLUTIONARY ESCAPE BY LARGE POPULATIONS FROM LOCAL FITNESS PEAKS IS LIKELY IN NATURE. *Evolution* 59:1175-1182. https://doi.org/10.1111/j.0014-3820.2005.tb01769.x
[55] Weissman DB, Desai MM, Fisher DS, et al. (2009) The rate at which asexual populations cross fitness valleys. *Theoretical Population Biology* 75:286-300. https://doi.org/10.1016/j.tpb.2009.02.006
[56] Bacilieri R, Lacombe T, Le Cunff L, et al. (2013) Genetic structure in cultivated grapevines is linked to geography and human selection. *BMC Plant Biology* 13:25. https://doi.org/10.1186/1471-2229-13-25
[57] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-27487-y
[58] Ramos-Madrigal J, Runge AKW, Bouby L, et al. (2019) Palaeogenomic insights into the origins of French grapevine diversity. *Nature Plants* 5:595-603. https://doi.org/10.1038/s41477-019-0437-5
[59] Arnaud‐haond S, Duarte CM, Alberto F, et al. (2007) Standardizing methods to address clonality in population studies. *Molecular Ecology* 16:5115-5139. https://doi.org/10.1111/j.1365-294x.2007.03535.x
[61] Kirkpatrick M, Barton N (2006) Chromosome Inversions, Local Adaptation and Speciation. *Genetics* 173:419-434. https://doi.org/10.1534/genetics.105.047985
[62] Wellenreuther M, Bernatchez L (2018) Eco-Evolutionary Genomics of Chromosomal Inversions. *Trends in Ecology & Evolution* 33:427-440. https://doi.org/10.1016/j.tree.2018.04.002
[63] Faria R, Johannesson K, Butlin RK, et al. (2019) Evolving Inversions. *Trends in Ecology & Evolution* 34:239-248. https://doi.org/10.1016/j.tree.2018.12.005
[66] Berdan EL, Blanckaert A, Butlin RK, et al. (2021) Deleterious mutation accumulation and the long-term fate of chromosomal inversions. *PLOS Genetics* 17:e1009411. https://doi.org/10.1371/journal.pgen.1009411
[67] Todesco M, Owens GL, Bercovich N, et al. (2020) Massive haplotypes underlie ecotypic differentiation in sunflowers. *Nature* 584:602-607. https://doi.org/10.1038/s41586-020-2467-6
[68] Hager ER, Harringmeyer OS, Wooldridge TB, et al. (2022) A chromosomal inversion contributes to divergence in multiple traits between deer mouse ecotypes. *Science* 377:399-405. https://doi.org/10.1126/science.abg0718
[69] Stolle E, Pracana R, López-Osorio F, et al. (2022) Recurring adaptive introgression of a supergene variant that determines social organization. *Nature Communications* 13. https://doi.org/10.1038/s41467-022-28806-7
[70] Jay P, Whibley A, Frézal L, et al. (2018) Supergene Evolution Triggered by the Introgression of a Chromosomal Inversion. *Current Biology* 28:1839-1845.e3. https://doi.org/10.1016/j.cub.2018.04.072
[74] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[75] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[80] Racimo F, Woodbridge J, Fyfe RM, et al. (2020) The spatiotemporal spread of human migrations during the European Holocene. *Proceedings of the National Academy of Sciences* 117:8989-9000. https://doi.org/10.1073/pnas.1920051117
[81] Ringbauer H, Novembre J, Steinrücken M (2021) Parental relatedness through time revealed by runs of homozygosity in ancient DNA. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-25289-w
[82] Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375. https://doi.org/10.1126/science.abi8264
[83] Allentoft ME, Sikora M, Refoyo-Martínez A, et al. (2024) Population genomics of post-glacial western Eurasia. *Nature* 625:301-311. https://doi.org/10.1038/s41586-023-06865-0
[84] Irving-Pease EK, Refoyo-Martínez A, Barrie W, et al. (2024) The selection landscape and genetic legacy of ancient Eurasians. *Nature* 625:312-320. https://doi.org/10.1038/s41586-023-06705-1
[85] Nei M (1973) Analysis of gene diversity in subdivided populations. *Proceedings of the National Academy of Sciences* 70:3321-3323. https://doi.org/10.1073/pnas.70.12.3321
[86] Hudson RR, Slatkin M, Maddison WP (1992) Estimation of levels of gene flow from DNA sequence data. *Genetics* 132:583-589. https://doi.org/10.1093/genetics/132.2.583
[87] Slatkin M (1991) Inbreeding coefficients and coalescence times. *Genetical Research* 58:167-175. https://doi.org/10.1017/S0016672300029827
[88] Charlesworth B (1998) Measures of divergence between populations and the effect of forces that reduce variability. *Molecular Biology and Evolution* 15:538-543. https://doi.org/10.1093/oxfordjournals.molbev.a025953
[89] Hedrick PW (1999) Perspective: highly variable loci and their interpretation in evolution and conservation. *Evolution* 53:313-318. https://doi.org/10.1111/j.1558-5646.1999.tb03767.x
[90] Hedrick PW (2005) A standardized genetic differentiation measure. *Evolution* 59:1633-1638. https://doi.org/10.1111/j.0014-3820.2005.tb01814.x
[91] Holsinger KE, Weir BS (2009) Genetics in geographically structured populations: defining, estimating and interpreting FST. *Nature Reviews Genetics* 10:639-650. https://doi.org/10.1038/nrg2611
[92] Meirmans PG, Hedrick PW (2011) Assessing population structure: FST and related measures. *Molecular Ecology Resources* 11:5-18. https://doi.org/10.1111/j.1755-0998.2010.02927.x
[93] Whitlock MC (2011) G′ST and D do not replace FST. *Molecular Ecology* 20:1083-1091. https://doi.org/10.1111/j.1365-294X.2010.04996.x
[94] Jakobsson M, Edge MD, Rosenberg NA (2013) The relationship between FST and the frequency of the most frequent allele. *Genetics* 193:515-528. https://doi.org/10.1534/genetics.112.144758
[95] Alcala N, Rosenberg NA (2019) GST′, Jost’s D, and FST are similarly constrained by allele frequencies: a mathematical, simulation, and empirical study. *Molecular Ecology* 28:1624-1636. https://doi.org/10.1111/mec.15000
[96] Weir BS, Hill WG (2002) Estimating F-statistics. *Annual Review of Genetics* 36:721-750. https://doi.org/10.1146/annurev.genet.36.050802.093940
[97] Weir BS, Goudet J (2017) A unified characterization of population structure and relatedness. *Genetics* 206:2085-2103. https://doi.org/10.1534/genetics.116.198424
[98] Cockerham CC (1973) Analyses of gene frequencies. *Genetics* 74:679-700. https://doi.org/10.1093/genetics/74.4.679
[99] Slatkin M (1985) Gene flow in natural populations. *Annual Review of Ecology and Systematics* 16:393-430. https://doi.org/10.1146/annurev.es.16.110185.002141
[100] Slatkin M, Barton NH (1989) A comparison of three indirect methods for estimating average levels of gene flow. *Evolution* 43:1349-1368. https://doi.org/10.1111/j.1558-5646.1989.tb02587.x
[101] Barton NH, Wilson I (1995) Genealogies and geography. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 349:49-59. https://doi.org/10.1098/rstb.1995.0090
[102] Rousset F (2000) Genetic differentiation between individuals. *Journal of Evolutionary Biology* 13:58-62. https://doi.org/10.1046/j.1420-9101.2000.00137.x
[103] Shafer ABA, Wolf JBW (2013) Widespread evidence for incipient ecological speciation: a meta-analysis of isolation-by-ecology. *Ecology Letters* 16:940-950. https://doi.org/10.1111/ele.12120
[104] Orsini L, Vanoverbeke J, Swillen I, et al. (2013) Drivers of population genetic differentiation in the wild: isolation by dispersal limitation, isolation by adaptation and isolation by colonization. *Molecular Ecology* 22:5983-5999. https://doi.org/10.1111/mec.12561
[105] Patterson N, Price AL, Reich D (2006) Population structure and eigenanalysis. *PLoS Genetics* 2:e190. https://doi.org/10.1371/journal.pgen.0020190
[106] Price AL, Patterson NJ, Plenge RM, et al. (2006) Principal components analysis corrects for stratification in genome-wide association studies. *Nature Genetics* 38:904-909. https://doi.org/10.1038/ng1847
[107] McVean G (2009) A genealogical interpretation of principal components analysis. *PLoS Genetics* 5:e1000686. https://doi.org/10.1371/journal.pgen.1000686
[108] François O, Currat M, Ray N, et al. (2010) Principal component analysis under population genetic models of range expansion and admixture. *Molecular Biology and Evolution* 27:1257-1268. https://doi.org/10.1093/molbev/msq010
[109] Engelhardt BE, Stephens M (2010) Analysis of population structure: a unifying framework and novel methods based on sparse factor analysis. *PLoS Genetics* 6:e1001117. https://doi.org/10.1371/journal.pgen.1001117
[110] van Waaij J, Li S, Garcia-Erill G, et al. (2023) Evaluation of population structure inferred by principal component analysis or the admixture model. *Genetics* 225:iyad157. https://doi.org/10.1093/genetics/iyad157
[111] Falush D, Stephens M, Pritchard JK (2003) Inference of population structure using multilocus genotype data: linked loci and correlated allele frequencies. *Genetics* 164:1567-1587. https://doi.org/10.1093/genetics/164.4.1567
[112] Evanno G, Regnaut S, Goudet J (2005) Detecting the number of clusters of individuals using the software STRUCTURE: a simulation study. *Molecular Ecology* 14:2611-2620. https://doi.org/10.1111/j.1365-294X.2005.02553.x
[113] Hubisz MJ, Falush D, Stephens M, et al. (2009) Inferring weak population structure with the assistance of sample group information. *Molecular Ecology Resources* 9:1322-1332. https://doi.org/10.1111/j.1755-0998.2009.02591.x
[114] Kalinowski ST (2011) The computer program STRUCTURE does not reliably identify the main genetic clusters within species: simulations and implications for human population structure. *Heredity* 106:625-632. https://doi.org/10.1038/hdy.2010.95
[115] Gilbert KJ, Andrew RL, Bock DG, et al. (2012) Recommendations for utilizing and reporting population genetic analyses: the reproducibility of genetic clustering using the program STRUCTURE. *Molecular Ecology* 21:4925-4930. https://doi.org/10.1111/j.1365-294X.2012.05754.x
[116] Wang J (2017) The computer program STRUCTURE for assigning individuals to populations: easy to use but easier to misuse. *Molecular Ecology Resources* 17:981-990. https://doi.org/10.1111/1755-0998.12650
[117] Lawson DJ, Hellenthal G, Myers S, et al. (2012) Inference of population structure using dense haplotype data. *PLoS Genetics* 8:e1002453. https://doi.org/10.1371/journal.pgen.1002453
[118] Raj A, Stephens M, Pritchard JK (2014) fastSTRUCTURE: variational inference of population structure in large SNP data sets. *Genetics* 197:573-589. https://doi.org/10.1534/genetics.114.164350
[119] Frichot E, Mathieu F, Trouillon T, et al. (2014) Fast and efficient estimation of individual ancestry coefficients. *Genetics* 196:973-983. https://doi.org/10.1534/genetics.113.160572
[120] Garcia-Erill G, Albrechtsen A (2020) Evaluation of model fit of inferred admixture proportions. *Molecular Ecology Resources* 20:936-949. https://doi.org/10.1111/1755-0998.13171
[121] Reich D, Thangaraj K, Patterson N, et al. (2009) Reconstructing Indian population history. *Nature* 461:489-494. https://doi.org/10.1038/nature08365
[122] Green RE, Krause J, Briggs AW, et al. (2010) A draft sequence of the Neandertal genome. *Science* 328:710-722. https://doi.org/10.1126/science.1188021
[123] Durand EY, Patterson N, Reich D, et al. (2011) Testing for ancient admixture between closely related populations. *Molecular Biology and Evolution* 28:2239-2252. https://doi.org/10.1093/molbev/msr048
[124] Patterson N, Moorjani P, Luo Y, et al. (2012) Ancient admixture in human history. *Genetics* 192:1065-1093. https://doi.org/10.1534/genetics.112.145037
[125] Pickrell JK, Pritchard JK (2012) Inference of population splits and mixtures from genome-wide allele frequency data. *PLoS Genetics* 8:e1002967. https://doi.org/10.1371/journal.pgen.1002967
[126] Peter BM (2016) Admixture, population structure, and F-statistics. *Genetics* 202:1485-1501. https://doi.org/10.1534/genetics.115.183913
[127] Lipson M, Loh PR, Levin A, et al. (2013) Efficient moment-based inference of admixture parameters and sources of gene flow. *Molecular Biology and Evolution* 30:1788-1802. https://doi.org/10.1093/molbev/mst099
[128] Lipson M (2020) Applying f4-statistics and admixture graphs: theory and examples. *Molecular Ecology Resources* 20:1658-1667. https://doi.org/10.1111/1755-0998.13230
[129] Martin SH, Davey JW, Jiggins CD (2015) Evaluating the use of ABBA–BABA statistics to locate introgressed loci. *Molecular Biology and Evolution* 32:244-257. https://doi.org/10.1093/molbev/msu269
[130] Ryman N, Leimar O (2009) GST is still a useful measure of genetic differentiation — a comment on Jost’s D. *Molecular Ecology* 18:2084-2087. https://doi.org/10.1111/j.1365-294X.2009.04187.x
[131] Verity R, Nichols RA (2014) What is genetic differentiation, and how should we measure it—GST, D, neither or both? *Molecular Ecology* 23:4216-4225. https://doi.org/10.1111/mec.12856
[132] Wright S (1946) Isolation by distance under diverse systems of mating. *Genetics* 31:39-59. https://doi.org/10.1093/genetics/31.1.39
[133] Lotterhos KE, Whitlock MC (2014) Evaluation of demographic history and neutral parameterization on the performance of FST outlier tests. *Molecular Ecology* 23:2178-2192. https://doi.org/10.1111/mec.12725
