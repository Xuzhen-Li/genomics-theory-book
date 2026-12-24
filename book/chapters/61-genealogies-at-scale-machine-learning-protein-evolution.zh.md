# 第 61 章 大规模谱系、机器学习与蛋白进化

**地位：A 部分验证（全基因组谱系已为数千个现代人类基因组推断出来 [1, 33, 56]，并扩展至古代人类基因组 [2, 58]，但模拟研究报道了有偏的溯祖时间 [93] 和等待距离 [95]，低覆盖度古基因组无法直接构建入谱系 [58]，且此处的实证展示均在人类中进行 [1, 2, 33, 56, 58]）；B 部分验证（监督学习在模拟中对选择或重组的推断达到或超过竞争方法 [18, 39, 41, 45]，并能准确分类模拟的适应性渐渗 [42]，但模拟误设会降低推断性能 [40, 81]，且实证研究大多重复了先前的发现 [46]）；C 有争议（深度模型能够预测基因表达 [7, 122] 和局部调控语法 [119, 120]，但人类基准测试表明其对个体间表达变异的解释力差 [84, 85]，在变异效应方向上频繁出错 [84, 85]，且未能捕捉远端增强子的因果效应 [86]）。**

## 61.1 内容与历史

### 61.1.1 理论的陈述

首先，在重组作用下（见第 7 章），采样的基因组并非由单一的树连接，而是由祖先重组图（ARG）连接，它是一组相互交织的局部谱系树集合，其拓扑结构沿每条染色体发生变化（见第 5 章） [3, 4]；紧凑的树序列算法能够跨数千个现代人类基因组推断此类全基因组历史 [1]，并将现代基因组与古基因组统一起来 [2]。其次，监督机器学习利用带标签的模拟样本训练模型，以直接从基因组变异中推断进化模式，为手工设计的汇总统计量提供了替代方案 [5]。第三，深度神经网络能够从氨基酸序列预测原子精度的三维蛋白结构 [6]，并从长程 DNA 序列上下文预测基因表达以及增强子–启动子相互作用 [7]。

### 61.1.2 历史与关键论文

谱系推断建立在以下基础之上：1981 年基于 DNA 序列的最大似然树估计 [28]、1982 年的溯祖理论 [8]，以及 1983 年含基因内重组的中性无限位点等位基因模型 [9]（见第 5 章）。1996 年，计算密集型的马尔可夫链模拟实现了带重组的祖先推断 [10]；1999 年，重组被表述为沿序列移动的空间点过程 [11]。随后出现了易于计算的近似方法：2003 年用于估计重组率的多位点单倍型连锁不平衡模型 [12]，以及 2005 年的序贯马尔可夫溯祖模型，后者禁止缺乏重叠祖先遗传物质的谱系之间发生溯祖 [13]。这一框架支撑了 2011 年从单个二倍体基因组 [25] 以及 2014 年从多个基因组 [26] 推断人类群体大小，同时也支撑了 2014 年通过穿线法对数十个哺乳动物基因组进行的全基因组 ARG 采样（ARGweaver） [14]。与此同时，DNA 多态性中性检验始于 1989 年 [29]，而近似贝叶斯计算（ABC）在 2002 年利用模拟汇总统计量绕过了显式似然函数 [15]，并在 2010 年对其实际应用进行了综述 [24]。机器学习于 2010 年通过结合频率谱与连锁不平衡统计量 [16] 以及 2011 年通过提升方法 [17] 进入选择扫描领域，随后在 2016 年出现了监督式硬选择性清除与软选择性清除分类方法（S/HIC） [18] 以及针对选择和群体历史的深度学习联合推断 [19]。在蛋白和调控 DNA 方面，1968 年对分子水平进化速率的研究 [30] 和 1973 年对支配蛋白链折叠原则的研究 [31]，早于 2001 年的最大似然氨基酸替换模型 [32]。2011 年，直接耦合分析和最大熵分析从同源序列比对中推断出残基接触 [21] 和三维折叠 [20]。此后，深度学习在 2015 年（DeepSEA） [22] 和 2016 年（Basset） [27] 预测了非编码染色质效应，在 2020 年预测了残基间距离 [23]，并于 2021 年借助 AlphaFold 预测了原子精度结构 [6]。

## 61.2 预测

### 61.2.1 祖先重组图作为完整谱系

由于重组会打破沿染色体的连锁，相邻核苷酸可能遵循不同的遗传路径，因此没有任何单一的树能够描述一组发生重组的基因组样本（见第 7 章） [4, 36]。祖先重组图（ARG）记录了这些相互交织的局部谱系，编码了关于群体大小历史、迁移、混合、重组、突变与选择的信息 [3, 4]。将相关的局部树表示为简洁树序列，可以同时压缩谱系和序列变异 [1, 34]。在无限位点模型下，一种普遍的对偶关系将基于 DNA 序列计算的位点汇总统计量与基于底层树计算的分支统计量联系起来 [34]。利用大型测序数据集对变异进行非参数定年，同样能够量化过去不同时间深度上的共同祖先关系 [35]。即便如此，遗传重建也仅代表人类祖先历史的一部分 [37]。

![图 61.1](../figures/ch61/fig61_1_tree_sequence_arg.png)

**图 61.1. 沿染色体编码祖先重组图的简洁树序列。** 子图（a）展示了由重组点分隔的连续基因组区间上采样基因组的局部谱系树，显示共享分支如何在相邻树之间延续。子图（b）描绘了连接 DNA 多态性位点汇总统计量与树形分支统计量的无限位点对偶关系。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig61_1_tree_sequence_arg.py`](../scripts/fig61_1_tree_sequence_arg.py) 生成。
数据来源： [1, 4, 34, 36, 107]。

### 61.2.2 群体遗传学中的监督学习

监督机器学习通过在进化模拟生成的带标签样本上训练模型来绕过显式似然函数，学习从基因组输入到进化类别或参数的非线性映射 [5, 19, 46]。深度神经网络可以处理相关的汇总统计量 [19]，也可以通过卷积神经网络（CNNs）直接将比对后的基因型视为类图像数组进行处理 [39, 40, 42]。循环神经网络则沿染色体按顺序对基因型列进行建模 [41]，或分析从推断出的 ARG 中提取的特征 [45]。这些框架旨在区分会混淆单一统计量的进化过程，包括将全局群体历史与局部选择分离开来 [19]、在定相 [18] 或未定相 [38] 基因组中区分硬选择性清除与软选择性清除（见第 9 章）、绘制重组格局 [41]，以及检测适应性渐渗或古老渐渗（见第 12 章） [42, 43]。

![图 61.2](../figures/ch61/fig61_2_supervised_ml_workflow.png)

**图 61.2. 群体遗传学中监督机器学习的工作流程。** 子图（a）展示了在已知群体历史、选择、重组或渐渗参数下，溯祖模拟或前向模拟生成带标签的基因型比对或推断的 ARG 特征。子图（b）呈现了神经网络训练、针对模拟误设的领域自适应以及向实证群体基因组的应用。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig61_2_supervised_ml_workflow.py`](../scripts/fig61_2_supervised_ml_workflow.py) 生成。
数据来源： [5, 39, 41, 42, 81, 115, 116]。 [需补引: 用于实证验证子图的公开数据集]。

### 61.2.3 结构预测揭示进化约束

三维结构约束塑造了同源蛋白在序列空间中的分化方式，在多序列比对中留下了保守性和残基共进化的统计特征 [20, 21, 32]（见第 41 章）。将直接残基耦合与间接相关性分离开来能够恢复天然空间接触 [20, 21]；用宏基因组序列扩充比对结果为 614 个蛋白家族生成了高质量的结构模型，其中包括约 140 种新发现的折叠 [51]。捕捉成对依赖关系（EVmutation） [47]，或在无监督深度生成模型中捕捉高阶非线性依赖关系（DeepSequence 和 EVE） [48, 49]，无需临床训练标签即可仅凭序列进化预测突变效应和致病性 [49]。融入物理与生物学结构知识的深度神经网络能够预测残基间距离 [23] 和原子精度折叠 [6]，而 AlphaMissense 将 AlphaFold 与人类及灵长类等位基因频率结合，将全部人类错义替换中的 89% 归类为可能良性或可能致病 [53]。扩展至 2.5 亿条序列 [50] 或 150 亿参数 [52] 的无监督蛋白语言模型能够直接从一级序列提取结构与功能信息，而基于进化的统计模型 [54] 或语言模型（ProGen） [55] 可以设计出具有功能的人工酶。

## 61.3 支持证据

### 61.3.1 数千基因组的树序列

一种推断算法所处理的序列数量，比最多局限于一百个样本的技术高出四个数量级 [1]。Relate 扩展到了涵盖 1000 Genomes 的 26 个群体、超过 10,000 条序列的规模 [33]。非参数方法跨多个数据集推断出了现代人类与古代人类的统一谱系，并利用古样本约束和定年亲缘关系 [2]。相关的谱系方法支持对超过 4500 万个人类 SNPs 进行定年 [35]、选择推断 [60, 61]、人族混合图谱绘制 [62] 以及谱系亲缘关系矩阵构建 [63]。

### 61.3.2 选择与渐渗的机器学习检测

在多项模拟群体遗传学任务中，监督机器学习的表现达到或超过竞争统计工具 [5, 39]。在人类相关的群体历史条件下，即使存在群体历史误设，S/HIC 仍能区分硬选择性清除、软选择性清除、连锁区域与中性区域，并检出了人类 18 号染色体上的选择性清除（见第 9 章） [18]，而 diploS/HIC 将这种分类扩展到了未定相基因型 [38]。在渐渗检测方面（见第 12 章），即使在未定相基因组上，CNNs 对适应性渐渗的模拟准确率也达到了 95% [42]。更多神经网络工具用于推断扩散 [64]、群体结构 [65]、与 ABC 结合推断牛的群体历史 [67]，以及推断带迁移隔离参数 [68]。

### 61.3.3 大规模蛋白结构预测

在 CASP14 的盲评中，AlphaFold 在大多数情况下以可与实验测定相媲美的原子精度预测了单蛋白结构，大幅超越了竞争方法 [6, 73, 74]。RoseTTAFold 采用三轨神经网络接近了这一精度，并对蛋白复合物进行了建模 [69]，而 AlphaFold 3 引入了基于扩散的架构，能够预测蛋白、核酸、小分子、离子和修饰残基的联合复合物 [75]。应用于人类蛋白质组时，AlphaFold 2 覆盖了 98.5% 的蛋白，并以较高置信度预测了 58% 的残基（其中 36% 具有极高置信度），相比之下实验覆盖的比例为 17% [71]；一项独立研究报道，结构覆盖率从 48% 的基线上升至 76%，暗蛋白质组比例从 26% 下降至 10% [79]。AlphaFold DB 从涵盖 21 种模式生物的超过 360,000 个模型 [70] 扩展到超过 2.14 亿个预测结构 [78]，而一个 150 亿参数的语言模型生成了包含超过 6.17 亿个结构的 ESM Metagenomic Atlas，其中超过 2.25 亿个具有高置信度 [52]。加速预测工具（ColabFold） [76] 和结构搜索工具（Foldseek） [77] 将 AlphaFold DB 聚类为 230 万个非单成员聚类，其中 31% 未获注释，揭示了人类免疫相关蛋白推测的原核生物远缘同源性 [78]。

![图 61.3](../figures/ch61/fig61_3_protein_structure_scale.png)

**图 61.3. 从人类蛋白质组到已知蛋白宇宙的大规模蛋白结构预测。** 子图（a）依据本章所引数值汇总人类蛋白质组结构覆盖情况：AlphaFold 2 覆盖了 98.5% 的人类蛋白，并以较高置信度预测了 58% 的残基（其中 36% 具有极高置信度），相比之下实验覆盖比例为 17% [71]；一项独立评估报道总结构覆盖率从 48% 基线上升至 76%，暗蛋白质组比例从 26% 下降至 10% [79]。子图（b）展示预测结构数据库规模的对数尺度扩展：从最初涵盖 21 种模式生物超过 360,000 个模型的 AlphaFold DB [70]，扩展至超过 2.14 亿个预测结构（经 Foldseek 聚类为 230 万个非单成员聚类，其中 31% 未获注释） [76, 77, 78]，以及包含超过 6.17 亿个结构（超过 2.25 亿个高置信度结构）的 ESM Metagenomic Atlas [52]，并标注从 CASP14 单蛋白模型（AlphaFold） [6, 73, 74] 到蛋白复合物（RoseTTAFold） [69] 再到联合生物分子复合物（AlphaFold 3） [75] 的架构演进。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig61_3_protein_structure_scale.py`](../scripts/fig61_3_protein_structure_scale.py) 生成。
数据来源： [6, 52, 69, 70, 71, 73, 74, 75, 76, 77, 78, 79]；[需补引: 此子图的公开数据集]。

## 61.4 反面证据与难点

### 61.4.1 学习模型是黑箱且依赖模拟

深度神经网络在基因组学中提供了很强的预测性能 [5, 82, 83]，但其预测的底层依据往往是未知的 [82]。一篇针对高风险机器学习的评析认为，对不透明模型的事后解释可能会延续错误，并主张改用本身可解释的模型 [80]。可解释人工智能方法旨在从基因组深度学习中提取生物学机制，但每种方法都有特定的假设和局限性 [82]。在群体遗传学中，监督分类器还依赖于模拟训练数据，因为真实的实证进化过程很少为人所知 [46, 68]。当训练模拟未能反映实证群体——即模拟误设——时，预测可能会失效或出现偏差，正如 ImaGene 的选择量化所表明的 [40]，并在基于模拟训练的网络中被广泛指出 [81]。即便如此，2023 年的一篇综述指出，深度学习在群体遗传学中的实证应用大多重复了模式生物中先前的发现，可解释性和不确定的训练数据仍然是持续存在的挑战 [46]。

### 61.4.2 预测不等于机制

尽管 ExPecto 等序列模型能够根据参考 DNA 预测跨位点的转录水平 [92]，但两项基于配对个人基因组与转录组的评估——其中包括 839 名 ROSMAP 个体 [84]——发现，这些模型对个体间表达变异的解释能力有限，且经常未能正确预测顺式调控变异效应的方向 [84, 85]。将序列模型与两项观察性研究和五项扰动实验进行比较的结果表明，Enformer 在很大程度上捕捉到了人类启动子中的因果决定因素，但模型未能捕捉到中长距离上远端增强子的因果效应，这很可能是由于类别不平衡随距离增加而加剧所致 [86]。与晶体学图谱的直接比较表明，即使是极高置信度的 AlphaFold 模型也可能在全局结构域取向和局部主链或侧链构象上存在偏离，并遗漏配体和共价修饰，从而使其成为假设而非实验的替代品 [88]。AlphaFold 的 pLDDT 指标与实测的单突变稳定性变化（ΔΔG）或 GFP 荧光之间表现出极弱相关性或无相关性 [87]。此外，尽管对 74% 的折叠转换残基给出了中等到高置信度，AlphaFold2 在 98 种折叠转换蛋白的 94% 中仅捕捉到一种构象 [89]——尽管序列聚类（AF-Cluster）可以采样替代构象 [90]——而且低置信度区域在很大程度上与固有无序区（占人类蛋白质组的 >30%）重合 [91]。

### 61.4.3 谱系推断中的近似

对于大样本而言，在完整带重组溯祖模型下进行精确似然推断在计算上是不可行的 [13, 14]。在中性溯祖模拟下对 ARGweaver、Relate 和 tsinfer+tsdate 进行的基准测试揭示了明显的精度–可扩展性权衡：ARGweaver 给出了最准确的位点特异性成对溯祖时间，其后验分布比 Relate 更接近预期，而 Relate 通常比 tsinfer+tsdate 更准确 [93]。序贯马尔可夫溯祖模型下的解析推导进一步表明，某些树序列估计器会产生严重有偏的树变化间等待距离分布，而且所有现有的 ARG 方法都面临漏计问题，若不加以校正，将会影响重组率估计 [95]。在完整带重组溯祖模型下的概率贝叶斯推断（ARGinfer）能为拓扑结构、分支长度和重组时间提供校准良好的后验分布，但仍局限于跨越数百千碱基的数十条序列 [96]。

## 61.5 地位与理由

### 61.5.1 地位标签及其理由

陈述 A 为**部分验证**。独立实现的方法能够直接为数千至数十万个现代人类基因组推断全基因组谱系 [1, 33, 56]，并将谱系推断扩展至古代人类基因组 [2, 58]。它尚未达到已验证，因为模拟基准测试揭示了 ARGweaver、Relate 和 tsinfer+tsdate 在推断的溯祖时间上存在系统性偏差 [93]，同时存在有偏的等待距离和漏计问题 [95]，低覆盖度古基因组无法直接置入谱系 [58]，且此处的实证检验局限于人类 [1, 2, 33, 56, 58]。陈述 B 为**部分验证**。监督分类器在模拟中对选择 [18, 39, 45] 和重组 [41] 的推断达到或超过竞争统计方法，并以 95% 的准确率对模拟的适应性渐渗进行分类 [42]。然而，在模拟误设下其性能会下降 [40, 81]，不透明架构阻碍了核查 [80]，且实证研究大多重复了模式生物中先前的发现 [46]。陈述 C 为**有争议**。深度序列模型能够预测基因表达 [7, 122]、经实验验证的基序语法 [119, 120] 以及人类启动子决定因素 [86]，但个人转录组基准测试暴露出其对个体间变异的解释力薄弱且频繁出现变异方向错误 [84, 85]，同时也未能捕捉到远端增强子的因果效应 [86]。蛋白结构预测未单独评级；AlphaFold 在许多单蛋白上达到了实验精度 [6, 72]，但预测结果仍是假设，在精细结构细节和未建模的相互作用方面仍需实验验证 [88]。

### 61.5.2 什么结果会改变判断

现有的谱系估计器在模拟中表现出系统性的溯祖时间偏差 [93] 和等待距离偏差 [95]。若能在非人类生物中实现跨近期与深层溯祖时间的校准、无偏推断，并直接纳入较低覆盖度的古基因组，可能使陈述 A 转向已验证；反之，若表明近似偏差会使生物样本库规模的进化推断失效，则会使其转向有争议。监督群体遗传学模型仍然容易受到模拟误设的影响 [81]。若能表明领域自适应或抗误设分类器能够在汇总统计量失效的实证非模式生物数据集中持续发现经过验证的进化信号，将使陈述 B 增强并转向已验证。调控深度模型目前在个体间变异方向 [84, 85] 和因果远端增强子 [86] 上表现不佳。在扩展的扰动数据上训练、且能同时准确预测个人变异方向和长程增强子因果关系的模型，将使陈述 C 转向已验证；而在分布外个人变异上的持续失效则会将其推向被否定。对构象系综和配体结合复合物的实验验证，将有助于进一步阐明在哪些情形下预测的蛋白结构无需直接测定即可满足需要。

## 61.6 植物、作物与葡萄

### 61.6.1 作物基因组学中的机器学习

由于基因家族间的共同祖先关系在朴素数据划分下可能导致假阳性，采用基因家族引导划分与直系同源基因对比的进化导向深度学习预测了相对 mRNA 丰度，auROC 值达 0.75 至 0.94 [97]。在从细菌到人类的七种模式生物中，基于超过 20,000 个 mRNA 数据集的深度学习利用共进化的编码和非编码调控结构预测了高达 82% 的转录本水平变异 [98]，而一种生成对抗网络（ExpressionGAN）设计的合成序列中，57% 的高表达构建体在体内超过了天然对照 [99]。在 *Arabidopsis thaliana*、*Solanum lycopersicum*、*Sorghum bicolor* 和 *Zea mays* 中，可解释深度模型以超过 80% 的准确率从侧翼区域预测了表达谱，实现了跨物种泛化，在十四个番茄基因组中将变异与表达联系起来，并将 *S. lycopersicum* 与耐旱的 *Solanum pennellii* 区分开来 [100]。在玉米中，k-mer 语言模型以超过 90% 的平均准确率区分了调控区域与非调控区域 [101]。在育种方面，基因组选择加快了育种周期并在玉米中取得了切实增益 [103]，但跨环境迁移能力以及中间组学表型的整合仍是关键障碍 [106]。对六种植物中 18 个性状的基准测试表明，没有单一算法在总体上表现最佳，线性模型与非线性模型在相近数量的性状上胜出，未经特征选择和调参的人工神经网络在任何性状上均未表现最佳，而集成预测始终表现良好 [104]。在水稻和小麦中，支持向量机和基因组 BLUP 表现最佳，其中基因组 BLUP 能够很好地处理群体结构，而随机森林对噪声和缺失数据表现出最强的稳健性 [105]；一篇元综述同样发现，在缺乏足够大型数据集的情况下，深度学习相较于传统基因组预测模型并无明显的总体优势 [102]。现有文献来源中缺乏葡萄中可比的机器学习或全基因组谱系分析 [需补引: 葡萄中的机器学习基因组预测或全基因组谱系研究]。

## 61.7 用公开数据检验

### 61.7.1 数据

第三期 1000 Genomes Project 包含来自 26 个群体的 2504 名个体，涵盖超过 8800 万个定相变异 [107]，其扩展的 30× 高覆盖度 Illumina 发布版本包含 3202 个样本和 602 个完整三联体家系 [108]。更广泛的全球多样性由 Simons Genome Diversity Project（涵盖 142 个群体的 300 个基因组） [110] 以及来自 Human Genome Diversity Project 的 929 个基因组 [109] 提供。用于检验调控序列模型的数据中，ENCODE 绘制了全人类基因组的转录、转录因子关联、染色质结构和组蛋白修饰图谱 [112]，而 Roadmap Epigenomics Consortium 提供了 111 个人类参考表观基因组，测定了组蛋白标记、DNA 可及性、甲基化和 RNA 表达 [113]。变异效应基准测试可使用 MaveDB，这是一个包含深度突变扫描和大规模平行报告基因检测等多重检测的开放数据库 [111]；而蛋白分析可利用 AlphaFold DB，该数据库最初包含涵盖 21 种模式生物蛋白质组的超过 360,000 个预测结构 [70]。

### 61.7.2 工具

用于生成训练数据集和基准测试的开放模拟工具包括 msprime 1.0 [114, 115]、SLiM 3 [117] 和 stdpopsim [116]。谱系与群体历史推断工具包括可扩展的全基因组树序列推断 [1]、现代–古代统一谱系的非参数推断 [2]、Relate [33]、适用于多个定相基因组的 MSMC [26]，以及适用于数百至数千个未定相基因组的 SMC++ [94]。

### 61.7.3 分析

检验谱系推断始于已知真实位点特异性溯祖时间与拓扑结构的中性溯祖模拟，将推断的成对时间与真实值进行比较，并检查采样的后验分布是否与预期分布一致 [93]。在模拟或推断出的树序列上，位点–分支对偶框架可直接计算基于序列和基于树的汇总统计量，得以检查观测到的位点统计量与分支预期之间的差异以寻找生物学信号 [34]，并可结合非参数变异年龄估计 [35]。对于监督群体遗传学分类器，网络在模拟基因型矩阵或 ARG 特征上训练，在匹配与误设的群体历史下进行基准测试，并在实证应用之前结合梯度反转层等领域自适应方法加以评估 [42, 81]。序列到功能模型和蛋白变异预测器则通过将染色质、表达或致病性效应评分与表达数量性状位点、大规模平行报告基因检测、深度突变扫描和临床变异数据集进行比对来检验 [7, 22, 47, 49, 53, 118]。

### 61.7.4 什么结果会推翻这一框架

在谱系重建中，对较小溯祖时间的系统性高估、对较大溯祖时间的低估以及未经校准的后验分布，都可能扭曲下游的进化估计 [93]。在监督群体遗传学中，模拟训练分布与实证群体之间的偏离会引发模拟误设和不可靠的预测 [81]，而不透明架构则妨碍对虚假捷径的核查 [80]。在调控深度学习中，跨基因参考序列的高准确率掩盖了对个体间表达变异预测不佳、顺式调控变异方向预测错误以及在远端增强子因果关系上失效的问题 [84, 85, 86]。在结构生物学中，凡是结构域取向、局部构象或未建模配体偏离晶体学图谱之处，将预测坐标视作实验真相都会失效 [88]。

## 61.8 近年新发现（2015–2026）

### 61.8.1 现代与古基因组的统一谱系

一种通用形式化框架通过特定基因组及其遗传继承区间定义了祖先重组图（ARG），将经典的基于事件的描述与近期的软件输出统一起来 [36]。2022 年，非参数方法跨多个数据集推断出了现代人类与古代人类的统一谱系，处理了缺失和错误数据，利用古样本约束和定年祖先关系，识别出古代个体的后代，并估计出重现人类历史上重大事件的祖先地理位置 [2]。由于大多数古基因组覆盖度较低而无法直接构建入谱系，Colate（2021 年）在无需定相或基因型填充的情况下推断了低覆盖度基因组之间的溯祖速率，并与面向深度测序古基因组的 Relate 扩展配合使用 [58]。该方法应用于 278 个现代样本和 430 个古代样本（平均覆盖度 >0.5×），追踪了早期农夫与欧洲狩猎采集者之间的动态群体结构和定向基因流 [58]。考虑群体历史的贝叶斯 ARG 推断（ARGweaver-D，2020 年）绘制了更深层的人族混合图谱，估计尼安德特人基因组的 3% 源自 200,000–300,000 年前的古代人类基因流，丹尼索瓦人基因组的 1% 来自一支未测序的分化人族，其中约 15%（至少约 4 Mb）的区域随后渐渗入现代人类 [62]。谱系研究还扩展到了复杂性状（见第 30 章）：ASMC（2018 年）分析了 113,851 个英国 UK Biobank 样本和 498 个荷兰基因组，在强背景选择区域发现了近期选择和富集的疾病遗传力 [57]，而 ARG-Needle（2023 年）为 337,464 名 UK Biobank 个体构建了谱系，检测到 134 个罕见和极罕见关联（频率 0.0007–0.1%），而使用约 65,000 条单倍型进行基因型填充检测到 64 个 [56]。针对 56 个人类多基因性状和 137 对相关性状的全似然谱系检验（2021 年）揭示了广泛的相关响应（2.6 倍富集），将教育程度和发色上的信号在很大程度上归因于相关响应 [61]。作为遗传重建的补充，将 400 万条教区记录与 2276 份法国基因型和 20,451 份法裔加拿大基因型结合，将亲缘关系与魁北克河网联系起来，并生成了包含 1,426,749 名个体的模拟数据集 [59]。

### 61.8.2 群体遗传学的监督机器学习

自 2018 年以来，监督机器学习和深度神经网络已成为计算群体遗传学中的主要推断框架 [5, 39, 46]。直接应用于格式化为图像的序列比对的卷积神经网络（CNNs），在群体历史、基因流、重组和适应任务上经常达到或超过专家推导的统计方法，其中包括缺乏详细理论处理的问题 [39]。超越图像矩阵之后，ReLERNN（2020 年）将循环神经网络应用于基因型比对列，从少量混池样本或个体样本中推断全基因组重组图谱，相较于现有工具提高了准确率并降低了偏差 [41]。2022 年，SIA 将长短期记忆循环网络与推断出的 ARG 特征相连接，在欧洲人类模拟中达到或超过了最先进的机器学习和基于 ARG 的方法 [45]。神经网络模型还推进了混合与空间推断：深度学习 ABC（2019 年）支持亚洲和大洋洲群体中存在第三次古老渐渗 [43]。在四个西非群体中，位点频率谱分析显示 2% 至 19% 的血统来自幽灵古老人群，无参考方法（2020 年）进一步在基因组上定位了这些古老片段 [44]。其他架构在无需个体坐标的情况下估计了 12 个物种的每代平均扩散距离（disperseNN，2023 年），得出的距离大于标志重捕研究 [64]，并通过变分自编码器（popvae，2021 年）可视化了人类和 *Anopheles* 蚊中的非线性群体结构 [65]。针对模拟误设问题，带梯度反转层的领域自适应神经网络（dadaSIA 和领域自适应 ReLERNN，2023 年）大幅降低了误设和 ARG 推断误差，改进了 1000 Genomes 的 CEU 数据中的选择估计 [81]。

### 61.8.3 序列到功能的深度模型

早期的卷积网络学习了 164 种细胞类型的染色质可及性（Basset，2016 年） [27]，跨染色体预测了细胞类型特异性的表观遗传和转录图谱（2018 年） [118]，并评估了超过 1.4 亿个人类启动子近端突变对组织特异性表达和疾病风险的效应（ExPecto，2018 年） [92]。专用网络针对不同的调控层次展开建模：一种从 pre-mRNA 序列预测剪接连接点的深度神经网络（2019 年）在 28 名自闭症或智力障碍患者中的 21 名中验证了隐匿剪接改变变异，并估计罕见遗传病中 9%–11% 的致病突变通过该机制发挥作用 [123]；Xpresso（2020 年）依据启动子序列和稳定性特征分别解释了人类和小鼠稳态 mRNA 变异的 59% 和 71% [124]；Sei（2022 年）将跨越超过 1300 种细胞系和组织的 21,907 份染色质图谱归类为序列类别 [125]。Enformer（2021 年）整合了远达 100 kb 的长程相互作用，直接从 DNA 序列改进了基因表达预测、天然与饱和诱变变异评分以及增强子–启动子相互作用预测 [7]，而 Borzoi（2025 年）预测了细胞和组织特异性的 RNA-seq 覆盖度，以联合评估转录、剪接和多聚腺苷酸化 [126]。在碱基分辨率上，BPNet（2021 年）揭示了经 CRISPR 点突变验证的定向转录因子协同作用和 Nanog 结合的螺旋周期性 [119]，而指数型第一层激活函数提高了 CNNs 中的基序可解释性 [132]。大规模实验检测增强了序列到表达的建模：DeepSTARR（2022 年）在 *Drosophila* S2 细胞中学习了基序侧翼和间距规则，在超过 40,000 个果蝇和人类增强子中加以验证，并设计了合成增强子 [120]；对超过 1 亿个随机酵母启动子的检测（2020 年）产生了可解释模型，预测了约 94% 的测试启动子表达和约 89% 的天然启动子表达 [122]，后来又扩展用于绘制启动子适合度景观、边际收益递减上位性和调控可进化性（见第 41 章） [121]；神经网络引导的优化（2024 年）构建出在体外和体内的细胞类型特异性方面均优于天然人类序列的合成顺式调控元件 [131]。无监督 DNA 语言模型——包括 DNABERT（2021 年） [130]、在 *Arabidopsis thaliana* 和七个十字花目物种上训练且表现优于 phyloP 和 phastCons 的 GPN（2023 年） [128]、在数百万个原核生物和噬菌体基因组上训练用于零样本预测以及 CRISPR-Cas 和转座子协同设计的 Evo（2024 年） [129]，以及跨越 3202 个人类基因组和 850 个多样化基因组并扩展至 25 亿参数的 Nucleotide Transformer（2025 年） [127]——扩展了迁移学习，但大型复杂基因组仍构成持续挑战 [133]。然而，关键在于，2023 年的基准测试表明，现有的人类模型对个人转录组中个体间表达变异的解释力差，且频繁误判顺式调控变异方向 [84, 85]，而 Enformer 虽能捕捉启动子的因果决定因素，模型却未能捕捉中长距离上远端增强子的因果效应 [86]。

![图 61.4](../figures/ch61/fig61_4_sequence_to_function.png)

**图 61.4. 深度序列到功能预测与个人转录组评估。** 子图（a）展示了一段长 DNA 序列窗口（在 Enformer 中长达 100 kb）输入深度神经网络，以输出预测的基因表达、染色质可及性和增强子–启动子相互作用轨道。子图（b）对比了跨基因参考序列预测准确率与个体间变异效应方向及远端增强子扰动基准测试结果。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig61_4_sequence_to_function.py`](../scripts/fig61_4_sequence_to_function.py) 生成。
数据来源： [7, 84, 85, 86, 112, 113]。

![图 61.5](../figures/ch61/fig61_5_sequence_to_function_deep_model_concept.png)

**图 61.5. 序列到功能深度模型从 DNA 序列预测调控轨道与变异效应。** 子图 a：一段约 100–200 kb 的基因组 DNA 窗口，包含远端增强子（上游约 50 kb）和带转录起始位点的启动子，输入一个两阶段深度神经网络。卷积层提取局部转录因子结合基序和剪接信号，Transformer 自注意力层捕捉最远约 100 kb 的长程增强子–启动子互作 [7, 27, 118]。模型预测细胞类型特异的信号轨道，包括染色质可及性（ATAC-seq、DNase）、转录因子结合与组蛋白修饰（ChIP-seq）以及基因表达（RNA-seq、CAGE）[123, 124, 125, 126]。子图 b：计算变异效应评分时，比较参考等位基因的预测信号 f(Ref) 与单核苷酸替换后备选等位基因的预测信号 f(Alt)，两者之差 Δ predicted signal = f(Alt) − f(Ref) 用来估计该变异的效应 [7, 92]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[7, 27, 92, 118, 123, 124, 125, 126]。

## 61.9 常见错误

1. **将跨基因参考序列准确率等同于个人变异效应预测。** 能够根据参考基因组准确预测跨基因表达的深度调控模型，在配对个人基因组–转录组队列中对个体间表达变异的解释能力仍然有限，且经常预测错误顺式调控变异效应的方向 [84, 85]。
2. **假定较大的神经网络感受野就能捕捉远端增强子的因果关系。** 尽管 Enformer 整合了远达 100 kb 的序列上下文 [7]，扰动基准测试表明，基于序列的模型能够捕捉启动子的因果决定因素，却未能捕捉中长距离远端增强子的因果效应 [86]。
3. **将预测的蛋白结构直接视为实验或生物物理系综的替代品。** 高置信度的 AlphaFold 预测结果在结构域取向和局部构象上可能偏离晶体学图谱，并遗漏配体和共价修饰 [88]，在所测试折叠转换蛋白的 94% 中漏掉了替代构象 [89]，而且其 pLDDT 指标与单突变稳定性变化之间表现出极弱相关性或无相关性 [87]。
4. **假定推断的谱系在所有溯祖时间上都是无偏的。** 中性溯祖基准测试表明，ARGweaver、Relate 和 tsinfer+tsdate 都倾向于高估较小的溯祖时间并低估较大的溯祖时间 [93]，同时等待距离分布可能存在偏差，重组事件也可能被漏计 [95]。
5. **未检验群体历史误设或进化数据泄漏就部署基于模拟训练的分类器。** 当模拟训练数据偏离实证群体时，监督群体遗传学模型可能会失效或产生有偏的选择估计 [40, 81]；而在不考虑基因家族亲缘关系的情况下划分植物基因，会在表达预测中产生假阳性 [97]。

## 61.10 未解决的问题

### 61.10.1 深度模型是否学到了因果调控逻辑？

这一问题仍未解决，因为大型人类序列到表达模型是在相关性设定下训练的，仅接触到跨基因的进化序列变异 [86]。尽管 Enformer 整合了长达 100 kb 的上下文并改进了表达及增强子–启动子预测 [7]，但在配对个人基因组和转录组上进行的独立评估——包括 839 名 ROSMAP 个体 [84]——揭示了其对个体间表达变异的解释力有限，且在变异效应方向上频繁出错，这与基序语法学习不足有关 [84, 85]。相比之下，对超过 1 亿个随机酵母启动子的大规模检测产生了可解释模型，预测了约 94% 的测试启动子表达和约 89% 的天然启动子表达 [122]，并绘制了启动子适合度景观 [121]，而神经网络模型还引导设计了经体外和体内验证的细胞类型特异性人类顺式调控元件 [131]。可解释人工智能 [82]、本身可解释的设计 [80] 以及能够改善基序恢复的指数型第一层激活函数 [132] 提供了互补工具。在更大规模的因果扰动数据集和多样化个人转录组上训练并检验长程架构——同时结合本身可解释的基序——可能有助于阐明深度模型在局部启动子之外究竟在多大程度上学到了真正的因果调控逻辑。

### 61.10.2 能否为克隆和多倍体物种可靠推断祖先重组图？

近期综述强调，ARG 推断正在变革实证进化基因组学 [3, 4]，但群体遗传学理论和工具主要针对有性生殖二倍体开发 [135, 136, 138, 140]。在部分克隆生物中（见第 11 章），偶发的有性重组会改变进化轨迹，但遗传指标仅在极高克隆率（c > 0.95）下才有明显响应，而且现实样本量会导致对克隆率产生系统性的一至两个数量级低估 [134, 135]。在多倍体中（见第 21 章），加倍的染色体、等位基因剂量不确定性、四体性、双减数、混合遗传模式以及区分直系同源与旁系同源基因的困难都违背了二倍体假设，更大的数据集甚至可能加剧偏差 [136, 138, 140]。现有进展分别应对了这一问题的不同部分：无重组的同源四倍体溯祖理论将祖先过程近似为按有效群体大小 4N 缩放的 Kingman 溯祖过程，其中双减数的作用类似于部分自交 [139]；经验贝叶斯和基因型似然方法，例如 updog（应用于六倍体甘薯 *Ipomoea batatas*） [137] 和 EBG [138]，改进了等位基因偏倚、优先配对和低覆盖度下的多倍体基因分型；长读长定相推进了多倍体植物基因组组装 [141]；监督学习则改进了部分克隆性 [135] 和网状杂交 [66] 的估计。将定相的多倍体组装结果和剂量感知似然函数，与纳入多体遗传、双减数和部分克隆性的带重组溯祖模拟器相结合，可能有助于解决在克隆和多倍体谱系中能否实现可靠 ARG 推断的问题。

### 61.10.3 在模拟数据上训练的模型应如何验证？

群体遗传学中的监督机器学习和深度学习依赖于模拟训练数据，因为实证进化历史很少能直接获知 [5, 39, 46]。尽管 msprime 1.0 [115]、SLiM 3 等非 Wright–Fisher 空间前向模拟器 [117] 以及 stdpopsim 等社区模型目录 [116] 支持日益复杂的训练与基准测试，但当模拟训练分布偏离实证数据时——即模拟误设问题——模型仍然可能失效 [81]。当前研究在留出和误设的模拟情景下评估稳健性 [42, 67]，将神经网络与近似贝叶斯计算相结合 [67]，并应用带梯度反转层的领域自适应神经网络（如 dadaSIA 和领域自适应 ReLERNN），在补偿 ARG 推断误差的同时对齐模拟特征分布与实证特征分布 [81]。将跨模拟器的分布外压力测试与以独立考古、系谱或实验证据为锚点的实证对照结合起来——并将领域自适应与可解释诊断相结合——可能有助于阐明基于模拟训练的模型向自然群体泛化的可靠程度。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 61.6](../figures/external/P_frederick_sanger.jpg)

**图 61.6.** 弗雷德里克·桑格。他两次获得诺贝尔化学奖，分别因为蛋白质测序和 DNA 测序。 摄影者不详；美国国家医学图书馆。来源：Wikimedia Commons。许可：公有领域。

![图 61.7](../figures/external/trails2024_fig5_output_chr1.png)

**图 61.7.** TRAILS 利用不完全谱系分选重建祖先关系的输出示例（1 号染色体）。 原样转载自 Rivas-González I, Schierup MH, Wakeley J 等 (2024) TRAILS: Tree reconstruction of ancestry using incomplete lineage sorting. *PLOS Genetics* 20:e1010836, Fig. 5. https://doi.org/10.1371/journal.pgen.1010836。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 61.8](../figures/external/singer2025_fig4_arg_ci_runtime.png)

**图 61.8.** SINGER、ARGweaver 和 Relate 后验 ARG 样本的性质与运行时间，包括两两溯祖时间的可信区间。 原样转载自 Deng Y, Nielsen R, Song YS (2025) Robust and accurate Bayesian inference of genome-wide genealogies for hundreds of genomes. *Nature Genetics* 57:2124–2135, Fig. 4. https://doi.org/10.1038/s41588-025-02317-9。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Kelleher J, Wong Y, Wohns AW, et al. (2019) Inferring whole-genome histories in large population datasets. *Nature Genetics* 51:1330-1338. https://doi.org/10.1038/s41588-019-0483-y
[2] Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375:eabi8264. https://doi.org/10.1126/science.abi8264
[3] Nielsen R, Vaughn AH, Deng Y (2025) Inference and applications of ancestral recombination graphs. *Nature Reviews Genetics* 26:47-58. https://doi.org/10.1038/s41576-024-00772-4
[4] Lewanski AL, Grundler MC, Bradburd GS (2024) The era of the ARG: An introduction to ancestral recombination graphs and their significance in empirical evolutionary genomics. *PLOS Genetics* 20:e1011110. https://doi.org/10.1371/journal.pgen.1011110
[5] Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
[6] Jumper J, Evans R, Pritzel A, et al. (2021) Highly accurate protein structure prediction with AlphaFold. *Nature* 596:583-589. https://doi.org/10.1038/s41586-021-03819-2
[7] Avsec Ž, Agarwal V, Visentin D, et al. (2021) Effective gene expression prediction from sequence by integrating long-range interactions. *Nature Methods* 18:1196-1203. https://doi.org/10.1038/s41592-021-01252-x
[8] Kingman JFC (1982) The coalescent. *Stochastic Processes and their Applications* 13:235-248. https://doi.org/10.1016/0304-4149(82)90011-4
[9] Hudson RR (1983) Properties of a neutral allele model with intragenic recombination. *Theoretical Population Biology* 23:183-201. https://doi.org/10.1016/0040-5809(83)90013-8
[10] Griffiths RC, Marjoram P (1996) Ancestral Inference from Samples of DNA Sequences with Recombination. *Journal of Computational Biology* 3:479-502. https://doi.org/10.1089/cmb.1996.3.479
[11] Wiuf C, Hein J (1999) Recombination as a Point Process along Sequences. *Theoretical Population Biology* 55:248-259. https://doi.org/10.1006/tpbi.1998.1403
[12] Li N, Stephens M (2003) Modeling Linkage Disequilibrium and Identifying Recombination Hotspots Using Single-Nucleotide Polymorphism Data. *Genetics* 165:2213-2233. https://doi.org/10.1093/genetics/165.4.2213
[13] McVean GAT, Cardin NJ (2005) Approximating the coalescent with recombination. *Philosophical Transactions of the Royal Society B: Biological Sciences* 360:1387-1393. https://doi.org/10.1098/rstb.2005.1673
[14] Rasmussen MD, Hubisz MJ, Gronau I, et al. (2014) Genome-Wide Inference of Ancestral Recombination Graphs. *PLoS Genetics* 10:e1004342. https://doi.org/10.1371/journal.pgen.1004342
[15] Beaumont MA, Zhang W, Balding DJ (2002) Approximate Bayesian Computation in Population Genetics. *Genetics* 162:2025-2035. https://doi.org/10.1093/genetics/162.4.2025
[16] Pavlidis P, Jensen JD, Stephan W (2010) Searching for Footprints of Positive Selection in Whole-Genome SNP Data From Nonequilibrium Populations. *Genetics* 185:907-922. https://doi.org/10.1534/genetics.110.116459
[17] Lin K, Li H, Schlötterer C, et al. (2011) Distinguishing Positive Selection From Neutral Evolution: Boosting the Performance of Summary Statistics. *Genetics* 187:229-244. https://doi.org/10.1534/genetics.110.122614
[18] Schrider DR, Kern AD (2016) S/HIC: Robust Identification of Soft and Hard Sweeps Using Machine Learning. *PLOS Genetics* 12:e1005928. https://doi.org/10.1371/journal.pgen.1005928
[19] Sheehan S, Song YS (2016) Deep Learning for Population Genetic Inference. *PLOS Computational Biology* 12:e1004845. https://doi.org/10.1371/journal.pcbi.1004845
[20] Marks DS, Colwell LJ, Sheridan R, et al. (2011) Protein 3D Structure Computed from Evolutionary Sequence Variation. *PLoS ONE* 6:e28766. https://doi.org/10.1371/journal.pone.0028766
[21] Morcos F, Pagnani A, Lunt B, et al. (2011) Direct-coupling analysis of residue coevolution captures native contacts across many protein families. *Proceedings of the National Academy of Sciences* 108:E1293-E1301. https://doi.org/10.1073/pnas.1111471108
[22] Zhou J, Troyanskaya OG (2015) Predicting effects of noncoding variants with deep learning–based sequence model. *Nature Methods* 12:931-934. https://doi.org/10.1038/nmeth.3547
[23] Senior AW, Evans R, Jumper J, et al. (2020) Improved protein structure prediction using potentials from deep learning. *Nature* 577:706-710. https://doi.org/10.1038/s41586-019-1923-7
[24] Csilléry K, Blum MGB, Gaggiotti OE, et al. (2010) Approximate Bayesian Computation (ABC) in practice. *Trends in Ecology & Evolution* 25:410-418. https://doi.org/10.1016/j.tree.2010.04.001
[25] Li H, Durbin R (2011) Inference of human population history from individual whole-genome sequences. *Nature* 475:493-496. https://doi.org/10.1038/nature10231
[26] Schiffels S, Durbin R (2014) Inferring human population size and separation history from multiple genome sequences. *Nature Genetics* 46:919-925. https://doi.org/10.1038/ng.3015
[27] Kelley DR, Snoek J, Rinn JL (2016) Basset: learning the regulatory code of the accessible genome with deep convolutional neural networks. *Genome Research* 26:990-999. https://doi.org/10.1101/gr.200535.115
[28] Felsenstein J (1981) Evolutionary trees from DNA sequences: A maximum likelihood approach. *Journal of Molecular Evolution* 17:368-376. https://doi.org/10.1007/bf01734359
[29] Tajima F (1989) Statistical method for testing the neutral mutation hypothesis by DNA polymorphism.. *Genetics* 123:585-595. https://doi.org/10.1093/genetics/123.3.585
[30] Kimura M (1968) Evolutionary Rate at the Molecular Level. *Nature* 217:624-626. https://doi.org/10.1038/217624a0
[31] Anfinsen CB (1973) Principles that Govern the Folding of Protein Chains. *Science* 181:223-230. https://doi.org/10.1126/science.181.4096.223
[32] Whelan S, Goldman N (2001) A General Empirical Model of Protein Evolution Derived from Multiple Protein Families Using a Maximum-Likelihood Approach. *Molecular Biology and Evolution* 18:691-699. https://doi.org/10.1093/oxfordjournals.molbev.a003851
[33] Speidel L, Forest M, Shi S, et al. (2019) A method for genome-wide genealogy estimation for thousands of samples. *Nature Genetics* 51:1321-1329. https://doi.org/10.1038/s41588-019-0484-x
[34] Ralph P, Thornton K, Kelleher J (2020) Efficiently Summarizing Relationships in Large Samples: A General Duality Between Statistics of Genealogies and Genomes. *Genetics* 215:779-797. https://doi.org/10.1534/genetics.120.303253
[35] Albers PK, McVean G (2020) Dating genomic variants and shared ancestry in population-scale sequencing data. *PLOS Biology* 18:e3000586. https://doi.org/10.1371/journal.pbio.3000586
[36] Wong Y, Ignatieva A, Koskela J, et al. (2024) A general and efficient representation of ancestral recombination graphs. *GENETICS* 228:iyae100. https://doi.org/10.1093/genetics/iyae100
[37] Mathieson I, Scally A (2020) What is ancestry? *PLOS Genetics* 16:e1008624. https://doi.org/10.1371/journal.pgen.1008624
[38] Kern AD, Schrider DR (2018) diploS/HIC: An Updated Approach to Classifying Selective Sweeps. *G3 Genes|Genomes|Genetics* 8:1959-1970. https://doi.org/10.1534/g3.118.200262
[39] Flagel L, Brandvain Y, Schrider DR (2019) The Unreasonable Effectiveness of Convolutional Neural Networks in Population Genetic Inference. *Molecular Biology and Evolution* 36:220-238. https://doi.org/10.1093/molbev/msy224
[40] Torada L, Lorenzon L, Beddis A, et al. (2019) ImaGene: a convolutional neural network to quantify natural selection from genomic data. *BMC Bioinformatics* 20:337. https://doi.org/10.1186/s12859-019-2927-x
[41] Adrion JR, Galloway JG, Kern AD (2020) Predicting the Landscape of Recombination Using Deep Learning. *Molecular Biology and Evolution* 37:1790-1808. https://doi.org/10.1093/molbev/msaa038
[42] Gower G, Picazo PI, Fumagalli M, et al. (2021) Detecting adaptive introgression in human evolution using convolutional neural networks. *eLife* 10:e64669. https://doi.org/10.7554/elife.64669
[43] Mondal M, Bertranpetit J, Lao O (2019) Approximate Bayesian computation with deep learning supports a third archaic introgression in Asia and Oceania. *Nature Communications* 10:246. https://doi.org/10.1038/s41467-018-08089-7
[44] Durvasula A, Sankararaman S (2020) Recovering signals of ghost archaic introgression in African populations. *Science Advances* 6:eaax5097. https://doi.org/10.1126/sciadv.aax5097
[45] Hejase HA, Mo Z, Campagna L, et al. (2022) A Deep-Learning Approach for Inference of Selective Sweeps from the Ancestral Recombination Graph. *Molecular Biology and Evolution* 39:msab332. https://doi.org/10.1093/molbev/msab332
[46] Korfmann K, Gaggiotti OE, Fumagalli M (2023) Deep Learning in Population Genetics. *Genome Biology and Evolution* 15:evad008. https://doi.org/10.1093/gbe/evad008
[47] Hopf TA, Ingraham JB, Poelwijk FJ, et al. (2017) Mutation effects predicted from sequence co-variation. *Nature Biotechnology* 35:128-135. https://doi.org/10.1038/nbt.3769
[48] Riesselman AJ, Ingraham JB, Marks DS (2018) Deep generative models of genetic variation capture the effects of mutations. *Nature Methods* 15:816-822. https://doi.org/10.1038/s41592-018-0138-4
[49] Frazer J, Notin P, Dias M, et al. (2021) Disease variant prediction with deep generative models of evolutionary data. *Nature* 599:91-95. https://doi.org/10.1038/s41586-021-04043-8
[50] Rives A, Meier J, Sercu T, et al. (2021) Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences. *Proceedings of the National Academy of Sciences* 118:e2016239118. https://doi.org/10.1073/pnas.2016239118
[51] Ovchinnikov S, Park H, Varghese N, et al. (2017) Protein structure determination using metagenome sequence data. *Science* 355:294-298. https://doi.org/10.1126/science.aah4043
[52] Lin Z, Akin H, Rao R, et al. (2023) Evolutionary-scale prediction of atomic-level protein structure with a language model. *Science* 379:1123-1130. https://doi.org/10.1126/science.ade2574
[53] Cheng J, Novati G, Pan J, et al. (2023) Accurate proteome-wide missense variant effect prediction with AlphaMissense. *Science* 381:eadg7492. https://doi.org/10.1126/science.adg7492
[54] Russ WP, Figliuzzi M, Stocker C, et al. (2020) An evolution-based model for designing chorismate mutase enzymes. *Science* 369:440-445. https://doi.org/10.1126/science.aba3304
[55] Madani A, Krause B, Greene ER, et al. (2023) Large language models generate functional protein sequences across diverse families. *Nature Biotechnology* 41:1099-1106. https://doi.org/10.1038/s41587-022-01618-2
[56] Zhang BC, Biddanda A, Gunnarsson ÁF, et al. (2023) Biobank-scale inference of ancestral recombination graphs enables genealogical analysis of complex traits. *Nature Genetics* 55:768-776. https://doi.org/10.1038/s41588-023-01379-x
[57] Palamara PF, Terhorst J, Song YS, et al. (2018) High-throughput inference of pairwise coalescence times identifies signals of selection and enriched disease heritability. *Nature Genetics* 50:1311-1317. https://doi.org/10.1038/s41588-018-0177-x
[58] Speidel L, Cassidy L, Davies RW, et al. (2021) Inferring Population Histories for Ancient Genomes Using Genome-Wide Genealogies. *Molecular Biology and Evolution* 38:3497-3511. https://doi.org/10.1093/molbev/msab174
[59] Anderson-Trocmé L, Nelson D, Zabad S, et al. (2023) On the genes, genealogies, and geographies of Quebec. *Science* 380:849-855. https://doi.org/10.1126/science.add5300
[60] Stern AJ, Wilton PR, Nielsen R (2019) An approximate full-likelihood method for inferring selection and allele frequency trajectories from DNA sequence data. *PLOS Genetics* 15:e1008384. https://doi.org/10.1371/journal.pgen.1008384
[61] Stern AJ, Speidel L, Zaitlen NA, et al. (2021) Disentangling selection on genetically correlated polygenic traits via whole-genome genealogies. *The American Journal of Human Genetics* 108:219-239. https://doi.org/10.1016/j.ajhg.2020.12.005
[62] Hubisz MJ, Williams AL, Siepel A (2020) Mapping gene flow between ancient hominins through demography-aware inference of the ancestral recombination graph. *PLOS Genetics* 16:e1008895. https://doi.org/10.1371/journal.pgen.1008895
[63] Fan C, Mancuso N, Chiang CWK (2022) A genealogical estimate of genetic relationships. *The American Journal of Human Genetics* 109:812-824. https://doi.org/10.1016/j.ajhg.2022.03.016
[64] Smith CCR, Tittes S, Ralph PL, et al. (2023) Dispersal inference from population genetic variation using a convolutional neural network. *GENETICS* 224:iyad068. https://doi.org/10.1093/genetics/iyad068
[65] Battey CJ, Coffing GC, Kern AD (2021) Visualizing population structure with variational autoencoders. *G3 Genes|Genomes|Genetics* 11:jkaa036. https://doi.org/10.1093/g3journal/jkaa036
[66] Blischak PD, Barker MS, Gutenkunst RN (2021) Chromosome‐scale inference of hybrid speciation and admixture with convolutional neural networks. *Molecular Ecology Resources* 21:2676-2688. https://doi.org/10.1111/1755-0998.13355
[67] Sanchez T, Cury J, Charpiat G, et al. (2021) Deep learning for population size history inference: Design, comparison and combination with approximate Bayesian computation. *Molecular Ecology Resources* 21:2645-2660. https://doi.org/10.1111/1755-0998.13224
[68] Wang Z, Wang J, Kourakos M, et al. (2021) Automatic inference of demographic parameters using generative adversarial networks. *Molecular Ecology Resources* 21:2689-2705. https://doi.org/10.1111/1755-0998.13386
[69] Baek M, DiMaio F, Anishchenko I, et al. (2021) Accurate prediction of protein structures and interactions using a three-track neural network. *Science* 373:871-876. https://doi.org/10.1126/science.abj8754
[70] Varadi M, Anyango S, Deshpande M, et al. (2022) AlphaFold Protein Structure Database: massively expanding the structural coverage of protein-sequence space with high-accuracy models. *Nucleic Acids Research* 50:D439-D444. https://doi.org/10.1093/nar/gkab1061
[71] Tunyasuvunakool K, Adler J, Wu Z, et al. (2021) Highly accurate protein structure prediction for the human proteome. *Nature* 596:590-596. https://doi.org/10.1038/s41586-021-03828-1
[72] Akdel M, Pires DEV, Pardo EP, et al. (2022) A structural biology community assessment of AlphaFold2 applications. *Nature Structural & Molecular Biology* 29:1056-1067. https://doi.org/10.1038/s41594-022-00849-w
[73] Kryshtafovych A, Schwede T, Topf M, et al. (2021) Critical assessment of methods of protein structure prediction (CASP)—Round XIV. *Proteins: Structure, Function, and Bioinformatics* 89:1607-1617. https://doi.org/10.1002/prot.26237
[74] Pereira J, Simpkin AJ, Hartmann MD, et al. (2021) High‐accuracy protein structure prediction in CASP14. *Proteins: Structure, Function, and Bioinformatics* 89:1687-1699. https://doi.org/10.1002/prot.26171
[75] Abramson J, Adler J, Dunger J, et al. (2024) Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature* 630:493-500. https://doi.org/10.1038/s41586-024-07487-w
[76] Mirdita M, Schütze K, Moriwaki Y, et al. (2022) ColabFold: making protein folding accessible to all. *Nature Methods* 19:679-682. https://doi.org/10.1038/s41592-022-01488-1
[77] van Kempen M, Kim SS, Tumescheit C, et al. (2024) Fast and accurate protein structure search with Foldseek. *Nature Biotechnology* 42:243-246. https://doi.org/10.1038/s41587-023-01773-0
[78] Barrio-Hernandez I, Yeo J, Jänes J, et al. (2023) Clustering predicted structures at the scale of the known protein universe. *Nature* 622:637-645. https://doi.org/10.1038/s41586-023-06510-w
[79] Porta-Pardo E, Ruiz-Serra V, Valentini S, et al. (2022) The structural coverage of the human proteome before and after AlphaFold. *PLOS Computational Biology* 18:e1009818. https://doi.org/10.1371/journal.pcbi.1009818
[80] Rudin C (2019) Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. *Nature Machine Intelligence* 1:206-215. https://doi.org/10.1038/s42256-019-0048-x
[81] Mo Z, Siepel A (2023) Domain-adaptive neural networks improve supervised machine learning based on simulated population genetic data. *PLOS Genetics* 19:e1011032. https://doi.org/10.1371/journal.pgen.1011032
[82] Novakovsky G, Dexter N, Libbrecht MW, et al. (2023) Obtaining genetics insights from deep learning via explainable artificial intelligence. *Nature Reviews Genetics* 24:125-137. https://doi.org/10.1038/s41576-022-00532-2
[83] Eraslan G, Avsec Ž, Gagneur J, et al. (2019) Deep learning: new computational modelling techniques for genomics. *Nature Reviews Genetics* 20:389-403. https://doi.org/10.1038/s41576-019-0122-6
[84] Sasse A, Ng B, Spiro AE, et al. (2023) Benchmarking of deep neural networks for predicting personal gene expression from DNA sequence highlights shortcomings. *Nature Genetics* 55:2060-2064. https://doi.org/10.1038/s41588-023-01524-6
[85] Huang C, Shuai RW, Baokar P, et al. (2023) Personal transcriptome variation is poorly explained by current genomic deep learning models. *Nature Genetics* 55:2056-2059. https://doi.org/10.1038/s41588-023-01574-w
[86] Karollus A, Mauermeier T, Gagneur J (2023) Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. *Genome Biology* 24:56. https://doi.org/10.1186/s13059-023-02899-9
[87] Pak MA, Markhieva KA, Novikova MS, et al. (2023) Using AlphaFold to predict the impact of single mutations on protein stability and function. *PLOS ONE* 18:e0282689. https://doi.org/10.1371/journal.pone.0282689
[88] Terwilliger TC, Liebschner D, Croll TI, et al. (2024) AlphaFold predictions are valuable hypotheses and accelerate but do not replace experimental structure determination. *Nature Methods* 21:110-116. https://doi.org/10.1038/s41592-023-02087-4
[89] Chakravarty D, Porter LL (2022) AlphaFold2 fails to predict protein fold switching. *Protein Science* 31:e4353. https://doi.org/10.1002/pro.4353
[90] Wayment-Steele HK, Ojoawo A, Otten R, et al. (2024) Predicting multiple conformations via sequence clustering and AlphaFold2. *Nature* 625:832-839. https://doi.org/10.1038/s41586-023-06832-9
[91] Ruff KM, Pappu RV (2021) AlphaFold and Implications for Intrinsically Disordered Proteins. *Journal of Molecular Biology* 433:167208. https://doi.org/10.1016/j.jmb.2021.167208
[92] Zhou J, Theesfeld CL, Yao K, et al. (2018) Deep learning sequence-based ab initio prediction of variant effects on expression and disease risk. *Nature Genetics* 50:1171-1179. https://doi.org/10.1038/s41588-018-0160-6
[93] Y. C. Brandt D, Wei X, Deng Y, et al. (2022) Evaluation of methods for estimating coalescence times using ancestral recombination graphs. *Genetics* 221:iyac044. https://doi.org/10.1093/genetics/iyac044
[94] Terhorst J, Kamm JA, Song YS (2017) Robust and scalable inference of population history from hundreds of unphased whole genomes. *Nature Genetics* 49:303-309. https://doi.org/10.1038/ng.3748
[95] Deng Y, Song YS, Nielsen R (2021) The distribution of waiting distances in ancestral recombination graphs. *Theoretical Population Biology* 141:34-43. https://doi.org/10.1016/j.tpb.2021.06.003
[96] Mahmoudi A, Koskela J, Kelleher J, et al. (2022) Bayesian inference of ancestral recombination graphs. *PLOS Computational Biology* 18:e1009960. https://doi.org/10.1371/journal.pcbi.1009960
[97] Washburn JD, Mejia-Guerra MK, Ramstein G, et al. (2019) Evolutionarily informed deep learning methods for predicting relative transcript abundance from DNA sequence. *Proceedings of the National Academy of Sciences* 116:5542-5549. https://doi.org/10.1073/pnas.1814551116
[98] Zrimec J, Börlin CS, Buric F, et al. (2020) Deep learning suggests that gene expression is encoded in all parts of a co-evolving interacting gene regulatory structure. *Nature Communications* 11:6141. https://doi.org/10.1038/s41467-020-19921-4
[99] Zrimec J, Fu X, Muhammad AS, et al. (2022) Controlling gene expression with deep generative design of regulatory DNA. *Nature Communications* 13:5099. https://doi.org/10.1038/s41467-022-32818-8
[100] Peleke FF, Zumkeller SM, Gültas M, et al. (2024) Deep learning the cis-regulatory code for gene expression in selected model plants. *Nature Communications* 15:3488. https://doi.org/10.1038/s41467-024-47744-0
[101] Mejía-Guerra MK, Buckler ES (2019) A k-mer grammar analysis to uncover maize regulatory architecture. *BMC Plant Biology* 19:103. https://doi.org/10.1186/s12870-019-1693-2
[102] Montesinos-López OA, Montesinos-López A, Pérez-Rodríguez P, et al. (2021) A review of deep learning applications for genomic selection. *BMC Genomics* 22:19. https://doi.org/10.1186/s12864-020-07319-x
[103] Crossa J, Pérez-Rodríguez P, Cuevas J, et al. (2017) Genomic Selection in Plant Breeding: Methods, Models, and Perspectives. *Trends in Plant Science* 22:961-975. https://doi.org/10.1016/j.tplants.2017.08.011
[104] Azodi CB, Bolger E, McCarren A, et al. (2019) Benchmarking Parametric and Machine Learning Models for Genomic Prediction of Complex Traits. *G3 Genes|Genomes|Genetics* 9:3691-3702. https://doi.org/10.1534/g3.119.400498
[105] Grinberg NF, Orhobor OI, King RD (2020) An evaluation of machine-learning for predicting phenotype: studies in yeast, rice, and wheat. *Machine Learning* 109:251-277. https://doi.org/10.1007/s10994-019-05848-5
[106] Tong H, Nikoloski Z (2021) Machine learning approaches for crop improvement: Leveraging phenotypic and genotypic big data. *Journal of Plant Physiology* 257:153354. https://doi.org/10.1016/j.jplph.2020.153354
[107] The 1000 Genomes Project Consortium, Auton A, et al. (2015) A global reference for human genetic variation. *Nature* 526:68-74. https://doi.org/10.1038/nature15393
[108] Byrska-Bishop M, Evani US, Zhao X, et al. (2022) High-coverage whole-genome sequencing of the expanded 1000 Genomes Project cohort including 602 trios. *Cell* 185:3426-3440.e19. https://doi.org/10.1016/j.cell.2022.08.004
[109] Bergström A, McCarthy SA, Hui R, et al. (2020) Insights into human genetic variation and population history from 929 diverse genomes. *Science* 367:eaay5012. https://doi.org/10.1126/science.aay5012
[110] Mallick S, Li H, Lipson M, et al. (2016) The Simons Genome Diversity Project: 300 genomes from 142 diverse populations. *Nature* 538:201-206. https://doi.org/10.1038/nature18964
[111] Esposito D, Weile J, Shendure J, et al. (2019) MaveDB: an open-source platform to distribute and interpret data from multiplexed assays of variant effect. *Genome Biology* 20:223. https://doi.org/10.1186/s13059-019-1845-6
[112] The ENCODE Project Consortium (2012) An integrated encyclopedia of DNA elements in the human genome. *Nature* 489:57-74. https://doi.org/10.1038/nature11247
[113] Roadmap Epigenomics Consortium, Kundaje A, Meuleman W, et al. (2015) Integrative analysis of 111 reference human epigenomes. *Nature* 518:317-330. https://doi.org/10.1038/nature14248
[114] Kelleher J, Etheridge AM, McVean G (2016) Efficient Coalescent Simulation and Genealogical Analysis for Large Sample Sizes. *PLOS Computational Biology* 12:e1004842. https://doi.org/10.1371/journal.pcbi.1004842
[115] Baumdicker F, Bisschop G, Goldstein D, et al. (2022) Efficient ancestry and mutation simulation with msprime 1.0. *Genetics* 220:iyab229. https://doi.org/10.1093/genetics/iyab229
[116] Adrion JR, Cole CB, Dukler N, et al. (2020) A community-maintained standard library of population genetic models. *eLife* 9:e54967. https://doi.org/10.7554/elife.54967
[117] Haller BC, Messer PW (2019) SLiM 3: Forward Genetic Simulations Beyond the Wright–Fisher Model. *Molecular Biology and Evolution* 36:632-637. https://doi.org/10.1093/molbev/msy228
[118] Kelley DR, Reshef YA, Bileschi M, et al. (2018) Sequential regulatory activity prediction across chromosomes with convolutional neural networks. *Genome Research* 28:739-750. https://doi.org/10.1101/gr.227819.117
[119] Avsec Ž, Weilert M, Shrikumar A, et al. (2021) Base-resolution models of transcription-factor binding reveal soft motif syntax. *Nature Genetics* 53:354-366. https://doi.org/10.1038/s41588-021-00782-6
[120] de Almeida BP, Reiter F, Pagani M, et al. (2022) DeepSTARR predicts enhancer activity from DNA sequence and enables the de novo design of synthetic enhancers. *Nature Genetics* 54:613-624. https://doi.org/10.1038/s41588-022-01048-5
[121] Vaishnav ED, de Boer CG, Molinet J, et al. (2022) The evolution, evolvability and engineering of gene regulatory DNA. *Nature* 603:455-463. https://doi.org/10.1038/s41586-022-04506-6
[122] de Boer CG, Vaishnav ED, Sadeh R, et al. (2020) Deciphering eukaryotic gene-regulatory logic with 100 million random promoters. *Nature Biotechnology* 38:56-65. https://doi.org/10.1038/s41587-019-0315-8
[123] Jaganathan K, Kyriazopoulou Panagiotopoulou S, McRae JF, et al. (2019) Predicting Splicing from Primary Sequence with Deep Learning. *Cell* 176:535-548.e24. https://doi.org/10.1016/j.cell.2018.12.015
[124] Agarwal V, Shendure J (2020) Predicting mRNA Abundance Directly from Genomic Sequence Using Deep Convolutional Neural Networks. *Cell Reports* 31:107663. https://doi.org/10.1016/j.celrep.2020.107663
[125] Chen KM, Wong AK, Troyanskaya OG, et al. (2022) A sequence-based global map of regulatory activity for deciphering human genetics. *Nature Genetics* 54:940-949. https://doi.org/10.1038/s41588-022-01102-2
[126] Linder J, Srivastava D, Yuan H, et al. (2025) Predicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation. *Nature Genetics* 57:949-961. https://doi.org/10.1038/s41588-024-02053-6
[127] Dalla-Torre H, Gonzalez L, Mendoza-Revilla J, et al. (2025) Nucleotide Transformer: building and evaluating robust foundation models for human genomics. *Nature Methods* 22:287-297. https://doi.org/10.1038/s41592-024-02523-z
[128] Benegas G, Batra SS, Song YS (2023) DNA language models are powerful predictors of genome-wide variant effects. *Proceedings of the National Academy of Sciences* 120:e2311219120. https://doi.org/10.1073/pnas.2311219120
[129] Nguyen E, Poli M, Durrant MG, et al. (2024) Sequence modeling and design from molecular to genome scale with Evo. *Science* 386:eado9336. https://doi.org/10.1126/science.ado9336
[130] Ji Y, Zhou Z, Liu H, et al. (2021) DNABERT: pre-trained Bidirectional Encoder Representations from Transformers model for DNA-language in genome. *Bioinformatics* 37:2112-2120. https://doi.org/10.1093/bioinformatics/btab083
[131] Gosai SJ, Castro RI, Fuentes N, et al. (2024) Machine-guided design of cell-type-targeting cis-regulatory elements. *Nature* 634:1211-1220. https://doi.org/10.1038/s41586-024-08070-z
[132] Koo PK, Ploenzke M (2021) Improving representations of genomic sequence motifs in convolutional networks with exponential activations. *Nature Machine Intelligence* 3:258-266. https://doi.org/10.1038/s42256-020-00291-x
[133] Benegas G, Ye C, Albors C, et al. (2025) Genomic language models: opportunities and challenges. *Trends in Genetics* 41:286-302. https://doi.org/10.1016/j.tig.2024.11.013
[134] Halkett F, Simon J, Balloux F (2005) Tackling the population genetics of clonal and partially clonal organisms. *Trends in Ecology & Evolution* 20:194-201. https://doi.org/10.1016/j.tree.2005.01.001
[135] Stoeckel S, Porro B, Arnaud‐Haond S (2021) The discernible and hidden effects of clonality on the genotypic and genetic states of populations: Improving our estimation of clonal rates. *Molecular Ecology Resources* 21:1068-1084. https://doi.org/10.1111/1755-0998.13316
[136] Meirmans PG, Liu S, van Tienderen PH (2018) The Analysis of Polyploid Genetic Data. *Journal of Heredity* 109:283-296. https://doi.org/10.1093/jhered/esy006
[137] Gerard D, Ferrão LFV, Garcia AAF, et al. (2018) Genotyping Polyploids from Messy Sequencing Data. *Genetics* 210:789-807. https://doi.org/10.1534/genetics.118.301468
[138] Blischak PD, Kubatko LS, Wolfe AD (2018) SNP genotyping and parameter estimation in polyploids using low-coverage sequencing data. *Bioinformatics* 34:407-415. https://doi.org/10.1093/bioinformatics/btx587
[139] Arnold B, Bomblies K, Wakeley J (2012) Extending Coalescent Theory to Autotetraploids. *Genetics* 192:195-204. https://doi.org/10.1534/genetics.112.140582
[140] Dufresne F, Stift M, Vergilino R, et al. (2014) Recent progress and challenges in population genetics of polyploid organisms: an overview of current state‐of‐the‐art molecular and statistical tools. *Molecular Ecology* 23:40-69. https://doi.org/10.1111/mec.12581
[141] Kyriakidou M, Tai HH, Anglin NL, et al. (2018) Current Strategies of Polyploid Plant Genome Sequence Assembly. *Frontiers in Plant Science* 9:1660. https://doi.org/10.3389/fpls.2018.01660
