# 第 58 章 大脑、行为与神经计算理论

**状态：A 部分验证（小鼠视觉皮层与灵长类多巴胺神经元中已报告视运动失配及受预期塑造的信号，但独立误差神经元缺乏证据，且自由能原理的普适性存在争议；现代证据 [70, 73, 74, 75, 76, 80]）；B 已验证（小鼠中的活动依赖标记、消融与光遗传学再激活已直接检验记忆印迹细胞，但细胞变化下的记忆持久性及向啮齿类以外物种的推广仍未解决；现代证据 [2, 59, 60, 63, 66]）；C 部分验证（连接组约束模型可预测*Drosophila*的感觉运动与视觉反应，配准数据亦将小鼠视觉皮层结构与功能关联，但布线图忽略了神经调质与动力学；现代证据）。**

## 58.1 内容与历史

### 58.1.1 理论的陈述

现代神经计算与实证神经科学主要依托三套理论框架。预测加工与自由能原理认为，大脑依靠分层生成模型预测感觉输入，并通过最小化预测误差（即变分自由能）来更新信念或行动 [4, 5, 6]。印迹理论主张，记忆存储于学习期间被激活的稀疏印迹细胞群体中，这些细胞可被标记与操纵，用于探究提取过程 [2]。连接组学则从解剖结构切入。该思路认为，神经系统的突触布线图（即连接组）约束了神经环路的计算方式，为研究功能提供结构基础。另外，整合信息论试图将主观现象体验与大脑的物理基底联系起来 [3]。

### 58.1.2 历史与关键论文

现代神经计算理论建立在 20 世纪至 21 世纪初的一系列解剖学、生理学与数学工作之上。1962 年，Hubel 与 Wiesel 剖析了猫视觉皮层的感受野、双眼相互作用与功能架构 [12]。1971 年的哺乳动物古皮层模型提出，简单记忆可存于约 10⁵ 个细胞中约 200 个放电细胞的稀疏表征内 [17]。1973 年，对麻醉兔穿通通路纤维的重复刺激在齿状区诱发了持续 30 min 至 10 hr 的突触传递长时程增强 [16]。1982 年，神经网络模型展示了内容可寻址记忆如何从大量简单互联神经元中集体涌现 [11]。1986 年，线虫神经布线图绘制完成。研究者经连续电镜重建绘出雌雄同体*Caenorhabditis elegans*的整个神经系统，包含 118 类共 302 个神经元、约 5000 个化学突触、2000 个神经肌肉接头与 600 个缝隙连接 [8]。

1992 年，新皮层模型提出互逆通路机制，将自上而下的模板重建向下传递，把未被预测的特征向上传递 [10]。1999 年，视觉皮层分层预测编码模型显示，携带残差预测误差的单元在自然图像刺激下，会发展出类似简单细胞的感受野与终端抑制效应 [7]。2001 年，还原论框架将学习与记忆表述为已识别神经细胞内的分子活动 [9]。2005 年，两项工作同期发表。一项在背尾内侧内嗅皮层报道了形成三角形空间地图的网格细胞 [15]，另一项提出了绘制人类连接组的策略 [13]。“印迹”（engram）一词由 Richard Semon 于 1904 年提出，现代研究则建立在 Semon、Lashley、Hebb、Penfield、Milner、McConnell 与 Thompson 的工作之上 [14]。

## 58.2 预测

### 58.2.1 预测加工

预测加工模型假定，感觉皮层依托分层生成模型，从含噪声的感觉输入中推断最可能的原因 [5, 6, 21]。信息流在皮层层级中双向传递。从高级脑区到低级脑区的反馈传递自上而下的预测，前馈通路则传递残差预测误差 [7, 10]。在自由能原理下，感知推断与学习均源于变分自由能的最小化，其中学习经由赫布可塑性或脉冲时间依赖可塑性实现 [4, 6, 21]。主动推断将此框架延伸至行为：智能体既可以更新概率信念，也可以采取行动使感觉输入符合预测，从而降低自由能 [19, 20]。该框架预测皮层具有分层感觉组织、驱动性前馈与调制性反馈连接的功能不对称，以及重复抑制、失配负波与经典感受野之外的效应 [6, 24]。这一思路随后扩展到无颗粒运动皮层架构 [25]，以及用于解释情绪与自我感的内感受推断 [22, 26]；互补研究则提出，大脑会在预结构化架构中优化多样化的代价函数 [23]。

![图 58.1](../figures/ch58/fig58_1_predictive_processing_visuomotor_mismatch.png)

**图 58.1. 感觉皮层中的预测加工与视运动失配。** 子图（a）展示分层预测编码，其中自上而下的反馈从高级皮层区传递预测至低级皮层区，前馈连接传递残差预测误差。子图（b）总结小鼠初级视觉皮层第 2/3 层胞内记录，兴奋性神经元在视运动失配期间计算自上而下运动相关输入与自下而上视觉流输入之间的差值，并伴随经验依赖的生长抑素阳性（SST+）中间神经元去抑制。本图为基于章节概念与引用文献绘制的原理示意图与示意曲线 [6, 7, 74, 75]（图中文字为英文）；由 [`scripts/fig58_1_predictive_processing_visuomotor_mismatch.py`](../scripts/fig58_1_predictive_processing_visuomotor_mismatch.py) 生成。
数据来源：[6, 7, 74, 75]；[需补引: 本子图公开数据集]。

### 58.2.2 记忆印迹

印迹理论预测，学习会招募一个稀疏且非随机的神经元子集，其再激活介导记忆提取 [2, 27, 32]。沿袭 Semon 与 Hebb 的思路，长时程增强（LTP）与长时程抑制（LTD）等活动依赖的突触修饰被认为编码了记忆痕迹 [27, 30, 33]。针对通过活动依赖标记捕获的候选印迹，学界已提出四项界定标准 [29]。巩固理论预测存在快速的细胞/突触巩固，以及在海马与新皮层环路间重组记忆的较慢系统巩固 [28, 31]。不过，巩固未必一劳永逸。外侧与基底杏仁核中被再激活的恐惧记忆会重返不稳定状态，需要从头合成蛋白质才能完成再巩固，提示某些记忆的巩固可能永不终结 [31, 34]。

### 58.2.3 整合信息与全局工作空间理论

学界主要有四条理论路径试图解释意识的生物学与物理基础：整合信息论（IIT）、全局神经元工作空间（GNW）理论、高阶理论（HOT），以及重入或预测加工理论 [35]。IIT 将信息、整合与排斥三项现象学公理转化为数学公设，提出意识对应于具有最大内在因果力量的物理基底所生成的整合信息（Φ） [3, 37, 42, 47]。GNW 理论则强调全局广播。该理论认为，带有循环加工的非线性网络点火会放大某一表征，并在前额叶–顶叶网络中展开全局广播，由此产生意识通达 [36, 39, 44]。HOT 认为，意识觉知依赖于对自身心理状态的高阶表征 [40, 45]。关于意识神经相关物（足以产生特定知觉的最小机制）的综述主张其位于后部皮层热区 [41]，扰动复杂度指数（PCI）则结合皮层刺激与算法压缩来临床评估意识水平 [43]。

![图 58.4](../figures/ch58/fig58_4_consciousness_theories_iit_gwt.png)

**图 58.4. 两种意识理论：整合信息理论（IIT）与全局神经工作空间（GNW）理论。** 子图（a）展示 IIT，该理论认为意识对应于具有最大内在因果效力的因果网络所产生的整合信息（Φ > 0），与后部皮层热点区相关，并预测持续的后部皮层同步活动与高扰动复杂度指数（PCI）[3, 37, 41, 42, 43, 47]。子图（b）展示 GNW 理论，该理论认为意识通达源于专门化模块（感觉、记忆、运动、注意）向共享工作空间汇入，并在前额—顶叶网络上触发晚期非线性点燃与全局广播 [36, 39, 44]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[3, 36, 37, 39, 41, 42, 43, 44, 47]。

## 58.3 支持证据

### 58.3.1 连接组

高分辨率电子显微镜（EM）已在多个模式神经系统中绘出突触分辨率的布线图。线虫连接组已覆盖两种成年性别与发育期。继 1986 年雌雄同体*Caenorhabditis elegans*图谱 [8] 之后，两种成年性别*C. elegans*的全身连接组揭示，性别共享神经元中存在性二态连接 [51]；八只同基因型*C. elegans*出生后发育过程的重建则显示，整体支架虽得以保留，突触却发生显著重塑，网络随年龄变得更趋前馈与模块化 [55]。在*Drosophila melanogaster*中，连接组已覆盖幼虫蘑菇体 [58]、整个幼虫大脑（3016 个神经元、548,000 个突触） [49]、成年雌蝇电镜体积 [57]、成年中央脑、成年蘑菇体 [56] 与成年中央复合体 [50]。完整的成年雌蝇全脑布线图涵盖 139,255 个神经元与 5 × 10⁷ 个化学突触 [53]，其中 30% 的连接组呈现富俱乐部组织 [48]。

哺乳动物皮层重建也在推进。一立方毫米人类颞叶皮层已被重建，包含约 57,000 个细胞与 1.5 亿个突触 [54]。在小鼠中，MICrONS 数据集将约 75,000 个视觉皮层神经元的钙成像，与超过 200,000 个电镜重建细胞及 5 亿个突触配准在一起 [52]。

### 58.3.2 印迹细胞的标记与操控

借助小鼠中的活动依赖神经标记与光遗传学或遗传学操纵，学界已直接检验印迹的必要性与充分性 [2, 27, 29]。必要性来自消融实验。恐惧学习后消融过表达 CREB 的外侧杏仁核神经元会阻断恐惧表达，删除随机神经元则无此效应 [65]。充分性则由激活实验证实：用光遗传学再激活经通道视紫红质-2 标记的海马齿状回神经元，可在不同情境中诱发僵直行为 [63]。在另一情境学习期间人工激活情境标记的群体，会制造混合或虚假联想记忆 [62, 64]；在相反效价条件反射期间再激活齿状回情境印迹能反转其效价，再激活基底外侧杏仁核印迹则不能 [61]。

后续实验推进至突触与跨脑区层面。对杏仁核听觉输入施加光遗传学 LTD 与 LTP，可分别使恐惧记忆失活和再激活 [30]。恐惧获得与消退由不同的齿状回群体分别控制 [66]。双色 eGRASP 显示，接受 CA3 印迹输入的 CA1 印迹细胞，其树突棘数量与大小均增加 [67]。前额叶印迹细胞在海马支持下成熟 [59]；即便蛋白合成抑制剂诱发了逆行性遗忘，光遗传学激活印迹细胞依然能恢复恐惧记忆 [60]。

![图 58.2](../figures/ch58/fig58_2_engram_labelling_systems_consolidation.png)

**图 58.2. 小鼠中的印迹细胞标记、操纵与系统巩固。** 子图（a）展示恐惧条件反射期间利用通道视紫红质-2（ChR2）对海马齿状回神经元进行活动依赖标记，以及足以在中性情境中诱发僵直的光遗传学再激活。子图（b）展示随时间推移的系统巩固过程：初始学习期间生成的前额叶新皮层印迹细胞在海马支持下功能成熟，而海马印迹细胞转为沉默、基底外侧杏仁核印迹细胞保持稳定。本图为基于章节概念与引用文献绘制的原理示意图（图中文字为英文）；由 [`scripts/fig58_2_engram_labelling_systems_consolidation.py`](../scripts/fig58_2_engram_labelling_systems_consolidation.py) 生成。
数据来源：[2, 59, 63]；[需补引: 本子图公开数据集]。

### 58.3.3 皮层的预测误差信号

多个模式系统已测得感觉与奖赏预测信号。在灵长类中，多巴胺神经元发出关于未来显著与奖赏事件预测变化或误差的信号 [73]。在小鼠初级视觉皮层（V1）中，胞内记录显示第 2/3 层（L2/3）兴奋性神经元计算自上而下运动相关输入与自下而上视觉流输入的差值，对视运动失配产生超极化或去极化响应，颗粒下层神经元则对此类输入进行正向整合 [74]。虚拟现实饲养实验表明，L2/3 失配反应具有经验依赖性，由生长抑素阳性中间神经元抑制的短暂解除所驱动 [75]。听觉皮层的一项批判性综述发现，动物与人类的反应确实体现了分层组织的预期及对意外刺激省略的响应 [70]。建模研究将预测编码与经典皮层微环路及枕核增益控制联系起来 [6, 24, 71]，小鼠全脑记录则显示，V1 神经元同时编码视觉刺激以及自发面部运动和觉醒水平 [68]。

## 58.4 反面证据与难点

### 58.4.1 自由能原理是否可证伪？

自由能原理（FEP）的可证伪性存疑。其难点在于，它究竟是一项可证伪的实证理论，还是一个几乎能拟合任何现象的通用数学框架 [4, 78, 80]。对弱耦合非平衡线性随机系统的分析显示，FEP 所需的马尔可夫毯条件与螺线管流限制，仅在缺乏典型感知–行动不对称性的极窄参数空间内成立，且与变分推断的联系在一般情况下并不成立 [76]。批评者认为，FEP 通过“马尔可夫毯技巧”泛化了贝叶斯推断，主动推断预设了感知与行动，并未解释二者 [80]；哲学分析据此区分了认识论上的“Pearl 毯”与形而上学上的“Friston 毯” [79]。实证层面，听觉皮层中独立预测与误差神经元的证据仍缺失，振荡与精度结果喜忧参半 [70]，将预测加工与前馈模型区分开来依然困难 [5, 69]。

记忆存储与稳定性也面临挑战。逆行性遗忘后的光遗传学恢复实验，挑战了巩固诱发的突触强化是否为存储所必需的假设 [60]。此外，每周小鼠 CA1 成像显示，尽管存在 15–25% 的稳定重叠，活跃位置细胞群体仍逐日漂移 [77]。

### 58.4.2 意识理论难以检验

各类意识理论大多平行发展且缺乏直接比较，难以判断它们彼此的关系，也不易在实证上加以区分 [35]。针对时间序列数据的实用整合信息度量，同样难以赋予测量值明确的物理意义 [46]。一项预注册对抗性合作让 256 名人类参与者观看阈上刺激，同步采用 fMRI、MEG 与颅内 EEG 检验整合信息论（IIT）与全局神经元工作空间理论（GNWT） [81, 82]。结果显示，意识内容出现于视觉、腹侧颞叶与额下皮层，枕叶与外侧颞叶的持续反应反映刺激时长，额叶与早期视觉区之间存在内容特异性同步 [82]。这些发现挑战了两者的关键论点：IIT 缺乏后部皮层的持续同步，GNWT 缺乏刺激结束时的点火，且前额叶对某些意识维度的表征有限 [82]。两种理论均未获证实。该研究由此主张建立定量的检验框架 [82]。

### 58.4.3 连接组不等于功能

电镜重建的布线图本身无法确定神经系统如何计算或产生行为 [84, 89]。神经调质会动态改写环路。在甲壳类、*C. elegans*、*Drosophila*与脊椎动物视网膜中，神经调质改变内在放电特性与有效突触强度，在固定解剖支架上重构功能环路 [84, 89, 93]。单一超微结构图谱因此编码了多条活跃与潜在环路，且神经调质在可变、简并的参数下呈现状态依赖性 [89, 92]。连接组还面临采样局限：重建通常只针对一个或少数个体，而同基因型*C. elegans*已表现出显著的个体间连接差异 [55]。将常见神经科学分析方法应用于具有已知真值的经典微处理器时，仅能揭示结构而无法解释其信息处理层级 [91]。批评者据此认为，神经干预与连接组必须配合细致的行为分解，方能识别底层算法 [87]。

## 58.5 地位与理由

### 58.5.1 地位标签及其理由

陈述 A（预测加工与自由能原理）评定为**部分验证**。直接实验支持了特定环路中的预测计算，包括小鼠 V1 L2/3 中的视运动失配相减 [74, 75]、灵长类多巴胺神经元中的奖赏预测误差 [73] 以及听觉皮层中的分层预期效应 [70]。不过，证据缺口依然明显。独立预测与误差神经元缺乏证据 [70]，数学与概念分析也持续质疑自由能原理的普适性与可证伪性 [76, 79, 80]。

陈述 B（记忆印迹）评定为**已验证**。多项独立小鼠实验通过标记、消融与光遗传学再激活直接检验了印迹细胞，证明了其对于恐惧提取、虚假记忆、效价反转、消退以及逆行性遗忘恢复的必要性与充分性 [59, 60, 61, 62, 63, 65, 66]。不过，直接证据仍有物种局限。摘要中的直接操纵证据目前主要限于啮齿类 [2]。

陈述 C（连接组作为计算约束）评定为**部分验证**。连接组约束模型可预测*Drosophila*的感觉运动与视觉反应 [85, 86]，配准的小鼠视觉皮层数据也将结构与功能相连 [52]。即便如此，布线本身仍不充分。连接图谱忽略了神经调质、动力学与个体变异 [55, 84, 89, 93]。

### 58.5.2 什么结果会改变判断

新证据将直接改变上述判断。若跨模态、跨物种实验识别出独立的预测与误差神经元，并将预测加工与前馈替代方案区分开来，陈述 A 将移向“已验证”；若这些预测失败或自由能原理未能提供独特实证约束，则会推向“存在争议” [69, 70, 76]。若印迹操纵在啮齿类以外获得成功，并解释了突触更新与表征漂移下的记忆持久性，陈述 B 的适用范围将进一步扩展 [2, 31, 77]；若被标记群体仅充当提取触发器，其范围将收窄 [60]。若融入神经调质的连接组模型能在脊椎动物与昆虫中均预测出新的环路行为，陈述 C 将移向“已验证”；若持续失败，则会推向“存在争议”。至于意识理论，进一步的对抗性实验将检验整合信息论与全局工作空间理论能否通过定量测试 [3, 82]。

## 58.6 植物、作物与葡萄

### 58.6.1 没有神经元的植物信号与信息处理

植物缺乏神经元与大脑，但仍能在组织间传递快速的长距离电信号与化学信号 [83, 96, 100]。在*Arabidopsis thaliana*中，叶片受伤会触发谷氨酸释放，被谷氨酸受体样离子通道（GLR3.2、GLR3.3 与 GLR3.6）感知，进而启动经韧皮部与胞间连丝传播的 Ca²⁺ 信号，并引发与远端茉莉酸防御相关的膜去极化 [96, 105]。韧皮部可独立于 GLR3.3 与 GLR3.6 传导动作电位 [100]；根部局部盐胁迫则诱发速度高达 400 μm/s 的皮层与内皮层 Ca²⁺ 信号 [102]。其他植物与真菌也存在电信号。在捕蝇草（*Dionaea*）中，机械感受器触发动作电位并通过计数刺激驱动捕虫夹闭合 [97]，*Aloe vera*的电压门控 K⁺ 通道表现出忆阻器特性 [103]，担子菌真菌也能在菌丝网络中传导脉冲电信号 [98]。

这类信号是否构成智能或学习，尚存争议。有学者主张植物智能 [94, 99, 106]，并报道了*Mimosa pudica*习惯化 [104] 与豌豆（*Pisum sativum*）联想学习 [101]。但更大样本的盲法重复未能确认豌豆联想学习 [95]，另一项分析则认为植物具有意识的可能性几乎为零 [83]。另外，当前参考集中无摘要报告葡萄或主要大田作物的电信号实验 [需补引: 葡萄或作物物种中的长距离电信号或钙信号研究]。

![图 58.5](../figures/ch58/fig58_5_plant_signalling_without_neurons.png)

**图 58.5. 拟南芥（*Arabidopsis thaliana*）中不依赖神经元的长距离植物信号传递。** 叶片受伤后释放谷氨酸（Glu），由类谷氨酸受体离子通道（GLR3.2、GLR3.3 和 GLR3.6）感知，触发经维管组织（韧皮部与胞间连丝）传播的 Ca²⁺ 波与电去极化信号，抵达远端未受损叶片后激活系统性茉莉酸（JA）防御反应 [83, 96, 100, 105]。右下插图示意维管筛管膜上的 GLR 离子通道结合谷氨酸并介导 Ca²⁺ 内流。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[83, 96, 100, 105]。

## 58.7 用公开数据检验

### 58.7.1 数据

公开神经生物学数据集现已涵盖纳米级解剖、单细胞转录组、大规模生理学与标准化行为。连接组资源覆盖果蝇与小鼠。其中包括成年雌蝇*Drosophila melanogaster*全脑电镜体积 [57]、FlyWire 全脑布线图与 Codex [48, 53, 107]，以及将约 75,000 个小鼠视觉皮层神经元钙成像与超过 200,000 个电镜重建细胞及 5 亿个突触配准的 MICrONS 数据集 [52]。单核 RNA 测序调查涵盖超过三百万个成年人脑细胞核（461 个簇、3313 个亚簇） [109]，以及约 130 万个小鼠同皮层与海马细胞 [110]。人类连接组计划通过 ConnectomeDB 提供多模态 MRI 与行为数据，以及每半球 180 个脑区的皮层分区图 [112, 113]。啮齿类方面，跨 42 个小鼠脑区约 30,000 个神经元的 Neuropixels 记录 [108]，以及国际大脑实验室涵盖 7 个实验室 140 只小鼠 500 万次选择的数据库 [111] 均已公开。

### 58.7.2 工具

开源软硬件覆盖神经研究各主要阶段。在数据采集端，Neuropixels 硅探针提供 384 个记录通道以寻址每根探针杆上的 960 个位点 [116]；Neuropixels 2.0 进一步微型化并增加自动事后稳定算法，可实现跨数周乃至数月的单神经元追踪 [119]。GCaMP6 钙指示剂能在活体检测单动作电位与树突棘瞬变 [125]，受限非负矩阵分解 [124] 与 CaImAn 则自动完成运动校正、解混、反卷积与跨场次配准 [114]。在电镜重建与连接组学中，自动分割采用泛洪填充网络 [122] 与局部形状描述符 [117]，定量树突上下文指导校对 [123]，FlyWire 支持浏览器协同校对 [107]，基于 R 的 natverse 套件整合神经解剖分析 [120]。在行为与计算分析环节，DeepLabCut 实现无标记姿态估计 [115]，SLEAP 可在每秒超过 800 帧的速度下追踪多只动物 [118]；MNE-Python 支持 M/EEG 分析 [126]，PyPhi 实现离散二值系统的整合信息计算 [121]。

### 58.7.3 分析

利用公开数据集检验神经计算理论，依赖于将群体动力学、网络拓扑及机制计算模型直接与行为相连。群体活动分析常从降维切入。高斯过程因子分析（GPFA） [135] 与序列自编码器（经由动力系统的潜在因子分析） [131] 从脉冲数据中提取低维单试次轨迹 [133]，揭示伸手动作中的振荡动力学 [134] 与运动流形 [132]。小鼠全脑分析绘出分布式的感觉、选择、行动与自发行为变量 [68, 108]。图论连接组分析量化二节点与三节点基序、富俱乐部组织及神经毡子网络 [48]。机制检验一方面将目标驱动的分层卷积神经网络与灵长类腹侧视觉皮层反应及图像级心理物理数据进行对比 [127, 128, 129, 130]，另一方面针对时间序列数据推导自由能与整合信息度量 [21, 46]。

### 58.7.4 什么结果会推翻这一框架

当未测量的行为或生理变量主导记录到的神经活动时，检验神经计算理论的标准分析流程就会失效。小鼠初级视觉皮层便是例证。该脑区很大一部分试次间变异性可由自发面部运动与觉醒解释，忽视非指令性行为可能把运动或状态信号误归因于感觉编码 [68]；借助 DeepLabCut 或 SLEAP 则可控制这一混杂因素 [115, 118]。此外，经 CaImAn 分析的钙成像在时间动力学上慢于单脉冲 Neuropixels 记录，无法仅靠钙迹线检验亚毫秒级时序假说 [114, 116]。跨实验室未能标准化行为任务同样会破坏跨研究比较 [111]。

## 58.8 近年新发现（2015–2026）

### 58.8.1 果蝇脑区的连接组

2017 至 2025 年间，电子显微镜连接组学从单一昆虫脑区迅速扩展至全脑及配准的哺乳动物皮层环路。早期突破集中在无脊椎动物。2017 年，重建工作绘出*Drosophila*幼虫蘑菇体（主要为随机肯扬细胞输入，辅以定型单投射神经元输入与循环连接） [58]，以及成年蘑菇体 α 叶全部 983 个神经元，其中 6% 的肯扬细胞至输出神经元突触接收直接多巴胺输入，并发现了意料之外的 KC-DAN 与 DAN-MBON 突触 [136]。2019 年，两种性别*C. elegans*的连接组揭示了广泛的性二态性 [51]。2020 年，成年*Drosophila*中央脑连接组界定了与遗传工具相连的细胞类型与分区，另一项成年蘑菇体连接组则揭示了视觉输入及下行输出 [56]。2021 年，成年*Drosophila*中央复合体连接组发现了头朝向吸引子与矢量导航基序 [50]，八只同基因型*C. elegans*大脑显示感觉与运动通路随年龄重塑，中央决策环路维持稳定 [55]。2023 年，*Drosophila*幼虫全脑连接组（3016 个神经元、548,000 个突触）揭示了多感觉整合、循环回路及类似深度学习的捷径 [49]。

2024 年，完整的成年雌蝇全脑连接组绘出 139,255 个神经元与 5 × 10⁷ 个化学突触 [53]，具 30% 富俱乐部组织 [48]。2024 年的两项模型从结构检验功能。全脑漏电整合发放模型预测了经光遗传学验证的进食与梳理环路 [85]，64 类细胞视叶模型与 26 项研究吻合 [86]。哺乳动物皮层也进入大尺度重建：2024 年重建了一立方毫米人类颞叶皮层（约 57,000 个细胞、1.5 亿个突触） [54]，2025 年 MICrONS 将约 75,000 个小鼠视觉皮层成像神经元与超过 200,000 个细胞及 5 亿个突触相配准 [52]。

![图 58.3](../figures/ch58/fig58_3_drosophila_connectome_constrained_models.png)

**图 58.3. *Drosophila melanogaster* 全脑与脑区连接组。** 子图（a）总结成年 *Drosophila melanogaster* 中央脑与全脑布线图（139,255 个神经元与 5 × 10⁷ 个化学突触），突出显示 30% 连接组上的富俱乐部组织。子图（b）展示受连接组约束的成年果蝇全脑模型（预测进食与梳理环路的全脑漏电整合发放模型）与 64 类细胞视叶模型（与 26 项研究结果吻合）如何预测经实验验证的感觉运动与视觉运动反应。本图为基于章节概念与引用文献绘制的原理示意图（图中文字为英文）；由 [`scripts/fig58_3_drosophila_connectome_constrained_models.py`](../scripts/fig58_3_drosophila_connectome_constrained_models.py) 生成。
数据来源：。

### 58.8.2 记忆印迹

2012 年，对小鼠海马齿状回标记神经元的光遗传学再激活被证明足以唤起恐惧记忆提取 [63]。后续研究转向分布式脑网络。2015 至 2020 年间，啮齿类实验绘出了印迹在脑网络中的存储、修饰与重组机制 [2, 27, 28]。2015 年，在蛋白合成抑制剂诱发逆行性遗忘的条件下，光遗传学激活经标记的小鼠印迹细胞仍恢复了情境恐惧记忆，表明巩固诱发的突触强化并非存储所绝对必需 [60]。2017 年的小鼠印迹细胞追踪显示，远期情境恐惧记忆所需的前额叶新皮层印迹细胞在初始学习期间经由海马–内嗅与基底外侧杏仁核输入生成，随后在海马支持下成熟，海马印迹逐渐沉默，基底外侧杏仁核印迹持续存在 [59]。2018 年，小鼠 CA3 与 CA1 锥体细胞间的双色 eGRASP 显示，恐惧条件反射增加了接收 CA3 印迹输入的 CA1 印迹细胞上的树突棘数量与大小 [67]。2019 年，小鼠齿状回标记显示恐惧消退抑制了原始恐惧印迹并激活了消退印迹，双向操纵二者可控制抑制与复发 [66]。2015、2018 与 2020 年的综述综合了这些发现，指出细胞与突触变化下的记忆持久性仍未解决 [2, 27, 28]。

### 58.8.3 自由能原理

2010 年，自由能原理作为统一大脑理论被提出，试图通过最小化惊讶或变分自由能连接生物学与物理学理论 [4]。2015 至 2025 年间，研究分化为两条路线：一条阐述形式化过程理论，另一条对预测加工及意识理论开展严格数学与实证检验。过程理论先给出具体推演。2017 年的工作在马尔可夫决策过程中将神经动力学推导为变分自由能梯度下降，复现了重复抑制、失配负波、位置细胞活动与多巴胺传递 [20]。2018 年的观点文章将预测加工定位为经典皮层计算并勾勒了证伪检验 [18]；平行工作则借预结构化架构中的多样代价函数，将深度学习与神经科学结合起来 [23, 127, 128]。数学与概念批评随后集中出现。2021 年的分析认为，自由能原理通过“马尔可夫毯技巧”泛化了贝叶斯推断，主动推断预设了感知与行动 [80]。2022 年对弱耦合非平衡线性随机系统的数学分析显示，马尔可夫毯与螺线管流条件仅在极窄参数空间内成立，与变分推断的联系在一般情况下失效 [76]。在意识理论方面，包括整合信息论在内的学说 [3, 35] 于 2025 年接受了涵盖 256 名人类的预注册对抗性合作检验，挑战了 IIT 与 GNWT 的关键论点 [81, 82]。

## 58.9 常见错误

1. 把连接组当作完整的功能解释。解剖布线忽略了神经调质、动力学与状态依赖性重构，一张图谱实际上编码多条活跃与潜在环路 [84, 89, 93]。
2. 把小鼠印迹群体等同于“记忆本身”。小鼠标记识别的只是特定任务中提取所必需或充分的稀疏细胞，细胞变化下的记忆持久性仍未解决，也不能假定人类机制完全相同 [2, 60, 63]。
3. 假定预测编码已在整个皮层得到证实，或自由能原理已获确认。现有证据并不支持这类结论。听觉皮层中独立预测与误差神经元的证据仍缺失 [70]，数学分析也挑战了 FEP 的普适性 [76]。
4. 将意识神经相关物视为已验证的理论。涵盖 256 名人类参与者的对抗性检验已挑战 IIT 与 GNWT 的关键预测 [82]。
5. 将植物电信号或 Ca²⁺ 信号等同于动物神经元、学习或意识。植物缺乏神经元。盲法重复未能确认豌豆学习 [95]，进化分析认为植物意识几乎为零 [83]。
6. 谈论决定复杂行为的“某个基因”。自然行为变异通常是多基因、模块化的，或受基因–环境交互塑造，并不取决于单个决定性基因 [148, 151, 156, 159]。

## 58.10 未解决的问题

### 58.10.1 意识是什么？

意识的神经基础目前尚无定论。整合信息论（IIT）、全局神经元工作空间理论（GNWT）、高阶理论与预测加工理论等主要学说提出了不同的物理基底，对所要解释的主观体验方面也存在分歧 [3, 35, 36]。IIT 将意识定义为来自最大内在因果力量的整合信息 [3]，GNWT 将意识通达联系于非线性点火与全局广播 [36]，主动推断则通过内感受与分类界定情绪 [22]。现有数据包括神经影像、电生理、临床扰动复杂度指数，以及 2025 年涵盖 256 名人类并使用 fMRI、MEG 与颅内 EEG 的对抗性合作 [81, 82]。该研究挑战了 IIT 与 GNWT 的关键论点，既未见持续的后部同步，也未见刺激结束时的点火，两种理论均未能解释意识知觉的全部特征 [82]。下一步需建立定量框架，并开展更多比较其他理论的预注册对抗性检验。

### 58.10.2 连线如何产生功能？

即便在已拥有完整突触分辨率连接组的物种中，突触连接如何产生神经计算与适应性行为依然是开放问题。*C. elegans*、*Drosophila*幼虫与成年*Drosophila*的完整布线图已揭示细胞类型、基序、枢纽与感觉运动通路。但这远不足以解释功能。无脊椎动物与视网膜研究显示，神经调质持续改变兴奋性与突触强度，使解剖连接组编码多条依赖上下文激活的潜在环路 [84, 89]。纳入预测神经递质身份的连接组约束*Drosophila*模型准确预测了进食、梳理与视觉运动反应 [85, 86]，表明结构在某些环路中强烈约束计算。不过，将这一能力扩展到灵活的状态依赖行为与哺乳动物大脑仍未解决。要厘清布线能在多大程度上决定功能，还需在同一环路中结合突触分辨率连接组、生理记录、神经调质图谱与扰动实验。

### 58.10.3 迁徙动物如何导航？

动物的长距离导航机制仍未解开。迁徙物种跨空间尺度整合多种感觉线索，初级感觉与神经机制目前仅被部分理解 [141]。在*Drosophila*中，椭球体指南针神经元的环状吸引子借助地标与自身运动追踪航向 [137, 147]，偏移神经元积分角速度 [142]，中央复合体环路执行矢量加法以计算世界中心行进方向 [50, 138]；在蜜蜂中，中央复合体模型将偏振光指南针与光流速度神经元相连以进行路径整合 [143]；啮齿类则使用内嗅网格细胞与海马位置细胞 [15, 77]。在迁徙物种中，欧亚苇莺在晴朗夜空下可利用磁偏角解决经度问题 [144]，夜间迁徙的澳大利亚博贡蛾在逾 1,000 km 旅程中结合地磁场与视觉地标 [140, 145]。欧亚知更鸟的视网膜隐花色素 4（CRY4）在体外通过黄素–色氨酸自由基对具有磁敏感性 [139, 146]，但这些信号如何在体内传至导航环路仍未知。目前尚缺将分子磁感受器与迁徙物种中枢导航环路直接相连的证据。

### 58.10.4 行为变异的遗传基础是什么？

自然遗传变异如何塑造行为，以及多少行为变异源于遗传，在野生动物群体与人类中均未解决 [148, 154, 159]。人类研究已给出大量定量估计。一项涵盖 14,558,903 对部分相关双生子、17,804 项人类性状的荟萃分析报告平均遗传度为 49% [154]；人类智力双生子遗传度从婴儿期约 20% 升至成年期约 80% [153]，一项 78,308 人的 GWAS 荟萃分析在 18 个位点识别出 336 个相关 SNP 并涉及脑表达基因 [151]（参见第 30 章缺失遗传度与第 31 章数量遗传学）。大型联盟也在绘制精神疾病图谱 [149, 152]。

非人动物的遗传架构形态各异。部分性状呈离散模块分布，例如*Peromyscus*小鼠隧道长度至少受 3 个区域影响而逃生隧道受 1 个位点影响 [156]，*Peromyscus*亲代抚育涉及 12 个区域及下丘脑加压素 [150]。此外还包括火蚁的非重组社会染色体 [157]、*Drosophila*攻击性的广泛上位性 [158]、催产素/加压素受体调控 [160] 和真社会性昆虫表观遗传学 [155]。将多基因变异与神经环路及基因–环境交互相连依然困难 [87, 148, 159]。要弄清遗传架构如何映射至神经计算，还需在野生与实验室群体中结合行为分解与环路级遗传扰动。

## 参考文献

[1] Scheffer LK, Xu CS, Januszewski M, et al. (2020) A connectome and analysis of the adult Drosophila central brain. *eLife* 9:e57443. https://doi.org/10.7554/elife.57443
[2] Josselyn SA, Tonegawa S (2020) Memory engrams: Recalling the past and imagining the future. *Science* 367:eaaw4325. https://doi.org/10.1126/science.aaw4325
[3] Tononi G, Boly M, Massimini M, et al. (2016) Integrated information theory: from consciousness to its physical substrate. *Nature Reviews Neuroscience* 17:450-461. https://doi.org/10.1038/nrn.2016.44
[4] Friston K (2010) The free-energy principle: a unified brain theory? *Nature Reviews Neuroscience* 11:127-138. https://doi.org/10.1038/nrn2787
[5] Clark A (2013) Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behavioral and Brain Sciences* 36:181-204. https://doi.org/10.1017/s0140525x12000477
[6] Friston K (2005) A theory of cortical responses. *Philosophical Transactions of the Royal Society B: Biological Sciences* 360:815-836. https://doi.org/10.1098/rstb.2005.1622
[7] Rao RPN, Ballard DH (1999) Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects. *Nature Neuroscience* 2:79-87. https://doi.org/10.1038/4580
[8] White JG, Southgate E, Thomson JN, et al. (1986) The structure of the nervous system of the nematode Caenorhabditis elegans. *Philosophical Transactions of the Royal Society of London. B, Biological Sciences* 314:1-340. https://doi.org/10.1098/rstb.1986.0056
[9] Kandel ER (2001) The Molecular Biology of Memory Storage: A Dialogue Between Genes and Synapses. *Science* 294:1030-1038. https://doi.org/10.1126/science.1067020
[10] Mumford D (1992) On the computational architecture of the neocortex. *Biological Cybernetics* 66:241-251. https://doi.org/10.1007/bf00198477
[11] Hopfield JJ (1982) Neural networks and physical systems with emergent collective computational abilities. *Proceedings of the National Academy of Sciences* 79:2554-2558. https://doi.org/10.1073/pnas.79.8.2554
[12] Hubel DH, Wiesel TN (1962) Receptive fields, binocular interaction and functional architecture in the cat’s visual cortex. *The Journal of Physiology* 160:106-154. https://doi.org/10.1113/jphysiol.1962.sp006837
[13] Sporns O, Tononi G, Kötter R (2005) The Human Connectome: A Structural Description of the Human Brain. *PLoS Computational Biology* 1:e42. https://doi.org/10.1371/journal.pcbi.0010042
[14] Josselyn SA, Köhler S, Frankland PW (2017) Heroes of the Engram. *The Journal of Neuroscience* 37:4647-4657. https://doi.org/10.1523/jneurosci.0056-17.2017
[15] Hafting T, Fyhn M, Molden S, et al. (2005) Microstructure of a spatial map in the entorhinal cortex. *Nature* 436:801-806. https://doi.org/10.1038/nature03721
[16] Bliss TVP, Lømo T (1973) Long‐lasting potentiation of synaptic transmission in the dentate area of the anaesthetized rabbit following stimulation of the perforant path. *The Journal of Physiology* 232:331-356. https://doi.org/10.1113/jphysiol.1973.sp010273
[17] Marr D (1971) Simple memory: a theory for archicortex. *Philosophical Transactions of the Royal Society of London. B, Biological Sciences* 262:23-81. https://doi.org/10.1098/rstb.1971.0078
[18] Keller GB, Mrsic-Flogel TD (2018) Predictive Processing: A Canonical Cortical Computation. *Neuron* 100:424-435. https://doi.org/10.1016/j.neuron.2018.10.003
[19] Parr T, Friston KJ (2019) Generalised free energy and active inference. *Biological Cybernetics* 113:495-513. https://doi.org/10.1007/s00422-019-00805-w
[20] Friston K, FitzGerald T, Rigoli F, et al. (2017) Active Inference: A Process Theory. *Neural Computation* 29:1-49. https://doi.org/10.1162/neco_a_00912
[21] Bogacz R (2017) A tutorial on the free-energy framework for modelling perception and learning. *Journal of Mathematical Psychology* 76:198-211. https://doi.org/10.1016/j.jmp.2015.11.003
[22] Barrett LF (2016) The theory of constructed emotion: an active inference account of interoception and categorization. *Social Cognitive and Affective Neuroscience* nsw154. https://doi.org/10.1093/scan/nsw154
[23] Marblestone AH, Wayne G, Kording KP (2016) Toward an Integration of Deep Learning and Neuroscience. *Frontiers in Computational Neuroscience* 10:94. https://doi.org/10.3389/fncom.2016.00094
[24] Kanai R, Komura Y, Shipp S, et al. (2015) Cerebral hierarchies: predictive processing, precision and the pulvinar. *Philosophical Transactions of the Royal Society B: Biological Sciences* 370:20140169. https://doi.org/10.1098/rstb.2014.0169
[25] Shipp S, Adams RA, Friston KJ (2013) Reflections on agranular architecture: predictive coding in the motor cortex. *Trends in Neurosciences* 36:706-716. https://doi.org/10.1016/j.tins.2013.09.004
[26] Seth AK (2013) Interoceptive inference, emotion, and the embodied self. *Trends in Cognitive Sciences* 17:565-573. https://doi.org/10.1016/j.tics.2013.09.007
[27] Tonegawa S, Liu X, Ramirez S, et al. (2015) Memory Engram Cells Have Come of Age. *Neuron* 87:918-931. https://doi.org/10.1016/j.neuron.2015.08.002
[28] Tonegawa S, Morrissey MD, Kitamura T (2018) The role of engram cells in the systems consolidation of memory. *Nature Reviews Neuroscience* 19:485-498. https://doi.org/10.1038/s41583-018-0031-2
[29] Josselyn SA, Köhler S, Frankland PW (2015) Finding the engram. *Nature Reviews Neuroscience* 16:521-534. https://doi.org/10.1038/nrn4000
[30] Nabavi S, Fox R, Proulx CD, et al. (2014) Engineering a memory with LTD and LTP. *Nature* 511:348-352. https://doi.org/10.1038/nature13294
[31] Dudai Y (2012) The Restless Engram: Consolidations Never End. *Annual Review of Neuroscience* 35:227-247. https://doi.org/10.1146/annurev-neuro-062111-150500
[32] Silva AJ, Zhou Y, Rogerson T, et al. (2009) Molecular and Cellular Approaches to Memory Allocation in Neural Circuits. *Science* 326:391-395. https://doi.org/10.1126/science.1174519
[33] Martin SJ, Grimwood PD, Morris RGM (2000) Synaptic Plasticity and Memory: An Evaluation of the Hypothesis. *Annual Review of Neuroscience* 23:649-711. https://doi.org/10.1146/annurev.neuro.23.1.649
[34] Nader K, Schafe GE, Le Doux JE (2000) Fear memories require protein synthesis in the amygdala for reconsolidation after retrieval. *Nature* 406:722-726. https://doi.org/10.1038/35021052
[35] Seth AK, Bayne T (2022) Theories of consciousness. *Nature Reviews Neuroscience* 23:439-452. https://doi.org/10.1038/s41583-022-00587-4
[36] Dehaene S, Charles L, King JR, et al. (2014) Toward a computational theory of conscious processing. *Current Opinion in Neurobiology* 25:76-84. https://doi.org/10.1016/j.conb.2013.12.005
[37] Albantakis L, Barbosa L, Findlay G, et al. (2023) Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms. *PLOS Computational Biology* 19:e1011465. https://doi.org/10.1371/journal.pcbi.1011465
[39] Mashour GA, Roelfsema P, Changeux JP, et al. (2020) Conscious Processing and the Global Neuronal Workspace Hypothesis. *Neuron* 105:776-798. https://doi.org/10.1016/j.neuron.2020.01.026
[40] Brown R, Lau H, LeDoux JE (2019) Understanding the Higher-Order Approach to Consciousness. *Trends in Cognitive Sciences* 23:754-768. https://doi.org/10.1016/j.tics.2019.06.009
[41] Koch C, Massimini M, Boly M, et al. (2016) Neural correlates of consciousness: progress and problems. *Nature Reviews Neuroscience* 17:307-321. https://doi.org/10.1038/nrn.2016.22
[42] Oizumi M, Albantakis L, Tononi G (2014) From the Phenomenology to the Mechanisms of Consciousness: Integrated Information Theory 3.0. *PLoS Computational Biology* 10:e1003588. https://doi.org/10.1371/journal.pcbi.1003588
[43] Casali AG, Gosseries O, Rosanova M, et al. (2013) A Theoretically Based Index of Consciousness Independent of Sensory Processing and Behavior. *Science Translational Medicine* 5:198ra105. https://doi.org/10.1126/scitranslmed.3006294
[44] Dehaene S, Changeux JP (2011) Experimental and Theoretical Approaches to Conscious Processing. *Neuron* 70:200-227. https://doi.org/10.1016/j.neuron.2011.03.018
[45] Lau H, Rosenthal D (2011) Empirical support for higher-order theories of conscious awareness. *Trends in Cognitive Sciences* 15:365-373. https://doi.org/10.1016/j.tics.2011.05.009
[46] Barrett AB, Seth AK (2011) Practical Measures of Integrated Information for Time-Series Data. *PLoS Computational Biology* 7:e1001052. https://doi.org/10.1371/journal.pcbi.1001052
[47] Tononi G (2008) Consciousness as Integrated Information: a Provisional Manifesto. *The Biological Bulletin* 215:216-242. https://doi.org/10.2307/25470707
[48] Lin A, Yang R, Dorkenwald S, et al. (2024) Network statistics of the whole-brain connectome of Drosophila. *Nature* 634:153-165. https://doi.org/10.1038/s41586-024-07968-y
[49] Winding M, Pedigo BD, Barnes CL, et al. (2023) The connectome of an insect brain. *Science* 379:eadd9330. https://doi.org/10.1126/science.add9330
[50] Hulse BK, Haberkern H, Franconville R, et al. (2021) A connectome of the Drosophila central complex reveals network motifs suitable for flexible navigation and context-dependent action selection. *eLife* 10:e66039. https://doi.org/10.7554/elife.66039
[51] Cook SJ, Jarrell TA, Brittin CA, et al. (2019) Whole-animal connectomes of both Caenorhabditis elegans sexes. *Nature* 571:63-71. https://doi.org/10.1038/s41586-019-1352-7
[52] The MICrONS Consortium, Bae JA, Baptiste M, et al. (2025) Functional connectomics spanning multiple areas of mouse visual cortex. *Nature* 640:435-447. https://doi.org/10.1038/s41586-025-08790-w
[53] Dorkenwald S, Matsliah A, Sterling AR, et al. (2024) Neuronal wiring diagram of an adult brain. *Nature* 634:124-138. https://doi.org/10.1038/s41586-024-07558-y
[54] Shapson-Coe A, Januszewski M, Berger DR, et al. (2024) A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution. *Science* 384:eadk4858. https://doi.org/10.1126/science.adk4858
[55] Witvliet D, Mulcahy B, Mitchell JK, et al. (2021) Connectomes across development reveal principles of brain maturation. *Nature* 596:257-261. https://doi.org/10.1038/s41586-021-03778-8
[56] Li F, Lindsey JW, Marin EC, et al. (2020) The connectome of the adult Drosophila mushroom body provides insights into function. *eLife* 9:e62576. https://doi.org/10.7554/elife.62576
[57] Zheng Z, Lauritzen JS, Perlman E, et al. (2018) A Complete Electron Microscopy Volume of the Brain of Adult Drosophila melanogaster. *Cell* 174:730-743.e22. https://doi.org/10.1016/j.cell.2018.06.019
[58] Eichler K, Li F, Litwin-Kumar A, et al. (2017) The complete connectome of a learning and memory centre in an insect brain. *Nature* 548:175-182. https://doi.org/10.1038/nature23455
[59] Kitamura T, Ogawa SK, Roy DS, et al. (2017) Engrams and circuits crucial for systems consolidation of a memory. *Science* 356:73-78. https://doi.org/10.1126/science.aam6808
[60] Ryan TJ, Roy DS, Pignatelli M, et al. (2015) Engram cells retain memory under retrograde amnesia. *Science* 348:1007-1013. https://doi.org/10.1126/science.aaa5542
[61] Redondo RL, Kim J, Arons AL, et al. (2014) Bidirectional switch of the valence associated with a hippocampal contextual memory engram. *Nature* 513:426-430. https://doi.org/10.1038/nature13725
[62] Ramirez S, Liu X, Lin PA, et al. (2013) Creating a False Memory in the Hippocampus. *Science* 341:387-391. https://doi.org/10.1126/science.1239073
[63] Liu X, Ramirez S, Pang PT, et al. (2012) Optogenetic stimulation of a hippocampal engram activates fear memory recall. *Nature* 484:381-385. https://doi.org/10.1038/nature11028
[64] Garner AR, Rowland DC, Hwang SY, et al. (2012) Generation of a Synthetic Memory Trace. *Science* 335:1513-1516. https://doi.org/10.1126/science.1214985
[65] Han JH, Kushner SA, Yiu AP, et al. (2009) Selective Erasure of a Fear Memory. *Science* 323:1492-1496. https://doi.org/10.1126/science.1164139
[66] Lacagnina AF, Brockway ET, Crovetti CR, et al. (2019) Distinct hippocampal engrams control extinction and relapse of fear memory. *Nature Neuroscience* 22:753-761. https://doi.org/10.1038/s41593-019-0361-z
[67] Choi JH, Sim SE, Kim JI, et al. (2018) Interregional synaptic maps among engram cells underlie memory formation. *Science* 360:430-435. https://doi.org/10.1126/science.aas9204
[68] Stringer C, Pachitariu M, Steinmetz N, et al. (2019) Spontaneous behaviors drive multidimensional, brainwide activity. *Science* 364:eaav7893. https://doi.org/10.1126/science.aav7893
[69] Walsh KS, McGovern DP, Clark A, et al. (2020) Evaluating the neurophysiological evidence for predictive processing as a model of perception. *Annals of the New York Academy of Sciences* 1464:242-268. https://doi.org/10.1111/nyas.14321
[70] Heilbron M, Chait M (2018) Great Expectations: Is there Evidence for Predictive Coding in Auditory Cortex? *Neuroscience* 389:54-73. https://doi.org/10.1016/j.neuroscience.2017.07.061
[71] Bastos AM, Usrey WM, Adams RA, et al. (2012) Canonical Microcircuits for Predictive Coding. *Neuron* 76:695-711. https://doi.org/10.1016/j.neuron.2012.10.038
[73] Schultz W, Dayan P, Montague PR (1997) A Neural Substrate of Prediction and Reward. *Science* 275:1593-1599. https://doi.org/10.1126/science.275.5306.1593
[74] Jordan R, Keller GB (2020) Opposing Influence of Top-down and Bottom-up Input on Excitatory Layer 2/3 Neurons in Mouse Primary Visual Cortex. *Neuron* 108:1194-1206.e5. https://doi.org/10.1016/j.neuron.2020.09.024
[75] Attinger A, Wang B, Keller GB (2017) Visuomotor Coupling Shapes the Functional Development of Mouse Visual Cortex. *Cell* 169:1291-1302.e14. https://doi.org/10.1016/j.cell.2017.05.023
[76] Aguilera M, Millidge B, Tschantz A, et al. (2022) How particular is the physics of the free energy principle? *Physics of Life Reviews* 40:24-50. https://doi.org/10.1016/j.plrev.2021.11.001
[77] Ziv Y, Burns LD, Cocker ED, et al. (2013) Long-term dynamics of CA1 hippocampal place codes. *Nature Neuroscience* 16:264-266. https://doi.org/10.1038/nn.3329
[78] Friston K (2009) The free-energy principle: a rough guide to the brain? *Trends in Cognitive Sciences* 13:293-301. https://doi.org/10.1016/j.tics.2009.04.005
[79] Bruineberg J, Dołęga K, Dewhurst J, et al. (2022) The Emperor’s New Markov Blankets. *Behavioral and Brain Sciences* 45:e183. https://doi.org/10.1017/s0140525x21002351
[80] Raja V, Valluri D, Baggs E, et al. (2021) The Markov blanket trick: On the scope of the free energy principle and active inference. *Physics of Life Reviews* 39:49-72. https://doi.org/10.1016/j.plrev.2021.09.001
[81] Melloni L, Mudrik L, Pitts M, et al. (2023) An adversarial collaboration protocol for testing contrasting predictions of global neuronal workspace and integrated information theory. *PLOS ONE* 18:e0268577. https://doi.org/10.1371/journal.pone.0268577
[82] Cogitate Consortium, Ferrante O, Gorska-Klimowska U, et al. (2025) Adversarial testing of global neuronal workspace and integrated information theories of consciousness. *Nature* 642:133-142. https://doi.org/10.1038/s41586-025-08888-1
[83] Taiz L, Alkon D, Draguhn A, et al. (2019) Plants Neither Possess nor Require Consciousness. *Trends in Plant Science* 24:677-687. https://doi.org/10.1016/j.tplants.2019.05.008
[84] Bargmann CI, Marder E (2013) From the connectome to brain function. *Nature Methods* 10:483-490. https://doi.org/10.1038/nmeth.2451
[85] Shiu PK, Sterne GR, Spiller N, et al. (2024) A Drosophila computational brain model reveals sensorimotor processing. *Nature* 634:210-219. https://doi.org/10.1038/s41586-024-07763-9
[86] Lappalainen JK, Tschopp FD, Prakhya S, et al. (2024) Connectome-constrained networks predict neural activity across the fly visual system. *Nature* 634:1132-1140. https://doi.org/10.1038/s41586-024-07939-3
[87] Krakauer JW, Ghazanfar AA, Gomez-Marin A, et al. (2017) Neuroscience Needs Behavior: Correcting a Reductionist Bias. *Neuron* 93:480-490. https://doi.org/10.1016/j.neuron.2016.12.041
[89] Bargmann CI (2012) Beyond the connectome: How neuromodulators shape neural circuits. *BioEssays* 34:458-465. https://doi.org/10.1002/bies.201100185
[91] Jonas E, Kording KP (2017) Could a Neuroscientist Understand a Microprocessor? *PLOS Computational Biology* 13:e1005268. https://doi.org/10.1371/journal.pcbi.1005268
[92] Marder E, O’Leary T, Shruti S (2014) Neuromodulation of Circuits with Variable Parameters: Single Neurons and Small Circuits Reveal Principles of State-Dependent and Robust Neuromodulation. *Annual Review of Neuroscience* 37:329-346. https://doi.org/10.1146/annurev-neuro-071013-013958
[93] Marder E (2012) Neuromodulation of Neuronal Circuits: Back to the Future. *Neuron* 76:1-11. https://doi.org/10.1016/j.neuron.2012.09.010
[94] Calvo P, Gagliano M, Souza GM, et al. (2020) Plants are intelligent, here’s how. *Annals of Botany* 125:11-28. https://doi.org/10.1093/aob/mcz155
[95] Markel K (2020) Lack of evidence for associative learning in pea plants. *eLife* 9:e57614. https://doi.org/10.7554/elife.57614
[96] Toyota M, Spencer D, Sawai-Toyota S, et al. (2018) Glutamate triggers long-distance, calcium-based plant defense signaling. *Science* 361:1112-1115. https://doi.org/10.1126/science.aat7744
[97] Hedrich R, Neher E (2018) Venus Flytrap: How an Excitable, Carnivorous Plant Works. *Trends in Plant Science* 23:220-234. https://doi.org/10.1016/j.tplants.2017.12.004
[98] Adamatzky A (2018) Towards fungal computer. *Interface Focus* 8:20180029. https://doi.org/10.1098/rsfs.2018.0029
[99] Trewavas A (2017) The foundations of plant intelligence. *Interface Focus* 7:20160098. https://doi.org/10.1098/rsfs.2016.0098
[100] Hedrich R, Salvador-Recatalà V, Dreyer I (2016) Electrical Wiring and Long-Distance Plant Communication. *Trends in Plant Science* 21:376-387. https://doi.org/10.1016/j.tplants.2016.01.016
[101] Gagliano M, Vyazovskiy VV, Borbély AA, et al. (2016) Learning by Association in Plants. *Scientific Reports* 6:38427. https://doi.org/10.1038/srep38427
[102] Choi WG, Toyota M, Kim SH, et al. (2014) Salt stress-induced Ca 2+ waves are associated with rapid, long-distance root-to-shoot signaling in plants. *Proceedings of the National Academy of Sciences* 111:6497-6502. https://doi.org/10.1073/pnas.1319955111
[103] Volkov AG, Reedus J, Mitchell CM, et al. (2014) Memristors in the electrical network of Aloe vera L. *Plant Signaling & Behavior* 9:e29056. https://doi.org/10.4161/psb.29056
[104] Gagliano M, Renton M, Depczynski M, et al. (2014) Experience teaches plants to learn faster and forget slower in environments where it matters. *Oecologia* 175:63-72. https://doi.org/10.1007/s00442-013-2873-7
[105] Mousavi SAR, Chauvin A, Pascaud F, et al. (2013) GLUTAMATE RECEPTOR-LIKE genes mediate leaf-to-leaf wound signalling. *Nature* 500:422-426. https://doi.org/10.1038/nature12478
[106] Brenner ED, Stahlberg R, Mancuso S, et al. (2006) Plant neurobiology: an integrated view of plant signaling. *Trends in Plant Science* 11:413-419. https://doi.org/10.1016/j.tplants.2006.06.009
[107] Dorkenwald S, McKellar CE, Macrina T, et al. (2022) FlyWire: online community for whole-brain connectomics. *Nature Methods* 19:119-128. https://doi.org/10.1038/s41592-021-01330-0
[108] Steinmetz NA, Zatka-Haas P, Carandini M, et al. (2019) Distributed coding of choice, action and engagement across the mouse brain. *Nature* 576:266-273. https://doi.org/10.1038/s41586-019-1787-x
[109] Siletti K, Hodge R, Mossi Albiach A, et al. (2023) Transcriptomic diversity of cell types across the adult human brain. *Science* 382:eadd7046. https://doi.org/10.1126/science.add7046
[110] Yao Z, van Velthoven CTJ, Nguyen TN, et al. (2021) A taxonomy of transcriptomic cell types across the isocortex and hippocampal formation. *Cell* 184:3222-3241.e26. https://doi.org/10.1016/j.cell.2021.04.021
[111] The International Brain Laboratory, Aguillon-Rodriguez V, Angelaki D, et al. (2021) Standardized and reproducible measurement of decision-making in mice. *eLife* 10:e63711. https://doi.org/10.7554/elife.63711
[112] Glasser MF, Coalson TS, Robinson EC, et al. (2016) A multi-modal parcellation of human cerebral cortex. *Nature* 536:171-178. https://doi.org/10.1038/nature18933
[113] Van Essen DC, Smith SM, Barch DM, et al. (2013) The WU-Minn Human Connectome Project: An overview. *NeuroImage* 80:62-79. https://doi.org/10.1016/j.neuroimage.2013.05.041
[114] Giovannucci A, Friedrich J, Gunn P, et al. (2019) CaImAn an open source tool for scalable calcium imaging data analysis. *eLife* 8:e38173. https://doi.org/10.7554/elife.38173
[115] Mathis A, Mamidanna P, Cury KM, et al. (2018) DeepLabCut: markerless pose estimation of user-defined body parts with deep learning. *Nature Neuroscience* 21:1281-1289. https://doi.org/10.1038/s41593-018-0209-y
[116] Jun JJ, Steinmetz NA, Siegle JH, et al. (2017) Fully integrated silicon probes for high-density recording of neural activity. *Nature* 551:232-236. https://doi.org/10.1038/nature24636
[117] Sheridan A, Nguyen TM, Deb D, et al. (2023) Local shape descriptors for neuron segmentation. *Nature Methods* 20:295-303. https://doi.org/10.1038/s41592-022-01711-z
[118] Pereira TD, Tabris N, Matsliah A, et al. (2022) SLEAP: A deep learning system for multi-animal pose tracking. *Nature Methods* 19:486-495. https://doi.org/10.1038/s41592-022-01426-1
[119] Steinmetz NA, Aydin C, Lebedeva A, et al. (2021) Neuropixels 2.0: A miniaturized high-density probe for stable, long-term brain recordings. *Science* 372:eabf4588. https://doi.org/10.1126/science.abf4588
[120] Bates AS, Manton JD, Jagannathan SR, et al. (2020) The natverse, a versatile toolbox for combining and analysing neuroanatomical data. *eLife* 9:e53350. https://doi.org/10.7554/elife.53350
[121] Mayner WGP, Marshall W, Albantakis L, et al. (2018) PyPhi: A toolbox for integrated information theory. *PLOS Computational Biology* 14:e1006343. https://doi.org/10.1371/journal.pcbi.1006343
[122] Januszewski M, Kornfeld J, Li PH, et al. (2018) High-precision automated reconstruction of neurons with flood-filling networks. *Nature Methods* 15:605-610. https://doi.org/10.1038/s41592-018-0049-4
[123] Schneider-Mizell CM, Gerhard S, Longair M, et al. (2016) Quantitative neuroanatomy for connectomics in Drosophila. *eLife* 5:e12059. https://doi.org/10.7554/elife.12059
[124] Pnevmatikakis EA, Soudry D, Gao Y, et al. (2016) Simultaneous Denoising, Deconvolution, and Demixing of Calcium Imaging Data. *Neuron* 89:285-299. https://doi.org/10.1016/j.neuron.2015.11.037
[125] Chen TW, Wardill TJ, Sun Y, et al. (2013) Ultrasensitive fluorescent proteins for imaging neuronal activity. *Nature* 499:295-300. https://doi.org/10.1038/nature12354
[126] Gramfort A (2013) MEG and EEG data analysis with MNE-Python. *Frontiers in Neuroscience* 7:267. https://doi.org/10.3389/fnins.2013.00267
[127] Kriegeskorte N, Douglas PK (2018) Cognitive computational neuroscience. *Nature Neuroscience* 21:1148-1160. https://doi.org/10.1038/s41593-018-0210-5
[128] Yamins DLK, DiCarlo JJ (2016) Using goal-driven deep learning models to understand sensory cortex. *Nature Neuroscience* 19:356-365. https://doi.org/10.1038/nn.4244
[129] Yamins DLK, Hong H, Cadieu CF, et al. (2014) Performance-optimized hierarchical models predict neural responses in higher visual cortex. *Proceedings of the National Academy of Sciences* 111:8619-8624. https://doi.org/10.1073/pnas.1403112111
[130] Rajalingham R, Issa EB, Bashivan P, et al. (2018) Large-Scale, High-Resolution Comparison of the Core Visual Object Recognition Behavior of Humans, Monkeys, and State-of-the-Art Deep Artificial Neural Networks. *The Journal of Neuroscience* 38:7255-7269. https://doi.org/10.1523/jneurosci.0388-18.2018
[131] Pandarinath C, O’Shea DJ, Collins J, et al. (2018) Inferring single-trial neural population dynamics using sequential auto-encoders. *Nature Methods* 15:805-815. https://doi.org/10.1038/s41592-018-0109-9
[132] Gallego JA, Perich MG, Miller LE, et al. (2017) Neural Manifolds for the Control of Movement. *Neuron* 94:978-984. https://doi.org/10.1016/j.neuron.2017.05.025
[133] Cunningham JP, Yu BM (2014) Dimensionality reduction for large-scale neural recordings. *Nature Neuroscience* 17:1500-1509. https://doi.org/10.1038/nn.3776
[134] Churchland MM, Cunningham JP, Kaufman MT, et al. (2012) Neural population dynamics during reaching. *Nature* 487:51-56. https://doi.org/10.1038/nature11129
[135] Yu BM, Cunningham JP, Santhanam G, et al. (2009) Gaussian-Process Factor Analysis for Low-Dimensional Single-Trial Analysis of Neural Population Activity. *Journal of Neurophysiology* 102:614-635. https://doi.org/10.1152/jn.90941.2008
[136] Takemura SY, Aso Y, Hige T, et al. (2017) A connectome of a learning and memory center in the adult Drosophila brain. *eLife* 6:e26975. https://doi.org/10.7554/elife.26975
[137] Kim SS, Rouault H, Druckmann S, et al. (2017) Ring attractor dynamics in the Drosophila central brain. *Science* 356:849-853. https://doi.org/10.1126/science.aal4835
[138] Lyu C, Abbott LF, Maimon G (2022) Building an allocentric travelling direction signal via vector computation. *Nature* 601:92-97. https://doi.org/10.1038/s41586-021-04067-0
[139] Xu J, Jarocha LE, Zollitsch T, et al. (2021) Magnetic sensitivity of cryptochrome 4 from a migratory songbird. *Nature* 594:535-540. https://doi.org/10.1038/s41586-021-03618-9
[140] Dreyer D, Frost B, Mouritsen H, et al. (2018) The Earth’s Magnetic Field and Visual Landmarks Steer Migratory Flight Behavior in the Nocturnal Australian Bogong Moth. *Current Biology* 28:2160-2166.e5. https://doi.org/10.1016/j.cub.2018.05.030
[141] Mouritsen H (2018) Long-distance navigation and magnetoreception in migratory animals. *Nature* 558:50-59. https://doi.org/10.1038/s41586-018-0176-1
[142] Green J, Adachi A, Shah KK, et al. (2017) A neural circuit architecture for angular integration in Drosophila. *Nature* 546:101-106. https://doi.org/10.1038/nature22343
[143] Stone T, Webb B, Adden A, et al. (2017) An Anatomically Constrained Model for Path Integration in the Bee Brain. *Current Biology* 27:3069-3085.e11. https://doi.org/10.1016/j.cub.2017.08.052
[144] Chernetsov N, Pakhomov A, Kobylkov D, et al. (2017) Migratory Eurasian Reed Warblers Can Use Magnetic Declination to Solve the Longitude Problem. *Current Biology* 27:2647-2651.e2. https://doi.org/10.1016/j.cub.2017.07.024
[145] Warrant E, Frost B, Green K, et al. (2016) The Australian Bogong Moth Agrotis infusa: A Long-Distance Nocturnal Navigator. *Frontiers in Behavioral Neuroscience* 10:77. https://doi.org/10.3389/fnbeh.2016.00077
[146] Hore PJ, Mouritsen H (2016) The Radical-Pair Mechanism of Magnetoreception. *Annual Review of Biophysics* 45:299-344. https://doi.org/10.1146/annurev-biophys-032116-094545
[147] Seelig JD, Jayaraman V (2015) Neural dynamics for landmark orientation and angular path integration. *Nature* 521:186-191. https://doi.org/10.1038/nature14446
[148] Niepoth N, Bendesky A (2020) How Natural Genetic Variation Shapes Behavior. *Annual Review of Genomics and Human Genetics* 21:437-463. https://doi.org/10.1146/annurev-genom-111219-080427
[149] Sullivan PF, Agrawal A, Bulik CM, et al. (2018) Psychiatric Genomics: An Update and an Agenda. *American Journal of Psychiatry* 175:15-27. https://doi.org/10.1176/appi.ajp.2017.17030283
[150] Bendesky A, Kwon YM, Lassance JM, et al. (2017) The genetic basis of parental care evolution in monogamous mice. *Nature* 544:434-439. https://doi.org/10.1038/nature22074
[151] Sniekers S, Stringer S, Watanabe K, et al. (2017) Genome-wide association meta-analysis of 78,308 individuals identifies new loci and genes influencing human intelligence. *Nature Genetics* 49:1107-1112. https://doi.org/10.1038/ng.3869
[152] Visscher PM, Wray NR, Zhang Q, et al. (2017) 10 Years of GWAS Discovery: Biology, Function, and Translation. *The American Journal of Human Genetics* 101:5-22. https://doi.org/10.1016/j.ajhg.2017.06.005
[153] Plomin R, Deary IJ (2015) Genetics and intelligence differences: five special findings. *Molecular Psychiatry* 20:98-108. https://doi.org/10.1038/mp.2014.105
[154] Polderman TJC, Benyamin B, de Leeuw CA, et al. (2015) Meta-analysis of the heritability of human traits based on fifty years of twin studies. *Nature Genetics* 47:702-709. https://doi.org/10.1038/ng.3285
[155] Yan H, Simola DF, Bonasio R, et al. (2014) Eusocial insects as emerging models for behavioural epigenetics. *Nature Reviews Genetics* 15:677-688. https://doi.org/10.1038/nrg3787
[156] Weber JN, Peterson BK, Hoekstra HE (2013) Discrete genetic modules are responsible for complex burrow evolution in Peromyscus mice. *Nature* 493:402-405. https://doi.org/10.1038/nature11816
[157] Wang J, Wurm Y, Nipitwattanaphon M, et al. (2013) A Y-like social chromosome causes alternative colony organization in fire ants. *Nature* 493:664-668. https://doi.org/10.1038/nature11832
[158] Anholt RRH, Mackay TFC (2012) Genetics of Aggression. *Annual Review of Genetics* 46:145-164. https://doi.org/10.1146/annurev-genet-110711-155514
[159] Bendesky A, Bargmann CI (2011) Genetic contributions to behavioural diversity at the gene–environment interface. *Nature Reviews Genetics* 12:809-820. https://doi.org/10.1038/nrg3065
[160] Donaldson ZR, Young LJ (2008) Oxytocin, Vasopressin, and the Neurogenetics of Sociality. *Science* 322:900-904. https://doi.org/10.1126/science.1158668
