# 第 59 章 信息、噪声与细胞的设计原则

**状态：A 部分验证（重复出现的网络基序在*Escherichia coli*与*Saccharomyces cerevisiae*的转录调控网络中呈统计学过表达，且其动力学功能已在特定*E. coli*回路中获得实验检验，但基序结构本身是否足以决定功能，抑或反映适应而非非适应性演化，仍存在争议 [2, 16, 18, 24, 25, 26, 74, 75]）；B 已验证（在*Escherichia coli*、*Bacillus subtilis*与*Saccharomyces cerevisiae*中的单细胞测量定量区分了内源噪声与外源噪声，且实验同时证实了噪声抑制以及其在随机切换与胁迫存活中的功能作用）；C 部分验证（基于约束的代谢模型与蛋白质组分配模型在限定条件下可预测*Escherichia coli*的生长速率与基因必需性，但跨类群与跨代谢状态的普适四分之三次幂代谢标度律仍存在争议 [41, 48, 67, 71, 73, 142, 143, 145]）。**

## 59.1 内容与历史

### 59.1.1 理论的陈述

细胞行为在此通过三个定量框架加以分析。第一，研究较充分的微生物转录调控网络似乎由一小套重复出现的回路模式构成，称为网络基序；这些基序也见于从细菌到人类的多种生物，可能充当转录网络的基本构建模块 [2]。第二，基因表达本质上是一个随机过程，转录与翻译中的随机性导致mRNA和蛋白质水平出现细胞间变异，即噪声，其来源既包括生化反应固有的随机性（内源噪声），也包括其他细胞组分的波动（外源噪声）。这种变异在某些情境下有益，在另一些情境下有害 [4]。第三，细胞生长、代谢与信息流动受物理、生化与资源分配原理的约束，可通过全细胞模型 [3]、最小基因组 [5]、信息论 [8] 以及代谢标度理论 [6, 7] 加以研究。

### 59.1.2 历史与关键论文

对细胞生长与标度律的定量研究早在基因组学出现之前数十年便已开始。1932年，一项早期研究考察了体型与代谢之间的关系 [15]。1949年，一篇综述分析了细菌培养物的生长 [14]；1958年，实验研究了*Salmonella typhimurium*在平衡生长期间细胞大小与化学组成对培养基和温度的依赖性 [13]。1974年，一项理论比较对照了可诱导操纵子中的经典调控系统与自调控系统 [12]。

20世纪90年代末，随机动力学模拟表明蛋白质以随机爆发的形式产生，并可将同基因型群体划分为不同表型，这一点在噬菌体λ感染*Escherichia coli*的裂解–溶原决策回路中得到了分析 [11, 23]。1999年，关于*E. coli*趋化性的实验表明适应精度对蛋白质浓度变化具有鲁棒性 [21]，同年E-CELL软件环境模拟了一个包含127个基因的假想细胞模型 [22]。2000年，合成生物学回路在*E. coli*中构建了抑制振荡器（repressilator） [9] 与双稳态基因拨动开关 [10]。2002年，系统生物学被界定为围绕系统层面的动力学与鲁棒性展开 [20]，网络基序在*E. coli*及其他网络中得到系统定义 [16, 18]，且双报告基因*E. coli*菌株将内源噪声与外源噪声区分开来。2005年，理论研究估算了胞内生化信号传导的物理极限 [17]，而*E. coli* *lac*系统的演化实验表明蛋白质表达水平朝着成本–收益最优值演化 [19]。

## 59.2 预测

### 59.2.1 网络基序

网络基序是指在网络中出现频率远高于随机网络的连接模式 [16, 18]。在*Escherichia coli*的转录调控网络中，三种高度显著的基序构成了网络的大部分，并被提出用于产生时间表达程序或调控对波动信号的响应 [16]。数学建模为不同基序预测了特定动力学行为：负自调控（自源控制）可加快转录单元的上升时间 [26] 并限制浓度波动 [27]；相干前馈环（转录因子X调控Y，且二者共同调控基因Z）可作为符号敏感延迟元件，滤除短暂的输入波动同时允许快速关闭 [25]；非相干1型前馈环（激活子同时激活目标基因及其抑制子）可产生瞬时表达脉冲并加速开启动力学 [24]。在细菌趋化性中，理论模型预测鲁棒的精确适应源于通过积分反馈控制实现的网络连通性，而非参数的精细微调 [28, 29]。

### 59.2.2 基因表达噪声

转录与翻译的随机模型预测蛋白质以大小可变的随机爆发形式产生，从而在调控级联中引发时间差异，并在竞争性开关中导致概率性结果 [11]。总表达噪声可分解为源于生化随机性的内源噪声与源于其他细胞组分波动的外源噪声。解析模型指出，当每条mRNA转录本平均产生的蛋白质分子数超过约2时，转录主导内源噪声；低于该阈值时，翻译效应同样变得重要 [61]。在真核生物中，通过再起始实现的脉冲式mRNA产生塑造了噪声对转录效率的依赖性 [40]，而启动子激活与转录之间的平衡控制着mRNA的变异性 [37]。控制论与信息论分析预测了噪声抑制的严苛物理极限：分子丰度的最小标准差仅随信号事件数量的四次方根下降 [34]。相反，群体理论预测当环境变化不频繁时，随机表型切换（风险对冲）可优于环境感知，且最优切换速率与环境变化统计特征相匹配 [33]。

### 59.2.3 代谢与生长的标度律

*Escherichia coli*中的唯象生长定律将生长速率与细胞组成联系起来：细胞质量随生长速率的线性增加呈指数增长，而核糖体丰度则取决于翻译速率并随生长速率线性增加 [43]。模型提出，这些生长定律源于核糖体蛋白合成的供应驱动前馈激活 [42]，以及平衡翻译、蛋白质周转与核糖体组装的近最优能量效率 [49]。粗粒化蛋白质组分配模型预测，*E. coli*蛋白质组可划分为若干扇区，各扇区的质量分数随生长速率线性变化 [48]，且溢流代谢之所以出现，是因为呼吸作用每单位能量所消耗的蛋白质组成本高于发酵 [41]。在生物体尺度上，分形分支网络模型通过假设能量耗散最小化与尺寸不变的末端单元，推导出代谢率随体重变化的3/4次幂异速标度律 [7, 46]。替代性输运网络模型表明，无需分形结构，仅凭一般网络连通性与流速匹配即可导出四分之三次幂标度 [44, 47]，而代谢理论将这些关系进一步推广至群体增长率、环境容纳量与生态系统过程 [6, 45]。

![图 59.4](../figures/ch59/fig59_4_bacterial_growth_laws_scaling.png)

**图 59.4. 大肠杆菌（*Escherichia coli*）的细菌生长定律与蛋白质组分配。** 子图（a）展示示意性线性标度曲线：RNA/蛋白质质量比随稳态生长速率 λ 变化，在不同营养条件下呈线性上升（蓝实线），而在中度（橙虚线）或重度（红点线）翻译抑制下翻译变慢、斜率变陡 [43, 49]。子图（b）展示示意性三分区蛋白质组分配，将总蛋白质组划分为固定看家蛋白（φ_Q）、随 λ 线性扩张的核糖体蛋白（φ_R）以及随 φ_R 扩张而收缩的代谢/分解代谢蛋白（φ_P）；在高生长速率下（橙色竖虚线右侧），由于呼吸作用单位 ATP 通量的蛋白质组代价高于发酵，细胞转向溢出代谢 [41, 48]。本图为本书绘制的示意曲线，使用示意性参数（图中文字为英文）；由 [`scripts/fig59_4_bacterial_growth_laws_scaling.py`](../scripts/fig59_4_bacterial_growth_laws_scaling.py) 生成。
数据来源：[41, 43, 48, 49]。

## 59.3 支持证据

### 59.3.1 基序实验

在*Escherichia coli*中的实验支持多项预测的基序动力学。合成的负自调控转录单元获得了抵抗波动的稳定性 [27]，并将上升时间从一个细胞周期缩短至约五分之一个细胞周期，与解析预测一致 [26]。在天然*E. coli*网络中，绿色荧光蛋白（GFP）报告基因测量表明，具有相干前馈环连接的L-阿拉伯糖利用系统对阶跃式cAMP刺激表现出符号敏感延迟动力学 [25]；而作为非相干1型前馈环连接的半乳糖（*gal*）系统表现出加速开启动力学，当破坏该环路时加速效应消失，表明该基序即便嵌入额外反馈环中仍按预测运作 [24]。*E. coli*鞭毛通路的启动子活性动力学也揭示了与鞭毛组装步骤相关的精细时间转录程序 [53]。此外，*E. coli*中的合成回路——包括抑制振荡器 [9] 与双稳态拨动开关 [10]——以及模拟真核非线性调控的协同钳位蛋白组装体 [50]，均表明简单调控元件能够实现振荡、记忆与布尔逻辑 [9, 10, 50, 52]。

![图 59.1](../figures/ch59/fig59_1_ffl_motif_dynamics.png)

**图 59.1. *Escherichia coli*中前馈环基序的动力学响应。** 子图（a）对比作为符号敏感延迟元件的相干前馈环与产生加速开启动力学的非相干1型前馈环的连接方式与预测动力学。子图（b）比较天然*E. coli* L-阿拉伯糖系统与半乳糖（*gal*）系统的示意性GFP报告基因时间序列响应与环路破坏对照。本图为本书根据章节概念与引用文献绘制的示意图与示意曲线 [24, 25]（图中文字为英文）；由 [`scripts/fig59_1_ffl_motif_dynamics.py`](../scripts/fig59_1_ffl_motif_dynamics.py) 生成。
数据来源：[24, 25]；[需补引: public dataset for this panel]。

### 59.3.2 噪声的单细胞测量

跨细菌与酵母的单细胞实验证实了基因表达的随机性并定量了其来源。在*Escherichia coli*中，双报告基因菌株表明内源噪声与外源噪声均对总变异有显著贡献，其幅度受转录速率、调控动力学与遗传因素控制。*E. coli*中的单分子mRNA与蛋白质全局分析揭示了高丰度蛋白质中普遍存在外源噪声、低丰度蛋白质中存在大幅波动，以及同一基因在单细胞中的mRNA与蛋白质水平不相关 [56]。在*Bacillus subtilis*中，独立改变转录与翻译速率表明，翻译效率的提高是表型噪声增加的主要来源，与随机蛋白质爆发一致 [60]。在*Saccharomyces cerevisiae*中，二倍体双等位基因测量显示内源噪声具有基因特异性，并可被顺式与反式突变改变 [37]；对超过2,500种GFP标记蛋白质的流式细胞术分析表明噪声由mRNA的随机产生与降解主导 [58]；在11种条件下测量的43种蛋白质表现出表达方差与均值近似成正比 [59]。在*Drosophila*胚胎中，Bicoid与Hunchback测量显示出约10%的精度 [57]，且四种模式形成蛋白编码的位置信息几乎足以指定胚胎长轴上的细胞身份 [55]。

![图 59.2](../figures/ch59/fig59_2_expression_noise_decomposition.png)

**图 59.2. 单细胞基因表达噪声分解为内源与外源组分。** 子图（a）展示*Escherichia coli*中的示意性双报告基因测量，将细胞间不相关波动（内源噪声）与跨报告基因的相关波动（外源噪声）分离开来。子图（b）展示多种生长条件下*Saccharomyces cerevisiae*蛋白质表达方差随平均丰度的示意性标度关系（11种条件下43种蛋白质的方差与均值近似成正比，以及超过2,500种GFP标记蛋白质中由mRNA随机产生与降解主导的噪声和高丰度下的外源噪声）。本图为本书根据章节概念与引用文献绘制的示意图与示意标度图 [4, 56, 58, 59]（图中文字为英文）；由 [`scripts/fig59_2_expression_noise_decomposition.py`](../scripts/fig59_2_expression_noise_decomposition.py) 生成。
数据来源：[4, 56, 58, 59]。

### 59.3.3 生长与必需性的通量平衡预测

基于约束的重建与分析（COBRA）将注释基因组转化为化学计量代谢网络，以预测可实现的细胞功能 [62, 65]。在*Escherichia coli* K-12 MG1655中，从iAF1260（包含1,260个开放阅读框及热力学一致性检验） [69] 到iJO1366（包含1,366个基因、2,251个代谢反应和1,136种独特代谢物） [67] 的历代基因组尺度重建，均通过了生长与基因敲除筛选的验证。早期综述报告，基于约束的模型对底物偏好、基因缺失后果和最优生长的预测准确率通常为70%–90%，具体取决于生物体与预测类型 [72]。在甘油基本培养基上对3,888株*E. coli* Keio单基因缺失突变体 [64] 进行的测试鉴定出119株无法生长的突变体，而基因组尺度代谢与转录调控模型对这些条件必需基因的预测准确率约为91% [71]。适应性演化实验表明，*E. coli* K-12 MG1655在甘油上经过40天（约700代）从次优生长演化至计算机模拟预测的最优生长速率 [73]。*E. coli*中的定量质谱证实呼吸作用的蛋白质组成本高于发酵，从而定量解释了溢流代谢 [41]。

![图 59.3](../figures/ch59/fig59_3_fba_essentiality_evolution.png)

**图 59.3. 基于约束的代谢模型对*Escherichia coli*生长与基因必需性的预测。** 子图（a）将计算机模拟通量平衡对条件必需基因的预测与甘油基本培养基上的Keio单基因缺失筛选结果进行比较（3,888株突变体中准确率约91%，鉴定出119株无法生长的突变体）。子图（b）示意性展示*E. coli* K-12 MG1655在甘油上经过40天（约700代）从次优生长向计算机模拟预测最优生长速率的适应性演化。本图为本书根据章节概念与引用文献绘制的示意图与示意轨迹 [64, 71, 73, 107]（图中文字为英文）；由 [`scripts/fig59_3_fba_essentiality_evolution.py`](../scripts/fig59_3_fba_essentiality_evolution.py) 生成。
数据来源：[64, 71, 73, 107]。

## 59.4 反面证据与难点

### 59.4.1 基序可能是副产物

将网络基序解释为适应性构建模块面临两项挑战。第一，群体遗传学分析认为，迄今尚无任何遗传网络适应性起源的正式证明，并表明转录网络的许多定性特征可通过非适应性过程——遗传漂变、突变与重组——轻易产生 [74]。第二，仅凭拓扑结构并不能保证唯一的功能：针对*Saccharomyces cerevisiae*中五种双扇（bi-fan）基序变体的常微分方程模型表明，该基序不存在单一的特征行为，不同的动力学参数或内部结构可产生截然不同甚至相反的响应 [75]。因此，若缺乏动力学参数或时间序列数据，仅靠连接架构无法推断其生物学功能 [75]。演化模拟提示，模块化与网络基序可在模块化变化目标下自发演化 [76, 79]，而对多功能调控回路模型的穷举分析表明，增加功能会使基因型空间碎片化、增强历史偶然性并提高突变脆弱性 [77]。跨类群代谢网络比较分析显示，不同生活方式下的拓扑变化在各通路间分布不均 [78]，且生物鲁棒性涉及与脆弱性、性能及资源需求之间的权衡 [80]（另见第 37 章）。

### 59.4.2 噪声的功能有争议

基因表达噪声究竟主要是被自然选择最小化的有害副产物，还是被利用的适应性性状，目前仍存在争议 [30, 31]。支持最小化观点的是，*Saccharomyces cerevisiae*中的随机模型估算必需基因与多蛋白复合物亚基具有更低的蛋白质噪声，提示噪声总体有害并受自然选择作用 [83]；进一步针对酵母的分析认为，在剂量敏感基因中最小化噪声可能会限制基因表达的响应性与可演化性 [82]。将85株天然*S. cerevisiae*菌株与*TDH3*启动子中的236个点突变进行比较表明，针对表达噪声的选择对序列变异的影响强于针对平均表达水平的选择 [81]。相反，多项实验表明噪声在特定条件下有益：在*S. cerevisiae*中，增加变异性的TATA区突变在急性胁迫下带来优势 [88]；半乳糖网络中工程化的随机切换在切换速率匹配环境波动频率时优于固定策略 [32]；与年龄相关的Tsl1异质性可预测热致死存活率 [85]。在细菌中，预先存在的表型切换是*Escherichia coli*持留菌形成的基础 [39]，风险对冲见于*Bacillus subtilis*芽孢形成过程 [87]，而*Salmonella typhimurium*中双稳态毒力基因表达既介导自我毁灭式合作 [86]，也介导抗生素耐受 [84]。

### 59.4.3 全细胞模型有局限

基因组尺度代谢模型与全细胞模型在动力学、基因注释与可扩展性方面均存在局限。标准化学计量模型省略了酶动力学，限制了其对实际生长速率而非最大生物量得率的预测能力 [98]。在MOMENT框架中纳入酶周转数与分子量显著提高了*Escherichia coli*在多种培养基中的生长速率预测精度 [98]，而在*Thermotoga maritima*中建立的代谢–表达整合模型模拟了细胞组成与基因表达 [97]，但参数化依然极具挑战。即便在最小细菌中，重大注释空白仍然存在：*Mycoplasma genitalium*的382个必需蛋白编码基因中有28%功能未知 [95]，JCVI-syn3.0的473个基因中有149个功能未知 [5]，JCVI-syn3A仍有30个必需基因功能不明确 [92]。全细胞动力学模型目前已针对*M. genitalium* [3]、JCVI-syn3A [89] 与*E. coli* [90] 建立，其中*E. coli*模拟揭示了已发表数据集之间的冲突，例如RNA聚合酶与核糖体产出不足以匹配实测倍增时间 [90]。将全细胞动力学模型扩展至人类细胞尚未实现，仍需要新的测量技术、数据标准与多算法框架 [93, 94]。

## 59.5 地位与理由

### 59.5.1 地位标签及其理由

陈述A评定为**部分验证**。基序过表达已在*Escherichia coli*与*Saccharomyces cerevisiae*的转录网络中得到确立 [16, 18]，且预测的动力学——加速上升时间、符号敏感延迟与脉冲加速——在特定*E. coli*回路中获得证实 [24, 25, 26, 27]。然而，酵母双扇基序建模表明缺乏动力学参数时拓扑本身不能决定行为 [75]，群体遗传学分析也认为网络拓扑可非适应性地产生 [74]，使基于基序的设计普适性仍具争议。陈述B评定为**已验证**。在*E. coli*、*Bacillus subtilis*与*S. cerevisiae*中的多项独立单细胞研究直接测量了内源与外源噪声，实验同时证实了噪声抑制 [27, 134] 及在切换与胁迫存活中的功能作用 [32, 88]。陈述C评定为**部分验证**。基于约束的模型 [62, 67, 71, 73] 与蛋白质组分配模型 [41, 48] 在限定条件下可预测*E. coli*的生长与必需性，但跨类群与跨状态的普适3/4次幂代谢标度律受到元分析与曲率分析的反驳 [142, 143, 145]。

### 59.5.2 什么结果会改变判断

若跨多种原核与真核生物的实验扰动表明重复基序在体内持续执行预测的动力学功能，且无法被网络演化的中性群体遗传学模型解释，陈述A将向已验证移动 [2, 74, 75]；若进一步动力学分析表明行为主要取决于情境特异性参数而非拓扑结构，则将向存在争议移动 [75]。陈述B在噪声的存在、抑制与条件性利用方面已获验证，但若超出酵母*TDH3*启动子的全基因组突变–选择检验显示噪声主要呈中性，其演化解释将发生改变。若全细胞模型无需按条件重新调参即可在真核细胞中实现经验证的表型预测 [3, 93, 94]，且机理标度模型能够同时解释类群特异性指数与对数–对数曲率 [6, 7, 142, 143]，陈述C将向已验证移动。

## 59.6 植物、作物与葡萄

### 59.6.1 植物发育中的随机基因表达

尽管单个细胞在生长与分裂上存在显著变异，植物器官仍能发育出高度可重复的大小与形态 [99, 105]。在野生型*Arabidopsis*的叶片、萼片与茎尖分生组织中，相邻细胞以不同速率生长 [99, 106]。对*Arabidopsis*萼片的活体成像表明，规则的器官形态源于细胞生长变异性的时空平均：线粒体蛋白酶*FtsH4*的突变降低了相邻细胞的生长变异性、增加了活性氧积累，并破坏了萼片大小与形态的一致性 [101]。力学反馈同样引导细胞变异性：在*Arabidopsis*茎尖分生组织中，微管切割蛋白katanin是细胞响应力学应力所必需的，它放大了局部生长速率差异 [106]；而在萼片顶端，皮层微管沿最大拉应力方向排列，限制各向异性生长并终止器官生长 [102]。在*Arabidopsis* *kanadi1 kanadi2*突变体叶片中，PIN1极性背离高生长素合成区域并指向高生长素输入蛋白区域 [103]。在*Arabidopsis*的转录与表观遗传层面，相互拮抗的H2A.Z核小体与HSFA1转录因子在防止渗漏转录的同时实现了快速精确的环境温度响应 [100]，而源自*ddm1-2*的表观遗传重组自交系在形态与盐胁迫可塑性方面表现出可遗传变异 [104]。现有摘要未涵盖作物与葡萄中可比的单细胞测量数据 [需补引: single-cell stochastic gene expression and cellular growth heterogeneity in crops and grapevine]。

## 59.7 用公开数据检验

### 59.7.1 数据

公开资源支持对代谢与表达噪声预测的直接检验。BiGG Models提供超过75个人工校正、标准化的基因组尺度代谢模型，连接基因组注释与外部数据库，并提供应用程序编程接口 [107]。在基因必需性基准方面，Keio突变体库在*Escherichia coli* K-12 BW25113中提供3,985株单基因框内缺失突变体以及303个候选必需基因 [64]，而*Saccharomyces cerevisiae*缺失库覆盖96%的注释开放阅读框，并带有用于平行适应度分析的分子条形码 [66]。单细胞噪声数据集包括*E. coli*中的全局单分子mRNA与蛋白质分析 [56] 以及*S. cerevisiae*中超过2,500种GFP标记蛋白质的流式细胞术数据 [58]。

### 59.7.2 工具

标准化软件套件支持代谢重建与模拟。COBRA Toolbox v.3.0提供MATLAB套件，用于质量控制重建、拓扑分析、菌株设计、可视化以及代谢组、转录组、蛋白质组与热化学数据的整合 [108]。COBRApy提供开源、面向对象的Python框架，支持并行处理并提供MATLAB接口 [109]。在自动化重建方面，CarveMe采用自上而下的方法从人工校正的通用模型构建单物种与微生物群落模型，并附带包含5,587个细菌模型的数据库 [110]。RAVEN 2.0支持基于MetaCyc与KEGG的从头重建及现有模型校正 [111]，与自下而上的重建流程形成互补 [112]。模型可直接从BiGG Models获取 [107]。

### 59.7.3 分析

检验基于约束的模型通常包括从BiGG Models加载校正重建至COBRA Toolbox v.3.0或COBRApy，设定特定培养基的吸收约束，模拟基因缺失或生长速率，并将预测结果与敲除筛选进行比较 [107, 108, 109]。转录组、蛋白质组与代谢组数据集可被整合以约束可行通量状态 [108, 109]。在表达噪声方面，对GFP标记酵母库的高通量流式细胞术可定量不同培养基下的蛋白质丰度与细胞间变异 [58]，但在单细胞成像与组学数据中将随机成分与确定性成分区分开来仍具挑战 [54]。

### 59.7.4 什么结果会推翻这一框架

若BiGG Models中的人工校正模型或CarveMe自动重建模型在限定培养基下系统性地误判底物利用或基因必需性，基于约束的预测即告失效 [107, 110]。由于COBRA框架依赖化学计量与物理化学约束，即便在整合转录组、蛋白质组与热化学数据后，预测通量与实测通量之间仍存在持续偏差，则表明存在缺失反应、未建模的调控机制或动力学瓶颈 [108, 109]。此类失效将有助于澄清基于约束的假设在何处失效，以及何处需要显式的动力学或调控建模。

## 59.8 近年新发现（2015–2026）

### 59.8.1 全细胞计算模型

2012年，一项针对人类病原体*Mycoplasma genitalium*的全细胞计算模型涵盖了所有已注释基因功能，并在广泛实验数据中得到验证 [3]。2015年至2026年间，全细胞建模扩展至最小合成细菌与*Escherichia coli*。针对JCVI-syn3A（基因组543 kbp、含493个基因、倍增时间105分钟），在1,000个细胞上求平均的DNA复制起始、复制、转录与翻译随机动力学模型预测平均复制起始时间与复制时间分别为8分钟和50分钟，且蛋白质与核糖体组分在一个细胞周期内近似翻倍 [113]。随后的JCVI-syn3A全动力学全细胞模型将冷冻电子断层扫描获得的细胞几何结构与核糖体分布整合进跨细胞周期的随机–确定性模拟中 [89]。该模型分析了氨基酸、核苷与离子主动运输的能量经济，揭示了涌现失衡如何减缓转录与翻译，并重现了mRNA半衰期分布、多次DNA复制事件以及实测倍增行为 [89]。

在*Escherichia coli*中，一个机理全细胞模型对来自数百个实验室、数千篇论文的异质数据集进行了交叉评估 [90]。尽管大多数数据彼此一致，模拟仍识别出诸如RNA聚合酶与核糖体产出不足以维持实测倍增时间等冲突，并指出对于某些必需蛋白，单个细胞生命周期内可能不发生任何RNA转录或翻译，其存活由稳定代谢物库维持 [90]。学界蓝图已勾勒出将全细胞模型扩展至人类细胞所需的测量技术、基于规则与多算法的方法及标准 [93, 94]。

![图 59.5](../figures/ch59/fig59_5_whole_cell_model_architecture.png)

**图 59.5. 全细胞计算模型的架构。** 模型输入（基因组注释、动力学参数与冷冻电子断层扫描细胞几何形态）驱动相互耦合的细胞子模型（DNA 复制、转录、翻译、代谢与转运以及细胞生长）；各子模型通过共享细胞状态实时交换更新，从而预测动态细胞状态、mRNA 与蛋白质库以及细胞周期与分裂 [3, 89, 90, 93, 94]。底部的跨实验室数据整合与冲突检测反馈回路用于识别不同实验室之间的参数矛盾（例如 RNA 聚合酶与核糖体产出同实测倍增时间之间的不一致），以反向修正输入与子模型 [90]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[3, 89, 90, 93, 94]。

### 59.8.2 最小基因组

界定细胞生命所需最小基因集的努力通过化学基因组合成与重编码取得了进展。从化学合成的1,079-kb *Mycoplasma mycoides* JCVI-syn1.0基因组出发，设计–构建–测试循环将基因组缩减至531 kb与473个基因，产生了可存活的最小细胞JCVI-syn3.0 [5]。JCVI-syn3.0保留了核心转录与翻译基因，但其473个基因中仍有149个——接近三分之一——功能未知 [5]。微流控恒化器观察揭示JCVI-syn3.0表现出不规则细胞形态，而回补19个基因形成的JCVI-syn3A（543 kbp，493个基因）恢复了与JCVI-syn1.0相似的形态 [92, 115]。这19个基因中的7个——包括*ftsZ*、*sepF*、一种底物未知的水解酶以及四种功能未知的膜相关蛋白——需要共同存在才能恢复正常形态 [115]。JCVI-syn3A的代谢重建（98%的酶促反应有注释或实验支持）与转座子诱变结果一致（马修斯相关系数0.59），并识别出30个功能不明确的必需基因 [92]。

平行研究拓展了最小与合成基因组学的范围。在*Mycoplasma pneumoniae*中，小开放阅读框（少于100个残基）是最常为必需的基因组组分（53%），其次为常规开放阅读框（49%），最小必需基因组占全基因组的33%（269,410 bp） [119]。利用*M. genitalium*全细胞模型进行的设计–模拟–测试循环预测了比JCVI-syn3.0更小的计算机模拟最小基因组 [91]。在最小化之外，全化学合成构建了一个在18,214个密码子处重编码为61密码子遗传密码的4兆碱基*Escherichia coli*基因组，从而允许删除先前必需的转运RNA [116]；对*Caulobacter crescentus*的化学重写（*C. eth-2.0*，785,701 bp）保留了432个必需基因的功能（81.5%），同时发现了27个内嵌非编码调控特征的基因 [117]；Sc2.0联盟完成了缩减近8%的合成*Saccharomyces cerevisiae*基因组设计 [118]（另见第 51 章与第 62 章）。

### 59.8.3 生命系统的信息处理

2005年，理论分析推广了化学感受论证以估算胞内生化信号传导的物理极限，并认为实验表现与接近这些极限一致 [17]。2015年至2026年间，信息论框架被用于直接测量生物网络中的信息流，并检验生命系统是否在从蛋白质序列家族到鸟群的多个尺度上优化信息的获取与表征 [8]。

近期理论进一步刻画了时间与空间感知的物理极限。针对随时间变化的化学浓度，一项关于典型感知系统的无参数理论推导出两条设计原理：由输入统计特性与受体数量决定的最优积分时间，以及独立浓度测量次数同时等于储存这些测量的读出分子数量与可靠储存所需热力学功的资源匹配条件 [126]。将该理论应用于*Escherichia coli*趋化性表明，其积分时间不仅对感知浅梯度是最优的，而且是在其中导航所必需的 [126]。针对空间梯度感知——即生物系统比较不同边缘的化学浓度以确定运动方向——理论分析定量了空间通信噪声如何与测量噪声叠加从而限制方向精度，并提出了提高精度的机制 [127]。总体而言，这些研究将细胞感知视为受物理约束的信息处理问题，但跨多种信号通路的直接实验检验仍然有限 [8, 126, 127]。

## 59.9 常见错误

- **将基序过表达等同于适应的证明。** 基序出现频率高于随机网络 [16, 18]，但遗传漂变、突变与重组等非适应性过程也能产生类似拓扑 [74]，且缺乏动力学参数时仅凭连接方式无法决定动力学功能 [75]。
- **假设表达噪声总是有害或总是适应性的。** 酵母必需基因的噪声似乎受到选择最小化 [82, 83]，但随机变异性在酵母与细菌的急性胁迫或波动环境中可带来存活优势 [32, 39, 88]。
- **将*E. coli*中的通量平衡准确率等同于真核可预测性。** 基于约束的模型在限定培养基下对*E. coli*基因必需性达到高准确率 [71]，但化学计量模型省略了酶动力学 [98]，且将全细胞动力学模型扩展至人类细胞尚未实现 [93, 94]。
- **将最小基因组视为普适或已完全理解的基因集。** JCVI-syn3.0（473个基因）是为实验室生长条件设计的，且仍包含149个功能未知的基因 [5]。
- **假设四分之三次幂代谢标度是普适物理定律。** 分形网络模型推导出3/4次幂定律 [7]，但对127个种间指数的元分析与对数–对数曲率分析显示跨类群与跨代谢状态存在系统变异 [142, 143, 145]。

## 59.10 未解决的问题

### 59.10.1 网络基序是适应吗？

重复出现的网络基序究竟是针对特定动力学功能的自然选择产物，还是非适应性网络增长的副产物，目前仍未解决。在*Escherichia coli*中的实验表明，特定基序——负自调控以及相干或非相干前馈环——在体内执行预测的动力学 [2, 24, 25, 26]，且模拟显示模块化变化目标可驱动模块化与基序的自发演化 [76]。然而，群体遗传学分析认为，迄今尚无任何遗传网络适应性起源的正式证明，漂变、突变与重组可产生转录网络的许多定性特征 [74]。对*Saccharomyces cerevisiae*双扇基序的建模进一步表明，在合理参数范围内结构本身并不能决定功能 [75]。将群体遗传学零模型与近缘物种间基序动力学的实测相结合的比较研究，或许有助于澄清究竟是自然选择还是中性网络增长解释了基序富集。

### 59.10.2 噪声是否受选择？

基因表达噪声在多大程度上受自然选择塑造——无论是为了最小化波动还是利用异质性——仍是开放问题 [4, 30, 54]。在*Saccharomyces cerevisiae*中，必需基因与多蛋白复合物亚基表现出较低的估算噪声 [83]，而将天然多态性与*TDH3*启动子中的236个点突变进行比较，提供了针对噪声的选择约束序列变异的直接证据 [81]。对*TDH3*变体的适应度测定表明，增加噪声究竟有害还是有益取决于平均表达水平与适应度最优值之间的距离 [133]。微小RNA可缓冲蛋白质变异性 [134]，而酵母启动子突变主要改变爆发频率而非爆发大小 [135]。相反，随机切换在波动环境中可提高适应度 [31, 32, 33]。然而，在单细胞数据中区分随机与确定性变异依然困难 [54]，直接的突变–选择检验覆盖的位点也极少 [81]。将噪声突变的实验适应度景观扩展至更多基因、生物体与自然环境，或许有助于澄清自然选择在多大范围内作用于噪声。

### 59.10.3 细胞是否接近信息处理的物理极限？

细胞在感知与信号传导中是否普遍运行于物理与信息论极限附近，目前仍无定论 [8]。早期化学感受理论表明*Escherichia coli*的趋化灵敏度接近分子计数波动所设定的极限 [136]，后续研究认为*E. coli*趋化性遵循最优资源分配 [137]、接近适应的热力学最小值 [138]，并对浅梯度采用了最优积分时间 [126]。在*Drosophila*胚胎中，Bicoid与四种模式形成蛋白显示约10%的精度与近最优位置信息编码 [55, 57]。相比之下，对肿瘤坏死因子信号传导 [131] 以及大鼠嗜铬细胞瘤细胞中生长因子信号传导 [130] 的单细胞测量发现，受上游瓶颈限制，信道容量仅为约1比特——仅够二元决策，尽管ERK、钙离子与NF-κB通路中的时间动力学可缓解外源噪声 [128]。反馈抑制噪声的代价也极其高昂 [34]，且空间通信噪声限制了梯度感知 [127]。在更多通路中测量信息容量与能量成本并将其与适应度联系起来，或许有助于解决细胞究竟多常接近物理极限的问题。

### 59.10.4 标度律能否统一？

代谢与生态标度律能否统一于单一机理框架之下，目前仍存在争议（另见第 44 章）。分形分支网络模型推导出3/4次幂代谢标度 [7, 46]，并将其推广至生活史性状、群体动态与生态系统过程 [6, 45]；替代性输运网络模型则无需分形即可从连通性与流速匹配导出四分之三次幂标度 [44, 47]。其他框架引入了化学渗透能量转导与量子统计 [144]、细菌组成与物理空间限制 [139]，或捕食者–猎物群落的生物量标度 [140]。然而，对127个种间指数的元分析发现了恒温与变温动物之间以及不同代谢状态之间的显著异质性 [143]，对数–对数分析揭示了凸曲率而非纯幂律 [142]，且综述记录了广泛变异，认为跨2/3至1斜率的代谢水平边界假说能更好地描述这些变异 [141, 145]。在涵盖单细胞生物、植物与动物的系统发育结构化数据集上同时检验竞争模型——包括斜率变异与曲率——或许有助于澄清统一理论是否可行。

## 参考文献

[2] Alon U (2007) Network motifs: theory and experimental approaches. *Nature Reviews Genetics* 8:450-461. https://doi.org/10.1038/nrg2102
[3] Karr JR, Sanghvi JC, Macklin DN, et al. (2012) A Whole-Cell Computational Model Predicts Phenotype from Genotype. *Cell* 150:389-401. https://doi.org/10.1016/j.cell.2012.05.044
[4] Raj A, van Oudenaarden A (2008) Nature, Nurture, or Chance: Stochastic Gene Expression and Its Consequences. *Cell* 135:216-226. https://doi.org/10.1016/j.cell.2008.09.050
[5] Hutchison CA, Chuang RY, Noskov VN, et al. (2016) Design and synthesis of a minimal bacterial genome. *Science* 351:aad6253. https://doi.org/10.1126/science.aad6253
[6] Brown JH, Gillooly JF, Allen AP, et al. (2004) TOWARD A METABOLIC THEORY OF ECOLOGY. *Ecology* 85:1771-1789. https://doi.org/10.1890/03-9000
[7] West GB, Brown JH, Enquist BJ (1997) A General Model for the Origin of Allometric Scaling Laws in Biology. *Science* 276:122-126. https://doi.org/10.1126/science.276.5309.122
[8] Tkačik G, Bialek W (2016) Information Processing in Living Systems. *Annual Review of Condensed Matter Physics* 7:89-117. https://doi.org/10.1146/annurev-conmatphys-031214-014803
[9] Elowitz MB, Leibler S (2000) A synthetic oscillatory network of transcriptional regulators. *Nature* 403:335-338. https://doi.org/10.1038/35002125
[10] Gardner TS, Cantor CR, Collins JJ (2000) Construction of a genetic toggle switch in Escherichia coli. *Nature* 403:339-342. https://doi.org/10.1038/35002131
[11] McAdams HH, Arkin A (1997) Stochastic mechanisms in gene expression. *Proceedings of the National Academy of Sciences* 94:814-819. https://doi.org/10.1073/pnas.94.3.814
[12] Savageau MA (1974) Comparison of classical and autogenous systems of regulation in inducible operons. *Nature* 252:546-549. https://doi.org/10.1038/252546a0
[13] Schaechter M, MaalOe O, Kjeldgaard NO (1958) Dependency on Medium and Temperature of Cell Size and Chemical Composition during Balanced Growth of Salmonella typhimurium. *Journal of General Microbiology* 19:592-606. https://doi.org/10.1099/00221287-19-3-592
[14] Monod J (1949) THE GROWTH OF BACTERIAL CULTURES. *Annual Review of Microbiology* 3:371-394. https://doi.org/10.1146/annurev.mi.03.100149.002103
[15] Kleiber M (1932) Body size and metabolism. *Hilgardia* 6:315-353. https://doi.org/10.3733/hilg.v06n11p315
[16] Shen-Orr SS, Milo R, Mangan S, et al. (2002) Network motifs in the transcriptional regulation network of Escherichia coli. *Nature Genetics* 31:64-68. https://doi.org/10.1038/ng881
[17] Bialek W, Setayeshgar S (2005) Physical limits to biochemical signaling. *Proceedings of the National Academy of Sciences* 102:10040-10045. https://doi.org/10.1073/pnas.0504321102
[18] Milo R, Shen-Orr S, Itzkovitz S, et al. (2002) Network Motifs: Simple Building Blocks of Complex Networks. *Science* 298:824-827. https://doi.org/10.1126/science.298.5594.824
[19] Dekel E, Alon U (2005) Optimality and evolutionary tuning of the expression level of a protein. *Nature* 436:588-592. https://doi.org/10.1038/nature03842
[20] Kitano H (2002) Systems Biology: A Brief Overview. *Science* 295:1662-1664. https://doi.org/10.1126/science.1069492
[21] Alon U, Surette MG, Barkai N, et al. (1999) Robustness in bacterial chemotaxis. *Nature* 397:168-171. https://doi.org/10.1038/16483
[22] Tomita M, Hashimoto K, Takahashi K, et al. (1999) E-CELL: software environment for whole-cell simulation. *Bioinformatics* 15:72-84. https://doi.org/10.1093/bioinformatics/15.1.72
[23] Arkin A, Ross J, McAdams HH (1998) Stochastic Kinetic Analysis of Developmental Pathway Bifurcation in Phage λ-Infected Escherichia coli Cells. *Genetics* 149:1633-1648. https://doi.org/10.1093/genetics/149.4.1633
[24] Mangan S, Itzkovitz S, Zaslaver A, et al. (2006) The Incoherent Feed-forward Loop Accelerates the Response-time of the gal System of Escherichia coli. *Journal of Molecular Biology* 356:1073-1081. https://doi.org/10.1016/j.jmb.2005.12.003
[25] Mangan S, Zaslaver A, Alon U (2003) The Coherent Feedforward Loop Serves as a Sign-sensitive Delay Element in Transcription Networks. *Journal of Molecular Biology* 334:197-204. https://doi.org/10.1016/j.jmb.2003.09.049
[26] Rosenfeld N, Elowitz MB, Alon U (2002) Negative Autoregulation Speeds the Response Times of Transcription Networks. *Journal of Molecular Biology* 323:785-793. https://doi.org/10.1016/s0022-2836(02)00994-4
[27] Becskei A, Serrano L (2000) Engineering stability in gene networks by autoregulation. *Nature* 405:590-593. https://doi.org/10.1038/35014651
[28] Barkai N, Leibler S (1997) Robustness in simple biochemical networks. *Nature* 387:913-917. https://doi.org/10.1038/43199
[29] Yi TM, Huang Y, Simon MI, et al. (2000) Robust perfect adaptation in bacterial chemotaxis through integral feedback control. *Proceedings of the National Academy of Sciences* 97:4649-4653. https://doi.org/10.1073/pnas.97.9.4649
[30] Ackermann M (2015) A functional perspective on phenotypic heterogeneity in microorganisms. *Nature Reviews Microbiology* 13:497-508. https://doi.org/10.1038/nrmicro3491
[31] Eldar A, Elowitz MB (2010) Functional roles for noise in genetic circuits. *Nature* 467:167-173. https://doi.org/10.1038/nature09326
[32] Acar M, Mettetal JT, van Oudenaarden A (2008) Stochastic switching as a survival strategy in fluctuating environments. *Nature Genetics* 40:471-475. https://doi.org/10.1038/ng.110
[33] Kussell E, Leibler S (2005) Phenotypic Diversity, Population Growth, and Information in Fluctuating Environments. *Science* 309:2075-2078. https://doi.org/10.1126/science.1114383
[34] Lestas I, Vinnicombe G, Paulsson J (2010) Fundamental limits on the suppression of molecular fluctuations. *Nature* 467:174-178. https://doi.org/10.1038/nature09333
[37] Raser JM, O’Shea EK (2004) Control of Stochasticity in Eukaryotic Gene Expression. *Science* 304:1811-1814. https://doi.org/10.1126/science.1098641
[39] Balaban NQ, Merrin J, Chait R, et al. (2004) Bacterial Persistence as a Phenotypic Switch. *Science* 305:1622-1625. https://doi.org/10.1126/science.1099390
[40] Blake WJ, KÆrn M, Cantor CR, et al. (2003) Noise in eukaryotic gene expression. *Nature* 422:633-637. https://doi.org/10.1038/nature01546
[41] Basan M, Hui S, Okano H, et al. (2015) Overflow metabolism in Escherichia coli results from efficient proteome allocation. *Nature* 528:99-104. https://doi.org/10.1038/nature15765
[42] Scott M, Klumpp S, Mateescu EM, et al. (2014) Emergence of robust growth laws from optimal regulation of ribosome synthesis. *Molecular Systems Biology* 10:747. https://doi.org/10.15252/msb.20145379
[43] Scott M, Gunderson CW, Mateescu EM, et al. (2010) Interdependence of Cell Growth and Gene Expression: Origins and Consequences. *Science* 330:1099-1102. https://doi.org/10.1126/science.1192588
[44] Banavar JR, Moses ME, Brown JH, et al. (2010) A general basis for quarter-power scaling in animals. *Proceedings of the National Academy of Sciences* 107:15816-15820. https://doi.org/10.1073/pnas.1009974107
[45] Savage VM, Gillooly JF, Brown JH, et al. (2004) Effects of Body Size and Temperature on Population Growth. *The American Naturalist* 163:429-441. https://doi.org/10.1086/381872
[46] West GB, Brown JH, Enquist BJ (1999) The Fourth Dimension of Life: Fractal Geometry and Allometric Scaling of Organisms. *Science* 284:1677-1679. https://doi.org/10.1126/science.284.5420.1677
[47] Banavar JR, Maritan A, Rinaldo A (1999) Size and form in efficient transportation networks. *Nature* 399:130-132. https://doi.org/10.1038/20144
[48] Hui S, Silverman JM, Chen SS, et al. (2015) Quantitative proteomic analysis reveals a simple strategy of global resource allocation in bacteria. *Molecular Systems Biology* 11:784. https://doi.org/10.15252/msb.20145697
[49] Maitra A, Dill KA (2015) Bacterial growth laws reflect the evolutionary importance of energy efficiency. *Proceedings of the National Academy of Sciences* 112:406-411. https://doi.org/10.1073/pnas.1421138111
[50] Bashor CJ, Patel N, Choubey S, et al. (2019) Complex signal processing in synthetic gene circuits using cooperative regulatory assemblies. *Science* 364:593-597. https://doi.org/10.1126/science.aau8287
[52] Hasty J, McMillen D, Collins JJ (2002) Engineered gene circuits. *Nature* 420:224-230. https://doi.org/10.1038/nature01257
[53] Kalir S, McClure J, Pabbaraju K, et al. (2001) Ordering Genes in a Flagella Pathway by Analysis of Expression Kinetics from Living Bacteria. *Science* 292:2080-2083. https://doi.org/10.1126/science.1058758
[54] Eling N, Morgan MD, Marioni JC (2019) Challenges in measuring and understanding biological noise. *Nature Reviews Genetics* 20:536-548. https://doi.org/10.1038/s41576-019-0130-6
[55] Dubuis JO, Tkačik G, Wieschaus EF, et al. (2013) Positional information, in bits. *Proceedings of the National Academy of Sciences* 110:16301-16308. https://doi.org/10.1073/pnas.1315642110
[56] Taniguchi Y, Choi PJ, Li GW, et al. (2010) Quantifying E. coli Proteome and Transcriptome with Single-Molecule Sensitivity in Single Cells. *Science* 329:533-538. https://doi.org/10.1126/science.1188308
[57] Gregor T, Tank DW, Wieschaus EF, et al. (2007) Probing the Limits to Positional Information. *Cell* 130:153-164. https://doi.org/10.1016/j.cell.2007.05.025
[58] Newman JRS, Ghaemmaghami S, Ihmels J, et al. (2006) Single-cell proteomic analysis of S. cerevisiae reveals the architecture of biological noise. *Nature* 441:840-846. https://doi.org/10.1038/nature04785
[59] Bar-Even A, Paulsson J, Maheshri N, et al. (2006) Noise in protein expression scales with natural protein abundance. *Nature Genetics* 38:636-643. https://doi.org/10.1038/ng1807
[60] Ozbudak EM, Thattai M, Kurtser I, et al. (2002) Regulation of noise in the expression of a single gene. *Nature Genetics* 31:69-73. https://doi.org/10.1038/ng869
[61] Swain PS, Elowitz MB, Siggia ED (2002) Intrinsic and extrinsic contributions to stochasticity in gene expression. *Proceedings of the National Academy of Sciences* 99:12795-12800. https://doi.org/10.1073/pnas.162041399
[62] Bordbar A, Monk JM, King ZA, et al. (2014) Constraint-based models predict metabolic and associated cellular functions. *Nature Reviews Genetics* 15:107-120. https://doi.org/10.1038/nrg3643
[64] Baba T, Ara T, Hasegawa M, et al. (2006) Construction of Escherichia coli K‐12 in‐frame, single‐gene knockout mutants: the Keio collection. *Molecular Systems Biology* 2:2006.0008. https://doi.org/10.1038/msb4100050
[65] Price ND, Reed JL, Palsson BØ (2004) Genome-scale models of microbial cells: evaluating the consequences of constraints. *Nature Reviews Microbiology* 2:886-897. https://doi.org/10.1038/nrmicro1023
[66] Giaever G, Chu AM, Ni L, et al. (2002) Functional profiling of the Saccharomyces cerevisiae genome. *Nature* 418:387-391. https://doi.org/10.1038/nature00935
[67] Orth JD, Conrad TM, Na J, et al. (2011) A comprehensive genome‐scale reconstruction of Escherichia coli metabolism—2011. *Molecular Systems Biology* 7:535. https://doi.org/10.1038/msb.2011.65
[69] Feist AM, Henry CS, Reed JL, et al. (2007) A genome‐scale metabolic reconstruction for Escherichia coli K‐12 MG1655 that accounts for 1260 ORFs and thermodynamic information. *Molecular Systems Biology* 3:121. https://doi.org/10.1038/msb4100155
[71] Joyce AR, Reed JL, White A, et al. (2006) Experimental and Computational Assessment of Conditionally Essential Genes in Escherichia coli. *Journal of Bacteriology* 188:8259-8271. https://doi.org/10.1128/jb.00740-06
[72] Price ND, Papin JA, Schilling CH, et al. (2003) Genome-scale microbial in silico models: the constraints-based approach. *Trends in Biotechnology* 21:162-169. https://doi.org/10.1016/s0167-7799(03)00030-1
[73] Ibarra RU, Edwards JS, Palsson BO (2002) Escherichia coli K-12 undergoes adaptive evolution to achieve in silico predicted optimal growth. *Nature* 420:186-189. https://doi.org/10.1038/nature01149
[74] Lynch M (2007) The evolution of genetic networks by non-adaptive processes. *Nature Reviews Genetics* 8:803-813. https://doi.org/10.1038/nrg2192
[75] Ingram PJ, Stumpf MP, Stark J (2006) Network motifs: structure does not determine function. *BMC Genomics* 7:108. https://doi.org/10.1186/1471-2164-7-108
[76] Kashtan N, Alon U (2005) Spontaneous evolution of modularity and network motifs. *Proceedings of the National Academy of Sciences* 102:13773-13778. https://doi.org/10.1073/pnas.0503610102
[77] Payne JL, Wagner A (2013) Constraint and Contingency in Multifunctional Gene Regulatory Circuits. *PLoS Computational Biology* 9:e1003071. https://doi.org/10.1371/journal.pcbi.1003071
[78] Mazurie A, Bonchev D, Schwikowski B, et al. (2010) Evolution of metabolic network organization. *BMC Systems Biology* 4:59. https://doi.org/10.1186/1752-0509-4-59
[79] Kashtan N, Noor E, Alon U (2007) Varying environments can speed up evolution. *Proceedings of the National Academy of Sciences* 104:13711-13716. https://doi.org/10.1073/pnas.0611630104
[80] Kitano H (2004) Biological robustness. *Nature Reviews Genetics* 5:826-837. https://doi.org/10.1038/nrg1471
[81] Metzger BPH, Yuan DC, Gruber JD, et al. (2015) Selection on noise constrains variation in a eukaryotic promoter. *Nature* 521:344-347. https://doi.org/10.1038/nature14244
[82] Lehner B (2008) Selection to minimise noise in living systems and its implications for the evolution of gene expression. *Molecular Systems Biology* 4:170. https://doi.org/10.1038/msb.2008.11
[83] Fraser HB, Hirsh AE, Giaever G, et al. (2004) Noise Minimization in Eukaryotic Gene Expression. *PLoS Biology* 2:e137. https://doi.org/10.1371/journal.pbio.0020137
[84] Arnoldini M, Vizcarra IA, Peña-Miller R, et al. (2014) Bistable Expression of Virulence Genes in Salmonella Leads to the Formation of an Antibiotic-Tolerant Subpopulation. *PLoS Biology* 12:e1001928. https://doi.org/10.1371/journal.pbio.1001928
[85] Levy SF, Ziv N, Siegal ML (2012) Bet Hedging in Yeast by Heterogeneous, Age-Correlated Expression of a Stress Protectant. *PLoS Biology* 10:e1001325. https://doi.org/10.1371/journal.pbio.1001325
[86] Ackermann M, Stecher B, Freed NE, et al. (2008) Self-destructive cooperation mediated by phenotypic noise. *Nature* 454:987-990. https://doi.org/10.1038/nature07067
[87] Veening JW, Stewart EJ, Berngruber TW, et al. (2008) Bet-hedging and epigenetic inheritance in bacterial cell development. *Proceedings of the National Academy of Sciences* 105:4393-4398. https://doi.org/10.1073/pnas.0700463105
[88] Blake WJ, Balázsi G, Kohanski MA, et al. (2006) Phenotypic Consequences of Promoter-Mediated Transcriptional Noise. *Molecular Cell* 24:853-865. https://doi.org/10.1016/j.molcel.2006.11.003
[89] Thornburg ZR, Bianchi DM, Brier TA, et al. (2022) Fundamental behaviors emerge from simulations of a living minimal cell. *Cell* 185:345-360.e28. https://doi.org/10.1016/j.cell.2021.12.025
[90] Macklin DN, Ahn-Horst TA, Choi H, et al. (2020) Simultaneous cross-evaluation of heterogeneous E. coli datasets via mechanistic simulation. *Science* 369:eaav3751. https://doi.org/10.1126/science.aav3751
[91] Rees-Garbutt J, Chalkley O, Landon S, et al. (2020) Designing minimal genomes using whole-cell models. *Nature Communications* 11:836. https://doi.org/10.1038/s41467-020-14545-0
[92] Breuer M, Earnest EE, Merryman C, et al. (2019) Essential metabolism for a minimal cell. *eLife* 8:e36842. https://doi.org/10.7554/elife.36842
[93] Goldberg AP, Szigeti B, Chew YH, et al. (2018) Emerging whole-cell modeling principles and methods. *Current Opinion in Biotechnology* 51:97-102. https://doi.org/10.1016/j.copbio.2017.12.013
[94] Szigeti B, Roth YD, Sekar JAP, et al. (2018) A blueprint for human whole-cell modeling. *Current Opinion in Systems Biology* 7:8-15. https://doi.org/10.1016/j.coisb.2017.10.005
[95] Glass JI, Assad-Garcia N, Alperovich N, et al. (2006) Essential genes of a minimal bacterium. *Proceedings of the National Academy of Sciences* 103:425-430. https://doi.org/10.1073/pnas.0510013103
[97] Lerman JA, Hyduke DR, Latif H, et al. (2012) In silico method for modelling metabolism and gene product expression at genome scale. *Nature Communications* 3:929. https://doi.org/10.1038/ncomms1928
[98] Adadi R, Volkmer B, Milo R, et al. (2012) Prediction of Microbial Growth Rate versus Biomass Yield by a Metabolic Network with Kinetic Parameters. *PLoS Computational Biology* 8:e1002575. https://doi.org/10.1371/journal.pcbi.1002575
[99] Hong L, Dumond M, Zhu M, et al. (2018) Heterogeneity and Robustness in Plant Morphogenesis: From Cells to Organs. *Annual Review of Plant Biology* 69:469-495. https://doi.org/10.1146/annurev-arplant-042817-040517
[100] Cortijo S, Charoensawan V, Brestovitsky A, et al. (2017) Transcriptional Regulation of the Ambient Temperature Response by H2A.Z Nucleosomes and HSF1 Transcription Factors in Arabidopsis. *Molecular Plant* 10:1258-1273. https://doi.org/10.1016/j.molp.2017.08.014
[101] Hong L, Dumond M, Tsugawa S, et al. (2016) Variable Cell Growth Yields Reproducible Organ Development through Spatiotemporal Averaging. *Developmental Cell* 38:15-32. https://doi.org/10.1016/j.devcel.2016.06.016
[102] Hervieux N, Dumond M, Sapala A, et al. (2016) A Mechanical Feedback Restricts Sepal Growth and Shape in Arabidopsis. *Current Biology* 26:1019-1028. https://doi.org/10.1016/j.cub.2016.03.004
[103] Abley K, Sauret-Güeto S, Marée AF, et al. (2016) Formation of polarity convergences underlying shoot outgrowths. *eLife* 5:e18165. https://doi.org/10.7554/elife.18165
[104] Kooke R, Johannes F, Wardenaar R, et al. (2015) Epigenetic Basis of Morphological Variation and Phenotypic Plasticity in Arabidopsis thaliana. *The Plant Cell* 27:337-348. https://doi.org/10.1105/tpc.114.133025
[105] Meyer HM, Roeder AHK (2014) Stochasticity in plant cellular growth and patterning. *Frontiers in Plant Science* 5:420. https://doi.org/10.3389/fpls.2014.00420
[106] Uyttewaal M, Burian A, Alim K, et al. (2012) Mechanical Stress Acts via Katanin to Amplify Differences in Growth Rate between Adjacent Cells in Arabidopsis. *Cell* 149:439-451. https://doi.org/10.1016/j.cell.2012.02.048
[107] King ZA, Lu J, Dräger A, et al. (2016) BiGG Models: A platform for integrating, standardizing and sharing genome-scale models. *Nucleic Acids Research* 44:D515-D522. https://doi.org/10.1093/nar/gkv1049
[108] Heirendt L, Arreckx S, Pfau T, et al. (2019) Creation and analysis of biochemical constraint-based models using the COBRA Toolbox v.3.0. *Nature Protocols* 14:639-702. https://doi.org/10.1038/s41596-018-0098-2
[109] Ebrahim A, Lerman JA, Palsson BO, et al. (2013) COBRApy: COnstraints-Based Reconstruction and Analysis for Python. *BMC Systems Biology* 7:74. https://doi.org/10.1186/1752-0509-7-74
[110] Machado D, Andrejev S, Tramontano M, et al. (2018) Fast automated reconstruction of genome-scale metabolic models for microbial species and communities. *Nucleic Acids Research* 46:7542-7553. https://doi.org/10.1093/nar/gky537
[111] Wang H, Marcišauskas S, Sánchez BJ, et al. (2018) RAVEN 2.0: A versatile toolbox for metabolic network reconstruction and a case study on Streptomyces coelicolor. *PLOS Computational Biology* 14:e1006541. https://doi.org/10.1371/journal.pcbi.1006541
[112] Thiele I, Palsson BØ (2010) A protocol for generating a high-quality genome-scale metabolic reconstruction. *Nature Protocols* 5:93-121. https://doi.org/10.1038/nprot.2009.203
[113] Thornburg ZR, Melo MCR, Bianchi D, et al. (2019) Kinetic Modeling of the Genetic Information Processes in a Minimal Cell. *Frontiers in Molecular Biosciences* 6:130. https://doi.org/10.3389/fmolb.2019.00130
[115] Pelletier JF, Sun L, Wise KS, et al. (2021) Genetic requirements for cell division in a genomically minimal cell. *Cell* 184:2430-2440.e16. https://doi.org/10.1016/j.cell.2021.03.008
[116] Fredens J, Wang K, de la Torre D, et al. (2019) Total synthesis of Escherichia coli with a recoded genome. *Nature* 569:514-518. https://doi.org/10.1038/s41586-019-1192-5
[117] Venetz JE, Del Medico L, Wölfle A, et al. (2019) Chemical synthesis rewriting of a bacterial genome to achieve design flexibility and biological functionality. *Proceedings of the National Academy of Sciences* 116:8070-8079. https://doi.org/10.1073/pnas.1818259116
[118] Richardson SM, Mitchell LA, Stracquadanio G, et al. (2017) Design of a synthetic yeast genome. *Science* 355:1040-1044. https://doi.org/10.1126/science.aaf4557
[119] Lluch‐Senar M, Delgado J, Chen W, et al. (2015) Defining a minimal cell: essentiality of small ORFs and ncRNAs in a genome‐reduced bacterium. *Molecular Systems Biology* 11:780. https://doi.org/10.15252/msb.20145558
[126] Malaguti G, ten Wolde PR (2021) Theory for the optimal detection of time-varying signals in cellular sensing systems. *eLife* 10:e62574. https://doi.org/10.7554/elife.62574
[127] Mugler A, Levchenko A, Nemenman I (2016) Limits to the precision of gradient sensing with spatial communication and temporal integration. *Proceedings of the National Academy of Sciences* 113:E689-E695. https://doi.org/10.1073/pnas.1509597112
[128] Selimkhanov J, Taylor B, Yao J, et al. (2014) Accurate information transmission through dynamic biochemical signaling networks. *Science* 346:1370-1373. https://doi.org/10.1126/science.1254933
[130] Uda S, Saito TH, Kudo T, et al. (2013) Robustness and Compensation of Information Transmission of Signaling Pathways. *Science* 341:558-561. https://doi.org/10.1126/science.1234511
[131] Cheong R, Rhee A, Wang CJ, et al. (2011) Information Transduction Capacity of Noisy Biochemical Signaling Networks. *Science* 334:354-358. https://doi.org/10.1126/science.1204553
[133] Duveau F, Hodgins-Davis A, Metzger BP, et al. (2018) Fitness effects of altering gene expression noise in Saccharomyces cerevisiae. *eLife* 7:e37272. https://doi.org/10.7554/elife.37272
[134] Schmiedel JM, Klemm SL, Zheng Y, et al. (2015) MicroRNA control of protein expression noise. *Science* 348:128-132. https://doi.org/10.1126/science.aaa1738
[135] Hornung G, Bar-Ziv R, Rosin D, et al. (2012) Noise–mean relationship in mutated promoters. *Genome Research* 22:2409-2417. https://doi.org/10.1101/gr.139378.112
[136] Berg HC, Purcell EM (1977) Physics of chemoreception. *Biophysical Journal* 20:193-219. https://doi.org/10.1016/s0006-3495(77)85544-6
[137] Govern CC, ten Wolde PR (2014) Optimal resource allocation in cellular sensing systems. *Proceedings of the National Academy of Sciences* 111:17486-17491. https://doi.org/10.1073/pnas.1411524111
[138] Sartori P, Granger L, Lee CF, et al. (2014) Thermodynamic Costs of Information Processing in Sensory Adaptation. *PLoS Computational Biology* 10:e1003974. https://doi.org/10.1371/journal.pcbi.1003974
[139] Kempes CP, Wang L, Amend JP, et al. (2016) Evolutionary tradeoffs in cellular composition across diverse bacteria. *The ISME Journal* 10:2145-2157. https://doi.org/10.1038/ismej.2016.21
[140] Hatton IA, McCann KS, Fryxell JM, et al. (2015) The predator-prey power law: Biomass scaling across terrestrial and aquatic biomes. *Science* 349:aac6284. https://doi.org/10.1126/science.aac6284
[141] Glazier DS (2010) A unifying explanation for diverse metabolic scaling in animals and plants. *Biological Reviews* 85:111-138. https://doi.org/10.1111/j.1469-185x.2009.00095.x
[142] Kolokotrones T, Van Savage , Deeds EJ, et al. (2010) Curvature in metabolic scaling. *Nature* 464:753-756. https://doi.org/10.1038/nature08920
[143] White CR, Cassey P, Blackburn TM (2007) ALLOMETRIC EXPONENTS DO NOT SUPPORT A UNIVERSAL METABOLIC ALLOMETRY. *Ecology* 88:315-323. https://doi.org/10.1890/05-1883
[144] Demetrius L (2006) The origin of allometric scaling laws in biology. *Journal of Theoretical Biology* 243:455-467. https://doi.org/10.1016/j.jtbi.2006.05.031
[145] Glazier DS (2005) Beyond the ‘3/4‐power law’: variation in the intra‐and interspecific scaling of metabolic rate in animals. *Biological Reviews* 80:611-662. https://doi.org/10.1017/s1464793105006834
