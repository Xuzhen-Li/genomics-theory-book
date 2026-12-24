# 第 7 章 重组景观与连锁不平衡

**地位：已验证。** 连锁不平衡（LD）由漂变产生、被重组打破、期望 r² 由 4Nc 决定，这一理论得到模拟和数据的确认；基于 LD 的重组图谱在大尺度上与系谱图谱和交换图谱一致。在许多物种中重组集中于热点；哺乳动物中多数热点由 PRDM9 决定，而植物没有 PRDM9，交换集中在基因启动子附近。尚未解决的是如何在 LD 图谱中把重组与群体历史和选择分开，以及为什么不同物种的交换景观差别如此之大。

本仓库相关条目：[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[barton-1995-linkage-limits](../../theories/barton-1995-linkage-limits/THEORY.md)、[gene-conversion](../../theories/gene-conversion/THEORY.md)、[otto-barton-1997-recombination-modifier](../../theories/otto-barton-1997-recombination-modifier/THEORY.md)。

## 7.1 内容与历史

### 7.1.1 理论的陈述

对频率分别为 pA 和 pB 的两个双等位基因位点，连锁不平衡系数是 D = pAB − pA pB。标准化度量是 D′ = D / Dmax，其中 Dmax 是等位基因频率所允许的最大 |D|，以及 r² = D² / [pA (1 − pA) pB (1 − pB)]。只要缺少一种单倍型，D′ 就可以达到 1；而 r² 只有在两个位点的次要等位基因频率相匹配时才能达到 1（图 7.3b）[30, 84, 85]。因此 Lewontin 界限使高 r² 同时陈述关联和等位基因频率，而不只是物理距离 [30, 85]。Hedrick 提醒，解读配子不平衡度量时必须考虑这些频率约束 [84]。

Sved 用同源相同（IBD）的论证把 LD 与染色体片段同源纯合的概率联系起来，得到近似式 E[r²] ≈ 1/(1 + 4Nc) [3]。Ohta 和 Kimura 在反复突变与漂变下导出稳态期望 E[r²] ≈ (10 + ρ) / (22 + 13ρ + ρ²)，其中 ρ = 4Nec [31, 82]。两条曲线在低 ρ 时差别最大：ρ = 1 时 Ohta–Kimura 值为 0.3056，Sved 值为 0.5000；ρ = 50 时分别为 0.0189 和 0.0196（图 7.3a）。Hill 和 Weir 导出了有限群体中平方 LD 的抽样方差 [86]，Hill 则处理了随机交配样本中 D 及相关统计量的估计 [64]。n 条单倍型的有限样本会给观测 r² 加上接近 1/n 的下限，因此即使群体值更小，样本量为 50 时也不能把平衡 r² 报到约 0.02 以下（图 7.3a）[32, 64, 86]。

Hudson 的带重组溯祖把 LD 与谱系联系起来（第 5 章）[4]。在中性无限位点假设下，McVean 表明 LD 直接对应于基因组不同位置间溯祖时间的协方差，从而刻画了群体增长、瓶颈和群体结构如何改变 LD [34]。观测到的不平衡还反映两个抽样过程：受有效群体大小（Ne）和交配结构支配的世代间配子抽样，以及对 n 个个体的有限抽样；在雌雄同体交配（无论是否包含随机自交）和随机配对的雌雄异体交配下，其方差相等，而在单配制下略高 [32]。两位点中性抽样分布进一步支持对异常 LD 的检验以及对重组参数的极大似然或复合似然估计 [33]；而 Lewontin 论证，D′ 并非“独立”于等位基因频率，并且对于多位点关联问题，不可能存在具有该一般性质的度量 [30]。Nordborg 和 Tavaré 综述了历史如何单独写下样本所记录的 LD，而不只是重组 [107]。

### 7.1.2 历史与关键论文

Lewontin 和 Kojima 分析了复杂多态的进化动态，以及连锁和上位性维持多位点关联的条件 [83]。随后 Lewontin 研究了多位点系统中选择与连锁的相互作用 [1]。Hill 和 Robertson 分析了群体大小 N 和重组率 c 对一对位点间 LD 的共同影响：从连锁平衡出发，D 的均值保持为零，但 D² 的均值先上升，随位点固定再下降，品系内的相关 r² 取决于 N 和 c [2]。同一作者此前已经表明，当有利等位基因出现在不同背景上时，连锁会限制人工选择的响应 [110]。Ohta 和 Kimura 分析了有限群体中在稳定突变通量下两个分离核苷酸位点之间的连锁不平衡 [31]，此前他们已导出漂变和反复突变下的稳态 [82]。Pritchard 和 Przeworski 把这些预测与人类数据比较 [5]；Slatkin 把 LD 描述为反映塑造基因组的各种力的灵敏指标和定位工具 [6]；Flint-Garcia 等概述了植物 LD 的结构及其在关联定位中的作用 [7]。在 19 个基因组区域中，Reich 等报道，在北欧血统的美国人群中，常见等位基因周围的 LD 通常延伸 60 kb（提示约 27,000–53,000 年前发生过一次群体历史事件），而在尼日利亚人群中延伸的距离则明显更短 [35]。Li 和 Stephens 提出了一个多位点统计模型，在不假设块状 LD 的前提下将 SNP 单倍型直接与重组联系起来，从而能够在全染色体范围内估计精细尺度的重组率和热点 [36]。随后 McVean、Awadalla 和 Fearnhead 给出了从基因序列估计重组的溯祖复合似然方法，这是 LDhat 的基础 [103]。Stumpf 和 McVean 综述了从群体遗传数据估计重组的方法及其共同假设 [104]。

## 7.2 预测

### 7.2.1 随距离衰减

期望 r² 随物理距离下降，下降速度由 4Nc 而非 c 单独决定，并趋近由样本量决定的下限（图 7.2）。在两阶段抽样下，有限样本量 n 与受 Ne 支配的配子漂变共同构成观测不平衡方差的来源 [32]。Ohta–Kimura 曲线和 Sved 曲线都随 ρ 下降，但在小 ρ 时不能互换，加上 1/n 会抬高整条曲线（图 7.3a）[3, 31, 64]。因此比较不同研究的衰减距离，需要相同的 n、相同的次要等位基因频率过滤和相同的 LD 统计量 [6, 84]。

### 7.2.2 交配系统与历史

自交降低有效重组，瓶颈降低 N，二者都会延长 LD。从谱系角度看，群体瓶颈、增长和群体结构通过改变连锁位点之间溯祖时间的协方差来重塑 LD [34, 107]。两个群体在两个位点上的频率都相差 0.40，按 50:50 混合后，初始不平衡为 D0 = 0.0400，初始 r² 为 0.0256。该不平衡随后按 Dt = (1 − r)^t D0 衰减，因此 r² 的半衰期在 r = 0.001 时为 346.4 代，在 r = 0.01 时为 34.5 代，在 r = 0.05 时为 6.8 代（图 7.4a）[108, 109]。所以混合 LD 可以在松散连锁的标记之间维持许多世代，即使普通的漂变–重组 LD 已经衰减。

### 7.2.3 由 LD 得到精细图谱

如果重组率沿基因组变化，许多 SNP 之间的 LD 格局可用于估计按群体标度的重组图谱，它应与系谱或交换图谱在比例上一致。多位点单倍型模型在不假设块状 LD 的情况下推断精细尺度的重组率变化 [36]，而在基因型比对上训练的循环神经网络可直接从比对中的序列列估计重组景观 [62]。由于估计量是 ρ = 4Nec，把 LD 图谱换算成厘摩需要属于同一样本和同一时期的 Ne [15, 104, 105]。可变群体大小会改变两位点似然，因此恒定群体大小的复合似然可能错误标定局部速率 [105]。

### 7.2.4 异质性

如果交换高度集中，大部分重组应落在基因组的一小部分中。在真核生物中，由 SPO11 诱导的减数分裂双链断裂（DSB）聚集在许可染色质区域，而非沿染色体均匀发生 [48, 125]。一个计算热点景观中，5% 的窗口具有 20 倍更高的速率，结果 51% 的重组落在最热的 5% 序列中，Lorenz 基尼系数为 0.4628，而均匀速率为 0（图 7.4b）。这一集中程度符合热点的定性预测，而不是某一张已发表图谱 [8, 9]。

### 7.2.5 r² 的等位基因频率界限

当 |D′| = 1 时，若两个位点频率都是 0.50 或都是 0.20，r²_max 等于 1.0000；若一个位点频率为 0.80、另一个为 0.20，也同样如此，因为互补编码使次要等位基因频率相等。若一个位点频率为 0.50、另一个为 0.10，即使 |D′| 仍为 1，r²_max 也降到 0.1111（图 7.3b）[30, 85]。因此，把 r² 当作距离的关联扫描，在标记与因果等位基因频率不匹配时会低估 LD [84, 85]。

### 7.2.6 干涉与必需交换

多数有性生殖真核生物要求每个二价体至少有一次交换，并抑制同一染色体上邻近的交换 [70, 74]。伽马模型和更新模型把交换间距处理得比泊松过程更均匀，形状参数度量干涉强度 [91, 92]。在人类中，系谱图谱可以检测到干涉，且干涉在性别之间不同 [93]。梁–膜模型把交换指定处理为沿染色体轴的机械应力释放过程 [94]。这些格局规则预测，局部重组率不是每个区间上的独立掷币：提高或降低一次交换会改变附近另一次交换的机会 [74, 94]。

## 7.3 支持证据

### 7.3.1 人类的热点

McVean 等用欧洲和非洲样本的 SNP 数据发现局部重组率变化跨四个数量级，50% 的重组发生在不到 10% 的序列中，平均每 200 kb 或更短就有一个热点 [8]。Myers 等定位了超过 25,000 个热点，并提出两阶段模型：热点是随机出现的，而大尺度速率受到约束 [9]。显式建模热点的方法改进了这些估计 [10]。一项早期对 74 个人类基因的调查发现，47%（74 个中的 35 个）的基因存在热点的实质性证据；G+C 含量和核苷酸多样性与局部重组率相关，但没有一级序列特征与精确的热点位置始终关联 [37]。人类 MHC 的 II 类区域表现出高度点状的重组，随后的工作又在人类交换热点中发现强烈而高度局部化的基因转换 [8, 95]。

### 7.3.2 与系谱一致

基于 1,257 次减数分裂的系谱图谱显示重组与细胞遗传学带型和序列特征相关，母本与父本图谱存在差异 [11]。后来的冰岛图谱分开了性别、群体和个体之间的精细尺度速率差异 [102]。Coop 等以高分辨率定位交换，发现人类精细尺度重组存在广泛变异 [101]。在果蝇中，基于 LD 的 LDhelmet 方法得到的图谱与实验遗传图谱大体一致（图 7.1）[12]。在人类中，亲代–子代全基因组测序也构建了序列水平的交换图谱，并发现转录区域的交换较少 [39]。单精子测序鉴定出影响哪些断裂成为交换的因子 [38]。

### 7.3.3 PRDM9

人和小鼠的研究确定组蛋白甲基转移酶 PRDM9 是减数分裂重组热点的主要决定因子 [13, 14, 96]。PRDM9 变异强烈影响人类热点活性和减数分裂不稳定性 [97]。26 个人类群体的考虑群体历史的图谱表明，PRDM9 变异驱动了群体间重组景观的差异 [15]。PRDM9 是一种锌指蛋白，在特定位置结合 DNA，使组蛋白 H3 的第 4 位和第 36 位赖氨酸发生三甲基化，并促进热点与染色体轴的结合 [40, 98]。在小鼠中，重组被导向功能基因组元件之外，符合 PRDM9 靶向基因间基序而非启动子的情形 [100]。

![图 7.6](../figures/ch07/fig07_6_prdm9_hotspot_designation.png)

**图 7.6. PRDM9 热点指定、基序侵蚀与植物启动子重组热点。** 左图：在保留完整 *PRDM9* 直系同源基因的哺乳动物等脊椎动物中，PRDM9 的锌指阵列识别特定 DNA 靶基序，其 PR/SET 结构域催化邻近核小体形成 H3K4me3 与 H3K36me3 修饰，热点与染色体轴相关联，SPO11 在此制造双链断裂 [13, 14, 40]。修复时若以携带突变（“冷”）基序的同源染色体为模板，偏向性基因转换可把失活基序复制到活性基序上，从而侵蚀基序，并在热点快速更替的类似红皇后循环中有利于新的 PRDM9 锌指等位基因 [14, 15, 41]。右图：在缺乏 *PRDM9* 的植物（如拟南芥 *Arabidopsis thaliana*）以及丢失 *PRDM9* 的脊椎动物中，重组热点改为位于基因启动子与终止子处的开放染色质区域（低核小体密度、富集 H2A.Z 与 H3K4me3、低 DNA 甲基化），这些热点在演化上更为稳定 [16, 42]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [13, 14, 15, 16, 40, 41, 42]。

### 7.3.4 植物

拟南芥（Arabidopsis thaliana）没有 PRDM9，其交换向基因启动子和终止子方向增加，热点与 H2A.Z、H3K4me3、低核小体密度和低 DNA 甲基化相关 [16]。19 个株系的 LD 显示热点偏好出现在基因间区 [17]。在全球样本中 LD 在约 1 cM 或 250 kb 内衰减 [18]，在 96 个个体的样本中在 50 kb 内衰减 [19]；包含超过 17,000 个交换的超高密度图谱显示结构变异处交换受到抑制 [20]。拟南芥中的四分体重测序进一步区分了与交换相关的基因转换和较短的非交换基因转换，后者平均约 25–50 bp [69]。在玉米中，重组在多样品系间稳定且可预测，并与遗传负荷相关 [123]。在马铃薯中，减数分裂交换与开放染色质相关，并富集 Stowaway 转座子 [124]。

### 7.3.5 双链断裂的分子结局

减数分裂特异的双链断裂由 Spo11 催化 [125]。双链断裂修复模型同时解释交换产物和非交换产物 [87]。在酵母中，非交换与交换在时间和控制上被区分开 [88]，高分辨率定位在全基因组范围回收了这两类产物 [89]。Hunter 把减数分裂重组综述为既修复程序性断裂、又改组等位基因的过程 [90]。不伴随交换的基因转换仍可在同源染色体之间移动等位基因，因此局部转换区段与改变重组图谱的交换不是同一事件 [69, 95]。

![图 7.5](../figures/ch07/fig07_5_dsb_repair_crossover_noncrossover.png)

**图 7.5. 减数分裂双链断裂的分子结局。** SPO11 在一条同源染色体（蓝色，携带侧翼标记 A 与 B）上制造程序性双链断裂，经 5′→3′ 末端切除暴露出 3′ 单链 DNA 悬臂，随后侵入完整同源双链（橙色，标记 a 与 b）形成 D-loop 并起始新链合成。若发生第二末端捕获并形成双霍利迪连接体（dHJ，路径 3a），其解离可使侧翼标记互换（A–b 与 a–B），并伴随局部基因转换区段 [38, 69]；若经由合成依赖性链退火（SDSA，路径 3b），延伸链解离后重新退火到断裂的同源染色体上，则保持亲本侧翼标记（A–B 与 a–b）形成非交换型产物，并留下局部基因转换区段 [69]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [38, 69]。

## 7.4 反面证据与难点

### 7.4.1 LD 图谱不是纯粹的重组图谱

选择、群体历史和群体结构都塑造 LD。Spence 和 Song 开发考虑群体历史的方法，正是因为跨群体比较被历史混淆 [15]；Chan 等用模拟检验了方法对正选择的稳健性 [12]。Dapper 和 Payseur 表明，群体历史会改变从 LD 检测热点的结果 [106]。即使在中性条件下，低重组区域在 FST 抽样分布中也表现出更大的方差和更长的尾部，如果忽略局部重组率，这可能会增加离群值假阳性 [65]。Kamm 等表明，可变群体大小下的两位点似然会改变精细尺度速率估计 [105]。

### 7.4.2 大尺度变化

在 62 个动物、植物和真菌物种中，染色体中部的交换率相对两端降低，长染色体尤其明显，而着丝粒位置解释不了这一格局 [21]。Stapley 等描述了重组率及其分布在类群、群体、个体和性别之间的巨大差异 [22]。因此均匀速率模型会产生误导。在 Drosophila pseudoobscura 中，犹他州个体的全基因组交换率平均比亚利桑那州个体高 8%，且 QST–FST 分化与局域适应一致 [66]。人类景观的性别差异大到足以使性别平均图谱成为一种折中，而不能描述任一性别 [11, 102]。

### 7.4.3 热点更替

减数分裂驱动作用于 PRDM9 结合基序（在人类的估计中效应较弱），PRDM9 变异也会改变群体间的重组景观 [14, 15]，因此一个群体的图谱不一定适用于另一个群体。在 225 个脊椎动物物种中，保留完整 PRDM9 直系同源基因的类群表现出预测 DNA 结合亲和力的快速进化 [41]，而缺乏 PRDM9 的雀类物种则保留了保守的启动子相关热点 [42]。热点悖论在于：招募某一基序的同一驱动也会侵蚀该基序，因此 PRDM9 锌指必须不断寻找新靶点 [14, 98]。在犬类中，PRDM9 丢失与趋向启动子的稳定重组景观同时出现 [44, 99]。

### 7.4.4 基因组大小与染色质

在植物中，基因组越大，每兆碱基的交换频率越低，染色质标记影响交换发生的位置 [23]。在几乎没有多态性的纯合拟南芥近交系中，兆碱基尺度的交换景观仍与杂交种相似，且很大程度上可由染色质特征解释 [68]。

### 7.4.5 没有物理连锁的高 r²

高 r² 本身并不意味着两个标记紧密连锁。混合之后，D 只按 (1 − r)^t 衰减，因此松散连锁的位点可以在数十或数百世代中保持关联（图 7.4a）[108, 109]。群体结构和分层会抬高远距离标记之间的 r²，除非对祖先建模 [119]。上位性选择可以维持重组本会打破的关联 [1, 83]。定相错误会造成虚假的单倍型连接，从而制造或抹去 LD [118]。等位基因频率不匹配会给 r² 设上限，即使 |D′| = 1（图 7.3b）[85]。这些过程都是把高 r² 读作短物理距离的反例。

### 7.4.6 低重组的进化代价

当受选择位点连锁时，Hill–Robertson 干涉会降低选择效力 [2, 110]。Muller 棘轮及相关论证把重组视为重新产生被突变和漂变拆散的高适合度基因型的途径 [111]。背景选择降低连锁的中性多样性，且在重组较低处降低更强 [112]。因此即使 LD 理论本身是中性的，连锁选择仍会沿染色体调节多样性（第 8 章）[112, 113]。Barton 分析了连锁如何限制自然选择 [113]，Otto 和 Barton 则表明重组可以因解除这些限制而受到青睐 [114]。倒位在杂合子中抑制重组，并可能把共适应组合保持在一起 [115]。超基因是相关情形：被抑制的重组把替代表型包装在一起 [116]。在性染色体上，重组停止之后，不重组的一方会发生退化 [117]。这些后果说明，重组景观的意义超出图谱构建。

## 7.5 地位与理由

### 7.5.1 地位标签及其理由

**已验证。** LD 的漂变–重组理论得到模拟和数据的确认，基于 LD 的图谱在大尺度上与系谱和实验图谱一致 [8, 11, 12]。定量期望在细节上不同——Ohta–Kimura 曲线与 Sved 曲线在大 ρ 时接近、在小 ρ 时分开——但二者都使 r² 随 4Nc 上升而下降（图 7.3a）[3, 31]。热点及其主要决定因子在哺乳动物和拟南芥中已经明确 [13, 16]。尚未解决的问题在推断而非理论本身：如何把重组与群体历史和选择分开，以及如何解释物种间的巨大差异 [15, 21]。

### 7.5.2 什么结果会改变判断

如果在随机交配群体中，系谱图谱或基于配子的交换图谱 [47] 表明 LD 不按 4Nc 决定的规律随距离衰减 [2, 3]，或者即使对群体历史 [15] 和结构变异 [20] 建模后，大尺度的基于 LD 的图谱仍与直接交换图谱系统性不一致，则地位标签将从已验证下调。这意味着基于 LD 的图谱和基因组扫描的应用方式会随之改变，而不会推翻核心理论，因为群体历史对 LD 的影响是通过溯祖时间的协方差起作用的 [34]，且中性 FST 分布在低重组区域具有更大的方差和更长的尾部，因此在基因组扫描中应当考虑局部重组率 [65]。

## 7.6 植物、作物与葡萄

### 7.6.1 植物的重组不同

Gaut 等认为植物的重组总体上比动物更高、更多变，并在植物基因组进化中起核心作用 [24]。目前已知 80 多个植物减数分裂基因 [25]。交换数可以被提高：在 recq4 figl1 突变的拟南芥杂种中，交换增加了数倍，通常的雄性重组偏多也被逆转 [26]。同样的抗交换突变也会提高作物中的交换 [120]。在 57 个开花植物物种（665 条染色体）中，尽管基因组大小差异很大，但每条染色体的交换数仍处于较窄范围（一到五或六个）[73]。

### 7.6.2 交配系统

拟南芥是自交植物，但由于历史上的异交和重组，LD 仍在几十到几百 kb 内衰减 [18, 19]。Flint-Garcia 等指出，自交与异交的差异，连同群体结构和重组热点，能够强烈影响植物的 LD 格局 [7]。

### 7.6.3 葡萄

在法国野生葡萄中，LD 超过 1.4 cM 后不再显著，而此前对栽培葡萄的研究发现显著 LD 可延伸到 16.8 cM，约为前者的 12 倍；驯化瓶颈和营养繁殖被提出为原因 [27]。在美国农业部种质库的 1,000 多份样本中，栽培葡萄的 LD 衰减很快，符合弱瓶颈加数千年营养繁殖的情形，但品种之间由密集的近亲系谱网络相连 [28]。在 279 个品种的群体中，LD 范围随遗传库和基因组区域在 9 到 458 kb 之间 [29]。这些数字来自不同的样本、标记和 LD 统计量，不能直接比较。自交葡萄品种 PN40024 的无缺口端粒到端粒（T2T）组装（PN_T2T）注释了 19 个着丝粒和 36 个端粒，并鉴定出九个残余杂合性的基因组热点 [55]。

### 7.6.4 为什么克隆繁殖重要

营养繁殖使一个品种被繁殖期间已有的 LD 保持不变；只有有性世代才会打破它。品种间的近亲关系会抬高 r²，除非对亲缘关系建模。在 279 个品种的葡萄群体中，用经亲缘关系校正的相关系数度量的 LD 达到 0.2 时对应的物理距离在 9 到 458 kb 之间，具体取决于遗传库和基因组区域 [29]。

### 7.6.5 育种与重组景观

植物育种依赖每条染色体上很少的交换，因此有利单倍型常常被完整遗传 [122]。提高交换数可以暴露隐藏的多样性，但也可能打破选择或育种者已经组装的组合 [121, 122]。Epstein 等考察了重组景观如何改变育种结果，包括有利单倍型的保留 [121]。因此受控重组——改变交换的速率或位置——是一种育种工具，其代价是失去目前保护有用区段的连锁 [120, 122]。

## 7.7 用公开数据检验

### 7.7.1 数据

数据为样本亲缘关系已知的重测序群体的已定相或未定相 SNP，以及一个用于比较的杂交群体遗传图谱。未定相数据仍可给出 r²，但基于单倍型的估计需要定相，而定相错误本身就是虚假 LD 的来源 [118]。

### 7.7.2 工具

r² 衰减用 PLINK 或 PopLDdecay；精细图谱用 LDhat、LDhelmet 或 pyrho [10, 12, 15, 103]。Relate 及相关谱系方法把重组作为全基因组历史的一部分来估计 [58]。

### 7.7.3 分析

分析分四步进行。(1) 去除近亲或对亲缘关系建模，并在解释长程 r² 之前检查群体结构或近期混合 [109, 119]。(2) 在固定样本量和次要等位基因频率过滤下计算 r² 随距离的变化，拟合 Hill–Robertson、Ohta–Kimura 或 Sved 期望，并报告 1/n 下限 [2, 3, 31]。(3) 估计精细图谱，并在 1 Mb 分辨率上与遗传图谱比较；只有用同一样本估计的 Ne 才能把 ρ 换算成 c [15, 105]。(4) 检验热点在启动子附近的富集 [16]。脚本 [`scripts/ch07_recombination_ld_figures.py`](../scripts/ch07_recombination_ld_figures.py) 画出期望衰减曲线（图 7.2）。脚本 [`scripts/fig07_3_ld_equilibrium_bounds.py`](../scripts/fig07_3_ld_equilibrium_bounds.py) 和 [`scripts/fig07_4_admixture_ld_lorenz.py`](../scripts/fig07_4_admixture_ld_lorenz.py) 画出平衡界限以及混合与热点曲线（图 7.3 和图 7.4）。

### 7.7.4 什么结果会推翻这一理论

如果在随机交配样本中 LD 不随距离下降，或在对群体历史建模后 LD 图谱与系谱图谱在大尺度上不一致，就会推翻这一理论。

## 7.8 近年新发现（2015–2026）

### 7.8.1 PRDM9 与重组热点的快速更替

除了确定 PRDM9 是热点决定因子（见 7.3.3 节）之外，一项 2010 年的研究报道了人类与黑猩猩之间针对热点基序的自毁式驱动 [14]，一篇 2018 年的综述还补充指出，在没有 PRDM9 的情况下，程序性双链断裂（DSB）无法得到正确修复 [40]。在转染的人类细胞系中定位人类 PRDM9 的结合位点表明，大多数结合位点并不会成为热点；招募 KRAB-ZNF 蛋白和 TRIM28 的基序预测局部重组抑制，且 PRDM9 锌指还介导分化等位基因的优先同源多聚化 [45]。在小鼠中，将 PRDM9 的 DNA 结合结构域人源化重新定位了 DSB 热点，并恢复了不育雄性亚种杂交种的生育力，提示亚种特异的基序侵蚀会增加同源染色体之间不对称的 PRDM9 结合，从而促成杂种不育 [46]。小鼠的单精子测序鉴定出决定哪些 DSB 最终形成交换的因子 [38]，而人类的亲代–子代测序以序列分辨率定位了交换，并发现转录区域的交换较少 [39]。在 225 种脊椎动物中，Baker 等推断 PRDM9 至少发生了六次部分丢失和三次完全丢失，并报道仅在具有完整直系同源基因的类群中，其预测结合亲和力快速进化 [41]；而缺乏 PRDM9 的雀类 [42] 和酵母 [43] 则表现出定位于启动子处或大致固定的热点。

### 7.8.2 完整组装解析着丝粒和卫星序列附近的重组

2022 年，端粒到端粒联盟（Telomere-to-Telomere Consortium）组装了 30.55 亿碱基对的人类基因组 T2T-CHM13，新增了近 2 亿碱基对序列，包含 1,956 个基因预测，其中 99 个预测为蛋白质编码基因；补全的区域包括所有着丝粒卫星序列阵列、近期片段重复以及全部五条近端着丝粒染色体的短臂 [49]。利用 T2T-CHM13，Altemose 等定位了 189.9 兆碱基（占基因组的 6.2%）的着丝粒周边区和着丝粒重复序列，揭示了多兆碱基尺度的结构重排、与着丝粒位置相关的分层重复扩增，以及 X 染色体着丝粒之间高度的结构、表观遗传和序列变异 [50]。对 T2T-CHM13 的表观遗传谱分析定位了 3,228 万个 CpG 位点和 166,058 个此前未解析的染色质免疫沉淀测序峰，并估计了六个个体间动粒定位的变异性 [51]；而在 3,202 份短读长和 17 份长读长人类样本中进行的变异检测在新解析区域中为每份样本鉴定出数十万个变异，并将 269 个医学相关基因中的假阳性降低了多达 12 倍 [52]。在拟南芥中，全部五个着丝粒的超长读长参考组装揭示了打断着丝粒组织的逆转录转座子、序列均一化，以及将着丝粒排除在减数分裂交换修复之外的抑制性 DNA 甲基化 [53]。对 66 份拟南芥和 2 份琴叶拟南芥（Arabidopsis lyrata）株系的 346 个着丝粒进行组装进一步表明，尽管内部卫星序列持续更替，拟南芥着丝粒重复序列阵列仍嵌入在连锁块中，这与单向基因转换或姐妹染色单体间不等交换在序列分化中的作用一致 [54]。类似地，无缺口葡萄组装 PN_T2T（见 7.6.3 节）比 12X.v0 版本长 69 Mb [55]。

### 7.8.3 从谱系（含古样本）推断的重组图

2019 年，一种可扩展算法推断了全基因组历史，并应用于来自千人基因组计划（1000 Genomes Project）、西蒙斯基因组多样性计划（Simons Genome Diversity Project）和英国生物银行（UK Biobank）的人类数据 [57]；而可扩展至超过 10,000 条序列的 Relate 估计了枝长和突变年龄，构建了 26 个人类群体的联合谱系历史，并实现了效力更高的自然选择推断 [58]。纳入古 DNA 将推断出的谱系锚定在时间轴上：Wohns 等将现代与古代人类基因组整合为一个统一的谱系，用于测定亲缘关系的年代并估计祖先地理位置 [56]；Speidel 等将 Relate 扩展至深度测序的古基因组，并提出了 Colate——该工具无需定相或基因型填补即可推断低覆盖度基因组之间的溯祖率——将其应用于 278 份现生样本和 430 份平均覆盖度 >0.5x 的古 DNA 样本 [59]。使用 ARGweaver-D 进行考虑群体历史的贝叶斯抽样推断了古人类基因渗入，报道尼安德特人基因组中有 3% 推测源自古代人类的基因渗入，基因流时间估计在 200–300 kya 之间，并预测丹尼索瓦人基因组中有 1% 渗入自一种未测序但高度分化的古人种 [61]。在生物银行尺度上，ARG-Needle 为 337,464 名英国生物银行个体推断了全基因组谱系，并检测到 134 个罕见和极罕见复杂性状关联（频率 0.0007–0.1%），而基因型填补检测到 64 个 [60]。在中性溯祖模拟下对 ARGweaver、Relate 和 tsinfer+tsdate 进行基准测试表明，ARGweaver 以牺牲可扩展性为代价，对位点特异性成对溯祖时间和后验分布的估计最为准确，而这三种方法都倾向于高估较小的溯祖时间并低估较大的溯祖时间 [63]。在直接重组率估计方面，循环神经网络方法 ReLERNN 无需 LD 汇总统计量即可从基因型比对中预测全基因组重组景观，相对于现有方法降低了偏差，并将非洲 Drosophila melanogaster 中群体特异的差异与倒位频率联系起来 [62]。

## 7.9 常见错误

- 比较样本量、MAF 过滤或标记类型不同的研究之间的 LD 衰减距离。
- 把远距离标记间的高 r² 读作紧密连锁，而它其实来自结构、混合或亲缘关系 [108, 119]。
- 在等位基因频率不匹配时，把 |D′| = 1 当作意味着 r² = 1（图 7.3b）[85]。
- 用不适用于该样本的 Ne 把 ρ = 4Nc 换算成 c [105]。
- 把一个群体的热点图谱当作对另一个群体也成立。
- 在基因组扫描中识别 FST 或溯祖汇总统计量离群值时不考虑局部重组率，这即使在中性条件下也可能增加低重组区域的假阳性 [65]。
- 在使用推断的祖先重组图溯祖时间时不考虑系统偏差，因为经基准测试的方法倾向于高估较小的溯祖时间并低估较大的溯祖时间 [63]。
- 把未定相或定相不良的单倍型解释成定相错误不可能造成 LD [118]。

## 7.10 未解决的问题

### 7.10.1 植物交换热点依赖染色质而不是 PRDM9，它们更替得有多快？

在具有 PRDM9 的物种中，已有报道称自毁式驱动会清除人类基因组中招募热点的基序 [14]，且在携带完整 PRDM9 直系同源基因的脊椎动物中，预测的结合亲和力进化迅速 [41]；而雀类 [42] 和酵母 [43] 缺乏 PRDM9，表现出保守或大致固定的热点格局。植物也缺乏 PRDM9 [16]，在 57 个开花植物物种中，大尺度交换景观与相对染色体大小和基因分布有关 [73]。在玉米中，重组景观在多样品系间稳定且可预测 [123]，在马铃薯中交换与开放染色质相关 [124]，但此处所引文献尚未量化近缘植物物种之间的精细尺度热点更替速率。拟南芥中已有高密度交换图谱和 SPO11-1 寡核苷酸图谱 [20, 67]，同时也有覆盖 57 种开花植物的比较遗传图谱 [73]。要解决这一问题，需要在近缘植物物种和群体中按统一方案构建精细尺度的交换图谱或双链断裂图谱，以检验随着染色质可及性和序列分化，单个启动子热点是持续存在还是发生偏移。

### 7.10.2 当有性世代很少、系谱很密时，克隆作物的 LD 应如何建模？

两位点 LD 模型分析了群体大小与重组 [2] 以及交配结构 [32]。在美国农业部种质库的 1,000 多份样本中，栽培葡萄的 LD 衰减很快，符合弱瓶颈加数千年营养繁殖的情形，但品种之间由密集的近亲系谱网络相连 [28]。在法国野生葡萄中，LD 超过 1.4 cM 后不再显著，而栽培葡萄中曾报道显著 LD 可延伸至 16.8 cM [27]；在 279 个品种的群体中，经亲缘关系校正的 LD 达到 0.2 的距离在 9 到 458 kb 之间 [29]。此外，无缺口的 PN40024 组装包含九个杂合位点基因组热点，尽管该品系源自九代自交 [55]。混合理论给出了有性混合群体的衰减规律 [108, 109]，但克隆作物还加上被冻结的单倍型和密集系谱。要解决这一问题，需要构建纳入克隆繁殖、体细胞突变和品种系谱的模型，并用已定相的重测序数据加以检验。

### 7.10.3 能否在育种系中利用提高的交换率而不打破有利单倍型？

每条染色体的交换数通常为一到两个 [71]，或在 57 个开花植物物种中为一到五或六个 [73]，而每代如此低的重组事件数限制了育种项目的效力 [26]。在全基因组范围内提高交换率可能会破坏有利的连锁单倍型 [121, 122]。在杂交植物中，减数分裂重组已被提高了多达近八倍 [26]，同样的抗交换突变也会提高作物中的交换 [120]；而在拟南芥中，额外拷贝的 HEI10 结合 RECQ4A 和 RECQ4B 突变构建出超重组品系，具有在作物中大幅提高交换率的潜力 [71]。此外，在拟南芥中将杂合区域与纯合区域相邻排列会通过干涉重塑交换，而不改变总交叉（chiasmata）数 [72]。要解决这一问题，需要开展多代作物育种实验，将交换率提高靶向至特定区间——或将其限制在早期杂交中随后恢复野生型重组——并同时测量遗传增益与单倍型保留情况 [121, 122]。

### 7.10.4 没有 PRDM9 的物种为何把热点保持在启动子处，是什么使之稳定？

减数分裂重组通过 SPO11 诱导的双链断裂启动，在包括植物在内的许多物种中，DSB 热点位于核小体耗竭区域 [48, 125]。鸟类 [42] 和似乎缺乏功能性 PRDM9 的犬科动物 [44, 99] 将重组集中在基因启动子或富含 CpG 的区域附近；出芽酵母和拟南芥也是如此：前者的热点与低核小体密度的基因启动子重叠，后者的交换向基因启动子和终止子方向增加 [16]，但此处所引文献均未通过实验检验是什么在这些支系中阻止了启动子热点侵蚀。在 225 种脊椎动物中，Baker 等推断 PRDM9 至少发生了六次部分丢失和三次完全丢失 [41]。在犬类中，基于 LD 的精细图谱指示富含 CpG 的启动子附近重组率升高，偏向性基因转换是高 CpG 含量的一个合理机制 [44]；雀类 [42] 和酵母 [43] 表现出保守或大致固定的热点格局，而拟南芥热点与 H2A.Z 和低 DNA 甲基化相关 [16]。这意味着要解决这一问题，需要在缺乏 PRDM9 的类群中扰动启动子染色质、核小体占据和偏向性基因转换。

### 7.10.5 交换干涉和交换保证在各类群中由什么塑造？

有性生殖真核生物通常需要每个二价体至少有一次必需交换以保证染色体分离（交换保证），同时抑制附近的交换（交换干涉），但每条染色体的交换数在不同类群和个体间存在差异 [70, 74, 77]。遗传干涉 [75] 如何实现以及交换如何受到调控是当前研究的一个主要课题 [74]，而交换格局形成机制在很大程度上仍然未知 [77]。伽马模型和更新模型描述间距统计量 [91, 92]，梁–膜模型提供力学假说 [94]，但分子实现仍因类群而异。在拟南芥中，成像和建模支持扩散介导的 HEI10 粗化（coarsening），较高和较低的 HEI10 剂量分别导致较弱和较强的交换干涉 [76]；同时，ASY1 介导交换干涉 [81]，杂合性交界处也通过干涉重塑交换 [72]。在 Drosophila pseudoobscura 中，全基因组交换率在推测的局域选择下发生群体间分化 [66]；而在拟南芥近交系中，兆碱基尺度的景观在几乎不存在多态性的情况下依然维持 [68]。这意味着要解决这一问题，需要在各类真核生物中对轴蛋白和促交换蛋白进行活细胞成像和扰动实验，以检验粗化机制是否普遍起作用。

### 7.10.6 植物表观基因组如何塑造重组景观？

减数分裂交换频率沿染色体变化，并由多层次机制决定，包括 DNA 和组蛋白甲基化等表观遗传组织 [79]。在拟南芥中，SPO11-1 寡核苷酸图谱绘制表明，DSB 富集于富含 AT、核小体耗竭的启动子和某些 DNA 转座子中，而逆转录转座子则是冷点 [67]。在 met1 突变体中，Choi 等报道了着丝粒附近减数分裂 DSB 的表观遗传激活 [67]，而 Yelina 等则报道细胞遗传学 DSB 灶点未发生变化，并提出近着丝粒 DSB 被抑制，无法成熟为干涉型交换 [80]。2012 年，Yelina 等报道 met1 中近着丝粒交换升高，同时伴随着丝粒周边区交换减少和远端交换增加 [79]；2015 年，他们报道了着丝粒周边区减少和常染色质区增加，主要通过干涉型交换的重新分布实现 [80]。破坏 H3K9me2 和非 CG 甲基化（kyp/suvh4 suvh5 suvh6 或 cmt3）增加了着丝粒周边区的 DSB 和交换 [78]，抑制性 DNA 甲基化将着丝粒排除在减数分裂交换修复之外 [53]，而降低 ASY1 则使交换向亚端粒方向偏移 [81]。这意味着要解决这一问题，需要在富含重复序列的作物中进行联合谱分析，以检验表观遗传突变体能否在不引发非整倍体的情况下解锁着丝粒周边区重组。

## 图

![图 7.1](../figures/ch07/published/chan2012_fig5.png)

**图 7.1.** 黑腹果蝇中 LDhelmet 估计与 Singh 等实验遗传图谱的比较。黑色为带置信区间的实验图谱；蓝色为北美样本（RAL）的 LDhelmet 估计；红色为非洲样本（RG）的估计。LDhelmet 估计按相同总遗传距离归一化换算为 cM/Mb。原样转载自 Chan AH, Jenkins PA, Song YS (2012) Genome-wide fine-scale recombination rate variation in Drosophila melanogaster. *PLoS Genetics* 8:e1003090, Figure 5. https://doi.org/10.1371/journal.pgen.1003090。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 7.2](../figures/ch07/fig07_2_ld_decay.png)

**图 7.2.** (a) Sved 近似 1/(1 + 4Nc) 加 1/n（样本 n = 50）下期望 r² 随距离的变化：异交群体 ρ = 4Nc = 每 kb 1；同一群体自交（F = 0.95，有效 c 乘以 1 − F）；小群体 ρ = 每 kb 0.02。(b) 解读 LD 衰减图时要检查的要点。计算值；由 [`scripts/ch07_recombination_ld_figures.py`](../scripts/ch07_recombination_ld_figures.py) 生成。

![图 7.3](../figures/ch07/fig07_3_ld_equilibrium_bounds.png)

**图 7.3.** 两位点 LD 平衡与等位基因频率界限。(a) 期望 r² 随 ρ = 4Nec 的变化。Ohta–Kimura 曲线为 (10 + ρ) / (22 + 13ρ + ρ²)；Sved 曲线为 1/(1 + ρ)。ρ = 1 时两值分别为 0.3056 和 0.5000；ρ = 50 时分别为 0.0189 和 0.0196。加上 1/n 会抬高 Ohta–Kimura 曲线，因此 ρ = 50 时 50 条单倍型样本的期望为 0.0389。(b) |D′| = 1 时的上界 r²_max。两个位点频率都是 0.50 时上界为 1.0000；频率为 0.50 和 0.10 时上界为 0.1111。计算值；由 [`scripts/fig07_3_ld_equilibrium_bounds.py`](../scripts/fig07_3_ld_equilibrium_bounds.py) 生成。

![图 7.4](../figures/ch07/fig07_4_admixture_ld_lorenz.png)

**图 7.4.** 混合 LD 衰减与热点集中。(a) 两个位点的等位基因频率差都是 0.40、按 50:50 混合后，D0 = 0.0400，r²_0 = 0.0256。r² 的半衰期在 r = 0.001 时为 346.4 代，在 r = 0.01 时为 34.5 代，在 r = 0.05 时为 6.8 代。(b) 重组对序列的 Lorenz 曲线。均匀速率沿对角线。一个计算景观在 1,000 个窗口中有 50 个速率为 20 的热点窗口，把 51% 的重组放在最热的 5% 序列中；基尼系数为 0.4628，均匀速率为 0。计算值；由 [`scripts/fig07_4_admixture_ld_lorenz.py`](../scripts/fig07_4_admixture_ld_lorenz.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 7.7](../figures/external/P_ch01_thomas_hunt_morgan_1891.jpg)

**图 7.7.** 1891 年的托马斯·亨特·摩尔根。他后来在果蝇中发现伴性遗传，为连锁和染色体遗传理论提供了证据。照片摄于他开展果蝇研究之前。 摄影者不详；美国国家医学图书馆。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Thomas_Hunt_Morgan.jpg。许可：公有领域。

![图 7.8](../figures/external/SCH_ch07_linkage_and_linkage_disequilibrium.png)

**图 7.8.** 家系内的连锁与群体中的连锁不平衡。 作者：William S. Bush, Jason H. Moore。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Linkage_and_Linkage_Disequilibrium.png；原载 *PLoS Computational Biology*, https://doi.org/10.1371/journal.pcbi.1002822。许可：CC BY 3.0（https://creativecommons.org/licenses/by/3.0/）。

![图 7.9](../figures/external/SCH_ch07_dsb_repair_homologous_recombination.png)

**图 7.9.** 经同源重组进行的 DNA 双链断裂修复模型，包括基因转换等途径。 作者：Camille Gelot, Indiana Magdalou, Bernard S. Lopez。来源：Wikimedia Commons；原载 *Genes* (2015), https://doi.org/10.3390/genes6020267。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 7.10](../figures/external/GAP_ch07_crossover_interference_integrated_model.jpg)

**图 7.10.** 交换干涉的整合模型：一次交换的形成会降低邻近区域再发生交换的概率。 原样转载自 Rafiei N, Ronceret A (2023) Crossover interference mechanism: New lessons from plants. *Frontiers in Cell and Developmental Biology* 11:1156766, Figure 1. https://doi.org/10.3389/fcell.2023.1156766。许可：CC BY。

## 参考文献

1. Lewontin RC (1964) The interaction of selection and linkage. I. General considerations; heterotic models. *Genetics* 49:49-67. https://doi.org/10.1093/genetics/49.1.49
2. Hill WG, Robertson A (1968) Linkage disequilibrium in finite populations. *Theoretical and Applied Genetics* 38:226-231. https://doi.org/10.1007/BF01245622
3. Sved JA (1971) Linkage disequilibrium and homozygosity of chromosome segments in finite populations. *Theoretical Population Biology* 2:125-141. https://doi.org/10.1016/0040-5809(71)90011-6
4. Hudson RR (1983) Properties of a neutral allele model with intragenic recombination. *Theoretical Population Biology* 23:183-201. https://doi.org/10.1016/0040-5809(83)90013-8
5. Pritchard JK, Przeworski M (2001) Linkage Disequilibrium in Humans: Models and Data. *The American Journal of Human Genetics* 69:1-14. https://doi.org/10.1086/321275
6. Slatkin M (2008) Linkage disequilibrium — understanding the evolutionary past and mapping the medical future. *Nature Reviews Genetics* 9:477-485. https://doi.org/10.1038/nrg2361
7. Flint-Garcia SA, Thornsberry JM, Buckler ES (2003) Structure of Linkage Disequilibrium in Plants. *Annual Review of Plant Biology* 54:357-374. https://doi.org/10.1146/annurev.arplant.54.031902.134907
8. McVean GAT, Myers SR, Hunt S, et al. (2004) The Fine-Scale Structure of Recombination Rate Variation in the Human Genome. *Science* 304:581-584. https://doi.org/10.1126/science.1092500
9. Myers S, Bottolo L, Freeman C, et al. (2005) A Fine-Scale Map of Recombination Rates and Hotspots Across the Human Genome. *Science* 310:321-324. https://doi.org/10.1126/science.1117196
10. Auton A, McVean G (2007) Recombination rate estimation in the presence of hotspots. *Genome Research* 17:1219-1227. https://doi.org/10.1101/gr.6386707
11. Kong A, Gudbjartsson DF, Sainz J, et al. (2002) A high-resolution recombination map of the human genome. *Nature Genetics* 31:241-247. https://doi.org/10.1038/ng917
12. Chan AH, Jenkins PA, Song YS (2012) Genome-Wide Fine-Scale Recombination Rate Variation in Drosophila melanogaster. *PLoS Genetics* 8:e1003090. https://doi.org/10.1371/journal.pgen.1003090
13. Baudat F, Buard J, Grey C, et al. (2010) PRDM9 Is a Major Determinant of Meiotic Recombination Hotspots in Humans and Mice. *Science* 327:836-840. https://doi.org/10.1126/science.1183439
14. Myers S, Bowden R, Tumian A, et al. (2010) Drive Against Hotspot Motifs in Primates Implicates the PRDM9 Gene in Meiotic Recombination. *Science* 327:876-879. https://doi.org/10.1126/science.1182363
15. Spence JP, Song YS (2019) Inference and analysis of population-specific fine-scale recombination maps across 26 diverse human populations. *Science Advances* 5:eaaw9206. https://doi.org/10.1126/sciadv.aaw9206
16. Choi K, Zhao X, Kelly KA, et al. (2013) Arabidopsis meiotic crossover hot spots overlap with H2A.Z nucleosomes at gene promoters. *Nature Genetics* 45:1327-1336. https://doi.org/10.1038/ng.2766
17. Kim S, Plagnol V, Hu TT, et al. (2007) Recombination and linkage disequilibrium in Arabidopsis thaliana. *Nature Genetics* 39:1151-1155. https://doi.org/10.1038/ng2115
18. Nordborg M, Borevitz JO, Bergelson J, et al. (2002) The extent of linkage disequilibrium in Arabidopsis thaliana. *Nature Genetics* 30:190-193. https://doi.org/10.1038/ng813
19. Nordborg M, Hu TT, Ishino Y, et al. (2005) The Pattern of Polymorphism in Arabidopsis thaliana. *PLoS Biology* 3:e196. https://doi.org/10.1371/journal.pbio.0030196
20. Rowan BA, Heavens D, Feuerborn TR, et al. (2019) An Ultra High-Density Arabidopsis thaliana Crossover Map That Refines the Influences of Structural Variation and Epigenetic Features. *Genetics* 213:771-787. https://doi.org/10.1534/genetics.119.302406
21. Haenel Q, Laurentino TG, Roesti M, et al. (2018) Meta‐analysis of chromosome‐scale crossover rate variation in eukaryotes and its significance to evolutionary genomics. *Molecular Ecology* 27:2477-2497. https://doi.org/10.1111/mec.14699
22. Stapley J, Feulner PGD, Johnston SE, et al. (2017) Variation in recombination frequency and distribution across eukaryotes: patterns and processes. *Philosophical Transactions of the Royal Society B: Biological Sciences* 372:20160455. https://doi.org/10.1098/rstb.2016.0455
23. Henderson IR (2012) Control of meiotic recombination frequency in plant genomes. *Current Opinion in Plant Biology* 15:556-561. https://doi.org/10.1016/j.pbi.2012.09.002
24. Gaut BS, Wright SI, Rizzon C, et al. (2007) Recombination: an underappreciated factor in the evolution of plant genomes. *Nature Reviews Genetics* 8:77-84. https://doi.org/10.1038/nrg1970
25. Mercier R, Mézard C, Jenczewski E, et al. (2015) The Molecular Biology of Meiosis in Plants. *Annual Review of Plant Biology* 66:297-327. https://doi.org/10.1146/annurev-arplant-050213-035923
26. Fernandes JB, Séguéla-Arnaud M, Larchevêque C, et al. (2018) Unleashing meiotic crossovers in hybrid plants. *Proceedings of the National Academy of Sciences* 115:2431-2436. https://doi.org/10.1073/pnas.1713078114
27. Barnaud A, Laucou V, This P, et al. (2010) Linkage disequilibrium in wild French grapevine, Vitis vinifera L. subsp. silvestris. *Heredity* 104:431-437. https://doi.org/10.1038/hdy.2009.143
28. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
29. Nicolas SD, Péros JP, Lacombe T, et al. (2016) Genetic diversity, linkage disequilibrium and power of a large grapevine (Vitis vinifera L) diversity panel newly designed for association studies. *BMC Plant Biology* 16:74. https://doi.org/10.1186/s12870-016-0754-z
[30] Lewontin RC (1988) On measures of gametic disequilibrium. *Genetics* 120:849-852. https://doi.org/10.1093/genetics/120.3.849
[31] Ohta T, Kimura M (1971) Linkage disequilibrium between two segregating nucleotide sites under the steady flux of mutations in a finite population. *Genetics* 68:571-580. https://doi.org/10.1093/genetics/68.4.571
[32] Weir BS, Hill WG (1980) Effect of mating structure on variation in linkage disequilibrium. *Genetics* 95:477-488. https://doi.org/10.1093/genetics/95.2.477
[33] Hudson RR (2001) Two-Locus Sampling Distributions and Their Application. *Genetics* 159:1805-1817. https://doi.org/10.1093/genetics/159.4.1805
[34] McVean GAT (2002) A Genealogical Interpretation of Linkage Disequilibrium. *Genetics* 162:987-991. https://doi.org/10.1093/genetics/162.2.987
[35] Reich DE, Cargill M, Bolk S, et al. (2001) Linkage disequilibrium in the human genome. *Nature* 411:199-204. https://doi.org/10.1038/35075590
[36] Li N, Stephens M (2003) Modeling Linkage Disequilibrium and Identifying Recombination Hotspots Using Single-Nucleotide Polymorphism Data. *Genetics* 165:2213-2233. https://doi.org/10.1093/genetics/165.4.2213
[37] Crawford DC, Bhangale T, Li N, et al. (2004) Evidence for substantial fine-scale variation in recombination rates across the human genome. *Nature Genetics* 36:700-706. https://doi.org/10.1038/ng1376
[38] Hinch AG, Zhang G, Becker PW, et al. (2019) Factors influencing meiotic recombination revealed by whole-genome sequencing of single sperm. *Science* 363:eaau8861. https://doi.org/10.1126/science.aau8861
[39] Halldorsson BV, Palsson G, Stefansson OA, et al. (2019) Characterizing mutagenic effects of recombination through a sequence-level genetic map. *Science* 363:eaau1043. https://doi.org/10.1126/science.aau1043
[40] Paigen K, Petkov PM (2018) PRDM9 and Its Role in Genetic Recombination. *Trends in Genetics* 34:291-300. https://doi.org/10.1016/j.tig.2017.12.017
[41] Baker Z, Schumer M, Haba Y, et al. (2017) Repeated losses of PRDM9-directed recombination despite the conservation of PRDM9 across vertebrates. *eLife* 6:e24133. https://doi.org/10.7554/elife.24133
[42] Singhal S, Leffler EM, Sannareddy K, et al. (2015) Stable recombination hotspots in birds. *Science* 350:928-932. https://doi.org/10.1126/science.aad0843
[43] Lam I, Keeney S (2015) Nonparadoxical evolutionary stability of the recombination initiation landscape in yeast. *Science* 350:932-937. https://doi.org/10.1126/science.aad0814
[44] Auton A, Rui Li Y, Kidd J, et al. (2013) Genetic Recombination Is Targeted towards Gene Promoter Regions in Dogs. *PLoS Genetics* 9:e1003984. https://doi.org/10.1371/journal.pgen.1003984
[45] Altemose N, Noor N, Bitoun E, et al. (2017) A map of human PRDM9 binding provides evidence for novel behaviors of PRDM9 and other zinc-finger proteins in meiosis. *eLife* 6:e28383. https://doi.org/10.7554/elife.28383
[46] Davies B, Hatton E, Altemose N, et al. (2016) Re-engineering the zinc fingers of PRDM9 reverses hybrid sterility in mice. *Nature* 530:171-176. https://doi.org/10.1038/nature16931
[47] Peñalba JV, Wolf JBW (2020) From molecules to populations: appreciating and estimating recombination rate variation. *Nature Reviews Genetics* 21:476-492. https://doi.org/10.1038/s41576-020-0240-1
[48] Tock AJ, Henderson IR (2018) Hotspots for Initiation of Meiotic Recombination. *Frontiers in Genetics* 9:521. https://doi.org/10.3389/fgene.2018.00521
[49] Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
[50] Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376:eabl4178. https://doi.org/10.1126/science.abl4178
[51] Gershman A, Sauria MEG, Guitart X, et al. (2022) Epigenetic patterns in a complete human genome. *Science* 376:eabj5089. https://doi.org/10.1126/science.abj5089
[52] Aganezov S, Yan SM, Soto DC, et al. (2022) A complete reference genome improves analysis of human genetic variation. *Science* 376:eabl3533. https://doi.org/10.1126/science.abl3533
[53] Naish M, Alonge M, Wlodzimierz P, et al. (2021) The genetic and epigenetic landscape of the Arabidopsis centromeres. *Science* 374:eabi7489. https://doi.org/10.1126/science.abi7489
[54] Wlodzimierz P, Rabanal FA, Burns R, et al. (2023) Cycles of satellite and transposon evolution in Arabidopsis centromeres. *Nature* 618:557-565. https://doi.org/10.1038/s41586-023-06062-z
[55] Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10:uhad061. https://doi.org/10.1093/hr/uhad061
[56] Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375:eabi8264. https://doi.org/10.1126/science.abi8264
[57] Kelleher J, Wong Y, Wohns AW, et al. (2019) Inferring whole-genome histories in large population datasets. *Nature Genetics* 51:1330-1338. https://doi.org/10.1038/s41588-019-0483-y
[58] Speidel L, Forest M, Shi S, et al. (2019) A method for genome-wide genealogy estimation for thousands of samples. *Nature Genetics* 51:1321-1329. https://doi.org/10.1038/s41588-019-0484-x
[59] Speidel L, Cassidy L, Davies RW, et al. (2021) Inferring Population Histories for Ancient Genomes Using Genome-Wide Genealogies. *Molecular Biology and Evolution* 38:3497-3511. https://doi.org/10.1093/molbev/msab174
[60] Zhang BC, Biddanda A, Gunnarsson ÁF, et al. (2023) Biobank-scale inference of ancestral recombination graphs enables genealogical analysis of complex traits. *Nature Genetics* 55:768-776. https://doi.org/10.1038/s41588-023-01379-x
[61] Hubisz MJ, Williams AL, Siepel A (2020) Mapping gene flow between ancient hominins through demography-aware inference of the ancestral recombination graph. *PLOS Genetics* 16:e1008895. https://doi.org/10.1371/journal.pgen.1008895
[62] Adrion JR, Galloway JG, Kern AD (2020) Predicting the Landscape of Recombination Using Deep Learning. *Molecular Biology and Evolution* 37:1790-1808. https://doi.org/10.1093/molbev/msaa038
[63] Brandt DYC, Wei X, Deng Y, et al. (2022) Evaluation of methods for estimating coalescence times using ancestral recombination graphs. *Genetics* 221:iyac044. https://doi.org/10.1093/genetics/iyac044
[64] Hill WG (1974) Estimation of linkage disequilibrium in randomly mating populations. *Heredity* 33:229-239. https://doi.org/10.1038/hdy.1974.89
[65] Booker TR, Yeaman S, Whitlock MC (2020) Variation in recombination rate affects detection of outliers in genome scans under neutrality. *Molecular Ecology* 29:4274-4279. https://doi.org/10.1111/mec.15501
[66] Samuk K, Manzano-Winkler B, Ritz KR, et al. (2020) Natural Selection Shapes Variation in Genome-wide Recombination Rate in Drosophila pseudoobscura. *Current Biology* 30:1517-1528.e6. https://doi.org/10.1016/j.cub.2020.03.053
[67] Choi K, Zhao X, Tock AJ, et al. (2018) Nucleosomes and DNA methylation shape meiotic DSB frequency in Arabidopsis thaliana transposons and gene regulatory regions. *Genome Research* 28:532-546. https://doi.org/10.1101/gr.225599.117
[68] Lian Q, Solier V, Walkemeier B, et al. (2022) The megabase-scale crossover landscape is largely independent of sequence divergence. *Nature Communications* 13:3828. https://doi.org/10.1038/s41467-022-31509-8
[69] Wijnker E, Velikkakam James G, Ding J, et al. (2013) The genomic landscape of meiotic crossovers and gene conversions in Arabidopsis thaliana. *eLife* 2:e01426. https://doi.org/10.7554/elife.01426
[70] Henderson IR, Bomblies K (2021) Evolution and Plasticity of Genome-Wide Meiotic Recombination Rates. *Annual Review of Genetics* 55:23-43. https://doi.org/10.1146/annurev-genet-021721-033821
[71] Serra H, Lambing C, Griffin CH, et al. (2018) Massive crossover elevation via combination of HEI10 and recq4a recq4b during Arabidopsis meiosis. *Proceedings of the National Academy of Sciences* 115:2437-2442. https://doi.org/10.1073/pnas.1713071115
[72] Ziolkowski PA, Berchowitz LE, Lambing C, et al. (2015) Juxtaposition of heterozygous and homozygous regions causes reciprocal crossover remodelling via interference during Arabidopsis meiosis. *eLife* 4:e03708. https://doi.org/10.7554/elife.03708
[73] Brazier T, Glémin S (2022) Diversity and determinants of recombination landscapes in flowering plants. *PLOS Genetics* 18:e1010141. https://doi.org/10.1371/journal.pgen.1010141
[74] Otto SP, Payseur BA (2019) Crossover Interference: Shedding Light on the Evolution of Recombination. *Annual Review of Genetics* 53:19-44. https://doi.org/10.1146/annurev-genet-040119-093957
[75] Berchowitz L, Copenhaver G (2010) Genetic Interference: Don’t Stand So Close to Me. *Current Genomics* 11:91-102. https://doi.org/10.2174/138920210790886835
[76] Morgan C, Fozard JA, Hartley M, et al. (2021) Diffusion-mediated HEI10 coarsening can explain meiotic crossover positioning in Arabidopsis. *Nature Communications* 12:4674. https://doi.org/10.1038/s41467-021-24827-w
[77] Pazhayam NM, Turcotte CA, Sekelsky J (2021) Meiotic Crossover Patterning. *Frontiers in Cell and Developmental Biology* 9:681123. https://doi.org/10.3389/fcell.2021.681123
[78] Underwood CJ, Choi K, Lambing C, et al. (2018) Epigenetic activation of meiotic recombination near Arabidopsis thaliana centromeres via loss of H3K9me2 and non-CG DNA methylation. *Genome Research* 28:519-531. https://doi.org/10.1101/gr.227116.117
[79] Yelina NE, Choi K, Chelysheva L, et al. (2012) Epigenetic Remodeling of Meiotic Crossover Frequency in Arabidopsis thaliana DNA Methyltransferase Mutants. *PLoS Genetics* 8:e1002844. https://doi.org/10.1371/journal.pgen.1002844
[80] Yelina NE, Lambing C, Hardcastle TJ, et al. (2015) DNA methylation epigenetically silences crossover hot spots and controls chromosomal domains of meiotic recombination in Arabidopsis. *Genes & Development* 29:2183-2202. https://doi.org/10.1101/gad.270876.115
[81] Lambing C, Kuo PC, Tock AJ, et al. (2020) ASY1 acts as a dosage-dependent antagonist of telomere-led recombination and mediates crossover interference in Arabidopsis. *Proceedings of the National Academy of Sciences* 117:13647-13658. https://doi.org/10.1073/pnas.1921055117
[82] Ohta T, Kimura M (1969) Linkage disequilibrium at steady state determined by random genetic drift and recurrent mutation. *Genetics* 63:229-238. https://doi.org/10.1093/genetics/63.1.229
[83] Lewontin RC, Kojima K (1960) The evolutionary dynamics of complex polymorphisms. *Evolution* 14:458-472. https://doi.org/10.1111/j.1558-5646.1960.tb03113.x
[84] Hedrick PW (1987) Gametic disequilibrium measures: proceed with caution. *Genetics* 117:331-341. https://doi.org/10.1093/genetics/117.2.331
[85] VanLiere JM, Rosenberg NA (2008) Mathematical properties of the r2 measure of linkage disequilibrium. *Theoretical Population Biology* 74:130-137. https://doi.org/10.1016/j.tpb.2008.05.006
[86] Hill WG, Weir BS (1988) Variances and covariances of squared linkage disequilibria in finite populations. *Theoretical Population Biology* 33:54-78. https://doi.org/10.1016/0040-5809(88)90004-4
[87] Szostak JW, Orr-Weaver TL, Rothstein RJ, Stahl FW (1983) The double-strand-break repair model for recombination. *Cell* 33:25-35. https://doi.org/10.1016/0092-8674(83)90331-8
[88] Allers T, Lichten M (2001) Differential timing and control of noncrossover and crossover recombination during meiosis. *Cell* 106:47-57. https://doi.org/10.1016/S0092-8674(01)00416-0
[89] Mancera E, Bourgon R, Brozzi A, Huber W, Steinmetz LM (2008) High-resolution mapping of meiotic crossovers and non-crossovers in yeast. *Nature* 454:479-485. https://doi.org/10.1038/nature07135
[90] Hunter N (2015) Meiotic recombination: the essence of heredity. *Cold Spring Harbor Perspectives in Biology* 7:a016618. https://doi.org/10.1101/cshperspect.a016618
[91] Foss E, Lande R, Stahl FW, Steinberg CM (1993) Chiasma interference as a function of genetic distance. *Genetics* 133:681-691. https://doi.org/10.1093/genetics/133.3.681
[92] McPeek MS, Speed TP (1995) Modeling interference in genetic recombination. *Genetics* 139:1031-1044. https://doi.org/10.1093/genetics/139.2.1031
[93] Broman KW, Weber JL (2000) Characterization of human crossover interference. *The American Journal of Human Genetics* 66:1911-1926. https://doi.org/10.1086/302923
[94] Zhang L, Liang Z, Hutchinson J, Kleckner N (2014) Crossover patterning by the beam-film model: analysis and implications. *PLoS Genetics* 10:e1004042. https://doi.org/10.1371/journal.pgen.1004042
[95] Jeffreys AJ, May CA (2004) Intense and highly localized gene conversion activity in human meiotic crossover hot spots. *Nature Genetics* 36:151-156. https://doi.org/10.1038/ng1287
[96] Parvanov ED, Petkov PM, Paigen K (2010) Prdm9 controls activation of mammalian recombination hotspots. *Science* 327:835. https://doi.org/10.1126/science.1181495
[97] Berg IL, Neumann R, Lam KWG, et al. (2010) PRDM9 variation strongly influences recombination hot-spot activity and meiotic instability in humans. *Nature Genetics* 42:859-863. https://doi.org/10.1038/ng.658
[98] Grey C, Baudat F, de Massy B (2018) PRDM9, a driver of the genetic map. *PLOS Genetics* 14:e1007479. https://doi.org/10.1371/journal.pgen.1007479
[99] Axelsson E, Webster MT, Ratnakumar A, et al. (2012) Death of PRDM9 coincides with stabilization of the recombination landscape in the dog genome. *Genome Research* 22:51-63. https://doi.org/10.1101/gr.124123.111
[100] Brick K, Smagulova F, Khil P, Camerini-Otero RD, Petukhova GV (2012) Genetic recombination is directed away from functional genomic elements in mice. *Nature* 485:642-645. https://doi.org/10.1038/nature11089
[101] Coop G, Wen X, Ober C, Pritchard JK, Przeworski M (2008) High-resolution mapping of crossovers reveals extensive variation in fine-scale recombination patterns among humans. *Science* 319:1395-1398. https://doi.org/10.1126/science.1151851
[102] Kong A, Thorleifsson G, Gudbjartsson DF, et al. (2010) Fine-scale recombination rate differences between sexes, populations and individuals. *Nature* 467:1099-1103. https://doi.org/10.1038/nature09525
[103] McVean GAT, Awadalla P, Fearnhead P (2002) A coalescent-based method for detecting and estimating recombination from gene sequences. *Genetics* 160:1231-1241. https://doi.org/10.1093/genetics/160.3.1231
[104] Stumpf MPH, McVean GAT (2003) Estimating recombination rates from population-genetic data. *Nature Reviews Genetics* 4:959-968. https://doi.org/10.1038/nrg1227
[105] Kamm JA, Spence JP, Chan J, Song YS (2016) Two-locus likelihoods under variable population size and fine-scale recombination rate estimation. *Genetics* 203:1381-1399. https://doi.org/10.1534/genetics.115.184820
[106] Dapper AL, Payseur BA (2018) Effects of demographic history on the detection of recombination hotspots from linkage disequilibrium. *Molecular Biology and Evolution* 35:335-353. https://doi.org/10.1093/molbev/msx272
[107] Nordborg M, Tavaré S (2002) Linkage disequilibrium: what history has to tell us. *Trends in Genetics* 18:83-90. https://doi.org/10.1016/S0168-9525(02)02557-X
[108] Chakraborty R, Weiss KM (1988) Admixture as a tool for finding linked genes and detecting that difference from allelic association between loci. *Proceedings of the National Academy of Sciences* 85:9119-9123. https://doi.org/10.1073/pnas.85.23.9119
[109] Pfaff CL, Parra EJ, Bonilla C, et al. (2001) Population structure in admixed populations: effect of admixture dynamics on the pattern of linkage disequilibrium. *The American Journal of Human Genetics* 68:198-207. https://doi.org/10.1086/316935
[110] Hill WG, Robertson A (1966) The effect of linkage on limits to artificial selection. *Genetical Research* 8:269-294. https://doi.org/10.1017/S0016672300010156
[111] Felsenstein J (1974) The evolutionary advantage of recombination. *Genetics* 78:737-756. https://doi.org/10.1093/genetics/78.2.737
[112] Charlesworth B, Morgan MT, Charlesworth D (1993) The effect of deleterious mutations on neutral molecular variation. *Genetics* 134:1289-1303. https://doi.org/10.1093/genetics/134.4.1289
[113] Barton NH (1995) Linkage and the limits to natural selection. *Genetics* 140:821-841. https://doi.org/10.1093/genetics/140.2.821
[114] Otto SP, Barton NH (1997) The evolution of recombination: removing the limits to natural selection. *Genetics* 147:879-906. https://doi.org/10.1093/genetics/147.2.879
[115] Kirkpatrick M (2010) How and why chromosome inversions evolve. *PLoS Biology* 8:e1000501. https://doi.org/10.1371/journal.pbio.1000501
[116] Thompson MJ, Jiggins CD (2014) Supergenes and their role in evolution. *Heredity* 113:1-8. https://doi.org/10.1038/hdy.2014.20
[117] Charlesworth B, Charlesworth D (2000) The degeneration of Y chromosomes. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 355:1563-1572. https://doi.org/10.1098/rstb.2000.0717
[118] Browning SR, Browning BL (2011) Haplotype phasing: existing methods and new developments. *Nature Reviews Genetics* 12:703-714. https://doi.org/10.1038/nrg3054
[119] Price AL, Patterson NJ, Plenge RM, Weinblatt ME, Shadick NA, Reich D (2006) Principal components analysis corrects for stratification in genome-wide association studies. *Nature Genetics* 38:904-909. https://doi.org/10.1038/ng1847
[120] Mieulet D, Aubert G, Bres C, et al. (2018) Unleashing meiotic crossovers in crops. *Nature Plants* 4:1010-1016. https://doi.org/10.1038/s41477-018-0311-x
[121] Epstein R, Sajai N, Zelkowski M, Zhou A, Robbins KR, Pawlowski WP (2023) Exploring impact of recombination landscapes on breeding outcomes. *Proceedings of the National Academy of Sciences* 120:e2205785119. https://doi.org/10.1073/pnas.2205785119
[122] Taagen E, Bogdanove AJ, Sorrells ME (2020) Counting on crossovers: controlled recombination for plant breeding. *Trends in Plant Science* 25:455-465. https://doi.org/10.1016/j.tplants.2019.12.017
[123] Rodgers-Melnick E, Bradbury PJ, Elshire RJ, et al. (2015) Recombination in diverse maize is stable, predictable, and associated with genetic load. *Proceedings of the National Academy of Sciences* 112:3823-3828. https://doi.org/10.1073/pnas.1413864112
[124] Marand AP, Jansky SH, Zhao H, et al. (2017) Meiotic crossovers are associated with open chromatin and enriched with Stowaway transposons in potato. *Genome Biology* 18:203. https://doi.org/10.1186/s13059-017-1326-8
[125] Keeney S, Giroux CN, Kleckner N (1997) Meiosis-specific DNA double-strand breaks are catalyzed by Spo11, a member of a widely conserved protein family. *Cell* 88:375-384. https://doi.org/10.1016/S0092-8674(00)81876-0
