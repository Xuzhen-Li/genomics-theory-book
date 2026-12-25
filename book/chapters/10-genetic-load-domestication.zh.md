# 第 10 章 遗传负荷与驯化代价

**地位：部分验证。** 反复出现的有害突变会拉低群体平均适合度，由此产生的突变负荷主要取决于突变率，这在理论上已成定论。近交衰退现象也证明，群体中潜藏着大量隐性有害等位基因。驯化代价假说的情况则复杂得多。该假说预期作物与家畜会积累更多或更高频的有害变异，这一模式在水稻、木薯、向日葵、玉米和葡萄中获证，在大豆及部分动物品种中却并不成立。此外，常用基因组指标统计的只是预测有害等位基因，并未直接测定适合度。

本仓库相关条目：[mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md)、[mutation-selection-balance](../../theories/mutation-selection-balance/THEORY.md)、[haldane-cost-of-selection](../../theories/haldane-cost-of-selection/THEORY.md)、[inbreeding-depression](../../theories/inbreeding-depression/THEORY.md)、[kondrashov-1995-dangerous-range-vsd](../../theories/kondrashov-1995-dangerous-range-vsd/THEORY.md)、[vavilov-centers-of-origin](../../theories/vavilov-centers-of-origin/THEORY.md)。

## 10.1 内容与历史

### 10.1.1 理论的陈述

Haldane 指出，在达到平衡的物种中，选择清除有害基因的速率与突变产生它们的速率相等，因此适合度损失大致等于所有位点突变率之和，几乎不受单个突变危害程度的影响。他估算这一损失约为 5%，视作物种为保留继续进化能力而付出的代价 [1]。Agrawal 和 Whitlock 将突变负荷界定为分离中的有害等位基因（大多效应微弱）引发的个体适合度下降，并说明近交、协同上位、群体结构以及严酷环境都能让单次选择性死亡清除更多突变，从而压低负荷 [3]。有害突变普遍存在于基因组中，会削弱繁殖适合度，其受群体历史塑造的方式取决于选择强度与显性度 [60]。负荷本身还可以进一步拆分。Bertorelle 等在动物基因组学综述中指出，把遗传负荷拆分为实现负荷（又称表达负荷）和掩蔽负荷（masked load，又称近交负荷），有助于厘清有害突变的群体遗传动态 [59]。在栽培物种中，Moyers、Morrell 和 McKay 将驯化代价假说表述为驯化物种中有害变异的数目、频率或比例上升 [7]，这一预期源于驯化瓶颈与人工选择 [66]。

这一估算的理论基石是 Haldane–Muller 原理。考虑一个二倍体位点，每个基因拷贝的突变率为 u，三种基因型的适合度分别为 1、1 − h s 和 1 − s。不完全隐性突变的平衡频率接近 q̂ ≈ u / (h s)，平衡突变负荷主要由 u 决定，几乎与 s 无关 [1, 3]。完全隐性突变的平衡频率位于 q̂ ≈ √(u / s) 附近，频率仍随 s 改变，负荷却依然接近 u。图 10.3 在每基因拷贝 u = 1×10⁻⁵ 条件下以 L/u 呈现了这一平衡：h = 0 时，s 取 0.001、0.01、0.1 和 1 对应的 L/u 均为 1.0000；h = 0.50 时，四个 s 值的 L/u 均为 2.0000。可见这一原理限定的是负荷。等位基因频率仍取决于 s。

遗传负荷不止一种。Crow 区分了突变负荷、分离负荷、漂变负荷与替代负荷，其中替代负荷即 Haldane 所说的选择代价 [75, 2]。Morton、Crow 和 Muller 利用近亲婚姻数据估算人类群体携带的突变损伤，开辟了借近交将掩蔽负荷转化为实现负荷来测量的早期路径 [72]。Wallace 随后回顾了遗传负荷理论与测量五十年的进展 [90]。在小群体研究中，Whitlock 把漂变负荷定义为有害等位基因漂变至高频乃至固定所造成的适合度代价 [76]；Kimura、Maruyama 和 Crow 则分析了小群体中的突变负荷，指出漂变会同步改变有害等位基因的频率及其负荷大小 [73]。

### 10.1.2 历史与关键论文

上述平衡分析发表二十年后 [1]，Haldane 提出了第二种代价，即有利等位基因替换带来的自然选择代价。他估算每次替代平均约需 300 代，由此限制了适应性进化的速率 [2]。近交衰退是突变负荷最直观的体现。Charlesworth 和 Charlesworth 指出，隐性或部分隐性的有害等位基因（部分由突变维持，部分由平衡选择维持）是近交衰退的主因，超显性在多数情形下作用有限 [4]。此前两人已系统综述过近交衰退的进化后果，包括自交得以演化的条件 [80]。此后 Charlesworth 和 Willis 在遗传学总结中进一步明确，大部分适合度下降源于有害等位基因的显性度，单靠超显性难以解释 [79]。

Kimura 探讨了若以最小化遗传负荷为原则，选择会偏好何种突变率与显性度 [74]。Muller 早先将重组与突变进展相连 [91]。Kondrashov 论证有性生殖可能因利于清除有害突变而受青睐 [86]，Otto 则在有性生殖进化之谜的综述中梳理了有害突变的作用 [92]。Lynch、Conery 和 Bürger 分析了小群体中的突变积累及灭绝风险 [89]；随后 Kondrashov 追问，为何基因组未被极轻微有害突变摧毁 [85]；Kimura 和 Maruyama 则求解了位点间存在适合度上位互作时的突变负荷 [87]。

驯化代价的构想源自水稻基因组研究。Lu 等发现，水稻驯化过程中积累的氨基酸替代超出野生种间比较的预期，激进型替代格外多，据此提出人工选择借连锁效应推高了有害突变的频率 [6]。面对近交导致的适合度下滑，Hedrick 和 Garcia-Dorado 梳理了清除与遗传拯救两种缓解机制，并解释了二者为何都难言可靠 [5]。在跨物种检验中，Makino 等将五种家养动物（狗、猪、兔、鸡、家蚕）和两种作物（水稻、大豆）的混合全基因组数据与野生祖先比对，结论是有害变异升高在驯化物种中颇为常见，却不具普遍性 [66]。考古基因组证据也促使学界重估传统模型：Allaby、Ware 和 Kistler 发现三种主要一年生作物的早期多样性并未急剧下滑，进而重新审视了驯化瓶颈假设 [44]。作物驯化的分子遗传基础，包括源于现存变异与新发突变的驯化基因，则由 Doebley、Gaut 和 Smith 做了系统综述 [108]。

## 10.2 预测

### 10.2.1 负荷与突变率

达到平衡时，不完全隐性突变产生的负荷接近基因组有害突变率，几乎与单个突变的效应大小无关 [1, 3]。图 10.3 给出了具体数值。当每基因拷贝 u = 1×10⁻⁵、h = 0.50 时，无论 s 取 0.001、0.01、0.1 还是 1，L/u 恒为 2.0000。在完全隐性极限 h = 0 处，同样四个 s 值的 L/u 恒为 1.0000；其中 s = 0.01 时平衡频率 q̂ = 0.0316，与 √(u / s) 吻合。中间显性度介于两极之间：s = 0.01 且 h = 0.02 时，L/u = 1.4699，q̂ = 0.0235；s = 1 且 h = 0.02 时，L/u = 1.9771。更强的选择虽会压低 q̂，但只要 h 偏离 0，负荷仍逼近 2u。当 h ≫ √(u / s) 时，加性近似成立；低于这一尺度时，L/u 从接近 1 的隐性极限过渡到接近 2 的 Haldane–Muller 值。进入小群体后，这一无限群体结论会被改写，Kimura、Maruyama 和 Crow 证明漂变既可能抬高也可能拉低突变负荷 [73]。

### 10.2.2 遗传负荷的四种类型

遗传负荷按机制可分为四类。突变负荷源于反复出现的有害突变，对应平衡态下的适合度损失 [1, 3, 75]。分离负荷发生在平衡选择位点，由孟德尔分离不断产生低适合度基因型所致 [75]。漂变负荷发生在选择弱于漂变的情形下，由有害等位基因升至高频甚至固定所引发 [76, 73]。替代负荷即 Haldane 的选择代价，来自适应性进化中替换等位基因的适合度消耗 [2, 75]。Wallace 梳理了五十年来学界对这几类负荷的定义与测量演变 [90]。放到作物与家畜中，驯化瓶颈无需改变突变率即可推高漂变负荷，人工选择则会增加替代负荷，并借搭便车顺带抬高连锁有害等位基因的频率 [6, 7, 2]。

![图 10.5](../figures/ch10/fig10_5_four_kinds_of_genetic_load.png)

**图 10.5. 遗传负荷的四种类型。** (a) **突变负荷**：反复出现的有害突变受到纯化选择的对抗，因此对不完全隐性的突变，平衡负荷接近基因组有害突变率 U [1, 3, 75]。(b) **分离负荷**：在杂合子优势（W_Aa > W_AA, W_aa）下，孟德尔 1:2:1 分离在每一代都会产生适合度较低的纯合子 AA 和 aa [75]。(c) **漂变负荷**：在小群体中或瓶颈之后，当 Ne s 低于 1 时，漂变压倒纯化选择，有害等位基因可达到高频或固定，实现负荷因而保持在高位 [76, 73]。(d) **替代负荷**：新的有利等位基因从低频开始并扩展至固定，这一替换过程中的选择性死亡就是 Haldane 的选择代价 [2, 75]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [1, 2, 3, 73, 75, 76]。

### 10.2.3 显性度、近交与清除

显性度 h 决定了有害等位基因是否在杂合子中表现出来。完全隐性致死等位基因处于杂合态时，对实现负荷贡献微弱，却积累了庞大的掩蔽负荷，一旦近交便会集中暴露 [4, 79, 80]。轻度有害的加性等位基因恰恰相反，平时就持续贡献实现负荷，近交几乎不带来增量。图 10.4 沿用图 10.3 的突变–选择平衡，给出 5,000 个位点的总负荷，并将掩蔽负荷定义为 L(F = 1) − L(F = 0)。对轻度加性类（s = 0.002，h = 0.5），F 取 0、0.25、0.5 和 1 时的实现负荷始终为 0.0999。强有害近隐性类（s = 0.5，h = 0.02）则剧烈爬升：F = 0 时实现负荷为 0.0968，F = 0.25 时升至 0.6639，F = 0.50 时达 1.2310，F = 1 时高达 2.3653。当 s = 0.5 时，掩蔽负荷随显性度升高迅速衰减，h = 0 时为 11.1057，h = 0.02 时为 2.2685，h = 0.10 时为 0.3793，到 h = 0.50 时归零（0.0000）。5,000 个位点合计超过 1 的数值（如 2.3653 与 11.1057）采用对数适合度或致死当量尺度，对应平均适合度约为 e^(−L)。近交后两类突变的清除效率悬殊。若 F 从 0 骤增至 1，一代选择即可清除全部隐性致死等位基因（s = 1，h = 0，清除比例 1.0000），对轻度加性等位基因（s = 0.002，h = 0.5）的清除比例却仅为 0.0020。

瓶颈和群体收缩如何重塑这两类负荷，理论与实证已有较多拆解。Kirkpatrick 和 Jarne 分析了瓶颈对近交衰退与遗传负荷的动态影响 [83]；Balick 等进一步证明，显性度决定瓶颈后的走向，加性或显性有害等位基因可能略微增加，完全或部分隐性等位基因却会急剧减少 [82]。针对收缩群体的适合度滑坡，García-Dorado 将近交、清除、突变与常规选择整合为共同动因 [77]，Caballero、Bravo 和 Wang 则评估了近交负荷与清除对小群体短期存活及保护管理的意义 [78]。群体大小本身也会改变结果。Bataillon 和 Kirkpatrick 指出，有限群体中由轻度有害突变引起的近交衰退取决于群体大小 [88]。在植物群体中，Byers 和 Waller 探讨了群体能否有效清除遗传负荷，以及群体规模与交配历史如何左右近交衰退 [120]；Crnokrak 和 Barrett 汇总了清除效应的实验证据 [121]；Husband 和 Schemske 比较了植物近交衰退的幅度与时间 [122]。至于显性度本身的来源及其基因组印记，Huber 等论证基因表达驱动了显性度的进化 [99]，Szpiech 等则发现长纯合片段中富集了有害变异 [98]。

![图 10.6](../figures/ch10/fig10_6_dominance_masking_inbreeding_purging.png)

**图 10.6. 显性掩蔽、近交清除与克隆庇护负荷。** 上行路径，有性异交群体：隐性有害等位基因 a 在杂合子 Aa 中被掩蔽，形成隐藏的掩蔽负荷；自交或群体瓶颈把杂合子变成纯合子，使隐性 aa 纯合子作为实现负荷暴露出来，纯化选择随后可将其清除，留下 a 等位基因较少的已清除群体 [4, 79, 80, 8, 77, 78]。下行路径，葡萄或马铃薯等无性繁殖的多年生作物：营养繁殖在不经过减数分裂和自交的情况下保持原有杂合子，体细胞和祖先有害等位基因以杂合状态积累，形成隐藏于清除之外的庇护负荷 [9, 12, 84]；一旦强行自交或有性杂交，庇护的隐性负荷在多个位点同时暴露，引发严重的近交衰退，图中表现为萎蔫的后代、塌陷的花序和幼苗死亡。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [4, 8, 9, 12, 77, 78, 79, 80, 84]。

### 10.2.4 瓶颈

瓶颈下两类突变的命运截然相反。一旦有效群体大小 Ne 与选择系数 s 的乘积（Ne s）跌破约 1，纯化选择失效，轻度有害等位基因便随漂变升高，使实现负荷抬升并维持高位；强有害隐性等位基因则在纯合子中暴露并遭到清除（图 10.2）[8]。图 10.4 给出了这一分化的确定性对照：加性负荷随 F 升高几乎平直，近隐性负荷则因隐藏等位基因纯合化而急剧攀升。Balick 等通过理论推导与模拟得出一致结论，瓶颈后经历扩张时，加性与隐性有害等位基因朝相反方向演变 [82]。围绕群体历史与选择效率的关系，Gravel 分析了选择何时真正起效 [97]，Simons 和 Sella 梳理了近期群体历史如何塑造人类及近缘物种的有害突变负荷 [95]，Lohmueller 则综述了人类群体中有害遗传变异的分布特征 [96]。

### 10.2.5 驯化

按理论预期，瓶颈、自交及受选位点的搭便车效应都会推高驯化物种中有害变异的数量与频率 [6, 7]。克隆繁殖则将隐性等位基因藏于杂合态 [9]。Eyre-Walker 和 Keightley 综述了新突变的适合度效应分布，它决定了近中性、轻度有害与强有害变异的占比 [81]；两人随后又利用核苷酸多态频率联合推断了该分布与群体历史 [107]。交配系统与非平衡动态同样改变选择格局：Wright、Kalisz 和 Slotte 总结了植物自交的进化后果 [118]，Brandvain 和 Wright 探讨了驯化、分布区变迁等非平衡条件下自然选择的限度 [119]。此外，Peischl、Dupanloup、Kirkpatrick 和 Excoffier 分析了分布区扩张期的有害突变积累 [93]，Peischl 和 Excoffier 进而拓展到隐性突变及存在现存变异时的扩张负荷 [94]。这意味着驯化后的地理扩散还能在瓶颈效应之上叠加一层扩张负荷 [93, 94, 10]。

### 10.2.6 渐渗

野生近缘种往往长期维持更大的 Ne。来自它们的基因流应能压低驯化物种在渐渗区段的遗传负荷 [10]。

### 10.2.7 克隆性与受保护负荷

Haag 和 Roze 对比了有性与无性二倍体的遗传负荷。缺少减数分裂分离时，部分隐性杂合子会借漂变升高频率，纯合子虽仍受选择压制，无性二倍体的突变负荷却可能高于有性二倍体，在有限或再分群体中更为明显 [84]。这一受保护负荷机制直接对应克隆作物。隐性等位基因留在杂合子中，不会被减数分裂暴露 [9, 12, 84]。Kondrashov 关于有性生殖利于清除有害突变的论证，以及不重组基因组中的 Muller 棘轮，均与这一结果直接呼应 [86, 91, 92]。

## 10.3 支持证据

### 10.3.1 水稻

与普通野生稻（*O. rufipogon*）相比，驯化粳稻和籼稻个体多携带约 3–4% 的有害等位基因，且有害变异富集于低重组区，在推定的选择性扫荡区内频率上升。模拟显示转向自交是主要推手 [11]。非洲稻（*Oryza glaberrima*）独立于亚洲稻被驯化，Cubry 等分析 246 个新基因组后推断其驯化摇篮位于内尼日尔三角洲，此前多数野生群体已趋下降，随后栽培扩张，近期又因亚洲稻引入非洲而回落 [125]。这项研究侧重重建群体历史，并未开展类似亚洲稻研究那样的有害等位基因普查 [11, 125]。

### 10.3.2 木薯

在 241 份木薯材料中，瓶颈与克隆繁殖使有害等位基因数增加了 26%，并固定了大量有害氨基酸变化。重组受限让清除失效。育种只能把隐性突变掩盖在杂合子中以维持产量 [12]。Bredeson 等组装了木薯基因组并测序全球野生与栽培 *Manihot* 材料，发现广泛的种间混合。他们同样指出，常规克隆繁殖让木薯背负了相当大的遗传负荷 [116]。

### 10.3.3 向日葵及其近缘种

驯化向日葵的剩余变异偏向非同义和预测有害突变，并集中在低重组区积累。朝鲜蓟和刺菜蓟也呈类似模式 [13]。

### 10.3.4 玉米

漫长的驯化瓶颈与连续奠基者效应推高了玉米相对类蜀黍的有害等位基因数，安第斯玉米中增幅最显著；高地群体则因来自 *Zea mays* ssp. *mexicana* 的渐渗降低了负担 [10]。在大型玉米自交系群体中，多数推定有害 SNP 在各遗传群内维持低频，复杂性状相关基因却富集有害变异，符合杂种优势的显性模型 [69]。Hufford 等重测序了 75 份野生、地方品种与改良玉米材料，观察到驯化后多样性回升以及可能源自野生近缘种的渐渗，且驯化期选择强于改良期 [109]。重组高低也左右着负荷分布。Rodgers-Melnick 等发现多样玉米的重组图谱稳定且可预测，由 GERP 鉴定的推定有害多态在重组热点中负荷更低 [110]。表型与转录层面也可见明确后果：Yang 等证实有害等位基因的不完全显性对性状变异和杂种优势贡献显著，优良自交系的推定有害位点负担低于可比的传统地方品种，且危害越大的变异通常越偏隐性 [111]；Kremling 等则表明稀有等位基因负担与基因表达失调及适合度损失相关，祖先稀有变异富集于现代自交系定位出的表达数量性状位点 [112]。

### 10.3.5 大麦和大豆品种

单个大麦和大豆品种平均携带数百个有害 SNP，其中已知改变表型的变异更常被预测为有害。这一比例高于全基因组平均 [14]。

### 10.3.6 野生动物

在历史记录详尽的阿尔卑斯羱羊中，再引入瓶颈清除了高度有害突变，轻度有害突变却不断积累，即便群体规模达到约 1,000 个体亦然 [8]。岛屿狐则展现了长期小群体的效果。Robinson 等综合基因组、形态与模拟证据发现，长期小群体降低了岛屿狐强有害隐性等位基因的负担，群体中也未出现近交衰退 [124]。

## 10.4 反面证据与难点

### 10.4.1 大豆

大豆的情况恰恰相反。在 781 份材料中，大豆地方品种的有害突变比野生大豆少 7.1%，改良品种比地方品种再减少 1.4%，驯化选择性扫荡区的有害负担同样偏低（图 10.1）[15]。

### 10.4.2 动物

家养动物的结果并不一致。Bosse 等基于商业猪和鸡品系的数据指出，驯化本身未必导致遗传侵蚀 [16]。欧洲家猪便是典型例外，其历史未经历强烈瓶颈，且可能持续存在与野猪的基因流 [66]；相比之下，现代马 [68] 和狗 [67] 的有害变异均有所上升。Cruz、Vila 和 Webster 比较狗与狼的核基因发现，狗中 SNP 的 dN/dS 比值比狼高出约 50%；作者推断这些等位基因多为轻度有害，驯化瓶颈及受选位点的搭便车效应共同推动了这一上升 [113]。

### 10.4.3 人类

不同指标在人类群体中给出了不同读数。欧裔美国人携带的纯合有害基因型更多，非同义变异比例也高于非裔美国人 [17]。但按个体平均有害突变负担衡量，两群体相差无几 [18]；直接统计非同义替代的积累时，也未见非洲以外群体负荷更高 [19]。Henn 等提醒，负荷估算高度依赖显性度与选择系数的假设，而我们对这两项参数所知甚少 [20]。为此，Do 等定义了统计量 R_X/Y：分别从群体 X 和 Y 抽取基因组，统计各自私有的衍生突变并取比值，选择效力相同时 R_X/Y = 1 [19]。至于在这类群体比较中应如何解读近期历史与有害变异分布，Simons 和 Sella 以及 Lohmueller 分别做了系统综述 [95, 96]。

### 10.4.4 测量

预测有害等位基因的计数高度受制于注释工具、参考偏倚和显性度假设，部分条件性有害变异在作物中甚至可能受青睐 [14, 21]。用于解释负荷的群体历史模型本身也在持续修订 [22]，且自然群体中作用于单个突变的选择强度未知 [60]。常用预测工具的算法各有侧重：SIFT 预测影响蛋白质功能的氨基酸替换 [100]，PROVEAN 评估氨基酸替代与插入缺失的功能效应 [101]，GERP 和 GERP++ 依据被拒绝的替代估算进化约束 [102, 103]，PolyPhen-2 识别有害错义突变 [105]，CADD 则为人类变异赋予相对致病性评分 [104]。这些工具缺乏共同尺度。无论哪款工具标记出的等位基因计数，都不能当作适合度测量 [14, 20, 59, 100, 101, 102, 103, 104, 105]。在技术改进方面，图参考将变异直接编码进参考基因组，能够有效降低比对偏倚 [106]。

### 10.4.5 替代代价

Haldane 对适应性替代速率的上限估算，取决于选择如何同时作用于众多位点的前提假设 [2]。本仓库相关条目已展开讨论。Crow 则把这一替代负荷与突变负荷、分离负荷及漂变负荷一并处理 [75]。

## 10.5 地位与理由

### 10.5.1 地位标签及其理由

**部分验证。** 突变负荷、隐性等位基因引发的近交衰退及清除效应，均有坚实的理论与数据支撑 [1, 4, 8]。驯化代价的证据则存在明显分歧。驯化后有害负担升高的现象见于多种作物 [10, 11, 12, 13]，在大豆 [15] 和部分家畜 [16] 中却未出现，且多数研究测量的只是预测有害等位基因计数，缺少直接的适合度损失测定 [20]。

### 10.5.2 什么结果会改变判断

改变这一判断需要三方面进展。第一，补齐直接适合度证据：现有基于序列的估算缺少直接适合度测量 [59]，选择强度亦属未知 [60]；在 229 个生物质高粱品系中，突变负担虽与生物量、株高、比叶面积及组织淀粉含量呈负相关，但其表型贡献仍似乎受限于性状遗传结构 [64]。第二，将实现负荷与掩蔽负荷明确拆分 [59]，并与小群体近交衰退模拟 [61]、解析清除和漂变如何重塑负荷组成的框架 [62] 以及应对选择与显性度预测难题的计算模拟 [63] 结合起来。第三，阐明高粱 [65] 和大豆 [15] 为何偏离预期，以此检验驯化代价假说的普适边界。

## 10.6 植物、作物与葡萄

### 10.6.1 葡萄

栽培葡萄在杂合状态下携带的有害突变多于野生祖先，克隆繁殖对隐性突变的庇护是重要推手 [9]。结构变异面临强烈纯化选择，倒位和易位受压最重，但仍以隐性杂合形式在克隆谱系中不断积累 [23]。欧洲野生葡萄的渐渗在带入适应性等位基因的同时，也推高了有害负担，且大多隐匿于杂合子中 [24]。在黑比诺系谱里，杂交与克隆掩盖了大部分有害和结构负担，自交则将其清除 [25]。多年生作物的驯化路径有别于一年生作物。Gaut、Díez 和 Morrell 指出，两类作物的驯化过程与遗传后果各不相同，并系统讨论了其中的瓶颈、渐渗与负荷问题 [45]。在群体多样性研究中，Myles 等分析了 1,000 多份栽培葡萄与野生 *Vitis vinifera* subsp. *sylvestris* 样本的全基因组变异，支持近东起源，揭示了葡萄传入欧洲时来自当地 *sylvestris* 的渐渗，以及温和驯化瓶颈之后广泛的营养繁殖 [114]；Liang 等重测序 472 份 *Vitis* 材料，检出驯化葡萄近期有效群体大小的扩张与收缩，并定位到浆果可食性与抗逆性改良的选择性扫荡 [115]。不过这两项工作属于多样性调查，均未开展 Zhou 等那样的有害等位基因普查 [9, 114, 115]。

### 10.6.2 马铃薯

马铃薯是近交衰退剧烈的克隆四倍体作物。在 151 份二倍体马铃薯中，研究者检出约 34.5 万个预测有害替代，它们富集于着丝粒附近，F2 群体的分离偏差进一步定位了隐性有害等位基因 [26]。借基因组设计追踪纯合度与有害突变，育种团队已培育出可育自交系及富有活力的杂种 [27]；依托深层茄科系统发育推断出的有害突变，还提升了产量的基因组预测精度 [28]。Hardigan 等测序块茎茄属多样性群体后发现，二倍体和四倍体 *S. tuberosum* 的序列多样性高于其他作物重测序研究，并鉴定出一批在驯化与后续改良中受选择的基因 [117]。他们还指出育种群体结构偏弱，这吻合如下解释：近交容易暴露遗传负荷，育种者因此在掩盖有害突变的同时，持续从杂合位点重组等位基因 [117]。

### 10.6.3 自交作物

连续自交六代的玉米品系显示，杂合推定有害 SNP 优先丢失，在高重组区速率更快 [29]。在 *Eichhornia paniculata* 中，自交群体一方面选择效率下降，另一方面清除了隐性有害突变 [30]。连锁累赘却可能抵消清除收益。向日葵自交系引入野生渐渗后，编码区负荷确有下降，产量和品质却大多随之受损 [31]。在 *Arabis alpina* 中，Laenen 等发现异交和混合交配群体维持着相近的多样性与有效的纯化选择，高度自交的斯堪的纳维亚群体则多样性骤降并积累遗传负荷，很可能源于冰后期殖民瓶颈 [123]。

## 10.6a Vavilov 起源中心与驯化综合征

作物发源于何处、栽培中哪些性状发生改变，本身不同于遗传负荷问题，但二者都会经由群体历史和选择作用牵动驯化代价 [6, 7, 22]。有两个经典框架长期用于讨论这些问题。按照 Vavilov 的界定，起源中心指范围较小的区域，多分布于山区和山麓，栽培植物发源于此且品种多样性往往突出 [32]。驯化综合征则概括了栽培植物与野生祖先之间反复出现的一组形态和生理差异 [33]。就奠基性文献而言，起源中心模型目前处于已提出（待检验）状态，且面临非中心替代假说的质疑 [32, 34]；作为描述性规律的驯化综合征同样属于已提出（待检验）[33]。考古植物学证据显示，相关表型转变进程缓慢，耗时数百年至数千年，且不同性状速率不一 [35, 36]。针对作物起源（包括葡萄）的基因组检验，迄今结论仍不统一（见 10.6a.1）。

### 10.6a.1 起源中心与非中心

Vavilov 划分了栽培植物的七个主要世界起源中心。在他考察的大多数作物中，起源区局限于较小的地域，多集中在山区和山麓地带；他指出，这七个中心均建立在极其丰富的野生植物区系基础之上 [32]。讨论这一问题需明确两类材料：地方品种指由农民世代维持、适应当地环境的传统作物群体，未经过现代育种项目选育；野生近缘种指与作物亲缘密切的未驯化物种或群体。Harlan 提出了另一套地理图景：农业在三个地区各自独立兴起，每个地区同时包含一个中心和一个非中心，其中非中心指驯化活动分散在 5000 至 1 万公里范围内的广阔地带。作物未必起源于中心 [34]。

高多样性本身并不等于单一驯化地点。Vavilov 本人写道，原生起源区往往（但不总是）形态多样性很高 [32]；Harlan 也认为作物不一定起源于中心 [34]。对漫长驯化过程的模拟显示，即便作物存在多个起源，全基因组数据也可能只指向单一地点 [37]。此外，作物扩散后还会接纳当地野生近缘种的基因流，在远离原产地的区域增加变异，例如 *Zea mays* ssp. *mexicana* 渐渗入高地玉米 [10]，以及欧洲野生葡萄渐渗入栽培葡萄 [24]。

克隆作物让地理检验更加棘手。检验起源中心必须同时采样地方品种与野生近缘种群体；葡萄作为克隆繁殖的多年生作物 [9]，其品种无需经历有性重组就能被移植到远离原产地的地方，因此仅靠葡萄园样地或现代葡萄酒产区的主成分分析无法检验起源中心。现有大规模葡萄重测序研究给出了两种不同推断：Dong 等基于 3,525 份栽培和野生材料推断出两次驯化，约 1.1 万年前发生于西亚和高加索 [38]；Xiao 等分析 345 份样本后推断为单次驯化，且过去约 2000 年间欧洲野生葡萄与栽培葡萄之间持续存在基因流，方向以野生葡萄流向酿酒葡萄为主 [24]。需要指出，这两项研究本身都不是针对 Vavilov 七个中心的直接检验。

若要严格检验地理起源，可考虑一种尚无已发表流程的设想方案：先去除克隆重复并控制距离隔离，再在完整地理分布范围内比较野生近缘种与地方品种，观察多样性和祖先等位基因是集中于某一有限区域，还是呈现分散、多起源或距离隔离的格局。若数据仍指向单一区域，还须对照前文模拟结果加以核查 [37]。对应的证伪标准很明确。在去除克隆重复并排除距离隔离效应后，如果野生近缘种和地方品种的多样性并未集中于地理范围很小的区域，起源中心模型即被推翻。

### 10.6a.2 驯化综合征

Hammer 将驯化综合征界定为反复将栽培植物与野生祖先区分开来的一组性状，该术语本身可追溯至他所引用的 Faegri（1981）[33]。他列举的典型案例包括大麦的韧性穗轴、不再散落种子的罂粟蒴果，以及引自 Evans（1980）的菜豆株型转变，即由攀缘型变为灌木型，伴随荚、种子和花同步增大 [33]。在他看来，这一综合征往往是延续数百年乃至数千年进化过程的产物。他还按繁殖方式将作物分为两类。一类是种子繁殖、承受群体选择的大田作物，另一类是营养繁殖、承受个体选择的园艺作物 [33]。

驯化综合征确实概括了许多种子作物的平行演化，但各性状并非同步出现 [33, 35]。考古植物学记录显示，多数性状演变缓慢，跨越数百年至数千年 [35]。不同类群的演化次序各有差异。在禾本科中，籽粒大小与形态的变化早于不落粒穗的固定；在豆类中，种子变大则可能滞后 2,000 至 4,000 年 [36]。覆盖 203 种食用作物的调查进一步表明，模式作物中的落粒性丧失、多次起源等典型特征，放在更广的作物集合里并不常见 [39]。至于多年生果树作物，其形态演变虽与一年生作物相近，交配系统演化与繁殖方式却走上了不同路径 [40]。

起源格局与性状选择都会经由群体历史影响驯化代价 [22]。对驯化综合征位点的选择会借搭便车推高连锁有害突变的频率，而从有限起源地外扩或经历连续奠基者效应，则会压低有效群体大小并抬高实现负荷 [6, 7, 10, 22]。驯化期的地理扩散还能以扩张负荷的形式积累有害突变，即使突变呈隐性且来自现存变异也不例外 [93, 94]。多年生果树作物则有所不同。现有报道表明，克隆繁殖、多次起源以及作物与野生种间的基因流使其驯化瓶颈较轻 [40]。靠营养繁殖保留杂合谱系的克隆作物，往往将隐性有害变异护在杂合子中，难以清除 [9]。葡萄模拟研究也印证了这一现象 [9]。

## 10.7 用公开数据检验

### 10.7.1 数据

检验这一假说需要三类重测序数据。基本配置是作物与野生祖先的群体基因组，外加一个外类群，例如水稻与普通野生稻、木薯 HapMap、大豆与野大豆，以及野生与栽培葡萄 [11, 12, 15, 24]。

### 10.7.2 工具

有害变异注释可选用 SIFT、PROVEAN、GERP、GERP++、PolyPhen-2、CADD，或 BAD_Mutations 等系统发育似然比检验工具 [14, 100, 101, 102, 103, 104, 105]。含显性度参数的正向模拟可在 SLiM 中完成，近交水平则借助 ROH 检测工具衡量。长纯合片段本身也常富集有害变异 [98]。

### 10.7.3 分析

分析按四步展开。第一步，借外类群判定等位基因的祖先状态并注释衍生等位基因。第二步，分别按纯合与杂合统计每个基因组的衍生有害等位基因数，并与同批个体的同义变异计数对照 [18, 19]；也可计算 R_X/Y，即从群体 X 和 Y 抽取基因组并统计各自私有的衍生突变取比值，选择效力相当时 R_X/Y = 1 [19]。第三步，在样本量与参考基因组一致的条件下（或采用图参考）比较作物组与野生组，以压低参考偏倚 [106]。第四步，拟合群体历史模型，并在该模型下分别模拟加性与隐性突变，检验观测差异是否需要选择强度改变来解释 [20]。随书脚本 [`scripts/ch10_genetic_load_figures.py`](../scripts/ch10_genetic_load_figures.py) 用于模拟瓶颈期实现负荷与掩蔽负荷的演变（图 10.2），[`scripts/fig10_3_haldane_muller_dominance.py`](../scripts/fig10_3_haldane_muller_dominance.py) 与 [`scripts/fig10_4_inbreeding_masked_load.py`](../scripts/fig10_4_inbreeding_masked_load.py) 则分别计算 Haldane–Muller 平衡及近交下实现负荷与掩蔽负荷的拆分（图 10.3 和图 10.4）。

### 10.7.4 什么结果会推翻这一理论

这一假说可以被直接证伪。如果 Ne 更小、自交或克隆繁殖的驯化物种，在各类注释方法下均一致显示有害等位基因不多于甚至少于野生近缘种，驯化代价假说即不成立。

## 10.8 近年新发现（2015–2026）

### 10.8.1 葡萄驯化中的结构变异负荷

在克隆繁殖的葡萄中，Zhou 等组装了高度杂合的霞多丽基因组，发现基于结构变异（SV）有七分之一的基因处于半合子状态，并通过霞多丽与赤霞珠的比对在栽培品种和异交野生祖先中识别 SV [23]。SV 承受强纯化选择，倒位和易位尤甚。但它们仍以隐性杂合形式在克隆谱系中积累，界定了野生与栽培葡萄的分化离群区；其中性别决定与浆果颜色位点由独立发生的大型复杂倒位驱动，形成了趋同表型进化 [23]。

克隆内部还会持续积累体细胞突变。将 15 个仙粉黛酿酒葡萄克隆与 Zinfandel 03 比对显示，体细胞突变（somatic mutation）广泛见于单个或部分克隆，主要分布在基因间区，内含子中多于外显子；在重复基因间区的 CpG、CHG 和 CHH 位点上转换比例更高，可能源于甲基化与自发脱氨 [47]。仅见于少数克隆的外显子突变更常被推定为有害，暗示存在针对编码区变异的选择，或者编码区本身的突变频率偏低 [47]。

由九个北美野生葡萄分相基因组构建的无参考偏倚超级泛基因组（super-pangenome），捕获了种内与种间单倍型变异，涵盖性别决定及皮尔斯病抗性等位基因 [48]。无缺口组装 PN40024（PN_T2T）较 12X.v0 新增 69 Mb 序列与 9018 个基因，注释了 67% 的重复序列、19 个着丝粒和 36 个端粒。九代自交后，它仍留有九个杂合热点 [49]。在栽培苹果（*Malus domestica* cv. Gala）中，联合 *M. sieversii* 与 *M. sylvestris* 构建的分相组装揭示了显著的单倍型变异、约 23% 的杂交血统，以及在 13 个果实发育阶段中约 19% 的等位基因特异性表达 [50]。

### 10.8.2 驯化：与自然选择相比的速度、现存变异和代价

驯化历史尚不足 1.2 万年。早期综述将其视为研究进化过程的良好模型，汇总了通过 QTL 定位、关联研究与重测序鉴定出的驯化基因（2013 年 [43]），也梳理了围绕驯化速度、有意性和进化特征的争议（2014 年 [42]）。Purugganan 整合遗传学、基因组学与考古植物学证据，归纳出四点认识：植物驯化大多过程漫长；无意识（自然）选择作用突出；种间杂交能够驱动多样化与分布区扩张；不同物种中的相似基因支撑了平行或趋同表型进化 [41]。

驯化瓶颈假设近来受到质疑。Allaby、Ware 和 Kistler 指出，三种主要一年生作物的考古基因组并未显示早期多样性骤降 [44]；作物的群体历史模型也随之进入修订阶段 [22]。Gaut、Díez 和 Morrell 进一步强调，多年生作物的驯化过程与遗传结局均预期有别于一年生作物，并讨论了相应的瓶颈、渐渗与负荷效应 [45]。

强选择未必换来更高的有害突变负担。在 302 份野生、地方品种与改良大豆材料（>11× 测序深度）中，Zhou 等检出 230 个选择性扫荡和 162 个受选拷贝数变异，其中 96 个受选区域对应已报道的含油量 QTL [46]，但驯化大豆的有害突变反而少于野生大豆 [15]；高粱相对玉米同样偏离了驯化代价预期 [65]。跨七种家养动物与栽培植物的比较显示，有害变异升高虽较常见，却不具普遍性 [66]。关于驯化基因来源，Doebley、Gaut 和 Smith 梳理了来自现存变异与新突变的案例 [108]，Hufford 等则发现玉米驯化期选择强于改良期 [109]。不过这些文献聚焦于驯化遗传学本身，尚不足以判定某一作物的遗传负荷究竟源自现存有害变异还是新发突变 [41, 108, 109]。

### 10.8.3 完整组装使重复序列和着丝粒中的负荷可被测量

人类基因组率先补齐了剩余的 8%。T2T-CHM13 提供了除 Y 染色体外所有染色体的 30.55 亿碱基对序列，新增近 2 亿个碱基对、1956 个基因预测（其中 99 个预测为蛋白质编码基因）、着丝粒卫星序列及片段重复（segmental duplication）[51]。该组装绘出了占基因组 6.2%（189.9 兆碱基）的着丝粒与着丝粒周边重复图谱，揭示了多兆碱基尺度的重排与 X 染色体着丝粒变异 [52]；片段重复占比也由 5.4% 升至 7.0%（218 Mbp），其中 91% 此前未解析的片段重复序列（68.3 Mbp）改善了 268 个人类基因组的拷贝数表征 [54]。在 3202 份短读长和 17 份长读长人类样本中，T2T-CHM13 为每份样本新增数十万个变异并清除了数万个虚假变异识别，使 269 个医学相关基因中的假阳性最多降至原来的 1/12 [53]。

植物基因组也陆续实现了无缺口组装。超长读长解析了全部五个 *Arabidopsis* 着丝粒，发现逆转座子破坏拮抗着丝粒同质化，抑制性甲基化则排除了减数分裂交换 [55]。两个 *xian*/*indica* 水稻品种（珍汕 97、明恢 63）的无缺口组装揭示了局部 CentO 同质化及超过 395 个着丝粒非 TE 基因，其中约 41% 处于活跃转录状态 [57]。玉米端粒到端粒（T2T）组装 Mo17（2,178.6 Mb，准确度 >99.99%）解析了全部十个着丝粒、长达 235 kb 的 TAG 阵列以及 26.8 Mb 的核仁组织区（含 2,974 个 45S rDNA 拷贝）[56]，补充了 26 个泛基因组组装 [58]；葡萄 PN_T2T 则解析了 19 个着丝粒与 67% 的重复序列 [49]。鉴于有害变异富集于马铃薯着丝粒附近 [26]，且广泛分布在高粱和玉米的着丝粒周边区域 [65]，完整组装让这些区域变得可及 [49, 55, 56, 57]。不过，上述文献尚未报告针对无缺口作物着丝粒与卫星重复内部的负荷普查。

## 10.9 常见错误

1. 误把预测有害等位基因数当作适合度指标 [20, 59]。
2. 忽略群体采样与比对差异。样本量、测序深度或与参考基因组距离不同的群体不能直接横向比较。
3. 忽略显性度效应。处于杂合状态的隐性有害等位基因，在近交使其暴露前代价很小（图 10.4）。
4. 把遗传负荷等同于近交衰退。轻度有害的加性等位基因贡献负荷，对近交衰退却几乎没有贡献（图 10.2 和图 10.4）。
5. 混淆四类遗传负荷。突变负荷、分离负荷、漂变负荷与替代负荷不能混作同一个数值 [75, 2, 76]。
6. 假定不同预测工具共用同一尺度。SIFT、PROVEAN、GERP、PolyPhen-2 和 CADD 各自独立，其标记计数不可直接混比 [100, 101, 102, 103, 104, 105]。

## 10.10 未解决的问题

### 10.10.1 预测的负荷中有多少会在田间降低产量或适合度？

基因组研究大多统计序列预测的有害等位基因，很少直接测定适合度 [20, 59]。预测结果还受制于注释工具、显性度及未知的选择系数 [14, 20, 60]，某些条件性有害变异在作物中甚至会受到青睐 [21]。现有表型证据依然零散。大麦和大豆中，已知改变表型的变异被预测为有害的比例高于全基因组平均 [14]。在 229 个生物质高粱品系中，推定有害变异虽解释了约一半遗传方差，并与生物量、株高、比叶面积及组织淀粉含量呈负相关，但对可遗传方差解释率的额外增幅有限：生物量仅提高 7.6%，株高平均提高 3.1%，其余两个性状则无增益 [64]。在杂交马铃薯中，借系统发育基因组学推断的有害突变改进了产量预测 [28]；在玉米中，有害等位基因的不完全显性贡献了性状变异与杂种优势 [111]，稀有等位基因负担也与表达失调和适合度损失相关 [112]。要回答这一问题，还需借助能剥离因果变异效应与连锁干扰的田间试验。

### 10.10.2 为什么同样转向自交，大豆驯化后的负担更低，而水稻更高 [11, 15]？

两种作物均转向自交，结局却截然相反。粳稻与籼稻的有害等位基因比普通野生稻多约 3–4%，模拟表明主因正是自交 [11]；反观 781 份大豆材料，地方品种比野生大豆少 7.1%，改良品种又再减 1.4% [15]。不同物种呈现的机制组合各异：在 *Eichhornia paniculata* 中，自交一边清除隐性等位基因，一边削弱了选择效率 [30]；自交玉米则优先去除了杂合推定有害 SNP [29]。更一般地看，群体历史的影响取决于选择强度与显性度 [60]，清除与漂变共同改写负荷组成 [62]，高粱相对玉米同样偏离了常规预期 [65]。自交理论本身就包含两股相反力量，既预测选择效力下降，又预测隐性等位基因更多暴露 [118, 119]。在 *Arabis alpina* 中，混合交配维持了有效的纯化选择，高度自交群体则在殖民瓶颈后积累了负荷 [123]。要拆解水稻与大豆的反差，需要借助计算模拟与模型验证方法 [63]，定量比较两者的瓶颈历史和选择性扫荡。

### 10.10.3 葡萄和马铃薯等克隆作物的育种者应如何利用自交或基因组设计清除负荷，同时不丢失有用位点的杂合性 [25, 27]？

克隆繁殖把隐性有害 SNP 与结构变异护在杂合子中 [9, 23]，一旦转入自交便会触发严重近交衰退，二倍体马铃薯便是明证 [26]。缺少分离时，部分隐性杂合子可借漂变走高，纯合子则仍受选择压制 [84]。近年已有通过育种清除负荷的实例。在黑比诺系谱中，自交清除了杂交和克隆所掩盖的大部分有害和结构负担 [25]；在二倍体马铃薯中，同步追踪纯合度与有害突变的基因组设计育成了可育自交系和有活力的杂种 [27]，系统发育基因组学推断也辅助了产量预测 [28]。不过现实障碍依然突出：葡萄 PN40024 历经九代自交仍残留九个杂合热点 [49]，向日葵自交系中能降低编码区负荷的野生渐渗也大多因连锁累赘拉低了产量和品质 [31]。未来需结合单倍型解析组装与多代育种试验，把真正有利的杂合位点同相斥连锁的有害隐性等位基因剥离开来，才能界定清除负荷的实际边界。

### 10.10.4 驯化代价是否真实存在，还是部分源于参考偏倚？

预测有害等位基因计数离不开参考偏倚、注释工具与显性度三项前提 [14, 21]。采用单倍体参考基因组时，携带参考等位基因的读段更易比对成功，杂合位点因此可能被误判为纯合参考基因型 [70]；Ballouz、Dobin 和 Gillis 指出人类参考基因组更接近模式标本，建议改用共识参考基因组 [71]。在史前人类古 DNA 中，参考偏倚非常普遍，且与片段长度呈负相关，会扭曲等位基因共享与杂合度估算 [70]；改用 T2T-CHM13 后，每份样本即可消除数万个虚假变异 [53]。图基因组将变异直接嵌入参考框架以改进读段比对 [106]，野生葡萄超级泛基因组也已支持全属范围比对 [48]。互换参考基因组和泛基因组图可降低偏倚 [48, 71, 106]。但上述文献尚未给出跨作物定量结果，参考偏倚究竟在多大程度上改变了驯化代价的估算仍待测定。

### 10.10.5 克隆繁殖如何改变遗传负荷的动态？

营养繁殖绕开了减数分裂分离和重组，同步改写了掩蔽负荷与体细胞突变的积累轨迹 [9, 12, 47]。不同克隆作物的实证结果并不相同。在 241 份木薯材料中，瓶颈与克隆繁殖令有害等位基因增加 26%，有限重组阻碍清除并固定了大量有害氨基酸变化，育种靠掩盖隐性等位基因维持了产量 [12]；Bredeson 等也检出木薯中广泛的种间混合，确认其携带相当大的遗传负荷 [116]。葡萄的克隆谱系则庇护着隐性 SNP [9] 与结构变异，即便倒位和易位承受强纯化选择也难以肃清 [23]，直至自交才将其清除 [25]。体细胞层面同样在演变：15 个仙粉黛克隆积累了大量体细胞突变，以基因间区最常见，少数克隆子集里还存在推定有害的外显子变异 [47]；分相苹果（*Malus domestica* cv. Gala）基因组则显示出显著的单倍型分化、约 23% 的杂交血统以及约 19% 的等位基因特异性表达 [50]。这些作物观测与 Haag 和 Roze 的理论预测相呼应，即无性二倍体的突变负荷可高于有性二倍体 [84]。要理清这些长期动态，还需对克隆谱系及其有性近缘种开展纵向分相基因组比较。

### 10.10.6 能否通过育种清除负荷，对产量有何代价？

要清除隐性有害等位基因，必须让它们在纯合子中暴露，可近交与漂变往往同时固定轻度有害等位基因或丢失有益变异 [5, 8, 62]。图 10.4 揭示了两类变异的分化根源：F 从 0 跃升至 1 后，一代选择几乎清光隐性致死等位基因，对轻度加性等位基因却几乎无能为力。作物育种既有收益，也有代价。玉米连续六代自交优先清除了杂合推定有害 SNP，在高重组区进展更快 [29]；葡萄自交也消除了大部分有害和结构负担 [25]。二倍体马铃薯的基因组设计已育成可育自交系和有活力的杂种 [27, 28]；高粱与玉米的对比为基因编辑和育种筛选优先有害变异搭起了框架 [65]，针对高粱有害变异的解析也有望服务育种 [64]。反面代价同样存在：向日葵自交系中降低编码区负荷的野生渐渗，大多因连锁累赘损及产量和品质 [31]。保护遗传学综述也提醒，群体历史对有害突变的作用取决于选择强度与显性度 [60]，清除与漂变共同塑造其分布 [62]；García-Dorado、Caballero 等、Byers 和 Waller 以及 Crnokrak 和 Barrett 均认为清除可行却难言可靠，面对轻度有害等位基因更是如此 [77, 78, 120, 121]。只有开展对照育种和编辑试验，同步追踪被清除的负荷与多环境产量表现，才能定量测出这一代价。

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

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源。每条图注都写明了出处和许可。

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
