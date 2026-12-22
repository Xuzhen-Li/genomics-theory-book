# 第 32 章 定殖、范围扩张与集合种群

**地位：等位基因冲浪与范围扩张部分验证（理论和模拟已表明 [2, 4, 6, 19]；在自然基因组中相对于选择的权重仍处于活跃研究并存在争议 [63, 74]；现代证据 [12, 13, 15, 17, 19]）；集合种群理论部分验证（现代证据 [42, 43, 44, 46, 47]）；自交亲和定殖的 Baker 定律部分验证（现代证据 [32, 50, 52, 53]）。**

本仓库相关条目：[allele-surfing-range-expansion](../../theories/allele-surfing-range-expansion/THEORY.md)、[metapopulation](../../theories/metapopulation/THEORY.md)、[baker-law](../../theories/baker-law/THEORY.md)、[wade-mccauley-extinction-recolonization](../../theories/wade-mccauley-extinction-recolonization/THEORY.md)。

## 32.1 内容与历史

### 32.1.1 理论的陈述

定殖遗传学追问：当群体由一个或少数繁殖体建立，随后扩散到空置或新近适宜的生境时，多样性、负荷与交配系统会发生什么变化 [1, 20, 21]。范围扩张遗传学解释了推进前沿上的连续奠基事件如何降低多样性、使中性或有害等位基因冲浪至高频率，并积累扩张负荷 [2, 4, 6, 10]。在波前上，最先占据新领地的少数先锋个体对后代贡献不成比例，因此它们携带的突变即使没有适合度优势也可以频率上升 [2, 4, 18]。当这些冲浪变异有害时，新定殖领地的平均适合度可以下降，并在扩张停止后仍保持低迷 [6, 19, 62]。

集合种群理论将一个物种视为破碎化生境中的局域群体，其区域存续取决于局域灭绝与空斑块再定殖之间的平衡 [3, 5]。其遗传学形式追问灭绝与再定殖如何改变分化与多样性，并区分迁移者库定殖（奠基者来自多个源斑块）与繁殖体库定殖（奠基者来自一个或少数斑块）[31, 40, 41]。Baker 定律提出，在由一个或少数繁殖体进行长距离扩散后，自交亲和生物比自交不亲和或专性异交近缘种更容易建立繁殖群体 [1]。后来的综述将该定律重新表述为：在配偶受限条件下，单亲繁殖能力得到富集 [32, 50]。

空间分选把增强扩散的表型组装到扩张边缘，因为扩散最快的个体在前沿相遇并交配，这一过程甚至可以独立于存活或繁殖力优势 [114]。当适应在环境变化后阻止灭绝，且群体足够大时，就会发生进化拯救 [117]。分布边界理论追问扩张为何停止，并援引竞争排斥、Allee 效应、基因淹没以及边缘进化的限制 [26, 27, 28]。

### 32.1.2 历史与关键论文

1955 年，Baker 提出了后来被称为 Baker 定律的原则 [1]。1969 年，Levins 提出了异质生境中局域灭绝与定殖的斑块占据模型 [5]。1975 年，Nei、Maruyama 和 Chakraborty 分析了瓶颈如何降低遗传变异性 [20]。1988 年，Wade 和 McCauley 表明，灭绝与再定殖可以依据奠基者数量以及迁移者库对比繁殖体库定殖而提高或降低分化 [40]；McCauley 随后综述了伴随发生的、储存在群体阵列中的多样性丧失 [41]。1997 年，Kirkpatrick 和 Barton 模拟了物种分布区的进化，Whitlock 和 Barton 则表明，伴随灭绝与定殖的细分通常会降低有效群体大小 [26, 29]。1998 年，Hanski 综合了集合种群动态，将斑块面积、隔离度与局域更替同存续联系起来 [3]；Pannell 和 Barrett 则把 Baker 定律重新讨论为集合种群中的繁殖保障 [48]。

范围扩张遗传学源于扩张前沿上中性突变的前向模拟 [2]、二维踏脚石模型中等位基因冲浪的形式化分析 [4]，以及表明有害突变会积累为扩张负荷的模拟 [6]。Hallatschek 及其同事提供了冲浪的首次实验证据，Hallatschek 和 Nelson 随后对基因冲浪作了理论处理 [16, 17, 18]。全球人类数据将杂合度随离非洲距离的下降与连续奠基效应联系起来 [7, 8]，该效应随后在溯祖模型 [9] 和解析模型 [10] 中得以形式化。2012 年，Cheptou 论证比较数据尚未确立自交与定殖能力之间的普遍关联 [49]。2015 年，Pannell 质疑了 Baker 定律的普适性 [32]，而 Peischl 和 Excoffier 表明隐性现存变异可以通过纯合度上升产生扩张负荷 [19]。其后在人类、植物、鲑鱼、微生物和 *Daphnia* 中的基因组研究检验了这些预测 [13, 46, 64, 66, 75]。

## 32.2 预测

### 32.2.1 奠基者效应与多样性的逐步丧失

群体瓶颈会降低遗传变异性 [20]，而范围扩张通过接续的奠基事件使这种丧失不断叠加 [10]。在一维离散群体模型中，连续的奠基事件起到空间类比作用，相当于有效奠基者数 ke 的随机交配群体中的遗传漂变，每新建立一个亚群体就会使平均中性杂合度按因子 1 − 1/(2ke) 降低，在连续分布群体中也得到类似的解析结果 [10]。有效奠基者数概括了每次奠基事件对前一亚群体的抽样强度，即使新亚群体随后增大，它仍可以保持很小 [10, 12]。

包含连锁位点的溯祖连续奠基模拟预测，随着距起源地距离增加，杂合度下降、连锁不平衡上升，且祖先等位基因频率谱斜率降低 [9]。分支过程模型表明，空间梯度反映了亚群体间的差异漂变，并估计出一个在模拟中对亚群体间迁移保持稳健的净平均有效奠基者大小 [12]。全基因组模拟进一步预测，冲浪会留下局域多样性低谷；在计入扩张开始以来丧失的多样性之后，这些低谷的密度和平均宽度可以对给定重组率作出预测 [72]。邻近迁移可以恢复部分多样性，而向已被近缘群体占据的领地扩张则产生近乎相反的趋势 [9]。距离隔离和平衡态边界效应也可以产生地理结构，因此连续奠基推断仍是需要对照这些替代解释加以检验的假说 [7, 73]。

![图 32.5](../figures/ch32/fig32_5_serial_founder_colonisation_diversity_loss.png)

**图 32.5. 分布区扩张中的连续奠基者事件：遗传多样性的逐步丧失。** (a) 从起源群体出发的逐步定殖与抽样过程 [7, 10, 15]。每一次定殖都经历奠基者瓶颈，只从上一站群体中抽取部分等位基因，导致稀有等位基因逐级丢失；同时扩张前沿的个别等位基因可借“等位基因冲浪”随机飙升至高频（定殖地 2 → 扩张前沿）[2, 4, 16]。(b) 随距起源地地理距离变化的基因组特征 [6, 7, 10, 13]。期望杂合度（H_e）与等位基因丰富度随距离呈阶梯式下降（左），而成对遗传分化（F_ST）与分布边缘的扩张负荷随距离持续升高（右）。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[2, 4, 6, 7, 10, 13, 15, 16]。

### 32.2.2 扩张前沿上的等位基因冲浪

模拟表明，出现在前沿附近的突变能够随前沿一同冲浪——即基因冲浪 [4, 18]——从而产生比静止群体大得多且分布广得多的突变群体 [2, 4]。在低密度边缘，漂变很强，成功先锋的后代填满新占据的空间，因此由这些先锋携带的突变即使是中性的也可以达到高频率 [2, 18]。在二维踏脚石模型中，冲浪提高了扩张群体的进化速率 [4]。空间显式模型进一步预测了陡峭的等位基因频率梯度、低多样性扇区，以及局域基因向入侵基因组的大规模渐渗 [15, 16]。

当有利变异与有害变异共分离时，模拟预测有害突变会在前沿稳步积累——形成一种扩张负荷，在新定殖领地中使平均适合度降低并持续数千代 [6]。较小的局域群体大小和反复的奠基事件削弱了选择，因此轻度有害等位基因可以上升，并在分布区填满后仍保持常见 [6, 62]。在硬选择下，即使没有环境变异，扩张负荷也可以减缓扩张并限制物种分布区，而重组会改变前沿平均适合度是否达到平衡 [62]。对于隐性现存变异，模拟预测前沿的适合度下降更快，并且即使每个个体的平均有害突变数几乎保持恒定，沿扩张轴线的有害纯合度仍会上升 [19]。冲浪并不改变衍生等位基因的总数，但会沿扩张轴线提高衍生等位基因的纯合度 [63]。关于环境驱动分布区移动的基于个体模拟发现，最快的移动在每代适合度损失上最强，而中等移动速度在每地理距离适合度损失上最强 [71]。空间分选预测一种互补的表型格局：增强扩散的性状在扩张边缘积累，前沿快速扩散者之间的选型交配会在相继世代中提高扩散速率 [114]。冲浪与空间分选提出不同主张，前者关乎等位基因频率，后者关乎扩散表型 [4, 114]。

![图 32.1](../figures/ch32/fig32_1_allele_surfing_expansion_load.png)

**图 32.1. 沿空间范围扩张的等位基因冲浪与扩张负荷。** 子图 (a) 展示了一维亚群体链上出现于推进前沿与前沿后方的中性和轻度有害突变在模拟结束时的频率，展示了前沿起源突变如何在新定殖领地中冲浪至高频率。子图 (b) 绘制了分布区核心、中部和边缘的有害等位基因负荷，将扩张范围中的扩张负荷与静止群体进行对比。 本书绘制的示意图（图中文字为英文）；由 [`scripts/ch32_colonisation_figures.py`](../scripts/ch32_colonisation_figures.py) 生成。
数据来源：概念与模拟框架据 [2, 4, 6]。

### 32.2.3 集合种群中灭绝与定殖的平衡

在 Levins 模型中，区域存续要求空斑块的定殖率 c 超过局域灭绝率 e，从而在平衡状态下留下比例为 p* = 1 − e/c 的占据斑块和比例为 e/c 的未占据适宜生境 [5]。空间现实模型预测，存续取决于斑块面积、连通性以及灭绝—定殖阈值 [3]。集合种群的溯祖理论在 [30] 中有所论述（见第 5 章）。一个包含灭绝与定殖的群体细分一般模型发现，细分的通常效应是相对于同等资源上的随机交配群体降低有效群体大小（Ne）[29]。在有限岛屿集合种群中，更替可以依据定殖模式提高或降低 FST，而反复的灭绝与再定殖预计总会通过缩短平均溯祖时间来降低亚群体内多样性 πS 和全物种多样性 πT [31]。由于 πS 会被更替降低，它不能用作 θ 的无偏估计 [31]。

Wade 和 McCauley 形式化了迁移者库对比繁殖体库定殖 [40]。在迁移者库下，空斑块的定殖者来自已占据斑块的混合样本；在繁殖体库下，定殖者来自一个或少数源斑块 [40, 41]。灭绝与再定殖是提高还是降低分化，取决于奠基者数 K 相对于 2Nm 的大小，且遗传效应对灭绝率相对不敏感 [40]。灭绝与再定殖也可以降低储存在群体阵列中的遗传多样性，具体取决于群体形成方式 [41]。集合种群更替还选择自交能力，当斑块占据率低时这一优势最大，而多年生生活史和种子休眠会减弱该优势 [48]。

暴露于通常致死盐浓度的酵母群体可以通过进化得到拯救，恢复可在 25 代内发生，并且存在一个群体大小阈值，低于该阈值拯救失败 [117]。因此局域拯救与再定殖相互耦合：下降过深的斑块可能在适应恢复增长之前灭绝，而空斑块只有在已占据斑块仍能输出迁移者时才能被再定殖 [3, 5, 117]。保护遗传学综合把群体大小、遗传多样性、表现和存活力联系起来，但其本身并不构成基因组更替检验 [118]。占据率应随斑块面积和连通性变化，分化应取决于定殖模式，而当更替反复发生时斑块内多样性应下降 [3, 31, 40]。
![图 32.2](../figures/ch32/fig32_2_patch_occupancy_metapopulation.png)

**图 32.2. 集合种群中的斑块占据动态。** 子图 (a) 绘制了 Levins 斑块占据平衡（p* = 1 − e/c）随灭绝与定殖比值（e/c）的变化，展示了存续阈值 e/c = 1——高于该阈值时，尽管适宜生境斑块仍然存在，集合种群仍会崩溃。子图 (b) 描绘了斑块面积和连通性各异的斑块网络，其中包含已占据斑块、空适宜斑块、局域灭绝事件和再定殖路径。 本书绘制的示意图（图中文字为英文）；由 [`scripts/ch32_colonisation_figures.py`](../scripts/ch32_colonisation_figures.py) 生成。
数据来源：[3, 5]。

## 32.3 支持证据

### 32.3.1 杂合度随离非洲距离下降

全球人类遗传变异格局与关键的连续奠基预测相符 [7, 8, 9]。地理因素能够预测人类的中性遗传多样性 [8]，FST 随地理距离线性上升（主要偏离可由混合或极端隔离解释），而全球杂合度最能由非洲起源解释，这与单一起源的连续奠基模拟一致 [7]。包含连锁位点的溯祖连续奠基模拟即使在存在邻近迁移和有限古人类混合的情况下，也能从东非出发重现这些格局，而向先前存在的古人类群体扩张则产生近乎相反的趋势 [9]。一个包含来自 26 个群体的 2,504 名个体、超过 8,800 万个变异的公开人类基准，提供了可重新测量这类梯度的全基因组数据 [106]。

对 15 名非裔美国人和 20 名欧裔美国人个体的外显子重测序发现，非裔美国人在所有功能类别上都具有更高的杂合度，但欧裔美国人具有更多的衍生且可能有害的纯合子，以及更高比例的群体特异性非同义变异（55.4% 对比 47.0%，P < 2.3 × 10⁻³⁷）和可能有害变异（15.9% 对比 12.1%，P < 3.3 × 10⁻¹¹）；模拟分析认为，这很可能源于走出非洲迁移时期的一次瓶颈 [14]。跨 7 个不同人类群体的空间显式模拟和基因组数据表明，非洲内部的保守位点受到强烈的纯化选择，而在走出非洲的扩张过程中，大多数预测为有害的等位基因如同中性般进化，从而使距撒哈拉以南非洲的距离能够预测突变负荷 [13]。人类基因组数据还显示隐性突变负荷随离非洲距离增加而上升，并被解释为很可能在该次扩张中形成的扩张负荷 [63]。这些结果支持连续奠基效应和负荷梯度，同时仍未解决该梯度有多少属于扩张负荷、有多少属于走出非洲瓶颈 [13, 14, 63]。

### 32.3.2 细菌和酵母菌落实验中的冲浪

扩张中的微生物菌落为等位基因冲浪提供了直接的实验证据 [16, 17]。最初充分混合的两种荧光标记 *Escherichia coli* 菌株群体在菌落扩张过程中会形成边界呈分形、轮廓清晰的扇区状区域，表明即使在大群体中，遗传漂变也能剧烈重塑基因库 [17]。菌落扇区形成源于前沿狭窄先锋带中的随机波动，而 *Escherichia coli* 与酵母（*Saccharomyces cerevisiae*）菌落之间的比较提示，大规模遗传扇区形成是一种普遍现象，可能为过去的范围扩张提供可检测的足迹 [17]。一篇综合评述指出，这些结果为冲浪提供了首次实验证据，易于在计算机模拟中重现，跨越尖锐的扇区边界会提高全局遗传分化，并且应当适用于许多高等生物 [16]。从现存适应性变异出发，范围扩张比空间均匀扩张产生更大的平均适合度上升，因为冲浪的有利突变会产生软选择性清除 [77]。相对于充分摇匀的液体培养，微生物菌落中高频突变更为富集，因为较晚出现的突变会在范围扩张边缘冲浪 [78]。在琼脂平板上扩张 1650 代的增变细菌积累了有害突变并丧失适合度，而同样菌株在充分混合环境中则不然；平均适合度效应为 −0.38% [64]。
### 32.3.3 入侵基因组学：入侵者中的瓶颈与混合

在 80 个动物、植物和真菌物种中，引入群体相对于源群体表现出核等位基因丰富度和杂合度的显著丧失，大幅增加则十分罕见 [21]。多次引入与更高的多样性相关，且等位基因变异在约 100 年的时间尺度上似乎有所增加，提示基因流带来了长期补充 [21]。广义数量性状变异很少下降，尽管缺乏加性方差的比较，而 *Hypericum canariense* 的入侵说明，多样性降低的群体仍可能快速进化 [21]。入侵的遗传悖论——即经历瓶颈的群体依然繁盛并产生适应——在中性多样性低而生态相关性状变异依然高的情况下有时是虚假的，尽管真正的悖论确实存在 [22]。分化谱系间的混合可能促进定殖，但针对混合个体的选择可能降低适合度 [23]，而 *Verbascum thapsus* 的多次引入可能作为“适应不良镶嵌”持续存在 [21]。

在北美，历史证据表明入侵物种千屈菜（*Lythrum salicaria*）向安大略的北迁相对较近（<100 年），跨越纬度梯度 10°（约 1000 公里）；较早开花使北方群体相对于南方群体的适合度在北方位点最高提高达 37 倍（2010 年为 183 对比 5 个果实）[24]。在实验中，被允许在新环境中进化的重复群体规模达到不进化群体的三倍，且扩张速度快 46% [25]。澳大利亚蔗蟾入侵前沿的年推进速率自蟾蜍于 70 年前到达以来已增加约五倍，且前沿个体的腿长于长期定居群体中的个体 [113]。经过 10 代后，受到空间分选的 *Callosobruchus maculatus* 入侵比抑制空间分选的入侵多扩散 8.9%，且扩散变异性高出 41 倍 [115]。在 *Tribolium castaneum* 中，当性状在扩张边缘进化时，平均扩张速度和速度的随机变异都会增加 [116]。

## 32.4 反面证据与难点

### 32.4.1 扩张负荷与边缘适应

尽管模拟表明低密度前沿会出现等位基因冲浪与扩张负荷 [6, 19]，但它们在自然基因组中相对于自然选择的权重仍存在争议 [63, 74]。记录前沿和边缘负荷积累的研究支持扩张负荷 [64, 66, 67, 69]。在 *Arabidopsis lyrata* 的北美分布区（包括冰期后扩张边缘），基因间多样性向分布边缘下降，外显子突变负荷信号增强；基因组负荷与植株表现下降以及估计的群体增长率降低相关 [66]。在 *Mercurialis annua* 中，17,648 个基因上 578,125 个 SNP 的多态性表明，分布前沿群体积累了轻度至强烈有害突变，且这些突变在前沿有更多呈纯合状态 [67]。在五个同质园中对 20 个 *A. lyrata* 群体进行的杂交发现，用作表达突变负荷的杂种优势随基因组负荷、扩张距离或长期隔离而增加；群体内杂交的表现下降幅度达 80% [69]。杂种优势也随基因组负荷和升温胁迫增加，但负荷与胁迫的交互作用不显著 [70]。

已核实的批评更为狭窄。祖先生活在魁北克定殖波前的法裔加拿大人比祖先留在核心区的个体携带更多有害的新发和低频变异，并且前沿个体对欧洲人中存在的稀有极有害突变呈纯合的可能性高两倍；基于过去六至九代约 4000 条上行系谱，范围扩张对法裔加拿大人总体适合度的影响相对有限，同时可能解释魁北克新近定居地区隐性遗传病患病率较高 [65]。*Arabidopsis lyrata* ssp. *petraea* 的一个北方分布边缘群体表现出有效群体大小急剧下降，以及每个个体衍生非同义变异过量 4.9%，但群体历史模拟只预测每个个体适合度有小幅净下降，且在作者报告的比较中该边缘群体并未受损 [68]。平衡态边界效应在用多样性渐变群和 ψ 检验范围扩张时会产生很高的假阳性率 [73]。尚无已核实论文表明扩张负荷会作为普遍规律在自然基因组中被迅速清除。已核实的批评是适合度影响有限 [65]、有基因组负荷但无可检测适合度受损 [68]，以及来自分布边界的虚假扩张信号 [73]。

即使在人类中 [13, 14]，不同类别的有害变异对遗传漂变与纯化选择的响应也各不相同 [13]，而且隐性模型表明，负荷可以在不增加每个个体有害等位基因总数的情况下通过纯合度上升而增加 [19]。领先边缘的性状分化预测经常得到支持，但适合度在某些边缘及其以外仍会下降；序列数据提示若干系统的边缘群体遗传负荷增加，而原因和适合度后果通常仍不清楚 [74]。理论将分布边界与竞争排斥、Allee 效应、基因淹没以及边缘进化的限制联系起来 [27, 28]；自然分布边缘表现出更高的遗传隔离、分化和表现变异性，但缺乏丰度和适合度下降的证据 [28]。在硬选择下，扩张负荷可以促成分布边界 [62]，但边缘的基因组负荷信号本身并不能表明负荷决定了观察到的边界 [28, 68, 74]。

![图 32.3](../figures/ch32/fig32_3_core_to_margin_baker_law.png)

**图 32.3. 范围扩张的核心区至边缘基因组特征与 Baker 定律。** 子图 (a) 展示了从核心区到边缘核苷酸多样性下降以及有害与同义等位基因比值变化的预期格局。子图 (b) 比较了长距离定殖生境（如海洋岛屿或分布边缘）与源区中自交亲和与自交不亲和谱系的比例。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch32_colonisation_figures.py`](../scripts/ch32_colonisation_figures.py) 生成。
数据来源：概念预期据 [1, 6]。该示意图旨在对照公开的核心区至边缘基因组资源 [79, 66]，以及岛屿出现、分布区大小和归化的比较交配系统研究 [52, 51, 53] 加以检验。图中百分比是本书绘制的示意值，并非这些论文的数据。

![图 32.4](../figures/ch32/fig32_4_migrant_propagule_fst_front_transect.png)

**图 32.4. 定殖模式、平衡 FST 与模拟的核心区至前沿扩张样带。** 子图 (a) 绘制了 Wade 和 McCauley（1988）迁移者库对比繁殖体库的平衡 FST 随奠基者数 K 的变化，并同时给出相同亚群体大小和迁移率下的静态岛屿线以及参照线 K = 2Nm [40]。在迁移者库下，一旦 K 超过约 2Nm，平衡 FST 降至静态岛屿值以下；在繁殖体库下，FST 在所示奠基者数范围内始终高于静态岛屿值 [40]。子图 (b) 展示一条模拟的核心区至前沿样带，包括核苷酸多样性、在前沿引入的冲浪等位基因，以及每个个体的有害等位基因，用以说明推进前沿上的连续多样性丧失、等位基因冲浪与扩张负荷 [2, 4, 6, 10, 19]。本书绘制的模型与模拟（图中文字为英文），并非经验数据；由 [`scripts/fig32_4_migrant_propagule_fst_front_transect.py`](../scripts/fig32_4_migrant_propagule_fst_front_transect.py) 生成。
数据来源：Wade 和 McCauley 迁移者库与繁殖体库模型 [40]；扩张前沿过程据 [2, 4, 6, 10, 19]。所绘曲线和样带是本书的模型与单次模拟，并非自然群体的测量结果。

### 32.4.2 选择和基因流模仿连续奠基信号

将范围扩张与选择、平衡态距离隔离或避难所分化区分开来十分困难，因为这些过程各自都能产生等位基因频率的地理结构 [15, 16, 33]（见第 9、12b 和 14 章）。中性范围扩张可以产生陡峭的等位基因频率梯度、低多样性扇区以及尖锐的分化，从而模仿适应性过程或来自不同避难所的冰期后隔离 [15, 16]。因此，群体历史会混淆用于检测局部适应的分化离群值和遗传—环境关联基因组扫描 [33]。在模拟中，基于分支过程对有效奠基者大小的估计对亚群体间的迁移保持稳健 [12]。当用多样性渐变群和 ψ 检验范围扩张时，平衡态边界效应会产生很高的假阳性率 [73]。在跨越约 5,000 年的两条人类古 DNA 样带中，全基因组等位基因频率变化的很大一部分来自基因流 [101]。对 22 种广泛分布的欧洲乔木和灌木的叶绿体 DNA 分析发现，地中海地区存在遗传分化的群体，但多样性最高的群体位于中纬度，这与来自不同避难所的谱系混合一致 [82]。

### 32.4.3 集合种群模型假设斑块相同

经典集合种群模型假设生境斑块彼此离散、质量均一且局域灭绝相互独立 [5]，而在斑块面积、连通性和局域动态均存在变异的连续或空间自相关景观中，这些假设往往被违背 [3, 29]。动态集合种群的基因组研究可以支持繁殖体库更替，而无需表明每个斑块都相同 [46, 47]。Baker 定律面临类似的难点：其普适性受到质疑，因为扩散—交配模型预测高扩散能力与异交相伴，表面上的反例众多，且扩散、定居和高密度停滞阶段会随时间对性状进行不同分选 [32]。一篇批评性综述得出结论：比较数据尚未确立自交与定殖能力之间的普遍格局 [49]。

## 32.5 地位与理由

### 32.5.1 地位标签及其理由

等位基因冲浪与范围扩张评定为部分验证（在自然基因组中仍处于活跃研究；现代证据 [12, 13, 15, 17, 19]）。理论和模拟表明推进前沿会出现冲浪与扩张负荷 [2, 4, 6, 19]，微生物菌落实验观察到扩张前沿由漂变驱动的扇区形成 [17]，*Arabidopsis thaliana* 数据提示美洲的奠基者效应大于欧洲 [12]，并且结合人类基因组的模拟提示，在走出非洲的扩张过程中大多数预测为有害的突变如同中性般进化 [13]，但它们在自然基因组中相对于选择的权重仍存在争议 [63, 74]。植物研究记录了朝向边缘和前沿的负荷积累 [66, 67, 69]，而另一些研究则发现适合度影响有限，或有基因组负荷但无可检测适合度受损 [65, 68]。

集合种群理论评定为部分验证（现代证据 [42, 43, 44, 46, 47]）：生态学研究支持斑块占据更替 [3, 5]，而关于 Ne、多样性和 FST 的遗传学预测强烈依赖于定殖模式与群体历史 [29, 31, 40]。现代遗传学证据包括与近交相关的局域灭绝 [42]、灭绝—定殖对候选基因频率的影响 [43]、区域灭绝前的 SNP 分化 [44]，以及在有记录的 *Daphnia* 更替下全基因组多样性和位点频率变化 [46, 47]。

在一个大型 *Melitaea cinxia* 集合种群中，计入相关生态因素后，灭绝风险随杂合度下降而显著上升 [42]。占据约 4,000 片草甸、依靠局域灭绝与再定殖存续的庆网蛱蝶集合种群中，这些动态影响 *Pgi* 等位基因频率及其与扩散的关联 [43]。对 222 个 SNP 进行基因分型的博物馆样本表明，芬兰西南部群体在灭绝前遗传多样性降低，并在 80 年间与当代奥兰群体发生等位基因频率分化；15 个离群位点（多数与飞行有关）的变化超过中性预期 [44]。在 *Parnassius smintheus* 中，等位基因多样性在持续两代的瓶颈后下降，连通性更好的斑块丧失的多样性更少 [45]。对 60 个 *Daphnia magna* 亚群体的全基因组混合测序发现，用作有效群体大小代理的同义基因组多样性降低、纯化选择减弱，并且适应性进化速率低于大型稳定群体；更年轻、更隔离的亚群体多样性更低、分化更高，支持繁殖体模型 [46]。对 118 个池塘进行为期 5 年的半年一次混合测序发现，新建亚群体趋向中间等位基因频率，随后变为右偏，而迁入及随后的杂种优势会改变这一轨迹 [47]。

Baker 定律评定为部分验证（现代证据 [32, 50, 52, 53]）：Baker 给出了奠基性论证和植物实例 [1]，现代综述强调了相互对立的模型、反例以及阶段依赖的分选 [32, 49, 50]，比较检验则发现自交亲和在岛屿上过度代表、自交能力与归化相关、自主自花授粉与更大分布区相关 [51, 52, 53]。涉及克隆性、岛屿上的雌雄异株以及定殖后交配系统转变的例外，使判断仍停留在部分验证 [50, 55, 56, 60]。

### 32.5.2 什么结果会改变判断

要将等位基因冲浪与扩张负荷在自然基因组中的地位提升为已验证，将需要多类群的实证综合研究，以表明持续存在且降低适合度的扩张负荷以及与局部适应区分开的中性冲浪 [63, 74, 66, 68]。现有综合研究已经在权衡冲浪和负荷相对于选择的权重 [63, 74]。主要的植物对照是：*A. lyrata* 中与表现下降相关的边缘负荷 [66]，以及一个分布边缘 *A. lyrata* ssp. *petraea* 群体中有基因组负荷过量但无可检测适合度受损 [68]。

要在遗传学上将集合种群理论的地位提升，将需要多斑块基因组时间序列，以测量有记录的灭绝—再定殖更替下的 Ne、多样性丧失和分化。*Daphnia* 混合测序研究已经追踪更替过程中的多样性、分化和位点频率谱 [46, 47]，蝶类研究则把杂合度、连通性和 SNP 变化与灭绝和定殖联系起来 [42, 44, 45]。定殖模式需要被推断而非假定，因为迁移者库与繁殖体库奠基对 FST 作出不同预测 [31, 40, 46]。对于 Baker 定律，跨定殖阶段区分自交能力与实际自交率的比较系统发育综合研究，将检验该规律是否在被子植物和岛屿中广泛成立，抑或仅在狭窄的扩散条件下成立 [32, 50, 52, 53]。后来的比较检验支持自交能力与分布区大小、岛屿出现或归化之间的关联 [51, 52, 53]，而综述则把主张限制在配偶受限条件下的单亲繁殖能力 [32, 50]。

## 32.6 植物、作物与葡萄

### 32.6.1 作物传播与奠基者效应

Baker 定律将植物交配系统与长距离扩散后的定殖成功联系起来 [1]，而生境破碎化与更替构成了野生植物和农业害虫存续的框架 [3, 5]（见第 2 章和第 11 章）。第四纪冰期反复改变物种分布，DNA 数据可以恢复这些分布变化的遗传后果 [81]。在 *Arabidopsis thaliana* 中，估计美洲的平均奠基者效应约为欧洲的三倍，可能提示一次更近期、更快速的扩张 [12]。包含 1,135 份重测序自然自交系的公开面板代表了欧亚和北非原生分布区以及新近定殖的北美；孑遗群体主要存续于伊比利亚半岛，并已与向北扩散的一个谱系发生混合 [79]。孑遗谱系首先占据冰期后的欧亚大陆，随后被沿欧亚东西轴线扩张的非孑遗谱系取代，这一过程很可能与人类活动相关；其中一个类群占当前全球个体的 95% 以上 [80]。非洲基因组表明，自交是在单一地理区域进化出来的，该区域今天以非洲内部最具代表性 [61]。

在跨越 15 科 20 属的数百个物种中，通过自主自花授粉繁殖的植物比通常需要两个亲本的近缘种具有更大的地理分布区，并且自交者也出现在更高的最高纬度 [51]。在菊科、十字花科和茄科超过 1500 个物种的样本中，岛屿物种有 66% 为自交亲和，而大陆物种为 41% [52]。一个包含 1,752 个被子植物物种的繁育系统数据库发现，高自交能力直接增加物种归化的地区数量 [53]。在 *Limonium lobatum* 中，岛屿植株的自交结实率高于大陆植株，从而在 Baker 曾视为自交不亲和的物种中支持 Baker 定律 [58]。

营养繁殖体的克隆扩散可以帮助寻找配偶，尤其是在水生植物中，而广泛的克隆生长也可以通过偏倚形态比例来扰乱异型花柱或雌雄异株交配 [55]。夏威夷被子植物区系至少起源于仅 291 个定殖者，雌雄异株和雌花两性花同株物种在较老岛屿上更常见，并且 Baker 定律在夏威夷群岛内部得不到支持 [56]。在 *Lycium carolinianum* 中，大陆群体以自交不亲和为主，而夏威夷群体为自交亲和；多籽肉质浆果和营养扩散可能促进了太平洋定殖，随后在毛伊岛出现雌花两性花同株 [57]。多籽到达也被讨论为一种缓解因素 [50, 57]；尚无已核实的原始论文把多籽扩散单独作为实验检验。引入的 *Gracilaria vermiculophylla* 从有性、固着器附着生长转变为营养断裂繁殖和强烈的二倍体偏倚 [59]。亚速尔群岛格拉西奥萨岛上 *Tolpis succulenta* 两个小群体的自交亲和提示，自交亲和是在岛屿建立之后于亚速尔起源的 [60]。*Primula vulgaris* 约在 7.9 万年前从高加索向西扩张，并在英格兰冰期后定殖之后、而非之前，由异型花柱转变为同型花柱；扩张和自交转变都与遗传多样性下降、连锁不平衡上升以及纯化选择效力降低相关 [86]。在一个包含 24 个物种的同质园中，非入侵性归化外来植物并不比入侵性外来植物和本地种受到更强的花粉限制 [54]。

在 *A. lyrata* 的北美分布区，基因间多样性向分布边缘下降，外显子突变负荷信号增强 [66]。在 38 个欧洲 *Arabis alpina* 个体中，高度自交的斯堪的纳维亚群体表现出强烈的遗传多样性下降，主要归因于冰期后定殖瓶颈，并积累遗传负荷 [83]。在 *Campanula americana* 中，24 个群体识别出南阿巴拉契亚山脉的一个冰期避难所；距避难所更远的群体有效群体大小更小、杂种优势升高，且自交能力与距避难所距离及突变积累呈强正相关 [84]。自交者扩张更快并清除大效应隐性变异，但仍会积累扩张负荷；模拟中从核心区到边缘的适合度下降，专性异交者为 29.1%，专性自交者为 31.7% [85]。基因组推断也被用来论证一种澳大利亚榕树在全新世扩张期间的等位基因冲浪 [76]，而银鲑则显示由单一冰期避难所塑造的有害突变负荷区域差异 [75]。

对 31 个玉米地方品种和 4 个野生大刍草个体的高深度重测序发现，有效群体大小因长期驯化瓶颈以及驯化后传播过程中的连续奠基效应而下降；驯化种中有害等位基因增加，在经历更剧烈奠基事件后的安第斯玉米中尤为明显，而来自 *Zea mays* ssp. *mexicana* 的渐渗降低了高地群体中的有害等位基因 [87]。驯化稻比野生 *Oryza rufipogon* 多约 3–4% 的有害等位基因，并且从异交转向以自交为主可能是塑造稻多样性的主导因素 [88]。玉米是最接近的已核实空间作物检验，但它并未把扩张负荷与驯化瓶颈分离开来 [87]。尚无已核实的作物研究把驯化后的空间扩张负荷与驯化瓶颈和克隆性分离开来。

### 32.6.2 葡萄的传播历史

群体历史推断揭示，驯化葡萄在驯化之前经历了长达 2.2 万年的持续群体下降，推测反映了低强度的人类栽培 [38]。对全球 3525 份栽培和野生种质的分析表明，严酷的更新世气候通过持续的生境破碎化分隔了野生葡萄生态型，随后约 1.1 万年前在西亚和高加索同时发生了双重驯化，产生了鲜食葡萄和酿酒葡萄 [39]。西亚驯化葡萄随早期农民扩散至欧洲，与古老的西部野生生态型发生渐渗，并沿人类迁徙路径在新石器时代晚期分化为麝香葡萄及独特的西部酿酒葡萄祖源 [39]。超过 1,000 份样本的全基因组变异支持 *vinifera* 起源于近东，并在葡萄进入欧洲时与当地 *sylvestris* 发生渐渗 [90]。301 份野生葡萄样本中的六个核微卫星识别出高加索和意大利避难所，以及穿越中欧的两条主要冰期后迁移路线 [91]。对 472 份 *Vitis* 种质的重测序发现，驯化葡萄有效群体大小近期经历了扩张和收缩 [92]。204 份 *Vitis vinifera* 种质的基因组支持西亚的一次驯化，随后与欧洲野生群体发生多次渐渗 [95]。对 345 份野生和栽培样本的重测序发现，欧洲野生葡萄与栽培葡萄在过去约 2,000 年间持续基因流，并报告渐渗片段引入了有害变异 [97]。

驯化改变了交配系统：野生与栽培种质之间的高度分化标记了性别决定区 [38]，而性状分析揭示了对两性花以及果粒适口性、麝香风味和果皮颜色的选择 [39]。一个野生 *sylvestris* 基因组把 X 单倍型上绒毡层和花粉发育基因的截短与雄性不育联系起来 [93]。二十个 *Vitis* 性别决定区单倍型表明，雌雄异株在驯化过程中通过雄性和雌性单倍型之间的一次稀有重组而丧失 [94]。栽培葡萄比野生祖先携带更多的杂合有害突变，部分原因是克隆繁殖掩蔽了隐性有害等位基因 [38]。遗传负荷在黎凡特和欧亚类群之间存在差异，并被解释为驯化瓶颈和近交的结果；黎凡特 sativa 负荷为 7,142 ± 101，黎凡特 sylvestris 为 6,228 ± 598，欧亚 sativa 为 5,168 ± 390 [96]。一粒年代约为公元 1100 年的考古种子与 Savagnin Blanc 遗传匹配，支持 900 年的营养繁殖 [98]。

尚无已核实论文在 *Vitis vinifera* 或 *V. vinifera* ssp. *sylvestris* 中检验空间扩张负荷或 Levins 式集合种群更替。已核实的 *Vitis* 扩张负荷研究是在 *V. arizonica* 中进行的：在 162 个野生个体中，一次向北范围扩张的领先边缘群体携带更高的突变负荷和更少的气候相关适应性等位基因；从末次盛冰期到现在，地理质心移动了 736 公里，分布区面积扩大了 40.71% [99]。栽培葡萄负荷已被归因于驯化、克隆性和渐渗 [38, 96, 97]。

## 32.7 用公开数据检验

### 32.7.1 数据

检验范围扩张与扩张负荷需要跨越核心区至边缘梯度的带地理坐标全基因组重测序数据集。包含 1,135 份重测序自然自交系的 *A. thaliana* 面板是适合核心区至边缘和扩张分析的公开带地理坐标基因组面板 [79]。北美 *A. lyrata* 研究提供了已发表的核心区至边缘负荷分析 [66]。包含来自 26 个群体的 2,504 名个体、超过 8,800 万个变异的公开人类基准，是连续奠基基准，而不是植物核心区至边缘负荷面板 [106]。评估集合种群需要多斑块基因组采样，并结合斑块面积、连通性和占据记录 [3]，*Daphnia magna* 对 60 个亚群体以及 5 年间 118 个池塘的采样说明了这一点 [46, 47]。检验 Baker 定律则需要将系统发育交配系统注释与岛屿对比大陆或核心区对比边缘的分布相结合 [1]，所用比较数据集包括超过 1500 个岛屿和大陆物种、跨越 20 属的分布区大小，以及 1,752 个被子植物的归化 [51, 52, 53]。葡萄检验可以使用栽培和野生种质的公开重测序 [90, 92, 95]，而 *V. arizonica* 仍是已核实的 *Vitis* 扩张负荷面板 [99]。

### 32.7.2 工具

方向性指数 ψ 根据成对二维等位基因频率谱中的不对称性检验近期的范围扩张并推断其起源，在模拟中优于 FST 和杂合度渐变群，且适用于多起源或迁移障碍情景 [11]。有效迁移面估计（EEMS）根据带地理索引的遗传数据将基因流的空间变异可视化 [35]。环境关联软件包在纳入中性遗传结构的同时，识别与环境因子相关的变异 [34]。尚无已核实的专用同行评审扩张负荷统计软件包。负荷通常根据注释后的有害和同义计数来计算。SnpEff 注释变异并预测编码效应，包括同义和非同义变化 [111]。GERP++ 识别用于有害位点判定的保守位点，包括作物负荷研究，并识别出跨越人类基因组 7% 以上的超过 130 万个保守元件 [87, 112]。SPLATCHE2 是用于复杂群体历史、混合和重组的空间显式溯祖模拟器；它不是有害负荷模拟器 [107]。SLiM 3 支持显式空间、局域灭绝与再定殖以及选择 [108]；SLiM 4 增加了多物种和生态互作 [109]。Geonomics 提供空间显式景观基因组模拟，包括多基因选择 [110]。分布区移动过程中扩张负荷动态的模拟代码随 [71] 提供。

### 32.7.3 分析

在带地理坐标的重测序数据上，分析者测量随距起源地距离增加而下降的杂合度——一维连续奠基理论预测每个奠基步骤杂合度按因子 1 − 1/(2ke) 下降 [10]——以及上升的连锁不平衡 [9]，计算 ψ 以检测方向性等位基因频率不对称性 [11]，并比较核心区与边缘群体之间的衍生有害与同义等位基因比值（见第 4 章和第 10 章）。扩张负荷检验应同时报告衍生有害等位基因计数，以及在突变可能为隐性时的有害纯合度 [6, 19]。应估计或代理局域有效群体大小 [12, 66]，并把边界效应模拟纳入零模型 [73]。集合种群检验将局域多样性对斑块面积和隔离度作回归 [3]，并应询问更年轻或更隔离的斑块是否多样性更低、分化更高 [40, 46]。FST 应结合定殖模式加以解释 [31, 40]。Baker 定律检验比较定殖区与源区之间的自交亲和频率 [1]，并把单亲繁殖能力与实际自交率区分开 [50]。在有古基因组可用时，时间上的等位基因频率变化应先分解为基因流、选择和漂变，再被解读为冲浪 [101]。

### 32.7.4 什么结果会推翻这一框架

如果在控制局部有效群体大小后，分布边缘群体相对于核心区群体并未表现出衍生有害等位基因过量 [6]，或在隐性模型下有害纯合度并未上升 [19]，则扩张负荷预测失败。若基因组过量并未伴随表现下降，则会削弱对扩张负荷的适合度解释，正如分布边缘 *A. lyrata* ssp. *petraea* 的比较所示 [68]，但这本身并不会抹去基因组信号。如果独立的重复扩张产生了与同一环境梯度相连的相同方向等位基因频率偏移，则该离群位点的等位基因冲浪解释失败；这一标准是一项拟议检验，其动机是单次范围扩张可以模仿适应性过程 [15, 16]。如果边界效应模拟在没有任何历史扩张的情况下重现了观察到的多样性渐变群和 ψ 信号，冲浪解释也会被削弱 [73]。如果在一个支系内，长距离定殖者相对于大陆近缘种并未表现出自交亲和的富集，则 Baker 定律失败 [1]。如果有记录的灭绝—再定殖更替使多样性、分化和位点频率谱保持不变，或者 FST 朝与所推断定殖模式相反的方向变化，则某一系统中的集合种群遗传学预测失败 [31, 40, 46]。

## 32.8 近年新发现（2015–2026）

### 32.8.1 古 DNA 追踪扩张的时间过程

2009 年，研究者开发了一种溯祖连续奠基模型，用以解释全球人类遗传变异中观察到的趋势 [9]。截至 2018 年，一篇综述描述古基因组学的第一个十年彻底革新了人类史前史和进化的研究 [37]。史前现代人基因组大幅提高了对走出非洲扩张的时间与结构、当今非非洲群体分化以及最早向欧亚大陆和美洲扩张的解析度 [37]。古基因组记录了每一个有人居住大洲上的群体转变——尤其是非洲、欧洲和大洋洲的农业扩张——并记录了塑造当今表型多样性的自然选择历史 [37]。古 DNA 还允许通过分析适应事件之前、期间和之后的群体来直接观察选择 [36]。一项对 230 名年代介于公元前 6500 年和公元前 300 年之间的欧亚大陆西部个体（包括 163 个新报道的基因组）进行的全基因组选择扫描，包含了安纳托利亚新石器时代农民的首次全基因组古 DNA，这些农民属于欧洲最早农民的源群体 [36]。一项对年代介于公元前 5600 年和公元前 300 年之间的萨马拉草原样本序列的研究识别出至少来自两个外部源群体的混合，同时在与饮食、色素沉着、免疫相关的位点以及身高的两次独立事件中检出了选择 [36]。关于亚洲和非洲的古基因组历史仍有许多未知 [37]。

对 2,062 个基因组（包括 1,179 名古代人类）在过去 4.5 万年间跨欧洲的再分析发现，风险等位基因频率上升，而总体有害纯合度下降 [100]。在跨越约 5,000 年的两条人类古 DNA 样带中，全基因组等位基因频率变化的很大一部分来自基因流 [101]。一种应用于古代西欧亚基因组的方法，在空间和时间上绘制候选有利等位基因（包括乳糖酶持续）的传播 [102]。葡萄古 DNA 目前追踪的是克隆连续性，而不是冲浪或扩张负荷 [98]。尚无已核实的古 DNA 时间序列沿推进前沿直接追踪等位基因冲浪。

### 32.8.2 研究扩散与边缘的景观基因组工具

有效迁移面估计将有效迁移率与空间上的预期遗传相异性联系起来，并将遗传相似性迅速衰减的障碍可视化 [35]。分支过程模型可以估计跨空间梯度的净平均有效奠基者大小，对模拟拟合良好，且对亚群体间的迁移保持稳健；在 *Arabidopsis thaliana* 中，该模型估计美洲的平均奠基者效应约为欧洲的三倍 [12]。数千至数百万个单核苷酸多态性的二代测序结合公开环境数据集，推动了景观基因组学中的环境关联分析 [34]。分化离群值扫描和遗传—环境关联扫描会受到群体历史混淆、缺失基因组区域以及尺度不匹配的影响 [33]，而纳入中性遗传结构的环境关联方法可以揭示离群值检验所遗漏的适应性模式，前提是处理采样设计、线性假设、重复检验和事后验证 [34]。平衡态边缘可以在多样性渐变群和 ψ 中产生虚假的范围扩张信号 [73]。

当适应使用许多小效应等位基因时，即使单个等位基因被迁移淹没，表型局部适应仍可进化，但这种遗传结构是暂时的，并且难以用 FST 扫描检出 [103]。一种根据全基因组关联研究效应量和群体等位基因频率检测多基因适应的方法已被应用于人类性状；它是方法论文，而不是分布边缘普查 [104]。在西班牙和德国降雨操纵条件下种植的 517 份自然 *Arabidopsis* 品系的适合度表明，在炎热干燥的西班牙位点，63% 的品系死亡，自然选择实质性改变了约 5% 全基因组变异的频率，并且气候驱动的选择可部分由局部适应信号预测（R² = 29-52%）[105]。对分布边缘及其以外遗传约束的直接估计仍然稀少 [74]。边缘适应可以是多基因的，并且难以逐位点检测 [103, 104]，全基因组选择在 *A. thaliana* 气候实验中是可测量的 [105]，但尚无已核实的综合研究估计分布边缘适应有多频繁属于多基因适应。

## 32.9 常见错误

- 未经空间范围扩张和等位基因冲浪零模型检验，就将陡峭的地理等位基因频率梯度或高 FST 离群值视为局部适应或选择性清除的证据 [2, 4, 15, 16]。
- 未经平衡态边界效应检验，就把多样性渐变群或显著的方向性指数当作历史范围扩张的确凿证据 [73]。
- 未能表明存在局域灭绝与再定殖更替（而非静态距离隔离或仅靠汇群体存续），就将每一组破碎化群体都视为 Levins 集合种群 [3, 5]。
- 将 Baker 定律视为宣称自交不亲和物种永远无法定殖岛屿或新分布区，而不是将其理解为在扩散罕见且奠基者数量极少时自交亲和奠基者的概率优势 [1, 32]。
- 仅将 FST 解释为集合种群更替的直接度量，或将亚群体内多样性 πS 用作 θ 的无偏估计，因为更替既可以提高也可以降低 FST，而反复更替预计会同时降低 πS 和 πT [31]。
- 假定迁移者库与繁殖体库定殖对 FST 作出相同预测，而奠基者数相对于 2Nm 的大小以及定殖者来源会改变效应方向 [40, 41]。
- 假设种内混合总是有利于定殖群体，而实际上偏爱局部适应基因型的选择可能针对混合个体产生不利作用并降低适合度 [23]。
- 把分布边缘的基因组负荷过量读作适合度下降的确凿证据，而负荷信号可以在无可检测适合度受损的情况下出现 [68, 74]。
- 把扩散性状的空间分选当作等位基因冲浪，而空间分选通过空间组装表型，冲浪则改变前沿的等位基因频率 [4, 114]。
- 把栽培葡萄负荷归因于 *Vitis vinifera* 的空间扩张负荷，而已核实的 *Vitis* 扩张负荷研究是在 *V. arizonica* 中进行的，栽培负荷已被归因于驯化、克隆性和渐渗 [38, 96, 97, 99]。

## 32.10 未解决的问题

### 32.10.1 扩张负荷对作物重要吗？

扩张停止后扩张负荷会持续多久，抑或会被回迁和纯化选择抹去，作为跨作物的实证问题仍未解决，尽管模拟预测扩张负荷可以持续，并在扩张之后数千代中占总突变负荷的主要部分 [6]。模拟还预测，即使每个个体的有害等位基因总数几乎保持恒定，隐性有害变异也会通过纯合度迅速压低前沿适合度 [19]。在实证上，距撒哈拉以南非洲的距离能够预测人类的突变负荷 [13]，而栽培葡萄积累杂合有害突变的部分原因是克隆繁殖掩蔽了隐性等位基因 [38]。玉米基因组显示驯化后传播过程中的连续奠基效应以及更高的有害等位基因负荷，尤其是在安第斯奠基事件之后 [87]。稻和葡萄显示与驯化相关的有害变异增加 [38, 88]。尚无已核实的作物研究把驯化后的空间扩张负荷与驯化瓶颈和克隆性分离开来；玉米 [87] 是最接近的研究。在控制局部有效群体大小的前提下，跨有性繁殖和克隆繁殖作物开展带地理坐标的核心区至边缘重测序，比较纯合与杂合有害负荷，将能解决这一问题。

### 32.10.2 如何区分连续奠基效应与选择？

在分化扫描或环境关联扫描中被标记为适应性离群值的位点，究竟有多频繁实际上反映的是沿扩张轴线的中性等位基因冲浪，目前仍不清楚。中性扩张会产生陡峭的等位基因频率渐变群和模仿局部适应的离群值 [15, 16]，且群体历史会混淆分化离群值扫描和遗传—环境关联扫描 [33]。在模拟中，方向性指数 ψ 检出扩张不对称性的效力高于 FST 或杂合度渐变群 [11]，而环境关联方法则纳入了中性遗传结构 [34]。边界效应本身也可以产生虚假扩张信号 [73]，并且古 DNA 样带中许多近期人类等位基因频率变化来自基因流 [101]。每当扩张轴线与环境梯度平行时，单一扩张的扫描结果仍然存在歧义，因为冲浪渐变群和受选择渐变群可以共享同一地理格局 [15, 16, 33]。确定假阳性率将需要跨对比环境梯度的独立重复扩张、空间扩张群体历史零模型模拟、边界效应零模型，以及对候选位点的事后功能或适合度验证 [33, 34, 73]。

### 32.10.3 是什么决定分布边界？

尽管已有关于分布区进化和边缘适应限制的理论模型 [26, 27]，物种为何会停止扩张而不在分布边缘持续适应仍未解决。理论援引了竞争排斥、Allee 效应和基因淹没，但大多数模型尚未经过实证检验 [28]。自然分布边缘表现出更高的遗传隔离、分化以及个体和群体表现的变异性，但缺乏丰度和适合度下降的证据，且基因流的作用尚不明确 [28]。在硬选择模型中，扩张负荷可以减缓扩张并限制物种分布区 [62]，边缘负荷已与 *A. lyrata* 的表现下降相关联 [66, 69]，而另一个分布边缘群体则显示有基因组负荷但无可检测适合度受损 [68]。相反，被允许在新环境中进化的实验群体规模达到不进化对照的三倍，且扩张速度快 46%，提示快速适应从一开始就促进了扩散 [25]。进化拯救可以在环境变化后阻止灭绝，但仅在高于群体大小阈值时成立 [117]。沿自然分布边缘——包括气候变化和入侵情景——开展交互移植与实验进化，并结合基因流、负荷和适合度的基因组测量，将阐明是什么阻止了扩张 [28, 66, 74]。

### 32.10.4 入侵者能否通过混合清除负荷？

种内混合是通过掩蔽或清除有害负荷来挽救经历瓶颈的入侵者，还是会破坏局部适应，目前仍悬而未决。在 80 个动物、植物和真菌物种中，引入群体平均而言丧失了核等位基因丰富度和杂合度，但多次引入与更高的多样性相关 [21]，且经历瓶颈的入侵者依然能够繁盛并产生适应 [22]。混合被怀疑有助于定殖，但偏爱局部适应基因型的选择可能针对混合个体产生不利作用 [23]，且 *Verbascum thapsus* 的多次引入可能作为“适应不良镶嵌”持续存在 [21]。在玉米中，来自 *Zea mays* ssp. *mexicana* 的渐渗降低了高地群体中有害等位基因的普遍程度 [87]，而葡萄渐渗则被报告引入了有害变异 [97]。与此相关，分布边缘在 Baker 定律下向自交的转变如何与扩张负荷相互作用，目前仍未解决（见第 11 章和第 31 章）。自交使隐性有利等位基因暴露于选择之下，但连锁选择性清除和重组降低会限制高度自交生物的适应 [89]。自交者可以扩张更快并清除大效应隐性变异，但仍会积累扩张负荷 [85]。实证研究在高度自交的斯堪的纳维亚 *Arabis alpina* 中发现负荷积累 [83]，在 *Campanula americana* 中发现距冰期避难所更远处自交能力升高并伴随突变积累 [84]，以及在 *Primula vulgaris* 中发现范围扩张和向同型花柱转变之后纯化选择效力降低 [86]。比较混合、单一来源和自交入侵群体的纵向基因组采样与适合度测定，将能解决这两个问题。

## 参考文献

[1] Baker HG (1955) Self-Compatibility and Establishment after ‘Long-Distance’ Dispersal. *Evolution* 9:347-349. https://doi.org/10.1111/j.1558-5646.1955.tb01544.x
[2] Edmonds CA, Lillie AS, Cavalli-Sforza LL (2004) Mutations arising in the wave front of an expanding population. *Proceedings of the National Academy of Sciences* 101:975-979. https://doi.org/10.1073/pnas.0308064100
[3] Hanski I (1998) Metapopulation dynamics. *Nature* 396:41-49. https://doi.org/10.1038/23876
[4] Klopfstein S, Currat M, Excoffier L (2006) The Fate of Mutations Surfing on the Wave of a Range Expansion. *Molecular Biology and Evolution* 23:482-490. https://doi.org/10.1093/molbev/msj057
[5] Levins R (1969) Some Demographic and Genetic Consequences of Environmental Heterogeneity for Biological Control. *Bulletin of the Entomological Society of America* 15:237-240. https://doi.org/10.1093/besa/15.3.237
[6] Peischl S, Dupanloup I, Kirkpatrick M, et al. (2013) On the accumulation of deleterious mutations during range expansions. *Molecular Ecology* 22:5972-5982. https://doi.org/10.1111/mec.12524
[7] Ramachandran S, Deshpande O, Roseman CC, et al. (2005) Support from the relationship of genetic and geographic distance in human populations for a serial founder effect originating in Africa. *Proceedings of the National Academy of Sciences* 102:15942-15947. https://doi.org/10.1073/pnas.0507611102
[8] Prugnolle F, Manica A, Balloux F (2005) Geography predicts neutral genetic diversity of human populations. *Current Biology* 15:R159-R160. https://doi.org/10.1016/j.cub.2005.02.038
[9] DeGiorgio M, Jakobsson M, Rosenberg NA (2009) Explaining worldwide patterns of human genetic variation using a coalescent-based serial founder model of migration outward from Africa. *Proceedings of the National Academy of Sciences* 106:16057-16062. https://doi.org/10.1073/pnas.0903341106
[10] Slatkin M, Excoffier L (2012) Serial Founder Effects During Range Expansion: A Spatial Analog of Genetic Drift. *Genetics* 191:171-181. https://doi.org/10.1534/genetics.112.139022
[11] Peter BM, Slatkin M (2013) Detecting Range Expansions from Genetic Data. *Evolution* 67:3274-3289. https://doi.org/10.1111/evo.12202
[12] Peter BM, Slatkin M (2015) The effective founder effect in a spatially expanding population. *Evolution* 69:721-734. https://doi.org/10.1111/evo.12609
[13] Henn BM, Botigué LR, Peischl S, et al. (2016) Distance from sub-Saharan Africa predicts mutational load in diverse human genomes. *Proceedings of the National Academy of Sciences* 113:E440-E449. https://doi.org/10.1073/pnas.1510805112
[14] Lohmueller KE, Indap AR, Schmidt S, et al. (2008) Proportionally more deleterious genetic variation in European than in African populations. *Nature* 451:994-997. https://doi.org/10.1038/nature06611
[15] Excoffier L, Foll M, Petit RJ (2009) Genetic Consequences of Range Expansions. *Annual Review of Ecology, Evolution, and Systematics* 40:481-501. https://doi.org/10.1146/annurev.ecolsys.39.110707.173414
[16] Excoffier L, Ray N (2008) Surfing during population expansions promotes genetic revolutions and structuration. *Trends in Ecology & Evolution* 23:347-351. https://doi.org/10.1016/j.tree.2008.04.004
[17] Hallatschek O, Hersen P, Ramanathan S, et al. (2007) Genetic drift at expanding frontiers promotes gene segregation. *Proceedings of the National Academy of Sciences* 104:19926-19930. https://doi.org/10.1073/pnas.0710150104
[18] Hallatschek O, Nelson DR (2008) Gene surfing in expanding populations. *Theoretical Population Biology* 73:158-170. https://doi.org/10.1016/j.tpb.2007.08.008
[19] Peischl S, Excoffier L (2015) Expansion load: recessive mutations and the role of standing genetic variation. *Molecular Ecology* 24:2084-2094. https://doi.org/10.1111/mec.13154
[20] Nei M, Maruyama T, Chakraborty R (1975) The Bottleneck Effect and Genetic Variability in Populations. *Evolution* 29:1-10. https://doi.org/10.2307/2407137
[21] Dlugosch KM, Parker IM (2008) Founding events in species invasions: genetic variation, adaptive evolution, and the role of multiple introductions. *Molecular Ecology* 17:431-449. https://doi.org/10.1111/j.1365-294x.2007.03538.x
[22] Estoup A, Ravigné V, Hufbauer R, et al. (2016) Is There a Genetic Paradox of Biological Invasion? *Annual Review of Ecology, Evolution, and Systematics* 47:51-72. https://doi.org/10.1146/annurev-ecolsys-121415-032116
[23] Rius M, Darling JA (2014) How important is intraspecific genetic admixture to the success of colonising populations? *Trends in Ecology & Evolution* 29:233-242. https://doi.org/10.1016/j.tree.2014.02.003
[24] Colautti RI, Barrett SCH (2013) Rapid Adaptation to Climate Facilitates Range Expansion of an Invasive Plant. *Science* 342:364-366. https://doi.org/10.1126/science.1242121
[25] Szűcs M, Vahsen ML, Melbourne BA, et al. (2017) Rapid adaptive evolution in novel environments acts as an architect of population range expansion. *Proceedings of the National Academy of Sciences* 114:13501-13506. https://doi.org/10.1073/pnas.1712934114
[26] Kirkpatrick M, Barton NH (1997) Evolution of a Species' Range. *The American Naturalist* 150:1-23. https://doi.org/10.1086/286054
[27] Bridle JR, Vines TH (2007) Limits to evolution at range margins: when and why does adaptation fail? *Trends in Ecology & Evolution* 22:140-147. https://doi.org/10.1016/j.tree.2006.11.002
[28] Sexton JP, McIntyre PJ, Angert AL, et al. (2009) Evolution and Ecology of Species Range Limits. *Annual Review of Ecology, Evolution, and Systematics* 40:415-436. https://doi.org/10.1146/annurev.ecolsys.110308.120317
[29] Whitlock MC, Barton NH (1997) The Effective Size of a Subdivided Population. *Genetics* 146:427-441. https://doi.org/10.1093/genetics/146.1.427
[30] Wakeley J (2004) Metapopulations and Coalescent Theory. In: Hanski I, Gaggiotti OE (eds) *Ecology, Genetics and Evolution of Metapopulations*, pp 175-198. Elsevier. https://doi.org/10.1016/b978-012323448-3/50010-6
[31] Pannell JR, Charlesworth B (2000) Effects of metapopulation processes on measures of genetic diversity. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 355:1851-1864. https://doi.org/10.1098/rstb.2000.0740
[32] Pannell JR (2015) Evolution of the mating system in colonizing plants. *Molecular Ecology* 24:2018-2037. https://doi.org/10.1111/mec.13087
[33] Hoban S, Kelley JL, Lotterhos KE, et al. (2016) Finding the Genomic Basis of Local Adaptation: Pitfalls, Practical Solutions, and Future Directions. *The American Naturalist* 188:379-397. https://doi.org/10.1086/688018
[34] Rellstab C, Gugerli F, Eckert AJ, et al. (2015) A practical guide to environmental association analysis in landscape genomics. *Molecular Ecology* 24:4348-4370. https://doi.org/10.1111/mec.13322
[35] Petkova D, Novembre J, Stephens M (2016) Visualizing spatial population structure with estimated effective migration surfaces. *Nature Genetics* 48:94-100. https://doi.org/10.1038/ng.3464
[36] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[37] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[38] Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
[39] Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
[40] Wade MJ, McCauley DE (1988) Extinction and recolonization: their effects on the genetic differentiation of local populations. *Evolution* 42:995-1005. https://doi.org/10.1111/j.1558-5646.1988.tb02518.x
[41] McCauley DE (1991) Genetic consequences of local population extinction and recolonization. *Trends in Ecology & Evolution* 6:5-8. https://doi.org/10.1016/0169-5347(91)90139-o
[42] Saccheri I, Kuussaari M, Kankare M, et al. (1998) Inbreeding and extinction in a butterfly metapopulation. *Nature* 392:491-494. https://doi.org/10.1038/33136
[43] Hanski IA (2011) Eco-evolutionary spatial dynamics in the Glanville fritillary butterfly. *Proceedings of the National Academy of Sciences* 108:14397-14404. https://doi.org/10.1073/pnas.1110020108
[44] Fountain T, Nieminen M, Sirén J, et al. (2016) Predictable allele frequency changes due to habitat fragmentation in the Glanville fritillary butterfly. *Proceedings of the National Academy of Sciences* 113:2678-2683. https://doi.org/10.1073/pnas.1600951113
[45] Jangjoo M, Matter SF, Roland J, et al. (2016) Connectivity rescues genetic diversity after a demographic bottleneck in a butterfly population network. *Proceedings of the National Academy of Sciences* 113:10914-10919. https://doi.org/10.1073/pnas.1600865113
[46] Angst P, Ameline C, Haag CR, et al. (2022) Genetic drift shapes the evolution of a highly dynamic metapopulation. *Molecular Biology and Evolution* 39:msac264. https://doi.org/10.1093/molbev/msac264
[47] Angst P, Haag CR, Ben-Ami F, et al. (2024) Genome-wide allele frequency changes reveal that dynamic metapopulations evolve differently. *Molecular Biology and Evolution* 41:msae128. https://doi.org/10.1093/molbev/msae128
[48] Pannell JR, Barrett SCH (1998) Baker’s law revisited: reproductive assurance in a metapopulation. *Evolution* 52:657-668. https://doi.org/10.1111/j.1558-5646.1998.tb03691.x
[49] Cheptou PO (2012) Clarifying Baker’s law. *Annals of Botany* 109:633-641. https://doi.org/10.1093/aob/mcr127
[50] Pannell JR, Auld JR, Brandvain Y, et al. (2015) The scope of Baker’s law. *New Phytologist* 208:656-667. https://doi.org/10.1111/nph.13539
[51] Grossenbacher D, Briscoe Runquist R, Goldberg EE, et al. (2015) Geographic range size is predicted by plant mating system. *Ecology Letters* 18:706-713. https://doi.org/10.1111/ele.12449
[52] Grossenbacher DL, Brandvain Y, Auld JR, et al. (2017) Self-compatibility is over-represented on islands. *New Phytologist* 215:469-478. https://doi.org/10.1111/nph.14534
[53] Razanajatovo M, Maurel N, Dawson W, et al. (2016) Plants capable of selfing are more likely to become naturalized. *Nature Communications* 7:13313. https://doi.org/10.1038/ncomms13313
[54] Razanajatovo M, van Kleunen M (2016) Non-invasive naturalized alien plants were not more pollen-limited than invasive aliens and natives in a common garden. *Functional Ecology* 30:1511-1520. https://doi.org/10.1111/1365-2435.12633
[55] Barrett SCH (2015) Influences of clonality on plant sexual reproduction. *Proceedings of the National Academy of Sciences* 112:8859-8866. https://doi.org/10.1073/pnas.1501712112
[56] Sakai AK, Wagner WL, Ferguson DM, et al. (1995) Biogeographical and ecological correlates of dioecy in the Hawaiian flora. *Ecology* 76:2530-2543. https://doi.org/10.2307/2265826
[57] Miller JS, Blank CM, Levin RA (2019) Colonization, Baker’s law, and the evolution of gynodioecy in Hawaii: implications from a study of *Lycium carolinianum*. *American Journal of Botany* 106:733-743. https://doi.org/10.1002/ajb2.1279
[58] Keller B, Alther B, Jiménez A, et al. (2024) Island plants with newly discovered reproductive traits have higher capacity for uniparental reproduction, supporting Baker’s law. *Scientific Reports* 14:11392. https://doi.org/10.1038/s41598-024-62065-4
[59] Krueger-Hadfield SA, Kollars NM, Byers JE, et al. (2016) Invasion of novel habitats uncouples haplo-diplontic life cycles. *Molecular Ecology* 25:3801-3816. https://doi.org/10.1111/mec.13718
[60] Crawford DJ, Moura M, Borges Silva L, et al. (2019) The transition to selfing in Azorean *Tolpis* (Asteraceae). *Plant Systematics and Evolution* 305:305-317. https://doi.org/10.1007/s00606-019-01573-7
[61] Durvasula A, Fulgione A, Gutaker RM, et al. (2017) African genomes illuminate the early history and transition to selfing in *Arabidopsis thaliana*. *Proceedings of the National Academy of Sciences* 114:5213-5218. https://doi.org/10.1073/pnas.1616736114
[62] Peischl S, Kirkpatrick M, Excoffier L (2015) Expansion load and the evolutionary dynamics of a species range. *The American Naturalist* 185:E81-E93. https://doi.org/10.1086/680220
[63] Peischl S, Dupanloup I, Bosshard L, et al. (2016) Genetic surfing in human populations: from genes to genomes. *Current Opinion in Genetics & Development* 41:53-61. https://doi.org/10.1016/j.gde.2016.08.003
[64] Bosshard L, Dupanloup I, Tenaillon O, et al. (2017) Accumulation of deleterious mutations during bacterial range expansions. *Genetics* 207:669-684. https://doi.org/10.1534/genetics.117.300144
[65] Peischl S, Dupanloup I, Foucal A, et al. (2018) Relaxed selection during a recent human expansion. *Genetics* 208:763-777. https://doi.org/10.1534/genetics.117.300551
[66] Willi Y, Fracassetti M, Zoller S, et al. (2018) Accumulation of mutational load at the edges of a species range. *Molecular Biology and Evolution* 35:781-791. https://doi.org/10.1093/molbev/msy003
[67] González-Martínez SC, Ridout K, Pannell JR (2017) Range expansion compromises adaptive evolution in an outcrossing plant. *Current Biology* 27:2544-2551.e4. https://doi.org/10.1016/j.cub.2017.07.007
[68] Takou M, Hämälä T, Koch EM, et al. (2021) Maintenance of adaptive dynamics and no detectable load in a range-edge outcrossing plant population. *Molecular Biology and Evolution* 38:1820-1836. https://doi.org/10.1093/molbev/msaa322
[69] Perrier A, Sánchez-Castro D, Willi Y (2020) Expressed mutational load increases toward the edge of a species’ geographic range. *Evolution* 74:1711-1723. https://doi.org/10.1111/evo.14042
[70] Perrier A, Sánchez-Castro D, Willi Y (2022) Environment dependence of the expression of mutational load and species’ range limits. *Journal of Evolutionary Biology* 35:731-741. https://doi.org/10.1111/jeb.13997
[71] Gilbert KJ, Peischl S, Excoffier L (2018) Mutation load dynamics during environmentally-driven range shifts. *PLOS Genetics* 14:e1007450. https://doi.org/10.1371/journal.pgen.1007450
[72] Schlichta F, Moinet A, Peischl S, et al. (2022) The impact of genetic surfing on neutral genomic diversity. *Molecular Biology and Evolution* 39:msac249. https://doi.org/10.1093/molbev/msac249
[73] Kemppainen P, Schembri R, Momigliano P (2024) Boundary effects cause false signals of range expansions in population genomic data. *Molecular Biology and Evolution* 41:msae091. https://doi.org/10.1093/molbev/msae091
[74] Angert AL, Bontrager MG, Ågren J (2020) What do we really know about adaptation at range edges? *Annual Review of Ecology, Evolution, and Systematics* 51:341-361. https://doi.org/10.1146/annurev-ecolsys-012120-091002
[75] Rougemont Q, Moore JS, Leroy T, et al. (2020) Demographic history shaped geographical patterns of deleterious mutation load in a broadly distributed Pacific salmon. *PLOS Genetics* 16:e1008348. https://doi.org/10.1371/journal.pgen.1008348
[76] Wilde BC, Rutherford S, Yap JYS, et al. (2021) Allele surfing and Holocene expansion of an Australian fig (*Ficus*—Moraceae). *Diversity* 13:250. https://doi.org/10.3390/d13060250
[77] Gralka M, Stiewe F, Farrell F, et al. (2016) Allele surfing promotes microbial adaptation from standing variation. *Ecology Letters* 19:889-898. https://doi.org/10.1111/ele.12625
[78] Fusco D, Gralka M, Kayser J, et al. (2016) Excess of mutational jackpot events in expanding populations revealed by spatial Luria–Delbrück experiments. *Nature Communications* 7:12760. https://doi.org/10.1038/ncomms12760
[79] 1001 Genomes Consortium (2016) 1,135 genomes reveal the global pattern of polymorphism in *Arabidopsis thaliana*. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063
[80] Lee CR, Svardal H, Farlow A, et al. (2017) On the post-glacial spread of human commensal *Arabidopsis thaliana*. *Nature Communications* 8:14458. https://doi.org/10.1038/ncomms14458
[81] Hewitt G (2000) The genetic legacy of the Quaternary ice ages. *Nature* 405:907-913. https://doi.org/10.1038/35016000
[82] Petit RJ, Aguinagalde I, de Beaulieu JL, et al. (2003) Glacial refugia: hotspots but not melting pots of genetic diversity. *Science* 300:1563-1565. https://doi.org/10.1126/science.1083264
[83] Laenen B, Tedder A, Nowak MD, et al. (2018) Demography and mating system shape the genome-wide impact of purifying selection in *Arabis alpina*. *Proceedings of the National Academy of Sciences* 115:816-821. https://doi.org/10.1073/pnas.1707492115
[84] Koski MH, Layman NC, Prior CJ, et al. (2019) Selfing ability and drift load evolve with range expansion. *Evolution Letters* 3:500-512. https://doi.org/10.1002/evl3.136
[85] Zeitler L, Parisod C, Gilbert KJ (2023) Purging due to self-fertilization does not prevent accumulation of expansion load. *PLOS Genetics* 19:e1010883. https://doi.org/10.1371/journal.pgen.1010883
[86] Mora-Carrera E, Stubbs RL, Potente G, et al. (2024) Unveiling the genome-wide consequences of range expansion and mating system transitions in *Primula vulgaris*. *Genome Biology and Evolution* 16:evae208. https://doi.org/10.1093/gbe/evae208
[87] Wang L, Beissinger TM, Lorant A, et al. (2017) The interplay of demography and selection during maize domestication and expansion. *Genome Biology* 18:215. https://doi.org/10.1186/s13059-017-1346-4
[88] Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution* 34:908-924. https://doi.org/10.1093/molbev/msw296
[89] Hartfield M, Glémin S (2016) Limits to adaptation in partially selfing species. *Genetics* 203:959-974. https://doi.org/10.1534/genetics.116.188821
[90] Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
[91] Grassi F, De Mattia F, Zecca G, et al. (2008) Historical isolation and Quaternary range expansion of divergent lineages in wild grapevine. *Biological Journal of the Linnean Society* 95:611-619. https://doi.org/10.1111/j.1095-8312.2008.01081.x
[92] Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 *Vitis* accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
[93] Badouin H, Velt A, Gindraud F, et al. (2020) The wild grape genome sequence provides insights into the transition from dioecy to hermaphroditism during grape domestication. *Genome Biology* 21:223. https://doi.org/10.1186/s13059-020-02131-y
[94] Massonnet M, Cochetel N, Minio A, et al. (2020) The genetic basis of sex determination in grapes. *Nature Communications* 11:2902. https://doi.org/10.1038/s41467-020-16700-z
[95] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 *Vitis vinifera* accessions reveal the origin of European wine grapes. *Nature Communications* 12:7240. https://doi.org/10.1038/s41467-021-27487-y
[96] Sivan A, Rahimi O, Lavi B, et al. (2021) Genomic evidence supports an independent history of Levantine and Eurasian grapevines. *Plants, People, Planet* 3:414-427. https://doi.org/10.1002/ppp3.10197
[97] Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
[98] Ramos-Madrigal J, Runge AKW, Bouby L, et al. (2019) Palaeogenomic insights into the origins of French grapevine diversity. *Nature Plants* 5:595-603. https://doi.org/10.1038/s41477-019-0437-5
[99] Fiscus CJ, Aguirre-Liguori JA, Gaut GRJ, et al. (2025) Mutational load and adaptive variation are shaped by climate and species range dynamics in *Vitis arizonica*. *New Phytologist* 247:998-1014. https://doi.org/10.1111/nph.70238
[100] Aris-Brosou S (2019) Direct evidence of an increasing mutational load in humans. *Molecular Biology and Evolution* 36:2823-2829. https://doi.org/10.1093/molbev/msz192
[101] Simon A, Coop G (2024) The contribution of gene flow, selection, and genetic drift to five thousand years of human allele frequency change. *Proceedings of the National Academy of Sciences* 121:e2312377121. https://doi.org/10.1073/pnas.2312377121
[102] Muktupavela RA, Petr M, Ségurel L, et al. (2022) Modeling the spatiotemporal spread of beneficial alleles using ancient genomes. *eLife* 11:e73767. https://doi.org/10.7554/eLife.73767
[103] Yeaman S (2015) Local adaptation by alleles of small effect. *The American Naturalist* 186:S74-S89. https://doi.org/10.1086/682405
[104] Berg JJ, Coop G (2014) A population genetic signal of polygenic adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412
[105] Exposito-Alonso M, 500 Genomes Field Experiment Team, Burbano HA, et al. (2019) Natural selection on the *Arabidopsis thaliana* genome in present and future climates. *Nature* 573:126-129. https://doi.org/10.1038/s41586-019-1520-9
[106] 1000 Genomes Project Consortium (2015) A global reference for human genetic variation. *Nature* 526:68-74. https://doi.org/10.1038/nature15393
[107] Ray N, Currat M, Foll M, et al. (2010) SPLATCHE2: a spatially explicit simulation framework for complex demography, genetic admixture and recombination. *Bioinformatics* 26:2993-2994. https://doi.org/10.1093/bioinformatics/btq579
[108] Haller BC, Messer PW (2019) SLiM 3: forward genetic simulations beyond the Wright–Fisher model. *Molecular Biology and Evolution* 36:632-637. https://doi.org/10.1093/molbev/msy228
[109] Haller BC, Messer PW (2023) SLiM 4: multispecies eco-evolutionary modeling. *The American Naturalist* 201:E127-E139. https://doi.org/10.1086/723601
[110] Terasaki Hart DE, Bishop AP, Wang IJ (2021) Geonomics: forward-time, spatially explicit, and arbitrarily complex landscape genomic simulations. *Molecular Biology and Evolution* 38:4634-4646. https://doi.org/10.1093/molbev/msab175
[111] Cingolani P, Platts A, Wang LL, et al. (2012) A program for annotating and predicting the effects of single nucleotide polymorphisms, SnpEff. *Fly* 6:80-92. https://doi.org/10.4161/fly.19695
[112] Davydov EV, Goode DL, Sirota M, et al. (2010) Identifying a high fraction of the human genome to be under selective constraint using GERP++. *PLoS Computational Biology* 6:e1001025. https://doi.org/10.1371/journal.pcbi.1001025
[113] Phillips BL, Brown GP, Webb JK, et al. (2006) Invasion and the evolution of speed in toads. *Nature* 439:803. https://doi.org/10.1038/439803a
[114] Shine R, Brown GP, Phillips BL (2011) An evolutionary process that assembles phenotypes through space rather than through time. *Proceedings of the National Academy of Sciences* 108:5708-5711. https://doi.org/10.1073/pnas.1018989108
[115] Ochocki BM, Miller TEX (2017) Rapid evolution of dispersal ability makes biological invasions faster and more variable. *Nature Communications* 8:14315. https://doi.org/10.1038/ncomms14315
[116] Weiss-Lehman C, Hufbauer RA, Melbourne BA (2017) Rapid trait evolution drives increased speed and variance in experimental range expansions. *Nature Communications* 8:14303. https://doi.org/10.1038/ncomms14303
[117] Bell G, Gonzalez A (2009) Evolutionary rescue can prevent extinction following environmental change. *Ecology Letters* 12:942-948. https://doi.org/10.1111/j.1461-0248.2009.01350.x
[118] Willi Y, Kristensen TN, Sgrò CM, et al. (2022) Conservation genetics as a management tool: the five best-supported paradigms to assist the management of threatened species. *Proceedings of the National Academy of Sciences* 119:e2105076119. https://doi.org/10.1073/pnas.2105076119
