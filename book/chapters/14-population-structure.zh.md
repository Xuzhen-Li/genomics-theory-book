# 第 14 章 群体结构：距离隔离与转移平衡

**地位：距离隔离已验证；转移平衡有争议。** 遗传分化随地理距离增大的现象在植物、动物和人类中都有发现；在有扩散直接估计的地方，Rousset 用 FST/(1 − FST) 对距离回归的方法比早先的间接方法与之更吻合。Wright 的转移平衡理论认为，小亚群中的漂变和亚群间的选择能使物种从一个适应峰移到更高的峰；它在模型中可行，但很少有观察能用它比用更简单的过程解释得更好，而且它的第三阶段面临很强的理论障碍。

本仓库相关条目：[isolation-by-distance](../../theories/isolation-by-distance/THEORY.md)、[stepping-stone-model](../../theories/stepping-stone-model/THEORY.md)、[island-model](../../theories/island-model/THEORY.md)、[rousset-ibd-from-pairwise-fst](../../theories/rousset-ibd-from-pairwise-fst/THEORY.md)、[weir-cockerham-fst](../../theories/weir-cockerham-fst/THEORY.md)、[whitlock-fluctuating-fst](../../theories/whitlock-fluctuating-fst/THEORY.md)、[shifting-balance](../../theories/shifting-balance/THEORY.md)、[metapopulation](../../theories/metapopulation/THEORY.md)、[wade-mccauley-extinction-recolonization](../../theories/wade-mccauley-extinction-recolonization/THEORY.md)、[slatkin-ibd-from-pairwise-m](../../theories/slatkin-ibd-from-pairwise-m/THEORY.md)。

## 14.1 内容与历史

### 14.1.1 理论的陈述

在《距离隔离》（1943）中，Sewall Wright 使用最简单的结构模型，即岛屿模型：每个亚群内部随机交配，只有一部分迁入者随机来自整个物种；他把它与配偶来自附近、局部分化随距离增大的连续群体相对照 [2]。他认为这类局部差异很重要，因为它们为亚群间的选择提供了基础，“比随机交配下唯一可能发生的混合选择（mass selection），更有效地推动整个物种的适应进步” [2]。当交配是局部的而非在整个分布区内进行时，遗传分化会随空间分隔而累积，而不是在整个物种内保持均匀。转移平衡理论有三个阶段：(I) 小亚群中的漂变使它越过适合度较低的低谷，(II) 选择把它带到新的更高的峰，(III) 该亚群通过迁移输出新的基因组合，整个物种移到更高的峰 [5]。距离隔离描述受限扩散如何塑造空间分化，而转移平衡理论把群体划分为小亚群视为跨越多个适合度峰实现适应性改变的途径。Rousset 推导了一维模型中的 F 统计量和二维模型中的溯祖时间，提出对线状生境用成对 FST/(1 − FST) 对距离回归，对二维生境则对距离的对数回归；斜率估计的是群体密度与亲代扩散距离二阶矩的乘积（图 14.2） [8]。将群体密度记作 D、亲代扩散距离的二阶矩记作 σ²，这一回归把 FST/(1 − FST) 直接与局部群体统计特征和扩散联系起来 [8]。

### 14.1.2 历史与关键论文

Sewall Wright 在《孟德尔群体中的进化》（1931）中阐述了他对分成亚群的物种如何进化的看法 [1]。他在《群体的遗传结构》中提出的 F 统计量，提供了在多个层次上度量结构的方法 [3]。Kimura 和 Weiss 将踏脚石模型形式化，在该模型中群体只与相邻群体交换迁入者，并表明了群体间遗传相关如何随距离下降 [4]。结构的现代估计始于 Weir 和 Cockerham 的 F 统计量估计量 [6]。1987 年，Slatkin 将地理变异综述为突变、漂变和局部选择与基因流两者之间的平衡，并将对正在发生的移动的直接监测与基于空间基因频率分布的间接推断进行了对比 [35]。Slatkin 表明，岛屿模型所隐含的基因流 M̂ = (1/FST − 1)/4，在平衡和非平衡群体中都随地理距离规则地下降，在突变率较小时几乎与突变率无关 [7]。2008 年，Jost 表明，当基因多样性较高时，固定指数 GST 及其相关指标必然趋近于零，即使亚群之间不共享任何等位基因也是如此，而且它们与分化并非单调关系 [37]。2013 年，Bhatia 等表明，在基因分型芯片数据与测序数据之间，已发表的成对 HapMap 群体 FST 估计值发生变化（在某些情况下超过两倍），很大程度上是由不同的估计方法造成的 [36]。

### 14.1.3 F 统计量、估计量以及 FST 并不度量什么

Wright 的 F 统计量描述三个层次上基因的相关 [3, 91]。FIS 是个体内基因相对于其所在亚群的相关，FST 是亚群内基因相对于总体的相关，FIT 把两者合在一起：(1 − FIT) = (1 − FIS)(1 − FST)。Nei 把基因多样性分成亚群内平均多样性 HS 和总多样性 HT，并定义 GST = (HT − HS)/HT；在通常的杂合度定义下，对两个等位基因它等于 FST [85]。Cockerham 把同样的量写成组内相关，并且只能相对于样本中亲缘关系最远的基因来估计 [98]。Weir 和 Cockerham 随后给出 FST、FIT 和 FIS 的矩估计量，计入样本量、群体数和多个等位基因 [6]。Weir 和 Hill 后来允许群体特异的共祖先系数和群体间共祖先系数，但仍相对于群体对之间的平均共祖先系数 [96]。Weir 和 Goudet 把结构、亲缘关系和近交重新表述为相对于一组参照等位基因而定义的量，因为迁移取消了 1984 年估计量所假设的独立性 [97]。

Hudson、Slatkin 和 Maddison 从多态位点的频率估计 FST，把每个位点当作一个单独的位点，并把这一估计与基因树上迁移事件的分支分类计数相比较 [86]。没有重组时，分支分类方法表现更好；重组率接近真核生物核基因时，FST 表现更好，但在迁移很低时（Nm = 0.1），在所检验的每一种重组率下 FST 都更好 [86]。现在常被称为 Hudson 估计量的，是跨位点的平均值之比；Bhatia 等表明，对比值求平均、分别对分子和分母求平均，以及过滤稀有变异，可以使成对 FST 变动超过两倍 [36]。Slatkin 把 FST 表述为平均溯祖时间之比：两个基因进入同一个亚群的时间取决于迁移矩阵，已经在同一亚群中的两个基因发生溯祖的时间取决于个体总数 [87]。这一解读给出有限岛屿模型以及一维和二维踏脚石模型中的 FST，也给出 FST 接近平衡的速率 [87]。

FST 是相对度量，因此即使群体之间不共享等位基因，群体内多样性升高时它也会下降 [88, 89, 37]。Charlesworth 表明，FST 强烈受群体内多样性影响；当连锁选择在某些位点比在另一些位点更强地降低变异时，位点之间 FST 的差异可以完全来自这种多样性的差异 [88]。Hedrick 指出，GST 的最大值小于群体内平均纯合度，因此高变位点即使亚群之间不共享等位基因，GST 也可以很低；他把标准化 GST 定义为观测值除以该最大值 [89, 90]。对 k 个群体，最大值为 (k − 1)(1 − HS)/((k − 1) + HS) [90, 92]。Jost 的 D 使用有效等位基因数的乘性分割：D = [n/(n − 1)] (HT − HS)/(1 − HS) [37]。当两个群体不共享等位基因时，D 在每一个 HS 上都等于 1，而 GST 随 HS 升高趋向于零（图 14.3a） [37]。Jakobsson、Edge 和 Rosenberg 表明，最常见等位基因的频率 M 限制了 FST 所能取的值；当 M 在 0 与 1 之间均匀抽取时，平均最大 FST 约为 0.3585（图 14.3b） [94]。Alcala 和 Rosenberg 后来表明，GST′ 和 Jost 的 D 同样受等位基因频率约束，包括作为 M 的函数时最大值远低于 1 [95]。Whitlock 认为 G′ST 和 D 并不能取代 FST：两者都强烈依赖突变率，而且 D 针对所测量的位点，因此对群体动态的指示很差 [93]。Ryman 和 Leimar 回应说 GST 仍然有用；Verity 和 Nichols 认为 GST 可以有效度量分化，但有时需要把 D 或 G′ST 放在它旁边 [130, 131]。Meirmans 和 Hedrick 建议同时报告 FST 以及 F′ST 或 D 之一 [92]。

## 14.2 预测

### 14.2.1 距离隔离

在局部扩散下，成对分化随距离增大：一维时 FST/(1 − FST) 线性增长，二维时对距离对数线性增长，斜率分别为 1/(4Dσ²) 或 1/(4πDσ²)（图 14.2） [8]。在具有密度依赖调节的二维连续体模型中，当邻域大小较小时，经典的 Malécot 公式会失效，但在邻域大小较大时，它通过有效扩散率 σe、有效密度 ρe 和局部相互作用尺度 κ 准确近似相同性 [38]。

### 14.2.2 岛屿模型是特例

如果迁入者可以来自任何地方，所有成对比较的差异相同，与距离无关 [2, 7]。

![图 14.5](../figures/ch14/fig14_5_population_structure_models_island_stepping_stone_ibd.png)

**图 14.5. 群体结构与基因流的经典空间模型。** (a) 在 Wright 岛屿模型中，每个亚群体都以相同的迁移率 m 通过共享的迁移库交换迁移个体，与亚群体之间的距离无关。空间距离不起作用，在理想化假设下，平衡时 F_ST ≈ 1 / (4N_e m + 1) [1, 2, 20]。(b) 在踏脚石模型中，基因流只发生在相邻亚群体之间，图中分别画出一维（如河流或海岸线）和二维（斑块网格）的情形。一维图中每个箭头标为 m/2，即一个亚群体从一侧邻居获得的迁移个体份额。分化随距离增大，在一维情形下最明显 [4]。(c) 连续空间的距离隔离：连续空间中有限的扩散（σ）形成平滑的祖先梯度。局部邻域大小为 4πDσ²，成对之间的遗传距离 F_ST / (1 − F_ST) 随地理距离增大 [2, 8]。(d) 大陆—岛屿模型：来自大型源群体（该等位基因频率为 p_0）的单向迁入以速率 m 到达小岛，岛上局部选择强度为 s。除非 s > m，单向基因流会淹没岛上的局部适应。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [1, 2, 4, 8, 20]。

### 14.2.3 植物因交配方式和扩散而不同

异交和木本物种的分化应较小，种子扩散应决定母系遗传标记的结构 [9, 10]。

### 14.2.4 转移平衡

如果第三阶段可行，由许多小而部分隔离的亚群组成的群体在崎岖景观上应比大的随机交配群体适应得更快，新适应应从局部亚群扩散到整个分布区 [5, 11]。在第三阶段的确定性数值模型中（大多包含 2–9 个位点），即使对于显性等位基因，迁移比选择低两个数量级，或对于隐性等位基因低一个数量级，有利组合通常仍会固定，在双向迁移下亦是如此 [48]。

### 14.2.5 岛屿模型、踏脚石模型、距离隔离与环境隔离

四种空间模型对成对分化作出不同预测。在岛屿模型中，每个亚群从同一个库中抽取迁入者，因此 FST 取决于迁入个体数，而不取决于地理距离 [1, 2]。在踏脚石模型中，亚群只与相邻亚群交换迁入者，遗传相关随步数下降 [4]。距离隔离是这一想法的连续形式：配偶来自附近，相似性随距离衰减 [2]。Wright 后来比较了连续群体中的自交、兄妹交配和亲代扩散不对称，并把邻域大小与密度以及亲代扩散的标准差联系起来 [132]。Barton 和 Wilson 把谱系与地理联系起来，并表明当邻域大小较大时，只有一小部分基因对亲缘很近，也只有这一部分能提供关于当前基因流的信息 [101]。环境隔离是另一个主张：基因流在不相似的生境之间减弱，因此在计入地理距离之后，分化追随生态距离 [22, 103, 104]。Shafer 和 Wolf 在对 106 项研究的荟萃分析中，估计环境隔离的平均效应为 0.34（95% CI 0.24–0.42），控制空间自相关后为 0.26（95% CI 0.13–0.37），并发现空间自相关降低了与环境变量的相关，但不降低与表型的相关 [103]。Orsini 等区分了扩散限制造成的隔离、适应造成的隔离和垄断化，并把这些过程与距离隔离和环境隔离的格局联系起来 [104]。Slatkin 1985 年的综述把基因流当作迁移、配子移动、灭绝与再定殖以及核外 DNA 的移动，并得出结论：基因流水平在物种间差异很大 [99]。Slatkin 和 Barton 比较了 FST、稀有等位基因和最大似然这三种 Nm 或邻域大小的间接估计量，发现在群体动态稳定时，FST 和稀有等位基因给出可比较的估计 [100]。Rousset 的个体水平回归在最小尺度上采样的连续群体中估计邻域大小；在一个 *Dipodomys spectabilis*（kangaroo rat）群体中，遗传估计与群体统计估计相差不到两倍 [102]。

### 14.2.6 主成分：几何与解读陷阱

对基因型矩阵做主成分分析，把个体放到捕获最大份额基因型协方差的轴上 [105, 107]。Patterson、Price 和 Reich 把这一方法放在统计基础上，并描述了一种相变：对固定的大型数据集，低于某一阈值的分化基本上无法检出，稍高于该阈值则很容易检出 [105]。McVean 表明，对 SNP 数据，样本在主成分上的投影可以由成对单倍体基因组之间的平均溯祖时间得到，从而把主成分分析与迁移、隔离、混合和 FST 联系起来 [107]。Engelhardt 和 Stephens 把混合模型和主成分分析放在同一个矩阵分解框架中：两者都用两个较低秩矩阵的乘积近似基因型矩阵，只是约束不同 [109]。在距离隔离下，领先的主成分是地理位置的正弦函数，这些成分的地图可以看起来像一次迁移浪潮，即使并没有发生迁移（图 14.4） [34]。François 等模拟了范围扩张和混合，发现在很宽的条件下，第一主成分地图上的梯度垂直于扩张轴，而不是沿着扩张轴 [108]。不均匀采样会改变个体在这些轴上的间距，连锁不平衡可以把一条轴拉向一个长单倍型区块，而不是拉向全基因组祖先成分 [34, 110]。van Waaij 等提出，把主成分分析读作由顶部成分张成的模型，并用观测基因型与预测基因型之间残差的协方差来检查 [110]。Price 等用主成分校正关联研究中的分层；这种校正与把某一成分读作历史迁移路线是不同的用法 [106]。

### 14.2.7 STRUCTURE、ADMIXTURE 与可识别性的限度

STRUCTURE 在每个聚类内部哈迪–温伯格平衡和连锁平衡的假设下，把个体分配到 K 个聚类；混合模型允许每个个体从多个聚类抽取祖先成分 [30]。Falush、Stephens 和 Pritchard 把模型扩展到连锁位点和相关的等位基因频率，从而允许更古老的混合以及沿染色体的局部祖先成分 [111]。ADMIXTURE 用更快的分块松弛算法拟合同一个似然 [31]。这些模型假设有 K 个内部同质、并且在样本中有代表的祖先群体。Lawson、van Dorp 和 Falush 表明，STRUCTURE 和 ADMIXTURE 的条形图可以由距离隔离、幽灵混合、不平衡采样和对 K 的不当选择产生，因此条形图本身并不是一段历史 [32]。Evanno、Regnaut 和 Goudet 发现，数据的估计对数概率常常不能恢复真实的 K，而一个临时的 ΔK 统计量在他们检验的情景中恢复了最上层的层次 [112]。Kalinowski 发现，当 STRUCTURE 被迫把来自许多群体的个体放进很少的聚类时，聚类常常与层次历史不一致，而且样本量可以主导聚类 [114]。Puechmaille 和 Wang 都发现，不平衡采样会扭曲分配和对 K 的估计；Wang 把许多失败追溯到默认的祖先先验，该先验假设来源群体贡献相等 [28, 116]。Hubisz 等在数据有限时，用样本分组信息检出比原始模型或主成分分析更弱的结构 [113]。Gilbert 等重新分析已发表的 STRUCTURE 运行，在 30% 的分析中无法重现所报告的聚类数 [115]。fineSTRUCTURE 使用单倍型片段而不是不连锁的标记，可以恢复更细的结构 [117]。fastSTRUCTURE 和 sNMF 以快得多的速度估计同类祖先系数 [118, 119]。Garcia-Erill 和 Albrechtsen 提出用残差相关检验混合拟合：如果模型错误，历史相似的个体会有相关的残差 [120]。因此，拟合得到的 Q 矩阵是在所述假设下的描述，而不是一组已被识别的祖先群体 [32, 120]。

### 14.2.8 f 统计量、TreeMix 与 D 统计量

当分化呈树状时，等位基因频率协方差沿着该树的分支。混合会增加树无法表示的路径。Reich 等引入了在没有准确祖先群体时估计祖先成分的方法，并用它们重建印度群体历史 [121]。Patterson 等在 ADMIXTOOLS 中发布了 f2、f3 和 f4 统计量：f3 和 f4 检验没有混合的树能否解释协方差，f4 比率在指定系统发育下估计混合比例 [124]。负的 f3，或偏离零的 f4，是反对简单树的证据，但数值为零本身并不能表明混合不存在 [124, 126]。Peter 把 f 统计量解释为系统发育上的枝长或路径，推导了溯祖解释，并表明亚结构会使这些检验复杂化 [126]。Lipson 综述了 f4 统计量和混合图可以支持什么、不能支持什么 [128]。MixMapper 先建立支架树，再由等位基因频率矩加入混合群体 [127]。TreeMix 把群体分裂和混合的图拟合到全基因组等位基因频率；在 55 个人类群体以及 82 个犬品种和野生犬科动物中，二分树并不能完全描述数据 [125]。D 统计量在有序集合 (P1, P2, P3, O) 上比较不一致的位点模式 ABBA 和 BABA [122, 123]。Durand 等表明，D 对祖先群体大小不敏感，但假设祖先群体随机交配，而且祖先亚分化可以产生看起来像近期混合的 D [123]。第 12 章把 D 和相关的 fd 统计量当作物种间渐渗的检验；这里同样的统计量问的是物种内的结构是树状的还是网状的 [123, 129]。Martin、Davey 和 Jiggins 发现，窗口化的 D 在多样性低的地方被抬高，而 fd 是扫描渐渗位点的更好统计量 [129]。树、条形图和主成分地图都可以拟合同一批基因组；f 统计量和 D 问的是，等位基因频率协方差是否需要一条混合边。

## 14.3 支持证据

### 14.3.1 距离隔离普遍存在

Slatkin 在海鸥和囊鼠的等位酶数据中检测到距离隔离 [7]。在 51 个东部领蜥群体中，成对 FST 对距离的图被用来检验区域平衡、权衡基因流与漂变，结果与各区域的历史一致 [12]。在佛罗里达丛鸦（*Aphelocoma coerulescens*）中，全基因组 SNP 和系谱数据揭示了约 10 km 内的距离隔离，且雄性–雄性和雄性–雌性比较中的距离隔离强于雌性–雌性比较，这与观察到的扩散性别差异一致，并由参数化溯祖模拟重现 [40]。

### 14.3.2 人类

在 3,000 名用超过 50 万个位点分型的欧洲人中，尽管平均分化很低，遗传变异的前两个轴就呈现出一张欧洲地图 [13]。有效迁移曲面显示了相似性衰减比预期快的地方，例如屏障两侧，例子包括大象、人类和拟南芥 [14]。基于人群参考样本（POPRES）中 2,257 名欧洲人的 190 万个共享的长基因组片段，研究发现相邻群体中的一对个体在过去 1,500 年里共享约 2–12 个遗传共同祖先，这一数量随地理距离呈指数下降 [39]。

### 14.3.3 植物

Sharbel 等在来自欧亚大陆的 142 个拟南芥材料中发现了高度显著的距离隔离 [15]。在 1,135 个测序的拟南芥株系中，孑遗谱系的遗传距离在整个分布区内随地理距离增加，非孑遗谱系则只在短距离内如此，且各区域增长速率不同（图 14.1） [16]。植物群体的细尺度研究表明，亲缘关系随距离对数下降，正如二维理论所预测，其斜率（Sp 统计量）可在物种间比较 [17]。

### 14.3.4 植物生活史

在等位酶调查中，异交和木本物种的群体内多样性更高、群体间分化更低 [9]。经系统发育校正后，核基因结构主要与交配系统有关，细胞器结构与种子扩散和分布范围有关 [10]。Loveless 和 Hamrick 曾认为，传粉和种子扩散的生态决定了植物的遗传结构 [18]。

### 14.3.5 模型中的转移平衡

在一个空间显式、以离散个体局部随机迁移的模型中，第三阶段在比早先模型所提示的宽得多的条件下可行 [19]。Wade 和 Goodnight 认为局部灭绝和再定殖很常见，亚群内的漂变把非加性方差转化为加性方差，增加了局部适应的潜力 [11]。在赤拟谷盗 *Tribolium castaneum* 的实验室阵列中，通过从高适合度亚群向低适合度亚群的差异扩散施加亚群间选择，相对于随机迁移对照显著提高了平均适合度，且每两代施加一次时响应最大 [49]。

## 14.4 反面证据与难点

### 14.4.1 FST 很少能给出 Nm

岛屿模型公式 FST ≈ 1/(4Nm + 1) 依赖许多不现实的假设，所以 FST 能很好地度量结构，却很少能准确给出迁入个体数 [20]。此外，在基因多样性较高时，即使没有共享等位基因，GST 及相关固定指数也会趋近于零 [37, 88]，而且根据单 SNP 估计方式、跨 SNP 合并方法和 SNP 筛选的不同，FST 估计值可能相差很大 [36]。因此，低 FST 本身并不意味着群体可以自由共享祖先成分，低多样性位点上的高 FST 本身也不意味着迁移很少 [88, 91, 94]。在不报告 HS 或等位基因频率谱的情况下比较位点、标记类型或物种之间的 FST，是把一个相对统计量当成了绝对距离 [92, 93]。

### 14.4.2 距离不是唯一原因

环境也能隔离群体，分化可能追随生态距离而不是地理距离；偏 Mantel 检验处理不好这一点，BEDASSLE 等基于模型的方法把两者分开 [21, 22]。模拟表明，偏 Mantel 检验在空间自相关下仍然存在很强的偏差 [45]，而对 70 项梯度研究的调查发现，74.3% 存在显著的环境隔离（37.1% 仅存在环境隔离，37.1% 同时存在环境与距离隔离），相比之下仅存在距离隔离的为 20.0% [47]。

### 14.4.3 平衡问题

近期的定殖留下的格局不同于平衡状态的距离隔离 [7, 12]；在拟南芥中，非孑遗谱系是近期扩散的，只在短距离内显示距离隔离（图 14.1） [16]。连续空间模拟表明，大多数常用的汇总统计量与充分混合预期存在很大差异，尤其是当 Wright 邻域大小 < 100 且采用空间聚集采样时，而低扩散伴随聚集采样使基于位点频率谱的推断得出了更为动荡的群体历史 [43]。

### 14.4.4 转移平衡缺乏决定性证据

Coyne、Barton 和 Turelli 得出结论，第一、第二阶段可以发生，但在峰之间移动常常不需要漂变；需要漂变才能固定的适应常被基因流屏障阻止扩散；由不同亚群的峰转移组装复杂适应很困难；而且自然界中很少有观察用 Wright 的三阶段过程比用其他过程解释得更好 [5]。这场争论此后继续，没有达成一致 [23, 24]。理论模型还提示，轻微的环境波动比漂变更容易使确定性的峰转移得以发生 [51]，而且大群体仅靠混合选择就能通过在单基因图距尺度上同时固定共同有利的突变而逃离局部适合度峰 [54]。

### 14.4.5 主成分和聚类不是历史

正弦形的主成分是距离隔离的预期几何，因此地图上的颜色梯度并不是迁移浪潮的证据 [34, 108]。两个离散群体在第一轴上分开，而距离隔离在前两个成分的平面上产生一段弧（图 14.4）。STRUCTURE 和 ADMIXTURE 假设离散的祖先群体；当这一假设不成立时，条形图仍然可以看起来整齐 [32, 109]。不均匀采样、被迫取较小的 K，以及假设来源贡献相等的默认祖先先验，都会改变推断出的聚类 [28, 114, 116]。残差检查可以表明，主成分分析或混合拟合留下了相关的误差，这意味着所选模型并不能描述这些基因型 [110, 120]。

### 14.4.6 树是零模型，不是默认历史

f 统计量和 D 统计量检验等位基因频率协方差是否符合一棵树 [123, 124, 126]。它们并不识别基因流的地理路径，祖先亚分化也可以模仿近期混合 [123]。窗口化的 D 不适于定位渐渗片段，因为它在多样性低的地方升高 [129]。TreeMix 图取决于纳入的群体以及允许的迁移边数 [125]。树零模型失败，是网状进化或树被误设的证据；它并不是一部完整的群体历史 [126, 128]。

## 14.5 地位与理由

### 14.5.1 地位标签及其理由

**距离隔离：已验证。转移平衡：有争议。** 分化随距离增长的预测在各类群中都能看到，其斜率有精确的解释 [8, 13, 16]。对转移平衡而言，模型表明它在某些条件下可行 [19]，但它比其他过程更能解释适应的经验证据很弱 [5]，争论尚未解决 [11, 23, 24]。

### 14.5.2 什么结果会改变判断

如果扩散受限的平衡群体一再未表现出分化随距离增长，距离隔离的已验证地位就会被削弱。连续空间模拟表明，大多数常用的汇总统计量与充分混合预期存在很大差异，尤其是当 Wright 邻域大小 < 100 且采样在空间上聚集时 [43]。排除跨越适合度低谷的更简单途径的自然案例，可能使转移平衡理论摆脱有争议的地位。理论也提出了替代机制和延迟因素：除非选择放松，否则等待补偿突变（第零阶段）需要数万至数十万代 [53]；瓶颈诱导的方差增加能够驱动确定性的峰转移，且速度比单靠转移平衡更快 [50]；而当中间型接近中性时，大型无性群体可以快速跨越宽阔的低谷 [55]。

## 14.6 植物、作物与葡萄

### 14.6.1 野生植物

植物的结构由花粉和种子扩散以及交配系统决定 [10, 18]。自交的拟南芥在孑遗谱系中显示很强的距离隔离，在末次冰期后扩散的谱系中较弱（图 14.1） [16]。

### 14.6.2 玉米

古代玉米与 *Zea mays* ssp. *mexicana* 之间混合比例的变化，是玉米单个位点多样性和农艺性状加性变异的关键组成部分 [25]，所以只用离散群体或单纯距离的模型是不够的。

### 14.6.3 葡萄

Myles 等在 1,000 多份葡萄样品中发现了对近东起源的支持，并发现栽培向欧洲推进时有来自当地野生葡萄的渐渗 [26]。Dong 等用 3,525 份材料推断，更新世的严酷气候通过生境破碎化使野生葡萄生态型分离，驯化大约同时发生在西亚和高加索 [27]。对品种而言，结构较少由距离决定，更多由人的迁移和优良品种之间密集的亲子关系网络决定 [26]；同一基因型的克隆被种在许多地区，打断了地理与基因型之间的联系。然而，204 个 *Vitis vinifera* 基因组支持单一的西亚驯化并伴随广泛的欧洲野生葡萄渐渗 [57]。在 28 粒考古葡萄种子中，有一粒测年为约公元 1100 年的种子在遗传上与‘Savagnin Blanc’匹配，作者将其作为 900 年不间断营养繁殖的证据 [58]。

### 14.6.4 无性繁殖的多年生植物

由于克隆由人传播，对同一品种取多个植株会夸大表观聚类；任何结构分析之前都应去掉克隆重复 [26, 28]。更一般地，克隆植物的群体遗传学研究面临重复采集相同遗传个体以及克隆多样性指数不一致带来的偏差，这促使研究者提出了经过模拟和海草（*Posidonia oceanica* 和 *Cymodocea nodosa*）微卫星检验的标准化框架 [59]。

## 14.7 用公开数据检验

### 14.7.1 数据

检验使用带地理坐标的基因组，如 1,135 个拟南芥株系 [16]、有采集地点的野生葡萄材料 [27] 或人类样本 [13]。

### 14.7.2 工具

有用的工具包括 Weir 和 Cockerham 的 FST 估计量 [6]、Bhatia 等比较过的 Hudson 位点频率估计量 [36, 86]、Mantel 检验和 Rousset 回归 [8]、EEMS [14]、同时处理连续和离散结构的 conStruct [29]、区分环境与距离的 BEDASSLE [21]、在检查没有把距离隔离读成迁移之后使用的主成分 [34, 107]、需谨慎使用的 STRUCTURE 或 ADMIXTURE [30, 31, 32]，以及当问题是分化是否呈树状时使用的 f 统计量、TreeMix 或 D [123, 124, 125]。

### 14.7.3 分析

(1) 计算采样地点之间的成对 FST/(1 − FST)，对距离或距离对数回归 [8]。(2) 报告 HS、等位基因频率谱和估计量，没有这些背景就不要跨标记类型比较原始 FST [36, 92, 94]。(3) 在命名聚类之前，拟合同时含连续和离散结构的模型 [29]。(4) 检验环境与地理的作用 [21]。(5) 把主成分对地理坐标作图，而不只是彼此对画 [34]。(6) 如果拟合了聚类，检查残差相关，不要把条形图当成历史 [32, 120]。(7) 如果问题是混合，在画图之前用 f 统计量或 D 检验树零模型 [124, 126]。脚本 [`scripts/ch14_population_structure_figures.py`](../scripts/ch14_population_structure_figures.py) 计算踏脚石模型和岛屿模型的平衡 FST/(1 − FST)（图 14.2）。脚本 [`scripts/fig14_3_fst_heterozygosity_jost_d.py`](../scripts/fig14_3_fst_heterozygosity_jost_d.py) 绘制 GST 对 HS 以及对最常见等位基因频率的依赖（图 14.3）。脚本 [`scripts/fig14_4_pca_ibd_sinusoids.py`](../scripts/fig14_4_pca_ibd_sinusoids.py) 模拟距离隔离下的主成分（图 14.4）。

### 14.7.4 什么结果会推翻这一理论

在扩散有限且平衡时遗传距离与地理距离毫无关系的物种中，距离隔离理论会失效。对转移平衡理论而言，决定性的检验将是一个有记录的案例，其中某个适应需要小亚群中的漂变，随后扩散到整个物种。

## 14.8 近年新发现（2015–2026）

### 14.8.1 结构化群体中的倒位和超基因

2006 年，Kirkpatrick 和 Barton 在理论模型中表明，在交换基因或杂交的群体之间，捕获局部适应等位基因的倒位可以通过抑制重组而扩散，无需漂变或上位性，并且如果它捕获了隐性有害突变，就可以稳定在中间频率 [61]。近期的综述报道，倒位在各类群中广泛存在，往往古老且片段较大，通常与交配系统、社会组织、环境适应和生殖隔离等表型相关，而平衡选择常常促进其维持 [62]。倒位还通过新突变、倒位排列内部重组以及不同倒位排列之间的基因通量而进化，而分歧选择、平衡选择或两者的共同作用维持其多态性，且它们的作用随倒位的存在时间和分布范围而变化 [63]。对三个物种（*Helianthus annuus*、*H. petiolaris* 和 *H. argophyllus*）共 1,506 份野生向日葵的重测序识别出 37 个长度为 1–100 Mbp 的非重组单倍型区块，它们与生态性状、土壤和气候相关，其中包括 *H. argophyllus* 中 77 天的开花时间差异 [67]。在鹿鼠（*Peromyscus maniculatus*）中，一个与尾长和毛色相关的 41 兆碱基倒位在森林生态型中的频率达到 90%，跨越生境过渡带下降，在草原生态型中缺失；尽管存在高基因流，研究仍提示分歧选择与该格局有关 [68]。在蝴蝶 *Heliconius numata* 中，拟态超等位基因起源于一次渐渗而来的染色体倒位，并以平衡多态性的形式得以维持 [70]。在 *Solenopsis* 火蚁中，365 只单倍体雄蚁的系统发育表明，一个蚁群组织超基因变异在一个物种中进化产生，并通过渐渗杂交多次扩散到其他物种 [69]。模拟进一步表明，两种倒位排列上各自私有的隐性有害突变可以产生超显性和非适应性分化，同时降低同核型纯合体的适合度 [66]。综合来看，这些结果提示，大型非重组区块可以塑造跨生境的局部分化格局，并可能有助于阐明共适应等位基因组合如何在基因流下得以维持。

### 14.8.2 由古基因组读出的空间结构

史前现代人基因组现已记录了每一个有人类居住的大洲上的群体转变，尤其是非洲、欧洲和大洋洲的农业扩张，同时也记录了塑造当今表型多样性的选择作用 [75]。对 230 名古代欧亚西部人（公元前 6500 年至前 300 年）的全基因组扫描表明，安纳托利亚的新石器时代农耕者是欧洲最早农耕者的来源群体成员，并在与饮食、色素沉着、免疫和身高相关的位点上检测到了选择 [74]。随后，超过 1,600 份填充的古基因组揭示了一条从黑海延伸至波罗的海的基因组边界，分隔了彼此分化的中石器时代狩猎采集者；农耕在该边界以西的许多地区带来了近乎完全的狩猎采集者取代，而边界以东直到约 5,000 BP 时 Yamnaya 相关祖先成分在欧亚大陆西部扩散开来才发生实质性的祖先成分转变 [83]。利用同一套超过 1,600 份填充的古基因组数据集以及超过 400,000 份 UK Biobank 样本，祖先成分特异的多基因风险评分表明，北欧与南欧之间的身高差异与草原祖先成分的差异有关，而非与选择有关 [84]。对欧洲全新世古 DNA 的地统计学制图揭示了新石器时代农耕者的双路扩张，而向西的 Yamnaya 迁徙速度至少快两倍，并与阔叶林减少同时发生 [80]。在跨越 45,000 年的 1,785 名古代人中，长度超过 4 厘摩的纯合片段表明，大多数群体中表亲或更近亲属的婚配比例很低，并且背景亲本亲缘关系在定居农业出现的同时或不久之后明显衰减 [81]。非参数方法现在推断现代和古代人类基因组的统一谱系，以约束亲缘关系并估计祖先的地理位置 [82]。这些时间序列研究提示，现代空间遗传梯度可能反映史前群体更替和群体动态变化，因此古基因组可能有助于阐明自然群体在多大程度上接近平衡状态的距离隔离。

## 14.9 常见错误

- 把 FST 换算成每代迁入个体数 [20]。
- 在不报告 HS 或等位基因频率谱的情况下比较位点或物种之间的 FST [88, 94]。
- 当问题是迁移或漂变时，把 Jost 的 D 或 G′ST 当作 FST 的替代 [93]。
- 当数据反映的是距离隔离或漂变时，把 STRUCTURE 或 ADMIXTURE 的聚类当成真实群体 [29, 32]。
- 忽略不均匀采样对聚类数的影响 [28, 116]。
- 存在距离隔离时，仍用非空间的岛屿模型作为层次结构检验（见[附录 B](appendix-b-methods-distances-gene-flow-frequency-spectrum.zh.md)，B.4.2 节）或离群位点检验（B.4.5 节）的零模型 [33, 133]。
- 把主成分上的梯度解读为过去迁移的证据；单靠连续的空间变异也会产生类似图案 [34, 108]。
- 把一条 TreeMix 边或非零的 D 读成完整历史，或把为零的 D 读成混合未曾发生 [123, 125, 126]。

## 14.10 未解决的问题

### 14.10.1 在空间上采样不均匀的物种中，如何把连续结构和离散结构分开？

当采样不均匀时，STRUCTURE 无法可靠地恢复正确的群体结构 [28]，而 conStruct 同时对连续结构和离散结构建模 [29]。低扩散下的聚集采样会改变常用的汇总统计量，而在踏脚石模型中将景观离散化会引入假象，在某些情况下这种假象在更高分辨率下反而加剧 [43]。一篇综述强调了空间群体遗传学统计工具箱中的缺口 [44]。在不同不均匀采样方案下检验连续–离散联合模型，可能有助于阐明离散屏障究竟存在于何处。

### 14.10.2 分化中有多少来自环境而不是距离？

生态变异可以独立于地理距离隔离群体 [22]。在对 70 项梯度研究的调查中，74.3% 显示出显著的环境隔离，其中包括 37.1% 同时存在环境和距离效应，相比之下仅显示距离效应的为 20.0%，不过适应性和非适应性过程都可能产生非随机基因流 [47]。同时，与基于溯祖的推断相比，阻力距离方法在有偏基因流下可能产生误导 [46]。显式建模连续、异质地理空间的方法，可能有助于解决分化中有多少源于环境的问题。

### 14.10.3 自然界中是否存在完整的转移平衡过程？

质疑者得出结论，自然界中很少有观察用 Wright 的三阶段过程比用更简单的机制解释得更好 [5]，而辩护者则强调集合群体结构以及漂变驱动的非加性方差转化 [11]。确定性模型表明，第三阶段并非该理论的薄弱环节所在 [48]，且实验室 *Tribolium castaneum* 阵列对施加的亚群间选择产生了响应 [49]，但微小的环境变化可以比漂变更容易地驱动确定性的峰转移 [51]。在自然界中同时记录到漂变驱动的峰转移及其扩散，可能有助于解决这一争论。

### 14.10.4 在葡萄这类由人而不是扩散移动基因型的无性繁殖作物中，应如何为结构建模？

栽培葡萄的结构反映了人类迁移、优良品种间密集的亲子关系网络以及野生葡萄渐渗 [26]，而基因组研究推断出的或者是西亚和高加索的双重驯化 [27]，或者是单一的西亚驯化并伴随广泛的欧洲野生葡萄渐渗 [57]。在用 20 个微卫星分型的 2,096 个品种中，聚类反映了人类用途、地理分布、亲缘家系和混合 [56]。重复采集同一遗传个体可能使克隆植物的群体遗传学研究产生偏差 [59]。经过克隆过滤、纳入系谱信息的模型，可能有助于阐明由人传播的作物的群体结构。

### 14.10.5 解释适应是否需要转移平衡？

尽管空间显式模型表明 Wright 的过程在某些条件下可行 [19]，确定性模型发现第三阶段可行 [48]，且实验室 *Tribolium castaneum* 阵列在施加亚群间选择下获得了适合度提升 [49]，但自然适应究竟是否需要这一过程仍然存在争议 [5]。若干理论替代机制绕过漂变驱动的低谷跨越：轻微的环境波动比漂变更容易使确定性的峰转移成为可能 [51]；瓶颈诱导的方差增加可以产生更快的方差诱导的峰转移 [50]；在大群体中，处于单基因图距上的共同有利突变可在混合选择下同时固定 [54]；而当中间型接近中性时，大型无性群体能够跨越宽阔的低谷 [55]。等待补偿突变也可能需要数万至数十万代 [53]。在野生群体中度量适合度景观，可能有助于解决转移平衡究竟是否必要的问题。

### 14.10.6 波动环境对群体结构的塑造有多大？

群体大小、迁移率、灭绝和再定殖可能在空间和时间上变化 [52]。理论结果表明，群体动态参数的波动通常会提高物种的 FST，其中空间上的群体动态变异对 FST 的影响远大于时间上的变异，而且这些性质使某些物种不适合采用迁移的间接遗传度量 [52]。这进一步加剧了岛屿模型假设失效时 FST ≈ 1/(4Nm + 1) 的失灵 [20]。环境波动还可以使适合度函数发生改变，足以在无需漂变的情况下允许确定性的峰转移 [51]，而改变表型方差的瓶颈也能以确定性方式移动平均适合度峰 [50]。在多变环境中将长期群体动态记录与时间序列基因组采样相结合，可能有助于阐明波动在多大程度上塑造群体结构。

### 14.10.7 如何由基因组可靠地估计扩散？

Rousset 的回归斜率估计的是密度与亲代扩散距离二阶矩的乘积 [8]。在 POPRES 欧洲人中，共享的遗传祖先数量随地理距离呈指数下降 [39]。在东欧 POPRES 样本中，伴随加速增长的扩散（σ≈50–100 km/gen，近几个世纪）可以解释区段共享随距离的指数衰减 [41]。不同长度的共享区段可以揭示模拟中随时间变化的迁移和群体大小，并给出了 POPRES 群体结构与增长的综合分析（约 3,000 年） [42]。以观察到的扩散曲线、密度和迁入率参数化的佛罗里达丛鸦溯祖模拟，准确重现了性别特异的距离隔离格局 [40]。在连续地理模拟中，低扩散伴随聚集采样使基于位点频率谱的推断得出了更为动荡的历史，尽管平均系统偏差很小 [43]。模拟凸显了对显式建模连续、异质地理空间方法的需求 [46]。在更多类群中将区段共享估计和溯祖估计与直接追踪数据进行比较，可能有助于阐明它们的可靠性。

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

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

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
