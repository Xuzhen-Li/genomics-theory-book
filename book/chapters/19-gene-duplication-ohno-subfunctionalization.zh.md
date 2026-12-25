# 第 19 章 基因重复：Ohno 与亚功能化

**地位：大多数新重复基因会丢失、重复是新基因的主要来源：已验证。亚功能化是两个拷贝都被保留的主要途径：部分验证。** 基因组不断以高速率产生重复基因，但多数拷贝都在几百万年内失活。幸存者靠不同路径留存：有的拷贝获得新功能，有的与姊妹拷贝分担祖先基因的功能，有的因额外剂量而受青睐，还有的借重复解开了同一基因内两种功能的冲突。这些情形都会发生。哪一种最为常见，取决于生物类群、重复类型以及拷贝的年龄。

本仓库相关条目：[ddc-subfunctionalization](../../theories/ddc-subfunctionalization/THEORY.md)、[he-zhang-2005-subneofunctionalization](../../theories/he-zhang-2005-subneofunctionalization/THEORY.md)、[lynch-conery-2000-duplicate-fate](../../theories/lynch-conery-2000-duplicate-fate/THEORY.md)、[lynch-force-2000-subfunctionalization](../../theories/lynch-force-2000-subfunctionalization/THEORY.md)、[walsh-1995-neo-versus-pseudo](../../theories/walsh-1995-neo-versus-pseudo/THEORY.md)、[kondrashov-2002-purifying-both-paralogs](../../theories/kondrashov-2002-purifying-both-paralogs/THEORY.md)、[hughes-1994-gene-sharing-mdn](../../theories/hughes-1994-gene-sharing-mdn/THEORY.md)、[lynch-ohely-walsh-force-2001-establishment](../../theories/lynch-ohely-walsh-force-2001-establishment/THEORY.md)。

## 19.1 内容与历史

### 19.1.1 理论的陈述

Ohno 的《Evolution by Gene Duplication》把基因重复确立为新基因的主要来源 [1]。随后的经典模型认为，重复基因对中的一个成员通常在数百万年内因积累有害突变而退化，另一拷贝维持原有功能；极少数情况下，一个拷贝获得新的适应性功能，双拷贝由此共存 [2]。这一图景把额外拷贝视为不受选择的冗余 [1]。Ohno 的困境由此而生。额外拷贝既须达到足够高的频率，又须在足够长的时间内躲过失活损伤，才能等到赋予新功能的稀有突变；可若靠原有功能的选择来维持它，其分化又会受限 [68]。

Walsh 计算了这两种结局的概率。若无效等位基因为中性，而选择系数为 s 的有利等位基因以无效突变 ρ 倍的速率出现，有利等位基因先被固定的概率即为 ([1 − e^(−S)]/[ρS] + 1)⁻¹，其中 S = 4Ne·s。他在摘要中指出，除非 ρS ≫ 1，假基因化都是大概率结局；但在大群体中，新功能可以成为预期归宿 [3]。式中 Ne 表示有效群体大小，假基因与新功能之间的天平因而随群体规模而移动 [3]。图 19.6 在 s = 0.01 时计算了摘要印出的这一公式。

创新–扩增–分化（IAD）给出了一条持续受选择的替代途径。重复之前，基因已带微量次要活性，即创新。一旦该次要活性变得有价值，选择便偏好扩增，最常见的方式是增加剂量；同一选择也推动额外拷贝继续改进，而这些拷贝无需维持原有功能，即分化。额外拷贝增大了突变靶标。改进完成后，其余拷贝的选择放松，得以退化为假基因，最终单凭一个额外拷贝即可提供新活性。这一框架下，重复和扩增事件比改进性点突变常见四到八个数量级 [68]（图 19.3）。基因重复遍及整个生命之树，但促成重复基因保留的过程尚未被充分理解 [64]。除新功能化与亚功能化外，已提出的保留机制还包括备份补偿、剂量放大以及结构与功能纠缠 [64]。

同一著作也讨论了剂量。Ohno 认为，额外拷贝之所以重要，可以是因为它们改变了基因产物的量，而不只是因为日后获得新功能 [1]。Birchler 与 Veitia 把这一思路重述为基因平衡假说：大分子复合体、互作组和信号通路成员间的化学计量差异使某些基因对剂量敏感，致使全基因组重复与小规模重复留下不同的保留基因集合 [72, 73]。Freeling 对植物基因含量的剂量解释指向同一互惠关系：连接度高的基因在古四倍化后更常保留，在串联或转座重复后较少保留 [70, 74]。

### 19.1.2 历史与关键论文

经验起点早于 Ohno 的著作。Sturtevant 证实，*Drosophila* Bar 位点的不等交换会改变 Bar 表型 [75]。Bridges 随后表明，Bar“基因”是一次重复，三段重复则给出更极端的 Ultra-Bar 眼 [76]。Muller 确认了 Bar 重复，并将表型变化归入剂量效应与位置效应 [77]。更早时候，Haldane 已经论证，冗余拷贝可在突变和选择作用时庇护一个基因，而反复突变能抹去不再使用的功能 [78, 79]。Ohno、Wolf 与 Atkin 后来依据染色体数目和 DNA 含量推断，脊椎动物从鱼类到哺乳类的演化涉及基因组重复 [80]。这些论文早于经典的新功能化对假基因化模型，确立了重复是带有表型效应的真实突变事件。

两条研究脉络改写了重复基因演化的经典图景。Hughes 反对拷贝能够随意变化的设想：在四倍体蛙 *Xenopus laevis* 中，表达中的重复基因受纯化选择约束；在重复释放两个拷贝各自专门化之前，一个基因常常兼有两种功能 [4]。他把经典图景称为非功能期突变模型。单基因编码双功能蛋白的基因共享现象说明，新蛋白功能的出现无需先发生重复。功能相异的蛋白诞生之前，通常先有一段基因共享期，随后重复才让每个子代基因各自专门化；若祖先基因本非双功能，结局便是一拷贝沉默，或双拷贝继续受纯化选择 [4]。此前，Hughes 与 Hughes 已发现 *Xenopus laevis* 表达的重复基因在纯化选择下演化 [81]。

另一条脉络指向调控退化。Force 等提出重复–退化–互补（DDC）模型：两个拷贝若在不同调控元件上发生互补的退化突变，二者便都会成为必需，无需任何新功能即可同时保留 [2]。DDC 预测，调控元件上的退化突变会提高（而非降低）重复基因的保留概率，且保留的通常机制是划分祖先功能，而非演化出新功能 [2]。靠这一途径保住两个拷贝的概率取决于基因结构、连锁、突变率和群体大小；当长期有效群体大小约为 10⁵ 或更小，尤其在每个基因拥有两个以上可独立突变的亚功能时，这一概率相当可观，部分失功能突变还会进一步推高它 [5]。其常见结局是划分祖先基因的组织特异性表达 [5]。除非存在针对重复基因的选择，新重复基因被确立的概率通常不低于中性值 1/(4N) 的一半；若新功能化突变常见，这一概率会大得多 [6]。

随后的综述对这些保留途径作了分类。Conant 与 Wolfe 将保留分为新功能化、祖先功能再划分和剂量选择，并把 DDC 归为中性亚功能化，把摆脱适应冲突归为适应性亚功能化，把 IAD 归为可催生新功能的剂量选择 [21]。Innan 与 Kondrashov 按重复基因早期演化中的选择方式分类模型；每个模型预测一组不同的动态与功能性质，其术语表据此区分了新功能化、亚功能化、专门化与非功能化 [10]。实证研究进一步厘清了重复之后序列分化与功能重叠的进程。2013 年，Pegueroles 等在啮齿动物中报道，重复后的演化速率加速具有时间依赖性，且仅影响一个拷贝，在几乎所有情况下都是新的子代拷贝 [66]。2020 年，Kuzmin 等在 *Saccharomyces cerevisiae* 中借单个和双重旁系同源基因缺失，将很可能具备新必需功能的重复基因与保留功能重叠（称为纠缠）的重复基因区分开来，并提出纠缠如何塑造重复基因的演化轨迹 [63]。

群体遗传学处理出现得更早。Watterson 推导了重复位点发生基因沉默的时间 [82]。Kimura 与 King 分析了突变压力和漂变使两个重复位点之一固定有害等位基因的过程 [83]。Ohta 先模拟了基因重复的演化，随后又引入补偿性有利突变 [84]。Walsh 后来汇集了重复基因命运的群体遗传学模型 [85]。Lynch 与 Force 则证明，重复基因的分歧消解可在两个群体内部均不损失适合度的前提下，催生种间基因组不相容 [86]。

## 19.2 预测

### 19.2.1 高出生率与高死亡率

重复基因应生得快、丢得也快 [7]。Lynch 与 Conery 后来的普查把真核生物平均重复速率定为每个基因每 100 万年约 0.01，平均半衰期约 4.0 百万年，物种间相差约一个数量级（图 19.5） [71]。在半衰期为 4.0 百万年的指数存活曲线下，剩余比例在 400 万年时为 0.5000，在 800 万年时为 0.2500，在 1200 万年时为 0.1250（图 19.5c）。

### 19.2.2 幸存者受纯化选择

幸存的基因对起初承受的约束或许较松，但总体应受纯化选择维持 [7, 8]。经验普查印证了这一预期。Lynch 与 Conery 发现，大多数重复基因仅在历史早期经历短暂的选择放松，一旦存活超过几百万年，便转入很强的纯化选择 [71]。

### 19.2.3 结局取决于结构

具有更多独立调控亚功能的基因应更常被保留（图 19.2） [2, 5]。Force 等将可独立突变的调控元件视为互补丢失锁住双拷贝的基本单元 [2]。调控结构决定保留机会。Lynch 与 Force 指出，当长期 Ne 约为 10⁵ 或更小时，尤其在每个位点拥有两个以上可独立突变的亚功能时，靠互补突变保留两个拷贝的概率相当可观 [5]。

![图 19.7](../figures/ch19/fig19_7_duplicate_gene_fates_routes.png)

**图 19.7. 重复基因的演化结局。** 一个带有两个调控增强子（E1，蓝色；E2，绿色）和编码区的祖先基因，复制成两个相同的拷贝（Copy 1 和 Copy 2）。图中绘出五种结局。(a) 假基因化（无功能化），这是最常见的结局：其中一个拷贝因功能丧失突变而被沉默。(b) 新功能化：一个拷贝保留祖先功能，另一个拷贝获得新功能。(c) 按重复–退化–互补（DDC）模型发生的亚功能化：互补的退化突变分别使 Copy 1 的 E2 和 Copy 2 的 E1 失活，两个拷贝由此分担祖先的调控功能，缺一不可 [2, 5]。(d) 逃离适应性冲突（EAC）：基因重复解除同一基因两种功能之间的权衡，随后每个拷贝各自优化其中一种功能 [4, 16]。(e) 剂量保留（剂量平衡）：在提高剂量或维持蛋白复合物化学计量平衡的选择下，两个完整的拷贝都被保留 [9, 10, 11]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [2, 4, 5, 9, 10, 11, 16]。

### 19.2.4 每种结局的特征

新功能化应留下不对称的演化速率与单拷贝中的新功能，亚功能化应留下互补表达，剂量分担则压低每个拷贝的表达水平 [9, 10, 11]。在 IAD 下，额外拷贝先因提高有价值的祖先次要活性而受青睐，随后单个拷贝改进该活性，其余拷贝可以丢失 [68]。在摆脱适应冲突下，两个拷贝分别改进祖先基因中无法在单基因内同时优化的两种功能之一 [4, 16]。放到植物中，基因平衡预测了一组互惠格局：连接度高的基因在古四倍化后应更常保留，在串联或转座重复后则应较少保留（图 19.4） [70]。早期拷贝也未必各自独立。基因转换会同质化年轻重复基因，并在拷贝分化后减慢，因此一致演化在早期最强，独立分化要到后期才成为可能 [87, 88]。

## 19.3 支持证据

### 19.3.1 出生率与死亡率

高生高死已在多个真核基因组中测得。重复基因以每个基因每 100 万年约 0.01 的速率产生，绝大多数在数百万年内失活，少数幸存者随后转入很强的纯化选择 [7]。按沉默位点分歧衡量年龄，大多数基因对在其历史早期仅经历一段短暂的选择放松 [7]。这项 2000 年的分析将拷贝失活的时间尺度报告为数百万年 [7]。

后来对 7 个基因组的普查再次测得，平均重复速率约为每个基因每 100 万年 0.01，平均半衰期约 4.0 百万年 [71]。具体到类群，人类、果蝇和线虫的近似半衰期分别为 7.5、3.2 和 1.7 百万年，拟南芥约为 17.3 百万年，真菌平均为 1.0 百万年（图 19.5a） [71]。用该文的沉默位点时钟换算，每个基因每 100 万年的出生率在人类为 0.009，*C. elegans* 为 0.016，*D. melanogaster* 为 0.001，*A. thaliana* 为 0.002，两种酵母均为 0.004，*E. cuniculi* 达 0.030（图 19.5b） [71]。其他独立估算亦提供了参照。Gu 等评估了 *Drosophila*、线虫与酵母基因组中的基因重复程度 [89]，而 Gao 与 Innan 对酵母基因重复速率的估计则很低 [90]。

### 19.3.2 两个拷贝都受纯化选择

在 26 个细菌、6 个古菌和 7 个真核生物基因组中，大多数年轻旁系同源对的 Kn/Ks ≪ 1，演化速率相近，无显著不对称；它们承受的选择弱于未重复的直系同源基因，却没有中性演化阶段 [8]。年轻拷贝并非自由漂变。Kondrashov 与 Koonin 后来将显性和重复基因命运纳入同一框架 [91]。Lynch 与 Conery 2003 年的普查同样确认，存活超过几百万年的重复基因受很强的纯化选择约束 [71]。

### 19.3.3 新功能

灵长类嗜酸性粒细胞阳离子蛋白基因约 3100 万年前由嗜酸性粒细胞衍生神经毒素基因重复而来，此后在正选择下演化，精氨酸残基迅速增多，很可能由此产生了抗病原体功能 [12]。演化加速常高度不对称。在酵母中，全基因组重复后 95% 的加速演化仅涉及基因对中的一个成员 [13]；在 *Drosophila* 的年轻重复基因里，新功能化解释了近三分之二被保留的基因对，新功能几乎总是落在较年轻的拷贝上 [14]。啮齿动物同样呈现单拷贝加速，且几乎总发生在新的子代拷贝：重复后 400 万–1200 万年间，其非同义与同义替换之比平均高出 5 倍，这部分源于正选择，并伴随表达分化 [66]。

实验演化与祖先重建直接捕捉了这一进程。Näsvall 等筛选出一个保持原有功能并兼带低水平 TrpF 活性的 *Salmonella enterica* HisA 突变体，在不到 3000 代内演化出更快的生长；双功能亲本基因先借扩增实现最高达 20 倍的阶梯式表达上调，随后各拷贝走向分化 [92]。Voordeckers 等重建祖先代谢酶，同样找出了从混杂祖先到专门化重复基因的分子途径 [93]。

### 19.3.4 摆脱适应冲突

酵母的 *GAL1* 和 *GAL3* 源自同一个双功能祖先基因，重复使两种功能的调控得以分开 [15]。摆脱适应冲突刻画的正是这类僵局：单拷贝基因被选择去执行新功能，同时仍须维持祖先功能，因而受制于有害多效性；重复之后，一个拷贝可改进新功能，另一个可改进祖先功能 [16]。Des Marais 与 Rausher 结合正选择检验和酶功能测定，发现牵牛花（*Ipomoea*）花青素途径中一个重复的二氢黄酮醇 4-还原酶基因的适应性变化最契合摆脱适应冲突，并判断这一结局可能比过去认为的更为常见 [16]。理论模拟指向相似条件。Sikosek、Chan 与 Bornberg-Bauer 论证，较弱的功能权衡与突变稳健性共同促成了摆脱适应冲突 [94]。Hittinger 与 Carroll 的 *GAL1*/*GAL3* 研究，则给出了同一逻辑在酵母中的直接实例：祖先基因兼任两职，重复随后分开二者的调控 [15]。

### 19.3.5 亚功能化与混合结局

单独的新功能化或亚功能化都无法解释酵母重复基因的蛋白互作格局或人类重复基因的表达格局；快速亚功能化衔接长期且显著的新功能化却能拟合观测，He 与 Zhang 把这种混合结局称为亚新功能化 [9]。植物中亦不乏互补表达的记录。拟南芥 280 对调控基因旁系同源对里，85% 存在器官间表达差异，具有该效应的比较中 45% 显示互补格局 [17]；多倍体棉花的 40 对部分同源基因中，有 10 对在胚珠出现沉默或不等表达，部分在器官间互为相反 [18]。在 *Saccharomyces cerevisiae* 中，单个与双重旁系同源基因缺失将很可能演化出新必需功能的基因对，与保留重叠功能（称为纠缠）的基因对区分开来 [63]；功能基因组学综述亦将结构与功能纠缠强调为重复基因的保留途径之一 [64]。早在提出 DDC 时，Force 等已把斑马鱼 *engrailed* 当作与模型一致的例证 [2]。

表达分化在重复后往往迅速展开。Gu、Nicolae、Lu 与 Li 依据芯片数据推断出重复基因间快速的表达分化 [95]，Li、Yang 与 Gu 随后综述了这一主题 [96]。在酵母中，Gu、Zhang 与 Huang 证实表达与调控分化在基因重复后快速演化 [97]。在拟南芥里，Ganko、Meyers 与 Vision 观察到重复基因间的表达分化 [98]，Casneuf 等则发现，无论基因重复还是基因组重复，随后的表达分化皆非随机 [99]。

### 19.3.6 剂量

在哺乳动物中，表达亚功能化演化缓慢，多数年轻重复基因反而被下调到与单拷贝基因相当的表达水平 [11]。重复后的表达降低，同样有助于留住功能依旧相似的古老重复基因 [19]。在 *Paramecium* 中，剂量约束更是对抗全基因组重复后基因丢失的主要因素 [20]。剂量敏感性广泛塑造基因组演化。Birchler 与 Veitia 论证，基因组平衡影响基因表达、数量性状、剂量补偿、非整倍体综合征，以及部分或全基因组重复后基因的演化命运 [72, 73]。酵母数据提供了多维佐证：Papp、Pál 与 Hurst 证实剂量敏感性塑造了酵母基因家族的演化 [100]，Thompson、Zakon 与 Kirkpatrick 模拟了补偿性漂变及剂量敏感重复基因的演化动态 [101]，Gu 等则发现重复基因增强了酵母对无效突变的遗传稳健性 [102]。

### 19.3.7 基因转换与一致演化

Innan 综述重复基因的群体遗传学模型时，特意把基因转换与假定双拷贝独立演化的模型分列处理 [87]。Teshima 与 Innan 先分析了基因转换对重复基因分化的影响 [88]，继而处理了基因转换压力下的新功能化 [103]。在多基因家族尺度上，Nei 与 Rooney 综述了一致演化与生灭演化 [104]。人类基因组给出了直接度量。Harpak、Lan、Gao 与 Pritchard 调查人类重复基因家族，在其中 46% 识别出转换区段，估算平均长度为 250 bp；非等位基因转换随重复基因分化而减慢，直至序列摆脱其影响，因而转换对序列分化的平均效应偏小 [105]。

## 19.4 反面证据与难点

### 19.4.1 没有单一的结局

各模型在重复基因生命的不同阶段给出不同预测，重复基因如何固定和保留至今尚无共识 [10]。尽管每个模型预测一组不同的演化动态与功能性质，同义与非同义分歧本身却不足以将它们区分开来 [10]。所谓新功能也常有前身。一个拷贝显现的“新”功能，往往是一直存在的次要性质 [21]。Conant 与 Wolfe 同样将新功能化、祖先功能再划分和剂量选择视作不同的保留途径，并指出单基因重复与全基因组重复后保留的基因类别有别 [21]。此后，Hahn 剖析了区分维持重复基因各演化模型的困难 [106]；Prince 与 Pickett 综述了重复基因的分化命运 [107]；Zhang 梳理了基因重复驱动的演化 [108]；Taylor 与 Raes 也从重复与分化的关系作了系统评述 [109]。

### 19.4.2 在某些类群中中性亚功能化可能少见

在哺乳动物的年轻重复基因中，表达亚功能化很少见，可能源于串联重复共享调控元件 [11]；在 *Drosophila* 中，年轻基因对的主流结局则是新功能化 [14]。中性亚功能化远非通例。Lan 与 Pritchard 的哺乳动物结果直接限制了把 DDC 当作年轻串联基因对常规命运的做法 [11]。

### 19.4.3 经典模型受到挑战

Hughes 反驳了冗余拷贝先自由漂变、再找到新功能的设想 [4]。拷贝从早期就受纯化选择 [8]。非功能期突变模型因此不是通向新蛋白功能的通常路径 [4]。

### 19.4.4 重复类型有影响

全基因组重复后保留的基因与小规模重复后保留的差异显著，单一模型未必兼顾两者 [21, 22]。在拟南芥持续小规模重复加上三次全基因组重复的模型中，大规模与小规模重复后的基因丢失差别显著，且因功能类别而有偏；过去 3.5 亿年中转录因子、信号转导因子和发育基因增量的 90% 以上，直接来自这三次全基因组重复 [69]。具体而言，激酶、转录、蛋白结合和信号转导基因在全基因组重复后衰减缓慢，在小规模重复后衰减迅速 [69]。保留偏倚呈互惠格局。Freeling 指出，每种重复方式都带有保留偏倚，古四倍化后保留的基因与古老串联重复后保留的基因构成互惠关系，而唯有平衡基因驱动（即基因平衡）预测这一关系 [70]。Freeling 与 Thomas 进一步认为，基因平衡的重复与四倍化一样，会注入一组有偏的剂量敏感基因，包括转录因子和蛋白酶体核心蛋白 [74]。Conant、Birchler 与 Pires 随后把剂量、重复和二倍化作为相互作用的模型加以综述 [110]。

### 19.4.5 被否定或被夸大的说法

伴随经典模型的若干旧说已得不到支持。冗余拷贝并不能随意积累替换 [4, 8]。没有祖先状态、仅凭现今表达差异推断的亚功能化并未确立 [14]。单一保留模型无法同时适用于全基因组重复和小规模重复 [21, 23]。统计基因家族时不区分有功能基因、假基因和片段，会夸大功能扩张 [27]。同样，同源性检测失败和混用注释方法都能抬高谱系特异基因的表观数目，孤儿基因计数本身不能等同于从头起源计数 [44, 45]。

## 19.5 地位与理由

### 19.5.1 地位标签及其理由

**大多数重复基因丢失、重复是新基因的来源：已验证。亚功能化是主要途径：部分验证。** 两项结论的证据厚度并不对等。重复基因的高出生率与高死亡率，以及幸存者受纯化选择约束，已在许多基因组中反复测得 [7, 8, 23, 71]。新功能、摆脱适应冲突与互补表达各自拥有充分记录 [12, 15, 17]。亚功能化虽能解释大批保留基因对，但全基因组估计比例因生物和方法而异；在部分类群中，新功能化和剂量分担同样常见甚至更常见 [9, 11, 14]。

### 19.5.2 什么结果会改变判断

若大多数年轻重复基因在中性条件下长期存留，或被保留的基因对缺乏新功能、功能分担或剂量效应的迹象，“大多数重复基因会丢失且幸存者受选择维持”这一已验证判断就会受到挑战。实证数据也在考验亚功能化的权重。在 *Drosophila* 中，至少在一个群体内已固定或接近固定的 9 个基因重复里有 6 个显露正选择迹象，很可能源于剂量效应 [67]；在 *Saccharomyces cerevisiae* 中，旁系同源基因缺失将很可能具有新必需功能的基因与保留功能重叠（称为纠缠）的基因区分开来 [63]。如果剂量效应或纠缠解释的被保留基因对多于互补退化，亚功能化“部分验证”的评级就会减弱；如果互补划分在全基因组重复和小规模重复中均占主导，这一评级则会增强。跨谱系的可比全基因组划分结果，最终将检验这一评级是否应当调整。

## 19.6 植物、作物与葡萄

### 19.6.1 植物历史上的多倍化

种子植物与被子植物祖先中的两组古老基因重复分别集中在约 3.19 亿年前和 1.92 亿年前，指向两次全基因组重复，并富集种子和花发育的调控基因 [24]。在拟南芥中，古老多倍化后信号转导与转录基因获优先保留，DNA 修复基因被优先丢失；最近一次事件产生的基因对里，仍保持相关表达的已不到一半 [22]。多倍化常被视作演化死胡同。但不断积累的证据将其与环境变化或胁迫关联起来，且全基因组重复后的保留特征或许正解释着更长期的演化转变及生物复杂性的增加 [65]。

Bowers 等用染色体重复事件解析了被子植物基因组演化 [111]。无油樟基因组将该谱系置于所有其他现存被子植物的姐妹位置，并支持一次祖先被子植物基因组重复 [112]。千种植物转录组计划则在绿色植物中恢复了反复发生的全基因组重复 [113]。多倍化甚至在时间上聚集成波。Vanneste 等分析 41 个植物基因组，发现一波与白垩纪–古近纪界线相关的成功基因组重复 [114]。围绕这些古老事件的长期效应，Wu、Han 与 Jiao 综述了古多倍化对被子植物适应性演化的遗传贡献 [115]，Flagel 与 Wendel 综述了植物中的基因重复与演化新奇 [116]，Van de Peer、Maere 与 Meyer 则综述了古老基因组重复的演化意义 [117]。

### 19.6.2 重复方式

在 141 个植物基因组中，全基因组重复产生的基因对数目随年龄呈指数下降，串联和邻近重复随时间却未见显著减少，并偏向自我防御功能（图 19.1） [23]。在拟南芥中，Maere 等将自 Ks = 5 以来产生的约 90% 转录因子、92% 发育基因，以及 99% 激酶和信号转导基因，归因于三次全基因组重复；对许多代谢、胁迫与细胞死亡类别，大规模重复所占份额则为 50–70%（图 19.4） [69]。保留格局呈现互惠不对称。Freeling 指出，蛋白酶体蛋白、蛋白激酶、马达蛋白与转录因子等高连接度基因较少作为串联或转座重复被保留，却在古四倍化后更常留存 [70]。在作物层面，重复基因已对籽粒品质、果实形状与开花时间等农艺性状有贡献 [25]。Bekaert、Edger、Pires 与 Conant 还发现拟南芥代谢网络经历多倍化后的两阶段消解，其间伴随相对和绝对剂量约束 [118]。

### 19.6.3 葡萄

葡萄基因组没有经历近期的基因组重复，其单倍体内容来自三个祖先基因组，这一构型为许多双子叶植物共有 [26]。香气相关基因家族随之扩张 [26]。葡萄拥有 69 个推定有功能的萜烯合酶基因、20 个不完整基因和 63 个可能的假基因，其中 45 个密集成簇位于 18 号染色体 [27]。其芪合酶家族含 48 个基因，至少 32 个可能有功能，而大多数产芪植物只有两到五个；芪合酶与查尔酮合酶的演化均以纯化选择为主 [28]。果实颜色位点带有两个高度相似的相邻基因 *VvMYBA1* 和 *VvMYBA2*，任一拷贝都能调控颜色 [29]。

在霞多丽中，尽管存在强烈的纯化选择，结构变异仍使七分之一的基因处于半合子状态，并在克隆谱系中以隐性杂合子形式积累 [59]。由 9 个北美野生葡萄物种构建的超级泛基因组，则在序列到基因水平上捕获了丰富的单倍型多样性 [60]。另一份杂合品种的葡萄组装同样恢复了古六倍化结构，未见近期全基因组重复 [119]。Dong 等推断了葡萄演化中的双重驯化与性状起源 [120]，Zhou 等分析了葡萄驯化的演化基因组学 [121]。时间尺度不容混淆。这些古六倍化同源基因属于古老的保留拷贝，不同于 Lynch 与 Conery 所说的几百万年队列 [7, 26, 71]。

### 19.6.4 克隆繁殖的作物

体细胞突变会删去串联簇里的个别拷贝。在营养繁殖的品种中，串联基因簇中的每个拷贝都可能在某个克隆中因此丢失，克隆之间因而不仅序列不同，基因拷贝数也可能不同。

### 19.6.5 酵母与脊椎动物多倍化

Wolfe 与 Shields 发现，*Saccharomyces cerevisiae* 中重复基因的排布与一次古老的全基因组重复一致，来自该事件的蛋白对占全部酵母蛋白的 13% [122]。Kellis、Birren 与 Lander 随后提供了这次古老基因组重复的直接证据与演化分析 [13]。随后的基因丢失因谱系而异。Scannell 等追踪酵母全基因组重复后的丢失格局，发现 *S. cerevisiae*、*S. castellii* 和 *Candida glabrata* 在 20% 的位点上丢失不同，且任意两个物种间比较的单拷贝基因中有 4–7% 并非直系同源基因 [123]。

Jaillon 等在真骨鱼 *Tetraodon nigroviridis* 中发现基因组重复，并借此重建了早期脊椎动物原核型 [124]；Dehal 与 Boore 在祖先脊椎动物中确证了两轮全基因组重复的证据 [125]。发育基因簇印证了这一历史。Amores 等在斑马鱼中鉴定出额外的 *hox* 基因簇，与一次鱼类基因组重复相符 [126]；Putnam 等将文昌鱼基因组放进脊索动物核型背景中加以解析 [127]。两栖类同样提供了参照，Session 等测序了异源四倍体蛙 *Xenopus laevis* [128]。这些酵母与脊椎动物案例说明，即使绝大多数额外拷贝早已丢失，全基因组重复仍能留下一批保留的同源基因 [13, 122, 125]。

## 19.7 用公开数据检验

### 19.7.1 数据

检验取用有注释的染色体水平基因组（例如植物重复基因数据库中的 141 个植物基因组 [23]），以及旁系同源对在各组织中的表达图谱 [11, 17]。两类公开数据构成检验基础。

### 19.7.2 工具

划分重复方式可用 DupGen_finder [23]。共线性用 MCScanX [30]。若要分析全基因组重复和 Ks 分布，常用 WGDI 与 wgd [31, 32]；推断基因树和重复事件则可用 OrthoFinder [33]。

### 19.7.3 分析

具体分析分三步进行。(1) 按方式划分重复基因，并把它们的数目对 Ks 作图 [23]。(2) 比较两个拷贝之间以及与单拷贝直系同源基因之间的 Kn/Ks [8]。(3) 用外类群推断祖先状态，检验表达属于互补划分、一个拷贝增益，还是总表达降低 [11, 14]。

脚本 [`scripts/ch19_duplication_figures.py`](../scripts/ch19_duplication_figures.py) 模拟 DDC 模型（图 19.2）；[`scripts/fig19_3_duplicate_fate_routes.py`](../scripts/fig19_3_duplicate_fate_routes.py) 绘制基因重复后可能保留两个拷贝的途径（图 19.3）；[`scripts/fig19_4_plant_retention_asymmetry.py`](../scripts/fig19_4_plant_retention_asymmetry.py) 绘制植物全基因组重复与小规模重复后的保留不对称（图 19.4）；[`scripts/fig19_5_duplicate_halflife_survival.py`](../scripts/fig19_5_duplicate_halflife_survival.py) 绘制 Lynch 和 Conery 的半衰期、出生率及 4.0 百万年存活曲线（图 19.5）；[`scripts/fig19_6_walsh_neo_versus_pseudo.py`](../scripts/fig19_6_walsh_neo_versus_pseudo.py) 计算 Walsh 印出的新功能对假基因公式（图 19.6）。以上脚本复现了本章的定量图示。

### 19.7.4 什么结果会推翻理论

如果大多数年轻重复基因在中性条件下长期存活，或者被保留的基因对既没有新功能、功能分担，也没有剂量效应的迹象，这一理论就会被推翻。证伪条件清晰直接。

## 19.8 近年新发现（2015–2026）

### 19.8.1 由非编码序列从头产生基因

新基因未必都来自重复。早在 2015 年之前，2011 年的一篇综述便指出，每个演化谱系都带有缺乏可检测同源物的孤儿基因，而由非编码区发生的从头演化正与重复和重排并列 [35]。2012 年，Carvunis 等在 *Saccharomyces cerevisiae* 中形式化提出原基因模型，识别出约 1900 个候选原基因，并提示经由这一储备库从头产生基因可能比偶发重复更为普遍 [34]。2015 年的一篇综述概述了从头产生基因的竞争性假说，指出其死亡率很高，尽管部分从头基因靠整合进基因网络而保持功能 [36]。

跨类群的格局各有不同。在芽殖酵母中，破坏新出现的编码序列通常不影响适合度，而与已确立的基因相比，过表达在适应性效应上更富集 [38]。*Saccharomyces cerevisiae* 的深度转录组学分析识别出 213 个从头起源转录本，其中约一半与现有基因方向相反，提示很大一部分很可能与原有基因共同演化 [42]。在 13 个近缘 *Oryza* 物种中，*Oryza sativa* 亚种 *japonica* 检测到至少 175 个从头开放阅读框，它们全部存在于转录组中，其中 57% 有翻译证据 [40]。在 *Arabidopsis thaliana* 中识别出 782 个从头基因，来自 84 个品系的甲基化组和转录组引出如下假说：DNA 甲基化降低表达水平，并提高新等位基因扩散和固定的概率 [41]。在跨灵长类比较的人类新转录开放阅读框中，数据则表明其存活很大程度上是随机的，而非由选择塑造 [46]。

究竟有多少谱系特异基因或孤儿基因真正从头产生，目前仍有争议。Weisman 等表明，一个不含新基因产生的同源性检测失败零模型，足以解释真菌和昆虫中大量谱系特异基因未检测到同源物的现象，但仍有少数无法解释 [44]。注释差异同样会制造假象。在具有多套公开注释的四个类群中，混合使用不同基因组注释方法使表观谱系特异基因数量增加多达 15 倍 [45]。相反，一项基于共线性将酵母、果蝇和人类基因与近缘类群比较的研究，按保守标准估计，完全序列分化平均至多解释真核生物孤儿基因和分类群受限基因的三分之一 [39]。

### 19.8.2 泛基因组中个体间基因含量变异

单一参考基因组对许多用途而言并不充分，目前从细菌到人类的诸多物种都在构建泛基因组 [62]。植物泛基因组尤其凸显了基因含量差异。这类图谱把存在于所有个体的核心基因与在部分个体缺失的可变基因区分开来；在不同植物物种中，生物胁迫和非生物胁迫相关基因普遍富集于可变基因之中 [61]。

人类泛基因组参考联盟从遗传多样个体中构建了 47 套分相二倍体组装，相对于 GRCh38 新增了 1.19 亿个碱基对的常染色质多态序列和 1115 个基因重复 [51]。变异检出精度随之大幅改善。与基于 GRCh38 的流程相比，使用该人类泛基因组参考分析短读长数据使小变异发现错误减少了 34%，并使每个单倍型检出的结构变异增加了 104% [51]。

作物和野生植物泛基因组同样记录了大量种内基因有无变异和结构变异，各分类群各有格局。在 *Brassica oleracea* 中，近 20% 的基因受有无变异影响，涵盖被注释为抗病、开花时间、硫代葡萄糖苷代谢和维生素生物合成相关的基因 [52]。54 个 *Brachypodium distachyon* 株系的全基因组组装构建出泛基因组，其基因总数接近任意单个基因组的两倍；仅见于部分株系的基因演化更快，位置更靠近转座子，并富集于防御和发育等条件性有利功能 [54]。水稻与番茄的样本规模更大。在 *Oryza sativa*–*Oryza rufipogon* 复合群中，66 个已组装品系揭示了 2300 万个序列变异与广泛的编码基因有无变异 [56]；在番茄中，725 个品系的测序发现了参考基因组缺失的 4873 个基因，并表明驯化过程中发生了大量基因丢失，且富集于抗病相关基因 [53]。

在 8 个 *Brassica napus* 基因组中，超过 9.4% 的基因含有大效应突变或结构变异，有无变异关联定位识别出了单核苷酸多态性扫描遗漏的农艺性状因果结构变异 [55]。在大豆中，结合 26 个新组装基因组与 3 个早期基因组构建的图泛基因组，实现了在 2898 个品系中对结构变异进行基因分型 [58]。葡萄属呈现出类似的单倍型分化。在栽培葡萄中，结构变异使七分之一的霞多丽基因处于半合子状态，并界定了野生与栽培葡萄分化的离群区域，包括性别决定和果实颜色位点 [59]；在 9 个北美野生葡萄物种中，染色体水平的超级泛基因组图捕获了从序列到基因水平的单倍型变异，并识别出与耐盐性相关的位点 [60]。

## 19.9 常见错误

重复基因分析中，模型假设错位最为常见。最典型的误区，是把 Ohno 式“冗余拷贝可自由变化”当作通常结局 [4, 8]，或是在没有祖先状态时就凭现今表达差异推断亚功能化 [14]。如果在同一分析里混合全基因组重复和小规模重复产生的重复基因，截然不同的保留规律便会彼此掩盖 [21, 23]。统计基因家族规模时，若不区分有功能基因、假基因和片段，功能扩张的幅度也会被人为夸大 [27]。

群体遗传学参数与时间尺度同样容易用错。套用 Walsh 公式时，切勿把选择系数 s 与标度后的量 S = 4 Ne s 混为一谈（图 19.6） [3]。放到葡萄里，把古六倍化同源基因当作 Lynch–Conery 所说的几百万年队列，便混淆了完全不同的演化时间尺度 [7, 26, 71]。此外，在没有检验基因转换的前提下推断年轻重复基因独立分化 [87, 105]，或在缺少同源性检测和注释对照的情况下把孤儿基因计为从头起源 [44, 45]，所得结论都站不住脚。

## 19.10 未解决的问题

### 19.10.1 植物中被保留的重复基因有多大比例归于每种结局，这一比例如何随年龄变化？

重复基因演化模型在基因对生命的不同阶段给出不同预测，重复基因如何固定和保留尚无共识 [10]。植物数据凸显了这一缺口。在 141 个植物基因组中，全基因组重复基因数目随年龄呈指数下降，串联和邻近重复基因对却并非如此 [23]，且全基因组重复具有独特的保留特征 [65]。功能基因组学已提供了检验新功能化、亚功能化、备份补偿、剂量放大和纠缠的工具 [64]。借助跨植物重复方式的时间分辨祖先状态比较，或许能逐一测定各结局比例随年龄的演变。

### 19.10.2 一个拷贝的新功能有多常是早已存在的次要性质？

重复拷贝表面上的新功能，常常是祖先基因中早已存在的次要性质 [21]。啮齿动物子代拷贝在重复后 400 万–1200 万年间表现出加速分化 [66]，酵母中的缺失检验则将很可能具新必需功能的基因与保留功能重叠的基因区分开来 [63]。单靠这些现象仍不够。它们无法直接说明某项活性究竟产生于重复之前还是之后；把系统发育推断同重建祖先单拷贝基因的功能测定结合起来，才有望量出重复放大既有次要活性的真实频率。

### 19.10.3 为什么植物防御基因中的串联重复以稳定的速率被保留？

在 141 个植物基因组中，串联和邻近重复随年龄没有显著减少，并偏向自我防御功能 [23]。作物泛基因组也揭示了广泛的种内基因组含量变异 [57]，而在不同植物物种里，生物胁迫与非生物胁迫基因普遍富集于可变基因之中 [61]。这一稳态背后存在两种可能。稳定的串联重复数目究竟源于持续的生灭周转，还是源于多样化胁迫位点上的选择性保留，目前尚未解决；跨近缘植物物种的群体水平泛基因组比较，是拆解这一动态的直接途径。

### 19.10.4 葡萄萜烯合酶和芪合酶基因簇在品种和克隆之间如何变化？

葡萄带有 69 个推定有功能的萜烯合酶基因、20 个不完整基因和 63 个可能的假基因，包括 18 号染色体上 45 个基因组成的密集基因簇 [27]，以及 48 个芪合酶基因，其中至少 32 个可能有功能 [28]。现有研究已见端倪：结构变异使七分之一的霞多丽基因处于半合子状态并在克隆谱系中积累 [59]，由 9 个北美野生葡萄物种构建的超级泛基因组也揭示了从序列到基因水平的基因组多样性 [60]。但两大家族的种内动态仍属空白。覆盖不同品种与体细胞克隆的单倍型解析泛基因组，将能直接测定两个基因簇中拷贝数与完整基因数目的变化。

### 19.10.5 多少孤儿基因有功能，何时变为必需？

理解从头基因和孤儿基因如何整合进原有功能并变为必需，至今仍是未解难题 [37]。尽管死亡率很高，一些从头基因仍借整合进基因网络而存留 [36]，拮抗共同演化亦被视作催生新必需基因的潜在关键因素 [37]。现有估计彼此拉扯。同源性检测失败解释了真菌和昆虫中大量谱系特异基因，却留有少数例外 [44]；酵母、果蝇与人类基于共线性的保守比较，平均将至多三分之一归因于完全分化 [39]。人类新转录开放阅读框表现出很大程度上随机的存活 [46]，酵母 213 个从头转录本中则约有一半与现有基因反向重叠 [42]。跨群体和近缘物种联用表达分析、核糖体谱分析与功能扰动，才能定量界定有功能孤儿基因的占比及其必需性确立的时机。

### 19.10.6 保留的重复基因中，各有多少来自亚功能化、新功能化或剂量？

全基因组水平上对亚功能化比例的估计，因生物与方法而异 [9, 11, 14]。在酵母和人类中，互作和表达格局符合快速亚功能化衔接长期新功能化的模式 [9]；哺乳动物年轻重复基因却很少发生表达亚功能化，且大多被下调 [11]；在 *Drosophila* 中，将近三分之二被保留的年轻基因对经历新功能化 [14]。更多实证数据打乱了单一排序。啮齿动物子代拷贝在重复后 400 万–1200 万年间表现出 5 倍速率加速并伴随表达分化 [66]；*Drosophila* 中已固定或接近固定的 9 个基因重复里有 6 个显示正选择迹象，很可能源于剂量效应 [67]；酵母旁系同源基因缺失指向功能纠缠 [63]；全基因组重复则留下不同的保留特征 [65]。唯有在跨类群比较中整合不同重复年龄的祖先表达、剂量和遗传互作，才能测清每种结局的相对份额。

### 19.10.7 哪些基因是人类特有的，它们做什么？

人、黑猩猩、猕猴和小鼠的转录组在人和（或）黑猩猩中揭示了五千多个新的多外显子转录事件，通常几乎没有纯化选择证据 [43]。少数重复基因的神经发育效应已相当具体。在发育中的小鼠内表达 *ARHGAP11B*，驱动了新皮层祖细胞增殖并形成更复杂的大脑 [47]；在放射状胶质细胞中表达的三个 *NOTCH2NL* 旁系同源基因增强了 Notch 信号转导并提供 1q21.1 综合征断点，提示其可能参与新皮层扩张 [48]。在人胎儿皮层中，35 个类人猿科特有重复基因在皮层神经发生期呈现强烈且动态的表达，*NOTCH2NL* 旁系同源基因通过抑制顺式 Delta/Notch 互作促进了皮层祖细胞的克隆扩增 [49]。*SRGAP2* 仅在人类中经历三次重复（约 340 万、约 240 万和约 100 万年前），数据提示不完全重复在 200 万–300 万年前创造了拮抗亲本 *SRGAP2* 功能的新功能 [50]。针对候选重复基因与从头位点开展系统性功能测定，是厘清哪些人类特有基因具备生物学作用及其具体机制的必经之路。

## 图

![图 19.1](../figures/ch19/published/qiao2019_fig3.png)

**图 19.1.** 不同方式产生的重复基因对的丰度随时间的变化。a，141 个植物基因组中不同重复方式产生的基因对数目分布；因组装破碎妨碍了大共线性区段的识别而出现异常 Ks 峰的基因组未包括在内。b，每个物种最近一次 WGD 对应的拟合 Ks 峰。c–g，不同类型基因对数目（取 log10）与不同类群 WGD 基因 Ks 峰的关系，不含因组装破碎而出现异常 Ks 峰的类群。c，WGD 基因对。d，TD 基因对：转座基因对。e，PD 基因对：邻近基因对。f，TRD 基因对：转座基因对。g，DSD 基因对：分散基因对。进行了指数拟合和线性回归分析。c、f、g 中标注了指数方程；d、e 中标注了 Pearson 相关系数（r）。（原文中 TD 基因对是串联重复基因对；图注按原文翻译。）原样转载自 Qiao X, Li Q, Yin H, et al. (2019) Gene duplication and evolution in recurring polyploidization–diploidization cycles in plants. *Genome Biology* 20:38, Figure 3. https://doi.org/10.1186/s13059-019-1650-2。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 19.2](../figures/ch19/fig19_2_subfunctionalization.png)

**图 19.2.** (a) DDC 模型中新重复基因的两个拷贝都因亚功能化而被保留的概率，与每个基因独立调控亚功能数 z 的关系。退化突变一次固定一个：任一拷贝的无效突变（相对速率 1），或一个亚功能的丢失（每个亚功能的相对速率为 r，r = 0.25、1 或 4）。只有当另一个有功能的拷贝仍带有该亚功能时，丢失才会被固定。一个拷贝成为无效时基因对丢失；当每个拷贝都丢失了另一个拷贝仍带有的某个亚功能时，基因对被保留。不产生新功能；每个点 20,000 对。(b) 模型说明了什么。用 [`scripts/ch19_duplication_figures.py`](../scripts/ch19_duplication_figures.py) 生成，随机种子 20261126。

![图 19.3](../figures/ch19/fig19_3_duplicate_fate_routes.png)

**图 19.3.** 基因重复后可能保留两个拷贝的途径。(a) 四条途径：经典新功能化，冗余拷贝通常丢失，只有很少情况下获得新功能 [1, 4]；创新–扩增–分化，对祖先次要活性的选择先有利于额外拷贝，随后有利于其中一个拷贝的改进 [68]；DDC 亚功能化，互补的退化丢失使两个拷贝都成为必需 [2, 5]；摆脱适应冲突，每个拷贝改进祖先基因中无法在单基因内同时优化的两种功能之一 [4, 16]。(b) 后来的工作补充了三点。大多数拷贝在几百万年内丢失 [7]；幸存者往往从早期就受纯化选择 [4, 8]；快速亚功能化之后可以衔接新功能化 [9]。用 [`scripts/fig19_3_duplicate_fate_routes.py`](../scripts/fig19_3_duplicate_fate_routes.py) 生成。

![图 19.4](../figures/ch19/fig19_4_plant_retention_asymmetry.png)

**图 19.4.** 植物中全基因组重复与小规模重复后的保留不对称。(a) Maere 等（2005）把自 Ks = 5 以来产生的拟南芥基因中归因于三次全基因组重复的份额估为：转录因子约 90%，发育基因 92%，激酶和信号转导基因 99% [69]。(b) 基因平衡预测互惠保留。连接度高的基因在古四倍化后更常被保留，在串联或转座重复后较少被保留 [70]。用 [`scripts/fig19_4_plant_retention_asymmetry.py`](../scripts/fig19_4_plant_retention_asymmetry.py) 生成。

![图 19.5](../figures/ch19/fig19_5_duplicate_halflife_survival.png)

**图 19.5.** Lynch 和 Conery（2003）的重复基因半衰期与存活动力学。(a) 以百万年计的近似半衰期：人类 7.5，果蝇 3.2，线虫 1.7，拟南芥 17.3，三种真菌平均 1.0。虚线标出已发表的平均值约 4.0 百万年。(b) 每个基因每 100 万年的出生率：人类 0.009，线虫 0.016，果蝇 0.001，拟南芥 0.002，*S. cerevisiae* 0.004，*S. pombe* 0.004，*E. cuniculi* 0.030。虚线标出 0.01。(c) 半衰期为 4.0 百万年的指数存活。剩余比例在 400 万年时为 0.5000，在 800 万年时为 0.2500，在 1200 万年时为 0.1250。(d) 表 1 中以沉默位点为单位的半衰期 S_0.5：人类 0.038，线虫 0.053，果蝇 0.100，拟南芥 0.212，*S. cerevisiae* 0.023，*S. pombe* 0.016，*E. cuniculi* 0.011。图 (c) 是对已发表平均半衰期的计算示意，并非新的普查。用 [`scripts/fig19_5_duplicate_halflife_survival.py`](../scripts/fig19_5_duplicate_halflife_survival.py) 生成。

![图 19.6](../figures/ch19/fig19_6_walsh_neo_versus_pseudo.png)

**图 19.6.** Walsh（1995）中新功能先于无效等位基因被固定的概率。所绘公式是 P = ([1 − e^(−S)]/[ρS] + 1)⁻¹，其中 S = 4Ne·s，s = 0.01。(a) P 对 Ne，ρ = 1e-4、1e-3、1e-2 和 1e-1。(b) 同一组曲线对 ρS；虚线标出 ρS = 1。不同线型和标记用于分开在这一轴上重叠的曲线。(c) Ne = 10³、10⁴、10⁵ 和 10⁶ 时的 P。当 ρ = 1e-4 时，这四个 Ne 上的 P 分别为 0.0040、0.0385、0.2857 和 0.8000。当 ρ = 1e-3 时，P 分别为 0.0385、0.2857、0.8000 和 0.9756。(d) 假基因先被固定的互补概率。在 s = 0.01 时，公式在 ρ = 1e-4 且 Ne = 10⁴ 时给出 P = 0.0385，此时 ρS = 0.0400。当 ρS 明显低于 1 时 P 保持较低，并在 ρS ≫ 1 时趋近 1，与摘要中的文字阈值一致。曲线由所引公式计算，并非经验样本。用 [`scripts/fig19_6_walsh_neo_versus_pseudo.py`](../scripts/fig19_6_walsh_neo_versus_pseudo.py) 生成。

## 补充图（开放来源）

以下配图均取自开放获取来源。各图分别来自开放获取论文、Wikimedia Commons 与公有领域，每条图注均标明了出处和许可。

![图 19.8](../figures/external/sturgeon2023_fig4_ks_ridgeline.jpg)

**图 19.8.** 鲟鱼与匙吻鲟基因组旁系同源基因对的同义替换率（Ks）分布。图中的峰对应古老的全基因组加倍事件。原样转载自 Redmond AK, Casey D, Gundappa MK 等 (2023) Independent rediploidization masks shared whole genome duplication in the sturgeon-paddlefish ancestor. *Nature Communications* 14:2879, Fig. 4. https://doi.org/10.1038/s41467-023-38714-z。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。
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
