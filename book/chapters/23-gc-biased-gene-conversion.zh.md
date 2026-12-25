# 第 23 章 GC 偏向基因转换

**地位：哺乳动物和鸟类中的 GC 偏向基因转换已验证；作为真核生物和植物中普遍存在的力量，部分验证。** 携带 G/C 与 A/T 等位基因的杂合子在重组中形成异源双链，错配修复可将一个等位基因转换为另一个。若修复偏向 G 和 C，这两类等位基因便会进入过半配子。交换频繁处，这如同对 GC 的弱选择。GC 偏向基因转换（gBGC）解释了人类与其他哺乳动物基因组中重组与 GC 含量的关联、鸟类的 GC 格局，以及许多假的正选择信号。多数真核生物和植物已有间接证据支持该机制，但植物和真菌的直接四分子分析未发现净偏向。

本仓库相关条目：[gc-biased-gene-conversion](../../theories/gc-biased-gene-conversion/THEORY.md)、[gene-conversion](../../theories/gene-conversion/THEORY.md)、[begun-aquadro-recombination-diversity](../../theories/begun-aquadro-recombination-diversity/THEORY.md)、[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)。

## 23.1 内容与历史

### 23.1.1 理论的陈述

Nagylaki 证明，在大群体中，偏向基因转换改变等位基因频率的方式与选择极为相似：一旦一对等位基因间存在转换偏向，不受青睐的等位基因会被压向低频，甚至促成群体分化 [1]。这类事件多半发生在减数分裂，源于重组异源双链错配修复时的碱基偏好，影响酵母、无脊椎动物与哺乳动物基因组的碱基组成 [2]。Galtier 等提出，偏向基因转换解释了哺乳动物基因组中 GC 含量的大尺度波动，即等容区 [3]。在群体遗传学表述中，群体尺度的偏向转换强度记作 B = 4Ne·b，其中 Ne 为有效群体大小，b 为转换偏向。平衡状态由突变与转换共同决定。平衡 GC 含量满足 GC* = 1 / (1 + λe^(−B))，λ 为 G 或 C 突变为 A 或 T 相对于反向突变的比率（图 23.2）。联合拟合突变偏向与祖先状态判定错误后，同一系数 B = 4Ne b 也可从衍生等位基因频率谱中估计 [11]。在系统发育多样的基因组中，尽管突变偏向强力驱动全局 G + C 组成，直接选择和/或偏向基因转换的副产物仍会将其大幅改变 [61]。

### 23.1.2 历史与关键论文

假说的决定性检验来自替换格局。在 14.3 Mb 灵长类非编码 DNA 中，序列演化趋向的 GC 含量与交换率呈强相关 [4]。随后对 1 Gb 灵长类非编码 DNA 的分析发现，平衡 GC 含量同样与交换率相关，且与雄性交换率的相关性强于雌性，由此排除了等容区的选择论模型，将主因指向重组热点中的偏向基因转换 [5]。Duret 与 Galtier 总结了各方证据：AT/GC 杂合子产生的 GC 配子多于 AT 配子，令 GC 等位基因在高重组区域占据优势；这一过程既塑造等容区，也推动有害的 AT→GC 突变固定 [6]。

2014 年，一项结合灵长类外类群分析非洲狩猎采集与农耕人类群体高覆盖度全基因组序列的研究，估得基因转换强度为 Nb ≈ 0.05 至 0.09 [60]。2015 年的比较综述指出，重组格局的演化动态及较大群体大小与较高 GC 含量的关联均契合 gBGC 假说 [57]。酵母全基因组四分子图谱则在转换序列中检出了 GC 偏向，转换标记位点的 GC 含量比预期高出 1.4% [74]。选择与转换还需在同一模型下拆解。Capra 等拟合了同时允许两者的模型，预测的片段覆盖人类和黑猩猩基因组的约 0.3%，并解释了人类–黑猩猩核苷酸差异的 1.2% [69]。Kostka 等进而追问，包括 HAR1 在内的人类最快演化，有多少源于 gBGC 而非选择变化 [73]。

## 23.2 预测

### 23.2.1 GC 随重组变化

局部交换率越高，平衡 GC 含量也应越高（图 23.2） [4, 5]。编码与非编码 DNA 均如此。

### 23.2.2 传递偏向

AT/GC 杂合子减数分裂时，转换片段上 GC 等位基因的传递比例应超过一半 [7, 8]。但交换与非交换路径未必一致。酵母中的偏向集中于交换 [18]，某些人类热点上则局限于非交换 [70]（图 23.3）。

![图 23.5](../figures/ch23/fig23_5_gbgc_repair_bias_conversion_tract.png)

**图 23.5. GC 偏向基因转换（gBGC）：重组驱动的向 G/C 传递偏向。** (a) 减数分裂重组异源双链内的作用机制 [2, 6, 7, 8]。在重组热点处，杂合亲本双链（G:C 与 A:T）经双链断裂与链入侵，形成含 G:T 或 A:C 错配的异源双链转换区段；减数分裂错配修复（MMR）倾向于向 G:C 方向修复（>50%），使产生 3 G:C : 1 A:T 配子的概率高于 1 G:C : 3 A:T，形成偏离孟德尔比例的 G/C 过量传递。(b) 群体遗传学后果 [1, 4, 5, 6, 13, 20]。热点处 GC 含量随重组率（r）上升。AT→GC 突变的固定概率（u）高于中性基线，GC→AT 突变则低于中性基线。由于有效类选择参数为 B = 4Ne·b，gBGC 对中性乃至弱有害变异同样能推动 AT→GC 替代，在替代模式上模拟正选择信号。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[1, 2, 4, 5, 6, 7, 8, 13, 20]。

### 23.2.3 群体大小与交配方式

有效群体与交配方式左右 gBGC。群体规模扩大和异交会增强这一过程，自交或无性生殖则将其削弱 [9, 10]。

### 23.2.4 多态性中的痕迹

弱到强（AT→GC）突变的分离频率应高于强到弱突变 [11]。这一偏移波及全基因组。高质量人类基因组数据显示，背景选择与 gBGC 共同影响多达 95% 的变异，覆盖同义位点与非转录区，足以导致群体历史推断出现强烈偏差 [54]。

### 23.2.5 干扰选择

gBGC 会加快热点区段的替换，包括损害蛋白质的 AT→GC 变化，并模仿正选择 [12, 13]。演化加速未必源于适应。快速演化区中弱到强替换的过量，本身不足以作为适应的确凿证据（图 23.4） [73]。

## 23.3 支持证据

### 23.3.1 人类中的直接传递

在 98 次人类减数分裂中，非交换型基因转换在 68% 的 AT/GC 杂合位点上传递了 GC 等位基因 [7]。精子两个热点的单交换分子测序同样证实，交换过程中 GC 等位基因获优先传递，方向与重组的突变偏向相反 [8]。更大规模的人类研究识别出 3176 个 SNP 和 61 个插入缺失的基因转换，估得非交换事件存在 67.6% 的 GC 偏向，母本转换率是父本的 2.17 倍 [40]。两条通路的表现并不总是一致。在两个精子热点上，跨越中央杂合标记的非交换事件分别以 71% 和 68% 传递 G 或 C 等位基因，同一标记上的交换却仍接近 50% [70]（图 23.3）。

### 23.3.2 哺乳动物

对 33 个哺乳动物基因组的分析显示，密码子第三位 GC 含量的演化取决于体重和基因组大小，符合 gBGC 预期 [14]。有胎盘哺乳动物的 gBGC 强度跨越两个数量级，随有效群体大小和重组率变化，在类人猿中最低 [15]。人类的全局格局看似温和。全基因组平均的 gBGC 虽处于近中性范围，但因重组集中在热点，1–2% 的基因组仍承受强 gBGC 作用 [11]。

### 23.3.3 鸟类和其他脊椎动物

覆盖 48 个鸟类基因组的比较显示，群体大、世代短的谱系在编码与非编码位点上 GC 含量都更高，GC 含量也随重组率同步升高 [16]。扩至 44 种脊椎动物后，密码子第三位 GC 含量受核型支配的方式同样符合 gBGC，爬行动物亦然 [17]。直接家系证据也已到位。一个白领姬鹟家系的 267 次非交换事件检出 0.18 的传递偏向，偏向 G 和 C 而非 A 和 T [58]。缺乏 PRDM9 的雀类则将重组定位于基因启动子，热点位置在数百万年间保持保守 [59]。

核型分化放大了局部效应。鸡基因组中，微染色体和宏染色体远端的替换率升高，替换格局也更偏向 GC，符合偏向基因转换 [75]。斑胸草雀密码子第三位的平衡 GC 含量与重组率相关，亚端粒基因（包括短于 15 Mb 的微染色体上的基因）比亚着丝粒基因更富含 GC [76]。检视姬鹟属谱系的 8423 个基因可见，弱到强替换率随重组率升高，强到弱替换率则反向下降；这一格局指向 gBGC，单靠希尔–罗伯特森干扰无法解释 [71]。

### 23.3.4 酵母和一般真核生物

酵母四分子分析发现，转换序列的 GC 含量较参与重组的标记位点高出 1.4% [74]，且 GC 等位基因的过量传递专见于交换，指向错配修复 [18]。推及更广的真核生物类群，在 GC 含量与染色体大小显著相关的 17 个物种中，有 15 种符合 gBGC，遍及所调查的全部四个主要类群 [19]。但因果方向也可能反转。在酵母 *Saccharomyces cerevisiae* 中，构建 GC 含量为 63% 而非 31% 或 43% 的 *URA3* 基因变体，大幅推高了突变率以及有丝分裂和减数分裂重组率 [62]。

### 23.3.5 无性生物

无性生殖切断了减数分裂重组。相较于有性近缘种，专性无性生殖的竹节虫中 gBGC 已处于停止状态 [10]。

### 23.3.6 假的选择信号

人类谱系上加速演化的外显子多位于雄性高重组区，携有成簇的弱到强替换 [12]。gBGC 既能在全基因组扫描中产生假的正选择信号 [13]，也在灵长类中助推有害氨基酸变化固定 [20]，并在人类群体里促使致病等位基因扩散 [21]。在 202 个人类加速区中，154 个最宜由不含 gBGC 的加速解释，38 个仅由 gBGC 解释，10 个由两者共同驱动；HAR1 和 HAR3 均归入 gBGC 一类 [73]（图 23.4）。致病变异同样向这类区段聚拢。预测的 gBGC 片段富集疾病相关多态位点，在两份致病变异目录中分别富集 2.4 倍和 1.9 倍 [69]。

适应性替换率的估计同样深受干扰。若仅统计不改变 GC 的变化，大山雀和斑胸草雀密码子零重简并位点上适应性替换的估计比例，分别从 48% 降到 22%、从 64% 降到 53% [72]。在鸟类中，唯有把受 gBGC 影响的变化分开，生活史性状与 dN/dS 之间的预期关系才会显现 [22]。对六种禽类（鸡雁小纲）和六种狭鼻类灵长动物的分析亦显示，重组和 gBGC 共同压低 dN/dS，而 gBGC 会高估 AT→GC 突变的适应性替换率 [56]。

## 23.4 反面证据与难点

### 23.4.1 四分子中没有偏向

对酿酒酵母属、脉孢菌属、衣藻属和拟南芥属全部四分子产物的全基因组测序显示，转换率在物种间相差悬殊（从酵母中 2% 的标记被转换，到两种植物中约 0.005%），尽管其中三个物种的 GC 含量与重组正相关，四个类群均未检出显著的净 AT→GC 转换偏向 [23]。拟南芥的情况尤其极端。在其四分子产物里，非交换型转换极为罕见且长度很短 [24]。

### 23.4.2 重组本身也致突变

人类新发突变在交换附近富集 [25]；来自精子的交换分子比未重组分子携带更多新发突变，主要是 C:G→T:A 转换，在 CpG 位点尤其如此 [8]。相关性本身无法确证转换偏向。不过，对超过 130,000 个人类新发突变的分析表明，大尺度的突变率变化既不产生大尺度的 GC 含量变化，也不维持人类等容区 [47]。

### 23.4.3 突变可能占上风

水稻非编码 DNA 的 GC 含量虽与重组相关，但水稻及其部分异交的野生祖先的 GC 含量都在下降 [26]。这提示突变作用强于 gBGC。

### 23.4.4 与密码子选择混淆

禾本科大多数偏好密码子以 G 或 C 结尾，必须借助非编码位点才能把 gBGC 与密码子选择分开 [27]。动物数据也需同类拆解。在 30 种非模式动物物种中，将 GC 保守突变与改变 GC 的突变分开后，大 Ne 物种确能检出翻译选择，而 gBGC 普遍存在，仍是决定 AT↔GC 突变命运的主要力量 [55]。

### 23.4.5 适合度效应

gBGC 会产生与群体大小无关的固定负荷，并使隐性有害突变长期滞留于中等频率 [28]。这种非适应力量极易与选择混淆。在五个人类群体中，受 gBGC 青睐的衍生等位基因比无偏向位点更常呈纯合状态，高出 42.2% 至 62.8%，从而抬高了隐性遗传病的预测负荷 [60]。忽略 gBGC 也会推高适应性替换的估计值，即便先对中性变异拟合群体历史模型，仍无法消除这一偏差 [72]。

## 23.5 地位与理由

### 23.5.1 地位标签及其理由

**哺乳动物和鸟类中的 gBGC：已验证。作为真核生物和植物中普遍存在的力量：部分验证。** 人类减数分裂与精子测序已直接测得传递偏向 [7, 8]，哺乳动物和鸟类的替换与多态性格局也在定量上契合模型 [5, 11, 15, 16]。比较证据支持 gBGC 存在于众多真核生物中 [19]，群体基因组学也在多数受检植物中检出了信号 [29]。但矛盾仍未消解。植物和真菌的四分子测序未发现净偏向 [23]，水稻中 GC 含量的变化似乎也由突变主导 [26]。

### 23.5.2 什么结果会改变判断

人类重组具有致突变性 [8, 25]。如果大样本减数分裂未显示传递偏向，且重组–GC 相关性最终可由突变而非转换解释，哺乳动物和鸟类中的已验证地位便会受到挑战。改变真核生物和植物中的部分验证地位，症结在于调和群体基因组学证据与两类反例：一是在 *Saccharomyces*、*Neurospora*、*Chlamydomonas* 和 *Arabidopsis* 中未检出显著净 AT→GC 偏向的四分子研究 [23]，二是突变似乎强于 gBGC 的水稻 [26]。跨类群数据还提示多层干扰：G + C 组成在受突变偏向强力驱动之外，还伴随直接选择和/或偏向基因转换的作用 [61]；30 种动物的 gBGC 强度与 Ne 不相关 [55]；GC 异质性本身也会使系统发育、选择与密码子使用分析产生偏差 [68]。修正这些判断，离不开直接减数分裂数据与偏差校正分析的结合。

## 23.6 植物、作物与葡萄

### 23.6.1 种子植物

在 200 多种种子植物中，基因 GC 含量从贫 GC、均一的基因组连续过渡到富 GC、高度不均一的基因组，期间出现过若干次独立富集，gBGC 可能起了重要作用 [30]。基因结构、重组与 gBGC 之间的相互作用，大体可解释被子植物编码区 GC 含量的大部分格局 [31]。核基因组之外亦有迹可循。八个苏铁类属的质体基因组首次报道了种子植物中的质体 gBGC，将反向重复区中降低的替换率与 GC 偏向突变归因于 gBGC [66]。

### 23.6.2 交配系统

植物自交会降低有效群体大小和有效重组率，令杂合位点变得稀少，偏向 GC 的转换随之减弱 [9]。稻属（*Oryza*）即是一例。该属密码子第三位与非编码位点的平衡 GC 含量均与重组正相关，自交的亚洲栽培稻（*O. sativa*）和非洲栽培稻（*O. glaberrima*）的平衡 GC 含量则低于异交程度较高的物种 [27]。非编码区的相关性很有分量：禾本科大多数偏好密码子以 G 或 C 结尾，若只看编码区格局，看到的很可能是密码子使用选择，未必是 gBGC [27]。

### 23.6.3 葡萄与多年生作物

11 种被子植物的群体转录组表明，大多数基因组同义位点的碱基组成远离突变–漂变平衡，gBGC 普遍存在且强于密码子使用选择 [29]。在葡萄（*Vitis vinifera*）中，与其中多数物种一致，弱到强变化的选择方向统计量随基因 GC 含量升高（图 23.1） [29]。这正是 gBGC 的预期特征。

### 23.6.4 克隆繁殖

gBGC 只经由减数分裂起作用。克隆繁殖的品种在代际扦插之间不经过减数分裂，克隆内部的 gBGC 随之停止，如同专性无性生物一样 [10]。现今葡萄的 GC 格局，是由其有性祖先塑造的。

## 23.7 用公开数据检验

### 23.7.1 数据

检验 gBGC 需备齐三类公开数据。包括重组图谱或交换数据 [24, 25]、带有外类群以确定祖先状态的群体多态性数据 [11, 29]，以及用于分析替换格局的基因组比对 [5]。

### 23.7.2 工具

常用工具分属两类模型。一类是群体遗传模型，从衍生等位基因频率谱中联合估计 gBGC、选择和突变偏向，并考虑祖先状态判定错误 [11, 29]；另一类是非平稳碱基组成的系统发育模型 [15, 22]。

### 23.7.3 分析

检验通常先从频率谱入手。统计弱到强与强到弱多态位点并比较其频率谱，弱到强变化的频率整体偏高即提示 gBGC [11]。在替换尺度上，可将非编码区的平衡 GC 含量与局部重组率作相关分析 [4, 27]；跨物种比较中，则对照自交与异交的近缘种，或有性与无性的近缘种 [10, 27]。解读 dN/dS 或适应性替换比例前，还须先把改变 GC 与不改变 GC 的替换分开 [71, 72]。脚本 [`scripts/ch23_gbgc_figures.py`](../scripts/ch23_gbgc_figures.py) 计算突变偏向和 gBGC 共同作用下的平衡 GC 含量（图 23.2）；已发表的传递比例与人类加速区分类则分别由 [`scripts/fig23_3_gc_transmission.py`](../scripts/fig23_3_gc_transmission.py) 和 [`scripts/fig23_4_har_gbgc_classes.py`](../scripts/fig23_4_har_gbgc_classes.py) 绘制（图 23.3 和图 23.4）。

### 23.7.4 什么结果会推翻理论

两项阴性结果足以推翻该假说。一是大样本减数分裂中测不到传递偏向；二是重组与 GC 含量之间不存在突变无法解释的关联。

## 23.8 近年新发现（2015–2026）

### 23.8.1 完整组装与热点周围的 GC 含量

端粒到端粒组装补齐了重复盲区。早期参考基因组遗漏的区段由此进入视野：T2T-CHM13 提供了除 Y 染色体以外所有染色体的无缺口 30.55 亿个碱基对人类基因组，在着丝粒卫星重复阵列、近期片段重复及全部五条近端着丝粒染色体短臂上新增近 2 亿个碱基对 [32]。片段重复占新增序列的近三分之一，使人类全基因组片段重复的估计比例从 5.4% 升至 7.0%（218 Mbp） [33]；近着丝粒和着丝粒重复序列占基因组的 6.2%（189.9 兆碱基），并存在多兆碱基重排和分层重复扩张 [34]。基于 T2T-CHM13 绘制的表观遗传图谱解析了 3228 万个 CpG 与 166,058 个此前未解析的染色质免疫沉淀测序峰 [35]。无缺口组装随后补全了 62,460,029 个碱基对的人类 Y 染色体，为 GRCh38-Y 新增超过 3000 万个碱基对 [36]，并解析出五种大型类人猿和合趾猿的 X 与 Y 染色体，呈现 Y 染色体的动态重排与 X 染色体的相对稳定 [37]。

上述组装本身并未测定 gBGC。但重复与同源位点的解析，使重组和碱基组成分析得以扩展到此前无法触及的区域。精细尺度的减数分裂研究则深入热点调控与基因转换。在转染的人类细胞系中，尽管局部重组率很低，PRDM9 仍频繁结合启动子；虽然 PRDM9 定位了人类和小鼠几乎全部的减数分裂重组位点，大多数结合位点并不会成为热点，而 KRAB-ZNF 和 TRIM28 相关基序可预测局部抑制 [38]。在小鼠中，单精子测序定位了决定双链断裂是否走向交换的因素 [39]。

在人类中，对 3176 个 SNP 和 61 个插入缺失基因转换的家系定位估得，非交换率为 SNP 每兆碱基每代 7.0 次、插入缺失每兆碱基每代 5.8 次，伴随 67.6% 的 GC 偏向以及 65.6% 对较短插入缺失的偏好 [40]。性别与亲本年龄的影响同样明显。母本转换更长，频率是父本的 2.17 倍，随母亲而非父亲年龄增长而上升，且在高龄母亲中不成比例地落在双链断裂区域之外以及 GC 含量相对较低的区域 [40]。在近缘哺乳动物中，基于编码序列的最大似然分析表明，普遍存在的 gBGC 在物种与基因间变化强烈，在哺乳动物中与 Ne 正相关，估计可解释 AT 与 GC 之间多达 60% 的总同义替换 [41]。

### 23.8.2 新发突变谱与 gBGC 预测的比较

2012 年对 78 个冰岛父母–子代三人组的全基因组测序估得，父亲平均年龄 29.7 岁时，人类平均新发突变率为每核苷酸每代 1.20 × 10⁻⁸，父亲年龄每增一岁，突变约增两个 [42]。更大样本拆解了性别、年龄与区域效应。在包含 108,778 个新发突变的 1548 个冰岛三人组中，父源突变数每年增加 1.51 个，母源每年增加 0.37 个；母亲年龄使 CpG>TpG 突变每年降低 0.26%、C>G 突变每年升高 0.33%，且过量的母本 C>G 突变与年龄相关的母本非交换型基因转换集中在诸如染色体 8p 上一段 20 兆碱基区段等区域 [43]。后续人类分析指出，雄性突变偏向不由精子发生驱动，相当大比例的突变具有非复制性，母亲年龄也可能影响早期胚胎突变 [45]。基于 3560 个人类基因组中约 3600 万个单例变异，精细尺度的突变倾向被推断为共同取决于相邻核苷酸上下文，以及 GC 含量、复制时间和重组率等特征 [49]。

将突变变化与人类碱基组成直接对表，对三个数据集超过 130,000 个人类新发突变的分析表明，大尺度突变率起伏不大，既不会产生大尺度 GC 含量变化，也不维持等容区；突变率与种间分歧度之间弱于预期的相关性，归因于偏向基因转换改写了固定概率 [47]。跨类群生殖系突变参数差异显著。不过，这些比较研究并未检验 gBGC。橄榄狒狒（*Papio anubis*）的速率为每碱基对每代 0.57 × 10⁻⁸，约合人类一半，却保持约 4:1 的相近雄性偏向，对突变率追踪细胞分裂的假说构成质疑 [44]。黑猩猩、大猩猩和猩猩的三人组估计值合并后高于人类年速率，达其 1.48 ± 0.08 倍 [51]；10 个灵长类基因组显示突变谱处于演化之中，唯独 CpG 转换更贴近分子钟特征 [52]。在来自 68 种脊椎动物的 151 个三人组中，每代突变率相差 40 倍，雄性偏向见于哺乳动物和鸟类而不见于爬行动物与鱼类，长期有效群体大小较大的物种往往具有更低的突变率 [50]。

## 23.9 常见错误

几类错误在实证分析中颇为常见。把一个基因中过量的 AT→GC 替换径直解读为正选择，便属典型 [12, 13]。若只研究密码子第三位，也会因密码子选择与 gBGC 混淆而误判 [27]。分析衍生等位基因频率谱时，忽略祖先状态判定错误会偏斜估计 [11]。直接假定碱基组成处于平衡同样容易失准 [29]。

## 23.10 未解决的问题

### 23.10.1 为什么直接的四分子研究没有发现偏向，而群体数据却检出了 gBGC？

直接测序与群体推断间存在明显落差。在 *Saccharomyces*、*Neurospora*、*Chlamydomonas* 和 *Arabidopsis* 中，尽管转换率差别悬殊，全四分子测序未检出显著的净 AT→GC 转换偏向 [23]；反观 11 种被子植物的群体转录组，gBGC 却呈普遍之势 [29]。相比之下，直接家系分析确实在人类 [40] 和一只白领姬鹟 [58] 的非交换型转换中测出了 GC 偏向。对跨植物与真菌的更大样本减数分裂产物测序，可直接分辨这种不一致究竟源于转换罕见时的统计效力不足、类群特异的修复，还是群体数据中的混淆因素。

### 23.10.2 分子机制是什么：交换处的错配修复，还是别的过程？

不同类群的分子路径并未收束到一处。酵母中，GC 过量传递特异于交换并指向错配修复 [18]；人类中，强 gBGC 集中在占基因组 1–2% 的热点区域 [11]，且同样发生于非交换型转换 [7]。调控与反馈进一步增添了变数：人类细胞里单靠 PRDM9 结合并不能决定热点的形成 [38]，酵母中升高的 GC 含量自身也会推高突变率与重组率 [62]。跨类群比较交换与非交换途径上的异源双链修复，是检验错配修复能否独自解释 gBGC 的直接手段。

### 23.10.3 gBGC 是否是一种抵消重组突变负荷的适应？

来自人类精子的单个交换分子携带过量新发突变，主要是 CpG 位点上的 C:G→T:A 转换，偏向基因转换恰好与之反向 [8]。这一对冲关系催生了适应假说。但反例同样鲜明：人类非交换型转换也带有 67.6% 的 GC 偏向，在高龄母亲中更不成比例地发生于双链断裂区域之外及 GC 含量相对较低的区域 [40]，而人类突变率变化并不维持大尺度的 GC 等容区 [47]。在多个类群中把转换偏向与重组伴随的致突变作用放在一起衡量，才能分辨 gBGC 究竟是适应，还是 DNA 修复的副产物。

### 23.10.4 在作物中，gBGC 和突变各自对 GC 变化贡献多少？

水稻及其部分异交的野生祖先中，非编码区 GC 含量虽与重组相关，整体 GC 却一路走低，提示突变作用压过了 gBGC [26]。作物的重组格局本身也受多重约束。精细尺度图谱表明，多样玉米中的重组在历史上保持稳定，并与有害突变负荷相关 [65]；而在 *Arabidopsis thaliana* 中，结构变异在局部抑制交换 [63]。要在驯化作物及其野生近缘种中拆分两者的份额，须联合估计突变谱、重组图谱与 gBGC。

### 23.10.5 植物中是否存在 GC 偏向基因转换，强度多大？

植物核基因组的 gBGC 至今仍依赖推断，尚未直接测得。11 种被子植物的群体转录组支持 gBGC 普遍存在 [29]，基因结构、重组与 gBGC 的相互作用可能解释被子植物编码区的大部分 GC 格局 [31]，*Oryza* 的平衡 GC 含量亦随重组升高、在自交种中下降 [27]，与自交下 gBGC 减弱一致 [9]。但直接测序未给出呼应。对 *Arabidopsis* 和 *Chlamydomonas* 的四分子测序均未发现净偏向 [23]。

近年植物研究多止步于重组定位。*Arabidopsis thaliana* 的双链断裂富集于富含 AT 的核小体耗竭启动子和某些 DNA 转座子 [64]，结构变异在 *A. thaliana* 中抑制局部交换 [63]，玉米的重组稳定且与有害突变相关 [65]。核基因组之外，植物 gBGC 的证据迄今来自苏铁质体基因组的反向重复区，那里降低的替换率与 GC 偏向突变和 gBGC 相联 [66]。核 gBGC 的真实强度，取决于跨越不同交配系统的大型减数分裂样本能否给出直接读数。

### 23.10.6 密码子使用模式中有多少真正来自 gBGC？

拆分密码子选择与 gBGC 依然棘手。两者都会改变同义位点的碱基组成。在系统发育多样的基因组中，G + C 组成受突变偏向强力驱动，又因直接选择和/或偏向基因转换大幅改变，四重简并位点普遍高于中性预期 [61]。禾本科中，大多数偏好密码子以 G 或 C 结尾，剥离选择与 gBGC 必须依赖非编码位点 [27]，且 gBGC 本身即可模仿正选择 [13]。在 30 种非模式动物物种中，将 GC 保守突变与改变 GC 的突变分开后，仅在大 Ne 物种中检出了翻译选择，gBGC 则普遍存在，支配着 AT↔GC 突变且与 Ne 无关 [55]；在六种禽类和六种狭鼻类灵长动物中，gBGC 同样导致适应性 AT→GC 替换率被高估 [56]。将 GC 保守分析推及植物与其他真核生物，即可厘清密码子偏好中有多少真正归于 gBGC。

### 23.10.7 gBGC 如何使基于分歧度的定年产生偏差？

分歧度定年假定替换率保持稳定。现实中，gBGC 与突变在不同谱系间都会变化。位点和类群间的碱基组成异质性，足以令系统发育树构建、选择检验与密码子使用估计产生偏差 [68]。有胎盘哺乳动物的 gBGC 强度横跨两个数量级，随有效群体大小和重组率变动 [15]；鸟类中，在将受影响的变化分开之前，gBGC 会掩盖生活史对 dN/dS 的效应 [22]。突变过程同样不在稳态：10 个灵长类基因组显示分子钟变化与演化的突变谱，唯独 CpG 转换更贴近分子钟特征 [52]；非人大型类人猿的三人组年突变率高于人类，使分歧时间得以与化石记录一致 [51]；人类突变谱在短时间尺度上演化 [48]；68 种脊椎动物的每代突变率更是相差 40 倍 [50]。把 GC 保守位点、CpG 转换与非平稳模型的定年结果并置核对，能直接标出 gBGC 对分子定年的扭曲幅度。

## 图

![图 23.1](../figures/ch23/published/clement2017_fig4.png)

**图 23.1.** DoS 与 GC3 及表达水平的关系。左图示 GC3 与基于 WS 变化计算的 DoS 统计量之间的相关，右图示表达水平（以 RPKM 衡量）与基于 UP 变化计算的 DoS 之间的相关。图中给出每个物种的 Pearson 相关系数（红色：在 5% 水平显著；蓝色：不显著）。原样转载自 Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLoS Genetics* 13:e1006799, Figure 4. https://doi.org/10.1371/journal.pgen.1006799。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 23.2](../figures/ch23/fig23_2_gc_equilibrium.png)

**图 23.2.** (a) 平衡 GC 含量与群体尺度偏向转换强度 B = 4Ne·b 的关系；G 或 C 突变为 A 或 T 的频率分别为反向突变的一倍、两倍或四倍。GC* = 1 / (1 + λe^(−B))，其中 λ 是突变偏向。(b) 模型说明了什么。由 [`scripts/ch23_gbgc_figures.py`](../scripts/ch23_gbgc_figures.py) 生成；计算是确定性的。

![图 23.3](../figures/ch23/fig23_3_gc_transmission.png)

**图 23.3.** 转换杂合位点上已发表的 GC 传递比例。(a) 转换产物中携带 G 或 C 等位基因的比例。虚线标出 50% 的孟德尔传递。人类非交换型转换传递 GC 等位基因的比例分别为 68% [7] 和 67.6% [40]。精子热点 F 和 K 上，非交换分别以 71% 和 68% 传递 G 或 C 等位基因，同一标记上的交换则分别为 51% 和 48% [70]。(b) 这一比较说明了什么。由 [`scripts/fig23_3_gc_transmission.py`](../scripts/fig23_3_gc_transmission.py) 生成。

![图 23.4](../figures/ch23/fig23_4_har_gbgc_classes.png)

**图 23.4.** 人类加速区与假选择信号的形成路径。(a) 202 个人类加速区的分类：154 个为不含 gBGC 的加速，38 个仅有 gBGC，10 个两者兼有 [73]。(b) 示意图：偏向 G 或 C 的修复提高弱到强替换，并可使有害的 GC 等位基因固定，令快速且偏向 GC 的区域形似正选择 [12, 20, 73]。由 [`scripts/fig23_4_har_gbgc_classes.py`](../scripts/fig23_4_har_gbgc_classes.py) 生成。

## 补充图（开放来源）

以下配图取自开放获取论文、Wikimedia Commons 及公有领域。每条图注均标明出处与许可。

![图 23.6](../figures/external/revbayes2024_fig5_posterior_params.jpg)

**图 23.6.** RevBayes 参数后验估计示例。该多态性感知模型示例用于区分平衡选择与 GC 偏向基因转换。原样转载自 Braichenko S, Borges R, Kosiol C (2024) Polymorphism-Aware Models in RevBayes: Species Trees, Disentangling Balancing Selection, and GC-Biased Gene Conversion. *Molecular Biology and Evolution* 41:msae138, Fig. 5. https://doi.org/10.1093/molbev/msae138。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。
## 参考文献

1. Nagylaki T (1983) Evolution of a large population under gene conversion. *Proceedings of the National Academy of Sciences* 80:5941-5945. https://doi.org/10.1073/pnas.80.19.5941
2. Marais G (2003) Biased gene conversion: implications for genome and sex evolution. *Trends in Genetics* 19:330-338. https://doi.org/10.1016/S0168-9525(03)00116-1
3. Galtier N, Piganeau G, Mouchiroud D, et al. (2001) GC-Content Evolution in Mammalian Genomes: The Biased Gene Conversion Hypothesis. *Genetics* 159:907-911. https://doi.org/10.1093/genetics/159.2.907
4. Meunier J, Duret L (2004) Recombination Drives the Evolution of GC-Content in the Human Genome. *Molecular Biology and Evolution* 21:984-990. https://doi.org/10.1093/molbev/msh070
5. Duret L, Arndt PF (2008) The Impact of Recombination on Nucleotide Substitutions in the Human Genome. *PLoS Genetics* 4:e1000071. https://doi.org/10.1371/journal.pgen.1000071
6. Duret L, Galtier N (2009) Biased Gene Conversion and the Evolution of Mammalian Genomic Landscapes. *Annual Review of Genomics and Human Genetics* 10:285-311. https://doi.org/10.1146/annurev-genom-082908-150001
7. Williams AL, Genovese G, Dyer T, et al. (2015) Non-crossover gene conversions show strong GC bias and unexpected clustering in humans. *eLife* 4:e04637. https://doi.org/10.7554/eLife.04637
8. Arbeithuber B, Betancourt AJ, Ebner T, et al. (2015) Crossovers are associated with mutation and biased gene conversion at recombination hotspots. *Proceedings of the National Academy of Sciences* 112:2109-2114. https://doi.org/10.1073/pnas.1416622112
9. Glémin S, Bazin E, Charlesworth D (2006) Impact of mating systems on patterns of sequence polymorphism in flowering plants. *Proceedings of the Royal Society B: Biological Sciences* 273:3011-3019. https://doi.org/10.1098/rspb.2006.3657
10. Bast J, Parker DJ, Dumas Z, et al. (2018) Consequences of Asexuality in Natural Populations: Insights from Stick Insects. *Molecular Biology and Evolution* 35:1668-1677. https://doi.org/10.1093/molbev/msy058
11. Glémin S, Arndt PF, Messer PW, et al. (2015) Quantification of GC-biased gene conversion in the human genome. *Genome Research* 25:1215-1228. https://doi.org/10.1101/gr.185488.114
12. Berglund J, Pollard KS, Webster MT (2009) Hotspots of Biased Nucleotide Substitutions in Human Genes. *PLoS Biology* 7:e1000026. https://doi.org/10.1371/journal.pbio.1000026
13. Ratnakumar A, Mousset S, Glémin S, et al. (2010) Detecting positive selection within genomes: the problem of biased gene conversion. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:2571-2580. https://doi.org/10.1098/rstb.2010.0007
14. Romiguier J, Ranwez V, Douzery EJP, et al. (2010) Contrasting GC-content dynamics across 33 mammalian genomes: Relationship with life-history traits and chromosome sizes. *Genome Research* 20:1001-1009. https://doi.org/10.1101/gr.104372.109
15. Lartillot N (2013) Phylogenetic Patterns of GC-Biased Gene Conversion in Placental Mammals and the Evolutionary Dynamics of Recombination Landscapes. *Molecular Biology and Evolution* 30:489-502. https://doi.org/10.1093/molbev/mss239
16. Weber CC, Boussau B, Romiguier J, et al. (2014) Evidence for GC-biased gene conversion as a driver of between-lineage differences in avian base composition. *Genome Biology* 15:549. https://doi.org/10.1186/s13059-014-0549-1
17. Figuet E, Ballenghien M, Romiguier J, et al. (2015) Biased Gene Conversion and GC-Content Evolution in the Coding Sequences of Reptiles and Vertebrates. *Genome Biology and Evolution* 7:240-250. https://doi.org/10.1093/gbe/evu277
18. Lesecque Y, Mouchiroud D, Duret L (2013) GC-Biased Gene Conversion in Yeast Is Specifically Associated with Crossovers: Molecular Mechanisms and Evolutionary Significance. *Molecular Biology and Evolution* 30:1409-1419. https://doi.org/10.1093/molbev/mst056
19. Pessia E, Popa A, Mousset S, et al. (2012) Evidence for Widespread GC-biased Gene Conversion in Eukaryotes. *Genome Biology and Evolution* 4:675-682. https://doi.org/10.1093/gbe/evs052
20. Galtier N, Duret L, Glémin S, et al. (2009) GC-biased gene conversion promotes the fixation of deleterious amino acid changes in primates. *Trends in Genetics* 25:1-5. https://doi.org/10.1016/j.tig.2008.10.011
21. Necşulea A, Popa A, Cooper DN, et al. (2011) Meiotic recombination favors the spreading of deleterious mutations in human populations. *Human Mutation* 32:198-206. https://doi.org/10.1002/humu.21407
22. Bolívar P, Guéguen L, Duret L, et al. (2019) GC-biased gene conversion conceals the prediction of the nearly neutral theory in avian genomes. *Genome Biology* 20:5. https://doi.org/10.1186/s13059-018-1613-z
23. Liu H, Huang J, Sun X, et al. (2017) Tetrad analysis in plants and fungi finds large differences in gene conversion rates but no GC bias. *Nature Ecology & Evolution* 2:164-173. https://doi.org/10.1038/s41559-017-0372-7
24. Wijnker E, Velikkakam James G, Ding J, et al. (2013) The genomic landscape of meiotic crossovers and gene conversions in Arabidopsis thaliana. *eLife* 2:e01426. https://doi.org/10.7554/eLife.01426
25. Halldorsson BV, Palsson G, Stefansson OA, et al. (2019) Characterizing mutagenic effects of recombination through a sequence-level genetic map. *Science* 363:eaau1043. https://doi.org/10.1126/science.aau1043
26. Jiang N, Yin D, Ou S, et al. (2026) Rapid GC content evolution in rice through GC-biased gene conversion and selection for translation efficiency. *Nature Communications* 17:8381. https://doi.org/10.1038/s41467-026-75279-z
27. Muyle A, Serres-Giardi L, Ressayre A, et al. (2011) GC-Biased Gene Conversion and Selection Affect GC Content in the Oryza Genus (rice). *Molecular Biology and Evolution* 28:2695-2706. https://doi.org/10.1093/molbev/msr104
28. Glémin S (2010) Surprising Fitness Consequences of GC-Biased Gene Conversion: I. Mutation Load and Inbreeding Depression. *Genetics* 185:939-959. https://doi.org/10.1534/genetics.110.116368
29. Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLOS Genetics* 13:e1006799. https://doi.org/10.1371/journal.pgen.1006799
30. Serres-Giardi L, Belkhir K, David J, et al. (2012) Patterns and Evolution of Nucleotide Landscapes in Seed Plants. *The Plant Cell* 24:1379-1397. https://doi.org/10.1105/tpc.111.093674
31. Glémin S, Clément Y, David J, et al. (2014) GC content evolution in coding regions of angiosperm genomes: a unifying hypothesis. *Trends in Genetics* 30:263-270. https://doi.org/10.1016/j.tig.2014.05.002
[32] Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
[33] Vollger MR, Guitart X, Dishuck PC, et al. (2022) Segmental duplications and their variation in a complete human genome. *Science* 376:eabj6965. https://doi.org/10.1126/science.abj6965
[34] Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376:eabl4178. https://doi.org/10.1126/science.abl4178
[35] Gershman A, Sauria MEG, Guitart X, et al. (2022) Epigenetic patterns in a complete human genome. *Science* 376:eabj5089. https://doi.org/10.1126/science.abj5089
[36] Rhie A, Nurk S, Cechova M, et al. (2023) The complete sequence of a human Y chromosome. *Nature* 621:344-354. https://doi.org/10.1038/s41586-023-06457-y
[37] Makova KD, Pickett BD, Harris RS, et al. (2024) The complete sequence and comparative analysis of ape sex chromosomes. *Nature* 630:401-411. https://doi.org/10.1038/s41586-024-07473-2
[38] Altemose N, Noor N, Bitoun E, et al. (2017) A map of human PRDM9 binding provides evidence for novel behaviors of PRDM9 and other zinc-finger proteins in meiosis. *eLife* 6:e28383. https://doi.org/10.7554/elife.28383
[39] Hinch AG, Zhang G, Becker PW, et al. (2019) Factors influencing meiotic recombination revealed by whole-genome sequencing of single sperm. *Science* 363:eaau8861. https://doi.org/10.1126/science.aau8861
[40] Halldorsson BV, Hardarson MT, Kehr B, et al. (2016) The rate of meiotic gene conversion varies by sex and age. *Nature Genetics* 48:1377-1384. https://doi.org/10.1038/ng.3669
[41] Galtier N (2021) Fine-scale quantification of GC-biased gene conversion intensity in mammals. *Peer Community Journal* 1:e17. https://doi.org/10.24072/pcjournal.22
[42] Kong A, Frigge ML, Masson G, et al. (2012) Rate of de novo mutations and the importance of father’s age to disease risk. *Nature* 488:471-475. https://doi.org/10.1038/nature11396
[43] Jónsson H, Sulem P, Kehr B, et al. (2017) Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature* 549:519-522. https://doi.org/10.1038/nature24018
[44] Wu FL, Strand AI, Cox LA, et al. (2020) A comparison of humans and baboons suggests germline mutation rates do not track cell divisions. *PLOS Biology* 18:e3000838. https://doi.org/10.1371/journal.pbio.3000838
[45] Gao Z, Moorjani P, Sasani TA, et al. (2019) Overlooked roles of DNA damage and maternal age in generating human germline mutations. *Proceedings of the National Academy of Sciences* 116:9491-9500. https://doi.org/10.1073/pnas.1901259116
[47] Smith TCA, Arndt PF, Eyre-Walker A (2018) Large scale variation in the rate of germ-line de novo mutation, base composition, divergence and diversity in humans. *PLOS Genetics* 14:e1007254. https://doi.org/10.1371/journal.pgen.1007254
[48] Harris K, Pritchard JK (2017) Rapid evolution of the human mutation spectrum. *eLife* 6:e24284. https://doi.org/10.7554/elife.24284
[49] Carlson J, Locke AE, Flickinger M, et al. (2018) Extremely rare variants reveal patterns of germline mutation rate heterogeneity in humans. *Nature Communications* 9:3753. https://doi.org/10.1038/s41467-018-05936-5
[50] Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291. https://doi.org/10.1038/s41586-023-05752-y
[51] Besenbacher S, Hvilsom C, Marques-Bonet T, et al. (2019) Direct estimation of mutations in great apes reconciles phylogenetic dating. *Nature Ecology & Evolution* 3:286-292. https://doi.org/10.1038/s41559-018-0778-x
[52] Moorjani P, Amorim CEG, Arndt PF, et al. (2016) Variation in the molecular clock of primates. *Proceedings of the National Academy of Sciences* 113:10607-10612. https://doi.org/10.1073/pnas.1600374113
[54] Pouyet F, Aeschbacher S, Thiéry A, et al. (2018) Background selection and biased gene conversion affect more than 95% of the human genome and bias demographic inferences. *eLife* 7:e36317. https://doi.org/10.7554/elife.36317
[55] Galtier N, Roux C, Rousselle M, et al. (2018) Codon Usage Bias in Animals: Disentangling the Effects of Natural Selection, Effective Population Size, and GC-Biased Gene Conversion. *Molecular Biology and Evolution* 35:1092-1103. https://doi.org/10.1093/molbev/msy015
[56] Rousselle M, Laverré A, Figuet E, et al. (2019) Influence of Recombination and GC-biased Gene Conversion on the Adaptive and Nonadaptive Substitution Rate in Mammals versus Birds. *Molecular Biology and Evolution* 36:458-471. https://doi.org/10.1093/molbev/msy243
[57] Mugal CF, Weber CC, Ellegren H (2015) GC‐biased gene conversion links the recombination landscape and demography to genomic base composition. *BioEssays* 37:1317-1326. https://doi.org/10.1002/bies.201500058
[58] Smeds L, Mugal CF, Qvarnström A, et al. (2016) High-Resolution Mapping of Crossover and Non-crossover Recombination Events by Whole-Genome Re-sequencing of an Avian Pedigree. *PLOS Genetics* 12:e1006044. https://doi.org/10.1371/journal.pgen.1006044
[59] Singhal S, Leffler EM, Sannareddy K, et al. (2015) Stable recombination hotspots in birds. *Science* 350:928-932. https://doi.org/10.1126/science.aad0843
[60] Lachance J, Tishkoff SA (2014) Biased Gene Conversion Skews Allele Frequencies in Human Populations, Increasing the Disease Burden of Recessive Alleles. *The American Journal of Human Genetics* 95:408-420. https://doi.org/10.1016/j.ajhg.2014.09.008
[61] Long H, Sung W, Kucukyildirim S, et al. (2018) Evolutionary determinants of genome-wide nucleotide composition. *Nature Ecology & Evolution* 2:237-240. https://doi.org/10.1038/s41559-017-0425-y
[62] Kiktev DA, Sheng Z, Lobachev KS, et al. (2018) GC content elevates mutation and recombination rates in the yeast Saccharomyces cerevisiae. *Proceedings of the National Academy of Sciences* 115:E7109-E7118. https://doi.org/10.1073/pnas.1807334115
[63] Rowan BA, Heavens D, Feuerborn TR, et al. (2019) An Ultra High-Density Arabidopsis thaliana Crossover Map That Refines the Influences of Structural Variation and Epigenetic Features. *Genetics* 213:771-787. https://doi.org/10.1534/genetics.119.302406
[64] Choi K, Zhao X, Tock AJ, et al. (2018) Nucleosomes and DNA methylation shape meiotic DSB frequency in Arabidopsis thaliana transposons and gene regulatory regions. *Genome Research* 28:532-546. https://doi.org/10.1101/gr.225599.117
[65] Rodgers-Melnick E, Bradbury PJ, Elshire RJ, et al. (2015) Recombination in diverse maize is stable, predictable, and associated with genetic load. *Proceedings of the National Academy of Sciences* 112:3823-3828. https://doi.org/10.1073/pnas.1413864112
[66] Wu CS, Chaw SM (2015) Evolutionary Stasis in Cycad Plastomes and the First Case of Plastome GC-Biased Gene Conversion. *Genome Biology and Evolution* 7:2000-2009. https://doi.org/10.1093/gbe/evv125
[68] Romiguier J, Roux C (2017) Analytical Biases Associated with GC-Content in Molecular Evolution. *Frontiers in Genetics* 8:16. https://doi.org/10.3389/fgene.2017.00016
[69] Capra JA, Hubisz MJ, Kostka D, et al. (2013) A Model-Based Analysis of GC-Biased Gene Conversion in the Human and Chimpanzee Genomes. *PLoS Genetics* 9:e1003684. https://doi.org/10.1371/journal.pgen.1003684
[70] Odenthal-Hesse L, Berg IL, Veselis A, et al. (2014) Transmission Distortion Affecting Human Noncrossover but Not Crossover Recombination: A Hidden Source of Meiotic Drive. *PLoS Genetics* 10:e1004106. https://doi.org/10.1371/journal.pgen.1004106
[71] Bolívar P, Mugal CF, Nater A, et al. (2016) Recombination Rate Variation Modulates Gene Sequence Evolution Mainly via GC-Biased Gene Conversion, Not Hill–Robertson Interference, in an Avian System. *Molecular Biology and Evolution* 33:216-227. https://doi.org/10.1093/molbev/msv214
[72] Corcoran P, Gossmann TI, Barton HJ, et al. (2017) Determinants of the Efficacy of Natural Selection on Coding and Noncoding Variability in Two Passerine Species. *Genome Biology and Evolution* 9:2987-3007. https://doi.org/10.1093/gbe/evx213
[73] Kostka D, Hubisz MJ, Siepel A, et al. (2012) The Role of GC-Biased Gene Conversion in Shaping the Fastest Evolving Regions of the Human Genome. *Molecular Biology and Evolution* 29:1047-1057. https://doi.org/10.1093/molbev/msr279
[74] Mancera E, Bourgon R, Brozzi A, et al. (2008) High-resolution mapping of meiotic crossovers and non-crossovers in yeast. *Nature* 454:479-485. https://doi.org/10.1038/nature07135
[75] Webster MT, Axelsson E, Ellegren H (2006) Strong Regional Biases in Nucleotide Substitution in the Chicken Genome. *Molecular Biology and Evolution* 23:1203-1216. https://doi.org/10.1093/molbev/msk008
[76] Nabholz B, Künstner A, Wang R, et al. (2011) Dynamic Evolution of Base Composition: Causes and Consequences in Avian Phylogenomics. *Molecular Biology and Evolution* 28:2197-2210. https://doi.org/10.1093/molbev/msr047
