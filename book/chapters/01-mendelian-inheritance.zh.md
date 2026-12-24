# 第 1 章 孟德尔遗传及其例外

**地位：已验证。** 颗粒式遗传、1:1 分离以及不连锁位点的自由组合，是生物学中证据最充分的结论之一。目前已知的各种例外（连锁、分离偏离、亲本来源效应、副突变、细胞器遗传、多体分离、基因转换）改变的是比例，而不是“基因是离散单位”这一点。

本仓库相关条目：[mendelian-segregation](../../theories/mendelian-segregation/THEORY.md)、[chimera-tunica-corpus-meristem-layers](../../theories/chimera-tunica-corpus-meristem-layers/THEORY.md)。

## 1.1 内容与历史

### 1.1.1 理论的陈述

孟德尔用只在单个性状上不同的豌豆品种杂交并计数后代，从计数中得出两条规律：杂合子把两个等位基因各传给一半配子（分离律）；不同性状的等位基因彼此独立传递（自由组合律）。这两条规律的基础是颗粒式遗传：等位基因作为离散单位从亲代传给子代，在杂合子中不融合，并可在后代中完整重现。

### 1.1.2 历史与关键论文

孟德尔的论文于 1865 年在布尔诺学会宣读，1866 年刊出 [58, 59]。他先检验豌豆品种的稳定性：从种子商处得到 34 个品种并进行了两年试验；其中一个品种是混杂批次，其余品种都产生了相同且稳定的后代；从这些品种中选出 22 个用于杂交，并且它们保持原类型 [59]。实验只选用可按离散对立性状评分的性状，他把只表现为“或多或少”的性状排除在外 [59]。每项实验都做了正反交，两种亲本形式分别用作母本和父本 [59]。他在杂种世代记录显性，再让杂种自交并计数大量后代：种子形状实验中 253 株得到 7,324 粒种子，子叶颜色实验中 258 株得到 8,023 粒种子 [59]。隐性性状在下一代重新出现；表现显性性状的植株则分为稳定类型与分离类型 [59]。

这篇论文在 1900 年再次被提出。de Vries、Correns 和 Tschermak 各自发表了杂种比例，并把它与孟德尔的规则联系起来 [60, 61, 62]。Bateson 针对生物统计学派的批评为孟德尔的结果辩护，并刊出豌豆论文的英译 [63]。van Dijk、Weissing 和 Ellis 认为孟德尔对遗传的兴趣来自当地的植物改良传统 [1]；van Dijk 等认为他后来的山柳菊研究并不是重复豌豆比例的失败尝试 [2]。

染色体学说为这些规律提供了物质基础：减数分裂时同源染色体的分离方式与“因子”的分离方式一致 [3]。Morgan 在果蝇中发现一个随 X 染色体传递的因子 [4]，Sturtevant 用共同遗传的频率把六个性连锁因子排成一条直线，得到第一张遗传图谱 [5]。Morgan 随后论证，连锁因子并不随机分离，偶合是自由组合在染色体上的替代情形 [118]。因此连锁是自由组合律最早、也最大的例外，而且得到了解释，而非被忽视。

Haldane 把连锁位点之间的距离当作可加量，即使观察到的交换比例本身并不可加 [119]。对完全柔性的染色体，他把重组率推导为奇数次交换的概率之和，并表明这一比例随距离增大而趋近 1/2 [119]。若以摩根为单位的图距 d 等于平均交换次数，该和等于 (1 − exp(−2d))/2。当 d = 0.10 摩根时，该比例为 0.090635，已低于线性值 0.100000；当 d = 0.50 摩根时为 0.316060；当 d = 2.00 摩根时为 0.490842（图 1.6a）。Morgan 的线性规则 r = d 只在 d 较小时可用，并且一旦 d 超过 0.50 就会超过 1/2。Kosambi 后来提出一个允许交换干涉的作图函数 [120]。本章未能取得该 1943 年论文的正文，因此不绘制 Kosambi 曲线。

Johannsen 把可遗传的构成与观察到的性状分开。他把基因型定义为配子或合子中全部基因的总和，把表型定义为可通过观察或测量区分的任何类型 [74]。

### 1.1.3 孟德尔–Fisher 争论

Weldon 在 1902 年提出生物统计学批评。他检查了包括 Telephone 在内的商品豌豆品种，报告子叶颜色从绿色到橙黄色连续变化，常见花斑种子，以及绿色与黄色的混合。他写道，把黄色和绿色当作互斥的对立性状，或把孟德尔的显性与分离当作 Telephone 的历史，是“显然荒谬的” [64]。Bateson 1902 年的辩护回应了这一批评，并重印了孟德尔的论文 [63]。

Fisher 在 1936 年重新分析孟德尔的数据，认为它们与期望比例吻合得过好 [6]。这一指控被反复检验。Edwards 追问这些结果是否真的过于接近期望 [65]。Fairbanks 和 Rytting 综述了五项争论，其中包括计数的拟合，并得出结论认为孟德尔没有伪造数据 [66]。Franklin、Edwards、Fairbanks、Hartl 和 Seidenfeld 把相互竞争的解读汇成一卷 [67]。Hartl 和 Fairbanks 检视了“造假”的说法 [7]；Pires 和 Branco 假设实验中存在无意识偏差，给出一个既拟合数据又不与 Fisher 分析矛盾的概率模型 [8]；Weeden 发现数据存在偏向期望比例的偏差，但无法判断它来自对模糊植株的错分还是有意造假 [9]；Ellis 等重新考察了当时的品种和计数，认为分离比例并没有明显偏离期望 [10]；Radick 则主张把关于造假的争论转向对孟德尔遗产的更广泛审视 [11]。Novitski 认为，Fisher 可能给那些把显性 F2 植株判为纯合或杂合的实验指定了错误的期望比例，而孟德尔本人的期望可能比 Fisher 的更接近事实 [117]。

Abbott 和 Fairbanks 译本中的七组单因子 F2 计数，是对 3:1 预测的直接检验（图 1.5）[59]。种子形状得到 5474 粒圆粒和 1850 粒皱粒，n = 7324，显性比例 0.7474，相对 3:1 的卡方为 0.2629。子叶颜色得到 6022 粒黄色和 2001 粒绿色，n = 8023，比例 0.7506，卡方 0.0150。种皮颜色得到 705 和 224，n = 929，比例 0.7589，卡方 0.3907。豆荚形状得到 882 和 299，n = 1181，比例 0.7468，卡方 0.0635。未熟荚色得到 428 和 152，n = 580，比例 0.7379，卡方 0.4506。花序位置得到 651 和 207，n = 858，比例 0.7587，卡方 0.3497。茎长得到 787 和 277，n = 1064，比例 0.7397，卡方 0.6065。七组合计为显性 14949、隐性 5010，n = 19959，比例 2.9838，七个卡方之和为 2.1389。每一性状的卡方都远低于自由度为 1 时惯用的 5% 界值。这种接近正是 Fisher 视为过好的观察。它本身并不证明计数是编造的。上述论文都没有质疑定律本身。造假并未被确立为事实。相互竞争的解读仍然并存：计数异常接近期望、对这种接近的植物学与统计学解释，以及对实验记录的辩护。

### 1.1.4 从离散因子到连续变异

生物统计学派把连续变异当作遗传的主要问题。十年之内出现了同一变异的孟德尔式说明。East 报告了玉米系谱栽培：两个独立的黄色胚乳因子给出黄色对白色 15:1 的比例，黄色籽粒之间还有渐变色泽；他认为若干累加的孟德尔单位可以产生表面上连续的变异 [69]。East 把 Nilsson-Ehle 的燕麦和小麦结果作为平行证据：在一个小麦杂交中，F2 红粒对白粒为 63:1，East 把它解释为三个不可区分、彼此独立的红色因子 [69]。East 后来测量了两个 *Nicotiana longiflora* 品种杂交的花冠长度，亲本均值为 93.30 mm 和 40.54 mm，F1 均值为 63.53 mm，并用多个孟德尔因子解释大小遗传 [70]。

Fisher 1918 年的论文刊于《爱丁堡皇家学会会报》1919 年卷，把一个测量值的方差分解为组成原因 [68]。对单个孟德尔因子，他把贡献拆成加性部分和剩余的显性部分。他用 epistacy 一词表示因子之间的非加性互作，并把环境当作方差的其余原因。他用同胞相关超出亲子相关的部分来分开显性与环境 [68]。Wright 在孟德尔遗传和交配制度下推导亲子之间的生物统计关系 [71]，并由预期纯合度的增加定义近交系数 [72]。Haldane 1924 年关于孟德尔群体中选择的论述，此处依据 1990 年重印本引用；该重印本重印了 *Transactions of the Cambridge Philosophical Society* 上的论文 [73]。重印本摘要指出，当两性融合不影响所选性状时选择最有效，而对稀有常染色体隐性性状选择很无效 [73]。图 1.4 说明同一座桥梁：许多加性位点把离散的 F2 分布变成接近连续的分布，Fisher 的分解则分开加性方差、显性方差和环境方差。

## 1.2 理论预测

### 1.2.1 单性状杂交比例：基因型 1:2:1，表型 3:1

F1 杂合子 Aa 自交得到 1 AA : 2 Aa : 1 aa，A 为显性时表型为 3:1。

### 1.2.2 测交：1:1

测交 Aa x aa 得到 1:1。

### 1.2.3 自由组合：9:3:3:1 与 1:1:1:1

两个不连锁位点在 F2 中为 9:3:3:1，测交为 1:1:1:1。

### 1.2.4 连锁使比例随距离偏离自由组合

连锁位点按距离偏离上述比例，且正反交偏离相同。一旦位点远到足以发生双交换，重组率本身就不再等于图距 [5, 119]。按 Haldane 的柔性染色体关系，重组率 0.090635 对应 0.10 摩根，重组率 0.316060 对应 0.50 摩根（图 1.6a）。因此，把原始重组率直接相加来构建图谱，会低估较长的区间。

### 1.2.5 基因作为可对应到 DNA 的离散单位

基因是可分离的离散单位；孟德尔记录的性状差异应能对应到具体的 DNA 变化。

### 1.2.6 从孟德尔比例到连续性状

若许多位点各自加上一个小剂量，离散的 F2 类别就会变多。在效应相等的加性 F2 模型中，每个位点以 1/4、1/2、1/4 的概率贡献剂量 0、1 或 2。n 个独立位点之和的均值为 n，方差为 n/2。当 n = 20 时，离散分布接近具有相同均值和方差的高斯分布（图 1.4）。该图是数学说明，不是数据。均值 = n 和方差 = n/2 是这种 F2 编码的性质。它们不是经验遗传力。Fisher 的分解把表型方差分成遗传部分和环境部分，并把遗传方差分成加性部分和显性部分 [68]。East 的多因子杂交是同一座桥梁的实验对应 [69, 70]。

### 1.2.7 上位、外显率与表现度

当因子相互作用，或某一基因型并不总是产生通常表型时，孟德尔比例也会改变。Bateson、Saunders 和 Punnett 报告，香豌豆的有色花在两个不同等位基因对的因子同时存在时出现，两个白花亲本可以产生紫色后代 [75]。Bateson 后来把显性限制在同一等位基因对内部的关系，并引入上位（epistatic）和下位（hypostatic）两词，指掩盖其他因子效应的因子 [76]。不完全外显改变表型比例，并不使基因融合。Timoféeff-Ressovsky 发现，*Drosophila funebris* 的隐性翅脉性状 radius incompletus 并非在每一只纯合蝇中都表现出来，而且不同纯合品系的表现程度不同 [77]。Gardner 和 Ratty 发现，*Drosophila melanogaster* 的瘤状头取决于一个伴性母体效应基因和一个第三染色体上的半显性基因；在 22°C 下，近交品系可见性状的外显率约为 76%，表现度从轻微不规则到巨大的头部增生不等 [78]。

## 1.3 支持证据

### 1.3.1 孟德尔所研究性状背后基因的分子克隆

最有力的现代证据来自分子层面：孟德尔本人研究的性状基因已被克隆。皱粒等位基因 r 在淀粉分支酶 I 基因中带有类转座子插入 [12]。茎长基因 Le 编码赤霉素 3β-羟化酶，矮秆等位基因只有一个氨基酸变化 [13, 14]。子叶颜色基因 I 编码叶绿素降解所需的 stay-green 蛋白 [15, 16]。白花基因 A 编码花青素途径的转录因子 [17]。Ellis 等在 150 周年时总结了孟德尔基因的研究现状 [18]。Sussmilch 等讨论了其余三个性状的候选基因 [19]。Shirasawa 等在豆荚形状、豆荚颜色和花序位置的基因仍未鉴定时，确定了一个控制豆荚颜色的基因组区域 [82]。

随后的豌豆基因组组装把这些位点放到染色体上。Kreplak 等报告了豌豆第一份带注释的染色体级参考基因组 [79]。Yang 等改进了参考基因组，构建了 116 份材料的泛基因组，并用 QTL 分析重新发现了 *Le/le* 和 *R/r* [80]。Liu 等组装了‘浙豌 1 号’，重测序 314 份材料，报告了茎长、花色、子叶颜色和种子形状的因果单倍型，以及控制荚形和种脐颜色的基因 [81]。Kreplak 等后来发布了更连续的 Caméor 组装 [83]。Feng 等解释了最后三个孟德尔性状 [20]。黄色豆荚 *gp* 与叶绿素合酶基因 *ChlG* 旁约 100 kb 的缺失共分离；*ChlG* 编码序列本身完整，而一个 *ChlG* TILLING 无效等位基因不能互补 *gp*。该互补杂交得到的 16 株 F1 中有 10 株为黄荚，且全部黄荚 F1 都携带该 *ChlG* 无效等位基因 [20]。成熟荚形可由两个位点中的任一个决定。*PsCLE41* 的 *p* 等位基因带有提前终止密码子，*v* 等位基因是一个上游带 Ogre 插入的 MYB 基因；二者都破坏次生壁加厚，形成无羊皮纸层的豆荚 [20]。带化 *fa* 与一个 CIK 类共受体激酶基因外显子中 5 bp 的缺失以及一个修饰位点相关 [20]。该文扩展数据图 1 把七个性状放到七条染色体上：成熟荚形在第 1 染色体（*P*）和第 5 染色体（*V*），子叶颜色在第 2 染色体，种子形状和未熟荚色在第 3 染色体，花序位置在第 4 染色体，茎长在第 5 染色体，种皮和花色在第 6 染色体 [20]。全部七个性状现在都对应到已鉴定的基因或与基因相连的结构变化 [12, 13, 14, 15, 16, 17, 20]。此处不报告豌豆收集材料中的等位基因频率。

### 1.3.2 作物中的单位点遗传，以葡萄果色为例

作物育种每天都在用同样的逻辑。葡萄果皮颜色在杂交中表现为单个位点：Kobayashi 等发现 VvmybA1 中的反转录转座子插入与白色果皮相关 [21]，Walker 等表明白色葡萄来自两个相邻、相似的 MYB 调控基因的突变 [22]。鲜食葡萄无核性的主要来源与 MADS-box 基因 VviAGL11 的一个错义突变相关 [23]。

## 1.4 反面证据与例外

没有任何结果推翻颗粒式遗传，但有几类结果说明这些比例并非普遍成立。

### 1.4.1 连锁

同一条染色体上的位点共同分离 [4, 5, 118]。自由组合只是远距离或不连锁位点的特例。这种偏离是定量的：重组率随图距上升并在接近 1/2 时饱和，因此同一染色体上的两个位点可以看起来不连锁，尽管它们并不按孟德尔意义上的自由组合分离 [119]（图 1.6a）。

### 1.4.2 分离偏离与减数分裂驱动

Sandler 和 Novitski 提出“减数分裂驱动”：杂合子产生两类配子的比例不等，从而改变群体中的基因频率 [24]。驱动因子是自私地提高自身传递率的遗传变异，往往以基因组其余部分为代价 [25]。四个经典系统表明这种偏离是遗传的、局部的。在 *Drosophila melanogaster* 中，分离偏离因子（*SD*）从杂合雄性中被回收的频率远高于其同源染色体，从杂合雌性中则不然，且该效应依赖 *SD* 区域的配对；直接原因是携带敏感同源染色体的精子不能正常形成或行使功能 [121]。在小鼠中，杂合雄性把 *t* 单倍型传给一半以上的后代，最高可达 99%，而纯合雄性不育；偏离依赖多个畸变基因作用于一个应答基因，四个倒位使该单倍型保持完整 [122]。在玉米中，Rhoades 发现异常 10 号染色体在大孢子发生中被优先回收：一组回交得到 72.3% 的种子携带异常染色体的连锁标记，相反连锁相得到 69.5%，他据此认为超过 70% 的胚珠接受异常染色体 [123]。在 *Neurospora* 中，Spore killer 等位基因杀死不含它的四个减数分裂产物，因此杂合四分体含四个可育孢子和四个不育孢子，而不连锁标记仍正常分离 [124]。水稻 S5 位点由三个紧密连锁基因组成的“杀手-保护者”系统，同时造成籼粳杂种不育和分离偏离 [26]。作图研究需要专门的偏离统计；Coulton 等用模拟基因型比较了各种检验和多重检验校正 [27]。

在一些作图群体中，偏离很常见。Hall 和 Willis 在 539 株 *Mimulus guttatus* F2 中对 154 个标记基因分型，发现近一半标记（48%）出现显著的传递比率扭曲 [91]。Seymour 等筛查了 492 个通过质量控制的 *Arabidopsis thaliana* F2 群体：经错误发现率校正后，62 个群体（12.6%）出现传递比率扭曲；用较不保守的阈值时，122 个群体（24.8%）被判为偏离 [92]。这些是作图群体中的比例。它们不是对全部有性真核生物的普查。

### 1.4.3 亲本来源效应

在玉米胚乳中，R-mottled 表型只在 R 等位基因经花粉亲本传递时出现；Kermicle 表明这取决于有性传递的方式，而不只是剂量 [28]。在小鼠中，McGrath 和 Solter 构建了具有两个母源原核或两个父源原核的二倍体卵；这两类都不能完成胚胎发生，而各含一个父源和一个母源原核的卵可以 [125]。因此两个亲本基因组并不能互换，尽管各自仍按孟德尔方式分离。

![图 1.7](../figures/ch01/fig01_7_imprinting_paramutation_epigenetic_exceptions.png)

**图 1.7. 非孟德尔式的表观遗传例外：基因组印记与副突变。** (a) 亲本来源的基因组印记。正反交得到基因型同为 Aa 的子代，但表达取决于 A 由哪个亲本传递。A 来自母本时（杂交 1）保持活性，表达完整；A 来自父本时（杂交 2）带有抑制性甲基化标记，表达被沉默或呈斑驳状。在玉米胚乳中，R-mottled 表型只在 R 经花粉亲本传递时出现 [28]。(b) 副突变。在 F1 杂合子中，被沉默的致副突变等位基因 B′ 通过小 RNA 和染色质标记，以反式方式把有活性的可副突变等位基因 B-I 转变为沉默状态 B′*。转变后的 B′* 在传递给下一代时仍保持沉默，并能转变新的 B-I 等位基因，因此一个等位基因可以可遗传地改变其同源等位基因的表达状态 [29, 30, 126]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [28, 29, 30, 126]。

### 1.4.4 副突变

Brink 描述了玉米 R 位点上一种定向且可能可逆的变化 [29]。Coe 描述了玉米 B 位点上一种有规律的转换型变化，其中一个等位基因改变其同源等位基因的可遗传状态 [126]。现在认为副突变是一个等位基因把表达状态表观地传给另一个等位基因，并可遗传多代，在玉米和小鼠中 RNA 起介导作用 [30]。被改变的等位基因的 DNA 序列不必改变。

### 1.4.5 细胞器遗传

Correns 报告了 *Mirabilis jalapa* 浅绿和花叶品系的遗传，并简要涉及 *Urtica pilulifera* 和 *Lunaria annua*，指出五个叶绿素性状分属四种遗传类型 [87]。Baur 对花叶天竺葵的研究表明质体携带遗传因子、随机分配，并且在该物种中经卵和精子双亲传递 [88]；Hagemann 认为质体遗传理论的功劳应只归于 Baur [31]。因此细胞器遗传并不总是母系的。Birky 综述了线粒体和叶绿体基因，结论是单亲遗传很普遍，被阻断的亲本因物种而异，并且不存在单一机制 [127]。母系传递是植物和动物中常见的模式，但父系质体传递（如 *Pelargonium*）和双亲传递都是有记录的例外 [88, 127]。Rhoades 报告了玉米雄性不育的细胞质遗传 [89]，后来得出结论：卵细胞质起主要作用，部分不育植株的花粉不传递不育，并且与所检测的核标记没有连锁 [90]。

### 1.4.6 多体分离

同源多倍体的配子带两个等位基因，配子系列不同于二倍体期望 [32]；双减数又带来进一步偏离，平衡检验必须把它纳入模型 [33]。Blakeslee、Belling 和 Farnham 报告了四倍体 *Datura* 在八千多株后代中的比例：自交的双显性杂合子给出 35 紫 : 1 白，双显性回交给出 5:1，自交的单显性杂合子给出 3:1，单显性回交给出 1:1 [128]。这些比例对应的隐性份额为 2.78%、16.67%、25.00% 和 50.00%（图 1.6b）。后来一项四倍体 *Datura* 研究计数了约 37,400 株，发现紫花-白花比例符合四条同源染色体的随机分配 [129]。因此二倍体的 3:1 并不是四倍体的期望。

### 1.4.7 基因转换

Holliday 描述了真菌中的基因转换：杂合位点通常给出四分体 2:2 比例，但也出现一个等位基因出现三次、另一个出现一次的异常四分体 [84]。Meselson 和 Radding 提出重组可由单链转移起始，随后可能变成双链交换 [85]。Yang 等测序了 40 株拟南芥 F2 及其亲本，报告小的基因转换片段占全部重组事件的 90% 以上（很可能接近 99%）[86]。基因转换可以使一次减数分裂在某一位点上不是 1:1。颗粒式基因仍然成立。

转换在碱基之间并不总是无偏的。Duret 和 Galtier 综述了哺乳动物中基因转换偏向 GC 的证据：AT/GC 杂合子传递的 GC 配子多于 AT 配子，因此 GC 等位基因在高重组区域获得传递优势 [130]。这种偏向改变等位基因频率和局部 GC 含量。它并不把两个等位基因融合成中间序列。第 23 章把 GC 偏向基因转换作为作用于基因组组成的力量来讨论。

## 1.5 地位与理由

### 1.5.1 地位标签及其理由

**已验证。** “孟德尔记录的性状是单个、可分离的单位”这一预测，已在 DNA 层面对他全部七个豌豆性状得到验证 [18, 20]，分离比例在有性真核生物中普遍重现。各种例外本身也是孟德尔式的：它们都由可识别的基因、染色体或细胞器引起。没有得到验证的是更强的说法，即每个位点在每个杂交中都 1:1 分离；驱动和杀手系统说明并非如此 [24, 26]。

### 1.5.2 什么结果会改变判断

“已验证”标签建立在两个不同的论断之上：遗传是颗粒式的，且 1:1 分离是二倍体有性杂交中的默认基线。只有当等位基因在没有可识别的遗传或表观遗传机制的情况下，常规性地跨代融合为不可逆的中间状态时，颗粒式遗传才会被推翻。如果跨有性真核生物的全基因组调查显示，减数分裂驱动、杀手-保护者位点或其他传递扭曲因子在典型杂交中使很大比例的位点发生分离偏离，而非仅作为局部例外存在，那么“1:1 分离是普遍默认规则”这一更宽泛的论断将转向“部分验证” [24, 25, 26]。传递比率扭曲（TRD）在遗传作图群体中很常见，除自私驱动外的许多过程也能产生这种现象 [42]。在一个 539 株的 *Mimulus* F2 中，48% 的标记发生偏离 [91]。在 492 个 *Arabidopsis* F2 群体中，经错误发现率校正后 12.6% 出现偏离，用较不保守的阈值时为 24.8% [92]。这些比例描述的是作图群体。跨有性真核生物的偏离普查仍然缺失。同样，如果有证据表明非 DNA 遗传在没有基于序列或 RNA 介导的机制（如副突变）的情况下常规性地打破等位基因分离，那么颗粒式模型将被迫修正 [29, 30]。

## 1.6 植物、作物与葡萄

### 1.6.1 葡萄性别

野生葡萄雌雄异株，栽培葡萄为两性花。Massonnet 等解析了 20 个性别决定区（SDR）单倍型，找到 VviINP1 中的候选雄性不育突变和与 VviYABBY3 相关的可能雌性不育功能，并提出驯化中雄性与雌性单倍型之间的一次罕见重组导致了雌雄异株的丧失（图 1.1）[34]。Badouin 等组装了野生和栽培葡萄的 X、Y 和修饰型 Y（Yh）单倍型，并提出雄性和雌性不育的候选基因 [35]；Zou 等发现 SDR 边界在整个葡萄属中保守，两性单倍型至少来自两次独立的重组 [36]。因此在杂交中，性别是一个两等位基因的孟德尔系统，只是“等位基因”是一小段连锁区域的单倍型。

### 1.6.2 果色与无核性

这两个性状都是单位点或主效位点性状 [21, 22, 23]，在育种中作为孟德尔标记使用。在葡萄中，性别决定区和果色位点属于野生葡萄与栽培葡萄之间分化的离群区域，其中独立产生的大型复杂倒位驱动了趋同表型演化 [57]。

### 1.6.3 克隆繁殖的多年生作物

一个葡萄品种就是一株实生苗经扦插繁殖而来，所以孟德尔比例只能在杂交和自交后代中看到，在葡萄园里看不到。分离检验必须用实生后代家系；同一品种不同克隆之间的体细胞变异不是分离产物。

### 1.6.4 嵌合体

茎尖是一个分层的分生组织（meristem），外层是**原套（tunica）**（表层的一个或多个细胞层），内层是**原体（corpus）**（下方的细胞团）。当某个体细胞突变在其中一层固定下来，植株就可以作为**周缘嵌合体（periclinal chimera）**持续存在，不同的细胞层各自维持独立的基因型 [37]。在曼陀罗属（*Datura*）中，Satina、Blakeslee 和 Avery 利用周缘嵌合体中的诱导多倍体，表明茎尖有三个细胞层（germ layers）[37]。在葡萄属（*Vitis*）中，茎尖分生组织分为两层：**L1** 是外层，**L2** 是内层 [38]。L2 产生配子。因为扦插无性繁殖会把两层同时带入新梢，周缘嵌合体可以在克隆世代间保持稳定 [38]。从整片葡萄叶提取的 DNA 混合了 L1 和 L2 的细胞。在莫尼耶皮诺（Pinot Meunier）中，叶片 DNA 在 VVS2 简单重复序列（SSR）位点上显示出三个等位基因 [38]。通过**体细胞胚胎发生（somatic embryogenesis）**（不经有性杂交，由体细胞再生植株）将两层分离后，再生植株具有各不相同的 DNA 图谱，也不同于亲本，并出现新的表型 [38]。这些遗传差异反映的是单个克隆品种内部的不同体细胞层，而不是孟德尔分离。分层结构也影响哪些变异可以遗传或被清除：局限于 L1 的突变对 L2 不可见，因而不会进入配子，而分生组织中细胞谱系之间的竞争可能清除某一层（见 11.4 节和 11.7 节）。

## 1.7 用公开数据检验

### 1.7.1 数据

使用 SRA 或 ENA 中任何带测序数据的 F1、F2 或自交作图家系，例如用于构建连锁图的葡萄双亲家系；亲本也必须测序。

### 1.7.2 工具

比对与联合变异检测（例如 BWA-MEM2 加 GATK 或 bcftools），然后统计每个标记的基因型数。

### 1.7.3 分析

对每个在一个亲本中杂合的标记，用卡方或精确检验比较观测比例与 1:1（F2 中为 1:2:1），做多重检验校正，并沿每条染色体作图。去除低深度位点后仍然存在的偏离区段，提示驱动、配子选择或结构变异。脚本 [`scripts/ch01_mendel_figures.py`](../scripts/ch01_mendel_figures.py) 展示检验功效如何随家系大小变化（图 1.3）：55:45 的偏离在 100 株的家系中多数检测不到，在 800 株的家系中多数能检测到。

### 1.7.4 什么结果会推翻理论

某个位点的等位基因在每代都融合或改变状态，却找不到任何遗传或表观遗传原因。

### 1.7.5 检验嵌合体假说

要检验克隆品种中多余的等位基因是否反映周缘嵌合体而非孟德尔分离，一种方法是通过体细胞胚胎发生分离分生组织各层，并将分层再生植株的基因型与亲本品种进行比较 [38]。对 L1 和 L2 进行全基因组普查，也可以检查克隆特有突变是否仅限于单一细胞层（见 11.7 节）。如果疑似嵌合品种的分层再生植株在遗传上与亲本完全相同，或者在对两层采用相同方法进行的 L1 和 L2 普查中，克隆特有突变并不局限于某一层，那么周缘嵌合体模型对该品种不成立。

## 1.8 近年新发现（2015–2026）

1957 年减数分裂驱动的命名 [24]、Burt 2003 年的构想 [39] 以及 2012 年水稻 S5 的论文 [26] 均早于 2015 年。本章引用的 2015–2026 年论文包括 [25]、[27]、[40] 至 [57] 和 [59]，以及 [79] 至 [116] 中的 2015–2026 年研究。该编号区间里的其余文献，是用于历史和例外的更早来源。

### 1.8.1 减数分裂驱动与传递比率扭曲的全基因组图谱

在 2015 年之前，减数分裂驱动于 1957 年被命名 [24]，而 2012 年三基因组成的水稻 S5 位点表明连锁元件可以将分离偏离与杂种不育耦合起来 [26]。在 2015–2026 年间，Lindholm 等综述了驱动因子的扩散及其限制，指出只要二倍体产生单倍体阶段就可能出现驱动，并可能影响配子发生、育性、个体行为、交配系统、群体存续和生殖隔离 [25]。

Fishman 和 McIntosh 综述了植物和动物中传递比率扭曲的检测方法与成因，指出它在作图群体中很常见，可能源于非自私过程或杂合亲本与基因分型后代之间任何环节的选择 [42]。Coulton 等用模拟基因型数据评估了偏离检验方法 [27]；基因型检测、测序深度和亲本鉴定仍需核查。对两株 *Arabidopsis lyrata* x *A. halleri* F1 杂种进行混合花粉与体细胞测序，在两份花粉样本中均发现三个偏离位点，并估算出大约每 244,000 年出现一个新的高频扭曲因子，这一估计仅来自一对物种的两株 F1 杂种 [43]。在水稻中，一个野生与栽培种杂种不育 QTL 编码一套毒素-解毒因子（toxin-antidote）系统 [45]，Sc 拷贝数变异在 *japonica*–*indica* 杂种中造成分离偏离 [46]，而两个 RHS12 基因作为天然基因驱动使雄配子传递发生偏离 [47]。雌性减数分裂的不对称性有利于自私着丝粒，在杂种小鼠中它们通过一条特定通路从纺锤体微管上脱离 [48]；着丝粒驱动及其对着丝粒蛋白演化的可能影响见综述 [49]。

### 1.8.2 工程基因驱动：人为设计的非孟德尔遗传

非孟德尔传递如今也成为一种人为设计的工具。Burt 提出改造位点特异性自私基因，以使遗传发生偏离并在自然群体中扩散特定性状或遗传负荷 [39]。Hammond 等利用 CRISPR-Cas9 在 *Anopheles gambiae* 中构建了靶向雌性繁殖的基因驱动，在三个靶位点实现了 91.4% 至 99.6% 的传递率，表明工程元件可以被设计用来打破 1:1 孟德尔遗传 [40]。

与天然驱动因子一样，这类构建体即使存在适合度代价也能扩散 [25, 39, 50]，但在野生群体中取得成功面临两重限制。第一，在笼养的 *Anopheles gambiae* 中，一种针对雌性育性的驱动得以扩散，但在 25 代内，靶位点上抗切割的功能性突变以符合正选择的速率扩散开来 [50]。在 *Drosophila melanogaster* 中，抗性等位基因在生殖系以及受精后经母源沉积的 Cas9 作用下高频形成 [52]。相反，在笼养 *Anopheles gambiae* 中靶向 *doublesex* 的驱动在 7 至 11 代内携带率达到 100% 并导致群体崩溃，在那些实验中并未选择出抗性等位基因 [51]。第二，自我扩散型驱动引发了生态与生物安全方面的担忧。Esvelt 等阐述了 RNA 导向基因驱动的能力、限制和预防策略，并呼吁就生态效应和跨境扩散进行公开讨论 [93]。Oye 等主张在基因驱动用于野外之前填补监管空白，并建议分子封闭、受控田间试验和逐案评估 [94]。Akbari 等建议实验室基因驱动工作同时采用分子、生态、生殖和屏障封闭 [95]。一项建模研究得出结论，即使是已报道中效率最低的驱动也可能具有高度入侵性，少量释放即可入侵本地及相连群体 [53]。

在本章核实过的论文中，没有记录到工程化自我扩散基因驱动的田间释放。最接近的证据来自封闭实验和另一类释放。Hammond 等在年龄结构的 *Anopheles gambiae* 大型室内笼中测试了 *doublesex* 驱动；驱动得以扩散，在一年内抑制了群体，并且在那些笼中没有选择出抗性 [96]。Lanzaro 等讨论了带基因驱动的转基因蚊田间试验的选址，并把实体岛屿视为最佳候选；他们没有报告释放 [97]。Yao 等报告了 2019 年在布基纳法索对遗传修饰不育雄性 *Anopheles coluzzii* 的标记-释放-重捕；那次释放是不育雄蚊试验，不是基因驱动 [98]。

### 1.8.3 泛基因组中的有无变异与“单一参考”的位点观

经典孟德尔记法将位点建模为带有替代等位基因的固定染色体位置。Liao 等利用 47 个分相二倍体组装构建了人类泛基因组参考；相对于 GRCh38，它增加了 1.19 亿个碱基对的常染色质多态序列（其中约 9,000 万来自结构变异）和 1,115 个基因重复 [41]。与基于 GRCh38 的流程相比，用该泛基因组分析短读长数据使小变异发现错误减少了 34%，并使每个单倍型检出的结构变异增加了 104% [41]。

这一转变可能影响分离计数。结构变异本身就是孟德尔部分性状的分子基础：皱粒涉及类转座子插入 [12]，黄色豆荚涉及叶绿素合酶基因上游约 100 kb 的缺失 [20]。作为一项此处未检验的推断，在单一线性参考基因组下，结构等位基因可能表现为缺失基因型、无效等位基因或虚假的分离偏离，而在泛基因组下则可能被记录为替代单倍型。植物组装体显示出类似的变异：大豆基于图的泛基因组揭示了将短读长比对到单一参考基因组无法检出的变异 [54]，水稻泛基因组揭示了仅凭 SNP 和单一参考无法检出的表型相关变异 [55]；26 个玉米基因组显示总基因集存在高度变异 [56]；在霞多丽（Chardonnay）葡萄中，七分之一的基因是半合子，而结构变异在克隆谱系中作为隐性杂合子不断积累 [57]。

有无变异可以放到遗传图谱上。Shen 等在 209 株高粱 F2 中把 325 个 PAV 标记与 49 个 SSR 标记作图；112 个标记（104 个 PAV 和 8 个 SSR）在 P < 0.05 时偏离期望的孟德尔比例 [99]。Fu 等在 91 个玉米互交 B73 × Mo17 重组自交系上定位了插入缺失多态标记，其中包括有无型 PCR 多态，并发现该 IBM 群体中约 32% 的骨架标记出现显著分离偏离 [100]。这些研究表明 PAV 标记可以分离并被作图。它们并不确立每一个 PAV 都普遍符合 3:1 或 1:1。

## 1.9 常见错误

- 把 3:1 的表型比例当作单基因的证据：在小家系中，两个连锁基因或一个显性抑制基因也能给出同样的比例。
- 在检查基因型检测、深度和亲本鉴定之前，就把作图家系中的偏离解读为生物学现象。
- 把同一品种克隆之间的差异叫作“分离”。
- 把混合叶片 DNA 中某个 SSR 位点上的三个等位基因当作三个分生组织层或孟德尔分离的证据：葡萄中三等位基因的叶片图谱可能来自携带不同等位基因的两个独立细胞层（L1 和 L2），因此层数应直接测定，而不应根据混合叶片组织来假定 [38]。
- 在未核查是否可能反映未被代表的变异之前，就把单一参考短读长数据中的缺失基因型或表观偏离解读为非孟德尔生物学现象 [54, 55]。
- 在未考虑适合度代价、其他限制因素或抗性等位基因的情况下，假定天然或工程驱动因子会扩散并达到固定 [25, 39, 50]。
- 在不报告计数、卡方和相互竞争的统计学解读的情况下，把孟德尔的 3:1 计数当作可疑的完美拟合 [6, 10, 117]（图 1.5）。
- 把原始重组率直接相加，当作图距 [119]（图 1.6a）。
- 期望四倍体双显性杂合子给出二倍体的 3:1 比例 [128, 129]（图 1.6b）。
- 假定每一种细胞器基因组都只由母本传递 [88, 127]。
- 把 3:1 或 2:2 比例当作转换、驱动或印记不存在的证据：这些过程可以很少见、限于某一性别或某一组织，但仍然真实存在 [28, 84, 121]。

## 1.10 未解决的问题

### 1.10.1 驱动和杀手-保护者系统在作物杂种中有多常见？它们是否限制了育种引入野生等位基因的位置？

在水稻中，杀手-保护者、毒素-解毒因子和剂量抑制位点在 *indica*–*japonica* 杂交以及野生与栽培种杂交中引起杂种不育和分离偏离 [26, 45, 46, 47]，而只要二倍体产生单倍体阶段就可能发生驱动 [25]。Zamir 和 Tadmor 发现，在 *Lens*、*Capsicum* 和 *Lycopersicon* 的种间后代中，114 个基因中有 61 个（54%）偏离单基因比例，而种内后代中 52 个基因里有 7 个（13%）偏离 [101]。Endo 综述了来自 *Aegilops* 的杀配子染色体：它们在小麦中优先传递，因为缺少这些染色体的配子会不育 [102]。Berube 等描述了玉米–大刍草杂种中的大刍草花粉驱动，这是第 5 染色体上依赖 RNAi 的花粉驱动 [103]。Ricou 等鉴定了拟南芥地方自然群体中一个花粉杀手的基因 [104]。在水稻之外，这类位点阻断野生种向作物渐渗的频率有多高仍不清楚。分离偏离在作图群体中很常见 [42]，尽管不同统计方法的检出效果存在差异 [27]。解决这一问题需要跨多个属的大规模、深度测序的作物-野生种杂交家系，并结合精细定位，以将自私位点与一般的杂种不亲和区分开来。作物-野生种驱动和杀手区段的频率仍然未知。

### 1.10.2 在减数分裂很少的克隆繁殖多年生作物中，类似副突变的状态有多稳定？

副突变在玉米中得以确立，后来在小鼠中也有记录，其中 RNA 介导的表观遗传变化可遗传多代 [29, 30]。本章没有核实到葡萄副突变论文。最接近的证据来自其他系统和葡萄甲基化。Ong-Abdullah 等表明，油棕中与 Karma 相关的 LINE 低甲基化导致 mantled 体细胞无性系变异，回复体中甲基化的恢复解释了非孟德尔遗传 [105]。Varela 等发现，在两个葡萄园中种植的 Malbec 植株，其 DNA 甲基化差异依赖于克隆 [106]。在葡萄等克隆繁殖的多年生作物中，类似的等位基因间状态转移是否会在数十年的无性繁殖中出现并持续存在，仍然未经检验。克隆葡萄品种可能携带周缘嵌合体 [38]，且结构变异在克隆谱系中作为隐性杂合子积累 [57]，因此任何检验都需要从同一材料中区分 DNA 变化与可逆的表观遗传状态。对同一品种的体细胞胚胎发生再生植株和有性自交后代进行配对的全基因组、甲基化组和小 RNA 测序，将能直接检验有丝分裂稳定性和减数分裂持续性。葡萄副突变仍然未经检验。

### 1.10.3 像葡萄 SDR 这样重组被抑制的性别区域，如何长期保持单倍型完整？

在葡萄属（*Vitis*）中，性别决定区（SDR）在已研究的野生种中保持保守边界且不发生重组，而栽培两性花葡萄则通过至少两次独立重组产生了嵌合的雄性–雌性单倍型 [36]。Massonnet 等后来表明，葡萄 SDR 约为 200 kb，同源区域存在于开花植物中，*Vitis* 和 *Muscadinia* 的 SDR 重组受到抑制，而 *Tetrastigma* 似乎仍发生重组 [107]。Xiao 等比较了葡萄的杂交、自交和克隆，报告自交清除大部分有害和结构负荷，而克隆将其掩盖；经过九代自交后，基因组的 4.3% 仍保持杂合 [108]。这些论文没有普查 *Vitis* SDR 内部的突变负荷或基因转换。重组抑制维持了不育因子之间的连锁，但理论预测不重组区域会积累有害变异（见关于 Muller 棘轮的第 11 章）。目前野生和栽培 *Vitis* 中已具备单倍型解析的 X、Y 和 Yh 组装 [34, 35]。通过比较群体基因组学测量有害负荷、结构重排和低水平基因转换，将有助于阐明 SDR 单倍型如何避免退化。负荷与转换问题仍然开放。

### 1.10.4 传递扭曲在野生群体中多大程度改变等位基因频率？

Sandler 和 Novitski 表明，配子的不等传递可以改变群体基因频率 [24]，Lindholm 等综述了驱动因子的扩散及其限制，指出其对配子发生、育性、交配系统、群体存续和生殖隔离的影响 [25]。作图群体的偏离模式已有综述 [42]，而对两株 *Arabidopsis lyrata* x *A. halleri* F1 杂种的混合花粉测序估算出大约每 244,000 年出现一个新的高频扭曲因子 [43]。Manser 等追踪一个野生家鼠群体，发现 t 单倍型频率在 5.5 年内显著下降，他们的模型部分归因于多雄交配 [109]。同一系统的后续系列报告，682 窝中有 47% 由不止一只雄鼠所生，携带驱动的雄鼠在精子竞争中受损，驱动频率在 4.5 年内下降 [110]。这些是小鼠 t 单倍型的野外系列。它们不是对其他驱动因子的一般答案。不过，在自然界中，传递扭曲在多大程度上驱动持续的等位基因频率变化，而不是被适合度代价、抑制因子或遗传漂变所遏制，仍是一个开放问题。当家系大小提供足够功效时，实验室杂交可以检测到偏离（图 1.3）。对野生等位基因频率进行时间序列监测，并结合来自同一群体的受控杂交，将能把活跃驱动与选择和漂变区分开来。

### 1.10.5 副突变、印记和驱动是否共享机制，还是彼此独立的现象？

亲本来源效应、副突变和减数分裂驱动都偏离孟德尔期望，但它们已知的机制各不相同。玉米 R-mottled 胚乳取决于传递亲本的性别 [28]，副突变涉及同源等位基因之间由 RNA 介导的反式表观遗传转换 [29, 30]，而减数分裂驱动依赖于自私变异或杀手-保护者基因 [25, 26]，或杂种小鼠中利用特定通路的自私着丝粒 [48]。果蝇（*Drosophila*）雄性驱动研究聚焦于异染色质调控、小 RNA 通路和核转运 [44]，且 RNA 介导玉米和小鼠中的副突变 [30]。本章没有核实到表明印记、副突变和驱动共享同一套机制的直接检验。最接近的分别发表的论文是：Watanabe 等发现 piRNA 通路是小鼠印记 *Rasgrf1* 位点从头甲基化所必需的 [111]；de Vanssay 等描述了果蝇中与 piRNA 产生位点出现相关的副突变 [112]。机制重叠尚未确立。现有证据来自不同的模式系统 [26, 28, 29, 30, 44, 48, 111, 112]。在同时表现出多种现象的物种中扰动候选 RNA 沉默和染色质通路，将能检验是否存在共享机制。重叠问题仍然开放。

### 1.10.6 非孟德尔元件的适合度代价是多少，能否测量？

自私驱动因子往往以损害基因组其余部分和个体为代价发挥作用，限制其入侵的因素见综述 [25]。工程基因驱动面临类似的权衡：它们可以在存在负面适合度效应的情况下引入性状 [50]，而在笼养 *Anopheles gambiae* 的 *doublesex* 驱动中，产卵量下降直至群体崩溃 [51]。Fishman 和 Saunders 发现，*Mimulus* 中一个与着丝粒相关的驱动等位基因具有雌性传递优势，纯合子花粉活力下降 [113]。Fishman 和 Kelly 后来在野外测量了隐性结实代价，并写道这些代价最可能来自有害突变的搭载 [114]。Navarro-Domínguez 等发现，*Drosophila melanogaster* 的 *SD-Mal* 染色体积累了致死突变、过量非同义突变和过量转座元件插入 [115]。Larner 等测量了雌性 *Drosophila pseudoobscura* 中一个 X 连锁驱动因子的强烈隐性适合度代价 [116]。在自然系统中，将驱动因子的内在代价与不重组单倍型中连锁的有害突变区分开来仍然困难。此处引用的实验证据来自笼养 *Anopheles gambiae* 驱动 [40, 50, 51]，而天然驱动因子见综述 [25]。在等基因系中对驱动位点进行靶向编辑，并结合自然条件下的适合度测定，将能把内在代价与连锁负荷分离开来。

## 图

![图 1.1](../figures/ch01/published/massonnet2020_fig6.png)

**图 1.1.** 葡萄性别决定演化模型。原样转载自 Massonnet M, Cochetel N, Minio A, et al. (2020) The genetic basis of sex determination in grapes. *Nature Communications* 11:2902, Figure 6. https://doi.org/10.1038/s41467-020-16700-z。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 1.2](../figures/ch01/fig01_2_mendel_exceptions_schematic.png)

**图 1.2.** 该示意图画出孟德尔两条定律与该图中的六类例外。基因转换见 1.4.7 节。本书绘制的示意图（图中文字为英文）。

![图 1.3](../figures/ch01/fig01_3_segregation_power_sim.png)

**图 1.3.** 1:1 卡方检验检测分离偏离的功效随家系大小的变化（k 为某一等位基因的传递比例）。模拟数据，每点 20,000 次；由 [`scripts/ch01_mendel_figures.py`](../scripts/ch01_mendel_figures.py) 生成。

![图 1.4](../figures/ch01/fig01_4_polygenic_convergence.png)

**图 1.4.** 从孟德尔遗传到数量遗传的桥梁。图 (a)：n = 1、2、5 和 20 个加性位点的精确 F2 分布；当 n = 20 时，离散分布接近具有相同均值和方差的高斯分布；这是数学说明，不是数据。图 (b)：Fisher 方差分解 VP = VG + VE 以及 VG = VA + VD；图中数字来自加性 F2 模型，不是经验估计。图中文字为英文。由 [`scripts/fig01_4_polygenic_convergence.py`](../scripts/fig01_4_polygenic_convergence.py) 生成。

![图 1.5](../figures/ch01/fig01_5_mendel_f2_counts.png)

**图 1.5.** 孟德尔七组单因子 F2 计数与 3:1 期望的对照，数据来自 Abbott 和 Fairbanks 译本 [59]。图 (a)：种子形状、子叶颜色、种皮颜色、豆荚形状、未熟荚色、花序位置和茎长的显性比例依次为 74.74%、75.06%、75.89%、74.68%、73.79%、75.87% 和 73.97%。虚线标出 75%。图 (b)：卡方值依次为 0.263、0.015、0.391、0.064、0.451、0.350 和 0.607。七组合计显性 14949、隐性 5010，n = 19959，卡方之和为 2.1389。图中文字为英文。由 [`scripts/fig01_5_mendel_f2_counts.py`](../scripts/fig01_5_mendel_f2_counts.py) 生成。

![图 1.6](../figures/ch01/fig01_6_haldane_tetrasomic.png)

**图 1.6.** 对最简单孟德尔比例的两种定量偏离。图 (a)：Morgan 的线性规则与 Haldane 的柔性染色体关系 r = (1 − exp(−2d))/2 [119]。在 0.10、0.50 和 2.00 摩根处，Haldane 比例为 0.090635、0.316060 和 0.490842。虚线标出 1/2。图 (b)：Blakeslee、Belling 和 Farnham 给出的期望隐性份额 [128]：二倍体自交 25.00%（3:1），双显性自交 2.78%（35:1），双显性回交 16.67%（5:1），单显性自交 25.00%（3:1），单显性回交 50.00%（1:1）。图中文字为英文。由 [`scripts/fig01_6_haldane_tetrasomic.py`](../scripts/fig01_6_haldane_tetrasomic.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 1.8](../figures/external/P_ch01_mendel_1862.jpg)

**图 1.8.** 1862 年的格雷戈尔·孟德尔。他在布尔诺修道院的菜园里用豌豆做杂交实验，由此得出分离定律和自由组合定律。 摄影者不详；Wellcome Collection 扫描件（L0067074）。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Gregor_Mendel,_1862,_Wellcome_L0067074.jpg。许可：公有领域。

![图 1.9](../figures/external/P_ch01_pea_seeds_shelled.jpg)

**图 1.9.** 剥出豆荚的豌豆种子。孟德尔记录的七个性状中有两个是种子性状：种子形状（圆或皱）和子叶颜色（黄或绿）。 拍摄：Potatohai。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Pea-shelled.JPG。许可：CC BY 3.0（https://creativecommons.org/licenses/by/3.0/）。

![图 1.10](../figures/external/GAP_ch01_mendelian_segregation_independent_assortment.png)

**图 1.10.** 减数分裂中同源染色体的分离与非同源染色体的自由组合。图中以棋盘形式列出配子的组合。 作者：LadyofHats。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Independent_assortment_%26_segregation.svg（由 SVG 渲染）。许可：公有领域。

![图 1.11](../figures/external/P_hugo_de_vries.jpg)

**图 1.11.** 荷兰植物学家雨果·德弗里斯（Hugo de Vries，1848–1935），约 1930 年。他是 1900 年重新发现孟德尔定律的学者之一。 摄影：Willem van de Poll（荷兰国家档案馆）。来源：Wikimedia Commons。许可：CC0 1.0（https://creativecommons.org/publicdomain/zero/1.0/）。

## 参考文献

1. van Dijk PJ, Weissing FJ, Ellis THN (2018) How Mendel’s Interest in Inheritance Grew out of Plant Improvement. *Genetics* 210:347-355. https://doi.org/10.1534/genetics.118.300916
2. van Dijk PJ, Ellis THN (2016) The Full Breadth of Mendel’s Genetics. *Genetics* 204:1327-1336. https://doi.org/10.1534/genetics.116.196626
3. SUTTON WS (1903) THE CHROMOSOMES IN HEREDITY. *The Biological Bulletin* 4:231-250. https://doi.org/10.2307/1535741
4. Morgan TH (1910) Sex Limited Inheritance in Drosophila. *Science* 32:120-122. https://doi.org/10.1126/science.32.812.120
5. Sturtevant AH (1913) The linear arrangement of six sex‐linked factors in Drosophila, as shown by their mode of association. *Journal of Experimental Zoology* 14:43-59. https://doi.org/10.1002/jez.1400140104
6. Fisher RA (1936) Has Mendel's work been rediscovered? *Annals of Science* 1:115-137. https://doi.org/10.1080/00033793600200111
7. Hartl DL, Fairbanks DJ (2007) Mud Sticks: On the Alleged Falsification of Mendel's Data. *Genetics* 175:975-979. https://doi.org/10.1093/genetics/175.3.975
8. Pires AM, Branco JA (2010) A Statistical Model to Explain the Mendel–Fisher Controversy. *Statistical Science* 25:545-565. https://doi.org/10.1214/10-sts342
9. Weeden NF (2016) Are Mendel’s Data Reliable? The Perspective of a Pea Geneticist. *Journal of Heredity* 107:635-646. https://doi.org/10.1093/jhered/esw058
10. Ellis THN, Hofer JMI, Swain MT, et al. (2019) Mendel’s pea crosses: varieties, traits and statistics. *Hereditas* 156:33. https://doi.org/10.1186/s41065-019-0111-y
11. Radick G (2015) Beyond the “Mendel-Fisher controversy”. *Science* 350:159-160. https://doi.org/10.1126/science.aab3846
12. Bhattacharyya MK, Smith AM, Ellis THN, et al. (1990) The wrinkled-seed character of pea described by Mendel is caused by a transposon-like insertion in a gene encoding starch-branching enzyme. *Cell* 60:115-122. https://doi.org/10.1016/0092-8674(90)90721-P
13. Lester DR, Ross JJ, Davies PJ, et al. (1997) Mendel's stem length gene (Le) encodes a gibberellin 3 beta-hydroxylase. *The Plant Cell* 9:1435-1443. https://doi.org/10.1105/tpc.9.8.1435
14. Martin DN, Proebsting WM, Hedden P (1997) Mendel’s dwarfing gene: cDNAs from the Le alleles and function of the expressed proteins. *Proceedings of the National Academy of Sciences* 94:8907-8911. https://doi.org/10.1073/pnas.94.16.8907
15. Armstead I, Donnison I, Aubry S, et al. (2007) Cross-Species Identification of Mendel's I Locus. *Science* 315:73-73. https://doi.org/10.1126/science.1132912
16. Sato Y, Morita R, Nishimura M, et al. (2007) Mendel's green cotyledon gene encodes a positive regulator of the chlorophyll-degrading pathway. *Proceedings of the National Academy of Sciences* 104:14169-14174. https://doi.org/10.1073/pnas.0705521104
17. Hellens RP, Moreau C, Lin-Wang K, et al. (2010) Identification of Mendel's White Flower Character. *PLoS ONE* 5:e13230. https://doi.org/10.1371/journal.pone.0013230
18. Ellis THN, Hofer JMI, Timmerman-Vaughan GM, et al. (2011) Mendel, 150 years on. *Trends in Plant Science* 16:590-596. https://doi.org/10.1016/j.tplants.2011.06.006
19. Sussmilch FC, Ross JJ, Reid JB (2022) Mendel: From genes to genome. *Plant Physiology* 190:2103-2114. https://doi.org/10.1093/plphys/kiac424
20. Feng C, Chen B, Hofer J, et al. (2025) Genomic and genetic insights into Mendel’s pea genes. *Nature* 642:980-989. https://doi.org/10.1038/s41586-025-08891-6
21. Kobayashi S, Goto-Yamamoto N, Hirochika H (2004) Retrotransposon-Induced Mutations in Grape Skin Color. *Science* 304:982-982. https://doi.org/10.1126/science.1095011
22. Walker AR, Lee E, Bogs J, et al. (2007) White grapes arose through the mutation of two similar and adjacent regulatory genes. *The Plant Journal* 49:772-785. https://doi.org/10.1111/j.1365-313X.2006.02997.x
23. Royo C, Torres-Pérez R, Mauri N, et al. (2018) The Major Origin of Seedless Grapes Is Associated with a Missense Mutation in the MADS-Box Gene VviAGL11. *Plant Physiology* 177:1234-1253. https://doi.org/10.1104/pp.18.00259
24. Sandler L, Novitski E (1957) Meiotic Drive as an Evolutionary Force. *The American Naturalist* 91:105-110. https://doi.org/10.1086/281969
25. Lindholm AK, Dyer KA, Firman RC, et al. (2016) The Ecology and Evolutionary Dynamics of Meiotic Drive. *Trends in Ecology & Evolution* 31:315-326. https://doi.org/10.1016/j.tree.2016.02.001
26. Yang J, Zhao X, Cheng K, et al. (2012) A Killer-Protector System Regulates Both Hybrid Sterility and Segregation Distortion in Rice. *Science* 337:1336-1340. https://doi.org/10.1126/science.1223702
27. Coulton A, Przewieslik-Allen AM, Burridge AJ, et al. (2020) Segregation distortion: Utilizing simulated genotyping data to evaluate statistical methods. *PLOS ONE* 15:e0228951. https://doi.org/10.1371/journal.pone.0228951
28. Kermicle JL (1970) DEPENDENCE OF THE R-MOTTLED ALEURONE PHENOTYPE IN MAIZE ON MODE OF SEXUAL TRANSMISSION. *Genetics* 66:69-85. https://doi.org/10.1093/genetics/66.1.69
29. Brink RA (1956) A GENETIC CHANGE ASSOCIATED WITH THE R LOCUS IN MAIZE WHICH IS DIRECTED AND POTENTIALLY REVERSIBLE. *Genetics* 41:872-889. https://doi.org/10.1093/genetics/41.6.872
30. Chandler VL (2007) Paramutation: From Maize to Mice. *Cell* 128:641-645. https://doi.org/10.1016/j.cell.2007.02.007
31. Hagemann R (2000) Erwin Baur or Carl Correns: who really created the theory of plastid inheritance? *Journal of Heredity* 91:435-440. https://doi.org/10.1093/jhered/91.6.435
32. Haldane JBS (1930) Theoretical genetics of autopolyploids. *Journal of Genetics* 22:359-372. https://doi.org/10.1007/BF02984197
33. Gerard D (2023) Double Reduction Estimation and Equilibrium Tests in Natural Autopolyploid Populations. *Biometrics* 79:2143-2156. https://doi.org/10.1111/biom.13722
34. Massonnet M, Cochetel N, Minio A, et al. (2020) The genetic basis of sex determination in grapes. *Nature Communications* 11:2902. https://doi.org/10.1038/s41467-020-16700-z
35. Badouin H, Velt A, Gindraud F, et al. (2020) The wild grape genome sequence provides insights into the transition from dioecy to hermaphroditism during grape domestication. *Genome Biology* 21:223. https://doi.org/10.1186/s13059-020-02131-y
36. Zou C, Massonnet M, Minio A, et al. (2021) Multiple independent recombinations led to hermaphroditism in grapevine. *Proceedings of the National Academy of Sciences* 118:e2023548118. https://doi.org/10.1073/pnas.2023548118
37. Satina S, Blakeslee AF, Avery AG (1940) Demonstration of the three germ layers in the shoot apex of Datura by means of induced polyploidy in periclinal chimeras. *American Journal of Botany* 27:895-905. https://doi.org/10.1002/j.1537-2197.1940.tb13952.x
38. Franks T, Botta R, Thomas MR, et al. (2002) Chimerism in grapevines: implications for cultivar identity, ancestry and genetic improvement. *Theoretical and Applied Genetics* 104:192-199. https://doi.org/10.1007/s001220100683
39. Burt A (2003) Site-specific selfish genes as tools for the control and genetic engineering of natural populations. *Proceedings of the Royal Society of London. Series B: Biological Sciences* 270:921-928. https://doi.org/10.1098/rspb.2002.2319
40. Hammond A, Galizi R, Kyrou K, et al. (2016) A CRISPR-Cas9 gene drive system targeting female reproduction in the malaria mosquito vector Anopheles gambiae. *Nature Biotechnology* 34:78-83. https://doi.org/10.1038/nbt.3439
41. Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
42. Fishman L, McIntosh M (2019) Standard Deviations: The Biological Bases of Transmission Ratio Distortion. *Annual Review of Genetics* 53:347-372. https://doi.org/10.1146/annurev-genet-112618-043905
43. Corbett-Detig R, Medina P, Frérot H, et al. (2019) Bulk pollen sequencing reveals rapid evolution of segregation distortion in the male germline of Arabidopsis hybrids. *Evolution Letters* 3:93-103. https://doi.org/10.1002/evl3.96
44. Courret C, Chang CH, Wei KHC, et al. (2019) Meiotic drive mechanisms: lessons from Drosophila. *Proceedings of the Royal Society B: Biological Sciences* 286:20191430. https://doi.org/10.1098/rspb.2019.1430
45. Yu X, Zhao Z, Zheng X, et al. (2018) A selfish genetic element confers non-Mendelian inheritance in rice. *Science* 360:1130-1132. https://doi.org/10.1126/science.aar4279
46. Shen R, Wang L, Liu X, et al. (2017) Genomic structural variation-mediated allelic suppression causes hybrid male sterility in rice. *Nature Communications* 8:1310. https://doi.org/10.1038/s41467-017-01400-y
47. Wang C, Wang J, Lu J, et al. (2023) A natural gene drive system confers reproductive isolation in rice. *Cell* 186:3577-3592.e18. https://doi.org/10.1016/j.cell.2023.06.023
48. Akera T, Trimm E, Lampson MA (2019) Molecular Strategies of Meiotic Cheating by Selfish Centromeres. *Cell* 178:1132-1144.e10. https://doi.org/10.1016/j.cell.2019.07.001
49. Kursel LE, Malik HS (2018) The cellular mechanisms and consequences of centromere drive. *Current Opinion in Cell Biology* 52:58-65. https://doi.org/10.1016/j.ceb.2018.01.011
50. Hammond AM, Kyrou K, Bruttini M, et al. (2017) The creation and selection of mutations resistant to a gene drive over multiple generations in the malaria mosquito. *PLOS Genetics* 13:e1007039. https://doi.org/10.1371/journal.pgen.1007039
51. Kyrou K, Hammond AM, Galizi R, et al. (2018) A CRISPR–Cas9 gene drive targeting doublesex causes complete population suppression in caged Anopheles gambiae mosquitoes. *Nature Biotechnology* 36:1062-1066. https://doi.org/10.1038/nbt.4245
52. Champer J, Reeves R, Oh SY, et al. (2017) Novel CRISPR/Cas9 gene drive constructs reveal insights into mechanisms of resistance allele formation and drive efficiency in genetically diverse populations. *PLOS Genetics* 13:e1006796. https://doi.org/10.1371/journal.pgen.1006796
53. Noble C, Adlam B, Church GM, et al. (2018) Current CRISPR gene drive systems are likely to be highly invasive in wild populations. *eLife* 7:e33423. https://doi.org/10.7554/elife.33423
54. Liu Y, Du H, Li P, et al. (2020) Pan-Genome of Wild and Cultivated Soybeans. *Cell* 182:162-176.e13. https://doi.org/10.1016/j.cell.2020.05.023
55. Qin P, Lu H, Du H, et al. (2021) Pan-genome analysis of 33 genetically diverse rice accessions reveals hidden genomic variations. *Cell* 184:3542-3558.e16. https://doi.org/10.1016/j.cell.2021.04.046
56. Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
57. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
58. Mendel G (1866) Versuche über Pflanzen-Hybriden. Im Verlage des Vereines. https://doi.org/10.5962/bhl.title.61004
59. Abbott S, Fairbanks DJ (2016) Experiments on Plant Hybrids by Gregor Mendel. *Genetics* 204:407-422. https://doi.org/10.1534/genetics.116.195198
60. de Vries H (1900) Das Spaltungsgesetz der Bastarde. *Berichte der Deutschen Botanischen Gesellschaft* 18:83-90. https://doi.org/10.1111/j.1438-8677.1900.tb04884.x
61. Correns C (1900) G. Mendel's Regel über das Verhalten der Nachkommenschaft der Rassenbastarde. *Berichte der Deutschen Botanischen Gesellschaft* 18:158-168. https://doi.org/10.1111/j.1438-8677.1900.tb04893.x
62. Tschermak E (1900) Ueber künstliche Kreuzung bei Pisum sativum. *Berichte der Deutschen Botanischen Gesellschaft* 18:232-239. https://doi.org/10.1111/j.1438-8677.1900.tb04903.x
63. Bateson W, Mendel G, Wheeler WM (1902) Mendel's principles of heredity; a defence. University press. https://doi.org/10.5962/bhl.title.46238
64. Weldon WFR (1902) MENDEL'S LAWS OF ALTERNATIVE INHERITANCE IN PEAS. *Biometrika* 1:228-254. https://doi.org/10.1093/biomet/1.2.228
65. Edwards AWF (1986) ARE MENDEL'S RESULTS REALLY TOO CLOSE? *Biological Reviews* 61:295-312. https://doi.org/10.1111/j.1469-185x.1986.tb00656.x
66. Fairbanks DJ, Rytting B (2001) Mendelian controversies: a botanical and historical review. *American Journal of Botany* 88:737-752. https://doi.org/10.2307/2657027
67. Franklin A, Edwards AWF, Fairbanks DJ, et al. (2008) Ending the Mendel-Fisher Controversy. University of Pittsburgh Press. https://doi.org/10.2307/j.ctv10tq47g
68. Fisher RA (1918) XV.—The Correlation between Relatives on the Supposition of Mendelian Inheritance. *Transactions of the Royal Society of Edinburgh* 52:399-433. https://doi.org/10.1017/s0080456800012163
69. East EM (1910) A Mendelian Interpretation of Variation that is Apparently Continuous. *The American Naturalist* 44:65-82. https://doi.org/10.1086/279117
70. East EM (1916) Studies On Size Inheritance in Nicotiana. *Genetics* 1:164-176. https://doi.org/10.1093/genetics/1.2.164
71. Wright S (1921) SYSTEMS OF MATING. I. THE BIOMETRIC RELATIONS BETWEEN PARENT AND OFFSPRING. *Genetics* 6:111-123. https://doi.org/10.1093/genetics/6.2.111
72. Wright S (1922) Coefficients of Inbreeding and Relationship. *The American Naturalist* 56:330-338. https://doi.org/10.1086/279872
73. Haldane JBS (1990) A mathematical theory of natural and artificial selection—I. *Bulletin of Mathematical Biology* 52:209-240. https://doi.org/10.1007/BF02459574
74. Johannsen W (1911) The Genotype Conception of Heredity. *The American Naturalist* 45:129-159. https://doi.org/10.1086/279202
75. Bateson W, Saunders ER, Punnett RC (1906) Further experiments on inheritance in sweet peas and stocks: preliminary account. *Proceedings of the Royal Society of London. Series B, Containing Papers of a Biological Character* 77:236-238. https://doi.org/10.1098/rspb.1906.0013
76. Bateson W, Mendel G (1909) Mendel's principles of heredity. University Press. https://doi.org/10.5962/bhl.title.44575
77. Timoféeff-Ressovsky NW (1927) STUDIES ON THE PHENOTYPIC MANIFESTATION OF HEREDITARY FACTORS. I. ON THE PHENOTYPIC MANIFESTATION OF THE GENOVARIATION RADIUS INCOMPLETUS IN DROSOPHILA FUNEBRIS. *Genetics* 12:128-198. https://doi.org/10.1093/genetics/12.2.128
78. Gardner EJ, Ratty FJ (1952) PENETRANCE AND EXPRESSIVITY OF TUMOROUS HEAD IN DROSOPHILA MELANOGASTER AND RELATIVE VIABILITY OF FLIES CARRYING TUMOROUS HEAD GENES. *Genetics* 37:49-61. https://doi.org/10.1093/genetics/37.1.49
79. Kreplak J, Madoui MA, Cápal P, et al. (2019) A reference genome for pea provides insight into legume genome evolution. *Nature Genetics* 51:1411-1422. https://doi.org/10.1038/s41588-019-0480-1
80. Yang T, Liu R, Luo Y, et al. (2022) Improved pea reference genome and pan-genome highlight genomic features and evolutionary characteristics. *Nature Genetics* 54:1553-1563. https://doi.org/10.1038/s41588-022-01172-2
81. Liu N, Lyu X, Zhang X, et al. (2024) Reference genome sequence and population genomic analysis of peas provide insights into the genetic basis of Mendelian and other agronomic traits. *Nature Genetics* 56:1964-1974. https://doi.org/10.1038/s41588-024-01867-8
82. Shirasawa K, Sasaki K, Hirakawa H, et al. (2021) Genomic region associated with pod color variation in pea (Pisum sativum). *G3 Genes|Genomes|Genetics* 11:jkab081. https://doi.org/10.1093/g3journal/jkab081
83. Kreplak J, Novák P, Ávila Robledillo L, et al. (2026) A new genome assembly of the pea cultivar ‘Caméor’ provides resources for functional genomics and genetics. *Scientific Data* 13:1079. https://doi.org/10.1038/s41597-026-07347-4
84. Holliday R (1964) A mechanism for gene conversion in fungi. *Genetical Research* 5:282-304. https://doi.org/10.1017/S0016672300001233
85. Meselson MS, Radding CM (1975) A general model for genetic recombination. *Proceedings of the National Academy of Sciences* 72:358-361. https://doi.org/10.1073/pnas.72.1.358
86. Yang S, Yuan Y, Wang L, et al. (2012) Great majority of recombination events in Arabidopsis are gene conversion events. *Proceedings of the National Academy of Sciences* 109:20992-20997. https://doi.org/10.1073/pnas.1211827110
87. Correns C (1908) Vererbungsversuche mit blass(gelb)grünen. *Zeitschrift für Induktive Abstammungs- und Vererbungslehre* 1:291-329. https://doi.org/10.1007/bf01990602
88. Baur E (1908) Das Wesen und die Erblichkeitsverhältnisse der „Varietates albomarginatae hort.“ von Pelargonium zonale. *Zeitschrift für Induktive Abstammungs- und Vererbungslehre* 1:330-351. https://doi.org/10.1007/bf01990603
89. Rhoades MM (1931) Cytoplasmic Inheritance of Male Sterility in Zea mays. *Science* 73:340-341. https://doi.org/10.1126/science.73.1891.340
90. Rhoades MM (1933) The cytoplasmic inheritance of male sterility in Zea mays. *Journal of Genetics* 27:71-93. https://doi.org/10.1007/bf02984382
91. Hall MC, Willis JH (2005) Transmission Ratio Distortion in Intraspecific Hybrids of Mimulus guttatus. *Genetics* 170:375-386. https://doi.org/10.1534/genetics.104.038653
92. Seymour DK, Chae E, Arioz BI, et al. (2019) Transmission ratio distortion is frequent in Arabidopsis thaliana controlled crosses. *Heredity* 122:294-304. https://doi.org/10.1038/s41437-018-0107-9
93. Esvelt KM, Smidler AL, Catteruccia F, et al. (2014) Concerning RNA-guided gene drives for the alteration of wild populations. *eLife* 3:e03401. https://doi.org/10.7554/eLife.03401
94. Oye KA, Esvelt K, Appleton E, et al. (2014) Regulating gene drives. *Science* 345:626-628. https://doi.org/10.1126/science.1254287
95. Akbari OS, Bellen HJ, Bier E, et al. (2015) Safeguarding gene drive experiments in the laboratory. *Science* 349:927-929. https://doi.org/10.1126/science.aac7932
96. Hammond A, Pollegioni P, Persampieri T, et al. (2021) Gene-drive suppression of mosquito populations in large cages as a bridge between lab and field. *Nature Communications* 12:4589. https://doi.org/10.1038/s41467-021-24790-6
97. Lanzaro GC, Campos M, Crepeau M, et al. (2021) Selection of sites for field trials of genetically engineered mosquitoes with gene drive. *Evolutionary Applications* 14:2147-2161. https://doi.org/10.1111/eva.13283
98. Yao FA, Millogo AA, Epopa PS, et al. (2022) Mark-release-recapture experiment in Burkina Faso demonstrates reduced fitness and dispersal of genetically-modified sterile malaria mosquitoes. *Nature Communications* 13:796. https://doi.org/10.1038/s41467-022-28419-0
99. Shen X, Liu ZQ, Mocoeur A, et al. (2015) PAV markers in Sorghum bicolour: genome pattern, affected genes and pathways, and genetic linkage map construction. *Theoretical and Applied Genetics* 128:623-637. https://doi.org/10.1007/s00122-015-2458-4
100. Fu Y, Wen TJ, Ronin YI, et al. (2006) Genetic Dissection of Intermated Recombinant Inbred Lines Using a New Genetic Map of Maize. *Genetics* 174:1671-1683. https://doi.org/10.1534/genetics.106.060376
101. Zamir D, Tadmor Y (1986) Unequal Segregation of Nuclear Genes in Plants. *Botanical Gazette* 147:355-358. https://doi.org/10.1086/337602
102. Endo TR (1990) Gametocidal chromosomes and their induction of chromosome mutations in wheat. *The Japanese Journal of Genetics* 65:135-152. https://doi.org/10.1266/jjg.65.135
103. Berube B, Ernst E, Cahn J, et al. (2024) Teosinte Pollen Drive guides maize diversification and domestication by RNAi. *Nature* 633:380-388. https://doi.org/10.1038/s41586-024-07788-0
104. Ricou A, Simon M, Duflos R, et al. (2025) Identification of novel genes responsible for a pollen killer present in local natural populations of Arabidopsis thaliana. *PLOS Genetics* 21:e1011451. https://doi.org/10.1371/journal.pgen.1011451
105. Ong-Abdullah M, Ordway JM, Jiang N, et al. (2015) Loss of Karma transposon methylation underlies the mantled somaclonal variant of oil palm. *Nature* 525:533-537. https://doi.org/10.1038/nature15365
106. Varela A, Ibañez VN, Alonso R, et al. (2021) Vineyard environments influence Malbec grapevine phenotypic traits and DNA methylation patterns in a clone-dependent way. *Plant Cell Reports* 40:111-125. https://doi.org/10.1007/s00299-020-02617-w
107. Massonnet M, Cochetel N, Ricciardi V, et al. (2025) Evolutionary conservation of the grape sex-determining region in angiosperms and emergence of dioecy in Vitaceae. *Nature Communications* 16:6047. https://doi.org/10.1038/s41467-025-61387-9
108. Xiao H, Wang Y, Liu W, et al. (2025) Impacts of reproductive systems on grapevine genome and breeding. *Nature Communications* 16:2031. https://doi.org/10.1038/s41467-025-56817-7
109. Manser A, Lindholm AK, König B, et al. (2011) POLYANDRY AND THE DECREASE OF A SELFISH GENETIC ELEMENT IN A WILD HOUSE MOUSE POPULATION. *Evolution* 65:2435-2447. https://doi.org/10.1111/j.1558-5646.2011.01336.x
110. Manser A, König B, Lindholm AK (2020) Polyandry blocks gene drive in a wild house mouse population. *Nature Communications* 11:5590. https://doi.org/10.1038/s41467-020-18967-8
111. Watanabe T, Tomizawa S, Mitsuya K, et al. (2011) Role for piRNAs and Noncoding RNA in de Novo DNA Methylation of the Imprinted Mouse Rasgrf1 Locus. *Science* 332:848-852. https://doi.org/10.1126/science.1203919
112. de Vanssay A, Bougé AL, Boivin A, et al. (2012) Paramutation in Drosophila linked to emergence of a piRNA-producing locus. *Nature* 490:112-115. https://doi.org/10.1038/nature11416
113. Fishman L, Saunders A (2008) Centromere-Associated Female Meiotic Drive Entails Male Fitness Costs in Monkeyflowers. *Science* 322:1559-1562. https://doi.org/10.1126/science.1161406
114. Fishman L, Kelly JK (2015) Centromere-associated meiotic drive and female fitness variation in Mimulus. *Evolution* 69:1208-1218. https://doi.org/10.1111/evo.12661
115. Navarro-Domínguez B, Chang CH, Brand CL, et al. (2022) Epistatic selection on a selfish Segregation Distorter supergene – drive, recombination, and genetic load. *eLife* 11:e78981. https://doi.org/10.7554/eLife.78981
116. Larner W, Price T, Holman L, et al. (2019) An X-linked meiotic drive allele has strong, recessive fitness costs in female Drosophila pseudoobscura. *Proceedings of the Royal Society B: Biological Sciences* 286:20192038. https://doi.org/10.1098/rspb.2019.2038
117. Novitski E (2004) On Fisher's Criticism of Mendel's Results With the Garden Pea. *Genetics* 166:1133-1136. https://doi.org/10.1534/genetics.166.3.1133
118. Morgan TH (1911) Random Segregation Versus Coupling in Mendelian Inheritance. *Science* 34:384. https://doi.org/10.1126/science.34.873.384
119. Haldane JBS (1919) The combination of linkage values, and the calculation of distances between the loci of linked factors. *Journal of Genetics* 8:299-309. Reprinted in *Selected Genetic Papers of J.B.S. Haldane* (2022). https://doi.org/10.4324/9781315768694-37
120. Kosambi DD (1943) The estimation of map distances from recombination values. *Annals of Eugenics* 12:172-175. https://doi.org/10.1111/j.1469-1809.1943.tb02321.x
121. Sandler L, Hiraizumi Y, Sandler I (1959) Meiotic Drive in Natural Populations of Drosophila melanogaster. I. The Cytogenetic Basis of Segregation-Distortion. *Genetics* 44:233-250. https://doi.org/10.1093/genetics/44.2.233
122. Lyon MF (2003) Transmission Ratio Distortion in Mice. *Annual Review of Genetics* 37:393-408. https://doi.org/10.1146/annurev.genet.37.110801.143030
123. Rhoades MM (1942) Preferential Segregation in Maize. *Genetics* 27:395-407. https://doi.org/10.1093/genetics/27.4.395
124. Turner BC, Perkins DD (1979) Spore killer, a chromosomal factor in Neurospora that kills meiotic products not containing it. *Genetics* 93:587-606. https://doi.org/10.1093/genetics/93.3.587
125. McGrath J, Solter D (1984) Completion of mouse embryogenesis requires both the maternal and paternal genomes. *Cell* 37:179-183. https://doi.org/10.1016/0092-8674(84)90313-1
126. Coe EH Jr (1959) A regular and continuing conversion-type phenomenon at the B locus in maize. *Proceedings of the National Academy of Sciences* 45:828-832. https://doi.org/10.1073/pnas.45.6.828
127. Birky CW Jr (1995) Uniparental inheritance of mitochondrial and chloroplast genes: mechanisms and evolution. *Proceedings of the National Academy of Sciences* 92:11331-11338. https://doi.org/10.1073/pnas.92.25.11331
128. Blakeslee AF, Belling J, Farnham ME (1920) Chromosomal Duplication and Mendelian Phenomena in Datura Mutants. *Science* 52:388-390. https://doi.org/10.1126/science.52.1347.388
129. Blakeslee AF, Belling J, Farnham ME (1923) Inheritance in Tetraploid Daturas. *Botanical Gazette* 76:329-373. https://doi.org/10.1086/333268
130. Duret L, Galtier N (2009) Biased Gene Conversion and the Evolution of Mammalian Genomic Landscapes. *Annual Review of Genomics and Human Genetics* 10:285-311. https://doi.org/10.1146/annurev-genom-082908-150001
