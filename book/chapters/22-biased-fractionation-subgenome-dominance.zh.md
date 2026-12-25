# 第 22 章 偏向性分级丢失与亚基因组优势

**地位：许多异源多倍化之后的偏向性分级丢失与亚基因组优势已验证；其成因部分验证。** 全基因组重复之后，大多数重复基因最终只保留一个拷贝。这一回归单拷贝的过程称为分级丢失。在许多多倍体中，基因缺失优先落在某一个亲本亚基因组上，而保留基因较多的一方同时维持较高的表达水平，即亚基因组优势（又称基因组优势）。玉米、拟南芥属、芸薹属、草莓、沟酸浆属和花生均呈现出这一格局，且表达偏向在杂交后的最初几代便已显现。但这一现象并不普遍。部分重复事件（很可能是同源多倍化）表现为无偏的基因丢失与对等的表达水平；六倍体小麦虽存在精细的亚基因组不对称，却缺乏单一的、类似玉米那样的全局优势基因组。邻近基因的转座子及其甲基化是目前解释优势的主要机制，但很可能并非唯一原因。

本仓库相关条目：[fractionation-diploidization-after-wgd](../../theories/fractionation-diploidization-after-wgd/THEORY.md)、[gene-balance-dosage](../../theories/gene-balance-dosage/THEORY.md)、[allopolyploidy-secondary-polyploidy](../../theories/allopolyploidy-secondary-polyploidy/THEORY.md)。

## 22.1 内容与历史

### 22.1.1 理论的陈述

玉米四倍化后的基因丢失并不随机。Woodhouse 等证明，该过程主要由短缺失机制驱动，即短正向重复之间的重组引发单基因缺失，且缺失在一个部分同源区段上的发生频率是另一区段的 2.3 倍（图 22.1 和图 22.5） [1]。在他们分析的 2,943 个高粱–玉米共线基因中，43% 仍以部分同源基因对的形式留存，68% 的区段表现出显著有偏的分级丢失；最佳拟合的缺失长度组合为 80% 单基因、15% 双基因和 5% 三基因事件 [1]。在 16 个两端均具侧翼序列的外显子内缺失中，缺失长度介于 5 bp 至 178 bp 之间，平均 25.9 bp，其中 15/16 位于丢失较多的部分同源区段上 [1]。Schnable 等随即发现，玉米中基因丢失较少的亚基因组同时表达更高，并将其命名为基因组优势 [2]。在保留的玉米部分同源基因对中，不同数据集的表达差异中位数在 1.8 至 2.8 倍之间，而 maize1 与 maize2 分别覆盖 1.26 Gb 与 0.75 Gb [2]。

Freeling 等提出，基因优先从表达较低的亚基因组流失，而亚基因组间的表达落差可能源于转座子抑制与邻近基因表达之间的权衡 [3]。这一权衡早有先例。此前在拟南芥 *Arabidopsis thaliana* 中已有观察显示，基因附近被甲基化的转座子与邻近基因表达降低相关，净化选择会优先从基因密集区域清除此类元件 [4]。在植物中，RNA 介导的 DNA 甲基化（RdDM）是将这类沉默甲基化（包括 CHH 甲基化）沉积到转座子上的主要小 RNA 通路 [5, 6]。Garsmeur 等据此将古多倍化事件分为两类：I 类伴随偏向性分级丢失与基因组优势，推测源自古老的异源四倍化；II 类则表现为分级丢失无偏、亚基因组等同，推测源自同源四倍化 [7]。

综合来看，该理论将异源多倍化后的两重不对称联系起来：分化的亲本亚基因组先出现表达偏向，随后的基因缺失再优先落在表达较低的隐性亚基因组上；相比之下，合并高度相似基因组的重复事件预期会保留等同的亚基因组。剂量平衡则构成另一重部分独立的约束。产物在复合物或调控网络中发挥作用的基因，在全基因组重复后倾向于保留两个部分同源拷贝，因此即使丢失有偏，保留基因对仍会聚集成簇 [8, 9, 10, 11]（图 22.3）。Ding 和 Chen 在综述多倍体植物与作物时指出，异源多倍体中的种间杂交可能诱发遗传与表观遗传变化，基因组加倍会放大这些效应 [12]。Chen 较早的综述则从顺式与反式调控、染色质修饰及 RNA 介导通路的角度剖析同一次基因组合并 [13]。Wendel 等后来将偏向性分级丢失梳理为一条先后序列：转座子邻近、表观遗传重编程与不等表达在先，有偏的基因丢失在后 [14]。

### 22.1.2 历史与关键论文

基因组测序早已揭示，大多数开花植物实为古多倍体，其重复基因多已回到单拷贝状态。这一规律并不限于植物。Wolfe 和 Shields 在酵母中找到了整个基因组经历古老重复的分子证据，说明全基因组重复后的分级丢失跨越了植物之外的谱系 [15]。比较拟南芥、杨树、葡萄与番木瓜这几个蔷薇类基因组，可以在其间定位出三次独立且已发生分级丢失的四倍化 [16]。拟南芥基因组序列本身便已揭示大片段重复 [17]，Vision、Brown 和 Tanksley 进一步推断该谱系经历了多轮基因组重复 [18]，Bowers 等随后借助染色体系统发育将这些事件定位在被子植物演化史中 [19]。在拟南芥最近一次四倍化之后，共线区块中尚有 28.6% 的基因保留成对拷贝；在 85% 的基因组范围内，一个部分同源区段成为优先分级丢失的对象，平均偏向约为 1.6，保留下来的基因岛富含相互连接的剂量敏感基因 [8]。Blanc 和 Wolfe 发现，此次多倍化产生的重复基因以不等速率发生功能分化 [20]；Maere 等针对真核生物基因重复与基因组重复建立模型，证明重复方式可以预测哪些功能类别能够存活 [21]；Freeling 随后系统阐明了为何这类相互连接基因的全基因组重复拷贝常获保留，同样的基因在串联重复之后却很少留存 [9]。

对 15 个基因组、6 次重复事件开展的基因丢失建模表明，除部分抗丢失区域外，丢失大体随机，但保留拷贝倾向于集中在一对染色体中的一条上 [22]。Sankoff 和 Zheng 进而指出，分级丢失是表观重排的一个主要来源，并将有偏丢失与亚基因组优势直接关联 [23]。这些比较分析排除了均匀丢失与纯随机丢失。究竟是什么使某一个亚基因组占优势，随之成为核心追问。2007 年，Gaeta 等在重新合成的甘蓝型油菜品系中观察到部分同源非相互易位的积累，表明早期异源多倍体可以在亲本染色体组之间直接交换区段 [24]。2014 年，Woodhouse 等报道，基因组优势可在数千万年间跨越连续多轮多倍化事件遗传 [25]。他们还发现，基因上游非编码转座子 DNA 上的 24 核苷酸 RNA 覆盖标记了白菜（*Brassica rapa*）和拟南芥的隐性亚基因组，而基因表达本身仅有很小的影响，由此提出假说，认为转座子负荷最低的二倍体亲本成为了优势亚基因组 [25]。

## 22.2 预测

### 22.2.1 丢失不均

异源多倍化之后，一个亚基因组保留的基因应显著多于另一方（图 22.2） [1, 7]。两类重复事件的对照十分清晰。Garsmeur 等以重复区段间基因计数的中位偏向比概括了这一分化：玉米（1.46）、芸薹属（1.47）、高粱（1.24）、苜蓿属（1.23）和拟南芥（1.17）等 I 类事件均高于大豆（1.03）、杨树（1.05）和香蕉（1.06）等 II 类事件（图 22.4a） [7]。在白菜中，Cheng 等统计到丢失最少的亚基因组保留 10,606 个共线基因，中间亚基因组为 7,037 个，丢失最多的亚基因组为 6,073 个，相应比值依次为 1.507、1.746 和 1.159（图 22.6a） [26]。

### 22.2.2 表达在先

表达分化走在基因丢失前面。优势亚基因组理应保持更高的基因表达，且这种表达优势应在基因丢失之前、杂交后不久即出现 [2, 27]。Edger 等在沟酸浆属中的观测印证了这一点：分化基因组一经杂交，亚基因组表达优势便立即出现，并在后续世代中持续增强 [27]。分析时必须区分两类指标：部分同源基因表达偏向反映基因对内部倾向于哪一个亲本，而表达水平优势衡量杂种总表达量等于某一亲本、等于双亲均值，抑或两者皆非，二者彼此独立 [28, 29]。此外，Wittkopp、Haerum 和 Clark 通过比较亲本与杂种的等位基因特异性表达，将顺式与反式调控分化剥离开来；在将亚基因组范围的表达偏向归因于局部序列特征前，需先完成这一测定，以排除共享调控因子的效应 [30, 31, 32]。

### 22.2.3 机制

隐性亚基因组上的拷贝主要经由短缺失流失 [1]。这一机制在植物中早有先兆。短正向重复之间的非法重组能够从植物基因组中清除 DNA 序列，包括反转录转座子 [33]；在分级丢失的短缺失解释提出之前，玉米直系同源区段中的基因丢失与移位便已清晰可见 [34]。倘若表达差异确由转座子沉默设定，隐性亚基因组上的基因就应更靠近被甲基化的转座子，且 24 核苷酸 RNA 应优先覆盖其上游的转座子 DNA [25, 4, 5]（图 22.3a）。Slotkin 和 Martienssen 综述了转座子的表观遗传调控机制，Lisch 则系统梳理了植物中的同一控制体系 [35, 36]。

剂量敏感基因对仍应比其他基因对更常在两个亚基因组上同时保留 [8, 9]（图 22.3b）。表观遗传变化同样可跨越世代。Ding 和 Chen 指出，部分表观遗传变化一旦稳定下来，便能作为表观等位基因传递给后代，并接受自然选择、适应与驯化的作用 [12]。还需留意的是，后期的部分同源交换可以在亚基因组之间搬运区段，因此一个基因当前所在的染色体，未必就是它当初发生分级丢失时的亲本亚基因组 [24, 37]（图 22.4b）。

![图 22.7](../figures/ch22/fig22_7_biased_fractionation_te_methylation_subgenomes.png)

**图 22.7. 异源多倍化后的偏向性分级丢失与亚基因组优势。** 本图分三个阶段，将亲本转座元件（TE）负荷与表达优势和偏向性基因丢失串联起来 [25, 80]。阶段 1（杂交与全基因组加倍）：两个二倍体祖先（2n = 2x）合并形成异源多倍体，亲本 A 基因组 TE 较少，亲本 B 在其部分同源基因 G1′–G4′ 旁侧携带较多 TE 插入。阶段 2（表观沉默与表达偏向，紧接形成后的早期世代）：在异源多倍体细胞核中，亚基因组 A 保持开放染色质与低 DNA 甲基化，表达较高，成为优势亚基因组。亚基因组 B 则受到表观压制。其旁侧 TE 被 24-nt siRNA 引导的 RNA 指导的 DNA 甲基化（RdDM）沉默，甲基化向邻近基因扩散并降低其表达，使其成为隐性亚基因组 [4, 5, 25]。阶段 3（数百万年间的偏向性分级丢失）：低表达拷贝对适合度贡献较小，所受纯化选择较弱，基因因此通过缺失或假基因化优先从亚基因组 B 丢失（图中为 G1′、G3′ 和 G4′），而亚基因组 A 保留了大部分部分同源基因 [1, 2, 3]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [1, 2, 3, 4, 5, 25, 80]。

### 22.2.4 功能

丢失较少的亚基因组应对表型变异贡献更大 [38]。转录组贡献的不对等早有实证。Adams 等在棉花中发现，多倍化产生的重复基因对转录组的贡献并不均等，并可出现器官特异性的相互沉默 [39]。在玉米杂种中，Springer 和 Stupar 检测到约一半受检基因存在等位基因特异性表达偏向，顺式调控变异比反式调控变异更为普遍 [40]。

### 22.2.5 同源多倍化无偏

合并相似基因组的重复事件应几乎不产生亚基因组偏向 [7]。Parisod、Holderegger 和 Brochmann 综述了同源多倍化的演化后果，将同源染色体之间的随机配对视为重复拷贝无需分化为优势组与隐性组的原因之一 [41]。现生同源多倍体提供了直接参照。甘蔗 *Saccharum spontaneum* 的等位基因解析组装包含 8 个同源群、每群 4 个成员，现代甘蔗中的渐渗染色体表明不同种质间同源染色体发生了随机重组 [42]；马铃薯基因组则还原出一个高度杂合的四倍体，内部未划分出两个亲本亚基因组 [43]。同一预测也适用于古多倍体大豆、杨树和香蕉，三者最近一次重复后来均被判定为无偏 [7, 44, 45, 46]。

## 22.3 支持证据

### 22.3.1 玉米

玉米约在 500–1200 万年前经历四倍化，此后两个亚基因组的基因丢失并不均等，丢失较少的一方基因表达更高；在不同自交系间，分级丢失至今仍在继续 [2]。Gaut 和 Doebley 早年便依据 DNA 序列提出玉米属于节段异源四倍体 [47]，Swigonová 等随后将高粱与玉米的分歧定位于此次四倍化之前，确立了高粱作为玉米部分同源基因参照外类群的地位 [48]。B73 参考基因组报告了玉米的两个亚基因组及其高转座子含量，构成了后续测量分级丢失的基线 [49]。两个亚基因组的分化十分鲜明。Schnable 等将丢失较少的一组命名为 maize1，丢失较多的一组命名为 maize2，发现在不同组织中保留基因对均由 maize1 拷贝占表达优势，各数据集的表达差异中位数为 1.8 至 2.8 倍 [2]。在高置信度的保留基因对中，自交系间的存在/缺失变异依然显著偏向 maize2，落于 maize1 的明显更少（P = 0.0043） [2]。

这种不对称远不止于基因丢失。丢失较多的部分同源区段同样更容易发生转座子清除 [1]。Langham 等早已将玉米的基因组重复及分级丢失与调控新功能联系起来 [50]；后续研究进一步证实，丢失最少亚基因组上的旁系同源基因解释了更多表型多样性，即便在分级丢失完成之后的单拷贝基因中，这一差异依然存在 [38]。对另外两个玉米自交系的比较光学图谱分析在低基因密度区域和玉米谱系特异性基因中检出普遍缺失 [51]，而 26 个玉米基因组更揭示了总基因集的高度变异 [52]。表观层面同样吻合：玉米甲基化组分析表明，CHH 甲基化由 24 核苷酸 siRNA 引导，正是后来用来标记隐性亚基因组的那一类小 RNA [53]。

### 22.3.2 芸薹属

在白菜（*Brassica rapa*）中，古老六倍化遗留的三个亚基因组并未均衡衰减，其中一个保留的基因明显多于其余两个 [54]。这一丢失最少的亚基因组所含拟南芥直系同源基因约为另外两个的两倍；该比例契合两步模型，即两个丢失较多的亚基因组先在同一个细胞核中共处了更长时间，第三个随后才加入，而丢失以一到两个基因的短缺失为主 [55]。表达格局与之呼应。该亚基因组在表达上占据优势 [26]：在五个表达数据集中，来自该亚基因组且表达量至少比另外两个拷贝高两倍的基因数分别为 393、362、356、363 和 355，而两个丢失较多亚基因组的对应计数均更低 [26]。

甘蓝（*B. oleracea*）的转录组和甲基化组仍保留着基因组优势的遗迹 [56]，其基因组分析同样报告了多倍体基因组的不对称演化 [57]。表观调控在其中留下清晰印记。在 *B. rapa* 中，有偏向的侧翼转座子分布与 24-nt 小 RNA 靶向共同塑造了亚基因组尺度的优势表达 [58]；六个同基因型重新合成的 *B. napus* 品系则在连续 10 个世代中一致表达同一个优势亚基因组 [59]。

### 22.3.3 许多基因组

将同一套重复后基因丢失模型应用于 21 个基因组后，研究者在酵母、拟南芥属和禾本科中均发现了偏向性分级丢失；这一偏向由来自同一亲本的相互作用基因共同保留所驱动，在拟南芥属和禾本科中长期持续，在酵母中却仅见于早期 [60]。Papp、Pál 和 Hurst 此前已在酵母中表明，剂量敏感基因（尤其是复合物组分）的保留方式不同于其他重复基因 [61]。这种不对称并不限于植物界。异源四倍体蛙 *Xenopus laevis* 的两个部分同源亚基因组同样经历了不对称演化 [62]。Session 等估计，其两个二倍体祖先约在 3400 万年前分化，并在约 1700–1800 万年前合并；至今仍有 56.4% 的基因以两个部分同源拷贝保留，基因丢失率在 L 亚基因组上为 8.3%，在 S 亚基因组上达 31.5% [62]。与之一致，S 染色体更短、重排和缺失也更多，部分同源基因对中的 L 拷贝平均表达更高 [62]。功能约束同样鲜明：DNA 结合蛋白与发育信号基因的保留率高于 90%，而 DNA 修复基因的丢失率很高 [62]。

### 22.3.4 即时出现的优势

亚基因组分化不必等待漫长演化。在沟酸浆属（*Mimulus*）中，分化基因组杂交后立即出现亚基因组表达优势，并在随后世代中显著增强；两亚基因组间的转座子甲基化差异与这一表达偏向相对应 [27]。Edger 等进一步发现，基因附近及转座子内部的 CHH 甲基化在第一代杂种中先出现下降，在重新合成的异源多倍体中处于中间水平，并在天然异源多倍体的两个亚基因组上按不同方式重新排布 [27]。邻近转座子密度在 *M. luteus* 部分同源基因附近为 0.31，在 *M. guttatus* 附近为 0.34，且密度高低与表达呈负相关 [27]。其他谱系的早期动态则出现分歧：对四个合成六倍体小麦品系的转录组分析提示，超过 18,000 个三联体中存在对 D 亚基因组部分同源等位基因的大规模抑制 [63]，但天然异源四倍体 *Arabidopsis suecica* 未表现出亚基因组表达优势 [64]。Comai 等早年也在新形成的拟南芥异源四倍体中观察到表型不稳定和快速基因沉默 [65]。从历史源流看，杂交能够释放原本沉默的基因组重构，这一判断源自 McClintock 提出的基因组冲击论证 [66]。

### 22.3.5 新近的多倍体

八倍体草莓拥有一个明确的优势亚基因组，基因含量与表达水平双双更高，部分同源染色体间的交换亦存在偏向 [67]。Edger 等将该优势亚基因组归于 *Fragaria vesca* 祖先，报告其蛋白编码基因多出 20.2%、表达更高，转座子比其余亚基因组少约 19.5% [67]。交换偏向的幅度颇为悬殊。相对于 *F. iinumae*，部分同源交换以 7.3 倍偏向 *F. vesca* 亚基因组，相对于 *F. viridis*（9.8 倍）和 *F. nipponica*（10.4 倍）的偏向更强 [67]。森林草莓基因组为这一亲本归属提供了二倍体参照 [68]。在花生中，B 亚基因组基因更多并在总体表达上占优势，与之相伴的是 A 亚基因组内长末端重复元件的扩张 [69]。

## 22.4 反面证据与难点

### 22.4.1 无偏的例子

香蕉最近一次重复（α），以及杨树和大豆的重复，均表现为无偏的基因丢失与相等的表达 [7]。此前各物种的基因组论文已勾勒出这些重复事件：大豆经历了约 5900 万年前和 1300 万年前两次重复，保留着高度重复的基因集 [44]；杨树在全基因组重复后约有 8000 对基因存活 [45]；香蕉所在的芭蕉属检测到三轮重复 [46]。Garsmeur 等随后证实，这三个基因组最近一次事件的偏向比均接近 1，且缺乏表达优势 [7]。分级丢失未必走向偏斜。Schmutz 等还曾依据染色体证据提出，1300 万年前的大豆事件很可能是异源四倍化 [44]；这意味着无偏结果本身并不能反推一个古多倍体属于同源还是异源起源。正如 Ramsey 和 Schemske 对多倍体形成途径的梳理以及 Otto 和 Whitton 对其发生频率的综述所显示的，区分同源与异源多倍体需要多重依据，单靠一个分级丢失分数远远不够 [70, 71]。

### 22.4.2 年轻多倍体中丢失刚刚开始或没有发生

甘蓝型油菜（*Brassica napus*）约在 7500 年前形成；其基因组内已有大量部分同源交换，基因丢失与表达分化却才刚刚起步 [72]。这类交换出现得早且反复发生。重新合成的品系传至 S5 代时，38 条染色体中有 36 条丢失了标记，多数表现为被部分同源染色体非相互替换 [24]；后续细胞遗传学研究发现，在部分同源染色体相互替换的过程中，剂量平衡仍将染色体数目维持在四倍体水平附近 [73]。Lloyd 等表明，这类交换按其造成的拷贝数变化改写表达，亲本贡献失衡时留存拷贝并不能完全替代丢失拷贝 [37]。Bird 等则发现，剂量敏感基因面对这些交换时，其表达响应的变异幅度小于剂量不敏感基因 [74]。

普通小麦则呈现另一重复杂图景。约 30% 的小麦部分同源基因表达不平衡，但偏向随组织而变 [75]。Ramírez-González 等发现，在每个组织内，72.5% 的共线三联体表达平衡，20.5% 为单个部分同源基因受抑制，7.1% 为单个部分同源基因占优势，相对转录本丰度在三个亚基因组间几乎相等，分别为 A 33.06%、B 33.29%、D 33.65%（图 22.6b） [75]。2014 年的小麦草图早已报告 124,201 个基因座位在各亚基因组间近乎均匀分布、基因丢失有限且没有全局优势 [76]；Pfeifer 等在发育中的小麦籽粒里同样只发现细胞类型和时期依赖的局部基因组优势，未见全局优势 [77]。早期变化在小麦中依然真实发生：Shaked 等证实小麦远缘杂交后会迅速出现可重复的序列消除与胞嘧啶甲基化变化，只是后期的基因丢失幅度保持有限 [78]。异源四倍体棉花指向了相似结论。Yoo、Szadkowski 和 Wendel 发现，F1 杂种与天然异源多倍体中的部分同源基因表达偏向按亲本来源保持平衡，尽管天然多倍体中的表达水平优势偏向 A 基因组 [28]。结合 TM-1 组装中缺乏全基因组范围表达优势的结果 [79]，可见异源多倍体作物并不必然形成单一的、类似玉米的优势亚基因组。

### 22.4.3 成因

在若干异源多倍体中，基因附近转座子密度低确实与优势亚基因组相关，但转座子不太可能是唯一原因，亚基因组之间的遗传不亲和也可能起作用 [80, 81]。转座子模型依托位置效应论证：从邻近转座子扩散开的沉默甲基化可降低侧翼基因的表达 [4, 5]，而 24 核苷酸 RNA 也确实标记了白菜与拟南芥的隐性亚基因组 [25]。Hollister 等曾发现，转座子与小 RNA 促成了拟南芥物种间的基因表达分化，异源多倍体继承的正是这一亲本对照 [82]。但亚基因组间的甲基化差异必须置于被子植物天然甲基化变异的背景下来解读，后者已由 Niederhuth 等绘制 [83]。Wendel 等将这种表观遗传差异视作导致两个拷贝适合度不等、进而引起有偏丢失的那一步 [14]；Bird 等则综述了杂种和新近多倍体中亚基因组优势的机制基础，纳入了日益增多的部分同源交换证据 [81]。但直接实验给出了反例。在连续八个世代的合成 *B. napus* 中，基因附近甲基化转座子的亲本差异持续存在，预期的表达优势却未出现，表明仅凭转座子负荷并不足够 [84]。

### 22.4.4 祖先推断

判断哪一个祖先基因组占优势，前提是准确识别二倍体祖先，而草莓的祖先识别至今存在争议 [85]。六倍体小麦面临相应的祖先难题。Marcussen 等为此重建了小麦祖先基因组之间的古老杂交历史 [86]。Doyle 等将基因组合并与加倍视为一个联合过程，脱离合并历史来讨论优势必然不完整 [87]。Adams 和 Wendel 同样指出，多倍化在合并之后即刻带来快速的基因组变化，其作用远早于后期的分级丢失 [88]。

### 22.4.5 因与果

优势在远缘杂种中立即出现，并可延续数千万年，但很难判定所测的染色质标记在先还是表达差异在先；优势与杂种优势看来也相互拮抗 [3, 89]。二者的界限常易混淆。Springer 和 Stupar 在综述玉米等位变异与杂种优势时，将不等的等位基因表达列为候选贡献因素，但未将其等同于亚基因组优势 [90]。Freeling、Scanlon 和 Fowler 随后将分级丢失与亚功能化纳入同一套框架，用以解释重复后的基因含量变化 [91]。

## 22.5 地位与理由

### 22.5.1 地位标签及其理由

**许多异源多倍化之后的偏向性分级丢失与亚基因组优势：已验证。其成因：部分验证。** 在玉米、拟南芥属、芸薹属、沟酸浆属、草莓和花生中，多项独立方法一致检出了丢失不均以及丢失较少亚基因组的表达占优 [1, 2, 27, 55, 60]。植物之外的 *Xenopus laevis* 亦呈现出同样的不对称，其 S 亚基因组丢失了 31.5% 的基因，L 亚基因组仅丢失 8.3% [62]。但反例也划出了边界。香蕉、杨树与大豆中的无偏丢失说明这一格局并不普遍 [7]；六倍体小麦各亚基因组保留的基因计数近乎相等，三联体表达以平衡为主，偏向随组织而变，不存在单一的优势亚基因组 [75, 76, 77]。在成因上，转座子及其在基因附近的甲基化获得了若干研究的支持，但很可能还有其他机制参与其中 [27, 80, 84]。

### 22.5.2 什么结果会改变判断

如果在祖先已被可靠识别的异源多倍体中，发现各亚基因组的基因保留与表达相等，那么许多异源多倍体呈现偏向性分级丢失与亚基因组优势的已验证地位便会受到挑战。八倍体草莓的祖先推断存在争议 [85]；倘若已报道的案例建立在误判的祖先之上，这一已验证地位同样会被削弱。机制层面的分歧同样尖锐。在连续 10 个世代的六个同基因型重新合成 *Brassica napus* 品系中，DNA 甲基化差异与可重复的亚基因组表达优势相对应，其中许多差异在比较祖先基因组时即已存在 [59]。然而在八个世代的合成 *B. napus* 异源四倍体中，基因附近甲基化转座子的亲本差异持续存在，预期的优势却未出现，作者据此认为这类差异不足以启动优势 [84]。协调这两组结果，将直接关系到其成因能否从部分验证提升为已验证。

## 22.6 植物、作物与葡萄

### 22.6.1 作物

亚基因组差异塑造了芸薹属、小麦、草莓和花生等主要多倍体作物 [67, 69, 75, 89]。驯化选择也在亚基因组间留下印记。在陆地棉中，包含 352 份野生与驯化种质、扫描出 93 个驯化选择清除的变异图谱，提供了长纤维不对称亚基因组驯化的证据 [92]；野生异源四倍体二粒小麦的基因组数据识别出了落粒性的假定因果突变 [93]。普通小麦的四倍体 AABB 亲本硬粒小麦同样在两个亚基因组上刻下了驯化历史 [94]，普通小麦泛基因组则显示现代育种对这一六倍体多样性的取样并不均匀 [95]。甘蓝型油菜泛基因组提供了另一作物例证：在新近异源多倍化之后，两个亚基因组仍然界限分明 [96]；棉花各异源多倍体基因组在驯化之后同样保留了亲本不对称 [97]。从演化语境看，Comai 综述了多倍体兼具优势与劣势的处境，这正是解读作物亚基因组优势的背景 [98]；Van de Peer 等则梳理了古老基因组重复与后期多倍化，将其视为重复调控基因的反复来源 [99, 100]。

### 22.6.2 作为参照的葡萄

葡萄基因组没有近期重复，较完整地保留了 γ 六倍化的三个祖先基因组 [101]。它因此成为蔷薇类的标准外类群 [16]。依托葡萄参照，研究者得以清晰比对其他蔷薇类植物中已分级丢失的四倍化，而 Tang 等表明共线性和同线性正是开展这类比较的实用工具 [102]。单子叶与真双子叶植物最近共同祖先基因组的重建包含 22,899 个祖先基因，为追踪重复后的基因丢失提供了另一参照 [103]；Jiao 等定位了种子植物和被子植物中的祖先多倍化，构成了 γ 事件更深层的演化背景 [104]。

但 γ 事件自身的历史并不平坦。与耧斗菜属的共线性比较提示，γ 事件包含一个四倍体与一个二倍体之间的异源多倍化 [105]，因此葡萄三个亚基因组的丢失历史预期各不相同，类似芸薹属的亚基因组分化 [55]。Chanderbali 等概括了同样的两步解读：葡萄三个亚基因组中有两个彼此之间的分级丢失程度，高于它们各自相对于第三个亚基因组的程度，符合四倍体中间阶段后来接纳第三个基因组的演化路径 [106]。Murat 等为蔷薇类提出了相关的 A–B–C 情景，即先在优势 A 亚基因组与敏感 B 亚基因组之间发生四倍化，再加入第三个亚基因组 C [107]。这些重建将 γ 刻画为已经分级丢失的六倍化，它们本身并不能表明葡萄在三个祖先基因组之间至今仍保留着类似玉米的表达优势。

### 22.6.3 克隆繁殖和多年生作物

克隆繁殖的多年生植物香蕉属于无偏的一类 [7]。多年生与克隆繁殖作物并无统一规律。每一次重复事件都需要单独检验，而高粱基因组仍是评估玉米分级丢失的禾本科外类群，其自身并未演化为第二个类似玉米的优势系统 [108]。

## 22.7 用公开数据检验

### 22.7.1 数据

检验需要配对一个多倍体与一个二倍体外类群的染色体级基因组，例如玉米与高粱，或芸薹属与拟南芥 [2, 26]。此外还需跨组织表达数据 [75]。

### 22.7.2 工具

MCScanX 或 WGDI 可用于寻找共线区块并将基因分配到亚基因组 [109, 110]，CoGe 平台支持与外类群开展共线性比较 [16]。丢失建模可用 POInT [60]。

### 22.7.3 分析

实证检验分四步展开。(1) 将每个亚基因组与外类群比对，统计各亚基因组保留的祖先基因，并在共线区块间用配对检验评估差异 [1]。(2) 比较保留下来的部分同源基因对的表达，检查保留较多的亚基因组是否同步表达较高 [2]。(3) 测量每个亚基因组上基因附近的转座子密度与甲基化水平 [27]。(4) 在年轻异源多倍体中，务必先定位部分同源交换再统计保留，因为交换区段可能将优势亚基因组的基因转移到隐性染色体上 [24, 37]。

各幅定量图件均配有复现脚本。脚本 [`scripts/ch22_fractionation_figures.py`](../scripts/ch22_fractionation_figures.py) 计算偏向和无偏丢失下各亚基因组的预期保留比例（图 22.2）；[`scripts/fig22_3_te_methylation_dosage.py`](../scripts/fig22_3_te_methylation_dosage.py) 绘制转座子甲基化与剂量平衡示意图（图 22.3）；[`scripts/fig22_4_class_bias_ratios.py`](../scripts/fig22_4_class_bias_ratios.py) 绘出 Garsmeur 偏向比和部分同源交换示意图（图 22.4）；[`scripts/fig22_5_short_deletion_bias.py`](../scripts/fig22_5_short_deletion_bias.py) 绘出 Woodhouse 缺失片段长度组合与偏向比（图 22.5）；[`scripts/fig22_6_subgenome_asymmetry.py`](../scripts/fig22_6_subgenome_asymmetry.py) 绘出白菜亚基因组基因计数与小麦三联体类别（图 22.6）。

### 22.7.4 什么结果会推翻理论

这一理论有清晰的证伪标准。只要在祖先已被可靠识别的异源多倍体中，各亚基因组的基因保留与表达水平相等，该理论即被推翻。

## 22.8 近年新发现（2015–2026）

### 22.8.1 亚基因组水平解析的长读长组装

长读长测序改写了多倍体组装精度。染色体级组装现已能够解析早期草图混杂在一起的亲本基因集。在多倍体作物中，普通小麦完整注释的参考基因组得以发布，对其三个亚基因组之间的基因含量作出了详细分析 [111]；异源四倍体棉花 *Gossypium hirsutum* 和 *G. barbadense* 的参考级组装提升了着丝粒等高重复区域的连续性与完整性，并在 14 条染色体上识别出大型倒位 [112]。

在陆地棉（*G. hirsutum* TM-1）中，一个注释出 32,032 个 A 亚基因组基因和 34,402 个 D 亚基因组基因的组装表明，A 亚基因组的结构重排、基因丢失、受损基因与序列分化均多于 D 亚基因组，提示不对称演化真实存在，却无全基因组范围的表达优势 [79]。其他谱系则各呈异态。在异源多倍体 *Brassica juncea* 中，亚基因组间存在部分同源基因表达优势，差异表达基因较中性基因表现出更强的选择潜力，促进了硫代葡萄糖苷与脂质代谢基因的选择 [113]；节段异源四倍体花生（*Arachis hypogaea*）在多倍体起源之后持续通过移动元件活动、缺失和部分同源重组演化，部分同源重组在基因组大部分区域内持续产生多样性 [114]。在植物之外，异源四倍体蛙 *Xenopus laevis* 以双拷贝形式保留了 56.4% 的基因，基因丢失在 L 上为 8.3%，在 S 上为 31.5% [62]。

冰期后形成的 *Arabidopsis suecica* 染色体级组装与其 *A. thaliana* 和 *A. arenosa* 祖先保持共线性，转座子动态看来保持稳定，亦无亚基因组表达优势；其变化提示该物种借助 *A. thaliana* 亚基因组上减数分裂相关基因以及 *A. arenosa* 亚基因组上核质过程基因的上调实现了渐进适应 [64]。同源多倍体甘蔗则提供了对照。在 *Saccharum spontaneum* 中，等位基因解析的组装构建出 32 条假染色体，包含 8 个同源群、每群 4 个成员，共携带 35,525 个基因 [42]。

### 22.8.2 染色质结构与亚基因组表达优势

植物染色质的组织方式异于哺乳动物。后者最早定义了拓扑结构域，而在玉米、番茄、高粱、谷子和水稻中，染色质主要分为局部 A/B 区室和跨物种不保守的结构域；在较大的玉米和番茄基因组中，染色质环常形成于抑制性结构域之外的基因岛之间 [115]。水稻、谷子和玉米的组织特异性 Hi-C 表明，局部 A/B 区室动态与差异表达相关，但植物结构域内的基因缺乏类似哺乳动物的共表达，其调控效应至今未明 [116]。

多倍体的染色质折叠会在亚基因组间重构。比较二倍体与四倍体棉花显示，异源多倍化促成了两个亚基因组内的 A/B 区室转换与结构域重组，亚基因组间接触使部分同源基因在空间上邻近，可能与协同表达有关 [117]。在六倍体小麦中，染色体形成基因组领地以及连接表达水平相近基因的 RNA 聚合酶 II 转录工厂 [118]。在异源六倍体小麦 Aikang 58 中，亚基因组特异性领地常由亚基因组优势同源转座子连接，类结构域区域覆盖基因组的 52%，且基因环数量与基因活性呈正相关 [119]。

染色质可及性在不同物种间同样分化。在驯化和野生异源四倍体棉花中，相对于各自不同的二倍体祖先 *Gossypium arboreum* 和 *G. raimondii*，亚基因组间的 DNase I 超敏位点分布发生趋同（重新合成的杂种中未见此趋同），且与多倍化相关的位点中有 56.6% 源自转座子 [120]。在八倍体草莓中，优势 A 亚基因组较从属的 B、C 和 D 亚基因组拥有更多的 MNase 超敏位点总数与更高的单基因位点数，这些位点遭受的序列丢失和转座子碎片化更少，胁迫响应基因及其位点也优先获留；作者据此认为，保留基因及其对应的可及染色质区域在建立草莓亚基因组优势中起主要作用 [121]。染色质组织是否普遍导致优势仍未解决。在底层表观机制上，Zemach 等证实 DDM1 使 DNA 甲基转移酶得以接触拟南芥中含 H1 的异染色质，这是维持转座子甲基化机制的一部分 [122]。

## 22.9 常见错误

缺乏外类群或不用共线性比对，便直接将基因分配给亚基因组，极易引入系统误判 [16, 109]；仅依据过少的二倍体近缘种推断多倍体祖先，同样风险极高 [85]。此类方法学疏漏常先于结论出错。在经历过部分同源交换的基因组中，若未先定位交换区段便直接统计保留率，结果往往失真 [24, 37]；接近 1 的 II 类偏向比也只说明丢失无偏，不能将其当作古多倍体属于同源多倍体的证明 [7, 44]。

将每个多倍体都预设为有偏向同样站不住脚，同源多倍体与年轻多倍体便常是例外 [7, 72]。表达分析中的概念滑移尤为频发。切忌把单一组织中的表达偏向当作全基因组优势 [75]，也不能将平衡的部分同源表达偏向或随组织变化的偏向视作单一优势亚基因组的确凿证据 [75, 28]，更不应把六倍体小麦读成类似玉米的全局亚基因组优势案例 [75, 76, 77]。分析者还需分清部分同源基因表达偏向与表达水平优势这两个不同概念 [28, 29]，并警惕直接假定邻近甲基化转座子足以启动优势 [84, 4]。

## 22.10 未解决的问题

### 22.10.1 第一代中是什么建立了优势：转座子、甲基化，还是不亲和？

在若干异源多倍体中，基因附近的低转座子密度与甲基化与优势亚基因组相伴，但亚基因组之间的遗传不亲和也可能参与其中 [80, 81]。跨物种实验却给出了分歧信号。六个重新合成的 *Brassica napus* 品系在 10 个世代中一致维持同一个亚基因组的表达优势 [59]，四个合成六倍体小麦品系的分析提示存在对 D 亚基因组部分同源等位基因的大规模抑制 [63]，而冰期后的 *Arabidopsis suecica* 未表现出亚基因组表达优势 [64]。在条件匹配的合成杂种之间同步比较表观遗传标记与调控不亲和性，方有望剥离最初的触发因素。

### 22.10.2 为什么有些重复事件没有偏向？

香蕉、杨树和大豆中无偏的基因丢失与相等表达定义了 II 类重复，推测其源自合并相似基因组的同源四倍化 [7]。同源多倍体甘蔗 *Saccharum spontaneum* 提供了现生参照：其等位基因解析基因组包含 8 个同源群、每群 4 个成员，并留有同源染色体间随机重组的证据 [42]。但分界阈值至今不明。检验究竟多大程度的序列或转座子分化将有偏向与无偏多倍体区分开来，仍是解开这一问题的关键。

### 22.10.3 优势与杂种优势有什么关系？

亚基因组优势与杂种优势看来相互拮抗 [3, 89]。在多倍体作物中，选择既能在亚基因组之间不对称地起作用（如陆地棉长纤维不对称亚基因组驯化的证据 [92]），也能在亚基因组的旁系同源位点上平行推进（如 *Brassica rapa* 与 *B. oleracea* 的形态型多样化 [123]）。但两者如何交互仍无答案。在受控多倍体杂交中同步测定亚基因组表达偏向与杂种优势，才能看清二者的耦合方式。

### 22.10.4 葡萄 γ 事件的三个亚基因组是否发生了不均等的分级丢失？

葡萄保留着 γ 六倍化的三个祖先基因组，之后没有发生全基因组重复 [101]；包含 22,899 个基因的祖先被子植物重建为追踪重复后的丢失提供了基线 [103]。由于与耧斗菜属的共线性比较提示 γ 事件源于一个四倍体与一个二倍体之间的异源多倍化 [105]，其三个亚基因组预期在基因丢失上有所不同，类似芸薹属六倍体的亚基因组 [55]。已发表的两步重建已经报告葡萄三个祖先基因组之间存在不均等的分级丢失 [107, 106]。但表达格局尚未检验。明确划分葡萄的三个亚基因组，在共线区块间对保留情况执行配对检验，并追问表达偏向是否仍追随这组划分，即可检验 γ 事件是否留下了持久的优势等级。

### 22.10.5 杂交一刻是什么确立了亚基因组优势？

在沟酸浆属（*Mimulus*）中，亚基因组表达优势在杂交后立即出现，并在后续世代中随转座子甲基化差异同步增强 [27]。2014 年，Woodhouse 等提出假说，认为转座子负荷最低的二倍体亲本成为了优势亚基因组 [25]。在六个同基因型重新合成的 *Brassica napus* 品系中，超过 70% 的有偏向基因对与亲本的 *in silico* 杂种方向一致，提示优势部分继承自预先存在的亲本基因组差异 [59]。不同物种的早期响应却彼此分歧。四个合成六倍体小麦品系中超过 18,000 个三联体的分析提示存在对 D 亚基因组部分同源等位基因的大规模抑制 [63]，而冰期后的 *Arabidopsis suecica* 既无基因组冲击的证据，也未表现出亚基因组表达优势 [64]。在分化祖先的正反交之间比对 F1 杂种与早期世代的动态，或能锁定杂交一刻启动优势的机制。

### 22.10.6 优势是否可逆？

已建立的优势等级能否在不同组织和谱系中放松或逆转，目前仍未确定。在沟酸浆属（*Mimulus*）中，亚基因组表达优势在世代间显著增强 [27]；在 *Brassica rapa* 中，优势受一个在不同品种间遗传并共享的相对稳定因子调控 [58]。普通小麦的格局却很灵活。约 30% 的小麦部分同源基因表现出不平衡表达，其偏向随组织而变 [75]。在驯化和野生异源四倍体棉花中，相对于各自不同的二倍体祖先，DNase I 超敏位点分布在亚基因组之间发生趋同，而重新合成的杂种中未见这种趋同 [120]；同时，陆地棉包含 352 份种质的变异图谱提供了不对称亚基因组驯化以及驯化影响 *cis* 调控分化的证据 [92]。只有跨组织、跨世代并在二次杂交中追踪亚基因组表达，才能厘清优势的可逆程度。

### 22.10.7 优势有多少由转座子密度差异造成？

在若干异源多倍体中，基因附近的低转座子密度虽与优势亚基因组相关，但转座子不太可能是唯一原因 [80, 81]。2014 年，Woodhouse 等报道，基因上游转座子 DNA 上的 24 核苷酸 RNA 覆盖标记了 *Brassica rapa* 和拟南芥中的隐性亚基因组，基因表达本身仅有很小的影响 [25]。但油菜近年的实验却给出反证。在六个重新合成的 *Brassica napus* 品系中，DNA 甲基化差异与可重复的表达偏向相对应，并部分反映亲本差异 [59]；然而在八个世代的合成 *B. napus* 异源四倍体中，基因附近甲基化转座子的亲本差异持续存在，预期的 *B. rapa* 相对于 *B. oleracea* 的优势却未出现，提示仅靠这些差异不足以启动优势 [84]。在多个多倍体谱系间定量测定与转座子相关的表达方差，才可能评估其实际占比。

剂量平衡则是另一道独立约束。即便丢失有偏，相互连接的基因依然成对保留，仅用转座子无法解释哪些基因对能够存活 [8, 10, 124, 11]。Lynch 和 Conery 关于重复基因命运的分析，以及 Conant 和 Wolfe 对重复基因如何获得新角色的综述，仍是评估分级丢失的基本背景 [125, 126]；Freeling 和 Thomas 也提出，维持基因平衡的重复（如四倍化）会保留相互连接的基因 [127]。分析时还需排除两类干扰：Freeling 等发现许多拟南芥基因在十字花目起源之后发生了转座，因此缺失一个共线拷贝并不自动等同于一次短缺失 [128]；McManus 等则表明调控分化需借助 mRNA-seq 加以分解，在将亲本表达差异归为顺式或反式之前，必须先行完成这一测定 [129]。

## 图

![图 22.1](../figures/ch22/published/woodhouse2010_fig2.png)

**图 22.1.** 随机分级丢失与偏向性分级丢失的示意图。连线连接成对保留的部分同源基因，称为“保留基因”。分级丢失之后，保留基因会自动聚集成簇。原样转载自 Woodhouse MR, Schnable JC, Pedersen BS, et al. (2010) Following tetraploidy in maize, a short deletion mechanism removed genes preferentially from one of the two homeologs. *PLoS Biology* 8:e1000409, Figure 2. https://doi.org/10.1371/journal.pbio.1000409。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 22.2](../figures/ch22/fig22_2_biased_fractionation.png)

**图 22.2.** (a) 全基因组重复之后每个亚基因组上预期保留的祖先基因比例。基因对以每 100 万年 0.05 的速率丢失一个拷贝；偏向丢失时，丢失拷贝以 0.62 的概率来自隐性亚基因组（即优势亚基因组每丢失一个，隐性亚基因组约丢失 1.6 个），无偏丢失时概率为 0.5。双拷贝都丢失的情况忽略不计。这些数值仅作示意。(b) 模型说明了什么。图件由 [`scripts/ch22_fractionation_figures.py`](../scripts/ch22_fractionation_figures.py) 生成；计算是确定性的。

![图 22.3](../figures/ch22/fig22_3_te_methylation_dosage.png)

**图 22.3.** 异源多倍化之后约束基因丢失的两项因素。(a) 转座子甲基化模型示意图：带有邻近甲基化转座子和 CHH 标记的隐性部分同源基因，示意其表达低于优势部分同源基因。该图依据 [3, 25, 4, 5] 中的溢出与 RdDM 论证绘制。(b) 剂量平衡保留：剂量敏感基因对保留两个拷贝，另一基因对则可丢失隐性拷贝。图件由 [`scripts/fig22_3_te_methylation_dosage.py`](../scripts/fig22_3_te_methylation_dosage.py) 生成。

![图 22.4](../figures/ch22/fig22_4_class_bias_ratios.png)

**图 22.4.** 已发表的偏向比与后期的部分同源交换。(a) 最近一次全基因组重复之后重复区段的中位偏向比，取自 Garsmeur 等（2014）表 2 [7]。I 类事件有偏向，II 类事件接近 1。虚线标出比值为 1。(b) 偏向性分级丢失之后的部分同源交换示意图：区段可在亚基因组之间移动，因此当前染色体归属不必等于当初丢失基因的亲本亚基因组 [24, 37]。图件由 [`scripts/fig22_4_class_bias_ratios.py`](../scripts/fig22_4_class_bias_ratios.py) 生成。

![图 22.5](../figures/ch22/fig22_5_short_deletion_bias.png)

**图 22.5.** 玉米四倍化之后偏向性基因丢失的短缺失机制，取自 Woodhouse 等（2010） [1]。(a) 最佳拟合的缺失片段长度组合：80% 为单基因缺失，15% 为双基因缺失，5% 为三基因缺失。(b) 已发表的偏向比：丢失较多与丢失较少部分同源区段上被删除的共有基因之比为 2.3，平均基因计数偏向为 1.5，碱基对偏向为 2.3。虚线标出比值为 1。研究报告了 16 个两端都有侧翼序列的外显子内缺失，其中 15/16 位于丢失较多的部分同源区段上，缺失长度为 5–178 bp，平均 25.9 bp。图件由 [`scripts/fig22_5_short_deletion_bias.py`](../scripts/fig22_5_short_deletion_bias.py) 生成。

![图 22.6](../figures/ch22/fig22_6_subgenome_asymmetry.png)

**图 22.6.** 亚基因组基因含量与部分同源表达类别。(a) 白菜共线基因计数，取自 Cheng 等（2012）表 1：LF 10,606，MF1 7,037，MF2 6,073。比值为 LF/MF1 = 1.507，LF/MF2 = 1.746，MF1/MF2 = 1.159 [26]。(b) 普通小麦共线三联体类别，取自 Ramírez-González 等（2018）：72.5% 平衡，20.5% 单个部分同源基因受抑制，7.1% 单个部分同源基因占优势。合并后的相对丰度为 A 33.06%、B 33.29%、D 33.65% [75]。三亚基因组近乎相等。图件由 [`scripts/fig22_6_subgenome_asymmetry.py`](../scripts/fig22_6_subgenome_asymmetry.py) 生成。
## 参考文献

1. Woodhouse MR, Schnable JC, Pedersen BS, et al. (2010) Following Tetraploidy in Maize, a Short Deletion Mechanism Removed Genes Preferentially from One of the Two Homeologs. *PLoS Biology* 8:e1000409. https://doi.org/10.1371/journal.pbio.1000409
2. Schnable JC, Springer NM, Freeling M (2011) Differentiation of the maize subgenomes by genome dominance and both ancient and ongoing gene loss. *Proceedings of the National Academy of Sciences* 108:4069-4074. https://doi.org/10.1073/pnas.1101368108
3. Freeling M, Woodhouse MR, Subramaniam S, et al. (2012) Fractionation mutagenesis and similar consequences of mechanisms removing dispensable or less-expressed DNA in plants. *Current Opinion in Plant Biology* 15:131-139. https://doi.org/10.1016/j.pbi.2012.01.015
4. Hollister JD, Gaut BS (2009) Epigenetic silencing of transposable elements: A trade-off between reduced transposition and deleterious effects on neighboring gene expression. *Genome Research* 19:1419-1428. https://doi.org/10.1101/gr.091678.109
5. Matzke MA, Mosher RA (2014) RNA-directed DNA methylation: an epigenetic pathway of increasing complexity. *Nature Reviews Genetics* 15:394-408. https://doi.org/10.1038/nrg3683
6. Law JA, Jacobsen SE (2010) Establishing, maintaining and modifying DNA methylation patterns in plants and animals. *Nature Reviews Genetics* 11:204-220. https://doi.org/10.1038/nrg2719
7. Garsmeur O, Schnable JC, Almeida A, et al. (2014) Two Evolutionarily Distinct Classes of Paleopolyploidy. *Molecular Biology and Evolution* 31:448-454. https://doi.org/10.1093/molbev/mst230
8. Thomas BC, Pedersen B, Freeling M (2006) Following tetraploidy in an Arabidopsis ancestor, genes were removed preferentially from one homeolog leaving clusters enriched in dose-sensitive genes. *Genome Research* 16:934-946. https://doi.org/10.1101/gr.4708406
9. Freeling M (2009) Bias in Plant Gene Content Following Different Sorts of Duplication: Tandem, Whole-Genome, Segmental, or by Transposition. *Annual Review of Plant Biology* 60:433-453. https://doi.org/10.1146/annurev.arplant.043008.092122
10. Birchler JA, Veitia RA (2007) The Gene Balance Hypothesis: From Classical Genetics to Modern Genomics. *The Plant Cell* 19:395-402. https://doi.org/10.1105/tpc.106.049338
11. Birchler JA, Veitia RA (2012) Gene balance hypothesis: Connecting issues of dosage sensitivity across biological disciplines. *Proceedings of the National Academy of Sciences* 109:14746-14753. https://doi.org/10.1073/pnas.1207726109
12. Ding M, Chen ZJ (2018) Epigenetic perspectives on the evolution and domestication of polyploid plant and crops. *Current Opinion in Plant Biology* 42:37-48. https://doi.org/10.1016/j.pbi.2018.02.003
13. Chen ZJ (2007) Genetic and Epigenetic Mechanisms for Gene Expression and Phenotypic Variation in Plant Polyploids. *Annual Review of Plant Biology* 58:377-406. https://doi.org/10.1146/annurev.arplant.58.032806.103835
14. Wendel JF, Lisch D, Hu G, et al. (2018) The long and short of doubling down: polyploidy, epigenetics, and the temporal dynamics of genome fractionation. *Current Opinion in Genetics & Development* 49:1-7. https://doi.org/10.1016/j.gde.2018.01.004
15. Wolfe KH, Shields DC (1997) Molecular evidence for an ancient duplication of the entire yeast genome. *Nature* 387:708-713. https://doi.org/10.1038/42711
16. Lyons E, Pedersen B, Kane J, et al. (2008) Finding and Comparing Syntenic Regions among Arabidopsis and the Outgroups Papaya, Poplar, and Grape: CoGe with Rosids. *Plant Physiology* 148:1772-1781. https://doi.org/10.1104/pp.108.124867
17. The Arabidopsis Genome Initiative (2000) Analysis of the genome sequence of the flowering plant Arabidopsis thaliana. *Nature* 408:796-815. https://doi.org/10.1038/35048692
18. Vision TJ, Brown DG, Tanksley SD (2000) The Origins of Genomic Duplications in Arabidopsis. *Science* 290:2114-2117. https://doi.org/10.1126/science.290.5499.2114
19. Bowers JE, Chapman BA, Rong J, et al. (2003) Unravelling angiosperm genome evolution by phylogenetic analysis of chromosomal duplication events. *Nature* 422:433-438. https://doi.org/10.1038/nature01521
20. Blanc G, Wolfe KH (2004) Functional Divergence of Duplicated Genes Formed by Polyploidy during Arabidopsis Evolution. *The Plant Cell* 16:1679-1691. https://doi.org/10.1105/tpc.021410
21. Maere S, De Bodt S, Raes J, et al. (2005) Modeling gene and genome duplications in eukaryotes. *Proceedings of the National Academy of Sciences* 102:5454-5459. https://doi.org/10.1073/pnas.0501102102
22. Sankoff D, Zheng C, Zhu Q (2010) The collapse of gene complement following whole genome duplication. *BMC Genomics* 11:313. https://doi.org/10.1186/1471-2164-11-313
23. Sankoff D, Zheng C (2012) Fractionation, rearrangement and subgenome dominance. *Bioinformatics* 28:i402-i408. https://doi.org/10.1093/bioinformatics/bts392
24. Gaeta RT, Pires JC, Iniguez-Luy F, et al. (2007) Genomic Changes in Resynthesized Brassica napus and Their Effect on Gene Expression and Phenotype. *The Plant Cell* 19:3403-3417. https://doi.org/10.1105/tpc.107.054346
25. Woodhouse MR, Cheng F, Pires JC, et al. (2014) Origin, inheritance, and gene regulatory consequences of genome dominance in polyploids. *Proceedings of the National Academy of Sciences* 111:5283-5288. https://doi.org/10.1073/pnas.1402475111
26. Cheng F, Wu J, Fang L, et al. (2012) Biased Gene Fractionation and Dominant Gene Expression among the Subgenomes of Brassica rapa. *PLoS ONE* 7:e36442. https://doi.org/10.1371/journal.pone.0036442
27. Edger PP, Smith R, McKain MR, et al. (2017) Subgenome Dominance in an Interspecific Hybrid, Synthetic Allopolyploid, and a 140-Year-Old Naturally Established Neo-Allopolyploid Monkeyflower. *The Plant Cell* 29:2150-2167. https://doi.org/10.1105/tpc.17.00010
28. Yoo MJ, Szadkowski E, Wendel JF (2013) Homoeolog expression bias and expression level dominance in allopolyploid cotton. *Heredity* 110:171-180. https://doi.org/10.1038/hdy.2012.94
29. Adams KL, Wendel JF (2005) Novel patterns of gene expression in polyploid plants. *Trends in Genetics* 21:539-543. https://doi.org/10.1016/j.tig.2005.07.009
30. Wittkopp PJ, Haerum BK, Clark AG (2004) Evolutionary changes in cis and trans gene regulation. *Nature* 430:85-88. https://doi.org/10.1038/nature02698
31. Wittkopp PJ, Haerum BK, Clark AG (2008) Regulatory changes underlying expression differences within and between Drosophila species. *Nature Genetics* 40:346-350. https://doi.org/10.1038/ng.77
32. Wittkopp PJ, Kalay G (2012) Cis-regulatory elements: molecular mechanisms and evolutionary processes underlying divergence. *Nature Reviews Genetics* 13:59-69. https://doi.org/10.1038/nrg3095
33. Devos KM, Brown JK, Bennetzen JL (2002) Genome Size Reduction through Illegitimate Recombination Counteracts Genome Expansion in Arabidopsis. *Genome Research* 12:1075-1079. https://doi.org/10.1101/gr.132102
34. Lai J, Ma J, Swigoňová Z, et al. (2004) Gene Loss and Movement in the Maize Genome. *Genome Research* 14:1924-1931. https://doi.org/10.1101/gr.2701104
35. Slotkin RK, Martienssen R (2007) Transposable elements and the epigenetic regulation of the genome. *Nature Reviews Genetics* 8:272-285. https://doi.org/10.1038/nrg2072
36. Lisch D (2009) Epigenetic Regulation of Transposable Elements in Plants. *Annual Review of Plant Biology* 60:43-66. https://doi.org/10.1146/annurev.arplant.59.032607.092744
37. Lloyd A, Blary A, Charif D, et al. (2018) Homoeologous exchanges cause extensive dosage‐dependent gene expression changes in an allopolyploid crop. *New Phytologist* 217:367-377. https://doi.org/10.1111/nph.14836
38. Renny-Byfield S, Rodgers-Melnick E, Ross-Ibarra J (2017) Gene Fractionation and Function in the Ancient Subgenomes of Maize. *Molecular Biology and Evolution* 34:1825-1832. https://doi.org/10.1093/molbev/msx121
39. Adams KL, Cronn R, Percifield R, et al. (2003) Genes duplicated by polyploidy show unequal contributions to the transcriptome and organ-specific reciprocal silencing. *Proceedings of the National Academy of Sciences* 100:4649-4654. https://doi.org/10.1073/pnas.0630618100
40. Springer NM, Stupar RM (2007) Allele-Specific Expression Patterns Reveal Biases and Embryo-Specific Parent-of-Origin Effects in Hybrid Maize. *The Plant Cell* 19:2391-2402. https://doi.org/10.1105/tpc.107.052258
41. Parisod C, Holderegger R, Brochmann C (2010) Evolutionary consequences of autopolyploidy. *New Phytologist* 186:5-17. https://doi.org/10.1111/j.1469-8137.2009.03142.x
42. Zhang J, Zhang X, Tang H, et al. (2018) Allele-defined genome of the autopolyploid sugarcane Saccharum spontaneum L. *Nature Genetics* 50:1565-1573. https://doi.org/10.1038/s41588-018-0237-2
43. The Potato Genome Sequencing Consortium (2011) Genome sequence and analysis of the tuber crop potato. *Nature* 475:189-195. https://doi.org/10.1038/nature10158
44. Schmutz J, Cannon SB, Schlueter J, et al. (2010) Genome sequence of the palaeopolyploid soybean. *Nature* 463:178-183. https://doi.org/10.1038/nature08670
45. Tuskan GA, DiFazio S, Jansson S, et al. (2006) The Genome of Black Cottonwood, Populus trichocarpa (Torr. & Gray). *Science* 313:1596-1604. https://doi.org/10.1126/science.1128691
46. D’Hont A, Denoeud F, Aury JM, et al. (2012) The banana (Musa acuminata) genome and the evolution of monocotyledonous plants. *Nature* 488:213-217. https://doi.org/10.1038/nature11241
47. Gaut BS, Doebley JF (1997) DNA sequence evidence for the segmental allotetraploid origin of maize. *Proceedings of the National Academy of Sciences* 94:6809-6814. https://doi.org/10.1073/pnas.94.13.6809
48. Swigoňová Z, Lai J, Ma J, et al. (2004) Close Split of Sorghum and Maize Genome Progenitors. *Genome Research* 14:1916-1923. https://doi.org/10.1101/gr.2332504
49. Schnable PS, Ware D, Fulton RS, et al. (2009) The B73 Maize Genome: Complexity, Diversity, and Dynamics. *Science* 326:1112-1115. https://doi.org/10.1126/science.1178534
50. Langham RJ, Walsh J, Dunn M, et al. (2004) Genomic Duplication, Fractionation and the Origin of Regulatory Novelty. *Genetics* 166:935-945. https://doi.org/10.1534/genetics.166.2.935
51. Jiao Y, Peluso P, Shi J, et al. (2017) Improved maize reference genome with single-molecule technologies. *Nature* 546:524-527. https://doi.org/10.1038/nature22971
52. Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
53. Regulski M, Lu Z, Kendall J, et al. (2013) The maize methylome influences mRNA splice sites and reveals widespread paramutation-like switches guided by small RNA. *Genome Research* 23:1651-1662. https://doi.org/10.1101/gr.153510.112
54. The Brassica rapa Genome Sequencing Project Consortium, Wang X, Wang H, et al. (2011) The genome of the mesopolyploid crop species Brassica rapa. *Nature Genetics* 43:1035-1039. https://doi.org/10.1038/ng.919
55. Tang H, Woodhouse MR, Cheng F, et al. (2012) Altered Patterns of Fractionation and Exon Deletions in Brassica rapa Support a Two-Step Model of Paleohexaploidy. *Genetics* 190:1563-1574. https://doi.org/10.1534/genetics.111.137349
56. Parkin IA, Koh C, Tang H, et al. (2014) Transcriptome and methylome profiling reveals relics of genome dominance in the mesopolyploid Brassica oleracea. *Genome Biology* 15:R77. https://doi.org/10.1186/gb-2014-15-6-r77
57. Liu S, Liu Y, Yang X, et al. (2014) The Brassica oleracea genome reveals the asymmetrical evolution of polyploid genomes. *Nature Communications* 5:3930. https://doi.org/10.1038/ncomms4930
58. Cheng F, Sun C, Wu J, et al. (2016) Epigenetic regulation of subgenome dominance following whole genome triplication in Brassica rapa. *New Phytologist* 211:288-299. https://doi.org/10.1111/nph.13884
59. Bird KA, Niederhuth CE, Ou S, et al. (2021) Replaying the evolutionary tape to investigate subgenome dominance in allopolyploid Brassica napus. *New Phytologist* 230:354-371. https://doi.org/10.1111/nph.17137
60. Emery M, Willis MMS, Hao Y, et al. (2018) Preferential retention of genes from one parental genome after polyploidy illustrates the nature and scope of the genomic conflicts induced by hybridization. *PLOS Genetics* 14:e1007267. https://doi.org/10.1371/journal.pgen.1007267
61. Papp B, Pál C, Hurst LD (2003) Dosage sensitivity and the evolution of gene families in yeast. *Nature* 424:194-197. https://doi.org/10.1038/nature01771
62. Session AM, Uno Y, Kwon T, et al. (2016) Genome evolution in the allotetraploid frog Xenopus laevis. *Nature* 538:336-343. https://doi.org/10.1038/nature19840
63. Vasudevan A, Lévesque-Lemay M, Edwards T, et al. (2023) Global transcriptome analysis of allopolyploidization reveals large-scale repression of the D-subgenome in synthetic hexaploid wheat. *Communications Biology* 6:426. https://doi.org/10.1038/s42003-023-04781-7
64. Burns R, Mandáková T, Gunis J, et al. (2021) Gradual evolution of allopolyploidy in Arabidopsis suecica. *Nature Ecology & Evolution* 5:1367-1381. https://doi.org/10.1038/s41559-021-01525-w
65. Comai L, Tyagi AP, Winter K, et al. (2000) Phenotypic Instability and Rapid Gene Silencing in Newly Formed Arabidopsis Allotetraploids. *The Plant Cell* 12:1551-1567. https://doi.org/10.1105/tpc.12.9.1551
66. McClintock B (1984) The Significance of Responses of the Genome to Challenge. *Science* 226:792-801. https://doi.org/10.1126/science.15739260
67. Edger PP, Poorten TJ, VanBuren R, et al. (2019) Origin and evolution of the octoploid strawberry genome. *Nature Genetics* 51:541-547. https://doi.org/10.1038/s41588-019-0356-4
68. Shulaev V, Sargent DJ, Crowhurst RN, et al. (2011) The genome of woodland strawberry (Fragaria vesca). *Nature Genetics* 43:109-116. https://doi.org/10.1038/ng.740
69. Zhuang W, Chen H, Yang M, et al. (2019) The genome of cultivated peanut provides insight into legume karyotypes, polyploid evolution and crop domestication. *Nature Genetics* 51:865-876. https://doi.org/10.1038/s41588-019-0402-2
70. Ramsey J, Schemske DW (1998) PATHWAYS, MECHANISMS, AND RATES OF POLYPLOID FORMATION IN FLOWERING PLANTS. *Annual Review of Ecology and Systematics* 29:467-501. https://doi.org/10.1146/annurev.ecolsys.29.1.467
71. Otto SP, Whitton J (2000) POLYPLOID INCIDENCE AND EVOLUTION. *Annual Review of Genetics* 34:401-437. https://doi.org/10.1146/annurev.genet.34.1.401
72. Chalhoub B, Denoeud F, Liu S, et al. (2014) Early allopolyploid evolution in the post-Neolithic Brassica napus oilseed genome. *Science* 345:950-953. https://doi.org/10.1126/science.1253435
73. Xiong Z, Gaeta RT, Pires JC (2011) Homoeologous shuffling and chromosome compensation maintain genome balance in resynthesized allopolyploid Brassica napus. *Proceedings of the National Academy of Sciences* 108:7908-7913. https://doi.org/10.1073/pnas.1014138108
74. Bird KA, Pires JC, VanBuren R, et al. (2023) Dosage-sensitivity shapes how genes transcriptionally respond to allopolyploidy and homoeologous exchange in resynthesized Brassica napus. *GENETICS* 225:iyad114. https://doi.org/10.1093/genetics/iyad114
75. Ramírez-González RH, Borrill P, Lang D, et al. (2018) The transcriptional landscape of polyploid wheat. *Science* 361:eaar6089. https://doi.org/10.1126/science.aar6089
76. The International Wheat Genome Sequencing Consortium (IWGSC), Mayer KFX, Rogers J, et al. (2014) A chromosome-based draft sequence of the hexaploid bread wheat ( Triticum aestivum ) genome. *Science* 345:1251788. https://doi.org/10.1126/science.1251788
77. Pfeifer M, Kugler KG, Sandve SR, et al. (2014) Genome interplay in the grain transcriptome of hexaploid bread wheat. *Science* 345:1250091. https://doi.org/10.1126/science.1250091
78. Shaked H, Kashkush K, Ozkan H, et al. (2001) Sequence Elimination and Cytosine Methylation Are Rapid and Reproducible Responses of the Genome to Wide Hybridization and Allopolyploidy in Wheat. *The Plant Cell* 13:1749-1759. https://doi.org/10.1105/tpc.010083
79. Zhang T, Hu Y, Jiang W, et al. (2015) Sequencing of allotetraploid cotton (Gossypium hirsutum L. acc. TM-1) provides a resource for fiber improvement. *Nature Biotechnology* 33:531-537. https://doi.org/10.1038/nbt.3207
80. Alger EI, Edger PP (2020) One subgenome to rule them all: underlying mechanisms of subgenome dominance. *Current Opinion in Plant Biology* 54:108-113. https://doi.org/10.1016/j.pbi.2020.03.004
81. Bird KA, VanBuren R, Puzey JR, et al. (2018) The causes and consequences of subgenome dominance in hybrids and recent polyploids. *New Phytologist* 220:87-93. https://doi.org/10.1111/nph.15256
82. Hollister JD, Smith LM, Guo YL, et al. (2011) Transposable elements and small RNAs contribute to gene expression divergence between Arabidopsis thaliana and Arabidopsis lyrata. *Proceedings of the National Academy of Sciences* 108:2322-2327. https://doi.org/10.1073/pnas.1018222108
83. Niederhuth CE, Bewick AJ, Ji L, et al. (2016) Widespread natural variation of DNA methylation within angiosperms. *Genome Biology* 17:194. https://doi.org/10.1186/s13059-016-1059-0
84. Zhang K, Zhang L, Cui Y, et al. (2023) The lack of negative association between TE load and subgenome dominance in synthesized Brassica allotetraploids. *Proceedings of the National Academy of Sciences* 120:e2305208120. https://doi.org/10.1073/pnas.2305208120
85. Liston A, Wei N, Tennessen JA, et al. (2020) Revisiting the origin of octoploid strawberry. *Nature Genetics* 52:2-4. https://doi.org/10.1038/s41588-019-0543-3
86. Marcussen T, Sandve SR, Heier L, et al. (2014) Ancient hybridizations among the ancestral genomes of bread wheat. *Science* 345:1250092. https://doi.org/10.1126/science.1250092
87. Doyle JJ, Flagel LE, Paterson AH, et al. (2008) Evolutionary Genetics of Genome Merger and Doubling in Plants. *Annual Review of Genetics* 42:443-461. https://doi.org/10.1146/annurev.genet.42.110807.091524
88. Adams KL, Wendel JF (2005) Polyploidy and genome evolution in plants. *Current Opinion in Plant Biology* 8:135-141. https://doi.org/10.1016/j.pbi.2005.01.001
89. Cheng F, Wu J, Cai X, et al. (2018) Gene retention, fractionation and subgenome differences in polyploid plants. *Nature Plants* 4:258-268. https://doi.org/10.1038/s41477-018-0136-7
90. Springer NM, Stupar RM (2007) Allelic variation and heterosis in maize: How do two halves make more than a whole? *Genome Research* 17:264-275. https://doi.org/10.1101/gr.5347007
91. Freeling M, Scanlon MJ, Fowler JE (2015) Fractionation and subfunctionalization following genome duplications: mechanisms that drive gene content and their consequences. *Current Opinion in Genetics & Development* 35:110-118. https://doi.org/10.1016/j.gde.2015.11.002
92. Wang M, Tu L, Lin M, et al. (2017) Asymmetric subgenome selection and cis-regulatory divergence during cotton domestication. *Nature Genetics* 49:579-587. https://doi.org/10.1038/ng.3807
93. Avni R, Nave M, Barad O, et al. (2017) Wild emmer genome architecture and diversity elucidate wheat evolution and domestication. *Science* 357:93-97. https://doi.org/10.1126/science.aan0032
94. Maccaferri M, Harris NS, Twardziok SO, et al. (2019) Durum wheat genome highlights past domestication signatures and future improvement targets. *Nature Genetics* 51:885-895. https://doi.org/10.1038/s41588-019-0381-3
95. Walkowiak S, Gao L, Monat C, et al. (2020) Multiple wheat genomes reveal global variation in modern breeding. *Nature* 588:277-283. https://doi.org/10.1038/s41586-020-2961-x
96. Song JM, Guan Z, Hu J, et al. (2020) Eight high-quality genomes reveal pan-genome architecture and ecotype differentiation of Brassica napus. *Nature Plants* 6:34-45. https://doi.org/10.1038/s41477-019-0577-7
97. Chen ZJ, Sreedasyam A, Ando A, et al. (2020) Genomic diversifications of five Gossypium allopolyploid species and their impact on cotton improvement. *Nature Genetics* 52:525-533. https://doi.org/10.1038/s41588-020-0614-5
98. Comai L (2005) The advantages and disadvantages of being polyploid. *Nature Reviews Genetics* 6:836-846. https://doi.org/10.1038/nrg1711
99. Van de Peer Y, Maere S, Meyer A (2009) The evolutionary significance of ancient genome duplications. *Nature Reviews Genetics* 10:725-732. https://doi.org/10.1038/nrg2600
100. Van de Peer Y, Mizrachi E, Marchal K (2017) The evolutionary significance of polyploidy. *Nature Reviews Genetics* 18:411-424. https://doi.org/10.1038/nrg.2017.26
101. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
102. Tang H, Bowers JE, Wang X, et al. (2008) Synteny and Collinearity in Plant Genomes. *Science* 320:486-488. https://doi.org/10.1126/science.1153917
103. Murat F, Armero A, Pont C, et al. (2017) Reconstructing the genome of the most recent common ancestor of flowering plants. *Nature Genetics* 49:490-496. https://doi.org/10.1038/ng.3813
104. Jiao Y, Wickett NJ, Ayyampalayam S, et al. (2011) Ancestral polyploidy in seed plants and angiosperms. *Nature* 473:97-100. https://doi.org/10.1038/nature09916
105. Aköz G, Nordborg M (2019) The Aquilegia genome reveals a hybrid origin of core eudicots. *Genome Biology* 20:256. https://doi.org/10.1186/s13059-019-1888-8
106. Chanderbali AS, Berger BA, Howarth DG, et al. (2017) Evolution of floral diversity: genomics, genes and gamma. *Philosophical Transactions of the Royal Society B: Biological Sciences* 372:20150509. https://doi.org/10.1098/rstb.2015.0509
107. Murat F, Zhang R, Guizard S, et al. (2015) Karyotype and Gene Order Evolution from Reconstructed Extinct Ancestors Highlight Contrasts in Genome Plasticity of Modern Rosid Crops. *Genome Biology and Evolution* 7:735-749. https://doi.org/10.1093/gbe/evv014
108. Paterson AH, Bowers JE, Bruggmann R, et al. (2009) The Sorghum bicolor genome and the diversification of grasses. *Nature* 457:551-556. https://doi.org/10.1038/nature07723
109. Wang Y, Tang H, DeBarry JD, et al. (2012) MCScanX: a toolkit for detection and evolutionary analysis of gene synteny and collinearity. *Nucleic Acids Research* 40:e49-e49. https://doi.org/10.1093/nar/gkr1293
110. Sun P, Jiao B, Yang Y, et al. (2022) WGDI: A user-friendly toolkit for evolutionary analyses of whole-genome duplications and ancestral karyotypes. *Molecular Plant* 15:1841-1851. https://doi.org/10.1016/j.molp.2022.10.018
111. The International Wheat Genome Sequencing Consortium (IWGSC), Appels R, Eversole K, et al. (2018) Shifting the limits in wheat research and breeding using a fully annotated reference genome. *Science* 361:eaar7191. https://doi.org/10.1126/science.aar7191
112. Wang M, Tu L, Yuan D, et al. (2019) Reference genome sequences of two cultivated allotetraploid cottons, Gossypium hirsutum and Gossypium barbadense. *Nature Genetics* 51:224-229. https://doi.org/10.1038/s41588-018-0282-x
113. Yang J, Liu D, Wang X, et al. (2016) The genome sequence of allopolyploid Brassica juncea and analysis of differential homoeolog gene expression influencing selection. *Nature Genetics* 48:1225-1232. https://doi.org/10.1038/ng.3657
114. Bertioli DJ, Jenkins J, Clevenger J, et al. (2019) The genome sequence of segmental allotetraploid peanut Arachis hypogaea. *Nature Genetics* 51:877-884. https://doi.org/10.1038/s41588-019-0405-z
115. Dong P, Tu X, Chu PY, et al. (2017) 3D Chromatin Architecture of Large Plant Genomes Determined by Local A/B Compartments. *Molecular Plant* 10:1497-1509. https://doi.org/10.1016/j.molp.2017.11.005
116. Dong P, Tu X, Li H, et al. (2020) Tissue‐specific Hi‐C analyses of rice, foxtail millet and maize suggest non‐canonical function of plant chromatin domains. *Journal of Integrative Plant Biology* 62:201-217. https://doi.org/10.1111/jipb.12809
117. Wang M, Wang P, Lin M, et al. (2018) Evolutionary dynamics of 3D genome architecture following polyploidization in cotton. *Nature Plants* 4:90-97. https://doi.org/10.1038/s41477-017-0096-3
118. Concia L, Veluchamy A, Ramirez-Prado JS, et al. (2020) Wheat chromatin architecture is organized in genome territories and transcription factories. *Genome Biology* 21:104. https://doi.org/10.1186/s13059-020-01998-1
119. Jia J, Xie Y, Cheng J, et al. (2021) Homology-mediated inter-chromosomal interactions in hexaploid wheat lead to specific subgenome territories following polyploidization and introgression. *Genome Biology* 22:26. https://doi.org/10.1186/s13059-020-02225-7
120. Han J, Lopez-Arredondo D, Yu G, et al. (2022) Genome-wide chromatin accessibility analysis unveils open chromatin convergent evolution during polyploidization in cotton. *Proceedings of the National Academy of Sciences* 119:e2209743119. https://doi.org/10.1073/pnas.2209743119
121. Fang C, Jiang N, Teresi SJ, et al. (2024) Dynamics of accessible chromatin regions and subgenome dominance in octoploid strawberry. *Nature Communications* 15:2491. https://doi.org/10.1038/s41467-024-46861-0
122. Zemach A, Kim MY, Hsieh PH, et al. (2013) The Arabidopsis Nucleosome Remodeler DDM1 Allows DNA Methyltransferases to Access H1-Containing Heterochromatin. *Cell* 153:193-205. https://doi.org/10.1016/j.cell.2013.02.033
123. Cheng F, Sun R, Hou X, et al. (2016) Subgenome parallel selection is associated with morphotype diversification and convergent crop domestication in Brassica rapa and Brassica oleracea. *Nature Genetics* 48:1218-1224. https://doi.org/10.1038/ng.3634
124. Pires JC, Conant GC (2016) Robust Yet Fragile: Expression Noise, Protein Misfolding, and Gene Dosage in the Evolution of Genomes. *Annual Review of Genetics* 50:113-131. https://doi.org/10.1146/annurev-genet-120215-035400
125. Conant GC, Wolfe KH (2008) Turning a hobby into a job: How duplicated genes find new functions. *Nature Reviews Genetics* 9:938-950. https://doi.org/10.1038/nrg2482
126. Lynch M, Conery JS (2000) The Evolutionary Fate and Consequences of Duplicate Genes. *Science* 290:1151-1155. https://doi.org/10.1126/science.290.5494.1151
127. Freeling M, Thomas BC (2006) Gene-balanced duplications, like tetraploidy, provide predictable drive to increase morphological complexity. *Genome Research* 16:805-814. https://doi.org/10.1101/gr.3681406
128. Freeling M, Lyons E, Pedersen B, et al. (2008) Many or most genes in Arabidopsis transposed after the origin of the order Brassicales. *Genome Research* 18:1924-1937. https://doi.org/10.1101/gr.081026.108
129. McManus CJ, Coolon JD, Duff MO, et al. (2010) Regulatory divergence in Drosophila revealed by mRNA-seq. *Genome Research* 20:816-825. https://doi.org/10.1101/gr.102491.109
