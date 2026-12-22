# 第 24 章 密码子使用偏好

**地位：密码子使用由选择、突变和漂变之间的平衡决定，大群体中高表达基因受翻译选择，已验证；翻译选择在植物和其他小群体物种中是主要力量，部分验证。** 同义密码子的使用并不均等。在细菌、酵母和果蝇中，高表达基因偏好与丰富 tRNA 相匹配的密码子，而这种偏好的强度随有效群体大小和生长速率而变，正如选择–突变–漂变模型所预测的那样。在物种之间，大部分差异来自突变偏向；在哺乳动物和许多植物中，密码子使用受到 GC 偏向基因转换的强烈影响。在植物中，翻译选择可以检测到，但通常很弱，在自交物种中更弱。

本仓库相关条目：[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)、[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[gc-biased-gene-conversion](../../theories/gc-biased-gene-conversion/THEORY.md)、[codon-usage-selection-mutation-drift](../../theories/codon-usage-selection-mutation-drift/THEORY.md)。

## 24.1 内容与历史

### 24.1.1 理论的陈述

Bulmer 把选择–突变–漂变理论形式化：密码子偏好是有限群体中选择与突变之间的平衡，高表达基因偏好更强，因为那里对高效翻译的选择更强 [6]。在他的单倍体模型中，当突变相对于群体大小很少时，偏好密码子的平衡频率为 P = v e^(2Ne s) / (v e^(2Ne s) + u)，其中 s 是非偏好密码子的选择劣势，u 是从偏好密码子到非偏好密码子的突变率，v 是反向突变率（图 24.3） [6]。对具有半显性选择的二倍体，把 2Ne s 换成 4Ne s 后，同一表达式仍然适用。该频率取决于比值 u/v 和 Ne s；当选择不存在时，P 落到突变预期 v/(u + v) [6]。Akashi 表明，在黑腹果蝇（*Drosophila melanogaster*）中，偏好密码子在氨基酸保守的位点上更为常见，这指向对翻译准确性的选择 [7]。因此，同义位点受到弱选择，密码子偏好由选择、突变和漂变之间的平衡维持 [8]。在这一模型下，偏好密码子的平衡频率取决于有效群体大小 Nₑ、选择优势 s 以及同义状态之间的突变率（图 24.2） [6]。基于群体遗传学的贝叶斯模型 ROC SEMPPR 仅利用基因组数据，按基因和按密码子将密码子特异性的突变偏向与对抗翻译低效的选择区分开来 [41]。将其应用于 *Saccharomyces cerevisiae* S288c 时，它表明对于特定氨基酸，高表达基因中的密码子使用仍可能在很大程度上受突变偏向驱动，因此不考虑突变偏向可能误判最优密码子 [41]。

### 24.1.2 历史与关键论文

最早的密码子使用目录表明，同一基因组或相近基因组中的基因在同义密码子之间作出一致的选择；Grantham 等提出，每个基因组都有自己选择密码子的“系统”，即基因组假说 [1]。Ikemura 发现，在大肠杆菌（*Escherichia coli*）中，密码子的频率与相应 tRNA 的丰度相关，而最优密码子的使用与各基因的产量密切相关 [2]。在酵母中，密码子使用与 tRNA 含量之间同样存在这种相关，其强弱与表达有关；Ikemura 把 *E. coli* 与 *Saccharomyces cerevisiae* 之间同义密码子选择的差异归因于同工 tRNA 群体的差异 [3]。在酵母中，聚类分析把密码子偏好极端得多的高表达基因与低表达基因分开 [4]。理论研究表明，某些基因的极端偏好可以由很小的选择差异产生 [5]。随后，Sharp 和 Li 定义了密码子适应指数，用基因的密码子与同一物种高表达参考基因集的接近程度给基因打分 [33]。Wright 定义了有效密码子数 Nc：当每种氨基酸只用一个密码子时为 20，当同义密码子被均等使用时为 61，并提出把 Nc 对同义位点 GC 含量作图 [34]。随后，Bulmer 的群体遗传学模型 [6] 和 Akashi 在 *Drosophila melanogaster* 中对翻译准确性的检验 [7]，为同义位点上的弱选择提供了定量框架 [8]。Akashi 接着比较了果蝇沉默位点上的多态性与分歧，并把同义变化当作一类普遍存在的弱选择突变 [69]。Hershberg 和 Petrov 综述了密码子偏好由选择、突变和漂变之间的平衡维持的证据，并指出偏好密码子看起来被更准确或更高效地翻译 [8]。Plotkin 和 Kudla 综述了各类群中密码子偏好的原因与后果，包括超出翻译范围的同义突变效应 [29]。2011 年，Shah 和 Gilchrist 将蛋白质翻译的嵌套模型与群体遗传学结合，定量估计了密码子特异性的突变率和延伸时间 [40]。在 *Saccharomyces cerevisiae* 中，他们的模型几乎完全通过对高效核糖体使用的选择、遗传漂变和偏向突变解释了基因水平上的密码子使用偏好变异，单个基因内观测到的密码子计数与模型预测之间的相关性为 0.96 [40]。Gilchrist 等后来的 ROC SEMPPR 模型是另一步：它仅从基因组数据同时估计基因表达以及密码子特异性的突变偏向和翻译低效性 [41]。

## 24.2 预测

### 24.2.1 表达

高表达基因应使用更多的偏好密码子（图 24.2） [4, 6]。密码子适应指数高的基因也应富集于高表达基因，因为该指数由高表达参考基因集的密码子建成 [33]。另一种解读通过重新编码大肠杆菌的高表达基因进行了检验，提示其密码子偏好支持其余蛋白质组的翻译 [57]。然而，在人类和小鼠组织中，由密码子驱动的翻译效率在不同细胞状态下保持稳定 [56]。

### 24.2.2 与 tRNA 匹配

偏好密码子应与最丰富的 tRNA 相匹配 [2, 9]。改变大肠杆菌高表达基因的密码子偏好影响了其他基因的翻译，其影响取决于后者的密码子需求，提示这种偏好保证了其余蛋白质组的翻译完整性 [57]。

![图 24.5](../figures/ch24/fig24_5_codon_usage_trna_translation_selection.png)

**图 24.5. 密码子使用偏好：翻译选择与突变偏向及 gBGC 的权衡。** (a) 作用于同义密码子的翻译选择 [2, 3, 4, 7, 19]。高表达基因富集与高丰度氨酰 tRNA 匹配的偏好密码子，从而提高延伸速度与翻译准确性、减少错折叠蛋白并降低核糖体滞留占用（选择强度 s 更大）；低表达基因混合使用稀有、非偏好与常见密码子，对应 tRNA 丰度较低，易出现核糖体停顿与错配风险升高，在弱选择下由遗传漂变与突变主导。(b) 共同塑造观测同义密码子频率的进化力量平衡 [6, 8, 10, 13]。翻译选择（Ne·s，在高表达基因及大 Ne 物种中最强）与全基因组中性突变偏向（AT 对 GC）以及重组驱动的 GC 偏向基因转换（gBGC，在独立于翻译的情况下抬高高重组区 GC3）相互竞争。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [2, 3, 4, 6, 7, 8, 10, 13, 19]。

### 24.2.3 群体大小

对密码子的选择在有效群体大的物种中应较强，在小群体或自交群体中应较弱 [10, 11]。

### 24.2.4 多态性

从非偏好到偏好密码子的突变的分离频率应高于反向突变 [12, 13]。在 *Drosophila simulans* 中，非偏好同义变化的多态性与分歧之比应高于偏好变化 [69]。

### 24.2.5 突变决定下限

在低表达基因中，密码子使用应跟随突变偏向和碱基组成 [13, 14]。偏好更强的地方，有效密码子数应更低，但较低的 Nc 本身并不能指出哪个密码子受偏好 [34]。

## 24.3 支持证据

### 24.3.1 微生物

在细菌中，受选择的密码子偏好强度与生长速率高度相关，多态位点上最优密码子的频率谱符合平衡模型；大肠杆菌的高表达基因持续受到强选择，低表达基因受到的选择非常弱 [13]。在 126 个基因组中，tRNA 基因冗余度和基因组大小共同决定翻译选择的作用程度 [15]。

### 24.3.2 动物

在果蝇中，选择青睐偏好密码子，突变偏向非偏好密码子，较短和表达较高的基因受到的选择较强 [12]。Akashi 比较了偏好与非偏好同义变化的多态性和分歧。在 *D. simulans* 中，非偏好变化的多态性与分歧之比更高，对这些变化的选择估计为 Nes = −2.3，中间 95% 区间为 −3.6 至 −1.3 [69]。*D. melanogaster* 中非偏好固定过量，表明该谱系中同义位点上的选择较弱 [69]。深度群体测序表明，对偏好密码子的选择从弱到强不等，偏好密码子中 10–20% 的同义位点受到强选择 [16]。在 30 种动物中，对密码子使用的翻译选择在有效群体大的物种中有效，在有效群体小的物种中无效，正如近中性理论所预测的那样 [10]。

### 24.3.3 机制

在酵母中，偏好密码子的翻译并不比非偏好密码子快；按同源 tRNA 浓度成比例地使用密码子可以优化翻译效率 [17]。密码子最优性是 mRNA 稳定性的主要决定因素 [18]。Drummond 和 Wilke 在 *E. coli*、酵母、线虫、果蝇、小鼠和人类中发现了序列演化、密码子使用和 mRNA 水平之间保守的共变，分子水平的模拟表明，对抗翻译错误所产生的错误折叠蛋白的选择可以产生这种共变 [19]。对抗翻译错误所产生的错误折叠蛋白的选择，可以解释各类群中表达、密码子使用和演化速率之间的共变 [19]。基因起始处翻译较慢的“斜坡”可能减少核糖体拥堵 [20]。密码子组成塑造了斑马鱼、*Xenopus*、小鼠和果蝇中的母源 mRNA 清除，以及不同人类组织中的表达 [52]。在人类细胞中，翻译也以密码子依赖的方式影响 mRNA 稳定性 [51]。

### 24.3.4 植物

在拟南芥中，密码子偏好与同工 tRNA 的相对丰度相符，并与基因表达相关 [9]。在五种杨属（*Populus*）物种中，密码子偏好与表达相关，且独立于碱基组成 [21]。在 11 种被子植物的群体转录组中，最优密码子频率在全部 11 个物种中都随表达升高（图 24.1） [22]。在 15 种真双子叶植物、4 种单子叶植物和 2 种苔藓中，中性力量似乎构成了大多数密码子偏好的基础，尽管也有证据指向对最优翻译效率和 mRNA 折叠的选择 [68]。

## 24.4 反面证据与难点

### 24.4.1 物种之间的突变

细菌物种之间密码子使用的差异大多看起来源于突变偏向 [13]；细菌中的突变一致偏向 AT，所以细菌基因组的 GC 含量不可能只来自突变 [14]。基因组 G + C 组成强烈受突变偏向驱动，但也受到直接选择和/或偏向基因转换的大幅修饰，四重简并位点上的 G + C 一致高于中性预期 [39]。

### 24.4.2 哺乳动物中的 gBGC

人类基因的同义密码子使用不是由 tRNA 丰度驱动，而是由重组通过 GC 偏向基因转换造成的大尺度 GC 变化驱动，后者解释了基因间 70% 的变异 [23]。在一般动物中，gBGC 是决定 AT↔GC 突变命运的主要力量 [10]。Plotkin 和 Kudla 指出，同义突变在所有类群中都对细胞过程有影响，因此哺乳动物中密码子使用与 GC 含量的相关，必须同时对照翻译选择和其他力量，包括 gBGC（图 24.4） [10, 23, 29]。

### 24.4.3 植物中的 gBGC

在那 11 种被子植物中，同义位点上的 gBGC 普遍存在且强于选择 [22]。在水稻中，基因之间密码子使用的差异与 GC 含量高度相关，反映了部分基因 GC 含量的快速上升 [24]；在禾本科中，大多数偏好密码子以 G 或 C 结尾，所以两种力量相互混淆 [25]。

### 24.4.4 同义位点的其他效应

在大肠杆菌的一组同义 GFP 变体中，密码子偏好与表达不相关；核糖体结合位点附近的 mRNA 折叠解释了蛋白水平一半以上的变异 [26]。在脉孢菌（*Neurospora*）中，密码子使用主要通过转录影响基因表达 [27]。在哺乳动物中，有些同义突变影响剪接或 mRNA 稳定性 [28]。同义突变对许多细胞过程都有影响，而不只是翻译 [29]。在大肠杆菌 *infA* 中，远离起始处的密码子突变在破坏天然 5′ RNA 构象时是有害的 [58]。在人类报告基因中，剪接促进了富含 AT 的同义变体的表达，部分是通过促进细胞质 mRNA 定位实现的 [59]。Shen 等在 21 个内源基因中构建了 8341 个酵母突变体，并报告 75.9% 的同义突变相对于野生型显著降低适合度，其适合度效应分布与非同义突变相似 [70]。Kruglyak 等认为，所报告的数据并不支持这一结论，理由是每个编辑背景缺少匹配的野生型对照、把技术重复当作生物学重复，以及核对实验缺少生物学重复 [71]。Shen 等随后对构建的突变体进行了测序，没有发现 CRISPR/Cas9 脱靶编辑，并报告在完成批评者提出的实验之后，大多数同义突变仍然强烈非中性 [72]。这种量级的实验室适合度效应即便成立，也与自然群体中密码子偏好的群体遗传学格局是分开的主张。

### 24.4.5 测量

密码子偏好指数受背景碱基组成的影响，原始的有效密码子数也有若干已知问题 [30, 31]。密码子适应指数取决于用来给每个密码子打分的高表达参考基因集 [33]。有效密码子数度量同义密码子使用有多不均等，并不指出哪个密码子受偏好；把 Nc 对同义 GC 含量作图，用来查看偏好是否超过组成预期 [34]。

## 24.5 地位与理由

### 24.5.1 地位标签及其理由

**大群体中的选择–突变–漂变平衡与翻译选择：已验证。翻译选择在植物和小群体中是主要力量：部分验证。** 在微生物和果蝇中，密码子偏好随表达、tRNA 丰度和群体大小而变，多态性数据显示选择仍在进行 [10, 12, 13, 16, 69]。但在物种之间，突变偏向解释了大部分差异 [13]，人类的密码子使用主要由 gBGC 解释 [23]，在植物中 gBGC 强于选择，尽管选择可以检测到 [21, 22]。关于 21 个酵母基因中大多数同义突变具有强烈有害效应的实验室报告，在实验依据上仍有争议 [70, 71, 72]，这一争论与密码子偏好受到弱选择的群体遗传学证据是分开的。

### 24.5.2 什么结果会改变判断

当前的评级反映了实证上的分化。对密码子偏好的选择在细菌中随表达和生长速率变化 [13]，在果蝇中强度从弱到强不等 [16]，在有效群体大的动物物种中有效 [10]；而 gBGC 解释了人类基因间 70% 的变异 [23]，并在 11 种被子植物中强于选择 [22]。如果控制碱基组成、gBGC、mRNA 折叠和转录效应之后，大群体物种高表达基因中偏好密码子的过量消失，那么大群体的已验证判断将被削弱。相反，如果把不改变 GC 与改变 GC 的多态性分开的分析发现翻译选择在多样的谱系中占主导，那么针对植物和小群体的部分验证判断可能转向已验证；或者如果在去除 gBGC 和局部突变偏向后选择实则微不足道，则可能转向被否定。

## 24.6 植物、作物与葡萄

### 24.6.1 植物中的弱选择

在杨属中，五个物种共同偏好 18 种氨基酸的 25 个密码子；*P. tremula* 中同义密码子所受选择的最大似然估计为 4Nₑs = 0.720，符合弱选择 [21]。在 15 种真双子叶植物、4 种单子叶植物和 2 种苔藓中，中性力量似乎构成了大多数密码子偏好的基础，同时存在翻译选择和 mRNA 折叠选择的证据，而单子叶植物表现出比双子叶植物更低的背景组成偏好但更高的整体密码子偏好 [68]。

### 24.6.2 自交

自交的拟南芥和 *Capsella rubella* 中同义密码子所受的选择显著弱于其异交近缘种，而且这一差异不能完全由突变偏向或偏向基因转换解释 [11]。

### 24.6.3 禾本科与水稻

水稻的密码子使用高度不均一并随 GC 含量变化 [24]；在稻属中，表达与密码子第三位 GC 含量正相关，提示存在对以 G 或 C 结尾密码子的选择，同时也存在 gBGC [25]。水稻编码区的 GC 含量同时受重组和对富含 GC 密码子的选择影响，后者与高翻译效率相关 [32]。

### 24.6.4 葡萄

在葡萄（*Vitis vinifera*）中，最优密码子频率随表达升高（图 24.1），非偏好到偏好变化的选择方向统计量与表达显著相关 [22]。葡萄是能检测到翻译选择的多年生作物之一，尽管 gBGC 是更强的力量 [22]。

## 24.7 用公开数据检验

### 24.7.1 数据

检验该理论使用一个物种的编码序列和表达数据（例如以 RPKM 表示的 RNA-seq） [22]、带外类群的群体多态性数据 [10, 12]，以及基因组中的 tRNA 基因数 [15]。

### 24.7.2 工具

密码子偏好的度量包括密码子适应指数 [33] 和有效密码子数 [34] 及其改进实现 [31]，此外还有用于密码子适应指标的 CAIcal [35] 以及对背景碱基组成的校正 [30]。密码子适应指数用高表达参考基因集给每个密码子打分，再根据基因所用的密码子给该基因打分 [33]。有效密码子数的范围是 20 到 61，可以对同义位点的 GC 含量作图 [34]。

### 24.7.3 分析

(1) 把在高表达基因中相对低表达基因富集的密码子定义为偏好密码子，并控制局部 GC 含量 [21, 24]。(2) 绘制偏好密码子频率与表达的关系 [22]。(3) 比较非偏好到偏好与偏好到非偏好突变的位点频率谱，并把不改变 GC 的变化与改变 GC 的变化分开，以免把 gBGC 误认为选择 [10]（图 24.4）。脚本 [`scripts/ch24_codon_usage_figures.py`](../scripts/ch24_codon_usage_figures.py) 计算选择–突变–漂变模型下偏好密码子的预期频率（图 24.2）。脚本 [`scripts/fig24_3_bulmer_equilibrium.py`](../scripts/fig24_3_bulmer_equilibrium.py) 绘出 Bulmer 平衡频率与标度选择的关系（图 24.3）。脚本 [`scripts/fig24_4_separating_forces.py`](../scripts/fig24_4_separating_forces.py) 绘出三种力量以及把它们分开的观察（图 24.4）。

### 24.7.4 什么结果会推翻理论

如果在大群体物种中，控制碱基组成和 gBGC 之后发现密码子偏好与表达或 tRNA 丰度之间没有关系，该理论将被推翻。

## 24.8 近年新发现（2015–2026）

### 24.8.1 非随机突变与密码子偏好

在 *Arabidopsis thaliana* 中，突变积累调查表明突变在不同基因组特征之间并不均匀。在 *A. thaliana* 参考种质经过 25 代单粒传代之后，Weng 等估计单倍体单核苷酸突变率为每位点每代 6.95 × 10⁻⁹（SE ± 2.68 × 10⁻¹⁰），在转座子和着丝粒区域升高，而插入缺失率为每位点每代 1.30 × 10⁻⁹（± 1.07 × 10⁻¹⁰） [37]。在 1694 个唯一单核苷酸突变中，389 个（23%）与 1001 Genomes 的双等位 SNPs 重合（其中 289 个即 17% 完全相同），329 个插入缺失中有 96 个（29%）与自然插入缺失重叠（其中 16 个即 5% 完全相同），显著高于预期，提示各位点之间的突变并不均匀 [37]。利用更大规模的 *A. thaliana* 突变调查，Monroe 等发现基因体内部的突变频率降低了一半，必需基因中降低了三分之二，表观基因组和物理特征解释了基因周围突变偏向超过 90% 的变异 [36]。基因周围观测到的突变频率预测了自然 *Arabidopsis* 种质中的多态性格局（r = 0.96），且受到更强纯化选择的基因具有更低的突变率 [36]。在更多类群中开展直接突变调查将有助于阐明 *A. thaliana* 之外是否也存在类似格局。

在三个物种中，Cano 等表明突变谱按比例影响蛋白质序列适应过程中固定的变化类型 [38]。Long 等表明，基因组 G + C 组成强烈受突变偏向驱动，但也受到直接选择和/或偏向基因转换的大幅修饰，四重简并位点上的 G + C 一致高于中性预期 [39]。尽管这些研究没有度量同义密码子上的翻译选择，但它们提示，假定不同基因间突变均匀可能会混淆密码子偏好分析。2011 年，Shah 和 Gilchrist 使用一个适用于拥有高通量表达数据集生物的框架，从对高效核糖体使用的选择、漂变和偏向突变出发，对 *Saccharomyces cerevisiae* 的密码子使用进行了建模 [40]。2015 年，Gilchrist 等引入了 ROC SEMPPR，这是一个仅从基因组数据估计密码子特异性突变偏向、翻译低效性和表达的贝叶斯群体遗传学模型；在 *S. cerevisiae* S288c 中，估计值与突变积累、基于 tRNA 的停顿和表达数据集高度相关，并表明对于特定氨基酸，高表达基因中的密码子使用仍可能在很大程度上受突变偏向驱动 [41]。2022 年，Shen 等报告 21 个酵母基因中大多数同义突变显著降低实验室适合度 [70]。Kruglyak 等回应说，实验设计并不支持这一结论 [71]；Shen 等随后在对突变体测序并用匹配对照重复实验之后，报告了进一步的测量 [72]。大多数同义突变在实验室中是否具有较大的适合度效应仍未解决，而这一答案本身并不能取代对密码子偏好的群体遗传学检验。

### 24.8.2 深度模型由序列预测表达

深度神经网络改进了直接由序列预测转录和翻译输出的能力。在大型哺乳动物基因组中，Kelley 等使用卷积神经网络仅从 DNA 序列预测细胞类型特异性的表观遗传和转录图谱，其变异预测结果与因果人类 eQTL 变异吻合良好 [44]。Agarwal 和 Shendure 表明，仅使用启动子序列和 mRNA 稳定性特征的卷积模型 Xpresso 分别解释了人类和小鼠稳态 mRNA 水平 59% 和 71% 的变异，且启动子近端的 CpG 二核苷酸强烈预测转录活性 [43]。Avsec 等整合了远至 100 kb 的序列上下文，构建了 Enformer，该模型改进了表达和变异效应预测，并由 DNA 序列预测了增强子–启动子相互作用 [42]。

其他模型针对非编码区而非编码序列。在 *Saccharomyces cerevisiae* 中，Cuperus 等用 50 万条随机的 50 核苷酸 5′ UTRs 训练卷积神经网络，根据 Kozak 组成、上游开放阅读框和二级结构预测蛋白表达 [45]。在人类中，Sample 等将 280,000 条随机化 5′ UTRs 的多聚核糖体分析与深度学习结合，预测了 35,212 条截短 5′ UTRs 和 3577 个自然变异的核糖体装载量 [46]。同样在 *Saccharomyces cerevisiae* 中，Vaishnav 等使用数百万条随机启动子序列学习序列到表达的模型，并研究调控演化 [48]。

有两条研究线索更直接地涉及编码序列。在来自从细菌到人类共 7 种模式生物的超过 20,000 个 mRNA 数据集中，Zrimec 等由 DNA 序列预测了高达 82% 的转录本水平变异，并提出编码区与非编码区的共同演化决定了表达水平 [47]。在蛋白质工程中，Outeiral 和 Deane 表明，在物种识别、转录本和蛋白丰度预测以及熔点估计等任务上，以密码子而非氨基酸训练的语言模型优于已发表的蛋白质语言模型，包括一些参数量多出 50 倍以上的模型 [50]。然而，在用两项观察性研究和五项深度扰动实验评估人类转录模型时，Karollus 等发现，尽管 Enformer 在很大程度上捕捉到了因果启动子决定因素，但这些模型未能捕捉到远端增强子的因果效应 [49]。这些研究都没有检验密码子使用上的选择，而跨编码和非编码序列的扰动实验将有助于阐明深度模型在多大程度上捕捉到了因果调控逻辑。

## 24.9 常见错误

- 不控制碱基组成就把密码子偏好当作选择的证据 [24, 30]。
- 分析以 GC 结尾的密码子时忽略 gBGC [10, 23]。
- 用同义位点估计突变率或 dN/dS 时假定它们是中性的 [28]。
- 在群体大小改变之后假定密码子使用处于平衡 [12]。

## 24.10 未解决的问题

### 24.10.1 是什么决定哪些密码子受偏好，为什么在动物中常常是以 C 和 T 结尾的密码子受偏好？

尽管密码子偏好反映了选择、突变和漂变之间的平衡 [8]，但哪些密码子成为偏好密码子的演化起源仍不清楚，特别是为什么即使在 gBGC 主导 AT↔GC 演化的情况下，动物中仍常常偏好以 C 和 T 结尾的密码子 [10]。全基因组比较表明，通过选择和/或偏向基因转换，四重简并位点上的 G + C 组成一致高于中性预期 [39]。跨多样动物谱系联合分析 tRNA 库、局部突变谱和 gBGC，可能有助于阐明是什么决定了偏好密码子的身份。

### 24.10.2 同义位点上有多少强选择？

在 *Drosophila melanogaster* 中的深度群体测序揭示了从弱到强不等的选择，偏好密码子中 10–20% 的同义位点受到强选择 [16]。在 *Saccharomyces cerevisiae* 中，整合翻译和群体遗传学的机制模型（2011 年使用表达数据 [40]，或 2015 年仅使用基因组数据 [41]）估计了密码子特异性的选择和突变参数，但强同义选择在其他类群中的普遍程度仍不确定。在有效群体大小不同的物种中开展深度多态性调查将有助于阐明强同义选择有多常见。

### 24.10.3 密码子通过翻译、mRNA 稳定性还是转录影响适合度？

密码子最优性是 mRNA 稳定性的主要决定因素 [18]，而在 *Neurospora* 中，密码子使用主要通过转录影响表达 [27]。密码子组成影响斑马鱼、*Xenopus*、小鼠和 *Drosophila* 中母源 mRNA 的清除，也影响人类组织中的表达 [52]。在人类细胞中，翻译以密码子依赖的方式影响 mRNA 稳定性 [51]，与不稳定性相关的密码子具有更长的 A 位点停留时间 [54]，而 GC3 和 GC 依赖的调控涉及 ILF2 和 ILF3 [55]，同时剪接促进富含 AT 的报告基因 mRNAs 的细胞质定位 [59]。在单个物种内联合度量这些机制将有助于阐明它们对适合度的相对贡献。

### 24.10.4 在长寿的多年生作物中，翻译选择有多强？

在 *Populus tremula* 中，同义选择很弱（4Nₑs = 0.720） [21]，而在葡萄（*Vitis vinifera*）中，最优密码子频率和选择方向统计量随表达升高，尽管 gBGC 更强 [22]。在 15 种真双子叶植物、4 种单子叶植物和 2 种苔藓中，中性力量同样似乎构成了大多数密码子偏好的基础，同时存在翻译选择和 mRNA 折叠选择的证据 [68]。覆盖更多长寿木本作物且把不改变 GC 与改变 GC 的多态性分开的群体基因组数据集，可能有助于阐明多年生植物中翻译选择有多强。

### 24.10.5 植物中翻译选择有多强？

翻译选择在植物中可以检测到，但其相对于突变偏向和 gBGC 的强度在不同谱系间仍不确定。在 *Arabidopsis thaliana* 中，密码子偏好与 tRNA 丰度和表达相符 [9]，并在五种 *Populus* 物种中独立于碱基组成与表达相关，其中 *P. tremula* 的 4Nₑs = 0.720 [21]。在 11 种被子植物中，最优密码子频率随表达升高，尽管 gBGC 强于选择 [22]，而且自交的 *A. thaliana* 和 *Capsella rubella* 中的选择弱于异交近缘种 [11]。在 15 种真双子叶植物、4 种单子叶植物和 2 种苔藓中，中性力量似乎构成了大多数密码子偏好的基础，同时存在翻译选择和 mRNA 折叠选择的证据 [68]。跨多样交配系统和分支联合分析多态性、表达和 tRNA，可能有助于解决植物中翻译选择有多强的问题。

### 24.10.6 密码子选择是否通过翻译速度影响蛋白折叠？

翻译错误诱导的错误折叠 [19] 和起始处较慢的斜坡 [20] 将密码子与蛋白质合成联系起来，但延伸速度在多大普遍程度上支配折叠仍未有定论。在酵母中，偏好密码子的翻译并不更快 [17]，而 2013 年 Pechmann 和 Frydman 在十种酵母中发现与多肽二级结构相关的保守最优和非最优密码子 [64]。直接延伸测定将密码子速度与 *Neurospora* 中的共翻译折叠及功能联系起来 [61]，并与 *Drosophila* 中的蛋白质结构及功能联系起来 [62]。同义变异改变了哺乳动物 gamma-B 晶状体蛋白的折叠和构象 [66]，并在 *in vivo* 条件下扰乱了单个必需酶的折叠，损害了生长 [65]，而密码子速度代理指标在原核基因组中与保守的折叠中间体相关 [63]。跨内源基因度量延伸和折叠将有助于阐明这一机制的普遍程度。

### 24.10.7 如何区分密码子偏好中突变与选择的贡献？

区分突变偏向、gBGC 和选择仍然困难，因为三者都会改变碱基组成。在细菌中，大部分种间变异似乎源于偏向突变 [13]，尽管突变一致偏向 AT [14]；在人类中，gBGC 解释了 70% 的变异 [23]，在动物中它主导 AT↔GC 突变 [10]。基因组 G + C 组成反映了受直接选择和/或偏向基因转换修饰的突变偏向 [39]。在 *Arabidopsis thaliana* 中，已有研究提示 *de novo* 突变分布不均 [37]，且在基因体和必需基因中发生较少 [36]。机制模型（2011 年的框架 [40] 和 ROC SEMPPR [41]）在 *Saccharomyces cerevisiae* 中估计了密码子特异性的突变和选择参数。将这类模型与跨类群的直接突变积累图谱以及不改变 GC 的多态性谱结合，可能有助于解决每种力量的贡献问题。

## 图

![图 24.1](../figures/ch24/published/clement2017_fig3.png)

**图 24.1.** 11 个所研究物种中最优密码子频率（FOP）与表达的关系。在每个物种中，基因按表达（基于 RPKM）分成大小相同的八类，并绘出每一类的平均 FOP 及其 95% 置信区间。原样转载自 Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLoS Genetics* 13:e1006799, Figure 3. https://doi.org/10.1371/journal.pgen.1006799。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 24.2](../figures/ch24/fig24_2_codon_selection.png)

**图 24.2.** (a) 按 Bulmer（1991）的选择–突变–漂变模型，双密码子氨基酸中偏好密码子的预期频率与相对表达水平的关系。突变为非偏好密码子的频率是反向突变的两倍，偏好密码子的优势为 s = 10⁻⁷ 乘以相对表达量。Fop = 1 / (1 + 2e^(−4Ne·s))；曲线对应 Ne = 10⁶、2 × 10⁵ 和 2 × 10⁴。虚线为突变预期值 1/3。这些数值只作示意。(b) 模型说明了什么。用 [`scripts/ch24_codon_usage_figures.py`](../scripts/ch24_codon_usage_figures.py) 生成；计算是确定性的。

![图 24.3](../figures/ch24/fig24_3_bulmer_equilibrium.png)

**图 24.3.** Bulmer 的偏好同义密码子平衡频率。(a) 单倍体平衡 P = v e^(2Ne s) / (v e^(2Ne s) + u) 与标度选择 2Ne s 的关系，突变偏向 u/v = 1、2 和 4。这里 u 是从偏好密码子到非偏好密码子的突变率，v 是反向突变率。虚线标出 2Ne s = 0，此时 P 等于突变预期 v/(u + v)。(b) 单倍体公式、二倍体半显性情形下用 4Ne s 替换 2Ne s，以及突变决定的下限。用 [`scripts/fig24_3_bulmer_equilibrium.py`](../scripts/fig24_3_bulmer_equilibrium.py) 生成；计算是确定性的。公式依据 [6]。

![图 24.4](../figures/ch24/fig24_4_separating_forces.png)

**图 24.4.** 区分突变偏向、翻译选择和 GC 偏向基因转换。(a) 改变同义密码子使用的三种力量。(b) 用来区分它们的观察：低表达基因给出突变下限，控制局部 GC 之后偏好密码子频率随表达升高，以及把不改变 GC 与改变 GC 的同义变化分开。用 [`scripts/fig24_4_separating_forces.py`](../scripts/fig24_4_separating_forces.py) 生成。这些区分依据 [10, 13, 22]。

## 参考文献

1. Grantham R, Gautier C, Gouy M, et al. (1980) Codon catalog usage and the genome hypothesis. *Nucleic Acids Research* 8:197. https://doi.org/10.1093/nar/8.1.197-c
2. Ikemura T (1981) Correlation between the abundance of Escherichia coli transfer RNAs and the occurrence of the respective codons in its protein genes: A proposal for a synonymous codon choice that is optimal for the E. coli translational system. *Journal of Molecular Biology* 151:389-409. https://doi.org/10.1016/0022-2836(81)90003-6
3. Ikemura T (1985) Codon usage and tRNA content in unicellular and multicellular organisms. *Molecular Biology and Evolution* 2:13-34. https://doi.org/10.1093/oxfordjournals.molbev.a040335
4. Sharp PM, Tuohy TMF, Mosurski KR (1986) Codon usage in yeast: cluster analysis clearly differentiates highly and lowly expressed genes. *Nucleic Acids Research* 14:5125-5143. https://doi.org/10.1093/nar/14.13.5125
5. Sharp PM, Li WH (1986) An evolutionary perspective on synonymous codon usage in unicellular organisms. *Journal of Molecular Evolution* 24:28-38. https://doi.org/10.1007/BF02099948
6. Bulmer M (1991) The selection-mutation-drift theory of synonymous codon usage. *Genetics* 129:897-907. https://doi.org/10.1093/genetics/129.3.897
7. Akashi H (1994) Synonymous codon usage in Drosophila melanogaster: natural selection and translational accuracy. *Genetics* 136:927-935. https://doi.org/10.1093/genetics/136.3.927
8. Hershberg R, Petrov DA (2008) Selection on Codon Bias. *Annual Review of Genetics* 42:287-299. https://doi.org/10.1146/annurev.genet.42.110807.091442
9. Wright SI, Yau CBK, Looseley M, et al. (2004) Effects of Gene Expression on Molecular Evolution in Arabidopsis thaliana and Arabidopsis lyrata. *Molecular Biology and Evolution* 21:1719-1726. https://doi.org/10.1093/molbev/msh191
10. Galtier N, Roux C, Rousselle M, et al. (2018) Codon Usage Bias in Animals: Disentangling the Effects of Natural Selection, Effective Population Size, and GC-Biased Gene Conversion. *Molecular Biology and Evolution* 35:1092-1103. https://doi.org/10.1093/molbev/msy015
11. Qiu S, Zeng K, Slotte T, et al. (2011) Reduced Efficacy of Natural Selection on Codon Usage Bias in Selfing Arabidopsis and Capsella Species. *Genome Biology and Evolution* 3:868-880. https://doi.org/10.1093/gbe/evr085
12. Zeng K, Charlesworth B (2009) Estimating Selection Intensity on Synonymous Codon Usage in a Nonequilibrium Population. *Genetics* 183:651-662. https://doi.org/10.1534/genetics.109.101782
13. Sharp PM, Emery LR, Zeng K (2010) Forces that influence the evolution of codon bias. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:1203-1212. https://doi.org/10.1098/rstb.2009.0305
14. Hershberg R, Petrov DA (2010) Evidence That Mutation Is Universally Biased towards AT in Bacteria. *PLoS Genetics* 6:e1001115. https://doi.org/10.1371/journal.pgen.1001115
15. dos Reis M (2004) Solving the riddle of codon usage preferences: a test for translational selection. *Nucleic Acids Research* 32:5036-5044. https://doi.org/10.1093/nar/gkh834
16. Machado HE, Lawrie DS, Petrov DA (2020) Pervasive Strong Selection at the Level of Codon Usage Bias in Drosophila melanogaster. *Genetics* 214:511-528. https://doi.org/10.1534/genetics.119.302542
17. Qian W, Yang JR, Pearson NM, et al. (2012) Balanced Codon Usage Optimizes Eukaryotic Translational Efficiency. *PLoS Genetics* 8:e1002603. https://doi.org/10.1371/journal.pgen.1002603
18. Presnyak V, Alhusaini N, Chen YH, et al. (2015) Codon Optimality Is a Major Determinant of mRNA Stability. *Cell* 160:1111-1124. https://doi.org/10.1016/j.cell.2015.02.029
19. Drummond DA, Wilke CO (2008) Mistranslation-Induced Protein Misfolding as a Dominant Constraint on Coding-Sequence Evolution. *Cell* 134:341-352. https://doi.org/10.1016/j.cell.2008.05.042
20. Tuller T, Carmi A, Vestsigian K, et al. (2010) An Evolutionarily Conserved Mechanism for Controlling the Efficiency of Protein Translation. *Cell* 141:344-354. https://doi.org/10.1016/j.cell.2010.03.031
21. Ingvarsson PK (2008) Molecular evolution of synonymous codon usage in Populus. *BMC Evolutionary Biology* 8:307. https://doi.org/10.1186/1471-2148-8-307
22. Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLOS Genetics* 13:e1006799. https://doi.org/10.1371/journal.pgen.1006799
23. Pouyet F, Mouchiroud D, Duret L, et al. (2017) Recombination, meiotic expression and human codon usage. *eLife* 6:e27344. https://doi.org/10.7554/eLife.27344
24. Wang HC, Hickey DA (2007) Rapid divergence of codon usage patterns within the rice genome. *BMC Evolutionary Biology* 7:S6. https://doi.org/10.1186/1471-2148-7-S1-S6
25. Muyle A, Serres-Giardi L, Ressayre A, et al. (2011) GC-Biased Gene Conversion and Selection Affect GC Content in the Oryza Genus (rice). *Molecular Biology and Evolution* 28:2695-2706. https://doi.org/10.1093/molbev/msr104
26. Kudla G, Murray AW, Tollervey D, et al. (2009) Coding-Sequence Determinants of Gene Expression in Escherichia coli. *Science* 324:255-258. https://doi.org/10.1126/science.1170160
27. Zhou Z, Dang Y, Zhou M, et al. (2016) Codon usage is an important determinant of gene expression levels largely through its effects on transcription. *Proceedings of the National Academy of Sciences* 113:E6117-E6125. https://doi.org/10.1073/pnas.1606724113
28. Chamary JV, Parmley JL, Hurst LD (2006) Hearing silence: non-neutral evolution at synonymous sites in mammals. *Nature Reviews Genetics* 7:98-108. https://doi.org/10.1038/nrg1770
29. Plotkin JB, Kudla G (2011) Synonymous but not the same: the causes and consequences of codon bias. *Nature Reviews Genetics* 12:32-42. https://doi.org/10.1038/nrg2899
30. Novembre JA (2002) Accounting for Background Nucleotide Composition When Measuring Codon Usage Bias. *Molecular Biology and Evolution* 19:1390-1394. https://doi.org/10.1093/oxfordjournals.molbev.a004201
31. Sun X, Yang Q, Xia X (2013) An Improved Implementation of Effective Number of Codons (Nc). *Molecular Biology and Evolution* 30:191-196. https://doi.org/10.1093/molbev/mss201
32. Jiang N, Yin D, Ou S, et al. (2026) Rapid GC content evolution in rice through GC-biased gene conversion and selection for translation efficiency. *Nature Communications* 17:8381. https://doi.org/10.1038/s41467-026-75279-z
33. Sharp PM, Li WH (1987) The codon adaptation index-a measure of directional synonymous codon usage bias, and its potential applications. *Nucleic Acids Research* 15:1281-1295. https://doi.org/10.1093/nar/15.3.1281
34. Wright F (1990) The ‘effective number of codons’ used in a gene. *Gene* 87:23-29. https://doi.org/10.1016/0378-1119(90)90491-9
35. Puigbò P, Bravo IG, Garcia-Vallve S (2008) CAIcal: A combined set of tools to assess codon usage adaptation. *Biology Direct* 3:38. https://doi.org/10.1186/1745-6150-3-38
[36] Monroe JG, Srikant T, Carbonell-Bejerano P, et al. (2022) Mutation bias reflects natural selection in Arabidopsis thaliana. *Nature* 602:101-105. https://doi.org/10.1038/s41586-021-04269-6
[37] Weng ML, Becker C, Hildebrandt J, et al. (2019) Fine-Grained Analysis of Spontaneous Mutation Spectrum and Frequency in Arabidopsis thaliana. *Genetics* 211:703-714. https://doi.org/10.1534/genetics.118.301721
[38] Cano AV, Rozhoňová H, Stoltzfus A, et al. (2022) Mutation bias shapes the spectrum of adaptive substitutions. *Proceedings of the National Academy of Sciences* 119:e2119720119. https://doi.org/10.1073/pnas.2119720119
[39] Long H, Sung W, Kucukyildirim S, et al. (2018) Evolutionary determinants of genome-wide nucleotide composition. *Nature Ecology & Evolution* 2:237-240. https://doi.org/10.1038/s41559-017-0425-y
[40] Shah P, Gilchrist MA (2011) Explaining complex codon usage patterns with selection for translational efficiency, mutation bias, and genetic drift. *Proceedings of the National Academy of Sciences* 108:10231-10236. https://doi.org/10.1073/pnas.1016719108
[41] Gilchrist MA, Chen WC, Shah P, et al. (2015) Estimating Gene Expression and Codon-Specific Translational Efficiencies, Mutation Biases, and Selection Coefficients from Genomic Data Alone ‡. *Genome Biology and Evolution* 7:1559-1579. https://doi.org/10.1093/gbe/evv087
[42] Avsec Ž, Agarwal V, Visentin D, et al. (2021) Effective gene expression prediction from sequence by integrating long-range interactions. *Nature Methods* 18:1196-1203. https://doi.org/10.1038/s41592-021-01252-x
[43] Agarwal V, Shendure J (2020) Predicting mRNA Abundance Directly from Genomic Sequence Using Deep Convolutional Neural Networks. *Cell Reports* 31:107663. https://doi.org/10.1016/j.celrep.2020.107663
[44] Kelley DR, Reshef YA, Bileschi M, et al. (2018) Sequential regulatory activity prediction across chromosomes with convolutional neural networks. *Genome Research* 28:739-750. https://doi.org/10.1101/gr.227819.117
[45] Cuperus JT, Groves B, Kuchina A, et al. (2017) Deep learning of the regulatory grammar of yeast 5′ untranslated regions from 500,000 random sequences. *Genome Research* 27:2015-2024. https://doi.org/10.1101/gr.224964.117
[46] Sample PJ, Wang B, Reid DW, et al. (2019) Human 5′ UTR design and variant effect prediction from a massively parallel translation assay. *Nature Biotechnology* 37:803-809. https://doi.org/10.1038/s41587-019-0164-5
[47] Zrimec J, Börlin CS, Buric F, et al. (2020) Deep learning suggests that gene expression is encoded in all parts of a co-evolving interacting gene regulatory structure. *Nature Communications* 11:6141. https://doi.org/10.1038/s41467-020-19921-4
[48] Vaishnav ED, de Boer CG, Molinet J, et al. (2022) The evolution, evolvability and engineering of gene regulatory DNA. *Nature* 603:455-463. https://doi.org/10.1038/s41586-022-04506-6
[49] Karollus A, Mauermeier T, Gagneur J (2023) Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. *Genome Biology* 24:56. https://doi.org/10.1186/s13059-023-02899-9
[50] Outeiral C, Deane CM (2024) Codon language embeddings provide strong signals for use in protein engineering. *Nature Machine Intelligence* 6:170-179. https://doi.org/10.1038/s42256-024-00791-0
[51] Wu Q, Medina SG, Kushawah G, et al. (2019) Translation affects mRNA stability in a codon-dependent manner in human cells. *eLife* 8:e45396. https://doi.org/10.7554/elife.45396
[52] Bazzini AA, del Viso F, Moreno‐Mateos MA, et al. (2016) Codon identity regulates mRNA stability and translation efficiency during the maternal‐to‐zygotic transition. *The EMBO Journal* 35:2087-2103. https://doi.org/10.15252/embj.201694699
[54] Narula A, Ellis J, Taliaferro JM, et al. (2019) Coding regions affect mRNA stability in human cells. *RNA* 25:1751-1764. https://doi.org/10.1261/rna.073239.119
[55] Hia F, Yang SF, Shichino Y, et al. (2019) Codon bias confers stability to human mRNAs. *The EMBO Reports* 20:e48220. https://doi.org/10.15252/embr.201948220
[56] Rudolph KLM, Schmitt BM, Villar D, et al. (2016) Codon-Driven Translational Efficiency Is Stable across Diverse Mammalian Cell States. *PLOS Genetics* 12:e1006024. https://doi.org/10.1371/journal.pgen.1006024
[57] Frumkin I, Lajoie MJ, Gregg CJ, et al. (2018) Codon usage of highly expressed genes affects proteome-wide translation efficiency. *Proceedings of the National Academy of Sciences* 115:E4940-E4949. https://doi.org/10.1073/pnas.1719375115
[58] Kelsic ED, Chung H, Cohen N, et al. (2016) RNA Structural Determinants of Optimal Codons Revealed by MAGE-Seq. *Cell Systems* 3:563-571.e6. https://doi.org/10.1016/j.cels.2016.11.004
[59] Mordstein C, Savisaar R, Young RS, et al. (2020) Codon Usage and Splicing Jointly Influence mRNA Localization. *Cell Systems* 10:351-362.e8. https://doi.org/10.1016/j.cels.2020.03.001
[61] Yu CH, Dang Y, Zhou Z, et al. (2015) Codon Usage Influences the Local Rate of Translation Elongation to Regulate Co-translational Protein Folding. *Molecular Cell* 59:744-754. https://doi.org/10.1016/j.molcel.2015.07.018
[62] Zhao F, Yu CH, Liu Y (2017) Codon usage regulates protein structure and function by affecting translation elongation speed in Drosophila cells. *Nucleic Acids Research* 45:8484-8492. https://doi.org/10.1093/nar/gkx501
[63] Jacobs WM, Shakhnovich EI (2017) Evidence of evolutionary selection for cotranslational folding. *Proceedings of the National Academy of Sciences* 114:11434-11439. https://doi.org/10.1073/pnas.1705772114
[64] Pechmann S, Frydman J (2013) Evolutionary conservation of codon optimality reveals hidden signatures of cotranslational folding. *Nature Structural & Molecular Biology* 20:237-243. https://doi.org/10.1038/nsmb.2466
[65] Walsh IM, Bowman MA, Soto Santarriaga IF, et al. (2020) Synonymous codon substitutions perturb cotranslational protein folding in vivo and impair cell fitness. *Proceedings of the National Academy of Sciences* 117:3528-3534. https://doi.org/10.1073/pnas.1907126117
[66] Buhr F, Jha S, Thommen M, et al. (2016) Synonymous Codons Direct Cotranslational Folding toward Different Protein Conformations. *Molecular Cell* 61:341-351. https://doi.org/10.1016/j.molcel.2016.01.008
[68] Camiolo S, Melito S, Porceddu A (2015) New insights into the interplay between codon bias determinants in plants. *DNA Research* 22:461-470. https://doi.org/10.1093/dnares/dsv027
[69] Akashi H (1995) Inferring weak selection from patterns of polymorphism and divergence at "silent" sites in Drosophila DNA. *Genetics* 139:1067-1076. https://doi.org/10.1093/genetics/139.2.1067
[70] Shen X, Song S, Li C, et al. (2022) Synonymous mutations in representative yeast genes are mostly strongly non-neutral. *Nature* 606:725-731. https://doi.org/10.1038/s41586-022-04823-w
[71] Kruglyak L, Beyer A, Bloom JS, et al. (2023) Insufficient evidence for non-neutrality of synonymous mutations. *Nature* 616:E8-E9. https://doi.org/10.1038/s41586-023-05865-4
[72] Shen X, Song S, Li C, et al. (2024) Further Evidence for Strong Nonneutrality of Yeast Synonymous Mutations. *Molecular Biology and Evolution* 41:msae224. https://doi.org/10.1093/molbev/msae224
