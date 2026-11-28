# 第 12b 章 渐变群、张力带与基因流屏障

**地位：渐变群作为数学描述已验证；张力带与屏障部分验证；强化部分验证。** 选择—迁移模型能够很好地描述等位基因频率梯度，经典杂交区中的渐变群宽度和连锁不平衡给出了合理的、间接的扩散与选择估计值，基因组数据支持物种边界具有半透性。张力带理论与多位点屏障模型建立在坚实的数学基础之上，但跨类群的扩散、选择与耦合（coupling）的野外估计仍然稀少，且未找到在葡萄中检验渐变群或张力带的研究。强化（reinforcement）在 *Drosophila* 中有比较证据支持，同域物种对在分化早期就出现了强烈的交配辨别，但作用于交配偏好的弱间接选择使其在理论上难以完成。

本仓库相关条目：[geographic-variation-clines](../../theories/geographic-variation-clines/THEORY.md)、[haldane-cline](../../theories/haldane-cline/THEORY.md)、[slatkin-cline-characteristic-length](../../theories/slatkin-cline-characteristic-length/THEORY.md)、[nagylaki-cline-existence](../../theories/nagylaki-cline-existence/THEORY.md)、[slatkin-maruyama-drift-in-a-cline](../../theories/slatkin-maruyama-drift-in-a-cline/THEORY.md)、[slatkin-two-locus-cline](../../theories/slatkin-two-locus-cline/THEORY.md)、[key-tension-zone](../../theories/key-tension-zone/THEORY.md)、[hybrid-zone-dynamics](../../theories/hybrid-zone-dynamics/THEORY.md)、[barton-multilocus-clines](../../theories/barton-multilocus-clines/THEORY.md)、[barton-bengtsson-gene-flow-barrier](../../theories/barton-bengtsson-gene-flow-barrier/THEORY.md)、[barton-hybrid-sink-barrier](../../theories/barton-hybrid-sink-barrier/THEORY.md)、[barton-de-cara-isolation-coupling](../../theories/barton-de-cara-isolation-coupling/THEORY.md)、[reinforcement](../../theories/reinforcement/THEORY.md)、[barton-turelli-1991-weak-indirect-preference](../../theories/barton-turelli-1991-weak-indirect-preference/THEORY.md)、[gavrilets-1997-dobzhansky-ridge-barrier](../../theories/gavrilets-1997-dobzhansky-ridge-barrier/THEORY.md)、[biological-species-concept](../../theories/biological-species-concept/THEORY.md)。

## 12b.1 内容与历史

渐变群是指等位基因频率或性状值沿地理梯度的平滑变化。J. B. S. Haldane 于 1948 年建立了渐变群的数学理论，表明在陡峭的生境边界处，等位基因频率梯度的斜率由局部选择与个体扩散距离之间的平衡决定 [1]。John Endler 于 1977 年扩展了这一观点，认为即使基因流持续存在，沿环境梯度也能形成陡峭的渐变群和邻域分化（parapatric），因此分化并不需要完全的地理隔离 [2]。“屏障”一词背后是 Ernst Mayr 的生物学物种概念：生物学物种彼此之间存在生殖隔离，这保护了其基因型的完整性，而物种范畴表示一个分类阶元 [3]。

20 世纪 70 年代，群体遗传学家将渐变群理论发展为定量框架。Montgomery Slatkin 定义了渐变群的特征长度，即由扩散距离除以选择强度的平方根所决定的空间尺度，低于该尺度时群体无法追踪环境变化 [4]。Thomas Nagylaki 推导了渐变群得以存在的条件，表明如果基因流相对于选择过强，群体会变为单态（monomorphic），而不是维持一个平缓的渐变群 [5]。Slatkin 与 Takeo Maruyama 表明，遗传漂变会使受选择维持的渐变群比确定性期望更平缓 [6]。Slatkin 还分析了受空间异质选择作用的两个位点，表明当重组率与选择强度相当或更小时，会积累显著的连锁不平衡，而连锁既可能减弱也可能增强对局部选择的响应 [7]。

另一条平行的研究路线考察了分化群体相遇时形成的狭窄杂交区。K. H. L. Key 于 1968 年引入“张力带”一词，用来描述 morabine 蝗虫的不同种族（race）相遇的狭窄区域；这些区域像半透膜一样，允许部分遗传变异通过而阻挡另一些，并可作为前沿向适应性较差的类型移动 [8]。Nicholas Barton 于 1979 年将此类区域的动力学形式化，表明它们由进入该区域的扩散与针对杂种的选择之间的平衡所维持 [9]。Barton 随后将该理论推广至多位点，表明结果取决于选择与重组的比值，且一组渐变群共同构成基因流屏障，当选择分散在众多位点上时屏障最强 [10]。他与 Bengt Olle Bengtsson 定量分析了杂交区在何种条件下会阻挡连锁的中性标记 [11]，并在同年表明，杂交区内部群体密度降低所形成的杂交汇（hybrid sink）会与物理屏障和连锁共同阻碍基因流 [12]。后来，Barton 与 Maria Angeles de Cara 表明，合子前与合子后不相容性的任意组合均可通过耦合建立起强烈的生殖隔离 [13]。

## 12b.2 预测

- **单基因座渐变群与特征长度。** 在两个生境的陡峭边界处，渐变群宽度大致与个体扩散距离除以选择强度的平方根成正比 [1, 14]。更强的选择或更短的扩散会产生更陡峭的渐变群（图 12b.2）。Slatkin 的特征长度设定了适应的最小空间尺度：如果环境斑块窄于这一长度，基因流会淹没局部选择，群体无法追踪生境变化 [4]。当基因流相对于选择过强时，渐变群不会仅仅变平，而是会消失，群体变为单态，除非杂合子的适合度高于两种纯合子 [5]。
- **多位点渐变群与耦合。** 当两个受选择位点彼此靠近、重组率与选择强度相当或更小时，沿渐变群会形成显著的连锁不平衡 [7]。当存在多个受选择位点时，结果取决于选择与重组的比值以及位点数量 [10]。当选择强于重组时，这些关联将各个渐变群拉在一起，这一过程称为耦合，每个位点上的有效选择接近全基因组的总选择；即使选择较弱，多位点渐变群也会呈现陡峭的中心阶跃，两侧伴有渐渗尾部 [10]。只有当杂种适合度显著降低、且受选择位点足够多以致大多数中性位点都紧邻某个受选择位点时，杂交区才能在基因组的大部分区域阻挡连锁的中性标记 [11]。
- **张力带与杂交汇。** 张力带由亲本类型向带内扩散与针对杂种的选择之间的平衡维持，而非由外部环境梯度维持 [9]。由于张力带不绑定于特定生境，它可因密度或扩散差异、或亲本类型间的选择不平衡而移动，并可能被天然屏障捕获 [8, 9]。针对杂种的选择还会降低带内群体密度，形成杂交汇 [12]。总基因流屏障是任何物理屏障、杂交汇的密度下降以及与受选择位点连锁三者的乘积（图 12b.3）[12]。
- **强化与上位性屏障。** 强化是指在两个群体相遇处，响应针对不适应杂种的选择而演化出更强的交配前隔离。Theodosius Dobzhansky 于 1940 年提出，隔离机制由自然选择构建，且主要沿群体间的地理边界发展 [15]。在 Dobzhansky 型上位性选择下，群体可以沿着高适合度基因型构成的脊线达到隔离，而无需跨越适合度低谷，甚至仅两个双等位基因位点就能对中性基因流建立极强的屏障 [16]。

## 12b.3 支持证据

- **跨基因组的半透性边界。** Richard Harrison 与 Erica Larson 综合了物种边界具有半透性的证据，表明基因交换因基因组区域而异，正如 Key 的半透膜比喻所暗示的那样 [8, 17]。早期证据来自杂交区上的差异渐渗，而 DNA 序列数据进一步强化了这一结论 [17]。
- **玉米与大刍草沿海拔渐变群的选择分选。** 植物中关于渐变群分选的检验来自墨西哥同域分布的栽培玉米（*Zea mays* ssp. *mays*）及其野生近缘种大刍草（*Z. mays* ssp. *mexicana*）[18]。Erin Calfee 及其同事发现，玉米中的 *mexicana* 祖先成分随海拔升高而增加（图 12.1）[18]。该祖先成分在低重组区和驯化基因附近减少，与针对渐渗的选择一致，而高海拔群体间共享的高渐渗峰则指向适应性渐渗 [18]。
- **同域条件下的早期交配前隔离。** Jerry Coyne 与 H. Allen Orr 汇总了 119 对 *Drosophila* 物种的遗传距离与生殖隔离数据 [19]。在同域物种对中，强烈的交配辨别远早于严重的合子后隔离出现，他们提出这一模式可能反映强化 [19]。
- **野外的渐变群宽度与扩散。** 在波兰克拉科夫附近的铃蟾 *Bombina bombina* 与 *B. variegata* 杂交区中，五个酶位点的渐变群位置重合，大部分变化发生在约 6 km 范围内，并伴有长渐渗尾部 [20]。Jacek Szymura 与 Barton 利用渐变群中心的连锁不平衡，估计扩散距离约为 0.9 km/√代，并得出结论认为该杂交区主要由分散在多个位点上的针对杂种的选择维持 [20]。在秘鲁的 *Heliconius* 蝴蝶中，James Mallet 及其同事将 8.5–13.4 km 的体色图案渐变群宽度与连锁不平衡结合，估计出扩散距离 σ（约 2.6–3.7 km）与选择强度 s（每位点约 0.23–0.25）（图 12b.1）[14]。这两项研究均为基于遗传样本的间接估计，而非直接追踪个体。
- **可能滞留于密度低谷的杂交区。** 秘鲁北部的 *Heliconius* 杂交区在 1985 年至 2012 年间保持了位置和形态不变，Neil Rosser 及其同事提出，安第斯山麓的极高降雨量可能构成群体密度低谷，从而将其捕获 [21]。在高山蝗虫 *Podisma pedestris* 中，滨海阿尔卑斯山的一条杂交区似乎自末次气候最适期之前就已存在；Richard Nichols 与 Godfrey Hewitt 发现的密度梯度能够解释其稳定位置，且渐变群在穿过不适宜生境时更为陡峭 [22]。

## 12b.4 反面证据与难点

- **遗传漂变模拟弱选择。** Slatkin 与 Maruyama 表明，遗传漂变会使受选择维持的渐变群比确定性期望更平缓（图 12b.2）[6]。当选择较弱时，相邻群体间的等位基因频率相关性类似于纯迁移—漂变过程，因此在弱选择下，局部适应可能难以与中性空间结构区分 [6]。
- **距离隔离产生类似渐变群的模式。** Patrick Meirmans 表明，距离隔离（图 14.2）会在层级群体结构检验和受选择位点扫描中产生大量假阳性，因此需要显式考虑空间的零模型 [23]。François Rousset 将成对分化对地理距离回归的方法，为距离隔离下的基因流提供了中性基线 [24]。
- **强基因流下渐变群可能消失。** 由于扩散相对于选择过大时渐变群会消失 [5]，未观测到渐变群并不能证明选择不存在。
- **弱间接选择阻碍强化。** Barton 与 Michael Turelli 发现，通过与受选择性状的连锁不平衡在交配偏好位点上产生的这种选择很弱，不太可能主导交配偏好的演化 [25]。

## 12b.5 地位与理由

**渐变群作为数学描述：已验证。** 将扩散、选择、特征长度、存在阈值与漂变联系起来的理论在数学上已充分确立 [1, 4, 5, 6]。在选择—扩散平衡下，*Bombina* 与 *Heliconius* 的渐变群宽度和连锁不平衡给出了合理的扩散与选择估计值 [14, 20]；这些是间接估计，而非独立检验。

**张力带与屏障：部分验证。** 半透性屏障、多位点耦合与杂交汇理论解释了为何渐渗在基因组各处不同 [8–12]，基因组研究支持大多数物种边界具有半透性 [17]。其位置可能由密度低谷或密度梯度维持的杂交区已在少数体系中被描述 [21, 22]。然而，将张力带与环境渐变群或中性距离隔离区分开来仍然困难 [23]，且很少有野生体系拥有不依赖于渐变群本身而独立获得的扩散、密度和多位点选择估计值。

**强化：部分验证。** *Drosophila* 中的比较证据符合 Dobzhansky 的预测 [15, 19]。与此同时，理论表明由连锁不平衡驱动的作用于偏好位点的选择较弱 [25]，因此除非不相容性发生耦合 [13] 或有直接选择辅助，否则强化可能停滞。

## 12b.6 植物、作物与葡萄

- **沿海拔分布的玉米与大刍草。** 同域玉米中 *mexicana* 祖先成分随海拔升高而上升，并在驯化基因附近减少，显示出半透性边界沿环境梯度对等位基因进行分选（图 12.1）[18]。
- **葡萄驯化不是渐变群。** Yang Dong 及其同事利用 3,525 份材料推断，葡萄约在 11,000 年前于西亚和高加索地区同时驯化，随后西亚栽培葡萄向欧洲扩散，并与古老的西方野生生态型发生渐渗 [26]。两个驯化起源并不构成单一的邻域渐变群，而这种渐渗表明生殖隔离不完全，并不意味着拟合了渐变群或张力带。由于野生葡萄与栽培葡萄可以杂交，按照 Mayr 的概念将它们视为两个生物学物种将属于阶元错误（rank error） [3]。
- **人为运输与无性繁殖打破渐变群假设。** 渐变群和张力带模型假设局部的自然扩散和有性生殖 [1, 4, 9]。人类将葡萄插条运送到远超任何局部特征长度的地方，无性繁殖又将相同的基因型传播到不同地区，因此葡萄酒产区的主成分分析图主要记录的是育种历史和克隆共享。葡萄园或苗圃既不是张力带，也不是杂交汇。
- **欧亚野生葡萄。** 未找到针对欧亚野生葡萄沿连续地理梯度开展渐变群或张力带研究的文献。

## 12b.7 用公开数据检验

- **数据。** 检验渐变群需要沿跨越假定生境边界或接触带的样线采集带有地理坐标的个体，并进行全基因组标记分型或测序。检验张力带还需要沿样线估计扩散距离与群体密度 [9, 12]。
- **工具。** 可在 R 中使用 HZAR 拟合渐变群中心与渐变群宽度，该软件通过马尔可夫链蒙特卡洛方法拟合经典的平衡渐变群模型 [27]。成对分化与地理距离的关系可用 Rousset 回归 [24] 及显式空间零模型 [23] 检验。连锁不平衡可用 PLINK 或 VCFtools 计算，局部祖先成分则可用第 12 章介绍的工具推断。
- **分析。** 首先，对每个位点拟合渐变群以估计渐变群中心和渐变群宽度，并将宽度与扩散距离除以选择强度的平方根进行比较 [1, 14]。其次，将每个位点与全基因组祖先成分渐变群比较，找出抵抗渐渗或比背景更自由跨越边界的位点 [17, 18]。第三，测量带中心非连锁位点间的连锁不平衡；它反映了亲本基因型向带内的扩散，与宽度结合即可估计扩散与选择 [14, 20]。脚本 `scripts/ch12b_clines_figures.py` 模拟了多种扩散与选择比值下的单基因座渐变群，包括有漂变和无漂变的情形（图 12b.2）。
- **什么会推翻该理论。** 如果在边界明确的生境处，通过直接测量（例如追踪个体）获得扩散和选择强度后，渐变群宽度反复大幅偏离扩散距离除以选择强度的平方根，渐变群理论将面临困境 [1, 14]。如果在杂种明显不适应的杂交区中，与陡峭渐变群位点紧密连锁的中性标记与非连锁标记一样自由跨越，屏障理论将面临困境 [11]。

## 12b.8 未解决的问题

- **张力带是长期稳定的，还是只是暂时停顿？** 理论表明，张力带可以移动，并可能被天然屏障或密度变化捕获 [9]，而秘鲁的 *Heliconius* 杂交区在 25 年间未发生移动 [21]。在气候与生境变迁的数千年尺度上，杂交区究竟多常被永久捕获、而非缓慢移动，仍不清楚。
- **多少个位点叠加才能形成全基因组屏障？** 只有当受选择位点在基因组上足够密集时，杂交区才能阻挡中性基因流 [11]。在野生基因组中测量屏障位点的数量、效应大小与排列方式仍然困难，尤其是在重组率沿染色体变化的情况下 [17, 18]。
- **强化在自然界中多常能够完成？** 强化是经常独立完成物种形成，还是需要与耦合的不相容性 [13] 或生态分化共同作用，目前尚未解决 [19, 25]。

## 12b.9 常见错误

- **将距离隔离或克隆拷贝误认为渐变群。** 仅凭中性的距离隔离就能产生平滑的等位基因频率变化 [23, 24]，而在一个地区种植单一克隆也会造成与扩散和选择无关的空间结构。
- **将苗圃杂交视为次级接触，或将单个位点等同于全基因组。** 育种苗圃中的人为杂交不是自然张力带或杂交汇。单个受选择位点（例如驯化性状）上的狭窄渐变群，并不意味着基因组其余部分面临屏障 [10, 11]。
- **将“张力带”用作“杂交区”的同义词。** 杂交区是指分化群体相遇并杂交的任何区域。张力带特指由进入该区域的扩散与针对杂种的选择之间的平衡所维持的杂交区 [8, 9]。

## 图

![图 12b.1](../figures/ch12b/fig12b_1_heliconius_cline_widths.png)

**图 12b.1.** 秘鲁北部 *Heliconius* 杂交区中的渐变群宽度与选择—扩散平衡，依据 Mallet 等（1990）[14] 报道的数值重绘。(a) *H. erato*（3 个位点，8.5–10.2 km）与 *H. melpomene*（4 个位点，11.7–13.4 km）体色图案位点报道的最小（实线）和最大（虚线）宽度的 S 形渐变群，绘于同一中心；未显示原始样本、渐变群中心及渐变群形状。宽度为最大斜率的倒数（点线切线）。(b) 宽度对 σ/√s 的关系，采用报道的估计值 σ ≈ 2.6 km、s ≈ 0.23（*H. erato*）和 σ ≈ 3.7 km、s ≈ 0.25（*H. melpomene*）。由于 σ 和 s 是结合这些宽度与连锁不平衡估计得到的，图 b 展示的是标度关系，而非独立检验。由 [`scripts/ch12b_clines_figures.py`](../scripts/ch12b_clines_figures.py) 生成。

![图 12b.2](../figures/ch12b/fig12b_2_simulated_clines.png)

**图 12b.2.** 81 个亚群的踏脚石模型中陡峭生境边界处的模拟渐变群，单倍体选择 s = 0.01 在一侧有利于等位基因 A、另一侧有利于 a，相邻亚群间存在迁移。(a) 三个扩散距离除以选择强度平方根（σ/√s）取值下的确定性平衡；宽度（最大斜率的倒数）从 3.5 增加到 5.9 再到 11.2 个亚群。(b) 加入漂变后的同一模型，每个亚群 10 个单倍体个体，σ/√s = 4 个亚群。单代（灰色）显示出位置游走的陡峭阶跃，而 20,000 代的均值（红色）比确定性渐变群（绿色虚线）更平缓，宽度为 8.7 个亚群，对照确定性宽度 5.9 个亚群。由 [`scripts/ch12b_clines_figures.py`](../scripts/ch12b_clines_figures.py) 生成，随机种子 20261126。

![图 12b.3](../figures/ch12b/fig12b_3_tension_zone_schematic.png)

**图 12b.3.** 位于密度低谷处的张力带示意图；曲线仅作示意，未对数据拟合。(a) 沿样线的群体密度，在带中心存在密度低谷。(b) 受选择屏障位点、与之紧密连锁的中性标记（保持陡峭阶跃）以及非连锁中性标记（通过重组脱离屏障并扩散）的等位基因频率。(c) Barton 描述的屏障组成部分 [9, 11, 12]。由 [`scripts/ch12b_clines_figures.py`](../scripts/ch12b_clines_figures.py) 生成。

## 参考文献

1. Haldane JBS (1948) The theory of a cline. *Journal of Genetics* 48:277-284. https://doi.org/10.1007/BF02986626
2. Endler JA (1977) Geographic Variation, Speciation, and Clines. Princeton University Press, Princeton. https://doi.org/10.2307/j.ctvx5wbdg
3. Mayr E (1996) What is a species, and what is not? *Philosophy of Science* 63:262-277. https://doi.org/10.1086/289912
4. Slatkin M (1973) Gene flow and selection in a cline. *Genetics* 75:733-756. https://doi.org/10.1093/genetics/75.4.733
5. Nagylaki T (1975) Conditions for the existence of clines. *Genetics* 80:595-615. https://doi.org/10.1093/genetics/80.3.595
6. Slatkin M, Maruyama T (1975) Genetic drift in a cline. *Genetics* 81:209-222. https://doi.org/10.1093/genetics/81.1.209
7. Slatkin M (1975) Gene flow and selection in a two-locus system. *Genetics* 81:787-802. https://doi.org/10.1093/genetics/81.4.787
8. Key KHL (1968) The concept of stasipatric speciation. *Systematic Zoology* 17:14-22. https://doi.org/10.1093/sysbio/17.1.14
9. Barton NH (1979) The dynamics of hybrid zones. *Heredity* 43:341-359. https://doi.org/10.1038/hdy.1979.87
10. Barton NH (1983) Multilocus clines. *Evolution* 37:454-471. https://doi.org/10.1111/j.1558-5646.1983.tb05563.x
11. Barton N, Bengtsson BO (1986) The barrier to genetic exchange between hybridising populations. *Heredity* 57:357-376. https://doi.org/10.1038/hdy.1986.135
12. Barton NH (1986) The effects of linkage and density-dependent regulation on gene flow. *Heredity* 57:415-426. https://doi.org/10.1038/hdy.1986.142
13. Barton NH, de Cara MAR (2009) The evolution of strong reproductive isolation. *Evolution* 63:1171-1190. https://doi.org/10.1111/j.1558-5646.2009.00622.x
14. Mallet J, Barton N, Lamas G, et al. (1990) Estimates of selection and gene flow from measures of cline width and linkage disequilibrium in *Heliconius* hybrid zones. *Genetics* 124:921-936. https://doi.org/10.1093/genetics/124.4.921
15. Dobzhansky T (1940) Speciation as a stage in evolutionary divergence. *The American Naturalist* 74:312-321. https://doi.org/10.1086/280899
16. Gavrilets S (1997) Hybrid zones with Dobzhansky-type epistatic selection. *Evolution* 51:1027-1035. https://doi.org/10.1111/j.1558-5646.1997.tb03949.x
17. Harrison RG, Larson EL (2014) Hybridization, introgression, and the nature of species boundaries. *Journal of Heredity* 105:795-809. https://doi.org/10.1093/jhered/esu033
18. Calfee E, Gates D, Lorant A, et al. (2021) Selective sorting of ancestral introgression in maize and teosinte along an elevational cline. *PLOS Genetics* 17:e1009810. https://doi.org/10.1371/journal.pgen.1009810
19. Coyne JA, Orr HA (1989) Patterns of speciation in *Drosophila*. *Evolution* 43:362-381. https://doi.org/10.1111/j.1558-5646.1989.tb04233.x
20. Szymura JM, Barton NH (1986) Genetic analysis of a hybrid zone between the fire-bellied toads, *Bombina bombina* and *B. variegata*, near Cracow in southern Poland. *Evolution* 40:1141-1159. https://doi.org/10.1111/j.1558-5646.1986.tb05740.x
21. Rosser N, Dasmahapatra KK, Mallet J (2014) Stable *Heliconius* butterfly hybrid zones are correlated with a local rainfall peak at the edge of the Amazon basin. *Evolution* 68:3470-3484. https://doi.org/10.1111/evo.12539
22. Nichols RA, Hewitt GM (1986) Population structure and the shape of a chromosomal cline between two races of *Podisma pedestris* (Orthoptera: Acrididae). *Biological Journal of the Linnean Society* 29:301-316. https://doi.org/10.1111/j.1095-8312.1986.tb00282.x
23. Meirmans PG (2012) The trouble with isolation by distance. *Molecular Ecology* 21:2839-2846. https://doi.org/10.1111/j.1365-294X.2012.05578.x
24. Rousset F (1997) Genetic differentiation and estimation of gene flow from F-statistics under isolation by distance. *Genetics* 145:1219-1228. https://doi.org/10.1093/genetics/145.4.1219
25. Barton NH, Turelli M (1991) Natural and sexual selection on many loci. *Genetics* 127:229-255. https://doi.org/10.1093/genetics/127.1.229
26. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
27. Derryberry EP, Derryberry GE, Maley JM, Brumfield RT (2014) HZAR: hybrid zone analysis using an R software package. *Molecular Ecology Resources* 14:652-663. https://doi.org/10.1111/1755-0998.12209
