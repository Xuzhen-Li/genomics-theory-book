# 第 62 章 基因组工程与基因驱动

**状态：A 已验证（在细菌、人类细胞和多种作物中证实了靶向切割与编辑；现代证据）；B 已验证（在人类细胞系、小鼠神经元、水稻与小麦原生质体及再生水稻植株中证实了不依赖双链断裂或供体DNA的靶向替换、小片段插入与小片段缺失；现代证据 [3, 29, 47, 52]）；C 部分验证（在实验室杂交、笼养昆虫群体及雌性小鼠生殖系中证实了超孟德尔遗传以及群体抑制或修饰，而野生群体扩散、自然界抗性演化与生态风险仍依赖模型和风险评估框架，尚无田间释放数据；现代证据 [4, 41, 42, 66, 67, 87]）。**

## 62.1 内容与历史

### 62.1.1 理论的陈述

基因组工程借助可编程核酸酶及其衍生酶，在活细胞的指定DNA位点引入定向改变。在CRISPR-Cas9系统中，工程化RNA引导Cas9在特定DNA序列处切出双链断裂，再由细胞修复途径将其转化为靶向修饰 [7, 26]。先导编辑避开了双链断裂。该方法（prime editing）将催化受损的Cas9与工程化逆转录酶融合，配合既指定靶位点又编码目标编辑的先导编辑引导RNA（pegRNA），在不产生双链断裂且无需供体DNA的条件下写入小片段编辑 [3]。基因驱动利用位点特异性自私基因和可编程核酸酶，使遗传传递比例高于孟德尔预期（第 1 章；第 46 章） [2, 4]。合成基因组学与基因组编辑形成互补，通过构建最小细菌基因组来检验维持生长所需的基因数量 [5]。

### 62.1.2 历史与关键论文

早期编辑与驱动技术几乎同期起步。2003年，Burt提出可将归巢核酸内切酶基因等位点特异性自私基因改造成靶向新宿主序列，借此操控自然群体 [2]。同年，Bibikova等人报道设计的锌指核酸酶可增强基因打靶 [10]；后续综述表明，该技术已在人类细胞和多种模式生物中确立 [21]。2009年，Boch等人破译了黄单胞菌转录激活因子样（TAL）效应蛋白的识别规律，阐明其重复单元编码单碱基对DNA结合特异性的方式 [11]。随后，研究者将这些结合域与非特异性核酸酶融合，构建出TAL效应核酸酶（TALEN） [20]。

原核免疫研究催生了CRISPR工具。2005年，Mojica等人表明原核生物CRISPR间隔序列源自噬菌体和质粒 [13]。2007年，Barrangou等人证明CRISPR与cas基因赋予原核生物获得性噬菌体抗性 [12]。2012年，Jinek等人表明工程化RNA可编程Cas9产生位点特异性双链断裂，Gasiunas等人则表明嗜热链球菌（Streptococcus thermophilus）Cas9–crRNA复合物通过RuvC和HNH活性位点切割DNA [8]。2013年，Cong等人与Mali等人将CRISPR-Cas9改造用于真核细胞基因组编辑 [15, 16]，Jiang等人则实现了肺炎链球菌（Streptococcus pneumoniae）和大肠杆菌（Escherichia coli）的编辑 [19]。同期还有两类工作并行推进。2010年，Gibson等人构建了由化学合成丝状支原体（Mycoplasma mycoides）基因组控制的细菌细胞 [14]；2011年，Windbichler等人在笼养冈比亚按蚊（Anopheles gambiae）中展示了合成I-SceI归巢基因驱动 [9]，并于2014年构建了I-PpoI性比扭曲系统 [18]。

## 62.2 预测

### 62.2.1 可编程核酸酶实现靶向编辑

在CRISPR-Cas9系统中，引导RNA把Cas9带到邻近前间区序列邻近基序（PAM）的互补DNA序列，由RuvC和HNH活性位点分别切割互补双链，形成双链断裂。细胞修复随后分为两条路径：非同源末端连接（NHEJ）会引入插入缺失，同源定向修复（HDR）则从模板复制序列改变 [26]。无模板修复的结果并不随机。对合成构建体中超过40,000条引导RNA的系统测定表明，无模板修复取决于侧翼DNA序列，会重复产生单碱基插入、短缺失和微同源介导的缺失 [23]。基于2,000条引导RNA训练的机器学习模型，在五种人和小鼠细胞系中以r = 0.87的准确度预测了1至60 bp缺失及1 bp插入 [27]。催化失活的Cas9还可用于基因调控或染色质编辑 [26, 28]，而与Tn7样转座子相关的天然核酸酶缺陷型CRISPR-Cas系统，可在不产生双链断裂的情况下引导RNA介导的DNA整合 [17, 24, 25]。

### 62.2.2 无双链断裂的先导编辑

双链断裂常附带非预期的插入缺失。为了绕开这一问题，研究者开发了两种无断裂编辑策略 [3, 31]。第一类是碱基编辑器，它将催化失活的Cas9与核碱基脱氨酶融合（部分版本还含尿嘧啶糖基化酶抑制剂），无需双链切割或供体DNA，就能在狭窄窗口内直接转换碱基对 [30, 31, 33, 34]。其中，胞嘧啶碱基编辑器将C•G转换为T•A [31, 34]，腺嘌呤碱基编辑器将A•T转换为G•C，二者合起来可实现全部四种转换突变 [30]。第二类是先导编辑，它把Cas9切口酶与工程化逆转录酶融合，并配合既指定靶位点又充当编辑模板的pegRNA [3, 32]。原则上，先导编辑无需双链断裂和供体DNA，就能安装全部12种点突变及小片段插入与缺失 [3, 32]。由于细胞DNA错配修复会阻碍先导编辑并增加插入缺失副产物，瞬时抑制错配修复或在附近引入沉默突变均可提高编辑效率 [29]。

![图 62.1](../figures/ch62/fig62_1_crispr_dsb_repair_vs_prime_editing.png)

**图 62.1. CRISPR-Cas9双链断裂形成与修复结局及无断裂先导编辑。** 子图（a）展示引导RNA将Cas9引导至邻近前间区序列邻近基序（PAM）的互补靶DNA序列，RuvC与HNH活性位点分别切割互补双链以产生双链断裂 [8, 26]。子图（b）对比无模板的非同源末端连接（NHEJ，产生序列依赖的小片段插入缺失） [23, 26] 和依赖模板的同源定向修复（HDR） [26] 与利用Cas9切口酶–逆转录酶融合体及pegRNA在无双链断裂和无供体DNA条件下写入全部12种点突变及小片段插入缺失的先导编辑 [3, 32]。示意图依据本章概念与所引文献为本书绘制 [3, 8, 23, 26, 32]（图中文字为英文）；由 [`scripts/fig62_1_crispr_dsb_repair_vs_prime_editing.py`](../scripts/fig62_1_crispr_dsb_repair_vs_prime_editing.py) 生成。
数据来源： [3, 8, 23, 26, 32]。

### 62.2.3 基因驱动使遗传偏向

位点特异性自私遗传元件能使自身的传递率高于50%的孟德尔期望（第 1 章；第 46 章） [2, 38]。在归巢驱动中，一条染色体上编码的核酸酶切割同源染色体上的靶位点；基于同源染色体的修复将驱动元件复制过去，在生殖系中把杂合子转化为纯合子，从而形成超孟德尔遗传 [4, 39, 40]。群体遗传学理论预测，这类驱动即便初始释放量很小，也能入侵群体 [2]。按用途划分，基因驱动主要有两类。一类用于群体抑制，通过破坏必需基因或雌性育性基因施加遗传负荷，或在Y连锁驱动上切碎X染色体以扭曲性比；另一类用于群体修饰，将抗病原体效应基因扩散至媒介群体 [2, 35, 36, 40]。切割与拯救（ClvR）驱动则利用生殖系表达的Cas9和引导RNA破坏基因组他处的必需基因，同时自身携带抗切割的拯救拷贝，使未继承ClvR的后代死亡 [37]。

![图 62.4](../figures/ch62/fig62_4_homing_drive_cycle_resistance.png)

**图 62.4. CRISPR 归巢基因驱动循环与抗性逃逸。** 在携带一个驱动等位基因（含 Cas9、向导 RNA 与效应基因）和一个野生型等位基因的生殖系杂合体中，Cas9–gRNA 在野生型靶位点产生双链断裂（DSB）[2, 38]。同源定向修复（HDR，路径 2a）以驱动盒为模板将其复制到同源染色体上，把杂合体转化为驱动纯合体，使遗传传递率超过 50%（在实验室蚊子杂交中可达 91–99%）[4, 35, 39, 40]；而非同源末端连接（NHEJ，路径 2b）则在切点引入小片段插入缺失，破坏 Cas9 识别并产生抗切割等位基因，从而阻断驱动扩散 [66, 67]。底部条形图对比了孟德尔 50:50 遗传与示意性的超孟德尔驱动传递及 NHEJ 抗性逃逸比例，条形比例为示意值，并非实测数据。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[2, 4, 35, 38, 39, 40, 66, 67]。

## 62.3 支持证据

### 62.3.1 按蚊中的基因驱动

疟蚊实验室试验验证了高传递偏向及笼养群体改变 [4, 35, 41, 42]。在斯氏按蚊（Anopheles stephensi）中，携带抗疟效应基因的生殖系限制性Cas9驱动，以≥98%的效率复制到同源染色体上 [35]。在冈比亚按蚊（Anopheles gambiae）中，插入三个隐性雌性不育位点（AGAP005958、AGAP011377、AGAP007280）的CRISPR-Cas9驱动传递率达到91.4%–99.6%，其中AGAP007280在模型和笼养试验中满足雌性繁殖驱动的最低要求 [4]。靶向雌性特异性doublesex转录本（AgdsxF）保守的内含子4–外显子5边界后，纯合雌蚊完全不育而雄蚊不受影响；在笼养群体中，该驱动经7–11代达到100%流行率并使群体完全崩溃，且未选择出抗性等位基因 [42]。在大型室内笼的年龄结构化冈比亚按蚊群体中，该doublesex驱动在一年内完全抑制了群体，同样未出现抗性 [41]。将I-PpoI与doublesex驱动偶联的雄性偏向性比扭曲驱动，从2.5%的起始等位基因频率出发，在10–14代内使笼养冈比亚按蚊群体崩溃 [44]。昆虫之外也有实验验证。在小鼠Tyr位点，CRISPR-Cas9元件在雌性生殖系实现了超孟德尔遗传，但在雄性生殖系和早期胚胎中未实现 [45]。

![图 62.2](../figures/ch62/fig62_2_anopheles_gene_drive_dynamics.png)

**图 62.2. 笼养冈比亚按蚊（*Anopheles gambiae*）群体中CRISPR-Cas9基因驱动的动力学。** 子图（a）示意生殖系归巢转化过程：Cas9切割野生型同源染色体并由同源定向修复复制驱动元件，在三个雌性不育位点产生91.4%–99.6%的超孟德尔传递率（对照50%孟德尔期望） [4]。子图（b）给出靶向 *doublesex*（*AgdsxF*）驱动的示意曲线：在小型笼中经7–11代达到100%流行率并使群体崩溃且未出现抗性 [42]，同时在大型室内笼中于一年内完全抑制年龄结构化冈比亚按蚊群体且未选择出抗性等位基因 [41]。示意图与示意曲线依据本章概念与所引文献为本书绘制 [4, 41, 42]（图中文字为英文）；由 [`scripts/fig62_2_anopheles_gene_drive_dynamics.py`](../scripts/fig62_2_anopheles_gene_drive_dynamics.py) 生成。
数据来源： [4, 41, 42]。

### 62.3.2 先导编辑的结果

先导编辑已在哺乳动物细胞和谷物作物中经过直接检验 [3, 29, 47, 51, 52]。在人类细胞中，Anzalone等人不依赖双链断裂或供体DNA，完成了超过175项涵盖插入、缺失及全部12种点突变的先导编辑，校正了HBB镰状细胞病突变和HEXA泰–萨克斯病突变，安装了PRNP保护性颠换，并编辑了小鼠皮层神经元 [3]。在已知的Cas9脱靶位点上，先导编辑的脱靶率远低于Cas9核酸酶，原则上可校正高达89%的已知人类疾病相关变异 [3]。后续改进很快抬高了编辑效率。在七种哺乳动物细胞类型的191项编辑中，错配修复抑制系统（PE4、PE5）将效率较PE2和PE3分别平均提高7.7倍和2.0倍，PEmax在HeLa细胞中平均提升2.8倍 [29]。稳定3’末端的epegRNA在四种人类细胞中将效率提高3–4倍，且不增加脱靶 [49]。大片段DNA操作也很快得以实现。双先导编辑（twinPE）联合丝氨酸重组酶在人类细胞中整合了大于5,000 bp的质粒并实现了40 kb倒位 [50]，PASTE则在人类细胞系、T细胞和非分裂肝细胞中整合了高达约36 kb的序列 [48]。谷物作物中的进展同样明确。改良先导编辑器编辑了水稻和小麦原生质体，再生水稻编辑频率高达21.8% [47]；pPE2在T0代转基因水稻中的突变频率为0%–31.3% [52]；增强pegRNA表达则在玉米ZmALS1和ZmALS2中生成了W542L和S621I双突变 [51]。

### 62.3.3 合成最小基因组

合成基因组学检验维持细菌细胞复制所需的最小基因集（第 51 章；第 59 章） [5, 14]。2007年，研究者通过全基因组移植将丝状支原体DNA导入山羊支原体（Mycoplasma capricolum） [59]；2008年，化学合成了582,970 bp的生殖支原体（Mycoplasma genitalium）基因组 [58]；2010年，Gibson等人合成并移植了1,079 kb的丝状支原体基因组（JCVI-syn1.0） [5, 14]。随后，Hutchison等人将JCVI-syn1.0精简为531 kb、含473个基因的JCVI-syn3.0，保留了转录和翻译等核心过程，但其中仍包含149个功能未知基因 [5]。补回19个基因得到的JCVI-syn3A（543 kbp，493个基因）恢复了正常形态 [53, 55]，其中7个基因（包括ftsZ、sepF、一个底物未知的水解酶和四个功能未知的膜相关蛋白）共同为正常分裂所必需 [53]。JCVI-syn3A的代谢模型有98%的酶促反应获得注释或实验支持，并识别出30个代谢之外功能不明的必需基因 [55]。全基因组合成很快扩展到其他物种。研究者将4 Mb大肠杆菌基因组中的18,214个密码子重编码为61个密码子 [54]，重写了Caulobacter ethensis-2.0并使81.5%（432个）必需基因保持功能 [60]，并设计了缩减近8%的合成酵母基因组Sc2.0 [56]。

![图 62.3](../figures/ch62/fig62_3_minimal_bacterial_genome_reduction.png)

**图 62.3. 最小细菌细胞的基因组缩减与功能未知基因。** 子图（a）对比1,079 kb的丝状支原体（*Mycoplasma mycoides*）JCVI-syn1.0基因组 [5, 14] 与精简后531 kb、含473个基因的JCVI-syn3.0最小基因组，突出其中149个功能未知基因 [5]。子图（b）展示补回19个基因得到的543 kbp、493个基因的JCVI-syn3A衍生物，标示共同为正常细胞分裂所需的7个基因（*ftsZ*、*sepF*、一个底物未知的水解酶及四个功能未知的膜相关蛋白） [53]，以及在98%酶促反应获注释或实验支持的代谢模型之外识别出的30个功能不明的必需基因 [55]。示意图依据本章概念与所引文献为本书绘制 [5, 14, 53, 55]（图中文字为英文）；由 [`scripts/fig62_3_minimal_bacterial_genome_reduction.py`](../scripts/fig62_3_minimal_bacterial_genome_reduction.py) 生成。
数据来源： [5, 14, 53, 55]。

![图 62.5](../figures/ch62/fig62_5_synthetic_cell_division_jcvi.png)

**图 62.5. 合成最小细胞：基因组精简、分裂缺陷与形态恢复。** 将化学合成的丝状支原体（*Mycoplasma mycoides*）基因组移植入山羊支原体（*Mycoplasma capricolum*）受体细胞，得到形态均一、可正常二分裂的 JCVI-syn1.0（1,079 kb）[5, 14, 59]。逐步删去非必需基因后得到最小基因组 JCVI-syn3.0（531 kb，473 个基因，其中 149 个功能未知）[5]，但由于丢失了分裂相关基因，细胞呈现严重的多形性（肿胀巨球、细长丝状体、多叶囊泡与不完全缢缩）[53]。补回 19 个基因后得到 JCVI-syn3A（543 kb，493 个基因），其中共同必需的 7 个基因（*ftsZ*、*sepF*、1 个底物未知的水解酶和 4 个功能未表征的膜蛋白）重新建立了清晰的细胞中央缢缩与均一二分裂 [53, 55]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[5, 14, 53, 55, 59]。

## 62.4 反面证据与难点

### 62.4.1 驱动的抗性等位基因

归巢基因驱动的主要演化障碍是抗性等位基因，它们会阻止核酸酶切割靶位点 [38, 66, 67]。群体遗传学模型预测，除非有效抑制NHEJ或让抗性代价与驱动相当，否则标准CRISPR-Cas9驱动在自然群体中几乎必然会因存量变异、新发突变或NHEJ修复而演化出抗性 [67]。演化动力学模型同样将抗性等位基因视为主要挑战，同时指出选择性淘汰抗性等位基因的设计可能提升稳定性 [68]。果蝇实验印证了这一预测。在黑腹果蝇（Drosophila melanogaster）中，由nanos和vasa启动子驱动的CRISPR驱动在生殖系高频率产生抗性等位基因，且因母源沉积Cas9而在早期胚胎中同样高频诱发抗性，不同遗传背景品系间的差异十分显著 [66]。多引导RNA复用降低了果蝇的抗性率，但单靠这一措施仍不足够 [70]；另一项四位点复用研究虽阻止了功能性抗性，却出现归巢率偏低、构建体不稳定，且母源残留损害杂合子存活或育性 [65]。若核酸酶表达带来杂合子适合度代价或亲本沉积损害后代，非功能性抗性等位基因也会积累并削弱繁殖负荷 [64]。

### 62.4.2 脱靶效应

可编程核酸酶可能切割非预期位点，并引发大片段靶向重排 [73, 79, 81]。早期在人类细胞中的检测发现，六种RNA引导核酸酶中有四种在含多达五个错配的位点引发脱靶诱变，部分位点的频率与靶位点相当甚至更高 [79]；对超过700种引导RNA变体的分析表明，错配耐受取决于错配的数量、位置和分布 [80]。对两种人类细胞系中13种核酸酶的GUIDE-seq全基因组分析揭示了广泛的脱靶差异，大多数位点未被计算工具或ChIP-seq检出，而截短引导RNA可减少这类脱靶断裂 [73]。Digenome-seq在人类细胞中检出低于0.1%的脱靶插入缺失，并表明修饰sgRNA可避免脱靶效应 [74]。无断裂编辑也不等于零脱靶。对编辑水稻和二细胞期小鼠胚胎的全基因组测序表明，胞嘧啶碱基编辑器诱导了大量全基因组单核苷酸变异，腺嘌呤碱基编辑器则未出现这一现象 [75]。在靶位点本身，Cas9断裂在模式细胞和临床相关细胞中引发了微核、染色体桥和染色体碎裂（chromothripsis） [81]；在靶向POU5F1的早期人类胚胎中，约16%的受检细胞出现杂合性缺失及跨度4–20 kb的6号染色体片段缺失或扩增 [82]；在人类胚胎EYS位点，约一半断裂未被修复，导致染色体臂丢失 [83]。

### 62.4.3 释放的生态风险

自传播基因驱动的设计目标就是跨代扩散，因此生态风险与可控性始终备受关注 [36, 86, 87]。基于实证参数校准的数学模型表明，即便已报道效率最低的群体改变型CRISPR驱动也可能具有高度入侵性，小规模释放即可入侵局域群体，并经极低基因流扩散至邻近群体 [87]。扩散结局还受制于景观和季节变化。非洲疟蚊的空间显式模型显示，在10⁶ km²西非驱动Y染色体模拟中，旱季温和区域预测可实现清除，强季节性区域则表现为抑制 [85]；资源匮乏景观也可能阻碍空间扩散 [89]。保护生物学综述强调了向非目标群体或物种扩散以及非预期生态系统影响的风险 [86]。针对西非冈比亚按蚊doublesex抑制驱动模拟释放的环境风险评估问题界定，识别出8种潜在危害及46条可能路径，其中主要涉及人类（n = 13）或动物（n = 13）疾病传播增加，而群体抑制本身影响35条路径 [90]。作为实验室防逃逸措施，分裂驱动和合成靶位点驱动已在黑腹果蝇中得到验证 [84]。

## 62.5 地位与理由

### 62.5.1 地位标签及其理由

陈述A（可编程核酸酶如CRISPR-Cas9可在多种物种基因组中实现靶向编辑）评定为“已验证”。多项独立实验已在细菌和人类细胞中直接证实了可编程RNA引导切割与编辑 [15, 16]，同样的结论也在面包小麦、苹果、梨、马铃薯、木薯和葡萄等作物中得到证实 [95, 97, 98, 99, 102, 103]。陈述B（先导编辑无需双链断裂或供体DNA即可写入小片段编辑）同样为“已验证”。独立实验在人类细胞和小鼠神经元 [3, 29]、水稻和小麦原生质体及再生水稻 [47, 52]，以及玉米中 [51]，直接证实了Cas9切口酶–逆转录酶融合体与pegRNA介导的靶向替换、小片段插入和缺失。陈述C（基因驱动可使遗传偏向并在野生群体中扩散性状，而抗性等位基因与生态风险决定其成败）评定为“部分验证”。超孟德尔遗传及群体抑制或修饰已在实验室杂交、笼养冈比亚按蚊、斯氏按蚊、黑腹果蝇及雌性小鼠生殖系中直接证实 [4, 35, 41, 42, 45, 66]。但田间释放证据尚未出现。野生群体扩散、自然界抗性演化及生态后果目前仍依赖数学模型与风险评估 [2, 67, 85, 87, 90]。

### 62.5.2 什么结果会改变判断

陈述A和B的结论不太可能被推翻。不过，若无偏全基因组检测表明染色体碎裂或染色体丢失等靶向重排 [81, 82, 83]，或脱氨酶引起的脱靶变异 [75]，在多数系统中发生率过高而妨碍安全应用，这两类技术的适用范围将收窄。对于陈述C，若田间生态学研究或获批半田间试验检验了存量变异或NHEJ抗性等位基因在遗传多样自然群体中是否阻断驱动 [66, 67]，其野生群体部分就可能从“部分验证”推向“已验证”或“存在争议”。检验分裂驱动或阈值依赖型驱动在连通景观中能否保持局限 [84, 87, 126]，也将有助于明确生态风险是否可控。在最小基因组方面，阐明JCVI-syn3.0中149个未知基因的功能 [5]，并在体内检验计算预测的更小基因组 [129]，将有助于明确现有最小细胞距离自下而上设计还有多远。

## 62.6 植物、作物与葡萄

### 62.6.1 作物基因编辑

基因组编辑已应用于谷物、块茎和果树作物，但再生效率与基因型依赖性仍是制约因素 [91, 93, 94]。在面包小麦中，向未成熟胚递送CRISPR-Cas9核糖核蛋白复合物（RNP），可在7–9周内每100个胚产生4至5株无转基因突变体，且未检出脱靶突变 [99]。在四倍体马铃薯原生质体中，瞬时表达Cas9在高达2%的再生株系中突变了全部四个GBSS等位基因并消除酶活性，但10%的受检株系出现了34–236 bp载体插入 [97]。在木薯中，农杆菌介导的Cas9在6–8周内使两个品种38株受检株系的MePDS全部发生突变，其中TME 204品种白化率达90%–100% [98]。在香蕉中，编辑芭蕉B基因组内源香蕉条纹病毒序列使75%的编辑株系在水分胁迫下保持无症状 [96]。在苹果和梨中，Cas9敲除PDS和TFL1获得了85%的苹果白化株系，以及93%苹果和9%梨的早花株系，但嵌合现象普遍 [95]。先导编辑也在水稻、小麦和玉米中获得成功 [47, 51, 52]。组织培养瓶颈已有应对方案。双子叶植物从头分生组织诱导实现了无组培编辑 [93]，小麦GRF4–GIF1嵌合蛋白则提高了小麦、小黑麦、水稻和柑橘的再生效率 [94]。

### 62.6.2 胚性愈伤中的葡萄编辑

葡萄编辑建立在体细胞胚胎发生体系之上。1993年，研究者在沙地葡萄（Vitis rupestris）叶片和叶柄愈伤组织中建立了该体系，不同培养条件下4个月胚萌发率达13%，9个月达51% [105]。Ren等人利用CRISPR-Cas9靶向霞多丽（Vitis vinifera）悬浮细胞和再生植株的IdnDH基因，sgRNA1/Cas9突变频率达100%（主要为1 bp插入和1–3 nt缺失），候选位点未见明显脱靶 [103]。Nakajima等人将靶向八氢番茄红素去饱和酶（VvPDS）的Cas9/sgRNA转入Neo Muscat胚性愈伤组织，获得白化再生植株，且较老的下位叶突变细胞比例高于上位叶 [102]。外源DNA整合与嵌合仍待解决。为此，Malnoy等人向霞多丽原生质体直接递送纯化CRISPR-Cas9 RNP以靶向白粉病感病基因MLO-7，深度测序证实了靶向插入缺失 [101]。随后，Scintilla等人从鲜食葡萄品种Crimson seedless和Sugraone胚性愈伤组织分离的原生质体中再生出非嵌合、无外源DNA的编辑植株，实现了霜霉病和白粉病感病基因VviDMR6与VviMlo6的单突变或双突变 [100]。

## 62.7 用公开数据检验

### 62.7.1 数据

公开的CRISPR筛选与变异效应数据集支持大规模检验基因必需性、引导RNA活性及变异致病性 [77, 106, 107, 112]。继早期人类细胞 [108, 109] 和小鼠胚胎干细胞全基因组敲除文库（87,897条引导RNA覆盖19,150个基因） [110] 之后，高分辨率筛选在五种人类细胞系中鉴定出1,580个核心适合度基因 [114]。癌症依赖图谱涵盖经CERES校正拷贝数切割偏差的342株细胞系 [77]、覆盖30种癌症类型的324株细胞系（其中鉴定出微卫星不稳定肿瘤中的Werner综合征解旋酶靶点） [112]，以及经DEMETER分析的501项RNAi筛选 [113]。筛选精度随后推进到单碱基水平。饱和基因组编辑测定了BRCA1 13个外显子中96.5%的可能单核苷酸变异（近4,000个） [107]，混合胞嘧啶碱基编辑筛选靶向了3,584个基因中的52,034个ClinVar变异 [111]，饱和先导编辑则将NPC1中706个错义突变中的410个归类为有害 [106]。

### 62.7.2 工具

现有的开源工具覆盖了引导设计、脱靶搜索、修复预测和编辑定量四个环节 [71, 72, 115, 116, 120, 121]。CRISPOR在超过150个基因组中按靶向活性和脱靶评分排序引导RNA并设计脱靶测序引物 [71]，CHOPCHOP v3支持超过200个基因组、Cas13 RNA靶向、CRISPR激活/抑制及修复预测 [121]，基于数千条sgRNA总结的经验设计规则可优化文库活性与特异性 [72]。在脱靶排查方面，Cas-OFFinder可在参考或自定义基因组中不限错配数并兼容变异PAM搜索潜在脱靶位点 [115]，GUIDE-seq [73] 与Digenome-seq [74] 则从实验上全基因组绘制脱靶切割。修复结局同样可以提前预判。inDelphi [27] 和基于序列的模型 [23] 可预测无模板插入缺失；对于桑格测序峰图定量，TIDE [116] 和ICE [120] 通过分解色谱图估计突变谱和频率。

### 62.7.3 分析

编辑结果需要计算与测序共同核查。对CRISPR-Cas9编辑的核查通常始于用CRISPOR筛选引导RNA [71]，并用Cas-OFFinder在参考基因组中枚举允许错配和变异PAM的潜在脱靶位点 [115]。编辑完成后，对靶位点进行PCR扩增和毛细管测序，利用TIDE分解测序峰图以识别主要诱发突变并估计其在细胞群体中的频率 [116]。CRISPOR还可设计二代测序引物以检测预测脱靶位点 [71]。将预测脱靶列表与实证测序结果比对，可区分真实核酸酶活性与背景误差 [71, 73, 115]，但针对非模式基因组的此类系统性公开基准仍然稀缺。

### 62.7.4 什么结果会推翻这一框架

这套预测框架存在明确的失效边界。若计算评分持续漏检体内真实切割位点，引导设计与脱靶预测框架就会失效。GUIDE-seq已表明两种人类细胞系中大多数脱靶位点未被现有计算工具和ChIP-seq检出 [73]，Digenome-seq也检出了低于0.1%、接近靶向深度测序检测限的脱靶插入缺失 [74]。一旦修复结果或脱靶谱在训练集之外的细胞类型或未充分表征的基因组中不可预测地变化 [71, 72, 115]，仅靠序列的评分便会失灵。此外，基于PCR的峰图分解工具如TIDE [116] 还会漏检破坏引物结合位点的大片段缺失或染色体丢失 [82, 83, 136]，而TIDE对数千碱基大片段缺失假阴性率的跨体系定量基准仍然稀缺。

## 62.8 近年新发现（2015–2026）

### 62.8.1 CRISPR 与先导编辑成为常规工具

继2012年证实可编程双RNA引导Cas9切割之后，2015至2026年间CRISPR-Cas扩展为四大类编辑工具，包括核酸酶、碱基编辑器、转座酶或重组酶以及先导编辑器，其中部分已进入临床试验 [6, 26]。碱基编辑器实现了无双链断裂的单核苷酸转换 [33]，并于2021年在动物模型中展示出持久疗效的概念验证。在镰状细胞病患者造血干细胞中，体外腺嘌呤碱基编辑（ABE8e-NRCH）将80%的HBB S等位基因转换为良性望加锡β-珠蛋白（HBB G）；移植小鼠16周后，HBB G仍保持68%，镰变下降五倍，且避免了Cas9核酸酶引发的p53激活和大片段缺失 [122]。在食蟹猴中，单次脂质纳米颗粒碱基编辑器输注几乎完全敲低肝脏PCSK9，使血液PCSK9下降约90%、低密度脂蛋白胆固醇下降约60%，并持续至少8个月 [123]。早期临床试验也给出了安全性数据。在一项纳入12名接受治疗的难治性非小细胞肺癌患者的I期临床试验中，PD-1编辑T细胞的所有治疗相关不良事件均为1–2级，18个候选脱靶位点的中位突变频率为0.05%（范围0–0.25%），显示总体安全可行 [124]。

2019年问世的先导编辑在人类细胞中无双链断裂、无供体DNA地完成了超过175项编辑 [3]，并于2020年拓展至水稻和小麦 [47]。2021年的错配修复抑制（PE4、PE5）与PEmax蛋白优化 [29]，以及2022年的3’稳定化epegRNA [49]，均显著提高了效率。饱和先导编辑则实现了NPC1和BRCA2变异的功能分类 [106]。大片段无断裂整合也接连突破。2019年，CRISPR相关转座酶在大肠杆菌中实现了RNA引导整合 [24, 25]；2022年，twinPE联合丝氨酸重组酶在人类细胞中整合了大于5,000 bp的质粒并实现40 kb倒位 [50]；2023年，PASTE在人类细胞系、T细胞和非分裂肝细胞中整合了高达约36 kb的载荷 [48]。

### 62.8.2 实验室中的基因驱动

在2011年笼养冈比亚按蚊合成I-SceI归巢驱动的基础上 [9]，CRISPR-Cas9自2015年起改变了实验室基因驱动研究 [125]。2015年，诱变链式反应展示了杂合突变向纯合突变的自催化转化 [39]。2016年，靶向冈比亚按蚊三个雌性不育位点的CRISPR-Cas9驱动传递率达91.4%–99.6% [4]；同年，靶向冈比亚按蚊复合体特有核糖体序列的CRISPR-Cas9 X染色体切碎器，在不显著降低育性的情况下产生了极端雄性偏向 [128]。抗性很快成为主要瓶颈。2017年的黑腹果蝇驱动显示，生殖系及母源Cas9沉积导致早期胚胎高频率产生抗性等位基因 [66]；2018年的四gRNA复用虽阻止了功能性抗性，但受限于归巢率低、不稳定和母源残留 [65]。

冈比亚按蚊中的两项进展直接应对了抗性问题。2018年，靶向保守雌性特异性doublesex剪接位点的驱动在7–11代内使笼养群体崩溃且未出现抗性 [42]；2021年，同一驱动在大型室内笼中于一年内抑制了年龄结构化群体且无抗性 [41]。2020年，doublesex位点的雄性偏向性比扭曲驱动从2.5%起始频率出发，在10–14代内使笼养群体崩溃 [44]，群体修饰驱动也达到了关键目标产品特性指标 [43]。其他驱动架构也陆续出现。切割与拯救（ClvR）通过淘汰缺乏拯救拷贝的后代扩散连锁基因 [37]；埃及伊蚊（Aedes aegypti）中的可控分裂驱动实现了高达100%的切割率和94%的传递率 [126]；工程化抗寨卡小RNA降低了埃及伊蚊的寨卡病毒传播 [127]；雌性小鼠生殖系CRISPR驱动则在哺乳动物中实现了超孟德尔遗传 [45]。

### 62.8.3 合成细胞

2016至2021年间，合成基因组学探索了细胞生命的最小基因集并拓展了全基因组重编码 [5, 53, 54, 60]。2016年，Hutchison等人将1,079 kb的丝状支原体JCVI-syn1.0基因组精简为531 kb的JCVI-syn3.0，含473个基因，其中149个功能未知 [5]。2019年，493个基因的JCVI-syn3A（543 kbp）代谢模型将98%的反应与注释或实验关联（与体内转座子诱变的马修斯相关系数为0.59），并标出30个功能不明的非代谢必需基因 [55]。极简基因组也暴露了分裂缺陷。2021年的微流控恒化器研究表明，JCVI-syn3.0呈不规则形态，而JCVI-syn3A中的七个基因（包括ftsZ、sepF、一个底物未知的水解酶和四个功能未知的膜相关蛋白）共同为恢复正常分裂所必需 [53]。

计算设计与全基因组合成同步推进。2020年，生殖支原体全细胞模型生成了预测小于JCVI-syn3.0的计算机模拟最小基因组，并识别出10个低必需基因 [129]。在大肠杆菌中，2016年的系统重编码移除七个密码子以测试57密码子设计，保留了90%以上功能 [61]；2019年，4 Mb基因组全合成重编码了18,214个密码子，获得可存活的61密码子生物，并得以删除一个原先必需的tRNA [54]。Caulobacter ethensis-2.0（785,701 bp）的化学合成重写在123,562个密码子中引入133,313处替换，81.5%（432个）必需基因保持功能 [60]。在真核生物中，Sc2.0联盟设计了缩减近8%的合成酿酒酵母基因组 [56]，脂质体包裹的合成最小细胞（synCells）则实现了模块化、受外部信号调控的基因级联及可控脂质体融合 [130]。

## 62.9 常见错误

1. 将Cas9编辑视为无差错操作，或以为后果仅限于靶位点的小片段插入缺失。双链断裂的影响远不止于此。在人类细胞和胚胎中，Cas9双链断裂可诱发脱靶诱变 [79]、染色体碎裂 [81]、跨度4–20 kb的杂合性缺失 [82] 以及染色体臂丢失 [83]。
2. 把未检出脱靶突变等同于零脱靶活性。检测盲区普遍存在。GUIDE-seq在人类细胞中发现的大多数脱靶位点被计算工具和ChIP-seq漏检 [73]，Digenome-seq也检出了低于0.1%、接近靶向深度测序检测限的插入缺失 [74]。
3. 将实验室笼养基因驱动结果直接外推至野生群体。笼养与自然环境相差甚远。冈比亚按蚊笼养抑制 [41, 42] 不能保证自然界出现相同结果，存量变异、NHEJ抗性 [66, 67]、空间异质性和季节性 [85, 89] 都会显著改变驱动动力学。
4. 认为无双链断裂的碱基编辑器不会产生脱靶诱变。事实不支持这种推断。编辑水稻和二细胞期小鼠胚胎的全基因组测序表明，胞嘧啶碱基编辑器诱发了大量全基因组单核苷酸变异，腺嘌呤碱基编辑器则未见同类现象 [75]。
5. 将富营养培养基中的最小基因组等同于从零构建的细胞。现有最小细胞仍含大量未知元件。JCVI-syn3.0仍保留149个功能未知基因 [5]，JCVI-syn3A也仍需30个代谢之外功能不明的必需基因 [55] 及未表征膜蛋白以维持正常分裂 [53]。

## 62.10 未解决的问题

### 62.10.1 基因驱动能否被控制？

工程化基因驱动能否可靠地局限在目标区域内仍无定论 [86, 87]。基于实证数据校准的模型预测，即便低效的自传播改变型驱动，也可能在极低基因流相连的群体间高度入侵 [87]。非洲疟蚊的空间显式模型显示，扩散、抑制与清除取决于景观结构和季节性 [85, 89]。在农业领域，自然群体中的效力与安全性仍存在不确定性，促使研究者关注高阈值驱动 [92]。针对非预期扩散，已有多种受控设计。分裂驱动和合成靶位点驱动已在黑腹果蝇中得到验证 [84]，传递率高达94%的可控分裂驱动也已在埃及伊蚊中构建 [126]。冈比亚按蚊大型室内笼研究 [41] 与环境风险评估框架 [90] 连接了实验室与田间条件，但所引文献中尚无田间释放数据。在半田间设施中对分裂驱动和阈值依赖型驱动开展多代测试，并结合空间显式基因流模型，可能有助于澄清自然界中的空间局限是否可行。

### 62.10.2 克隆繁殖作物中能否无脱靶风险地使用编辑？

葡萄、苹果、梨、马铃薯、木薯和香蕉等无性繁殖作物难以通过有性杂交分离去除转基因或非预期突变，因此亟需无外源DNA、低脱靶的编辑方案 [95, 97, 100]。CRISPR-Cas9核糖核蛋白（RNP）递送可避免外源DNA整合，在面包小麦突变体中消除了可检出的脱靶突变 [99]，并在玉米 [132] 及苹果和葡萄原生质体中实现了无DNA编辑 [101]。在葡萄中，研究者已从Crimson seedless和Sugraone胚性愈伤组织原生质体再生出非嵌合、无DNA编辑植株 [100]。实际应用中的障碍仍未消除。四倍体马铃薯的瞬时质粒递送仍在10%的受检株系中留下34–236 bp载体插入 [97]；苹果、梨和木薯中嵌合现象常见 [95, 98]；组织培养再生仍具基因型依赖性，并可能引发非预期基因组和表观基因组改变 [93, 94, 133]。对多品种RNP编辑和先导编辑无性繁殖植株开展全基因组测序，并结合无组培分生组织诱导 [93] 或形态发生调控因子 [94, 133]，可能有助于厘清脱靶和体细胞无性系变异能被压低到何种程度。

### 62.10.3 能否从零构建一个细胞？

完全从非生命化学组分构建可自我复制的细胞仍是开放目标（第 51 章；第 59 章） [5, 130, 134]。自上而下的合成基因组学已化学合成细菌基因组并移植入受体细胞质 [14, 59]，将丝状支原体精简至JCVI-syn3.0的473个基因 [5] 与JCVI-syn3A的493个基因 [53, 55]，并利用全细胞模型预测了更小的生殖支原体基因组 [129]。但现有最小细胞仍离不开天然体系。JCVI-syn3.0依赖天然受体细胞质 [5, 14] 且含149个功能未知基因 [5]，JCVI-syn3A也保留30个功能不明的非代谢必需基因 [55]。自下而上的工作构建了受限于翻译瓶颈的无细胞转录–翻译级联 [135]，在脂质体内原位合成了有活性的磷脂生物合成酶GPAT和LPAAT [134]，并构建了执行外部调控级联的脂质体合成最小细胞（synCells） [130]。阐明剩余未知必需基因的功能，并将脂质体内的无细胞脂质合成与基因组复制偶联，可能有助于澄清能否从零组装出自我复制的细胞。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源，每条图注都写明了出处和许可。

![图 62.6](../figures/external/P_jennifer_doudna_2016.jpg)

**图 62.6.** 珍妮弗·杜德纳，2016 年。她与 Emmanuelle Charpentier 因 CRISPR-Cas9 基因编辑获得 2020 年诺贝尔化学奖。 摄影：Jussi Puikkonen/KNAW。来源：Wikimedia Commons。许可：CC BY 2.0（https://creativecommons.org/licenses/by/2.0/）。

![图 62.7](../figures/external/SCH_ch62_crispr_cas9_mechanism.jpg)

**图 62.7.** CRISPR-Cas9 基因编辑机制。 原样转载自 CRISPR-Cas9 基因编辑综述，*International Journal of Molecular Sciences* 27:6469 (2026), Figure 1. https://doi.org/10.3390/ijms27146469。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 62.8](../figures/external/SCH_ch62_base_editing_cbe_abe.jpg)

**图 62.8.** 胞嘧啶碱基编辑器（CBE）与腺嘌呤碱基编辑器（ABE）的机制。 原样转载自 CRISPR-Cas9 基因编辑综述，*International Journal of Molecular Sciences* 27:6469 (2026), Figure 2. https://doi.org/10.3390/ijms27146469。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 62.9](../figures/external/SCH_ch62_prime_editing_mechanism.jpg)

**图 62.9.** 先导编辑（prime editing）机制。 原样转载自 CRISPR-Cas9 基因编辑综述，*International Journal of Molecular Sciences* 27:6469 (2026), Figure 3. https://doi.org/10.3390/ijms27146469。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 62.10](../figures/external/genedrive2024_fig4_cage_frequency.jpg)

**图 62.10.** 一种多重、可限制的 CRISPR/Cas9 基因驱动在笼养埃及伊蚊群体中的传播频率。 原样转载自 Anderson MAE, Gonzalez E, Edgington MP 等 (2024) *Nature Communications* 15:729, Fig. 4. https://doi.org/10.1038/s41467-024-44956-2。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 62.11](../figures/external/primeedit2024_fig4_pe7_efficiency.png)

**图 62.11.** 利用内源小 RNA 结合蛋白改进先导编辑（PE7）的编辑效率。 原样转载自 Yan J, Oyler-Castrillo P, Ravisankar P 等 (2024) Improving prime editing with an endogenous small RNA-binding protein. *Nature* 628:639–647, Fig. 4. https://doi.org/10.1038/s41586-024-07259-6。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

[1] Jinek M, Chylinski K, Fonfara I, et al. (2012) A Programmable Dual-RNA–Guided DNA Endonuclease in Adaptive Bacterial Immunity. *Science* 337:816-821. https://doi.org/10.1126/science.1225829
[2] Burt A (2003) Site-specific selfish genes as tools for the control and genetic engineering of natural populations. *Proceedings of the Royal Society of London. Series B: Biological Sciences* 270:921-928. https://doi.org/10.1098/rspb.2002.2319
[3] Anzalone AV, Randolph PB, Davis JR, et al. (2019) Search-and-replace genome editing without double-strand breaks or donor DNA. *Nature* 576:149-157. https://doi.org/10.1038/s41586-019-1711-4
[4] Hammond A, Galizi R, Kyrou K, et al. (2016) A CRISPR-Cas9 gene drive system targeting female reproduction in the malaria mosquito vector Anopheles gambiae. *Nature Biotechnology* 34:78-83. https://doi.org/10.1038/nbt.3439
[5] Hutchison CA, Chuang RY, Noskov VN, et al. (2016) Design and synthesis of a minimal bacterial genome. *Science* 351:aad6253. https://doi.org/10.1126/science.aad6253
[6] Anzalone AV, Koblan LW, Liu DR (2020) Genome editing with CRISPR–Cas nucleases, base editors, transposases and prime editors. *Nature Biotechnology* 38:824-844. https://doi.org/10.1038/s41587-020-0561-9
[7] Doudna JA, Charpentier E (2014) The new frontier of genome engineering with CRISPR-Cas9. *Science* 346:1258096. https://doi.org/10.1126/science.1258096
[8] Gasiunas G, Barrangou R, Horvath P, et al. (2012) Cas9–crRNA ribonucleoprotein complex mediates specific DNA cleavage for adaptive immunity in bacteria. *Proceedings of the National Academy of Sciences* 109:E2579-E2586. https://doi.org/10.1073/pnas.1208507109
[9] Windbichler N, Menichelli M, Papathanos PA, et al. (2011) A synthetic homing endonuclease-based gene drive system in the human malaria mosquito. *Nature* 473:212-215. https://doi.org/10.1038/nature09937
[10] Bibikova M, Beumer K, Trautman JK, et al. (2003) Enhancing Gene Targeting with Designed Zinc Finger Nucleases. *Science* 300:764. https://doi.org/10.1126/science.1079512
[11] Boch J, Scholze H, Schornack S, et al. (2009) Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors. *Science* 326:1509-1512. https://doi.org/10.1126/science.1178811
[12] Barrangou R, Fremaux C, Deveau H, et al. (2007) CRISPR Provides Acquired Resistance Against Viruses in Prokaryotes. *Science* 315:1709-1712. https://doi.org/10.1126/science.1138140
[13] Mojica FJM, D�ez-Villase�or C, Garc�a-Mart�nez J, et al. (2005) Intervening Sequences of Regularly Spaced Prokaryotic Repeats Derive from Foreign Genetic Elements. *Journal of Molecular Evolution* 60:174-182. https://doi.org/10.1007/s00239-004-0046-3
[14] Gibson DG, Glass JI, Lartigue C, et al. (2010) Creation of a Bacterial Cell Controlled by a Chemically Synthesized Genome. *Science* 329:52-56. https://doi.org/10.1126/science.1190719
[15] Cong L, Ran FA, Cox D, et al. (2013) Multiplex Genome Engineering Using CRISPR/Cas Systems. *Science* 339:819-823. https://doi.org/10.1126/science.1231143
[16] Mali P, Yang L, Esvelt KM, et al. (2013) RNA-Guided Human Genome Engineering via Cas9. *Science* 339:823-826. https://doi.org/10.1126/science.1232033
[17] Makarova KS, Wolf YI, Iranzo J, et al. (2020) Evolutionary classification of CRISPR–Cas systems: a burst of class 2 and derived variants. *Nature Reviews Microbiology* 18:67-83. https://doi.org/10.1038/s41579-019-0299-x
[18] Galizi R, Doyle LA, Menichelli M, et al. (2014) A synthetic sex ratio distortion system for the control of the human malaria mosquito. *Nature Communications* 5:3977. https://doi.org/10.1038/ncomms4977
[19] Jiang W, Bikard D, Cox D, et al. (2013) RNA-guided editing of bacterial genomes using CRISPR-Cas systems. *Nature Biotechnology* 31:233-239. https://doi.org/10.1038/nbt.2508
[20] Joung JK, Sander JD (2013) TALENs: a widely applicable technology for targeted genome editing. *Nature Reviews Molecular Cell Biology* 14:49-55. https://doi.org/10.1038/nrm3486
[21] Urnov FD, Rebar EJ, Holmes MC, et al. (2010) Genome editing with engineered zinc finger nucleases. *Nature Reviews Genetics* 11:636-646. https://doi.org/10.1038/nrg2842
[23] Allen F, Crepaldi L, Alsinet C, et al. (2019) Predicting the mutations generated by repair of Cas9-induced double-strand breaks. *Nature Biotechnology* 37:64-72. https://doi.org/10.1038/nbt.4317
[24] Klompe SE, Vo PLH, Halpin-Healy TS, et al. (2019) Transposon-encoded CRISPR–Cas systems direct RNA-guided DNA integration. *Nature* 571:219-225. https://doi.org/10.1038/s41586-019-1323-z
[25] Strecker J, Ladha A, Gardner Z, et al. (2019) RNA-guided DNA insertion with CRISPR-associated transposases. *Science* 365:48-53. https://doi.org/10.1126/science.aax9181
[26] Pickar-Oliver A, Gersbach CA (2019) The next generation of CRISPR–Cas technologies and applications. *Nature Reviews Molecular Cell Biology* 20:490-507. https://doi.org/10.1038/s41580-019-0131-5
[27] Shen MW, Arbab M, Hsu JY, et al. (2018) Predictable and precise template-free CRISPR editing of pathogenic variants. *Nature* 563:646-651. https://doi.org/10.1038/s41586-018-0686-x
[28] Adli M (2018) The CRISPR tool kit for genome editing and beyond. *Nature Communications* 9:1911. https://doi.org/10.1038/s41467-018-04252-2
[29] Chen PJ, Hussmann JA, Yan J, et al. (2021) Enhanced prime editing systems by manipulating cellular determinants of editing outcomes. *Cell* 184:5635-5652.e29. https://doi.org/10.1016/j.cell.2021.09.018
[30] Gaudelli NM, Komor AC, Rees HA, et al. (2017) Programmable base editing of A•T to G•C in genomic DNA without DNA cleavage. *Nature* 551:464-471. https://doi.org/10.1038/nature24644
[31] Komor AC, Kim YB, Packer MS, et al. (2016) Programmable editing of a target base in genomic DNA without double-stranded DNA cleavage. *Nature* 533:420-424. https://doi.org/10.1038/nature17946
[32] Chen PJ, Liu DR (2023) Prime editing for precise and highly versatile genome manipulation. *Nature Reviews Genetics* 24:161-177. https://doi.org/10.1038/s41576-022-00541-1
[33] Rees HA, Liu DR (2018) Base editing: precision chemistry on the genome and transcriptome of living cells. *Nature Reviews Genetics* 19:770-788. https://doi.org/10.1038/s41576-018-0059-1
[34] Nishida K, Arazoe T, Yachie N, et al. (2016) Targeted nucleotide editing using hybrid prokaryotic and vertebrate adaptive immune systems. *Science* 353:aaf8729. https://doi.org/10.1126/science.aaf8729
[35] Gantz VM, Jasinskiene N, Tatarenkova O, et al. (2015) Highly efficient Cas9-mediated gene drive for population modification of the malaria vector mosquito Anopheles stephensi. *Proceedings of the National Academy of Sciences* 112:E6736-E6743. https://doi.org/10.1073/pnas.1521077112
[36] Esvelt KM, Smidler AL, Catteruccia F, et al. (2014) Concerning RNA-guided gene drives for the alteration of wild populations. *eLife* 3:e03401. https://doi.org/10.7554/elife.03401
[37] Oberhofer G, Ivy T, Hay BA (2019) Cleave and Rescue, a novel selfish genetic element and general strategy for gene drive. *Proceedings of the National Academy of Sciences* 116:6250-6259. https://doi.org/10.1073/pnas.1816928116
[38] Champer J, Buchman A, Akbari OS (2016) Cheating evolution: engineering gene drives to manipulate the fate of wild populations. *Nature Reviews Genetics* 17:146-159. https://doi.org/10.1038/nrg.2015.34
[39] Gantz VM, Bier E (2015) The mutagenic chain reaction: A method for converting heterozygous to homozygous mutations. *Science* 348:442-444. https://doi.org/10.1126/science.aaa5945
[40] Deredec A, Burt A, Godfray HCJ (2008) The Population Genetics of Using Homing Endonuclease Genes in Vector and Pest Management. *Genetics* 179:2013-2026. https://doi.org/10.1534/genetics.108.089037
[41] Hammond A, Pollegioni P, Persampieri T, et al. (2021) Gene-drive suppression of mosquito populations in large cages as a bridge between lab and field. *Nature Communications* 12:4589. https://doi.org/10.1038/s41467-021-24790-6
[42] Kyrou K, Hammond AM, Galizi R, et al. (2018) A CRISPR–Cas9 gene drive targeting doublesex causes complete population suppression in caged Anopheles gambiae mosquitoes. *Nature Biotechnology* 36:1062-1066. https://doi.org/10.1038/nbt.4245
[43] Carballar-Lejarazú R, Ogaugwu C, Tushar T, et al. (2020) Next-generation gene drive for population modification of the malaria vector mosquito, Anopheles gambiae. *Proceedings of the National Academy of Sciences* 117:22805-22814. https://doi.org/10.1073/pnas.2010214117
[44] Simoni A, Hammond AM, Beaghton AK, et al. (2020) A male-biased sex-distorter gene drive for the human malaria vector Anopheles gambiae. *Nature Biotechnology* 38:1054-1060. https://doi.org/10.1038/s41587-020-0508-1
[45] Grunwald HA, Gantz VM, Poplawski G, et al. (2019) Super-Mendelian inheritance mediated by CRISPR–Cas9 in the female mouse germline. *Nature* 566:105-109. https://doi.org/10.1038/s41586-019-0875-2
[47] Lin Q, Zong Y, Xue C, et al. (2020) Prime genome editing in rice and wheat. *Nature Biotechnology* 38:582-585. https://doi.org/10.1038/s41587-020-0455-x
[48] Yarnall MTN, Ioannidi EI, Schmitt-Ulms C, et al. (2023) Drag-and-drop genome insertion of large sequences without double-strand DNA cleavage using CRISPR-directed integrases. *Nature Biotechnology* 41:500-512. https://doi.org/10.1038/s41587-022-01527-4
[49] Nelson JW, Randolph PB, Shen SP, et al. (2022) Engineered pegRNAs improve prime editing efficiency. *Nature Biotechnology* 40:402-410. https://doi.org/10.1038/s41587-021-01039-7
[50] Anzalone AV, Gao XD, Podracky CJ, et al. (2022) Programmable deletion, replacement, integration and inversion of large DNA sequences with twin prime editing. *Nature Biotechnology* 40:731-740. https://doi.org/10.1038/s41587-021-01133-w
[51] Jiang YY, Chai YP, Lu MH, et al. (2020) Prime editing efficiently generates W542L and S621I double mutations in two ALS genes in maize. *Genome Biology* 21:257. https://doi.org/10.1186/s13059-020-02170-5
[52] Xu R, Li J, Liu X, et al. (2020) Development of Plant Prime-Editing Systems for Precise Genome Editing. *Plant Communications* 1:100043. https://doi.org/10.1016/j.xplc.2020.100043
[53] Pelletier JF, Sun L, Wise KS, et al. (2021) Genetic requirements for cell division in a genomically minimal cell. *Cell* 184:2430-2440.e16. https://doi.org/10.1016/j.cell.2021.03.008
[54] Fredens J, Wang K, de la Torre D, et al. (2019) Total synthesis of Escherichia coli with a recoded genome. *Nature* 569:514-518. https://doi.org/10.1038/s41586-019-1192-5
[55] Breuer M, Earnest EE, Merryman C, et al. (2019) Essential metabolism for a minimal cell. *eLife* 8:e36842. https://doi.org/10.7554/elife.36842
[56] Richardson SM, Mitchell LA, Stracquadanio G, et al. (2017) Design of a synthetic yeast genome. *Science* 355:1040-1044. https://doi.org/10.1126/science.aaf4557
[58] Gibson DG, Benders GA, Andrews-Pfannkoch C, et al. (2008) Complete Chemical Synthesis, Assembly, and Cloning of a Mycoplasma genitalium Genome. *Science* 319:1215-1220. https://doi.org/10.1126/science.1151721
[59] Lartigue C, Glass JI, Alperovich N, et al. (2007) Genome Transplantation in Bacteria: Changing One Species to Another. *Science* 317:632-638. https://doi.org/10.1126/science.1144622
[60] Venetz JE, Del Medico L, Wölfle A, et al. (2019) Chemical synthesis rewriting of a bacterial genome to achieve design flexibility and biological functionality. *Proceedings of the National Academy of Sciences* 116:8070-8079. https://doi.org/10.1073/pnas.1818259116
[61] Ostrov N, Landon M, Guell M, et al. (2016) Design, synthesis, and testing toward a 57-codon genome. *Science* 353:819-822. https://doi.org/10.1126/science.aaf3639
[64] Beaghton AK, Hammond A, Nolan T, et al. (2019) Gene drive for population genetic control: non-functional resistance and parental effects. *Proceedings of the Royal Society B: Biological Sciences* 286:20191586. https://doi.org/10.1098/rspb.2019.1586
[65] Oberhofer G, Ivy T, Hay BA (2018) Behavior of homing endonuclease gene drives targeting genes required for viability or female fertility with multiplexed guide RNAs. *Proceedings of the National Academy of Sciences* 115:E9343-E9352. https://doi.org/10.1073/pnas.1805278115
[66] Champer J, Reeves R, Oh SY, et al. (2017) Novel CRISPR/Cas9 gene drive constructs reveal insights into mechanisms of resistance allele formation and drive efficiency in genetically diverse populations. *PLOS Genetics* 13:e1006796. https://doi.org/10.1371/journal.pgen.1006796
[67] Unckless RL, Clark AG, Messer PW (2017) Evolution of Resistance Against CRISPR/Cas9 Gene Drive. *Genetics* 205:827-841. https://doi.org/10.1534/genetics.116.197285
[68] Noble C, Olejarz J, Esvelt KM, et al. (2017) Evolutionary dynamics of CRISPR gene drives. *Science Advances* 3:e1601964. https://doi.org/10.1126/sciadv.1601964
[70] Champer J, Liu J, Oh SY, et al. (2018) Reducing resistance allele formation in CRISPR gene drive. *Proceedings of the National Academy of Sciences* 115:5522-5527. https://doi.org/10.1073/pnas.1720354115
[71] Concordet JP, Haeussler M (2018) CRISPOR: intuitive guide selection for CRISPR/Cas9 genome editing experiments and screens. *Nucleic Acids Research* 46:W242-W245. https://doi.org/10.1093/nar/gky354
[72] Doench JG, Fusi N, Sullender M, et al. (2016) Optimized sgRNA design to maximize activity and minimize off-target effects of CRISPR-Cas9. *Nature Biotechnology* 34:184-191. https://doi.org/10.1038/nbt.3437
[73] Tsai SQ, Zheng Z, Nguyen NT, et al. (2015) GUIDE-seq enables genome-wide profiling of off-target cleavage by CRISPR-Cas nucleases. *Nature Biotechnology* 33:187-197. https://doi.org/10.1038/nbt.3117
[74] Kim D, Bae S, Park J, et al. (2015) Digenome-seq: genome-wide profiling of CRISPR-Cas9 off-target effects in human cells. *Nature Methods* 12:237-243. https://doi.org/10.1038/nmeth.3284
[75] Jin S, Zong Y, Gao Q, et al. (2019) Cytosine, but not adenine, base editors induce genome-wide off-target mutations in rice. *Science* 364:292-295. https://doi.org/10.1126/science.aaw7166
[77] Meyers RM, Bryan JG, McFarland JM, et al. (2017) Computational correction of copy number effect improves specificity of CRISPR–Cas9 essentiality screens in cancer cells. *Nature Genetics* 49:1779-1784. https://doi.org/10.1038/ng.3984
[79] Fu Y, Foden JA, Khayter C, et al. (2013) High-frequency off-target mutagenesis induced by CRISPR-Cas nucleases in human cells. *Nature Biotechnology* 31:822-826. https://doi.org/10.1038/nbt.2623
[80] Hsu PD, Scott DA, Weinstein JA, et al. (2013) DNA targeting specificity of RNA-guided Cas9 nucleases. *Nature Biotechnology* 31:827-832. https://doi.org/10.1038/nbt.2647
[81] Leibowitz ML, Papathanasiou S, Doerfler PA, et al. (2021) Chromothripsis as an on-target consequence of CRISPR–Cas9 genome editing. *Nature Genetics* 53:895-905. https://doi.org/10.1038/s41588-021-00838-7
[82] Alanis-Lobato G, Zohren J, McCarthy A, et al. (2021) Frequent loss of heterozygosity in CRISPR-Cas9–edited early human embryos. *Proceedings of the National Academy of Sciences* 118:e2004832117. https://doi.org/10.1073/pnas.2004832117
[83] Zuccaro MV, Xu J, Mitchell C, et al. (2020) Allele-Specific Chromosome Removal after Cas9 Cleavage in Human Embryos. *Cell* 183:1650-1664.e15. https://doi.org/10.1016/j.cell.2020.10.025
[84] Champer J, Chung J, Lee YL, et al. (2019) Molecular safeguarding of CRISPR gene drive experiments. *eLife* 8:e41439. https://doi.org/10.7554/elife.41439
[85] North AR, Burt A, Godfray HCJ (2019) Modelling the potential of genetic control of malaria mosquitoes at national scale. *BMC Biology* 17:26. https://doi.org/10.1186/s12915-019-0645-5
[86] Rode NO, Estoup A, Bourguet D, et al. (2019) Population management using gene drive: molecular design, models of spread dynamics and assessment of ecological risks. *Conservation Genetics* 20:671-690. https://doi.org/10.1007/s10592-019-01165-5
[87] Noble C, Adlam B, Church GM, et al. (2018) Current CRISPR gene drive systems are likely to be highly invasive in wild populations. *eLife* 7:e33423. https://doi.org/10.7554/elife.33423
[89] North A, Burt A, Godfray HCJ (2013) Modelling the spatial spread of a homing endonuclease gene in a mosquito population. *Journal of Applied Ecology* 50:1216-1225. https://doi.org/10.1111/1365-2664.12133
[90] Connolly JB, Mumford JD, Fuchs S, et al. (2021) Systematic identification of plausible pathways to potential harm via problem formulation for investigational releases of a population suppression gene drive to control the human malaria vector Anopheles gambiae in West Africa. *Malaria Journal* 20:170. https://doi.org/10.1186/s12936-021-03674-6
[91] Gao C (2021) Genome engineering for crop improvement and future agriculture. *Cell* 184:1621-1635. https://doi.org/10.1016/j.cell.2021.01.005
[92] Legros M, Marshall JM, Macfadyen S, et al. (2021) Gene drive strategies of pest control in agricultural systems: Challenges and opportunities. *Evolutionary Applications* 14:2162-2178. https://doi.org/10.1111/eva.13285
[93] Maher MF, Nasti RA, Vollbrecht M, et al. (2020) Plant gene editing through de novo induction of meristems. *Nature Biotechnology* 38:84-89. https://doi.org/10.1038/s41587-019-0337-2
[94] Debernardi JM, Tricoli DM, Ercoli MF, et al. (2020) A GRF–GIF chimeric protein improves the regeneration efficiency of transgenic plants. *Nature Biotechnology* 38:1274-1279. https://doi.org/10.1038/s41587-020-0703-0
[95] Charrier A, Vergne E, Dousset N, et al. (2019) Efficient Targeted Mutagenesis in Apple and First Time Edition of Pear Using the CRISPR-Cas9 System. *Frontiers in Plant Science* 10:40. https://doi.org/10.3389/fpls.2019.00040
[96] Tripathi JN, Ntui VO, Ron M, et al. (2019) CRISPR/Cas9 editing of endogenous banana streak virus in the B genome of Musa spp. overcomes a major challenge in banana breeding. *Communications Biology* 2:46. https://doi.org/10.1038/s42003-019-0288-7
[97] Andersson M, Turesson H, Nicolia A, et al. (2017) Efficient targeted multiallelic mutagenesis in tetraploid potato (Solanum tuberosum) by transient CRISPR-Cas9 expression in protoplasts. *Plant Cell Reports* 36:117-128. https://doi.org/10.1007/s00299-016-2062-3
[98] Odipio J, Alicai T, Ingelbrecht I, et al. (2017) Efficient CRISPR/Cas9 Genome Editing of Phytoene desaturase in Cassava. *Frontiers in Plant Science* 8:1780. https://doi.org/10.3389/fpls.2017.01780
[99] Liang Z, Chen K, Li T, et al. (2017) Efficient DNA-free genome editing of bread wheat using CRISPR/Cas9 ribonucleoprotein complexes. *Nature Communications* 8:14261. https://doi.org/10.1038/ncomms14261
[100] Scintilla S, Salvagnin U, Giacomelli L, et al. (2022) Regeneration of non-chimeric plants from DNA-free edited grapevine protoplasts. *Frontiers in Plant Science* 13:1078931. https://doi.org/10.3389/fpls.2022.1078931
[101] Malnoy M, Viola R, Jung MH, et al. (2016) DNA-Free Genetically Edited Grapevine and Apple Protoplast Using CRISPR/Cas9 Ribonucleoproteins. *Frontiers in Plant Science* 7:1904. https://doi.org/10.3389/fpls.2016.01904
[102] Nakajima I, Ban Y, Azuma A, et al. (2017) CRISPR/Cas9-mediated targeted mutagenesis in grape. *PLOS ONE* 12:e0177966. https://doi.org/10.1371/journal.pone.0177966
[103] Ren C, Liu X, Zhang Z, et al. (2016) CRISPR/Cas9-mediated efficient targeted mutagenesis in Chardonnay (Vitis vinifera L.). *Scientific Reports* 6:32289. https://doi.org/10.1038/srep32289
[105] Martinelli L, Bragagna P, Poletti V, et al. (1993) Somatic embryogenesis from leaf- and petiole-derived callus of Vitis rupestris. *Plant Cell Reports* 12:207-210. https://doi.org/10.1007/bf00237055
[106] Erwood S, Bily TMI, Lequyer J, et al. (2022) Saturation variant interpretation using CRISPR prime editing. *Nature Biotechnology* 40:885-895. https://doi.org/10.1038/s41587-021-01201-1
[107] Findlay GM, Daza RM, Martin B, et al. (2018) Accurate classification of BRCA1 variants with saturation genome editing. *Nature* 562:217-222. https://doi.org/10.1038/s41586-018-0461-z
[108] Shalem O, Sanjana NE, Hartenian E, et al. (2014) Genome-Scale CRISPR-Cas9 Knockout Screening in Human Cells. *Science* 343:84-87. https://doi.org/10.1126/science.1247005
[109] Wang T, Wei JJ, Sabatini DM, et al. (2014) Genetic Screens in Human Cells Using the CRISPR-Cas9 System. *Science* 343:80-84. https://doi.org/10.1126/science.1246981
[110] Koike-Yusa H, Li Y, Tan EP, et al. (2014) Genome-wide recessive genetic screening in mammalian cells with a lentiviral CRISPR-guide RNA library. *Nature Biotechnology* 32:267-273. https://doi.org/10.1038/nbt.2800
[111] Hanna RE, Hegde M, Fagre CR, et al. (2021) Massively parallel assessment of human variants with base editor screens. *Cell* 184:1064-1080.e20. https://doi.org/10.1016/j.cell.2021.01.012
[112] Behan FM, Iorio F, Picco G, et al. (2019) Prioritization of cancer therapeutic targets using CRISPR–Cas9 screens. *Nature* 568:511-516. https://doi.org/10.1038/s41586-019-1103-9
[113] Tsherniak A, Vazquez F, Montgomery PG, et al. (2017) Defining a Cancer Dependency Map. *Cell* 170:564-576.e16. https://doi.org/10.1016/j.cell.2017.06.010
[114] Hart T, Chandrashekhar M, Aregger M, et al. (2015) High-Resolution CRISPR Screens Reveal Fitness Genes and Genotype-Specific Cancer Liabilities. *Cell* 163:1515-1526. https://doi.org/10.1016/j.cell.2015.11.015
[115] Bae S, Park J, Kim JS (2014) Cas-OFFinder: a fast and versatile algorithm that searches for potential off-target sites of Cas9 RNA-guided endonucleases. *Bioinformatics* 30:1473-1475. https://doi.org/10.1093/bioinformatics/btu048
[116] Brinkman EK, Chen T, Amendola M, et al. (2014) Easy quantitative assessment of genome editing by sequence trace decomposition. *Nucleic Acids Research* 42:e168. https://doi.org/10.1093/nar/gku936
[120] Conant D, Hsiau T, Rossi N, et al. (2022) Inference of CRISPR Edits from Sanger Trace Data. *The CRISPR Journal* 5:123-130. https://doi.org/10.1089/crispr.2021.0113
[121] Labun K, Montague TG, Krause M, et al. (2019) CHOPCHOP v3: expanding the CRISPR web toolbox beyond genome editing. *Nucleic Acids Research* 47:W171-W174. https://doi.org/10.1093/nar/gkz365
[122] Newby GA, Yen JS, Woodard KJ, et al. (2021) Base editing of haematopoietic stem cells rescues sickle cell disease in mice. *Nature* 595:295-302. https://doi.org/10.1038/s41586-021-03609-w
[123] Musunuru K, Chadwick AC, Mizoguchi T, et al. (2021) In vivo CRISPR base editing of PCSK9 durably lowers cholesterol in primates. *Nature* 593:429-434. https://doi.org/10.1038/s41586-021-03534-y
[124] Lu Y, Xue J, Deng T, et al. (2020) Safety and feasibility of CRISPR-edited T cells in patients with refractory non-small-cell lung cancer. *Nature Medicine* 26:732-740. https://doi.org/10.1038/s41591-020-0840-5
[125] Raban R, Marshall JM, Hay BA, et al. (2023) Manipulating the Destiny of Wild Populations Using CRISPR. *Annual Review of Genetics* 57:361-390. https://doi.org/10.1146/annurev-genet-031623-105059
[126] Li M, Yang T, Kandul NP, et al. (2020) Development of a confinable gene drive system in the human disease vector Aedes aegypti. *eLife* 9:e51701. https://doi.org/10.7554/elife.51701
[127] Buchman A, Gamez S, Li M, et al. (2019) Engineered resistance to Zika virus in transgenic Aedes aegypti expressing a polycistronic cluster of synthetic small RNAs. *Proceedings of the National Academy of Sciences* 116:3656-3661. https://doi.org/10.1073/pnas.1810771116
[128] Galizi R, Hammond A, Kyrou K, et al. (2016) A CRISPR-Cas9 sex-ratio distortion system for genetic control. *Scientific Reports* 6:31139. https://doi.org/10.1038/srep31139
[129] Rees-Garbutt J, Chalkley O, Landon S, et al. (2020) Designing minimal genomes using whole-cell models. *Nature Communications* 11:836. https://doi.org/10.1038/s41467-020-14545-0
[130] Adamala KP, Martin-Alarcon DA, Guthrie-Honea KR, et al. (2017) Engineering genetic circuit interactions within and between synthetic minimal cells. *Nature Chemistry* 9:431-439. https://doi.org/10.1038/nchem.2644
[132] Svitashev S, Schwartz C, Lenderts B, et al. (2016) Genome editing in maize directed by CRISPR–Cas9 ribonucleoprotein complexes. *Nature Communications* 7:13274. https://doi.org/10.1038/ncomms13274
[133] Lowe K, Wu E, Wang N, et al. (2016) Morphogenic Regulators Baby boom and Wuschel Improve Monocot Transformation. *The Plant Cell* 28:1998-2015. https://doi.org/10.1105/tpc.16.00124
[134] Kuruma Y, Stano P, Ueda T, et al. (2009) A synthetic biology approach to the construction of membrane proteins in semi-synthetic minimal cells. *Biochimica et Biophysica Acta (BBA) - Biomembranes* 1788:567-574. https://doi.org/10.1016/j.bbamem.2008.10.017
[135] Noireaux V, Bar-Ziv R, Libchaber A (2003) Principles of cell-free genetic circuit assembly. *Proceedings of the National Academy of Sciences* 100:12672-12677. https://doi.org/10.1073/pnas.2135496100
[136] Kosicki M, Tomberg K, Bradley A (2018) Repair of double-strand breaks induced by CRISPR–Cas9 leads to large deletions and complex rearrangements. *Nature Biotechnology* 36:765-771. https://doi.org/10.1038/nbt.4192
