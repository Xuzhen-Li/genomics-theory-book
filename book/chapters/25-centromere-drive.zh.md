# 第 25 章 着丝粒驱动

**地位：雌性减数分裂中的着丝粒驱动，部分验证（已在小鼠和沟酸浆中得到展示）；作为着丝粒快速进化的普遍解释，有争议。** 着丝粒在所有真核生物中承担同样的工作，但它们的 DNA 和部分蛋白质进化得非常快。着丝粒驱动假说用雌性减数分裂的不对称来解释这一悖论：四个产物中只有一个成为卵细胞，因此一个更牢固地附着在纺锤体卵细胞一侧的着丝粒，会被传给一半以上的后代。不断扩张的卫星重复序列可能在这种竞争中获胜，着丝粒蛋白随后会进化以恢复公平分离。较强着丝粒的偏向传递现已在小鼠中从细胞层面得以表明，一个与着丝粒相关的驱动等位基因也已在野生植物群体中测得。驱动及其抑制能否解释大部分着丝粒进化，仍未定论。

本仓库相关条目：[selfish-dna](../../theories/selfish-dna/THEORY.md)、[molecular-drive](../../theories/molecular-drive/THEORY.md)、[bateson-dobzhansky-muller-incompatibilities](../../theories/bateson-dobzhansky-muller-incompatibilities/THEORY.md)、[centromere-drive](../../theories/centromere-drive/THEORY.md)。

## 25.1 内容与历史

### 25.1.1 理论的陈述

每一条真核染色体都有一个着丝粒，即负责有丝分裂和减数分裂中向极运动的位点 [1]。大多数真核着丝粒由表观遗传定义，并需要含有 CENP-A（又称 CENH3）的核小体 [117]。Henikoff、Ahmad 和 Malik 描述了着丝粒悖论：染色体分离机器高度保守，但着丝粒染色质特有的 DNA 和蛋白质进化很快，而且现有证据支持着丝粒由基于染色质的遗传机制决定，而不是由 DNA 序列决定 [1]。他们提出，快速进化的着丝粒组分之间的不亲和，可能塑造着丝粒区域和新出现物种的生殖隔离 [1]。同一篇文章把卫星与 Cid 的进化看作一个快速的驱动过程，并认为这一过程也可能造成杂种不亲和 [1]。

基于这一悖论，Talbert、Bryson 和 Henikoff 提出，CENP-C 和部分 CenH3 在雌性减数分裂中抑制着丝粒的减数分裂驱动，这可以解释为什么与真菌相比，植物和动物的着丝粒 DNA 进化快而且复杂 [4]。着丝粒 DNA 重复因此可以被看作争夺进入卵细胞的自私元件 [5]。Malik 总结了这一模型：着丝粒在不对称雌性减数分裂中陷入争夺传递的冲突，作弊的着丝粒可能造成性比偏斜或雄性不育，着丝粒蛋白则进化来抑制这些代价 [6]。在大多数生物中，着丝粒由含有着丝粒特异性组蛋白 H3 变体 CENP-A 的核小体在表观遗传层面决定，该假说将 CENP-A 置于与自私着丝粒 DNA 的进化拉锯战中，近期证据也提示 CENP-A 分子伴侣与这一过程有关 [45]。在这一框架下，不对称雌性减数分裂中非孟德尔分离带来的适合度代价产生基因组冲突，并对着丝粒蛋白施加选择压力，使其通过抑制这些代价而发生适应性进化 [46]。

该假说是关于传递的主张，而不仅仅是关于序列变化的主张。雌性减数分裂把四个减数分裂产物中的一个留在卵细胞中 [44]。染色体可能通过其着丝粒强度竞争进入该卵细胞 [44]。着丝粒 DNA 可以像自私遗传元件一样，在不对称雌性减数分裂中驱动非孟德尔分离；由此产生的适合度代价导致与基因组其余部分的遗传冲突 [46]。按照着丝粒驱动模型，雌性减数分裂的不对称点燃了自私着丝粒与动粒蛋白之间的协同进化军备竞赛，其副产物是加快的序列分化 [62]。

### 25.1.2 历史与关键论文

这一想法汇入了更早的减数分裂驱动文献。Sandler 和 Novitski 在 1957 年把减数分裂驱动当作一种进化力量来讨论 [65]。Pardo-Manuel de Villena 和 Sapienza 综述了非随机分离，并归纳出三个条件：不对称的减数分裂、纺锤体两极功能上的不对称，以及介导染色体与纺锤体附着的位点在功能上杂合 [7]。大多数遗传学家曾假定减数分裂中的染色体分离是孟德尔式的，而大多数关于非孟德尔传递的报告集中在配子选择或受精后选择，因此真正扰乱随机分离的情形被普遍当作罕见事件 [7]。

对该悖论作着丝粒驱动解读的早期分子证据，来自着丝粒组蛋白的适应性进化。果蝇的着丝粒 H3 即 Cid，在 *D. melanogaster* 与 *D. simulans* 之间固定了过多的氨基酸替换，Malik 和 Henikoff 将其解释为对不断变化的卫星重复的响应 [2]。这些替换既发生在很长的 N 端尾部，也发生在被认为结合 DNA 的组蛋白折叠区；*melanogaster* 谱系中多态性降低，表明最近一次适应性变化距今不远 [2]。后来更广的 *Drosophila* 比较提示，Cid 至少在 2500 万年里一直在适应性进化，组蛋白折叠区和 N 端尾部都有保守区段 [98]。Cooper 和 Henikoff 发现，*Drosophila* CenH3 的 N 端尾部和组蛋白折叠区都受到适应性进化，而组蛋白 H3 在物种之间几乎相同 [86]。拟南芥的着丝粒 H3 变体 HTR12 在有丝分裂和减数分裂细胞中定位于着丝粒 [3]，并在 N 端尾部表现出同样的适应性进化格局 [3]。Henikoff、Ahmad 等曾把 Cid 鉴定为一种仅定位于果蝇着丝粒的 H3 样蛋白 [120]。Ahmad 和 Henikoff 区分了 *Drosophila* 的三种组蛋白 H3：H3 包装基因组的主体，H3.3 标记活跃染色质，Cid 则是着丝粒染色质的特征组分 [122]。Blower、Sullivan 和 Karpen 表明，*Drosophila* CID 和人类 CENP-A 在中期呈现为缺少组蛋白 H3 的三维结构，而在拉伸的染色质纤维上，CID/CENP-A 与 H3 区段线性间隔排列 [109]。CENP-C 蛋白在植物和哺乳动物中适应性进化，在酵母中则没有；同一调查没有找到哺乳动物 CENP-A 适应性进化的证据 [4]。

在玉米中，有人提出异常 10 号染色体的驱动系统使异染色质结节扩散到整个基因组 [8]。Rhoades 此前已经描述了玉米大孢子发生中的偏向分离：四个减数分裂核中只有一个存活，因此染色体非随机地走向一极会产生扭曲的遗传比例 [71]。Emmerling 后来描述了玉米中结构改变染色体的偏向分离 [119]。2009 年，Malik 和 Henikoff 提出，祖先着丝粒由表观遗传定义，芽殖酵母等的点状着丝粒源自自私的质粒分配元件，而更大的动植物着丝粒和快速进化的着丝粒蛋白反映了不对称雌性减数分裂中的竞争 [59]。Malik 2009 年的综述陈述了同一冲突模型 [6]。后来的系统发育基因组学研究表明，着丝粒组蛋白在多个昆虫谱系中发生了丢失，在多个植物谱系中发生了重复，并在 *Drosophila* 中至少发生了四次独立的 *Cid* 重复 [50]。

### 25.1.3 不对称的雌性减数分裂与对称的雄性减数分裂

雌性减数分裂是该假说所陈述的场所。在大多数动植物中，不对称的雌性减数分裂为减数分裂驱动提供了场所，因为着丝粒变体可能使其偏向分离到那一个卵细胞 [61]。在雌性减数分裂期间，四个减数分裂产物中只有一个被保留在卵细胞中 [44]。雌性减数分裂 I 的不对称结局，即整套染色体被丢进极体，为自私遗传元件作弊并使自身不成比例地分离到卵细胞提供了机会 [18]。相比之下，雄性减数分裂产生四个有功能的配子。因此，着丝粒强度这一类驱动需要卵细胞与极体之间的选择；只有当杂合子作为雌性亲本时才出现的传递偏向，就是这种选择的遗传标志 [67]。

Pardo-Manuel de Villena 和 Sapienza 的三个条件用力学语言表达了同一点。非随机分离需要不对称的减数分裂、减数分裂纺锤体两极在功能上的不对称，以及介导染色体附着到纺锤体的位点在功能上杂合 [7]。在雌性减数分裂中，自私元件通过优先附着到纺锤体的卵细胞一侧来驱动，这意味着纺锤体两侧存在某种不对称 [11]。没有这种纺锤体不对称，较强的着丝粒就没有一个始终朝向卵细胞的极可供偏好。

雄性适合度代价属于同一陈述。Malik 指出，作弊着丝粒的进化成功可能造成高度有害的后果，或者表现为性比偏斜，或者表现为雄性不育 [6]。在 *Mimulus* 中，驱动等位基因纯合的个体花粉活力下降 [12]。先前确定的雄性育性代价足以阻止 *D* 固定，但预测的平衡频率高于野生群体中的观测值 [13]。图 25.5 把雌性和雄性传递以及性别特异的纯合代价分开。Fishman 和 Saunders 的种内 *Mimulus* 比例为 k = 0.58 [12]。在该示意中，k = 0.58 且无代价的稀有驱动等位基因在第 60 代首次超过频率 0.5，到第 200 代达到 0.999992，平衡值为 1.000000。同一驱动等位基因若仅有雄性纯合代价 sm = 0.40，则频率从未超过 0.5，第 200 代为 0.382807，平衡值为 0.382864。代价数值仅作示意，并未拟合到 *Mimulus*。

## 25.2 预测

### 25.2.1 偏向传递

在雌性减数分裂中，卫星重复或动粒蛋白更多的着丝粒，应当比其较弱的同源着丝粒更常进入卵细胞 [9, 10]。更一般地说，当自私元件使染色体偏向分离到卵细胞且超出孟德尔预期时，就会发生雌性减数分裂驱动 [41]，而该假说将着丝粒 DNA 视为这样一种驱动元件 [46]。Iwata-Otsubo 等提出，扩增的重复序列通过促进 CENP-A 染色质扩张并增加经雌性生殖系的传递，充当自私元件 [9]。Kursel 和 Malik 陈述了后来小鼠工作加以明确的两个主要条件：来自卵母细胞皮层的 CDC42 信号使减数分裂 I 纺锤体不对称；较强的着丝粒优先从靠近皮层的微管上脱离，从而更可能背离皮层定向并被纳入卵细胞 [44]。

图 25.6 是对占据这一步的示意，并不是对已发表 CENP-A 表的拟合。已发表的小卫星纤维长度为 CF-1 30 ± 13 μm 和 CHPO 4.7 ± 1.6 μm，比值为 6.382979 [9]。饱和占据模型 O(L) = L / (L + 8 μm) 给出 O(4.7) = 0.370079 和 O(30) = 0.789474，占据比为 2.133259，模型传递 k = 0.680843。若两条同源染色体的占据相差比值 rho，示意的卵细胞份额为 k = rho / (rho + 1)：rho 取 1、1.5、2、3 和 6 时，k 分别为 0.500000、0.600000、0.666667、0.750000 和 0.857143。占据相等即为孟德尔分离。

### 25.2.2 纺锤体不对称

雌性减数分裂纺锤体的两极应当不同，使一侧把染色体留在卵细胞中 [7, 11]。在小鼠卵母细胞中，减数分裂 I 纺锤体朝向皮层的一半富含酪氨酸化的 α-微管蛋白，朝向卵细胞的一半富含去酪氨酸化的 α-微管蛋白，来自皮层的 CDC42 信号控制这一差异（图 25.3） [11]。Akera、Chmátal、Trimm 等发现，来自细胞皮层的 CDC42 信号调节微管酪氨酸化以诱导纺锤体不对称，而非孟德尔分离依赖这种不对称 [11]。在 F1 杂种小鼠卵母细胞中，朝向皮层的半侧纺锤体具有更高的微管蛋白和微管组织中心密度，这可能解释不对称的微管力如何作用于大小不同的着丝粒和动粒 [47]。朝向皮层的同源染色体对似乎比朝向中央的配对受到更大的拉伸 [47]。

第二项预测涉及扩张着丝粒在该不对称纺锤体上的分子响应。扩张的着丝粒应当招募微管去稳定因子，脱离那些会把它们带向极体的微管，从而留在卵细胞中 [17]。Lampson 和 Black 描述了着丝粒利用雌性减数分裂不对称结局的两个主要条件；第一个是同源染色体着丝粒之间的不对称，在小鼠中这是通过着丝粒染色质下方重复 DNA 丰度的巨大变化实现的 [18]。驱动还被预测依赖卵母细胞减数分裂 I 的缓慢进程，因为脱离和重新定向需要时间 [17, 18]。

### 25.2.3 代价与平衡

驱动着丝粒应当带有限制其扩散的适合度代价（图 25.2） [12, 13]。在从植物到哺乳动物的真核生物中，减数分裂驱动元件迫使自身传递到超过一半、有时是全部的功能配子中，并往往带来高昂的育性代价 [38]；在自私着丝粒模型下，这对相互作用的动粒蛋白施加选择，以恢复孟德尔遗传 [52]。与其他自私遗传元件一样，驱动染色体可能通过多效或连锁的适合度代价被维持为平衡多态 [13]。

图 25.5 询问这些代价落在雌性、雄性或两性时如何起作用。当 k > 0.50 时，隐性纯合代价并不能阻止入侵；当驱动等位基因稀有时，增长因子接近 k + 0.5，因为此时 DD 类别可以忽略。因此入侵需要 k > 0.50，并且不会被 sm < 1 的雄性纯合代价阻止。纯合代价仍可以把驱动等位基因维持在内部平衡。在 k = 0.58 时，仅有雌性代价 sf = 0.50 使频率从未超过 0.5，平衡值为 0.320000；仅有雄性代价 sm = 0.40 时平衡值为 0.382864；两性同时有代价、sf = 0.50 且 sm = 0.40 时，平衡值为 0.178798。在 sf = 0.10、k = 0.58 且 sm = 0.40 时，平衡值为 0.315942；k = 0.58 在 sm 从 0.296 到 0.392 时进入野生 *Mimulus* 驱动等位基因观测到的 0.32–0.40 频率带 [13]。这些平衡值是示意的性质。它们不是对 *Mimulus* 的拟合。

### 25.2.4 着丝粒蛋白的适应性进化

在有不对称雌性减数分裂的谱系中，CenH3 和 CENP-C 应当反复受到正选择 [2, 4]。这一预测在不同蛋白上并不均匀：Cid 和拟南芥 HTR12 尾部表现出适应性进化 [2, 3]，CENP-C 在植物和哺乳动物中适应性进化，而 2004 年的调查中哺乳动物 CENP-A 并没有 [4]。Malik 和 Bayes 把多个谱系中 CenH3 的正选择当作反复遗传冲突的标志，并提出着丝粒驱动是该冲突的来源 [123]。Malik 和 Henikoff 此前已经论证，对结合着丝粒 DNA 的蛋白所作的进化研究提示，遗传冲突是着丝粒复杂性的根本基础 [124]。

这一预测从 *Drosophila* Cid 延伸到植物 CenH3 和灵长类动粒蛋白。Hirsch 等指出，若干动植物物种中的 CENH3 蛋白被发现受到正选择，并被假设为响应快速变化的着丝粒重复，随后他们检查了二倍体和异源四倍体 *Oryza* 中的 CenH3 [75]。Schueler 等比较了灵长类基础动粒蛋白 CENP-A、CENP-B 和 CENP-C 的基因组区域 [68]。Zedek 和 Bureš 检验了该预测的定量形式：在有不对称减数分裂的类群中，CenH3 受正选择的频率应当高于只有对称减数分裂的类群 [70]。在 *Mimulus guttatus* 中，近期的一次 CenH3A 选择性清除提示其与驱动着丝粒有关 [52]，而在 *Drosophila* 中，CENP-A 环 1 与 CAL1 的协同进化提示了另一种抑制途径 [51]。Chen 等表明，CAL1 是 *Drosophila* 的 CENP-A 组装因子，把 CAL1 靶向到着丝粒以外的 DNA 足以招募 CENP-A、动粒蛋白和微管附着 [99]。一个使两条同源染色体完全均等的抑制因子，应当把传递恢复到 k = 0.500000（图 25.6c）。

### 25.2.5 核型变化

驱动应当影响哪些染色体重排被固定，并塑造核型进化 [14, 15]。Pardo-Manuel de Villena 和 Sapienza 论证，只要人类或小鼠雌性是罗伯逊易位的杂合携带者，就会发生染色体的非随机分离；罗伯逊易位是一种常见重排，把两条染色体在着丝粒处连接起来 [14]。这种减数分裂驱动中的相关变量，是配对同源染色体上着丝粒数目不同，而所有罗伯逊易位杂合携带者都会遇到这种情形 [14]。物种形成常常伴随染色体数目或形态的变化，尽管这些变化会显著降低杂种中间类型的育性 [14]。

Blackmon 等把染色体数目进化与核型形态联系起来。他们推断，核型全部为双臂或全部为单臂染色体的物种，染色体数目进化速率显著低于同时具有两种形态的物种，并提示同质核型可能是减数分裂驱动稳定已有形态的情形 [15]。在混合核型类群中，染色体数目的快速进化可能表明雌性减数分裂驱动的极性发生转换，从而有利于染色体数目变化 [15]。核型转变也可以通过着丝粒重定位发生：在 *Drosophila obscura* 群中，中着丝粒染色体独立于染色体重排、通过在富含基因的区域从头形成着丝粒而产生，后来又通过重定位和臂间倒位恢复为端着丝粒染色体 [58]。

### 25.2.6 杂种问题

着丝粒组分分化后，应当在杂种中造成分离错误 [1, 16]。Henikoff、Ahmad 和 Malik 提出，快速进化的着丝粒组分之间的不亲和，可能既对着丝粒区域的组织负责，也对正在出现的物种的生殖隔离负责 [1]。2009 年，研究表明 *Drosophila melanogaster* 特有的 359-bp X 染色体卫星区段在与 *D. simulans* 的杂种中造成有丝分裂滞后和杂种致死 [60]；在 *Drosophila* 细胞中，异源物种的 CENP-A 若缺少匹配的 CAL1 分子伴侣则无法定位 [51]。这些杂种失败表明着丝粒组分可以变得不相容。它们本身并不表明分化由驱动造成。

## 25.3 支持证据

### 25.3.1 小鼠：着丝粒强度决定驱动方向

较强的着丝粒，即动粒蛋白更多、与纺锤体微管相互作用改变的着丝粒，优先留在卵细胞中。哺乳动物核型可以在 10^2–10^5 年内从以端着丝粒为主转变为以中着丝粒为主，通常通过罗伯逊融合的快速固定 [10]。这些融合的固定可以用减数分裂驱动来解释，但在细胞工作之前，还没有机制解释为什么融合在有些群体中优先分离到卵细胞，而在另一些群体中被清除 [10]。在实验室小鼠中，着丝粒较弱的罗伯逊融合染色体进入极体；而在积累了融合染色体的野生家鼠群体中，融合着丝粒更强 [10]。在 Rb(6.16) × CF-1 的卵细胞中，中着丝粒染色体在 60% 的情形下分离到极体（n = 168），这些中着丝粒染色体的 HEC1 比同源的端着丝粒染色体少 40%；来自马德拉和希腊的野生中着丝粒群体中，中着丝粒上的 CENP-A 信号比端着丝粒强 10–15% [10]。

家鼠的罗伯逊中着丝粒染色体失去端粒序列，但在着丝粒周边区域保留一些小卫星 DNA，符合断裂点靠近小卫星与大卫星边界的解释 [114]。具有 2n = 22 条罗伯逊染色体的小鼠，其端粒序列为 2n = 40 全端着丝粒小鼠的 65%，小卫星为后者的 15% [114]。这些分子测量描述的是融合产物；它们不是传递测定。Chmátal、Yang、Schultz 等后来利用着丝粒强度不同的小鼠品系，在卵母细胞减数分裂 I 中把染色体位置与张力分开，表明同源染色体可以在正常张力下偏离纺锤体中央 [113]。

在杂种小鼠模型中，自私着丝粒 DNA 利用动粒通路招募微管去稳定效应因子，而平行的异染色质通路则使着丝粒趋于均等；破坏 CENP-C 会缩小功能差异，而敲除 CENP-B 则会放大这些差异 [48]。利用鼠亚科基因组进行的分子进化分析，在两条通路的蛋白中都识别出适应性进化 [48]。

### 25.3.2 重复越多，CENP-A 越多

卫星重复更多的着丝粒含有更多 CENP-A 核小体，并偏向分离到卵细胞 [9]。在小鼠比较中，较强的 CF-1 着丝粒上的小卫星纤维长度约为较弱的 CHPO 着丝粒的六倍（30 ± 13 对 4.7 ± 1.6 μm），而且 CENP-A 占据重复单元中的一个离散位点，该位点在较小的着丝粒上成为限制因素 [9]。图 25.6 计算打印出的纤维长度比为 6.382979。Iwata-Otsubo 等得出结论：卫星重复更多的着丝粒含有更多带 CENP-A 的核小体，并相对于重复较少的着丝粒偏向分离到卵细胞 [9]。图 25.6a 把这些已发表长度叠加在一条占据曲线上。占据值 O(4.7) = 0.370079 和 O(30) = 0.789474、占据比 2.133259 以及模型 k = 0.680843，都是该示意的产物。它们不是小鼠论文中的 CENP-A 计数。

### 25.3.3 纺锤体是不对称的

来自卵母细胞皮层的 CDC42 信号改变纺锤体一侧的微管酪氨酸化，而非孟德尔分离依赖这种不对称（图 25.3） [11]。扩张的着丝粒招募微管去稳定因子，使自身脱离那些会把它们带向极体的微管；驱动还依赖较慢的减数分裂进程 [17, 18]。在 CHPO 杂种中，较大的着丝粒具有 6 到 10 倍更多的小卫星，81% 的翻转事件使较大的着丝粒脱离皮层一侧并重新定向到卵细胞；该通路涉及 BUB1、H2A 磷酸化、SGO2 和 MCAK，而把 BUB1 靶向到大卫星会使去稳定活性均等并取消这种不对称 [17]。Akera、Trimm 和 Lampson 界定了一条分子通路，把扩张的着丝粒与组蛋白磷酸化以及微管去稳定因子的招募联系起来，从而使自私着丝粒脱离那些会把它们带向极体的纺锤体微管 [17]。两个杂种小鼠模型中的自私着丝粒使用同一条分子通路，但以不同方式调节它，以富集去稳定因子 [17]。

在 F1 杂种小鼠卵母细胞中，不对称二价体在前中期以依赖极光激酶的过程发生旋转，且朝向皮层的半侧纺锤体含有更密集的微管蛋白和微管组织中心 [47]。Wu 等报告，着丝粒和动粒不对称的二价体通过在前中期旋转而表现出减数分裂驱动 [47]。这些来自 Lampson 实验室及其合作者的小鼠卵母细胞研究，提供了该机制中纺锤体不对称和微管酪氨酸化的步骤 [11, 17, 47]。

### 25.3.4 野生植物中的驱动着丝粒

Fishman 和 Willis 首先报告了一个减数分裂驱动位点 *D*，它在异交的 *Mimulus guttatus* 与自交的 *M. nasutus* 杂种中表现出接近 100% 的非随机传递 [67]。在与 *D* 连锁最紧密的标记上，只有 1% 的 F2 杂种是 *M. nasutus* 纯合子 [67]。正反回交表明，只有当杂合 F1 作为雌性亲本时传递才严重扭曲，从而排除了花粉竞争和合子死亡作为驱动来源 [67]。在向 *M. nasutus* 回交四代之后，近等基因系在与 *D* 连锁的标记上仍有超过 90% 为杂合，提示仅驱动位点杂合就足以造成非随机传递 [67]。

在后来的沟酸浆杂种中，*Mimulus guttatus* 的等位基因 *D* 通过雌性减数分裂以 98:2 的比例传递，很可能是因为着丝粒相关重复的分化 [12]。在 *M. guttatus* 种内，*D* 具有 58:42 的优势，而纯合子花粉活力下降，提示存在平衡选择 [12]。Fishman 和 Saunders 记录了 *M. guttatus* 一个群体内驱动的细胞遗传学和功能多态 [12]。在 Iron Mountain 群体中，*D* 的频率为 32–40%；先前确定的雄性育性代价足以阻止固定，但预测的平衡频率更高 [13]。野外测得的隐性结实代价加上雄性代价，预测平衡频率为 38%，接近观测值 [13]。Fishman 和 Kelly 建立了群体遗传模型，并在野外测量了基因型特异的终身雌性适合度 [13]。

独特的 *D* 单倍型在结构和遗传上都与众不同，并在过去 1500 年内通过选择性清除达到高且稳定的频率；一个非连锁的驱动修饰因子定位到 CenH3A，后者表现出距今不到 1000 年的选择性清除 [52]。Finseth、Nelson 和 Fishman 在一个对代价高昂的驱动着丝粒呈多态的黄花沟酸浆群体中检验了自私模型，并指出此前尚未在自然系统中把雌性减数分裂驱动直接联系到对动粒蛋白的选择 [52]。后来的染色体规模组装比较了该 11 号染色体位点上的三种单倍型，该位点被命名为 11 号染色体上的减数分裂驱动位点 [61]。*D* 与非驱动单倍型至少相差两次重排，其中包括一次半着丝粒倒位，把着丝粒卫星 Cent728 的连锁阵列隔开，中间夹着 200 多个被截留的基因；*D* 特有的卫星亚家族 Cent728D 扩张后，驱动染色体比同源染色体长 50% 以上；一段 2 Mb、仅见于 *D* 的着丝粒周边区域含有约 38 个额外基因 [61]。着丝粒卫星阵列的差异，尤其是近期的 Cent728D 扩张，是驱动的主要候选原因，而基因含量的分化也指向候选的基因修饰因子 [61]。驱动等位基因 *D* 此前已被表明含有着丝粒、带有代价，并在野生 *M. guttatus* 群体中作为平衡多态被维持 [61]。

### 25.3.5 玉米结节

Rhoades 描述了玉米中的偏向分离，并警告在把某一比例归因于偏向分离之前，必须排除造成扭曲比例的其他原因 [71]。Rhoades 和 Dempsey 后来考察了异常 10 号染色体对玉米偏向分离和交换的影响 [103]。Rhoades 和 Vilkomerson 表明，这种不寻常的染色体行为仅限于两次减数分裂，次级着丝粒区域从染色体远端部分产生并比初级着丝粒区域更快地向极移动，而且这些区域的形成仅限于在长臂远端附近带有额外染色质的异常 10 号染色体植株 [72]。他们的减数分裂研究仅限于小孢子发生 [72]。Peacock 等分离到一段高度重复的 185 bp 序列，它是结节异染色质的主要成分；结节可出现在 23 个位置，并且独特地在减数分裂中表现出新着丝粒活性 [102]。

Ab10 把异染色质结节转变为新着丝粒，并使其优先传入卵细胞；这需要一组含八个驱动蛋白基因的 Kindr 簇，光学图谱还提示存在第九个拷贝 [19]。后来的无缺口 B73-Ab10 组装解析出完整的九个 Kindr 基因簇 [111]，Swentowsky 等把 Kindr 描述为由九个基因编码 [49]。Ab10 驱动与 500 Mb 以上的结节重复相关联 [19]。KINDR 是一种朝向负端的驱动蛋白，定位于含有 180 bp 重复的结节；两个失去新着丝粒活性的驱动突变体是 *kindr* 表观突变体，该基因簇上的甲基化升高 [19]。野生玉蜀黍属（*Zea*）中结节的大小、频率和位置符合减数分裂驱动模型 [8]。Buckler 等提出，Ab10 上的一个减数分裂驱动位点可能在很大程度上造成了异染色质结节的进化，这些结节可以使每一条玉米染色体都获得减数分裂驱动潜力，并且在没有 Ab10 时结节可能有害 [8]。Yu、Hiatt、Chan 等表明，新着丝粒从前中期到后期都有活性；在后期中期，正常染色体在纺锤体上的平均移动速率为 0.79 micron/min [73]。Hiatt 和 Dawe 发现，Ab10 上至少有四个染色体区域促成减数分裂驱动，各自提供可区分的功能 [83]。

另一个 Ab10 驱动蛋白-14 基因 *Trkin* 带动 *TR-1* 新着丝粒移动，在前期比 KINDR 更早定位，并被提出能促进 KINDR/*knob180* 系统的驱动 [49]。*Trkin* 位于 Ab10 上一段 4 Mb 的区域，该区域与玉米基因组任何其他区域都没有同线性 [49]。Dawe 的综述把 Ab10 当作一个减数分裂驱动单倍型，它把结节转变为着丝粒样小体，并使其优先通过雌性减数分裂分离；其中有两种特化驱动蛋白，分别在含有不同串联重复的结节上激活新着丝粒 [76]。在大多数 Ab10 单倍型中，两套驱动蛋白/结节系统协同作用以促成最大的减数分裂驱动 [76]。Kanizay 等描述了 10 号染色体上一个完全由 TR-1 重复组成、并与 TR-1 新着丝粒活性的强激活因子连锁的大结节 [91]。Finseth 的综述把玉米当作雌性驱动机制的植物模型，把沟酸浆当作自然界中活跃自私着丝粒动态的模型 [62]。

### 25.3.6 核型

对 1170 个哺乳动物核型的分析提示，核型进化由雌性减数分裂中的非随机分离驱动 [14]。Pardo-Manuel de Villena 和 Sapienza 扩展了这一原则：只要人类或小鼠雌性是罗伯逊易位的杂合携带者，就会发生非随机分离 [14]。在 1000 多种哺乳动物中，核型全部为双臂或全部为单臂染色体的物种，染色体数目进化较慢，符合驱动极性会发生转换的解释 [15]。这些核型分析是比较推断。它们不是后来在小鼠卵母细胞中所作的那种细胞层面传递测量 [10]。

### 25.3.7 作为预测响应的蛋白协同进化

该假说的蛋白一侧是来自分子进化的推断，而不是传递测量。Malik 和 Henikoff 记录了 Cid 的适应性进化 [2]。Cooper 和 Henikoff 发现 *Drosophila* CenH3 的尾部和组蛋白折叠区都有适应性进化 [86]。Talbert、Bryson 和 Henikoff 发现哺乳动物 CENP-C 有适应性进化，且与 DNA 结合活性区域重叠，同时没有证据表明哺乳动物 CENP-A 一直在适应性进化 [4]。Hirsch 等把水稻 CenH3 放在同一比较框架中 [75]。Schueler 等测序了灵长类 CENP-A、CENP-B 和 CENP-C 区域 [68]。Zedek 和 Bureš 报告，在有不对称减数分裂的类群中，CenH3 适应性进化的频率远高于只有对称减数分裂的类群 [70]。在 *Mimulus* 中，与 *D* 多态相关的 CenH3A 选择性清除，是驱动修饰因子定位到着丝粒组蛋白的最接近的自然案例 [52]。Kumon 等在鼠亚科动粒和异染色质效应通路的蛋白中都发现了适应性进化 [48]。图 25.6c 示意抑制：在 r = 1 时，k 回到 0.500000。该曲线是对恢复均等的示意，并不是拟合的 CenH3 替换速率。

## 25.4 反面证据与难点

### 25.4.1 没有不对称着丝粒也有适应性进化

全着丝粒染色体曾被假设能阻止扩张的着丝粒获得选择优势并启动着丝粒驱动；若如此，CenH3 受到的适应性进化应当更少或没有 [20]。两项植物检验给出不同答案，两者都必须陈述。在全着丝粒属 *Luzula*（灯心草科）中，动粒形成并不与任何类型的着丝粒重复共定位；Zedek 和 Bureš 评估了这些植物中 CenH3 所受的选择压力，并报告没有正选择，提示全着丝粒染色体可能抑制着丝粒驱动 [69]。Nagaki、Kashihara 和 Murata 此前已在 *Luzula nivea* 中用 CENH3 显示了弥散着丝粒 [106]。相比之下，在全着丝粒的莎草科中，Krátká 等分析了来自 35 个物种的 36 条 CenH3 序列，发现正选择频率与单着丝粒类群相当 [20]。在 *Rhynchospora pubera* 中，着丝粒特异性重复散布于常染色质中 [57]，三个 *Rhynchospora* 基因组将着丝粒功能分布在数千个基于重复的单元上 [54]。要么驱动也作用于某些全着丝粒染色体，要么 CenH3 因其他原因进化。

全着丝粒昆虫又增加了一层复杂情况。Drinnenberg 等表明，CenH3 在至少四个昆虫谱系中独立丢失，每一次都是从单着丝粒向全着丝粒的独立转变，最早可追溯到 3 亿年前，因此这些全着丝粒昆虫含有不依赖 CenH3 的着丝粒 [87]。Melters 等估计，全着丝粒性至少独立起源了 13 次，其中植物 4 次、动物至少 9 次 [95]。全着丝粒染色体还可以进行倒置减数分裂，均等分裂先于减数分裂 [94]。这些结构或系统发育结果都不是雌性传递测量。

### 25.4.2 卫星更替的其他原因

卫星阵列可以在没有驱动的情况下变化。Smith 论证，串联重复格局是序列不受选择维持的 DNA 的自然状态，而不等交换可以从非重复 DNA 产生高度重复的序列 [64]。Dover 把分子驱动描述为通过基因组内的周转分子机制使突变在群体中固定，这些机制既可以是随机的，也可以是定向的 [66]。Dover 后来把多基因家族中的分子驱动当作生物学新特征产生、扩散并被同化的过程 [82]。Elder 和 Turner 把协同进化定义为重复 DNA 序列的非独立进化，使重复单元的序列相似性在物种内大于物种间，并把种内同质化当作通过分子驱动发生 [81]。Charlesworth、Sniegowski 和 Stephan 综述了重复序列的组织如何反映作用于自私 DNA 的进化力量 [88]。Plohl 等把卫星 DNA 进化当作随机事件与选择压力的相互作用 [96]。Garrido-Ramos 综述了卫星 DNA 的结构、功能和染色体进化 [97]。

拟南芥着丝粒通过卫星同质化和 ATHILA 反转录转座子入侵的循环而进化（图 25.4a） [21, 22]。Col-CEN 组装把全部五个着丝粒解析为兆碱基规模的阵列，其卫星长约 178 bp，Naish 等称之为 CEN180；该组装含有 66,131 个这类卫星，阵列中有 53 个完整的 ATHILA 元件 [21]。CENH3 优先占据分歧最少并出现在高阶重复中的卫星 [21]。Nagaki 等此前已用染色质免疫沉淀表明，180-bp 卫星与拟南芥着丝粒组蛋白 HTR12 一起被沉淀 [104]。Copenhaver 等从遗传学上把拟南芥着丝粒定义为重组受到强烈抑制、并含有大段 180 碱基对重复阵列的区域 [105]。随后 Wlodzimierz 等组装了来自 66 个 *A. thaliana* 和 2 个 *A. lyrata* 材料的 346 个着丝粒，把 *A. thaliana* 卫星称为 AthCEN178，并发现染色体特异的卫星同质化爆发会产生高阶重复并清除 ATHILA [22]。*A. thaliana* 着丝粒重复阵列嵌在连锁区段中，尽管内部卫星仍在更替，这符合单向基因转换或姐妹染色单体之间不等交换的作用 [22]。Naish 等还提出，同质化可能清除驱动元件，而 ATHILA 本身也可能参与着丝粒驱动；这一提议并不是传递测量 [21]。

在玉米中，近交被识别为着丝粒重复替换的主要驱动因素 [36]。Schneider 等发现，在 23 个玉米自交系中，串联重复 CentC 的部分或近乎完全丢失先于 57 次独立的 cenH3 重定位事件，这些事件导致新着丝粒形成 [36]。Bilinski 等发现 CentC 拷贝在全基因组范围内有相当大的序列多样性，而遗传相似性在串联阵列内最高，提示串联重复是产生新拷贝的主要机制 [110]。Wolfgruber 等定位了全部十条玉米着丝粒，并完整跨越了着丝粒 2 和 5 [84]。Zhong 等表明，玉米 CENH3 与 CENPC 共定位，并且 CentC 和着丝粒反转录转座子占据玉米着丝粒 [85]。在 *Drosophila obscura* 群中，着丝粒移动伴随快速的卫星更替 [58]。人类着丝粒相关 DNA 通过分层重复扩张进化（图 25.4b） [30]。由基因转换、不等交换和转座子入侵造成的更替并不需要驱动。

图 25.6d 示意其中两条非驱动途径。协同同质化在 8 轮中把一致性从 0.500000 提高到 0.971176，同时阵列长度保持 16 个区段。分层扩张产生的各层一致性为 0.589560、0.693600、0.816000 和 0.960000，均值为 0.764790。同质化在没有驱动测定的情况下使重复均等。分层扩张在没有驱动测定的情况下改变阵列上的一致性。

### 25.4.3 仅在少数实例中表明存在驱动

着丝粒驱动的直接测量来自小鼠模型、沟酸浆和玉米结节；对大多数物种，推断依赖分子进化证据 [10, 12, 13, 19]。Malik 2009 年的综述陈述的是模型，而不是一次新的传递测量 [6]。只要二倍体产生单倍体阶段，减数分裂驱动就可能发生 [37]，但研究充分的实例包括跨真核生物的杀手驱动元件 [39] 和 *Drosophila* 精子杀手 [40]，而不是经过测量的着丝粒驱动。Dudka 和 Lampson 描述了黄花沟酸浆和小鼠中的实验模型系统，并总结了表明着丝粒驱动的发现，而跨真核生物的普遍主张仍比这些系统更宽 [46]。Finseth 指出，尽管着丝粒驱动被预测普遍存在，其机制和后果仍然不清楚 [61, 62]。

### 25.4.4 与杂种的联系是间接的

在拟南芥杂交中，分化的 CENH3 造成分离错误和基因组消除 [16, 23]，但这表明着丝粒分化能够引起杂种问题，并不表明分化由驱动造成。Maheshwari 等询问自然发生的 CENH3 分化是否有功能后果，并发现它在杂种合子有丝分裂中确实有后果 [16]。Ravi 和 Chan 通过着丝粒介导的基因组消除产生了单倍体植物 [23]。CENH3 单倍体诱导是受精后的基因组消除。它不是驱动。

### 25.4.5 完整组装并不测量驱动

长读长组装现在解析了旧参考基因组未能完成的卫星阵列 [21, 22, 29, 30]。这些序列确立了着丝粒 DNA 的结构。它们并不测量向卵细胞的偏向传递。完整的人类基因组、完整的拟南芥着丝粒或端粒到端粒的葡萄组装，可以显示阵列长度、高阶重复、甲基化和 CENP-A 富集。这些图谱都不是分离计数。同样的限制适用于卫星更替：新阵列、同质化阵列或分层扩张都可以仅从序列描述，而这些描述都不是驱动测定 [22, 30, 64, 66]。

## 25.5 地位与理由

### 25.5.1 地位标签及其理由

**雌性减数分裂中的着丝粒驱动：部分验证。作为着丝粒快速进化的普遍解释：有争议。** 机制的各个部分已得到展示：卫星扩张增加 CENP-A 并使分离产生偏向 [9]，纺锤体是不对称的 [11]，野生植物中一个着丝粒相关的驱动等位基因被测得的代价维持在平衡频率 [13]。但认为驱动及其抑制解释了真核生物中 CenH3 和 CENP-C 的适应性进化，仍是一种推断 [4, 6]。全着丝粒莎草科中 CenH3 的正选择 [20]、*Luzula* 中 CenH3 没有正选择 [69]、拟南芥中转座子驱动的着丝粒循环 [22]，以及由不等交换和分子驱动造成的卫星协同进化 [64, 66, 81]，表明还有其他力量在起作用。

### 25.5.2 什么结果会改变判断

着丝粒驱动的直接测量来自小鼠模型、*Mimulus* 和玉米结节 [10, 12, 13, 19]。要将这一普遍解释从有争议升级，将取决于在这些体系之外直接测量到雌性中的偏向传递，并将其与驱动着丝粒和着丝粒蛋白适应性进化之间的直接联系结合起来。这类联系的例证包括 *Mimulus guttatus* 中与 *D* 驱动等位基因相关的 CenH3A 选择性清除 [52]，以及鼠亚科动粒和异染色质效应通路的适应性进化 [48]。相反，如果在许多具有大小分化着丝粒的谱系中，杂交产生孟德尔比例，同时非驱动过程——例如拟南芥中的 ATHILA 反转录转座子循环 [21, 22]、玉米中近交驱动的重复替换 [36]、不等交换同质化 [64] 以及全着丝粒莎草科中的 CenH3 正选择 [20]——能够解释快速的着丝粒更替，那么这一普遍主张就会被削弱。*Luzula* 中没有 CenH3 正选择的结果，与全着丝粒染色体抑制驱动相容 [69]；莎草科中与单着丝粒类群相当的正选择结果，本身并不能表明那里发生了驱动 [20]。

## 25.6 植物、作物与葡萄

### 25.6.1 沟酸浆和玉米

植物中最好的两个驱动实例，是沟酸浆的着丝粒相关驱动等位基因 [12, 13, 67] 和玉米的 Ab10 结节系统 [8, 19, 71]。在 *Mimulus guttatus* 中，*D* 单倍型在 1500 年内发生了选择性清除，同时 CenH3A 处发生了距今 <1000 年的选择性清除 [52]，后来的组装把 Cent728D 扩张以及一段 2 Mb、仅见于 *D* 的着丝粒周边区域列为驱动的主要候选原因 [61]，而玉米 Ab10 还编码 *Trkin*，带动 *TR-1* 新着丝粒移动 [49]。Finseth 把这些植物体系分别当作雌性驱动的机制模型和群体模型加以比较 [62]。植物中的雌性减数分裂从根本上是不对称的，为遗传元件竞争进入卵细胞提供了场所 [62]。

### 25.6.2 CENH3 与单倍体诱导

改造过的拟南芥 CENH3 与野生型杂交时会产生单倍体，因为突变体的染色体被消除；这可以加快植物育种 [23]。Ravi 和 Chan 指出，从杂合个体产生并加倍成二倍体的单倍体，可以立即产生纯合系 [23]。远至玉米的 CENH3 也能替代拟南芥的蛋白，但变体在杂交中造成分离错误和基因组消除，原因在于快速进化的 N 端尾部（图 25.1） [16]。Maheshwari 等后来报告，即使 CENH3 蛋白序列极度分化，拟南芥的着丝粒位置也不改变 [92]。Ravi 等发现，快速进化的着丝粒特异性组蛋白在 *Arabidopsis thaliana* 中有严格的功能要求 [115]。CENH3 着丝粒靶向结构域中的一个单点氨基酸替换会降低大麦、甜菜和拟南芥中的着丝粒装载，并且在互补的 *cenh3* 突变体与野生型拟南芥杂交后得到了单倍体 [93]。在大麦杂种中，造成着丝粒失活和单亲染色体消除的是 CENH3 蛋白从着丝粒丢失，而不是 CENH3 基因的单亲沉默 [100]。Britt 和 Kuppu 综述了 CENH3 作为单倍体诱导工具 [101]。Kelliher 等检验了用于玉米母本单倍体诱导的 CENH3 尾部交换转基因互补 [116]。这些育种方法利用的是受精后的着丝粒失败。它们并不测量向卵细胞的偏向分离。

### 25.6.3 着丝粒的面貌

长读长组装把植物着丝粒解析为兆碱基规模的卫星阵列，它们高度甲基化，并被反转录转座子入侵 [21, 22]。一份近乎完整的 *Arabidopsis thaliana* 基因组组装是该物种的又一份序列图谱；它并不测量驱动 [112]。在 *A. thaliana* 中，同一种长约 178 bp 的卫星在 Col-CEN 组装中称为 CEN180，在后来的泛着丝粒组装中称为 AthCEN178 [21, 22]。来自 282 个物种的串联重复表明，高拷贝着丝粒重复几乎存在于所有动植物基因组中，但超过约 5000 万年的分化后几乎没有序列保守性 [24]。在玉米及其野生近缘种（*Z. mays parviglumis*、*Z. mays mexicana*、*Z. mays huehuetenangensis*）中，许多约 2 Mb 的着丝粒结构复杂且位置稳定 [35]，而近交被识别为玉米着丝粒重复替换的主要驱动因素 [36]。水稻着丝粒由 155-bp 卫星 CentO 占据，在 12 条水稻着丝粒中长度从 65 kb 到 2 Mb 不等，同时还被一种着丝粒特异性反转录转座子占据 [107]。玉米着丝粒核心含有 CentC 阵列和反转录转座子 CRM 簇 [108]。B73-Ab10 的无缺口玉米组装包括 53 Mb 的 Ab10 单倍型，并表明 CentC、knob180 和 TR-1 阵列是不连续的，且经常被反转录元件间隔 [111]。Lermontova 等发现，拟南芥 CENH3 的装载主要发生在 G2 期，并且需要组蛋白折叠区 [121]。这些面貌描述的是 DNA。它们并不测量驱动。

### 25.6.4 葡萄

葡萄参考基因型 PN40024 的端粒到端粒组装注释了 19 个着丝粒 [25]，无缺口的无核白（Thompson Seedless）组装预测了全部端粒和着丝粒 [26]。PN40024 组装比 12X.v0 版本长 69 Mb，并注释了 67% 的重复序列、19 个着丝粒和 36 个端粒 [25]。无核白组装把全部 19 条染色体表示为无缺口的连续序列 [26]。在 23 个黑比诺克隆之间，结构变异主要与重复 DNA 有关，其中包括着丝粒重复 [27]。这些葡萄组装都没有测量着丝粒驱动。

### 25.6.5 无性繁殖

驱动只发生在雌性减数分裂中。用插条保存的葡萄品种不经过减数分裂，因此着丝粒在克隆中无法驱动，只能在育种的实生世代中驱动；克隆之间的着丝粒差异，例如黑比诺克隆之间发现的差异，必然产生于有丝分裂 [27]。葡萄已被无性繁殖数百年至数千年 [27]。

### 25.6.6 拟南芥、水稻、玉米和人类序列作为图谱

拟南芥 CEN180/AthCEN178 阵列、ATHILA 入侵、水稻 CentO、玉米 CentC 以及人类 T2T-CHM13 α-卫星高阶重复，现在都已在序列分辨率上得到图谱 [21, 22, 30, 107, 108]。人类 α-卫星因其与内动粒蛋白的相互作用，被当作人类着丝粒的遗传学定义 [74]。Schueler 等表明，DXZ1 DNA 足以支持人类 X 染色体的着丝粒功能，并且阵列交界处分化的重复单元提供了不等交换作为同质化力量的证据 [77]。同一小组后来描述了灵长类 X 着丝粒的渐进近端扩张 [78]。这些图谱是可以在其上建立驱动检验的底物。它们本身不是检验。

## 25.7 用公开数据检验

### 25.7.1 数据

用于检验着丝粒驱动的公开数据包括解析了着丝粒的端粒到端粒和长读长基因组组装 [21, 22, 25]、串联重复目录 [24]、跨物种的 CenH3 和 CENP-C 序列 [4, 20]、已发表的杂交分离数据 [12, 67]，以及核型表 [14, 15]。人类 T2T-CHM13 提供了完整的着丝粒卫星阵列 [29, 30]。第二套完整的人类着丝粒显示，与独特侧翼相比单核苷酸变异至少增加 4.1 倍，大小变化可达 3 倍 [63]。

### 25.7.2 工具

相关工具包括用于基因组组装的着丝粒和端粒识别软件，例如 quarTeT 的 CentroMiner [28]；检测正选择的密码子替换模型 [20, 70]；以及染色体数目的系统发育模型 [15]。quarTeT 目前包括 AssemblyMapper、GapFiller、TeloExplorer 和 CentroMiner [28]。

### 25.7.3 分析

(1) 比较同源着丝粒的卫星阵列大小，并检验较大阵列在杂交中是否被过度传递 [9, 12]。(2) 在有和没有不对称雌性减数分裂的类群中检验 CenH3 的正选择 [4, 20, 70]。(3) 在系统发育上把核型变化与着丝粒类型联系起来 [15]。脚本 [`scripts/ch25_centromere_drive_figures.py`](../scripts/ch25_centromere_drive_figures.py) 计算纯合子承担适合度代价时驱动等位基因最终稳定的频率（图 25.2）。脚本 [`scripts/fig25_3_female_meiosis_drive.py`](../scripts/fig25_3_female_meiosis_drive.py) 绘制雌性减数分裂机制（图 25.3）。脚本 [`scripts/fig25_4_satellite_turnover_routes.py`](../scripts/fig25_4_satellite_turnover_routes.py) 绘制本身并不测量驱动的卫星更替途径（图 25.4）。脚本 [`scripts/fig25_5_female_male_meiosis_cost.py`](../scripts/fig25_5_female_male_meiosis_cost.py) 把雌性和雄性减数分裂以及性别特异的纯合代价分开（图 25.5）。脚本 [`scripts/fig25_6_satellite_cenpa_suppressor.py`](../scripts/fig25_6_satellite_cenpa_suppressor.py) 示意卫星扩张、CENP-A 占据和抑制因子恢复（图 25.6）。完整组装可以为步骤 (1) 提供阵列大小。传递仍然必须在杂交中计数。

### 25.7.4 什么结果会推翻理论

如果在许多物种中，大小差异悬殊的同源着丝粒仍按孟德尔比例分离，且在没有不对称减数分裂的谱系中 CenH3 的适应性进化同样常见，那么该假说将被推翻。

## 25.8 近年新发现（2015–2026）

### 25.8.1 完整的着丝粒序列

长读长测序解析了早期参考基因组未能完成的完整着丝粒卫星阵列。在人类中，对完全性葡萄胎 CHM13 进行的超长读长纳米孔测序产生了无缺口的端粒到端粒 X 染色体，填补了 GRCh38 中的 29 个缺口，重建了约 3.1 Mb 的着丝粒卫星阵列，并实现了跨串联重复的甲基化图谱绘制 [32]。完整的人类 8 号染色体填补了五个缺口，其中包括一段 2.08 Mb 的 α-卫星阵列，该阵列普遍甲基化，仅一段富含 CENP-A 核小体的 73 kb 低甲基化区域除外，这与动粒位置一致 [31]。将该位点与黑猩猩、猩猩和猕猴的直系同源 8 号染色体着丝粒组装进行比较表明，高阶 α-卫星结构在大型类人猿祖先中以分层对称性进化而来，并估计着丝粒卫星的突变率加快至独特序列的 2.2 倍以上 [31]。

随后，Telomere-to-Telomere 联盟完成了包含 30.55 亿个碱基对的人类基因组 T2T-CHM13，补齐了基因组中剩余的 8%，为除 Y 染色体外的所有染色体提供了无缺口组装，并完成了全部着丝粒卫星阵列 [29]。T2T-CHM13 的图谱表明，着丝粒周围和着丝粒重复序列占人类基因组的 6.2%（189.9 兆碱基），揭示了多兆碱基结构重排（其中包括活性阵列中的重排），将着丝粒位置与邻近 DNA 中的分层重复扩张联系起来，并在多样化个体样本集中记录了人类 X 着丝粒的高水平结构、表观遗传和序列变异 [30]。最近扩张的 α-卫星重复更可能结合 CENP-A，并与 CpG 甲基化降低相一致；CENP-A 通常、但并非一律富集在年轻且近期扩张的重复上（图 25.4b） [30]。对 T2T-CHM13 的从头重复注释识别出此前未知的卫星阵列，并描绘了包括着丝粒在内的重复序列的 CpG 甲基化 [89]。同一组装的表观遗传图谱探测了六个多样化个体中人类着丝粒的 CpG 甲基化，并估计了动粒定位的变异性 [90]。

第二套完整的人类着丝粒显示，与独特侧翼相比单核苷酸变异至少增加 4.1 倍，大小变化可达 3 倍，并且由于新的 α-卫星高阶重复，45.8% 的着丝粒序列无法用标准方法可靠比对 [63]。来自 HG002 的完整 62,460,029 碱基对人类 Y 染色体完成了最后一条未完成的人类染色体 [79]。来自 47 个定相二倍体组装的人类泛基因组草图捕获了结构复杂位点上的变异 [80]。无缺口组装现在也覆盖了非人猿类。倭黑猩猩、黑猩猩、西部低地大猩猩、婆罗洲猩猩、苏门答腊猩猩和合趾猿的完整 X 和 Y 染色体组装表明，与更稳定的 X 染色体相比，Y 染色体大小多变、高度重排，且富含卫星序列、回文序列、转座子和扩增子 [34]。这六种猿类的单倍型解析基因组完成了 215 条无缺口染色体（每 2.7 兆碱基 <1 个错误），使无参考偏倚的着丝粒 DNA 比较成为可能 [33]。在灵长类之外，长读长组装解析了拟南芥 [21, 22] 和葡萄的着丝粒 [25, 26]。尽管这些人类和猿类组装并未测量着丝粒驱动，但完整序列建立了基线，可能有助于检验着丝粒变异如何影响传递。

### 25.8.2 减数分裂驱动的普遍程度

一个核心问题是，减数分裂驱动在有性真核生物中有多普遍。Lindholm 等指出，只要二倍体生物产生单倍体阶段，来自减数分裂驱动元件的基因组冲突就可能发生，并可能对配子发生、育性、个体行为、交配系统、群体存活和生殖隔离产生进化影响 [37]。在从植物到哺乳动物的真核生物中，减数分裂驱动元件迫使自身传递到超过一半（有时是全部）的功能配子中，往往带来高昂的育性代价 [38]。

近期综述强调，已有记录的减数分裂驱动元件涵盖多种机制，而不仅仅是着丝粒竞争。杀手减数分裂驱动元件在广泛的真核生物类群中均有分类记录，它们在杂合子中通过摧毁原本可存活但缺少该驱动元件的减数分裂产物来获得传递优势 [39]。在减数分裂驱动尤为突出的 *Drosophila* 中，雄性精子杀手往往由基因重复进化而来，靶向异染色质连锁位点，并在异染色质调控、小 RNA 通路和核转运通路上趋同 [40]。相比之下，雌性减数分裂驱动在雌性减数分裂期间改变染色体向卵细胞的分离；尽管相关实例已知数十年，但动物和植物模型中的分子机制直到近期才开始显现 [41]。

家鼠研究现已表明，尽管存在适合度代价，雌性减数分裂驱动元件仍能快速发生选择性清除 [43]。在小鼠 2 号染色体（76.9–86.2 Mb）上，WSB/EiJ 等位基因杂合雌性中的母系传递比例偏斜是由 *R2d2* 处一段 127 kb 片段的拷贝数增加引起的，其拷贝数在经典品系中为零，在野生来源品系中超过 30 个；敲除大多数 *R2d2* 拷贝可恢复孟德尔分离，而偏斜取决于遗传背景和非连锁偏斜因子位点，并与窝产仔数呈负相关 [42]。高拷贝 *R2d2* 等位基因在自然家鼠群体中表现出与自私选择性清除一致的特征，并且尽管降低了母体窝产仔数，它们在大多数封闭远交育种群体中的固定速度仍快于遗传漂变所能解释的水平 [43]。与 *Mimulus* 中的着丝粒相关驱动 [13] 和玉米中的结节驱动 [19] 一道，这些结果表明多样的驱动元件能够重塑群体，同时也留下了一个尚未解决的问题：自然界的驱动中有多大比例涉及着丝粒。*R2d2* 是一种雌性减数分裂驱动元件。描述它的论文并没有把它鉴定为小鼠卫星那种着丝粒强度竞争 [42, 43]。

### 25.8.3 蛋白进化、全着丝粒检验和植物组装

Zedek 和 Bureš 比较了十七个真核类群中 CenH3 受正选择的频率，发现有不对称减数分裂的类群中适应性进化远多于只有对称减数分裂的类群 [70]。同一作者发现 *Luzula* 中 CenH3 没有正选择 [69]。Krátká 等在莎草科中发现了相反的格局 [20]。2015 年之后的小鼠工作提供了微管去稳定通路、平行的抑制通路以及鼠亚科的适应性进化信号 [17, 48]。*Mimulus* 工作把一个自然驱动单倍型联系到 CenH3A 选择性清除，随后又联系到染色体规模的单倍型结构 [52, 61]。拟南芥泛着丝粒组装记录了卫星–ATHILA 循环 [21, 22]。这些结果加深了少数系统中的机制，并使普遍解释仍处于有争议状态。

## 25.9 常见错误

- 把卫星 DNA 的快速进化当作驱动的证据；同质化、不等交换、分子驱动和转座子入侵也会改变它 [22, 64, 66, 81]。
- 把卫星更替本身当作驱动的证据。阵列扩张、同质化和分层重复都可以在没有传递计数的情况下从序列描述 [22, 30, 64]。
- 忘记驱动需要不对称的减数分裂和纺锤体不对称 [7, 11]。
- 忽略适合度代价，而代价可以把驱动等位基因维持在中间频率 [13]。
- 把雄性适合度代价当作会自动阻止入侵。在图 25.5 的示意中，当 k > 0.50 时隐性代价并不能阻止入侵；它们仍可以设定内部平衡。
- 把 CENH3 引起的单倍体诱导当作驱动；它是受精后的基因组消除 [23]。
- 声称完整基因组组装测量了着丝粒驱动。T2T-CHM13、拟南芥 Col-CEN 和葡萄端粒到端粒组装解析的是序列；它们并不计数卵细胞 [21, 25, 29]。
- 把一项全着丝粒结果当作全着丝粒的结果。*Luzula* 显示 CenH3 没有正选择 [69]；莎草科显示与单着丝粒类群相当的正选择 [20]。
- 把核型计数当作细胞层面的驱动测量 [10, 14]。
- 把对该模型的综述当作一次新的传递实验来引用 [6]。

## 25.10 未解决的问题

### 25.10.1 在小鼠、沟酸浆和玉米之外，着丝粒驱动有多普遍？

着丝粒驱动的直接测量仍然稀少，使更广泛的主张依赖分子进化证据 [6]。尽管只要二倍体产生单倍体阶段，减数分裂驱动就可能发生 [37]，但已有记录的多样性中很大一部分由摧毁未继承驱动元件的配子的杀手驱动元件 [39] 和 *Drosophila* 精子杀手 [40] 构成。在更多具有不对称雌性减数分裂的动植物类群中测量杂交传递比例，可能有助于阐明着丝粒驱动究竟有多普遍。

### 25.10.2 全着丝粒植物是否经历驱动？如果没有，它们的 CenH3 为什么会适应性进化？

*Luzula* 显示 CenH3 没有正选择，Zedek 和 Bureš 将其读作与全着丝粒染色体抑制驱动相一致 [69]。在 35 个全着丝粒莎草科物种中，CenH3 受正选择的频率与单着丝粒类群相当，这使得这些染色体是否经历驱动、或者 CenH3 是否因其他原因进化仍未定论 [20]。在 *Rhynchospora pubera* 中，基于重复的着丝粒单元散布于常染色质中 [57]；三个 *Rhynchospora* 基因组将着丝粒功能分布在数千个基于重复的单元上 [54]，而且全着丝粒染色体能够进行倒置减数分裂 [55, 94]。在全着丝粒植物杂交中进行直接传递测量，可能有助于阐明驱动是否在这些谱系中起作用。

### 25.10.3 在着丝粒更替中，驱动与转座子入侵如何相互作用？

在拟南芥中，着丝粒经历卫星同质化和 ATHILA 反转录转座子入侵的循环 [22]。诸如 T2T-CHM13 等完整人类组装解析了全部着丝粒卫星阵列 [29]，并揭示了多兆碱基重排和分层重复扩张 [30]，而在 *Drosophila obscura* 群中，着丝粒移动伴随快速的卫星更替 [58]。不等交换和分子驱动提供了并不需要传递优势的序列层面途径 [64, 66]。比较有和没有测得雌性减数分裂驱动的近缘谱系的完整着丝粒组装，可能有助于阐明转座子入侵、重复同质化和驱动如何相互作用。

### 25.10.4 分化的着丝粒是否促成物种之间的生殖隔离？

Henikoff、Ahmad 和 Malik 提出，快速进化的着丝粒组分之间的不亲和可能促成生殖隔离 [1]，而自然的 CENH3 差异在拟南芥杂种中造成分离错误和基因组消除 [16]。2009 年，研究表明 *Drosophila melanogaster* 特有的 359-bp X 染色体卫星区段在与 *D. simulans* 的杂种中造成有丝分裂缺陷和杂种致死 [60]，而协同进化的 CENP-A 和 CAL1 结构域在 *Drosophila* 中介导谱系特异性的沉积 [51]。确定这类不亲和是由驱动还是独立分化产生的，将有助于阐明它们在物种形成中的作用。

### 25.10.5 着丝粒驱动是否为着丝粒快速进化的普遍原因？

黄花沟酸浆和小鼠模型表明存在雌性着丝粒驱动 [46]，机理研究识别出皮层 CDC42 信号、较强着丝粒在皮层附近的优先脱离以及扩张卫星对蛋白质的增强招募 [44]。然而，着丝粒驱动是否引发着丝粒蛋白的快速进化仍不清楚 [44]，且涵盖真核生物的普遍假说仍是一种推断 [4, 6]。其他力量也在起作用：频繁的着丝粒近端断裂修复很可能在不同着丝粒结构中促成快速的序列进化 [53]，全着丝粒莎草科表现出 CenH3 的正选择 [20]，*Luzula* 则没有 [69]，拟南芥着丝粒经历卫星同质化和 ATHILA 入侵的循环 [22]，而不等交换可以在没有驱动的情况下产生串联重复 [64]。对比对称与不对称减数分裂中着丝粒更替和蛋白分化的比较研究，可能有助于解决驱动在多大程度上解释着丝粒快速进化的问题。

### 25.10.6 全着丝粒物种如何避免着丝粒驱动？

全着丝粒染色体沿染色体轴携带多个动粒，在植物、昆虫、蛛形纲和线虫中多次进化（目前已报道约 800 个物种），并可能限制交叉数目和引起倒置减数分裂 [55]。对超过 50,000 个真核物种的系统发育分析推断，从全着丝粒向单着丝粒转变的速率比反向转变高出两个数量级，而祖先状态不明确 [56]。在 *Rhynchospora* 中，基于重复的着丝粒单元散布于常染色质中 [57]，在全基因组范围内跨越数千个单元，并促进染色体融合 [54]。然而，这些结构研究并未检验全着丝粒物种是否避免了驱动。*Luzula* 和莎草科在 CenH3 正选择上已经不一致 [20, 69]。在重复单元丰度不同的全着丝粒杂种中测量雌性减数分裂传递，可能有助于解决全着丝粒组织方式是否阻止着丝粒驱动的问题。

### 25.10.7 CENH3 在驱动下如何进化？

*Drosophila* Cid [2]、拟南芥 HTR12 N 端尾部 [3] 以及植物和哺乳动物 CENP-C [4] 的适应性进化，加上拟南芥中分化的 CENH3 N 端尾部所引起的杂种分离错误 [16]，表明着丝粒组蛋白发生快速变化。Cooper 和 Henikoff 发现 *Drosophila* CenH3 的尾部和组蛋白折叠区都有适应性进化 [86]。近期发现揭示了不同的路径。在 *Mimulus guttatus* 中，一个驱动修饰因子定位到 CenH3A，后者距今 <1000 年的选择性清除提示其与 *D* 驱动等位基因存在协同进化 [52]。在 *Drosophila* 中，CENP-A 环 1 与其分子伴侣 CAL1 的协同进化介导了谱系特异性的沉积，提示了另一种抑制途径 [51]；同时，至少四次独立的 *Cid* 重复产生了保留下来的、具有不同 N 端尾部的旁系同源基因，其中仅部分受到正选择 [50]。低水平转录和非 B 型 DNA 的形成也被提出能促进着丝粒核小体的装载 [53]。Henikoff 和 Furuyama 提出，着丝粒的表观遗传遗传进化为 CenH3 和其他着丝粒蛋白抵抗雌性减数分裂中自私着丝粒驱动的适应 [127]。Talbert 和 Henikoff 综述了作为表观基因组古老缠绕者的组蛋白变体 [125]。Drinnenberg、Henikoff 和 Malik 综述了动粒蛋白的进化周转 [126]。Henikoff 和 Furuyama 还综述了着丝粒核小体的非常规结构 [118]。将跨类群的功能测定与群体基因组学相结合，可能有助于阐明哪些路径在驱动下占主导地位。

## 图

![图 25.1](../figures/ch25/published/maheshwari2015_fig3.png)

**图 25.1.** 用全基因组测序鉴定非整倍体基因型。图中给出单株植物的照片，以及它在五条染色体上的 100 kb 区间剂量图和 1 Mb 区间 SNP 分析。红框表示着丝粒的相对位置。(A) 由 LoCENH3 介导的基因组消除杂交得到的二倍体 Col-0/Ler 杂种个体。(B–D) 三类主要非整倍体的例子：数目非整倍体染色体 (B)、截短的非整倍体染色体 (C) 和破碎的非整倍体染色体 (D)。(E–F) LoCENH3 (E) 和 BrCENH3 (F) 基因组消除杂交得到的非整倍体中，各类染色体变异所占的百分比。原样转载自 Maheshwari S, Tan EH, West A, et al. (2015) Naturally occurring differences in CENH3 affect chromosome segregation in zygotic mitosis of hybrids. *PLoS Genetics* 11:e1004970, Figure 3. https://doi.org/10.1371/journal.pgen.1004970。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 25.2](../figures/ch25/fig25_2_centromere_drive.png)

**图 25.2.** (a) 驱动等位基因 D 最终稳定的频率。D 被传给杂合雌性卵细胞的比例为 k，经雄性正常传递，并使 DD 纯合子在两性中的育性降低 s；图中分别为 55:45、58:42 和 65:35 的驱动。灰带表示野生 *Mimulus guttatus* 群体中 58:42 驱动等位基因 32–40% 的频率 [13]。代价模型经过简化，数值仅作示意。(b) 模型说明了什么。用 [`scripts/ch25_centromere_drive_figures.py`](../scripts/ch25_centromere_drive_figures.py) 生成；计算是确定性的。

![图 25.3](../figures/ch25/fig25_3_female_meiosis_drive.png)

**图 25.3.** 雌性减数分裂中的着丝粒驱动。(a) 杂合子减数分裂 I 不对称的示意图。一个二价体中，较弱的同源染色体朝向皮层、极体一侧，较强的同源染色体着丝粒含有更多 CENP-A、卫星更大，朝向卵细胞极 [9, 10]。这一阶段极体尚未排出。(b) 小鼠卵母细胞中的分子顺序：来自皮层的 CDC42 造成不对称的微管酪氨酸化；较强的着丝粒招募微管去稳定因子，脱离皮层微管，并留在卵细胞中 [11, 17]。用 [`scripts/fig25_3_female_meiosis_drive.py`](../scripts/fig25_3_female_meiosis_drive.py) 生成。

![图 25.4](../figures/ch25/fig25_4_satellite_turnover_routes.png)

**图 25.4.** 本身并不测量驱动的卫星更替途径。(a) 拟南芥着丝粒循环：AthCEN178 / CEN180 卫星阵列经同质化形成新卫星，随后被 ATHILA 反转录转座子入侵并打乱阵列 [21, 22]。(b) 人类 T2T 着丝粒组织：分层的 α-卫星扩张，中央是含 CENP-A 的低甲基化活性核心，两侧是较老的层次 [30]。用 [`scripts/fig25_4_satellite_turnover_routes.py`](../scripts/fig25_4_satellite_turnover_routes.py) 生成。

![图 25.5](../figures/ch25/fig25_5_female_male_meiosis_cost.png)

**图 25.5.** 雌性与雄性减数分裂以及性别特异的纯合代价。(a) 雌性减数分裂产生四个产物，其中一个成为卵细胞，三个成为极体；雄性减数分裂产生四个有功能的配子。两性中的孟德尔传递均为 0.50。具有 Fishman 和 Saunders 2008 种内 *Mimulus* 比例的驱动等位基因，在雌性减数分裂中 k = 0.58，经雄性传递为 0.50 [12]。驱动需要卵细胞与极体的不对称。(b) 从频率 0.01、k = 0.58 出发的轨迹。无代价时，首次超过 0.5 的世代为 60，第 200 代频率为 0.999992，平衡值为 1.000000。仅有雌性代价 sf = 0.50 时，频率从未超过 0.5，第 200 代为 0.319970，平衡值为 0.320000。仅有雄性代价 sm = 0.40 时，频率从未超过 0.5，第 200 代为 0.382807，平衡值为 0.382864。两性同时有代价、sf = 0.50 且 sm = 0.40 时，第 200 代频率为 0.178795，平衡值为 0.178798。(c) 在 sf = 0.10 时平衡值对雄性纯合代价的变化。k = 0.58 且 sm = 0.40 时平衡值为 0.315942。k = 0.58 在 sm 从 0.296 到 0.392 时进入观测到的 0.32–0.40 频率带 [13]。(d) 当 k > 0.50 时，隐性代价并不能阻止入侵；稀有增长因子接近 k + 0.5。代价模型仅作示意，并未拟合到 *Mimulus*。用 [`scripts/fig25_5_female_male_meiosis_cost.py`](../scripts/fig25_5_female_male_meiosis_cost.py) 生成；计算是确定性的。

![图 25.6](../figures/ch25/fig25_6_satellite_cenpa_suppressor.png)

**图 25.6.** 卫星扩张、CENP-A 占据和抑制因子恢复。(a) 已发表的小卫星纤维长度为 CF-1 30 ± 13 μm 和 CHPO 4.7 ± 1.6 μm [9]；纤维长度比为 6.382979。占据模型 O(L) = L / (L + 8 μm) 给出 O(4.7) = 0.370079、O(30) = 0.789474、占据比 2.133259 以及模型 k = 0.680843。(b) 传递 k = rho / (rho + 1)：rho 取 1、1.5、2、3 和 6 时，k 分别为 0.500000、0.600000、0.666667、0.750000 和 0.857143。(c) 抑制因子缩小占据差异；在 r = 1 时，k 回到 0.500000。(d) 协同同质化在 8 轮中把一致性从 0.500000 提高到 0.971176，同时阵列长度保持 16 个区段。分层扩张产生的各层一致性为 0.589560、0.693600、0.816000 和 0.960000，均值为 0.764790。占据曲线和一致性曲线仅作示意，并不是对 CENP-A 表的拟合。用 [`scripts/fig25_6_satellite_cenpa_suppressor.py`](../scripts/fig25_6_satellite_cenpa_suppressor.py) 生成；计算是确定性的。

## 参考文献

1. Henikoff S, Ahmad K, Malik HS (2001) The Centromere Paradox: Stable Inheritance with Rapidly Evolving DNA. *Science* 293:1098-1102. https://doi.org/10.1126/science.1062939
2. Malik HS, Henikoff S (2001) Adaptive Evolution of Cid, a Centromere-Specific Histone in Drosophila. *Genetics* 157:1293-1298. https://doi.org/10.1093/genetics/157.3.1293
3. Talbert PB, Masuelli R, Tyagi AP, et al. (2002) Centromeric Localization and Adaptive Evolution of an Arabidopsis Histone H3 Variant. *The Plant Cell* 14:1053-1066. https://doi.org/10.1105/tpc.010425
4. Talbert PB, Bryson TD, Henikoff S (2004) Adaptive evolution of centromere proteins in plants and animals. *Journal of Biology* 3:18. https://doi.org/10.1186/jbiol11
5. Henikoff S, Malik HS (2002) Centromeres: Selfish drivers. *Nature* 417:227. https://doi.org/10.1038/417227a
6. Malik HS (2009) The Centromere-Drive Hypothesis: A Simple Basis for Centromere Complexity. *Progress in Molecular and Subcellular Biology* 48:33-52. https://doi.org/10.1007/978-3-642-00182-6_2
7. Pardo-Manuel de Villena F, Sapienza C (2001) Nonrandom segregation during meiosis: the unfairness of females. *Mammalian Genome* 12:331-339. https://doi.org/10.1007/s003350040003
8. Buckler ES, Phelps-Durr TL, Buckler CSK, et al. (1999) Meiotic Drive of Chromosomal Knobs Reshaped the Maize Genome. *Genetics* 153:415-426. https://doi.org/10.1093/genetics/153.1.415
9. Iwata-Otsubo A, Dawicki-McKenna JM, Akera T, et al. (2017) Expanded Satellite Repeats Amplify a Discrete CENP-A Nucleosome Assembly Site on Chromosomes that Drive in Female Meiosis. *Current Biology* 27:2365-2373.e8. https://doi.org/10.1016/j.cub.2017.06.069
10. Chmátal L, Gabriel SI, Mitsainas GP, et al. (2014) Centromere Strength Provides the Cell Biological Basis for Meiotic Drive and Karyotype Evolution in Mice. *Current Biology* 24:2295-2300. https://doi.org/10.1016/j.cub.2014.08.017
11. Akera T, Chmátal L, Trimm E, et al. (2017) Spindle asymmetry drives non-Mendelian chromosome segregation. *Science* 358:668-672. https://doi.org/10.1126/science.aan0092
12. Fishman L, Saunders A (2008) Centromere-Associated Female Meiotic Drive Entails Male Fitness Costs in Monkeyflowers. *Science* 322:1559-1562. https://doi.org/10.1126/science.1161406
13. Fishman L, Kelly JK (2015) Centromere-associated meiotic drive and female fitness variation in Mimulus. *Evolution* 69:1208-1218. https://doi.org/10.1111/evo.12661
14. Pardo-Manuel de Villena F, Sapienza C (2001) Female Meiosis Drives Karyotypic Evolution in Mammals. *Genetics* 159:1179-1189. https://doi.org/10.1093/genetics/159.3.1179
15. Blackmon H, Justison J, Mayrose I, et al. (2019) Meiotic drive shapes rates of karyotype evolution in mammals. *Evolution* 73:511-523. https://doi.org/10.1111/evo.13682
16. Maheshwari S, Tan EH, West A, et al. (2015) Naturally Occurring Differences in CENH3 Affect Chromosome Segregation in Zygotic Mitosis of Hybrids. *PLOS Genetics* 11:e1004970. https://doi.org/10.1371/journal.pgen.1004970
17. Akera T, Trimm E, Lampson MA (2019) Molecular Strategies of Meiotic Cheating by Selfish Centromeres. *Cell* 178:1132-1144.e10. https://doi.org/10.1016/j.cell.2019.07.001
18. Lampson MA, Black BE (2017) Cellular and Molecular Mechanisms of Centromere Drive. *Cold Spring Harbor Symposia on Quantitative Biology* 82:249-257. https://doi.org/10.1101/sqb.2017.82.034298
19. Dawe RK, Lowry EG, Gent JI, et al. (2018) A Kinesin-14 Motor Activates Neocentromeres to Promote Meiotic Drive in Maize. *Cell* 173:839-850.e18. https://doi.org/10.1016/j.cell.2018.03.009
20. Krátká M, Šmerda J, Lojdová K, et al. (2021) Holocentric Chromosomes Probably Do Not Prevent Centromere Drive in Cyperaceae. *Frontiers in Plant Science* 12:642661. https://doi.org/10.3389/fpls.2021.642661
21. Naish M, Alonge M, Wlodzimierz P, et al. (2021) The genetic and epigenetic landscape of the Arabidopsis centromeres. *Science* 374:eabi7489. https://doi.org/10.1126/science.abi7489
22. Wlodzimierz P, Rabanal FA, Burns R, et al. (2023) Cycles of satellite and transposon evolution in Arabidopsis centromeres. *Nature* 618:557-565. https://doi.org/10.1038/s41586-023-06062-z
23. Ravi M, Chan SWL (2010) Haploid plants produced by centromere-mediated genome elimination. *Nature* 464:615-618. https://doi.org/10.1038/nature08842
24. Melters DP, Bradnam KR, Young HA, et al. (2013) Comparative analysis of tandem repeats from hundreds of species reveals unique insights into centromere evolution. *Genome Biology* 14:R10. https://doi.org/10.1186/gb-2013-14-1-r10
25. Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10:uhad061. https://doi.org/10.1093/hr/uhad061
26. Wang X, Tu M, Wang Y, et al. (2024) Telomere-to-telomere and gap-free genome assembly of a susceptible grapevine species (Thompson Seedless) to facilitate grape functional genomics. *Horticulture Research* 11:uhad260. https://doi.org/10.1093/hr/uhad260
27. Callipo P, Robinson H, Schmidt M, et al. (2026) A dual genome-methylome map of clonal evolution in grapevine. *Genome Biology* 27:221. https://doi.org/10.1186/s13059-026-04184-x
28. Lin Y, Ye C, Li X, et al. (2023) quarTeT: a telomere-to-telomere toolkit for gap-free genome assembly and centromeric repeat identification. *Horticulture Research* 10:uhad127. https://doi.org/10.1093/hr/uhad127
29. Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
30. Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376:eabl4178. https://doi.org/10.1126/science.abl4178
31. Logsdon GA, Vollger MR, Hsieh P, et al. (2021) The structure, function and evolution of a complete human chromosome 8. *Nature* 593:101-107. https://doi.org/10.1038/s41586-021-03420-7
32. Miga KH, Koren S, Rhie A, et al. (2020) Telomere-to-telomere assembly of a complete human X chromosome. *Nature* 585:79-84. https://doi.org/10.1038/s41586-020-2547-7
33. Yoo D, Rhie A, Hebbar P, et al. (2025) Complete sequencing of ape genomes. *Nature* 641:401-418. https://doi.org/10.1038/s41586-025-08816-3
34. Makova KD, Pickett BD, Harris RS, et al. (2024) The complete sequence and comparative analysis of ape sex chromosomes. *Nature* 630:401-411. https://doi.org/10.1038/s41586-024-07473-2
35. Gent JI, Wang N, Dawe RK (2017) Stable centromere positioning in diverse sequence contexts of complex and satellite centromeres of maize and wild relatives. *Genome Biology* 18:121. https://doi.org/10.1186/s13059-017-1249-4
36. Schneider KL, Xie Z, Wolfgruber TK, et al. (2016) Inbreeding drives maize centromere evolution. *Proceedings of the National Academy of Sciences* 113:E987-E996. https://doi.org/10.1073/pnas.1522008113
37. Lindholm AK, Dyer KA, Firman RC, et al. (2016) The Ecology and Evolutionary Dynamics of Meiotic Drive. *Trends in Ecology & Evolution* 31:315-326. https://doi.org/10.1016/j.tree.2016.02.001
38. Zanders SE, Unckless RL (2019) Fertility Costs of Meiotic Drivers. *Current Biology* 29:R512-R520. https://doi.org/10.1016/j.cub.2019.03.046
39. Bravo Núñez MA, Nuckolls NL, Zanders SE (2018) Genetic Villains: Killer Meiotic Drivers. *Trends in Genetics* 34:424-433. https://doi.org/10.1016/j.tig.2018.02.003
40. Courret C, Chang CH, Wei KHC, et al. (2019) Meiotic drive mechanisms: lessons from Drosophila. *Proceedings of the Royal Society B: Biological Sciences* 286:20191430. https://doi.org/10.1098/rspb.2019.1430
41. Clark FE, Akera T (2021) Unravelling the mystery of female meiotic drive: where we are. *Open Biology* 11:210074. https://doi.org/10.1098/rsob.210074
42. Didion JP, Morgan AP, Clayshulte AMF, et al. (2015) A Multi-Megabase Copy Number Gain Causes Maternal Transmission Ratio Distortion on Mouse Chromosome 2. *PLOS Genetics* 11:e1004850. https://doi.org/10.1371/journal.pgen.1004850
43. Didion JP, Morgan AP, Yadgary L, et al. (2016) R2d2 Drives Selfish Sweeps in the House Mouse. *Molecular Biology and Evolution* 33:1381-1395. https://doi.org/10.1093/molbev/msw036
44. Kursel LE, Malik HS (2018) The cellular mechanisms and consequences of centromere drive. *Current Opinion in Cell Biology* 52:58-65. https://doi.org/10.1016/j.ceb.2018.01.011
45. Rosin LF, Mellone BG (2017) Centromeres Drive a Hard Bargain. *Trends in Genetics* 33:101-117. https://doi.org/10.1016/j.tig.2016.12.001
46. Dudka D, Lampson MA (2022) Centromere drive: model systems and experimental progress. *Chromosome Research* 30:187-203. https://doi.org/10.1007/s10577-022-09696-3
47. Wu T, Lane SIR, Morgan SL, et al. (2018) Spindle tubulin and MTOC asymmetries may explain meiotic drive in oocytes. *Nature Communications* 9:2952. https://doi.org/10.1038/s41467-018-05338-7
48. Kumon T, Ma J, Akins RB, et al. (2021) Parallel pathways for recruiting effector proteins determine centromere drive and suppression. *Cell* 184:4904-4918.e11. https://doi.org/10.1016/j.cell.2021.07.037
49. Swentowsky KW, Gent JI, Lowry EG, et al. (2020) Distinct kinesin motors drive two types of maize neocentromeres. *Genes & Development* 34:1239-1251. https://doi.org/10.1101/gad.340679.120
50. Kursel LE, Malik HS (2017) Recurrent Gene Duplication Leads to Diverse Repertoires of Centromeric Histones in Drosophila Species. *Molecular Biology and Evolution* 34:1445-1462. https://doi.org/10.1093/molbev/msx091
51. Rosin L, Mellone BG (2016) Co-evolving CENP-A and CAL1 Domains Mediate Centromeric CENP-A Deposition across Drosophila Species. *Developmental Cell* 37:136-147. https://doi.org/10.1016/j.devcel.2016.03.021
52. Finseth FR, Nelson TC, Fishman L (2021) Selfish chromosomal drive shapes recent centromeric histone evolution in monkeyflowers. *PLOS Genetics* 17:e1009418. https://doi.org/10.1371/journal.pgen.1009418
53. Talbert PB, Henikoff S (2020) What makes a centromere? *Experimental Cell Research* 389:111895. https://doi.org/10.1016/j.yexcr.2020.111895
54. Hofstatter PG, Thangavel G, Lux T, et al. (2022) Repeat-based holocentromeres influence genome architecture and karyotype evolution. *Cell* 185:3153-3168.e18. https://doi.org/10.1016/j.cell.2022.06.045
55. Mandrioli M, Manicardi GC (2020) Holocentric chromosomes. *PLOS Genetics* 16:e1008918. https://doi.org/10.1371/journal.pgen.1008918
56. Escudero M, Márquez-Corro JI, Hipp AL (2016) The Phylogenetic Origins and Evolutionary History of Holocentric Chromosomes. *Systematic Botany* 41:580-585. https://doi.org/10.1600/036364416x692442
57. Marques A, Ribeiro T, Neumann P, et al. (2015) Holocentromeres in Rhynchospora are associated with genome-wide centromere-specific repeat arrays interspersed among euchromatin. *Proceedings of the National Academy of Sciences* 112:13633-13638. https://doi.org/10.1073/pnas.1512255112
58. Bracewell R, Chatla K, Nalley MJ, et al. (2019) Dynamic turnover of centromeres drives karyotype evolution in Drosophila. *eLife* 8:e49002. https://doi.org/10.7554/elife.49002
59. Malik HS, Henikoff S (2009) Major Evolutionary Transitions in Centromere Complexity. *Cell* 138:1067-1082. https://doi.org/10.1016/j.cell.2009.08.036
60. Ferree PM, Barbash DA (2009) Species-Specific Heterochromatin Prevents Mitotic Chromosome Segregation to Cause Hybrid Lethality in Drosophila. *PLoS Biology* 7:e1000234. https://doi.org/10.1371/journal.pbio.1000234
61. Stark-Dykema E, Finseth FR, Conner W, et al. (2026) More than a centromere: evolution of a structural supergene causing female meiotic drive in monkeyflowers. *GENETICS* iyag311. https://doi.org/10.1093/genetics/iyag311
62. Finseth F (2023) Female meiotic drive in plants: mechanisms and dynamics. *Current Opinion in Genetics & Development* 82:102101. https://doi.org/10.1016/j.gde.2023.102101
63. Logsdon GA, Rozanski AN, Ryabov F, et al. (2024) The variation and evolution of complete human centromeres. *Nature* 629:136-145. https://doi.org/10.1038/s41586-024-07278-3
64. Smith GP (1976) Evolution of Repeated DNA Sequences by Unequal Crossover. *Science* 191:528-535. https://doi.org/10.1126/science.1251186
65. Sandler L, Novitski E (1957) Meiotic Drive as an Evolutionary Force. *The American Naturalist* 91:105-110. https://doi.org/10.1086/281969
66. Dover G (1982) Molecular drive: a cohesive mode of species evolution. *Nature* 299:111-117. https://doi.org/10.1038/299111a0
67. Fishman L, Willis JH (2005) A Novel Meiotic Drive Locus Almost Completely Distorts Segregation in Mimulus (Monkeyflower) Hybrids. *Genetics* 169:347-353. https://doi.org/10.1534/genetics.104.032789
68. Schueler MG, Swanson W, Thomas PJ, et al. (2010) Adaptive Evolution of Foundation Kinetochore Proteins in Primates. *Molecular Biology and Evolution* 27:1585-1597. https://doi.org/10.1093/molbev/msq043
69. Zedek F, Bureš P (2016) Absence of positive selection on CenH3 in Luzula suggests that holokinetic chromosomes may suppress centromere drive. *Annals of Botany* 118:1347-1352. https://doi.org/10.1093/aob/mcw186
70. Zedek F, Bureš P (2016) CenH3 evolution reflects meiotic symmetry as predicted by the centromere drive model. *Scientific Reports* 6:33308. https://doi.org/10.1038/srep33308
71. Rhoades MM (1942) PREFERENTIAL SEGREGATION IN MAIZE. *Genetics* 27:395-407. https://doi.org/10.1093/genetics/27.4.395
72. Rhoades MM, Vilkomerson H (1942) On the Anaphase Movement of Chromosomes. *Proceedings of the National Academy of Sciences* 28:433-436. https://doi.org/10.1073/pnas.28.10.433
73. Yu HG, Hiatt EN, Chan A, et al. (1997) Neocentromere-mediated Chromosome Movement in Maize. *The Journal of Cell Biology* 139:831-840. https://doi.org/10.1083/jcb.139.4.831
74. Miga KH, Alexandrov IA (2021) Variation and Evolution of Human Centromeres: A Field Guide and Perspective. *Annual Review of Genetics* 55:583-602. https://doi.org/10.1146/annurev-genet-071719-020519
75. Hirsch CD, Wu Y, Yan H, et al. (2009) Lineage-Specific Adaptive Evolution of the Centromeric Protein CENH3 in Diploid and Allotetraploid Oryza Species. *Molecular Biology and Evolution* 26:2877-2885. https://doi.org/10.1093/molbev/msp208
76. Dawe RK (2022) The maize abnormal chromosome 10 meiotic drive haplotype: a review. *Chromosome Research* 30:205-216. https://doi.org/10.1007/s10577-022-09693-6
77. Schueler MG, Higgins AW, Rudd MK, et al. (2001) Genomic and Genetic Definition of a Functional Human Centromere. *Science* 294:109-115. https://doi.org/10.1126/science.1065042
78. Schueler MG, Dunn JM, Bird CP, et al. (2005) Progressive proximal expansion of the primate X chromosome centromere. *Proceedings of the National Academy of Sciences* 102:10563-10568. https://doi.org/10.1073/pnas.0503346102
79. Rhie A, Nurk S, Cechova M, et al. (2023) The complete sequence of a human Y chromosome. *Nature* 621:344-354. https://doi.org/10.1038/s41586-023-06457-y
80. Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
81. Elder JF, Turner BJ (1995) Concerted Evolution of Repetitive DNA Sequences in Eukaryotes. *The Quarterly Review of Biology* 70:297-320. https://doi.org/10.1086/419073
82. Dover GA (1986) Molecular drive in multigene families: How biological novelties arise, spread and are assimilated. *Trends in Genetics* 2:159-165. https://doi.org/10.1016/0168-9525(86)90211-8
83. Hiatt EN, Dawe RK (2003) Four Loci on Abnormal Chromosome 10 Contribute to Meiotic Drive in Maize. *Genetics* 164:699-709. https://doi.org/10.1093/genetics/164.2.699
84. Wolfgruber TK, Sharma A, Schneider KL, et al. (2009) Maize Centromere Structure and Evolution: Sequence Analysis of Centromeres 2 and 5 Reveals Dynamic Loci Shaped Primarily by Retrotransposons. *PLoS Genetics* 5:e1000743. https://doi.org/10.1371/journal.pgen.1000743
85. Zhong CX, Marshall JB, Topp C, et al. (2002) Centromeric Retroelements and Satellites Interact with Maize Kinetochore Protein CENH3. *The Plant Cell* 14:2825-2836. https://doi.org/10.1105/tpc.006106
86. Cooper JL, Henikoff S (2004) Adaptive Evolution of the Histone Fold Domain in Centromeric Histones. *Molecular Biology and Evolution* 21:1712-1718. https://doi.org/10.1093/molbev/msh179
87. Drinnenberg IA, deYoung D, Henikoff S, et al. (2014) Recurrent loss of CenH3 is associated with independent transitions to holocentricity in insects. *eLife* 3:e03676. https://doi.org/10.7554/eLife.03676
88. Charlesworth B, Sniegowski P, Stephan W (1994) The evolutionary dynamics of repetitive DNA in eukaryotes. *Nature* 371:215-220. https://doi.org/10.1038/371215a0
89. Hoyt SJ, Storer JM, Hartley GA, et al. (2022) From telomere to telomere: The transcriptional and epigenetic state of human repeat elements. *Science* 376:eabk3112. https://doi.org/10.1126/science.abk3112
90. Gershman A, Sauria MEG, Guitart X, et al. (2022) Epigenetic patterns in a complete human genome. *Science* 376:eabj5089. https://doi.org/10.1126/science.abj5089
91. Kanizay LB, Albert PS, Birchler JA, et al. (2013) Intragenomic Conflict Between the Two Major Knob Repeats of Maize. *Genetics* 194:81-89. https://doi.org/10.1534/genetics.112.148882
92. Maheshwari S, Ishii T, Brown CT, et al. (2017) Centromere location in Arabidopsis is unaltered by extreme divergence in CENH3 protein sequence. *Genome Research* 27:471-478. https://doi.org/10.1101/gr.214619.116
93. Karimi-Ashtiyani R, Ishii T, Niessen M, et al. (2015) Point mutation impairs centromeric CENH3 loading and induces haploid plants. *Proceedings of the National Academy of Sciences* 112:11211-11216. https://doi.org/10.1073/pnas.1504333112
94. Cabral G, Marques A, Schubert V, et al. (2014) Chiasmatic and achiasmatic inverted meiosis of plants with holocentric chromosomes. *Nature Communications* 5:5070. https://doi.org/10.1038/ncomms6070
95. Melters DP, Paliulis LV, Korf IF, et al. (2012) Holocentric chromosomes: convergent evolution, meiotic adaptations, and genomic analysis. *Chromosome Research* 20:579-593. https://doi.org/10.1007/s10577-012-9292-1
96. Plohl M, Luchetti A, Meštrović N, et al. (2008) Satellite DNAs between selfishness and functionality: Structure, genomics and evolution of tandem repeats in centromeric (hetero)chromatin. *Gene* 409:72-82. https://doi.org/10.1016/j.gene.2007.11.013
97. Garrido-Ramos M (2017) Satellite DNA: An Evolving Topic. *Genes* 8:230. https://doi.org/10.3390/genes8090230
98. Malik HS, Vermaak D, Henikoff S (2002) Recurrent evolution of DNA-binding motifs in the Drosophila centromeric histone. *Proceedings of the National Academy of Sciences* 99:1449-1454. https://doi.org/10.1073/pnas.032664299
99. Chen CC, Dechassa ML, Bettini E, et al. (2014) CAL1 is the Drosophila CENP-A assembly factor. *Journal of Cell Biology* 204:313-329. https://doi.org/10.1083/jcb.201305036
100. Sanei M, Pickering R, Kumke K, et al. (2011) Loss of centromeric histone H3 (CENH3) from centromeres precedes uniparental chromosome elimination in interspecific barley hybrids. *Proceedings of the National Academy of Sciences* 108:E498-E505. https://doi.org/10.1073/pnas.1103190108
101. Britt AB, Kuppu S (2016) Cenh3: An Emerging Player in Haploid Induction Technology. *Frontiers in Plant Science* 7:357. https://doi.org/10.3389/fpls.2016.00357
102. Peacock WJ, Dennis ES, Rhoades MM, et al. (1981) Highly repeated DNA sequence limited to knob heterochromatin in maize. *Proceedings of the National Academy of Sciences* 78:4490-4494. https://doi.org/10.1073/pnas.78.7.4490
103. Rhoades MM, Dempsey E (1966) THE EFFECT OF ABNORMAL CHROMOSOME 10 ON PREFERENTIAL SEGREGATION AND CROSSING OVER IN MAIZE. *Genetics* 53:989-1020. https://doi.org/10.1093/genetics/53.5.989
104. Nagaki K, Talbert PB, Zhong CX, et al. (2003) Chromatin Immunoprecipitation Reveals That the 180-bp Satellite Repeat Is the Key Functional DNA Element of Arabidopsis thaliana Centromeres. *Genetics* 163:1221-1225. https://doi.org/10.1093/genetics/163.3.1221
105. Copenhaver GP, Nickel K, Kuromori T, et al. (1999) Genetic Definition and Sequence Analysis of Arabidopsis Centromeres. *Science* 286:2468-2474. https://doi.org/10.1126/science.286.5449.2468
106. Nagaki K, Kashihara K, Murata M (2005) Visualization of Diffuse Centromeres with Centromere-Specific Histone H3 in the Holocentric Plant Luzula nivea. *The Plant Cell* 17:1886-1893. https://doi.org/10.1105/tpc.105.032961
107. Cheng Z, Dong F, Langdon T, et al. (2002) Functional Rice Centromeres Are Marked by a Satellite Repeat and a Centromere-Specific Retrotransposon. *The Plant Cell* 14:1691-1704. https://doi.org/10.1105/tpc.003079
108. Jin W, Melo JR, Nagaki K, et al. (2004) Maize Centromeres: Organization and Functional Adaptation in the Genetic Background of Oat. *The Plant Cell* 16:571-581. https://doi.org/10.1105/tpc.018937
109. Blower MD, Sullivan BA, Karpen GH (2002) Conserved Organization of Centromeric Chromatin in Flies and Humans. *Developmental Cell* 2:319-330. https://doi.org/10.1016/s1534-5807(02)00135-1
110. Bilinski P, Distor K, Gutierrez-Lopez J, et al. (2015) Diversity and evolution of centromere repeats in the maize genome. *Chromosoma* 124:57-65. https://doi.org/10.1007/s00412-014-0483-8
111. Liu J, Seetharam AS, Chougule K, et al. (2020) Gapless assembly of maize chromosomes using long-read technologies. *Genome Biology* 21:121. https://doi.org/10.1186/s13059-020-02029-9
112. Hou X, Wang D, Cheng Z, et al. (2022) A near-complete assembly of an Arabidopsis thaliana genome. *Molecular Plant* 15:1247-1250. https://doi.org/10.1016/j.molp.2022.05.014
113. Chmátal L, Yang K, Schultz RM, et al. (2015) Spatial Regulation of Kinetochore Microtubule Attachments by Destabilization at Spindle Poles in Meiosis I. *Current Biology* 25:1835-1841. https://doi.org/10.1016/j.cub.2015.05.013
114. Garagna S, Broccoli D, Redi CA, et al. (1995) Robertsonian metacentrics of the house mouse lose telomeric sequences but retain some minor satellite DNA in the pericentromeric area. *Chromosoma* 103:685-692. https://doi.org/10.1007/bf00344229
115. Ravi M, Kwong PN, Menorca RMG, et al. (2010) The Rapidly Evolving Centromere-Specific Histone Has Stringent Functional Requirements in Arabidopsis thaliana. *Genetics* 186:461-471. https://doi.org/10.1534/genetics.110.120337
116. Kelliher T, Starr D, Wang W, et al. (2016) Maternal Haploids Are Preferentially Induced by CENH3-tailswap Transgenic Complementation in Maize. *Frontiers in Plant Science* 7:414. https://doi.org/10.3389/fpls.2016.00414
117. McKinley KL, Cheeseman IM (2016) The molecular basis for centromere identity and function. *Nature Reviews Molecular Cell Biology* 17:16-29. https://doi.org/10.1038/nrm.2015.5
118. Henikoff S, Furuyama T (2012) The unconventional structure of centromeric nucleosomes. *Chromosoma* 121:341-352. https://doi.org/10.1007/s00412-012-0372-y
119. Emmerling MH (1959) PREFERENTIAL SEGREGATION OF STRUCTURALLY MODIFIED CHROMOSOMES IN MAIZE. *Genetics* 44:625-645. https://doi.org/10.1093/genetics/44.4.625
120. Henikoff S, Ahmad K, Platero JS, et al. (2000) Heterochromatic deposition of centromeric histone H3-like proteins. *Proceedings of the National Academy of Sciences* 97:716-721. https://doi.org/10.1073/pnas.97.2.716
121. Lermontova I, Schubert V, Fuchs J, et al. (2006) Loading of Arabidopsis Centromeric Histone CENH3 Occurs Mainly during G2 and Requires the Presence of the Histone Fold Domain. *The Plant Cell* 18:2443-2451. https://doi.org/10.1105/tpc.106.043174
122. Ahmad K, Henikoff S (2002) Histone H3 variants specify modes of chromatin assembly. *Proceedings of the National Academy of Sciences* 99:16477-16484. https://doi.org/10.1073/pnas.172403699
123. Malik HS, Bayes JJ (2006) Genetic conflicts during meiosis and the evolutionary origins of centromere complexity. *Biochemical Society Transactions* 34:569-573. https://doi.org/10.1042/BST0340569
124. Malik HS, Henikoff S (2002) Conflict begets complexity: the evolution of centromeres. *Current Opinion in Genetics & Development* 12:711-718. https://doi.org/10.1016/s0959-437x(02)00351-9
125. Talbert PB, Henikoff S (2010) Histone variants — ancient wrap artists of the epigenome. *Nature Reviews Molecular Cell Biology* 11:264-275. https://doi.org/10.1038/nrm2861
126. Drinnenberg IA, Henikoff S, Malik HS (2016) Evolutionary Turnover of Kinetochore Proteins: A Ship of Theseus?. *Trends in Cell Biology* 26:498-510. https://doi.org/10.1016/j.tcb.2016.01.005
127. Henikoff S, Furuyama T (2010) Epigenetic Inheritance of Centromeres. *Cold Spring Harbor Symposia on Quantitative Biology* 75:51-60. https://doi.org/10.1101/sqb.2010.75.001
