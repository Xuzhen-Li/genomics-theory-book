# 第 3 章 分子进化中性理论

**地位：部分验证。** 核心预测成立：达到固定或以多态形式出现的变异，大多是中性或轻微有害的，而不是有利的；中性替代速率等于突变速率；功能受约束的位点进化更慢。尚未解决的是适应性替代和连锁选择额外贡献了多少，以及中性模型能在多大程度上作为多态的默认解释。近年的两篇观点文章在这一点上意见相反 [1, 2]。近中性扩展、Lewontin 变异悖论和适合度效应分布，是这场尚未结束的论证的一部分；本章把它们当作对中性零模型的检验，而不是另立的理论（第 4 章和第 8 章）。

本仓库相关条目：[neutral-theory](../../theories/neutral-theory/THEORY.md)、[mcdonald-kreitman](../../theories/mcdonald-kreitman/THEORY.md)、[kimura-1962-fixation-probability](../../theories/kimura-1962-fixation-probability/THEORY.md)、[kimura-ohta-1971-polymorphism-phase](../../theories/kimura-ohta-1971-polymorphism-phase/THEORY.md)、[infinite-sites-watterson](../../theories/infinite-sites-watterson/THEORY.md)。

## 3.1 内容与历史

### 3.1.1 理论的陈述

中性理论并不是说大多数突变都是中性的。它的意思是：大多数新突变要么有害并被清除，要么是中性的；有利突变很少；我们看到的多态和种间分歧大多是中性的。与达尔文关于自然选择驱动进化的理论不同，中性理论强调由有限群体大小引起的随机遗传漂变和突变压是分子进化的主要原因 [8]。突变是所有遗传变异的终极来源 [31]，而在现代观点下，沉默替代与替换替代响应于不同的进化力量 [9]。木村 1983 年的综合论述把同一主张用于整个分子进化：分子水平上绝大多数进化变化，是由选择上中性的突变的随机漂变造成的 [71]。Lynch 和 Conery 后来论证，包括重复基因、内含子和可移动元件积累在内的基因组复杂性起源，在长期 Ne 较小时更容易发生，这是同一群体大小依赖关系在基因组结构上的延伸 [105]。

这一陈述是定量的。在有效大小为 Ne 的二倍体群体中，新突变体的初始频率为 p = 1/(2 Ne)。在选择系数为 s 的基因选择下，木村的扩散公式给出固定概率 u = (1 − e^(−2s)) / (1 − e^(−4 Ne s)) [70]。当 s 趋于 0 时，u 趋于 1/(2 Ne)（图 3.4a）。若位点突变率为 μ，群体每代在该位点产生 2 Ne μ 个新突变，因此中性替代速率为 k = 2 Ne μ × 1/(2 Ne) = μ。替代速率于是等于突变速率，并且不依赖 Ne [5, 71]。中性多样性则不同。在无限位点模型下，杂合核苷酸位点的期望数以及成对多样性 π 随 4 Ne μ 变化 [73, 75, 77]。k = μ 与 π 正比于 Ne 这两个恒等式，就是图 3.4b 所画的严格中性预测。

### 3.1.2 历史与关键论文

1960 年代中期的电泳研究表明，自然群体中的蛋白质变异远多于预期：*Drosophila pseudoobscura* 如此 [3]，人类的酶也如此 [4]。木村已在 1962 年导出突变基因的固定概率 [70]。1968 年他按核苷酸替代计算进化速率，论证速率之高说明其中许多突变必定是中性的 [5]。根据氨基酸比较、约 4 × 10^9 核苷酸对的单倍体基因组以及 1.2 的同义校正，他估计哺乳动物基因组中大约每 1.8 年替代一个核苷酸对，远快于 Haldane 先前关于每 300 代替代一个等位基因的估计 [5]。King 和 Jukes 从蛋白质序列比较得出类似看法，称之为“非达尔文进化” [6]。1969 年木村导出了由稳定突变流维持的杂合核苷酸位点数 [73]；木村和 Crow 此前已经讨论过有限群体能够维持的等位基因数 [72]。木村和太田随后提出蛋白质多态是分子进化的一个阶段：有限群体中中性突变的随机漂变，既解释物种之间的替代，也解释物种内部的变异 [7]。

这一理论后来被扩展，而不是停留在严格中性的主张上。1972 年太田提出，许多替代涉及选择强度随时间或空间变化的近中性突变，并且替代速率在较小群体中升高 [78]。1973 年她引入了轻微有害突变替代 [30]。1979 年木村用有害效应的伽马分布为选择约束建模，并把选择系数介于 0 和 1/(2 Ne) 之间的等位基因所对应的突变速率定义为有效中性突变速率；在此模型下，平均杂合度随 Ne 升高的速度远慢于恒定中性比例下的情况 [74]。木村 1983 年的著作汇集了数学理论和分子证据 [71]。太田 1992 年的综述把近中性理论表述为处理介于受选择类与中性类之间的边界突变的形式 [79]。木村在 1991 年重新表述了中性理论并加入补偿性中性进化 [8]；太田和 Gillespie 叙述了它如何演变为近中性形式（第 4 章），并指出研究兴趣从蛋白质进化转向了 DNA 进化，而近中性版本解释了最广泛的现象 [9]。Akashi、Osada 和太田后来综述了弱选择与蛋白质进化，并指出适应性进化、连锁选择、适合度效应分布的变化和弱选择可以解释彼此重叠的模式 [80]。在木村 1968 年论文发表五十年后，Kern 和 Hahn 论证基因组尺度的数据否定了中性理论的普遍性 [1]，而 Jensen 等则反驳了这一评估，坚持认为木村和太田奠定的基础思想仍然正确 [2]。

## 3.2 预测

### 3.2.1 替代速率等于突变速率

中性等位基因每代的替代速率等于突变速率，与群体大小无关；而多样性随 Neμ 增大（图 3.2 和图 3.4b）。这种无关性来自固定概率：较大的群体产生更多突变，但每个新的中性突变固定的机会按比例减小，两个因子互相抵消 [70, 71]。图 3.2 在 Wright–Fisher 模拟中显示了同样的抵消，图 3.4a 则显示一旦 |4 Ne s| 不再很小，这种抵消就会失效。突变速率本身也是一个不断进化的性状：漂变屏障假说提出，自然选择主要作用于提高复制保真度，而最终极限由随机遗传漂变决定 [31]。

近中性突变打破了这种无关性。当 |Ne s| 约为 1 或更小时，突变表现为有效中性；各篇论文使用的界限并不相同，有的用 |Ne s|，有的用 |2 Ne s| 或 |4 Ne s|，因此数值界限必须连同所用的标度一起写出 [79, 80]。当 |4 Ne s| 远小于 1 时，相对固定概率 2 Ne u 接近 1。当 4 Ne s 为很大的负数时，固定变得罕见；当它为很大的正数时，固定比中性情形更可能发生（图 3.4a）[70]。太田的预测是，轻微有害替代在小群体中固定得更快，因此若同义变化是中性的，非同义替代速率以及 dN/dS 应随 Ne 升高而下降 [30, 78]。木村的伽马模型对多态作出同样的判断：有效中性比例本身随 Ne 增大而缩小 [74]。第 4 章完整讨论近中性理论。Chen、Glémin 和 Lascoux 考察了有利突变对太田轻微有害模型预测的贡献，发现一旦考虑连锁正选择，仅按 Ne 缩放的近中性模型本身并不能解释数据 [101]。

![图 3.6](../figures/ch03/fig03_6_neutral_drift_substitution_constant_rate.png)

**图 3.6. 中性进化：为什么替代速率等于突变速率，而与群体大小无关。** (a) 在小的二倍体群体中，每代进入群体的新中性突变较少（2Nμ），但每个新中性突变的固定概率 1/(2N) 较高，最终固定的突变平均所需时间较短，约为 4N 代。(b) 在大群体中，每代进入群体的新中性突变多得多，但每个突变的固定概率 1/(2N) 按比例降低，最终固定的突变所需时间较长，平均约为 4N 代。两个面板中，大多数新突变都因漂变而丢失。底部：突变输入乘以固定概率后，群体大小恰好抵消，因此 k = (2Nμ) × (1/(2N)) = μ。现有多样性随 4Neμ 变化，在大群体中更高，但长期中性替代速率等于 μ [70, 71]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [70, 71]。

### 3.2.2 约束减慢进化

功能约束更强的位点（例如非同义位点相对同义位点）进化更慢。与系统发育上可变的位点相比，系统发育上保守的位点上的变异更有可能对适合度产生有害效应 [47]。

### 3.2.3 多态与分化相联系

物种内部与物种之间非同义变化与同义变化的比例应相同。这是 McDonald–Kreitman（MK）检验的基础（图 3.3）[10]。如果观测到的替代是中性的，物种之间替换固定差异与同义固定差异的比值，应当等于物种内部替换多态与同义多态的比值 [10]。

### 3.2.4 多样性随群体大小变化

中性多样性应与 Ne 成正比。在无限位点模型下，二倍体群体的 π = 4 Ne μ，样本中分离位点的期望数也随 Ne μ 上升 [73, 75, 76, 77]。图 3.4b 画出了 μ = 10^−8 时的这种线性标度。利用后生动物物种的 Gamma 加致死适合度效应分布，Galtier 和 Rousselle 估计，大 Ne 动物与小 Ne 动物之间的漂变强度相差至少 500 倍，比物种间遗传多样性的变异幅度高出一个数量级 [32]。在 34 种动物和 28 种植物中，πN/πS 的对数随 πS 的对数呈线性下降，与近中性理论的预测一致 [34]。

同一标度关系也是 Lewontin 悖论的来源。如果 π 像中性公式跟随 Ne 那样跟随普查群体大小，普查群体大小相差许多个数量级的物种，其多样性也应有类似差异。观测到的多样性并非如此。Leffler 等汇编了真核物种的沉默位点多样性，发现其范围远窄于普查群体大小的可能范围 [20]。Buffalo 把 172 个后生动物类群的多样性与普查群体大小估计结合起来，报告多样性只变化约两个数量级，而群体大小变化达数个数量级；他的结论是，现有连锁选择模型不太可能解释这种关系 [97]。Charlesworth 综述了为什么决定多样性和选择效率的是 Ne 而不是普查群体大小，以及为什么连锁位点上的选择使 Ne 在基因组内变化 [88]。因此，这个悖论是严格中性标度的失败，而不是替代速率恒等式的失败。

## 3.3 支持证据

### 3.3.1 约束

Kreitman 在 11 条 *Drosophila melanogaster* 的 *Adh* 序列中发现了 43 个多态，其中只有一个改变氨基酸，说明这个位点上的大多数氨基酸变化是有害的 [11]。

### 3.3.2 适合度效应分布（DFE）

在各物种和各类区域中，有利突变都很少，有害突变的 DFE 很复杂 [12]。DFE 由位点频率谱推断，因为纯化选择把多态推向稀有等位基因。Sawyer 和 Hartl 用泊松随机场模型来表述多态与分歧，该模型使用这些频率 [93]。Eyre-Walker、Woolfit 和 Phelps 对人类氨基酸突变拟合了伽马分布，报告形状为 0.23，超过 50% 的突变使适合度降低千分之一到十分之一，少于 15% 为强有害 [89]。Keightley 和 Eyre-Walker 随后根据多态频率联合推断 DFE 和群体历史 [90]。图 3.5a 显示这些方法所用的对照：在形状为 0.23、平均 |s| = 0.001 的伽马 DFE 下，样本量为 20 时的期望独有突变比例从中性下的 0.2819 升至 0.3655。图 3.5b 显示同一类分布的近中性后果：满足 |4 Ne s| < 1 的突变比例随 Ne 升高而下降，并且当伽马形状较小时下降得更慢。

在异交植物 *Capsella grandiflora* 中，编码区选择强，多数非编码区选择弱，几乎所有基因间位点都接近中性（图 3.1）[13]。在大型人类外显子组数据集（来自 ESP6400 的 1,300 名欧洲人、来自 LuCamp 的 1,298 名丹麦人和来自 1000 Genomes Project 的 432 名欧洲人）中，Fit∂a∂i 推断出的强有害突变（|s| > 0.01）比先前估计少 0.38–0.84 倍，弱有害突变（|s| < 0.001）多 1.24–1.43 倍，提示近中性力量在人类进化中发挥了更大作用 [39]。Boyko 等根据同类频率数据评估了人类基因组中氨基酸突变的进化影响 [91]。Williamson 等从人类多态同时推断选择和群体增长，这是 DFE 拟合必须一并处理的群体历史复杂性 [106]。

### 3.3.3 Ne 不大的植物

一种对轻微有害突变建模的 MK 类分析，在九对植物物种中都没有发现多少适应性氨基酸替代，向日葵除外 [14]。在 *Arabidopsis* 中，同义种间分歧能预测沉默多态，指向突变速率差异，蛋白质种间分歧速率主要与基因表达相关 [15]。在 28 种植物中，寿命和交配系统在解释同义多样性方面起主要作用 [34]。

### 3.3.4 灵长类与人类

在 44 对动物物种中，多数类群的适应性替代比例很高，但人类和灵长类不是 [16]。

### 3.3.5 中性理论的支持者

他们论证许多正选择的结论依赖假阳性率高的方法 [17]，并认为木村和太田奠定的基础仍然正确 [2]。

## 3.4 反面证据

### 3.4.1 适应性替代过多

McDonald 和 Kreitman 发现 *Drosophila* 物种之间 *Adh* 的固定替换差异多于多态数据的预测，并提出了适应性固定 [10]。Smith 和 Eyre-Walker 估计 *D. simulans* 与 *D. yakuba* 之间 45% 的氨基酸替代由选择固定 [18]。Sella 等论证在 *Drosophila* 中适应可能常见且足够强，以至于与适应性突变的连锁对中性等位基因命运的影响不亚于漂变 [19]。前向模拟进一步表明，在存在轻微有害突变的情况下，即使剔除频率低于 50% 的多态，MK 对 α 的估计仍会严重低估真实的适应速率 [43]。

### 3.4.2 动物中普遍的适应性替代

Galtier 发现除人类和灵长类外，适应性进化对主要后生动物门的氨基酸替代都有重要贡献 [16]。Williamson 等在 *Capsella* 中发现近期功能性替代周围中性多样性降低，这是近期选择性清除（selective sweep）的迹象 [13]。在来自 *Drosophila* Genetic Reference Panel 的北美 *Drosophila melanogaster* 中，排名前 50 的近期强适应候选峰均显示出多个高频单倍型，与软选择性清除一致 [46]。

### 3.4.3 Lewontin 悖论

中性多样性并不像预期那样简单地随普查群体大小在物种间变化；Leffler 等呼吁重新审视这个谜题 [20]。在 76 种动物中，多样性最好的预测因子是与亲代投入相关的生活史性状，而不是地理分布范围 [21]。连锁选择是一种提出的解释（第 8 章）。在 40 种专性有性真核生物中，Corbett-Detig 等表明，自然选择对连锁中性多样性的削减与普查群体大小的代理指标呈正相关 [35]。

连锁选择是中性零模型的现代延伸，而不是另一项孤立观察。Maynard Smith 和 Haigh 表明，有利替代会降低连锁中性位点的杂合度，并且在 10^6 或更大的群体中，这种搭车效应可能比随机固定更重要，或许能解释为什么多态在不同大小的群体之间的变化小于预期 [81]。Kaplan、Hudson 和 Langley 预测，低交换区域中的强选择替代可以显著减少样本中的多态位点数 [82]。Charlesworth、Morgan 和 Charlesworth 表明，针对有害突变的选择也会降低连锁中性变异，并把这一过程称为背景选择 [83]。Nordborg、Charlesworth 和 Charlesworth 导出了这种削减对重组的依赖 [84]。Begun 和 Aquadro 发现 *Drosophila melanogaster* 的 DNA 多态与重组率相关 [87]。Gillespie 把反复发生的搭车当作遗传牵连，一种可以压过漂变的随机力量，并追问一旦纳入牵连，物种的群体大小是否仍与其进化相关 [85, 86]。Elyashiv 等绘制了 *Drosophila* 基因组上的连锁选择效应 [100]。Buffalo 和 Coop 描述了时间序列基因组数据中快速适应的连锁选择信号 [98]。Cutter 和 Payseur 综述了为什么连锁位点选择的基因组信号在物种之间差异很大 [99]。Buffalo 的比较分析是连锁选择解释 Lewontin 悖论的当前限度：即使选择强而普遍，也不太可能把多样性压缩到普查群体大小范围所要求的程度 [97]。

### 3.4.4 选择论的主张

Hahn 论证应建立分子进化的选择理论 [22]，Kern 和 Hahn 论证基因组尺度的数据否定了中性理论的普遍性 [1]。他们的理由是，塑造中性理论当作主要证据的许多多态的，是连锁选择，而不是彼此独立的漂变。Jensen、Payseur、Stephan、Aquadro、Lynch、Charlesworth 和 Charlesworth 回应说，基础思想仍然正确：大多数突变有害，有利突变很少，中性仍然是检验选择时所对照的零模型 [2]。实际分歧在于零模型本身。Johri、Charlesworth 和 Jensen 论证，符合进化实际的零模型应当联合推断群体历史和纯化选择，因为二者都塑造中性变异 [96]。一篇关于基于种间分歧、多样性和单倍型检验的综述指出，这些方法的应用已在多个物种中检测到普遍的适应性分子进化 [45]。Andolfatto 估计 *Drosophila* 非编码 DNA 中的适应性进化很普遍 [92]。这些结果限制了“适应性替代可以忽略”的强主张。它们本身并不能取代同义位点或不受约束位点上的中性恒等式。

## 3.5 地位与理由

### 3.5.1 地位标签及其理由

**部分验证。** 理论中关于约束和有利突变稀少的部分，是分子进化中重复最多的结果之一 [12]。替代速率恒等式 k = μ 是中性的数学推论，图 3.2 的模拟也得到了它。“固定差异中适应性替代很少”这一说法因物种而异：符合人类和许多植物 [14, 16]，但不符合 *Drosophila* 或许多动物 [16, 18]。即使在后者中，物种间适应性比例 α 的差异也主要来自轻微有害变化的固定速率，而不是适应性变化的速率 [16, 23]，这正是近中性理论的预测。在短时间尺度上，dN/dS 本身也不是纯粹的选择统计量，因为多态会进入近缘物种之间的分歧 [94, 95]。Rousselle 等发现适应性替代速率在近缘的低多样性物种之间随多样性变化，但在更大的分类尺度上没有这种关系 [24]。Johri 等建议推断应从包含突变、重组、群体历史、纯化选择和背景选择的基线模型出发 [25]。这就是争论的实际形式：中性是要被拒绝的零假设，但这个零假设必须包含理论本身预测的有害突变和连锁效应。Lewontin 悖论仍然悬而未决，因为多样性并不在物种间跟随 4 Ne μ，而连锁选择也还没有补上这一缺口 [20, 97]。

### 3.5.2 什么结果会改变判断

如果在考虑轻微有害突变、群体历史和背景选择之后，大多数物种和位点类别的 α 估计值都接近 1（符合 3.7.4 中的推翻标准），其地位将下调为“有争议”或“被否定” [25, 45]。如果仅靠直接选择和搭车效应就足以在不引入非平衡群体历史的情况下解释物种间狭窄的遗传多样性范围，其地位也会被削弱 [36]。相反，如果在有限的一组适应性位点之外，符合生物学现实的基线模型能够解释大部分全基因组多态和种间分歧 [25]，并且跨物种的 α 变异继续主要由纯化选择效率而非更高的适应性替代速率所驱动 [16, 23]，其地位将向“已验证”移动。

## 3.6 植物、作物与葡萄

### 3.6.1 植物的适应性比例低于果蝇

Gossmann 等的结果被归因于植物 Ne 不大 [14]。在一年生向日葵中，Strasburg 等发现适应性分歧水平随有效群体大小升高 [109]。在 *Capsella* 中，非编码序列上的正选择和负选择似乎都比动物基因组少得多 [13]。有效群体大小较大的异交近缘种 *Capsella grandiflora* 显示出高效的正选择和纯化选择；Slotte 等在所报告的比较中估计，该物种 40% 的氨基酸替代由正选择固定 [102]。Haudry 等比较了九个十字花科基因组，估计 *Arabidopsis thaliana* 基因组至少有 17% 处于选择之下，其中近四分之一的受约束序列位于编码区之外，并定位到约 90,000 个保守非编码序列 [104]。因此，植物非编码 DNA 上的约束是可以测量的。这些 DNA 中替代的适应性比例则是另一项估计。

### 3.6.2 拟南芥

1,135 个基因组的群体为自交植物的中性和群体历史检验提供了标准数据集 [26]。

### 3.6.3 水稻

研究者检查了亚洲栽培稻中的有害变异，寻找可能的驯化代价信号（第 10 章）[27]。基于 1,477 份水稻材料和 11 个稻族（Oryzeae）参考基因组构建的适合度后果（fitCons）图，将约 9% 的水稻基因组归入半数以上碱基若发生突变就可能产生适合度后果的类别，并将约 2% 归入弱负选择之下 [48]。

### 3.6.4 葡萄

Zhou 等推断驯化前存在长期的群体衰退，并发现栽培葡萄比野生祖先携带更多杂合状态的有害突变，部分原因是克隆繁殖掩蔽了隐性突变 [28]。随后一项针对霞多丽（Chardonnay）、赤霞珠（Cabernet Sauvignon）和群体样本中结构变异的研究发现，结构变异（尤其是倒位和易位）受到强烈的纯化选择，但在克隆繁殖谱系中，这些变异仍以隐性杂合子的形式积累 [49]。Liang 等对涵盖 48 个种的 472 份 *Vitis* 材料重测序，推断驯化葡萄的 Ne 近期经历了扩张和收缩 [29]。对全球 3,525 份栽培和野生材料的分析进一步推断，大约 11,000 年前在西亚和高加索地区发生了同时驯化 [50]。因此，在葡萄中做任何中性检验，都要把群体历史和克隆掩蔽与选择分开。

## 3.7 用公开数据检验

### 3.7.1 数据

一个物种的重测序群体多态数据（例如 [29] 或 [26]），以及到一个有公开基因组的外类群的种间分歧数据。

### 3.7.2 工具

0 倍和 4 倍简并位点的位点频率谱，然后用基于 DFE 的 MK 估计方法，如 DFE-alpha、polyDFE 或 Grapes，并以同义位点拟合的群体历史为背景。频率谱是输入，因为有害突变富集在稀有等位基因中（图 3.5a）[89, 90, 93]。Tataru 等开发了一种分层概率框架，仅凭多态数据即可同时推断 DFE（包括有害和有利突变）和 α，仅使用外类群来获取非折叠位点频率谱 [41]。然而，模拟警示，当有利突变受到强选择且罕见时，非折叠位点频率谱方法会低估正选择的强度 [40]。频率谱上的中性检验，例如 Tajima 对多样性估计量的比较以及 Fu 和 Li 的检验，询问频率谱是否偏离中性期望；它们本身并不估计 DFE [75, 107]。Stoletzki 和 Eyre-Walker 表明，把中性指数在基因间取平均会带来统计偏差，并为稀疏的 McDonald–Kreitman 表提出了选择方向统计量 DoS [110]。Lewontin 和 Krakauer 用位点间 F 的异质性作为中性检验，后来的工作表明该检验对群体结构敏感 [108]。

### 3.7.3 分析

(1) 把编码位点分为 0 倍和 4 倍简并。(2) 构建位点频率谱。(3) 拟合非同义突变的 DFE。(4) 估计 α 和 ωa 及其自助法区间。(5) 按重组率分组重复；多样性随重组率升高提示连锁选择。脚本 [`scripts/ch03_neutral_figures.py`](../scripts/ch03_neutral_figures.py) 模拟了中性期望：替代速率等于突变速率，而多样性随 N 增大（图 3.2）。脚本 [`scripts/fig03_3_fixation_neutral_identities.py`](../scripts/fig03_3_fixation_neutral_identities.py) 画出木村固定概率和两个中性恒等式（图 3.4）。脚本 [`scripts/fig03_4_dfe_spectrum_nearly_neutral.py`](../scripts/fig03_4_dfe_spectrum_nearly_neutral.py) 画出 DFE 推断所用的频率谱对照，以及两种伽马形状下的近中性比例（图 3.5）。

### 3.7.4 什么结果会推翻强形式

在校正轻微有害突变和群体历史之后，多数物种和位点类别的 α 估计值都接近 1。目前的估计并非如此。

## 3.8 近年新发现（2015–2026）

### 3.8.1 拟南芥中突变与基因功能并非随机无关

对 *Arabidopsis thaliana* 新生突变的大规模调查挑战了“突变相对于其后果随机发生”的假设 [51]。Monroe 等报道，*A. thaliana* 基因体内的突变频率降低了一半，必需基因中降低了三分之二；表观基因组和物理特征解释了基因周围全基因组突变偏向变异的 90% 以上；并且观测到的基因周围突变频率能够预测 *Arabidopsis* 材料中的自然多态（r = 0.96）[51]。他们还发现，受到更强纯化选择的基因具有更低的突变速率 [51]。此前在 *A. thaliana* 中的工作已经表明突变输入并非均匀：在错配修复缺陷的突变积累系中，Belfield 等发现错配修复缺陷不成比例地增加了基因而非非基因区域的单核苷酸变异，表明错配修复优先保护基因免受突变 [53]。在 *A. thaliana* 参考材料的突变积累系中，Weng 等估计单倍体单核苷酸突变速率为每代每位点 6.95 × 10⁻⁹（SE ± 2.68 × 10⁻¹⁰），在转座元件和着丝粒区域频率更高，且 23% 的独特单核苷酸突变与 1001 Genomes 群体中的双等位 SNP 重合 [52]。

这种关于受选择约束区域突变速率更低的说法存在争议。Liu 和 Zhang 分析了面包酵母和人类的大型突变数据集，在酵母中没有发现这种趋势，而在人类中发现了相反的趋势，且该趋势在控制混杂因素后消失 [54]。他们进一步报道，那项 *Arabidopsis* 研究识别出的突变数量远多于原始数据生成研究，这些额外突变富集在测序质量相对较低的多聚核苷酸区段，很可能是测序错误，而且这些多聚核苷酸变异能够产生所声称的趋势 [54]。在理论上，漂变屏障假说也为“选择精细调节特定基因突变速率”的观点提供了正式的反驳 [31]。

### 3.8.2 大样本人类约束图谱以实测值取代“近中性类”

大型人类测序队列使得人们能够直接根据观测变异相对于突变期望的匮乏程度来量化纯化选择。2016 年，Exome Aggregation Consortium 分析了 60,706 份人类外显子组，平均每八个碱基出现一个变异，并识别出 3,230 个预测蛋白质截短变异近乎完全匮乏的基因，其中 72% 当时尚无已确立的人类疾病表型 [56]。在 gnomAD 中扩展到 125,748 份外显子组和 15,708 份基因组后，Karczewski 等识别出 443,769 个高置信度的预测功能缺失变异，并沿着对失活耐受度的连续谱对人类蛋白质编码基因进行了分类 [55]。

将约束图谱扩展到编码区之外需要全基因组数据集和更精细的突变模型。利用来自 gnomAD 的 76,156 份人类基因组，Chen 等构建了 Gnocchi 全基因组约束图谱，发现蛋白质编码序列的平均约束强于非编码序列，且受约束的非编码区域富集了调控元件和复杂性状变异 [57]。将 ExtRaINSIGHT 应用于 71,702 份 gnomAD v3 基因组后，Dukler 等估计约 0.4–0.7% 的人类基因组处于极端纯化选择（“超强选择”，ultraselection）之下，意味着每代约有 0.26–0.51 个强有害突变，其中古老 miRNA、神经元基因和剪接位点中存在大量超强选择，而超保守元件中的水平则仅属中等 [60]。Zoonomia 中跨越 240 种胎盘哺乳动物的比较基因组学补充了物种内匮乏分析：单碱基 phyloP 评分识别出 3.3% 的人类基因组显著受约束并富集了常见疾病遗传力 [58]，而相对于中性进化的重复序列，至少 3.32 亿个碱基（约 10.7%）异常保守，在 1.01 亿个显著受约束的单碱基中，有 80% 位于蛋白质编码外显子之外 [59]。

### 3.8.3 长期实验在中性图景预测停滞之处显示持续适应

2013 年，Wiser 等表明，在恒定环境下的 *Escherichia coli* 长期进化实验（LTEE）中，适合度增益在 50,000 代后仍无趋平迹象，而是遵循依赖于上位性和克隆干扰的幂律关系 [61]。随后的全基因组分析考察了同一实验的分子动力学。通过分析 12 个 *E. coli* 群体在 50,000 代中的 264 个完整基因组，Tenaillon 等发现，保留祖先突变速率的群体支持这样一种模型：大多数固定突变是有利的，随着适合度上升有利比例下降，而中性突变以恒定速率积累 [63]。利用这 12 个群体在 60,000 代中每隔 500 代的宏基因组测序，Good 等表明，尽管适合度增益速率下降，但快速适应的信号始终持续存在，伴随着相互竞争的有利变异、大多数群体中自发的长期准稳定共存，以及由上位性和历史偶然性驱动的选择目标转移 [62]。

真核生物实验既展示了共同特征，也展示了系统特有特征。对约 500,000 个 *Saccharomyces cerevisiae* 谱系的高分辨率谱系追踪表明，早期适应具有可重复性，但最初的小效应突变很快会被更罕见的大效应突变淘汰，从而引入重复实验间的变异 [64]。在进化了约 10,000 代的 205 个 *S. cerevisiae* 群体中，Johnson 等观察到可重复的适应能力下降，伴随着稳定的突变积累、广泛的遗传平行性和历史偶然性，但与 *E. coli* 不同，既未出现长期共存，也未出现突变速率高度升高的群体 [65]。在暴露于新温度条件的 10 个 *Drosophila simulans* 重复群体中，Barghi 等揭示了一种涉及 99 个受选择等位基因（平均 s = 0.059）且具有高遗传冗余的多基因适应响应，其中每个受选择等位基因仅在一部分重复群体中频率上升 [66]。

## 3.9 常见错误

- 把“中性理论”理解为“大多数突变是中性的”。理论说的是大多数固定或分离中的变异是中性的；编码区的大多数新突变是有害的。
- 不对轻微有害多态建模，就把显著的 MK 检验当作适应的证据。
- 把长期 Ne 当作作物的普查群体大小。
- 在不考虑遗传牵连（genetic draft）的情况下，根据同义多态推断过去的群体扩张，因为在中等适应速率下遗传牵连会扭曲位点频率谱并产生虚假的扩张信号 [43]。
- 当有利突变受到强选择且罕见时，把非折叠位点频率谱对正选择的估计当作完整的，因为这类变异对现存多态贡献很小，会导致对正选择的低估 [40]。

## 3.10 未解决的问题

### 3.10.1 全基因组多样性有多少由连锁选择塑造？这能否解释 Lewontin 悖论？

这一问题仍未解决，因为尽管连锁选择在 40 种专性有性真核生物中削减了全基因组的中性多样性并与普查群体大小的代理指标相关 [35]，但单靠它本身可能不足以解释为什么多样性的变异幅度远小于普查群体大小 [33, 36]。在动物中，推断出的漂变强度相差至少 500 倍，比遗传多样性本身的变异幅度高出一个数量级 [32]。Charlesworth 和 Jensen 论证，如果没有使许多物种远离平衡多样性的非平衡群体大小变化，直接选择和遗传搭车效应不太可能解决 Lewontin 悖论 [36]。来自三项进化–重测序研究的时间序列基因组数据表明，选择在短时间尺度上具有相当大的全基因组影响 [38]。解决这一问题需要在普查群体大小范围广泛的类群中，联合量化连锁选择、重组景观和非平衡群体历史 [33, 36]。

### 3.10.2 当群体历史复杂时，例如经历瓶颈和克隆繁殖的作物，α 的估计有多可靠？

估计 α 需要将轻微有害多态与适应性种间分歧分开，而这对群体历史非常敏感 [42]。Eyre-Walker 和 Keightley 表明，种间分歧阶段与多态阶段之间的群体大小差异会导致 α 被按可预测的因子高估或低估 [42]，而 Messer 和 Petrov 表明，遗传牵连会扭曲同义位点频率谱，从而使群体历史推断错误地检测到过去的扩张 [43]。作物加剧了这些困难：亚洲栽培稻具有推测的选择性清除区域，并在驯化过程中经历了从异交到以自交为主的交配系统转变 [27]；而栽培葡萄经历了长期的群体衰退和克隆繁殖，以杂合状态掩蔽了隐性有害的单核苷酸变异和结构变异 [28, 49]。解决可靠性问题需要经过模拟验证的估计方法，能够同时显式建模克隆掩蔽、交配系统转变和连锁选择 [27, 28, 43]。

### 3.10.3 植物非编码调控 DNA 中有多少适应性替代？

本章引用的植物适应性氨基酸替代估计均来自蛋白质编码位点 [14, 15]。在 *Capsella grandiflora* 中，Williamson 等在编码区和保守非编码区发现了强选择和近期选择性清除的信号，但提出植物非编码序列上的正选择和负选择都比动物基因组罕见得多 [13]。在水稻中，适合度后果（fitCons）图识别出约 2% 的基因组处于弱负选择之下，常见于包括 1,000 个潜在活性增强子在内的候选调控位点，表明功能性非编码约束是可以被绘制的 [48]。相比之下，大型人类和哺乳动物数据集已经绘制了广泛的非编码约束，在 Zoonomia 的 1.01 亿个显著受约束的单碱基中，有 80% 位于蛋白质编码外显子之外 [57, 59]。Wang 和 Ingvarsson 在挪威云杉的编码和非编码位点类别中估计了 α 和 DFE：以外类群 *Picea glauca* 为准，零倍位点的 α 为 0.096，内含子位点为 0.417，启动子为 0.403，保守区域为 0.228，基因间位点为 0.139 [103]。这是单一基因组的估计，不是多物种比较。确定植物调控 DNA 中的适应性比例，需要把同样考虑 DFE 的估计方法用于多个植物谱系，并配对比对和表观基因组图谱 [13, 103, 104]。

### 3.10.4 按类群和位点类别，适应性替换占多大比例？

已发表的 α 估计值在不同类群和基因组区室之间差异悬殊。2006 年，Eyre-Walker 综述了早期估计，提示在 *Drosophila* 中大约 50% 的氨基酸替代和相当一部分非编码替代是适应性的，微生物中的估计值更高，而人类中几乎没有证据 [44]。2009 年，Eyre-Walker 和 Keightley 估计 *Drosophila* 中约 50% 的氨基酸替代和约 20% 的内含子替代是适应性的，同时指出如果考虑群体大小下降带来的向下偏差，人类编码区的 α 可能高达 40% [42]。在 44 对非模式动物中，Galtier 发现除人类和灵长类外，适应性进化对主要后生动物门的氨基酸替代都有重要贡献，且适应性比例与有效群体大小的相关性主要由大群体中更高效的纯化选择驱动 [16]；Moutinho 等指出，适应速率在基因组内部随基因密度、重组、突变速率和基因功能而显著变化 [23]。考虑分离中的有利突变也会改变 α 的估计值 [41]。确定确切比例需要统一的方法，跨类群和位点类别同时对分离中的有利变异、群体历史和连锁选择进行建模 [23, 41]。

### 3.10.5 非随机突变是否削弱了全基因组比较中的中性零模型？

如果突变速率随功能约束、年龄、性别或基因组背景系统性变化，将突变视为均匀的中性期望就可能出现偏差。在 *Arabidopsis thaliana* 中，Monroe 等报道基因体和必需基因中的突变速率更低 [51]，但 Liu 和 Zhang 在酵母中没有发现这种趋势，在人类中发现了相反的趋势且在控制混杂因素后消失，并报道 *Arabidopsis* 数据中额外的低质量多聚核苷酸突变很可能是能够产生该趋势的测序错误 [54]。独立于功能靶向之外，突变速率和突变谱随父母年龄、性别和基因组区域强烈变化：2012 年，Kong 等表明人类新生突变随父亲年龄每增长一岁约增加两个 [67]；在 1,548 个冰岛亲子三人组（trio）中，Jónsson 等发现来自父亲的突变每年增加 1.51 个，来自母亲的每年增加 0.37 个，其中包括 8p 染色体上一个 20 Mb 的区域，其母源 C>G 突变速率高出多达 50 倍 [68]。在 68 种脊椎动物中，每代突变速率随生活史性状和长期 Ne 变化达 40 倍 [69]。确定这在多大程度上削弱了中性零模型，需要跨类群的直接家系和突变积累图谱，以区分真实的突变偏向与测序伪影和选择 [54, 69]。

### 3.10.6 纳入连锁选择之后，中性理论还能否作零模型？

2014 年，Comeron 表明仅靠背景选择就能在 100-kb 尺度上解释 *Drosophila melanogaster* 染色体臂上高达 70% 的多样性变异，并建议以背景选择作为基线来推断额外的选择和群体历史 [37]。Johri 等同样论证，群体基因组推断应从根据每次分析细节调整的、符合生物学相关性的基线模型出发 [25]。然而挑战依然存在：除了连锁选择之外，可能还需要非平衡群体历史来解释多样性模式 [36]；时间序列基因组数据表明在进化–重测序研究中存在相当大的短期全基因组选择 [38]；而 *Drosophila simulans* 中具有高遗传冗余的多基因适应产生的异质基因组信号并不符合独立的选择性清除 [66]。加入了背景选择的基线究竟仍作为中性理论的延伸发挥作用，还是变成了一个独立的以选择为中心的框架，取决于检验自然群体中有多少残余变异需要在该基线之外引入正选择或平衡选择 [25, 37]。

## 图

![图 3.1](../figures/ch03/published/williamson2014_fig1.png)

**图 3.1.** 大花荠编码与非编码位点上负选择和正选择的估计。A）各类位点在不同纯化选择强度区间中的比例；B）由正选择固定的分化位点比例；C）相对中性分化的适应性替代速率。误差线为 95% 自助法区间。原样转载自 Williamson RJ, Josephs EB, Platts AE, et al. (2014) Evidence for widespread positive and negative selection in coding and conserved noncoding regions of *Capsella grandiflora*. *PLoS Genetics* 10:e1004622, Figure 1. https://doi.org/10.1371/journal.pgen.1004622。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 3.2](../figures/ch03/fig03_2_neutral_rate_sim.png)

**图 3.2.** 中性 Wright–Fisher 模拟：每一群体大小下替代速率都接近突变速率，而分离位点数随 N 增加。模拟数据；由 [`scripts/ch03_neutral_figures.py`](../scripts/ch03_neutral_figures.py) 生成。

![图 3.3](../figures/ch03/fig03_3_mk_test_schematic.png)

**图 3.3.** McDonald–Kreitman 表与适应性比例 α 的估计。本书绘制的示意图，参照 [10] 和 [18]。

![图 3.4](../figures/ch03/fig03_3_fixation_neutral_identities.png)

**图 3.4.** 木村固定概率与两个中性恒等式。(a) 新二倍体突变的相对固定概率 2 Ne u 对选择系数 s，Ne = 10,000、100,000 和 1,000,000，公式为 u = (1 − e^(−2s)) / (1 − e^(−4 Ne s))。虚线为中性值 2 Ne u = 1。在 s = 0 时三条曲线交于 1；在 s = −2.5 × 10^−5 时，相对概率分别为 0.582、0.000454 和约 3.7 × 10^−42。(b) μ = 10^−8 每位点每代时的严格中性恒等式：替代速率 k = μ 与 Ne 无关，而成对多样性 π = 4 Ne μ 从 Ne = 1,000 时的 4.0 × 10^−5 升至 Ne = 10^7 时的 0.40。计算值；由 [`scripts/fig03_3_fixation_neutral_identities.py`](../scripts/fig03_3_fixation_neutral_identities.py) 生成。固定概率公式依据 [70]。

![图 3.5](../figures/ch03/fig03_4_dfe_spectrum_nearly_neutral.png)

**图 3.5.** 有害突变的位点频率谱与近中性比例。(a) 样本量为 20 条染色体时的期望非折叠频率谱。中性谱使用与 1/i 成正比的无限位点权重。受选择谱把扩散频率分布按形状 0.23、平均 |s| = 0.001 的有害效应伽马分布平均，Ne = 10,000。独有突变比例在中性下为 0.2819，在该 DFE 下为 0.3655。(b) 在相同均值、形状分别为 0.23 和 0.40 的伽马分布下，满足 |4 Ne s| < 1 的新有害突变比例。Ne = 10,000 时比例为 0.3349 和 0.1781；Ne = 10^6 时为 0.1162 和 0.0283。计算示意，不是拟合的 DFE；由 [`scripts/fig03_4_dfe_spectrum_nearly_neutral.py`](../scripts/fig03_4_dfe_spectrum_nearly_neutral.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 3.7](../figures/external/SCH_ch03_genetic_drift.png)

**图 3.7.** 遗传漂变示意：黑色等位基因的频率在群体中因偶然因素逐代下降。 作者：Ultrabem。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:Genetic_drift.png。许可：CC0 1.0（https://creativecommons.org/publicdomain/zero/1.0/）。

![图 3.8](../figures/external/P_ch03_kimura_nei_1986.png)

**图 3.8.** 1986 年，木村资生（左）与根井正利（右）在日本三岛的一家餐馆。木村提出了分子进化的中性理论。 摄影者不详；出自 Kumar S, Gojobori T (2023) Obituary: Masatoshi Nei (1931–2023). *Molecular Biology and Evolution* 40:msad149. https://doi.org/10.1093/molbev/msad149。来源：Wikimedia Commons。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Kern AD, Hahn MW (2018) The Neutral Theory in Light of Natural Selection. *Molecular Biology and Evolution* 35:1366-1371. https://doi.org/10.1093/molbev/msy092
2. Jensen JD, Payseur BA, Stephan W, et al. (2019) The importance of the Neutral Theory in 1968 and 50 years on: A response to Kern and Hahn 2018. *Evolution* 73:111-114. https://doi.org/10.1111/evo.13650
3. Lewontin RC, Hubby JL (1966) A molecular approach to the study of genic heterozygosity in natural populations. II. Amount of variation and degree of heterozygosity in natural populations of Drosophila pseudoobscura. *Genetics* 54:595-609. https://doi.org/10.1093/genetics/54.2.595
4. Harris H (1966) C. Genetics of Man Enzyme polymorphisms in man. *Proceedings of the Royal Society of London. Series B. Biological Sciences* 164:298-310. https://doi.org/10.1098/rspb.1966.0032
5. Kimura M (1968) Evolutionary Rate at the Molecular Level. *Nature* 217:624-626. https://doi.org/10.1038/217624a0
6. King JL, Jukes TH (1969) Non-Darwinian Evolution. *Science* 164:788-798. https://doi.org/10.1126/science.164.3881.788
7. Kimura M, Ohta T (1971) Protein Polymorphism as a Phase of Molecular Evolution. *Nature* 229:467-469. https://doi.org/10.1038/229467a0
8. Kimura M (1991) Recent development of the neutral theory viewed from the Wrightian tradition of theoretical population genetics. *Proceedings of the National Academy of Sciences* 88:5969-5973. https://doi.org/10.1073/pnas.88.14.5969
9. Ohta T, Gillespie JH (1996) Development of Neutral and Nearly Neutral Theories. *Theoretical Population Biology* 49:128-142. https://doi.org/10.1006/tpbi.1996.0007
10. McDonald JH, Kreitman M (1991) Adaptive protein evolution at the Adh locus in Drosophila. *Nature* 351:652-654. https://doi.org/10.1038/351652a0
11. Kreitman M (1983) Nucleotide polymorphism at the alcohol dehydrogenase locus of Drosophila melanogaster. *Nature* 304:412-417. https://doi.org/10.1038/304412a0
12. Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
13. Williamson RJ, Josephs EB, Platts AE, et al. (2014) Evidence for Widespread Positive and Negative Selection in Coding and Conserved Noncoding Regions of Capsella grandiflora. *PLoS Genetics* 10:e1004622. https://doi.org/10.1371/journal.pgen.1004622
14. Gossmann TI, Song BH, Windsor AJ, et al. (2010) Genome Wide Analyses Reveal Little Evidence for Adaptive Evolution in Many Plant Species. *Molecular Biology and Evolution* 27:1822-1832. https://doi.org/10.1093/molbev/msq079
15. Slotte T, Bataillon T, Hansen TT, et al. (2011) Genomic Determinants of Protein Evolution and Polymorphism in Arabidopsis. *Genome Biology and Evolution* 3:1210-1219. https://doi.org/10.1093/gbe/evr094
16. Galtier N (2016) Adaptive Protein Evolution in Animals and the Effective Population Size Hypothesis. *PLOS Genetics* 12:e1005774. https://doi.org/10.1371/journal.pgen.1005774
17. Nei M, Suzuki Y, Nozawa M (2010) The Neutral Theory of Molecular Evolution in the Genomic Era. *Annual Review of Genomics and Human Genetics* 11:265-289. https://doi.org/10.1146/annurev-genom-082908-150129
18. Smith NGC, Eyre-Walker A (2002) Adaptive protein evolution in Drosophila. *Nature* 415:1022-1024. https://doi.org/10.1038/4151022a
19. Sella G, Petrov DA, Przeworski M, et al. (2009) Pervasive Natural Selection in the Drosophila Genome? *PLoS Genetics* 5:e1000495. https://doi.org/10.1371/journal.pgen.1000495
20. Leffler EM, Bullaughey K, Matute DR, et al. (2012) Revisiting an Old Riddle: What Determines Genetic Diversity Levels within Species? *PLoS Biology* 10:e1001388. https://doi.org/10.1371/journal.pbio.1001388
21. Romiguier J, Gayral P, Ballenghien M, et al. (2014) Comparative population genomics in animals uncovers the determinants of genetic diversity. *Nature* 515:261-263. https://doi.org/10.1038/nature13685
22. Hahn MW (2008) TOWARD A SELECTION THEORY OF MOLECULAR EVOLUTION. *Evolution* 62:255-265. https://doi.org/10.1111/j.1558-5646.2007.00308.x
23. Moutinho AF, Bataillon T, Dutheil JY (2020) Variation of the adaptive substitution rate between species and within genomes. *Evolutionary Ecology* 34:315-338. https://doi.org/10.1007/s10682-019-10026-z
24. Rousselle M, Simion P, Tilak MK, et al. (2020) Is adaptation limited by mutation? A timescale-dependent effect of genetic diversity on the adaptive substitution rate in animals. *PLOS Genetics* 16:e1008668. https://doi.org/10.1371/journal.pgen.1008668
25. Johri P, Aquadro CF, Beaumont M, et al. (2022) Recommendations for improving statistical inference in population genomics. *PLOS Biology* 20:e3001669. https://doi.org/10.1371/journal.pbio.3001669
26. Alonso-Blanco C, Andrade J, Becker C, et al. (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063
27. Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution*:msw296. https://doi.org/10.1093/molbev/msw296
28. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
29. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
30. Ohta T (1973) Slightly Deleterious Mutant Substitutions in Evolution. *Nature* 246:96-98. https://doi.org/10.1038/246096a0
31. Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
32. Galtier N, Rousselle M (2020) How Much Does Ne Vary Among Species? *Genetics* 216:559-572. https://doi.org/10.1534/genetics.120.303622
33. Ellegren H, Galtier N (2016) Determinants of genetic diversity. *Nature Reviews Genetics* 17:422-433. https://doi.org/10.1038/nrg.2016.58
34. Chen J, Glémin S, Lascoux M (2017) Genetic Diversity and the Efficacy of Purifying Selection across Plant and Animal Species. *Molecular Biology and Evolution* 34:1417-1428. https://doi.org/10.1093/molbev/msx088
35. Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural Selection Constrains Neutral Diversity across A Wide Range of Species. *PLOS Biology* 13:e1002112. https://doi.org/10.1371/journal.pbio.1002112
36. Charlesworth B, Jensen JD (2022) How Can We Resolve Lewontin’s Paradox? *Genome Biology and Evolution* 14:evac096. https://doi.org/10.1093/gbe/evac096
37. Comeron JM (2014) Background Selection as Baseline for Nucleotide Variation across the Drosophila Genome. *PLoS Genetics* 10:e1004434. https://doi.org/10.1371/journal.pgen.1004434
38. Buffalo V, Coop G (2020) Estimating the genome-wide contribution of selection to temporal allele frequency change. *Proceedings of the National Academy of Sciences* 117:20672-20680. https://doi.org/10.1073/pnas.1919039117
39. Kim BY, Huber CD, Lohmueller KE (2017) Inference of the Distribution of Selection Coefficients for New Nonsynonymous Mutations Using Large Samples. *Genetics* 206:345-361. https://doi.org/10.1534/genetics.116.197145
40. Booker TR (2020) Inferring Parameters of the Distribution of Fitness Effects of New Mutations When Beneficial Mutations Are Strongly Advantageous and Rare. *G3 Genes|Genomes|Genetics* 10:2317-2326. https://doi.org/10.1534/g3.120.401052
41. Tataru P, Mollion M, Glémin S, et al. (2017) Inference of Distribution of Fitness Effects and Proportion of Adaptive Substitutions from Polymorphism Data. *Genetics* 207:1103-1119. https://doi.org/10.1534/genetics.117.300323
42. Eyre-Walker A, Keightley PD (2009) Estimating the Rate of Adaptive Molecular Evolution in the Presence of Slightly Deleterious Mutations and Population Size Change. *Molecular Biology and Evolution* 26:2097-2108. https://doi.org/10.1093/molbev/msp119
43. Messer PW, Petrov DA (2013) Frequent adaptation and the McDonald–Kreitman test. *Proceedings of the National Academy of Sciences* 110:8615-8620. https://doi.org/10.1073/pnas.1220835110
44. Eyre-Walker A (2006) The genomic rate of adaptive evolution. *Trends in Ecology & Evolution* 21:569-575. https://doi.org/10.1016/j.tree.2006.06.015
45. Booker TR, Jackson BC, Keightley PD (2017) Detecting positive selection in the genome. *BMC Biology* 15:98. https://doi.org/10.1186/s12915-017-0434-y
46. Garud NR, Messer PW, Buzbas EO, et al. (2015) Recent Selective Sweeps in North American Drosophila melanogaster Show Signatures of Soft Sweeps. *PLOS Genetics* 11:e1005004. https://doi.org/10.1371/journal.pgen.1005004
47. Kono TJY, Lei L, Shih CH, et al. (2018) Comparative Genomics Approaches Accurately Predict Deleterious Variants in Plants. *G3 Genes|Genomes|Genetics* 8:3321-3329. https://doi.org/10.1534/g3.118.200563
48. Joly-Lopez Z, Platts AE, Gulko B, et al. (2020) An inferred fitness consequence map of the rice genome. *Nature Plants* 6:119-130. https://doi.org/10.1038/s41477-019-0589-3
49. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
50. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
51. Monroe JG, Srikant T, Carbonell-Bejerano P, et al. (2022) Mutation bias reflects natural selection in Arabidopsis thaliana. *Nature* 602:101-105. https://doi.org/10.1038/s41586-021-04269-6
52. Weng ML, Becker C, Hildebrandt J, et al. (2019) Fine-Grained Analysis of Spontaneous Mutation Spectrum and Frequency in Arabidopsis thaliana. *Genetics* 211:703-714. https://doi.org/10.1534/genetics.118.301721
53. Belfield EJ, Ding ZJ, Jamieson FJC, et al. (2018) DNA mismatch repair preferentially protects genes from mutation. *Genome Research* 28:66-74. https://doi.org/10.1101/gr.219303.116
54. Liu H, Zhang J (2022) Is the Mutation Rate Lower in Genomic Regions of Stronger Selective Constraints? *Molecular Biology and Evolution* 39:msac169. https://doi.org/10.1093/molbev/msac169
55. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
56. Exome Aggregation Consortium, Lek M, Karczewski KJ, et al. (2016) Analysis of protein-coding genetic variation in 60,706 humans. *Nature* 536:285-291. https://doi.org/10.1038/nature19057
57. Chen S, Francioli LC, Goodrich JK, et al. (2024) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0
58. Sullivan PF, Meadows JRS, Gazal S, et al. (2023) Leveraging base-pair mammalian constraint to understand genetic variation and human disease. *Science* 380:eabn2937. https://doi.org/10.1126/science.abn2937
59. Christmas MJ, Kaplow IM, Genereux DP, et al. (2023) Evolutionary constraint and innovation across hundreds of placental mammals. *Science* 380:eabn3943. https://doi.org/10.1126/science.abn3943
60. Dukler N, Mughal MR, Ramani R, et al. (2022) Extreme purifying selection against point mutations in the human genome. *Nature Communications* 13:4312. https://doi.org/10.1038/s41467-022-31872-6
61. Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
62. Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
63. Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
64. Levy SF, Blundell JR, Venkataram S, et al. (2015) Quantitative evolutionary dynamics using high-resolution lineage tracking. *Nature* 519:181-186. https://doi.org/10.1038/nature14279
65. Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10:e63910. https://doi.org/10.7554/elife.63910
66. Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128
67. Kong A, Frigge ML, Masson G, et al. (2012) Rate of de novo mutations and the importance of father’s age to disease risk. *Nature* 488:471-475. https://doi.org/10.1038/nature11396
68. Jónsson H, Sulem P, Kehr B, et al. (2017) Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature* 549:519-522. https://doi.org/10.1038/nature24018
69. Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291. https://doi.org/10.1038/s41586-023-05752-y
70. Kimura M (1962) On the probability of fixation of mutant genes in a population. *Genetics* 47:713-719. https://doi.org/10.1093/genetics/47.6.713
71. Kimura M (1983) The Neutral Theory of Molecular Evolution. Cambridge University Press. https://doi.org/10.1017/cbo9780511623486
72. Kimura M, Crow JF (1964) The number of alleles that can be maintained in a finite population. *Genetics* 49:725-738. https://doi.org/10.1093/genetics/49.4.725
73. Kimura M (1969) The number of heterozygous nucleotide sites maintained in a finite population due to steady flux of mutations. *Genetics* 61:893-903. https://doi.org/10.1093/genetics/61.4.893
74. Kimura M (1979) Model of effectively neutral mutations in which selective constraint is incorporated. *Proceedings of the National Academy of Sciences* 76:3440-3444. https://doi.org/10.1073/pnas.76.7.3440
75. Tajima F (1983) Evolutionary relationship of DNA sequences in finite populations. *Genetics* 105:437-460. https://doi.org/10.1093/genetics/105.2.437
76. Watterson GA (1975) On the number of segregating sites in genetical models without recombination. *Theoretical Population Biology* 7:256-276. https://doi.org/10.1016/0040-5809(75)90020-9
77. Nei M, Li WH (1979) Mathematical model for studying genetic variation in terms of restriction endonucleases. *Proceedings of the National Academy of Sciences* 76:5269-5273. https://doi.org/10.1073/pnas.76.10.5269
78. Ohta T (1972) Population size and rate of evolution. *Journal of Molecular Evolution* 1:305-314. https://doi.org/10.1007/bf01653959
79. Ohta T (1992) The Nearly Neutral Theory of Molecular Evolution. *Annual Review of Ecology and Systematics* 23:263-286. https://doi.org/10.1146/annurev.es.23.110192.001403
80. Akashi H, Osada N, Ohta T (2012) Weak Selection and Protein Evolution. *Genetics* 192:15-31. https://doi.org/10.1534/genetics.112.140178
81. Maynard Smith J, Haigh J (1974) The hitch-hiking effect of a favourable gene. *Genetical Research* 23:23-35. https://doi.org/10.1017/s0016672300014634
82. Kaplan NL, Hudson RR, Langley CH (1989) The "hitchhiking effect" revisited. *Genetics* 123:887-899. https://doi.org/10.1093/genetics/123.4.887
83. Charlesworth B, Morgan MT, Charlesworth D (1993) The effect of deleterious mutations on neutral molecular variation. *Genetics* 134:1289-1303. https://doi.org/10.1093/genetics/134.4.1289
84. Nordborg M, Charlesworth B, Charlesworth D (1996) The effect of recombination on background selection. *Genetical Research* 67:159-174. https://doi.org/10.1017/s0016672300033619
85. Gillespie JH (2000) Genetic Drift in an Infinite Population: The Pseudohitchhiking Model. *Genetics* 155:909-919. https://doi.org/10.1093/genetics/155.2.909
86. Gillespie JH (2001) IS THE POPULATION SIZE OF A SPECIES RELEVANT TO ITS EVOLUTION? *Evolution* 55:2161-2169. https://doi.org/10.1111/j.0014-3820.2001.tb00732.x
87. Begun DJ, Aquadro CF (1992) Levels of naturally occurring DNA polymorphism correlate with recombination rates in D. melanogaster. *Nature* 356:519-520. https://doi.org/10.1038/356519a0
88. Charlesworth B (2009) Effective population size and patterns of molecular evolution and variation. *Nature Reviews Genetics* 10:195-205. https://doi.org/10.1038/nrg2526
89. Eyre-Walker A, Woolfit M, Phelps T (2006) The Distribution of Fitness Effects of New Deleterious Amino Acid Mutations in Humans. *Genetics* 173:891-900. https://doi.org/10.1534/genetics.106.057570
90. Keightley PD, Eyre-Walker A (2007) Joint Inference of the Distribution of Fitness Effects of Deleterious Mutations and Population Demography Based on Nucleotide Polymorphism Frequencies. *Genetics* 177:2251-2261. https://doi.org/10.1534/genetics.107.080663
91. Boyko AR, Williamson SH, Indap AR, et al. (2008) Assessing the Evolutionary Impact of Amino Acid Mutations in the Human Genome. *PLoS Genetics* 4:e1000083. https://doi.org/10.1371/journal.pgen.1000083
92. Andolfatto P (2005) Adaptive evolution of non-coding DNA in Drosophila. *Nature* 437:1149-1152. https://doi.org/10.1038/nature04107
93. Sawyer SA, Hartl DL (1992) Population genetics of polymorphism and divergence. *Genetics* 132:1161-1176. https://doi.org/10.1093/genetics/132.4.1161
94. Kryazhimskiy S, Plotkin JB (2008) The Population Genetics of dN/dS. *PLoS Genetics* 4:e1000304. https://doi.org/10.1371/journal.pgen.1000304
95. Mugal CF, Wolf JBW, Kaj I (2014) Why Time Matters: Codon Evolution and the Temporal Dynamics of dN/dS. *Molecular Biology and Evolution* 31:212-231. https://doi.org/10.1093/molbev/mst192
96. Johri P, Charlesworth B, Jensen JD (2020) Toward an Evolutionarily Appropriate Null Model: Jointly Inferring Demography and Purifying Selection. *Genetics* 215:173-192. https://doi.org/10.1534/genetics.119.303002
97. Buffalo V (2021) Quantifying the relationship between genetic diversity and population size suggests natural selection cannot explain Lewontin’s Paradox. *eLife* 10:e67509. https://doi.org/10.7554/eLife.67509
98. Buffalo V, Coop G (2019) The Linked Selection Signature of Rapid Adaptation in Temporal Genomic Data. *Genetics* 213:1007-1045. https://doi.org/10.1534/genetics.119.302581
99. Cutter AD, Payseur BA (2013) Genomic signatures of selection at linked sites: unifying the disparity among species. *Nature Reviews Genetics* 14:262-274. https://doi.org/10.1038/nrg3425
100. Elyashiv E, Sattath S, Hu TT, et al. (2016) A Genomic Map of the Effects of Linked Selection in Drosophila. *PLOS Genetics* 12:e1006130. https://doi.org/10.1371/journal.pgen.1006130
101. Chen J, Glémin S, Lascoux M (2020) From Drift to Draft: How Much Do Beneficial Mutations Actually Contribute to Predictions of Ohta’s Slightly Deleterious Model of Molecular Evolution? *Genetics* 214:1005-1018. https://doi.org/10.1534/genetics.119.302869
102. Slotte T, Foxe JP, Hazzouri KM, et al. (2010) Genome-Wide Evidence for Efficient Positive and Purifying Selection in Capsella grandiflora, a Plant Species with a Large Effective Population Size. *Molecular Biology and Evolution* 27:1813-1821. https://doi.org/10.1093/molbev/msq062
103. Wang X, Ingvarsson PK (2023) Quantifying adaptive evolution and the effects of natural selection across the Norway spruce genome. *Molecular Ecology* 32:5288-5304. https://doi.org/10.1111/mec.17106
104. Haudry A, Platts AE, Vello E, et al. (2013) An atlas of over 90,000 conserved noncoding sequences provides insight into crucifer regulatory regions. *Nature Genetics* 45:891-898. https://doi.org/10.1038/ng.2684
105. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
106. Williamson SH, Hernandez R, Fledel-Alon A, et al. (2005) Simultaneous inference of selection and population growth from patterns of variation in the human genome. *Proceedings of the National Academy of Sciences* 102:7882-7887. https://doi.org/10.1073/pnas.0502300102
107. Fu YX, Li WH (1993) Statistical tests of neutrality of mutations. *Genetics* 133:693-709. https://doi.org/10.1093/genetics/133.3.693
108. Lewontin RC, Krakauer J (1973) Distribution of gene frequency as a test of the theory of the selective neutrality of polymorphisms. *Genetics* 74:175-195. https://doi.org/10.1093/genetics/74.1.175
109. Strasburg JL, Kane NC, Raduski AR, et al. (2011) Effective Population Size Is Positively Correlated with Levels of Adaptive Divergence among Annual Sunflowers. *Molecular Biology and Evolution* 28:1569-1580. https://doi.org/10.1093/molbev/msq270
110. Stoletzki N, Eyre-Walker A (2011) Estimation of the Neutrality Index. *Molecular Biology and Evolution* 28:63-70. https://doi.org/10.1093/molbev/msq249
