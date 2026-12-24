# 第 60 章 完整基因组与结构变异

**地位：结构变异常见且往往很大已验证（在已调查的人类队列和若干作物物种中成立，不过每个基因组的计数取决于测序技术和识别方法；现代证据 [13, 14, 16, 20, 83, 85, 103]）；图泛基因组消除参考偏倚部分验证（在已检验的人类和作物队列中，变异图和泛基因组参考相比单一线性参考基因组改善了读段比对、变异发现和基因分型，但代表性不足的群体仍保留初始发布版本中缺失的序列和变异；现代证据 [23, 30, 32, 34, 84]）；重复序列和着丝粒进化迅速已验证（在已检验的人类、猿类和 *Arabidopsis* 基因组的着丝粒卫星序列阵列以及 2013 年调查的 282 种动植物的高拷贝串联重复中成立 [40]，而减数分裂驱动和其他过程的相对作用仍在研究中；现代证据 [42, 45, 49, 53, 58]）。**

## 60.1 内容与历史

### 60.1.1 理论的陈述

结构变异包括显微和亚显微水平的缺失、重复、大尺度拷贝数变异、插入、倒位和易位 [1]。在三个三人家系 [13] 和一个基准集 [73] 中，结构变异均按至少 50 碱基对的长度进行识别。在人类基因组比较中，结构变异改变的碱基对数量多于点突变 [2]；结构变异构成了人类基因组之间变异核苷酸的大部分 [12]。它们可以影响分子和细胞过程、表型及疾病 [3]，在表达数量性状位点处表现出富集 [12]，并显示出与疾病的关联以及对生物学机制的可能影响 [4]。由于可用基因组技术固有的局限性，结构变异的检测在历史上一直很困难 [4]。基因组图旨在减少参考偏倚 [22]，已有报道称 vg 能有效消除参考偏倚 [23]（见第 29 章），而着丝粒 DNA 则进化迅速 [37, 41]。

### 60.1.2 历史与关键论文

早期人类基因组分析将 SNP 识别为变异的主要来源 [1]。2004 年，在无亲缘关系的个体中发现了 255 个包含基因组不平衡的位点 [6]；对 20 名个体进行的代表性寡核苷酸微阵列分析发现了 76 个长度约 100 千碱基及以上的独特拷贝数多态 [7]。2006 年，对 270 名 HapMap 个体的分析得到了 1,447 个拷贝数可变区域（360 兆碱基，占 12%） [8]。2010 年，瓦片微阵列定位了 11,700 个 >443 bp 的拷贝数变异 [9]；2011 年，全基因组测序在 185 名人类个体中定位了 22,025 个缺失和另外 6,000 个结构变异 [10]；2015 年，短读长测序在 2,504 个基因组中定位了八类结构变异 [12]。

2005 年，*Streptococcus agalactiae* 测序研究 [35] 和一篇微生物综述 [36] 定义了核心与非必需泛基因组（见第 29 章）。2007 年，测序工作产生了一个源自高度纯合基因型的葡萄基因组序列 [105] 和一个杂合黑皮诺组装（同源染色体差异达 11.2%） [106]。2001 年的一篇综述强调，尽管染色体分离保守，着丝粒却进化迅速 [37]；2014 年的建模研究刻画了人类 X 和 Y 染色体的卫星序列 [43]。2015 年，对单倍体 CHM1 的单分子实时测序闭合或延伸了 GRCh37 剩余中间缺口的 55% [60]。后续工作先后报道了 2017 年的基因组图 [22]、2018 年的超长纳米孔读段（N50 >100 kb） [61] 和变异图 [23]、2019 年的高保真读段（准确度 99.8%，平均长度 13.5 kb） [62]、2022 年完整的 T2T-CHM13 [48]，以及 2023 年人类泛基因组参考的首个发布版本 [32]。

## 60.2 预测

### 60.2.1 结构变异常见且往往很大

结构变异（SV）可分为平衡的或不平衡的 [12]，在每个基因组中可构成数百万个核苷酸的异质性 [1]，且改变的碱基对数量多于点突变 [2]；识别它们的方法针对不同类别、合子型和长度范围 [5]。相关方法可发现数千个变异 [4]；人类基因组中有 4.8–9.5% 贡献于 CNV，其中约 100 个基因可被缺失而无明显影响 [11]。SV 难以用短读长数据解析 [15]。多平台分析报道的检出量比大多数标准高通量测序研究高出 3 至 7 倍 [13]；长读长发现变异向人类染色体末端 5 Mbp 存在 9 倍偏倚（涵盖近 55% 的 VNTR） [14]。高频缺失表现出基因破坏的耗竭 [10]。据估计，罕见 SV 占每个基因组中罕见蛋白截短事件的 25–29%（作用于破坏或重复编码区的 SV 的选择与有害 SNV 高度相关；作用于蛋白截短变异的选择强于非编码区） [16]，以及罕见高影响编码等位基因的 4.0–11.2% [17]；常见 CNV 无法解释遗传力缺口（见第 30 章） [9]。

### 60.2.2 图泛基因组消除参考偏倚

线性参考基因组在每个位点只代表一个版本，从而导致读段比对偏倚 [23]；基因组图有望改善变异识别 [22]，而人类参考基因组融合了 >20 人的序列，其中一人构成了大部分序列 [33]。泛基因组汇集了一个物种中的全部 DNA 序列（见第 29 章） [29]。变异图是双向 DNA 序列图，可紧凑地表示群体变异，包括倒位和重复等大尺度结构变异 [23]。`vg` 相比线性比对提高了准确度 [23]，并能利用 SV 目录从短读长对 SV 进行基因分型 [26]；Giraffe 改善了多态区域的比对 [25]；`minigraph` 保留了线性参考基因组坐标 [27]；泛基因组图在比对、变异识别和基因分型方面实现了更优表现 [28]；Paragraph 的准确度优于现有基因分型工具 [31]；PanGenie 的改进在大型插入（≥50 bp）和重复区域变异上尤为显著 [30]。

![图 60.1](../figures/ch60/fig60_1_variation_graph_sv.png)

**图 60.1. 结构变异位点上的变异图。** 子图（a）展示变异图模型中一条线性参考路径以及代表插入、缺失和倒位的备选双向图路径。子图（b）对比了短读长比对到单一线性参考基因组与跨备选多态图路径比对的情况。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig60_1_variation_graph_sv.py`](../scripts/fig60_1_variation_graph_sv.py) 生成。
数据来源：图的表示来自 [23, 27]；[需补引: 单个人类位点上同时展示插入、缺失和倒位路径的公开数据集]。

### 60.2.3 重复序列和着丝粒进化迅速

重复 DNA 占真核生物基因组的很大一部分 [39]，覆盖了人类基因组的近一半 [47]，而转座元件构成了真核生物基因组的主要组成部分（见第 15 章和第 17 章） [46]。真核生物着丝粒是动粒形成的染色体位点 [41]。染色体分离机制高度保守，但着丝粒染色质特有的 DNA 和蛋白质成分却进化迅速 [37]。在大多数已研究的动植物中，着丝粒包含兆碱基尺度的串联重复阵列 [40]。对结合着丝粒 DNA 的蛋白质的进化研究提示，遗传冲突是着丝粒复杂性的基础 [38]。不对称的雌性减数分裂产生有利于自私着丝粒的选择压力，使其偏向传递至卵细胞，这种着丝粒驱动可以解释着丝粒 DNA 和着丝粒结合蛋白的快速进化（见第 25 章） [42]；兆碱基长度的卫星序列着丝粒出现在具有不对称雌性减数分裂的动植物中，这种减数分裂造成着丝粒竞争 [41]。在两个杂交小鼠模型中，扩增的自私着丝粒招募微管去稳定因子，从而从朝向极体的纺锤体微管上脱离 [42]。其他过程也起到了作用：频繁发生的近着丝粒断裂修复可能加速序列变化 [41]，而 *Arabidopsis* 着丝粒则经历逆转座子破坏与卫星序列均质化相互对抗的循环 [44, 45]。

![图 60.5](../figures/ch60/fig60_5_repeat_centromere_satellite_evolution.png)

**图 60.5. 卫星重复序列、着丝粒与端粒末端的快速进化。** (a) 分层的着丝粒结构与染色体标志：染色体两端由串联的 TTAGGG 端粒重复和 shelterin 保护帽封端；着丝粒核心是较年轻、已均一化的高阶重复（HOR）卫星阵列，其上是组成活性动粒的 CENP-A 核小体，两侧是较古老、已分化的卫星层，其间夹有转座子插入（LINE 和 LTR）[37, 40, 41]。(b) 不等交换驱动拷贝数快速变化：错位配对的串联重复阵列之间发生不等交换或姐妹染色单体交换，使各含 6 个重复的两条阵列（6 + 6 = 12）产生分别含 7 个和 5 个重复的两条重组阵列（7 + 5 = 12），一条扩增、一条收缩 [39]。(c) 着丝粒驱动与动粒协同进化：在雌性不对称减数分裂中，扩增的自私着丝粒优先进入卵细胞而不是极体，这种驱动促使 CENP-A 等动粒蛋白与快速进化的卫星阵列发生快速的适应性协同进化 [38, 41, 42]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[37, 38, 39, 40, 41, 42]。

## 60.3 支持证据

### 60.3.1 人类泛基因组草图

2023 年，人类泛基因组参考联盟发布了基于 47 个分相二倍体组装的首个发布版本人类泛基因组 [32]。相对于 GRCh38，该版本新增了 1.19 亿 bp 常染色质多态序列（其中约 9,000 万来自结构变异）和 1,115 个基因重复，使短读长小变异发现错误减少了 34%，并使每个单倍型检测到的 SV 增加了 104% [32]。另外两个数据集也报道了 GRCh38 中缺失的序列：910 名非洲裔个体贡献了 296,485,284 bp [24]，而来自中国 36 个少数民族的 58 名个体新增了 1.89 亿 bp [34]。在计算工具方面，`vg` 能在人类基因组尺度上将读段比对到变异图，且准确度高于线性参考基因组 [23]；`minigraph` 紧凑编码了当前参考基因组中缺失的数万个 SV [27]；Giraffe 改善了多态区域的比对 [25]；PanGenie 则利用单倍型解析的泛基因组进行基因分型 [30]。

### 60.3.2 完整的人类基因组

早期人类参考基因组留下了 8% 未完成的基因组区域 [48]。完整染色体组装解析了人类 X 染色体上约 3.1 Mb 的着丝粒卫星序列阵列 [52] 以及 8 号染色体上 2.08 Mb 的着丝粒 α 卫星序列阵列 [53]。2022 年，T2T-CHM13 呈现了覆盖除 Y 染色体外所有染色体的完整 30.55 亿碱基对人类基因组，新增了近 2 亿碱基对和 1,956 个基因预测（其中 99 个预测为蛋白编码基因），涵盖着丝粒、片段重复和近端着丝粒染色体的短臂 [48]。着丝粒周边和着丝粒重复序列占 6.2%（189.9 兆碱基） [49]，片段重复达到 7.0%（218 Mbp） [50]。T2T-CHM13 在 3,202 个短读长样本和 17 个长读长样本中均改善了读段比对和变异识别 [51]。2023 年，T2T-Y 完成了 HG002 的 Y 染色体组装，新增超过 3,000 万碱基对和 41 个蛋白编码基因 [54]，而 43 条组装的人类 Y 染色体揭示了广泛的结构变异与 Yq12 重复序列变异（第 26 章） [55]。

![图 60.2](../figures/ch60/fig60_2_complete_chromosome.png)

**图 60.2. 一条完整人类染色体的结构。** 子图（a）展示人类 8 号染色体的无缺口端粒到端粒组装，标注了 2.08 Mb 的着丝粒 α 卫星序列阵列、644 kb 的 β-防御素拷贝数多态以及位于 8q21.2 的 863 kb 可变数目串联重复。子图（b）放大着丝粒阵列，展示被富含 CENP-A 核小体的 73 kb 低甲基化区域打断的整体甲基化状态，并附带 T2T-CHM13 的片段重复与着丝粒周边重复序列注释。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig60_2_complete_chromosome.py`](../scripts/fig60_2_complete_chromosome.py) 生成。
数据来源： [48, 49, 50, 53]。

### 60.3.3 结构变异目录

在 2,504 个短读长基因组中定位了八类 SV [12]，3,202 个高覆盖度基因组进一步扩大了变异发现 [18]；高覆盖度基因组测序在 14,891 个 gnomAD 基因组中发现了 433,371 个 SV [16]，而 17,795 个深度测序基因组产生了 158,991 个超罕见 SV [17]。三个多平台三人家系在每个基因组中检出 27,622 个 SV（≥50 bp），比大多数标准高通量测序研究高出 3 至 7 倍 [13]。长读长在 15 个基因组中解析了 99,604 个 SV（向染色体末端 5 Mbp 存在 9 倍偏倚） [14]，在 3,622 名冰岛人中每人中位数为 22,636 个 SV [20]，并解析了 64 个多样性基因组中的 SV [15]；来自 65 个多样性基因组的 130 个单倍型解析组装完全解析了 1,852 个复杂 SV [58]。在 236 个基因组（125 个群体）中，缺失受到更强的选择，重复表现出更强的群体特异结构，且大洋洲群体保留了推测起源于古老丹尼索瓦人谱系的大型重复（第 12 章和第 19 章） [76]；适应性 SV 和 CNV 可能是美拉尼西亚人中正选择的靶标 [75]。

![图 60.3](../figures/ch60/fig60_3_sv_counts_technologies.png)

**图 60.3. 不同测序技术和基准下的结构变异计数。** 子图（a）比较了每个人类基因组的结构变异计数，包括三个三人家系的多平台发现（每个基因组 27,622 个 ≥50 bp 的 SV 和 156 个倒位，比包括千人基因组计划在内的大多数标准高通量测序研究高出 3 至 7 倍）、3,622 名冰岛人的群体尺度长读长测序（中位数 22,636 个 SV：13,353 个插入和 9,474 个缺失），以及利用 130 个近乎完整组装开展的短读长泛基因组推断（每人 26,115 个 SV）。子图（b）总结了 Genome in a Bottle 的 HG002 一级生殖系基准集（在 2.51 Gbp 范围内包含 5,262 个插入和 4,095 个缺失，均 ≥50 bp）。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig60_3_sv_counts_technologies.py`](../scripts/fig60_3_sv_counts_technologies.py) 生成。
数据来源： [13, 20, 58, 73]；[需补引: 子图（a）中每个基因组计数所用的公开数据集]。

## 60.4 反面证据与难点

### 60.4.1 重复序列组装仍然困难

重复 DNA 会造成比对和组装歧义，而短读长会加剧这一问题 [47]。超长纳米孔读段（N50 >100 kb，最长可达 882 kb）使连续性提高了一倍以上（NG50 从约 3 Mb 增至约 6.4 Mb），并组装出了 4 Mb 的 MHC 位点 [61]；HiFi 读段平均长度 13.5 kb，准确度达 99.8% [62]。Flye 相比现有组装工具使人类基因组组装连续性（NGA50）几乎翻倍 [63]；`hifiasm` 力求保留所有单倍型的连续性 [65]；HiCanu 组装了实质上为单倍体的 CHM13，尽管在最具挑战性的区域仍残留缺口和错误 [64]。在六个脊椎动物谱系的 16 个物种中，未解析的复杂重复序列和单倍型杂合性是组装错误的主要来源 [67]。CHM13 是一个完全性葡萄胎基因组 [52]，而 T2T-CHM13 处理了人类基因组剩余的 8% [48]；在 HG002 上，Verkko 无缺口地组装了 46 条二倍体染色体中的 20 条 [66]。

### 60.4.2 由短读长对结构变异基因分型

短读长限制了对重复区域的刻画 [30]，而 CHM1 的单分子测序解析了 26,079 个常染色质 SV，其中大多数此前未曾报道 [60]。一项涵盖 69 种算法的基准评估报道，准确度取决于 SV 类型和长度范围，并得出结论称需要审慎选择，且特定的重叠算法组合有望提供更高准确度 [71]。对 10 种 SV 识别工具的评估刻画了事件大小与类型、测序特征及基因组背景对性能的影响 [72]。长程技术需要新的生物信息学方法 [69]：NGMLR 和 Sniffles 对系统性短读长错误进行了分类 [68]，而 cuteSV 实现了高于最先进工具的检出率和扩展性能 [70]。Giraffe 改善了多态区域的比对 [25]；Paragraph 用序列图对 SV 进行基因分型 [31]；PanGenie 利用单倍型解析的泛基因组和短读长 k-mer [30]；在 12 株酵母中，由比对后的从头组装构建的 `vg` 图相比基于 VCF SV 目录构建的图改善了基因分型 [26]。

### 60.4.3 哪些样本具有代表性？

学界需要一个对全球常见变异具代表性的高质量人类参考基因组 [33]；不同生物的泛基因组呈现出关键差异，这很可能源于不同的进化历史 [95]。对 910 名非洲裔个体的测序组装出了 GRCh38 中缺失的 296,485,284 bp [24]。一个泛基因组发布版本包含 47 个二倍体组装 [32]，而来自中国 36 个少数民族的 58 名个体贡献了近期发布的一个泛基因组参考中未曾报道的 590 万个小变异和 34,223 个 SV [34]。在 53,831 个 TOPMed 基因组中，超过 4 亿个变异里有 97% 的频率 <1%，46% 为单例变异 [19]；17,795 个基因组包含 158,991 个超罕见 SV [17]。这可能意味着小规模参考队列会漏掉罕见或群体特异的变异，而且样本选择可能影响代表性不足群体中的变异发现。

## 60.5 地位与理由

### 60.5.1 地位标签及其理由

**已验证**等级基于至少两篇独立参考文献中的直接检验。结构变异的丰富程度为**已验证**：多项研究报道每人携带 27,622 个 [13]、中位数 22,636 个 [20] 和 26,115 个 SV [58]，433,371 个 [16] 和 158,991 个超罕见 SV [17]，此外还包括水稻中的 171,072 个 [83]、番茄中的 238,490 个 [85] 和葡萄中的 236,449 个 SV [103]，不过具体计数取决于测序技术 [13] 和识别工具 [71, 72]。3.9% 的样本携带罕见兆碱基尺度 SV [16]，2% 的个体携带超罕见兆碱基尺度 SV [17]。图泛基因组消除偏倚为**部分验证**：检验报道了更好的比对 [23]、基因分型 [30]、小变异错误减少 34% 且单倍型 SV 增加 104% [32]，以及番茄遗传力提高 24% [84]；非洲泛基因组比 GRCh38 多约 10% 的 DNA（GRCh38 缺失 296,485,284 bp） [24]，但近期发布的一个泛基因组参考中未曾报道 590 万个小变异和 34,223 个 SV [34]。着丝粒快速进化为**已验证**：检验报道超过约 5,000 万年后几乎无同源性 [40]、卫星序列突变速率估计快超过 2.2 倍 [53]、长度变异高达 30 倍 [58]，以及转座子入侵并通过卫星序列均质化加以清除 [45]；着丝粒驱动可以解释快速进化 [42]，而近着丝粒断裂修复可能也有贡献 [41]，但二者的相对贡献尚无定论。

### 60.5.2 什么结果会改变判断

如果在尚未研究的真核生物谱系中获得的完整长读长组装显示出几乎没有结构多态的基因组，则可能缩小结构变异丰富程度**已验证**等级的分类学限定范围。如果具全球代表性的图参考被表明能在先前未抽样的队列中消除读段比对和基因分型的群体特异差异，则可能使图泛基因组的判断从**部分验证**转向**已验证**。相反，如果独立基准评估表明更大的图会增加比对歧义或未能优于改进后的线性参考基因组，则可能使该判断转向**有争议**。在着丝粒方面，在更多动植物谱系中同时开展减数分裂传递偏倚的直接实验检验以及断裂修复与转座子清除的比较测量，将有助于阐明哪种进化力量占主导地位。

## 60.6 植物、作物与葡萄

### 60.6.1 作物泛基因组

单一植物参考基因组无法代表物种多样性，可变基因往往富含胁迫相关基因 [93]；作物泛基因组显示出基因组内容变异 [94]；CNV 贡献于驯化 [91]。玉米表现出自交系 CNV/PAV [79]、一个 *tb1* *Hopscotch* 增强子 [80]、仅在部分品系中表达的转录本 [78] 以及 26 个组装 [81]。PAV 影响近 20% 的 *Brassica oleracea* 基因 [90] 以及 *B. napus* 的性状 [88]；水稻研究涵盖 66 个组装 [89]、3,000 个基因组 [92] 和 33 份图泛基因组种质 [83]。大豆的泛基因组图（来自 2,898 份种质的 26 个从头组装以及 3 个已有基因组）对这 2,898 份种质的 SV 进行了基因分型 [82]。在 20 个大麦品种中，一个倒位可能源自诱变育种，另一个则与地理分布范围扩展紧密连锁 [86]；六倍体小麦的 10 个染色体级拟分子组装和 5 个支架序列组装揭示了广泛的结构重排以及来自野生近缘种的渐渗 [87]。番茄（100 个品系，238,490 个 SV）具有多个改变基因剂量和表达的 SV，影响果实风味、大小和产量 [85]；一个基于 838 个基因组的图将 20,323 个性状的遗传力从 0.33 提高到 0.41（增加 24%） [84]。

### 60.6.2 葡萄的结构变异

一个纯合葡萄基因组序列揭示了三个祖先基因组对葡萄单倍体基因组的贡献 [105]，黑皮诺同源染色体差异达 11.2% [106]，分相的赤霞珠组装识别出了杂合编码区 SV [104]。霞多丽中七分之一的基因为半合子；强纯化选择作用于 SV，尤其是倒位和易位，但 SV 在克隆繁殖谱系中以隐性杂合体形式累积，并界定了包括性别决定和浆果颜色位点在内的野生—栽培分化异常区域 [96]。1,620 个标记可区分 15 个霞多丽克隆 [97]；白丹魄的类染色体碎裂模式导致了 313 个基因的半合子缺失，其中包括花青素着色相关的 *MYB* 基因，且重排染色体缺乏有性传递与低配子活力相关 [98]。对 204 个基因组的分析支持西亚的单次驯化 [99]，而对 3,525 份种质的分析支持约 1.1 万年前在西亚和高加索发生的两次驯化 [100]。相关资源包括 PN_T2T [101]、一个由九个北美野生葡萄基因组构建的无参考偏倚超级泛基因组——其涵盖了性别决定和皮尔斯病抗性变异并识别出耐盐性位点 [102]，以及 Grapepan v.1.0——当纳入结构变异后，其估计遗传力平均提高了 22.78% [103]。

![图 60.4](../figures/ch60/fig60_4_grapevine_structural_variants.png)

**图 60.4. 葡萄中的结构变异、克隆杂合性与泛基因组资源。** 子图（a）展示葡萄二倍体结构杂合性与克隆谱系中的变异动态：黑皮诺同源染色体差异达 11.2% [106]，霞多丽中七分之一的基因为半合子 [96]，分相的赤霞珠组装识别出杂合编码区 SV [104]；强纯化选择作用于 SV（尤其是倒位和易位），但 SV 在克隆繁殖谱系中以隐性杂合体形式累积（1,620 个标记可区分 15 个霞多丽克隆 [97]），并界定包括性别决定和浆果颜色位点在内的野生—栽培分化异常区域 [96]；此外，白丹魄的类染色体碎裂模式导致包括花青素着色相关 *MYB* 基因在内的 313 个基因发生半合子缺失，且重排染色体缺乏有性传递与低配子活力相关 [98]。子图（b）概括葡萄参考基因组与泛基因组资源的发展——从揭示三个祖先基因组贡献的纯合基因组 [105]、分相组装 [104, 106] 与 PN_T2T [101]，到由九个北美野生葡萄基因组构建的无参考偏倚超级泛基因组（涵盖性别决定、皮尔斯病抗性及耐盐性位点） [102]，再到 Grapepan v.1.0（包含 236,449 个葡萄 SV，纳入结构变异后估计遗传力平均提高 22.78%） [103]。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig60_4_grapevine_structural_variants.py`](../scripts/fig60_4_grapevine_structural_variants.py) 生成。
数据来源： [96, 97, 98, 101, 102, 103, 104, 105, 106]；[需补引: 此子图的公开数据集]。

## 60.7 用公开数据检验

### 60.7.1 数据

扩展后的 3,202 样本千人基因组计划资源（含 602 个三人家系）完全开放，无获取或使用限制 [18]。gnomAD 结构变异参考（433,371 个变异，14,891 个基因组）可通过 gnomAD 浏览器免费获取 [16]，TOPMed 数据（53,831 个样本）可通过 dbGaP 获取 [19]。Genome in a Bottle 提供来自一名已签署广泛知情同意的个人基因组计划男性子代（其细胞和 DNA 均可广泛获取）的序列解析基准集，共包含 12,745 个 ≥50 bp 生殖系变异识别结果（7,281 个插入、5,464 个缺失），其中 9,357 个（5,262 个插入、4,095 个缺失）位于覆盖 2.51 Gbp 的一级基准区域内 [73]。更多数据集分别描述于 [48]（T2T-CHM13）、 [54]（T2T-Y）、 [32]（47 个分相二倍体组装）、 [15]（64 个多样性人类基因组）和 [57]（六种猿类）；全球人类泛基因组资源规划另行概述于 [33]。

### 60.7.2 工具

短读长、高噪声长读长以及百兆碱基级重叠群的两两比对可使用 `minimap2` 完成，该工具采用分裂读段比对和凹缺口罚分 [74]。长读长从头组装工具包括用于易错读段重复图组装的 Flye [63]、用于分相二倍体组装的 FALCON 和 FALCON-Unzip [104]、用于对片段重复和卫星序列进行 HiFi 组装的 HiCanu [64]、用于从 HiFi 读段构建分相组装图的 `hifiasm` [65]，以及结合 HiFi 图与超长纳米孔读段实现自动化二倍体端粒到端粒组装的 Verkko [66]。在泛基因组图和短读长基因分型方面，`vg` 构建变异图 [23, 26] 并利用广义压缩后缀数组比对读段 [23]，`minigraph` 构建保留参考坐标的图 [27]，Giraffe 跨多态泛基因组区域比对短读长 [25]，Paragraph 利用序列图对结构变异进行基因分型 [31]，PanGenie 则依据短读长 k-mer 计数和单倍型解析的泛基因组开展基于 k-mer 的基因组推断 [30]。直接基于长读长的结构变异识别由 NGMLR 配合 Sniffles [68] 以及 cuteSV [70] 实现。

### 60.7.3 分析

检验结构变异检测需先将候选识别集与序列解析的真值集（如 Genome in a Bottle 一级基准区域）进行比较，以定量 ≥50 bp 插入和缺失的假阳性与假阴性 [73]。由于准确度取决于变异类型和长度范围 [71]，也取决于事件长度和类型、测序特征及基因组背景 [72]，基准评估应检验单个识别工具；据报道，特定的重叠识别工具组合有望提供更高准确度 [71]。在群体数据集中，选择检验将破坏编码区的结构变异等位基因频率与非编码变异及 SNV 功能缺失不耐受度进行比较 [16]，而群体分层以及与全基因组关联位点的连锁不平衡则用于检验潜在的适应性或调控作用 [12, 75]；唾液淀粉酶基因 *AMY1* 的拷贝数在高淀粉和低淀粉饮食的人类群体之间不同，这是对拷贝数可变基因的正选择的一个例子 [77]。在着丝粒方面，将序列和表观遗传数据比对到 T2T-CHM13 等完整组装上，可直接测量个体间的卫星序列重排和多样性 [49]。

### 60.7.4 什么结果会推翻这一框架

已有多种方法针对不同类别、合子型和长度范围的结构变异 [5]，而泛基因组表示的是整个物种或群体中的序列，而不是单个个体中的序列 [95]。基准评估表明，现有识别工具存在依赖长度和基因组背景的错误 [71, 72]，需要序列解析的真值集来揭示假阳性和假阴性 [73]，而生态进化研究仍缺乏涵盖所有结构变异类别的统一框架 [108]。如果发现图泛基因组系统性地增加比对歧义、未能在独立真值集上减少错误识别，或在基因分型与性状定位方面相比更新后的线性参考基因组没有可重复的改进，则会削弱采用图参考的依据。

## 60.8 近年新发现（2015–2026）

### 60.8.1 泛基因组参考

人类基因组学正经历从单一参考序列向泛基因组形式的持续范式转变 [34]；单一参考基因组在许多用途上并不充分 [29]，而图泛基因组模型在读段比对、变异识别和基因分型方面实现了更优性能 [28]。2019 年，对 910 名非洲裔个体总计 1.19 万亿条读段中未比对上的读段进行组装，获得了 125,715 条独立重叠群，总计 296,485,284 bp（比 GRCh38 多出约 10% 的 DNA），其中 387 条新重叠群位于 315 个蛋白编码基因内部 [24]。在图方法方面，`vg` 使变异图作为参考在 Gb 尺度上变得实用 [23]；Paragraph 在 100 个多样性短读长样本中用序列图对结构变异进行了基因分型 [31]；`minigraph` 构建了保留参考坐标的图，紧凑编码了参考基因组中缺失的数万个结构变异 [27]；Giraffe 改善了多态区域的比对，并在 5,202 个多样性基因组中对已知结构变异进行了基因分型 [25]；PanGenie 结合单倍型解析的泛基因组与短读长 k-mer 计数，在 30 倍覆盖度下运行速度比基于比对的方法快 4 倍以上，并具有更高一致性，在大型插入（≥50 bp）和重复区域尤为突出 [30]。

人类泛基因组参考联盟旨在构建一个基于图、端粒到端粒的全球基因组多样性表示 [33]。2023 年，其首个发布版本整合了 47 个分相二倍体组装，以 >99% 的结构和碱基对准确度覆盖了 >99% 的预期序列，相对于 GRCh38 新增了 1.19 亿 bp 常染色质多态序列（约 9,000 万来自结构变异）和 1,115 个基因重复，使短读长小变异发现错误减少了 34%，并使每个单倍型检测到的结构变异增加了 104% [32]。同样在 2023 年，中国泛基因组联盟从来自中国 36 个少数民族的 58 个样本中组装了 116 个分相单倍型，在 GRCh38 基础上新增了 1.89 亿 bp 和 1,367 个蛋白编码基因重复，其中包含近期发布的一个泛基因组参考中未曾报道的 590 万个小变异和 34,223 个结构变异 [34]。

### 60.8.2 端粒到端粒组装

2020 年，对 CHM13 的超长纳米孔测序生成了无缺口的人类 X 染色体，闭合了 29 个缺口并重建了其约 3.1 Mb 的着丝粒卫星序列阵列 [52]。2021 年，互补长读长完成了人类 8 号染色体组装，闭合了 5 个缺口，其中包括一个 2.08 Mb 的 α 卫星序列阵列（含 73 kb 富含 CENP-A 的低甲基化区域）；与黑猩猩、猩猩和猕猴的比较表明存在分层的高阶重复对称性，并估计卫星序列突变速率加快了超过 2.2 倍 [53]。

2022 年，T2T-CHM13 以覆盖除 Y 染色体外全部染色体的 30.55 亿碱基对组装处理了人类基因组剩余的 8%，在着丝粒阵列、近期片段重复和五条近端着丝粒染色体的短臂中新增了近 2 亿 bp 和 1,956 个基因预测（99 个预测为蛋白编码基因） [48]。配套研究定位了 189.9 兆碱基（6.2%）的着丝粒周边和着丝粒重复序列 [49]，将片段重复比例从 5.4% 提高至 7.0%（218 Mbp） [50]，并表明在 3,202 个短读长样本和 17 个长读长样本中比对和变异识别均普遍得到改善 [51]。

2023 年，Verkko 无缺口地组装了 HG002 的 46 条二倍体染色体中的 20 条 [66]；T2T-Y 完成了 HG002 的 Y 染色体，新增超过 3,000 万 bp 和 41 个蛋白编码基因 [54]；43 个人类 Y 染色体组装表明，其倒位复发率比所有其他染色体高出超过 2 倍，且数据提示拟常染色体区 1 的边界距离目前公认边界 500 kb [55]。超长读长解析了全部五个 *Arabidopsis* 着丝粒 [44]，而来自 66 份 *A. thaliana* 和 2 份 *A. lyrata* 种质的 346 个着丝粒揭示了 *ATHILA* 入侵与卫星序列均质化的循环 [45]。无缺口的猿类性染色体表明，Y 染色体在大小上差异极大，可比对性低且结构重排频繁，而 X 染色体则较为稳定 [56]；六个猿类基因组完成了 215 条无缺口染色体 [57]。2025 年，来自 65 名多样性人类个体的 130 个单倍型闭合了 92% 的原有缺口，使 39% 的染色体达到端粒到端粒水平，并验证了 1,246 个着丝粒（α 卫星序列长度变异高达 30 倍），而表观遗传分析提示 7% 的着丝粒具有两个低甲基化区域 [58]。

### 60.8.3 长读长结构变异等位基因

2015 年，对 2,504 个基因组的短读长测序定位了八类结构变异，它们在 GWAS 单倍型和表达数量性状位点处富集 [12]；扩展至 3,202 个高覆盖度基因组（602 个三人家系）后，灵敏度和精确率均有所提高 [18]。对 14,891 个 gnomAD 基因组的高覆盖度测序发现了 433,371 个结构变异，估计其导致每个基因组中 25–29% 的罕见蛋白截短事件，3.9% 的样本携带罕见兆碱基尺度变异，并估计有 0.13% 的个体可能携带具有临床重要性的偶然发现的变异 [16]。在 17,795 个深度测序基因组中，个体平均携带 2.9 个改变编码区的罕见结构变异（占罕见高影响编码等位基因的 4.0–11.2%），一个模型估计结构变异占全基因组罕见等位基因的 17.2%（预测具有有害效应，其中约 90% 为非编码缺失），且 2% 的个体携带超罕见兆碱基尺度变异 [17]。

对三个人类三人家系的多平台分析识别出每个基因组 27,622 个结构变异（≥50 bp）和 156 个倒位，比大多数标准高通量测序研究高出 3 至 7 倍 [13]。对 15 个人类基因组的长读长测序在序列水平解析了 99,604 个插入、缺失和倒位（2,238 个为全部发现基因组所共有，13,053 个存在于多数基因组中），并报道变异向染色体末端 5 Mbp 存在 9 倍偏倚，近 55% 的可变数目串联重复定位于此 [14]。在 64 个多样性基因组中开展的长读长识别找出了可能影响基因表达并有可能解释 GWAS 关联信号的数量性状位点 [15]。对 3,622 名冰岛人的长读长测序发现每人中位数为 22,636 个结构变异，并将一个罕见的 *PCSK9* 缺失与更低的 LDL 胆固醇关联起来，还将一个含 11 个等位基因的 *ACAN* 57 bp 重复与身高呈线性关联 [20]。将来自 65 名人类个体的 130 个组装与首个发布版本泛基因组结合，检测到每人 26,115 个结构变异并解析了 1,852 个复杂变异 [58]。在八种非人灵长类中，长读长组装发现了 1,338,997 个谱系特异的固定结构变异和 1,607 个结构分化区域；据估计，在灵长类进化过程中有 819.47 Mbp 或约 27% 的基因组受到结构变异影响 [59]。在人类中，适应性结构变异和拷贝数变异可能是美拉尼西亚人中正选择的靶标 [75]，而大洋洲群体则保留了推测起源于古老丹尼索瓦人谱系的大型重复 [76]。

## 60.9 常见错误

1. **将短读长 SV 计数视为完整。** 多平台发现报道的检出量比包括千人基因组计划在内的大多数标准高通量测序研究高出 3 至 7 倍 [13]，且没有任何单一算法能够以高精确率和高召回率识别所有类型的 SV [71]。
2. **假定线性参考基因组能涵盖物种多样性。** 线性参考基因组在每个位点只代表一个版本 [23] 并引入参考偏倚 [22]：GRCh38 缺失了 1.19 亿 bp 的常染色质多态序列 [32] 以及非洲裔基因组中的 296,485,284 bp [24]，而且近 20% 的 *Brassica oleracea* 基因表现出有无变异 [90]。
3. **将每个 SV 都等同于疾病。** SV 与疾病相关 [3] 且估计占罕见蛋白截短事件的 25–29% [16]，但约 100 个基因可被完全缺失而无明显后果 [11]，且存在自然发生的纯合基因敲除 [12]。
4. **假定单个泛基因组就能消除群体偏倚。** 在中国 36 个少数民族中，有 34,223 个 SV 未在近期发布的一个泛基因组参考中报道 [34]。
5. **假定染色体分离保守意味着着丝粒保守。** 着丝粒串联重复在超过约 5,000 万年后几乎无同源性 [40]，8 号染色体卫星序列的突变速率估计快超过 2.2 倍 [53]，而 α 卫星序列阵列的长度变异高达 30 倍 [58]。

## 60.10 未解决的问题

### 60.10.1 结构变异携带多少性状变异？

长读长目录识别出影响编码和非编码调控位点的结构变异 [14]，但它们对性状、疾病和基因调控的贡献尚不清楚 [21]，生态进化研究也缺乏共同框架 [108]。2010 年，微阵列研究得出结论称，常见 CNV 无法解释复杂性状的遗传力缺口（见第 30 章） [9]。相比之下，13 种组织的测序研究估计 SV 是 3.5–6.8% 顺式 eQTL 的致因变异，且效应量大于 SNV 和插入缺失 [21]。人类队列研究估计，SV 导致了 25–29% 的罕见蛋白截短事件 [16]、4.0–11.2% 的罕见高影响编码等位基因，且根据计算模型估计占全基因组罕见等位基因的 17.2% [17]；冰岛长读长数据将 *PCSK9* 和 *ACAN* 的 SV 分别与 LDL 胆固醇和身高关联起来 [20]。正选择作用于人类中的一个拷贝数可变基因（*AMY1*） [77]，适应性 SV 和 CNV 可能是美拉尼西亚人中正选择的靶标 [75]，大洋洲群体保留了推测源自丹尼索瓦人的重复 [76]，CNV 贡献于驯化性状 [91]，*Saccharomyces paradoxus* 在染色体核心区累积平衡重排更快，而 *S. cerevisiae* 累积不平衡重排更快 [107]，100 个番茄品系携带 238,490 个 SV [85]，而番茄图泛基因组将估计遗传力提高了 24% [84]。在具有表型数据的大型队列中开展序列解析的泛基因组基因分型，将有助于阐明 SV 解释了多少表型方差。

### 60.10.2 参考应如何表示多样性？

单一参考基因组在许多用途上并不充分 [29]，但泛基因组图是否会取代线性参考基因组仍不清楚 [28]。当前方法包括基因组图 [22]、双向变异图 [23]、保留线性参考基因组坐标的图 [27]、核心与可变植物基因目录 [93]、捕捉基因组内容变异的作物泛基因组 [94]，以及基于九个北美野生葡萄基因组构建的超级泛基因组 [102]。细菌、真菌、植物、动物和人类的泛基因组表现出关键差异，这很可能源于不同的进化历史 [95]，而生态进化研究缺乏涵盖所有 SV 类别的共同框架 [108]。人类泛基因组参考联盟致力于构建分析流程简化的基于图、端粒到端粒参考 [33]，而一个区域队列新增了近期发布的一个泛基因组参考中未曾报道的 34,223 个 SV [34]。在比对、基因分型和关联研究中对图拓扑结构、坐标系统和线性端粒到端粒参考进行系统基准比较，可能有助于确定哪种架构能最好地平衡准确度、可扩展性和互操作性。

### 60.10.3 泛基因组需要多大样本？

在 *Streptococcus agalactiae* 中，数学外推提示即使测序数百个基因组后仍会不断识别出独特基因 [35]，细菌建模也预测测序数百个基因组后仍会出现新基因 [36]。植物泛基因组包括存在于所有个体中的核心基因以及在部分个体中缺失的可变基因 [93]。作物泛基因组包括 26 个玉米品系 [81]、26 个大豆从头组装 [82]、33 份水稻种质的基于图的基因组 [83]、具有广泛有无变异的 66 份水稻种质 [89]，以及近 20% 基因表现出有无变异的 *Brassica oleracea* [90]。在人类中，910 名非洲裔个体产生了 GRCh38 中缺失的 296,485,284 bp [24]，来自中国 36 个少数民族的 58 个样本新增了近期发布的一个泛基因组参考中未曾报道的 34,223 个 SV [34]，而人类泛基因组参考联盟则以全球代表性为目标 [33]。跨越全球分层二倍体组装的经验稀释曲线将有助于阐明抽样在何处出现边际收益递减。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 60.6](../figures/external/SCH_ch60_pangenome_graph_variant_types.png)

**图 60.6.** 泛基因组图中的变异类型：SNP、缺失、插入、重复与图路径。 原样转载自 Defining and cataloging variants in pangenome graphs. *Cell Genomics* 6:101327 (2026), Fig. 1. https://doi.org/10.1016/j.xgen.2026.101327。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 60.7](../figures/external/SCH_ch60_sv_detection_signatures.jpg)

**图 60.7.** 缺失、新序列插入、倒位和串联重复在读段深度、读段对、拆分读段和从头组装等检测方法中的信号特征。 作者：Lorenzo Tattini, Romina D'Aurizio, Alberto Magi。来源：Wikimedia Commons；原载 *Frontiers in Bioengineering and Biotechnology* (2015), https://doi.org/10.3389/fbioe.2015.00092。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 60.8](../figures/external/SCH_ch60_sv_formation_dsb_repair_fostes.jpg)

**图 60.8.** 结构变异的形成机制：HR、NAHR、NHEJ、MMEJ、SSA 与 FoSTeS/MMBIR。 原样转载自染色体结构变异形成机制综述，*Epigenetics & Chromatin* 13:49 (2020), Fig. 1. https://doi.org/10.1186/s13072-020-00371-7。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 60.9](../figures/external/SCH_ch60_sv_formation_mechanisms_tomato.jpg)

**图 60.9.** 番茄中结构变异的多种分子形成机制。 原样转载自番茄基因组结构变异与植物免疫综述，*Molecular Horticulture* 2:7 (2022), Fig. 1. https://doi.org/10.1186/s43897-022-00029-w。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 60.10](../figures/external/SCH_ch60_nanopore_sequencing.png)

**图 60.10.** 纳米孔测序原理：MspA 孔蛋白嵌入脂双层，电场驱动离子通过孔道，DNA 过孔时引起电流变化。 作者：Nova IC 等。来源：Wikimedia Commons；原载 Nova IC 等 (2017) *PLoS ONE* 12:e0181599, https://doi.org/10.1371/journal.pone.0181599。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 60.11](../figures/external/hansen2026_fig3_assembly_genome_benchmark.jpg)

**图 60.11.** 五个 HG002 组装与完整二倍体基因组基准的比较，包括连续性、错误率和组装质量值。 原样转载自 Hansen NF, Dwarshuis N, Ji HJ 等 (2026) A complete diploid human genome benchmark for personalized genomics. *Cell* 189:4857–4875, Fig. 3. https://doi.org/10.1016/j.cell.2026.06.016。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 60.12](../figures/external/sniffles2_2024_fig2_giab_sv_benchmark.png)

**图 60.12.** Sniffles2 与其他长读长结构变异检测工具在 GIAB 基准上的比较。 原样转载自 Smolka M, Paulin LF, Grochowski CM 等 (2024) Detection of mosaic and population-level structural variants with Sniffles2. *Nature Biotechnology* 42:1571–1580, Fig. 2. https://doi.org/10.1038/s41587-023-02024-y。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 60.13](../figures/external/liu2024_fig2_longread_sv_benchmark.png)

**图 60.13.** HiFi 与 Nanopore 长读长数据中基于比对和基于组装的结构变异检测方法的比较。 原样转载自 Liu YH, Luo C, Golding S, Ioffe J, Zhou XM (2024) Tradeoffs in alignment and assembly-based methods for structural variant detection with long-read sequencing data. *Nature Communications* 15:2447, Fig. 2. https://doi.org/10.1038/s41467-024-46614-z。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Feuk L, Carson AR, Scherer SW (2006) Structural variation in the human genome. *Nature Reviews Genetics* 7:85-97. https://doi.org/10.1038/nrg1767
[2] Alkan C, Coe BP, Eichler EE (2011) Genome structural variation discovery and genotyping. *Nature Reviews Genetics* 12:363-376. https://doi.org/10.1038/nrg2958
[3] Weischenfeldt J, Symmons O, Spitz F, et al. (2013) Phenotypic impact of genomic structural variation: insights from and for human disease. *Nature Reviews Genetics* 14:125-138. https://doi.org/10.1038/nrg3373
[4] Ho SS, Urban AE, Mills RE (2020) Structural variation in the sequencing era. *Nature Reviews Genetics* 21:171-189. https://doi.org/10.1038/s41576-019-0180-9
[5] Mahmoud M, Gobet N, Cruz-Dávalos DI, et al. (2019) Structural variant calling: the long and the short of it. *Genome Biology* 20. https://doi.org/10.1186/s13059-019-1828-7
[6] Iafrate AJ, Feuk L, Rivera MN, et al. (2004) Detection of large-scale variation in the human genome. *Nature Genetics* 36:949-951. https://doi.org/10.1038/ng1416
[7] Sebat J, Lakshmi B, Troge J, et al. (2004) Large-Scale Copy Number Polymorphism in the Human Genome. *Science* 305:525-528. https://doi.org/10.1126/science.1098918
[8] Redon R, Ishikawa S, Fitch KR, et al. (2006) Global variation in copy number in the human genome. *Nature* 444:444-454. https://doi.org/10.1038/nature05329
[9] The Wellcome Trust Case Control Consortium, Conrad DF, Pinto D, et al. (2010) Origins and functional impact of copy number variation in the human genome. *Nature* 464:704-712. https://doi.org/10.1038/nature08516
[10] 1000 Genomes Project, Mills RE, Walter K, et al. (2011) Mapping copy number variation by population-scale genome sequencing. *Nature* 470:59-65. https://doi.org/10.1038/nature09708
[11] Zarrei M, MacDonald JR, Merico D, et al. (2015) A copy number variation map of the human genome. *Nature Reviews Genetics* 16:172-183. https://doi.org/10.1038/nrg3871
[12] Sudmant PH, Rausch T, Gardner EJ, et al. (2015) An integrated map of structural variation in 2,504 human genomes. *Nature* 526:75-81. https://doi.org/10.1038/nature15394
[13] Chaisson MJP, Sanders AD, Zhao X, et al. (2019) Multi-platform discovery of haplotype-resolved structural variation in human genomes. *Nature Communications* 10. https://doi.org/10.1038/s41467-018-08148-z
[14] Audano PA, Sulovari A, Graves-Lindsay TA, et al. (2019) Characterizing the Major Structural Variant Alleles of the Human Genome. *Cell* 176:663-675.e19. https://doi.org/10.1016/j.cell.2018.12.019
[15] Ebert P, Audano PA, Zhu Q, et al. (2021) Haplotype-resolved diverse human genomes and integrated analysis of structural variation. *Science* 372. https://doi.org/10.1126/science.abf7117
[16] Collins RL, Brand H, Karczewski KJ, et al. (2020) A structural variation reference for medical and population genetics. *Nature* 581:444-451. https://doi.org/10.1038/s41586-020-2287-8
[17] NHGRI Centers for Common Disease Genomics, Abel HJ, Larson DE, et al. (2020) Mapping and characterization of structural variation in 17,795 human genomes. *Nature* 583:83-89. https://doi.org/10.1038/s41586-020-2371-0
[18] Byrska-Bishop M, Evani US, Zhao X, et al. (2022) High-coverage whole-genome sequencing of the expanded 1000 Genomes Project cohort including 602 trios. *Cell* 185:3426-3440.e19. https://doi.org/10.1016/j.cell.2022.08.004
[19] Taliun D, Harris DN, Kessler MD, et al. (2021) Sequencing of 53,831 diverse genomes from the NHLBI TOPMed Program. *Nature* 590:290-299. https://doi.org/10.1038/s41586-021-03205-y
[20] Beyter D, Ingimundardottir H, Oddsson A, et al. (2021) Long-read sequencing of 3,622 Icelanders provides insight into the role of structural variants in human diseases and other traits. *Nature Genetics* 53:779-786. https://doi.org/10.1038/s41588-021-00865-4
[21] GTEx Consortium, Chiang C, Scott AJ, et al. (2017) The impact of structural variation on human gene expression. *Nature Genetics* 49:692-699. https://doi.org/10.1038/ng.3834
[22] Paten B, Novak AM, Eizenga JM, et al. (2017) Genome graphs and the evolution of genome inference. *Genome Research* 27:665-676. https://doi.org/10.1101/gr.214155.116
[23] Garrison E, Sirén J, Novak AM, et al. (2018) Variation graph toolkit improves read mapping by representing genetic variation in the reference. *Nature Biotechnology* 36:875-879. https://doi.org/10.1038/nbt.4227
[24] Sherman RM, Forman J, Antonescu V, et al. (2019) Assembly of a pan-genome from deep sequencing of 910 humans of African descent. *Nature Genetics* 51:30-35. https://doi.org/10.1038/s41588-018-0273-y
[25] Sirén J, Monlong J, Chang X, et al. (2021) Pangenomics enables genotyping of known structural variants in 5202 diverse genomes. *Science* 374. https://doi.org/10.1126/science.abg8871
[26] Hickey G, Heller D, Monlong J, et al. (2020) Genotyping structural variants in pangenome graphs using the vg toolkit. *Genome Biology* 21. https://doi.org/10.1186/s13059-020-1941-7
[27] Li H, Feng X, Chu C (2020) The design and construction of reference pangenome graphs with minigraph. *Genome Biology* 21. https://doi.org/10.1186/s13059-020-02168-z
[28] Eizenga JM, Novak AM, Sibbesen JA, et al. (2020) Pangenome Graphs. *Annual Review of Genomics and Human Genetics* 21:139-162. https://doi.org/10.1146/annurev-genom-120219-080406
[29] Sherman RM, Salzberg SL (2020) Pan-genomics in the human genome era. *Nature Reviews Genetics* 21:243-254. https://doi.org/10.1038/s41576-020-0210-7
[30] Ebler J, Ebert P, Clarke WE, et al. (2022) Pangenome-based genome inference allows efficient and accurate genotyping across a wide spectrum of variant classes. *Nature Genetics* 54:518-525. https://doi.org/10.1038/s41588-022-01043-w
[31] Chen S, Krusche P, Dolzhenko E, et al. (2019) Paragraph: a graph-based structural variant genotyper for short-read sequence data. *Genome Biology* 20. https://doi.org/10.1186/s13059-019-1909-7
[32] Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
[33] Wang T, Antonacci-Fulton L, Howe K, et al. (2022) The Human Pangenome Project: a global resource to map genomic diversity. *Nature* 604:437-446. https://doi.org/10.1038/s41586-022-04601-8
[34] Gao Y, Yang X, Chen H, et al. (2023) A pangenome reference of 36 Chinese populations. *Nature* 619:112-121. https://doi.org/10.1038/s41586-023-06173-7
[35] Tettelin H, Masignani V, Cieslewicz MJ, et al. (2005) Genome analysis of multiple pathogenic isolates of Streptococcus agalactiae : Implications for the microbial “pan-genome”. *Proceedings of the National Academy of Sciences* 102:13950-13955. https://doi.org/10.1073/pnas.0506758102
[36] Medini D, Donati C, Tettelin H, et al. (2005) The microbial pan-genome. *Current Opinion in Genetics & Development* 15:589-594. https://doi.org/10.1016/j.gde.2005.09.006
[37] Henikoff S, Ahmad K, Malik HS (2001) The Centromere Paradox: Stable Inheritance with Rapidly Evolving DNA. *Science* 293:1098-1102. https://doi.org/10.1126/science.1062939
[38] Malik H (2002) Conflict begets complexity: the evolution of centromeres. *Current Opinion in Genetics & Development* 12:711-718. https://doi.org/10.1016/s0959-437x(02)00351-9
[39] Charlesworth B, Sniegowski P, Stephan W (1994) The evolutionary dynamics of repetitive DNA in eukaryotes. *Nature* 371:215-220. https://doi.org/10.1038/371215a0
[40] Melters DP, Bradnam KR, Young HA, et al. (2013) Comparative analysis of tandem repeats from hundreds of species reveals unique insights into centromere evolution. *Genome Biology* 14. https://doi.org/10.1186/gb-2013-14-1-r10
[41] Talbert PB, Henikoff S (2020) What makes a centromere? *Experimental Cell Research* 389:111895. https://doi.org/10.1016/j.yexcr.2020.111895
[42] Akera T, Trimm E, Lampson MA (2019) Molecular Strategies of Meiotic Cheating by Selfish Centromeres. *Cell* 178:1132-1144.e10. https://doi.org/10.1016/j.cell.2019.07.001
[43] Miga KH, Newton Y, Jain M, et al. (2014) Centromere reference models for human chromosomes X and Y satellite arrays. *Genome Research* 24:697-707. https://doi.org/10.1101/gr.159624.113
[44] Naish M, Alonge M, Wlodzimierz P, et al. (2021) The genetic and epigenetic landscape of the Arabidopsis centromeres. *Science* 374. https://doi.org/10.1126/science.abi7489
[45] Wlodzimierz P, Rabanal FA, Burns R, et al. (2023) Cycles of satellite and transposon evolution in Arabidopsis centromeres. *Nature* 618:557-565. https://doi.org/10.1038/s41586-023-06062-z
[46] Bourque G, Burns KH, Gehring M, et al. (2018) Ten things you should know about transposable elements. *Genome Biology* 19. https://doi.org/10.1186/s13059-018-1577-z
[47] Treangen TJ, Salzberg SL (2012) Repetitive DNA and next-generation sequencing: computational challenges and solutions. *Nature Reviews Genetics* 13:36-46. https://doi.org/10.1038/nrg3117
[48] Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
[49] Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376. https://doi.org/10.1126/science.abl4178
[50] Vollger MR, Guitart X, Dishuck PC, et al. (2022) Segmental duplications and their variation in a complete human genome. *Science* 376. https://doi.org/10.1126/science.abj6965
[51] Aganezov S, Yan SM, Soto DC, et al. (2022) A complete reference genome improves analysis of human genetic variation. *Science* 376. https://doi.org/10.1126/science.abl3533
[52] Miga KH, Koren S, Rhie A, et al. (2020) Telomere-to-telomere assembly of a complete human X chromosome. *Nature* 585:79-84. https://doi.org/10.1038/s41586-020-2547-7
[53] Logsdon GA, Vollger MR, Hsieh P, et al. (2021) The structure, function and evolution of a complete human chromosome 8. *Nature* 593:101-107. https://doi.org/10.1038/s41586-021-03420-7
[54] Rhie A, Nurk S, Cechova M, et al. (2023) The complete sequence of a human Y chromosome. *Nature* 621:344-354. https://doi.org/10.1038/s41586-023-06457-y
[55] Hallast P, Ebert P, Loftus M, et al. (2023) Assembly of 43 human Y chromosomes reveals extensive complexity and variation. *Nature* 621:355-364. https://doi.org/10.1038/s41586-023-06425-6
[56] Makova KD, Pickett BD, Harris RS, et al. (2024) The complete sequence and comparative analysis of ape sex chromosomes. *Nature* 630:401-411. https://doi.org/10.1038/s41586-024-07473-2
[57] Yoo D, Rhie A, Hebbar P, et al. (2025) Complete sequencing of ape genomes. *Nature* 641:401-418. https://doi.org/10.1038/s41586-025-08816-3
[58] Logsdon GA, Ebert P, Audano PA, et al. (2025) Complex genetic variation in nearly complete human genomes. *Nature* 644:430-441. https://doi.org/10.1038/s41586-025-09140-6
[59] Mao Y, Harvey WT, Porubsky D, et al. (2024) Structurally divergent and recurrently mutated regions of primate genomes. *Cell* 187:1547-1562.e13. https://doi.org/10.1016/j.cell.2024.01.052
[60] Chaisson MJP, Huddleston J, Dennis MY, et al. (2015) Resolving the complexity of the human genome using single-molecule sequencing. *Nature* 517:608-611. https://doi.org/10.1038/nature13907
[61] Jain M, Koren S, Miga KH, et al. (2018) Nanopore sequencing and assembly of a human genome with ultra-long reads. *Nature Biotechnology* 36:338-345. https://doi.org/10.1038/nbt.4060
[62] Wenger AM, Peluso P, Rowell WJ, et al. (2019) Accurate circular consensus long-read sequencing improves variant detection and assembly of a human genome. *Nature Biotechnology* 37:1155-1162. https://doi.org/10.1038/s41587-019-0217-9
[63] Kolmogorov M, Yuan J, Lin Y, et al. (2019) Assembly of long, error-prone reads using repeat graphs. *Nature Biotechnology* 37:540-546. https://doi.org/10.1038/s41587-019-0072-8
[64] Nurk S, Walenz BP, Rhie A, et al. (2020) HiCanu: accurate assembly of segmental duplications, satellites, and allelic variants from high-fidelity long reads. *Genome Research* 30:1291-1305. https://doi.org/10.1101/gr.263566.120
[65] Cheng H, Concepcion GT, Feng X, et al. (2021) Haplotype-resolved de novo assembly using phased assembly graphs with hifiasm. *Nature Methods* 18:170-175. https://doi.org/10.1038/s41592-020-01056-5
[66] Rautiainen M, Nurk S, Walenz BP, et al. (2023) Telomere-to-telomere assembly of diploid chromosomes with Verkko. *Nature Biotechnology* 41:1474-1482. https://doi.org/10.1038/s41587-023-01662-6
[67] Rhie A, McCarthy SA, Fedrigo O, et al. (2021) Towards complete and error-free genome assemblies of all vertebrate species. *Nature* 592:737-746. https://doi.org/10.1038/s41586-021-03451-0
[68] Sedlazeck FJ, Rescheneder P, Smolka M, et al. (2018) Accurate detection of complex structural variations using single-molecule sequencing. *Nature Methods* 15:461-468. https://doi.org/10.1038/s41592-018-0001-7
[69] Sedlazeck FJ, Lee H, Darby CA, et al. (2018) Piercing the dark matter: bioinformatics of long-range sequencing and mapping. *Nature Reviews Genetics* 19:329-346. https://doi.org/10.1038/s41576-018-0003-4
[70] Jiang T, Liu Y, Jiang Y, et al. (2020) Long-read-based human genomic structural variation detection with cuteSV. *Genome Biology* 21. https://doi.org/10.1186/s13059-020-02107-y
[71] Kosugi S, Momozawa Y, Liu X, et al. (2019) Comprehensive evaluation of structural variation detection algorithms for whole genome sequencing. *Genome Biology* 20. https://doi.org/10.1186/s13059-019-1720-5
[72] Cameron DL, Di Stefano L, Papenfuss AT (2019) Comprehensive evaluation and characterisation of short read general-purpose structural variant calling software. *Nature Communications* 10. https://doi.org/10.1038/s41467-019-11146-4
[73] Zook JM, Hansen NF, Olson ND, et al. (2020) A robust benchmark for detection of germline large deletions and insertions. *Nature Biotechnology* 38:1347-1355. https://doi.org/10.1038/s41587-020-0538-8
[74] Li H (2018) Minimap2: pairwise alignment for nucleotide sequences. *Bioinformatics* 34:3094-3100. https://doi.org/10.1093/bioinformatics/bty191
[75] Hsieh P, Vollger MR, Dang V, et al. (2019) Adaptive archaic introgression of copy number variants and the discovery of previously unknown human genes. *Science* 366. https://doi.org/10.1126/science.aax2083
[76] Sudmant PH, Mallick S, Nelson BJ, et al. (2015) Global diversity, population stratification, and selection of human copy-number variation. *Science* 349. https://doi.org/10.1126/science.aab3761
[77] Perry GH, Dominy NJ, Claw KG, et al. (2007) Diet and the evolution of human amylase gene copy number variation. *Nature Genetics* 39:1256-1260. https://doi.org/10.1038/ng2123
[78] Hirsch CN, Foerster JM, Johnson JM, et al. (2014) Insights into the Maize Pan-Genome and Pan-Transcriptome. *The Plant Cell* 26:121-135. https://doi.org/10.1105/tpc.113.119982
[79] Springer NM, Ying K, Fu Y, et al. (2009) Maize Inbreds Exhibit High Levels of Copy Number Variation (CNV) and Presence/Absence Variation (PAV) in Genome Content. *PLoS Genetics* 5:e1000734. https://doi.org/10.1371/journal.pgen.1000734
[80] Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
[81] Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
[82] Liu Y, Du H, Li P, et al. (2020) Pan-Genome of Wild and Cultivated Soybeans. *Cell* 182:162-176.e13. https://doi.org/10.1016/j.cell.2020.05.023
[83] Qin P, Lu H, Du H, et al. (2021) Pan-genome analysis of 33 genetically diverse rice accessions reveals hidden genomic variations. *Cell* 184:3542-3558.e16. https://doi.org/10.1016/j.cell.2021.04.046
[84] Zhou Y, Zhang Z, Bao Z, et al. (2022) Graph pangenome captures missing heritability and empowers tomato breeding. *Nature* 606:527-534. https://doi.org/10.1038/s41586-022-04808-9
[85] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
[86] Jayakodi M, Padmarasu S, Haberer G, et al. (2020) The barley pan-genome reveals the hidden legacy of mutation breeding. *Nature* 588:284-289. https://doi.org/10.1038/s41586-020-2947-8
[87] Walkowiak S, Gao L, Monat C, et al. (2020) Multiple wheat genomes reveal global variation in modern breeding. *Nature* 588:277-283. https://doi.org/10.1038/s41586-020-2961-x
[88] Song JM, Guan Z, Hu J, et al. (2020) Eight high-quality genomes reveal pan-genome architecture and ecotype differentiation of Brassica napus. *Nature Plants* 6:34-45. https://doi.org/10.1038/s41477-019-0577-7
[89] Zhao Q, Feng Q, Lu H, et al. (2018) Pan-genome analysis highlights the extent of genomic variation in cultivated and wild rice. *Nature Genetics* 50:278-284. https://doi.org/10.1038/s41588-018-0041-z
[90] Golicz AA, Bayer PE, Barker GC, et al. (2016) The pangenome of an agronomically important crop plant Brassica oleracea. *Nature Communications* 7. https://doi.org/10.1038/ncomms13390
[91] Lye ZN, Purugganan MD (2019) Copy Number Variation in Domestication. *Trends in Plant Science* 24:352-365. https://doi.org/10.1016/j.tplants.2019.01.003
[92] Fuentes RR, Chebotarov D, Duitama J, et al. (2019) Structural variants in 3000 rice genomes. *Genome Research* 29:870-880. https://doi.org/10.1101/gr.241240.118
[93] Bayer PE, Golicz AA, Scheben A, et al. (2020) Plant pan-genomes are the new reference. *Nature Plants* 6:914-920. https://doi.org/10.1038/s41477-020-0733-0
[94] Della Coletta R, Qiu Y, Ou S, et al. (2021) How the pan-genome is changing crop genomics and improvement. *Genome Biology* 22. https://doi.org/10.1186/s13059-020-02224-8
[95] Golicz AA, Bayer PE, Bhalla PL, et al. (2020) Pangenomics Comes of Age: From Bacteria to Plant and Animal Applications. *Trends in Genetics* 36:132-145. https://doi.org/10.1016/j.tig.2019.11.006
[96] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[97] Roach MJ, Johnson DL, Bohlmann J, et al. (2018) Population sequencing reveals clonal diversity and ancestral inbreeding in the grapevine cultivar Chardonnay. *PLOS Genetics* 14:e1007807. https://doi.org/10.1371/journal.pgen.1007807
[98] Carbonell-Bejerano P, Royo C, Torres-Pérez R, et al. (2017) Catastrophic Unbalanced Genome Rearrangements Cause Somatic Loss of Berry Color in Grapevine. *Plant Physiology* 175:786-801. https://doi.org/10.1104/pp.17.00715
[99] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-27487-y
[100] Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
[101] Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10. https://doi.org/10.1093/hr/uhad061
[102] Cochetel N, Minio A, Guarracino A, et al. (2023) A super-pangenome of the North American wild grape species. *Genome Biology* 24. https://doi.org/10.1186/s13059-023-03133-2
[103] Liu Z, Wang N, Su Y, et al. (2024) Grapevine pangenome facilitates trait genetics and genomic breeding. *Nature Genetics* 56:2804-2814. https://doi.org/10.1038/s41588-024-01967-5
[104] Chin CS, Peluso P, Sedlazeck FJ, et al. (2016) Phased diploid genome assembly with single-molecule real-time sequencing. *Nature Methods* 13:1050-1054. https://doi.org/10.1038/nmeth.4035
[105] The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
[106] Velasco R, Zharkikh A, Troggio M, et al. (2007) A High Quality Draft Consensus Sequence of the Genome of a Heterozygous Grapevine Variety. *PLoS ONE* 2:e1326. https://doi.org/10.1371/journal.pone.0001326
[107] Yue JX, Li J, Aigrain L, et al. (2017) Contrasting evolutionary genome dynamics between domesticated and wild yeasts. *Nature Genetics* 49:913-924. https://doi.org/10.1038/ng.3847
[108] Mérot C, Oomen RA, Tigano A, et al. (2020) A Roadmap for Understanding the Evolutionary Significance of Structural Genomic Variation. *Trends in Ecology & Evolution* 35:561-572. https://doi.org/10.1016/j.tree.2020.03.002
