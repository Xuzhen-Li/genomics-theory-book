# 第 35 章 基因调控理论：操纵子、中心法则与调控网络

**地位：A 已验证。Escherichia coli 中 lac 操纵子的阻遏物–操纵基因控制已经突变体与报告基因实验证实，真核生物的序列特异性转录因子结合亦有直接证据支持（现代证据 [17, 18, 19, 46, 47, 49]）。B 部分验证。酵母、Escherichia coli 与哺乳动物细胞中的翻译及 mRNA–蛋白质耦合均已直接测得，但所引研究未对逆转录及蛋白质不向核酸传递序列信息开展直接实验检验（现代证据 [6, 7, 22, 23, 26, 34, 37, 39]）。C 部分验证。Escherichia coli 中的组合式 lac 调控与合成电路已有直接检验，但网络模体仍主要依赖统计调查，真核生物远端增强子逻辑的预测依然较差（现代证据 [10, 18, 19, 29, 31, 32, 49, 76, 77, 78]）。**

## 35.1 内容与历史

### 35.1.1 理论的陈述

基因调控理论回答一个根本问题。携带总体相同基因组的细胞，为何能进入不同的分化状态？答案在于基因的差异转录：细胞让某些基因集合保持转录活跃，使另一些保持非活跃，不同细胞类型由此合成各自的 RNA [1]。这一理论整合了三块基础构件，即 1961 年提出的蛋白质合成中的遗传调控机制 [4]、1970 年阐述的分子生物学中心法则 [5]，以及由大型层级式基因调控网络对动物身体构型发育的控制 [2]。在分子机制上，转录因子识别特定 DNA 序列以调控染色质和转录 [48]；在演化尺度上，发育基因调控网络架构的改变直接驱动了身体构型的演化 [2]。

### 35.1.2 历史与关键论文

1957 年，学界报道酶诱导表现为一种全或无现象 [11]。1961 年，蛋白质合成中的遗传调控机制正式提出 [4]，同期研究还提出存在一种不稳定中间体，将信息从基因传递至核糖体用于蛋白质合成 [12]。1965 年，变构跃迁本质的模型相继建立 [13]。1969 年，两项理论研究推动了系统思考：一项分析了随机构建的遗传网络中的代谢稳定性与渐成发生 [16]，另一项则依据基因组大部分区域处于非活跃状态、不同细胞类型合成不同 RNA 的证据，为高等细胞构建了一套基因调控理论 [1]。1970 年，分子生物学中心法则正式阐述 [5]；同年，研究者在 Rous 肉瘤病毒 [14] 和 RNA 肿瘤病毒 [15] 的病毒粒子中报道了病毒 RNA 依赖性 DNA 聚合酶。

调控性 RNA 在九十年代开始受到重视。1993 年，研究者发现 *Caenorhabditis elegans* 的 *lin-4* 编码约 22 和 61 nt、与 *lin-14* mRNA 互补的非编码 RNA [7]。1998 年，同一线虫中又发现了双链 RNA 引发的强效、特异性遗传干扰 [8]。随后，研究尺度迅速扩大。2002 年，网络模体得以定义 [10]。2012 年，ENCODE 调查完成，将生化功能赋予人类基因组的 80% [9]。

## 35.2 预测

### 35.2.1 操纵子：阻遏物的负调控

转录调控的热力学模型建立在一个简洁的假设上：基因表达与 RNA 聚合酶结合到启动子上的平衡概率成正比 [20]。在 *Escherichia coli* *lac* 操纵子中，Lac 阻遏物结合到操纵基因位点以实现负调控，四聚体阻遏物分子还能通过形成 DNA 环桥接多个操纵基因，借此增强阻遏作用 [17]。*lac* 顺式调控区相当于在计算 LacI 与 cAMP 受体蛋白（CRP）的输入函数 [19]，热力学建模由此预测 CRP 与阻遏物介导的 DNA 成环之间存在协同相互作用 [18]。在 *Escherichia coli* 乳糖利用网络中，正反馈回路常与多稳态相伴。但仅凭反馈本身，并不能保证多稳态。数学模型与相图预测了双稳态切换及滞后效应如何随系统参数变化，以及它们如何转化为超敏的渐进响应 [21]。

![图 35.1](../figures/ch35/fig35_1_lac_operon_control.png)

**图 35.1. *Escherichia coli* *lac* 操纵子的负调控与组合调控。** 子图（a）展示三个染色体 *lac* 操纵基因（O1、O2 和 O3）、通过 DNA 成环桥接操纵基因的四聚体 Lac 阻遏物，以及结合于 *lac* 启动子的 CRP。子图（b）展示在不同 cAMP 和 IPTG 组合下 *lacZYA* 表达的定量顺式调控输入函数，呈现活细胞中报道的四个平台水平和四个阈值。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch35_gene_regulation_figures.py`](../scripts/ch35_gene_regulation_figures.py) 生成。
数据来源： [17, 18, 19] [需补引: 该子图的公开数据集]。

### 35.2.2 中心法则：序列到 RNA 到蛋白质

中心法则界定了序列信息的流向：信息从 DNA 经 RNA 流向蛋白质，不从蛋白质回流至核酸 [需补引: 中心法则序列传递规则的正式陈述]。这一论断承接了 1961 年的报道，即细胞内存在一种不稳定中间体，将信息从基因传递至核糖体用于蛋白质合成 [12]。但信息单向传递不等于表达线性对应。在出芽酵母中，核糖体图谱分析揭示了针对绝对蛋白质丰度与胁迫响应的广泛翻译调控 [22]。在哺乳动物细胞中，对超过 5000 个基因开展的代谢脉冲标记表明，细胞蛋白质丰度主要由翻译控制，且 mRNA 与蛋白质的半衰期之间无相关性 [23]。多篇综述也支持这一认识：稳态蛋白质水平受到显著的转录后、翻译和蛋白质降解控制 [24]；在许多情境下，仅凭转录本水平不足以预测蛋白质水平 [25]；尽管 mRNA 与蛋白质水平通常表现出合理的相关性，学界对二者之间的标度关系依然争论激烈 [27]。此外，从微生物到后生动物，转录与翻译中的随机性都会产生细胞间变异 [28]。

![图 35.5](../figures/ch35/fig35_5_central_dogma_information_flow_extensions.png)

**图 35.5. 分子生物学中心法则：序列信息流及其延伸。** (a) Crick 提出的序列信息传递图谱 [5]，区分了普遍的一般传递（实线箭头：DNA 复制、转录 DNA → RNA 与翻译 RNA → Protein）、核酸内部的特殊传递（虚线箭头：逆转录 RNA → DNA [14, 15] 与 RNA 病毒复制 RNA → RNA）、被禁止的蛋白质向核酸的反向序列传递（带红叉的虚线箭头），以及朊病毒构象模板化（蛋白质上的琥珀色点线自环，传递的是折叠构象而非氨基酸序列，标为存疑延伸 [6]）。(b) Crick 三类信息传递方式的对照总结 [5, 6, 14, 15]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[5, 6, 14, 15]。

### 35.2.3 调控网络作为逻辑电路

将单启动子调控推演到网络层面，顺式调控 DNA 就可以看作一种计算装置：多个转录因子结合到特定调控位点，使转录速率成为活性输入浓度的函数 [19]。对 *Escherichia coli* *lacZYA* 调控区的数学建模表明，少数突变便可能将其复杂的野生型响应转化为更纯粹的类 AND 或类 OR 逻辑 [19]。在网络尺度上，转录连接结构可拆解为网络模体，即出现频率显著高于随机网络的互连模式 [10, 29]。*Escherichia coli* 已知直接转录网络的大部分由三种高度显著模体重复构成 [29]，从细菌到人类也都报道了反复出现的模体 [30]。合成电路直接检验了这类调控逻辑。研究者在 *Escherichia coli* 中利用非特化阻遏物搭建了两种电路：两个相互抑制的启动子组成了双稳态拨动开关，可由瞬时化学或热诱导翻转状态 [32]；三个阻遏物则构建出带噪声、周期为数小时的振荡器 repressilator [31]。

## 35.3 支持证据

### 35.3.1 乳糖操纵子的遗传学

系统破坏染色体上的三个 *lac* 操纵基因，可以直接测出 DNA 成环的效应。去除任一辅助操纵基因（O2 或 O3），野生型四聚体 Lac 阻遏物的阻遏作用仅减弱约 2 至 3 倍；同时去除两者，阻遏作用则减弱超过 50 倍。仅保留 O1 只能产生约 20 倍阻遏，这与二聚体活性 Lac 阻遏物在野生型操纵子上的作用相当，证实存在四聚体介导的 DNA 成环 [17]。在活体 *Escherichia coli* 中，研究者对约一百种 cAMP 和异丙基 β-D-硫代半乳糖苷组合开展 GFP 报告基因测量，绘出了一条复杂的 *lacZYA* 输入函数，包含四个平台水平和四个阈值 [19]。随后的研究指出，这组测量结果与基于已知分子机制所作的预期存在严重分歧，并通过引入 CRP 与 LacR 介导的 DNA 成环之间的协同相互作用，定量解释了组合式 *lac* 启动子控制 [18]。单细胞检测还量化了随机噪声的贡献。在 *Escherichia coli* 中，内在噪声和外在噪声均对克隆变异作用显著 [33]。

### 35.3.2 逆转录与朊病毒：中心法则的边界

1970 年，研究者在 Rous 肉瘤病毒 [14] 与 RNA 肿瘤病毒 [15] 的病毒粒子中先后报道了病毒 RNA 依赖性 DNA 聚合酶。转录后的 RNA 序列同样可能偏离基因组模板。ADAR 酶介导的腺苷到肌苷 RNA 编辑对有限数量的哺乳动物蛋白质编码基因执行重编码，最常靶向的则是重复的内含子与非翻译 RNA [38]。

对绵羊和山羊痒病的剖析，则触及了中心法则的另一道边界。六条证据表明其感染性需要蛋白质，而五种修饰核酸的处理程序均未能使该病原体失活 [6]。哺乳动物朊病毒似乎不含核酸，它以模板方式促使宿主细胞 PrP 发生翻译后构象转化，形成高 β-折叠异构体，但该蛋白质的序列本身依然由宿主染色体 *PrP* 基因编码 [34]；构象和糖基化模式同样可能编码毒株表型 [35]。朊病毒也不仅出现在疾病中。对约 700 株野生 *Saccharomyces* 菌株的检测在许多菌株中发现了 [PSI+] 或 [MOT3+]，并在三分之一的菌株中检出未知朊病毒 [37]，与朊病毒可充当可遗传分子记忆的提议相一致 [36]。

### 35.3.3 调控逻辑的染色质开放与结合图谱

开放染色质是指对 DNA 的动态物理可及性 [44]，可借由 DNase I 敏感性以及利用 500–50,000 个细胞的 ATAC-seq 来测定 [43]。在 125 种人类细胞和组织类型中绘出的图谱识别出约 290 万个 DNase I 超敏位点，涵盖了几乎所有已知经验证的顺式调控元件，并将约 580,000 个远端位点连接至目标启动子 [42]。后续的参考图谱规模迅速扩大。ENCODE III 期产生了 5992 个新数据集，登记了 926,535 个人类和 339,815 个小鼠候选顺式调控元件，分别覆盖各自基因组的 7.9% 和 3.4% [40]；111 份参考人类表观基因组也表明，疾病和性状相关变异富集于组织特异性标记之中 [41]。

覆盖 243 种人类细胞和组织类型的高密度 DNase I 足迹分析，在约 160 万个超敏位点内解析出约 450 万个转录因子足迹。性状相关变异的调控富集几乎完全集中于此 [45]。互补实验则从结合特异性切入，测定了代表 239 种特异性的人类转录因子 830 份结合图谱 [46]，并测量了覆盖 131 种真核生物的 >1000 个转录因子 [47]。

![图 35.2](../figures/ch35/published/vierstra2020_fig1.jpg)

**图 35.2.** 人类基因组上核苷酸分辨率的转录因子占据图谱。(a) DNase I 切割模式（CD8+ T 细胞中的 RELB 基因座）。上方为窗口化的 DNase I 切割密度，下方为两个 DHS 内逐核苷酸的切割和足迹后验概率。(b) 整合 243 个生物样本的足迹后验概率热图。行为按组织或器官系统分组的各个生物样本，列为各个核苷酸。热图右侧的黑色填充表示该生物样本中重叠的 DHS。下方为按足迹普遍程度缩放的 DHS 序列。灰色框表示在一种或多种细胞或组织类型中出现的共有足迹（足迹后验概率 >0.99）。(c) 由 243 个生物样本得到的转录因子占据共有图谱，覆盖 160 万个 DHS，为调控 DNA 提供了广泛的核苷酸分辨率注释。(d) 在给定测序深度下含有足迹的 DHS 比例。红色虚线和圆点表示在 90% 的 DHS 中检测到足迹的读段深度（每 2.5 亿条唯一比对读段的标签数）。(e) 足迹位置相对于 DHS 峰顶点的直方图。红色虚线表示 DHS 峰的平均大小（203 bp）。原样转载自 Vierstra J, Lazar J, Sandstrom R, et al. (2020) Global reference mapping of human transcription factor footprints. *Nature* 583:729-736. https://doi.org/10.1038/s41586-020-2528-x。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 35.3](../figures/ch35/fig35_3_chromatin_accessibility_footprints.png)

**图 35.3. 人类调控位点上的细胞类型特异性染色质开放性与转录因子足迹。** 子图（a）比较来自单细胞和群体水平开放性图谱的不同人类细胞类型的开放染色质谱，展示开放性在不同细胞环境间的整体调节。子图（b）放大展示核苷酸分辨率的 DNase I 足迹，其标记了开放元件内各个转录因子结合位点。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch35_gene_regulation_figures.py`](../scripts/ch35_gene_regulation_figures.py) 生成。
数据来源： [40, 45, 71]。

## 35.4 反面证据与难点

### 35.4.1 真核调控不像操纵子

人类的转录控制与细菌的近端操纵基因模式相去甚远。人类基因组可能包含数十万个增强子，一个典型基因往往嵌入在数十个增强子之中，这些增强子经由多样化的转录机器和高阶空间组织，同核心启动子保持动态交流 [3]。人类细胞状态受数千个转录因子、辅因子和染色质调控因子共同支配 [51]；一份系统目录涵盖超过 1600 个可能的人类转录因子，其中三分之二已有结合模体 [48]。然而，仅靠核心模体远不足以决定结合识别。侧翼富含 A 或 T 的片段、同源二聚体的方向和间距偏好以及碱基堆积相互作用，都对人类转录因子的结合有显著贡献 [46]。在细胞内部，因子间的配合同样决定位点归属：在巨噬细胞和 B 细胞中，共有因子 PU.1 与少量谱系决定转录因子协作互作，建立起细胞特异性结合位点 [49]；在发育过程中，特异性和稳健性则依赖于直接与间接的协同作用 [50]。

### 35.4.2 非编码 RNA 扩展了中心法则

在后生动物中，约 22 nt 的 microRNA 协助塑造了大多数哺乳动物 mRNA [52]。长非编码转录本中也存在经验证的调控因子。例如，人类长非编码 RNA（lncRNA）*HOTAIR*（2.2 kb）通过多梳抑制复合体 2 以反式方式抑制 40 kb 的 *HOXD* 区域 [53]；四种小鼠细胞类型的染色质图谱识别出约 1600 个保守的 lincRNA [54]；在七种人类细胞系中对约 17,000 个 lncRNA 开展 CRISPRi 筛选，检出约 500 个影响细胞生长的位点，且往往只在一种细胞类型中起作用 [67]。

但增强子和启动子处普遍存在双向转录，使研究者很难将功能性转录本从背景转录中区分出来 [56]。围绕功能占比的争论由此展开。质疑者指出，ENCODE 对 80% 生化功能的估计 [9] 与人类基因组中不足 10% 的净化选择保守性相矛盾（见第 16 章） [60]，并主张将垃圾序列作为未表征 ncRNA 的零假设 [59]。遗传剖析印证了这种审慎：在小鼠细胞系中剖析 12 个 lncRNA 位点发现，其中 5 个以顺式方式改变了邻近基因，却无需 lncRNA 转录本本身 [61]。此外，一些推定的 lncRNA 实际编码功能性微肽，如 myoregulin [63] 和 SPAR [64]。

### 35.4.3 调控元件依赖细胞类型与环境

调控元件不会始终处于活跃状态，其染色质开放性会随发育信号与外部刺激动态变化 [44]。覆盖 243 种人类细胞和组织类型的足迹分析表明，依赖细胞环境的顺式调控主要通过对调控 DNA 开放性的整体调节来执行，很少源于开放元件内部转录因子占据的差异 [45]。单细胞数据进一步量化了这种变异。单细胞 ATAC-seq 揭示了八种细胞类型中的细胞间开放性方差，这些方差与特定的反式因子相关联 [73]；在 13 种成年小鼠组织中，对约 100,000 个单细胞的组合索引识别出约 400,000 个差异开放元件 [69]；在 30 种成年和 15 种胎儿人类组织中，超过 130 万个细胞核则在 222 种细胞类型里绘制出约 120 万个候选顺式调控元件 [71]。在肿瘤与群体遗传研究中，这种依赖性同样显眼：对 23 种人类癌症类型的 410 例原发肿瘤绘谱，识别出驱动分子亚型和生存差异的增强子 [70]；GTEx 第 8 版也表明，调控遗传学具有组织特异性，细胞类型组成是其中的关键因素 [72]。

## 35.5 地位与理由

### 35.5.1 地位标签及其理由

陈述 A 在其经检验的范围内评为已验证。在 *Escherichia coli* 中，实验直接检验了 Lac 阻遏物在三个操纵基因上的作用 [17]、组合式 *lacZYA* 输入映射 [19] 以及协同 DNA 成环 [18]。但走出细菌体系，人类调控涉及数十万个远端增强子 [3] 和超过 1600 个可能的转录因子 [48]，操纵子控制无法直接推广。

陈述 B 评为部分验证。实证研究直接测量了出芽酵母中的翻译 [22]，以及哺乳动物 [23] 和 *Escherichia coli* 细胞 [26] 中的 mRNA–蛋白质耦合；但逆转录仅以 1970 年的发现为代表，且针对蛋白质向核酸不存在序列传递的直接检验不在所引实证研究范围之内。陈述 C 同样评为部分验证：*Escherichia coli* 中的组合式 *lac* 调控 [18, 19] 与合成电路 [31, 32] 已得到直接检验，但网络模体主要依靠统计富集 [10, 29] 与综述 [30]，模体究竟是适应性的还是副产物仍未解决 [需补引: 关于网络模体是适应性选择还是中性副产物的演化检验]。

### 35.5.2 什么结果会改变判断

深度序列模型正在拉近序列与表达之间的距离。Enformer 整合长达 100 kb 的 DNA 序列以预测基因表达 [75]，Borzoi 则覆盖转录、剪接和多聚腺苷酸化过程，预测细胞类型和组织特异性的 RNA-seq 覆盖度 [79]。但基准测试暴露出明显短板。扰动评估表明，Enformer 未能捕捉中长距离上的因果远端增强子效应 [76]；基于配对个人基因组和转录组的检验揭示，这类模型准确性有限，且在预测顺式调控变异效应方向时频繁出错 [77, 78]。

大规模因果筛选如今可以直接探究调控连接：CRISPRi-FlowFISH 检验了 >3500 个潜在的增强子–基因连接 [81]，对 5920 个候选增强子的多重 dCas9-KRAB 扰动识别出 664 对顺式增强子–基因配对 [82]，基因组尺度的 Perturb-seq 更在超过 250 万个人类细胞中靶向了所有表达基因 [80]。相比之下，稳态关联方法的检出率很低。在由编码变异锚定的 220 对基因–性状配对中，稳态 eQTL 共定位仅提示 8% 的基因与之有关，全转录组关联为 2%，结合距离的调控注释为 4% [83]。未来若能在更丰富的扰动数据集上训练出准确预测远端增强子效应与个人基因组变异方向的序列模型，再结合区分受选择功能与生化活性的检验，上述判断才有望得到修订。

## 35.6 植物、作物与葡萄

### 35.6.1 作物驯化中的顺式调控变异

作物驯化背后的许多遗传变化位于顺式调控元件中，它们在不改变编码序列的情况下调整表达水平、发育时机或组织特异性 [88]。在玉米（*Zea mays* ssp. *mays*）中，驯化基因 *teosinte branched1*（*tb1*）的表达水平是大刍草等位基因的两倍 [84]。这一差异由远端调控区驱动。*tb1* 上游 ≈60–90 kb 处存在一段不含预测基因的选择清除区域 [85]，正是上游一处 *Hopscotch* 转座子插入充当了 *tb1* 表达的增强子 [86]。

在其他主要作物中，调控变异与编码变异均留下了清晰印记。在水稻中，*qSH1* 5′ 调控区的一个单核苷酸多态性导致了落粒性丧失 [90]，匍匐野生稻向直立栽培稻的转变则由 *PROG1* 中的编码突变驱动 [92, 93]；在高粱中，启动子和内含子变异降低了落粒性 [91]。在番茄中，*SP5G* 的顺式调控变异促进了日中性开花 [95]，对 100 个番茄品系的长读长测序则识别出 238,490 个结构变异 [100]。人为编辑启动子同样见效。利用 CRISPR/Cas9 编辑番茄启动子，产生了果实大小、花序分枝和株型的数量变异 [89]；对玉米 *CLE* 基因开展启动子编辑，也提高了籽粒产量相关性状 [99]。

### 35.6.2 MYB 基因中的逆转座子插入与白葡萄

栽培葡萄（*Vitis vinifera*）的果皮颜色依赖 MYB 转录因子调控的花青素积累 [101, 105]。在白色 *V. vinifera* 栽培品种中，*VvmybA1* 内由逆转座子诱导的突变与色素丧失相伴 [101]，*Gret1* 插入 *VvmybA1* 启动子更与白果表型强相关 [104]。逆转座子阻断了该基因的转录。由于启动子中存在一个逆转座子，*VvMYBA1* 在白色浆果中不发生转录 [102]。在超过 200 份 *V. vinifera* 种质资源中，白果个体的 *Gret1* 均插入在同一位置，而切除衍生的多态性则与红色或粉色果实相关 [104]。

然而，该颜色位点包含两个相邻调控因子 *VvMYBA1* 和 *VvMYBA2*，55 个白色栽培品种均携带一个 *VvMYBA2* 等位基因，提示现存白色栽培品种具有共同起源 [102]。对 141 份种质资源的定量分析进一步表明，分布于 *VvMybA1*、*VvMybA2* 和 *VvMybA3* 的五个多态性解释了 84% 的浆果花青素变异 [106]。白果表型也能经由其他途径独立产生。Pinot Blanc [103] 和 Tempranillo Blanco [107] 等体细胞白色突变体均由功能性等位基因缺失产生，浆果颜色位点上的大片段倒位同样驱动了趋同演化 [110]。成熟期比较转录组还表明，红色栽培品种之间的变异大于红色与白色栽培品种之间的变异 [108]。

## 35.7 用公开数据检验

### 35.7.1 数据

ENCODE 数据门户整合了 ENCODE、Roadmap Epigenomics、modENCODE 和 modERN，托管着超过 13,000 个附带整理元数据的数据集 [116]。建立在 2012 年 ENCODE 发布的基础上 [9]，III 期新增 5992 个实验数据集，并通过 SCREEN 服务器登记了 926,535 个人类和 339,815 个小鼠候选顺式调控元件 [40]。NIH Roadmap Epigenomics Consortium 则提供了 111 份参考人类表观基因组，系统测定了原代细胞和组织中的组蛋白修饰、DNA 开放性、DNA 甲基化与 RNA 表达 [41]。群体遗传调控资源同样齐备。Geuvadis 测定了来自 1000 Genomes Project 中 462 名个体淋巴母细胞系的 mRNA 和 microRNA [121]，GTEx 第 8 版则收录了来自 838 名死后捐献者 49 种组织的 15,201 份 RNA 测序样本 [72]。单细胞参考图谱包括 Human Cell Atlas 框架 [118]、Tabula Sapiens（来自 24 种人类组织的近 500,000 个细胞） [117]、涵盖 15 个器官的人类胎儿基因表达和染色质开放性图谱 [68, 120]，以及 Tabula Muris [119]。

### 35.7.2 工具

在常规测序分析中，MACS 用动态泊松分布对标签偏移大小和局部基因组偏差建模以检出 ChIP-seq 峰 [125]，DESeq2 检验差异 RNA-seq 计数 [126]，BEDTools 比较并求交基因组区间 [123]，deepTools2 为深度测序数据提供标准化、聚类和可视化功能 [124]。模体分析同样有标准工具支撑。JASPAR 2024 在 JASPAR 2022 的基础上进一步扩展 [129]，整理了跨分类群的非冗余转录因子结合图谱并配备基因组轨道和提取工具 [128]；FIMO 利用位置特异性评分矩阵扫描 DNA 序列，计算 *P* 值和 *q* 值 [127]。

单细胞转录组学流程主要使用搭配 ANNDATA 的 SCANPY [132]，以及用于空间重建、跨数据集锚定和加权最近邻多模态整合的 Seurat [133, 134, 135]，并可参照经过基准测试的最佳实践教程 [136]。染色质开放性数据则面临更大的计算体量。ArchR 可在标准 Unix 笔记本电脑上于 8 h 内端到端处理超过 120 万个细胞 [130]，Signac 与 Seurat 配合也可扩展至超过 700,000 个细胞 [131]。在群体层面，统计精细定位工具能从 GWAS 汇总统计量中对候选因果变异进行优先级排序 [137]。

### 35.7.3 分析

分层 LD 得分回归可依据 GWAS 汇总统计量，将复杂性状的遗传力划分至功能注释和细胞类型特异性注释 [138]；向连续注释扩展后发现，低 LD 变异携带更大的单 SNP 遗传力，其中约一半可由 DNase I 超敏位点等注释解释 [142]。结合染色质标记后，精细定位更加精准。该方法能把非编码风险变异定位到相关细胞类型中的活跃调控元件 [139, 141]；在 21 种自身免疫性疾病中，约 90% 的候选因果变异为非编码变异，约 60% 映射到免疫细胞增强子 [140]。

为将增强子与靶基因相连，研究者将基于 CRISPRi-FlowFISH 扰动训练的活性–接触模型 [81] 应用于 131 种人类细胞类型和组织，将 72 种性状的 5036 个 GWAS 信号连接至 2249 个不重复基因 [143]。分析框架如今已延伸至网络尺度。SCENIC 从 scRNA-seq 推断转录因子调控子 [144]，SCENIC+ 从联合开放性和表达数据推断增强子驱动的基因调控网络 [145]，CellOracle 则在多组学网络上开展转录因子扰动的计算机模拟 [146]。

### 35.7.4 什么结果会推翻这一框架

如果生化标记和序列模型始终无法预测天然细胞中的因果表达变化，调控注释框架将面临严峻挑战。演化领域的质疑直指这一软肋：将功能赋予人类基因组的 80%，与净化选择下不足 10% 的演化保守性存在矛盾（见第 16 章） [60]。实证端同样暴露出缺口。在人类遗传学中，基线 eQTL 仅解释一小部分 GWAS 信号 [83, 147, 148]；深度序列模型既在捕捉远端增强子方面表现薄弱 [76]，在个人基因组表达变异上的准确性也较差 [77, 78]。若基因组尺度的扰动系统性地未能验证所预测的增强子–基因连接，当前的调控图谱便会进一步动摇。

## 35.8 近年新发现（2015–2026）

### 35.8.1 调控的单细胞图谱

Human Cell Atlas 提出通过与位置和形态相关联的分子谱来定义全部人类细胞类型 [118]；沿着这一路线，Tabula Sapiens 测定了 24 种人类组织和器官的近 500,000 个细胞，刻画出超过 400 种细胞类型、组织特异性表达及细胞类型特异性 RNA 剪接 [117]。组织核测序与多模态分析同步跟进。对八种归档冷冻人类组织开展的单核 RNA 测序，绘出了共享及组织驻留细胞群，并将细胞类型同单基因和复杂疾病基因联系起来 [151]；借助多达 228 种抗体对 211,000 个人类外周血单个核细胞开展的加权最近邻分析，则以多模态方式解析了淋巴细胞亚群 [134]。

在发育领域，组合索引测定了 15 个人类胎儿器官的单细胞 RNA 和染色质开放性 [68, 120]，并分析了来自妊娠第 9.5 至 13.5 天 61 个小鼠胚胎的约 200 万个细胞，识别出数百种细胞类型与 56 条发育轨迹 [150]。跨物种参考图谱覆盖了广泛的模式生物。平行的成体与胚胎图谱涵盖 20 个小鼠器官（>100,000 个细胞） [119]、>90,000 个斑马鱼胚胎细胞 [152]、整个涡虫 *Schmidtea mediterranea* [153]、近 50,000 个 *Caenorhabditis elegans* 幼虫细胞 [149]、>80,000 个谱系解析的 *C. elegans* 胚胎细胞 [154]，以及定义表皮分化轨迹的 >10,000 个 *Arabidopsis thaliana* 根细胞 [155, 156]。

单细胞染色质开放性图谱把这类参考延伸至顺式调控元件。在小鼠中，针对 13 种成年组织约 100,000 个单细胞的图谱检出约 400,000 个差异开放元件 [69]。人类图谱的体量更为可观。来自 30 种成年和 15 种胎儿人类组织的超过 130 万个细胞核，在 222 种细胞类型中对约 120 万个候选顺式调控元件处的开放染色质完成了编目 [71]。

### 35.8.2 跨组织的调控图谱

ENCODE III 期编目了 926,535 个人类和 339,815 个小鼠候选顺式调控元件 [40]；覆盖 243 种人类细胞和组织类型的 DNase I 足迹分析解析出约 450 万个转录因子足迹 [45]；FANTOM5 CAGE 数据在 1829 份样本中编目了 27,919 个人类 lncRNA 基因，发现大多数基因间 lncRNA 起源于增强子 [65]。群体遗传图谱同样大幅扩张。GTEx 第 8 版基于 838 名捐献者 49 种组织的 15,201 份 RNA 测序样本，绘制了顺式和反式表达及剪接 QTL，为几乎所有基因找到了调控关联 [72]；覆盖 628,000 名个体的跨群体 GWAS 荟萃分析，也为 220 种表型识别出约 5000 个新位点 [122]。

尽管图谱日益庞大，大多数疾病相关的非编码变异在标准的成人死后 eQTL 调查中依然缺乏可检测效应，原因可能是相关细胞类型或动态状态未被采样 [147]。量化检验印证了这一落差。在由编码变异锚定的 220 对基因–性状配对中，稳态 eQTL 共定位仅提示 8% 的基因与之有关，全转录组关联为 2%，结合距离的调控注释为 4% [83]。系统比较揭示了背后的结构性偏差：顺式 eQTL 聚集在转录起始位点附近，邻近选择约束较宽松、调控景观较简单的基因；GWAS 命中位点则距离起始位点更远，邻近受强约束且具有复杂多组织调控的基因 [148]。高通量实验筛查正用来补齐这块短板：大规模并行报告基因检测检验了 32,373 个 eQTL 和对照变异，识别出 842 个调节表达的等位基因 [159]；饱和诱变在 20 个疾病相关元件上测量了 >30,000 个替换和缺失 [158]；CRISPRi 扰动 [81, 82] 配合覆盖 131 种细胞类型的活性–接触图谱，已将 5036 个 GWAS 信号连接至 2249 个基因 [143]。

### 35.8.3 序列到表达的深度模型

早期的序列深度学习模型从局部结合与开放性切入，代表工作包括用于 DNA 和 RNA 结合蛋白特异性的 DeepBind [164]、用于单核苷酸染色质效应的 DeepSEA [163]，以及针对 164 种细胞类型预测 DNase-seq 开放性的 Basset [165]。此后，卷积网络实现了跨染色体预测细胞类型特异性表观遗传和转录谱 [162]；预测剪接连接点的深度网络估计，罕见遗传病中 9%–11% 的致病突变通过隐蔽剪接起作用 [170]；Xpresso 则表明，仅凭启动子序列和 mRNA 稳定性特征就能分别解释人类和小鼠中 59% 和 71% 的稳态 mRNA 变异 [166]。碱基分辨率模型进一步拆解出顺式调控语法。BPNet 揭示了多能性因子中的软语法规则以及 Nanog 结合的螺旋周期性 [161]；DeepSTARR 预测了 *Drosophila melanogaster* S2 细胞中的发育增强子和看家增强子活性，并设计出功能性合成增强子 [167]；基于数百万个随机酵母启动子训练的神经网络，绘出了启动子适合度景观和调控演化 [168]。

随着架构演进，模型开始整合更长尺度的序列背景。Enformer 整合了长达 100 kb 的长程相互作用，改进了表达预测，也提升了自然变异和大规模并行报告基因检测上的变异效应评分 [75]。近年的 Borzoi 覆盖转录、剪接和多聚腺苷酸化过程，能够预测细胞类型和组织特异性的 RNA-seq 覆盖度 [79]；Nucleotide Transformer 则预训练了 DNA 基础模型 [169]。但独立基准测试揭示了明显局限。评估表明，Enformer 能捕捉启动子决定因素，却未能捕捉中长距离上的因果远端增强子效应 [76]；四种前沿模型对个体间个人转录组变异的解释能力较差，且常常误判顺式调控变异效应的方向 [77, 78]。

![图 35.4](../figures/ch35/fig35_4_sequence_to_expression_models.png)

**图 35.4. 序列到表达深度模型在参考基因组与个人基因组上的表现。** 子图（a）对比整合长达 100 kb 的长程序列模型在参考基因组上跨基因的预测表达与观测表达。子图（b）展示在配对个人基因组和转录组队列中跨个体评估顺式调控变异时，预测准确性的下降以及频繁的效应方向错误。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch35_gene_regulation_figures.py`](../scripts/ch35_gene_regulation_figures.py) 生成。
数据来源： [75, 76, 77, 78]。

## 35.9 常见错误

生化活性不等于受选择的调控功能。把开放染色质或生化标记直接视作调控功能，是本领域最常见的误区之一。ENCODE 曾将生化功能赋予人类基因组的 80% [9]，但演化领域的质疑者指出，人类基因组中显示出净化选择保守性的区域不足 10%，仅凭生化活性并不能确立受选择的生物学功能（见第 16 章） [60]。

mRNA 丰度不能简单等同于蛋白质丰度。在 *Escherichia coli* 中，同一基因的单细胞 mRNA 和蛋白质水平并无相关性 [26]。哺乳动物细胞中的测量同样表明，蛋白质丰度主要在翻译层面受到控制，且 mRNA 与蛋白质的半衰期之间无相关性 [23]；在许多情境下，尤其是在动态转变过程中，仅凭转录本水平不足以预测蛋白质水平 [25]。

统计关联不等于因果调控机制。许多分析将 eQTL 或 GWAS 关联直接视作因果调控路径，但大多数疾病相关变异虽位于推定的调控区内，对基因表达却并无可检测效应 [147]。在由蛋白质编码变异锚定的 220 对基因–性状配对中，共定位方法仅提示 8% 的基因通过基线表达解释 GWAS 关联 [83]，并且顺式 eQTL 与 GWAS 命中位点系统性地偏向不同类别的基因和调控架构 [148]。

位点缺失不能直接证明转录本有功能。在 lncRNA 研究中，假定缺失某个位点就说明该 RNA 转录本本身具有功能，很容易得出误判。在小鼠细胞系中对 12 个 lncRNA 位点开展的遗传剖析表明，其中 5 个通过启动子的类增强子活性、转录过程或剪接以顺式方式改变了邻近基因表达，并不依赖 lncRNA 转录本本身 [61]。

参考基因组上的预测力不能盲目外推。将序列模型在参考基因组上的准确性推广至个人基因组或远端增强子，往往会高估模型能力。尽管 Enformer 在参考基因组上对表达的预测良好 [75]，扰动基准测试已经表明，它在很大程度上忽略了因果远端增强子效应 [76]。

## 35.10 未解决的问题

### 35.10.1 仅凭序列能多好地预测表达？

当前的深度学习模型已能以显著准确性预测参考基因组上不同基因间的稳态表达：Enformer 整合长达 100 kb 的序列 [75]，Borzoi 覆盖转录、剪接和多聚腺苷酸化过程预测组织特异性的 RNA-seq 覆盖度 [79]，Nucleotide Transformer 则基于 3202 个人类基因组和 850 个多物种基因组预训练基础模型 [169]。在局部情境中，模型也能学会因果语法。例如在更简单的 *Drosophila* S2 细胞体系中，DeepSTARR 可预测增强子活性并设计合成增强子 [167]。

但面对人类个人基因组与远端调控，这一问题仍悬而未决。用五项深度扰动检测对 Enformer 进行检验表明，它能捕捉启动子决定因素，但未能捕捉中长距离上的因果远端增强子效应 [76]。基于配对个人基因组和转录组的基准测试也揭示了跨个体预测准确性的局限，以及预测顺式调控变异效应方向时的频繁错误 [77, 78]。序列本身究竟承载了多少可预测的因果逻辑？在更大规模的内源扰动数据集和多样化的个人基因组队列上训练与评估序列模型，可能有助于给出答案。

### 35.10.2 每个 GWAS 变异通过哪个调控元件起作用？

将单个风险变异连接至其因果调控元件和靶基因，至今仍未解决（见第 30 章）。尽管 GTEx 第 8 版已在 49 种人类组织中为几乎所有基因绘制了顺式和反式 eQTL [72]，大多数疾病相关变异在标准的成人死后 eQTL 调查中依然缺乏可检测效应 [147]。背后的结构偏差相当明显。系统分析表明，顺式 eQTL 聚集在受宽松选择约束基因的转录起始位点附近，GWAS 命中位点却位于更远处，邻近受强约束且具有复杂多组织调控景观的基因 [148]。即便是经过精细定位的自身免疫位点，约 60% 的候选因果变异映射到免疫细胞增强子，但仅有 10–20% 改变了可识别的转录因子模体 [140]。

大规模功能图谱正尝试打通这段链条。覆盖 131 种细胞类型的活性–接触图谱已将 5036 个 GWAS 信号连接至 2249 个基因 [143]，CRISPRi 筛选也直接检验了增强子–基因配对 [81, 82] 和基因扰动 [80]。将环境特异性 eQTL 调查与内源 CRISPR 扰动图谱拓展至发育和受刺激细胞状态，可能有助于解决非编码 GWAS 变异如何起作用的问题。

### 35.10.3 多少调控相互作用是功能性的而非噪声？

哺乳动物基因组中的普遍转录从增强子和启动子产生数千种长非编码 RNA 与双向转录本，使人们很难将功能性相互作用从转录噪声中区分出来 [56, 58]。编目与综述多呈现广阔的功能图景。FANTOM5 CAGE 图谱分析编目了 27,919 个人类 lncRNA 基因，并结合保守性、eQTL 和性状重叠证据识别出 19,175 个潜在功能性 lncRNA [65]；多篇综述记录了 lncRNA 在染色质调节、核体、翻译和顺式调控中的作用 [57, 58, 66]。

功能筛选与演化检验的结论却谨慎得多。在七种人类细胞系中对约 17,000 个 lncRNA 开展的 CRISPRi 筛选仅发现约 500 个影响细胞生长，且大多只在单一细胞类型中起作用 [67]；一些推定的 lncRNA 实际编码功能性微肽，如 myoregulin [63] 和 SPAR [64]。演化领域的质疑指出，生化活性远远超过人类基因组中处于净化选择下的不足 10% 区域（见第 16 章） [60]，并主张将垃圾序列作为未表征 ncRNA 的恰当零假设 [59]，而位点缺失在体内仍然难以解释 [62]。若能建立覆盖多种细胞类型的系统扰动框架，分别区分 DNA 元件效应、转录过程本身和 RNA 转录本活性，学界才有望阐明调控相互作用中真正具备功能的比例。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源。每条图注都写明了出处和许可。

![图 35.6](../figures/external/P_oswald_avery_1937.jpg)

**图 35.6.** 奥斯瓦尔德·埃弗里，1937 年。Avery–MacLeod–McCarty 实验表明 DNA 是遗传物质。 摄影者不详；裁自洛克菲勒医学研究所职工合影，美国国家医学图书馆。来源：Wikimedia Commons。许可：公有领域。

![图 35.7](../figures/external/P_francis_crick_1969.jpg)

**图 35.7.** 1969 年，弗朗西斯·克里克在德国美因茨讲学。 摄影者不详；Wellcome Collection。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Francis_Crick_1969.jpg。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Britten RJ, Davidson EH (1969) Gene Regulation for Higher Cells: A Theory. *Science* 165:349-357. https://doi.org/10.1126/science.165.3891.349
[2] Davidson EH, Erwin DH (2006) Gene Regulatory Networks and the Evolution of Animal Body Plans. *Science* 311:796-800. https://doi.org/10.1126/science.1113832
[3] Levine M, Cattoglio C, Tjian R (2014) Looping Back to Leap Forward: Transcription Enters a New Era. *Cell* 157:13-25. https://doi.org/10.1016/j.cell.2014.02.009
[4] Jacob F, Monod J (1961) Genetic regulatory mechanisms in the synthesis of proteins. *Journal of Molecular Biology* 3:318-356. https://doi.org/10.1016/s0022-2836(61)80072-7
[5] Crick F (1970) Central Dogma of Molecular Biology. *Nature* 227:561-563. https://doi.org/10.1038/227561a0
[6] Prusiner SB (1982) Novel Proteinaceous Infectious Particles Cause Scrapie. *Science* 216:136-144. https://doi.org/10.1126/science.6801762
[7] Lee RC, Feinbaum RL, Ambros V (1993) The C. elegans heterochronic gene lin-4 encodes small RNAs with antisense complementarity to lin-14. *Cell* 75:843-854. https://doi.org/10.1016/0092-8674(93)90529-y
[8] Fire A, Xu S, Montgomery MK, et al. (1998) Potent and specific genetic interference by double-stranded RNA in Caenorhabditis elegans. *Nature* 391:806-811. https://doi.org/10.1038/35888
[9] The ENCODE Project Consortium (2012) An integrated encyclopedia of DNA elements in the human genome. *Nature* 489:57-74. https://doi.org/10.1038/nature11247
[10] Milo R, Shen-Orr S, Itzkovitz S, et al. (2002) Network Motifs: Simple Building Blocks of Complex Networks. *Science* 298:824-827. https://doi.org/10.1126/science.298.5594.824
[11] Novick A, Weiner M (1957) ENZYME INDUCTION AS AN ALL-OR-NONE PHENOMENON. *Proceedings of the National Academy of Sciences* 43:553-566. https://doi.org/10.1073/pnas.43.7.553
[12] Brenner S, Jacob F, Meselson M (1961) An Unstable Intermediate Carrying Information from Genes to Ribosomes for Protein Synthesis. *Nature* 190:576-581. https://doi.org/10.1038/190576a0
[13] Monod J, Wyman J, Changeux JP (1965) On the nature of allosteric transitions: A plausible model. *Journal of Molecular Biology* 12:88-118. https://doi.org/10.1016/s0022-2836(65)80285-6
[14] Temin HM, Mizutani S (1970) Viral RNA-dependent DNA Polymerase: RNA-dependent DNA Polymerase in Virions of Rous Sarcoma Virus. *Nature* 226:1211-1213. https://doi.org/10.1038/2261211a0
[15] Baltimore D (1970) Viral RNA-dependent DNA Polymerase: RNA-dependent DNA Polymerase in Virions of RNA Tumour Viruses. *Nature* 226:1209-1211. https://doi.org/10.1038/2261209a0
[16] Kauffman SA (1969) Metabolic stability and epigenesis in randomly constructed genetic nets. *Journal of Theoretical Biology* 22:437-467. https://doi.org/10.1016/0022-5193(69)90015-0
[17] Oehler S, Eismann ER, Krämer H, et al. (1990) The three operators of the lac operon cooperate in repression. *The EMBO Journal* 9:973-979. https://doi.org/10.1002/j.1460-2075.1990.tb08199.x
[18] Kuhlman T, Zhang Z, Saier MH, et al. (2007) Combinatorial transcriptional control of the lactose operon of Escherichia coli. *Proceedings of the National Academy of Sciences* 104:6043-6048. https://doi.org/10.1073/pnas.0606717104
[19] Setty Y, Mayo AE, Surette MG, et al. (2003) Detailed map of a cis-regulatory input function. *Proceedings of the National Academy of Sciences* 100:7702-7707. https://doi.org/10.1073/pnas.1230759100
[20] Bintu L, Buchler NE, Garcia HG, et al. (2005) Transcriptional regulation by the numbers: models. *Current Opinion in Genetics & Development* 15:116-124. https://doi.org/10.1016/j.gde.2005.02.007
[21] Ozbudak EM, Thattai M, Lim HN, et al. (2004) Multistability in the lactose utilization network of Escherichia coli. *Nature* 427:737-740. https://doi.org/10.1038/nature02298
[22] Ingolia NT, Ghaemmaghami S, Newman JRS, et al. (2009) Genome-Wide Analysis in Vivo of Translation with Nucleotide Resolution Using Ribosome Profiling. *Science* 324:218-223. https://doi.org/10.1126/science.1168978
[23] Schwanhäusser B, Busse D, Li N, et al. (2011) Global quantification of mammalian gene expression control. *Nature* 473:337-342. https://doi.org/10.1038/nature10098
[24] Vogel C, Marcotte EM (2012) Insights into the regulation of protein abundance from proteomic and transcriptomic analyses. *Nature Reviews Genetics* 13:227-232. https://doi.org/10.1038/nrg3185
[25] Liu Y, Beyer A, Aebersold R (2016) On the Dependency of Cellular Protein Levels on mRNA Abundance. *Cell* 165:535-550. https://doi.org/10.1016/j.cell.2016.03.014
[26] Taniguchi Y, Choi PJ, Li GW, et al. (2010) Quantifying E. coli Proteome and Transcriptome with Single-Molecule Sensitivity in Single Cells. *Science* 329:533-538. https://doi.org/10.1126/science.1188308
[27] Buccitelli C, Selbach M (2020) mRNAs, proteins and the emerging principles of gene expression control. *Nature Reviews Genetics* 21:630-644. https://doi.org/10.1038/s41576-020-0258-4
[28] Raj A, van Oudenaarden A (2008) Nature, Nurture, or Chance: Stochastic Gene Expression and Its Consequences. *Cell* 135:216-226. https://doi.org/10.1016/j.cell.2008.09.050
[29] Shen-Orr SS, Milo R, Mangan S, et al. (2002) Network motifs in the transcriptional regulation network of Escherichia coli. *Nature Genetics* 31:64-68. https://doi.org/10.1038/ng881
[30] Alon U (2007) Network motifs: theory and experimental approaches. *Nature Reviews Genetics* 8:450-461. https://doi.org/10.1038/nrg2102
[31] Elowitz MB, Leibler S (2000) A synthetic oscillatory network of transcriptional regulators. *Nature* 403:335-338. https://doi.org/10.1038/35002125
[32] Gardner TS, Cantor CR, Collins JJ (2000) Construction of a genetic toggle switch in Escherichia coli. *Nature* 403:339-342. https://doi.org/10.1038/35002131
[33] Elowitz MB, Levine AJ, Siggia ED, et al. (2002) Stochastic Gene Expression in a Single Cell. *Science* 297:1183-1186. https://doi.org/10.1126/science.1070919
[34] Prusiner SB (1998) Prions. *Proceedings of the National Academy of Sciences* 95:13363-13383. https://doi.org/10.1073/pnas.95.23.13363
[35] Collinge J (2001) Prion Diseases of Humans and Animals: Their Causes and Molecular Basis. *Annual Review of Neuroscience* 24:519-550. https://doi.org/10.1146/annurev.neuro.24.1.519
[36] Shorter J, Lindquist S (2005) Prions as adaptive conduits of memory and inheritance. *Nature Reviews Genetics* 6:435-450. https://doi.org/10.1038/nrg1616
[37] Halfmann R, Jarosz DF, Jones SK, et al. (2012) Prions are a common mechanism for phenotypic inheritance in wild yeasts. *Nature* 482:363-368. https://doi.org/10.1038/nature10875
[38] Nishikura K (2010) Functions and Regulation of RNA Editing by ADAR Deaminases. *Annual Review of Biochemistry* 79:321-349. https://doi.org/10.1146/annurev-biochem-060208-105251
[39] Eisenberg E, Levanon EY (2018) A-to-I RNA editing — immune protector and transcriptome diversifier. *Nature Reviews Genetics* 19:473-490. https://doi.org/10.1038/s41576-018-0006-1
[40] The ENCODE Project Consortium, Abascal F, Acosta R, et al. (2020) Expanded encyclopaedias of DNA elements in the human and mouse genomes. *Nature* 583:699-710. https://doi.org/10.1038/s41586-020-2493-4
[41] Roadmap Epigenomics Consortium, Kundaje A, Meuleman W, et al. (2015) Integrative analysis of 111 reference human epigenomes. *Nature* 518:317-330. https://doi.org/10.1038/nature14248
[42] Thurman RE, Rynes E, Humbert R, et al. (2012) The accessible chromatin landscape of the human genome. *Nature* 489:75-82. https://doi.org/10.1038/nature11232
[43] Buenrostro JD, Giresi PG, Zaba LC, et al. (2013) Transposition of native chromatin for fast and sensitive epigenomic profiling of open chromatin, DNA-binding proteins and nucleosome position. *Nature Methods* 10:1213-1218. https://doi.org/10.1038/nmeth.2688
[44] Klemm SL, Shipony Z, Greenleaf WJ (2019) Chromatin accessibility and the regulatory epigenome. *Nature Reviews Genetics* 20:207-220. https://doi.org/10.1038/s41576-018-0089-8
[45] Vierstra J, Lazar J, Sandstrom R, et al. (2020) Global reference mapping of human transcription factor footprints. *Nature* 583:729-736. https://doi.org/10.1038/s41586-020-2528-x
[46] Jolma A, Yan J, Whitington T, et al. (2013) DNA-Binding Specificities of Human Transcription Factors. *Cell* 152:327-339. https://doi.org/10.1016/j.cell.2012.12.009
[47] Weirauch MT, Yang A, Albu M, et al. (2014) Determination and Inference of Eukaryotic Transcription Factor Sequence Specificity. *Cell* 158:1431-1443. https://doi.org/10.1016/j.cell.2014.08.009
[48] Lambert SA, Jolma A, Campitelli LF, et al. (2018) The Human Transcription Factors. *Cell* 172:650-665. https://doi.org/10.1016/j.cell.2018.01.029
[49] Heinz S, Benner C, Spann N, et al. (2010) Simple Combinations of Lineage-Determining Transcription Factors Prime cis-Regulatory Elements Required for Macrophage and B Cell Identities. *Molecular Cell* 38:576-589. https://doi.org/10.1016/j.molcel.2010.05.004
[50] Spitz F, Furlong EEM (2012) Transcription factors: from enhancer binding to developmental control. *Nature Reviews Genetics* 13:613-626. https://doi.org/10.1038/nrg3207
[51] Lee TI, Young RA (2013) Transcriptional Regulation and Its Misregulation in Disease. *Cell* 152:1237-1251. https://doi.org/10.1016/j.cell.2013.02.014
[52] Bartel DP (2018) Metazoan MicroRNAs. *Cell* 173:20-51. https://doi.org/10.1016/j.cell.2018.03.006
[53] Rinn JL, Kertesz M, Wang JK, et al. (2007) Functional Demarcation of Active and Silent Chromatin Domains in Human HOX Loci by Noncoding RNAs. *Cell* 129:1311-1323. https://doi.org/10.1016/j.cell.2007.05.022
[54] Guttman M, Amit I, Garber M, et al. (2009) Chromatin signature reveals over a thousand highly conserved large non-coding RNAs in mammals. *Nature* 458:223-227. https://doi.org/10.1038/nature07672
[56] Kopp F, Mendell JT (2018) Functional Classification and Experimental Dissection of Long Noncoding RNAs. *Cell* 172:393-407. https://doi.org/10.1016/j.cell.2018.01.011
[57] Statello L, Guo CJ, Chen LL, et al. (2021) Gene regulation by long non-coding RNAs and its biological functions. *Nature Reviews Molecular Cell Biology* 22:96-118. https://doi.org/10.1038/s41580-020-00315-9
[58] Mattick JS, Amaral PP, Carninci P, et al. (2023) Long non-coding RNAs: definitions, functions, challenges and recommendations. *Nature Reviews Molecular Cell Biology* 24:430-447. https://doi.org/10.1038/s41580-022-00566-8
[59] Palazzo AF, Lee ES (2015) Non-coding RNA: what is functional and what is junk? *Frontiers in Genetics* 6:2. https://doi.org/10.3389/fgene.2015.00002
[60] Graur D, Zheng Y, Price N, et al. (2013) On the Immortality of Television Sets: "Function" in the Human Genome According to the Evolution-Free Gospel of ENCODE. *Genome Biology and Evolution* 5:578-590. https://doi.org/10.1093/gbe/evt028
[61] Engreitz JM, Haines JE, Perez EM, et al. (2016) Local regulation of gene expression by lncRNA promoters, transcription and splicing. *Nature* 539:452-455. https://doi.org/10.1038/nature20149
[62] Bassett AR, Akhtar A, Barlow DP, et al. (2014) Considerations when investigating lncRNA function in vivo. *eLife* 3:e03058. https://doi.org/10.7554/elife.03058
[63] Anderson DM, Anderson KM, Chang CL, et al. (2015) A Micropeptide Encoded by a Putative Long Noncoding RNA Regulates Muscle Performance. *Cell* 160:595-606. https://doi.org/10.1016/j.cell.2015.01.009
[64] Matsumoto A, Pasut A, Matsumoto M, et al. (2017) mTORC1 and muscle regeneration are regulated by the LINC00961-encoded SPAR polypeptide. *Nature* 541:228-232. https://doi.org/10.1038/nature21034
[65] Hon CC, Ramilowski JA, Harshbarger J, et al. (2017) An atlas of human long non-coding RNAs with accurate 5′ ends. *Nature* 543:199-204. https://doi.org/10.1038/nature21374
[66] Gil N, Ulitsky I (2020) Regulation of gene expression by cis-acting long non-coding RNAs. *Nature Reviews Genetics* 21:102-117. https://doi.org/10.1038/s41576-019-0184-5
[67] Liu SJ, Horlbeck MA, Cho SW, et al. (2017) CRISPRi-based genome-scale identification of functional long noncoding RNA loci in human cells. *Science* 355:eaah7111. https://doi.org/10.1126/science.aah7111
[68] Domcke S, Hill AJ, Daza RM, et al. (2020) A human cell atlas of fetal chromatin accessibility. *Science* 370:eaba7612. https://doi.org/10.1126/science.aba7612
[69] Cusanovich DA, Hill AJ, Aghamirzaie D, et al. (2018) A Single-Cell Atlas of In Vivo Mammalian Chromatin Accessibility. *Cell* 174:1309-1324.e18. https://doi.org/10.1016/j.cell.2018.06.052
[70] Corces MR, Granja JM, Shams S, et al. (2018) The chromatin accessibility landscape of primary human cancers. *Science* 362:eaav1898. https://doi.org/10.1126/science.aav1898
[71] Zhang K, Hocker JD, Miller M, et al. (2021) A single-cell atlas of chromatin accessibility in the human genome. *Cell* 184:5985-6001.e19. https://doi.org/10.1016/j.cell.2021.10.024
[72] The GTEx Consortium, Aguet F, Anand S, et al. (2020) The GTEx Consortium atlas of genetic regulatory effects across human tissues. *Science* 369:1318-1330. https://doi.org/10.1126/science.aaz1776
[73] Buenrostro JD, Wu B, Litzenburger UM, et al. (2015) Single-cell chromatin accessibility reveals principles of regulatory variation. *Nature* 523:486-490. https://doi.org/10.1038/nature14590
[75] Avsec Ž, Agarwal V, Visentin D, et al. (2021) Effective gene expression prediction from sequence by integrating long-range interactions. *Nature Methods* 18:1196-1203. https://doi.org/10.1038/s41592-021-01252-x
[76] Karollus A, Mauermeier T, Gagneur J (2023) Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. *Genome Biology* 24:56. https://doi.org/10.1186/s13059-023-02899-9
[77] Sasse A, Ng B, Spiro AE, et al. (2023) Benchmarking of deep neural networks for predicting personal gene expression from DNA sequence highlights shortcomings. *Nature Genetics* 55:2060-2064. https://doi.org/10.1038/s41588-023-01524-6
[78] Huang C, Shuai RW, Baokar P, et al. (2023) Personal transcriptome variation is poorly explained by current genomic deep learning models. *Nature Genetics* 55:2056-2059. https://doi.org/10.1038/s41588-023-01574-w
[79] Linder J, Srivastava D, Yuan H, et al. (2025) Predicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation. *Nature Genetics* 57:949-961. https://doi.org/10.1038/s41588-024-02053-6
[80] Replogle JM, Saunders RA, Pogson AN, et al. (2022) Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq. *Cell* 185:2559-2575.e28. https://doi.org/10.1016/j.cell.2022.05.013
[81] Fulco CP, Nasser J, Jones TR, et al. (2019) Activity-by-contact model of enhancer–promoter regulation from thousands of CRISPR perturbations. *Nature Genetics* 51:1664-1669. https://doi.org/10.1038/s41588-019-0538-0
[82] Gasperini M, Hill AJ, McFaline-Figueroa JL, et al. (2019) A Genome-wide Framework for Mapping Gene Regulation via Cellular Genetic Screens. *Cell* 176:377-390.e19. https://doi.org/10.1016/j.cell.2018.11.029
[83] Connally NJ, Nazeen S, Lee D, et al. (2022) The missing link between genetic association and regulatory function. *eLife* 11:e74970. https://doi.org/10.7554/elife.74970
[84] Doebley J, Stec A, Hubbard L (1997) The evolution of apical dominance in maize. *Nature* 386:485-488. https://doi.org/10.1038/386485a0
[85] Clark RM, Linton E, Messing J, et al. (2004) Pattern of diversity in the genomic region near the maize domestication gene tb1. *Proceedings of the National Academy of Sciences* 101:700-707. https://doi.org/10.1073/pnas.2237049100
[86] Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
[88] Swinnen G, Goossens A, Pauwels L (2016) Lessons from Domestication: Targeting Cis-Regulatory Elements for Crop Improvement. *Trends in Plant Science* 21:506-515. https://doi.org/10.1016/j.tplants.2016.01.014
[89] Rodríguez-Leal D, Lemmon ZH, Man J, et al. (2017) Engineering Quantitative Trait Variation for Crop Improvement by Genome Editing. *Cell* 171:470-480.e8. https://doi.org/10.1016/j.cell.2017.08.030
[90] Konishi S, Izawa T, Lin SY, et al. (2006) An SNP Caused Loss of Seed Shattering During Rice Domestication. *Science* 312:1392-1396. https://doi.org/10.1126/science.1126410
[91] Lin Z, Li X, Shannon LM, et al. (2012) Parallel domestication of the Shattering1 genes in cereals. *Nature Genetics* 44:720-724. https://doi.org/10.1038/ng.2281
[92] Jin J, Huang W, Gao JP, et al. (2008) Genetic control of rice plant architecture under domestication. *Nature Genetics* 40:1365-1369. https://doi.org/10.1038/ng.247
[93] Tan L, Li X, Liu F, et al. (2008) Control of a key transition from prostrate to erect growth in rice domestication. *Nature Genetics* 40:1360-1364. https://doi.org/10.1038/ng.197
[95] Soyk S, Müller NA, Park SJ, et al. (2017) Variation in the flowering gene SELF PRUNING 5G promotes day-neutrality and early yield in tomato. *Nature Genetics* 49:162-168. https://doi.org/10.1038/ng.3733
[99] Liu L, Gallagher J, Arevalo ED, et al. (2021) Enhancing grain-yield-related traits by CRISPR–Cas9 promoter editing of maize CLE genes. *Nature Plants* 7:287-294. https://doi.org/10.1038/s41477-021-00858-5
[100] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
[101] Kobayashi S, Goto-Yamamoto N, Hirochika H (2004) Retrotransposon-Induced Mutations in Grape Skin Color. *Science* 304:982. https://doi.org/10.1126/science.1095011
[102] Walker AR, Lee E, Bogs J, et al. (2007) White grapes arose through the mutation of two similar and adjacent regulatory genes. *The Plant Journal* 49:772-785. https://doi.org/10.1111/j.1365-313x.2006.02997.x
[103] Yakushiji H, Kobayashi S, Goto-yamamoto N, et al. (2006) A Skin Color Mutation of Grapevine, from Black-Skinned Pinot Noir to White-Skinned Pinot Blanc, Is Caused by Deletion of the Functional VvmybA1 Allele. *Bioscience, Biotechnology, and Biochemistry* 70:1506-1508. https://doi.org/10.1271/bbb.50647
[104] This P, Lacombe T, Cadle-Davidson M, et al. (2007) Wine grape (Vitis vinifera L.) color associates with allelic variation in the domestication gene VvmybA1. *Theoretical and Applied Genetics* 114:723-730. https://doi.org/10.1007/s00122-006-0472-2
[105] Lijavetzky D, Ruiz-García L, Cabezas JA, et al. (2006) Molecular genetics of berry colour variation in table grape. *Molecular Genetics and Genomics* 276:427-435. https://doi.org/10.1007/s00438-006-0149-1
[106] Fournier-Level A, Le Cunff L, Gomez C, et al. (2009) Quantitative Genetic Bases of Anthocyanin Variation in Grape (Vitis vinifera L. ssp. sativa) Berry: A Quantitative Trait Locus to Quantitative Trait Nucleotide Integrated Study. *Genetics* 183:1127-1139. https://doi.org/10.1534/genetics.109.103929
[107] Carbonell-Bejerano P, Royo C, Torres-Pérez R, et al. (2017) Catastrophic Unbalanced Genome Rearrangements Cause Somatic Loss of Berry Color in Grapevine. *Plant Physiology* 175:786-801. https://doi.org/10.1104/pp.17.00715
[108] Massonnet M, Fasoli M, Tornielli GB, et al. (2017) Ripening Transcriptomic Program in Red and White Grapevine Varieties Correlates with Berry Skin Anthocyanin Accumulation. *Plant Physiology* 174:2376-2396. https://doi.org/10.1104/pp.17.00311
[110] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[116] Davis CA, Hitz BC, Sloan CA, et al. (2018) The Encyclopedia of DNA elements (ENCODE): data portal update. *Nucleic Acids Research* 46:D794-D801. https://doi.org/10.1093/nar/gkx1081
[117] The Tabula Sapiens Consortium, Jones RC, Karkanias J, et al. (2022) The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. *Science* 376:eabl4896. https://doi.org/10.1126/science.abl4896
[118] Regev A, Teichmann SA, Lander ES, et al. (2017) The Human Cell Atlas. *eLife* 6:e27041. https://doi.org/10.7554/elife.27041
[119] The Tabula Muris Consortium, et al. (2018) Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. *Nature* 562:367-372. https://doi.org/10.1038/s41586-018-0590-4
[120] Cao J, O’Day DR, Pliner HA, et al. (2020) A human cell atlas of fetal gene expression. *Science* 370:eaba7721. https://doi.org/10.1126/science.aba7721
[121] The Geuvadis Consortium, Lappalainen T, Sammeth M, et al. (2013) Transcriptome and genome sequencing uncovers functional variation in humans. *Nature* 501:506-511. https://doi.org/10.1038/nature12531
[122] Sakaue S, Kanai M, Tanigawa Y, et al. (2021) A cross-population atlas of genetic associations for 220 human phenotypes. *Nature Genetics* 53:1415-1424. https://doi.org/10.1038/s41588-021-00931-x
[123] Quinlan AR, Hall IM (2010) BEDTools: a flexible suite of utilities for comparing genomic features. *Bioinformatics* 26:841-842. https://doi.org/10.1093/bioinformatics/btq033
[124] Ramírez F, Ryan DP, Grüning B, et al. (2016) deepTools2: a next generation web server for deep-sequencing data analysis. *Nucleic Acids Research* 44:W160-W165. https://doi.org/10.1093/nar/gkw257
[125] Zhang Y, Liu T, Meyer CA, et al. (2008) Model-based Analysis of ChIP-Seq (MACS). *Genome Biology* 9:R137. https://doi.org/10.1186/gb-2008-9-9-r137
[126] Love MI, Huber W, Anders S (2014) Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. *Genome Biology* 15:550. https://doi.org/10.1186/s13059-014-0550-8
[127] Grant CE, Bailey TL, Noble WS (2011) FIMO: scanning for occurrences of a given motif. *Bioinformatics* 27:1017-1018. https://doi.org/10.1093/bioinformatics/btr064
[128] Rauluseviciute I, Riudavets-Puig R, Blanc-Mathieu R, et al. (2024) JASPAR 2024: 20th anniversary of the open-access database of transcription factor binding profiles. *Nucleic Acids Research* 52:D174-D182. https://doi.org/10.1093/nar/gkad1059
[129] Castro-Mondragon JA, Riudavets-Puig R, Rauluseviciute I, et al. (2022) JASPAR 2022: the 9th release of the open-access database of transcription factor binding profiles. *Nucleic Acids Research* 50:D165-D173. https://doi.org/10.1093/nar/gkab1113
[130] Granja JM, Corces MR, Pierce SE, et al. (2021) ArchR is a scalable software package for integrative single-cell chromatin accessibility analysis. *Nature Genetics* 53:403-411. https://doi.org/10.1038/s41588-021-00790-6
[131] Stuart T, Srivastava A, Madad S, et al. (2021) Single-cell chromatin state analysis with Signac. *Nature Methods* 18:1333-1341. https://doi.org/10.1038/s41592-021-01282-5
[132] Wolf FA, Angerer P, Theis FJ (2018) SCANPY: large-scale single-cell gene expression data analysis. *Genome Biology* 19:15. https://doi.org/10.1186/s13059-017-1382-0
[133] Satija R, Farrell JA, Gennert D, et al. (2015) Spatial reconstruction of single-cell gene expression data. *Nature Biotechnology* 33:495-502. https://doi.org/10.1038/nbt.3192
[134] Hao Y, Hao S, Andersen-Nissen E, et al. (2021) Integrated analysis of multimodal single-cell data. *Cell* 184:3573-3587.e29. https://doi.org/10.1016/j.cell.2021.04.048
[135] Stuart T, Butler A, Hoffman P, et al. (2019) Comprehensive Integration of Single-Cell Data. *Cell* 177:1888-1902.e21. https://doi.org/10.1016/j.cell.2019.05.031
[136] Luecken MD, Theis FJ (2019) Current best practices in single‐cell RNA‐seq analysis: a tutorial. *Molecular Systems Biology* 15:e8746. https://doi.org/10.15252/msb.20188746
[137] Schaid DJ, Chen W, Larson NB (2018) From genome-wide associations to candidate causal variants by statistical fine-mapping. *Nature Reviews Genetics* 19:491-504. https://doi.org/10.1038/s41576-018-0016-z
[138] ReproGen Consortium, Finucane HK, et al. (2015) Partitioning heritability by functional annotation using genome-wide association summary statistics. *Nature Genetics* 47:1228-1235. https://doi.org/10.1038/ng.3404
[139] Maurano MT, Humbert R, Rynes E, et al. (2012) Systematic Localization of Common Disease-Associated Variation in Regulatory DNA. *Science* 337:1190-1195. https://doi.org/10.1126/science.1222794
[140] Farh KKH, Marson A, Zhu J, et al. (2015) Genetic and epigenetic fine mapping of causal autoimmune disease variants. *Nature* 518:337-343. https://doi.org/10.1038/nature13835
[141] Trynka G, Sandor C, Han B, et al. (2013) Chromatin marks identify critical cell types for fine mapping complex trait variants. *Nature Genetics* 45:124-130. https://doi.org/10.1038/ng.2504
[142] Gazal S, Finucane HK, Furlotte NA, et al. (2017) Linkage disequilibrium–dependent architecture of human complex traits shows action of negative selection. *Nature Genetics* 49:1421-1427. https://doi.org/10.1038/ng.3954
[143] Nasser J, Bergman DT, Fulco CP, et al. (2021) Genome-wide enhancer maps link risk variants to disease genes. *Nature* 593:238-243. https://doi.org/10.1038/s41586-021-03446-x
[144] Aibar S, González-Blas CB, Moerman T, et al. (2017) SCENIC: single-cell regulatory network inference and clustering. *Nature Methods* 14:1083-1086. https://doi.org/10.1038/nmeth.4463
[145] Bravo González-Blas C, De Winter S, Hulselmans G, et al. (2023) SCENIC+: single-cell multiomic inference of enhancers and gene regulatory networks. *Nature Methods* 20:1355-1367. https://doi.org/10.1038/s41592-023-01938-4
[146] Kamimoto K, Stringa B, Hoffmann CM, et al. (2023) Dissecting cell identity via network inference and in silico gene perturbation. *Nature* 614:742-751. https://doi.org/10.1038/s41586-022-05688-9
[147] Umans BD, Battle A, Gilad Y (2021) Where Are the Disease-Associated eQTLs? *Trends in Genetics* 37:109-124. https://doi.org/10.1016/j.tig.2020.08.009
[148] Mostafavi H, Spence JP, Naqvi S, et al. (2023) Systematic differences in discovery of genetic effects on gene expression and complex traits. *Nature Genetics* 55:1866-1875. https://doi.org/10.1038/s41588-023-01529-1
[149] Cao J, Packer JS, Ramani V, et al. (2017) Comprehensive single-cell transcriptional profiling of a multicellular organism. *Science* 357:661-667. https://doi.org/10.1126/science.aam8940
[150] Cao J, Spielmann M, Qiu X, et al. (2019) The single-cell transcriptional landscape of mammalian organogenesis. *Nature* 566:496-502. https://doi.org/10.1038/s41586-019-0969-x
[151] Eraslan G, Drokhlyansky E, Anand S, et al. (2022) Single-nucleus cross-tissue molecular reference maps toward understanding disease gene function. *Science* 376:eabl4290. https://doi.org/10.1126/science.abl4290
[152] Wagner DE, Weinreb C, Collins ZM, et al. (2018) Single-cell mapping of gene expression landscapes and lineage in the zebrafish embryo. *Science* 360:981-987. https://doi.org/10.1126/science.aar4362
[153] Plass M, Solana J, Wolf FA, et al. (2018) Cell type atlas and lineage tree of a whole complex animal by single-cell transcriptomics. *Science* 360:eaaq1723. https://doi.org/10.1126/science.aaq1723
[154] Packer JS, Zhu Q, Huynh C, et al. (2019) A lineage-resolved molecular atlas of C. elegans embryogenesis at single-cell resolution. *Science* 365:eaax1971. https://doi.org/10.1126/science.aax1971
[155] Ryu KH, Huang L, Kang HM, et al. (2019) Single-Cell RNA Sequencing Resolves Molecular Relationships Among Individual Plant Cells. *Plant Physiology* 179:1444-1456. https://doi.org/10.1104/pp.18.01482
[156] Denyer T, Ma X, Klesen S, et al. (2019) Spatiotemporal Developmental Trajectories in the Arabidopsis Root Revealed Using High-Throughput Single-Cell RNA Sequencing. *Developmental Cell* 48:840-852.e5. https://doi.org/10.1016/j.devcel.2019.02.022
[158] Kircher M, Xiong C, Martin B, et al. (2019) Saturation mutagenesis of twenty disease-associated regulatory elements at single base-pair resolution. *Nature Communications* 10:3583. https://doi.org/10.1038/s41467-019-11526-w
[159] Tewhey R, Kotliar D, Park DS, et al. (2016) Direct Identification of Hundreds of Expression-Modulating Variants using a Multiplexed Reporter Assay. *Cell* 165:1519-1529. https://doi.org/10.1016/j.cell.2016.04.027
[161] Avsec Ž, Weilert M, Shrikumar A, et al. (2021) Base-resolution models of transcription-factor binding reveal soft motif syntax. *Nature Genetics* 53:354-366. https://doi.org/10.1038/s41588-021-00782-6
[162] Kelley DR, Reshef YA, Bileschi M, et al. (2018) Sequential regulatory activity prediction across chromosomes with convolutional neural networks. *Genome Research* 28:739-750. https://doi.org/10.1101/gr.227819.117
[163] Zhou J, Troyanskaya OG (2015) Predicting effects of noncoding variants with deep learning–based sequence model. *Nature Methods* 12:931-934. https://doi.org/10.1038/nmeth.3547
[164] Alipanahi B, Delong A, Weirauch MT, et al. (2015) Predicting the sequence specificities of DNA- and RNA-binding proteins by deep learning. *Nature Biotechnology* 33:831-838. https://doi.org/10.1038/nbt.3300
[165] Kelley DR, Snoek J, Rinn JL (2016) Basset: learning the regulatory code of the accessible genome with deep convolutional neural networks. *Genome Research* 26:990-999. https://doi.org/10.1101/gr.200535.115
[166] Agarwal V, Shendure J (2020) Predicting mRNA Abundance Directly from Genomic Sequence Using Deep Convolutional Neural Networks. *Cell Reports* 31:107663. https://doi.org/10.1016/j.celrep.2020.107663
[167] de Almeida BP, Reiter F, Pagani M, et al. (2022) DeepSTARR predicts enhancer activity from DNA sequence and enables the de novo design of synthetic enhancers. *Nature Genetics* 54:613-624. https://doi.org/10.1038/s41588-022-01048-5
[168] Vaishnav ED, de Boer CG, Molinet J, et al. (2022) The evolution, evolvability and engineering of gene regulatory DNA. *Nature* 603:455-463. https://doi.org/10.1038/s41586-022-04506-6
[169] Dalla-Torre H, Gonzalez L, Mendoza-Revilla J, et al. (2025) Nucleotide Transformer: building and evaluating robust foundation models for human genomics. *Nature Methods* 22:287-297. https://doi.org/10.1038/s41592-024-02523-z
[170] Jaganathan K, Kyriazopoulou Panagiotopoulou S, McRae JF, et al. (2019) Predicting Splicing from Primary Sequence with Deep Learning. *Cell* 176:535-548.e24. https://doi.org/10.1016/j.cell.2018.12.015
