# 第 60 章 完整基因组与结构变异

**地位：结构变异常见且往往很大已验证（在已调查的人类队列与多种作物中均成立，但单个基因组的检出数取决于测序技术与识别方法；现代证据 [13, 14, 16, 20, 83, 85, 103]）。图泛基因组消除参考偏倚部分验证（在已检验的人类与作物队列中，变异图和泛基因组参考相比单一线性参考改善了读段比对、变异发现与基因分型，但代表性不足的群体仍保留初始版本缺失的序列与变异；现代证据 [23, 30, 32, 34, 84]）。重复序列和着丝粒进化迅速已验证（这一规律在人类、猿类与 *Arabidopsis* 的着丝粒卫星阵列，以及 2013 年调查的 282 种动植物高拷贝串联重复中均成立 [40]，但减数分裂驱动与其他过程的相对贡献仍在研究中；现代证据 [42, 45, 49, 53, 58]）。**

## 60.1 内容与历史

### 60.1.1 理论的陈述

结构变异涵盖显微与亚显微水平的缺失、重复、大尺度拷贝数变异、插入、倒位和易位 [1]。学界常以 50 碱基对作为下限。在三个三人家系 [13] 和一个序列基准集 [73] 中，结构变异均按至少 50 碱基对的标准进行识别。比较人类基因组时，结构变异改变的碱基总数超过点突变 [2]，构成了个体间变异核苷酸的主体 [12]。这类变异能直接影响分子与细胞过程、表型及疾病 [3]。它们在表达数量性状位点处明显富集 [12]，与多种疾病相关，并可能介入具体生物学机制 [4]。受限于早期测序技术，结构变异的检测长期困难重重 [4]。为克服单一参考序列的局限，基因组图被提出用于降低参考偏倚 [22]，其中 `vg` 已被报道能有效消除此类偏倚 [23]（见第 29 章）。在基因组的重复区域，着丝粒 DNA 的演化速度同样惊人 [37, 41]。

### 60.1.2 历史与关键论文

早期人类基因组研究多将 SNP 视为变异的主要来源 [1]。这一认识很快被微阵列数据改写。2004 年，研究者在无亲缘关系个体中检出 255 个存在基因组不平衡的位点 [6]；另一项针对 20 名个体的代表性寡核苷酸微阵列分析，则发现了 76 个长度约 100 千碱基及以上的独特拷贝数多态 [7]。2006 年，对 270 名 HapMap 个体的分析定位了 1,447 个拷贝数可变区，总长 360 兆碱基，占基因组的 12% [8]。2010 年，瓦片微阵列将检出规模推进到 11,700 个大于 443 bp 的拷贝数变异 [9]。随后全基因组测序接棒：2011 年在 185 名个体中定位了 22,025 个缺失与另外 6,000 个结构变异 [10]；2015 年，短读长测序在 2,504 个基因组中绘制了八类结构变异图谱 [12]。

泛基因组与重复序列研究也在同一时期推进。2005 年，*Streptococcus agalactiae* 测序研究 [35] 与一篇微生物综述 [36] 确立了核心与非必需泛基因组的概念（见第 29 章）。2007 年，葡萄基因组迎来了两个早期版本：一个来自高度纯合基因型 [105]，另一个则是同源染色体差异高达 11.2% 的杂合黑皮诺组装 [106]。着丝粒领域起步更早。2001 年的一篇综述指出，尽管染色体分离机制高度保守，着丝粒却进化迅速 [37]；2014 年的建模研究则首次刻画了人类 X 和 Y 染色体的卫星序列结构 [43]。长读长技术彻底改变了局面。2015 年，单分子实时测序闭合或延伸了单倍体 CHM1 中 GRCh37 剩余中间缺口的 55% [60]。此后里程碑接踵而至：2017 年提出基因组图 [22]，2018 年推出 N50 超过 100 kb 的超长纳米孔读段 [61] 与变异图工具 [23]，2019 年出现准确度 99.8%、平均长度 13.5 kb 的高保真读段 [62]，2022 年完成端粒到端粒的 T2T-CHM13 [48]，2023 年发布了人类泛基因组参考的首个版本 [32]。

## 60.2 预测

### 60.2.1 结构变异常见且往往很大

结构变异（SV）按拷贝数是否改变可分为平衡型与不平衡型 [12]。它们在单个基因组中即可带来数百万个核苷酸的异质性 [1]，影响的碱基数多于点突变 [2]。不同检测算法各有侧重，分别针对特定的变异类别、合子型与长度范围 [5]。现代方法可在个体中检出数千个结构变异 [4]。在人类基因组中，4.8–9.5% 的序列涉及拷贝数变异（CNV），其中约 100 个基因即使完全缺失也无明显表型后果 [11]。短读长数据很难解析这类复杂变异 [15]。多平台联合分析的检出量，通常比标准高通量测序研究高出 3 至 7 倍 [13]。长读长数据还揭示了明显的空间分布偏倚：变异在人类染色体末端 5 Mbp 内富集了 9 倍，涵盖了近 55% 的 VNTR [14]。自然选择对结构变异的约束清晰可见。高频缺失往往避开基因区，表现出基因破坏的耗竭 [10]。据估计，罕见 SV 贡献了单个基因组中 25–29% 的罕见蛋白截短事件，且作用于破坏或重复编码区 SV 的选择压力与有害 SNV 高度相关，对蛋白截短变异的纯化选择也强于非编码区 [16]。另一项估算指出，罕见 SV 占罕见高影响编码等位基因的 4.0–11.2% [17]。相比之下，常见 CNV 并不能解释复杂性状的遗传力缺口（见第 30 章） [9]。

### 60.2.2 图泛基因组消除参考偏倚

单一线性参考在每个位点只能保留一种序列，必然引入读段比对偏倚 [23]。人类传统参考基因组拼接了超过 20 人的序列，但主体仍来自单一个体 [33]。基因组图被寄予厚望，用来改善变异识别 [22]。泛基因组汇集了一个物种的全部 DNA 序列（见第 29 章） [29]。变异图以双向 DNA 序列图的形式紧凑表示群体多态，能够直接容纳倒位和重复等大尺度结构变异 [23]。多种图工具已陆续落地。`vg` 相比线性比对提高了准确度 [23]，还能借助 SV 目录从短读长数据中完成 SV 基因分型 [26]；Giraffe 改善了高度多态区域的比对表现 [25]；`minigraph` 在建图时保留了线性参考坐标 [27]。整体而言，泛基因组图在比对、变异识别与基因分型上都展现出更优性能 [28]。在基因分型环节，Paragraph 的准确度优于传统工具 [31]，而 PanGenie 在大型插入（≥50 bp）和重复区域变异上的提升尤为突出 [30]。

![图 60.1](../figures/ch60/fig60_1_variation_graph_sv.png)

**图 60.1. 结构变异位点上的变异图。** 子图（a）展示变异图模型中一条线性参考路径以及代表插入、缺失和倒位的备选双向图路径。子图（b）对比了短读长比对到单一线性参考基因组与跨备选多态图路径比对的情况。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig60_1_variation_graph_sv.py`](../scripts/fig60_1_variation_graph_sv.py) 生成。
数据来源：图的表示来自 [23, 27]；[需补引: 单个人类位点上同时展示插入、缺失和倒位路径的公开数据集]。

### 60.2.3 重复序列和着丝粒进化迅速

重复 DNA 占据了真核生物基因组的极大比重 [39]，几乎覆盖人类基因组的一半 [47]。其中，转座元件构成了真核基因组的主要成分（见第 15 章和第 17 章） [46]。真核生物的着丝粒是动粒组装的染色体位点 [41]。这里存在一个著名的悖论：染色体分离机制高度保守，着丝粒特有的 DNA 与蛋白质成分却进化极快 [37]。在大多数已研究的动植物中，着丝粒由兆碱基尺度的串联重复阵列构成 [40]。对结合着丝粒 DNA 的蛋白质开展演化分析后，研究者提出遗传冲突是着丝粒复杂性的根源 [38]。雌性减数分裂的不对称性催生了选择压力，有利于自私着丝粒偏向进入卵细胞，这种着丝粒驱动能够解释着丝粒 DNA 及相关结合蛋白的快速演化（见第 25 章） [42]。兆碱基长度的卫星序列着丝粒，也正多见于存在雌性不对称减数分裂和着丝粒竞争的动植物类群 [41]。实验证据来自两个杂交小鼠模型：扩增的自私着丝粒会招募微管去稳定因子，借此脱离朝向极体的纺锤体微管 [42]。驱动之外，其他机制同样参与塑造着丝粒。频繁的近着丝粒断裂修复可能加速了序列更替 [41]，而 *Arabidopsis* 的着丝粒则持续经历逆转座子入侵与卫星序列均质化相互对抗的循环 [44, 45]。

![图 60.5](../figures/ch60/fig60_5_repeat_centromere_satellite_evolution.png)

**图 60.5. 卫星重复序列、着丝粒与端粒末端的快速进化。** (a) 分层的着丝粒结构与染色体标志：染色体两端由串联的 TTAGGG 端粒重复和 shelterin 保护帽封端；着丝粒核心是较年轻、已均一化的高阶重复（HOR）卫星阵列，其上是组成活性动粒的 CENP-A 核小体，两侧是较古老、已分化的卫星层，其间夹有转座子插入（LINE 和 LTR）[37, 40, 41]。(b) 不等交换驱动拷贝数快速变化：错位配对的串联重复阵列之间发生不等交换或姐妹染色单体交换，使各含 6 个重复的两条阵列（6 + 6 = 12）产生分别含 7 个和 5 个重复的两条重组阵列（7 + 5 = 12），一条扩增、一条收缩 [39]。(c) 着丝粒驱动与动粒协同进化：在雌性不对称减数分裂中，扩增的自私着丝粒优先进入卵细胞而不是极体，这种驱动促使 CENP-A 等动粒蛋白与快速进化的卫星阵列发生快速的适应性协同进化 [38, 41, 42]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[37, 38, 39, 40, 41, 42]。

## 60.3 支持证据

### 60.3.1 人类泛基因组草图

2023 年，人类泛基因组参考联盟发布了首个基于 47 个分相二倍体组装的人类泛基因组 [32]。相比 GRCh38，该版本新增了 1.19 亿 bp 常染色质多态序列（约 9,000 万 bp 来自结构变异）和 1,115 个基因重复。这一扩展带来了直接收益：短读长小变异发现错误下降了 34%，每个单倍型检出的 SV 数量增加了 104% [32]。其他群体研究也揭示了 GRCh38 的大量盲区。910 名非洲裔个体贡献了 296,485,284 bp 新序列 [24]，来自中国 36 个少数民族的 58 名个体则新增了 1.89 亿 bp [34]。在算法端，多款工具验证了图参考的实用性：`vg` 在人类基因组尺度上实现了比线性参考更准确的比对 [23]；`minigraph` 紧凑编码了当前参考中缺失的数万个 SV [27]；Giraffe 提升了多态区域的比对质量 [25]；PanGenie 则依托单倍型解析的泛基因组完成了高效基因分型 [30]。

### 60.3.2 完整的人类基因组

早期人类参考基因组留下了 8% 的未完成区域 [48]。突破始于单条染色体的无缺口组装。研究者先后解析了人类 X 染色体约 3.1 Mb 的着丝粒卫星阵列 [52]，以及 8 号染色体 2.08 Mb 的着丝粒 α 卫星阵列 [53]。2022 年，T2T-CHM13 交付了除 Y 染色体外全部染色体的完整序列，总长 30.55 亿碱基对，新增近 2 亿碱基对和 1,956 个基因预测（含 99 个预测蛋白编码基因），填补了着丝粒、片段重复与近端着丝粒染色体短臂的空白 [48]。在这些新增区域中，着丝粒周边和着丝粒重复序列占全基因组的 6.2%（189.9 兆碱基） [49]，片段重复占 7.0%（218 Mbp） [50]。实用性检验随后跟进：在 3,202 个短读长样本和 17 个长读长样本中，T2T-CHM13 均改善了读段比对与变异识别 [51]。2023 年，T2T-Y 补齐了 HG002 的 Y 染色体，新增超过 3,000 万碱基对和 41 个蛋白编码基因 [54]；同年发表的 43 条人类 Y 染色体组装，进一步揭示了广泛的结构变异与 Yq12 重复序列多态（见第 26 章） [55]。

![图 60.2](../figures/ch60/fig60_2_complete_chromosome.png)

**图 60.2. 一条完整人类染色体的结构。** 子图（a）展示人类 8 号染色体的无缺口端粒到端粒组装，标注了 2.08 Mb 的着丝粒 α 卫星序列阵列、644 kb 的 β-防御素拷贝数多态以及位于 8q21.2 的 863 kb 可变数目串联重复。子图（b）放大着丝粒阵列，展示被富含 CENP-A 核小体的 73 kb 低甲基化区域打断的整体甲基化状态，并附带 T2T-CHM13 的片段重复与着丝粒周边重复序列注释。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig60_2_complete_chromosome.py`](../scripts/fig60_2_complete_chromosome.py) 生成。
数据来源： [48, 49, 50, 53]。

### 60.3.3 结构变异目录

大规模人群测序迅速扩充了人类结构变异目录。2,504 个短读长基因组定位了八类 SV [12]，扩展至 3,202 个高覆盖度基因组后，变异发现进一步增加 [18]。高覆盖度数据在 14,891 个 gnomAD 基因组中检出 433,371 个 SV [16]，17,795 个深度测序基因组则贡献了 158,991 个超罕见 SV [17]。长读长与多平台方案大幅抬高了检出上限。三个多平台三人家系在每个基因组中检出 27,622 个 SV（≥50 bp），是多数标准高通量测序研究的 3 至 7 倍 [13]。长读长在 15 个基因组中解析出 99,604 个 SV，同样观察到向染色体末端 5 Mbp 富集 9 倍的趋势 [14]；在 3,622 名冰岛人中，每人中位数为 22,636 个 SV [20]；64 个多样性基因组完成了系统解析 [15]；来自 65 个多样性基因组的 130 个单倍型解析组装，则完整刻画了 1,852 个复杂 SV [58]。群体比较也揭示了演化印记。在覆盖 125 个群体的 236 个基因组中，缺失承受更强的纯化选择，重复呈现更明显的群体特异结构，大洋洲群体还保留了推测源自古老丹尼索瓦人谱系的大型重复（见第 12 章和第 19 章） [76]。在美拉尼西亚人中，部分适应性 SV 和 CNV 可能是正选择的直接靶标 [75]。

![图 60.3](../figures/ch60/fig60_3_sv_counts_technologies.png)

**图 60.3. 不同测序技术和基准下的结构变异计数。** 子图（a）比较了每个人类基因组的结构变异计数，包括三个三人家系的多平台发现（每个基因组 27,622 个 ≥50 bp 的 SV 和 156 个倒位，比包括千人基因组计划在内的大多数标准高通量测序研究高出 3 至 7 倍）、3,622 名冰岛人的群体尺度长读长测序（中位数 22,636 个 SV：13,353 个插入和 9,474 个缺失），以及利用 130 个近乎完整组装开展的短读长泛基因组推断（每人 26,115 个 SV）。子图（b）总结了 Genome in a Bottle 的 HG002 一级生殖系基准集（在 2.51 Gbp 范围内包含 5,262 个插入和 4,095 个缺失，均 ≥50 bp）。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig60_3_sv_counts_technologies.py`](../scripts/fig60_3_sv_counts_technologies.py) 生成。
数据来源： [13, 20, 58, 73]；[需补引: 子图（a）中每个基因组计数所用的公开数据集]。

## 60.4 反面证据与难点

### 60.4.1 重复序列组装仍然困难

重复 DNA 天生会引发比对与组装歧义，短读长更是放大了这一困境 [47]。测序读长与准确度的提升缓解了部分难题。超长纳米孔读段（N50 >100 kb，最长 882 kb）使组装连续性翻倍以上，NG50 从约 3 Mb 升至约 6.4 Mb，并成功拼出了 4 Mb 的 MHC 位点 [61]。HiFi 读段平均长度 13.5 kb，准确度高达 99.8% [62]。组装算法同步演进：Flye 将人类基因组组装连续性（NGA50）几乎翻倍 [63]；`hifiasm` 致力于保留全部单倍型的连续性 [65]；HiCanu 组装了实质单倍体的 CHM13，但在最棘手的区域仍残留缺口与错误 [64]。二倍体杂合性仍是主要障碍。在横跨六个脊椎动物谱系的 16 个物种中，未解析的复杂重复序列与单倍型杂合性构成了组装错误的主因 [67]。CHM13 本身是完全性葡萄胎基因组 [52]，T2T-CHM13 正是借此单倍体优势攻克了人类基因组剩余的 8% [48]。面对真正的二倍体样本 HG002，Verkko 也仅无缺口组装出 46 条染色体中的 20 条 [66]。

### 60.4.2 由短读长对结构变异基因分型

短读长在重复区域的表征能力十分有限 [30]。单分子测序在 CHM1 中解析了 26,079 个常染色质 SV，其中绝大多数此前未见报道 [60]。即便是专门的短读长检测软件，表现也高度分化。一项涵盖 69 种算法的基准测试表明，准确度强烈依赖 SV 类型与长度区间，研究者必须审慎选型，而特定算法的重叠组合有望换取更高准确度 [71]。另一项针对 10 种 SV 识别工具的评估，同样量化了事件大小、类型、测序特征与基因组背景对性能的影响 [72]。长读长技术催生了新一代算法 [69]：NGMLR 联合 Sniffles 厘清了系统性的短读长错误 [68]，cuteSV 则在检出率与扩展性上超越了同期主流工具 [70]。如果仍需利用海量短读长队列，图泛基因组提供了一条折中路径：Giraffe 改善了多态区域比对 [25]，Paragraph 借助序列图完成 SV 基因分型 [31]，PanGenie 结合单倍型解析的泛基因组与短读长 k-mer 进行推断 [30]。建图方式同样关键。在 12 株酵母中，直接由从头组装比对构建的 `vg` 图，基因分型效果优于基于 VCF 目录构建的图 [26]。

### 60.4.3 哪些样本具有代表性？

构建能代表全球常见变异的高质量人类参考基因组，仍是学界共识 [33]。不同物种的泛基因组结构差异显著，这大概率源于各自的演化历史 [95]。在人类中，抽样覆盖度直接决定了参考的完整度。910 名非洲裔个体的测序数据，拼出了 GRCh38 缺失的 296,485,284 bp 序列 [24]。首个泛基因组参考版本纳入了 47 个二倍体组装 [32]，但来自中国 36 个少数民族的 58 名个体，依然贡献了该参考中未曾报道的 590 万个小变异和 34,223 个 SV [34]。罕见变异的体量更为庞大。在 53,831 个 TOPMed 基因组中，超过 4 亿个变异里有 97% 频率低于 1%，46% 为单例变异 [19]；17,795 个基因组中也检出 158,991 个超罕见 SV [17]。小规模参考队列不可避免会漏掉罕见或群体特异变异，样本选择也会直接左右代表性不足群体的变异检出率。

## 60.5 地位与理由

### 60.5.1 地位标签及其理由

**已验证**等级要求至少有两篇独立文献的直接检验。结构变异的丰富程度为**已验证**。人类研究一致检出海量 SV：每人 27,622 个 [13]、中位数 22,636 个 [20] 或 26,115 个 [58]，群体水平则有 433,371 个 [16] 和 158,991 个超罕见 SV [17]。作物数据同样庞大，包括水稻 171,072 个 [83]、番茄 238,490 个 [85] 和葡萄 236,449 个 SV [103]。当然，具体计数仍受测序技术 [13] 和识别工具 [71, 72] 影响。超大尺度事件也不罕见：3.9% 的样本携带罕见兆碱基尺度 SV [16]，2% 的个体携带超罕见兆碱基尺度 SV [17]。图泛基因组消除偏倚为**部分验证**。现有检验已证实它能改善比对 [23] 与基因分型 [30]，将小变异错误减少 34% 并使单倍型 SV 检出增加 104% [32]，还将番茄遗传力提高了 24% [84]。但代表性缺口依然存在：非洲泛基因组比 GRCh38 多出约 10% 的 DNA（GRCh38 缺失 296,485,284 bp） [24]，近期发布的泛基因组参考也漏掉了 590 万个小变异和 34,223 个 SV [34]。着丝粒快速进化为**已验证**。证据来自多个维度：分化超过约 5,000 万年后串联重复几乎无同源性 [40]，卫星序列突变速率估计快超过 2.2 倍 [53]，长度变异高达 30 倍 [58]，且存在转座子入侵与卫星序列均质化清除的循环 [45]。着丝粒驱动能解释这种快速演化 [42]，近着丝粒断裂修复可能也有贡献 [41]，但二者的相对比重尚无定论。

### 60.5.2 什么结果会改变判断

这些判断并非一成不变。如果在尚未研究的真核谱系中，完整长读长组装显示出几乎没有结构多态的基因组，结构变异丰富程度**已验证**等级的分类学适用范围就需收缩。对于图泛基因组，若具全球代表性的图参考被证明能在未抽样队列中消除比对与基因分型的群体差异，其评级将从**部分验证**升至**已验证**。反之，若独立基准测试表明更大的图反而加剧比对歧义，或未能超越改进后的线性参考，评级则会滑向**有争议**。在着丝粒演化问题上，学界需要在更多动植物类群中同步开展减数分裂传递偏倚的直接实验，并比较测量断裂修复与转座子清除速率，才能厘清主导力量。

## 60.6 植物、作物与葡萄

### 60.6.1 作物泛基因组

单一植物参考基因组难以涵盖物种多样性，可变基因往往富集胁迫响应功能 [93]。作物泛基因组普遍展现出剧烈的基因组内容变异 [94]，CNV 也深度参与了驯化过程 [91]。玉米是早期典范，研究先后揭示了自交系间的 CNV/PAV [79]、*tb1* 基因上游的 *Hopscotch* 增强子 [80]、品系特异表达转录本 [78] 以及 26 个高质量组装 [81]。十字花科作物同样变异丰富：PAV 影响近 20% 的 *Brassica oleracea* 基因 [90]，并直接调控 *B. napus* 的农艺性状 [88]。水稻泛基因组研究涵盖 66 个组装 [89]、3,000 个基因组 [92] 和 33 份图泛基因组种质 [83]。在大豆中，研究者用 26 个从头组装和 3 个已有基因组构建了泛基因组图，借此对 2,898 份种质的 SV 完成了基因分型 [82]。麦类作物揭示了育种历史。在 20 个大麦品种中，一个倒位可能源自诱变育种，另一个则与地理分布扩张紧密连锁 [86]；六倍体小麦的 10 个染色体级拟分子组装与 5 个支架序列组装，揭示了广泛的结构重排和来自野生近缘种的渐渗 [87]。番茄数据则直接连接了表型：100 个品系携带 238,490 个 SV，多个变异通过改变基因剂量与表达影响果实风味、大小和产量 [85]；基于 838 个基因组构建的图泛基因组，将 20,323 个性状的遗传力从 0.33 提升至 0.41，增幅达 24% [84]。

### 60.6.2 葡萄的结构变异

葡萄基因组以高度杂合著称。早期纯合葡萄基因组揭示了三个祖先基因组对单倍体基因组的贡献 [105]，而黑皮诺同源染色体间的序列差异高达 11.2% [106]，分相的赤霞珠组装也检出了大量杂合编码区 SV [104]。这种杂合性深刻塑造了变异格局。霞多丽中七分之一的基因为半合子；强纯化选择作用于 SV（尤其是倒位和易位），但无性克隆繁殖使 SV 得以隐性杂合体形式不断累积，并界定了包含性别决定与浆果颜色位点在内的野生与栽培分化异常区 [96]。克隆间变异同样可观。1,620 个标记即可区分 15 个霞多丽克隆 [97]。在白丹魄中，类染色体碎裂事件导致 313 个基因发生半合子缺失，其中包括花青素着色相关的 *MYB* 基因，且重排染色体无法正常有性传递，伴随低配子活力 [98]。关于驯化历史，204 个基因组的分析支持西亚单次驯化 [99]，而 3,525 份种质的数据则支持约 1.1 万年前在西亚和高加索发生的两次驯化 [100]。近年葡萄基因组资源迅速完备，包括端粒到端粒的 PN_T2T [101]，由九个北美野生葡萄基因组构建、涵盖性别决定与皮尔斯病抗性变异并定位耐盐位点的无参考偏倚超级泛基因组 [102]，以及 Grapepan v.1.0，后者在纳入结构变异后使估计遗传力平均提高了 22.78% [103]。

![图 60.4](../figures/ch60/fig60_4_grapevine_structural_variants.png)

**图 60.4. 葡萄中的结构变异、克隆杂合性与泛基因组资源。** 子图（a）展示葡萄二倍体结构杂合性与克隆谱系中的变异动态：黑皮诺同源染色体差异达 11.2% [106]，霞多丽中七分之一的基因为半合子 [96]，分相的赤霞珠组装识别出杂合编码区 SV [104]；强纯化选择作用于 SV（尤其是倒位和易位），但 SV 在克隆繁殖谱系中以隐性杂合体形式累积（1,620 个标记可区分 15 个霞多丽克隆 [97]），并界定包括性别决定和浆果颜色位点在内的野生—栽培分化异常区域 [96]；此外，白丹魄的类染色体碎裂模式导致包括花青素着色相关 *MYB* 基因在内的 313 个基因发生半合子缺失，且重排染色体缺乏有性传递与低配子活力相关 [98]。子图（b）概括葡萄参考基因组与泛基因组资源的发展——从揭示三个祖先基因组贡献的纯合基因组 [105]、分相组装 [104, 106] 与 PN_T2T [101]，到由九个北美野生葡萄基因组构建的无参考偏倚超级泛基因组（涵盖性别决定、皮尔斯病抗性及耐盐性位点） [102]，再到 Grapepan v.1.0（包含 236,449 个葡萄 SV，纳入结构变异后估计遗传力平均提高 22.78%） [103]。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig60_4_grapevine_structural_variants.py`](../scripts/fig60_4_grapevine_structural_variants.py) 生成。
数据来源： [96, 97, 98, 101, 102, 103, 104, 105, 106]；[需补引: 此子图的公开数据集]。

## 60.7 用公开数据检验

### 60.7.1 数据

公开队列为方法验证提供了坚实基础。扩展后的 3,202 样本千人基因组计划资源（含 602 个三人家系）完全开放，无获取或使用限制 [18]。gnomAD 结构变异参考涵盖 14,891 个基因组中的 433,371 个变异，可通过 gnomAD 浏览器免费下载 [16]；TOPMed 的 53,831 个样本数据则托管于 dbGaP [19]。算法评估离不开真值集。Genome in a Bottle 提供了来自一名已签署广泛知情同意的个人基因组计划男性子代（细胞和 DNA 均可公开获取）的序列解析基准，包含 12,745 个 ≥50 bp 生殖系变异（7,281 个插入、5,464 个缺失），其中 9,357 个（5,262 个插入、4,095 个缺失）位于覆盖 2.51 Gbp 的一级基准区内 [73]。此外，多项核心组装数据集已公开发表，包括 T2T-CHM13 [48]、T2T-Y [54]、47 个分相二倍体组装 [32]、64 个多样性人类基因组 [15] 以及六种猿类基因组 [57]；全球人类泛基因组资源的整体规划另见文献 [33]。

### 60.7.2 工具

不同分析环节已有成熟的开源工具链。短读长、高噪声长读长与百兆碱基级重叠群的两两比对，可交由采用分裂读段比对和凹缺口罚分的 `minimap2` 完成 [74]。长读长从头组装工具各有所长：Flye 用重复图组装易错读段 [63]；FALCON 与 FALCON-Unzip 面向分相二倍体组装 [104]；HiCanu 专攻 HiFi 数据的片段重复与卫星序列组装 [64]；`hifiasm` 从 HiFi 读段直接构建分相组装图 [65]；Verkko 则结合 HiFi 图与超长纳米孔读段，推进二倍体端粒到端粒的自动化组装 [66]。在图泛基因组与短读长基因分型领域，`vg` 负责构建变异图 [23, 26] 并用广义压缩后缀数组比对读段 [23]；`minigraph` 构建保留参考坐标的图 [27]；Giraffe 擅长跨多态泛基因组区域比对短读长 [25]；Paragraph 基于序列图完成 SV 基因分型 [31]；PanGenie 则结合短读长 k-mer 计数与单倍型解析泛基因组进行推断 [30]。若直接从长读长检测结构变异，常用组合包括 NGMLR 配合 Sniffles [68]，以及 cuteSV [70]。

### 60.7.3 分析

检验结构变异识别流程，第一步是将候选结果与序列解析真值集（如 Genome in a Bottle 一级基准区）比对，定量 ≥50 bp 插入和缺失的假阳性与假阴性 [73]。工具性能极易波动。由于准确度随变异类型、长度范围 [71]、测序特征及基因组背景而变 [72]，基准评估应先逐一检验单个工具，再考察特定重叠组合能否进一步提升准确度 [71]。在群体数据中，选择信号检验通常将破坏编码区的 SV 等位基因频率，与非编码变异及 SNV 功能缺失不耐受度进行对照 [16]；群体分层分析和 GWAS 位点连锁不平衡，则用于筛查潜在的适应性或调控效应 [12, 75]。人类唾液淀粉酶基因 *AMY1* 的拷贝数在高淀粉与低淀粉饮食群体间存在显著差异，便是拷贝数可变基因受正选择的经典实例 [77]。着丝粒研究则依赖完整参考：将序列与表观遗传数据比对到 T2T-CHM13 等组装上，可直接量化个体间的卫星序列重排与多态性 [49]。

### 60.7.4 什么结果会推翻这一框架

结构变异检测工具分别针对不同类别、合子型和长度区间 [5]，而泛基因组刻画的是物种或群体水平的序列集合，并非单一个体 [95]。基准测试已揭示现有工具存在依赖长度与基因组背景的系统误差 [71, 72]，必须依靠序列解析真值集才能暴露假阳性与假阴性 [73]。在更广的尺度上，生态进化研究至今缺乏涵盖所有 SV 类别的统一分析框架 [108]。对于图泛基因组架构而言，反证路径同样清晰：如果后续检验发现图参考会系统性增加比对歧义，在独立真值集上无法减少误判，或在基因分型与性状定位中相比更新后的线性参考并无稳定优势，采用图参考的依据就会动摇。

## 60.8 近年新发现（2015–2026）

### 60.8.1 泛基因组参考

人类基因组学正从单一线性参考转向泛基因组体系 [34]。单一参考在许多应用场景中已显不足 [29]，图泛基因组模型则在读段比对、变异识别与基因分型上展现出更强性能 [28]。2019 年，研究者从 910 名非洲裔个体的 1.19 万亿条读段中提取未比对序列并组装，得到 125,715 条独立重叠群，总计 296,485,284 bp（比 GRCh38 多约 10% 的 DNA），其中 387 条新重叠群落在 315 个蛋白编码基因内部 [24]。算法工具迅速成熟。`vg` 让变异图参考在 Gb 尺度上变得实用 [23]；Paragraph 在 100 个多样性短读长样本中用序列图完成了 SV 基因分型 [31]；`minigraph` 构建了保留参考坐标的图，紧凑编码了参考中缺失的数万个 SV [27]；Giraffe 改善了多态区比对，并在 5,202 个多样性基因组中对已知 SV 进行了基因分型 [25]；PanGenie 结合单倍型解析泛基因组与短读长 k-mer 计数，在 30 倍覆盖度下比传统比对法快 4 倍以上且一致性更高，在大型插入（≥50 bp）和重复区优势明显 [30]。

大型国际与区域联盟随后推出了参考级资源。人类泛基因组参考联盟的目标，是建立基于图、端粒到端粒的全球基因组多样性表示 [33]。2023 年发布的初代草图整合了 47 个分相二倍体组装，以超过 99% 的结构与碱基准确度覆盖了超过 99% 的预期序列，比 GRCh38 新增 1.19 亿 bp 常染色质多态序列（约 9,000 万来自结构变异）和 1,115 个基因重复，使短读长小变异错误率降低 34%，单倍型 SV 检出数翻倍有余（增加 104%） [32]。同年，中国泛基因组联盟基于中国 36 个少数民族的 58 个样本组装出 116 个分相单倍型，在 GRCh38 基础上新增 1.89 亿 bp 和 1,367 个蛋白编码基因重复，其中包含 590 万个小变异和 34,223 个结构变异未见于此前发布的泛基因组参考 [34]。

### 60.8.2 端粒到端粒组装

端粒到端粒（T2T）组装逐条攻克了人类染色体的最后盲区。2020 年，超长纳米孔测序生成了无缺口的 CHM13 X 染色体，闭合 29 个缺口并重建约 3.1 Mb 的着丝粒卫星阵列 [52]。2021 年，互补长读长完成了人类 8 号染色体组装，闭合 5 个缺口，解析出 2.08 Mb 的 α 卫星阵列及其中 73 kb 富含 CENP-A 的低甲基化区；与黑猩猩、猩猩和猕猴的比较揭示了分层的高阶重复对称性，并估算出卫星序列突变速率加快了超过 2.2 倍 [53]。

2022 年迎来了全基因组突破。T2T-CHM13 以 30.55 亿碱基对的完整序列覆盖了除 Y 染色体外的所有染色体，填补了人类基因组剩余的 8%，在着丝粒阵列、近期片段重复及五条近端着丝粒染色体短臂中新增近 2 亿 bp 与 1,956 个基因预测（99 个预测为蛋白编码基因） [48]。配套研究刻画了 189.9 兆碱基（6.2%）的着丝粒周边与着丝粒重复序列 [49]，将片段重复占比从 5.4% 上调至 7.0%（218 Mbp） [50]，并在 3,202 个短读长样本和 17 个长读长样本中验证了比对与变异识别的普遍改善 [51]。

2023 年以后，T2T 技术迅速向二倍体、性染色体与多物种扩散。Verkko 无缺口组装了 HG002 的 46 条二倍体染色体中的 20 条 [66]；T2T-Y 完成了 HG002 的 Y 染色体，新增超过 3,000 万 bp 和 41 个蛋白编码基因 [54]；43 条人类 Y 染色体的比较显示，其倒位复发率比其他所有染色体高出超过 2 倍，且拟常染色体区 1 的边界距离公认位置偏差 500 kb [55]。植物与灵长类研究同步跟进。超长读长解析了全部五个 *Arabidopsis* 着丝粒 [44]，来自 66 份 *A. thaliana* 和 2 份 *A. lyrata* 种质的 346 个着丝粒揭示了 *ATHILA* 入侵与卫星均质化的周期循环 [45]。无缺口猿类性染色体表明，Y 染色体大小悬殊、可比对性低且重排频繁，X 染色体则相对稳定 [56]；六个猿类基因组共完成了 215 条无缺口染色体 [57]。2025 年，65 名多样性人类个体的 130 个单倍型闭合了 92% 的原有缺口，使 39% 的染色体达到端粒到端粒标准，并验证了 1,246 个着丝粒（α 卫星长度变异高达 30 倍），表观遗传分析还发现 7% 的着丝粒拥有两个低甲基化区域 [58]。

### 60.8.3 长读长结构变异等位基因

结构变异的群体图谱经历了从短读长到长读长的跃迁。2015 年，2,504 个短读长基因组定位了八类 SV，发现它们在 GWAS 单倍型与表达数量性状位点处富集 [12]；扩展至 3,202 个高覆盖度基因组（含 602 个三人家系）后，灵敏度与精确率双双提升 [18]。14,891 个 gnomAD 高覆盖度基因组检出 433,371 个 SV，估算其贡献了单个基因组 25–29% 的罕见蛋白截短事件，3.9% 的样本携带罕见兆碱基尺度变异，约 0.13% 的个体可能携带具临床意义的偶然发现变异 [16]。在 17,795 个深度测序基因组中，个体平均携带 2.9 个改变编码区的罕见 SV（占罕见高影响编码等位基因的 4.0–11.2%），模型估计 SV 占全基因组预测有害罕见等位基因的 17.2%（约 90% 为非编码缺失），且 2% 的个体携带超罕见兆碱基尺度变异 [17]。

长读长数据揭示了远超以往的变异密度与表型关联。三个三人家系的多平台分析在每个基因组中检出 27,622 个 SV（≥50 bp）和 156 个倒位，是多数标准高通量研究的 3 至 7 倍 [13]。15 个人类基因组的长读长测序解析出 99,604 个插入、缺失与倒位（2,238 个为全部样本共有，13,053 个见于多数样本），并报道变异向染色体末端 5 Mbp 富集 9 倍，近 55% 的可变数目串联重复位于此区 [14]。64 个多样性基因组的长读长分析定位了一批可能影响基因表达、并有望解释 GWAS 信号的数量性状位点 [15]。在 3,622 名冰岛人中，长读长测序检出每人中位数 22,636 个 SV，将罕见的 *PCSK9* 缺失与更低的 LDL 胆固醇关联起来，并发现含 11 个等位基因的 *ACAN* 57 bp 重复与身高呈线性相关 [20]。将 65 名个体的 130 个组装与初代泛基因组结合，检出每人 26,115 个 SV 并解析了 1,852 个复杂变异 [58]。跨物种与人群演化证据同样丰富：在八种非人灵长类中，长读长组装发现 1,338,997 个谱系特异固定 SV 和 1,607 个结构分化区，估算灵长类演化中有 819.47 Mbp（约 27% 的基因组）受 SV 影响 [59]；在人类中，适应性 SV 与 CNV 可能是美拉尼西亚人正选择的靶标 [75]，大洋洲群体则保留了推测源自丹尼索瓦人谱系的大型重复 [76]。

## 60.9 常见错误

1. 将短读长 SV 计数视为完整。多平台分析的检出量比包括千人基因组计划在内的多数标准高通量研究高出 3 至 7 倍 [13]，且没有任何单一算法能对所有 SV 类型同时保持高精确率与高召回率 [71]。
2. 假定线性参考基因组能涵盖物种多样性。线性参考在每个位点只保留单一版本 [23]，必然引入参考偏倚 [22]。GRCh38 缺失了 1.19 亿 bp 常染色质多态序列 [32] 和非洲裔基因组中的 296,485,284 bp [24]，*Brassica oleracea* 中也有近 20% 的基因存在有无变异 [90]。
3. 将每个 SV 都等同于疾病。SV 确实与疾病相关 [3]，并贡献了约 25–29% 的罕见蛋白截短事件 [16]。但人类基因组中约 100 个基因可完全缺失而无明显后果 [11]，自然人群中也存在纯合基因敲除 [12]。
4. 假定单个泛基因组就能消除群体偏倚。中国 36 个少数民族中仍有 34,223 个 SV 未见于近期发布的泛基因组参考 [34]。
5. 假定染色体分离保守意味着着丝粒保守。分化超过约 5,000 万年后，着丝粒串联重复几乎无同源性 [40]；8 号染色体卫星序列突变速率估计快超过 2.2 倍 [53]，α 卫星阵列的长度变异更可达 30 倍 [58]。

## 60.10 未解决的问题

### 60.10.1 结构变异携带多少性状变异？

长读长目录已检出大量影响编码与非编码调控区的结构变异 [14]，但它们对复杂性状、疾病与基因调控的总体贡献仍不明朗 [21]，生态进化领域也缺乏统一的分析框架 [108]。早期结论曾偏于保守：2010 年微阵列研究认为常见 CNV 无法解释复杂性状的遗传力缺口（见第 30 章） [9]。随后的测序研究改写了这一认识。13 种组织的转录组分析估计，SV 是 3.5–6.8% 顺式 eQTL 的致因变异，且效应量大于 SNV 和小插入缺失 [21]。人群队列估算 SV 导致了 25–29% 的罕见蛋白截短事件 [16] 与 4.0–11.2% 的罕见高影响编码等位基因，计算模型进一步估计其占全基因组罕见等位基因的 17.2% [17]；冰岛长读长数据也直接将 *PCSK9* 与 *ACAN* 的 SV 分别关联到 LDL 胆固醇和身高 [20]。演化与作物研究提供了更多例证：人类 *AMY1* 拷贝数受正选择 [77]，适应性 SV 与 CNV 可能是美拉尼西亚人正选择的靶标 [75]，大洋洲群体保留了推测源自丹尼索瓦人的重复 [76]，CNV 参与作物驯化性状 [91]；酵母中 *Saccharomyces paradoxus* 在染色体核心区更快累积平衡重排，而 *S. cerevisiae* 更快累积不平衡重排 [107]；100 个番茄品系携带 238,490 个 SV [85]，番茄图泛基因组将估计遗传力提高了 24% [84]。在具备表型数据的大型队列中开展序列解析的泛基因组基因分型，将有助于定量 SV 究竟解释了多少表型方差。

### 60.10.2 参考应如何表示多样性？

单一线性参考已不足以应对多种研究需求 [29]，但泛基因组图能否彻底取代线性参考尚无定论 [28]。目前学界并行探索了多种方案：基因组图 [22]、双向变异图 [23]、保留线性参考坐标的图 [27]、核心与可变植物基因目录 [93]、刻画基因组内容变异的作物泛基因组 [94]，以及基于九个北美野生葡萄构建的超级泛基因组 [102]。跨界比较显示，细菌、真菌、植物、动物与人类的泛基因组存在本质差异，很可能反映不同的演化历史 [95]，而生态进化研究仍缺覆盖所有 SV 类别的通用框架 [108]。人类泛基因组参考联盟正致力于打造流程简化的基于图、端粒到端粒参考 [33]，但区域队列仍不断发现新变异，例如新增的 34,223 个未报道 SV [34]。未来在比对、基因分型与关联分析中，对不同图拓扑、坐标系统及线性端粒到端粒参考开展系统基准比较，有助于确定兼顾准确度、可扩展性与互操作性的最佳架构。

### 60.10.3 泛基因组需要多大样本？

泛基因组的抽样规模并没有统一答案。在 *Streptococcus agalactiae* 中，数学外推提示即使测序数百个基因组，独特基因仍会持续涌现 [35]；细菌建模也得出相同预测 [36]。植物泛基因组由所有个体共有的核心基因和部分缺失的可变基因构成 [93]。已有作物泛基因组规模各异：26 个玉米品系 [81]、26 个大豆从头组装 [82]、33 份水稻种质的图基因组 [83]、存在广泛有无变异的 66 份水稻种质 [89]，以及近 20% 基因呈有无变异的 *Brassica oleracea* [90]。人类抽样同样远未饱和。910 名非洲裔个体贡献了 GRCh38 缺失的 296,485,284 bp [24]，中国 36 个少数民族的 58 个样本新增了 34,223 个未见于近期泛基因组参考的 SV [34]，人类泛基因组参考联盟则继续以全球代表性为目标推进采样 [33]。基于全球分层二倍体组装绘制经验稀释曲线，将有助于明确抽样在何处出现边际收益递减。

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
