# 第 8 章 连锁选择与 Lewontin 悖论

**地位：现象已验证；相对贡献与 Lewontin 悖论有争议。** 一个位点上的选择会降低连锁位点的中性多样性；多样性与重组率的正相关已在果蝇、人类、鸟类和植物中发现，背景选择和清除模型能预测基因组上多样性变化的很大一部分。有争议的是：在每个物种中背景选择和清除各占多少，以及连锁选择能否解释为什么物种间多样性的变化范围远小于群体大小的变化范围（Lewontin 悖论）。

本仓库相关条目：[background-selection](../../theories/background-selection/THEORY.md)、[hudson-kaplan-bgs-with-recombination](../../theories/hudson-kaplan-bgs-with-recombination/THEORY.md)、[nordborg-charlesworth-bgs-map](../../theories/nordborg-charlesworth-bgs-map/THEORY.md)、[hitchhiking-sweeps](../../theories/hitchhiking-sweeps/THEORY.md)、[genetic-draft](../../theories/genetic-draft/THEORY.md)、[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[begun-aquadro-recombination-diversity](../../theories/begun-aquadro-recombination-diversity/THEORY.md)。

## 8.1 内容与历史

### 8.1.1 理论的陈述

Maynard Smith 和 Haigh 表明，当一个有利替代发生时，连锁中性位点的平均杂合度会降低，降低程度随距离减弱；在大群体中这一效应可能比随机固定更重要，或许能解释为什么不同大小群体的多态性差别小于预期 [1]。Kaplan、Hudson 和 Langley 用溯祖描述了这种搭便车对中性多态位点数的稳态效应 [2]。Charlesworth、Morgan 和 Charlesworth 表明，针对有害突变的选择也会降低连锁中性变异，因为新的中性变异只有在不带有害等位基因的配子中才能长期存在；他们称之为背景选择（BGS）[3]。Nordborg、Charlesworth 和 Charlesworth 推导了适用于任意遗传图谱和任意选择系数分布的 BGS 近似方程，只有在选择很弱且连锁很紧时才失效 [4]。

Hudson 和 Kaplan 推导了在有害突变和重组下期望中性多样性的解析表达式；在 *Drosophila melanogaster* 的第三染色体上，该表达式与着丝粒附近的低变异相吻合，而要吻合染色体末端的低变异，则需要假定远小于当时可用估计值的选择系数 [28]。Charlesworth 推导了弱选择、完全连锁位点的公式：BGS 的大多数效应可通过将有效群体大小（Ne）乘以无突变配子频率来预测，且 BGS 会提高轻微有害突变的固定速率并降低有利突变的固定速率 [29]。

### 8.1.2 历史与关键论文

更早，Hill 和 Robertson 在小群体两连锁位点选择的模拟中表明，选择过程由 N·i·α、N·i·β 和 Nc 决定，因此连锁限制了选择响应 [5]。Gillespie 提出反复的清除对连锁位点的作用类似一种漂变（伪搭便车或遗传牵连），其溯祖带有多重合并，频率谱也不同 [6]。

1995 年，Braverman 等的溯祖模拟表明，简单的反复搭便车预测出数值很大的负 Tajima’s D，而且它不足以解释分离位点减少但未向稀有变异偏斜的位点 [31]。2011 年，Neher 和 Shraiman 发现，在兼性异交群体中，如果异交和重组相对于适合度差异而言很罕见，遗传牵连的动态便无法用有效中性模型刻画，准中性等位基因的频率谱也会从 ν⁻¹ 变为 ν⁻² [35]。

## 8.2 预测

### 8.2.1 多样性跟随重组

在低重组、选择位点密集的区域，中性多样性应更低，而物种间分化不会仅因连锁选择而降低（图 8.2a）。在背景选择下，弱选择突变比强选择突变更有可能沿染色体响应局部重组率而产生变异的区域格局 [4]。

### 8.2.2 不同的足迹

BGS 降低多样性，频率谱轻度偏斜；清除留下局部低谷、高频衍生等位基因过多和长单倍型（图 8.2b）。在反复部分清除下，对于给定的多样性降低幅度，频率谱的扭曲主要取决于受选择等位基因快速达到的频率，因此频繁的低频清除可以大幅降低多样性，同时使频率谱相对不受扰动 [36]。

### 8.2.3 群体大小

如果连锁选择在大群体中更有效，它应压缩物种间多样性的范围，这是 Lewontin 悖论的一种候选解释。在重组罕见的兼性异交群体中，Neher 和 Shraiman 发现中性固定时间随群体大小仅缓慢增加，并对 r/σ 比值高度敏感 [35]。

### 8.2.4 选择效率

Hill–Robertson 干扰应降低低重组区的选择效率 [7]。在完全连锁位点的背景选择下，轻微有害突变的固定速率升高，而有利突变的固定速率降低 [29]。

## 8.3 支持证据

### 8.3.1 果蝇

Begun 和 Aquadro 发现黑腹果蝇 20 个基因区的核苷酸多样性与重组率相关，而分化与重组率无关 [8]。Comeron 只用注释和重组率、不用多态数据构建了全基因组 BGS 图谱，发现 BGS 塑造了整个基因组的变异，包括长内含子和基因间区 [9]。Elyashiv 等联合推断了 BGS 和清除的参数，认为连锁选择对黑腹果蝇多样性的降低比以前认为的更大 [10]。Sella 等认为果蝇基因组的很大部分受纯化选择，物种间差异中很大一部分是适应性的 [11]。

### 8.3.2 人类

保守元件附近中性多样性降低，常染色体平均降低 19–26%，X 染色体降低 12–40% [12]。BGS 模型解释了兆碱基尺度上约 60% 的多样性方差；加入清除并不改善拟合，相关有害突变约 80% 位于非外显子区 [13]。BGS 和偏向性基因转换合起来影响多达 95% 的人类变异 [14]。不过，在对 1000 Genomes Project 数据进行 BGS 校正后，Enard 等检出了正选择信号，这些信号与 ENCODE 预测的调控序列的相关性高于与氨基酸替代位置的相关性 [39]。

### 8.3.3 跨物种

在 40 个专性有性真核生物中，Corbett-Detig 等利用多样性与重组的关系估计选择使连锁中性多样性降低了多少，发现普查群体越大的物种降低越多（图 8.1）[15]。然而，在 76 个非模式动物转录组中，Romiguier 等未发现地理分布范围或入侵状态有可检出的效应，而亲代投资性状能预测多样性 [46]。

### 8.3.4 鸟类

在四种姬鹟的 200 个基因组中，种内就出现了异质的分化景观，它由连锁选择和重组率变异塑造 [16]。Burri 认为长期连锁选择可在基因组扫描中模仿正选择的足迹 [17]。在跨越 5,000 万年的三个鸟类支系的 444 个基因组中，ρ、π、FST、PBS 和 dxy 在支系间彼此相关，这支持连锁选择具有不一定与适应和物种形成相关的作用 [51]。

## 8.4 反面证据与难点

### 8.4.1 Lewontin 悖论不能单靠连锁选择解决

Buffalo 用 172 个后生动物类群的多样性和新估计的普查群体大小，发现多样性与普查大小显著相关，图谱长度与普查大小负相关，但表明即使连锁选择很强、很普遍，也不太可能解释多样性范围之窄 [18]。Charlesworth 和 Jensen 认为直接选择和搭便车不太可能足够，并强调群体大小变化：许多物种可能远未达到其普查大小所对应的高平衡多样性 [19]。群体大到天文数字的海洋藻类赫氏颗石藻是这一悖论的极端例子 [20]。在 44 对非模式动物物种中，适应性氨基酸替代比例与有效群体大小呈正相关，这看来归因于大群体中更高效的纯化选择，而非更快的适应性积累 [49]。

### 8.4.2 区分不同模式

BGS 与搭便车之间的长期争论留下了基本问题，尤其是低重组区 [21]。Charlesworth 和 Jensen 强调了区分清除、BGS、关联超显性和 Hill–Robertson 干扰足迹的困难 [22]。不同物种的估计不同：清除在人类中贡献很小 [13]，在果蝇中却似乎很普遍 [10]。在六个人类群体中应用机器学习发现了广泛软清除的证据 [41]，而理论和模拟则在人类、*Drosophila* 和 HIV 的三项软清除研究中发现了很高的假阳性率 [42]。

### 8.4.3 物种差异

Cutter 和 Payseur 指出，多样性–重组相关的强度在物种间差异极大，并讨论了原因 [23]。在 34 个动物基因组和 28 个植物基因组中，寿命和繁殖体大小最能解释动物的同义多样性，而寿命和交配系统在植物中起主要作用 [48]。

### 8.4.4 模型的局限

BGS 公式假设有害突变选择足够强；较弱的突变彼此干扰，此时标准近似会高估其效应 [4, 7]。2015 年，近似贝叶斯模拟发现，忽略 BGS 可能显著偏倚群体历史推断，并指出简单的有效群体大小重标度能否作为充分校正缺乏彻底分析 [56]。

## 8.5 地位与理由

### 8.5.1 地位标签及其理由

**现象已验证；定量作用有争议。** 选择降低连锁中性多样性在所有研究充分的类群中都得到支持 [8, 9, 12, 15]，BGS 模型预测了人类基因组上多样性变化的很大部分 [13]。BGS 与清除的相对权重因物种而异 [10, 13]，而连锁选择单独看来不足以解释 Lewontin 悖论 [18, 19]。

### 8.5.2 什么结果会改变判断

如果在重组率有变化的物种中，控制突变率和基因密度后多样性与重组不相关，这一现象的已验证地位就会受到挑战（8.7.4 节）。Kern 和 Hahn 论证，普遍存在的适应性变异否定了中性理论的普适性 [66]，而 Johri 等则论证，检验适应需要先为普遍存在的非适应性过程定义一个基线模型 [67]。同时，当前的连锁选择模型不太可能解释后生动物中多样性与普查群体大小的关系 [18]，而非平衡的群体大小变化可能促成 Lewontin 悖论 [19]。这意味着，要重新评定其定量作用，需要能够在跨类群尺度上联合分离连锁选择与群体历史的框架。

## 8.6 植物、作物与葡萄

### 8.6.1 拟南芥

基因组区域间的多态水平变化太大，不符合标准中性模型，并与基因密度负相关，符合连锁选择的预期 [24]。强烈自交降低有效重组，应使每个选择位点影响的区域变大。在超过 600 个 *Arabidopsis thaliana* 个体的数据中，Hämälä 和 Tiffin 提供了 GC 偏向性基因转换阻碍有害突变淘汰的证据 [59]。

### 8.6.2 玉米

基因内及附近的多样性格局几乎没有显示对有利氨基酸替代的选择；驯化瓶颈降低了纯化选择的效率，而现今的扩张又使年轻等位基因上的纯化选择变强，因此连锁选择的强度随群体历史变化 [25]。

### 8.6.3 葡萄

栽培葡萄比野生葡萄携带更多杂合有害突变，部分原因是克隆繁殖掩护了隐性突变 [26]；来自野生葡萄的渐渗既带来适应性等位基因，也带来额外的有害负荷 [27]。在克隆作物中，只要品种一直被繁殖，选择位点就与其邻近位点保持连锁，因此受连锁选择影响的区域应比有性杂交得到的重组图谱所提示的更大。在 Chardonnay、Cabernet Sauvignon 和群体样本中，Zhou 等发现针对结构变异存在强纯化选择，但结构变异仍在克隆繁殖的葡萄谱系中以隐性杂合子的形式累积 [63]。

### 8.6.4 驯化扫描

Stephan 指出，区分 BGS 与搭便车的工作产生了寻找适应和驯化相关基因的实用工具 [21]。驯化扫描应使用基于 BGS 的零模型，而不是均匀的中性模型 [9, 17]。在亚洲稻（*Oryza sativa*）中，驯化个体比野生 *O. rufipogon* 多携带约 3–4% 的有害等位基因；有害变异富集在低重组区，并在推测的清除区域内与同义 SNP 类似地升高频率 [65]。

## 8.7 用公开数据检验

### 8.7.1 数据

所需数据为同一物种的群体重测序数据、遗传图谱和基因注释，以及一个用于计算分化的外类群。

### 8.7.2 工具

所需工具包括窗口 π 和分化计算工具（pixy、scikit-allel；见[附录 B](appendix-b-methods-distances-gene-flow-frequency-spectrum.zh.md)，B.3.1 节）、第 7 章的重组图谱，以及 BGS 图谱或连锁选择的复合似然模型 [10, 13]。

### 8.7.3 分析

分析分四步进行。(1) 在 100 kb 到 1 Mb 的窗口中计算 π、分化和基因密度。(2) 把 π 与重组率和基因密度做相关，并以分化作为突变率的代理加以控制 [8]。(3) 分别拟合只有 BGS 和 BGS 加清除的模型并比较拟合 [13, 15]。(4) 推断群体历史时使用远离基因的高重组区 [14]。脚本 [`scripts/ch08_linked_selection_figures.py`](../scripts/ch08_linked_selection_figures.py) 计算 BGS 的期望降低（图 8.2）。

### 8.7.4 什么结果会推翻这一理论

在重组率有变化的物种中，如果控制突变率和基因密度后多样性与重组不存在相关，这一理论就会被推翻。

## 8.8 近年新发现（2015–2026）

### 8.8.1 大样本约束与多样性图谱改进对背景选择的估计

2020 年，Karczewski 等根据 141,456 名人类的变异量化了突变约束谱 [68]。利用 Genome Aggregation Database（gnomAD）中的 76,156 个人类基因组，Chen 等采用纳入局部序列上下文和区域基因组特征的突变模型，构建了全基因组突变约束图谱（Gnocchi）[69]。蛋白质编码序列的平均约束强于非编码序列；受约束的非编码区富集了已知的调控元件以及与人类复杂疾病和性状相关的变异，且约束更强的调控元件倾向于调控约束更强的蛋白质编码基因 [69]。独立地，将选择性清除和背景选择的联合模型拟合到 1000 Genomes Project 的常染色体多态数据表明，受纯化选择的区域最能由系统发育保守性预测，影响中性多样性的有害突变中约 80% 位于非外显子区 [13]。非平衡群体历史也会改变人类样本中的背景选择：Torres、Szpiech 和 Hernandez 利用 Thousand Genomes Project 序列和正向模拟，观察到非非洲群体在强 BGS 区域内的中性多样性按比例下降幅度大于非洲群体，在混合群体的非非洲祖先片段中复现了这一现象，并将这些差异归因于持续或反复的走出非洲瓶颈 [70]。一项针对 MSMC 和 fastsimcoal2 的模拟研究发现，即使屏蔽了功能区，BGS 仍可能在群体大小恒定或衰退的情况下导致群体增长的错误推断，并提出了一种潜在的校正方法：将适合度效应分布（DFE）作为冗余参数进行平均，从而即使利用直接受选择的位点也能以合理的准确度进行群体历史推断 [71]。

### 8.8.2 大群体中的选择干涉与遗传牵连

2007 年，Desai 和 Fisher 分析了存在多个同时发生的有利突变的无性群体，发现选择干涉产生的稳态适合度变异和适应速率仅随群体大小和突变率呈对数增长 [72]；2013 年，Neher 综述了遗传牵连下的快速适应，在此情形下中性多样性仅微弱依赖于群体大小，却强烈依赖于适应速率，且多重合并溯祖而非 Kingman 溯祖才是恰当的谱系模型 [73]。利用对无重组位点的正向时间分析，Cvijović、Good 和 Desai 推导了强纯化选择下完整频率谱的解析表达式，并发现中性突变可以表现出类似清除的行为，而有害突变在灭绝前可能达到相当高的频率 [75]。在该分析中，只要 BGS 强到足以降低遗传多样性，它就会同时大幅扭曲频率谱的低频端和高频端，这可能模仿群体扩张或正选择；这些扭曲在较大样本中尤为重要，但在较小样本中可能效应较小 [75]。在放宽清除持续时间可忽略这一假设后，Campos 和 Charlesworth 将新推导的表达式与按 *Drosophila melanogaster* 参数化的多位点模拟进行对照检验，提示 *Drosophila* 中交换与同义多样性及适应性演化速率的相关性可能主要由 BGS 引起，而频率谱扭曲则需要清除和群体大小变化 [76]。在短时间尺度上，Buffalo 和 Coop 建立了多基因选择所产生的中性等位基因频率变化的时间自协方差表达式 [78]，并在三项演化重测序研究中报道了选择在全基因组范围内的可观影响 [79]。

## 8.9 常见错误

- 把基因区或低重组区当作群体历史推断的中性参照。
- 把每个多样性低谷都读作选择清除；BGS 和低突变率也会产生低谷。
- 解释多样性–重组相关时不检查重组是否致突变（分化是否也相关）。
- 把普查群体大小当作决定多样性的群体大小。
- 不检查绝对分化，就把高相对分化的基因组岛解读为免受基因流影响的区域，因为即使绝对分化并未更高，多样性降低也能抬高相对分化 [53]。
- 以为屏蔽功能基因组区域就能消除群体历史推断中的背景选择偏倚，而一项模拟研究发现，在群体大小恒定或衰退的情况下，背景选择仍可能导致群体增长的错误推断 [71]。

## 8.10 未解决的问题

### 8.10.1 Lewontin 悖论有多少反映的是群体远离平衡，而不是选择？

172 个后生动物类群的成对多样性变化幅度为两个数量级，而普查群体大小的变化跨越数个数量级，即使在强而普遍的选择下，当前的连锁选择模型也不太可能解释这一关系 [18]。Charlesworth 和 Jensen 认为直接选择和搭便车不太可能足够，并强调许多物种的多样性可能远低于其当前普查群体大小所对应的平衡多样性 [19]。来自 34 个动物基因组和 28 个植物基因组的比较数据也将同义多样性与生活史性状和交配系统联系起来 [48]。相反，在海洋浮游植物 *Emiliania huxleyi* 中，多态性提示其过去群体更大且重组频繁，这使 Filatov 排除了群体历史和无性繁殖，并援引强遗传牵连来解释其较低的沉默多样性（π 约 0.006）[20]。这意味着，要解决这一问题，需要在多样化类群中联合重建长期群体历史与连锁选择。

### 8.10.2 在有性重组很少的克隆作物中，连锁选择有多强？

在葡萄中，基因组数据提示驯化前经历了长达 22,000 年的持续衰退以及部分由克隆繁殖导致的杂合有害突变过多 [26]，而结构变异在纯化选择下仍以隐性杂合子形式累积 [63]，野生渐渗又增加了额外的杂合有害负荷 [27]。在木薯中，对 241 份种质的深度测序鉴定出超过 2,800 万个变异，并发现驯化瓶颈与克隆繁殖共同固定了许多有害氨基酸变化，使有害等位基因增加了 26%，并由于重组受限而使突变未能被有效淘汰 [62]。所引研究均未直接量化克隆连锁选择导致的中性多样性降低 [需补引: quantitative estimates of neutral diversity reduction caused by linked selection in clonal crops versus sexual relatives]。这意味着，要解决这一问题，需要在配对的克隆栽培品种与有性野生近缘种之间比较中性多样性、重组图谱和有害负荷。

### 8.10.3 仅由注释构建的 BGS 图谱能否取代对中性参照区的需要？

在 *Drosophila melanogaster* 中，不使用多态数据构建的 BGS 景观在 100 kb 尺度上解释了各染色体臂上多达 70% 的常染色体多样性变异 [9]。Comeron 论证了应将 BGS 作为零假设，同时指出若干注意事项，包括注释不完整、随时间变化的重组景观、非平衡群体历史、平衡选择以及非交换基因转换 [37]。在人类中，系统发育保守性很好地预测了纯化选择靶点，其中约 80% 的相关有害突变位于非外显子区 [13]，但 BGS 和 GC 偏向性基因转换合起来影响了多达 95% 的变异，而限定在重组率高于 1.5 cM/Mb 的区域以及 C↔G 和 A↔T 突变上，则鉴定出一组基本不受影响的 SNP [14]。此外，一项模拟研究发现，即使屏蔽了功能区，BGS 仍可能导致群体增长的错误推断 [71]。这意味着，要解决这一问题，需要将基于注释的 BGS 图谱与经验中性参照区进行对照检验。

### 8.10.4 背景选择、选择清除和干涉以何种比例才能定量解决 Lewontin 悖论？

无重组位点上的强纯化选择本身就能产生类似清除的中性动态和频率谱扭曲 [75]，而在基于真实人类和 *Drosophila* 基因组建模的模拟中，BGS 很少模仿搭便车，尽管作者发现有证据表明 BGS 会提高搭便车的假阴性率 [45]。从经验上看，清除在人类中在 BGS 之外贡献甚微 [13]，但在 *Drosophila melanogaster* 中贡献显著 [10]，多位点模拟提示在该物种中 BGS 主要驱动交换相关性，而清除和群体历史驱动频率谱扭曲 [76]。遗传牵连模型预测快速适应群体具有弱的群体大小标度关系 [73]，而演化重测序数据报道了短时间尺度上选择在全基因组范围内的可观影响 [79]。这意味着，要确定三者的比例，需要在已测定重组率和普查群体大小的类群间构建结合 BGS、清除和干涉的统一模型。

### 8.10.5 多基因选择能否产生类似连锁选择的信号？

多基因适应可能通过许多位点上细微的等位基因频率移动发生 [82]，并可能实现快速适应而不产生经典的选择性清除信号 [83]。Hayward 和 Sella 对适合度最优值的突然移动进行了解析建模，并描述了一个快速定向阶段（在效应方向一致与相反的等位基因之间产生细小频率差异），随后是一个较长的稳定选择阶段 [85]。在人类中，将 GWAS 效应大小与漂变模型结合应用于 Human Genome Diversity Panel，鉴定出了推测的局部适应信号 [82]。在短时间尺度上，中性位点与多基因适合度背景之间的随机关联会降低有效群体大小并产生时间自协方差 [78]。所引研究均未检验多基因适应在单时间点扫描中模仿 BGS 或清除的频率 [需补引: simulations testing whether polygenic adaptation mimics BGS or sweep signatures in single-time-point genome scans]。这意味着，要解决这一问题，需要开展联合正向模拟，并同时用单时间点统计量和时间序列统计量进行评估。

### 8.10.6 如何在实践中把连锁选择从群体历史推断中剔除？

忽略 BGS 可能使近似贝叶斯群体历史推断产生偏倚 [56]，而非平衡群体历史会放大人类不同群体间的 BGS 差异 [70]。在人类中，限定在重组率高于 1.5 cM/Mb 的区域以及 C↔G 或 A↔T 突变上，鉴定出了一组基本不受 BGS 或 GC 偏向性基因转换影响的 SNP [14]。联合推断框架同时估计群体历史和纯化选择：Johri、Charlesworth 和 Jensen 在赞比亚 *Drosophila melanogaster* 中推断出的群体增长远慢于忽略纯化选择时的结果 [80]，而一种将适合度效应分布作为冗余参数进行平均的拟议方法，即使利用直接受选择的位点也能以合理的准确度进行群体历史推断 [71]。然而，2022 年的一篇综述指出，理论上、计算上以及模型违背方面的挑战仍然存在 [81]，同时也伴随着对构建针对具体分析的非适应性基线模型的呼吁 [67]。这意味着，要确立最佳实践，需要在贴近现实的重组与群体历史情形下，对过滤方法和联合推断方法进行基准测试。

## 图

![图 8.1](../figures/ch08/published/corbettdetig2015_fig1.png)

**图 8.1.** 估计选择对连锁中性变异的影响。把包含搭便车和背景选择的群体遗传模型拟合到 500 kb 窗口的中性多样性和重组率上。灰点为窗口；蓝色为模型拟合；红色为无选择时的预测中性多样性；虚线为观察到的中性多样性。A 为群体很大的黑腹果蝇，B 为群体很小的普氏野马。原样转载自 Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural selection constrains neutral diversity across a wide range of species. *PLoS Biology* 13:e1002112, Figure 1. https://doi.org/10.1371/journal.pbio.1002112。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 8.2](../figures/ch08/fig08_2_background_selection.png)

**图 8.2.** (a) 2 Mb 区域中部位点的期望中性多样性相对中性值（B）随局部重组率的变化，区域内有害突变均匀分布，按 B = exp(−U / (sh + R(1 − sh)))，U = 2Lu，R = cL 计算。该公式忽略选择位点之间的干扰，因此弱选择（sh = 0.001）下接近零的值不现实。(b) 背景选择与清除的差别和共同点。计算值；由 [`scripts/ch08_linked_selection_figures.py`](../scripts/ch08_linked_selection_figures.py) 生成。

## 参考文献

1. Maynard Smith J, Haigh J (1974) The hitch-hiking effect of a favourable gene. *Genetical Research* 23:23-35. https://doi.org/10.1017/s0016672300014634
2. Kaplan NL, Hudson RR, Langley CH (1989) The "hitchhiking effect" revisited. *Genetics* 123:887-899. https://doi.org/10.1093/genetics/123.4.887
3. Charlesworth B, Morgan MT, Charlesworth D (1993) The effect of deleterious mutations on neutral molecular variation. *Genetics* 134:1289-1303. https://doi.org/10.1093/genetics/134.4.1289
4. Nordborg M, Charlesworth B, Charlesworth D (1996) The effect of recombination on background selection. *Genetical Research* 67:159-174. https://doi.org/10.1017/s0016672300033619
5. Hill WG, Robertson A (1966) The effect of linkage on limits to artificial selection. *Genetical Research* 8:269-294. https://doi.org/10.1017/s0016672300010156
6. Gillespie JH (2000) Genetic Drift in an Infinite Population: The Pseudohitchhiking Model. *Genetics* 155:909-919. https://doi.org/10.1093/genetics/155.2.909
7. Charlesworth B (2012) The Effects of Deleterious Mutations on Evolution at Linked Sites. *Genetics* 190:5-22. https://doi.org/10.1534/genetics.111.134288
8. Begun DJ, Aquadro CF (1992) Levels of naturally occurring DNA polymorphism correlate with recombination rates in D. melanogaster. *Nature* 356:519-520. https://doi.org/10.1038/356519a0
9. Comeron JM (2014) Background Selection as Baseline for Nucleotide Variation across the Drosophila Genome. *PLoS Genetics* 10:e1004434. https://doi.org/10.1371/journal.pgen.1004434
10. Elyashiv E, Sattath S, Hu TT, et al. (2016) A Genomic Map of the Effects of Linked Selection in Drosophila. *PLOS Genetics* 12:e1006130. https://doi.org/10.1371/journal.pgen.1006130
11. Sella G, Petrov DA, Przeworski M, et al. (2009) Pervasive Natural Selection in the Drosophila Genome? *PLoS Genetics* 5:e1000495. https://doi.org/10.1371/journal.pgen.1000495
12. McVicker G, Gordon D, Davis C, et al. (2009) Widespread Genomic Signatures of Natural Selection in Hominid Evolution. *PLoS Genetics* 5:e1000471. https://doi.org/10.1371/journal.pgen.1000471
13. Murphy DA, Elyashiv E, Amster G, et al. (2023) Broad-scale variation in human genetic diversity levels is predicted by purifying selection on coding and non-coding elements. *eLife* 12:e76065. https://doi.org/10.7554/eLife.76065
14. Pouyet F, Aeschbacher S, Thiéry A, et al. (2018) Background selection and biased gene conversion affect more than 95% of the human genome and bias demographic inferences. *eLife* 7:e36317. https://doi.org/10.7554/eLife.36317
15. Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural Selection Constrains Neutral Diversity across A Wide Range of Species. *PLOS Biology* 13:e1002112. https://doi.org/10.1371/journal.pbio.1002112
16. Burri R, Nater A, Kawakami T, et al. (2015) Linked selection and recombination rate variation drive the evolution of the genomic landscape of differentiation across the speciation continuum of Ficedula flycatchers. *Genome Research* 25:1656-1665. https://doi.org/10.1101/gr.196485.115
17. Burri R (2017) Interpreting differentiation landscapes in the light of long-term linked selection. *Evolution Letters* 1:118-131. https://doi.org/10.1002/evl3.14
18. Buffalo V (2021) Quantifying the relationship between genetic diversity and population size suggests natural selection cannot explain Lewontin’s Paradox. *eLife* 10:e67509. https://doi.org/10.7554/eLife.67509
19. Charlesworth B, Jensen JD (2022) How Can We Resolve Lewontin’s Paradox? *Genome Biology and Evolution* 14:evac096. https://doi.org/10.1093/gbe/evac096
20. Filatov DA (2019) Extreme Lewontin’s Paradox in Ubiquitous Marine Phytoplankton Species. *Molecular Biology and Evolution* 36:4-14. https://doi.org/10.1093/molbev/msy195
21. Stephan W (2010) Genetic hitchhiking versus background selection: the controversy and its implications. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:1245-1253. https://doi.org/10.1098/rstb.2009.0278
22. Charlesworth B, Jensen JD (2021) Effects of Selection at Linked Sites on Patterns of Genetic Variability. *Annual Review of Ecology, Evolution, and Systematics* 52:177-197. https://doi.org/10.1146/annurev-ecolsys-010621-044528
23. Cutter AD, Payseur BA (2013) Genomic signatures of selection at linked sites: unifying the disparity among species. *Nature Reviews Genetics* 14:262-274. https://doi.org/10.1038/nrg3425
24. Nordborg M, Hu TT, Ishino Y, et al. (2005) The Pattern of Polymorphism in Arabidopsis thaliana. *PLoS Biology* 3:e196. https://doi.org/10.1371/journal.pbio.0030196
25. Beissinger TM, Wang L, Crosby K, et al. (2016) Recent demography drives changes in linked selection across the maize genome. *Nature Plants* 2:16084. https://doi.org/10.1038/nplants.2016.84
26. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape ( Vitis vinifera ssp. vinifera ) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
27. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120

[28] Hudson RR, Kaplan NL (1995) Deleterious background selection with recombination. *Genetics* 141:1605-1617. https://doi.org/10.1093/genetics/141.4.1605

[29] Charlesworth B (1994) The effect of background selection against deleterious mutations on weakly selected, linked variants. *Genetical Research* 63:213-227. https://doi.org/10.1017/s0016672300032365

[31] Braverman JM, Hudson RR, Kaplan NL, et al. (1995) The hitchhiking effect on the site frequency spectrum of DNA polymorphisms. *Genetics* 140:783-796. https://doi.org/10.1093/genetics/140.2.783

[35] Neher RA, Shraiman BI (2011) Genetic Draft and Quasi-Neutrality in Large Facultatively Sexual Populations. *Genetics* 188:975-996. https://doi.org/10.1534/genetics.111.128876

[36] Coop G, Ralph P (2012) Patterns of Neutral Diversity Under General Models of Selective Sweeps. *Genetics* 192:205-224. https://doi.org/10.1534/genetics.112.141861

[37] Comeron JM (2017) Background selection as null hypothesis in population genomics: insights and challenges from Drosophila studies. *Philosophical Transactions of the Royal Society B: Biological Sciences* 372:20160471. https://doi.org/10.1098/rstb.2016.0471

[39] Enard D, Messer PW, Petrov DA (2014) Genome-wide signals of positive selection in human evolution. *Genome Research* 24:885-895. https://doi.org/10.1101/gr.164822.113

[41] Schrider DR, Kern AD (2017) Soft Sweeps Are the Dominant Mode of Adaptation in the Human Genome. *Molecular Biology and Evolution* 34:1863-1877. https://doi.org/10.1093/molbev/msx154

[42] Harris RB, Sackman A, Jensen JD (2018) On the unfounded enthusiasm for soft selective sweeps II: Examining recent evidence from humans, flies, and viruses. *PLOS Genetics* 14:e1007859. https://doi.org/10.1371/journal.pgen.1007859

[45] Schrider DR (2020) Background Selection Does Not Mimic the Patterns of Genetic Diversity Produced by Selective Sweeps. *Genetics* 216:499-519. https://doi.org/10.1534/genetics.120.303469

[46] Romiguier J, Gayral P, Ballenghien M, et al. (2014) Comparative population genomics in animals uncovers the determinants of genetic diversity. *Nature* 515:261-263. https://doi.org/10.1038/nature13685

[48] Chen J, Glémin S, Lascoux M (2017) Genetic Diversity and the Efficacy of Purifying Selection across Plant and Animal Species. *Molecular Biology and Evolution* 34:1417-1428. https://doi.org/10.1093/molbev/msx088

[49] Galtier N (2016) Adaptive Protein Evolution in Animals and the Effective Population Size Hypothesis. *PLOS Genetics* 12:e1005774. https://doi.org/10.1371/journal.pgen.1005774

[51] Vijay N, Weissensteiner M, Burri R, et al. (2017) Genomewide patterns of variation in genetic diversity are shared among populations, species and higher‐order taxa. *Molecular Ecology* 26:4284-4295. https://doi.org/10.1111/mec.14195

[53] Cruickshank TE, Hahn MW (2014) Reanalysis suggests that genomic islands of speciation are due to reduced diversity, not reduced gene flow. *Molecular Ecology* 23:3133-3157. https://doi.org/10.1111/mec.12796

[56] Ewing GB, Jensen JD (2015) The consequences of not accounting for background selection in demographic inference. *Molecular Ecology* 25:135-141. https://doi.org/10.1111/mec.13390

[59] Hämälä T, Tiffin P (2020) Biased Gene Conversion Constrains Adaptation in Arabidopsis thaliana. *Genetics* 215:831-846. https://doi.org/10.1534/genetics.120.303335

[62] Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845

[63] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8

[65] Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution* msw296. https://doi.org/10.1093/molbev/msw296

[66] Kern AD, Hahn MW (2018) The Neutral Theory in Light of Natural Selection. *Molecular Biology and Evolution* 35:1366-1371. https://doi.org/10.1093/molbev/msy092

[67] Johri P, Aquadro CF, Beaumont M, et al. (2022) Recommendations for improving statistical inference in population genomics. *PLOS Biology* 20:e3001669. https://doi.org/10.1371/journal.pbio.3001669

[68] Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7

[69] Chen S, Francioli LC, Goodrich JK, et al. (2023) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0

[70] Torres R, Szpiech ZA, Hernandez RD (2018) Human demographic history has amplified the effects of background selection across the genome. *PLOS Genetics* 14:e1007387. https://doi.org/10.1371/journal.pgen.1007387

[71] Johri P, Riall K, Becher H, et al. (2021) The Impact of Purifying and Background Selection on the Inference of Population History: Problems and Prospects. *Molecular Biology and Evolution* 38:2986-3003. https://doi.org/10.1093/molbev/msab050

[72] Desai MM, Fisher DS (2007) Beneficial Mutation–Selection Balance and the Effect of Linkage on Positive Selection. *Genetics* 176:1759-1798. https://doi.org/10.1534/genetics.106.067678

[73] Neher RA (2013) Genetic Draft, Selective Interference, and Population Genetics of Rapid Adaptation. *Annual Review of Ecology, Evolution, and Systematics* 44:195-215. https://doi.org/10.1146/annurev-ecolsys-110512-135920

[75] Cvijović I, Good BH, Desai MM (2018) The Effect of Strong Purifying Selection on Genetic Diversity. *Genetics* 209:1235-1278. https://doi.org/10.1534/genetics.118.301058

[76] Campos JL, Charlesworth B (2019) The Effects on Neutral Variability of Recurrent Selective Sweeps and Background Selection. *Genetics* 212:287-303. https://doi.org/10.1534/genetics.119.301951

[78] Buffalo V, Coop G (2019) The Linked Selection Signature of Rapid Adaptation in Temporal Genomic Data. *Genetics* 213:1007-1045. https://doi.org/10.1534/genetics.119.302581

[79] Buffalo V, Coop G (2020) Estimating the genome-wide contribution of selection to temporal allele frequency change. *Proceedings of the National Academy of Sciences* 117:20672-20680. https://doi.org/10.1073/pnas.1919039117

[80] Johri P, Charlesworth B, Jensen JD (2020) Toward an Evolutionarily Appropriate Null Model: Jointly Inferring Demography and Purifying Selection. *Genetics* 215:173-192. https://doi.org/10.1534/genetics.119.303002

[81] Johri P, Eyre-Walker A, Gutenkunst RN, et al. (2022) On the prospect of achieving accurate joint estimation of selection with population history. *Genome Biology and Evolution* 14:evac088. https://doi.org/10.1093/gbe/evac088

[82] Berg JJ, Coop G (2014) A Population Genetic Signal of Polygenic Adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412

[83] Pritchard JK, Pickrell JK, Coop G (2010) The Genetics of Human Adaptation: Hard Sweeps, Soft Sweeps, and Polygenic Adaptation. *Current Biology* 20:R208-R215. https://doi.org/10.1016/j.cub.2009.11.055

[85] Hayward LK, Sella G (2022) Polygenic adaptation after a sudden change in environment. *eLife* 11:e66697. https://doi.org/10.7554/elife.66697
