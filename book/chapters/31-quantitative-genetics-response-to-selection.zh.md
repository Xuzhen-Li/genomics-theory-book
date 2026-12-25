# 第 31 章 数量遗传学与选择响应

**地位：自然选择进化部分验证（现代证据 [33, 35, 48, 57]）；Price 方程作为进化变化的一般分解已验证（数学恒等式）（现代证据 [8, 10, 11]）；多元选择响应与数量遗传学作为短期数学框架部分验证，作为长期进化轨迹部分验证（现代证据 [23, 27, 45, 52]）。**

本仓库相关条目：[price-equation](../../theories/price-equation/THEORY.md)、[multivariate-response-breeder-equation](../../theories/multivariate-response-breeder-equation/THEORY.md)。

## 31.1 内容与历史

### 31.1.1 理论的陈述

1858 年，Charles Darwin 与 Alfred Russel Wallace 共同提出自然选择进化论 [1]。1859 年，Darwin 对这一理论作了完整阐述 [2]。群体内个体性状存在变异，部分变异可以遗传，个体的存活与繁殖表现各有差异 [1, 2]。凡利于存活或繁殖的可遗传变异，都会在世代更替中逐渐普及，带动群体演化并引发分化 [1, 2]。Darwin 将自然选择与驯化物种的人工选择相类比，指出两者都会推动群体均值移动 [2]。

### 31.1.2 历史与关键论文

1918 年，R. A. Fisher 调和了生物统计学派与孟德尔遗传。他引入方差，将变异拆解为不同的成因分量 [7]。此后，Sewall Wright 与 Fisher 将遗传力界定为无量纲群体参数，Jay Lush 进而将其应用于家畜育种 [16, 20]。

1970 年，George R. Price 将性状均值的变化拆分为适合度–性状协方差与亲代–子代差异 [5]。1972 年，他把这一分解用于剖析 Fisher 基本定理（见第 13 章；孟德尔遗传见第 1 章），阐明该定理刻画的是由选择引起的部分适合度变化 [6]。这一思路也成为亲缘选择与群体选择的基础 [8]。

1979 年，Russell Lande 将多元单代响应表示为加性遗传方差–协方差矩阵与选择梯度向量的乘积 [3]。1983 年，Lande 与 Stevan J. Arnold 借多元回归区分了直接选择与间接选择 [4]。

## 31.2 预测

### 31.2.1 Price 方程：对变化的精确分解

自然选择作用下，提高存活或繁殖的可遗传性状，其群体均值会在世代间发生移动 [1, 2]。Price 将这一单代变化写成了精确的数学形式 [5]。设 z 为性状值，w 为绝对适合度，w̄ 为祖先平均适合度，Δz 为子代–亲代性状差异，则有

Δz̄ = Cov(w, z)/w̄ + E(wΔz)/w̄

式中，Cov(w, z)/w̄ 是相对适合度（w/w̄）与性状值的协方差，对应选择项；E(wΔz)/w̄ 是经适合度加权的亲代–子代差异，对应传递偏差，涵盖突变、重组或环境变化 [5, 6]。当 E(wΔz) = 0 时，Δz̄ 即等于 Cov(w, z)/w̄ [5]。Queller 将 Price 方程视作进化最基本的定理，并从中推导出 Fisher 的平均超额方程、Robertson 第二定理（secondary theorem）、育种家方程与 Fisher 基本定理 [11]。Frank 则指出，选择与传递偏差的比值为多层次选择等诸多问题提供了统一框架 [10]。

![图 31.1](../figures/ch31/fig31_1_price_equation_partition.png)

**图 31.1. Price 方程对进化变化的分解。** 两幅子图组成的示意图，将性状均值的单代变化（Δz̄）分解为选择项（Cov(w, z)/w̄，由繁殖成功率的差异驱动）和传递项（E(wΔz)/w̄，由突变、重组或环境变化等非零亲代–子代偏差驱动）。 本书绘制的示意图（图中文字为英文）；由 [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py) 生成。
数据来源：概念模型，据 Price（1970）与 Price（1972）。

### 31.2.2 育种家方程与 Lande 的多元响应

Lande 方程用于预测 m 个相关性状的单代响应 [3]。设表型均值为 z̄，m × m 加性遗传矩阵为 G，选择梯度为 β，则有：

Δz̄ = Gβ

式中 β = P⁻¹s，P 为表型矩阵，s 为选择差 [3, 4]。G 的非对角线元素既会加速或减缓进化，也会令响应偏离 β 的方向；即便某性状满足 βᵢ = 0，仍可通过遗传相关随之进化 [3, 4]。Lande 与 Arnold 随后加入二次梯度（γ），用以刻画稳定化选择、分裂选择与相关选择 [4]。

Barton、Etheridge 与 Véber 证明，当加性位点数 M → ∞ 时，家系内遗传值服从正态分布，其方差与祖先性状无关，误差阶为 1∕M；模拟结果表明，部分情形下的收敛速度可快至 1∕M [21]。对于可进化性的跨性状比较，Houle 指出狭义遗传力几乎总是不合适的度量，转而提出经均值标准化的加性遗传变异系数；在 842 项估计中，适合度相关性状同时表现出更高的加性遗传变异性与非遗传变异性 [12]。Hansen 与 Houle 从 Lande 方程导出多元可进化性与条件可进化性 [13]。Lande 的连锁位点模型（*Drosophila*、玉米、小鼠）推断，稳定化选择下突变仍可维持大量变异 [17]；Turelli 则指出平衡方差取决于突变率、效应大小与选择强度，认为 Lande 的假说未被推翻，但其有效性只能靠更多数据与数学分析来判定 [18]。

![图 31.2](../figures/ch31/fig31_2_g_matrix_deflection.png)

**图 31.2. 双性状进化中的直接选择梯度与遗传协方差偏转。** 二维性状空间示意图，展示加性遗传方差–协方差椭圆（G）、定向选择梯度向量（β）以及由此产生的单代响应向量（Δz̄ = Gβ），说明强烈的正或负遗传协方差如何使进化轨迹偏离 β。 本书绘制的示意图（图中文字为英文）；由 [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py) 生成。
数据来源：概念模型，据 Lande（1979）与 Lande 和 Arnold（1983）。

![图 31.5](../figures/ch31/fig31_5_g_matrix_response_deflection_concept.png)

**图 31.5. 多元选择响应：G 矩阵与进化偏转。** (a) 二维性状空间（z₁, z₂）中的 Lande 多元育种家方程 Δz̄ = Gβ [3, 4]。加性遗传方差–协方差矩阵（G，青绿色椭圆）的长轴对应加性遗传方差最大的方向，即遗传最小阻力线（g_max）；当选择梯度（β，珊瑚红箭头）偏离 g_max 时，性状间遗传协方差会使进化响应向量（Δz̄，深蓝箭头）向 g_max 偏转角度 θ。(b) 受约束与无约束响应的对比 [3, 4]。强遗传协方差与选择方向不一致时，进化响应慢且偏转明显（上）；当选择与 g_max 一致或性状相互独立（近似圆形 G 矩阵）时，群体沿选择方向快速响应（下）。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[3, 4]。

### 31.2.3 G 矩阵与沿最小阻力线的进化

G 矩阵的几何构型刻画了多元加性遗传方差，并能令进化方向产生偏向 [28]。Schluter 考察了沿遗传最小阻力线的适应性辐射 [22]。Walsh 与 Blows 提出，从多元几何视角出发，显著的多元约束恰好调和了丰富的单性状变异与强烈选择之间的矛盾 [25]。

实证结果对此并不一致。将观测到的 G 与零协方差 G 对比，Agrawal 与 Stinchcombe 发现遗传协方差并无约束适应的净趋势，约束与促进效应大致相抵，但数据的异质性限制了结论的确定性 [26]。Bolstad 等在 24 个 *Dalechampia scandens* 群体的花部形态中却检出明显约束，整合性状中表现更明显，尽管测得的可进化性相对于简单约束仍显过大 [29]。Houle 等分析了超过 50,000 只果蝇科（Drosophilid）翅样本，发现突变变异、现存变异与 4000 万年的分化呈强烈正相关，但相对于可用变异而言进化速率极低，直接对简单约束构成了挑战 [30]。

## 31.3 支持证据

### 31.3.1 作物和家畜对人工选择的响应

驯化与育种记录提供了直接证据。Darwin 与 Wallace 广泛汇集了自然史、形态学、生物地理学与驯化物种的资料，Darwin 尤其强调人工选择带来的一致性变化 [1, 2]。现代动物育种证实了持续快速的遗传变化（常伴有适合度效应），也表明数量性状普遍高度多基因，可用无穷小模型充分刻画 [15]。基因组选择更将部分主要家畜物种的遗传进展提高了一倍以上 [66]。在玉米（*Zea mays*）中，伊利诺伊长期选择实验历经 103 个周期，培育出九个籽粒蛋白质和油分含量极端的相关群体 [54]。

### 31.3.2 野生群体中的选择梯度（Lande–Arnold 回归）

Lande 率先将 Δz̄ = Gβ 应用于哺乳动物脑–体异速生长 [3]。随后，Lande 与 Arnold 在自然界中将直接梯度（β、γ）从选择差（s）中区分开来 [4]。Kingsolver 等整合 63 项研究（62 个物种，>2,500 项估计，>80% 为形态性状），发现 |β|（中位数 0.16）与 |γ|（中位数 0.10，关于 0 对称）均呈指数分布 [33]。Hoekstra 等观察到大多数估计满足 |β| < 0.15，且在数月和数年的尺度上，性选择强于生存选择 [34]。时间维度上，Siepielski、DiBattista 与 Carlson（89 项研究，5,519 个时间重复）报告了显著的年际变异与频繁的方向逆转 [35]；不过 Morrissey 与 Hadfield 计入抽样误差后发现，定向选择具有显著的恒定性 [37]。空间维度上（60 项研究，3,937 项估计），选择差异主要落在强度大小 [36]。Kingsolver 与 Diamond（143 项研究，>4,600 项估计）也少见证据表明权衡或方向波动在多数系统中强烈削弱了定向选择，尽管相关选择常会削弱对体型的选择 [38]。

### 31.3.3 长期系谱与重复选择系

跨越数十年的个体追踪研究，使估算终身适合度与串联代际系谱成为可能 [46]。借助动物模型，遗传方差得以与环境方差分离 [44, 45]。在野生马鹿（*Cervus elaphus*）中，Kruuk 等未发现总适合度具显著遗传力的证据，部分原因在于寿命的环境方差较大 [47]。但在 19 个野生鸟类与哺乳动物群体中，Bonnet 等测得相对适合度普遍拥有可观的加性遗传方差，平均达到先前估计的两倍，足以影响群体动态 [52]。对达尔文地雀（*Geospiza fortis*、*G. scandens*；1972–2001）的追踪则显示，短期进化虽可预测，受环境波动与罕见杂交影响，30 年尺度的进化却难以预测 [48]。

实验室重复选择系可直接检验选择响应。在 *Drosophila melanogaster* 中，连续 55 代选择翅尖高度，小（40）、中（200）和大（1,000）三种群体品系分别获得 8.6 ± 1.8、15.1 ± 1.3 和 19.8 ± 1.5 mils 的响应 [55]；超过 600 代的加速发育选择通过不完全或软选择清扫，使发育速度加快了 ∼20% [56]。在 *Drosophila simulans* 的 10 个重复群体中，热适应涉及 99 个受选等位基因（平均 s = 0.059），它们在不同重复子集中各自升频，印证了多基因冗余 [57]。

![图 31.3](../figures/ch31/published/barghi2019_fig2.jpg)

**图 31.3.** 进化重复群体中的适应响应与表型趋同。(A) 祖先群体与进化重复群体中雌性和雄性的甘油三酯含量，(B) 静息代谢率（CO2 排放量）；(C) 10 个进化重复群体各自雌性的甘油三酯含量和 (D) 静息代谢率，并与祖先群体比较（深卡其色条带：祖先群体最小二乘均值的 95% 置信区间）。柱表示最小二乘均值，误差棒表示 95% 置信区间。原样转载自 Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128, Figure 2. https://doi.org/10.1371/journal.pbio.3000128。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 31.4 反面证据与难点

### 31.4.1 G 矩阵跨代不稳定

G 矩阵在世代间很难保持静止。Lande 方程要求多元正态性、弱选择或恒定选择以及稳定的 G，但有限群体大小、强选择、连锁不平衡与等位基因频率变化都会改变 G [3, 4]。Arnold 等在 2008 年指出，学界尚未推导出将 G 的稳定性与选择、群体大小、迁移及遗传结构相衔接的方程 [23]。Roff 则认为单凭漂变即可按比例改变 G，且一项综述无法排除漂变是 G 变异的主要来源 [24]。

野外长期数据也显示 G 矩阵并不稳定。在长达 25 年的追踪中（白领姬鹟 *Ficedula albicollis* 近 7,000 次繁殖记录），Björklund、Husby 与 Gustafsson 发现 G 发生了显著且不可预测的变化 [27]。Merilä、Sheldon 与 Kruuk 借停滞悖论概括了这一现象：野生群体虽兼具遗传力与强选择，却鲜少表现出预期的微进化 [32]。放眼宏观尺度，Uyeda 等汇总超过 8,000 项脊椎动物体型测量，观察到有界波动（<1 Myr）以及罕见的爆发（1–360 Myr）[31]。

![图 31.4](../figures/ch31/fig31_4_predicted_vs_observed_response.png)

**图 31.4. 实证系统中多元选择响应的预测值与观测值对比。** 比较多个相关性状上观测到的表型变化与 Δz̄ = Gβ 的预测值，突出短期响应的一致性以及由环境协方差或 G 矩阵变化引起的差异。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py) 生成。
数据来源：[需补引: 含 G 矩阵、选择梯度和多性状观测响应估计的公开经验数据集]。

### 31.4.2 遗漏性状与环境协方差使选择梯度产生偏差

野外估算的 β 往往带有偏差。只要被遗漏的相关性状影响适合度，或环境协方差在缺乏遗传响应时制造出表观选择，β 估计就会失真 [4, 40]。在圣基尔达（St Kilda）索艾羊（*Ovis aries*）中，Ozgul 等证实 25 年间的体型下降主要反映受气候调节的密度依赖性，进化贡献很小 [49]；Wilson 等则发现，严酷环境将强烈的出生体重选择与较低的遗传方差耦合在一起，进而限制了微进化 [50]。

针对野生群体的观察性研究，Morrissey、Kruuk 与 Wilson 警告育种家方程的因果假设极易被违背，建议改用 Robertson–Price 恒等式 [42]。Morrissey 又进一步区分了直接梯度与扩展梯度 [41]。统计实操中的失误同样常见：Stinchcombe 等核查 33 篇 *Evolution* 论文（2002–2007），发现有 ≥78% 的文章在求取 γ 时漏掉了将二次回归系数乘以 2 [39]。Hadfield 等则证明，使用最佳线性无偏预测（BLUP）的点估计常会令进化变化检验产生偏差，先前报告的索艾羊与大山雀（*Parus major*）进化趋势实则缺乏支持 [43]。

### 31.4.3 Price 方程是恒等式，而不是动力学模型

Price 方程是一条精确的核算恒等式，本身并非动力学完备的模型 [5, 6]。它对任意祖先–后代映射无条件成立，不对遗传机制或交配方式作任何假设，因此多代预测仍须借助关于 Cov(w, z) 和 E(wΔz) 的外部模型 [5, 6]。Ewens 认为，Fisher 基本定理在数学上固然精确，但在多位点系统中若平均适合度下降，其生物学价值偏低 [9]。Queller 亦指出，该定理是以精确性换取简洁 [11]。

## 31.5 地位与理由

### 31.5.1 地位标签及其理由

**自然选择进化：部分验证（现代证据 [33, 35, 48, 57]）。** Darwin 与 Wallace 的奠基论述 [1, 2]、野生选择综合分析 [33, 35]、达尔文地雀追踪 [48] 与实验进化 [57] 均提供了扎实支撑。不过，选择动力学随情境与遗传结构而变。这一理论因此仍维持部分验证。

**Price 方程作为进化变化的一般分解：已验证（数学恒等式）（现代证据 [8, 10, 11]）。** Price 建立了 Δz̄ 的代数分解 [5, 6]。现代理论也证实了它的统一作用 [8, 10, 11]。因它本身并非动力学模型，故定为已验证（数学恒等式）。

**多元选择响应与数量遗传学：作为短期数学框架部分验证；作为长期进化轨迹部分验证（现代证据 [23, 27, 45, 52]）。** Lande [3]、Lande 与 Arnold [4] 及野生适合度方差研究 [45, 52] 均支持其短期应用；长期外推则依赖难以核实的 G 稳定性与环境协方差假设 [3, 4, 23, 27, 32, 37]。两者因此均维持部分验证。

### 31.5.2 什么结果会改变判断

上述评级可随新证据调整。若要将长期多元预测由部分验证升格为已验证，不仅要有重复的多代野生研究证明观测轨迹在数十至数百代内吻合 Δz̄ = Gβ，还须有解析理论预测 G 在有限群体大小、选择与迁移下如何进化 [23, 27]。相反，若在排除环境协方差、遗漏性状与估计不确定性的对照研究中，观测结果持续偏离单代预测，短期框架便会遭到削弱 [32, 42, 43]。

## 31.6 植物、作物与葡萄

### 31.6.1 基因组选择与多性状育种指数

驯化植物支撑了 Darwin 关于定向选择改变可遗传性状的论点 [2]，也将农业育种与第 10 章讨论的驯化代价联系起来。Hazel 建立了多性状选择指数 [60]。转向标记辅助选择后，Bernardo 指出，已定位 QTL 的成功应用远少于文献报告的关联，且复杂性状的 QTL 效应估计常不一致 [65]。Meuwissen、Hayes 与 Goddard 提出全基因组标记预测，在模拟中取得 0.73（BLUP）与 0.85（贝叶斯）的准确度，而仅用最大最小二乘效应时仅为 0.32 [61]。Heffner、Sorrells 与 Jannink 概述了作物基因组选择 [62]；后续综述既肯定了玉米中切实的遗传进展，也指明了基因型与环境互作及非加性效应带来的挑战 [63, 64]。

### 31.6.2 葡萄性状的遗传力与遗传相关

葡萄（*Vitis vinifera* L.）是童期较长的多年生植物 [72, 74]。Nicolas 等分析了法国 Vassal 群体中的 279 个品种，发现连锁不平衡在 9–458 kb 范围内达到 0.2，且广义遗传力 >0.7 时对解释 >10% 方差的位点具有检测效能 [72]。在 127 个性状与 63k 个 SNP 的分析中，Flutre 等检出 489 个可靠 QTL，50% 变量的预测准确度 >0.42 [68]。

针对花青素，Fournier-Level 等在 Syrah × Grenache 中定位到一个解释高达 62% 变异的 QTL，并在 141 个品种里发现，三个 *VvMybA* 基因的五个多态性即可解释 84% 的变异 [71]。Duchêne 等在 120 个 Riesling × Gewurztraminer 后代中检出六个物候 QTL（萌芽、开花、转色），其中 *VvFT* 与一个类 *CONSTANS* 基因位于开花 QTL 区间内 [70]。Costantini 等在 163 个鲜食葡萄 F1 后代中定位了成熟期、果粒大小与种子 QTL，同时记录到无核性与果实大小呈负相关 [73]。跨群体预测十个杂交组合（15 个性状）的平均预测能力为 0.6（杂交组合均值）和 0.26（组合内）[67]。在 64 个杂交种中，*V. vinifera* 祖先成分比例跨度为 11%–76% [69]。将基因组选择与多倍体化结合的方案也已提出 [74]。

## 31.7 用公开数据检验

### 31.7.1 数据

检验数量遗传学预测需同时具备匹配的表型、适合度组分与亲缘关系（系谱或标记）[3, 4, 53]。UK Biobank 公开了约 500,000 人的全基因组基因型与表型数据 [111]。在列出具体名称之前，公开的系谱或同质园数据集仍有待查明 [需补引: 用于估计 G 矩阵和选择梯度的公开系谱或同质园数据集]。

### 31.7.2 工具

利用系谱或基因组亲缘关系的动物模型可估计 G 矩阵与方差组分 [44, 51, 53, 98]。在索艾羊中，37,037 个 SNP 给出的遗传力与系谱结果相符，且标准误更低 [53]。常用软件包括 `MCMCglmm` [103]、`lme4` [105]、`sommer` [106]、`BGLR` [107]、`rrBLUP` [108]、`GCTA` [104] 与 LD Score 回归 [109]。

### 31.7.3 分析

选择梯度（β、γ）经 Lande–Arnold 回归计算，二次系数须乘以 2 [4, 39]。G 矩阵多在贝叶斯框架下借助随机斜率法（random skewers）、共同子空间分析与四阶协方差张量进行比较 [28]，同时避免用 BLUP 点估计检验趋势 [43]。基因组尺度的多基因选择检验则利用全基因组关联研究（GWAS）汇总统计量、重测序、古 DNA 或同质园数据，涵盖过度离散检验 [82]、单例密度分数 [85]、古代时间序列 [86]、亲缘关系矩阵检验 [87] 与溯祖树 [89]，并须控制群体分层 [83, 84, 109]（第 8、9、30 章）。

### 31.7.4 什么结果会推翻这一框架

若在准确测定 G、β 与环境效应的前提下，观测到的单代变化仍系统性偏离 Gβ，多元育种家方程（Δz̄ = Gβ）便会失效 [3, 4]。Price 方程作为恒等式无法被证伪。只有当非零的 E(wΔz)/w̄ 遭忽略时，它才会被误用 [5, 6]。

## 31.8 近年新发现（2015–2026）

### 31.8.1 基因组预测与多基因分数：SNP 尺度上的数量遗传学

全基因组关联研究（GWAS）与基因组预测已将数量遗传学推向数百万单核苷酸多态性（SNP）的尺度 [76]。家畜育种与人类遗传学由此共用同一套框架。Wray 等指出，家畜基因组估计育种值与人类多基因风险评分（PRS）共享相同的数量遗传学概念；主要差别在于群体结构：家畜有效群体较小、家系较大，导致连锁不平衡更长且亲缘关系更密，人类样本则通常为无亲缘关系个体 [75]。Yang 等用 GREML-LDMS 分析了 44,126 名无亲缘关系个体的 ∼1700 万个填补变异，估计其可解释人类身高 56%（s.e. = 2.3%）和体重指数（BMI）27%（s.e. = 2.5%）的表型方差，认为缺失遗传力很小 [77]。

Yengo 等分析了 540 万不同祖先成分的个体，在 7,209 个不重叠基因组区段（约占基因组的 21%）中鉴定出 12,111 个与身高独立关联的 SNP，解释了几乎所有基于常见 SNP 的遗传力 [78]。样本外检验中，这 12,111 个 SNP 在欧洲祖先成分群体中解释 40% 的方差（HapMap 3 SNP 为 45%），但在其他祖先成分群体中，尽管效应大小相似，却仅解释 10–20%（14–24%）[78]。这种跨群体衰减随即引发临床顾虑。Martin 等表明，受以欧洲为中心的 GWAS 偏差影响，当前 PRS 在欧洲祖先成分个体中的准确度高出数倍，存在加剧临床健康不平等的风险 [79]。在 UK Biobank 内（九个祖先成分组，245 个性状），Privé 等证实预测准确度早在欧洲祖先成分内部便已滑落，并在全球范围内随遗传距离增大而持续降低 [80]。

### 31.8.2 对多基因性状选择的基因组估计

2014 年，Berg 与 Coop 将 GWAS 效应大小同跨群体等位基因频率相结合，提出检测多基因适应的群体遗传学检验 [82]。随后多项研究报告了人类身高的近期选择，包括在 230 名古代西欧亚人群（公元前 6500–300 年）中检出的两次选择事件 [86]，以及在超过 3,000 份基因组中借助单例密度分数发现的跨越 ∼100 代（2,000–3,000 年）的变化 [85]。但随后的复核动摇了这一结论。Sohail 等与 Berg 等改用人群更为同质的 UK Biobank 替代 GIANT 荟萃分析重复欧洲身高检验，先前信号大幅减弱甚至消失，表明纳入次显著 SNP 的多基因分数对未校正的群体分层高度敏感 [83, 84]。

Edge 与 Coop 借助溯祖树重建了历史多基因分数轨迹 [89]。Josephs 等则结合玉米基因组数据与同质园性状，提出了条件亲缘关系矩阵检验 [87]。Yair 与 Coop 从理论上证明，围绕共同最适值的稳定化选择会耗竭共享 GWAS 位点上的方差，拉低可移植性，且多基因分数可能大幅高估群体间的遗传差异 [88]。在 28 个 UK Biobank 性状（N = 126,752）中，Zeng 等在 23 个性状里检出与负选择一致的显著信号，平均 6% 的 SNP 具有非零效应并解释 22% 的方差 [90]。*D. simulans* 实验进化研究与 Barghi、Hermisson 和 Schlötterer 的适应性结构框架共同强调，位点间的异质性与重复间的非平行性正是多基因适应的标志 [57, 59]。

### 31.8.3 上位性及其在性状方差中的份额

在实测群体中，加性方差常占主导。2008 年，Hill、Goddard 与 Visscher 综合实证与理论得出结论：即便基因间存在互作，加性方差通常仍占总遗传方差一半以上，甚至常接近 100% [19]。在 6,715 名无亲缘关系欧裔美国人的 79 个性状中，Zhu 等测得平均显性方差为 0.03，加性方差为 0.15，且在 11,965 名个体中未能复现显著显性方差 [95]。在 254,679 名无亲缘关系 UK Biobank 个体（110 万个 SNP）的 70 个性状中，Hivert 等测得平均加性方差为 0.208，显性方差可忽略不计（0.001），平均加性–加性上位方差为 0.055，但因抽样方差较大而与零无显著差异；他们据此判断，精确估计上位性需借助数百万无亲缘关系个体 [92]。

这一结论随即引发了方法学争论。Huang 与 Mackay 表明，换用其他遗传效应参数化方式同样能捕获大部分遗传方差，因而方差组分无法反推底层遗传结构 [93]。在大型酵母杂交群体中，Forsberg 等鉴定出赋能互作网络（capacitating interaction networks），其中个体的加性方差强烈依赖互作等位基因的频率，纳入互作也常能改善表型建模 [94]。稀有变异的贡献同样存在分歧：对 25,465 名无亲缘关系欧洲祖先成分个体的全基因组测序给出，身高遗传力为 0.68（s.e. = 0.10），BMI 为 0.30（s.e. = 0.10），提示低 LD 区域的稀有变异是缺失遗传力的一个主要来源 [81]；但 394,783 份 UK Biobank 外显子组显示，在 22 个性状中，稀有编码变异负荷平均仅解释 1.3%（s.e. = 0.03%）的方差 [96]。

## 31.9 常见错误

实证研究中常出现几类概念误用。研究者常把 Price 方程当作动力学预测定律，忽略了它只是需要外接传递模型的单代恒等式 [5, 6]。混淆选择差（s）与选择梯度（β），或直接由相关变化反推直接选择，同样屡见不鲜 [4]。另一类误区在于假定 G 矩阵长期恒定，或以为单性状高遗传力在遭遇相反遗传协方差时仍能保障快速进化 [3, 4, 27]。

野外分析与统计估算同样易生偏差。若未排查遗漏性状与环境协方差，便径直把育种家方程套用于野外观察性研究，所得推论往往不可靠 [40, 42]。跨性状衡量可进化性时，直接比较狭义遗传力并不恰当，应当采用经均值标准化的加性遗传方差 [12, 14]。此外，计算 γ 时漏掉将二次回归系数乘以 2 [39]，或在忽略不确定性与漂变的情况下用 BLUP 点估计检验进化趋势 [43]，均会使检验结果失真。

## 31.10 未解决的问题

### 31.10.1 G 是否能在长时间尺度上被预测地进化？

G 矩阵在数百至数千代内有多稳定，宏观进化分化多大程度上反映遗传约束、又多大程度上源于适应性景观移动，目前尚无定论 [3, 23]。截至 2008 年，仍无解析理论将 G 的稳定性与选择、群体大小、迁移和遗传结构联系起来 [23]。实证结果彼此冲突。白领姬鹟的 G 矩阵在 25 年内发生了不可预测的变化 [27]，突变变异与现存变异却预测了果蝇科翅 4000 万年的分化 [30]，脊椎动物体型数据则呈现出有界的短期波动 [31]。可进化性本身究竟由选择塑造，还是进化的副产物，至今仍悬而未决 [97]。解答此题需结合长期比较 G 估计与已知选择历史 [23, 28]。

### 31.10.2 稀有变异和上位性对选择响应有多大贡献？

异交群体中，加性方差主导了估计的遗传方差 [19, 92]。但稀有变异与上位性对多代选择响应的贡献仍不确定。低 LD 区域的稀有变异被提示为缺失遗传力的一个主要来源 [81]，稀有编码变异负荷平均却仅解释 1.3% 的方差 [96]。人类 GWAS 中的统计上位方差即便在 254,679 名个体中也与零无法区分 [92]；酵母杂交群体却表明，互作等位基因频率会改变个体的加性效应 [94]，模式生物综述亦认为上位性创造了隐藏变异 [91]。厘清两者的贡献，需要在数百万个体或重复杂交中开展多代基因组追踪 [92, 94]。

### 31.10.3 选择响应在多世代之后还能预测吗？

如达尔文地雀所示，短期进化可根据选择与遗传加以预测 [48]。时间跨度拉长后，环境波动会改变选择 [48]，G 矩阵发生不可预测的变化 [27]，许多野生群体也持续处于停滞状态 [32]。即使身处恒定环境，大肠杆菌（*Escherichia coli*）的适合度增长在上位性与克隆干扰下历经 50,000 代仍无趋平迹象 [58]。植物体系则另有变数。植物体细胞突变可能传递给配子，但其速率、选择效应与命运仍知之甚少 [110]，因而克隆繁殖、体细胞变异和长寿命如何改写 Price 方程中的选择项与传递项依然悬而未决 [5] [需补引: 克隆繁殖或多年生植物中 G 矩阵或选择响应的估计]。界定可预测性的时间边界，需要同步追踪表型、环境与基因组的重复长期研究 [48, 57]。

### 31.10.4 野外的选择梯度能否与具体基因对应起来？

在野生群体中，将环境协方差和遗漏性状与直接选择梯度分离开来依然棘手 [4, 42]。野外 GWAS 虽能在自然界定位性状相关区域，却面临空间与时间群体结构的挑战 [101]。Rockman 认为，易于发现的大效应数量性状核苷酸，可能无法代表通常驱动进化的小效应多基因 [99]；Barrett 与 Hoekstra 也警告，在未于基因组背景下检验适合度后果之前，切勿将位点标记为适应性的 [100]。从头发生的 *Agouti* 突变曾驱动鹿鼠毛色快速适应 [102]。但大多数适应性性状仍属多基因控制 [57]。弥合这一差距，需要将野外基因组数量遗传学 [98] 与单个等位基因的实验适合度检验 [100] 结合起来。

## 补充图（开放来源）

以下插图均取自开放获取论文、Wikimedia Commons 与公有领域来源。每条图注均标明了出处与许可。

![图 31.6](../figures/external/P_alfred_russel_wallace_bhl.jpg)

**图 31.6.** 阿尔弗雷德·拉塞尔·华莱士（Alfred Russel Wallace），与达尔文同时提出自然选择学说。 出自 Wallace 书信与回忆录，Biodiversity Heritage Library。来源：Wikimedia Commons。许可：公有领域。

![图 31.7](../figures/external/wang2026_fig2_pgs_portability.png)

**图 31.7.** 多基因评分跨群体可移植性随与 GWAS 样本遗传距离的变化，按身高、体重和白细胞计数分别显示。 原样转载自 Wang JY, Lin N, Zietz M 等 (2026) Three open questions in polygenic score portability. *Nature Communications* 17:942, Fig. 2. https://doi.org/10.1038/s41467-026-68565-3。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Darwin C, Wallace AR (1858) On the tendency of species to form varieties; and on the perpetuation of varieties and species by natural means of selection. *Journal of the Proceedings of the Linnean Society of London. Zoology* 3:45-62. https://doi.org/10.1111/j.1096-3642.1858.tb02500.x

[2] Darwin C (1859) *On the Origin of Species by Means of Natural Selection*. John Murray, London. https://doi.org/10.5962/bhl.title.68064

[3] Lande R (1979) Quantitative Genetic Analysis of Multivariate Evolution, Applied to Brain: Body Size Allometry. *Evolution* 33:402-416. https://doi.org/10.2307/2407630

[4] Lande R, Arnold SJ (1983) The Measurement of Selection on Correlated Characters. *Evolution* 37:1210-1226. https://doi.org/10.2307/2408842

[5] Price GR (1970) Selection and Covariance. *Nature* 227:520-521. https://doi.org/10.1038/227520a0

[6] Price GR (1972) Fisher's ‘fundamental theorem’ made clear. *Annals of Human Genetics* 36:129-140. https://doi.org/10.1111/j.1469-1809.1972.tb00764.x

[7] Fisher RA (1918) XV.—The Correlation between Relatives on the Supposition of Mendelian Inheritance. *Transactions of the Royal Society of Edinburgh* 52:399-433. https://doi.org/10.1017/s0080456800012163

[8] Frank SA (1995) George Price’s contributions to evolutionary genetics. *Journal of Theoretical Biology* 175:373-388. https://doi.org/10.1006/jtbi.1995.0148

[9] Ewens WJ (1989) An interpretation and proof of the fundamental theorem of natural selection. *Theoretical Population Biology* 36:167-180. https://doi.org/10.1016/0040-5809(89)90028-2

[10] Frank SA (2012) Natural selection. III. Selection versus transmission and the levels of selection. *Journal of Evolutionary Biology* 25:227-243. https://doi.org/10.1111/j.1420-9101.2011.02431.x

[11] Queller DC (2017) Fundamental Theorems of Evolution. *The American Naturalist* 189:345-353. https://doi.org/10.1086/690937

[12] Houle D (1992) Comparing evolvability and variability of quantitative traits. *Genetics* 130:195-204. https://doi.org/10.1093/genetics/130.1.195

[13] Hansen TF, Houle D (2008) Measuring and comparing evolvability and constraint in multivariate characters. *Journal of Evolutionary Biology* 21:1201-1219. https://doi.org/10.1111/j.1420-9101.2008.01573.x

[14] Hansen TF, Pélabon C, Houle D (2011) Heritability is not Evolvability. *Evolutionary Biology* 38:258-277. https://doi.org/10.1007/s11692-011-9127-6

[15] Hill WG, Kirkpatrick M (2010) What Animal Breeding Has Taught Us about Evolution. *Annual Review of Ecology, Evolution, and Systematics* 41:1-19. https://doi.org/10.1146/annurev-ecolsys-102209-144728

[16] Hill WG (2014) Applications of Population Genetics to Animal Breeding, from Wright, Fisher and Lush to Genomic Prediction. *Genetics* 196:1-16. https://doi.org/10.1534/genetics.112.147850

[17] Lande R (1975) The maintenance of genetic variability by mutation in a polygenic character with linked loci. *Genetical Research* 26:221-235. https://doi.org/10.1017/s0016672300016037

[18] Turelli M (1984) Heritable genetic variation via mutation-selection balance: Lerch's zeta meets the abdominal bristle. *Theoretical Population Biology* 25:138-193. https://doi.org/10.1016/0040-5809(84)90017-0

[19] Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008

[20] Visscher PM, Hill WG, Wray NR (2008) Heritability in the genomics era — concepts and misconceptions. *Nature Reviews Genetics* 9:255-266. https://doi.org/10.1038/nrg2322

[21] Barton NH, Etheridge AM, Véber A (2017) The infinitesimal model: Definition, derivation, and implications. *Theoretical Population Biology* 118:50-73. https://doi.org/10.1016/j.tpb.2017.06.001

[22] Schluter D (1996) Adaptive Radiation Along Genetic Lines of Least Resistance. *Evolution* 50:1766. https://doi.org/10.2307/2410734

[23] Arnold SJ, Bürger R, Hohenlohe PA, et al. (2008) Understanding the evolution and stability of the G-matrix. *Evolution* 62:2451-2461. https://doi.org/10.1111/j.1558-5646.2008.00472.x

[24] Roff D (2000) The evolution of the G matrix: selection or drift? *Heredity* 84:135-142. https://doi.org/10.1046/j.1365-2540.2000.00695.x

[25] Walsh B, Blows MW (2009) Abundant Genetic Variation + Strong Selection = Multivariate Genetic Constraints: A Geometric View of Adaptation. *Annual Review of Ecology, Evolution, and Systematics* 40:41-59. https://doi.org/10.1146/annurev.ecolsys.110308.120232

[26] Agrawal AF, Stinchcombe JR (2009) How much do genetic covariances alter the rate of adaptation? *Proceedings of the Royal Society B: Biological Sciences* 276:1183-1191. https://doi.org/10.1098/rspb.2008.1671

[27] Björklund M, Husby A, Gustafsson L (2013) Rapid and unpredictable changes of the G‐matrix in a natural bird population over 25 years. *Journal of Evolutionary Biology* 26:1-13. https://doi.org/10.1111/jeb.12044

[28] Aguirre JD, Hine E, McGuigan K, et al. (2014) Comparing G: multivariate analysis of genetic variation in multiple populations. *Heredity* 112:21-29. https://doi.org/10.1038/hdy.2013.12

[29] Bolstad GH, Hansen TF, Pélabon C, et al. (2014) Genetic constraints predict evolutionary divergence in Dalechampia blossoms. *Philosophical Transactions of the Royal Society B: Biological Sciences* 369:20130255. https://doi.org/10.1098/rstb.2013.0255

[30] Houle D, Bolstad GH, van der Linde K, et al. (2017) Mutation predicts 40 million years of fly wing evolution. *Nature* 548:447-450. https://doi.org/10.1038/nature23473

[31] Uyeda JC, Hansen TF, Arnold SJ, et al. (2011) The million-year wait for macroevolutionary bursts. *Proceedings of the National Academy of Sciences* 108:15908-15913. https://doi.org/10.1073/pnas.1014503108

[32] Merilä J, Sheldon BC, Kruuk LEB (2001) Explaining stasis: microevolutionary studies in natural populations. *Genetica* 112-113:199-222. https://doi.org/10.1023/a:1013391806317

[33] Kingsolver JG, Hoekstra HE, Hoekstra JM, et al. (2001) The Strength of Phenotypic Selection in Natural Populations. *The American Naturalist* 157:245-261. https://doi.org/10.1086/319193

[34] Hoekstra HE, Hoekstra JM, Berrigan D, et al. (2001) Strength and tempo of directional selection in the wild. *Proceedings of the National Academy of Sciences* 98:9157-9160. https://doi.org/10.1073/pnas.161281098

[35] Siepielski AM, DiBattista JD, Carlson SM (2009) It’s about time: the temporal dynamics of phenotypic selection in the wild. *Ecology Letters* 12:1261-1276. https://doi.org/10.1111/j.1461-0248.2009.01381.x

[36] Siepielski AM, Gotanda KM, Morrissey MB, et al. (2013) The spatial patterns of directional phenotypic selection. *Ecology Letters* 16:1382-1392. https://doi.org/10.1111/ele.12174

[37] Morrissey MB, Hadfield JD (2012) Directional selection in temporally replicated studies is remarkably consistent. *Evolution* 66:435-442. https://doi.org/10.1111/j.1558-5646.2011.01444.x

[38] Kingsolver JG, Diamond SE (2011) Phenotypic Selection in Natural Populations: What Limits Directional Selection? *The American Naturalist* 177:346-357. https://doi.org/10.1086/658341

[39] Stinchcombe JR, Agrawal AF, Hohenlohe PA, et al. (2008) Estimating nonlinear selection gradients using quadratic regression coefficients: double or nothing? *Evolution* 62:2435-2440. https://doi.org/10.1111/j.1558-5646.2008.00449.x

[40] Rausher MD (1992) The Measurement of Selection on Quantitative Traits: Biases Due to Environmental Covariances between Traits and Fitness. *Evolution* 46:616. https://doi.org/10.2307/2409632

[41] Morrissey MB (2014) Selection and evolution of causally covarying traits. *Evolution* 68:1748-1761. https://doi.org/10.1111/evo.12385

[42] Morrissey MB, Kruuk LEB, Wilson AJ (2010) The danger of applying the breeder's equation in observational studies of natural populations. *Journal of Evolutionary Biology* 23:2277-2288. https://doi.org/10.1111/j.1420-9101.2010.02084.x

[43] Hadfield JD, Wilson AJ, Garant D, et al. (2010) The Misuse of BLUP in Ecology and Evolution. *The American Naturalist* 175:116-125. https://doi.org/10.1086/648604

[44] Kruuk LEB (2004) Estimating genetic parameters in natural populations using the ‘animal model’. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 359:873-890. https://doi.org/10.1098/rstb.2003.1437

[45] Kruuk LEB, Slate J, Wilson AJ (2008) New Answers for Old Questions: The Evolutionary Quantitative Genetics of Wild Animal Populations. *Annual Review of Ecology, Evolution, and Systematics* 39:525-548. https://doi.org/10.1146/annurev.ecolsys.39.110707.173542

[46] Clutton-Brock T, Sheldon BC (2010) Individuals and populations: the role of long-term, individual-based studies of animals in ecology and evolutionary biology. *Trends in Ecology & Evolution* 25:562-573. https://doi.org/10.1016/j.tree.2010.08.002

[47] Kruuk LEB, Clutton-Brock TH, Slate J, et al. (2000) Heritability of fitness in a wild mammal population. *Proceedings of the National Academy of Sciences* 97:698-703. https://doi.org/10.1073/pnas.97.2.698

[48] Grant PR, Grant BR (2002) Unpredictable Evolution in a 30-Year Study of Darwin's Finches. *Science* 296:707-711. https://doi.org/10.1126/science.1070315

[49] Ozgul A, Tuljapurkar S, Benton TG, et al. (2009) The Dynamics of Phenotypic Change and the Shrinking Sheep of St. Kilda. *Science* 325:464-467. https://doi.org/10.1126/science.1173668

[50] Wilson AJ, Pemberton JM, Pilkington JG, et al. (2006) Environmental Coupling of Selection and Heritability Limits Evolution. *PLoS Biology* 4:e216. https://doi.org/10.1371/journal.pbio.0040216

[51] Wilson AJ, Réale D, Clements MN, et al. (2010) An ecologist’s guide to the animal model. *Journal of Animal Ecology* 79:13-26. https://doi.org/10.1111/j.1365-2656.2009.01639.x

[52] Bonnet T, Morrissey MB, de Villemereuil P, et al. (2022) Genetic variance in fitness indicates rapid contemporary adaptive evolution in wild animals. *Science* 376:1012-1016. https://doi.org/10.1126/science.abk0853

[53] Bérénos C, Ellis PA, Pilkington JG, et al. (2014) Estimating quantitative genetic parameters in wild populations: a comparison of pedigree and genomic approaches. *Molecular Ecology* 23:3434-3451. https://doi.org/10.1111/mec.12827

[54] Moose SP, Dudley JW, Rocheford TR (2004) Maize selection passes the century mark: a unique resource for 21st century genomics. *Trends in Plant Science* 9:358-364. https://doi.org/10.1016/j.tplants.2004.05.005

[55] Weber KE (1990) Increased selection response in larger populations. I. Selection for wing-tip height in Drosophila melanogaster at three population sizes. *Genetics* 125:579-584. https://doi.org/10.1093/genetics/125.3.579

[56] Burke MK, Dunham JP, Shahrestani P, et al. (2010) Genome-wide analysis of a long-term evolution experiment with Drosophila. *Nature* 467:587-590. https://doi.org/10.1038/nature09352

[57] Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128

[58] Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357

[59] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z

[60] Hazel LN (1943) The genetic basis for constructing selection indexes. *Genetics* 28:476-490. https://doi.org/10.1093/genetics/28.6.476

[61] Meuwissen THE, Hayes BJ, Goddard ME (2001) Prediction of Total Genetic Value Using Genome-Wide Dense Marker Maps. *Genetics* 157:1819-1829. https://doi.org/10.1093/genetics/157.4.1819

[62] Heffner EL, Sorrells ME, Jannink J (2009) Genomic Selection for Crop Improvement. *Crop Science* 49:1-12. https://doi.org/10.2135/cropsci2008.08.0512

[63] Crossa J, Pérez-Rodríguez P, Cuevas J, et al. (2017) Genomic Selection in Plant Breeding: Methods, Models, and Perspectives. *Trends in Plant Science* 22:961-975. https://doi.org/10.1016/j.tplants.2017.08.011

[64] Voss-Fels KP, Cooper M, Hayes BJ (2019) Accelerating crop genetic gains with genomic selection. *Theoretical and Applied Genetics* 132:669-686. https://doi.org/10.1007/s00122-018-3270-8

[65] Bernardo R (2008) Molecular Markers and Selection for Complex Traits in Plants: Learning from the Last 20 Years. *Crop Science* 48:1649-1664. https://doi.org/10.2135/cropsci2008.03.0131

[66] Georges M, Charlier C, Hayes B (2019) Harnessing genomic information for livestock improvement. *Nature Reviews Genetics* 20:135-156. https://doi.org/10.1038/s41576-018-0082-2

[67] Brault C, Segura V, This P, et al. (2022) Across-population genomic prediction in grapevine opens up promising prospects for breeding. *Horticulture Research* 9:uhac041. https://doi.org/10.1093/hr/uhac041

[68] Flutre T, Le Cunff L, Fodor A, et al. (2022) A genome-wide association and prediction study in grapevine deciphers the genetic architecture of multiple traits and identifies genes under many new QTLs. *G3 Genes|Genomes|Genetics* 12:jkac103. https://doi.org/10.1093/g3journal/jkac103

[69] Migicovsky Z, Sawler J, Money D, et al. (2016) Genomic ancestry estimation quantifies use of wild species in grape breeding. *BMC Genomics* 17:478. https://doi.org/10.1186/s12864-016-2834-8

[70] Duchêne E, Butterlin G, Dumas V, et al. (2012) Towards the adaptation of grapevine varieties to climate change: QTLs and candidate genes for developmental stages. *Theoretical and Applied Genetics* 124:623-635. https://doi.org/10.1007/s00122-011-1734-1

[71] Fournier-Level A, Le Cunff L, Gomez C, et al. (2009) Quantitative Genetic Bases of Anthocyanin Variation in Grape (Vitis vinifera L. ssp. sativa) Berry: A Quantitative Trait Locus to Quantitative Trait Nucleotide Integrated Study. *Genetics* 183:1127-1139. https://doi.org/10.1534/genetics.109.103929

[72] Nicolas SD, Péros JP, Lacombe T, et al. (2016) Genetic diversity, linkage disequilibrium and power of a large grapevine (Vitis vinifera L) diversity panel newly designed for association studies. *BMC Plant Biology* 16:74. https://doi.org/10.1186/s12870-016-0754-z

[73] Costantini L, Battilana J, Lamaj F, et al. (2008) Berry and phenology-related traits in grapevine (Vitis vinifera L.): From Quantitative Trait Loci to underlying genes. *BMC Plant Biology* 8:38. https://doi.org/10.1186/1471-2229-8-38

[74] Bharati R, Sen MK, Severová L, et al. (2023) Polyploidization and genomic selection integration for grapevine breeding: a perspective. *Frontiers in Plant Science* 14:1248978. https://doi.org/10.3389/fpls.2023.1248978

[75] Wray NR, Kemper KE, Hayes BJ, et al. (2019) Complex Trait Prediction from Genome Data: Contrasting EBV in Livestock to PRS in Humans. *Genetics* 211:1131-1141. https://doi.org/10.1534/genetics.119.301859

[76] Visscher PM, Wray NR, Zhang Q, et al. (2017) 10 Years of GWAS Discovery: Biology, Function, and Translation. *The American Journal of Human Genetics* 101:5-22. https://doi.org/10.1016/j.ajhg.2017.06.005

[77] The LifeLines Cohort Study, Yang J, Bakshi A, et al. (2015) Genetic variance estimation with imputed variants finds negligible missing heritability for human height and body mass index. *Nature Genetics* 47:1114-1120. https://doi.org/10.1038/ng.3390

[78] Yengo L, Vedantam S, Marouli E, et al. (2022) A saturated map of common genetic variants associated with human height. *Nature* 610:704-712. https://doi.org/10.1038/s41586-022-05275-y

[79] Martin AR, Kanai M, Kamatani Y, et al. (2019) Clinical use of current polygenic risk scores may exacerbate health disparities. *Nature Genetics* 51:584-591. https://doi.org/10.1038/s41588-019-0379-x

[80] Privé F, Aschard H, Carmi S, et al. (2022) Portability of 245 polygenic scores when derived from the UK Biobank and applied to 9 ancestry groups from the same cohort. *The American Journal of Human Genetics* 109:12-23. https://doi.org/10.1016/j.ajhg.2021.11.008

[81] Wainschtein P, Jain D, Zheng Z, et al. (2022) Assessing the contribution of rare variants to complex trait heritability from whole-genome sequence data. *Nature Genetics* 54:263-273. https://doi.org/10.1038/s41588-021-00997-7

[82] Berg JJ, Coop G (2014) A Population Genetic Signal of Polygenic Adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412

[83] Sohail M, Maier RM, Ganna A, et al. (2019) Polygenic adaptation on height is overestimated due to uncorrected stratification in genome-wide association studies. *eLife* 8:e39702. https://doi.org/10.7554/elife.39702

[84] Berg JJ, Harpak A, Sinnott-Armstrong N, et al. (2019) Reduced signal for polygenic adaptation of height in UK Biobank. *eLife* 8:e39725. https://doi.org/10.7554/elife.39725

[85] Field Y, Boyle EA, Telis N, et al. (2016) Detection of human adaptation during the past 2000 years. *Science* 354:760-764. https://doi.org/10.1126/science.aag0776

[86] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152

[87] Josephs EB, Berg JJ, Ross-Ibarra J, et al. (2019) Detecting Adaptive Differentiation in Structured Populations with Genomic Data and Common Gardens. *Genetics* 211:989-1004. https://doi.org/10.1534/genetics.118.301786

[88] Yair S, Coop G (2022) Population differentiation of polygenic score predictions under stabilizing selection. *Philosophical Transactions of the Royal Society B* 377:20200416. https://doi.org/10.1098/rstb.2020.0416

[89] Edge MD, Coop G (2019) Reconstructing the History of Polygenic Scores Using Coalescent Trees. *Genetics* 211:235-262. https://doi.org/10.1534/genetics.118.301687

[90] Zeng J, de Vlaming R, Wu Y, et al. (2018) Signatures of negative selection in the genetic architecture of human complex traits. *Nature Genetics* 50:746-753. https://doi.org/10.1038/s41588-018-0101-4

[91] Mackay TFC (2014) Epistasis and quantitative traits: using model organisms to study gene–gene interactions. *Nature Reviews Genetics* 15:22-33. https://doi.org/10.1038/nrg3627

[92] Hivert V, Sidorenko J, Rohart F, et al. (2021) Estimation of non-additive genetic variance in human complex traits from a large sample of unrelated individuals. *The American Journal of Human Genetics* 108:786-798. https://doi.org/10.1016/j.ajhg.2021.02.014

[93] Huang W, Mackay TFC (2016) The Genetic Architecture of Quantitative Traits Cannot Be Inferred from Variance Component Analysis. *PLOS Genetics* 12:e1006421. https://doi.org/10.1371/journal.pgen.1006421

[94] Forsberg SKG, Bloom JS, Sadhu MJ, et al. (2017) Accounting for genetic interactions improves modeling of individual quantitative trait phenotypes in yeast. *Nature Genetics* 49:497-503. https://doi.org/10.1038/ng.3800

[95] Zhu Z, Bakshi A, Vinkhuyzen AAE, et al. (2015) Dominance Genetic Variation Contributes Little to the Missing Heritability for Human Complex Traits. *The American Journal of Human Genetics* 96:377-385. https://doi.org/10.1016/j.ajhg.2015.01.001

[96] Weiner DJ, Nadig A, Jagadeesh KA, et al. (2023) Polygenic architecture of rare coding variation across 394,783 exomes. *Nature* 614:492-499. https://doi.org/10.1038/s41586-022-05684-z

[97] Pigliucci M (2008) Is evolvability evolvable? *Nature Reviews Genetics* 9:75-82. https://doi.org/10.1038/nrg2278

[98] Gienapp P, Fior S, Guillaume F, et al. (2017) Genomic Quantitative Genetics to Study Evolution in the Wild. *Trends in Ecology & Evolution* 32:897-908. https://doi.org/10.1016/j.tree.2017.09.004

[99] Rockman MV (2012) The QTN program and the alleles that matter for evolution: all that's gold does not glitter. *Evolution* 66:1-17. https://doi.org/10.1111/j.1558-5646.2011.01486.x

[100] Barrett RDH, Hoekstra HE (2011) Molecular spandrels: tests of adaptation at the genetic level. *Nature Reviews Genetics* 12:767-780. https://doi.org/10.1038/nrg3015

[101] Santure AW, Garant D (2018) Wild GWAS—association mapping in natural populations. *Molecular Ecology Resources* 18:729-738. https://doi.org/10.1111/1755-0998.12901

[102] Linnen CR, Kingsley EP, Jensen JD, et al. (2009) On the Origin and Spread of an Adaptive Allele in Deer Mice. *Science* 325:1095-1098. https://doi.org/10.1126/science.1175826

[103] Hadfield JD (2010) MCMC Methods for Multi-Response Generalized Linear Mixed Models: The MCMCglmm R Package. *Journal of Statistical Software* 33. https://doi.org/10.18637/jss.v033.i02

[104] Yang J, Lee SH, Goddard ME, et al. (2011) GCTA: A Tool for Genome-wide Complex Trait Analysis. *The American Journal of Human Genetics* 88:76-82. https://doi.org/10.1016/j.ajhg.2010.11.011

[105] Bates D, Mächler M, Bolker B, et al. (2015) Fitting Linear Mixed-Effects Models Using lme4. *Journal of Statistical Software* 67. https://doi.org/10.18637/jss.v067.i01

[106] Covarrubias-Pazaran G (2016) Genome-Assisted Prediction of Quantitative Traits Using the R Package sommer. *PLOS ONE* 11:e0156744. https://doi.org/10.1371/journal.pone.0156744

[107] Pérez P, de los Campos G (2014) Genome-Wide Regression and Prediction with the BGLR Statistical Package. *Genetics* 198:483-495. https://doi.org/10.1534/genetics.114.164442

[108] Endelman JB (2011) Ridge Regression and Other Kernels for Genomic Selection with R Package rrBLUP. *The Plant Genome* 4:250-255. https://doi.org/10.3835/plantgenome2011.08.0024

[109] Schizophrenia Working Group of the Psychiatric Genomics Consortium, Bulik-Sullivan BK, Loh PR, et al. (2015) LD Score regression distinguishes confounding from polygenicity in genome-wide association studies. *Nature Genetics* 47:291-295. https://doi.org/10.1038/ng.3211

[110] Schoen DJ, Schultz ST (2019) Somatic Mutation and Evolution in Plants. *Annual Review of Ecology, Evolution, and Systematics* 50:49-73. https://doi.org/10.1146/annurev-ecolsys-110218-024955

[111] Bycroft C, Freeman C, Petkova D, et al. (2018) The UK Biobank resource with deep phenotyping and genomic data. *Nature* 562:203-209. https://doi.org/10.1038/s41586-018-0579-z
