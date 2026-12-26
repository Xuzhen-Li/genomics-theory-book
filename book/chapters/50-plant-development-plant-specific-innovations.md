# Chapter 50. Plant development and plant-specific innovations

**Status: Auxin transport and mechanics produce phyllotaxis: Partly verified. Experiments in *Arabidopsis thaliana* and tomato directly test polar auxin transport and cell-wall mechanical changes, but the link coupling mechanics to transporter polarity remains inferred, and cytokinin signalling also contributes (modern evidence [1, 8, 9, 21, 22, 25, 27, 46, 47, 48]). Flowering is an integrated decision, with epigenetic memory of winter at the FLC locus: Verified. Multi-pathway integration and cis-stored Polycomb silencing at FLC are established in *Arabidopsis thaliana*, and a mobile flowering signal has been tested in rice, though vernalisation mechanisms differ in cereals (modern evidence [29, 30, 32, 33, 51, 55, 56, 57, 58]). C4 photosynthesis evolves in recurrent steps: Partly verified. More than 60 independent origins and biochemical or physiological C3–C4 intermediates are documented across angiosperms, yet stepwise trajectories are inferred from comparative data and models, vary in order among lineages, and can be modified by introgression in grasses (modern evidence [13, 35, 37, 38, 39, 43, 61, 62]).**

## 50.1 Statement and history

### 50.1.1 Statement of the theory

Phyllotaxis is the regular arrangement of leaves and flowers produced at the shoot apical meristem [1]. Successive organs emerge at characteristic divergence angles, most commonly 137.5°, the golden angle [2]. Polar transport of the plant hormone auxin sets this spacing [1]. In temperate climates, seasonal flowering integrates developmental responses to environmental cues such as day length (photoperiod) and winter cold (vernalisation) [3]. C4 photosynthesis combines anatomical and biochemical modifications that concentrate CO2 near Rubisco, raising photosynthetic efficiency where photorespiration is high; it evolved independently over 45 times across 19 angiosperm families [4]. Flowering plants also display a wide diversity of sexual systems whose evolutionary transitions depend on ecological and genetic factors [5].

### 50.1.2 History and key papers

In 1977, Mitchison showed mathematically and through computer simulation that Fibonacci phyllotaxis arises when an expanding apex is coupled to an inhibitory or depletion-based spacing mechanism [6]. In 1992, Douady and Couder reproduced Fibonacci patterns in a physical experiment and numerical simulation as an iterative self-organised process converging towards the golden mean [7]. Experimental tests soon followed. In 1997, beads loaded with purified expansin induced bulging, leaflike structures and phyllotaxis reversal on tomato apical meristems, pointing to a role for biophysical forces [8]. In 2000, blocking polar auxin transport halted leaf initiation in tomato, while local indole-3-acetic acid (IAA) application restored organogenesis and set radial organ position in tomato and *Arabidopsis* pin-formed1-1 meristems [9]. By 2003, work on auxin transport carriers showed that they regulate phyllotaxis as existing primordia act as auxin sinks [1].

Molecular dissection of seasonal flowering accelerated in 1999 with the cloning of FLOWERING LOCUS C (FLC) in *Arabidopsis*, a MADS-domain floral repressor downregulated by vernalisation [10], together with the linked repressor FLF [11]. In 2000, deletions in FRIGIDA (FRI) were shown to underlie many early-flowering *Arabidopsis* ecotypes [12]. Earlier work on photosynthesis had used 14CO2 pulse-chase assays in 1984 to identify *Flaveria ramosissima* as a true biochemical C3–C4 intermediate [13], and a 2004 synthesis catalogued over 45 independent C4 origins [4]. In comparative plant genomics, the 2007 grapevine (*Vitis vinifera*) genome revealed an ancestral hexaploidisation shared by many dicots [16]. The 2008 moss *Physcomitrella patens* genome clarified land colonisation [15], and the 2013 *Amborella trichopoda* genome pointed to a whole-genome duplication preceding the ancestral angiosperm [17].

## 50.2 What the theory predicts

### 50.2.1 Auxin transport and mechanics produce phyllotaxis

Under the polar transport model, auxin travels upwards into the shoot apical meristem through the epidermis and outermost cell layer while existing primordia act as sinks. Auxin therefore accumulates only beyond certain minimal distances from existing primordia, marking the site of future primordia [1]. Mathematical and computational models that assume auxin polarises its own efflux carrier, PIN1, predict self-organised spatial patterns of auxin maxima on static and mechanically growing cellular templates [18]. These models reproduce *Arabidopsis* seedling divergence angles, experimental perturbations, and distichous, decussate and tricussate arrangements [19]. In biophysical frameworks, local plant shape depends on growth rate and direction, which are set by the cell wall and turgor pressure [24]. These frameworks predict a feedback loop linking tissue geometry, mechanical stress and microtubule-mediated cellular properties during apical morphogenesis [22].

![Figure 50.1](../figures/ch50/fig50_1_auxin_phyllotaxis.png)

**Figure 50.1. Auxin flux at the shoot apex and spiral phyllotaxis.** Panel (a) shows auxin transported upwards through the epidermis and outermost cell layer of the shoot apical meristem, with polar PIN1 localisation concentrating auxin at a future primordium site at a minimal distance from existing primordia that act as sinks. Panel (b) shows the resulting spiral arrangement of lateral organs separated by the most common divergence angle of 137.5°, the golden angle. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig50_1_auxin_phyllotaxis.py`](../scripts/fig50_1_auxin_phyllotaxis.py).
Data source: [1, 2, 18, 19, 20]; [NEEDS SOURCE: public dataset for this panel].

### 50.2.2 Flowering as an integrated decision

Five genetically defined pathways (vernalisation, photoperiod, gibberellin, autonomous and an endogenous age pathway) integrate endogenous and external signals to control the floral transition [31]. In leaves of *Arabidopsis*, wheat, barley and rice, the external coincidence model explains photoperiod sensing: circadian-clock-regulated components such as CONSTANS (CO) interact with light signalling to induce FLOWERING LOCUS T (FT) under inductive day lengths [28]. In *Arabidopsis*, FT protein acts as a long-distance flowering signal [29]. Its rice orthologue, Hd3a, moves from the leaf to the shoot apical meristem to induce flowering, suggesting it may be the rice florigen [30]. Vernalisation prevents premature autumn flowering by suppressing floral repressors [32]. In *Arabidopsis thaliana*, FLC is proposed to operate as a rheostat: FRI activates it [10], while cold silences it epigenetically through chromatin-modifying complexes [32] and antisense-mediated chromatin regulation influenced by noncoding polymorphisms [34]. Photothermal integration models further predict an abrupt shift from autumn to spring flowering in late-summer *A. thaliana* cohorts, creating a window of acute sensitivity to genetic and climatic change [33].

![Figure 50.5](../figures/ch50/fig50_5_flowering_decision_pathways_integration.png)

**Figure 50.5. Flowering as an integrated developmental decision in Arabidopsis.** Upstream pathways bring seasonal cues and endogenous signals together at the shoot apical meristem [3, 31]. In the photoperiod pathway, long days and the circadian clock act in the leaf through CONSTANS (CO) to induce FT (florigen), and mobile FT protein travels through the phloem to the shoot apex [28, 29, 30]. In the vernalisation pathway, prolonged winter cold epigenetically silences the floral repressor FLOWERING LOCUS C (FLC), and the autonomous pathway represses FLC through endogenous developmental and chromatin regulation [10, 11, 32]. FLC represses the floral transition, including FT and the integrator SOC1, until it is silenced [10, 32]. The gibberellin (GA) pathway promotes SOC1 and LFY, especially under short days [3]. At the shoot apical meristem, FT forms a complex with FD, and FT–FD and SOC1 act at the floral integrator hub to activate the floral meristem identity genes AP1 (APETALA1) and LFY (LEAFY). This leads to an irreversible switch from the vegetative shoot apical meristem of the rosette to a floral or inflorescence meristem, seen as bolting and flowering [3]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [3, 10, 11, 28, 29, 30, 31, 32].

### 50.2.3 C4 photosynthesis evolves in recurrent steps

Declining atmospheric CO2 combined with heat, high light, drought or salinity drives up Rubisco oxygenation and photorespiration, favouring carbon-conserving traits that concentrate CO2 near Rubisco [4, 40]. Phylogenetically informed theory proposes a stepwise sequence. Repositioning mitochondria in bundle-sheath cells may first establish single-celled scavenging of photorespired CO2. Elaborating that mechanism produces the two-celled photorespiratory mechanism of C2 photosynthesis common in C3–C4 intermediates, and upregulating a C4 metabolic cycle then yields C4 photosynthesis [36]. Fitness-surface simulations predict that, even with extensive sign epistasis, C4 photosynthesis can be reached through modular, individually adaptive steps without diminishing fitness gains, with C3–C4 intermediates occupying those trajectories [38]. Bayesian hidden-Markov modelling across 18 lineages points the other way, recovering four flexible evolutionary trajectories shaped by ancestral lineage and non-photosynthetic drivers [39].

## 50.3 Evidence for

### 50.3.1 Auxin experiments and models

In vegetative tomato meristems, chemically inhibiting polar auxin transport produces naked pin-like stems, and microapplying IAA restores leaf initiation at the radial application site. Exogenous IAA also induces flowers on *Arabidopsis* pin-formed1-1 inflorescence apices [9]. Genetic analyses of auxin influx and efflux carriers confirmed that polar transport regulates phyllotaxis by generating heterogeneous auxin distributions in which existing primordia act as sinks [1]. Live confocal imaging of GFP reporters in *Arabidopsis* inflorescence meristems tracked stereotypical PIN1 polarity shifts alongside DR5 expression cycles during primordium positioning and boundary specification [20]. Global and local shoot perturbations showed that localised activity of the auxin-response factor MONOPTEROS (MP) is necessary for polarity convergence and sufficient to orient PIN1 polarity non-cell-autonomously towards MP-expressing cells [21]. Quantitative imaging revealed rhythmic centrifugal propagation of high auxin moving faster than tissue growth, with temporal integration of auxin concentration needed to trigger organogenesis transcription [48].

### 50.3.2 Epigenetic memory at FLC

Maintaining silenced FLC requires VRN1 and the Polycomb homologue VRN2; vernalisation increases H3K9 and H3K27 dimethylation across discrete FLC domains [51]. Chromatin immunoprecipitation, modelling and FLC:GUS assays showed that quantitative vernalisation reflects H3K27me3-mediated silencing in a cell subpopulation whose size depends on cold duration. Simulations predict that a tightly localised nucleation region can switch the bistable state of an individual locus [55]. After cold ends, distinct PRC2 factors spread H3K27me3 across FLC, converting metastable nucleation into long-term memory [56]. Tracking two FLC copies in the same *A. thaliana* plants revealed mixed active and repressed states inherited across many cell divisions. Epigenetic memory is therefore stored in cis, not in trans [57]. Field experiments paired with multiscale modelling uncovered distributed thermosensing across hourly, daily and monthly timescales in the FLC network [58], while natural noncoding polymorphisms at FLC drive vernalisation variation among populations [34].

![Figure 50.2](../figures/ch50/fig50_2_flc_cold_memory.png)

**Figure 50.2. FLC expression and chromatin state in *Arabidopsis thaliana* before, during and after cold.** Panel (a) shows a time course of FLOWERING LOCUS C (FLC) expression, initially high to inhibit flowering, downregulated over weeks of cold exposure, and stably silenced after return to warmth in quantitative proportion to prior cold duration. Panel (b) shows H3K27me3 enrichment across FLC over the same time course, progressively increasing at a tightly localised nucleation region during cold via Polycomb repressive complex 2 (PRC2) factors for metastable memory and spreading across the locus after cold for long-term silencing. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig50_2_flc_cold_memory.py`](../scripts/fig50_2_flc_cold_memory.py).
Data source: [10, 52, 55, 56]; [NEEDS SOURCE: public dataset for this panel].

### 50.3.3 Phylogenetic origins of C4

Isotopic screens, phylogenetics and physiological records have identified 62 recognisable independent C4 lineages (36 in eudicots and 26 in monocots, including at least 18 in grasses and six in sedges) alongside 21 C3–C4 intermediate lineages [35]. Subsequent grass analyses placed all 22–24 origins exclusively within the PACMAD clade [37]. The earliest C4 lineages probably appeared in grasses during the Oligocene (24–35 Ma) [4], whereas C4 grasslands became established under warm Late Miocene climates (8–3 Ma) [45]. Molecular convergence spans multiple levels. Eight rbcL codons evolved under positive selection with parallel substitutions across 23 independent monocot C4 lineages [59]. Five of seven enzymes recruited the same gene lineage across three independent grass origins [60]. In two monocot C4 origins, 21 orthologous genes, including the putative transporter SWEET-13, were duplicated and retained in parallel (Chapter 19) [64]. Across a deeper split (~140 Ma), *Cleome gynandra* and *Zea mays* recruit homologous transcription factors for C4 expression [65].

![Figure 50.3](../figures/ch50/fig50_3_c4_grass_origins.png)

**Figure 50.3. Recurrent origins of C4 photosynthesis in the grasses.** Panel (a) shows a phylogeny of the grasses contrasting the PACMAD and BEP clades, with all 22–24 independent origins of C4 photosynthesis marked within PACMAD and only C3 taxa present in the similarly sized BEP clade. Panel (b) places the probable Oligocene emergence of the earliest C4 grasses (24–35 million years ago) alongside the Late Miocene establishment of C4 grasslands in warm climates (8–3 million years ago). Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig50_3_c4_grass_origins.py`](../scripts/fig50_3_c4_grass_origins.py).
Data source: [4, 37, 45]; [NEEDS SOURCE: public dataset for this panel].

## 50.4 Evidence against, and difficulties

### 50.4.1 Models are underconstrained by data

Earlier models assigned up-the-gradient PIN1 polarisation to phyllotaxis and a with-the-flux mechanism to vascular strand formation [66]. Computer simulations show, however, that flux-based polarisation alone can also generate meristem phyllotaxis, leaving experiments to separate the competing hypotheses [50]. Extra biochemical layers complicate auxin-only accounts. In *Arabidopsis*, the Aux/IAA–ARF signalling network introduces buffering and spatial variation in auxin sensitivity [26]. Intercellular movement of the cytokinin inhibitor AHP6 sets up a second hormone-based inhibitory field, and temporal precision may depend on both fields acting together [27]. Organogenesis transcription also depends on temporally integrating dynamic auxin inputs; static peaks alone are not enough [48]. Mechanical signals are likewise widespread and difficult to uncouple from biochemical pathways [25]. At the *Arabidopsis* meristem boundary, micromechanical perturbations induce SHOOT MERISTEMLESS (STM) through an auxin-independent mechanotransduction pathway acting synergistically with auxin depletion [25].

### 50.4.2 Why some clades have many C4 origins and others none

Angiosperms evolved C4 photosynthesis over 60 times independently [37, 69, 71], yet the trait is sharply uneven across the tree. Most plant lineages lack it entirely, while a few cluster many origins: all 22–24 grass origins fall inside PACMAD, with none in the similarly sized BEP clade [37]. Even where anatomical function converges, different C4 lineages achieve it through distinct modifications of cell size, number and distribution. Quantitative leaf traits also vary continuously across C3 and C4 taxa, which affects the approaches used to identify genetic determinants of C4 anatomy [70]. Evolutionary reconstructions disagree as well. Whereas one fitness-surface simulation infers modular, individually adaptive biochemical steps [38], Bayesian inference across 18 lineages identifies four flexible trajectories shaped by ancestral lineage and non-photosynthetic drivers [39]. Data from *Alloteropsis* also show that species-tree models cannot always separate multiple origins from fewer origins followed by reversals [62].

### 50.4.3 Land-plant gene-family history is incomplete

Dating the origins of plant developmental genes and genome duplications is hampered by deep phylogenetic uncertainty and model sensitivity [75, 76, 77]. Zygnematophyceae are resolved as sister to land plants [74, 76], but relationships among hornworts, liverworts, mosses and vascular plants shift with the analytical method. Site-heterogeneous concatenation favours a moss–liverwort clade (Setaphyta) as sister to other land plants, whereas lineage-heterogeneous concatenation and gene-tree methods support bryophyte monophyly. Three of 15 rooted topologies remain unrejected, changing whether the ancestral embryophyte is inferred as simple or complex [76]. Comparisons across 208 genomes identified two bursts of genomic novelty at the streptophyte and land-plant origins [83]. Across 1,124 transcriptomes, plastid–nuclear gene-tree discordance appeared at a few nodes alongside early gene-family expansions and inferred repeated whole-genome duplications in ferns and angiosperms (Chapters 19, 21) [77]. Ancient polyploidy histories remain open to revision too. The 20-Gb Norway spruce (*Picea abies*) genome showed no recent whole-genome duplication [81], yet 24 gymnosperm transcriptomes later revealed three ancient gymnosperm duplications and confirmed that the ~319 Ma seed-plant duplication [78] is absent from ferns [79].

## 50.5 Status and reasoning

### 50.5.1 Status label and its reasons

The first statement, that auxin transport and mechanics produce phyllotaxis, is graded Partly verified. Independent experiments directly demonstrate that polar auxin transport and MP-mediated auxin signalling regulate organ initiation and radial positioning in tomato and *Arabidopsis thaliana* [1, 9, 21]. Separate experiments show that expansin-driven wall extensibility [8], pectin-mediated subepidermal elasticity [47] and mechanical stress acting on microtubules and STM [22, 25] participate in apical morphogenesis. Two gaps keep the verdict below Verified. The putative biomechanical regulator coupling mechanical stress to PIN1 polarity remains inferred and has not been directly isolated [46], and competing polarisation models fit overlapping observations [50, 66].

The second statement, that flowering is an integrated decision with epigenetic memory of winter at FLC, is graded Verified for *Arabidopsis thaliana*. Independent genetic, chromatin and field studies directly test multi-pathway integration [33] and long-distance FT movement from leaves to the shoot apex [29] (paralleled by Hd3a in rice [30]). They also verify epigenetic silencing of FLC via histone modification [51, 52], noncoding RNAs [53, 54], H3K27me3 nucleation and spreading [55, 56], cis-stored memory [57] and field-temperature integration [58]. Vernalisation mechanisms still differ in cereals [32].

The third statement, that C4 photosynthesis evolves in recurrent steps, is graded Partly verified. Independent isotopic, anatomical, physiological and transcriptomic studies document more than 60 C4 origins across angiosperms [35, 37] alongside functional C3–C4 intermediates in *Flaveria* and *Alloteropsis* [13, 42, 43, 61]. The stepwise sequence remains indirect. Comparative phylogenetics and models supply most of the trajectory inferences, and those models disagree on whether trait order is modular [38] or flexible across four paths [39].

### 50.5.2 What would change the verdict

Two direct tests are still missing for phyllotaxis. Quantitative imaging has shown temporal integration of dynamic auxin signals [48], yet experiments have neither separated flux-based from concentration-based PIN1 polarisation [50, 66] nor directly identified the putative biomechanical link between stress and PIN1 orientation [46]. Perturbations that uncouple mechanical stress from auxin transport in species beyond *Arabidopsis thaliana* and tomato would test whether a single transport-mechanics mechanism underlies phyllotaxis broadly.

For flowering time, mechanistic work in *A. thaliana* has separated metastable PRC2 nucleation from stable spreading at FLC [56] and connected natural noncoding polymorphisms to local adaptation [34]. Seasonal flowering systems vary widely across species, including crops and perennials [3]. Vernalisation also differs between *Arabidopsis* and cereals [32]. Comparable chromatin-level tests in cereals and perennials are needed to clarify how broadly cis-stored Polycomb memory governs seasonal flowering.

C4 evolution faces a direct modelling conflict. Simulations predict individually adaptive modular steps [38], whereas phylogenetic analyses report flexible trajectories [39] and introgression of individual components [62]. Experimentally assembling intermediate anatomical and biochemical states in C3 lineages would directly test how tightly ancestral anatomy constrains C4 evolvability.

## 50.6 Plants, crops and grapevine

### 50.6.1 Grapevine genome and hexaploidisation

In 2007, a highly homozygous *Vitis vinifera* genotype became the fourth flowering-plant genome and the first fruit crop sequenced. Its assembly revealed large expansions in aromatic gene families and no recent genome duplication, exposing the contribution of three ancestral genomes (an ancestral hexaploidisation, Chapter 21) shared by many dicots but absent from rice [16]. Later, the gap-free telomere-to-telomere PN40024 assembly (PN_T2T) added 69 Mb and 9,018 genes over 12X.v0, annotating 67% repetitive sequences, 19 centromeres, 36 telomeres and 377 trait-associated gene clusters [87]. Pangenome graphs then broadened sampling across the genus: a reference-unbiased super-pangenome of nine wild North American *Vitis* species captured sex-locus, Pierce’s disease and salt-tolerance variation [88]. Grapepan v.1.0, spanning 29 assemblies and 466 resequenced cultivars, catalogued 9,105,787 short variants and 236,449 structural variants, raising average estimated heritability by 22.78% across 29 traits (Chapters 29, 31) [89].

### 50.6.2 Grapevine sex locus

Wild *Vitis vinifera* ssp. *sylvestris* is dioecious with an XY system, whereas cultivated *V. vinifera* is predominantly hermaphroditic, tying grapevine directly to sex-chromosome evolution (Chapter 26) [94, 96]. Fine mapping narrowed the chromosome 2 flower sex locus to 143 kb containing candidate genes including an adenine phosphoribosyltransferase [97]. Polymorphism analyses in *V. v. sylvestris* then defined a 154.8 kb XY sex-determining region spanning under 1% of chromosome 2 [96]. Comparing 20 phased *Vitis* sex-determining region haplotypes implicated a candidate male-sterility mutation in VviINP1 alongside a potential female-sterility function in VviYABBY3, suggesting that dioecy was lost via rare recombination between male and female haplotypes [93]. An independent assembly of X, Y and modified Yh haplotypes linked male sterility to truncation and deletion of tapetum and pollen genes on X. In the same assembly, female sterility was tentatively linked to Y-allele upregulation of the cytokinin regulator APRT3, and hermaphroditic reversal to APRT3 downregulation on Yh [94]. Across 12 *Vitis* genomes and 556 genotypes, two distinct chimeric hermaphrodite haplotypes (H1 and H2) carried genetic signatures predating grapevine domestication, suggesting independent earlier origins in wild European gene pools [95].

![Figure 50.4](../figures/ch50/fig50_4_grapevine_sex_locus.png)

**Figure 50.4. Sex-determining region and origins of hermaphroditism on grapevine chromosome 2.** Panel (a) summarises the mapped flower sex locus spanning under 1% of chromosome 2 (143 kb by fine mapping [97]; 154.8 kb XY sex-determining region in wild dioecious *Vitis vinifera* ssp. *sylvestris* [96]) and contrasts the X, Y and modified hermaphroditic Yh haplotypes, including candidate male-sterility variation (VviINP1 mutation [93]; tapetum and pollen gene truncation and deletion on X [94]) and potential female-sterility regulators (VviYABBY3 [93]; Y-allele upregulation of the cytokinin regulator APRT3, reversed via APRT3 downregulation on Yh [94]). Panel (b) illustrates how rare recombination between male (Y) and female (X) haplotypes generated two distinct chimeric hermaphrodite haplotypes (H1 and H2) identified across 12 *Vitis* genomes and 556 genotypes, each carrying genetic signatures predating grapevine domestication and suggesting independent origins in wild European gene pools beforehand [93, 95]. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig50_4_grapevine_sex_locus.py`](../scripts/fig50_4_grapevine_sex_locus.py).
Data source: [93, 94, 95, 96, 97]; [NEEDS SOURCE: public dataset for this panel].

### 50.6.3 Domestication traits

Syntheses of plant genetics, genomics and archaeobotany indicate that plant domestication is generally protracted, involves prominent unconscious (natural) selection, can draw on interspecific hybridisation for diversification and range expansion, and often recruits similar genes across species for convergent traits [99]. For grapevine, origin inferences diverge. Analyses of 204 *V. vinifera* genomes supported a single Western Asian domestication followed by pervasive introgression from European wild populations [90]. A wider survey of 3,525 accessions instead inferred concurrent dual domestications about 11,000 years ago in Western Asia and the Caucasus, producing table and wine grapes under selection for berry palatability, hermaphroditism, muscat flavour and skin colour [91]. In Chardonnay, Cabernet Sauvignon and population samples, structural variants face strong purifying selection yet accrue as recessive heterozygotes in clonal lineages, marking outlier divergence regions at the sex-determination and berry-colour loci [100]. In tomato, structural variants alter fruit flavour, size and harvesting via gene dosage, expression and higher-order epistasis across 100 lines [105]. Within an 838-genome tomato graph pangenome, they raise average estimated heritability from 0.33 to 0.41, a 24% increase (Chapters 29, 31) [104]. In maize, a Hopscotch transposon enhancer at teosinte branched1 (tb1) predated domestication by at least 10,000 years, indicating that selection acted on standing variation [106].

## 50.7 How to test it with public data

### 50.7.1 Data

Cross-species comparisons draw on Phytozome, which originally provided 25 complete plant genomes for comparative gene-family analysis [107], and on the One Thousand Plant Transcriptomes Initiative dataset of 1,124 vegetative transcriptomes spanning green plants, glaucophytes and red algae [77]. Resources for *Arabidopsis thaliana* are extensive. TAIR curates genome assemblies, controlled-vocabulary functional annotations and expression data [110]. Araport11 reannotated the genome from 113 tissue-specific RNA-Seq libraries into 48,359 protein-coding transcript models, 5,178 newly annotated noncoding RNAs and 35,846 small RNA loci [108]. A panel of 1,135 resequenced inbred lines maps global natural polymorphism across Eurasia, North Africa and North America [109]. Public grapevine resources include the 2007 homozygous genome sequence [16], the 54-sample developmental expression atlas [86] and the complete PN_T2T reference [87].

### 50.7.2 Tools

Comparative sequence workflows commonly pair MAFFT version 7 for multiple sequence alignment (including nucleotide direction adjustment, constrained alignment and parallel processing) [116] with maximum-likelihood tree builders: RAxML version 8 handles inference and post-analysis on large phylogenies [117], while IQ-TREE 2 adds expanded genomic substitution models [115]. For chromosomal synteny and polyploidy (Chapter 21), MCScanX detects collinear regions from gene anchors and categorises duplication modes [112]. Alongside it, wgd builds synonymous-substitution (Ks) distributions and intragenomic collinearity workflows [114], and WGDI infers recursive polyploidisations, hierarchical genomic homology and ancestral karyotypes, as shown in *Aquilegia coerulea* and *Vitis vinifera* [113].

### 50.7.3 Analysis

Across 141 plant genomes, DupGen_finder separates whole-genome, tandem, proximal, transposed and dispersed duplicates to compare retention, selection and gene conversion (Chapters 19, 21) [82]. In *Arabidopsis thaliana*, allelic variation at FRI explains roughly 70% of flowering-time variation across 192 natural accessions [121], and weak non-null FLC alleles arose independently at least twice [118]. Across 1,307 accessions, five noncoding FLC haplotypes differ in expression and silencing rate [119]. Laboratory and field work places the vernalisation temperature range at 0–14 °C and validates autumn vernalisation in northern Sweden [120], while over 150 wild accessions exhibit multi-locus variation in photoperiod and temperature responses [122]. In C4 plants, systems modelling tests whether decarboxylation pathways form three fixed subtypes or instead consist of NADP-ME and NAD-ME types incorporating a flexible PEPCK cycle [123].

### 50.7.4 What would break the framework

For vernalisation, the multiscale distributed-thermosensing model predicts FLC silencing in new field climates [58]; consistent predictive failure under fluctuating natural temperatures would falsify its distributed structure. For C4 evolution, models inferring individually adaptive modular trajectories [38] or four flexible paths [39] would be undermined if comparative evidence showed C4 lineages arising without photorespiratory CO2-scavenging intermediates [36] or stalled by fitness valleys.

## 50.8 Recent discoveries, 2015–2026

### 50.8.1 One thousand plant transcriptomes

In 2019, the One Thousand Plant Transcriptomes Initiative sequenced vegetative transcriptomes from 1,124 species across Viridiplantae, glaucophytes and red algae, building a phylogenomic framework for green plant evolution [77]. Species-tree and supermatrix analyses strongly supported most species relationships, yet plastid and nuclear gene trees conflicted at several major nodes, reflecting the combined effects of polyploidy, periods of rapid speciation and extinction [77]. Large gene-family expansions preceded the origins of green plants, land plants and vascular plants, while whole-genome duplications are inferred to have recurred throughout flowering-plant and fern evolution [77]. In 2020, comparing 208 complete genomes revealed two bursts of genomic novelty (at the streptophyte origin in the Ediacaran and in the land-plant ancestor in the Ordovician) and pointed to separate genomic origins for multicellularity and terrestrialisation [83].

Phylogenomic analyses resolved Zygnematophyceae as sister to land plants [76]. Genomes of two subaerial Zygnematophyceae (*Spirogloea muscicola* and *Mesotaenium endlicherianum*) indicated that stress-resistance GRAS and PYR/PYL/RCAR genes originated or expanded in the Zygnematophyceae–embryophyte ancestor via horizontal gene transfer from soil bacteria (Chapter 29) [74]. Stepwise assembly of fungal-symbiosis gene networks also began in the algal ancestor prior to land colonisation [126]. Among bryophytes, the liverwort *Marchantia polymorpha* exhibits low regulatory redundancy resembling the predicted ancestral land plant [73]. Hornwort placement had remained uncertain among three topologies under site-heterogeneous concatenation [76], until three *Anthoceros* genomes in 2020 placed hornworts sister to mosses plus liverworts and revealed an absence of repeat-dense centromeres and whole-genome duplication [124]. The *Anthoceros angustus* genome likewise supported bryophyte monophyly while showing horizontally transferred bacterial and fungal stress-response genes [125].

### 50.8.2 The Amborella genome

Earlier work in 2013 used the *Amborella trichopoda* genome, representing the most basal extant flowering plant, to infer a whole-genome duplication preceding the ancestral angiosperm alongside extensive mitochondrial horizontal gene transfer from mosses and algae (Chapter 29) [17]. In 2020, the 409-Mb genome of the blue-petal water lily (*Nymphaea colorata*) and 19 water-lily transcriptomes supported Amborellales and Nymphaeales as successive sister lineages to all other extant angiosperms [130]. *N. colorata* also revealed a Nymphaealean whole-genome duplication retaining flowering-transition and flower-development homologues, broad expression of floral ABCE homologues consistent with a broadly active ancestral ABCE model, and floral-scent biosynthetic genes suggesting parallel evolution with mesangiosperms [130].

At macroevolutionary scale, a 2024 tree of nearly 8,000 angiosperm genera (about 60% of genera), built from 353 nuclear genes and calibrated with 200 fossils, recovered high gene-tree conflict and explosive early diversification that produced over 80% of extant angiosperm orders. Steady Mesozoic diversification followed, before a Cenozoic resurgence coincided with cooling temperatures and gene-tree conflict [84]. Outside angiosperms, 2015 phylogenomic analyses of 24 gymnosperm transcriptomes identified three ancient gymnosperm whole-genome duplications (in Pinaceae, cupressophyte conifers and *Welwitschia*) and confirmed that the seed-plant duplication is not shared with ferns [79]. *Gnetum montanum* helped resolve ancestral seed-plant genomic features [127]. Across 141 plant genomes, whole-genome-duplicate gene numbers decreased exponentially with duplication age, whereas tandem and proximal duplications showed no significant decrease over time [82]. Reviews since 2017 note that polyploidy correlates with environmental stress and short-term adaptive potential (Chapters 20, 21, 22) [92], and show that multigene molecular clocks coupled with morphospace disparity can test macroevolutionary hypotheses of whole-genome duplication [131].

### 50.8.3 Evolution of plant sexual systems

A 2014 global compilation recorded 15,600 dioecious angiosperms across 987 genera and 175 families (5–6% of flowering plants), spanning 871 to 5,000 independent origins [137]. A 2017 macroevolutionary synthesis of 2,145 species across 40 genera containing both dioecious and nondioecious species found little evidence that transition rates favour any single direction, inferring instead a mild prevalence of shifts away from both hermaphroditism and dioecy towards intermediate states [132]. Reviews of plant sex chromosomes (Chapter 26) note that many plants carry young sex-linked regions, some too small to detect cytologically, and that these regions accumulate repetitive sequences and undergo genetic degeneration [98].

In garden asparagus (*Asparagus officinalis*), a double-haploid YY genome revealed a Y-specific megabase segment missing from X: deleting this region converts males to females, and losing a single female suppressor converts males to hermaphrodites [133]. Contiguous X and Y assemblies, mutagenesis and single-molecule fluorescence in situ hybridisation confirmed that hemizygosity suppresses recombination between two Y-linked genes, namely SUPPRESSOR OF FEMALE FUNCTION (inhibiting pistil development) and aspTDF1 (promoting anther development) [134]. In diverse poplar species, partial duplicates of the ARR17 orthologue on the Y chromosome generate small RNAs apparently causing male-specific DNA methylation and ARR17 silencing. CRISPR-Cas9 mutations demonstrated that ARR17 acts as a sex switch whose sex-specific regulation remains conserved across the poplar genus despite repeated turnover, including an XY-to-ZW transition [135]. In *Vitis*, phased assemblies implicated candidate sterility genes (VviINP1 and VviYABBY3 [93], or X-linked tapetum and pollen deletions alongside Y-linked APRT3 regulation [94]) and showed that two chimeric hermaphrodite haplotypes originated via independent recombinations predating domestication [95].

## 50.9 Common mistakes

1. Treating polar auxin transport as the sole driver of phyllotaxis. Polar auxin transport regulates organ positioning [1], yet cortical microtubule responses to mechanical stress [22], subepidermal pectin-mediated elasticity increases [47], auxin-independent STM mechanotransduction [25] and AHP6 cytokinin-inhibitory fields [27] all participate in meristem patterning.
2. Generalising *Arabidopsis thaliana* vernalisation directly to all temperate crops. Epigenetic silencing of FLC mediates vernalisation in *A. thaliana* [51, 55], but vernalisation mechanisms differ between *Arabidopsis* and cereals [32].
3. Assuming a single fixed sequence of steps in C4 evolution. Comparative inference across 18 lineages identifies four flexible trajectories shaped by ancestral lineage and non-photosynthetic drivers [39], and individual C4 components can move between species by introgression in *Alloteropsis* [62].
4. Treating dioecy or self-fertilisation uniformly as evolutionary dead ends. Revised sister-clade comparisons across 115 angiosperm pairs link derived dioecy to higher diversification rates [142]; selfing may raise extinction risk, yet transitions to selfing can also drive speciation [144].
5. Assuming plant domestication was always rapid and purely conscious. Archaeological and genomic syntheses indicate that domestication was generally protracted with a prominent role for unconscious selection [99], and coalescent analyses point to extended human impacts before purposeful cultivation [152].

## 50.10 Open questions

### 50.10.1 Why did C4 arise more than sixty times?

Even though C4 photosynthesis requires coordinated anatomical, cellular and biochemical modifications, it evolved independently over 60 times in angiosperms [37, 69] (earlier catalogued at over 45 origins in 19 families [4]). Those origins are sharply clustered: most plant lineages lack the trait altogether, whereas clades such as PACMAD grasses accumulated many [37]. Molecular clocks and fossil isotopes place nearly all origins after 25 Ma under low atmospheric CO2 in hot, dry or saline habitats [69]. Grass origins date as early as 24–35 Ma [4], Chenopodiaceae ages span 11.5–7.9 Ma in *Atriplex* and 21.6–14.5 Ma in Salsoloideae [44], and grasslands became established in the Late Miocene (8–3 Ma) [45]. Foliar measurements across 157 species from the BEP and PACMAD clades suggest an anatomical predisposition: C4 evolvability rises steeply once vascular bundle-sheath tissue exceeds 15%, a threshold met by C3 members of PACMAD only [37]. *Alloteropsis* adds physiological C3–C4 intermediates, reversal to C3 in colder climates [61] and component introgression [62]. Still, models conflict over whether C4 assembles via modular, individually adaptive steps [38] or four flexible trajectories driven by non-photosynthetic traits [39]. Comparative developmental genetics across C4-rich and C4-free clades, paired with experimental assembly of intermediate states, would help identify which predispositions enable repeated C4 origins.

### 50.10.2 How do plant sexual systems switch?

Flowering plants display a wide diversity of sexual systems shaped by ecological and genetic factors [5, 141], and many transitions show strong directionality [140]. Dioecy covers 5–6% of angiosperm species (15,600 species) [137] (earlier estimated at ≈6%, or 14,620 of 240,000, and correlated with monoecy, abiotic pollination and climbing growth [147]). Self-incompatibility occurs in an estimated 39% with frequent, apparently irreversible losses [145], and predominantly selfing taxa represent 10–15% [144]. Studies disagree on directionality: derived dioecy associates with higher diversification in 115 sister-clade pairs [142], a 2,145-species analysis found transitions away from both hermaphroditism and dioecy towards intermediates [132], and dynamic colonisation sieves complicate Baker’s law [139]. Genetically, sex determination operates via two linked Y-genes in garden asparagus [134], a Y-encoded small RNA in persimmon [136] and an ARR17 sex switch in poplar [135]. Sex chromosomes are documented in at least 48 land-plant species [143], alongside young degenerating sex-linked regions [98]; rare recombination between sex-determining loci is probably the chief reason for Y degeneration [146], with rapid turnover across eukaryotes [138]. Coupling population-level ecological studies with phased sex-locus genomics across labile genera could clarify how genetic architecture and ecology govern sexual-system switches.

### 50.10.3 How does domestication differ from natural selection?

Crop domestication is a recent (<12,000 years) evolutionary process [149] representing plant–animal co-evolution [148]. Whether its tempo, genetic architecture and fitness costs differ in kind from natural selection remains unsettled [99, 152, 154]. Archaeological trajectories [157] and genomic syntheses point to a generally protracted process [99, 152] with prominent unconscious selection [99]. Parallel phenotypes frequently recruit orthologous genes or pathways [158]. The underlying variants include cis-regulatory mutations (maize tb1 [159], rice qSH1 [160], tomato fw2.2 [162] and cis-regulatory elements broadly [167]), possible coding changes (rice shattering [161] and maize tga1 [163]), copy-number or transposon alterations [151] and, tentatively, developmental pathways targeted across major crops [150]. Bottom-up population genomics and genotype–phenotype links remain central challenges [153, 166]. Demographic history also leaves a mark, shaping putatively deleterious alleles that may contribute to crop genetic load (Chapter 10) [152, 154]. This load appears in sunflower and Compositae crops [155], and as ~3–4% more deleterious alleles in Asian rice linked by simulations to selfing [156]. Integrating ancient crop genomes with wild–domesticate comparisons across annual, perennial and clonal species would clarify how selection intensity, standing variation and demography distinguish domestication from natural adaptation.

## References

[1] Reinhardt D, Pesce ER, Stieger P, et al. (2003) Regulation of phyllotaxis by polar auxin transport. *Nature* 426:255-260. https://doi.org/10.1038/nature02081

[2] Kuhlemeier C (2007) Phyllotaxis. *Trends in Plant Science* 12:143-150. https://doi.org/10.1016/j.tplants.2007.03.004

[3] Andrés F, Coupland G (2012) The genetic basis of flowering responses to seasonal cues. *Nature Reviews Genetics* 13:627-639. https://doi.org/10.1038/nrg3291

[4] Sage RF (2004) The evolution of C4 photosynthesis. *New Phytologist* 161:341-370. https://doi.org/10.1111/j.1469-8137.2004.00974.x

[5] Barrett SCH (2002) The evolution of plant sexual diversity. *Nature Reviews Genetics* 3:274-284. https://doi.org/10.1038/nrg776

[6] Mitchison GJ (1977) Phyllotaxis and the Fibonacci Series. *Science* 196:270-275. https://doi.org/10.1126/science.196.4287.270

[7] Douady S, Couder Y (1992) Phyllotaxis as a physical self-organized growth process. *Physical Review Letters* 68:2098-2101. https://doi.org/10.1103/physrevlett.68.2098

[8] Fleming AJ, McQueen-Mason S, Mandel T, et al. (1997) Induction of Leaf Primordia by the Cell Wall Protein Expansin. *Science* 276:1415-1418. https://doi.org/10.1126/science.276.5317.1415

[9] Reinhardt D, Mandel T, Kuhlemeier C (2000) Auxin Regulates the Initiation and Radial Position of Plant Lateral Organs. *The Plant Cell* 12:507. https://doi.org/10.2307/3871065

[10] Michaels SD, Amasino RM (1999) FLOWERING LOCUS C Encodes a Novel MADS Domain Protein That Acts as a Repressor of Flowering. *The Plant Cell* 11:949. https://doi.org/10.2307/3870827

[11] Sheldon CC, Burn JE, Perez PP, et al. (1999) The FLF MADS Box Gene: A Repressor of Flowering in Arabidopsis Regulated by Vernalization and Methylation. *The Plant Cell* 11:445. https://doi.org/10.2307/3870872

[12] Johanson U, West J, Lister C, et al. (2000) Molecular Analysis of FRIGIDA , a Major Determinant of Natural Variation in Arabidopsis Flowering Time. *Science* 290:344-347. https://doi.org/10.1126/science.290.5490.344

[13] Rumpho ME, Ku MSB, Cheng SH, et al. (1984) Photosynthetic Characteristics of C3 -C4 Intermediate Flaveria Species. *Plant Physiology* 75:993-996. https://doi.org/10.1104/pp.75.4.993

[15] Rensing SA, Lang D, Zimmer AD, et al. (2008) The Physcomitrella Genome Reveals Evolutionary Insights into the Conquest of Land by Plants. *Science* 319:64-69. https://doi.org/10.1126/science.1150646

[16] The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148

[17] Amborella Genome Project, Albert VA, Barbazuk WB, et al. (2013) The Amborella Genome and the Evolution of Flowering Plants. *Science* 342. https://doi.org/10.1126/science.1241089

[18] Jönsson H, Heisler MG, Shapiro BE, et al. (2006) An auxin-driven polarized transport model for phyllotaxis. *Proceedings of the National Academy of Sciences* 103:1633-1638. https://doi.org/10.1073/pnas.0509839103

[19] Smith RS, Guyomarc'h S, Mandel T, et al. (2006) A plausible model of phyllotaxis. *Proceedings of the National Academy of Sciences* 103:1301-1306. https://doi.org/10.1073/pnas.0510457103

[20] Heisler MG, Ohno C, Das P, et al. (2005) Patterns of Auxin Transport and Gene Expression during Primordium Development Revealed by Live Imaging of the Arabidopsis Inflorescence Meristem. *Current Biology* 15:1899-1911. https://doi.org/10.1016/j.cub.2005.09.052

[21] Bhatia N, Bozorg B, Larsson A, et al. (2016) Auxin Acts through MONOPTEROS to Regulate Plant Cell Polarity and Pattern Phyllotaxis. *Current Biology* 26:3202-3208. https://doi.org/10.1016/j.cub.2016.09.044

[22] Hamant O, Heisler MG, Jönsson H, et al. (2008) Developmental Patterning by Mechanical Signals in Arabidopsis. *Science* 322:1650-1655. https://doi.org/10.1126/science.1165594

[24] Hamant O, Traas J (2010) The mechanics behind plant development. *New Phytologist* 185:369-385. https://doi.org/10.1111/j.1469-8137.2009.03100.x

[25] Landrein B, Kiss A, Sassi M, et al. (2015) Mechanical stress contributes to the expression of the STM homeobox gene in Arabidopsis shoot meristems. *eLife* 4. https://doi.org/10.7554/elife.07811

[26] Vernoux T, Brunoud G, Farcot E, et al. (2011) The auxin signalling network translates dynamic input into robust patterning at the shoot apex. *Molecular Systems Biology* 7. https://doi.org/10.1038/msb.2011.39

[27] Besnard F, Refahi Y, Morin V, et al. (2014) Cytokinin signalling inhibitory fields provide robustness to phyllotaxis. *Nature* 505:417-421. https://doi.org/10.1038/nature12791

[28] Song YH, Shim JS, Kinmonth-Schultz HA, et al. (2015) Photoperiodic Flowering: Time Measurement Mechanisms in Leaves. *Annual Review of Plant Biology* 66:441-464. https://doi.org/10.1146/annurev-arplant-043014-115555

[29] Corbesier L, Vincent C, Jang S, et al. (2007) FT Protein Movement Contributes to Long-Distance Signaling in Floral Induction of Arabidopsis. *Science* 316:1030-1033. https://doi.org/10.1126/science.1141752

[30] Tamaki S, Matsuo S, Wong HL, et al. (2007) Hd3a Protein Is a Mobile Flowering Signal in Rice. *Science* 316:1033-1036. https://doi.org/10.1126/science.1141753

[31] Srikanth A, Schmid M (2011) Regulation of flowering time: all roads lead to Rome. *Cellular and Molecular Life Sciences* 68:2013-2037. https://doi.org/10.1007/s00018-011-0673-y

[32] Kim DH, Doyle MR, Sung S, et al. (2009) Vernalization: Winter and the Timing of Flowering in Plants. *Annual Review of Cell and Developmental Biology* 25:277-299. https://doi.org/10.1146/annurev.cellbio.042308.113411

[33] Wilczek AM, Roe JL, Knapp MC, et al. (2009) Effects of Genetic Perturbation on Seasonal Life History Plasticity. *Science* 323:930-934. https://doi.org/10.1126/science.1165826

[34] Whittaker C, Dean C (2017) The FLC Locus: A Platform for Discoveries in Epigenetics and Adaptation. *Annual Review of Cell and Developmental Biology* 33:555-575. https://doi.org/10.1146/annurev-cellbio-100616-060546

[35] Sage RF, Christin PA, Edwards EJ (2011) The C4 plant lineages of planet Earth. *Journal of Experimental Botany* 62:3155-3169. https://doi.org/10.1093/jxb/err048

[36] Sage RF, Sage TL, Kocacinar F (2012) Photorespiration and the Evolution of C4 Photosynthesis. *Annual Review of Plant Biology* 63:19-47. https://doi.org/10.1146/annurev-arplant-042811-105511

[37] Christin PA, Osborne CP, Chatelet DS, et al. (2013) Anatomical enablers and the evolution of C4 photosynthesis in grasses. *Proceedings of the National Academy of Sciences* 110:1381-1386. https://doi.org/10.1073/pnas.1216777110

[38] Heckmann D, Schulze S, Denton A, et al. (2013) Predicting C4 Photosynthesis Evolution: Modular, Individually Adaptive Steps on a Mount Fuji Fitness Landscape. *Cell* 153:1579-1588. https://doi.org/10.1016/j.cell.2013.04.058

[39] Williams BP, Johnston IG, Covshoff S, et al. (2013) Phenotypic landscape inference reveals multiple evolutionary paths to C4 photosynthesis. *eLife* 2. https://doi.org/10.7554/elife.00961

[40] Bräutigam A, Gowik U (2016) Photorespiration connects C3 and C4 photosynthesis. *Journal of Experimental Botany* 67:2953-2962. https://doi.org/10.1093/jxb/erw056

[42] Gowik U, Bräutigam A, Weber KL, et al. (2011) Evolution of C4 Photosynthesis in the Genus Flaveria : How Many and Which Genes Does It Take to Make C4? *The Plant Cell* 23:2087-2105. https://doi.org/10.1105/tpc.111.086264

[43] Mallmann J, Heckmann D, Bräutigam A, et al. (2014) The role of photorespiration during the evolution of C4 photosynthesis in the genus Flaveria. *eLife* 3. https://doi.org/10.7554/elife.02478

[44] Kadereit G, Borsch T, Weising K, et al. (2003) Phylogeny of Amaranthaceae and Chenopodiaceae and the Evolution of C4 Photosynthesis. *International Journal of Plant Sciences* 164:959-986. https://doi.org/10.1086/378649

[45] Edwards EJ, Osborne CP, Strömberg CAE, et al. (2010) The Origins of C4 Grasslands: Integrating Evolutionary and Ecosystem Science. *Science* 328:587-591. https://doi.org/10.1126/science.1177216

[46] Heisler MG, Hamant O, Krupinski P, et al. (2010) Alignment between PIN1 Polarity and Microtubule Orientation in the Shoot Apical Meristem Reveals a Tight Coupling between Morphogenesis and Auxin Transport. *PLoS Biology* 8:e1000516. https://doi.org/10.1371/journal.pbio.1000516

[47] Peaucelle A, Braybrook SA, Le Guillou L, et al. (2011) Pectin-Induced Changes in Cell Wall Mechanics Underlie Organ Initiation in Arabidopsis. *Current Biology* 21:1720-1726. https://doi.org/10.1016/j.cub.2011.08.057

[48] Galvan-Ampudia CS, Cerutti G, Legrand J, et al. (2020) Temporal integration of auxin information for the regulation of patterning. *eLife* 9. https://doi.org/10.7554/elife.55832

[50] Stoma S, Lucas M, Chopard J, et al. (2008) Flux-Based Transport Enhancement as a Plausible Unifying Mechanism for Auxin Transport in Meristem Development. *PLoS Computational Biology* 4:e1000207. https://doi.org/10.1371/journal.pcbi.1000207

[51] Bastow R, Mylne JS, Lister C, et al. (2004) Vernalization requires epigenetic silencing of FLC by histone methylation. *Nature* 427:164-167. https://doi.org/10.1038/nature02269

[52] Sung S, Amasino RM (2004) Vernalization in Arabidopsis thaliana is mediated by the PHD finger protein VIN3. *Nature* 427:159-164. https://doi.org/10.1038/nature02195

[53] Swiezewski S, Liu F, Magusin A, et al. (2009) Cold-induced silencing by long antisense transcripts of an Arabidopsis Polycomb target. *Nature* 462:799-802. https://doi.org/10.1038/nature08618

[54] Heo JB, Sung S (2011) Vernalization-Mediated Epigenetic Silencing by a Long Intronic Noncoding RNA. *Science* 331:76-79. https://doi.org/10.1126/science.1197349

[55] Angel A, Song J, Dean C, et al. (2011) A Polycomb-based switch underlying quantitative epigenetic memory. *Nature* 476:105-108. https://doi.org/10.1038/nature10241

[56] Yang H, Berry S, Olsson TSG, et al. (2017) Distinct phases of Polycomb silencing to hold epigenetic memory of cold in Arabidopsis. *Science* 357:1142-1145. https://doi.org/10.1126/science.aan1121

[57] Berry S, Hartley M, Olsson TSG, et al. (2015) Local chromatin environment of a Polycomb target gene instructs its own epigenetic inheritance. *eLife* 4. https://doi.org/10.7554/elife.07205

[58] Antoniou-Kourounioti RL, Hepworth J, Heckmann A, et al. (2018) Temperature Sensing Is Distributed throughout the Regulatory Network that Controls FLC Epigenetic Silencing in Vernalization. *Cell Systems* 7:643-655.e9. https://doi.org/10.1016/j.cels.2018.10.011

[59] Christin PA, Salamin N, Muasya AM, et al. (2008) Evolutionary Switch and Genetic Convergence on rbcL following the Evolution of C4 Photosynthesis. *Molecular Biology and Evolution* 25:2361-2368. https://doi.org/10.1093/molbev/msn178

[60] Christin PA, Boxall SF, Gregory R, et al. (2013) Parallel Recruitment of Multiple Genes into C4 Photosynthesis. *Genome Biology and Evolution* 5:2174-2187. https://doi.org/10.1093/gbe/evt168

[61] Lundgren MR, Christin P, Escobar EG, et al. (2016) Evolutionary implications of C3 –C4 intermediates in the grass Alloteropsis semialata. *Plant, Cell & Environment* 39:1874-1885. https://doi.org/10.1111/pce.12665

[62] Dunning LT, Lundgren MR, Moreno-Villena JJ, et al. (2017) Introgression and repeated co-option facilitated the recurrent emergence of C4 photosynthesis among close relatives. *Evolution* 71:1541-1555. https://doi.org/10.1111/evo.13250

[64] Emms DM, Covshoff S, Hibberd JM, et al. (2016) Independent and Parallel Evolution of New Genes by Gene Duplication in Two Origins of C4 Photosynthesis Provides New Insight into the Mechanism of Phloem Loading in C4 Species. *Molecular Biology and Evolution* 33:1796-1806. https://doi.org/10.1093/molbev/msw057

[65] Aubry S, Kelly S, Kümpers BMC, et al. (2014) Deep Evolutionary Comparison of Gene Expression Identifies Parallel Recruitment of Trans-Factors in Two Independent Origins of C4 Photosynthesis. *PLoS Genetics* 10:e1004365. https://doi.org/10.1371/journal.pgen.1004365

[66] Bayer EM, Smith RS, Mandel T, et al. (2009) Integration of transport-based models for phyllotaxis and midvein formation. *Genes & Development* 23:373-384. https://doi.org/10.1101/gad.497009

[69] Sage RF, Monson RK, Ehleringer JR, et al. (2018) Some like it hot: the physiological ecology of C4 plant evolution. *Oecologia* 187:941-966. https://doi.org/10.1007/s00442-018-4191-6

[70] Lundgren MR, Osborne CP, Christin PA (2014) Deconstructing Kranz anatomy to understand C4 evolution. *Journal of Experimental Botany* 65:3357-3369. https://doi.org/10.1093/jxb/eru186

[71] Sedelnikova OV, Hughes TE, Langdale JA (2018) Understanding the Genetic Basis of C4 Kranz Anatomy with a View to Engineering C3 Crops. *Annual Review of Genetics* 52:249-270. https://doi.org/10.1146/annurev-genet-120417-031217

[73] Bowman JL, Kohchi T, Yamato KT, et al. (2017) Insights into Land Plant Evolution Garnered from the Marchantia polymorpha Genome. *Cell* 171:287-304.e15. https://doi.org/10.1016/j.cell.2017.09.030

[74] Cheng S, Xian W, Fu Y, et al. (2019) Genomes of Subaerial Zygnematophyceae Provide Insights into Land Plant Evolution. *Cell* 179:1057-1067.e14. https://doi.org/10.1016/j.cell.2019.10.019

[75] Wickett NJ, Mirarab S, Nguyen N, et al. (2014) Phylotranscriptomic analysis of the origin and early diversification of land plants. *Proceedings of the National Academy of Sciences* 111. https://doi.org/10.1073/pnas.1323926111

[76] Puttick MN, Morris JL, Williams TA, et al. (2018) The Interrelationships of Land Plants and the Nature of the Ancestral Embryophyte. *Current Biology* 28:733-745.e2. https://doi.org/10.1016/j.cub.2018.01.063

[77] One Thousand Plant Transcriptomes Initiative (2019) One thousand plant transcriptomes and the phylogenomics of green plants. *Nature* 574:679-685. https://doi.org/10.1038/s41586-019-1693-2

[78] Jiao Y, Wickett NJ, Ayyampalayam S, et al. (2011) Ancestral polyploidy in seed plants and angiosperms. *Nature* 473:97-100. https://doi.org/10.1038/nature09916

[79] Li Z, Baniaga AE, Sessa EB, et al. (2015) Early genome duplications in conifers and other seed plants. *Science Advances* 1. https://doi.org/10.1126/sciadv.1501084

[81] Nystedt B, Street NR, Wetterbom A, et al. (2013) The Norway spruce genome sequence and conifer genome evolution. *Nature* 497:579-584. https://doi.org/10.1038/nature12211

[82] Qiao X, Li Q, Yin H, et al. (2019) Gene duplication and evolution in recurring polyploidization–diploidization cycles in plants. *Genome Biology* 20. https://doi.org/10.1186/s13059-019-1650-2

[83] Bowles AMC, Bechtold U, Paps J (2020) The Origin of Land Plants Is Rooted in Two Bursts of Genomic Novelty. *Current Biology* 30:530-536.e2. https://doi.org/10.1016/j.cub.2019.11.090

[84] Zuntini AR, Carruthers T, Maurin O, et al. (2024) Phylogenomics and the rise of the angiosperms. *Nature* 629:843-850. https://doi.org/10.1038/s41586-024-07324-0

[86] Fasoli M, Dal Santo S, Zenoni S, et al. (2012) The Grapevine Expression Atlas Reveals a Deep Transcriptome Shift Driving the Entire Plant into a Maturation Program. *The Plant Cell* 24:3489-3505. https://doi.org/10.1105/tpc.112.100230

[87] Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10. https://doi.org/10.1093/hr/uhad061

[88] Cochetel N, Minio A, Guarracino A, et al. (2023) A super-pangenome of the North American wild grape species. *Genome Biology* 24. https://doi.org/10.1186/s13059-023-03133-2

[89] Liu Z, Wang N, Su Y, et al. (2024) Grapevine pangenome facilitates trait genetics and genomic breeding. *Nature Genetics* 56:2804-2814. https://doi.org/10.1038/s41588-024-01967-5

[90] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-27487-y

[91] Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655

[92] Van de Peer Y, Mizrachi E, Marchal K (2017) The evolutionary significance of polyploidy. *Nature Reviews Genetics* 18:411-424. https://doi.org/10.1038/nrg.2017.26

[93] Massonnet M, Cochetel N, Minio A, et al. (2020) The genetic basis of sex determination in grapes. *Nature Communications* 11. https://doi.org/10.1038/s41467-020-16700-z

[94] Badouin H, Velt A, Gindraud F, et al. (2020) The wild grape genome sequence provides insights into the transition from dioecy to hermaphroditism during grape domestication. *Genome Biology* 21. https://doi.org/10.1186/s13059-020-02131-y

[95] Zou C, Massonnet M, Minio A, et al. (2021) Multiple independent recombinations led to hermaphroditism in grapevine. *Proceedings of the National Academy of Sciences* 118. https://doi.org/10.1073/pnas.2023548118

[96] Picq S, Santoni S, Lacombe T, et al. (2014) A small XY chromosomal region explains sex determination in wild dioecious V. vinifera and the reversal to hermaphroditism in domesticated grapevines. *BMC Plant Biology* 14. https://doi.org/10.1186/s12870-014-0229-z

[97] Fechter I, Hausmann L, Daum M, et al. (2012) Candidate genes within a 143 kb region of the flower sex locus in Vitis. *Molecular Genetics and Genomics* 287:247-259. https://doi.org/10.1007/s00438-012-0674-z

[98] Charlesworth D (2016) Plant Sex Chromosomes. *Annual Review of Plant Biology* 67:397-420. https://doi.org/10.1146/annurev-arplant-043015-111911

[99] Purugganan MD (2019) Evolutionary Insights into the Nature of Plant Domestication. *Current Biology* 29:R705-R714. https://doi.org/10.1016/j.cub.2019.05.053

[100] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8

[104] Zhou Y, Zhang Z, Bao Z, et al. (2022) Graph pangenome captures missing heritability and empowers tomato breeding. *Nature* 606:527-534. https://doi.org/10.1038/s41586-022-04808-9

[105] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021

[106] Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942

[107] Goodstein DM, Shu S, Howson R, et al. (2012) Phytozome: a comparative platform for green plant genomics. *Nucleic Acids Research* 40:D1178-D1186. https://doi.org/10.1093/nar/gkr944

[108] Cheng C, Krishnakumar V, Chan AP, et al. (2017) Araport11: a complete reannotation of the Arabidopsis thaliana reference genome. *The Plant Journal* 89:789-804. https://doi.org/10.1111/tpj.13415

[109] Alonso-Blanco C, Andrade J, Becker C, et al. (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063

[110] Lamesch P, Berardini TZ, Li D, et al. (2012) The Arabidopsis Information Resource (TAIR): improved gene annotation and new tools. *Nucleic Acids Research* 40:D1202-D1210. https://doi.org/10.1093/nar/gkr1090

[112] Wang Y, Tang H, DeBarry JD, et al. (2012) MCScanX: a toolkit for detection and evolutionary analysis of gene synteny and collinearity. *Nucleic Acids Research* 40:e49. https://doi.org/10.1093/nar/gkr1293

[113] Sun P, Jiao B, Yang Y, et al. (2022) WGDI: A user-friendly toolkit for evolutionary analyses of whole-genome duplications and ancestral karyotypes. *Molecular Plant* 15:1841-1851. https://doi.org/10.1016/j.molp.2022.10.018

[114] Zwaenepoel A, Van de Peer Y (2019) wgd—simple command line tools for the analysis of ancient whole-genome duplications. *Bioinformatics* 35:2153-2155. https://doi.org/10.1093/bioinformatics/bty915

[115] Minh BQ, Schmidt HA, Chernomor O, et al. (2020) IQ-TREE 2: New Models and Efficient Methods for Phylogenetic Inference in the Genomic Era. *Molecular Biology and Evolution* 37:1530-1534. https://doi.org/10.1093/molbev/msaa015

[116] Katoh K, Standley DM (2013) MAFFT Multiple Sequence Alignment Software Version 7: Improvements in Performance and Usability. *Molecular Biology and Evolution* 30:772-780. https://doi.org/10.1093/molbev/mst010

[117] Stamatakis A (2014) RAxML version 8: a tool for phylogenetic analysis and post-analysis of large phylogenies. *Bioinformatics* 30:1312-1313. https://doi.org/10.1093/bioinformatics/btu033

[118] Michaels SD, He Y, Scortecci KC, et al. (2003) Attenuation of FLOWERING LOCUS C activity as a mechanism for the evolution of summer-annual flowering behavior in Arabidopsis. *Proceedings of the National Academy of Sciences* 100:10102-10107. https://doi.org/10.1073/pnas.1531467100

[119] Li P, Filiault D, Box MS, et al. (2014) Multiple FLC haplotypes defined by independent cis -regulatory variation underpin life history diversity in Arabidopsis thaliana. *Genes & Development* 28:1635-1640. https://doi.org/10.1101/gad.245993.114

[120] Duncan S, Holm S, Questa J, et al. (2015) Seasonal shift in timing of vernalization as an adaptation to extreme winter. *eLife* 4. https://doi.org/10.7554/elife.06620

[121] Shindo C, Aranzana MJ, Lister C, et al. (2005) Role of FRIGIDA and FLOWERING LOCUS C in Determining Variation in Flowering Time of Arabidopsis. *Plant Physiology* 138:1163-1173. https://doi.org/10.1104/pp.105.061309

[122] Lempe J, Balasubramanian S, Sureshkumar S, et al. (2005) Diversity of Flowering Responses in Wild Arabidopsis thaliana Strains. *PLoS Genetics* 1:e6. https://doi.org/10.1371/journal.pgen.0010006

[123] Wang Y, Bräutigam A, Weber APM, et al. (2014) Three distinct biochemical subtypes of C4 photosynthesis? A modelling analysis. *Journal of Experimental Botany* 65:3567-3578. https://doi.org/10.1093/jxb/eru058

[124] Li FW, Nishiyama T, Waller M, et al. (2020) Anthoceros genomes illuminate the origin of land plants and the unique biology of hornworts. *Nature Plants* 6:259-272. https://doi.org/10.1038/s41477-020-0618-2

[125] Zhang J, Fu XX, Li RQ, et al. (2020) The hornwort genome and early land plant evolution. *Nature Plants* 6:107-118. https://doi.org/10.1038/s41477-019-0588-4

[126] Delaux PM, Radhakrishnan GV, Jayaraman D, et al. (2015) Algal ancestor of land plants was preadapted for symbiosis. *Proceedings of the National Academy of Sciences* 112:13390-13395. https://doi.org/10.1073/pnas.1515426112

[127] Wan T, Liu ZM, Li LF, et al. (2018) A genome for gnetophytes and early evolution of seed plants. *Nature Plants* 4:82-89. https://doi.org/10.1038/s41477-017-0097-2

[130] Zhang L, Chen F, Zhang X, et al. (2020) The water lily genome and the early evolution of flowering plants. *Nature* 577:79-84. https://doi.org/10.1038/s41586-019-1852-5

[131] Clark JW, Donoghue PCJ (2018) Whole-Genome Duplication and Plant Macroevolution. *Trends in Plant Science* 23:933-945. https://doi.org/10.1016/j.tplants.2018.07.006

[132] Goldberg EE, Otto SP, Vamosi JC, et al. (2017) Macroevolutionary synthesis of flowering plant sexual systems. *Evolution* 71:898-912. https://doi.org/10.1111/evo.13181

[133] Harkess A, Zhou J, Xu C, et al. (2017) The asparagus genome sheds light on the origin and evolution of a young Y chromosome. *Nature Communications* 8. https://doi.org/10.1038/s41467-017-01064-8

[134] Harkess A, Huang K, van der Hulst R, et al. (2020) Sex Determination by Two Y-Linked Genes in Garden Asparagus. *The Plant Cell* 32:1790-1796. https://doi.org/10.1105/tpc.19.00859

[135] Müller NA, Kersten B, Leite Montalvão AP, et al. (2020) A single gene underlies the dynamic evolution of poplar sex determination. *Nature Plants* 6:630-637. https://doi.org/10.1038/s41477-020-0672-9

[136] Akagi T, Henry IM, Tao R, et al. (2014) A Y-chromosome–encoded small RNA acts as a sex determinant in persimmons. *Science* 346:646-650. https://doi.org/10.1126/science.1257225

[137] Renner SS (2014) The relative and absolute frequencies of angiosperm sexual systems: Dioecy, monoecy, gynodioecy, and an updated online database. *American Journal of Botany* 101:1588-1596. https://doi.org/10.3732/ajb.1400196

[138] Bachtrog D, Mank JE, Peichel CL, et al. (2014) Sex Determination: Why So Many Ways of Doing It? *PLoS Biology* 12:e1001899. https://doi.org/10.1371/journal.pbio.1001899

[139] Pannell JR (2015) Evolution of the mating system in colonizing plants. *Molecular Ecology* 24:2018-2037. https://doi.org/10.1111/mec.13087

[140] Barrett SCH (2013) The evolution of plant reproductive systems: how often are transitions irreversible? *Proceedings of the Royal Society B: Biological Sciences* 280:20130913. https://doi.org/10.1098/rspb.2013.0913

[141] Charlesworth D (2006) Evolution of Plant Breeding Systems. *Current Biology* 16:R726-R735. https://doi.org/10.1016/j.cub.2006.07.068

[142] Käfer J, de Boer HJ, Mousset S, et al. (2014) Dioecy is associated with higher diversification rates in flowering plants. *Journal of Evolutionary Biology* 27:1478-1490. https://doi.org/10.1111/jeb.12385

[143] Ming R, Bendahmane A, Renner SS (2011) Sex Chromosomes in Land Plants. *Annual Review of Plant Biology* 62:485-514. https://doi.org/10.1146/annurev-arplant-042110-103914

[144] Wright SI, Kalisz S, Slotte T (2013) Evolutionary consequences of self-fertilization in plants. *Proceedings of the Royal Society B: Biological Sciences* 280:20130133. https://doi.org/10.1098/rspb.2013.0133

[145] Igic B, Lande R, Kohn JR (2008) Loss of Self‐Incompatibility and Its Evolutionary Consequences. *International Journal of Plant Sciences* 169:93-104. https://doi.org/10.1086/523362

[146] Charlesworth D (2002) Plant sex determination and sex chromosomes. *Heredity* 88:94-101. https://doi.org/10.1038/sj.hdy.6800016

[147] Renner SS, Ricklefs RE (1995) D ioecy and its correlates in the flowering plants. *American Journal of Botany* 82:596-606. https://doi.org/10.1002/j.1537-2197.1995.tb11504.x

[148] Purugganan MD, Fuller DQ (2009) The nature of selection during plant domestication. *Nature* 457:843-848. https://doi.org/10.1038/nature07895

[149] Meyer RS, Purugganan MD (2013) Evolution of crop species: genetics of domestication and diversification. *Nature Reviews Genetics* 14:840-852. https://doi.org/10.1038/nrg3605

[150] Doebley JF, Gaut BS, Smith BD (2006) The Molecular Genetics of Crop Domestication. *Cell* 127:1309-1321. https://doi.org/10.1016/j.cell.2006.12.006

[151] Olsen KM, Wendel JF (2013) A Bountiful Harvest: Genomic Insights into Crop Domestication Phenotypes. *Annual Review of Plant Biology* 64:47-70. https://doi.org/10.1146/annurev-arplant-050312-120048

[152] Gaut BS, Seymour DK, Liu Q, et al. (2018) Demography and its effects on genomic variation in crop domestication. *Nature Plants* 4:512-520. https://doi.org/10.1038/s41477-018-0210-1

[153] Hufford MB, Berny Mier y Teran JC, Gepts P (2019) Crop Biodiversity: An Unfinished Magnum Opus of Nature. *Annual Review of Plant Biology* 70:727-751. https://doi.org/10.1146/annurev-arplant-042817-040240

[154] Moyers BT, Morrell PL, McKay JK (2018) Genetic Costs of Domestication and Improvement. *Journal of Heredity* 109:103-116. https://doi.org/10.1093/jhered/esx069

[155] Renaut S, Rieseberg LH (2015) The Accumulation of Deleterious Mutations as a Consequence of Domestication and Improvement in Sunflowers and Other Compositae Crops. *Molecular Biology and Evolution* 32:2273-2283. https://doi.org/10.1093/molbev/msv106

[156] Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution* msw296. https://doi.org/10.1093/molbev/msw296

[157] Fuller DQ, Denham T, Arroyo-Kalin M, et al. (2014) Convergent evolution and parallelism in plant domestication revealed by an expanding archaeological record. *Proceedings of the National Academy of Sciences* 111:6147-6152. https://doi.org/10.1073/pnas.1308937110

[158] Lenser T, Theißen G (2013) Molecular mechanisms involved in convergent crop domestication. *Trends in Plant Science* 18:704-714. https://doi.org/10.1016/j.tplants.2013.08.007

[159] Doebley J, Stec A, Hubbard L (1997) The evolution of apical dominance in maize. *Nature* 386:485-488. https://doi.org/10.1038/386485a0

[160] Konishi S, Izawa T, Lin SY, et al. (2006) An SNP Caused Loss of Seed Shattering During Rice Domestication. *Science* 312:1392-1396. https://doi.org/10.1126/science.1126410

[161] Li C, Zhou A, Sang T (2006) Rice Domestication by Reducing Shattering. *Science* 311:1936-1939. https://doi.org/10.1126/science.1123604

[162] Frary A, Nesbitt TC, Frary A, et al. (2000) fw2.2 : A Quantitative Trait Locus Key to the Evolution of Tomato Fruit Size. *Science* 289:85-88. https://doi.org/10.1126/science.289.5476.85

[163] Wang H, Nussbaum-Wagler T, Li B, et al. (2005) The origin of the naked grains of maize. *Nature* 436:714-719. https://doi.org/10.1038/nature03863

[166] Ross-Ibarra J, Morrell PL, Gaut BS (2007) Plant domestication, a unique opportunity to identify the genetic basis of adaptation. *Proceedings of the National Academy of Sciences* 104:8641-8648. https://doi.org/10.1073/pnas.0700643104

[167] Swinnen G, Goossens A, Pauwels L (2016) Lessons from Domestication: Targeting Cis-Regulatory Elements for Crop Improvement. *Trends in Plant Science* 21:506-515. https://doi.org/10.1016/j.tplants.2016.01.014
