# 第 16 章 垃圾 DNA 与 ENCODE 之争

**地位：人类基因组中有很大的无功能部分已验证；把 ENCODE 的 80% 生化活性解读为功能已被否定。** 比较基因组学发现，人类基因组约 5–11% 处于纯化选择之下，具体数值取决于方法以及功能序列更替的快慢：Rands 等估计为 8.2%（7.1–9.2%），Zoonomia 报道至少 3.32 亿个碱基（约 10.7%）。经过校正的突变负荷计算给出 15% 的上限，而后来的分析认为，任何这类界限都强烈依赖于新突变的适合度效应。转录或蛋白结合之类的生化活性在基因组大部分区域都很常见：ENCODE 2012 年摘要把生化功能赋予基因组的 80%，正文则报道 80.4% 至少参与一次生化 RNA 和/或染色质事件。活性本身并不说明一段序列具有由选择维持的功能。在这些方法给出的范围内，功能部分的确切比例仍有争议。

本仓库相关条目：[c-value-junk-dna](../../theories/c-value-junk-dna/THEORY.md)、[selfish-dna](../../theories/selfish-dna/THEORY.md)、[mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md)、[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)、[drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md)。

## 16.1 内容与历史

### 16.1.1 理论的陈述

大多数真核生物基因组中有很大一部分不具有生物个体层面的功能，这一观点建立在早期观察和基本遗传学原理之上，其中包括 C 值悖论（第 15 章）和突变负荷 [1, 2]。Gregory 后来更愿意使用 C 值之谜这一名称：真核生物基因组大小变化很大，并且与生物体复杂程度无关，而这种变化的起源及其非随机分布仍是未决问题 [67, 68]。当时有两类解释相互对照。突变压力解释把大部分额外 DNA 看作垃圾或自私 DNA。核骨架与整体 DNA 解释则把 DNA 量看作核体积和细胞体积的决定因素，因此对细胞大小的选择可以调整基因组大小 [67, 70, 71]。Pagel 和 Johnstone 认为，物种间核基因组大小的变异支持用垃圾 DNA 解释 C 值悖论 [74]。Gregory 和 Hebert 把 DNA 含量变化的近因与其对生物体的终极后果区分开来 [73]。Lynch 和 Conery 提出，真核生物基因组扩张可以是有效群体大小长期下降的被动结果 [75]。第 15 章完整讨论这些 C 值机制。本章问的是一个更窄的问题：已测序基因组，尤其是人类基因组，有多少处于纯化选择之下，以及这一比例与生化活性有何关系。

1972 年，Ohno 用“垃圾 DNA”指不编码有用产物的序列，并认为基因组中很大一部分是已经失去原有作用的基因残迹 [55]。1980 年，《自然》上的两篇论文认为，许多重复 DNA 之所以扩散，是因为它善于在基因组内复制自身，而不是因为它对生物体有益。Doolittle 和 Sapienza 写道，基因组内的选择会产生唯一“功能”就是在基因组内存续的 DNA，例如转座子，因此无须给它们赋予任何表型功能 [3]；Orgel 和 Crick 把这种 DNA 称为寄生者，并把它作为优势复制子的自然选择来分析 [4]。选择效应意义上的功能，是由选择维持的能力；因果作用意义上的活性，是一段序列所做的事情，不论选择是否维持它 [6, 56]。Graur、Zheng 和 Azevedo 后来按进化含义给基因组功能分类，把选择效应功能与该词的其他用法区分开 [86]。Doolittle 和 Brunet 认为，按选择效应的读法，基因组大部分是垃圾 [85]。一段序列究竟具有由选择维持的功能，还是仅仅凭借自身复制而扩散，正是本章其余部分所要考察的问题。

人类基因组草图已经表明，序列中蛋白编码部分很少。Lander 等估计编码序列约占基因组的 1.5%，散在重复序列占 44.83% [119]。完成的常染色质序列把编码外显子定为约 34 Mb，约占常染色质基因组的 1.2%，非翻译区另覆盖约 21 Mb，约占 0.7% [120]。Clamp 等后来在人类目录中区分了蛋白编码基因与非编码基因 [123]。这些组成数字，是后来约束估计和 ENCODE 生化覆盖率进行比较时的背景（图 16.6）。

### 16.1.2 历史与关键论文

Cavalier-Smith 提出，核 DNA 量通过核骨架作用控制核体积，因此对细胞体积和细胞生长速率的选择可以调整基因组大小 [70]。他后来把这一想法重述为骨架 DNA，并把基因组大小进化当作核结构问题，而不是基因数目问题 [71]。2005 年，他综述了推动核基因组小型化和扩张的进化力量，其中包括经济性、速度和大小 [72]。Gregory 2001 年的综述询问，DNA 含量、细胞大小及相关性状之间的相关，反映的是巧合、共进化还是因果 [67]。他 2005 年的综述比较了植物和动物中的 C 值之谜，并呼吁建立共同的研究计划 [68]。一篇配套文章把序列和基因组大小当作大规模基因组学中相关但不同的问题 [69]。这些论文本身并不能判定人类 DNA 有多少处于纯化选择之下。它们说明，大基因组并不自动等于多基因基因组，也说明整体 DNA 可以有细胞层面的相关，而并不要求每个核苷酸都具有选择效应意义上的序列功能。

ENCODE 项目的启动目标是识别人类基因组中的功能元件 [80]。2007 年的试点项目分析了人类基因组的 1%，并报道其中很大一部分被转录并与染色质标记相关 [81]。2012 年，ENCODE 联盟在人类基因组范围内绘制了转录、转录因子结合、染色质结构和组蛋白修饰图谱，并在摘要中写道这些数据“使我们能够为基因组的 80% 指定生化功能” [5]。同一论文的正文写道，人类基因组的 80.4% 至少在一种细胞类型中参与至少一次生化 RNA 和/或染色质事件 [5]。配套论文描述了人类细胞的转录景观和可及染色质景观 [82, 83]。GENCODE 提供了 ENCODE 所用的参考注释，其中包括长非编码 RNA 目录 [102, 103]。这是众多“垃圾 DNA 已死”的宣告之一 [1]。Graur 等回应说，这与纯化选择保守的部分不到基因组 10% 的估计相矛盾，而且它依据的是因果作用定义的功能，应用前后不一致，并且偏重统计敏感性而不是特异性 [6]。Doolittle 问道，在比我们大得多的基因组中，ENCODE 式元件的数量会如何增长；他认为可能的答案是：ENCODE 的定义把许多在通常生物学意义上没有功能的位点计算在内，或者相同的功能在更大的基因组中分布得更分散 [7]。几位 ENCODE 研究者后来同意，生化活性区域覆盖的基因组比例远大于进化保守区域，必须把生化、进化和遗传证据结合起来 [8]。Brunet 和 Doolittle 随后指出，Kellis 等没有区分因果作用活性与选择效应功能，并且更好的活性检测本身并不能解决关于“功能”含义的分歧 [56]。Kellis 等回应说，生化目录同时包含选择效应元件和因果作用元件，两类元件中的变异都可以影响人类生物学和疾病 [57]。

约束估计在 ENCODE 2012 之前已经在积累。小鼠基因组论文用人和小鼠比较来识别保守序列 [87]。Cooper 等绘制了哺乳动物基因组序列中约束的分布和强度 [88]。Ponting 和 Hardison 综述了人类基因组有多大比例有功能，认为更替会使全真兽类约束低估功能，并估计稳态受选择比例为 10–15% [18]。Ward 和 Kellis 报道，人类基因组约 5% 在哺乳动物间保守，并且至少另有 4% 处于谱系特异约束之下 [84]。这里把这两个已发表数字分开保留；该文并没有给出一个合并后的百分数。Rands 等后来在考虑更替之后估计为 8.2%（7.1–9.2%） [10]。

2015 年，Palazzo 和 Lee 指出，各种推测主要集中在低水平转录为 RNA 的基因组区域，并主张在缺乏功能数据时，恰当的零假设是所讨论的 RNA 属于垃圾 [28]。2017 年，Graur 用突变负荷论证人类基因组的功能部分不能超过 25%。2019 年的更正补回了平均适合度公式中漏掉的因子 2，并把数值上限定为 15% [11, 58]。25% 是 2017 年原始摘要中的数字；它不是当前发表的上限。2020 年，Galeota-Sprung、Sniegowski 和 Ewens 认为，以理想的无突变基因型为参照的负荷界限在经验上并不相关，因为在有限群体中这种基因型几乎不可能出现，而且任何负荷上限都强烈依赖于新有害突变的选择系数 [59]。2020 年，一篇 ENCODE 展望文章报道，该项目于 2003 年启动，旨在绘制人类基因组中的功能元件图谱，并在第三阶段生成了近 100 万个人类和超过 300,000 个小鼠候选顺式调控元件（cCRE）注释，这些元件可能在调控基因表达中发挥功能作用 [29]。2023 年，240 种胎盘哺乳动物的 Zoonomia 比对发现至少 3.32 亿个受约束碱基，约占人类基因组的 10.7% [16]。2024 年，Kuderna 等比对了 239 个灵长类基因组，识别出在灵长类中受约束、但在其他胎盘哺乳动物中不受约束的调控元件 [60]。

## 16.2 预测

### 16.2.1 功能意味着约束

具有由选择维持的功能的 DNA，积累的替换和插入缺失应少于中性 DNA，所以受约束的部分可以估计选择效应意义上的功能部分 [9, 10]。在近缘物种的深度比对上测得的约束，可以找回更宽的哺乳动物比对所漏掉的谱系特异受选择序列 [10, 60]。功能序列的更替意味着，全真兽类比对可能漏掉在人类谱系上曾受选择的位点 [18, 90, 91]。超保守元件是约束的极端：Bejerano 等识别出数百段长度超过 200 bp、在人、小鼠和大鼠中完全相同的片段 [95]。极端保守并不等于不可或缺，这一点在下文的缺失实验中再讨论 [96, 98]。

### 16.2.2 负荷限制功能

突变率固定时，每代新出现的有害突变数随功能部分增加；可承受的最大生育力给出一个上限（图 16.2 和图 16.5） [11]。Haldane 讨论了适合度变异的效应，Muller 后来讨论了人类的突变负荷 [66, 111]。Kimura 用分子进化的高速率论证大多数替换是中性或近中性的，这是互补的说法：大多数 DNA 变化并不由选择维持 [112]。Ohta 讨论了轻微有害的替换 [113]。Kondrashov 询问基因组为何没有被非常轻微的有害突变淹没，并在更早的工作中把有害突变当作有性生殖进化的一个因素 [114, 115]。Lesecque、Keightley 和 Eyre-Walker 重新讨论了人类中的突变负荷悖论 [116]。Agrawal 和 Whitlock 综述了突变负荷，即在有害等位基因丰富的群体中个体的适合度 [117]。Charlesworth 询问人类为何没有死去一百次，并强调答案取决于适合度效应分布以及负荷如何定义 [118]。

在 Graur 的模型中，平均适合度为 w = (1 − 2 μ_del)^n，其中 μ_del 是每个功能位点的有害突变率，n 是功能位点数；替换生育力 1/w 不能无限升高 [11, 58]。2019 年更正之后，这一论证把上限定在 15% [58]。2017 年原始摘要曾给出 25% [11]。图 16.5 是本书使用的相关 Haldane–Muller 计算，并不是对 Graur 已发表表格的重算。它使用单倍体 G = 3.1e9 bp，以及主要点突变率 μ = 1.2e-8 每 bp 每代。一个二倍体合子获得 U = 2 G f μ p 个新有害突变，其中 f 是功能部分，p 是功能 DNA 中突变有害的比例。在乘性选择下，平均适合度为 W = exp(−U)，所需平均生育力为 F_min = 2 exp(U)。当 p = 1 时，F_min = 2 exp(2 G f μ)。在 μ = 1.2e-8 且 p = 1 时，脚本给出 f = 0.082，U = 6.1008，F_min = 8.924292e+02；f = 0.107，U = 7.9608，F_min = 5.732730e+03；f = 0.150，U = 11.1600，F_min = 1.405259e+05；f = 0.250，U = 18.6000，F_min = 2.392805e+08；以及 f = 0.800，U = 59.5200，F_min = 1.413310e+26。在 f = 0.082 时，把 p 降到 0.20、0.10 和 0.05，得到 F_min = 6.775459、3.681157 和 2.713359。在 p = 1 且 f = 0.082 时，μ = 1.0e-8 给出 F_min = 3.228369e+02，μ = 1.5e-8 给出 F_min = 4.101661e+03。截断阈值 T = 5、10 和 20 是示意参数，不是已发表的人类数值。在 f = 0.082、p = 1 且 μ = 1.2e-8 时，乘性适合度为 W_mult = 2.241074e-03；T = 5 的截断给出 W = 4.296278e-01 和 F = 4.655192；T = 10 给出 W = 9.530747e-01 和 F = 2.098471；T = 20 给出 W = 9.999981e-01 和 F = 2.000004。这些数字表明生育力代价对 f、p、μ 和适合度模型有多敏感。它们并不取代 Graur 已发表的上限：2017 年为 25%，2019 年更正后为 15% [11, 58]。Galeota-Sprung 等则把平均适合度与有限群体中可能存在的最适基因型相比较，并得出结论：除非有害突变效应很大，突变负荷不大可能给出很紧的上限 [59]。

### 16.2.3 基因组大部分可有可无

删除不含保守元件的大段非编码区域往往不应有可见效应 [12]。同一预测也适用于某些超保守元件，但需要更谨慎：如果一段序列因选择效应功能而保守，缺失往往应当有影响，但仅有保守性并不能保证可检测的个体层面表型 [95, 96]。Palazzo 和 Gregory 把垃圾 DNA 陈述为对不受约束序列的默认读法 [1]。

### 16.2.4 垃圾大多来自重复序列

无功能部分应主要由转座子及其残迹组成，其中一些被征用 [13, 14]。紧凑的植物基因组应含很少重复序列，而大型作物基因组应主要由转座子 DNA 构成（图 16.4） [61, 62, 63]。植物基因组结构受转座子、多倍化和分级丢失塑造，因此在许多谱系中重复含量与基因组大小一起上升 [125, 126]。已记录的最大真核生物基因组，包括 *Paris japonica* 和 *Tmesipteris oblanceolata*，位于这一跨度的另一端，与 *Utricularia gibba* 相对（图 16.6a） [62, 78, 79]。Hidalgo 等询问基因组大小是否存在上限 [127]。在人类基因组中，各自独立发表的比例相互重叠，并不是一个加总为 100% 的划分：编码外显子、受约束碱基、基因跨度和重复注释计数的是不同类别，而不受约束的内含子和基因间 DNA 并不是一个已发表的互斥类别（图 16.6b） [10, 13, 16, 119, 120, 122]。

## 16.3 支持证据

### 16.3.1 受约束的只是一小部分

PhastCons 保守元件覆盖人类基因组约 3–8%，但在果蝇（37–53%）、秀丽隐杆线虫（18–37%）和酵母（47–68%）的紧凑基因组中比例大得多 [9]。用 29 种哺乳动物，人类基因组至少有 5.5% 处于纯化选择之下 [15]。Cooper 等把约束描述为分布不均，哺乳动物序列中只有少数处于更强的纯化选择之下 [88]。GERP++ 曾被用来识别人类基因组中处于选择约束之下的较高比例，其方法和阈值不能与后来的哺乳动物比对互换 [89]。考虑更替后，Rands 等估计为 8.2%（7.1–9.2%），而自人和小鼠分化以来在两者中都保持约束的只有 2.2%（图 16.1） [10]。Ward 和 Kellis 报道，人类基因组约 5% 在哺乳动物间保守，并且至少另有 4% 处于谱系特异约束之下 [84]。用 240 种哺乳动物基因组，至少 3.32 亿个碱基（约 10.7%）受约束；在 1.01 亿个显著受约束的单碱基中，80% 位于蛋白编码外显子之外，一半没有 ENCODE 注释 [16]。采用不同定义时，fitCons 评分表明自人类与黑猩猩分化以来有 4.2–7.5% 的人类核苷酸影响了适合度 [30]，240 种哺乳动物的单碱基 phyloP 评分识别出 3.3% 显著受约束 [35]，而 ExtRaINSIGHT 估计约 0.4–0.7% 是超选择的 [33]。Kuderna 等发现，在同一 phyloP 阈值下，239 种灵长类中有 3.1% 的人类碱基名义上受约束，而 240 种哺乳动物中为 7.1%；灵长类 phastCons 元件覆盖人类基因组的 5.1%（图 16.3） [60]。这些百分数不能互换：它们计数的单位不同，所用比对不同，错误发现阈值也不同。

人类基因组组成给出这些百分数的尺度。在完成序列中，编码外显子覆盖常染色质基因组约 1.2%，而图 16.6 所用的 ENCODE 2012 分析把 GENCODE 蛋白编码外显子报道为 1.22% [5, 120]。Lander 等在草图基因组中曾估计编码序列约占 1.5% [119]。蛋白编码基因从起始到终止的跨度大得多：ENCODE 2012 报道该跨度为 33.45%，其中大部分是内含子 [5]。本章所用原始页面未能确认一个全基因组内含子百分数，因此这里不引用这样的百分数。重复注释同样取决于方法。Lander 等报道散在重复序列为 44.83% [119]。T2T-CHM13 的 RepeatMasker 注释覆盖该组装的 53.94% [121, 122]。de Koning 等估计人类基因组的 66–69% 是重复序列或源自重复序列 [13]。图 16.6b 把这些相互重叠的类别并列画出，并不把它们相加。

### 16.3.2 来自负荷的上限

在群体大小恒定的情况下，抵消突变负荷所需的额外生育力取决于功能位点数、突变率和有害突变所占比例。在补回漏掉的因子 2 之后，Graur 得出结论：功能部分不能超过 15%，并且若有害突变之间常见正上位效应，则很可能更低（图 16.2） [11, 58]。2017 年发表的摘要曾给出 25%；这里采用的是更正后的数字 [58]。图 16.5 把同一生育力问题放在 Haldane–Muller 曲线上。在 Rands 估计 f = 0.082、μ = 1.2e-8 且 p = 1 时，F_min = 8.924292e+02。在 Zoonomia 下限 f = 0.107 时，F_min = 5.732730e+03。在接近更正后 Graur 上限的 f = 0.150 时，F_min = 1.405259e+05。在 2017 年原始数字 f = 0.250 时，F_min = 2.392805e+08。在 ENCODE 80% 的生化活性数字处，F_min = 1.413310e+26，远超任何合理的人类生育力。这些 F_min 值是在所述假设下的脚本输出。已发表的上限仍是 2017 年摘要中的 25%，以及 2019 年更正后的 15% [11, 58]。

### 16.3.3 缺失实验

纯合缺失 1,511 kb 和 845 kb 非编码基因荒漠（共含 1,243 个人与啮齿类之间保守的序列）的小鼠，在形态、繁殖适合度、生长和寿命上与野生型无法区分 [12]。Ahituv 等删除超保守元件后得到了可存活的小鼠 [96]。Dickel 等后来报道，一些超保守增强子是正常发育所需要的 [98]。Snetkova 等综述了超保守序列的完整与不完整图景，其中包括极端保守与缺失实验结果不一之间的张力 [99]。Katzman 等报道，人类超保守元件在多态性数据中是超选择的 [97]。因此，缺失记录表明，一些保守的非编码 DNA 可以在没有可见个体层面表型的情况下被去除，而另一些超保守增强子则有发育效应。这两个结果都不能把整个保守部分转换成单一的功能百分数。

### 16.3.4 重复序列

通过与共有序列比对，人类基因组约一半被识别为转座子；一种更灵敏的方法提示 66–69% 是重复序列或源自重复序列 [13]。T2T-CHM13 组装回收了此前未完成的序列，该组装的 RepeatMasker 注释覆盖 53.94% [121, 122]。Lander 等已经把草图基因组的 44.83% 归入散在重复序列 [119]。这些数字与内含子和基因间 DNA 重叠；它们并不与受约束部分相加。

### 16.3.5 ENCODE 自己的数据

2020 年的候选顺式调控元件登记库由与基因调控相关的特定数据类型建成，包含 926,535 个人类元件，覆盖基因组的 7.9%，以及 339,815 个小鼠元件，覆盖 3.4% [17]。这一登记库接近图 16.3 中的约束估计，并且远低于 2012 年 80% 的生化活性数字 [5, 17]。图 16.6c 把 ENCODE 2020 年 cCRE 覆盖率放在 7.9%，Rands 约束放在 8.2%，Zoonomia 约束放在 10.7%，ENCODE 2012 年生化覆盖率放在 80.4%。2012 年摘要的措辞仍是 80%；正文覆盖率数字是 80.4% [5]。一项对小鼠基因组的比较 ENCODE 分析同样在第二个哺乳动物中绘制了生化注释 [124]。

## 16.4 反面证据与难点

### 16.4.1 更替掩盖功能

寿命短或谱系特异的功能元件留下的长期约束很少，所以全哺乳动物范围的保守性会低估功能；预测小鼠受约束的非编码序列约一半不与大鼠共有 [10, 18]。Smith、Brandström 和 Ellegren 报道了哺乳动物基因组进化中功能非编码 DNA 更替的证据 [91]。Meader、Ponting 和 Lunter 估计了人类和其他哺乳动物基因组中功能序列的大规模更替 [90]。Ponting 和 Hardison 认为这种更替会使全真兽类约束低估功能，并估计稳态受选择比例为 10–15% [18]。Ward 和 Kellis 把谱系特异约束当作对新近获得的调控功能存在纯化选择的证据，报道在哺乳动物间约 5% 保守之外至少另有 4% [84]。Dermitzakis、Reymond 和 Antonarakis 综述了保守的非基因序列，将其视为哺乳动物基因组的一个意外特征 [92]。Villar 等比较了 20 个哺乳动物物种的增强子，发现增强子活性存在广泛的进化更替 [93]。Ludwig 等更早表明，一个序列并未完全保守的真核增强子受到稳定化选择 [94]。Kuderna 等检出 111,318 个 DNase I 超敏位点和 267,410 个转录因子结合位点，它们在灵长类中受约束，但在其他胎盘哺乳动物中不受约束，这直接表明有一部分受选择的调控序列是谱系特异的 [60]。

### 16.4.2 中性参照

约束估计假定古老的转座子来源参照序列是中性进化的；Pheasant 和 Mattick 认为这一假设可能是错的，功能部分可能远超 5% [19]。

### 16.4.3 征用

转座子提供增强子、启动子、沉默子和边界元件 [14]，29 种哺乳动物比对中有 28 万个非编码元件是从可移动元件征用而来 [15]；一些“垃圾”会变成功能。在哺乳动物中，转座子还可以改变三维染色质结构并产生新的调控基因 [47]，与宿主外显子的融合可能产生新的脊椎动物基因，例如蝙蝠的转录调控因子 *KARABINER* [49]。

### 16.4.4 什么算功能

Kellis 等认为生化、进化和遗传方法提供互补的信息 [8]。选择效应定义与因果作用定义回答的是不同问题，这场争论部分是关于用词的 [6, 7, 56]。Graur、Zheng 和 Azevedo 提出了基因组功能的进化分类 [86]。Doolittle 和 Brunet 认为因果作用活性很普遍，而选择效应功能才是垃圾 DNA 论断所关心的量 [85]。Kellis 等接受这一区分，并认为两类元件都可以关系到人类性状和疾病 [57]。由于增强子和启动子经常起始双向转录，从广泛转录中区分出有功能的非编码转录本仍然是一项挑战 [37]，而 Palazzo 和 Lee 主张将把未经表征的非编码 RNA 视为垃圾作为零假设 [28]。

广泛转录在 ENCODE 2012 之前已经有记录。FANTOM3 图谱描述了一个转录景观，其中哺乳动物基因组的很大一部分被转录 [100]。Kapranov 等绘制了 RNA 类别，并讨论了广泛转录的可能功能 [107]。Struhl 讨论了转录噪声以及 RNA 聚合酶 II 起始的忠实性 [108]。van Bakel 等报道，大多数“暗物质”转录本与已知基因相关 [106]。Djebali 等描述了人类细胞的 ENCODE 转录景观 [82]。Ulitsky 和 Bartel 综述了 lincRNA 的基因组学、进化和机制 [109]。Palazzo 和 Koonin 认为，有功能的长非编码 RNA 可以从垃圾转录本进化而来 [110]。FANTOM5 后来提供了启动子水平的哺乳动物表达图谱 [101]。这些研究确立了转录很普遍。它们本身并不能把选择效应功能赋予每一个转录本。

![图 16.7](../figures/ch16/fig16_7_genome_functional_fraction_definitions.png)

**图 16.7. 基因组"功能"的定义为何存在分歧：人类基因组的嵌套视角。** (a) 人类基因组（约 3 Gb）的嵌套比例。蛋白质编码外显子（约 1–1.5%，约 20,000 个蛋白质编码基因）位于进化上受约束的部分之内（约 5–10%，在哺乳动物中受纯化选择而保守，包括蛋白质编码外显子、受约束的调控元件和保守的非编码 RNA）[10, 15, 16]。受约束的部分又位于有生化活性的部分之内（约 80%，ENCODE 的定义为在至少一种细胞类型中被转录成 RNA、被蛋白质结合或带有染色质标记，包括广泛转录和中性转座元件的活性）[5]。其余部分是无标记或不受约束的重复序列和中性的基因间 DNA。(b) 判断功能的三种标准。生化活性属于因果作用观，用 RNA-seq、ChIP-seq 和 DNase-seq 检测；覆盖面广（约 80%），但无法区分有生物学用途的活性和生化噪声。进化约束属于选择效应观，用跨物种保守性和纯化选择检测；估计保守（约 5–10%），能防止假阳性，但会漏掉在特定谱系中快速更替的元件。遗传或表型扰动通过基因敲除、CRISPR 缺失或疾病遗传学进行，能直接显示表型效应，但细微或依赖特定条件的效应难以在全基因组范围检测 [6, 7, 8]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [5, 6, 7, 8, 10, 15, 16]。

### 16.4.5 负荷上限取决于适合度模型

Galeota-Sprung 等表明，在有限的人类群体中，不含有害突变的基因型并不是现实的参照点，而可能存在的最适基因型的适合度强烈依赖于选择系数 s [59]。在 s = 10^−2 时，他们没有找到支持很紧负荷上限的依据；当 s 小得多时，适合度分布变得很窄。他们还指出了上位效应带来的限制。因此，单靠负荷论证并不能结束功能部分的问题 [59]。图 16.5 用截断选择说明一个相关点：在 f = 0.082、p = 1 且 μ = 1.2e-8 时，乘性 W_mult = 2.241074e-03，而 T = 10 的截断给出 W = 9.530747e-01 和 F = 2.098471。截断阈值是示意，不是拟合的人类数值。它们表明，一旦适合度模型改变，给定功能部分的生育力代价就不是单一数字 [59, 117, 118]。

## 16.5 地位与理由

### 16.5.1 地位标签及其理由

**很大的无功能部分：已验证。ENCODE 80% 即功能：已否定。** 独立的比较方法把人类基因组受约束部分定在约 5–11%，其中包括 Rands 等的 8.2%（7.1–9.2%）和 Zoonomia 的至少 10.7% [9, 10, 15, 16]。经过校正的突变负荷计算把功能部分的上限定在 15%；2017 年原始摘要曾给出 25% [11, 58]。大段非编码缺失可以无害 [12]。80% 这个数字度量的是生化活性，而不是由选择维持的功能；2012 年正文给出的、至少参与一次生化 RNA 和/或染色质事件的比例是 80.4%，ENCODE 自己后来的登记库覆盖 7.9% [5, 8, 17]。功能部分在约束和负荷所给出的范围内的位置，以及其中多少是谱系特异的，仍未解决 [10, 18, 59, 60]。图 16.3 表明，已发表的估计都远低于 80%，而且它们并不是同一个数字。图 16.6c 把 7.9%、8.2%、10.7% 和 80.4% 放在同一轴上。

### 16.5.2 什么结果会改变判断

推翻人类基因组大部分无功能这一判断，将取决于大部分非编码 DNA 处于纯化选择之下的证据，或删除大段非保守区域后出现一致适合度效应的证据。Pheasant 和 Mattick 认为中性参照假设可能是错的 [19]，而寿命短或谱系特异的功能元件留下的长期约束很少 [10, 18]。来自 240 种哺乳动物的单碱基 phyloP 评分识别出人类基因组中有 3.3% 显著受约束 [35]。ExtRaINSIGHT 根据 71,702 个基因组中罕见变异的缺失估计，人类基因组约 0.4–0.7% 是超选择的 [33]。一张来自 76,156 个人类基因组的约束图报道，蛋白编码序列的平均约束强于非编码序列 [36]。在斑马鱼中，删除 25 个选定的长非编码 RNA 表明，没有一个是胚胎发育、存活或生育所必需的 [43]。如果中性参照假设不成立，或更替掩盖了谱系特异的功能，那么有功能的比例可能会更大。若负荷上限如 Galeota-Sprung 等所论证的那样更宽，人口学仍允许的范围会扩大，但这本身并不会抬高约束估计 [59]。

## 16.6 植物、作物与葡萄

### 16.6.1 十字花科

在九个十字花科基因组中，拟南芥基因组至少有 17% 似乎处于选择之下，其中近四分之一在编码区之外，大部分位于约 9 万个保守非编码序列中，群体基因组学表明它们处于纯化选择之下 [20]。和动物一样，紧凑基因组中受约束的比例大于人类基因组 [9]。已测序的拟南芥基因组约为 125 Mb，转座子至少占其中的 10% [61]。狸藻 *Utricularia gibba* 的组装为 82 Mb，与流式细胞术估计的 77.38 Mb 接近，约有 28,500 个基因，属于植物中常见的基因数目，重复 DNA 只占 3%，其中反转录转座子约占基因组的 2.5% [62]。因此，复杂植物可以在很少基因间 DNA 的情况下完成发育。这一观察支持较大基因组中大部分额外 DNA 可有可无的说法，同时仍未解决剩余非编码序列中有多少处于选择之下 [1, 62]。

植物基因组大小的跨度远大于基因数目。Pellicer、Fay 和 Leitch 报道 *Paris japonica* 的 1C = 152.23 pg [78]。Fernández 等后来把 *Paris japonica* 定为 148.89 Gb/1C，并报道 *Tmesipteris oblanceolata* 为 160.45 Gb/1C [79]。图 16.6a 把 *Utricularia gibba* 画在 82 Mb，*Arabidopsis thaliana* 画在 125 Mb，*Homo sapiens* 画在 3100 Mb，*Paris japonica* 画在 148.89 Gb，*Tmesipteris oblanceolata* 画在 160.45 Gb。*Homo sapiens* 按 3100 Mb 作图，这是负荷计算中用作 G = 3.1e9 的惯用单倍体大小；Nurk 等 2022 年报道 T2T-CHM13 组装为 3.055 Gb [121]。按这些作图数值，Tmesipteris / Utricularia 的倍数为 1956.7。植物 DNA C 值数据库及相关植物基因组大小汇编记录了这类范围背后的比较测量 [76, 77]。Bennetzen 和 Wang 综述了转座子对植物基因组结构、功能和进化的贡献 [125]。Wendel 等综述了植物基因组结构的进化 [126]。Hidalgo 等询问基因组大小是否存在上限 [127]。这些植物极端表明，大基因组可以在基因数目没有相应增加的情况下建成。它们本身并不能测量任何一个植物基因组的受选择比例。

### 16.6.2 玉米

B73 玉米基因组约为 2.3 Gb，其中将近 85% 是转座子 [63]。开放染色质（MNase 超敏区域）覆盖玉米基因组不到 1%，却解释了多种性状中约 40% 的遗传方差，所以不到 3% 的基因组可能解释了大部分表型变异 [21]。远端顺式调控元件可远距离起作用 [22]。在 13 个植物物种中，远端调控元件很常见，在大基因组中尤其如此，其中大多数是因转座子增殖而被推离其基因，也有一些是由转座子产生的 [23]。插入 tb1 调控区的 Hopscotch 转座子起增强子作用，并促成了玉米驯化 [24]。玉米基因组超过 85% 归因于过去的转座活动，不同元件家族表现出多样的存续策略 [50]，而稳定的未甲基化 DNA 可以揭示作物基因组中潜在表达的基因和顺式调控元件 [52]。已注释的普通小麦组装把 14.066 Gb 分配到染色体上，转座子占该序列的 84.7%，A、B、D 三个亚基因组中的比例相近 [64]。这样大小的基因组仍可携带受选择的调控部分，但重复序列所占比例表明，大部分 DNA 并不是基因序列。图 16.4 把小麦和玉米放在高重复含量一侧，把狸藻和拟南芥放在低重复含量一侧。

### 16.6.3 葡萄

2007 年 PN40024 的草图组装总计 487 Mb，重复或转座子序列平均占该组装的 41.4% [65]。后来的无缺口参考基因组为 494.87 Mb，其中 66.47% 被注释为重复序列，转座子占 63.90% [25]。注释重复比例的上升，主要反映对着丝粒和其他富含重复区域的更好回收，而不是基因组发生了生物学意义上的扩张。在葡萄品种及其野生祖先中，强烈的纯化选择针对结构变异起作用，但果色位点上独立发生的大倒位驱动了趋同的表型进化 [53]。一次删除 313 个基因的灾难性重排导致了 Tempranillo Blanco 中果色的体细胞丧失 [54]。白葡萄说明了重复 DNA 可以多么重要：*VvmybA1* 中的一个反转录转座子插入与果皮失色相关 [26]，它与相邻 *VvMYBA2* 中的突变一起，构成了白色品种的共同起源 [27]。这类案例说明的是转座子的征用或破坏，而不是大多数重复序列有功能。

## 16.7 用公开数据检验

### 16.7.1 数据

相关数据集包括多物种比对（人类用 Zoonomia 的 240 种哺乳动物 [16]；Kuderna 等的 239 种灵长类比对 [60]；拟南芥用十字花科比对 [20]）、ENCODE 和植物染色质可及性图谱 [17, 23]、带有重复注释的植物基因组组装 [25, 61, 62, 63, 64]、植物 C 值记录 [76, 77]、T2T-CHM13 序列和重复注释 [121, 122]，以及用于种内约束的群体变异数据。

### 16.7.2 工具

有用的工具包括用于保守性分析的 phastCons、GERP 和 phyloP [9, 89]，用于更替分析的基于插入缺失的中性模型 [10]，以及用于重复序列的 RepeatMasker [13, 122]。

### 16.7.3 分析

(1) 从比对估计受约束部分，以及它如何随所用物种的分化程度变化 [10, 60]。(2) 比较生化注释与约束的重叠 [8, 16]。(3) 计算给定功能部分所隐含的突变负荷，使用校正后的 Graur 公式，并写明所假定的有害突变率 [11, 58]。(4) 对植物基因组，报告同一篇论文中的组装大小和注释的重复或转座子比例 [25, 62, 63, 64]。脚本 [`scripts/ch16_junk_dna_figures.py`](../scripts/ch16_junk_dna_figures.py) 做人类负荷计算（图 16.2）。脚本 [`scripts/fig16_3_functional_fraction_estimates.py`](../scripts/fig16_3_functional_fraction_estimates.py) 绘制已发表的人类估计（图 16.3）。脚本 [`scripts/fig16_4_plant_genome_repeat_content.py`](../scripts/fig16_4_plant_genome_repeat_content.py) 绘制五个植物的基因组大小与重复含量（图 16.4）。脚本 [`scripts/fig16_5_graur_load_bound.py`](../scripts/fig16_5_graur_load_bound.py) 绘制 Haldane–Muller 生育力界限和截断示意（图 16.5）。脚本 [`scripts/fig16_6_cvalue_genome_partition.py`](../scripts/fig16_6_cvalue_genome_partition.py) 绘制 C 值跨度、相互重叠的人类比例以及 ENCODE 与约束的对照（图 16.6）。

### 16.7.4 什么结果会推翻这一理论

基因组大部分处于选择之下的证据会推翻这一理论，例如删除大段非保守区域具有一致适合度效应，或群体数据表明大部分非编码 DNA 都处于纯化选择之下。

## 16.8 近年新发现（2015–2026）

### 16.8.1 进化约束图与生化活性的对照

在第三阶段，ENCODE 根据开放染色质、组蛋白修饰和转录因子结合位点等标记，生成了近 100 万个人类和超过 300,000 个小鼠候选顺式调控元件注释，这些元件可能在调控基因表达中发挥功能作用 [29]。Zoonomia 项目组装了 131 个真兽类哺乳动物基因组（其中除 9 种外此前均未经表征），并比对了代表超过 80% 哺乳动物科的 240 个物种 [34]。来自 240 种哺乳动物的单碱基 phyloP 评分识别出人类基因组中有 3.3% 显著受约束且很可能有功能，并且相比其他功能注释，对解释常见疾病遗传力的变异表现出更强的富集 [35]。Kuderna 等随后建立了 239 个物种的灵长类比对，在同一 phyloP 阈值下发现 3.1% 的人类碱基在灵长类中名义上受约束、7.1% 在 240 种哺乳动物中受约束，并识别出 111,318 个 DNase I 超敏位点和 267,410 个具有灵长类特异约束的转录因子结合位点 [60]。这些灵长类特异元件富集了影响基因表达和复杂性状的人类变异 [60]。

其他基于选择的方法定义了不同的量。Gulko 等根据三种人类细胞类型中的 ENCODE 指纹对位点进行聚类，并从多态性和分化中估计了适合度后果（fitCons）概率，表明自人类与黑猩猩分化以来有 4.2–7.5% 的人类核苷酸影响了适合度，并提示近期更替对功能含量的影响有限 [30]。在人类群体内，gnomAD 汇总了 125,748 个外显子组和 15,708 个基因组，利用 443,769 个高置信度预测功能丧失变异，按对失活的耐受性对蛋白编码基因进行了分类 [32]。对于非编码 DNA，一张基于 11,257 个人类全基因组和 16,384 个七聚体的序列约束图与种间保守性存在很大差异，将调控元件置于受约束最强的区域之列，并且对已知致病变异的富集相对于不受约束区域高达 52 倍（相对于全基因组平均水平为 21 倍） [31]。一张基于 76,156 个 gnomAD 基因组的约束图（Gnocchi）报道，编码序列的平均约束强于非编码序列，而受约束的非编码区域富集了已知的调控元件和复杂性状疾病变异 [36]。ExtRaINSIGHT 在 71,702 个 gnomAD 基因组中度量罕见变异的缺失（“超选择”），估计人类基因组约 0.4–0.7% 是超选择的，这意味着每代约有 0.26–0.51 个强有害突变 [33]。这些量的定义各不相同，将它们逐一与生化注释加以比较，可能有助于阐明由选择维持的功能与活性染色质之间的关系。GENCODE 的更新继续修订这些比较所依据的人类和小鼠参考注释 [104, 105]。

### 16.8.2 长非编码 RNA 的功能比例

广泛转录会产生大量长非编码 RNA（lncRNA），而增强子和启动子又经常起始双向转录，使得在庞大的转录组中难以区分出有功能的转录本 [37]。当前的 lncRNA 注释还面临质量与规模之间的权衡，而长读长测序技术有望改善这一状况 [39]。Palazzo 和 Lee 质疑仅仅因为低水平非编码转录本存在就假定它们有功能的做法，并主张在缺乏功能数据时，恰当的零假设是所讨论的 RNA 属于垃圾 [28]。GENCODE 的人类长非编码 RNA 目录使这一注释问题变得具体 [102, 103]。

观察性图谱和实验扰动在不同物种、细胞类型和检测方法下回答的是不同问题。Hon 等整合了来自 1,829 个人类原代细胞和组织样本的 FANTOM5 CAGE 数据，绘制了 27,919 个人类 lncRNA 基因图谱，报道大多数基因间 lncRNA 源自增强子而非启动子，并结合表达、遗传和保守性数据识别出 19,175 个潜在有功能的人类 lncRNA [38]。在七个物种（人、恒河猴、小鼠、大鼠、兔、负鼠和鸡）的七个器官中，Sarropoulos 等发现每个物种约有 15,000 至 35,000 个候选 lncRNA，其中大多数表现出物种特异性，并在发育过程中向更具谱系特异性和器官特异性的转录本转变 [40]。在实验方面，一项在七个人类细胞系中对约 17,000 个 lncRNA 进行的 CRISPRi 筛选发现，有约 500 个影响细胞生长，提示其具有生物学功能，且这种效应往往仅限于某一种细胞类型 [41]。在人类真皮成纤维细胞中，对 285 个 lncRNA 进行反义敲低并结合 CAGE 分子表型分析，凸显了 *ZNF213-AS1* 和 *lnc-KHDC3L-2* 的功能作用 [42]。相比之下，用 CRISPR-Cas9 删除 25 个选定的斑马鱼 lncRNA 在部分突变体中改变了邻近基因的转录，但没有一个是胚胎发育、存活或生育所必需的；在 *lnc-phox2bb* 位点，发育异常是由去除推定的 DNA 调控元件而非转录本本身引起的 [43]。一篇 2021 年的综述报道，lncRNA 可以调控染色质功能、核体、细胞质 mRNA 稳定性与翻译以及信号通路 [44]。由于图谱、人类细胞系筛选和斑马鱼敲除检验的是不同的检测方法和生物体，在更广泛的背景下进行转录本特异的扰动可能有助于阐明有多大比例的 lncRNA 是有功能的。

### 16.8.3 转座元件作为调控元件的来源

转座子（TE）是真核生物基因组的主要组成部分，它们对基因组进化、功能和疾病的影响仍在被持续考察 [46]。Chuong、Elde 和 Feschotte 将 TE 描述为受严格调控且具有生化活性的非编码元件（如转录因子结合位点和非编码 RNA）的丰富来源，认为宿主与 TE 之间的冲突促进了它们被征用进宿主基因调控网络，同时指出解释表型效应存在困难 [45]。在 TE 占基因组约一半的哺乳动物中，能够招募宿主转录机器的序列在转座停止后仍可能影响宿主转录，提供增强子和启动子、改变三维染色质结构，并产生包括非编码 RNA 和转录因子在内的新调控基因 [47]。

实证研究记录了跨谱系的调控新颖性和家族层面的多样性。在采用 H3K27ac 和 H3K4me1 ChIP-seq 及 RNA-seq 分析的六个灵长类物种肝脏中，63% 的受检人类顺式调控元件在物种间表现出相似活性，保守元件中仅有 16% 与 TE 重叠，而新近进化的元件则富集于显著影响基因表达的年轻 TE（包括 LTRs 和 SVAs）中 [48]。在该研究针对 69 个 TE 亚家族进行的荧光素酶报告基因实验中，95.6% 可以作为转录激活子或抑制子发挥作用 [48]。TE 与宿主外显子的融合也可能产生新的有功能的脊椎动物基因：蝙蝠基因 *KARABINER* 即通过这一过程产生并保留了部分 TE，使其蛋白能够作为转录调控因子在全基因组范围内结合 [49]。在玉米中，基因组超过 85% 源自过去的转座活动，个别插入已被因果关联到剧烈的表型变化，而对完整 TE 的家族层面建模揭示了多样的存续策略，而非单一均质的类别 [50]。这些研究均未表明大多数 TE DNA 有功能，而且由于染色质或报告基因实验中的生化活性不同于由选择维持的功能，测量源自 TE 的元件的个体适合度效应可能有助于阐明征用有多频繁是适应性的。

## 16.9 常见错误

- 把生化活性等同于功能 [6, 8, 56]。
- 把“垃圾”理解为没有任何非编码 DNA 重要；这一论断针对的是大部分，而不是全部 [1, 55]。
- 把远缘物种间的保守性当作全部功能部分，忽略更替 [18, 60]。
- 把 Ward 和 Kellis 的约 5% 哺乳动物保守部分与他们另外的至少 4% 谱系特异约束相加，并引用该文并未给出的合并 9% [84]。
- 把 tb1 或葡萄颜色位点上那类大效应转座子插入，当作大多数重复序列有功能的证据 [24, 26]。
- 在 2019 年更正为 15% 之后，仍引用 Graur 未经校正的 25% 上限 [11, 58]。
- 把图 16.3 中每一个已发表的百分数都当成同一个量 [10, 16, 30, 33, 35, 60]。
- 把图 16.6b 中相互重叠的横条相加，仿佛它们是人类基因组的互斥划分 [13, 119, 122]。
- 在没有选择效应或扰动检验的情况下，把检测到的转录本当作有功能的 lncRNA [28, 37, 110]。

## 16.10 未解决的问题

### 16.10.1 有多少功能 DNA 是谱系特异的、被保守性分析漏掉？

全哺乳动物范围的保守性会漏掉寿命短的元件：人类基因组中只有 2.2% 在人和小鼠中都保持约束 [10]，且更替掩盖了谱系特异的功能 [10, 18]。然而，fitCons 评分提示近期更替对人类功能含量的影响有限 [30]，而来自 11,257 个人类基因组的约束图与种间保守性存在很大差异 [31]，一张 76,156 个基因组的约束图则报道受约束的非编码区域富集了已知的调控元件 [36]。Kuderna 等发现了数千个在灵长类中受约束、但在其他胎盘哺乳动物中不受约束的调控元件 [60]。将种内约束图与多物种比对加以比较，可能有助于阐明有多少谱系特异的 DNA 处于选择之下。

### 16.10.2 应如何定义功能，才能比较生化数据与进化数据？

活性与约束不同：统计活性位点可能会把不具有由选择维持的功能的区域计算在内 [7]，而结合生化、进化和遗传证据则受到主张 [8]。Brunet 和 Doolittle 认为因果作用活性与选择效应功能回答的是不同问题 [56]，Kellis 等接受这一区分，同时为两类元件的生物医学用途辩护 [57]。ENCODE 第三阶段注释了近 100 万个人类候选顺式调控元件，这些元件可能在调控基因表达中发挥功能作用 [29]；广泛转录使得难以区分出有功能的非编码转录本 [37]，而 Palazzo 和 Lee 主张在缺乏功能数据时把未经表征的非编码 RNA 视为垃圾 [28]。将生化标记与选择效应联系起来的明确框架将有助于阐明应如何比较此类数据集。

### 16.10.3 在玉米这类大型作物基因组中，非编码 DNA 有多大比例处于选择之下？

在玉米中，开放染色质覆盖基因组不到 1%，却解释了约 40% 的性状遗传方差 [21]，而转座子将大多数植物远端调控元件推离了其基因，并产生了一些新的元件 [23]。B73 玉米基因组将近 85% 是转座子 [63]，已组装的普通小麦基因组有 84.7% 是转座子 [64]。26 个玉米品系在泛基因组中表现出很高的基因含量变异 [51]。单组织的未甲基化 DNA 可以揭示作物基因组中潜在表达的基因和顺式调控元件 [52]。将此类图谱与群体约束数据配对，可能有助于阐明玉米或小麦非编码 DNA 中有多大比例处于选择之下。

### 16.10.4 在无性繁殖的葡萄中，新的转座子插入是否是克隆间变异的重要来源？

无缺口葡萄参考基因组为 494.87 Mb，其中 66.47% 是重复序列 [25]，而 *VvmybA1* 中的一个反转录转座子插入与果皮失色相关 [26]。在无性繁殖的葡萄中，尽管存在针对结构变异的强烈纯化选择，它们仍会以隐性杂合子的形式积累 [53]，而 Tempranillo Blanco 中果色的体细胞丧失则源自一次删除 313 个基因的灾难性重排 [54]。在克隆群体中比较体细胞转座子插入与其他结构重排，可能有助于阐明新的插入产生了多少克隆变异。

### 16.10.5 按基于选择的定义，基因组有多大比例有功能？

下列估计各自采用了不同的定义（图 16.3）。多物种比对发现，人类基因组中用 phastCons 判定的保守部分约占 3–8% [9]，在 29 种哺乳动物中至少 5.5% 受约束 [15]，考虑更替后为 8.2% [10]，在 240 种哺乳动物中至少 10.7% 受约束 [16]。Ward 和 Kellis 报道约 5% 在哺乳动物间保守，并且至少另有 4% 处于谱系特异约束之下 [84]。Ponting 和 Hardison 估计稳态受选择比例为 10–15% [18]。来自 240 种哺乳动物的单碱基 phyloP 评分识别出 3.3% 显著受约束 [35]。在 239 种灵长类中，3.1% 的碱基名义上受约束，灵长类 phastCons 元件覆盖 5.1% [60]。fitCons 评分表明自人类与黑猩猩分化以来有 4.2–7.5% 的人类核苷酸影响了适合度 [30]，而 ExtRaINSIGHT 估计约 0.4–0.7% 是超选择的 [33]。经过校正的突变负荷计算将功能部分的上限定在 15% [11, 58]，而 Galeota-Sprung 等认为负荷上限取决于新突变的适合度效应 [59]。一张来自 76,156 个人类基因组的约束图报道，编码序列的平均约束强于非编码序列 [36]。将此类全基因组图谱与更替模型结合起来，可能有助于解决受选择比例究竟落在何处的问题。

### 16.10.6 多少长非编码 RNA 有功能？

转录组调查在 FANTOM5 中编目了 27,919 个人类 lncRNA 基因 [38]，并在七个物种中为每个物种编目了约 15,000 至 35,000 个候选 lncRNA [40]。注释仍面临质量与规模之间的权衡，而长读长测序有望改善这一状况 [39]。结合表达、遗传和保守性数据识别出 19,175 个潜在有功能的人类 lncRNA [38]。在实验检验中，在七个人类细胞系里受检的约 17,000 个 lncRNA 中有约 500 个影响生长，且往往仅在一种细胞类型中如此 [41]，285 个在人类真皮成纤维细胞中进行了敲低并辅以分子表型分析 [42]，而在斑马鱼中被删除的 25 个 lncRNA 中，没有一个是胚胎发育、存活或生育所必需的 [43]。增强子和启动子经常起始双向转录 [37]，而 Palazzo 和 Lee 主张在缺乏功能数据时把未经表征的非编码 RNA 视为垃圾 [28]。在更多组织中将 RNA 效应与 DNA 元件区分开来的扰动实验，可能有助于阐明有多少 lncRNA 是有功能的。

### 16.10.7 对有活性但不保守的元件，应如何判定功能？

具有生化活性的区域覆盖的基因组范围远大于保守序列 [8]。ENCODE 第三阶段注释了近 100 万个人类候选顺式调控元件 [29]，而其 2020 年的登记库包含 926,535 个人类元件，覆盖基因组的 7.9% [17]。转座子提供增强子、启动子、沉默子和边界元件 [14]。转座子是具有生化活性的非编码序列的丰富来源，其征用可能受到宿主与 TE 之间冲突的促进 [45]，并且能够为哺乳动物提供增强子和启动子或改变三维染色质结构 [47]。在六个灵长类物种的肝脏中，新近进化的顺式调控元件富集于年轻转座子中，而且从 69 个亚家族中抽取的受检转座子里，有 95.6% 在荧光素酶报告基因实验中可以作为转录激活子或抑制子发挥作用 [48]。将种内选择信号与相关细胞类型中的内源性遗传扰动配对，可能有助于阐明不保守的活性元件在何时承载着由选择维持的功能。

## 图

![图 16.1](../figures/ch16/published/rands2014_fig3.png)

**图 16.1.** 不同类别人类功能元件的约束与更替。A. 外推到现今的各元件类型受约束序列总量估计。B. 不同类型受约束元件的估计更替速率（b 参数）。原样转载自 Rands CM, Meader S, Ponting CP, Lunter G (2014) 8.2% of the human genome is constrained: variation in rates of turnover across functional element classes in the human lineage. *PLoS Genetics* 10:e1004525, Figure 3. https://doi.org/10.1371/journal.pgen.1004525。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 16.2](../figures/ch16/fig16_2_mutational_load_limit.png)

**图 16.2.** (a) 每个合子获得 U = 2Gufp 个新有害突变（G = 3.1 × 10⁹ bp，u = 1.2 × 10⁻⁸ 每 bp 每代，p 为功能 DNA 中突变有害的比例）、平均适合度为 exp(−U) 时，维持群体大小恒定所需的每名妇女生育数与人类基因组功能部分的关系。虚线标出受约束的 8.2% [10] 和 ENCODE 的 80% [5]。(b) 如何解读曲线及其假设。按 Graur（2017）的思路计算；用 [`scripts/ch16_junk_dna_figures.py`](../scripts/ch16_junk_dna_figures.py) 生成；计算是确定性的。正文采用的 15% 上限是 Graur 2019 年更正之后的数值 [58]。

![图 16.3](../figures/ch16/fig16_3_functional_fraction_estimates.png)

**图 16.3.** 关于人类基因组功能或受约束比例的已发表估计和界限。圆点是单一发表值；菱形是 Rands 等的 8.2% 估计及其 7.1–9.2% 区间；横杠是未给出中点的发表区间；带箭头的空心圆是下限。虚线标出 ENCODE 2012 年 80% 的生化活性数字 [5]。根据 [5, 9, 10, 11, 15, 16, 17, 30, 33, 35, 58, 60] 中的估计为本书绘制；用 [`scripts/fig16_3_functional_fraction_estimates.py`](../scripts/fig16_3_functional_fraction_estimates.py) 生成。

![图 16.4](../figures/ch16/fig16_4_plant_genome_repeat_content.png)

**图 16.4.** 五个植物的基因组大小与注释的重复或转座子含量。*Utricularia gibba*，82 Mb，重复序列 3% [62]；*Arabidopsis thaliana*，125 Mb，转座子至少 10%，按该下限作图 [61]；*Vitis vinifera*，494.87 Mb，重复序列 66.47% [25]；*Zea mays*，2.3 Gb，将近 85% 为转座子，按 85% 作图 [63]；*Triticum aestivum*，分配到染色体的 14.066 Gb，转座子 84.7% [64]。为本书绘制；用 [`scripts/fig16_4_plant_genome_repeat_content.py`](../scripts/fig16_4_plant_genome_repeat_content.py) 生成。

![图 16.5](../figures/ch16/fig16_5_graur_load_bound.png)

**图 16.5.** Graur 式突变负荷对功能部分的上限。单倍体 G = 3.1e9 bp；主要 μ = 1.2e-8 每 bp 每代；当 p = 1 时，F_min = 2 exp(2 G f μ)。(a) 在 p = 1、0.20、0.10 和 0.05 时，所需平均生育力 F_min 与 f 的关系。在 μ = 1.2e-8 且 p = 1 时：f = 0.082，U = 6.1008，F_min = 8.924292e+02；f = 0.107，U = 7.9608，F_min = 5.732730e+03；f = 0.150，U = 11.1600，F_min = 1.405259e+05；f = 0.250，U = 18.6000，F_min = 2.392805e+08；f = 0.800，U = 59.5200，F_min = 1.413310e+26。在 f = 0.082 时，p = 0.20、0.10 和 0.05 分别给出 F_min = 6.775459、3.681157 和 2.713359。(b) 在 p = 1 时对 μ = 1.0e-8、1.2e-8 和 1.5e-8 的同一计算；在 f = 0.082 时，较低和较高突变率分别给出 F_min = 3.228369e+02 和 4.101661e+03。(c, d) 乘性适合度 W = exp(−U) 与 T = 5、10 和 20 的截断选择相比较，这些是示意阈值，不是已发表的人类数值。在 f = 0.082、p = 1 且 μ = 1.2e-8 时，W_mult = 2.241074e-03；T = 5 给出 W = 4.296278e-01 和 F = 4.655192；T = 10 给出 W = 9.530747e-01 和 F = 2.098471；T = 20 给出 W = 9.999981e-01 和 F = 2.000004。点线标出已发表的 Graur 上限 25%（2017）和 15%（2019），它们不是脚本输出 [11, 58]。阴影带是 8.2–10.7% 的约束范围 [10, 16]。用 [`scripts/fig16_5_graur_load_bound.py`](../scripts/fig16_5_graur_load_bound.py) 生成。

![图 16.6](../figures/ch16/fig16_6_cvalue_genome_partition.png)

**图 16.6.** C 值跨度、相互重叠的人类基因组比例，以及 ENCODE 与约束的对照。(a) 作图所用的单倍体大小：*Utricularia gibba* 82 Mb [62]；*Arabidopsis thaliana* 125 Mb [61]；*Homo sapiens* 按 3100 Mb 作图，这是负荷计算中用作 G = 3.1e9 的惯用单倍体大小；Nurk 等 2022 年报道 T2T-CHM13 组装为 3.055 Gb [121]；*Paris japonica* 148.89 Gb [79]；*Tmesipteris oblanceolata* 160.45 Gb [79]。Tmesipteris / Utricularia 的倍数为 1956.7。(b) 各自独立发表、相互重叠且不相加的人类比例：编码外显子 1.22%；Lander 编码 1.50%；受约束 8.2% 和 10.7%；基因跨度 33.45%；散在重复 44.83%；T2T RepeatMasker 53.94%；源自重复 66–69% [5, 10, 13, 16, 119, 120, 122]。不受约束的内含子和基因间 DNA 并不是一个已发表的互斥类别。(c) ENCODE 2020 年 cCRE 7.9%；Rands 8.2%；Zoonomia 10.7%；ENCODE 2012 年生化 80.4% [5, 10, 16, 17]。用 [`scripts/fig16_6_cvalue_genome_partition.py`](../scripts/fig16_6_cvalue_genome_partition.py) 生成。

## 参考文献

1. Palazzo AF, Gregory TR (2014) The Case for Junk DNA. *PLoS Genetics* 10:e1004351. https://doi.org/10.1371/journal.pgen.1004351
2. Eddy SR (2012) The C-value paradox, junk DNA and ENCODE. *Current Biology* 22:R898-R899. https://doi.org/10.1016/j.cub.2012.10.002
3. Doolittle WF, Sapienza C (1980) Selfish genes, the phenotype paradigm and genome evolution. *Nature* 284:601-603. https://doi.org/10.1038/284601a0
4. Orgel LE, Crick FHC (1980) Selfish DNA: the ultimate parasite. *Nature* 284:604-607. https://doi.org/10.1038/284604a0
5. The ENCODE Project Consortium (2012) An integrated encyclopedia of DNA elements in the human genome. *Nature* 489:57-74. https://doi.org/10.1038/nature11247
6. Graur D, Zheng Y, Price N, et al. (2013) On the immortality of television sets: “function” in the human genome according to the evolution-free gospel of ENCODE. *Genome Biology and Evolution* 5:578-590. https://doi.org/10.1093/gbe/evt028
7. Doolittle WF (2013) Is junk DNA bunk? A critique of ENCODE. *Proceedings of the National Academy of Sciences* 110:5294-5300. https://doi.org/10.1073/pnas.1221376110
8. Kellis M, Wold B, Snyder MP, et al. (2014) Defining functional DNA elements in the human genome. *Proceedings of the National Academy of Sciences* 111:6131-6138. https://doi.org/10.1073/pnas.1318948111
9. Siepel A, Bejerano G, Pedersen JS, et al. (2005) Evolutionarily conserved elements in vertebrate, insect, worm, and yeast genomes. *Genome Research* 15:1034-1050. https://doi.org/10.1101/gr.3715005
10. Rands CM, Meader S, Ponting CP, et al. (2014) 8.2% of the human genome is constrained: variation in rates of turnover across functional element classes in the human lineage. *PLoS Genetics* 10:e1004525. https://doi.org/10.1371/journal.pgen.1004525
11. Graur D (2017) An Upper Limit on the Functional Fraction of the Human Genome. *Genome Biology and Evolution* 9:1880-1885. https://doi.org/10.1093/gbe/evx121
12. Nóbrega MA, Zhu Y, Plajzer-Frick I, et al. (2004) Megabase deletions of gene deserts result in viable mice. *Nature* 431:988-993. https://doi.org/10.1038/nature03022
13. de Koning APJ, Gu W, Castoe TA, et al. (2011) Repetitive Elements May Comprise Over Two-Thirds of the Human Genome. *PLoS Genetics* 7:e1002384. https://doi.org/10.1371/journal.pgen.1002384
14. Sundaram V, Wysocka J (2020) Transposable elements as a potent source of diverse cis-regulatory sequences in mammalian genomes. *Philosophical Transactions of the Royal Society B: Biological Sciences* 375:20190347. https://doi.org/10.1098/rstb.2019.0347
15. Lindblad-Toh K, Garber M, Zuk O, et al. (2011) A high-resolution map of human evolutionary constraint using 29 mammals. *Nature* 478:476-482. https://doi.org/10.1038/nature10530
16. Christmas MJ, Kaplow IM, Genereux DP, et al. (2023) Evolutionary constraint and innovation across hundreds of placental mammals. *Science* 380:eabn3943. https://doi.org/10.1126/science.abn3943
17. The ENCODE Project Consortium (2020) Expanded encyclopaedias of DNA elements in the human and mouse genomes. *Nature* 583:699-710. https://doi.org/10.1038/s41586-020-2493-4
18. Ponting CP, Hardison RC (2011) What fraction of the human genome is functional? *Genome Research* 21:1769-1776. https://doi.org/10.1101/gr.116814.110
19. Pheasant M, Mattick JS (2007) Raising the estimate of functional human sequences. *Genome Research* 17:1245-1253. https://doi.org/10.1101/gr.6406307
20. Haudry A, Platts AE, Vello E, et al. (2013) An atlas of over 90,000 conserved noncoding sequences provides insight into crucifer regulatory regions. *Nature Genetics* 45:891-898. https://doi.org/10.1038/ng.2684
21. Rodgers-Melnick E, Vera DL, Bass HW, et al. (2016) Open chromatin reveals the functional maize genome. *Proceedings of the National Academy of Sciences* 113:E3177-E3184. https://doi.org/10.1073/pnas.1525244113
22. Ricci WA, Lu Z, Ji L, et al. (2019) Widespread long-range cis-regulatory elements in the maize genome. *Nature Plants* 5:1237-1249. https://doi.org/10.1038/s41477-019-0547-0
23. Lu Z, Marand AP, Ricci WA, et al. (2019) The prevalence, evolution and chromatin signatures of plant regulatory elements. *Nature Plants* 5:1250-1259. https://doi.org/10.1038/s41477-019-0548-z
24. Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
25. Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10:uhad061. https://doi.org/10.1093/hr/uhad061
26. Kobayashi S, Goto-Yamamoto N, Hirochika H (2004) Retrotransposon-Induced Mutations in Grape Skin Color. *Science* 304:982-982. https://doi.org/10.1126/science.1095011
27. Walker AR, Lee E, Bogs J, et al. (2007) White grapes arose through the mutation of two similar and adjacent regulatory genes. *The Plant Journal* 49:772-785. https://doi.org/10.1111/j.1365-313X.2006.02997.x
28. Palazzo AF, Lee ES (2015) Non-coding RNA: what is functional and what is junk? *Frontiers in Genetics* 6. https://doi.org/10.3389/fgene.2015.00002
29. The ENCODE Project Consortium, Abascal F, Acosta R, et al. (2020) Perspectives on ENCODE. *Nature* 583:693-698. https://doi.org/10.1038/s41586-020-2449-8
30. Gulko B, Hubisz MJ, Gronau I, et al. (2015) A method for calculating probabilities of fitness consequences for point mutations across the human genome. *Nature Genetics* 47:276-283. https://doi.org/10.1038/ng.3196
31. di Iulio J, Bartha I, Wong EHM, et al. (2018) The human noncoding genome defined by genetic diversity. *Nature Genetics* 50:333-337. https://doi.org/10.1038/s41588-018-0062-7
32. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
33. Dukler N, Mughal MR, Ramani R, et al. (2022) Extreme purifying selection against point mutations in the human genome. *Nature Communications* 13. https://doi.org/10.1038/s41467-022-31872-6
34. Zoonomia Consortium, Genereux DP, Serres A, et al. (2020) A comparative genomics multitool for scientific discovery and conservation. *Nature* 587:240-245. https://doi.org/10.1038/s41586-020-2876-6
35. Sullivan PF, Meadows JRS, Gazal S, et al. (2023) Leveraging base-pair mammalian constraint to understand genetic variation and human disease. *Science* 380. https://doi.org/10.1126/science.abn2937
36. Chen S, Francioli LC, Goodrich JK, et al. (2024) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0
37. Kopp F, Mendell JT (2018) Functional Classification and Experimental Dissection of Long Noncoding RNAs. *Cell* 172:393-407. https://doi.org/10.1016/j.cell.2018.01.011
38. Hon CC, Ramilowski JA, Harshbarger J, et al. (2017) An atlas of human long non-coding RNAs with accurate 5′ ends. *Nature* 543:199-204. https://doi.org/10.1038/nature21374
39. Uszczynska-Ratajczak B, Lagarde J, Frankish A, et al. (2018) Towards a complete map of the human long non-coding RNA transcriptome. *Nature Reviews Genetics* 19:535-548. https://doi.org/10.1038/s41576-018-0017-y
40. Sarropoulos I, Marin R, Cardoso-Moreira M, et al. (2019) Developmental dynamics of lncRNAs across mammalian organs and species. *Nature* 571:510-514. https://doi.org/10.1038/s41586-019-1341-x
41. Liu SJ, Horlbeck MA, Cho SW, et al. (2017) CRISPRi-based genome-scale identification of functional long noncoding RNA loci in human cells. *Science* 355. https://doi.org/10.1126/science.aah7111
42. Ramilowski JA, Yip CW, Agrawal S, et al. (2020) Functional annotation of human long noncoding RNAs via molecular phenotyping. *Genome Research* 30:1060-1072. https://doi.org/10.1101/gr.254219.119
43. Goudarzi M, Berg K, Pieper LM, et al. (2019) Individual long non-coding RNAs have no overt functions in zebrafish embryogenesis, viability and fertility. *eLife* 8. https://doi.org/10.7554/elife.40815
44. Statello L, Guo CJ, Chen LL, et al. (2021) Gene regulation by long non-coding RNAs and its biological functions. *Nature Reviews Molecular Cell Biology* 22:96-118. https://doi.org/10.1038/s41580-020-00315-9
45. Chuong EB, Elde NC, Feschotte C (2017) Regulatory activities of transposable elements: from conflicts to benefits. *Nature Reviews Genetics* 18:71-86. https://doi.org/10.1038/nrg.2016.139
46. Bourque G, Burns KH, Gehring M, et al. (2018) Ten things you should know about transposable elements. *Genome Biology* 19. https://doi.org/10.1186/s13059-018-1577-z
47. Fueyo R, Judd J, Feschotte C, et al. (2022) Roles of transposable elements in the regulation of mammalian transcription. *Nature Reviews Molecular Cell Biology* 23:481-497. https://doi.org/10.1038/s41580-022-00457-y
48. Trizzino M, Park Y, Holsbach-Beltrame M, et al. (2017) Transposable elements are the primary source of novelty in primate gene regulation. *Genome Research* 27:1623-1633. https://doi.org/10.1101/gr.218149.116
49. Cosby RL, Judd J, Zhang R, et al. (2021) Recurrent evolution of vertebrate transcription factors by transposase capture. *Science* 371. https://doi.org/10.1126/science.abc6405
50. Stitzer MC, Anderson SN, Springer NM, et al. (2021) The genomic ecosystem of transposable elements in maize. *PLOS Genetics* 17:e1009768. https://doi.org/10.1371/journal.pgen.1009768
51. Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
52. Crisp PA, Marand AP, Noshay JM, et al. (2020) Stable unmethylated DNA demarcates expressed genes and their cis-regulatory space in plant genomes. *Proceedings of the National Academy of Sciences* 117:23991-24000. https://doi.org/10.1073/pnas.2010250117
53. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
54. Carbonell-Bejerano P, Royo C, Torres-Pérez R, et al. (2017) Catastrophic Unbalanced Genome Rearrangements Cause Somatic Loss of Berry Color in Grapevine. *Plant Physiology* 175:786-801. https://doi.org/10.1104/pp.17.00715
55. Ohno S (1972) So much "junk" DNA in our genome. *Brookhaven Symposia in Biology* 23:366-370. No DOI. Bibliographic details checked against PubMed PMID 5065367.
56. Brunet TDP, Doolittle WF (2014) Getting “function” right. *Proceedings of the National Academy of Sciences* 111:E3365. https://doi.org/10.1073/pnas.1409762111
57. Kellis M, Wold B, Snyder MP, et al. (2014) Reply to Brunet and Doolittle: Both selected effect and causal role elements can influence human biology and disease. *Proceedings of the National Academy of Sciences* 111:E3366. https://doi.org/10.1073/pnas.1410434111
58. Graur D (2019) Corrigendum to: “An Upper Limit on the Functional Fraction of the Human Genome”. *Genome Biology and Evolution* 11:3158. https://doi.org/10.1093/gbe/evz231
59. Galeota-Sprung B, Sniegowski P, Ewens W (2020) Mutational Load and the Functional Fraction of the Human Genome. *Genome Biology and Evolution* 12:273-281. https://doi.org/10.1093/gbe/evaa040
60. Kuderna LFK, Ulirsch JC, Rashid S, et al. (2024) Identification of constrained sequence elements across 239 primate genomes. *Nature* 625:735-742. https://doi.org/10.1038/s41586-023-06798-8
61. The Arabidopsis Genome Initiative (2000) Analysis of the genome sequence of the flowering plant Arabidopsis thaliana. *Nature* 408:796-815. https://doi.org/10.1038/35048692
62. Ibarra-Laclette E, Lyons E, Hernández-Guzmán G, et al. (2013) Architecture and evolution of a minute plant genome. *Nature* 498:94-98. https://doi.org/10.1038/nature12132
63. Schnable PS, Ware D, Fulton RS, et al. (2009) The B73 Maize Genome: Complexity, Diversity, and Dynamics. *Science* 326:1112-1115. https://doi.org/10.1126/science.1178534
64. The International Wheat Genome Sequencing Consortium (IWGSC), Appels R, Eversole K, et al. (2018) Shifting the limits in wheat research and breeding using a fully annotated reference genome. *Science* 361:eaar7191. https://doi.org/10.1126/science.aar7191
65. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
66. Muller HJ (1950) Our load of mutations. *American Journal of Human Genetics* 2:111-176. No DOI. Bibliographic details checked against PubMed PMID 14771033.
67. Gregory TR (2001) Coincidence, coevolution, or causation? DNA content, cell size, and the C-value enigma. *Biological Reviews* 76:65-101. https://doi.org/10.1111/j.1469-185x.2000.tb00059.x
68. Gregory TR (2005) The C-value Enigma in Plants and Animals: A Review of Parallels and an Appeal for Partnership. *Annals of Botany* 95:133-146. https://doi.org/10.1093/aob/mci009
69. Gregory TR (2005) Synergy between sequence and size in Large-scale genomics. *Nature Reviews Genetics* 6:699-708. https://doi.org/10.1038/nrg1674
70. Cavalier-Smith T (1978) Nuclear volume control by nucleoskeletal DNA, selection for cell volume and cell growth rate, and the solution of the DNA C-value paradox. *Journal of Cell Science* 34:247-278. https://doi.org/10.1242/jcs.34.1.247
71. Cavalier-Smith T (1982) Skeletal DNA and the Evolution of Genome Size. *Annual Review of Biophysics and Bioengineering* 11:273-302. https://doi.org/10.1146/annurev.bb.11.060182.001421
72. Cavalier-Smith T (2005) Economy, Speed and Size Matter: Evolutionary Forces Driving Nuclear Genome Miniaturization and Expansion. *Annals of Botany* 95:147-175. https://doi.org/10.1093/aob/mci010
73. Gregory TR, Hebert PDN (1999) The Modulation of DNA Content: Proximate Causes and Ultimate Consequences. *Genome Research* 9:317-324. https://doi.org/10.1101/gr.9.4.317
74. Pagel MD, Johnstone RA (1992) Variation across species in the size of the nuclear genome supports the junk-DNA explanation for the C-value paradox. *Proceedings of the Royal Society of London. Series B: Biological Sciences* 249:119-124. https://doi.org/10.1098/rspb.1992.0093
75. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
76. Pellicer J, Leitch IJ (2020) The Plant DNA C-values database (release 7.1): an updated online repository of plant genome size data for comparative studies. *New Phytologist* 226:301-305. https://doi.org/10.1111/nph.16261
77. Bennett MD, Leitch IJ (2011) Nuclear DNA amounts in angiosperms: targets, trends and tomorrow. *Annals of Botany* 107:467-590. https://doi.org/10.1093/aob/mcq258
78. Pellicer J, Fay MF, Leitch IJ (2010) The largest eukaryotic genome of them all? *Botanical Journal of the Linnean Society* 164:10-15. https://doi.org/10.1111/j.1095-8339.2010.01072.x
79. Fernández P, Amice R, Bruy D, et al. (2024) A 160 Gbp fork fern genome shatters size record for eukaryotes. *iScience* 27:109889. https://doi.org/10.1016/j.isci.2024.109889
80. The ENCODE Project Consortium (2004) The ENCODE (ENCyclopedia Of DNA Elements) Project. *Science* 306:636-640. https://doi.org/10.1126/science.1105136
81. The ENCODE Project Consortium (2007) Identification and analysis of functional elements in 1% of the human genome by the ENCODE pilot project. *Nature* 447:799-816. https://doi.org/10.1038/nature05874
82. Djebali S, Davis CA, Merkel A, et al. (2012) Landscape of transcription in human cells. *Nature* 489:101-108. https://doi.org/10.1038/nature11233
83. Thurman RE, Rynes E, Humbert R, et al. (2012) The accessible chromatin landscape of the human genome. *Nature* 489:75-82. https://doi.org/10.1038/nature11232
84. Ward LD, Kellis M (2012) Evidence of Abundant Purifying Selection in Humans for Recently Acquired Regulatory Functions. *Science* 337:1675-1678. https://doi.org/10.1126/science.1225057
85. Doolittle WF, Brunet TDP (2017) On causal roles and selected effects: our genome is mostly junk. *BMC Biology* 15:116. https://doi.org/10.1186/s12915-017-0460-9
86. Graur D, Zheng Y, Azevedo RBR (2015) An Evolutionary Classification of Genomic Function. *Genome Biology and Evolution* 7:642-645. https://doi.org/10.1093/gbe/evv021
87. Mouse Genome Sequencing Consortium (2002) Initial sequencing and comparative analysis of the mouse genome. *Nature* 420:520-562. https://doi.org/10.1038/nature01262
88. Cooper GM, Stone EA, Asimenos G, et al. (2005) Distribution and intensity of constraint in mammalian genomic sequence. *Genome Research* 15:901-913. https://doi.org/10.1101/gr.3577405
89. Davydov EV, Goode DL, Sirota M, et al. (2010) Identifying a High Fraction of the Human Genome to be under Selective Constraint Using GERP++. *PLoS Computational Biology* 6:e1001025. https://doi.org/10.1371/journal.pcbi.1001025
90. Meader S, Ponting CP, Lunter G (2010) Massive turnover of functional sequence in human and other mammalian genomes. *Genome Research* 20:1335-1343. https://doi.org/10.1101/gr.108795.110
91. Smith NGC, Brandström M, Ellegren H (2004) Evidence for turnover of functional noncoding DNA in mammalian genome evolution. *Genomics* 84:806-813. https://doi.org/10.1016/j.ygeno.2004.07.012
92. Dermitzakis ET, Reymond A, Antonarakis SE (2005) Conserved non-genic sequences — an unexpected feature of mammalian genomes. *Nature Reviews Genetics* 6:151-157. https://doi.org/10.1038/nrg1527
93. Villar D, Berthelot C, Aldridge S, et al. (2015) Enhancer Evolution across 20 Mammalian Species. *Cell* 160:554-566. https://doi.org/10.1016/j.cell.2015.01.006
94. Ludwig MZ, Bergman C, Patel NH, et al. (2000) Evidence for stabilizing selection in a eukaryotic enhancer element. *Nature* 403:564-567. https://doi.org/10.1038/35000615
95. Bejerano G, Pheasant M, Makunin I, et al. (2004) Ultraconserved Elements in the Human Genome. *Science* 304:1321-1325. https://doi.org/10.1126/science.1098119
96. Ahituv N, Zhu Y, Visel A, et al. (2007) Deletion of Ultraconserved Elements Yields Viable Mice. *PLoS Biology* 5:e234. https://doi.org/10.1371/journal.pbio.0050234
97. Katzman S, Kern AD, Bejerano G, et al. (2007) Human Genome Ultraconserved Elements Are Ultraselected. *Science* 317:915-915. https://doi.org/10.1126/science.1142430
98. Dickel DE, Ypsilanti AR, Pla R, et al. (2018) Ultraconserved Enhancers Are Required for Normal Development. *Cell* 172:491-499.e15. https://doi.org/10.1016/j.cell.2017.12.017
99. Snetkova V, Pennacchio LA, Visel A, et al. (2022) Perfect and imperfect views of ultraconserved sequences. *Nature Reviews Genetics* 23:182-194. https://doi.org/10.1038/s41576-021-00424-x
100. Carninci P, Kasukawa T, Katayama S, et al. (2005) The Transcriptional Landscape of the Mammalian Genome. *Science* 309:1559-1563. https://doi.org/10.1126/science.1112014
101. The FANTOM Consortium and the RIKEN PMI and CLST (DGT) (2014) A promoter-level mammalian expression atlas. *Nature* 507:462-470. https://doi.org/10.1038/nature13182
102. Derrien T, Johnson R, Bussotti G, et al. (2012) The GENCODE v7 catalog of human long noncoding RNAs: Analysis of their gene structure, evolution, and expression. *Genome Research* 22:1775-1789. https://doi.org/10.1101/gr.132159.111
103. Harrow J, Frankish A, Gonzalez JM, et al. (2012) GENCODE: The reference human genome annotation for The ENCODE Project. *Genome Research* 22:1760-1774. https://doi.org/10.1101/gr.135350.111
104. Frankish A, Diekhans M, Ferreira AM, et al. (2019) GENCODE reference annotation for the human and mouse genomes. *Nucleic Acids Research* 47:D766-D773. https://doi.org/10.1093/nar/gky955
105. Frankish A, Diekhans M, Jungreis I, et al. (2021) GENCODE 2021. *Nucleic Acids Research* 49:D916-D923. https://doi.org/10.1093/nar/gkaa1087
106. van Bakel H, Nislow C, Blencowe BJ, et al. (2010) Most “Dark Matter” Transcripts Are Associated With Known Genes. *PLoS Biology* 8:e1000371. https://doi.org/10.1371/journal.pbio.1000371
107. Kapranov P, Cheng J, Dike S, et al. (2007) RNA Maps Reveal New RNA Classes and a Possible Function for Pervasive Transcription. *Science* 316:1484-1488. https://doi.org/10.1126/science.1138341
108. Struhl K (2007) Transcriptional noise and the fidelity of initiation by RNA polymerase II. *Nature Structural & Molecular Biology* 14:103-105. https://doi.org/10.1038/nsmb0207-103
109. Ulitsky I, Bartel DP (2013) lincRNAs: Genomics, Evolution, and Mechanisms. *Cell* 154:26-46. https://doi.org/10.1016/j.cell.2013.06.020
110. Palazzo AF, Koonin EV (2020) Functional Long Non-coding RNAs Evolve from Junk Transcripts. *Cell* 183:1151-1161. https://doi.org/10.1016/j.cell.2020.09.047
111. Haldane JBS (1937) The Effect of Variation of Fitness. *The American Naturalist* 71:337-349. https://doi.org/10.1086/280722
112. Kimura M (1968) Evolutionary Rate at the Molecular Level. *Nature* 217:624-626. https://doi.org/10.1038/217624a0
113. Ohta T (1973) Slightly Deleterious Mutant Substitutions in Evolution. *Nature* 246:96-98. https://doi.org/10.1038/246096a0
114. Kondrashov AS (1995) Contamination of the genome by very slightly deleterious mutations: why have we not died 100 times over? *Journal of Theoretical Biology* 175:583-594. https://doi.org/10.1006/jtbi.1995.0167
115. Kondrashov AS (1988) Deleterious mutations and the evolution of sexual reproduction. *Nature* 336:435-440. https://doi.org/10.1038/336435a0
116. Lesecque Y, Keightley PD, Eyre-Walker A (2012) A Resolution of the Mutation Load Paradox in Humans. *Genetics* 191:1321-1330. https://doi.org/10.1534/genetics.112.140343
117. Agrawal AF, Whitlock MC (2012) Mutation Load: The Fitness of Individuals in Populations Where Deleterious Alleles Are Abundant. *Annual Review of Ecology, Evolution, and Systematics* 43:115-135. https://doi.org/10.1146/annurev-ecolsys-110411-160257
118. Charlesworth B (2013) WHY WE ARE NOT DEAD ONE HUNDRED TIMES OVER. *Evolution* 67:3354-3361. https://doi.org/10.1111/evo.12195
119. International Human Genome Sequencing Consortium (2001) Initial sequencing and analysis of the human genome. *Nature* 409:860-921. https://doi.org/10.1038/35057062
120. International Human Genome Sequencing Consortium (2004) Finishing the euchromatic sequence of the human genome. *Nature* 431:931-945. https://doi.org/10.1038/nature03001
121. Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
122. Hoyt SJ, Storer JM, Hartley GA, et al. (2022) From telomere to telomere: The transcriptional and epigenetic state of human repeat elements. *Science* 376:eabk3112. https://doi.org/10.1126/science.abk3112
123. Clamp M, Fry B, Kamal M, et al. (2007) Distinguishing protein-coding and noncoding genes in the human genome. *Proceedings of the National Academy of Sciences* 104:19428-19433. https://doi.org/10.1073/pnas.0709013104
124. Yue F, Cheng Y, Breschi A, et al. (2014) A comparative encyclopedia of DNA elements in the mouse genome. *Nature* 515:355-364. https://doi.org/10.1038/nature13992
125. Bennetzen JL, Wang H (2014) The Contributions of Transposable Elements to the Structure, Function, and Evolution of Plant Genomes. *Annual Review of Plant Biology* 65:505-530. https://doi.org/10.1146/annurev-arplant-050213-035811
126. Wendel JF, Jackson SA, Meyers BC, et al. (2016) Evolution of plant genome architecture. *Genome Biology* 17:37. https://doi.org/10.1186/s13059-016-0908-1
127. Hidalgo O, Pellicer J, Christenhusz M, et al. (2017) Is There an Upper Limit to Genome Size? *Trends in Plant Science* 22:567-573. https://doi.org/10.1016/j.tplants.2017.04.005
