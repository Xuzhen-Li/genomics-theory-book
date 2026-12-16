# 第 30 章 遗失遗传力与全基因模型

**地位：全基因组显著位点与基于家系的遗传力之间存在差距，已验证；这一差距大部分隐藏在许多小效应变异中，已验证（对人类身高已基本弥合）；稀有变异和被高估的家系估计构成剩余差距，部分验证；核心基因与外周基因的全基因模型，有争议。** 双生子和家系研究估计许多人类性状有很高的遗传力，但最初的全基因组关联研究（GWAS）找到的变异只能解释其中一小部分。这一差距被称为遗失遗传力。全基因模型试图解释为什么关联散布在基因组的大部分区域：调控网络高度互联，在相关细胞类型中表达的几乎每个基因都会影响一小组核心基因。

本仓库相关条目：[infinitesimal-polygenic](../../theories/infinitesimal-polygenic/THEORY.md)、[rockman-qtn-versus-polygenes](../../theories/rockman-qtn-versus-polygenes/THEORY.md)、[berg-coop-polygenic-adaptation](../../theories/berg-coop-polygenic-adaptation/THEORY.md)、[lande-1975-mutation-maintained-va](../../theories/lande-1975-mutation-maintained-va/THEORY.md)、[missing-heritability-omnigenic](../../theories/missing-heritability-omnigenic/THEORY.md)。

## 30.1 内容与历史

### 30.1.1 理论的陈述

遗传力由 Wright 和 Fisher 作为一个可估计的群体参数提出，至今仍是理解选择响应和预测疾病风险的关键 [2]。无穷小模型认为一个性状是极多个小效应之和，它在数量遗传学中有很长的历史，可以作为多位点孟德尔模型的极限得到论证 [3]。最初的 GWAS 出现时，人们预期常见性状和疾病应有的遗传成分并没有找到 [4]。数百个关联变异只能解释家族聚集的一小部分，剩下的遗失遗传力本身成了一个问题 [5]。随后出现两类解释。一类认为 GWAS 缺乏统计功效，找不到许多弱效应，也漏掉了稀有变异；另一类认为家系研究因基因互作、共享环境或假设不成立而高估了遗传力 [6]。已开发出多种方法，在无亲缘关系个体中利用来自芯片、插补或全基因组测序数据的单核苷酸多态性（SNP）来估计狭义遗传力 h² [41]。基于真实全基因组序列的模拟表明，这类 SNP 遗传力估计可能对潜在致因变异的频率、效应大小和连锁不平衡假设高度敏感 [41]。在最初的十年里，GWAS 设计促进了群体遗传学和复杂性状遗传学、疾病生物学以及向新疗法转化方面的发现，而据预测，下一个十年的研究将使用数百万份插补芯片样本和数十万份全基因组序列 [39]。

### 30.1.2 历史与关键论文

Fisher 在孟德尔遗传的框架下解释亲属之间的相关，引入方差作为变异性的度量，并把总方差分解给各个原因 [1]。以身高为例，到 2010 年已鉴定出约 40 个变异，合计解释约 5% 的变异，而双生子遗传力约为 80% [6]。2017 年，Boyle、Li 和 Pritchard 提出全基因模型：关联信号散布在基因组的大部分区域，包括许多与疾病没有明显联系的基因附近，因为在与疾病相关的细胞中表达的所有基因都能影响核心基因的功能，而大部分遗传力来自核心通路之外的基因 [7]。Liu、Li 和 Pritchard 随后给出一个形式化模型：外周基因的弱反式 eQTL 效应通过核心基因的表达起作用 [8]。在他们 2019 年的形式化模型中，遗传贡献被划分为直接的核心基因效应和间接的外周反式效应；如果核心基因倾向于受到共同调控，外周变异就可能被放大，直到弱反式效应驱动几乎全部遗传方差 [8]。

## 30.2 预测

### 30.2.1 遗传力是隐藏的，而不是遗失的

如果大部分遗传力在许多小效应中，那么同时拟合所有 SNP 解释的方差应远多于显著位点，并且随着样本增大，显著位点捕获的遗传力应增加（图 30.2） [9, 10]。按等位基因频率和连锁不平衡对 SNP 分箱的估计量对致因结构假设较不敏感 [41]，而一种闭式的生物样本库规模估计量在解析结果和模拟中对不同遗传结构具有稳健性 [42]。

### 30.2.2 稀有变异

如果致因变异比芯片 SNP 更稀有，全基因组测序数据应能找回芯片漏掉的遗传力 [11, 12]。与负选择一致，处于低连锁不平衡中的低频变异表现出遗传力富集，尤其是改变蛋白质的变异 [11]，而足够大的样本能够在多基因人类表型中发现具有中到大效应的稀有和低频编码变异 [40]。

### 30.2.3 分母被高估

如果家系估计因互作或共享环境而偏高，避开这些偏差的方法应给出较低的遗传力（图 30.1） [13, 14]。

### 30.2.4 全基因结构

如果全基因模型成立，关联信号应覆盖基因组的大部分，而大部分遗传力应来自核心通路之外的基因 [7, 8]。据提出，互联的调控网络使在与疾病相关的细胞中表达的所有基因都有可能影响核心基因功能 [7]；分层 LD score 回归在 48 个性状中的 34 个中检测到组织特异性表达基因附近的遗传力富集 [53]。

## 30.3 支持证据

### 30.3.1 所有 SNP 一起

在 3925 名无亲缘关系的人中拟合 294,831 个 SNP，解释了身高 45% 的方差；大部分遗传力并没有遗失，只是单个效应太小，通不过严格的检验，因而没有被发现 [9]。这一方法实现在 GCTA 软件中 [15]。对六种疾病，表型相关–基因型相关回归估计常见变异解释 41–68% 的遗传力（平均 60%） [16]。在使用真实全基因组序列的模拟比较中，按次要等位基因频率和连锁不平衡对 SNP 分箱的方法在芯片、插补和测序数据上表现出对遗传结构假设和混杂因素较低的敏感性 [41]。

### 30.3.2 以身高为检验

在 253,288 人中，697 个显著变异解释了身高遗传力的五分之一，而所有常见变异合起来捕获了 60%，提示存在数千个致因变异 [10]。在 540 万人中，12,111 个独立的显著 SNP 几乎解释了身高的全部常见 SNP 遗传力；它们聚集在 7209 个区段中，覆盖基因组的约 21% [17]。在样本外，这 12,111 个 SNP 在欧洲血统人群中解释了 40% 的表型方差，而所有 HapMap 3 SNP 解释了 45% [17]；83 个次要等位基因频率为 0.1–4.8% 的编码变异的效应最高达到每个等位基因 2 厘米 [40]。

### 30.3.3 是多基因性，而不是混杂

LD Score 回归表明，在许多大型 GWAS 中，检验统计量的膨胀大部分来自多基因性 [18]。对精神分裂症，至少 71% 的 1 Mb 区域带有至少一个风险变异 [19]。在 UK Biobank 的 28 个性状中，平均 6% 的 SNP 有非零效应，合计解释 22% 的表型方差 [20]。在 32 项 GWAS 中，正态混合模型表明多基因性存在广泛差异：精神疾病和心理健康性状显得最具多基因性，呈现连续的小效应分布，而包括主要慢性病在内的大多数其他性状则涉及不同效应量级的聚集 [43]。

### 30.3.4 稀有变异

25,465 名无亲缘关系者的全基因组测序数据给出身高遗传力 0.68、体重指数遗传力 0.30，并富集于处在低连锁不平衡中的低频变异；稀有变异是仍然遗失的遗传力的一个主要来源 [11]。在 394,783 份 UK Biobank 外显子组的 22 个性状中，稀有编码变异负荷平均解释了 1.3%（标准误 = 0.03%）的表型方差 [44]；454,787 份 UK Biobank 外显子组发现了 564 个与性状相关的基因，其中 91% 的稀有变异关联独立于常见变异信号 [45]。

### 30.3.5 有偏的家系估计

在 54,888 名父母双方都有基因型的冰岛人中，亲缘不平衡回归避开了大部分环境偏差，估计身高遗传力为 55.4%，受教育程度为 17.0%，提示另一些估计被环境效应抬高（图 30.1） [14]。父母未传递的等位基因仍会影响子女；对受教育程度，未传递多基因分数的效应是已传递分数效应的 29.9% [21]。在一项涉及约 300 万人的受教育程度 GWAS 中，控制父母多基因指数后的直接效应约占多基因指数与受教育程度及其他表型关联的一半，同时还存在强烈的配偶选型交配 [62]。

### 30.3.6 功效充足的杂交

在一个大型酵母杂交群体中，检测到的位点几乎解释了 46 个性状可遗传变异中的全部加性部分 [22]。

### 30.3.7 选择使遗传结构变平

负选择清除关键区域中的大效应突变，留下散布在数千个较不关键区域中的常见关联；遗传力在常见 SNP 中的分布比在低频 SNP 中均匀约四倍 [23]。28 个性状中有 23 个出现负选择的特征 [20]，这与影响性状的变异同时影响适合度的模型一致 [12, 24]。在 33 个性状中，选择约束还阻止了功能重要区域携带致因效应大幅增大的常见 SNP [23]；表现出负选择特征的 23 个 UK Biobank 性状包括生殖、心血管和人体测量性状以及受教育程度 [20]。

## 30.4 反面证据与难点

### 30.4.1 互作与分母

总遗传力的估计假设没有上位性；在互作模型下，总遗传力可能小得多，如果克罗恩病涉及三条通路，其遗失遗传力的 80% 可能来自互作 [13]。与此相对，加性方差通常占遗传方差的一半以上，并且常常接近 100% [25]；在 17,804 个性状的双生子数据中，69% 的性状符合只有加性遗传变异的模型 [26]。在酵母杂交中，基因间互作对遗传力的贡献因性状而异，从接近零到约 50% [22]。

### 30.4.2 SNP 遗传力有自己的偏差

基于 SNP 的估计可能对 SNP 之间不均匀的连锁不平衡高度敏感，偏差方向取决于遗传结构 [27]。在病例–对照设计中，限制性最大似然会低估常见变异带来的遗传力 [16]。全基因组序列模拟确认了对致因变异频率、效应大小和连锁不平衡假设的强烈敏感性 [41]，而在 22 个 UK Biobank 性状中，现有的生物样本库规模方法与一种不依赖遗传结构的闭式估计量相比差异最高达 30% [42]。

### 30.4.3 核心基因难以找到

全基因模型假设每种疾病的核心基因数目相对较少；它可能低估了生物学的复杂性，寻找核心基因不应主导实验设计 [28]。生物学效应最关键的基因，常常不同于常见变异关联最强的基因 [23]。此外，目前已识别的顺式 eQTL 仅解释了一小部分 GWAS 信号；GWAS 位点和顺式 eQTL 位点在与转录起始位点的距离、选择约束和调控复杂性方面存在系统性差异，提示它们偏向于不同类型的变异 [47]。

### 30.4.4 大效应候选基因没有重复出来

十八个历史上的抑郁症候选基因，每个都被研究过十次以上，在 62,138 到 443,264 人的样本中没有表现出明确的关联，与抑郁症的关联也不比其他基因更强 [29]。

### 30.4.5 可迁移性

这 12,111 个身高 SNP 在欧洲血统人群中解释约 40% 的表型方差，而在其他血统中只解释约 10–20% [17]；全基因模型也被用来解释为什么多基因分数在群体之间迁移效果差 [30]。在 2008–2017 年间，67% 的多基因评分研究仅使用欧洲血统参与者，3.8% 研究了非洲、西班牙裔或原住民队列 [55]；现有的多基因风险分数在欧洲血统个体中的准确度比在其他血统中高出数倍 [54]。

## 30.5 地位与理由

### 30.5.1 地位标签及其理由

**差距：已验证。** 早期 GWAS 位点只解释基于家系的遗传力的一小部分 [5, 6]。**隐藏在许多小效应中：已验证，** 因为所有 SNP 一起解释的方差远多于显著位点 [9, 16]，检验统计量的膨胀来自多基因性而不是混杂 [18]，而且对身高来说，与常见 SNP 遗传力的差距已经弥合 [10, 17]。**稀有变异和有偏的家系估计构成剩余差距：部分验证** [11, 14, 21]；互作是可能的，但数据显示遗传方差主要是加性的 [13, 25, 26]。**全基因模型：有争议。** 高度分散的关联已得到充分确立 [19, 20]，但少数核心基因与大量外周基因的具体划分仍有争论 [8, 23, 28]。

### 30.5.2 什么结果会改变判断

如果非常大的 GWAS 在远低于 SNP 遗传力的水平上就不再增加所解释的方差，或者家系内设计确认了很高的双生子估计而测序数据没有增加任何东西，那么大部分遗失遗传力在于许多小效应中的结论就会被削弱。在 22 个 UK Biobank 性状中，稀有编码变异负荷平均解释了 1.3%（标准误 = 0.03%）的表型方差，表明编码变异对遗失遗传力的贡献有限 [44]。在调控机制方面，GWAS 位点与顺式 eQTL 位点之间的系统性差异提示它们偏向于不同类型的变异，支持在开展新的 eQTL 研究的同时采用互补的功能研究方法 [47]。与此同时，多基因分数的准确度沿着遗传血统连续体下降，在 84 个性状中与遗传距离的 Pearson 相关系数为 −0.95 [58]。

## 30.6 植物、作物与葡萄

### 30.6.1 遗传结构各不相同

在拟南芥中，对 107 个表型的 GWAS 找到许多大效应的常见等位基因，这与人类 GWAS 不同，不过群体结构使真关联难以与假关联分开 [31]。在玉米中，5000 个重组自交系的近 100 万株植物表明，开花期没有单个大效应位点，而是有众多小效应位点，一个简单的加性模型就能准确预测开花期 [32]。在 517 个水稻地方品种中，为 14 个农艺性状找到的位点平均解释约 36% 的表型方差 [33]。

### 30.6.2 基因组预测

育种者不需要找到每一个位点。在模拟中，用贝叶斯方法同时估计约 50,000 个标记单倍型的效应，预测遗传值的准确度为 0.85，而只纳入最大效应时为 0.32 [34]。

### 30.6.3 葡萄

在为 127 个性状测定表型的 279 个葡萄品种组成的群体中，更密的标记提高了 SNP 解释的遗传方差比例，找到 489 个可靠位点，一半响应变量的预测准确度超过 0.42 [35]。在多个群体中，对杂交组合均值的基因组预测平均预测能力达到 0.6，在组合内部为 0.26 [36]。纳入葡萄泛基因组中的结构变异，使估计的遗传力平均提高 22.78% [37]；在杂合的无性繁殖作物中，隐藏遗传力的一部分可能位于 SNP 芯片无法标记的变异中。

## 30.7 用公开数据检验

### 30.7.1 数据

公开可用的资源包括身高和其他性状的 GWAS 汇总统计量 [10, 17]、来自生物样本库和家系队列的个体水平数据 [11, 14]，以及公开的植物群体 [31, 33, 35]。

### 30.7.2 工具

用于这些分析的软件包括用于关联分析和质量控制的 PLINK [38]、用于估计 SNP 遗传力的 GCTA [15]、连锁不平衡加权亲缘关系方法 [27]、LD Score 回归 [18] 以及基因组预测模型 [34]。

### 30.7.3 分析

(1) 比较显著位点解释的方差与所有 SNP 给出的 SNP 遗传力 [9]。(2) 检查检验统计量的膨胀来自多基因性而不是分层 [18]。(3) 比较芯片 SNP、测序数据和家系内设计给出的遗传力 [11, 14]。(4) 在基因集之间划分遗传力，检验少数核心基因是否承担很大份额 [7, 23]。脚本 [`scripts/ch30_missing_heritability_figures.py`](../scripts/ch30_missing_heritability_figures.py) 展示显著位点中的遗传力份额如何取决于样本大小和致因变异的数目（图 30.2）。

### 30.7.4 什么结果会推翻理论

如果在非常大的 GWAS 中，显著位点的遗传力远低于 SNP 遗传力时就不再增加，或者家系内设计确认了很高的双生子估计而测序数据没有增加任何东西，那么隐藏遗传力解释就会被推翻。

## 30.8 近年新发现（2015–2026）

### 30.8.1 常见变异 GWAS 的饱和与稀有变异的贡献

2014 年，一项涉及 253,288 人的 GWAS 发现 697 个显著变异，解释了成年身高遗传力的五分之一，而所有常见变异合起来捕获了 60% [10]。到 2022 年，一项涵盖不同血统 540 万人的 GWAS 表明，12,111 个独立 SNP 几乎解释了身高的全部基于常见 SNP 的遗传力，它们聚集在 7209 个不重叠的区段中，平均长度约 90 kb，覆盖基因组的约 21% [17]。在样本外，这些 SNP 在欧洲血统人群中解释了 40% 的表型方差（HapMap 3 SNP 为 45%），而在其他血统中为约 10–20%（14–24%），表明欧洲血统人群已达到饱和，而在其他血统中仍需进一步研究 [17]。在 32 项 GWAS 中，正态混合模型预测，捕获大部分 GWAS 遗传力所需的样本量从数十万到数百万不等，具体取决于效应大小的分布 [43]。基于序列的模拟表明，SNP 遗传力估计量对频率、效应大小和连锁不平衡假设敏感，不过按次要等位基因频率和连锁不平衡对 SNP 分箱的方法较不敏感 [41]，而且在 22 个 UK Biobank 性状中，现有的生物样本库规模方法与一种不依赖遗传结构的闭式估计量相比差异最高达 30% [42]。对于更稀有的等位基因，83 个编码变异（次要等位基因频率 0.1–4.8%）每个等位基因改变成年身高最高达 2 厘米 [40]。25,465 名无亲缘关系的欧洲血统个体的全基因组序列给出的遗传力估计为身高 0.68（标准误 0.10）和体重指数 0.30（标准误 0.10），且处于低连锁不平衡中的低频变异发生富集，提示稀有变异是仍然遗失的遗传力的一个主要来源 [11]。对 454,787 名 UK Biobank 参与者的外显子组测序发现 564 个基因与 3994 个健康相关性状相关（P ≤ 2.18 × 10⁻¹¹），其中 91% 的稀有变异信号独立于常见变异信号 [45]。然而，在 394,783 份 UK Biobank 外显子组的 22 个性状中，稀有编码变异负荷平均仅解释 1.3%（标准误 = 0.03%）的表型方差——主要来自极稀有的功能丧失变异——对精神分裂症和双相情感障碍约 2%，表明编码变异对遗失遗传力的贡献有限 [44]。

### 30.8.2 GWAS 信号与表达 QTL 的错配

GTEx 第 8 版图谱分析了来自 838 名死后捐献者 49 种组织的 15,201 份 RNA-sequencing 样本，在几乎所有基因中都检测到了基因表达和剪接的顺式与反式调控关联，并表明细胞类型组成是理解组织调控的关键 [49]。在 31,684 名 eQTLGen 参与者的血液中，88% 的基因检测到顺式 eQTL，在 10,317 个受检性状相关变异中有 37% 检测到远端反式 eQTL，较低的反式重复率部分反映了低统计功效和细胞类型混杂，同时 13% 基因的表达与 1263 个表型的多基因分数相关 [50]。通过分层 LD score 回归将表达数据与 48 个性状（平均 N = 169,331）的 GWAS 汇总统计量整合后，在 34 个性状中检测到特异性表达基因附近的组织特异性遗传力富集（FDR < 5%） [53]。然而，在三种主要免疫细胞亚群中，联合似然框架仅在约 25% 的受检位点中发现自身免疫疾病位点与 eQTL 存在共享遗传效应，提示大多数风险机制不太可能涉及基础基因表达的变化 [52]。将中介表达分数回归应用于 42 个性状（平均 N = 323,000）和 48 种 GTEx 组织表明，平均只有 11 ± 2% 的遗传力是由所测基因表达水平介导的 [51]。在编码变异影响复杂性状或其孟德尔对应性状的 220 个基因–性状对中，基线表达通过共定位仅提示与 8% 的基因有关，通过转录组范围关联提示与 2% 有关，通过调控注释和距离提示与 4% 有关 [48]。一篇综述指出，机会性的成人死后调查可能会漏掉疾病相关细胞状态中动态的、情境特异性的调控 [46]。此外，顺式 eQTL 聚集在约束较松且调控较简单的基因的转录起始位点附近，而 GWAS 位点并非如此，它们位于受强约束且具有复杂调控格局的基因附近，自然选择阻碍了功能相关 eQTL 的发现 [47]。

### 30.8.3 多基因分数在不同血统间的可迁移性

在 2008–2017 年间，67% 的多基因评分研究仅使用欧洲血统参与者，19% 仅使用东亚血统参与者，3.8% 研究了非洲、西班牙裔或原住民队列，而源自欧洲人群的分数在非欧洲样本中表现更差（非洲血统：t = −5.97，df = 24，p = 3.7 × 10⁻⁶） [55]。现有的多基因风险分数在欧洲血统个体中的准确度比在其他血统中高出数倍，因此当前的临床使用可能会加剧健康不平等 [54]。在那项 540 万人的身高 GWAS 中，不同血统间相似的效应大小表明，连锁不平衡和等位基因频率差异很可能解释了所解释方差从欧洲血统中的 40% 下降到其他血统中的约 10–20% [17]。建模估计，对于体重指数和 2 型糖尿病，连锁不平衡和次要等位基因频率差异解释了基于欧洲人群的分数在非洲血统中相对准确度损失的 70–80%，提示各大洲之间共享了大部分常见致因变异 [56]。在 UK Biobank 的 245 个性状中，用西北欧人群训练的分数在欧洲内部就已经出现准确度下降，并在九个次大陆血统群体中随遗传距离成比例下降 [57]。在 ATLAS（n = 36,778）和 UK Biobank（n = 487,409）的 84 个性状中，准确度随遗传距离持续下降（平均 Pearson 相关系数 −0.95），在基于 UK Biobank 英国白人训练的模型下，ATLAS 欧洲血统个体中最近与最远十分位之间的准确度下降了 14% [58]。即使在单个 UK Biobank 血统群体内，准确度也取决于社会经济地位、年龄、性别和 GWAS 设计 [63]；在约 300 万人中，受教育程度多基因指数解释了 12–16% 的方差，但控制父母指数后的直接效应约占其关联幅度的一半 [62]。在全基因模型下，Mathieson 论证大多数 GWAS 变异的效应在群体间存在差异，这可能会将部分分数限制在相匹配的血统和环境中 [30]。PRS-CSx 通过共享的连续收缩先验耦合多群体汇总统计量，改进了非欧洲人群中数量性状和精神分裂症的预测 [59]。PolyPred 将功能信息精细定位与 BOLT-LMM 结合，在 49 个 UK Biobank 性状中带来了 +7%（南亚人）至 +32%（非洲人）的提升，而 PolyPred+ 进一步纳入了 Biobank Japan 数据，在东亚人的 23 个性状中比 BOLT-LMM 提升了 +24%（比 PolyPred 提升了 +12%） [60]。2024 年的一篇综述描述了限制全球人群间可迁移性的遗传因素和可改变的风险因素 [61]。

## 30.9 常见错误

- 忘记遗传力是一个群体参数，它比较的是在给定群体内基因和环境的重要性 [2]。
- 把显著位点解释的方差当作全部遗传贡献 [9]。
- 相信效应很大的小型候选基因研究 [29]。
- 以为在一个血统中构建的多基因分数在另一个血统中同样有效 [17, 30]。

## 30.10 未解决的问题

### 30.10.1 剩余差距有多少来自稀有变异，有多少来自被高估的家系估计？

早期的解释将未检测到的稀有变异与被高估的家系估计对立起来 [6]。25,465 名无亲缘关系的欧洲血统个体的全基因组测序数据给出身高遗传力估计 0.68 和体重指数遗传力估计 0.30，指向处于低连锁不平衡中的稀有变异是剩余遗传力的一个主要来源 [11]，而 22 个 UK Biobank 性状中的稀有编码变异负荷平均仅解释 1.3%（标准误 = 0.03%）的表型方差 [44]。与此同时，控制父母指数后的直接效应约占受教育程度多基因指数关联的一半 [62]。

### 30.10.2 核心基因能否被识别出来，它们是否承担可测的遗传力份额？

全基因模型提出互联网络将表达的基因与核心基因联系起来 [7]，并提出形式化划分为直接核心基因效应和间接外周反式效应 [8]，而质疑者认为假设核心基因数目相对较少可能低估常见疾病的复杂性，不应主导实验设计 [28]。尽管在 48 个性状中的 34 个中，组织特异性表达基因附近存在遗传力富集 [53]，但 GWAS 位点和顺式 eQTL 指向系统性不同的变异类别 [47]。

### 30.10.3 为什么拟南芥这样的自交植物比异交的玉米表现出更多大效应位点？

在拟南芥中，对 107 个表型的 GWAS 找到许多大效应的常见等位基因，不过群体结构使真关联难以与假关联分开 [31]。相比之下，5000 个玉米重组自交系的近 100 万株植物表明，开花期存在众多小效应位点，没有单个大效应位点 [32]。

### 30.10.4 葡萄性状的遗传力有多少位于结构变异和半合子区域？

在为 127 个性状测定表型的 279 个葡萄品种中，更密的标记提高了 SNP 解释的遗传方差比例，并识别出 489 个可靠位点 [35]。纳入葡萄泛基因组中的结构变异使估计的遗传力平均提高了 22.78% [37]。

### 30.10.5 稀有变异最终能解释多少遗传力？

在拥有全基因组序列的 25,465 名无亲缘关系欧洲血统个体中，估计的遗传力达到身高 0.68（标准误 0.10）和体重指数 0.30（标准误 0.10），并在处于低连锁不平衡中的低频变异中发生富集，提示稀有变异对仍然遗失的遗传力有主要贡献 [11]。对 454,787 名 UK Biobank 参与者的外显子组测序发现 564 个与性状相关的基因，其中 91% 的稀有变异信号独立于常见变异信号 [45]，并且 83 个频率为 0.1–4.8% 的编码变异每个等位基因改变身高最高达 2 厘米 [40]。然而，22 个 UK Biobank 性状中的稀有编码变异负荷平均仅解释 1.3%（标准误 = 0.03%）的表型方差 [44]。捕获非编码稀有变异的大型多血统全基因组数据集可能有助于解决稀有变异最终能解释多少总遗传力的问题。

### 30.10.6 全基因模型能否被检验？

Boyle、Li 和 Pritchard 提出，互联的调控网络使在与疾病相关的细胞中表达的所有基因都有可能影响核心基因 [7]，而 Liu、Li 和 Pritchard 将其形式化为直接核心基因效应加上经由外周基因介导作用于受共同调控的核心基因的弱反式 eQTL 效应 [8]。质疑者认为，假设核心基因数目相对较少可能低估常见疾病的复杂性，不应主导实验设计 [28]。在经验层面，尽管在 48 个性状中的 34 个中，组织特异性表达基因附近存在遗传力富集 [53]，但基线表达在 220 个具有孟德尔对应性状的基因–性状对中仅提示与 2–8% 的基因有关 [48]，GWAS 位点与顺式 eQTL 位点在约束和调控复杂性上存在系统性差异 [47]，且成人死后调查可能会漏掉动态的情境特异性调控 [46]。在疾病相关细胞状态中开展系统性的扰动实验和动态反式 eQTL 定位可能有助于阐明核心与外周的划分是否能产生可证伪的预测。

### 30.10.7 如何改进跨血统预测？

在 2008–2017 年间，67% 的多基因评分研究仅使用欧洲血统队列 [55]，分数准确度在欧洲内部及不同血统群体间随遗传距离成比例下降 [57]，并沿着遗传血统连续体持续下降 [58]。建模估计，对于体重指数和 2 型糖尿病，连锁不平衡和次要等位基因频率差异解释了基于欧洲人群的分数在非洲血统中相对准确度损失的 70–80% [56]，同时准确度在单个血统群体内也会因社会经济地位、年龄、性别和 GWAS 设计而异 [63]。PRS-CSx 等多群体汇总统计量方法 [59] 以及 PolyPred 和 PolyPred+ 等功能信息精细定位方法 [60] 改进了非欧洲人群的预测，而 2024 年的一篇综述同时指出了遗传和可改变的障碍 [61]。更大规模的多元化 GWAS、血统连续体建模和精细定位可能有助于阐明跨血统差距能够在多大程度上缩小。

## 图

![图 30.1](../figures/ch30/published/young2019_fig1.png)

**图 30.1.** 冰岛 RDR 和同胞回归（Sib-Regression）给出的遗传力估计与瑞典双生子研究的比较。误差线给出估计的 95% 置信区间。估计值取自 Young 等 2018 年的研究。RDR 和同胞回归的估计来自冰岛样本，瑞典双生子的估计取自利用瑞典双生子登记库的多篇论文。原图注中的参考文献编号已替换为作者名或删去。原样转载自 Young AI (2019) Solving the missing heritability problem. *PLOS Genetics* 15:e1008222, Figure 1. https://doi.org/10.1371/journal.pgen.1008222。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 30.2](../figures/ch30/fig30_2_gwas_capture.png)

**图 30.2.** (a) 随 GWAS 样本增大，全基因组显著变异承担的 SNP 遗传力（h² = 0.5）份额；遗传力分布在 1,000、10,000 或 100,000 个独立致因变异上，各变异的贡献服从指数分布；一个变异的期望检验统计量达到 P = 5 × 10⁻⁸ 的阈值时，记为被找到。数值仅作示意。(b) 模型说明了什么。用 [`scripts/ch30_missing_heritability_figures.py`](../scripts/ch30_missing_heritability_figures.py) 生成；计算是确定性的。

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
