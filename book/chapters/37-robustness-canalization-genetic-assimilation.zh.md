# 第 37 章 稳健性、渠限化与遗传同化

**地位：A 已验证（*Drosophila melanogaster*、拟南芥、*Saccharomyces cerevisiae*、*Caenorhabditis elegans*、*Astyanax mexicanus* 及人类致病突变体实验均报道了发育缓冲与 Hsp90 对现存变异的缓冲，不过 Hsp90 也促发变异并增强自发突变；现代证据 [3, 13, 26, 59, 60, 66, 67, 68]）；B 已验证（*D. melanogaster* 选择实验已给出直接证据，岛屿虎蛇与锄足蟾研究也提供了支持，但自然界中的发生频率仍有争议；现代证据 [2, 3, 33, 39]）；C 部分验证（模型、小鼠与酵母转录因子结合位点及实验室大分子进化均支持这一观点，但结论取决于层次与参数；现代证据 [5, 51, 52, 57, 69]）。**

## 37.1 内容与历史

### 37.1.1 理论的陈述

稳健性指表型在遗传或环境扰动下保持不变 [6]。渠限化则指同一基因型在不同环境（环境渠限化）或遗传背景（遗传渠限化）中维持相对稳定的表型；表型上隐蔽的遗传变异得以借此不断积累，直至去渠限化扰动将其暴露于选择之下 [4]。与之相对，表型可塑性刻画生物体随环境变化产生不同表型的能力 [46]。当选择打破环境敏感性，使原先依赖环境诱导的性状转为稳定表达时，遗传同化便发生了 [31]。进化能力衡量系统产生可遗传变异 [5] 或可遗传适应性表型变异 [53] 的潜力，它与突变稳健性之间存在张力 [5]。

### 37.1.2 历史与关键论文

1942 年，Waddington 探讨发育渠限化与获得性状遗传 [1]，正式提出渠限化概念；Schmalhausen 同期也提出了相近观点 [4]。1953 年，将 *Drosophila melanogaster* 蛹在 40 °C 下热休克 4 小时可诱导后横脉断裂，经约 14 代选择后，该性状借多基因遗传同化在 25 °C 下稳定出现 [2]。1956 年，Waddington 报道双胸表型的遗传同化 [11]，并在 1959 年重申发育渠限化与获得性状遗传同化的关系 [10]。同年，针对 *D. melanogaster* *scute* 小盾片刚毛的选择实验提示，将刚毛数从 3 根增至 5 根所需的遗传变化，是从 1 根增至 3 根所需的 8 倍 [17]。1996 年，研究将 *Ultrabithorax* 多态性与 *D. melanogaster* 乙醚诱导双胸表型模拟的转录稳定性关联起来 [12]，另一项工作则把进化能力与基因型–表型映射的模块化联系到一起 [19]。1998 年，在 *D. melanogaster* 中削弱 Hsp90 释放了可供选择的隐蔽变异 [3]。这一现象于 2002 年在拟南芥中得到报道 [13]，并于 2003 年推广至基因网络 [14]。2008 年，RNA 结构建模将基因型稳健性与表型稳健性明确区分开来 [5]。

## 37.2 预测

### 37.2.1 渠限化缓冲发育变异

渠限化预测表型在遗传背景变动或环境波动下仍保持相对恒定。其中遗传渠限化可视为上位性，环境渠限化则与表型可塑性相连 [4]。学界提出的解释分属两类：一类是演化而来的特定分子机制，另一类是发育系统的涌现特征 [7]。在系统生物学框架下，稳健性源于非线性的上游–下游关系 [6]。*Caenorhabditis elegans* 阴门信号网络的剂量调控实验表明，细胞命运模式形成能耐受上游 LIN-3/表皮生长因子遗传剂量 4 倍的变化，表型不发生改变 [26]。相互作用转录调控因子模型显示，即便缺乏朝向最适值的选择，网络复杂性本身也能催生突变渠限化，且连接越紧密的网络渠限化程度越高 [9]。酵母非必需基因缺失数据表明，缓冲环境或随机扰动的基因同样赋予遗传稳健性 [21]。在 *C. elegans* 中，祖先重复基因与 Hsp90（*DAF-21*）诱导过程中的随机变异共同决定突变结果 [27]。此外，渠限化也是缺失遗传力的潜在成因之一（第 30 章） [7]。

![图 37.1](../figures/ch37/fig37_1_canalisation_loss_of_buffering.png)

**图 37.1. 发育渠限化与缓冲丧失。** 子图（a）展示了一条被渠限化的发育轨迹，其中遗传和环境扰动得到缓冲以产生不变的表型，如数量遗传学和系统生物学综合研究所描述 [4, 6]。子图（b）展示了分子伴侣受损或受到胁迫后缓冲作用的减弱，从而将隐蔽遗传变异释放为多样化的成体表型，如 *Drosophila melanogaster* 和拟南芥中破坏 Hsp90 所报道的那样 [3, 13]。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch37_robustness_figures.py`](../scripts/ch37_robustness_figures.py) 生成。
数据来源： [3, 4, 6, 13]；[需补引: 本子图的公开数据集]。

### 37.2.2 环境诱导性状的遗传同化

环境诱导的性状一旦摆脱原始诱因并转为可遗传，便构成遗传同化 [50]。这意味着原本敏感的性状演化出了环境稳健性 [31]。按阈值模型，多个位点共同控制该性状，环境诱因压低了表达阈值，选择则不断富集贡献等位基因，直至它们在无诱因条件下也能跨过更高的阈值 [50]。在发育与选择之间存在时间滞后 τ 的线性反应规范模型中，突发极端环境首先驱动可塑性增强的快速进化，随后出现缓慢的遗传同化，反应规范高度的演化在此过程中补偿了可塑性的下降（第 31 章） [30]。遗传同化属于遗传顺应（新诱导之后发生的可遗传变化）的一种形式，与鲍德温效应有别 [29]。按柔性主干模型，具可塑性的祖先迁入新栖息地后，可分化出特化的姊妹谱系 [40]。不过基因网络模拟提示，即便没有针对同化性状的直接选择，遗传同化仍可能发生 [50]。

![图 37.2](../figures/ch37/fig37_2_genetic_assimilation_stages.png)

**图 37.2. 遗传同化的阶段。** 子图（a）展示了一个祖先群体，其中环境刺激诱导了表型模拟，正如 21–23 小时的 *Drosophila melanogaster* 蛹在 40 °C 下暴露 4 小时产生后横脉断裂一样 [2]。子图（b）展示了跨代对现存多基因变异的选择 [2]。子图（c）展示了在没有原始环境诱因的情况下，被同化表型的持续组成型表达，正如在 *D. melanogaster* 约 14 代之后以及 *Notechis scutatus* 较古老的岛屿群体中所观察到的那样 [2, 39]。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch37_robustness_figures.py`](../scripts/ch37_robustness_figures.py) 生成。
数据来源： [2, 39]；[需补引: 本子图的公开数据集]。

### 37.2.3 稳健性与进化能力

突变稳健性降低了即时的表型变异性，乍看之下似乎会阻碍适应。理论研究借基因型网络化解了这一矛盾：基因型网络即共享同一表型的大型连通基因型集合 [54]。RNA 二级结构模型表明，基因型稳健性与进化能力彼此拮抗，表型稳健性却促进结构进化能力，使沿中性网络扩散的有限群体能够触及大量表型变异 [5]。通用群体遗传学模型进一步指出，突变稳健性究竟阻碍还是促进适应，取决于群体大小、突变率与适合度景观结构；当单个个体可触及的表型少于景观总表型数时，它会加速适应 [51]。基因型–表型映射的模块化也能借限制多效性干扰来提升进化能力 [19]，数量遗传学则直接将进化能力定义为群体响应定向选择的能力（第 31 章） [58]。

## 37.3 支持证据

### 37.3.1 Hsp90 对隐蔽变异的缓冲

在 *Drosophila melanogaster* 的实验室品系与野生群体中，以突变或药物削弱 Hsp90 会诱发依赖遗传背景的表型变异，几乎波及所有成虫结构；这些变异经选择富集后，很快便不再依赖 Hsp90 突变 [3]。在拟南芥种质与重组自交系中，降低 Hsp90 同样暴露了依赖遗传变异的形态表型，改变了形态发生对环境信号的响应，并削弱了对随机事件的缓冲 [13]。对组成型降低 HSP90 的拟南芥品系开展数量定位发现，HSP90 依赖性多态性频率颇高；在两个野生品系的后代中，几乎每个数量生活史性状都预期至少受其中一项多态性影响 [59]。洞穴鱼 *Astyanax mexicanus* 的证据表明，HSP90 掩盖了祖先河鱼眼大小的隐蔽变异，当鱼群在洞穴环境饲养并受选择时，这类变异随之显现 [66]。人类数据指向同一方向。在 >1500 个人类致病突变体中，较轻的病情与 HSP90 占主导的结合（HSP90 ≥ HSP70）相关，而抑制剂或发热温度会破坏范可尼贫血中受 HSP90 缓冲的 FANCA 突变体稳定性 [67]。此外，植物客户蛋白 BES1 相比其非客户旁系同源蛋白 BZR1 承受更松弛的选择，酵母 HSP90 客户蛋白的进化速率也快于非客户旁系同源蛋白 [62]。

![图 37.5](../figures/ch37/fig37_5_hsp90_buffering_cryptic_variation.png)

**图 37.5. Hsp90 对隐蔽遗传变异的缓冲与遗传同化。** 正常条件下（1），分子伴侣 Hsp90 缓冲个体间现存的隐蔽遗传变异，使发育途径保持渠限化并产生一致的野生型表型。当热胁迫、药物抑制（如格尔德霉素）或 *Hsp90* 突变削弱缓冲能力时（2），原本潜伏的现存变异被释放为多样的表型异常，包括翅脉变异、翅缺刻或畸形以及眼部缺陷，正如 Rutherford 与 Lindquist 在果蝇中的实验 [3] 以及拟南芥研究 [13] 所示。若连续多代选择其中一种有利的显露性状，其背后的贡献等位基因会在群体中富集；当正常 Hsp90 功能与非胁迫环境恢复后（3），该性状无需原始诱因即可稳定表达，体现了作用于现存遗传变异的 Waddington 遗传同化过程 [1, 2, 16]。本图为使用 Gemini Nano Banana 为本书生成的概念示意图（图中文字为英文）。
数据来源：[1, 2, 3, 13, 16]。

### 37.3.2 果蝇中的实验同化

爱丁堡野生 *Drosophila melanogaster* 品系在 25 °C 下本不出现后横脉断裂，将其 21–23 小时蛹置于 40 °C 加热 4 小时后，表型模拟随之出现。向上选择推进迅速，约 14 代后，选择品系无需热休克即在 25 °C 下持续产生高比例无横脉果蝇（18 °C 下比例更高），其遗传基础为多基因控制 [2]。针对乙醚蒸气诱导双胸表型模拟的 *D. melanogaster* 选择实验显示，敏感性升高伴随第三胸节成虫盘 UBX 表达丧失，且 *Ultrabithorax* 多态性解释了转录稳定性变异的显著比例 [12]。对 *scute* 品系的小盾片刚毛开展选择，使 *scute* 果蝇刚毛数增至 4 根，极端野生型同胞增至 6 根 [17]；Hsp90 释放的变异也在选择下迅速摆脱对 Hsp90 突变的依赖 [3]。其他动物类群也有类似报道：*Manduca sexta* 经遗传顺应形成热诱导幼虫体色多表型现象 [34]，岛屿虎蛇（*Notechis scutatus*）的头部大小由可塑转向渠限化 [39]，锄足蟾蝌蚪则演化出不依赖诱因的肉食型性状 [33]。

### 37.3.3 模拟调控网络中的稳健性

计算机模拟提示，*Drosophila* 体节极性基因构成自主发育模块，对动力学常数变动具抗性 [22]。相互作用转录调控因子模型进一步表明，即使缺乏朝向最适值的选择，连接更紧密的网络仍会演化出更高的平衡表达状态突变不敏感性 [9]。对数以 100 万计的转录调控网络拓扑结构的遍历发现，突变稳健性与噪声稳健性呈正相关，分布高度偏态，极少数网络稳健性远超其余网络，且这些网络构成一个可经逐步单一相互作用改动遍历的连通图 [55]。数值基因网络模拟与酵母单基因缺失表达数据共同说明，大多数乃至所有基因在受损时都会显露表型变异，功能丧失突变无需环境诱因即可加速向新最适值的适应 [14]。对近 1700 万个三基因回路的穷举建模则揭示，单一结构可产生 12 种至近 3 万种表达模式，多数模式可由多种结构实现，多功能性反过来约束网络形式 [70]。

## 37.4 反面证据与难点

### 37.4.1 Hsp90 效应的大小有争议

对来自不同生态位的 96 个 *Saccharomyces cerevisiae* 菌株的筛选显示，Hsp90 决定了约 20% 遗传变异的适应价值，它缓冲了一半受影响性状，却促发了另一半 [60]。出芽酵母单细胞形态数据提供了更尖锐的反例：Hsp90 倾向于缓冲现存自然变异，但对自发突变和重组却放大其表型效应。这提示自然选择优先保留了受缓冲的等位基因，从而制造出 Hsp90 赋予更高稳健性的假象 [68]。在 *Drosophila* 中，Hsp90 带电连接区的一个自然变异会随培养温度释放渠限化刚毛性状的隐蔽变异，对非渠限化的翅或刚毛性状却无此效应 [63]。基因网络模拟与酵母缺失数据也指出，大多数甚至所有基因受损时都会暴露表型变异 [14]。高阶上位性同样主导遗传背景效应。在 10 种环境下分析 1411 个酵母杂交后代发现，分离位点与 7 个基因敲除之间的 1086 个相互作用（每个敲除 73 至 543 个）有 89% 涉及高阶上位性，且大多牵涉环境因素 [74]；对 *D. melanogaster* 翅中 *scallopedE3* 的基因组分析也将多数已报道修饰基因归因于高阶上位性 [73]。

### 37.4.2 同化作用于现存变异，而非获得性遗传

在标准数量遗传学模型中，遗传同化依靠选择抬高现有性状决定等位基因的频率 [50]，*Drosophila melanogaster* 被同化的无横脉表型即由多基因控制 [2]。多表型与单表型 *Manduca sexta* 品系的杂交实验表明，经遗传顺应演化出的幼虫体色多表型现象由一个性连锁主效基因与众多微效修饰基因共同调控，与当代适应性进化理论完全一致 [35]。围绕可塑性与遗传同化的许多争论，部分源于对表型可塑性及自然选择作用的误读 [16]。经验层面，可塑性优先假说仍存争议，症结在于缺乏全面的自然群体检验 [32]。就具有离散替代表型的物种而言，现有证据提示进化起点为遗传多态性与为多表型现象的可能性相当 [49]。特立尼达孔雀鱼（*Poecilia reticulata*）移植实验给出另一个警示：移入无丽鱼溪流 3 至 4 代后，135 个平行进化的脑转录本中有 89% 呈现与进化方向相反的非适应性可塑性，适应性可塑转录本的分化程度反而较低 [42]。

### 37.4.3 稳健性的度量含混

要无歧义地证成渠限化及其适应价值，至今困难重重 [4]。许多进化研究忽视理论前提、滥用数据转换，且对单位、效应量或估计误差交代不足，违背了测量理论基本原则 [75]。突变稳健性的起源本身就存在多种可能：它既可以是直接适应，也可以是环境稳健性的一致性副产物，或是因主要功能受选择的系统固有属性 [20]，其演化机制仍无定论 [8]。部分文献还将突变稳健性与突变间的非加性相互作用（上位性）混为一谈 [8]。识别赋予稳健性的基因必须在生物学非线性背景下审慎评估 [6]，而遗传学与发育生物学视角的分歧，更让区分特定分子机制与系统涌现特征变得棘手 [7]。*Saccharomyces cerevisiae* 的 *TDH3* 启动子研究说明了这种复杂性：比较 85 个菌株与 236 个点突变提示，由于突变效应分布不同，选择对表达噪声的作用强于对平均表达量的作用 [24]；但改变 *TDH3* 噪声究竟有害还是有益，取决于平均表达量相对于适合度最适值的位置 [25]。

## 37.5 地位与理由

### 37.5.1 地位标签及其理由

陈述 A 评定为**已验证**。多项实验报道了发育缓冲及 Hsp90 对现存隐蔽变异的缓冲：削弱 Hsp90 暴露了 *D. melanogaster* 中依赖背景的形态变异 [3] 与拟南芥的形态 [13] 及生活史 [59] 变异，HSP90 掩盖了河栖 *Astyanax mexicanus* 的眼大小变异 [66]，*C. elegans* 阴门模式形成耐受 4 倍 LIN-3/EGF 剂量波动 [26]，HSP90 占主导的结合也与 >1500 个人类突变体较轻的病情相关 [67]。不过，Hsp90 在 96 个酵母菌株中促发了一半受影响性状 [60]，在酵母中放大了自发突变 [68]，渠限化的具体机制也仍知之甚少 [7]。陈述 B 评定为**已验证**，依据来自 *D. melanogaster* 选择固定无横脉表型 [2] 与 Hsp90 释放变异 [3] 的实验，以及岛屿虎蛇 [39] 和锄足蟾 [33] 的野外证据，尽管可塑性优先进化尚存争议 [32]。陈述 C 评定为**部分验证**。RNA 结构 [5] 与群体遗传学 [51] 模型、小鼠和酵母结合位点 [52]，以及 RNA 酶 [69] 和细菌蛋白质 [57] 进化实验均支持稳健性与进化能力兼容，但该关系在基因型层次反转 [5, 52]，依赖具体参数 [51]，进化能力是否经适应性进化而来也悬而未决 [53]。

### 37.5.2 什么结果会改变判断

出芽酵母中 Hsp90 在缓冲现存变异的同时增强自发突变 [68]，渠限化机制也仍不明朗 [7]。若跨类群实验普遍复现这一自发突变放大效应，陈述 A 可能转向有争议。离散表型起源于遗传多态性与多表型现象的概率似乎相当 [49]，且自然群体的可塑性优先全面检验依然匮乏 [32]。若野外检验表明从可塑到固定的转变极为罕见，陈述 B 的适用范围便会收窄。隐蔽变异在实验室加速了 RNA 酶 [69] 与细菌蛋白质 [57] 的进化，但自然界中的实际贡献仍不清楚 [79]；在自然多细胞群体中检验适应加速效应，有望推动陈述 C 转向已验证。方法层面已有可用抓手：*Drosophila* 自交系 [77] 与 UK Biobank [78] 可用于定位表型变异性，联合基因组回归可模拟野外可塑性 [81]，局部方差组分扫描可在拟南芥中检出 G × E [82]。整合这些工具，有助于厘清野外缓冲作用的真实图景。

## 37.6 植物、作物与葡萄

### 37.6.1 作物中被渠限化的开花时间

*Zea mays* 自交系间的开花时间差异，源于大量微效加性数量性状位点的累积 [83]。在中美环境中评估超过 8000 个玉米品系，共检出 90 个开花时间区域（其中三分之一与环境敏感性相关）及近 1000 个关联 SNPs [93]。温带玉米演化出较低的光周期敏感性，*ZmCCT* 是其中最关键的光周期响应基因 [84]；该基因启动子区插入一个 CACTA-like 转座子后，其表达受抑，长日照敏感性随之减弱 [85]。在 22 种环境下考察 4471 份玉米地方品种发现，61.4% 的海拔相关 SNPs 同时关联开花时间 [86]。其他谷类作物呈现相似格局。水稻 *Ghd7* 的功能减弱自然突变体使其得以向温带和较冷地区扩展 [87]，小麦 *VRN2* 功能丧失则造就了无需春化的春性品系 [90]。在玉米 US-NAM 群体中，控制表型均值与可塑性的候选基因分属不同类群 [91]，现代温带玉米育种中推测受选择的基因组区域，对产量 G × E 变异性的解释度低于未受选择区域 [92]。在 10 °C 与 16 °C 下测定 173 个瑞典拟南芥自交系，开花时间的 G × E 则高度集中于基因组的 0.5% [82]。

### 37.6.2 葡萄物候的可塑性

葡萄（*Vitis vinifera* L.）的葡萄酒品质与产量，受温度、水分可获得性、植物材料及栽培技术交互制约 [95]。基于温度的物候模型已对 95 个品种的开花期与 104 个品种的转色期作出分类 [94]。在法国阿尔萨斯，针对 Riesling 与 Gewurztraminer 的积温模拟预测，相较 1976–2008 年，21 世纪末转色期将提前多达 23 d，转色期后 35 d 内的平均温度将升高逾 7°C [96]。放眼欧洲，RCP4.5 与 8.5 情景下（2041–2070 年对比 1980–2005 年）的 STICS 模拟显示，适宜产区可北移至 55°N，萌芽期与采收期提前 >1 个月，伊比利亚南部与意大利则面临严重水分胁迫 [97]。连续 4 年追踪 120 株 Riesling × Gewurztraminer 后代，共检出 6 个独立的热时间 QTLs，分别位于第 4 和第 19 号染色体（萌芽期）、第 7 和第 14 号染色体（*VvFT* 与一个类 *CONSTANS* 基因，对应开花期）及第 16 和第 18 号染色体（转色期），且存在位点间与等位基因间互作 [98]。气候变化下的品种调整潜力可观。将法国 11 个品种的记录外推至全球表明，更换品种可在升温 2 °C 时使预测的酿酒葡萄产区面积损失减半以上（从 56% 降至 24%），在升温 4 °C 时减少三分之一（从 85% 降至 58%） [104]，而非生物因子也会同步调控浆果的初级与次级代谢物 [105]。

## 37.7 用公开数据检验

### 37.7.1 数据

*Drosophila melanogaster* 遗传参考面板（DGRP）收录了源自北卡罗来纳州罗利野生群体的 205 个全测序自交系 [107]，适用于定位数量性状 [76] 与微环境可塑性 [111]。植物方面，拟南芥 1135 基因组资源绘制了欧亚大陆、北非与北美自然自交系的多态性图谱 [106]。人类队列中，UK Biobank 支持大规模变异性扫描，例如针对 13 个数量性状在 348,501 名无亲缘关系欧洲血统个体中筛查约 560 万个变异 [78]。分子层面也有现成数据库。MaveDB 分发变异效应多重测定（MAVEs）数据，涵盖深度突变扫描与大规模平行报告基因测定 [110]；酵母泛素在 5 种小分子扰动下的深度突变扫描，则直接检验了化学胁迫如何削弱缓冲作用 [109]。

### 37.7.2 工具

在实验杂交群体中，采用品系来源概率的双广义线性模型可检出控制表型方差的主效方差数量性状位点（vQTLs），且对控制均值的 QTLs 保持稳健 [113]。远交队列则常用 Levene 检验分析双等位 SNP 基因型间的方差异质性，无需实测互作协变量即可初筛互作位点 [115]。模拟表明该检验维持了名义上的 I 型错误率，而 Bartlett 检验则严格依赖正态性假设 [114]。针对多变量性状，由 Lande 方程推导出的进化能力与条件进化能力，量化了加性遗传方差矩阵如何放行或约束进化（第 31 章） [116]。在分子水平，大规模平行测定依托定量的序列–功能建模 [118]，MaveVis 则负责检索与可视化 MaveDB 图谱 [110]。

### 37.7.3 分析

变异性分析须超越均值，直接检视同基因个体间的表型分布 [23]。在 DGRP 中，共同宏观环境下的品系内方差揭示 3 个性状的微环境可塑性蕴含大量遗传变异，其广义遗传力持平乃至超过性状均值，惊吓反应的候选基因更包含 *Drosophila* Hsp90 [111]。UK Biobank 的 vQTL 定位在 9 个性状中检出 75 个显著 vQTLs，这些位点在 5 项环境因素上富集直接的 G × E [78]。Women’s Genome Health Study 按基因型开展方差筛选，检出 *LEPR* rs12753193 与体质指数等互作 [115]，该结果在 Rotterdam Study（*n* = 5959）中获复现，但缺乏方差异质性并不能排除互作 [114]。宏观层面，比较分析则把加性遗传方差 [120] 与突变变异 [119] 直接映射到宏观进化分化上。

### 37.7.4 什么结果会推翻这一框架

这一框架面临四项直接检验。若校正测量尺度误差 [75] 与生物学非线性 [6] 后变异性信号消失，专门的缓冲机制便难以为继。若自然存在的 Hsp90 变异无法释放可重复的可遗传变异，进化电容的适用范围就会缩小 [63]。若按明确标准开展的自然群体检验极少发现祖先可塑性先于遗传微调出现，可塑性优先模型将被削弱 [32]。若突变方差矩阵及现存遗传方差矩阵与长期分化之间缺乏稳定关联，发育偏向解释同样难以成立 [119]。

## 37.8 近年新发现（2015–2026）

### 37.8.1 稳健性与进化能力：张力的缓解

2008 年的 RNA 基因型与二级结构表型分析化解了稳健性与进化能力的张力：基因型（序列）稳健性与进化能力拮抗，表型（结构）稳健性却随有限群体沿中性网络扩散而促进结构进化能力 [5]。2015 年的一项综合研究打通了数量进化遗传学与系统生物学，指出稳健性源自上游–下游非线性，并在此框架下审视了赋予稳健性的基因 [6]。将 RNA 二级结构、HP 蛋白质三级结构模型与 Polyomino 四级结构模型这 3 种基因型–表型映射与随机零模型比对发现，中性相关性将稳健性抬高了数个数量级，越过了形成大型连通中性网络、进而提升进化能力的临界阈值 [125]。非中性相关性则呈现双面效应：在单突变邻域内重复非中性表型或使中性邻居趋同会削弱进化能力，避开不折叠或不组装的邻居则有助于提高进化能力 [125]。实验证据随之跟进。对蛋白质 GB1 4 个位点的 20⁴ = 160,000 个变异绘制图谱表明，尽管相互符号上位性封堵了许多直接适应路径，经由突变获得再丢失的间接路径却能绕开这些陷阱 [123]。在细菌中，黄色荧光蛋白里选择中性或轻度有害的隐蔽等位基因促进了绿色荧光蛋白功能的定向进化，充当了通向多样适应峰的桥梁 [57]。近期综述聚焦多样性产生机制、稳健性与适应景观地形 [53]，同时也坦言从基因型到生物体的完整图景依然遥远 [124]。

### 37.8.2 发育偏向

2010 年，*Caenorhabditis elegans* 与 *C. briggsae* 4 个野生分离株的突变积累系表明，发育架构与遗传背景会令突变可触及的阴门表型出现偏向，其中 *C. briggsae* 的精确度下降达两倍 [127]。从调控网络视角看，发育偏向（某些变异更易出现）与自然选择构成虚假二分法：偏向本身可在选择下演化，系统对扰动的响应往往并不均匀，二者共同引导进化方向 [126]。扩展进化综合论同样将发育偏向视为共同决定进化速率与方向的要素，但也承认当代进化理论存在替代解释 [133]。经验数据给出了更复杂的图景。超过 50,000 只果蝇科蝇翅的分析显示，突变变异、现存遗传变异与 4000 万年的宏观分化存在强正相关，但实际演化速率远低于变异所允许的上限，挑战了简单的约束假说 [119]。一项荟萃分析发现，面对新环境的可塑性响应往往对齐富含加性遗传变异的表型维度，使可塑性偏向难以与遗传约束剥离 [131]。非线性多细胞器官基因型–表型映射建模则指出，**G** 矩阵可在映射的不同区域间快速演化，允许沿选择方向的加性方差在选择作用下继续波动甚至上升 [130]。分子尺度上，三物种分析表明突变偏向按比例塑造适应性蛋白质替换 [134]；均匀随机序列抽样更在跨越数个数量级的尺度上预测了天然 RNAcentral 非编码 RNA 二级结构的频率，指向表型偏向或“可发现性约束” [135]。

### 37.8.3 深度突变扫描绘制的突变稳健性图

深度突变扫描能够并行测定庞大序列变异文库的适合度与分子表型 [80]。对 *Aequorea victoria* 绿色荧光蛋白（avGFP）数万个衍生体的测定勾勒出一个狭窄的局部适合度景观：3/4 的单突变体荧光减弱，一半的四突变体完全失活，且经由类阈值稳定性丧失，多达 30% 的多突变基因型出现上位性 [137]。酵母泛素在 5 种小分子扰动下的单残基扫描显示，化学胁迫会削弱缓冲作用，暴露了疏水斑块与 C 末端附近的共同致敏位点，以及 HU 中的 His68 致敏与 DTT 中的 Lys63 耐受 [109]。酵母转运 RNA 与小核仁 RNA 基因的深度测序表明，双替换上位性以负向居多 [149]。相关综述进而将非线性基因型–表型映射引发的非特异性上位性，与突变间的特异性互作区分开来 [139, 148]。病毒与人类蛋白质数据迅速积累。在 SARS-CoV-2 刺突蛋白受体结合域中，多数氨基酸突变损害表达与 ACE2 结合，但仍有相当比例突变获得耐受或增强亲和力 [138]。对 13 个 *BRCA1* 外显子 96.5% 的单核苷酸变异实施饱和基因组编辑，为近 4000 个变异给出了与致病性吻合的双峰评分 [142]。多表型扫描绘制了人类 SH3 与 PDZ 结构域 [140] 及 >26,000 个 KRAS 突变的变构景观，推断出涉及折叠与 6 个结合伴侣的 >22,000 个因果自由能变化 [146]。汇总 14 种蛋白质的 34,373 个突变发现，甲硫氨酸最易耐受，脯氨酸最难耐受 [150]。将 46 种预测工具与 31 项扫描对标评估表明，实验测定常优于算法预测；无监督模型 DeepSequence 依托潜变量序列家族模型排名居首 [151, 153]，而 EVE 对 3219 个疾病基因逾 3600 万个变异的致病性预测已接近高通量实验水准 [152]。

![图 37.3](../figures/ch37/published/livesey2020_fig1.jpg)

**图 37.3.** 深度突变扫描（DMS）实验对可能突变的覆盖度。每个 DMS 实验所覆盖的全部氨基酸替换的百分比，右侧标出每个 DMS 实验所评估的突变总数。当同一种蛋白质存在多个数据集时，用连续的字母加以区分。原样转载自 Livesey BJ, Marsh JA (2020) Using deep mutational scanning to benchmark variant effect predictors and identify disease mutations. *Molecular Systems Biology* 16:e9380. https://doi.org/10.15252/msb.20199380。许可：CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）。

![图 37.4](../figures/ch37/fig37_4_deep_mutational_scanning_robustness.png)

**图 37.4. 来自深度突变扫描的突变稳健性与氨基酸替换耐受性。** 子图（a）展示了 *Aequorea victoria* 绿色荧光蛋白（avGFP）局部适合度景观中的荧光效应分布，其中 3/4 的单突变衍生体表现出荧光减弱，一半的四突变衍生体完全不发荧光 [137]。子图（b）展示了 14 种蛋白质中 34,373 个突变的单替换耐受性，对比了最易耐受的甲硫氨酸替换与最不易耐受的脯氨酸替换 [150]，代表了通过 MaveDB 分发的变异效应图谱 [110]。 本书绘制的示意图（图中文字为英文），数值为示意值，并非经验数据集；由 [`scripts/ch37_robustness_figures.py`](../scripts/ch37_robustness_figures.py) 生成。
数据来源： [110, 137, 150]。

## 37.9 常见错误

文献中最常见的误解，是把遗传同化等同于获得性遗传。同化作用于现存变异，与跨代表观遗传无关（第 28 章）：*Drosophila melanogaster* 被同化的无横脉性状属多基因控制 [2]，*Manduca sexta* 的多表型现象也由一个性连锁主效基因与众多微效修饰基因调控 [35]。另一类混淆发生在稳健性概念内部。酵母缺失数据虽显示环境缓冲与遗传缓冲存在重叠 [21]，但将所有稳健性混为一谈，或把突变稳健性与上位性画上等号，都会掩盖关键分歧，因为突变稳健性的演化至今仍有争议，且概念上有别于上位性 [8]。

关于 Hsp90 与可塑性的单向预设同样站不住脚。假定 Hsp90 只缓冲突变并不符合事实：在 96 个 *Saccharomyces cerevisiae* 菌株中，Hsp90 缓冲了一半受影响性状，同时促发了另一半 [60]；在出芽酵母中，它更在缓冲现存变异的同时放大自发突变 [68]。假定可塑性必然指向适应方向也有违经验证据，如移植后的特立尼达孔雀鱼（*Poecilia reticulata*）中，135 个平行进化的脑转录本有 89% 呈反向的非适应性可塑性，适应性可塑转录本的分化程度反而偏低 [42]。统计分析上同样容易踩坑：某一 SNP 处缺乏方差异质性并不能排除相互作用 [114]，忽视测量理论与尺度问题则会直接损害变异性比较的可靠性 [75]。

## 37.10 未解决的问题

### 37.10.1 稳健性在自然界中是否促进适应？

进化能力究竟由自然选择直接塑造，还是作为其他进化过程的副产物出现，目前尚无定论 [121]；其是否经适应性进化而来同样悬而未决 [53]。群体遗传学模型显示，突变稳健性既可能阻碍也可能促进适应，结果取决于群体大小、突变率与适合度景观结构 [51]。隐蔽遗传变异虽在实验室中推动了适应，它在自然群体中的真实作用却仍未明朗 [79]。实验室里，隐蔽变异加速了 RNA 酶的底物适应 [69] 与细菌绿色荧光蛋白的进化 [57]。野生来源动物中已有初步线索：低盐度暴露了海洋三刺鱼（*Gasterosteus aculeatus*）体型的隐蔽遗传变异 [156]，新食谱或皮质酮也揭示了 *Scaphiopus couchii* 蝌蚪的隐蔽摄食变异 [154]。长期追踪新定殖的自然群体，同步定位显露的隐蔽等位基因并测定适合度，或能回答稳健性在自然界加速适应的频率问题。

### 37.10.2 遗传同化有多普遍？

遗传同化在实验室选择实验中确凿无疑 [2]，但自然界的情况远未明朗。可塑性优先进化之所以争议不断，在于缺乏全面的自然群体检验 [32]，可塑性进化在应对气候变化中的贡献仍未查清 [43]，基因网络模拟更提示即便缺乏针对该性状的选择，同化仍可能发生 [50]。自然界虽不乏案例，包括岛屿虎蛇（*Notechis scutatus*）的头部大小渠限化 [39]、锄足蟾蝌蚪不依赖诱因的肉食型性状 [33]，以及 90 种线虫口器多表型现象之后的同化与进化速率飙升 [45]，但反面统计同样存在：离散替代表型起源于遗传多态性与起源于多表型现象的概率似乎相当 [49]。动物可塑性基因组学正借助转录组学与遗传定位识别环境响应基因及可塑性位点 [48]。在近缘谱系中引入明确的系统发育与发育基因组学判据，将有助于评估遗传同化在自然分化中的普遍程度。

### 37.10.3 发育偏向能否被测量和预测？

调控网络理论将发育偏向视作与自然选择交互的演化属性 [126]，但当分化沿阻力最小的遗传路线推进时，很难排除共同自然选择的贡献 [120]。非线性多细胞基因型–表型建模更提示，**G** 矩阵可在映射的不同区域间迅速演变（第 31 章） [130]。经验研究已积累一批线索：*Drosophilidae* 翅形沿高进化能力方向分化 [116]，超过 50,000 只果蝇科蝇翅将突变变异、现存变异与 4000 万年分化联系起来 [119]，*Caenorhabditis* 突变积累系量化了基因型依赖的阴门偏向 [127]，三物种分析则把突变谱与适应性蛋白质替换按比例对应起来 [134]。定量工具也在逐步到位。统计适合度景观框架 [157] 与可操作的进化能力指标 [58] 提供了分析基础；若能在不同演化分支中整合突变积累测定、发育扰动与统计适合度景观模型，发育偏向的可测量性与可预测性便有望得到检验。

## 参考文献

[1] Waddington CH (1942) CANALIZATION OF DEVELOPMENT AND THE INHERITANCE OF ACQUIRED CHARACTERS. *Nature* 150:563-565. https://doi.org/10.1038/150563a0
[2] Waddington CH (1953) GENETIC ASSIMILATION OF AN ACQUIRED CHARACTER. *Evolution* 7:118-126. https://doi.org/10.1111/j.1558-5646.1953.tb00070.x
[3] Rutherford SL, Lindquist S (1998) Hsp90 as a capacitor for morphological evolution. *Nature* 396:336-342. https://doi.org/10.1038/24550
[4] Flatt T (2005) The Evolutionary Genetics of Canalization. *The Quarterly Review of Biology* 80:287-316. https://doi.org/10.1086/432265
[5] Wagner A (2008) Robustness and evolvability: a paradox resolved. *Proceedings of the Royal Society B: Biological Sciences* 275:91-100. https://doi.org/10.1098/rspb.2007.1137
[6] Félix MA, Barkoulas M (2015) Pervasive robustness in biological systems. *Nature Reviews Genetics* 16:483-496. https://doi.org/10.1038/nrg3949
[7] Hallgrimsson B, Green RM, Katz DC, et al. (2019) The developmental-genetics of canalization. *Seminars in Cell & Developmental Biology* 88:67-79. https://doi.org/10.1016/j.semcdb.2018.05.019
[8] Siegal ML, Leu JY (2014) On the Nature and Evolutionary Impact of Phenotypic Robustness Mechanisms. *Annual Review of Ecology, Evolution, and Systematics* 45:495-517. https://doi.org/10.1146/annurev-ecolsys-120213-091705
[9] Siegal ML, Bergman A (2002) Waddington's canalization revisited: Developmental stability and evolution. *Proceedings of the National Academy of Sciences* 99:10528-10532. https://doi.org/10.1073/pnas.102303999
[10] Waddington CH (1959) Canalization of Development and Genetic Assimilation of Acquired Characters. *Nature* 183:1654-1655. https://doi.org/10.1038/1831654a0
[11] Waddington CH (1956) GENETIC ASSIMILATION OF THE BITHORAX PHENOTYPE. *Evolution* 10:1-13. https://doi.org/10.1111/j.1558-5646.1956.tb02824.x
[12] Gibson G, Hogness DS (1996) Effect of Polymorphism in the Drosophila Regulatory Gene Ultrabithorax on Homeotic Stability. *Science* 271:200-203. https://doi.org/10.1126/science.271.5246.200
[13] Queitsch C, Sangster TA, Lindquist S (2002) Hsp90 as a capacitor of phenotypic variation. *Nature* 417:618-624. https://doi.org/10.1038/nature749
[14] Bergman A, Siegal ML (2003) Evolutionary capacitance as a general feature of complex gene networks. *Nature* 424:549-552. https://doi.org/10.1038/nature01765
[16] Pigliucci M, Murren CJ, Schlichting CD (2006) Phenotypic plasticity and evolution by genetic assimilation. *Journal of Experimental Biology* 209:2362-2367. https://doi.org/10.1242/jeb.02070
[17] Rendel JM (1959) CANALIZATION OF THE SCUTE PHENOTYPE OF DROSOPHILA. *Evolution* 13:425-439. https://doi.org/10.1111/j.1558-5646.1959.tb03033.x
[19] Wagner GP, Altenberg L (1996) PERSPECTIVE: COMPLEX ADAPTATIONS AND THE EVOLUTION OF EVOLVABILITY. *Evolution* 50:967-976. https://doi.org/10.1111/j.1558-5646.1996.tb02339.x
[20] Masel J, Siegal ML (2009) Robustness: mechanisms and consequences. *Trends in Genetics* 25:395-403. https://doi.org/10.1016/j.tig.2009.07.005
[21] Lehner B (2010) Genes Confer Similar Robustness to Environmental, Stochastic, and Genetic Perturbations in Yeast. *PLoS ONE* 5:e9035. https://doi.org/10.1371/journal.pone.0009035
[22] von Dassow G, Meir E, Munro EM, et al. (2000) The segment polarity network is a robust developmental module. *Nature* 406:188-192. https://doi.org/10.1038/35018085
[23] Geiler-Samerotte K, Bauer C, Li S, et al. (2013) The details in the distributions: why and how to study phenotypic variability. *Current Opinion in Biotechnology* 24:752-759. https://doi.org/10.1016/j.copbio.2013.03.010
[24] Metzger BPH, Yuan DC, Gruber JD, et al. (2015) Selection on noise constrains variation in a eukaryotic promoter. *Nature* 521:344-347. https://doi.org/10.1038/nature14244
[25] Duveau F, Hodgins-Davis A, Metzger BP, et al. (2018) Fitness effects of altering gene expression noise in Saccharomyces cerevisiae. *eLife* 7:e37272. https://doi.org/10.7554/elife.37272
[26] Barkoulas M, van Zon JS, Milloz J, et al. (2013) Robustness and Epistasis in the C. elegans Vulval Signaling Network Revealed by Pathway Dosage Modulation. *Developmental Cell* 24:64-75. https://doi.org/10.1016/j.devcel.2012.12.001
[27] Burga A, Casanueva MO, Lehner B (2011) Predicting mutation outcome from early stochastic variation in genetic interaction partners. *Nature* 480:250-253. https://doi.org/10.1038/nature10665
[29] Crispo E (2007) THE BALDWIN EFFECT AND GENETIC ASSIMILATION: REVISITING TWO MECHANISMS OF EVOLUTIONARY CHANGE MEDIATED BY PHENOTYPIC PLASTICITY. *Evolution* 61:2469-2479. https://doi.org/10.1111/j.1558-5646.2007.00203.x
[30] Lande R (2009) Adaptation to an extraordinary environment by evolution of phenotypic plasticity and genetic assimilation. *Journal of Evolutionary Biology* 22:1435-1446. https://doi.org/10.1111/j.1420-9101.2009.01754.x
[31] Ehrenreich IM, Pfennig DW (2016) Genetic assimilation: a review of its potential proximate causes and evolutionary consequences. *Annals of Botany* 117:769-779. https://doi.org/10.1093/aob/mcv130
[32] Levis NA, Pfennig DW (2016) Evaluating ‘Plasticity-First’ Evolution in Nature: Key Criteria and Empirical Approaches. *Trends in Ecology & Evolution* 31:563-574. https://doi.org/10.1016/j.tree.2016.03.012
[33] Levis NA, Pfennig DW (2019) Plasticity-led evolution: evaluating the key prediction of frequency-dependent adaptation. *Proceedings of the Royal Society B: Biological Sciences* 286:20182754. https://doi.org/10.1098/rspb.2018.2754
[34] Suzuki Y, Nijhout HF (2006) Evolution of a Polyphenism by Genetic Accommodation. *Science* 311:650-652. https://doi.org/10.1126/science.1118888
[35] Suzuki Y, Nijhout HF (2008) Genetic basis of adaptive evolution of a polyphenism by genetic accommodation. *Journal of Evolutionary Biology* 21:57-66. https://doi.org/10.1111/j.1420-9101.2007.01464.x
[39] Aubret F, Shine R (2009) Genetic Assimilation and the Postcolonization Erosion of Phenotypic Plasticity in Island Tiger Snakes. *Current Biology* 19:1932-1936. https://doi.org/10.1016/j.cub.2009.09.061
[40] Schneider RF, Meyer A (2017) How plasticity, genetic assimilation and cryptic genetic variation may contribute to adaptive radiations. *Molecular Ecology* 26:330-350. https://doi.org/10.1111/mec.13880
[42] Ghalambor CK, Hoke KL, Ruell EW, et al. (2015) Non-adaptive plasticity potentiates rapid adaptive evolution of gene expression in nature. *Nature* 525:372-375. https://doi.org/10.1038/nature15256
[43] Kelly M (2019) Adaptation to climate change through genetic accommodation and assimilation of plastic phenotypes. *Philosophical Transactions of the Royal Society B: Biological Sciences* 374:20180176. https://doi.org/10.1098/rstb.2018.0176
[45] Susoy V, Ragsdale EJ, Kanzaki N, et al. (2015) Rapid diversification associated with a macroevolutionary pulse of developmental plasticity. *eLife* 4:e05463. https://doi.org/10.7554/elife.05463
[46] Sommer RJ (2020) Phenotypic Plasticity: From Theory and Genetics to Current and Future Challenges. *Genetics* 215:1-13. https://doi.org/10.1534/genetics.120.303163
[48] Lafuente E, Beldade P (2019) Genomics of Developmental Plasticity in Animals. *Frontiers in Genetics* 10:720. https://doi.org/10.3389/fgene.2019.00720
[49] Schwander T, Leimar O (2011) Genes as leaders and followers in evolution. *Trends in Ecology & Evolution* 26:143-151. https://doi.org/10.1016/j.tree.2010.12.010
[50] Masel J (2004) Genetic assimilation can occur in the absence of selection for the assimilating phenotype, suggesting a role for the canalization heuristic. *Journal of Evolutionary Biology* 17:1106-1110. https://doi.org/10.1111/j.1420-9101.2004.00739.x
[51] Draghi JA, Parsons TL, Wagner GP, et al. (2010) Mutational robustness can facilitate adaptation. *Nature* 463:353-355. https://doi.org/10.1038/nature08694
[52] Payne JL, Wagner A (2014) The Robustness and Evolvability of Transcription Factor Binding Sites. *Science* 343:875-877. https://doi.org/10.1126/science.1249046
[53] Payne JL, Wagner A (2019) The causes of evolvability and their evolution. *Nature Reviews Genetics* 20:24-38. https://doi.org/10.1038/s41576-018-0069-z
[54] Wagner A (2012) The role of robustness in phenotypic adaptation and innovation. *Proceedings of the Royal Society B: Biological Sciences* 279:1249-1258. https://doi.org/10.1098/rspb.2011.2293
[55] Ciliberti S, Martin OC, Wagner A (2007) Robustness Can Evolve Gradually in Complex Regulatory Gene Networks with Varying Topology. *PLoS Computational Biology* 3:e15. https://doi.org/10.1371/journal.pcbi.0030015
[57] Zheng J, Payne JL, Wagner A (2019) Cryptic genetic variation accelerates evolution by opening access to diverse adaptive peaks. *Science* 365:347-353. https://doi.org/10.1126/science.aax1837
[58] Hansen TF, Pélabon C (2021) Evolvability: A Quantitative-Genetics Perspective. *Annual Review of Ecology, Evolution, and Systematics* 52:153-175. https://doi.org/10.1146/annurev-ecolsys-011121-021241
[59] Sangster TA, Salathia N, Lee HN, et al. (2008) HSP90-buffered genetic variation is common in Arabidopsis thaliana. *Proceedings of the National Academy of Sciences* 105:2969-2974. https://doi.org/10.1073/pnas.0712210105
[60] Jarosz DF, Lindquist S (2010) Hsp90 and Environmental Stress Transform the Adaptive Value of Natural Genetic Variation. *Science* 330:1820-1824. https://doi.org/10.1126/science.1195487
[62] Lachowiec J, Lemus T, Thomas JH, et al. (2013) The Protein Chaperone HSP90 Can Facilitate the Divergence of Gene Duplicates. *Genetics* 193:1269-1277. https://doi.org/10.1534/genetics.112.148098
[63] Sgrò CM, Wegener B, Hoffmann AA (2010) A naturally occurring variant of Hsp90 that is associated with decanalization. *Proceedings of the Royal Society B: Biological Sciences* 277:2049-2057. https://doi.org/10.1098/rspb.2010.0008
[66] Rohner N, Jarosz DF, Kowalko JE, et al. (2013) Cryptic Variation in Morphological Evolution: HSP90 as a Capacitor for Loss of Eyes in Cavefish. *Science* 342:1372-1375. https://doi.org/10.1126/science.1240276
[67] Karras GI, Yi S, Sahni N, et al. (2017) HSP90 Shapes the Consequences of Human Genetic Variation. *Cell* 168:856-866.e12. https://doi.org/10.1016/j.cell.2017.01.023
[68] Geiler-Samerotte KA, Zhu YO, Goulet BE, et al. (2016) Selection Transforms the Landscape of Genetic Variation Interacting with Hsp90. *PLOS Biology* 14:e2000465. https://doi.org/10.1371/journal.pbio.2000465
[69] Hayden EJ, Ferrada E, Wagner A (2011) Cryptic genetic variation promotes rapid evolutionary adaptation in an RNA enzyme. *Nature* 474:92-95. https://doi.org/10.1038/nature10083
[70] Payne JL, Wagner A (2015) Function does not follow form in gene regulatory circuits. *Scientific Reports* 5:13015. https://doi.org/10.1038/srep13015
[73] Chandler CH, Chari S, Tack D, et al. (2014) Causes and Consequences of Genetic Background Effects Illuminated by Integrative Genomic Analysis. *Genetics* 196:1321-1336. https://doi.org/10.1534/genetics.113.159426
[74] Mullis MN, Matsui T, Schell R, et al. (2018) The complex underpinnings of genetic background effects. *Nature Communications* 9:3548. https://doi.org/10.1038/s41467-018-06023-5
[75] Houle D, Pélabon C, Wagner GP, et al. (2011) Measurement and Meaning in Biology. *The Quarterly Review of Biology* 86:3-34. https://doi.org/10.1086/658408
[76] Mackay TFC, Richards S, Stone EA, et al. (2012) The Drosophila melanogaster Genetic Reference Panel. *Nature* 482:173-178. https://doi.org/10.1038/nature10811
[77] Ayroles JF, Buchanan SM, O’Leary C, et al. (2015) Behavioral idiosyncrasy reveals genetic control of phenotypic variability. *Proceedings of the National Academy of Sciences* 112:6706-6711. https://doi.org/10.1073/pnas.1503830112
[78] Wang H, Zhang F, Zeng J, et al. (2019) Genotype-by-environment interactions inferred from genetic effects on phenotypic variability in the UK Biobank. *Science Advances* 5:eaaw3538. https://doi.org/10.1126/sciadv.aaw3538
[79] Paaby AB, Rockman MV (2014) Cryptic genetic variation: evolution's hidden substrate. *Nature Reviews Genetics* 15:247-258. https://doi.org/10.1038/nrg3688
[80] Kemble H, Nghe P, Tenaillon O (2019) Recent insights into the genotype–phenotype relationship from massively parallel genetic assays. *Evolutionary Applications* 12:1721-1742. https://doi.org/10.1111/eva.12846
[81] Li X, Guo T, Mu Q, et al. (2018) Genomic and environmental determinants and their interplay underlying phenotypic plasticity. *Proceedings of the National Academy of Sciences* 115:6679-6684. https://doi.org/10.1073/pnas.1718326115
[82] Sasaki E, Zhang P, Atwell S, et al. (2015) "Missing" G x E Variation Controls Flowering Time in Arabidopsis thaliana. *PLOS Genetics* 11:e1005597. https://doi.org/10.1371/journal.pgen.1005597
[83] Buckler ES, Holland JB, Bradbury PJ, et al. (2009) The Genetic Architecture of Maize Flowering Time. *Science* 325:714-718. https://doi.org/10.1126/science.1174276
[84] Hung HY, Shannon LM, Tian F, et al. (2012) ZmCCT and the genetic basis of day-length adaptation underlying the postdomestication spread of maize. *Proceedings of the National Academy of Sciences* 109:E1913-E1921. https://doi.org/10.1073/pnas.1203189109
[85] Yang Q, Li Z, Li W, et al. (2013) CACTA-like transposable element in ZmCCT attenuated photoperiod sensitivity and accelerated the postdomestication spread of maize. *Proceedings of the National Academy of Sciences* 110:16969-16974. https://doi.org/10.1073/pnas.1310949110
[86] Romero Navarro JA, Willcox M, Burgueño J, et al. (2017) A study of allelic diversity underlying flowering-time adaptation in maize landraces. *Nature Genetics* 49:476-480. https://doi.org/10.1038/ng.3784
[87] Xue W, Xing Y, Weng X, et al. (2008) Natural variation in Ghd7 is an important regulator of heading date and yield potential in rice. *Nature Genetics* 40:761-767. https://doi.org/10.1038/ng.143
[90] Yan L, Loukoianov A, Blechl A, et al. (2004) The Wheat VRN2 Gene Is a Flowering Repressor Down-Regulated by Vernalization. *Science* 303:1640-1644. https://doi.org/10.1126/science.1094305
[91] Kusmec A, Srinivasan S, Nettleton D, et al. (2017) Distinct genetic architectures for phenotype means and plasticities in Zea mays. *Nature Plants* 3:715-723. https://doi.org/10.1038/s41477-017-0007-7
[92] Gage JL, Jarquin D, Romay C, et al. (2017) The effect of artificial selection on phenotypic plasticity in maize. *Nature Communications* 8:1348. https://doi.org/10.1038/s41467-017-01450-2
[93] Li Y, Li C, Bradbury PJ, et al. (2016) Identification of genetic variants associated with maize flowering time using an extremely large multi‐genetic background population. *The Plant Journal* 86:391-402. https://doi.org/10.1111/tpj.13174
[94] Parker A, de Cortázar-Atauri IG, Chuine I, et al. (2013) Classification of varieties for their timing of flowering and veraison using a modelling approach: A case study for the grapevine species Vitis vinifera L.. *Agricultural and Forest Meteorology* 180:249-264. https://doi.org/10.1016/j.agrformet.2013.06.005
[95] van Leeuwen C, Destrac-Irvine A, Dubernet M, et al. (2019) An Update on the Impact of Climate Change in Viticulture and Potential Adaptations. *Agronomy* 9:514. https://doi.org/10.3390/agronomy9090514
[96] Duchêne E, Huard F, Dumas V, et al. (2010) The challenge of adapting grapevine varieties to climate change. *Climate Research* 41:193-204. https://doi.org/10.3354/cr00850
[97] Fraga H, García de Cortázar Atauri I, Malheiro AC, et al. (2016) Modelling climate change impacts on viticultural yield, phenology and stress conditions in Europe. *Global Change Biology* 22:3774-3788. https://doi.org/10.1111/gcb.13382
[98] Duchêne E, Butterlin G, Dumas V, et al. (2012) Towards the adaptation of grapevine varieties to climate change: QTLs and candidate genes for developmental stages. *Theoretical and Applied Genetics* 124:623-635. https://doi.org/10.1007/s00122-011-1734-1
[104] Morales-Castilla I, García de Cortázar-Atauri I, Cook BI, et al. (2020) Diversity buffers winegrowing regions from climate change losses. *Proceedings of the National Academy of Sciences* 117:2864-2869. https://doi.org/10.1073/pnas.1906731117
[105] Rienth M, Vigneron N, Darriet P, et al. (2021) Grape Berry Secondary Metabolites and Their Modulation by Abiotic Factors in a Climate Change Scenario–A Review. *Frontiers in Plant Science* 12:643258. https://doi.org/10.3389/fpls.2021.643258
[106] Alonso-Blanco C, Andrade J, Becker C, et al. (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063
[107] Mackay TFC, Huang W (2018) Charting the genotype–phenotype map: lessons from the Drosophila melanogaster Genetic Reference Panel. *WIREs Developmental Biology* 7:e289. https://doi.org/10.1002/wdev.289
[109] Mavor D, Barlow K, Thompson S, et al. (2016) Determination of ubiquitin fitness landscapes under different chemical stresses in a classroom setting. *eLife* 5:e15802. https://doi.org/10.7554/elife.15802
[110] Esposito D, Weile J, Shendure J, et al. (2019) MaveDB: an open-source platform to distribute and interpret data from multiplexed assays of variant effect. *Genome Biology* 20:223. https://doi.org/10.1186/s13059-019-1845-6
[111] Morgante F, Sørensen P, Sorensen DA, et al. (2015) Genetic Architecture of Micro-Environmental Plasticity in Drosophila melanogaster. *Scientific Reports* 5:9785. https://doi.org/10.1038/srep09785
[113] Rönnegård L, Valdar W (2011) Detecting Major Genetic Loci Controlling Phenotypic Variability in Experimental Crosses. *Genetics* 188:435-447. https://doi.org/10.1534/genetics.111.127068
[114] Struchalin MV, Dehghan A, Witteman JC, et al. (2010) Variance heterogeneity analysis for detection of potentially interacting genetic loci: method and its limitations. *BMC Genetics* 11:92. https://doi.org/10.1186/1471-2156-11-92
[115] Paré G, Cook NR, Ridker PM, et al. (2010) On the Use of Variance per Genotype as a Tool to Identify Quantitative Trait Interaction Effects: A Report from the Women's Genome Health Study. *PLoS Genetics* 6:e1000981. https://doi.org/10.1371/journal.pgen.1000981
[116] Hansen TF, Houle D (2008) Measuring and comparing evolvability and constraint in multivariate characters. *Journal of Evolutionary Biology* 21:1201-1219. https://doi.org/10.1111/j.1420-9101.2008.01573.x
[118] Kinney JB, McCandlish DM (2019) Massively Parallel Assays and Quantitative Sequence–Function Relationships. *Annual Review of Genomics and Human Genetics* 20:99-127. https://doi.org/10.1146/annurev-genom-083118-014845
[119] Houle D, Bolstad GH, van der Linde K, et al. (2017) Mutation predicts 40 million years of fly wing evolution. *Nature* 548:447-450. https://doi.org/10.1038/nature23473
[120] Schluter D (1996) ADAPTIVE RADIATION ALONG GENETIC LINES OF LEAST RESISTANCE. *Evolution* 50:1766-1774. https://doi.org/10.1111/j.1558-5646.1996.tb03563.x
[121] Pigliucci M (2008) Is evolvability evolvable? *Nature Reviews Genetics* 9:75-82. https://doi.org/10.1038/nrg2278
[123] Wu NC, Dai L, Olson CA, et al. (2016) Adaptation in protein fitness landscapes is facilitated by indirect paths. *eLife* 5:e16965. https://doi.org/10.7554/elife.16965
[124] Manrubia S, Cuesta JA, Aguirre J, et al. (2021) From genotypes to organisms: State-of-the-art and perspectives of a cornerstone in evolutionary dynamics. *Physics of Life Reviews* 38:55-106. https://doi.org/10.1016/j.plrev.2021.03.004
[125] Greenbury SF, Schaper S, Ahnert SE, et al. (2016) Genetic Correlations Greatly Increase Mutational Robustness and Can Both Reduce and Enhance Evolvability. *PLOS Computational Biology* 12:e1004773. https://doi.org/10.1371/journal.pcbi.1004773
[126] Uller T, Moczek AP, Watson RA, et al. (2018) Developmental Bias and Evolution: A Regulatory Network Perspective. *Genetics* 209:949-966. https://doi.org/10.1534/genetics.118.300995
[127] Braendle C, Baer CF, Félix MA (2010) Bias and Evolution of the Mutationally Accessible Phenotypic Space in a Developmental System. *PLoS Genetics* 6:e1000877. https://doi.org/10.1371/journal.pgen.1000877
[130] Milocco L, Salazar-Ciudad I (2022) Evolution of the G Matrix under Nonlinear Genotype-Phenotype Maps. *The American Naturalist* 199:420-435. https://doi.org/10.1086/717814
[131] Noble DWA, Radersma R, Uller T (2019) Plastic responses to novel environments are biased towards phenotype dimensions with high additive genetic variation. *Proceedings of the National Academy of Sciences* 116:13452-13461. https://doi.org/10.1073/pnas.1821066116
[133] Laland KN, Uller T, Feldman MW, et al. (2015) The extended evolutionary synthesis: its structure, assumptions and predictions. *Proceedings of the Royal Society B: Biological Sciences* 282:20151019. https://doi.org/10.1098/rspb.2015.1019
[134] Cano AV, Rozhoňová H, Stoltzfus A, et al. (2022) Mutation bias shapes the spectrum of adaptive substitutions. *Proceedings of the National Academy of Sciences* 119:e2119720119. https://doi.org/10.1073/pnas.2119720119
[135] Dingle K, Ghaddar F, Šulc P, et al. (2022) Phenotype Bias Determines How Natural RNA Structures Occupy the Morphospace of All Possible Shapes. *Molecular Biology and Evolution* 39:msab280. https://doi.org/10.1093/molbev/msab280
[137] Sarkisyan KS, Bolotin DA, Meer MV, et al. (2016) Local fitness landscape of the green fluorescent protein. *Nature* 533:397-401. https://doi.org/10.1038/nature17995
[138] Starr TN, Greaney AJ, Hilton SK, et al. (2020) Deep Mutational Scanning of SARS-CoV-2 Receptor Binding Domain Reveals Constraints on Folding and ACE2 Binding. *Cell* 182:1295-1310.e20. https://doi.org/10.1016/j.cell.2020.08.012
[139] Domingo J, Baeza-Centurion P, Lehner B (2019) The Causes and Consequences of Genetic Interactions (Epistasis). *Annual Review of Genomics and Human Genetics* 20:433-460. https://doi.org/10.1146/annurev-genom-083118-014857
[140] Faure AJ, Domingo J, Schmiedel JM, et al. (2022) Mapping the energetic and allosteric landscapes of protein binding domains. *Nature* 604:175-183. https://doi.org/10.1038/s41586-022-04586-4
[142] Findlay GM, Daza RM, Martin B, et al. (2018) Accurate classification of BRCA1 variants with saturation genome editing. *Nature* 562:217-222. https://doi.org/10.1038/s41586-018-0461-z
[146] Weng C, Faure AJ, Escobedo A, et al. (2024) The energetic and allosteric landscape for KRAS inhibition. *Nature* 626:643-652. https://doi.org/10.1038/s41586-023-06954-0
[148] Starr TN, Thornton JW (2016) Epistasis in protein evolution. *Protein Science* 25:1204-1218. https://doi.org/10.1002/pro.2897
[149] Puchta O, Cseke B, Czaja H, et al. (2016) Network of epistatic interactions within a yeast snoRNA. *Science* 352:840-844. https://doi.org/10.1126/science.aaf0965
[150] Gray VE, Hause RJ, Fowler DM (2017) Analysis of Large-Scale Mutagenesis Data To Assess the Impact of Single Amino Acid Substitutions. *Genetics* 207:53-61. https://doi.org/10.1534/genetics.117.300064
[151] Livesey BJ, Marsh JA (2020) Using deep mutational scanning to benchmark variant effect predictors and identify disease mutations. *Molecular Systems Biology* 16:MSB199380. https://doi.org/10.15252/msb.20199380
[152] Frazer J, Notin P, Dias M, et al. (2021) Disease variant prediction with deep generative models of evolutionary data. *Nature* 599:91-95. https://doi.org/10.1038/s41586-021-04043-8
[153] Riesselman AJ, Ingraham JB, Marks DS (2018) Deep generative models of genetic variation capture the effects of mutations. *Nature Methods* 15:816-822. https://doi.org/10.1038/s41592-018-0138-4
[154] Ledón-Rettig CC, Pfennig DW, Crespi EJ (2010) Diet and hormonal manipulation reveal cryptic genetic variation: implications for the evolution of novel feeding strategies. *Proceedings of the Royal Society B: Biological Sciences* 277:3569-3578. https://doi.org/10.1098/rspb.2010.0877
[156] McGuigan K, Nishimura N, Currey M, et al. (2011) CRYPTIC GENETIC VARIATION AND BODY SIZE EVOLUTION IN THREESPINE STICKLEBACK. *Evolution* 65:1203-1211. https://doi.org/10.1111/j.1558-5646.2010.01195.x
[157] Fragata I, Blanckaert A, Dias Louro MA, et al. (2019) Evolution in the light of fitness landscape theory. *Trends in Ecology & Evolution* 34:69-82. https://doi.org/10.1016/j.tree.2018.10.009
