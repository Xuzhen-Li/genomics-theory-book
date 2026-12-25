# 第 18 章 漂变壁垒与突变危害假说

**地位：突变率演化的漂变壁垒部分验证；突变危害作为基因组结构的主要原因存在争议。** 漂变壁垒假说提出，自然选择持续压低突变率，直到进一步改进的收益在随机遗传漂变面前失去效力。有效群体大小（Ne）越小，突变率越高。微生物与脊椎动物的跨物种比较均检出这一负相关，但关系噪声较大，结论也受限于 Ne 的估计方式。同源的突变危害假说将内含子与基因间序列等额外 DNA 视作微弱的突变负担，认为它们仅在漂变较强的谱系中堆积。这一假说能解释部分格局，却在系统发育校正检验中失去支持，植物线粒体的演化也与其最简预测相悖。

本仓库相关条目：[drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md)、[lynch-conery-2003-genome-complexity](../../theories/lynch-conery-2003-genome-complexity/THEORY.md)、[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)、[mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md)、[mutation-accumulation](../../theories/mutation-accumulation/THEORY.md)、[mutational-hazard-hypothesis](../../theories/mutational-hazard-hypothesis/THEORY.md)。

## 18.1 内容与历史

### 18.1.1 理论的陈述

Lynch 提出，选择压低突变率时停在随机遗传漂变决定的下限，并未抵达生理极限 [5]。抗突变等位基因必须跨过漂变门槛。只有当全基因组有害突变率的降低量 ΔU 超过漂变强度，这类等位基因才受选择青睐：无性群体中约为 1/Ne，自由重组的有性群体中约为 1/(2 Ne s)，其中 s 为有害突变的杂合效应（图 18.3a） [45]。Sung 等对一种极小基因组细菌与一种大型单细胞真核生物的精确测定表明，突变率同时与 Ne 及编码 DNA 总量（有害突变的靶标）呈负相关（图 18.2） [6]。这一框架顺带解释了易错聚合酶的存续，也反对选择逐个基因精细调节突变率的观点 [7]。

同一逻辑推及基因组结构，即构成突变危害假说。一旦清除额外有害负荷的收益被随机遗传漂变淹没，选择便停止继续压低突变率（图 18.2）。在此视角下，额外 DNA 被当作微弱的突变负担：若其代价简单随长度增加，较大群体中触及二倍体壁垒 1/(2 Ne) 的长度便更短（图 18.3b）。Lynch 将漂变壁垒推及转录与翻译。按每个核苷酸或每个密码子计，这两类过程的错误率高出复制错误率若干数量级，符合瞬时差错所受选择弱于基因组永久改变的预期（图 18.4） [5]。针对转录因子及其 DNA 结合位点等分子间相互作用，Lynch 和 Hagner 建立了对应的漂变壁垒理论：削弱亲和力的突变压力与强化结合的选择相互抗衡；在维持临界分子识别水平的前提下，关键结合界面位点上的多数演化只是随机遗传漂变的直接结果，无须归因于适应性精细调节 [52]。

### 18.1.2 历史与关键论文

Kimura 讨论了突变率的调节。他重新检视了两种设想：一种认为突变率使突变负荷与替换负荷之和最小，另一种认为只有压低突变率的选择有效，现有突变率已处选择所能企及的物理或生理极限 [1]。Drake 随后发现，基因组大小相差约 6,500 倍的 DNA 微生物，每个基因组的突变率仅差约 2.5 倍，稳定在每次复制约 0.0033，单碱基对突变率因而与基因组大小成反比 [2]；高等真核生物每个基因组每个有性世代则带有 0.1–100 个突变 [3]。Sniegowski 等论证，有效应的突变大多有害，借有利突变间接选择更高突变率在有性群体中不太可能重要，制约突变率的或许仍是保真的生理代价 [4]。

随后，讨论转向了基因组结构。Lynch 和 Conery 主张，从原核生物到多细胞真核生物，内含子、可移动元件和重复基因的增加，是在群体大小长期缩小后被动发生的 [8]。真核基因每增添一项新特征，例如内含子或调控元件，都会抬高突变为缺陷等位基因的速率；这一劣势微弱，在 Ne 较小的物种中会被漂变压倒 [9, 10]。动植物细胞器的 Ne 相近，危害大小便取决于突变率，低突变率基因组因而应积累更多非编码 DNA [11]。此后，Lynch 将这一论证推广至一般的复杂性 [12, 13]。2008 年，他阐述了突变率演化的细胞、发育与群体遗传学决定因素；2011 年，他又推导了漂变对无性与有性群体施加的下限 [44, 45]。

质疑随即跟进。评述 2003 年基因组复杂性论文时，Charlesworth 和 Barton 接受 DNA 含量与 Ne 之间的宽泛相关，但指出沉默位点多样性仅在突变率相近等限制性假定下才能估计 Ne，且轻微有害突变的扩散对 Ne s 几乎呈阈值式依赖 [47]。Daubin 和 Moran 论证，细菌基因组大小至少相差一个数量级，非编码 DNA 却始终接近 15%；多态性难以指示细菌的长期 Ne；23 对细菌的全基因组 Ka/Ks 与基因组大小也缺乏清晰关系 [65]。Lynch 和 Conery 回应称，原核生物中重复基因保留有限、可移动元件稀少，仍符合选择有效的情形，而内共生体的基因丢失恰与 Ne 下降相符 [66]。更早的 1999 年，Stoltzfus 提出了构建性中性进化，援引有偏变异、上位性相互作用与过剩能力 [43]。2011 年，Fernández 和 Lynch 在宽广的系统发育范围内报道了漂变强度与蛋白质亚基结构完整性的负相关，并假设小群体中存在稳定蛋白质–蛋白质相互作用的次级选择 [46]。2012 年，Kong 等对 78 个冰岛亲子三联体（父亲平均年龄 29.7 岁）测序，报道平均新生突变率为每代每个核苷酸 1.20 × 10⁻⁸，父亲年龄每增一岁，突变数增加约两个 [32]。

## 18.2 预测

### 18.2.1 突变率与 Ne

跨物种比较中，每代突变率应随 Ne 增大而下降；若 Ne 为主导因素，双对数斜率接近 −1（图 18.2） [6, 7]。自由重组会抬高这一壁垒。它会削弱保真度修饰基因与其所造成突变之间的关联，因此相同 Ne 下有性壁垒高于无性壁垒；有害突变效应越小，两者差距越大（图 18.3a） [45]。

![图 18.5](../figures/ch18/fig18_5_drift_barrier_fidelity_traits_ne.png)

**图 18.5. 漂变壁垒假说：有效群体大小决定分子保真度的上限。** (a) 分子保真度进一步提高带来的边际选择优势（Δs），随保真度从左向右升高而递减。只有当 Δs 超过遗传漂变强度时，选择才能继续拉升保真度；跌落这一阈值后，后续变动近乎中性。N_e 较小的谱系（如多细胞真核生物）漂变壁垒较高，适应更早停滞，停留在较高的突变率或差错率上。N_e 较大的谱系（如原核生物和单细胞微生物）漂变壁垒较低，选择能将保真度推向更远处，实现较低的突变率或差错率 [5, 6, 7]。(b) 受漂变壁垒约束的三类性状。(1) DNA 复制与修复的保真度：不同谱系间，每个碱基的突变率 μ 与 N_e 呈负相关 [6, 7]。(2) 转录与翻译的准确度：纠错能力只演进到 Δs 低于漂变阈值为止，两者的差错率比 DNA 复制高出几个数量级。(3) 基因组精简与内含子、转座元件的控制：N_e 较小时，纯化选择无法压制遗传漂变，弱有害插入随之积累 [8]。图中把漂变阈值画为约 1/(2N_e)。本章给出的突变率正式阈值为：无性群体中约 1/N_e，自由重组的有性群体中约 1/(2N_e s)，其中 s 为有害突变的杂合效应 [45]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [5, 6, 7, 8, 45]。

### 18.2.2 靶标大小

编码区大小直接改变有害突变的靶标。在 Ne 相同时，编码 DNA 越多的物种，每个位点的突变率应越低 [6]。

### 18.2.3 基因组大小与漂变

小群体更难清扫微弱有害的额外 DNA。Ne 较小的谱系因而应携带更多内含子、可移动元件与基因间 DNA [8, 10]。劣势小于约 1/(2 Ne) 的插入预期呈有效中性，Ne 较小时，可积累的额外 DNA 长度理应更大（图 18.3b） [8, 47]。

### 18.2.4 细胞器

突变率低的细胞器基因组应更庞大。相比高突变率者，它们也应携带更多非编码 DNA [11, 14]。

### 18.2.5 转录、翻译与剪接

转录、翻译与剪接的错误均属瞬时。正因如此，这些过程的错误率应高于复制错误率；若同一漂变壁垒适用，它们也应随 Ne 增大而下降（图 18.4） [5]。该论证的更严格形式允许大 Ne 物种在各个基因上局部减轻错误危害，无须依靠高代价的全局校对 [68]。

## 18.3 支持证据

### 18.3.1 微生物

DNA 微生物每个基因组的突变率近乎恒定 [2]。小基因组细菌与大基因组真核生物合在一起，正好落在突变率随 Ne 和编码 DNA 增加而下降的关系上 [6]。两类代表物种的速率相差悬殊。Sung 等估计，*Mesoplasma florum* 每次细胞分裂每个位点的碱基替换率为 9.78 × 10⁻⁹，*Chlamydomonas reinhardtii* 则低至 6.76 × 10⁻¹¹；跨类群来看，编码 DNA 的全基因组突变率 uGe 解释了其随 Ne 变化的 84% [6]。

### 18.3.2 脊椎动物

覆盖 68 种哺乳动物、鱼类、鸟类和爬行动物的 151 个亲子三联体显示，每代突变率相差达 40 倍；长期 Ne 较大的物种每代突变率往往较低，符合漂变壁垒预测（图 18.1） [15]。更大尺度的荟萃分析指向同一方向。Wang 和 Obbard 汇总了 134 种真核生物的 140 项突变积累与亲子测序研究；校正系统发育和世代时间之后，核苷酸多样性对突变率的双对数梯度为 0.535（95% CI 0.259–0.832），低于突变率与 Ne 相互独立时预期的梯度 1，契合高 Ne 群体突变率较低的格局 [67]。

### 18.3.3 细菌基因组

在细菌中，衡量漂变的全基因组替换突变与沉默突变之比随基因组增大而下降。漂变由此促进细菌基因组缩小 [16]。对 153 种原核生物的比较还显示，Ne 影响泛基因组的大小 [17]。

### 18.3.4 动物基因组

栉水虱科等足类由地表水向地下水独立演化了 11 次。此后选择变得不那么有效，基因组平均增大约 25%。这与体型或生长速率无关 [18]。

### 18.3.5 细胞器

植物线粒体的沉默替换率不到叶绿体的三分之一 [19]。其结构变化快，序列变化慢 [20]。这类庞大且富含非编码 DNA 的基因组，例如 773,279 bp 的葡萄线粒体基因组 [21]，符合低突变率下的危害预测 [11, 14]。

## 18.4 反面证据与难点

### 18.4.1 系统发育

对 Lynch 和 Conery 使用的约 30 个物种纳入系统发育校正后，Neu 与基因数、内含子大小和数目、转座子数目或基因组大小之间的显著关联全部消失 [22]。更换树形与枝长后，结论照旧 [71]。Whitney 和 Garland 援引 Charlesworth 和 Barton，指出 Ne 与发育速率和体型彼此混杂 [22, 47]。Charlesworth 和 Barton 还指出，在果蝇等类群中，转座子插入大多停留在低频，插入的固定远不足以解释元件丰度 [47]。原核生物一侧，Daubin 和 Moran 在当时可用的配对中发现，细菌基因组大小并不随全基因组 Ka/Ks 变化，且 Ne 较小的共生体倾向于丢失基因，并未积累非编码 DNA [65]。

### 18.4.2 Ne 的估计

为避开循环论证，脊椎动物三联体研究由替换率估计 Ne。过去 100 万年 Ne 的调和平均虽显出这一关系，近期时间点或过去 10 万年均值却不显著 [15]。时间窗口左右了统计结果。此外，世代时间、性成熟年龄和繁殖力是突变率变异背后的关键性状 [15]。

### 18.4.3 植物线粒体

两种近期线粒体突变率大幅跃升的 *Silene*，竟拥有已知最大的线粒体基因组，分别为 6.7 和 11.3 Mb，遍布非编码 DNA，与危害预测正好相反 [23]。DNA 修复提供了另一套机制。基因转换使基因内测得的突变率维持低位，断裂诱导复制则推动非编码区扩张 [24]。在拟南芥中，破坏 *mutS* 错配修复家族基因 *MSH1* 会使线粒体和质体的变异频率升高约 10 倍至 1,000 倍 [53]。在 *Silene noctiflora* 中，两个群体的线粒体基因组相差 19 条整条染色体，其中充满推测为非必需的序列 [54]。围绕细胞器检验危害假说的各项研究，迄今相符者与相悖者并存 [14]。

### 18.4.4 突变是盲目的吗？

Monroe 等报道，拟南芥基因体中的突变减少一半，必需基因中减少三分之二 [25]，这一格局若属实，便意味着选择作用于局部突变率。但这一结论很快遭遇质疑。Liu 和 Zhang 复核后发现，该分析多出的突变富集在测序质量偏低的多核苷酸串中，很可能是测序错误，且酵母和人类均未见此格局 [26]。自发突变率还表现出密度依赖的可塑性，在细菌和真核生物中，较高群体密度下最低可降至 1/23 [61]。基因组 G + C 组成受突变偏倚强烈驱动，同时又受到直接选择和/或有偏基因转换的大幅改变 [62]。

### 18.4.5 其他限制

决定突变率的也可能是保真的生理代价，而未必归因于漂变 [1, 4]。转录错误率也未按 Ne 呈单调排序。Xiong 等汇总的测得速率显示，*Escherichia coli* 为 8.23 × 10⁻⁵、*Buchnera aphidicola* 为 4.67 × 10⁻⁵、*Caenorhabditis elegans* 为 4.1 × 10⁻⁶；他们论证，只要选择在局部使这些错误的后果归于无害，大 Ne 物种便能耐受更高的全局错误率 [68, 69]。

## 18.5 地位与理由

### 18.5.1 地位标签及其理由

**漂变壁垒：部分验证。突变危害作为基因组结构的主要原因：存在争议。** 微生物与脊椎动物中都检出了突变率与 Ne 的负相关 [6, 15]，理论也给出了清晰、可检验的预测 [7]。但这一关系噪声很大，高度依赖估计 Ne 的时间窗口，还须与生活史性状竞争解释力 [15]。基因组结构方面的证据则彼此冲突。部分比较支持漂变的作用 [16, 18]，系统发育校正检验却未予支持 [22]，植物线粒体亦表明高突变率完全可以与庞大基因组并存 [23, 24]。

### 18.5.2 什么结果会改变判断

五个实验室各自分析同一个恒河猴家系，报道的估计突变率相差近两倍，尽管该差异不具统计学显著性 [38]。生活史模型也构成竞争解释。Thomas 等基于生殖寿命模型提出，仅凭生活史性状的变异就能解释灵长类每代突变率的差异 [36]。在 *Escherichia coli* 中，早在第 59 代就观测到突变率的双向变动，这与漂变壁垒假说大致一致，同时高突变基因型有时可能受到正选择的促进 [60]。若系统发育校正后 Ne 与突变率呈强正相关，或 Ne 较大的谱系一贯含有更多非编码序列，该理论便会被推翻。要重新评估上述两项判断是否应当修改，仍需将长期 Ne 与生活史性状区分开来的标准化家系估计，以及控制系统发育的非编码序列含量比较。

## 18.6 植物、作物与葡萄

### 18.6.1 突变率

拟南芥突变积累系给出每代每个位点约 7 × 10⁻⁹ 个替换，以 G:C→A:T 转换为主 [27, 28]；单核苷酸突变在转座子与着丝粒区更常见 [28]。植物支系内部差异悬殊。一项系统发育荟萃分析给出植物支系根部估值每代每个碱基对 3.66 × 10⁻⁹，但浮萍接近 0.22 × 10⁻⁹，其他植物平均则约 19.8 × 10⁻⁹；作者指出，多数植物的高突变率可能反映了生殖细胞系并未分离 [67]。

### 18.6.2 多年生植物的体细胞突变

在来自八种植物不同组织的 754 个基因组中，多年生植物茎尖分生组织单位时间积累的突变少于根尖，一年生植物却无此差别，符合茎突变可传给后代时对体细胞突变率的选择 [29]。植物生殖细胞系分离的时间点，比过去认为的更不确定 [30]。老树固定的体细胞变异同样有限。对一棵 234 年树龄橡树的两条末端枝条测序，揭示其固定的体细胞单核苷酸变异数量很少 [56]；而在拟南芥中，通向配子的细胞谱系中的 DNA 复制次数与寿命无关 [59]。

### 18.6.3 葡萄克隆

在 15 个仙粉黛克隆中，杂合体细胞突变在基因间区最常见，内含子又多于外显子；重复的基因间区是克隆多样性的主要来源，克隆体内也带有可能有害的突变 [31]。长期存在的克隆，正处于强漂变状态。它相当于一个有效大小很小且缺乏重组的谱系；除非细胞与枝条间的选择将其清除，有害的体细胞突变便可能持续积累。

### 18.6.4 植物细胞器

植物线粒体是危害假说的主要反例。包括葡萄线粒体在内，它们构成了检验该假说的关键对象 [21, 23, 24]。

## 18.7 用公开数据检验

### 18.7.1 数据

公开数据主要来自四类来源。它们涵盖来自三联体和突变积累系的突变率 [15, 28]、用于估计 Ne 的多样性数据、基因组大小与内含子数，以及附带替换率的细胞器基因组 [23]。

### 18.7.2 工具

常用分析工具各有侧重。物种间比较采用系统发育广义最小二乘法 [15, 22]，长期 Ne 借助 PSMC 估计 [15]，选择效率则以 dN/dS 衡量 [16, 18]。

### 18.7.3 分析

检验可分三步展开。(1) 在系统发育校正下将 log 突变率对 log Ne 回归，并比较 Ne 的不同时间窗口 [15]。(2) 在经历多次 Ne 转变的类群内，检验基因组大小或内含子密度与 dN/dS 的关系 [18]。(3) 在多年生作物的克隆中，比较基因内与重复序列中的体细胞突变密度 [31]。

本章附有三段绘图脚本。脚本 [`scripts/ch18_drift_barrier_figures.py`](../scripts/ch18_drift_barrier_figures.py) 计算一个简单漂变壁垒模型中的平稳突变率（图 18.2）。脚本 [`scripts/fig18_3_drift_barrier_thresholds.py`](../scripts/fig18_3_drift_barrier_thresholds.py) 绘出 ΔU 的无性和有性壁垒值，以及额外 DNA 的示例代价（图 18.3）。脚本 [`scripts/fig18_4_error_rate_barriers.py`](../scripts/fig18_4_error_rate_barriers.py) 绘出 Lynch 汇总的转录和翻译错误率（图 18.4）。

### 18.7.4 什么结果会推翻理论

这套理论有明确的证伪边界。经系统发育校正后，若 Ne 与突变率呈强正相关，或 Ne 较大的谱系一贯含有更多非编码序列，假说即告失效。

## 18.8 近年新发现（2015–2026）

### 18.8.1 跨物种直接测得的突变率和谱

2012 年，对 78 个冰岛亲子三联体（父亲平均年龄 29.7 岁）测序，测得人类新生突变率为每代每个核苷酸 1.20 × 10⁻⁸，父亲年龄每增一岁，突变数增加约两个 [32]。样本扩至 1,548 个冰岛三联体后，Jónsson 等测得母亲来源的新生突变每年增加 0.37 个（95% CI 0.32–0.43），父亲来源每年增加 1.51 个（95% CI 1.45–1.57），母亲来源的突变类型亦随年龄变化 [33]。成因解释各执一词。在人类生殖细胞系数据集中，Gao 等报道雄性突变偏倚不由精子发生驱动，且相当大比例的突变并不源于复制 [34]。对照橄榄狒狒（*Papio anubis*）与人类家系，Wu 等估计狒狒突变率为每代每个碱基对 0.57 × 10⁻⁸，带有约 4:1 的雄性偏倚，进一步动摇了生殖细胞系突变追随细胞分裂次数的假设 [35]。对 30 只夜猴（*Aotus nancymaae*）测序则得到每代每个位点 0.81 × 10⁻⁸ 的突变率；Thomas 等基于生殖寿命模型提出，仅生活史性状便能解释灵长类、或许还有广泛多细胞生物间每代突变率的变异 [36]。至于黑猩猩、大猩猩与猩猩三联体，Besenbacher 等估计其年突变率分别为人类年突变率的 1.50 ± 0.10、1.51 ± 0.23 和 1.42 ± 0.22 倍，提示人类近期很可能经历了突变率放缓 [37]。

分析流程本身就能拉开不小的差距。Bergeron 等组织五个实验室分析同一恒河猴家系，各家报道的估计突变率相差近两倍，尽管该差异不具统计学显著性 [38]。在小鼠和人类原代成纤维细胞中，体细胞突变率比生殖细胞系高出近两个数量级，且小鼠的两类突变率都显著高于人类 [40]。除速率外，突变谱同样在演化。以 SNV 变异作为替代指标，Harris 和 Pritchard 检出了物种间和人类群体间的突变谱差异，其中包括约 15,000 至 2000 年前欧洲人群中一次 TCC → TTC 突变的激增，可能源于某个遗传修饰因子 [39]。对人类群体数据作矩阵分解，识别出九种生殖细胞系突变组分，其中七种已提出机制 [41]；10 种灵长类的突变谱亦存在变异，而 CpG 转换比其他替换更接近分子钟 [42]。围绕局部突变率，Monroe 等在拟南芥中报道基因体突变率减少一半、必需基因减少三分之二 [25]，但 Liu 和 Zhang 将多出的突变归因于多核苷酸串中的测序错误，并在酵母与人类中未见此格局 [26]。在剪接层面，Bénitière 等分析了 53 种后生动物的 3,496 个转录组样本，发现全基因组可变剪接率随 Ne 替代指标下降而上升；这一格局主要由低丰度异构体主导，其中功能性剪接事件较少，符合剪接准确性受漂变壁垒限制的情形 [70]。

### 18.8.2 构建性中性进化：复杂性的一种可能的非适应路径

1999 年，Stoltzfus 提出了构建性中性进化，将其构建为援引有偏变异、上位性相互作用与过剩能力的中性框架，并以纤毛虫乱序基因、gRNA 介导的 RNA 编辑、自我剪接向剪接体剪接的转变及重复基因保留等模型为例，解释产生新结构或新运作方式的一系列复杂步骤 [43]。二十年后，这一框架迎来系统回顾。Muñoz-Gómez 等在观点文章中综述了构建性中性进化，阐释它如何改变复杂性解释中的事件顺序，列举可能借此趋于复杂的细胞特征，并讨论区分中性起源与适应性起源的策略 [48]。循着漂变壁垒的视角，Lynch 和 Hagner 对转录因子及其 DNA 结合位点等分子间相互作用建立了模型：趋向降低亲和力的突变压力与增强相互作用的选择压力彼此冲突；在维持临界分子识别水平的前提下，理论提示关键结合界面位点上的大多数演化只是随机遗传漂变的简单结果，无须归因于适应性精细调节 [52]。

在来自 *Escherichia coli* 的 12 种对称复合物中，引入仅旨在提高表面疏水性的点突变后，全部 12 种复合物均在体外和 *Saccharomyces cerevisiae* 中形成了超分子组装体，其中四种仅凭单个点突变就形成微米长的纤维；分析 7,471 种对称复合物发现，几何热点处存在亲水性缓冲，提示负选择抵消了这种自组装倾向 [51]。通过脊椎动物血红蛋白的祖先蛋白重建，Pillai 等表明异源四聚体由古老单体经非协同同源二聚体演化而来，只需在祖先蛋白中重新引入两个基因重复后的历史替换，就能触发强四聚化、降低氧亲和力，并通过招募固有的结构偶联赋予协同性 [49]。复合物一旦形成，往往难以退回单体。聚焦复合物的存续，Hochberg 等结合类固醇激素受体的祖先重建与跨数百个多聚体家族的结构生物信息学分析，证明疏水突变棘轮可以固化复合物：埋藏在界面处的位点会积累在多聚体中呈中性、但在单体中有害的疏水替换，纯化选择由此阻止其回复 [50]。他们认为，许多蛋白质复合物之所以得以存续，很可能源于一种简单的类棘轮固化机制，即便它们在功能上是多余的 [50]。

## 18.9 常见错误

检验这两项假说时，四类失误反复出现。一是跨物种比较却不作系统发育校正 [22]。二是把由多样性估计的 Ne 当作与估计时所用突变率无关的量 [15]。三是未核查测序错误便接受局部突变率的差异 [26]。四是将突变危害视为额外 DNA 的唯一成因，忽视了修复机制与自私元件同样在起作用 [8, 24]。

## 18.10 未解决的问题

### 18.10.1 突变率的变异中，有多少来自 Ne，有多少来自世代时间等生活史性状？

在 68 种脊椎动物中，每代突变率虽随 100 万年调和平均 Ne 增大而下降，但世代时间、性成熟年龄与繁殖力是关键预测因子，且 Ne 的这一关系在更短时间窗口内不显著 [15]。灵长类的生殖寿命模型提示，仅生活史变异就能解释每代突变率 [36]；橄榄狒狒与人类家系共有约 4:1 的雄性偏倚，对突变追随细胞分裂的观点提出质疑 [35]；类人猿三联体则提示人类近期年突变率有所放缓 [37]。漂变与生活史的权重仍难拆解。跨越更广泛类群的标准化家系数据，或能把这两种效应剥离清楚。

### 18.10.2 控制系统发育之后，小群体中的基因组扩张是否普遍？

在 Lynch 和 Conery 的数据集中考虑系统发育后，Neu 与基因组复杂性性状之间的显著关联全部消失 [22]；然而在栉水虱科等足类中，11 次向地下水的转变之后，选择变得不那么有效，基因组增大约 25% [18]。大型基因组的动态更为复杂。鸟类和哺乳动物的数据为平衡转座子扩增与大片段缺失的“手风琴”模型提供了证据 [64]；在 101 种种子植物中，重复序列更替在约 10 Gbp 以上发生转变，使得最大的基因组也仅有约 55% 为重复序列 [63]。小 Ne 驱动基因组扩张究竟有多普遍，仍有待更多控制系统发育的类群比较来作答。

### 18.10.3 突变率高的巨大线粒体基因组应怎样解释？

高突变率与巨型线粒体基因组能够并存。两种 *Silene* 同时具有高线粒体突变率以及 6.7 和 11.3 Mb 的基因组 [23]，通过基因转换和断裂诱导复制进行的 DNA 修复则提供了另一条解释 [24]。在拟南芥中，破坏 *MSH1* 会使细胞器变异频率升高约 10 倍至 1,000 倍 [53]；*Silene noctiflora* 不同群体在充满推测为非必需序列的整条染色体上存在差异 [54]；在 84 种真核生物中，线粒体与核基因组非同义与沉默替换率之比（ω）的比值方差中有 84% 可由突变率差异解释 [55]。厘清这些基因组扩张的成因，尚需跨植物的比较 DNA 修复与遗传研究。

### 18.10.4 葡萄这样长期克隆繁殖的作物是否积累有害体细胞突变，速度多快？

15 个仙粉黛葡萄克隆带有可能有害的体细胞突变 [31]，然而在八种植物中，多年生植物茎分生组织单位时间积累的突变少于根尖 [29]。长寿木本植物的突变积累同样有限。一棵 234 年树龄橡树中固定的体细胞突变数量很少 [56]，一棵比拟南芥大 100 倍的 *Eucalyptus melliodora* 树的每代突变率仅为拟南芥的十倍 [57]，一棵枝干独立演化了 330 年的 *Populus trichocarpa* 树的年体细胞突变率低于一年生植物 [58]，且拟南芥的生殖细胞系复制次数与寿命无关 [59]。对已知年龄的克隆作物展开采样，或能定出其真实的积累速率。

### 18.10.5 漂变壁垒决定突变率的下限，还是只决定一部分？

突变率在微生物中与 Ne 和编码 DNA 呈负相关 [6]，在脊椎动物中与长期 Ne 呈负相关 [15]。在 *Escherichia coli* 中，早在第 59 代就出现快速的双向突变率变化，这与漂变壁垒假说大致一致，同时也表明正选择可能促进高突变基因型 [60]。理论还提示，一旦维持住临界识别水平，分子间结合界面便在漂变作用下游走 [52]。可塑性与测量噪声同样干扰判断。跨生命域来看，自发突变率会随群体密度发生可塑性变化，在细菌和真核生物中，较高密度下的突变率最低可降至 1/23 [61]；五个分析同一个恒河猴家系的实验室，报道的估计值也相差近两倍 [38]。漂变壁垒究竟划定了下限的多大比例，只能等待可将漂变、可塑性与保真代价彼此区分的标准化多物种估计。

### 18.10.6 植物基因组中是否有突变危害的证据？

突变危害理论将额外的非编码 DNA 与小 Ne 挂钩 [8]，但对 Lynch 和 Conery 数据集的系统发育再分析消除了与 Neu 之间的全部显著关联 [22]。植物线粒体中的反例更为直接。两种 *Silene* 将高突变率与 6.7 和 11.3 Mb 的基因组结合在一起 [23]，DNA 修复提供了另一解释 [24]，*Silene noctiflora* 不同群体还相差 19 条充满推测为非必需序列的整条染色体 [54]。核基因组方面，101 种种子植物的重复序列更替在约 10 Gbp 以上发生转变，使得最大的基因组仅约 55% 为重复序列 [63]；鸟类和哺乳动物的数据则为转座子扩张被大片段缺失抵消的“手风琴”模型提供了证据 [64]。突变危害究竟是否塑造了植物基因组大小，仍需跨植物控制系统发育、并结合核基因组 Ne 与重复序列及缺失动态的综合检验。

### 18.10.7 突变偏向能否在选择下进化？

在拟南芥中，Monroe 等报道基因体和必需基因中的突变率更低 [25]，Liu 和 Zhang 则将多出来的突变归因于多核苷酸串中的测序错误，并在酵母和人类中未见这种格局 [26]。突变谱本身确实在演化。以 SNV 变异作为替代指标，突变谱在物种间和人类群体间存在差异，其中包括约 15,000 至 2000 年前欧洲人群中一次 TCC → TTC 突变的激增，可能源于某个遗传修饰因子 [39]。人类数据揭示了九种生殖细胞系突变组分 [41]，10 种灵长类动物的突变谱亦发生变化 [42]，*Escherichia coli* 更展现出突变率和突变谱的快速演化 [60]。基因组 G + C 组成受突变偏倚强烈驱动，又受到直接选择和/或有偏基因转换的大幅改变 [62]。选择是否塑造了突变偏倚，最终要靠定位突变修饰因子并检验其适合度效应来判定。

## 图

![图 18.1](../figures/ch18/published/bergeron2023_fig3.png)

**图 18.1.** 种间生殖细胞系突变率（GMR）变异的预测因子。a–c，系统发育回归（PGLS）发现，模拟的每代突变率与三项生活史性状显著正相关：物种平均世代时间（a）、性成熟年龄（b）和每代后代数（c）。该分析纳入 55 个物种。其中含 32 种哺乳动物和 15 种鸟类，均具有模拟的每代突变率。c 显示中位数、四分位距以及不含离群值的最大值和最小值。d，系统发育回归（PGLS）表明，各物种的平均每代突变率与过去 100 万年有效群体大小（Ne）的调和平均负相关。图原样转载、图注一句改写，出自 Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291, Figure 3. https://doi.org/10.1038/s41586-023-05752-y。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 18.2](../figures/ch18/fig18_2_drift_barrier.png)

**图 18.2.** (a) 漂变壁垒模型平稳状态下，全基因组平均有害突变率 U 与 Ne 的关系。U 以 25% 为一级在阶梯上移动；降低保真度的突变是提高保真度突变的四倍；下降一级的收益等于所清除负荷中仍与之连锁的比例 c（c = 1 为完全连锁，c = 0.05 为可重组）。点线斜率为 −1。(b) 模型的理论含义。由 [`scripts/ch18_drift_barrier_figures.py`](../scripts/ch18_drift_barrier_figures.py) 生成，计算为确定性结果。

![图 18.3](../figures/ch18/fig18_3_drift_barrier_thresholds.png)

**图 18.3.** 漂变壁垒阈值。(a) 仍高于 Lynch 推导壁垒的最小全基因组降幅 ΔU：无性群体中为 1/Ne，自由重组时对 s = 0.01 和 s = 0.001 为 1/(2 Ne s)。(b) 额外 DNA 的示例突变代价 s = uL，其中 u = 10⁻⁸ 为每代每个位点。水平线标出 Ne = 10⁴、10⁶ 和 10⁸ 对应的 1/(2 Ne)。该计算不涉及数据集拟合。由 [`scripts/fig18_3_drift_barrier_thresholds.py`](../scripts/fig18_3_drift_barrier_thresholds.py) 生成，计算为确定性结果。壁垒公式依据 [45]。

![图 18.4](../figures/ch18/fig18_4_error_rate_barriers.png)

**图 18.4.** Lynch 汇总的转录与翻译错误率。(a) 每个碱基的转录错误率：*Escherichia coli* 为 1 × 10⁻⁵，*Saccharomyces cerevisiae* 为 2 × 10⁻⁶ 至 3 × 10⁻⁴，小麦为 1 × 10⁻³；酵母的数值是一个区间，而非单一均值。(b) 每个密码子的翻译错误率：*E. coli* 为 6 × 10⁻⁴，酵母为 2 × 10⁻³，兔网织红细胞为 3 × 10⁻⁴，小鼠肝为 1 × 10⁻³。各项估计出自不同方法。由 [`scripts/fig18_4_error_rate_barriers.py`](../scripts/fig18_4_error_rate_barriers.py) 生成。数值依据 [5]。
## 参考文献

1. Kimura M (1967) On the evolutionary adjustment of spontaneous mutation rates. *Genetical Research* 9:23-34. https://doi.org/10.1017/S0016672300010284
2. Drake JW (1991) A constant rate of spontaneous mutation in DNA-based microbes. *Proceedings of the National Academy of Sciences* 88:7160-7164. https://doi.org/10.1073/pnas.88.16.7160
3. Drake JW, Charlesworth B, Charlesworth D, et al. (1998) Rates of Spontaneous Mutation. *Genetics* 148:1667-1686. https://doi.org/10.1093/genetics/148.4.1667
4. Sniegowski PD, Gerrish PJ, Johnson T, et al. (2000) The evolution of mutation rates: separating causes from consequences. *BioEssays* 22:1057-1066. https://doi.org/10.1002/1521-1878(200012)22:12%3C1057::AID-BIES3%3E3.0.CO;2-W
5. Lynch M (2010) Evolution of the mutation rate. *Trends in Genetics* 26:345-352. https://doi.org/10.1016/j.tig.2010.05.003
6. Sung W, Ackerman MS, Miller SF, et al. (2012) Drift-barrier hypothesis and mutation-rate evolution. *Proceedings of the National Academy of Sciences* 109:18488-18492. https://doi.org/10.1073/pnas.1216223109
7. Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
8. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
9. Lynch M (2002) Intron evolution as a population-genetic process. *Proceedings of the National Academy of Sciences* 99:6118-6123. https://doi.org/10.1073/pnas.092595699
10. Lynch M (2006) The Origins of Eukaryotic Gene Structure. *Molecular Biology and Evolution* 23:450-468. https://doi.org/10.1093/molbev/msj050
11. Lynch M, Koskella B, Schaack S (2006) Mutation Pressure and the Evolution of Organelle Genomic Architecture. *Science* 311:1727-1730. https://doi.org/10.1126/science.1118884
12. Lynch M (2007) The frailty of adaptive hypotheses for the origins of organismal complexity. *Proceedings of the National Academy of Sciences* 104:8597-8604. https://doi.org/10.1073/pnas.0702207104
13. Lynch M, Bobay LM, Catania F, et al. (2011) The Repatterning of Eukaryotic Genomes by Random Genetic Drift. *Annual Review of Genomics and Human Genetics* 12:347-366. https://doi.org/10.1146/annurev-genom-082410-101412
14. Smith DR (2016) The mutational hazard hypothesis of organelle genome evolution: 10 years on. *Molecular Ecology* 25:3769-3775. https://doi.org/10.1111/mec.13742
15. Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291. https://doi.org/10.1038/s41586-023-05752-y
16. Kuo CH, Moran NA, Ochman H (2009) The consequences of genetic drift for bacterial genome complexity. *Genome Research* 19:1450-1454. https://doi.org/10.1101/gr.091785.109
17. Bobay LM, Ochman H (2018) Factors driving effective population size and pan-genome evolution in bacteria. *BMC Evolutionary Biology* 18:153. https://doi.org/10.1186/s12862-018-1272-4
18. Lefébure T, Morvan C, Malard F, et al. (2017) Less effective selection leads to larger genomes. *Genome Research* 27:1016-1028. https://doi.org/10.1101/gr.212589.116
19. Wolfe KH, Li WH, Sharp PM (1987) Rates of nucleotide substitution vary greatly among plant mitochondrial, chloroplast, and nuclear DNAs. *Proceedings of the National Academy of Sciences* 84:9054-9058. https://doi.org/10.1073/pnas.84.24.9054
20. Palmer JD, Herbon LA (1988) Plant mitochondrial DNA evolved rapidly in structure, but slowly in sequence. *Journal of Molecular Evolution* 28:87-97. https://doi.org/10.1007/BF02143500
21. Goremykin VV, Salamini F, Velasco R, et al. (2008) Mitochondrial DNA of Vitis vinifera and the Issue of Rampant Horizontal Gene Transfer. *Molecular Biology and Evolution* 26:99-110. https://doi.org/10.1093/molbev/msn226
22. Whitney KD, Garland T (2010) Did Genetic Drift Drive Increases in Genome Complexity? *PLoS Genetics* 6:e1001080. https://doi.org/10.1371/journal.pgen.1001080
23. Sloan DB, Alverson AJ, Chuckalovcak JP, et al. (2012) Rapid Evolution of Enormous, Multichromosomal Genomes in Flowering Plant Mitochondria with Exceptionally High Mutation Rates. *PLoS Biology* 10:e1001241. https://doi.org/10.1371/journal.pbio.1001241
24. Christensen AC (2013) Plant Mitochondrial Genome Evolution Can Be Explained by DNA Repair Mechanisms. *Genome Biology and Evolution* 5:1079-1086. https://doi.org/10.1093/gbe/evt069
25. Monroe JG, Srikant T, Carbonell-Bejerano P, et al. (2022) Mutation bias reflects natural selection in Arabidopsis thaliana. *Nature* 602:101-105. https://doi.org/10.1038/s41586-021-04269-6
26. Liu H, Zhang J (2022) Is the Mutation Rate Lower in Genomic Regions of Stronger Selective Constraints? *Molecular Biology and Evolution* 39:msac169. https://doi.org/10.1093/molbev/msac169
27. Ossowski S, Schneeberger K, Lucas-Lledó JI, et al. (2010) The Rate and Molecular Spectrum of Spontaneous Mutations in Arabidopsis thaliana. *Science* 327:92-94. https://doi.org/10.1126/science.1180677
28. Weng ML, Becker C, Hildebrandt J, et al. (2019) Fine-Grained Analysis of Spontaneous Mutation Spectrum and Frequency in Arabidopsis thaliana. *Genetics* 211:703-714. https://doi.org/10.1534/genetics.118.301721
29. Wang L, Ji Y, Hu Y, et al. (2019) The architecture of intra-organism mutation rate variation in plants. *PLOS Biology* 17:e3000191. https://doi.org/10.1371/journal.pbio.3000191
30. Lanfear R (2018) Do plants have a segregated germline? *PLOS Biology* 16:e2005439. https://doi.org/10.1371/journal.pbio.2005439
31. Vondras AM, Minio A, Blanco-Ulate B, et al. (2019) The genomic diversification of grapevine clones. *BMC Genomics* 20:972. https://doi.org/10.1186/s12864-019-6211-2
[32] Kong A, Frigge ML, Masson G, et al. (2012) Rate of de novo mutations and the importance of father’s age to disease risk. *Nature* 488:471-475. https://doi.org/10.1038/nature11396
[33] Jónsson H, Sulem P, Kehr B, et al. (2017) Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature* 549:519-522. https://doi.org/10.1038/nature24018
[34] Gao Z, Moorjani P, Sasani TA, et al. (2019) Overlooked roles of DNA damage and maternal age in generating human germline mutations. *Proceedings of the National Academy of Sciences* 116:9491-9500. https://doi.org/10.1073/pnas.1901259116
[35] Wu FL, Strand AI, Cox LA, et al. (2020) A comparison of humans and baboons suggests germline mutation rates do not track cell divisions. *PLOS Biology* 18:e3000838. https://doi.org/10.1371/journal.pbio.3000838
[36] Thomas GWC, Wang RJ, Puri A, et al. (2018) Reproductive Longevity Predicts Mutation Rates in Primates. *Current Biology* 28:3193-3197.e5. https://doi.org/10.1016/j.cub.2018.08.050
[37] Besenbacher S, Hvilsom C, Marques-Bonet T, et al. (2019) Direct estimation of mutations in great apes reconciles phylogenetic dating. *Nature Ecology & Evolution* 3:286-292. https://doi.org/10.1038/s41559-018-0778-x
[38] Bergeron LA, Besenbacher S, Turner T, et al. (2022) The Mutationathon highlights the importance of reaching standardization in estimates of pedigree-based germline mutation rates. *eLife* 11:e73577. https://doi.org/10.7554/elife.73577
[39] Harris K, Pritchard JK (2017) Rapid evolution of the human mutation spectrum. *eLife* 6:e24284. https://doi.org/10.7554/elife.24284
[40] Milholland B, Dong X, Zhang L, et al. (2017) Differences between germline and somatic mutation rates in humans and mice. *Nature Communications* 8:15183. https://doi.org/10.1038/ncomms15183
[41] Seplyarskiy VB, Soldatov RA, Koch E, et al. (2021) Population sequencing data reveal a compendium of mutational processes in the human germ line. *Science* 373:1030-1035. https://doi.org/10.1126/science.aba7408
[42] Moorjani P, Amorim CEG, Arndt PF, et al. (2016) Variation in the molecular clock of primates. *Proceedings of the National Academy of Sciences* 113:10607-10612. https://doi.org/10.1073/pnas.1600374113
[43] Stoltzfus A (1999) On the Possibility of Constructive Neutral Evolution. *Journal of Molecular Evolution* 49:169-181. https://doi.org/10.1007/pl00006540
[44] Lynch M (2008) The Cellular, Developmental and Population-Genetic Determinants of Mutation-Rate Evolution. *Genetics* 180:933-943. https://doi.org/10.1534/genetics.108.090456
[45] Lynch M (2011) The Lower Bound to the Evolution of Mutation Rates. *Genome Biology and Evolution* 3:1107-1118. https://doi.org/10.1093/gbe/evr066
[46] Fernández A, Lynch M (2011) Non-adaptive origins of interactome complexity. *Nature* 474:502-505. https://doi.org/10.1038/nature09992
[47] Charlesworth B, Barton NH (2004) Genome Size: Does Bigger Mean Worse? *Current Biology* 14:R233-R235. https://doi.org/10.1016/j.cub.2004.02.054
[48] Muñoz-Gómez SA, Bilolikar G, Wideman JG, et al. (2021) Constructive Neutral Evolution 20 Years Later. *Journal of Molecular Evolution* 89:172-182. https://doi.org/10.1007/s00239-021-09996-y
[49] Pillai AS, Chandler SA, Liu Y, et al. (2020) Origin of complexity in haemoglobin evolution. *Nature* 581:480-485. https://doi.org/10.1038/s41586-020-2292-y
[50] Hochberg GKA, Liu Y, Marklund EG, et al. (2020) A hydrophobic ratchet entrenches molecular complexes. *Nature* 588:503-508. https://doi.org/10.1038/s41586-020-3021-2
[51] Garcia-Seisdedos H, Empereur-Mot C, Elad N, et al. (2017) Proteins evolve on the edge of supramolecular self-assembly. *Nature* 548:244-247. https://doi.org/10.1038/nature23320
[52] Lynch M, Hagner K (2015) Evolutionary meandering of intermolecular interactions along the drift barrier. *Proceedings of the National Academy of Sciences* 112:E30-E38. https://doi.org/10.1073/pnas.1421641112
[53] Wu Z, Waneka G, Broz AK, et al. (2020) MSH1 is required for maintenance of the low mutation rates in plant mitochondrial and plastid genomes. *Proceedings of the National Academy of Sciences* 117:16448-16455. https://doi.org/10.1073/pnas.2001998117
[54] Wu Z, Cuthbert JM, Taylor DR, et al. (2015) The massive mitochondrial genome of the angiosperm Silene noctiflora is evolving by gain or loss of entire chromosomes. *Proceedings of the National Academy of Sciences* 112:10185-10191. https://doi.org/10.1073/pnas.1421397112
[55] Havird JC, Sloan DB (2016) The Roles of Mutation, Selection, and Expression in Determining Relative Rates of Evolution in Mitochondrial versus Nuclear Genomes. *Molecular Biology and Evolution* 33:3042-3053. https://doi.org/10.1093/molbev/msw185
[56] Schmid-Siegert E, Sarkar N, Iseli C, et al. (2017) Low number of fixed somatic mutations in a long-lived oak tree. *Nature Plants* 3:926-929. https://doi.org/10.1038/s41477-017-0066-9
[57] Orr AJ, Padovan A, Kainer D, et al. (2020) A phylogenomic approach reveals a low somatic mutation rate in a long-lived plant. *Proceedings of the Royal Society B: Biological Sciences* 287:20192364. https://doi.org/10.1098/rspb.2019.2364
[58] Hofmeister BT, Denkena J, Colomé-Tatché M, et al. (2020) A genome assembly and the somatic genetic and epigenetic mutation rate in a wild long-lived perennial Populus trichocarpa. *Genome Biology* 21:259. https://doi.org/10.1186/s13059-020-02162-5
[59] Watson JM, Platzer A, Kazda A, et al. (2016) Germline replications and somatic mutation accumulation are independent of vegetative life span in Arabidopsis. *Proceedings of the National Academy of Sciences* 113:12226-12231. https://doi.org/10.1073/pnas.1609686113
[60] Wei W, Ho WC, Behringer MG, et al. (2022) Rapid evolution of mutation rate and spectrum in response to environmental and population-genetic challenges. *Nature Communications* 13:4752. https://doi.org/10.1038/s41467-022-32353-6
[61] Krašovec R, Richards H, Gifford DR, et al. (2017) Spontaneous mutation rate is a plastic trait associated with population density across domains of life. *PLOS Biology* 15:e2002731. https://doi.org/10.1371/journal.pbio.2002731
[62] Long H, Sung W, Kucukyildirim S, et al. (2018) Evolutionary determinants of genome-wide nucleotide composition. *Nature Ecology & Evolution* 2:237-240. https://doi.org/10.1038/s41559-017-0425-y
[63] Novák P, Guignard MS, Neumann P, et al. (2020) Repeat-sequence turnover shifts fundamentally in species with large genomes. *Nature Plants* 6:1325-1329. https://doi.org/10.1038/s41477-020-00785-x
[64] Kapusta A, Suh A, Feschotte C (2017) Dynamics of genome size evolution in birds and mammals. *Proceedings of the National Academy of Sciences* 114:E1460-E1469. https://doi.org/10.1073/pnas.1616702114
[65] Daubin V, Moran NA (2004) Comment on "The Origins of Genome Complexity". *Science* 306:978. https://doi.org/10.1126/science.1098469
[66] Lynch M, Conery JS (2004) Response to Comment on "The Origins of Genome Complexity". *Science* 306:978. https://doi.org/10.1126/science.1100559
[67] Wang Y, Obbard DJ (2023) Experimental estimates of germline mutation rate in eukaryotes: a phylogenetic meta-analysis. *Evolution Letters* 7:216-226. https://doi.org/10.1093/evlett/qrad027
[68] Xiong K, McEntee JP, Porfirio DJ, et al. (2017) Drift Barriers to Quality Control When Genes Are Expressed at Different Levels. *Genetics* 205:397-407. https://doi.org/10.1534/genetics.116.192567
[69] Traverse CC, Ochman H (2016) Conserved rates and patterns of transcription errors across bacterial growth states and lifestyles. *Proceedings of the National Academy of Sciences* 113:3311-3316. https://doi.org/10.1073/pnas.1525329113
[70] Bénitière F, Necsulea A, Duret L (2024) Random genetic drift sets an upper limit on mRNA splicing accuracy in metazoans. *eLife* 13:RP93629. https://doi.org/10.7554/eLife.93629
[71] Whitney KD, Boussau B, Baack EJ, et al. (2011) Drift and Genome Complexity Revisited. *PLoS Genetics* 7:e1002092. https://doi.org/10.1371/journal.pgen.1002092
