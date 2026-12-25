# 第 12 章 渐渗与杂交物种形成

**地位：渐渗已验证；同倍体杂交物种形成部分验证。** 基因组数据表明，物种间基因流很常见。渐渗等位基因可以带来适应优势，如藏族人的 EPAS1、Heliconius 的拟态基因和玉米的高地适应；同时，大量渐渗祖先成分会被选择清除。杂交也能产生新物种。在植物中，异源多倍化最为明确；不改变倍性的杂交物种形成只在少数案例里有强证据，如野生向日葵和意大利麻雀。

本仓库相关条目：[introgression-hybrid-swarm](../../theories/introgression-hybrid-swarm/THEORY.md)、[rieseberg-complementary-gene-hybrid-speciation](../../theories/rieseberg-complementary-gene-hybrid-speciation/THEORY.md)、[hybrid-zone-dynamics](../../theories/hybrid-zone-dynamics/THEORY.md)、[barton-hybrid-sink-barrier](../../theories/barton-hybrid-sink-barrier/THEORY.md)、[bateson-dobzhansky-muller-incompatibilities](../../theories/bateson-dobzhansky-muller-incompatibilities/THEORY.md)、[allopolyploidy-secondary-polyploidy](../../theories/allopolyploidy-secondary-polyploidy/THEORY.md)。

## 12.1 内容与历史

### 12.1.1 理论的陈述

渐渗指等位基因经由杂交和反复回交，从一个物种或群体进入另一个物种或群体。Abbott 等指出，杂交对物种形成有相反作用：它能借基因流减缓或逆转分化，也能靠适应性渐渗加速分化，还能通过异源多倍化几乎瞬间产生新物种 [2]。物种边界呈半透性。Harrison 和 Larson 强调，基因交换的强度在基因组各处并不相同 [3]。Mallet 把杂交比作对基因组的入侵：外来等位基因进入受体群体，随后接受选择与重组过滤 [87]。

近期的基因组分析表明，许多昆虫、脊椎动物、微生物和植物的近缘类群呈网状系统发育。在多细胞真核生物中，近缘种间的杂交与渐渗在打破严格树状系统发育方面，可能比水平基因转移更重要。这种影响遍及生命之树各处，不限于末端的近期物种 [39]。全基因组研究已在哺乳动物、鸟类、鱼类、真菌和昆虫等多样化类群中记录到古老杂交，也在越来越多系统中发现适应性渐渗。证实其适应功能却依然困难 [40]。Payseur 和 Rieseberg 综述这些基因组证据后认为，杂交究竟阻碍还是促进物种形成，取决于基因流与生殖隔离之间的平衡 [86]。

同倍体杂交物种形成的要求严得多。它规定杂种谱系在染色体数目不变的前提下，与两个亲本都有生殖隔离，且隔离必须由杂交造成 [10, 70]。异源多倍化靠染色体加倍恢复配对，一代或几代内就能确立新物种。同倍体途径缺少这种即时屏障，只能从亲本不相容、染色体重排或生态新奇中组装出隔离 [70, 85]。

### 12.1.2 历史与关键论文

植物学家长期认为杂交（尤其是随后发生染色体加倍的异源多倍化）是新物种的重要来源。动物学界却一度轻视杂交。Mallet 汇总了新的遗传证据，表明不伴随多倍化的杂交物种形成在植物和动物中都比想象的更常见 [1]。Rieseberg 综述了同倍体杂交物种形成的实验、理论与经验研究，认为这一过程可行，但条件严格：快速的染色体进化和适宜的杂种生境会促进它 [70]。1997 年，他统计当时得到严格记录的植物自然案例仅有八个 [70]。

全基因组渐渗检验来自人类进化研究。尼安德特人基因组序列表明，它与现代欧亚人共享的变异多于撒哈拉以南非洲人，说明曾有基因流进入非洲以外人群的祖先 [4]。Green 等用 ABBA 和 BABA 两种不一致位点模式的计数定义了 D，估算出非洲以外现代人基因组的 1–4% 来自尼安德特人 [4]。对有序组合 (P1, P2, P3, O)，D = (nABBA − nBABA) / (nABBA + nBABA)。其中 ABBA 指 P2 与 P3 共享衍生等位基因、P1 携带祖先等位基因，BABA 指 P1 与 P3 共享衍生等位基因（图 12.3） [4, 5]。Durand 等推导了 D 统计量的期望，用来比较四分类群树中的 ABBA 和 BABA 两种不一致基因树。它对祖先群体大小不敏感，但假设祖先群体随机交配 [5]。使用群体样本时，统计量改用衍生等位基因频率。在位点 i，

C_ABBA(i) = (1 − p_i1) p_i2 p_i3 (1 − p_iO)，
C_BABA(i) = p_i1 (1 − p_i2) p_i3 (1 − p_iO)，

且 D = Σ(C_ABBA − C_BABA) / Σ(C_ABBA + C_BABA) [5, 17]。Patterson 等将这些统计量与相关的 f 统计量发布为 ADMIXTOOLS，包含 f4 统计量和 f4 比值：在给定系统发育下，两个 f4 统计量之比即可估计混合比例 [6]。四群体统计量写作 f4(P1, P2; P3, P4) = E[(p1 − p2)(p3 − p4)]。无基因流时，D 所检验组合的 f4 为零。有基因流时则不为零 [6, 91]。Reich 等用相关 f 统计量重建了印度人群历史 [92]。Peter 随后综述了 f 统计量如何度量共享漂变，并指出混合检验可读作对系统发育枝长的检验 [91]。

2014 年，Sankararaman 等在 1,004 个现代人基因组中系统推断了尼安德特人单倍型。高频区富集角蛋白丝基因，而尼安德特人祖先成分偏少的区域富集基因，说明存在清除尼安德特人遗传物质的选择 [26]。到 2015 年，Racimo 等综述了检测现代人基因组中古人类渐渗片段并检验正选择的统计方法，指出越来越多证据支持有益古人类变异曾加速适应 [37]。窗口 D 不适合定位渐渗位点。Martin、Davey 和 Jiggins 证明了这一点，并提出 fd 作为混合比例的有界局部估计量 [17]。Malinsky、Matschiner 和 Svardal 后来在 Dsuite 中实现了 D、f4 比值、fd、fdM 和 f-branch 统计量，用于多群体间的基因组尺度比较 [69]。

## 12.2 预测

### 12.2.1 基因树不对称与 ABBA–BABA 统计量

无基因流时，不完全谱系分选使 ABBA 和 BABA 位点模式同样常见；P3 与 P2 之间的基因流则造成 ABBA 过量，使 D > 0（图 12.2） [5]。在多物种溯祖模型下，只要谱系未在物种树内部枝上溯祖，就会出现不一致基因树；若祖先群体随机交配，两种不一致拓扑概率相等 [123]。Patterson 的 D 正是对这种不对称的全基因组检验。相邻位点并不独立。标准误因此须用分块刀切法估计 [5]。

D 不是混合比例的估计量。Green 等为此提出了一个 f 估计量，将 D 的观测分子与假设用 P3 第二个样本替换 P2 时的期望分子相比较 [4, 5]。Martin、Davey 和 Jiggins 进一步给出窗口化的动态版本，

fd = S(P1, P2, P3, O) / S(P1, PD, PD, O)，

其中 S 是 D 的分子，PD 代表该位点上衍生等位基因频率更高的 P2 或 P3 [17]。分母是供体与受体完全同质化后的期望 S 统计量，因此 fd 能估计局部渐渗比例，更适合扫描渐渗位点（图 12.3） [17]。小窗口中仍有例外。当分母接近零时，fd 仍可能落到 [0, 1] 之外。Malinsky 等于是定义了 fdM：当 P2 的衍生等位基因频率不低于 P1 时等于 fd，否则将分母翻号。这样 fdM 在无渐渗时围绕零分布，也能度量 P3 与 P1 或 P2 之间的共享 [69, 128]。Dsuite 还计算 f-branch 统计量，把相关的 f4 比值信号分配到系统发育的特定枝上 [69]。

对 ((P1, P2), P3), O 的 Wright–Fisher 模拟显示了同样的定性规律（图 12.5a）。在较近的 P1–P2 分化后，全基因组平均 D 从 f = 0 的 0.025 升至 f = 0.30 的 0.278，fd 从 0.009 升至 0.187。在更早的分化后，同一 f 范围内 D 从 0.052 升至 0.591，fd 从 0.006 升至 0.236。D 和 fd 都随替换比例上升。但两者都不等于 f，因为漂变、不完全谱系分选以及供体与受体的频率对比都会进入统计量。

Pease 和 Hahn 将 ABBA–BABA 检验扩展到五分类群系统发育，即便多次物种形成接连发生，也能判定渐渗的供体和受体 [90]。相关工具不止于四或五分类群检验。Hibbins 和 Hahn 综述了基于多物种溯祖模型的系统发育基因组学方法，从 D 统计量一直覆盖到系统发育网络，并总结了不同渐渗方式预期留下的基因组信号 [68]。

![图 12.7](../figures/ch12/fig12_7_introgression_abba_baba_gene_trees.png)

**图 12.7. 不对称基因树与检验基因渗入的 ABBA–BABA（Patterson D）统计量。** 四分类单元物种树为 (((P1, P2), P3), O)，A 为祖先等位基因，B 为衍生等位基因；位点模式按 P1、P2、P3、O 的顺序书写。(a) 只有不完全谱系分选（ILS）时，两类不一致基因树 ((P2, P3), P1), O（ABBA：P1 = A，P2 = B，P3 = B，O = A）与 ((P1, P3), P2), O（BABA：P1 = B，P2 = A，P3 = B，O = A）出现的概率相等。因此位点计数对称，n(ABBA) ≈ n(BABA)，D ≈ 0。BABA 树的末端按 P1、P3、P2、O 的顺序绘制，所以圆圈从左到右读作 B、B、A、A。(b) 从 P3 向 P2 的基因渗入使 ((P2, P3), P1), O 这种基因树比 ILS 基线更常见，因此 ABBA 位点多于 BABA 位点，D = (n(ABBA) − n(BABA)) / (n(ABBA) + n(BABA)) > 0 [5]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [5]。

### 12.2.2 不完全谱系分选、祖先群体结构及其他混杂因素

不完全谱系分选让 ABBA 与 BABA 等频出现，只会增大 D 的方差，不造成系统性过量 [5, 123]。祖先群体结构却会造成这种过量。Slatkin 和 Pollack 表明，祖先物种中持续的再分化会使两种不一致基因树的频率失衡；若再分化极端，其中一种不一致基因树甚至比一致基因树更可能 [94]。Durand 等也指出，D 统计量假设祖先群体随机交配 [5]。Eriksson 和 Manica 构建了现代人与尼安德特人的空间显式模型，显示空间结构也能产生与杂交归因相似的共享多态性 [67]。Yang 等利用双重条件位点频谱分析认为，非洲内部的古老结构不太可能解释尼安德特人与非洲以外人群的过量相似 [93]。Theunert 和 Slatkin 后来证明，单凭 D 不能区分近期混合与祖先群体结构，须靠无条件频谱和连锁不平衡衰减来分开两类模型 [95]。Lohse 和 Frantz 对三个基因组做最大似然分析，在隔离–迁移模型下确认了尼安德特人向欧亚人的混合 [96]。

在同一模拟框架中，无基因流的随机交配使平均 D 为 0.019、fd 为 0.010。但在迁移率为 0.001 且 P2 与 P3 之间没有近期基因流的持续祖先结构下，平均 D 会升至 0.806，平均 fd 升至 0.659（图 12.5d）。相比之下，f = 0.25 的近期基因流仅给出 D = 0.252、fd = 0.158。高 D 同时相容于渐渗和祖先群体结构。单靠局部扫描无法定案。

### 12.2.3 选择对渐渗祖先成分的分选

外来等位基因在新背景中常常有害，渐渗祖先成分因此会在低重组区和受选择基因附近减少 [7, 8]。重组稀少时，外来位点会与连锁的有害等位基因一并被清除，高重组区因而保留了更多渐渗成分（图 12.4） [7, 62]。混合后，重组还会不断切短祖先片段。片段长度由此同时记录混合以来的时间与局部重组率 [100, 101, 102]。如果其中部分渐渗等位基因是适应性的，它们会在有利环境中升至高频，例如沿环境梯度上升（图 12.1） [9]。渐变群与杂交区如何作为基因流屏障发挥作用，见[第 12b 章](12b-clines-tension-zones-gene-flow-barriers.zh.md)。

一项单倍型模拟直接显示了这种分选：供体祖先成分以 0.25 的频率脉冲进入，供体携带六个效应为 s = 0.04 的有害等位基因（图 12.6）。第 40 代时，图谱长度 R = 0.10 摩尔根的平均供体祖先成分已降至 0.000；R = 0.40、1.00 和 2.00 时分别保留 0.029、0.086 和 0.122。高重组下片段缩短也更快。第 10 代时，R = 0.10 的平均供体片段为 27.06 个位点，R = 2.00 仅剩 4.07 个位点。若一个供体等位基因具有 0.08 的优势，在 R = 0.40 下它从 0.250 上升到第 40 代的 0.487，背景供体祖先成分降至 0.074，而仅有负荷的对照只保留 0.029。全基因组外来成分几乎被清空时，有益单倍型仍能留存高频。

### 12.2.4 杂交物种形成

同倍体杂交物种应携带亲本基因组的镶嵌，与双亲都有生殖隔离，且隔离源于杂交本身 [10]。Schumer、Rosenthal 和 Andolfatto 据此要求三类证据：与亲本的生殖隔离、杂种起源的遗传证据，以及杂交造成该隔离的证据 [10]。这三条很难同时凑齐。Rieseberg 此前论证，染色体重排和新的杂种生境会让这一结果更易发生 [70]。Gross 和 Rieseberg 强调生态选择，提出了检验同倍体杂交物种形成生态成分的明确方法 [82]。Buerkle 等的模拟同样表明，成种概率取决于隔离强度和杂种生境 [83]。不过学界标准尚未完全统一：Nieto Feliner 等指出，亲本基因组比例、隔离机制和所需隔离程度并无一致意见，同倍体杂交物种形成与适应性渐渗其实处在同一条连续谱上 [71]。

异源多倍化是另一条途径。杂交后的染色体加倍能恢复减数分裂配对，一步使新谱系与亲本隔离 [85]。

![图 12.8](../figures/ch12/fig12_8_homoploid_hybrid_speciation_routes.png)

**图 12.8. 同倍体杂交物种形成：染色体数目不变情况下的生殖隔离。** 两个二倍体亲本物种 A（2n，蓝色）和 B（2n，琥珀色）杂交，产生 F₁ 和重组杂交谱系，它们携带双亲的镶嵌基因组，倍性不变（仍为 2n），没有染色体加倍。随后可以通过三条途径与双亲形成生殖隔离。(a) 染色体或核型隔离：重排的染色体片段分选成一种新核型，纯合时可以育，而与任一亲本回交时会出现配对紊乱、育性下降。(b) 生态分化：亲本性状的超亲组合使杂交谱系能够定殖双亲都不占据的极端或新生境，例如生长在沙丘、荒漠地表和盐沼中的杂交向日葵。(c) 空间或地理隔离：物理屏障限制了与亲本的回交，使杂交群体能够独立分化 [10, 15, 70]。异源多倍化是另一条途径，染色体加倍一步恢复配对并使新谱系隔离，图中未画出。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [10, 15, 70]。

## 12.3 支持证据

### 12.3.1 人类中的古人类渐渗

丹尼索瓦人基因组率先揭示，一个此前未知的古人类类群贡献了现代美拉尼西亚人 4–6% 的祖先成分 [118]。随后的高覆盖度丹尼索瓦人基因组，让学界得以直接估计其多样性及向现代人群的混合 [117]。阿尔泰尼安德特人基因组显示，尼安德特人、丹尼索瓦人与早期现代人之间发生过多次基因流 [116]。交流还是双向的。Kuhlwilm 等发现，约 10 万年前已有早期现代人的基因流进入阿尔泰尼安德特人的祖先 [119]。

藏族人携带一个与高海拔适应相关的 EPAS1 单倍型，源自丹尼索瓦人或其相关群体，其分布模式很难用不完全谱系分选解释 [11]。候选区域长 32.7 kb。其中的五位点基序 AGGAA 与丹尼索瓦人单倍型一致，在测序的 40 名藏族人中常见，在同批 40 名汉族个体中为零，在全球样本中也几乎不存在 [11]。这一单倍型来自东亚特有的丹尼索瓦人渐渗事件，在正选择启动前长期处于选择中性，正选择可能与末次盛冰期后人类在青藏高原的永久定居同时期 [38]。Racimo、Marnetto 和 Huerta-Sánchez 综述了检验适应性渐渗的单倍型和频率统计量，并指出渐渗本身会改变这些统计量，因此扫描渐渗区的选择信号须使用包含渐渗历史的零模型 [112]。

### 12.3.2 Heliconius 的拟态

三个共拟态物种 H. melpomene、H. timareta 和 H. elevatus 曾在控制拟态斑纹的两个区域交换基因 [12]。Martin 等在全基因组水平发现了 Heliconius 物种间伴随基因流完成物种形成的证据 [129]。Pardo-Diaz 等测序了红色斑纹位点的连锁区与非连锁区，在体色斑纹基因下游 70 kb 处找到一个片段。该片段在 H. melpomene、H. cydno、H. timareta 和 H. heurippa 中几乎完全对应基因型与表型，符合红色斑纹等位基因的适应性渐渗 [77]。基因流的影响远不止拟态位点。在二十个 Heliconius 基因组组装中，基因流掩盖了基因组大部分区域的古老演化关系；低重组区和基因丰富区的渐渗位点占比偏低，与清除连锁不相容外来等位基因的预期相符 [62]。Martin 等后来证明，重组率变异塑造了蝴蝶基因组上的渐渗屏障，这与许多位点共同构成隔离时的预测一致 [98]。

### 12.3.3 动物总体情况

Hedrick 将适应性渐渗与新突变和现存变异作比较，列举了 MHC 基因、小鼠抗药性、狼的黑色毛色和达尔文雀喙性状等例子 [13]。Anderson 等表明，北美灰狼的黑色 K 位点突变来自与家犬的过去杂交，在森林生境中升至高频并带有正选择分子信号 [108]。Jones 等发现，雪鞋兔的棕色冬毛由 Agouti 的顺式调控变异控制，很可能起源于渐渗的黑尾杰克兔等位基因，在冬季少雪环境中扫荡至高频 [107]。Norris 等报道，随着药浸蚊帐使用增加，Anopheles gambiae 与 A. coluzzii 之间发生了抗药性的适应性渐渗 [109]。Edelman 和 Mallet 认为，渐渗是重要的适应变异来源，物种扩张分布区或面对环境变化时更是如此 [14]。这种变异甚至能驱动适应性辐射。Seehausen 论证，杂交可以提供推动适应性辐射的变异 [88]。Meier 等在慈鲷中看到，两个分化谱系杂交产生的等位基因变异（包括一个视蛋白基因上的变异），后来被分选进快速形成的维多利亚湖地区物种群 [121]。

### 12.3.4 针对渐渗的选择

Schumer 等在三个剑尾鱼杂交群体的 690 个个体中推断了祖先成分。在这三个群体中，次要亲本的祖先成分都在高重组、受选择位点较少的区域更常见，人类与古人类的混合也有同样格局 [7]。单靠有害变异就能产生这种相关。模拟显示，仅有害变异即可驱动该模式，且混合还能暂时降低小群体的负荷 [8]。Harris 和 Nielsen 根据尼安德特人的近交程度和突变适合度效应推算，尼安德特人的平均适合度比现代人至少低 40%，无需引入上位效应就能预测基因附近尼安德特人渐渗的减少 [33]。Moran 等综述了杂交的基因组后果及塑造杂种选择的各类变量 [99]。Cruickshank 和 Hahn 重新分析了物种形成的基因组岛，指出许多表面上的岛反映的是局部多样性降低，与基因流下降无关，因此局部渐渗下降必须和局部多样性下降区分开 [130]。

### 12.3.5 同倍体杂交物种

连锁图谱显示，杂交向日葵 Helianthus anomalus 相对亲本 H. annuus 和 H. petiolaris 发生了广泛基因组重排。这些重排既含亲本已有的结构差异，也含成种过程中新产生的重排 [64]。Ungerer 等估计了 H. anomalus 中亲本染色体区块的大小，检验了杂交物种形成可以快速完成的预测 [81]。野生向日葵的极端生境种都是古老杂种。它们的大部分性状差异可由合成杂种中的互补基因作用重现，且涉及相同的亲本染色体片段组合 [15]。这三个杂交物种是沙丘上的 H. anomalus、荒漠地面的 H. deserticola 和盐沼中的 H. paradoxus [15]。

意大利麻雀的基因组是两个亲本物种的镶嵌，新分化集中在 Z 染色体和区分物种的性状相关基因上 [16]。Hermansen 等对 751 只麻雀的 14 个微卫星位点做了基因分型，发现 Passer italiae 在整个繁殖区内都是家麻雀与西班牙麻雀的混合，并携带表明基因流屏障的线粒体和核组合 [78]。两类屏障维持了它的独立。Trier 等报道了意大利麻雀与亲本间的线粒体–核以及性连锁生殖屏障 [79]。Runemark 等测序了四个岛屿群体，发现当地已形成若干杂种基因组组合，但某些区域始终来自同一亲本 [80]。

达尔文雀留下了杂交成种的直接观测。一只跨岛迁徙个体与本地物种交配，形成了能自我延续且与两个亲本均存在生殖隔离的杂交群体 [43]。这只雄性 Geospiza conirostris 来自距 Daphne Major 超过 100 km 的 Española 岛；该谱系从第二代起内繁交配，仅三个世代便建立生殖隔离 [43]。此前的基因组测序也已在达尔文雀中表明存在广泛基因流，以及喙形位点 ALX1 上的共享单倍型 [120]。遗传标记还支持把亚马孙地区的金冠娇鹟解释为鸟类杂交物种 [44]。

Mavárez 等提出 Heliconius heurippa 是杂交物种：他们杂交 H. melpomene 和 H. cydno 重现了它的中间型翅斑，交配偏好实验显示 heurippa 表型使其与两个亲本物种生殖隔离 [72]。Salazar 等补充了遗传证据，表明这种用于配偶选择的斑纹可由 H. melpomene 红色带渐渗进入 H. cydno 背景而成 [73]。Melo 等也表明，杂种间的选型交配能为杂交物种形成提供途径 [74]。反对解释同样存在。Brower 综述了 heurippa 的证据，认为 H. cydno 边缘群体先出现红色斑纹突变，随后发生拟态趋同也能解释这一表型 [75]。Jiggins 等则把 Heliconius 中的杂交性状物种形成当作假说，强调隔离判据与杂种起源判据仍须同时满足 [76]。

## 12.4 反面证据与难点

### 12.4.1 杂交物种形成很少得到强支持

Schumer、Rosenthal 和 Andolfatto 提出同倍体杂交物种形成的判据后得出结论：杂交虽常见，但它在物种形成中起作用的强证据只限于少数案例 [10]。Rieseberg 1997 年仅统计到八个严格记录的植物案例，已提示这一过程远不如普通分化和异源多倍化常见 [70]。Nieto Feliner 等回应称，过于严格的判据可能掩盖介于适应性渐渗与杂交物种形成之间的案例 [71]。Yakimowski 和 Rieseberg 综述了一个世纪以来结合遗传学与生态学的同倍体杂交研究 [84]。分歧在判据满足的频率，不在杂交本身。

### 12.4.2 D 不是渐渗图谱

在小的基因组窗口中，D 在有效群体小的地方偏高，离群值因此聚集在低多样性区。定位渐渗位点应改用 fd [17]。Martin、Davey 和 Jiggins 将 fd 定义为 fd = S(P1, P2, P3, O) / S(P1, PD, PD, O)，其中 S 为 D 的分子，PD 是该位点衍生等位基因频率更高的 P2 或 P3。与窗口 D 不同，fd 不会仅仅因为多样性低而偏高（图 12.3） [17]。

图 12.5b 的模拟给出了定量对比。f = 0.25 的基因流发生后，5 个 SNP 窗口中平均窗口 D 为 0.343，80 个 SNP 窗口中为 0.249；平均窗口 fdM 分别为 0.051 和 0.098。无基因流时，窗口 D 的标准差从 5 个 SNP 的 0.646 降到 80 个 SNP 的 0.314，fdM 的标准差从 0.209 降到 0.086（图 12.5c）。同一零模型下，D > 0.5 的比例在 5 个 SNP 时达 0.295，80 个 SNP 时为 0.074；fdM > 0.5 仅占 0.024 和 0.000。窗口 fd 本身不总是有界：5 个 SNP 窗口中其取值从 −42.667 到 2.639，而 fdM 稳定保持在 −0.975 到 1.000 之间。

祖先群体结构也会推高 D 值 [5, 67, 94]。敏感性分析表明，D 主要取决于按分化以来世代数缩放的群体大小；当群体大小相对枝长较大时，使用该统计量须保持审慎 [42]。零模型依然不能省。Twyford 和 Ennos 综述新一代测序如何改变杂交与渐渗检测时强调，基因组扫描仍需要群体历史零模型 [89]。

### 12.4.3 中性或有害的渐渗

渐渗未必有益。大量渐渗祖先成分会被选择清除 [7]，渐渗片段也可能携带有害变异或降低产量 [18, 19]。Currat、Ruedi、Petit 和 Excoffier 表明，入侵群体可以从本地居民获得很大一部分基因，因此渐渗的地理格局既可以记录分布区扩张，也可以记录适应性交换 [127]。

### 12.4.4 区分渐渗与共同祖先

共享单倍型可能源自不完全谱系分选。区分两者需要单倍型长度、分化度或明确模型 [11, 17]。Joly、McLenachan 和 Lockhart 提出了一项统计检验，核查遗传距离是否小于仅由不完全谱系分选预期的距离 [124]。Degnan 和 Rosenberg 综述了多物种溯祖模型下的基因树不一致，任何渐渗检验都必须超过这一零模型 [123]。

## 12.5 地位与理由

### 12.5.1 地位标签及其理由

**渐渗：已验证。同倍体杂交物种形成：部分验证。** 物种间基因流已在许多类群中被多种独立方法检出 [4, 12, 14]，适应性渐渗也有功能和环境证据支持 [9, 11]。同倍体成种的硬证据却很少。不伴随多倍化的杂交物种形成只在少数系统中满足严格判据 [10, 15, 16]。

### 12.5.2 什么结果会改变判断

确认同倍体杂交物种形成须同时具备三项证据：亲本祖先成分镶嵌、与双亲生殖隔离，以及杂交造成该隔离的证据 [10]。全基因组综述指出，新报道的同倍体杂交物种形成事件已有数起，但确定它们在自然界中的频率依然困难 [40]。近年鸟类研究添上了新案例。达尔文雀中记录到一个有系谱记录且生殖隔离的谱系 [43]，金冠娇鹟则演化出了独特的金色炫耀冠羽 [44]。HyDe-CNN 允许位点连锁，经溯祖模拟训练和测试后可在候选杂交情景间做模型选择，已应用于 Heliconius 蝴蝶 [45]。如果在多样化的演化支中发现更多同时满足全部三项判据的系统，同倍体杂交物种形成的地位评级有望提升；只有当祖先群体结构和不完全谱系分选能够解释跨类群的基因流信号时，渐渗才会失去“已验证”的评级。

## 12.6 植物、作物与葡萄

### 12.6.1 植物

Suarez-Gonzalez、Lexer 和 Cronk 认为，植物适应性渐渗研究应结合渐渗、选择、表型和适合度四类证据。后两类却很少被实测 [20]。Whitney、Randell 和 Rieseberg 在向日葵中补上了这些数据：与 H. debilis 形成的稳定杂种 Helianthus annuus texanus，在两个同质园中的种子产量平均比 H. a. annuus 高 55%，抗虫性状也向抗性更强的 H. debilis 亲本偏移 [110]。同一团队后来在杂交分布区内测量了 10 个性状，其中 8 个符合 H. debilis 向 H. annuus 渐渗非生物耐受性状的模式 [111]。

在奥地利阿尔卑斯山蛇纹岩土壤上的同源四倍体 Arabidopsis arenosa 中，若干带选择性扫荡信号的等位基因看来是从 A. lyrata 渐渗而来 [65]。Populus trichocarpa 第 15 号染色体的一个端粒区域携带 P. balsamifera 祖先成分，含有 PRR5 和 COMT1 等局部适应候选基因 [66]。作物也保留了这类交换。Burgarella 等指出，尽管遗传变异性降低，大多数作物仍与野生近缘种交换等位基因；筛选栽培基因库中已有的野生渐渗，有望发掘出助力作物适应环境变化的多样性 [58]。Soltis 和 Soltis 综述了杂交在植物物种形成中的更广泛作用，涵盖同倍体杂交物种形成和异源多倍化 [85]。

### 12.6.2 玉米

Hufford 等分析了九个同域玉米–mexicana 群体的 189 个个体，发现除杂交不亲和位点和驯化位点附近外，双向渐渗均存在，并有证据提示高地玉米含适应性 mexicana 等位基因 [21]。Calfee 等发现，玉米中的 mexicana 祖先成分大多在 1,000 多代以前渗入，在低重组区和驯化基因附近减少，并随海拔升高而增加（图 12.1） [9]。Yang 等将现代玉米追溯到驯化开始约 4,000 年后，古代玉米与 mexicana 在墨西哥高地的混合 [22]。这种渐渗还降低了高地玉米的有害等位基因比例 [23]。具体位点也已陆续定位。其中包括改变光合作用和叶绿体生理基因表达的 13 Mb 倒位 Inv4m [55]，以及调节磷脂酰胆碱水平、并部分通过提早开花产生适应性效应的磷脂酶基因 HPC1 [56]。

### 12.6.3 向日葵

野生渐渗给栽培向日葵带来了 3,000 多个新基因，降低了编码序列中的负荷，但大多拉低了产量和品质。远缘物种的渐渗更常有害 [19]。

### 12.6.4 葡萄

Myles 等发现，栽培葡萄进入欧洲时曾接收当地野生葡萄的渐渗 [24]。Zhou 等估计，野生与栽培葡萄样本大约在 2.2 万年前分化，此后栽培谱系的有效群体大小持续下降 [125]。有效群体大小的变化并不单调。Liang 等重测序了 472 份葡萄属材料（覆盖 60 个现存物种中的 48 个），发现驯化葡萄近期先扩张后收缩，环黑海地区的栽培品种具有不同于其他驯化品种的群体历史 [126]。

关于葡萄驯化次数，学界尚有分歧。Dong 等用 3,525 份材料推断，葡萄约在 1.1 万年前于西亚和高加索同时驯化，其中西亚驯化的葡萄向欧洲扩散时与古老的西部野生生态型发生了渐渗 [25]。TreeMix 推断出两条来自西部野生生态型 Syl-W 的迁移边：一条指向欧洲酿酒葡萄类群祖先群体，估计权重 0.114；另一条指向西欧酿酒葡萄类群，权重 0.292 [25]。另一项对 204 个 Vitis vinifera 基因组的分析却支持西亚单次驯化，随后叠加了来自欧洲野生群体的大量且广泛的渐渗 [57]。Xiao 等发现，过去约 2,000 年中欧洲野生葡萄持续向酿酒葡萄发生基因流；渐渗区富集芳香相关基因，但也提高了有害负担 [18]。葡萄品种靠克隆繁殖，广泛种植的品种在栽培期间会不经重组地反复复制渐渗片段。尽管纯化选择强烈，结构变异仍会在克隆繁殖的葡萄谱系中以隐性杂合子形式积累 [50]。

## 12.7 用公开数据检验

### 12.7.1 数据

四分类群全基因组是最低配置。分析至少需要三个内类群加一个外类群，如玉米、mexicana 和 parviglumis 配 Tripsacum，或栽培葡萄、欧洲野生葡萄和亚洲野生葡萄配另一个葡萄属物种 [9, 18]。

### 12.7.2 工具

D 和 f 统计量可用 ADMIXTOOLS 计算 [6]。D、f4 比值、fd、fdM 和 f-branch 可由 Dsuite 一次给出 [69]。五分类群定向用 DFOIL [90]，杂交检测用 HyDe [122]，群体分裂和混合边用 TreeMix [97]。局部祖先模型可选用 Gravel 综述的那一类 [102]。零模型则用 msprime 模拟。

### 12.7.3 分析

分析可按五步推进。(1) 计算全基因组 D，并用分块刀切法估计标准误 [5]。(2) 避开窗口 D，改用 fd、fdM 或局部祖先定位渐渗区 [17, 69]。(3) 检验渐渗祖先成分是否与重组率和基因密度相关 [7, 9]。(4) 候选适应性渐渗须在受体中高频、单倍型长，且与环境或表型有联系 [20]。(5) 将 D 的结果对照祖先群体结构模型和单倍型长度，因为单凭 D 无法区分近期混合与持续结构 [67, 95]。

以下脚本复现本章各数值图。[`scripts/ch12_introgression_figures.py`](../scripts/ch12_introgression_figures.py) 模拟不完全谱系分选和基因流下的 D（图 12.2）。[`scripts/fig12_3_abba_baba_fd.py`](../scripts/fig12_3_abba_baba_fd.py) 绘制 ABBA–BABA 模式和 fd 的分母（图 12.3）。[`scripts/fig12_4_recombination_barrier.py`](../scripts/fig12_4_recombination_barrier.py) 绘制重组屏障（图 12.4）。[`scripts/fig12_5_d_versus_fd.py`](../scripts/fig12_5_d_versus_fd.py) 模拟窗口 D、fd 和 fdM（图 12.5）。[`scripts/fig12_6_purging_tracts.py`](../scripts/fig12_6_purging_tracts.py) 模拟混合后的清除和片段长度衰减（图 12.6）。

### 12.7.4 什么结果会推翻这一理论

对渐渗而言，若在所有疑似存在基因流的案例中，一旦对祖先结构和速率变异建模，D 统计量都归零，该理论就会被推翻。杂交物种形成则看隔离。若候选杂种谱系与其亲本之间没有生殖隔离，这一主张就不成立。

## 12.8 近年新发现（2015–2026）

### 12.8.1 现代人类中古人类渐渗图谱

2014 年，一项涵盖 1,004 名现代人类的尼安德特人单倍型图谱报道了高频区角蛋白丝基因富集、疾病风险等位基因，以及 X 染色体上尼安德特人祖先成分约五倍的减少 [26]。Vernot 等调查了含 35 名美拉尼西亚群岛个体在内的全球古人类序列：所有受检非非洲基因组都有尼安德特人 DNA，但显著的丹尼索瓦人成分仅见于美拉尼西亚人，提示多次尼安德特人杂交和一次丹尼索瓦人杂交 [27]。在来自 120 个群体的 257 个高覆盖度基因组（含 20 名大洋洲人）中，Sankararaman 等测得大洋洲人的丹尼索瓦人片段平均长于尼安德特人片段（p = 0.00004），说明丹尼索瓦人混合更近；南亚人的丹尼索瓦人成分也高于模型预期（p = 0.0013） [28]。两类祖先成分在基因附近、X 染色体及睾丸表达基因附近均减少（丹尼索瓦人 p = 1.2 × 10⁻⁷ 至 3.2 × 10⁻⁷；尼安德特人 p = 2.2 × 10⁻³ 至 2.9 × 10⁻³）。这提示分化超过 50 万年的人类群体混合后，男性生育力下降可能是普遍特征 [28]。丹尼索瓦人混合次数随后被改写。一项对 5,639 个欧亚和大洋洲基因组开展的不依赖古人类参照序列分析，在东亚、南亚人群和巴布亚人中检出两个与阿尔泰丹尼索瓦人相似度不同的组分，表明混合至少发生过两次 [29]。

在不依赖现代参照群体的情况下，将 IBDmix 应用于 2,504 名多样化个体后，非洲个体中显露出比先前认为更强的尼安德特人祖先成分。这可由主要来自欧洲人祖先的回迁，以及早期人类向尼安德特人的基因流解释 [30]。在跨越过去 5 万年的 300 多个基因组中，Iasi 等将绝大多数尼安德特人基因流归因于 5.05 万至 4.35 万年前一段共同的持续时期，随后迅速发生了大部分正选择和负选择 [31]。无参照检测也在推进。Skov 等跳过古人类参照基因组，用未混合的外类群检测了古人类渐渗 [114]；Steinrücken 等则发展了基于模型的尼安德特人渐渗祖先成分方法，并检查它在 X 染色体上的分布 [115]。

免疫系统是古人类渐渗的常见靶标。Dannemann、Andrés 和 Kelso 报道，渐渗的尼安德特人和丹尼索瓦人样单倍型对人类 Toll 样受体的适应性变异有贡献 [103]。Gittelman 等识别出 126 个高频古人类单倍型作为适应性渐渗候选靶标，富集 OAS1/2/3、TLR1/6/10 和 TNFAIP3 等免疫基因 [104]。Quach 等发现，遗传适应与尼安德特人混合共同塑造了人类群体的免疫系统 [105]。Enard 和 Petrov 还发现，现代人中又长又常见的尼安德特人祖先片段富集与病毒相互作用的蛋白质 [106]。

### 12.8.2 机器学习检测渐渗片段

Schrider 和 Kern 将监督式机器学习综述为计算群体基因组学的新范式，指出其性能优于竞争方法，却仍未得到充分利用 [46]。为定位渐渗位点，Schrider 等开发了 FILET (Finding Introgressed Loci via Extra-Trees)，结合两个群体的汇总统计量，检验效能更高，且多数情况下能推断供体和受体方向 [47]。应用于异交二倍体 Drosophila sechellia 和 D. simulans 时，FILET 支持可观的近期渐渗，其中部分可能具适应性，主方向是从 D. simulans 到 D. sechellia [47]。针对适应性渐渗，Gower 等用供体、受体及相关非渐渗群体的模拟基因型矩阵训练了卷积神经网络（CNN）。它无需解析性等位基因频率模型。训练后，模型即可区分适应性渐渗、中性演化与选择性扫荡 [48]。该 CNN 在模拟数据上即使面对未定相基因组也达 95% 准确率，在杂种优势下仅适度下降，并作为概念验证应用于已定相和未定相人类数据集，检测适应性渐渗候选区域 [48]。

为了在四分类群检验 (((P1, P2), P3), Out) 中纳入连锁位点，Blischak、Barker 和 Gutenkunst 开发了 HyDe-CNN，在窗口化的成对核苷酸分化度（dXY）矩阵上运行 CNN。经溯祖模拟训练后，它在宽广参数空间内准确选择了杂交模型，并应用于 Heliconius 蝴蝶 [45]。深度学习还能配合近似贝叶斯计算。Mondal、Bertranpetit 和 Lao 结合两者推断欧亚群体历史，发现证据支持所有亚洲和大洋洲群体存在第三次古人类渐渗，其来源与尼安德特人–丹尼索瓦演化支相关，或较早从丹尼索瓦谱系分化而出 [49]。此外，Setter 等开发了 VolcanoFinder，根据受选择渐渗等位基因周围预期的火山形多样性模式来扫描适应性渐渗 [113]。

### 12.8.3 作物及其野生近缘种中的渐渗与结构变异

在葡萄中，杂合霞多丽基因组的组装表明，有七分之一的基因因结构变异（SV）呈半合子状态；与野生祖先的群体比较显示，针对 SV（尤其是倒位和易位）存在强烈的纯化选择 [50]。但克隆繁殖庇护了这些变异。SV 仍在克隆繁殖的葡萄谱系中以隐性杂合子形式积累，并标记野生与栽培种分化的离群区域，包括性别决定位点和浆果颜色位点上的独立大型复杂倒位 [50]。在野生向日葵中，对 Helianthus annuus、H. petiolaris 和 H. argophyllus 共 1,506 个个体的重测序识别出 37 个非重组单倍型区块（1–100 Mbp）。这些区块频繁与 SV 相关，常常似乎代表来自其他可能已灭绝同属物种的渐渗，并控制包括 H. argophyllus 中 77 天开花时间差异在内的性状 [53]。在高地玉米中，跨九种组织的转录组分析表明，自 Zea mays ssp. mexicana 渐渗而来的 13 Mb 倒位 Inv4m 强烈影响光合作用和叶绿体生理基因的表达，尽管 Inv4m 内部的因果等位基因尚未确切识别 [55]。HPC1 位点上另一处高地 mexicana 渐渗携带一个损害蛋白质功能的多态性，它调节磷脂酰胆碱水平，并部分通过提早开花产生适应性效应 [56]。

另外两种作物的泛基因组研究报道了结构变异，但未将其描述为渐渗。在番茄中，对 100 个多样化品系的长读长测序捕获了 238,490 个结构变异，揭示不同基因型的大规模混杂，且 SV 改变了果实风味、大小和产量 [51]。基于 838 个基因组构建的图泛基因组，将 20,323 个表达和代谢物性状的平均估计遗传力从 0.33 提高到 0.41，增幅 24% [52]。大麦中同样检出大量大型倒位。20 个品种的染色体水平组装与 300 份种质库材料测序揭示，其中一个倒位可能是诱变育种的产物，另一个则与参与地理分布区扩张的位点紧密连锁 [54]。

## 12.9 常见错误

- 把 D 的数值读作混合比例。
- 用窗口 D 定位渐渗基因 [17]。
- 分母接近零时仍轻信小窗口的高 fd 值。有界替代量是 fdM [69]。
- 把 D > 0 直接当成近期基因流。这忽略了祖先群体结构建模 [67, 95]。
- 把任意杂种谱系称为杂交物种。杂交未必造成了生殖隔离 [10]。
- 仅凭高频就认定渐渗等位基因具适应性。这缺少群体历史与抗渐渗选择零模型 [8]。
- 把高分化基因组岛直接读成基因流屏障。局部多样性偏低也能造出同样格局 [130]。

## 12.10 未解决的问题

### 12.10.1 与现存变异和新突变相比，渐渗提供适应性等位基因的频率有多高 [13, 14]？

动物比较调查在记录新突变和现存变异的同时，也收录了 MHC 基因、小鼠抗药性、狼的毛色和雀类喙性状等适应性渐渗案例 [13]，并认为渐渗是重要的适应来源，在分布区扩张或环境变化期间更是如此 [14]。但验证渐渗区域的适应性功能仍然困难 [40]。植物研究也很少在渐渗和选择信号之外同时测量表型与适合度 [20]。渐渗的相对贡献至今不明。

### 12.10.2 已提出的同倍体杂交物种中有多少满足严格判据 [10]？

严格判据要求候选同倍体杂交物种同时具备亲本基因组镶嵌，以及因杂交产生的与双亲之间的生殖隔离，Schumer、Rosenthal 和 Andolfatto 认为强证据只限于少数案例 [10]。少数案例证据扎实。野生向日葵 [15] 和意大利麻雀 [16] 拥有强证据，近期鸟类研究又补充了一个有系谱追踪的达尔文雀谱系 [43] 和金冠娇鹟 [44]。Heliconius heurippa 仍有争议：实验室杂交和交配选择检验支持翅斑的杂种起源 [72, 73]，一篇综述却认为红色斑纹突变和拟态趋同也能解释同一表型 [75]。全基因组综述指出，新报道的同倍体杂交物种形成事件已有数起，但确定它们在自然界中的频率仍然棘手 [40]。HyDe-CNN 允许位点连锁，经溯祖模拟训练和测试后可在候选杂交情景间做模型选择，已应用于 Heliconius 蝴蝶 [45]。

### 12.10.3 在葡萄这样的克隆作物中，有多少渐渗负荷隐藏在杂合子中，育种能否把它与有用的野生等位基因分开 [18]？

在酿酒葡萄中，过去约 2,000 年间来自欧洲野生葡萄的持续基因流使渐渗区富集了芳香相关基因，也提高了有害负担 [18]。霞多丽中有七分之一的基因因结构变异呈半合子状态；尽管纯化选择强烈，这些结构变异仍会在克隆繁殖谱系中以隐性杂合子形式积累 [50]。代价并不限于葡萄。栽培向日葵中的野生渐渗大多降低了产量和品质 [19]。克隆繁殖不经重组直接复制渐渗片段（见 12.6.4 节），连锁的有害变异因此获得庇护。已有研究提出筛选栽培基因库中已有的野生渐渗，用于指导作物适应与育种 [58]。

### 12.10.4 渐渗 DNA 中有多少是适应性的，有多少只是被容忍？

全基因组综述提示，适应性渐渗可能很常见，尽管许多物种间的渐渗变异在基因组大部分区域承受负选择 [41]。但高频并不等于一直有利。藏族人的 EPAS1 单倍型在正选择发生前长期处于选择中性 [38]，意味着如今高频的片段在其大部分历史中可能只是被容忍。在 Heliconius 蝴蝶中，渐渗位点在低重组区和基因丰富区占比偏低，但一个包含体色斑纹开关位点的倒位推断经由渐渗在谱系间转移 [62]。在人类中，Racimo 等指出推断古人类片段的正选择仍面临持续挑战 [37]；作物中检测适应性渐渗面临方法学障碍 [58]，植物研究也很少测量表型和适合度 [20]。

### 12.10.5 有害渐渗在哪里、以多快速度被清除？

在人类中，丹尼索瓦人和尼安德特人祖先成分在基因附近、X 染色体上以及睾丸表达基因附近均有所减少 [28]。基于模型的分析将清除主要归因于小群体尼安德特人携带的大量弱有害等位基因 [32]，或更高的尼安德特人突变负荷，无需引入上位效应 [33]。清除持续了多久却有分歧。Petr 等在考虑非洲与非非洲人群间的基因流后发现，过去 5.5 万年中并不存在全基因组范围内对尼安德特人 DNA 的长期清除，且调控区的选择最强 [34]。数学模型和全基因组模拟预测，清除在混合后早期世代最为迅速，且取决于总体重组 [36]；估计选择强度和时间的方法也已应用于 Mimulus guttatus [35]。

### 12.10.6 在快速辐射中如何区分不完全谱系分选与渐渗？

对 D 统计量的敏感性分析表明，不完全谱系分选会稀释信号，是基因流检测的主要混杂因素 [42]。在马拉维湖慈鲷中，73 个物种共 134 个个体的测序测出平均种间分化仅 0.1–0.25%，共享杂合度达 82%，单一物种树已不足以概括其演化关系 [59]。Anopheles gambiae 复合群中广泛的常染色体渐渗，使全基因组一致树偏离了最常位于 X 染色体上的历史分支顺序 [61]。在 20 个 Heliconius 基因组组装中，基因流也掩盖了大段区域的古老演化关系 [62]。低重组区有时保留了树状信号。在十种野生二倍体草莓中，低重组区的不完全谱系分选和渐渗均较少，集中保存了物种树信号 [63]；针对 155 个 Drosophila 基因组的互补系统发育基因组学检验，则检出了广泛的古老与近期渐渗 [60]。

## 图

![图 12.1](../figures/ch12/published/calfee2021_fig2.png)

**图 12.1.** mexicana 祖先成分随海拔的分布。(A) 参照玉米、mexicana 和 parviglumis 个体的全基因组祖先成分估计（NGSAdmix），按采样地点分组。(B) 同域玉米（三角形）和 mexicana（圆点）个体（n = 305）的全基因组 mexicana 祖先成分沿海拔梯度的分布，按采样地点着色；直线为每个亚种的最佳线性拟合。原样转载自 Calfee E, Gates D, Lorant A, Perkins MT, Coop G, Ross-Ibarra J (2021) Selective sorting of ancestral introgression in maize and teosinte along an elevational cline. *PLoS Genetics* 17:e1009810, Figure 2. https://doi.org/10.1371/journal.pgen.1009810。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 12.2](../figures/ch12/fig12_2_d_statistic.png)

**图 12.2.** (a) 溯祖模拟得到的期望 D = (ABBA − BABA)/(ABBA + BABA)：P1、P2、P3 和外类群各取一个谱系，树为 ((P1,P2),P3),O，分化时间为 0.5、1.0 和 3.0（以 2N 代为单位），在时间 0.1 或 0.4 时 P2 谱系中有比例 f 追溯到 P3。位点模式与 P2 和 P3 共享（ABBA）或 P1 和 P3 共享（BABA）的内部枝长成正比，对 50,000 个位点求和。没有基因流时 D 接近零，小的偏差是抽样噪声。(b) 渐渗以外使 D 升高的因素。由 [`scripts/ch12_introgression_figures.py`](../scripts/ch12_introgression_figures.py) 生成，随机种子 20261126。

![图 12.3](../figures/ch12/fig12_3_abba_baba_fd.png)

**图 12.3.** (a) 四分类群树 ((P1, P2), P3), O，以及不一致的位点模式 ABBA 和 BABA。橙色表示衍生等位基因。D = (nABBA − nBABA) / (nABBA + nBABA) [4, 5]。(b) 全基因组 D 检验共享衍生等位基因是否过量。在小窗口中，多样性低时 D 的方差升高；fd 则用一个跟踪同样多样性的分母去除 D 的分子 S：fd = S(P1, P2, P3, O) / S(P1, PD, PD, O)，其中 PD 是衍生等位基因频率更高的 P2 或 P3 [17]。由 [`scripts/fig12_3_abba_baba_fd.py`](../scripts/fig12_3_abba_baba_fd.py) 生成。

![图 12.4](../figures/ch12/fig12_4_recombination_barrier.png)

**图 12.4.** (a) 示意图曲线：来自次要亲本并被保留的祖先成分随局部重组率升高。该曲线是示意，不是对已发表数据表的拟合；方向依据剑尾鱼杂交群体和 Heliconius 基因组 [7, 62]。(b) 连锁选择的解释：与有害等位基因保持连锁的外来等位基因在重组低的地方被清除，在重组高的地方有更多祖先成分被保留 [7, 62]。由 [`scripts/fig12_4_recombination_barrier.py`](../scripts/fig12_4_recombination_barrier.py) 生成。

![图 12.5](../figures/ch12/fig12_5_d_versus_fd.png)

**图 12.5.** ((P1, P2), P3), O 的 Wright–Fisher 模拟中的窗口 D、fd 和 fdM，随机种子 20261126。(a) 20 次重复的全基因组平均 D 和 fd，对 P2 单倍型被 P3 替换的比例 f 作图。在较近的 P1–P2 分化之后，D 从 f = 0 时的 0.025 上升到 f = 0.30 时的 0.278，fd 从 0.009 上升到 0.187。在更早的分化之后，D 从 0.052 上升到 0.591，fd 从 0.006 上升到 0.236。两个统计量都不等于 f。(b) f = 0.25 的基因流之后，5 个 SNP 窗口中平均窗口 D 为 0.343，80 个 SNP 窗口中为 0.249；平均窗口 fdM 分别为 0.051 和 0.098。(c) 没有基因流时，窗口 D 的标准差从 5 个 SNP 时的 0.646 降到 80 个 SNP 时的 0.314，fdM 的标准差从 0.209 降到 0.086。(d) 没有基因流的随机交配下，平均 D 和 fd 为 0.019 和 0.010；没有近期基因流的持续祖先结构下为 0.806 和 0.659；f = 0.25 的近期基因流之后为 0.252 和 0.158。由 [`scripts/fig12_5_d_versus_fd.py`](../scripts/fig12_5_d_versus_fd.py) 生成。

![图 12.6](../figures/ch12/fig12_6_purging_tracts.png)

**图 12.6.** 供体祖先成分以频率 0.25 脉冲进入后的渐渗清除，随机种子 20261126。供体染色体携带六个 s = 0.04 的有害等位基因。(a) 图谱长度 R = 0.10、0.40、1.00 和 2.00 摩尔根时，平均供体祖先成分在 40 代中的变化。第 40 代保留的祖先成分分别为 0.000、0.029、0.086 和 0.122。(b) 平均供体片段长度。第 10 代的平均长度分别为 27.06、10.65、5.60 和 4.07 个位点。(c) 第 40 代供体祖先成分对图谱长度作图，分别为仅有有害负荷，以及优势为 0.08 的适应性供体等位基因加上同样的负荷。适应性情形下第 40 代祖先成分分别为 0.013、0.082、0.145 和 0.192。(d) 在 R = 0.40 时，适应性等位基因从 0.250 上升到第 40 代的 0.487，背景供体祖先成分降到 0.074，仅有负荷的对照保留 0.029。由 [`scripts/fig12_6_purging_tracts.py`](../scripts/fig12_6_purging_tracts.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 12.9](../figures/external/phytop2025_fig6_ils_ih_plant_trees.jpg)

**图 12.9.** Phytop 对物种树中不完全谱系分选与杂交信号的可视化与识别。 原样转载自 Shang HY, Jia KH, Li NW 等 (2025) Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL. *Horticulture Research* 12:uhae330, Fig. 6. https://doi.org/10.1093/hr/uhae330。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Mallet J (2007) Hybrid speciation. *Nature* 446:279-283. https://doi.org/10.1038/nature05706
2. Abbott R, Albach D, Ansell S, et al. (2013) Hybridization and speciation. *Journal of Evolutionary Biology* 26:229-246. https://doi.org/10.1111/j.1420-9101.2012.02599.x
3. Harrison RG, Larson EL (2014) Hybridization, Introgression, and the Nature of Species Boundaries. *Journal of Heredity*. https://doi.org/10.1093/jhered/esu033
4. Green RE, Krause J, Briggs AW, et al. (2010) A Draft Sequence of the Neandertal Genome. *Science* 328:710-722. https://doi.org/10.1126/science.1188021
5. Durand EY, Patterson N, Reich D, et al. (2011) Testing for Ancient Admixture between Closely Related Populations. *Molecular Biology and Evolution* 28:2239-2252. https://doi.org/10.1093/molbev/msr048
6. Patterson N, Moorjani P, Luo Y, et al. (2012) Ancient Admixture in Human History. *Genetics* 192:1065-1093. https://doi.org/10.1534/genetics.112.145037
7. Schumer M, Xu C, Powell DL, et al. (2018) Natural selection interacts with recombination to shape the evolution of hybrid genomes. *Science* 360:656-660. https://doi.org/10.1126/science.aar3684
8. Kim BY, Huber CD, Lohmueller KE (2018) Deleterious variation shapes the genomic landscape of introgression. *PLOS Genetics* 14:e1007741. https://doi.org/10.1371/journal.pgen.1007741
9. Calfee E, Gates D, Lorant A, et al. (2021) Selective sorting of ancestral introgression in maize and teosinte along an elevational cline. *PLOS Genetics* 17:e1009810. https://doi.org/10.1371/journal.pgen.1009810
10. Schumer M, Rosenthal GG, Andolfatto P (2014) HOW COMMON IS HOMOPLOID HYBRID SPECIATION? *Evolution* 68:1553-1560. https://doi.org/10.1111/evo.12399
11. Huerta-Sánchez E, Jin X, Asan, et al. (2014) Altitude adaptation in Tibetans caused by introgression of Denisovan-like DNA. *Nature* 512:194-197. https://doi.org/10.1038/nature13408
12. The Heliconius Genome Consortium (2012) Butterfly genome reveals promiscuous exchange of mimicry adaptations among species. *Nature* 487:94-98. https://doi.org/10.1038/nature11041
13. Hedrick PW (2013) Adaptive introgression in animals: examples and comparison to new mutation and standing variation as sources of adaptive variation. *Molecular Ecology* 22:4606-4618. https://doi.org/10.1111/mec.12415
14. Edelman NB, Mallet J (2021) Prevalence and Adaptive Impact of Introgression. *Annual Review of Genetics* 55:265-283. https://doi.org/10.1146/annurev-genet-021821-020805
15. Rieseberg LH, Raymond O, Rosenthal DM, et al. (2003) Major Ecological Transitions in Wild Sunflowers Facilitated by Hybridization. *Science* 301:1211-1216. https://doi.org/10.1126/science.1086949
16. Elgvin TO, Trier CN, Tørresen OK, et al. (2017) The genomic mosaicism of hybrid speciation. *Science Advances* 3:e1602996. https://doi.org/10.1126/sciadv.1602996
17. Martin SH, Davey JW, Jiggins CD (2015) Evaluating the Use of ABBA–BABA Statistics to Locate Introgressed Loci. *Molecular Biology and Evolution* 32:244-257. https://doi.org/10.1093/molbev/msu269
18. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
19. Huang K, Jahani M, Gouzy J, et al. (2023) The genomics of linkage drag in inbred lines of sunflower. *Proceedings of the National Academy of Sciences* 120:e2205783119. https://doi.org/10.1073/pnas.2205783119
20. Suarez-Gonzalez A, Lexer C, Cronk QCB (2018) Adaptive introgression: a plant perspective. *Biology Letters* 14:20170688. https://doi.org/10.1098/rsbl.2017.0688
21. Hufford MB, Lubinksy P, Pyhäjärvi T, et al. (2013) The Genomic Signature of Crop-Wild Introgression in Maize. *PLoS Genetics* 9:e1003477. https://doi.org/10.1371/journal.pgen.1003477
22. Yang N, Wang Y, Liu X, et al. (2023) Two teosintes made modern maize. *Science* 382:eadg8940. https://doi.org/10.1126/science.adg8940
23. Wang L, Beissinger TM, Lorant A, et al. (2017) The interplay of demography and selection during maize domestication and expansion. *Genome Biology* 18:215. https://doi.org/10.1186/s13059-017-1346-4
24. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
25. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
26. Sankararaman S, Mallick S, Dannemann M, et al. (2014) The genomic landscape of Neanderthal ancestry in present-day humans. *Nature* 507:354-357. https://doi.org/10.1038/nature12961
27. Vernot B, Tucci S, Kelso J, et al. (2016) Excavating Neandertal and Denisovan DNA from the genomes of Melanesian individuals. *Science* 352:235-239. https://doi.org/10.1126/science.aad9416
28. Sankararaman S, Mallick S, Patterson N, et al. (2016) The Combined Landscape of Denisovan and Neanderthal Ancestry in Present-Day Humans. *Current Biology* 26:1241-1247. https://doi.org/10.1016/j.cub.2016.03.037
29. Browning SR, Browning BL, Zhou Y, et al. (2018) Analysis of Human Sequence Data Reveals Two Pulses of Archaic Denisovan Admixture. *Cell* 173:53-61.e9. https://doi.org/10.1016/j.cell.2018.02.031
30. Chen L, Wolf AB, Fu W, et al. (2020) Identifying and Interpreting Apparent Neanderthal Ancestry in African Individuals. *Cell* 180:677-687.e16. https://doi.org/10.1016/j.cell.2020.01.012
31. Iasi LNM, Chintalapati M, Skov L, et al. (2024) Neanderthal ancestry through time: Insights from genomes of ancient and present-day humans. *Science* 386. https://doi.org/10.1126/science.adq3010
32. Juric I, Aeschbacher S, Coop G (2016) The Strength of Selection against Neanderthal Introgression. *PLOS Genetics* 12:e1006340. https://doi.org/10.1371/journal.pgen.1006340
33. Harris K, Nielsen R (2016) The Genetic Cost of Neanderthal Introgression. *Genetics* 203:881-891. https://doi.org/10.1534/genetics.116.186890
34. Petr M, Pääbo S, Kelso J, et al. (2019) Limits of long-term selection against Neandertal introgression. *Proceedings of the National Academy of Sciences* 116:1639-1644. https://doi.org/10.1073/pnas.1814338116
35. Aeschbacher S, Selby JP, Willis JH, et al. (2017) Population-genomic inference of the strength and timing of selection against gene flow. *Proceedings of the National Academy of Sciences* 114:7061-7066. https://doi.org/10.1073/pnas.1616755114
36. Veller C, Edelman NB, Muralidhar P, et al. (2023) Recombination and selection against introgressed DNA. *Evolution* 77:1131-1144. https://doi.org/10.1093/evolut/qpad021
37. Racimo F, Sankararaman S, Nielsen R, et al. (2015) Evidence for archaic adaptive introgression in humans. *Nature Reviews Genetics* 16:359-371. https://doi.org/10.1038/nrg3936
38. Zhang X, Witt KE, Bañuelos MM, et al. (2021) The history and evolution of the Denisovan- EPAS1 haplotype in Tibetans. *Proceedings of the National Academy of Sciences* 118. https://doi.org/10.1073/pnas.2020803118
39. Mallet J, Besansky N, Hahn MW (2015) How reticulated are species? *BioEssays* 38:140-149. https://doi.org/10.1002/bies.201500149
40. Taylor SA, Larson EL (2019) Insights from genomes into the evolutionary importance and prevalence of hybridization in nature. *Nature Ecology & Evolution* 3:170-177. https://doi.org/10.1038/s41559-018-0777-y
41. Martin SH, Jiggins CD (2017) Interpreting the genomic landscape of introgression. *Current Opinion in Genetics & Development* 47:69-74. https://doi.org/10.1016/j.gde.2017.08.007
42. Zheng Y, Janke A (2018) Gene flow analysis method, the D-statistic, is robust in a wide parameter space. *BMC Bioinformatics* 19. https://doi.org/10.1186/s12859-017-2002-4
43. Lamichhaney S, Han F, Webster MT, et al. (2018) Rapid hybrid speciation in Darwin’s finches. *Science* 359:224-228. https://doi.org/10.1126/science.aao4593
44. Barrera-Guzmán AO, Aleixo A, Shawkey MD, et al. (2017) Hybrid speciation leads to novel male secondary sexual ornamentation of an Amazonian bird. *Proceedings of the National Academy of Sciences* 115. https://doi.org/10.1073/pnas.1717319115
45. Blischak PD, Barker MS, Gutenkunst RN (2021) Chromosome‐scale inference of hybrid speciation and admixture with convolutional neural networks. *Molecular Ecology Resources* 21:2676-2688. https://doi.org/10.1111/1755-0998.13355
46. Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
47. Schrider DR, Ayroles J, Matute DR, et al. (2018) Supervised machine learning reveals introgressed loci in the genomes of Drosophila simulans and D. sechellia. *PLOS Genetics* 14:e1007341. https://doi.org/10.1371/journal.pgen.1007341
48. Gower G, Picazo PI, Fumagalli M, et al. (2021) Detecting adaptive introgression in human evolution using convolutional neural networks. *eLife* 10. https://doi.org/10.7554/elife.64669
49. Mondal M, Bertranpetit J, Lao O (2019) Approximate Bayesian computation with deep learning supports a third archaic introgression in Asia and Oceania. *Nature Communications* 10. https://doi.org/10.1038/s41467-018-08089-7
50. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
51. Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
52. Zhou Y, Zhang Z, Bao Z, et al. (2022) Graph pangenome captures missing heritability and empowers tomato breeding. *Nature* 606:527-534. https://doi.org/10.1038/s41586-022-04808-9
53. Todesco M, Owens GL, Bercovich N, et al. (2020) Massive haplotypes underlie ecotypic differentiation in sunflowers. *Nature* 584:602-607. https://doi.org/10.1038/s41586-020-2467-6
54. Jayakodi M, Padmarasu S, Haberer G, et al. (2020) The barley pan-genome reveals the hidden legacy of mutation breeding. *Nature* 588:284-289. https://doi.org/10.1038/s41586-020-2947-8
55. Crow T, Ta J, Nojoomi S, et al. (2020) Gene regulatory effects of a large chromosomal inversion in highland maize. *PLOS Genetics* 16:e1009213. https://doi.org/10.1371/journal.pgen.1009213
56. Barnes AC, Rodríguez-Zapata F, Juárez-Núñez KA, et al. (2022) An adaptive teosinte mexicana introgression modulates phosphatidylcholine levels and is associated with maize flowering time. *Proceedings of the National Academy of Sciences* 119. https://doi.org/10.1073/pnas.2100036119
57. Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-27487-y
58. Burgarella C, Barnaud A, Kane NA, et al. (2019) Adaptive Introgression: An Untapped Evolutionary Mechanism for Crop Adaptation. *Frontiers in Plant Science* 10. https://doi.org/10.3389/fpls.2019.00004
59. Malinsky M, Svardal H, Tyers AM, et al. (2018) Whole-genome sequences of Malawi cichlids reveal multiple radiations interconnected by gene flow. *Nature Ecology & Evolution* 2:1940-1955. https://doi.org/10.1038/s41559-018-0717-x
60. Suvorov A, Kim BY, Wang J, et al. (2022) Widespread introgression across a phylogeny of 155 Drosophila genomes. *Current Biology* 32:111-123.e5. https://doi.org/10.1016/j.cub.2021.10.052
61. Fontaine MC, Pease JB, Steele A, et al. (2015) Extensive introgression in a malaria vector species complex revealed by phylogenomics. *Science* 347. https://doi.org/10.1126/science.1258524
62. Edelman NB, Frandsen PB, Miyagi M, et al. (2019) Genomic architecture and introgression shape a butterfly radiation. *Science* 366:594-599. https://doi.org/10.1126/science.aaw2090
63. Feng C, Wang J, Liston A, et al. (2023) Recombination Variation Shapes Phylogeny and Introgression in Wild Diploid Strawberries. *Molecular Biology and Evolution* 40. https://doi.org/10.1093/molbev/msad049
64. Rieseberg LH, Van Fossen C, Desrochers AM (1995) Hybrid speciation accompanied by genomic reorganization in wild sunflowers. *Nature* 375:313-316. https://doi.org/10.1038/375313a0
65. Arnold BJ, Lahner B, DaCosta JM, et al. (2016) Borrowed alleles and convergence in serpentine adaptation. *Proceedings of the National Academy of Sciences* 113:8320-8325. https://doi.org/10.1073/pnas.1600405113
66. Suarez-Gonzalez A, Hefer CA, Christe C, et al. (2016) Genomic and functional approaches reveal a case of adaptive introgression from Populus balsamifera (balsam poplar) in P. trichocarpa (black cottonwood). *Molecular Ecology* 25:2427-2442. https://doi.org/10.1111/mec.13539
67. Eriksson A, Manica A (2012) Effect of ancient population structure on the degree of polymorphism shared between modern human populations and ancient hominins. *Proceedings of the National Academy of Sciences* 109:13956-13960. https://doi.org/10.1073/pnas.1200567109
68. Hibbins MS, Hahn MW (2022) Phylogenomic approaches to detecting and characterizing introgression. *Genetics* 220:iyab173. https://doi.org/10.1093/genetics/iyab173
69. Malinsky M, Matschiner M, Svardal H (2021) Dsuite - Fast D-statistics and related admixture evidence from VCF files. *Molecular Ecology Resources* 21:584-595. https://doi.org/10.1111/1755-0998.13265
70. Rieseberg LH (1997) Hybrid Origins of Plant Species. *Annual Review of Ecology and Systematics* 28:359-389. https://doi.org/10.1146/annurev.ecolsys.28.1.359
71. Nieto Feliner G, Álvarez I, Fuertes-Aguilar J, et al. (2017) Is homoploid hybrid speciation that rare? An empiricist’s view. *Heredity* 118:513-516. https://doi.org/10.1038/hdy.2017.7
72. Mavárez J, Salazar CA, Bermingham E, et al. (2006) Speciation by hybridization in Heliconius butterflies. *Nature* 441:868-871. https://doi.org/10.1038/nature04738
73. Salazar C, Baxter SW, Pardo-Diaz C, et al. (2010) Genetic Evidence for Hybrid Trait Speciation in Heliconius Butterflies. *PLoS Genetics* 6:e1000930. https://doi.org/10.1371/journal.pgen.1000930
74. Melo MC, Salazar C, Jiggins CD, et al. (2009) Assortative mating preferences among hybrids offers a route to hybrid speciation. *Evolution* 63:1660-1665. https://doi.org/10.1111/j.1558-5646.2009.00633.x
75. Brower AVZ (2011) Hybrid speciation in Heliconius butterflies? A review and critique of the evidence. *Genetica* 139:589-609. https://doi.org/10.1007/s10709-010-9530-4
76. Jiggins CD, Salazar C, Linares M, et al. (2008) Hybrid trait speciation and Heliconius butterflies. *Philosophical Transactions of the Royal Society B* 363:3047-3054. https://doi.org/10.1098/rstb.2008.0065
77. Pardo-Diaz C, Salazar C, Baxter SW, et al. (2012) Adaptive Introgression across Species Boundaries in Heliconius Butterflies. *PLoS Genetics* 8:e1002752. https://doi.org/10.1371/journal.pgen.1002752
78. Hermansen JS, Sæther SA, Elgvin TO, et al. (2011) Hybrid speciation in sparrows I: phenotypic intermediacy, genetic admixture and barriers to gene flow. *Molecular Ecology* 20:3812-3822. https://doi.org/10.1111/j.1365-294X.2011.05183.x
79. Trier CN, Hermansen JS, Sætre GP, et al. (2014) Evidence for Mito-Nuclear and Sex-Linked Reproductive Barriers between the Hybrid Italian Sparrow and Its Parent Species. *PLoS Genetics* 10:e1004075. https://doi.org/10.1371/journal.pgen.1004075
80. Runemark A, Trier CN, Eroukhmanoff F, et al. (2018) Variation and constraints in hybrid genome formation. *Nature Ecology & Evolution* 2:549-556. https://doi.org/10.1038/s41559-017-0437-7
81. Ungerer MC, Baird SJE, Pan J, et al. (1998) Rapid hybrid speciation in wild sunflowers. *Proceedings of the National Academy of Sciences* 95:11757-11762. https://doi.org/10.1073/pnas.95.20.11757
82. Gross BL, Rieseberg LH (2005) The Ecological Genetics of Homoploid Hybrid Speciation. *Journal of Heredity* 96:241-252. https://doi.org/10.1093/jhered/esi026
83. Buerkle CA, Morris RJ, Asmussen MA, et al. (2000) The likelihood of homoploid hybrid speciation. *Heredity* 84:441-451. https://doi.org/10.1046/j.1365-2540.2000.00680.x
84. Yakimowski SB, Rieseberg LH (2014) The role of homoploid hybridization in evolution: A century of studies synthesizing genetics and ecology. *American Journal of Botany* 101:1247-1258. https://doi.org/10.3732/ajb.1400201
85. Soltis PS, Soltis DE (2009) The Role of Hybridization in Plant Speciation. *Annual Review of Plant Biology* 60:561-588. https://doi.org/10.1146/annurev.arplant.043008.092039
86. Payseur BA, Rieseberg LH (2016) A genomic perspective on hybridization and speciation. *Molecular Ecology* 25:2337-2360. https://doi.org/10.1111/mec.13557
87. Mallet J (2005) Hybridization as an invasion of the genome. *Trends in Ecology & Evolution* 20:229-237. https://doi.org/10.1016/j.tree.2005.02.010
88. Seehausen O (2004) Hybridization and adaptive radiation. *Trends in Ecology & Evolution* 19:198-207. https://doi.org/10.1016/j.tree.2004.01.003
89. Twyford AD, Ennos RA (2012) Next-generation hybridization and introgression. *Heredity* 108:179-189. https://doi.org/10.1038/hdy.2011.68
90. Pease JB, Hahn MW (2015) Detection and Polarization of Introgression in a Five-Taxon Phylogeny. *Systematic Biology* 64:651-662. https://doi.org/10.1093/sysbio/syv023
91. Peter BM (2016) Admixture, Population Structure, and F-Statistics. *Genetics* 202:1485-1501. https://doi.org/10.1534/genetics.115.183913
92. Reich D, Thangaraj K, Patterson N, et al. (2009) Reconstructing Indian population history. *Nature* 461:489-494. https://doi.org/10.1038/nature08365
93. Yang MA, Malaspinas AS, Durand EY, et al. (2012) Ancient Structure in Africa Unlikely to Explain Neanderthal and Non-African Genetic Similarity. *Molecular Biology and Evolution* 29:2987-2995. https://doi.org/10.1093/molbev/mss117
94. Slatkin M, Pollack JL (2008) Subdivision in an Ancestral Species Creates Asymmetry in Gene Trees. *Molecular Biology and Evolution* 25:2241-2246. https://doi.org/10.1093/molbev/msn172
95. Theunert C, Slatkin M (2017) Distinguishing Recent Admixture from Ancestral Population Structure. *Genome Biology and Evolution* 9:427-437. https://doi.org/10.1093/gbe/evx018
96. Lohse K, Frantz LAF (2014) Neandertal Admixture in Eurasia Confirmed by Maximum-Likelihood Analysis of Three Genomes. *Genetics* 196:1241-1251. https://doi.org/10.1534/genetics.114.162396
97. Pickrell JK, Pritchard JK (2012) Inference of Population Splits and Mixtures from Genome-Wide Allele Frequency Data. *PLoS Genetics* 8:e1002967. https://doi.org/10.1371/journal.pgen.1002967
98. Martin SH, Davey JW, Salazar C, et al. (2019) Recombination rate variation shapes barriers to introgression across butterfly genomes. *PLOS Biology* 17:e2006288. https://doi.org/10.1371/journal.pbio.2006288
99. Moran BM, Payne C, Langdon Q, et al. (2021) The genomic consequences of hybridization. *eLife* 10:e69016. https://doi.org/10.7554/eLife.69016
100. Liang M, Nielsen R (2014) The Lengths of Admixture Tracts. *Genetics* 197:953-967. https://doi.org/10.1534/genetics.114.162362
101. Pool JE, Nielsen R (2009) Inference of Historical Changes in Migration Rate From the Lengths of Migrant Tracts. *Genetics* 181:711-719. https://doi.org/10.1534/genetics.108.098095
102. Gravel S (2012) Population Genetics Models of Local Ancestry. *Genetics* 191:607-619. https://doi.org/10.1534/genetics.112.139808
103. Dannemann M, Andrés AM, Kelso J (2016) Introgression of Neandertal- and Denisovan-like Haplotypes Contributes to Adaptive Variation in Human Toll-like Receptors. *The American Journal of Human Genetics* 98:22-33. https://doi.org/10.1016/j.ajhg.2015.11.015
104. Gittelman RM, Schraiber JG, Vernot B, et al. (2016) Archaic Hominin Admixture Facilitated Adaptation to Out-of-Africa Environments. *Current Biology* 26:3375-3382. https://doi.org/10.1016/j.cub.2016.10.041
105. Quach H, Rotival M, Pothlichet J, et al. (2016) Genetic Adaptation and Neandertal Admixture Shaped the Immune System of Human Populations. *Cell* 167:643-656.e17. https://doi.org/10.1016/j.cell.2016.09.024
106. Enard D, Petrov DA (2018) Evidence that RNA Viruses Drove Adaptive Introgression between Neanderthals and Modern Humans. *Cell* 175:360-371.e13. https://doi.org/10.1016/j.cell.2018.08.034
107. Jones MR, Mills LS, Alves PC, et al. (2018) Adaptive introgression underlies polymorphic seasonal camouflage in snowshoe hares. *Science* 360:1355-1358. https://doi.org/10.1126/science.aar5273
108. Anderson TM, vonHoldt BM, Candille SI, et al. (2009) Molecular and Evolutionary History of Melanism in North American Gray Wolves. *Science* 323:1339-1343. https://doi.org/10.1126/science.1165448
109. Norris LC, Main BJ, Lee Y, et al. (2015) Adaptive introgression in an African malaria mosquito coincident with the increased usage of insecticide-treated bed nets. *Proceedings of the National Academy of Sciences* 112:815-820. https://doi.org/10.1073/pnas.1418892112
110. Whitney KD, Randell RA, Rieseberg LH (2006) Adaptive Introgression of Herbivore Resistance Traits in the Weedy Sunflower Helianthus annuus. *The American Naturalist* 167:794-807. https://doi.org/10.1086/504606
111. Whitney KD, Randell RA, Rieseberg LH (2010) Adaptive introgression of abiotic tolerance traits in the sunflower Helianthus annuus. *New Phytologist* 187:230-239. https://doi.org/10.1111/j.1469-8137.2010.03234.x
112. Racimo F, Marnetto D, Huerta-Sánchez E (2017) Signatures of Archaic Adaptive Introgression in Present-Day Human Populations. *Molecular Biology and Evolution* 34:296-317. https://doi.org/10.1093/molbev/msw216
113. Setter D, Mousset S, Cheng X, et al. (2020) VolcanoFinder: Genomic scans for adaptive introgression. *PLOS Genetics* 16:e1008867. https://doi.org/10.1371/journal.pgen.1008867
114. Skov L, Hui R, Shchur V, et al. (2018) Detecting archaic introgression using an unadmixed outgroup. *PLOS Genetics* 14:e1007641. https://doi.org/10.1371/journal.pgen.1007641
115. Steinrücken M, Spence JP, Kamm JA, et al. (2018) Model-based detection and analysis of introgressed Neanderthal ancestry in modern humans. *Molecular Ecology* 27:3873-3888. https://doi.org/10.1111/mec.14565
116. Prüfer K, Racimo F, Patterson N, et al. (2014) The complete genome sequence of a Neanderthal from the Altai Mountains. *Nature* 505:43-49. https://doi.org/10.1038/nature12886
117. Meyer M, Kircher M, Gansauge MT, et al. (2012) A High-Coverage Genome Sequence from an Archaic Denisovan Individual. *Science* 338:222-226. https://doi.org/10.1126/science.1224344
118. Reich D, Green RE, Kircher M, et al. (2010) Genetic history of an archaic hominin group from Denisova Cave in Siberia. *Nature* 468:1053-1060. https://doi.org/10.1038/nature09710
119. Kuhlwilm M, Gronau I, Hubisz MJ, et al. (2016) Ancient gene flow from early modern humans into Eastern Neanderthals. *Nature* 530:429-433. https://doi.org/10.1038/nature16544
120. Lamichhaney S, Berglund J, Almén MS, et al. (2015) Evolution of Darwin’s finches and their beaks revealed by genome sequencing. *Nature* 518:371-375. https://doi.org/10.1038/nature14181
121. Meier JI, Marques DA, Mwaiko S, et al. (2017) Ancient hybridization fuels rapid cichlid fish adaptive radiations. *Nature Communications* 8:14363. https://doi.org/10.1038/ncomms14363
122. Blischak PD, Chifman J, Wolfe AD, et al. (2018) HyDe: A Python Package for Genome-Scale Hybridization Detection. *Systematic Biology* 67:821-829. https://doi.org/10.1093/sysbio/syy023
123. Degnan JH, Rosenberg NA (2009) Gene tree discordance, phylogenetic inference and the multispecies coalescent. *Trends in Ecology & Evolution* 24:332-340. https://doi.org/10.1016/j.tree.2009.01.009
124. Joly S, McLenachan PA, Lockhart PJ (2009) A Statistical Approach for Distinguishing Hybridization and Incomplete Lineage Sorting. *The American Naturalist* 174:E54-E70. https://doi.org/10.1086/600082
125. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
126. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
127. Currat M, Ruedi M, Petit RJ, et al. (2008) The hidden side of invasions: massive introgression by local genes. *Evolution* 62:1908-1920. https://doi.org/10.1111/j.1558-5646.2008.00413.x
128. Malinsky M, Challis RJ, Tyers AM, et al. (2015) Genomic islands of speciation separate cichlid ecomorphs in an East African crater lake. *Science* 350:1493-1498. https://doi.org/10.1126/science.aac9927
129. Martin SH, Dasmahapatra KK, Nadeau NJ, et al. (2013) Genome-wide evidence for speciation with gene flow in Heliconius butterflies. *Genome Research* 23:1817-1828. https://doi.org/10.1101/gr.159426.113
130. Cruickshank TE, Hahn MW (2014) Reanalysis suggests that genomic islands of speciation are due to reduced diversity, not reduced gene flow. *Molecular Ecology* 23:3133-3157. https://doi.org/10.1111/mec.12796
