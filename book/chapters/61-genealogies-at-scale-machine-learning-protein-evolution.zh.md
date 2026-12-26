# 第 61 章 大规模谱系、机器学习与蛋白进化

**地位：A 部分验证（全基因组谱系已为数千个现代人类基因组推断出来 [1, 33, 56]，并扩展至古代人类基因组 [2, 58]，但模拟研究报道了有偏的溯祖时间 [93] 和等待距离 [95]，低覆盖度古基因组无法直接构建入谱系 [58]，且此处的实证展示均在人类中进行 [1, 2, 33, 56, 58]）；B 部分验证（监督学习在模拟中对选择或重组的推断达到或超过竞争方法 [18, 39, 41, 45]，并能准确分类模拟的适应性渐渗 [42]，但模拟误设会降低推断性能 [40, 81]，且实证研究大多重复了先前的发现 [46]）；C 有争议（深度模型能够预测基因表达 [7, 122] 和局部调控语法 [119, 120]，但人类基准测试表明其对个体间表达变异的解释力差 [84, 85]，在变异效应方向上频繁出错 [84, 85]，且未能捕捉远端增强子的因果效应 [86]）。**

## 61.1 内容与历史

### 61.1.1 理论的陈述

重组会打断染色体上的连锁关系（见第 7 章）。因此，采样的基因组由祖先重组图（ARG）连接，而非单一的进化树。ARG 是一组相互交织的局部谱系树，其拓扑结构沿染色体不断变化（见第 5 章） [3, 4]。紧凑的树序列算法已能跨数千个现代人类基因组推断这种全基因组历史 [1]，并将现代样本与古基因组统一起来 [2]。其次，监督机器学习利用带标签的模拟样本训练模型，直接从基因组变异中推断进化模式，替代了手工设计的汇总统计量 [5]。第三，深度神经网络能从氨基酸序列预测原子精度的三维蛋白结构 [6]，也能从长程 DNA 序列上下文预测基因表达及增强子–启动子互作 [7]。

### 61.1.2 历史与关键论文

谱系推断的理论根基形成于 20 世纪 80 年代。1981 年出现了基于 DNA 序列的最大似然树估计 [28]，1982 年建立了溯祖理论 [8]，1983 年提出了含基因内重组的中性无限位点等位基因模型 [9]（见第 5 章）。1996 年，计算密集型的马尔可夫链模拟实现了带重组的祖先推断 [10]；1999 年，重组被表述为沿序列移动的空间点过程 [11]。随后出现了便于计算的近似方法：2003 年用于估计重组率的多位点单倍型连锁不平衡模型 [12]，以及 2005 年的序贯马尔可夫溯祖模型，后者禁止缺乏重叠祖先遗传物质的谱系之间发生溯祖 [13]。这一框架支撑了 2011 年从单个二倍体基因组 [25] 和 2014 年从多个基因组 [26] 推断人类群体大小，也支撑了 2014 年通过穿线法对数十个哺乳动物基因组进行全基因组 ARG 采样（ARGweaver） [14]。

群体遗传学中的统计与机器学习方法沿着另一条脉络发展。DNA 多态性中性检验始于 1989 年 [29]。2002 年，近似贝叶斯计算（ABC）利用模拟汇总统计量绕过了显式似然函数 [15]，其实际应用于 2010 年得到系统综述 [24]。机器学习随后进入选择扫描领域：2010 年的方法结合了频率谱与连锁不平衡统计量 [16]，2011 年引入了提升方法 [17]。到 2016 年，研究者提出了监督式硬选择性清除与软选择性清除分类器（S/HIC） [18]，以及针对选择和群体历史的深度学习联合推断 [19]。

在蛋白与调控 DNA 领域，早期工作可追溯至 1968 年的分子进化速率研究 [30] 和 1973 年关于蛋白链折叠原则的研究 [31]，两者均早于 2001 年的最大似然氨基酸替换模型 [32]。2011 年，直接耦合分析和最大熵分析从同源序列比对中推断出残基接触 [21] 和三维折叠 [20]。此后，深度学习在 2015 年（DeepSEA） [22] 和 2016 年（Basset） [27] 预测了非编码染色质效应，在 2020 年预测了残基间距离 [23]，并于 2021 年借助 AlphaFold 实现了原子精度的结构预测 [6]。

## 61.2 预测

### 61.2.1 祖先重组图作为完整谱系

重组沿染色体打破连锁，相邻核苷酸可能走过不同的遗传路径。因此，没有任何单一的树能完整描述一组发生重组的基因组样本（见第 7 章） [4, 36]。祖先重组图（ARG）记录了这些交织的局部谱系，编码了群体大小历史、迁移、混合、重组、突变与选择的信息 [3, 4]。把相关的局部树表示为简洁树序列，可以同时压缩谱系和序列变异 [1, 34]。在无限位点模型下，一种普遍的对偶关系将基于 DNA 序列计算的位点汇总统计量，与基于底层树计算的分支统计量联系起来 [34]。借助大型测序数据集对变异做非参数定年，还能直接量化不同时间深度上的共同祖先关系 [35]。即便如此，遗传重建也只涵盖了人类祖先历史的一部分 [37]。

![图 61.1](../figures/ch61/fig61_1_tree_sequence_arg.png)

**图 61.1. 沿染色体编码祖先重组图的简洁树序列。** 子图（a）展示了由重组点分隔的连续基因组区间上采样基因组的局部谱系树，显示共享分支如何在相邻树之间延续。子图（b）描绘了连接 DNA 多态性位点汇总统计量与树形分支统计量的无限位点对偶关系。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig61_1_tree_sequence_arg.py`](../scripts/fig61_1_tree_sequence_arg.py) 生成。
数据来源： [1, 4, 34, 36, 107]。

### 61.2.2 群体遗传学中的监督学习

显式似然函数在复杂进化情景下往往难以求解。监督机器学习转而在模拟生成的带标签样本上训练模型，学习从基因组输入到进化类别或参数的非线性映射 [5, 19, 46]。深度神经网络既可以处理相关的汇总统计量 [19]，也可以通过卷积神经网络（CNNs）直接把比对后的基因型当作类图像数组来读取 [39, 40, 42]。循环神经网络则沿染色体顺序对基因型列建模 [41]，或直接分析从推断 ARG 中提取的特征 [45]。这些方法试图拆解容易混淆单一统计量的进化过程：将全局群体历史与局部选择分开 [19]，在定相 [18] 或未定相 [38] 基因组中区分硬选择性清除与软选择性清除（见第 9 章），绘制重组格局 [41]，以及检测适应性渐渗或古老渐渗（见第 12 章） [42, 43]。

![图 61.2](../figures/ch61/fig61_2_supervised_ml_workflow.png)

**图 61.2. 群体遗传学中监督机器学习的工作流程。** 子图（a）展示了在已知群体历史、选择、重组或渐渗参数下，溯祖模拟或前向模拟生成带标签的基因型比对或推断的 ARG 特征。子图（b）呈现了神经网络训练、针对模拟误设的领域自适应以及向实证群体基因组的应用。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig61_2_supervised_ml_workflow.py`](../scripts/fig61_2_supervised_ml_workflow.py) 生成。
数据来源： [5, 39, 41, 42, 81, 115, 116]。 [需补引: 用于实证验证子图的公开数据集]。

### 61.2.3 结构预测揭示进化约束

三维结构限制了同源蛋白在序列空间中的分化，在多序列比对中留下保守性和残基共进化的统计信号 [20, 21, 32]（见第 41 章）。将直接残基耦合与间接相关性分开，就能恢复天然空间接触 [20, 21]。用宏基因组序列扩充比对后，研究者为 614 个蛋白家族建出了高质量结构模型，其中包含约 140 种新发现的折叠 [51]。

同样的进化信号也可用于预测突变效应。EVmutation 捕捉成对依赖关系 [47]，DeepSequence 和 EVE 则在无监督深度生成模型中捕捉高阶非线性依赖 [48, 49]，无需临床训练标签就能仅凭序列进化预测突变效应与致病性 [49]。融入物理与生物学结构知识的深度网络可预测残基间距离 [23] 和原子精度折叠 [6]。AlphaMissense 将 AlphaFold 与人类及灵长类等位基因频率结合，将全部人类错义替换中的 89% 归类为可能良性或可能致病 [53]。扩展至 2.5 亿条序列 [50] 或 150 亿参数 [52] 的无监督蛋白语言模型，能直接从一级序列提取结构与功能信息；基于进化的统计模型 [54] 和语言模型（ProGen） [55] 则已设计出具有功能的人工酶。

## 61.3 支持证据

### 61.3.1 数千基因组的树序列

树序列推断在样本规模上实现了跨越。一种新算法能处理的序列数量，比此前局限于一百个样本的方法高出四个数量级 [1]。Relate 扩展到了 1000 Genomes 的 26 个群体、超过 10,000 条序列 [33]。非参数方法跨多个数据集推断出人类现代与古代样本的统一谱系，并用古样本约束和定年亲缘关系 [2]。相关谱系方法还支持对超过 4500 万个人类 SNPs 定年 [35]、选择推断 [60, 61]、人族混合图谱绘制 [62] 以及谱系亲缘关系矩阵构建 [63]。

### 61.3.2 选择与渐渗的机器学习检测

在多项模拟群体遗传学任务中，监督机器学习的表现达到或超过了传统统计工具 [5, 39]。在贴近人类的群体历史设定下，即使存在群体历史误设，S/HIC 仍能区分硬选择性清除、软选择性清除、连锁区域与中性区域，并检出了人类 18 号染色体上的选择性清除（见第 9 章） [18]。diploS/HIC 进一步将这种分类推广到未定相基因型 [38]。在渐渗检测方面（见第 12 章），CNNs 即使面对未定相基因组，对适应性渐渗的模拟准确率也达到 95% [42]。其他神经网络工具还被用于推断扩散 [64]、群体结构 [65]、结合 ABC 推断牛的群体历史 [67]，以及估计带迁移隔离模型的参数 [68]。

### 61.3.3 大规模蛋白结构预测

在 CASP14 盲评中，AlphaFold 在大多数靶标上达到了接近实验测定的原子精度，大幅领先其他方法 [6, 73, 74]。RoseTTAFold 采用三轨神经网络接近了这一精度，并对蛋白复合物进行了建模 [69]。AlphaFold 3 引入基于扩散的架构，能够联合预测蛋白、核酸、小分子、离子和修饰残基的复合物 [75]。

在蛋白质组尺度上，预测结构的覆盖度迅速扩张。AlphaFold 2 覆盖了 98.5% 的人类蛋白，以较高置信度预测了 58% 的残基（其中 36% 为极高置信度），而实验覆盖比例为 17% [71]。一项独立研究报道，人类蛋白质组的结构覆盖率从 48% 的基线升至 76%，暗蛋白质组比例从 26% 降至 10% [79]。AlphaFold DB 从最初涵盖 21 种模式生物的超过 360,000 个模型 [70]，扩展至超过 2.14 亿个预测结构 [78]；150 亿参数的语言模型则生成了包含超过 6.17 亿个结构的 ESM Metagenomic Atlas，其中超过 2.25 亿个具有高置信度 [52]。借助加速预测工具 ColabFold [76] 和结构搜索工具 Foldseek [77]，研究者将 AlphaFold DB 聚类为 230 万个非单成员聚类，其中 31% 未获注释，并发现了人类免疫相关蛋白推测的原核生物远缘同源物 [78]。

![图 61.3](../figures/ch61/fig61_3_protein_structure_scale.png)

**图 61.3. 从人类蛋白质组到已知蛋白宇宙的大规模蛋白结构预测。** 子图（a）依据本章所引数值汇总人类蛋白质组结构覆盖情况：AlphaFold 2 覆盖了 98.5% 的人类蛋白，并以较高置信度预测了 58% 的残基（其中 36% 具有极高置信度），相比之下实验覆盖比例为 17% [71]；一项独立评估报道总结构覆盖率从 48% 基线上升至 76%，暗蛋白质组比例从 26% 下降至 10% [79]。子图（b）展示预测结构数据库规模的对数尺度扩展：从最初涵盖 21 种模式生物超过 360,000 个模型的 AlphaFold DB [70]，扩展至超过 2.14 亿个预测结构（经 Foldseek 聚类为 230 万个非单成员聚类，其中 31% 未获注释） [76, 77, 78]，以及包含超过 6.17 亿个结构（超过 2.25 亿个高置信度结构）的 ESM Metagenomic Atlas [52]，并标注从 CASP14 单蛋白模型（AlphaFold） [6, 73, 74] 到蛋白复合物（RoseTTAFold） [69] 再到联合生物分子复合物（AlphaFold 3） [75] 的架构演进。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig61_3_protein_structure_scale.py`](../scripts/fig61_3_protein_structure_scale.py) 生成。
数据来源： [6, 52, 69, 70, 71, 73, 74, 75, 76, 77, 78, 79]；[需补引: 此子图的公开数据集]。

## 61.4 反面证据与难点

### 61.4.1 学习模型是黑箱且依赖模拟

深度神经网络在基因组学中预测能力很强 [5, 82, 83]，但内部决策依据往往难以看清 [82]。针对高风险机器学习的评析指出，对不透明模型做事后解释可能延续错误，因而主张改用本身可解释的模型 [80]。可解释人工智能方法试图从基因组深度学习中提取生物学机制，但每种方法都附带特定假设与局限 [82]。在群体遗传学中，真实的实证进化过程极少为人所知，监督分类器只能依赖模拟训练数据 [46, 68]。一旦训练模拟偏离真实群体，即出现模拟误设，预测就会失效或产生偏差。ImaGene 的选择量化结果已暴露这一问题 [40]，基于模拟训练的网络中也普遍存在类似风险 [81]。2023 年的一篇综述统计指出，深度学习在群体遗传学中的实证应用大多只是重复了模式生物里的已有发现，可解释性和训练数据不确定性仍是绕不开的难题 [46]。

### 61.4.2 预测不等于机制

高预测精度并不自动意味着模型学到了因果机制。ExPecto 等序列模型能根据参考 DNA 准确预测跨位点的转录水平 [92]，但两项基于配对个人基因组与转录组的评估（其中包括 839 名 ROSMAP 个体 [84]）发现，这些模型对个体间表达变异的解释力有限，还经常判错顺式调控变异的效应方向 [84, 85]。将序列模型与两项观察性研究和五项扰动实验对比后发现，Enformer 大体捕捉到了人类启动子的因果决定因素，却未能捕捉中长距离上远端增强子的因果效应，原因很可能是类别不平衡随距离拉大而加剧 [86]。

蛋白结构预测同样存在边界。与晶体学图谱的直接比较显示，哪怕是极高置信度的 AlphaFold 模型，也可能在全局结构域取向、局部主链或侧链构象上偏离实验结果，且会遗漏配体和共价修饰，因此只能作为假设，不能替代实验测定 [88]。AlphaFold 的 pLDDT 指标与实测单突变稳定性变化（ΔΔG）或 GFP 荧光之间相关性极弱甚至无相关 [87]。此外，虽然 AlphaFold2 对 74% 的折叠转换残基给出了中等到高置信度，但在 98 种折叠转换蛋白中，有 94% 只捕捉到了单一构象 [89]。序列聚类（AF-Cluster）虽能采样替代构象 [90]，但低置信度区域仍大面积重合于占人类蛋白质组 >30% 的固有无序区 [91]。

### 61.4.3 谱系推断中的近似

样本量增大后，完整带重组溯祖模型下的精确似然推断在计算上不可行 [13, 14]。在中性溯祖模拟下对 ARGweaver、Relate 和 tsinfer+tsdate 所做的基准测试，清楚暴露了精度与可扩展性之间的权衡：ARGweaver 给出的位点特异性成对溯祖时间最准，后验分布比 Relate 更贴近预期，而 Relate 通常又比 tsinfer+tsdate 准确 [93]。序贯马尔可夫溯祖模型下的解析推导进一步表明，部分树序列估计器会产生严重有偏的树变化间等待距离分布；现有所有 ARG 方法也都存在漏计问题，若不校正，就会扭曲重组率估计 [95]。在完整带重组溯祖模型下做概率贝叶斯推断（ARGinfer），能为拓扑结构、分支长度和重组时间给出校准良好的后验分布，但目前仍局限于跨越数百千碱基的数十条序列 [96]。

## 61.5 地位与理由

### 61.5.1 地位标签及其理由

陈述 A 评为**部分验证**。多个独立算法已能为数千至数十万个现代人类基因组直接推断全基因组谱系 [1, 33, 56]，并扩展到古代人类基因组 [2, 58]。它尚未达到已验证，原因有三：模拟基准测试显示 ARGweaver、Relate 和 tsinfer+tsdate 的推断溯祖时间存在系统偏差 [93]，等待距离有偏且存在漏计 [95]；低覆盖度古基因组无法直接置入谱系 [58]；现有实证检验全部局限于人类 [1, 2, 33, 56, 58]。

陈述 B 评为**部分验证**。在模拟条件下，监督分类器对选择 [18, 39, 45] 和重组 [41] 的推断达到或超过竞争统计方法，对模拟适应性渐渗的分类准确率达 95% [42]。但模拟误设会拉低其性能 [40, 81]，黑箱结构阻碍核查 [80]，且实证应用大多只是重复模式生物中的已知结论 [46]。

陈述 C 评为**有争议**。深度序列模型能预测基因表达 [7, 122]、经实验验证的基序语法 [119, 120] 及人类启动子决定因素 [86]。然而，个人转录组基准测试暴露出它们对个体间变异的解释力薄弱，频繁判错变异方向 [84, 85]，也未能捕捉远端增强子的因果效应 [86]。蛋白结构预测未单独评级：AlphaFold 在许多单蛋白上达到了实验精度 [6, 72]，但输出仍是假设，在精细结构与未建模互作方面仍需实验检验 [88]。

### 61.5.2 什么结果会改变判断

现有谱系估计器在模拟中存在系统性的溯祖时间偏差 [93] 和等待距离偏差 [95]。如果在非人类物种中能跨近期与深层溯祖时间实现校准、无偏的推断，并直接纳入较低覆盖度的古基因组，陈述 A 可能转向已验证；反之，若近似偏差被证明会使生物样本库尺度的进化推断失效，它就会转向有争议。

监督群体遗传学模型依然对模拟误设敏感 [81]。若领域自适应或抗误设分类器能在汇总统计量失效的非模式生物实证数据中，持续检出经独立验证的进化信号，陈述 B 将转向已验证。

调控深度模型目前的短板集中在个体间变异方向 [84, 85] 和远端增强子因果效应 [86]。若借助更大规模扰动数据训练的模型能同时攻克这两点，陈述 C 会转向已验证；若在分布外个人变异上持续失灵，则会滑向被否定。对构象系综和配体结合复合物的实验验证，也将划清预测蛋白结构无需直接测定即可使用的边界。

## 61.6 植物、作物与葡萄

### 61.6.1 作物基因组学中的机器学习

基因家族内部共享祖先关系，朴素数据划分很容易引入假阳性。采用基因家族引导划分与直系同源基因对比后，进化导向的深度学习预测了相对 mRNA 丰度，auROC 达到 0.75 至 0.94 [97]。在从细菌到人类的七种模式生物中，基于超过 20,000 个 mRNA 数据集的深度学习利用共进化的编码与非编码调控结构，解释了高达 82% 的转录本水平变异 [98]；生成对抗网络（ExpressionGAN）设计的合成序列中，57% 的高表达构建体在体内超过了天然对照 [99]。在 *Arabidopsis thaliana*、*Solanum lycopersicum*、*Sorghum bicolor* 和 *Zea mays* 中，可解释深度模型以超过 80% 的准确率从侧翼区域预测了表达谱，实现了跨物种泛化，在十四个番茄基因组中将变异与表达关联起来，并区分了 *S. lycopersicum* 与耐旱的 *Solanum pennellii* [100]。在玉米中，k-mer 语言模型区分调控区与非调控区的平均准确率超过 90% [101]。

在作物育种中，深度学习并未全面压倒传统模型。基因组选择加快了育种周期并在玉米中带来切实增益 [103]，但跨环境迁移和中间组学表型整合仍是主要障碍 [106]。对六种植物、18 个性状的基准测试表明，没有单一算法通吃全局：线性模型与非线性模型在相近数量的性状上胜出，未经特征选择和调参的人工神经网络在所有性状上均未居首，而集成预测表现最为稳健 [104]。在水稻和小麦中，支持向量机和基因组 BLUP 表现最佳，其中基因组 BLUP 擅长处理群体结构，随机森林则对噪声和缺失数据最稳健 [105]。一篇元综述同样发现，在缺乏足够大数据集的情况下，深度学习相比传统基因组预测模型并无明显的总体优势 [102]。现有文献中缺乏葡萄中可比的机器学习或全基因组谱系分析 [需补引: 葡萄中的机器学习基因组预测或全基因组谱系研究]。

## 61.7 用公开数据检验

### 61.7.1 数据

公开人类基因组资源为谱系和群体遗传基准提供了基础。第三期 1000 Genomes Project 包含来自 26 个群体的 2504 名个体，涵盖超过 8800 万个定相变异 [107]；其扩展的 30× 高覆盖度 Illumina 发布版包含 3202 个样本和 602 个完整三联体家系 [108]。更广的全球多样性由 Simons Genome Diversity Project（142 个群体、300 个基因组） [110] 和 Human Genome Diversity Project 的 929 个基因组 [109] 提供。

调控与蛋白模型也有对应的公开基准数据。ENCODE 绘制了全人类基因组的转录、转录因子结合、染色质结构和组蛋白修饰图谱 [112]；Roadmap Epigenomics Consortium 提供了 111 个人类参考表观基因组，覆盖组蛋白标记、DNA 可及性、甲基化和 RNA 表达 [113]。变异效应评估可借助 MaveDB，该开放数据库收录了深度突变扫描和大规模平行报告基因检测等多重检测数据 [111]。蛋白结构分析则可直接使用 AlphaFold DB，其初始版本即包含 21 种模式生物蛋白质组的超过 360,000 个预测结构 [70]。

### 61.7.2 工具

用于生成训练数据和基准测试的开放模拟器包括 msprime 1.0 [114, 115]、SLiM 3 [117] 和 stdpopsim [116]。谱系与群体历史推断工具包括可扩展的全基因组树序列推断 [1]、现代–古代统一谱系的非参数推断 [2]、Relate [33]、适用于多个定相基因组的 MSMC [26]，以及适用于数百至数千个未定相基因组的 SMC++ [94]。

### 61.7.3 分析

检验谱系推断通常从已知真实位点特异性溯祖时间与拓扑的中性溯祖模拟开始。研究者将推断的成对时间与真实值对比，并核查采样后验分布是否与预期一致 [93]。在模拟或推断出的树序列上，位点–分支对偶框架可直接计算基于序列和基于树的汇总统计量，通过比较观测位点统计量与分支预期来寻找生物学信号 [34]，还可结合非参数变异年龄估计 [35]。

检验监督群体遗传学分类器时，网络在模拟基因型矩阵或 ARG 特征上训练，随后在匹配和误设的群体历史下测试，并在实证应用前结合梯度反转层等领域自适应方法评估稳健性 [42, 81]。序列到功能模型和蛋白变异预测器则将其输出的染色质、表达或致病性评分，与表达数量性状位点、大规模平行报告基因检测、深度突变扫描和临床变异数据集逐一比对 [7, 22, 47, 49, 53, 118]。

### 61.7.4 什么结果会推翻这一框架

不同子领域都有明确的失效判据。在谱系重建中，系统性高估较小的溯祖时间、低估较大的溯祖时间以及后验分布未校准，都会扭曲下游进化估计 [93]。在监督群体遗传学中，模拟训练分布偏离实证群体会引发模拟误设和不可靠预测 [81]，而黑箱架构妨碍排查虚假捷径 [80]。在调控深度学习中，跨基因参考序列的高准确率掩盖了三个硬伤：个体间表达变异预测差、顺式调控变异方向判错、远端增强子因果推断失效 [84, 85, 86]。在结构生物学中，凡是结构域取向、局部构象或未建模配体偏离晶体学图谱之处，把预测坐标当成实验真相就会出错 [88]。

## 61.8 近年新发现（2015–2026）

### 61.8.1 现代与古基因组的统一谱系

一种通用形式化框架通过特定基因组及其遗传继承区间定义祖先重组图（ARG），把经典的基于事件的描述与近期软件的输出统一起来 [36]。2022 年，非参数方法跨多个数据集推断出现代与古代人类的统一谱系。该方法处理了缺失和错误数据，借助古样本约束和定年祖先关系，识别出古代个体的后代，并估计出与人类历史重大事件相吻合的祖先地理位置 [2]。

低覆盖度古基因组无法直接建树。为此，Colate（2021 年）在无需定相和基因型填充的前提下，推断低覆盖度基因组间的溯祖速率，并与面向深度测序古基因组的 Relate 扩展配合使用 [58]。应用于 278 个现代样本和 430 个古代样本（平均覆盖度 >0.5×）后，该方法追踪了早期农夫与欧洲狩猎采集者间的动态群体结构和定向基因流 [58]。考虑群体历史的贝叶斯 ARG 推断（ARGweaver-D，2020 年）则绘制了更深层的人族混合图谱：尼安德特人基因组约 3% 源自 200,000–300,000 年前的古代人类基因流，丹尼索瓦人基因组约 1% 来自一支未测序的分化人族，其中约 15%（至少约 4 Mb）随后渐渗入现代人类 [62]。

谱系方法也已延伸至复杂性状（见第 30 章）。ASMC（2018 年）分析 113,851 个英国 UK Biobank 样本和 498 个荷兰基因组，在强背景选择区域检出近期选择信号和富集的疾病遗传力 [57]。ARG-Needle（2023 年）为 337,464 名 UK Biobank 个体构建谱系，检出 134 个罕见和极罕见关联（频率 0.0007–0.1%），而基于约 65,000 条单倍型的基因型填充仅检出 64 个 [56]。针对 56 个人类多基因性状和 137 对相关性状的全似然谱系检验（2021 年）发现了广泛的相关响应（2.6 倍富集），将教育程度和发色上的选择信号主要归因于相关响应 [61]。作为遗传重建的补充，一项研究将 400 万条教区记录与 2276 份法国基因型和 20,451 份法裔加拿大基因型结合，把亲缘关系与魁北克河网联系起来，并生成了包含 1,426,749 名个体的模拟数据集 [59]。

### 61.8.2 群体遗传学的监督机器学习

2018 年以来，监督机器学习和深度神经网络成为计算群体遗传学的主流推断工具 [5, 39, 46]。将序列比对格式化为图像后直接输入卷积神经网络（CNNs），在群体历史、基因流、重组和适应等任务上常能达到或超过专家推导的统计方法，甚至涵盖缺乏成熟理论处理的场景 [39]。跳出图像矩阵后，ReLERNN（2020 年）用循环神经网络直接处理基因型比对列，从少量混池或个体样本中推断全基因组重组图谱，相比旧工具提高了精度并压低了偏差 [41]。2022 年，SIA 将长短期记忆循环网络与推断的 ARG 特征结合，在欧洲人类模拟中达到或超过了当时的机器学习和 ARG 方法 [45]。

神经网络还拓展了混合与空间群体遗传推断。深度学习 ABC（2019 年）支持亚洲和大洋洲群体中存在第三次古老渐渗 [43]。在四个西非群体中，位点频率谱分析显示 2% 至 19% 的血统来自幽灵古老人群，无参考方法（2020 年）进一步在基因组上定位了这些片段 [44]。disperseNN（2023 年）在无需个体空间坐标的情况下，估计了 12 个物种的每代平均扩散距离，结果大于标志重捕研究 [64]；popvae（2021 年）则用变分自编码器可视化了人类和 *Anopheles* 蚊的非线性群体结构 [65]。针对模拟误设，带梯度反转层的领域自适应神经网络（dadaSIA 和领域自适应 ReLERNN，2023 年）大幅削减了误设和 ARG 推断误差，改进了 1000 Genomes 的 CEU 群体选择估计 [81]。

### 61.8.3 序列到功能的深度模型

早期卷积网络奠定了序列到功能预测的范式。Basset（2016 年）学习了 164 种细胞类型的染色质可及性 [27]；2018 年的模型跨染色体预测了细胞类型特异性的表观遗传和转录图谱 [118]；ExPecto（2018 年）评估了超过 1.4 亿个人类启动子近端突变对组织特异性表达和疾病风险的影响 [92]。

此后，专用网络分别切入不同的调控层次。2019 年一种从 pre-mRNA 序列预测剪接连接点的深度网络，在 28 名自闭症或智力障碍患者中的 21 名里验证了隐匿剪接变异，并估计罕见遗传病中 9%–11% 的致病突变源于此机制 [123]。Xpresso（2020 年）仅凭启动子序列和稳定性特征，就分别解释了人类和小鼠稳态 mRNA 变异的 59% 和 71% [124]。Sei（2022 年）把跨越超过 1300 种细胞系和组织的 21,907 份染色质图谱归类为序列类别 [125]。Enformer（2021 年）将感受野拉长至 100 kb，直接从 DNA 序列改进了基因表达预测、天然与饱和诱变变异评分及增强子–启动子互作预测 [7]。Borzoi（2025 年）进一步预测细胞和组织特异性的 RNA-seq 覆盖度，联合评估转录、剪接和多聚腺苷酸化 [126]。在碱基分辨率上，BPNet（2021 年）揭示了经 CRISPR 点突变验证的定向转录因子协同作用和 Nanog 结合的螺旋周期性 [119]，而指数型第一层激活函数提升了 CNNs 的基序可解释性 [132]。

大规模实验检测与无监督预训练从两端推动了这一领域。DeepSTARR（2022 年）在 *Drosophila* S2 细胞中学到了基序侧翼和间距规则，在超过 40,000 个果蝇和人类增强子上完成验证，并设计出合成增强子 [120]。对超过 1 亿个随机酵母启动子的检测（2020 年）训练出可解释模型，预测了约 94% 的测试启动子表达和约 89% 的天然启动子表达 [122]，随后还用于绘制启动子适合度景观、边际收益递减上位性和调控可进化性（见第 41 章） [121]。2024 年，神经网络引导的优化设计出在体外和体内细胞类型特异性均优于天然人类序列的合成顺式调控元件 [131]。无监督 DNA 语言模型也扩展了迁移学习，包括 DNABERT（2021 年） [130]、在 *Arabidopsis thaliana* 和七个十字花目物种上训练且优于 phyloP 与 phastCons 的 GPN（2023 年） [128]、在数百万个原核生物和噬菌体基因组上训练用于零样本预测及 CRISPR-Cas 与转座子协同设计的 Evo（2024 年） [129]，以及覆盖 3202 个人类基因组和 850 个多样化基因组、参数达 25 亿的 Nucleotide Transformer（2025 年） [127]，但大型复杂基因组仍是难题 [133]。2023 年的基准测试则泼了一盆冷水：现有的人类模型对个人转录组中个体间表达变异的解释力差，频繁误判顺式调控变异方向 [84, 85]；Enformer 虽捕捉到启动子的因果决定因素，却未能捕捉中长距离上远端增强子的因果效应 [86]。

![图 61.4](../figures/ch61/fig61_4_sequence_to_function.png)

**图 61.4. 深度序列到功能预测与个人转录组评估。** 子图（a）展示了一段长 DNA 序列窗口（在 Enformer 中长达 100 kb）输入深度神经网络，以输出预测的基因表达、染色质可及性和增强子–启动子相互作用轨道。子图（b）对比了跨基因参考序列预测准确率与个体间变异效应方向及远端增强子扰动基准测试结果。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig61_4_sequence_to_function.py`](../scripts/fig61_4_sequence_to_function.py) 生成。
数据来源： [7, 84, 85, 86, 112, 113]。

![图 61.5](../figures/ch61/fig61_5_sequence_to_function_deep_model_concept.png)

**图 61.5. 序列到功能深度模型从 DNA 序列预测调控轨道与变异效应。** 子图 a：一段约 100–200 kb 的基因组 DNA 窗口，包含远端增强子（上游约 50 kb）和带转录起始位点的启动子，输入一个两阶段深度神经网络。卷积层提取局部转录因子结合基序和剪接信号，Transformer 自注意力层捕捉最远约 100 kb 的长程增强子–启动子互作 [7, 27, 118]。模型预测细胞类型特异的信号轨道，包括染色质可及性（ATAC-seq、DNase）、转录因子结合与组蛋白修饰（ChIP-seq）以及基因表达（RNA-seq、CAGE）[123, 124, 125, 126]。子图 b：计算变异效应评分时，比较参考等位基因的预测信号 f(Ref) 与单核苷酸替换后备选等位基因的预测信号 f(Alt)，两者之差 Δ predicted signal = f(Alt) − f(Ref) 用来估计该变异的效应 [7, 92]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[7, 27, 92, 118, 123, 124, 125, 126]。

## 61.9 常见错误

1. 将跨基因参考序列准确率等同于个人变异效应预测。能根据参考基因组准确预测跨基因表达的深度调控模型，在配对个人基因组–转录组队列中对个体间表达变异的解释力仍然有限，且经常判错顺式调控变异的效应方向 [84, 85]。
2. 假定大感受野就能捕捉远端增强子的因果关系。尽管 Enformer 整合了长达 100 kb 的序列上下文 [7]，扰动基准测试表明，序列模型只捕捉了启动子的因果决定因素，未能捕捉中长距离远端增强子的因果效应 [86]。
3. 把预测的蛋白结构当成实验或生物物理系综的替代品。高置信度 AlphaFold 模型在结构域取向和局部构象上仍可能偏离晶体学图谱，遗漏配体和共价修饰 [88]，在 94% 的测试折叠转换蛋白中漏掉了替代构象 [89]，且 pLDDT 指标与单突变稳定性变化相关性极弱或无相关 [87]。
4. 假定推断的谱系在所有溯祖时间上都无偏。中性溯祖基准测试表明，ARGweaver、Relate 和 tsinfer+tsdate 均倾向于高估较小的溯祖时间、低估较大的溯祖时间 [93]，等待距离分布也可能有偏，重组事件还会被漏计 [95]。
5. 未检验群体历史误设或进化数据泄漏就部署模拟训练分类器。训练模拟偏离实证群体时，监督群体遗传学模型会失效或给出有偏的选择估计 [40, 81]；不考虑基因家族亲缘关系直接划分植物基因，则会在表达预测中制造假阳性 [97]。

## 61.10 未解决的问题

### 61.10.1 深度模型是否学到了因果调控逻辑？

这一问题尚无定论。大型人类序列到表达模型是在相关性设定下训练的，只接触过跨基因的进化序列变异 [86]。Enformer 虽整合了 100 kb 上下文并改进了表达及增强子–启动子预测 [7]，但在配对个人基因组和转录组上的独立评估（包括 839 名 ROSMAP 个体 [84]）显示，它对个体间表达变异的解释力有限，变异效应方向频繁出错，根源在于基序语法学习不足 [84, 85]。反观酵母，对超过 1 亿个随机启动子的大规模检测产出了可解释模型，预测了约 94% 的测试启动子表达和约 89% 的天然启动子表达 [122]，并绘出了启动子适合度景观 [121]；神经网络也引导设计出经体外和体内验证的细胞类型特异性人类顺式调控元件 [131]。可解释人工智能 [82]、本身可解释的架构设计 [80] 以及改善基序恢复的指数型第一层激活函数 [132] 提供了互补思路。在更大规模的因果扰动数据和多样化个人转录组上训练并检验长程架构，同时引入本身可解释的基序约束，将有助于弄清深度模型在启动子之外究竟学到了多少因果调控逻辑。

### 61.10.2 能否为克隆和多倍体物种可靠推断祖先重组图？

ARG 推断正在改写实证进化基因组学 [3, 4]，但现有理论和软件几乎全为有性生殖二倍体设计 [135, 136, 138, 140]。在部分克隆生物中（见第 11 章），偶发有性重组会改变进化轨迹，但遗传指标仅在极高克隆率（c > 0.95）下才有明显响应，现实样本量往往把克隆率系统性低估一至两个数量级 [134, 135]。在多倍体中（见第 21 章），加倍的染色体、等位基因剂量不确定性、四体性、双减数、混合遗传模式以及直系与旁系同源基因的混淆，全面打破了二倍体假设，增大数据量甚至可能放大偏差 [136, 138, 140]。

现有进展只分别切中了局部环节。无重组的同源四倍体溯祖理论将祖先过程近似为按有效群体大小 4N 缩放的 Kingman 溯祖过程，其中双减数的作用类似部分自交 [139]。经验贝叶斯和基因型似然方法，如 updog（应用于六倍体甘薯 *Ipomoea batatas*） [137] 和 EBG [138]，改进了等位基因偏倚、优先配对和低覆盖度下的多倍体基因分型。长读长定相推进了多倍体植物基因组组装 [141]，监督学习也改进了部分克隆性 [135] 和网状杂交 [66] 的估计。将这些定相多倍体组装和剂量感知似然函数，与纳入多体遗传、双减数和部分克隆性的带重组溯祖模拟器结合起来，或许才能回答克隆和多倍体谱系中能否可靠推断 ARG。

### 61.10.3 在模拟数据上训练的模型应如何验证？

实证进化历史极少直接可知，群体遗传学中的监督机器学习和深度学习只能依赖模拟训练数据 [5, 39, 46]。尽管 msprime 1.0 [115]、SLiM 3 等非 Wright–Fisher 空间前向模拟器 [117] 以及 stdpopsim 等社区模型目录 [116] 让训练与基准测试日益精细，但训练分布一旦偏离实证数据，模拟误设就会导致模型失效 [81]。当前研究在留出和误设模拟情景下检验稳健性 [42, 67]，把神经网络与近似贝叶斯计算结合 [67]，并引入带梯度反转层的领域自适应网络（如 dadaSIA 和领域自适应 ReLERNN），在补偿 ARG 推断误差的同时对齐模拟与实证特征分布 [81]。把跨模拟器的分布外压力测试、以独立考古或系谱和实验证据为锚点的实证对照，以及领域自适应与可解释诊断结合起来，将决定我们能否可靠评估模拟训练模型向自然群体的泛化能力。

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
