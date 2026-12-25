# 第 24 章 密码子使用偏好

**地位：密码子使用由选择、突变和漂变之间的平衡决定，大群体中高表达基因受翻译选择，已验证；翻译选择在植物和其他小群体物种中是主要力量，部分验证。** 同义密码子的使用并不均等。在细菌、酵母和果蝇中，高表达基因偏向选用匹配高丰度 tRNA 的密码子；这种偏好的强弱随有效群体大小和生长速率变动，与选择–突变–漂变模型的预期相符。物种之间的差异大多源自突变偏向，而在哺乳动物和许多植物中，GC 偏向基因转换强烈左右了密码子使用。植物中可以检测到翻译选择，但通常很弱，在自交物种中更弱。

本仓库相关条目：[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)、[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[gc-biased-gene-conversion](../../theories/gc-biased-gene-conversion/THEORY.md)、[codon-usage-selection-mutation-drift](../../theories/codon-usage-selection-mutation-drift/THEORY.md)。

## 24.1 内容与历史

### 24.1.1 理论的陈述

Bulmer 将选择–突变–漂变理论形式化：有限群体中的密码子偏好源于选择与突变的平衡，高表达基因承受更强的高效翻译选择，偏好也更突出 [6]。在他的单倍体模型中，当突变相对于群体大小十分稀少时，偏好密码子的平衡频率为 P = v e^(2Ne s) / (v e^(2Ne s) + u)，其中 s 是非偏好密码子的选择劣势，u 是从偏好密码子到非偏好密码子的突变率，v 是反向突变率（图 24.3） [6]。二倍体情形结构相同。对具有半显性选择的二倍体，将 2Ne s 换成 4Ne s，同一表达式依然适用。该频率取决于比值 u/v 和 Ne s；一旦缺乏选择，P 便回落至突变预期 v/(u + v) [6]。

Akashi 在黑腹果蝇（*Drosophila melanogaster*）中发现，偏好密码子更常落在氨基酸保守的位点上，指向对翻译准确性的选择 [7]。同义位点由此受弱选择约束。密码子偏好正维持在选择、突变与漂变的平衡上 [8]。在这一模型下，偏好密码子的平衡频率取决于有效群体大小 Nₑ、选择优势 s 以及同义状态之间的突变率（图 24.2） [6]。基于群体遗传学的贝叶斯模型 ROC SEMPPR 仅凭基因组数据，便能按基因、按密码子剥离密码子特异性突变偏向与对抗翻译低效的选择 [41]。将其用于 *Saccharomyces cerevisiae* S288c 的结果显示，对特定氨基酸而言，高表达基因的密码子使用仍可能在很大程度上受突变偏向驱动，忽略突变偏向便可能误判最优密码子 [41]。

### 24.1.2 历史与关键论文

最早的密码子使用目录表明，同一基因组或近缘基因组中的基因会在同义密码子间作出一致选择；Grantham 等据此提出基因组假说，认为每个基因组自有一套选择密码子的系统 [1]。Ikemura 很快在大肠杆菌（*Escherichia coli*）中找到了分子对应：密码子频率与相应 tRNA 丰度相关，最优密码子的使用也紧随各基因产量变化 [2]。酵母中存在同样的表达相关。Ikemura 将 *E. coli* 与 *Saccharomyces cerevisiae* 在同义密码子选择上的差异，归因于两者同工 tRNA 群体的不同 [3]。酵母中的聚类分析把密码子偏好极端得多的高表达基因与低表达基因清晰分开 [4]，理论推导也表明，很小的选择差异便足以在部分基因中产生极端偏好 [5]。Sharp 和 Li 据此定义了密码子适应指数，按基因所用密码子与同物种高表达参考基因集的接近程度打分 [33]。Wright 则提出有效密码子数 Nc：每种氨基酸只用一个密码子时取 20，同义密码子均等使用时取 61，并建议把 Nc 对同义位点 GC 含量作图 [34]。

Bulmer 的群体遗传学模型 [6] 与 Akashi 在 *Drosophila melanogaster* 中对翻译准确性的检验 [7]，为同义位点上的弱选择搭起了定量框架 [8]。Akashi 继而比对果蝇沉默位点的多态性与分歧，将同义变化归入普遍存在的弱选择突变 [69]。这套框架随后得到系统梳理。Hershberg 和 Petrov 综述了选择、突变和漂变共同维持密码子偏好的证据，指出偏好密码子通常被翻译得更准确或更高效 [8]。Plotkin 和 Kudla 则综述了各类群中密码子偏好的成因与后果，涵盖超出翻译范围的同义突变效应 [29]。

2011 年，Shah 和 Gilchrist 将蛋白质翻译的嵌套模型与群体遗传学结合，定量估计了密码子特异性的突变率与延伸时间 [40]。在 *Saccharomyces cerevisiae* 中，他们的模型几乎完全凭借对高效核糖体使用的选择、遗传漂变和偏向突变，解释了基因水平上的密码子使用偏好变异，单基因内观测密码子计数与模型预测的相关性达到 0.96 [40]。这一思路很快走向纯序列推断。Gilchrist 等随后提出的 ROC SEMPPR 模型仅从基因组数据出发，便能同时估计基因表达以及密码子特异性的突变偏向和翻译低效性 [41]。

## 24.2 预测

### 24.2.1 表达

高表达基因理应使用更多偏好密码子（图 24.2） [4, 6]。由于密码子适应指数由高表达参考基因集的密码子构建而成，高分基因也应富集于高表达队列 [33]。对大肠杆菌高表达基因的重编码实验检验了另一种解读，提示其密码子偏好支撑着其余蛋白质组的翻译 [57]。哺乳动物给出了不同的参照。在人类和小鼠组织中，由密码子驱动的翻译效率在不同细胞状态下保持稳定 [56]。

### 24.2.2 与 tRNA 匹配

偏好密码子应匹配丰度最高的 tRNA [2, 9]。这种匹配牵动整个蛋白质组。改变大肠杆菌高表达基因的密码子偏好会波及其他基因的翻译，其影响取决于后者的密码子需求，提示这种偏好维系了其余蛋白质组的翻译完整性 [57]。

![图 24.5](../figures/ch24/fig24_5_codon_usage_trna_translation_selection.png)

**图 24.5. 密码子使用偏好：翻译选择与突变偏向及 gBGC 的权衡。** (a) 作用于同义密码子的翻译选择 [2, 3, 4, 7, 19]。两类基因的格局截然不同。高表达基因富集与高丰度氨酰 tRNA 匹配的偏好密码子，借此提高延伸速度与翻译准确性、减少错折叠蛋白并降低核糖体滞留占用（选择强度 s 更大）；低表达基因混用稀有、非偏好与常见密码子，对应 tRNA 丰度较低，易出现核糖体停顿与错配风险升高，在弱选择下由遗传漂变与突变主导。(b) 共同塑造观测同义密码子频率的进化力量平衡 [6, 8, 10, 13]。翻译选择（Ne·s，在高表达基因及大 Ne 物种中最强）与全基因组中性突变偏向（AT 对 GC）以及重组驱动的 GC 偏向基因转换（gBGC，在独立于翻译的情况下抬高高重组区 GC3）相互竞争。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [2, 3, 4, 6, 7, 8, 10, 13, 19]。

### 24.2.3 群体大小

有效群体越大，密码子选择越强。反过来，在小群体或自交群体中，同义位点所受选择理应减弱 [10, 11]。

### 24.2.4 多态性

从非偏好变为偏好密码子的突变，其分离频率应高于反向突变 [12, 13]。多态性与分歧的比值同样呈现不对称。在 *Drosophila simulans* 中，非偏好同义变化的多态性与分歧之比理应高于偏好变化 [69]。

### 24.2.5 突变决定下限

在低表达基因中，密码子使用应跟随突变偏向和碱基组成 [13, 14]。偏好越强，有效密码子数应越低。不过较低的 Nc 本身并不能指出究竟哪个密码子受偏好 [34]。

## 24.3 支持证据

### 24.3.1 微生物

在细菌中，受选择的密码子偏好强度与生长速率高度相关，多态位点上最优密码子的频率谱符合平衡模型；大肠杆菌的高表达基因持续受到强选择，低表达基因受到的选择则非常弱 [13]。跨基因组比较印证了同一逻辑。在 126 个基因组中，tRNA 基因冗余度和基因组大小共同决定翻译选择的作用程度 [15]。

### 24.3.2 动物

在果蝇中，选择青睐偏好密码子，突变偏向非偏好密码子，较短且表达较高的基因所受选择更强 [12]。Akashi 对比了偏好与非偏好同义变化的多态性和分歧：在 *D. simulans* 中，非偏好变化的多态性与分歧之比更高，对应选择估计值为 Nes = −2.3，中间 95% 区间为 −3.6 至 −1.3 [69]；*D. melanogaster* 则出现非偏好固定过量，表明该谱系同义位点上的选择较弱 [69]。深度群体测序还揭示出选择强度的宽幅分布，偏好密码子中 10–20% 的同义位点受到强选择 [16]。跨物种的格局直指群体规模。在 30 种动物中，对密码子使用的翻译选择在有效群体大的物种中有效，在有效群体小的物种中失效，与近中性理论的预期一致 [10]。

### 24.3.3 机制

在酵母中，偏好密码子的翻译速度并不快于非偏好密码子；按同源 tRNA 浓度成比例地使用密码子，才能优化翻译效率 [17]。除了翻译效率，密码子最优性也是 mRNA 稳定性的主要决定因素 [18]。Drummond 和 Wilke 在 *E. coli*、酵母、线虫、果蝇、小鼠和人类中发现，序列演化、密码子使用与 mRNA 水平之间存在跨类群保守的共变 [19]。分子模拟表明，对抗翻译错误所致错误折叠蛋白的选择足以产生这种共变，从而解释各类群中表达、密码子使用和演化速率之间的联动 [19]。基因起始处翻译较慢的“斜坡”则可能减少核糖体拥堵 [20]。这一机制并不限于单细胞生物。密码子组成塑造了斑马鱼、*Xenopus*、小鼠和果蝇中的母源 mRNA 清除，也左右不同人类组织中的表达 [52]；在人类细胞中，翻译同样以密码子依赖的方式影响 mRNA 稳定性 [51]。

### 24.3.4 植物

在拟南芥中，密码子偏好与同工 tRNA 的相对丰度相符，并与基因表达相关 [9]。五种杨属（*Populus*）物种的密码子偏好同样随表达变化，且独立于碱基组成 [21]。在 11 种被子植物的群体转录组中，全部 11 个物种的最优密码子频率均随表达升高（图 24.1） [22]。但植物中的底色仍偏中性。对 15 种真双子叶植物、4 种单子叶植物和 2 种苔藓的调查显示，中性力量构成了大多数密码子偏好的基础，其间也存在对最优翻译效率和 mRNA 折叠的选择证据 [68]。

## 24.4 反面证据与难点

### 24.4.1 物种之间的突变

细菌物种之间的密码子使用差异大多源自突变偏向 [13]。但突变无法独自解释全部组成。细菌突变一致偏向 AT，因此各细菌基因组的 GC 含量不可能单由突变塑造 [14]。放眼更广的类群，基因组 G + C 组成虽强烈受突变偏向驱动，也经受直接选择和/或偏向基因转换的大幅修饰，四重简并位点上的 G + C 水平一致高于中性预期 [39]。

### 24.4.2 哺乳动物中的 gBGC

在人类基因组中，tRNA 丰度并不主导同义密码子使用；重组经由 GC 偏向基因转换造成的大尺度 GC 变化才是主因，单这一项便解释了基因间 70% 的变异 [23]。这一机制在动物界颇具普遍性。在一般动物中，gBGC 同样是决定 AT↔GC 突变命运的主要力量 [10]。Plotkin 和 Kudla 指出，同义突变在所有类群中都影响细胞过程，因此考察哺乳动物密码子使用与 GC 含量的相关时，必须将翻译选择与 gBGC 等其他力量一并对照（图 24.4） [10, 23, 29]。

### 24.4.3 植物中的 gBGC

在上述 11 种被子植物中，同义位点上的 gBGC 普遍存在，且强度盖过选择 [22]。水稻基因间密码子使用的差异与 GC 含量高度相关，反映出部分基因 GC 含量的快速攀升 [24]。在禾本科中，两种力量更难剥离。那里大多数偏好密码子以 G 或 C 结尾，使翻译选择与 gBGC 彼此混淆 [25]。

### 24.4.4 同义位点的其他效应

在大肠杆菌的一组同义 GFP 变体中，密码子偏好与表达并不相关，核糖体结合位点附近的 mRNA 折叠解释了蛋白水平一半以上的变异 [26]。在脉孢菌（*Neurospora*）中，密码子使用主要通过转录影响基因表达 [27]；在哺乳动物中，部分同义突变则牵动剪接或 mRNA 稳定性 [28]。同义突变影响许多细胞过程，翻译只是其中之一 [29]。RNA 构象同样敏感。大肠杆菌 *infA* 中远离起始处的密码子突变，只要破坏天然 5′ RNA 构象就是有害的 [58]。在人类报告基因中，剪接则推动了富含 AT 同义变体的表达，部分途径在于促进细胞质 mRNA 定位 [59]。

Shen 等在 21 个内源基因中构建了 8341 个酵母突变体，并报告 75.9% 的同义突变相对于野生型显著降低适合度，其适合度效应分布与非同义突变相近 [70]。这一结论很快遭遇方法学质疑。Kruglyak 等认为所报告的数据不足以支撑该论断，指出每个编辑背景缺少匹配的野生型对照、分析将技术重复当作生物学重复，且核对实验缺少生物学重复 [71]。Shen 等随后对构建的突变体进行测序，未检出 CRISPR/Cas9 脱靶编辑，并报告在补做批评者提出的实验后，大多数同义突变仍然强烈非中性 [72]。这类量级的实验室适合度效应即便成立，也与自然群体中密码子偏好的群体遗传学格局属于两项独立主张。

### 24.4.5 测量

密码子偏好指数易受背景碱基组成干扰，原始的有效密码子数也有若干已知问题 [30, 31]。密码子适应指数则取决于参考基因集。其打分结果随用来赋分的高表达参考基因集而变 [33]。有效密码子数仅衡量同义密码子使用有多不均等，无法指明哪个密码子受偏好；把 Nc 对同义 GC 含量作图，方能看出偏好是否超出组成预期 [34]。

## 24.5 地位与理由

### 24.5.1 地位标签及其理由

**大群体中的选择–突变–漂变平衡与翻译选择：已验证。翻译选择在植物和小群体中是主要力量：部分验证。** 在微生物和果蝇中，密码子偏好随表达、tRNA 丰度和群体大小而变，多态性数据证实选择仍在进行 [10, 12, 13, 16, 69]。跨物种及大基因组的情形却截然不同。物种间的大部分差异由突变偏向解释 [13]，人类的密码子使用主要由 gBGC 解释 [23]，植物中虽能检出选择，gBGC 的力量却强于选择 [21, 22]。至于 21 个酵母基因中多数同义突变具强烈有害效应的实验室报告，其实验依据尚存争议 [70, 71, 72]，该争论与密码子偏好承受弱选择的群体遗传学证据是分开的。

### 24.5.2 什么结果会改变判断

当前的评级反映了实证上的分化。对密码子偏好的选择在细菌中随表达和生长速率变动 [13]，在果蝇中强度从弱到强不等 [16]，在有效群体大的动物物种中切实有效 [10]；而 gBGC 解释了人类基因间 70% 的变异 [23]，在 11 种被子植物中也强于选择 [22]。若在控制碱基组成、gBGC、mRNA 折叠和转录效应之后，大群体物种高表达基因中的偏好密码子过量随之消失，大群体的已验证判断将被削弱。相反，若将不改变 GC 与改变 GC 的多态性分开分析后，发现翻译选择在多样的谱系中占据主导，针对植物和小群体的部分验证判断可能转向已验证；如果在去除 gBGC 和局部突变偏向后选择实则微不足道，则可能转向被否定。

## 24.6 植物、作物与葡萄

### 24.6.1 植物中的弱选择

在杨属中，五个物种共同偏好 18 种氨基酸的 25 个密码子；*P. tremula* 中同义密码子所受选择的最大似然估计为 4Nₑs = 0.720，落在弱选择范围 [21]。大范围跨类群比较指向类似结论。对 15 种真双子叶植物、4 种单子叶植物和 2 种苔藓的分析显示，中性力量构成了大多数密码子偏好的基础，同时存在翻译选择和 mRNA 折叠选择的证据，而单子叶植物较双子叶植物表现出更低的背景组成偏好与更高的整体密码子偏好 [68]。

### 24.6.2 自交

自交系统中的同义选择明显衰减。在自交的拟南芥和 *Capsella rubella* 中，同义密码子所受的选择显著弱于其异交近缘种，而且这一差异不能完全归因于突变偏向或偏向基因转换 [11]。

### 24.6.3 禾本科与水稻

水稻的密码子使用高度不均一，并随 GC 含量变化 [24]。在稻属中，表达与密码子第三位 GC 含量正相关，提示针对以 G 或 C 结尾密码子的选择与 gBGC 同时存在 [25]。两种力量在此紧密叠加。水稻编码区的 GC 含量同时受重组与富含 GC 密码子选择的影响，后者与高翻译效率相关 [32]。

### 24.6.4 葡萄

在葡萄（*Vitis vinifera*）中，最优密码子频率随表达升高（图 24.1），非偏好到偏好变化的选择方向统计量也与表达显著相关 [22]。多年生作物里也能检出信号。葡萄正是能检测到翻译选择的多年生作物之一，尽管 gBGC 仍是更强的力量 [22]。

## 24.7 用公开数据检验

### 24.7.1 数据

公开数据库已能满足检验所需。具体需要单个物种的编码序列与表达数据（例如以 RPKM 表示的 RNA-seq） [22]、带外类群的群体多态性数据 [10, 12]，以及基因组中的 tRNA 基因数 [15]。

### 24.7.2 工具

度量密码子偏好的主要工具包括密码子适应指数 [33]、有效密码子数 [34] 及其改进实现 [31]，此外还有计算密码子适应指标的 CAIcal [35] 与背景碱基组成校正方法 [30]。两种常用指数各有分工。密码子适应指数先依托高表达参考基因集给每个密码子打分，再据基因所用密码子给基因赋分 [33]；有效密码子数取值介于 20 与 61 之间，可对同义位点的 GC 含量作图 [34]。

### 24.7.3 分析

(1) 在控制局部 GC 含量的前提下，把高表达基因中相对低表达基因富集的密码子界定为偏好密码子 [21, 24]。(2) 绘制偏好密码子频率与表达的关系 [22]。(3) 比较非偏好到偏好与偏好到非偏好突变的位点频率谱，并把不改变 GC 的变化与改变 GC 的变化分开，以免把 gBGC 误认为选择 [10]（图 24.4）。对应图示均可直接复现。脚本 [`scripts/ch24_codon_usage_figures.py`](../scripts/ch24_codon_usage_figures.py) 计算选择–突变–漂变模型下偏好密码子的预期频率（图 24.2）；脚本 [`scripts/fig24_3_bulmer_equilibrium.py`](../scripts/fig24_3_bulmer_equilibrium.py) 绘出 Bulmer 平衡频率与标度选择的关系（图 24.3）；脚本 [`scripts/fig24_4_separating_forces.py`](../scripts/fig24_4_separating_forces.py) 绘出三种力量以及把它们分开的观察（图 24.4）。

### 24.7.4 什么结果会推翻理论

这套理论有明确的证伪标准。若在大群体物种中，控制碱基组成和 gBGC 之后，密码子偏好与表达或 tRNA 丰度之间不再存在关系，该理论将被推翻。

## 24.8 近年新发现（2015–2026）

### 24.8.1 非随机突变与密码子偏好

*Arabidopsis thaliana* 的突变积累调查表明，突变在不同基因组特征间并不均匀。*A. thaliana* 参考种质经 25 代单粒传代后，Weng 等估计单倍体单核苷酸突变率为每位点每代 6.95 × 10⁻⁹（SE ± 2.68 × 10⁻¹⁰），在转座子和着丝粒区域升高；插入缺失率为每位点每代 1.30 × 10⁻⁹（± 1.07 × 10⁻¹⁰） [37]。在 1694 个唯一单核苷酸突变中，389 个（23%）与 1001 Genomes 的双等位 SNPs 重合（其中 289 个即 17% 完全相同），329 个插入缺失中有 96 个（29%）与自然插入缺失重叠（其中 16 个即 5% 完全相同），显著高于预期，提示各位点之间的突变并不均匀 [37]。借助更大规模的 *A. thaliana* 突变调查，Monroe 等发现基因体内部的突变频率降低了一半，必需基因中降低了三分之二，表观基因组和物理特征解释了基因周围突变偏向超过 90% 的变异 [36]。基因周围观测到的突变频率能够预测自然 *Arabidopsis* 种质中的多态性格局（r = 0.96），受到更强纯化选择的基因也具有更低的突变率 [36]。这一格局是否普遍？*A. thaliana* 之外的类群是否同样如此，还有待更多直接突变调查给出检验。

在三个物种中，Cano 等表明突变谱会按比例塑造蛋白质序列适应过程中固定的变化类型 [38]。Long 等则发现，基因组 G + C 组成虽强烈受突变偏向驱动，也受到直接选择和/或偏向基因转换的大幅修饰，四重简并位点上的 G + C 一致高于中性预期 [39]。这些研究并未直接度量同义密码子上的翻译选择，但它们提示，假定基因间突变均匀极易混淆密码子偏好分析。机制建模则尝试直接拆解参数。2011 年，Shah 和 Gilchrist 借助适用于高通量表达数据集生物的框架，从对高效核糖体使用的选择、漂变和偏向突变出发，对 *Saccharomyces cerevisiae* 的密码子使用作了建模 [40]。2015 年，Gilchrist 等引入贝叶斯群体遗传学模型 ROC SEMPPR，仅凭基因组数据即可估计密码子特异性的突变偏向、翻译低效性与表达水平；在 *S. cerevisiae* S288c 中，其估计值与突变积累、基于 tRNA 的停顿及表达数据集高度相关，并揭示对特定氨基酸而言，高表达基因中的密码子使用仍可能在很大程度上受突变偏向驱动 [41]。

2022 年，Shen 等报告 21 个酵母基因中大多数同义突变显著压低实验室适合度 [70]。Kruglyak 等随即回应，指出实验设计不足以支撑该结论 [71]；Shen 等随后对突变体测序并用匹配对照重做实验，报告了进一步测量 [72]。争论至今悬而未决。无论多数同义突变在实验室中是否真有较大的适合度效应，这一答案本身都不能取代对密码子偏好的群体遗传学检验。

### 24.8.2 深度模型由序列预测表达

深度神经网络改进了直接由序列预测转录和翻译输出的能力。在大型哺乳动物基因组中，Kelley 等用卷积神经网络仅凭 DNA 序列预测细胞类型特异性的表观遗传与转录图谱，其变异预测结果与因果人类 eQTL 变异吻合良好 [44]。Agarwal 和 Shendure 的卷积模型 Xpresso 仅依靠启动子序列和 mRNA 稳定性特征，便分别解释了人类和小鼠稳态 mRNA 水平 59% 和 71% 的变异，启动子近端的 CpG 二核苷酸对转录活性预测力很强 [43]。序列上下文还在不断延展。Avsec 等整合远至 100 kb 的序列上下文构建了 Enformer，既改进了表达和变异效应预测，又由 DNA 序列预测了增强子–启动子相互作用 [42]。

另有一批模型只针对非编码区。在 *Saccharomyces cerevisiae* 中，Cuperus 等用 50 万条随机的 50 核苷酸 5′ UTRs 训练卷积神经网络，依据 Kozak 组成、上游开放阅读框和二级结构预测蛋白表达 [45]。在人类中，Sample 等将 280,000 条随机化 5′ UTRs 的多聚核糖体分析与深度学习结合，预测了 35,212 条截短 5′ UTRs 和 3577 个自然变异的核糖体装载量 [46]。同样在 *Saccharomyces cerevisiae* 中，Vaishnav 等利用数百万条随机启动子序列学习序列到表达的模型，借以研究调控演化 [48]。

两条研究线索更直接地触及编码序列。在来自从细菌到人类共 7 种模式生物的超过 20,000 个 mRNA 数据集中，Zrimec 等由 DNA 序列预测了高达 82% 的转录本水平变异，并提出编码区与非编码区的共同演化决定了表达水平 [47]。在蛋白质工程中，Outeiral 和 Deane 表明，在物种识别、转录本和蛋白丰度预测以及熔点估计等任务上，以密码子取代氨基酸训练的语言模型优于已发表的蛋白质语言模型，其中不乏参数量多出 50 倍以上的模型 [50]。然而，预测准确不等于因果成立。Karollus 等用两项观察性研究和五项深度扰动实验评估人类转录模型后发现，Enformer 虽在很大程度上捕捉到了因果启动子决定因素，却未能捕捉远端增强子的因果效应 [49]。上述研究都未检验密码子使用上的选择；深度模型究竟在多大程度上学到了因果调控逻辑，仍有待横跨编码和非编码序列的扰动实验作答。

## 24.9 常见错误

密码子偏好分析常犯四类错误。其一，不控制碱基组成便把密码子偏好当作选择证据 [24, 30]。其二，分析以 GC 结尾的密码子时忽略 gBGC [10, 23]。其三，用同义位点估计突变率或 dN/dS 时假定它们是中性的 [28]。其四，在群体大小改变之后仍假定密码子使用处于平衡 [12]。

## 24.10 未解决的问题

### 24.10.1 是什么决定哪些密码子受偏好，为什么在动物中常常是以 C 和 T 结尾的密码子受偏好？

密码子偏好固然反映选择、突变与漂变之间的平衡 [8]，但哪些密码子能脱颖而出成为偏好密码子，其演化起源仍不明朗；尤其令人费解的是，即便在 gBGC 主导 AT↔GC 演化的情况下，动物中仍常偏好以 C 和 T 结尾的密码子 [10]。全基因组尺度上另有反差。跨物种比较显示，经由选择和/或偏向基因转换，四重简并位点上的 G + C 组成一致高于中性预期 [39]。要弄清偏好密码子身份的决定因素，需要在多样的动物谱系中将 tRNA 库、局部突变谱与 gBGC 联合起来分析。

### 24.10.2 同义位点上有多少强选择？

对 *Drosophila melanogaster* 的深度群体测序检出了从弱到强不等的选择，其中偏好密码子内 10–20% 的同义位点承受强选择 [16]。在 *Saccharomyces cerevisiae* 中，结合翻译与群体遗传学的机制模型（2011 年借助表达数据 [40]，2015 年仅凭基因组数据 [41]）已估算出密码子特异性的选择与突变参数。其他类群的情形却尚不明朗。跨越不同有效群体大小的物种开展深度多态性调查，才能摸清强同义选择究竟有多常见。

### 24.10.3 密码子通过翻译、mRNA 稳定性还是转录影响适合度？

密码子最优性是 mRNA 稳定性的主要决定因素 [18]，在 *Neurospora* 中，密码子使用却主要经由转录调节表达 [27]。在动物发育与组织分化中，密码子组成既塑造斑马鱼、*Xenopus*、小鼠和 *Drosophila* 的母源 mRNA 清除，也影响人类组织中的表达 [52]。分子细节比这更复杂。在人类细胞中，翻译以密码子依赖的方式影响 mRNA 稳定性 [51]，与不稳定性相关的密码子具有更长的 A 位点停留时间 [54]；GC3 与 GC 依赖的调控牵涉 ILF2 和 ILF3 [55]，剪接则促进富含 AT 的报告基因 mRNAs 定位于细胞质 [59]。这些途径对适合度的相对贡献，还需在单一物种内同步度量才能拆开。

### 24.10.4 在长寿的多年生作物中，翻译选择有多强？

在 *Populus tremula* 中，同义选择很弱（4Nₑs = 0.720） [21]；而在葡萄（*Vitis vinifera*）中，最优密码子频率与选择方向统计量随表达升高，尽管 gBGC 的作用更强 [22]。更大范围的植物比较同样印证了中性底色：在 15 种真双子叶植物、4 种单子叶植物和 2 种苔藓中，中性力量构成大多数密码子偏好的基础，同时伴随翻译选择与 mRNA 折叠选择的证据 [68]。但木本物种的抽样仍然偏少。要界定多年生植物中翻译选择的真实强度，亟需覆盖更多长寿木本作物、并将不改变 GC 与改变 GC 的多态性分开分析的群体基因组数据。

### 24.10.5 植物中翻译选择有多强？

翻译选择在植物中可以检出，但其相对于突变偏向与 gBGC 的分量在不同谱系间依然不确定。在 *Arabidopsis thaliana* 中，密码子偏好与 tRNA 丰度和表达相符 [9]，并在五种 *Populus* 物种中独立于碱基组成与表达相关，其中 *P. tremula* 的 4Nₑs = 0.720 [21]。在 11 种被子植物中，最优密码子频率随表达上升，尽管 gBGC 强于选择 [22]，自交的 *A. thaliana* 与 *Capsella rubella* 所受选择也弱于异交近缘种 [11]。对 15 种真双子叶植物、4 种单子叶植物和 2 种苔藓的调查同样表明，大多数密码子偏好建立在中性力量之上，并留有翻译选择与 mRNA 折叠选择的迹象 [68]。各分支间的落差仍未厘清。跨多样交配系统与演化分支联合分析多态性、表达与 tRNA，才能正面回答植物中翻译选择究竟有多强。

### 24.10.6 密码子选择是否通过翻译速度影响蛋白折叠？

翻译错误诱导的错误折叠 [19] 与起始处较慢的斜坡 [20] 把密码子和蛋白质合成连在了一起，但延伸速度究竟在多大范围内支配折叠，目前仍无定论。在酵母中，偏好密码子的翻译并不更快 [17]；然而 2013 年 Pechmann 和 Frydman 在十种酵母里发现了与多肽二级结构相关的保守最优及非最优密码子 [64]。直接延伸测定进一步把密码子速度与 *Neurospora* 中的共翻译折叠及功能联系起来 [61]，也在 *Drosophila* 中将其与蛋白质结构及功能挂钩 [62]。实验扰动提供了更直接的证据。同义变异改变了哺乳动物 gamma-B 晶状体蛋白的折叠和构象 [66]，并在 *in vivo* 条件下扰乱单个必需酶的折叠、损害细胞生长 [65]；原核基因组中，密码子速度代理指标亦与保守的折叠中间体相关 [63]。这一机制究竟有多普遍，仍有待跨内源基因同步测定延伸速率与折叠状态来检验。

### 24.10.7 如何区分密码子偏好中突变与选择的贡献？

区分突变偏向、gBGC 和选择的各自贡献依然棘手。三者都会改变碱基组成。细菌的种间差异多半指向偏向突变 [13]，尽管其突变一致偏向 AT [14]；在人类中，gBGC 解释了 70% 的变异 [23]，在动物中也主导着 AT↔GC 突变 [10]。基因组 G + C 组成正体现出突变偏向在直接选择和/或偏向基因转换修饰下的结果 [39]。*Arabidopsis thaliana* 的发现又添一层复杂性：*de novo* 突变本就分布不均 [37]，且在基因体与必需基因中发生较少 [36]。机制模型（2011 年的框架 [40] 与 ROC SEMPPR [41]）已在 *Saccharomyces cerevisiae* 中估计出密码子特异性的突变和选择参数。把这类模型与跨类群的直接突变积累图谱以及不改变 GC 的多态性谱结合起来，方有望把几种力量的贡献真正切分开。

## 图

![图 24.1](../figures/ch24/published/clement2017_fig3.png)

**图 24.1.** 11 个所研究物种中最优密码子频率（FOP）与表达的关系。各物种的基因均分为八类。分组依据为基于 RPKM 的表达水平，图中绘出每一类的平均 FOP 及其 95% 置信区间。原样转载自 Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLoS Genetics* 13:e1006799, Figure 3. https://doi.org/10.1371/journal.pgen.1006799。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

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
