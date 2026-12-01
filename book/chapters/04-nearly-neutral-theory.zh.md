# 第 4 章 近中性理论

**地位：部分验证。** 核心预测——针对轻微有害突变的选择效率随有效群体大小（Ne）提高——在哺乳类、动物和植物之间的比较中，以及自交与异交近缘种的比较中都得到支持。尚未解决的是：所有定量预测都依赖的适合度效应分布（DFE）是什么形状，长时间尺度上的 Ne 是什么含义，以及如何把近中性与连锁选择区分开。

本仓库相关条目：[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)、[ohta-1972-population-size-rate](../../theories/ohta-1972-population-size-rate/THEORY.md)、[drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md)、[mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md)。

## 4.1 内容与历史

### 4.1.1 理论的陈述

太田朋子在 1972 年提出，分子进化中有大量近中性突变的替代，其选择系数随时间和空间变化 [1]；1973 年又提出轻微有害替代在小群体中应固定得更快 [2]。关键量是 Ne·s 的乘积。当 |Ne·s| 约为 1 或更小时，突变表现为有效中性；同一个突变在大群体中被清除，在小群体中却可能漂变到固定。在这一框架下，许多基因组特征被提出源自三种弱力量——突变、遗传漂变以及处于效能极限的选择——它们在每一代中的效应很小，但在长时间尺度上十分显著，并且对群体大小高度敏感 [6]。近中性的范围取决于 Ne（而 Ne 受连锁受选择位点的影响），也取决于热休克蛋白 90 等分子伴侣 [4]。

### 4.1.2 历史与关键论文

太田在 1992 年综述了这一理论 [3]，后来又把它推广到基因调控，论证近中性的范围取决于 Ne，漂变对调控进化也可能重要 [4]。太田和 Gillespie 把它放在中性理论的发展史中 [5]，Akashi 等在 2012 年综述了它的结构与证据 [6]。1979 年，Kimura 提出了一个模型，其中针对突变体的选择系数服从伽马分布，并将选择系数介于 0 和 1/(2Ne) 之间的等位基因定义为有效中性突变速率；在此模型下，平均杂合度随 Ne 升高的速度远慢于恒定中性比例下的情况 [32]。1999 年，Gillespie 模拟了八种模型，并按群体大小增大时替代速率的变化将其划分为 Ohta（下降）、Kimura（接近突变速率）和 Darwin（无界上升）三个区域 [33]。

Lynch 和 Conery 把这一逻辑从单个突变推广到基因组结构：重复基因、内含子和可移动元件可能是在生物体变大、长期 Ne 下降时被动扩散的 [7]。这一漂变壁垒论证在第 18 章讨论 [8]。

## 4.2 预测

### 4.2.1 速率依赖 Ne

Ne 小的物种应固定更多轻微有害的非同义变化，因此小 Ne 谱系的 dN/dS 应更高。不过，2014 年的一篇综述指出，有些机制倾向于使 Ne 与速率呈正相关，另一些机制则使其呈负相关，它们可以同时起作用，而且这种关系取决于所考察的是中性、适应性还是有害演化 [35]；此外，模拟表明，连锁受选择位点可以在群体大小增大时提高有害替代速率 [33]。

### 4.2.2 多态依赖 Ne

πN/πS 应随 Ne（或 πS）升高而下降。在 Kimura 1979 年的伽马分布模型中，平均杂合度随 Ne 升高的速度也远慢于恒定中性比例下的情况 [32]。

### 4.2.3 交配系统有影响

自交降低 Ne，因此自交种对轻微有害突变的选择应弱于异交近缘种 [9]。在平衡状态下，模型预测种间分歧（Dn/Ds）中的差异强于多态（πN/πS）中的差异，不过自交会将隐性等位基因暴露于选择之下 [9]。

### 4.2.4 瓶颈改变负荷

经历瓶颈的群体，包括驯化作物，可能携带更多分离或固定的轻微有害变异（第 10 章）。在犬类中，驯化瓶颈和针对品种性状的强人工选择增加了有害变异 [66]。

### 4.2.5 适应性比例随之变化

估计的适应性替代比例 α 应随 Ne 升高，部分原因是非适应性替代变少。在 13 对真核生物物种中，相对适应性替代速率 ωa 与 Ne 呈正相关，而近中性非适应性替代则下降 [36]。

## 4.3 支持证据

### 4.3.1 哺乳类

Popadin 等以体重作为低 Ne 的代理，发现大型哺乳动物线粒体基因的非同义/同义替代比比小型哺乳动物高 43% [10]。

### 4.3.2 动物

在 44 对动物物种中，氨基酸的非适应性替代速率随物种多样性升高而下降，而适应性替代速率不变；物种间 α 的差异主要由轻微有害变化的固定驱动（图 4.1）[11]。在 76 种非模式动物中，多样性由与亲代投资相关的生活史性状预测，而不是由地理分布范围或入侵状态预测 [38]。

### 4.3.3 植物与动物合并分析

在 34 种动物和 28 种植物中，log(πN/πS) 随 log(πS) 线性下降，符合预测。植物的斜率较弱，这被归因于长寿命植物突变速率较高 [12]。

### 4.3.4 自交种

自交的 Arabidopsis thaliana 和 Capsella rubella 对同义密码子的选择弱于其异交近缘种 [13]。在 Eichhornia paniculata 中，向自交的转变使有效中性位点（Nes < 1）的比例增大，同时更强地清除隐性有害突变 [14]。C. rubella 基因组显示了不到 20 万年前转为自交带来的基因组后果 [15]。

### 4.3.5 果蝇与拟南芥

Wright 和 Andolfatto 把 Arabidopsis 较弱的约束和较少的经典正选择信号归因于其较小的 Ne 和较强的群体结构 [16]。

## 4.4 反面证据与难点

### 4.4.1 DFE 并非单一形状

Galtier 发现伽马分布的 DFE 在动物间拟合不好，因为形状参数在类群之间差异很大；加入一类致死突变后问题得以解决，推断的漂变强度在物种之间至少相差 500 倍 [17]。Huber 等发现物种间 DFE 的差异最符合 Fisher 几何模型，人类强有害突变的比例高于 Drosophila [18]。更早之前，Boyko 等利用 35 名人类的 47,576 个编码区 SNP，推断出一个尖峰分布，预测有 27–29% 的突变是中性或近中性的（|s| < 0.01%），30–42% 是中度有害的（0.01% < |s| < 1%）[39]。

### 4.4.2 负荷与近期群体历史

Lohmueller 等报道欧洲人群中有害变异的比例高于非洲人群 [19]，但 Simons 等论证有害负荷对近期群体历史不敏感 [20]，Do 等也没有发现欧洲人群清除有害突变的效率更低 [21]。近期瓶颈先改变频率谱，再改变每个基因组的负荷。2015 年的一篇综述强调，估计人类突变负荷依赖于显性度和选择系数分布，而这些参数在当时仍缺乏充分刻画 [67]。

### 4.4.3 其他力量可以模仿它

Akashi 等指出，适应性演化、连锁选择、DFE 变化和弱选择都能解释同样的模式，而且模型对参数敏感 [6]。Ellegren 和 Galtier 综述了物种之间和基因组内部多样性差异的原因 [22]。在 Drosophila melanogaster 中，背景选择解释了 100-kb 尺度上高达 70% 的常染色体多样性变异 [51]，Hill–Robertson 干涉使适应性演化降低了约 27% [49]。在 40 种专性有性生殖真核生物中，选择在普查群体更大的物种中清除了更多连锁中性多样性 [52]。群体历史与纯化选择的联合推断被提出作为演化上恰当的零模型 [48]，而 2022 年的一篇综述强调群体大小变化在 Lewontin 悖论中可能具有重要作用 [54]。

## 4.5 地位与理由

### 4.5.1 地位标签及其理由

**部分验证。** “选择效率随 Ne 增大”这一定性预测反复得到确认 [10, 11, 12, 13]。定量理论则没有：有多少突变是近中性的，取决于假设的 DFE [17, 18]；近期瓶颈对负荷的预测效应在人类数据中没有发现 [20, 21]。图 4.2 说明 DFE 形状为什么重要：在均值固定的伽马 DFE 下，落在近中性带中的突变比例随形状参数成倍变化。

### 4.5.2 什么结果会改变判断

要将地位从“部分验证”提升为“已验证”，需要在同时考虑 DFE、显性度和连锁选择的前提下，表明替代速率、多态比例和突变负荷的定量预测在跨类群中成立 [6, 17, 48, 67]。这包括将遗传漂变与背景选择和 Hill–Robertson 干涉区分开 [49, 51, 52]，并检验基于大样本位点频率谱的 DFE 估计能否在不依赖任意形状假设的情况下预测种间分歧 [41, 43]。相反，与第 4.7.4 节一致，如果在控制突变速率、群体历史和连锁选择后，物种间的 πN/πS–Ne 关系消失 [12, 48, 54]，或者非平衡群体历史足以解释这些模式 [54]，其地位就会下调为“有争议”或“被否定”。

## 4.6 植物、作物与葡萄

### 4.6.1 交配系统

交配系统比较是植物中相当于哺乳类体重比较的天然实验 [9, 13, 14]。玉米自交暴露隐性变异，使其得以被清除 [23]。

### 4.6.2 驯化

Lu 等提出驯化的瓶颈和选择导致水稻中有害突变积累，即“驯化代价” [24]。Moyers 等综述了动物和植物中的证据 [25]，Dwivedi 等讨论了育种中如何识别和去除有害变异，并指出其中一些在驯化种中可能受青睐 [26]。驯化亚洲栽培稻（Oryza sativa）比野生稻 O. rufipogon 多携带约 3–4% 的有害等位基因，且富集在低重组区域，模拟提示向自交的转变可能是主导因素 [69]；犬类驯化瓶颈和品种选择同样增加了有害变异 [66]。

### 4.6.3 克隆作物

在木薯中，驯化瓶颈和克隆繁殖使有害等位基因数增加了 26%，有限的重组使它们无法被清除；育种通过让最严重的隐性突变处于杂合状态来掩蔽它们 [27]。

### 4.6.4 葡萄

栽培葡萄比野生祖先携带更多杂合状态的有害突变，部分原因是克隆繁殖掩蔽了隐性突变 [28]。葡萄中的结构变异面临强纯化选择，尤其是倒位和易位，但在克隆谱系中仍以隐性杂合子的形式积累 [68]。Xiao 等发现过去约 2,000 年间欧洲野生葡萄持续向栽培葡萄发生基因流，其中既有适应性的也有不利的渗入 [29]。在长寿命的克隆作物中，Ne、世代时间以及驯化以来的有性世代数都不同于一年生作物，检验近中性预测之前必须先说明这几个量。

## 4.7 用公开数据检验

### 4.7.1 数据

交配系统或 Ne 不同的近缘物种对的公开重测序数据（例如自交与异交的 Capsella [需补引: public resequencing panel for selfing and outcrossing Capsella]，或野生与栽培葡萄 [30, 31]）。

### 4.7.2 工具

检验使用 0 倍和 4 倍简并位点分类；按群体计算 πN 和 πS（见[附录 B](appendix-b-methods-distances-gene-flow-frequency-spectrum.zh.md)，B.3.1 节）；DFE 推断（polyDFE、fastDFE、DFE-alpha）；SIFT 或 GERP 等有害性预测只作为辅助检查。

### 4.7.3 分析

(1) 计算每个群体的 πN/πS 和 πS。(2) 像 [12] 那样，在物种或群体之间把 log(πN/πS) 对 log(πS) 作图。(3) 分别在有无致死突变类的情况下拟合 DFE [17]。(4) 比较 |Nes| < 1 的位点比例。(5) 在群体历史与纯化选择共同塑造中性变异的情形下，采用群体历史–纯化选择联合推断 [48]。(6) 对克隆作物，比较野生与栽培样本中预测有害变异的衍生等位基因频率谱，并分别报告纯合和杂合计数。脚本 [`scripts/ch04_nearly_neutral_figures.py`](../scripts/ch04_nearly_neutral_figures.py) 计算木村固定概率和伽马 DFE 下的近中性比例（图 4.2）。

### 4.7.4 什么结果会推翻理论

在考虑突变速率和群体历史之后，物种之间 πN/πS 与 Ne 毫无关系。

## 4.8 近年新发现（2015–2026）

### 4.8.1 由数万个基因组推断的适合度效应分布

2007 年的一篇综述指出，有害突变的 DFE 复杂且呈多峰分布，并在不同物种和基因组区域间存在差异 [40]。Kim 等将 Fit∂a∂i 应用于 1,300 名欧洲人（ESP6400）、1,298 名丹麦人（LuCamp）和 432 名欧洲人（1000 Genomes）的位点频率谱，推断出强有害非同义突变（|s| > 0.01）为早期估计的 0.38–0.84 倍，弱有害突变（|s| < 0.001）为早期估计的 1.24–1.43 倍；在两个数据集中，中性点质量加伽马分布比单一伽马分布拟合得更好，提示近中性力量在人类中发挥更大作用 [41]。

在 60,706 个 ExAC 外显子组中，Lek 等发现 3,230 个基因几乎缺乏预测的蛋白截短变异，其中 72% 尚无已确立的疾病表型 [44]。在 gnomAD（125,748 个外显子组和 15,708 个基因组）中，Karczewski 等鉴定出 443,769 个高置信度预测功能缺失变异，并按对失活的耐受度对编码基因进行了排序 [45]。Chen 等利用 76,156 个 gnomAD 基因组构建了全基因组约束图谱，表明编码 DNA 的平均约束强于非编码 DNA，而受约束的非编码区域富集调控元件和复杂性状变异 [46]。Dukler 等将 ExtRaINSIGHT 应用于 71,702 个 gnomAD v3 基因组，估计约 0.4–0.7% 的人类基因组处于极端纯化选择（“超强选择”（ultraselection））之下，意味着每代约有 0.26–0.51 个强有害突变；超强选择在古老 miRNA、神经元蛋白编码基因和剪接位点中很丰富，但在超保守元件中仅处于中等水平 [47]。

Tataru 等在不依赖种间分歧数据的情况下，从非折叠位点频率谱推断出有害加有利的 DFE 和 α，表明忽略有利多态会显著偏倚这两项估计 [43]。然而，在 Booker 的模拟中，高频、轻度有利突变以及有害 DFE 都能被准确恢复，但当有利突变受强选择且稀有时，任一时刻处于分离状态的突变都很少，正选择的强度会被低估 [42]。

### 4.8.2 长期实验中的有利突变与收益递减

2013 年，Wiser 等报道，12 个 Escherichia coli 群体在 50,000 代中的平均适合度似乎无界上升，与他们基于克隆干扰和收益递减上位性模型推导出的幂律一致 [55]。更早之前，2011 年和 2014 年在细菌和酵母中开展的实验报道了收益递减上位性，即有利突变在适合度更高的遗传背景上往往效应更小 [63, 64, 65]。

对 12 个 E. coli 群体在 50,000 代间的 264 个完整基因组的分析表明，保持祖先突变速率的群体支持这样一个模型：大多数固定的突变是有利的，随着适合度上升有利比例下降，而中性突变稳定积累 [57]。对这 12 个群体每隔 500 代进行直至 60,000 代的宏基因组测序发现，尽管适合度增长速率下降，分子演化始终呈现快速适应的信号，每个群体中都有多个有利变异相互竞争，大多数群体自发出现了长期准稳定共存，而且有证据表明，随着上位性和历史偶然性改变不同基因上的选择强度，选择靶点会随时间变化 [56]。2017 年，Lenski 综述了其团队维持超过 25 年、历经 60,000 代的这 12 个 E. coli 群体的适应动态与基因组演化 [61]。

对涵盖病毒、细菌和酵母的微生物演化数据集的重新分析报道了一条普遍的适应能力下降规律，且跨系统特异性很小 [60]。在从同一演化轨迹的不同阶段起始的 E. coli 实验中，Wünsche 等表明，适应能力下降最好由全局负向遗传互作驱动的有利效应值变小来解释，而不是由突变类型的改变来解释 [62]。在 Saccharomyces cerevisiae 中，一项追踪约 500,000 个谱系的研究发现，有利 DFE 既非指数分布也非单调分布，可重复的早期小效应适应会被较罕见的大效应突变淘汰 [58]。在三种环境下历经约 10,000 代的 205 个 S. cerevisiae 群体（124 个单倍体、81 个二倍体）中，Johnson 等同样发现了可重复的适应能力下降、稳定的突变积累、平行演化与历史偶然性，但与 E. coli 不同的是，没有出现长期共存或高度升高的突变速率 [59]。

## 4.9 常见错误

- 把 Ne 与普查群体大小混为一谈；种植面积达数百万公顷的作物，长期 Ne 可能很小。
- 把预测有害的变异当作测得的适合度损失。
- 只用衍生等位基因计数比较群体负荷，而不区分纯合与杂合状态。
- 在利用位点频率谱推断 DFE 和 α 时忽略有利突变对多态数据的贡献，这会显著偏倚两项估计 [43]。
- 在未考虑背景选择或纯化选择的情况下，利用功能元件附近的中性位点推断群体历史，这可能扭曲估计的群体增长速率 [48, 51]。

## 4.10 未解决的问题

### 4.10.1 植物 DFE 是什么形状？一年生与多年生物种之间是否不同？

关于选择效率的比较研究更多集中在动物而非植物，而且 DFE 差异与 Ne 一同影响 πN/πS [12]。在 28 种植物中，寿命和交配系统都在同义多样性中起主要作用；将 πS 按突变速率重新标度后，植物中较弱的 log(πN/πS)–log(πS) 斜率消失，但 DFE 差异仍然对 πN/πS 变异有贡献 [12]。在一年生植物 Eichhornia paniculata 中，向自交的转变伴随推断 DFE 的变化 [14]，而在克隆繁殖作物木薯和葡萄中，隐性有害变异被报道在杂合状态下受到掩蔽 [27, 28, 68]。要解决这一问题，需要来自配对的一年生与多年生植物的匹配全基因组多态与突变速率数据，并用灵活的 DFE 模型进行分析 [需补引: direct DFE comparison between paired annual and perennial plants]。

### 4.10.2 对驯化以来只有很少有性世代的克隆繁殖作物，Ne 意味着什么？

在木薯中，驯化瓶颈和克隆繁殖共同使有害等位基因数增加了 26%，而有限的重组阻止了清除，育种将严重的隐性突变掩蔽在杂合状态中 [27]。在葡萄中，研究报道了驯化前长达 22,000 年的持续群体衰退 [28]、克隆繁殖掩蔽隐性有害 SNP [28] 并使结构变异以隐性杂合子形式积累 [68]，以及来自欧洲野生葡萄的约 2,000 年持续基因流 [29]。此处引用的文献均未定义一个能够同时涵盖所有这些情形的单一有效群体大小。要解决这一问题，需要结合克隆繁殖、罕见有性世代、显性度和渗入的明确理论模型与模拟，并利用野生和栽培克隆作物的定相单倍型数据进行检验 [需补引: theoretical Ne formulation for mixed clonal-sexual crops]。

### 4.10.3 Ne 对 dN/dS 的影响有多少来自连锁选择而不是漂变？

较小的群体大小会降低选择相对于漂变的有效性 [34]，背景选择会降低连锁位点上选择的效率 [51]，而适应性演化、连锁选择、DFE 变化和弱选择往往能解释同样的模式 [6]。在 Drosophila melanogaster 中，背景选择解释了染色体臂上 100-kb 尺度高达 70% 的多样性变异 [51]，Hill–Robertson 干涉使适应性氨基酸替代降低了约 27% [49]。在 40 种专性有性生殖真核生物中，选择在普查群体更大的物种中清除了更多连锁中性多样性 [52]，而时间序列进化–重测序数据显示出可观的短期全基因组选择 [53]。相反，2022 年的一篇综述认为，如果没有其他因素的贡献，直接选择和搭车效应不太可能足以解释 Lewontin 悖论，并强调群体大小变化可能具有重要作用 [54]。要解决这一问题，需要跨物种的比较重组图谱、多态、种间分歧以及群体历史–选择联合推断 [48, 50, 52]。

### 4.10.4 在强有害与中性之间，适合度效应分布的形状如何？

这一中间区域决定了近中性类，但其函数形式仍不确定，且不同研究的估计存在差异 [41]。2007 年的一篇综述指出，有害 DFE 复杂且呈多峰分布 [40]。后续研究得出了不同形式：35 名人类中的模式与尖峰分布一致 [39]，在三个大型欧洲数据集中的两个里点质量加伽马分布比单一伽马分布拟合得更好 [41]，跨动物类群的伽马分布加致死突变类 [17]，以及用于人类与 Drosophila 比较的 Fisher 几何模型 [18]。来自 71,702 个人类基因组的数据被用来估计约 0.4–0.7% 的基因组处于超强选择之下 [47]，而强选择的罕见有利突变可能难以从非折叠位点频率谱中检出 [42]。要解决这一问题，需要大样本、连锁位点数据以及有害–有利联合推断 [41, 42, 43]。

### 4.10.5 有效群体大小如何沿基因组变化，近中性区是否随之移动？

由于近中性的范围取决于受连锁受选择位点影响的有效群体大小 [4]，且选择意味着 Ne 沿基因组变化 [34]，近中性边界（|Ne·s| 约为 1）应当沿染色体移动。在 Drosophila melanogaster 中，背景选择塑造了包括长内含子和基因间区在内的常染色体多样性 [51]，适应性替代与重组呈正相关、与基因密度呈负相关 [49]。有害变异在亚洲栽培稻的低重组区域富集 [69]，在玉米自交过程中于高重组区域被更快清除 [23]。然而，重组图谱会随时间变化，从而在过去与现在之间改变局部背景选择效应 [51]，非平衡群体历史也使推断变得复杂 [48, 54]。要解决这一问题，需要在多个类群的基因组窗口上结合高分辨率重组图谱与群体历史–选择联合模型 [48, 51, 52]。

### 4.10.6 群体大小与选择效率的关系在植物和动物中是否相同？

在 34 种动物和 28 种植物中，log(πN/πS) 随 log(πS) 线性下降，但将 πS 按突变速率重新标度后，植物中较弱的斜率消失，这似乎反映了长寿命植物较高的突变速率 [12]。在动物中，一项研究发现寿命和繁殖体大小最能解释物种间 πS 的变异 [12]，另一项研究发现与亲代投资相关的性状预测了 76 种非模式物种的多样性 [38]；在植物中，寿命和交配系统都起主要作用 [12]。在适应方面，2012 年对 13 对真核生物物种的分析发现了正的 ωa–Ne 相关性 [36]，而 2020 年对来自十个类群的 50 种动物的研究发现了依赖时间尺度的关系：在亲缘关系较近的低 θ 类群中 ωa 与 θ 呈正相关，但在更大的分类尺度上则不然 [50]。2012 年，Leffler 等将“什么决定物种内遗传多样性”这一问题描述为尚未解决，并主张重新关注它 [37]。要完成这一比较，需要与动物研究相匹配的同质化植物数据集以及直接突变速率估计 [12, 50]。

## 图

![图 4.1](../figures/ch04/published/galtier2016_fig3.png)

**图 4.1.** 物种中性遗传多样性对蛋白质分化参数的影响。每个点为一对物种（蓝：脊椎动物；绿：无脊椎动物）。a：非适应性速率；b：非同义/同义比；c：适应性速率；d：适应性非同义替代的比例。横轴：焦点物种的同义杂合度。原样转载自 Galtier N (2016) Adaptive protein evolution in animals and the effective population size hypothesis. *PLoS Genetics* 12:e1005774, Figure 3. https://doi.org/10.1371/journal.pgen.1005774。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 4.2](../figures/ch04/fig04_2_fixation_and_dfe.png)

**图 4.2.** (a) 新突变的相对固定概率 S/(1−e^−S)，S = 4Ns；阴影为 |S| < 1。(b) gamma DFE（形状 0.2 和 0.4，平均 |s| = 0.01）下 |4Ns| < 1 的新突变比例随 Ne 的变化。计算值；由 [`scripts/ch04_nearly_neutral_figures.py`](../scripts/ch04_nearly_neutral_figures.py) 生成。

## 参考文献

1. Ohta T (1972) Population size and rate of evolution. *Journal of Molecular Evolution* 1:305-314. https://doi.org/10.1007/BF01653959
2. Ohta T (1973) Slightly deleterious mutant substitutions in evolution. *Nature* 246:96-98. https://doi.org/10.1038/246096a0
3. Ohta T (1992) The Nearly Neutral Theory of Molecular Evolution. *Annual Review of Ecology and Systematics* 23:263-286. https://doi.org/10.1146/annurev.es.23.110192.001403
4. Ohta T (2002) Near-neutrality in evolution of genes and gene regulation. *Proceedings of the National Academy of Sciences* 99:16134-16137. https://doi.org/10.1073/pnas.252626899
5. Ohta T, Gillespie JH (1996) Development of Neutral and Nearly Neutral Theories. *Theoretical Population Biology* 49:128-142. https://doi.org/10.1006/tpbi.1996.0007
6. Akashi H, Osada N, Ohta T (2012) Weak Selection and Protein Evolution. *Genetics* 192:15-31. https://doi.org/10.1534/genetics.112.140178
7. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
8. Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
9. Glémin S (2007) Mating Systems and the Efficacy of Selection at the Molecular Level. *Genetics* 177:905-916. https://doi.org/10.1534/genetics.107.073601
10. Popadin K, Polishchuk LV, Mamirova L, et al. (2007) Accumulation of slightly deleterious mutations in mitochondrial protein-coding genes of large versus small mammals. *Proceedings of the National Academy of Sciences* 104:13390-13395. https://doi.org/10.1073/pnas.0701256104
11. Galtier N (2016) Adaptive Protein Evolution in Animals and the Effective Population Size Hypothesis. *PLOS Genetics* 12:e1005774. https://doi.org/10.1371/journal.pgen.1005774
12. Chen J, Glémin S, Lascoux M (2017) Genetic Diversity and the Efficacy of Purifying Selection across Plant and Animal Species. *Molecular Biology and Evolution* 34:1417-1428. https://doi.org/10.1093/molbev/msx088
13. Qiu S, Zeng K, Slotte T, et al. (2011) Reduced Efficacy of Natural Selection on Codon Usage Bias in Selfing Arabidopsis and Capsella Species. *Genome Biology and Evolution* 3:868-880. https://doi.org/10.1093/gbe/evr085
14. Arunkumar R, Ness RW, Wright SI, et al. (2015) The Evolution of Selfing Is Accompanied by Reduced Efficacy of Selection and Purging of Deleterious Mutations. *Genetics* 199:817-829. https://doi.org/10.1534/genetics.114.172809
15. Slotte T, Hazzouri KM, Ågren JA, et al. (2013) The Capsella rubella genome and the genomic consequences of rapid mating system evolution. *Nature Genetics* 45:831-835. https://doi.org/10.1038/ng.2669
16. Wright SI, Andolfatto P (2008) The Impact of Natural Selection on the Genome: Emerging Patterns in Drosophila and Arabidopsis. *Annual Review of Ecology, Evolution, and Systematics* 39:193-213. https://doi.org/10.1146/annurev.ecolsys.39.110707.173342
17. Galtier N, Rousselle M (2020) How Much Does Ne Vary Among Species? *Genetics* 216:559-572. https://doi.org/10.1534/genetics.120.303622
18. Huber CD, Kim BY, Marsden CD, et al. (2017) Determining the factors driving selective effects of new nonsynonymous mutations. *Proceedings of the National Academy of Sciences* 114:4465-4470. https://doi.org/10.1073/pnas.1619508114
19. Lohmueller KE, Indap AR, Schmidt S, et al. (2008) Proportionally more deleterious genetic variation in European than in African populations. *Nature* 451:994-997. https://doi.org/10.1038/nature06611
20. Simons YB, Turchin MC, Pritchard JK, et al. (2014) The deleterious mutation load is insensitive to recent population history. *Nature Genetics* 46:220-224. https://doi.org/10.1038/ng.2896
21. Do R, Balick D, Li H, et al. (2015) No evidence that selection has been less effective at removing deleterious mutations in Europeans than in Africans. *Nature Genetics* 47:126-131. https://doi.org/10.1038/ng.3186
22. Ellegren H, Galtier N (2016) Determinants of genetic diversity. *Nature Reviews Genetics* 17:422-433. https://doi.org/10.1038/nrg.2016.58
23. Roessler K, Muyle A, Diez CM, et al. (2019) The genome-wide dynamics of purging during selfing in maize. *Nature Plants* 5:980-990. https://doi.org/10.1038/s41477-019-0508-7
24. Lu J, Tang T, Tang H, et al. (2006) The accumulation of deleterious mutations in rice genomes: a hypothesis on the cost of domestication. *Trends in Genetics* 22:126-131. https://doi.org/10.1016/j.tig.2006.01.004
25. Moyers BT, Morrell PL, McKay JK (2018) Genetic Costs of Domestication and Improvement. *Journal of Heredity* 109:103-116. https://doi.org/10.1093/jhered/esx069
26. Dwivedi SL, Heslop-Harrison P, Spillane C, et al. (2023) Evolutionary dynamics and adaptive benefits of deleterious mutations in crop gene pools. *Trends in Plant Science* 28:685-697. https://doi.org/10.1016/j.tplants.2023.01.006
27. Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845
28. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
29. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
30. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
31. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
32. Kimura M (1979) Model of effectively neutral mutations in which selective constraint is incorporated. *Proceedings of the National Academy of Sciences* 76:3440-3444. https://doi.org/10.1073/pnas.76.7.3440
33. Gillespie JH (1999) The Role of Population Size in Molecular Evolution. *Theoretical Population Biology* 55:145-156. https://doi.org/10.1006/tpbi.1998.1391
34. Charlesworth B (2009) Effective population size and patterns of molecular evolution and variation. *Nature Reviews Genetics* 10:195-205. https://doi.org/10.1038/nrg2526
35. Lanfear R, Kokko H, Eyre-Walker A (2014) Population size and the rate of evolution. *Trends in Ecology & Evolution* 29:33-41. https://doi.org/10.1016/j.tree.2013.09.009
36. Gossmann TI, Keightley PD, Eyre-Walker A (2012) The Effect of Variation in the Effective Population Size on the Rate of Adaptive Molecular Evolution in Eukaryotes. *Genome Biology and Evolution* 4:658-667. https://doi.org/10.1093/gbe/evs027
37. Leffler EM, Bullaughey K, Matute DR, et al. (2012) Revisiting an Old Riddle: What Determines Genetic Diversity Levels within Species? *PLoS Biology* 10:e1001388. https://doi.org/10.1371/journal.pbio.1001388
38. Romiguier J, Gayral P, Ballenghien M, et al. (2014) Comparative population genomics in animals uncovers the determinants of genetic diversity. *Nature* 515:261-263. https://doi.org/10.1038/nature13685
39. Boyko AR, Williamson SH, Indap AR, et al. (2008) Assessing the Evolutionary Impact of Amino Acid Mutations in the Human Genome. *PLoS Genetics* 4:e1000083. https://doi.org/10.1371/journal.pgen.1000083
40. Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
41. Kim BY, Huber CD, Lohmueller KE (2017) Inference of the Distribution of Selection Coefficients for New Nonsynonymous Mutations Using Large Samples. *Genetics* 206:345-361. https://doi.org/10.1534/genetics.116.197145
42. Booker TR (2020) Inferring Parameters of the Distribution of Fitness Effects of New Mutations When Beneficial Mutations Are Strongly Advantageous and Rare. *G3 Genes|Genomes|Genetics* 10:2317-2326. https://doi.org/10.1534/g3.120.401052
43. Tataru P, Mollion M, Glémin S, et al. (2017) Inference of Distribution of Fitness Effects and Proportion of Adaptive Substitutions from Polymorphism Data. *Genetics* 207:1103-1119. https://doi.org/10.1534/genetics.117.300323
44. Exome Aggregation Consortium, Lek M, Karczewski KJ, et al. (2016) Analysis of protein-coding genetic variation in 60,706 humans. *Nature* 536:285-291. https://doi.org/10.1038/nature19057
45. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
46. Chen S, Francioli LC, Goodrich JK, et al. (2024) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0
47. Dukler N, Mughal MR, Ramani R, et al. (2022) Extreme purifying selection against point mutations in the human genome. *Nature Communications* 13:4312. https://doi.org/10.1038/s41467-022-31872-6
48. Johri P, Charlesworth B, Jensen JD (2020) Toward an Evolutionarily Appropriate Null Model: Jointly Inferring Demography and Purifying Selection. *Genetics* 215:173-192. https://doi.org/10.1534/genetics.119.303002
49. Castellano D, Coronado-Zamora M, Campos JL, et al. (2016) Adaptive Evolution Is Substantially Impeded by Hill–Robertson Interference in Drosophila. *Molecular Biology and Evolution* 33:442-455. https://doi.org/10.1093/molbev/msv236
50. Rousselle M, Simion P, Tilak MK, et al. (2020) Is adaptation limited by mutation? A timescale-dependent effect of genetic diversity on the adaptive substitution rate in animals. *PLOS Genetics* 16:e1008668. https://doi.org/10.1371/journal.pgen.1008668
51. Comeron JM (2014) Background Selection as Baseline for Nucleotide Variation across the Drosophila Genome. *PLoS Genetics* 10:e1004434. https://doi.org/10.1371/journal.pgen.1004434
52. Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural Selection Constrains Neutral Diversity across A Wide Range of Species. *PLOS Biology* 13:e1002112. https://doi.org/10.1371/journal.pbio.1002112
53. Buffalo V, Coop G (2020) Estimating the genome-wide contribution of selection to temporal allele frequency change. *Proceedings of the National Academy of Sciences* 117:20672-20680. https://doi.org/10.1073/pnas.1919039117
54. Charlesworth B, Jensen JD (2022) How Can We Resolve Lewontin’s Paradox? *Genome Biology and Evolution* 14:evac096. https://doi.org/10.1093/gbe/evac096
55. Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
56. Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
57. Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
58. Levy SF, Blundell JR, Venkataram S, et al. (2015) Quantitative evolutionary dynamics using high-resolution lineage tracking. *Nature* 519:181-186. https://doi.org/10.1038/nature14279
59. Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10:e63910. https://doi.org/10.7554/elife.63910
60. Couce A, Tenaillon OA (2015) The rule of declining adaptability in microbial evolution experiments. *Frontiers in Genetics* 6:99. https://doi.org/10.3389/fgene.2015.00099
61. Lenski RE (2017) Experimental evolution and the dynamics of adaptation and genome evolution in microbial populations. *The ISME Journal* 11:2181-2194. https://doi.org/10.1038/ismej.2017.69
62. Wünsche A, Dinh DM, Satterwhite RS, et al. (2017) Diminishing-returns epistasis decreases adaptability along an evolutionary trajectory. *Nature Ecology & Evolution* 1:0061. https://doi.org/10.1038/s41559-016-0061
63. Khan AI, Dinh DM, Schneider D, et al. (2011) Negative Epistasis Between Beneficial Mutations in an Evolving Bacterial Population. *Science* 332:1193-1196. https://doi.org/10.1126/science.1203801
64. Chou HH, Chiu HC, Delaney NF, et al. (2011) Diminishing Returns Epistasis Among Beneficial Mutations Decelerates Adaptation. *Science* 332:1190-1192. https://doi.org/10.1126/science.1203799
65. Kryazhimskiy S, Rice DP, Jerison ER, et al. (2014) Global epistasis makes adaptation predictable despite sequence-level stochasticity. *Science* 344:1519-1522. https://doi.org/10.1126/science.1250939
66. Marsden CD, Ortega-Del Vecchyo D, O’Brien DP, et al. (2016) Bottlenecks and selective sweeps during domestication have increased deleterious genetic variation in dogs. *Proceedings of the National Academy of Sciences* 113:152-157. https://doi.org/10.1073/pnas.1512501113
67. Henn BM, Botigué LR, Bustamante CD, et al. (2015) Estimating the mutation load in human genomes. *Nature Reviews Genetics* 16:333-343. https://doi.org/10.1038/nrg3931
68. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
69. Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution* msw296. https://doi.org/10.1093/molbev/msw296
