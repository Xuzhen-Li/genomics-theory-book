# 第 41 章 适合度景观、上位性与进化的可预测性

**地位：符号上位性限制可进入的突变路径为部分验证。小规模组合酶与蛋白景观的直接轨迹证实了这种限制，但在更高维或多峰系统中，间接路径可以绕过陷阱，一项全基因组细菌研究也发现符号上位性颇为罕见（现代证据 [3, 8, 9, 10, 18]）。收益递减上位性塑造适应轨迹为已验证。细菌和酵母中的直接实验均表明，高适合度遗传背景上的收益更小且适应减速，尽管单个突变和环境变化可以改写特定相互作用（现代证据 [10, 11, 12, 13, 19]）。适应的重复性为部分验证。表型趋同和基因重复利用在微生物实验及若干自然和驯化谱系中反复出现，但重复结果跨越从平行到非平行的连续谱，并伴随历史偶然性、环境异质性、基因流、克隆干扰和多基因冗余（现代证据 [21, 22, 29, 30, 31, 32, 36, 66, 67, 68, 69]）。**

## 41.1 内容与历史

### 41.1.1 理论的陈述

适合度景观刻画基因型到适合度的映射 [6]，在分子水平上把核苷酸序列空间投射为生物体的繁殖成功 [7]。在适应性步移理论中，各个基因型占据由单突变邻点构成的空间并对应各自适合度，适应则沿着适合度更高的邻点向局部最优或全局最优推进 [1]。上位性指突变对适合度的非加性相互作用 [8]。地形复杂性只能源于上位性 [7]。小规模突变集合的实验重建很快激发了对进化可预测性的理论分析 [6]，而针对一个 β-内酰胺酶等位基因的研究进一步指出，生物物理多效性可能限制大量蛋白质进化 [3]。这一脉络将序列空间与第 13 章和第 31 章联系起来。

### 41.1.2 历史与关键论文

适合度景观长期主要用作隐喻（见第 14 章），根源在于人们对其结构所知甚少 [6]。定量理论率先破局。1987 年，适应性步移理论分析了不相关景观和相关景观上的局部最优与步移长度，识别出两个复杂性极限：可达到的最优解趋近于系综平均性质，而且在固定突变率下，选择可能无法到达相连的最优解 [1]。2005 年的一篇综述指出，当实验发现形态进化有时仅涉及少量遗传变化、其中部分带有较大的表型或适合度效应后，适应理论随之迅速发展 [2]。

实证工作随后跟进。在实验室中重建未见过的中间体，使研究者得以直接追问进化为何走上特定路径 [4]。2005 年，针对异丙基苹果酸脱氢酶中控制辅酶利用的 6 个氨基酸研究表明，各残基对酶功能呈加性效应，上位性仅限于适合度层面，烟酰胺腺嘌呤二核苷酸（NAD）利用构成全局最优 [5]。2006 年，一个 β-内酰胺酶等位基因携带 5 个点突变，合力将细菌对一种临床重要抗生素的抗性提高了约 10 万倍，但其 120 条突变轨迹中有 102 条对达尔文选择不可进入 [3]。到 2014 年，这类组合研究已激发起对进化可预测性的理论分析，一篇综述随之探讨了建立更现实景观模型的可能性 [6]。

## 41.2 预测

### 41.2.1 符号上位性限制可进入的突变路径

突变效应的正负可随遗传背景翻转 [8]。在符号上位性下，这种相互作用会限制被选择突变的类型和先后顺序，令整条适应路径取决于首个随机替换 [8]。在携带 5 个突变的 β-内酰胺酶等位基因中，有 4 个突变在某些组合里未能提高耐药性，使 120 条轨迹中的 102 条对达尔文选择不可进入，其余许多轨迹的实现概率也微乎其微 [3]。

相互作用远不止于成对位点。将两两上位性推广至任意突变子集后，几乎每一个被检验的已发表景观都显露出大量高阶上位性 [7]。但直接路径受阻未必将进化彻底困死。在二氢叶酸还原酶 7 个甲氧苄啶抗性突变构成的多峰景观上，上位性限制了直接路径，却开辟出涉及适应性获得及随后丢失或改变的间接路径，从而提高了峰的可进入性，并延迟了对基因型命运的确定 [9]。

![图 41.1](../figures/ch41/fig41_1_sign_epistasis_paths.png)

**图 41.1. 符号上位性下可进入与不可进入的突变路径。** 子图（a）对比了加性景观上的直接突变路径与携带 5 个突变的β-内酰胺酶景观，后者中 120 条轨迹有 102 条对达尔文选择不可进入。子图（b）展示了在七位点二氢叶酸还原酶和四位点蛋白 GB1 景观上，涉及突变适应性获得及随后丢失的间接路径如何绕过受阻的直接轨迹。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py) 生成。
数据来源： [3, 9, 18]；[需补引: 本图的公开数据集]。

### 41.2.2 收益递减上位性塑造适应轨迹

在一个*Escherichia coli*群体中，最先固定的 5 个有利突变之间的上位性随预期收益增大而变得更负，趋向收益递减，支持适应速率下降的模型 [10]。高背景适合度同样压低了新途径的增益。在一种新引入代谢途径的细菌里，4 个位点中有 3 个位点的比例选择收益在适合度更高的背景上下降，符合收益成本模型 [11]。

在由不同单一基因型建立的酵母品系中，适合度较低的群体比适合度较高的群体适应得更快，最终达到相似的适合度 [12]。沿同一轨迹起始的*E. coli*群体印证了这一机制：适应能力下降反映了有利突变在高适合度背景上效应变小，新有利突变之间却未出现更高的相似性，支持全局上位性与可预测的表型轨迹 [13]。简单统计模型也能捕捉这种规律。只要把简单的突变贡献先映射到未观测性状、再非线性映射到观测性状，所得模型就与 3 种蛋白质高度拟合 [14]。

![图 41.2](../figures/ch41/fig41_2_diminishing_returns_epistasis.png)

**图 41.2. 跨遗传背景的收益递减上位性。** 子图（a）将引入的有利突变的选择收益对背景适合度作图，表明在*Escherichia coli*以及携带工程化代谢途径的细菌中，比例收益在适合度更高的背景上下降。子图（b）比较了由不同初始基因型建立的重复酵母群体的适合度增益，表明从适合度较低的起始背景出发时适应更快。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py) 生成。
数据来源： [10, 11, 12, 13]；[需补引: 本图的公开数据集]。

### 41.2.3 选择越强、突变供应越多，重复性越高

理论通常预期，更强的选择与更大的突变供应会带来更高的遗传重复性 [需补引: 将选择强度和突变供应与遗传重复性联系起来的理论推导]。哪些因素驱动平行进化，理论模型提出了多种可能，但仍需实验检验 [21]。实际群体里，确定性与随机性始终并存。在富营养培养基中培养 1,000 代的 40 个重复*Saccharomyces cerevisiae*群体中，决定性选择有利于平行方案，搭便车与克隆干扰则增加了随机变异 [29]。

自然界已发表研究给出的平均基因重复利用概率在定位研究中为 0.32，在候选基因研究中达 0.55；随着共同祖先年代增长，这一概率从约 0.8 下降至 0.1 至 0.4，且平行性高于趋同 [22]。一份涵盖动物、植物和酵母中 1008 个改变表型等位基因的目录，列出了超过 100 个直系同源位点上重复从头突变的热点 [23]。为什么偏偏是这些位点反复中选？一种新兴假说认为，被重复利用的靶点在最大化适应的同时最小化多效性 [24]。

## 41.3 支持证据

### 41.3.1 小规模突变集合的组合景观

在实验室中重建未见过的中间体，首次让研究者看到了实证景观的真实轮廓 [4]。两个早期酶学体系率先给出了清晰证据。在控制异丙基苹果酸脱氢酶辅酶利用的 6 个氨基酸中，每个残基对酶功能呈加性贡献，上位性仅限于适合度层面，基因型、表型与适合度的逐级映射表明 NAD 利用为全局最优 [5]。在一个 β-内酰胺酶等位基因中，5 个突变里有 4 个在某些组合下未能提高抗性，直接阻断了 120 条轨迹中的 102 条 [3]。

对酵母 Hsp90 一段 9 氨基酸区域中所有单点突变体的测定显示，其适合度效应与近中性模型高度一致（见第 4 章） [15]。双突变扫描进一步揭示了上位性偏向。对蛋白 G 的 IgG 结合结构域（GB1）所有单突变以及所有位点间双突变进行定量发现，显著的负上位性比显著的正上位性更为常见，且主要发生在去稳定突变之间，许多有害突变也在至少一种其他遗传背景上转为有利 [49]。一篇综述随之区分了特异性物理上位性与非特异性非线性映射上位性 [16]。

### 41.3.2 重复的实验群体趋同于相同基因

实验使趋同得以定量，因为发生趋同的重复群体比例是已知的 [31]。大肠杆菌的长期基因组数据印证了这一点。在 12 个*Escherichia coli*群体历经 5 万代获得的 264 个完整基因组中，保持祖先突变率的品系支持如下模型：大多数固定的突变是有利的，但该比例随适合度上升而下降；与突变积累品系相比，非同义突变、基因间突变、插入和缺失突变均呈过度代表 [28]。

在历经 1,000 代的 40 个*Saccharomyces cerevisiae*群体中，有利突变与搭便车突变群相伴反复出现 [29]。跨度更长的酵母实验同样如此。在 3 种环境中历经约 1 万代的 205 个*S. cerevisiae*群体（124 个单倍体、81 个二倍体）里，适应能力下降伴随着广泛的遗传平行性 [30]。在 5 种环境中的 15 个*Pseudomonas fluorescens*群体中，重复变化横跨表型、基因和核苷酸水平，在相同环境内及具有空间结构的多资源环境中平行性更高 [21]。

### 41.3.3 人类乳糖酶持续性的趋同变异

人类乳糖酶持续性是分子趋同的著名例证。在 9 个芬兰家系和来自 4 个群体的 236 名个体中，位于*LCT*上游约 14 kb 处的 C/T-13910 与经生化验证的乳糖酶缺乏完全相关，G/A-22018 则在 236 例中与 229 例相关 [38]。非洲人群独立出现了不同的调控变异：在 470 名坦桑尼亚人、肯尼亚人和苏丹人中，G/C-14010、T/G-13915 和 C/G-13907 坐落于不同于欧洲 C/T-13910 且彼此相异的单倍型上，在体外均可增强*LCT*转录，其中 C-14010 纯合性 >2.0 Mb，符合近约 7,000 年来的选择性扫荡特征（见第 9 章） [37]。

对覆盖 63 个群体的 819 名非洲人和 154 名非非洲人测序后，研究者证实了*MCM6*第 13 内含子中的 C-14010、G-13907 和 G-13915 与乳糖酶持续性的关联，识别出 G-12962 和 T-956，并在东非人群与中非富拉尼人中检测到近期正选择信号 [39]。已知的 5 种变异在欧亚大陆为单基因型，在非洲大多为多基因型，但它们在各群体中的频率之谜仍然存在 [40]。欧洲的选择动因同样复杂。后续分析表明，饥荒与病原体代用指标比乳品利用程度更能解释史前选择 [41]。

## 41.4 反面证据与难点

### 41.4.1 长期实验中柠檬酸利用创新的偶然性

关键创新往往系于罕见的历史契机。在超过 3 万代里，12 个*Escherichia coli*群体无一进化出需氧柠檬酸利用（Cit⁺）能力，直到其中一个群体在 3.15 万代时才实现突破 [32]。随后的重放实验在 8.4 × 10¹² 个祖先细胞以及来自最初 1.5 万代 60 个克隆的 9 × 10¹² 个细胞中均未发现 Cit⁺ 突变体，较晚期的克隆却表现出更强的进化出 Cit⁺ 的倾向，表明到 2 万代时已发生潜能化 [32]。

在一次串联重复为沉默的柠檬酸转运蛋白捕获需氧表达启动子之前，至少有 3 个进化枝共存了超过 1 万代 [33]。一个早期的*gltA*突变先是提高了柠檬酸合酶活性并有助于保留初步的 Cit⁺ 表型，随后转为有害，直到降低活性的*gltA*突变进化出来才得到缓解 [35]。竞争环境进一步抬高了创新门槛。重演实验发现，祖先背景上的微弱收益受到竞争与反潜能化背景的阻断，使 Cit⁺ 可能只在恢复突变出现且适应放缓之后才发生 [34]。在超过 6.5 万代中，性状同时表现出趋同与分化，有可能在一个时间尺度上分化，而在另一个时间尺度上趋同 [31]。

![图 41.5](../figures/ch41/fig41_5_contingency_replay_citrate_innovation.png)

**图 41.5. 进化偶然性：历史重演实验与柠檬酸利用创新。** (a) 长期大肠杆菌（*Escherichia coli*）进化实验从一个冷冻的祖先克隆出发，在含丰富柠檬酸的葡萄糖限制培养基中进行。12 个重复群体中有 11 个始终不能在有氧条件下摄入柠檬酸（Cit−），而 Ara−3 群体到约 31,500 代时进化出了有氧柠檬酸利用能力（Cit+）[32]。图中把这一创新画成三步：较早的背景突变营造了许可性的遗传背景（潜能化，约 20,000 代）[32, 35]；一次串联重复为沉默的 *citT* 转运蛋白捕获了一个在有氧条件下表达的启动子（现实化，约 31,500 代）[33]；随后的突变进一步增强了 Cit+ 生长（精化）[35]。(b) 用 Ara−3 谱系的冷冻样本做的重演实验中，来自最初 15,000 代的克隆没有产生 Cit+ 突变体，而较晚的、已潜能化的克隆进化出 Cit+ 的倾向更强 [32]，说明罕见的早期突变可以改变可到达的突变邻域 [36]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[32, 33, 35, 36]。

### 41.4.2 景观只被局部抽样

现有实证景观只抽样了极小的序列邻域。它们要么根据系统发育或实验中观测到的小规模突变集合构建全部组合 [6]，要么局限于野生型序列附近的单突变体和双突变体，抑或双氨基酸子图 [18]。蛋白质序列空间的真实维度要高得多，对应 L 个位点共有 20 的 L 次方种序列，且两个以上位点之间可能存在高阶相互作用 [18]。在蛋白 GB1 四位点的全部 20⁴ = 16 万个变异体中，互反符号上位性阻断了许多直接路径，但涉及获得与丢失的间接路径绕过了这些陷阱 [18]。

对数万个水母（*Aequorea victoria*）绿色荧光蛋白（avGFP）衍生物的荧光测定表明，其适合度景观相当狭窄：3/4 的单突变体降低了荧光，半数携带 4 个突变的衍生物完全无荧光，而一个直系同源序列分化模型预测了这些数据中检出的上位性程度 [48]。方法学局限随之显现。一篇综述梳理了该领域的方法学问题 [6]，另一篇综述则描述了景观模型正日益整合进可应用统计框架的进展 [17]。

![图 41.3](../figures/ch41/published/wu2016_fig1.jpg)

**图 41.3.** 四位点蛋白 GB1 适合度景观中成对上位性对直接适应路径的限制。（A）连接野生型 VDGV 与四重突变体 WLFA 及所有中间体的示例子图，粗箭头标出唯一可达的直接路径。（B）不同子图中可达直接路径的数量分布。（C）不同序列空间邻域中幅度上位性、符号上位性与互惠符号上位性的比例。原样转载自 Wu NC, Dai L, Olson CA, Lloyd-Smith JO, Sun R (2016) Adaptation in protein fitness landscapes is facilitated by indirect paths. *eLife* 5:e16965. https://doi.org/10.7554/eLife.16965（Figure 1；PMC4985287）。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

### 41.4.3 景观随环境改变

上位性相互作用会随环境切换而改变 [19]。在一个*Escherichia coli*群体中，最先固定的 5 个有利突变的全部 32（= 2⁵）种组合在选择环境中构成平滑的单峰收益递减景观 [19]。将其移入从 1,920 种筛选条件里选出的两种替代环境后，整体上的收益递减依然成立，但若干突变在特定遗传背景上转为有害，这一变化来自相互作用本身的改写，有别于一致的多效性 [19]。

基于数百万个随机*Saccharomyces cerevisiae*启动子建立的模型表明，跨环境相互冲突的表达目标限制了表达适应 [59]。野生群体同样显露出环境的主导作用。在 16 对湖泊与溪流三刺鱼成对群体中，平行度较低的环境差异对应较低的形态平行性，也对应潜在基因组选择靶标的较低平行性 [66]；在*Timema*竹节虫中，一种形态型符合负频率依赖选择，但在多重选择因素与环境不确定性下，其他形态型的频率变化仍无法预测 [67]。

## 41.5 地位与理由

### 41.5.1 地位标签及其理由

符号上位性限制可进入路径为**部分验证**。对 β-内酰胺酶 [3]、二氢叶酸还原酶 [9] 与 GB1 [18] 的研究报道了受阻或受限的直接路径，且初始替换在 TEM-1 β-内酰胺酶中将进化导向了不同途径 [8]。但另一面同样清晰：间接路径在 GB1 中绕过了陷阱 [18]，在二氢叶酸还原酶中提高了峰的可进入性 [9]，而符号上位性在一个*Escherichia coli*群体中颇为罕见 [10]。

收益递减上位性在实验微生物中为**已验证**。在*E. coli* [10, 13, 19]、一种经途径改造的细菌 [11] 和酵母 [12] 中开展的直接实验均报道，适合度更高的背景上收益更小，或从较低适合度出发时适应更快，尽管个别情形仍存在例外 [10, 19]。

重复性判定为**部分验证**。微生物实验 [21, 30]、人类乳糖酶持续性 [37]、三刺鱼 [62, 63]、部分共享变异的鳉鱼 [64]、针叶树 [65]、禾谷类 [45] 以及基因重复利用估计 [22] 均报道了趋同或平行性。与之相对，历史偶然性 [32, 34]、搭便车 [29]、环境变异与基因流 [66] 以及多基因冗余 [69, 70] 指向平行度较低的结果，多篇综述亦总结出趋同与分化并存的格局 [31, 36]，整体分布于一条（非）平行的连续谱上 [68]。

### 41.5.2 什么结果会改变判断

当前实证景观的视野仍然有限。现有抽样集中在小规模组合突变集合 [6] 或单个蛋白质的邻域 [18]，定量预测框架也主要依托微生物、病毒、癌症和免疫库的进化枝动态 [20]。关于重放生命之带和（非）平行进化的综合评述指出，趋同模式常与机制、形式及重复性上的广泛变异并存 [36, 68]。几项针对性检验有望改写现有判断：在波动环境中测量更高维的多基因适合度景观，有助于弄清符号上位性是普遍限制整体生物的适应，还是经常经由间接路径被绕过；在有性、多细胞和自然群体中直接检验收益递减上位性，有助于明确已验证这一等级能否延伸到克隆微生物之外；跨生态梯度与多基因结构定量重复进化轨迹，则可能解决自然适应何时可预测、何时由偶然性主导的问题。

## 41.6 植物、作物与葡萄

### 41.6.1 作物驯化综合征基因的趋同

作物为检验平行进化提供了清晰体系。自 1 万年前起，古代人类到 4,000 年前已驯化水稻、小麦和玉米等主要作物，早期整理的基因列表初步提示多种发育途径成为选择靶标 [42]。驯化发生于不到 1.2 万年前的近期选择之下，又有考古与历史记录佐证，使作物成为良好的进化模型；定位、关联和重测序研究揭示了相同途径与蛋白质中的平行突变 [43]。分子分析表明，趋同的驯化性状常涉及直系同源基因或途径，这有助于为新作物界定候选基因 [44]。目前未查到关于葡萄的实证适合度景观或平行驯化研究。

### 41.6.2 禾谷类中平行的驯化位点

禾谷类驯化绕不开落粒性的丧失 [45, 46]。在高粱中，*Shattering1*（*Sh1*）携带 3 种单倍型，分别为调控变异、一个 2.2-kb 缺失以及第 4 内含子 GT 变为 GG 的剪接变异，提示 3 次独立起源；水稻*OsSh1*与玉米*ZmSh1-1*和*ZmSh1-5.1*+*ZmSh1-5.2*的结果表明，高粱、水稻和玉米在该位点经历了平行选择 [45]。

水稻与玉米的驯化位点提供了对照。在水稻中，*qSH1*的一个 5′ 调控区 SNP 使离层无法形成而导致落粒性丧失，并在*japonica*水稻中与落粒性相关，意味着它是人工选择的靶标 [46]。在玉米中，*tb1*调控区的一个*Hopscotch*转座子插入增强了表达，部分解释了顶端优势的增强；分子定年显示该插入早于玉米驯化至少 1 万年，表明选择作用于现存变异 [47]。

## 41.7 用公开数据检验

### 41.7.1 数据

MaveDB（https://www.mavedb.org）是一个开源公共数据库，收录来自多重变异效应分析（MAVE）的大规模测量结果，涵盖单次实验检测数千个变异的深度突变扫描和大规模平行报告基因实验 [53]。全蛋白测定还包括 41.4.2 的 avGFP 荧光数据 [48]。

产生序列数据的纵向研究包括 12 个*Escherichia coli*群体历经 5 万代获得的 264 个完整基因组 [28]、这 12 个群体中直至 6 万代每隔 500 代采样的全基因组宏基因组时间序列 [27]，以及在 3 种环境中进化约 1 万代的 205 个单倍体和二倍体*Saccharomyces cerevisiae*群体的适合度测量与测序数据 [30]。具体数据存放位置需查阅原始论文。

### 41.7.2 工具

不同数据结构对应不同的分析工具。MaveDB 所托管的变异效应图谱可由配套应用 MaveVis 完成检索、可视化和背景化分析 [53]。组合景观的定量分析依托广义数学表达式，将两两上位性推广至突变子集间的任意高阶相互作用 [7]。若要从稀疏诱变文库中推断全局上位性，相应统计建模框架会拟合一个加性的未观测性状，再经非线性映射连接到所测表型 [14]。面对包含 2¹³ 个突变体的荧光蛋白景观这类高阶组合数据集，稀疏计算学习策略可以识别出从有限测量预测表型所需的相关上位性相互作用子集 [51]。当实验跨遗传背景测定结合与蛋白丰度等多种分子表型时，神经网络热力学模型能够推断因果性的生物物理突变效应与变构景观 [52]。

### 41.7.3 分析

分析公开图谱，宜遵循由简入繁的思路。评估公开变异效应图谱中的上位性，第一步是通过 MaveDB 和 MaveVis 检索整理好的数据集 [53]，在引入特定高阶相互作用之前先拟合全局上位性非线性变换，以检验有多少非加性反映了潜在的未观测性状 [14]。在组合完备的多突变体数据集上，可以在部分基因型上训练稀疏相互作用模型来预测留出表型，并枚举亲本序列之间的单突变轨迹，从而定量进化可进入性 [51]。

纵向实验数据的分析重心则在群体动态。在由不同基因型建立的重复进化实验中，将适合度增长速率与初始背景适合度作对比，可检验全局上位性是否在不同突变路径下仍驱动群体趋向相似的最终适合度 [12]。跨重复时间序列测序数据集追踪同步等位基因群，则能把有利于平行突变的决定性选择与随机遗传搭便车和克隆干扰区分开来 [29]。

### 41.7.4 什么结果会推翻这一框架

实证景观分析旨在提炼组织原则，将基因型与适合度结构同进化可预测性联系起来 [6]，理论适合度景观模型也在不断融入连接进化、分子生物学和系统生物学的统计框架 [17]。但静态单景观假设存在清晰的失效边界。只要微小环境波动就能不可预测地改写基因型与适合度的排序，只要完整序列空间中密集的高阶上位性让稀疏近似和全局上位性近似失效，或者自发生态共存与频率依赖选择重塑适合度的速度快于群体攀登局部峰的速度，这一静态框架就会站不住脚。一旦静态景观预测在恒定环境实验室系统之外系统性失灵，研究就必须转向动态耦合的生态与进化模型。

## 41.8 近年新发现（2015–2026）

### 41.8.1 超过 6 万代的长期实验

2013 年的*Escherichia coli*长期进化实验表明，历经 20 年、5 万代之后，适合度增益并未触及平台，依旧遵循依赖于上位性和克隆干扰的幂律关系 [26]。全基因组测序揭示了背后的分子节奏。在这 12 个群体历经 5 万代获得的 264 个完整基因组中，保留祖先突变率的品系支持如下模型：大多数固定的突变是有利的，有利突变的比例随适合度上升而下降，中性突变以恒定速率积累 [28]。相比经历瓶颈的突变积累品系，非同义突变、基因间突变、插入和缺失突变呈过度代表，支持大多数高频突变受选择青睐的推断 [28]。

对这 12 个*E. coli*群体直至 6 万代、每隔 500 代开展的宏基因组测序表明，虽然适合度增长速率下降，快速适应信号仍贯穿整个实验，多个有利变异持续同时竞争 [27]。群体结构并未走向单一。大多数群体中自发出现了长期准稳定共存，进化在每个进化枝内持续进行，且随着上位性与历史偶然性改变对不同基因的选择强度，选择靶标也在随时间转移 [27]。一篇涵盖近 30 年和超过 6.5 万代的综述总结了适合度、形态、新资源利用、突变率、基因组变化与多态性等方面趋同与分化并存的现象 [31]。

在 3 种环境中进化约 1 万代的 205 个*Saccharomyces cerevisiae*群体（124 个单倍体、81 个二倍体）里，研究者发现了可重复的适应能力下降，伴随稳定的突变积累、广泛的遗传平行性和历史偶然性 [30]。酵母与细菌的动态存在明显差异。与*E. coli*不同，这些酵母群体既未表现出长期共存，也未表现出高度升高的突变率，而二倍体适应涉及杂合固定和频繁的杂合性丢失 [30]。

![图 41.4](../figures/ch41/fig41_4_long_term_fitness_trajectories.png)

**图 41.4. 实验群体中的长期适合度轨迹与分子进化。** 子图（a）描绘了 12 个*Escherichia coli*群体在 5 万代中未出现平台期的持续幂律适合度增益，并伴随直至 6 万代关于竞争性有利变异和共存进化枝的宏基因组信号。子图（b）总结了 205 个单倍体和二倍体*Saccharomyces cerevisiae*群体在约 1 万代中可重复的适应能力下降和遗传平行性。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py) 生成。
数据来源： [26, 27, 30]；[需补引: 本图的公开数据集]。

### 41.8.2 趋同进化的遗传原因

2013 年的一篇综述将独立产生相似或相同突变的平行进化，与经由共享等位基因实现的旁系遗传进化区分开来，并指出一个新兴假说：被重复利用的靶点在最大化适应的同时最小化多效性 [24]。更长时间尺度上亦然。2015 年的一篇综合评述认为，尽管突变水平上不可预测，更高层次的可预测性仍可在长期尺度上涌现，动物、植物和酵母中的相似表型常涉及相同基因中的独立突变 [25]。

在 5 种环境中的 15 个*Pseudomonas fluorescens*群体里，基因水平的平行性在相同环境内及具有空间结构的多资源环境中更高，但变化幅度很大，且与可用有利突变数量呈负相关 [21]。野生群体呈现了不同情形。适应严重污染的地理隔离鳉鱼群体在可能赋予耐受性的变异处呈现选择性扫荡信号，部分变异在抗性群体间共享，提示高遗传多样性使选择得以作用于现有变异 [64]。尽管经历了 1.4 亿年的独立进化，扭叶松与内陆云杉仍共享 47 个与气候相关的基因且富含重复基因，表明对气候的适应在遗传上可能受限 [65]。

2018 年的一篇综述将重复结果界定为从平行到非平行的定量连续谱 [68]。自然体系确实落在这一连续谱上。在 16 对湖泊与溪流三刺鱼（*Gasterosteus aculeatus*）成对群体中，环境差异的平行度较低时，形态分化方向与潜在基因组选择靶标的平行度也较低，分化幅度则更好地由湖泊与溪流间的基因流解释 [66]。在*Timema*竹节虫中，可能由捕食引起的负频率依赖选择拟合了一种形态型，其他形态型的频率仍然不可预测 [67]。就欧洲乳糖酶持续性而言，来自过去 9,000 年间超过 550 处考古遗址的约 7,000 份陶器脂类残留物提示，随乳品利用变化的选择对轨迹的解释并不优于恒定选择，模型似然则表明，饥荒和/或病原体暴露增加的代用指标比乳品利用程度更能解释选择 [41]。

### 41.8.3 整个蛋白的深度突变扫描

如 41.7.1 和 41.7.2 所述，多重变异效应分析（MAVE）经由 MaveDB 分发，MaveVis 用于检索、可视化和背景化其图谱 [53]。全蛋白测定已揭示出普遍的上位性。在 41.4.2 的 avGFP 景观中，多达 30% 的多突变体存在上位性，且主要通过稳定性阈值产生 [48]。

在 GB1 四位点的全部 16 万个变异体中，间接路径绕过了 41.4.2 所述的陷阱 [18]。2016 年的一篇综述区分了特异性物理上位性与源于性质到适合度非线性映射的非特异性上位性，指出特异性上位性施加了更严格的限制和更强的偶然性 [16]。41.2.2 中的非线性映射模型与 3 种蛋白质高度拟合 [14]。

一项针对连接两个表型不同的*Entacmaea quadricolor*荧光蛋白变异体全部 2¹³ 个突变体的研究，检验了最高达 13 阶的上位性，发现高阶相互作用虽然众多，结构却高度稀疏，从而在有限测量下也能准确预测表型 [51]。RNA 分子中，背景切换甚至更为剧烈。在一种酵母 tRNA 中，跨超过 500 个相关基因型的 87 对突变之间超过 4.5 万个相互作用表明，每一对突变都在至少 9% 的背景中发生相互作用，并在不同基因型间从正相互作用切换为负相互作用（错误发现率 < 0.1），每一个单突变也在某些近缘基因型中从有害切换为有利 [50]。

结合神经网络热力学模型对结合与蛋白丰度开展深度突变扫描后，研究者绘制了 SH3 结构域和 PDZ 结构域（人类中最常见的两种蛋白质相互作用结构域）的变构图谱：变构突变十分丰富，更可能出现在靠近结合界面的位置、甘氨酸残基处，以及在 PDZ 结构域中连接到相对表面的特定残基处 [52]。相互作用网络同样改写数量性状方差。在一个大型酵母杂交群体中，增容性遗传相互作用网络使单个位点解释的加性方差高度依赖于相互作用位点的等位基因频率，而将相互作用纳入考量往往改进了对多位点基因型类别表型的建模 [74]。

## 41.9 常见错误

解读适合度景观时，几类误判反复出现。最常见的一种，是将单一酶的景观直接推广到整个基因组。携带 5 个突变的 β-内酰胺酶确实因上位性阻断了 120 条路径中的 102 条 [3]，但在一个*Escherichia coli*群体最先固定的 5 个有利突变中，符号上位性颇为罕见 [10]，且间接路径在二氢叶酸还原酶 [9] 与 GB1 [18] 中绕过了受阻的直接路径。另一类常见误区，是假定高加性方差排除了上位性。数据和理论均发现，尽管存在非加性基因作用，加性方差通常占遗传方差的一半以上，且常常接近 100% [72]，同时加性本身就可以从上位性网络中涌现出来 [71]。

把单环境景观当成固定地形，同样站不住脚。在两种替代环境中，组合 5 个*E. coli*突变的 32 种基因型在总体上仍保持收益递减，但若干突变通过相互作用的改变在特定背景上变为有害 [19]。研究者也常将表型趋同等同于相同的遗传基础或单一原因。10 个*Drosophila simulans*重复群体虽在表型上趋同，依靠的却是 99 个受选择等位基因的不同子集 [69]；欧洲乳糖酶持续性的选择轨迹，同样与饥荒和病原体代用指标的拟合优于乳品利用程度 [41]。

恒定环境未必让进化步入平台期。在 12 个*E. coli*群体直至 6 万代的进化过程中，快速分子适应、变异竞争、共存以及选择靶标的转移始终持续 [27]。

## 41.10 未解决的问题

### 41.10.1 自然界中的进化有多可预测？

重放生命之带能否重演，至今仍有争议。一篇梳理实证与实验研究的综述发现，许多趋同适应模式与发生趋同的机制和形式上的大量变异并存 [36]。生物学家越来越多地摒弃二元视角，将自然界和实验室中的重复群体置于从平行到非平行的定量连续谱上考察 [68]。设想其他进化路径还会遇到四个问题：厘清偶然性的影响，设想与我们已知生物不同的生命体，寻找用于预测进化的相关概念，以及估计只发生过一次的复杂进化事件的概率 [25]。

实证适合度景观激发了理论可预测性分析 [6]，进化枝竞争模型也已能预测微生物、病毒、癌症和免疫库群体中的进化枝频率及广泛的遗传或表型转变 [20]。从受控体系走向野外，预测难度陡然上升。在自然*Timema*竹节虫群体中，可能来自捕食的负频率依赖选择仅使一种形态型的短期预测成为可能，在多重选择因素和环境不确定性下，其他形态型的频率仍无法预测 [67]。跨重复野生群体的长期基因组与表型时间序列，辅以明确的环境测量，有助于回答自然进化在何时可预测，并阐明偶然性在更长时间尺度上对预测的限制有多强。

### 41.10.2 有利突变效应分布的尾部形状如何？

新突变的适合度效应分布（DFE）在不同物种之间，以及编码 DNA 与非编码 DNA 之间各不相同（见第 3 章和第 4 章） [54]。有利突变本就罕见。受强选择的有利突变呈指数分布，有害突变的 DFE 则复杂且呈多峰分布 [54]。借助极值理论，群体遗传学模型预测，一个基因上的有利突变 DFE 呈指数分布，且无论野生型适合度排名如何都具有相同的均值 [55]。

跨环境测定*Pseudomonas fluorescens*中 665 个独立产生的单步突变后，尽管野生型适合度排名变化显著，所得的选择前有利突变 DFE 仍与指数分布无法区分 [56]。理论模型随之纳入了无性克隆干扰。一个关于大型无性群体中干扰的理论模型计算了适应速率与固定突变效应分布，其中包括呈指数分布的有利效应情形 [57]。在*Escherichia coli*中，5 万代的适应遵循依赖于上位性和克隆干扰的幂律适合度轨迹 [26]。跨越真核生物、非编码 DNA 和适合度更高背景的直接选择前测量，有助于查明指数不变性究竟有多普遍。

### 41.10.3 调控景观中符号上位性有多常见？

在浩瀚的序列空间中构建完整的适合度景观仍然难以实现 [59]。不过，调控元件的大规模测定已带来新线索。对来自 129 种真核生物的 1,137 个完整转录因子结合亲和力景观展开穷尽分析发现，峰的数量很少，可通行性介于加性零模型与随机打乱零模型之间，其中小鼠位点富含可通行的峰，酵母多样性则随峰规模增大而增加 [61]。对超过 1 亿个随机合成酵母启动子的测量构建了可预测约 94% 测试启动子表达与约 89% 天然启动子片段表达的模型；转录因子活性取决于结合位点所在链、位置、DNA 螺旋面和染色质环境，弱相互作用亦会影响表达 [58]。

基于数百万个随机*Saccharomyces cerevisiae*启动子训练的神经网络模型被用于研究表达分化，结果表明调控进化十分迅速并受收益递减上位性制约，调控突变效应大小遵循幂律，不同环境中相互冲突的表达目标限制了表达适应 [59]。先独立突变、再同时突变一个转录因子及其所抑制的启动子，揭示出增加表型变异的分子间上位性 [60]。调控景观中，符号上位性的实测证据仍少。这些调控研究中描述的上位性主要是收益递减上位性 [59] 或分子间上位性 [60]；本章所引研究中关于相互作用符号切换最清晰的测量，仍来自 41.8.3 所述的酵母 tRNA 研究 [50]。跨突变的顺式调控元件和反式因子开展组合适合度测定，有助于弄清符号上位性在调控景观中有多普遍。

### 41.10.4 可预测性是否延伸到多细胞生物？

多细胞生物中不乏位点重复利用的醒目案例。代表性实例包括三刺鱼中超过 200 万年历史的*Eda*单倍型 [62] 与反复发生的*Pitx1*增强子缺失 [63]、鳉鱼中部分共享的选择性扫荡变异 [64]，以及扭叶松和内陆云杉跨越 1.4 亿年共享的 47 个气候相关基因 [65]。但视野放宽后，局面很快复杂起来。湖泊与溪流三刺鱼成对群体横跨一条受环境和基因流塑造的连续谱 [66]；除一种形态型外，其他*Timema*形态型的频率依然不可预测 [67]；10 个*Drosophila simulans*重复群体虽在若干表型上趋同，99 个受选择等位基因（平均 s = 0.059）中的每一个都仅在一部分重复群体中频率上升 [69]。一篇综述将这种位点间异质性与重复群体间非平行性描述为多基因适应的特征，即许多等位基因组合都可以达到相同结果 [70]。

上位性与加性效应各自对性状变异的贡献也存在争议（见第 31 章） [71, 72]。方差组分数据和理论分析表明，尽管存在非加性基因作用，加性方差通常占遗传方差的一半以上，且常常接近 100% [72]。相反，加性可以从导致隐藏变异的上位性网络中涌现出来 [71]。果蝇与酵母的实验直接触及了这一分歧。在*Drosophila melanogaster*中，生活史 SNP 未能在远交的 Flyland 群体与*Drosophila*遗传参考群体（DGRP）的近交系之间重复，但其中大多数参与了 DGRP 中的上位性相互作用 [73]；在酵母中，将相互作用纳入考量则往往改进了多位点表型建模 [74]。野生基因组时间序列与杂交实验相结合，有助于解答可预测性在多细胞物种中究竟能延伸多远。

## 补充图（开放来源）

下图来自开放获取论文、Wikimedia Commons 和公有领域来源。每条图注均已写明出处与许可。

![图 41.6](../figures/external/anticrispr2024_fig5_fitness_landscape.jpg)

**图 41.6.** 抗 CRISPR 蛋白 AcrIIA4 的深度突变扫描适合度景观。 原样转载自 Stadelmann T, Heid D, Jendrusch M 等 (2024) A deep mutational scanning platform to characterize the fitness landscape of anti-CRISPR proteins. *Nucleic Acids Research* 52:e103, Fig. 5. https://doi.org/10.1093/nar/gkae1052。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Kauffman S, Levin S (1987) Towards a general theory of adaptive walks on rugged landscapes. *Journal of Theoretical Biology* 128:11-45. https://doi.org/10.1016/s0022-5193(87)80029-2
[2] Orr HA (2005) The genetic theory of adaptation: a brief history. *Nature Reviews Genetics* 6:119-127. https://doi.org/10.1038/nrg1523
[3] Weinreich DM, Delaney NF, DePristo MA, et al. (2006) Darwinian Evolution Can Follow Only Very Few Mutational Paths to Fitter Proteins. *Science* 312:111-114. https://doi.org/10.1126/science.1123539
[4] Poelwijk FJ, Kiviet DJ, Weinreich DM, et al. (2007) Empirical fitness landscapes reveal accessible evolutionary paths. *Nature* 445:383-386. https://doi.org/10.1038/nature05451
[5] Lunzer M, Miller SP, Felsheim R, et al. (2005) The Biochemical Architecture of an Ancient Adaptive Landscape. *Science* 310:499-501. https://doi.org/10.1126/science.1115649
[6] de Visser JAGM, Krug J (2014) Empirical fitness landscapes and the predictability of evolution. *Nature Reviews Genetics* 15:480-490. https://doi.org/10.1038/nrg3744
[7] Weinreich DM, Lan Y, Wylie CS, et al. (2013) Should evolutionary geneticists worry about higher-order epistasis? *Current Opinion in Genetics & Development* 23:700-707. https://doi.org/10.1016/j.gde.2013.10.007
[8] Salverda MLM, Dellus E, Gorter FA, et al. (2011) Initial Mutations Direct Alternative Pathways of Protein Evolution. *PLoS Genetics* 7:e1001321. https://doi.org/10.1371/journal.pgen.1001321
[9] Palmer AC, Toprak E, Baym M, et al. (2015) Delayed commitment to evolutionary fate in antibiotic resistance fitness landscapes. *Nature Communications* 6. https://doi.org/10.1038/ncomms8385
[10] Khan AI, Dinh DM, Schneider D, et al. (2011) Negative Epistasis Between Beneficial Mutations in an Evolving Bacterial Population. *Science* 332:1193-1196. https://doi.org/10.1126/science.1203801
[11] Chou HH, Chiu HC, Delaney NF, et al. (2011) Diminishing Returns Epistasis Among Beneficial Mutations Decelerates Adaptation. *Science* 332:1190-1192. https://doi.org/10.1126/science.1203799
[12] Kryazhimskiy S, Rice DP, Jerison ER, et al. (2014) Global epistasis makes adaptation predictable despite sequence-level stochasticity. *Science* 344:1519-1522. https://doi.org/10.1126/science.1250939
[13] Wünsche A, Dinh DM, Satterwhite RS, et al. (2017) Diminishing-returns epistasis decreases adaptability along an evolutionary trajectory. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-016-0061
[14] Otwinowski J, McCandlish DM, Plotkin JB (2018) Inferring the shape of global epistasis. *Proceedings of the National Academy of Sciences* 115. https://doi.org/10.1073/pnas.1804015115
[15] Hietpas RT, Jensen JD, Bolon DNA (2011) Experimental illumination of a fitness landscape. *Proceedings of the National Academy of Sciences* 108:7896-7901. https://doi.org/10.1073/pnas.1016024108
[16] Starr TN, Thornton JW (2016) Epistasis in protein evolution. *Protein Science* 25:1204-1218. https://doi.org/10.1002/pro.2897
[17] Fragata I, Blanckaert A, Dias Louro MA, et al. (2019) Evolution in the light of fitness landscape theory. *Trends in Ecology & Evolution* 34:69-82. https://doi.org/10.1016/j.tree.2018.10.009
[18] Wu NC, Dai L, Olson CA, et al. (2016) Adaptation in protein fitness landscapes is facilitated by indirect paths. *eLife* 5. https://doi.org/10.7554/elife.16965
[19] Flynn KM, Cooper TF, Moore FBG, et al. (2013) The Environment Affects Epistatic Interactions to Alter the Topology of an Empirical Fitness Landscape. *PLoS Genetics* 9:e1003426. https://doi.org/10.1371/journal.pgen.1003426
[20] Lässig M, Mustonen V, Walczak AM (2017) Predicting evolution. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-017-0077
[21] Bailey SF, Rodrigue N, Kassen R (2015) The Effect of Selection Environment on the Probability of Parallel Evolution. *Molecular Biology and Evolution* 32:1436-1448. https://doi.org/10.1093/molbev/msv033
[22] Conte GL, Arnegard ME, Peichel CL, et al. (2012) The probability of genetic parallelism and convergence in natural populations. *Proceedings of the Royal Society B: Biological Sciences* 279:5039-5047. https://doi.org/10.1098/rspb.2012.2146
[23] Martin A, Orgogozo V (2013) The loci of repeated evolution: a catalog of genetic hotspots of phenotypic variation. *Evolution* :n/a-n/a. https://doi.org/10.1111/evo.12081
[24] Stern DL (2013) The genetic causes of convergent evolution. *Nature Reviews Genetics* 14:751-764. https://doi.org/10.1038/nrg3483
[25] Orgogozo V (2015) Replaying the tape of life in the twenty-first century. *Interface Focus* 5. https://doi.org/10.1098/rsfs.2015.0057
[26] Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
[27] Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
[28] Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
[29] Lang GI, Rice DP, Hickman MJ, et al. (2013) Pervasive genetic hitchhiking and clonal interference in forty evolving yeast populations. *Nature* 500:571-574. https://doi.org/10.1038/nature12344
[30] Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10. https://doi.org/10.7554/elife.63910
[31] Lenski RE (2017) Convergence and Divergence in a Long-Term Experiment with Bacteria. *The American Naturalist* 190:S57-S68. https://doi.org/10.1086/691209
[32] Blount ZD, Borland CZ, Lenski RE (2008) Historical contingency and the evolution of a key innovation in an experimental population of Escherichia coli. *Proceedings of the National Academy of Sciences* 105:7899-7906. https://doi.org/10.1073/pnas.0803151105
[33] Blount ZD, Barrick JE, Davidson CJ, et al. (2012) Genomic analysis of a key innovation in an experimental Escherichia coli population. *Nature* 489:513-518. https://doi.org/10.1038/nature11514
[34] Leon D, D'Alton S, Quandt EM, et al. (2018) Innovation in an E. coli evolution experiment is contingent on maintaining adaptive potential until competition subsides. *PLOS Genetics* 14:e1007348. https://doi.org/10.1371/journal.pgen.1007348
[35] Quandt EM, Gollihar J, Blount ZD, et al. (2015) Fine-tuning citrate synthase flux potentiates and refines metabolic innovation in the Lenski evolution experiment. *eLife* 4. https://doi.org/10.7554/elife.09696
[36] Blount ZD, Lenski RE, Losos JB (2018) Contingency and determinism in evolution: Replaying life’s tape. *Science* 362. https://doi.org/10.1126/science.aam5979
[37] Tishkoff SA, Reed FA, Ranciaro A, et al. (2007) Convergent adaptation of human lactase persistence in Africa and Europe. *Nature Genetics* 39:31-40. https://doi.org/10.1038/ng1946
[38] Enattah NS, Sahi T, Savilahti E, et al. (2002) Identification of a variant associated with adult-type hypolactasia. *Nature Genetics* 30:233-237. https://doi.org/10.1038/ng826
[39] Ranciaro A, Campbell MC, Hirbo JB, et al. (2014) Genetic Origins of Lactase Persistence and the Spread of Pastoralism in Africa. *The American Journal of Human Genetics* 94:496-510. https://doi.org/10.1016/j.ajhg.2014.02.009
[40] Ségurel L, Bon C (2017) On the Evolution of Lactase Persistence in Humans. *Annual Review of Genomics and Human Genetics* 18:297-319. https://doi.org/10.1146/annurev-genom-091416-035340
[41] Evershed RP, Davey Smith G, Roffet-Salque M, et al. (2022) Dairying, diseases and the evolution of lactase persistence in Europe. *Nature* 608:336-345. https://doi.org/10.1038/s41586-022-05010-7
[42] Doebley JF, Gaut BS, Smith BD (2006) The Molecular Genetics of Crop Domestication. *Cell* 127:1309-1321. https://doi.org/10.1016/j.cell.2006.12.006
[43] Meyer RS, Purugganan MD (2013) Evolution of crop species: genetics of domestication and diversification. *Nature Reviews Genetics* 14:840-852. https://doi.org/10.1038/nrg3605
[44] Lenser T, Theißen G (2013) Molecular mechanisms involved in convergent crop domestication. *Trends in Plant Science* 18:704-714. https://doi.org/10.1016/j.tplants.2013.08.007
[45] Lin Z, Li X, Shannon LM, et al. (2012) Parallel domestication of the Shattering1 genes in cereals. *Nature Genetics* 44:720-724. https://doi.org/10.1038/ng.2281
[46] Konishi S, Izawa T, Lin SY, et al. (2006) An SNP Caused Loss of Seed Shattering During Rice Domestication. *Science* 312:1392-1396. https://doi.org/10.1126/science.1126410
[47] Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
[48] Sarkisyan KS, Bolotin DA, Meer MV, et al. (2016) Local fitness landscape of the green fluorescent protein. *Nature* 533:397-401. https://doi.org/10.1038/nature17995
[49] Olson CA, Wu NC, Sun R (2014) A Comprehensive Biophysical Description of Pairwise Epistasis throughout an Entire Protein Domain. *Current Biology* 24:2643-2651. https://doi.org/10.1016/j.cub.2014.09.072
[50] Domingo J, Diss G, Lehner B (2018) Pairwise and higher-order genetic interactions during the evolution of a tRNA. *Nature* 558:117-121. https://doi.org/10.1038/s41586-018-0170-7
[51] Poelwijk FJ, Socolich M, Ranganathan R (2019) Learning the pattern of epistasis linking genotype and phenotype in a protein. *Nature Communications* 10. https://doi.org/10.1038/s41467-019-12130-8
[52] Faure AJ, Domingo J, Schmiedel JM, et al. (2022) Mapping the energetic and allosteric landscapes of protein binding domains. *Nature* 604:175-183. https://doi.org/10.1038/s41586-022-04586-4
[53] Esposito D, Weile J, Shendure J, et al. (2019) MaveDB: an open-source platform to distribute and interpret data from multiplexed assays of variant effect. *Genome Biology* 20. https://doi.org/10.1186/s13059-019-1845-6
[54] Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
[55] Orr HA (2003) The Distribution of Fitness Effects Among Beneficial Mutations. *Genetics* 163:1519-1526. https://doi.org/10.1093/genetics/163.4.1519
[56] Kassen R, Bataillon T (2006) Distribution of fitness effects among beneficial mutations before selection in experimental populations of bacteria. *Nature Genetics* 38:484-488. https://doi.org/10.1038/ng1751
[57] Good BH, Rouzine IM, Balick DJ, et al. (2012) Distribution of fixed beneficial mutations and the rate of adaptation in asexual populations. *Proceedings of the National Academy of Sciences* 109:4950-4955. https://doi.org/10.1073/pnas.1119910109
[58] de Boer CG, Vaishnav ED, Sadeh R, et al. (2020) Deciphering eukaryotic gene-regulatory logic with 100 million random promoters. *Nature Biotechnology* 38:56-65. https://doi.org/10.1038/s41587-019-0315-8
[59] Vaishnav ED, de Boer CG, Molinet J, et al. (2022) The evolution, evolvability and engineering of gene regulatory DNA. *Nature* 603:455-463. https://doi.org/10.1038/s41586-022-04506-6
[60] Lagator M, Sarikas S, Acar H, et al. (2017) Regulatory network structure determines patterns of intermolecular epistasis. *eLife* 6. https://doi.org/10.7554/elife.28921
[61] Aguilar-Rodríguez J, Payne JL, Wagner A (2017) A thousand empirical adaptive landscapes and their navigability. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-016-0045
[62] Colosimo PF, Hosemann KE, Balabhadra S, et al. (2005) Widespread Parallel Evolution in Sticklebacks by Repeated Fixation of Ectodysplasin Alleles. *Science* 307:1928-1933. https://doi.org/10.1126/science.1107239
[63] Chan YF, Marks ME, Jones FC, et al. (2010) Adaptive Evolution of Pelvic Reduction in Sticklebacks by Recurrent Deletion of a Pitx1 Enhancer. *Science* 327:302-305. https://doi.org/10.1126/science.1182213
[64] Reid NM, Proestou DA, Clark BW, et al. (2016) The genomic landscape of rapid repeated evolutionary adaptation to toxic pollution in wild fish. *Science* 354:1305-1308. https://doi.org/10.1126/science.aah4993
[65] Yeaman S, Hodgins KA, Lotterhos KE, et al. (2016) Convergent local adaptation to climate in distantly related conifers. *Science* 353:1431-1433. https://doi.org/10.1126/science.aaf7812
[66] Stuart YE, Veen T, Weber JN, et al. (2017) Contrasting effects of environment and genetics generate a continuum of parallel evolution. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-017-0158
[67] Nosil P, Villoutreix R, de Carvalho CF, et al. (2018) Natural selection and the predictability of evolution in Timema stick insects. *Science* 359:765-770. https://doi.org/10.1126/science.aap9125
[68] Bolnick DI, Barrett RDH, Oke KB, et al. (2018) (Non)Parallel Evolution. *Annual Review of Ecology, Evolution, and Systematics* 49:303-330. https://doi.org/10.1146/annurev-ecolsys-110617-062240
[69] Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128
[70] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z
[71] Mackay TFC (2014) Epistasis and quantitative traits: using model organisms to study gene–gene interactions. *Nature Reviews Genetics* 15:22-33. https://doi.org/10.1038/nrg3627
[72] Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008
[73] Huang W, Richards S, Carbone MA, et al. (2012) Epistasis dominates the genetic architecture of Drosophila quantitative traits. *Proceedings of the National Academy of Sciences* 109:15553-15559. https://doi.org/10.1073/pnas.1213423109
[74] Forsberg SKG, Bloom JS, Sadhu MJ, et al. (2017) Accounting for genetic interactions improves modeling of individual quantitative trait phenotypes in yeast. *Nature Genetics* 49:497-503. https://doi.org/10.1038/ng.3800
