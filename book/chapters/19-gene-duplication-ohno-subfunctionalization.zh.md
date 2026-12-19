# 第 19 章 基因重复：Ohno 与亚功能化

**地位：大多数新重复基因会丢失、重复是新基因的主要来源：已验证。亚功能化是两个拷贝都被保留的主要途径：部分验证。** 基因组以很高的速率获得重复基因，大多数拷贝在几百万年内失活。幸存者被保留的原因有好几种：一个拷贝获得新功能；两个拷贝分担祖先基因的功能；额外的剂量有用；或者一个基因两种功能之间的冲突得到化解。这些情况都会发生。哪一种最常见，取决于生物、重复的类型和拷贝的年龄。

本仓库相关条目：[ddc-subfunctionalization](../../theories/ddc-subfunctionalization/THEORY.md)、[he-zhang-2005-subneofunctionalization](../../theories/he-zhang-2005-subneofunctionalization/THEORY.md)、[lynch-conery-2000-duplicate-fate](../../theories/lynch-conery-2000-duplicate-fate/THEORY.md)、[lynch-force-2000-subfunctionalization](../../theories/lynch-force-2000-subfunctionalization/THEORY.md)、[walsh-1995-neo-versus-pseudo](../../theories/walsh-1995-neo-versus-pseudo/THEORY.md)、[kondrashov-2002-purifying-both-paralogs](../../theories/kondrashov-2002-purifying-both-paralogs/THEORY.md)、[hughes-1994-gene-sharing-mdn](../../theories/hughes-1994-gene-sharing-mdn/THEORY.md)、[lynch-ohely-walsh-force-2001-establishment](../../theories/lynch-ohely-walsh-force-2001-establishment/THEORY.md)。

## 19.1 内容与历史

### 19.1.1 理论的陈述

Ohno 的著作《Evolution by Gene Duplication》把基因重复作为新基因的主要来源 [1]。在随后的经典模型中，重复基因对中的一个成员通常在数百万年内因积累有害突变而退化，另一个保持原有功能；偶尔一个拷贝获得新的适应性功能，两个都被保留 [2]。这一经典图景把额外拷贝视为冗余、不受选择 [1]。Ohno 的困境在于：额外拷贝必须达到足够高的频率，并在足够长的时间内保持不受失活损伤，才能获得赋予新功能的稀有突变；而若靠对原有功能的选择来维持它，又会限制其分化 [68]。Walsh 计算了这两种结局的概率。若无效等位基因是中性的，而选择系数为 s 的有利等位基因以无效突变 ρ 倍的速率出现，则有利等位基因先被固定的概率为 ([1 − e⁻ˢ]/[ρS] + 1)⁻¹，其中 S = 4Ne·s。摘要写道，除非 ρS ≫ 1，假基因化是很可能的结局；但在大群体中，新功能可以是预期的结局 [3]。这里 Ne 表示有效群体大小，因此假基因与新功能之间的平衡可能随群体大小而变化 [3]。图 19.6 在 s = 0.01 时计算了摘要中印出的公式。创新—扩增—分化（IAD）是一种持续选择的替代途径。重复之前，该基因带有微量的次要活性，即创新。当这一次要活性变得有价值时，选择有利于扩增，最常见的方式是增加剂量。同样的选择也有利于改进额外拷贝，这些拷贝不必保持原有功能，即分化。额外拷贝增大了突变靶标。改进之后，对其他拷贝的选择放松，它们可以成为假基因。最终，一个额外拷贝即可提供新活性。重复和扩增事件被描述为比改进性点突变常见四到八个数量级 [68]（图 19.3）。在整个生命之树中，基因重复十分普遍，但导致重复基因保留的过程尚未被充分理解 [64]。除新功能化和亚功能化之外，已提出的保留机制还包括备份补偿、剂量放大以及结构与功能纠缠 [64]。

同一著作也讨论了剂量。Ohno 认为，额外拷贝之所以重要，可以是因为它们改变了基因产物的量，而不只是因为它们后来获得新功能 [1]。Birchler 和 Veitia 把这一想法重述为基因平衡假说：大分子复合体、互作组和信号通路成员之间的化学计量差异使某些基因对剂量敏感，因此全基因组重复和小规模重复留下不同的保留基因集合 [72, 73]。Freeling 对植物基因含量的剂量解释是同一互惠关系：连接度高的基因在古四倍化后更常被保留，在串联或转座重复后较少被保留 [70, 74]。

### 19.1.2 历史与关键论文

经验起点早于 Ohno 的著作。Sturtevant 表明，*Drosophila* Bar 位点的不等交换会改变 Bar 表型 [75]。Bridges 随后表明，Bar“基因”是一次重复，而三段重复给出更极端的 Ultra-Bar 眼 [76]。Muller 确认了 Bar 重复，并把这一变化当作剂量效应和位置效应 [77]。Haldane 此前已经论证，冗余拷贝可以在突变和选择作用时庇护一个基因，而反复突变可以去掉不再使用的功能 [78, 79]。Ohno、Wolf 和 Atkin 后来用染色体数目和 DNA 含量论证，从鱼类到哺乳类的脊椎动物演化涉及基因组重复 [80]。这些论文在经典的新功能化对假基因化模型被形式化之前，确立了重复是一种有表型效应的真实突变事件。

有两条研究线索改变了重复基因演化的经典图景。Hughes 认为拷贝并不能随意变化：在四倍体蛙 *Xenopus laevis* 中，表达的重复基因受纯化选择；而且在重复使每个拷贝得以各自专门化之前，一个基因常常兼有两种功能 [4]。他把经典图景称为非功能期突变模型。基因共享，即一个基因编码具有两种功能的蛋白，表明新蛋白功能的出现并不需要先发生重复。功能上彼此不同的蛋白出现之前，通常先有一段基因共享时期；随后重复使每个子代基因得以专门化。若祖先基因并非双功能，则要么一个拷贝被沉默，要么两个拷贝都继续受纯化选择 [4]。Hughes 和 Hughes 此前已经发现，表达的 *Xenopus laevis* 重复基因在纯化选择下演化 [81]。Force 等提出了重复—退化—互补（DDC）模型：两个拷贝在不同调控元件上发生互补的退化突变，可以使两者都成为必需，于是它们在没有任何新功能的情况下被保留 [2]。DDC 预测，调控元件上的退化突变可以提高而不是降低重复基因被保留的概率，并且保留的通常机制是划分祖先功能，而不是演化出新功能 [2]。以这种方式保留两个拷贝的概率取决于基因结构、连锁、突变率和群体大小；当长期有效群体大小约为 10⁵ 或更小，特别是每个基因有两个以上可独立突变的亚功能时，这一概率可以相当可观，部分失功能突变会使它进一步提高 [5]。一种常见结局是划分祖先基因的组织特异性表达 [5]。除非有针对重复基因的选择，新重复基因被确立的概率通常不低于中性值 1/(4N) 的一半；新功能化突变常见时，它可以大得多 [6]。后来的综述对这些保留途径作了分类。Conant 和 Wolfe 把保留分为新功能化、祖先功能的再划分和剂量选择，并把 DDC 视为中性亚功能化，把摆脱适应冲突视为适应性亚功能化，把 IAD 视为可以产生新功能的剂量选择 [21]。Innan 和 Kondrashov 按重复基因早期演化中的选择方式对模型分类；每个模型预测一组不同的动态与功能性质，其术语表区分了新功能化、亚功能化、专门化和非功能化 [10]。后来的实证研究进一步明确了重复之后序列分化与功能重叠是如何展开的。2013 年，Pegueroles 等在啮齿动物中报道，重复后的演化速率加速具有时间依赖性，且只影响一个拷贝，在几乎所有情况下都是新的子代拷贝 [66]。2020 年，Kuzmin 等在 *Saccharomyces cerevisiae* 中利用单个和双重旁系同源基因缺失，将很可能具有新必需功能的重复基因与保留功能重叠（称为纠缠）的重复基因区分开来，并提出纠缠如何塑造重复基因的演化轨迹 [63]。

关于沉默和冗余的群体遗传学处理出现得更早。Watterson 推导了重复位点上基因沉默的时间 [82]。Kimura 和 King 处理了突变压力和漂变使两个重复位点之一固定有害等位基因的过程 [83]。Ohta 模拟了基因重复的演化，随后又处理了补偿性有利突变 [84]。Walsh 后来汇集了重复基因命运的群体遗传学模型 [85]。Lynch 和 Force 表明，重复基因的分歧消解可以在两个群体内部都不损失适合度的情况下产生种间基因组不相容 [86]。

## 19.2 预测

### 19.2.1 高出生率与高死亡率

重复基因应频繁产生，大多数很快丢失 [7]。Lynch 和 Conery 后来的普查把真核生物平均重复速率定为每个基因每 100 万年约 0.01，平均半衰期约为 4.0 百万年，物种之间相差约一个数量级（图 19.5） [71]。在半衰期为 4.0 百万年的指数存活曲线下，剩余比例在 400 万年时为 0.5000，在 800 万年时为 0.2500，在 1200 万年时为 0.1250（图 19.5c）。

### 19.2.2 幸存者受纯化选择

幸存的基因对应主要受纯化选择，起初也许较为宽松 [7, 8]。Lynch 和 Conery 发现，大多数重复基因在其历史早期经历一段短暂的选择放松，而存活超过几百万年的重复基因最终受到很强的纯化选择 [71]。

### 19.2.3 结局取决于结构

具有更多独立调控亚功能的基因应更常被保留（图 19.2） [2, 5]。Force 等把可独立突变的调控元件当作互补丢失可以保留两个拷贝的单位 [2]。Lynch 和 Force 发现，当长期 Ne 约为 10⁵ 或更小，特别是每个位点有两个以上可独立突变的亚功能时，靠互补突变保留的概率相当可观 [5]。

### 19.2.4 每种结局的特征

新功能化应留下不对称的速率和一个拷贝中的新功能；亚功能化应留下互补的表达；剂量分担应使每个拷贝的表达降低 [9, 10, 11]。在 IAD 下，额外拷贝应首先因提高有价值的祖先次要活性而受到青睐，随后一个拷贝应改进该活性，其余拷贝可以丢失 [68]。在摆脱适应冲突下，每个拷贝应改进祖先基因中无法在单个基因里同时优化的两种功能之一 [4, 16]。在植物中，连接度高的基因在古四倍化后应更常被保留，在串联或转座重复后应较少被保留，这一互惠关系由基因平衡所预测（图 19.4） [70]。基因转换应使年轻重复基因同质化，并在拷贝分化后减慢，因此一致演化在早期最强，独立分化在后期才成为可能 [87, 88]。

![图 19.5](../figures/ch19/fig19_5_duplicate_halflife_survival.png)

**图 19.5.** Lynch 和 Conery（2003）的重复基因半衰期与存活动力学。(a) 以百万年计的近似半衰期：人类 7.5，果蝇 3.2，线虫 1.7，拟南芥 17.3，三种真菌平均 1.0。虚线标出已发表的平均值约 4.0 百万年。(b) 每个基因每 100 万年的出生率：人类 0.009，线虫 0.016，果蝇 0.001，拟南芥 0.002，*S. cerevisiae* 0.004，*S. pombe* 0.004，*E. cuniculi* 0.030。虚线标出 0.01。(c) 半衰期为 4.0 百万年的指数存活。剩余比例在 400 万年时为 0.5000，在 800 万年时为 0.2500，在 1200 万年时为 0.1250。(d) 表 1 中以沉默位点为单位的半衰期 S_0.5：人类 0.038，线虫 0.053，果蝇 0.100，拟南芥 0.212，*S. cerevisiae* 0.023，*S. pombe* 0.016，*E. cuniculi* 0.011。图 (c) 是对已发表平均半衰期的计算示意，不是新的普查。用 [`scripts/fig19_5_duplicate_halflife_survival.py`](../scripts/fig19_5_duplicate_halflife_survival.py) 生成。

![图 19.6](../figures/ch19/fig19_6_walsh_neo_versus_pseudo.png)

**图 19.6.** Walsh（1995）中新功能先于无效等位基因被固定的概率。所绘公式是摘要中印出的公式：P = ([1 − e⁻ˢ]/[ρS] + 1)⁻¹，其中 S = 4Ne·s，s = 0.01。(a) P 对 Ne，ρ = 1e-4、1e-3、1e-2 和 1e-1。(b) 同一组曲线对 ρS；虚线标出 ρS = 1。(c) Ne = 10³、10⁴、10⁵ 和 10⁶ 时的 P。当 ρ = 1e-4 时，这四个 Ne 上的 P 分别为 0.2867、0.8008、0.9757 和 0.9975。当 ρ = 1e-3 时，P 分别为 0.8008、0.9757、0.9975 和 0.9998。(d) 假基因先被固定的互补概率。在 s = 0.01 时，印出的公式已经在若干 ρS 低于 1 的组合上给出高于 0.5 的 P，其中包括 ρ = 1e-4 且 Ne = 10⁴，此时 ρS = 0.0400，P = 0.8008。因此在这一 s 下，摘要中的文字阈值 ρS ≫ 1 与印出的公式并不等同。曲线由所引公式计算，不是经验样本。用 [`scripts/fig19_6_walsh_neo_versus_pseudo.py`](../scripts/fig19_6_walsh_neo_versus_pseudo.py) 生成。

## 19.3 支持证据

### 19.3.1 出生率与死亡率

在几个真核生物基因组中，重复基因以每个基因每 100 万年约 0.01 的速率产生；绝大多数在数百万年内失活，少数幸存者随后受到很强的纯化选择 [7]。大多数基因对在其历史早期经历一段短暂的选择放松，年龄由沉默位点分歧衡量 [7]。2000 年的那项分析报告的是数百万年内失活 [7]。后来对 7 个基因组的普查再次估计，平均重复速率约为每个基因每 100 万年 0.01，平均半衰期约为 4.0 百万年 [71]。同一论文报告，人类、果蝇和线虫的近似半衰期分别为 7.5、3.2 和 1.7 百万年，拟南芥半衰期约为 17.3 百万年，真菌平均为 1.0 百万年（图 19.5a） [71]。用该文的沉默位点时钟换算的出生率为：人类每个基因每 100 万年 0.009，*C. elegans* 0.016，*D. melanogaster* 0.001，*A. thaliana* 0.002，两种酵母均为 0.004，*E. cuniculi* 0.030（图 19.5b） [71]。Gu 等独立估计了 *Drosophila*、线虫和酵母基因组中基因重复的程度 [89]。Gao 和 Innan 估计酵母基因组中的基因重复速率很低 [90]。

### 19.3.2 两个拷贝都受纯化选择

在 26 个细菌、6 个古菌和 7 个真核生物基因组中，大多数年轻旁系同源对的 Kn/Ks ≪ 1，演化速率相近，没有显著的不对称；它们受到的选择比未重复的直系同源基因弱，但没有中性演化阶段 [8]。Kondrashov 和 Koonin 后来把显性和重复基因命运放进同一个框架 [91]。Lynch 和 Conery 2003 年的普查同样发现，存活超过几百万年的重复基因受到很强的纯化选择 [71]。

### 19.3.3 新功能

灵长类嗜酸性粒细胞阳离子蛋白基因约 3100 万年前由嗜酸性粒细胞衍生神经毒素基因重复产生，在正选择下演化，精氨酸残基迅速增加，很可能由此产生了抗病原体功能 [12]。在酵母中，全基因组重复后 95% 的加速演化只涉及基因对中的一个成员 [13]。在 *Drosophila* 的年轻重复基因中，新功能化解释了将近三分之二被保留的基因对，新功能几乎总是出现在较年轻的拷贝中 [14]。在啮齿动物中，演化速率加速只影响一个拷贝，在几乎所有情况下都是新的子代拷贝，在重复后 400 万–1200 万年间其非同义与同义替换之比平均高 5 倍，这部分源于正选择，并伴随表达分化 [66]。Näsvall 等选择了一个保持原有功能并获得低水平 TrpF 活性的 *Salmonella enterica* HisA 突变体，随后在不到 3000 代内演化出更快的生长；双功能亲本基因的表达因扩增而阶梯式增加，最高达 20 倍，后来拷贝发生了分化 [92]。Voordeckers 等重建了祖先代谢酶，发现了从混杂祖先到专门化重复基因的分子途径 [93]。

### 19.3.4 摆脱适应冲突

酵母的 *GAL1* 和 *GAL3* 来自一个双功能的祖先基因，重复使两种功能的调控得以分开 [15]。摆脱适应冲突指的是：单拷贝基因被选择去执行一种新功能，同时仍须维持其祖先功能，并因有害的多效性而受到约束。重复之后，一个拷贝可以改进新功能，另一个可以改进祖先功能 [16]。Des Marais 和 Rausher 使用了正选择检验和酶功能测定；牵牛花（*Ipomoea*）花青素途径中一个重复的二氢黄酮醇 4-还原酶基因的适应性变化，最好解释为摆脱适应冲突。他们认为这一结局可能比先前认为的更为常见 [16]。Sikosek、Chan 和 Bornberg-Bauer 认为，摆脱适应冲突来自较弱的功能权衡和突变稳健性 [94]。Hittinger 和 Carroll 的 *GAL1*/*GAL3* 例子是同一逻辑的酵母实例：一个祖先基因兼有两种功能，重复使这些功能的调控得以分开 [15]。

### 19.3.5 亚功能化与混合结局

单独的新功能化或亚功能化都不能解释酵母重复基因的蛋白互作格局或人类重复基因的表达格局；快速亚功能化之后伴随长期且显著的新功能化则可以。He 和 Zhang 把这种混合结局称为亚新功能化 [9]。在拟南芥 280 对调控基因旁系同源对中，85% 在器官之间的表达有差异，具有这种效应的比较中 45% 显示互补格局 [17]。在棉花多倍体中，40 对部分同源基因中有 10 对在胚珠中出现沉默或不等表达，有时在器官之间互为相反 [18]。在 *Saccharomyces cerevisiae* 中，单个和双重旁系同源基因缺失将很可能演化出新必需功能的基因对与保留重叠功能（称为纠缠）的基因对区分开来 [63]，而结构与功能纠缠在功能基因组学综述中被强调为重复基因的保留途径之一 [64]。Force 等把斑马鱼 *engrailed* 当作与 DDC 一致的例子 [2]。Gu、Nicolae、Lu 和 Li 从芯片数据推断重复基因之间表达的快速分化 [95]。Li、Yang 和 Gu 综述了重复基因之间的表达分化 [96]。Gu、Zhang 和 Huang 发现酵母基因重复后表达和调控分化迅速演化 [97]。Ganko、Meyers 和 Vision 发现拟南芥重复基因之间存在表达分化 [98]。Casneuf 等发现拟南芥在基因重复和基因组重复之后表达分化并非随机 [99]。

### 19.3.6 剂量

在哺乳动物中，表达的亚功能化演化缓慢，大多数年轻重复基因被下调到与单拷贝基因相当的表达水平 [11]。重复后表达降低有助于保留功能仍然相似的古老重复基因 [19]。在 *Paramecium* 中，剂量约束是对抗全基因组重复后基因丢失的主要因素 [20]。Birchler 和 Veitia 认为，基因组平衡影响基因表达、数量性状、剂量补偿、非整倍体综合征，以及部分或全基因组重复后基因的演化命运 [72, 73]。Papp、Pál 和 Hurst 发现剂量敏感性塑造了酵母基因家族的演化 [100]。Thompson、Zakon 和 Kirkpatrick 模拟了补偿性漂变以及剂量敏感重复基因的演化动态 [101]。Gu 等发现重复基因有助于酵母对无效突变的遗传稳健性 [102]。

### 19.3.7 基因转换与一致演化

Innan 综述了重复基因的群体遗传学模型，并把基因转换与假定两个拷贝独立演化的模型分开处理 [87]。Teshima 和 Innan 分析了基因转换对重复基因之间分化的影响 [88]，后来又处理了基因转换压力下的新功能化 [103]。Nei 和 Rooney 综述了多基因家族的一致演化和生灭演化 [104]。Harpak、Lan、Gao 和 Pritchard 调查了人类重复基因家族，在其中 46% 识别出转换区段；他们估计平均转换区段长度为 250 bp，并发现非等位基因转换随重复基因分化而减慢，直到序列摆脱其影响，因此转换对序列分化的平均效应较小 [105]。

## 19.4 反面证据与难点

### 19.4.1 没有单一的结局

各模型在重复基因生命的不同阶段给出不同预测，重复基因怎样被固定和保留还没有共识 [10]。每个模型预测一组不同的演化动态与功能性质，但同义与非同义分歧并不能用来区分这些模型 [10]。一个拷贝的“新”功能常常是一直存在的次要性质 [21]。Conant 和 Wolfe 同样把新功能化、祖先功能的再划分和剂量选择视为不同的保留途径，并指出单基因重复与全基因组重复后保留的基因类别不同 [21]。Hahn 综述了区分维持重复基因的演化模型的困难 [106]。Prince 和 Pickett 综述了重复基因的分化命运 [107]。Zhang 综述了基因重复驱动的演化 [108]。Taylor 和 Raes 综述了重复与分化 [109]。

### 19.4.2 在某些类群中中性亚功能化可能少见

在哺乳动物中，表达的亚功能化在年轻重复基因中很少见，可能因为串联重复共享调控元件 [11]；在 *Drosophila* 中，年轻基因对的主要结局是新功能化 [14]。因此，Lan 和 Pritchard 的哺乳动物结果直接限制了把 DDC 当作年轻串联基因对通常命运的做法 [11]。

### 19.4.3 经典模型受到挑战

Hughes 反对冗余拷贝先自由漂变、再找到新功能的观点 [4]；拷贝从早期就受纯化选择 [8]。因此，非功能期突变模型不是通向新蛋白功能的通常路径 [4]。

### 19.4.4 重复类型有影响

全基因组重复后保留的基因与小规模重复后保留的不同，所以一个模型未必两者都适用 [21, 22]。在拟南芥持续小规模重复加上三次全基因组重复的模型中，大规模与小规模重复后的基因丢失差别显著，并因功能类别而有偏。这三次全基因组重复直接造成了过去 3.5 亿年中转录因子、信号转导因子和发育基因增加量的 90% 以上 [69]。激酶、转录、蛋白结合和信号转导基因在全基因组重复后衰减缓慢，在小规模重复后衰减迅速 [69]。Freeling 认为每种重复方式都以有偏的方式保留基因，并且古四倍化后保留的基因与古老串联重复后保留的基因之间存在互惠关系。只有平衡基因驱动，即基因平衡，预测这一互惠关系 [70]。Freeling 和 Thomas 认为，基因平衡的重复与四倍化一样，会注入一组有偏的剂量敏感基因，包括转录因子和蛋白酶体核心蛋白 [74]。Conant、Birchler 和 Pires 把剂量、重复和二倍化作为相互作用的模型加以综述 [110]。

### 19.4.5 被否定或被夸大的说法

曾伴随经典模型的若干说法得不到支持。冗余拷贝并不能随意积累替换 [4, 8]。没有祖先状态、仅凭现今表达差异推断的亚功能化并未确立 [14]。单一保留模型不能同时适用于全基因组重复和小规模重复 [21, 23]。统计基因家族时不区分有功能基因、假基因和片段，会夸大功能扩张 [27]。同源性检测失败和混合注释方法可以抬高谱系特异基因的表观数目，因此孤儿基因计数本身并不是从头起源的计数 [44, 45]。

## 19.5 地位与理由

### 19.5.1 地位标签及其理由

**大多数重复基因丢失、重复是新基因的来源：已验证。亚功能化是主要途径：部分验证。** 重复基因的高出生率与高死亡率以及幸存者受纯化选择，已在许多基因组中测得 [7, 8, 23, 71]。新功能、摆脱适应冲突和互补表达的例子都有充分记录 [12, 15, 17]。亚功能化解释了许多被保留的基因对，但全基因组估计的比例因生物和方法而异；在一些类群中，新功能化和剂量分担同样常见甚至更常见 [9, 11, 14]。

### 19.5.2 什么结果会改变判断

如果大多数年轻重复基因在中性条件下长期存留，或者被保留的基因对缺乏新功能、功能分担或剂量效应的迹象，那么“大多数重复基因会丢失且幸存者受选择维持”这一已验证结论将会受到挑战。在 *Drosophila* 中，在至少一个群体中已固定或接近固定的 9 个基因重复里有 6 个显示出正选择的迹象，且很可能是由于剂量效应而有利 [67]。在 *Saccharomyces cerevisiae* 中，旁系同源基因缺失将很可能具有新必需功能的基因与保留功能重叠（称为纠缠）的基因区分开来 [63]。如果剂量效应或纠缠解释的被保留基因对多于互补退化，亚功能化“部分验证”的评级可能减弱；如果互补划分在全基因组重复和小规模重复中均占主导地位，这一评级则可能增强。跨谱系的可比全基因组划分结果可能有助于阐明这一评级是否应当改变。

## 19.6 植物、作物与葡萄

### 19.6.1 植物历史上的多倍化

种子植物和被子植物祖先中的两组古老基因重复，集中在约 3.19 亿年前和 1.92 亿年前，指向两次全基因组重复，并富集了种子和花发育的调控基因 [24]。在拟南芥中，古老多倍化之后信号转导和转录基因被优先保留，DNA 修复基因被优先丢失；最近一次事件产生的基因对中，仍保持相关表达的不到一半 [22]。尽管多倍化常被视为演化的死胡同，但不断积累的证据将多倍化与环境变化或胁迫关联起来，且全基因组重复后的保留特征可能解释更长期的演化转变以及生物复杂性的增加 [65]。Bowers 等用染色体重复事件解析被子植物基因组演化 [111]。无油樟基因组把该谱系置于所有其他现存被子植物的姐妹位置，并支持一次祖先被子植物基因组重复 [112]。千种植物转录组计划在绿色植物中恢复了反复发生的全基因组重复 [113]。Vanneste 等分析了 41 个植物基因组，发现与白垩纪—古近纪界线相关的一波成功基因组重复 [114]。Wu、Han 和 Jiao 综述了古多倍化对被子植物适应性演化的遗传贡献 [115]。Flagel 和 Wendel 综述了植物中的基因重复与演化新奇 [116]。Van de Peer、Maere 和 Meyer 综述了古老基因组重复的演化意义 [117]。

### 19.6.2 重复方式

在 141 个植物基因组中，全基因组重复产生的基因对数目随年龄呈指数下降，而串联和邻近重复随时间没有显著减少，并偏向自我防御功能（图 19.1） [23]。在拟南芥中，Maere 等把自 Ks = 5 以来产生的转录因子的约 90%、发育基因的 92%，以及激酶和信号转导基因的 99%，归因于三次全基因组重复；对许多代谢、胁迫和细胞死亡类别，大规模重复所占份额为 50–70%（图 19.4） [69]。Freeling 描述了古四倍化后保留的基因与古老串联重复后保留的基因之间的互惠关系：连接度更高的基因，包括蛋白酶体蛋白、蛋白激酶、马达蛋白和转录因子，较少作为串联或转座重复被保留，而在古四倍化后更常被保留 [70]。重复基因对籽粒品质、果实形状和开花时间等作物性状有贡献 [25]。Bekaert、Edger、Pires 和 Conant 发现拟南芥代谢网络中多倍化的两阶段消解，并伴随相对和绝对剂量约束 [118]。

### 19.6.3 葡萄

葡萄基因组没有经历近期的基因组重复，其单倍体内容来自三个祖先基因组，这种排列为许多双子叶植物所共有 [26]。与香气有关的基因家族发生了扩张 [26]。葡萄有 69 个推定有功能的萜烯合酶基因、20 个不完整基因和 63 个可能的假基因，其中 45 个密集成簇位于 18 号染色体 [27]。其芪合酶家族有 48 个基因，至少 32 个可能有功能，而大多数产芪植物只有两到五个；芪合酶和查尔酮合酶的演化都以纯化选择为主 [28]。果实颜色位点带有两个非常相似的相邻基因 *VvMYBA1* 和 *VvMYBA2*，任何一个都能调控颜色 [29]。在霞多丽中，尽管存在强烈的纯化选择，结构变异仍使七分之一的基因处于半合子状态，并在克隆谱系中以隐性杂合子形式积累 [59]。由 9 个北美野生葡萄物种构建的超级泛基因组进一步捕获了从序列到基因水平的单倍型多样性 [60]。另一份杂合品种的葡萄组装同样恢复了古六倍化结构，而没有近期全基因组重复 [119]。Dong 等推断了葡萄演化中的双重驯化和性状起源 [120]。Zhou 等分析了葡萄驯化的演化基因组学 [121]。这些古六倍化同源基因是古老的保留拷贝，不是 Lynch 和 Conery 所说的几百万年队列 [7, 26, 71]。

### 19.6.4 克隆繁殖的作物

在营养繁殖的品种中，串联基因簇中的每个拷贝都可能在某个克隆中因体细胞突变而丢失，所以克隆之间不仅序列不同，基因拷贝数也可能不同。

### 19.6.5 酵母与脊椎动物多倍化

Wolfe 和 Shields 发现，*Saccharomyces cerevisiae* 中重复基因的排列与一次古老的全基因组重复一致，来自该事件的蛋白对占全部酵母蛋白的 13% [122]。Kellis、Birren 和 Lander 提供了这次古老基因组重复的证明和演化分析 [13]。Scannell 等追踪了酵母全基因组重复后的基因丢失，发现 *S. cerevisiae*、*S. castellii* 和 *Candida glabrata* 在 20% 的位点上丢失格局不同，并且任意两个物种之间比较的单拷贝基因中有 4–7% 不是直系同源基因 [123]。Jaillon 等发现真骨鱼 *Tetraodon nigroviridis* 发生了基因组重复，并用它重建早期脊椎动物原核型 [124]。Dehal 和 Boore 发现祖先脊椎动物中有两轮全基因组重复的证据 [125]。Amores 等发现斑马鱼额外的 *hox* 基因簇，与一次鱼类基因组重复一致 [126]。Putnam 等把文昌鱼基因组放在脊索动物核型的背景下 [127]。Session 等测序了异源四倍体蛙 *Xenopus laevis* [128]。这些酵母和脊椎动物例子表明，全基因组重复可以在大多数额外拷贝丢失很久之后仍留下一套保留的同源基因 [13, 122, 125]。

## 19.7 用公开数据检验

### 19.7.1 数据

检验使用有注释的染色体水平基因组，例如植物重复基因数据库中的 141 个植物基因组 [23]，以及旁系同源对在各组织中的表达图谱 [11, 17]。

### 19.7.2 工具

可用工具包括用于划分重复方式的 DupGen_finder [23]、用于分析共线性的 MCScanX [30]、用于分析全基因组重复和 Ks 分布的 WGDI 和 wgd [31, 32]，以及用于推断基因树和重复事件的 OrthoFinder [33]。

### 19.7.3 分析

(1) 按方式划分重复基因，并把它们的数目对 Ks 作图 [23]。(2) 比较两个拷贝之间以及与单拷贝直系同源基因之间的 Kn/Ks [8]。(3) 用外类群推断祖先状态，检验表达是互补、一个拷贝增益，还是总表达降低 [11, 14]。脚本 [`scripts/ch19_duplication_figures.py`](../scripts/ch19_duplication_figures.py) 模拟 DDC 模型（图 19.2）。脚本 [`scripts/fig19_3_duplicate_fate_routes.py`](../scripts/fig19_3_duplicate_fate_routes.py) 绘制基因重复后可能保留两个拷贝的途径（图 19.3）。脚本 [`scripts/fig19_4_plant_retention_asymmetry.py`](../scripts/fig19_4_plant_retention_asymmetry.py) 绘制植物中全基因组重复与小规模重复后的保留不对称（图 19.4）。脚本 [`scripts/fig19_5_duplicate_halflife_survival.py`](../scripts/fig19_5_duplicate_halflife_survival.py) 绘制 Lynch 和 Conery 的半衰期、出生率和 4.0 百万年存活曲线（图 19.5）。脚本 [`scripts/fig19_6_walsh_neo_versus_pseudo.py`](../scripts/fig19_6_walsh_neo_versus_pseudo.py) 计算 Walsh 印出的新功能对假基因公式（图 19.6）。

### 19.7.4 什么结果会推翻理论

如果大多数年轻重复基因在中性条件下长期存活，或者被保留的基因对既没有新功能、功能分担，也没有剂量效应的迹象，这一理论就会被推翻。

## 19.8 近年新发现（2015–2026）

### 19.8.1 由非编码序列从头产生基因

在 2015 年之前，2011 年的一篇综述指出，每个演化谱系都带有缺乏可检测同源物的孤儿基因，而由非编码区发生的从头演化正与重复和重排并列出现 [35]。2012 年，Carvunis 等在 *Saccharomyces cerevisiae* 中形式化提出了原基因模型，识别出约 1900 个候选原基因，并提示由这一储备库从头产生基因可能比偶发重复更为普遍 [34]。2015 年的一篇综述概述了关于从头产生基因的竞争性假说，并指出其死亡率很高，尽管部分从头基因通过整合进基因网络而保持功能 [36]。

跨不同类群的实证研究展示了生物特异的格局。在芽殖酵母中，破坏新出现的编码序列通常对适合度没有影响，而与已确立的基因相比，过表达在适应性效应方面富集 [38]。*Saccharomyces cerevisiae* 的深度转录组学分析识别出 213 个从头起源的转录本，其中约一半与现有基因方向相反，提示很大一部分很可能与原有基因共同演化 [42]。在 13 个近缘 *Oryza* 物种中，在 *Oryza sativa* 亚种 *japonica* 中检测到至少 175 个从头开放阅读框，它们全部存在于转录组中，其中 57% 有翻译证据 [40]。在 *Arabidopsis thaliana* 中识别出 782 个从头基因，来自 84 个品系的甲基化组和转录组引出了如下假说：DNA 甲基化降低表达水平，并提高新等位基因扩散和固定的概率 [41]。在跨灵长类比较的人类新转录开放阅读框中，数据表明其存活很大程度上是随机的，而非由选择塑造 [46]。

究竟有多少谱系特异基因或孤儿基因是真正从头产生的，目前仍有争议。Weisman 等表明，一个不包含新基因产生的同源性检测失败零模型可以解释真菌和昆虫中大量谱系特异基因未检测到同源物的现象，但仍有少数无法解释 [44]。在具有多套公开注释的四个类群中，混合使用不同的基因组注释方法使表观谱系特异基因数量增加多达 15 倍，提示注释异质性是潜在假象的一个重要来源 [45]。相反，一项基于共线性将酵母、果蝇和人类基因与近缘类群进行比较的研究，在保守标准下估计，完全序列分化平均至多解释真核生物孤儿基因和分类群受限基因的三分之一 [39]。

### 19.8.2 泛基因组中个体间基因含量变异

一篇泛基因组学综述指出，单一参考基因组对许多用途而言并不充分，目前从细菌到人类的诸多物种都在构建泛基因组 [62]。在植物中，泛基因组将存在于所有个体中的核心基因与在部分个体中缺失的可变基因区分开来，而在不同植物物种中，生物胁迫和非生物胁迫相关基因普遍富集于可变基因之中 [61]。

在人类中，人类泛基因组参考联盟从遗传多样个体中构建了 47 套分相二倍体组装，相对于 GRCh38 新增了 1.19 亿个碱基对的常染色质多态序列和 1115 个基因重复 [51]。与基于 GRCh38 的流程相比，使用该人类泛基因组参考分析短读长数据使小变异发现错误减少了 34%，并使每个单倍型检测到的结构变异增加了 104% [51]。

作物和野生植物泛基因组同样记录了物种内基因有无变异和结构变异的大量存在，且各分类群具有各自特有的格局。在 *Brassica oleracea* 中，近 20% 的基因受到有无变异影响，包括被注释为抗病、开花时间、硫代葡萄糖苷代谢和维生素生物合成相关的基因 [52]。54 个 *Brachypodium distachyon* 株系的全基因组组装构建出的泛基因组包含的基因数目接近任何单个基因组的两倍；仅存在于部分株系中的基因演化更快，位置更靠近转座子，并富集于防御和发育等条件性有利功能 [54]。在 *Oryza sativa*–*Oryza rufipogon* 复合群中，66 个已组装品系揭示了 2300 万个序列变异以及广泛的编码基因有无变异 [56]。在番茄中，725 个品系的测序发现了参考基因组中缺失的 4873 个基因，并表明驯化过程中发生了大量基因丢失，且富集于抗病相关基因 [53]。在 8 个 *Brassica napus* 基因组中，超过 9.4% 的基因含有大效应突变或结构变异，而有无变异关联定位识别出了单核苷酸多态性扫描遗漏的农艺性状因果结构变异 [55]。在大豆中，结合 26 个新组装基因组与 3 个早期基因组构建的图泛基因组，实现了在 2898 个品系中对结构变异进行基因分型 [58]。在栽培葡萄中，结构变异使七分之一的霞多丽基因处于半合子状态，并界定了野生与栽培葡萄分化的离群区域，包括性别决定和果实颜色位点 [59]。在 9 个北美野生葡萄物种中，染色体水平的超级泛基因组图捕获了从序列到基因水平的单倍型变异，并识别出与耐盐性相关的位点 [60]。

## 19.9 常见错误

- 把 Ohno 式的“冗余拷贝可自由变化”当作通常的结局 [4, 8]。
- 没有祖先状态就从表达差异推断亚功能化 [14]。
- 在一个分析中混合全基因组重复和小规模重复产生的重复基因 [21, 23]。
- 统计基因家族的基因数时，不区分有功能的基因、假基因和片段 [27]。
- 把 Walsh 的文字阈值 ρS ≫ 1 读成在每个 s 下都与印出的公式等同（图 19.6） [3]。
- 把葡萄古六倍化同源基因当作 Lynch–Conery 的几百万年队列 [7, 26, 71]。
- 在没有检验基因转换的情况下推断年轻重复基因独立分化 [87, 105]。
- 在没有同源性检测或注释对照的情况下，把孤儿基因计为从头起源 [44, 45]。

## 19.10 未解决的问题

### 19.10.1 植物中被保留的重复基因有多大比例归于每种结局，这一比例如何随年龄变化？

重复基因演化模型在基因对生命的不同阶段给出不同预测，重复基因怎样被固定和保留还没有共识 [10]。在 141 个植物基因组中，全基因组重复基因的数目随年龄呈指数下降，而串联和邻近重复基因对则不然 [23]，且全基因组重复具有独特的重复基因保留特征 [65]。功能基因组学提供了检验新功能化、亚功能化、备份补偿、剂量放大和纠缠的工具 [64]。跨植物重复方式的时间分辨祖先状态比较可能有助于阐明每种结局所占比例如何随年龄变化。

### 19.10.2 一个拷贝的新功能有多常是早已存在的次要性质？

重复拷贝表面上的新功能常常是祖先基因中早已存在的次要性质 [21]。啮齿动物的子代拷贝在重复后 400 万–1200 万年间表现出加速分化 [66]，而酵母中的缺失检验将很可能具有新必需功能的基因与保留功能重叠的基因区分开来 [63]。这些观察结果本身可能不足以表明某项活性是否早于重复就已存在。将系统发育推断与重建的祖先单拷贝基因的功能测定相结合，可能有助于阐明重复有多常放大早已存在的次要活性。

### 19.10.3 为什么植物防御基因中的串联重复以稳定的速率被保留？

在 141 个植物基因组中，串联和邻近重复随年龄没有显著减少，并偏向自我防御功能 [23]。作物泛基因组也揭示了广泛的物种内基因组含量变异 [57]，且在不同植物物种中，生物胁迫和非生物胁迫基因普遍富集于可变基因之中 [61]。稳定的串联重复数目究竟反映了持续的生灭周转，还是反映了多样化胁迫位点的选择性保留，目前尚未解决；跨近缘植物物种的群体水平泛基因组比较可能有助于阐明这些动态。

### 19.10.4 葡萄萜烯合酶和芪合酶基因簇在品种和克隆之间如何变化？

葡萄带有 69 个推定有功能的萜烯合酶基因、20 个不完整基因和 63 个可能的假基因，包括 18 号染色体上 45 个基因组成的密集基因簇 [27]，以及 48 个芪合酶基因，其中至少 32 个可能有功能 [28]。结构变异使七分之一的霞多丽基因处于半合子状态并在克隆谱系中积累 [59]，而由 9 个北美野生葡萄物种构建的超级泛基因组揭示了从序列到基因水平的基因组多样性 [60]。覆盖不同品种和体细胞克隆的单倍型解析泛基因组将有助于阐明两个基因簇中拷贝数和完整基因数目如何变化。

### 19.10.5 多少孤儿基因有功能，何时变为必需？

理解从头基因和孤儿基因如何整合进原有功能并变为必需，仍然是一个未解难题 [37]。尽管死亡率很高，一些从头基因通过整合进基因网络而存留 [36]，而拮抗共同演化被提出可能是产生新必需基因的一个关键因素 [37]。现有研究指向不同方向：同源性检测失败解释了真菌和昆虫中大量谱系特异基因，但仍有少数无法解释 [44]，而酵母、果蝇和人类中基于共线性的保守比较平均将至多三分之一归因于完全分化 [39]。人类新转录开放阅读框表现出很大程度上随机的存活 [46]，而在酵母的 213 个从头转录本中，约有一半与现有基因反向重叠 [42]。跨群体和近缘物种结合表达分析、核糖体谱分析和功能扰动，可能有助于解决多少孤儿基因有功能以及必需性何时产生的问题。

### 19.10.6 保留的重复基因中，各有多少来自亚功能化、新功能化或剂量？

全基因组水平上对亚功能化比例的估计因生物和方法而异 [9, 11, 14]。在酵母和人类中，互作和表达格局符合快速亚功能化之后伴随长期新功能化的模式 [9]，而哺乳动物的年轻重复基因很少发生表达亚功能化且大多被下调 [11]，在 *Drosophila* 中将近三分之二被保留的年轻基因对经历新功能化 [14]。其他数据集使任何单一排序都变得复杂：啮齿动物子代拷贝在重复后 400 万–1200 万年间表现出 5 倍的速率加速并伴随表达分化 [66]；*Drosophila* 中已固定或接近固定的 9 个基因重复里有 6 个显示出正选择的迹象，很可能是由于剂量效应 [67]；酵母旁系同源基因缺失提示与功能纠缠有关 [63]；而全基因组重复产生了不同的保留特征 [65]。整合不同重复年龄的祖先表达、剂量和遗传互作的跨类群比较，可能有助于阐明每种结局的相对比例。

### 19.10.7 哪些基因是人类特有的，它们做什么？

人、黑猩猩、猕猴和小鼠的转录组在人和（或）黑猩猩中揭示了五千多个新的多外显子转录事件，通常几乎没有纯化选择的证据 [43]。在发育中的小鼠中表达 *ARHGAP11B* 驱动了新皮层祖细胞增殖并形成了更复杂的大脑 [47]。在放射状胶质细胞中表达的三个 *NOTCH2NL* 旁系同源基因增强了 Notch 信号转导并提供了 1q21.1 综合征断点，提示它们可能对新皮层扩张有所贡献 [48]。在人胎儿皮层中，35 个类人猿科特有的重复基因在皮层神经发生期间表现出强烈且动态的表达，而 *NOTCH2NL* 旁系同源基因通过抑制顺式 Delta/Notch 互作促进了皮层祖细胞的克隆扩增 [49]。*SRGAP2* 仅在人类中发生了三次重复（约 340 万、约 240 万和约 100 万年前），数据提示不完全重复在 200 万–300 万年前创造了一种拮抗亲本 *SRGAP2* 功能的新功能 [50]。对候选重复基因和从头位点进行系统性的功能测定，可能有助于阐明哪些人类特有基因具有生物学作用以及它们做什么。

## 图

![图 19.1](../figures/ch19/published/qiao2019_fig3.png)

**图 19.1.** 不同方式产生的重复基因对的丰度随时间的变化。a，141 个植物基因组中不同重复方式产生的基因对数目分布；因组装破碎妨碍了大共线性区段的识别而出现异常 Ks 峰的基因组未包括在内。b，每个物种最近一次 WGD 对应的拟合 Ks 峰。c–g，不同类型基因对数目（取 log10）与不同类群 WGD 基因 Ks 峰的关系，不含因组装破碎而出现异常 Ks 峰的类群。c，WGD 基因对。d，TD 基因对：转座基因对。e，PD 基因对：邻近基因对。f，TRD 基因对：转座基因对。g，DSD 基因对：分散基因对。进行了指数拟合和线性回归分析。c、f、g 中标注了指数方程；d、e 中标注了 Pearson 相关系数（r）。（原文中 TD 基因对是串联重复基因对；图注按原文翻译。）原样转载自 Qiao X, Li Q, Yin H, et al. (2019) Gene duplication and evolution in recurring polyploidization–diploidization cycles in plants. *Genome Biology* 20:38, Figure 3. https://doi.org/10.1186/s13059-019-1650-2。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 19.2](../figures/ch19/fig19_2_subfunctionalization.png)

**图 19.2.** (a) DDC 模型中新重复基因的两个拷贝都因亚功能化而被保留的概率，与每个基因独立调控亚功能数 z 的关系。退化突变一次固定一个：任一拷贝的无效突变（相对速率 1），或一个亚功能的丢失（每个亚功能的相对速率为 r，r = 0.25、1 或 4）。只有当另一个有功能的拷贝仍带有该亚功能时，丢失才会被固定。一个拷贝成为无效时基因对丢失；当每个拷贝都丢失了另一个拷贝仍带有的某个亚功能时基因对被保留。不产生新功能；每个点 20,000 对。(b) 模型说明了什么。用 [`scripts/ch19_duplication_figures.py`](../scripts/ch19_duplication_figures.py) 生成，随机种子 20261126。

![图 19.3](../figures/ch19/fig19_3_duplicate_fate_routes.png)

**图 19.3.** 基因重复后可能保留两个拷贝的途径。(a) 四条途径：经典新功能化，冗余拷贝通常丢失，只有很少情况下获得新功能 [1, 4]；创新—扩增—分化，对祖先次要活性的选择先有利于额外拷贝，随后有利于其中一个拷贝的改进 [68]；DDC 亚功能化，互补的退化丢失使两个拷贝都成为必需 [2, 5]；以及摆脱适应冲突，每个拷贝改进祖先基因中无法在单个基因里同时优化的两种功能之一 [4, 16]。(b) 后来的工作补充了三点：大多数拷贝在几百万年内丢失 [7]；幸存者往往从早期就受纯化选择 [4, 8]；快速亚功能化之后可以接着发生新功能化 [9]。用 [`scripts/fig19_3_duplicate_fate_routes.py`](../scripts/fig19_3_duplicate_fate_routes.py) 生成。

![图 19.4](../figures/ch19/fig19_4_plant_retention_asymmetry.png)

**图 19.4.** 植物中全基因组重复与小规模重复后的保留不同。(a) Maere 等（2005）把自 Ks = 5 以来产生的拟南芥基因中，归因于三次全基因组重复的份额：转录因子约 90%，发育基因 92%，激酶和信号转导基因 99% [69]。(b) 基因平衡下的互惠保留：连接度高的基因在古四倍化后更常被保留，在串联或转座重复后较少被保留 [70]。用 [`scripts/fig19_4_plant_retention_asymmetry.py`](../scripts/fig19_4_plant_retention_asymmetry.py) 生成。

![图 19.5](../figures/ch19/fig19_5_duplicate_halflife_survival.png)

**图 19.5.** Lynch 和 Conery（2003）的重复基因半衰期与存活动力学。(a) 以百万年计的近似半衰期：人类 7.5，果蝇 3.2，线虫 1.7，拟南芥 17.3，三种真菌平均 1.0。虚线标出已发表的平均值约 4.0 百万年。(b) 每个基因每 100 万年的出生率：人类 0.009，线虫 0.016，果蝇 0.001，拟南芥 0.002，*S. cerevisiae* 0.004，*S. pombe* 0.004，*E. cuniculi* 0.030。虚线标出 0.01。(c) 半衰期为 4.0 百万年的指数存活。剩余比例在 400 万年时为 0.5000，在 800 万年时为 0.2500，在 1200 万年时为 0.1250。(d) 表 1 中以沉默位点为单位的半衰期 S_0.5：人类 0.038，线虫 0.053，果蝇 0.100，拟南芥 0.212，*S. cerevisiae* 0.023，*S. pombe* 0.016，*E. cuniculi* 0.011。图 (c) 是对已发表平均半衰期的计算示意，不是新的普查。用 [`scripts/fig19_5_duplicate_halflife_survival.py`](../scripts/fig19_5_duplicate_halflife_survival.py) 生成。

![图 19.6](../figures/ch19/fig19_6_walsh_neo_versus_pseudo.png)

**图 19.6.** Walsh（1995）中新功能先于无效等位基因被固定的概率。所绘公式是摘要中印出的公式：P = ([1 − e⁻ˢ]/[ρS] + 1)⁻¹，其中 S = 4Ne·s，s = 0.01。(a) P 对 Ne，ρ = 1e-4、1e-3、1e-2 和 1e-1。(b) 同一组曲线对 ρS；虚线标出 ρS = 1。(c) Ne = 10³、10⁴、10⁵ 和 10⁶ 时的 P。当 ρ = 1e-4 时，这四个 Ne 上的 P 分别为 0.2867、0.8008、0.9757 和 0.9975。当 ρ = 1e-3 时，P 分别为 0.8008、0.9757、0.9975 和 0.9998。(d) 假基因先被固定的互补概率。在 s = 0.01 时，印出的公式已经在若干 ρS 低于 1 的组合上给出高于 0.5 的 P，其中包括 ρ = 1e-4 且 Ne = 10⁴，此时 ρS = 0.0400，P = 0.8008。因此在这一 s 下，摘要中的文字阈值 ρS ≫ 1 与印出的公式并不等同。曲线由所引公式计算，不是经验样本。用 [`scripts/fig19_6_walsh_neo_versus_pseudo.py`](../scripts/fig19_6_walsh_neo_versus_pseudo.py) 生成。

## 参考文献

1. Ohno S (1970) Evolution by Gene Duplication. *Springer, Berlin*. https://doi.org/10.1007/978-3-642-86659-3
2. Force A, Lynch M, Pickett FB, et al. (1999) Preservation of Duplicate Genes by Complementary, Degenerative Mutations. *Genetics* 151:1531-1545. https://doi.org/10.1093/genetics/151.4.1531
3. Walsh JB (1995) How often do duplicated genes evolve new functions? *Genetics* 139:421-428. https://doi.org/10.1093/genetics/139.1.421
4. Hughes AL (1994) The evolution of functionally novel proteins after gene duplication. *Proceedings of the Royal Society of London. Series B: Biological Sciences* 256:119-124. https://doi.org/10.1098/rspb.1994.0058
5. Lynch M, Force A (2000) The Probability of Duplicate Gene Preservation by Subfunctionalization. *Genetics* 154:459-473. https://doi.org/10.1093/genetics/154.1.459
6. Lynch M, O'Hely M, Walsh B, et al. (2001) The Probability of Preservation of a Newly Arisen Gene Duplicate. *Genetics* 159:1789-1804. https://doi.org/10.1093/genetics/159.4.1789
7. Lynch M, Conery JS (2000) The Evolutionary Fate and Consequences of Duplicate Genes. *Science* 290:1151-1155. https://doi.org/10.1126/science.290.5494.1151
8. Kondrashov FA, Rogozin IB, Wolf YI, et al. (2002) Selection in the evolution of gene duplications. *Genome Biology* 3:research0008.1. https://doi.org/10.1186/gb-2002-3-2-research0008
9. He X, Zhang J (2005) Rapid Subfunctionalization Accompanied by Prolonged and Substantial Neofunctionalization in Duplicate Gene Evolution. *Genetics* 169:1157-1164. https://doi.org/10.1534/genetics.104.037051
10. Innan H, Kondrashov F (2010) The evolution of gene duplications: classifying and distinguishing between models. *Nature Reviews Genetics* 11:97-108. https://doi.org/10.1038/nrg2689
11. Lan X, Pritchard JK (2016) Coregulation of tandem duplicate genes slows evolution of subfunctionalization in mammals. *Science* 352:1009-1013. https://doi.org/10.1126/science.aad8411
12. Zhang J, Rosenberg HF, Nei M (1998) Positive Darwinian selection after gene duplication in primate ribonuclease genes. *Proceedings of the National Academy of Sciences* 95:3708-3713. https://doi.org/10.1073/pnas.95.7.3708
13. Kellis M, Birren BW, Lander ES (2004) Proof and evolutionary analysis of ancient genome duplication in the yeast Saccharomyces cerevisiae. *Nature* 428:617-624. https://doi.org/10.1038/nature02424
14. Assis R, Bachtrog D (2013) Neofunctionalization of young duplicate genes in Drosophila. *Proceedings of the National Academy of Sciences* 110:17409-17414. https://doi.org/10.1073/pnas.1313759110
15. Hittinger CT, Carroll SB (2007) Gene duplication and the adaptive evolution of a classic genetic switch. *Nature* 449:677-681. https://doi.org/10.1038/nature06151
16. Des Marais DL, Rausher MD (2008) Escape from adaptive conflict after duplication in an anthocyanin pathway gene. *Nature* 454:762-765. https://doi.org/10.1038/nature07092
17. Duarte JM, Cui L, Wall PK, et al. (2006) Expression Pattern Shifts Following Duplication Indicative of Subfunctionalization and Neofunctionalization in Regulatory Genes of Arabidopsis. *Molecular Biology and Evolution* 23:469-478. https://doi.org/10.1093/molbev/msj051
18. Adams KL, Cronn R, Percifield R, et al. (2003) Genes duplicated by polyploidy show unequal contributions to the transcriptome and organ-specific reciprocal silencing. *Proceedings of the National Academy of Sciences* 100:4649-4654. https://doi.org/10.1073/pnas.0630618100
19. Qian W, Liao BY, Chang AYF, et al. (2010) Maintenance of duplicate genes and their functional redundancy by reduced expression. *Trends in Genetics* 26:425-430. https://doi.org/10.1016/j.tig.2010.07.002
20. Gout JF, Lynch M (2015) Maintenance and Loss of Duplicated Genes by Dosage Subfunctionalization. *Molecular Biology and Evolution* 32:2141-2148. https://doi.org/10.1093/molbev/msv095
21. Conant GC, Wolfe KH (2008) Turning a hobby into a job: How duplicated genes find new functions. *Nature Reviews Genetics* 9:938-950. https://doi.org/10.1038/nrg2482
22. Blanc G, Wolfe KH (2004) Functional divergence of duplicated genes formed by polyploidy during Arabidopsis evolution. *The Plant Cell* 16:1679-1691. https://doi.org/10.1105/tpc.021410
23. Qiao X, Li Q, Yin H, et al. (2019) Gene duplication and evolution in recurring polyploidization–diploidization cycles in plants. *Genome Biology* 20:38. https://doi.org/10.1186/s13059-019-1650-2
24. Jiao Y, Wickett NJ, Ayyampalayam S, et al. (2011) Ancestral polyploidy in seed plants and angiosperms. *Nature* 473:97-100. https://doi.org/10.1038/nature09916
25. Panchy N, Lehti-Shiu M, Shiu SH (2016) Evolution of Gene Duplication in Plants. *Plant Physiology* 171:2294-2316. https://doi.org/10.1104/pp.16.00523
26. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
27. Martin DM, Aubourg S, Schouwey MB, et al. (2010) Functional Annotation, Genome Organization and Phylogeny of the Grapevine (Vitis vinifera) Terpene Synthase Gene Family Based on Genome Assembly, FLcDNA Cloning, and Enzyme Assays. *BMC Plant Biology* 10:226. https://doi.org/10.1186/1471-2229-10-226
28. Parage C, Tavares R, Réty S, et al. (2012) Structural, Functional, and Evolutionary Analysis of the Unusually Large Stilbene Synthase Gene Family in Grapevine. *Plant Physiology* 160:1407-1419. https://doi.org/10.1104/pp.112.202705
29. Walker AR, Lee E, Bogs J, et al. (2007) White grapes arose through the mutation of two similar and adjacent regulatory genes. *The Plant Journal* 49:772-785. https://doi.org/10.1111/j.1365-313X.2006.02997.x
30. Wang Y, Tang H, DeBarry JD, et al. (2012) MCScanX: a toolkit for detection and evolutionary analysis of gene synteny and collinearity. *Nucleic Acids Research* 40:e49-e49. https://doi.org/10.1093/nar/gkr1293
31. Sun P, Jiao B, Yang Y, et al. (2022) WGDI: A user-friendly toolkit for evolutionary analyses of whole-genome duplications and ancestral karyotypes. *Molecular Plant* 15:1841-1851. https://doi.org/10.1016/j.molp.2022.10.018
32. Zwaenepoel A, Van de Peer Y (2019) wgd—simple command line tools for the analysis of ancient whole-genome duplications. *Bioinformatics* 35:2153-2155. https://doi.org/10.1093/bioinformatics/bty915
33. Emms DM, Kelly S (2019) OrthoFinder: phylogenetic orthology inference for comparative genomics. *Genome Biology* 20:238. https://doi.org/10.1186/s13059-019-1832-y
34. Carvunis AR, Rolland T, Wapinski I, et al. (2012) Proto-genes and de novo gene birth. *Nature* 487:370-374. https://doi.org/10.1038/nature11184
35. Tautz D, Domazet-Lošo T (2011) The evolutionary origin of orphan genes. *Nature Reviews Genetics* 12:692-702. https://doi.org/10.1038/nrg3053
36. Schlötterer C (2015) Genes from scratch – the evolutionary fate of de novo genes. *Trends in Genetics* 31:215-219. https://doi.org/10.1016/j.tig.2015.02.007
37. McLysaght A, Hurst LD (2016) Open questions in the study of de novo genes: what, how and why. *Nature Reviews Genetics* 17:567-578. https://doi.org/10.1038/nrg.2016.78
38. Vakirlis N, Acar O, Hsu B, et al. (2020) De novo emergence of adaptive membrane proteins from thymine-rich genomic sequences. *Nature Communications* 11:781. https://doi.org/10.1038/s41467-020-14500-z
39. Vakirlis N, Carvunis AR, McLysaght A (2020) Synteny-based analyses indicate that sequence divergence is not the main source of orphan genes. *eLife* 9:e53500. https://doi.org/10.7554/elife.53500
40. Zhang L, Ren Y, Yang T, et al. (2019) Rapid evolution of protein diversity by de novo origination in Oryza. *Nature Ecology & Evolution* 3:679-690. https://doi.org/10.1038/s41559-019-0822-5
41. Li ZW, Chen X, Wu Q, et al. (2016) On the Origin of De Novo Genes in Arabidopsis thaliana Populations. *Genome Biology and Evolution* 8:2190-2202. https://doi.org/10.1093/gbe/evw164
42. Blevins WR, Ruiz-Orera J, Messeguer X, et al. (2021) Uncovering de novo gene birth in yeast using deep transcriptomics. *Nature Communications* 12:604. https://doi.org/10.1038/s41467-021-20911-3
43. Ruiz-Orera J, Hernandez-Rodriguez J, Chiva C, et al. (2015) Origins of De Novo Genes in Human and Chimpanzee. *PLOS Genetics* 11:e1005721. https://doi.org/10.1371/journal.pgen.1005721
44. Weisman CM, Murray AW, Eddy SR (2020) Many, but not all, lineage-specific genes can be explained by homology detection failure. *PLOS Biology* 18:e3000862. https://doi.org/10.1371/journal.pbio.3000862
45. Weisman CM, Murray AW, Eddy SR (2022) Mixing genome annotation methods in a comparative analysis inflates the apparent number of lineage-specific genes. *Current Biology* 32:2632-2639.e2. https://doi.org/10.1016/j.cub.2022.04.085
46. Dowling D, Schmitz JF, Bornberg-Bauer E (2020) Stochastic Gain and Loss of Novel Transcribed Open Reading Frames in the Human Lineage. *Genome Biology and Evolution* 12:2183-2195. https://doi.org/10.1093/gbe/evaa194
47. Florio M, Albert M, Taverna E, et al. (2015) Human-specific gene ARHGAP11B promotes basal progenitor amplification and neocortex expansion. *Science* 347:1465-1470. https://doi.org/10.1126/science.aaa1975
48. Fiddes IT, Lodewijk GA, Mooring M, et al. (2018) Human-Specific NOTCH2NL Genes Affect Notch Signaling and Cortical Neurogenesis. *Cell* 173:1356-1369.e22. https://doi.org/10.1016/j.cell.2018.03.051
49. Suzuki IK, Gacquer D, Van Heurck R, et al. (2018) Human-Specific NOTCH2NL Genes Expand Cortical Neurogenesis through Delta/Notch Regulation. *Cell* 173:1370-1384.e16. https://doi.org/10.1016/j.cell.2018.03.067
50. Dennis MY, Nuttle X, Sudmant PH, et al. (2012) Evolution of Human-Specific Neural SRGAP2 Genes by Incomplete Segmental Duplication. *Cell* 149:912-922. https://doi.org/10.1016/j.cell.2012.03.033
51. Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
52. Golicz AA, Bayer PE, Barker GC, et al. (2016) The pangenome of an agronomically important crop plant Brassica oleracea. *Nature Communications* 7:13390. https://doi.org/10.1038/ncomms13390
53. Gao L, Gonda I, Sun H, et al. (2019) The tomato pan-genome uncovers new genes and a rare allele regulating fruit flavor. *Nature Genetics* 51:1044-1051. https://doi.org/10.1038/s41588-019-0410-2
54. Gordon SP, Contreras-Moreira B, Woods DP, et al. (2017) Extensive gene content variation in the Brachypodium distachyon pan-genome correlates with population structure. *Nature Communications* 8:2184. https://doi.org/10.1038/s41467-017-02292-8
55. Song JM, Guan Z, Hu J, et al. (2020) Eight high-quality genomes reveal pan-genome architecture and ecotype differentiation of Brassica napus. *Nature Plants* 6:34-45. https://doi.org/10.1038/s41477-019-0577-7
56. Zhao Q, Feng Q, Lu H, et al. (2018) Pan-genome analysis highlights the extent of genomic variation in cultivated and wild rice. *Nature Genetics* 50:278-284. https://doi.org/10.1038/s41588-018-0041-z
57. Della Coletta R, Qiu Y, Ou S, et al. (2021) How the pan-genome is changing crop genomics and improvement. *Genome Biology* 22:3. https://doi.org/10.1186/s13059-020-02224-8
58. Liu Y, Du H, Li P, et al. (2020) Pan-Genome of Wild and Cultivated Soybeans. *Cell* 182:162-176.e13. https://doi.org/10.1016/j.cell.2020.05.023
59. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
60. Cochetel N, Minio A, Guarracino A, et al. (2023) A super-pangenome of the North American wild grape species. *Genome Biology* 24:290. https://doi.org/10.1186/s13059-023-03133-2
61. Bayer PE, Golicz AA, Scheben A, et al. (2020) Plant pan-genomes are the new reference. *Nature Plants* 6:914-920. https://doi.org/10.1038/s41477-020-0733-0
62. Sherman RM, Salzberg SL (2020) Pan-genomics in the human genome era. *Nature Reviews Genetics* 21:243-254. https://doi.org/10.1038/s41576-020-0210-7
63. Kuzmin E, VanderSluis B, Nguyen Ba AN, et al. (2020) Exploring whole-genome duplicate gene retention with complex genetic interaction analysis. *Science* 368:eaaz5667. https://doi.org/10.1126/science.aaz5667
64. Kuzmin E, Taylor JS, Boone C (2022) Retention of duplicated genes in evolution. *Trends in Genetics* 38:59-72. https://doi.org/10.1016/j.tig.2021.06.016
65. Van de Peer Y, Mizrachi E, Marchal K (2017) The evolutionary significance of polyploidy. *Nature Reviews Genetics* 18:411-424. https://doi.org/10.1038/nrg.2017.26
66. Pegueroles C, Laurie S, Albà MM (2013) Accelerated Evolution after Gene Duplication: A Time-Dependent Process Affecting Just One Copy. *Molecular Biology and Evolution* 30:1830-1842. https://doi.org/10.1093/molbev/mst083
67. Cardoso-Moreira M, Arguello JR, Gottipati S, et al. (2016) Evidence for the fixation of gene duplications by positive selection in Drosophila. *Genome Research* 26:787-798. https://doi.org/10.1101/gr.199323.115
68. Bergthorsson U, Andersson DI, Roth JR (2007) Ohno's dilemma: Evolution of new genes under continuous selection. *Proceedings of the National Academy of Sciences* 104:17004-17009. https://doi.org/10.1073/pnas.0707158104
69. Maere S, De Bodt S, Raes J, et al. (2005) Modeling gene and genome duplications in eukaryotes. *Proceedings of the National Academy of Sciences* 102:5454-5459. https://doi.org/10.1073/pnas.0501102102
70. Freeling M (2009) Bias in Plant Gene Content Following Different Sorts of Duplication: Tandem, Whole-Genome, Segmental, or by Transposition. *Annual Review of Plant Biology* 60:433-453. https://doi.org/10.1146/annurev.arplant.043008.092122
71. Lynch M, Conery JS (2003) The evolutionary demography of duplicate genes. *Journal of Structural and Functional Genomics* 3:35-44. https://doi.org/10.1023/A:1022696612931
72. Birchler JA, Veitia RA (2007) The gene balance hypothesis: from classical genetics to modern genomics. *The Plant Cell* 19:395-402. https://doi.org/10.1105/tpc.106.049338
73. Birchler JA, Veitia RA (2012) Gene balance hypothesis: Connecting issues of dosage sensitivity across biological disciplines. *Proceedings of the National Academy of Sciences* 109:14746-14753. https://doi.org/10.1073/pnas.1207726109
74. Freeling M, Thomas BC (2006) Gene-balanced duplications, like tetraploidy, provide predictable drive to increase morphological complexity. *Genome Research* 16:805-814. https://doi.org/10.1101/gr.3681406
75. Sturtevant AH (1925) The effects of unequal crossing over at the Bar locus in Drosophila. *Genetics* 10:117-147. https://doi.org/10.1093/genetics/10.2.117
76. Bridges CB (1936) The Bar "gene" a duplication. *Science* 83:210-211. https://doi.org/10.1126/science.83.2148.210
77. Muller HJ (1936) Bar duplication. *Science* 83:528-530. https://doi.org/10.1126/science.83.2161.528.b
78. Haldane JBS (1932) The Causes of Evolution. *Longmans, Green and Co., London*.
79. Haldane JBS (1933) The part played by recurrent mutation in evolution. *The American Naturalist* 67:5-19. https://doi.org/10.1086/280465
80. Ohno S, Wolf U, Atkin NB (1968) Evolution from fish to mammals by gene duplication. *Hereditas* 59:169-187. https://doi.org/10.1111/j.1601-5223.1968.tb02169.x
81. Hughes MK, Hughes AL (1993) Evolution of duplicate genes in a tetraploid animal, Xenopus laevis. *Molecular Biology and Evolution* 10:1360-1369. https://doi.org/10.1093/oxfordjournals.molbev.a040080
82. Watterson GA (1983) On the time for gene silencing at duplicate loci. *Genetics* 105:745-766. https://doi.org/10.1093/genetics/105.3.745
83. Kimura M, King JL (1979) Fixation of a deleterious allele at one of two "duplicate" loci by mutation pressure and random drift. *Proceedings of the National Academy of Sciences* 76:2858-2861. https://doi.org/10.1073/pnas.76.6.2858
84. Ohta T (1987) Simulating evolution by gene duplication. *Genetics* 115:207-213. https://doi.org/10.1093/genetics/115.1.207
85. Walsh B (2003) Population-genetic models of the fates of duplicate genes. *Genetica* 118:279-294. https://doi.org/10.1023/A:1024194802441
86. Lynch M, Force AG (2000) The origin of interspecific genomic incompatibility via gene duplication. *The American Naturalist* 156:590-605. https://doi.org/10.1086/316992
87. Innan H (2009) Population genetic models of duplicated genes. *Genetica* 137:19-37. https://doi.org/10.1007/s10709-009-9355-1
88. Teshima KM, Innan H (2004) The effect of gene conversion on the divergence between duplicated genes. *Genetics* 166:1553-1560. https://doi.org/10.1534/genetics.166.3.1553
89. Gu Z, Cavalcanti A, Chen FC, et al. (2002) Extent of gene duplication in the genomes of Drosophila, nematode, and yeast. *Molecular Biology and Evolution* 19:256-262. https://doi.org/10.1093/oxfordjournals.molbev.a004079
90. Gao LZ, Innan H (2004) Very low gene duplication rate in the yeast genome. *Science* 306:1367-1370. https://doi.org/10.1126/science.1102033
91. Kondrashov FA, Koonin EV (2004) A common framework for understanding the origin of genetic dominance and evolutionary fates of gene duplications. *Trends in Genetics* 20:287-290. https://doi.org/10.1016/j.tig.2004.05.001
92. Näsvall J, Sun L, Roth JR, et al. (2012) Real-time evolution of new genes by innovation, amplification, and divergence. *Science* 338:384-387. https://doi.org/10.1126/science.1226521
93. Voordeckers K, Brown CA, Vanneste K, et al. (2012) Reconstruction of ancestral metabolic enzymes reveals molecular mechanisms underlying evolutionary innovation through gene duplication. *PLoS Biology* 10:e1001446. https://doi.org/10.1371/journal.pbio.1001446
94. Sikosek T, Chan HS, Bornberg-Bauer E (2012) Escape from Adaptive Conflict follows from weak functional trade-offs and mutational robustness. *Proceedings of the National Academy of Sciences* 109:14888-14893. https://doi.org/10.1073/pnas.1115620109
95. Gu Z, Nicolae D, Lu HHS, et al. (2002) Rapid divergence in expression between duplicate genes inferred from microarray data. *Trends in Genetics* 18:609-613. https://doi.org/10.1016/S0168-9525(02)02837-8
96. Li WH, Yang J, Gu X (2005) Expression divergence between duplicate genes. *Trends in Genetics* 21:602-607. https://doi.org/10.1016/j.tig.2005.08.006
97. Gu X, Zhang Z, Huang W (2005) Rapid evolution of expression and regulatory divergences after yeast gene duplication. *Proceedings of the National Academy of Sciences* 102:707-712. https://doi.org/10.1073/pnas.0409186102
98. Ganko EW, Meyers BC, Vision TJ (2007) Divergence in expression between duplicated genes in Arabidopsis. *Molecular Biology and Evolution* 24:2298-2309. https://doi.org/10.1093/molbev/msm158
99. Casneuf T, De Bodt S, Raes J, et al. (2006) Nonrandom divergence of gene expression following gene and genome duplications in the flowering plant Arabidopsis thaliana. *Genome Biology* 7:R13. https://doi.org/10.1186/gb-2006-7-2-r13
100. Papp B, Pál C, Hurst LD (2003) Dosage sensitivity and the evolution of gene families in yeast. *Nature* 424:194-197. https://doi.org/10.1038/nature01771
101. Thompson A, Zakon HH, Kirkpatrick M (2016) Compensatory drift and the evolutionary dynamics of dosage-sensitive duplicate genes. *Genetics* 202:765-774. https://doi.org/10.1534/genetics.115.178137
102. Gu Z, Steinmetz LM, Gu X, et al. (2003) Role of duplicate genes in genetic robustness against null mutations. *Nature* 421:63-66. https://doi.org/10.1038/nature01198
103. Teshima KM, Innan H (2008) Neofunctionalization of duplicated genes under the pressure of gene conversion. *Genetics* 178:1385-1398. https://doi.org/10.1534/genetics.107.082933
104. Nei M, Rooney AP (2005) Concerted and birth-and-death evolution of multigene families. *Annual Review of Genetics* 39:121-152. https://doi.org/10.1146/annurev.genet.39.073003.112240
105. Harpak A, Lan X, Gao Z, et al. (2017) Frequent nonallelic gene conversion on the human lineage and its effect on the divergence of gene duplicates. *Proceedings of the National Academy of Sciences* 114:12779-12784. https://doi.org/10.1073/pnas.1708151114
106. Hahn MW (2009) Distinguishing among evolutionary models for the maintenance of gene duplicates. *Journal of Heredity* 100:605-617. https://doi.org/10.1093/jhered/esp047
107. Prince VE, Pickett FB (2002) Splitting pairs: the diverging fates of duplicated genes. *Nature Reviews Genetics* 3:827-837. https://doi.org/10.1038/nrg928
108. Zhang J (2003) Evolution by gene duplication: an update. *Trends in Ecology & Evolution* 18:292-298. https://doi.org/10.1016/S0169-5347(03)00033-8
109. Taylor JS, Raes J (2004) Duplication and divergence: the evolution of new genes and old ideas. *Annual Review of Genetics* 38:615-643. https://doi.org/10.1146/annurev.genet.38.072902.092831
110. Conant GC, Birchler JA, Pires JC (2014) Dosage, duplication, and diploidization: clarifying the interplay of multiple models for duplicate gene evolution over time. *Current Opinion in Plant Biology* 19:91-98. https://doi.org/10.1016/j.pbi.2014.05.008
111. Bowers JE, Chapman BA, Rong J, et al. (2003) Unravelling angiosperm genome evolution by phylogenetic analysis of chromosomal duplication events. *Nature* 422:433-438. https://doi.org/10.1038/nature01521
112. Amborella Genome Project (2013) The Amborella genome and the evolution of flowering plants. *Science* 342:1241089. https://doi.org/10.1126/science.1241089
113. One Thousand Plant Transcriptomes Initiative (2019) One thousand plant transcriptomes and the phylogenomics of green plants. *Nature* 574:679-685. https://doi.org/10.1038/s41586-019-1693-2
114. Vanneste K, Baele G, Maere S, et al. (2014) Analysis of 41 plant genomes supports a wave of successful genome duplications in association with the Cretaceous–Paleogene boundary. *Genome Research* 24:1334-1347. https://doi.org/10.1101/gr.168997.113
115. Wu S, Han B, Jiao Y (2020) Genetic contribution of paleopolyploidy to adaptive evolution in angiosperms. *Molecular Plant* 13:59-71. https://doi.org/10.1016/j.molp.2019.10.012
116. Flagel LE, Wendel JF (2009) Gene duplication and evolutionary novelty in plants. *New Phytologist* 183:557-564. https://doi.org/10.1111/j.1469-8137.2009.02923.x
117. Van de Peer Y, Maere S, Meyer A (2009) The evolutionary significance of ancient genome duplications. *Nature Reviews Genetics* 10:725-732. https://doi.org/10.1038/nrg2600
118. Bekaert M, Edger PP, Pires JC, et al. (2011) Two-phase resolution of polyploidy in the Arabidopsis metabolic network gives rise to relative and absolute dosage constraints. *The Plant Cell* 23:1719-1728. https://doi.org/10.1105/tpc.110.081281
119. Velasco R, Zharkikh A, Troggio M, et al. (2007) A high quality draft consensus sequence of the genome of a heterozygous grapevine variety. *PLoS ONE* 2:e1326. https://doi.org/10.1371/journal.pone.0001326
120. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
121. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
122. Wolfe KH, Shields DC (1997) Molecular evidence for an ancient duplication of the entire yeast genome. *Nature* 387:708-713. https://doi.org/10.1038/42711
123. Scannell DR, Byrne KP, Gordon JL, et al. (2006) Multiple rounds of speciation associated with reciprocal gene loss in polyploid yeasts. *Nature* 440:341-345. https://doi.org/10.1038/nature04562
124. Jaillon O, Aury JM, Brunet F, et al. (2004) Genome duplication in the teleost fish Tetraodon nigroviridis reveals the early vertebrate proto-karyotype. *Nature* 431:946-957. https://doi.org/10.1038/nature03025
125. Dehal P, Boore JL (2005) Two rounds of whole genome duplication in the ancestral vertebrate. *PLoS Biology* 3:e314. https://doi.org/10.1371/journal.pbio.0030314
126. Amores A, Force A, Yan YL, et al. (1998) Zebrafish hox clusters and vertebrate genome evolution. *Science* 282:1711-1714. https://doi.org/10.1126/science.282.5394.1711
127. Putnam NH, Butts T, Ferrier DEK, et al. (2008) The amphioxus genome and the evolution of the chordate karyotype. *Nature* 453:1064-1071. https://doi.org/10.1038/nature06967
128. Session AM, Uno Y, Kwon T, et al. (2016) Genome evolution in the allotetraploid frog Xenopus laevis. *Nature* 538:336-343. https://doi.org/10.1038/nature19840
