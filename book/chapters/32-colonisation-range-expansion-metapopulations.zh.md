# 第 32 章 定殖、范围扩张与集合种群

**地位：等位基因冲浪与范围扩张部分验证（理论和模拟已表明；在自然基因组中相对于选择的权重仍处于活跃研究并存在争议；现代证据 [12, 13, 15, 17, 19]）；集合种群理论部分验证（现代证据 [需补引]）；自交亲和定殖的 Baker 定律部分验证（现代证据 [32]）。**

本仓库相关条目：[allele-surfing-range-expansion](../../theories/allele-surfing-range-expansion/THEORY.md)、[metapopulation](../../theories/metapopulation/THEORY.md)、[baker-law](../../theories/baker-law/THEORY.md)、[wade-mccauley-extinction-recolonization](../../theories/wade-mccauley-extinction-recolonization/THEORY.md)。

## 32.1 内容与历史

### 32.1.1 理论的陈述

范围扩张遗传学解释了推进前沿上的连续奠基事件如何降低多样性、使中性或有害等位基因冲浪至高频率，并积累扩张负荷 [2, 4, 6, 10]。集合种群理论将一个物种视为破碎化生境中的局域群体，其区域存续取决于局域灭绝与空斑块再定殖之间的平衡 [3, 5]。Baker 定律提出，在由一个或少数繁殖体进行长距离扩散后，自交亲和生物比自交不亲和或专性异交近缘种更容易建立繁殖群体 [1]。

### 32.1.2 历史与关键论文

1955 年，Baker 提出了后来被称为 Baker 定律的原则 [1]。1969 年，Levins 提出了异质生境中局域灭绝与定殖的斑块占据模型 [5]；1998 年，Hanski 综合了集合种群动态，将斑块面积、隔离度与局域更替同存续联系起来 [3]。范围扩张遗传学源于扩张前沿上中性突变的前向模拟 [2]、二维踏脚石模型中等位基因冲浪的形式化分析 [4]，以及表明有害突变会积累为扩张负荷的模拟 [6]。与此同时，全球人类数据将杂合度随离非洲距离的下降与连续奠基效应联系起来 [7]，该效应随后在溯祖模型 [9] 和解析模型 [10] 中得以形式化。

## 32.2 预测

### 32.2.1 奠基者效应与多样性的逐步丧失

群体瓶颈会降低遗传变异性 [20]，而范围扩张通过接续的奠基事件使这种丧失不断叠加 [10]。在一维离散群体模型中，连续的奠基事件起到空间类比作用，相当于有效奠基者数 ke 的随机交配群体中的遗传漂变，每新建立一个亚群体就会使平均中性杂合度按因子 1 − 1/(2ke) 降低，在连续分布群体中也得到类似的解析结果 [10]。包含连锁位点的溯祖连续奠基模拟预测，随着距起源地距离增加，杂合度下降、连锁不平衡上升，且祖先等位基因频率谱斜率降低 [9]；而分支过程模型表明，空间梯度反映了亚群体间的差异漂变 [12]。

### 32.2.2 扩张前沿上的等位基因冲浪

模拟表明，出现在前沿附近的突变能够随前沿一同冲浪——即基因冲浪 [4, 18]——从而产生比静止群体大得多且分布广得多的突变群体 [2, 4]。在二维踏脚石模型中，冲浪提高了扩张群体的进化速率 [4]。空间显式模型进一步预测了陡峭的等位基因频率梯度、低多样性扇区，以及局域基因向入侵基因组的大规模渐渗 [15]。当有利变异与有害变异共分离时，模拟预测有害突变会在前沿稳步积累——形成一种扩张负荷，在新定殖领地中使平均适合度降低并持续数千代 [6]。对于隐性现存变异，模拟预测前沿的适合度下降更快，并且即使每个个体的平均有害突变数几乎保持恒定，沿扩张轴线的有害纯合度仍会上升 [19]。

![图 32.1](../figures/ch32/fig32_1_allele_surfing_expansion_load.png)

**图 32.1. 沿空间范围扩张的等位基因冲浪与扩张负荷。** 子图 (a) 展示了一维亚群体链上出现于推进前沿与前沿后方的中性和轻度有害突变在模拟结束时的频率，展示了前沿起源突变如何在新定殖领地中冲浪至高频率。子图 (b) 绘制了分布区核心、中部和边缘的有害等位基因负荷，将扩张范围中的扩张负荷与静止群体进行对比。 本书绘制的示意图（图中文字为英文）；由 [`scripts/ch32_colonisation_figures.py`](../scripts/ch32_colonisation_figures.py) 生成。
数据来源：概念与模拟框架据 [2, 4, 6]。

### 32.2.3 集合种群中灭绝与定殖的平衡

在 Levins 模型中，区域存续要求空斑块的定殖率 c 超过局域灭绝率 e，从而在平衡状态下留下比例为 p* = 1 − e/c 的占据斑块和比例为 e/c 的未占据适宜生境 [5]。空间现实模型预测，存续取决于斑块面积、连通性以及灭绝—定殖阈值 [3]。集合种群的溯祖理论在 [30] 中有所论述（见第 5 章）。一个包含灭绝与定殖的群体细分一般模型发现，细分的通常效应是相对于同等资源上的随机交配群体降低有效群体大小（Ne）[29]。在有限岛屿集合种群中，更替可以依据定殖模式提高或降低 FST，而反复的灭绝与再定殖预计总会通过缩短平均溯祖时间来降低亚群体内多样性 πS 和全物种多样性 πT [31]。

![图 32.2](../figures/ch32/fig32_2_patch_occupancy_metapopulation.png)

**图 32.2. 集合种群中的斑块占据动态。** 子图 (a) 绘制了 Levins 斑块占据平衡（p* = 1 − e/c）随灭绝与定殖比值（e/c）的变化，展示了存续阈值 e/c = 1——高于该阈值时，尽管适宜生境斑块仍然存在，集合种群仍会崩溃。子图 (b) 描绘了斑块面积和连通性各异的斑块网络，其中包含已占据斑块、空适宜斑块、局域灭绝事件和再定殖路径。 本书绘制的示意图（图中文字为英文）；由 [`scripts/ch32_colonisation_figures.py`](../scripts/ch32_colonisation_figures.py) 生成。
数据来源：[3, 5]。

## 32.3 支持证据

### 32.3.1 杂合度随离非洲距离下降

全球人类遗传变异格局与关键的连续奠基预测相符 [7, 8, 9]。地理因素能够预测人类的中性遗传多样性 [8]，FST 随地理距离线性上升（主要偏离可由混合或极端隔离解释），而全球杂合度最能由非洲起源解释，这与单一起源的连续奠基模拟一致 [7]。包含连锁位点的溯祖连续奠基模拟即使在存在邻近迁移和有限古人类混合的情况下，也能从东非出发重现这些格局，而向先前存在的古人类群体扩张则产生近乎相反的趋势 [9]。对 15 名非裔美国人和 20 名欧裔美国人个体的外显子重测序发现，非裔美国人在所有功能类别上都具有更高的杂合度，但欧裔美国人具有更多的衍生且可能有害的纯合子，以及更高比例的群体特异性非同义变异（55.4% 对比 47.0%，P < 2.3 × 10⁻³⁷）和可能有害变异（15.9% 对比 12.1%，P < 3.3 × 10⁻¹¹）；模拟分析认为，这很可能源于走出非洲迁移时期的一次瓶颈 [14]。跨 7 个不同人类群体的空间显式模拟和基因组数据表明，非洲内部的保守位点受到强烈的纯化选择，而在走出非洲的扩张过程中，大多数预测为有害的等位基因如同中性般进化，从而使距撒哈拉以南非洲的距离能够预测突变负荷 [13]。

### 32.3.2 细菌和酵母菌落实验中的冲浪

扩张中的微生物菌落为等位基因冲浪提供了直接的实验证据 [16, 17]。最初充分混合的两种荧光标记 *Escherichia coli* 菌株群体在菌落扩张过程中会形成边界呈分形、轮廓清晰的扇区状区域，表明即使在大群体中，遗传漂变也能剧烈重塑基因库 [17]。菌落扇区形成源于前沿狭窄先锋带中的随机波动，而 *Escherichia coli* 与酵母（*Saccharomyces cerevisiae*）菌落之间的比较提示，大规模遗传扇区形成是一种普遍现象，可能为过去的范围扩张提供可检测的足迹 [17]。一篇综合评述指出，这些结果为冲浪提供了首次实验证据，易于在计算机模拟中重现，跨越尖锐的扇区边界会提高全局遗传分化，并且应当适用于许多高等生物 [16]。关于集合种群更替的基因组测量以及 Baker 定律的比较系统发育检验仍需要原始文献来源 [需补引: population-genomic studies measuring effective population size and differentiation under empirical metapopulation turnover] [需补引: comparative phylogenetic and island-flora tests of Baker’s law]。

### 32.3.3 入侵基因组学：入侵者中的瓶颈与混合

在 80 个动物、植物和真菌物种中，引入群体相对于源群体表现出核等位基因丰富度和杂合度的显著丧失，大幅增加则十分罕见 [21]。多次引入与更高的多样性相关，且等位基因变异在约 100 年的时间尺度上似乎有所增加，提示基因流带来了长期补充 [21]。广义数量性状变异很少下降，尽管缺乏加性方差的比较，而 *Hypericum canariense* 的入侵说明，多样性降低的群体仍可能快速进化 [21]。在北美，入侵物种千屈菜（*Lythrum salicaria*）在 50 至 100 年内沿 1000 公里气候梯度进化出了局部适应，使繁殖产出提高了超过一个数量级 [24]。在实验中，被允许在新环境中进化的重复群体规模达到不进化群体的三倍，且扩张速度快 46%，表明快速适应性进化从一开始就促进了定殖 [25]。入侵的遗传悖论——即经历瓶颈的群体依然繁盛并产生适应——在中性多样性低而生态相关性状变异依然高的情况下有时是虚假的，尽管真正的悖论确实存在 [22]。分化谱系间的混合可能促进定殖，但针对混合个体的选择可能降低适合度 [23]，而 *Verbascum thapsus* 的多次引入可能作为“适应不良镶嵌”持续存在 [21]。

## 32.4 反面证据与难点

### 32.4.1 扩张负荷与边缘适应

尽管模拟表明低密度前沿会出现等位基因冲浪与扩张负荷 [6, 19]，但它们在自然基因组中相对于自然选择的权重仍存在争议。较大的局域环境容纳量、前沿后方的快速基因流或强烈的纯化选择可以抑制冲浪并清除有害等位基因 [需补引: empirical critiques showing rapid purging of expansion load or limited surfing in natural genomes]。即使在人类中 [13, 14]，不同类别的有害变异对遗传漂变与纯化选择的响应也各不相同 [13]，而且隐性模型表明，负荷可以在不增加每个个体有害等位基因总数的情况下通过纯合度上升而增加 [19]。理论将分布边界与竞争排斥、Allee 效应、基因淹没以及边缘进化的限制联系起来 [27, 28]；自然分布边缘表现出更高的遗传隔离、分化和表现变异性，但缺乏丰度和适合度下降的证据 [28]。

![图 32.3](../figures/ch32/fig32_3_core_to_margin_baker_law.png)

**图 32.3. 范围扩张的核心区至边缘基因组特征与 Baker 定律。** 子图 (a) 展示了从核心区到边缘核苷酸多样性下降以及有害与同义等位基因比值变化的预期格局。子图 (b) 比较了长距离定殖生境（如海洋岛屿或分布边缘）与源区中自交亲和与自交不亲和谱系的比例。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch32_colonisation_figures.py`](../scripts/ch32_colonisation_figures.py) 生成。
数据来源：概念预期据 [1, 6]；实证子图 [需补引: public georeferenced core-to-margin range-expansion genomic dataset] 和 [需补引: comparative angiosperm mating-system dataset contrasting island or range-margin colonisers with mainland relatives]。

### 32.4.2 选择和基因流模仿连续奠基信号

将范围扩张与选择、平衡态距离隔离或避难所分化区分开来十分困难（见第 9、12b 和 14 章）。中性范围扩张可以产生陡峭的等位基因频率梯度、低多样性扇区以及尖锐的分化，从而模仿适应性过程或来自不同避难所的冰期后隔离 [15, 16]。因此，群体历史会混淆用于检测局部适应的分化离群值和遗传—环境关联基因组扫描 [33]。在模拟中，基于分支过程对有效奠基者大小的估计对亚群体间的迁移保持稳健 [12]。

### 32.4.3 集合种群模型假设斑块相同

经典集合种群模型假设生境斑块彼此离散、质量均一且局域灭绝相互独立 [5]，而在斑块面积、连通性和局域动态均存在变异的连续或空间自相关景观中，这些假设往往被违背 [3, 29]。Baker 定律面临类似的难点：其普适性受到质疑，因为扩散—交配模型预测高扩散能力与异交相伴，表面上的反例众多，且扩散、定居和高密度停滞阶段会随时间对性状进行不同分选 [32]。涉及克隆定居、多繁殖体扩散或定殖后交配系统转变的具体例外尚缺乏文献来源 [需补引: empirical exceptions to Baker’s law involving clonal establishment, multi-seed dispersal, or post-colonisation mating-system shifts]。

## 32.5 地位与理由

### 32.5.1 地位标签及其理由

等位基因冲浪与范围扩张评定为部分验证（在自然基因组中仍处于活跃研究；现代证据 [12, 13, 15, 17, 19]）。理论和模拟表明推进前沿会出现冲浪与扩张负荷 [2, 4, 6, 19]，微生物菌落实验观察到扩张前沿由漂变驱动的扇区形成 [17]，*Arabidopsis thaliana* 数据提示美洲的奠基者效应大于欧洲 [12]，并且结合人类基因组的模拟提示，在走出非洲的扩张过程中大多数预测为有害的突变如同中性般进化 [13]，但它们在自然基因组中相对于选择的权重仍存在争议。集合种群理论评定为部分验证（现代证据 [需补引]）：生态学研究支持斑块占据更替 [3, 5]，而关于 Ne、多样性和 FST 的遗传学预测强烈依赖于定殖模式与群体历史 [29, 31]，仍需要实证基因组文献来源。Baker 定律评定为部分验证（现代证据 [32]）：Baker 给出了奠基性论证和植物实例 [1]，而现代综述强调了相互对立的模型、反例以及阶段依赖的分选 [32]。

### 32.5.2 什么结果会改变判断

要将等位基因冲浪与扩张负荷在自然基因组中的地位提升为已验证，将需要多类群的实证综合研究，以表明持续存在且降低适合度的扩张负荷以及与局部适应区分开的中性冲浪 [需补引: modern empirical syntheses weighing allele surfing and expansion load against selection in natural genomes]。要在遗传学上将集合种群理论的地位提升，将需要多斑块基因组时间序列，以测量有记录的灭绝—再定殖更替下的 Ne、多样性丧失和分化。对于 Baker 定律，跨定殖阶段区分自交能力与实际自交率的比较系统发育综合研究，将检验该规律是否在被子植物和岛屿中广泛成立，抑或仅在狭窄的扩散条件下成立 [32] [需补引: modern comparative syntheses evaluating Baker’s law across angiosperms and islands]。

## 32.6 植物、作物与葡萄

### 32.6.1 作物传播与奠基者效应

Baker 定律将植物交配系统与长距离扩散后的定殖成功联系起来 [1]，而生境破碎化与更替构成了野生植物和农业害虫存续的框架 [3, 5]（见第 2 章和第 11 章）。在野生植物和入侵植物中，空间扩张可以留下可测量的奠基者梯度——在 *Arabidopsis thaliana* 中，估计美洲的平均奠基者效应约为欧洲的三倍，可能提示一次更近期、更快速的扩张 [12]——或者像在 *Lythrum salicaria* 中那样驱动快速的气候适应 [24]。然而，冰期后野生植物扩张与作物传播过程中的等位基因冲浪、扩张负荷及交配系统转变尚缺乏文献来源 [需补引: empirical studies of allele surfing, expansion load, and mating-system shifts during post-glacial wild-plant expansions and crop spread]。

### 32.6.2 葡萄的传播历史

群体历史推断揭示，驯化葡萄在驯化之前经历了长达 2.2 万年的持续群体下降，推测反映了低强度的人类栽培 [38]。对全球 3525 份栽培和野生种质的分析表明，严酷的更新世气候通过持续的生境破碎化分隔了野生葡萄生态型，随后约 1.1 万年前在西亚和高加索同时发生了双重驯化，产生了鲜食葡萄和酿酒葡萄 [39]。西亚驯化葡萄随早期农民扩散至欧洲，与古老的西部野生生态型发生渐渗，并沿人类迁徙路径在新石器时代晚期分化为麝香葡萄及独特的西部酿酒葡萄祖源 [39]。驯化改变了交配系统：野生与栽培种质之间的高度分化标记了性别决定区，表达分析提出了候选性别决定基因 [38]，而性状分析揭示了对两性花以及果粒适口性、麝香风味和果皮颜色的选择 [39]。栽培葡萄比野生祖先携带更多的杂合有害突变，部分原因是克隆繁殖掩蔽了隐性有害等位基因 [38]。关于葡萄空间扩张负荷或集合种群动态的检验尚缺乏文献来源 [需补引: grapevine (Vitis) range expansion, transition from dioecy to hermaphroditism, and population-genetic tests of expansion load or metapopulation dynamics]。

## 32.7 用公开数据检验

### 32.7.1 数据

检验范围扩张与扩张负荷需要跨越核心区至边缘梯度的带地理坐标全基因组重测序数据集 [需补引: public georeferenced population-genomic benchmark datasets spanning core-to-margin range expansions]。评估集合种群需要多斑块基因组采样，并结合斑块面积、连通性和占据记录 [3]，而检验 Baker 定律则需要将系统发育交配系统注释与岛屿对比大陆或核心区对比边缘的分布相结合 [1]。

### 32.7.2 工具

方向性指数 ψ 根据成对二维等位基因频率谱中的不对称性检验近期的范围扩张并推断其起源，在模拟中优于 FST 和杂合度渐变群，且适用于多起源或迁移障碍情景 [11]。有效迁移面估计（EEMS）根据带地理索引的遗传数据将基因流的空间变异可视化 [35]。环境关联软件包在纳入中性遗传结构的同时，识别与环境因子相关的变异 [34]。用于扩张负荷统计量和空间扩张模拟的软件仍需补充文献来源 [需补引: software implementations for expansion-load statistics and spatial range-expansion simulations]。

### 32.7.3 分析

在带地理坐标的重测序数据上，分析者测量随距起源地距离增加而下降的杂合度——一维连续奠基理论预测每个奠基步骤杂合度按因子 1 − 1/(2ke) 下降 [10]——以及上升的连锁不平衡，计算 ψ 以检测方向性等位基因频率不对称性 [11]，并比较核心区与边缘群体之间的衍生有害与同义等位基因比值（见第 4 章和第 10 章）。集合种群检验将局域多样性对斑块面积和隔离度作回归 [3]，而 Baker 定律检验则比较定殖区与源区之间的自交亲和频率 [1]。

### 32.7.4 什么结果会推翻这一框架

如果在控制局部有效群体大小后，分布边缘群体相对于核心区群体并未表现出衍生有害等位基因过量——或在隐性模型下有害纯合度并未上升 [19]——则扩张负荷预测失败。如果独立的重复扩张产生了与同一环境梯度相连的相同方向等位基因频率偏移，则该离群位点的等位基因冲浪解释失败。如果在一个支系内，长距离定殖者相对于大陆近缘种并未表现出自交亲和的富集，则 Baker 定律失败 [1]。

## 32.8 近年新发现（2015–2026）

### 32.8.1 古 DNA 追踪扩张的时间过程

2009 年，研究者开发了一种溯祖连续奠基模型，用以解释全球人类遗传变异中观察到的趋势 [9]。截至 2018 年，一篇综述描述古基因组学的第一个十年彻底革新了人类史前史和进化的研究 [37]。史前现代人基因组大幅提高了对走出非洲扩张的时间与结构、当今非非洲群体分化以及最早向欧亚大陆和美洲扩张的解析度 [37]。古基因组记录了每一个有人居住大洲上的群体转变——尤其是非洲、欧洲和大洋洲的农业扩张——并记录了塑造当今表型多样性的自然选择历史 [37]。古 DNA 还允许通过分析适应事件之前、期间和之后的群体来直接观察选择 [36]。一项对 230 名年代介于公元前 6500 年和公元前 300 年之间的欧亚大陆西部个体（包括 163 个新报道的基因组）进行的全基因组选择扫描，包含了安纳托利亚新石器时代农民的首次全基因组古 DNA，这些农民属于欧洲最早农民的源群体 [36]。一项对年代介于公元前 5600 年和公元前 300 年之间的萨马拉草原样本序列的研究识别出至少来自两个外部源群体的混合，同时在与饮食、色素沉着、免疫相关的位点以及身高的两次独立事件中检出了选择 [36]。关于亚洲和非洲的古基因组历史仍有许多未知 [37]，而沿推进前沿直接追踪等位基因冲浪或扩张负荷动态的古 DNA 时间序列尚缺乏文献来源 [需补引: ancient-DNA time-series studies directly tracking allele surfing or the temporal dynamics of expansion load during a range expansion]。

### 32.8.2 研究扩散与边缘的景观基因组工具

有效迁移面估计将有效迁移率与空间上的预期遗传相异性联系起来，并将遗传相似性迅速衰减的障碍可视化 [35]。作为该方法的补充，分支过程模型可以估计跨空间梯度的净平均有效奠基者大小，对模拟拟合良好，且对亚群体间的迁移保持稳健；在 *Arabidopsis thaliana* 中，该模型估计美洲的平均奠基者效应约为欧洲的三倍，可能提示一次更近期、更快速的扩张 [12]。与此同时，数千至数百万个单核苷酸多态性的二代测序结合公开环境数据集，推动了景观基因组学中的环境关联分析 [34]。一篇综述涵盖了分化离群值扫描和遗传—环境关联扫描 [33]；另一篇强调将中性遗传结构纳入环境关联方法，这些方法有潜力揭示离群值检验所遗漏的适应性模式 [34]。前者强调了群体历史混淆、缺失基因组区域以及环境数据与群体结构尺度不匹配的问题 [33]；后者讨论了采样设计、等位基因—环境关联的线性假设，以及重复检验和事后验证的必要性 [34]。分布边缘的局部适应有多频繁属于多基因适应尚缺乏文献来源 [需补引: empirical and methodological studies quantifying how often local adaptation at range margins is polygenic]。

## 32.9 常见错误

- 未经空间范围扩张和等位基因冲浪零模型检验，就将陡峭的地理等位基因频率梯度或高 FST 离群值视为局部适应或选择性扫荡的证据 [2, 4, 15, 16]。
- 未能表明存在局域灭绝与再定殖更替（而非静态距离隔离或仅靠汇群体存续），就将每一组破碎化群体都视为 Levins 集合种群 [3, 5]。
- 将 Baker 定律视为宣称自交不亲和物种永远无法定殖岛屿或新分布区，而不是将其理解为在扩散罕见且奠基者数量极少时自交亲和奠基者的概率优势 [1, 32]。
- 仅将 FST 解释为集合种群更替的直接度量，或将亚群体内多样性 πS 用作 θ 的无偏估计，因为更替既可以提高也可以降低 FST，而反复更替预计会同时降低 πS 和 πT [31]。
- 假设种内混合总是有利于定殖群体，而实际上偏爱局部适应基因型的选择可能针对混合个体产生不利作用并降低适合度 [23]。

## 32.10 未解决的问题

### 32.10.1 扩张负荷对作物重要吗？

扩张停止后扩张负荷会持续多久，抑或会被回迁和纯化选择抹去，目前仍未解决。模拟预测，扩张负荷可以持续数千代 [6]，并且即使每个个体的有害等位基因总数几乎保持恒定，隐性有害变异也会通过纯合度迅速压低前沿适合度 [19]。在实证上，距撒哈拉以南非洲的距离能够预测人类的突变负荷 [13]，而栽培葡萄积累杂合有害突变的部分原因是克隆繁殖掩蔽了隐性等位基因 [38]。驯化后的地理传播是否在作物中产生了独立于驯化瓶颈和克隆性的空间扩张负荷，在此仍未得到检验 [需补引: empirical tests of spatial expansion load in crops following domestication]。在控制局部有效群体大小的前提下，跨有性繁殖和克隆繁殖作物开展带地理坐标的核心区至边缘重测序，比较纯合与杂合有害负荷，将能解决这一问题。

### 32.10.2 如何区分连续奠基效应与选择？

在分化扫描或环境关联扫描中被标记为适应性离群值的位点，究竟有多频繁实际上反映的是沿扩张轴线的中性等位基因冲浪，目前仍不清楚。中性扩张会产生陡峭的等位基因频率渐变群和模仿局部适应的离群值 [15, 16]，且群体历史会混淆分化离群值扫描和遗传—环境关联扫描 [33]。在模拟中，方向性指数 ψ 检出扩张不对称性的效力高于 FST 或杂合度渐变群 [11]，而环境关联方法则纳入了中性遗传结构 [34]。这意味着每当扩张轴线与环境梯度平行时，单一扩张的扫描结果仍然存在歧义。确定假阳性率将需要跨对比环境梯度的独立重复扩张、空间扩张群体历史零模型模拟，以及对候选位点的事后功能或适合度验证 [33, 34]。

### 32.10.3 是什么决定分布边界？

尽管已有关于分布区进化和边缘适应限制的理论模型 [26, 27]，物种为何会停止扩张而不在分布边缘持续适应仍未解决。理论援引了竞争排斥、Allee 效应和基因淹没，但大多数模型尚未经过实证检验 [28]。自然分布边缘表现出更高的遗传隔离、分化以及个体和群体表现的变异性，但缺乏丰度和适合度下降的证据，且基因流的作用尚不明确 [28]。相反，被允许在新环境中进化的实验群体规模达到不进化对照的三倍，且扩张速度快 46%，提示快速适应从一开始就促进了扩散 [25]。沿自然分布边缘——包括气候变化和入侵情景——开展交互移植与实验进化，并结合基因流和适合度的基因组测量，将阐明是什么阻止了扩张 [28]。

### 32.10.4 入侵者能否通过混合清除负荷？

种内混合是通过掩蔽或清除有害负荷来挽救经历瓶颈的入侵者，还是会破坏局部适应，目前仍悬而未决。在 80 个动物、植物和真菌物种中，引入群体平均而言丧失了核等位基因丰富度和杂合度，但多次引入与更高的多样性相关 [21]，且经历瓶颈的入侵者依然能够繁盛并产生适应 [22]。混合被怀疑有助于定殖，但偏爱局部适应基因型的选择可能针对混合个体产生不利作用 [23]，且 *Verbascum thapsus* 的多次引入可能作为“适应不良镶嵌”持续存在 [21]。与此相关，分布边缘在 Baker 定律下向自交的转变如何通过将隐性有害等位基因暴露于清除之下、同时降低有效重组而与扩张负荷相互作用，目前仍未解决（见第 11 章和第 31 章）[需补引: theoretical and empirical studies on the interaction between selfing evolution, purging, and expansion load at range margins]。比较混合、单一来源和自交入侵群体的纵向基因组采样与适合度测定，将能解决这两个问题。

## 参考文献

[1] Baker HG (1955) Self-Compatibility and Establishment after ‘Long-Distance’ Dispersal. *Evolution* 9:347-349. https://doi.org/10.1111/j.1558-5646.1955.tb01544.x
[2] Edmonds CA, Lillie AS, Cavalli-Sforza LL (2004) Mutations arising in the wave front of an expanding population. *Proceedings of the National Academy of Sciences* 101:975-979. https://doi.org/10.1073/pnas.0308064100
[3] Hanski I (1998) Metapopulation dynamics. *Nature* 396:41-49. https://doi.org/10.1038/23876
[4] Klopfstein S, Currat M, Excoffier L (2006) The Fate of Mutations Surfing on the Wave of a Range Expansion. *Molecular Biology and Evolution* 23:482-490. https://doi.org/10.1093/molbev/msj057
[5] Levins R (1969) Some Demographic and Genetic Consequences of Environmental Heterogeneity for Biological Control. *Bulletin of the Entomological Society of America* 15:237-240. https://doi.org/10.1093/besa/15.3.237
[6] Peischl S, Dupanloup I, Kirkpatrick M, et al. (2013) On the accumulation of deleterious mutations during range expansions. *Molecular Ecology* 22:5972-5982. https://doi.org/10.1111/mec.12524
[7] Ramachandran S, Deshpande O, Roseman CC, et al. (2005) Support from the relationship of genetic and geographic distance in human populations for a serial founder effect originating in Africa. *Proceedings of the National Academy of Sciences* 102:15942-15947. https://doi.org/10.1073/pnas.0507611102
[8] Prugnolle F, Manica A, Balloux F (2005) Geography predicts neutral genetic diversity of human populations. *Current Biology* 15:R159-R160. https://doi.org/10.1016/j.cub.2005.02.038
[9] DeGiorgio M, Jakobsson M, Rosenberg NA (2009) Explaining worldwide patterns of human genetic variation using a coalescent-based serial founder model of migration outward from Africa. *Proceedings of the National Academy of Sciences* 106:16057-16062. https://doi.org/10.1073/pnas.0903341106
[10] Slatkin M, Excoffier L (2012) Serial Founder Effects During Range Expansion: A Spatial Analog of Genetic Drift. *Genetics* 191:171-181. https://doi.org/10.1534/genetics.112.139022
[11] Peter BM, Slatkin M (2013) Detecting Range Expansions from Genetic Data. *Evolution* 67:3274-3289. https://doi.org/10.1111/evo.12202
[12] Peter BM, Slatkin M (2015) The effective founder effect in a spatially expanding population. *Evolution* 69:721-734. https://doi.org/10.1111/evo.12609
[13] Henn BM, Botigué LR, Peischl S, et al. (2016) Distance from sub-Saharan Africa predicts mutational load in diverse human genomes. *Proceedings of the National Academy of Sciences* 113. https://doi.org/10.1073/pnas.1510805112
[14] Lohmueller KE, Indap AR, Schmidt S, et al. (2008) Proportionally more deleterious genetic variation in European than in African populations. *Nature* 451:994-997. https://doi.org/10.1038/nature06611
[15] Excoffier L, Foll M, Petit RJ (2009) Genetic Consequences of Range Expansions. *Annual Review of Ecology, Evolution, and Systematics* 40:481-501. https://doi.org/10.1146/annurev.ecolsys.39.110707.173414
[16] Excoffier L, Ray N (2008) Surfing during population expansions promotes genetic revolutions and structuration. *Trends in Ecology & Evolution* 23:347-351. https://doi.org/10.1016/j.tree.2008.04.004
[17] Hallatschek O, Hersen P, Ramanathan S, et al. (2007) Genetic drift at expanding frontiers promotes gene segregation. *Proceedings of the National Academy of Sciences* 104:19926-19930. https://doi.org/10.1073/pnas.0710150104
[18] Hallatschek O, Nelson DR (2008) Gene surfing in expanding populations. *Theoretical Population Biology* 73:158-170. https://doi.org/10.1016/j.tpb.2007.08.008
[19] Peischl S, Excoffier L (2015) Expansion load: recessive mutations and the role of standing genetic variation. *Molecular Ecology* 24:2084-2094. https://doi.org/10.1111/mec.13154
[20] Nei M, Maruyama T, Chakraborty R (1975) The Bottleneck Effect and Genetic Variability in Populations. *Evolution* 29:1. https://doi.org/10.2307/2407137
[21] Dlugosch KM, Parker IM (2008) Founding events in species invasions: genetic variation, adaptive evolution, and the role of multiple introductions. *Molecular Ecology* 17:431-449. https://doi.org/10.1111/j.1365-294x.2007.03538.x
[22] Estoup A, Ravigné V, Hufbauer R, et al. (2016) Is There a Genetic Paradox of Biological Invasion? *Annual Review of Ecology, Evolution, and Systematics* 47:51-72. https://doi.org/10.1146/annurev-ecolsys-121415-032116
[23] Rius M, Darling JA (2014) How important is intraspecific genetic admixture to the success of colonising populations? *Trends in Ecology & Evolution* 29:233-242. https://doi.org/10.1016/j.tree.2014.02.003
[24] Colautti RI, Barrett SCH (2013) Rapid Adaptation to Climate Facilitates Range Expansion of an Invasive Plant. *Science* 342:364-366. https://doi.org/10.1126/science.1242121
[25] Szűcs M, Vahsen ML, Melbourne BA, et al. (2017) Rapid adaptive evolution in novel environments acts as an architect of population range expansion. *Proceedings of the National Academy of Sciences* 114:13501-13506. https://doi.org/10.1073/pnas.1712934114
[26] Kirkpatrick M, Barton NH (1997) Evolution of a Species' Range. *The American Naturalist* 150:1-23. https://doi.org/10.1086/286054
[27] Bridle JR, Vines TH (2007) Limits to evolution at range margins: when and why does adaptation fail? *Trends in Ecology & Evolution* 22:140-147. https://doi.org/10.1016/j.tree.2006.11.002
[28] Sexton JP, McIntyre PJ, Angert AL, et al. (2009) Evolution and Ecology of Species Range Limits. *Annual Review of Ecology, Evolution, and Systematics* 40:415-436. https://doi.org/10.1146/annurev.ecolsys.110308.120317
[29] Whitlock MC, Barton NH (1997) The Effective Size of a Subdivided Population. *Genetics* 146:427-441. https://doi.org/10.1093/genetics/146.1.427
[30] Wakeley J (2004) Metapopulations and Coalescent Theory. In: *Ecology, Genetics and Evolution of Metapopulations*, pp 175-198. https://doi.org/10.1016/b978-012323448-3/50010-6
[31] Pannell JR, Charlesworth B (2000) Effects of metapopulation processes on measures of genetic diversity. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 355:1851-1864. https://doi.org/10.1098/rstb.2000.0740
[32] Pannell JR (2015) Evolution of the mating system in colonizing plants. *Molecular Ecology* 24:2018-2037. https://doi.org/10.1111/mec.13087
[33] Hoban S, Kelley JL, Lotterhos KE, et al. (2016) Finding the Genomic Basis of Local Adaptation: Pitfalls, Practical Solutions, and Future Directions. *The American Naturalist* 188:379-397. https://doi.org/10.1086/688018
[34] Rellstab C, Gugerli F, Eckert AJ, et al. (2015) A practical guide to environmental association analysis in landscape genomics. *Molecular Ecology* 24:4348-4370. https://doi.org/10.1111/mec.13322
[35] Petkova D, Novembre J, Stephens M (2016) Visualizing spatial population structure with estimated effective migration surfaces. *Nature Genetics* 48:94-100. https://doi.org/10.1038/ng.3464
[36] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[37] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[38] Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
[39] Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
