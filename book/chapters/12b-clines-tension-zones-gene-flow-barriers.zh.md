# 第 12b 章 渐变群、张力带与基因流屏障

**地位：渐变群作为数学描述已验证；张力带与屏障部分验证；强化部分验证。** 选择—迁移模型能够很好地描述等位基因频率梯度，经典杂交区中的渐变群宽度和连锁不平衡给出了合理的、间接的扩散与选择估计值，基因组数据支持物种边界具有半透性。张力带理论与多位点屏障模型建立在坚实的数学基础之上，但跨类群的扩散、选择与耦合的野外估计仍然稀少，且未找到在葡萄中检验渐变群或张力带的研究。强化在 *Drosophila* 中有比较证据支持，同域物种对在分化早期就出现了强烈的交配辨别，但作用于交配偏好的弱间接选择使其在理论上难以完成。

本仓库相关条目：[geographic-variation-clines](../../theories/geographic-variation-clines/THEORY.md)、[haldane-cline](../../theories/haldane-cline/THEORY.md)、[slatkin-cline-characteristic-length](../../theories/slatkin-cline-characteristic-length/THEORY.md)、[nagylaki-cline-existence](../../theories/nagylaki-cline-existence/THEORY.md)、[slatkin-maruyama-drift-in-a-cline](../../theories/slatkin-maruyama-drift-in-a-cline/THEORY.md)、[slatkin-two-locus-cline](../../theories/slatkin-two-locus-cline/THEORY.md)、[key-tension-zone](../../theories/key-tension-zone/THEORY.md)、[hybrid-zone-dynamics](../../theories/hybrid-zone-dynamics/THEORY.md)、[barton-multilocus-clines](../../theories/barton-multilocus-clines/THEORY.md)、[barton-bengtsson-gene-flow-barrier](../../theories/barton-bengtsson-gene-flow-barrier/THEORY.md)、[barton-hybrid-sink-barrier](../../theories/barton-hybrid-sink-barrier/THEORY.md)、[barton-de-cara-isolation-coupling](../../theories/barton-de-cara-isolation-coupling/THEORY.md)、[reinforcement](../../theories/reinforcement/THEORY.md)、[barton-turelli-1991-weak-indirect-preference](../../theories/barton-turelli-1991-weak-indirect-preference/THEORY.md)、[gavrilets-1997-dobzhansky-ridge-barrier](../../theories/gavrilets-1997-dobzhansky-ridge-barrier/THEORY.md)、[biological-species-concept](../../theories/biological-species-concept/THEORY.md)。

## 12b.1 内容与历史

### 12b.1.1 理论的陈述

渐变群是指等位基因频率或性状值沿地理梯度的平滑变化。J. B. S. Haldane 于 1948 年建立了渐变群的数学理论，表明在陡峭的生境边界处，等位基因频率梯度的斜率由局部选择与个体扩散距离之间的平衡决定 [1]。这一平衡定义了一个特征长度，即扩散距离 σ 除以选择强度 s 的平方根（σ/√s），低于该尺度时群体无法追踪环境变化 [4]。同一反应—扩散平衡也描述有利等位基因的前进波：在 Fisher–Kolmogorov 方程中，有利等位基因以与 σ√s 成比例的速度向前推进，而由局部选择或杂种不利所维持的渐变群，则是同一平衡的静止或缓慢移动形式 [1, 4, 5]。在分化群体相遇并杂交之处，进入接触带的扩散与针对杂种的选择能够维持一条狭窄的张力带 [9]，它像半透膜一样，允许部分遗传变异通过而阻挡另一些 [8]。“屏障”一词背后是 Ernst Mayr 的生物学物种概念：生物学物种彼此之间存在生殖隔离，这保护了其基因型的完整性，而物种范畴表示一个分类阶元 [3]。单基因座渐变群模型 [1, 4, 5]、多位点屏障理论 [10, 11, 12] 以及不相容性耦合模型 [13, 105] 描述了选择在何时局限于局部，以及在何时会阻碍跨基因组的基因交换。设 u 为中性等位基因的频率。屏障强度 B 等于该频率的阶跃 Δu 除以屏障以外的梯度 u′，B = Δu / u′，其单位是距离 [11, 104]。对一个与受选择位点以重组率 r 重组的中性标记，同一屏障可写成 B = ∫[W(x)^(−1/r) − 1] dx，其中 W(x) = 1 − 2 s p(x)(1 − p(x)) 是杂合子不利下的平均适合度，p(x) 是受选择等位基因的频率 [12, 104]。

### 12b.1.2 历史与关键论文

K. H. L. Key 于 1968 年引入“张力带”一词，用来描述 morabine 蝗虫的不同种族相遇的狭窄区域；这些区域像半透膜一样，允许部分遗传变异通过而阻挡另一些，并可作为前沿向适应性较差的类型移动 [8]。20 世纪 70 年代，群体遗传学家将渐变群理论发展为定量框架。1973 年，Montgomery Slatkin 定义了渐变群的特征长度，即由扩散距离除以选择强度的平方根所决定的空间尺度，低于该尺度时群体无法追踪环境变化 [4]。1975 年，Thomas Nagylaki 推导了渐变群得以存在的条件，表明如果基因流相对于选择过强，群体会变为单态，而不是维持一个平缓的渐变群，除非杂合子的适合度高于两种纯合子 [5]。同年，Slatkin 与 Takeo Maruyama 表明，遗传漂变会使受选择维持的渐变群比确定性期望更平缓 [6]；Slatkin 还分析了受空间异质选择作用的两个位点，表明当重组率与选择强度相当或更小时，会积累显著的连锁不平衡，而连锁既可能减弱也可能增强对局部选择的响应 [7]。John Endler 于 1973 年表明，多种选择与基因流的组合都能产生相似的渐变群，因此在把一条渐变群归入某个模型之前必须先测量选择的地理格局，并且即使基因流持续存在，局部的分化也可以沿梯度演化 [108]。他于 1977 年扩展了这一地理观点，认为即使基因流持续存在，沿环境梯度也能形成陡峭的渐变群和邻域分化，因此分化并不需要完全的地理隔离 [2]。1976 年，Nagylaki 表明，迁移率的间断会改变渐变群的斜率而不造成频率跃变，而局部地理屏障则造成频率跃变；这两种效应都可以与迁移率定量地联系起来 [107]。

Nicholas Barton 随后于 1979 年将张力带的动力学形式化，表明此类区域由进入该区域的扩散与针对杂种的选择之间的平衡所维持 [9]。同年的另一篇论文表明，连锁的渐变群会在中性等位基因频率上造成阶跃，该阶跃与中性梯度成正比，并与重组率反向相关；而轻微有利的等位基因只有在紧密连锁时才会被延迟 [64]。1983 年，Barton 将该理论推广至多位点，表明结果取决于选择与重组的比值，一组渐变群共同构成基因流屏障且当选择分散在众多位点上时屏障最强，而多位点渐变群可以发生耦合，或者呈现陡峭的中心阶跃并两侧伴有渐渗尾部 [10]。下文所用的耦合参数是 θ = s/r，即每个位点的选择除以重组率 [10]。1983 年，Doug Petry 在岛屿模型中推导了与受选择渐变群连锁的中性位点的有效迁移率 [110]。1986 年，Barton 与 Bengt Olle Bengtsson 定量分析了杂交区在何种条件下会阻挡连锁的中性标记 [11]，并在同年表明，杂交区内部群体密度降低所形成的杂交汇会与物理屏障和连锁共同阻碍基因流 [12]。Barton 与 Hewitt 于 1989 年综述了杂交区，认为杂交区是可以测量物种形成所涉及的遗传差异、分化分类单元之间基因扩散以及不同适应方式传播的场所 [65]。后来在 2009 年，Barton 与 Maria Angeles de Cara 表明，合子前与合子后不相容性的任意组合均可通过耦合建立起强烈的生殖隔离 [13]。

## 12b.2 预测

### 12b.2.1 单基因座渐变群与特征长度

在两个生境的陡峭边界处，渐变群宽度大致与个体扩散距离除以选择强度的平方根成正比 [1, 14]。宽度定义为最大斜率的倒数。特征长度是 σ/√s，但该长度前面的常数取决于适合度模型。对单倍体环境阶跃，稳态宽度为 √3 σ/√s。在杂合子不利、两种纯合子适合度相同且杂合子适合度低 s 时，渐变群具有精确剖面 p(x) = (1 + tanh(2x/w))/2，宽度为 w = √8 σ/√s [9, 67]。更强的选择或更短的扩散会产生更陡峭的渐变群（图 12b.2 和图 12b.4）。在图 12b.4 的计算中，σ = 1、s = 0.05 时，环境渐变群宽度为 7.75，杂合子不利渐变群宽度为 12.65，而 σ/√s = 4.47。在 s = 0.02、0.05 和 0.10 时，杂合子不利宽度为 20.00、12.65 和 8.94，与 √8 σ/√s 相符；环境渐变群宽度为 12.25、7.75 和 5.48，与 √3 σ/√s 相符。

Slatkin 的特征长度设定了适应的最小空间尺度：如果环境斑块窄于这一长度，基因流会淹没局部选择，群体无法追踪生境变化 [4]。当基因流相对于选择过强时，渐变群不会仅仅变平，而是会消失，群体变为单态，除非杂合子的适合度高于两种纯合子 [5]。来自分布区中心的基因流同样可以阻止边缘的适应，而漂变可以通过降低适应梯度所需的遗传方差来使这一分布区边缘变得陡峭 [106]。如果一种纯合子比另一种更适应，杂合子不利的渐变群就不再静止：不对称的适合度使张力带向较不适应的类型移动，显性差异也可以使警戒色渐变群发生同样的移动 [9, 71]。阶梯状渐变群是陡峭的中心变化，两侧伴有较平缓的尾部。阶跃可以来自多位点耦合、局部密度或扩散下降，或物理屏障 [10, 12, 107]。

### 12b.2.2 多位点渐变群与耦合

当两个受选择位点彼此靠近、重组率与选择强度相当或更小时，沿渐变群会形成显著的连锁不平衡 [7]。亲本基因组合向中心的扩散产生 D，重组则消除 D，因此 D 在渐变群中心达到峰值，并向两侧下降 [7, 10, 112]。当存在多个受选择位点时，结果取决于选择与重组的比值以及位点数量 [10]。当选择强于重组、θ = s/r 较大时，这些关联将各个渐变群拉在一起，这一过程称为耦合，每个位点上的有效选择接近全基因组的总选择；即使选择较弱，多位点渐变群也会呈现陡峭的中心阶跃，两侧伴有渐渗尾部 [10]。耦合是使彼此分开的屏障效应在空间上重合的任何过程，而重合会使总屏障强于同样的效应作用在不同接触带上的情形 [105]。在 s = 0.05、迁移 m = 0.20 的四位点张力带递推中，平均渐变群宽度从 θ = 0.25 时的 5.22 个亚群下降到 θ = 1 时的 4.33 个亚群和 θ = 4 时的 3.51 个亚群，而单基因座参照宽度为 5.66 个亚群。这种变窄是基因组开始凝结的表现：连锁位点开始作为一个屏障一起移动。

只有当杂种适合度显著降低、且受选择位点足够多以致大多数中性位点都紧邻某个受选择位点时，杂交区才能在基因组的大部分区域阻挡连锁的中性标记 [11]。随着重组下降，屏障强度非线性上升。对一个 σ = 1、s = 0.05 的杂合子不利位点，平均适合度为 W(x) = 1 − 2 s p(x)(1 − p(x))，积分 B = ∫[W(x)^(−1/r) − 1] dx 给出 θ = 0.10 时 B/σ = 0.65，θ = 1 时为 7.62，θ = 2 时为 18.53，θ = 5 时为 93.69（图 12b.5a）。对参照跨度 L = 40σ，有效迁移比 m_e/m = L/(L + B) 在同样的 θ 取值下从 0.984 下降到 0.840、0.683 和 0.299（图 12b.5b）。一旦 θ 超过 1，这一上升已经很陡。在图 12b.4c 所用的同一两位点递推中，r = 0.02 时最大 D 为 0.0975，r = 0.005 时为 0.2391，并且两种情况下 D 都集中在中心（图 12b.5c）。上位性会进一步使渐变群变陡，因为连锁不平衡使每个位点上的选择作用于其他位点 [112]。

### 12b.2.3 张力带与杂交汇

张力带由亲本类型向带内扩散与针对杂种的选择之间的平衡维持，而非由外部环境梯度维持 [9]。由于张力带不绑定于特定生境，它可因密度或扩散差异、或亲本类型间的选择不平衡而移动，并可能被天然屏障捕获 [8, 9]。密度低谷会吸引张力带，因为群体稀薄之处产生的杂种较少；一旦被捕获，张力带可以长期停在原地，看起来仍像由当地环境维持的渐变群 [9, 21, 71]。由环境适应维持的单基因座渐变群与由针对杂种的选择维持的渐变群可以具有难以区分的形状，因此仅凭形状不能把外在渐变群与内在张力带分开 [67]。针对杂种的选择还会降低带内群体密度，形成杂交汇 [12]。总基因流屏障是任何物理屏障、杂交汇的密度下降以及与受选择位点连锁三者的乘积（图 12b.3） [12]。在图 12b.4c 的踏脚石计算中，经过 6,000 代后，r = 0.50 的中性标记仍呈平缓的频率变化，在亚群 −40 处频率为 0.133；而 r = 0.005 的标记跟随受选择渐变群，宽度为 5.82 个亚群，受选择位点宽度为 5.78 个亚群。非连锁标记没有平衡宽度：随着渐渗继续，其渐变群不断变平。

![图 12b.6](../figures/ch12b/fig12b_6_tension_zone_hybrid_sink_dispersal_selection.png)

**图 12b.6. 作为杂交汇的张力带：扩散–选择平衡与在低密度谷中的滞留。** (a) 扩散（σ）不断把群体 1（蓝色，基因型 AA）和群体 2（琥珀色，基因型 BB）的亲本个体带入狭窄的接触带，选择（s）在那里清除适应度低的杂种（紫色）。张力带靠扩散与杂种劣势选择之间的这种平衡维持，而不是靠外部的环境梯度。对杂种的选择还会降低带内的种群密度，因此张力带起到杂交汇的作用。由于张力带不固定在某种生境上，它可以移动；净基因流会把它沿密度梯度推向低处，直到它滞留在低密度谷或生境屏障处 [8, 9, 12]。(b) 沿地理距离对齐的剖面。上：种群密度，在带中心出现低谷。下：多个位点上陡峭且重合的等位基因频率渐变群，特征宽度 w ∝ σ / √s。弱连锁的中性位点（虚线）在跨越张力带时变化更平缓 [9, 12]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [8, 9, 12]。

### 12b.2.4 强化与上位性屏障

强化是指在两个群体相遇处，响应针对不适应杂种的选择而演化出更强的交配前隔离。Theodosius Dobzhansky 于 1940 年提出，隔离机制由自然选择构建，且主要沿群体间的地理边界发展 [15]。在 Dobzhansky 型上位性选择下，群体可以沿着高适合度基因型构成的脊线达到隔离，而无需跨越适合度低谷，甚至仅两个双等位基因位点就能对中性基因流建立极强的屏障 [16]。

## 12b.3 支持证据

### 12b.3.1 跨基因组的半透性边界

Richard Harrison 与 Erica Larson 综合了物种边界具有半透性的证据，表明基因交换因基因组区域而异，正如 Key 的半透膜比喻所暗示的那样 [8, 17]。早期证据来自杂交区上的差异性渐渗，而 DNA 序列数据进一步强化了这一结论 [17]。在两个小家鼠物种（*Mus musculus* 与 *Mus domesticus*）之间的杂交区中，跨全基因组标记的渐变群分析记录到渐渗存在近 50 倍的变异，范围从极窄的渐变群到不对称的宽常染色体渐变群 [36]。

### 12b.3.2 玉米与大刍草沿海拔渐变群的选择分选

植物中关于渐变群分选的检验来自墨西哥同域分布的栽培玉米（*Zea mays* ssp. *mays*）及其野生近缘种大刍草（*Z. mays* ssp. *mexicana*） [18]。Erin Calfee 等发现，玉米中的 *mexicana* 祖先成分随海拔升高而增加（图 12.1） [18]。该祖先成分在低重组区和驯化基因附近减少，与针对渐渗的选择一致，而高海拔群体间共享的高渐渗峰则指向适应性渐渗 [18]。

### 12b.3.3 同域条件下的早期交配前隔离

Jerry Coyne 与 H. Allen Orr 汇总了 119 对 *Drosophila* 物种的遗传距离与生殖隔离数据 [19]。在同域物种对中，强烈的交配辨别远早于严重的合子后隔离出现，他们提出这一模式可能反映强化 [19]。

### 12b.3.4 野外的渐变群宽度与扩散

在波兰克拉科夫附近的铃蟾 *Bombina bombina* 与 *B. variegata* 杂交区中，五个酶位点的渐变群位置重合，大部分变化发生在约 6 km 范围内，并伴有长渐渗尾部 [20]。Jacek Szymura 与 Barton 利用渐变群中心的连锁不平衡，估计扩散距离约为 0.9 km/√代，并得出结论认为该杂交区主要由分散在多个位点上的针对杂种的选择维持 [20]。在秘鲁的 *Heliconius* 蝴蝶中，James Mallet 等将 8.5–13.4 km 的体色图案渐变群宽度与连锁不平衡结合，估计出扩散距离 σ（约 2.6–3.7 km）与选择强度 s（每位点约 0.23–0.25）（图 12b.1） [14]。这两项研究均为基于遗传样本的间接估计，而非直接追踪个体。把 *H. erato* 直接移植穿过一条 10 km 宽的警戒色杂交带，测得针对外来色型的选择为 52%，置信限为 25–71%，选择主要发生在释放后不久，并与鸟类攻击一致 [70]。在巴拿马，Mallet 未发现 *H. erato* 与 *H. melpomene* 色型宗之间存在杂种衰退，并认为对警戒色的频率依赖选择可以维持一条在位置上不稳定的渐变群，除非密度变化将其捕获 [71]。后来对波兰两条 *Bombina* 样线的比较发现，形态渐变群与酶渐变群位置重合，六个诊断性等位酶的大部分变化发生在 w = 6.05 km 之内，且非连锁标记之间存在强连锁不平衡 [68]。在克罗地亚，生境偏好与生境异质性塑造了 *Bombina* 杂交带，五个诊断性等位酶大体一致 [111]。对同一克罗地亚杂交带上六个数量性状的调查发现，来自杂交带的后代没有显示生活力下降，但三分之一的 F1 家系完全失败；腹面斑纹、皮肤厚度、交配鸣叫和骨骼形态的渐变群与诊断性酶渐变群密切一致 [79]。在乌克兰西部斯特雷附近的陡峭生态交错带，*Bombina* 杂交带宽度为 2.3 km，是四条欧洲样线中最窄的，作者把这种狭窄主要归因于生态过渡 [80]。

在小家鼠杂交带中，性染色体标记比大多数常染色体标记更难自由移动 [81]，X 连锁渐渗沿染色体变化 [82]，一项中欧调查估计多位点常染色体渐变群宽度为 9.6 km，而复合 X 染色体渐变群约为 4.6 km [83]。跨两条小鼠样线的基因组渐变群识别出与生殖隔离相关的连续 X 染色体区域和常染色体区域 [84]，对杂交带后代的定位则找到了杂种不育位点与 Dobzhansky–Muller 相互作用 [85]。在 *Podisma pedestris* 中，染色体宗之间的 F1 杂种孵化成功率明显下降，但核型本身表现为更广泛基因型差异的弱选择标记 [69]。

在潮间带螺 *Littorina saxatilis* 中，将全基因组 SNP 的空间渐变群分析与针对该体系的模拟相结合，检测到许多呈渐变群变化的 SNP，其中大多数与中性期望一致，而大多数非中性 SNP 位于区分海岸生态型的三个大型推定的倒位之内 [45]。两个加利西亚形态型在中潮带重叠，杂种与亲本类型共同出现 [86]。波浪与蟹类捕食之间的平行分化与基因交流屏障相关，但遗传变异按地理的结构化强于按生态型的结构化 [87]。高分化共享区域在较小空间尺度上增加，在蟹—浪轴与高潮—低潮轴之间有所不同，并且常常与候选倒位重叠 [88]。

### 12b.3.5 可能滞留于密度低谷的杂交区

秘鲁北部的 *Heliconius* 杂交区在 1985 年至 2012 年间保持了位置和形态不变，Neil Rosser 等提出，安第斯山麓的极高降雨量可能构成群体密度低谷，从而将其捕获 [21]。在高山蝗虫 *Podisma pedestris* 中，滨海阿尔卑斯山的一条杂交区似乎自末次气候最适期之前就已存在；Richard Nichols 与 Godfrey Hewitt 发现的密度梯度能够解释其稳定位置，且渐变群在穿过不适宜生境时更为陡峭 [22]。Hewitt 1988 年的综述把杂交区当作研究分化所涉及性状与过程的天然实验室，范围从 DNA 序列到染色体、形态和行为 [66]。后来的一篇综述把同样的问题贯穿物种形成、杂交区与谱系地理学，并强调更新世气候振荡之后物种分布范围内的基因组再分 [109]。

### 12b.3.6 植物、向日葵、沟酸浆与作物—野生接触

植物杂交带足够常见，仅凭描述性记录并不能确定屏障。实验研究表明，配子选择、杂种不育与无生活力的复杂遗传基础，以及温室杂交所看不到的生境或传粉者效应 [93]。在植物中，合子前屏障对总隔离的贡献通常大于合子后屏障，而对传粉者或生境的适应分化常常推动合子前屏障的演化 [94]。在 *Helianthus annuus* 与 *H. petiolaris* 之间，三个自然杂交带中有 26 个染色体片段的渐渗低于中性期望，其中 16 个片段与花粉不育相关 [91]。同一物种对在测交中可以表现出强烈隔离，而基因组大部分区域的分化仍然很弱，因为基因交流仍在继续 [115]。这两个向日葵物种之间叠加后的生殖屏障很强，但基因流的溯祖估计仍可能高于仅凭这些屏障所作的简单判断 [92]。在沟酸浆中，决定传粉者访问的花部性状也促成 *M. lewisii* 与 *M. cardinalis* 之间的交配前隔离 [89]，这两个物种之间的隔离由生态地理、传粉者、花粉竞争和杂种适合度屏障在多个生活史阶段共同构成 [90]。作物与其野生近缘种并不是彼此分立的：13 种主要粮食作物中有 12 种在其分布范围内的某些地方与野生近缘种杂交 [96]。在墨西哥高原，玉米与 *Zea mays* ssp. *mexicana* 尽管存在全基因组渐渗，仍在同域中保持形态差异 [95]。

## 12b.4 反面证据与难点

### 12b.4.1 遗传漂变模拟弱选择

Slatkin 与 Maruyama 表明，遗传漂变会使受选择维持的渐变群比确定性期望更平缓（图 12b.2） [6]。当选择较弱时，相邻群体间的等位基因频率相关性类似于纯迁移—漂变过程，因此在弱选择下，局部适应可能难以与中性空间结构区分 [6]。

### 12b.4.2 距离隔离产生类似渐变群的模式

Patrick Meirmans 表明，距离隔离（图 14.2）会在层级群体结构检验和受选择位点扫描中产生大量假阳性，因此需要显式考虑空间的零模型 [23]。François Rousset 将成对分化对地理距离回归的方法，为距离隔离下的基因流提供了中性基线 [24]。

### 12b.4.3 强基因流下渐变群可能消失

由于扩散相对于选择过大时渐变群会消失 [5]，未观测到渐变群并不能表明选择不存在。

### 12b.4.4 弱间接选择阻碍强化

Barton 与 Michael Turelli 发现，通过与受选择性状的连锁不平衡在交配偏好位点上产生的这种选择很弱，不太可能主导交配偏好的演化 [25]。Servedio 与 Noor 的结论是，强化常常没有在理论认为最可能发生的地方被寻找 [97]。双峰杂交带中亲本类型占优势而杂种稀少，这类杂交带与选型交配或受精强烈相关，而与总体遗传分化只有弱相关 [72]。

### 12b.4.5 抽样、确认偏倚与基因组渐变群伪迹

在稀疏样线上拟合的地理渐变群可能因为抽样缺口而显得陡峭，而按祖先成分拟合的基因组渐变群也可能因为漂变而显得特殊。Gompert 与 Buerkle 的贝叶斯基因组渐变群模型把位点特异的祖先成分描述为全基因组混合的函数并标出离群位点，但模拟表明，杂合子不利和定向选择只在某些群体历史条件下可以检出 [73]。Fitzpatrick 发现，多项基因组渐变群回归容易产生假阳性，而一致性检验对受选择位点可能不够敏感；在模拟数据上，logit-logistic 渐变群表现更好 [75]。确认偏倚也很重要：因为在亲本样本之间有差异而被选中的标记，会比未经这种过滤而抽取的标记显示出更陡的渐变群 [77, 80]。结构变异带来另一层歧义。倒位可以通过抑制重组使渐变群变陡，因此倒位内部的狭窄渐变群本身并不能说明该倒位是基因屏障 [45, 46, 88]。低重组也会在连锁选择下抬高分化，因此低重组区域的高分化并不必然意味着那里有屏障位点 [113]。

## 12b.5 地位与理由

### 12b.5.1 地位标签及其理由

**渐变群作为数学描述：已验证。** 将扩散、选择、特征长度、存在阈值与漂变联系起来的理论在数学上已充分确立 [1, 4, 5, 6]。在选择—扩散平衡下，*Bombina* 与 *Heliconius* 的渐变群宽度和连锁不平衡给出了合理的扩散与选择估计值 [14, 20]；这些是间接估计，而非独立检验。

**张力带与屏障：部分验证。** 半透性屏障、多位点耦合与杂交汇理论解释了为何渐渗在基因组各处不同 [8–12]，基因组研究支持大多数物种边界具有半透性 [17]。其位置可能由密度低谷或密度梯度维持的杂交区已在少数体系中被描述 [21, 22]。然而，将张力带与环境渐变群或中性距离隔离区分开来仍然困难 [23]，且很少有野生体系拥有不依赖于渐变群本身而独立获得的扩散、密度和多位点选择估计值。

**强化：部分验证。** *Drosophila* 中的比较证据符合 Dobzhansky 的预测 [15, 19]。与此同时，理论表明由连锁不平衡驱动的作用于偏好位点的选择较弱 [25]，因此除非不相容性发生耦合 [13] 或有直接选择辅助，否则强化可能停滞。

### 12b.5.2 什么结果会改变判断

对张力带和屏障的支持目前仍在很大程度上依赖于对扩散和选择的间接遗传估计 [14, 20]，而弱选择下的漂变 [6] 和距离隔离 [23] 能够模拟渐变群。此外，2014 年对五个物种对的一项重新分析发现，先前识别出的基因组岛中并未出现更高的绝对分化度，但在所有检验的案例中多样性均有所降低，这被解读为不支持位点间的差异性基因流 [33]。综述还指出许多当代杂交区移动的实例 [63]、监测杂交区对理解气候变化下分布区边界移动所提供的启示 [62]，以及历史移动的基因组印记 [63]。跨类群对扩散、密度和选择开展直接的野外测量，并检验在杂种不适应的陡峭渐变群附近紧密连锁的中性标记是否受阻，可能有助于阐明张力带屏障的地位是否值得提升或修正；而对交配偏好的直接检验则可能有助于阐明强化的地位。

## 12b.6 植物、作物与葡萄

### 12b.6.1 沿海拔分布的玉米与大刍草

同域玉米中 *mexicana* 祖先成分随海拔升高而上升，并在驯化基因附近减少，显示出半透性边界沿环境梯度对等位基因进行分选（图 12.1） [18]。对同一接触带的全基因组调查发现，尽管玉米与 *mexicana* 在形态上仍然不同，二者之间仍有渐渗 [95]。作物向野生近缘种的基因流是植物中的普遍格局，并不只见于葡萄 [96]。

### 12b.6.2 葡萄驯化不是渐变群

Yang Dong 等利用 3,525 份材料推断，葡萄约在 1.1 万年前于西亚和高加索地区同时驯化，随后西亚栽培葡萄向欧洲扩散，并与古老的西方野生生态型发生渐渗 [26]。两个驯化起源并不构成单一的邻域渐变群，而这种渐渗表明生殖隔离不完全，并不意味着拟合了渐变群或张力带。由于野生葡萄与栽培葡萄可以杂交，按照 Mayr 的概念将它们视为两个生物学物种将属于阶元错误 [3]。

### 12b.6.3 人为运输与无性繁殖打破渐变群假设

渐变群和张力带模型假设局部的自然扩散和有性生殖 [1, 4, 9]。人类将葡萄插条运送到远超任何局部特征长度的地方，无性繁殖又将相同的基因型传播到不同地区，因此葡萄酒产区的主成分分析图主要记录的是育种历史和克隆共享。葡萄园或苗圃既不是张力带，也不是杂交汇。

### 12b.6.4 欧亚野生葡萄

未找到针对欧亚野生葡萄沿连续地理梯度开展渐变群或张力带研究的文献。

## 12b.7 用公开数据检验

### 12b.7.1 数据

检验渐变群需要沿跨越假定生境边界或接触带的样线采集带有地理坐标的个体，并进行全基因组标记分型或测序。检验张力带还需要沿样线估计扩散距离与群体密度 [9, 12]。

### 12b.7.2 工具

可在 R 中使用 HZAR 拟合渐变群中心与渐变群宽度，该软件通过马尔可夫链蒙特卡洛方法拟合经典的平衡渐变群模型 [27]。基因组渐变群把位点特异的祖先成分对全基因组混合程度作图，而不是对地理距离作图，可用 Gompert 与 Buerkle 的贝叶斯模型以及实现该模型的 bgc 软件拟合 [73, 74]。Fitzpatrick 的 logit-logistic 基因组渐变群是另一种参数形式，并带有用于识别与杂种适合度相关标记的多变量离群检测 [75]。Payseur 综述了如何用杂交带中的差异渐渗寻找与物种形成有关的区域，并提醒在物种形成早期基因组的大部分仍可能自由流动 [77]。Gompert、Mandeville 与 Buerkle 综述了杂交带基因组数据对物种形成已经解决和尚未解决的问题，并强调结果取决于生态与基因组背景 [76]。成对分化与地理距离的关系可用 Rousset 回归 [24] 及显式空间零模型 [23] 检验。连锁不平衡可用 PLINK 或 VCFtools 计算，局部祖先成分则可用第 12 章介绍的工具推断。对分子渐变群与表型渐变群的联合分析，可以在渐变群一致且窄于中性期望时拒绝中性扩散，鸥类杂交带即是一例 [78]。

### 12b.7.3 分析

首先，对每个位点拟合渐变群以估计渐变群中心和渐变群宽度，并将宽度与模型特异的标度比较：单倍体环境阶跃约为 √3 σ/√s，杂合子不利为 √8 σ/√s [1, 9, 14, 67]。其次，将每个位点与全基因组祖先成分渐变群比较，找出抵抗渐渗或比背景更自由跨越边界的位点 [17, 18, 73, 75]。第三，测量带中心非连锁位点间的连锁不平衡；它反映了亲本基因型向带内的扩散，与宽度结合即可估计扩散与选择 [14, 20, 68]。第四，由中性标记的阶跃和两侧梯度估计屏障强度，并询问紧密连锁的标记是否比非连锁标记受到更强阻碍 [11, 64, 104]。脚本 `scripts/ch12b_clines_figures.py` 模拟了多种扩散与选择比值下的单基因座渐变群，包括有漂变和无漂变的情形（图 12b.2）。脚本 `scripts/fig12b_4_cline_width_stepped_tails.py` 与 `scripts/fig12b_5_barrier_coupling_ld.py` 计算图 12b.4 和图 12b.5 所绘的宽度标度、阶梯状标记渐变群、屏障积分和中心连锁不平衡。

### 12b.7.4 什么会推翻该理论

如果在边界明确的生境处，通过直接测量（例如追踪个体）获得扩散和选择强度后，渐变群宽度反复大幅偏离扩散距离除以选择强度的平方根，渐变群理论将面临困境 [1, 14]。如果在杂种明显不适应的杂交区中，与陡峭渐变群位点紧密连锁的中性标记与非连锁标记一样自由跨越，屏障理论将面临困境 [11]。

## 12b.8 近年新发现（2015–2026）

### 12b.8.1 杂交区基因组学与分化的异质景观

2014 年，一篇物种形成基因组学综述梳理了当时对生殖隔离积累所产生的全基因组效应的认识 [28]。随后的综述阐述了关于异质的基因组景观的多种竞争性解释：升高的分化可能反映次级接触后的差异性渐渗，也可能在无基因流的情况下由选择和重组的变异引起 [37]；可能源于与群体分化无关的连锁选择 [39]；或者由背景选择、选择性扫荡、重组率与突变率变异以及不均一的基因密度产生或修饰 [38]。区分纯亲本群体间分化的位点与杂交区中渐渗受限的位点，被提出可作为指向生殖隔离的更好指标，不过重复样线往往缺乏一致的渐渗模式 [37]。在 61 对动物群体或物种对中，处于中间阶段的物种形成的“灰色地带”跨越 0.5% 至 2% 的净同义分化，与生活史性状或生态特征无关，且频繁出现半隔离物种，在这类物种中屏障影响部分而非全部位点 [40]。

在一个经典的乌鸦杂交带中，全基因组渐渗远远超出形态杂交带，一个短于 2 Mb 的区域包含了 82 个固定差异中的 81 个，并把色素基因与视觉感知基因联系在一起 [102]。在来自持续发生杂交的群体的 124 个乌鸦基因组中，沿基因组的分化异质性最能由作用于共享基因组结构的连锁选择来解释，其上叠加了各个独立接触带特有的选择信号 [41]。在 20 个 *Heliconius* 基因组组装中，渐渗位点在低重组和基因丰富区域中代表性不足，一个捕获体色图案位点的倒位曾在谱系之间移动 [103]。杂交足够常见，至少 25% 的植物物种和 10% 的动物物种与其他物种发生杂交并可能发生渐渗 [114]；一篇多作者综述认为，杂交可以减缓分化、通过适应性渐渗加速分化，或通过异源多倍化产生新物种 [101]。在三种 *Heliconius* 蝴蝶的 92 个基因组中，渐渗率可由重组率变异预测，意味着存在高度多基因屏障；重组率较低的较长染色体平均产生了比短染色体更强的屏障 [42]。在重复的剑尾鱼杂交群体中，来自少数亲本物种的祖先成分出现在重组率较高且潜在有害基因较少的区域，这与人类基因组中尼安德特人祖先成分的分布情况一致 [43]。在 9 个沟酸浆类群中，相似的多样性（π）和分化（FST）景观强烈地由局部功能元件密度和重组率预测；模拟提示，仅凭背景选择过于微弱，不足以产生所观察到的模式，而正选择和遗传不相容性是合理的替代解释 [44]。

### 12b.8.2 维持渐变群的倒位和超基因

2014 年，一篇关于超基因的综述指出，染色体倒位与蝴蝶、蚂蚁和鸟类中的多态性有关，为局部重组降低提供了一种机制 [29]。综述报道，倒位在分类群中广泛存在，许多倒位历史悠久且片段较大，与适应、生殖隔离和物种形成相关，且通常在平衡选择的帮助下得以维持 [48]。在螺 *Littorina saxatilis* 中，跨越对比生境样线的连锁不平衡作图在一个地点检测到 17 个多态性重排，其中至少大多数被支持为倒位；大多数表现出渐变群式的频率变化，但似乎只有一个在不同排列方式上达到固定 [46]。在海藻蝇 *Coelopa frigida* 沿跨越 10° 纬度的生物气候梯度、盐度梯度及斑块状生境采集的 1,446 个低覆盖度基因组中，包括推定的倒位在内的大型非重组区比共线的区域更强烈地区分了群体 [55]。

在鹿鼠（*Peromyscus maniculatus*）中，一个 41 Mb 的倒位与尾长和毛色连锁，在森林生态型中以 90% 的频率出现，跨越生境过渡后频率下降，并在草原生态型中缺失，尽管基因流很高，仍提示与分歧选择有关 [54]。在 *Mimulus guttatus* 物种复合群中，LG8 倒位区域内的生活史关联在一个不携带该倒位的共线的多年生近缘种（*M. tilingii*）中依然存在，且至少包含两个数量性状位点，这支持了重组抑制假说，尽管其绝对效应弱于携带该倒位的多年生个体 [50]。对来自三个 *Helianthus* 物种的 1,506 株向日葵进行的重测序识别出 37 个区分生态型的大型（1–100 Mbp）非重组单倍型区块，其中包括一个在 *H. argophyllus* 中控制 77 天开花期差异的区块；许多区块与结构变异相关，且往往似乎代表来自其他同属物种的渐渗 [51]。*Heliconius numata* 中控制拟态多态性的超基因等位基因与一个已分化的倒位染色体片段的渐渗有关 [52]；在 *Solenopsis* 火蚁中，溯祖系统发育树表明，控制多蜂后群体的一个超基因变异演化自某一物种，并通过渐渗杂交反复扩散到其他物种 [53]。

## 12b.9 常见错误

- **将距离隔离或克隆拷贝误认为渐变群。** 仅凭中性的距离隔离就能产生平滑的等位基因频率变化 [23, 24]，而在一个地区种植单一克隆也会造成与扩散和选择无关的空间结构。
- **将苗圃杂交视为次级接触，或将单个位点等同于全基因组。** 育种苗圃中的人为杂交不是自然张力带或杂交汇。单个受选择位点（例如驯化性状）上的狭窄渐变群，并不意味着基因组其余部分面临屏障 [10, 11]。
- **将“张力带”用作“杂交区”的同义词。** 杂交区是指分化群体相遇并杂交的任何区域。张力带特指由进入该区域的扩散与针对杂种的选择之间的平衡所维持的杂交区 [8, 9]。

## 12b.10 未解决的问题

### 12b.10.1 张力带是长期稳定的，还是只是暂时停顿？

理论表明，张力带可以移动，并可能被天然屏障或密度变化捕获 [9]，而秘鲁的 *Heliconius* 杂交区在 25 年间未发生移动 [21]。在气候与生境变迁的数千年尺度上，杂交区究竟多常被永久捕获、而非缓慢移动，仍不清楚。2019 年的一篇综述认为，数百年或数千年尺度上的历史移动可能相当普遍，并指出被取代群体留下的全基因组痕迹有望帮助判断一个杂交区自形成以来是否发生过移动 [63]。

### 12b.10.2 多少个位点叠加才能形成全基因组屏障？

只有当受选择位点在基因组上足够密集时，杂交区才能阻挡中性基因流 [11]。在野生基因组中测量屏障位点的数量、效应大小与排列方式仍然困难，尤其是在重组率沿染色体变化的情况下 [17, 18]。一种推断方法将受选择位点密度与选择系数的乘积作为复合参数进行估计 [56]，而无穷小模型理论提示，在单个强选择位点作用下的长期区块渐渗，可能难以与众多紧密连锁的弱选择位点区分 [58]。

### 12b.10.3 强化在自然界中多常能够完成？

强化是经常独立完成物种形成，还是需要与耦合的不相容性 [13] 或生态分化共同作用，目前尚未解决 [19, 25, 97]。在 *Phlox drummondii* 中，传粉者介导的选择在与 *P. cuspidata* 同域时有利于一个花色等位基因，而在该物种不存在时检测不到，这是强化选择的一个直接野外案例 [98]。在 *Drosophila pseudoobscura* 与 *D. persimilis* 中，2001 年的一个模型提出，维持杂种不育的倒位为自然选择减少种间交配提供了更大机会 [30]。在 *Drosophila* 之外检验该模型，可能有助于阐明此类倒位是否更广泛地促进物种形成。

### 12b.10.4 沿基因组，基因流屏障的强度由什么决定？

区分究竟是什么决定了沿染色体的屏障强度非常困难，因为多样性降低 [33]、连锁选择 [39] 以及背景选择或选择性扫荡 [38] 都能产生异质分化。根据耦合假说，即使在非连锁位点之间，内在不相容性也很容易与弱生态屏障耦合，因此离群位点上的环境关联可能反映内源性屏障 [34]。全基因组模拟表明，基因组间不相容会因重组而迅速瓦解，而基因组内通路相互作用即使在高迁移下也能维持物种差异，同时允许基因组其他区域发生广泛渐渗 [59]。建模与模拟提示，在多个物种中观察到的基因组内重组率与渐渗祖先成分之间的正相关，很可能是由重组对有害渐渗等位基因清除速率的影响所驱动的 [57]。尽管对预测多基因不相容性普遍存在的理论所做的经验检验仍然稀少，但一项研究在自然杂交的剑尾鱼中描述了一种三基因的线粒体—核不相容，不同遗传相互作用对存活率具有非加性效应 [60]。物种形成也可以经过临界点，此时基因组区域之间的关联、双稳态和模块性会使一个小变化造成分化的大幅转变 [100]。关于分化搭车与基因组搭车的模拟，考察在基因流持续存在时直接选择与连锁选择如何随时间建立基因组分化 [99]。在多个类群中同时定位不相容性结构并结合考虑重组率的推断方法，可能有助于阐明是什么决定了局部屏障强度。

### 12b.10.5 倒位是普遍建立屏障，还是仅在特殊情况下？

2006 年的一个模型表明，在杂交群体之间捕获局部适应等位基因的倒位，即使没有漂变或上位性，也能通过抑制重组而扩散，从而预测适应性差异定位于倒位之中 [31]。特定案例符合这一作用，包括 *Drosophila pseudoobscura* 与 *D. persimilis* 中与杂种不育和雌性偏好相关的固定倒位 [30]，以及在 *Mimulus guttatus* 中经交互移植表明有助于局部适应和生殖隔离的一个倒位 [32]。综述报道，倒位在分类群中广泛存在 [48]，但由于选择、漂变、突变和重组会在倒位的生命周期和分布范围内发生变化，倒位如何演化仍不清楚 [47]。此外，群体基因组学主要关注大效应倒位和基因重复，而非结构变异的全部谱系 [49]。跨类群及各类结构变异的系统调查，结合新模型，可能有助于解决倒位是普遍建立屏障还是仅代表特殊情况这一问题。

### 12b.10.6 气候变化下张力带有多稳定？

一些杂交区在数十年或更长时间内显得稳定，包括秘鲁的 *Heliconius* 杂交区 [21] 和滨海阿尔卑斯山的 *Podisma pedestris* [22]。然而，2007 年的一篇综述列出了 23 个具有移动观察证据的实例和 16 个具有可解读为移动的分子渐渗模式的实例，其中气候变化是被评估的因素之一 [35]。在 *Poecile atricapillus* 与 *P. carolinensis* 中，*P. carolinensis* 的分布北界追踪了冬季最低气温，且基因组数据显示其在十年间向北移动 [61]。综述指出，监测杂交区为理解当代气候变化下分布区边界如何移动提供了启示 [62]，而关于数百年或数千年尺度历史移动的大多数证据线索并不容易直接解读 [63]。将长期重复采样与基因组及生态调查相结合，可能有助于阐明在气候变化下张力带何时会保持被捕获状态，而非发生移动。

## 图

![图 12b.1](../figures/ch12b/fig12b_1_heliconius_cline_widths.png)

**图 12b.1.** 秘鲁北部 *Heliconius* 杂交区中的渐变群宽度与选择—扩散平衡，依据 Mallet 等（1990） [14] 报道的数值重绘。(a) *H. erato*（3 个位点，8.5–10.2 km）与 *H. melpomene*（4 个位点，11.7–13.4 km）体色图案位点报道的最小（实线）和最大（虚线）宽度的 S 形渐变群，绘于同一中心；未显示原始样本、渐变群中心及渐变群形状。宽度为最大斜率的倒数（点线切线）。(b) 宽度对 σ/√s 的关系，采用报道的估计值 σ ≈ 2.6 km、s ≈ 0.23（*H. erato*）和 σ ≈ 3.7 km、s ≈ 0.25（*H. melpomene*）。由于 σ 和 s 是结合这些宽度与连锁不平衡估计得到的，图 b 展示的是标度关系，而非独立检验。由 [`scripts/ch12b_clines_figures.py`](../scripts/ch12b_clines_figures.py) 生成。

![图 12b.2](../figures/ch12b/fig12b_2_simulated_clines.png)

**图 12b.2.** 81 个亚群的踏脚石模型中陡峭生境边界处的模拟渐变群，单倍体选择 s = 0.01 在一侧有利于等位基因 A、另一侧有利于 a，相邻亚群间存在迁移。(a) 三个扩散距离除以选择强度平方根（σ/√s）取值下的确定性平衡；宽度（最大斜率的倒数）从 3.5 增加到 5.9 再到 11.2 个亚群。(b) 加入漂变后的同一模型，每个亚群 10 个单倍体个体，σ/√s = 4 个亚群。单代（灰色）显示出位置游走的陡峭阶跃，而 20,000 代的均值（红色）比确定性渐变群（绿色虚线）更平缓，宽度为 8.7 个亚群，对照确定性宽度 5.9 个亚群。由 [`scripts/ch12b_clines_figures.py`](../scripts/ch12b_clines_figures.py) 生成，随机种子 20261126。

![图 12b.3](../figures/ch12b/fig12b_3_tension_zone_schematic.png)

**图 12b.3.** 位于密度低谷处的张力带示意图；曲线仅作示意，未对数据拟合。(a) 沿样线的群体密度，在带中心存在密度低谷。(b) 受选择屏障位点、与之紧密连锁的中性标记（保持陡峭阶跃）以及非连锁中性标记（通过重组脱离屏障并扩散）的等位基因频率。(c) Barton 描述的屏障组成部分 [9, 11, 12]。由 [`scripts/ch12b_clines_figures.py`](../scripts/ch12b_clines_figures.py) 生成。

![图 12b.4](../figures/ch12b/fig12b_4_cline_width_stepped_tails.png)

**图 12b.4.** 单基因座渐变群宽度与阶梯状渐渗尾部。(a) σ = 1、s = 0.05 时的平衡渐变群。单倍体环境阶跃的宽度为 7.75，与 √3 σ/√s 相符；杂合子不利张力带的宽度为 12.65，与 √8 σ/√s 相符。(b) 宽度对 σ/√s 的关系，s = 0.02、0.05 和 0.10。杂合子不利宽度为 20.00、12.65 和 8.94。环境渐变群宽度为 12.25、7.75 和 5.48，落在直线 √3 σ/√s 上。点线为特征长度 σ/√s。(c) 踏脚石两位点模型在 6,000 代之后的结果，m = 0.20，s = 0.05。受选择渐变群宽度为 5.78 个亚群。标记宽度在 r = 0.50 时为 83.05 个亚群，在 r = 0.02 时为 9.93 个亚群，在 r = 0.005 时为 5.82 个亚群。非连锁标记没有平衡宽度，其渐变群仍在变平。由 [`scripts/fig12b_4_cline_width_stepped_tails.py`](../scripts/fig12b_4_cline_width_stepped_tails.py) 生成。

![图 12b.5](../figures/ch12b/fig12b_5_barrier_coupling_ld.png)

**图 12b.5.** 屏障强度、有效迁移与连锁不平衡。(a) 一个 σ = 1、s = 0.05 的杂合子不利位点上，屏障强度 B/σ 对耦合比 θ = s/r 的关系，由 B = ∫[W(x)^(−1/r) − 1] dx 计算，其中 W(x) = 1 − 2 s p(x)(1 − p(x))。θ = 0.10 时 B/σ 为 0.65，θ = 1 时为 7.62，θ = 2 时为 18.53，θ = 5 时为 93.69。(b) 参照跨度 L = 40σ 时的有效迁移比 m_e/m = L/(L + B)。在同样四个 θ 取值下，该比值分别为 0.984、0.840、0.683 和 0.299。(c) 图 12b.4c 的两位点踏脚石模型在 6,000 代之后的连锁不平衡。r = 0.02 时最大 D 为 0.0975，r = 0.005 时为 0.2391，两个峰值都位于带中心。由 [`scripts/fig12b_5_barrier_coupling_ld.py`](../scripts/fig12b_5_barrier_coupling_ld.py) 生成。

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
[28] Seehausen O, Butlin RK, Keller I, et al. (2014) Genomics and the origin of species. *Nature Reviews Genetics* 15:176-192. https://doi.org/10.1038/nrg3644
[29] Thompson MJ, Jiggins CD (2014) Supergenes and their role in evolution. *Heredity* 113:1-8. https://doi.org/10.1038/hdy.2014.20
[30] Noor MAF, Grams KL, Bertucci LA, et al. (2001) Chromosomal inversions and the reproductive isolation of species. *Proceedings of the National Academy of Sciences* 98:12084-12088. https://doi.org/10.1073/pnas.221274498
[31] Kirkpatrick M, Barton N (2006) Chromosome Inversions, Local Adaptation and Speciation. *Genetics* 173:419-434. https://doi.org/10.1534/genetics.105.047985
[32] Lowry DB, Willis JH (2010) A Widespread Chromosomal Inversion Polymorphism Contributes to a Major Life-History Transition, Local Adaptation, and Reproductive Isolation. *PLoS Biology* 8:e1000500. https://doi.org/10.1371/journal.pbio.1000500
[33] Cruickshank TE, Hahn MW (2014) Reanalysis suggests that genomic islands of speciation are due to reduced diversity, not reduced gene flow. *Molecular Ecology* 23:3133-3157. https://doi.org/10.1111/mec.12796
[34] Bierne N, Welch J, Loire E, et al. (2011) The coupling hypothesis: why genome scans may fail to map local adaptation genes. *Molecular Ecology* 20:2044-2072. https://doi.org/10.1111/j.1365-294x.2011.05080.x
[35] Buggs RJA (2007) Empirical study of hybrid zone movement. *Heredity* 99:301-312. https://doi.org/10.1038/sj.hdy.6800997
[36] Teeter KC, Payseur BA, Harris LW, et al. (2007) Genome-wide patterns of gene flow across a house mouse hybrid zone. *Genome Research* 18:67-76. https://doi.org/10.1101/gr.6757907
[37] Harrison RG, Larson EL (2016) Heterogeneous genome divergence, differential introgression, and the origin and structure of hybrid zones. *Molecular Ecology* 25:2454-2466. https://doi.org/10.1111/mec.13582
[38] Ravinet M, Faria R, Butlin RK, et al. (2017) Interpreting the genomic landscape of speciation: a road map for finding barriers to gene flow. *Journal of Evolutionary Biology* 30:1450-1477. https://doi.org/10.1111/jeb.13047
[39] Wolf JBW, Ellegren H (2016) Making sense of genomic islands of differentiation in light of speciation. *Nature Reviews Genetics* 18:87-100. https://doi.org/10.1038/nrg.2016.133
[40] Roux C, Fraïsse C, Romiguier J, et al. (2016) Shedding Light on the Grey Zone of Speciation along a Continuum of Genomic Divergence. *PLOS Biology* 14:e2000234. https://doi.org/10.1371/journal.pbio.2000234
[41] Vijay N, Bossu CM, Poelstra JW, et al. (2016) Evolution of heterogeneous genome differentiation across multiple contact zones in a crow species complex. *Nature Communications* 7. https://doi.org/10.1038/ncomms13195
[42] Martin SH, Davey JW, Salazar C, et al. (2019) Recombination rate variation shapes barriers to introgression across butterfly genomes. *PLOS Biology* 17:e2006288. https://doi.org/10.1371/journal.pbio.2006288
[43] Schumer M, Xu C, Powell DL, et al. (2018) Natural selection interacts with recombination to shape the evolution of hybrid genomes. *Science* 360:656-660. https://doi.org/10.1126/science.aar3684
[44] Stankowski S, Chase MA, Fuiten AM, et al. (2019) Widespread selection and gene flow shape the genomic landscape during a radiation of monkeyflowers. *PLOS Biology* 17:e3000391. https://doi.org/10.1371/journal.pbio.3000391
[45] Westram AM, Rafajlović M, Chaube P, et al. (2018) Clines on the seashore: The genomic architecture underlying rapid divergence in the face of gene flow. *Evolution Letters* 2:297-309. https://doi.org/10.1002/evl3.74
[46] Faria R, Chaube P, Morales HE, et al. (2019) Multiple chromosomal rearrangements in a hybrid zone between Littorina saxatilis ecotypes. *Molecular Ecology* 28:1375-1393. https://doi.org/10.1111/mec.14972
[47] Faria R, Johannesson K, Butlin RK, et al. (2019) Evolving Inversions. *Trends in Ecology & Evolution* 34:239-248. https://doi.org/10.1016/j.tree.2018.12.005
[48] Wellenreuther M, Bernatchez L (2018) Eco-Evolutionary Genomics of Chromosomal Inversions. *Trends in Ecology & Evolution* 33:427-440. https://doi.org/10.1016/j.tree.2018.04.002
[49] Mérot C, Oomen RA, Tigano A, et al. (2020) A Roadmap for Understanding the Evolutionary Significance of Structural Genomic Variation. *Trends in Ecology & Evolution* 35:561-572. https://doi.org/10.1016/j.tree.2020.03.002
[50] Coughlan JM, Willis JH (2018) Dissecting the role of a large chromosomal inversion in life history divergence throughout the Mimulus guttatus species complex. *Molecular Ecology* 28:1343-1357. https://doi.org/10.1111/mec.14804
[51] Todesco M, Owens GL, Bercovich N, et al. (2020) Massive haplotypes underlie ecotypic differentiation in sunflowers. *Nature* 584:602-607. https://doi.org/10.1038/s41586-020-2467-6
[52] Jay P, Whibley A, Frézal L, et al. (2018) Supergene Evolution Triggered by the Introgression of a Chromosomal Inversion. *Current Biology* 28:1839-1845.e3. https://doi.org/10.1016/j.cub.2018.04.072
[53] Stolle E, Pracana R, López-Osorio F, et al. (2022) Recurring adaptive introgression of a supergene variant that determines social organization. *Nature Communications* 13. https://doi.org/10.1038/s41467-022-28806-7
[54] Hager ER, Harringmeyer OS, Wooldridge TB, et al. (2022) A chromosomal inversion contributes to divergence in multiple traits between deer mouse ecotypes. *Science* 377:399-405. https://doi.org/10.1126/science.abg0718
[55] Mérot C, Berdan EL, Cayuela H, et al. (2021) Locally Adaptive Inversions Modulate Genetic Variation at Different Geographic Scales in a Seaweed Fly. *Molecular Biology and Evolution* 38:3953-3971. https://doi.org/10.1093/molbev/msab143
[56] Aeschbacher S, Selby JP, Willis JH, et al. (2017) Population-genomic inference of the strength and timing of selection against gene flow. *Proceedings of the National Academy of Sciences* 114:7061-7066. https://doi.org/10.1073/pnas.1616755114
[57] Veller C, Edelman NB, Muralidhar P, et al. (2023) Recombination and selection against introgressed DNA. *Evolution* 77:1131-1144. https://doi.org/10.1093/evolut/qpad021
[58] Sachdeva H, Barton NH (2018) Introgression of a Block of Genome Under Infinitesimal Selection. *Genetics* 209:1279-1303. https://doi.org/10.1534/genetics.118.301018
[59] Lindtke D, Buerkle CA (2015) The genetic architecture of hybrid incompatibilities and their effect on barriers to introgression in secondary contact. *Evolution* 69:1987-2004. https://doi.org/10.1111/evo.12725
[60] Moran BM, Payne CY, Powell DL, et al. (2024) A lethal mitonuclear incompatibility in complex I of natural hybrids. *Nature* 626:119-127. https://doi.org/10.1038/s41586-023-06895-8
[61] Taylor SA, White TA, Hochachka WM, et al. (2014) Climate-Mediated Movement of an Avian Hybrid Zone. *Current Biology* 24:671-676. https://doi.org/10.1016/j.cub.2014.01.069
[62] Taylor SA, Larson EL, Harrison RG (2015) Hybrid zones: windows on climate change. *Trends in Ecology & Evolution* 30:398-406. https://doi.org/10.1016/j.tree.2015.04.010
[63] Wielstra B (2019) Historical hybrid zone movement: More pervasive than appreciated. *Journal of Biogeography* 46:1300-1305. https://doi.org/10.1111/jbi.13600
64. Barton NH (1979) Gene flow past a cline. *Heredity* 43:333-339. https://doi.org/10.1038/hdy.1979.86
65. Barton NH, Hewitt GM (1989) Adaptation, speciation and hybrid zones. *Nature* 341:497-503. https://doi.org/10.1038/341497a0
66. Hewitt GM (1988) Hybrid zones-natural laboratories for evolutionary studies. *Trends in Ecology & Evolution* 3:158-167. https://doi.org/10.1016/0169-5347(88)90033-X
67. Kruuk LEB, Baird SJE, Gale KS, et al. (1999) A Comparison of Multilocus Clines Maintained by Environmental Adaptation or by Selection Against Hybrids. *Genetics* 153:1959-1971. https://doi.org/10.1093/genetics/153.4.1959
68. Szymura JM, Barton NH (1991) The genetic structure of the hybrid zone between the fire-bellied toads *Bombina bombina* and *B. variegata*: comparisons between transects and between loci. *Evolution* 45:237-261. https://doi.org/10.1111/j.1558-5646.1991.tb04400.x
69. Barton NH (1980) The fitness of hybrids between two chromosomal races of the grasshopper *Podisma pedestris*. *Heredity* 45:47-59. https://doi.org/10.1038/hdy.1980.49
70. Mallet J, Barton NH (1989) Strong natural selection in a warning-color hybrid zone. *Evolution* 43:421-431. https://doi.org/10.1111/j.1558-5646.1989.tb04237.x
71. Mallet J (1986) Hybrid zones of Heliconius butterflies in Panama and the stability and movement of warning colour clines. *Heredity* 56:191-202. https://doi.org/10.1038/hdy.1986.31
72. Jiggins CD, Mallet J (2000) Bimodal hybrid zones and speciation. *Trends in Ecology & Evolution* 15:250-255. https://doi.org/10.1016/S0169-5347(00)01873-5
73. Gompert Z, Buerkle CA (2011) Bayesian estimation of genomic clines. *Molecular Ecology* 20:2111-2127. https://doi.org/10.1111/j.1365-294X.2011.05074.x
74. Gompert Z, Buerkle CA (2012) bgc: Software for Bayesian estimation of genomic clines. *Molecular Ecology Resources* 12:1168-1176. https://doi.org/10.1111/1755-0998.12009.x
75. Fitzpatrick BM (2013) Alternative forms for genomic clines. *Ecology and Evolution* 3:1951-1966. https://doi.org/10.1002/ece3.609
76. Gompert Z, Mandeville EG, Buerkle CA (2017) Analysis of Population Genomic Data from Hybrid Zones. *Annual Review of Ecology, Evolution, and Systematics* 48:207-229. https://doi.org/10.1146/annurev-ecolsys-110316-022652
77. Payseur BA (2010) Using differential introgression in hybrid zones to identify genomic regions involved in speciation. *Molecular Ecology Resources* 10:806-820. https://doi.org/10.1111/j.1755-0998.2010.02883.x
78. Gay L, Crochet PA, Bell DA, et al. (2008) Comparing clines on molecular and phenotypic traits in hybrid zones: a window on tension zone models. *Evolution* 62:2789-2806. https://doi.org/10.1111/j.1558-5646.2008.00491.x
79. Nürnberger B, Barton N, MacCallum C, et al. (1995) Natural selection on quantitative traits in the *Bombina* hybrid zone. *Evolution* 49:1224-1238. https://doi.org/10.1111/j.1558-5646.1995.tb04449.x
80. Yanchukov A, Hofman S, Szymura JM, et al. (2006) Hybridization of *Bombina bombina* and *B. variegata* (Anura, Discoglossidae) at a sharp ecotone in western Ukraine: comparisons across transects and over time. *Evolution* 60:583-600. https://doi.org/10.1111/j.0014-3820.2006.tb01139.x
81. Tucker PK, Sage RD, Warner J, et al. (1992) Abrupt cline for sex chromosomes in a hybrid zone between two species of mice. *Evolution* 46:1146-1163. https://doi.org/10.1111/j.1558-5646.1992.tb00625.x
82. Payseur BA, Krenz JG, Nachman MW (2004) Differential patterns of introgression across the X chromosome in a hybrid zone between two species of house mice. *Evolution* 58:2064-2078. https://doi.org/10.1111/j.0014-3820.2004.tb00490.x
83. Macholán M, Munclinger P, Šugerková M, et al. (2007) Genetic analysis of autosomal and X-linked markers across a mouse hybrid zone. *Evolution* 61:746-771. https://doi.org/10.1111/j.1558-5646.2007.00065.x
84. Janoušek V, Wang L, Luzynski K, et al. (2012) Genome-wide architecture of reproductive isolation in a naturally occurring hybrid zone between *Mus musculus musculus* and *M. m. domesticus*. *Molecular Ecology* 21:3032-3047. https://doi.org/10.1111/j.1365-294X.2012.05583.x
85. Turner LM, Harr B (2014) Genome-wide mapping in a house mouse hybrid zone reveals hybrid sterility loci and Dobzhansky-Muller interactions. *eLife* 3:e02504. https://doi.org/10.7554/eLife.02504
86. Johannesson K, Rolán-Alvarez E, Ekendahl A (1995) Incipient reproductive isolation between two sympatric morphs of the intertidal snail *Littorina saxatilis*. *Evolution* 49:1180-1190. https://doi.org/10.1111/j.1558-5646.1995.tb04445.x
87. Butlin RK, Saura M, Charrier G, et al. (2014) Parallel evolution of local adaptation and reproductive isolation in the face of gene flow. *Evolution* 68:935-949. https://doi.org/10.1111/evo.12329
88. Morales HE, Faria R, Johannesson K, et al. (2019) Genomic architecture of parallel ecological divergence: Beyond a single environmental contrast. *Science Advances* 5:eaav9963. https://doi.org/10.1126/sciadv.aav9963
89. Schemske DW, Bradshaw HD (1999) Pollinator preference and the evolution of floral traits in monkeyflowers (*Mimulus*). *Proceedings of the National Academy of Sciences* 96:11910-11915. https://doi.org/10.1073/pnas.96.21.11910
90. Ramsey J, Bradshaw HD, Schemske DW (2003) Components of reproductive isolation between the monkeyflowers *Mimulus lewisii* and *M. cardinalis* (Phrymaceae). *Evolution* 57:1520-1534. https://doi.org/10.1111/j.0014-3820.2003.tb00360.x
91. Rieseberg LH, Whitton J, Gardner K (1999) Hybrid zones and the genetic architecture of a barrier to gene flow between two sunflower species. *Genetics* 152:713-727. https://doi.org/10.1093/genetics/152.2.713
92. Sambatti JBM, Strasburg JL, Ortiz-Barrientos D, et al. (2012) Reconciling extremely strong barriers with high levels of gene exchange in annual sunflowers. *Evolution* 66:1459-1473. https://doi.org/10.1111/j.1558-5646.2011.01537.x
93. Rieseberg LH, Carney SE (1998) Plant hybridization. *New Phytologist* 140:599-624. https://doi.org/10.1046/j.1469-8137.1998.00315.x
94. Rieseberg LH, Willis JH (2007) Plant speciation. *Science* 317:910-914. https://doi.org/10.1126/science.1137729
95. Hufford MB, Lubinksy P, Pyhäjärvi T, et al. (2013) The genomic signature of crop-wild introgression in maize. *PLOS Genetics* 9:e1003477. https://doi.org/10.1371/journal.pgen.1003477
96. Ellstrand NC, Prentice HC, Hancock JF (1999) Gene flow and introgression from domesticated plants into their wild relatives. *Annual Review of Ecology and Systematics* 30:539-563. https://doi.org/10.1146/annurev.ecolsys.30.1.539
97. Servedio MR, Noor MAF (2003) The role of reinforcement in speciation: theory and data. *Annual Review of Ecology, Evolution, and Systematics* 34:339-364. https://doi.org/10.1146/annurev.ecolsys.34.011802.132412
98. Hopkins R, Rausher MD (2012) Pollinator-mediated selection on flower color allele drives reinforcement. *Science* 335:1090-1092. https://doi.org/10.1126/science.1215198
99. Flaxman SM, Feder JL, Nosil P (2013) Genetic hitchhiking and the dynamic buildup of genomic divergence during speciation with gene flow. *Evolution* 67:2577-2591. https://doi.org/10.1111/evo.12055
100. Nosil P, Feder JL, Flaxman SM, et al. (2017) Tipping points in the dynamics of speciation. *Nature Ecology & Evolution* 1:0001. https://doi.org/10.1038/s41559-016-0001
101. Abbott R, Albach D, Ansell S, et al. (2013) Hybridization and speciation. *Journal of Evolutionary Biology* 26:229-246. https://doi.org/10.1111/j.1420-9101.2012.02599.x
102. Poelstra JW, Vijay N, Bossu CM, et al. (2014) The genomic landscape underlying phenotypic integrity in the face of gene flow in crows. *Science* 344:1410-1414. https://doi.org/10.1126/science.1253226
103. Edelman NB, Frandsen PB, Miyagi M, et al. (2019) Genomic architecture and introgression shape a butterfly radiation. *Science* 366:594-599. https://doi.org/10.1126/science.aaw2090
104. Westram AM, Stankowski S, Surendranadh P, et al. (2022) What is reproductive isolation? *Journal of Evolutionary Biology* 35:1143-1164. https://doi.org/10.1111/jeb.14005
105. Butlin RK, Smadja CM (2018) Coupling, reinforcement, and speciation. *The American Naturalist* 191:155-172. https://doi.org/10.1086/695136
106. Polechová J, Barton NH (2015) Limits to adaptation along environmental gradients. *Proceedings of the National Academy of Sciences* 112:6401-6406. https://doi.org/10.1073/pnas.1421515112
107. Nagylaki T (1976) Clines with variable migration. *Genetics* 83:867-886. https://doi.org/10.1093/genetics/83.4.867
108. Endler JA (1973) Gene flow and population differentiation. *Science* 179:243-250. https://doi.org/10.1126/science.179.4070.243
109. Hewitt GM (2001) Speciation, hybrid zones and phylogeography — or seeing genes in space and time. *Molecular Ecology* 10:537-549. https://doi.org/10.1046/j.1365-294x.2001.01202.x
110. Petry D (1983) The effect on neutral gene flow of selection at a linked locus. *Theoretical Population Biology* 23:300-313. https://doi.org/10.1016/0040-5809(83)90020-5
111. MacCallum CJ, Nürnberger B, Barton NH, et al. (1998) Habitat preference in the *Bombina* hybrid zone in Croatia. *Evolution* 52:227-239. https://doi.org/10.1111/j.1558-5646.1998.tb05156.x
112. Barton NH, Shpak M (2000) The effect of epistasis on the structure of hybrid zones. *Genetical Research* 75:179-198. https://doi.org/10.1017/S0016672399004334
113. Nachman MW, Payseur BA (2012) Recombination rate variation and speciation: theoretical predictions and empirical results from rabbits and mice. *Philosophical Transactions of the Royal Society B* 367:409-421. https://doi.org/10.1098/rstb.2011.0249
114. Mallet J (2005) Hybridization as an invasion of the genome. *Trends in Ecology & Evolution* 20:229-237. https://doi.org/10.1016/j.tree.2005.02.010
115. Yatabe Y, Kane NC, Scotti-Saintagne C, et al. (2007) Rampant gene exchange across a strong reproductive barrier between the annual sunflowers, *Helianthus annuus* and *H. petiolaris*. *Genetics* 175:1883-1893. https://doi.org/10.1534/genetics.106.064469
