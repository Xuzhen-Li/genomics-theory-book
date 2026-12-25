# 第 16 章 垃圾 DNA 与 ENCODE 之争

**地位：人类基因组中有很大的无功能部分已验证；把 ENCODE 的 80% 生化活性解读为功能已被否定。** 比较基因组学测得人类基因组约 5–11% 受纯化选择约束，具体比例随方法和功能序列更替速率而异：Rands 等估算为 8.2%（7.1–9.2%），Zoonomia 检出至少 3.32 亿个碱基（约 10.7%）。校正后的突变负荷上限为 15%，后续分析指出，这类上限高度依赖新突变的适合度效应。转录或蛋白结合之类的生化活性在基因组大部分区域都很常见：ENCODE 2012 年摘要将 80% 的基因组划为具有生化功能，正文则给出 80.4% 至少参与一次生化 RNA 和/或染色质事件。活性不等于受选择维持的功能。在这些方法给出的区间内，功能序列的准确占比仍有争议。

本仓库相关条目：[c-value-junk-dna](../../theories/c-value-junk-dna/THEORY.md)、[selfish-dna](../../theories/selfish-dna/THEORY.md)、[mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md)、[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)、[drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md)。

## 16.1 内容与历史

### 16.1.1 理论的陈述

大多数真核生物的基因组里，很大一部分对个体并无功能。这一判断源于早期观察和经典遗传学推导，包括 C 值悖论（第 15 章）与突变负荷 [1, 2]。Gregory 后来改用“C 值之谜”这一说法：真核生物基因组大小跨度极大，却与生物体复杂程度无关，其起源和非随机分布至今未解 [67, 68]。当时有两类对立假说。突变压力假说视大部分额外 DNA 为垃圾或自私序列；核骨架与整体 DNA 假说则把 DNA 总量看作核体积和细胞体积的决定因素，对细胞大小的选择由此顺带调节基因组大小 [67, 70, 71]。Pagel 和 Johnstone 分析物种间核基因组大小的变异，认为结果支持用垃圾 DNA 解释 C 值悖论 [74]。Gregory 和 Hebert 区分了 DNA 含量变化的近因与个体层面的终极后果 [73]。Lynch 和 Conery 提出，有效群体大小长期下降会导致真核生物基因组被动扩张 [75]。这些 C 值机制已在第 15 章展开。本章聚焦一个更具体的问题：在已测序基因组（尤其是人类基因组）中，究竟有多少序列受纯化选择约束，它与生化活性是什么关系。

1972 年，Ohno 用“垃圾 DNA”指不编码有用产物的序列，认为基因组中很大一部分是失活的基因残迹 [55]。1980 年，《自然》刊出两篇论文。两篇研究指出，许多重复 DNA 得以扩散，靠的是在基因组内高效复制自身，与宿主是否受益无关。Doolittle 和 Sapienza 指出，基因组内选择足以产生转座子这类唯一“功能”就是存续的 DNA，无须强加任何表型功能 [3]；Orgel 和 Crick 将这类序列称作寄生者，按优势复制子的自然选择来剖析其扩散 [4]。后续争论围绕两种定义展开：选择效应功能指由自然选择维持的能力，因果作用活性只看序列做了什么，不管选择是否维系它 [6, 56]。Graur、Zheng 和 Azevedo 按进化含义给基因组功能分类，将选择效应功能与其他用法切开 [86]。Doolittle 和 Brunet 据此断定，按选择效应标准，基因组大部分都是垃圾 [85]。

人类基因组中，编码蛋白的序列很少。Lander 等基于草图估算，编码序列约占基因组的 1.5%，散在重复序列占 44.83% [119]。完成版常染色质序列将编码外显子定为约 34 Mb（约占常染色质基因组的 1.2%），非翻译区另覆盖约 21 Mb（约占 0.7%） [120]。Clamp 等随后在人类目录中区分了蛋白编码基因与非编码基因 [123]。这组基础占比，构成了后续对照进化约束与 ENCODE 生化覆盖率的背景（图 16.6）。

### 16.1.2 历史与关键论文

Cavalier-Smith 提出，核 DNA 量通过核骨架作用控制核体积，对细胞体积和生长速率的选择由此调整基因组大小 [70]。他后来改称“骨架 DNA”，把基因组大小的演变归结为核结构问题，和基因数目脱钩 [71]。2005 年，他综述了驱动核基因组小型化与扩张的进化力量，包括经济性、速度和大小 [72]。Gregory 在 2001 年综述中追问：DNA 含量、细胞大小及相关性状之间的关联，究竟反映巧合、共进化还是因果 [67]？2005 年，他比较了植物与动物中的 C 值之谜，呼吁建立共同的研究计划 [68]；配套文章也将序列内容和基因组大小视为大规模基因组学中相关却不同的两个问题 [69]。这些研究测不出受选择比例。它们只澄清一点：大基因组不等于多基因基因组，整体 DNA 量可以和细胞性状相关，却不需要每个核苷酸都承担选择效应意义上的序列功能。

ENCODE 项目立项之初，目标是找全人类基因组里的功能元件 [80]。2007 年的试点项目分析了 1% 的人类基因组，发现其中很大一部分存在转录并与染色质标记相关 [81]。2012 年，ENCODE 联盟完成全基因组尺度的转录、转录因子结合、染色质结构与组蛋白修饰图谱，并在摘要中写道这些数据“使我们能够为基因组的 80% 指定生化功能” [5]。同一论文正文则给出实测比例：80.4% 的人类基因组至少在一种细胞类型中参与过至少一次生化 RNA 和/或染色质事件 [5]。配套论文分别刻画了人类细胞的转录景观和可及染色质景观 [82, 83]。GENCODE 提供了 ENCODE 所用的参考注释，含长非编码 RNA 目录 [102, 103]。这成了又一次宣告“垃圾 DNA 已死”的高调声音 [1]。进化生物学家很快反击。Graur 等指出，这一宣告与纯化选择保守区不到 10% 的估计直接矛盾，ENCODE 所用的因果作用定义应用前后不一，且偏重统计敏感性而牺牲了特异性 [6]。Doolittle 拿比人类大得多的基因组发问：ENCODE 式元件的数量会跟着膨胀吗？他认为答案只有两种：要么 ENCODE 把许多常规生物学意义上无功能的位点算了进去，要么相同功能在更大基因组里分布得更分散 [7]。几位 ENCODE 研究者后来同意，生化活性区域覆盖面远超进化保守区，必须把生化、进化和遗传证据结合起来 [8]。Brunet 和 Doolittle 随后挑明，Kellis 等仍未区分因果作用活性与选择效应功能，光靠改进活性检测本身解决不了关于“功能”含义的分歧 [56]。Kellis 等回称，生化目录同时囊括选择效应元件与因果作用元件，两类元件中的变异都能影响人类生物学和疾病 [57]。

早在 ENCODE 2012 之前，进化约束的测算就已积累。小鼠基因组论文通过人鼠比对定位保守序列 [87]。Cooper 等刻画了哺乳动物序列中约束的分布和强度 [88]。Ponting 和 Hardison 综述了人类基因组的功能占比，指出功能更替会让全真兽类约束低估真实功能，并估算稳态受选择比例为 10–15% [18]。Ward 和 Kellis 测得约 5% 的人类基因组在哺乳动物间保守，另有至少 4% 处于谱系特异约束之下 [84]。原文未合并这两个数字，此处分开保留。Rands 等后来将更替纳入计算，给出 8.2%（7.1–9.2%）的结果 [10]。

2015 年，Palazzo 和 Lee 指出，关于隐藏功能的猜测大多集中在低水平转录区，主张在缺乏功能数据时，合理的零假设是把所讨论的 RNA 视作垃圾 [28]。2017 年，Graur 用突变负荷论证人类基因组的功能占比不能超过 25%；2019 年的更正补回了平均适合度公式漏掉的因子 2，将数值上限压低到 15% [11, 58]。25% 仅出自 2017 年原摘要。它已不再是现行发表的上限。2020 年，Galeota-Sprung、Sniegowski 和 Ewens 提出异议：在有限群体中，理想的无突变基因型几乎不可能出现，以此为参照算出的负荷界限在经验上脱离实际，且任何负荷上限都强烈依赖新有害突变的选择系数 [59]。2020 年，一篇 ENCODE 展望文章回顾了自 2003 年启动绘制功能元件图谱以来的进展，第三阶段共生成近 100 万个人类和超过 300,000 个小鼠候选顺式调控元件（cCRE）注释，这些元件可能参与基因表达调控 [29]。2023 年，240 种胎盘哺乳动物的 Zoonomia 比对测出至少 3.32 亿个受约束碱基，约占人类基因组的 10.7% [16]。2024 年，Kuderna 等比对 239 个灵长类基因组，找出一批在灵长类中受约束、在其他胎盘哺乳动物中不受约束的调控元件 [60]。

## 16.2 预测

### 16.2.1 功能意味着约束

受自然选择维持的 DNA，积累的替换和插入缺失理应少于中性序列，因此受约束比例可用于估算选择效应功能占比 [9, 10]。对近缘物种做深度比对，能找回宽跨度哺乳动物比对漏掉的谱系特异受选择序列 [10, 60]。功能序列持续更替，全真兽类比对同样可能漏掉曾在人类谱系上受选择的位点 [18, 90, 91]。超保守元件代表了约束的极端。Bejerano 等识别出数百段长度超过 200 bp、在人、小鼠和大鼠中完全相同的片段 [95]。不过，极端保守未必意味着个体存活所必需，下文缺失实验会检验这一点 [96, 98]。

### 16.2.2 负荷限制功能

突变率恒定时，功能区越大，每代新增的有害突变就越多；群体可承受的最大生育力由此给出上限（图 16.2 和图 16.5） [11]。这条脉络由来已久。Haldane 探讨了适合度变异的效应，Muller 随后提出人类突变负荷问题 [66, 111]。Kimura 用分子进化的高速率论证大多数替换属中性或近中性，从互补角度说明大多数 DNA 变化不受选择维持 [112]。Ohta 探讨了轻微有害替换的作用 [113]。Kondrashov 追问基因组为何没有被极轻微的有害突变淹没，更早之前还将有害突变视为有性生殖进化的推力 [114, 115]。Lesecque、Keightley 和 Eyre-Walker 重审了人类突变负荷悖论 [116]。Agrawal 和 Whitlock 综述了有害等位基因富集群体中的个体适合度，即突变负荷 [117]。Charlesworth 追问人类为何没有死去一百次，强调答案取决于适合度效应分布以及负荷的定义方式 [118]。

在 Graur 的模型中，平均适合度为 w = (1 − 2 μ_del)^n，其中 μ_del 为每个功能位点的有害突变率，n 为功能位点数；替换生育力 1/w 不能无限拔高 [11, 58]。经 2019 年更正，这一论证将上限锁定在 15% [58]。2017 年原摘要曾给出 25% [11]。图 16.5 是本书使用的相关 Haldane–Muller 计算，与重算 Graur 已发表表格有别。计算取单倍体大小 G = 3.1e9 bp，基准点突变率 μ = 1.2e-8 每 bp 每代。一个二倍体合子获得 U = 2 G f μ p 个新有害突变，f 为功能比例，p 为功能 DNA 中突变有害的比例。乘性选择下，平均适合度 W = exp(−U)，所需平均生育力 F_min = 2 exp(U)；当 p = 1 时，F_min = 2 exp(2 G f μ)。取 μ = 1.2e-8 且 p = 1，脚本算得：f = 0.082 时 U = 6.1008、F_min = 8.924292e+02；f = 0.107 时 U = 7.9608、F_min = 5.732730e+03；f = 0.150 时 U = 11.1600、F_min = 1.405259e+05；f = 0.250 时 U = 18.6000、F_min = 2.392805e+08；f = 0.800 时 U = 59.5200、F_min = 1.413310e+26。数值飙升得极快。

生育力代价对参数极其敏感。在 f = 0.082 下，若把 p 分别降至 0.20、0.10 和 0.05，F_min 随之落到 6.775459、3.681157 和 2.713359。保持 p = 1 和 f = 0.082，μ = 1.0e-8 给出 F_min = 3.228369e+02，μ = 1.5e-8 则升至 F_min = 4.101661e+03。截断选择同样大幅改变结果，这里取截断阈值 T = 5、10 和 20 作示意参数（无对应的已发表人类数值）。在 f = 0.082、p = 1 且 μ = 1.2e-8 时，乘性适合度为 W_mult = 2.241074e-03；改用 T = 5 截断可得 W = 4.296278e-01、F = 4.655192；T = 10 得 W = 9.530747e-01、F = 2.098471；T = 20 得 W = 9.999981e-01、F = 2.000004。这些算例只说明生育力代价对 f、p、μ 和适合度模型的敏感度，并不取代 Graur 已发表的上限（2017 年为 25%，2019 年更正后为 15%） [11, 58]。Galeota-Sprung 等改以有限群体中可能存在的最适基因型为参照，同样指出除非有害突变效应很大，突变负荷不太可能框出很紧的上限 [59]。

### 16.2.3 基因组大部分可有可无

删除不含保守元件的大段非编码区，往往不应出现可见表型 [12]。超保守元件的情况更复杂。若一段序列因选择效应功能而保守，缺失通常应有后果；可单凭保守性，无法保证在个体层面测出可检测的表型 [95, 96]。Palazzo 和 Gregory 据此把垃圾 DNA 定为不受约束序列的默认判读 [1]。

### 16.2.4 垃圾大多来自重复序列

无功能部分的主体应是转座子及其残迹，偶尔有片段被征用 [13, 14]。在植物中，紧凑基因组重复序列很少，大型作物基因组则多半由转座子 DNA 构成（图 16.4） [61, 62, 63]。受转座子、多倍化与分级丢失共同塑造，许多植物谱系的重复含量随基因组大小同步上升 [125, 126]。已记录的最大真核生物基因组，包括 *Paris japonica* 和 *Tmesipteris oblanceolata*，位于这一跨度的顶端，另一端则是 *Utricularia gibba*（图 16.6a） [62, 78, 79]。Hidalgo 等曾探讨基因组大小是否存在上限 [127]。看人类基因组时要留心口径差异。各自独立发表的编码外显子、受约束碱基、基因跨度和重复注释计数的是不同类别，彼此重叠，相加绝非 100%；不受约束的内含子和基因间 DNA 也从未作为互斥类别发表过（图 16.6b） [10, 13, 16, 119, 120, 122]。

## 16.3 支持证据

### 16.3.1 受约束的只是一小部分

PhastCons 保守元件覆盖人类基因组约 3–8%，远低于果蝇（37–53%）、秀丽隐杆线虫（18–37%）和酵母（47–68%）等紧凑基因组 [9]。基于 29 种哺乳动物比对，人类基因组至少有 5.5% 受纯化选择约束 [15]。Cooper 等发现哺乳动物序列的约束分布不均，只有少数区域承受更强的纯化选择 [88]。GERP++ 曾检出人类基因组中更高比例的受约束序列，但其方法与阈值无法和后续哺乳动物比对互换 [89]。考虑更替后，Rands 等算得受约束比例为 8.2%（7.1–9.2%），但自人鼠分化以来在两物种中始终保持约束的只有 2.2%（图 16.1） [10]。Ward 和 Kellis 测得约 5% 在哺乳动物间保守，另有至少 4% 处于谱系特异约束之下 [84]。240 种哺乳动物比对识别出至少 3.32 亿个受约束碱基（约 10.7%）；在 1.01 亿个显著受约束单碱基中，80% 位于蛋白编码外显子之外，一半没有 ENCODE 注释 [16]。采用不同定义，数值随之变动：fitCons 估算自人类与黑猩猩分化以来有 4.2–7.5% 的人类核苷酸影响适合度 [30]；240 种哺乳动物单碱基 phyloP 检出 3.3% 显著受约束 [35]；ExtRaINSIGHT 估计约 0.4–0.7% 处于超选择之下 [33]。Kuderna 等在同一 phyloP 阈值下测得，239 种灵长类中有 3.1% 的人类碱基名义受约束，240 种哺乳动物中为 7.1%，灵长类 phastCons 元件覆盖 5.1%（图 16.3） [60]。这些比例不能混用。各研究计数单位、所用比对和错误发现阈值都不相同。

把上述数字放进人类基因组的实际构成中，尺度便一目了然。在完成版序列里，编码外显子覆盖常染色质基因组约 1.2%；图 16.6 所用的 ENCODE 2012 分析则把 GENCODE 蛋白编码外显子定在 1.22% [5, 120]。Lander 等基于草图曾估算编码序列约占 1.5% [119]。蛋白编码基因从起始到终止的跨度大得多，ENCODE 2012 测得为 33.45%，主体是内含子 [5]。由于本章依据的原始页面未能确认全基因组内含子的确切占比，此处不引用该数字。重复注释同样取决于方法。Lander 等测得散在重复序列占 44.83% [119]，T2T-CHM13 的 RepeatMasker 注释覆盖该组装的 53.94% [121, 122]，de Koning 等则估出人类基因组的 66–69% 属重复序列或源自重复序列 [13]。图 16.6b 将这些相互重叠的类别并列画出，互不相加。

### 16.3.2 来自负荷的上限

群体大小恒定时，抵消突变负荷所需的额外生育力取决于功能位点数、突变率及有害突变比例。补回漏掉的因子 2 后，Graur 认定功能部分不能超过 15%；若有害突变间常见正上位效应，上限还会更低（图 16.2） [11, 58]。2017 年原摘要曾给出 25%，这里采用更正后的数字 [58]。图 16.5 将同一生育力问题放到 Haldane–Muller 曲线上。取 μ = 1.2e-8 且 p = 1：对应 Rands 估计 f = 0.082 时，F_min = 8.924292e+02；对应 Zoonomia 下限 f = 0.107 时，F_min = 5.732730e+03；取近更正后 Graur 上限的 f = 0.150 时，F_min = 1.405259e+05；取 2017 年旧数 f = 0.250 时，F_min = 2.392805e+08；拉到 ENCODE 80% 的生化活性数字处，F_min = 1.413310e+26，远超任何合理的人类生育力。这些只是上述假设下的脚本输出。已发表的正式上限仍是 2017 年摘要的 25% 与 2019 年更正后的 15% [11, 58]。

### 16.3.3 缺失实验

纯合缺失 1,511 kb 和 845 kb 非编码基因荒漠（共含 1,243 个人与啮齿类间保守序列）的小鼠，在形态、繁殖适合度、生长和寿命上均与野生型无异 [12]。Ahituv 等敲除超保守元件后，也得到了正常存活的小鼠 [96]。反例同样存在。Dickel 等证实，部分超保守增强子为正常发育所必需 [98]。Snetkova 等综述了超保守序列的完整与不完整图景，直指极端保守与缺失实验结果分歧之间的张力 [99]。在人类群体多态性数据中，Katzman 等发现超保守元件处于超选择之下 [97]。合起来看，一些保守非编码 DNA 敲除后毫无可见个体表型，另一些超保守增强子却影响发育，单凭敲除记录无法把整个保守区换算成单一的功能百分数。

### 16.3.4 重复序列

与共有序列比对时，人类基因组约一半被识别为转座子；改用更灵敏的方法，重复序列或源自重复序列的比例升至 66–69% [13]。T2T-CHM13 组装回收了此前未完成的区域，RepeatMasker 注释覆盖率达 53.94% [121, 122]。早在草图阶段，Lander 等就已将 44.83% 归入散在重复序列 [119]。这些数字与内含子、基因间 DNA 高度重叠。它们绝不能与受约束部分相加。

### 16.3.5 ENCODE 自己的数据

2020 年的候选顺式调控元件登记库基于与基因调控直接相关的特定数据类型建成，收录 926,535 个人类元件（覆盖基因组 7.9%）和 339,815 个小鼠元件（覆盖 3.4%） [17]。这一比例大幅回落。它接近图 16.3 中的约束估计，远低于 2012 年 80% 的生化活性数字 [5, 17]。图 16.6c 将四组口径并排放置：ENCODE 2020 年 cCRE 覆盖率 7.9%，Rands 约束 8.2%，Zoonomia 约束 10.7%，ENCODE 2012 年生化覆盖率 80.4%。需要分清，2012 年论文摘要措辞仍是 80%，正文覆盖率数字为 80.4% [5]。另一项小鼠比较 ENCODE 分析，同样在第二个哺乳动物中绘制了生化注释 [124]。

## 16.4 反面证据与难点

### 16.4.1 更替掩盖功能

功能元件会更替，保守信号随之淡去。寿命短或谱系特异的元件留下的长期约束很少，全哺乳动物保守性因此会低估功能：小鼠预测受约束的非编码序列约一半不与大鼠共有 [10, 18]。Smith、Brandström 和 Ellegren 早年检出哺乳动物功能非编码 DNA 更替的证据 [91]，Meader、Ponting 和 Lunter 随后估算了人类与其他哺乳动物中功能序列的大规模更替 [90]。Ponting 和 Hardison 指出，这类更替会使全真兽类比对低估功能，稳态受选择比例应在 10–15% [18]。Ward 和 Kellis 将谱系特异约束视为新近获得的调控功能受纯化选择的证据，在约 5% 的哺乳动物保守区外又测出至少 4% [84]。Dermitzakis、Reymond 和 Antonarakis 曾综述保守非基因序列，视其为哺乳动物基因组的一大意外特征 [92]。增强子层面的证据同样直接：Villar 等横跨 20 种哺乳动物，发现增强子活性存在广泛的进化更替 [93]；更早的 Ludwig 等就已证明，一条序列并未完全保守的真核增强子仍处于稳定化选择之下 [94]。Kuderna 等则直接检出 111,318 个 DNase I 超敏位点和 267,410 个转录因子结合位点，它们在灵长类中受约束，在其他胎盘哺乳动物中不受约束，证实了一部分受选择调控序列确属谱系特异 [60]。

### 16.4.2 中性参照

约束测算通常假定古老的转座子来源参照序列按中性进化。这一前提未必稳固。Pheasant 和 Mattick 指出，若这一假设有误，功能占比可能远超 5% [19]。

### 16.4.3 征用

部分“垃圾”会被宿主征用为功能元件。转座子能提供增强子、启动子、沉默子和边界元件 [14]；29 种哺乳动物比对中有 28 万个非编码元件是从可移动元件征用而来 [15]。在哺乳动物中，转座子还能改变三维染色质结构、产生新的调控基因 [47]，与宿主外显子的融合也可能造出新的脊椎动物基因，蝙蝠转录调控因子 *KARABINER* 便是实例 [49]。

### 16.4.4 什么算功能

这场争论部分源于用词分歧。选择效应与因果作用回答的是不同问题 [6, 7, 56]，Kellis 等则认为生化、进化和遗传方法提供互补信息 [8]。Graur、Zheng 和 Azevedo 提出了基因组功能的进化分类 [86]。Doolittle 和 Brunet 指出，因果作用活性很普遍，垃圾 DNA 论断关心的量只有选择效应功能 [85]。Kellis 等接受这一区分，同时主张两类元件都与人类性状和疾病有关 [57]。落到实操层面，由于增强子和启动子常起始双向转录，从广泛转录中区分出有功能的非编码转录本依旧困难 [37]；Palazzo 和 Lee 据此主张，把未经表征的非编码 RNA 视作垃圾应作为零假设 [28]。

广泛转录早在 ENCODE 2012 之前就已有记录。FANTOM3 图谱描述了哺乳动物基因组大面积转录的景观 [100]，Kapranov 等划分了 RNA 类别并探讨广泛转录的潜在功能 [107]。Struhl 从 RNA 聚合酶 II 起始忠实性入手，剖析了转录噪声 [108]。van Bakel 等发现，大多数“暗物质”转录本与已知基因相关 [106]。此后，Djebali 等发布了人类细胞的 ENCODE 转录景观 [82]，Ulitsky 和 Bartel 综述了 lincRNA 的基因组学、进化与机制 [109]，Palazzo 和 Koonin 提出有功能的长非编码 RNA 可由垃圾转录本进化而来 [110]，FANTOM5 也提供了启动子水平的哺乳动物表达图谱 [101]。转录普遍存在早已坐实。但这无法替每条转录本背书选择效应功能。

![图 16.7](../figures/ch16/fig16_7_genome_functional_fraction_definitions.png)

**图 16.7. 基因组"功能"的定义为何存在分歧：人类基因组的嵌套视角。** (a) 人类基因组（约 3 Gb）的嵌套比例。蛋白质编码外显子（约 1–1.5%，约 20,000 个蛋白质编码基因）位于进化上受约束的部分之内（约 5–10%，在哺乳动物中受纯化选择而保守，包括蛋白质编码外显子、受约束的调控元件和保守的非编码 RNA）[10, 15, 16]。受约束的部分又位于有生化活性的部分之内（约 80%，ENCODE 的定义为在至少一种细胞类型中被转录成 RNA、被蛋白质结合或带有染色质标记，包括广泛转录和中性转座元件的活性）[5]。其余部分是无标记或不受约束的重复序列和中性的基因间 DNA。(b) 判断功能的三种标准。生化活性属于因果作用观，用 RNA-seq、ChIP-seq 和 DNase-seq 检测；覆盖面广（约 80%），但无法区分有生物学用途的活性和生化噪声。进化约束属于选择效应观，用跨物种保守性和纯化选择检测；估计保守（约 5–10%），能防止假阳性，但会漏掉在特定谱系中快速更替的元件。遗传或表型扰动通过基因敲除、CRISPR 缺失或疾病遗传学进行，能直接显示表型效应，但细微或依赖特定条件的效应难以在全基因组范围检测 [6, 7, 8]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [5, 6, 7, 8, 10, 15, 16]。

### 16.4.5 负荷上限取决于适合度模型

Galeota-Sprung 等表明，在有限的人类群体中，零有害突变的基因型只是纸面参照；实际可能存在的最适基因型，其适合度强烈依赖选择系数 s [59]。当 s = 10^−2 时，模型给不出支持很紧负荷上限的依据；当 s 小得多时，适合度分布变得很窄。加上上位效应的制约，单靠负荷论证无法终结功能比例之争 [59]。图 16.5 的截断选择演示了相关问题：在 f = 0.082、p = 1 且 μ = 1.2e-8 时，乘性适合度 W_mult = 2.241074e-03，而 T = 10 截断（示意阈值，无对应的拟合人类数值）给出 W = 9.530747e-01、F = 2.098471。模型一变，生育力代价随之改写。同一功能比例并不对应单一的生育力数字 [59, 117, 118]。

## 16.5 地位与理由

### 16.5.1 地位标签及其理由

**很大的无功能部分：已验证。ENCODE 80% 即功能：已否定。** 多种独立的比较方法把人类基因组受约束部分定在约 5–11%，包括 Rands 等的 8.2%（7.1–9.2%）与 Zoonomia 的至少 10.7% [9, 10, 15, 16]。校正后的突变负荷计算把功能上限定在 15%（2017 年原摘要曾给出 25%） [11, 58]。大段非编码缺失可以无害 [12]。ENCODE 的 80% 测的只是生化活性，与受选择维持的功能两不相干；2012 年正文测出至少参与一次生化 RNA 和/或染色质事件的区域占 80.4%，而 ENCODE 自己后来的登记库仅覆盖 7.9% [5, 8, 17]。功能部分究竟落在约束和负荷范围的哪一处，其中多少属谱系特异，至今未解 [10, 18, 59, 60]。图 16.3 汇总了各家发表的估计，全部远低于 80%，彼此口径各异；图 16.6c 则把 7.9%、8.2%、10.7% 与 80.4% 放在同一轴上对照。

### 16.5.2 什么结果会改变判断

推翻“人类基因组大部分无功能”的判断，需要两类证据之一：证明大部分非编码 DNA 处于纯化选择之下，或删除大段非保守区后出现一致的适合度效应。目前的数据走向恰好相反。Pheasant 和 Mattick 虽质疑中性参照假设 [19]，寿命短或谱系特异元件留下的长期约束也很少 [10, 18]，但实测约束依然偏低：240 种哺乳动物的单碱基 phyloP 评分只识别出 3.3% 显著受约束 [35]；ExtRaINSIGHT 据 71,702 个基因组中罕见变异的缺失，估出约 0.4–0.7% 处于超选择之下 [33]；来自 76,156 个人类基因组的约束图也显示，蛋白编码序列的平均约束强于非编码序列 [36]。敲除实验结果相近：在斑马鱼中删除 25 个选定的长非编码 RNA，无一为胚胎发育、存活或生育所必需 [43]。如果中性参照假设不成立，或更替掩盖了大量谱系特异功能，功能占比确实可能更高；但即便负荷上限如 Galeota-Sprung 等所论证的那样更宽，拓宽的也只是人口学容许范围，并不会抬高进化约束估计 [59]。

## 16.6 植物、作物与葡萄

### 16.6.1 十字花科

比对九个十字花科基因组，拟南芥至少有 17% 的序列呈现出受选择迹象，其中近四分之一位于编码区外，多集中在约 9 万个保守非编码序列中，群体基因组学证实它们受纯化选择约束 [20]。和动物一样，紧凑基因组的受约束占比高于人类 [9]。已测序的拟南芥基因组约 125 Mb，转座子至少占 10% [61]。狸藻 *Utricularia gibba* 的组装为 82 Mb（接近流式细胞术测得的 77.38 Mb），含约 28,500 个植物中常见的基因数，重复 DNA 只占 3%，其中反转录转座子约占 2.5% [62]。复杂植物无需庞大的基因间区。这一事实支持大型基因组中大部分额外 DNA 可有可无的说法，但剩余非编码序列有多少处于选择之下仍未解开 [1, 62]。

植物基因组大小的跨度远超基因数目的差异。Pellicer、Fay 和 Leitch 测得 *Paris japonica* 的 1C = 152.23 pg [78]；Fernández 等随后将 *Paris japonica* 定为 148.89 Gb/1C，并测出 *Tmesipteris oblanceolata* 达 160.45 Gb/1C [79]。图 16.6a 汇总了这一跨度：*Utricularia gibba* 为 82 Mb，*Arabidopsis thaliana* 为 125 Mb，*Homo sapiens* 为 3100 Mb，*Paris japonica* 为 148.89 Gb，*Tmesipteris oblanceolata* 为 160.45 Gb。其中 *Homo sapiens* 按 3100 Mb 作图，沿用负荷计算中 G = 3.1e9 的惯用单倍体大小；Nurk 等 2022 年报道 T2T-CHM13 组装为 3.055 Gb [121]。按图中数值算，Tmesipteris / Utricularia 的倍数为 1956.7。植物 DNA C 值数据库及相关汇编记录了这类比较测量 [76, 77]。关于演化动因，Bennetzen 和 Wang 综述了转座子对植物基因组结构、功能和进化的贡献 [125]，Wendel 等综述了植物基因组结构的进化 [126]，Hidalgo 等则询问基因组大小是否存在上限 [127]。大基因组无需对应大基因数。但这些极端样本只能说明基因组膨胀的幅度，测不出任何一个植物基因组的受选择比例。

### 16.6.2 玉米

B73 玉米基因组约 2.3 Gb，转座子占比接近 85% [63]。开放染色质（MNase 超敏区域）覆盖不到 1% 的基因组，却解释了多种性状中约 40% 的遗传方差，推算不到 3% 的基因组就解释了大部分表型变异 [21]。远端顺式调控元件能远距离发挥作用 [22]。在 13 个植物物种中，远端调控元件相当常见，大基因组中尤甚：大多数是被转座子增殖推离了靶基因，少数则由转座子直接产生 [23]。插入 tb1 调控区的 Hopscotch 转座子充当增强子，促成了玉米驯化 [24]。玉米基因组超过 85% 源自历史转座活动，不同元件家族各有存续策略 [50]，而稳定的未甲基化 DNA 可标出作物基因组中潜在表达的基因与顺式调控元件 [52]。普通小麦更庞大。其分配到染色体的已注释组装达 14.066 Gb，转座子占 84.7%，A、B、D 三个亚基因组中的比例相近 [64]。这样大小的基因组照样携带受选择的调控序列，但如此高的重复占比表明绝大部分 DNA 与基因序列无关。图 16.4 中，小麦和玉米位于高重复含量一侧，狸藻与拟南芥位于低重复含量一侧。

### 16.6.3 葡萄

2007 年 PN40024 的草图组装总计 487 Mb，重复或转座子序列平均占 41.4% [65]。后来的无缺口参考基因组长 494.87 Mb，其中 66.47% 被注释为重复序列，转座子占 63.90% [25]。比例陡升，主要因为新组装更好回收了着丝粒及其他富含重复的区域，与基因组生物学扩张无关。在葡萄品种及其野生祖先中，结构变异承受强烈的纯化选择，不过果色位点上独立发生的大倒位驱动了表型趋同进化 [53]。Tempranillo Blanco 中果色的体细胞丧失，则源自一次删除 313 个基因的灾难性重排 [54]。白葡萄展示了重复 DNA 能产生多大的表型影响：*VvmybA1* 中的一个反转录转座子插入与果皮失色相关 [26]，它与相邻 *VvMYBA2* 中的突变共同构成了白色品种的起源 [27]。这些都是个案。它们体现的是单个转座子的征用或破坏，推不出大多数重复序列有功能的结论。

## 16.7 用公开数据检验

### 16.7.1 数据

检验所需公开数据都很齐全。核心数据集包括多物种比对（人类用 Zoonomia 240 种哺乳动物 [16] 与 Kuderna 等 239 种灵长类比对 [60]；拟南芥用十字花科比对 [20]）、ENCODE 和植物染色质可及性图谱 [17, 23]、带重复注释的植物基因组组装 [25, 61, 62, 63, 64]、植物 C 值记录 [76, 77]、T2T-CHM13 序列与重复注释 [121, 122]，以及用于种内约束分析的群体变异数据。

### 16.7.2 工具

常用软件分为三类。保守性分析用 phastCons、GERP 和 phyloP [9, 89]，更替分析用基于插入缺失的中性模型 [10]，重复序列注释用 RepeatMasker [13, 122]。

### 16.7.3 分析

分析按四步推进。(1) 从多物种比对估算受约束比例，并考察其如何随物种分化程度变化 [10, 60]。(2) 核对生化注释与进化约束的重叠程度 [8, 16]。(3) 用校正后的 Graur 公式计算给定功能比例隐含的突变负荷，写明假定的有害突变率 [11, 58]。(4) 统计植物基因组时，组装大小与重复或转座子比例取自同一篇论文 [25, 62, 63, 64]。本章图表由五个脚本复现：[`scripts/ch16_junk_dna_figures.py`](../scripts/ch16_junk_dna_figures.py) 计算人类突变负荷（图 16.2）；[`scripts/fig16_3_functional_fraction_estimates.py`](../scripts/fig16_3_functional_fraction_estimates.py) 绘制已发表的人类估计（图 16.3）；[`scripts/fig16_4_plant_genome_repeat_content.py`](../scripts/fig16_4_plant_genome_repeat_content.py) 绘制五个植物的基因组大小与重复含量（图 16.4）；[`scripts/fig16_5_graur_load_bound.py`](../scripts/fig16_5_graur_load_bound.py) 绘制 Haldane–Muller 生育力界限和截断示意（图 16.5）；[`scripts/fig16_6_cvalue_genome_partition.py`](../scripts/fig16_6_cvalue_genome_partition.py) 绘制 C 值跨度、相互重叠的人类比例及 ENCODE 与约束对照（图 16.6）。

### 16.7.4 什么结果会推翻这一理论

多数序列若受选择，理论即被推翻。例如，删除大段非保守区域后出现一致适合度效应，或群体数据证实大部分非编码 DNA 都处于纯化选择之下，都会否定垃圾 DNA 假说。

## 16.8 近年新发现（2015–2026）

### 16.8.1 进化约束图与生化活性的对照

ENCODE 第三阶段依据开放染色质、组蛋白修饰和转录因子结合位点等标记，生成了近 100 万个人类和超过 300,000 个小鼠候选顺式调控元件注释，这些元件可能参与基因表达调控 [29]。进化侧的数据也在同步扩容。Zoonomia 项目新组装了 131 个真兽类哺乳动物基因组（除 9 种外此前均未经表征），并比对了涵盖超过 80% 哺乳动物科的 240 个物种 [34]。这 240 种哺乳动物的单碱基 phyloP 评分识别出人类基因组中 3.3% 显著受约束且大概率有功能；较之其他功能注释，这些位点对解释常见疾病遗传力的变异富集度更高 [35]。Kuderna 等随后构建了 239 个物种的灵长类比对：在同一 phyloP 阈值下，3.1% 的人类碱基在灵长类中名义受约束，在 240 种哺乳动物中则为 7.1%，同时筛出 111,318 个 DNase I 超敏位点和 267,410 个具灵长类特异约束的转录因子结合位点 [60]。这些灵长类特异元件富集了影响基因表达与复杂性状的人类变异 [60]。

其他基于选择的测算各有口径。Gulko 等按三种人类细胞类型的 ENCODE 指纹对位点聚类，结合多态性与分化估算适合度后果（fitCons）概率，测出自人类与黑猩猩分化以来有 4.2–7.5% 的人类核苷酸影响适合度，提示近期更替对功能含量的影响有限 [30]。转向人类群体内部，gnomAD 汇总 125,748 个外显子组和 15,708 个基因组，借 443,769 个高置信度预测功能丧失变异，按失活耐受性对蛋白编码基因分级 [32]。针对非编码 DNA，一张基于 11,257 个人类全基因组和 16,384 个七聚体的序列约束图与种间保守性出入颇大，将调控元件排入受约束最强的区域之列，对已知致病变异的富集度相对不受约束区达 52 倍（相对全基因组均值达 21 倍） [31]。基于 76,156 个 gnomAD 基因组的约束图（Gnocchi）测得，编码序列的平均约束强于非编码序列，受约束非编码区富集了已知调控元件和复杂性状疾病变异 [36]。ExtRaINSIGHT 在 71,702 个 gnomAD 基因组中度量罕见变异缺失（“超选择”），估出约 0.4–0.7% 的人类基因组处于超选择之下，折合每代约 0.26–0.51 个强有害突变 [33]。上述指标定义各异，对照生化注释时需逐一拆解；作为比对基准，GENCODE 仍在持续修订人类和小鼠的参考注释 [104, 105]。

### 16.8.2 长非编码 RNA 的功能比例

广泛转录制造出大量长非编码 RNA（lncRNA），加上增强子和启动子常起始双向转录，从庞大转录组中筛选有功能转录本相当棘手 [37]。注释工作同样陷入两难。它在质量与规模之间难以兼顾，长读长测序技术有望缓解这一瓶颈 [39]。Palazzo 和 Lee 反对仅因低水平转录本存在就假定其有功能，主张缺乏功能数据时一律以“垃圾 RNA”为零假设 [28]。GENCODE 的人类长非编码 RNA 目录，把这一注释边界问题具体落了地 [102, 103]。

观察图谱与功能扰动各有局限。Hon 等整合 1,829 个人类原代细胞和组织样本的 FANTOM5 CAGE 数据，绘制了 27,919 个人类 lncRNA 基因图谱，发现多数基因间 lncRNA 源自增强子，少有出自启动子，并结合表达、遗传和保守性数据圈出 19,175 个潜在有功能的人类 lncRNA [38]。在七个物种（人、恒河猴、小鼠、大鼠、兔、负鼠和鸡）的七个器官中，Sarropoulos 等检出每个物种约 15,000 至 35,000 个候选 lncRNA，其中大多数仅见于单一物种，且发育进程中谱系特异与器官特异转录本占比上升 [40]。落到实验敲低，结果要克制得多。在七个人类细胞系中对约 17,000 个 lncRNA 做 CRISPRi 筛选，仅约 500 个影响细胞生长，且效应往往限于单一细胞类型 [41]。在人类真皮成纤维细胞中，反义敲低 285 个 lncRNA 并联合 CAGE 分子表型分析，确认了 *ZNF213-AS1* 与 *lnc-KHDC3L-2* 的功能作用 [42]。斑马鱼活体敲除更泼冷水：用 CRISPR-Cas9 删除 25 个选定的 lncRNA 虽在部分突变体中改变了邻近基因转录，却没有一个是胚胎发育、存活或生育所必需的；在 *lnc-phox2bb* 位点，发育异常实际来自推定 DNA 调控元件的去除，与转录本本身无关 [43]。尽管 2021 年一篇综述汇总了 lncRNA 调控染色质功能、核体、细胞质 mRNA 稳定性与翻译及信号通路的机制 [44]，图谱统计、人类细胞系筛选与斑马鱼敲除检验的是不同层面，真正有功能的 lncRNA 占比仍需在更广环境中做转录本特异扰动来检验。

### 16.8.3 转座元件作为调控元件的来源

转座子（TE）是真核生物基因组的主要成分，其对基因组进化、功能和疾病的影响持续受到检验 [46]。Chuong、Elde 和 Feschotte 指出，TE 提供了大量受严格调控且具生化活性的非编码元件（如转录因子结合位点和非编码 RNA）；宿主与 TE 之间的冲突促使它们被征用进宿主基因调控网络，但解析具体表型效应依然困难 [45]。哺乳动物基因组约一半是 TE。即便转座停止，影响仍在：只要序列能招募宿主转录机器，就可能继续左右宿主转录，提供增强子和启动子、改变三维染色质结构，并催生非编码 RNA 和转录因子等新调控基因 [47]。

多物种实证研究记录了 TE 带来的调控新颖性与家族多样性。在采用 H3K27ac 和 H3K4me1 ChIP-seq 及 RNA-seq 分析的六个灵长类物种肝脏中，63% 的受检人类顺式调控元件在物种间活性相似；保守元件仅 16% 与 TE 重叠，新近进化的元件则富集于显著影响基因表达的年轻 TE（包括 LTRs 和 SVAs） [48]。同一研究针对 69 个 TE 亚家族做荧光素酶报告基因实验，95.6% 可作为转录激活子或抑制子发挥作用 [48]。TE 与宿主外显子融合也可能产生新的有功能脊椎动物基因：蝙蝠基因 *KARABINER* 即借此形成，并保留了部分 TE，使其蛋白能作为转录调控因子在全基因组范围内结合 [49]。在玉米中，超过 85% 的基因组源自历史转座活动，个别插入确与剧烈表型变化构成因果，而对完整 TE 的家族层面建模显示，不同家族采取了多样的存续策略，绝非均质一类 [50]。这些案例并不足以翻盘。它们都没有证明大多数 TE DNA 有功能；染色质标记与报告基因实验测出的只是生化活性，征用是否高频属于适应性进化，最终仍要测量 TE 衍生元件的个体适合度效应。

## 16.9 常见错误

1. 将生化活性直接等同于功能 [6, 8, 56]。
2. 误以为“垃圾”即全无用处。这一论断针对的是大多数非编码 DNA，绝非全部 [1, 55]。
3. 拿远缘物种间的保守性代表全部功能序列，忽略更替 [18, 60]。
4. 擅自把 Ward 和 Kellis 报道的约 5% 哺乳动物保守部分与至少 4% 谱系特异约束相加，引用该文并未给出的合并 9% [84]。
5. 拿 tb1 或葡萄果色位点这类大效应转座子插入，去论证大多数重复序列有功能 [24, 26]。
6. 在 2019 年更正为 15% 之后，仍引用 Graur 未经校正的 25% 上限 [11, 58]。
7. 把图 16.3 中口径不同的已发表百分数当成同一个量 [10, 16, 30, 33, 35, 60]。
8. 将图 16.6b 中相互重叠的横条相加，仿佛它们是人类基因组的互斥划分 [13, 119, 122]。
9. 缺乏选择效应或扰动检验时，见检测到的转录本就当作有功能的 lncRNA [28, 37, 110]。

## 16.10 未解决的问题

### 16.10.1 有多少功能 DNA 是谱系特异的、被保守性分析漏掉？

全哺乳动物范围的保守性会漏掉短命元件：人类基因组中只有 2.2% 在人和小鼠中都保持约束 [10]，更替进一步掩盖了谱系特异功能 [10, 18]。可各路证据并不一致。fitCons 评分提示近期更替对人类功能含量的影响有限 [30]；基于 11,257 个人类基因组的约束图与种间保守性出入极大 [31]；76,156 个基因组的约束图又报道受约束非编码区富集了已知调控元件 [36]；Kuderna 等则直接检出数千个在灵长类中受约束、在其他胎盘哺乳动物中不受约束的调控元件 [60]。要厘清谱系特异受选择 DNA 到底有多少，必须把种内约束图与多物种比对直接对齐。

### 16.10.2 应如何定义功能，才能比较生化数据与进化数据？

活性与约束各说各话。单数生化活性位点，难免把不受选择维持的区域算进来 [7]，学界因而主张结合生化、进化和遗传三类证据 [8]。Brunet 和 Doolittle 认为因果作用活性与选择效应功能回答的是不同问题 [56]；Kellis 等接受这一区分，同时为两类元件的生物医学用途辩护 [57]。ENCODE 第三阶段注释了近 100 万个人类候选顺式调控元件，推测其参与调控基因表达 [29]；广泛转录使得难以区分有功能的非编码转录本 [37]，Palazzo 和 Lee 因此主张缺乏功能数据时把未表征非编码 RNA 视为垃圾 [28]。两类数据集要想直接比较，缺的是一套把生化标记映射到选择效应的明确操作框架。

### 16.10.3 在玉米这类大型作物基因组中，非编码 DNA 有多大比例处于选择之下？

玉米中，开放染色质覆盖不到 1% 的基因组，却解释了约 40% 的性状遗传方差 [21]；转座子将多数植物远端调控元件推离靶基因，并催生了部分新元件 [23]。相比之下，B73 玉米基因组近 85% 是转座子 [63]，已组装普通小麦基因组有 84.7% 是转座子 [64]。大型作物基因组的动态不止于此。26 个玉米品系的泛基因组表现出很高的基因含量变异 [51]，单组织的未甲基化 DNA 则能标出作物基因组中潜在表达的基因与顺式调控元件 [52]。把这类调控图谱与群体约束数据配对，才能算清玉米或小麦非编码区里有多少处于选择之下。

### 16.10.4 在无性繁殖的葡萄中，新的转座子插入是否是克隆间变异的重要来源？

无缺口葡萄参考基因组为 494.87 Mb，重复序列占 66.47% [25]，*VvmybA1* 中的反转录转座子插入也与果皮失色直接相关 [26]。但转座子并非克隆变异的唯一来源。无性繁殖葡萄中的结构变异虽受强烈纯化选择，仍会以隐性杂合子形式积累 [53]；Tempranillo Blanco 果色的体细胞丧失，便源自一次删除 313 个基因的灾难性重排 [54]。新发转座子插入究竟贡献了多少克隆变异，须在克隆群体中将其与其他结构重排直接对账。

### 16.10.5 按基于选择的定义，基因组有多大比例有功能？

各家定义互不相同（图 16.3）。多物种比对方面，phastCons 判定人类保守部分约占 3–8% [9]，29 种哺乳动物测得至少 5.5% 受约束 [15]，考虑更替后为 8.2% [10]，240 种哺乳动物则测得至少 10.7% [16]。Ward 和 Kellis 测出约 5% 哺乳动物保守区及至少 4% 谱系特异约束区 [84]，Ponting 和 Hardison 估算稳态受选择比例为 10–15% [18]。收紧到单碱基或近缘尺度，比例随之下降：240 种哺乳动物单碱基 phyloP 检出 3.3% 显著受约束 [35]；239 种灵长类中 3.1% 的碱基名义受约束，灵长类 phastCons 元件覆盖 5.1% [60]。群体与混合方法同样分化：fitCons 估算自人类与黑猩猩分化以来 4.2–7.5% 的核苷酸影响适合度 [30]，ExtRaINSIGHT 将超选择区估在约 0.4–0.7% [33]，来自 76,156 个人类基因组的约束图也报道编码区平均约束强于非编码区 [36]。理论上限上，校正后的突变负荷定在 15% [11, 58]，但 Galeota-Sprung 等认为负荷上限取决于新突变的适合度效应 [59]。受选择比例的最终落点，尚需把全基因组约束图与更替模型打通求解。

### 16.10.6 多少长非编码 RNA 有功能？

编目规模与实验阳性率落差巨大。FANTOM5 编目了 27,919 个人类 lncRNA 基因 [38]，七物种调查则为每个物种编目约 15,000 至 35,000 个候选 lncRNA [40]，而注释至今面临质量与规模的权衡，寄望长读长测序改善 [39]。结合表达、遗传和保守性数据，可圈出 19,175 个潜在有功能的人类 lncRNA [38]。进入实验检验，数字骤降：七个人类细胞系中受检约 17,000 个 lncRNA，仅约 500 个影响生长且往往限于一种细胞类型 [41]；人类真皮成纤维细胞中对 285 个 lncRNA 做了敲低与分子表型分析 [42]；斑马鱼中删除的 25 个 lncRNA，无一为胚胎发育、存活或生育所必需 [43]。鉴于增强子和启动子常起始双向转录 [37]，Palazzo 和 Lee 坚持缺乏功能数据时将未表征非编码 RNA 视作垃圾 [28]。要得出真实功能占比，需在更多组织开展扰动实验，并把 RNA 效应与 DNA 元件效应剥离开。

### 16.10.7 对有活性但不保守的元件，应如何判定功能？

生化活性区的覆盖范围远大于保守序列 [8]。ENCODE 第三阶段注释了近 100 万个人类候选顺式调控元件 [29]，2020 年登记库包含 926,535 个人类元件，覆盖基因组的 7.9% [17]。转座子是这类非保守活性序列的大户：它能提供增强子、启动子、沉默子和边界元件 [14]，在宿主与 TE 的冲突中容易被征用 [45]，还能在哺乳动物中提供增强子和启动子或改变三维染色质结构 [47]。在六个灵长类物种肝脏中，新近进化的顺式调控元件富集于年轻转座子，取自 69 个亚家族的受检转座子有 95.6% 在荧光素酶报告基因实验中可发挥转录激活或抑制作用 [48]。体外有活性，不等于体内受选择。判别不保守活性元件何时承载选择效应功能，须把种内选择信号与对应细胞类型里的内源性遗传扰动配对检验。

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
