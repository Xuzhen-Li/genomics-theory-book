# 第 12 章 渐渗与杂交物种形成

**地位：渐渗已验证；同倍体杂交物种形成部分验证。** 基因组数据表明物种间基因流很常见，渐渗的等位基因可以是适应性的，如藏族人的 EPAS1、Heliconius 的拟态基因和玉米的高地适应；同时，大量渐渗祖先成分会被选择清除。杂交也可以产生新物种，在植物中以异源多倍化最为明确；不改变倍性的杂交物种形成只在少数案例中有强证据，如野生向日葵和意大利麻雀。

本仓库相关条目：[introgression-hybrid-swarm](../../theories/introgression-hybrid-swarm/THEORY.md)、[rieseberg-complementary-gene-hybrid-speciation](../../theories/rieseberg-complementary-gene-hybrid-speciation/THEORY.md)、[hybrid-zone-dynamics](../../theories/hybrid-zone-dynamics/THEORY.md)、[barton-hybrid-sink-barrier](../../theories/barton-hybrid-sink-barrier/THEORY.md)、[bateson-dobzhansky-muller-incompatibilities](../../theories/bateson-dobzhansky-muller-incompatibilities/THEORY.md)、[allopolyploidy-secondary-polyploidy](../../theories/allopolyploidy-secondary-polyploidy/THEORY.md)。

## 12.1 内容与历史

### 12.1.1 理论的陈述

渐渗是指等位基因通过杂交和反复回交从一个物种或群体进入另一个物种或群体。Abbott 等描述了杂交对物种形成的相反作用：它可以通过基因流减缓或逆转分化，可以通过适应性渐渗加速分化，也可以通过异源多倍化几乎瞬间产生一个物种 [2]。Harrison 和 Larson 强调物种边界是半透性的，基因交换在基因组上各处不同 [3]。许多近缘物种类群具有网状系统发育，近期的基因组分析已在许多昆虫、脊椎动物以及微生物和植物中表明了这一点；在多细胞真核生物中，近缘物种间的杂交和渐渗在破坏严格树状的系统发育方面可能比水平基因转移更重要，而且可能影响生命之树的各个部分，而不仅是末端的近期物种 [39]。全基因组研究已在哺乳动物、鸟类、鱼类、真菌和昆虫等多样化的类群中记录了古老杂交，并在越来越多的系统中记录了适应性渐渗，尽管表明渐渗区域具有适应性功能仍然困难 [40]。

### 12.1.2 历史与关键论文

植物学家长期认为杂交（尤其是随后发生染色体加倍，即异源多倍化）是新物种的重要来源，而在动物中杂交被认为不重要；Mallet 总结了新的遗传证据，表明不伴随多倍化的杂交物种形成在植物和动物中都比想象的更常见 [1]。全基因组渐渗检验来自人类进化研究。尼安德特人基因组序列表明，尼安德特人与现代欧亚人共享的变异多于与撒哈拉以南非洲人共享的，意味着曾有基因流进入非洲以外人群的祖先 [4]。Green 等用两种不一致位点模式 ABBA 和 BABA 的计数定义了 D，并估计现代非洲以外人群基因组的 1–4% 来自尼安德特人 [4]。对有序组合 (P1, P2, P3, O)，D = (nABBA − nBABA) / (nABBA + nBABA)；ABBA 是 P2 与 P3 共享衍生等位基因、P1 携带祖先等位基因的模式，BABA 是 P1 与 P3 共享衍生等位基因的模式（图 12.3） [4, 5]。Durand 等推导了 D 统计量的期望，它比较四分类群树中两种不一致的基因树 ABBA 和 BABA；它对祖先群体大小不敏感，但假设祖先群体随机交配 [5]。Patterson 等把这些统计量和相关的 f 统计量发布为 ADMIXTOOLS，其中包括 f4 比值：在给定系统发育下，用两个 f4 统计量之比估计混合比例 [6]。2014 年，Sankararaman 等在 1,004 个现代人类基因组中系统地推断了尼安德特人单倍型，报道在高频区域富集角蛋白丝基因，而在尼安德特人祖先成分减少的区域富集基因，意味着存在清除尼安德特人遗传物质的选择 [26]。到 2015 年，Racimo 等综述了用于检测现代人类基因组中古人类渐渗片段并检验其是否受到正选择的统计方法，指出有越来越多证据表明有益的古人类变异可能加速了适应 [37]。

## 12.2 预测

### 12.2.1 基因树不对称

没有基因流时，不完全谱系分选使 ABBA 和 BABA 位点模式同样常见；P3 与 P2 之间的基因流造成 ABBA 过量，因此 D > 0（图 12.2） [5]。Patterson 的 D 是对这种不对称的全基因组检验。相关的 fd 统计量估计一个窗口中的渐渗比例，是扫描渐渗位点时更合适的统计量（图 12.3） [17]。

### 12.2.2 选择对渐渗祖先成分的分选

如果外来等位基因在新背景中常常有害，渐渗祖先成分应在低重组区和受选择基因附近减少 [7, 8]。重组稀少时，外来等位基因会与连锁的有害等位基因一起被清除，因此保留下来的渐渗祖先成分应在重组率高的地方更常见（图 12.4） [7, 62]。如果其中一些是适应性的，它们应在有利的地方上升到高频，例如沿环境梯度（图 12.1） [9]。渐变群与杂交区如何作为基因流屏障发挥作用见[第 12b 章](12b-clines-tension-zones-gene-flow-barriers.zh.md)。

### 12.2.3 杂交物种形成

一个同倍体杂交物种应携带亲本基因组的镶嵌，与两个亲本都有生殖隔离，且这种隔离源于杂交 [10]。

## 12.3 支持证据

### 12.3.1 人类中的古人类渐渗

藏族人携带一个与高海拔适应有关的 EPAS1 单倍型，它来自丹尼索瓦人或其相关群体；其模式使不完全谱系分选成为不太可能的解释 [11]。候选区域是 EPAS1 上一段 32.7 kb 的序列。一个五位点基序 AGGAA 与丹尼索瓦人单倍型一致，在该研究测序的 40 名藏族人中常见，在同一研究的 40 名汉族个体中未出现，在全球样本中也几乎不存在 [11]。这一藏族人 EPAS1 单倍型来自东亚特有的丹尼索瓦人渐渗事件，在正选择发生前的很长时间内处于选择上中性状态，正选择的发生可能与末次盛冰期后人类在青藏高原的永久定居同时期 [38]。

### 12.3.2 Heliconius 的拟态

三个共拟态物种 H. melpomene、H. timareta 和 H. elevatus 在控制拟态斑纹的两个区域交换了基因 [12]。在二十个 Heliconius 基因组组装中，基因流掩盖了基因组大部分区域上的古老演化关系；渐渗位点在低重组区和基因丰富区占比偏低，与清除那些和不相容位点连锁的外来等位基因相一致 [62]。

### 12.3.3 动物总体情况

Hedrick 比较了适应性渐渗与新突变和现存变异，列举了 MHC 基因、小鼠的抗药性、狼的黑色毛色和达尔文雀的喙性状等例子 [13]。Edelman 和 Mallet 得出结论，渐渗是适应的重要变异来源，在物种扩张分布区或面对环境变化时尤其如此 [14]。

### 12.3.4 针对渐渗的选择

Schumer 等在三个剑尾鱼杂交群体的 690 个个体中推断了祖先成分。在这三个群体中，来自次要亲本的祖先成分都在高重组、受选择位点较少的区域更常见，人类与古人类的混合中也有同样的模式 [7]。模拟表明仅有害变异就能产生这种相关，且混合可以暂时降低小群体的负荷 [8]。利用对尼安德特人近交程度和突变适合度效应的估计，Harris 和 Nielsen 推断尼安德特人的平均适合度比人类至少低 40%，这预测了基因附近尼安德特人渐渗的减少，而无需引入上位效应 [33]。

### 12.3.5 同倍体杂交物种

连锁图谱显示，杂交向日葵 Helianthus anomalus 相对于其亲本 H. annuus 和 H. petiolaris 发生了广泛的基因组重排，包括亲本已有的结构差异以及与杂交物种形成相关的重排 [64]。在野生向日葵中，生活在最极端生境的物种是古老的杂种，它们的大部分性状差异可由合成杂种中的互补基因作用重现，且涉及相同的亲本染色体片段组合 [15]。这三个杂交物种是沙丘上的 H. anomalus、荒漠地面的 H. deserticola 和盐沼中的 H. paradoxus [15]。意大利麻雀的基因组是两个亲本物种的镶嵌，新的分化集中在 Z 染色体和区分物种的性状相关基因上 [16]。在达尔文雀中，一只跨岛迁徙个体与本地物种交配，形成了一个能自我延续且与两个亲本均存在生殖隔离的杂交群体 [43]。这只迁徙个体来自 Española 岛，是雄性 Geospiza conirostris，距 Daphne Major 超过 100 km；该谱系从第二代起内繁交配，并在三个世代内建立了生殖隔离 [43]。遗传标记也支持把亚马孙地区的金冠娇鹟解释为一种鸟类杂交物种 [44]。

## 12.4 反面证据与难点

### 12.4.1 杂交物种形成很少得到强支持

Schumer、Rosenthal 和 Andolfatto 提出了同倍体杂交物种形成的判据，并得出结论：杂交虽然常见，但其在物种形成中起作用的强证据只限于少数案例 [10]。

### 12.4.2 D 不是渐渗图谱

在小的基因组窗口中，D 在有效群体小的地方偏高，因此其离群值聚集在低多样性区；相关的 ƒd 统计量更适合定位渐渗位点 [17]。Martin、Davey 和 Jiggins 把 fd 定义为 fd = S(P1, P2, P3, O) / S(P1, PD, PD, O)，其中 S 是 D 的分子，PD 是该位点上衍生等位基因频率更高的 P2 或 P3；与窗口 D 不同，fd 不会仅仅因为多样性低而偏高（图 12.3） [17]。祖先群体结构也会使 D 升高 [5]。一项敏感性分析表明，D 主要取决于按分化以来世代数缩放的群体大小，作者建议在群体大小相对于枝长较大时，仅在持审慎保留态度的前提下使用该统计量 [42]。

### 12.4.3 中性或有害的渐渗

大量渐渗祖先成分被选择清除 [7]，渐渗片段可能携带有害变异或降低产量 [18, 19]。

### 12.4.4 区分渐渗与共同祖先

共享单倍型可能来自不完全谱系分选；检验需要单倍型长度、分化或明确的模型 [11, 17]。

## 12.5 地位与理由

### 12.5.1 地位标签及其理由

**渐渗：已验证。同倍体杂交物种形成：部分验证。** 物种间基因流已在许多类群中被多种独立方法检测到 [4, 12, 14]，适应性渐渗有功能和环境证据支持 [9, 11]。不伴随多倍化的杂交物种形成只在少数系统中满足严格判据 [10, 15, 16]。

### 12.5.2 什么结果会改变判断

确认同倍体杂交物种形成需要亲本祖先成分的镶嵌、与两个亲本之间的生殖隔离，以及杂交导致该隔离的证据 [10]。全基因组综述指出，已有数起新的同倍体杂交物种形成事件见诸报道，但确定它们在自然界中的频率仍然具有挑战性 [40]。鸟类研究补充了达尔文雀中一个有系谱记录且生殖隔离的谱系 [43]，以及具有独特金色炫耀冠羽的金冠娇鹟 [44]。HyDe-CNN 可在允许连锁位点的情况下在候选杂交情景之间进行选择；它在溯祖模拟数据上完成训练和测试，并应用于 Heliconius 蝴蝶 [45]。在多样化的演化支中发现更多同时满足全部三项判据的系统，可能有助于提升同倍体杂交物种形成的地位评级，而只有当祖先群体结构和不完全谱系分选能够解释跨类群的基因流信号时，渐渗才会失去“已验证”的评级。

## 12.6 植物、作物与葡萄

### 12.6.1 植物

Suarez-Gonzalez、Lexer 和 Cronk 认为，植物中的适应性渐渗研究应结合渐渗、选择、表型和适合度四类证据，而后两类很少被测量 [20]。在奥地利阿尔卑斯山蛇纹岩土壤上的同源四倍体 Arabidopsis arenosa 中，若干带有选择性扫荡信号的等位基因看来是从 A. lyrata 渐渗而来 [65]。在 Populus trichocarpa 中，第 15 号染色体的一个端粒区域携带 P. balsamifera 祖先成分，并含有局部适应的候选基因，包括 PRR5 和 COMT1 [66]。Burgarella 等指出，尽管遗传变异性降低，大多数作物仍与野生近缘种交换等位基因，并认为筛选栽培基因库中已有的野生渐渗可能会发掘出与作物适应环境变化相关的多样性 [58]。

### 12.6.2 玉米

Hufford 等用来自九个同域玉米–mexicana 群体的 189 个个体，发现除杂交不亲和位点和驯化位点附近外，两个方向都有渐渗，并有证据提示高地玉米中有适应性的 mexicana 等位基因 [21]。Calfee 等发现玉米中的 mexicana 祖先成分大多在 1,000 多代以前进入，在低重组区和驯化基因附近减少，并随海拔升高而增加（图 12.1） [9]。Yang 等把现代玉米追溯到驯化开始约 4,000 年后，古代玉米与 mexicana 在墨西哥高地的混合 [22]。mexicana 渐渗也降低了高地玉米中有害等位基因的比例 [23]。具体的高地 mexicana 渐渗包括改变光合作用和叶绿体生理基因表达的 13 Mb 倒位 Inv4m [55]，以及调节磷脂酰胆碱水平并部分通过提早开花产生适应性效应的磷脂酶基因 HPC1 [56]。

### 12.6.3 向日葵

野生渐渗给栽培向日葵带来了 3,000 多个新基因，降低了编码序列中的负荷，但大多降低了产量和品质；来自亲缘较远物种的渐渗更常是有害的 [19]。

### 12.6.4 葡萄

Myles 等发现栽培葡萄进入欧洲时有来自当地野生葡萄的渐渗 [24]。Dong 等用 3,525 份材料推断，葡萄驯化大约在 1.1 万年前于西亚和高加索同时发生，而西亚驯化的葡萄在向欧洲扩散时与古老的西部野生生态型发生了渐渗 [25]。TreeMix 推断出一条从西部野生生态型 Syl-W 指向欧洲酿酒葡萄类群祖先群体的迁移边，估计权重为 0.114，以及另一条指向西欧酿酒葡萄类群的迁移边，权重为 0.292 [25]。Xiao 等发现过去约 2,000 年中欧洲野生葡萄持续向酿酒葡萄发生基因流；渐渗区富集芳香相关基因，但也提高了有害负担 [18]。由于葡萄品种以克隆方式繁殖，一个广泛种植品种中的渐渗片段在该品种被种植期间一直被不经重组地复制。这两项研究在驯化事件次数上存在分歧：一项对 204 个 Vitis vinifera 基因组的分析支持在西亚发生单次驯化，随后发生了来自欧洲野生群体的大量且广泛的渐渗 [57]。尽管存在强烈的纯化选择，结构变异仍会在以克隆方式繁殖的葡萄谱系中以隐性杂合子的形式积累 [50]。

## 12.7 用公开数据检验

### 12.7.1 数据

检验需要至少三个内类群和一个外类群的全基因组，例如玉米、mexicana 和 parviglumis 加 Tripsacum，或栽培葡萄、欧洲野生葡萄和亚洲野生葡萄加另一个葡萄属物种 [9, 18]。

### 12.7.2 工具

分析中，D 和 f 统计量可用 ADMIXTOOLS [6]；窗口 ƒd 可用 Dsuite 或 ABBABABAwindows [17]；局部祖先推断可用 ELAI、Ancestry_HMM 或 RFMix 等工具；零模型可用 msprime 模拟。

### 12.7.3 分析

(1) 计算全基因组 D 并用分块刀切法估计标准误 [5]。(2) 用 ƒd 或局部祖先而不是窗口 D 定位渐渗区 [17]。(3) 检验渐渗祖先成分是否与重组率和基因密度相关 [7, 9]。(4) 对候选适应性渐渗，要求它在受体中高频、单倍型长，并与环境或表型有联系 [20]。脚本 [`scripts/ch12_introgression_figures.py`](../scripts/ch12_introgression_figures.py) 模拟不完全谱系分选和基因流下的 D（图 12.2）。ABBA–BABA 模式和 fd 的分母由图脚本 [`scripts/fig12_3_abba_baba_fd.py`](../scripts/fig12_3_abba_baba_fd.py) 绘制（图 12.3）。重组屏障由图脚本 [`scripts/fig12_4_recombination_barrier.py`](../scripts/fig12_4_recombination_barrier.py) 绘制（图 12.4）。

### 12.7.4 什么结果会推翻这一理论

对渐渗而言，如果在所有被认为存在基因流的案例中，一旦对祖先结构和速率变异建模，D 统计量都变为零，该理论就会被推翻。如果候选杂种谱系与其亲本之间没有生殖隔离，杂交物种形成就会不成立。

## 12.8 近年新发现（2015–2026）

### 12.8.1 现代人类中古人类渐渗图谱

2014 年，一项涵盖 1,004 名现代人类的尼安德特人单倍型图谱报道了高频区域中角蛋白丝基因的富集、疾病风险等位基因，以及 X 染色体上尼安德特人祖先成分约五倍的减少 [26]。Vernot 等对包括 35 名美拉尼西亚群岛个体在内的全球古人类序列进行了调查，在所有受检的非非洲基因组中都发现了尼安德特人 DNA，但仅在美拉尼西亚人中发现显著的丹尼索瓦人祖先成分，提示曾发生多次尼安德特人杂交事件和一次丹尼索瓦人杂交事件 [27]。在来自 120 个群体的 257 个高覆盖度基因组（其中包括 20 名大洋洲人）中，Sankararaman 等发现大洋洲人中的丹尼索瓦人片段平均长于尼安德特人片段（p = 0.00004），意味着丹尼索瓦人混合发生得更近，同时南亚人中的丹尼索瓦人祖先成分高于模型预期（p = 0.0013） [28]。这两种祖先成分在基因附近、X 染色体上以及睾丸表达基因附近均有所减少（丹尼索瓦人 p = 1.2 × 10⁻⁷ 至 3.2 × 10⁻⁷；尼安德特人 p = 2.2 × 10⁻³ 至 2.9 × 10⁻³），提示男性生育力下降可能是分化超过 50 万年的人类群体混合的普遍特征 [28]。相比之下，一项对 5,639 个欧亚和大洋洲基因组开展的不依赖古人类参照序列的分析，在东亚、南亚人群和巴布亚人中发现了丹尼索瓦人祖先成分，包含与阿尔泰丹尼索瓦人相似度不同的两个组分，表明至少发生过两次混合事件 [29]。在不依赖现代参照群体的情况下将 IBDmix 应用于 2,504 名多样化个体，揭示了非洲个体中存在比先前认为更强的尼安德特人祖先成分，这可由主要来自欧洲人祖先的回迁以及早期人类向尼安德特人的基因流来解释 [30]。在跨越过去 5 万年的 300 多个基因组中，Iasi 等将绝大多数尼安德特人基因流归因于 5.05 万至 4.35 万年前一段共同的持续时期，随后迅速发生了大部分正选择和负选择 [31]。

### 12.8.2 机器学习检测渐渗片段

Schrider 和 Kern 将监督式机器学习综述为计算群体基因组学的新范式，指出其应用在性能上优于竞争方法，并认为该方法仍未得到充分利用 [46]。为了定位渐渗位点，Schrider 等开发了 FILET (Finding Introgressed Loci via Extra-Trees)，它结合两个群体的汇总统计量，比竞争方法具有更高的检验效能，且在大多数情况下能够推断供体和受体方向 [47]。应用于异交二倍体 Drosophila sechellia 和 D. simulans 基因组时，FILET 支持可观的近期渐渗，其中一些可能具有适应性，且主要方向是从 D. simulans 到 D. sechellia [47]。针对适应性渐渗，Gower 等利用来自供体、受体和相关非渐渗群体的模拟基因型矩阵训练了卷积神经网络（CNN），无需指定解析性的等位基因频率模型，即可将适应性渐渗与中性和选择性扫荡区分开来 [48]。他们的 CNN 在模拟数据上即使对于未定相基因组也达到了 95% 的准确率，在杂种优势下仅适度下降，并作为概念验证应用于已定相和未定相的人类数据集，以检测适应性渐渗候选区域 [48]。为了在四分类群检验 (((P1, P2), P3), Out) 中考虑连锁位点，Blischak、Barker 和 Gutenkunst 开发了 HyDe-CNN，在窗口化的成对核苷酸分化度（dXY）矩阵上使用 CNN；经溯祖模拟训练后，它在宽广的参数空间内准确选择了杂交模型，并应用于 Heliconius 蝴蝶 [45]。Mondal、Bertranpetit 和 Lao 将深度学习与近似贝叶斯计算相结合，推断了欧亚群体历史，并发现证据支持所有亚洲和大洋洲群体中存在第三次古人类渐渗，其来源与尼安德特人–丹尼索瓦演化支相关，或较早地从丹尼索瓦谱系分化而出 [49]。

### 12.8.3 作物及其野生近缘种中的渐渗与结构变异

在葡萄中，对杂合的霞多丽基因组的组装表明，有七分之一的基因因结构变异（SV）而呈半合子状态；与野生祖先的群体比较表明，针对 SV（尤其是倒位和易位）存在强烈的纯化选择 [50]。SV 仍会在以克隆方式繁殖的葡萄谱系中以隐性杂合子的形式积累，并标记野生与栽培种分化的离群区域，包括位于性别决定位点和浆果颜色位点的独立大型复杂倒位 [50]。在野生向日葵中，对 Helianthus annuus、H. petiolaris 和 H. argophyllus 共 1,506 个个体的重测序识别出 37 个非重组单倍型区块（1–100 Mbp），它们频繁与 SV 相关，常常似乎代表来自其他可能已灭绝的同属物种的渐渗，并控制包括 H. argophyllus 中 77 天开花时间差异在内的性状 [53]。在高地玉米中，跨越九种组织的转录组分析表明，从 Zea mays ssp. mexicana 渐渗而来的 13 Mb 倒位 Inv4m 强烈影响光合作用和叶绿体生理基因的表达，尽管尚未确切识别出 Inv4m 内部的因果等位基因 [55]。HPC1 位点上另一处高地 mexicana 渐渗携带一个损害蛋白质功能的多态性，它调节磷脂酰胆碱水平，并部分通过提早开花产生适应性效应 [56]。另外两种作物的泛基因组研究报道了结构变异，但未将其描述为渐渗。在番茄中，对 100 个多样化品系的长读长测序捕获了 238,490 个结构变异，揭示了不同基因型的大规模混杂，并表明 SV 改变了果实风味、大小和产量 [51]；基于 838 个基因组构建的图泛基因组将 20,323 个表达和代谢物性状的平均估计遗传力从 0.33 提高到 0.41，增幅达 24% [52]。在大麦中，20 个品种的染色体水平组装和 300 份种质库材料的测序揭示了大量大型倒位，其中一个可能是诱变育种的产物，另一个与参与地理分布区扩张的位点紧密连锁 [54]。

## 12.9 常见错误

- 把 D 的数值读作混合比例。
- 用窗口 D 定位渐渗基因 [17]。
- 没有杂交导致生殖隔离的证据，就把任何杂种谱系称为杂交物种 [10]。
- 没有包含群体历史和针对渐渗的选择的零模型，就认定高频渐渗等位基因是适应性的 [8]。

## 12.10 未解决的问题

### 12.10.1 与现存变异和新突变相比，渐渗提供适应性等位基因的频率有多高 [13, 14]？

对动物的比较调查在记录新突变和现存变异的同时，也记录了适应性渐渗的案例，包括 MHC 基因、小鼠抗药性、狼的毛色和雀类喙性状 [13]，并得出结论：渐渗是重要的适应来源，在分布区扩张或环境变化期间尤其如此 [14]。由于表明渐渗区域具有适应性功能仍然困难 [40]，且植物研究很少在渐渗和选择信号之外同时测量表型和适合度 [20]，渐渗相对于突变和现存变异的相对贡献仍不确定。在生态转变过程中将祖先成分推断与表型和适合度检验相结合的系统比较，可能有助于解决渐渗提供适应性等位基因的频率问题。

### 12.10.2 已提出的同倍体杂交物种中有多少满足严格判据 [10]？

严格判据要求候选同倍体杂交物种同时具备亲本基因组的镶嵌以及因杂交而产生的与双亲之间的生殖隔离，而 Schumer、Rosenthal 和 Andolfatto 得出结论，强证据仅限于少数案例 [10]。野生向日葵 [15] 和意大利麻雀 [16] 拥有强证据支持，而近期的鸟类研究又补充了一个有系谱追踪的达尔文雀谱系 [43] 和金冠娇鹟 [44]。全基因组综述指出，已有数起新的同倍体杂交物种形成事件见诸报道，但确定它们在自然界中的频率仍然具有挑战性 [40]。HyDe-CNN 可在允许连锁位点的情况下在候选杂交情景之间进行选择；它在溯祖模拟数据上完成训练和测试，并应用于 Heliconius 蝴蝶 [45]。在候选类群中将这类模型选择工具与针对杂交来源生殖隔离的直接杂交和遗传检验相结合，可能有助于解决已提出的杂交物种中有多少满足全部三项判据的问题。

### 12.10.3 在葡萄这样的克隆作物中，有多少渐渗负荷隐藏在杂合子中，育种能否把它与有用的野生等位基因分开 [18]？

在酿酒葡萄中，过去约 2,000 年间来自欧洲野生葡萄的持续基因流使渐渗区域富集了芳香相关基因，同时也提高了有害负担 [18]。在霞多丽中，有七分之一的基因因结构变异而呈半合子状态；尽管存在强烈的纯化选择，这些结构变异仍会在以克隆方式繁殖的葡萄谱系中以隐性杂合子的形式积累 [50]。栽培向日葵中的野生渐渗大多降低了产量和品质 [19]。在以克隆方式繁殖的作物中，不经重组地复制渐渗片段（见 12.6.4 节）可能会庇护连锁的有害变异。已有研究提出筛选栽培基因库中已有的野生渐渗，以指导作物适应与育种 [58]。单倍型解析的基因组结合实验杂交和重组图谱绘制，可能有助于阐明有多少渐渗负荷被掩盖在杂合子中，以及育种能否将其与有用的等位基因解除连锁。

### 12.10.4 渐渗 DNA 中有多少是适应性的，有多少只是被容忍？

全基因组综述提示，适应性渐渗可能很常见，尽管许多物种间的渐渗变异在基因组的大部分区域受到负选择 [41]。藏族人的 EPAS1 单倍型在正选择发生前的很长时间内处于选择上中性状态 [38]。这意味着，一个如今处于高频率的片段在其大部分历史中可能只是被容忍。在 Heliconius 蝴蝶中，渐渗位点在低重组区和基因丰富区占比偏低，但一个包含体色斑纹开关位点的倒位推断是通过渐渗在谱系间转移的 [62]。在人类中，Racimo 等指出推断古人类片段上的正选择仍面临持续挑战 [37]；在作物中，检测适应性渐渗面临方法学障碍 [58]，且植物研究很少测量表型和适合度 [20]。将群体历史零模型与时间序列基因组及直接适合度测定相结合，可能有助于解决保留下来的渐渗 DNA 中有多大比例是适应性的，而非仅仅是被容忍的。

### 12.10.5 有害渐渗在哪里、以多快速度被清除？

在人类中，丹尼索瓦人和尼安德特人祖先成分在基因附近、X 染色体上以及睾丸表达基因附近均有所减少 [28]。基于模型的人类分析将清除主要归因于来自较小尼安德特人群体的大量弱有害等位基因 [32]，或归因于更高的尼安德特人突变负荷而无需引入上位效应 [33]。相比之下，Petr 等发现在考虑非洲与非非洲人群间的基因流后，过去 5.5 万年中并不存在全基因组范围内对尼安德特人 DNA 的长期清除，并报道调控区的选择最强 [34]。数学模型和全基因组模拟预测，清除在混合后的早期世代最为迅速，且取决于总体重组 [36]；同时，估计选择强度和时间的方法已应用于 Mimulus guttatus [35]。将这类考虑时间维度的方法与跨类群的古代时间序列基因组相结合，可能有助于解决有害渐渗在哪里以及以多快速度被清除的问题。

### 12.10.6 在快速辐射中如何区分不完全谱系分选与渐渗？

对 D 统计量的一项敏感性分析结果与如下认识一致：不完全谱系分选通过稀释信号成为基因流检测中的主要混杂因素 [42]。在马拉维湖慈鲷中，对 73 个物种共 134 个个体的测序揭示了平均种间分化仅为 0.1–0.25%，共享杂合度达 82%，使得任何单一物种树都不足以概括其演化关系 [59]。Anopheles gambiae 复合群中广泛的常染色体渐渗使全基因组一致系统发育树偏离了最常位于 X 染色体上的历史分支顺序 [61]，而在 20 个 Heliconius 基因组组装中，基因流掩盖了大段基因组区域上的古老演化关系 [62]。在十种野生二倍体草莓中，低重组区的不完全谱系分选和渐渗均较少，且集中了物种树信号 [63]；与此同时，互补的系统发育基因组学检验在 155 个 Drosophila 基因组中检测到了广泛的古老和近期渐渗 [60]。将按重组率分层的系统发育基因组学与单倍型水平的溯祖模型相结合，可能有助于在快速辐射中区分分支顺序与基因流。

## 图

![图 12.1](../figures/ch12/published/calfee2021_fig2.png)

**图 12.1.** mexicana 祖先成分随海拔的分布。(A) 参照玉米、mexicana 和 parviglumis 个体的全基因组祖先成分估计（NGSAdmix），按采样地点分组。(B) 同域玉米（三角形）和 mexicana（圆点）个体（n = 305）的全基因组 mexicana 祖先成分沿海拔梯度的分布，按采样地点着色；直线为每个亚种的最佳线性拟合。原样转载自 Calfee E, Gates D, Lorant A, Perkins MT, Coop G, Ross-Ibarra J (2021) Selective sorting of ancestral introgression in maize and teosinte along an elevational cline. *PLoS Genetics* 17:e1009810, Figure 2. https://doi.org/10.1371/journal.pgen.1009810。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 12.2](../figures/ch12/fig12_2_d_statistic.png)

**图 12.2.** (a) 溯祖模拟得到的期望 D = (ABBA − BABA)/(ABBA + BABA)：P1、P2、P3 和外类群各取一个谱系，树为 ((P1,P2),P3),O，分化时间为 0.5、1.0 和 3.0（以 2N 代为单位），在时间 0.1 或 0.4 时 P2 谱系中有比例 f 追溯到 P3。位点模式与 P2 和 P3 共享（ABBA）或 P1 和 P3 共享（BABA）的内部枝长成正比，对 50,000 个位点求和。没有基因流时 D 接近零，小的偏差是抽样噪声。(b) 渐渗以外使 D 升高的因素。由 [`scripts/ch12_introgression_figures.py`](../scripts/ch12_introgression_figures.py) 生成，随机种子 20261126。

![图 12.3](../figures/ch12/fig12_3_abba_baba_fd.png)

**图 12.3.** (a) 四分类群树 ((P1, P2), P3), O，以及不一致的位点模式 ABBA 和 BABA。橙色表示衍生等位基因。D = (nABBA − nBABA) / (nABBA + nBABA) [4, 5]。(b) 全基因组 D 检验共享衍生等位基因是否过量。在小窗口中，多样性低时 D 的方差升高；fd 则用一个跟踪同样多样性的分母去除 D 的分子 S：fd = S(P1, P2, P3, O) / S(P1, PD, PD, O)，其中 PD 是衍生等位基因频率更高的 P2 或 P3 [17]。由 [`scripts/fig12_3_abba_baba_fd.py`](../scripts/fig12_3_abba_baba_fd.py) 生成。

![图 12.4](../figures/ch12/fig12_4_recombination_barrier.png)

**图 12.4.** (a) 示意图曲线：来自次要亲本并被保留的祖先成分随局部重组率升高。该曲线是示意，不是对已发表数据表的拟合；方向依据剑尾鱼杂交群体和 Heliconius 基因组 [7, 62]。(b) 连锁选择的解释：与有害等位基因保持连锁的外来等位基因在重组低的地方被清除，在重组高的地方有更多祖先成分被保留 [7, 62]。由 [`scripts/fig12_4_recombination_barrier.py`](../scripts/fig12_4_recombination_barrier.py) 生成。

## 参考文献

1. Mallet J (2007) Hybrid speciation. *Nature* 446:279-283. https://doi.org/10.1038/nature05706
2. Abbott R, Albach D, Ansell S, et al. (2013) Hybridization and speciation. *Journal of Evolutionary Biology* 26:229-246. https://doi.org/10.1111/j.1420-9101.2012.02599.x
3. Harrison RG, Larson EL (2014) Hybridization, Introgression, and the Nature of Species Boundaries. *Journal of Heredity*. https://doi.org/10.1093/jhered/esu033
4. Green RE, Krause J, Briggs AW, et al. (2010) A Draft Sequence of the Neandertal Genome. *Science* 328:710-722. https://doi.org/10.1126/science.1188021
5. Durand EY, Patterson N, Reich D, et al. (2011) Testing for Ancient Admixture between Closely Related Populations. *Molecular Biology and Evolution* 28:2239-2252. https://doi.org/10.1093/molbev/msr048
6. Patterson N, Moorjani P, Luo Y, et al. (2012) Ancient Admixture in Human History. *Genetics* 192:1065-1093. https://doi.org/10.1534/genetics.112.145037
7. Schumer M, Xu C, Powell DL, et al. (2018) Natural selection interacts with recombination to shape the evolution of hybrid genomes. *Science* 360:656-660. https://doi.org/10.1126/science.aar3684
8. Kim BY, Huber CD, Lohmueller KE (2018) Deleterious variation shapes the genomic landscape of introgression. *PLOS Genetics* 14:e1007741. https://doi.org/10.1371/journal.pgen.1007741
9. Calfee E, Gates D, Lorant A, et al. (2021) Selective sorting of ancestral introgression in maize and teosinte along an elevational cline. *PLOS Genetics* 17:e1009810. https://doi.org/10.1371/journal.pgen.1009810
10. Schumer M, Rosenthal GG, Andolfatto P (2014) HOW COMMON IS HOMOPLOID HYBRID SPECIATION? *Evolution* 68:1553-1560. https://doi.org/10.1111/evo.12399
11. Huerta-Sánchez E, Jin X, Asan, et al. (2014) Altitude adaptation in Tibetans caused by introgression of Denisovan-like DNA. *Nature* 512:194-197. https://doi.org/10.1038/nature13408
12. The Heliconius Genome Consortium (2012) Butterfly genome reveals promiscuous exchange of mimicry adaptations among species. *Nature* 487:94-98. https://doi.org/10.1038/nature11041
13. Hedrick PW (2013) Adaptive introgression in animals: examples and comparison to new mutation and standing variation as sources of adaptive variation. *Molecular Ecology* 22:4606-4618. https://doi.org/10.1111/mec.12415
14. Edelman NB, Mallet J (2021) Prevalence and Adaptive Impact of Introgression. *Annual Review of Genetics* 55:265-283. https://doi.org/10.1146/annurev-genet-021821-020805
15. Rieseberg LH, Raymond O, Rosenthal DM, et al. (2003) Major Ecological Transitions in Wild Sunflowers Facilitated by Hybridization. *Science* 301:1211-1216. https://doi.org/10.1126/science.1086949
16. Elgvin TO, Trier CN, Tørresen OK, et al. (2017) The genomic mosaicism of hybrid speciation. *Science Advances* 3:e1602996. https://doi.org/10.1126/sciadv.1602996
17. Martin SH, Davey JW, Jiggins CD (2015) Evaluating the Use of ABBA–BABA Statistics to Locate Introgressed Loci. *Molecular Biology and Evolution* 32:244-257. https://doi.org/10.1093/molbev/msu269
18. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
19. Huang K, Jahani M, Gouzy J, et al. (2023) The genomics of linkage drag in inbred lines of sunflower. *Proceedings of the National Academy of Sciences* 120:e2205783119. https://doi.org/10.1073/pnas.2205783119
20. Suarez-Gonzalez A, Lexer C, Cronk QCB (2018) Adaptive introgression: a plant perspective. *Biology Letters* 14:20170688. https://doi.org/10.1098/rsbl.2017.0688
21. Hufford MB, Lubinksy P, Pyhäjärvi T, et al. (2013) The Genomic Signature of Crop-Wild Introgression in Maize. *PLoS Genetics* 9:e1003477. https://doi.org/10.1371/journal.pgen.1003477
22. Yang N, Wang Y, Liu X, et al. (2023) Two teosintes made modern maize. *Science* 382:eadg8940. https://doi.org/10.1126/science.adg8940
23. Wang L, Beissinger TM, Lorant A, et al. (2017) The interplay of demography and selection during maize domestication and expansion. *Genome Biology* 18:215. https://doi.org/10.1186/s13059-017-1346-4
24. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
25. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
[26] Sankararaman S, Mallick S, Dannemann M, et al. (2014) The genomic landscape of Neanderthal ancestry in present-day humans. *Nature* 507:354-357. https://doi.org/10.1038/nature12961
[27] Vernot B, Tucci S, Kelso J, et al. (2016) Excavating Neandertal and Denisovan DNA from the genomes of Melanesian individuals. *Science* 352:235-239. https://doi.org/10.1126/science.aad9416
[28] Sankararaman S, Mallick S, Patterson N, et al. (2016) The Combined Landscape of Denisovan and Neanderthal Ancestry in Present-Day Humans. *Current Biology* 26:1241-1247. https://doi.org/10.1016/j.cub.2016.03.037
[29] Browning SR, Browning BL, Zhou Y, et al. (2018) Analysis of Human Sequence Data Reveals Two Pulses of Archaic Denisovan Admixture. *Cell* 173:53-61.e9. https://doi.org/10.1016/j.cell.2018.02.031
[30] Chen L, Wolf AB, Fu W, et al. (2020) Identifying and Interpreting Apparent Neanderthal Ancestry in African Individuals. *Cell* 180:677-687.e16. https://doi.org/10.1016/j.cell.2020.01.012
[31] Iasi LNM, Chintalapati M, Skov L, et al. (2024) Neanderthal ancestry through time: Insights from genomes of ancient and present-day humans. *Science* 386. https://doi.org/10.1126/science.adq3010
[32] Juric I, Aeschbacher S, Coop G (2016) The Strength of Selection against Neanderthal Introgression. *PLOS Genetics* 12:e1006340. https://doi.org/10.1371/journal.pgen.1006340
[33] Harris K, Nielsen R (2016) The Genetic Cost of Neanderthal Introgression. *Genetics* 203:881-891. https://doi.org/10.1534/genetics.116.186890
[34] Petr M, Pääbo S, Kelso J, et al. (2019) Limits of long-term selection against Neandertal introgression. *Proceedings of the National Academy of Sciences* 116:1639-1644. https://doi.org/10.1073/pnas.1814338116
[35] Aeschbacher S, Selby JP, Willis JH, et al. (2017) Population-genomic inference of the strength and timing of selection against gene flow. *Proceedings of the National Academy of Sciences* 114:7061-7066. https://doi.org/10.1073/pnas.1616755114
[36] Veller C, Edelman NB, Muralidhar P, et al. (2023) Recombination and selection against introgressed DNA. *Evolution* 77:1131-1144. https://doi.org/10.1093/evolut/qpad021
[37] Racimo F, Sankararaman S, Nielsen R, et al. (2015) Evidence for archaic adaptive introgression in humans. *Nature Reviews Genetics* 16:359-371. https://doi.org/10.1038/nrg3936
[38] Zhang X, Witt KE, Bañuelos MM, et al. (2021) The history and evolution of the Denisovan- EPAS1 haplotype in Tibetans. *Proceedings of the National Academy of Sciences* 118. https://doi.org/10.1073/pnas.2020803118
[39] Mallet J, Besansky N, Hahn MW (2015) How reticulated are species? *BioEssays* 38:140-149. https://doi.org/10.1002/bies.201500149
[40] Taylor SA, Larson EL (2019) Insights from genomes into the evolutionary importance and prevalence of hybridization in nature. *Nature Ecology & Evolution* 3:170-177. https://doi.org/10.1038/s41559-018-0777-y
[41] Martin SH, Jiggins CD (2017) Interpreting the genomic landscape of introgression. *Current Opinion in Genetics & Development* 47:69-74. https://doi.org/10.1016/j.gde.2017.08.007
[42] Zheng Y, Janke A (2018) Gene flow analysis method, the D-statistic, is robust in a wide parameter space. *BMC Bioinformatics* 19. https://doi.org/10.1186/s12859-017-2002-4
[43] Lamichhaney S, Han F, Webster MT, et al. (2018) Rapid hybrid speciation in Darwin’s finches. *Science* 359:224-228. https://doi.org/10.1126/science.aao4593
[44] Barrera-Guzmán AO, Aleixo A, Shawkey MD, et al. (2017) Hybrid speciation leads to novel male secondary sexual ornamentation of an Amazonian bird. *Proceedings of the National Academy of Sciences* 115. https://doi.org/10.1073/pnas.1717319115
[45] Blischak PD, Barker MS, Gutenkunst RN (2021) Chromosome‐scale inference of hybrid speciation and admixture with convolutional neural networks. *Molecular Ecology Resources* 21:2676-2688. https://doi.org/10.1111/1755-0998.13355
[46] Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
[47] Schrider DR, Ayroles J, Matute DR, et al. (2018) Supervised machine learning reveals introgressed loci in the genomes of Drosophila simulans and D. sechellia. *PLOS Genetics* 14:e1007341. https://doi.org/10.1371/journal.pgen.1007341
[48] Gower G, Picazo PI, Fumagalli M, et al. (2021) Detecting adaptive introgression in human evolution using convolutional neural networks. *eLife* 10. https://doi.org/10.7554/elife.64669
[49] Mondal M, Bertranpetit J, Lao O (2019) Approximate Bayesian computation with deep learning supports a third archaic introgression in Asia and Oceania. *Nature Communications* 10. https://doi.org/10.1038/s41467-018-08089-7
[50] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[51] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
[52] Zhou Y, Zhang Z, Bao Z, et al. (2022) Graph pangenome captures missing heritability and empowers tomato breeding. *Nature* 606:527-534. https://doi.org/10.1038/s41586-022-04808-9
[53] Todesco M, Owens GL, Bercovich N, et al. (2020) Massive haplotypes underlie ecotypic differentiation in sunflowers. *Nature* 584:602-607. https://doi.org/10.1038/s41586-020-2467-6
[54] Jayakodi M, Padmarasu S, Haberer G, et al. (2020) The barley pan-genome reveals the hidden legacy of mutation breeding. *Nature* 588:284-289. https://doi.org/10.1038/s41586-020-2947-8
[55] Crow T, Ta J, Nojoomi S, et al. (2020) Gene regulatory effects of a large chromosomal inversion in highland maize. *PLOS Genetics* 16:e1009213. https://doi.org/10.1371/journal.pgen.1009213
[56] Barnes AC, Rodríguez-Zapata F, Juárez-Núñez KA, et al. (2022) An adaptive teosinte mexicana introgression modulates phosphatidylcholine levels and is associated with maize flowering time. *Proceedings of the National Academy of Sciences* 119. https://doi.org/10.1073/pnas.2100036119
[57] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-27487-y
[58] Burgarella C, Barnaud A, Kane NA, et al. (2019) Adaptive Introgression: An Untapped Evolutionary Mechanism for Crop Adaptation. *Frontiers in Plant Science* 10. https://doi.org/10.3389/fpls.2019.00004
[59] Malinsky M, Svardal H, Tyers AM, et al. (2018) Whole-genome sequences of Malawi cichlids reveal multiple radiations interconnected by gene flow. *Nature Ecology & Evolution* 2:1940-1955. https://doi.org/10.1038/s41559-018-0717-x
[60] Suvorov A, Kim BY, Wang J, et al. (2022) Widespread introgression across a phylogeny of 155 Drosophila genomes. *Current Biology* 32:111-123.e5. https://doi.org/10.1016/j.cub.2021.10.052
[61] Fontaine MC, Pease JB, Steele A, et al. (2015) Extensive introgression in a malaria vector species complex revealed by phylogenomics. *Science* 347. https://doi.org/10.1126/science.1258524
[62] Edelman NB, Frandsen PB, Miyagi M, et al. (2019) Genomic architecture and introgression shape a butterfly radiation. *Science* 366:594-599. https://doi.org/10.1126/science.aaw2090
[63] Feng C, Wang J, Liston A, et al. (2023) Recombination Variation Shapes Phylogeny and Introgression in Wild Diploid Strawberries. *Molecular Biology and Evolution* 40. https://doi.org/10.1093/molbev/msad049
[64] Rieseberg LH, Van Fossen C, Desrochers AM (1995) Hybrid speciation accompanied by genomic reorganization in wild sunflowers. *Nature* 375:313-316. https://doi.org/10.1038/375313a0
[65] Arnold BJ, Lahner B, DaCosta JM, et al. (2016) Borrowed alleles and convergence in serpentine adaptation. *Proceedings of the National Academy of Sciences* 113:8320-8325. https://doi.org/10.1073/pnas.1600405113
[66] Suarez-Gonzalez A, Hefer CA, Christe C, et al. (2016) Genomic and functional approaches reveal a case of adaptive introgression from Populus balsamifera (balsam poplar) in P. trichocarpa (black cottonwood). *Molecular Ecology* 25:2427-2442. https://doi.org/10.1111/mec.13539
