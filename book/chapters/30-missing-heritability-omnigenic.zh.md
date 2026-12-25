# 第 30 章 遗失遗传力与全基因模型

**地位：全基因组显著位点与基于家系的遗传力之间存在差距，已验证；这一差距大部分隐藏在许多小效应变异中，已验证（对人类身高已基本弥合）；稀有变异和被高估的家系估计构成剩余差距，部分验证；核心基因与外周基因的全基因模型，有争议。** 双生子和家系研究估计许多人类性状具有较高的遗传力，但早期全基因组关联研究（GWAS）检出的显著位点仅能解释其中一小部分。这一缺口即遗失遗传力。全基因模型试图解释为何关联信号散布在基因组的大部分区域：细胞调控网络高度互联，在相关细胞类型中表达的几乎所有基因，都会影响一小组核心基因。

本仓库相关条目：[infinitesimal-polygenic](../../theories/infinitesimal-polygenic/THEORY.md)、[rockman-qtn-versus-polygenes](../../theories/rockman-qtn-versus-polygenes/THEORY.md)、[berg-coop-polygenic-adaptation](../../theories/berg-coop-polygenic-adaptation/THEORY.md)、[lande-1975-mutation-maintained-va](../../theories/lande-1975-mutation-maintained-va/THEORY.md)、[missing-heritability-omnigenic](../../theories/missing-heritability-omnigenic/THEORY.md)。

## 30.1 内容与历史

### 30.1.1 理论的陈述

Wright 与 Fisher 将遗传力确立为可估计的群体参数，至今仍是理解选择响应与预测疾病风险的关键 [2, 95]。无穷小模型把性状视为极大量微小效应的累加，在数量遗传学中历史悠久，可严格推导为多位点孟德尔模型的极限 [3]。早期 GWAS 问世后，人们预期常见性状和疾病应有的遗传组分并未找到 [4]。数百个关联位点仅解释了家族聚集性的一小部分，剩余的遗失遗传力随之成为独立难题 [5]。学界由此提出两类解释。一类归因于 GWAS 统计功效不足，未能检出大量微效变异，也遗漏了稀有变异；另一类认为家系研究因基因互作、共享环境或假设不成立而高估了遗传力 [6]。围绕无亲缘关系个体，研究者陆续发展出多种方法，利用芯片、插补或全基因组测序中的单核苷酸多态性（SNP）估计狭义遗传力 h² [41]。但基于真实全基因组序列的模拟显示，这类 SNP 遗传力估计对潜在致因变异的频率、效应大小及连锁不平衡假设高度敏感 [41]。在最初十年里，GWAS 推动了群体遗传学与复杂性状遗传学、疾病生物学及新疗法转化的诸多发现；按当时预测，下一个十年的研究将推进至数百万份插补芯片样本与数十万份全基因组序列的规模 [39, 65]。

数量遗传学先将表型方差拆分为 VP = VG + VE，再将遗传方差细分为 VG = VA + VD + VI，其中 VA 为加性方差，VD 为显性方差，VI 为互作方差 [66, 77, 78]。广义遗传力定义为 H² = VG/VP。狭义遗传力写作 h² = VA/VP，直接决定选择响应 [2, 66]。SNP 遗传力 h²_SNP 指在无亲缘关系个体中，由一组给定 SNP 所标记的 VP 份额。GREML 借助基因组亲缘关系矩阵 A 估计该量，模型写作 Var(y) = A σ²_g + I σ²_e，进而得到 h²_SNP = σ²_g/(σ²_g + σ²_e) [9, 15, 64]。基因芯片只标记基因组的一部分。在无混杂且模型设定正确的前提下，除非测序数据找回未被标记的变异，否则 h²_SNP 构成 h² 的下界 [11, 64, 74]。因此，SNP 遗传力与双生子或家系 h² 对应不同参数；一旦显性或上位性对 VG 有贡献，两者也均不同于 H² [64, 72]。

Fisher 的无穷小模型将性状视为无穷多个微效位点的叠加，在孟德尔遗传下，子代育种值仍近似围绕中亲值呈正态分布 [1, 3]。多基因结构是这一图景的有限位点版本。数十乃至数万个致因变异各自效应微小，叠加后仍可产生近乎连续的性状 [3, 68]。全基因模型位于这一连续谱的极端，并给出了具体的机制解释：大部分遗传力由外周基因承担，它们通过对一小组核心基因的反式作用发挥影响 [7, 8]。

### 30.1.2 历史与关键论文

Fisher 在孟德尔遗传框架下解释了亲属之间的相关，引入方差作为变异性的度量，并将总方差拆解至各个成因 [1]。Wright 沿用同一方差分解思路，在豚鼠毛色斑驳中区分出遗传与环境效应 [95]。随后，Kempthorne 与 Cockerham 写出存在显性和上位性时的亲属协方差，阐明异卵双生子或全同胞相关未必等于 h² 的一半 [77, 78]。以身高为例，截至 2010 年已鉴定出约 40 个变异，合计仅解释约 5% 的变异，而双生子遗传力约为 80% [6, 74]。不久后，Yang 等在 3925 名无亲缘关系个体中利用 294,831 个 SNP 估算出 0.45（标准误 = 0.08）的身高方差解释率，证明大量遗失遗传力隐匿于未达全基因组显著阈值的变异中 [9, 97]。2017 年，Boyle、Li 与 Pritchard 提出全基因模型，指出关联信号散布在基因组的大部分区域，包括众多与疾病无明显联系的基因附近；因为在疾病相关细胞中表达的所有基因都能影响核心基因的功能，大部分遗传力实际来自核心通路之外的基因 [7]。两年后，形式化模型随之问世。Liu、Li 与 Pritchard 提出，外周基因的弱反式 eQTL 效应经由核心基因的表达发挥作用 [8]。在他们 2019 年的形式化模型中，遗传贡献被拆分为直接的核心基因效应与间接的外周反式效应；一旦核心基因倾向于受到共同调控，外周变异便会被放大，直至微弱的反式效应驱动几乎全部遗传方差 [8]。

## 30.2 预测

### 30.2.1 遗传力是隐藏的，而不是遗失的

若大部分遗传力隐匿在许多小效应中，同时拟合全部 SNP 解释的方差就应远超显著位点，且随着样本扩大，显著位点捕获的遗传力也会随之上升（图 30.2） [9, 10]。测序数据应进一步缩小差距。在这一结构下，标记体系从芯片改进至插补乃至全基因组测序时，h²_SNP 应逐步向家系 h² 靠拢（图 30.3） [11, 64, 74]。按等位基因频率和连锁不平衡对 SNP 分箱的估计量，对致因结构假设较不敏感 [41]；一种闭式的生物样本库规模估计量则在解析推导和模拟中对不同遗传结构均保持稳健 [42]。由这些效应构建的多基因分数，其预测准确度应随样本量和 h² 上升，并随独立位点数目增多而下降 [71, 80]。

### 30.2.2 稀有变异

若致因变异比芯片 SNP 更为稀有，全基因组测序数据便应找回芯片遗漏的遗传力 [11, 12]。负选择也指向同一方向。处于低连锁不平衡中的低频变异表现出明显的遗传力富集，改变蛋白质的变异富集更强 [11]；只要样本足够大，研究者就能在多基因人类表型中发现具有中到大效应的稀有和低频编码变异 [40]。

### 30.2.3 分母被高估

若家系估计因互作或共享环境而偏高，避开这些偏差的方法就应给出更低的遗传力（图 30.1 和图 30.3） [13, 14]。经典双生子对照常以 2(r_MZ − r_DZ) 估计 h²。该公式假定两类双生子环境相同、随机交配，且不存在随亲缘关系升高而增多的额外共享环境 [2, 72, 98]。一旦同卵双生子比异卵双生子共享更多环境，共享环境会同时抬高两个相关，从而抬高 h² [98]。选型交配则会使异卵双生子和其他同胞的遗传相关高于二分之一，忽略选型的双生子对照容易误分配加性方差 [69, 76]。此外，显性和上位性使 H² 高于 h²，令家系内的相似性看起来大于 GWAS 所能标记的加性方差 [13, 77, 78]。

### 30.2.4 全基因结构

若全基因模型成立，关联信号应覆盖基因组大部分区域，大部分遗传力则来自核心通路之外的基因 [7, 8]。按照这一假说，互联的调控网络使疾病相关细胞中表达的所有基因都有可能影响核心基因功能 [7]；分层 LD score 回归已在 48 个性状的 34 个中，检出组织特异性表达基因附近的遗传力富集 [53]。在形式化模型中，表型取决于 M 个核心基因的表达，写作 Yi − Ȳ = Σ_j γ_j (x_ij − x̄_j) + ε_Yi，性状方差随之拆分为核心基因的顺式方差、核心基因的反式方差以及核心基因之间的遗传协方差 [8]。对典型基因而言，约 70% 的表达遗传力来自反式作用，文献范围为 60–90%（图 30.4） [8]。协同调控决定了最终占比。若核心基因不受共同调控，约 30% 的性状遗传力位于核心基因的顺式区域，70% 来自反式作用，且主要归于外周基因；一旦核心基因受到共同调控，协方差项便能将反式份额推向接近 100% [8]。

![图 30.5](../figures/ch30/fig30_5_omnigenic_core_peripheral_genes.png)

**图 30.5. 全基因模型：核心基因、外围调控网络与遗传力拆分。** (a) 性状相关细胞类型内的细胞调控网络 [7, 8]。少数核心基因通过直接的顺式（cis）与编码效应作用于决定复杂性状或疾病表型的直接生物学通路；而同一细胞中表达的数千个外围基因则通过高度互连的调控网络（转录因子、信号通路与染色质调控）施加微弱的反式（trans）-eQTL 效应，汇集并间接扰动核心基因表达。(b) 遗传方差与狭义遗传力（h²）的组成拆分 [7, 8]。尽管核心基因通常具有更大的单 SNP 效应并常表现为排名靠前的 GWAS 显著位点，但其在总遗传力中只占较小份额（示意约 15–20%）；当核心基因受到协同调控时，分布于全基因组的数千个微弱外围 trans 效应会被放大并累加，从而主导总遗传力（示意约 80–85%）。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [7, 8]。

## 30.3 支持证据

### 30.3.1 所有 SNP 一起

在 3925 名无亲缘关系个体中联合拟合 294,831 个 SNP，解释了身高 45% 的方差（0.45，标准误 = 0.08）；大部分遗传力并未真正遗失，只是单个效应过小，通不过严格的显著性检验，因而未被发现 [9]。这一算法已集成于 GCTA 软件中 [15]。在后续用于测序分析的同一样本中，SNP GREML 给出的身高估计为 0.48（标准误 = 0.02） [11]。扩展至 44,126 名无亲缘关系个体的约 1700 万个插补变异后，GREML-LDMS 测得插补变异解释身高方差的 55.5%（标准误 = 2.3%）；校正插补标记不完全后，作者将身高遗传力推算在 60–70% 区间 [74]。针对六种疾病，表型相关与基因型相关回归估计常见变异解释 41–68% 的遗传力（平均 60%） [16]。此后提出的易患性尺度方法，将同一 SNP 遗传力思路推广至病例对照疾病数据 [79]。基于真实全基因组序列的模拟比较显示，按次要等位基因频率和连锁不平衡对 SNP 分箱，在芯片、插补和测序数据上均对遗传结构假设和混杂因素保持较低敏感性 [41]。上述已发表的身高估计汇总于图 30.3。

### 30.3.2 以身高为检验

在 253,288 人中，697 个显著变异解释了身高遗传力的五分之一，全部常见变异合计捕获 60%，提示存在数千个致因变异 [10]。此后一项约 70 万人的荟萃分析检出 3290 个近独立身高 SNP，解释身高方差的 24.6%（标准误 = 1.3%），对应常见 SNP 遗传力为 48.3%（标准误 = 3.7%） [94]。当样本增至 540 万人时，12,111 个独立显著 SNP 几乎解释了身高的全部常见 SNP 遗传力。它们聚集成 7209 个区段，覆盖基因组的约 21% [17]。在样本外检验中，这 12,111 个 SNP 在欧洲血统人群中解释了 40% 的表型方差，全部 HapMap 3 SNP 则解释 45% [17]；另有 83 个次要等位基因频率为 0.1–4.8% 的编码变异，每个等位基因的效应最高达 2 厘米 [40]。

### 30.3.3 是多基因性，而不是混杂

LD Score 回归证实，许多大型 GWAS 中检验统计量的膨胀主要源于多基因性 [18]。精神分裂症至少 71% 的 1 Mb 区域含至少一个风险变异 [19]。在 UK Biobank 的 28 个性状中，平均 6% 的 SNP 具有非零效应，合计解释 22% 的表型方差 [20]。对 32 项 GWAS 拟合正态混合模型后，不同性状的多基因程度差异悬殊：精神疾病和心理健康性状的多基因性最强，呈现连续的小效应分布；包括主要慢性病在内的其余多数性状，则表现出不同效应量级的聚集格局 [43]。

### 30.3.4 稀有变异

对 25,465 名无亲缘关系个体开展全基因组测序后，身高遗传力升至 0.68（标准误 = 0.10），体重指数遗传力达 0.30（标准误 = 0.10），信号富集于低连锁不平衡中的低频变异，表明稀有变异是剩余遗失遗传力的主要来源之一 [11]。同一分析显示，MAF < 0.1 且处于低连锁不平衡中的变异解释了身高方差的 0.31，处于高连锁不平衡中的同类变异仅解释 0.03 [11]。一篇配套短文指出，0.68 与家系估计之间的剩余差距，归因于更稀有的变异及残余的家系偏差 [99]。外显子组数据给出了编码区的份额。在 394,783 份 UK Biobank 外显子组的 22 个性状中，稀有编码变异负荷平均解释 1.3%（标准误 = 0.03%）的表型方差 [44]；454,787 份 UK Biobank 外显子组共发现 564 个性状相关基因，其中 91% 的稀有变异关联独立于常见变异信号 [45]。

### 30.3.5 有偏的家系估计

在 54,888 名父母双方均有基因型的冰岛人中，亲缘不平衡回归避开了大部分环境偏差，估得身高遗传力为 55.4%（标准误 = 4.4%），受教育程度为 17.0%（标准误 = 9.4%），提示另一些估计受到了环境效应抬高（图 30.1 和图 30.3） [14]。相比之下，八国成年身高双生子研究在 AE 模型下估得男性遗传力为 0.87–0.93，女性在 ACE 模型下为 0.68–0.84，反映出女性具有更大的共享环境分量 [75]。身高常用的家系或双生子值约为 0.80 [6, 74]。此外，父母未传递的等位基因仍会影响子女；在受教育程度中，未传递多基因分数的效应可达已传递分数效应的 29.9% [21]。在 24,662 对配偶中，伴侣在身高相关位点上的遗传相关为 0.200（标准误 = 0.004），与 0.201 的表型相关吻合 [69]。一项涉及约 300 万人的受教育程度 GWAS 发现，控制父母多基因指数后的直接效应约占多基因指数与受教育程度及其他表型关联的一半，同时伴随强烈的配偶选型交配 [62]。跨性状选型交配同样普遍，并会抬高遗传相关估计 [76]。在 UK Biobank 的 860 亿对个体中，无亲缘关系个体对的表型协方差贴合 SNP 遗传力，近亲对则贴合系谱遗传力；全同胞身高估计（0.66，标准误 = 0.07）在计入选型交配后，与近亲估计（0.82，标准误 = 0.04）相符 [93]。

### 30.3.6 功效充足的杂交

大型酵母杂交群体检验了 46 个性状。检出的位点几乎解释了其可遗传变异中的全部加性部分 [22]。

### 30.3.7 选择使遗传结构变平

负选择清除关键区域中的大效应突变，仅留下散布在数千个次要区域中的常见关联，使遗传力在常见 SNP 中的分布比在低频 SNP 中均匀约四倍 [23]。在 56 个性状中，低连锁不平衡 SNP 的单位点遗传力更大，最年轻的 20% 常见 SNP 解释的遗传力是最年老 20% 的 3.9 倍 [92]。28 个性状中有 23 个出现负选择特征 [20]。这一格局符合性状变异同步影响适合度的模型 [12, 24]。在 33 个性状中，选择约束还阻止了功能重要区域携带致因效应大幅增大的常见 SNP [23]；上述出现负选择特征的 23 个 UK Biobank 性状涵盖生殖、心血管、人体测量性状及受教育程度 [20]。

## 30.4 反面证据与难点

### 30.4.1 互作与分母

常规总遗传力估计默认不存在上位性。在互作模型下，总遗传力可能小得多；若克罗恩病涉及三条通路，其遗失遗传力的 80% 便可能来自互作 [13]。但经验汇总指向另一面：加性方差通常占遗传方差的一半以上，甚至常接近 100% [25]；覆盖 17,804 个性状的双生子数据中，69% 的性状符合纯加性遗传变异模型 [26]。在酵母杂交群体中，基因间互作对遗传力的贡献因性状而异，从接近零延伸至约 50% [22]。

### 30.4.2 SNP 遗传力有自己的偏差

基于 SNP 的估计同样有偏差。这类方法对 SNP 间不均匀的连锁不平衡高度敏感，偏差方向取决于遗传结构 [27]。按次要等位基因频率、连锁不平衡及基因型确定性对 SNP 加权的 LDAK 模型，在 19 个性状中给出的常见 SNP 遗传力估计平均比 GCTA 高出 43% [73]。在病例对照设计下，限制性最大似然法会低估常见变异贡献的遗传力 [16]。全基因组序列模拟进一步证实了结果对致因变异频率、效应大小和连锁不平衡假设的强敏感性 [41]；在 22 个 UK Biobank 性状中，现有生物样本库规模方法与一种不依赖遗传结构的闭式估计量相比，差异最高可达 30% [42]。

### 30.4.3 核心基因难以找到

全基因模型假定每种疾病的核心基因数量相对较少；质疑者认为这可能低估了生物学的复杂性，搜寻核心基因不应主导实验设计 [28]。生物学效应最关键的基因，常与常见变异关联最强的基因并不重合 [23]。目前已识别的顺式 eQTL 仅解释一小部分 GWAS 信号。GWAS 位点与顺式 eQTL 位点在距转录起始位点的距离、选择约束及调控复杂性上存在系统性差异，提示两者偏向不同类型的变异 [47]。即便是生物学机制相对清晰的三个分子性状（尿酸、IGF-1 和睾酮），其领先通路也仅解释约 10% 的 SNP 遗传力，其余大部分仍由约 4000–12,000 个致因变异构成的多基因背景承担 [67]。这一格局虽支持遗传力扩散至核心基因之外，却无法单凭自身指出哪些外周基因在反式起作用 [8, 67]。

### 30.4.4 大效应候选基因没有重复出来

历史上十八个抑郁症候选基因各被研究过十次以上。在 62,138 到 443,264 人的样本中，它们均未表现出明确关联。其与抑郁症的联系也不比其他基因更强 [29]。

### 30.4.5 可迁移性

这 12,111 个身高 SNP 在欧洲血统人群中解释约 40% 的表型方差，在其他血统中降至约 10–20% [17]；全基因模型也被用以解释多基因分数为何跨群体迁移效果不佳 [30]。2008–2017 年间，67% 的多基因评分研究仅使用欧洲血统参与者，研究非洲、西班牙裔或原住民队列的仅占 3.8% [55]；现有多基因风险分数在欧洲血统个体中的准确度比其他血统高出数倍 [54]。迁移受阻可拆分为三个独立原因：连锁不平衡改变了追踪致因变异的标签 SNP，次要等位基因频率改变了该变异承载的方差 2p(1 − p)β²，环境及基因与环境互作则改变了检验分数的表型尺度 [54, 56, 61]。分数构建方式也影响预测准确度。聚类、收缩和发现样本的选择都会左右最终表现 [81, 82]。对于行为性状，多基因分数可能将直接遗传效应与间接的父母效应、群体效应混在一起，因此可迁移的分数并不自动等同于可迁移的因果模型 [96]。

## 30.5 地位与理由

### 30.5.1 地位标签及其理由

**差距：已验证。** 早期 GWAS 位点仅解释家系遗传力的一小部分 [5, 6]。**隐藏在许多小效应中：已验证，** 因为全部 SNP 联合解释的方差远超显著位点 [9, 16]，检验统计量的膨胀源于多基因性而非混杂 [18]，且就身高而言，与常见 SNP 遗传力的差距已经弥合 [10, 17]。**稀有变异和有偏的家系估计构成剩余差距：部分验证** [11, 14, 21]；互作虽有可能，但数据显示遗传方差仍以加性为主 [13, 25, 26]。**全基因模型：有争议。** 关联信号高度分散已得到充分确立 [19, 20]，但少数核心基因与大量外周基因的具体划分至今仍有争论 [8, 23, 28]。

### 30.5.2 什么结果会改变判断

若超大规模 GWAS 解释的方差在远低于 SNP 遗传力的水平即不再增长，或者家系内设计确认了高额双生子估计而测序数据未能带来新增解释，大部分遗失遗传力隐匿于微效变异的结论就会被削弱。编码变异对遗失遗传力的贡献有限。在 22 个 UK Biobank 性状中，稀有编码变异负荷平均仅解释 1.3%（标准误 = 0.03%）的表型方差 [44]。在调控机制层面，GWAS 位点与顺式 eQTL 位点的系统性差异提示两者偏向不同类型的变异，支持在推进新 eQTL 研究的同时采用互补的功能研究手段 [47]。在预测应用上，多基因分数的准确度沿遗传血统连续体持续下降，在 84 个性状中与遗传距离的 Pearson 相关系数为 −0.95 [58]。

## 30.6 植物、作物与葡萄

### 30.6.1 遗传结构各不相同

在拟南芥中，针对 107 个表型的 GWAS 找到许多大效应的常见等位基因，这与人类 GWAS 迥异，不过群体结构使真假关联难以分开 [31]。玉米开花期则呈现相反格局。对 5000 个重组自交系近 100 万株植物的分析表明，该性状缺乏单个大效应位点，由众多小效应位点共同控制，一个简单的加性模型即可准确预测开花期 [32]。在 517 个水稻地方品种中，为 14 个农艺性状定位到的位点平均解释约 36% 的表型方差 [33]。

### 30.6.2 基因组预测

育种者不必逐一找出所有位点。模拟研究表明，采用贝叶斯方法同时估计约 50,000 个标记单倍型的效应，预测遗传值的准确度可达 0.85；若仅纳入最大效应位点，准确度则降至 0.32 [34]。基因组选择将标记效应当作随机效应，具体或借助基因组亲缘关系矩阵（如 GBLUP），或采用收缩先验（如贝叶斯字母方法） [83, 90, 91]。对连续性状，Daetwyler、Villanueva 与 Woolliams 给出准确度上界 r_gĝ = √[λ h² / (1 + λ h²)]，其中 λ = n_P/n_G 为每个位点的表型记录数 [71]。据此可知，准确度随样本量和 h² 上升，并随独立位点数目增加而下降 [71, 87]。在玉米育种中，全基因组预测被用以捕获标记辅助选择会漏掉的小效应位点 [85]。对优良热带水稻品系而言，预测准确度取决于性状结构、训练群体组成、标记数目和统计模型 [86]。多篇作物基因组选择综述将同样几项数量遗传学参数（h²、训练规模、亲缘关系和标记密度）视为决定玉米、水稻、小麦及其他作物准确度的主控因素 [70, 84, 88, 89]。

### 30.6.3 葡萄

在测定了 127 个表型性状的 279 个葡萄品种群体中，更密的标记提高了 SNP 解释的遗传方差比例，共检出 489 个可靠位点，半数响应变量的预测准确度超过 0.42 [35]。跨群体评估显示，杂交组合均值的基因组预测平均能力达 0.6，组合内部则为 0.26 [36]。对一个包含 3000 个个体、约 90,000 个 SNP 的有结构葡萄群体进行模拟发现，预测准确度介于 0.2 到 0.9 之间，利用核心种质训练联合 GWAS 与基因组选择模型时表现最佳 [100]。在两个实际育种计划中，GBLUP 的平均预测能力为 0.41 和 0.44，各性状范围为 0.04 到 0.87 [101]。结构变异在葡萄中贡献可观。纳入葡萄泛基因组中的结构变异后，估计的遗传力平均提高 22.78% [37]；在杂合的无性繁殖作物中，部分隐藏遗传力可能位于 SNP 芯片无法标记的变异中。

## 30.7 用公开数据检验

### 30.7.1 数据

检验上述理论可依托三类公开资源。它们包括身高和其他性状的 GWAS 汇总统计量 [10, 17]、来自生物样本库和家系队列的个体水平数据 [11, 14]，以及公开的植物群体 [31, 33, 35]。

### 30.7.2 工具

常用分析工具涵盖关联、遗传力估计与预测。具体软件和方法包括用于关联分析和质量控制的 PLINK [38]、估计 SNP 遗传力的 GCTA [15]、连锁不平衡加权亲缘关系方法 [27]、LD Score 回归 [18] 以及基因组预测模型 [34]。

### 30.7.3 分析

(1) 对比显著位点解释的方差与全部 SNP 给出的 SNP 遗传力 [9]。(2) 核验统计量膨胀源于多基因性而非分层 [18]。(3) 比较芯片 SNP、测序数据和家系内设计给出的遗传力（图 30.3） [11, 14, 74]。(4) 在基因集间划分遗传力，检验少数核心基因是否承担很大份额，并比较表达遗传力的顺式与反式贡献（图 30.4） [7, 8, 23]。脚本 [`scripts/ch30_missing_heritability_figures.py`](../scripts/ch30_missing_heritability_figures.py) 展示了显著位点中的遗传力份额如何取决于样本大小和致因变异数目（图 30.2）。

### 30.7.4 什么结果会推翻理论

两类反例足以推翻隐藏遗传力解释。其一，在超大样本 GWAS 中，显著位点的遗传力远低于 SNP 遗传力时便停止增加；其二，家系内设计确认了高额双生子估计，而测序数据未能带来新增解释。

## 30.8 近年新发现（2015–2026）

### 30.8.1 常见变异 GWAS 的饱和与稀有变异的贡献

2014 年，一项涉及 253,288 人的 GWAS 发现 697 个显著变异，解释成年身高遗传力的五分之一，全部常见变异合起来捕获 60% [10]。到 2022 年，一项涵盖不同血统、规模达 540 万人的 GWAS 表明，12,111 个独立 SNP 几乎解释了身高的全部基于常见 SNP 的遗传力，它们聚集成 7209 个不重叠区段，平均长度约 90 kb，覆盖基因组的约 21% [17]。在样本外检验中，这些 SNP 在欧洲血统人群中解释了 40% 的表型方差（HapMap 3 SNP 为 45%），在其他血统中则为约 10–20%（14–24%），表明欧洲血统人群已达到饱和，其他血统仍需进一步研究 [17]。基于 32 项 GWAS 的正态混合模型预测，捕获大部分 GWAS 遗传力所需的样本量跨越数十万至数百万，具体取决于效应大小的分布 [43]。序列模拟揭示了估计量的敏感性。这类模拟表明，SNP 遗传力估计量对频率、效应大小和连锁不平衡假设敏感，按次要等位基因频率和连锁不平衡分箱的方法受影响较小 [41]；在 22 个 UK Biobank 性状中，现有生物样本库规模方法与一种不依赖遗传结构的闭式估计量相比，差异最高达 30% [42]。转向更稀有的等位基因后，83 个编码变异（次要等位基因频率 0.1–4.8%）每个等位基因改变成年身高最高达 2 厘米 [40]。25,465 名无亲缘关系欧洲血统个体的全基因组序列给出的遗传力估计为身高 0.68（标准误 0.10）和体重指数 0.30（标准误 0.10），并富集于低连锁不平衡中的低频变异，提示稀有变异仍是遗失遗传力的主要来源之一 [11]。对 454,787 名 UK Biobank 参与者的外显子组测序发现 564 个基因与 3994 个健康相关性状关联（P ≤ 2.18 × 10⁻¹¹），其中 91% 的稀有变异信号独立于常见变异信号 [45]。但在 394,783 份 UK Biobank 外显子组的 22 个性状中，稀有编码变异负荷平均仅解释 1.3%（标准误 = 0.03%）的表型方差，且主要来自极稀有的功能丧失变异；对精神分裂症和双相情感障碍也仅约 2%，表明编码变异对遗失遗传力的贡献有限 [44]。

### 30.8.2 GWAS 信号与表达 QTL 的错配

GTEx 第 8 版图谱分析了来自 838 名死后捐献者 49 种组织的 15,201 份 RNA-sequencing 样本，在几乎所有基因中均检出基因表达与剪接的顺式及反式调控关联，并指明细胞类型组成是理解组织调控的关键 [49]。eQTLGen 队列分析了 31,684 名参与者的血液样本，在 88% 的基因中检出顺式 eQTL，在 10,317 个受检性状相关变异中检出 37% 具有远端反式 eQTL，较低的反式重复率部分反映了统计功效不足和细胞类型混杂，同时有 13% 基因的表达与 1263 个表型的多基因分数相关 [50]。通过分层 LD score 回归将表达数据与 48 个性状（平均 N = 169,331）的 GWAS 汇总统计量整合后，34 个性状在特异性表达基因附近表现出组织特异性遗传力富集（FDR < 5%） [53]。但表达数据与 GWAS 信号的重合度偏低。在三种主要免疫细胞亚群中，联合似然框架仅在约 25% 的受检位点上发现自身免疫疾病位点与 eQTL 共享遗传效应，提示多数风险机制不太可能涉及基础基因表达的变化 [52]。将中介表达分数回归应用于 42 个性状（平均 N = 323,000）和 48 种 GTEx 组织表明，平均只有 11 ± 2% 的遗传力经由所测基因表达水平介导 [51]。在编码变异影响复杂性状或其孟德尔对应性状的 220 组基因与性状配对中，基线表达的提示比例普遍偏低：通过共定位仅关联到 8% 的基因，通过转录组范围关联占 2%，通过调控注释和距离方法占 4% [48]。一篇综述指出，依赖机会性获取的成人死后样本调查，容易漏掉疾病相关细胞状态中动态且具情境特异性的调控 [46]。此外，顺式 eQTL 聚集在约束较松、调控较简单的基因转录起始位点附近，GWAS 位点却多位于受强约束且调控格局复杂的基因周边，自然选择阻碍了功能相关 eQTL 的发现 [47]。

### 30.8.3 多基因分数在不同血统间的可迁移性

2008–2017 年间，67% 的多基因评分研究仅使用欧洲血统参与者，19% 仅使用东亚血统参与者，3.8% 研究了非洲、西班牙裔或原住民队列，源自欧洲人群的分数在非欧洲样本中表现明显更差（非洲血统：t = −5.97，df = 24，p = 3.7 × 10⁻⁶） [55]。由于现有多基因风险分数在欧洲血统个体中的准确度比其他血统高出数倍，当前的临床使用可能会加剧健康不平等 [54]。在那项 540 万人的身高 GWAS 中，不同血统间相近的效应量表明，连锁不平衡和等位基因频率差异很可能解释了所解释方差从欧洲血统的 40% 跌至其他血统约 10–20% 的落差 [17]。建模估计显示，对于体重指数和 2 型糖尿病，连锁不平衡与次要等位基因频率差异解释了基于欧洲人群的分数在非洲血统中相对准确度损失的 70–80%，提示各大洲之间共享了大部分常见致因变异 [56]。这种衰减在洲内同样明显。在 UK Biobank 的 245 个性状中，用西北欧人群训练的分数在欧洲内部即出现准确度下降，并在九个次大陆血统群体中随遗传距离成比例下滑 [57]。在 ATLAS（n = 36,778）和 UK Biobank（n = 487,409）的 84 个性状中，准确度随遗传距离持续下降（平均 Pearson 相关系数 −0.95）；采用基于 UK Biobank 英国白人训练的模型时，ATLAS 欧洲血统个体中最近与最远十分位之间的准确度下降了 14% [58]。即便在单个 UK Biobank 血统群体内，准确度也取决于社会经济地位、年龄、性别和 GWAS 设计 [63]；在约 300 万人中，受教育程度多基因指数解释了 12–16% 的方差，但控制父母指数后的直接效应约占其关联幅度的一半 [62]。在全基因模型下，Mathieson 论证大多数 GWAS 变异的效应在群体间存在差异，这可能将部分分数限制在相匹配的血统和环境中 [30]。多群体算法正着力缩小这一差距。PRS-CSx 通过共享的连续收缩先验耦合多群体汇总统计量，改进了非欧洲人群中数量性状与精神分裂症的预测 [59]。PolyPred 将功能信息精细定位与 BOLT-LMM 结合，在 49 个 UK Biobank 性状中带来了 +7%（南亚人）至 +32%（非洲人）的提升；进一步纳入 Biobank Japan 数据的 PolyPred+，在东亚人的 23 个性状中比 BOLT-LMM 提升了 +24%（比 PolyPred 提升了 +12%） [60]。2024 年的一篇综述概括了限制全球人群间可迁移性的遗传因素和可改变的风险因素 [61]。

## 30.9 常见错误

- 忽视遗传力的群体属性，忘记它衡量的是特定群体内基因与环境的相对贡献 [2]。
- 将显著位点解释的方差等同于全部遗传贡献 [9]。
- 轻信报告大效应的小样本候选基因研究 [29]。
- 误以为单一血统构建的多基因分数在另一血统中同样有效 [17, 30]。

## 30.10 未解决的问题

### 30.10.1 剩余差距有多少来自稀有变异，有多少来自被高估的家系估计？

早期解释将未检测到的稀有变异与被高估的家系估计对立起来 [6]。两类线索目前均有数据支持。25,465 名无亲缘关系欧洲血统个体的全基因组测序数据给出身高遗传力估计 0.68 和体重指数遗传力估计 0.30，指向处于低连锁不平衡中的稀有变异是剩余遗传力的主要来源之一 [11]；但在 22 个 UK Biobank 性状中，稀有编码变异负荷平均仅解释 1.3%（标准误 = 0.03%）的表型方差 [44]。另一端，控制父母指数后的直接效应约占受教育程度多基因指数关联的一半 [62]。

### 30.10.2 核心基因能否被识别出来，它们是否承担可测的遗传力份额？

全基因模型提出互联网络将表达的基因与核心基因联系起来 [7]，并在形式上将遗传贡献划分为直接的核心基因效应和间接的外周反式效应 [8]。质疑者则认为，假定核心基因数目相对较少可能低估常见疾病的复杂性，不应主导实验设计 [28]。现有证据尚未给出定论。尽管 48 个性状中有 34 个在组织特异性表达基因附近存在遗传力富集 [53]，GWAS 位点与顺式 eQTL 指向的却是系统性不同的变异类别 [47]。

### 30.10.3 为什么拟南芥这样的自交植物比异交的玉米表现出更多大效应位点？

两种植物的遗传格局截然不同。在拟南芥中，107 个表型的 GWAS 找到许多大效应的常见等位基因，不过群体结构使真关联难以与假关联分开 [31]。反观玉米，5000 个重组自交系近 100 万株个体的分析表明，开花期存在众多小效应位点，并无单个大效应位点 [32]。

### 30.10.4 葡萄性状的遗传力有多少位于结构变异和半合子区域？

针对 279 个葡萄品种 127 个性状的分析表明，更密的标记提高了 SNP 解释的遗传方差比例，并识别出 489 个可靠位点 [35]。结构变异进一步推高了遗传力估计。纳入葡萄泛基因组中的结构变异使估计的遗传力平均提高了 22.78% [37]。

### 30.10.5 稀有变异最终能解释多少遗传力？

在拥有全基因组序列的 25,465 名无亲缘关系欧洲血统个体中，估计的遗传力达到身高 0.68（标准误 0.10）和体重指数 0.30（标准误 0.10），并在低连锁不平衡中的低频变异里富集，提示稀有变异对仍然遗失的遗传力有主要贡献 [11]。对 454,787 名 UK Biobank 参与者的外显子组测序发现 564 个性状相关基因，其中 91% 的稀有变异信号独立于常见变异信号 [45]；另有 83 个频率为 0.1–4.8% 的编码变异，每个等位基因改变身高最高达 2 厘米 [40]。但稀有编码变异的整体份额偏低。在 22 个 UK Biobank 性状中，稀有编码变异负荷平均仅解释 1.3%（标准误 = 0.03%）的表型方差 [44]。稀有变异究竟能解释多少总遗传力，有待捕获非编码稀有变异的大型多血统全基因组数据集作答。

### 30.10.6 全基因模型能否被检验？

Boyle、Li 与 Pritchard 提出，互联的调控网络使疾病相关细胞中表达的所有基因都有可能影响核心基因 [7]；Liu、Li 与 Pritchard 将其形式化为直接的核心基因效应，叠加经由外周基因介导、作用于共同调控核心基因的弱反式 eQTL 效应 [8]。质疑者认为，假设核心基因数目相对较少可能低估常见疾病的复杂性，不应主导实验设计 [28]。经验数据仍存在明显缺口。尽管 48 个性状中有 34 个在组织特异性表达基因附近存在遗传力富集 [53]，但在 220 组具有孟德尔对应性状的基因与性状配对中，基线表达仅提示与 2–8% 的基因有关 [48]；同时，GWAS 位点与顺式 eQTL 位点在约束和调控复杂性上存在系统性差异 [47]，成人死后调查也容易漏掉动态的情境特异性调控 [46]。核心与外周的划分能否给出可证伪预测，需依托疾病相关细胞状态中的系统扰动实验与动态反式 eQTL 定位加以检验。

### 30.10.7 如何改进跨血统预测？

2008–2017 年间，67% 的多基因评分研究仅使用欧洲血统队列 [55]。分数准确度在欧洲内部及不同血统群体间随遗传距离成比例下降 [57]，并沿遗传血统连续体持续走低 [58]。建模估计表明，对于体重指数和 2 型糖尿病，连锁不平衡和次要等位基因频率差异解释了基于欧洲人群的分数在非洲血统中相对准确度损失的 70–80% [56]；即便在同一血统群体内，准确度也会因社会经济地位、年龄、性别和 GWAS 设计而异 [63]。多种统计方法正尝试弥补这一差距。PRS-CSx 等多群体汇总统计量方法 [59]，以及 PolyPred 和 PolyPred+ 等功能信息精细定位方法 [60]，均改进了非欧洲人群的预测；2024 年的一篇综述则同时指出了遗传和可改变的障碍 [61]。跨血统预测差距能缩小到何种程度，取决于更大规模的多元化 GWAS、血统连续体建模及精细定位的推进。

## 图

![图 30.1](../figures/ch30/published/young2019_fig1.png)

**图 30.1.** 冰岛 RDR 和同胞回归（Sib-Regression）给出的遗传力估计与瑞典双生子研究的比较。误差线给出估计的 95% 置信区间。估计值取自 Young 等 2018 年的研究。RDR 和同胞回归的估计来自冰岛样本，瑞典双生子的估计取自利用瑞典双生子登记库的多篇论文。原图注中的参考文献编号已替换为作者名或删去。原样转载自 Young AI (2019) Solving the missing heritability problem. *PLOS Genetics* 15:e1008222, Figure 1. https://doi.org/10.1371/journal.pgen.1008222。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 30.2](../figures/ch30/fig30_2_gwas_capture.png)

**图 30.2.** (a) 随 GWAS 样本增大，全基因组显著变异承担的 SNP 遗传力（h² = 0.5）份额；遗传力分布在 1,000、10,000 或 100,000 个独立致因变异上，各变异的贡献服从指数分布；一个变异的期望检验统计量达到 P = 5 × 10⁻⁸ 的阈值时，记为被找到。数值仅作示意。(b) 模型说明了什么。用 [`scripts/ch30_missing_heritability_figures.py`](../scripts/ch30_missing_heritability_figures.py) 生成；计算是确定性的。

![图 30.3](../figures/ch30/fig30_3_height_heritability_estimators.png)

**图 30.3.** 人类身高方差份额的已发表估计。(a) 双生子或家系 h² 常被引用为 0.80。全基因组测序 GREML-LDMS 在 25,465 名无亲缘关系者中给出 0.68（标准误 = 0.10）。插补 GREML-LDMS 在 44,126 名无亲缘关系者中给出 0.555（标准误 = 0.023）。亲缘不平衡回归在 54,888 名冰岛人中给出 0.554（标准误 = 0.044）。芯片 GREML 在 3925 名无亲缘关系者中给出 0.45（标准误 = 0.08），测序样本中的 SNP GREML 给出 0.48（标准误 = 0.02）。误差线为已发表的标准误。(b) 各估计量包含什么。家系和双生子估计可能被共享环境和选型交配抬高。芯片和测序估计只找回所用变异标记到的方差。RDR 使用孟德尔分离，低于常用的双生子值。用 [`scripts/fig30_3_height_heritability_estimators.py`](../scripts/fig30_3_height_heritability_estimators.py) 生成。

![图 30.4](../figures/ch30/fig30_4_omnigenic_cis_trans.png)

**图 30.4.** Liu、Li 和 Pritchard 全基因模型下的顺式与反式份额。(a) 典型基因约 30% 的表达遗传力为顺式、70% 为反式；反式份额的文献范围为 60–90%，该文采用 70%。如果核心基因不受共同调控，同样的 30/70 划分适用于性状遗传力，反式份额主要来自外周基因。(b) 核心基因直接作用于性状。外周基因以反式起作用。如果核心基因受到共同调控，反式效应可以承担几乎全部性状遗传力；该文把这一范围表述为 70% 到接近 100%，而不是单一的点估计。用 [`scripts/fig30_4_omnigenic_cis_trans.py`](../scripts/fig30_4_omnigenic_cis_trans.py) 生成。

## 补充图（开放来源）

以下附图取自开放获取论文、Wikimedia Commons 和公有领域来源。每条图注均标明了出处与许可。

![图 30.6](../figures/external/grapegwas2024_fig3_manhattan.jpg)

**图 30.6.** 葡萄（*Vitis vinifera*）采前与采后性状全基因组关联分析的环形汇总图，内圈为曼哈顿图。 原样转载自 García-Abadillo J, Barba P, Carvalho T 等 (2024) Dissecting the complex genetic basis of pre- and post-harvest traits in Vitis vinifera L. using genome-wide association studies. *Horticulture Research* 11:uhad283, Fig. 3. https://doi.org/10.1093/hr/uhad283。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 30.7](../figures/external/mvsusie2026_fig2_finemapping_benchmark.png)

**图 30.7.** 模拟数据中多性状精细定位方法 mvSuSiE、SuSiE 和 CAFEH 的比较。 原样转载自 Zou Y, Carbonetto P, Xie D, Wang G, Stephens M (2026) Fast and flexible joint fine-mapping of multiple traits via the Sum of Single Effects model. *Nature Genetics* 58:454–462, Fig. 2. https://doi.org/10.1038/s41588-025-02486-7。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Fisher RA (1919) The correlation between relatives on the supposition of Mendelian inheritance. *Transactions of the Royal Society of Edinburgh* 52:399-433. https://doi.org/10.1017/S0080456800012163
2. Visscher PM, Hill WG, Wray NR (2008) Heritability in the genomics era — concepts and misconceptions. *Nature Reviews Genetics* 9:255-266. https://doi.org/10.1038/nrg2322
3. Barton NH, Etheridge AM, Véber A (2017) The infinitesimal model: Definition, derivation, and implications. *Theoretical Population Biology* 118:50-73. https://doi.org/10.1016/j.tpb.2017.06.001
4. Maher B (2008) Personal genomes: The case of the missing heritability. *Nature* 456:18-21. https://doi.org/10.1038/456018a
5. Manolio TA, Collins FS, Cox NJ, et al. (2009) Finding the missing heritability of complex diseases. *Nature* 461:747-753. https://doi.org/10.1038/nature08494
6. Young AI (2019) Solving the missing heritability problem. *PLOS Genetics* 15:e1008222. https://doi.org/10.1371/journal.pgen.1008222
7. Boyle EA, Li YI, Pritchard JK (2017) An Expanded View of Complex Traits: From Polygenic to Omnigenic. *Cell* 169:1177-1186. https://doi.org/10.1016/j.cell.2017.05.038
8. Liu X, Li YI, Pritchard JK (2019) Trans Effects on Gene Expression Can Drive Omnigenic Inheritance. *Cell* 177:1022-1034.e6. https://doi.org/10.1016/j.cell.2019.04.014
9. Yang J, Benyamin B, McEvoy BP, et al. (2010) Common SNPs explain a large proportion of the heritability for human height. *Nature Genetics* 42:565-569. https://doi.org/10.1038/ng.608
10. Wood AR, Esko T, Yang J, et al. (2014) Defining the role of common variation in the genomic and biological architecture of adult human height. *Nature Genetics* 46:1173-1186. https://doi.org/10.1038/ng.3097
11. Wainschtein P, Jain D, Zheng Z, et al. (2022) Assessing the contribution of rare variants to complex trait heritability from whole-genome sequence data. *Nature Genetics* 54:263-273. https://doi.org/10.1038/s41588-021-00997-7
12. Eyre-Walker A (2010) Genetic architecture of a complex trait and its implications for fitness and genome-wide association studies. *Proceedings of the National Academy of Sciences* 107:1752-1756. https://doi.org/10.1073/pnas.0906182107
13. Zuk O, Hechter E, Sunyaev SR, et al. (2012) The mystery of missing heritability: Genetic interactions create phantom heritability. *Proceedings of the National Academy of Sciences* 109:1193-1198. https://doi.org/10.1073/pnas.1119675109
14. Young AI, Frigge ML, Gudbjartsson DF, et al. (2018) Relatedness disequilibrium regression estimates heritability without environmental bias. *Nature Genetics* 50:1304-1310. https://doi.org/10.1038/s41588-018-0178-9
15. Yang J, Lee SH, Goddard ME, et al. (2011) GCTA: A Tool for Genome-wide Complex Trait Analysis. *The American Journal of Human Genetics* 88:76-82. https://doi.org/10.1016/j.ajhg.2010.11.011
16. Golan D, Lander ES, Rosset S (2014) Measuring missing heritability: Inferring the contribution of common variants. *Proceedings of the National Academy of Sciences* 111:E5272-E5281. https://doi.org/10.1073/pnas.1419064111
17. Yengo L, Vedantam S, Marouli E, et al. (2022) A saturated map of common genetic variants associated with human height. *Nature* 610:704-712. https://doi.org/10.1038/s41586-022-05275-y
18. Bulik-Sullivan BK, Loh PR, Finucane HK, et al. (2015) LD Score regression distinguishes confounding from polygenicity in genome-wide association studies. *Nature Genetics* 47:291-295. https://doi.org/10.1038/ng.3211
19. Loh PR, Bhatia G, Gusev A, et al. (2015) Contrasting genetic architectures of schizophrenia and other complex diseases using fast variance-components analysis. *Nature Genetics* 47:1385-1392. https://doi.org/10.1038/ng.3431
20. Zeng J, de Vlaming R, Wu Y, et al. (2018) Signatures of negative selection in the genetic architecture of human complex traits. *Nature Genetics* 50:746-753. https://doi.org/10.1038/s41588-018-0101-4
21. Kong A, Thorleifsson G, Frigge ML, et al. (2018) The nature of nurture: Effects of parental genotypes. *Science* 359:424-428. https://doi.org/10.1126/science.aan6877
22. Bloom JS, Ehrenreich IM, Loo WT, et al. (2013) Finding the sources of missing heritability in a yeast cross. *Nature* 494:234-237. https://doi.org/10.1038/nature11867
23. O'Connor LJ, Schoech AP, Hormozdiari F, et al. (2019) Extreme Polygenicity of Complex Traits Is Explained by Negative Selection. *The American Journal of Human Genetics* 105:456-476. https://doi.org/10.1016/j.ajhg.2019.07.003
24. Simons YB, Bullaughey K, Hudson RR, et al. (2018) A population genetic interpretation of GWAS findings for human quantitative traits. *PLOS Biology* 16:e2002985. https://doi.org/10.1371/journal.pbio.2002985
25. Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008
26. Polderman TJC, Benyamin B, de Leeuw CA, et al. (2015) Meta-analysis of the heritability of human traits based on fifty years of twin studies. *Nature Genetics* 47:702-709. https://doi.org/10.1038/ng.3285
27. Speed D, Hemani G, Johnson M, et al. (2012) Improved Heritability Estimation from Genome-wide SNPs. *The American Journal of Human Genetics* 91:1011-1021. https://doi.org/10.1016/j.ajhg.2012.10.010
28. Wray NR, Wijmenga C, Sullivan PF, et al. (2018) Common Disease Is More Complex Than Implied by the Core Gene Omnigenic Model. *Cell* 173:1573-1580. https://doi.org/10.1016/j.cell.2018.05.051
29. Border R, Johnson EC, Evans LM, et al. (2019) No Support for Historical Candidate Gene or Candidate Gene-by-Interaction Hypotheses for Major Depression Across Multiple Large Samples. *American Journal of Psychiatry* 176:376-387. https://doi.org/10.1176/appi.ajp.2018.18070881
30. Mathieson I (2021) The omnigenic model and polygenic prediction of complex traits. *The American Journal of Human Genetics* 108:1558-1563. https://doi.org/10.1016/j.ajhg.2021.07.003
31. Atwell S, Huang YS, Vilhjálmsson BJ, et al. (2010) Genome-wide association study of 107 phenotypes in Arabidopsis thaliana inbred lines. *Nature* 465:627-631. https://doi.org/10.1038/nature08800
32. Buckler ES, Holland JB, Bradbury PJ, et al. (2009) The Genetic Architecture of Maize Flowering Time. *Science* 325:714-718. https://doi.org/10.1126/science.1174276
33. Huang X, Wei X, Sang T, et al. (2010) Genome-wide association studies of 14 agronomic traits in rice landraces. *Nature Genetics* 42:961-967. https://doi.org/10.1038/ng.695
34. Meuwissen THE, Hayes BJ, Goddard ME (2001) Prediction of Total Genetic Value Using Genome-Wide Dense Marker Maps. *Genetics* 157:1819-1829. https://doi.org/10.1093/genetics/157.4.1819
35. Flutre T, Le Cunff L, Fodor A, et al. (2022) A genome-wide association and prediction study in grapevine deciphers the genetic architecture of multiple traits and identifies genes under many new QTLs. *G3 Genes|Genomes|Genetics* 12:jkac103. https://doi.org/10.1093/g3journal/jkac103
36. Brault C, Segura V, This P, et al. (2022) Across-population genomic prediction in grapevine opens up promising prospects for breeding. *Horticulture Research* 9:uhac041. https://doi.org/10.1093/hr/uhac041
37. Liu Z, Wang N, Su Y, et al. (2024) Grapevine pangenome facilitates trait genetics and genomic breeding. *Nature Genetics* 56:2804-2814. https://doi.org/10.1038/s41588-024-01967-5
38. Chang CC, Chow CC, Tellier LC, et al. (2015) Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience* 4:7. https://doi.org/10.1186/s13742-015-0047-8
39. Visscher PM, Wray NR, Zhang Q, et al. (2017) 10 Years of GWAS Discovery: Biology, Function, and Translation. *The American Journal of Human Genetics* 101:5-22. https://doi.org/10.1016/j.ajhg.2017.06.005
40. Marouli E, Graff M, Medina-Gomez C, et al. (2017) Rare and low-frequency coding variants alter human adult height. *Nature* 542:186-190. https://doi.org/10.1038/nature21039
41. Haplotype Reference Consortium, Evans LM, Tahmasbi R, et al. (2018) Comparison of methods that use whole genome data to estimate the heritability and genetic architecture of complex traits. *Nature Genetics* 50:737-745. https://doi.org/10.1038/s41588-018-0108-x
42. Hou K, Burch KS, Majumdar A, et al. (2019) Accurate estimation of SNP-heritability from biobank-scale data irrespective of genetic architecture. *Nature Genetics* 51:1244-1251. https://doi.org/10.1038/s41588-019-0465-0
43. Zhang Y, Qi G, Park JH, et al. (2018) Estimation of complex effect-size distributions using summary-level statistics from genome-wide association studies across 32 complex traits. *Nature Genetics* 50:1318-1326. https://doi.org/10.1038/s41588-018-0193-x
44. Weiner DJ, Nadig A, Jagadeesh KA, et al. (2023) Polygenic architecture of rare coding variation across 394,783 exomes. *Nature* 614:492-499. https://doi.org/10.1038/s41586-022-05684-z
45. Backman JD, Li AH, Marcketta A, et al. (2021) Exome sequencing and analysis of 454,787 UK Biobank participants. *Nature* 599:628-634. https://doi.org/10.1038/s41586-021-04103-z
46. Umans BD, Battle A, Gilad Y (2021) Where Are the Disease-Associated eQTLs? *Trends in Genetics* 37:109-124. https://doi.org/10.1016/j.tig.2020.08.009
47. Mostafavi H, Spence JP, Naqvi S, et al. (2023) Systematic differences in discovery of genetic effects on gene expression and complex traits. *Nature Genetics* 55:1866-1875. https://doi.org/10.1038/s41588-023-01529-1
48. Connally NJ, Nazeen S, Lee D, et al. (2022) The missing link between genetic association and regulatory function. *eLife* 11:e74970. https://doi.org/10.7554/elife.74970
49. The GTEx Consortium, Aguet F, Anand S, et al. (2020) The GTEx Consortium atlas of genetic regulatory effects across human tissues. *Science* 369:1318-1330. https://doi.org/10.1126/science.aaz1776
50. Võsa U, Claringbould A, Westra HJ, et al. (2021) Large-scale cis- and trans-eQTL analyses identify thousands of genetic loci and polygenic scores that regulate blood gene expression. *Nature Genetics* 53:1300-1310. https://doi.org/10.1038/s41588-021-00913-z
51. Yao DW, O’Connor LJ, Price AL, et al. (2020) Quantifying genetic effects on disease mediated by assayed gene expression levels. *Nature Genetics* 52:626-633. https://doi.org/10.1038/s41588-020-0625-2
52. Chun S, Casparino A, Patsopoulos NA, et al. (2017) Limited statistical evidence for shared genetic effects of eQTLs and autoimmune-disease-associated loci in three major immune-cell types. *Nature Genetics* 49:600-605. https://doi.org/10.1038/ng.3795
53. Finucane HK, Reshef YA, Anttila V, et al. (2018) Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types. *Nature Genetics* 50:621-629. https://doi.org/10.1038/s41588-018-0081-4
54. Martin AR, Kanai M, Kamatani Y, et al. (2019) Clinical use of current polygenic risk scores may exacerbate health disparities. *Nature Genetics* 51:584-591. https://doi.org/10.1038/s41588-019-0379-x
55. Duncan L, Shen H, Gelaye B, et al. (2019) Analysis of polygenic risk score usage and performance in diverse human populations. *Nature Communications* 10:3328. https://doi.org/10.1038/s41467-019-11112-0
56. Wang Y, Guo J, Ni G, et al. (2020) Theoretical and empirical quantification of the accuracy of polygenic scores in ancestry divergent populations. *Nature Communications* 11:3865. https://doi.org/10.1038/s41467-020-17719-y
57. Privé F, Aschard H, Carmi S, et al. (2022) Portability of 245 polygenic scores when derived from the UK Biobank and applied to 9 ancestry groups from the same cohort. *The American Journal of Human Genetics* 109:12-23. https://doi.org/10.1016/j.ajhg.2021.11.008
58. Ding Y, Hou K, Xu Z, et al. (2023) Polygenic scoring accuracy varies across the genetic ancestry continuum. *Nature* 618:774-781. https://doi.org/10.1038/s41586-023-06079-4
59. Ruan Y, Lin YF, Feng YCA, et al. (2022) Improving polygenic prediction in ancestrally diverse populations. *Nature Genetics* 54:573-580. https://doi.org/10.1038/s41588-022-01054-7
60. Weissbrod O, Kanai M, Shi H, et al. (2022) Leveraging fine-mapping and multipopulation training data to improve cross-population polygenic risk scores. *Nature Genetics* 54:450-458. https://doi.org/10.1038/s41588-022-01036-9
61. Kachuri L, Chatterjee N, Hirbo J, et al. (2024) Principles and methods for transferring polygenic risk scores across global populations. *Nature Reviews Genetics* 25:8-25. https://doi.org/10.1038/s41576-023-00637-2
62. Okbay A, Wu Y, Wang N, et al. (2022) Polygenic prediction of educational attainment within and between families from genome-wide association analyses in 3 million individuals. *Nature Genetics* 54:437-449. https://doi.org/10.1038/s41588-022-01016-z
63. Mostafavi H, Harpak A, Agarwal I, et al. (2020) Variable prediction accuracy of polygenic scores within an ancestry group. *eLife* 9:e48376. https://doi.org/10.7554/elife.48376
64. Yang J, Zeng J, Goddard ME, Wray NR, Visscher PM (2017) Concepts, estimation and interpretation of SNP-based heritability. *Nature Genetics* 49:1304-1310. https://doi.org/10.1038/ng.3941
65. Visscher PM, Brown MA, McCarthy MI, Yang J (2012) Five Years of GWAS Discovery. *The American Journal of Human Genetics* 90:7-24. https://doi.org/10.1016/j.ajhg.2011.11.029
66. Hill WG (2010) Understanding and using quantitative genetic variation. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:73-85. https://doi.org/10.1098/rstb.2009.0203
67. Sinnott-Armstrong N, Naqvi S, Rivas M, Pritchard JK (2021) GWAS of three molecular traits highlights core genes and pathways alongside a highly polygenic background. *eLife* 10:e58615. https://doi.org/10.7554/eLife.58615
68. Sella G, Barton NH (2019) Thinking About the Evolution of Complex Traits in the Era of Genome-Wide Association Studies. *Annual Review of Genomics and Human Genetics* 20:461-493. https://doi.org/10.1146/annurev-genom-083115-022316
69. Robinson MR, Kleinman A, Graff M, et al. (2017) Genetic evidence of assortative mating in humans. *Nature Human Behaviour* 1:0016. https://doi.org/10.1038/s41562-016-0016
70. Crossa J, Pérez-Rodríguez P, Cuevas J, et al. (2017) Genomic Selection in Plant Breeding: Methods, Models, and Perspectives. *Trends in Plant Science* 22:961-975. https://doi.org/10.1016/j.tplants.2017.08.011
71. Daetwyler HD, Villanueva B, Woolliams JA (2008) Accuracy of Predicting the Genetic Risk of Disease Using a Genome-Wide Approach. *PLOS ONE* 3:e3395. https://doi.org/10.1371/journal.pone.0003395
72. Tenesa A, Haley CS (2013) The heritability of human disease: estimation, uses and abuses. *Nature Reviews Genetics* 14:139-149. https://doi.org/10.1038/nrg3377
73. the UCLEB Consortium, Speed D, Cai N, et al. (2017) Reevaluation of SNP heritability in complex human traits. *Nature Genetics* 49:986-992. https://doi.org/10.1038/ng.3865
74. The LifeLines Cohort Study, Yang J, Bakshi A, et al. (2015) Genetic variance estimation with imputed variants finds negligible missing heritability for human height and body mass index. *Nature Genetics* 47:1114-1120. https://doi.org/10.1038/ng.3390
75. Silventoinen K, Sammalisto S, Perola M, et al. (2003) Heritability of Adult Body Height: A Comparative Study of Twin Cohorts in Eight Countries. *Twin Research* 6:399-408. https://doi.org/10.1375/136905203770326402
76. Border R, Athanasiadis G, Buil A, et al. (2022) Cross-trait assortative mating is widespread and inflates genetic correlation estimates. *Science* 378:754-761. https://doi.org/10.1126/science.abo2059
77. Kempthorne O (1954) The correlation between relatives in a random mating population. *Proceedings of the Royal Society of London. Series B - Biological Sciences* 143:103-113. https://doi.org/10.1098/rspb.1954.0056
78. Cockerham CC (1954) An Extension of the Concept of Partitioning Hereditary Variance for Analysis of Covariances among Relatives when Epistasis Is Present. *Genetics* 39:859-882. https://doi.org/10.1093/genetics/39.6.859
79. Lee SH, Wray NR, Goddard ME, Visscher PM (2011) Estimating Missing Heritability for Disease from Genome-wide Association Studies. *The American Journal of Human Genetics* 88:294-305. https://doi.org/10.1016/j.ajhg.2011.02.002
80. Dudbridge F (2013) Power and Predictive Accuracy of Polygenic Risk Scores. *PLOS Genetics* 9:e1003348. https://doi.org/10.1371/journal.pgen.1003348
81. Choi SW, Mak TSH, O’Reilly PF (2020) Tutorial: a guide to performing polygenic risk score analyses. *Nature Protocols* 15:2759-2772. https://doi.org/10.1038/s41596-020-0353-1
82. Wray NR, Yang J, Hayes BJ, et al. (2013) Pitfalls of predicting complex traits from SNPs. *Nature Reviews Genetics* 14:507-515. https://doi.org/10.1038/nrg3457
83. Goddard ME, Hayes BJ (2007) Genomic selection. *Journal of Animal Breeding and Genetics* 124:323-330. https://doi.org/10.1111/j.1439-0388.2007.00702.x
84. Heffner EL, Sorrells ME, Jannink J (2009) Genomic Selection for Crop Improvement. *Crop Science* 49:1-12. https://doi.org/10.2135/cropsci2008.08.0512
85. Bernardo R, Yu J (2007) Prospects for Genomewide Selection for Quantitative Traits in Maize. *Crop Science* 47:1082-1090. https://doi.org/10.2135/cropsci2006.11.0690
86. Spindel J, Begum H, Akdemir D, et al. (2015) Genomic Selection and Association Mapping in Rice (Oryza sativa): Effect of Trait Genetic Architecture, Training Population Composition, Marker Number and Statistical Model on Accuracy of Rice Genomic Selection in Elite, Tropical Rice Breeding Lines. *PLOS Genetics* 11:e1004982. https://doi.org/10.1371/journal.pgen.1004982
87. Daetwyler HD, Pong-Wong R, Villanueva B, Woolliams JA (2010) The Impact of Genetic Architecture on Genome-Wide Evaluation Methods. *Genetics* 185:1021-1031. https://doi.org/10.1534/genetics.110.116855
88. Jannink JL, Lorenz AJ, Iwata H (2010) Genomic selection in plant breeding: from theory to practice. *Briefings in Functional Genomics* 9:166-177. https://doi.org/10.1093/bfgp/elq001
89. Desta ZA, Ortiz R (2014) Genomic selection: genome-wide prediction in plant improvement. *Trends in Plant Science* 19:592-601. https://doi.org/10.1016/j.tplants.2014.05.006
90. VanRaden PM (2008) Efficient Methods to Compute Genomic Predictions. *Journal of Dairy Science* 91:4414-4423. https://doi.org/10.3168/jds.2007-0980
91. Habier D, Fernando RL, Dekkers JCM (2007) The Impact of Genetic Relationship Information on Genome-Assisted Breeding Values. *Genetics* 177:2389-2397. https://doi.org/10.1534/genetics.107.081190
92. Gazal S, Finucane HK, Furlotte NA, et al. (2017) Linkage disequilibrium–dependent architecture of human complex traits shows action of negative selection. *Nature Genetics* 49:1421-1427. https://doi.org/10.1038/ng.3954
93. Kemper KE, Yengo L, Zheng Z, et al. (2021) Phenotypic covariance across the entire spectrum of relatedness for 86 billion pairs of individuals. *Nature Communications* 12:1050. https://doi.org/10.1038/s41467-021-21283-4
94. Yengo L, Sidorenko J, Kemper KE, et al. (2018) Meta-analysis of genome-wide association studies for height and body mass index in ∼700000 individuals of European ancestry. *Human Molecular Genetics* 27:3641-3649. https://doi.org/10.1093/hmg/ddy271
95. Wright S (1920) The Relative Importance of Heredity and Environment in Determining the Piebald Pattern of Guinea-Pigs. *Proceedings of the National Academy of Sciences* 6:320-332. https://doi.org/10.1073/pnas.6.6.320
96. Abdellaoui A, Verweij KJH (2021) Dissecting polygenic signals from genome-wide association studies on human behaviour. *Nature Human Behaviour* 5:686-694. https://doi.org/10.1038/s41562-021-01110-y
97. Visscher PM, Yang J, Goddard ME (2010) A Commentary on ‘Common SNPs Explain a Large Proportion of the Heritability for Human Height’ by Yang et al. (2010). *Twin Research and Human Genetics* 13:517-524. https://doi.org/10.1375/twin.13.6.517
98. Felson J (2014) What can we learn from twin studies? A comprehensive evaluation of the equal environments assumption. *Social Science Research* 43:184-199. https://doi.org/10.1016/j.ssresearch.2013.10.004
99. Young AI (2022) Discovering missing heritability in whole-genome sequencing data. *Nature Genetics* 54:224-226. https://doi.org/10.1038/s41588-022-01012-3
100. Fodor A, Segura V, Denis M, et al. (2014) Genome-Wide Prediction Methods in Highly Diverse and Heterozygous Species: Proof-of-Concept through Simulation in Grapevine. *PLOS ONE* 9:e110436. https://doi.org/10.1371/journal.pone.0110436
101. Brault C, Segura V, Roques M, et al. (2024) Enhancing grapevine breeding efficiency through genomic prediction and selection index. *G3: Genes, Genomes, Genetics* 14:jkae038. https://doi.org/10.1093/g3journal/jkae038
