# 第 4 章 近中性理论

**地位：部分验证。** 核心预测已在多类群比较中获得支持。哺乳类、动物与植物之间，以及自交与异交近缘种之间的数据均显示，针对轻微有害突变的选择效率随有效群体大小（Ne）提高。尚未解决的问题集中在三个方面：支撑全部定量预测的适合度效应分布（DFE）呈何种形状，长时间尺度下及近期群体大小变动后的 Ne 应如何界定，以及如何把近中性效应与连锁选择、GC 偏倚基因转换和适应性替代剥离。

本仓库相关条目：[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)、[ohta-1972-population-size-rate](../../theories/ohta-1972-population-size-rate/THEORY.md)、[drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md)、[mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md)。

## 4.1 内容与历史

### 4.1.1 理论的陈述

太田朋子在 1972 年提出，分子进化中包含大量近中性突变的替代，其选择系数随时间与空间波动 [1]。1973 年，她又指出轻微有害替代在小群体中应固定得更快 [2]。1973 年的短文将中性突变–随机漂变假说推广到极轻微有害突变：这类突变受负选择的概率高于受正选择的概率；一旦这类替代占相当比重，进化速率便会在小群体或物种形成期加快 [2]。1974 年，太田论证分子进化应更强调蛋白质的结构与功能约束，以及极轻微有害突变和选择中性突变的随机固定 [106]。关键量是 Ne·s 的乘积。当 |Ne·s| 约为 1 或更小时，突变表现为有效中性；同一突变在大群体中会被清除，在小群体中却可能经漂变固定。此前，Kimura 在 1968 年提出分子进化速率很高、许多突变必然中性 [111]，1971 年又与太田共同提出蛋白质多态是分子进化的一个阶段 [110]，这两项工作奠定了界定近中性类别的严格中性背景。太田在 1992 年的综述中将固定概率视为 Ns 的连续函数，把近中性突变定位在 Ns = 0 附近、受选择与漂变共同左右的边界类别 [3]。

这一规律可写为定量形式 [70]。依据 Kimura 的扩散公式，在二倍体群体的基因选择下，新突变的固定概率为

u(s) = (1 − e^(−2s)) / (1 − e^(−4 Ne s))，

新突变进入群体时的初始频率为 p = 1/(2 Ne)，当 s 趋于 0 时，u 趋于 1/(2 Ne)。相对中性的替代速率为 2 Ne u。当 |4 Ne s| 远小于 1 时，相对速率接近 1；当 4 Ne s 为很大的负数时，速率远低于 1；当 4 Ne s 为很大的正数且 s 很小时，速率接近 4 Ne s（图 4.3）[70]。图 4.5a 在有害一侧绘制了相同的相对固定 2 Ne u，Ne 取 10,000、100,000 和 1,000,000。在 |s| = 1e-6 时，脚本输出的相对速率分别为 9.801343e-01、8.132987e-01 和 7.462952e-02；在窗口边界 |s| = 1/(4 Ne) 处，对应速率为 0.581991、0.581978 和 0.581977。本章将近中性窗口定义为 |4 Ne s| < 1，即 |s| < 1/(4 Ne)。既有文献也常使用 |Ne s| < 1 或 |2 Ne s| < 1，给出数值界限时必须一并注明标度。在这一框架下，许多基因组特征被认为源于突变、遗传漂变与处于效能极限的选择这三种弱力量：它们单代效应甚微，在长时间尺度上却极为显著，且对群体大小高度敏感 [6]。近中性范围既取决于受连锁受选择位点影响的 Ne，也受热休克蛋白 90 等分子伴侣调控 [4]。

### 4.1.2 历史与关键论文

1992 年，太田系统综述了近中性理论 [3]。随后，基因调控也被纳入框架 [4]。2002 年的综述指出，近中性范围取决于 Ne，漂变对调控进化同样可能重要；漂变与选择的交互贯穿同义替代、非同义替代以及调控元件序列周转等多个层次，其中同义变化上的弱选择相对稳定，非同义变化上的弱选择后果受环境因素制约，而调控元件分化上的选择对环境的依赖甚于氨基酸变化 [4]。太田与 Gillespie 将该理论置于中性理论的发展脉络中审视 [5]，Akashi 等则在 2012 年系统梳理了其理论结构与实证基础 [6]。Kimura 1987 年讨论分子钟时指出，以年计时的分子钟要求各生物的中性突变年速率一致，世代跨度差异正是偏离这一等式的原因之一 [109]。更早的 1979 年，Kimura 提出了选择系数服从伽马分布的模型，将选择系数介于 0 和 1/(2Ne) 之间的等位基因突变速率定义为有效中性突变速率；在此模型下，平均杂合度随 Ne 升高的速度远慢于恒定中性比例时的预期 [32]。在示例参数 beta = 0.5、平均 s' = 0.001 下，1979 年该文摘要指出每代进化速率大致等于有效中性突变速率 [32]。1999 年，Gillespie 模拟了八种模型，并按群体大小增大时替代速率的走向划分为 Ohta（下降）、Kimura（接近突变速率）和 Darwin（无界上升）三个区域 [33]。

定量模型分成两族。在移位模型中，每个新突变相对于当前等位基因均有害，每次固定后平均适合度重置。在固定模型（又称 house-of-cards 模型）中，突变效应分布固定不变，已攀升至高适合度的群体产生的新突变大多有害，但仍会出现少量有利突变 [5, 71]。太田和 Tachida 模拟了选择系数在局部亚群间波动的近中性突变，结果显示大群体中选择更有效，而群体分化为亚群时，杂合度随群体大小上升得更陡 [71]。Tachida 随后证明，当 4Nσ 约为 1 时（σ 为突变效应的标准差），有利突变和近中性突变均可固定，且替代速率随 4Nσ 升高而下降 [72]。太田又把同一框架推广至存在局部灭绝与再定居的分化群体：局部灭绝和低迁移会削弱选择效率，使其不及同等总规模的随机交配群体 [73]。Araki 和 Tachida 后来发现，只要群体收缩阶段持续足够长，周期性瓶颈便会抬高替代速率的方差，因为只有部分群体适合度下降，群体恢复后才出现有利替代 [74]。Charlesworth 和 Eyre-Walker 论证，若存在一类轻微有害突变，便应伴生一类轻微有利的回复突变；群体扩张随后可引发替代速率短暂上升，岛屿与大陆的比较结果与此一致 [75]。

太田 1992 年的综述指出，无论是假定指数分布、伽马分布还是若干离散选择系数类别，模型均预测替代速率与物种群体大小呈负相关 [3]。但相关强弱取决于具体模型 [3]。该综述还论证，世代时间效应对 DNA 分歧的影响强于对氨基酸替代的影响，因为氨基酸变化更易受负选择约束 [3]。Eyre-Walker 和 Keightley 于 2007 年综述了新突变的适合度效应分布：有利突变稀少，受强选择的有利突变服从指数分布，有害突变的 DFE 则复杂且呈多峰 [40]。Welch、Eyre-Walker 和 Waxman 随后改写了连续突变效应分布下的近中性积分；在有害伽马 DFE 下，分歧近似按 Ne^(−b) 标度，多态近似按 Ne^(1−b) 标度，中性指数大体独立于 Ne（b 为伽马形状参数），但这些标度关系对 DFE 设定误差并不稳健 [92]。

Lynch 和 Conery 将这一逻辑从单个突变延伸至基因组结构：当生物体变大、长期 Ne 下降时，重复基因、内含子和可移动元件可能被动扩散，而原核生物庞大的长期有效群体大小则对复杂基因组的演化构成了实质壁垒 [7]。漂变壁垒将在第 18 章讨论 [8]。

## 4.2 预测

### 4.2.1 速率依赖 Ne

小 Ne 物种预期固定更多轻微有害的非同义变化。小 Ne 谱系的 dN/dS 因此更高。若同义替代呈中性，dN/dS 便是新非同义突变 DFE 上 2 Ne u(s) 的平均值。在均值 |s| 固定的有害伽马 DFE 下，该均值随 Ne 升高而下降，概率密度更偏向中性的 DFE（即较小的伽马形状参数）下降更慢（图 4.4 和图 4.5c）。图 4.4 设定平均 |s| = 1e-4、形状 0.2 和 0.4：当 Ne = 10,000 时，脚本输出的平均 k/mu 分别为 0.6017（形状 0.2）和 0.4664（形状 0.4）；当 Ne = 1e6 时，二者降至 0.2385 和 0.07826。图 4.5 采用相同的平均 |s| = 1e-4，形状取 0.15、0.25 和 0.40。当 Ne = 100,000 时，脚本输出的 DFE 平均 omega 依次为 0.46349604、0.32167641 和 0.19565300；在 Ne = 1e4 至 1e6 区间内，omega 对 Ne 的对数–对数斜率为 −0.152720、−0.246578 和 −0.390031，接近但并不等于 −beta（−0.150000、−0.250000 和 −0.400000）。Welch、Eyre-Walker 和 Waxman 导出的近似指出，在有害伽马 DFE 下，分歧近似按 Ne^(−b) 标度 [92]。图 4.5 的斜率虽接近 −beta 却与之存在偏差，且这类标度对 DFE 设定误差并不稳健 [92]。

速率比较容易混淆世代时间与 Ne。在将其作为近中性检验前，必须先区分两者。Lanfear、Kokko 和 Eyre-Walker 指出，不同机制既可能令 Ne 与速率呈正相关，也可能促成负相关，且可同时起作用，具体方向取决于考察的是中性、适应性还是有害演化 [35]。该研究还指出，Ne 较大的哺乳动物往往世代时间较短、年突变速率较高，因而在中性突变上表现出正的 Ne–速率关系 [35]。Nikolaev 等基于 ENCODE 序列数据发现，哺乳动物中性进化速率可由世代时间假说解释：灵长类（尤其是人类）世代时间更长、中性速率更慢，而非同义替代速率则取决于物种群体大小 [93]。dS 跟踪世代时间，dN/dS 跟踪 Ne [35, 93]。太田此前在 17 个哺乳动物基因中已发现，世代时间效应对同义替代的影响大于非同义替代，且灵长类谱系中被接受的氨基酸替代比例约为啮齿类的两倍 [108]。对 49 个单拷贝哺乳动物基因的分析再次印证，同义替代的世代时间效应强于非同义替代 [107]。模拟还显示，连锁受选择位点可在群体大小增大时抬高有害替代速率 [33]。若存在轻微有利的回复突变，Ne 的骤升也能在短期内提高替代速率，因此单次速率比较未必随 Ne 单调变化 [75]。

![图 4.7](../figures/ch04/fig04_7_nearly_neutral_selection_vs_drift_by_ne.png)

**图 4.7. 近中性理论：有效群体大小（Ne）如何决定轻微有害突变的命运。** (a) 对于选择效应固定为 s = −10⁻⁵ 的突变，以对数轴表示缩放选择强度 |Nes|。边界 |Nes| = 1 把有效中性带（|Nes| < 1，漂变主导，轻微有害等位基因表现得近乎中性）与选择主导区（|Nes| ≫ 1，纯化选择有效清除有害等位基因）分开。同一个突变在小 Ne 物种中（Ne = 10⁴，|Nes| = 0.1）落在漂变主导带内，在大 Ne 物种中（Ne = 10⁷，|Nes| = 100）则落在选择主导区。图中界线画在 |Nes| = 1；不同文献对边界取 |Ne s|、|2 Ne s| 还是 |4 Ne s| 并不一致。(b) 等位基因频率轨迹。在小 Ne 谱系中，漂变可以把轻微有害突变带到固定，从而抬高 dN/dS（b1）。在大 Ne 谱系中，纯化选择清除这些突变，使 dN/dS 较低（b2） [1, 2, 35]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [1, 2, 35]。

### 4.2.2 多态依赖 Ne

πN/πS 随 Ne 升高而下降。这一趋势在以 πS 代理 Ne 时同样成立。在 Kimura 1979 年的伽马分布模型中，平均杂合度随 Ne 升高的速度也远慢于恒定中性比例下的情形 [32]。πN/πS 之所以有效，在于它跟踪有效中性非同义突变的份额；只要 DFE 形状保持相近，这一份额便随 Ne 增大而收缩 [12, 85]。对于有害伽马 DFE，Welch、Eyre-Walker 和 Waxman 的近似推导表明，多态按 Ne^(1−b) 标度，中性指数大体独立于 Ne [92]。若中性多态本身随 Ne 标度，该近似便意味着 πN/πS 近似按 Ne^(−b) 标度。图 4.5d 展示了同样三个 DFE 的平衡 πN/πS。当 Ne = 100,000 时，脚本输出的比值分别为 0.56398400、0.44427239 和 0.33029040，对应的近中性份额（|4 Ne s| < 1）为 0.45649221、0.30927901 和 0.17810787。窗口内份额随 Ne 升高而递减，且 beta 越小下降越慢：当 Ne = 1e6 时，脚本输出的份额降至 0.31953734、0.17377470 和 0.07108085。在 Ne = 1e4 到 1e6 之间，πN/πS 对 Ne 的对数–对数斜率分别为 −0.144314、−0.227048 和 −0.343410。Chen、Glémin 和 Lascoux 在动物和植物中均观测到 log(πN/πS) 随 log(πS) 线性下降，正是这一预测在多态层面的体现 [12]。Galtier 对 44 对动物物种的调查也发现，α 随同义多样性升高，主要源于非适应性替代速率下降 [11]。

### 4.2.3 交配系统有影响

自交会降低 Ne。自交种对轻微有害突变的选择效率因此预期弱于异交近缘种 [9]。平衡状态下，模型预测该差异在种间分歧（Dn/Ds）中强于在多态（πN/πS）中，但自交也会将隐性等位基因暴露于选择之下 [9]。Glémin、Bazin 和 Charlesworth 发现，在多种生活史性状中，交配系统对开花植物序列多态模式的影响最为显著，并指出低 Ne 降低了选择效率，自交种清除有害突变的能力预期更弱 [122]。在 Ne 很大的异交种 Capsella grandiflora 中，Slotte 等估计约 40% 的氨基酸替代由正选择固定，近中性氨基酸突变份额较低，与自交近缘种 Arabidopsis thaliana 形成鲜明对照 [82]。但 Wright、Lauga 和 Charlesworth 比较自交种 Arabidopsis thaliana 与异交近缘种 A. lyrata 时，既未检出蛋白质进化速率的显著差异，也未发现密码子偏倚的一致总体差异，仅在低偏倚基因中观测到 A. lyrata 的主要密码子使用显著更高 [121]。交配系统差异未必会在每一项替代汇总统计量上都表现为可检出的信号。

### 4.2.4 瓶颈改变负荷

经历瓶颈的群体（包括驯化作物）可能携带更多处于分离或固定状态的轻微有害变异（第 10 章）。在犬类中，驯化瓶颈和针对品种性状的强人工选择就增加了有害变异 [66]。瓶颈还会改变近中性模型的替代速率。Araki 和 Tachida 发现，当 Ne 缩小的阶段超过约 0.1/u 代时（u 为突变速率），进化速率的方差就会升高 [74]。关于自然选择极限的经典预测假定群体处于群体历史平衡，但在群体大小近期发生改变的群体中，这一假定很可能被违背 [101]。图 4.6 追踪了这样一段非平衡历史，并与群体历史混杂一起在第 4.4.2 节展开讨论。

### 4.2.5 适应性比例随之变化

适应性替代比例 α 预期随 Ne 升高。这在很大程度上源于非适应性替代减少。McDonald 和 Kreitman 提出，中性条件下固定差异的替换/同义比应与多态的同一比值相等，但 Drosophila melanogaster 物种亚群三个物种的 Adh 数据偏离了这一预期，固定替换差异多于预期 [103]。Sawyer 和 Hartl 将多态和分歧建模为泊松随机场，允许新等位基因有利、中性或有害，并将该模型应用于 Drosophila simulans 和 D. yakuba 的 Adh 位点 [114]。Smith 和 Eyre-Walker 估计，D. simulans 与 D. yakuba 之间 45% 的氨基酸替代由自然选择固定 [104]。在 13 对真核生物物种中，相对适应性替代速率 ωa 与 Ne 呈正相关，近中性非适应性替代则随之下降 [36]。Galtier 对 44 对动物物种的调查表明，α 随同义多样性升高主要源于非适应性替代速率下降，适应性速率本身并未随多样性上升（图 4.1）[11]。在一年生向日葵中，Strasburg 等发现适应性分歧速率随 Ne 升高 [81]。相比之下，Gossmann 等分析了九对植物物种中平均长度约 280 个核苷酸的 2,400 多个位点，除向日葵一组比较外很少见到氨基酸适应性替代的证据，认为许多植物物种较小的有效群体大小可能促成了这一格局 [80]。

## 4.3 支持证据

### 4.3.1 哺乳类

Popadin 等以体重作为低 Ne 的代理，分析了 110 个哺乳动物物种的全部 13 个线粒体蛋白编码基因，发现大型哺乳动物（平均 369.5 kg）线粒体基因的非同义/同义替代比比小型哺乳动物（平均 275 g）高出 43% [10]。按不同氨基酸分类标准计算，大型哺乳动物激进氨基酸替代相对于保守氨基酸替代的速率高出 8–40%，相对重建祖先的氨基酸差异也大 6% [10]。Nikolaev 等发现哺乳动物 dS 跟踪世代时间，非同义速率则取决于群体大小 [93]。Figuet 等报告，体重、寿命和性成熟年龄对羊膜动物全基因组多态与分歧具有强效应，符合近中性理论，唯独鸟类 dN/dS 偏离了这一趋势 [117]。线粒体 dN/dS 易受饱和效应干扰。Nabholz、Uwimana 和 Lartillot 发现，线粒体激进/保守氨基酸替换比与生活史性状的相关比 dN/dS 更强、更稳定，原因正是在于线粒体 dN/dS 会受到同义替代速率饱和的混杂 [118]。

### 4.3.2 动物

在 44 对动物物种中，非适应性氨基酸替代速率随物种多样性升高而下降，适应性替代速率则保持不变，物种间 α 的差异主要由轻微有害突变的固定驱动（图 4.1）[11]。在 76 种非模式动物中，与亲代投资相关的生活史性状能有效预测多样性，地理分布范围或入侵状态则无此预测力 [38]。内共生生物的宿主传递会降低 Ne。Woolfit 和 Bromham 在 13 组系统发育独立比较中发现，内共生细菌和真菌的 16S 替代速率高于自由生活近缘种，与这一预期一致 [119]。在涵盖脊椎动物、无脊椎动物和植物的 70 组系统发育独立岛屿–大陆比较中，岛屿谱系的非同义/同义替代比显著高于大陆谱系，总体替代速率则无显著差异 [120]。

### 4.3.3 植物与动物合并分析

在 34 种动物和 28 种植物中，log(πN/πS) 随 log(πS) 线性下降，与理论预测相符。但植物的斜率更平缓。研究将其归因于长寿命植物较高的突变速率 [12]。该研究测得的 π0/π4 对 π4 斜率在动物中为 −0.38、植物中为 −0.1 [12]。按突变速率重新标度后，若仅考察异交种，动植物共享同一条 π0/π4 对 Ne 的回归线，两者差异在异交种中大体消失 [12]。同一研究拟合伽马 DFE 后发现，动物的形状参数中位数高于植物（0.13 对 0.082），这意味着植物氨基酸突变中有更大份额落在拟合分布的近中性一端 [12]。此后一篇植物 DFE 综述报告，多年生植物的 π0/π4 中位数高于一年生植物，两者有害 DFE 的形状相近，但多年生植物的形状范围更宽 [85]。

### 4.3.4 自交种

自交种 Arabidopsis thaliana 和 Capsella rubella 对同义密码子的选择弱于其异交近缘种 [13]。但分歧速率未必同步变化。Wright、Lauga 和 Charlesworth 未在 A. thaliana 与 A. lyrata 之间发现蛋白质进化速率的显著差异，说明即便繁育系统分明，自交–异交对照也可能不会体现在分歧汇总统计量中 [121]。在 Eichhornia paniculata 中，向自交的转变扩大了有效中性位点（Nes < 1）的比例，也更强地清除了隐性有害突变 [14]。C. rubella 基因组则呈现了不到 200,000 年前转为自交后留下的基因组后果 [15]。Foxe 等发现，C. rubella 的同义多样性较其异交祖先 C. grandiflora 大幅下降，且多数 C. rubella 单倍型属于 grandiflora 变异的子集，符合自交种近期奠基的情形 [83]。在 13 种 Silene 中，Muyle 等发现雌雄异株物种的多样性更高，针对有害与有利突变的选择也比雌雄同株或雌花两性花同株近缘种更有效 [88]。Glémin、Bazin 和 Charlesworth 同样指出，在所考察的植物生活史性状中，交配系统对序列多态的影响最大 [122]。

### 4.3.5 果蝇与拟南芥

Wright 和 Andolfatto 将 Arabidopsis 较弱的约束和较少的经典正选择信号归因于其较小的 Ne 和较强的群体结构 [16]。此前，Wright、Lauga 和 Charlesworth 比较自交与异交拟南芥同属种时，同样未发现蛋白质进化速率的显著差异 [121]。单凭单一速率指标判断选择效率存在局限。

## 4.4 反面证据与难点

### 4.4.1 DFE 并非单一形状

Galtier 发现伽马分布 DFE 在动物类群间拟合欠佳，原因在于形状参数跨类群差异极大；加入一类致死突变后拟合问题得以解决，推断出的漂变强度在物种间至少相差 500 倍 [17]。Huber 等发现物种间 DFE 的差异最契合 Fisher 几何模型，人类强有害突变的比例高于 Drosophila [18]。更早的 Boyko 等利用 35 名人类的 47,576 个编码区 SNP 推断出一个尖峰分布，预测 27–29% 的突变为中性或近中性（|s| < 0.01%），30–42% 为中度有害（0.01% < |s| < 1%）[39]。Eyre-Walker、Woolfit 和 Phelps 对人类氨基酸突变拟合了形状为 0.23 的伽马分布，并估计在 Ne = 10,000 时有 19% 为有效中性（Ne s < 1）[76]。Keightley 和 Eyre-Walker 联合推断群体历史与伽马 DFE，测得人类群体形状接近 0.2，Drosophila 接近 0.35，且 Drosophila 中近中性突变更少 [77]。群体历史变化会改写中性与受选择位点的等位基因频率谱，若不加考虑就会偏倚 DFE 估计 [77]。近中性带内的突变份额直接取决于这一形状（图 4.2、图 4.4 和图 4.5）。未经检验，同一伽马形状不能跨类群套用。

Piganeau 和 Eyre-Walker 利用线粒体数据估计新氨基酸突变的 DFE，发现多数数据集中的分布近似指数分布 [112]。Loewe 和 Charlesworth 比较了两个 Drosophila 物种氨基酸突变杂合适合度效应的分布函数，排除了预测有效致死突变过少的正态与伽马分布，在其分析中只有对数正态分布能兼顾多样性数据与致死频率 [113]。Nielsen 和 Yang 基于系统发育数据估计选择系数分布，发现尽管正态和伽马分布比指数分布拟合更好，但灵长类线粒体基因组辨别分布确切形状的统计功效很低 [115]。复杂 DFE 的准确估计本就困难。Keightley 和 Eyre-Walker 指出，精确估计 DFE 的均值和方差需要大量等位基因 [116]。Eyre-Walker 和 Keightley 2007 年的综述早已将有害 DFE 界定为复杂、多峰，且在不同物种和基因组区域间存在变化 [40]。

### 4.4.2 负荷与近期群体历史

Lohmueller 等报道欧洲人群中有害变异的比例高于非洲人群 [19]，但 Simons 等论证有害负荷对近期群体历史不敏感 [20]，Do 等也未发现欧洲人群清除有害突变的效率更低 [21]。近期瓶颈会率先改变频率谱。每个基因组的负荷变化则相对滞后。2015 年的一篇综述强调，人类突变负荷估计高度依赖显性度和选择系数分布，而这些参数当时仍缺乏充分刻画 [67]。Williamson 等表明，选择与群体增长会在频率谱上留下相似痕迹，因而必须先以中性类别估计群体历史，再推断其他类别上的选择 [79]。Brandvain 和 Wright 也论证，由于用于评估选择极限的群体往往近期改变过群体大小或有效重组率，检验选择效率差异必须采用纳入非平衡动态的模型推断 [101]。

图 4.6 是这一滞后效应的计算示意，未拟合真实群体历史。模拟历史设定为：祖先 Ne = 1,000；瓶颈期 Ne = 200，持续 1,000 代；随后扩张至 Ne = 2,000 并跟踪 4,000 代；平均 |s| = 1e-3，形状 0.25。在这一计算中，πN/πS 在瓶颈期间从 0.71630262 升至 0.83238888，于扩张后第 95 代达到峰值 0.83689503，至第 4,000 代回落到 0.67719923。同一脚本输出的平衡比值分别为 Ne = 200 时 0.89129919、Ne = 1000 时 0.71742684、Ne = 2000 时 0.63039106。瓶颈结束时的比值 0.83238888 仍低于瓶颈平衡值 0.89129919；在 Ne = 2,000 下历经 4,000 代后，0.67719923 仍高于扩张平衡值 0.63039106。多态比值明显滞后于当前 Ne。Ne 缩小时它缓慢上升，扩张后短暂继续攀升，随后向新平衡下降却尚未抵达。在这一滞后阶段抽取的样本，所得 πN/πS 既不对应祖先平衡，也不代表当前平衡。

### 4.4.3 其他力量可以模仿它

Akashi 等指出，适应性演化、连锁选择、DFE 变化与弱选择都能解释相同格局，且模型对参数敏感 [6]。Ellegren 和 Galtier 综述了物种间及基因组内部多样性差异的成因 [22]。连锁选择的影响在多类群中均很突出。在 Drosophila melanogaster 中，背景选择解释了 100-kb 尺度上高达 70% 的常染色体多样性变异 [51]，Hill–Robertson 干涉则使适应性演化降低了约 27% [49]。在 40 种专性有性生殖真核生物中，选择在普查群体更大的物种中清除了更多连锁中性多样性 [52]。为此，学界提出以群体历史与纯化选择的联合推断作为演化上恰当的零模型 [48]，而 2022 年的一篇综述则强调群体大小变化在 Lewontin 悖论中可能起重要作用 [54]。Chen、Glémin 和 Lascoux 发现，有效中性突变份额跟踪局部 Ne 的近中性预测在小 Ne 物种中吻合较好，在大 Ne 物种中则需加入连锁正选择才能改善拟合 [87]。Castellano、James 和 Eyre-Walker 在 Drosophila melanogaster 中发现，非同义/同义多态比与同义多态呈负相关，Ne 减半时有效中性非同义突变比例上升约 45%，斜率陡于独立位点频率谱 DFE 的预期，模拟结果与遗传搭车一致 [125]。

GC 偏倚基因转换（gBGC）是 dN/dS 的第二类混杂因素。Galtier 和 Duret 论证，无论中性序列还是受约束序列，进化速率加快都可能由 gBGC 驱动，未必源于自然选择 [94]。Duret 和 Galtier 综述了基因转换在哺乳动物、人类等许多真核生物中呈 GC 偏倚的证据：GC 等位基因在高重组区获得群体优势，gBGC 还会促进有害 AT 到 GC 突变的分离和固定，进而抬高基因组突变负荷 [95]。Mugal、Weber 和 Ellegren 将这一过程概括为重组景观、群体历史与基因组碱基组成间的纽带，并指出大群体生物的 GC 含量高于小群体生物 [99]。鸟类基因组提供了直观例证。Figuet 等发现鸟类 dN/dS 并不遵循羊膜动物的生活史趋势 [117]；Bolívar 等随后发现，鸟类表面上缺少生活史性状与 dN/dS 间的近中性相关，但在控制 gBGC 后，47 个鸟类基因组中重新浮现出强相关 [96]。在 8,423 个鸟类基因中，Bolívar、Mugal 等观察到 W 到 S 替代速率随重组升高、S 到 W 速率随重组下降，符合 gBGC 的预期而有别于 Hill–Robertson 干涉；由于该效应在 4 倍简并位点强于 0 倍简并位点，ω 随重组略降，容易被误判为 Hill–Robertson 干涉 [97]。Rousselle 等在 Galloanserae 和狭鼻猴类中发现，重组与 gBGC 都会降低 dN/dS：重组通过削弱 Hill–Robertson 效应提高纯化选择效率，gBGC 则会高估 AT 到 GC 突变的适应性速率 [98]。Pouyet 等指出，背景选择与 gBGC 共同影响多达 95% 的人类基因组变异，同义位点与非转录区同样受波及，以此推断群体历史会产生强烈偏倚 [100]。图 4.6c 将转换偏倚处理为数学上类似选择的固定偏倚，在 Kimura 公式中以转换偏倚 b 替换 s，设 Ne = 10,000。当标度偏倚 B = 4 Ne b 取 0.0、0.5、1.0、2.0 和 4.0 时，脚本输出的中性 W 到 S 相对速率 2 Ne u 依次为 1.00000000、1.27073116、1.58193716、2.31291964 和 4.07422201；当有害效应 s = −1/(4 Ne) 时，对应速率为 0.58199126、0.77075668、1.00000000、1.58193716 和 3.15695031。即便 GC 等位基因有害，转换偏倚依然能够提高其固定速率。

第三类混杂来自适应性替代。它直接影响对 α 与 dN/dS 的解读。McDonald 和 Kreitman 在 Adh 位点对照了多态与分歧 [103]，Smith 和 Eyre-Walker 估计 D. simulans 与 D. yakuba 之间存在相当份额的适应性替代 [104]。Eyre-Walker 表明，当部分氨基酸突变轻微有害且 Ne 升高时，McDonald–Kreitman 检验可能给出适应性氨基酸替代的虚假信号；若同义密码子使用不受选择，幅度不大的 Ne 上升即可制造这一假象，剔除低频多态更会加剧偏差 [102]。Eyre-Walker 和 Keightley 指出，轻微有害突变会使 α 估计偏低，而分歧阶段与多态阶段的群体大小差异既可能高估也可能低估 α，偏倚幅度取决于群体大小变动与有害 DFE 形状 [78]。Galtier 发现 α 随 Ne 升高主要源于近中性替代速率下降，适应性替代速率本身并未随群体大小上升 [11]。Kryazhimskiy 和 Plotkin 证明，在单一群体样本内 dN/dS 对选择系数相对不敏感，dN/dS > 1 并非群体内正选择的标志，选择与 dN/dS 的关系也不呈单调 [105]。图 4.6d 将观测 omega 拆分为 omega_nonadaptive + omega_adaptive。对纯化选择较有效的谱系（Ne = 1e7、形状 0.40、平均 |s| = 1e-4），脚本输出的 omega_nonadaptive 为 0.03118919；当 omega_adaptive = 0.20 时，omega_obs 达 0.23118919，反而超过 omega_adaptive = 0、omega_obs = 0.19565300 的较低效谱系（Ne = 1e5）。只要适应性贡献足够大，纯化选择更有效的谱系仍可能呈现更高的观测 dN/dS。线粒体多样性则提供了另一重警示：Bazin、Glémin 和 Galtier 发现，约 3,000 种动物的线粒体 DNA 多样性并不反映物种丰度或生态，核位点才反映这些因素 [123]；Galtier 等后来论证，线粒体 DNA 并不总是克隆遗传，远非中性演化，也不符合分子钟假定 [124]。

## 4.5 地位与理由

### 4.5.1 地位标签及其理由

**部分验证。** “选择效率随 Ne 增大”这一定性预测已获反复确认 [10, 11, 12, 13]。定量理论则尚未如此。究竟有多少突变落入近中性范围取决于假定的 DFE [17, 18]；分歧与多态的伽马标度对 DFE 设定误差并不稳健 [92]；近期瓶颈对突变负荷的理论预期也未在人类数据中得到验证 [20, 21]。图 4.2 展示了 DFE 形状的关键影响：在均值固定的伽马 DFE 下，落入近中性带的突变比例会随形状参数成倍变动。图 4.4 揭示了替代速率对形状参数的同样依赖：当平均 |s| = 10^−4 时，形状 0.4 的 DFE 平均速率较形状 0.2 下降更快。图 4.5 在形状 0.15、0.25 和 0.40 下重复了该计算，表明拟合的 omega 斜率接近但并不等于 −beta。图 4.6 则演示了三类混杂：πN/πS 会滞后于 Ne 的变动，gBGC 能抬高固定速率，适应性贡献甚至可能颠倒观测 omega 的排序。

### 4.5.2 什么结果会改变判断

要将地位从“部分验证”提升为“已验证”，必须在控制 DFE、显性度、群体历史、gBGC 与连锁选择的前提下，证实替代速率、多态比例及突变负荷的定量预测在跨类群中成立 [6, 17, 48, 67, 96, 101]。这要求将遗传漂变与背景选择和 Hill–Robertson 干涉明确区分 [49, 51, 52]，并检验基于大样本位点频率谱的 DFE 估计能否在不依赖任意形状假设的条件下预测种间分歧 [41, 43]。反之，地位也可能下调。与第 4.7.4 节一致，一旦控制突变速率、群体历史和连锁选择后物种间的 πN/πS–Ne 关系消失 [12, 48, 54]，或仅凭非平衡群体历史便足以解释这些格局 [54, 101]，其地位就会下调为“有争议”或“被否定”。

## 4.6 植物、作物与葡萄

### 4.6.1 交配系统

交配系统比较是植物中对应哺乳类体重比较的天然实验 [9, 13, 14]。Glémin、Bazin 和 Charlesworth 发现，在所考察的植物生活史性状中，交配系统对序列多态的影响最大，且自交预期会降低 Ne 和有效重组 [122]。玉米自交暴露并清除隐性变异 [23]。Capsella 提供了紧密的近缘对照，其自交种 C. rubella 近期才从异交种 C. grandiflora 分化而来 [15, 83]。但 Wright、Lauga 和 Charlesworth 未发现自交种 A. thaliana 与异交种 A. lyrata 之间蛋白质进化速率的显著差异，表明交配系统预测仍须落实到具体测量的汇总统计量上检验 [121]。Chen、Bataillon、Glémin 和 Lascoux 在综述植物 DFE 后总结，各类生活史性状中，交配系统与寿命对 πN/πS 及相关汇总统计量的影响最清晰 [85]。

### 4.6.2 驯化

Lu 等提出，驯化瓶颈与选择导致水稻基因组积累有害突变，即“驯化代价” [24]。Moyers 等系统综述了动植物中的相关证据 [25]，Dwivedi 等则探讨了育种中识别与剔除有害变异的策略，并指出部分有害变异在驯化种中可能反而受青睐 [26]。驯化亚洲栽培稻（Oryza sativa）比野生稻 O. rufipogon 多携带约 3–4% 的有害等位基因，且富集于低重组区域，模拟提示向自交的转变可能是主导因素 [69]。动物驯化也呈现相似现象。犬类的驯化瓶颈和品种选择同样增加了有害变异 [66]。

### 4.6.3 克隆作物

在木薯中，驯化瓶颈和克隆繁殖使有害等位基因数增加了 26%，有限重组阻碍了选择清除，育种则将最严重的隐性突变维持在杂合状态加以掩蔽 [27]。单一 Ne 指标难以刻画此类群体。Balloux、Lehmann 和 de Meeûs 表明，克隆繁殖会使杂合度、基因型多样性与溯祖时间朝不同方向变化，源自有性二倍体的单一 Ne 无法准确描述部分克隆群体 [91]。

### 4.6.4 葡萄

栽培葡萄较野生祖先携带更多杂合状态的有害突变，部分源于克隆繁殖对隐性突变的掩蔽效应 [28]。葡萄中的结构变异（尤其是倒位和易位）承受强纯化选择，但在克隆谱系中仍以隐性杂合子形式持续积累 [68]。Xiao 等发现，过去约 2,000 年间欧洲野生葡萄持续向栽培葡萄发生基因流，其中兼具适应性与不利渗入 [29]。在长寿命克隆作物中，Ne、世代时间与驯化以来的有性世代数均不同于一年生作物。检验近中性预测前须先说明这几个量。

## 4.7 用公开数据检验

### 4.7.1 数据

现有公开重测序数据可用于直接检验。交配系统或 Ne 不同的近缘物种对已有现成资源：Koenig 等分析了 50 份 Capsella rubella 和 13 份 C. grandiflora 的全基因组重测序数据，原始读段存放在 ENA，登录号为 PRJEB6689 [84]；野生与栽培葡萄数据来自 Liang 等和 Dong 等的研究 [30, 31]。

### 4.7.2 工具

实证检验通常按 0 倍和 4 倍简并位点分类，按群体计算 πN 和 πS（见[附录 B](appendix-b-methods-distances-gene-flow-frequency-spectrum.zh.md)，B.3.1 节），并利用 polyDFE、fastDFE 或 DFE-alpha 推断 DFE。SIFT 或 GERP 仅作辅助检查。DFE-alpha 基于多态频率联合估计有害 DFE 和一次简单的群体大小变化 [77]。随后的 DoFE 实现先拟合该 DFE 再估计 α，以免轻微有害多态导致 α 向下偏倚 [78]。polyDFE 直接从多态推断有害加有利的 DFE 和 α，并表明忽略有利多态会使这两项估计均产生偏倚 [43]；polyDFEv2.0 引入了似然比检验，用于判断两个频率谱是否共享同一 DFE [90]。fastDFE 可从位点频率谱拟合一个或多个 DFE，并纳入基因组协变量 [89]。Galtier 所用的 Grapes 则联合拟合多态与分歧 [11]。在抽样策略上，Keightley 和 Eyre-Walker 指出，若测序工作量固定，DFE 推断的最优方案是测序较少等位基因（约 10 个），全基因组精度虽随样本量上升，但收益递减 [116]。

### 4.7.3 分析

检验流程包含八个步骤。(1) 计算各群体的 πN/πS 和 πS。(2) 参照 [12]，在物种或群体间绘制 log(πN/πS) 对 log(πS) 的关系图。(3) 分别在包含与不含致死突变类两种设定下拟合 DFE [17]。(4) 比较 |Nes| < 1 的位点比例，注明界限采用 |Ne s|、|2 Ne s| 还是 |4 Ne s|。(5) 当群体历史与纯化选择共同塑造中性变异时，采用群体历史–纯化选择联合推断 [48]。(6) 对克隆作物，比较野生与栽培样本中预测有害变异的衍生等位基因频率谱，并分别报告纯合与杂合计数。(7) 在将速率差异归因于 Ne 之前，先分开同义与非同义速率，因为 dS 跟踪世代时间 [35, 93]。(8) 在高重组区域，核查 gBGC 是否对 dN/dS 有贡献 [96, 98]。

本章配图由五个脚本生成。脚本 [`scripts/ch04_nearly_neutral_figures.py`](../scripts/ch04_nearly_neutral_figures.py) 计算木村固定概率和伽马 DFE 下的近中性比例（图 4.2）。脚本 [`scripts/fig04_3_kimura_substitution_vs_ne.py`](../scripts/fig04_3_kimura_substitution_vs_ne.py) 绘制固定选择系数下的替代速率（图 4.3）。脚本 [`scripts/fig04_4_dfe_weighted_rate_vs_ne.py`](../scripts/fig04_4_dfe_weighted_rate_vs_ne.py) 将这些速率在伽马 DFE 上取平均（图 4.4）。脚本 [`scripts/fig04_5_gamma_dfe_ne_scaling.py`](../scripts/fig04_5_gamma_dfe_ne_scaling.py) 计算平均 |s| = 1e-4、形状 0.15、0.25 和 0.40 的伽马 DFE 下的 omega、πN/πS 及近中性份额（图 4.5）。脚本 [`scripts/fig04_6_demography_gbgc_alpha.py`](../scripts/fig04_6_demography_gbgc_alpha.py) 计算 πN/πS 的群体历史滞后、gBGC 固定类比，以及观测 omega 向非适应性与适应性两部分的拆分（图 4.6）。

### 4.7.4 什么结果会推翻理论

检验需先控制突变速率与群体历史。此后，若物种之间 πN/πS 与 Ne 毫无关系，该理论即被推翻。

## 4.8 近年新发现（2015–2026）

### 4.8.1 由数万个基因组推断的适合度效应分布

2007 年的一篇综述指出，有害突变的 DFE 复杂且呈多峰，在不同物种和基因组区域间存在差异 [40]。大样本频率谱随后修正了早期估计。Kim 等将 Fit∂a∂i 应用于 1,300 名欧洲人（ESP6400）、1,298 名丹麦人（LuCamp）和 432 名欧洲人（1000 Genomes）的位点频率谱，推断强有害非同义突变（|s| > 0.01）为早期估计的 0.38–0.84 倍，弱有害突变（|s| < 0.001）则为 1.24–1.43 倍；在其中两个数据集中，中性点质量加伽马分布的拟合优于单一伽马分布，提示近中性力量在人类中作用更大 [41]。Keightley 和 Eyre-Walker 此前已表明，从核苷酸频率准确估计 DFE 的均值和方差需要大样本，且除非测序数百个等位基因，三类模型的拟合几乎与四类模型相当 [116]。

大规模队列细化了人类基因组约束。在 60,706 个 ExAC 外显子组中，Lek 等发现 3,230 个基因几乎缺乏预测的蛋白截短变异，其中 72% 尚无已确立的疾病表型 [44]。在 gnomAD（125,748 个外显子组和 15,708 个基因组）中，Karczewski 等鉴定出 443,769 个高置信度预测功能缺失变异，并按失活耐受度对编码基因进行了排序 [45]。Chen 等基于 76,156 个 gnomAD 基因组构建了全基因组约束图谱，表明编码 DNA 的平均约束强于非编码 DNA，受约束的非编码区则富集调控元件与复杂性状变异 [46]。Dukler 等将 ExtRaINSIGHT 应用于 71,702 个 gnomAD v3 基因组，估计约 0.4–0.7% 的人类基因组处于极端纯化选择（即“超强选择”，ultraselection）之下，对应每代约 0.26–0.51 个强有害突变 [47]。这类超强选择在古老 miRNA、神经元蛋白编码基因和剪接位点中富集，但在超保守元件中仅处中等水平 [47]。

Tataru 等在不依赖种间分歧数据时，直接从非折叠位点频率谱推断有害加有利的 DFE 和 α，证明忽略有利多态会显著偏倚这两项估计 [43]。这类方法仍有盲区。Booker 的模拟表明，高频轻度有利突变和有害 DFE 都能被准确恢复，但当有利突变受强选择且稀有时，任一时刻处于分离状态的数目极少，正选择强度会被低估 [42]。在 24 个植物基因组中，Chen、Bataillon、Glémin 和 Lascoux 发现，按 SIFT 分数变化对频率谱做条件划分，有助于区分有利与有害氨基酸突变 [86]。Sendrowski 和 Bataillon 发布的 fastDFE 则可从位点频率谱联合推断多个 DFE，并纳入可能引起不同基因组区域 DFE 移动的协变量 [89]。

### 4.8.2 长期实验中的有利突变与收益递减

2013 年，Wiser 等报道，12 个 Escherichia coli 群体在 50,000 代间的平均适合度似乎呈无界上升趋势，与他们基于克隆干扰和收益递减上位性模型推导出的幂律相吻合 [55]。2011 年和 2014 年在细菌与酵母中开展的实验同样报道了收益递减上位性 [63, 64, 65]。背景适合度越高，有利突变效应越小。

对 12 个 E. coli 群体在 50,000 代间的 264 个完整基因组的分析表明，维持祖先突变速率的群体符合以下模式：多数固定突变是有利的，有利比例随适合度上升而下降，中性突变则稳定积累 [57]。对这 12 个群体每隔 500 代开展直至 60,000 代的宏基因组测序显示，即便适合度增速下降，分子演化仍持续呈现快速适应信号，每个群体内均有多个有利变异相互竞争，大多数群体自发出现了长期准稳定共存 [56]。选择靶点也随时间迁移。上位性与历史偶然性不断改写不同基因上的选择强度 [56]。2017 年，Lenski 综述了其团队维持逾 25 年、历经 60,000 代的这 12 个 E. coli 群体的适应动态与基因组演化 [61]。

适应能力下降在微生物中颇具普遍性。对涵盖病毒、细菌和酵母的微生物演化数据集重新分析后，研究报道了一条跨系统特异性很小的普遍适应能力下降规律 [60]。Wünsche 等从同一演化轨迹的不同阶段启动 E. coli 实验，表明适应能力下降主要源于全局负向遗传互作驱动的有利效应值缩小，突变类型变化并非主因 [62]。在 Saccharomyces cerevisiae 中，一项追踪约 500,000 个谱系的研究发现，有利 DFE 既非指数分布也非单调分布，可重复的早期小效应适应会被更罕见的大效应突变淘汰 [58]。在三种环境下历经约 10,000 代的 205 个 S. cerevisiae 群体（124 个单倍体、81 个二倍体）中，Johnson 等同样观测到可重复的适应能力下降、稳定的突变积累、平行演化与历史偶然性，但与 E. coli 不同，未出现长期共存或高度升高的突变速率 [59]。

## 4.9 常见错误

1. 将 Ne 与普查群体大小混为一谈。种植面积达数百万公顷的作物，长期 Ne 仍可能很小。
2. 把预测有害变异直接当作实测适合度损失。
3. 仅用衍生等位基因计数比较群体负荷。这种做法忽略了纯合与杂合状态的区别。
4. 从位点频率谱推断 DFE 和 α 时忽略有利多态。这会显著偏倚两项估计 [43]。
5. 群体历史推断常忽略背景或纯化选择。直接采用功能元件附近的中性位点，会扭曲估计的群体增长速率 [48, 51]。
6. 混用近中性界限与单二倍体标度。文献在 |Ne s| < 1、|2 Ne s| < 1 与 |4 Ne s| < 1 间切换，Kimura 公式也有单倍体与二倍体标度之分，使用时必须注明约定 [32, 70]。
7. 密码子使用未必处于严格中性。在其本身受弱选择时（如拟南芥与 Capsella 的自交–异交比较），不能将同义位点当作中性参照 [13]。
8. 用折叠频率谱拟合含有利突变的 DFE。拟合此类模型需用非折叠频率谱并借助外群，并对极化误差加以建模 [43, 89]。
9. 直接把 dN/dS 差异归因于 Ne。dS 会跟踪世代时间，解读前必须先检查世代时间效应 [35, 93, 108]。
10. 群体大小近期有变时误用 πN/πS。此时不能将其当作选择效率的平衡度量 [101]。
11. 忽视 gBGC 对速率的干扰。未检 gBGC 即解读 dN/dS 或 α，在鸟类和高重组区域最常见 [96, 97, 98]。
12. 错将种间 dN/dS 规则用于多态。从单一群体抽取的多态样本并不适用种间解释 [105]。

## 4.10 未解决的问题

### 4.10.1 植物 DFE 是什么形状？一年生与多年生物种之间是否不同？

关于选择效率的比较研究多集中于动物，植物端数据相对薄弱，且 DFE 差异与 Ne 一同左右 πN/πS [12]。在 28 种植物中，寿命和交配系统都在同义多样性中起主要作用；将 πS 按突变速率重新标度后，植物中较弱的 log(πN/πS)–log(πS) 斜率消失，但 DFE 差异仍对 πN/πS 变异有贡献 [12]。拟合的伽马形状中位数在动物中为 0.13，在植物中为 0.082 [12]。在一年生植物 Eichhornia paniculata 中，向自交的转变伴随推断 DFE 的改变 [14]，而在克隆繁殖作物木薯和葡萄中，隐性有害变异则在杂合状态下受到掩蔽 [27, 28, 68]。Chen、Bataillon、Glémin 和 Lascoux 汇集既有植物多态研究，比较了一年生与多年生植物：多年生植物的 π0/π4 中位数更高，有害 DFE 形状相近，但多年生植物的形状分散度更大 [85]。现有比较缺乏统一的抽样设计。它尚未在配对的一年生与多年生近缘种间展开。回答这一问题，需针对配对的一年生与多年生植物获取匹配的全基因组多态与突变速率数据，并借助灵活的 DFE 模型加以分析 [85]。

### 4.10.2 对驯化以来只有很少有性世代的克隆繁殖作物，Ne 意味着什么？

在木薯中，驯化瓶颈和克隆繁殖共同使有害等位基因数增加了 26%，有限重组阻止了选择清除，育种将严重隐性突变掩蔽在杂合状态中 [27]。在葡萄中，研究报道了驯化前长达 22,000 年的持续群体衰退 [28]、克隆繁殖掩蔽隐性有害 SNP [28] 并使结构变异以隐性杂合子形式积累 [68]，以及来自欧洲野生葡萄约 2,000 年的持续基因流 [29]。Balloux、Lehmann 和 de Meeûs 推导了克隆和部分克隆二倍体的溯祖有效大小，表明随克隆率升高，等位基因多样性与基因型多样性的响应不同 [91]。该理论仅针对岛屿模型中的中性标记。面对罕见有性生殖、显性度与渗入并存的作物，它本身无法给出应代入 |Ne s| 的有效群体大小 Ne。下一步需构建显式纳入克隆繁殖、罕见有性世代、显性度与渗入的理论模型和模拟，并以野生和栽培克隆作物的定相单倍型数据加以检验 [91]。

### 4.10.3 Ne 对 dN/dS 的影响有多少来自连锁选择而不是漂变？

较小的群体大小会削弱选择相对于漂变的有效性 [34]，背景选择也会降低连锁位点上的选择效率 [51]，而适应性演化、连锁选择、DFE 变化与弱选择往往能解释同一格局 [6]。在 Drosophila melanogaster 中，背景选择解释了染色体臂上 100-kb 尺度高达 70% 的多样性变异 [51]，Hill–Robertson 干涉使适应性氨基酸替代降低了约 27% [49]。在 40 种专性有性生殖真核生物中，选择在普查群体更大的物种中清除了更多连锁中性多样性 [52]，时间序列进化–重测序数据也显示出可观的短期全基因组选择 [53]。学界对此尚存分歧。2022 年的一篇综述认为，若缺少其他因素贡献，直接选择与搭车效应不太可能单独解释 Lewontin 悖论，并强调群体大小变化可能起重要作用 [54]。Chen、Glémin 和 Lascoux 发现，加入连锁正选择后，大 Ne 物种中近中性预测的拟合获得改善 [87]。Castellano、James 和 Eyre-Walker 也发现，D. melanogaster 中 πN/πS 与多样性的关系陡于独立 DFE 的预测，与搭车一致 [125]。拆解两者贡献，需整合跨物种比较重组图谱、多态与种间分歧数据，并开展群体历史–选择联合推断 [48, 50, 52]。

### 4.10.4 在强有害与中性之间，适合度效应分布的形状如何？

这一中间区域界定了近中性类别。但其函数形式至今未定，不同研究的估计存在明显差异 [41]。2007 年的一篇综述指出，有害 DFE 复杂且呈多峰分布 [40]。后续研究给出了多种形式：35 名人类的模式与尖峰分布一致 [39]，三个大型欧洲数据集中有两个显示点质量加伽马分布优于单一伽马分布 [41]，跨动物类群研究支持伽马分布加致死突变类 [17]，人类与 Drosophila 的比较则更符合 Fisher 几何模型 [18]。线粒体拟合常近似指数分布 [112]，一项分析中 Drosophila 多态加致死频率更支持对数正态形式 [113]，而系统发育线粒体拟合区分形状的功效很低 [115]。基于 71,702 个人类基因组的数据估计约 0.4–0.7% 的基因组处于超强选择之下 [47]，强选择的罕见有利突变则难以从非折叠位点频率谱中检出 [42]。厘清该区间形状，有赖于大样本、连锁位点数据以及有害–有利联合推断 [41, 42, 43, 116]。

### 4.10.5 有效群体大小如何沿基因组变化，近中性区是否随之移动？

由于近中性范围取决于受连锁受选择位点影响的 Ne [4]，而选择作用本身会令 Ne 沿基因组起伏 [34]，近中性边界（|Ne·s| 约为 1）应当沿染色体移动。在 Drosophila melanogaster 中，背景选择塑造了包括长内含子和基因间区在内的常染色体多样性 [51]，适应性替代与重组呈正相关、与基因密度呈负相关 [49]。有害变异在亚洲栽培稻的低重组区域富集 [69]，在玉米自交过程中则于高重组区域被更快清除 [23]。但局部格局的推断并不简单。重组图谱会随时间变化，导致过去与当前的局部背景选择效应并不一致 [51]，非平衡群体历史也令推断趋于复杂 [48, 54]。gBGC 同样集中在高重组区，能够改写碱基组成与表观选择强度 [95, 99]。验证这一问题，需要在多个类群的基因组窗口上结合高分辨率重组图谱与群体历史–选择联合模型 [48, 51, 52]。

### 4.10.6 群体大小与选择效率的关系在植物和动物中是否相同？

在 34 种动物和 28 种植物中，log(πN/πS) 随 log(πS) 线性下降，将 πS 按突变速率重新标度后，植物中较弱的斜率随即消失，这似乎反映了长寿命植物较高的突变速率 [12]。该研究报告的斜率为动物 −0.38、植物 −0.1，按突变速率重新标度后，动植物差异在异交种中大体消失 [12]。在动物中，一项研究发现寿命和繁殖体大小最能解释物种间 πS 变异 [12]，另一项研究发现与亲代投资相关的性状预测了 76 种非模式物种的多样性 [38]；在植物中，寿命和交配系统则同起主要作用 [12]。适应速率的跨类群规律同样复杂。2012 年对 13 对真核生物物种的分析发现了正的 ωa–Ne 相关性 [36]，而 2020 年对十个类群 50 种动物的研究显示出时间尺度依赖性：在亲缘关系较近的低 θ 类群中 ωa 与 θ 呈正相关，在更大的分类尺度上则不然 [50]。鸟类 dN/dS 在控制 gBGC 之前也不遵循羊膜动物的生活史趋势 [96, 117]。2012 年，Leffler 等将“什么决定物种内遗传多样性”列为悬而未决的问题，主张重新审视 [37]。要完成这一跨界比较，需要与动物研究相匹配的同质化植物数据集以及直接突变速率估计 [12, 50]。

## 图

![图 4.1](../figures/ch04/published/galtier2016_fig3.png)

**图 4.1.** 物种中性遗传多样性对蛋白质分化参数的影响。每个点为一对物种（蓝：脊椎动物；绿：无脊椎动物）。a：非适应性速率；b：非同义/同义比；c：适应性速率；d：适应性非同义替代的比例。横轴：焦点物种的同义杂合度。原样转载自 Galtier N (2016) Adaptive protein evolution in animals and the effective population size hypothesis. *PLoS Genetics* 12:e1005774, Figure 3. https://doi.org/10.1371/journal.pgen.1005774。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 4.2](../figures/ch04/fig04_2_fixation_and_dfe.png)

**图 4.2.** (a) 新突变的相对固定概率 S/(1−e^−S)，S = 4Ns。阴影为 |S| < 1。(b) gamma DFE（形状 0.2 和 0.4，平均 |s| = 0.01）下 |4Ns| < 1 的新突变比例随 Ne 的变化。计算值；由 [`scripts/ch04_nearly_neutral_figures.py`](../scripts/ch04_nearly_neutral_figures.py) 生成。

![图 4.3](../figures/ch04/fig04_3_kimura_substitution_vs_ne.png)

**图 4.3.** 固定选择系数下的 Kimura 替代速率。(a) 相对于中性突变的替代速率 2 Ne u 随 Ne 的变化，s 取 −10^−4、−10^−5、0、+10^−5 和 +10^−4，使用二倍体基因选择公式 u = (1 − e^(−2s)) / (1 − e^(−4 Ne s))。(b) 将同样的速率对 4 Ne s 作图后落在 Kimura 曲线上；空心标记表示共享 4 Ne s = −4 或 +4 的两组 (s, Ne)。阴影为 |4 Ne s| < 1。计算值；由 [`scripts/fig04_3_kimura_substitution_vs_ne.py`](../scripts/fig04_3_kimura_substitution_vs_ne.py) 生成。固定概率公式依据 [70]。

![图 4.4](../figures/ch04/fig04_4_dfe_weighted_rate_vs_ne.png)

**图 4.4.** 近中性边界与按 DFE 平均的替代速率。(a) 形状为 0.2 和 0.4、平均 |s| = 10^−4 的有害 |s| 伽马密度，横轴为 log10 |s|。虚线和点线分别标出 Ne = 10,000 和 Ne = 10^6 时的 |s| = 1/(4 Ne)。(b) 将 Kimura 公式在每个 DFE 上平均后，相对于中性的平均替代速率。两者均随 Ne 升高而下降。形状较大时下降更陡。计算示意，非经验 DFE；由 [`scripts/fig04_4_dfe_weighted_rate_vs_ne.py`](../scripts/fig04_4_dfe_weighted_rate_vs_ne.py) 生成。

![图 4.5](../figures/ch04/fig04_5_gamma_dfe_ne_scaling.png)

**图 4.5.** 伽马 DFE 下相对固定、omega 和 πN/πS 随 Ne 的标度。平均 |s| = 1e-4；形状 0.15、0.25 和 0.40。近中性窗口为 |4 Ne s| < 1。(a) Ne = 10,000、100,000 和 1,000,000 时有害一侧的相对固定 2 Ne u。在 |s| = 1e-6 时，脚本输出的速率为 9.801343e-01、8.132987e-01 和 7.462952e-02。在窗口边界处，脚本输出的速率为 0.581991、0.581978 和 0.581977。(b) log10 |s| 轴上的伽马密度，边界 |s| = 1/(4 Ne) 在 Ne = 10,000 时为 2.500000e-05，在 Ne = 1e6 时为 2.500000e-07。(c) DFE 平均 omega。在 Ne = 1e4 到 1e6 之间，脚本输出的对数–对数斜率为 −0.152720、−0.246578 和 −0.390031，接近 −beta 但不等于 −beta。在 Ne = 100,000 时，脚本输出的 omega 为 0.46349604、0.32167641 和 0.19565300。(d) 平衡 πN/πS。在 Ne = 100,000 时，脚本输出的比值为 0.56398400、0.44427239 和 0.33029040，脚本输出的近中性份额为 0.45649221、0.30927901 和 0.17810787。窗口内的份额随 Ne 升高而下降，beta 较小时下降更慢。计算示意，非拟合 DFE 或经验数据；由 [`scripts/fig04_5_gamma_dfe_ne_scaling.py`](../scripts/fig04_5_gamma_dfe_ne_scaling.py) 生成。

![图 4.6](../figures/ch04/fig04_6_demography_gbgc_alpha.png)

**图 4.6.** 群体历史滞后、GC 偏倚基因转换和适应性替代作为 πN/πS 与 dN/dS 的混杂。(a) 历史：祖先 Ne = 1,000；瓶颈 Ne = 200，持续 1,000 代；扩张到 Ne = 2,000 并跟踪 4,000 代。平均 |s| = 1e-3；形状 0.25。(b) πN/πS 在瓶颈期间从 0.71630262 升至 0.83238888，在扩张后第 95 代达到峰值 0.83689503，到第 4,000 代降至 0.67719923。平衡比值：Ne = 200：0.89129919；Ne = 1000：0.71742684；Ne = 2000：0.63039106。该比值滞后于这些平衡值。(c) 将 s 换成转换偏倚 b 的 Kimura 公式，Ne = 10,000。在 B = 0.0、0.5、1.0、2.0 和 4.0 时，脚本输出的中性 2 Ne u 为 1.00000000、1.27073116、1.58193716、2.31291964 和 4.07422201。(d) 观测 omega = omega_nonadaptive + omega_adaptive。有效谱系 Ne = 1e7、形状 0.40、平均 |s| = 1e-4，omega_nonadaptive = 0.03118919。当 omega_adaptive = 0.20 时，omega_obs = 0.23118919，超过 omega_adaptive = 0、omega_obs = 0.19565300 的较低效谱系 Ne = 1e5。计算示意，非拟合 DFE 或经验数据；由 [`scripts/fig04_6_demography_gbgc_alpha.py`](../scripts/fig04_6_demography_gbgc_alpha.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 4.8](../figures/external/P_ch03_kimura_1986_crop.png)

**图 4.8.** 1986 年的木村资生。他后来提出略有害突变的观点，是近中性理论的核心。 摄影者不详；出自 Kumar S, Gojobori T (2023) *Molecular Biology and Evolution* 40:msad149, https://doi.org/10.1093/molbev/msad149，Commons 裁剪。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Ohta T (1972) Population size and rate of evolution. *Journal of Molecular Evolution* 1:305-314. https://doi.org/10.1007/BF01653959
2. Ohta T (1973) Slightly deleterious mutant substitutions in evolution. *Nature* 246:96-98. https://doi.org/10.1038/246096a0
3. Ohta T (1992) The Nearly Neutral Theory of Molecular Evolution. *Annual Review of Ecology and Systematics* 23:263-286. https://doi.org/10.1146/annurev.es.23.110192.001403
4. Ohta T (2002) Near-neutrality in evolution of genes and gene regulation. *Proceedings of the National Academy of Sciences* 99:16134-16137. https://doi.org/10.1073/pnas.252626899
5. Ohta T, Gillespie JH (1996) Development of Neutral and Nearly Neutral Theories. *Theoretical Population Biology* 49:128-142. https://doi.org/10.1006/tpbi.1996.0007
6. Akashi H, Osada N, Ohta T (2012) Weak Selection and Protein Evolution. *Genetics* 192:15-31. https://doi.org/10.1534/genetics.112.140178
7. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
8. Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
9. Glémin S (2007) Mating Systems and the Efficacy of Selection at the Molecular Level. *Genetics* 177:905-916. https://doi.org/10.1534/genetics.107.073601
10. Popadin K, Polishchuk LV, Mamirova L, et al. (2007) Accumulation of slightly deleterious mutations in mitochondrial protein-coding genes of large versus small mammals. *Proceedings of the National Academy of Sciences* 104:13390-13395. https://doi.org/10.1073/pnas.0701256104
11. Galtier N (2016) Adaptive Protein Evolution in Animals and the Effective Population Size Hypothesis. *PLOS Genetics* 12:e1005774. https://doi.org/10.1371/journal.pgen.1005774
12. Chen J, Glémin S, Lascoux M (2017) Genetic Diversity and the Efficacy of Purifying Selection across Plant and Animal Species. *Molecular Biology and Evolution* 34:1417-1428. https://doi.org/10.1093/molbev/msx088
13. Qiu S, Zeng K, Slotte T, et al. (2011) Reduced Efficacy of Natural Selection on Codon Usage Bias in Selfing Arabidopsis and Capsella Species. *Genome Biology and Evolution* 3:868-880. https://doi.org/10.1093/gbe/evr085
14. Arunkumar R, Ness RW, Wright SI, et al. (2015) The Evolution of Selfing Is Accompanied by Reduced Efficacy of Selection and Purging of Deleterious Mutations. *Genetics* 199:817-829. https://doi.org/10.1534/genetics.114.172809
15. Slotte T, Hazzouri KM, Ågren JA, et al. (2013) The Capsella rubella genome and the genomic consequences of rapid mating system evolution. *Nature Genetics* 45:831-835. https://doi.org/10.1038/ng.2669
16. Wright SI, Andolfatto P (2008) The Impact of Natural Selection on the Genome: Emerging Patterns in Drosophila and Arabidopsis. *Annual Review of Ecology, Evolution, and Systematics* 39:193-213. https://doi.org/10.1146/annurev.ecolsys.39.110707.173342
17. Galtier N, Rousselle M (2020) How Much Does Ne Vary Among Species? *Genetics* 216:559-572. https://doi.org/10.1534/genetics.120.303622
18. Huber CD, Kim BY, Marsden CD, et al. (2017) Determining the factors driving selective effects of new nonsynonymous mutations. *Proceedings of the National Academy of Sciences* 114:4465-4470. https://doi.org/10.1073/pnas.1619508114
19. Lohmueller KE, Indap AR, Schmidt S, et al. (2008) Proportionally more deleterious genetic variation in European than in African populations. *Nature* 451:994-997. https://doi.org/10.1038/nature06611
20. Simons YB, Turchin MC, Pritchard JK, et al. (2014) The deleterious mutation load is insensitive to recent population history. *Nature Genetics* 46:220-224. https://doi.org/10.1038/ng.2896
21. Do R, Balick D, Li H, et al. (2015) No evidence that selection has been less effective at removing deleterious mutations in Europeans than in Africans. *Nature Genetics* 47:126-131. https://doi.org/10.1038/ng.3186
22. Ellegren H, Galtier N (2016) Determinants of genetic diversity. *Nature Reviews Genetics* 17:422-433. https://doi.org/10.1038/nrg.2016.58
23. Roessler K, Muyle A, Diez CM, et al. (2019) The genome-wide dynamics of purging during selfing in maize. *Nature Plants* 5:980-990. https://doi.org/10.1038/s41477-019-0508-7
24. Lu J, Tang T, Tang H, et al. (2006) The accumulation of deleterious mutations in rice genomes: a hypothesis on the cost of domestication. *Trends in Genetics* 22:126-131. https://doi.org/10.1016/j.tig.2006.01.004
25. Moyers BT, Morrell PL, McKay JK (2018) Genetic Costs of Domestication and Improvement. *Journal of Heredity* 109:103-116. https://doi.org/10.1093/jhered/esx069
26. Dwivedi SL, Heslop-Harrison P, Spillane C, et al. (2023) Evolutionary dynamics and adaptive benefits of deleterious mutations in crop gene pools. *Trends in Plant Science* 28:685-697. https://doi.org/10.1016/j.tplants.2023.01.006
27. Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845
28. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
29. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
30. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
31. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
32. Kimura M (1979) Model of effectively neutral mutations in which selective constraint is incorporated. *Proceedings of the National Academy of Sciences* 76:3440-3444. https://doi.org/10.1073/pnas.76.7.3440
33. Gillespie JH (1999) The Role of Population Size in Molecular Evolution. *Theoretical Population Biology* 55:145-156. https://doi.org/10.1006/tpbi.1998.1391
34. Charlesworth B (2009) Effective population size and patterns of molecular evolution and variation. *Nature Reviews Genetics* 10:195-205. https://doi.org/10.1038/nrg2526
35. Lanfear R, Kokko H, Eyre-Walker A (2014) Population size and the rate of evolution. *Trends in Ecology & Evolution* 29:33-41. https://doi.org/10.1016/j.tree.2013.09.009
36. Gossmann TI, Keightley PD, Eyre-Walker A (2012) The Effect of Variation in the Effective Population Size on the Rate of Adaptive Molecular Evolution in Eukaryotes. *Genome Biology and Evolution* 4:658-667. https://doi.org/10.1093/gbe/evs027
37. Leffler EM, Bullaughey K, Matute DR, et al. (2012) Revisiting an Old Riddle: What Determines Genetic Diversity Levels within Species? *PLoS Biology* 10:e1001388. https://doi.org/10.1371/journal.pbio.1001388
38. Romiguier J, Gayral P, Ballenghien M, et al. (2014) Comparative population genomics in animals uncovers the determinants of genetic diversity. *Nature* 515:261-263. https://doi.org/10.1038/nature13685
39. Boyko AR, Williamson SH, Indap AR, et al. (2008) Assessing the Evolutionary Impact of Amino Acid Mutations in the Human Genome. *PLoS Genetics* 4:e1000083. https://doi.org/10.1371/journal.pgen.1000083
40. Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
41. Kim BY, Huber CD, Lohmueller KE (2017) Inference of the Distribution of Selection Coefficients for New Nonsynonymous Mutations Using Large Samples. *Genetics* 206:345-361. https://doi.org/10.1534/genetics.116.197145
42. Booker TR (2020) Inferring Parameters of the Distribution of Fitness Effects of New Mutations When Beneficial Mutations Are Strongly Advantageous and Rare. *G3 Genes|Genomes|Genetics* 10:2317-2326. https://doi.org/10.1534/g3.120.401052
43. Tataru P, Mollion M, Glémin S, et al. (2017) Inference of Distribution of Fitness Effects and Proportion of Adaptive Substitutions from Polymorphism Data. *Genetics* 207:1103-1119. https://doi.org/10.1534/genetics.117.300323
44. Exome Aggregation Consortium, Lek M, Karczewski KJ, et al. (2016) Analysis of protein-coding genetic variation in 60,706 humans. *Nature* 536:285-291. https://doi.org/10.1038/nature19057
45. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
46. Chen S, Francioli LC, Goodrich JK, et al. (2024) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0
47. Dukler N, Mughal MR, Ramani R, et al. (2022) Extreme purifying selection against point mutations in the human genome. *Nature Communications* 13:4312. https://doi.org/10.1038/s41467-022-31872-6
48. Johri P, Charlesworth B, Jensen JD (2020) Toward an Evolutionarily Appropriate Null Model: Jointly Inferring Demography and Purifying Selection. *Genetics* 215:173-192. https://doi.org/10.1534/genetics.119.303002
49. Castellano D, Coronado-Zamora M, Campos JL, et al. (2016) Adaptive Evolution Is Substantially Impeded by Hill–Robertson Interference in Drosophila. *Molecular Biology and Evolution* 33:442-455. https://doi.org/10.1093/molbev/msv236
50. Rousselle M, Simion P, Tilak MK, et al. (2020) Is adaptation limited by mutation? A timescale-dependent effect of genetic diversity on the adaptive substitution rate in animals. *PLOS Genetics* 16:e1008668. https://doi.org/10.1371/journal.pgen.1008668
51. Comeron JM (2014) Background Selection as Baseline for Nucleotide Variation across the Drosophila Genome. *PLoS Genetics* 10:e1004434. https://doi.org/10.1371/journal.pgen.1004434
52. Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural Selection Constrains Neutral Diversity across A Wide Range of Species. *PLOS Biology* 13:e1002112. https://doi.org/10.1371/journal.pbio.1002112
53. Buffalo V, Coop G (2020) Estimating the genome-wide contribution of selection to temporal allele frequency change. *Proceedings of the National Academy of Sciences* 117:20672-20680. https://doi.org/10.1073/pnas.1919039117
54. Charlesworth B, Jensen JD (2022) How Can We Resolve Lewontin’s Paradox? *Genome Biology and Evolution* 14:evac096. https://doi.org/10.1093/gbe/evac096
55. Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
56. Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
57. Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
58. Levy SF, Blundell JR, Venkataram S, et al. (2015) Quantitative evolutionary dynamics using high-resolution lineage tracking. *Nature* 519:181-186. https://doi.org/10.1038/nature14279
59. Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10:e63910. https://doi.org/10.7554/elife.63910
60. Couce A, Tenaillon OA (2015) The rule of declining adaptability in microbial evolution experiments. *Frontiers in Genetics* 6:99. https://doi.org/10.3389/fgene.2015.00099
61. Lenski RE (2017) Experimental evolution and the dynamics of adaptation and genome evolution in microbial populations. *The ISME Journal* 11:2181-2194. https://doi.org/10.1038/ismej.2017.69
62. Wünsche A, Dinh DM, Satterwhite RS, et al. (2017) Diminishing-returns epistasis decreases adaptability along an evolutionary trajectory. *Nature Ecology & Evolution* 1:0061. https://doi.org/10.1038/s41559-016-0061
63. Khan AI, Dinh DM, Schneider D, et al. (2011) Negative Epistasis Between Beneficial Mutations in an Evolving Bacterial Population. *Science* 332:1193-1196. https://doi.org/10.1126/science.1203801
64. Chou HH, Chiu HC, Delaney NF, et al. (2011) Diminishing Returns Epistasis Among Beneficial Mutations Decelerates Adaptation. *Science* 332:1190-1192. https://doi.org/10.1126/science.1203799
65. Kryazhimskiy S, Rice DP, Jerison ER, et al. (2014) Global epistasis makes adaptation predictable despite sequence-level stochasticity. *Science* 344:1519-1522. https://doi.org/10.1126/science.1250939
66. Marsden CD, Ortega-Del Vecchyo D, O’Brien DP, et al. (2016) Bottlenecks and selective sweeps during domestication have increased deleterious genetic variation in dogs. *Proceedings of the National Academy of Sciences* 113:152-157. https://doi.org/10.1073/pnas.1512501113
67. Henn BM, Botigué LR, Bustamante CD, et al. (2015) Estimating the mutation load in human genomes. *Nature Reviews Genetics* 16:333-343. https://doi.org/10.1038/nrg3931
68. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
69. Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution* 34:msw296. https://doi.org/10.1093/molbev/msw296
70. Kimura M (1962) On the probability of fixation of mutant genes in a population. *Genetics* 47:713-719. https://doi.org/10.1093/genetics/47.6.713
71. Ohta T, Tachida H (1990) Theoretical study of near neutrality. I. Heterozygosity and rate of mutant substitution. *Genetics* 126:219-229. https://doi.org/10.1093/genetics/126.1.219
72. Tachida H (1991) A study on a nearly neutral mutation model in finite populations. *Genetics* 128:183-192. https://doi.org/10.1093/genetics/128.1.183
73. Ohta T (1992) Theoretical study of near neutrality. II. Effect of subdivided population structure with local extinction and recolonization. *Genetics* 130:917-923. https://doi.org/10.1093/genetics/130.4.917
74. Araki H, Tachida H (1997) Bottleneck effect on evolutionary rate in the nearly neutral mutation model. *Genetics* 147:907-914. https://doi.org/10.1093/genetics/147.2.907
75. Charlesworth J, Eyre-Walker A (2007) The other side of the nearly neutral theory, evidence of slightly advantageous back-mutations. *Proceedings of the National Academy of Sciences* 104:16992-16997. https://doi.org/10.1073/pnas.0705456104
76. Eyre-Walker A, Woolfit M, Phelps T (2006) The distribution of fitness effects of new deleterious amino acid mutations in humans. *Genetics* 173:891-900. https://doi.org/10.1534/genetics.106.057570
77. Keightley PD, Eyre-Walker A (2007) Joint inference of the distribution of fitness effects of deleterious mutations and population demography based on nucleotide polymorphism frequencies. *Genetics* 177:2251-2261. https://doi.org/10.1534/genetics.107.080663
78. Eyre-Walker A, Keightley PD (2009) Estimating the rate of adaptive molecular evolution in the presence of slightly deleterious mutations and population size change. *Molecular Biology and Evolution* 26:2097-2108. https://doi.org/10.1093/molbev/msp119
79. Williamson SH, Hernandez R, Fledel-Alon A, et al. (2005) Simultaneous inference of selection and population growth from patterns of variation in the human genome. *Proceedings of the National Academy of Sciences* 102:7882-7887. https://doi.org/10.1073/pnas.0502300102
80. Gossmann TI, Song BH, Windsor AJ, et al. (2010) Genome wide analyses reveal little evidence for adaptive evolution in many plant species. *Molecular Biology and Evolution* 27:1822-1832. https://doi.org/10.1093/molbev/msq079
81. Strasburg JL, Kane NC, Raduski AR, et al. (2011) Effective population size is positively correlated with levels of adaptive divergence among annual sunflowers. *Molecular Biology and Evolution* 28:1569-1580. https://doi.org/10.1093/molbev/msq270
82. Slotte T, Foxe JP, Hazzouri KM, et al. (2010) Genome-wide evidence for efficient positive and purifying selection in Capsella grandiflora, a plant species with a large effective population size. *Molecular Biology and Evolution* 27:1813-1821. https://doi.org/10.1093/molbev/msq062
83. Foxe JP, Slotte T, Stahl EA, et al. (2009) Recent speciation associated with the evolution of selfing in Capsella. *Proceedings of the National Academy of Sciences* 106:5241-5245. https://doi.org/10.1073/pnas.0807679106
84. Koenig D, Hagmann J, Li R, et al. (2019) Long-term balancing selection drives evolution of immunity genes in Capsella. *eLife* 8:e43606. https://doi.org/10.7554/eLife.43606
85. Chen J, Bataillon T, Glémin S, et al. (2022) What does the distribution of fitness effects of new mutations reflect? Insights from plants. *New Phytologist* 233:1613-1619. https://doi.org/10.1111/nph.17826
86. Chen J, Bataillon T, Glémin S, et al. (2022) Hunting for beneficial mutations: conditioning on SIFT scores when estimating the distribution of fitness effect of new mutations. *Genome Biology and Evolution* 14:evab151. https://doi.org/10.1093/gbe/evab151
87. Chen J, Glémin S, Lascoux M (2020) From drift to draft: how much do beneficial mutations actually contribute to predictions of Ohta’s slightly deleterious model of molecular evolution? *Genetics* 214:1005-1018. https://doi.org/10.1534/genetics.119.302869
88. Muyle A, Martin H, Zemp N, et al. (2021) Dioecy is associated with high genetic diversity and adaptation rates in the plant genus Silene. *Molecular Biology and Evolution* 38:805-818. https://doi.org/10.1093/molbev/msaa229
89. Sendrowski J, Bataillon T (2024) fastDFE: fast and flexible inference of the distribution of fitness effects. *Molecular Biology and Evolution* 41:msae070. https://doi.org/10.1093/molbev/msae070
90. Tataru P, Bataillon T (2019) polyDFEv2.0: testing for invariance of the distribution of fitness effects within and across species. *Bioinformatics* 35:2868-2869. https://doi.org/10.1093/bioinformatics/bty1060
91. Balloux F, Lehmann L, de Meeûs T (2003) The population genetics of clonal and partially clonal diploids. *Genetics* 164:1635-1644. https://doi.org/10.1093/genetics/164.4.1635
92. Welch JJ, Eyre-Walker A, Waxman D (2008) Divergence and Polymorphism Under the Nearly Neutral Theory of Molecular Evolution. *Journal of Molecular Evolution* 67:418-426. https://doi.org/10.1007/s00239-008-9146-9
93. Nikolaev SI, Montoya-Burgos JI, Popadin K, et al. (2007) Life-history traits drive the evolutionary rates of mammalian coding and noncoding genomic elements. *Proceedings of the National Academy of Sciences* 104:20443-20448. https://doi.org/10.1073/pnas.0705658104
94. Galtier N, Duret L (2007) Adaptation or biased gene conversion? Extending the null hypothesis of molecular evolution. *Trends in Genetics* 23:273-277. https://doi.org/10.1016/j.tig.2007.03.011
95. Duret L, Galtier N (2009) Biased Gene Conversion and the Evolution of Mammalian Genomic Landscapes. *Annual Review of Genomics and Human Genetics* 10:285-311. https://doi.org/10.1146/annurev-genom-082908-150001
96. Bolívar P, Guéguen L, Duret L, et al. (2019) GC-biased gene conversion conceals the prediction of the nearly neutral theory in avian genomes. *Genome Biology* 20:5. https://doi.org/10.1186/s13059-018-1613-z
97. Bolívar P, Mugal CF, Nater A, et al. (2016) Recombination Rate Variation Modulates Gene Sequence Evolution Mainly via GC-Biased Gene Conversion, Not Hill–Robertson Interference, in an Avian System. *Molecular Biology and Evolution* 33:216-227. https://doi.org/10.1093/molbev/msv214
98. Rousselle M, Laverré A, Figuet E, et al. (2019) Influence of Recombination and GC-biased Gene Conversion on the Adaptive and Nonadaptive Substitution Rate in Mammals versus Birds. *Molecular Biology and Evolution* 36:458-471. https://doi.org/10.1093/molbev/msy243
99. Mugal CF, Weber CC, Ellegren H (2015) GC‐biased gene conversion links the recombination landscape and demography to genomic base composition. *BioEssays* 37:1317-1326. https://doi.org/10.1002/bies.201500058
100. Pouyet F, Aeschbacher S, Thiéry A, et al. (2018) Background selection and biased gene conversion affect more than 95% of the human genome and bias demographic inferences. *eLife* 7:e36317. https://doi.org/10.7554/elife.36317
101. Brandvain Y, Wright SI (2016) The Limits of Natural Selection in a Nonequilibrium World. *Trends in Genetics* 32:201-210. https://doi.org/10.1016/j.tig.2016.01.004
102. Eyre-Walker A (2002) Changing Effective Population Size and the McDonald-Kreitman Test. *Genetics* 162:2017-2024. https://doi.org/10.1093/genetics/162.4.2017
103. McDonald JH, Kreitman M (1991) Adaptive protein evolution at the Adh locus in Drosophila. *Nature* 351:652-654. https://doi.org/10.1038/351652a0
104. Smith NGC, Eyre-Walker A (2002) Adaptive protein evolution in Drosophila. *Nature* 415:1022-1024. https://doi.org/10.1038/4151022a
105. Kryazhimskiy S, Plotkin JB (2008) The Population Genetics of dN/dS. *PLoS Genetics* 4:e1000304. https://doi.org/10.1371/journal.pgen.1000304
106. Ohta T (1974) Mutational pressure as the main cause of molecular evolution and polymorphism. *Nature* 252:351-354. https://doi.org/10.1038/252351a0
107. Ohta T (1995) Synonymous and nonsynonymous substitutions in mammalian genes and the nearly neutral theory. *Journal of Molecular Evolution* 40:56-63. https://doi.org/10.1007/bf00166595
108. Ohta T (1993) An examination of the generation-time effect on molecular evolution. *Proceedings of the National Academy of Sciences* 90:10676-10680. https://doi.org/10.1073/pnas.90.22.10676
109. Kimura M (1987) Molecular evolutionary clock and the neutral theory. *Journal of Molecular Evolution* 26:24-33. https://doi.org/10.1007/bf02111279
110. Kimura M, Ohta T (1971) Protein Polymorphism as a Phase of Molecular Evolution. *Nature* 229:467-469. https://doi.org/10.1038/229467a0
111. Kimura M (1968) Evolutionary Rate at the Molecular Level. *Nature* 217:624-626. https://doi.org/10.1038/217624a0
112. Piganeau G, Eyre-Walker A (2003) Estimating the distribution of fitness effects from DNA sequence data: Implications for the molecular clock. *Proceedings of the National Academy of Sciences* 100:10335-10340. https://doi.org/10.1073/pnas.1833064100
113. Loewe L, Charlesworth B (2006) Inferring the distribution of mutational effects on fitness in Drosophila. *Biology Letters* 2:426-430. https://doi.org/10.1098/rsbl.2006.0481
114. Sawyer SA, Hartl DL (1992) Population genetics of polymorphism and divergence. *Genetics* 132:1161-1176. https://doi.org/10.1093/genetics/132.4.1161
115. Nielsen R, Yang Z (2003) Estimating the Distribution of Selection Coefficients from Phylogenetic Data with Applications to Mitochondrial and Viral DNA. *Molecular Biology and Evolution* 20:1231-1239. https://doi.org/10.1093/molbev/msg147
116. Keightley PD, Eyre-Walker A (2010) What can we learn about the distribution of fitness effects of new mutations from DNA sequence data? *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:1187-1193. https://doi.org/10.1098/rstb.2009.0266
117. Figuet E, Nabholz B, Bonneau M, et al. (2016) Life History Traits, Protein Evolution, and the Nearly Neutral Theory in Amniotes. *Molecular Biology and Evolution* 33:1517-1527. https://doi.org/10.1093/molbev/msw033
118. Nabholz B, Uwimana N, Lartillot N (2013) Reconstructing the Phylogenetic History of Long-Term Effective Population Size and Life-History Traits Using Patterns of Amino Acid Replacement in Mitochondrial Genomes of Mammals and Birds. *Genome Biology and Evolution* 5:1273-1290. https://doi.org/10.1093/gbe/evt083
119. Woolfit M, Bromham LD (2003) Increased Rates of Sequence Evolution in Endosymbiotic Bacteria and Fungi with Small Effective Population Sizes. *Molecular Biology and Evolution* 20:1545-1555. https://doi.org/10.1093/molbev/msg167
120. Woolfit M, Bromham L (2005) Population size and molecular evolution on islands. *Proceedings of the Royal Society B: Biological Sciences* 272:2277-2282. https://doi.org/10.1098/rspb.2005.3217
121. Wright SI, Lauga B, Charlesworth D (2002) Rates and Patterns of Molecular Evolution in Inbred and Outbred Arabidopsis. *Molecular Biology and Evolution* 19:1407-1420. https://doi.org/10.1093/oxfordjournals.molbev.a004204
122. Glémin S, Bazin E, Charlesworth D (2006) Impact of mating systems on patterns of sequence polymorphism in flowering plants. *Proceedings of the Royal Society B: Biological Sciences* 273:3011-3019. https://doi.org/10.1098/rspb.2006.3657
123. Bazin E, Glémin S, Galtier N (2006) Population Size Does Not Influence Mitochondrial Genetic Diversity in Animals. *Science* 312:570-572. https://doi.org/10.1126/science.1122033
124. Galtier N, Nabholz B, Glémin S, et al. (2009) Mitochondrial DNA as a marker of molecular diversity: a reappraisal. *Molecular Ecology* 18:4541-4550. https://doi.org/10.1111/j.1365-294x.2009.04380.x
125. Castellano D, James J, Eyre-Walker A (2018) Nearly Neutral Evolution across the Drosophila melanogaster Genome. *Molecular Biology and Evolution* 35:2685-2694. https://doi.org/10.1093/molbev/msy164
