# 第 23 章 GC 偏向基因转换

**地位：哺乳动物和鸟类中的 GC 偏向基因转换已验证；作为真核生物和植物中普遍存在的力量，部分验证。** 当一个携带 G 或 C 等位基因和 A 或 T 等位基因的杂合子发生重组时，异源双链中的错配修复可以把一个等位基因转换成另一个。如果转换偏向 G 和 C，这些等位基因就会进入一半以上的配子，于是在交换频繁的区域，这一过程就像是对 GC 的弱选择。GC 偏向基因转换（gBGC）解释了人类和其他哺乳动物基因组中重组与 GC 含量之间的联系、鸟类的 GC 格局，以及许多假的正选择信号。在许多真核生物和植物中它得到间接证据的支持，但在植物和真菌中直接的四分子研究没有发现净偏向。

本仓库相关条目：[gc-biased-gene-conversion](../../theories/gc-biased-gene-conversion/THEORY.md)、[gene-conversion](../../theories/gene-conversion/THEORY.md)、[begun-aquadro-recombination-diversity](../../theories/begun-aquadro-recombination-diversity/THEORY.md)、[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)。

## 23.1 内容与历史

### 23.1.1 理论的陈述

Nagylaki 表明，偏向基因转换在大群体中改变等位基因频率的方式与选择很相似：如果一对等位基因之间的转换有偏向，不受青睐的等位基因就会被推向低频，这可以使群体发生分化 [1]。大多数偏向转换事件很可能发生在减数分裂中，它们影响酵母、无脊椎动物和哺乳动物基因组的碱基组成；这一偏向是重组过程中形成的异源双链错配在修复时的偏好 [2]。Galtier 等提出，偏向基因转换解释了哺乳动物基因组中 GC 含量的大尺度变化，即等容区 [3]。在群体遗传学表述中，群体尺度的偏向转换强度为 B = 4Ne·b，其中 Ne 是有效群体大小，b 是转换偏向，而平衡 GC 含量为 GC* = 1 / (1 + λe^(−B))，其中 λ 是 G 或 C 突变为 A 或 T 相对于反向突变的比率（图 23.2）。当突变偏向和祖先状态判定错误被联合拟合时，同一系数 B = 4Ne b 也可由衍生等位基因频率谱估计 [11]。在系统发育多样的基因组中，尽管基因组 G + C 组成受到突变偏向的强烈驱动，但也通过直接选择和/或作为偏向基因转换的副产物而大幅改变 [61]。

### 23.1.2 历史与关键论文

对偏向基因转换假说的决定性检验来自替换格局。在 14.3 Mb 的灵长类非编码 DNA 中，序列演化所趋向的 GC 含量与交换率强相关 [4]。在 1 Gb 的灵长类非编码 DNA 中，平衡 GC 含量与交换率相关，而且与雄性交换率的相关强于与雌性交换率的相关，这排除了等容区的选择论模型；这一效应最可能来自重组热点中的偏向基因转换 [5]。Duret 和 Galtier 总结了以下证据：AT/GC 杂合子产生的 GC 配子多于 AT 配子，使 GC 等位基因在高重组区域占优势；这既塑造了等容区，也促进了有害的 AT→GC 突变的固定 [6]。2014 年，一项结合灵长类外类群对非洲狩猎采集和农耕人类群体高覆盖度全基因组序列的分析，估计基因转换强度为 Nb ≈ 0.05 至 0.09 [60]。2015 年，一篇比较综述指出，重组格局的演化动态以及较大群体大小与较高 GC 含量之间的关联都符合 gBGC 假说 [57]。酵母全基因组四分子图谱在转换序列中发现了可检出的 GC 偏向，转换标记位点上的 GC 含量比预期高 1.4% [74]。Capra 等随后拟合了一个同时允许选择和 gBGC 的模型，预测的片段覆盖人类和黑猩猩基因组的约 0.3%，并解释了人类–黑猩猩核苷酸差异的 1.2% [69]。Kostka 等则追问，包括 HAR1 在内的最快人类演化，有多少可由 gBGC 而非选择变化来解释 [73]。

## 23.2 预测

### 23.2.1 GC 随重组变化

在编码和非编码 DNA 中，平衡 GC 含量都应随局部交换率升高而升高（图 23.2） [4, 5]。

### 23.2.2 传递偏向

在 AT/GC 杂合子的减数分裂中，转换片段处 GC 等位基因的传递应超过一半 [7, 8]。这一偏向在交换与非交换之间不必相同：在酵母中它集中于交换 [18]，而在某些人类热点上它限于非交换 [70]（图 23.3）。

![图 23.5](../figures/ch23/fig23_5_gbgc_repair_bias_conversion_tract.png)

**图 23.5. GC 偏向基因转换（gBGC）：重组驱动的向 G/C 传递偏向。** (a) 减数分裂重组异源双链内的作用机制 [2, 6, 7, 8]。在重组热点处，杂合亲本双链（G:C 与 A:T）经双链断裂与链入侵形成含 G:T 或 A:C 错配的异源双链转换区段；减数分裂错配修复（MMR）倾向于向 G:C 方向修复（>50%），使产生 3 G:C : 1 A:T 配子的概率高于 1 G:C : 3 A:T，形成偏离孟德尔比例的 G/C 过量传递。(b) 群体遗传学后果 [1, 4, 5, 6, 13, 20]。在重组热点处，局部 GC 含量随局部重组率（r）同步升高；AT→GC 突变的固定概率（u）高于中性基线，而 GC→AT 突变的固定概率低于中性基线。由于 gBGC 的有效类选择参数为 B = 4Ne·b，它即便对中性或弱有害变异也能推动 AT→GC 替代，从而在替代模式上模拟正选择信号。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[1, 2, 4, 5, 6, 7, 8, 13, 20]。

### 23.2.3 群体大小与交配方式

gBGC 的强度应随有效群体大小和异交而增强，随自交或无性生殖而减弱 [9, 10]。

### 23.2.4 多态性中的痕迹

弱到强（AT→GC）突变的分离频率应高于强到弱突变 [11]。在高质量的人类基因组数据中，背景选择和 gBGC 共同影响多达 95% 的变异，包括同义位点和非转录区，这可能导致群体历史推断出现强烈偏差 [54]。

### 23.2.5 干扰选择

gBGC 应加快热点中的替换，包括损害蛋白质的 AT→GC 变化，并模仿正选择 [12, 13]。因此，快速演化区域中弱到强替换的过量本身并不是适应的确凿证据（图 23.4） [73]。

## 23.3 支持证据

### 23.3.1 人类中的直接传递

在 98 次人类减数分裂中，非交换型基因转换在 68% 的 AT/GC 杂合位点上传递 GC 等位基因 [7]。对精子中两个热点的单个交换分子测序表明，交换过程中 GC 等位基因被优先传递，与重组的突变偏向方向相反 [8]。一项更大规模的人类研究识别出 3176 个 SNP 和 61 个插入缺失的基因转换，同样估计非交换事件存在 67.6% 的 GC 偏向，且母本转换率是父本的 2.17 倍 [40]。在两个精子热点上，跨越中央杂合标记的非交换事件分别以 71% 和 68% 传递 G 或 C 等位基因，而同一标记上的交换仍接近 50% [70]（图 23.3）。

### 23.3.2 哺乳动物

在 33 个哺乳动物基因组中，密码子第三位 GC 含量的演化取决于体重和基因组大小，符合 gBGC 的预期 [14]。在有胎盘哺乳动物中，gBGC 强度跨越两个数量级，在类人猿中最低，并随有效群体大小和重组率变化 [15]。在人类中，全基因组的 gBGC 处于近中性范围，但由于重组集中在热点，1–2% 的基因组受到强 gBGC 的作用 [11]。

### 23.3.3 鸟类和其他脊椎动物

在 48 个鸟类基因组中，群体大、世代短的谱系在编码和非编码位点上 GC 含量都更高，GC 含量也随重组率升高 [16]。在 44 种脊椎动物中，密码子第三位 GC 含量受核型支配，方式符合 gBGC，在爬行动物中也是如此 [17]。在一个白领姬鹟家系中，267 次非交换事件显示出 0.18 的传递偏向，偏向 G 和 C 而非 A 和 T [58]。在缺乏 PRDM9 的雀类中，重组定位于基因启动子，并在数百万年间保持保守 [59]。在鸡基因组中，微染色体和宏染色体远端区域的替换率升高，替换格局也更偏向 GC，符合偏向基因转换 [75]。在斑胸草雀中，密码子第三位的平衡 GC 含量与重组率相关，亚端粒基因（包括短于 15 Mb 的微染色体上的基因）比亚着丝粒基因更富含 GC [76]。在姬鹟属谱系的 8423 个基因中，弱到强替换率随重组率升高，强到弱替换率随重组率下降，这一格局符合 gBGC，而不是单独的希尔–罗伯特森干扰 [71]。

### 23.3.4 酵母和一般真核生物

在酵母四分子中，转换序列的 GC 含量相对于参与重组的标记位点升高了 1.4% [74]。在酵母中，GC 等位基因的过量传递特异于交换，指向错配修复 [18]。在 GC 含量与染色体大小显著相关的 17 种真核生物中，有 15 种符合 gBGC，分布于所研究的全部四个主要类群 [19]。相反，在酵母 *Saccharomyces cerevisiae* 中，构建 GC 含量为 63% 而非 31% 或 43% 的 *URA3* 基因变体，大幅提高了突变率以及有丝分裂和减数分裂重组率 [62]。

### 23.3.5 无性生物

专性无性生殖的竹节虫与其有性近缘种相比，gBGC 处于停止状态 [10]。

### 23.3.6 假的选择信号

在人类谱系上加速演化的外显子含有成簇的弱到强替换，位于雄性重组率高的区域 [12]。gBGC 可以在全基因组扫描中产生假的正选择信号 [13]，在灵长类中促进有害氨基酸变化的固定 [20]，并在人类群体中促进致病等位基因的扩散 [21]。在 202 个人类加速区中，154 个最好由不含 gBGC 的加速来解释，38 个仅由 gBGC 解释，10 个由两者共同解释；HAR1 和 HAR3 属于 gBGC 一类 [73]（图 23.4）。预测的 gBGC 片段也富集疾病相关多态位点，在两份致病变异目录中分别富集 2.4 倍和 1.9 倍 [69]。在大山雀和斑胸草雀中，当只统计不改变 GC 的变化时，密码子零重简并位点上适应性替换的估计比例分别从 48% 降到 22%、从 64% 降到 53% [72]。在鸟类中，只有把受 gBGC 影响的变化分开之后，生活史性状与 dN/dS 之间的预期关系才会显现 [22]。在六种禽类（鸡雁小纲）和六种狭鼻类灵长动物中，重组和 gBGC 共同降低 dN/dS，而 gBGC 导致对 AT→GC 突变适应性替换率的高估 [56]。

## 23.4 反面证据与难点

### 23.4.1 四分子中没有偏向

对酿酒酵母属、脉孢菌属、衣藻属和拟南芥属的全部四分子产物进行全基因组测序，发现转换率差别很大（从酵母中 2% 的标记被转换到两种植物中约 0.005%），但没有任何物种存在显著的净 AT→GC 转换偏向，尽管其中三个物种 GC 与重组正相关 [23]。在拟南芥四分子中，非交换型转换极为罕见且很短 [24]。

### 23.4.2 重组本身也致突变

在人类中，新发突变富集于交换附近 [25]；来自精子的交换分子携带的新发突变多于未重组分子，主要是 C:G→T:A 转换，在 CpG 位点尤其如此 [8]。所以，重组与碱基组成之间的联系本身并不是转换偏向的确凿证据。然而，在人类中，对超过 130,000 个新发突变的分析表明，大尺度的突变率变化并不产生大尺度的 GC 含量变化，也不维持人类等容区 [47]。

### 23.4.3 突变可能占上风

在水稻中，非编码 DNA 的 GC 含量与重组相关，但水稻及其部分异交的野生祖先的 GC 含量都在下降，这提示那里突变的作用强于 gBGC [26]。

### 23.4.4 与密码子选择混淆

在禾本科中，大多数偏好密码子以 G 或 C 结尾，所以必须利用非编码位点把 gBGC 和密码子选择分开 [27]。在 30 种非模式动物物种中，将 GC 保守突变与改变 GC 的突变分开后，在大 Ne 物种中检测到了翻译选择，而 gBGC 普遍存在，并且是决定 AT↔GC 突变命运的主要力量 [55]。

### 23.4.5 适合度效应

gBGC 可以产生与群体大小无关的固定负荷，并使隐性有害突变长期维持在中等频率 [28]。这使它成为一种很容易被误认为选择的非适应性力量。在五个人类群体中，受 gBGC 青睐的衍生等位基因比无偏向位点上的衍生等位基因更常为纯合，高出 42.2% 至 62.8%，从而提高了隐性遗传病的预测负荷 [60]。忽略 gBGC 也会抬高适应性替换的估计，而先对中性变异拟合群体历史模型并不能消除这一偏差 [72]。

## 23.5 地位与理由

### 23.5.1 地位标签及其理由

**哺乳动物和鸟类中的 gBGC：已验证。作为真核生物和植物中普遍存在的力量：部分验证。** 在人类中，传递偏向已在减数分裂和精子中直接测得 [7, 8]，哺乳动物和鸟类的替换与多态性格局在定量上符合模型 [5, 11, 15, 16]。比较证据表明许多真核生物中存在 gBGC [19]，群体基因组学在所研究的大多数植物物种中检出了它 [29]。但植物和真菌的四分子测序没有发现净偏向 [23]，而在水稻中突变似乎主导了 GC 的变化 [26]。

### 23.5.2 什么结果会改变判断

在人类中，重组具有致突变性 [8, 25]。如果大样本减数分裂没有显示传递偏向，且重组–GC 相关性最终可由突变而非转换来解释，那么哺乳动物和鸟类中的已验证地位将受到挑战。改变真核生物和植物中的部分验证地位，关键在于使群体基因组学证据与在 *Saccharomyces*、*Neurospora*、*Chlamydomonas* 和 *Arabidopsis* 中未发现显著净 AT→GC 偏向的四分子研究相协调 [23]，并与突变似乎强于 gBGC 的水稻相协调 [26]。在不同类群中，G + C 组成受到突变偏向的强烈驱动，同时也伴随直接选择和/或偏向基因转换的作用 [61]；在 30 种动物中，gBGC 强度与 Ne 不相关 [55]；此外，GC 异质性可能使系统发育、选择和密码子使用分析产生偏差 [68]。直接的减数分裂数据结合偏差校正分析，可能有助于修正这些判断。

## 23.6 植物、作物与葡萄

### 23.6.1 种子植物

在 200 多种种子植物中，基因的 GC 含量从 GC 贫乏、均一的基因组到 GC 丰富、高度不均一的基因组连续变化，并有若干次独立的富集，gBGC 可能起了重要作用 [30]。基因结构、重组和 gBGC 之间的相互作用可能解释被子植物编码区 GC 含量的大部分格局 [31]。在核基因组之外，来自八个苏铁类属的质体基因组提供了种子植物中质体 gBGC 的首次报道，将反向重复区中降低的替换率和 GC 偏向突变与 gBGC 联系起来 [66]。

### 23.6.2 交配系统

在植物中，自交降低有效群体大小和有效重组率，使杂合位点变得稀少，所以偏向 GC 的转换应较少发生作用 [9]。在稻属（*Oryza*）中，密码子第三位和非编码位点的平衡 GC 含量都与重组正相关，而自交的亚洲栽培稻（*O. sativa*）和非洲栽培稻（*O. glaberrima*）的平衡 GC 含量低于异交程度较高的物种 [27]。非编码相关之所以重要，是因为禾本科大多数偏好密码子以 G 或 C 结尾，所以只看编码区的格局可能是对密码子使用的选择，而不是 gBGC [27]。

### 23.6.3 葡萄与多年生作物

在 11 种被子植物的群体转录组中，大多数基因组同义位点的碱基组成远离突变–漂变平衡，gBGC 普遍存在且强于对密码子使用的选择 [29]。在葡萄（*Vitis vinifera*）中，和这些物种中的大多数一样，弱到强变化的选择方向统计量随基因 GC 含量升高，这正是 gBGC 预期的特征（图 23.1） [29]。

### 23.6.4 克隆繁殖

gBGC 只通过减数分裂起作用。克隆繁殖的品种在一代代扦插之间不经过减数分裂，所以在克隆内部 gBGC 停止，就像在专性无性生物中一样 [10]；葡萄的 GC 格局是由其有性祖先塑造的。

## 23.7 用公开数据检验

### 23.7.1 数据

检验 gBGC 使用重组图谱或交换数据 [24, 25]、带有外类群以确定祖先状态的群体多态性数据 [11, 29]，以及用于替换格局分析的基因组比对 [5]。

### 23.7.2 工具

主要工具是从衍生等位基因频率谱联合估计 gBGC、选择和突变偏向并考虑祖先状态判定错误的群体遗传模型 [11, 29]，以及非平稳碱基组成的系统发育模型 [15, 22]。

### 23.7.3 分析

(1) 统计弱到强和强到弱的多态位点并比较其频率谱；弱到强变化的频率整体偏高表明存在 gBGC [11]。(2) 将非编码区的平衡 GC 含量与局部重组率作相关分析 [4, 27]。(3) 比较自交与异交的近缘种，或有性与无性的近缘种 [10, 27]。(4) 在解读 dN/dS 或适应性替换比例之前，先把改变 GC 的替换与不改变 GC 的替换分开 [71, 72]。脚本 [`scripts/ch23_gbgc_figures.py`](../scripts/ch23_gbgc_figures.py) 计算突变偏向和 gBGC 共同作用下的平衡 GC 含量（图 23.2）。已发表的传递比例和人类加速区分类分别由 [`scripts/fig23_3_gc_transmission.py`](../scripts/fig23_3_gc_transmission.py) 和 [`scripts/fig23_4_har_gbgc_classes.py`](../scripts/fig23_4_har_gbgc_classes.py) 绘制（图 23.3 和图 23.4）。

### 23.7.4 什么结果会推翻理论

在大样本减数分裂中没有发现传递偏向，而且重组与 GC 含量之间不存在突变无法解释的关系，就会推翻该假说。

## 23.8 近年新发现（2015–2026）

### 23.8.1 完整组装与热点周围的 GC 含量

端粒到端粒组装解析了早期参考基因组遗漏的重复区域。T2T-CHM13 提供了除 Y 染色体以外所有染色体的无缺口 30.55 亿个碱基对的人类基因组，在着丝粒卫星重复阵列、近期片段重复以及全部五条近端着丝粒染色体短臂上新增了近 2 亿个碱基对 [32]。片段重复占这些新增序列的近三分之一，使人类全基因组的估计比例从 5.4% 提高到 7.0%（218 Mbp） [33]，而近着丝粒和着丝粒重复序列占基因组的 6.2%（189.9 兆碱基），并存在多兆碱基重排和分层重复扩张 [34]。在 T2T-CHM13 上进行的表观遗传图谱绘制解析了 3228 万个 CpG 和 166,058 个此前未解析的染色质免疫沉淀测序峰 [35]。无缺口组装随后完成了 62,460,029 个碱基对的人类 Y 染色体，为 GRCh38-Y 新增了超过 3000 万个碱基对 [36]，并解析了五种大型类人猿和合趾猿的 X 和 Y 染色体，表明 Y 染色体存在动态重排，而 X 染色体更为稳定 [37]。

这些组装并未测定 gBGC，但解析重复和同源位点可能有助于将重组和碱基组成分析扩展到此前无法触及的区域。与此同时，精细尺度的减数分裂研究考察了热点调控和基因转换。在转染的人类细胞系中，尽管重组率很低，PRDM9 仍频繁结合启动子；虽然 PRDM9 定位了人类和小鼠几乎所有的减数分裂重组位点，但大多数结合位点并不会成为热点，而 KRAB-ZNF 和 TRIM28 相关的基序可预测局部抑制 [38]。在小鼠中，单精子测序定位了决定双链断裂是否成为交换的因素 [39]。

在人类中，对 3176 个 SNP 和 61 个插入缺失基因转换的家系定位估计，非交换率为 SNP 每兆碱基每代 7.0 次、插入缺失每兆碱基每代 5.8 次，存在 67.6% 的 GC 偏向，以及 65.6% 对较短插入缺失的偏好 [40]。母本转换更长，频率是父本的 2.17 倍，随母亲而非父亲年龄增长而上升，并且在高龄母亲中不成比例地发生在双链断裂区域之外以及 GC 含量相对较低的区域 [40]。在近缘哺乳动物中，最大似然编码序列分析表明普遍存在的 gBGC 在物种和基因之间变化强烈，在哺乳动物中与 Ne 正相关，估计可解释 AT 与 GC 之间多达 60% 的总同义替换 [41]。

### 23.8.2 新发突变谱与 gBGC 预测的比较

2012 年，对 78 个冰岛父母–子代三人组的全基因组测序估计，在父亲平均年龄为 29.7 岁时，人类的平均新发突变率为每核苷酸每代 1.20 × 10⁻⁸，且父亲年龄每增加一岁，突变约增加两个 [42]。更大规模的人类数据集随后解析了性别、年龄和区域效应。在包含 108,778 个新发突变的 1548 个冰岛三人组中，来自父亲的突变数每年增加 1.51 个，来自母亲的每年增加 0.37 个，而母亲年龄使 CpG>TpG 突变每年降低 0.26%、使 C>G 突变每年升高 0.33%，且过量的母本 C>G 突变和与年龄相关的母本非交换型基因转换集中在诸如染色体 8p 上一段 20 兆碱基区段等区域 [43]。进一步的人类分析认为，雄性突变偏向并非由精子发生驱动，相当大比例的突变是非复制性的，而且母亲年龄可能影响早期胚胎突变 [45]。根据 3560 个人类基因组中约 3600 万个单例变异，精细尺度的突变倾向被推断为共同取决于相邻核苷酸上下文以及包括 GC 含量、复制时间和重组率在内的特征 [49]。

将突变变化与人类碱基组成直接比较，对来自三个数据集的超过 130,000 个人类新发突变的分析表明，大尺度的突变率变化幅度不大，不会产生大尺度的 GC 含量变化，也不维持等容区，而突变率与种间分歧度之间弱于预期的相关性被归因于偏向基因转换影响了固定概率 [47]。比较研究表明，生殖系突变参数在不同类群之间存在差异，但这些研究并未检验 gBGC。橄榄狒狒（*Papio anubis*）显示出每碱基对每代 0.57 × 10⁻⁸ 的速率，大约是人类的一半，但具有相似的约 4:1 的雄性偏向，对细胞分裂追踪提出了质疑 [44]。黑猩猩、大猩猩和猩猩的三人组估计值合并后高于人类年速率，为其 1.48 ± 0.08 倍 [51]，而 10 个灵长类基因组表明突变谱在演化，同时 CpG 转换更接近分子钟特征 [52]。在来自 68 种脊椎动物的 151 个三人组中，每代突变率相差 40 倍，哺乳动物和鸟类存在雄性偏向，而爬行动物和鱼类则没有，且长期有效群体大小较大的物种往往具有较低的突变率 [50]。

## 23.9 常见错误

- 把一个基因中过量的 AT→GC 替换解读为正选择 [12, 13]。
- 只研究密码子第三位，而那里的密码子选择与 gBGC 相混淆 [27]。
- 忽略衍生等位基因频率谱中的祖先状态判定错误 [11]。
- 假定碱基组成处于平衡 [29]。

## 23.10 未解决的问题

### 23.10.1 为什么直接的四分子研究没有发现偏向，而群体数据却检出了 gBGC？

在 *Saccharomyces*、*Neurospora*、*Chlamydomonas* 和 *Arabidopsis* 中，直接四分子测序未发现显著的净 AT→GC 转换偏向，尽管转换率差别很大 [23]，而 11 种被子植物的群体转录组表明存在普遍的 gBGC [29]。相比之下，直接家系分析确实在人类 [40] 和一只白领姬鹟 [58] 的非交换型转换中检测到了 GC 偏向。对跨植物和真菌的更大样本减数分裂产物进行测序，可能有助于解决这种不一致究竟反映了转换罕见时的统计效力不足、类群特异性的修复，还是群体数据中的混淆因素。

### 23.10.2 分子机制是什么：交换处的错配修复，还是别的过程？

在酵母中，GC 过量传递特异于交换并指向错配修复 [18]，而在人类中，强 gBGC 集中在占基因组 1–2% 的热点区域 [11]，并且也发生在非交换型转换中 [7]。此外，在人类细胞中，仅靠 PRDM9 结合并不能决定热点的形成 [38]，而且在酵母中，升高的 GC 含量本身也会提高突变率和重组率 [62]。在不同类群中对跨交换和非交换途径的异源双链修复进行直接分子研究，将有助于阐明是否仅凭错配修复就能解释 gBGC。

### 23.10.3 gBGC 是否是一种抵消重组突变负荷的适应？

来自人类精子的单个交换分子携带过量的新发突变，主要是 CpG 位点上的 C:G→T:A 转换，而偏向基因转换与这种突变偏向方向相反 [8]。然而，人类的非交换型转换也显示出 67.6% 的 GC 偏向，并且在高龄母亲中不成比例地发生在双链断裂区域之外以及 GC 含量相对较低的区域 [40]，而人类突变率变化并不维持大尺度的 GC 等容区 [47]。在不同类群中将转换偏向与重组相关的致突变作用进行比较，可能有助于阐明 gBGC 是适应性的，还是 DNA 修复的副产物。

### 23.10.4 在作物中，gBGC 和突变各自对 GC 变化贡献多少？

在水稻及其部分异交的野生祖先中，非编码区 GC 含量与重组相关，但 GC 含量一直在下降，这提示那里的突变作用超过 gBGC [26]。精细尺度图谱表明，在多样的玉米中重组在历史上是稳定的，并与有害突变负荷相关 [65]，而在 *Arabidopsis thaliana* 中，结构变异在局部抑制交换 [63]。在驯化作物及其野生近缘种中联合估计突变谱、重组图谱和 gBGC，可能有助于解决突变和转换各自对作物 GC 演化贡献多少的问题。

### 23.10.5 植物中是否存在 GC 偏向基因转换，强度多大？

植物中的核 gBGC 仍然是推断出来的，而非直接测得的。11 种被子植物的群体转录组表明 gBGC 普遍存在 [29]，基因结构、重组和 gBGC 的相互作用可能解释被子植物编码区的大部分 GC 格局 [31]，并且 *Oryza* 的平衡 GC 含量随重组而升高，并在自交种中下降 [27]，与自交下 gBGC 减弱一致 [9]。然而，对 *Arabidopsis* 和 *Chlamydomonas* 的四分子测序没有发现净偏向 [23]。近期的植物基因组研究定位的是重组而非核 gBGC：*Arabidopsis thaliana* 的双链断裂富集于富含 AT 的核小体耗竭启动子和某些 DNA 转座子 [64]，结构变异在 *A. thaliana* 中抑制局部交换 [63]，而玉米的重组稳定且与有害突变相关 [65]。迄今为止，核基因组之外的植物 gBGC 证据来自苏铁质体基因组的反向重复区，那里降低的替换率和 GC 偏向突变与 gBGC 相关联 [66]。跨越不同交配系统的大型减数分裂样本可能有助于解决核 gBGC 强度的问题。

### 23.10.6 密码子使用模式中有多少真正来自 gBGC？

将密码子选择与 gBGC 分开仍然困难，因为这两种力量都会改变同义位点的碱基组成。在系统发育多样的基因组中，G + C 组成受到突变偏向的强烈驱动，但又通过直接选择和/或偏向基因转换而大幅改变，其中四重简并位点高于中性预期 [61]。在禾本科中，大多数偏好密码子以 G 或 C 结尾，因此需要非编码位点来将选择与 gBGC 分开 [27]，而且 gBGC 可以模仿正选择 [13]。在 30 种非模式动物物种中，将 GC 保守突变与改变 GC 的突变分开后，仅在大 Ne 物种中检测到了翻译选择，而 gBGC 普遍存在，支配着 AT↔GC 突变，且与 Ne 不相关 [55]。在六种禽类和六种狭鼻类灵长动物中，gBGC 导致对适应性 AT→GC 替换率的高估 [56]。将 GC 保守分析扩展到植物和其他真核生物，将有助于阐明有多少密码子偏好反映了 gBGC。

### 23.10.7 gBGC 如何使基于分歧度的定年产生偏差？

基于分歧度的定年假定替换率稳定，但 gBGC 和突变在不同谱系间都会变化。位点和类群之间的碱基组成异质性可能使系统发育树构建、选择检验和密码子使用估计产生偏差 [68]。有胎盘哺乳动物的 gBGC 强度跨越两个数量级，并随有效群体大小和重组率变化 [15]，而在鸟类中，在把受影响的变化分开之前，gBGC 会掩盖生活史对 dN/dS 的效应 [22]。突变过程也会发生变化：10 个灵长类基因组表明存在分子钟变化和不断演变的突变谱，而 CpG 转换更接近分子钟特征 [52]；非人大型类人猿的三人组年突变率高于人类，使分歧时间与化石记录相一致 [51]；人类突变谱在短时间尺度上演化 [48]；而在 68 种脊椎动物中，每代突变率相差 40 倍 [50]。比较来自 GC 保守位点、CpG 转换和非平稳模型的定年结果，可能有助于解决 gBGC 如何扭曲分子定年的问题。

## 图

![图 23.1](../figures/ch23/published/clement2017_fig4.png)

**图 23.1.** DoS 统计量与 GC3 及表达水平的关系。左图为 GC3 与基于 WS 变化计算的 DoS 之间的相关，右图为表达水平（以 RPKM 衡量）与基于 UP 变化计算的 DoS 之间的相关。图中给出每个物种的 Pearson 相关系数（红色：在 5% 水平显著；蓝色：不显著）。原样转载自 Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLoS Genetics* 13:e1006799, Figure 4. https://doi.org/10.1371/journal.pgen.1006799。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 23.2](../figures/ch23/fig23_2_gc_equilibrium.png)

**图 23.2.** (a) 平衡 GC 含量与群体尺度的偏向转换强度 B = 4Ne·b 的关系；G 或 C 突变为 A 或 T 的频率分别是反向突变的一倍、两倍或四倍。GC* = 1 / (1 + λe^(−B))，其中 λ 是突变偏向。(b) 模型说明了什么。用 [`scripts/ch23_gbgc_figures.py`](../scripts/ch23_gbgc_figures.py) 生成；计算是确定性的。

![图 23.3](../figures/ch23/fig23_3_gc_transmission.png)

**图 23.3.** 转换杂合位点上已发表的 GC 传递比例。(a) 转换产物中携带 G 或 C 等位基因的比例。虚线标出 50% 的孟德尔传递。人类非交换型转换分别以 68% [7] 和 67.6% [40] 传递 GC 等位基因。在精子热点 F 和 K 上，非交换分别以 71% 和 68% 传递 G 或 C 等位基因，而同一标记上的交换分别以 51% 和 48% 传递 [70]。(b) 这一比较说明了什么。用 [`scripts/fig23_3_gc_transmission.py`](../scripts/fig23_3_gc_transmission.py) 生成。

![图 23.4](../figures/ch23/fig23_4_har_gbgc_classes.png)

**图 23.4.** 人类加速区，以及从转换偏向到假选择信号的路径。(a) 202 个人类加速区的分类：154 个为不含 gBGC 的加速，38 个仅有 gBGC，10 个两者兼有 [73]。(b) 示意图：偏向 G 或 C 的修复提高弱到强替换，并可使有害的 GC 等位基因固定，因此快速且偏向 GC 的区域可以看起来像正选择 [12, 20, 73]。用 [`scripts/fig23_4_har_gbgc_classes.py`](../scripts/fig23_4_har_gbgc_classes.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 23.6](../figures/external/revbayes2024_fig5_posterior_params.jpg)

**图 23.6.** RevBayes 中多态性感知模型的参数后验估计示例，涉及平衡选择与 GC 偏向基因转换的区分。 原样转载自 Braichenko S, Borges R, Kosiol C (2024) Polymorphism-Aware Models in RevBayes: Species Trees, Disentangling Balancing Selection, and GC-Biased Gene Conversion. *Molecular Biology and Evolution* 41:msae138, Fig. 5. https://doi.org/10.1093/molbev/msae138。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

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
