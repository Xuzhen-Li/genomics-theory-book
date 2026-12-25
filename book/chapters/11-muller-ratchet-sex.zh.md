# 第 11 章 Muller 棘轮与有性生殖的优势

**地位：Muller 棘轮在不重组基因组中已验证；有性生殖的优势部分验证。** 在小型无性群体中，携带有害突变最少的那类基因组会因漂变丢失，且无法重建。这就是 Muller 棘轮。RNA 病毒、细菌和新生 Y 染色体的实验已证实这一机制；内共生菌、线粒体及多种无性动植物也表现出更快的有害变异积累。有性生殖得以维持，源于重组能帮助选择（对抗有害突变、促进有利突变或抵御寄生者），这一点已有实验支撑；但自然界中哪种机制强到足以支付有性生殖的两倍代价尚无定论，若干无性谱系也并未显现多余负荷。

本仓库相关条目：[muller-ratchet](../../theories/muller-ratchet/THEORY.md)、[organelle-plastid-muller-ratchet](../../theories/organelle-plastid-muller-ratchet/THEORY.md)、[two-fold-cost-of-sex](../../theories/two-fold-cost-of-sex/THEORY.md)、[hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md)、[clonal-interference](../../theories/clonal-interference/THEORY.md)、[mutation-accumulation](../../theories/mutation-accumulation/THEORY.md)、[meselson-effect](../../theories/meselson-effect/THEORY.md)、[y-chromosome-degeneration](../../theories/y-chromosome-degeneration/THEORY.md)、[diplontic-selection](../../theories/diplontic-selection/THEORY.md)、[breakage-fusion-bridge](../../theories/breakage-fusion-bridge/THEORY.md)、[chimera-tunica-corpus-meristem-layers](../../theories/chimera-tunica-corpus-meristem-layers/THEORY.md)。

## 11.1 内容与历史

### 11.1.1 理论的陈述

Muller 在 1932 年提出，有性生殖能组合不同谱系中的有利突变；1964 年他又指出，缺乏重组的群体会不可逆地积累有害突变，一旦每个基因组都至少携带一个突变，无突变类便只能靠回复突变恢复 [1, 104]。Haigh 对这一棘轮做了定量分析。在适合度相乘的大型单倍体群体中，突变–选择平衡下的突变数服从均值为 U/s 的泊松分布，负荷最少类的期望大小为 n0 = N exp(−U/s)，其中 N 为群体大小，U 为基因组有害突变率，s 为选择系数 [3]。一次转动就是该类的随机丢失。Gessler 证明，当 n0 < 1 时，离散的负荷最少类连确定性平衡都维持不住，突变压力本身就会抹掉最优类 [117]。Felsenstein 梳理了围绕重组是否有利的长期争论，指出分歧根源在于群体大小：有限群体模型给出优势，无限群体模型则没有，因为重组的益处来自打破漂变制造的随机连锁不平衡，即 Hill–Robertson 效应 [2]。Hill 和 Robertson 早在 1966 年就证明，在有限群体中，当一个连锁位点受选择时，另一位点的选择效率会下降 [65]。Barton 随后算出，连锁有害突变会把弱有利等位基因的固定概率压低到原来的约 exp(−2U/R)，其中 R 是以摩尔根计的图谱长度（图 11.4） [66]。

Fisher–Muller 论证针对的是有利突变。无性群体难以拼合有利突变。两个有利突变想落进同一个无性基因组，第二个必须直接发生在携带第一个突变的后代里；重组却能把源自不同背景的突变组合到一起 [104, 108]。Crow 和 Kimura 把这一优势写成公式，算出双突变体比任一单突变体更有利、效应较小、突变频繁且群体较大时，优势最为明显 [108]。Maynard Smith 指出，这种优势取决于变异来源：若均匀环境中仅靠突变提供变异，有性生殖未必加快适应；若变异由不同环境中的不同选择维持，有性生殖才会占优 [109]。

有性生殖还背负沉重的群体统计学代价。Maynard Smith 推论，在雌雄异体且性比相等的异交群体中，无性雌性省去了在雄性后代上的投入；其他条件相同时，这会产生预期的两倍“雄性代价” [72, 73]。一项实验显示，天然混合群体中无性螺类频率的上升幅度与两倍代价的预测高度吻合 [50]。要扛住这笔代价，有性生殖的收益必须足够大 [45, 67]。

### 11.1.2 历史与关键论文

围绕有性生殖优势和连锁选择的理论此后不断细化。Pamilo、Nei 和 Li 在 1987 年证明，有性与无性群体积累有利和有害突变的速率取决于突变数方差，重组能部分恢复被选择压低的方差 [115]。Kondrashov 在 1982 年和 1984 年提出协同上位（每增加一个有害突变，适合度跌幅比前一个更大），认为它能帮有性群体更高效地清除突变；只要基因组有害突变率足够高，这一优势就能抵消两倍代价 [69, 70]。他 1988 年发表于 Nature 的论文重述了确定性突变假说：如果每代每个基因组的有害突变率超过 1，有性群体更高效的选择即可维持有性生殖 [6]。在适合度相乘的无限单倍体模型中，突变–选择平衡时的平均适合度恒为 exp(−U)，与是否重组无关；有性生殖想占优，离不开上位或有限群体 [6, 88]。Charlesworth 在 1990 年证实，单凭突变–选择平衡不会自动偏爱有性生殖，还需存在上位或其他相互作用 [88]。Lynch 和 Gabriel 在 1990 年描述了突变熔毁，Lynch 等在 1993 年再次阐明：适合度下降使群体变小，群体缩小又反过来加速棘轮 [5, 113]。恶性循环由此形成。Gabriel、Lynch 和 Bürger 随后将棘轮与灭绝时间挂钩，算出中等大小的选择系数对应最短的灭绝时间 [114]。

Stephan、Chao 和 Smale 推导了转动速率的扩散近似，区分了等待时间随 n0 线性增长和近似指数增长两个区间 [68]。Higgs 和 Woodcock 将棘轮速率与突变数分布的矩及无性群体谱系联系起来 [116]。Peck 在 1994 年表明，在大型无性群体中，频发的有害突变容易拖累新出现的有利突变走向丢失，有性群体因此适应更快，即“垃圾中的红宝石”效应 [7]。Kondrashov 在 1994 年提出，足够强的协同上位能让棘轮停下，因为随着突变积累，负荷最少类会扩大 [129]；但后续采用突变效应分布的工作证明，这种停顿并不普遍 [28]。Otto 和 Barton 分析了重组如何解除连锁选择位点对自然选择的限制 [87]。West、Lively 和 Read 在 1999 年提出，突变机制与环境机制可能共同起作用 [9]。Gordo 和 Charlesworth 在 2000 年推导出大 n0 条件下的棘轮速度近似，证明即便 n0 远超 100，棘轮仍能以显著速度转动 [4, 76]；强有害突变引发的背景选择还会进一步加快轻度有害突变的积累 [77]。此前，Charlesworth、Morgan 和 Charlesworth 已证明有害突变会经由背景选择降低连锁中性多样性 [118]。Otto 和 Lenormand 在 2002 年综述了突变理论与生态理论如何竞相解释有性生殖的悖论 [67]。Rouzine、Wakeley 和 Coffin 把无性适应与棘轮处理为波速取决于群体大小的行波（或孤立波） [101]。2007 年，Desai 和 Fisher 分析了无性群体中同时出现的有利突变，算出克隆干扰把稳态适合度变异和适应速率限制为仅随群体大小和突变率呈对数增长 [41]。Jain 推导了有无协同上位条件下两次转动间隔时间的扩散表达式 [102]。大群体也挡不住连锁干扰。Otto 在 2009 年总结了包含漂变、空间结构与波动选择的模型，阐明了有性生殖受青睐的条件 [10]。

生态假说走了另一条路。Van Valen 的红皇后假说把协同进化的敌害看作不断恶化的环境 [75]；Hamilton 将寄生压力建模为频率依赖选择，证明它即便面对两倍代价也能有利于有性生殖 [95]，后续综述也把有性生殖视为抵抗寄生者的适应 [100, 119]。Bell 的纠缠河岸假说则关注拥挤生态位里遗传相似同胞之间的竞争 [74]。Lively 对有性与孤雌生殖螺类的野外比较与寄生压力相符，与多变物理环境不符 [92]。Dybdahl 和 Lively 在五年追踪中看到，先前常见的克隆会遭到寄生者滞后感染 [128]。Morran 等后来用实验证实，宿主–寄生者协同进化会选择双亲本有性生殖 [8]。

Barton 和 Otto 证明，哪怕没有上位，漂变制造的连锁不平衡也可以选择更高的重组率 [112]。漂变本身就能推动重组。Roze 和 Barton 将 Hill–Robertson 效应带来的重组优势量化为更高的固定概率与更快的扫荡 [105]。2011 年，Neher 和 Shraiman 对存在罕见重组的大型兼性异交群体建模，表明遗传牵连会削弱选择效率 [43]。2012 年，他们计入最适类波动后的选择恢复延迟，推导出新的棘轮速率表达式 [103]；同年，Weissman 和 Barton 建模刻画了单倍体有性群体中干扰对适应性替代的限制 [44]；Lehtonen、Jennions 和 Kokko 综述了有性生殖代价的产生机制及情境变化 [45]。2013 年，Neher 综述了快速多位点适应，此时遗传牵连压过漂变，多重合并溯祖过程取代了 Kingman 溯祖过程 [42]。Kondrashov 早年把两性生殖优势假说分为突变类与生态类，这一划分至今仍框定着领域争论 [71]。

## 11.2 预测

### 11.2.1 转动

无性群体中，每个基因组携带的最少突变数呈阶梯式上升，且 n0 越小时上升越快；小群体、高 U 与弱 s 都会加速棘轮（图 11.2、图 11.3 和图 11.5） [3, 4, 68]。按 Haigh 公式计算，U/s = 5 时，N = 200 对应 n0 = 1.3476，N = 8,000 则对应 n0 = 53.9036（图 11.5a）。在本章 s = 0.02 的模拟里，当 U/s 从 2 升至 10，N = 200 的平均转动速率从每 1,000 代 7.812 次升至 75.625 次，N = 8,000 在同一区间内只从每 1,000 代 0.000 次升至 25.417 次（图 11.5b）。这一转变很陡。只要 n0 跌到 1 的量级，转动就会频繁发生；当 n0 远小于 1 时，负荷最少类几乎难以存在。n0 增大固然会拖慢棘轮，但 Gordo 和 Charlesworth 算出，即便 n0 明显高于 100，棘轮仍能以具生物学意义的速度推进 [4, 76]。Neher 和 Shraiman 还指出，压缩最适类的波动要经过延迟才会拉低平均适合度，选择的恢复力随之滞后，棘轮因此转得比朴素扩散模型预测的更快 [103]。一旦平均适合度跌到令群体本身缩水，棘轮与群体动态就会互相放大，拖入突变熔毁 [5, 113, 114]。

![图 11.7](../figures/ch11/fig11_7_mullers_ratchet_clicks_rescue_by_sex.png)

**图 11.7. 无性群体中的 Muller 棘轮与有性重组的挽救。** (a) 一个有限的无性群体按每个基因组携带的有害突变数（k = 0、1、2、3、4）分组。当负荷最少的类（k = 0，个体数为 n₀）很小时，遗传漂变可能偶然使它丢失（时刻 2，第一次转动）。没有重组或回复突变时，k = 0 类无法重新产生，k = 1 成为新的最低负荷类。之后 k = 1 类丢失（时刻 3），最低负荷升到 k = 2，平均适合度逐级下降 [3, 4]。(b) 重组可以重新产生负荷最少的类。亲本 1 在左侧携带两个有害突变，亲本 2 在右侧携带两个。在突变位点之间发生的一次交叉，把亲本 1 无突变的右段与亲本 2 无突变的左段连在一起，重新产生无突变的 k = 0 基因组；另外两段连成带有四个突变的基因组，可被纯化选择有效清除 [13, 14]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源： [3, 4, 13, 14]。

### 11.2.2 分子特征

不重组基因组在功能位点进化更快。相比重组的近缘种，无性谱系、Y 和新 Y 染色体、线粒体以及内共生菌的非同义与同义变化之比都应更高 [11, 12]。

### 11.2.3 挽救

重组（哪怕是罕见的有性生殖）、基因转换、回复或补偿突变以及谱系间选择，都能减慢甚至停住棘轮 [13, 14]。少量重组就够用。在 N = 1,200、U = 0.12、s = 0.02（对应 n0 = 2.97）的单倍体模拟中，只需极低频率的重组来重建被漂变抹掉的负荷最少类，不可逆转动速率便从无重组时的每 1,000 代 18.203 次，跌至重组概率 0.002 时的 3.906 次和概率 0.20 时的 0.078 次；模拟结束时的平均适合度同步从 0.46633 升至 0.88934（图 11.5c）。

### 11.2.4 有性生殖的优势随群体增大

许多选择位点间的 Hill–Robertson 干扰会让有性生殖与重组的优势随群体扩大而增强 [15, 65]。这与棘轮的规律正好相反。Barton 的近似预测，连锁有害突变增多或图谱长度缩短时，弱有利等位基因的固定概率随之下降（图 11.4） [66]。Hartfield 和 Otto 算出，有害等位基因会借连锁有利等位基因搭便车固定，推高固定负荷，重组则能压低这一负荷 [130]。罕见重组模型显示遗传牵连会削弱选择 [43]，单倍体有性模型则表明干扰会使适应性替代受限于重组 [44]；而在户外大型围隔实验中，无性个体频率的上升高度吻合两倍雄性代价 [50]。Kondrashov 的确定性模型还预测，当 U 大于 1 且存在协同上位时，有性生殖能重新拼出低突变基因组，再由近乎截断的选择将其保留，获得额外优势 [6, 69, 70]。

图 11.6 用适合度为 exp(−s k^α)、s = 0.03 的无限单倍体模型记录了上述对照。相乘适合度（α = 1）下，有性与无性平衡重合：U = 1.00 时，两者平均适合度均为 0.36788（等于 exp(−U)），平均突变数均为 33.8358。协同上位（α = 1.25）下，U = 1.00 时无性平均适合度仍停在 0.36788，有性平均适合度升至 0.43796，平均突变数在有性群体为 14.5670，无性群体为 16.9371。拮抗上位下，次序完全颠倒。当 α = 0.80、U = 1.00 时，有性平均适合度降到 0.28785，有性平均突变数增至 105.9663，无性群体仍维持在 0.36788 和 80.7197（图 11.6a、b）。同图还记录了有限群体中重组的另两项收益。双位点 Fisher–Muller 模拟中，双有利突变体达到频率 0.50 的平均等待时间从重组概率 0 时的 994.30 代，缩至概率 0.01 时的 84.00 代和概率 0.50 时的 25.25 代（图 11.6c） [104, 108]。当效应为 0.04 的有利等位基因以耦合方式与效应为 0.03 的有害等位基因一同出现时，其固定概率在无重组时仅 0.01640，在重组概率 0.50 时升至 0.06440，接近但仍低于单位点值 2s = 0.08（图 11.6d） [65, 66, 130]。

## 11.3 支持证据

### 11.3.1 实验

Chao 在 20 个 RNA 噬菌体 φ6 谱系中看到，棘轮造成了显著的适合度下滑 [16]。强漂变条件下培养的鼠伤寒沙门氏菌持续积累突变，1,700 代后 444 个谱系中有 1% 出现明显适合度损失 [17]。果蝇实验中，新生的不重组 Y 染色体在选择下发生退化。引入重组后退化减轻 [13]。

### 11.3.2 有性生殖加快适应

实验酵母群体中，有性生殖减轻了克隆干扰。它改写了被固定的突变，还挡住明显有害的突变随有利突变搭便车固定 [18]。Goddard、Godfray 和 Burt 同样测得，有性生殖提升了实验酵母群体里自然选择的效率 [127]。Colegrave 报道，有性生殖解除了衣藻进化的速度限制 [126]。Cooper 在 Escherichia coli 中观察到，高突变率下有利突变互相竞争固定时，质粒介导的重组把适应速率增幅拉高到低突变率处理的约三倍 [111]。与细菌病原体的协同进化则推高了秀丽隐杆线虫的异交率，专性自交群体走向灭绝 [8]。

### 11.3.3 性染色体

Charlesworth 在 1978 年提出，不重组 Y 染色体上的 Muller 棘轮会不断推高平均突变位点数，并有利于剂量补偿演化 [94]。Charlesworth 和 Charlesworth 随后综述了重组抑制、遗传搭车与棘轮如何协力推动 Y 染色体退化 [90]。米兰达果蝇（Drosophila miranda）的新 Y 染色体在约 175 万年内丢掉约一半基因，功能丧失突变的积累速度大半可归因于棘轮 [19]。Bachtrog 等测序了超过 2.5 Mb 的新性连锁 DNA，测出新 Y 染色体很大比例由重复序列和转座元件来源序列构成。这是退化的早期基因组特征 [123]。

人类 Y 染色体的雄性特异区由离散序列类别镶嵌而成，内部包含巨大回文序列，绝非均匀退化的残迹 [99]。八种哺乳动物里，幸存的祖先 Y 基因富含广泛表达、剂量敏感的调控因子。基因丢失并不随机 [93]。人类 Y 染色体的完整序列解析了此前缺失的扩增子区与异染色质区，补全了现存基因集（含新增的扩增子基因拷贝） [91]。一项涵盖人类、其他灵长类、果蝇属物种及植物的基因组学、转录组学和比较研究综述指出，Y 染色体由常染色体演化而来，并经历了大规模基因退化 [46]。

### 11.3.4 内共生菌和细胞器

五个独立起源的内共生菌支系，16S rDNA 都比自由生活的近缘种进化更快 [11]。动物线粒体 tRNA 基因积累替代快于核基因，符合轻度有害突变偶然固定的预期 [12]。Caenorhabditis briggsae 自然分离株的线粒体携带非同义替代和异质性缺失。缺失越多，繁殖力越低 [20]。专性胞内微孢子虫中，归因于棘轮的 rRNA 缩减似乎移除了核糖体蛋白 eL8、eL27 和 eS31 的结合位点，而 eS31 因参与泛素生物合成得以保留 [57]；蚜虫–Buchnera 共生体也在持续积累有害突变 [58]。

### 11.3.5 无性动物和植物

六个无性 Timema 竹节虫谱系积累编码突变的速度是有性近缘种的 3.6 到 13.4 倍 [21]。月见草属（Oenothera）十次转向功能性无性遗传系统，每次都伴随更多有害突变 [22]。八对同域分布的有性与无融合生殖 Boechera 中，无融合生殖个体携带更多衍生突变，保守位点保留祖先等位基因的比例也更低（图 11.1） [23]。五个独立起源的专性无性竹节虫谱系从头组装转录组同样显示，相比有性姊妹种，它们积累了更多有害突变，多态性更低，GC 偏向性基因转换趋于停滞 [55]；物种水平选择模型表明，多样化速率下滑的老化无性谱系反过来能维持有性生殖 [54]。五个独立演化的孤雌生殖 Timema 物种及其有性近缘种的参考基因组，呈现出极低杂合度、群体常遗传均一以及正选择效率偏低等特征。但转座元件负荷并未上升。作者将其归因于该属转座元件本就活性偏低 [81]。

在 Daphnia pulex 中，Paland 和 Lynch 测得专性无性谱系的线粒体蛋白质编码基因积累有害氨基酸替代的速率是有性谱系的四倍 [106]。但现有无性谱系其实很年轻。Tucker 等随后分析了 11 个有性与 11 个无性 D. pulex 基因型，未见针对积累中突变的纯化选择，反倒测出很高的基因转换和缺失速率；他们推断，限制这些克隆寿命的主因或许是杂合性丢失，单凭 Muller 棘轮解释不了 [107]。淡水螺 Potamopyrgus antipodarum 的无性谱系突变积累同样快于有性谱系 [122]，有性与无性混合群体的长期取样结果也与寄生压力和克隆更替一致 [121]。King、Delph、Jokela 和 Lively 则证明，有性螺类频率在地理镶嵌格局中紧随寄生压力变化 [120]。

## 11.4 反面证据与难点

### 11.4.1 选择减慢棘轮

Allen 等指出，选择限制了初级内共生菌中的棘轮，这应能解释它们基因组虽已退化却未普遍灭绝的原因 [14]。Neiman 和 Taylor 认为，无性本身未必是线粒体高负荷的主因。极少重组就能抵消积累 [24]。在蚜虫–Buchnera aphidicola 共生体系中，该共生体在近乎全部 5,000 种蚜虫中已存续 1.5 亿年，但一篇综述提醒，共生体持续退化仍可能收窄环境耐受性与宿主生态范围，潜在地推高灭绝风险 [58]。

### 11.4.2 部分无性生物没有多余负荷

无融合生殖的 Ranunculus auricomus 除少数生殖相关基因外，未检出全基因组范围的突变积累信号 [25, 26]。年龄从 F1 到约 30 万年的克隆杂种鱼虽随克隆年龄积累突变，却未出现预期的非同义变化增加。适合度也没有下降 [27]。Hojsgaard 和 Hörandl 认为，少量兼性有性生殖就足以暴露并清除有害突变 [26]。

### 11.4.3 上位

Kondrashov 的确定性突变假说同时要求高基因组有害突变率与协同上位，平衡时有性群体携带的突变才会少于无性群体 [6, 69, 70]。图 11.6 直接给出了这一对照：相乘适合度下二者平衡重合，协同上位提升有性平均适合度，拮抗上位则拉低它。曾有观点认为协同上位能让棘轮停转 [129]；改用突变效应分布替代单一效应的模拟否定了这一普适结论 [28]，而 Jain 的扩散计算显示，在他分析的适合度函数下，协同相互作用确实能让棘轮速度迅速趋零 [102]。实验证据同样不支持强协同。Elena 和 Lenski 检验了细菌有害突变间的协同作用，并未找到确定性假说所要求的强协同 [124]。de Visser、Hoekstra 和 van den Ende 将偏度检验用于衣藻杂交，把协同上位当作待验的经验问题，不作默认前提 [125]。Charlesworth 的突变–选择分析也表明，重组只在受限的上位条件下占优，单靠突变负荷远远不够 [88]。

### 11.4.4 哪种机制支付了两倍代价？

棘轮只在小群体或不重组基因组中起作用 [15]。确定性突变理论要求每基因组有害突变率大于 1 且伴随协同上位 [6, 69]。红皇后仅获少数实验支持 [8, 92]。Kim 和 Orr 算出，部分 Fisher–Muller 统计量在有性与无性群体中意外接近，重组优势的大小取决于替代模型 [110]。纠缠河岸假说预测，当遗传相似的后代相互竞争时有性生殖占优；这一优势在饱和、具空间结构的群体里最强，扩散混匀基因型后则会减弱 [74]。Hill–Robertson 干扰虽能在大群体中偏爱重组，但优势幅度取决于选择位点数、效应量和图谱长度 [65, 66, 87, 105]。证明自然群体中任何单一机制足够强的证据都很有限 [9, 10, 67]（图 11.4 和图 11.6）。

### 11.4.5 细胞谱系间的选择

Klekowski 在 1988 年的专著中把**二倍体期选择**（分生组织内细胞谱系之间的竞争）归入发育选择。植物生长期间，分生组织中携带有害体细胞突变的细胞谱系可能在竞争中把空间输给其他谱系，发育出的新梢所传递的突变因此少于原始体细胞突变率的预期 [34]。这一过程只是克隆植物中 Muller 棘轮的限定性提醒，无法替代棘轮，本节也未表明它会抵消棘轮。它能清除的负荷其实有限。

现实中的多重条件约束着细胞谱系竞争。突变必须在细胞或扇区水平产生可见的适合度效应，而许多隐性有害突变在二倍体分生组织里被掩盖，轻易逃脱竞争。茎尖又是分层分生组织，曼陀罗正是如此 [36]（见 1.6 节）；葡萄新梢可形成周缘嵌合体，让体细胞突变停留在单一细胞层（L1 或 L2）中而不被清除 [37]。芽变同样可能是稳定留存的体细胞重排，Tempranillo Blanco 的重排就是在体细胞生长期间固定下来的 [33]。苗圃挑选插条作用于整条新梢，与 Klekowski 所说的内部细胞谱系过滤无关。在葡萄克隆中，Callipo 等报告单核苷酸多态性（SNP）和结构变异在编码序列中明显偏少 [40]。这一格局可用于检验二倍体期选择，但不足以证实它，纯化选择以及与 DNA 甲基化相关的突变率差异都是可行解释 [38, 40]。

## 11.5 地位与理由

### 11.5.1 地位标签及其理由

**Muller 棘轮：在不重组基因组中已验证。有性生殖的优势：部分验证。** 棘轮既已在实验中重现 [13, 16, 17]，也能解释新 Y 染色体的退化 [19]。许多无性谱系确实更快积累有害变化 [21, 22, 23]。但例外同样存在 [25, 27]。实验已证明有性生殖能加快适应并抵御寄生者 [8, 18]，但这些机制在自然界维持有性生殖时的相对权重尚未确定 [10]。

### 11.5.2 什么结果会改变判断

若经确认缺乏隐蔽有性生殖、杂交或多倍化的小群体严格无性谱系持续避免有害退化，Muller 棘轮的已验证地位就会削弱；无性甲螨 *Oppiella nova* 的单倍型分化提示，无性甲螨或许能跳出无性生殖常见的死胡同式命运 [56]。有性生殖优势的定级同样可能变动。要从部分验证升为已验证，需开展实验基因组检验，在专性与兼性有性系统中区分竞争机制（这类系统中的分离负荷和重组负荷会让预测变得复杂） [51, 52]，并辅以野外证据，确认老化无性谱系在物种水平上的衰老是否在自然界起作用 [54]。

## 11.6 植物、作物与葡萄

### 11.6.1 无融合生殖植物

两种无融合生殖植物的结果相反。Boechera 的无融合生殖个体呈现出预期的突变积累 [23]，Ranunculus auricomus 却没有，原因可能与兼性有性生殖和多倍性有关 [25, 26]。

### 11.6.2 克隆作物

木薯经驯化和克隆繁殖后携带大量已固定的有害氨基酸变化，有限重组令清除失效 [29]。栽培葡萄杂合状态的有害突变多于野生葡萄，部分源于克隆繁殖对隐性突变的保护 [30]。黎凡特栽培葡萄的预测有害负荷高于欧亚栽培葡萄，符合该群体经历更强选择或起源更近的判断 [97]。在葡萄、菠萝、水稻、大豆和番茄中，预测有害突变的衍生杂合度高于其他基因变异。其中的葡萄和菠萝正是克隆作物 [98]。酿酒葡萄的渐渗区带有更高的有害负荷，多数有害 SNP 与结构变异以杂合状态隐匿，作者将其部分归因于克隆繁殖 [96]。在一个黑比诺系谱里，这些被克隆掩盖的有害变异和结构变异随后被自交清除 [31]。

四倍体马铃薯属减数分裂有限的克隆繁殖同源四倍体，两个定相品种组装中近四分之一位点携带预测的功能失调或有害等位基因。作者指出这一比例很可能偏高 [84]。一个二倍体马铃薯面板包含 367,499 个推断有害变异，约一半位于非编码区，纳入它们使产量的基因组预测准确度提高了 24.7% [85]。含 60 个单倍型的定相马铃薯泛基因组检出 19,625 个推定有害结构变异，有害 SNP 在耦合相中富集于这些结构变异附近 [86]。一株测序深度超 50× 的克隆繁殖 *Cannabis sativa* 品种 Honey Banana 单株，顶部带有近 60 万个独有变异，四个大麻素–萜类途径基因的核苷酸多样性（π）超过均值两倍；作者推测，植株内多样性可能促成了克隆衰退 [64]。

### 11.6.3 体细胞突变

克隆并不是冻结的。植物体细胞突变会不断积累，并可能进入配子 [32]。白色浆果的 Tempranillo Blanco 就源于黑色浆果祖先的一次灾难性体细胞重排，该重排令 313 个基因缺失一个拷贝，其中包括浆果果皮着色所需的功能性 MYB 基因 [33]。一个繁殖了数个世纪的葡萄品种实质上是不重组谱系，突变持续累积，缓慢的棘轮可以运转。不过，长寿树木的体细胞突变率仍可能保持在低位：一株体型为 *Arabidopsis* 100 倍的嵌合体 *Eucalyptus melliodora*，每代突变率仅为 *Arabidopsis* 的 10 倍 [62]；一株两条主干独立演化 330 年的 *Populus trichocarpa*，年均体细胞突变率与表观突变率均低于一年生植物 [63]。

### 11.6.4 断裂的染色体末端

McClintock 在玉米（*Zea mays*）中证明，断裂的染色体末端在某些组织里可以维持不稳定，继而引发进一步重排 [35]。在**断裂–融合–桥循环**中，断裂末端相互融合，后期拉成染色体桥并再度断裂，反复制造重排与丢失，直到末端愈合 [35]。这一机制有别于转座元件插入和平稳的 SNP 分子钟，它会留下倒位重复、染色体桥或波动拷贝数等结构特征，远不止点突变。葡萄克隆中已同时检出结构变异和 SNP [40]，涵盖栽培品种与野生祖先的更大样本亦然 [39]。Tempranillo Blanco 源自一次灾难性的、类染色体碎裂的不平衡重排，令 313 个基因失去一个拷贝 [33]。但这并非桥循环的现成证据。Carbonell-Bejerano 等描述的是类染色体碎裂模式 [33]，单次断裂就能造成半合子缺失而无需循环，类染色体碎裂只属相关现象。对克隆谱系而言，只统计 SNP 会漏掉大型体细胞重排（含潜在的断裂–融合–桥循环），低估真实突变变化 [33, 40]。

## 11.7 用公开数据检验

### 11.7.1 数据

适合此类检验的公开数据集包括成对取样的有性与无性近缘种基因组或转录组，例如 Boechera、月见草或 Timema [21, 22, 23]，以及同一物种的线粒体和核基因 [12]。葡萄品种的克隆及其实生后代同样适用。

### 11.7.2 工具

估计谱系 dN/dS 可用 Codeml 或 HyPhy，给衍生等位基因打分可用 SnpEff 或 SIFT。正向模拟可用 SLiM 或本章脚本。

### 11.7.3 分析

(1) 用外类群确定突变方向。(2) 比较年龄相近的有性与无性谱系中受约束位点与中性位点的突变比 [23]。(3) 排查隐蔽有性生殖或基因转换，它们会拖慢棘轮 [26]。(4) 在合理的 N、U 和 s 下模拟预期转动次数，判断观察到的过量究竟需要棘轮解释，还是单靠 Ne 降低就够了。脚本 [`scripts/ch11_muller_ratchet_figures.py`](../scripts/ch11_muller_ratchet_figures.py) 模拟了三种群体大小下的转动（图 11.2）。脚本 [`scripts/fig11_5_haigh_recombination_transition.py`](../scripts/fig11_5_haigh_recombination_transition.py) 和 [`scripts/fig11_6_epistasis_fisher_muller.py`](../scripts/fig11_6_epistasis_fisher_muller.py) 给出本章所用的转动速率、重组、负荷与固定数值（图 11.5 和图 11.6）。

### 11.7.4 什么结果会推翻这一理论

推翻它的条件很明确。若存在小群体、无基因转换且长期严格无性的谱系，而它相比有性近缘种并无多余有害变化，这一理论就会被推翻。

### 11.7.5 检验克隆中的细胞谱系选择与体细胞重排

检验二倍体期选择的一种做法，是在同一无性繁殖品种的不同克隆间，对比克隆特有的编码区突变与基因间区或 4 倍简并位点突变，并校正突变机会 [38, 40]。校正突变机会后，若编码区突变相对基因间区并未减少，或者嵌合负荷能自由传递，细胞谱系过滤就得不到支持。单看 SNP 远远不够。克隆普查应同步统计结构重排，将倒位重复、染色体桥或波动拷贝数等断裂–融合–桥特征，与单次断裂缺失或类染色体碎裂区分开来 [33, 39, 40]。在嵌合品种中，还应核查克隆特有变异在 L1 与 L2 之间是否受细胞层限制（见 1.7 节） [37]。

## 11.8 近年新发现（2015–2026）

### 11.8.1 有性生殖对适应之益的实验检验

2007 年的理论已表明克隆干扰把无性适应限在对数增长 [41]，2013 年的综述也总结了多位点正选择下遗传牵连压过漂变的情形 [42]。但在长期实验里，分子适应并未停下。对 12 个实验 *Escherichia coli* 群体历经 6 万代的宏基因组测序显示，即便适合度增益放缓，快速的分子适应仍在持续：多个有利变异互相竞争，多数群体出现自发的准稳定共存，选择靶点也随上位与历史偶然性发生转移 [49]。

实验酵母中，有性生殖借减轻克隆干扰改变了固定突变谱，并阻断强有害突变搭便车 [18]；2016 年的综述指出，这意味着有性生殖把有利突变与有害突变解耦 [51]。重组在细菌实验中同样有效。在跨多种适合度景观、具备持续原位有性重组的“无性别” *Escherichia coli* 菌株中，高突变率的有性群体表现胜出，在选择性扫荡中保住了有利突变，并出现把两个有利突变合进更高适合度后代的交配特征，提示克隆干扰得到部分缓解，同时也伴随随机性 [53]。2019 年的无性突变–选择平衡模型测出，弱有害突变能让有利突变体在多种遗传背景上固定，连锁有利突变对增变子固定的影响强于有害突变 [48]。2025 年一篇恒定环境实验综述指出，减数分裂分离与交换可打破负连锁不平衡，比无性生殖更利适应；但在兼性有性生殖或异交与自交混合系统中，一旦超显性和上位诱发分离负荷与重组负荷，高有性生殖率和高重组率的优势便不再明确 [52]。

### 11.8.2 蛭形轮虫等长期无性生物与水平转移

Mark Welch 和 Meselson 在 2000 年报道，蛭形轮虫基因组呈现出长期无性且无遗传交换时预期的等位基因序列分化 [78]。Judson 和 Normark 综述“古老无性丑闻”时则提醒，若干经典案例仍缺能排查隐蔽有性生殖的基因组检验 [80]。2008 年有研究报道，蛭形轮虫端粒区携带大量看似源自细菌、真菌和植物的基因及可动元件，包括完整可转录的含内含子基因，以及一个在 *Escherichia coli* 中能产生有活性酶的类细菌基因 [47]。*Adineta vaga* 基因组被报道与常规减数分裂不兼容，等位区存在重排，基因转换丰富，约 8% 的基因可能来自非后生动物 [79]。2015 年对四种同属蛭形轮虫（两种永久水生、两种定期干燥脱水，其中一种经全基因组确认）的调查测得，近一半外源基因早于 6000 万年前的科级分化，另有数百个为物种特有，表明水平基因转移（HGT）一直在发生，估计速率为每百万年获得 12.8 个、丢失 2.0 个 [59]。这些外源基因主要编码酶。它们在干燥脱水种里更常见，但水生种同样获得了数百个外源基因，并差异性丢失了曾与耐干保护相关的祖先外源基因 [59]。

后来的基因组工作打破了严格无性的解读。耐干与不耐干蛭形轮虫的比较基因组测出，专性水生的 Rotaria 物种同源区分化意外偏低；在 A. vaga 中曾被当作长期无减数分裂证据的若干特征，在近缘种 A. ricciae 中几乎不见 [89]。11 个野生捕获的 *A. vaga* 基因组进一步显示出贴近哈迪–温伯格预期的基因型比例、连锁不平衡衰减、冲突的单倍型系统树和杂交迹象，作者将其解读为个体间遗传交换与重组 [82]。一个染色体水平组装随后检出六对同源染色体和大片段杂合性丢失，符合同源染色体在有丝分裂双链断裂修复或某种改良减数分裂中发生重组的特征 [83]。

其他类群的广泛 HGT 同样存疑。2015 年一项缓步动物分析声称约六分之一基因来自 HGT，补充、扩增并替代了含胁迫耐受基因在内的内源家族 [60]；2016 年独立的 *Hypsibius dujardini* 基因组研究却测得 HGT 比例很低，认定前说源自未清除的污染假象 [61]。两篇论文均未把缓步动物描述为无性生物，这一分歧至今悬而未决 [60, 61]。无性节肢动物则给出相反对照：五个独立起源的专性无性竹节虫谱系相比有性姊妹种积累了更多有害突变 [55]；而无性甲螨 *Oppiella nova* 呈现并非源于杂交或多倍化的单倍型分化（Meselson 效应），支持其长期无性生殖，并提示它避开了演化死胡同 [56]。

## 11.9 常见错误

- 把所有非同义变化过量都归给棘轮。无性谱系中 Ne 降低和选择放松不用转动也能制造同样信号。
- 忘了棘轮速度由 n0 = N exp(−U/s) 决定。单看 N 会误判。
- 把克隆作物当作冻结的基因组。体细胞突变与偶发有性杂交都会改写它们 [32]。
- 试图用单一优势解释所有有性生殖。
- 克隆普查只数 SNP，漏掉结构重排。同样不能把每次大型体细胞重排或果色芽变都直接判作断裂–融合–桥循环 [33]。
- 高估二倍体期选择的清除能力。不能假定它已清掉嵌合体中受细胞层限制的芽变，更不能宣称它会抵消 Muller 棘轮 [37]。

## 11.10 未解决的问题

### 11.10.1 棘轮有多少次是被补偿突变或谱系间选择而不是重组停住的 [14, 20]？

初级内共生菌和动物线粒体 tRNA 的功能进化加速，符合有害突变积累的预期 [11, 12]。但选择似乎限制了初级内共生菌中的棘轮 [14]，*Caenorhabditis briggsae* 的线粒体谱系也在携带非同义替代和异质性缺失的情况下延续了下来 [20]。同样，*Buchnera aphidicola* 已在蚜虫中存活 1.5 亿年，尽管持续的基因组退化可能限制宿主生态范围 [58]。长期存续说明不了衰退已停。单看持续存在无法区分停滞的衰退与缓慢的侵蚀；弄清补偿突变或谱系选择停住棘轮的频率，离不开年轻与古老不重组支系间的成对基因组和适合度比较，同时还要排除隐蔽重组 [14, 20, 24]。

### 11.10.2 多少兼性有性生殖足以防止无融合生殖和克隆植物的退化 [26]？

无融合生殖的 *Boechera* 在保守位点积累的衍生等位基因多于有性近缘种 [23]，*Ranunculus auricomus* 却未见全基因组积累信号，背后可能涉及兼性有性生殖和多倍性 [25, 26]。有性比例的阈值至今不明。大型兼性异交群体模型显示，当异交和重组相对适合度差异十分罕见时，遗传牵连会大幅拉低选择效率 [43]。一篇实验演化综述也提醒，若超显性与上位引起分离负荷和重组负荷，兼性有性生殖或异交与自交混合系统中高有性生殖率和高重组率的收益就不那么清晰 [52]。测出植物里的这一临界点，需要对直接测定过异交率和倍性的克隆及无融合生殖谱系开展配对基因组负荷估计 [23, 25, 26]。

### 11.10.3 是哪种机制或机制组合让有性生殖在两倍代价下得以维持 [9, 10]？

没有任何单一机制能轻易解释所有类群中的有性生殖：Muller 棘轮主要在小群体或不重组基因组中运转 [15]，Kondrashov 模型要求基因组有害突变率高于 1 [6]，红皇后动态也只在少数系统里获实验验证 [8]。多元论观点提示突变与环境因素可能合力起效 [9]，纳入漂变、空间结构和波动选择的模型则界定了有性生殖受青睐的区间 [10]。代价本身同样需要实测。一篇综述追问两倍代价究竟源于雄性、基因组稀释还是二者兼有，以及它如何随情境变动 [45]，户外大型围隔实验则给出了与两倍雄性代价高度一致的结果 [50]。识别主导机制组合，必须在自然群体中同步测定代价与选择优势 [9, 10, 45, 50]。

### 11.10.4 哪种关于有性生殖的解释在哪个类群中成立，能否用数据区分？

不同谱系维持有性生殖的原因各异。维持机制可能是 *Caenorhabditis elegans* 中的寄生者协同进化 [8]、实验酵母中的干扰减轻 [18]，或是老化无性谱系多样化速率随年龄下降触发的物种水平选择 [54]。实验基因组学能检验有性生殖在恒定环境中是否把有利突变与有害突变解耦，或是否打破负连锁不平衡 [51, 52]。不过，在多基因适应与多个重组修饰因子共存时，准确测定干扰依然棘手 [52]；在判断实测收益是否足够前，还须逐个系统量化有性生殖的总代价 [45, 50]。跨类群甄别这些假说，有赖于整合自然代价估计、基因组连锁不平衡、生态寄生压力以及无性谱系年龄分布的联合数据集 [10, 45, 52, 54]。

### 11.10.5 极大无性群体中的选择能否阻止棘轮？

虽然 n0 = N exp(−U/s) 随 N 等比增大 [3]，但 n0 远高于 100 时棘轮依旧转动 [4]。扩大群体挡不住棘轮。在大型无性群体里，克隆干扰把适应速率压成随 N 和突变率呈对数增长 [41]。快速适应群体中，遗传牵连使中性多样性几乎不随 N 变化 [42]；在存在罕见重组的兼性异交群体中，即便 Ns ≫ 1，|s| 低于阈值 sc 的等位基因也表现得近乎中性 [43]。理论模型划定了连锁有利与有害突变共同拖慢适应的参数区 [48]，历经 6 万代的 *Escherichia coli* 群体则直接呈现了相互竞争的有利变异 [49]。鉴于 Hill–Robertson 干扰随 N 增大而增强 [15]，解开这一难题需在不同群体规模下同步追踪有害突变固定与选择性扫荡 [48, 49]。

### 11.10.6 类似棘轮的衰退如何作用于克隆繁殖作物？

木薯携带大量已固定的有害氨基酸变化，有限重组阻碍了清除 [29]；栽培葡萄既庇护杂合有害突变 [30] 和可被自交清除的结构变异 [31]，又存在体细胞重排 [33] 和克隆特有变异 [38, 40]。一株 *Cannabis sativa* 的顶部富集了最多独有变异，作者推测植株内多样性促成了已报道的活力和大麻素含量下滑 [64]。长寿树木的突变率却偏低。*Eucalyptus melliodora* 的体细胞突变率较低 [62]，*Populus trichocarpa* 的年均突变率低于一年生植物 [63]，体细胞突变还能长期留在分生组织细胞层中 [37] 或进入配子 [32]。理清克隆衰退机制，应在年代明确的无性克隆和有性后代中同步追踪 SNP、重排与性状表现 [33, 40, 64]。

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
