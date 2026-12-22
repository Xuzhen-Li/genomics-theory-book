# 第 11 章 Muller 棘轮与有性生殖的优势

**地位：Muller 棘轮在不重组基因组中已验证；有性生殖的优势部分验证。** 在小的无性群体中，携带有害突变最少的那一类基因组会因漂变丢失且无法重建；这种棘轮已在 RNA 病毒、细菌和新生 Y 染色体的实验中得到验证，在内共生菌、线粒体以及无性动植物中也表现为有害变化积累更快。有性生殖之所以得以维持，是因为重组帮助了选择（对抗有害突变、促进有利突变或对抗寄生者），这一点有实验支持；但在自然界中哪种机制强到足以支付有性生殖的两倍代价尚无定论，而且若干无性谱系并没有显示多余的负荷。

本仓库相关条目：[muller-ratchet](../../theories/muller-ratchet/THEORY.md)、[organelle-plastid-muller-ratchet](../../theories/organelle-plastid-muller-ratchet/THEORY.md)、[two-fold-cost-of-sex](../../theories/two-fold-cost-of-sex/THEORY.md)、[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[clonal-interference](../../theories/clonal-interference/THEORY.md)、[mutation-accumulation](../../theories/mutation-accumulation/THEORY.md)、[meselson-effect](../../theories/meselson-effect/THEORY.md)、[y-chromosome-degeneration](../../theories/y-chromosome-degeneration/THEORY.md)、[diplontic-selection](../../theories/diplontic-selection/THEORY.md)、[breakage-fusion-bridge](../../theories/breakage-fusion-bridge/THEORY.md)、[chimera-tunica-corpus-meristem-layers](../../theories/chimera-tunica-corpus-meristem-layers/THEORY.md)。

## 11.1 内容与历史

### 11.1.1 理论的陈述

Muller 在 1932 年提出，有性生殖可以把出现在不同谱系中的有利突变组合起来；他又在 1964 年提出，没有重组的群体会不可逆地积累有害突变：一旦每个基因组都至少带有一个突变，无突变类只能靠回复突变恢复 [1, 104]。Haigh 定量分析了棘轮。在适合度相乘时，大型单倍体群体的突变–选择平衡使突变数呈均值为 U/s 的泊松分布，因此负荷最少类的期望大小是 n0 = N exp(−U/s)，其中 N 为群体大小，U 为基因组有害突变率，s 为选择系数 [3]。一次转动就是这一类的随机丢失。Gessler 表明，当 n0 < 1 时，离散的负荷最少类甚至不能作为确定性平衡被维持，突变压力本身就会去掉最优类 [117]。Felsenstein 表明，关于重组是否有利的长期争论取决于群体大小：有限群体模型发现了优势，无限群体模型则没有，因为优势来自打破由漂变产生的随机连锁不平衡，即 Hill–Robertson 效应 [2]。Hill 和 Robertson 早在 1966 年就表明，在有限群体中，当一个连锁位点也处于选择之下时，另一位点上的选择效率会下降 [65]。Barton 随后计算，连锁的有害突变会使一个弱有利等位基因的固定概率大约降至原来的 exp(−2U/R)，其中 R 是以摩尔根计的图谱长度（图 11.4） [66]。

Fisher–Muller 论证是关于有利突变的对应主张。在无性群体中，两个有利突变只有当其中一个出现在携带另一个突变的个体的后代中时才能都被纳入；重组可以把出现在不同背景上的突变组合起来 [104, 108]。Crow 和 Kimura 把这一优势写成公式，并发现当双突变体比任一单突变体更有利、效应较小、突变较频繁且群体较大时，这一优势最大 [108]。Maynard Smith 表明，这一优势取决于变异如何产生：如果在均匀环境中仅由突变提供变异，有性生殖不一定加快适应；而由不同环境中不同选择维持的变异，可以使有性生殖变得有利 [109]。

然而，解释有性生殖的持续存在面临沉重的群体统计学代价：在雌雄异体且性比相等的异交群体中，Maynard Smith 推论，无性雌性避免了在雄性后代上的投入，若其他条件相同，这会产生预期的两倍“雄性代价” [72, 73]。在一项实验中，天然混合群体里无性螺类频率的上升与两倍代价的预测值高度吻合 [50]。如果存在这种量级的代价，有性生殖的益处就必须足够大，它才能演化出来并得以维持 [45, 67]。

### 11.1.2 历史与关键论文

此后出现了关于有性生殖优势的其他理论以及对连锁选择的细化。Pamilo、Nei 和 Li 在 1987 年表明，有性和无性群体积累有利和有害突变的速率取决于突变数的方差，而重组能部分恢复被选择降低的方差 [115]。Kondrashov 在 1982 年和 1984 年提出，协同上位——即每增加一个有害突变，适合度下降得比上一个更多——使有性群体比无性群体更有效地清除突变，并且当基因组有害突变率很高时，这一优势可以抵消两倍代价 [69, 70]。他 1988 年发表于 Nature 的论文重述了确定性突变假说：如果每个基因组每代的有害突变率超过 1，有性群体中对这些突变更高效的选择就可能维持有性生殖 [6]。在适合度相乘的无限单倍体模型中，突变–选择平衡时的平均适合度是 exp(−U)，与群体是否重组无关；因此有性生殖的优势需要上位或有限群体 [6, 88]。Charlesworth 在 1990 年表明，仅有突变–选择平衡并不会自动有利于有性生殖，除非存在上位或其他相互作用 [88]。Lynch 和 Gabriel 在 1990 年描述了突变熔毁，Lynch 等在 1993 年再次陈述：适合度下降使群体变小，进而使棘轮加速 [5, 113]。Gabriel、Lynch 和 Bürger 随后把棘轮与灭绝时间连在一起，并发现中等大小的选择系数可以使这一时间最短 [114]。Stephan、Chao 和 Smale 推导了转动速率的扩散近似，并区分了等待时间随 n0 线性增长的区间与更接近指数增长的区间 [68]。Higgs 和 Woodcock 把棘轮速率与突变数分布的矩以及无性群体的谱系联系在一起 [116]。Peck 在 1994 年表明，在很大的无性群体中，频繁的有害突变使新的有利突变更容易丢失，因此有性群体能够适应得更快，即“垃圾中的红宝石”效应 [7]。Kondrashov 在 1994 年提出，足够强的协同上位可以使棘轮停下，因为随着突变积累，负荷最少类会增大 [129]；后来用效应分布做的工作发现，这种停顿并不普遍 [28]。Otto 和 Barton 分析了重组如何解除由连锁选择位点造成的自然选择限制 [87]。West、Lively 和 Read 在 1999 年认为，突变机制和环境机制可能共同起作用 [9]。Gordo 和 Charlesworth 在 2000 年推导了 n0 较大时棘轮速度的近似，并表明 n0 远大于 100 时棘轮仍能以显著的速度转动 [4, 76]；来自强有害突变的背景选择还会进一步加快轻度有害突变的积累 [77]。Charlesworth、Morgan 和 Charlesworth 此前已经表明，有害突变会通过背景选择降低连锁的中性多样性 [118]。Otto 和 Lenormand 在 2002 年综述了这些突变理论和生态理论如何竞相解释有性生殖的悖论 [67]。Rouzine、Wakeley 和 Coffin 把无性适应和棘轮处理为速度取决于群体大小的行波，或孤立波 [101]。2007 年，Desai 和 Fisher 分析了无性群体中同时出现的有利突变，发现克隆干扰使稳态适合度变异和适应速率仅随群体大小和突变率呈对数增长 [41]。Jain 推导了有无协同上位时两次转动之间时间的扩散表达式 [102]。Otto 在 2009 年总结了包含漂变、空间结构和波动选择的模型如何阐明有性生殖受青睐的条件 [10]。Van Valen 的红皇后假说把协同进化的敌害看作不断恶化的环境 [75]；Hamilton 把寄生压力建模为频率依赖选择，这种选择即使面对两倍代价也可以有利于有性生殖 [95]，后来的综述则把有性生殖视为抵抗寄生者的适应 [100, 119]。Bell 的纠缠河岸假说则强调拥挤生态位中遗传相似同胞之间的竞争 [74]。Lively 对有性与孤雌生殖螺类的野外比较与寄生压力相符，而与多变的物理环境不符 [92]。Dybdahl 和 Lively 随后在五年中追踪克隆和寄生者，发现先前常见的克隆受到滞后的感染 [128]。Morran 等后来用实验表明，宿主–寄生者协同进化会选择双亲本有性生殖 [8]。Barton 和 Otto 表明，即使没有上位，漂变产生的连锁不平衡也可以选择更高的重组 [112]。Roze 和 Barton 把 Hill–Robertson 带来的重组优势量化为更高的固定概率和更快的扫荡 [105]。2011 年，Neher 和 Shraiman 对存在罕见重组的大型兼性异交群体进行了建模，表明遗传牵连会降低选择效率 [43]。2012 年，Neher 和 Shraiman 推导了计入最适类波动之后选择恢复延迟的棘轮速率表达式 [103]；Weissman 和 Barton 对单倍体有性群体中干扰对适应性替代的限制进行了建模 [44]；而 Lehtonen、Jennions 和 Kokko 综述了有性生殖的代价如何产生以及如何随情境变化 [45]。2013 年，Neher 综述了快速多位点适应，在这种情形下遗传牵连压过漂变，多重合并溯祖过程取代了 Kingman 溯祖过程 [42]。Kondrashov 把两性生殖优势的假说分为突变类和生态类，这一划分至今仍组织着这场争论 [71]。

## 11.2 预测

### 11.2.1 转动

在无性群体中，每个基因组的最少突变数阶梯式上升，n0 小时最快，因此小群体、高 U 和弱 s 会使棘轮加速（图 11.2、图 11.3 和图 11.5） [3, 4, 68]。Haigh 公式在 N = 200、U/s = 5 时给出 n0 = 1.3476，在 N = 8,000、同一 U/s 时给出 n0 = 53.9036（图 11.5a）。在 s = 0.02 的本章模拟中，N = 200 时平均转动速率从 U/s = 2 的每 1,000 代 7.812 次升到 U/s = 10 的 75.625 次，而 N = 8,000 时同一范围给出每 1,000 代 0.000 次和 25.417 次（图 11.5b）。这一转变很陡：一旦 n0 降到 1 的量级，转动就变得频繁。当 n0 远小于 1 时，负荷最少类很少存在，转动频繁；当 n0 很大时棘轮减慢，但 Gordo 和 Charlesworth 发现，即使 n0 明显高于 100，棘轮仍能以具有生物学意义的速度转动 [4, 76]。Neher 和 Shraiman 表明，缩小最适类的一次波动要经过延迟才降低平均适合度，因此选择的恢复力也延迟，棘轮比朴素的扩散处理所预测的更快 [103]。如果平均适合度下降到使群体本身缩小，棘轮与群体动态会相互加强，形成突变熔毁 [5, 113, 114]。

![图 11.7](../figures/ch11/fig11_7_mullers_ratchet_clicks_rescue_by_sex.png)

**图 11.7. 无性群体中的 Muller 棘轮与有性重组的挽救。** (a) 一个有限的无性群体按每个基因组携带的有害突变数（k = 0、1、2、3、4）分组。当负荷最少的类（k = 0，个体数为 n₀）很小时，遗传漂变可能偶然使它丢失（时刻 2，第一次转动）。没有重组或回复突变时，k = 0 类无法重新产生，k = 1 成为新的最低负荷类。之后 k = 1 类丢失（时刻 3），最低负荷升到 k = 2，平均适合度逐级下降 [3, 4]。(b) 重组可以重新产生负荷最少的类。亲本 1 在左侧携带两个有害突变，亲本 2 在右侧携带两个。在突变位点之间发生的一次交叉，把亲本 1 无突变的右段与亲本 2 无突变的左段连在一起，重新产生无突变的 k = 0 基因组；另外两段连成带有四个突变的基因组，可被纯化选择有效清除 [13, 14]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [3, 4, 13, 14]。

### 11.2.2 分子特征

无性谱系、Y 和新 Y 染色体、线粒体和内共生菌等不重组的基因组，应比其重组的近缘种在功能位点上进化更快，非同义与同义变化之比更高 [11, 12]。

### 11.2.3 挽救

重组（即使是罕见的有性生殖）、基因转换、回复或补偿突变以及谱系间的选择应能减慢或停止棘轮 [13, 14]。在 N = 1,200、U = 0.12、s = 0.02 因而 n0 = 2.97 的单倍体模拟中，不可逆转动速率从无重组时的每 1,000 代 18.203 次，降到重组概率 0.002 时的 3.906 次和概率 0.20 时的 0.078 次；同一范围内，运行结束时的平均适合度从 0.46633 升到 0.88934（图 11.5c）。因此，少量重组就足以恢复被漂变去掉的负荷最少类。

### 11.2.4 有性生殖的优势随群体增大

许多选择位点之间的 Hill–Robertson 干扰给有性生殖和重组带来的优势随群体大小增加，这与棘轮本身不同 [15, 65]。Barton 的近似预测，当连锁有害突变增多或图谱长度缩短时，弱有利等位基因的固定概率下降（图 11.4） [66]。Hartfield 和 Otto 计算，有害等位基因可以随连锁的有利等位基因搭便车而固定，从而增加固定负荷，而重组会降低这一负荷 [130]。在罕见重组的模型中，遗传牵连会削弱选择 [43]，而单倍体有性模型中的干扰可能使适应性替代受重组限制 [44]；在户外大型围隔实验中，无性个体频率的上升与两倍雄性代价高度吻合 [50]。Kondrashov 的确定性模型还预测，当 U 大于 1 且上位为协同时会有进一步的优势，因为有性生殖能重新产生突变较少的基因组，而近乎截断的选择可以保留它们 [6, 69, 70]。

图 11.6 在适合度为 exp(−s k^α)、s = 0.03 的无限单倍体模型中记录了这一对照。效应相乘、α = 1 时，有性和无性平衡重合：U = 1.00 时二者的平均适合度都是 0.36788，等于 exp(−U)，平均突变数都是 33.8358。协同上位、α = 1.25 时，U = 1.00 的无性平均适合度仍是 0.36788，而有性平均适合度是 0.43796，有性平均突变数是 14.5670，无性是 16.9371。拮抗上位、α = 0.80 时，次序反过来：U = 1.00 时有性平均适合度是 0.28785，有性平均突变数是 105.9663，而无性分别是 0.36788 和 80.7197（图 11.6a、b）。同一图还记录了重组在有限群体中的两项优势。在双位点 Fisher–Muller 模拟中，双有利突变体达到频率 0.50 的平均等待时间从重组概率 0 时的 994.30 代，降到概率 0.01 时的 84.00 代和概率 0.50 时的 25.25 代（图 11.6c） [104, 108]。当效应为 0.04 的有利等位基因以耦合方式与效应为 0.03 的有害等位基因一起出现时，其固定概率在无重组时为 0.01640，在重组概率 0.50 时为 0.06440，接近但仍低于单位点数值 2s = 0.08（图 11.6d） [65, 66, 130]。

## 11.3 支持证据

### 11.3.1 实验

Chao 在 20 个 RNA 噬菌体 φ6 谱系中发现，棘轮导致适合度显著下降 [16]。在强漂变条件下培养的鼠伤寒沙门氏菌积累了突变，1,700 代后 444 个谱系中有 1% 出现明显的适合度损失 [17]。在果蝇中，新生的不重组 Y 染色体在实验选择下退化，重组减轻了退化 [13]。

### 11.3.2 有性生殖加快适应

在实验酵母群体中，有性生殖通过减轻克隆干扰改变了被固定的突变，并阻止明显有害的突变随有利突变搭便车而固定 [18]。Goddard、Godfray 和 Burt 发现，有性生殖提高了实验酵母群体中自然选择的效率 [127]。Colegrave 报道，有性生殖解除了衣藻中进化的速度限制 [126]。Cooper 发现，在突变率较高、有利突变相互竞争固定时，Escherichia coli 中由质粒介导的重组使适应速率的提高大约达到低突变率处理的三倍 [111]。与一种细菌病原体协同进化使秀丽隐杆线虫的异交增加，并使专性自交群体走向灭绝 [8]。

### 11.3.3 性染色体

Charlesworth 在 1978 年提出，不重组 Y 染色体上的 Muller 棘轮会不断提高平均 Y 染色体所携带的突变位点数，并有利于剂量补偿的演化 [94]。Charlesworth 和 Charlesworth 随后综述了重组抑制、遗传搭车和棘轮如何共同推动 Y 染色体退化 [90]。米兰达果蝇（Drosophila miranda）的新 Y 染色体在约 175 万年内丢失了约一半基因，功能丧失突变的积累速度大部分可由棘轮解释 [19]。Bachtrog 等测序了超过 2.5 Mb 的新性连锁 DNA，发现新 Y 染色体 DNA 的很大一部分由重复序列和转座元件来源的序列组成，这是退化的早期基因组特征 [123]。人类 Y 染色体的雄性特异区是由离散序列类别组成的镶嵌结构，其中包括巨大的回文序列，而不是一条均匀退化的残迹 [99]。在八种哺乳动物中，幸存的祖先 Y 基因富含广泛表达、剂量敏感的调控因子，因此基因丢失并不是随机的 [93]。人类 Y 染色体的完整序列解析了此前缺失的扩增子区和异染色质区，并获得了现存基因集（包括新增的扩增子基因拷贝）[91]。一项对人类、其他灵长类、果蝇属物种和植物的基因组学、转录组学及比较研究的综述报道，Y 染色体由常染色体演化而来，并经历了大规模的基因退化 [46]。

### 11.3.4 内共生菌和细胞器

五个独立起源的内共生菌支系的 16S rDNA 都比自由生活的近缘种进化更快 [11]。动物线粒体 tRNA 基因积累替代的速度快于核基因，符合轻度有害突变的偶然固定 [12]。Caenorhabditis briggsae 自然分离株的线粒体中有非同义替代和异质性缺失，缺失水平与繁殖力负相关 [20]。在专性胞内微孢子虫中，归因于棘轮的 rRNA 缩减似乎移除了核糖体蛋白 eL8、eL27 和 eS31 的结合位点，而 eS31 因泛素生物合成而被保留 [57]；蚜虫–Buchnera 共生体也持续积累有害突变 [58]。

### 11.3.5 无性动物和植物

六个无性 Timema 竹节虫谱系积累编码突变的速度是有性近缘种的 3.6 到 13.4 倍 [21]。在月见草属（Oenothera）中，十次向功能性无性遗传系统的转变都伴随更多的有害突变 [22]。在八对同域分布的有性和无融合生殖 Boechera 中，无融合生殖个体携带更多衍生突变，在保守位点上保留祖先等位基因的比例更低（图 11.1） [23]。五个独立起源的专性无性竹节虫谱系的从头组装转录组同样表明，与有性姊妹种相比，它们的有害突变积累更高、多态性更低，且 GC 偏向性基因转换停滞 [55]；一个物种水平选择模型表明，多样化速率下降的老化无性谱系可以维持有性生殖 [54]。五个独立演化的孤雌生殖 Timema 物种及其有性近缘种的参考基因组显示杂合度极度下降、群体常常遗传均一，以及正选择效率较低；转座元件负荷并未增加，作者将其归因于该属转座元件活性较低 [81]。在 Daphnia pulex 中，Paland 和 Lynch 发现，专性无性谱系线粒体蛋白质编码基因积累有害氨基酸替代的速率是有性谱系的四倍 [106]。Tucker 等随后分析了 11 个有性和 11 个无性 D. pulex 基因型，发现当前无性谱系很年轻，没有显示针对正在积累的突变的纯化选择，并且基因转换和缺失速率很高；他们的结论是，杂合性丢失而不是单独的 Muller 棘轮，可能限制这些克隆的寿命 [107]。在淡水螺 Potamopyrgus antipodarum 中，无性谱系积累突变的速度快于有性谱系 [122]，对有性和无性混合群体的长期取样也与寄生压力和克隆更替相符 [121]。King、Delph、Jokela 和 Lively 发现，有性螺类的频率在地理镶嵌中跟随寄生压力 [120]。

## 11.4 反面证据与难点

### 11.4.1 选择减慢棘轮

Allen 等发现选择限制了初级内共生菌中的棘轮，这应能解释为什么它们的基因组退化却没有普遍灭绝 [14]。Neiman 和 Taylor 认为无性本身可能不是线粒体高负荷的主要原因，因为只需极少的重组就能抵消积累 [24]。在蚜虫–Buchnera aphidicola 共生体系中，该共生体在几乎全部 5,000 种蚜虫中已持续存在 1.5 亿年，不过一篇综述指出，共生体的持续退化可能限制环境耐受性和宿主生态范围，并潜在地增加灭绝风险 [58]。

### 11.4.2 部分无性生物没有多余负荷

在无融合生殖的 Ranunculus auricomus 中，除少数与生殖有关的基因外，没有发现全基因组的突变积累信号 [25, 26]。在年龄从 F1 到约 30 万年不等的克隆杂种鱼中，突变随克隆年龄积累，但没有出现预测的非同义变化增加或适合度损失 [27]。Hojsgaard 和 Hörandl 认为少量兼性有性生殖就能暴露并清除有害突变 [26]。

### 11.4.3 上位

Kondrashov 的确定性突变假说同时需要较高的基因组有害突变率和协同上位，这样有性群体在平衡时携带的突变才会少于无性群体 [6, 69, 70]。图 11.6 直接显示了这一要求：适合度相乘时有性和无性平衡重合，协同上位时有性生殖提高平均适合度，拮抗上位时有性生殖降低平均适合度。曾经认为协同上位会让棘轮停下 [129]；用突变效应分布（而不是单一效应）做的模拟表明并非如此 [28]，而 Jain 的扩散计算发现，对于他所分析的适合度函数，协同相互作用可以使棘轮速度迅速趋向零 [102]。Elena 和 Lenski 检验了细菌中有害突变之间的协同相互作用，没有发现确定性假说所要求的强协同 [124]。de Visser、Hoekstra 和 van den Ende 把偏度检验用于衣藻杂交，同样把协同上位当作经验问题，而不是默认前提 [125]。Charlesworth 的突变–选择分析同样发现，只有在受限的上位条件下重组才受青睐，单凭突变负荷并不够 [88]。

### 11.4.4 哪种机制支付了两倍代价？

棘轮只在小群体或不重组的基因组中起作用 [15]，确定性突变理论需要每个基因组的有害突变率大于 1 并且存在协同上位 [6, 69]，红皇后只在少数系统中获得实验支持 [8, 92]。Kim 和 Orr 发现，有些 Fisher–Muller 统计量在有性和无性群体中出乎意料地相似，因此重组优势的大小取决于替代模型 [110]。纠缠河岸假说预测，当遗传相似的后代相互竞争时有性生殖具有优势；这种情形在饱和、空间结构化的群体中最强，而当扩散混合基因型时较弱 [74]。Hill–Robertson 干扰可以在大群体中有利于重组，但这一优势的大小取决于选择位点的数目、效应大小和图谱长度 [65, 66, 87, 105]。表明任何单一机制在自然群体中足够强的证据都很有限 [9, 10, 67]（图 11.4 和图 11.6）。

### 11.4.5 细胞谱系间的选择

Klekowski 在 1988 年的专著中把**二倍体期选择**（分生组织内细胞谱系之间的竞争）归入发育选择。在生长中的植物体内，分生组织中携带有害体细胞突变的细胞谱系可能在竞争中把分生组织空间输给其他谱系，因此发育出的新梢所传递的突变可能少于原始体细胞突变率的预测 [34]。这一过程是克隆植物中 Muller 棘轮的一项限定性提醒，而不是它的替代，本节并未表明它会抵消棘轮。有几个条件限制了细胞谱系竞争能清除多少负荷。突变需要在细胞或扇区水平上有可见的适合度效应，而许多隐性有害突变在二倍体分生组织中被掩盖，从而逃避竞争。茎尖也是分层的分生组织，曼陀罗中即是如此 [36]（见 1.6 节），葡萄新梢可以携带周缘嵌合体，其中体细胞突变持续存在于单一细胞层（L1 或 L2）中而未被清除 [37]。芽变同样可能是持续存在而非被清除的体细胞重排，Tempranillo Blanco 的重排就是在体细胞生长过程中稳定下来的 [33]。苗圃对插条的选择作用于整个新梢，而不是通过 Klekowski 所说的内部细胞谱系过滤机制。在葡萄克隆中，Callipo 等报告单核苷酸多态性（SNP）和结构变异在编码序列中明显偏少 [40]。这一模式可以用来检验二倍体期选择，但不能表明它，因为纯化选择，以及与 DNA 甲基化相关的突变率差异，都是另外的解释 [38, 40]。

## 11.5 地位与理由

### 11.5.1 地位标签及其理由

**Muller 棘轮：在不重组基因组中已验证。有性生殖的优势：部分验证。** 棘轮已在实验中重现 [13, 16, 17]，并能解释新 Y 染色体的退化 [19]；许多无性谱系中有害变化积累更快 [21, 22, 23]，但也有例外 [25, 27]。实验表明有性生殖能加快适应并抵抗寄生者 [8, 18]，但这些机制在自然界维持有性生殖中的相对重要性尚未确定 [10]。

### 11.5.2 什么结果会改变判断

如果经确认缺乏隐蔽有性生殖、杂交或多倍化的小群体严格无性谱系持续避免有害退化，Muller 棘轮的已验证地位就会被削弱；无性甲螨 *Oppiella nova* 中的单倍型分化提示，无性甲螨能够摆脱通常与无性生殖相伴的死胡同式的命运 [56]。将有性生殖的优势从部分验证提升为已验证，将需要开展实验基因组检验，在专性和兼性有性系统中区分竞争机制——在这些系统中，分离负荷和重组负荷使预测变得复杂 [51, 52]——同时还需要野外证据来确定老化无性谱系在物种水平上的衰老是否在自然界起作用 [54]。

## 11.6 植物、作物与葡萄

### 11.6.1 无融合生殖植物

Boechera 显示了无融合生殖个体中预测的积累 [23]，而 Ranunculus auricomus 没有，可能与兼性有性生殖和多倍性有关 [25, 26]。

### 11.6.2 克隆作物

木薯经过驯化和克隆繁殖后携带许多已固定的有害氨基酸变化，有限的重组使清除失效 [29]。栽培葡萄杂合状态的有害突变多于野生葡萄，部分原因是克隆繁殖保护了隐性突变 [30]。黎凡特栽培葡萄的预测有害负荷高于欧亚栽培葡萄，符合该群体受到更强选择或起源更近 [97]。在葡萄、菠萝、水稻、大豆和番茄中，预测有害突变的衍生杂合度高于其他基因变异；该比较中的葡萄和菠萝是克隆繁殖作物 [98]。酿酒葡萄中的渐渗区域携带更高的有害负荷，多数有害 SNP 和结构变异以杂合状态被隐藏，作者部分将其归因于克隆繁殖 [96]。在一个黑比诺系谱中，克隆掩盖的有害变异和结构变异随后被自交清除 [31]。四倍体马铃薯是减数分裂有限的克隆繁殖同源四倍体，在两个定相品种组装中，近四分之一的位点带有预测的功能失调或有害等位基因；作者指出这一比例很可能被高估 [84]。一个二倍体马铃薯面板含有 367,499 个推断的有害变异，其中约一半位于非编码区，纳入这些变异使产量的基因组预测准确度提高了 24.7% [85]。一个包含 60 个单倍型的定相马铃薯泛基因组鉴定出 19,625 个推定有害结构变异，并发现有害 SNP 在耦合相中富集于这些结构变异附近 [86]。在一株测序深度超过 50× 的克隆繁殖 *Cannabis sativa* 品种 Honey Banana 单株中，顶部携带近 60 万个独有变异，四个大麻素–萜类途径基因的核苷酸多样性（π）超过平均水平的两倍；作者提出，植株内多样性可能促成克隆衰退 [64]。

### 11.6.3 体细胞突变

克隆并不是冻结的：植物中体细胞突变会积累并可能进入配子 [32]。白色浆果的 Tempranillo Blanco 由黑色浆果的祖先经一次灾难性的体细胞重排产生，重排使 313 个基因缺失一个拷贝，其中包括浆果果皮着色所需的功能性 MYB 基因 [33]。因此，一个被繁殖了几个世纪的葡萄品种就是一个不重组的谱系，其中突变可以积累，缓慢的棘轮可以起作用。不过，长寿树木仍可能表现出较低的体细胞突变率：一株体型为 *Arabidopsis* 100 倍的嵌合体 *Eucalyptus melliodora*，其每代突变率仅为 *Arabidopsis* 的 10 倍 [62]；一株两条主干独立演化了 330 年的 *Populus trichocarpa*，其每年的体细胞突变率和表观突变率均低于一年生植物 [63]。

### 11.6.4 断裂的染色体末端

McClintock 在玉米（*Zea mays*）中表明，断裂的染色体末端在某些组织中可以保持不稳定，并产生进一步的重排 [35]。在**断裂–融合–桥循环**中，断裂末端发生融合，在后期形成染色体桥，并再次断裂，反复产生重排和丢失，直到末端愈合 [35]。这一过程不同于转座元件插入，也不同于平稳的 SNP 分子钟，这类循环预期会留下倒位重复、染色体桥或波动的拷贝数等结构特征，而不仅仅是点突变。结构变异与 SNP 在葡萄克隆中被发现 [40]，也在一个包含品种和野生祖先的更广样本中被发现 [39]。Tempranillo Blanco 就是通过一次灾难性的、类染色体碎裂的不平衡重排产生的，该重排使 313 个基因缺失了一个拷贝 [33]。Tempranillo Blanco 的这一重排并未被表明是断裂–融合–桥循环：Carbonell-Bejerano 等描述的是类染色体碎裂模式 [33]，半合子缺失可以由单次断裂引起而无需循环，类染色体碎裂事件是一类相关现象，并不是桥循环的自动证据。对克隆谱系而言，主要的警示在于，只统计 SNP 会掩盖大型体细胞重排（包括可能存在的断裂–融合–桥循环），并低估突变变化 [33, 40]。

## 11.7 用公开数据检验

### 11.7.1 数据

适合此类检验的公开数据集包括成对取样的有性和无性近缘种的基因组或转录组，例如 Boechera、月见草或 Timema [21, 22, 23]；同一物种的线粒体和核基因 [12]；或一个葡萄品种的克隆及其实生后代。

### 11.7.2 工具

适用的工具包括用于估计谱系 dN/dS 的 Codeml 或 HyPhy、用于对衍生等位基因打分的 SnpEff 或 SIFT，以及用于对无性群体做正向模拟的 SLiM 或本章脚本。

### 11.7.3 分析

(1) 用外类群确定突变方向。(2) 比较年龄相近的有性和无性谱系中受约束位点与中性位点的突变比 [23]。(3) 检查隐蔽的有性生殖或基因转换，它们会减慢棘轮 [26]。(4) 在合理的 N、U 和 s 下模拟预期的转动次数，看观察到的过量是需要棘轮，还是只需 Ne 降低即可解释。脚本 [`scripts/ch11_muller_ratchet_figures.py`](../scripts/ch11_muller_ratchet_figures.py) 模拟三种群体大小下的转动（图 11.2）。脚本 [`scripts/fig11_5_haigh_recombination_transition.py`](../scripts/fig11_5_haigh_recombination_transition.py) 和 [`scripts/fig11_6_epistasis_fisher_muller.py`](../scripts/fig11_6_epistasis_fisher_muller.py) 给出本章所用的转动速率、重组、负荷和固定数值（图 11.5 和图 11.6）。

### 11.7.4 什么结果会推翻这一理论

如果存在群体小、无基因转换、长期严格无性的谱系，且与有性近缘种相比没有多余的有害变化，这一理论就会被推翻。

### 11.7.5 检验克隆中的细胞谱系选择与体细胞重排

检验二倍体期选择的一种方法，是在同一无性繁殖品种的不同克隆之间，比较克隆特有的编码区突变与基因间区或 4 倍简并位点的突变，并校正突变机会 [38, 40]。如果校正突变机会后，克隆特有的编码区突变相对于基因间区并未减少，或者嵌合负荷可以自由传递，那么细胞谱系过滤得不到支持。因为只统计 SNP 会掩盖结构变化，克隆普查应当在统计 SNP 的同时统计重排，并将断裂–融合–桥特征（倒位重复、染色体桥或波动的拷贝数）与单次断裂缺失或类染色体碎裂事件区分开来 [33, 39, 40]。在嵌合品种中，还应检查克隆特有变异在 L1 和 L2 之间是否受细胞层限制（见 1.7 节） [37]。

## 11.8 近年新发现（2015–2026）

### 11.8.1 有性生殖对适应之益的实验检验

2007 年的早期理论表明，克隆干扰将无性适应限制在对数增长 [41]，而 2013 年的一篇综述总结了多位点正选择下遗传牵连压过漂变的情形 [42]。对 12 个实验 *Escherichia coli* 群体历经 6 万代的宏基因组测序表明，尽管适合度增益下降，快速的分子适应仍在持续，其间存在多个相互竞争的有利变异，大多数群体出现了自发的准稳定共存，且有证据显示选择靶点随上位和历史偶然性而发生转移 [49]。在实验酵母中，有性生殖通过减轻克隆干扰改变了被固定的突变，并阻止了强有害突变的搭便车 [18]；2016 年的一篇综述指出，这表明有性生殖将有利突变与有害突变解耦 [51]。在跨多种适合度景观、具有持续原位有性重组的“无性别” *Escherichia coli* 菌株中，突变率提高的有性群体表现优于其他群体，在选择性扫荡过程中保留了有利突变，并显示出将两个有利突变结合到更高适合度后代中的交配特征，提示克隆干扰得到了部分缓解，同时伴随着随机性 [53]。2019 年的一个无性突变–选择平衡模型发现，弱有害突变使有利突变体能够在多种遗传背景上固定，且连锁的有利突变对增变子固定的影响强于有害突变 [48]。2025 年一篇关于恒定环境实验的综述指出，减数分裂分离和交换能够打破负连锁不平衡，相较无性生殖可促进适应，而在兼性有性生殖或异交与自交混合系统中，当超显性和上位引起分离负荷和重组负荷时，高有性生殖率和高重组率的优势就不那么明确 [52]。

### 11.8.2 蛭形轮虫等长期无性生物与水平转移

Mark Welch 和 Meselson 在 2000 年报道，蛭形轮虫基因组表现出长期无性生殖且无遗传交换时所预期的等位基因序列分化 [78]。Judson 和 Normark 综述了“古老无性丑闻”，认为若干经典的所谓古老无性案例仍需要能够检测隐蔽有性生殖的基因组检验 [80]。2008 年有报道称，蛭形轮虫在端粒区域携带许多看似源自细菌、真菌和植物的基因及可动元件，其中包括完整且可转录的含内含子基因，以及一个在 *Escherichia coli* 中可产生有活性酶的类细菌基因 [47]。*Adineta vaga* 的基因组被报道与常规减数分裂不相容，等位区域发生重排，基因转换丰富，约 8% 的基因可能来自非后生动物 [79]。对耐干燥和不耐干燥蛭形轮虫的比较基因组发现，专性水生的 Rotaria 物种同源区分化意外地低；在 A. vaga 中被解读为长期无减数分裂演化证据的若干基因组特征，在近缘的 A. ricciae 中基本缺失 [89]。2015 年对四种同属蛭形轮虫（两种永久水生、两种定期干燥脱水；其中一种经全基因组确认）的一项调查发现，近一半的外源基因早于超过 6000 万年前的科级分化，而另有数百个为物种特有，表明水平基因转移（HGT）一直在持续发生，估计速率为每百万年获得 12.8 个而丢失 2.0 个 [59]。外源基因主要编码酶，在干燥脱水物种中更为频繁，但水生物种仍获得了数百个外源基因，并差异性地丢失了曾与干燥脱水保护相关的祖先外源基因 [59]。后来的基因组工作使严格无性的解读变得复杂：11 个野生捕获的 *A. vaga* 基因组显示出接近哈迪–温伯格预期的基因型比例、连锁不平衡衰减、不一致的单倍型系统树以及杂交迹象，作者将其解释为个体间遗传交换和重组的证据 [82]。一个染色体水平组装发现六对同源染色体和大片段杂合性丢失，这是同源染色体之间在有丝分裂双链断裂修复或某种改变的减数分裂中发生重组的特征 [83]。其他类群中是否存在广泛的 HGT 存在争议：2015 年一项缓步动物分析报道，约六分之一的基因来自 HGT，补充、扩增并替代了包括胁迫耐受基因在内的内源基因家族 [60]；而 2016 年一项独立的 *Hypsibius dujardini* 基因组研究发现 HGT 比例很低，并得出结论认为先前的说法是未去除污染物造成的假象 [61]；两篇论文都未将缓步动物描述为无性生物，且这一分歧仍未解决 [60, 61]。在无性节肢动物中，五个独立起源的专性无性竹节虫谱系表现出比有性姊妹种更高的有害突变积累 [55]；而无性甲螨 *Oppiella nova* 中并非由杂交或多倍化引起的单倍型分化（Meselson 效应）支持长期无性生殖，并提示其摆脱了死胡同式的命运 [56]。

## 11.9 常见错误

- 把无性谱系中每一次非同义变化过量都读作棘轮；Ne 降低和选择放松不需要转动也会产生它。
- 忘记棘轮速度取决于 n0 = N exp(−U/s)，而不仅仅是 N。
- 把克隆作物当作冻结的基因组；体细胞突变和偶尔的有性杂交都会改变它们 [32]。
- 认为必须用单一的有性生殖优势来解释所有情况。
- 在克隆谱系中只统计 SNP 而忽略结构重排，或者假定每一次大型体细胞重排或果色芽变都是断裂–融合–桥循环 [33]。
- 假定二倍体期选择已清除了嵌合体中受细胞层限制的芽变，或者宣称它会抵消 Muller 棘轮 [37]。

## 11.10 未解决的问题

### 11.10.1 棘轮有多少次是被补偿突变或谱系间选择而不是重组停住的 [14, 20]？

初级内共生菌和动物线粒体 tRNA 表现出与有害突变积累一致的加速功能进化 [11, 12]，但选择似乎限制了初级内共生菌中的棘轮 [14]，且 *Caenorhabditis briggsae* 的线粒体谱系尽管存在非同义替代和异质性缺失却仍得以延续 [20]。同样，尽管持续的基因组退化可能限制宿主的生态范围，*Buchnera aphidicola* 仍在蚜虫中持续存在了 1.5 亿年 [58]。这意味着单凭持续存在本身无法区分停滞的衰退与缓慢的侵蚀。要确定补偿突变或谱系选择使棘轮停住的频率，需要在年轻和古老的不重组支系之间进行成对的基因组与适合度比较，同时排除隐蔽重组 [14, 20, 24]。

### 11.10.2 多少兼性有性生殖足以防止无融合生殖和克隆植物的退化 [26]？

无融合生殖的 *Boechera* 在保守位点积累的衍生等位基因多于有性近缘种 [23]，而无融合生殖的 *Ranunculus auricomus* 则没有全基因组的积累信号，这可能与兼性有性生殖和多倍性有关 [25, 26]。在大型兼性异交群体的模型中，当异交和重组相对于适合度差异而言十分罕见时，遗传牵连会大幅降低选择效率 [43]。同时，一篇实验演化综述指出，当超显性和上位带来分离负荷与重组负荷时，兼性有性生殖或异交与自交混合系统中高有性生殖率和高重组率的益处仍不那么明确 [52]。要确定植物中的这一阈值，需要对直接测定了异交率和倍性的克隆及无融合生殖谱系开展配对的基因组负荷估计 [23, 25, 26]。

### 11.10.3 是哪种机制或机制组合让有性生殖在两倍代价下得以维持 [9, 10]？

没有任何单一机制能够轻易解释所有类群中的有性生殖：Muller 棘轮主要在小群体或不重组基因组中起作用 [15]，Kondrashov 模型需要基因组有害突变率高于 1 [6]，而红皇后动态仅在少数系统中获得实验支持 [8]。多元论观点提示突变因素与环境因素可能共同作用 [9]，而纳入漂变、空间结构和波动选择的模型阐明了有性生殖何时受青睐 [10]。代价本身也需要测定：一篇综述询问两倍代价究竟源于雄性、基因组稀释还是二者兼有，以及它如何随情境变化 [45]，而户外大型围隔实验的结果则与两倍雄性代价高度吻合 [50]。要确定哪种组合占主导，需要在自然群体中同时测定代价与选择优势 [9, 10, 45, 50]。

### 11.10.4 哪种关于有性生殖的解释在哪个类群中成立，能否用数据区分？

不同谱系可能出于不同原因维持有性生殖，包括 *Caenorhabditis elegans* 中的寄生者协同进化 [8]、实验酵母中的干扰减轻 [18]，或当老化无性谱系的多样化速率随年龄下降时的物种水平选择 [54]。实验基因组学可以检验有性生殖在恒定环境中是否将有利突变与有害突变解耦，或是否打破负连锁不平衡 [51, 52]。然而，在多基因适应和多个重组修饰因子的条件下测定干扰仍然困难 [52]，而且在推断测得的益处是否足够之前，必须在每个系统中量化有性生殖的总代价 [45, 50]。要在不同类群间区分这些解释，将需要整合自然代价估计、基因组连锁不平衡、生态寄生压力以及无性谱系年龄分布的联合数据集 [10, 45, 52, 54]。

### 11.10.5 极大无性群体中的选择能否阻止棘轮？

尽管 n0 = N exp(−U/s) 随 N 增大而按比例增大 [3]，但在 n0 远高于 100 时棘轮仍能转动 [4]。在大型无性群体中，克隆干扰将适应限制为随 N 和突变率呈对数增长 [41]。在快速适应的群体中，遗传牵连使中性多样性对 N 的依赖很弱 [42]；在存在罕见重组的兼性异交群体中，即便 Ns ≫ 1，|s| 低于阈值 sc 的等位基因也表现为准中性 [43]。模型划定了连锁有利突变与有害突变共同减慢适应的参数区间 [48]，而历经 6 万代的 *Escherichia coli* 群体则显示出相互竞争的有利变异 [49]。由于 Hill–Robertson 干扰随 N 增大而增强 [15]，解决这一问题将需要在不同群体大小下同步追踪有害突变的固定与选择性扫荡 [48, 49]。

### 11.10.6 类似棘轮的衰退如何作用于克隆繁殖作物？

木薯携带许多已固定的有害氨基酸变化，有限的重组在其中阻碍了清除 [29]；而栽培葡萄则庇护了杂合有害突变 [30] 以及被自交清除的结构变异 [31]，此外还存在体细胞重排 [33] 和克隆特有变异 [38, 40]。在一株 *Cannabis sativa* 植株中，独有变异在顶部最多，作者提出，植株内多样性可能促成了已报道的活力和大麻素含量下降 [64]。相反，*Eucalyptus melliodora* 表现出较低的体细胞突变率 [62]，*Populus trichocarpa* 的年均突变率低于一年生植物 [63]，而体细胞突变可以在分生组织细胞层中持续存在 [37] 或进入配子 [32]。要厘清克隆衰退，将需要在有年代记录的克隆和有性后代中追踪 SNP、重排以及性状表现 [33, 40, 64]。

## 图

![图 11.1](../figures/ch11/published/lovell2017_fig4.png)

**图 11.1.** 无融合生殖 Boechera 中纯化选择放松的特征。受约束位点分化与中性位点分化之比，以无融合生殖个体相对有性个体的增加百分比表示，分别针对保守非编码序列（CNS）、保守编码序列（CCS）和零倍简并位点（0-fold）。(A) 按群体，从低纬度到高纬度。(B) 按七个南方无融合生殖基因型中携带衍生等位基因的个数。星号和十字表示原文定义的显著性类别。原样转载自 Lovell JT, Williamson RJ, Wright SI, McKay JK, Sharbel TF (2017) Mutation accumulation in an asexual relative of Arabidopsis. *PLoS Genetics* 13:e1006550, Figure 4. https://doi.org/10.1371/journal.pgen.1006550。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 11.2](../figures/ch11/fig11_2_muller_ratchet.png)

**图 11.2.** (a) 群体大小为 100、1,000 和 10,000 的单倍体无性群体中 Muller 棘轮转动的模拟，基因组有害突变率 U = 0.1，选择系数 s = 0.02，适合度相乘，从突变–选择平衡开始。一次转动是指任何个体所携带的最少突变数上升一次；n0 = N exp(−U/s) 是负荷最少类的期望大小。(b) 推动和阻止棘轮的因素。由 [`scripts/ch11_muller_ratchet_figures.py`](../scripts/ch11_muller_ratchet_figures.py) 生成，随机种子 20261126。

![图 11.3](../figures/ch11/fig11_3_haigh_click_rate_phase.png)

**图 11.3.** (a) Haigh 的负荷最少类 n0 = N exp(−U/s) 随群体大小 N 和标度负荷 U/s 的变化。等高线标出 n0 = 1、10 和 100。(b) 基因组有害突变率 U = 0.1、选择系数 s = 0.02 的单倍体无性群体中模拟的转动速率，因此 n0 随 N 变化。快速、中间和缓慢三个区间以 n0 接近 1 和 100 处为界。由 [`scripts/fig11_3_haigh_click_rate_phase.py`](../scripts/fig11_3_haigh_click_rate_phase.py) 生成，随机种子 20261126。

![图 11.4](../figures/ch11/fig11_4_hill_robertson_cost_of_sex.png)

**图 11.4.** (a) Barton 关于连锁有害突变降低弱有利等位基因固定概率的近似 exp(−2U/R)，对三种基因组有害突变率 U 随图谱长度 R 的变化。(b) 有性生殖的两倍代价，对照突变益处（协同上位和 Hill–Robertson 干扰）与生态益处（红皇后和纠缠河岸）。(a) 绘制已发表的近似；(b) 是定性预测的示意图，不是经验数据集。由 [`scripts/fig11_4_hill_robertson_cost_of_sex.py`](../scripts/fig11_4_hill_robertson_cost_of_sex.py) 生成。

![图 11.5](../figures/ch11/fig11_5_haigh_recombination_transition.png)

**图 11.5.** Haigh 的负荷最少类、转动速率转变与弱重组。(a) n0 = N exp(−U/s) 随标度负荷 U/s 的变化，N = 200、800、2,500 和 8,000。U/s = 5 时，N = 200 的 n0 = 1.3476，N = 8,000 的 n0 = 53.9036。(b) s = 0.02 的单倍体无性群体中的平均转动速率，6 次重复，种子 20261126。N = 200 时，速率从 U/s = 2 的每 1,000 代 7.812 次升到 U/s = 10 的 75.625 次；N = 8,000 时同一两端是 0.000 和 25.417。(c) N = 1,200、U = 0.12、s = 0.02 因而 n0 = 2.97 的群体中，不可逆转动速率随重组概率的变化。速率从 r = 0 时的每 1,000 代 18.203 次，降到 r = 0.002 时的 3.906 次和 r = 0.20 时的 0.078 次；运行结束时的平均适合度从 0.46633 升到 0.88934。由 [`scripts/fig11_5_haigh_recombination_transition.py`](../scripts/fig11_5_haigh_recombination_transition.py) 生成，随机种子 20261126。

![图 11.6](../figures/ch11/fig11_6_epistasis_fisher_muller.png)

**图 11.6.** 上位下的突变负荷、Fisher–Muller 组合与 Hill–Robertson 固定。(a, b) 适合度为 exp(−s k^α)、s = 0.03 的无限单倍体平衡。U = 1.00 时，相乘适合度（α = 1）在有性和无性群体中都给出平均适合度 0.36788 和平均突变数 33.8358。协同上位（α = 1.25）使无性平均适合度保持 0.36788，并把有性平均适合度提高到 0.43796，平均突变数分别为 16.9371 和 14.5670。拮抗上位（α = 0.80）把有性平均适合度降到 0.28785，并把有性平均突变数升到 105.9663，而无性分别是 0.36788 和 80.7197。(c) 群体大小为 800 的单倍体中，双有利突变体达到频率 0.50 的平均代数，40 次重复：r = 0 时为 994.30，r = 0.01 时为 84.00，r = 0.50 时为 25.25。(d) 效应为 0.04 的有利等位基因以耦合方式与效应为 0.03 的有害等位基因一起出现时的固定概率，N = 400，2,500 次重复：r = 0 时为 0.01640，r = 0.50 时为 0.06440，对照 2s = 0.08。由 [`scripts/fig11_6_epistasis_fisher_muller.py`](../scripts/fig11_6_epistasis_fisher_muller.py) 生成，随机种子 20261126。

## 参考文献

1. Muller HJ (1964) The relation of recombination to mutational advance. *Mutation Research* 1:2-9. https://doi.org/10.1016/0027-5107(64)90047-8
2. Felsenstein J (1974) THE EVOLUTIONARY ADVANTAGE OF RECOMBINATION. *Genetics* 78:737-756. https://doi.org/10.1093/genetics/78.2.737
3. Haigh J (1978) The accumulation of deleterious genes in a population—Muller's Ratchet. *Theoretical Population Biology* 14:251-267. https://doi.org/10.1016/0040-5809(78)90027-8
4. Gordo I, Charlesworth B (2000) The Degeneration of Asexual Haploid Populations and the Speed of Muller's Ratchet. *Genetics* 154:1379-1387. https://doi.org/10.1093/genetics/154.3.1379
5. Lynch M, Bürger R, Butcher D, et al. (1993) The Mutational Meltdown in Asexual Populations. *Journal of Heredity* 84:339-344. https://doi.org/10.1093/oxfordjournals.jhered.a111354
6. Kondrashov AS (1988) Deleterious mutations and the evolution of sexual reproduction. *Nature* 336:435-440. https://doi.org/10.1038/336435a0
7. Peck JR (1994) A ruby in the rubbish: beneficial mutations, deleterious mutations and the evolution of sex. *Genetics* 137:597-606. https://doi.org/10.1093/genetics/137.2.597
8. Morran LT, Schmidt OG, Gelarden IA, et al. (2011) Running with the Red Queen: Host-Parasite Coevolution Selects for Biparental Sex. *Science* 333:216-218. https://doi.org/10.1126/science.1206360
9. West SA, Lively CM, Read AF (1999) A pluralist approach to sex and recombination. *Journal of Evolutionary Biology* 12:1003-1012. https://doi.org/10.1046/j.1420-9101.1999.00119.x
10. Otto S (2009) The Evolutionary Enigma of Sex. *The American Naturalist* 174:S1-S14. https://doi.org/10.1086/599084
11. Moran NA (1996) Accelerated evolution and Muller's rachet in endosymbiotic bacteria. *Proceedings of the National Academy of Sciences* 93:2873-2878. https://doi.org/10.1073/pnas.93.7.2873
12. Lynch M (1996) Mutation accumulation in transfer RNAs: molecular evidence for Muller's ratchet in mitochondrial genomes. *Molecular Biology and Evolution* 13:209-220. https://doi.org/10.1093/oxfordjournals.molbev.a025557
13. Rice WR (1994) Degeneration of a Nonrecombining Chromosome. *Science* 263:230-232. https://doi.org/10.1126/science.8284674
14. Allen JM, Light JE, Perotti MA, et al. (2009) Mutational Meltdown in Primary Endosymbionts: Selection Limits Muller's Ratchet. *PLoS ONE* 4:e4969. https://doi.org/10.1371/journal.pone.0004969
15. Keightley PD, Otto SP (2006) Interference among deleterious mutations favours sex and recombination in finite populations. *Nature* 443:89-92. https://doi.org/10.1038/nature05049
16. Chao L (1990) Fitness of RNA virus decreased by Muller's ratchet. *Nature* 348:454-455. https://doi.org/10.1038/348454a0
17. Andersson DI, Hughes D (1996) Muller's ratchet decreases fitness of a DNA-based microbe. *Proceedings of the National Academy of Sciences* 93:906-907. https://doi.org/10.1073/pnas.93.2.906
18. McDonald MJ, Rice DP, Desai MM (2016) Sex speeds adaptation by altering the dynamics of molecular evolution. *Nature* 531:233-236. https://doi.org/10.1038/nature17143
19. Kaiser VB, Charlesworth B (2010) Muller's Ratchet and the Degeneration of the Drosophila miranda Neo-Y Chromosome. *Genetics* 185:339-348. https://doi.org/10.1534/genetics.109.112789
20. Howe DK, Denver DR (2008) Muller's Ratchet and compensatory mutation in Caenorhabditis briggsae mitochondrial genome evolution. *BMC Evolutionary Biology* 8:62. https://doi.org/10.1186/1471-2148-8-62
21. Henry L, Schwander T, Crespi BJ (2012) Deleterious Mutation Accumulation in Asexual Timema Stick Insects. *Molecular Biology and Evolution* 29:401-408. https://doi.org/10.1093/molbev/msr237
22. Hollister JD, Greiner S, Wang W, et al. (2015) Recurrent Loss of Sex Is Associated with Accumulation of Deleterious Mutations in Oenothera. *Molecular Biology and Evolution* 32:896-905. https://doi.org/10.1093/molbev/msu345
23. Lovell JT, Williamson RJ, Wright SI, et al. (2017) Mutation Accumulation in an Asexual Relative of Arabidopsis. *PLOS Genetics* 13:e1006550. https://doi.org/10.1371/journal.pgen.1006550
24. Neiman M, Taylor DR (2009) The causes of mutation accumulation in mitochondrial genomes. *Proceedings of the Royal Society B: Biological Sciences* 276:1201-1209. https://doi.org/10.1098/rspb.2008.1758
25. Pellino M, Hojsgaard D, Schmutzer T, et al. (2013) Asexual genome evolution in the apomictic Ranunculus auricomus complex: examining the effects of hybridization and mutation accumulation. *Molecular Ecology* 22:5908-5921. https://doi.org/10.1111/mec.12533
26. Hojsgaard D, Hörandl E (2015) A little bit of sex matters for genome evolution in asexual plants. *Frontiers in Plant Science* 6:82. https://doi.org/10.3389/fpls.2015.00082
27. Kočí J, Röslein J, Pačes J, et al. (2020) No evidence for accumulation of deleterious mutations and fitness degradation in clonal fish hybrids: Abandoning sex without regrets. *Molecular Ecology* 29:3038-3055. https://doi.org/10.1111/mec.15539
28. Butcher D (1995) Muller's ratchet, epistasis and mutation effects. *Genetics* 141:431-437. https://doi.org/10.1093/genetics/141.1.431
29. Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845
30. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
31. Xiao H, Wang Y, Liu W, et al. (2025) Impacts of reproductive systems on grapevine genome and breeding. *Nature Communications* 16:2031. https://doi.org/10.1038/s41467-025-56817-7
32. Schoen DJ, Schultz ST (2019) Somatic Mutation and Evolution in Plants. *Annual Review of Ecology, Evolution, and Systematics* 50:49-73. https://doi.org/10.1146/annurev-ecolsys-110218-024955
33. Carbonell-Bejerano P, Royo C, Torres-Pérez R, et al. (2017) Catastrophic Unbalanced Genome Rearrangements Cause Somatic Loss of Berry Color in Grapevine. *Plant Physiology* 175:786-801. https://doi.org/10.1104/pp.17.00715
34. Klekowski EJ (1988) *Mutation, Developmental Selection, and Plant Evolution*. Columbia University Press. https://doi.org/10.7312/klek92068
35. McClintock B (1941) The stability of broken ends of chromosomes in Zea mays. *Genetics* 26:234-282. https://doi.org/10.1093/genetics/26.2.234
36. Satina S, Blakeslee AF, Avery AG (1940) Demonstration of the three germ layers in the shoot apex of Datura by means of induced polyploidy in periclinal chimeras. *American Journal of Botany* 27:895-905. https://doi.org/10.1002/j.1537-2197.1940.tb13952.x
37. Franks T, Botta R, Thomas MR, et al. (2002) Chimerism in grapevines: implications for cultivar identity, ancestry and genetic improvement. *Theoretical and Applied Genetics* 104:192-199. https://doi.org/10.1007/s001220100683
38. Vondras AM, Minio A, Blanco-Ulate B, et al. (2019) The genomic diversification of grapevine clones. *BMC Genomics* 20:972. https://doi.org/10.1186/s12864-019-6211-2
39. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
40. Callipo P, Robinson H, Schmidt M, et al. (2026) A dual genome-methylome map of clonal evolution in grapevine. *Genome Biology* 27:221. https://doi.org/10.1186/s13059-026-04184-x
41. Desai MM, Fisher DS (2007) Beneficial Mutation–Selection Balance and the Effect of Linkage on Positive Selection. *Genetics* 176:1759-1798. https://doi.org/10.1534/genetics.106.067678
42. Neher RA (2013) Genetic Draft, Selective Interference, and Population Genetics of Rapid Adaptation. *Annual Review of Ecology, Evolution, and Systematics* 44:195-215. https://doi.org/10.1146/annurev-ecolsys-110512-135920
43. Neher RA, Shraiman BI (2011) Genetic Draft and Quasi-Neutrality in Large Facultatively Sexual Populations. *Genetics* 188:975-996. https://doi.org/10.1534/genetics.111.128876
44. Weissman DB, Barton NH (2012) Limits to the Rate of Adaptive Substitution in Sexual Populations. *PLoS Genetics* 8:e1002740. https://doi.org/10.1371/journal.pgen.1002740
45. Lehtonen J, Jennions MD, Kokko H (2012) The many costs of sex. *Trends in Ecology & Evolution* 27:172-178. https://doi.org/10.1016/j.tree.2011.09.016
46. Bachtrog D (2013) Y-chromosome evolution: emerging insights into processes of Y-chromosome degeneration. *Nature Reviews Genetics* 14:113-124. https://doi.org/10.1038/nrg3366
47. Gladyshev EA, Meselson M, Arkhipova IR (2008) Massive Horizontal Gene Transfer in Bdelloid Rotifers. *Science* 320:1210-1213. https://doi.org/10.1126/science.1156407
48. Jain K (2019) Interference Effects of Deleterious and Beneficial Mutations in Large Asexual Populations. *Genetics* 211:1357-1369. https://doi.org/10.1534/genetics.119.301960
49. Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
50. Gibson AK, Delph LF, Lively CM (2017) The two-fold cost of sex: Experimental evidence from a natural system. *Evolution Letters* 1:6-15. https://doi.org/10.1002/evl3.1
51. Sharp NP, Otto SP (2016) Evolution of sex: Using experimental genomics to select among competing theories. *BioEssays* 38:751-757. https://doi.org/10.1002/bies.201600074
52. Parée T, Teotónio H (2025) Experimental tests on the evolution of sex and recombination and their adaptive significance. *Journal of Evolutionary Biology* 38:798-810. https://doi.org/10.1093/jeb/voaf028
53. Peabody V GL, Li H, Kao KC (2017) Sexual recombination and increased mutation rate expedite evolution of Escherichia coli in varied fitness landscapes. *Nature Communications* 8:2112. https://doi.org/10.1038/s41467-017-02323-4
54. Ho EKH, Agrawal AF (2017) Aging asexual lineages and the evolutionary maintenance of sex. *Evolution* 71:1865-1875. https://doi.org/10.1111/evo.13260
55. Bast J, Parker DJ, Dumas Z, et al. (2018) Consequences of Asexuality in Natural Populations: Insights from Stick Insects. *Molecular Biology and Evolution* 35:1668-1677. https://doi.org/10.1093/molbev/msy058
56. Brandt A, Tran Van P, Bluhm C, et al. (2021) Haplotype divergence supports long-term asexuality in the oribatid mite Oppiella nova. *Proceedings of the National Academy of Sciences* 118:e2101485118. https://doi.org/10.1073/pnas.2101485118
57. Melnikov SV, Manakongtreecheep K, Rivera KD, et al. (2018) Muller’s Ratchet and Ribosome Degeneration in the Obligate Intracellular Parasites Microsporidia. *International Journal of Molecular Sciences* 19:4125. https://doi.org/10.3390/ijms19124125
58. Bennett GM, Moran NA (2015) Heritable symbiosis: The advantages and perils of an evolutionary rabbit hole. *Proceedings of the National Academy of Sciences* 112:10169-10176. https://doi.org/10.1073/pnas.1421388112
59. Eyres I, Boschetti C, Crisp A, et al. (2015) Horizontal gene transfer in bdelloid rotifers is ancient, ongoing and more frequent in species from desiccating habitats. *BMC Biology* 13:90. https://doi.org/10.1186/s12915-015-0202-9
60. Boothby TC, Tenlen JR, Smith FW, et al. (2015) Evidence for extensive horizontal gene transfer from the draft genome of a tardigrade. *Proceedings of the National Academy of Sciences* 112:15976-15981. https://doi.org/10.1073/pnas.1510461112
61. Koutsovoulos G, Kumar S, Laetsch DR, et al. (2016) No evidence for extensive horizontal gene transfer in the genome of the tardigrade Hypsibius dujardini. *Proceedings of the National Academy of Sciences* 113:5053-5058. https://doi.org/10.1073/pnas.1600338113
62. Orr AJ, Padovan A, Kainer D, et al. (2020) A phylogenomic approach reveals a low somatic mutation rate in a long-lived plant. *Proceedings of the Royal Society B: Biological Sciences* 287:20192364. https://doi.org/10.1098/rspb.2019.2364
63. Hofmeister BT, Denkena J, Colomé-Tatché M, et al. (2020) A genome assembly and the somatic genetic and epigenetic mutation rate in a wild long-lived perennial Populus trichocarpa. *Genome Biology* 21:259. https://doi.org/10.1186/s13059-020-02162-5
64. Adamek K, Jones AMP, Torkamaneh D (2022) Accumulation of somatic mutations leads to genetic mosaicism in cannabis. *The Plant Genome* 15:e20169. https://doi.org/10.1002/tpg2.20169
65. Hill WG, Robertson A (1966) The effect of linkage on limits to artificial selection. *Genetical Research* 8:269-294. https://doi.org/10.1017/S0016672300010156
66. Barton NH (1995) Linkage and the limits to natural selection. *Genetics* 140:821-841. https://doi.org/10.1093/genetics/140.2.821
67. Otto SP, Lenormand T (2002) Resolving the paradox of sex and recombination. *Nature Reviews Genetics* 3:252-261. https://doi.org/10.1038/nrg761
68. Stephan W, Chao L, Smale JG (1993) The advance of Muller’s ratchet in a haploid asexual population: approximate solutions based on diffusion theory. *Genetical Research* 61:225-231. https://doi.org/10.1017/S0016672300031384
69. Kondrashov AS (1982) Selection against harmful mutations in large sexual and asexual populations. *Genetical Research* 40:325-332. https://doi.org/10.1017/S0016672300019194
70. Kondrashov AS (1984) Deleterious mutations as an evolutionary factor. 1. The advantage of recombination. *Genetical Research* 44:199-217. https://doi.org/10.1017/S0016672300026392
71. Kondrashov AS (1993) Classification of hypotheses on the advantage of amphimixis. *Journal of Heredity* 84:372-387. https://doi.org/10.1093/oxfordjournals.jhered.a111358
72. Maynard Smith J (1971) What use is sex? *Journal of Theoretical Biology* 30:319-335. https://doi.org/10.1016/0022-5193(71)90058-0
73. Maynard Smith J (1978) *The Evolution of Sex*. Cambridge University Press. ISBN 052121887X.
74. Bell G (1982) *The Masterpiece of Nature: The Evolution and Genetics of Sexuality*. University of California Press. ISBN 0520045831.
75. Van Valen L (1973) A new evolutionary law. *Evolutionary Theory* 1:1-30.
76. Gordo I, Charlesworth B (2000) On the speed of Muller’s ratchet. *Genetics* 156:2137-2140. https://doi.org/10.1093/genetics/156.4.2137
77. Gordo I, Charlesworth B (2001) The speed of Muller’s ratchet with background selection, and the degeneration of Y chromosomes. *Genetical Research* 78:149-161. https://doi.org/10.1017/S0016672301005213
78. Mark Welch DB, Meselson M (2000) Evidence for the evolution of bdelloid rotifers without sexual reproduction or genetic exchange. *Science* 288:1211-1215. https://doi.org/10.1126/science.288.5469.1211
79. Flot JF, Hespeels B, Li X, et al. (2013) Genomic evidence for ameiotic evolution in the bdelloid rotifer Adineta vaga. *Nature* 500:453-457. https://doi.org/10.1038/nature12326
80. Judson OP, Normark BB (1996) Ancient asexual scandals. *Trends in Ecology & Evolution* 11:41-46. https://doi.org/10.1016/0169-5347(96)81040-8
81. Jaron KS, Parker DJ, Anselmetti Y, et al. (2022) Convergent consequences of parthenogenesis on stick insect genomes. *Science Advances* 8:eabg3842. https://doi.org/10.1126/sciadv.abg3842
82. Vakhrusheva OA, Mnatsakanova EA, Galimov YR, et al. (2020) Genomic signatures of recombination in a natural population of the bdelloid rotifer Adineta vaga. *Nature Communications* 11:6421. https://doi.org/10.1038/s41467-020-19614-y
83. Simion P, Narayan J, Houtain A, et al. (2021) Chromosome-level genome assembly reveals homologous chromosomes and recombination in asexual rotifer Adineta vaga. *Science Advances* 7:eabg4216. https://doi.org/10.1126/sciadv.abg4216
84. Hoopes G, Meng X, Hamilton JP, et al. (2022) Phased, chromosome-scale genome assemblies of tetraploid potato reveal a complex genome, transcriptome, and predicted proteome landscape underpinning genetic diversity. *Molecular Plant* 15:520-536. https://doi.org/10.1016/j.molp.2022.01.003
85. Wu Y, Li D, Hu Y, et al. (2023) Phylogenomic discovery of deleterious mutations facilitates hybrid potato breeding. *Cell* 186:2313-2328. https://doi.org/10.1016/j.cell.2023.04.008
86. Cheng L, Wang N, Bao Z, et al. (2025) Leveraging a phased pangenome for haplotype design of hybrid potato. *Nature* 640:408-417. https://doi.org/10.1038/s41586-024-08476-9
87. Otto SP, Barton NH (1997) The evolution of recombination: removing the limits to natural selection. *Genetics* 147:879-906. https://doi.org/10.1093/genetics/147.2.879
88. Charlesworth B (1990) Mutation-selection balance and the evolutionary advantage of sex and recombination. *Genetical Research* 55:199-221. https://doi.org/10.1017/S0016672300025532
89. Nowell RW, Almeida P, Wilson CG, et al. (2018) Comparative genomics of bdelloid rotifers: Insights from desiccating and nondesiccating species. *PLOS Biology* 16:e2004830. https://doi.org/10.1371/journal.pbio.2004830
90. Charlesworth B, Charlesworth D (2000) The degeneration of Y chromosomes. *Philosophical Transactions of the Royal Society B: Biological Sciences* 355:1563-1572. https://doi.org/10.1098/rstb.2000.0717
91. Rhie A, Nurk S, Cechova M, et al. (2023) The complete sequence of a human Y chromosome. *Nature* 621:344-354. https://doi.org/10.1038/s41586-023-06457-y
92. Lively CM (1987) Evidence from a New Zealand snail for the maintenance of sex by parasitism. *Nature* 328:519-521. https://doi.org/10.1038/328519a0
93. Bellott DW, Hughes JF, Skaletsky H, et al. (2014) Mammalian Y chromosomes retain widely expressed dosage-sensitive regulators. *Nature* 508:494-499. https://doi.org/10.1038/nature13206
94. Charlesworth B (1978) Model for evolution of Y chromosomes and dosage compensation. *Proceedings of the National Academy of Sciences* 75:5618-5622. https://doi.org/10.1073/pnas.75.11.5618
95. Hamilton WD (1980) Sex versus non-sex versus parasite. *Oikos* 35:282-290. https://doi.org/10.2307/3544435
96. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
97. Sivan A, Rahimi O, Lavi B, et al. (2021) Genomic evidence supports an independent history of Levantine and Eurasian grapevines. *Plants, People, Planet* 3:414-427. https://doi.org/10.1002/ppp3.10197
98. Zhu M, Cheng Y, Wu S, et al. (2022) Deleterious mutations are characterized by higher genomic heterozygosity than other genic variants in plant genomes. *Genomics* 114:110290. https://doi.org/10.1016/j.ygeno.2022.110290
99. Skaletsky H, Kuroda-Kawaguchi T, Minx PJ, et al. (2003) The male-specific region of the human Y chromosome is a mosaic of discrete sequence classes. *Nature* 423:825-837. https://doi.org/10.1038/nature01722
100. Hamilton WD, Axelrod R, Tanese R (1990) Sexual reproduction as an adaptation to resist parasites (a review). *Proceedings of the National Academy of Sciences* 87:3566-3573. https://doi.org/10.1073/pnas.87.9.3566
101. Rouzine IM, Wakeley J, Coffin JM (2003) The solitary wave of asexual evolution. *Proceedings of the National Academy of Sciences* 100:587-592. https://doi.org/10.1073/pnas.242719299
102. Jain K (2008) Loss of least-loaded class in asexual populations due to drift and epistasis. *Genetics* 179:2125-2134. https://doi.org/10.1534/genetics.108.089136
103. Neher RA, Shraiman BI (2012) Fluctuations of fitness distributions and the rate of Muller’s ratchet. *Genetics* 191:1283-1293. https://doi.org/10.1534/genetics.112.141325
104. Muller HJ (1932) Some genetic aspects of sex. *The American Naturalist* 66:118-138. https://doi.org/10.1086/280418
105. Roze D, Barton NH (2006) The Hill–Robertson effect and the evolution of recombination. *Genetics* 173:1793-1811. https://doi.org/10.1534/genetics.106.058586
106. Paland S, Lynch M (2006) Transitions to asexuality result in excess amino acid substitutions. *Science* 311:990-992. https://doi.org/10.1126/science.1118152
107. Tucker AE, Ackerman MS, Eads BD, et al. (2013) Population-genomic insights into the evolutionary origin and fate of obligately asexual *Daphnia pulex*. *Proceedings of the National Academy of Sciences* 110:15740-15745. https://doi.org/10.1073/pnas.1313388110
108. Crow JF, Kimura M (1965) Evolution in sexual and asexual populations. *The American Naturalist* 99:439-450. https://doi.org/10.1086/282389
109. Maynard Smith J (1968) Evolution in sexual and asexual populations. *The American Naturalist* 102:469-473. https://doi.org/10.1086/282559
110. Kim Y, Orr HA (2005) Adaptation in sexuals vs. asexuals: clonal interference and the Fisher-Muller model. *Genetics* 171:1377-1386. https://doi.org/10.1534/genetics.105.045252
111. Cooper TF (2007) Recombination speeds adaptation by reducing competition between beneficial mutations in populations of *Escherichia coli*. *PLoS Biology* 5:e225. https://doi.org/10.1371/journal.pbio.0050225
112. Barton NH, Otto SP (2005) Evolution of recombination due to random drift. *Genetics* 169:2353-2370. https://doi.org/10.1534/genetics.104.032821
113. Lynch M, Gabriel W (1990) Mutation load and the survival of small populations. *Evolution* 44:1725-1737. https://doi.org/10.1111/j.1558-5646.1990.tb05244.x
114. Gabriel W, Lynch M, Bürger R (1993) Muller’s ratchet and mutational meltdowns. *Evolution* 47:1744-1757. https://doi.org/10.1111/j.1558-5646.1993.tb01266.x
115. Pamilo P, Nei M, Li WH (1987) Accumulation of mutations in sexual and asexual populations. *Genetical Research* 49:135-146. https://doi.org/10.1017/S0016672300026938
116. Higgs PG, Woodcock G (1995) The accumulation of mutations in asexual populations and the structure of genealogical trees in the presence of selection. *Journal of Mathematical Biology* 33:677-702. https://doi.org/10.1007/BF00184644
117. Gessler DDG (1995) The constraints of finite size in asexual populations and the rate of the ratchet. *Genetical Research* 66:241-253. https://doi.org/10.1017/S0016672300034686
118. Charlesworth B, Morgan MT, Charlesworth D (1993) The effect of deleterious mutations on neutral molecular variation. *Genetics* 134:1289-1303. https://doi.org/10.1093/genetics/134.4.1289
119. Lively CM (2010) A review of Red Queen models for the persistence of obligate sexual reproduction. *Journal of Heredity* 101:S13-S20. https://doi.org/10.1093/jhered/esq010
120. King KC, Delph LF, Jokela J, et al. (2009) The geographic mosaic of sex and the Red Queen. *Current Biology* 19:1438-1441. https://doi.org/10.1016/j.cub.2009.06.062
121. Jokela J, Dybdahl MF, Lively CM (2009) The maintenance of sex, clonal dynamics, and host-parasite coevolution in a mixed population of sexual and asexual snails. *The American Naturalist* 174:S43-S53. https://doi.org/10.1086/599080
122. Neiman M, Hehman G, Miller JT, et al. (2010) Accelerated mutation accumulation in asexual lineages of a freshwater snail. *Molecular Biology and Evolution* 27:954-963. https://doi.org/10.1093/molbev/msp300
123. Bachtrog D, Hom E, Wong KM, et al. (2008) Genomic degradation of a young Y chromosome in *Drosophila miranda*. *Genome Biology* 9:R30. https://doi.org/10.1186/gb-2008-9-2-r30
124. Elena SF, Lenski RE (1997) Test of synergistic interactions among deleterious mutations in bacteria. *Nature* 390:395-398. https://doi.org/10.1038/37108
125. de Visser JAGM, Hoekstra RF, van den Ende H (1997) An experimental test for synergistic epistasis and its application in Chlamydomonas. *Genetics* 145:815-819. https://doi.org/10.1093/genetics/145.3.815
126. Colegrave N (2002) Sex releases the speed limit on evolution. *Nature* 420:664-666. https://doi.org/10.1038/nature01191
127. Goddard MR, Godfray HCJ, Burt A (2005) Sex increases the efficacy of natural selection in experimental yeast populations. *Nature* 434:636-640. https://doi.org/10.1038/nature03405
128. Dybdahl MF, Lively CM (1998) Host-parasite coevolution: evidence for rare advantage and time-lagged selection in a natural population. *Evolution* 52:1057-1066. https://doi.org/10.1111/j.1558-5646.1998.tb01833.x
129. Kondrashov AS (1994) Muller’s ratchet under epistatic selection. *Genetics* 136:1469-1473. https://doi.org/10.1093/genetics/136.4.1469
130. Hartfield M, Otto SP (2011) Recombination and hitchhiking of deleterious alleles. *Evolution* 65:2421-2434. https://doi.org/10.1111/j.1558-5646.2011.01311.x
