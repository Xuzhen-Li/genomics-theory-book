# 附录 B 方法：距离、基因流与频率谱

本附录收录十五种方法和模型。它们在仓库中均附有来源说明，正文章节未作展开。各条目依次交代待答问题、所需数据、计算内容与失效情形，并注明全书哪些章节（如有）使用了它。

## B.1 如何使用本附录

这些条目皆为分析工具，不构成独立理论。内容涵盖等位基因数目与漂变模型、多样性与遗传距离度量、分化与基因流估计量，以及两项中性检验。每个条目分为五个部分。**用途。**点明所要回答的问题。**输入。**列出所需数据。**计算内容。**用文字阐明计算方式并界定各符号。**前提与失效情形。**列举方法所依赖的前提，说明条件不成立时何以产生误导。**本书中的使用。**注明使用该方法或其结果的章节，若无章节涉及则如实说明。方括号中的编号标明该陈述引自对应文献；无编号的陈述则反映所链来源说明（source note）的判断。B.6 节将全部十五种方法汇总于一张表中。

有一项共性提醒适用于全部条目。葡萄栽培品种依靠扦插繁殖，同品种的多株个体不过是同一基因型的无性拷贝，并非从有性基因库中独立抽样所得。人类还曾将葡萄谱系跨区域迁移，况且葡萄在两处独立驯化 [2]。来源说明在剔除克隆和近亲之后，仅选取 Dong 等 [2] 的野生葡萄（*Vitis sylvestris*）材料作为对照集，同时注明 Dong 等本人并未运行这些方法。各条目“前提与失效情形”的末句，均指出了对该法影响最大的失真来源。

## B.2 来自中性理论的模型与工具

### B.2.1 无限等位基因模型

**用途。** 假定每次突变都产生新等位基因。在此前提下，模型预测有限群体在单个基因座上能维持多少中性等位基因[1]。

**输入。** 所需参数只有两个。其一是有效群体大小 *N*e（漂变程度相当的理想随机交配群体规模），其二是单个基因座每代的突变率 *u*[1]。

**计算内容。** 中性条件下，有效等位基因数（effective number of alleles）为 4*N*e*u* + 1[1]。潜在等位基因数目近乎天文数字，不会出现两次突变产生同一等位基因的情形。两个状态相同（identical in state，即可观测形式一致）的基因拷贝，因而必然同源相同（identical by descent，源自同一祖先基因的拷贝）[1]。

**前提与失效情形。** 模型要求有限有性群体具备明确的 *N*e，且回复突变与重复突变可忽略不计[1]。SNP 芯片的观测对象局限在有限且多为双等位基因的状态集内，同一位点的 SNP 与同一转座元件家族的插入均会反复发生。模型对这类数据拟合不佳。在品种资源圃中，单一 *N*e 无从谈起，克隆间的状态相同也不等于同源相同。

**本书中的使用。** 正文未按名称介绍这一模型。不过，[第 5 章](05-coalescent.zh.md)讨论的 Ewens（1972）抽样理论，以及[第 9 章](09-hard-soft-sweeps.zh.md)图 9.2a 依赖的 Ewens 抽样公式，均建立在这一模型之上。第 5 章其余部分改用无限位点模型（infinite-sites model），属于另一套突变模型。来源说明：[infinite-alleles](../../theories/infinite-alleles/THEORY.md)。

### B.2.2 Kimura–Ohta 平均固定时间

**用途。** 公式估算新突变基因达到固定（频率为 1）的平均世代数。统计对象仅限于最终确实固定的突变 [3]。

**输入。** 有效群体大小 *N*e 与该突变的起始频率 *p* [3]。

**计算内容。** Kimura 和 Ohta 借助扩散近似（diffusion approximation），分别推导了排除丢失情形的平均固定时间，以及排除固定情形的平均丢失时间 [3]。对于起始频率为 *p* 的中性突变，平均固定时间等于负 4*N*e 乘以 (1 − *p*)/*p* 再乘以 (1 − *p*) 的自然对数。当 *p* 趋近于零时，这一数值趋近于 4*N*e 代。作者还通过蒙特卡罗模拟检验了中性与基因选择（genic selection）两种情形 [3]。

**前提与失效情形。** 4*N*e 这一结果要求中性前提。群体还须是有限的随机交配群体，具备明确的 *N*e [3]。嫁接扦插绕开了走向固定的有性随机游走，克隆年龄充当不了固定时钟，克隆私有变异也谈不上正在趋向固定的替代。

**本书中的使用。** 全书各章均未用到这一公式。第 3 章讨论了 Kimura 和 Ohta 后来发表的一篇多态阶段论文（1971）；第 4 章（图 4.2）采用的是新突变的固定概率，并未涉及固定时间。来源说明：[kimura-ohta-time-to-fixation](../../theories/kimura-ohta-time-to-fixation/THEORY.md)。

### B.2.3 Kimura 随机遗传漂变（1955）

**用途。** 模型仅考虑随机遗传漂变的作用。它刻画等位基因频率分布与杂合度如何随时间演变 [4]。

**输入。** 包括有效群体大小 *N*e、起始等位基因频率 *p*（或起始杂合度 *H*0），以及以世代计的时间 *t* [4]。Kimura 原文记作 *N*，此处按本附录惯例改记 *N*e。

**计算内容。** Fisher 和 Wright 曾求解过稳定衰减的终态，Kimura 则给出了趋向这一终态的完整时间依赖解 [4]。在连续（扩散）模型中，未固定类别的等位基因频率密度可展开为 Gegenbauer 多项式之和，各项均随 *t*/*N*e 呈指数衰减 [4]。按此扩散近似，杂合度每代以 1/(2*N*e) 的速率下降，即 *H*t = *H*0 e^(−*t*/2*N*e) [4]。对应的离散世代因子为 (1 − 1/(2*N*e))^t。若从 *p* = 0.5 起步，约经 2*N*e 代，未固定类别的分布便趋近于平坦 [4]。

**前提与失效情形。** 这一解建立在理想群体假设之上。群体须为有效大小 *N*e 的随机交配二倍体，世代不重叠，且无选择、突变或迁移干扰 [4]。嫁接克隆跳过了配子的随机抽样，克隆年龄无法折算为世代时间 *t*，克隆间的同源相同还会造成虚假杂合度。

**本书中的使用。** 正文未引用此文，也未采用杂合度衰减公式。第 14 章引用的 Kimura 和 Weiss 踏脚石模型论文属另一篇文献。来源说明：[kimura-stochastic-drift](../../theories/kimura-stochastic-drift/THEORY.md)。

## B.3 多样性与距离

### B.3.1 Nei–Li 核苷酸多样性

**用途。** 用以刻画群体内的 DNA 多态性，即核苷酸多样性 *π*。它同样度量两个群体之间的净分化（net divergence） [5]。

**输入。** 需要来自一个或两个群体的同源 DNA 序列，连同各序列的频率 *x*i，以及序列 *i* 与 *j* 间存在差异的位点比例 *r*ij [5]。原文最初面向线粒体 DNA 限制性酶切位点数据 [5]。

**计算内容。** *π* 定义为随机抽取两条序列时每个位点的平均核苷酸差异，计算方式是对所有序列对求 *x*i × *x*j × *r*ij 之和 [5]。这是以 *x*i *x*j 加权的群体写法。面对由 *n* 条序列组成的样本，无偏估计还须乘以 *n*/(*n* − 1)。当 *n* = 10 时，两者相差 10/9 倍。本书各章及 pixy 等工具报告的是不同序列对差异的均值，采用的正是样本写法。对于亲缘相近的两个群体 *X* 和 *Y*，可通过净差异 *δ* = *π*XY − (*π*X + *π*Y)/2 扣除共享的祖先多态性 [5]。

**前提与失效情形。** 计算必须基于同源序列。经过筛选确认（ascertained）的 SNP 芯片基因型无法满足要求。克隆个体会引入虚假的两两一致性从而扭曲 *π*，苗圃小区也不构成群体。

**本书中的使用。** 第 [4](04-nearly-neutral-theory.zh.md)、[5](05-coalescent.zh.md) 和 [8](08-linked-selection.zh.md) 章均使用了 *π*。第 4 章分群体计算 *π*N 和 *π*S，第 5 章将 *π* 与 Watterson 的 *θ* 及 Tajima’s *D* 一并计算，第 8 章按窗口计算 *π* 并检验其与重组率的相关性。三章均未引用 Nei 和 Li。来源说明：[nei-li-nucleotide-diversity](../../theories/nei-li-nucleotide-diversity/THEORY.md)。

### B.3.2 Nei 遗传距离

**用途。** 依据等位基因频率度量群体间分化。该指标随隔离时间延长而增大 [6]。

**输入。** 来自两个或多个群体的等位基因频率。数据须采自随机个体样本 [6]。

**计算内容。** 定义式为 *D* = −ln *I*，其中 *I* 表示两群体间归一化的基因一致性（normalized identity of genes） [6]。*D* 反映每个基因座上累积的等位基因差异。若每年的基因替代速率保持恒定，*D* 在生殖隔离下与分化时间呈线性关系，在某些迁移模型下则与地理距离或面积呈线性关系 [6]。它适用于任何生物，不受倍性或交配方式限制 [6]。

**前提与失效情形。** 线性时间关系依赖恒定的替代速率 [6]。品种的主成分图无从等同于距离树，品种集合并非一对随机群体，克隆拷贝还会给出虚假的基因一致性。

**本书中的使用。** 全书没有章节提及这一距离。[第 14 章](14-population-structure.zh.md)图 14.1 虽展示了拟南芥（*Arabidopsis thaliana*）材料间的成对遗传距离，但该图系转载自已发表文献。来源说明：[nei-genetic-distance](../../theories/nei-genetic-distance/THEORY.md)。

### B.3.3 Nei 无偏杂合度与遗传距离（1978）

**用途。** 用少量个体估算平均杂合度与遗传距离会产生系统偏差。这组估计量专门用于校正此类偏差 [7]。

**输入。** 少量个体在大量基因座上的等位基因频率 [7]。

**计算内容。** Nei 评估了样本杂合度与样本遗传距离中的偏差，推导出两者的无偏估计公式 [7]。当所测基因座很多且杂合度较低时，少量个体已足够估计平均杂合度。遗传距离的估计亦然。只要遗传距离较大且两群体杂合度均低，少量个体就足以给出估计 [7]。

**前提与失效情形。** 计算依赖随机个体样本与大量基因座 [7]。连锁或经筛选确认的芯片标记违背这一前提，克隆拷贝会带来虚假杂合度，苗圃品种名录更不能充当小型有性样本。

**本书中的使用。** 全书无章节引用或使用这组估计量。来源说明：[nei-unbiased-distance](../../theories/nei-unbiased-distance/THEORY.md)。

### B.3.4 Kimura 双参数距离

**用途。** 分别考量转换（transition）与颠换（transversion）两类碱基变化。借此估算两条同源序列间的进化距离与碱基替代速率 [8]。

**输入。** 两条完成比对的同源序列。其中 *P* 代表发生转换差异（嘌呤互变或嘧啶互变）的位点比例，*Q* 代表发生颠换差异（嘌呤与嘧啶互变）的位点比例。若要推算替代速率，还需给定分化时间 *T* [8]。

**计算内容。** 单位点距离记作 *K* = −½ ln[(1 − 2*P* − *Q*) × √(1 − 2*Q*)] [8]。年均速率为 *k* = *K*/(2*T*) [8]。对于密码子第三位点的同义变化，其分量 *K*′S 为 −½ ln(1 − 2*P* − *Q*) [8]。在珠蛋白基因中，同义替代速率远高于改变氨基酸的替代速率 [8]。

**前提与失效情形。** 输入须为同源序列，不适用于芯片基因型。参数 *T* 还必须代表分离谱系的分化时间 [8]。嫁接克隆跳过了生殖系时间 *T*，克隆年龄无从等同于 *T*，克隆的状态相同也会导致 *P* 与 *Q* 失真。

**本书中的使用。** 正文中未曾提及这一距离。[第 6 章](06-molecular-clock.zh.md)图 6.2 模拟分子钟变异时虽采用了成对距离，却并未调用这一公式。来源说明：[kimura-two-parameter-distance](../../theories/kimura-two-parameter-distance/THEORY.md)。

### B.3.5 Tajima–Nei 距离

**用途。** 允许不同核苷酸对具备各自的替代速率。在此条件下，估算两条同源序列间每位点的平均替代数 [9]。

**输入。** 两条比对好的同源 DNA 序列 [9]。

**计算内容。** 在各核苷酸对替代速率不等的条件下，公式直接给出单位点的平均替代数 *δ* [9]。其推导基于等输入模型（equal-input model）；模拟检验表明，只要 *δ* 不超过 1，该方法在多种替代模式下均可给出较准确的估计，且不适用的情形少于同期同类方法 [9]。配套方法可估计插入缺失引起的核苷酸变化 [9]。

**前提与失效情形。** 模拟证据仅支持 *δ* 不超过 1 的情形 [9]。SNP 芯片数据不能当作序列，一对栽培品种并非两个物种，克隆年龄也无法充当分化时间。

**本书中的使用。** 各章均未采用这一距离。第 5 章虽引用了 Tajima 在 1983 年和 1989 年关于两两差异与 Tajima’s *D* 的工作，但那属于不同方法。来源说明：[tajima-nei-distance](../../theories/tajima-nei-distance/THEORY.md)。

## B.4 分化与基因流

### B.4.1 Nei 基因多样性划分（*G*ST）

**用途。** 将亚群化群体的基因多样性拆分为亚群内与亚群间两部分。借此同时给出群体分化的绝对与相对度量 [10]。

**输入。** 两个或多个亚群的等位基因频率。若存在嵌套分组，也可一并纳入 [10]。

**计算内容。** 总基因多样性 *H*T（随机抽取两个基因彼此不同的概率）可分解为亚群内平均多样性 *H*S 与亚群间多样性 *D*ST 之和 [10]。相对分化系数 *G*ST 定义为 *D*ST/*H*T，在双等位基因情形下等价于加权平均的 *F*ST [10]。这一分解不限等位基因数目与交配体制，在突变、选择和迁移的任意组合下均成立 [10]。来源说明另以定义式列出了剔除自身比较的亚群间绝对多样性 *D*m = *s* *D*ST/(*s* − 1)（*s* 为亚群数），以及 Nei 的 *R*ST = *D*m/*H*S。此处的 *R*ST 不同于 Slatkin（1995）的微卫星 *R*ST，二者属不同统计量。针对更深层次的嵌套结构，同一来源说明还记有 *H*T = *H*C + *D*CS + *D*ST。

**前提与失效情形。** 这一代数分解不以平衡态或特定交配体制为前提 [10]。不过，所划亚群必须是真实的有性 deme。葡萄园或品种名称不能当作亚群，克隆拷贝会造成虚假的基因一致性，双重驯化对应两支起源，无从归入单一层次结构。

**本书中的使用。** 正文未采用 *G*ST。[第 14 章](14-population-structure.zh.md)采用 Wright 的 *F*ST 度量群体分化。来源说明：[nei-gst](../../theories/nei-gst/THEORY.md)。

### B.4.2 Excoffier 分子方差分析（AMOVA）

**用途。** AMOVA 依据 DNA 单倍型（haplotype）之间的分化信息展开分析。它将物种内的分子变异逐级拆解到不同的群体细分层次上 [11]。

**输入。** 全部采样单倍型（例如线粒体 DNA 单倍型）的两两平方距离矩阵。同时需提供将群体划归各层次的分组方案 [11]。

**计算内容。** 成对单倍型距离被直接纳入方差分析框架。由此算出方差分量，以及称为 phi 统计量（phi-statistics）的 *F* 统计量类似物，用以刻画各层次单倍型多样性的相关性 [11]。即便针对其他数据类型或进化假设替换距离矩阵，整体框架依旧不变 [11]。显著性交由置换检验（permutation）判定，从而避开传统方差分析的正态性假设 [11]。在人类线粒体 DNA 数据中，纳入单倍型间的分子差异能够更敏锐地分辨群体细分 [11]。

**前提与失效情形。** 分组必须对应具有生物学意义的层次结构。双重驯化留下的是两支起源，难以归入单一嵌套层次；克隆同源相同会带来虚假的共享单倍型；葡萄园本身也构不成 deme。

**本书中的使用。** 全书均未用到 AMOVA。[第 14 章](14-population-structure.zh.md)只在常见错误列表中提及层次结构检验。来源说明：[excoffier-amova](../../theories/excoffier-amova/THEORY.md)。

### B.4.3 Slatkin 条件平均频率

**用途。** 粗略估计局部群体间的总体基因流水平 [12]。

**输入。** 若干局部群体的等位基因频率。同时记录各等位基因所出现的局部群体数目 [12]。

**计算内容。** 按等位基因占据的群体数目分组，条件平均频率（conditional average frequency）即恰好出现在该数目群体中的所有等位基因的平均频率 [12]。在无限等位基因模型下联合模拟选择、突变与漂变，结果发现该统计量近乎独立于选择强度和突变率，却高度依赖基因流水平 [12]。这一指标在 16 个物种间差异悬殊。部分物种（尤其是蝾螈）的基因流极低 [12]。

**前提与失效情形。** 统计量以无限等位基因突变模型为前提 [12]。双等位基因 SNP 芯片直接违背了这一假设，克隆拷贝会制造虚假的占据情况与私有等位基因，苗圃小区同样构不成 deme。

**本书中的使用。** 正文未采用这一统计量。第 14 章给出了岛屿模型下 *F*ST 与迁移个体数的关系，属于另一种估计方法。来源说明：[slatkin-conditional-frequency-gene-flow](../../theories/slatkin-conditional-frequency-gene-flow/THEORY.md)。

### B.4.4 Slatkin 私有等位基因估计量

**用途。** 估计局部群体间交换的平均迁移个体数 *N*m [13]。

**输入。** 各局部群体的采样个体数与等位基因频率。其中尤其需要私有等位基因（private alleles，即仅见于单个群体的等位基因）的频率 [13]。

**计算内容。** 模拟结果显示，*N*m 的对数与私有等位基因平均频率 *p*(1) 的对数近似呈线性关系 [13]。私有等位基因越稀有，意味着 *N*m 越大。除 *N*m 与样本大小外，这一关系对其他参数相对不敏感，文中也给出了针对样本大小的粗略校正方法 [13]。在 16 个物种中，所估 *N*m 跨越远大于 1 至小于 0.1 的区间，印证了 Slatkin（1981）的定性分析 [12, 13]。

**前提与失效情形。** 样本须采自同一亚群化物种的各个局部群体。此外，各群体的样本大小必须已知 [13]。克隆同源相同与苗圃芽变（nursery sports）会凭空造出虚假的私有等位基因，葡萄园小区也成不了局部群体。

**本书中的使用。** 全书未曾使用这一估计量。正文也未讨论私有等位基因。来源说明：[slatkin-private-allele-gene-flow](../../theories/slatkin-private-allele-gene-flow/THEORY.md)。

### B.4.5 Lewontin–Krakauer 检验

**用途。** 检验群体间分化在不同基因座间的离散程度，判断是否超出共同繁殖结构所容许的范围。一旦超出，便视作选择的证据 [14]。

**输入。** 若干群体多个多态基因座上的等位基因频率。也可改用同一群体多个时间点的等位基因频率 [14]。

**计算内容。** 对单个基因座，表观近交系数（apparent inbreeding coefficient）写作 *F* = *s*(*p*)²/(*p*(1 − *p*))，其中 *s*(*p*)² 为群体间等位基因频率的方差，*p* 为平均频率 [14]。本附录取 *s*(*p*)² 的分母为群体数 *n*。文献中 *n* 与 *n* − 1 两种写法并见；仅有两个群体时，二者相差 2 倍。这属于本书体例约定，不归于 1973 年原论文。共同的繁殖结构理应对各基因座一视同仁，故 *F* 在基因座间呈现显著异质性即可作为选择的证据；原论文给出了 *F* 的统计性质及异质性检验方法 [14]。在实证结果中，人类全球多态基因表现出高度显著的异质性，油橄榄实蝇（*Dacus oleae*）的时间变异则未现显著异质性 [14]。

**前提与失效情形。** 各群体必须共享同一繁殖结构 [14]。双重驯化与人类运输打破了这一前提，嫁接品种和葡萄园均非 deme，克隆同源相同会导致 *F* 失真，主成分图也替代不了离群位点表。

**本书中的使用。** 各章均未提及这一检验。[第 14 章](14-population-structure.zh.md)提醒读者，面对距离隔离时，切勿以非空间的岛屿模型充当层次结构检验或离群位点检验的零模型。[第 9 章](09-hard-soft-sweeps.zh.md)讨论了经验离群值扫描，并在常见错误中点明：缺乏模拟中性分布时，不能把经验离群值当作选择的证明。[第 12 章](12-introgression-hybrid-speciation.zh.md)指出，*D* 的离群值聚集在低多样性区。[附录 A](appendix-a-rejected-claims-pitfalls.zh.md)同样写明，缺少模拟中性分布时，经验离群值不足以证明选择。来源说明：[lewontin-krakauer-fst-outliers](../../theories/lewontin-krakauer-fst-outliers/THEORY.md)。

## B.5 基于多态、分化与谱系的检验

### B.5.1 Hudson–Kreitman–Aguadé（HKA）检验

**用途。** 检验中性理论的一项预测。种间进化较快的基因组区域，在种内也应呈现更高的变异度 [15]。

**输入。** 至少两个基因组区域的序列数据。数据须包含用于衡量分化的种间比较，以及至少一个物种在相同区域的种内多态样本 [15]。

**计算内容。** HKA 检验是一种保守的统计检验。在恒定速率的中性模型下，种间分化高的区域在种内也应具备高多态性，该法专门检验这一预测 [15]。在黑腹果蝇（*Drosophila melanogaster*）和塞舌尔果蝇（*D. sechellia*）中，*Adh* 及其 5′ 侧翼序列区域拒绝了该模型，偏离方向与编码区的平衡多态（balanced polymorphism）一致 [15]。

**前提与失效情形。** 须有可比同源区域、种内样本及真实种间比较 [15]。品种集合不能视作两个物种加随机样本，克隆同源相同会制造虚假多态性，驯化过程也不能等同于物种分化。

**本书中的使用。** 正文未用到这一检验。第 3 章（图 3.3）采用的是 McDonald–Kreitman 检验，属于另一种比较多态与分化的方法。来源说明：[hka-test](../../theories/hka-test/THEORY.md)。

### B.5.2 Fu–Li 中性检验

**用途。** 对比样本谱系外枝与内枝上的突变分布。以此检验 DNA 样本中的全部突变是否均符合中性假设 [16]。

**输入。** 采自单个群体的随机 DNA 序列样本 [16]。

**计算内容。** 外部突变（external mutations）发生在通向单条序列的枝上。内部突变（internal mutations）则发生在多条序列共享的枝上 [16]。中性条件下，外部突变的期望数目恒为 *θ* = 4*N*e*μ*（*μ* 为每个基因每代的突变率），且不受样本大小影响 [16]。选择会使外部突变计数偏离这一数值，内部突变计数受影响则小得多 [16]。结合两种常见的 *θ* 估计量，上述性质衍生出多项检验，其中包括 Fu 与 Li 的 *D* 和 *F* [16]。

**前提与失效情形。** 检验要求来自单一群体的随机样本 [16]。能够模仿选择信号的群体历史同样会改变外部突变计数。克隆私有 SNP 算不上外部突变，克隆同源相同会制造出虚假的外部突变。

**本书中的使用。** 全书没有章节采用这些检验。[第 5 章](05-coalescent.zh.md)计算的 Tajima’s *D* 并不区分外枝与内枝。来源说明：[fu-li-tests](../../theories/fu-li-tests/THEORY.md)。

## B.6 方法选择

| 问题 | 方法 | 节 | 输入 |
|---|---|---|---|
| 有限群体能维持多少中性等位基因？ | 无限等位基因模型[1] | B.2.1 | *N*e, *u* |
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

选用方法时应从研究问题出发。先核对现有数据是否满足输入栏的要求，再按节号查明对应的前提与局限。来源说明指出，克隆与近亲对本附录全部方法皆构成隐患；因此，在将上述任一方法应用于葡萄这类无性繁殖作物前，务必先剔除克隆和近亲材料。

![图 B.3](../figures/external/F_appB_methods_selection_overview.png)

**图 B.3. 附录 B 群体基因组学统计量（中性模型、距离、基因流与频谱检验）方法选择总览。** 依据研究问题与数据类型（等位基因频率、多位点基因型或 DNA 序列比对），本总览将附录 B 的核心方法划分为四类：**（a）中性理论基准模型（B.2 节）**，用于建立恒定有效群体大小与中性条件下的漂变与固定期望（无限等位基因模型 $\theta = 4N_e\mu$、Kimura–Ohta 平均固定时间 $4N_e$ 与 Kimura 1955 扩散模型）；**（b）多样性与遗传距离（B.3 节）**，用于度量群体内多态性与两两分化（Nei–Li 核苷酸多样性 $\pi$、Nei 遗传距离 $D$ 与无偏杂合度 $H$、Kimura 双参数 K2P 距离及 Tajima–Nei 距离）；**（c）群体分化与基因流（B.4 节）**，用于解析群体结构、迁移量 $N_m$ 与离群位点（Nei 基因多样性分化 $G_{ST}$、Excoffier AMOVA、Slatkin 条件平均频率与私有等位基因估计量、Lewontin–Krakauer 检验）；**（d）多态性、分化与谱系中性检验（B.5 节）**，用于区分中性、选择与群体历史（HKA 检验与 Fu–Li $D$/$F$ 检验）。各列底部给出对应方法的核心假设与使用注意事项。本书原创示意图。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。图中文字为英文。

## 补充图（开放来源）

以下插图取自开放获取论文、Wikimedia Commons 及公有领域来源。每条图注均标明了出处与许可。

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
