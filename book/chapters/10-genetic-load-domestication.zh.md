# 第 10 章 遗传负荷与驯化代价

**地位：部分验证。** 反复出现的有害突变会降低平均适合度，且这种突变负荷主要取决于突变率，这是理论上已确立的结果；近交衰退表明群体携带许多隐性有害等位基因。驯化代价，即作物和家畜中有害变异的数目或频率增加，在水稻、木薯、向日葵、玉米和葡萄中得到支持，但在大豆和若干动物品种中不成立；而且常用的基因组指标统计的是预测的有害等位基因，而不是测得的适合度。

本仓库相关条目：[mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md)、[mutation-selection-balance](../../theories/mutation-selection-balance/THEORY.md)、[haldane-cost-of-selection](../../theories/haldane-cost-of-selection/THEORY.md)、[inbreeding-depression](../../theories/inbreeding-depression/THEORY.md)、[kondrashov-1995-dangerous-range-vsd](../../theories/kondrashov-1995-dangerous-range-vsd/THEORY.md)、[vavilov-centers-of-origin](../../theories/vavilov-centers-of-origin/THEORY.md)。

## 10.1 内容与历史

### 10.1.1 理论的陈述

Haldane 认为，在处于平衡的物种中，选择清除有害基因的速度与突变产生它们的速度相同，因此适合度损失大致等于所有突变率之和，而与每个突变的危害大小无关；他估计约为 5%，并称之为物种为保持进一步进化的能力所付出的代价 [1]。Agrawal 和 Whitlock 把突变负荷定义为分离中的有害等位基因（多数效应很小）造成的个体适合度降低，并指出近交、协同上位、群体结构和严酷环境都能通过让每次选择性死亡清除更多突变来降低负荷 [3]。有害突变会降低繁殖适合度且在基因组中普遍存在，而群体历史如何塑造它们取决于选择强度和显性度 [60]。Bertorelle 等在综述动物基因组学时表明，将遗传负荷拆分为实现负荷（又称表达负荷）和掩蔽负荷（masked load，又称近交负荷），能够增进对有害突变群体遗传学的理解 [59]。对于栽培物种，Moyers、Morrell 和 McKay 把驯化代价假说定义为驯化物种中有害变异的数目、频率或比例增加 [7]，这一预期源自驯化瓶颈和人工选择 [66]。

Haldane–Muller 原理是这一估计背后的平衡陈述。对每个基因拷贝突变率为 u、适合度为 1、1 − h s 和 1 − s 的二倍体位点，不完全隐性的突变达到接近 q̂ ≈ u / (h s) 的频率，平衡突变负荷主要由 u 决定，几乎与 s 无关 [1, 3]。完全隐性突变位于 q̂ ≈ √(u / s) 附近，因此其频率仍取决于 s，而其负荷仍接近 u。图 10.3 把这一平衡报告为 L/u，u = 1×10⁻⁵ 每个基因拷贝：在 h = 0 时，对 s = 0.001、0.01、0.1 和 1，L/u = 1.0000；在 h = 0.50 时，四个 s 值的 L/u 均为 2.0000。因此该原理陈述的是负荷，而不是等位基因频率。

遗传负荷不是一个单一数量。Crow 区分了突变负荷、分离负荷、漂变负荷和替代负荷，后者即 Haldane 的选择代价 [75, 2]。Morton、Crow 和 Muller 用近亲婚姻数据估计人类群体携带的突变损伤，这是从掩蔽负荷走向实现负荷的早期经验途径 [72]。Wallace 后来综述了遗传负荷理论和测量的五十年 [90]。Whitlock 把漂变负荷定义为小群体中漂到高频或固定的有害等位基因所造成的适合度代价 [76]。Kimura、Maruyama 和 Crow 分析了小群体中的突变负荷，其中漂变同时改变有害等位基因的频率及其造成的负荷 [73]。

### 10.1.2 历史与关键论文

在进行上述平衡分析二十年后 [1]，Haldane 把有利等位基因的替代当作第二种代价，即自然选择的代价，并提出每次替代平均约需 300 代，这将限制适应性进化的速度 [2]。近交衰退是突变负荷最显眼的部分。Charlesworth 和 Charlesworth 得出结论，隐性或部分隐性的有害等位基因（有的由突变维持，有的由平衡选择维持）是主要原因，超显性在多数情况下似乎不重要 [4]。Charlesworth 和 Charlesworth 此前综述了近交衰退及其进化后果，包括自交得以进化的条件 [80]。Charlesworth 和 Willis 总结了近交衰退的遗传学，强调有害等位基因的显性度，而不是单独的超显性，解释了大部分适合度下降 [79]。

Kimura 询问，若要使遗传负荷最小，会偏好怎样的突变率和显性度 [74]。Kondrashov 论证，有性生殖可能因有助于清除有害突变而受到青睐 [86]，而 Muller 此前已把重组与突变进展联系起来 [91]。Otto 综述了有性生殖的进化之谜，其中包括有害突变的作用 [92]。Lynch、Conery 和 Bürger 分析了小群体中的突变积累与灭绝 [89]。随后 Kondrashov 询问，为什么基因组没有被极轻微有害突变摧毁 [85]。Kimura 和 Maruyama 处理了位点间适合度存在上位相互作用时的突变负荷 [87]。

驯化代价的想法来自水稻基因组：Lu 等发现，水稻驯化期间的氨基酸替代多于野生种之间比较的预期，且激进型替代尤其多，他们提出人工选择提高了连锁有害突变的频率 [6]。Hedrick 和 Garcia-Dorado 总结了清除和遗传拯救如何缓解近交期间的适合度下降，以及为什么两者都不是可靠的办法 [5]。Makino 等将五种家养动物（狗、猪、兔、鸡和家蚕）和两种作物（水稻和大豆）的混合全基因组数据与其野生祖先进行比较后得出结论，有害变异升高是驯化物种的常见特征，但并非普遍存在 [66]。Allaby、Ware 和 Kistler 在观察到三种主要一年生作物的考古基因组并未显示早期多样性急剧下降后，也重新审视了驯化瓶颈 [44]。Doebley、Gaut 和 Smith 综述了作物驯化的分子遗传学，包括从现存变异和新突变中鉴定出的基因 [108]。

## 10.2 预测

### 10.2.1 负荷与突变率

在平衡时，不完全隐性突变造成的负荷接近基因组有害突变率，几乎与效应大小无关 [1, 3]。图 10.3 把这种无关性写成数值。在 u = 1×10⁻⁵ 每个基因拷贝时，对 s = 0.001、0.01、0.1 和 1，h = 0.50 时 L/u = 2.0000。在完全隐性极限 h = 0 时，同样四个 s 值的 L/u = 1.0000，且在 s = 0.01 时平衡频率 q̂ = 0.0316，与 √(u / s) 相符。中间显性度位于这两个极限之间：在 s = 0.01 且 h = 0.02 时，L/u = 1.4699，q̂ = 0.0235；在 s = 1 且 h = 0.02 时，L/u = 1.9771。因此更强的选择会降低 q̂，但一旦 h 离开 0，负荷仍接近 2u。当 h ≫ √(u / s) 时，加性近似成立；低于这一尺度时，L/u 从接近 1 的隐性极限移向接近 2 的 Haldane–Muller 值。Kimura、Maruyama 和 Crow 表明，这一大群体结果在小群体中会被修正，漂变可使突变负荷相对无限群体值升高或降低 [73]。

### 10.2.2 遗传负荷的四种类型

突变负荷是反复有害突变造成的平衡适合度代价 [1, 3, 75]。分离负荷是在平衡选择位点上因孟德尔分离而产生较低适合度基因型的代价 [75]。漂变负荷是有害等位基因因选择相对漂变较弱而达到高频或固定所造成的代价 [76, 73]。替代负荷，即 Haldane 的选择代价，是适应性进化中替换等位基因的适合度代价 [2, 75]。Wallace 综述了五十年来这些负荷如何被定义和测量 [90]。驯化瓶颈可以在不改变突变率的情况下提高漂变负荷，而人工选择可以增加替代负荷，同时搭便车提高连锁有害等位基因的频率 [6, 7, 2]。

![图 10.5](../figures/ch10/fig10_5_four_kinds_of_genetic_load.png)

**图 10.5. 遗传负荷的四种类型。** (a) **突变负荷**：反复出现的有害突变受到纯化选择的对抗，因此对不完全隐性的突变，平衡负荷接近基因组有害突变率 U [1, 3, 75]。(b) **分离负荷**：在杂合子优势（W_Aa > W_AA, W_aa）下，孟德尔 1:2:1 分离在每一代都会产生适合度较低的纯合子 AA 和 aa [75]。(c) **漂变负荷**：在小群体中或瓶颈之后，当 Ne s 低于 1 时，漂变压倒纯化选择，有害等位基因可达到高频或固定，实现负荷因而保持在高位 [76, 73]。(d) **替代负荷**：新的有利等位基因从低频开始并扩展至固定，这一替换过程中的选择性死亡就是 Haldane 的选择代价 [2, 75]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [1, 2, 3, 73, 75, 76]。

### 10.2.3 显性度、近交与清除

显性度 h 决定有害等位基因是否在杂合子中表达。完全隐性致死等位基因在保持杂合时对实现负荷贡献很小，却贡献很大的掩蔽负荷，近交会使其暴露 [4, 79, 80]。轻度有害的加性等位基因在任何时候都对实现负荷有贡献，近交时几乎不增加额外负荷。图 10.4 使用与图 10.3 相同的突变–选择平衡，并报告 5,000 个位点的负荷。掩蔽负荷定义为 L(F = 1) − L(F = 0)。对轻度加性类，s = 0.002，h = 0.5，在 F = 0、0.25、0.5 和 1 时实现负荷 = 0.0999。对强有害近隐性类，s = 0.5，h = 0.02，在 F = 0 时实现负荷 = 0.0968，随后在 F = 0.25 时为 0.6639，在 F = 0.50 时为 1.2310，在 F = 1 时为 2.3653。对 s = 0.5，掩蔽负荷在 h = 0 时为 11.1057，在 h = 0.02 时为 2.2685，在 h = 0.10 时为 0.3793，在 h = 0.50 时为 0.0000。5,000 个位点上大于 1 的合计，例如 2.3653 和 11.1057，处于对数适合度或致死当量尺度，平均适合度约为 e^(−L)。在 F 从 0 跳到 1 之后，一代选择清除的等位基因比例，对隐性致死（s = 1，h = 0）为 1.0000，对轻度加性等位基因（s = 0.002，h = 0.5）为 0.0020。

Kirkpatrick 和 Jarne 分析了瓶颈如何改变近交衰退和遗传负荷 [83]。Balick 等表明，显性度控制对瓶颈的响应：加性或显性有害等位基因可以略增，而完全或部分隐性等位基因可以急剧减少 [82]。García-Dorado 把近交、清除、突变和普通选择当作缩小群体适合度下降的共同原因 [77]。Caballero、Bravo 和 Wang 综述了近交负荷和清除对小群体短期存活与保护管理的含义 [78]。Bataillon 和 Kirkpatrick 表明，有限群体中由轻度有害突变引起的近交衰退取决于群体大小 [88]。Byers 和 Waller 询问植物群体是否清除其遗传负荷，以及群体大小和交配历史如何影响近交衰退 [120]。Crnokrak 和 Barrett 综述了清除的实验证据 [121]。Husband 和 Schemske 比较了植物近交衰退的幅度和时间 [122]。Huber 等论证，基因表达驱动显性度的进化 [99]。Szpiech 等发现，长纯合片段富集有害变异 [98]。

![图 10.6](../figures/ch10/fig10_6_dominance_masking_inbreeding_purging.png)

**图 10.6. 显性掩蔽、近交清除与克隆庇护负荷。** 上行路径，有性异交群体：隐性有害等位基因 a 在杂合子 Aa 中被掩蔽，形成隐藏的掩蔽负荷；自交或群体瓶颈把杂合子变成纯合子，使隐性 aa 纯合子作为实现负荷暴露出来，纯化选择随后可将其清除，留下 a 等位基因较少的已清除群体 [4, 79, 80, 8, 77, 78]。下行路径，葡萄或马铃薯等无性繁殖的多年生作物：营养繁殖在不经过减数分裂和自交的情况下保持原有杂合子，体细胞和祖先有害等位基因以杂合状态积累，形成隐藏于清除之外的庇护负荷 [9, 12, 84]；一旦强行自交或有性杂交，庇护的隐性负荷在多个位点同时暴露，引发严重的近交衰退，图中表现为萎蔫的后代、塌陷的花序和幼苗死亡。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [4, 8, 9, 12, 77, 78, 79, 80, 84]。

### 10.2.4 瓶颈

瓶颈期间，由于当有效群体大小 Ne 与选择系数 s 的乘积（Ne s）低于约 1 时选择失效，轻度有害等位基因随漂变上升，实现负荷升高并保持在高位；强有害的隐性等位基因在纯合子中暴露并被清除（图 10.2）[8]。图 10.4 是这一对照的确定性版本：加性负荷随 F 上升保持平坦，而近隐性负荷则因纯合子暴露隐藏等位基因而攀升。Balick 等从理论和模拟得到同样的定性划分：瓶颈后再扩张之后，加性等位基因和隐性等位基因朝相反方向移动 [82]。Gravel 询问选择何时有效，把受选等位基因的命运与群体历史联系起来 [97]。Simons 和 Sella 综述了近期群体历史如何塑造人类及其近缘物种的有害突变负荷 [95]。Lohmueller 综述了人类群体中有害遗传变异的分布 [96]。

### 10.2.5 驯化

瓶颈、自交以及与受选等位基因的搭便车应使驯化物种中有害变异的数目和频率增加 [6, 7]。克隆繁殖应把隐性等位基因保护在杂合状态中 [9]。Eyre-Walker 和 Keightley 综述了新突变的适合度效应分布，该分布决定有多少变异接近中性、轻度有害或强有害 [81]。Keightley 和 Eyre-Walker 根据核苷酸多态频率联合推断该分布和群体历史 [107]。Wright、Kalisz 和 Slotte 综述了植物自交的进化后果 [118]。Brandvain 和 Wright 讨论了非平衡世界中自然选择的限度，包括驯化和分布区变化 [119]。Peischl、Dupanloup、Kirkpatrick 和 Excoffier 分析了分布区扩张期间有害突变的积累 [93]。随后 Peischl 和 Excoffier 处理了突变为隐性且存在现存变异时的扩张负荷 [94]。因此，驯化期间的分布区扩散可以在瓶颈之上再叠加扩张负荷 [93, 94, 10]。

### 10.2.6 渐渗

来自长期 Ne 更大的野生近缘种的基因流应降低驯化物种在渐渗区域的负荷 [10]。

### 10.2.7 克隆性与受保护负荷

Haag 和 Roze 分析了有性和无性二倍体中的遗传负荷。没有分离时，部分隐性杂合子可以因漂变上升，而纯合子仍受选择抑制，因此无性二倍体的突变负荷可以高于有性二倍体，尤其是在有限或再分群体中 [84]。这一受保护负荷机制是克隆作物的理论对应：隐性等位基因仍隐藏在杂合子中，不会被减数分裂暴露 [9, 12, 84]。Kondrashov 关于有性生殖有助于清除有害突变的论证，以及 Muller 棘轮在不重组基因组中的作用，都紧挨着这一结果 [86, 91, 92]。

## 10.3 支持证据

### 10.3.1 水稻

驯化的粳稻和籼稻个体比普通野生稻（*O. rufipogon*）多约 3–4% 的有害等位基因，有害变异富集在低重组区，并在推定的选择性扫荡区内频率上升；模拟表明转向自交是主要驱动因素 [11]。非洲稻（*Oryza glaberrima*）独立于亚洲稻被驯化。Cubry 等分析了 246 个新基因组，推断驯化摇篮位于内尼日尔三角洲，此前大多数野生群体已经下降，随后栽培扩张，最近又因亚洲稻引入非洲而下降 [125]。该研究重建的是群体历史；它没有报告亚洲稻研究所用的那种有害等位基因普查 [11, 125]。

### 10.3.2 木薯

在 241 份材料中，瓶颈和克隆繁殖使有害等位基因数增加了 26%，并固定了许多有害氨基酸变化；有限的重组使清除失效，育种通过把隐性突变掩盖在杂合子中维持了产量 [12]。Bredeson 等组装了木薯基因组，测序了全球野生和栽培 *Manihot* 材料，发现广泛的种间混合；他们指出木薯通常克隆繁殖，并携带相当大的遗传负荷 [116]。

### 10.3.3 向日葵及其近缘种

在驯化向日葵中，剩余变异偏向非同义和预测有害的突变，它们在低重组区积累；朝鲜蓟和刺菜蓟中也有类似模式 [13]。

### 10.3.4 玉米

漫长的驯化瓶颈和连续的奠基者效应使玉米相对类蜀黍的有害等位基因增加，在安第斯玉米中最明显；高地中来自 *Zea mays* ssp. *mexicana* 的渐渗降低了它们 [10]。在一套大规模玉米自交系群体中，大多数推定有害的 SNP 在各遗传群内保持低频，而与复杂性状相关的基因富集了有害变异，这与杂种优势的显性模型一致 [69]。Hufford 等重测序了 75 份野生、地方品种和改良玉米材料，报告驯化后多样性恢复、可能来自野生近缘种的渐渗，以及驯化期间的选择强于改良期间 [109]。Rodgers-Melnick 等发现，多样玉米中的重组稳定且可预测，并且用 GERP 鉴定的推定有害多态在重组热点中显示较低的遗传负荷 [110]。Yang 等发现，有害等位基因的不完全显性对玉米性状变异和杂种优势有实质贡献；优良自交系的推定有害位点负担低于一组可比的传统地方品种，且危害更大的变异通常更隐性 [111]。Kremling 等发现，玉米中稀有等位基因负担与基因表达失调和适合度损失相关，并且祖先稀有变异富集于在现代自交系中定位的表达数量性状位点 [112]。

### 10.3.5 大麦和大豆品种

单个大麦和大豆品种平均携带数百个有害 SNP，已知改变表型的变异被预测为有害的比例高于全基因组平均 [14]。

### 10.3.6 野生动物

在阿尔卑斯羱羊中，记录详细的再引入瓶颈清除了高度有害的突变，同时轻度有害突变积累，即使在约 1,000 个体的群体中也是如此 [8]。Robinson 等结合基因组、形态和模拟证据研究岛屿狐：长期小群体大小降低了强有害隐性等位基因的负担，并且没有近交衰退 [124]。

## 10.4 反面证据与难点

### 10.4.1 大豆

在 781 份材料中，大豆地方品种的有害突变比野生大豆少 7.1%，从地方品种到改良品种又减少 1.4%，驯化选择性扫荡区的有害负担也较低（图 10.1）[15]。

### 10.4.2 动物

Bosse 等用商业猪和鸡品系的数据认为，驯化本身并不是遗传侵蚀的前提 [16]。欧洲家猪是一个例外，它们没有经历强烈瓶颈，且可能存在与野猪的基因流 [66]，而现代马 [68] 和狗 [67] 则表现出有害变异的增加。Cruz、Vila 和 Webster 比较了狗和狼的核基因，发现狗中 SNP 的 dN/dS 比值比狼大约高 50%；他们认为这些等位基因多数是轻度有害的，驯化瓶颈以及与受选位点的搭便车可能促成了这一增加 [113]。

### 10.4.3 人类

欧裔美国人携带的纯合有害基因型更多，非同义变异比例也高于非裔美国人 [17]；但每个个体有害突变的平均负担非常相近 [18]，直接测量非同义替代的积累时，也没有发现非洲以外群体负荷更高 [19]。Henn 等强调，负荷估计取决于所假设的显性度和选择系数，而这些参数了解很少 [20]。Do 等把 R_X/Y 定义为：从群体 X 和 Y 抽取基因组，统计各自私有的衍生突变，再构成比值；选择效力相等时 R_X/Y = 1 [19]。Simons 和 Sella，以及 Lohmueller，综述了在这类比较中应如何解读近期历史和有害变异的分布 [95, 96]。

### 10.4.4 测量

预测有害等位基因的计数取决于注释工具、参考偏倚和显性度，条件性有害的变异在作物中甚至可能受青睐 [14, 21]。解释负荷所需的群体历史本身也在修订之中 [22]。此外，在自然群体中作用于每个突变的选择强度是未知的 [60]。SIFT 预测影响蛋白质功能的氨基酸变化 [100]。PROVEAN 预测氨基酸替代和插入缺失的功能效应 [101]。GERP 和 GERP++ 根据被拒绝的替代估计进化约束 [102, 103]。PolyPhen-2 预测有害错义突变 [105]。CADD 为人的变异给出相对致病性评分 [104]。这些工具没有共同尺度，被其中任一工具标记的等位基因计数都不是适合度测量 [14, 20, 59, 100, 101, 102, 103, 104, 105]。图参考把变异表示在参考本身之中，可以降低比对偏倚 [106]。

### 10.4.5 替代代价

Haldane 对适应性替代速度的限制取决于选择如何同时作用于许多位点的假设 [2]；本仓库的相关条目讨论了这些假设。Crow 把这一替代负荷与突变负荷、分离负荷和漂变负荷放在一起处理 [75]。

## 10.5 地位与理由

### 10.5.1 地位标签及其理由

**部分验证。** 突变负荷、由隐性等位基因引起的近交衰退以及清除都有理论和数据支持 [1, 4, 8]。驯化后有害负担增加见于若干作物 [10, 11, 12, 13]，但大豆中没有 [15]，部分家畜中也没有 [16]；而且多数情况下测的是预测的有害等位基因计数，而不是适合度损失 [20]。

### 10.5.2 什么结果会改变判断

改变这一判断需要三方面进展。第一，基于序列的估计缺少直接适合度测量 [59]，且选择强度未知 [60]；在 229 个生物质高粱品系中，突变负担与生物量、株高、比叶面积和组织淀粉含量呈负相关，尽管表型贡献似乎取决于性状遗传结构 [64]。第二，将实现负荷与掩蔽负荷区分开来 [59]，可以与小群体近交衰退的模拟 [61]、阐明清除和漂变如何改变负荷组成的框架 [62]，以及针对选择和显性度预测困难的计算模拟 [63] 结合起来。第三，解释为什么高粱 [65] 和大豆 [15] 偏离预期将检验该假说的普适性。

## 10.6 植物、作物与葡萄

### 10.6.1 葡萄

栽培葡萄杂合状态的有害突变多于其野生祖先，部分原因是克隆繁殖保护了隐性突变 [9]。结构变异受到强纯化选择，倒位和易位尤甚，但仍以隐性杂合形式在克隆谱系中积累 [23]。来自欧洲野生葡萄的渐渗带来了适应性等位基因，也提高了有害负担，且大多隐藏在杂合子中 [24]。在一个黑比诺系谱中，杂交和克隆掩盖了大部分有害和结构负担，而自交则清除了它们 [25]。更广泛地说，Gaut、Díez 和 Morrell 指出，多年生作物预期会遵循不同于一年生作物的驯化过程，并产生不同的遗传结果，他们还讨论了瓶颈、渐渗和负荷 [45]。Myles 等刻画了 1,000 多份栽培葡萄和野生 *Vitis vinifera* subsp. *sylvestris* 样本的全基因组变异，支持近东起源，发现葡萄进入欧洲时来自当地 *sylvestris* 的渐渗，以及较弱的驯化瓶颈随后广泛的营养繁殖 [114]。Liang 等重测序了 472 份 *Vitis* 材料，鉴定出驯化葡萄中有效群体大小近期的扩张和收缩，并发现浆果可食性和抗逆性改良的选择性扫荡 [115]。这两项多样性研究都不是 Zhou 等所报告的那种有害等位基因普查 [9, 114, 115]。

### 10.6.2 马铃薯

马铃薯是一个近交衰退严重的克隆四倍体作物：151 份二倍体马铃薯携带约 34.5 万个预测有害替代，富集在着丝粒附近，F2 群体中的分离偏差定位了有害隐性等位基因 [26]。追踪纯合度和有害突变的基因组设计培育出了可育的自交系和有活力的杂种 [27]；从深层茄科系统发育推断的有害突变提高了产量的基因组预测精度 [28]。Hardigan 等测序了块茎茄属多样性群体，发现二倍体和四倍体 *S. tuberosum* 的序列多样性超过其他作物重测序研究，并鉴定了驯化和随后改良期间受选择的基因 [117]。他们写道，育种群体结构较弱，这与如下假说一致：近交会暴露遗传负荷，而育种者在掩盖有害突变的同时，从杂合位点重新组合等位基因 [117]。

### 10.6.3 自交作物

在连续自交六代的玉米品系中，杂合的推定有害 SNP 优先丢失，在高重组区丢失更快 [29]。在 *Eichhornia paniculata* 中，自交群体的选择效率降低，同时隐性有害突变被清除 [30]。连锁累赘会把负荷带回来：向日葵自交系中的野生渐渗降低了编码序列中的负荷，但大多降低了产量和品质 [31]。在 *Arabis alpina* 中，Laenen 等发现，异交和混合交配群体保持相近的多样性和有效的纯化选择，而高度自交的斯堪的纳维亚群体多样性大幅下降并积累遗传负荷，很可能是因为冰后期殖民瓶颈 [123]。

## 10.6a Vavilov 起源中心与驯化综合征

作物起源于何处、栽培中哪些性状发生了变化，这两个问题不同于遗传负荷。不过，它们都可能影响产生驯化代价的群体历史和选择作用 [6, 7, 22]。有两个由来已久的观点为这些问题搭起了框架。按 Vavilov 的说法，起源中心是范围较小的区域，多在山区和山麓，栽培植物在那里起源，品种多样性往往十分突出 [32]。驯化综合征，指栽培植物与其野生祖先之间反复出现的一组形态和生理差异 [33]。从这里引用的奠基性文献来看，起源中心模型的地位是已提出（待检验），并受到非中心替代观点的质疑 [32, 34]。驯化综合征作为一种描述性规律，同样是已提出（待检验）[33]。考古植物学数据显示，其性状变化缓慢，历时数百年至数千年，且速率不同 [35, 36]。对作物起源的基因组检验，包括对葡萄的检验，结论并不一致（见 10.6a.1）。

### 10.6a.1 起源中心与非中心

Vavilov 区分了栽培植物的七个主要世界起源中心。对他研究的大多数作物，他发现其起源区限于较小的地域，多在山区和山麓地带，并写道这七个中心是在极其丰富的野生植物区系的基础上形成的 [32]。地方品种，是指由农民而非现代育种项目维持的传统、适应当地的作物群体。野生近缘种，则是与作物亲缘关系密切的未驯化物种或群体。Harlan 则提出，农业在三个地区各自独立起源。每个地区都有一个中心和一个非中心。非中心是驯化活动分散在 5000 至 1 万公里范围内的区域。作物不一定起源于中心 [34]。

- **多样性与起源。** 地方品种的高多样性本身并不能确定单一的驯化地点。Vavilov 本人写道，他所说的原生起源区往往（但不总是）形态多样性很高 [32]。Harlan 认为作物不一定起源于中心 [34]。对漫长驯化过程的模拟表明，即使作物有多个起源，全基因组数据也可能只指向单一地点 [37]。
- **扩散后的基因流。** 作物扩散之后，来自当地野生近缘种的基因流可以在远离最初栽培地的地方增加变异。例如，*Zea mays* ssp. *mexicana* 渐渗到高地玉米 [10]，欧洲野生葡萄渐渗到栽培葡萄 [24]。
- **克隆作物与葡萄。** 检验起源中心需要地方品种和野生近缘种的群体样本。葡萄是克隆繁殖的多年生作物 [9]，品种无需有性重组就能被带到远离原产地的地方。因此，仅凭葡萄园样地或现代葡萄酒产区的主成分分析，并不能检验起源中心。对葡萄的大规模重测序研究给出了两种答案。Dong 等用 3,525 份栽培和野生材料推断出两次驯化，约 1.1 万年前发生在西亚和高加索 [38]。Xiao 等用 345 份样本推断出单次驯化。过去约 2000 年间，欧洲野生葡萄与栽培葡萄之间持续发生基因流，主要是从野生葡萄流向酿酒葡萄 [24]。这两项研究本身都不是对 Vavilov 七个中心的检验。
- **检验地理起源。** 下面是一种可能的检验思路，属于设想，尚无已发表的流程。做法是去除克隆重复、考虑距离隔离后，在完整地理分布范围内比较野生近缘种和地方品种。由此判断多样性和祖先等位基因是集中在某一有限区域，还是呈分散、多起源或距离隔离的格局。若结果指向单一区域，还须对照 [37] 中的模拟加以检查。
- **什么结果会推翻起源中心模型。** 去除克隆重复并考虑距离隔离后，野生近缘种和地方品种的多样性没有集中在地理范围很小的区域。

### 10.6a.2 驯化综合征

Hammer 把驯化综合征阐述为反复将栽培植物与其野生祖先区分开来的一组性状。这个术语本身可追溯到 Faegri（1981），Hammer 在文中引用了他 [33]。他举的例子包括大麦的韧性穗轴、不再散落种子的罂粟蒴果，以及菜豆从攀缘型变为灌木型的生长型，同时荚、种子和花变大，这一例取自 Evans（1980）[33]。他把综合征看作一个往往持续数百年甚至数千年的进化过程的结果。他还把作物分为两类。一类是种子繁殖、受群体选择的大田作物。另一类是营养繁殖、受个体选择的园艺作物 [33]。

这一综合征概括了许多种子作物中真实存在的平行变化 [33, 35]，但各个性状并不是作为一个整体出现的。考古植物学证据表明，多数性状变化缓慢，历时数百年至数千年 [35]。不同作物类群的顺序也不同。在禾本科中，籽粒大小和形状的增加早于不落粒穗的固定。在豆类中，种子变大可能推迟了 2,000 至 4,000 年 [36]。对 203 种食用作物的调查发现，模式作物的若干典型特征（包括落粒性丧失和多次起源）在更广的作物集合中不那么常见 [39]。在多年生果树作物中，形态变化与一年生作物相似，但交配系统的进化和繁殖方式不同 [40]。

这两个框架都与驯化代价直接相关。对驯化综合征位点的选择，会通过搭便车效应将连锁有害突变带到更高的频率。同时，从有限起源地向外扩张或经历连续的奠基者效应，会降低有效群体大小并提高实现负荷 [6, 7, 10, 22]。驯化期间的分布区扩散也可以作为扩张负荷积累有害突变，包括这些突变为隐性且存在现存变异的情形 [93, 94]。据报道，在多年生果树作物中，克隆繁殖、多次起源和作物与野生种之间的基因流使驯化瓶颈较轻 [40]。在通过营养繁殖保留杂合谱系的克隆作物中，隐性有害变异可能会受到保护而非被清除，葡萄的模拟也显示了这一点 [9]。这让驯化地理、性状进化与突变负担之间的联系变得复杂，难以简单归结 [9, 22]。

## 10.7 用公开数据检验

### 10.7.1 数据

检验这一假说需要作物及其野生祖先的重测序数据，加一个外类群，例如水稻和普通野生稻、木薯 HapMap、大豆和野大豆，或野生和栽培葡萄 [11, 12, 15, 24]。

### 10.7.2 工具

注释可使用 SIFT、PROVEAN、GERP、GERP++、PolyPhen-2 或 CADD，或 BAD_Mutations 这样的系统发育似然比检验 [14, 100, 101, 102, 103, 104, 105]；带显性度的正向模拟可在 SLiM 中运行，近交可用 ROH 检测工具测量。长纯合片段本身也可以富集有害变异 [98]。

### 10.7.3 分析

分析分四步进行。第一，用外类群确定等位基因的祖先状态并注释衍生等位基因。第二，分别按纯合和杂合统计每个基因组的衍生有害等位基因数，并与同一些个体中的同义计数比较 [18, 19]。R_X/Y 从群体 X 和 Y 抽取基因组，统计各自私有的衍生突变，再构成比值；选择效力相等时 R_X/Y = 1 [19]。第三，在样本量相同、参考基因组相同（或使用图参考）的条件下比较作物组和野生组，以限制参考偏倚 [106]。第四，拟合群体历史模型并在其下以加性和隐性突变模拟，看观察到的差异是否需要选择发生变化 [20]。脚本 [`scripts/ch10_genetic_load_figures.py`](../scripts/ch10_genetic_load_figures.py) 模拟瓶颈中的实现负荷和掩蔽负荷（图 10.2）。脚本 [`scripts/fig10_3_haldane_muller_dominance.py`](../scripts/fig10_3_haldane_muller_dominance.py) 和 [`scripts/fig10_4_inbreeding_masked_load.py`](../scripts/fig10_4_inbreeding_masked_load.py) 计算 Haldane–Muller 平衡，以及近交下实现负荷与掩蔽负荷的拆分（图 10.3 和图 10.4）。

### 10.7.4 什么结果会推翻这一理论

如果 Ne 更小、自交或克隆繁殖的驯化物种在各种注释方法下都一致地显示有害等位基因不多于、甚至少于野生近缘种，这一假说将被推翻。

## 10.8 近年新发现（2015–2026）

### 10.8.1 葡萄驯化中的结构变异负荷

在克隆繁殖的葡萄中，Zhou 等组装了高度杂合的霞多丽基因组，其中基于结构变异（SV）有七分之一的基因呈半合子状态，并将霞多丽与赤霞珠比较，以在栽培品种和异交野生祖先中识别 SV [23]。强纯化选择作用于 SV，倒位和易位尤甚，但它们仍以隐性杂合形式在克隆谱系中积累，并界定了野生与栽培葡萄之间的分化离群区，其中包括性别决定和浆果颜色位点，在这些位点上独立发生的大型复杂倒位驱动了趋同表型进化 [23]。

将 15 个仙粉黛酿酒葡萄克隆与 Zinfandel 03 比较表明，体细胞突变（somatic mutation）在单个克隆和部分克隆中积累，最常见于基因间区，在内含子中多于外显子，且在重复基因间区的 CpG、CHG 和 CHH 位点具有更高的转换比例，这可能源于甲基化和自发脱氨 [47]。局限于相对较少克隆中的外显子突变更常被推定为有害，这提示存在针对编码区变异的选择，或编码区的突变频率较低 [47]。

一个由九个北美野生葡萄分相基因组构建的无参考偏倚的超级泛基因组（super-pangenome）捕获了种内和种间的单倍型变异，包括性别决定等位基因和皮尔斯病抗性等位基因 [48]。无缺口组装的 PN40024（PN_T2T）相比 12X.v0 增加了 69 Mb 序列和 9018 个基因，注释了 67% 的重复序列、19 个着丝粒和 36 个端粒，且尽管经历了九代自交仍保留了九个杂合热点 [49]。在栽培苹果（*Malus domestica* cv. Gala）中，与 *M. sieversii* 和 *M. sylvestris* 的分相组装揭示了显著的单倍型变异、约 23% 的杂交血统，以及在 13 个果实发育阶段中约 19% 的等位基因特异性表达 [50]。

### 10.8.2 驯化：与自然选择相比的速度、现存变异和代价

早期综述将驯化（不到 1.2 万年前）描述为研究进化过程的良好模型，相关基因通过 QTL 定位、关联研究和重测序研究得以鉴定（2013 年 [43]），同时指出了围绕驯化速度、有意性和进化特征的争议（2014 年 [42]）。Purugganan 综合遗传学、基因组学和考古植物学，强调了四点认识：植物驯化通常是漫长的；无意识（自然）选择起着突出作用；种间杂交可能驱动多样化和分布区扩张；不同物种中的相似基因构成了平行或趋同表型进化的基础 [41]。

Allaby、Ware 和 Kistler 对驯化瓶颈假设提出了质疑，他们指出三种主要一年生作物的考古基因组并未显示早期多样性急剧下降 [44]，与此同时，作物的群体历史也在修订之中 [22]。Gaut、Díez 和 Morrell 指出，多年生作物预期会遵循不同于一年生作物的驯化过程，并产生不同的遗传结果，他们还讨论了瓶颈、渐渗和负荷 [45]。

在 302 份野生、地方品种和改良大豆材料（>11× 测序深度）中，Zhou 等发现了 230 个选择性扫荡和 162 个受选择的拷贝数变异，其中 96 个受选择区域与已报道的含油量 QTL 相关 [46]，但驯化大豆携带的有害突变少于野生大豆 [15]；高粱相对玉米也偏离了驯化代价预期 [65]。在七种家养动物和栽培植物物种中，有害变异升高似乎很常见，但并非普遍存在 [66]。Doebley、Gaut 和 Smith 综述了来自现存变异和新突变的作物驯化基因 [108]。Hufford 等发现玉米驯化期间的选择强于改良期间 [109]。这些文献讨论的是驯化遗传学；它们本身并不能判定某一作物的负荷来自现存有害变异还是新突变 [41, 108, 109]。

### 10.8.3 完整组装使重复序列和着丝粒中的负荷可被测量

T2T-CHM13 补全了人类基因组剩余的 8%，提供了除 Y 染色体外所有染色体的 30.55 亿碱基对序列，新增了近 2 亿个碱基对、1956 个基因预测（其中 99 个预测为蛋白质编码基因）、着丝粒卫星序列和片段重复（segmental duplication）[51]。该组装绘制了着丝粒和着丝粒周边重复序列图谱（6.2%，189.9 兆碱基），表明存在多兆碱基规模的重排和 X 染色体着丝粒变异 [52]，并将片段重复的比例从 5.4% 提高到 7.0%（218 Mbp），其中 91% 此前未解析的片段重复序列（68.3 Mbp）改善了 268 个人类基因组中的拷贝数表征 [54]。在 3202 份短读长和 17 份长读长人类样本中，T2T-CHM13 为每份样本新增了数十万个变异，并消除了数万个虚假变异识别，将 269 个医学相关基因中的假阳性最多降至原来的 1/12 [53]。

在植物中，超长读长解析了全部五个 *Arabidopsis* 着丝粒，表明同质化受到逆转座子破坏的拮抗，且抑制性甲基化排除了减数分裂交换 [55]。两个 *xian*/*indica* 水稻品种（珍汕 97、明恢 63）的无缺口组装揭示了局部 CentO 同质化以及超过 395 个着丝粒非 TE 基因（约 41% 处于活跃转录状态）[57]。玉米端粒到端粒（T2T）组装 Mo17（2,178.6 Mb，准确度 >99.99%）解析了全部十个着丝粒、长达 235 kb 的 TAG 阵列以及一个 26.8 Mb 的核仁组织区（2,974 个 45S rDNA 拷贝）[56]，补充了 26 个泛基因组组装 [58]；葡萄 PN_T2T 解析了 19 个着丝粒和 67% 的重复序列 [49]。由于有害变异富集在马铃薯着丝粒附近 [26]，并普遍存在于高粱和玉米的着丝粒周边区域 [65]，完整组装使这些区域变得可及 [49, 55, 56, 57]。这里引用的文献没有报告无缺口作物着丝粒和卫星重复内部的负荷普查。

## 10.9 常见错误

- 把预测有害等位基因的数目当作适合度指标 [20, 59]。
- 比较样本量、测序深度或与参考基因组距离不同的群体。
- 忽略显性度：杂合的隐性等位基因在近交使其暴露之前代价很小（图 10.4）。
- 把负荷等同于近交衰退；轻度有害的加性等位基因对负荷有贡献，但对近交衰退贡献很小（图 10.2 和图 10.4）。
- 把突变负荷、分离负荷、漂变负荷和替代负荷当作同一个数 [75, 2, 76]。
- 把 SIFT、PROVEAN、GERP、PolyPhen-2 或 CADD 标记的计数读成这些工具共用一个尺度 [100, 101, 102, 103, 104, 105]。

## 10.10 未解决的问题

### 10.10.1 预测的负荷中有多少会在田间降低产量或适合度？

基因组研究通常统计基于序列预测的有害等位基因，而不是直接测量适合度 [20, 59]，且预测取决于注释工具、显性度和未知的选择系数 [14, 20, 60]；条件性有害的变异在作物中甚至可能受青睐 [21]。现有证据只是部分的。在大麦和大豆中，已知改变表型的变异被预测为有害的比例高于全基因组平均 [14]。在 229 个生物质高粱品系中，推定有害变异解释了大约一半的遗传方差，并与生物量、株高、比叶面积和组织淀粉含量呈负相关，但在可遗传方差解释率上，仅为生物量额外增加了 7.6%，为株高平均增加了 3.1%，对其余两个性状则没有增加 [64]。在杂交马铃薯中，通过系统发育基因组学推断的有害突变改进了产量预测 [28]。在玉米中，有害等位基因的不完全显性贡献了性状变异和杂种优势 [111]，稀有等位基因负担与表达失调和适合度损失相关 [112]。将因果变异效应与连锁分离开来的田间试验可能有助于解决这一问题。

### 10.10.2 为什么同样转向自交，大豆驯化后的负担更低，而水稻更高 [11, 15]？

两种作物都转向了自交，但粳稻和籼稻携带的有害等位基因比普通野生稻多约 3–4%（模拟中主要源于自交 [11]），而在 781 份材料中，大豆地方品种比野生大豆少 7.1%，在改良品种中又进一步减少 1.4% [15]。在 *Eichhornia paniculata* 中，自交在清除隐性等位基因的同时降低了选择效率 [30]，而在自交玉米中则去除了杂合的推定有害 SNP [29]；群体历史效应取决于选择和显性度 [60]，清除和漂变会改变负荷 [62]，且高粱相对玉米也偏离了预期 [65]。自交理论同时预测选择效力降低和隐性等位基因更多暴露 [118, 119]。在 *Arabis alpina* 中，混合交配保持了有效的纯化选择，而高度自交群体在殖民瓶颈后积累了负荷 [123]。利用计算模拟和模型验证方法 [63] 比较瓶颈和选择性扫荡可能有助于解决这一反差。

### 10.10.3 葡萄和马铃薯等克隆作物的育种者应如何利用自交或基因组设计清除负荷，同时不丢失有用位点的杂合性 [25, 27]？

克隆繁殖将隐性有害 SNP 和结构变异保护在杂合子中 [9, 23]，从而在自交时引起严重的近交衰退，如二倍体马铃薯所示 [26]。没有分离时，部分隐性杂合子可以因漂变上升，而纯合子仍受选择抑制 [84]。在一个黑比诺系谱中，自交清除了杂交和克隆所掩盖的大部分有害和结构负担 [25]。在二倍体马铃薯中，追踪纯合度和有害突变的基因组设计培育出了可育的自交系和有活力的杂种 [27]，而系统发育基因组学发现则辅助了产量预测 [28]。然而，葡萄 PN40024 在经过九代自交后仍保留了九个杂合热点 [49]，而在向日葵自交系中降低编码区负荷的野生渐渗大多因连锁累赘而降低了产量和品质 [31]。单倍型解析组装以及将真正有利的杂合位点与相斥连锁的有害隐性等位基因区分开来的多代育种试验将确定实际限度。

### 10.10.4 驯化代价是否真实存在，还是部分源于参考偏倚？

预测有害等位基因的计数取决于参考偏倚、注释工具和显性度 [14, 21]。使用单倍体参考基因组时，参考等位基因片段更容易比对，这可能导致杂合位点被误判为纯合参考基因型 [70]；Ballouz、Dobin 和 Gillis 指出人类参考基因组接近于模式标本，并建议采用共识参考基因组 [71]。在史前人类古 DNA 中，参考偏倚普遍存在，与片段长度呈负相关，并可能使等位基因共享和杂合度产生偏差 [70]，而 T2T-CHM13 为每份样本消除了数万个虚假变异 [53]。图基因组把变异表示在参考中并改进读段比对 [106]。在葡萄中，野生葡萄超级泛基因组支持全属范围的比对 [48]。互换参考基因组和泛基因组图可以降低这种偏倚 [48, 71, 106]。这里引用的文献没有报告参考偏倚如何改变驯化代价估计的跨作物量化。

### 10.10.5 克隆繁殖如何改变遗传负荷的动态？

营养繁殖绕过了减数分裂分离和重组，同时改变了掩蔽负荷和体细胞突变的积累 [9, 12, 47]。已记录的结果在不同克隆作物之间存在差异。在 241 份木薯材料中，瓶颈和克隆繁殖使有害等位基因增加了 26%，并由于有限的重组阻碍了清除而固定了许多有害氨基酸变化，而育种则通过掩盖隐性等位基因维持了产量 [12]。Bredeson 等发现木薯中存在广泛的种间混合，并指出该作物携带相当大的遗传负荷 [116]。在葡萄中，克隆谱系保护着隐性 SNP [9] 和结构变异，尽管存在针对倒位和易位的强纯化选择 [23]，直到自交将它们清除 [25]。与此同时，15 个仙粉黛克隆积累了体细胞突变，最常见于基因间区，同时在少数克隆子集中存在推定有害的外显子变异 [47]；分相苹果（*Malus domestica* cv. Gala）基因组则揭示了显著的单倍型分化、约 23% 的杂交血统和约 19% 的等位基因特异性表达 [50]。Haag 和 Roze 关于无性二倍体突变负荷可以高于有性二倍体的结果，是这些作物观察的理论对应 [84]。比较克隆谱系与有性近缘种的纵向分相基因组将阐明这些动态。

### 10.10.6 能否通过育种清除负荷，对产量有何代价？

清除隐性有害等位基因需要将它们暴露在纯合子中，但近交和漂变可能同时固定轻度有害等位基因或丢失有益变异 [5, 8, 62]。图 10.4 说明这两类等位基因为何表现不同：在 F 从 0 跳到 1 之后，一代选择几乎清除全部隐性致死等位基因，而几乎不清除轻度加性等位基因。作物研究表明，其中既有收益也有权衡。在玉米中，六代自交优先去除了杂合的推定有害 SNP，在高重组区更快 [29]，而在葡萄中则清除了大部分有害和结构负担 [25]。二倍体马铃薯中的基因组设计培育出了可育自交系和有活力的杂种 [27, 28]，高粱与玉米的比较为筛选用于编辑和育种的优先有害变异提供了框架 [65]，而关于高粱有害变异的认识也可能有助于育种 [64]。相反，在向日葵自交系中降低编码区负荷的野生渐渗大多因连锁累赘而降低了产量和品质 [31]；同时，保护遗传学综述报道，群体历史对有害突变的影响取决于选择强度和显性度 [60]，且清除和漂变共同塑造了它们的分布 [62]。García-Dorado、Caballero 等、Byers 和 Waller，以及 Crnokrak 和 Barrett，都把清除视为可能但不可靠，尤其是对轻度有害等位基因 [77, 78, 120, 121]。同时追踪清除的负荷与多环境产量的对照育种和编辑试验将量化这一代价。

## 图

![图 10.1](../figures/ch10/published/kim2021_fig4.png)

**图 10.1.** 野生和驯化大豆的突变负担。(a) 野大豆（Glycine soja，n = 345）、地方品种（n = 332）和改良品种（n = 86）每份材料的有害非同义等位基因数。(b) 驯化选择性扫荡区中的同一指标。(c) 各组在选择性扫荡区和对照区中每 100 kb 编码序列的有害等位基因数。(d) PSMC 推断的驯化（蓝色）和野生（红色）基因组对的有效群体大小随时间的变化。每个图显示中位数和四分位距，须线为四分位距的 1.5 倍。原样转载自 Kim M-S, Lozano R, Kim JH, Bae DN, Kim S-T, Park J-H, Choi MS, Kim J, Ok H-C, Park S-K, Gore MA, Moon J-K, Jeong S-C (2021) The patterns of deleterious mutations during the domestication of soybean. *Nature Communications* 12:97, Figure 4. https://doi.org/10.1038/s41467-020-20337-3。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 10.2](../figures/ch10/fig10_2_load_bottleneck.png)

**图 10.2.** 5,000 个轻度有害加性位点（s = 0.002，h = 0.5）和 5,000 个强有害近隐性位点（s = 0.5，h = 0.02）的 Wright–Fisher 模拟，每位点突变率 10⁻⁵，经历从 N = 5,000 降到 N = 100、持续 2,000 代的瓶颈（灰色）。(a) 实现负荷，即各位点 2pq·hs + q²s 之和。(b) 隐性类的掩蔽负荷 s·pq(1 − 2h)，近交会使其暴露。(c) 模拟显示了什么、遗漏了什么。位点之间不连锁；数值仅作示意。由 [`scripts/ch10_genetic_load_figures.py`](../scripts/ch10_genetic_load_figures.py) 生成。

![图 10.3](../figures/ch10/fig10_3_haldane_muller_dominance.png)

**图 10.3.** 确定性突变–选择平衡，u = 1e-5 每个基因拷贝。负荷报告为 L/u。(a) 平衡负荷 L/u 对显性度 h，s = 0.001、0.01、0.1 和 1。在 h = 0 时，对 s = 0.001、0.01、0.1 和 1，L/u = 1.0000。在 h = 0.50 时，四个 s 值的 L/u = 2.0000。在 s = 0.01 且 h = 0.02 时，L/u = 1.4699。在 s = 1 且 h = 0.02 时，L/u = 1.9771。(b) 平衡频率 q-hat 对 h，s 值相同。在 s = 0.01 且 h = 0.02 时，q-hat = 0.0235。在 h = 0 且 s = 0.01 时，q-hat = 0.0316，与 sqrt(u/s) 相符。由 [`scripts/fig10_3_haldane_muller_dominance.py`](../scripts/fig10_3_haldane_muller_dominance.py) 生成。

![图 10.4](../figures/ch10/fig10_4_inbreeding_masked_load.png)

**图 10.4.** 与图 10.3 相同的平衡，5,000 个位点的负荷。掩蔽负荷 = L(F=1) − L(F=0)。(a) 实现负荷对近交系数 F。轻度加性类，s = 0.002，h = 0.5：在 F = 0、0.25、0.5 和 1 时实现负荷 = 0.0999。强有害近隐性类，s = 0.5，h = 0.02：在 F = 0 时实现负荷 = 0.0968；在 F = 0.25 时为 0.6639；在 F = 0.50 时为 1.2310；在 F = 1 时为 2.3653。(b) F = 0 时的掩蔽负荷对显性度 h。对 s = 0.5 的掩蔽负荷：h = 0 时为 11.1057；h = 0.02 时为 2.2685；h = 0.10 时为 0.3793；h = 0.50 时为 0.0000。大于 1 的合计，包括 2.3653 和 11.1057，处于对数适合度或致死当量尺度，平均适合度约为 e^(−L)。(c) F 从 0 跳到 1 之后的一代清除：清除的等位基因比例，对隐性致死（s = 1，h = 0）为 1.0000，对轻度加性等位基因（s = 0.002，h = 0.5）为 0.0020。由 [`scripts/fig10_4_inbreeding_masked_load.py`](../scripts/fig10_4_inbreeding_masked_load.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 10.7](../figures/external/setaria2023_fig4_domestication_selection_scans.png)

**图 10.7.** 谷子驯化的基因组选择信号，包括 XP-CLR 等选择扫描结果。 原样转载自 He Q, Tang S, Zhi H 等 (2023) A graph-based genome and pan-genome variation of the model plant Setaria. *Nature Genetics* 55:1232–1242, Fig. 4. https://doi.org/10.1038/s41588-023-01423-w。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 10.8](../figures/external/long2024_fig2_grapevine_domestication_pav.jpg)

**图 10.8.** 葡萄泛基因组中与驯化相关的基因获得与丢失。 原样转载自 Long Q, Cao S, Huang G 等 (2024) Population comparative genomics discovers gene gain and loss during grapevine domestication. *Plant Physiology* 195:1401–1413, Fig. 2. https://doi.org/10.1093/plphys/kiae039。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 10.9](../figures/external/P_zea_mays_seneca_red_stalker.jpg)

**图 10.9.** 玉米（*Zea mays*）品种 Seneca Red Stalker 的果穗，籽粒颜色多样。玉米是研究驯化的经典作物。 摄影：Amada44。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Seneca_Red_Stalker_Maize.jpg。许可：CC BY 3.0（https://creativecommons.org/licenses/by/3.0/）。

## 参考文献

1. Haldane JBS (1937) The Effect of Variation of Fitness. *The American Naturalist* 71:337-349. https://doi.org/10.1086/280722
2. Haldane JBS (1957) The cost of natural selection. *Journal of Genetics* 55:511-524. https://doi.org/10.1007/BF02984069
3. Agrawal AF, Whitlock MC (2012) Mutation Load: The Fitness of Individuals in Populations Where Deleterious Alleles Are Abundant. *Annual Review of Ecology, Evolution, and Systematics* 43:115-135. https://doi.org/10.1146/annurev-ecolsys-110411-160257
4. Charlesworth B, Charlesworth D (1999) The genetic basis of inbreeding depression. *Genetical Research* 74:329-340. https://doi.org/10.1017/s0016672399004152
5. Hedrick PW, Garcia-Dorado A (2016) Understanding Inbreeding Depression, Purging, and Genetic Rescue. *Trends in Ecology & Evolution* 31:940-952. https://doi.org/10.1016/j.tree.2016.09.005
6. Lu J, Tang T, Tang H, et al. (2006) The accumulation of deleterious mutations in rice genomes: a hypothesis on the cost of domestication. *Trends in Genetics* 22:126-131. https://doi.org/10.1016/j.tig.2006.01.004
7. Moyers BT, Morrell PL, McKay JK (2018) Genetic Costs of Domestication and Improvement. *Journal of Heredity* 109:103-116. https://doi.org/10.1093/jhered/esx069
8. Grossen C, Guillaume F, Keller LF, et al. (2020) Purging of highly deleterious mutations through severe bottlenecks in Alpine ibex. *Nature Communications* 11:1001. https://doi.org/10.1038/s41467-020-14803-1
9. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape ( Vitis vinifera ssp. vinifera ) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
10. Wang L, Beissinger TM, Lorant A, et al. (2017) The interplay of demography and selection during maize domestication and expansion. *Genome Biology* 18:215. https://doi.org/10.1186/s13059-017-1346-4
11. Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution*:msw296. https://doi.org/10.1093/molbev/msw296
12. Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845
13. Renaut S, Rieseberg LH (2015) The Accumulation of Deleterious Mutations as a Consequence of Domestication and Improvement in Sunflowers and Other Compositae Crops. *Molecular Biology and Evolution* 32:2273-2283. https://doi.org/10.1093/molbev/msv106
14. Kono TJY, Fu F, Mohammadi M, et al. (2016) The Role of Deleterious Substitutions in Crop Genomes. *Molecular Biology and Evolution* 33:2307-2317. https://doi.org/10.1093/molbev/msw102
15. Kim MS, Lozano R, Kim JH, et al. (2021) The patterns of deleterious mutations during the domestication of soybean. *Nature Communications* 12:97. https://doi.org/10.1038/s41467-020-20337-3
16. Bosse M, Megens H, Derks MFL, et al. (2019) Deleterious alleles in the context of domestication, inbreeding, and selection. *Evolutionary Applications* 12:6-17. https://doi.org/10.1111/eva.12691
17. Lohmueller KE, Indap AR, Schmidt S, et al. (2008) Proportionally more deleterious genetic variation in European than in African populations. *Nature* 451:994-997. https://doi.org/10.1038/nature06611
18. Simons YB, Turchin MC, Pritchard JK, et al. (2014) The deleterious mutation load is insensitive to recent population history. *Nature Genetics* 46:220-224. https://doi.org/10.1038/ng.2896
19. Do R, Balick D, Li H, et al. (2015) No evidence that selection has been less effective at removing deleterious mutations in Europeans than in Africans. *Nature Genetics* 47:126-131. https://doi.org/10.1038/ng.3186
20. Henn BM, Botigué LR, Bustamante CD, et al. (2015) Estimating the mutation load in human genomes. *Nature Reviews Genetics* 16:333-343. https://doi.org/10.1038/nrg3931
21. Dwivedi SL, Heslop-Harrison P, Spillane C, et al. (2023) Evolutionary dynamics and adaptive benefits of deleterious mutations in crop gene pools. *Trends in Plant Science* 28:685-697. https://doi.org/10.1016/j.tplants.2023.01.006
22. Gaut BS, Seymour DK, Liu Q, et al. (2018) Demography and its effects on genomic variation in crop domestication. *Nature Plants* 4:512-520. https://doi.org/10.1038/s41477-018-0210-1
23. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
24. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
25. Xiao H, Wang Y, Liu W, et al. (2025) Impacts of reproductive systems on grapevine genome and breeding. *Nature Communications* 16:2031. https://doi.org/10.1038/s41467-025-56817-7
26. Zhang C, Wang P, Tang D, et al. (2019) The genetic basis of inbreeding depression in potato. *Nature Genetics* 51:374-378. https://doi.org/10.1038/s41588-018-0319-1
27. Zhang C, Yang Z, Tang D, et al. (2021) Genome design of hybrid potato. *Cell* 184:3873-3883.e12. https://doi.org/10.1016/j.cell.2021.06.006
28. Wu Y, Li D, Hu Y, et al. (2023) Phylogenomic discovery of deleterious mutations facilitates hybrid potato breeding. *Cell* 186:2313-2328.e15. https://doi.org/10.1016/j.cell.2023.04.008
29. Roessler K, Muyle A, Diez CM, et al. (2019) The genome-wide dynamics of purging during selfing in maize. *Nature Plants* 5:980-990. https://doi.org/10.1038/s41477-019-0508-7
30. Arunkumar R, Ness RW, Wright SI, et al. (2015) The Evolution of Selfing Is Accompanied by Reduced Efficacy of Selection and Purging of Deleterious Mutations. *Genetics* 199:817-829. https://doi.org/10.1534/genetics.114.172809
31. Huang K, Jahani M, Gouzy J, et al. (2023) The genomics of linkage drag in inbred lines of sunflower. *Proceedings of the National Academy of Sciences* 120:e2205783119. https://doi.org/10.1073/pnas.2205783119
32. Vavilov NI (1932) The process of evolution in cultivated plants. *Proceedings of the Sixth International Congress of Genetics* 1:331-342. http://www.esp.org/books/6th-congress/facsimile/contents/6th-cong-p331-vavilov.pdf
33. Hammer K (1984) Das Domestikationssyndrom. *Die Kulturpflanze* 32:11-34. https://doi.org/10.1007/BF02098682
34. Harlan JR (1971) Agricultural origins: centers and noncenters. *Science* 174:468-474. https://doi.org/10.1126/science.174.4008.468
35. Fuller DQ, Denham T, Arroyo-Kalin M, et al. (2014) Convergent evolution and parallelism in plant domestication revealed by an expanding archaeological record. *Proceedings of the National Academy of Sciences* 111:6147-6152. https://doi.org/10.1073/pnas.1308937110
36. Fuller DQ (2007) Contrasting patterns in crop domestication and domestication rates: recent archaeobotanical insights from the Old World. *Annals of Botany* 100:903-924. https://doi.org/10.1093/aob/mcm048
37. Allaby RG, Fuller DQ, Brown TA (2008) The genetic expectations of a protracted model for the origins of domesticated crops. *Proceedings of the National Academy of Sciences* 105:13982-13986. https://doi.org/10.1073/pnas.0803780105
38. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
39. Meyer RS, DuVal AE, Jensen HR (2012) Patterns and processes in crop domestication: an historical review and quantitative analysis of 203 global food crops. *New Phytologist* 196:29-48. https://doi.org/10.1111/j.1469-8137.2012.04253.x
40. Miller AJ, Gross BL (2011) From forest to field: perennial fruit crop domestication. *American Journal of Botany* 98:1389-1414. https://doi.org/10.3732/ajb.1000522
[41] Purugganan MD (2019) Evolutionary Insights into the Nature of Plant Domestication. *Current Biology* 29:R705-R714. https://doi.org/10.1016/j.cub.2019.05.053
[42] Larson G, Piperno DR, Allaby RG, et al. (2014) Current perspectives and the future of domestication studies. *Proceedings of the National Academy of Sciences* 111:6139-6146. https://doi.org/10.1073/pnas.1323964111
[43] Meyer RS, Purugganan MD (2013) Evolution of crop species: genetics of domestication and diversification. *Nature Reviews Genetics* 14:840-852. https://doi.org/10.1038/nrg3605
[44] Allaby RG, Ware RL, Kistler L (2018) A re‐evaluation of the domestication bottleneck from archaeogenomic evidence. *Evolutionary Applications* 12:29-37. https://doi.org/10.1111/eva.12680
[45] Gaut BS, Díez CM, Morrell PL (2015) Genomics and the Contrasting Dynamics of Annual and Perennial Domestication. *Trends in Genetics* 31:709-719. https://doi.org/10.1016/j.tig.2015.10.002
[46] Zhou Z, Jiang Y, Wang Z, et al. (2015) Resequencing 302 wild and cultivated accessions identifies genes related to domestication and improvement in soybean. *Nature Biotechnology* 33:408-414. https://doi.org/10.1038/nbt.3096
[47] Vondras AM, Minio A, Blanco-Ulate B, et al. (2019) The genomic diversification of grapevine clones. *BMC Genomics* 20. https://doi.org/10.1186/s12864-019-6211-2
[48] Cochetel N, Minio A, Guarracino A, et al. (2023) A super-pangenome of the North American wild grape species. *Genome Biology* 24. https://doi.org/10.1186/s13059-023-03133-2
[49] Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10. https://doi.org/10.1093/hr/uhad061
[50] Sun X, Jiao C, Schwaninger H, et al. (2020) Phased diploid genome assemblies and pan-genomes provide insights into the genetic history of apple domestication. *Nature Genetics* 52:1423-1432. https://doi.org/10.1038/s41588-020-00723-9
[51] Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
[52] Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376. https://doi.org/10.1126/science.abl4178
[53] Aganezov S, Yan SM, Soto DC, et al. (2022) A complete reference genome improves analysis of human genetic variation. *Science* 376. https://doi.org/10.1126/science.abl3533
[54] Vollger MR, Guitart X, Dishuck PC, et al. (2022) Segmental duplications and their variation in a complete human genome. *Science* 376. https://doi.org/10.1126/science.abj6965
[55] Naish M, Alonge M, Wlodzimierz P, et al. (2021) The genetic and epigenetic landscape of the Arabidopsis centromeres. *Science* 374. https://doi.org/10.1126/science.abi7489
[56] Chen J, Wang Z, Tan K, et al. (2023) A complete telomere-to-telomere assembly of the maize genome. *Nature Genetics* 55:1221-1231. https://doi.org/10.1038/s41588-023-01419-6
[57] Song JM, Xie WZ, Wang S, et al. (2021) Two gap-free reference genomes and a global view of the centromere architecture in rice. *Molecular Plant* 14:1757-1767. https://doi.org/10.1016/j.molp.2021.06.018
[58] Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
[59] Bertorelle G, Raffini F, Bosse M, et al. (2022) Genetic load: genomic estimates and applications in non-model animals. *Nature Reviews Genetics* 23:492-503. https://doi.org/10.1038/s41576-022-00448-x
[60] Robinson J, Kyriazis CC, Yuan SC, et al. (2023) Deleterious Variation in Natural Populations and Implications for Conservation Genetics. *Annual Review of Animal Biosciences* 11:93-114. https://doi.org/10.1146/annurev-animal-080522-093311
[61] Kyriazis CC, Wayne RK, Lohmueller KE (2021) Strongly deleterious mutations are a primary determinant of extinction risk due to inbreeding depression. *Evolution Letters* 5:33-47. https://doi.org/10.1002/evl3.209
[62] Dussex N, Morales HE, Grossen C, et al. (2023) Purging and accumulation of genetic load in conservation. *Trends in Ecology & Evolution* 38:961-969. https://doi.org/10.1016/j.tree.2023.05.008
[63] Kyriazis CC, Robinson JA, Lohmueller KE (2023) Using Computational Simulations to Model Deleterious Variation and Genetic Load in Natural Populations. *The American Naturalist* 202:737-752. https://doi.org/10.1086/726736
[64] Valluru R, Gazave EE, Fernandes SB, et al. (2019) Deleterious Mutation Burden and Its Association with Complex Traits in Sorghum (Sorghum bicolor). *Genetics* 211:1075-1087. https://doi.org/10.1534/genetics.118.301742
[65] Lozano R, Gazave E, dos Santos JPR, et al. (2021) Comparative evolutionary genetics of deleterious load in sorghum and maize. *Nature Plants* 7:17-24. https://doi.org/10.1038/s41477-020-00834-5
[66] Makino T, Rubin CJ, Carneiro M, et al. (2018) Elevated Proportions of Deleterious Genetic Variation in Domestic Animals and Plants. *Genome Biology and Evolution* 10:276-290. https://doi.org/10.1093/gbe/evy004
[67] Marsden CD, Ortega-Del Vecchyo D, O’Brien DP, et al. (2015) Bottlenecks and selective sweeps during domestication have increased deleterious genetic variation in dogs. *Proceedings of the National Academy of Sciences* 113:152-157. https://doi.org/10.1073/pnas.1512501113
[68] Schubert M, Jónsson H, Chang D, et al. (2014) Prehistoric genomes reveal the genetic foundation and cost of horse domestication. *Proceedings of the National Academy of Sciences* 111. https://doi.org/10.1073/pnas.1416991111
[69] Mezmouk S, Ross-Ibarra J (2014) The Pattern and Distribution of Deleterious Mutations in Maize. *G3 Genes|Genomes|Genetics* 4:163-171. https://doi.org/10.1534/g3.113.008870
[70] Günther T, Nettelblad C (2019) The presence and impact of reference bias on population genomic studies of prehistoric human populations. *PLOS Genetics* 15:e1008302. https://doi.org/10.1371/journal.pgen.1008302
[71] Ballouz S, Dobin A, Gillis JA (2019) Is it time to change the reference genome? *Genome Biology* 20. https://doi.org/10.1186/s13059-019-1774-4
72. Morton NE, Crow JF, Muller HJ (1956) AN ESTIMATE OF THE MUTATIONAL DAMAGE IN MAN FROM DATA ON CONSANGUINEOUS MARRIAGES. *Proceedings of the National Academy of Sciences* 42:855-863. https://doi.org/10.1073/pnas.42.11.855
73. Kimura M, Maruyama T, Crow JF (1963) THE MUTATION LOAD IN SMALL POPULATIONS. *Genetics* 48:1303-1312. https://doi.org/10.1093/genetics/48.10.1303
74. Kimura M (1960) Optimum mutation rate and degree of dominance as determined by the principle of minimum genetic load. *Journal of Genetics* 57:21-34. https://doi.org/10.1007/BF02985336
75. Crow JF (1970) Genetic Loads and the Cost of Natural Selection. *Mathematical Topics in Population Genetics*:128-177. https://doi.org/10.1007/978-3-642-46244-3_5
76. Whitlock MC (2000) FIXATION OF NEW ALLELES AND THE EXTINCTION OF SMALL POPULATIONS: DRIFT LOAD, BENEFICIAL ALLELES, AND SEXUAL SELECTION. *Evolution* 54:1855-1861. https://doi.org/10.1111/j.0014-3820.2000.tb01232.x
77. García-Dorado A (2012) Understanding and Predicting the Fitness Decline of Shrunk Populations: Inbreeding, Purging, Mutation, and Standard Selection. *Genetics* 190:1461-1476. https://doi.org/10.1534/genetics.111.135541
78. Caballero A, Bravo I, Wang J (2017) Inbreeding load and purging: implications for the short-term survival and the conservation management of small populations. *Heredity* 118:177-185. https://doi.org/10.1038/hdy.2016.80
79. Charlesworth D, Willis JH (2009) The genetics of inbreeding depression. *Nature Reviews Genetics* 10:783-796. https://doi.org/10.1038/nrg2664
80. Charlesworth D, Charlesworth B (1987) INBREEDING DEPRESSION AND ITS EVOLUTIONARY CONSEQUENCES. *Annual Review of Ecology and Systematics* 18:237-268. https://doi.org/10.1146/annurev.es.18.110187.001321
81. Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
82. Balick DJ, Do R, Cassa CA, Reich D, Sunyaev SR (2015) Dominance of Deleterious Alleles Controls the Response to a Population Bottleneck. *PLOS Genetics* 11:e1005436. https://doi.org/10.1371/journal.pgen.1005436
83. Kirkpatrick M, Jarne P (2000) The Effects of a Bottleneck on Inbreeding Depression and the Genetic Load. *The American Naturalist* 155:154-167. https://doi.org/10.1086/303312
84. Haag CR, Roze D (2007) Genetic Load in Sexual and Asexual Diploids: Segregation, Dominance and Genetic Drift. *Genetics* 176:1663-1678. https://doi.org/10.1534/genetics.107.073080
85. Kondrashov AS (1995) Contamination of the genome by very slightly deleterious mutations: why have we not died 100 times over?. *Journal of Theoretical Biology* 175:583-594. https://doi.org/10.1006/jtbi.1995.0167
86. Kondrashov AS (1988) Deleterious mutations and the evolution of sexual reproduction. *Nature* 336:435-440. https://doi.org/10.1038/336435a0
87. Kimura M, Maruyama T (1966) THE MUTATIONAL LOAD WITH EPISTATIC GENE INTERACTIONS IN FITNESS. *Genetics* 54:1337-1351. https://doi.org/10.1093/genetics/54.6.1337
88. Bataillon T, Kirkpatrick M (2000) Inbreeding depression due to mildly deleterious mutations in finite populations: size does matter. *Genetical Research* 75:75-81. https://doi.org/10.1017/s0016672399004048
89. Lynch M, Conery J, Burger R (1995) Mutation Accumulation and the Extinction of Small Populations. *The American Naturalist* 146:489-518. https://doi.org/10.1086/285812
90. Wallace B (1987) Fifty years of genetic load. *Journal of Heredity* 78:134-142. https://doi.org/10.1093/oxfordjournals.jhered.a110345
91. Muller HJ (1964) The relation of recombination to mutational advance. *Mutation Research* 1:2-9. https://doi.org/10.1016/0027-5107(64)90047-8
92. Otto SP (2009) The Evolutionary Enigma of Sex. *The American Naturalist* 174:S1-S14. https://doi.org/10.1086/599084
93. Peischl S, Dupanloup I, Kirkpatrick M, Excoffier L (2013) On the accumulation of deleterious mutations during range expansions. *Molecular Ecology* 22:5972-5982. https://doi.org/10.1111/mec.12524
94. Peischl S, Excoffier L (2015) Expansion load: recessive mutations and the role of standing genetic variation. *Molecular Ecology* 24:2084-2094. https://doi.org/10.1111/mec.13154
95. Simons YB, Sella G (2016) The impact of recent population history on the deleterious mutation load in humans and close evolutionary relatives. *Current Opinion in Genetics & Development* 41:150-158. https://doi.org/10.1016/j.gde.2016.09.006
96. Lohmueller KE (2014) The distribution of deleterious genetic variation in human populations. *Current Opinion in Genetics & Development* 29:139-146. https://doi.org/10.1016/j.gde.2014.09.005
97. Gravel S (2016) When Is Selection Effective?. *Genetics* 203:451-462. https://doi.org/10.1534/genetics.115.184630
98. Szpiech ZA, Xu J, Pemberton TJ, et al. (2013) Long Runs of Homozygosity Are Enriched for Deleterious Variation. *The American Journal of Human Genetics* 93:90-102. https://doi.org/10.1016/j.ajhg.2013.05.003
99. Huber CD, Durvasula A, Hancock AM, Lohmueller KE (2018) Gene expression drives the evolution of dominance. *Nature Communications* 9:2750. https://doi.org/10.1038/s41467-018-05281-7
100. Ng PC, Henikoff S (2003) SIFT: predicting amino acid changes that affect protein function. *Nucleic Acids Research* 31:3812-3814. https://doi.org/10.1093/nar/gkg509
101. Choi Y, Sims GE, Murphy S, Miller JR, Chan AP (2012) Predicting the Functional Effect of Amino Acid Substitutions and Indels. *PLoS ONE* 7:e46688. https://doi.org/10.1371/journal.pone.0046688
102. Cooper GM, Stone EA, Asimenos G, Green ED, Batzoglou S, Sidow A (2005) Distribution and intensity of constraint in mammalian genomic sequence. *Genome Research* 15:901-913. https://doi.org/10.1101/gr.3577405
103. Davydov EV, Goode DL, Sirota M, Cooper GM, Sidow A, Batzoglou S (2010) Identifying a High Fraction of the Human Genome to be under Selective Constraint Using GERP++. *PLoS Computational Biology* 6:e1001025. https://doi.org/10.1371/journal.pcbi.1001025
104. Kircher M, Witten DM, Jain P, O'Roak BJ, Cooper GM, Shendure J (2014) A general framework for estimating the relative pathogenicity of human genetic variants. *Nature Genetics* 46:310-315. https://doi.org/10.1038/ng.2892
105. Adzhubei IA, Schmidt S, Peshkin L, et al. (2010) A method and server for predicting damaging missense mutations. *Nature Methods* 7:248-249. https://doi.org/10.1038/nmeth0410-248
106. Garrison E, Sirén J, Novak AM, et al. (2018) Variation graph toolkit improves read mapping by representing genetic variation in the reference. *Nature Biotechnology* 36:875-879. https://doi.org/10.1038/nbt.4227
107. Keightley PD, Eyre-Walker A (2007) Joint Inference of the Distribution of Fitness Effects of Deleterious Mutations and Population Demography Based on Nucleotide Polymorphism Frequencies. *Genetics* 177:2251-2261. https://doi.org/10.1534/genetics.107.080663
108. Doebley JF, Gaut BS, Smith BD (2006) The Molecular Genetics of Crop Domestication. *Cell* 127:1309-1321. https://doi.org/10.1016/j.cell.2006.12.006
109. Hufford MB, Xu X, van Heerwaarden J, et al. (2012) Comparative population genomics of maize domestication and improvement. *Nature Genetics* 44:808-811. https://doi.org/10.1038/ng.2309
110. Rodgers-Melnick E, Bradbury PJ, Elshire RJ, et al. (2015) Recombination in diverse maize is stable, predictable, and associated with genetic load. *Proceedings of the National Academy of Sciences* 112:3823-3828. https://doi.org/10.1073/pnas.1413864112
111. Yang J, Mezmouk S, Baumgarten A, et al. (2017) Incomplete dominance of deleterious alleles contributes substantially to trait variation and heterosis in maize. *PLOS Genetics* 13:e1007019. https://doi.org/10.1371/journal.pgen.1007019
112. Kremling KAG, Chen SY, Su MH, et al. (2018) Dysregulation of expression correlates with rare-allele burden and fitness loss in maize. *Nature* 555:520-523. https://doi.org/10.1038/nature25966
113. Cruz F, Vila C, Webster MT (2008) The Legacy of Domestication: Accumulation of Deleterious Mutations in the Dog Genome. *Molecular Biology and Evolution* 25:2331-2336. https://doi.org/10.1093/molbev/msn177
114. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
115. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
116. Bredeson JV, Lyons JB, Prochnik SE, et al. (2016) Sequencing wild and cultivated cassava and related species reveals extensive interspecific hybridization and genetic diversity. *Nature Biotechnology* 34:562-570. https://doi.org/10.1038/nbt.3535
117. Hardigan MA, Laimbeer FPE, Newton L, et al. (2017) Genome diversity of tuber-bearing Solanum uncovers complex evolutionary history and targets of domestication in the cultivated potato. *Proceedings of the National Academy of Sciences* 114. https://doi.org/10.1073/pnas.1714380114
118. Wright SI, Kalisz S, Slotte T (2013) Evolutionary consequences of self-fertilization in plants. *Proceedings of the Royal Society B: Biological Sciences* 280:20130133. https://doi.org/10.1098/rspb.2013.0133
119. Brandvain Y, Wright SI (2016) The Limits of Natural Selection in a Nonequilibrium World. *Trends in Genetics* 32:201-210. https://doi.org/10.1016/j.tig.2016.01.004
120. Byers DL, Waller DM (1999) Do Plant Populations Purge Their Genetic Load? Effects of Population Size and Mating History on Inbreeding Depression. *Annual Review of Ecology and Systematics* 30:479-513. https://doi.org/10.1146/annurev.ecolsys.30.1.479
121. Crnokrak P, Barrett SCH (2002) PERSPECTIVE: PURGING THE GENETIC LOAD: A REVIEW OF THE EXPERIMENTAL EVIDENCE. *Evolution* 56:2347-2358. https://doi.org/10.1111/j.0014-3820.2002.tb00160.x
122. Husband BC, Schemske DW (1996) EVOLUTION OF THE MAGNITUDE AND TIMING OF INBREEDING DEPRESSION IN PLANTS. *Evolution* 50:54-70. https://doi.org/10.1111/j.1558-5646.1996.tb04472.x
123. Laenen B, Tedder A, Nowak MD, et al. (2018) Demography and mating system shape the genome-wide impact of purifying selection in Arabis alpina. *Proceedings of the National Academy of Sciences* 115:816-821. https://doi.org/10.1073/pnas.1707492115
124. Robinson JA, Brown C, Kim BY, Lohmueller KE, Wayne RK (2018) Purging of Strongly Deleterious Mutations Explains Long-Term Persistence and Absence of Inbreeding Depression in Island Foxes. *Current Biology* 28:3487-3494.e4. https://doi.org/10.1016/j.cub.2018.08.066
125. Cubry P, Tranchant-Dubreuil C, Thuillet AC, et al. (2018) The Rise and Fall of African Rice Cultivation Revealed by Analysis of 246 New Genomes. *Current Biology* 28:2274-2282.e6. https://doi.org/10.1016/j.cub.2018.05.066
