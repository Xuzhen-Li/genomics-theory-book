# 附录 B 方法：距离、基因流与频率谱

本附录介绍十五种在仓库中有来源说明、但未在正文章节中描述的方法和模型。每个条目说明该方法回答的问题、所需的数据、计算内容、失效情形，以及全书哪些章节（如有）使用了它。

## B.1 如何使用本附录

这些条目都是工具，而不是独立的理论：包括等位基因数目与漂变的模型、多样性与距离的度量、分化与基因流的估计量，以及两个中性检验。每个条目包含五个部分。**用途。**说明所要回答的问题。**输入。**列出所需数据。**计算内容。**用文字说明计算方式，并界定每个符号。**前提与失效情形。**列出该方法所依赖的条件，以及条件不满足时如何产生误导。**本书中的使用。**指出哪些章节使用了该方法或其结果，若没有章节使用则如实说明。方括号中的数字标明该陈述取自所引论文；没有编号的陈述为该条目所链接来源说明（source note）的判断。B.6 节将全部十五种方法汇总于一张表中。

有一条注意事项适用于每个条目。葡萄栽培品种通过扦插繁殖，因此同一品种的多株葡萄是同一基因型的拷贝，而不是从有性基因库中的独立抽样。人类还在不同地区之间迁移了谱系，而且葡萄在两个地方被驯化 [2]。来源说明仅使用 Dong 等 [2] 中的野生葡萄（*Vitis sylvestris*）材料（在剔除克隆和近亲之后）作为对照集；来源说明指出 Dong 等并未运行这些方法。每个“前提与失效情形”部分的最后一句指出了对该具体方法至关重要的失真来源。

## B.2 来自中性理论的模型与工具

### B.2.1 无限等位基因模型

**用途。** 当每次突变都产生一个新等位基因时，该模型预测有限群体在一个基因座上能够维持多少中性等位基因 [1]。

**输入。** 有效群体大小 *N*e（具有相同漂变程度的理想随机交配群体的大小）以及每个基因座每代的突变率 *u* [1]。

**计算内容。** 在中性条件下，有效等位基因数（effective number of alleles）为 4*N*e*u* + 1 [1]。可能的等位基因数量被视为天文数字，因此不会有两次突变产生相同的等位基因。两个状态相同（identical in state，即具有相同的可观测形式）的基因拷贝因此必然是同源相同（identical by descent，即同一祖先基因的拷贝） [1]。

**前提与失效情形。** 该模型需要一个具有明确 *N*e 的有限有性群体，且回复突变或重复突变可忽略不计 [1]。SNP 芯片测定的是有限的、大多为双等位基因的状态集合，且同一位点的 SNP 以及同一转座元件家族的重复插入会反复发生，因此该模型对它们拟合不佳。在品种资源圃中不存在单一的 *N*e，而且克隆之间的状态相同并不等于同源相同。

**本书中的使用。** 没有章节按名称描述这一模型，但[第 5 章](05-coalescent.zh.md)中 Ewens（1972）的抽样理论和[第 9 章](09-hard-soft-sweeps.zh.md)图 9.2a 所依据的 Ewens 抽样公式都建立在这一模型上。第 5 章其余部分使用的是无限位点模型（infinite-sites model），那是一种不同的突变模型。来源说明：[infinite-alleles](../../theories/infinite-alleles/THEORY.md)。

### B.2.2 Kimura–Ohta 平均固定时间

**用途。** 该公式给出一个新的突变基因达到固定（频率为 1）所需的平均世代数，且仅统计最终确实固定的突变 [3]。

**输入。** 有效群体大小 *N*e 和该突变的起始频率 *p* [3]。

**计算内容。** 借助扩散近似（diffusion approximation），Kimura 和 Ohta 推导了排除丢失情形的平均固定时间，并分别推导了排除固定情形的平均丢失时间 [3]。对于起始频率为 *p* 的中性突变，平均固定时间为负 4*N*e 乘以 (1 − *p*)/*p* 再乘以 (1 − *p*) 的自然对数。当 *p* 趋近于零时，该值趋近于 4*N*e 代。蒙特卡罗模拟检验了中性和基因选择（genic selection）两种情形 [3]。

**前提与失效情形。** 4*N*e 这一结果需要中性条件以及一个具有明确 *N*e 的有限随机交配群体 [3]。嫁接扦插跳过了走向固定的有性随机游走，克隆年龄不是固定时钟，克隆私有变异也不是正在走向固定的替代。

**本书中的使用。** 没有章节使用这一公式。第 3 章讨论了 Kimura 和 Ohta 后来一篇关于多态阶段的论文（1971），第 4 章使用的是新突变的固定概率（图 4.2），而非固定时间。来源说明：[kimura-ohta-time-to-fixation](../../theories/kimura-ohta-time-to-fixation/THEORY.md)。

### B.2.3 Kimura 随机遗传漂变（1955）

**用途。** 该模型描述在仅有随机遗传漂变的作用下，等位基因频率分布和杂合度如何随时间变化 [4]。

**输入。** 有效群体大小 *N*e（Kimura 原文将这一大小写作 *N*；此处写作 *N*e，以便与本附录其余部分一致）、起始等位基因频率 *p*（或起始杂合度 *H*0），以及以世代为单位的时间 *t* [4]。

**计算内容。** Fisher 和 Wright 曾处理过稳定衰减的最终状态；Kimura 求解了通向这一状态的完整时间依赖过程 [4]。在连续（扩散）模型中，未固定类别中等位基因频率的密度是 Gegenbauer 多项式项之和，每一项都随 *t*/*N*e 呈指数衰减 [4]。在该扩散近似下，杂合度每代以 1/(2*N*e) 的速率下降：*H*t = *H*0 e^(−*t*/2*N*e) [4]。相应的离散世代因子为 (1 − 1/(2*N*e))^t。当过程从 *p* = 0.5 开始时，经过约 2*N*e 代后，未固定类别的分布几乎变得平坦 [4]。

**前提与失效情形。** 该解需要一个有效大小为 *N*e 的随机交配二倍体群体、世代不重叠，且无选择、突变或迁移 [4]。嫁接克隆跳过了配子的随机抽样，克隆年龄不是世代时间 *t*，克隆间的同源相同会伪造杂合度。

**本书中的使用。** 没有章节引用这篇论文或使用杂合度衰减公式。第 14 章引用了 Kimura 和 Weiss 关于踏脚石模型的论文，那是另一篇文献。来源说明：[kimura-stochastic-drift](../../theories/kimura-stochastic-drift/THEORY.md)。

## B.3 多样性与距离

### B.3.1 Nei–Li 核苷酸多样性

**用途。** 该指标描述一个群体内部的 DNA 多态性（核苷酸多样性，*π*）以及两个群体之间的净分化（net divergence） [5]。

**输入。** 来自一个或两个群体的同源 DNA 序列、每条序列的频率 *x*i，以及序列 *i* 和 *j* 之间存在差异的位点比例 *r*ij [5]。该论文最初是针对线粒体 DNA 的限制性酶切位点数据撰写的 [5]。

**计算内容。** *π* 是随机选取的两条序列之间每个位点的平均核苷酸差异数：即对所有序列对求 *x*i × *x*j × *r*ij 之和 [5]。这里写下的是群体写法（以 *x*i *x*j 为权重）。由 *n* 条序列构成的样本，其无偏估计要再乘以 *n*/(*n* − 1）。当 *n* = 10 时，两种写法相差 10/9 倍。各章以及 pixy 等工具报告的是不同序列对之间差异的平均，属于样本写法。对于两个亲缘关系较近的群体 *X* 和 *Y*，通过净差异 *δ* = *π*XY − (*π*X + *π*Y)/2 去除共享的祖先多态性 [5]。

**前提与失效情形。** 该方法需要同源序列，而不是经过筛选确认（ascertained）的 SNP 芯片基因型。克隆会伪造两两一致性从而扭曲 *π*，而且苗圃小区并不是一个群体。

**本书中的使用。** 第 [4](04-nearly-neutral-theory.zh.md)、[5](05-coalescent.zh.md) 和 [8](08-linked-selection.zh.md) 章使用了 *π*：第 4 章按群体计算 *π*N 和 *π*S，第 5 章将 *π* 与 Watterson 的 *θ* 和 Tajima’s *D* 一同计算，第 8 章按窗口计算 *π* 并检验其与重组率的相关性。三章均未引用 Nei 和 Li。来源说明：[nei-li-nucleotide-diversity](../../theories/nei-li-nucleotide-diversity/THEORY.md)。

### B.3.2 Nei 遗传距离

**用途。** 该距离根据等位基因频率衡量群体之间的分化，使其随隔离时间的增加而增大 [6]。

**输入。** 来自两个或多个群体中随机个体样本的等位基因频率 [6]。

**计算内容。** *D* = −ln *I*，其中 *I* 是两个群体之间归一化的基因一致性（normalized identity of genes） [6]。*D* 衡量每个基因座上累积的等位基因差异。如果每年的基因替代速率恒定，在生殖隔离下 *D* 与分化时间呈线性关系，在某些迁移模型中则与地理距离或面积呈线性关系 [6]。它适用于任何生物，无论其倍性或交配方式如何 [6]。

**前提与失效情形。** 与时间的线性关系需要恒定的替代速率 [6]。品种的主成分图不是距离树，品种集合不是一对随机群体，而且克隆会伪造基因一致性。

**本书中的使用。** 没有章节提及这一距离。[第 14 章](14-population-structure.zh.md)的图 14.1 绘制了拟南芥（*Arabidopsis thaliana*）材料之间的成对遗传距离，该图转载自已发表文献。来源说明：[nei-genetic-distance](../../theories/nei-genetic-distance/THEORY.md)。

### B.3.3 Nei 无偏杂合度与遗传距离（1978）

**用途。** 这些估计量校正了用少量个体估计平均杂合度和遗传距离时的系统偏差 [7]。

**输入。** 来自少量个体样本的许多基因座上的等位基因频率 [7]。

**计算内容。** Nei 评估了样本杂合度和样本遗传距离中的偏差，并推导了给出两者无偏估计的公式 [7]。如果研究的基因座很多且杂合度较低，少量个体就足以估计平均杂合度。同样，如果遗传距离较大且两个群体的杂合度较低，少量个体也足以估计遗传距离 [7]。

**前提与失效情形。** 该方法需要随机的个体样本和许多基因座 [7]。连锁的或经过筛选确认的芯片标记不满足这一要求，克隆会伪造杂合度，而且苗圃品种名录不是一个小型有性样本。

**本书中的使用。** 没有章节引用或使用这一估计量。来源说明：[nei-unbiased-distance](../../theories/nei-unbiased-distance/THEORY.md)。

### B.3.4 Kimura 双参数距离

**用途。** 该距离在分别处理转换（transition）和颠换（transversion）的情况下，估计两条同源序列之间的进化距离和碱基替代速率 [8]。

**输入。** 两条比对好的同源序列。*P* 为存在转换差异（嘌呤变嘌呤或嘧啶变嘧啶）的位点比例，*Q* 为存在颠换差异（嘌呤与嘧啶互变）的位点比例。计算速率还需要分化时间 *T* [8]。

**计算内容。** 每个位点的距离为 *K* = −½ ln[(1 − 2*P* − *Q*) × √(1 − 2*Q*)] [8]。每年的速率为 *k* = *K*/(2*T*) [8]。对于密码子第三位点的同义变化，其分量 *K*′S 为 −½ ln(1 − 2*P* − *Q*) [8]。在珠蛋白基因中，同义替代的发生速率远高于改变氨基酸的替代 [8]。

**前提与失效情形。** 该方法需要同源序列而非芯片基因型，且 *T* 必须是分离谱系的分化时间 [8]。嫁接克隆跳过了生殖系时间 *T*，克隆年龄不是 *T*，克隆的状态相同会伪造 *P* 和 *Q*。

**本书中的使用。** 没有章节提及这一距离。[第 6 章](06-molecular-clock.zh.md)的图 6.2 在模拟分子钟变异时使用了成对距离，但未使用这一公式。来源说明：[kimura-two-parameter-distance](../../theories/kimura-two-parameter-distance/THEORY.md)。

### B.3.5 Tajima–Nei 距离

**用途。** 当不同核苷酸对之间的替代速率不同时，该距离估计两条同源序列之间每个位点的平均替代数 [9]。

**输入。** 两条比对好的同源 DNA 序列 [9]。

**计算内容。** 该公式在允许不同核苷酸对速率不等的条件下，给出每个位点的平均替代数 *δ* [9]。它基于等输入模型（equal-input model）推导而来，模拟表明只要 *δ* 小于或等于 1，该方法在广泛的替代模式下都能给出相当好的估计；其无法适用的情形比当时提出的类似方法更少 [9]。配套方法用于估计由插入和缺失引起的核苷酸变化 [9]。

**前提与失效情形。** 模拟仅支持 *δ* 小于或等于 1 时的估计 [9]。SNP 芯片不是序列，一对栽培品种不是两个物种，克隆年龄也不是分化时间。

**本书中的使用。** 没有章节使用这一距离。第 5 章引用了 Tajima 1983 年和 1989 年关于两两差异和 Tajima’s *D* 的工作，那属于不同方法。来源说明：[tajima-nei-distance](../../theories/tajima-nei-distance/THEORY.md)。

## B.4 分化与基因流

### B.4.1 Nei 基因多样性划分（*G*ST）

**用途。** 该划分将亚群化群体的基因多样性分解为亚群内部和亚群之间两部分，给出分化的绝对和相对度量 [10]。

**输入。** 来自两个或多个亚群的等位基因频率，也可选择包含嵌套分组 [10]。

**计算内容。** 总基因多样性 *H*T（随机抽取的两个基因不同的概率）等于亚群内平均多样性 *H*S 加上亚群间多样性 *D*ST [10]。相对系数 *G*ST 为 *D*ST/*H*T，在只有两个等位基因时等价于加权平均的 *F*ST [10]。该划分适用于任意数量的等位基因、任意交配系统以及突变、选择和迁移的任意组合 [10]。来源说明还作为定义式记录了排除自身比较后的亚群间绝对多样性 *D*m = *s* *D*ST/(*s* − 1)（*s* 为亚群数），以及 Nei 的 *R*ST = *D*m/*H*S。这一 *R*ST 不是 Slatkin（1995）的微卫星 *R*ST，那是另一种统计量。对于更深的层次结构，同一来源说明记录 *H*T = *H*C + *D*CS + *D*ST。

**前提与失效情形。** 其代数关系不要求平衡状态或特定的交配系统 [10]，但亚群必须是真实的有性 deme。葡萄园或品种名称不是亚群，克隆会伪造基因一致性，双重驯化是两个起源，而不是单一的层次结构。

**本书中的使用。** 没有章节使用 *G*ST。[第 14 章](14-population-structure.zh.md)使用 Wright 的 *F*ST 衡量分化。来源说明：[nei-gst](../../theories/nei-gst/THEORY.md)。

### B.4.2 Excoffier 分子方差分析（AMOVA）

**用途。** AMOVA 利用 DNA 单倍型（haplotype）之间的分化，将物种内的分子变异划分到不同的群体细分层次上 [11]。

**输入。** 所有采样单倍型（例如线粒体 DNA 单倍型）两两之间的平方距离矩阵，以及将群体划归到各层次的分组方案 [11]。

**计算内容。** 将成对单倍型距离纳入方差分析框架，得到方差分量以及称为 phi 统计量（phi-statistics）的 *F* 统计量类似物，它们反映各层次上单倍型多样性的相关性 [11]。针对其他数据类型或进化假设更换其他距离矩阵，不会改变这一框架 [11]。显著性通过置换检验（permutation）确定，从而避免了传统方差分析的正态性假设 [11]。在人类线粒体 DNA 中，加入单倍型之间的分子差异能够更好地分辨群体细分 [11]。

**前提与失效情形。** 分组必须是具有生物学意义的层次结构。双重驯化产生的是两个起源，而非单一嵌套层次；克隆同源相同会伪造共享单倍型；葡萄园也不是一个 deme。

**本书中的使用。** 没有章节使用 AMOVA。[第 14 章](14-population-structure.zh.md)仅在常见错误列表中提到了层次结构检验。来源说明：[excoffier-amova](../../theories/excoffier-amova/THEORY.md)。

### B.4.3 Slatkin 条件平均频率

**用途。** 该统计量对局部群体之间的总体基因流水平给出粗略估计 [12]。

**输入。** 若干局部群体中的等位基因频率，以及每个等位基因出现的局部群体数目 [12]。

**计算内容。** 对于等位基因所占据的每一种群体数目，条件平均频率（conditional average frequency）是指恰好在这么多群体中发现的所有等位基因的平均频率 [12]。在无限等位基因模型下对选择、突变和漂变进行的模拟中，它近似独立于选择强度和突变率，但强烈依赖于基因流水平 [12]。在 16 个物种中该指标差异很大，其中部分物种（尤其是蝾螈）的基因流很低 [12]。

**前提与失效情形。** 该方法假设无限等位基因突变模型 [12]。双等位基因 SNP 芯片违反了这一假设，克隆会伪造占据情况和私有等位基因，苗圃小区也不是一个 deme。

**本书中的使用。** 没有章节使用这一统计量。第 14 章给出了岛屿模型中 *F*ST 与迁移个体数之间的关系，那是另一种估计方法。来源说明：[slatkin-conditional-frequency-gene-flow](../../theories/slatkin-conditional-frequency-gene-flow/THEORY.md)。

### B.4.4 Slatkin 私有等位基因估计量

**用途。** 该估计量给出局部群体之间交换的平均迁移个体数 *N*m [13]。

**输入。** 若干局部群体中的等位基因频率，尤其是私有等位基因（private alleles，仅在一个群体中发现的等位基因）的频率，以及每个群体的采样个体数 [13]。

**计算内容。** 在模拟中，*N*m 的对数与私有等位基因平均频率 *p*(1) 的对数近似呈线性关系 [13]。私有等位基因越稀有，意味着 *N*m 越大。这一关系对除 *N*m 和样本大小之外的参数相对不敏感，且对样本大小的依赖提供了粗略的校正方法 [13]。在 16 个物种中，估计的 *N*m 从远大于 1 到小于 0.1 不等，证实了 Slatkin（1981）的定性分析 [12, 13]。

**前提与失效情形。** 该估计量需要来自同一亚群化物种的各个局部群体、且样本大小已知的样本 [13]。克隆同源相同和苗圃芽变（nursery sports）会伪造私有等位基因，葡萄园小区也不是局部群体。

**本书中的使用。** 没有章节使用这一估计量，也没有章节讨论私有等位基因。来源说明：[slatkin-private-allele-gene-flow](../../theories/slatkin-private-allele-gene-flow/THEORY.md)。

### B.4.5 Lewontin–Krakauer 检验

**用途。** 该检验询问群体间的分化在不同基因座之间的变异是否超出了共同繁殖结构所允许的范围，若超出则作为选择的证据 [14]。

**输入。** 若干群体中多个多态基因座上的等位基因频率，或同一群体在多个时间点上的等位基因频率 [14]。

**计算内容。** 对每个基因座，表观近交系数（apparent inbreeding coefficient）为 *F* = *s*(*p*)²/(*p*(1 − *p*))，其中 *s*(*p*)² 是群体间等位基因频率的方差，*p* 是平均频率 [14]。本附录取 *s*(*p*)² 的分母为 *n*，即群体数。文献中 *n* 与 *n* − 1 两种写法都有；在只有两个群体时，两种写法相差 2 倍。这是本书采用的约定，并不归因于 1973 年的论文。繁殖结构应当对所有基因座产生同等影响，因此 *F* 在基因座间的显著异质性被视为选择的证据；该论文给出了 *F* 的统计性质及异质性检验方法 [14]。人类多态基因在全球范围内表现出高度显著的异质性，而油橄榄实蝇（*Dacus oleae*）的时间变异则没有 [14]。

**前提与失效情形。** 各群体必须共享同一繁殖结构 [14]。双重驯化和人类运输打破了这一前提，嫁接品种和葡萄园不是 deme，克隆同源相同会伪造 *F*，主成分图也不是离群位点表。

**本书中的使用。** 没有章节提及这一检验。[第 14 章](14-population-structure.zh.md)警告说，在存在距离隔离时，不要用非空间的岛屿模型作为层次结构检验或离群位点检验的零模型。[第 9 章](09-hard-soft-sweeps.zh.md)讨论了经验离群值扫描，并在常见错误中指出，没有模拟的中性分布就把经验离群值当作选择的证明。[第 12 章](12-introgression-hybrid-speciation.zh.md)指出 *D* 的离群值聚集在低多样性区。[附录 A](appendix-a-rejected-claims-pitfalls.zh.md)同样写明，没有模拟的中性分布，经验离群值不能证明选择。来源说明：[lewontin-krakauer-fst-outliers](../../theories/lewontin-krakauer-fst-outliers/THEORY.md)。

## B.5 基于多态、分化与谱系的检验

### B.5.1 Hudson–Kreitman–Aguadé（HKA）检验

**用途。** 该检验核查中性理论的一项预测：在物种间进化较快的基因组区域，在物种内也应当具有更高的变异度 [15]。

**输入。** 来自至少两个基因组区域的序列数据：用于衡量分化的种间比较，以及来自至少一个物种的同一区域的种内多态样本 [15]。

**计算内容。** 在恒定速率的中性模型下，种间分化高的区域应当在种内表现出高多态性，HKA 检验是对这一预测的保守统计检验 [15]。在黑腹果蝇（*Drosophila melanogaster*）和塞舌尔果蝇（*D. sechellia*）中，该检验在 *Adh* 及其 5′ 侧翼序列区域拒绝了该模型，其偏离方向与编码区的平衡多态（balanced polymorphism）一致 [15]。

**前提与失效情形。** 该检验需要可比的同源区域、种内样本以及真正的种间比较 [15]。品种集合不是两个物种加一个随机样本，克隆同源相同会伪造多态性，驯化也不是物种分化。

**本书中的使用。** 没有章节使用这一检验。第 3 章使用的是 McDonald–Kreitman 检验（图 3.3），那是另一种比较多态与分化的方法。来源说明：[hka-test](../../theories/hka-test/THEORY.md)。

### B.5.2 Fu–Li 中性检验

**用途。** 这些检验通过比较样本谱系外枝和内枝上的突变，询问 DNA 样本中的所有突变是否都是中性的 [16]。

**输入。** 来自单个群体的 DNA 序列随机样本 [16]。

**计算内容。** 外部突变（external mutations）发生在通向单条序列的枝上，内部突变（internal mutations）发生在由多条序列共享的枝上 [16]。在中性条件下，外部突变的期望数目为 *θ* = 4*N*e*μ*，其中 *μ* 是每个基因每代的突变率，且与样本大小无关 [16]。选择会使外部突变计数偏离这一数值，而内部突变计数受影响较小 [16]。结合两种常见的 *θ* 估计量，这些性质构成了多种检验，包括 Fu 和 Li 的 *D* 和 *F* [16]。

**前提与失效情形。** 这些检验需要来自单一群体的随机样本 [16]。模仿选择的群体历史也会改变外部突变计数。克隆私有 SNP 不是外部突变，克隆同源相同会伪造它们。

**本书中的使用。** 没有章节使用这些检验。[第 5 章](05-coalescent.zh.md)计算的是 Tajima’s *D*，它不区分外枝与内枝。来源说明：[fu-li-tests](../../theories/fu-li-tests/THEORY.md)。

## B.6 方法选择

| 问题 | 方法 | 节 | 输入 |
|---|---|---|---|
| 有限群体能维持多少中性等位基因？ | 无限等位基因模型 [1] | B.2.1 | *N*e, *u* |
| 一个稀有的中性突变需要多久固定？ | Kimura–Ohta 固定时间 [3] | B.2.2 | *N*e, *p* |
| 仅在漂变下，等位基因频率和杂合度如何变化？ | Kimura 1955 漂变模型 [4] | B.2.3 | *N*e, *p* 或 *H*0, *t* |
| 群体内部或群体之间有多少核苷酸多态性？ | Nei–Li *π* [5] | B.3.1 | 序列 |
| 两个群体在等位基因频率上相距多远？ | Nei 距离 *D* [6] | B.3.2 | 等位基因频率 |
| 如何用少量个体估计杂合度和遗传距离？ | Nei 1978 [7] | B.3.3 | 等位基因频率、多基因座 |
| 当转换和颠换速率不同时，序列距离是多少？ | Kimura 双参数距离 [8] | B.3.4 | 两条序列 |
| 当不同核苷酸对速率不同时，序列距离是多少？ | Tajima–Nei 距离 [9] | B.3.5 | 两条序列 |
| 基因多样性中有多大比例位于亚群之间？ | Nei *G*ST [10] | B.4.1 | 等位基因频率 |
| 单倍型方差如何在不同层次间划分？ | AMOVA [11] | B.4.2 | 单倍型距离 |
| 等位基因的群体占据情况隐含了多少基因流？ | Slatkin 条件平均频率 [12] | B.4.3 | 等位基因频率、占据数 |
| 私有等位基因隐含了多少迁移个体？ | Slatkin 私有等位基因 [13] | B.4.4 | 私有等位基因频率 |
| 某些基因座的群体间分化是否大于其余基因座？ | Lewontin–Krakauer [14] | B.4.5 | 等位基因频率 |
| 多态性和分化在不同区域间是否成比例变化？ | HKA [15] | B.5.1 | 序列、两个物种 |
| 外枝突变是否偏离中性期望？ | Fu–Li [16] | B.5.2 | 序列 |

从问题出发，核对数据是否符合输入栏的要求，并按节号查阅前提条件与局限。来源说明将克隆和近亲视为此处每一种方法的共同问题，因此在对葡萄这类无性繁殖作物应用其中任何一种方法之前，都应先将它们剔除。

![图 B.3](../figures/external/F_appB_methods_selection_overview.png)

**图 B.3. 附录 B 群体基因组学统计量（中性模型、距离、基因流与频谱检验）方法选择总览。** 依据研究问题与数据类型（等位基因频率、多位点基因型或 DNA 序列比对），本总览将附录 B 的核心方法划分为四类：**（a）中性理论基准模型（B.2 节）**，用于建立恒定有效群体大小与中性条件下的漂变与固定期望（无限等位基因模型 $\theta = 4N_e\mu$、Kimura–Ohta 平均固定时间 $4N_e$ 与 Kimura 1955 扩散模型）；**（b）多样性与遗传距离（B.3 节）**，用于度量群体内多态性与两两分化（Nei–Li 核苷酸多样性 $\pi$、Nei 遗传距离 $D$ 与无偏杂合度 $H$、Kimura 双参数 K2P 距离及 Tajima–Nei 距离）；**（c）群体分化与基因流（B.4 节）**，用于解析群体结构、迁移量 $N_m$ 与离群位点（Nei 基因多样性分化 $G_{ST}$、Excoffier AMOVA、Slatkin 条件平均频率与私有等位基因估计量、Lewontin–Krakauer 检验）；**（d）多态性、分化与谱系中性检验（B.5 节）**，用于区分中性、选择与群体历史（HKA 检验与 Fu–Li $D$/$F$ 检验）。各列底部给出对应方法的核心假设与使用注意事项。本书原创示意图。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。图中文字为英文。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 B.1](../figures/external/stdpopsim2020_fig2_human_ne_methods.jpg)

**图 B.1.** stdpopsim 标准模型库：不同方法推断的人类有效群体大小历史的比较。 原样转载自 Adrion JR, Cole CB, Dukler N 等 (2020) A community-maintained standard library of population genetic models. *eLife* 9:e54967, Fig. 2. https://doi.org/10.7554/eLife.54967。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 B.2](../figures/external/admixgraph2023_fig2_method_comparison.png)

**图 B.2.** 混合图（admixture graph）推断方法的比较。 原样转载自 Nielsen SV, Vaughn AH, Leppälä K 等 (2023) Bayesian inference of admixture graphs on Native American and Arctic populations. *PLOS Genetics* 19:e1010410, Fig. 2. https://doi.org/10.1371/journal.pgen.1010410。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Kimura M, Crow JF (1964) The number of alleles that can be maintained in a finite population. *Genetics* 49:725-738. https://doi.org/10.1093/genetics/49.4.725
2. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
3. Kimura M, Ohta T (1969) The average number of generations until fixation of a mutant gene in a finite population. *Genetics* 61:763-771. https://doi.org/10.1093/genetics/61.3.763
4. Kimura M (1955) Solution of a process of random genetic drift with a continuous model. *Proceedings of the National Academy of Sciences* 41:144-150. https://doi.org/10.1073/pnas.41.3.144
5. Nei M, Li WH (1979) Mathematical model for studying genetic variation in terms of restriction endonucleases. *Proceedings of the National Academy of Sciences* 76:5269-5273. https://doi.org/10.1073/pnas.76.10.5269
6. Nei M (1972) Genetic distance between populations. *The American Naturalist* 106:283-292. https://doi.org/10.1086/282771
7. Nei M (1978) Estimation of average heterozygosity and genetic distance from a small number of individuals. *Genetics* 89:583-590. https://doi.org/10.1093/genetics/89.3.583
8. Kimura M (1980) A simple method for estimating evolutionary rates of base substitutions through comparative studies of nucleotide sequences. *Journal of Molecular Evolution* 16:111-120. https://doi.org/10.1007/bf01731581
9. Tajima F, Nei M (1984) Estimation of evolutionary distance between nucleotide sequences. *Molecular Biology and Evolution* 1:269-285. https://doi.org/10.1093/oxfordjournals.molbev.a040317
10. Nei M (1973) Analysis of gene diversity in subdivided populations. *Proceedings of the National Academy of Sciences* 70:3321-3323. https://doi.org/10.1073/pnas.70.12.3321
11. Excoffier L, Smouse PE, Quattro JM (1992) Analysis of molecular variance inferred from metric distances among DNA haplotypes: application to human mitochondrial DNA restriction data. *Genetics* 131:479-491. https://doi.org/10.1093/genetics/131.2.479
12. Slatkin M (1981) Estimating levels of gene flow in natural populations. *Genetics* 99:323-335. https://doi.org/10.1093/genetics/99.2.323
13. Slatkin M (1985) Rare alleles as indicators of gene flow. *Evolution* 39:53-65. https://doi.org/10.1111/j.1558-5646.1985.tb04079.x
14. Lewontin RC, Krakauer J (1973) Distribution of gene frequency as a test of the theory of the selective neutrality of polymorphisms. *Genetics* 74:175-195. https://doi.org/10.1093/genetics/74.1.175
15. Hudson RR, Kreitman M, Aguadé M (1987) A test of neutral molecular evolution based on nucleotide data. *Genetics* 116:153-159. https://doi.org/10.1093/genetics/116.1.153
16. Fu YX, Li WH (1993) Statistical tests of neutrality of mutations. *Genetics* 133:693-709. https://doi.org/10.1093/genetics/133.3.693
