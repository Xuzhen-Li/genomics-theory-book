# 第 15 章 C 值之谜

**地位：基因组大小与基因数脱钩已验证；其原因部分验证。** 真核生物的单倍体 DNA 含量（C 值）相差数万倍，与生物复杂性或基因数无关。植物记录跨度约 2,500 倍，下至约 61 Mb 的紧凑食虫植物基因组，上至叉蕨 *Tmesipteris oblanceolata* 的 160.45 Gb 基因组（图 15.3） [63, 66]。测序查明了多余 DNA 的所在：主要是转座子和其他重复序列，多倍化带来更多变化。但谱系间保留量为何悬殊，仍无定论。转座子扩增与 DNA 清除速率的差异有充分记录；通过细胞大小和发育时间起作用的选择（核型效应）有良好的相关性证据，也有少数群体水平的支持；有效群体大小的作用则存在争议。

本仓库相关条目：[c-value-junk-dna](../../theories/c-value-junk-dna/THEORY.md)、[cavalier-smith-1978-nucleoskeletal-c-value](../../theories/cavalier-smith-1978-nucleoskeletal-c-value/THEORY.md)、[lynch-conery-2003-genome-complexity](../../theories/lynch-conery-2003-genome-complexity/THEORY.md)、[drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md)、[selfish-dna](../../theories/selfish-dna/THEORY.md)、[nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md)。

## 15.1 内容与历史

### 15.1.1 理论的陈述

复杂程度相近的生物，甚至近缘物种，DNA 含量也能相差许多倍。Gregory 将 C 值悖论这一名称归于 Thomas（1971）：因为 DNA 是基因的物质，含量在种内恒定，却又与预期基因数无关 [2, 57, 58]。他更倾向于称之为 C 值之谜。真核生物基因组大小相差 20 万倍以上，与生物复杂性没有关系，这种变异的来源及其明显非随机分布的原因仍不清楚 [2]。明确大多数 DNA 是非编码序列后，悖论大体消解，留下的谜题是一组具体问题：这些 DNA 从何而来、如何得失、数量为何呈非随机分布 [58]。已有解释分两类 [2]。突变压理论认为，多余 DNA 多半是靠自身复制扩散的垃圾 DNA 或自私 DNA [4, 5]，基因组大小取决于得失平衡（图 15.2） [3]。Petrov 的突变平衡模型写明了这一平衡：当小缺失造成的 DNA 丢失等于较长插入造成的增加时，基因组大小趋于稳定，无需存在针对最适大小的选择（图 15.4） [60]。最适 DNA 理论则着眼于 DNA 含量与细胞体积、细胞核体积的强相关。Cavalier-Smith 的骨架 DNA 假说认为，细胞核 DNA 量决定细胞核体积并连带决定细胞体积，对细胞大小的选择因此能调整基因组大小 [6, 59]。第三种非适应性解释把真核生物基因组扩张归因于有效群体大小的长期下降，此时选择更难清除轻度有害的插入 [8]。测序表明，多余 DNA 主要落在重复序列里，不在基因中 [10]。全基因组加倍会进一步改变 DNA 含量 [27]。

### 15.1.2 历史与关键论文

Mirsky 和 Ris 发现，同一生物各细胞之间及卵与精子之间，每套染色体的 DNA 量保持恒定，物种间却有变化；这种变化与基因数不成比例，与细胞质量有关 [1]。1971 年，Thomas 综述染色体组织时，将 DNA 含量恒定却与基因数不相称的现象表述为 C 值悖论 [57]。Cavalier-Smith 提出 DNA 具有非编码功能：靠复制起点决定细胞体积，靠自身体积决定细胞核体积，DNA 含量因此要与细胞大小相适应 [6]。2005 年他重述骨架 DNA 理论，指出细胞核 DNA 含量与包装紧密程度共同决定核体积，基因组大小的巨大跨度来自细胞体积的巨大跨度 [59]。更早之前，Bennett 就表明植物的细胞周期和减数分裂时长随 DNA 含量增加，一年生物种的 DNA 少于多年生物种 [7]。Gregory 认为证据更支持核型理论，即整体 DNA 直接影响细胞大小和分裂速率，成为选择的作用对象 [2]。2005 年他又综述了植物和动物中的平行格局，主张合力攻克这一谜题 [58]。Petrov 在 2002 年构建模型，把基因组大小刻画为小缺失与较长插入之间的突变平衡 [60]。Lynch 和 Conery 给出第三种非适应性解释：有效群体大小长期下降后，选择更难清除增加 DNA 的轻度有害突变，真核生物基因组扩张便是这一过程的被动结果 [8]。Whitney 和 Garland 随后加入系统发育校正重新分析，未发现 Neu 与基因组大小存在显著关联 [9]。后来比较基因组学兴起。人们得以直接研究长期的 DNA 增减。2017 年，Kapusta、Suh 和 Feschotte 分析了过去 1 亿年间的鸟类和哺乳动物，报道了支持手风琴模型的证据：转座子带来的增加会由大片段缺失抵消 [31]。2020 年，Blommaert 综述这场争论，指出基因组大小究竟中性还是受选择可能仍无定论，并强调把现代测序与实验进化结合起来 [30]。

## 15.2 预测

### 15.2.1 与基因数无关

基因组大小的变幅应远超基因数。差额应来自重复 DNA [10]。

### 15.2.2 重复序列动态

大基因组应包含许多高拷贝转座子家族和近期爆发，小基因组很少；各谱系靠小缺失和重组清除 DNA 的效率也应不同 [11, 12]。按 Petrov 的平衡模型，每个核苷酸的缺失速率越低，留存的基因组越大。动物长期大小差异应随缺失速率变化 [60]。植物中一旦插入跟不上，偏向缺失的双链断裂修复预计会让基因组缩小 [61, 62]。若重复序列只按简单模式累积，最大的种子植物基因组预计可能几乎全由重复序列构成 [33]。鸟类和哺乳动物的手风琴模型则把转座子的增加与抵消性的大片段缺失对应起来 [31]。

![图 15.5](../figures/ch15/fig15_5_genome_size_gain_loss_balance_repeats.png)

**图 15.5. 作为 DNA 增加与丢失动态平衡的基因组大小。** (a) 基因组大小是增加 DNA 的过程与去除 DNA 的过程之间的净平衡。增加包括 LTR 反转座子爆发（复制–粘贴式插入）、全基因组和片段重复以及串联重复扩张。丢失包括不等同源重组（留下孤立 LTR）、非法重组与小片段缺失，以及针对多余 DNA 的纯化选择，后者在有效群体大小（Ne）较大时最强 [11, 12, 31]。(b) 不同的结果。紧凑型基因组，如拟南芥（Arabidopsis thaliana，约 135 Mb），编码基因排列紧密，基因间区很少，转座元件含量低，较高的缺失速率或较强的清除作用使重复保持在低水平。扩张的富含重复的基因组，如玉米、针叶树或蝾螈的基因组（大于 2–20 Gb），编码基因数量相近，但分散在很大的基因间区中，并以嵌套的反转座子区块和串联重复为主。因此大基因组含有的是多得多的重复序列，而不是更多的基因，这就是用重复序列解释 C 值之谜的思路 [11, 12, 33]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [11, 12, 31, 33]。

### 15.2.3 核型效应

基因组大小应与细胞大小、细胞周期时长及其依赖性状相关，如气孔大小和密度、最短世代时间 [7, 13]。细胞必须容纳自身基因组。基因组大小因此为细胞划出下限，较小基因组应允许更小的保卫细胞、更密的气孔与叶脉排列，以及更高的单位叶面积光合速率上限（图 15.4） [64]。二倍体草本植物的几何标度约束预测，基因组大小与细胞体积呈等比例关系，细胞直径和受膜转运限制的分裂过程给出 1/3 指数，受代谢限制的过程则无此关联 [37]。

### 15.2.4 群体大小

若漂变驱动基因组扩张，经系统发育校正后，有效群体较小的谱系应有更大基因组 [8, 9]。选择效率下降时，纯化选择清除重复元件的效率应当降低。地下栉水虱科等足类已检验这一预测 [34]。

## 15.3 支持证据

### 15.3.1 变化范围

比较 500 多个物种可见，真核生物基因组大小相差 6 万倍以上，不能用基因数解释 [10]。随后对近 2 万个真核生物基因组的调查同样将跨度定在 6.1 万倍以上 [63]。植物方面，Pellicer、Fay 和 Leitch 报道 *Paris japonica* 的 1C = 152.23 pg，把被子植物的范围扩大到约 2,400 倍 [14, 15]。Fernández 等将该被子植物纪录记为 148.89 Gb/1C，并报道叉蕨 *Tmesipteris oblanceolata* 拥有更大的真核生物基因组，为 160.45 ± 0.81 Gb/1C。它比 *P. japonica* 大约 7%，约为 135 Mb 拟南芥（*Arabidopsis thaliana*）基因组的 1,190 倍（图 15.3） [63]。作者写道，这一发现把已知基因组大小范围扩大到真核生物 6.1 万倍以上、植物约 2,500 倍 [63]。植物 DNA C 值数据库及其动物、真菌对应数据库已收录 1 万多个物种的数据 [16, 17]。脊椎动物也有超大组装。现有组装已包括 320 亿碱基对的墨西哥钝口螈（*Ambystoma mexicanum*）基因组 [39]，以及澳洲肺鱼（*Neoceratodus forsteri*）的染色体级基因组，后者是已知最大的动物基因组，约为人类基因组的 14 倍 [40]。

### 15.3.2 差别来自重复序列

玉米 *Adh1* 区域里，嵌套反转录转座子占 60% 以上，至少占核 DNA 的一半 [18]。*Oryza australiensis* 没经历多倍化，却在过去 300 万年间靠新增 9 万多个反转录转座子拷贝让基因组加倍 [19]。棉属（*Gossypium*）的基因组介于 880 到 2,460 Mb，转座子占 40–65%；单个 gypsy 类反转录转座子家族 Gorge3 占了变化的主要部分，LTR 反转录转座子在该属出现后的 500 万到 1,000 万年间使基因组大小增至三倍 [20]。不过超大基因组另有格局。对横跨 0.06–148.9 Gbp 的 101 种种子植物做一致生物信息学比较揭示，约 10 Gbp 以上重复序列更替发生转变，使最大的基因组仅约 55% 为重复序列 [33]。

### 15.3.3 DNA 丢失与增加相平衡

Laupala 蟋蟀的基因组比 *Drosophila* 大 11 倍，DNA 丢失速度却慢 40 倍以上 [12]。Petrov 发现，动物基因组大小按每个核苷酸缺失速率的负 1.3 次幂标度，并将这一关系解释为大小维持在突变平衡附近的证据 [60]。水稻和拟南芥靠不等同源重组与非法重组迅速清除反转录转座子。植物大多数完整元件不到 300 万年 [21]。五种被子植物的比较显示，相同机制以不同的相对效率发挥作用，较大基因组拥有许多拷贝数超过 1 万的家族 [11]。拟南芥（*Arabidopsis thaliana*）的双链断裂修复主要经由单链退火和非同源末端连接造成 DNA 净丢失，大麦的净丢失则很弱 [62]。过去 1 亿年的鸟类和哺乳动物中，转座子的增加常由大片段缺失抵消；鸟类和蝙蝠的基因组比不能飞行的近缘种更紧凑，DNA 的增减却更活跃 [31]。

### 15.3.4 小基因组几乎没有基因间 DNA

狸藻 *Utricularia gibba* 经历过至少三次全基因组加倍，基因组却只有 82 Mb，基因数与一般植物相当，几乎没有基因间 DNA [22]。近缘食虫植物螺旋狸藻属 *Genlisea* 里，Greilhuber 等测得 *G. margaretae* 的 1C 为 63 Mb、*G. aurea* 为 64 Mb，是当时记录到的最小被子植物基因组 [65]。Fleischmann 等后来把最小值定在 *G. tuberosa*（约 61 Mb），*G. aurea* 的一些株系接近 64 Mb，其他 *Genlisea* 基因组则可达约 1,700 Mb [66]。*G. aurea* 的草图组装覆盖 43.4 Mb，对应 63.6 Mb 基因组，基因数少于 *Mimulus guttatus*，非编码区也更短 [67]。Vu 等对比了 *G. nigrocaulis*（86 Mb）和 *G. hispidula*（1,550 Mb），认为小基因组从 400–800 Mb 的祖先经反转录元件沉默和偏向缺失的双链断裂修复缩小而来，大基因组则经全基因组加倍和反转录转座而扩张 [61]。已测序拟南芥基因组约 125 Mb [68]。狸藻、最小的 *Genlisea* 基因组与拟南芥共同表明，一套植物基因可以保留在较小的基因组中（图 15.3） [22, 66, 68]。

### 15.3.5 核型效应

101 种被子植物的比较显示，基因组大小与保卫细胞长度、表皮细胞面积呈正相关，与气孔密度呈负相关 [13]。白垩纪早期，唯有开花植物经历了快速的基因组缩小，叶片得以拥有更小的细胞以及单位面积上更多的叶脉与气孔 [23]。大基因组的植物属物种较少，大基因组物种在极端环境中较少见，最大光合速率偏低 [24]。二倍体草本植物的 11 个已发表数据集显示，基因组大小与细胞大小及 S 期时长的标度关系符合几何预测 [37]。维管植物范围内，被子植物的基因组缩小重构了叶片叶肉细胞的排列，维持了二氧化碳（CO₂）扩散 [38]。Roddy 等发现，基因组大小能强烈预测分生细胞体积（R² = 0.98），对陆生维管植物最终保卫细胞体积的预测较弱（R² = 0.48）。210 种维管植物的数据显示，单位叶面积光合速率的上侧 90% 分位数随基因组大小下降，斜率为 −0.18 ± 0.03。只看被子植物，斜率几乎相同 [64]。

### 15.3.6 种内的选择

中美洲和南美洲的玉米地方品种与高地大刍草中，基因组大小和重复序列含量均随海拔平行下降。单靠群体结构无法解释这些梯度。基因组大小还与影响开花时间的细胞产生速率呈负相关（图 15.1） [25, 26]。

## 15.4 反面证据与难点

### 15.4.1 相关不等于因果

现有核型证据大多来自比较研究。乔木和灌木中，基因组大小与细胞大小的关系较弱 [13]；一项大刍草实验也是如此，那里对细胞产生速率的效应更强 [25]。二倍体草本植物的总体细胞周期时长也不符合 1/3 的几何标度预测：S 期时长符合预期的 1/3 指数，总体关系却叠加了一个反映 G1 和 G2 期时长、与基因组大小无关的阈值 [37]。

### 15.4.2 群体大小

Lynch 和 Conery 分析了从细菌到脊椎动物的约 30 个分类群，报道 Neu 解释了基因组大小变异的 66% [8, 9]。系统发育校正给出了不同结果。Whitney 和 Garland 在同一数据集中未发现 Neu（有效群体大小乘以突变率）与基因组大小、基因数、内含子大小或数目、转座子数、转座子所占比例或其他基因组特征存在显著关联，经系统发育校正的基因组大小回归 P = 0.137 [9]。他们的结论是，当时可用的数据集不支持 Ne 与这些基因组特征之间存在机制联系 [9]。不过，栉水虱科等足类向地下水生境的 11 次转变中，dN/dS（非同义替换与同义替换之比）升高，基因组大小平均增加 25%，但与多态性无相关性 [34]。细菌和真核生物中，较大细胞内单个基因的能量负担通常下降 [35]。

### 15.4.3 未必需要选择

仅靠扩增和缺失机制的活性差异，就有可能解释当前植物基因组大小的变异。这不需要选择，尽管也不排除选择 [21]。

### 15.4.4 多倍化造成混杂

全基因组加倍会改变基因组大小。多倍体基因组在染色体数、转座子活性和 DNA 丢失方面可塑性很强，比较 C 值时必须把倍性与重复序列含量分开 [27]。*Genlisea* 在同一属里呈现出两条途径：*G. hispidula* 成为异源四倍体并达到 1,550 Mb，*G. nigrocaulis* 则缩小到 86 Mb；Fleischmann 等发现该属中倍性与基因组大小并不紧密耦合 [61, 66]。加倍之后，二倍化可以再次清除 DNA，较大的 C 值并不只记录最初的染色体加倍 [27]。

## 15.5 地位与理由

### 15.5.1 地位标签及其理由

**与基因数脱钩：已验证。原因：部分验证。** 基因组大小的跨度、与基因数无关以及以重复序列和多倍化为基础，均有测序和大型数据库为证 [10, 17, 18, 20]。转座子增加与 DNA 丢失的平衡有直接证据 [11, 12, 19]。核型选择有广泛的相关性支持和少数群体水平案例 [13, 23, 25]。控制系统发育后，有效群体假说未获支持 [9]。

### 15.5.2 什么结果会改变判断

若近缘物种间出现与重复序列和倍性无关的巨大基因组大小差异，或真核生物基因数与基因组大小呈强烈正相关，已验证这一判断就会被打破。至于成因，目前仍停留在部分验证。调和相互矛盾的证据，或许能推进这一判断。Whitney 和 Garland 在 Lynch 和 Conery 所用物种中，未发现 Neu 与基因组大小之间存在经系统发育校正的关联 [9]。栉水虱科等足类向地下水生境的 11 次转变却呈现另一面：选择效率下降伴随基因组大小平均增加 25% [34]。种子植物的重复序列更替在约 10 Gbp 以上发生转变 [33]。一项覆盖维管植物的研究指出，被子植物基因组缩小关联着叶片 CO₂ 扩散 [38]。另有观点认为，营养受限环境中若持续受到快速生长选择，磷（以及最终氮）从 DNA 向 RNA 的重新分配会导致真核生物的基因组精简 [36]。Blommaert 强调把测序与实验进化结合起来 [30]。

## 15.6 植物、作物与葡萄

### 15.6.1 植物是最好的检验对象

植物基因组大小相差约 2,500 倍。下限是约 61 Mb 的紧凑狸藻科基因组，上限达 160.45 Gb 的 *Tmesipteris oblanceolata*，植物数据同时揭示了基因组大小与气孔、细胞大小、世代时间和生态的关联（图 15.3） [7, 13, 24, 63, 66]。

### 15.6.2 玉米

玉米基因组庞大且富含重复序列 [18]。地方品种的基因组小于大刍草，在玉米中还随海拔升高而缩小 [26]。Bilinski 等指出，这对应着通过细胞分裂速率作用于开花时间的选择（图 15.1） [25]。26 个不同玉米品系的组装揭示了总基因集中的高度变异 [50]。Mo17 的 2,178.6 Mb 完整组装解析了全部十个着丝粒和一个 26.8 Mb 的核仁组织区 [45]。

### 15.6.3 水稻和棉花

反转录转座子爆发能成倍撑大基因组。它让 *O. australiensis* 的基因组加倍 [19]，也使 *Gossypium* 谱系的基因组大小增至三倍 [20]。栽培稻（*Oryza sativa*）由 33 份不同材料构建的泛基因组则发现了 171,072 个结构变异和 25,549 个基因拷贝数变异 [52]。

### 15.6.4 葡萄

葡萄参考基因组取自由 Pinot Noir 衍生的 PN40024 系，揭示了开花植物主要类群共有的古六倍化 [28]。第一版组装总长 487 Mb，接近先前报道的 475 Mb 基因组大小，未发现近期全基因组加倍；三种方法估计 41.4% 的序列由重复序列或转座子 DNA 组成 [28]。PN40024 的无缺口组装比第一版长 69 Mb，其中 67% 注释为重复序列 [29]。葡萄基因组大小居中。它大于拟南芥或狸藻，远小于玉米，重复序列比例可观 [28, 29]。Chardonnay、Cabernet Sauvignon 和野生祖先中的结构变异受到强烈纯化选择，但在克隆品种里以隐性杂合子的形式累积 [55]。九个北美野生葡萄基因组构建的超级泛基因组捕获了种内和种间的单倍型变异 [56]。在无性繁殖作物中，单株植物新出现的转座子插入或缺失会复制到所有插条中，体细胞重复序列变化因此可区分同一品种的不同克隆；测量这些变化需要几个克隆的长读长组装。

## 15.7 用公开数据检验

### 15.7.1 数据

公开数据主要来自三类渠道。一是植物 DNA C 值数据库 [17] 与动物、真菌数据库 [16]，二是带重复序列注释的基因组组装，三是群体的流式细胞术和低覆盖测序数据 [25]。

### 15.7.2 工具

重复序列含量可用 RepeatMasker、EDTA 或 RepeatExplorer 估计；LTR 插入时间依据两个长末端重复之间的分歧推算 [21]。跨物种分析还需系统发育比较方法。常见做法如系统发育广义最小二乘 [9]。

### 15.7.3 分析

(1) 在近缘物种中把基因组大小拆分为基因、各重复家族和其他 DNA [20]。(2) 估计 LTR 插入时间和缺失速率 [11, 21]。(3) 控制群体结构后，在种内检验基因组大小与细胞大小或环境的关系 [25]。配套脚本对应三张图。[`scripts/ch15_c_value_figures.py`](../scripts/ch15_c_value_figures.py) 模拟插入和缺失下的基因组大小（图 15.2）；[`scripts/fig15_3_plant_genome_size_spectrum.py`](../scripts/fig15_3_plant_genome_size_spectrum.py) 绘制从紧凑到巨大的植物基因组已发表 1C 值（图 15.3）；[`scripts/fig15_4_equilibrium_and_nucleotype.py`](../scripts/fig15_4_equilibrium_and_nucleotype.py) 绘制突变平衡与核型效应示意图（图 15.4）。

### 15.7.4 什么结果会推翻这一理论

两种情形会推翻该理论的描述性部分。其一，近缘物种间出现与重复序列和倍性无关的巨大基因组大小差异；其二，真核生物中基因数与基因组大小呈强烈正相关。

## 15.8 近年新发现（2015–2026）

### 15.8.1 完整组装补全了以前缺失的重复序列

人类端粒到端粒（T2T）联盟发布了 T2T-CHM13 完整序列，总长 30.55 亿碱基对。它填补了自 2000 年以来尚未完成的其余 8% 部分，除 Y 染色体外其余染色体全部无缺口；新增近 2 亿个碱基对，含 1956 个预测基因（其中 99 个预测为蛋白质编码基因），并补全了着丝粒卫星序列、近期片段重复及五条近端着丝粒染色体的短臂 [41]。T2T-CHM13 图谱表明，着丝粒周边和着丝粒重复序列占人类基因组的 6.2%（189.9 兆碱基），揭示了数兆碱基级的重排、与着丝粒位置相关的分层重复扩增以及 X 染色体着丝粒的高度变异 [42]。片段重复占新增序列的近三分之一，将人类这一估计比例从 5.4% 提高到 7.0%（2.18 亿个碱基对）；新解析的 68.3 Mbp 中，有 91% 更好地代表了 268 个人类基因组中的拷贝数变异 [43]。植物完整组装同样补齐了缺口。超长读长解析出拟南芥全部五个着丝粒，表明其中存在序列均一化、反转录转座子打断和抑制性 DNA 甲基化 [44]。玉米品系 Mo17 的 2,178.6 Mb 组装使每条染色体成为单一重叠群，解析了最长达 235 kb 的 TAG 重复阵列、含 2,974 个 45S rDNA 拷贝及转座子插入的 26.8 Mb 核仁组织区，以及全部十个着丝粒 [45]。

超大基因组的组装也在推进。长读长与光学图谱组装出 320 亿碱基对的墨西哥钝口螈（*Ambystoma mexicanum*）基因组；其内含子和基因间区扩张主要归因于长末端重复反转录元件增殖，同时有证据表明发育基因的内含子大小受到约束 [39]。染色体级的澳洲肺鱼（*Neoceratodus forsteri*）组装约为人类基因组的 14 倍，庞大体积主要来自约 90% 为重复序列（主要是长散在核元件）的巨大基因间区和内含子，其活跃转座子的扩增方式与蝾螈不同 [40]。对横跨 0.06–148.9 Gbp 的 101 种种子植物做一致分析表明，约 10 Gbp 以上重复序列更替发生根本性转变，使最大基因组仅约 55% 为重复序列 [33]。2024 年，流式细胞术测得 *Tmesipteris oblanceolata* 为 160.45 Gb/1C，超过被子植物纪录 *Paris japonica* [63]。

### 15.8.2 泛基因组揭示物种内的结构变异

单一参考基因组往往不够用。覆盖细菌到人类的综述指出，这一局限推动了泛基因组的发展 [48]。植物学综述同样指出，单一参考基因组会遗漏种内多样性，可变基因类群通常富集于生物和非生物胁迫注释 [49]。对 15 个人类基因组的长读长测序解析了 99,604 个插入、缺失和倒位 [47]。人类泛基因组参考联盟基于 47 个分相二倍体组装构建了人类泛基因组参考，相比 GRCh38 新增 1.19 亿个碱基对的常染色质多态性序列和 1,115 个基因重复，使短读长小变异错误减少 34%，每个单倍型的结构变异增加 104% [46]。

作物泛基因组也积累了大批案例。26 个玉米品系在核心集外呈现高度基因集变异，有助性状定位 [50]。由 26 个组装加 3 个早期基因组构建的大豆泛基因组，完成了 2,898 份材料的基因分型 [51]。包含 33 份材料的水稻泛基因组发现了 171,072 个结构变异和 25,549 个基因拷贝数变异，检出了单一参考基因组 SNP 流程遗漏的性状相关变异 [52]。100 个不同番茄品系的纳米孔测序捕获了 238,490 个结构变异；结合数量遗传学与基因组编辑表明，多个改变基因剂量和表达水平的结构变异改变了果实风味、大小和产量，四个结构变异间的上位性也让一种采收性状得以引入 [53]。20 个大麦组装编目了有无变异并揭示大量大型倒位多态性，对 300 份种质库材料的全基因组鸟枪法测序则用于发掘可做数量遗传分析的结构变异 [54]。葡萄 Chardonnay 中，按结构变异判断每七个基因就有一个呈半合子；尽管存在纯化选择，这些结构变异仍在克隆谱系中以隐性杂合子的形式累积 [55]。九个北美野生葡萄基因组构成超级泛基因组，捕获了种内和种间的单倍型变异，据此开展的泛基因组范围关联分析识别出与耐盐性相关的位点 [56]。

## 15.9 常见错误

- 把基因组大小当作复杂性或基因数的标尺 [10]。
- 比较物种间 C 值，却不把多倍化与重复序列含量分开 [27]。
- 对基因组大小做比较分析，却省略系统发育校正 [9]。
- 认定大基因组全是垃圾或全有功能。C 值之谜讨论非编码 DNA 的成因和影响，不对功能下定论 [2]。

## 15.10 未解决的问题

### 15.10.1 植物基因组大小的变异中，有多少是由对细胞大小和发育的选择塑造的，又有多少只是机制的结果？

扩增和缺失机制的差异，有可能在不需要选择的前提下解释当前植物基因组大小的变异。但这并不排除选择 [21]。玉米和高地大刍草的平行海拔梯度却指向选择作用：较小基因组对应更快的细胞产生和开花时间 [25]。二倍体草本植物中，基因组大小符合细胞大小与 S 期时长的几何标度，却不符合总细胞周期时长的标度 [37]。覆盖维管植物的研究也发现，被子植物基因组缩小重构了叶片叶肉排列，利于 CO₂ 扩散 [38]。

### 15.10.2 为什么有些谱系丢失 DNA 快，有些慢？

不同谱系丢失 DNA 的快慢悬殊。Laupala 蟋蟀的 DNA 丢失速度比 *Drosophila* 慢 40 倍以上 [12]。五种被子植物中，重组与缺失机制以不同的相对效率发挥作用 [11]。1 亿年间的鸟类和哺乳动物里，转座子增加与大片段缺失彼此平衡，基因组更紧凑的鸟类和蝙蝠更替反而更活跃 [31]。种子植物在约 10 Gbp 以上出现重复序列更替转变 [33]。动物中，甲基化和小 RNA 很可能抑制转座子活性 [32]。

### 15.10.3 控制系统发育和机制之后，有效群体大小还重要吗？

Lynch 和 Conery 提出，有效群体大小下降会让轻度有害的 DNA 插入得以累积 [8]。系统发育校正却不支持这一关联。Whitney 和 Garland 在该数据集中未发现 Neu 与基因组大小存在显著关联 [9]。栉水虱科等足类向地下水生境的 11 次转变则呈现不同格局：全转录组范围的 dN/dS 更高，基因组大小平均增加 25%，但与多态性无相关性 [34]。能量计算还发现，单个基因的成本在较大细胞中通常下降 [35]。

### 15.10.4 同一葡萄品种的不同克隆之间，重复序列差异有多大？

葡萄基因组含有可观的重复序列。PN40024 的无缺口组装比第一版增加 69 Mb，67% 的序列注释为重复序列 [29]。对 Chardonnay、Cabernet Sauvignon 和野生祖先的比较表明，结构变异面临强烈纯化选择，但在无性繁殖谱系中以隐性杂合子的形式累积 [55]。九个北美野生葡萄基因组构建的超级泛基因组进一步捕获了种内和种间的单倍型变异 [56]。

### 15.10.5 是否存在一个因果模型解释为何有些基因组很大而有些很小？

Gregory 指出，真核生物基因组大小变异及其非随机分布的来源仍不清楚 [2]。现有机制各自只能解释一面。植物中，扩增与缺失差异有可能在不需要选择的情况下解释基因组大小变异 [21]；鸟类和哺乳动物符合转座子增加与大片段缺失间的手风琴平衡 [31]；约 10 Gbp 以上的种子植物出现重复序列更替转变 [33]；161 种动物中，基因组大小关联着受缺失、甲基化和小 RNA 平衡的转座子动态 [32]。群体大小方面的证据同样分歧：Lynch 和 Conery 诉诸有效群体大小 [8]，系统发育校正复分析却未发现与 Neu 的关联 [9]，而地下等足类又显示较低的选择效率伴随重复序列驱动的扩张 [34]。另有观点提出，磷和氮的重新分配是真核生物基因组精简的一条途径 [36]。Blommaert 指出，中性与选择之争可能仍无定论 [30]。

### 15.10.6 分类群之间，转座元件与多倍化谁主导基因组大小变化？

转座子动态与全基因组加倍都会改变基因组大小，二者在不同分类群中的相对权重尚未解决。没有多倍化，反转录转座子爆发就让 *Oryza australiensis* 的基因组加倍 [19]，也使 *Gossypium* 谱系的基因组大小增至三倍 [20]。五种被子植物里，大基因组携带许多拷贝数超过 1 万的反转录转座子家族 [11]；水稻和拟南芥则靠不等同源重组和非法重组迅速清除完整元件 [21]。多倍化是另一股力量。全基因组加倍会改变基因组大小，让多倍体基因组在染色体数、转座子活性和 DNA 丢失方面具有可塑性 [27]。约 10 Gbp 以上的种子植物出现重复序列更替转变 [33]；161 种动物的基因组大小与转座子的扩增或收缩相关 [32]；鸟类和哺乳动物则维持着转座子增加与大片段缺失的平衡 [31]。

### 15.10.7 基因组大小是否通过细胞大小和细胞周期长度成为适应？

植物的细胞周期和减数分裂时长随 DNA 含量增加，一年生植物携带的 DNA 少于多年生植物 [7]。101 种被子植物中，基因组大小与细胞大小正相关、与气孔密度负相关，不过乔木和灌木中的关联较弱 [13]。大基因组物种在极端环境中较少见，最大光合速率较低 [24]。白垩纪早期的基因组缩小，让植物长出更小的细胞以及更密集的叶脉和气孔 [23]。覆盖维管植物的研究表明，被子植物基因组缩小重构了叶片叶肉排列，利于 CO₂ 扩散 [38]。玉米和大刍草的梯度中，较小基因组对应更快的细胞产生 [25]。但标度预测并不完全成立。二倍体草本植物的细胞周期时长偏离 1/3 标度，其中包含一个反映 G1/G2 期时长、与基因组大小无关的阈值 [37]。另有观点认为，营养受限环境中若持续受到快速生长选择，磷和氮从 DNA 向 RNA 的重新分配会导致基因组精简 [36]。

## 图

![图 15.1](../figures/ch15/published/bilinski2018_fig1.png)

**图 15.1.** *Zea* 各类群中基因组大小和重复序列含量随海拔的变化。(A-D) 来自中美洲（MA）或南美洲（SA）的玉米地方品种。(E-H) 高地大刍草 *Z. mays* ssp. *mexicana*，只包括海拔 2000 m 以上、没有混合的群体。(A,E) 全基因组大小，(B,F) 转座子总含量，(C,G) 180 bp knob 重复含量，(D,H) TR1 knob 重复含量。虚线为最佳拟合线性回归。原样转载自 Bilinski P, Albert PS, Berg JJ, et al. (2018) Parallel altitudinal clines reveal trends in adaptive evolution of genome size in *Zea mays*. *PLoS Genetics* 14:e1007162, Figure 1. https://doi.org/10.1371/journal.pgen.1007162。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 15.2](../figures/ch15/fig15_2_genome_size_balance.png)

**图 15.2.** (a) 三个谱系在 1,000 万年间的模拟单倍体基因组大小，三者都有相同的 60 Mb 基因和单拷贝 DNA。转座子插入随机到来（平均每百万年 50 Mb），重复 DNA 被小缺失清除，半衰期为 100 万年（A）或 2,000 万年（B）；谱系 C 是在 400 万年时有一次 600 Mb 新拷贝爆发的 A。(b) 模型说明了什么。用 [`scripts/ch15_c_value_figures.py`](../scripts/ch15_c_value_figures.py) 生成，随机种子 20261126。

![图 15.3](../figures/ch15/fig15_3_plant_genome_size_spectrum.png)

**图 15.3.** 从紧凑到巨大的植物基因组已发表单倍体基因组大小，横轴为对数标度。*Genlisea tuberosa* 约 61 Mb [66]；*G. aurea* 63.6 Mb [67]；*Utricularia gibba* 82 Mb [22]；拟南芥（*Arabidopsis thaliana*）约 125 Mb [68]；葡萄（*Vitis vinifera*）475 Mb [28]；*Paris japonica* 148.89 Gb 和 *Tmesipteris oblanceolata* 160.45 Gb [63]。这些数值来自不同论文和方法，不是同一套比较数据集。用 [`scripts/fig15_3_plant_genome_size_spectrum.py`](../scripts/fig15_3_plant_genome_size_spectrum.py) 生成。

![图 15.4](../figures/ch15/fig15_4_equilibrium_and_nucleotype.png)

**图 15.4.** (a) Petrov 突变平衡论证的示意图：较长插入造成的 DNA 总增加按基因组大小的四分之一次幂上升，小缺失造成的 DNA 总丢失线性上升，因此两种速率在一个平衡大小处相遇。坐标为任意单位；指数依据 [60]。(b) 核型效应路径的示意图：基因组大小为细胞大小设定下限，较小的基因组允许更小的保卫细胞以及更密的气孔和叶脉，单位叶面积光合速率的上限可以升高 [13, 64]。用 [`scripts/fig15_4_equilibrium_and_nucleotype.py`](../scripts/fig15_4_equilibrium_and_nucleotype.py) 生成。

## 补充图（开放来源）

下面的图来自开放获取论文、Wikimedia Commons 和公有领域来源。每条图注都写明了出处和许可。

![图 15.6](../figures/external/GAP_ch15_te_dynamics_genome_expansion_contraction_simulation.png)

**图 15.6.** PrinTE 前向模拟：转座元件的插入与删除如何推动基因组大小的扩张与收缩（模拟结果）。 原样转载自 Benson CW, Chen TH, Thomson SJ, Deng CH, Ou S (2026) PrinTE: a forward simulation framework for studying the role of transposable elements in genome expansion and contraction. *Nature Communications*, Fig. 3. https://doi.org/10.1038/s41467-026-78884-0。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

## 参考文献

1. Mirsky AE, Ris H (1951) The desoxyribonucleic acid content of animal cells and its evolutionary significance. *Journal of General Physiology* 34:451-462. https://doi.org/10.1085/jgp.34.4.451
2. Gregory TR (2001) Coincidence, coevolution, or causation? DNA content, cell size, and the C-value enigma. *Biological Reviews of the Cambridge Philosophical Society* 76:65-101. https://doi.org/10.1017/S1464793100005595
3. Petrov DA (2001) Evolution of genome size: new approaches to an old problem. *Trends in Genetics* 17:23-28. https://doi.org/10.1016/S0168-9525(00)02157-0
4. Orgel LE, Crick FHC (1980) Selfish DNA: the ultimate parasite. *Nature* 284:604-607. https://doi.org/10.1038/284604a0
5. Doolittle WF, Sapienza C (1980) Selfish genes, the phenotype paradigm and genome evolution. *Nature* 284:601-603. https://doi.org/10.1038/284601a0
6. Cavalier-Smith T (1978) Nuclear volume control by nucleoskeletal DNA, selection for cell volume and cell growth rate, and the solution of the DNA C-value paradox. *Journal of Cell Science* 34:247-278. https://doi.org/10.1242/jcs.34.1.247
7. Bennett MD (1972) Nuclear DNA content and minimum generation time in herbaceous plants. *Proceedings of the Royal Society of London. Series B. Biological Sciences* 181:109-135. https://doi.org/10.1098/rspb.1972.0042
8. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
9. Whitney KD, Garland T (2010) Did Genetic Drift Drive Increases in Genome Complexity? *PLoS Genetics* 6:e1001080. https://doi.org/10.1371/journal.pgen.1001080
10. Elliott TA, Gregory TR (2015) What’s in a genome? The C-value enigma and the evolution of eukaryotic genome content. *Philosophical Transactions of the Royal Society B: Biological Sciences* 370:20140331. https://doi.org/10.1098/rstb.2014.0331
11. Vitte C, Bennetzen JL (2006) Analysis of retrotransposon structural diversity uncovers properties and propensities in angiosperm genome evolution. *Proceedings of the National Academy of Sciences* 103:17638-17643. https://doi.org/10.1073/pnas.0605618103
12. Petrov DA, Sangster TA, Johnston JS, et al. (2000) Evidence for DNA Loss as a Determinant of Genome Size. *Science* 287:1060-1062. https://doi.org/10.1126/science.287.5455.1060
13. Beaulieu JM, Leitch IJ, Patel S, et al. (2008) Genome size is a strong predictor of cell size and stomatal density in angiosperms. *New Phytologist* 179:975-986. https://doi.org/10.1111/j.1469-8137.2008.02528.x
14. Pellicer J, Fay MF, Leitch IJ (2010) The largest eukaryotic genome of them all? *Botanical Journal of the Linnean Society* 164:10-15. https://doi.org/10.1111/j.1095-8339.2010.01072.x
15. Pellicer J, Hidalgo O, Dodsworth S, et al. (2018) Genome Size Diversity and Its Impact on the Evolution of Land Plants. *Genes* 9:88. https://doi.org/10.3390/genes9020088
16. Gregory TR, Nicol JA, Tamm H, et al. (2007) Eukaryotic genome size databases. *Nucleic Acids Research* 35:D332-D338. https://doi.org/10.1093/nar/gkl828
17. Pellicer J, Leitch IJ (2020) The Plant DNA C‐values database (release 7.1): an updated online repository of plant genome size data for comparative studies. *New Phytologist* 226:301-305. https://doi.org/10.1111/nph.16261
18. SanMiguel P, Tikhonov A, Jin YK, et al. (1996) Nested Retrotransposons in the Intergenic Regions of the Maize Genome. *Science* 274:765-768. https://doi.org/10.1126/science.274.5288.765
19. Piegu B, Guyot R, Picault N, et al. (2006) Doubling genome size without polyploidization: Dynamics of retrotransposition-driven genomic expansions in Oryza australiensis , a wild relative of rice. *Genome Research* 16:1262-1269. https://doi.org/10.1101/gr.5290206
20. Hawkins JS, Kim H, Nason JD, et al. (2006) Differential lineage-specific amplification of transposable elements is responsible for genome size variation in Gossypium. *Genome Research* 16:1252-1261. https://doi.org/10.1101/gr.5282906
21. Bennetzen JL, Ma J, Devos KM (2005) Mechanisms of Recent Genome Size Variation in Flowering Plants. *Annals of Botany* 95:127-132. https://doi.org/10.1093/aob/mci008
22. Ibarra-Laclette E, Lyons E, Hernández-Guzmán G, et al. (2013) Architecture and evolution of a minute plant genome. *Nature* 498:94-98. https://doi.org/10.1038/nature12132
23. Simonin KA, Roddy AB (2018) Genome downsizing, physiological novelty, and the global dominance of flowering plants. *PLOS Biology* 16:e2003706. https://doi.org/10.1371/journal.pbio.2003706
24. Knight CA, Molinari NA, Petrov DA (2005) The Large Genome Constraint Hypothesis: Evolution, Ecology and Phenotype. *Annals of Botany* 95:177-190. https://doi.org/10.1093/aob/mci011
25. Bilinski P, Albert PS, Berg JJ, et al. (2018) Parallel altitudinal clines reveal trends in adaptive evolution of genome size in Zea mays. *PLOS Genetics* 14:e1007162. https://doi.org/10.1371/journal.pgen.1007162
26. Díez CM, Gaut BS, Meca E, et al. (2013) Genome size variation in wild and cultivated maize along altitudinal gradients. *New Phytologist* 199:264-276. https://doi.org/10.1111/nph.12247
27. Leitch AR, Leitch IJ (2008) Genomic Plasticity and the Diversity of Polyploid Plants. *Science* 320:481-483. https://doi.org/10.1126/science.1153585
28. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
29. Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10:uhad061. https://doi.org/10.1093/hr/uhad061
[30] Blommaert J (2020) Genome size evolution: towards new model systems for old questions. *Proceedings of the Royal Society B: Biological Sciences* 287. https://doi.org/10.1098/rspb.2020.1441
[31] Kapusta A, Suh A, Feschotte C (2017) Dynamics of genome size evolution in birds and mammals. *Proceedings of the National Academy of Sciences* 114. https://doi.org/10.1073/pnas.1616702114
[32] Canapa A, Barucca M, Biscotti MA, et al. (2016) Transposons, Genome Size, and Evolutionary Insights in Animals. *Cytogenetic and Genome Research* 147:217-239. https://doi.org/10.1159/000444429
[33] Novák P, Guignard MS, Neumann P, et al. (2020) Repeat-sequence turnover shifts fundamentally in species with large genomes. *Nature Plants* 6:1325-1329. https://doi.org/10.1038/s41477-020-00785-x
[34] Lefébure T, Morvan C, Malard F, et al. (2017) Less effective selection leads to larger genomes. *Genome Research* 27:1016-1028. https://doi.org/10.1101/gr.212589.116
[35] Lynch M, Marinov GK (2015) The bioenergetic costs of a gene. *Proceedings of the National Academy of Sciences* 112:15690-15695. https://doi.org/10.1073/pnas.1514974112
[36] Hessen DO, Jeyasingh PD, Neiman M, et al. (2010) Genome streamlining and the elemental costs of growth. *Trends in Ecology & Evolution* 25:75-80. https://doi.org/10.1016/j.tree.2009.08.004
[37] Šímová I, Herben T (2012) Geometrical constraints in the scaling relationships between genome size, cell size and cell cycle length in herbaceous plants. *Proceedings of the Royal Society B: Biological Sciences* 279:867-875. https://doi.org/10.1098/rspb.2011.1284
[38] Théroux-Rancourt G, Roddy AB, Earles JM, et al. (2021) Maximum CO 2 diffusion inside leaves is limited by the scaling of cell size and genome size. *Proceedings of the Royal Society B: Biological Sciences* 288:20203145. https://doi.org/10.1098/rspb.2020.3145
[39] Nowoshilow S, Schloissnig S, Fei JF, et al. (2018) The axolotl genome and the evolution of key tissue formation regulators. *Nature* 554:50-55. https://doi.org/10.1038/nature25458
[40] Meyer A, Schloissnig S, Franchini P, et al. (2021) Giant lungfish genome elucidates the conquest of land by vertebrates. *Nature* 590:284-289. https://doi.org/10.1038/s41586-021-03198-8
[41] Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
[42] Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376. https://doi.org/10.1126/science.abl4178
[43] Vollger MR, Guitart X, Dishuck PC, et al. (2022) Segmental duplications and their variation in a complete human genome. *Science* 376:eabj6965. https://doi.org/10.1126/science.abj6965
[44] Naish M, Alonge M, Wlodzimierz P, et al. (2021) The genetic and epigenetic landscape of the Arabidopsis centromeres. *Science* 374. https://doi.org/10.1126/science.abi7489
[45] Chen J, Wang Z, Tan K, et al. (2023) A complete telomere-to-telomere assembly of the maize genome. *Nature Genetics* 55:1221-1231. https://doi.org/10.1038/s41588-023-01419-6
[46] Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
[47] Audano PA, Sulovari A, Graves-Lindsay TA, et al. (2019) Characterizing the Major Structural Variant Alleles of the Human Genome. *Cell* 176:663-675.e19. https://doi.org/10.1016/j.cell.2018.12.019
[48] Sherman RM, Salzberg SL (2020) Pan-genomics in the human genome era. *Nature Reviews Genetics* 21:243-254. https://doi.org/10.1038/s41576-020-0210-7
[49] Bayer PE, Golicz AA, Scheben A, et al. (2020) Plant pan-genomes are the new reference. *Nature Plants* 6:914-920. https://doi.org/10.1038/s41477-020-0733-0
[50] Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
[51] Liu Y, Du H, Li P, et al. (2020) Pan-Genome of Wild and Cultivated Soybeans. *Cell* 182:162-176.e13. https://doi.org/10.1016/j.cell.2020.05.023
[52] Qin P, Lu H, Du H, et al. (2021) Pan-genome analysis of 33 genetically diverse rice accessions reveals hidden genomic variations. *Cell* 184:3542-3558.e16. https://doi.org/10.1016/j.cell.2021.04.046
[53] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
[54] Jayakodi M, Padmarasu S, Haberer G, et al. (2020) The barley pan-genome reveals the hidden legacy of mutation breeding. *Nature* 588:284-289. https://doi.org/10.1038/s41586-020-2947-8
[55] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[56] Cochetel N, Minio A, Guarracino A, et al. (2023) A super-pangenome of the North American wild grape species. *Genome Biology* 24:290. https://doi.org/10.1186/s13059-023-03133-2
57. Thomas CA (1971) The genetic organization of chromosomes. *Annual Review of Genetics* 5:237-256. https://doi.org/10.1146/annurev.ge.05.120171.001321
58. Gregory TR (2005) The C-value enigma in plants and animals: a review of parallels and an appeal for partnership. *Annals of Botany* 95:133-146. https://doi.org/10.1093/aob/mci009
59. Cavalier-Smith T (2005) Economy, speed and size matter: evolutionary forces driving nuclear genome miniaturization and expansion. *Annals of Botany* 95:147-175. https://doi.org/10.1093/aob/mci010
60. Petrov DA (2002) Mutational equilibrium model of genome size evolution. *Theoretical Population Biology* 61:531-544. https://doi.org/10.1006/tpbi.2002.1605
61. Vu GTH, Schmutzer T, Bull F, et al. (2015) Comparative genome analysis reveals divergent genome size evolution in a carnivorous plant genus. *The Plant Genome* 8. https://doi.org/10.3835/plantgenome2015.04.0021
62. Vu GTH, Cao HX, Reiss B, et al. (2017) Deletion-bias in DNA double-strand break repair differentially contributes to plant genome shrinkage. *New Phytologist* 214:1712-1721. https://doi.org/10.1111/nph.14490
63. Fernández P, Amice R, Bruy D, et al. (2024) A 160 Gbp fork fern genome shatters size record for eukaryotes. *iScience* 27:109889. https://doi.org/10.1016/j.isci.2024.109889
64. Roddy AB, Théroux-Rancourt G, Abbo T, et al. (2020) The scaling of genome size and cell size limits maximum rates of photosynthesis with implications for ecological strategies. *International Journal of Plant Sciences* 181:75-87. https://doi.org/10.1086/706186
65. Greilhuber J, Borsch T, Müller K, et al. (2006) Smallest angiosperm genomes found in Lentibulariaceae, with chromosomes of bacterial size. *Plant Biology* 8:770-777. https://doi.org/10.1055/s-2006-924101
66. Fleischmann A, Michael TP, Rivadavia F, et al. (2014) Evolution of genome size and chromosome number in the carnivorous plant genus Genlisea (Lentibulariaceae), with a new estimate of the minimum genome size in angiosperms. *Annals of Botany* 114:1651-1663. https://doi.org/10.1093/aob/mcu189
67. Leushkin EV, Sutormin RA, Nabieva ER, et al. (2013) The miniature genome of a carnivorous plant Genlisea aurea contains a low number of genes and short non-coding sequences. *BMC Genomics* 14:476. https://doi.org/10.1186/1471-2164-14-476
68. The Arabidopsis Genome Initiative (2000) Analysis of the genome sequence of the flowering plant Arabidopsis thaliana. *Nature* 408:796-815. https://doi.org/10.1038/35048692
