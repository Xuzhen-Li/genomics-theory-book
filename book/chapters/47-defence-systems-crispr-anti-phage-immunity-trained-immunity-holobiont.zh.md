# 第 47 章 防御系统：CRISPR、抗噬菌体免疫、训练免疫与共生功能体

**地位：A 已验证（已在 *Streptococcus thermophilus*、*Staphylococcus epidermidis*、*Streptococcus pyogenes* 和 *Escherichia coli* 中通过实验检验了间隔序列获取与序列特异性干扰；现代证据 [2, 19, 21, 49, 50, 55]）；B 已验证（跨越细菌与古菌的比较基因组学结合模式菌株中的噬菌体感染筛选，外加细菌 STING、cGAS 和 gasdermin 实验检验；现代证据 [8, 32, 38, 59, 63, 64]）；C 有争议（存在相互竞争的选择单位模型与生态群落模型，且来自动物系统共生、小鼠传播与人类队列的证据不一；现代证据 [1, 6, 41, 42, 72, 77]）。**

## 47.1 内容与历史

### 47.1.1 理论的陈述

原核生物依靠成簇规律间隔短回文重复序列（CRISPR）与 CRISPR 相关（Cas）蛋白建立适应性免疫：细胞将病毒 DNA 片段作为间隔序列整合进 CRISPR 基因座，由小 RNA 引导 Cas 切割匹配的病毒 DNA，这一记录还能垂直传给子代 [2]。细菌和古菌的防御手段远不止这一套。它们的基因组在防御岛中集中编码多种抗噬菌体系统，涵盖先天免疫、适应性免疫以及休眠或细胞死亡途径 [7]。按照泛免疫系统模型，菌株通过水平基因转移从近缘菌株获取代价高昂的防御系统 [5]。在真核生物中，宿主与其微生物共同构成拥有共生功能体基因组的共生功能体 [4]。有学者将共生功能体提议为自然选择的一个层级 [6]，批评者则提醒，不应把共生功能体基因组选择当作零假设 [1]。另一边，训练免疫描述的是巨噬细胞、单核细胞和自然杀伤细胞等先天免疫细胞在再次遭遇病原体时增强的应答能力 [3]。

### 47.1.2 历史与关键论文

早期探索集中在噬菌体演化与原核防御。1999 年的一项研究提示，双链 DNA 有尾噬菌体共享共同祖先并带有嵌合基因组 [15]（第 54 章）。2000 年，理论模型模拟了病毒裂解如何维持水生细菌多样性 [14]。2001 年的研究则描述了限制-修饰（RM）系统如何充当自私可移动元件，引发分离后杀伤和重排 [13]。

2005 年成为 CRISPR 研究的转折点。几项序列分析相继将间隔序列追溯至噬菌体和接合质粒 [10]，在 *Yersinia pestis* 中发现与非活性前噬菌体匹配的极化添加 [11]，并注意到 *Streptococcus thermophilus* 的间隔序列数量与噬菌体敏感性之间存在表观相关性 [12]。2006 年，比较基因组学放弃了早先的 DNA 修复假说，转而提出 CRISPR–Cas 是一种类似 RNA 干扰的可遗传防御机制 [9]。2007 年的实验给出直接检验：病毒侵染会触发噬菌体间隔序列整合，增减间隔序列也会随之改变抗性 [21]。2008 年，研究者在 *Staphylococcus epidermidis* 中观察到 CRISPR 干扰直接靶向 DNA，借此阻断了接合和质粒转化 [19]。到 2010 年，两篇综述分别系统梳理了 CRISPR–Cas [17] 以及各类噬菌体抗性机制 [18]。

视野很快扩展到 CRISPR 之外。2011 年的比较基因组学发现，防御基因与可移动基因在原核生物防御岛中呈非随机聚集 [16]；2018 年的系统性筛选顺着这一特征，定位并验证了一批候选防御系统 [8]。同样基于比较基因组学，研究者把 CRISPR–Cas 适应模块追溯至 casposons，把 2 类效应蛋白追溯至可移动元件核酸酶 [22]。在多细胞宿主方面，共生功能体基因组理论于 2008 年提出 [20]，以节肢动物为主的无脊椎动物先天免疫致敏也已有系统综述 [23]。

## 47.2 预测

### 47.2.1 CRISPR 间隔序列构成原核生物可遗传的适应性记忆

CRISPR–Cas 模型把免疫过程分为三个阶段：入侵 DNA 间隔序列整合到 CRISPR 阵列（适应），阵列转录并加工为短 CRISPR RNA（表达），再次暴露时再由 RNA 引导降解同源 DNA（干扰） [26]。这些间隔序列直接整合在宿主染色体中 [28]。细胞分裂时，序列特异性抗性也随之代代相传 [2, 24]。据此建立的迭代群体模型预测出一场军备竞赛：细菌截取间隔序列成为抗噬菌体突变体，噬菌体则通过突变匹配序列或侧翼基序逃避识别 [29]。

比较分析推测，即便在近缘菌株之间，间隔序列库也会经历快速的演化更替，映照出周围不断变化的噬菌体和质粒 [9]。由于 *Staphylococcus epidermidis* 中的 CRISPR 干扰直接靶向 DNA，它能同时应对接合和质粒转化等多种水平基因转移途径 [19]（第 29 章）。有效免疫依赖自我与非我识别 [26]。唯有如此，细胞才能避免自身免疫 [28]。防御之外，CRISPR–Cas 还可能调控群体行为、毒力和 DNA 修复 [27]。

![图 47.1](../figures/ch47/fig47_1_crispr_spacer_memory.png)

**图 47.1. CRISPR–Cas 适应性免疫的三个阶段与可遗传的间隔序列记忆。** 子图（a）展示间隔序列获取（适应），其中 Cas1–Cas2 整合酶复合物将侧翼带有前间隔序列邻近基序的外源 DNA 片段（前间隔序列）整合到 CRISPR 阵列靠近前导序列的一端。子图（b）展示表达与加工为短 CRISPR RNA，随后由 RNA 引导切割匹配的病毒 DNA（干扰）以及扩展后阵列的垂直遗传。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig47_1_crispr_spacer_memory.py`](../scripts/fig47_1_crispr_spacer_memory.py) 生成。
数据来源： [2, 21, 26, 49, 50]。

![图 47.7](../figures/external/F_ch47_crispr_and_anti_crispr.png)

**图 47.7. 原核生物 CRISPR–Cas 适应性免疫三阶段与噬菌体抗 CRISPR（Acr）反防御机制。** **(a) 适应阶段（间隔区获取）：** 噬菌体注入外源 DNA 后，Cas1–Cas2 整合酶复合体切取邻近前间隔区邻近基序（PAM）的病毒前间隔区序列，并将其作为新的间隔区插入宿主染色体 CRISPR 阵列靠近前导序列（leader）的一端，形成可随细胞分裂垂直遗传的免疫记忆。**(b) 表达与加工阶段（crRNA 生成）：** CRISPR 阵列转录为前体转录本（pre-crRNA），经 Cas 或 RNase 加工为成熟短链向导 crRNA，并与 Cas 效应蛋白（如 Cas9 或 Cascade）组装成核糖核蛋白复合体。**(c) 干扰阶段（RNA 引导的靶标切割）：** 同种噬菌体再次入侵时，crRNA–Cas 复合体识别病毒 PAM 并与互补前间隔区碱基配对，切割降解外源 DNA；宿主自身 CRISPR 阵列因缺乏 PAM 而免遭自身免疫切割（自我与非我区分）。**(d) 噬菌体抗 CRISPR（Acr）反防御：** 噬菌体编码的 Acr 蛋白可在三个关键环节阻断免疫：阻断 PAM 识别与靶 DNA 结合（Acr 1）、锁死 Cas 核酸酶催化域以阻止切割（Acr 2），或在干扰前降解 crRNA 或螯合效应复合体（Acr 3）。本书原创示意图。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。图中文字为英文。

### 47.2.2 防御岛聚集多样的系统

大多数细菌和古菌把相当一部分基因投入抗寄生防御 [7]。其中，在防御岛中与可移动遗传元件呈非随机聚集的主要是毒素-抗毒素系统和限制-修饰系统，不包括 CRISPR–Cas [16]。对这种聚集有两种解释。相邻的共定位系统之间可能存在功能协作，也可能是水平迁移能力叠加毒素-抗毒素等成瘾特性，驱使它们在基因组汇中非适应性地堆积起来 [16]。

同时携带多种防御系统会拖累适合度。泛免疫系统模型据此提出，单个菌株只持有其中一部分，其余则借由水平转移从近缘菌株的泛基因组中获取 [5]（第 29 章）。在不同门、物种和菌株之间，抗病毒系统库的组成差别极大，这与基因组大小、病毒威胁和生活方式相关 [33]。前噬菌体、接合元件和噬菌体卫星自身也编码防御系统，因此这些基因座既卷入可移动元件间的基因组内冲突 [31]，也参与病毒间竞争 [34]。

![图 47.2](../figures/ch47/fig47_2_defence_islands.png)

**图 47.2. 多样抗噬菌体防御系统在原核生物防御岛中的聚集。** 子图（a）描绘了一个细菌基因组防御岛，其中包含共定位的限制—修饰、毒素—抗毒素、流产感染和环寡核苷酸信号系统，以及可移动遗传元件基因。子图（b）总结了关联推断发现流程——对邻近已知防御基因座的基因进行计算预测，随后在 *Escherichia coli* 中开展异源重构和噬菌体感染测定。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig47_2_defence_islands.py`](../scripts/fig47_2_defence_islands.py) 生成。
数据来源： [8, 16, 32, 38, 63, 64]。

![图 47.5](../figures/ch47/fig47_5_phage_defence_systems_arms_race.png)

**图 47.5. 原核生物抗噬菌体防御系统与噬菌体反防御军备竞赛。** 细菌细胞以多层防御应对噬菌体感染。在细胞表面（第 1 阶段），表面受体修饰和超感染排斥阻断吸附和 DNA 注入。在细胞质中，限制—修饰（R-M）酶切割未甲基化的噬菌体 DNA，而宿主 DNA 因甲基化受到保护（第 2 阶段，先天 DNA 切割）[13]；CRISPR–Cas 效应复合物在 crRNA 间隔序列引导下切割匹配的病毒核酸（第 3 阶段，适应性免疫）[2]。在第 4 阶段，流产感染（Abi）、CBASS 和 Thoeris 利用环核苷酸信号，在噬菌体裂解释放之前触发细胞休眠或死亡，这种利他性阻滞保护了邻近的克隆细胞 [5, 8]。噬菌体则用抗限制和 DNA 修饰蛋白、抗 CRISPR（Acr）抑制蛋白以及环核苷酸海绵或核酸酶来对抗这些防御。插图展示一个基因组防御岛：多种防御系统（R-M、CRISPR–Cas、CBASS、Abi、Thoeris）两侧有整合酶和转座子，可通过水平基因转移传播，这与泛免疫系统的观点一致 [5, 7, 8, 16]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[2, 5, 7, 8, 13, 16]。

### 47.2.3 共生功能体作为选择单位

支持者把动物和植物视为共生功能体（宿主加微生物），认为它们拥有共同的共生功能体基因组 [4]，并主张将其作为自然选择的一个单位 [6, 20]。该理论依托四项概括：普遍存在的共生关系、代际传播、适合度效应，以及宿主或微生物的遗传变异 [20]。按这一思路，微生物的快速变化或许能为宿主演化争取时间 [6, 20]。植物研究也引入了这一视角。它将植物适合度视为宿主与微生物群共同作用的结果 [44]，既受宿主选择约束，也受微生物间互作塑造 [43]。

对立观点将宿主和微生物组看作生态群落。在水平传播和适合度冲突的制约下，覆盖整个微生物组的伙伴忠实度不太可能存在 [41]。在“牵绳上的生态系统”模型里，共生体演化出竞争能力，宿主则演化出控制机制 [39]。即便观察到宿主特异性的微生物群，或出现群落亲缘关系与宿主系统发育平行的系统共生 [42]，本身也并不意味着以宿主利益为导向的协同演化 [1]。

![图 47.3](../figures/ch47/fig47_3_holobiont_vs_community.png)

**图 47.3. 对宿主—微生物组关联的竞争性演化解读。** 子图（a）描绘了共生功能体与共生功能体基因组模型，其中垂直传播与高伙伴忠实度使宿主与微生物的适合度保持一致，从而使联合体响应选择。子图（b）描绘了生态群落（“牵绳上的生态系统”）模型，其中水平获取、微生物间竞争和宿主控制塑造群落组成，而不存在共生功能体层面的选择。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig47_3_holobiont_vs_community.py`](../scripts/fig47_3_holobiont_vs_community.py) 生成。
数据来源： [1, 6, 39, 41, 77]；[需补引: 此子图的公开数据集]。

## 47.3 支持证据

### 47.3.1 间隔序列获取实验

攻毒实验最先检验了间隔序列的功能。病毒侵染会触发源自噬菌体的间隔序列整合进 CRISPR 基因座，增减间隔序列也会直接改变噬菌体抗性 [21]。在 30 个对噬菌体不敏感的 *Streptococcus thermophilus* 突变体中，向 CRISPR1 添加一段 29–31 nt（最常见为 30 nt）的间隔序列最为频发，迭代添加还能进一步提高抗性，而免疫起效依赖于前间隔序列的一致性以及下游的 NNAGAAW 基序 [55]。在 *S. thermophilus* 中历时 15 天、追踪超过 500,000 个间隔序列的监测表明，群体存在针对自我靶向的选择，几乎所有靶标均携带前间隔序列邻近基序（PAM），整合位点也呈现可重复的位置偏倚 [52]。

后续生化实验逐一拆解了整合机制。纯化的 *Escherichia coli* Cas1–Cas2 会把带有游离 3′-OH 末端的前间隔序列整合到重复序列末端 [50]；*Streptococcus pyogenes* Cas1–Cas2 遇到非 CRISPR 位点就会停滞，借此限制脱靶插入 [48]；*S. pyogenes* Cas9 则负责筛选 5′-NGG-3′ PAM [49]。整合底物和引导方式也不止一种：逆转录酶-Cas1 融合蛋白可同时整合 DNA 和 RNA [47]，部分匹配的间隔序列也能引导系统针对逃逸突变体获取新间隔序列 [54]。上升到群体层面，间隔序列多样性会驱动病毒快速灭绝 [45]；*S. thermophilus*–phage 2972 协同演化固定了靶向区域的 SNP 和嵌合噬菌体 [51]；细胞究竟倾向诱导型 CRISPR–Cas 还是组成型防御，则由感染风险决定 [46]。至于 CRISPR–Cas 在与噬菌体的博弈中如何演化与传播，目前尚无定论 [26]。

### 47.3.2 防御系统的系统性发现

防御岛的聚集特征成了搜寻新系统的路标 [16]。借助这一规律，系统性筛选迅速定位出一批候选免疫系统，并通过实验验证了它们的活性 [8]。另一项涵盖大多数细菌和古菌基因组的生物信息学预测，经在 *Escherichia coli* 中重构检验后，确认了包括预测核苷三磷酸酶在内的酶促抗噬菌体防御系统 [38]。还有一项结合基因组学与感染筛选的工作检出了 21 种抗噬菌体系统，涵盖毒素-抗毒素防御模块，以及真核样 ISG15、动力蛋白样和 SEFIR 结构域 [32]。

高通量筛选将已知细菌防御系统从屈指可数的几种扩充到一百多种 [30]。已完成表征的代表包括合成 cCMP 和 cUMP 的 Pycsar 嘧啶环化酶 [60]、成孔细菌 gasdermin [59]、原核抗病毒 STAND（Avs）受体 [58]，以及能抵御 DNA 和 RNA 噬菌体的 NACHT 模块蛋白 [56]。研究者在 15 种系统中分离出 177 株逃逸噬菌体突变体，结果提示这些系统趋同于感知噬菌体复制、结构组分或宿主接管 [57]。可移动元件同样编码防线：*E. coli* 的 P2 样噬菌体和 P4 样卫星就携带包含 PARIS 在内的抗病毒热点 [34]。在规模化注释工具方面，DefenseFinder 扫描了 21,000 个基因组 [33]，PADLOC 则识别出 6 个新亚型以及 1 个推定的新系统 [61]。它们在基因组间如何传播，眼下仍未厘清。

### 47.3.3 先天感受器的细菌起源

若干动物细胞自主性先天免疫组分，追根溯源都来自细菌抗噬菌体基因 [68]（第 34 章）。干扰素基因刺激因子（STING）即为代表。它的功能同源物就位于原核生物防御岛中 [63]。晶体结构解析表明，细菌 STING 组装成最小同源二聚体，感知相邻 CD-NTase 产生的环二-GMP，进而聚集成丝状结构，驱动 Toll/白细胞介素-1 受体（TIR）寡聚化和 NAD⁺ 裂解 [63]。通过与 *Crassostrea gigas* TIR–STING 比较可以看出，后生动物演化出的新增结构把 STING 引向了转录调控，而 STING 感知环二核苷酸的机制起源于细菌 [63]。

类似的细菌同源线索远不止 STING。超过 10% 的原核基因组中都能找到细菌 cGAS 操纵子的分化版本；噬菌体感染时，它合成 cGAMP，触发磷脂酶介导的细胞死亡 [64]。CBASS Cap4 受体则利用 SAVED 结构域区分 2′–5′- 和 3′–5′-连接的环寡核苷酸 [70]。在细菌 Thoeris 系统中，TIR 结构域产生一种环 ADP-核糖异构体以激活 ThsA 的 NAD⁺ 耗竭 [69]，这与植物和哺乳动物 TIR 的 NAD⁺ 裂解活性相呼应 [65, 71]。gasdermin [59]、Avs 受体 [58] 和 NACHT 蛋白 [56] 也已报道细菌同源物。其余先天感受器有多少同样起源于细菌，目前尚不清楚。

## 47.4 反面证据与难点

### 47.4.1 共生功能体基因组的证据有限

宿主及其微生物究竟作为选择单位，还是仅构成普通生态系统，学界仍在争论。质疑声音主要出自理论分析。在一篇不含实测数据的立场论文中，批评者指出，紧密或互利的共生关系以及宿主特异性群落，无需依赖针对宿主利益的选择即可出现 [1]。另一些学者认为，在水平传播和适合度冲突的制约下，整个微生物组范围的伙伴忠实度不太可能存在 [41]。

不同体系的实证结果彼此拉锯。在受控条件下，涵盖四个演化支的 24 种动物以及 7 种野生人科动物都表现出系统共生，种间移植还降低了存活率和表现 [42]。肠道细菌系统发育在很大程度上与人科动物 [75] 及近期分化的哺乳动物 [74]（另见 [78]）相匹配；在野生来源的近交系小鼠中，大多数属在 10 代内呈垂直传播 [77]。人类队列却呈现出另一幅图景。在共享环境的 1046 名健康人中，肠道组成与遗传祖源没有显著关联，共同家庭环境、饮食、药物和人体测量指标反而解释了超过 20% 的变异 [72]。在涵盖 24 个队列的 18,340 名个体中，410 个属里只有 9 个出现在超过 95% 的样本中，且仅有 *LCT* 达到全研究显著性 [73]，尽管 416 对英国双胞胎研究仍揭示了包括 *Christensenellaceae* 在内的可遗传分类群 [76]。

### 47.4.2 防御系统代价高且常丢失

原核防御系统频繁获得，也频繁丢失 [7]。它们在短时间尺度上反复脱落，提示维持这些系统带有适合度代价 [5]。在 *Streptococcus thermophilus*–phage 2972 竞争实验中，Cas 表达本身存在代价，Cas 缺陷突变体胜过了野生型；相比之下，最多添加 4 个间隔序列不带来组成型代价，唯有暴露于噬菌体并触发激活时，才会产生较小的条件性代价 [83]。模型与实验演化表明，组成型受体防御附带固定开销，对诱导型 CRISPR–Cas 的投入则取决于感染风险 [46]。

CRISPR–Cas 与基因流的关系并不单向。尽管 *Staphylococcus epidermidis* 中的 CRISPR 干扰阻断了接合和转化 [19]，三项比较指标却均未检出阵列长度与近期水平基因转移之间存在显著依赖关系 [84]。在 *Pectobacterium atrosepticum* 中，CRISPR–Cas 虽能抑制普遍性转导，更常见的却是增强普遍性转导，甚至动员了一个 CRISPR–Cas 基因座 [81]。在完整基因组里，间隔序列数量和 III 型系统与前噬菌体呈负相关，溶原菌反而更常编码 I 型和 II 型系统 [82]。其他系统的维持同样伴随着代价或自私行为：限制-修饰系统容易丢失，在小基因组中饱和于两次出现 [36]，并能通过分离后杀伤发挥自私作用 [13]；流产感染会牺牲被感染的细胞 [37]；可移动元件编码的防御系统则可用于自私维持 [31]。

### 47.4.3 实验室军备竞赛可能不同于自然状况

实验室协同演化可能偏离理论预期 [29]（第 33 章）。针对 *Streptococcus thermophilus* 与裂解性噬菌体，30 天连续传代演化出一场以噬菌体灭绝收场的军备竞赛 [88]，高间隔序列多样性也会迅速导致病毒灭绝 [45]。但另一项 *S. thermophilus*–phage 2972 研究却出现不同局面：噬菌体侵入了单间隔序列突变体，敏感细菌在高噬菌体密度下得以存活，双间隔序列突变体则未能建立 [29]。培养环境的空间结构同样左右演化走向：液体培养中大多数细菌只获得一个间隔序列，固体培养基上却长出了携带多个间隔序列的菌落 [79]。

噬菌体自身编码超过 20 个抗 CRISPR 蛋白家族 [89]，其中包括三个专门抑制 *Neisseria meningitidis* Cas9 的家族 [90]。基于个体的模型预测，CRISPR–Cas 可以稳定共存，但只要病毒多样性越过与突变率和群体大小成正比的阈值，系统就会失效并丢失 [93]。放眼全球，覆盖 3042 个样本、总量超过 5 Tb 的宏基因组检出了超过 125,000 个部分 DNA 病毒基因组 [91]，而真正与已知前间隔序列匹配的间隔序列只有 1% 至约 19%（全球约 7%） [85]。综述指出，实验室研究需要更高的生态真实性 [86]，复杂群落中的协同演化依然存在诸多未知 [92]。实验室里的军备竞赛很难直接预测自然动态。

## 47.5 地位与理由

### 47.5.1 地位标签及其理由

陈述 A（CRISPR–Cas 作为原核生物可遗传的适应性免疫记忆）评级为**已验证**。支持证据覆盖了多个物种与反应环节。多项独立实验记录到，细菌 [21] 与 *Streptococcus thermophilus* [55] 均存在噬菌体间隔序列整合及抗性，*Staphylococcus epidermidis* 依靠 DNA 靶向阻断接合 [19]，*Streptococcus pyogenes* Cas9 负责选择 PAM [49]，纯化的 *Escherichia coli* Cas1–Cas2 则可直接执行整合 [50]。这些结果也汇总在系统综述 [2, 95] 以及涵盖 2 类、6 型和 33 个亚型的分类体系之中 [96]。

陈述 B（防御岛中存在多样的抗噬菌体系统，且部分动物先天感受器具有细菌起源）同样为**已验证**。这一判断依托两方面证据。一方面，独立筛选和噬菌体感染检验验证了多种防御岛系统 [8, 32, 38]，支持了此前的比较综合研究 [7]；另一方面，结构与功能研究显示，STING [63]、cGAS–cGAMP [64]、gasdermin [59] 和 NACHT 蛋白 [56] 均具有细菌起源或同源物。

陈述 C（共生功能体作为选择单位）仍属**有争议**。共生功能体选择框架 [4, 6] 遭到生态群落观点的批评，后者直接质疑整个微生物组范围的伙伴忠实度 [1, 41]。实证研究既报道了动物的系统共生 [42] 与小鼠中的垂直传播 [77]，也在人类队列中看到强烈的环境主导作用与有限的宿主遗传效应 [72, 73]。训练免疫 [3, 97] 与微生物组稳定性 [94] 在第 47.8 节讨论。

### 47.5.2 什么结果会改变判断

现有证据大多停留在实验室尺度。综述指出，实验室中的噬菌体与细菌研究需要更高的生态真实性 [86]；目前对 Cas 适合度代价的测定，也出自 *Streptococcus thermophilus* 与 phage 2972 的实验室竞争实验 [83]。在自然多物种群落中实地测定 CRISPR–Cas 活性、防御岛更替及维持代价，或许能帮我们看清这些系统在实验室之外多大程度上塑造着噬菌体动态。

围绕陈述 C，争论焦点已经很清楚。支持者勾勒出评估共生功能体假说的可反驳框架 [4]，批评者则告诫不要把共生功能体基因组选择当作零假设来接受 [1]。人类队列一方面报道了强烈的家庭与环境影响 [72]，另一方面只检出极少数达到全研究显著性的宿主遗传位点 [73]。在自然群体中开展纵向传播实验，并采用能把宿主遗传与共享环境剥离开来的实验设计，可能有助于弄清伙伴忠实度在何时才足以支持共生功能体层面的选择。至于训练免疫，已有研究提出专门的实验标准，将其与耐受、致敏和分化区分开来 [98]。把这套标准应用到动物和人类研究中，或许能进一步理清它的持久性。

## 47.6 植物、作物与葡萄

### 47.6.1 植物微生物组与抑病土壤

健康植物寄居着分类学上结构有序的微生物群，它们为植物带来促生长、养分吸收、逆境耐受和病原体抗性 [108]。宿主选择与微生物间互作共同塑造了这些群落 [43]，进而左右植物适合度 [44]。以自然土壤中受控生长的 *Arabidopsis thaliana* 为例，土壤类型强烈界定了根系细菌群落的面貌 [106, 107]；惰性植物细胞壁特征作为信号引导了约 40% 的根系微生物群 [106]，对 600 多株植物的分析还显示，内生区室富含放线菌门和变形菌门的科，并随基因型和发育阶段呈定量变化 [107]。主要农作物也呈现类似格局。水稻的三个根系生态位会迅速招募受地点、土壤、基因型和栽培方式塑造的真细菌和产甲烷古菌 [102]。玉米田间研究则在自交系间识别出超越田块、株龄和天气效应的可遗传根际变异 [99, 103]。防御层面，植物表现出涉及受体、信号转导酶和染色质改变的先天免疫致敏 [100, 101]，在 *Arabidopsis* [104, 105] 和番茄 [105] 中还观察到跨代抗性。此处尚缺抑病土壤的直接研究 [需补引: 抑病土壤的直接研究]。

### 47.6.2 土壤微生物与葡萄园表现

葡萄（*Vitis vinifera*）的各个器官都栖居着不同菌群：动态变化的细菌和真菌群落定殖于叶片 [118]，内生菌分布于花、浆果和种子 [120]，细菌则遍布根系与地上器官 [115]。在跨越四大洲的 200 份葡萄园土壤中，空间距离主要解释了全球和国家尺度的真菌与原核生物 β 多样性，气候则与真菌 α 多样性相关 [109]。土壤是主要的微生物储库。它提供了大多数器官相关细菌类群 [115]，并在意大利北部和西班牙的葡萄园里与葡萄共享近 60% 的属 [112]。农艺措施与嫁接同样重塑着这些群落：在纳帕谷，覆盖作物、耕作以及常规、有机或生物动力管理通过土壤 pH、碳库和氮库塑造细菌群落 [114]；把 Barbera 嫁接到四种砧木上改变了根系细菌的丰富度、多样性和网络结构，同时保留了预测的及潜在的促植物生长性状 [111]。到了酿造环节，葡萄与发酵微生物群表现出受品种、年份和气候制约的区域生物地理分布 [110, 116, 117]，在加利福尼亚 200 多次发酵中还与成品葡萄酒代谢物相关 [113]。叶际群落对所测试的杀菌剂和生物防治处理则表现出恢复力 [119]。

## 47.7 用公开数据检验

### 47.7.1 数据

公开参考库已能支撑大规模检验。原核生物方面，基因组分类学数据库（GTDB R06-RS202）将 254,090 个细菌基因组和 4316 个古菌基因组组织为 45,555 个细菌物种簇和 2339 个古菌物种簇 [121]。病毒基因组由 IMG/VR v4 汇编，共收录超过 1500 万个病毒基因组和片段，归并为 870 万个病毒操作分类单元，其中 231,408 个具备高质量代表序列 [122]；该工作接续了一项涵盖 3042 个样本、超过 5 Tb 数据的调查 [91]。人类肠道资源则包括统一人类胃肠道基因组集（来自 4644 种原核生物的 204,938 个非冗余基因组） [123]、覆盖各身体生境的人类微生物组计划 [125]，以及 MetaHIT 目录（来自 124 名欧洲个体的 330 万个非冗余微生物基因） [126]。环境与植物基准数据集主要有地球微生物组计划 [124]，以及受控条件下的 *Arabidopsis thaliana* 根系微生物群调查 [106, 107]。

### 47.7.2 工具

不同环节均已有成熟的生信分析工具。检测 CRISPR 阵列与 Cas 蛋白可使用 CRISPRCasFinder [132]、CRISPRDetect（可精修重复序列与间隔序列边界，并识别 44–50 nt 超大重复序列） [133]，以及早期的 CRISPRFinder 网页工具 [137]。更广泛的抗病毒武器库可通过 DefenseFinder [33] 和 PADLOC 注释，后者将隐马尔可夫模型（HMM）搜索与可定制的共线性标准相结合 [61]，并配合加速的 HMM 搜索（HMMER3） [136] 与序列比对（MAFFT） [135]。前噬菌体与病毒序列的检测和核查依托 PHASTER [134]、VirSorter2（在多种 DNA 和 RNA 病毒中 F1-scores 高于 0.8） [129] 以及 CheckV，其中 CheckV 用于估计完整度并去除宿主污染 [130]。在微生物组谱分析环节，Kraken 2 执行快速的 k-mer 分类 [131]，DADA2 把精确的 Illumina 扩增子变异解析至 1 个核苷酸 [127]，phyloseq 则支持可重复的 R 分析 [128]。

### 47.7.3 分析

实际分析会按科学问题分路径展开。在自然群落中，对 CRISPR 基因座的纵向宏基因组重建（以结合群体遗传学建模的六年酸性矿山排水时间序列为例）把间隔序列尾端保守性、选择清除同持续存在的病毒直接联系起来 [142]。对于宿主微生物组，全基因组关联和家系研究用来检验宿主遗传与微生物类群及通路的关联，涉及涵盖 18,340 名个体的 MiBioGen 联盟 [73]、1126 对英国双胞胎 [138]、1514 名宏基因组受试者 [139]、123 个家庭中的 1561 名健康个体 [140]，以及从覆盖 93 名个体和 15 个身体部位的人类微生物组计划宏基因组中挖掘出的宿主 DNA [141]。统计上，MaAsLin 2 中的多变量线性模型与混合模型能在控制错误发现的同时处理稀疏的成分型宏组学关联 [143]；无亲缘关系的同户比较则能把环境效应与祖源遗传效应分离开来 [72]。

### 47.7.4 什么结果会推翻这一框架

这一框架面临几项直接的反驳检验。尽管仅有 1% 至约 19% 的 CRISPR 间隔序列与数据库序列匹配，其余未匹配序列仍与物种特异性的可移动组共享核苷酸组成 [85]。一旦有证据表明间隔序列并非源自可移动元件，适应性免疫模型就会遭到削弱。在物种演化时间尺度上，三项指标均未检出阵列长度与近期水平基因转移之间存在显著负依赖关系，这已经限制了 CRISPR–Cas 对基因流的抑制作用 [84]。转向共生功能体基因组概念，尽管诸如 *Christensenellaceae* 等类群具有可遗传性 [76]，但相对于家庭和环境因素明显较弱的祖源效应 [72]，以及较低的全群落伙伴忠实度 [1, 40]，仍在对选择单位主张构成挑战。

## 47.8 近年新发现（2015–2026）

### 47.8.1 基于 CRISPR 的防御发现

自 2015 年 CRISPR–Cas 被综述为原核生物可遗传的适应性免疫系统以来 [2]，基因组学和实验研究大幅拓宽了人们对其多样性与可塑性的认识 [144, 149]。分类体系随之大幅扩容。更新后的框架从 2015 年的 5 型和 16 个亚型，扩展至 2020 年的 2 类、6 型和 33 个亚型，其中 2 类就占了 3 型和 17 个亚型 [96]，VI 型则专门靶向 RNA [95]。起源与机制脉络也逐渐明朗：比较分析把适应模块追溯至 casposons [22]，将 2 类效应蛋白追溯至可移动元件核酸酶 [22, 95]；相关综述重点讨论了获取与干扰之间的联系 [24]，以及系统对逃逸型可移动元件的适应 [25]。

不少 CRISPR–Cas 变体已被招募用于防御以外的功能 [96, 144]。细菌 Tn7 样转座子征用了核酸酶缺陷型系统，用来实现可编程的、RNA 引导的 DNA 整合：蓝细菌 V-K 型 Cas12k 在体外及 *Escherichia coli* 中引导转座子插入 [147]，*Vibrio cholerae* 的 Tn6677 则在 *E. coli* 中借助 Cascade–TniQ 复合物完成不产生双链断裂的整合 [148]。就连噬菌体自身也携带这类系统。跨越地球生态系统的宏基因组学发现了 200 kb 以上、最高达 735 kb 的巨大噬菌体，它们编码的 CRISPR–Cas 系统可能沉默宿主翻译或清除竞争噬菌体 [145]；其中一种巨大噬菌体酶 CasΦ (CasF) 既能加工 CRISPR RNA 又能切割核酸，在人类和植物细胞中均具有功能 [146]。在生态层面，CRISPR–Cas 在 *Streptococcus thermophilus* 中驱动了军备竞赛式协同演化并导致噬菌体灭绝 [88]，在 *Pectobacterium atrosepticum* 中却增强了普遍性转导 [81]。加上新发现的细菌防御系统 [32]，CRISPR–Cas 协同演化究竟何时发生仍未得到充分理解 [87]。它在噬菌体军备竞赛中的演化与传播路径，也有待进一步厘清。

### 47.8.2 训练免疫

训练免疫描述的是单核细胞、巨噬细胞和自然杀伤细胞等先天免疫细胞的长期表观遗传与代谢重编程，从而增强它们对二次触发因素的应答能力 [3, 97, 150]。相比经典的 T 细胞和 B 细胞记忆，其持续时间更短，抗原特异性也更低 [3]。人体攻毒试验已观察到这一效应。在一项随机安慰剂对照的人体攻毒试验中，卡介苗（BCG）接种对单核细胞进行了表观遗传重编程，赋予受试者针对减毒黄热病毒的保护，其中病毒血症的减轻与白细胞介素-1β（IL-1β）上调相关 [156]。

循环髓系细胞本身的寿命并不长 [154]。后续研究因此把目光转向骨髓祖细胞，即中枢训练免疫 [150]。在小鼠中，β-葡聚糖经由 IL-1β、GM-CSF 以及葡萄糖和胆固醇代谢扩增了髓系祖细胞 [154]；BCG 则训练造血干细胞，使其生成能够抵御 *Mycobacterium tuberculosis* 的巨噬细胞 [155]。健康人类中同样如此：BCG 通过 HNF1a 和 HNF1b 对骨髓祖细胞进行重编程，在三个月后将活化特征传递至外周 CD14⁺ 单核细胞 [151]。分子机制上，糖酵解、谷氨酰胺分解以及富马酸对 KDM5 组蛋白去甲基化酶的抑制共同驱动单核细胞的 β-葡聚糖训练 [160]，甲羟戊酸通过 IGF1-R 和 mTOR 介导髓系训练 [157]，UMLILO 等长非编码 RNA 则引导趋化因子启动子处的 H3K4me3 致敏 [152]。这类表观遗传记忆状态并不局限于髓系细胞，自然杀伤细胞 [158]、经由 AIM2 的小鼠皮肤上皮干细胞 [159]、植物 [100] 和无脊椎动物 [23] 中也均有报道。不过，过度训练可能促成慢性炎症或同种异体移植物排斥反应 [150, 153]。为此，已有研究提出共识标准，用来把训练免疫与耐受、致敏和分化区分开来 [98]。先天免疫记忆究竟算不算独立且可遗传的细胞状态，又能持续多久，目前仍是未解之题。

![图 47.4](../figures/ch47/fig47_4_trained_immunity.png)

**图 47.4. 训练免疫：外周与中枢重编程及其胞内机制。** 子图（a）展示由卡介苗（BCG）或 β-葡聚糖等初次触发因素诱导的训练免疫，涵盖循环先天免疫细胞（单核细胞、巨噬细胞和自然杀伤细胞，如人类 BCG 接种对减毒黄热病毒的保护作用并与 IL-1β 上调相关）以及骨髓祖细胞（中枢训练免疫：小鼠中 β-葡聚糖驱动的髓系祖细胞扩增及 BCG 训练造血干细胞抵御 *Mycobacterium tuberculosis*，以及健康人类中经 HNF1a/HNF1b 重编程并在三个月后将活化特征传递至外周 CD14⁺ 单核细胞），并将其与持续时间更长、抗原特异性更高的经典 T 细胞和 B 细胞记忆进行对比，同时指出过度训练可能促成慢性炎症或同种异体移植物排斥反应。子图（b）总结单核细胞和髓系细胞中的代谢与表观遗传重编程通路——糖酵解、谷氨酰胺分解及富马酸对 KDM5 组蛋白去甲基化酶的抑制、甲羟戊酸经由 IGF1-R 和 mTOR 介导的髓系训练，以及长非编码 RNA（如 UMLILO）引导趋化因子启动子处的 H3K4me3 致敏——并注明将训练免疫与耐受、致敏和分化区分开来的共识标准。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/fig47_4_trained_immunity.py`](../scripts/fig47_4_trained_immunity.py) 生成。
数据来源： [3, 97, 98, 150, 151, 152, 153, 154, 155, 156, 157, 160]。

### 47.8.3 微生物组的稳定性

密集的微生物群落如何在扰动下持续存在，是生态学中的关键难题（第 55 章）。2012 年的框架用抵抗力和恢复力定义了稳定性 [172]。2013 年对 37 名人类的追踪表明，平均有 60% 的肠道菌株在长达 5 年的时间内保持稳定 [170]。2015 年，群落生态学模型挑战了稳定性源于合作的观点，趋同于竞争性相互作用占主导时实现高多样性稳定共存的结论 [94]。演化理论随后提出，宿主将竞争性共生体“拴在牵绳上” [39]。

后续研究进一步细化了这一判断。在一个合成人类肠道群落中，成对的正向和负向相互作用驱动了多物种动态并稳定了共存 [162]。在多达 8 种土壤细菌组成的微宇宙中，成对结果预测三物种存活的准确率达到约 90% [165]；而在单一碳源上传代的自然土壤和植物群落，会借由交叉喂养可重复地趋同于粗粒度的分类学结构 [163]。*Bacteroidales* 中的实验记录了罕见的、自然演化出的合作：*Bacteroides ovatus* 消化菊粉以交叉喂养 *Bacteroides vulgatus* [166]。对人类微生物组计划和学生微生物组计划数据的计算分析显示，肠道和口腔群落存在普遍的、独立于宿主的动态；这种动态在复发性 *Clostridium difficile* 感染中被破坏，并在粪便微生物群移植后恢复 [167]。动态建模还提示，强相互作用物种能够产生群落类型 [168]。相关综述分别讨论了交叉喂养与冲突研究方法之间的分歧 [161]、肠道微生物群的恢复力 [164] 以及功能冗余 [169]。竞争与合作如何共同决定微生物群落稳定性，人类肠道又为何保持稳定，至今还没有公认的解释。

## 47.9 常见错误

把宿主特异性微生物组或系统共生直接视为共生功能体选择的证据，是这一领域的常见误读。这种推论并不成立。宿主特有的组成或近缘宿主间的相似性，都不意味着以宿主利益为导向的协同演化，因此不应把共生功能体基因组选择设为零假设 [1]。

将微生物合作等同于群落稳定性，同样站不住脚。生态模型给出了不同答案。群落生态学模型显示，当竞争性相互作用压过合作性相互作用、占据主导时，高多样性更有可能稳定共存 [94]。

不少人还会默认 CRISPR–Cas 总是阻断水平基因转移。实际证据远没有这么单一。尽管 CRISPR 干扰在 *Staphylococcus epidermidis* 中阻断了质粒接合 [19]，比较分析却未检出阵列长度与近期水平基因转移之间存在显著依赖关系 [84]；在 *Pectobacterium atrosepticum* 中，噬菌体抗性甚至可以增强普遍性转导 [81]。

看到防御基因聚在防御岛中，便假定它们彼此功能协作，也过于草率。空间相邻未必意味着功能配合。防御基因与可移动基因的非随机聚集，可能只是由水平迁移能力和成瘾性毒素-抗毒素驱动的、发生在基因组汇中的非适应性积累 [16]。

最后，切忌把训练免疫与经典适应性记忆混为一谈。两者在机制和特异性上都有区别。先天细胞中的训练免疫依赖表观遗传变化，与 T 细胞和 B 细胞记忆相比，持续时间更短，抗原特异性也更低 [3]。

## 47.10 未解决的问题

### 47.10.1 抗噬菌体系统如何在基因组间传播？

原核抗病毒武器库的分布极不均衡。DefenseFinder 对 21,000 个原核基因组的分析显示，抗病毒系统库在不同门、物种和菌株间差异悬殊 [33]；比较基因组学也记录到防御基因的广泛获得与丢失 [7]，而且发生在短演化时间尺度上 [5]。高通量筛选将已知细菌防御系统从屈指可数的几种扩充到一百多种 [30]，其中许多聚集在防御岛中 [8, 16]。前噬菌体、接合元件、*Escherichia coli* 的 P2 样噬菌体和 P4 样卫星等可移动元件编码抗病毒热点，并参与基因组内冲突和病毒间冲突 [31, 34]。不同系统的迁移方式也不一致：限制-修饰系统作为完整系统与作为孤立基因时的迁移模式不同 [36]，溶原菌与不同 CRISPR–Cas 类型的关联并不均匀 [82]。泛免疫系统模型提出菌株经由水平基因转移获取泛基因组中的防御系统 [5]，逃逸噬菌体筛选则表明多样的系统趋同于感知核心病毒功能 [57]。然而，抗噬菌体系统究竟如何在基因组间传播，这种转移又在多大频率上反映宿主防御、多大频率上只是自私可移动元件的维持，至今悬而未决。在自然群落中对防御岛更替开展纵向群体基因组追踪，或许能帮助看清背后的转移途径与选择压力。

### 47.10.2 共生功能体是否为选择单位？

宿主及其微生物究竟作为选择单位（共生功能体基因组），还是仅作为生态群落发挥作用，分歧仍未弥合。支持者主张将共生功能体作为额外的一个选择层级 [4, 6]，援引的依据包括普遍存在的共生关系、代际传播，以及在环境变化期间可能缓冲宿主的快速微生物变化 [6]。实证层面也有支持线索。研究记录了跨越 24 种动物和 7 种野生人科动物的系统共生，其中种间微生物群移植降低了存活率和表现 [42]；同时记录了肠道细菌与人科动物 [75] 及哺乳动物 [74] 的协同成种，以及野生来源近交系小鼠中大多数肠道属在 10 代内的垂直传播 [77]。反方则多见于不含实测数据的立场论文，批评者认为共生功能体基因组选择依赖整个微生物组范围的伙伴忠实度，而水平获取和适合度冲突削弱了这一忠实度 [1, 41]，宿主只是把竞争性共生体“拴在牵绳上” [39]；另有学者呼吁使用一致的术语来检验这些观点 [40]。在自然群体中测定全群落的传播忠实度与适合度一致性，可能有助于厘清共生功能体层面选择何时真正起作用。

### 47.10.3 宿主遗传如何塑造微生物组？

无论在动物还是植物中，把宿主遗传与环境及饮食区分开来都绝非易事。2009 年对 154 名双胞胎及其母亲的研究表明，同卵与异卵双胞胎具有相当的共变异，同时共享功能基因核心 [175]；英国双胞胎队列（416 对和 1126 对）则识别出包括 *Christensenellaceae* 在内的可遗传类群，以及 *LCT*–*Bifidobacterium* 关联 [76, 138]。宏基因组、家系和身体部位研究报道了菌群与免疫及代谢位点的关联 [139, 140, 141]；涵盖 18,340 名个体的 MiBioGen 分析检出 31 个全基因组显著位点，不过仅有 *LCT* 达到全研究显著性 [73]。反观共享环境的 1046 名个体，肠道组成与遗传祖源并无显著关联，家庭、饮食、药物和人体测量因素反而解释了超过 20% 的变异 [72]。跨越更长演化时间，不同因子的作用出现分化。在哺乳动物中，系统发育与近期分化的肠道谱系相关，饮食则与古老谱系相关 [74, 78]（另见 [75]）；玉米和水稻也表现出超越土壤和田间效应的基因型相关根际变异 [99, 102, 103]。把纵向菌株水平数据与环境数据整合进多祖源及田间研究，或许能进一步阐明宿主遗传与环境的交互作用。

## 补充图（开放来源）

下面的图取自开放获取论文、Wikimedia Commons 和公有领域来源。每条图注均已写明出处和许可。

![图 47.6](../figures/external/GAP_ch47_crispr_defence_adaptation_expression_interference.png)

**图 47.6.** CRISPR 防御的三个阶段：适应（储存外源序列）、表达（生成 crRNA）和干扰（Cas 蛋白切割入侵核酸）。 作者：Domdomegg。来源：Wikimedia Commons，https://commons.wikimedia.org/wiki/File:CRISPR_defence_system_diagram.svg（由 SVG 渲染）。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Moran NA, Sloan DB (2015) The Hologenome Concept: Helpful or Hollow? *PLOS Biology* 13:e1002311. https://doi.org/10.1371/journal.pbio.1002311
[2] Marraffini LA (2015) CRISPR-Cas immunity in prokaryotes. *Nature* 526:55-61. https://doi.org/10.1038/nature15386
[3] Netea MG, Joosten LAB, Latz E, et al. (2016) Trained immunity: A program of innate immune memory in health and disease. *Science* 352:aaf1098. https://doi.org/10.1126/science.aaf1098
[4] Bordenstein SR, Theis KR (2015) Host Biology in Light of the Microbiome: Ten Principles of Holobionts and Hologenomes. *PLOS Biology* 13:e1002226. https://doi.org/10.1371/journal.pbio.1002226
[5] Bernheim A, Sorek R (2020) The pan-immune system of bacteria: antiviral defence as a community resource. *Nature Reviews Microbiology* 18:113-119. https://doi.org/10.1038/s41579-019-0278-2
[6] Rosenberg E, Zilber-Rosenberg I (2018) The hologenome concept of evolution after 10 years. *Microbiome* 6:78. https://doi.org/10.1186/s40168-018-0457-9
[7] Koonin EV, Makarova KS, Wolf YI (2017) Evolutionary Genomics of Defense Systems in Archaea and Bacteria. *Annual Review of Microbiology* 71:233-261. https://doi.org/10.1146/annurev-micro-090816-093830
[8] Doron S, Melamed S, Ofir G, et al. (2018) Systematic discovery of antiphage defense systems in the microbial pangenome. *Science* 359:eaar4120. https://doi.org/10.1126/science.aar4120
[9] Makarova KS, Grishin NV, Shabalina SA, et al. (2006) A putative RNA-interference-based immune system in prokaryotes: computational analysis of the predicted enzymatic machinery, functional analogies with eukaryotic RNAi, and hypothetical mechanisms of action. *Biology Direct* 1:7. https://doi.org/10.1186/1745-6150-1-7
[10] Mojica FJM, Díez-Villaseñor C, García-Martínez J, et al. (2005) Intervening Sequences of Regularly Spaced Prokaryotic Repeats Derive from Foreign Genetic Elements. *Journal of Molecular Evolution* 60:174-182. https://doi.org/10.1007/s00239-004-0046-3
[11] Pourcel C, Salvignol G, Vergnaud G (2005) CRISPR elements in Yersinia pestis acquire new repeats by preferential uptake of bacteriophage DNA, and provide additional tools for evolutionary studies. *Microbiology* 151:653-663. https://doi.org/10.1099/mic.0.27437-0
[12] Bolotin A, Quinquis B, Sorokin A, et al. (2005) Clustered regularly interspaced short palindrome repeats (CRISPRs) have spacers of extrachromosomal origin. *Microbiology* 151:2551-2561. https://doi.org/10.1099/mic.0.28048-0
[13] Kobayashi I (2001) Behavior of restriction-modification systems as selfish mobile elements and their impact on genome evolution. *Nucleic Acids Research* 29:3742-3756. https://doi.org/10.1093/nar/29.18.3742
[14] Thingstad TF (2000) Elements of a theory for the mechanisms controlling abundance, diversity, and biogeochemical role of lytic bacterial viruses in aquatic systems. *Limnology and Oceanography* 45:1320-1328. https://doi.org/10.4319/lo.2000.45.6.1320
[15] Hendrix RW, Smith MCM, Burns RN, et al. (1999) Evolutionary relationships among diverse bacteriophages and prophages: All the world’s a phage. *Proceedings of the National Academy of Sciences* 96:2192-2197. https://doi.org/10.1073/pnas.96.5.2192
[16] Makarova KS, Wolf YI, Snir S, et al. (2011) Defense Islands in Bacterial and Archaeal Genomes and Prediction of Novel Defense Systems. *Journal of Bacteriology* 193:6039-6056. https://doi.org/10.1128/jb.05535-11
[17] Horvath P, Barrangou R (2010) CRISPR/Cas, the Immune System of Bacteria and Archaea. *Science* 327:167-170. https://doi.org/10.1126/science.1179555
[18] Labrie SJ, Samson JE, Moineau S (2010) Bacteriophage resistance mechanisms. *Nature Reviews Microbiology* 8:317-327. https://doi.org/10.1038/nrmicro2315
[19] Marraffini LA, Sontheimer EJ (2008) CRISPR Interference Limits Horizontal Gene Transfer in Staphylococci by Targeting DNA. *Science* 322:1843-1845. https://doi.org/10.1126/science.1165771
[20] Zilber-Rosenberg I, Rosenberg E (2008) Role of microorganisms in the evolution of animals and plants: the hologenome theory of evolution. *FEMS Microbiology Reviews* 32:723-735. https://doi.org/10.1111/j.1574-6976.2008.00123.x
[21] Barrangou R, Fremaux C, Deveau H, et al. (2007) CRISPR Provides Acquired Resistance Against Viruses in Prokaryotes. *Science* 315:1709-1712. https://doi.org/10.1126/science.1138140
[22] Koonin EV, Makarova KS (2019) Origins and evolution of CRISPR-Cas systems. *Philosophical Transactions of the Royal Society B: Biological Sciences* 374:20180087. https://doi.org/10.1098/rstb.2018.0087
[23] Milutinović B, Kurtz J (2016) Immune memory in invertebrates. *Seminars in Immunology* 28:328-342. https://doi.org/10.1016/j.smim.2016.05.004
[24] McGinn J, Marraffini LA (2019) Molecular mechanisms of CRISPR–Cas spacer acquisition. *Nature Reviews Microbiology* 17:7-12. https://doi.org/10.1038/s41579-018-0071-7
[25] Jackson SA, McKenzie RE, Fagerlund RD, et al. (2017) CRISPR-Cas: Adapting to change. *Science* 356:eaal5056. https://doi.org/10.1126/science.aal5056
[26] Mohanraju P, Makarova KS, Zetsche B, et al. (2016) Diverse evolutionary roots and mechanistic variations of the CRISPR-Cas systems. *Science* 353:aad5147. https://doi.org/10.1126/science.aad5147
[27] Westra ER, Buckling A, Fineran PC (2014) CRISPR–Cas systems: beyond adaptive immunity. *Nature Reviews Microbiology* 12:317-326. https://doi.org/10.1038/nrmicro3241
[28] Sorek R, Lawrence CM, Wiedenheft B (2013) CRISPR-Mediated Adaptive Immune Systems in Bacteria and Archaea. *Annual Review of Biochemistry* 82:237-266. https://doi.org/10.1146/annurev-biochem-072911-172315
[29] Levin BR, Moineau S, Bushman M, et al. (2013) The Population and Evolutionary Dynamics of Phage and Bacteria with CRISPR–Mediated Immunity. *PLoS Genetics* 9:e1003312. https://doi.org/10.1371/journal.pgen.1003312
[30] Georjon H, Bernheim A (2023) The highly diverse antiphage defence systems of bacteria. *Nature Reviews Microbiology* 21:686-700. https://doi.org/10.1038/s41579-023-00934-x
[31] Rocha EPC, Bikard D (2022) Microbial defenses against mobile genetic elements and viruses: Who defends whom from what? *PLOS Biology* 20:e3001514. https://doi.org/10.1371/journal.pbio.3001514
[32] Millman A, Melamed S, Leavitt A, et al. (2022) An expanded arsenal of immune systems that protect bacteria from phages. *Cell Host & Microbe* 30:1556-1569.e5. https://doi.org/10.1016/j.chom.2022.09.017
[33] Tesson F, Hervé A, Mordret E, et al. (2022) Systematic and quantitative view of the antiviral arsenal of prokaryotes. *Nature Communications* 13:2561. https://doi.org/10.1038/s41467-022-30269-9
[34] Rousset F, Depardieu F, Miele S, et al. (2022) Phages and their satellites encode hotspots of antiviral systems. *Cell Host & Microbe* 30:740-753.e5. https://doi.org/10.1016/j.chom.2022.02.018
[36] Oliveira PH, Touchon M, Rocha EPC (2014) The interplay of restriction-modification systems with mobile genetic elements and their prokaryotic hosts. *Nucleic Acids Research* 42:10618-10631. https://doi.org/10.1093/nar/gku734
[37] Lopatina A, Tal N, Sorek R (2020) Abortive Infection: Bacterial Suicide as an Antiviral Immune Strategy. *Annual Review of Virology* 7:371-384. https://doi.org/10.1146/annurev-virology-011620-040628
[38] Gao L, Altae-Tran H, Böhning F, et al. (2020) Diverse enzymatic activities mediate antiviral immunity in prokaryotes. *Science* 369:1077-1084. https://doi.org/10.1126/science.aba0372
[39] Foster KR, Schluter J, Coyte KZ, et al. (2017) The evolution of the host microbiome as an ecosystem on a leash. *Nature* 548:43-51. https://doi.org/10.1038/nature23292
[40] Theis KR, Dheilly NM, Klassen JL, et al. (2016) Getting the Hologenome Concept Right: an Eco-Evolutionary Framework for Hosts and Their Microbiomes. *mSystems* 1:e00028-16. https://doi.org/10.1128/msystems.00028-16
[41] Douglas AE, Werren JH (2016) Holes in the Hologenome: Why Host-Microbe Symbioses Are Not Holobionts. *mBio* 7:e02099-15. https://doi.org/10.1128/mbio.02099-15
[42] Brooks AW, Kohl KD, Brucker RM, et al. (2016) Phylosymbiosis: Relationships and Functional Effects of Microbial Communities across Host Evolutionary History. *PLOS Biology* 14:e2000225. https://doi.org/10.1371/journal.pbio.2000225
[43] Hassani MA, Durán P, Hacquard S (2018) Microbial interactions within the plant holobiont. *Microbiome* 6:58. https://doi.org/10.1186/s40168-018-0445-0
[44] Vandenkoornhuyse P, Quaiser A, Duhamel M, et al. (2015) The importance of the microbiome of the plant holobiont. *New Phytologist* 206:1196-1206. https://doi.org/10.1111/nph.13312
[45] van Houte S, Ekroth AKE, Broniewski JM, et al. (2016) The diversity-generating benefits of a prokaryotic adaptive immune system. *Nature* 532:385-388. https://doi.org/10.1038/nature17436
[46] Westra ER, van Houte S, Oyesiku-Blakemore S, et al. (2015) Parasite Exposure Drives Selective Evolution of Constitutive versus Inducible Defense. *Current Biology* 25:1043-1049. https://doi.org/10.1016/j.cub.2015.01.065
[47] Silas S, Mohr G, Sidote DJ, et al. (2016) Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein. *Science* 351:aad4234. https://doi.org/10.1126/science.aad4234
[48] Wright AV, Doudna JA (2016) Protecting genome integrity during CRISPR immune adaptation. *Nature Structural & Molecular Biology* 23:876-883. https://doi.org/10.1038/nsmb.3289
[49] Heler R, Samai P, Modell JW, et al. (2015) Cas9 specifies functional viral targets during CRISPR–Cas adaptation. *Nature* 519:199-202. https://doi.org/10.1038/nature14245
[50] Nuñez JK, Lee ASY, Engelman A, et al. (2015) Integrase-mediated spacer acquisition during CRISPR–Cas adaptive immunity. *Nature* 519:193-198. https://doi.org/10.1038/nature14237
[51] Paez-Espino D, Sharon I, Morovic W, et al. (2015) CRISPR Immunity Drives Rapid Phage Genome Evolution in Streptococcus thermophilus. *mBio* 6:e00262-15. https://doi.org/10.1128/mbio.00262-15
[52] Paez-Espino D, Morovic W, Sun CL, et al. (2013) Strong bias in the bacterial CRISPR elements that confer immunity to phage. *Nature Communications* 4:1430. https://doi.org/10.1038/ncomms2440
[54] Datsenko KA, Pougach K, Tikhonov A, et al. (2012) Molecular memory of prior infections activates the CRISPR/Cas adaptive bacterial immunity system. *Nature Communications* 3:945. https://doi.org/10.1038/ncomms1937
[55] Deveau H, Barrangou R, Garneau JE, et al. (2008) Phage Response to CRISPR-Encoded Resistance in Streptococcus thermophilus. *Journal of Bacteriology* 190:1390-1400. https://doi.org/10.1128/jb.01412-07
[56] Kibby EM, Conte AN, Burroughs AM, et al. (2023) Bacterial NLR-related proteins protect against phage. *Cell* 186:2410-2424.e18. https://doi.org/10.1016/j.cell.2023.04.015
[57] Stokar-Avihail A, Fedorenko T, Hör J, et al. (2023) Discovery of phage determinants that confer sensitivity to bacterial immune systems. *Cell* 186:1863-1876.e16. https://doi.org/10.1016/j.cell.2023.02.029
[58] Gao LA, Wilkinson ME, Strecker J, et al. (2022) Prokaryotic innate immunity through pattern recognition of conserved viral proteins. *Science* 377:eabm4096. https://doi.org/10.1126/science.abm4096
[59] Johnson AG, Wein T, Mayer ML, et al. (2022) Bacterial gasdermins reveal an ancient mechanism of cell death. *Science* 375:221-225. https://doi.org/10.1126/science.abj8432
[60] Tal N, Morehouse BR, Millman A, et al. (2021) Cyclic CMP and cyclic UMP mediate bacterial immunity against phages. *Cell* 184:5728-5739.e16. https://doi.org/10.1016/j.cell.2021.09.031
[61] Payne LJ, Todeschini TC, Wu Y, et al. (2021) Identification and classification of antiviral defence systems in bacteria and archaea with PADLOC reveals new system types. *Nucleic Acids Research* 49:10868-10878. https://doi.org/10.1093/nar/gkab883
[63] Morehouse BR, Govande AA, Millman A, et al. (2020) STING cyclic dinucleotide sensing originated in bacteria. *Nature* 586:429-433. https://doi.org/10.1038/s41586-020-2719-5
[64] Cohen D, Melamed S, Millman A, et al. (2019) Cyclic GMP–AMP signalling protects bacteria against viral infection. *Nature* 574:691-695. https://doi.org/10.1038/s41586-019-1605-5
[65] Wan L, Essuman K, Anderson RG, et al. (2019) TIR domains of plant immune receptors are NAD + -cleaving enzymes that promote cell death. *Science* 365:799-803. https://doi.org/10.1126/science.aax1771
[68] Wein T, Sorek R (2022) Bacterial origins of human cell-autonomous innate immune mechanisms. *Nature Reviews Immunology* 22:629-638. https://doi.org/10.1038/s41577-022-00705-4
[69] Ofir G, Herbst E, Baroz M, et al. (2021) Antiviral activity of bacterial TIR domains via immune signalling molecules. *Nature* 600:116-120. https://doi.org/10.1038/s41586-021-04098-7
[70] Lowey B, Whiteley AT, Keszei AFA, et al. (2020) CBASS Immunity Uses CARF-Related Effectors to Sense 3′–5′- and 2′–5′-Linked Cyclic Oligonucleotide Signals and Protect Bacteria from Phage Infection. *Cell* 182:38-49.e17. https://doi.org/10.1016/j.cell.2020.05.019
[71] Horsefield S, Burdett H, Zhang X, et al. (2019) NAD + cleavage activity by animal and plant TIR domains in cell death pathways. *Science* 365:793-799. https://doi.org/10.1126/science.aax1911
[72] Rothschild D, Weissbrod O, Barkan E, et al. (2018) Environment dominates over host genetics in shaping human gut microbiota. *Nature* 555:210-215. https://doi.org/10.1038/nature25973
[73] Kurilshikov A, Medina-Gomez C, Bacigalupe R, et al. (2021) Large-scale association analyses identify host factors influencing human gut microbiome composition. *Nature Genetics* 53:156-165. https://doi.org/10.1038/s41588-020-00763-1
[74] Groussin M, Mazel F, Sanders JG, et al. (2017) Unraveling the processes shaping mammalian gut microbiomes over evolutionary time. *Nature Communications* 8:14319. https://doi.org/10.1038/ncomms14319
[75] Moeller AH, Caro-Quintero A, Mjungu D, et al. (2016) Cospeciation of gut microbiota with hominids. *Science* 353:380-382. https://doi.org/10.1126/science.aaf3951
[76] Goodrich JK, Waters JL, Poole AC, et al. (2014) Human Genetics Shape the Gut Microbiome. *Cell* 159:789-799. https://doi.org/10.1016/j.cell.2014.09.053
[77] Moeller AH, Suzuki TA, Phifer-Rixey M, et al. (2018) Transmission modes of the mammalian gut microbiota. *Science* 362:453-457. https://doi.org/10.1126/science.aat7164
[78] Ley RE, Hamady M, Lozupone C, et al. (2008) Evolution of Mammals and Their Gut Microbes. *Science* 320:1647-1651. https://doi.org/10.1126/science.1155725
[79] Pyenson NC, Marraffini LA (2020) Co-evolution within structured bacterial communities results in multiple expansion of CRISPR loci and enhanced immunity. *eLife* 9:e53078. https://doi.org/10.7554/elife.53078
[81] Watson BNJ, Staals RHJ, Fineran PC (2018) CRISPR-Cas-Mediated Phage Resistance Enhances Horizontal Gene Transfer by Transduction. *mBio* 9:e02406-17. https://doi.org/10.1128/mbio.02406-17
[82] Touchon M, Bernheim A, Rocha EPC (2016) Genetic and life-history traits associated with the distribution of prophages in bacteria. *The ISME Journal* 10:2744-2754. https://doi.org/10.1038/ismej.2016.47
[83] Vale PF, Lafforgue G, Gatchitch F, et al. (2015) Costs of CRISPR-Cas-mediated resistance in Streptococcus thermophilus. *Proceedings of the Royal Society B: Biological Sciences* 282:20151270. https://doi.org/10.1098/rspb.2015.1270
[84] Gophna U, Kristensen DM, Wolf YI, et al. (2015) No evidence of inhibition of horizontal gene transfer by CRISPR–Cas on evolutionary timescales. *The ISME Journal* 9:2021-2027. https://doi.org/10.1038/ismej.2015.20
[85] Shmakov SA, Sitnik V, Makarova KS, et al. (2017) The CRISPR Spacer Space Is Dominated by Sequences from Species-Specific Mobilomes. *mBio* 8:e01397-17. https://doi.org/10.1128/mbio.01397-17
[86] Chevallereau A, Pons BJ, van Houte S, et al. (2022) Interactions between bacterial and phage communities in natural environments. *Nature Reviews Microbiology* 20:49-62. https://doi.org/10.1038/s41579-021-00602-y
[87] Watson BNJ, Steens JA, Staals RHJ, et al. (2021) Coevolution between bacterial CRISPR-Cas systems and their bacteriophages. *Cell Host & Microbe* 29:715-725. https://doi.org/10.1016/j.chom.2021.03.018
[88] Common J, Morley D, Westra ER, et al. (2019) CRISPR-Cas immunity leads to a coevolutionary arms race between Streptococcus thermophilus and lytic phage. *Philosophical Transactions of the Royal Society B: Biological Sciences* 374:20180098. https://doi.org/10.1098/rstb.2018.0098
[89] Borges AL, Davidson AR, Bondy-Denomy J (2017) The Discovery, Mechanisms, and Evolutionary Impact of Anti-CRISPRs. *Annual Review of Virology* 4:37-59. https://doi.org/10.1146/annurev-virology-101416-041616
[90] Pawluk A, Amrani N, Zhang Y, et al. (2016) Naturally Occurring Off-Switches for CRISPR-Cas9. *Cell* 167:1829-1838.e9. https://doi.org/10.1016/j.cell.2016.11.017
[91] Paez-Espino D, Eloe-Fadrosh EA, Pavlopoulos GA, et al. (2016) Uncovering Earth’s virome. *Nature* 536:425-430. https://doi.org/10.1038/nature19094
[92] Koskella B, Brockhurst MA (2014) Bacteria–phage coevolution as a driver of ecological and evolutionary processes in microbial communities. *FEMS Microbiology Reviews* 38:916-931. https://doi.org/10.1111/1574-6976.12072
[93] Iranzo J, Lobkovsky AE, Wolf YI, et al. (2013) Evolutionary Dynamics of the Prokaryotic Adaptive Immunity System CRISPR-Cas in an Explicit Ecological Context. *Journal of Bacteriology* 195:3834-3844. https://doi.org/10.1128/jb.00412-13
[94] Coyte KZ, Schluter J, Foster KR (2015) The ecology of the microbiome: Networks, competition, and stability. *Science* 350:663-666. https://doi.org/10.1126/science.aad2602
[95] Koonin EV, Makarova KS, Zhang F (2017) Diversity, classification and evolution of CRISPR-Cas systems. *Current Opinion in Microbiology* 37:67-78. https://doi.org/10.1016/j.mib.2017.05.008
[96] Makarova KS, Wolf YI, Iranzo J, et al. (2020) Evolutionary classification of CRISPR–Cas systems: a burst of class 2 and derived variants. *Nature Reviews Microbiology* 18:67-83. https://doi.org/10.1038/s41579-019-0299-x
[97] Netea MG, Domínguez-Andrés J, Barreiro LB, et al. (2020) Defining trained immunity and its role in health and disease. *Nature Reviews Immunology* 20:375-388. https://doi.org/10.1038/s41577-020-0285-6
[98] Divangahi M, Aaby P, Khader SA, et al. (2021) Trained immunity, tolerance, priming and differentiation: distinct immunological processes. *Nature Immunology* 22:2-6. https://doi.org/10.1038/s41590-020-00845-6
[99] Walters WA, Jin Z, Youngblut N, et al. (2018) Large-scale replicated field study of maize rhizosphere identifies heritable microbes. *Proceedings of the National Academy of Sciences* 115:7368-7373. https://doi.org/10.1073/pnas.1800918115
[100] Reimer-Michalski EM, Conrath U (2016) Innate immune memory in plants. *Seminars in Immunology* 28:319-327. https://doi.org/10.1016/j.smim.2016.05.006
[101] Conrath U, Beckers GJM, Langenbach CJG, et al. (2015) Priming for Enhanced Defense. *Annual Review of Phytopathology* 53:97-119. https://doi.org/10.1146/annurev-phyto-080614-120132
[102] Edwards J, Johnson C, Santos-Medellín C, et al. (2015) Structure, variation, and assembly of the root-associated microbiomes of rice. *Proceedings of the National Academy of Sciences* 112:E911-E920. https://doi.org/10.1073/pnas.1414592112
[103] Peiffer JA, Spor A, Koren O, et al. (2013) Diversity and heritability of the maize rhizosphere microbiome under field conditions. *Proceedings of the National Academy of Sciences* 110:6548-6553. https://doi.org/10.1073/pnas.1302837110
[104] Slaughter A, Daniel X, Flors V, et al. (2012) Descendants of Primed Arabidopsis Plants Exhibit Resistance to Biotic Stress. *Plant Physiology* 158:835-843. https://doi.org/10.1104/pp.111.191593
[105] Rasmann S, De Vos M, Casteel CL, et al. (2012) Herbivory in the Previous Generation Primes Plants for Enhanced Insect Resistance. *Plant Physiology* 158:854-863. https://doi.org/10.1104/pp.111.187831
[106] Bulgarelli D, Rott M, Schlaeppi K, et al. (2012) Revealing structure and assembly cues for Arabidopsis root-inhabiting bacterial microbiota. *Nature* 488:91-95. https://doi.org/10.1038/nature11336
[107] Lundberg DS, Lebeis SL, Paredes SH, et al. (2012) Defining the core Arabidopsis thaliana root microbiome. *Nature* 488:86-90. https://doi.org/10.1038/nature11237
[108] Trivedi P, Leach JE, Tringe SG, et al. (2020) Plant–microbiome interactions: from community assembly to plant health. *Nature Reviews Microbiology* 18:607-621. https://doi.org/10.1038/s41579-020-0412-1
[109] Gobbi A, Acedo A, Imam N, et al. (2022) A global microbiome survey of vineyard soils highlights the microbial dimension of viticultural terroirs. *Communications Biology* 5:241. https://doi.org/10.1038/s42003-022-03202-5
[110] Liu D, Zhang P, Chen D, et al. (2019) From the Vineyard to the Winery: How Microbial Ecology Drives Regional Distinctiveness of Wine. *Frontiers in Microbiology* 10:2679. https://doi.org/10.3389/fmicb.2019.02679
[111] Marasco R, Rolli E, Fusi M, et al. (2018) Grapevine rootstocks shape underground bacterial microbiome and networking but not potential functionality. *Microbiome* 6:3. https://doi.org/10.1186/s40168-017-0391-2
[112] Mezzasalma V, Sandionigi A, Guzzetti L, et al. (2018) Geographical and Cultivar Features Differentiate Grape Microbiota in Northern Italy and Spain Vineyards. *Frontiers in Microbiology* 9:946. https://doi.org/10.3389/fmicb.2018.00946
[113] Bokulich NA, Collins TS, Masarweh C, et al. (2016) Associations among Wine Grape Microbiome, Metabolome, and Fermentation Behavior Suggest Microbial Contribution to Regional Wine Characteristics. *mBio* 7:e00631-16. https://doi.org/10.1128/mbio.00631-16
[114] Burns KN, Bokulich NA, Cantu D, et al. (2016) Vineyard soil bacterial diversity and composition revealed by 16S rRNA genes: Differentiation by vineyard management. *Soil Biology and Biochemistry* 103:337-348. https://doi.org/10.1016/j.soilbio.2016.09.007
[115] Zarraonaindia I, Owens SM, Weisenhorn P, et al. (2015) The Soil Microbiome Influences Grapevine-Associated Microbiota. *mBio* 6:e02527-14. https://doi.org/10.1128/mbio.02527-14
[116] Bokulich NA, Thorngate JH, Richardson PM, et al. (2014) Microbial biogeography of wine grapes is conditioned by cultivar, vintage, and climate. *Proceedings of the National Academy of Sciences* 111:E139-E148. https://doi.org/10.1073/pnas.1317377110
[117] Gilbert JA, van der Lelie D, Zarraonaindia I (2014) Microbial terroir for wine grapes. *Proceedings of the National Academy of Sciences* 111:5-6. https://doi.org/10.1073/pnas.1320471110
[118] Pinto C, Pinho D, Sousa S, et al. (2014) Unravelling the Diversity of Grapevine Microbiome. *PLoS ONE* 9:e85622. https://doi.org/10.1371/journal.pone.0085622
[119] Perazzolli M, Antonielli L, Storari M, et al. (2014) Resilience of the Natural Phyllosphere Microbiota of the Grapevine to Chemical and Biological Pesticides. *Applied and Environmental Microbiology* 80:3585-3596. https://doi.org/10.1128/aem.00415-14
[120] Compant S, Mitter B, Colli-Mull JG, et al. (2011) Endophytes of Grapevine Flowers, Berries, and Seeds: Identification of Cultivable Bacteria, Comparison with Other Plant Parts, and Visualization of Niches of Colonization. *Microbial Ecology* 62:188-197. https://doi.org/10.1007/s00248-011-9883-y
[121] Parks DH, Chuvochina M, Rinke C, et al. (2022) GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy. *Nucleic Acids Research* 50:D785-D794. https://doi.org/10.1093/nar/gkab776
[122] Camargo AP, Nayfach S, Chen IMA, et al. (2023) IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata. *Nucleic Acids Research* 51:D733-D743. https://doi.org/10.1093/nar/gkac1037
[123] Almeida A, Nayfach S, Boland M, et al. (2021) A unified catalog of 204,938 reference genomes from the human gut microbiome. *Nature Biotechnology* 39:105-114. https://doi.org/10.1038/s41587-020-0603-3
[124] Thompson LR, Sanders JG, McDonald D, et al. (2017) A communal catalogue reveals Earth’s multiscale microbial diversity. *Nature* 551:457-463. https://doi.org/10.1038/nature24621
[125] The Human Microbiome Project Consortium (2012) Structure, function and diversity of the healthy human microbiome. *Nature* 486:207-214. https://doi.org/10.1038/nature11234
[126] MetaHIT Consortium, Qin J, Li R, et al. (2010) A human gut microbial gene catalogue established by metagenomic sequencing. *Nature* 464:59-65. https://doi.org/10.1038/nature08821
[127] Callahan BJ, McMurdie PJ, Rosen MJ, et al. (2016) DADA2: High-resolution sample inference from Illumina amplicon data. *Nature Methods* 13:581-583. https://doi.org/10.1038/nmeth.3869
[128] McMurdie PJ, Holmes S (2013) phyloseq: An R Package for Reproducible Interactive Analysis and Graphics of Microbiome Census Data. *PLoS ONE* 8:e61217. https://doi.org/10.1371/journal.pone.0061217
[129] Guo J, Bolduc B, Zayed AA, et al. (2021) VirSorter2: a multi-classifier, expert-guided approach to detect diverse DNA and RNA viruses. *Microbiome* 9:37. https://doi.org/10.1186/s40168-020-00990-y
[130] Nayfach S, Camargo AP, Schulz F, et al. (2021) CheckV assesses the quality and completeness of metagenome-assembled viral genomes. *Nature Biotechnology* 39:578-585. https://doi.org/10.1038/s41587-020-00774-7
[131] Wood DE, Lu J, Langmead B (2019) Improved metagenomic analysis with Kraken 2. *Genome Biology* 20:257. https://doi.org/10.1186/s13059-019-1891-0
[132] Couvin D, Bernheim A, Toffano-Nioche C, et al. (2018) CRISPRCasFinder, an update of CRISRFinder, includes a portable version, enhanced performance and integrates search for Cas proteins. *Nucleic Acids Research* 46:W246-W251. https://doi.org/10.1093/nar/gky425
[133] Biswas A, Staals RHJ, Morales SE, et al. (2016) CRISPRDetect: A flexible algorithm to define CRISPR arrays. *BMC Genomics* 17:356. https://doi.org/10.1186/s12864-016-2627-0
[134] Arndt D, Grant JR, Marcu A, et al. (2016) PHASTER: a better, faster version of the PHAST phage search tool. *Nucleic Acids Research* 44:W16-W21. https://doi.org/10.1093/nar/gkw387
[135] Katoh K, Standley DM (2013) MAFFT Multiple Sequence Alignment Software Version 7: Improvements in Performance and Usability. *Molecular Biology and Evolution* 30:772-780. https://doi.org/10.1093/molbev/mst010
[136] Eddy SR (2011) Accelerated Profile HMM Searches. *PLoS Computational Biology* 7:e1002195. https://doi.org/10.1371/journal.pcbi.1002195
[137] Grissa I, Vergnaud G, Pourcel C (2007) CRISPRFinder: a web tool to identify clustered regularly interspaced short palindromic repeats. *Nucleic Acids Research* 35:W52-W57. https://doi.org/10.1093/nar/gkm360
[138] Goodrich JK, Davenport ER, Beaumont M, et al. (2016) Genetic Determinants of the Gut Microbiome in UK Twins. *Cell Host & Microbe* 19:731-743. https://doi.org/10.1016/j.chom.2016.04.017
[139] Bonder MJ, Kurilshikov A, Tigchelaar EF, et al. (2016) The effect of host genetics on the gut microbiome. *Nature Genetics* 48:1407-1412. https://doi.org/10.1038/ng.3663
[140] GEM Project Research Consortium, Turpin W, Espin-Garcia O, et al. (2016) Association of host genome with intestinal microbial composition in a large healthy cohort. *Nature Genetics* 48:1413-1417. https://doi.org/10.1038/ng.3693
[141] Blekhman R, Goodrich JK, Huang K, et al. (2015) Host genetic variation impacts microbiome composition across human body sites. *Genome Biology* 16:191. https://doi.org/10.1186/s13059-015-0759-1
[142] Weinberger AD, Sun CL, Pluciński MM, et al. (2012) Persisting Viral Sequences Shape Microbial CRISPR-based Immunity. *PLoS Computational Biology* 8:e1002475. https://doi.org/10.1371/journal.pcbi.1002475
[143] Mallick H, Rahnavard A, McIver LJ, et al. (2021) Multivariable association discovery in population-scale meta-omics studies. *PLOS Computational Biology* 17:e1009442. https://doi.org/10.1371/journal.pcbi.1009442
[144] Koonin EV, Makarova KS (2022) Evolutionary plasticity and functional versatility of CRISPR systems. *PLOS Biology* 20:e3001481. https://doi.org/10.1371/journal.pbio.3001481
[145] Al-Shayeb B, Sachdeva R, Chen LX, et al. (2020) Clades of huge phages from across Earth’s ecosystems. *Nature* 578:425-431. https://doi.org/10.1038/s41586-020-2007-4
[146] Pausch P, Al-Shayeb B, Bisom-Rapp E, et al. (2020) CRISPR-CasΦ from huge phages is a hypercompact genome editor. *Science* 369:333-337. https://doi.org/10.1126/science.abb1400
[147] Strecker J, Ladha A, Gardner Z, et al. (2019) RNA-guided DNA insertion with CRISPR-associated transposases. *Science* 365:48-53. https://doi.org/10.1126/science.aax9181
[148] Klompe SE, Vo PLH, Halpin-Healy TS, et al. (2019) Transposon-encoded CRISPR–Cas systems direct RNA-guided DNA integration. *Nature* 571:219-225. https://doi.org/10.1038/s41586-019-1323-z
[149] Hille F, Richter H, Wong SP, et al. (2018) The Biology of CRISPR-Cas: Backward and Forward. *Cell* 172:1239-1259. https://doi.org/10.1016/j.cell.2017.11.032
[150] Ochando J, Mulder WJM, Madsen JC, et al. (2023) Trained immunity — basic concepts and contributions to immunopathology. *Nature Reviews Nephrology* 19:23-37. https://doi.org/10.1038/s41581-022-00633-5
[151] Cirovic B, de Bree LCJ, Groh L, et al. (2020) BCG Vaccination in Humans Elicits Trained Immunity via the Hematopoietic Progenitor Compartment. *Cell Host & Microbe* 28:322-334.e5. https://doi.org/10.1016/j.chom.2020.05.014
[152] Fanucchi S, Fok ET, Dalla E, et al. (2019) Immune genes are primed for robust transcription by proximal long noncoding RNAs located in nuclear compartments. *Nature Genetics* 51:138-150. https://doi.org/10.1038/s41588-018-0298-2
[153] Mulder WJM, Ochando J, Joosten LAB, et al. (2019) Therapeutic targeting of trained immunity. *Nature Reviews Drug Discovery* 18:553-566. https://doi.org/10.1038/s41573-019-0025-4
[154] Mitroulis I, Ruppova K, Wang B, et al. (2018) Modulation of Myelopoiesis Progenitors Is an Integral Component of Trained Immunity. *Cell* 172:147-161.e12. https://doi.org/10.1016/j.cell.2017.11.034
[155] Kaufmann E, Sanz J, Dunn JL, et al. (2018) BCG Educates Hematopoietic Stem Cells to Generate Protective Innate Immunity against Tuberculosis. *Cell* 172:176-190.e19. https://doi.org/10.1016/j.cell.2017.12.031
[156] Arts RJW, Moorlag SJCFM, Novakovic B, et al. (2018) BCG Vaccination Protects against Experimental Viral Infection in Humans through the Induction of Cytokines Associated with Trained Immunity. *Cell Host & Microbe* 23:89-100.e5. https://doi.org/10.1016/j.chom.2017.12.010
[157] Bekkering S, Arts RJW, Novakovic B, et al. (2018) Metabolic Induction of Trained Immunity through the Mevalonate Pathway. *Cell* 172:135-146.e9. https://doi.org/10.1016/j.cell.2017.11.025
[158] Lau CM, Adams NM, Geary CD, et al. (2018) Epigenetic control of innate and adaptive immune memory. *Nature Immunology* 19:963-972. https://doi.org/10.1038/s41590-018-0176-1
[159] Naik S, Larsen SB, Gomez NC, et al. (2017) Inflammatory memory sensitizes skin epithelial stem cells to tissue damage. *Nature* 550:475-480. https://doi.org/10.1038/nature24271
[160] Arts RJW, Novakovic B, ter Horst R, et al. (2016) Glutaminolysis and Fumarate Accumulation Integrate Immunometabolic and Epigenetic Programs in Trained Immunity. *Cell Metabolism* 24:807-819. https://doi.org/10.1016/j.cmet.2016.10.008
[161] Coyte KZ, Rakoff-Nahoum S (2019) Understanding Competition and Cooperation within the Mammalian Gut Microbiome. *Current Biology* 29:R538-R544. https://doi.org/10.1016/j.cub.2019.04.017
[162] Venturelli OS, Carr AV, Fisher G, et al. (2018) Deciphering microbial interactions in synthetic human gut microbiome communities. *Molecular Systems Biology* 14:e8157. https://doi.org/10.15252/msb.20178157
[163] Goldford JE, Lu N, Bajić D, et al. (2018) Emergent simplicity in microbial community assembly. *Science* 361:469-474. https://doi.org/10.1126/science.aat1168
[164] Sommer F, Anderson JM, Bharti R, et al. (2017) The resilience of the intestinal microbiota influences health and disease. *Nature Reviews Microbiology* 15:630-638. https://doi.org/10.1038/nrmicro.2017.58
[165] Friedman J, Higgins LM, Gore J (2017) Community structure follows simple assembly rules in microbial microcosms. *Nature Ecology & Evolution* 1:0109. https://doi.org/10.1038/s41559-017-0109
[166] Rakoff-Nahoum S, Foster KR, Comstock LE (2016) The evolution of cooperation within the gut microbiota. *Nature* 533:255-259. https://doi.org/10.1038/nature17626
[167] Bashan A, Gibson TE, Friedman J, et al. (2016) Universality of human microbial dynamics. *Nature* 534:259-262. https://doi.org/10.1038/nature18301
[168] Gibson TE, Bashan A, Cao HT, et al. (2016) On the Origins and Control of Community Types in the Human Microbiome. *PLOS Computational Biology* 12:e1004688. https://doi.org/10.1371/journal.pcbi.1004688
[169] Moya A, Ferrer M (2016) Functional Redundancy-Induced Stability of Gut Microbiota Subjected to Disturbance. *Trends in Microbiology* 24:402-413. https://doi.org/10.1016/j.tim.2016.02.002
[170] Faith JJ, Guruge JL, Charbonneau M, et al. (2013) The Long-Term Stability of the Human Gut Microbiota. *Science* 341:1237439. https://doi.org/10.1126/science.1237439
[172] Shade A, Peter H, Allison SD, et al. (2012) Fundamentals of Microbial Community Resistance and Resilience. *Frontiers in Microbiology* 3:417. https://doi.org/10.3389/fmicb.2012.00417
[175] Turnbaugh PJ, Hamady M, Yatsunenko T, et al. (2009) A core gut microbiome in obese and lean twins. *Nature* 457:480-484. https://doi.org/10.1038/nature07540
