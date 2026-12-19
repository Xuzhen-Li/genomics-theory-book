# 第 8 章 连锁选择与 Lewontin 悖论

**地位：现象已验证；相对贡献与 Lewontin 悖论有争议。** 一个位点上的选择会降低连锁位点的中性多样性；多样性与重组率的正相关已在果蝇、人类、鸟类和植物中发现，背景选择和清除模型能预测基因组上多样性变化的很大一部分。有争议的是：在每个物种中背景选择和清除各占多少，以及连锁选择能否解释为什么物种间多样性的变化范围远小于群体大小的变化范围（Lewontin 悖论）。

本仓库相关条目：[background-selection](../../theories/background-selection/THEORY.md)、[hudson-kaplan-bgs-with-recombination](../../theories/hudson-kaplan-bgs-with-recombination/THEORY.md)、[nordborg-charlesworth-bgs-map](../../theories/nordborg-charlesworth-bgs-map/THEORY.md)、[hitchhiking-sweeps](../../theories/hitchhiking-sweeps/THEORY.md)、[genetic-draft](../../theories/genetic-draft/THEORY.md)、[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[begun-aquadro-recombination-diversity](../../theories/begun-aquadro-recombination-diversity/THEORY.md)。

## 8.1 内容与历史

### 8.1.1 理论的陈述

连锁选择是指：与受选择位点遗传连锁的位点上，中性多样性降低。两个经典过程产生这种降低。在搭便车中，有利等位基因频率上升，并带动同一染色体上的中性变异，因此连锁中性位点的平均杂合度下降，下降幅度随与选择位点的重组距离增大而减弱 [1]。Maynard Smith 和 Haigh 表明，在大群体中这一效应可能比随机固定更重要，或许能解释为什么不同大小群体的多态性差别小于预期 [1]。Kaplan、Hudson 和 Langley 用溯祖描述了这种搭便车对中性多态位点数的稳态效应，并预测在低交换区，强选择替代可大幅减少样本中的多态位点数 [2]。图 8.3a 用一个标准近似示意一次已完成的硬清除的空间足迹：剩余多样性随重组距离增加而回到中性基线，选择系数越大，低谷越宽。

第二个过程是背景选择。Charlesworth、Morgan 和 Charlesworth 表明，针对有害突变的选择也会降低连锁中性变异，因为新的中性变异只有在不带有害等位基因的配子中才能长期存在；他们称之为背景选择（BGS）[3]。对于无重组的随机交配群体，以及完全无性繁殖或自交的群体，他们推导了近似公式，其中降低幅度是该基因组片段有害突变总速率的指数函数，并用模拟表明，随着重组或异交增加，这一效应迅速减弱 [3]。中性等位基因频率的平稳分布也相应偏向稀有等位基因 [3]。Nordborg、Charlesworth 和 Charlesworth 推导了适用于任意遗传图谱和任意选择系数分布的 BGS 近似方程，只有在选择很弱且连锁很紧时才失效 [4]。该方程意味着，弱选择突变比强选择突变更有可能沿染色体响应局部重组率而产生变异的区域格局；染色体最末端的位点所受 BGS 效应小于更靠近中央的位点；在染色体少、图谱短的生物如 Drosophila 中，总体降低更可能较大，而在重组更高的物种如哺乳动物中则较小 [4]。

Hudson 和 Kaplan 推导了在有害突变和重组下期望中性多样性的解析表达式；在 *Drosophila melanogaster* 的第三染色体上，该表达式与着丝粒附近的低变异相吻合，而要吻合染色体末端的低变异，则需要假定远小于当时可用估计值的选择系数 [28]。通常称为 B 的量，是 BGS 下期望中性多样性与无连锁选择时期望多样性之比。图 8.2a 绘制了这一比值的一个常用近似。Charlesworth 推导了弱选择、完全连锁位点的公式：BGS 的大多数效应可通过将有效群体大小乘以无突变配子频率来预测，且 BGS 会提高轻微有害突变的固定速率并降低有利突变的固定速率 [29]。

第三个连锁过程是 Hill–Robertson 干扰。Hill 和 Robertson 表明，在有限群体中，当第二个连锁位点也受选择时，一个位点上的选择效率下降，因此连锁限制了选择响应 [5]。受选择位点之间的干扰，无论这些位点携带有害等位基因还是有利等位基因，都会降低选择效率，并降低连锁中性变异水平 [7]。严格意义上的背景选择假定大多数有害突变的效应足够大，其动态实际上是确定性的；在重组很少或没有重组的区域，受选择位点之间的干扰会使结果大幅偏离这些确定性预测 [7, 90]。

### 8.1.2 历史与关键论文

更早，Hill 和 Robertson 在小群体两连锁位点选择的模拟中表明，选择过程由 N·i·α、N·i·β 和 Nc 决定，因此连锁限制了选择响应 [5]。多样性–重组相关本身在 1990 年代的比较研究完成之前，就已在果蝇中得到记录。Hudson 综述了果蝇基因组低重组区低多态性的三种假说：中性突变率较低、有利替代引起的搭便车，以及背景选择 [89]。低重组区与基因组其他区域以相同速率分化，因此严格的中性突变率解释被排除；搭便车与数据的主要特征相容，背景选择可以产生一定降低，但单靠它不能解释当时观察到的一些极端情形，因此必须同时考虑搭便车和背景选择 [89]。Wiehe 和 Stephan 把反复搭便车当作两步稳态过程，其特征参数为 αv，即选择强度 α = 2Ns 与有利突变频率 v 的乘积，并根据中间到高重组区的 17 个 *D. melanogaster* 位点发现 αv 很可能大于 1.3 × 10^−8 [92]。

Gillespie 提出反复的清除对连锁位点的作用类似一种漂变（伪搭便车或遗传牵连），其溯祖带有多重合并，频率谱也不同 [6]。1995 年，Braverman 等的溯祖模拟表明，简单的反复搭便车预测出数值很大的负 Tajima’s D，而且它不足以解释分离位点减少但未向稀有变异偏斜的位点 [31]。Charlesworth 用背景选择模型预测 *D. melanogaster* 中染色体位置与 DNA 多样性的关系，发现观察到的许多特征，包括远端 X 染色体上的多样性梯度，以及第 4 染色体和主要染色体基部缺乏多样性，都可以由背景选择加以说明，尤其是在纳入转座元件的弱选择之后；部分位点上的差异则可能反映其他力量 [91]。Kim 和 Stephan 分析了一个三位点模型，其中搭便车发生在有害突变–选择平衡仍然存在的时候，并得出结论：在重组率很低的区域，平稳核苷酸多样性主要由搭便车决定，而在重组率高的区域，背景选择是主导力量 [93]。

2011 年，Neher 和 Shraiman 发现，在兼性异交群体中，如果异交和重组相对于适合度差异而言很罕见，遗传牵连的动态便无法用有效中性模型刻画，准中性等位基因的频率谱也会从 ν⁻¹ 变为 ν⁻² [35]。Charlesworth 后来的综述在背景选择提出二十年后回顾了这一理论，强调确定性 BGS 适用于重组频繁且选择较强的情形，而在重组很少或没有重组时，干扰占主导 [7, 90]。Cutter 和 Payseur 综述了连锁位点选择的基因组信号，以及这些信号在物种间的极端差异 [23]。Ellegren 和 Galtier 后来综述了遗传多样性的决定因素，把连锁选择视为对总体多样性以及基因组内多样性变化都有重要作用的因素，同时指出比较群体基因组学仍在寻求 Lewontin 悖论的解答 [87]。

## 8.2 预测

### 8.2.1 多样性跟随重组

在低重组、选择位点密集的区域，中性多样性应更低。在严格中性模型下，低重组区较低的突变率也会降低多样性，但也会降低物种间分化；搭便车和背景选择模型则预测多态性下降，而分化不必下降 [8, 89]。在背景选择下，弱选择突变比强选择突变更有可能沿染色体响应局部重组率而产生变异的区域格局 [4]。当选择位点密度变化时，更一般的预期是中性多样性取决于每单位重组图谱上的选择位点密度，因此基因组结构很重要：基因密度、重组率变异、染色体数目和图谱长度都进入预测 [4, 107]。图 8.2a 显示一种近似下的期望 B，图 8.3b 显示一条示意染色体：重组在着丝粒附近下降，B 跟随这一景观。

分化不受连锁选择影响这一经典陈述是有用的一阶近似，但并不完整。Phung、Huber 和 Lohmueller 发现，近缘物种之间的中性分化，例如人类与其他灵长类，与功能含量负相关、与人类重组率正相关；更远物种之间的中性分化，例如人类与啮齿类，与功能含量负相关、与灵长类背景选择估计正相关 [105]。在计入高突变 CpG 位点、GC 含量和偏向性基因转换之后，这些格局仍然存在；溯祖模型表明，即使祖先多态对分化的贡献很小，祖先群体中的背景选择仍能解释分化方差的很大一部分 [105]。因此，多样性–重组相关仍然需要分化对照，但分化与重组相关本身并不能说明重组具有致突变作用。

### 8.2.2 不同的足迹

BGS 降低多样性，频率谱轻度偏斜；清除留下局部低谷、高频衍生等位基因过多和长单倍型（图 8.2b 和图 8.3）。在反复部分清除下，对于给定的多样性降低幅度，频率谱的扭曲主要取决于受选择等位基因快速达到的频率，因此频繁的低频清除可以大幅降低多样性，同时使频率谱相对不受扰动 [36]。Kim 和 Stephan 的联合模型意味着，主导足迹可以沿染色体改变：在重组很低处，搭便车可以决定平稳多样性水平；在重组高处，背景选择可以占主导 [93]。图 8.3b 把一个局部清除低谷放在较温和的背景选择基线上，因此一条染色体可以同时显示跟随重组的宽谷和围绕选择位点的窄谷。

足迹还有两点复杂之处。第一，无重组位点上的强纯化选择本身就能以类似清除或群体扩张的方式扭曲频率谱 [75]。第二，在重组很低的区域，针对隐性有害变异的纯化选择可以产生关联超显性，即连锁中性位点上表观的杂合子优势，它对抗背景选择造成的多样性丢失 [106]。Gilbert、Pouyet、Excoffier 和 Peischl 建模了从背景选择到多位点关联超显性的转变，并在模拟中发现，这一过程提高低重组区多样性的幅度可以强于单位点模型先前的提示；他们鉴定出人类基因组中 22 个符合该模式的区域 [106]。因此，多样性格局既可以包含 BGS 低谷，也可以在关联超显性占主导处出现局部回升。

### 8.2.3 群体大小

如果连锁选择在大群体中更有效，它应压缩物种间多样性的范围，这是 Lewontin 悖论的一种候选解释。在简单中性模型下，中性位点的成对多样性随群体大小与突变率的乘积而标度，因此普查群体大小相差许多个数量级的物种，其多样性也应有类似差别 [86, 88]。Leffler 等汇编了 167 个真核物种的沉默位点核苷酸多样性，发现常染色体 π 从 *Lynx lynx* 的每碱基 0.01% 到 *Ciona savignyi* 的 8.01%，跨度约 800 倍，他们认为这很可能比普查群体大小的范围小数个数量级 [86]。Buffalo 后来把跨类群的测序 π 估计概括为约 0.01–10% [18]。图 8.4a 示意这一对照：中性多样性会随普查群体大小成比例上升，而观察到的范围保持狭窄。

搭便车解释所要求的不只是定性相关。Coop 对 Corbett-Detig 等结果的再分析认为，若要把连锁选择当作多样性范围狭窄的主要原因，它必须在大群体物种中以数量级的程度压过遗传漂变 [88]。在重组罕见的兼性异交群体中，Neher 和 Shraiman 发现中性固定时间随群体大小仅缓慢增加，并对 r/σ 比值高度敏感 [35]。遗传牵连模型同样预测，在快速适应的群体中，中性多样性仅微弱依赖于群体大小，却强烈依赖于适应速率 [73]。相比之下，背景选择模型在图谱长度和有害突变率固定时，一般仍使多样性与群体大小成比例，因此单靠它们不能把多样性与普查群体大小脱钩 [18]。图 8.4b 示意这一数量缺口：随普查群体大小仅适度上升的全基因组降低，包括已发表的一点——最大估计降低 70% 仍小于一个数量级——不足以在普查群体大小增长时把多样性维持在平坦水平 [88]。

### 8.2.4 选择效率

Hill–Robertson 干扰应降低低重组区的选择效率 [7]。在完全连锁位点的背景选择下，轻微有害突变的固定速率升高，而有利突变的固定速率降低 [29]。Haddrill 等比较了 *D. melanogaster* 和 *D. yakuba*，发现在没有交换的区域，非同义位点和长内含子的分化升高，密码子使用偏倚几乎消失，基因变长，这些都符合选择效率严重下降；他们在高、中、低交换率区域之间发现的差别很小，并提示即使很低频率的交换也可能足以维持选择效率 [96]。Campos 等后来发现，基因所经历的重组率与正选择和纯化选择的效率都呈正相关，而无交换区的多样性降低与无重组时的硬清除不相符 [99]。Castellano 等估计，Hill–Robertson 干扰使 *D. melanogaster* 编码基因组中约 27% 的适应性氨基酸替代未能发生，突变率低且基因稀疏区域的基因损失较小，突变率高且基因密集区域的基因损失较大 [100]。因此，选择效率和多样性是同一干扰的两个连锁预测：在重组罕见处，中性多态性和对选择的响应都应下降。

## 8.3 支持证据

### 8.3.1 果蝇

Begun 和 Aquadro 发现黑腹果蝇 20 个基因区的核苷酸多样性与重组率相关，而分化与重组率无关 [8]。他们把这一相关解释为与有利突变固定相关的搭便车相一致 [8]。Wiehe 和 Stephan 把反复搭便车模型拟合到中间和高重组区的 17 个位点，估计乘积 αv 很可能大于 1.3 × 10^−8 [92]。Andolfatto 在 *D. melanogaster* X 染色体的高重组区记录了同义多态性与蛋白质演化速率之间显著的负相关，在反复搭便车下把选择速率与强度的乘积估计为 λ2Ne s ≈ 3 × 10^−8，并推断约 50% 的分歧氨基酸由正选择固定，这意味着平均效应较弱，约为 2Ne s ≈ 40 [94]。Macpherson 等发现，在 *D. simulans* 高重组常染色体区域，非同义分化较高处中性多态性更低且更不均匀，他们把这种空间对应归因于强的反复清除，适应性替代速率约为每 3,000 代一次，许多适应的选择效应约为 1%，即使在这些高重组区，有效群体大小也降低约 15% [95]。Sattath 等在 *D. simulans* 中发现氨基酸替代周围有多样性低谷，而同义替代周围没有，并推断约 13% 的氨基酸替代引起选择清除，其中约 3% 的少数具有大效应，并造成了大部分多样性降低 [101]。

全基因组调查扩展了同一格局。Begun 等报告 *D. simulans* 染色体臂上多态性和分化有大规模起伏，并且 X 染色体上多态性显著更低、分化更快 [97]。Langley 等发现 *D. melanogaster* 常染色质臂上以及着丝粒和端粒附近，选择与连锁的相互作用证据很多，并且适应性非同义固定速率随交换率升高 [98]。Comeron 只用注释和重组率、不用多态数据构建了全基因组 BGS 图谱，发现 BGS 塑造了整个基因组的变异，包括长内含子和基因间区；该图谱解释了各染色体臂上多达 70% 的常染色体多样性变异，尺度为 100 kb [9]。Elyashiv 等从 125 个 *D. melanogaster* 品系联合推断了 BGS 和清除的参数；其图谱在 1 Mb 尺度上解释了多样性方差的 71%，并估计排除低重组区后全基因组平均降低 77–89%，同时指出推断的 π0 对有害突变率上限敏感 [10]。Campos 等得出结论：无交换区的多样性降低与单靠硬清除不相符，数据符合这些区域中的背景选择加干扰，以及有交换处背景选择、清除和过去扩张的联合效应 [99]。Castellano 等估计 Hill–Robertson 干扰使约 27% 的适应性氨基酸替代未能发生 [100]。Sella 等认为果蝇基因组的很大部分受纯化选择，物种间差异中很大一部分是适应性的 [11]。

### 8.3.2 人类

保守元件附近中性多样性降低，常染色体平均降低 19–26%，X 染色体降低 12–40% [12]。Cai 等发现，在重组较低、功能密度或分化较高的区域，中性多态性更低，并估计编码和调控位点上的选择使人类中性多态性在全基因组降低约 6%，在基因密集的一半基因组中降低 11% [102]。Lohmueller 等发现，平均次要等位基因频率和多样性在低重组区以及基因附近降低；模拟表明正选择或负选择都能产生这些相关，但非同义突变上强正选择且负选择很少的模型，预测出比数据更强的中性多样性与非同义分化负相关，作者因此认为，弱有害等位基因而非少数强正选择突变，解释了多样性–重组相关 [103]。Hernandez 等发现多样性在外显子和保守非编码区附近下降，符合反复清除的预期，但人类特有氨基酸替代周围的低谷并不比同义替代周围更深，表明在过去约 25 万年里，经典清除不是人类适应的主要方式 [104]。

BGS 模型解释了兆碱基尺度上约 60% 的多样性方差；加入清除并不改善拟合，相关有害突变约 80% 位于非外显子区 [13]。BGS 和偏向性基因转换合起来影响多达 95% 的人类变异 [14]。不过，在对 1000 Genomes Project 数据进行 BGS 校正后，Enard 等检出了正选择信号，这些信号与 ENCODE 预测的调控序列的相关性高于与氨基酸替代位置的相关性 [39]。Gilbert 等鉴定出 22 个人类区域，其中多样性在重组很低时再度上升，他们把这一模式解释为符合多位点关联超显性 [106]。Phung 等进一步表明，连锁选择可以在分化以及多样性上留下信号，因此人类–灵长类和人类–啮齿类比较并不能自动摆脱同一过程 [105]。因此，人类证据支持连锁选择在全基因组范围内降低中性多样性，在兆碱基尺度上背景选择是拟合更好的模式，同时仍未确定残余的精细尺度格局中有多少来自清除、偏向性基因转换或关联超显性 [13, 14, 106]。

### 8.3.3 跨物种

在 40 个专性有性真核生物中，Corbett-Detig 等利用多样性与重组的关系估计选择使连锁中性多样性降低了多少，发现普查群体越大的物种降低越多（图 8.1）[15]。他们把这一相关解释为自然选择约束中性多样性，并有助于说明为什么多样性不像简单中性模型预测的那样随群体大小标度 [15]。Coop 再分析了同一批估计，发现对这一数量结论的支持较弱：无连锁选择时的预测多样性仍接近观察到的多样性，最大估计全基因组降低为 70%，小于一个数量级 [88]。在这 40 个物种中，Coop 报告四重简并位点平均多样性在动物中为 0.1% 到 3.0%，在植物中为 0.012% 到 1.5%，而无连锁选择时的预测多样性在动物中为 0.12% 到 3.36%，在植物中为 0.012% 到 1.5% [88]。自交物种显示出最大的估计降低，Coop 指出这与其有效重组降低相一致 [88]。

Leffler 等此前已经表明，跨类群的沉默多样性相对于普查群体大小的可能范围而言处于狭窄区间，并讨论了连锁选择、突变率标度和近中性演化等候选解释，但没有把其中任何一种当作已经确立 [86]。Ellegren 和 Galtier 综述了比较群体基因组学证据：连锁选择既贡献于物种范围的多样性，也贡献于基因组内变异，而生活史有助于预测多样性 [87]。然而，在 76 个非模式动物转录组中，Romiguier 等未发现地理分布范围或入侵状态有可检出的效应，而亲代投资性状能预测多样性 [46]。因此，比较记录支持广泛存在的多样性–重组关系，以及估计的连锁选择效应在普查群体较大时往往更大，而这一关系能否在数量上解决 Lewontin 悖论仍然有争议 [15, 18, 88]。

### 8.3.4 鸟类

在四种姬鹟的 200 个基因组中，种内就出现了异质的分化景观，它由连锁选择和重组率变异塑造 [16]。Burri 认为长期连锁选择可在基因组扫描中模仿正选择的足迹 [17]。在跨越 5,000 万年的三个鸟类支系的 444 个基因组中，ρ、π、FST、PBS 和 dxy 在支系间彼此相关，这支持连锁选择具有不一定与适应和物种形成相关的作用 [51]。这些鸟类研究把 8.2.1 节的基因组内预测扩展到果蝇和人类之外：即使受选择位点本身不是物种形成扫描的目标，重组率变异和连锁选择也会组织多样性和分化景观 [16, 17, 51]。它们本身并不能把 Lewontin 悖论的某一数值份额划给连锁选择。

## 8.4 反面证据与难点

### 8.4.1 Lewontin 悖论不能单靠连锁选择解决

Buffalo 用 172 个后生动物类群的多样性和新估计的普查群体大小，发现多样性与普查大小显著相关，图谱长度与普查大小负相关，但表明即使连锁选择很强、很普遍，也不太可能解释多样性范围之窄 [18]。Buffalo 把 Lewontin 悖论当作这样一种观察：它已由等位酶数据提出，并用测序估计重述，即多样性只在狭窄范围内变化，而群体大小跨越数个数量级 [18, 86]。Charlesworth 和 Jensen 认为直接选择和搭便车不太可能足够，并强调群体大小变化：许多物种可能远未达到其普查大小所对应的高平衡多样性 [19]。Coop 的再分析从另一条路径得到相近的数量结论：即使 Corbett-Detig 等估计的最大全基因组降低 70%，也小于一个数量级，而要用连锁选择解决这一悖论，降低幅度需要跨越数个数量级 [88]。图 8.4 示意性地概括了这一论证。

群体大到天文数字的海洋藻类赫氏颗石藻是这一悖论的极端例子 [20]。在 44 对非模式动物物种中，适应性氨基酸替代比例与有效群体大小呈正相关，这看来归因于大群体中更高效的纯化选择，而非更快的适应性积累 [49]。Ellegren 和 Galtier 指出生活史可以预测多样性，这是关于有效群体大小相关因素的线索，还不是把多样性压缩到少数几个数量级的机制 [87]。合起来看，这些研究支持连锁选择在这一悖论中有真实但有限的作用：该过程降低多样性，并且在较大群体中降低可以更大，而普查群体大小与多样性之间数个数量级的缺口仍然存在 [18, 19, 88]。

### 8.4.2 区分不同模式

BGS 与搭便车之间的长期争论留下了基本问题，尤其是低重组区 [21]。Hudson 已经得出结论，果蝇的格局需要两个过程 [89]，Kim 和 Stephan 的联合模型则预测主导过程随重组率改变 [93]。Charlesworth 和 Jensen 强调了区分清除、BGS、关联超显性和 Hill–Robertson 干扰足迹的困难 [22]。不同物种的估计不同：清除在人类中贡献很小 [13]，在果蝇中却似乎很普遍 [10]。Lohmueller 等发现，弱有害等位基因可以解释人类多样性–重组相关，而不需要正选择 [103]，而果蝇研究继续发现氨基酸替代周围的多样性低谷，以及清除对联合图谱的贡献 [10, 94, 101]。在六个人类群体中应用机器学习发现了广泛软清除的证据 [41]，而理论和模拟则在人类、*Drosophila* 和 HIV 的三项软清除研究中发现了很高的假阳性率 [42]。关联超显性在重组最低的窗口中又增加一个混杂因素：即使连锁选择很强，多样性也可以上升 [106]。因此，只报告多样性低谷、或只报告多样性–重组相关的扫描，并不能确定产生它的选择模式 [21, 22, 93]。

### 8.4.3 物种差异

Cutter 和 Payseur 指出，多样性–重组相关的强度在物种间差异极大，并讨论了原因 [23]。在 34 个动物基因组和 28 个植物基因组中，寿命和繁殖体大小最能解释动物的同义多样性，而寿命和交配系统在植物中起主要作用 [48]。Slotte 综述了植物证据，并得出结论：与 Drosophila 相比，迄今研究过的许多植物基因组似乎主要受背景选择影响，而且许多植物并不表现重组率与中性多样性之间的经典相关 [107]。在 *Arabidopsis thaliana* 中，早期研究没有发现这种相关，而多态性与基因密度负相关；Slotte 认为，当重组与基因密度共变时，连锁选择可以表现为基因密度相关，而不是重组相关 [24, 107]。交配系统是植物特有的另一条轴：自交降低有效重组，并预期扩大每个选择位点的基因组作用范围 [107, 110]。Coop 的再分析同样发现自交物种的估计降低最大 [88]。因此，物种差异反映重组图谱、基因密度、交配系统、群体历史和选择模式的组合；在 Drosophila 中很强的相关，在自交植物中不必同样强，甚至不必以同样形式被检出 [23, 107]。

### 8.4.4 模型的局限

BGS 公式假设有害突变选择足够强；较弱的突变彼此干扰，此时标准近似会高估其效应 [4, 7]。Charlesworth 强调，在重组频繁处，确定性背景选择是良好近似，而重组很少或没有重组的区域需要干扰模型 [90]。Roze 表明，在部分自交群体中，当自交率很高且图谱长度中等到较长时，紧密连锁近似会低估背景选择，并推导了在有害突变率不太高时仍然准确的另一种近似 [110]。Elyashiv 等指出，他们对 *D. melanogaster* 中 π0 的估计对有害突变率上限敏感：加上这一上限后拟合只略差，而 π0 变化很大 [10]。Coop 指出，由多样性–重组曲线估计 π0，假定高重组区接近无连锁选择时的期望多样性；如果连锁选择在这些区域仍然占主导，π0 就会被低估 [88]。2015 年，近似贝叶斯模拟发现，忽略 BGS 可能显著偏倚群体历史推断，并指出简单的有效群体大小重标度能否作为充分校正缺乏彻底分析 [56]。Gilbert 等表明，背景选择最强的那些低重组区可以转入关联超显性区间，因此单调的 BGS 公式在图谱的极端低重组一端可能失效 [106]。

## 8.5 地位与理由

### 8.5.1 地位标签及其理由

**现象已验证；定量作用有争议。** 选择降低连锁中性多样性在所有研究充分的类群中都得到支持 [8, 9, 12, 15]，BGS 模型预测了人类基因组上多样性变化的很大部分 [13]。BGS 与清除的相对权重因物种而异 [10, 13]，而连锁选择单独看来不足以解释 Lewontin 悖论 [18, 19]。现象本身依据多样性–重组相关、由注释和重组预测多样性的图谱，以及功能位点附近多样性降低 [8, 9, 10, 12, 13, 102]。有争议的定量作用有两部分。在基因组内，人类和果蝇对背景选择之外清除的额外贡献给出不同答案 [10, 13, 103]。在物种之间，估计的降低在普查群体较大时更大，但再分析发现这些降低还差数个数量级，不足以把多样性压缩到观察到的范围 [15, 18, 88]。因此，地位标签把一个得到充分支持的过程与仍未确定的数量划分分开。

### 8.5.2 什么结果会改变判断

如果在重组率有变化的物种中，控制突变率和基因密度后多样性与重组不相关，这一现象的已验证地位就会受到挑战（8.7.4 节）。Kern 和 Hahn 论证，普遍存在的适应性变异否定了中性理论的普适性 [66]，而 Johri 等则论证，检验适应需要先为普遍存在的非适应性过程定义一个基线模型 [67]。同时，当前的连锁选择模型不太可能解释后生动物中多样性与普查群体大小的关系 [18]，而非平衡的群体大小变化可能促成 Lewontin 悖论 [19]。Coop 的再分析增加了一个具体的数量门槛：要用连锁选择说明这一悖论，估计的全基因组降低需要跨越数个数量级，而 Corbett-Detig 估计中的最大降低为 70% [88]。这意味着，要重新评定其定量作用，需要能够在跨类群尺度上联合分离连锁选择与群体历史的框架，并且报告多样性的绝对降低，而不只是物种内相关 [18, 19, 88]。

## 8.6 植物、作物与葡萄

### 8.6.1 拟南芥

基因组区域间的多态水平变化太大，不符合标准中性模型，并与基因密度负相关，符合连锁选择的预期 [24]。强烈自交降低有效重组，应使每个选择位点影响的区域变大。Slotte 综述了这一文献，并认为植物中连锁选择的信号常常不同于 Drosophila 的模式：许多植物缺少清楚的重组–多样性相关，背景选择显得比反复搭便车更突出，而当重组与基因密度共变时，基因密度与中性多样性的负相关可以成为可检出的信号 [107]。Slotte 用针对 *A. thaliana* 和 *A. lyrata* 参数化的 Hudson–Kaplan 背景选择计算发现，只要自交不完全且纯化选择不是极强，背景选择预期会产生基因密度负相关，并且这一信号在异交的 *A. lyrata* 中应更弱 [107]。Nordborg 等此前已经报告了 *A. thaliana* 中的基因密度相关 [24]。

后来的基因组资源使这类检验可以在更大样本量上进行，但它们本身并不构成连锁选择结果。Horton 等用 250K SNP 芯片对 1,307 份全球 *A. thaliana* 材料进行了基因分型，并发布了 RegMap 面板 [112]。1001 Genomes Consortium 报告了 1,135 份重测序自然自交系中的变异 [111]。Huber、Nordborg、Hermisson 和 Hellmann 分析了瑞典 *A. thaliana*，把群体历史近似为具有古老分裂和二次接触的两群体模型，并发现在纳入该群体历史之后，瑞典北部的清除信号仍强于南部，他们把这当作局部选择的证据 [113]。这项研究提醒人们，*A. thaliana* 中的清除扫描依赖于群体历史零模型；它并不是全基因组连锁选择的估计。

异交近缘种给出不同图景。Mattila 等研究了 *Capsella grandiflora* 和 *Arabidopsis lyrata*。重组率和其他基因组协变量解释了 *C. grandiflora* 中性多样性方差的 47%，以及 *A. lyrata* 的 11%；重组在两个物种中都有显著正效应，*C. grandiflora* 基因附近中性多样性降低，而 *A. lyrata* 中没有这种降低，符合近期瓶颈 [108]。Williamson 等测序了 13 个 *C. grandiflora* 基因组，发现编码区以及 5′ 和 3′ 非翻译区选择很强，并报告编码区和保守非编码区功能替代周围中性多样性降低，表明这些位点上有近期选择清除 [109]。Slotte 把 *C. grandiflora* 当作已报告反复搭便车的植物例子，该种的群体结构弱、有效群体大、连锁不平衡低 [107, 109]。Roze 推导了任意自交率和重组率下背景选择的表达式，并发现在高自交时，松散连锁的有害突变可以有可观贡献，因此当图谱并不短时，紧密连锁近似会低估这一效应 [110]。在超过 600 个 *Arabidopsis thaliana* 个体的数据中，Hämälä 和 Tiffin 提供了 GC 偏向性基因转换阻碍有害突变淘汰的证据 [59]。因此，拟南芥及其近缘种支持植物中的连锁选择，同时也表明自交、基因密度、群体历史和偏向性基因转换会改变信号的形式 [24, 107, 108, 110]。

### 8.6.2 玉米

基因内及附近的多样性格局几乎没有显示对有利氨基酸替代的选择；驯化瓶颈降低了纯化选择的效率，而现今的扩张又使年轻等位基因上的纯化选择变强，因此连锁选择的强度随群体历史变化 [25]。Beissinger 等估计玉米曾降至大刍草群体大小的约 5%，随后在驯化后迅速扩张，并把这段历史当作长期有效群体大小不能很好概括当前选择效率的原因 [25]。玉米结果属于本章，因为连锁选择不是固定的基因组常数：瓶颈降低 Ne，削弱纯化选择，并改变受选择位点压低连锁多样性的强度，而后来的扩张可以在年轻等位基因上恢复选择效率 [25]。向日葵提供了另一种作物对照。Liu 和 Burke 发现野生 *Helianthus annuus* 具有高核苷酸多样性，随机序列对预期差异约为 1/70 bp，栽培向日葵只保留了野生多样性的 40–50%，并且连锁不平衡在野生向日葵中于 200 bp 内衰减到可忽略水平，在栽培品种中则持续到约 1,100 bp [114]。这些数字描述驯化后的多样性和连锁不平衡；它们并不是连锁选择所移除多样性比例的估计。Mandel 等后来在栽培向日葵中发现连锁不平衡升高的岛，对应受选择性状所在区域，其中包括一个跨越约 25 cM 的分枝位点 [115]。Renaut 等发现 Helianthus 物种间的分化基因组岛与重组降低相关，并且岛的数目和大小不受种间基因流显著影响 [116]。这些作物研究合起来表明，驯化、重组和选择共同塑造多样性格局，同时仍未解决背景选择、清除和群体历史之间的划分 [25, 114, 115, 116]。

### 8.6.3 葡萄

栽培葡萄比野生葡萄携带更多杂合有害突变，部分原因是克隆繁殖掩护了隐性突变 [26]；来自野生葡萄的渐渗既带来适应性等位基因，也带来额外的有害负荷 [27]。在克隆作物中，只要品种一直被繁殖，选择位点就与其邻近位点保持连锁，因此受连锁选择影响的区域应比有性杂交得到的重组图谱所提示的更大。在 Chardonnay、Cabernet Sauvignon 和群体样本中，Zhou 等发现针对结构变异存在强纯化选择，但结构变异仍在克隆繁殖的葡萄谱系中以隐性杂合子的形式累积 [63]。Xiao 等比较了野生葡萄与包含杂交、自交和克隆的黑比诺系谱 [117]。他们报告中东野生组核苷酸多样性最高（π = 0.0039），克隆组 π 约 0.002，其中包括黑比诺的 0.0024，并把克隆多样性较低部分归因于驯化瓶颈 [117]。自交的 PN40024 多样性更低（π = 0.0003）[117]。克隆组的平均杂合度略高于野生组，作者描述了杂交、自交和克隆下基因组淘汰与 Hill–Robertson 干扰的不同格局：克隆和杂交掩盖大多数有害负荷和结构负荷，而自交则淘汰它们 [117]。经过九代自交后，覆盖基因组约 4.3% 的杂合区块仍然存在，并与低重组区重叠，作者把这些区块归因于处于互斥相的大效应有害变异，其淘汰受到 Hill–Robertson 干扰阻碍 [117]。这些测量描述不同生殖系统下的多样性、杂合度和有害负荷。它们并没有单独分离出由克隆连锁选择相对于有性野生近缘种所造成的中性多样性数量降低 [117]。

### 8.6.4 驯化扫描

Stephan 指出，区分 BGS 与搭便车的工作产生了寻找适应和驯化相关基因的实用工具 [21]。驯化扫描应使用基于 BGS 的零模型，而不是均匀的中性模型 [9, 17]。在亚洲稻（*Oryza sativa*）中，驯化个体比野生 *O. rufipogon* 多携带约 3–4% 的有害等位基因；有害变异富集在低重组区，并在推测的清除区域内与同义 SNP 类似地升高频率 [65]。Ramu 等发现栽培木薯的成对多样性（π = 0.0036）低于其祖先（π = 0.0051），驯化和克隆繁殖使有害等位基因增加了 26%，并且由于重组受限，有害突变未能被有效淘汰 [62]。Kistler 等分析了 573 个木薯基因组，报告在长期克隆栽培下遗传多样性得以维持、世代间杂合度富集，以及把全球木薯连接起来的同源相同（identity-by-descent）单倍型块基因组镶嵌 [118]。这项研究记录了克隆条件下的多样性和杂合度；它没有报告连锁选择估计。在向日葵中，栽培多样性约为野生多样性的一半，栽培品种中连锁不平衡延伸得更远，而连锁不平衡升高的岛标记受选择区域 [114, 115]。忽略这些背景的驯化扫描，会把由群体历史、低重组或背景选择造成的多样性低谷当作驯化清除 [9, 17, 25]。

## 8.7 用公开数据检验

### 8.7.1 数据

所需数据为同一物种的群体重测序数据、遗传图谱和基因注释，以及一个用于计算分化的外类群。对 *Arabidopsis thaliana*，公开资源包括 1,307 份材料的 RegMap 面板和 1,135 个基因组的数据集 [111, 112]；这些资源提供多态性，而连锁选择检验仍需要同一基因组的重组图谱和注释。对人类，1000 Genomes 以及后来的大型重测序数据集已被用于拟合背景选择图谱 [13, 14]。对果蝇，全基因组多态性和分化数据支撑了 Comeron 以及 Elyashiv 等的图谱 [9, 10]。只有当问题是 8.2.3 节的物种间比较时，才需要普查群体大小或分布范围的代理 [15, 18]。

### 8.7.2 工具

所需工具包括窗口 π 和分化计算工具（pixy、scikit-allel；见[附录 B](appendix-b-methods-distances-gene-flow-frequency-spectrum.zh.md)，B.3.1 节）、第 7 章的重组图谱，以及 BGS 图谱或连锁选择的复合似然模型 [10, 13]。Hudson–Kaplan 或 Nordborg 类型的背景选择计算需要局部重组、有害突变率和选择系数；在未使用多态数据时，应把它当作零模型，而不是拟合得到的多样性图谱 [4, 9, 28]。当问题是不同模式的组合时，同时估计背景选择和清除的联合模型才是恰当的比较 [10, 13]。

### 8.7.3 分析

分析分四步进行。(1) 在 100 kb 到 1 Mb 的窗口中计算 π、分化和基因密度。(2) 把 π 与重组率和基因密度做相关，并以分化作为突变率的代理加以控制 [8]。在植物中，除重组相关外还要检查基因密度相关，因为这两个基因组特征常常共变 [24, 107]。(3) 分别拟合只有 BGS 和 BGS 加清除的模型并比较拟合 [13, 15]。(4) 推断群体历史时使用远离基因的高重组区 [14]。脚本 [`scripts/ch08_linked_selection_figures.py`](../scripts/ch08_linked_selection_figures.py) 计算 BGS 的期望降低（图 8.2）。图 8.3 显示示意染色体上硬清除与背景选择的不同空间足迹，图 8.4 显示为什么基因组内图谱与解决 Lewontin 悖论是不同的主张。

### 8.7.4 什么结果会推翻这一理论

在重组率有变化的物种中，如果控制突变率和基因密度后多样性与重组不存在相关，这一理论就会被推翻。在重组与基因密度共变的植物基因组中，简单的重组检验可能不成立，但仍可能出现连锁选择的基因密度信号，因此推翻条件必须包含基因密度，而不能只看重组 [24, 107]。重组最低窗口中多样性上升本身也不是推翻条件，因为关联超显性可以在那里提高多样性 [106]。

## 8.8 近年新发现（2015–2026）

### 8.8.1 大样本约束与多样性图谱改进对背景选择的估计

2020 年，Karczewski 等根据 141,456 名人类的变异量化了突变约束谱 [68]。利用 Genome Aggregation Database（gnomAD）中的 76,156 个人类基因组，Chen 等采用纳入局部序列上下文和区域基因组特征的突变模型，构建了全基因组突变约束图谱（Gnocchi）[69]。蛋白质编码序列的平均约束强于非编码序列；受约束的非编码区富集了已知的调控元件以及与人类复杂疾病和性状相关的变异，且约束更强的调控元件倾向于调控约束更强的蛋白质编码基因 [69]。独立地，将选择性清除和背景选择的联合模型拟合到 1000 Genomes Project 的常染色体多态数据表明，受纯化选择的区域最能由系统发育保守性预测，影响中性多样性的有害突变中约 80% 位于非外显子区 [13]。非平衡群体历史也会改变人类样本中的背景选择：Torres、Szpiech 和 Hernandez 利用 Thousand Genomes Project 序列和正向模拟，观察到非非洲群体在强 BGS 区域内的中性多样性按比例下降幅度大于非洲群体，在混合群体的非非洲祖先片段中复现了这一现象，并将这些差异归因于持续或反复的走出非洲瓶颈 [70]。一项针对 MSMC 和 fastsimcoal2 的模拟研究发现，即使屏蔽了功能区，BGS 仍可能在群体大小恒定或衰退的情况下导致群体增长的错误推断，并提出了一种潜在的校正方法：将适合度效应分布（DFE）作为讨厌参数进行平均，从而即使利用直接受选择的位点也能以合理的准确度进行群体历史推断 [71]。

这些图谱改进了人类估计，但没有结束物种间问题。McVicker 等此前已经根据保守元件周围的空间格局估计了可观的全基因组降低 [12]。Murphy 等发现仅背景选择就能解释兆碱基尺度约 60% 的方差，加入清除并不改善拟合 [13]。Gilbert 等表明，同样的图谱必须允许在重组很低时发生区间转变，那里关联超显性可以提高多样性 [106]。Phung 等表明，祖先背景选择的印记在分化中仍可看见 [105]。因此，大型约束图谱改进了受纯化选择位点的注释，而多样性图谱仍然是这些位点降低连锁中性多态性的直接证据 [13, 68, 69]。

### 8.8.2 大群体中的选择干涉与遗传牵连

2007 年，Desai 和 Fisher 分析了存在多个同时发生的有利突变的无性群体，发现选择干涉产生的稳态适合度变异和适应速率仅随群体大小和突变率呈对数增长 [72]；2013 年，Neher 综述了遗传牵连下的快速适应，在此情形下中性多样性仅微弱依赖于群体大小，却强烈依赖于适应速率，且多重合并溯祖而非 Kingman 溯祖才是恰当的谱系模型 [73]。利用对无重组位点的正向时间分析，Cvijović、Good 和 Desai 推导了强纯化选择下完整频率谱的解析表达式，并发现中性突变可以表现出类似清除的行为，而有害突变在灭绝前可能达到相当高的频率 [75]。在该分析中，只要 BGS 强到足以降低遗传多样性，它就会同时大幅扭曲频率谱的低频端和高频端，这可能模仿群体扩张或正选择；这些扭曲在较大样本中尤为重要，但在较小样本中可能效应较小 [75]。在放宽清除持续时间可忽略这一假设后，Campos 和 Charlesworth 将新推导的表达式与按 *Drosophila melanogaster* 参数化的多位点模拟进行对照检验，提示 *Drosophila* 中交换与同义多样性及适应性演化速率的相关性可能主要由 BGS 引起，而频率谱扭曲则需要清除和群体大小变化 [76]。在短时间尺度上，Buffalo 和 Coop 建立了多基因选择所产生的中性等位基因频率变化的时间自协方差表达式 [78]，并在三项演化重测序研究中报道了选择在全基因组范围内的可观影响 [79]。

干涉也会限制有重组基因组中的适应。Kim 和 Stephan 已经表明搭便车和背景选择共同起作用，并且在重组很低处搭便车更重要 [93]。Castellano 等估计 Hill–Robertson 干扰使 *D. melanogaster* 中约 27% 的适应性氨基酸替代未能发生 [100]。Haddrill 以及 Campos 等发现，在没有交换处选择效率急剧下降 [96, 99]。因此，在大群体中，遗传牵连和干涉提供了选择可以在连锁位点上压过漂变的机制，而物种间多样性范围仍然需要单独的数量检验 [18, 73, 88]。

## 8.9 常见错误

- 把基因区或低重组区当作群体历史推断的中性参照。
- 把每个多样性低谷都读作选择清除；BGS 和低突变率也会产生低谷。
- 解释多样性–重组相关时不检查重组是否致突变（分化是否也相关）。分化与重组相关也可以因为祖先背景选择降低连锁分化而产生，因此解释分化对照时需要考虑这一可能 [105]。
- 把普查群体大小当作决定多样性的群体大小。
- 不检查绝对分化，就把高相对分化的基因组岛解读为免受基因流影响的区域，因为即使绝对分化并未更高，多样性降低也能抬高相对分化 [53]。在 Helianthus 中，分化岛与重组降低相关 [116]。
- 以为屏蔽功能基因组区域就能消除群体历史推断中的背景选择偏倚，而一项模拟研究发现，在群体大小恒定或衰退的情况下，背景选择仍可能导致群体增长的错误推断 [71]。
- 把约 70% 的最大全基因组降低当作 Lewontin 悖论的解答。70% 的降低仍留下 30% 的多样性，这小于一个数量级 [88]。
- 把重组最低窗口中的多样性上升读作背景选择不存在，因为关联超显性可以在这些窗口中提高多样性 [106]。
- 把克隆作物与有性野生近缘种之间成对多样性的差别，当作克隆连锁选择效应的测量。木薯和葡萄研究报告了多样性、负荷和有限重组，但没有单独分离出这一特定降低 [62, 117]。
- 对自交植物套用 Drosophila 式的重组–多样性检验而不检查基因密度，因为重组与基因密度常常共变 [24, 107]。

## 8.10 未解决的问题

### 8.10.1 Lewontin 悖论有多少反映的是群体远离平衡，而不是选择？

172 个后生动物类群的成对多样性变化幅度为两个数量级，而普查群体大小的变化跨越数个数量级，即使在强而普遍的选择下，当前的连锁选择模型也不太可能解释这一关系 [18]。Leffler 等此前已经记录了 167 个物种中狭窄的沉默多样性范围，常染色体 π 从 0.01% 到 8.01% [86]。Charlesworth 和 Jensen 认为直接选择和搭便车不太可能足够，并强调许多物种的多样性可能远低于其当前普查群体大小所对应的平衡多样性 [19]。Coop 的再分析发现，无连锁选择时的预测多样性仍接近观察到的多样性，最大估计降低为 70% [88]。来自 34 个动物基因组和 28 个植物基因组的比较数据也将同义多样性与生活史性状和交配系统联系起来 [48]。Ellegren 和 Galtier 综述了多样性的生活史预测因子，以及解释这一悖论的持续困难 [87]。相反，在海洋浮游植物 *Emiliania huxleyi* 中，多态性提示其过去群体更大且重组频繁，这使 Filatov 排除了群体历史和无性繁殖，并援引强遗传牵连来解释其较低的沉默多样性（π 约 0.006）[20]。图 8.4 示意中性标度与狭窄观察范围之间的对照。这意味着，要解决这一问题，需要在多样化类群中联合重建长期群体历史与连锁选择，并报告估计的降低是否跨越这一悖论所要求的数量级 [18, 19, 88]。

### 8.10.2 在有性重组很少的克隆作物中，连锁选择有多强？

在葡萄中，基因组数据提示驯化前经历了长达 22,000 年的持续衰退以及部分由克隆繁殖导致的杂合有害突变过多 [26]，而结构变异在纯化选择下仍以隐性杂合子形式累积 [63]，野生渐渗又增加了额外的杂合有害负荷 [27]。在木薯中，对 241 份种质的深度测序鉴定出超过 2,800 万个变异，并发现驯化瓶颈与克隆繁殖共同固定了许多有害氨基酸变化，使有害等位基因增加了 26%，并由于重组受限而使突变未能被有效淘汰 [62]。Ramu 等还报告栽培木薯成对多样性 π = 0.0036，祖先为 π = 0.0051 [62]。Xiao 等报告中东野生葡萄 π = 0.0039，克隆组约 π = 0.002，并讨论了克隆、自交和杂交下的 Hill–Robertson 干扰 [117]。两篇论文都没有单独分离出由克隆连锁选择相对于有性近缘种所造成的中性多样性数量降低。Kistler 等发现木薯在长期克隆栽培下维持了高遗传多样性，这表明克隆性并不产生单一的多样性结果，该研究同样没有报告连锁选择估计 [118]。这意味着，要解决这一问题，需要在配对的克隆栽培品种与有性野生近缘种之间比较中性多样性、重组图谱和有害负荷，并把群体历史和驯化瓶颈与克隆连锁状态分开建模 [62, 117, 118]。

### 8.10.3 仅由注释构建的 BGS 图谱能否取代对中性参照区的需要？

在 *Drosophila melanogaster* 中，不使用多态数据构建的 BGS 景观解释了各染色体臂上多达 70% 的常染色体多样性变异，尺度为 100 kb [9]。Comeron 论证了应将 BGS 作为零假设，同时指出若干注意事项，包括注释不完整、随时间变化的重组景观、非平衡群体历史、平衡选择以及非交换基因转换 [37]。Elyashiv 等发现联合图谱在 1 Mb 尺度上解释了多样性方差的 71%，并且推断的无连锁选择多样性对有害突变率假设敏感 [10]。在人类中，系统发育保守性很好地预测了纯化选择靶点，其中约 80% 的相关有害突变位于非外显子区 [13]，但 BGS 和 GC 偏向性基因转换合起来影响了多达 95% 的变异，而限定在重组率高于 1.5 cM/Mb 的区域以及 C↔G 和 A↔T 突变上，则鉴定出一组基本不受影响的 SNP [14]。来自大型人类样本的约束图谱改进了受选择位点的定位，尤其是在非编码序列中 [68, 69]。此外，一项模拟研究发现，即使屏蔽了功能区，BGS 仍可能导致群体增长的错误推断 [71]。Slotte 指出植物非编码区可能难以比对，因此人类把远处非编码序列用作群体历史参照的做法，在植物中更难照搬 [107]。这意味着，要解决这一问题，需要将基于注释的 BGS 图谱与经验中性参照区进行对照检验，并报告这些图谱在用于群体历史推断的尺度上还留下多少未解释的多样性 [9, 13, 14]。

### 8.10.4 背景选择、选择清除和干涉以何种比例才能定量解决 Lewontin 悖论？

无重组位点上的强纯化选择本身就能产生类似清除的中性动态和频率谱扭曲 [75]，而在基于真实人类和 *Drosophila* 基因组建模的模拟中，BGS 很少模仿搭便车，尽管作者发现有证据表明 BGS 会提高搭便车的假阴性率 [45]。从经验上看，清除在人类中在 BGS 之外贡献甚微 [13]，但在 *Drosophila melanogaster* 中贡献显著 [10]，多位点模拟提示在该物种中 BGS 主要驱动交换相关性，而清除和群体历史驱动频率谱扭曲 [76]。Lohmueller 等发现弱有害等位基因足以解释人类多样性–重组相关 [103]。遗传牵连模型预测快速适应群体具有弱的群体大小标度关系 [73]，而演化重测序数据报道了短时间尺度上选择在全基因组范围内的可观影响 [79]。Coop 和 Buffalo 都得出结论：即使连锁选择塑造基因组上的多样性，当前对连锁选择的估计也太小，不足以解释这一悖论 [18, 88]。图 8.4b 示意这一数量缺口。这意味着，要确定三者的比例，需要在已测定重组率和普查群体大小的类群间构建结合 BGS、清除和干涉的统一模型，并表明所隐含的全基因组降低跨越把普查群体大小与多样性分开的那些数量级 [18, 88]。

### 8.10.5 多基因选择能否产生类似连锁选择的信号？

多基因适应可能通过许多位点上细微的等位基因频率移动发生 [82]，并可能实现快速适应而不产生经典的选择性清除信号 [83]。Hayward 和 Sella 对适合度最优值的突然移动进行了解析建模，并描述了一个快速定向阶段（在效应方向一致与相反的等位基因之间产生细小频率差异），随后是一个较长的稳定选择阶段 [85]。在人类中，将 GWAS 效应大小与漂变模型结合应用于 Human Genome Diversity Panel，鉴定出了推测的局部适应信号 [82]。在短时间尺度上，中性位点与多基因适合度背景之间的随机关联会降低有效群体大小并产生时间自协方差 [78]。

后来有几项研究检验了相关预测，但都不是对多基因适应在单时间点扫描中模仿背景选择图谱频率的直接检验。Barghi 和 Schlötterer 在演化重测序设定下模拟了选择清除模型和性状最优值模型的多基因适应 [119]。在他们的标准参数下，频率达到 0.9 或更高、被他们当作类似清除信号的等位基因，在清除模型下常见，在性状最优值模型下通常观察不到；他们还指出，模拟并非旨在覆盖所有参数组合，并且两种模型都可以产生类似清除的信号，因此来自单个演化样本的基因组汇总统计量并不能对背后的模型作出定论 [119]。Stetter、Thornton 和 Ross-Ibarra 模拟了对远离性状最优值的多基因适应，发现选择清除仍可发生，包括选择相对较弱、以及基因组背景解释了大部分变异的情形；他们以玉米驯化为例，并指出其模型没有度量连锁中性位点上的多样性 [120]。Thornton 模拟了单个性状对最优值移动的适应，发现只有当最优值移动相对于平衡性状变异很大、大效应等位基因突变很少、并且这些等位基因迅速上升并固定时，才出现可检出的搭便车，而且固定通常发生在群体已经到达新最优值之后；对所模拟的参数，不完全清除并未明显影响连锁变异 [121]。Jain 和 Stephan 推导了多基因性状均值接近新最优值的时间尺度，并发现效应较小时产生小到中等的频率变化，而当效应足够大时可能发生清除 [122]。这些论文检验的是等位基因频率轨迹、多基因适应过程中清除的出现，以及最优值移动模型下连锁搭便车的时间动态。多基因适应在单时间点基因组扫描中有多经常重现背景选择多样性格局，这一直接测量仍未完成。这意味着，要解决这一问题，需要开展联合正向模拟，并同时用单时间点统计量和时间序列统计量进行评估，其中包括明确的背景选择基线 [78, 119, 121]。

### 8.10.6 如何在实践中把连锁选择从群体历史推断中剔除？

忽略 BGS 可能使近似贝叶斯群体历史推断产生偏倚 [56]，而非平衡群体历史会放大人类不同群体间的 BGS 差异 [70]。在人类中，限定在重组率高于 1.5 cM/Mb 的区域以及 C↔G 或 A↔T 突变上，鉴定出了一组基本不受 BGS 或 GC 偏向性基因转换影响的 SNP [14]。联合推断框架同时估计群体历史和纯化选择：Johri、Charlesworth 和 Jensen 在赞比亚 *Drosophila melanogaster* 中推断出的群体增长远慢于忽略纯化选择时的结果 [80]，而一种将适合度效应分布作为讨厌参数进行平均的拟议方法，即使利用直接受选择的位点也能以合理的准确度进行群体历史推断 [71]。然而，2022 年的一篇综述指出，理论上、计算上以及模型违背方面的挑战仍然存在 [81]，同时也伴随着对构建针对具体分析的非适应性基线模型的呼吁 [67]。在植物中，Slotte 认为连锁选择可以把同义频率谱扭曲到足以模仿群体扩张的程度，并且非编码参照区更难使用，因为植物非编码序列常常重复且难以比对 [107]。Mattila 等表明，近期瓶颈可以减弱基因附近的多样性降低，因此群体历史事件可以隐藏恒定大小模型所预期的连锁选择信号 [108]。这意味着，要确立最佳实践，需要在贴近现实的重组与群体历史情形下，对过滤方法和联合推断方法进行基准测试，其中包括自交和近期瓶颈 [56, 71, 107, 108]。

## 图

![图 8.1](../figures/ch08/published/corbettdetig2015_fig1.png)

**图 8.1.** 估计选择对连锁中性变异的影响。把包含搭便车和背景选择的群体遗传模型拟合到 500 kb 窗口的中性多样性和重组率上。灰点为窗口；蓝色为模型拟合；红色为无选择时的预测中性多样性；虚线为观察到的中性多样性。A 为群体很大的黑腹果蝇，B 为群体很小的普氏野马。原样转载自 Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural selection constrains neutral diversity across a wide range of species. *PLoS Biology* 13:e1002112, Figure 1. https://doi.org/10.1371/journal.pbio.1002112。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 8.2](../figures/ch08/fig08_2_background_selection.png)

**图 8.2.** (a) 2 Mb 区域中部位点的期望中性多样性相对中性值（B）随局部重组率的变化，区域内有害突变均匀分布，按 B = exp(−U / (sh + R(1 − sh)))，U = 2Lu，R = cL 计算。该公式忽略选择位点之间的干扰，因此弱选择（sh = 0.001）下接近零的值不现实。(b) 背景选择与清除的差别和共同点。计算值；由 [`scripts/ch08_linked_selection_figures.py`](../scripts/ch08_linked_selection_figures.py) 生成。

![图 8.3](../figures/ch08/fig08_3_sweep_bgs_footprints.png)

**图 8.3.** 硬清除与背景选择的计算足迹。(a) 一次已完成的硬清除之后，剩余多样性随与选择位点距离的变化，使用 p_hh(r) = (4Ns)^(−r/s) 和 π/π0 = 1 − p_hh²，参数为 4Ns = 1000、重组率 1 cM/Mb，s = 0.001、0.01 和 0.05。插图显示 0 到 120 kb 的同一组曲线。(b) 示意性 20 Mb 染色体。重组在位于 10 Mb 的着丝粒周围呈高斯凹陷下降。中间轨迹是背景选择多样性 B = exp(−U / (sh + R(1 − sh)))，U = 0.02，sh = 0.01，它跟随这一重组景观。底部轨迹把较温和的背景选择基线（U = 0.004）乘以 s = 0.05、位于 4.5 Mb 的硬清除恢复，从而产生局部清除低谷。计算示意，不是经验数据，也不是已发表的基因组扫描。由 [`scripts/fig08_3_sweep_bgs_footprints.py`](../scripts/fig08_3_sweep_bgs_footprints.py) 生成。

![图 8.4](../figures/ch08/fig08_4_lewontin_paradox.png)

**图 8.4.** Lewontin 悖论以及连锁选择全基因组作用范围有限的示意图。(a) 成对多样性 π 对普查群体大小 Nc 的对数–对数示意图。红线为中性标度，π 与 Nc 成比例。蓝色条带为浅的观察范围，π 跨越约两个数量级，而 Nc 跨越五个数量级。灰色水平条带标出跨类群 π 约 0.01–10% 的测序范围。图中不绘制物种点。(b) 全基因组多样性降低对普查群体大小的示意图。实线是随 Nc 上升的适度连锁选择降低。虚线是在中性多样性随 Nc 标度时，为把多样性维持平坦所需的降低。点线标出已发表的一点：最大估计全基因组降低 70% 小于一个数量级。这是对已发表论证的示意，不是新数据，也不是对真实物种的比较分析。由 [`scripts/fig08_4_lewontin_paradox.py`](../scripts/fig08_4_lewontin_paradox.py) 生成。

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

[86] Leffler EM, Bullaughey K, Matute DR, et al. (2012) Revisiting an Old Riddle: What Determines Genetic Diversity Levels within Species? *PLoS Biology* 10:e1001388. https://doi.org/10.1371/journal.pbio.1001388

[87] Ellegren H, Galtier N (2016) Determinants of genetic diversity. *Nature Reviews Genetics* 17:422-433. https://doi.org/10.1038/nrg.2016.58

[88] Coop G (2016) Does linked selection explain the narrow range of genetic diversity across species? *bioRxiv* preprint. https://doi.org/10.1101/042598

[89] Hudson RR (1994) How can the low levels of DNA sequence variation in regions of the drosophila genome with low recombination rates be explained? *Proceedings of the National Academy of Sciences* 91:6815-6818. https://doi.org/10.1073/pnas.91.15.6815

[90] Charlesworth B (2013) Background Selection 20 Years on. *Journal of Heredity* 104:161-171. https://doi.org/10.1093/jhered/ess136

[91] Charlesworth B (1996) Background selection and patterns of genetic diversity in Drosophila melanogaster. *Genetical Research* 68:131-149. https://doi.org/10.1017/s0016672300034029

[92] Wiehe TH, Stephan W (1993) Analysis of a genetic hitchhiking model, and its application to DNA polymorphism data from Drosophila melanogaster. *Molecular Biology and Evolution* 10:842-854. https://doi.org/10.1093/oxfordjournals.molbev.a040046

[93] Kim Y, Stephan W (2000) Joint Effects of Genetic Hitchhiking and Background Selection on Neutral Variation. *Genetics* 155:1415-1427. https://doi.org/10.1093/genetics/155.3.1415

[94] Andolfatto P (2007) Hitchhiking effects of recurrent beneficial amino acid substitutions in the Drosophila melanogaster genome. *Genome Research* 17:1755-1762. https://doi.org/10.1101/gr.6691007

[95] Macpherson JM, Sella G, Davis JC, et al. (2007) Genomewide Spatial Correspondence Between Nonsynonymous Divergence and Neutral Polymorphism Reveals Extensive Adaptation in Drosophila. *Genetics* 177:2083-2099. https://doi.org/10.1534/genetics.107.080226

[96] Haddrill PR, Halligan DL, Tomaras D, et al. (2007) Reduced efficacy of selection in regions of the Drosophila genome that lack crossing over. *Genome Biology* 8:R18. https://doi.org/10.1186/gb-2007-8-2-r18

[97] Begun DJ, Holloway AK, Stevens K, et al. (2007) Population Genomics: Whole-Genome Analysis of Polymorphism and Divergence in Drosophila simulans. *PLoS Biology* 5:e310. https://doi.org/10.1371/journal.pbio.0050310

[98] Langley CH, Stevens K, Cardeno C, et al. (2012) Genomic Variation in Natural Populations of Drosophila melanogaster. *Genetics* 192:533-598. https://doi.org/10.1534/genetics.112.142018

[99] Campos JL, Halligan DL, Haddrill PR, et al. (2014) The Relation between Recombination Rate and Patterns of Molecular Evolution and Variation in Drosophila melanogaster. *Molecular Biology and Evolution* 31:1010-1028. https://doi.org/10.1093/molbev/msu056

[100] Castellano D, Coronado-Zamora M, Campos JL, et al. (2016) Adaptive Evolution Is Substantially Impeded by Hill–Robertson Interference in Drosophila. *Molecular Biology and Evolution* 33:442-455. https://doi.org/10.1093/molbev/msv236

[101] Sattath S, Elyashiv E, Kolodny O, et al. (2011) Pervasive Adaptive Protein Evolution Apparent in Diversity Patterns around Amino Acid Substitutions in Drosophila simulans. *PLoS Genetics* 7:e1001302. https://doi.org/10.1371/journal.pgen.1001302

[102] Cai JJ, Macpherson JM, Sella G, et al. (2009) Pervasive Hitchhiking at Coding and Regulatory Sites in Humans. *PLoS Genetics* 5:e1000336. https://doi.org/10.1371/journal.pgen.1000336

[103] Lohmueller KE, Albrechtsen A, Li Y, et al. (2011) Natural Selection Affects Multiple Aspects of Genetic Variation at Putatively Neutral Sites across the Human Genome. *PLoS Genetics* 7:e1002326. https://doi.org/10.1371/journal.pgen.1002326

[104] Hernandez RD, Kelley JL, Elyashiv E, et al. (2011) Classic Selective Sweeps Were Rare in Recent Human Evolution. *Science* 331:920-924. https://doi.org/10.1126/science.1198878

[105] Phung TN, Huber CD, Lohmueller KE (2016) Determining the Effect of Natural Selection on Linked Neutral Divergence across Species. *PLOS Genetics* 12:e1006199. https://doi.org/10.1371/journal.pgen.1006199

[106] Gilbert KJ, Pouyet F, Excoffier L, et al. (2020) Transition from Background Selection to Associative Overdominance Promotes Diversity in Regions of Low Recombination. *Current Biology* 30:101-107.e3. https://doi.org/10.1016/j.cub.2019.11.063

[107] Slotte T (2014) The impact of linked selection on plant genomic variation. *Briefings in Functional Genomics* 13:268-275. https://doi.org/10.1093/bfgp/elu009

[108] Mattila TM, Laenen B, Horvath R, et al. (2019) Impact of demography on linked selection in two outcrossing Brassicaceae species. *Ecology and Evolution* 9:9532-9545. https://doi.org/10.1002/ece3.5463

[109] Williamson RJ, Josephs EB, Platts AE, et al. (2014) Evidence for Widespread Positive and Negative Selection in Coding and Conserved Noncoding Regions of Capsella grandiflora. *PLoS Genetics* 10:e1004622. https://doi.org/10.1371/journal.pgen.1004622

[110] Roze D (2016) Background Selection in Partially Selfing Populations. *Genetics* 203:937-957. https://doi.org/10.1534/genetics.116.187955

[111] 1001 Genomes Consortium (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063

[112] Horton MW, Hancock AM, Huang YS, et al. (2012) Genome-wide patterns of genetic variation in worldwide Arabidopsis thaliana accessions from the RegMap panel. *Nature Genetics* 44:212-216. https://doi.org/10.1038/ng.1042

[113] Huber CD, Nordborg M, Hermisson J, et al. (2014) Keeping It Local: Evidence for Positive Selection in Swedish Arabidopsis thaliana. *Molecular Biology and Evolution* 31:3026-3039. https://doi.org/10.1093/molbev/msu247

[114] Liu A, Burke JM (2006) Patterns of Nucleotide Diversity in Wild and Cultivated Sunflower. *Genetics* 173:321-330. https://doi.org/10.1534/genetics.105.051110

[115] Mandel JR, Nambeesan S, Bowers JE, et al. (2013) Association Mapping and the Genomic Consequences of Selection in Sunflower. *PLoS Genetics* 9:e1003378. https://doi.org/10.1371/journal.pgen.1003378

[116] Renaut S, Grassa CJ, Yeaman S, et al. (2013) Genomic islands of divergence are not affected by geography of speciation in sunflowers. *Nature Communications* 4:1827. https://doi.org/10.1038/ncomms2833

[117] Xiao H, Wang Y, Liu W, et al. (2025) Impacts of reproductive systems on grapevine genome and breeding. *Nature Communications* 16:2031. https://doi.org/10.1038/s41467-025-56817-7

[118] Kistler L, de Oliveira Freitas F, Gutaker RM, et al. (2025) Historic manioc genomes illuminate maintenance of diversity under long-lived clonal cultivation. *Science* 387:eadq0018. https://doi.org/10.1126/science.adq0018

[119] Barghi N, Schlötterer C (2020) Distinct Patterns of Selective Sweep and Polygenic Adaptation in Evolve and Resequence Studies. *Genome Biology and Evolution* 12:890-904. https://doi.org/10.1093/gbe/evaa073

[120] Stetter MG, Thornton K, Ross-Ibarra J (2018) Genetic architecture and selective sweeps after polygenic adaptation to distant trait optima. *PLOS Genetics* 14:e1007794. https://doi.org/10.1371/journal.pgen.1007794

[121] Thornton KR (2019) Polygenic Adaptation to an Environmental Shift: Temporal Dynamics of Variation Under Gaussian Stabilizing Selection and Additive Effects on a Single Trait. *Genetics* 213:1513-1530. https://doi.org/10.1534/genetics.119.302662

[122] Jain K, Stephan W (2017) Rapid Adaptation of a Polygenic Trait After a Sudden Environmental Shift. *Genetics* 206:389-406. https://doi.org/10.1534/genetics.116.196972
