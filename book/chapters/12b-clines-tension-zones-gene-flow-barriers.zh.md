# 第 12b 章 渐变群、张力带与基因流屏障

**地位：渐变群作为数学描述已验证；张力带与屏障部分验证；强化部分验证。** 选择—迁移模型能准确刻画等位基因频率梯度，经典杂交区的渐变群宽度和连锁不平衡也给出了合理的间接扩散与选择估计值。基因组数据支持物种边界具有半透性。张力带理论和多位点屏障模型的数学基础扎实，但跨类群的野外扩散、选择与耦合估计依然稀少，且未找到在葡萄中检验渐变群或张力带的研究。强化在 *Drosophila* 中有比较证据支持，同域物种对在分化早期就出现强烈的交配辨别，但作用于交配偏好的弱间接选择使其在理论上难以完成。

本仓库相关条目：[geographic-variation-clines](../../theories/geographic-variation-clines/THEORY.md)、[haldane-cline](../../theories/haldane-cline/THEORY.md)、[slatkin-cline-characteristic-length](../../theories/slatkin-cline-characteristic-length/THEORY.md)、[nagylaki-cline-existence](../../theories/nagylaki-cline-existence/THEORY.md)、[slatkin-maruyama-drift-in-a-cline](../../theories/slatkin-maruyama-drift-in-a-cline/THEORY.md)、[slatkin-two-locus-cline](../../theories/slatkin-two-locus-cline/THEORY.md)、[key-tension-zone](../../theories/key-tension-zone/THEORY.md)、[hybrid-zone-dynamics](../../theories/hybrid-zone-dynamics/THEORY.md)、[barton-multilocus-clines](../../theories/barton-multilocus-clines/THEORY.md)、[barton-bengtsson-gene-flow-barrier](../../theories/barton-bengtsson-gene-flow-barrier/THEORY.md)、[barton-hybrid-sink-barrier](../../theories/barton-hybrid-sink-barrier/THEORY.md)、[barton-de-cara-isolation-coupling](../../theories/barton-de-cara-isolation-coupling/THEORY.md)、[reinforcement](../../theories/reinforcement/THEORY.md)、[barton-turelli-1991-weak-indirect-preference](../../theories/barton-turelli-1991-weak-indirect-preference/THEORY.md)、[gavrilets-1997-dobzhansky-ridge-barrier](../../theories/gavrilets-1997-dobzhansky-ridge-barrier/THEORY.md)、[biological-species-concept](../../theories/biological-species-concept/THEORY.md)。

## 12b.1 内容与历史

### 12b.1.1 理论的陈述

渐变群指等位基因频率或性状值沿地理梯度的平滑变化。1948 年，J. B. S. Haldane 建立了渐变群的数学理论：在陡峭的生境边界处，频率梯度的斜率由局部选择与个体扩散距离的平衡决定 [1]。这一平衡界定了特征长度 σ/√s，即扩散距离 σ 除以选择强度 s 的平方根；环境变化尺度小于这一长度时，群体无法追踪生境差异 [4]。同一反应—扩散平衡也能描述有利等位基因的前进波。在 Fisher–Kolmogorov 方程中，有利等位基因以正比于 σ√s 的速度推进；局部选择或杂种不利维持的渐变群，则是同一平衡的静止或慢移解 [1, 4, 5]。分化群体相遇杂交时，亲本迁入与针对杂种的选择会维持一条狭窄的张力带 [9]。它如同半透膜，放行一部分遗传变异，拦住另一部分 [8]。“屏障”一词背后是 Ernst Mayr 的生物学物种概念：生物学物种彼此生殖隔离，借此保护基因型的完整性，而物种范畴只代表一个分类阶元 [3]。单基因座渐变群模型 [1, 4, 5]、多位点屏障理论 [10, 11, 12] 与不相容性耦合模型 [13, 105]，分别说明选择何时停留在局部、何时会阻断跨基因组的基因交换。设 u 为中性等位基因频率。屏障强度 B 定义为频率阶跃 Δu 除以屏障外侧梯度 u′，即 B = Δu / u′，量纲为距离 [11, 104]。若中性标记与受选择位点的重组率为 r，屏障强度可写作 B = ∫[W(x)^(−1/r) − 1] dx，其中 W(x) = 1 − 2 s p(x)(1 − p(x)) 是杂合子不利下的平均适合度，p(x) 为受选择等位基因频率 [12, 104]。

### 12b.1.2 历史与关键论文

1968 年，K. H. L. Key 引入“张力带”一词，描述 morabine 蝗虫不同种族相遇的狭窄地带。这些地带像半透膜一样选择性地放行或阻挡遗传变异，还能作为前沿向适应较差的类型推进 [8]。20 世纪 70 年代，群体遗传学家将渐变群理论推向定量框架。1973 年，Montgomery Slatkin 提出特征长度，以扩散距离除以选择强度的平方根界定群体能追踪环境变化的最小空间尺度 [4]。1975 年，Thomas Nagylaki 推导出渐变群的存在条件：基因流相对选择过强时，除非杂合子适合度高于两种纯合子，否则群体会直接变为单态，无法维持平缓渐变群 [5]。同年，Slatkin 与 Takeo Maruyama 证明，遗传漂变会让选择维持的渐变群比确定性预期更平缓 [6]。Slatkin 还分析了受空间异质选择的两位点模型：当重组率不高于选择强度时，位点间会积累明显的连锁不平衡，而连锁对局部选择响应的影响可正可负 [7]。John Endler 在 1973 年发现，多种选择与基因流组合都能生成相似的渐变群，归类模型前必须实测选择的地理格局；即便基因流未断，局部分化也能沿梯度演化 [108]。1977 年他扩展了这一地理观点，认为沿环境梯度可直接形成陡峭渐变群和邻域分化。分化不依赖完全的地理隔离 [2]。1976 年，Nagylaki 证明迁移率间断只改变渐变群斜率而不引发频率跃变，局部地理屏障才会造成频率跃变，两种效应都可与迁移率定量关联 [107]。

1979 年，Nicholas Barton 将张力带动力学形式化，证明它由进入该区域的扩散与针对杂种的选择共同维持 [9]。同年另一篇论文推导发现，连锁渐变群会在中性等位基因频率上切出阶跃，阶跃大小正比于中性梯度、反比于重组率；轻微有利的等位基因只有在紧密连锁时才会延迟 [64]。1983 年，他将理论推广至多位点。格局由选择与重组的比值决定：多个渐变群叠加构成基因流屏障，选择分散在众多位点时屏障最强；多位点渐变群既可相互耦合，也可能呈陡峭中心阶跃配两侧渐渗尾部 [10]。下文采用耦合参数 θ = s/r，即单个位点的选择强度除以重组率 [10]。1983 年，Doug Petry 在岛屿模型中推导出与受选择渐变群连锁的中性位点有效迁移率 [110]。1986 年，Barton 与 Bengt Olle Bengtsson 量化了杂交区阻挡连锁中性标记的条件 [11]。同年，Barton 进一步论证，杂交区内部群体密度下降会形成杂交汇，与物理屏障和连锁共同拦截基因流 [12]。1989 年，Barton 与 Hewitt 在综述中提出，杂交区适合实测物种形成的遗传差异、分化类群间的基因扩散以及不同适应方式的传播 [65]。2009 年，Barton 与 Maria Angeles de Cara 证明，合子前与合子后不相容性的任意组合都能通过耦合建立强烈生殖隔离 [13]。

## 12b.2 预测

### 12b.2.1 单基因座渐变群与特征长度

在两类生境的陡峭交界处，渐变群宽度大致正比于个体扩散距离除以选择强度的平方根 [1, 14]。宽度定义为最大斜率的倒数。特征长度是 σ/√s，前面的常数取决于适合度模型。单倍体环境阶跃下的稳态宽度为 √3 σ/√s。若存在杂合子不利，即两种纯合子适合度相等而杂合子低 s，渐变群具有精确剖面 p(x) = (1 + tanh(2x/w))/2，宽度为 w = √8 σ/√s [9, 67]。选择越强或扩散越短，渐变群越陡（图 12b.2 和图 12b.4）。按图 12b.4 的参数计算，σ = 1、s = 0.05 时，σ/√s = 4.47，环境渐变群宽度为 7.75，杂合子不利渐变群宽度为 12.65。当 s 取 0.02、0.05 和 0.10 时，杂合子不利宽度为 20.00、12.65 和 8.94，符合 √8 σ/√s。同样条件下，环境渐变群宽度为 12.25、7.75 和 5.48，符合 √3 σ/√s。

Slatkin 的特征长度划定了适应的最小空间尺度：环境斑块窄于这一长度，基因流就会淹没局部选择，群体无法追踪生境变化 [4]。基因流相对选择过强时，渐变群会直接消失，群体变为单态；杂合子适合度高于两种纯合子时例外 [5]。分布区中心涌向边缘的基因流同样会阻止边缘适应，而遗传漂变会削减适应梯度所需的遗传方差，使分布区边缘变得陡峭 [106]。若一种纯合子比另一种更适应，杂合子不利渐变群便不再静止。适合度不对称会推动张力带向适应较差的一侧移动，显性差异也能让警戒色渐变群发生同样位移 [9, 71]。中心陡、两尾缓，即为阶梯状渐变群。中心阶跃可由多位点耦合、局部密度或扩散下降以及物理屏障引起 [10, 12, 107]。

### 12b.2.2 多位点渐变群与耦合

两个受选择位点靠得足够近、重组率不高于选择强度时，沿渐变群就会积累明显的连锁不平衡 [7]。亲本基因组合向中心扩散产生 D，重组则消除 D，因此 D 在中心达到峰值，向两侧递减 [7, 10, 112]。存在多个受选择位点时，格局取决于选择与重组的比值及位点数目 [10]。选择强于重组、θ = s/r 较大时，位点间的关联会把各条渐变群拉到一处。这一过程叫耦合。耦合后，单个位点承受的有效选择接近全基因组总选择；即便单位点选择较弱，多位点渐变群也会呈现陡峭的中心阶跃和两侧渐渗尾部 [10]。凡是使独立屏障效应在空间上重合的过程都属于耦合，重合后的总屏障强于同等效应分散在不同接触带的情形 [105]。在 s = 0.05、迁移 m = 0.20 的四位点张力带递推中，单基因座参照宽度为 5.66 个亚群。多位点平均渐变群宽度则在 θ = 0.25 时为 5.22 个亚群，θ = 1 时降至 4.33 个亚群，θ = 4 时缩至 3.51 个亚群。渐变群变窄说明基因组开始凝结，连锁位点正作为一个整体屏障同步移动。

杂交区要在基因组大部分区域阻挡连锁中性标记，需满足两个条件：杂种适合度大幅降低，且受选择位点足够密集，使多数中性位点紧邻受选择位点 [11]。重组率下降时，屏障强度非线性上升。对 σ = 1、s = 0.05 的单个杂合子不利位点，平均适合度为 W(x) = 1 − 2 s p(x)(1 − p(x))。按 B = ∫[W(x)^(−1/r) − 1] dx 积分，B/σ 在 θ = 0.10 时为 0.65，θ = 1 时为 7.62，θ = 2 时为 18.53，θ = 5 时升至 93.69（图 12b.5a）。取参照跨度 L = 40σ，有效迁移比 m_e/m = L/(L + B) 在同样四个 θ 值下从 0.984 降至 0.840、0.683 和 0.299（图 12b.5b）。θ 一过 1，曲线就急剧抬升。在图 12b.4c 所用的两位点递推中，r = 0.02 时最大 D 为 0.0975，r = 0.005 时为 0.2391，两种情况下 D 都集中在中心（图 12b.5c）。上位性还会进一步拉陡渐变群，因为连锁不平衡让每位点上的选择连带作用于其他位点 [112]。

### 12b.2.3 张力带与杂交汇

张力带靠亲本向带内扩散与针对杂种的选择维持平衡，不依赖外部环境梯度 [9]。由于不绑定特定生境，密度差异、扩散差异或亲本间选择不平衡都会推动它移动，直到被天然屏障捕获 [8, 9]。密度低谷群体稀薄、产生的杂种少，因此会吸引张力带。一旦落入低谷，它能长期停在原地，外观上与当地环境维持的渐变群无异 [9, 21, 71]。环境适应与杂种劣势维持的单基因座渐变群形状难分彼此，光看曲线形状无法区分外在渐变群与内在张力带 [67]。针对杂种的选择还会压低带内群体密度，形成杂交汇 [12]。总基因流屏障等于物理屏障、杂交汇密度下降与受选择位点连锁三者之积（图 12b.3） [12]。在图 12b.4c 的踏脚石计算中，6,000 代后 r = 0.50 的中性标记仍变化平缓，在亚群 −40 处频率为 0.133。相比之下，r = 0.005 的标记紧跟受选择渐变群，宽度为 5.82 个亚群，接近受选择位点的 5.78 个亚群。非连锁标记没有平衡宽度。随着渐渗持续，它的渐变群只会越拉越平。

![图 12b.6](../figures/ch12b/fig12b_6_tension_zone_hybrid_sink_dispersal_selection.png)

**图 12b.6. 作为杂交汇的张力带：扩散–选择平衡与在低密度谷中的滞留。** (a) 扩散（σ）不断把群体 1（蓝色，基因型 AA）和群体 2（琥珀色，基因型 BB）的亲本个体带入狭窄的接触带，选择（s）在那里清除适应度低的杂种（紫色）。张力带靠扩散与杂种劣势选择之间的这种平衡维持，而不是靠外部的环境梯度。对杂种的选择还会降低带内的种群密度，因此张力带起到杂交汇的作用。由于张力带不固定在某种生境上，它可以移动；净基因流会把它沿密度梯度推向低处，直到它滞留在低密度谷或生境屏障处 [8, 9, 12]。(b) 沿地理距离对齐的剖面。上：种群密度，在带中心出现低谷。下：多个位点上陡峭且重合的等位基因频率渐变群，特征宽度 w ∝ σ / √s。弱连锁的中性位点（虚线）在跨越张力带时变化更平缓 [9, 12]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [8, 9, 12]。

### 12b.2.4 强化与上位性屏障

两群体接触时，针对不适应杂种的选择可能促使双方演化出更强的交配前隔离。这一过程称为强化。1940 年，Theodosius Dobzhansky 提出，隔离机制由自然选择构建，且主要沿群体地理边界发展 [15]。在 Dobzhansky 型上位性选择下，群体能沿着高适合度基因型构成的脊线走向隔离，不必跨越适合度低谷；哪怕只有两个双等位基因位点，也足以对中性基因流建立极强屏障 [16]。

## 12b.3 支持证据

### 12b.3.1 跨基因组的半透性边界

Richard Harrison 与 Erica Larson 汇总了物种边界具有半透性的证据：基因交换因基因组区域而异，印证了 Key 的半透膜比喻 [8, 17]。早期线索来自杂交区的差异性渐渗。后来的 DNA 序列数据进一步强化了这一结论 [17]。在两个小家鼠物种（*Mus musculus* 与 *Mus domesticus*）的杂交区中，全基因组标记的渐变群分析记录到近 50 倍的渐渗幅度变异，涵盖极窄的渐变群与不对称的宽常染色体渐变群 [36]。

### 12b.3.2 玉米与大刍草沿海拔渐变群的选择分选

植物中渐变群分选的检验来自墨西哥。当地同域分布着栽培玉米（*Zea mays* ssp. *mays*）与野生近缘种大刍草（*Z. mays* ssp. *mexicana*） [18]。Erin Calfee 等发现，玉米中的 *mexicana* 祖先成分随海拔升高而增加（图 12.1） [18]。这类祖先成分在低重组区和驯化基因附近减少，符合针对渐渗的选择；高海拔群体间共享的高渐渗峰则指向适应性渐渗 [18]。

### 12b.3.3 同域条件下的早期交配前隔离

Jerry Coyne 与 H. Allen Orr 汇总了 119 对 *Drosophila* 物种的遗传距离与生殖隔离数据 [19]。同域物种对很早就演化出强烈的交配辨别，远早于严重的合子后隔离出现。他们提出，这可能反映强化 [19]。

### 12b.3.4 野外的渐变群宽度与扩散

波兰克拉科夫附近的铃蟾 *Bombina bombina* 与 *B. variegata* 杂交区中，五个酶位点的渐变群位置重合，主体变化集中在约 6 km 范围内，并拖着长渐渗尾部 [20]。Jacek Szymura 与 Barton 利用带中心的连锁不平衡，估计扩散距离约为 0.9 km/√代，判断该杂交区主要由分散在多位点上的针对杂种的选择维持 [20]。在秘鲁的 *Heliconius* 蝴蝶中，James Mallet 等结合 8.5–13.4 km 的体色图案渐变群宽度与连锁不平衡，估算出扩散距离 σ 约 2.6–3.7 km、每位点选择强度 s 约 0.23–0.25（图 12b.1） [14]。这两项都是间接估计。它们依赖遗传样本，没有直接追踪个体。直接移植实验给出了实测数据：将 *H. erato* 移过一条 10 km 宽的警戒色杂交带，针对外来色型的选择达 52%（置信限 25–71%），选择主要集中在释放后不久，与鸟类攻击一致 [70]。在巴拿马，Mallet 未在 *H. erato* 与 *H. melpomene* 色型宗间发现杂种衰退。他认为针对警戒色的频率依赖选择可维持位置不稳定的渐变群，除非密度变化将其捕获 [71]。后来比较波兰两条 *Bombina* 样线发现，形态与酶渐变群位置重合，六个诊断性等位酶的主体变化落在 w = 6.05 km 内，非连锁标记间仍存在强连锁不平衡 [68]。在克罗地亚，生境偏好与生境异质性塑造了 *Bombina* 杂交带，五个诊断性等位酶格局大体一致 [111]。针对同一克罗地亚杂交带六个数量性状的调查显示，带内后代未现生活力下降，但三分之一的 F1 家系彻底失败。腹面斑纹、皮肤厚度、交配鸣叫和骨骼形态的渐变群均与诊断性酶渐变群紧密吻合 [79]。乌克兰西部斯特雷附近存在陡峭生态交错带，当地 *Bombina* 杂交带仅宽 2.3 km，在四条欧洲样线中最窄，作者把这种狭窄主要归因于生态过渡 [80]。

小家鼠杂交带中，性染色体标记比多数常染色体标记更难自由移动 [81]。X 连锁渐渗沿染色体变化 [82]。一项中欧调查测得，多位点常染色体渐变群宽 9.6 km，复合 X 染色体渐变群仅约 4.6 km [83]。跨两条小鼠样线的基因组渐变群识别出与生殖隔离相关的连续 X 染色体和常染色体区域 [84]。对杂交带后代的遗传定位进一步找到杂种不育位点及 Dobzhansky–Muller 相互作用 [85]。在 *Podisma pedestris* 中，染色体宗间的 F1 杂种孵化成功率明显下降，不过核型本身只是更广泛基因型差异的弱选择标记 [69]。

在潮间带螺 *Littorina saxatilis* 中，全基因组 SNP 空间渐变群分析结合体系模拟检出大批渐变群 SNP，多数符合中性期望，非中性 SNP 则大多落在区分海岸生态型的三个大型推定倒位内 [45]。加利西亚两形态型在中潮带重叠。当地杂种与亲本共存 [86]。波浪与蟹类捕食驱动的平行分化伴随基因交流屏障，但遗传变异按地理的结构化强于按生态型的结构化 [87]。小空间尺度上共享高分化区域增多，蟹—浪轴与高潮—低潮轴的格局存在差异，且这些区域常与候选倒位重叠 [88]。

### 12b.3.5 可能滞留于密度低谷的杂交区

1985 年至 2012 年间，秘鲁北部的 *Heliconius* 杂交区保持了位置和形态不变。Neil Rosser 等推测，安第斯山麓的极高降雨量造就了群体密度低谷，从而将其捕获 [21]。高山蝗虫 *Podisma pedestris* 在滨海阿尔卑斯山的杂交区存在更久，似乎自末次气候最适期前就已形成。当地存在明显的密度梯度。Richard Nichols 与 Godfrey Hewitt 发现，该梯度能解释其稳定位置，且渐变群穿过不适宜生境时更陡 [22]。1988 年，Hewitt 将杂交区视为研究分化的天然实验室，覆盖从 DNA 序列、染色体到形态和行为的各个层面 [66]。他后来的综述进一步串联起物种形成、杂交区与谱系地理学，着重讨论更新世气候振荡后物种分布区内的基因组再分 [109]。

### 12b.3.6 植物、向日葵、沟酸浆与作物—野生接触

植物杂交带很常见，单靠描述性记录无法确定屏障。实验研究揭示了配子选择、杂种不育与无生活力的复杂遗传基础，也暴露出温室杂交看不到的生境或传粉者效应 [93]。植物中，合子前屏障对总隔离的贡献通常大于合子后屏障，且多由传粉者或生境的适应分化推动 [94]。在 *Helianthus annuus* 与 *H. petiolaris* 之间，三个自然杂交带有 26 个染色体片段的渐渗低于中性期望，其中 16 个关联花粉不育 [91]。测交里这对物种的隔离很强，但基因交流仍在继续，基因组大部分区域的分化仍然很弱 [115]。两物种叠加后的生殖屏障虽强，基因流的溯祖估计仍可能高于单凭屏障作出的简单判断 [92]。沟酸浆中，决定传粉者访问的花部性状促成了 *M. lewisii* 与 *M. cardinalis* 间的交配前隔离 [89]。两者的总隔离横跨多个生活史阶段，由生态地理、传粉者、花粉竞争和杂种适合度屏障共同构成 [90]。作物与野生近缘种界限并不截然。13 种主要粮食作物中，有 12 种在部分分布区与野生近缘种杂交 [96]。墨西哥高原上，玉米与 *Zea mays* ssp. *mexicana* 虽存在全基因组渐渗，同域形态差异依然分明 [95]。

## 12b.4 反面证据与难点

### 12b.4.1 遗传漂变模拟弱选择

Slatkin 与 Maruyama 证明，遗传漂变会让受选择维持的渐变群比确定性期望更平缓（图 12b.2） [6]。选择较弱时，相邻群体间的等位基因频率相关性接近纯迁移—漂变过程 [6]。此时局部适应很难与中性结构区分。

### 12b.4.2 距离隔离产生类似渐变群的模式

Patrick Meirmans 发现，距离隔离（图 14.2）会在层级群体结构检验和受选择位点扫描中产生大量假阳性 [23]。分析这类数据必须引入显式空间零模型。François Rousset 提出将成对分化对地理距离回归，为距离隔离下的基因流建立了中性基线 [24]。

### 12b.4.3 强基因流下渐变群可能消失

扩散相对选择过大时，渐变群会直接消失 [5]。因此，未测到渐变群不等于没有选择。

### 12b.4.4 弱间接选择阻碍强化

Barton 与 Michael Turelli 推导发现，借助与受选择性状的连锁不平衡传递到交配偏好位点的选择很弱，难以主导交配偏好演化 [25]。Servedio 与 Noor 认为，以往研究常未在理论预测最可能发生强化的地方去寻找它 [97]。双峰杂交带里亲本占优、杂种稀少。这类杂交带与选型交配或受精紧密相关，与总体遗传分化的关联却很弱 [72]。

### 12b.4.5 抽样、确认偏倚与基因组渐变群伪迹

稀疏样线上的抽样缺口会让地理渐变群显得过陡；按祖先成分拟合的基因组渐变群也会因漂变显得异常。Gompert 与 Buerkle 的贝叶斯基因组渐变群模型把位点特异的祖先成分表示为全基因组混合的函数并标出离群位点。模拟结果说明，杂合子不利和定向选择只在特定群体历史条件下才能检出 [73]。Fitzpatrick 发现，多项基因组渐变群回归假阳性偏高，一致性检验对受选择位点又不够灵敏，模拟数据上 logit-logistic 渐变群表现更好 [75]。确认偏倚同样不可忽视：专因亲本样本间有差异而被选中的标记，会比未经这类过滤的标记给出更陡的渐变群 [77, 80]。结构变异又添一层歧义。倒位靠抑制重组就能使渐变群变陡，因此倒位内的狭窄渐变群本身不足以说明该倒位是基因屏障 [45, 46, 88]。低重组在连锁选择下同样会抬高分化，不能凭低重组区的高分化直接断定那里有屏障位点 [113]。

## 12b.5 地位与理由

### 12b.5.1 地位标签及其理由

**渐变群作为数学描述：已验证。** 串联扩散、选择、特征长度、存在阈值与漂变的理论在数学上已充分确立 [1, 4, 5, 6]。在选择—扩散平衡下，*Bombina* 与 *Heliconius* 的渐变群宽度和连锁不平衡给出了合理的扩散与选择估计值 [14, 20]。但它们只属间接估计，算不上独立检验。

**张力带与屏障：部分验证。** 半透性屏障、多位点耦合与杂交汇理论解释了为何渐渗在基因组各处不同 [8–12]，基因组研究也支持大多数物种边界具有半透性 [17]。少数体系已记录位置可能由密度低谷或密度梯度维持的杂交区 [21, 22]。野外很难把张力带同环境渐变群或中性距离隔离分开 [23]。独立的野外参数估计依然稀缺。极少有野生体系拥有不依赖渐变群本身测得的扩散、密度和多位点选择估计值。

**强化：部分验证。** *Drosophila* 的比较证据符合 Dobzhansky 的预测 [15, 19]。但强化在理论上容易受阻。经连锁不平衡作用于偏好位点的选择偏弱 [25]，缺乏不相容性耦合 [13] 或直接选择辅助时，过程可能停滞。

### 12b.5.2 什么结果会改变判断

目前对张力带和屏障的支持，仍高度依赖扩散和选择的间接遗传估计 [14, 20]。弱选择下的漂变 [6] 和距离隔离 [23] 又能模仿渐变群。2014 年对五个物种对的重新分析发现，先前识别出的基因组岛并未出现更高的绝对分化度，所有检验案例反而都伴随多样性下降，这被解读为不支持位点间的差异性基因流 [33]。近年综述梳理了许多当代杂交区移动的实例 [63]，说明监测杂交区有助于观察气候变化下的分布区边界移动 [62]，也讨论了历史移动留下的基因组印记 [63]。要提升或修正张力带与屏障的地位，需要跨类群直接实测野外扩散、密度和选择，并检验杂种不适应的陡峭渐变群附近紧密连锁的中性标记是否确实受阻。强化则需对交配偏好做直接检验。

## 12b.6 植物、作物与葡萄

### 12b.6.1 沿海拔分布的玉米与大刍草

同域玉米里的 *mexicana* 祖先成分随海拔升高而上升，并在驯化基因附近减少，说明半透性边界正沿环境梯度分选等位基因（图 12.1） [18]。同一接触带的全基因组调查发现，玉米与 *mexicana* 虽在形态上依然不同，彼此渐渗并未中断 [95]。作物向野生近缘种的基因流在植物中很普遍 [96]。它并不只见于葡萄。

### 12b.6.2 葡萄驯化不是渐变群

Yang Dong 等分析 3,525 份材料后推断，葡萄约在 1.1 万年前于西亚和高加索地区同时驯化。西亚栽培葡萄随后向欧洲扩散，并与古老的西方野生生态型发生渐渗 [26]。双起源格局构不成单一邻域渐变群。这种渐渗只说明生殖隔离不完全，不意味着拟合了渐变群或张力带。野生葡萄与栽培葡萄可以杂交，按 Mayr 的概念把它们视为两个生物学物种属于阶元错误 [3]。

### 12b.6.3 人为运输与无性繁殖打破渐变群假设

渐变群和张力带模型假设局部自然扩散与有性生殖 [1, 4, 9]。人类把葡萄插条运往远超任何局部特征长度的各地，无性繁殖又将相同基因型扩散到不同地区。因此，葡萄酒产区的主成分分析图主要记录的是育种历史和克隆共享。葡萄园和苗圃既非张力带，也非杂交汇。

### 12b.6.4 欧亚野生葡萄

欧亚野生葡萄还缺乏相关研究。目前未找到沿连续地理梯度检验其渐变群或张力带的文献。

## 12b.7 用公开数据检验

### 12b.7.1 数据

检验渐变群，须沿跨越假定生境边界或接触带的样线采集带地理坐标的个体，并进行全基因组标记分型或测序。检验张力带要求更高。除基因型外，还须沿样线估计扩散距离与群体密度 [9, 12]。

### 12b.7.2 工具

地理渐变群的中心与宽度可用 R 包 HZAR 拟合，该软件借马尔可夫链蒙特卡洛方法拟合经典平衡模型 [27]。基因组渐变群以全基因组混合程度取代地理距离作横轴，刻画位点特异的祖先成分变化，可用 Gompert 与 Buerkle 的贝叶斯模型及配套软件 bgc 拟合 [73, 74]。Fitzpatrick 的 logit-logistic 模型提供了另一种参数形式，内置用于识别杂种适合度相关标记的多变量离群检测 [75]。Payseur 综述了如何用杂交带中的差异渐渗寻找物种形成相关区域，同时提醒物种形成早期基因组大部分区域仍可能自由流动 [77]。Gompert、Mandeville 与 Buerkle 梳理了杂交带基因组数据对物种形成已解决和未解的问题，强调结论取决于生态与基因组背景 [76]。成对分化与地理距离的关系可用 Rousset 回归 [24] 及显式空间零模型 [23] 检验。连锁不平衡可用 PLINK 或 VCFtools 计算。局部祖先成分可沿用第 12 章工具。联合分析分子与表型渐变群时，若渐变群一致且窄于中性期望，即可拒绝中性扩散，鸥类杂交带便是一例 [78]。

### 12b.7.3 分析

分析通常分四步走。第一步，逐位点拟合渐变群以估计中心和宽度，再与模型标度对比：单倍体环境阶跃约为 √3 σ/√s，杂合子不利为 √8 σ/√s [1, 9, 14, 67]。第二步，把每位点与全基因组祖先成分渐变群比较，找出抵抗渐渗或比背景更自由跨越边界的位点 [17, 18, 73, 75]。第三步，测定带中心非连锁位点间的连锁不平衡；它反映亲本基因型向带内的扩散，结合宽度即可估计扩散与选择 [14, 20, 68]。第四步，由中性标记的阶跃和两侧梯度估计屏障强度，检验紧密连锁标记是否比非连锁标记受阻更强 [11, 64, 104]。脚本 `scripts/ch12b_clines_figures.py` 模拟了多种扩散与选择比值下有漂变和无漂变的单基因座渐变群（图 12b.2）。脚本 `scripts/fig12b_4_cline_width_stepped_tails.py` 与 `scripts/fig12b_5_barrier_coupling_ld.py` 则计算图 12b.4 和图 12b.5 所绘的宽度标度、阶梯状标记渐变群、屏障积分和中心连锁不平衡。

### 12b.7.4 什么会推翻该理论

两类实测结果会动摇现有理论。若在边界明确的生境处直接测量（如追踪个体）获得扩散和选择强度后，渐变群宽度仍反复大幅偏离扩散距离除以选择强度的平方根，渐变群理论将面临困境 [1, 14]。若在杂种明显不适应的杂交区中，与陡峭渐变群位点紧密连锁的中性标记同非连锁标记一样自由跨越，屏障理论将面临困境 [11]。

## 12b.8 近年新发现（2015–2026）

### 12b.8.1 杂交区基因组学与分化的异质景观

2014 年的一篇物种形成基因组学综述，梳理了当时对生殖隔离积累全基因组效应的认识 [28]。随后出现了多种竞争解释。分化升高可能反映次级接触后的差异性渐渗，也可能在无基因流时由选择和重组变异引起 [37]。它还可能源于与群体分化无关的连锁选择 [39]，或由背景选择、选择性扫荡、重组率与突变率变异及不均一基因密度产生或修饰 [38]。区分纯亲本间分化的位点与杂交区渐渗受限的位点，被视为更能指示生殖隔离的指标，但重复样线间往往缺乏一致的渐渗模式 [37]。在 61 对动物群体或物种对中，处于中间阶段的物种形成“灰色地带”跨越 0.5% 至 2% 的净同义分化，与生活史性状或生态特征无关。这一区间内半隔离物种十分常见，屏障只影响部分位点，并未阻断全基因组 [40]。

在经典的乌鸦杂交带中，全基因组渐渗远超形态杂交带范围。82 个固定差异里有 81 个集中在短于 2 Mb 的区段内，把色素基因与视觉感知基因联系在一起 [102]。分析持续杂交群体的 124 个乌鸦基因组发现，沿基因组的分化异质性主要由作用于共享基因组结构的连锁选择解释，其上叠加着各独立接触带特有的选择信号 [41]。20 个 *Heliconius* 基因组组装显示，渐渗位点在低重组和基因丰富区域代表性不足，捕获体色图案位点的倒位曾在谱系间移动 [103]。跨物种杂交并不罕见。至少 25% 的植物物种和 10% 的动物物种与其他物种杂交并可能渐渗 [114]。一篇多作者综述认为，杂交可以减缓分化、借适应性渐渗加速分化，或通过异源多倍化产生新物种 [101]。三种 *Heliconius* 蝴蝶的 92 个基因组显示，渐渗率可由重组率变异预测，意味着存在高度多基因屏障。重组率偏低的长染色体平均比短染色体构成更强屏障 [42]。在重复的剑尾鱼杂交群体中，少数亲本物种的祖先成分集中在重组率较高、潜在有害基因较少的区域，与人类基因组中尼安德特人祖先成分的分布一致 [43]。9 个沟酸浆类群呈现相似的多样性（π）和分化（FST）景观，高度受局部功能元件密度与重组率预测。模拟提示单靠背景选择过于微弱，难以复现观测格局，正选择与遗传不相容性是合理的替代解释 [44]。

### 12b.8.2 维持渐变群的倒位和超基因

2014 年的超基因综述总结，染色体倒位与蝴蝶、蚂蚁和鸟类的多态性有关，为局部重组降低提供了一种机制 [29]。倒位在各类群中广泛存在。许多倒位历史悠久且片段较大，与适应、生殖隔离和物种形成相关，常借平衡选择得以维持 [48]。在螺 *Littorina saxatilis* 中，跨越对比生境样线的连锁不平衡作图在单地点检测到 17 个多态性重排，至少大多数为倒位。它们大多表现出渐变群式的频率变化，但似乎只有一个在不同排列间达到固定 [46]。海藻蝇 *Coelopa frigida* 的 1,446 个低覆盖度基因组采自跨 10° 纬度的生物气候梯度、盐度梯度和斑块生境，包括推定倒位在内的大型非重组区比共线区域对群体的区分更鲜明 [55]。

鹿鼠（*Peromyscus maniculatus*）中有一个 41 Mb 的倒位，与尾长和毛色连锁。它在森林生态型中频率达 90%，跨越生境过渡后频率下降，在草原生态型中缺失；尽管基因流很高，这仍提示分歧选择的作用 [54]。在 *Mimulus guttatus* 物种复合群中，LG8 倒位区内的生活史关联在不携带该倒位的共线多年生近缘种（*M. tilingii*）中依然存在，且至少包含两个数量性状位点。尽管其绝对效应弱于携带倒位的多年生个体，这仍支持重组抑制假说 [50]。对三个 *Helianthus* 物种共 1,506 株向日葵的重测序，识别出 37 个区分生态型的大型（1–100 Mbp）非重组单倍型区块，其中包括 *H. argophyllus* 中控制 77 天开花期差异的区块。许多区块与结构变异相关，且常似乎源自同属其他物种的渐渗 [51]。超基因还能跨物种传播。*Heliconius numata* 控制拟态多态性的超基因等位基因，与一段已分化倒位染色体的渐渗有关 [52]。在 *Solenopsis* 火蚁中，溯祖系统发育树显示，控制多蜂后群体的超基因变异演化自某一物种，随后通过渐渗杂交反复扩散到其他物种 [53]。

## 12b.9 常见错误

一是把距离隔离或克隆拷贝当成渐变群。仅凭中性距离隔离，就能产生平滑的等位基因频率变化 [23, 24]。在一个地区种植单一克隆，同样会造成空间结构，与扩散和选择无关。

二是把苗圃杂交视为次级接触，或把单个位点等同于全基因组。育种苗圃里的人为杂交算不上自然张力带，也构不成杂交汇。单点狭窄不代表全局受阻。单个受选择位点（例如驯化性状）上的狭窄渐变群，不意味着基因组其余部分面临屏障 [10, 11]。

三是把“张力带”当成“杂交区”的同义词。两者的范围不同。凡是分化群体相遇杂交的区域都叫杂交区；张力带特指由进入该区域的扩散与针对杂种的选择平衡维持的杂交区 [8, 9]。

## 12b.10 未解决的问题

### 12b.10.1 张力带是长期稳定的，还是只是暂时停顿？

理论预测张力带能够移动，也可被天然屏障或密度变化捕获 [9]。秘鲁的 *Heliconius* 杂交区在 25 年间确实未发生移动 [21]。千年尺度上的格局仍不清楚。随着气候与生境变迁，杂交区究竟多常被永久捕获、多常缓慢移动，尚无定论。2019 年的一篇综述认为，数百年或数千年尺度的历史移动可能相当普遍，被取代群体留下的全基因组痕迹有望帮助判断杂交区自形成以来是否移动过 [63]。

### 12b.10.2 多少个位点叠加才能形成全基因组屏障？

受选择位点在基因组上足够密集时，杂交区才能阻挡中性基因流 [11]。在野生基因组中实测屏障位点的数量、效应大小与排列依然困难，重组率沿染色体变化时尤甚 [17, 18]。一种推断方法将受选择位点密度与选择系数的乘积作为复合参数估计 [56]。无穷小模型也带来了辨识难题。理论提示，单个强选择位点作用下的长期区块渐渗，可能难以与众多紧密连锁的弱选择位点区分 [58]。

### 12b.10.3 强化在自然界中多常能够完成？

强化究竟常独立完成物种形成，还是需要与耦合的不相容性 [13] 或生态分化共同作用，目前尚未解决 [19, 25, 97]。野外已有直接案例。在 *Phlox drummondii* 中，与 *P. cuspidata* 同域时，传粉者介导的选择有利于一个花色等位基因，而在后者不存在时检测不到这一选择 [98]。针对 *Drosophila pseudoobscura* 与 *D. persimilis*，2001 年的模型提出，维持杂种不育的倒位为自然选择削减种间交配提供了更大机会 [30]。该模型还需在 *Drosophila* 之外的类群中检验。

### 12b.10.4 沿基因组，基因流屏障的强度由什么决定？

决定局部屏障强度的机制很难拆解。多样性降低 [33]、连锁选择 [39] 以及背景选择或选择性扫荡 [38]，都能产生异质分化。根据耦合假说，即使在非连锁位点之间，内在不相容性也容易与弱生态屏障耦合，因此离群位点上的环境关联可能反映内源性屏障 [34]。全基因组模拟显示，基因组间不相容会因重组迅速瓦解。基因组内通路互作则能在高迁移下维持物种差异，同时允许基因组其他区域广泛渐渗 [59]。多个物种中均观察到基因组内重组率与渐渗祖先成分的正相关，建模与模拟提示这很可能由重组对有害渐渗等位基因清除速率的影响驱动 [57]。针对多基因不相容性普遍存在的理论，经验检验仍然稀少，不过一项研究已在自然杂交的剑尾鱼中发现一种三基因的线粒体—核不相容，不同遗传互作对存活率呈非加性效应 [60]。物种形成也可经过临界点：基因组区域间的关联、双稳态和模块性，会使微小变化触发分化的大幅转变 [100]。关于分化搭车与基因组搭车的模拟，考察了持续基因流下直接选择与连锁选择如何随时间建立基因组分化 [99]。

### 12b.10.5 倒位是普遍建立屏障，还是仅在特殊情况下？

2006 年的模型说明，杂交群体间捕获局部适应等位基因的倒位，即使没有漂变或上位性，也能通过抑制重组扩散开来，据此预测适应性差异会定位于倒位内 [31]。已有典型案例符合这一预测。例如 *Drosophila pseudoobscura* 与 *D. persimilis* 中关联杂种不育和雌性偏好的固定倒位 [30]，以及 *Mimulus guttatus* 中经交互移植证实促进局部适应和生殖隔离的倒位 [32]。综述报道倒位在分类群中广泛存在 [48]，但选择、漂变、突变和重组会随倒位的生命周期和分布范围不断变化，倒位如何演化仍不清楚 [47]。目前的群体基因组学也主要聚焦大效应倒位和基因重复，尚未覆盖结构变异的全部谱系 [49]。

### 12b.10.6 气候变化下张力带有多稳定？

一些杂交区在数十年或更长时间里显得稳定，包括秘鲁的 *Heliconius* 杂交区 [21] 与滨海阿尔卑斯山的 *Podisma pedestris* [22]。但移动的案例同样不少。2007 年的一篇综述列出了 23 个有移动观察证据的实例和 16 个可解读为移动的分子渐渗模式实例，气候变化正是被评估的因素之一 [35]。在 *Poecile atricapillus* 与 *P. carolinensis* 中，*P. carolinensis* 的分布北界追踪了冬季最低气温，基因组数据显示其在十年间向北移动 [61]。综述报道，监测杂交区有助于理解当代气候变化下分布区边界的移动 [62]，但涉及数百年或数千年尺度历史移动的大多数证据线索仍难以直接解读 [63]。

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
