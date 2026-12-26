# 第 46 章 社会进化、合作与基因组冲突

**地位：A 部分验证（实证参数化、系统发育比较、蚂蚁性比与 *Dictyostelium discoideum* 实验均支持亲缘选择，但直接收益的作用和广义适合度的普适性仍存在争议；现代证据 [4, 21, 50, 51, 55, 56, 58, 59, 77, 167]）；B 有争议（基因簇表型与小鼠、人类表达图谱符合亲代冲突预期，但许多位点缺乏功能检验，替代理论依然存在；现代证据 [44, 60, 63, 95, 96, 98, 101]）；C 部分验证（研究已检出选择性清除、细胞核与线粒体冲突、孢子杀手和笼养基因驱动，但自然发生率与野外扩散仍未解决；现代证据 [14, 42, 46, 47, 107, 137, 142, 148, 156, 159, 162, 163]）。**

## 46.1 内容与历史

### 46.1.1 理论的陈述

社会行为会改变行为者与接受者的适合度 [6]。从基因和细胞到动物、昆虫及人类社会，合作见于生物组织的各个层次 [7]。亲缘选择（广义适合度理论）预测，当亲缘关系、收益与代价满足 Hamilton 法则的特定组合时，社会行为就会进化 [4]。基因组印记的亲缘（亲代冲突）理论关注等位基因的亲本来源。由于同一等位基因对母系与父系亲属的广义适合度效应因来源而异，选择可能偏好亲本特异性表达和常染色体沉默 [1]，同时也界定了母源与父源基因之间合作和冲突的条件 [3]。当自私遗传元件相对基因组其余部分获得传递优势时，基因组内冲突随之产生，且往往损害生物体 [5]（见第 1 章和第 17 章）。

### 46.1.2 历史与关键论文

1957 年，学界提出减数分裂驱动是一种进化力量 [13]。1964 年，社会行为进化的遗传学框架正式确立 [2, 11]，群体选择与亲缘选择也在同年展开对比 [12]。1970 年，研究者将选择与协方差联系起来 [10]。1976 年，亲缘理论与性比理论结合起来，预测单蚁后蚂蚁偏向雌性的投入接近 1:3（雄性与雌性之比），这一预测在 20 个物种中得到支持 [21]。1981 年，细胞质遗传与基因组内冲突得以关联 [9]。

1984 年，原核移植实验表明，仅带两个母源原核或两个父源原核的小鼠胚胎都无法完成胚胎发育 [20]。含有两个雌原核的重组卵在着床后发育不良，接受一个雄原核的重组卵则能发育至足月，提示印记发生在配子发生期间 [19]。1989 年，亲本特异性基因表达与三倍体胚乳建立了联系 [8]。1991 年，研究确认小鼠 *Igf2r* 为母源表达 [18]，针对哺乳动物印记的亲代冲突假说也与植物联系起来 [16]。1993 年，人类妊娠中的母体与胎儿遗传冲突进入理论分析 [15]；1996 年，修饰基因分析刻画了自我促进元件与抑制因子之间的冲突 [14]。1998 年，红火蚁中报道了一个绿胡须自私基因 [22]。2000 年，亲缘理论得到综述 [1]。2011 年，印记作为涉及 DNA 甲基化、染色质结构和非编码 RNA 的表观遗传范式也得到综述 [17]。

## 46.2 预测

### 46.2.1 广义适合度与 Hamilton 法则

自然选择既直接作用于个体自身适合度，也经由有亲缘关系的伙伴间接发挥作用，这一过程可用 Hamilton 法则 rb − c > 0 描述，其中 r 为亲缘关系 [24]，b 为收益，c 为代价 [4]。理论区分了受限的特殊版本与一般版本 [27]。在一般版本中，非加性回归系数 b 和 c [25] 代表焦点个体和伙伴等位基因变化的期望适合度效应 [26]。在不涉及频率依赖的一般遗传学条件和不确定性下，一项最优化论证总体支持生物体表现得如同在最大化广义适合度 [31]。

扩展后的法则加入了同类选择（绿胡须、非加性博弈）与邻伴选择（互利共生、操纵） [28]。一项综合分类识别出四种合作条件，包括直接收益、重复互惠、亲属互作以及与可识别性状的遗传相关，这些条件还会受到胁迫、惩罚和监督的改变 [32]。对于不育品级，终身单配制在 brₛ > rₒc 中使同胞亲缘关系（rₛ）与子代亲缘关系（rₒ）均等于 0.5 [29]。群体网络结构同样影响合作。在任意网络上的弱选择条件下，溯祖时间解发现，强成对联结最有利于合作繁盛 [23]。

![图 46.1](../figures/ch46/fig46_1_hamiltons_rule_levels.png)

**图 46.1. Hamilton 法则以及亲缘选择与多层选择之争。** 子图（a）展示 Hamilton 法则（rb − c > 0）中的直接代价（c）、受益者收益（b）和遗传亲缘关系（r），以及其特殊表述与一般回归表述之间的区别。子图（b）在具有分群结构的群体中对比广义适合度与直接适合度视角以及情境分析与多层选择。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig46_1_hamiltons_rule_levels.py`](../scripts/fig46_1_hamiltons_rule_levels.py) 生成。
数据来源： [4, 24, 27, 33, 36, 37]；[需补引: 此子图的公开数据集]。

### 46.2.2 亲缘选择与多层选择

社会进化研究主要由两套理论主导。亲缘选择与多层选择（MLS，包括群体选择 [34]）是主要的社会进化框架 [33]，有观点认为二者视角互补，分别侧重最优终末表型和正在进行的选择过程 [33]。数量遗传学的 Price 方程推导表明，群体选择并不比广义适合度更具普遍性 [41]。直接适合度亲缘选择与 MLS 情境分析共享同一底层方程，区别落在最优化与非平衡变化上 [36]。

不过，等价性并不总是成立。一个简单模型表明，如果缺少 Price 方程推导所遗漏的额外假设，群体选择与广义适合度并不等价 [37]。一项遗传学 MLS 分析指出，群体性状和适合度的定义存在歧义，年龄、性别、品级、倍性等类别结构可能妨碍建立有意义的群体水平性状与适合度协方差 [35]。另一篇综述则认为，这场争论混淆了生物学过程与数学方法论 [38]。在向动物多细胞化和昆虫群体生活演化的亲缘型跃迁中，高亲缘关系促成了合作与生殖分工 [40]，而近乎一致的合作也被提出用于界定生物体性 [39]。

### 46.2.3 基因组内冲突：印记、驱动与细胞质雄性不育

基因组内部并不总是利益一致。自私遗传元件（SGEs）在对宿主呈中性或有害的同时提高自身传递，由此产生的冲突能够塑造基因组、调控、性别决定与物种形成 [43]（见第 17 章和第 27 章）。基因组印记放弃了二倍体对有害隐性等位基因的保护 [44]；在此条件下，亲缘理论预测随机 X 染色体失活下会出现常染色体沉默以及 X 连锁的数量差异 [1]。

只要二倍体产生单倍体阶段，减数分裂驱动因子就会让配子传递产生偏倚，可能影响育性、交配系统、存活与生殖隔离 [42]（见第 1、25 和 26 章）。真核生物的毒素-解毒剂元件编码一种毒素和携带者特异性的解毒剂，导致传递偏离并常引发杂种不亲和 [45]。真菌孢子杀手也会扭曲孟德尔分离 [162]。在植物中，细胞质雄性不育（CMS）使母系遗传的（主要是线粒体的）不育基因与细胞核育性恢复基因（*Rf*）相对抗，由此形成雌全异株；理论模型表明，这一格局由雌性优势或恢复基因反选择维持 [48]。被子植物类 *Rf* 三十五肽重复（PPR）基因簇在残基 1、3 和 6 位点表现出多样化选择，提示细胞核与线粒体之间存在军备竞赛 [47]。

![图 46.5](../figures/ch46/fig46_5_cytoplasmic_male_sterility_restorers_conflict.png)

**图 46.5. 细胞质雄性不育：线粒体与细胞核之间的基因组内冲突及三系杂交育种。** (a) 不对称遗传在植物细胞内造成冲突。母系遗传的线粒体（S 细胞质）只能通过雌性功能获得适合度，因此阻断花粉发育的细胞质雄性不育（CMS）基因可以把资源转向胚珠和种子。相比之下，双亲遗传的细胞核可以通过育性恢复（Rf）基因对抗 CMS、恢复花粉育性，从而重新获得雄性适合度 [9, 14, 48]。携带 S 细胞质且没有恢复基因（rf/rf）的植株开雄性不育花，花药败育或空瘪，但胚珠正常；而带有核恢复基因（Rf/_）的植株则开可育花，花粉恢复正常 [47, 48]。(b) 三系杂交育种利用了这一冲突。在保持系杂交中，雄性不育的 A 系（CMS 系，S (rf rf)）接受核背景相同的保持系 B 系（N (rf rf)）的花粉，后代仍是雄性不育的 A 系（S (rf rf)），留作下一季使用。在杂交制种杂交中，A 系（S (rf rf)）接受恢复系 R 系（N 或 S (Rf Rf)）的花粉，后代是可育、高产的 F1 杂交种（S (Rf rf)），制种时无需人工去雄 [115]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[9, 14, 47, 48, 115]。

## 46.3 支持证据

### 46.3.1 真社会性昆虫与亲缘关系

在真社会性群体中，部分个体降低自身终身繁殖以抚育其他个体的后代 [50]。在 267 种真社会性蜜蜂、胡蜂和蚂蚁中，单雄交配在全部八个谱系中均为祖先状态，有效交配对象超过 2 个仅在职虫失去全能性之后才衍生出现 [51]。专性不育品级仅通过终身单配制起源 [29]。十个蜜蜂基因组表明，通往真社会性不存在单一路径，但调控增强、甲基化增加和表观上的选择放松反复出现 [53]。在 *Solenopsis invicta* 中，群体形态定位到异形 SB/Sb 染色体，其非重组区域长约 13 Mb（占该染色体的 55%），包含至少一个约 9 Mb 的倒位和 616 个基因；其中 Sb/Sb 不能存活，Sb 则积累有害突变 [54]。

脊椎动物呈现出类似格局。在 267 种鸟类中，合作繁殖与低混交率相关 [56]，在哺乳动物中则与社会单配制（占物种数的 5%）相关 [55]。一项荟萃分析进一步表明，亲缘识别随帮助收益的增加而增强 [58]。不过，无亲缘关系的帮助者提示直接收益可能维持某些脊椎动物社会 [59]，鸟类分析也没能很好地区分社会性与非社会性的群体黏滞性 [57]。

![图 46.2](../figures/ch46/fig46_2_monogamy_social_chromosome.png)

**图 46.2. 单配制与亲缘关系的比较检验及 *Solenopsis invicta* 社会染色体。** 子图（a）汇总将交配系统及亲缘关系与社会进化相联系的比较证据，涵盖真社会性膜翅目昆虫（267 种蜜蜂、胡蜂和蚂蚁的全部八个谱系中单雄交配均为祖先状态，超过 2 个有效交配对象仅在职虫失去全能性后衍生出现，专性不育品级仅通过终身单配制起源，且十个蜜蜂基因组反复出现调控增强、甲基化增加与表观选择放松）以及合作繁殖脊椎动物（267 种鸟类的低混交率、占物种数 5% 的社会单配制哺乳动物以及随帮助收益增强的亲缘识别，同时也标出无亲缘关系帮助者的直接收益与鸟类群体黏滞性混杂因素）。子图（b）按比例描绘 *Solenopsis invicta* 的异形 SB/Sb 社会染色体，突出约 13 Mb 的非重组区域（占该染色体的 55%）、至少一个约 9 Mb 的倒位、616 个基因，以及 Sb/Sb 不能存活和 Sb 积累有害突变的演化后果。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig46_2_monogamy_social_chromosome.py`](../scripts/fig46_2_monogamy_social_chromosome.py) 生成。
数据来源： [29, 50, 51, 53, 54, 55, 56, 57, 58, 59]；[需补引: 此子图的公开数据集]。

### 46.3.2 哺乳动物和开花植物中的印记

当等位基因的效应取决于亲本遗传来源时，便出现亲本来源效应。基因组印记既影响复杂性状 [61]，也影响哺乳动物生理 [64]。在哺乳动物基因簇中，*Igf2* 和 *Igf2r* 的产前生长效应符合亲缘理论，*Gnas* 敲除暂且符合产热预测，但其他基因仍未得到解释 [63]。一份包含 33 组小鼠和 45 组人类数据的图谱表明，母源与父源基因对富集、分化加速且表达升高，与亲代冲突一致 [60]。小鼠大脑中检出超过 1300 个偏倚位点 [62]。

开花植物的印记主要发生在三倍体胚乳中，伴随 DNA 去甲基化 [65]（邻近转座子序列 [66, 71]）以及 Polycomb 抑制 [65]。正反交已在多种植物中检出大量位点。在 *Arabidopsis thaliana* 中报道了 200 多个位点 [66]（Col-0 × Bur-0 杂交中 60 多个 [67]），玉米报道了 100 个 [68] 以及至少 179 个蛋白质编码基因外加 38 个长链非编码 RNA [69]，水稻报道了 262 个胚乳候选位点与 3 个胚胎候选位点 [70]。亲代冲突能否解释基因组印记 [44]，以及印记在植物中如何进化 [98]，仍然是未解决的问题。

![图 46.3](../figures/ch46/fig46_3_parent_of_origin_imprinting.png)

**图 46.3. 哺乳动物组织与开花植物胚乳中的亲本来源表达。** 子图（a）展示 33 个小鼠和 45 个人类发育阶段以及来自 GTEx（来自 178 个个体的 1582 份样本）的成年人组织中的组织特异性母源和父源表达基因，突出经典的 *Igf2*/*Igf2r* 位点及部分亲本偏倚。子图（b）描绘 *Arabidopsis thaliana*、玉米（B73 × Mo17）和水稻（Nipponbare × 93-11）的三倍体胚乳（两套母源基因组和一套父源基因组），对比受 DNA 去甲基化和 Polycomb 家族抑制调控的母源表达基因与父源表达基因。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig46_3_parent_of_origin_imprinting.py`](../scripts/fig46_3_parent_of_origin_imprinting.py) 生成。
数据来源： [60, 65, 66, 68, 69, 70, 120]；[需补引: 胚乳子图的公开数据集]。

### 46.3.3 微生物通过公共物品合作

微生物也广泛依赖公共物品合作。在养分获取、生物膜和群体感应中，合作者随时面临逃避代价的作弊者剥削 [30]。以蔗糖为底物培养实验室 *Saccharomyces cerevisiae* 时，转化酶产生的单糖约有 99% 会扩散流失，这种非线性收益使合作者与作弊者能够通过雪堆博弈动力学共存 [82]。

在 *Dictyostelium discoideum* 中，约 20% 的聚集细胞形成死亡的柄 [75]。野生分离株会按遗传距离成比例地排斥不相似的菌株 [75]。自然界中的高亲缘关系如同实验室测定一样抑制破坏性作弊者 [77]，但全基因组筛选也发现了 100 多个作弊基因，其中许多在嵌合体中呈兼性作弊 [83]。单基因绿胡须在 *D. discoideum* 中通过 *csA* 黏附发挥作用 [79]，在 *S. cerevisiae* S288C 中则通过可变的 *FLO1* 絮凝发挥作用，无论基因组亲缘关系高低都能保护细胞 [76]。在细菌生物膜中，空间排列决定了相互作用 [73]。多物种模拟表明，加入的物种在养分竞争下可能抑制合作性分泌，在养分充足时却能隔离保护分泌者 [81]；一项生态进化模型则提示，种间合作可能降低群落生产力 [74]。

## 46.4 反面证据与难点

### 46.4.1 对广义适合度的争论

围绕广义适合度的争论一直没有停息。它究竟能否作为普遍的社会进化框架，学界分歧明显 [85]。质疑者指出了该理论在解释真社会性方面的局限，认为显式群体结构模型中的标准自然选择更简单、更优越 [50]；他们还主张，线性回归形式的广义适合度混淆了相关与因果，既不能预测也不能解释进化 [167]。

捍卫者并不接受这些批评。他们反驳称，相关质疑误解了理论并曲解了实证研究 [49]，坚称广义适合度给出了获得确认的可证伪预测，并能解释群体内冲突 [84]。对质疑者真社会性模型的重新分析显示，狭隘的假设（包括隐含的高亲缘关系）主导了其结论；放宽这些假设后可确认亲缘关系具有因果作用，职虫与后虫冲突也会随之进化 [52]。理论学者还将混乱归因于误把参数当作 b、c 或 r [24]，并为回归推导作了辩护 [26]。多项分析表明，围绕 Hamilton 法则的一般、近似和特殊版本 [85]、因果回归解释 [27]、非加性最大化 [25] 和语义混淆 [6]，以及多层选择究竟提供了更好的基础 [34]、面临类别结构限制 [35]，还是与亲缘选择互补 [33]，争论仍未解决。

### 46.4.2 亲缘系数难以估计

检验 Hamilton 法则绕不开亲缘关系估计。然而，这一指标难以定义，也容易产生误差 [88]。系谱系数仅给出期望共享比例，实际实现的基因组共享却存在变异，相互竞争的全基因组单核苷酸多态性（SNP）度量指标也缺乏公认的选用标准 [88]。血缘相同（IBD，即来自近期共同祖先且未被重组打断的片段）具有较高的减数分裂和染色体方差，并且依赖于参考群体 [91]。高密度标记在提高精度的同时，也暴露出亲缘度量中意料之外的基因组异质性 [94]。

单个个体对的标记估计值变异性很高，不过汇总结果适用于非参数检验 [89]。假设群体结构均质的估计量在群体分层下会给出系统性偏倚的亲缘值 [86]。小样本同样会放大偏倚。当等位基因频率来自少于 10 个个体时，广泛使用的估计量会出现严重偏倚，若省略焦点个体对，偏倚还会进一步加剧 [90]。即使是无偏估计量，也面临由位点间 IBD 变异决定的方差下限 [87]；基于标记的系谱推断还必须考虑基因分型误差 [93]。

### 46.4.3 印记亲缘理论的直接检验很少

亲缘理论是印记假说中发展最充分的一种 [44]，也符合 *Igf2* 和 *Igf2r* 的产前生长效应 [63]。但解释力依然有限。许多哺乳动物位点 [44]、基因簇基因和白色脂肪效应至今未得到解释 [63]。目前经受住审视的理论共有三种：亲缘理论（通过母系与父系不对称进行剂量修饰）、性拮抗理论以及母体与子代共适应理论（后两者均有利于适合度更高的亲本等位基因），而能够在位点水平加以区分的检验仍然欠缺 [95]。

共适应模型提出，仅靠母源表达即可改善母体与子代的基因组整合，同时指出母源表达基因数量丰富，且可能存在位点特异性压力 [101]。此外，非冲突假说或许可以解释至少部分位点 [96]。冲突理论的捍卫者反驳称，表型匹配模型通常需要维持多态性，冲突模型不需要，且更符合保守的印记模式 [3]。植物印记的研究同样缺乏定论。大多数印记基因的生物学功能尚不清楚，进化动力依然不明朗 [98]：*Capsella rubella* 与 *Arabidopsis thaliana*（分化约 1000 万至 1400 万年）仅共享约 14% 的母源表达基因和约 29% 的父源表达基因 [99]，转座子表观等位基因还导致了 *A. thaliana* 中的种内印记变异 [100]。

## 46.5 地位与理由

### 46.5.1 地位标签及其理由

命题 A 评为部分验证。多项研究在 267 种蜜蜂、胡蜂和蚂蚁中将单雄交配与真社会性联系起来 [51]，相关联系也见于 267 种鸟类的低混交率 [56] 和哺乳动物的社会单配制 [55]。在脊椎动物中，亲缘识别随收益增加而增强 [58]；20 种单蚁后蚂蚁符合 1:3 的投入比例 [21]；野生 *D. discoideum* 确认亲缘关系控制作弊者 [77]；Hamilton 法则的参数化研究也大多表明存在间接收益 [4]。未评为已验证，是因为直接收益可能维持某些脊椎动物社会 [59]，且广义适合度在质疑者 [50, 167] 与捍卫者 [49, 84] 之间仍存在争议。

命题 B 评为有争议。*Igf2* 和 *Igf2r* 表型、暂定的 *Gnas* 数据 [63]、小鼠与人类图谱 [60] 以及所提出的常染色体与 X 染色体阵营 [103] 均与冲突一致。不过，许多哺乳动物 [44, 63] 和植物 [98] 位点仍未得到解释，共适应 [101]、性拮抗 [95] 和非冲突理论 [96] 也依然存在。

命题 C 评为部分验证。直接证据已覆盖小鼠 *R2d2* 选择性清除 [46]、玉米 *Kindr* 积累 500 Mb 以上重复序列 [159]、*Mimulus* *Rf* 选择性清除 [107]、被子植物类 *Rf* 多样化选择 [47]、*wtf* [162, 163] 与 *Spok* [156] 孢子杀手，以及笼养 *Anopheles gambiae* 的 *doublesex* CRISPR 抑制 [137, 148]。然而，冲突的普遍重要性 [14]、自然驱动的发生率 [42]、性染色体驱动 [102] 以及野外基因驱动动力学 [142] 仍未解决。

### 46.5.2 什么结果会改变判断

比较数据将祖先单配制与昆虫真社会性联系起来 [51]，网络模型则把弱选择下的合作与强成对联结联系起来 [23]。关键检验落在野生群体。在存在非亲属帮助者和多样化网络的野生群体中，联合野外测量亲缘关系、直接适合度和间接适合度，可能有助于阐明命题 A 是否值得评为已验证，抑或仅适用于更窄的条件。

综述已概述了用于区分亲缘、性拮抗和共适应理论 [95] 以及非冲突替代理论 [96] 的鉴别性检验。表达图谱 [60]、复杂性状分析 [61]、基因簇评估 [63] 以及小鼠小脑中父源与母源 *Bcl-x*（*Bcl2l1*）敲除 [104]，则展示了检验亲本来源功能的具体路径。后续判断取决于实证推广。在哺乳动物和植物中应用这些鉴别性检验与等位基因特异性敲除，可能使命题 B 转向已验证或多元解释。

命题 C 的判断取决于两类新证据。对自然驱动因子开展更广泛的群体基因组调查，以及针对工程化驱动开展衔接笼养实验与野生群体的生态学研究，可能有助于阐明冲突的普遍性，并使命题 C 转向已验证或更窄的适用范围。

## 46.6 植物、作物与葡萄

### 46.6.1 作物中的细胞质雄性不育

作物中的雄性不育可通过线粒体与细胞核互作（细胞质雄性不育，CMS）或仅通过细胞核基因（细胞核雄性不育，GMS）产生，这让杂交种子生产和杂种优势利用成为可能 [115]。突变的线粒体 CMS 位点常通过涉及 ATP 合酶亚基基因的重组形成 [111]，但破坏花粉的机制仍然未知，单纯的 ATP 缺乏可能无法解释这一过程 [116]。大多数已识别的细胞核育性恢复基因（*Rf*）编码在转录后起效的三十五肽重复（PPR）蛋白 [106]，类 *Rf* 基因簇在被子植物中也表现出提示多样化选择的模式 [47]。在 *Mimulus guttatus* 中，一种与 *nad6* 相关的 CMS 线粒体单倍型在局部固定，但在其余 34 个群体中仅出现在 2 个个体里 [110]；*Rf1*/*Rf2* 的 *F*ST 与连锁不平衡均升高，提示发生过局部选择性清除，并导致与 *M. nasutus* 之间的杂种雄性不育 [107]。雌全异株模型涉及雌性优势 [48, 113]、恢复基因反选择或代价 [48, 109] 以及群体结构 [109, 113]。葡萄（*Vitis*）的情况有所不同。葡萄从雌雄异株向雌雄同花的转变定位于一个细胞核性别决定区，涉及 *VviINP1*、*VviYABBY3* [105] 以及 X/Y/Yh *APRT3* 和花粉基因变化 [114]，与 CMS 无关 [需补引: 葡萄属中的细胞质雄性不育]。

### 46.6.2 胚乳中的印记

在开花植物中，印记主要发生在为胚胎提供营养的三倍体胚乳中 [65]。正反交 RNA 测序在 *Arabidopsis thaliana* 中报道了 200 多个大多呈部分印记的位点 [66]。在作物中，玉米 B73 × Mo17 胚乳报道了 100 个假定印记基因（54 个母源表达、46 个父源表达） [68] 以及至少 179 个蛋白质编码基因外加 38 个长链非编码 RNA [69]，Nipponbare × 93-11 水稻则报道了 262 个胚乳候选位点（67 个中有 56 个得到确认）与 3 个胚胎位点 [70]。调控机制涉及 DNA 去甲基化和 Polycomb 抑制 [65]，在 *A. thaliana* 中还伴随转座子残余序列处的去甲基化 [66, 71]。*A. thaliana* 的 PHERES1 通过 RC/Helitron 基序调控父源表达基因 [117]，但甲基化不对称并不能解释所有植物印记 [97]。印记在物种间的保守性有限。水稻与 *A. thaliana* 之间的保守性很低 [70]，玉米与二者各自共享 ≥10 个例子 [68]，*Capsella rubella* 与 *A. thaliana* 仅共享约 14% 的母源表达基因和约 29% 的父源表达基因 [99]，而表观等位基因导致了 *A. thaliana* 中的种内变异 [100]。大多数印记植物基因缺乏已知功能 [98]，且缺乏葡萄数据 [需补引: 葡萄属中的胚乳印记]。

## 46.7 用公开数据检验

### 46.7.1 数据

全基因组印记检验使用正反交的等位基因特异性表达（ASE）数据。现有公开数据集涵盖 *A. thaliana* [66, 67]、玉米 [68, 69]、水稻 [70]、马与驴的滋养层杂种 [122]、小鼠胎盘 [123]、小鼠小脑 [104] 以及 23 种小鼠 F1 发育组织 [118]；此外还有一项三系小鼠双列杂交，在呈现印记的同时，超过 80% 的基因表现出顺式调控变异 [121]。公开的人类资源已具一定规模。其中包括 Genotype-Tissue Expression（GTEx）项目中来自 178 个个体的 1582 份原代组织样本 [120]、一份涵盖 33 组小鼠和 45 组人类发育数据的图谱 [60]，以及 285 份外周血甲基化组与 11,617 份定相转录组配对数据 [119]。群体规模的亲缘关系与血缘相同分析则依托 HapMap [86]、1000 Genomes Project [125, 130]、Simons Genome Diversity Project [125] 以及 485,346 份 UK Biobank 样本 [124]。

### 46.7.2 工具

变异数据集以变异检出格式（VCF）通过 VCFtools 存储和过滤 [130]，并使用 PLINK [132] 或支持基因型似然、定相与多等位基因变异的第二代 PLINK 1.9 和 2.0 进行分析 [129]。成对亲缘关系分析使用 KING（对群体分层稳健） [86]、GCTA（SNP 亲缘关系矩阵和混合线性模型） [128]、COANCESTRY（七种亲缘关系估计量和三种近交估计量并附带自助抽样） [92] 以及 Wang 的无偏标记估计量 [87]。系谱推断有多种工具可选。COLONY 采用考虑基因分型误差的二倍体和单双倍体全系谱似然法 [93]，CERVUS 3.0 采用经基因分型误差校正的父权似然法 [131]，R 包 *sequoia* 则可利用 100–200 个 SNP 推断多代系谱 [126]。单倍型血缘相同与谱系推断使用 Beagle 4 中的 Refined IBD [127]、hap-IBD [124] 以及可扩展谱系推断方法 [125]。

### 46.7.3 分析

亲缘关系分析流程必须区分期望系谱共享与实际实现的基因组共享 [88]，并考虑血缘相同中较高的减数分裂和染色体方差 [91]。假设群体均质的亲缘估计量在群体分层下会出现系统性偏倚 [86]。当等位基因频率来自少于 10 个个体时，广泛使用的估计量会出现严重偏倚，此时经改进的小样本估计量可提高准确度 [90]。单个个体对的估计值噪声仍然较大，适用于汇总后的非参数检验 [89]。单倍型 IBD 检出基于定相数据，常设定诸如 ≥2 cM 的阈值 [124] 或采用概率精修 [127]，且推断出的系谱应与基因组亲缘关系一致 [126]。印记分析流程则侧重控制另一类干扰。常规做法用正反交 F1 区分亲本来源效应与普遍存在的顺式调控偏倚 [118, 121]，并结合正交验证 [123]；在哺乳动物中，还需开展涉及 Zfp57 的合子期印记控制区甲基化核查 [133]。

### 46.7.4 什么结果会推翻这一框架

对群体分层稳健的估计量 [86] 与经小样本校正的亲缘关系估计量 [90] 减少了基于标记的亲缘度量偏倚，发育表达图谱 [60, 118] 和亲本来源复杂性状分析 [61] 则绘制了印记表达与表型图谱。两套框架的证伪条件都很明确。如果在野生社会系统中发现，利他行为在亲缘关系为零或为负、且没有直接适合度回报补偿的情况下仍能持续存在，则会在这些系统中证伪亲缘选择。同样，如果系统性的功能检验表明父源表达基因一致抑制、或母源表达基因一致促进母体资源输送，则会推翻亲代冲突框架。

## 46.8 近年新发现（2015–2026）

### 46.8.1 基因驱动

2003 年，有学者提出利用位点特异性自私基因操纵或根除自然群体，同时指出抗性选择将会出现 [135]（见第 62 章）。CRISPR-Cas9 归巢驱动随后在实验室昆虫中实现了超孟德尔传递 [136]。在 *Anopheles gambiae* 中，破坏三个隐性雌性不育基因的构建体达到了 91.4% 至 99.6% 的传递率，其中 *AGAP007280* 在笼养实验和模型中满足了最低抑制标准 [134]。靶向保守的 *doublesex*（*Agdsx*）内含子 4 与外显子 5 边界的驱动在 7–11 代内达到 100% 普及率，导致笼养群体完全崩溃且未出现功能性抗性选择 [148]；在大型室内笼中，它也在一年内抑制了具有年龄结构的群体，同样未产生抗性 [137]。将切割 X 染色体的 *I-PpoI* 与 *doublesex* 驱动偶联后，笼养群体从 2.5% 的起始等位基因频率出发，在 10–14 代内崩溃且未产生抗性 [141]。群体修饰驱动也取得了进展。这类驱动在 *An. gambiae* 中达到了目标效力标准 [139]，并在 *Anopheles stephensi* 的三个 1:1 释放笼中的两个内于 6–8 代实现了 100% 引入，尽管完全引入的笼群因雌性 *kynurenine hydroxylase* 负荷而在三代内灭绝 [145]。在小鼠中，CRISPR-Cas9 介导的 *Tyr* 基因转换仅在雌性生殖系获得成功 [143]。

抗性仍是主要障碍 [140]。多重向导 RNA 在实验中减少了抗性，但仍需附加策略配合 [149]。在 *Drosophila melanogaster* 实验中，分离式驱动与合成靶位点驱动提供了安全保障，同时表明母源 Cas9 和向导 RNA 的沉积会在胚胎中形成抗性等位基因 [147]。毒素-解毒剂设计（包括 Cleave and Rescue，即 *ClvR* [144]，以及经模拟的 TARE 和 TADE 驱动）可能限制抗性，并通过入侵阈值实现区域限制 [138]。生态学综述则强调，密度依赖性、空间异质性、交配行为 [142] 以及向非目标群体扩散的风险 [146] 在笼养之外均未经检验。基因驱动能在多大程度上将某一性状传播到野生群体中，以及抗性等位基因和生态风险是否决定了这一点，仍然是未解决的问题。

![图 46.4](../figures/ch46/fig46_4_crispr_homing_gene_drive.png)

**图 46.4. CRISPR-Cas9 归巢基因驱动的循环与抗性形成。** 子图（a）追踪 Cas9 与向导 RNA 对生殖系 DNA 的切割、通过同源定向修复将驱动复制到受体染色体上以实现超孟德尔遗传（在 *Anopheles gambiae* 构建体中观察到 91.4% 至 99.6%），以及群体抑制或群体修饰。子图（b）对比非同源末端连接引起的抗性等位基因形成与缓解策略，包括靶向保守位点（*doublesex*）、多重向导 RNA、分离式驱动和阈值依赖性毒素—解毒剂设计。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig46_4_crispr_homing_gene_drive.py`](../scripts/fig46_4_crispr_homing_gene_drive.py) 生成。
数据来源： [134, 136, 138, 140, 147, 148, 149]；[需补引: 此子图的公开数据集]。

### 46.8.2 印记亲缘理论的检验

2000 年，亲缘理论将基因组印记刻画为母源与父源等位基因在母系和父系亲属上所受的分化选择，同时指出了若干挑战 [1]。2015 年以来，多组织图谱持续扩展，成因却未解开。一份包含 33 组小鼠和 45 组人类数据的图谱表明，相较于非印记直系同源基因，共表达的母源与父源基因对富集、分化加速且表达升高，与亲代冲突一致 [60]。在人类妊娠中，绒毛膜绒毛中的 *IGF2*、*IGF2R* 及 *IGF2*/*IGF1R* 表达与顶臀长和出生体重相关；足月胎盘中的 *PHLDA2* 呈负相关（一个启动子变异在母源/外祖母源传递时使出生体重增加 93/155 g），*GRB10* 与头围呈负相关，父源 *DLK1* rs941576 G 的传递则降低出生体重（−132 g） [153]。相反，GTEx 分析（1582 份样本，178 名成年人）刻画了 42 个组织特异性广泛的印记基因，发现大脑中 *IGF2* 呈母源表达，且印记组织与双等位基因表达组织之间不存在系统性表达差异 [120]。

小鼠小脑中发现了 160 个印记转录本（其中 41 个新发现的转录本得到验证），它们大多只呈亲本偏倚，没有完全沉默为单等位基因表达，且父源特异性 *Bcl-x*（*Bcl2l1*）缺失会消除特定神经元类型 [104]。另一项跨 23 种组织的调查发现了 18 个新基因，其中胎盘 *Igf2r* 基因簇跨度超过 10 Mb [118]。在 285 份人类血液甲基化组和 11,617 份转录组中，印记甲基化呈连续分布，并存在多态性印记和异构体特异性印记 [119]。小鼠着床前胚胎还存在由母源 H3K27me3 控制、不依赖 DNA 甲基化的印记，涉及 76 个在合子和桑椹胚中父源表达的基因（其中至少 5 个在胚外组织中保留印记） [151]，以及 71 个大多与 H3K27me3 相关的新囊胚印记基因 [150]。植物中的进化动力依然不明朗 [98]。*Capsella rubella* 与 *A. thaliana* 共享约 14% 的母源表达基因和约 29% 的父源表达基因（保守的父源表达基因表现出选择信号） [99]，*A. thaliana* 的 PHERES1 结合 RC/Helitron 基序 [117]，且甲基化不对称不能解释所有印记 [97]。亲代冲突能否解释基因组印记，以及印记在植物中如何进化，仍然是未解决的问题。

### 46.8.3 基因组冲突与物种形成

近期研究揭示了减数分裂驱动因子如何带来育性代价 [157] 并导致杂种不亲和 [42]（见第 25、26 和 27 章）。真核生物的毒素-解毒剂元件扩散迅速，经常成为线虫、水稻和裂殖酵母中杂种不亲和的遗传基础 [45]。水稻中的一个杂种不育位点编码两个在配子发生期表达的开放阅读框，分别对应花粉毒素和解毒剂 [158]。*Caenorhabditis elegans* 的自私元件把母源毒素与合子期解毒剂 *pha-1* 配对 [164]。在裂殖酵母中，不断分化的 *wtf* 家族（*Schizosaccharomyces pombe* 参考基因组含 25 个成员）编码孢子杀手，被认为可促进种内生殖隔离 [162]；*S. kambucha* 的 *wtf4* 利用双重重叠转录本分别编码毒素和解毒剂，提示该家族通过驱动实现扩增 [163]。在 *Podospora anserina* 中，*Spok* 组合（核酸酶和激酶结构域）产生七种孢子杀手类型，并通过跨物种转移和重复在子囊菌中扩散 [156]。

在玉米中，异常 10 号染色体上的 *Kindr* 基因簇（包含 8 个约 1200 万年前分化的基因）驱动 180 bp 染色结新着丝粒，积累了 500 Mb 以上重复序列，并影响全部 10 条染色体上数千个连锁基因的分离 [159]。在雌性小鼠减数分裂中，扩增的卫星重复序列放大了一个 CENP-A 位点 [166]，借助微管蛋白酪氨酸化的纺锤体不对称性 [165]，并招募微管去稳定因子以脱离极体纺锤体，而这种驱动依赖于减数分裂进程的减缓 [154]。*Drosophila* 精子杀手多源自靶向异染色质的基因重复 [155]。不过，物种形成效应各不相同：在 *Drosophila mauritiana* 与 *D. simulans* 之间，一个迁移的驱动因子降低了局部分化并削弱了 X 连锁杂种雄性不育 [160]；在 *Drosophila subobscura* 中，西班牙常染色体背景上的严重 F2 杂种雄性不育阻止了北非 *SRs*（在北非频率为 15–25%，在西班牙南部 <2%）向北扩散 [161]。减数分裂驱动究竟有多常见，它在多大程度上塑造基因组和群体、抑或只算少数特例，至今仍是未解决的问题 [42]。

## 46.9 常见错误

1. 误把模型参数或系谱相似性直接套入 Hamilton 法则。围绕 Hamilton 法则的许多争论，源于将模型的原始收益参数误认为 b 和 c，以及将基因型或谱系相似性误认为 r [24]。
2. 把所有基因组印记都当成完全沉默。小鼠小脑 [104]、*A. thaliana* 种子 [66] 和马驴胎盘 [122] 中的许多印记位点只表现出部分亲本偏倚，没有完全实现单等位基因沉默。
3. 把基因间冲突混同于父母个体间的冲突。亲缘理论模拟的是子代体内母源与父源等位基因所受的分化选择，同时界定了合作和冲突的条件，不同于母亲与父亲之间的冲突 [3]。
4. 假定标记亲缘估计在任何采样下都无偏。在群体结构或极小样本下，这一假定并不成立：假设群体均质的亲缘估计量在群体分层下存在系统性偏倚 [86]，当等位基因频率来自少于 10 个个体时，广泛使用的估计量也会出现严重偏倚 [90]。
5. 把实验室笼养基因驱动结果外推至野生群体。简单的随机交配模型和笼养实验忽略了密度依赖性、空间异质性与交配行为，而这些因素会强烈影响基因驱动在自然群体中的扩散 [142]。

## 46.10 未解决的问题

### 46.10.1 亲代冲突能否解释基因组印记？

这一问题至今尚未解决。亲缘理论 [1] 确实与哺乳动物 *Igf2* 和 *Igf2r* 基因簇的产前生长表型 [63] 及小鼠与人类表达图谱特征 [60] 一致。不过，许多哺乳动物位点仍未得到解释 [44, 63]，相互竞争的性拮抗 [95]、母体与子代共适应 [101] 和非冲突理论 [96] 至少对部分位点依然站得住脚。在开花植物中，DNA 甲基化不对称并不能解释所有印记 [97]，大多数印记植物基因的功能以及塑造它们的进化动力也依然不明朗 [98]。现有证据包括哺乳动物多组织图谱 [60]、生理学综述 [64]、植物正反交调查 [98] 以及界定鉴别性预测的框架 [3, 95]。在哺乳动物和多种被子植物中开展系统性的等位基因特异性敲除，并将剂量冲突与表型匹配预测加以直接对比，可能有助于阐明亲代冲突究竟是印记的主要驱动力，还是若干选择力量之一。

### 46.10.2 基因驱动能否被控制？

这一问题目前同样尚未解决。CRISPR 归巢驱动在 *Anopheles gambiae* 中实现了高传递率 [134] 和笼养群体抑制 [137, 141, 148]，也在雌性小鼠中实现了生殖系转换 [143]。但标准归巢驱动缺乏内置限制机制 [138]，仍面临抗性进化 [140] 以及可能向非目标群体或物种扩散的风险 [146]。现有证据来自多条研究路径，包括小型和大型室内蚊笼实验 [137, 148]、*D. melanogaster* 中的实验室分离式和合成靶位点安全保障 [147]、多重向导 RNA [149]，以及符合目标产品特征的修饰品系 [139]。相关综述与模拟还探讨了分离式驱动和遗传中和元件 [136]、阈值依赖性毒素-解毒剂驱动（TARE 和 TADE） [138]，以及密度依赖性、空间和交配行为等生态因素 [142]。将贴近现实的空间生态模型与针对分离式、中和型和阈值依赖性驱动的分阶段安全控制试验相结合，可能有助于阐明合成驱动能否在野生群体中得到可靠限制。

### 46.10.3 广义适合度是否为一般理论？

学界对此至今未达共识。生物学家对于广义适合度究竟是社会进化的基础理论，还是一个受限框架存在明显分歧 [85]。质疑者认为，线性回归版本的 Hamilton 法则未能区分相关与因果，既不能预测也不能解释进化 [167]，主张改用显式群体结构模型 [50] 或多层选择 [34]。捍卫者反驳称，实证参数化和比较分析确认了 Hamilton 法则 [4]，广义适合度提供了独特的可证伪预测并能解释群体内冲突 [84]，且亲缘选择与多层选择提供了互补视角 [33]。现有资源包括表明强成对联结下合作繁盛的弱选择网络精确解 [23]、关于生物体性的综合论述 [39] 以及微生物竞争框架 [72]。在具有非加性适合度互作的共同实证体系上，比较广义适合度、多层选择和显式网络模型的因果预测，可能有助于明确每种框架在何时最具信息量。

## 参考文献

[1] Haig D (2000) The Kinship Theory of Genomic Imprinting. *Annual Review of Ecology and Systematics* 31:9-32. https://doi.org/10.1146/annurev.ecolsys.31.1.9
[2] Hamilton WD (1964) The genetical evolution of social behaviour. I. *Journal of Theoretical Biology* 7:1-16. https://doi.org/10.1016/0022-5193(64)90038-4
[3] Haig D (2014) Coadaptation and conflict, misconception and muddle, in the evolution of genomic imprinting. *Heredity* 113:96-103. https://doi.org/10.1038/hdy.2013.97
[4] Bourke AFG (2014) Hamilton's rule and the causes of social evolution. *Philosophical Transactions of the Royal Society B: Biological Sciences* 369:20130362. https://doi.org/10.1098/rstb.2013.0362
[5] Werren JH, Nur U, Wu CI (1988) Selfish genetic elements. *Trends in Ecology & Evolution* 3:297-302. https://doi.org/10.1016/0169-5347(88)90105-x
[6] West SA, Griffin AS, Gardner A (2007) Social semantics: altruism, cooperation, mutualism, strong reciprocity and group selection. *Journal of Evolutionary Biology* 20:415-432. https://doi.org/10.1111/j.1420-9101.2006.01258.x
[7] West SA, Griffin AS, Gardner A (2007) Evolutionary Explanations for Cooperation. *Current Biology* 17:R661-R672. https://doi.org/10.1016/j.cub.2007.06.004
[8] Haig D, Westoby M (1989) Parent-Specific Gene Expression and the Triploid Endosperm. *The American Naturalist* 134:147-155. https://doi.org/10.1086/284971
[9] Murlas Cosmides L, Tooby J (1981) Cytoplasmic inheritance and intragenomic conflict. *Journal of Theoretical Biology* 89:83-129. https://doi.org/10.1016/0022-5193(81)90181-8
[10] Price GR (1970) Selection and Covariance. *Nature* 227:520-521. https://doi.org/10.1038/227520a0
[11] Hamilton WD (1964) The genetical evolution of social behaviour. II. *Journal of Theoretical Biology* 7:17-52. https://doi.org/10.1016/0022-5193(64)90039-6
[12] Smith JM (1964) Group Selection and Kin Selection. *Nature* 201:1145-1147. https://doi.org/10.1038/2011145a0
[13] Sandler L, Novitski E (1957) Meiotic Drive as an Evolutionary Force. *The American Naturalist* 91:105-110. https://doi.org/10.1086/281969
[14] Hurst LD, Atlan A, Bengtsson BO (1996) Genetic Conflicts. *The Quarterly Review of Biology* 71:317-364. https://doi.org/10.1086/419442
[15] Haig D (1993) Genetic Conflicts in Human Pregnancy. *The Quarterly Review of Biology* 68:495-532. https://doi.org/10.1086/418300
[16] Moore T (1991) Genomic imprinting in mammalian development: a parental tug-of-war. *Trends in Genetics* 7:45-49. https://doi.org/10.1016/0168-9525(91)90230-n
[17] Ferguson-Smith AC (2011) Genomic imprinting: the emergence of an epigenetic paradigm. *Nature Reviews Genetics* 12:565-575. https://doi.org/10.1038/nrg3032
[18] Barlow DP, Stöger R, Herrmann BG, et al. (1991) The mouse insulin-like growth factor type-2 receptor is imprinted and closely linked to the Tme locus. *Nature* 349:84-87. https://doi.org/10.1038/349084a0
[19] Surani MAH, Barton SC, Norris ML (1984) Development of reconstituted mouse eggs suggests imprinting of the genome during gametogenesis. *Nature* 308:548-550. https://doi.org/10.1038/308548a0
[20] McGrath J, Solter D (1984) Completion of mouse embryogenesis requires both the maternal and paternal genomes. *Cell* 37:179-183. https://doi.org/10.1016/0092-8674(84)90313-1
[21] Trivers RL, Hare H (1976) Haploidploidy and the Evolution of the Social Insect. *Science* 191:249-263. https://doi.org/10.1126/science.1108197
[22] Keller L, Ross KG (1998) Selfish genes: a green beard in the red fire ant. *Nature* 394:573-575. https://doi.org/10.1038/29064
[23] Allen B, Lippner G, Chen YT, et al. (2017) Evolutionary dynamics on any population structure. *Nature* 544:227-230. https://doi.org/10.1038/nature21723
[24] Gardner A, West SA, Wild G (2011) The genetical theory of kin selection. *Journal of Evolutionary Biology* 24:1020-1043. https://doi.org/10.1111/j.1420-9101.2011.02236.x
[25] Okasha S, Martens J (2016) Hamilton's rule, inclusive fitness maximization, and the goal of individual behaviour in symmetric two‐player games. *Journal of Evolutionary Biology* 29:473-482. https://doi.org/10.1111/jeb.12808
[26] Rousset F (2015) Regression, least squares, and the general version of inclusive fitness. *Evolution* 69:2963-2970. https://doi.org/10.1111/evo.12791
[27] Birch J (2014) Hamilton’s Rule and Its Discontents. *The British Journal for the Philosophy of Science* 65:381-411. https://doi.org/10.1093/bjps/axt016
[28] Queller DC (2011) Expanded social fitness and Hamilton's rule for kin, kith, and kind. *Proceedings of the National Academy of Sciences* 108:10792-10799. https://doi.org/10.1073/pnas.1100298108
[29] Boomsma JJ (2009) Lifetime monogamy and the evolution of eusociality. *Philosophical Transactions of the Royal Society B: Biological Sciences* 364:3191-3207. https://doi.org/10.1098/rstb.2009.0101
[30] West SA, Griffin AS, Gardner A, et al. (2006) Social evolution theory for microorganisms. *Nature Reviews Microbiology* 4:597-607. https://doi.org/10.1038/nrmicro1461
[31] Grafen A (2006) Optimization of inclusive fitness. *Journal of Theoretical Biology* 238:541-563. https://doi.org/10.1016/j.jtbi.2005.06.009
[32] Lehmann L, Keller L (2006) The evolution of cooperation and altruism – a general framework and a classification of models. *Journal of Evolutionary Biology* 19:1365-1376. https://doi.org/10.1111/j.1420-9101.2006.01119.x
[33] Kramer J, Meunier J (2016) Kin and multilevel selection in social evolution: a never-ending controversy? *F1000Research* 5:776. https://doi.org/10.12688/f1000research.8018.1
[34] Wilson DS, Wilson EO (2007) Rethinking the Theoretical Foundation of Sociobiology. *The Quarterly Review of Biology* 82:327-348. https://doi.org/10.1086/522809
[35] Gardner A (2015) The genetical theory of multilevel selection. *Journal of Evolutionary Biology* 28:305-319. https://doi.org/10.1111/jeb.12566
[36] Goodnight C (2013) ON MULTILEVEL SELECTION AND KIN SELECTION: CONTEXTUAL ANALYSIS MEETS DIRECT FITNESS. *Evolution* 67:1539-1548. https://doi.org/10.1111/j.1558-5646.2012.01821.x
[37] van Veelen M, García J, Sabelis MW, et al. (2012) Group selection and inclusive fitness are not equivalent; the Price equation vs. models and statistics. *Journal of Theoretical Biology* 299:64-80. https://doi.org/10.1016/j.jtbi.2011.07.025
[38] Lion S, Jansen VAA, Day T (2011) Evolution in structured populations: beyond the kin versus group debate. *Trends in Ecology & Evolution* 26:193-201. https://doi.org/10.1016/j.tree.2011.01.006
[39] Queller DC, Strassmann JE (2009) Beyond society: the evolution of organismality. *Philosophical Transactions of the Royal Society B: Biological Sciences* 364:3143-3155. https://doi.org/10.1098/rstb.2009.0095
[40] Queller DC (2000) Relatedness and the fraternal major transitions. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 355:1647-1655. https://doi.org/10.1098/rstb.2000.0727
[41] Queller DC (1992) Quantitative Genetics, Inclusive Fitness, and Group Selection. *The American Naturalist* 139:540-558. https://doi.org/10.1086/285343
[42] Lindholm AK, Dyer KA, Firman RC, et al. (2016) The Ecology and Evolutionary Dynamics of Meiotic Drive. *Trends in Ecology & Evolution* 31:315-326. https://doi.org/10.1016/j.tree.2016.02.001
[43] Werren JH (2011) Selfish genetic elements, genetic conflict, and evolutionary innovation. *Proceedings of the National Academy of Sciences* 108:10863-10870. https://doi.org/10.1073/pnas.1102343108
[44] Wilkins JF, Haig D (2003) What good is genomic imprinting: the function of parent-specific gene expression. *Nature Reviews Genetics* 4:359-368. https://doi.org/10.1038/nrg1062
[45] Hua Y, Du LL (2026) Selfish toxin–antidote elements in eukaryotes. *Trends in Genetics* 42:618-628. https://doi.org/10.1016/j.tig.2026.03.001
[46] Didion JP, Morgan AP, Yadgary L, et al. (2016) R2d2 Drives Selfish Sweeps in the House Mouse. *Molecular Biology and Evolution* 33:1381-1395. https://doi.org/10.1093/molbev/msw036
[47] Fujii S, Bond CS, Small ID (2011) Selection patterns on restorer-like genes reveal a conflict between nuclear and mitochondrial genomes throughout angiosperm evolution. *Proceedings of the National Academy of Sciences* 108:1723-1728. https://doi.org/10.1073/pnas.1007667108
[48] Budar F, Touzet P, De Paepe R (2003) The Nucleo-Mitochondrial Conflict in Cytoplasmic Male Sterilities Revisited. *Genetica* 117:3-16. https://doi.org/10.1023/a:1022381016145
[49] Abbot P, Abe J, Alcock J, et al. (2011) Inclusive fitness theory and eusociality. *Nature* 471:E1-E4. https://doi.org/10.1038/nature09831
[50] Nowak MA, Tarnita CE, Wilson EO (2010) The evolution of eusociality. *Nature* 466:1057-1062. https://doi.org/10.1038/nature09205
[51] Hughes WOH, Oldroyd BP, Beekman M, et al. (2008) Ancestral Monogamy Shows Kin Selection Is Key to the Evolution of Eusociality. *Science* 320:1213-1216. https://doi.org/10.1126/science.1156108
[52] Liao X, Rong S, Queller DC (2015) Relatedness, Conflict, and the Evolution of Eusociality. *PLOS Biology* 13:e1002098. https://doi.org/10.1371/journal.pbio.1002098
[53] Kapheim KM, Pan H, Li C, et al. (2015) Genomic signatures of evolutionary transitions from solitary to group living. *Science* 348:1139-1143. https://doi.org/10.1126/science.aaa4788
[54] Wang J, Wurm Y, Nipitwattanaphon M, et al. (2013) A Y-like social chromosome causes alternative colony organization in fire ants. *Nature* 493:664-668. https://doi.org/10.1038/nature11832
[55] Lukas D, Clutton-Brock T (2012) Cooperative breeding and monogamy in mammalian societies. *Proceedings of the Royal Society B: Biological Sciences* 279:2151-2156. https://doi.org/10.1098/rspb.2011.2468
[56] Cornwallis CK, West SA, Davis KE, et al. (2010) Promiscuity and the evolutionary transition to complex societies. *Nature* 466:969-972. https://doi.org/10.1038/nature09335
[57] Hatchwell BJ (2009) The evolution of cooperative breeding in birds: kinship, dispersal and life history. *Philosophical Transactions of the Royal Society B: Biological Sciences* 364:3217-3227. https://doi.org/10.1098/rstb.2009.0109
[58] Griffin AS, West SA (2003) Kin Discrimination and the Benefit of Helping in Cooperatively Breeding Vertebrates. *Science* 302:634-636. https://doi.org/10.1126/science.1089402
[59] Clutton-Brock T (2002) Breeding Together: Kin Selection and Mutualism in Cooperative Vertebrates. *Science* 296:69-72. https://doi.org/10.1126/science.296.5565.69
[60] Babak T, DeVeale B, Tsang EK, et al. (2015) Genetic conflict reflected in tissue-specific maps of genomic imprinting in human and mouse. *Nature Genetics* 47:544-549. https://doi.org/10.1038/ng.3274
[61] Lawson HA, Cheverud JM, Wolf JB (2013) Genomic imprinting and parent-of-origin effects on complex traits. *Nature Reviews Genetics* 14:609-617. https://doi.org/10.1038/nrg3543
[62] Gregg C, Zhang J, Butler JE, et al. (2010) Sex-Specific Parent-of-Origin Allelic Expression in the Mouse Brain. *Science* 329:682-685. https://doi.org/10.1126/science.1190831
[63] Haig D (2004) Genomic Imprinting and Kinship: How Good is the Evidence? *Annual Review of Genetics* 38:553-585. https://doi.org/10.1146/annurev.genet.37.110801.142741
[64] Tucci V, Isles AR, Kelsey G, et al. (2019) Genomic Imprinting and Physiological Processes in Mammals. *Cell* 176:952-965. https://doi.org/10.1016/j.cell.2019.01.043
[65] Gehring M (2013) Genomic Imprinting: Insights From Plants. *Annual Review of Genetics* 47:187-208. https://doi.org/10.1146/annurev-genet-110711-155527
[66] Gehring M, Missirian V, Henikoff S (2011) Genomic Analysis of Parent-of-Origin Allelic Expression in Arabidopsis thaliana Seeds. *PLoS ONE* 6:e23687. https://doi.org/10.1371/journal.pone.0023687
[67] Wolff P, Weinhofer I, Seguin J, et al. (2011) High-Resolution Analysis of Parent-of-Origin Allelic Expression in the Arabidopsis Endosperm. *PLoS Genetics* 7:e1002126. https://doi.org/10.1371/journal.pgen.1002126
[68] Waters AJ, Makarevitch I, Eichten SR, et al. (2011) Parent-of-Origin Effects on Gene Expression and DNA Methylation in the Maize Endosperm. *The Plant Cell* 23:4221-4233. https://doi.org/10.1105/tpc.111.092668
[69] Zhang M, Zhao H, Xie S, et al. (2011) Extensive, clustered parental imprinting of protein-coding and noncoding RNAs in developing maize endosperm. *Proceedings of the National Academy of Sciences* 108:20042-20047. https://doi.org/10.1073/pnas.1112186108
[70] Luo M, Taylor JM, Spriggs A, et al. (2011) A Genome-Wide Survey of Imprinted Genes in Rice Seeds Reveals Imprinting Primarily Occurs in the Endosperm. *PLoS Genetics* 7:e1002125. https://doi.org/10.1371/journal.pgen.1002125
[71] Hsieh TF, Ibarra CA, Silva P, et al. (2009) Genome-Wide Demethylation of Arabidopsis Endosperm. *Science* 324:1451-1454. https://doi.org/10.1126/science.1172417
[72] Ghoul M, Mitri S (2016) The Ecology and Evolution of Microbial Competition. *Trends in Microbiology* 24:833-845. https://doi.org/10.1016/j.tim.2016.06.011
[73] Nadell CD, Drescher K, Foster KR (2016) Spatial structure, cooperation and competition in biofilms. *Nature Reviews Microbiology* 14:589-600. https://doi.org/10.1038/nrmicro.2016.84
[74] Oliveira NM, Niehus R, Foster KR (2014) Evolutionary limits to cooperation in microbial communities. *Proceedings of the National Academy of Sciences* 111:17941-17946. https://doi.org/10.1073/pnas.1412673111
[75] Ostrowski EA, Katoh M, Shaulsky G, et al. (2008) Kin Discrimination Increases with Genetic Distance in a Social Amoeba. *PLoS Biology* 6:e287. https://doi.org/10.1371/journal.pbio.0060287
[76] Smukalla S, Caldara M, Pochet N, et al. (2008) FLO1 Is a Variable Green Beard Gene that Drives Biofilm-like Cooperation in Budding Yeast. *Cell* 135:726-737. https://doi.org/10.1016/j.cell.2008.09.037
[77] Gilbert OM, Foster KR, Mehdiabadi NJ, et al. (2007) High relatedness maintains multicellular cooperation in a social amoeba by controlling cheater mutants. *Proceedings of the National Academy of Sciences* 104:8913-8917. https://doi.org/10.1073/pnas.0702723104
[79] Queller DC, Ponte E, Bozzaro S, et al. (2003) Single-Gene Greenbeard Effects in the Social Amoeba Dictyostelium discoideum. *Science* 299:105-106. https://doi.org/10.1126/science.1077742
[81] Mitri S, Xavier JB, Foster KR (2011) Social evolution in multispecies biofilms. *Proceedings of the National Academy of Sciences* 108:10839-10846. https://doi.org/10.1073/pnas.1100292108
[82] Gore J, Youk H, van Oudenaarden A (2009) Snowdrift game dynamics and facultative cheating in yeast. *Nature* 459:253-256. https://doi.org/10.1038/nature07921
[83] Santorelli LA, Thompson CRL, Villegas E, et al. (2008) Facultative cheater mutants reveal the genetic complexity of cooperation in social amoebae. *Nature* 451:1107-1110. https://doi.org/10.1038/nature06558
[84] Bourke AFG (2011) The validity and value of inclusive fitness theory. *Proceedings of the Royal Society B: Biological Sciences* 278:3313-3320. https://doi.org/10.1098/rspb.2011.1465
[85] Birch J, Okasha S (2015) Kin Selection and Its Critics. *BioScience* 65:22-32. https://doi.org/10.1093/biosci/biu196
[86] Manichaikul A, Mychaleckyj JC, Rich SS, et al. (2010) Robust relationship inference in genome-wide association studies. *Bioinformatics* 26:2867-2873. https://doi.org/10.1093/bioinformatics/btq559
[87] Wang J (2002) An Estimator for Pairwise Relatedness Using Molecular Markers. *Genetics* 160:1203-1215. https://doi.org/10.1093/genetics/160.3.1203
[88] Speed D, Balding DJ (2015) Relatedness in the post-genomic era: is it still useful? *Nature Reviews Genetics* 16:33-44. https://doi.org/10.1038/nrg3821
[89] Queller DC, Goodnight KF (1989) ESTIMATING RELATEDNESS USING GENETIC MARKERS. *Evolution* 43:258-275. https://doi.org/10.1111/j.1558-5646.1989.tb04226.x
[90] Wang J (2017) Estimating pairwise relatedness in a small sample of individuals. *Heredity* 119:302-313. https://doi.org/10.1038/hdy.2017.52
[91] Thompson EA (2013) Identity by Descent: Variation in Meiosis, Across Genomes, and in Populations. *Genetics* 194:301-326. https://doi.org/10.1534/genetics.112.148825
[92] Wang J (2011) coancestry : a program for simulating, estimating and analysing relatedness and inbreeding coefficients. *Molecular Ecology Resources* 11:141-145. https://doi.org/10.1111/j.1755-0998.2010.02885.x
[93] Jones OR, Wang J (2010) COLONY: a program for parentage and sibship inference from multilocus genotype data. *Molecular Ecology Resources* 10:551-555. https://doi.org/10.1111/j.1755-0998.2009.02787.x
[94] Weir BS, Anderson AD, Hepler AB (2006) Genetic relatedness analysis: modern data and new challenges. *Nature Reviews Genetics* 7:771-780. https://doi.org/10.1038/nrg1960
[95] Patten MM, Ross L, Curley JP, et al. (2014) The evolution of genomic imprinting: theories, predictions and empirical tests. *Heredity* 113:119-128. https://doi.org/10.1038/hdy.2014.29
[96] Spencer HG, Clark AG (2014) Non-conflict theories for the evolution of genomic imprinting. *Heredity* 113:112-118. https://doi.org/10.1038/hdy.2013.129
[97] Batista RA, Köhler C (2020) Genomic imprinting in plants—revisiting existing models. *Genes & Development* 34:24-36. https://doi.org/10.1101/gad.332924.119
[98] Rodrigues JA, Zilberman D (2015) Evolution and function of genomic imprinting in plants. *Genes & Development* 29:2517-2531. https://doi.org/10.1101/gad.269902.115
[99] Hatorangan MR, Laenen B, Steige KA, et al. (2016) Rapid Evolution of Genomic Imprinting in Two Species of the Brassicaceae. *The Plant Cell* 28:1815-1827. https://doi.org/10.1105/tpc.16.00304
[100] Pignatta D, Erdmann RM, Scheer E, et al. (2014) Natural epigenetic polymorphisms lead to intraspecific variation in Arabidopsis gene imprinting. *eLife* 3:e03198. https://doi.org/10.7554/elife.03198
[101] Wolf JB, Hager R (2006) A Maternal–Offspring Coadaptation Theory for the Evolution of Genomic Imprinting. *PLoS Biology* 4:e380. https://doi.org/10.1371/journal.pbio.0040380
[102] Jaenike J (2001) Sex Chromosome Meiotic Drive. *Annual Review of Ecology and Systematics* 32:25-49. https://doi.org/10.1146/annurev.ecolsys.32.081501.113958
[103] Haig D (2006) Intragenomic politics. *Cytogenetic and Genome Research* 113:68-74. https://doi.org/10.1159/000090816
[104] Perez JD, Rubinstein ND, Fernandez DE, et al. (2015) Quantitative and functional interrogation of parent-of-origin allelic expression biases in the brain. *eLife* 4:e07860. https://doi.org/10.7554/elife.07860
[105] Massonnet M, Cochetel N, Minio A, et al. (2020) The genetic basis of sex determination in grapes. *Nature Communications* 11:2902. https://doi.org/10.1038/s41467-020-16700-z
[106] Gaborieau L, Brown GG, Mireau H (2016) The Propensity of Pentatricopeptide Repeat Genes to Evolve into Restorers of Cytoplasmic Male Sterility. *Frontiers in Plant Science* 7:1816. https://doi.org/10.3389/fpls.2016.01816
[107] Case AL, Finseth FR, Barr CM, et al. (2016) Selfish evolution of cytonuclear hybrid incompatibility in Mimulus. *Proceedings of the Royal Society B: Biological Sciences* 283:20161493. https://doi.org/10.1098/rspb.2016.1493
[109] McCauley DE, Bailey MF (2009) Recent advances in the study of gynodioecy: the interface of theory and empiricism. *Annals of Botany* 104:611-620. https://doi.org/10.1093/aob/mcp141
[110] Case AL, Willis JH (2008) HYBRID MALE STERILITY IN MIMULUS (PHRYMACEAE) IS ASSOCIATED WITH A GEOGRAPHICALLY RESTRICTED MITOCHONDRIAL REARRANGEMENT. *Evolution* 62:1026-1039. https://doi.org/10.1111/j.1558-5646.2008.00360.x
[111] Hanson MR (2004) Interactions of Mitochondrial and Nuclear Genes That Affect Male Gametophyte Development. *The Plant Cell* 16:S154-S169. https://doi.org/10.1105/tpc.015966
[113] Frank SA (1989) The Evolutionary Dynamics of Cytoplasmic Male Sterility. *The American Naturalist* 133:345-376. https://doi.org/10.1086/284923
[114] Badouin H, Velt A, Gindraud F, et al. (2020) The wild grape genome sequence provides insights into the transition from dioecy to hermaphroditism during grape domestication. *Genome Biology* 21:223. https://doi.org/10.1186/s13059-020-02131-y
[115] Chen L, Liu YG (2014) Male Sterility and Fertility Restoration in Crops. *Annual Review of Plant Biology* 65:579-606. https://doi.org/10.1146/annurev-arplant-050213-040119
[116] Touzet P, Meyer EH (2014) Cytoplasmic male sterility and mitochondrial metabolism in plants. *Mitochondrion* 19:166-171. https://doi.org/10.1016/j.mito.2014.04.009
[117] Batista RA, Moreno-Romero J, Qiu Y, et al. (2019) The MADS-box transcription factor PHERES1 controls imprinting in the endosperm by binding to domesticated transposons. *eLife* 8:e50541. https://doi.org/10.7554/elife.50541
[118] Andergassen D, Dotter CP, Wenzel D, et al. (2017) Mapping the mouse Allelome reveals tissue-specific regulation of allelic expression. *eLife* 6:e25125. https://doi.org/10.7554/elife.25125
[119] Zink F, Magnusdottir DN, Magnusson OT, et al. (2018) Insights into imprinting from parent-of-origin phased methylomes and transcriptomes. *Nature Genetics* 50:1542-1552. https://doi.org/10.1038/s41588-018-0232-7
[120] Baran Y, Subramaniam M, Biton A, et al. (2015) The landscape of genomic imprinting across diverse adult human tissues. *Genome Research* 25:927-936. https://doi.org/10.1101/gr.192278.115
[121] Crowley JJ, Zhabotynsky V, Sun W, et al. (2015) Analyses of allele-specific gene expression in highly divergent mouse crosses identifies pervasive allelic imbalance. *Nature Genetics* 47:353-360. https://doi.org/10.1038/ng.3222
[122] Wang X, Miller DC, Harman R, et al. (2013) Paternally expressed genes predominate in the placenta. *Proceedings of the National Academy of Sciences* 110:10705-10710. https://doi.org/10.1073/pnas.1308998110
[123] Wang X, Soloway PD, Clark AG (2011) A Survey for Novel Imprinted Genes in the Mouse Placenta by mRNA-seq. *Genetics* 189:109-122. https://doi.org/10.1534/genetics.111.130088
[124] Zhou Y, Browning SR, Browning BL (2020) A Fast and Simple Method for Detecting Identity-by-Descent Segments in Large-Scale Data. *The American Journal of Human Genetics* 106:426-437. https://doi.org/10.1016/j.ajhg.2020.02.010
[125] Kelleher J, Wong Y, Wohns AW, et al. (2019) Inferring whole-genome histories in large population datasets. *Nature Genetics* 51:1330-1338. https://doi.org/10.1038/s41588-019-0483-y
[126] Huisman J (2017) Pedigree reconstruction from SNP data: parentage assignment, sibship clustering and beyond. *Molecular Ecology Resources* 17:1009-1024. https://doi.org/10.1111/1755-0998.12665
[127] Browning BL, Browning SR (2013) Improving the Accuracy and Efficiency of Identity-by-Descent Detection in Population Data. *Genetics* 194:459-471. https://doi.org/10.1534/genetics.113.150029
[128] Yang J, Lee SH, Goddard ME, et al. (2011) GCTA: A Tool for Genome-wide Complex Trait Analysis. *The American Journal of Human Genetics* 88:76-82. https://doi.org/10.1016/j.ajhg.2010.11.011
[129] Chang CC, Chow CC, Tellier LC, et al. (2015) Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience* 4:7. https://doi.org/10.1186/s13742-015-0047-8
[130] Danecek P, Auton A, Abecasis G, et al. (2011) The variant call format and VCFtools. *Bioinformatics* 27:2156-2158. https://doi.org/10.1093/bioinformatics/btr330
[131] Kalinowski ST, Taper ML, Marshall TC (2007) Revising how the computer program cervus accommodates genotyping error increases success in paternity assignment. *Molecular Ecology* 16:1099-1106. https://doi.org/10.1111/j.1365-294x.2007.03089.x
[132] Purcell S, Neale B, Todd-Brown K, et al. (2007) PLINK: A Tool Set for Whole-Genome Association and Population-Based Linkage Analyses. *The American Journal of Human Genetics* 81:559-575. https://doi.org/10.1086/519795
[133] Hanna CW, Kelsey G (2014) The specification of imprints in mammals. *Heredity* 113:176-183. https://doi.org/10.1038/hdy.2014.54
[134] Hammond A, Galizi R, Kyrou K, et al. (2016) A CRISPR-Cas9 gene drive system targeting female reproduction in the malaria mosquito vector Anopheles gambiae. *Nature Biotechnology* 34:78-83. https://doi.org/10.1038/nbt.3439
[135] Burt A (2003) Site-specific selfish genes as tools for the control and genetic engineering of natural populations. *Proceedings of the Royal Society of London. Series B: Biological Sciences* 270:921-928. https://doi.org/10.1098/rspb.2002.2319
[136] Bier E (2022) Gene drives gaining speed. *Nature Reviews Genetics* 23:5-22. https://doi.org/10.1038/s41576-021-00386-0
[137] Hammond A, Pollegioni P, Persampieri T, et al. (2021) Gene-drive suppression of mosquito populations in large cages as a bridge between lab and field. *Nature Communications* 12:4589. https://doi.org/10.1038/s41467-021-24790-6
[138] Champer J, Kim IK, Champer SE, et al. (2020) Performance analysis of novel toxin-antidote CRISPR gene drive systems. *BMC Biology* 18:27. https://doi.org/10.1186/s12915-020-0761-2
[139] Carballar-Lejarazú R, Ogaugwu C, Tushar T, et al. (2020) Next-generation gene drive for population modification of the malaria vector mosquito, Anopheles gambiae. *Proceedings of the National Academy of Sciences* 117:22805-22814. https://doi.org/10.1073/pnas.2010214117
[140] Price TAR, Windbichler N, Unckless RL, et al. (2020) Resistance to natural and synthetic gene drive systems. *Journal of Evolutionary Biology* 33:1345-1360. https://doi.org/10.1111/jeb.13693
[141] Simoni A, Hammond AM, Beaghton AK, et al. (2020) A male-biased sex-distorter gene drive for the human malaria vector Anopheles gambiae. *Nature Biotechnology* 38:1054-1060. https://doi.org/10.1038/s41587-020-0508-1
[142] Dhole S, Lloyd AL, Gould F (2020) Gene Drive Dynamics in Natural Populations: The Importance of Density Dependence, Space, and Sex. *Annual Review of Ecology, Evolution, and Systematics* 51:505-531. https://doi.org/10.1146/annurev-ecolsys-031120-101013
[143] Grunwald HA, Gantz VM, Poplawski G, et al. (2019) Super-Mendelian inheritance mediated by CRISPR–Cas9 in the female mouse germline. *Nature* 566:105-109. https://doi.org/10.1038/s41586-019-0875-2
[144] Oberhofer G, Ivy T, Hay BA (2019) Cleave and Rescue, a novel selfish genetic element and general strategy for gene drive. *Proceedings of the National Academy of Sciences* 116:6250-6259. https://doi.org/10.1073/pnas.1816928116
[145] Pham TB, Phong CH, Bennett JB, et al. (2019) Experimental population modification of the malaria vector mosquito, Anopheles stephensi. *PLOS Genetics* 15:e1008440. https://doi.org/10.1371/journal.pgen.1008440
[146] Rode NO, Estoup A, Bourguet D, et al. (2019) Population management using gene drive: molecular design, models of spread dynamics and assessment of ecological risks. *Conservation Genetics* 20:671-690. https://doi.org/10.1007/s10592-019-01165-5
[147] Champer J, Chung J, Lee YL, et al. (2019) Molecular safeguarding of CRISPR gene drive experiments. *eLife* 8:e41439. https://doi.org/10.7554/elife.41439
[148] Kyrou K, Hammond AM, Galizi R, et al. (2018) A CRISPR–Cas9 gene drive targeting doublesex causes complete population suppression in caged Anopheles gambiae mosquitoes. *Nature Biotechnology* 36:1062-1066. https://doi.org/10.1038/nbt.4245
[149] Champer J, Liu J, Oh SY, et al. (2018) Reducing resistance allele formation in CRISPR gene drive. *Proceedings of the National Academy of Sciences* 115:5522-5527. https://doi.org/10.1073/pnas.1720354115
[150] Santini L, Halbritter F, Titz-Teixeira F, et al. (2021) Genomic imprinting in mouse blastocysts is predominantly associated with H3K27me3. *Nature Communications* 12:3804. https://doi.org/10.1038/s41467-021-23510-4
[151] Inoue A, Jiang L, Lu F, et al. (2017) Maternal H3K27me3 controls DNA methylation-independent imprinting. *Nature* 547:419-424. https://doi.org/10.1038/nature23262
[153] Moore GE, Ishida M, Demetriou C, et al. (2015) The role and interaction of imprinted genes in human fetal growth. *Philosophical Transactions of the Royal Society B: Biological Sciences* 370:20140074. https://doi.org/10.1098/rstb.2014.0074
[154] Akera T, Trimm E, Lampson MA (2019) Molecular Strategies of Meiotic Cheating by Selfish Centromeres. *Cell* 178:1132-1144.e10. https://doi.org/10.1016/j.cell.2019.07.001
[155] Courret C, Chang CH, Wei KHC, et al. (2019) Meiotic drive mechanisms: lessons from Drosophila. *Proceedings of the Royal Society B: Biological Sciences* 286:20191430. https://doi.org/10.1098/rspb.2019.1430
[156] Vogan AA, Ament-Velásquez SL, Granger-Farbos A, et al. (2019) Combinations of Spok genes create multiple meiotic drivers in Podospora. *eLife* 8:e46454. https://doi.org/10.7554/elife.46454
[157] Zanders SE, Unckless RL (2019) Fertility Costs of Meiotic Drivers. *Current Biology* 29:R512-R520. https://doi.org/10.1016/j.cub.2019.03.046
[158] Yu X, Zhao Z, Zheng X, et al. (2018) A selfish genetic element confers non-Mendelian inheritance in rice. *Science* 360:1130-1132. https://doi.org/10.1126/science.aar4279
[159] Dawe RK, Lowry EG, Gent JI, et al. (2018) A Kinesin-14 Motor Activates Neocentromeres to Promote Meiotic Drive in Maize. *Cell* 173:839-850.e18. https://doi.org/10.1016/j.cell.2018.03.009
[160] Meiklejohn CD, Landeen EL, Gordon KE, et al. (2018) Gene flow mediates the role of sex chromosome meiotic drive during complex speciation. *eLife* 7:e35468. https://doi.org/10.7554/elife.35468
[161] Verspoor RL, Smith JML, Mannion NLM, et al. (2018) Strong hybrid male incompatibilities impede the spread of a selfish chromosome between populations of a fly. *Evolution Letters* 2:169-179. https://doi.org/10.1002/evl3.55
[162] Hu W, Jiang ZD, Suo F, et al. (2017) A large gene family in fission yeast encodes spore killers that subvert Mendel’s law. *eLife* 6:e26057. https://doi.org/10.7554/elife.26057
[163] Nuckolls NL, Bravo Núñez MA, Eickbush MT, et al. (2017) wtf genes are prolific dual poison-antidote meiotic drivers. *eLife* 6:e26033. https://doi.org/10.7554/elife.26033
[164] Ben-David E, Burga A, Kruglyak L (2017) A maternal-effect selfish genetic element in Caenorhabditis elegans. *Science* 356:1051-1055. https://doi.org/10.1126/science.aan0621
[165] Lampson MA, Black BE (2017) Cellular and Molecular Mechanisms of Centromere Drive. *Cold Spring Harbor Symposia on Quantitative Biology* 82:249-257. https://doi.org/10.1101/sqb.2017.82.034298
[166] Iwata-Otsubo A, Dawicki-McKenna JM, Akera T, et al. (2017) Expanded Satellite Repeats Amplify a Discrete CENP-A Nucleosome Assembly Site on Chromosomes that Drive in Female Meiosis. *Current Biology* 27:2365-2373.e8. https://doi.org/10.1016/j.cub.2017.06.069
[167] Allen B, Nowak MA, Wilson EO (2013) Limitations of inclusive fitness. *Proceedings of the National Academy of Sciences* 110:20135-20139. https://doi.org/10.1073/pnas.1317588110
