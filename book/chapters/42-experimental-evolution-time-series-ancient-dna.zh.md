# 第 42 章 观察进化的时间过程：实验进化、时间序列与古 DNA

**地位：等位基因频率时间序列能够区分选择与漂变：已验证（在模拟、实验室实验及特定历史时间序列中，单位点选择、强选择和全基因组连锁选择的贡献均得到验证，但受限于抽样、连锁与群体历史因素；现代证据 [2, 6, 8, 9, 11, 15, 16]）；进化再测序实验可揭示实验室群体对选择的基因组响应，包括基于现存变异的多基因适应：已验证（在有重复的 *Drosophila* 和异交 *Saccharomyces cerevisiae* 群体中得到证实，但连锁不平衡、倒位和遗传冗余增加了定位难度；现代证据 [17, 18, 20, 21, 27, 35]）；人类性状的多基因适应可从等位基因频率差异中检出：有争议（全基因组关联和谱系分析报道了推定信号，但在英国生物样本库数据中，基于 GIANT 估计值的身高信号减弱或消失，且有证据表明受到群体分层的混杂，古基因组评分同样将欧洲身高差异指向草原祖先成分，而非选择；现代证据 [44, 45, 46, 47, 57, 63]）。**

## 42.1 内容与历史

### 42.1.1 理论的陈述

遗传漂变和自然选择都会改变等位基因频率。以第 3 章的中性基线为参照，从时间序列样本中拆开这两种力量，一直是群体遗传学的老难题 [2]。这类频率时间序列主要来自实验进化、病毒进化和古基因组研究 [3]。实验进化在实验者设定的条件下追踪实验群体的进化过程 [1]；将其与新一代测序结合，便形成进化再测序（E&R），可在全基因组范围实时监测分子进化 [22]。在人类研究中，史前基因组记录了有人居住的各大洲上的群体变迁，也记录了自然选择塑造当今表型多样性的历史 [49]。依托时间序列观测，应当能够更精确地估计群体遗传学参数，并检验关于近期自然选择的假说 [3]。

### 42.1.2 历史与关键论文

实验进化最初长期用于疫苗研发。随后它拓展到适应研究、进化参数估计和生物技术领域，测序技术的更新也让研究者得以在分子和基因组层面剖析实验中的变化 [1]。早期基因组分析集中在细菌和酵母等基因组较小的无性系统 [17]。2010 年，研究者对经历超过 600 代加速发育选择的 *Drosophila melanogaster* 群体开展全基因组重测序，将这一方法推进到有性真核生物，但检出的模式不同于无性物种中的经典扫荡 [17]。到 2015 年，综述文章梳理了从非生命 RNA、微生物到 *D. melanogaster* 的 E&R 结果 [22]，并着重指出混池个体全基因组测序（Pool-Seq）是研究基于现存遗传变异适应的工具 [23]。

统计方法与古基因组学同期推进。2012 年提出的一个似然框架利用单位点时间序列联合估计等位基因年龄和选择系数，并以马毛色位点为例作了说明 [3]。针对数量性状，2014 年的方法将全基因组关联研究（GWAS）效应估计值与中性遗传漂变模型结合，用以检验人类群体间的多基因适应 [44]。在古基因组学领域，史前现代人基因组研究的第一个十年重塑了史前史 [49]。2015 年，一项针对 230 名古代欧亚西部个体的扫描覆盖了适应事件发生前、中、后的群体样本，以检测选择 [50]。

## 42.2 预测

### 42.2.1 等位基因频率变化由选择与漂变决定

无迁徙的封闭群体里，只有两种力量改变等位基因频率。自然选择推高有利等位基因并淘汰有害等位基因，遗传漂变则因亲代对子代贡献不均而引发随机起伏 [15]，使群体偏离第 2 章的平衡态与第 3 章的中性动力学。在单个双等位基因位点上，等位基因频率的转移概率可用一步过程近似 Wright–Fisher 扩散方程来计算 [3]。选择系数 *s* 的估计方法通常假设群体随机交配且所受选择均一，但自然群体几乎都具空间结构，选择压力也很可能随空间变化 [4]（第 14 章）。群体历史和背景选择同样会掩盖正选择信号 [5]（第 8 章）。即便群体封闭，有限抽样仍会引入抽样方差。这给中性检验以及有效群体大小（*N*e）和选择系数的推断划出了统计学限制 [16]。

### 42.2.2 时间序列区分选择与漂变

多时间点抽样能增加区分选择、群体历史与漂变的信息 [5, 9]。对独立的双等位基因位点，标准 χ² 似然比检验会低估第一类错误，而经验似然比检验（ELRT）和频率增量检验（FIT）纠正了这一偏差，能在微生物进化实验等选择方案中检出选择 [2]。参数估计也有多条路线。Wright–Fisher 近似贝叶斯计算（WFABC）先估计全基因组平均 *N*e 作为先验，再推断各位点的 *s*，并曾用来估计显性比 *h* [6]；离散扩散近似 [9] 和贝叶斯路径增广方法 [8] 则将选择与群体历史或等位基因年龄联合估计。

有重复的 E&R 数据还提供了连锁信息。多位点高斯过程模型整合了沿基因组及跨代的连锁关系 [7]，Pool-Seq 估计方法在全基因组范围内推断选择强度和显性 [10]，CLEAR 则专门处理小群体规模与覆盖度不均的问题 [11]。针对随时间波动的选择，已有贝叶斯非齐次隐马尔可夫模型 [13]。中性等位基因频率变化的时间自协方差可用来衡量连锁多基因选择和适合度的加性遗传变异 [14]；以 CLUES 为代表的全似然祖先重组图（ARG）方法，则直接从序列数据中推断过去的频率轨迹 [12]。

![图 42.1](../figures/ch42/fig42_1_allele_freq_trajectories.png)

**图 42.1. 漂变、扫荡和冗余多基因适应下的等位基因频率轨迹。** 子图（a）展示了中性遗传漂变与定向选择下跨抽样世代的等位基因频率轨迹，对比了随机波动与一致的频率增量。子图（b）对比了重复群体间的平行等位基因频率上升与多基因适应中体现遗传冗余的重复特异性上升。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch42_time_series_adna_figures.py`](../scripts/ch42_time_series_adna_figures.py) 生成。
数据来源： [2, 35, 37]；[需补引: 本图的公开数据集]。

![图 42.5](../figures/ch42/fig42_5_evolve_resequence_design_ancient_dna_sampling.png)

**图 42.5. 基因组时间序列研究设计：进化再测序与古 DNA 的比较。** (a) 在实验室进化再测序（E&R）中，共同的基础群体被分成多个独立的重复群体（Rep 1、Rep 2、Rep 3），它们在受控的选择条件（如温度或饮食处理）下进化，并在多个世代（G0、G20、G40、G60）通过混合池测序（Pool-seq）取样 [1]。各重复中平行上升的等位基因频率轨迹指向定向选择，而没有一致方向、上下波动的轨迹则符合中性漂变 [1, 7]；多位点高斯过程模型 [7]、Pool-seq 估计方法 [10] 和 CLEAR [11] 都利用这类有重复的时间序列来量化选择。这种设计有受控的环境和真正的重复，但时间尺度短，有效群体规模也较小。(b) 在古 DNA（aDNA）时间序列中，来自考古或博物馆收藏、经过放射性碳测年的骨骼、牙齿和炭化种子，加上现代群体，提供了跨越数千年的样本 [49, 67]。经放射性碳测年和低覆盖度测序后，这些样本给出带误差棒的自然等位基因频率轨迹，以及带 95% 置信带的拟合轨迹。这类序列能捕捉数百代中真实发生的自然选择 [50]，但只记录了一次历史实现，还必须考虑死后的 DNA 损伤与片段化 [62]、稀疏的覆盖度，以及群体更替或混合。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[1, 7, 10, 11, 49, 50, 62, 67]。

### 42.2.3 多基因适应使许多等位基因轻微偏移

针对数量性状的选择可借助大量位点上的细微等位基因频率偏移来移动群体平均表型，而不必仅靠少数位点的大范围扫荡 [38, 44, 47]（第 9 章和第 31 章）。适合度最适值突然偏移后，高度多基因性状的解析模型呈现出两个阶段：先是快速阶段，定向选择在与偏移方向一致或相反的等位基因之间制造微小频率差；随后进入较长的稳定化选择阶段，在固定概率上拉出细微差异 [39]。与群体遗传学衔接的数量遗传理论表明，快速多基因适应既可通过细微频率偏移实现，也可表现为剧烈偏移，具体取决于表型效应量相对某一阈值的大小 [38]。由于许多等位基因组合都能达到适应最适值（遗传冗余），位点间异质性和重复群体间的非平行性被视为多基因适应的标志 [36]。适应温度的 *Drosophila simulans* 实验直接观察到了这一模式 [35]。在分化与混合群体间，PolyGraph 在混合图上检验支系特异性的多基因适应 [47]，GRoSS 则识别支系特异性的强选择性扫荡 [48]。

## 42.3 支持证据

### 42.3.1 果蝇的进化再测序

在 *Drosophila melanogaster* 中经历超过 600 代加速发育选择后，数十个基因组区域发生分化，但未出现固定新发突变的经典扫荡 [17]。重复的 *D. melanogaster* 群体在数百个位点上发生分化，支持体型变异具有高度多基因的遗传基础 [18]。转入新实验室环境仅 15 代，就有近 5,000 个 SNP 偏离中性 [19]。在五种胁迫选择方案中，超过 10 万个 SNP 随选择发生一致的等位基因变化，但推定具有适应性变化的 SNP 里，只有约 15% 被至少两种选择方案共享 [31]。*Drosophila simulans* 的热适应研究锁定了 *Sestrin* 和 *SNF4Aγ* [29]。在新温度选择方案下，10 个重复群体共检出 99 个具有高度遗传冗余的受选择等位基因 [35]。果蝇之外，12 个异交 *Saccharomyces cerevisiae* 重复群体也在数量不多的基因组区域上实现了平行适应 [21]。

### 42.3.2 古基因组显示欧亚的选择

史前人类基因组直接留下了自然选择塑造当今表型多样性的记录 [49]。对 230 名古代欧亚西部个体的扫描在饮食、色素沉着和免疫位点检出选择，并发现了两次针对身高的选择事件 [50]。101 名青铜时代欧亚个体的基因组表明，当时欧洲人中浅色皮肤色素沉着已呈高频分布，乳糖耐受却尚未进入高频。针对乳糖耐受的选择发生得更近 [52]。在 51 名欧亚个体（约 4.5 万至 7,000 年前）中，尼安德特人 DNA 比例从 3–6% 降至约 2%，符合淘汰尼安德特人变异的选择预期 [56]。在超过 1,600 个填补后的古基因组中，*FADS* 位点的选择开始得更早，*LCT* 附近的选择早于乳糖酶持续性，*HLA* 区域的选择很强，可能归因于青铜时代的病原体暴露 [57]。在超过 3,000 个现代基因组中，单例密度评分也显示欧洲人群在约 100 代内很可能在色素沉着和身高变异上经历了选择 [51]。

![图 42.2](../figures/ch42/fig42_2_ancient_eurasian_time_series.png)

**图 42.2. 古代欧亚基因组中的等位基因频率时间序列。** 子图（a）展示了公元前 6500—300 年间抽样的史前欧亚西部个体中与饮食、色素沉着和免疫相关位点的等位基因频率轨迹。子图（b）绘制了测年介于约 4.5 万至 7,000 年前的 51 名欧亚个体中尼安德特人祖先成分比例从 3–6% 下降至约 2% 的过程。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch42_time_series_adna_figures.py`](../scripts/ch42_time_series_adna_figures.py) 生成。
数据来源： [50, 56, 59]。

### 42.3.3 博物馆和标本馆样本作为自然时间序列

博物馆收藏着数百万份可用于研究进化变化的标本 [67]，标本馆也保存着数百万份含有可测序 DNA 的标本 [70]。衰退前采集的标本为评估多样性丧失、近交和有害变异提供了基线 [69]。对 20 世纪初高山花鼠博物馆皮张标本做外显子捕获，借此检验气候相关分布范围收缩后的基因组变化，结果发现种群亚分化加剧，总体多样性却未改变 [68]。标本馆标本与现代 *Phytophthora infestans* 基因组的比对表明，独特基因型 HERB-1 引发了 19 世纪的流行病，并持续存在超过 50 年 [71]。野外追踪同样抓住了快速选择。*D. melanogaster* 野外研究中，数百个多态位点呈季节性振荡 [40]；北美和欧洲出现平行的季节性等位基因频率偏移，季节性可变多态位点的变化方向可由抽样前数周的天气预测 [42]；10 个重复群体表现出适应性追踪 [43]。相关理论研究也对季节性波动选择下的多位点多态性建了模 [41]。在一项针对 517 个 *Arabidopsis thaliana* 品系的降水操控实验中，西班牙干热样点有 63% 的品系死亡，全基因组约 5% 的变异频率大幅变动 [73]。

## 42.4 反面证据与难点

### 42.4.1 实验群体小而时间短

群体规模小、时间尺度有限加上环境简化，构成了实验进化的主要局限 [1]。模拟表明，初始连锁不平衡（第 7 章）、群体大小、实验持续时间和重复次数共同决定 E&R 的检验效力 [24]。另一项模拟估算了定位门槛：奠基者单倍型超过 500 个、重复至少 25 倍、群体大小至少 1,000 个二倍体且 *s* ≥ 0.1 时，定位成功率才能达到 80% 或更高 [25]。真实实验中的干扰更棘手。在高温和低温 *D. melanogaster* 实验中，大多数候选 SNP 都是超出常规连锁不平衡范围的连锁假阳性，许多关联可归因于大型分离倒位 [20]。单倍型重建在适应高温的 *D. melanogaster* 中识别出一段 6.93 Mb 的受选择单倍型区块，并经实验单倍型分型证实 [26]。基准测试显示，不同统计量在各类情景下的检验效力各不相同 [34]；而在 *D. simulans* 中，适应性遗传结构更多取决于奠基者祖先成分，而非选择方案 [32]。

### 42.4.2 古 DNA 有损伤、覆盖稀疏并受群体更替影响

古 DNA 部分通过脱嘌呤降解，分子末端会积累脱氨胞嘧啶 [62]，这一过程见于尼安德特人、猛犸象和洞熊的 DNA 序列 [61]。对 86 份标本馆样本的测定显示，片段化以每年每核苷酸 1.66 × 10⁻⁴ 的速率衰减，比古代骨骼快六倍 [70]。空间覆盖同样稀疏，亚洲和非洲的基因组历史仍有许多未知之处 [49]。更难剥离的是群体更替与迁徙。瑞典新石器时代基因组提示农业传播期间存在迁徙和混合（第 32 章）[55]；当今多数欧洲人源自至少三个祖先群体 [54]。约 4.5 万至 7,000 年前 51 名欧亚个体的分析指出，群体更替和迁徙在欧洲史前史中反复发生 [56]，绳纹陶文化人群更有约 75% 的祖先成分可追溯至 Yamnaya 牧民 [53]。在超过 1,600 个填补后的基因组中，西部许多地区的新石器化包含近乎完全的狩猎采集者替代，与分界以东不同 [58]。表型记录也受环境干扰：在 167 名史前欧洲人中，早期农民低于预期的身高可能部分反映了较差的营养或增加的疾病负担 [60]。

### 42.4.3 群体分层夸大了早期多基因信号

早期多基因检验将 GWAS 效应估计值代入中性漂变模型，在 HGDP 中报道了身高、皮肤色素沉着、2 型糖尿病、体重指数和炎症性肠病的推定局部适应信号 [44]（第 30 章和第 31 章）。PolyGraph 混合图分析也报道了身高、受教育程度和自报连心眉的多基因适应证据 [47]。后续复核动摇了这些信号。用英国生物样本库数据替换 GIANT 估计值重新分析后，欧洲多基因身高选择信号大幅减弱或消失，研究同时给出了先前分析受群体分层混杂的证据 [46]。另一项英国生物样本库研究同样发现，基于大量亚显著 SNP 构建的信号对未校正的群体分层极为敏感 [45]。两项研究均提醒，解释群体层面的多基因评分差异时必须保持谨慎 [45, 46]。针对强局部适应，则可用 GRoSS 在复杂混合图上检测信号 [48]。

![图 42.3](../figures/ch42/fig42_3_polygenic_height_stratification.png)

**图 42.3. 控制群体分层前后的多基因身高信号。** 子图（a）比较了基于 GIANT 联盟荟萃分析汇总统计量计算的欧洲多基因身高选择信号与基于英国生物样本库效应估计值得出的减弱或消失的信号，凸显了纳入大量亚显著 SNP 时的敏感性。子图（b）比较了基于超过 1,600 个填补后的古代欧亚基因组和超过 40 万份英国生物样本库样本推断的草原祖先成分及其他史前祖先成分的祖先特异性多基因身高预测值。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch42_time_series_adna_figures.py`](../scripts/ch42_time_series_adna_figures.py) 生成。
数据来源： [45, 46, 57]。

## 42.5 地位与理由

### 42.5.1 地位标签及其理由

第一项陈述为**已验证**。时间序列能够区分选择与漂变，直接检验涵盖经 ELRT 和 FIT 分析的实验序列 [2]、*Panaxia dominula* [6]、马毛色 [8]、流感 [9]、*D. melanogaster* 和酵母 [11]，以及三项 E&R 研究中全基因组选择的贡献 [15]。不过，这类推断仍受限于群体历史偏差 [8]、模拟中难以将弱选择与中性位点分开的局限 [13]，以及抽样方差 [16]。

第二项陈述同样为**已验证**。在 *Drosophila* [17, 18, 35] 和异交酵母 [21, 27] 中，E&R 确切揭示了实验室群体对选择的基因组响应，包括基于现存变异的多基因适应。但精细定位受制于与倒位连锁的假阳性 [20]、6.93 Mb 单倍型区块 [26] 以及遗传冗余 [35]。

第三项关于检测人类多基因适应的陈述为**有争议**。GWAS [44, 47]、单例密度 [51] 和谱系研究 [63] 均报道了推定信号。但英国生物样本库的重新分析提出了反证：一项研究发现 GIANT 身高信号大幅减弱或消失，并给出分层混杂的证据 [46]；另一项研究报道，依赖大量亚显著 SNP 的信号对未校正的分层极为敏感 [45]。古基因组评分也将欧洲身高差异指向草原祖先成分，而非选择 [57]。

### 42.5.2 什么结果会改变判断

人类多基因适应能否从**有争议**转向**已验证**，取决于两类复核。如果分层控制严格、设计均一的大型队列能独立重复出多基因信号，且古基因组分析能把选择与祖先成分渐变群明确分开，这一评级才可能升级。反过来，若更多已报道的多基因信号在独立重复验证中减弱，对基于等位基因频率的多基因检验的信心会进一步削弱。时间序列推断的边界同样有待检验。一旦抽样方差或时间协方差的限制在自然群体中难以逾越，**已验证**的限定范围便会收窄；把经过验证的时间序列估计方法推广到更广泛的非实验室时间序列中，才能直接检验选择与漂变在自然群体中的区分可靠性。

## 42.6 植物、作物与葡萄

### 42.6.1 作物的标本馆和考古植物 DNA

标本馆标本保存的植物 DNA 以每年每核苷酸 1.66 × 10⁻⁴ 的速率片段化，并积累胞嘧啶到胸腺嘧啶的替换 [70]。考古植物样本已开始还原作物的驯化轨迹。一份 5,310 年前的特瓦坎河谷玉米芯在许多驯化基因上保留了祖先状态，说明驯化过程中的大部分进化可能是渐进完成的 [77]。跨越 6,000 年的 32 份美国西南部玉米样本提示，玉米约在 4,000 年前沿高地路线传入美国西南部，此后又受到低地沿海玉米的基因流影响；该研究还识别出了与耐旱性和含糖量相关的适应位点 [76]。美国西南部 1,900 年前的玉米芯通过现存变异仅略具温带适应性 [74]，现代玉米栽培品种的起源很可能涉及一个迁出墨西哥的半驯化谱系 [75]。埃及二粒小麦（公元前 1130 至 1000 年）既共享现代的落粒、种子大小和萌发单倍型，也携带现代二粒小麦中所没有的单倍型 [78]。

### 42.6.2 古代葡萄种子与驯化时间

学界一般认为葡萄（*Vitis vinifera*）最早于新石器时代在西南亚驯化，但驯化的持续时间与地理过程尚未解决 [79]。法国南部 17 处考古遗址（公元前 50 年至公元 500 年）保存了未炭化饱水葡萄籽，形态测量表明罗马时期的栽培同时包含野生型、中间型和中度选择的驯化形态，并在罗马时期相对转向受选择程度更高的类型 [79]。这类格局提示缓慢的驯化过程，可能反映了在营养繁殖的同时反复引入有性繁殖植株的做法 [79]。古 DNA 进一步连上了现代品种的谱系。对跨越铁器时代、罗马时代和中世纪的 28 粒考古葡萄种子做靶向富集全基因组测序后，可见它们与西欧酿酒栽培品种亲缘密切、不同罗马遗址间出现相同的遗传特征，且与现代品种存在亲子关系 [80]。一粒测年为约公元 1100 年的种子在遗传上与“Savagnin Blanc”匹配，为长达 900 年不间断的营养繁殖提供了证据 [80]。

## 42.7 用公开数据检验

### 42.7.1 数据

艾伦古 DNA 资源库（AADR）汇集了可供下载的精选已发表古代人类数据，涵盖超过 100 万个 SNP，截至撰写时已有六次公开发布，并在 2022 年底超过 1 万个个体 [59]。填补后的欧亚面板将 317 个以中石器时代和新石器时代为主的鸟枪法测序基因组与已发表数据合并，覆盖超过 1,600 名古代人类 [58]，并与超过 40 万份英国生物样本库样本一同分析 [57]。统一谱系整合了多个现代与古代人类数据集 [65]。公开的 *D. melanogaster* 数据则包括超过 600 代后的重测序数据 [17]、北美果园的季节性样本 [40]，以及 20 个群体的季初和季末等位基因频率 [42]。

### 42.7.2 工具

对于单位点时间序列，WFABC 借助近似贝叶斯计算推断 *N*e 和各位点的 *s*，也曾用于估计显性比 *h* [6]；贝叶斯路径增广则联合估计二倍体选择和等位基因年龄 [8]。针对 E&R 数据，多位点高斯过程对跨代连锁位点建模 [7]，快速 Pool-Seq 估计方法推断选择和显性 [10]，CLEAR 处理小群体和覆盖度不均的问题 [11]。对 10 种工具中 15 种统计量的基准测试显示，LRT-1、CLEAR 和 CMH 检验表现最佳，其中 CLEAR 给出了最准确的选择系数估计 [34]。在混合图上，PolyGraph 检验多基因适应 [47]，GRoSS 检测选择性扫荡 [48]。谱系方法近年来扩展极快。Relate 将谱系估计推进到超过 1 万条序列 [63]，另一套可扩展谱系推断算法能够处理多出四个数量级的序列 [64]，非参数方法构建了统一谱系 [65]，CLUES 则属于近似全似然 ARG 方法 [12]。

### 42.7.3 分析

模拟表明，在 E&R 设计中重复比群体大小更重要 [24]。做统计检验时，ELRT 和 FIT 纠正了 χ² 检验对第一类错误的低估 [2]。时间自协方差用于估计适合度的加性遗传变异、漂变有效群体大小和连锁选择所占比例 [14]；时间序列数据进而定量了全基因组选择和漂变的贡献 [15]。CLUES 直接从序列推断频率轨迹 [12]。在设计更为均一的英国生物样本库中，使用大量亚显著 SNP 得到的信号对未校正的分层极为敏感 [45]；作为一个大型独立数据集，英国生物样本库也让 GIANT 身高信号大幅减弱或消失 [46]。开展人类多基因扫描时，有必要在独立、均一的队列中直接检验分层敏感性。

### 42.7.4 什么结果会推翻这一框架

这一框架存在明确的失效边界。群体历史和背景选择会掩盖正选择的足迹 [5]；即便在最简单的封闭群体中，抽样方差也会限制推断 [16]；时间自协方差取决于加性遗传变异、重组和连锁不平衡 [14]；来自大量亚显著 SNP 的多基因信号则对未校正的分层极为敏感 [45]。只要有限抽样过度放大方差，或未建模的群体历史掩盖了选择，时间序列推断就会失效；若残余分层持续存在，多基因检验也会被削弱。

## 42.8 近年新发现（2015–2026）

### 42.8.1 古基因组样本量的增长

古 DNA 通过分析适应事件发生前、中、后的样本，让研究者得以直接观察自然选择 [50]。2015 年成为关键节点。当年一项研究对 69 名欧洲人（8,000–3,000 年前）近 40 万个多态位点开展靶向富集，使测序量中位数减少了约 250 倍，并发现德国绳纹陶文化人群约 75% 的祖先成分可追溯至 Yamnaya 牧民 [53]。同年，101 个低覆盖度青铜时代欧亚基因组显示，浅色皮肤色素沉着在欧洲人中已呈高频分布，乳糖耐受却尚未高频 [52]；涵盖取自岩骨的安纳托利亚新石器时代农民在内的 230 名欧亚西部个体（公元前 6500 至 300 年），则揭示了饮食、色素沉着、免疫方面的选择以及两次针对身高的选择事件 [50]。2016 年，51 名欧亚个体（约 4.5 万至 7,000 年前）记录了冰期群体更替以及尼安德特人 DNA 从 3–6% 降至约 2% 的过程，与淘汰尼安德特人变异的选择相符 [56]。到 2018 年，史前基因组已勾勒出洲际尺度的群体变迁和选择，但亚洲和非洲仍有许多未知之处 [49]。

此后古基因组规模迅速扩大。已有超过 200 篇论文报道了古代人类基因组，艾伦古 DNA 资源库也在 2022 年底突破 1 万个个体 [59]。2024 年，研究者将 317 个鸟枪法测序基因组与已发表数据合并填补，得到超过 1,600 名古代人类的数据，发现了一道在距今约 5,000 年随 Yamnaya 扩张而消融的黑海至波罗的海分界 [58]。结合超过 1,600 个填补后的古基因组和超过 40 万份英国生物样本库样本，分析发现 *FADS* 的选择开始得比此前报道更早，*LCT* 附近的选择早于乳糖酶持续性，*HLA* 呈现可能归因于青铜时代病原体暴露的强选择，而北欧与南欧的身高差异则关联于草原祖先成分，而非选择 [57]。整合 167 名史前欧洲人的基因型与身高数据后，早期农民的身高低于预期，较差的营养或增加的疾病负担可能部分解释了这一落差 [60]。

![图 42.4](../figures/ch42/published/irvingpease2024_fig1.jpg)

**图 42.4.** 西欧亚大陆 1,015 个古代基因组的地理与时间分布。（a）展示古代样本采样地点及年代的西欧亚地图。（b）按地理区域（西欧、中东欧、南欧、北欧及中西亚）分组的样本年代云雨图（距今 15 千年以内）。原样转载自 Irving-Pease EK, Refoyo-Martínez A, Barrie W, Ingason A, Pearson A, Fischer A, et al. (2024) The selection landscape and genetic legacy of ancient Eurasians. *Nature* 625:312–320. https://doi.org/10.1038/s41586-023-06705-1（Fig. 1；PMC10781624）。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

### 42.8.2 进化再测序的结果

果蝇仍是实验进化的主力体系。2010 年，对经历超过 600 代加速发育选择的 *Drosophila melanogaster* 开展全基因组重测序后发现，适应并未伴随“经典”扫荡，作用于既有变异的不完全扫荡和软扫荡是更简约的解释 [17]。一项涉及 30 个 *D. melanogaster* 群体、历时近 40 年（多达 837 代）的辐射实验，在 SNP、转座元件、插入、结构变异和连锁不平衡等层面上都表现出广泛平行性 [28]。析因设计的 *D. melanogaster* 寿命与饮食选择实验检出独立位点和相互作用位点，未见经典长寿突变基因富集，但与其他长寿 E&R 研究存在重叠 [30]。在五种胁迫因素下，超过 10 万个 SNP 发生一致变化，其中仅约 15% 的推定适应性 SNP 被至少两种选择方案共享，不到 1% 朝相反方向分化 [31]。

*Drosophila simulans* 的实验把焦点推向遗传冗余。在适应高温的群体中，约 60 代后出现代谢重编程，两个相互作用的靶点（*Sestrin*、*SNF4Aγ*）共同指向关键因子 AMPK [29]。10 个适应温度的 *D. simulans* 重复群体表现出趋同表型，99 个受选择等位基因（平均 *s* = 0.059）只在部分重复群体中上升；相比独立扫荡，这更符合遗传冗余和数量性状框架 [35]。经低温选择的葡萄牙 *D. simulans* 产生 19 个平行靶点（平均 *s* = 0.072），尽管几乎没有共享靶点，其遗传结构却与高温选择方案一致，说明奠基者祖先成分比选择方案更重要 [32]。二次 E&R 验证了两个在初次实验中曾表现出互斥信号的重叠 *D. simulans* 选择靶点 [33]。在 18 个异交酵母群体中，许多受弱选择的连锁变异驱动了适应，有性群体则逐步打破连锁不平衡 [27]。解析与模拟研究对 15 种 E&R 统计量做了基准测试 [34]，区分出扫荡与性状最适值模型的不同模式 [37]，并对阈值依赖型 [38] 和两阶段 [39] 多基因适应建了模。

### 42.8.3 基于树序列的时间序列选择推断

2019 年的文献指出，当时最准确的完整谱系历史推断方法最多只能处理 100 个样本 [64]。这一瓶颈很快被打破。2019 年，Relate 将全基因组谱系估计扩展到了超过 1 万条序列 [63]。在千人基因组计划 26 个群体的单倍型上，Relate 发现非洲以外的分化谱系主要反映来自与尼安德特人和丹尼索瓦人相关群体的古代渐渗、强烈正选择，以及发色、体重指数和血压等多等位基因性状受定向选择的强有力证据 [63]。同年，另一套准确度与当时最先进水平相当的全基因组历史推断算法处理了多出四个数量级的序列，并应用于千人基因组计划、Simons 基因组多样性计划和英国生物样本库 [64]。2022 年，非参数方法推断出现代和古代人类的统一谱系，利用古代样本约束和标定亲缘关系年代、识别后代并估计祖先地理位置 [65]。

有了大规模谱系，选择轨迹也能直接反推。2019 年的 CLUES 在潜在 ARG 上近似计算完整的选择似然，在模拟中优于 nSL 和 SDS，并推断了 *MCM6*、*EDAR*（比此前宣称的更古老）以及 11 个色素沉着变异的轨迹：*ASIP*、*KITLG* 和 *TYR* 在过去 5,000 年内经历了强选择，*OCA2*/*HERC2* 上的选择似乎要古老得多，*TYRP1* 则未见选择证据 [12]。2022 年，SIA 将 ARG 与 LSTM 深度学习结合，用来推断选择系数、频率轨迹和起始时间；在欧洲模型基准测试中，其表现与一些现有最佳方法相当或更优，检出了 CEU 中的 *MC1R* 和 *ABCC11* 信号，重现了 *LCT* 和色素沉着信号，并改进了 *Sporophila* 食籽雀中部分软扫荡的检测 [66]。

## 42.9 常见错误

1. 直接在等位基因频率时间序列上做未校正的 χ² 检验。群体大小未知时，标准 χ² 检验会大幅低估第一类错误。ELRT 和 FIT 专门纠正了这一偏差 [2]。
2. 把每个发生分化的 E&R SNP 都当成独立靶点。在 *D. melanogaster* 实验中，大多数候选 SNP 是连锁假阳性，许多长程关联可归因于大型分离倒位 [20]；一项高温适应实验还重建出一段 6.93 Mb 的受选择单倍型区块 [26]。
3. 从古 DNA 推断选择时忽略群体历史。这会让马毛色的推断产生显著偏差 [8]。史前欧亚迁徙同样对遗传多样性造成了持久影响 [58]。
4. 把 GWAS 多基因评分差异当作适应的证明。英国生物样本库的重新分析提供了早期身高分析受群体分层混杂的证据 [46]；另一项研究也报道，亚显著 SNP 对未校正的分层极为敏感 [45]。
5. 默认有性实验室群体靠经典扫荡实现适应。长期 *D. melanogaster* 适应并未伴随经典扫荡，不完全扫荡和软扫荡更为简约 [17]；10 个 *D. simulans* 重复群体中，受选择的等位基因也仅在部分重复群体里上升 [35]。

## 42.10 未解决的问题

### 42.10.1 实验室中群体适应时有多少位点响应？

实验室 *Drosophila* E&R 实验报道了数量不一的响应位点，平行程度也各不相同 [17, 32, 35]。具体数字跨度很大。在 *Drosophila* 中，适应涉及超过 600 代加速发育选择后的数十个分化区域 [17]、适应低温的 *D. simulans* 中的 19 个强选择平行靶点 [32]、仅在部分适应高温的 *D. simulans* 重复群体中上升的 99 个冗余等位基因 [35]，以及 30 个 *D. melanogaster* 群体辐射实验中跨 SNP、转座元件、结构变异和连锁不平衡的广泛平行性 [28]。尽管推测存在多基因复杂性，*D. melanogaster* 的长寿选择在独立研究间仍有显著的候选位点重叠 [30]；而 *D. simulans* 的温度实验表明，奠基者群体祖先成分比选择方案更能塑造适应性遗传结构 [32]。

目前还无法给响应位点数量定出统一规律。选择性扫荡和多基因性状最适值模型都可以产生类似扫荡的信号 [37]；理论模型也表明，快速多基因适应既可能产生细微偏移，也可能产生剧烈偏移，取决于效应量相对某一阈值的大小 [38]。要查清决定响应位点数量的机制，需要在不同奠基者祖先成分的重复实验间展开比较，并借助单倍型解析的时间序列和定量标准，把扫荡与性状最适值动力学区分开来。

### 42.10.2 时间序列能否区分多基因适应与漂变？

区分多基因适应与遗传漂变仍无定论。对复杂性状的选择可以通过分布在许多位点上的细微等位基因频率偏移发挥作用，外观与漂变十分相似 [14, 44]。在人类中，基于 GWAS 的过度离散检验 [44] 和混合图分析 [47] 报道了身高及其他性状的推定多基因适应信号。但英国生物样本库的重新分析显示，基于 GIANT 汇总统计量的欧洲身高信号大幅减弱或消失，并提供了分层混杂的证据 [46]；另一项研究也报道，基于大量亚显著 SNP 的信号对未校正的分层极为敏感 [45]。

时间序列基因组数据提供了另一条思路。解析模型预测先有快速定向阶段，随后进入较长的稳定化阶段 [39]；多位点模型得以跨代追踪连锁位点 [7]；时间自协方差理论将中性等位基因频率协方差与适合度的加性遗传变异联系起来 [14]；经验应用也在三项 E&R 研究中定量了选择在全基因组范围内的可观贡献 [15]。不过统计学分析指出，即使在封闭群体中，抽样方差也会带来限制，并对时间协方差估计方法提出警示 [16]。在规模更大、抽样方式均一且跨越更多代的时间序列中，同步检验时间自协方差和经分层控制的多基因方法，将直接界定多基因适应在何种条件下能与漂变分开。

### 42.10.3 博物馆基因组能告诉我们多少近期选择的信息？

馆藏样本里的降解 DNA 处理起来门槛高、陷阱多 [67]。对 20 世纪初高山花鼠皮张标本做定制多重外显子捕获，并过滤可能源于死后损伤的错误掺入后，结果表明分布范围收缩后亚分化加剧，总体多样性没有变化 [68]。标本馆标本与现代 *Phytophthora infestans* 基因组显示，墨西哥以外地区的 US-1 取代了 HERB-1 [71]。当代野外实验也在缩短时间尺度。从夏季到深秋跨 10 代追踪的 10 个 *D. melanogaster* 野外群体表现出适应性追踪 [43]；在西班牙和德国对 517 个 *Arabidopsis thaliana* 品系实施的降水操控实验直接推断出了选择 [73]；*A. thaliana* 的耐旱存活等位基因同样呈现多基因适应信号 [72]。在考虑损伤与群体历史的前提下，将当代选择研究与博物馆样带结合起来，就能直接检验哪些基因组选择信号得以持久留存。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源。每条图注都写明了出处和许可。

![图 42.6](../figures/external/SCH_ch42_ancient_dna_ap_site_deamination.png)

**图 42.6.** 古 DNA 损伤：生前与死后 AP 位点的形成，以及胞嘧啶脱氨基。 原样转载自人类遗骸古线粒体 DNA 分析综述，*Journal of Genetic Engineering and Biotechnology* 24:100828 (2026), Fig. 3. https://doi.org/10.1016/j.jgeb.2026.100828。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 42.7](../figures/external/GAP_ch42_ancient_dna_workflow_extraction_to_analysis.jpg)

**图 42.7.** 古 DNA 分析的简化流程：提取、建库、测序、损伤与质控、下游分析。图中以人类骨骼材料为例。 原样转载自 Childebayeva A, Zavala EI (2023) Review: Computational analysis of human skeletal remains in ancient DNA and forensic genetics. *iScience* 26:108066, Figure 2. https://doi.org/10.1016/j.isci.2023.108066。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 42.8](../figures/external/ancibd2024_fig2_ibd_performance.png)

**图 42.8.** ancIBD 在模拟数据上检测古 DNA 中同源一致（IBD）片段的表现。 原样转载自 Ringbauer H, Huang Y, Akbari A 等 (2024) Accurate detection of identity-by-descent segments in human ancient DNA. *Nature Genetics* 56:143–151, Fig. 2. https://doi.org/10.1038/s41588-023-01582-w。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 42.9](../figures/external/adna2024_fig2_reference_bias.jpg)

**图 42.9.** 古 DNA 数据中的参考基因组偏倚。 原样转载自 Dolenz S, van der Valk T, Jin C 等 (2024) Unravelling reference bias in ancient DNA datasets. *Bioinformatics* 40:btae436, Fig. 2. https://doi.org/10.1093/bioinformatics/btae436。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Kawecki TJ, Lenski RE, Ebert D, et al. (2012) Experimental evolution. *Trends in Ecology & Evolution* 27:547-560. https://doi.org/10.1016/j.tree.2012.06.001
[2] Feder AF, Kryazhimskiy S, Plotkin JB (2014) Identifying Signatures of Selection in Genetic Time Series. *Genetics* 196:509-522. https://doi.org/10.1534/genetics.113.158220
[3] Malaspinas AS, Malaspinas O, Evans SN, et al. (2012) Estimating Allele Age and Selection Coefficient from Time-Serial Data. *Genetics* 192:599-607. https://doi.org/10.1534/genetics.112.140939
[4] Mathieson I, McVean G (2013) Estimating Selection Coefficients in Spatially Structured Populations from Time Series Data of Allele Frequencies. *Genetics* 193:973-984. https://doi.org/10.1534/genetics.112.147611
[5] Bank C, Ewing GB, Ferrer-Admettla A, et al. (2014) Thinking too positive? Revisiting current methods of population genetic selection inference. *Trends in Genetics* 30:540-546. https://doi.org/10.1016/j.tig.2014.09.010
[6] Foll M, Shim H, Jensen JD (2015) WFABC: a Wright–Fisher ABC-based approach for inferring effective population sizes and selection coefficients from time-sampled data. *Molecular Ecology Resources* 15:87-98. https://doi.org/10.1111/1755-0998.12280
[7] Terhorst J, Schlötterer C, Song YS (2015) Multi-locus Analysis of Genomic Time Series Data from Experimental Evolution. *PLOS Genetics* 11:e1005069. https://doi.org/10.1371/journal.pgen.1005069
[8] Schraiber JG, Evans SN, Slatkin M (2016) Bayesian Inference of Natural Selection from Allele Frequency Time Series. *Genetics* 203:493-511. https://doi.org/10.1534/genetics.116.187278
[9] Ferrer-Admetlla A, Leuenberger C, Jensen JD, et al. (2016) An Approximate Markov Model for the Wright–Fisher Diffusion and Its Application to Time Series Data. *Genetics* 203:831-846. https://doi.org/10.1534/genetics.115.184598
[10] Taus T, Futschik A, Schlötterer C (2017) Quantifying Selection with Pool-Seq Time Series Data. *Molecular Biology and Evolution* 34:3023-3034. https://doi.org/10.1093/molbev/msx225
[11] Iranmehr A, Akbari A, Schlötterer C, et al. (2017) CLEAR: Composition of Likelihoods for Evolve and Resequence Experiments. *Genetics* 206:1011-1023. https://doi.org/10.1534/genetics.116.197566
[12] Stern AJ, Wilton PR, Nielsen R (2019) An approximate full-likelihood method for inferring selection and allele frequency trajectories from DNA sequence data. *PLOS Genetics* 15:e1008384. https://doi.org/10.1371/journal.pgen.1008384
[13] Gompert Z (2016) Bayesian inference of selection in a heterogeneous environment from genetic time‐series data. *Molecular Ecology* 25:121-134. https://doi.org/10.1111/mec.13323
[14] Buffalo V, Coop G (2019) The Linked Selection Signature of Rapid Adaptation in Temporal Genomic Data. *Genetics* 213:1007-1045. https://doi.org/10.1534/genetics.119.302581
[15] Buffalo V, Coop G (2020) Estimating the genome-wide contribution of selection to temporal allele frequency change. *Proceedings of the National Academy of Sciences* 117:20672-20680. https://doi.org/10.1073/pnas.1919039117
[16] Lynch M, Ho WC (2020) The Limits to Estimating Population-Genetic Parameters with Temporal Data. *Genome Biology and Evolution* 12:443-455. https://doi.org/10.1093/gbe/evaa056
[17] Burke MK, Dunham JP, Shahrestani P, et al. (2010) Genome-wide analysis of a long-term evolution experiment with Drosophila. *Nature* 467:587-590. https://doi.org/10.1038/nature09352
[18] Turner TL, Stewart AD, Fields AT, et al. (2011) Population-Based Resequencing of Experimentally Evolved Populations Reveals the Genetic Basis of Body Size Variation in Drosophila melanogaster. *PLoS Genetics* 7:e1001336. https://doi.org/10.1371/journal.pgen.1001336
[19] Orozco-terWengel P, Kapun M, Nolte V, et al. (2012) Adaptation of Drosophila to a novel laboratory environment reveals temporally heterogeneous trajectories of selected alleles. *Molecular Ecology* 21:4931-4941. https://doi.org/10.1111/j.1365-294x.2012.05673.x
[20] Tobler R, Franssen SU, Kofler R, et al. (2014) Massive Habitat-Specific Genomic Response in D. melanogaster Populations during Experimental Evolution in Hot and Cold Environments. *Molecular Biology and Evolution* 31:364-375. https://doi.org/10.1093/molbev/mst205
[21] Burke MK, Liti G, Long AD (2014) Standing Genetic Variation Drives Repeatable Experimental Evolution in Outcrossing Populations of Saccharomyces cerevisiae. *Molecular Biology and Evolution* 31:3228-3239. https://doi.org/10.1093/molbev/msu256
[22] Long A, Liti G, Luptak A, et al. (2015) Elucidating the molecular architecture of adaptation via evolve and resequence experiments. *Nature Reviews Genetics* 16:567-582. https://doi.org/10.1038/nrg3937
[23] Schlötterer C, Kofler R, Versace E, et al. (2015) Combining experimental evolution with next-generation sequencing: a powerful tool to study adaptation from standing genetic variation. *Heredity* 114:431-440. https://doi.org/10.1038/hdy.2014.86
[24] Kofler R, Schlötterer C (2014) A Guide for the Design of Evolve and Resequencing Studies. *Molecular Biology and Evolution* 31:474-483. https://doi.org/10.1093/molbev/mst221
[25] Baldwin-Brown JG, Long AD, Thornton KR (2014) The Power to Detect Quantitative Trait Loci Using Resequenced, Experimentally Evolved Populations of Diploid, Sexual Organisms. *Molecular Biology and Evolution* 31:1040-1055. https://doi.org/10.1093/molbev/msu048
[26] Franssen SU, Barton NH, Schlötterer C (2017) Reconstruction of Haplotype-Blocks Selected during Experimental Evolution. *Molecular Biology and Evolution* 34:174-184. https://doi.org/10.1093/molbev/msw210
[27] Kosheleva K, Desai MM (2018) Recombination Alters the Dynamics of Adaptation on Standing Variation in Laboratory Yeast Populations. *Molecular Biology and Evolution* 35:180-201. https://doi.org/10.1093/molbev/msx278
[28] Graves JL, Hertweck KL, Phillips MA, et al. (2017) Genomics of Parallel Experimental Evolution in Drosophila. *Molecular Biology and Evolution* msw282. https://doi.org/10.1093/molbev/msw282
[29] Mallard F, Nolte V, Tobler R, et al. (2018) A simple genetic basis of adaptation to a novel thermal environment results in complex metabolic rewiring in Drosophila. *Genome Biology* 19. https://doi.org/10.1186/s13059-018-1503-4
[30] Hoedjes KM, van den Heuvel J, Kapun M, et al. (2019) Distinct genomic signals of lifespan and life history evolution in response to postponed reproduction and larval diet in Drosophila. *Evolution Letters* 3:598-609. https://doi.org/10.1002/evl3.143
[31] Michalak P, Kang L, Schou MF, et al. (2019) Genomic signatures of experimental adaptive radiation in Drosophila. *Molecular Ecology* 28:600-614. https://doi.org/10.1111/mec.14917
[32] Otte KA, Nolte V, Mallard F, et al. (2021) The genetic architecture of temperature adaptation is shaped by population ancestry and not by selection regime. *Genome Biology* 22. https://doi.org/10.1186/s13059-021-02425-9
[33] Burny C, Nolte V, Nouhaud P, et al. (2020) Secondary Evolve and Resequencing: An Experimental Confirmation of Putative Selection Targets without Phenotyping. *Genome Biology and Evolution* 12:151-159. https://doi.org/10.1093/gbe/evaa036
[34] Vlachos C, Burny C, Pelizzola M, et al. (2019) Benchmarking software tools for detecting and quantifying selection in evolve and resequencing studies. *Genome Biology* 20. https://doi.org/10.1186/s13059-019-1770-8
[35] Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128
[36] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z
[37] Barghi N, Schlötterer C (2020) Distinct Patterns of Selective Sweep and Polygenic Adaptation in Evolve and Resequence Studies. *Genome Biology and Evolution* 12:890-904. https://doi.org/10.1093/gbe/evaa073
[38] Jain K, Stephan W (2017) Modes of Rapid Polygenic Adaptation. *Molecular Biology and Evolution* 34:3169-3175. https://doi.org/10.1093/molbev/msx240
[39] Hayward LK, Sella G (2022) Polygenic adaptation after a sudden change in environment. *eLife* 11. https://doi.org/10.7554/elife.66697
[40] Bergland AO, Behrman EL, O'Brien KR, et al. (2014) Genomic Evidence of Rapid and Stable Adaptive Oscillations over Seasonal Time Scales in Drosophila. *PLoS Genetics* 10:e1004775. https://doi.org/10.1371/journal.pgen.1004775
[41] Wittmann MJ, Bergland AO, Feldman MW, et al. (2017) Seasonally fluctuating selection can maintain polymorphism at many loci via segregation lift. *Proceedings of the National Academy of Sciences* 114. https://doi.org/10.1073/pnas.1702994114
[42] Machado HE, Bergland AO, Taylor R, et al. (2021) Broad geographic sampling reveals the shared basis and environmental correlates of seasonal adaptation in Drosophila. *eLife* 10. https://doi.org/10.7554/elife.67577
[43] Rudman SM, Greenblum SI, Rajpurohit S, et al. (2022) Direct observation of adaptive tracking on ecological time scales in Drosophila. *Science* 375. https://doi.org/10.1126/science.abj7484
[44] Berg JJ, Coop G (2014) A Population Genetic Signal of Polygenic Adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412
[45] Sohail M, Maier RM, Ganna A, et al. (2019) Polygenic adaptation on height is overestimated due to uncorrected stratification in genome-wide association studies. *eLife* 8. https://doi.org/10.7554/elife.39702
[46] Berg JJ, Harpak A, Sinnott-Armstrong N, et al. (2019) Reduced signal for polygenic adaptation of height in UK Biobank. *eLife* 8. https://doi.org/10.7554/elife.39725
[47] Racimo F, Berg JJ, Pickrell JK (2018) Detecting Polygenic Adaptation in Admixture Graphs. *Genetics* 208:1565-1584. https://doi.org/10.1534/genetics.117.300489
[48] Refoyo-Martínez A, da Fonseca RR, Halldórsdóttir K, et al. (2019) Identifying loci under positive selection in complex population histories. *Genome Research* 29:1506-1520. https://doi.org/10.1101/gr.246777.118
[49] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[50] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[51] Field Y, Boyle EA, Telis N, et al. (2016) Detection of human adaptation during the past 2000 years. *Science* 354:760-764. https://doi.org/10.1126/science.aag0776
[52] Allentoft ME, Sikora M, Sjögren KG, et al. (2015) Population genomics of Bronze Age Eurasia. *Nature* 522:167-172. https://doi.org/10.1038/nature14507
[53] Haak W, Lazaridis I, Patterson N, et al. (2015) Massive migration from the steppe was a source for Indo-European languages in Europe. *Nature* 522:207-211. https://doi.org/10.1038/nature14317
[54] Lazaridis I, Patterson N, Mittnik A, et al. (2014) Ancient human genomes suggest three ancestral populations for present-day Europeans. *Nature* 513:409-413. https://doi.org/10.1038/nature13673
[55] Skoglund P, Malmström H, Raghavan M, et al. (2012) Origins and Genetic Legacy of Neolithic Farmers and Hunter-Gatherers in Europe. *Science* 336:466-469. https://doi.org/10.1126/science.1216304
[56] Fu Q, Posth C, Hajdinjak M, et al. (2016) The genetic history of Ice Age Europe. *Nature* 534:200-205. https://doi.org/10.1038/nature17993
[57] Irving-Pease EK, Refoyo-Martínez A, Barrie W, et al. (2024) The selection landscape and genetic legacy of ancient Eurasians. *Nature* 625:312-320. https://doi.org/10.1038/s41586-023-06705-1
[58] Allentoft ME, Sikora M, Refoyo-Martínez A, et al. (2024) Population genomics of post-glacial western Eurasia. *Nature* 625:301-311. https://doi.org/10.1038/s41586-023-06865-0
[59] Mallick S, Micco A, Mah M, et al. (2024) The Allen Ancient DNA Resource (AADR) a curated compendium of ancient human genomes. *Scientific Data* 11. https://doi.org/10.1038/s41597-024-03031-7
[60] Marciniak S, Bergey CM, Silva AM, et al. (2022) An integrative skeletal and paleogenomic analysis of stature variation suggests relatively reduced health for early European farmers. *Proceedings of the National Academy of Sciences* 119. https://doi.org/10.1073/pnas.2106743119
[61] Briggs AW, Stenzel U, Johnson PLF, et al. (2007) Patterns of damage in genomic DNA sequences from a Neandertal. *Proceedings of the National Academy of Sciences* 104:14616-14621. https://doi.org/10.1073/pnas.0704665104
[62] Dabney J, Meyer M, Paabo S (2013) Ancient DNA Damage. *Cold Spring Harbor Perspectives in Biology* 5:a012567. https://doi.org/10.1101/cshperspect.a012567
[63] Speidel L, Forest M, Shi S, et al. (2019) A method for genome-wide genealogy estimation for thousands of samples. *Nature Genetics* 51:1321-1329. https://doi.org/10.1038/s41588-019-0484-x
[64] Kelleher J, Wong Y, Wohns AW, et al. (2019) Inferring whole-genome histories in large population datasets. *Nature Genetics* 51:1330-1338. https://doi.org/10.1038/s41588-019-0483-y
[65] Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375. https://doi.org/10.1126/science.abi8264
[66] Hejase HA, Mo Z, Campagna L, et al. (2022) A Deep-Learning Approach for Inference of Selective Sweeps from the Ancestral Recombination Graph. *Molecular Biology and Evolution* 39. https://doi.org/10.1093/molbev/msab332
[67] Wandeler P, Hoeck PEA, Keller LF (2007) Back to the future: museum specimens in population genetics. *Trends in Ecology & Evolution* 22:634-642. https://doi.org/10.1016/j.tree.2007.08.017
[68] Bi K, Linderoth T, Vanderpool D, et al. (2013) Unlocking the vault: next‐generation museum population genomics. *Molecular Ecology* 22:6018-6032. https://doi.org/10.1111/mec.12516
[69] Díez-del-Molino D, Sánchez-Barreiro F, Barnes I, et al. (2018) Quantifying Temporal Genomic Erosion in Endangered Species. *Trends in Ecology & Evolution* 33:176-185. https://doi.org/10.1016/j.tree.2017.12.002
[70] Weiß CL, Schuenemann VJ, Devos J, et al. (2016) Temporal patterns of damage and decay kinetics of DNA retrieved from plant herbarium specimens. *Royal Society Open Science* 3:160239. https://doi.org/10.1098/rsos.160239
[71] Yoshida K, Schuenemann VJ, Cano LM, et al. (2013) The rise and fall of the Phytophthora infestans lineage that triggered the Irish potato famine. *eLife* 2. https://doi.org/10.7554/elife.00731
[72] Exposito-Alonso M, Vasseur F, Ding W, et al. (2018) Genomic basis and evolutionary potential for extreme drought adaptation in Arabidopsis thaliana. *Nature Ecology & Evolution* 2:352-358. https://doi.org/10.1038/s41559-017-0423-0
[73] Exposito-Alonso M, Burbano HA, et al. (2019) Natural selection on the Arabidopsis thaliana genome in present and future climates. *Nature* 573:126-129. https://doi.org/10.1038/s41586-019-1520-9
[74] Swarts K, Gutaker RM, Benz B, et al. (2017) Genomic estimation of complex traits reveals ancient maize adaptation to temperate North America. *Science* 357:512-515. https://doi.org/10.1126/science.aam9425
[75] Kistler L, Maezumi SY, Gregorio de Souza J, et al. (2018) Multiproxy evidence highlights a complex evolutionary legacy of maize in South America. *Science* 362:1309-1313. https://doi.org/10.1126/science.aav0207
[76] da Fonseca RR, Smith BD, Wales N, et al. (2015) The origin and evolution of maize in the Southwestern United States. *Nature Plants* 1. https://doi.org/10.1038/nplants.2014.3
[77] Ramos-Madrigal J, Smith BD, Moreno-Mayar JV, et al. (2016) Genome Sequence of a 5,310-Year-Old Maize Cob Provides Insights into the Early Stages of Maize Domestication. *Current Biology* 26:3195-3201. https://doi.org/10.1016/j.cub.2016.09.036
[78] Scott MF, Botigué LR, Brace S, et al. (2019) A 3,000-year-old Egyptian emmer wheat genome reveals dispersal and domestication history. *Nature Plants* 5:1120-1128. https://doi.org/10.1038/s41477-019-0534-5
[79] Bouby L, Figueiral I, Bouchette A, et al. (2013) Bioarchaeological Insights into the Process of Domestication of Grapevine (Vitis vinifera L.) during Roman Times in Southern France. *PLoS ONE* 8:e63195. https://doi.org/10.1371/journal.pone.0063195
[80] Ramos-Madrigal J, Runge AKW, Bouby L, et al. (2019) Palaeogenomic insights into the origins of French grapevine diversity. *Nature Plants* 5:595-603. https://doi.org/10.1038/s41477-019-0437-5
