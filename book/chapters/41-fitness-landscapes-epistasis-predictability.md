# Chapter 41. Fitness landscapes, epistasis and the predictability of evolution

**Status: Sign epistasis restricts accessible mutational paths: Partly verified. Direct trajectories in small combinatorial enzyme and protein landscapes confirm this constraint, yet indirect paths can bypass traps in higher-dimensional or multi-peak systems, and sign epistasis was rare in one genome-wide bacterial study (modern evidence [3, 8, 9, 10, 18]). Diminishing-returns epistasis shapes adaptive trajectories: Verified. Direct experiments in bacteria and yeast show smaller fitness benefits on fitter genetic backgrounds and decelerating adaptation, though individual mutations and environmental shifts can alter specific interactions (modern evidence [10, 11, 12, 13, 19]). Repeatability of adaptation: Partly verified. Phenotypic convergence and gene reuse recur across microbial experiments and several natural and domesticated lineages, yet replicate outcomes span a continuum from parallel to non-parallel alongside historical contingency, environmental heterogeneity, gene flow, clonal interference and polygenic redundancy (modern evidence [21, 22, 29, 30, 31, 32, 36, 66, 67, 68, 69]).**

## 41.1 Statement and history

### 41.1.1 Statement of the theory

A fitness landscape defines the genotype-to-fitness map [6], projecting nucleotide sequence space at the molecular level onto organismal reproductive success [7]. In adaptive-walk theory, genotypes occupy a network of single-mutant neighbours with assigned fitnesses, and adaptation proceeds via fitter neighbours towards local or global optima [1]. Epistasis refers to non-additive interactions among mutations that affect fitness [8]. Topographic complexity arises only from such interactions [7]. Experimental reconstructions of small mutation sets prompted formal theoretical work on evolutionary predictability [6], while analysis of a β-lactamase allele concluded that biophysical pleiotropy may constrain much protein evolution [3]. These concepts connect sequence space directly to Chapters 13 and 31.

### 41.1.2 History and key papers

The fitness landscape long remained mainly a metaphor because little was known about its structure (see Chapter 14) [6]. In 1987, adaptive-walk theory analysed local optima and walk lengths on uncorrelated and correlated landscapes, identifying two complexity limits: attainable optima approach ensemble mean properties, and at a fixed mutation rate selection can fail to reach connected optima [1]. A 2005 review traced the rapid growth of adaptation theory to experimental evidence that morphological evolution sometimes involves a modest number of genetic changes, several carrying large phenotypic or fitness effects [2].

Reconstructing unseen intermediates in the laboratory soon let geneticists ask why evolution followed particular paths [4]. In 2005, six amino acids governing coenzyme use in isopropylmalate dehydrogenase showed additive effects on enzyme function, with epistasis confined to fitness and nicotinamide adenine dinucleotide (NAD) use sitting at a global optimum [5]. A year later, in 2006, a β-lactamase allele bearing five point mutations that jointly raised bacterial resistance to a clinically important antibiotic by a factor of ~100,000 proved to have 102 of its 120 mutational trajectories inaccessible to Darwinian selection [3]. By 2014, combinatorial reconstructions of this kind were motivating theoretical studies of evolutionary predictability, and a review weighed the prospects for more realistic landscape models [6].

## 41.2 What the theory predicts

### 41.2.1 Sign epistasis restricts the accessible mutational paths

Under sign epistasis, the sign of a mutation’s fitness effect flips with its genetic background [8]. That background dependence can constrain both the type and the order of selected mutations, making adaptive paths contingent on the first random substitution [8]. In a five-mutation β-lactamase allele, four substitutions failed to raise drug resistance in certain combinations, rendering 102 of 120 trajectories inaccessible to Darwinian selection and leaving many of the remaining routes with negligible probabilities of realisation [3].

Generalising pairwise epistasis to arbitrary mutation subsets uncovered substantial higher-order epistasis in almost every published landscape examined [7]. Even so, blocked direct routes need not trap a population. On a multi-peak landscape built from seven trimethoprim-resistance mutations in dihydrofolate reductase, epistasis cut off direct trajectories while opening indirect paths of adaptive gain followed by subsequent loss or change, raising peak accessibility and delaying commitment to genotypic fate [9].

![Figure 41.1](../figures/ch41/fig41_1_sign_epistasis_paths.png)

**Figure 41.1. Accessible and inaccessible mutational paths under sign epistasis.** Panel (a) contrasts direct mutational paths on an additive landscape with the five-mutation β-lactamase landscape in which 102 of 120 trajectories are inaccessible to Darwinian selection. Panel (b) illustrates how indirect paths involving adaptive gain and subsequent loss of mutations can bypass blocked direct trajectories on seven-site dihydrofolate reductase and four-site protein GB1 landscapes. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py).
Data source: [3, 9, 18]; [NEEDS SOURCE: public dataset for this panel].

### 41.2.2 Diminishing-returns epistasis shapes adaptive trajectories

Beneficial mutations often bring smaller gains as a genome gets fitter. Among the first five beneficial mutations fixed in an *Escherichia coli* population, epistasis grew more negative as expected combined benefits rose, tending towards diminishing returns and backing models of decelerating adaptation [10]. A bacterium engineered with a novel metabolic pathway showed the same pattern: proportional selective benefits declined on fitter backgrounds at three of four loci, matching a benefit-cost model [11].

Starting fitness consequently predicts the pace of adaptation. Yeast lines founded from distinct single genotypes adapted faster when they began at lower fitness and converged on similar final fitness [12]. Along a single adaptive trajectory in *E. coli*, declining adaptability likewise reflected smaller gains from new beneficial mutations on fitter backgrounds, without greater similarity among those mutations, supporting global epistasis and predictable phenotypic trajectories [13]. A statistical model that maps simple mutational contributions onto an unobserved trait, and then nonlinearly onto the measured trait, fitted three proteins closely [14].

![Figure 41.2](../figures/ch41/fig41_2_diminishing_returns_epistasis.png)

**Figure 41.2. Diminishing-returns epistasis across genetic backgrounds.** Panel (a) plots the selective benefit of introduced beneficial mutations against background fitness, showing declining proportional benefits on fitter backgrounds in *Escherichia coli* and in a bacterium carrying an engineered metabolic pathway. Panel (b) compares fitness gains across replicate yeast populations founded from distinct initial genotypes, showing faster adaptation from lower-fitness starting backgrounds. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py).
Data source: [10, 11, 12, 13]; [NEEDS SOURCE: public dataset for this panel].

### 41.2.3 Repeatability rises with selection strength and mutation supply

Population-genetic theory generally expects stronger selection and a larger mutation supply to raise genetic repeatability [NEEDS SOURCE: theoretical derivation linking selection strength and mutation supply to genetic repeatability]. Analytical models identify several potential drivers of parallel evolution, though experimental tests are still needed [21]. Even under uniform laboratory conditions, stochastic forces push back. Across 40 replicate *Saccharomyces cerevisiae* populations grown in rich medium for 1,000 generations, deterministic selection favoured parallel solutions while hitchhiking and clonal interference injected stochastic variation [29].

Across natural populations, published studies yield mean gene-reuse probabilities of 0.32 in mapping studies and 0.55 in candidate-gene studies, falling from about 0.8 to between 0.1 and 0.4 as common-ancestor age grows, with higher rates for parallelism than for convergence [22]. A catalogue of 1008 phenotype-altering alleles across animals, plants and yeasts documents more than 100 hotspots of repeated de novo mutations at orthologous loci [23]. One emerging hypothesis holds that reused targets minimise pleiotropy while maximising adaptation [24].

## 41.3 Evidence for

### 41.3.1 Combinatorial landscapes of small sets of mutations

Constructing unseen intermediates in the laboratory gave evolutionary biology its first direct look at empirical landscapes [4]. Across six amino acids governing coenzyme preference in isopropylmalate dehydrogenase, each residue contributed additively to enzyme function, confining epistasis to fitness; the genotype-phenotype-fitness map shows that NAD use forms a global optimum [5]. The five-mutation β-lactamase allele behaved very differently. Four of its five substitutions failed to raise drug resistance in certain combinations, sealing off 102 of 120 trajectories [3].

Assaying every single point mutant across a nine-amino-acid segment of yeast Hsp90 yielded fitness effects closely aligned with a nearly neutral model (see Chapter 4) [15]. Quantifying all single mutations and all pairwise double mutations across the IgG-binding domain of protein G (GB1) revealed that significant negative epistasis outpaced significant positive epistasis and occurred predominantly between destabilising substitutions, while many deleterious mutations turned beneficial in at least one alternative genetic background [49]. Drawing on such datasets, a review separated specific physical epistasis from nonspecific epistasis arising through nonlinear mapping [16].

### 41.3.2 Replicated experimental populations converge on the same genes

Experimental evolution makes convergence directly quantifiable because the exact fraction of converging replicates is known [31]. Across 264 complete genomes sampled from 12 *Escherichia coli* populations over 50,000 generations, lines that retained the ancestral mutation rate supported a model in which most fixed mutations are beneficial, with that proportion declining as fitness climbs and nonsynonymous, intergenic, insertion and deletion mutations overrepresented relative to mutation-accumulation lines [28].

Replicated populations of yeast and pseudomonads show parallel genetic shifts as well. Over 1,000 generations, 40 *Saccharomyces cerevisiae* populations repeatedly fixed beneficial mutations accompanied by hitchhiking cohorts [29]. Across ~10,000 generations in three environments, 205 *S. cerevisiae* populations (124 haploid and 81 diploid) paired declining adaptability with widespread genetic parallelism [30]. Across five environments, 15 *Pseudomonas fluorescens* populations accumulated repeated changes at the phenotypic, gene and nucleotide levels, with parallelism strongest within shared environments and in a spatially structured, multiresource setting [21].

### 41.3.3 Convergent lactase persistence variants in humans

In nine Finnish families and 236 individuals from four populations, C/T-13910 roughly 14 kb upstream of *LCT* associated completely with biochemically verified hypolactasia, whereas G/A-22018 matched 229 of the 236 cases [38]. Independent regulatory variants arose in Africa. Among 470 Tanzanians, Kenyans and Sudanese, G/C-14010, T/G-13915 and C/G-13907 boosted *LCT* transcription in vitro on haplotypes distinct from both European C/T-13910 and one another, with C-14010 homozygosity extending >2.0 Mb, matching a selective sweep within the past ~7,000 years (see Chapter 9) [37].

Sequencing 819 Africans across 63 populations alongside 154 non-Africans confirmed lactase-persistence associations for C-14010, G-13907 and G-13915 in *MCM6* intron 13, identified G-12962 and T-956, and detected signatures of recent positive selection in eastern Africans and central African Fulani [39]. Five variants are now known, monogenic in Eurasia and mostly polygenic in Africa, yet their geographic frequencies still pose puzzles [40]. Even the selective driver in Europe has been re-evaluated: analyses indicate that famine and pathogen proxies account for prehistoric selection better than the extent of milk exploitation [41].

## 41.4 Evidence against, and difficulties

### 41.4.1 Contingency in the citrate-use innovation of a long-term experiment

Across 12 *Escherichia coli* populations, none evolved aerobic citrate utilisation (Cit⁺) for >30,000 generations until one lineage did so by 31,500 generations [32]. Replay assays uncovered the genetic prerequisite. Screening 8.4 × 10¹² ancestral cells and 9 × 10¹² cells from 60 clones drawn from the first 15,000 generations yielded no Cit⁺ mutants, whereas later clones evolved Cit⁺ far more readily, pointing to potentiation by 20,000 generations [32].

At least three clades coexisted for >10,000 generations before a tandem duplication captured an aerobically expressed promoter for a silent citrate transporter [33]. Earlier background changes shaped the path as well. An early *gltA* substitution elevated citrate synthase activity and helped preserve rudimentary Cit⁺ growth, then turned deleterious until subsequent *gltA* mutations reduced activity again [35]. Recapitulation experiments exposed a further barrier: a slight benefit on the ancestral background was suppressed by clonal competition and an anti-potentiated background, making Cit⁺ probable only after restoring mutations arrived and adaptation slowed [34]. Across >65,000 generations, traits mixed convergence with divergence, with the capacity to diverge on one timescale and converge on another [31].

![Figure 41.5](../figures/ch41/fig41_5_contingency_replay_citrate_innovation.png)

**Figure 41.5. Evolutionary contingency: historical replay and the citrate-use innovation.** (a) In the long-term *Escherichia coli* evolution experiment, started from a single frozen ancestral clone and grown in glucose-limited medium containing abundant citrate, 11 of the 12 replicate populations remained unable to import citrate aerobically (Cit−), whereas the Ara−3 population evolved aerobic citrate utilisation (Cit+) by about 31,500 generations [32]. The innovation is drawn as a three-step sequence: earlier background mutations that created a permissive genetic context (potentiation, by about 20,000 generations) [32, 35], a tandem duplication that captured an aerobically expressed promoter for the silent *citT* transporter (actualization, about 31,500 generations) [33], and later mutations that strengthened Cit+ growth (refinement) [35]. (b) Replay experiments from frozen samples of the Ara−3 lineage found no Cit+ mutants among clones from the first 15,000 generations, whereas later, potentiated clones showed a greater tendency to evolve Cit+ [32], illustrating how rare earlier mutations can reshape the accessible mutational neighbourhood [36]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [32, 33, 35, 36].

### 41.4.2 Landscapes are sampled only locally

Empirical landscapes probe only tiny patches of sequence space. Most are built either from every combination of a small mutation set observed in phylogenies or experiments [6], or from single mutants, double mutants and two-amino-acid subgraphs clustered around wild-type sequences [18]. Real protein sequence space is vastly higher in dimension (20 to the power of L across L sites) and permits higher-order interactions among more than two positions [18]. Across all 20⁴ = 160,000 four-site variants of protein GB1, reciprocal sign epistasis cut off many direct paths, yet indirect routes combining gain and loss bypassed those traps [18].

Fluorescence measurements on tens of thousands of *Aequorea victoria* green fluorescent protein (avGFP) derivatives exposed a narrow peak: 3/4 of single mutants dimmed fluorescence and half of four-mutation derivatives lost fluorescence completely, while a model of orthologous sequence divergence predicted the extent of epistasis observed in the data [48]. Methodological limits persist. One review catalogues methodological issues in landscape reconstruction [6], and another traces how landscape models are gradually being integrated into an applicable statistical framework [17].

![Figure 41.3](../figures/ch41/published/wu2016_fig1.jpg)

**Figure 41.3.** Direct paths of adaptation are constrained by pairwise epistasis in the four-site protein GB1 fitness landscape. (A) Example subgraph connecting wild-type VDGV to the quadruple mutant WLFA and all intermediates, with bold arrows marking the single accessible direct path. (B) Number of accessible direct paths across subgraphs. (C) Prevalence of magnitude, sign and reciprocal sign epistasis across sequence-space neighbourhoods. Reproduced unchanged from Wu NC, Dai L, Olson CA, Lloyd-Smith JO, Sun R (2016) Adaptation in protein fitness landscapes is facilitated by indirect paths. *eLife* 5:e16965. https://doi.org/10.7554/eLife.16965 (Figure 1; PMC4985287). Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

### 41.4.3 Landscapes change with the environment

Epistatic interactions can change across environments [19]. All 32 (= 2⁵) combinations of the first five beneficial mutations fixed in an *Escherichia coli* population formed a smooth, single-peak diminishing-returns landscape in their native selection medium [19]. Tested in two alternative environments chosen from 1,920 screened conditions, diminishing returns persisted overall, yet several mutations became deleterious on specific backgrounds through shifting epistatic interactions, distinct from consistent pleiotropy [19].

Models built from millions of random *Saccharomyces cerevisiae* promoters indicate that conflicting expression objectives across environments constrain expression adaptation [59]. Wild populations show comparable sensitivity to local conditions. Across 16 lake-stream threespine stickleback pairs, less parallel environmental contrasts corresponded to less parallel morphological divergence and less parallel likely genomic targets of selection [66]. In *Timema* stick insects, one morph fitted negative frequency-dependent selection, while frequencies of other morphs remained unpredictable amid multiple selective factors and environmental uncertainty [67].

## 41.5 Status and reasoning

### 41.5.1 Status label and its reasons

That sign epistasis restricts accessible paths is **Partly verified**. Studies of β-lactamase [3], dihydrofolate reductase [9] and GB1 [18] document blocked or restricted direct paths, and early substitutions steered evolution down alternative pathways in TEM-1 β-lactamase [8]. Against that, indirect paths bypassed traps in GB1 [18] and raised peak accessibility in dihydrofolate reductase [9], while sign epistasis proved rare in one *Escherichia coli* population [10].

Diminishing-returns epistasis is **Verified** in laboratory microbes. Direct experiments in *E. coli* [10, 13, 19], a pathway-engineered bacterium [11] and yeast [12] consistently report smaller benefits on fitter backgrounds or faster adaptation from lower starting fitness, with known exceptions [10, 19].

Repeatability is **Partly verified**. Microbial experiments [21, 30], human lactase persistence [37], sticklebacks [62, 63], killifish with partly shared variants [64], conifers [65], cereals [45] and gene-reuse estimates [22] all record convergence or parallelism. Pulling in the opposite direction, contingency [32, 34], hitchhiking [29], environmental variation and gene flow [66], and polygenic redundancy [69, 70] reduce parallelism, and syntheses report mixtures of convergence and divergence [31, 36] arranged along a (non)parallel continuum [68].

### 41.5.2 What would change the verdict

Current empirical landscapes sample small combinatorial mutation sets [6] or single-protein neighbourhoods [18], while quantitative forecasting frameworks rest chiefly on microbial, viral, cancer and immune-repertoire clade dynamics [20]. Syntheses of replaying life’s tape and of (non)parallel evolution stress that convergent patterns coexist with wide variation in mechanisms, forms and repeatability [36, 68]. Three lines of work would test these verdicts. Measuring higher-dimensional, multi-gene fitness landscapes across fluctuating environments could clarify whether sign epistasis broadly constrains whole-organism adaptation or is routinely bypassed along indirect paths. Running direct experimental tests of diminishing-returns epistasis in sexual, multicellular and natural populations would test whether its Verified rating holds beyond clonal microbes. Quantifying replicate evolutionary trajectories across ecological gradients and polygenic architectures would show where natural adaptation stays predictable and where contingency dominates.

## 41.6 Plants, crops and grapevine

### 41.6.1 Convergence of domestication-syndrome genes in crops

Beginning 10,000 years ago, ancient peoples domesticated major crops including rice, wheat and maize by 4,000 years ago, with early gene lists tentatively pointing to diverse developmental pathways as targets [42]. Because domestication unfolded recently (<12,000 years ago) under selection documented by archaeological and historical records, crops provide a strong evolutionary model; mapping, association and resequencing studies repeatedly uncover parallel mutations in the same pathways and proteins [43]. Molecular analyses show that convergent domestication traits often involve orthologous genes or pathways, aiding the nomination of candidate genes in new crops [44]. No empirical fitness-landscape or parallel-domestication study in grapevine was located.

### 41.6.2 Parallel domestication loci in cereals

Loss of seed shattering was central to cereal domestication [45, 46]. In sorghum, *Shattering1* (*Sh1*) carries three haplotypes, comprising regulatory variants, a 2.2-kb deletion and an intron 4 GT-to-GG splice variant, pointing to three independent origins; parallel signals at rice *OsSh1* and maize *ZmSh1-1* and *ZmSh1-5.1*+*ZmSh1-5.2* indicate parallel selection across sorghum, rice and maize [45].

In rice, a 5′ regulatory SNP in *qSH1* prevented abscission-layer formation, eliminating shattering and associating with the trait among *japonica* rice as an apparent target of artificial selection [46]. Maize followed a different mutational route. A *Hopscotch* transposon insertion in a *tb1* regulatory region boosts expression and partly explains stronger apical dominance; molecular dating places the insertion at least 10,000 years before maize domestication, showing that selection acted on standing variation [47].

## 41.7 How to test it with public data

### 41.7.1 Data

MaveDB (https://www.mavedb.org) is an open-source public repository holding large-scale measurements from multiplexed assays of variant effect (MAVEs), including deep mutational scans and massively parallel reporter assays that measure thousands of variants per experiment [53]. Whole-protein resources also include the avGFP fluorescence dataset of 41.4.2 [48].

Longitudinal evolution studies supply complementary sequence time series. These include 264 complete genomes from 12 *Escherichia coli* populations over 50,000 generations [28], whole-genome metagenomic time series sampled at 500-generation intervals through 60,000 generations in those same 12 populations [27], and fitness assays paired with sequencing from 205 haploid and diploid *Saccharomyces cerevisiae* populations evolved for ~10,000 generations in three environments [30]. The exact archive location for each dataset must be checked in the original paper.

### 41.7.2 Tools

MaveVis, the companion application to MaveDB, retrieves, visualises and contextualises hosted variant-effect maps [53]. Quantifying combinatorial landscapes relies on generalised mathematical expressions that extend pairwise epistasis to arbitrary higher-order interactions among mutation subsets [7]. To infer global epistasis from sparse mutagenesis libraries, statistical modelling frameworks fit an additive unobserved trait linked to the measured phenotype by a nonlinear mapping [14]. For large higher-order combinatorial datasets such as a 2¹³-mutant fluorescent protein landscape, sparse computational learning strategies identify the subset of epistatic interactions needed to predict phenotypes from limited measurements [51]. Where assays measure multiple molecular phenotypes such as binding and protein abundance across genetic backgrounds, neural-network thermodynamic models infer causal biophysical mutational effects and allosteric landscapes [52].

### 41.7.3 Analysis

Evaluating epistasis in public variant-effect maps begins with a simple baseline. Analysts retrieve curated datasets via MaveDB and MaveVis [53] and fit a global-epistasis nonlinear transformation to measure how much non-additivity stems from an unobserved trait before invoking specific higher-order interactions [14]. On combinatorially complete multi-mutant datasets, training sparse interaction models on a subset of genotypes tests prediction of held-out phenotypes, while enumerating single-mutation trajectories between parental sequences quantifies evolutionary accessibility [51].

Replicated evolution series test population dynamics directly. In lines founded from distinct genotypes, comparing rates of fitness gain against initial background fitness tests whether global epistasis drives convergence towards similar final fitness despite divergent mutational paths [12]. Across replicated time-series sequencing datasets, tracking synchronous allele cohorts separates deterministic selection favouring parallel mutations from stochastic genetic hitchhiking and clonal interference [29].

### 41.7.4 What would break the framework

Empirical landscape studies aim to uncover organising principles linking genotype-fitness structure to evolutionary predictability [6], while theoretical fitness-landscape models are increasingly integrated into statistical frameworks connecting evolution, molecular biology and systems biology [17]. Yet the static single-landscape model has clear failure modes. It breaks down if genotype-fitness rankings shift unpredictably across minor environmental fluctuations, if dense higher-order epistasis across full sequence spaces defeats both sparse and global-epistasis approximations, or if spontaneous ecological coexistence and frequency-dependent selection remodel fitness faster than populations can climb local peaks. Systematic failure of static landscape predictions outside constant-environment laboratories would point towards dynamically coupled eco-evolutionary models instead.

## 41.8 Recent discoveries, 2015–2026

### 41.8.1 Long-term experiments beyond 60,000 generations

Adaptation in a constant environment did not stall. In 2013, the *Escherichia coli* Long-Term Evolution Experiment showed that after 50,000 generations over 20 years, fitness gains kept climbing without a plateau, tracing a power-law trajectory governed by epistasis and clonal interference [26]. Across 264 complete genomes from those 12 populations over 50,000 generations, lines retaining the ancestral mutation rate supported a model in which most fixed mutations are beneficial, that fraction declines as fitness rises, and neutral mutations accumulate at a constant rate [28]. Relative to bottlenecked mutation-accumulation lines, nonsynonymous, intergenic, insertion and deletion mutations were overrepresented, backing the inference that selection favoured most high-frequency variants [28].

Metagenomic sequencing at 500-generation intervals through 60,000 generations exposed continuous turnover beneath the slowing fitness curve. Across the 12 *E. coli* populations, signatures of rapid adaptation persisted throughout the experiment despite declining fitness-gain rates, with multiple beneficial variants competing concurrently [27]. Most populations spontaneously established long-term quasi-stable coexistence in which clades kept evolving independently, while epistasis and historical contingency shifted selection strengths across genes and changed the targets of selection over time [27]. A review spanning almost 30 years and >65,000 generations summarised mixed convergence and divergence across fitness, morphology, novel resource use, mutation rates, genomic changes and polymorphisms [31].

Across 205 *Saccharomyces cerevisiae* populations (124 haploid and 81 diploid) evolved for ~10,000 generations in three environments, declining adaptability proved repeatable alongside steady mutation accumulation, widespread genetic parallelism and historical contingency [30]. Unlike *E. coli*, however, yeast lines developed neither long-term coexistence nor strongly elevated mutation rates, and diploid adaptation proceeded through heterozygous fixation and frequent loss of heterozygosity [30].

![Figure 41.4](../figures/ch41/fig41_4_long_term_fitness_trajectories.png)

**Figure 41.4. Long-term fitness trajectories and molecular evolution in experimental populations.** Panel (a) depicts sustained power-law fitness gains without a plateau in 12 *Escherichia coli* populations over 50,000 generations alongside metagenomic signatures of competing beneficial variants and coexisting clades through 60,000 generations. Panel (b) summarises repeatable declining adaptability and genetic parallelism across 205 haploid and diploid *Saccharomyces cerevisiae* populations over ~10,000 generations. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py).
Data source: [26, 27, 30]; [NEEDS SOURCE: public dataset for this panel].

### 41.8.2 Genetic causes of convergent evolution

A 2013 review separated parallel evolution, involving independent similar or identical mutations, from collateral genetic evolution via shared alleles, while noting the emerging hypothesis that reused targets minimise pleiotropy and maximise adaptation [24]. A 2015 synthesis argued that higher-level predictability can emerge over long periods even when individual mutations remain unpredictable, noting that similar phenotypes across animals, plants and yeasts often arise from independent mutations in the same genes [25].

Across 15 *Pseudomonas fluorescens* populations in five environments, gene-level parallelism was higher within identical environments and in a spatially structured, multiresource setting, yet varied widely and correlated negatively with the number of available beneficial mutations [21]. Geographically isolated killifish populations adapted to severe pollution carried selective-sweep signals at variants that may confer tolerance, some shared across resistant populations, suggesting that high genetic diversity lets selection draw on existing variation [64]. Even across 140 million years of separate evolution, lodgepole pine and interior spruce shared 47 climate-associated genes enriched for duplicates, showing that climate adaptation can be genetically constrained [65].

A 2018 review cast replicate outcomes along a quantitative continuum from parallel to non-parallel [68]. Among 16 lake-stream threespine stickleback (*Gasterosteus aculeatus*) pairs, less parallel environmental differences yielded less parallel directions of morphological divergence and likely genomic targets of selection, whereas lake-stream gene flow better explained divergence magnitude [66]. In *Timema* stick insects, negative frequency-dependent selection likely driven by predation fitted one morph, leaving other morph frequencies unpredictable [67]. For European lactase persistence, roughly 7,000 pottery fat residues from over 550 archaeological sites spanning the past 9,000 years suggest that selection varying with milk exploitation explains trajectories no better than uniform selection; model likelihoods indicate instead that proxies for famine and/or increased pathogen exposure explain selection better than the extent of milk exploitation [41].

### 41.8.3 Deep mutational scanning of whole proteins

As noted in 41.7.1 and 41.7.2, multiplexed assays of variant effect (MAVEs) are distributed through MaveDB, with MaveVis supporting retrieval, visualising and contextualising [53]. In the avGFP landscape of 41.4.2, epistasis occurred in up to 30% of multi-mutants, arising mostly through stability thresholds [48].

Across all 160,000 four-site GB1 variants, indirect paths bypassed the traps noted in 41.4.2 [18]. A 2016 review separated specific physical epistasis from nonspecific epistasis caused by nonlinear property-to-fitness mapping, noting that specific epistasis enforces stricter constraints and stronger contingency [16]. The nonlinear-mapping model of 41.2.2 fitted three proteins closely [14].

An exhaustive study of all 2¹³ mutants connecting two phenotypically distinct *Entacmaea quadricolor* fluorescent protein variants examined epistasis up to the 13th order: high-order interactions were abundant yet extraordinarily sparse, allowing accurate phenotypic prediction from limited measurements [51]. RNA landscapes show extreme background sensitivity as well. Across >500 related genotypes of a yeast tRNA, >45,000 interaction tests among 87 mutation pairs showed that every pair interacted in at least 9% of backgrounds and switched from positive to negative interaction across genotypes (false discovery rate < 0.1), while every single mutation flipped from detrimental to beneficial in some closely related genotypes [50].

Coupling deep mutational scans of binding and protein abundance with neural-network thermodynamic models mapped allostery across an SH3 domain and a PDZ domain, two of the most common human protein interaction domains; allosteric mutations were abundant and more likely near binding interfaces, at glycine residues and, in the PDZ domain, at specific residues coupled to an opposite surface [52]. In a large yeast intercross population, networks of capacitating genetic interactions made the additive variance explained by single loci strongly dependent on allele frequencies at interacting loci, and accounting for those interactions frequently improved phenotypic modelling of multilocus genotype classes [74].

## 41.9 Common mistakes

Extrapolating a single enzyme landscape to an entire genome is a common error. Epistasis blocked 102 of 120 paths in five-mutation β-lactamase [3], yet sign epistasis was rare among the first five fixed beneficial mutations in an *Escherichia coli* population [10], and indirect routes bypassed blocked direct trajectories in dihydrofolate reductase [9] and GB1 [18]. Assuming that large additive variance rules out epistasis is equally flawed. Empirical data and theory show that additive variance typically accounts for over half, and often close to 100%, of genetic variance despite non-additive gene action [72], while apparent additivity can emerge from epistatic networks [71].

Treating a landscape measured in one environment as invariant also misleads. Across two alternative environments, 32 genotypes combining five *E. coli* mutations retained diminishing returns overall, yet several mutations became deleterious on specific backgrounds through changing interactions [19]. Nor does phenotypic convergence imply identical genetics or a single selective cause. Ten *Drosophila simulans* replicates converged phenotypically through heterogeneous subsets of 99 selected alleles [69], and selection on European lactase persistence fitted famine and pathogen proxies better than the extent of milk exploitation [41].

Finally, constant laboratory conditions do not guarantee an evolutionary plateau. Through 60,000 generations in 12 *E. coli* populations, rapid molecular adaptation, competing variants, clade coexistence and shifting selection targets persisted [27].

## 41.10 Open questions

### 41.10.1 How predictable is evolution in nature?

Whether replaying the tape of life would yield comparable outcomes remains contested. A review of empirical and experimental studies finds numerous convergent adaptive patterns alongside wide variation in the mechanisms and forms that converge [36]. Biologists increasingly abandon binary classifications and place replicate populations from nature and the laboratory along a quantitative continuum from parallel to non-parallel [68]. Reasoning about alternative evolutionary paths runs into four obstacles: separating out contingency, conceiving living organisms unlike those we know, identifying the relevant concepts for predicting evolution, and estimating the probability of complex evolutionary events that occurred only once [25].

Empirical fitness landscapes stimulated formal predictability analyses [6], and clade-competition models can already forecast clade frequencies and broad genetic or phenotypic shifts in microbial, viral, cancer and immune-repertoire populations [20]. Wild populations are harder to forecast. In natural *Timema* stick insects, negative frequency-dependent selection likely driven by predation enabled short-term prediction of one morph, whereas frequencies of other morphs remained unpredictable amid multiple selective factors and environmental uncertainty [67]. Pairing long-term genomic and phenotypic time series across replicate wild populations with explicit environmental measurements could help settle when natural evolution is forecastable and how strongly contingency limits prediction over longer timescales.

### 41.10.2 What is the shape of the beneficial tail of mutational effects?

The distribution of fitness effects (DFE) of new mutations varies across species and between coding and non-coding DNA (see Chapters 3 and 4) [54]. Advantageous mutations are rare; strongly selected ones follow an exponential distribution, whereas the deleterious DFE is complex and multi-modal [54]. Applying extreme value theory, population-genetic theory predicts an exponential beneficial DFE at a gene with the same mean regardless of wild-type fitness rank [55].

Assaying 665 independently derived single-step mutations in *Pseudomonas fluorescens* across environments yielded a pre-selection beneficial DFE indistinguishable from an exponential despite wide variation in wild-type fitness rank [56]. A theoretical model of clonal interference in large asexual populations derives both the rate of adaptation and the distribution of fixed mutational effects, covering exponentially distributed beneficial effects [57]. In *Escherichia coli*, 50,000 generations of adaptation followed a power-law fitness trajectory governed by epistasis and clonal interference [26]. Direct pre-selection measurements across eukaryotes, non-coding DNA and fitter backgrounds are still needed to test how widely exponential invariance holds.

### 41.10.3 How common is sign epistasis in regulatory landscapes?

Mapping complete fitness landscapes across vast sequence spaces remains out of reach [59]. Exhaustive analysis of 1,137 complete transcription-factor binding-affinity landscapes from 129 eukaryotes nonetheless uncovered few peaks and navigability intermediate between additive and shuffled null models, with mouse sites enriched for navigable peaks and yeast diversity rising with peak size [61]. Measuring >100 million random synthetic yeast promoters yielded models predicting ~94% of test-promoter expression and ~89% of native promoter-fragment expression; transcription-factor activity depended on binding-site strand, position, DNA helical face and chromatin context, and weak interactions shaped expression as well [58].

Neural-network models trained on millions of random *Saccharomyces cerevisiae* promoters to probe expression divergence indicate rapid regulatory evolution checked by diminishing-returns epistasis, power-law distributions of regulatory mutation effect sizes, and constrained expression adaptation when environments impose conflicting expression goals [59]. Mutating a transcription factor and the promoter it represses, first separately and then together, revealed intermolecular epistasis that broadened phenotypic variation [60]. The interactions reported in these regulatory studies are diminishing-returns [59] or intermolecular [60]; among the studies cited in this chapter, the clearest measurement of interaction-sign switching remains the yeast tRNA study of 41.8.3 [50]. Combinatorial fitness assays across mutated cis-regulatory elements and trans-factors could help settle how common sign epistasis is in regulatory landscapes.

### 41.10.4 Does predictability extend to multicellular organisms?

Multicellular genomes offer striking cases of locus reuse, including >2-million-year-old *Eda* haplotypes [62] and recurrent *Pitx1* enhancer deletions [63] in sticklebacks, partly shared sweep variants in killifish [64], and 47 climate-associated genes shared by lodgepole pine and interior spruce across 140 million years [65]. Yet lake-stream sticklebacks span a continuum shaped by environment and gene flow [66], and *Timema* morph frequencies beyond a single morph stayed unpredictable [67]. In 10 *Drosophila simulans* replicates, populations converged on several phenotypes even though each of 99 selected alleles (mean s = 0.059) rose in frequency in only a subset of replicates [69]. A review treats this blend of locus heterogeneity and replicate non-parallelism as characteristic of polygenic adaptation, where many allele combinations reach the same phenotypic end [70].

The relative weight of epistasis and additive effects in trait variation remains disputed (see Chapter 31) [71, 72]. Variance-component data and theory indicate that additive variance normally makes up over half, and often close to 100%, of genetic variance despite non-additive gene action [72]. Conversely, additivity can emerge from epistatic networks that harbour hidden variation [71]. In *Drosophila melanogaster*, life-history SNPs failed to replicate between the outbred Flyland population and the inbred lines of the *Drosophila* Genetic Reference Panel (DGRP), yet the majority participated in DGRP epistatic interactions [73]; in yeast, accounting for interactions often improved multilocus phenotype modelling [74]. Wild genomic time series paired with experimental crosses could help settle how far predictability extends in multicellular species.

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 41.6](../figures/external/anticrispr2024_fig5_fitness_landscape.jpg)

**Figure 41.6.** Deep mutational scanning fitness landscape of the anti-CRISPR protein AcrIIA4. Reproduced from Stadelmann T, Heid D, Jendrusch M, et al. (2024) A deep mutational scanning platform to characterize the fitness landscape of anti-CRISPR proteins. *Nucleic Acids Research* 52:e103, Fig. 5. https://doi.org/10.1093/nar/gkae1052. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

[1] Kauffman S, Levin S (1987) Towards a general theory of adaptive walks on rugged landscapes. *Journal of Theoretical Biology* 128:11-45. https://doi.org/10.1016/s0022-5193(87)80029-2
[2] Orr HA (2005) The genetic theory of adaptation: a brief history. *Nature Reviews Genetics* 6:119-127. https://doi.org/10.1038/nrg1523
[3] Weinreich DM, Delaney NF, DePristo MA, et al. (2006) Darwinian Evolution Can Follow Only Very Few Mutational Paths to Fitter Proteins. *Science* 312:111-114. https://doi.org/10.1126/science.1123539
[4] Poelwijk FJ, Kiviet DJ, Weinreich DM, et al. (2007) Empirical fitness landscapes reveal accessible evolutionary paths. *Nature* 445:383-386. https://doi.org/10.1038/nature05451
[5] Lunzer M, Miller SP, Felsheim R, et al. (2005) The Biochemical Architecture of an Ancient Adaptive Landscape. *Science* 310:499-501. https://doi.org/10.1126/science.1115649
[6] de Visser JAGM, Krug J (2014) Empirical fitness landscapes and the predictability of evolution. *Nature Reviews Genetics* 15:480-490. https://doi.org/10.1038/nrg3744
[7] Weinreich DM, Lan Y, Wylie CS, et al. (2013) Should evolutionary geneticists worry about higher-order epistasis? *Current Opinion in Genetics & Development* 23:700-707. https://doi.org/10.1016/j.gde.2013.10.007
[8] Salverda MLM, Dellus E, Gorter FA, et al. (2011) Initial Mutations Direct Alternative Pathways of Protein Evolution. *PLoS Genetics* 7:e1001321. https://doi.org/10.1371/journal.pgen.1001321
[9] Palmer AC, Toprak E, Baym M, et al. (2015) Delayed commitment to evolutionary fate in antibiotic resistance fitness landscapes. *Nature Communications* 6. https://doi.org/10.1038/ncomms8385
[10] Khan AI, Dinh DM, Schneider D, et al. (2011) Negative Epistasis Between Beneficial Mutations in an Evolving Bacterial Population. *Science* 332:1193-1196. https://doi.org/10.1126/science.1203801
[11] Chou HH, Chiu HC, Delaney NF, et al. (2011) Diminishing Returns Epistasis Among Beneficial Mutations Decelerates Adaptation. *Science* 332:1190-1192. https://doi.org/10.1126/science.1203799
[12] Kryazhimskiy S, Rice DP, Jerison ER, et al. (2014) Global epistasis makes adaptation predictable despite sequence-level stochasticity. *Science* 344:1519-1522. https://doi.org/10.1126/science.1250939
[13] Wünsche A, Dinh DM, Satterwhite RS, et al. (2017) Diminishing-returns epistasis decreases adaptability along an evolutionary trajectory. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-016-0061
[14] Otwinowski J, McCandlish DM, Plotkin JB (2018) Inferring the shape of global epistasis. *Proceedings of the National Academy of Sciences* 115. https://doi.org/10.1073/pnas.1804015115
[15] Hietpas RT, Jensen JD, Bolon DNA (2011) Experimental illumination of a fitness landscape. *Proceedings of the National Academy of Sciences* 108:7896-7901. https://doi.org/10.1073/pnas.1016024108
[16] Starr TN, Thornton JW (2016) Epistasis in protein evolution. *Protein Science* 25:1204-1218. https://doi.org/10.1002/pro.2897
[17] Fragata I, Blanckaert A, Dias Louro MA, et al. (2019) Evolution in the light of fitness landscape theory. *Trends in Ecology & Evolution* 34:69-82. https://doi.org/10.1016/j.tree.2018.10.009
[18] Wu NC, Dai L, Olson CA, et al. (2016) Adaptation in protein fitness landscapes is facilitated by indirect paths. *eLife* 5. https://doi.org/10.7554/elife.16965
[19] Flynn KM, Cooper TF, Moore FBG, et al. (2013) The Environment Affects Epistatic Interactions to Alter the Topology of an Empirical Fitness Landscape. *PLoS Genetics* 9:e1003426. https://doi.org/10.1371/journal.pgen.1003426
[20] Lässig M, Mustonen V, Walczak AM (2017) Predicting evolution. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-017-0077
[21] Bailey SF, Rodrigue N, Kassen R (2015) The Effect of Selection Environment on the Probability of Parallel Evolution. *Molecular Biology and Evolution* 32:1436-1448. https://doi.org/10.1093/molbev/msv033
[22] Conte GL, Arnegard ME, Peichel CL, et al. (2012) The probability of genetic parallelism and convergence in natural populations. *Proceedings of the Royal Society B: Biological Sciences* 279:5039-5047. https://doi.org/10.1098/rspb.2012.2146
[23] Martin A, Orgogozo V (2013) The loci of repeated evolution: a catalog of genetic hotspots of phenotypic variation. *Evolution* :n/a-n/a. https://doi.org/10.1111/evo.12081
[24] Stern DL (2013) The genetic causes of convergent evolution. *Nature Reviews Genetics* 14:751-764. https://doi.org/10.1038/nrg3483
[25] Orgogozo V (2015) Replaying the tape of life in the twenty-first century. *Interface Focus* 5. https://doi.org/10.1098/rsfs.2015.0057
[26] Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
[27] Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
[28] Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
[29] Lang GI, Rice DP, Hickman MJ, et al. (2013) Pervasive genetic hitchhiking and clonal interference in forty evolving yeast populations. *Nature* 500:571-574. https://doi.org/10.1038/nature12344
[30] Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10. https://doi.org/10.7554/elife.63910
[31] Lenski RE (2017) Convergence and Divergence in a Long-Term Experiment with Bacteria. *The American Naturalist* 190:S57-S68. https://doi.org/10.1086/691209
[32] Blount ZD, Borland CZ, Lenski RE (2008) Historical contingency and the evolution of a key innovation in an experimental population of Escherichia coli. *Proceedings of the National Academy of Sciences* 105:7899-7906. https://doi.org/10.1073/pnas.0803151105
[33] Blount ZD, Barrick JE, Davidson CJ, et al. (2012) Genomic analysis of a key innovation in an experimental Escherichia coli population. *Nature* 489:513-518. https://doi.org/10.1038/nature11514
[34] Leon D, D'Alton S, Quandt EM, et al. (2018) Innovation in an E. coli evolution experiment is contingent on maintaining adaptive potential until competition subsides. *PLOS Genetics* 14:e1007348. https://doi.org/10.1371/journal.pgen.1007348
[35] Quandt EM, Gollihar J, Blount ZD, et al. (2015) Fine-tuning citrate synthase flux potentiates and refines metabolic innovation in the Lenski evolution experiment. *eLife* 4. https://doi.org/10.7554/elife.09696
[36] Blount ZD, Lenski RE, Losos JB (2018) Contingency and determinism in evolution: Replaying life’s tape. *Science* 362. https://doi.org/10.1126/science.aam5979
[37] Tishkoff SA, Reed FA, Ranciaro A, et al. (2007) Convergent adaptation of human lactase persistence in Africa and Europe. *Nature Genetics* 39:31-40. https://doi.org/10.1038/ng1946
[38] Enattah NS, Sahi T, Savilahti E, et al. (2002) Identification of a variant associated with adult-type hypolactasia. *Nature Genetics* 30:233-237. https://doi.org/10.1038/ng826
[39] Ranciaro A, Campbell MC, Hirbo JB, et al. (2014) Genetic Origins of Lactase Persistence and the Spread of Pastoralism in Africa. *The American Journal of Human Genetics* 94:496-510. https://doi.org/10.1016/j.ajhg.2014.02.009
[40] Ségurel L, Bon C (2017) On the Evolution of Lactase Persistence in Humans. *Annual Review of Genomics and Human Genetics* 18:297-319. https://doi.org/10.1146/annurev-genom-091416-035340
[41] Evershed RP, Davey Smith G, Roffet-Salque M, et al. (2022) Dairying, diseases and the evolution of lactase persistence in Europe. *Nature* 608:336-345. https://doi.org/10.1038/s41586-022-05010-7
[42] Doebley JF, Gaut BS, Smith BD (2006) The Molecular Genetics of Crop Domestication. *Cell* 127:1309-1321. https://doi.org/10.1016/j.cell.2006.12.006
[43] Meyer RS, Purugganan MD (2013) Evolution of crop species: genetics of domestication and diversification. *Nature Reviews Genetics* 14:840-852. https://doi.org/10.1038/nrg3605
[44] Lenser T, Theißen G (2013) Molecular mechanisms involved in convergent crop domestication. *Trends in Plant Science* 18:704-714. https://doi.org/10.1016/j.tplants.2013.08.007
[45] Lin Z, Li X, Shannon LM, et al. (2012) Parallel domestication of the Shattering1 genes in cereals. *Nature Genetics* 44:720-724. https://doi.org/10.1038/ng.2281
[46] Konishi S, Izawa T, Lin SY, et al. (2006) An SNP Caused Loss of Seed Shattering During Rice Domestication. *Science* 312:1392-1396. https://doi.org/10.1126/science.1126410
[47] Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
[48] Sarkisyan KS, Bolotin DA, Meer MV, et al. (2016) Local fitness landscape of the green fluorescent protein. *Nature* 533:397-401. https://doi.org/10.1038/nature17995
[49] Olson CA, Wu NC, Sun R (2014) A Comprehensive Biophysical Description of Pairwise Epistasis throughout an Entire Protein Domain. *Current Biology* 24:2643-2651. https://doi.org/10.1016/j.cub.2014.09.072
[50] Domingo J, Diss G, Lehner B (2018) Pairwise and higher-order genetic interactions during the evolution of a tRNA. *Nature* 558:117-121. https://doi.org/10.1038/s41586-018-0170-7
[51] Poelwijk FJ, Socolich M, Ranganathan R (2019) Learning the pattern of epistasis linking genotype and phenotype in a protein. *Nature Communications* 10. https://doi.org/10.1038/s41467-019-12130-8
[52] Faure AJ, Domingo J, Schmiedel JM, et al. (2022) Mapping the energetic and allosteric landscapes of protein binding domains. *Nature* 604:175-183. https://doi.org/10.1038/s41586-022-04586-4
[53] Esposito D, Weile J, Shendure J, et al. (2019) MaveDB: an open-source platform to distribute and interpret data from multiplexed assays of variant effect. *Genome Biology* 20. https://doi.org/10.1186/s13059-019-1845-6
[54] Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
[55] Orr HA (2003) The Distribution of Fitness Effects Among Beneficial Mutations. *Genetics* 163:1519-1526. https://doi.org/10.1093/genetics/163.4.1519
[56] Kassen R, Bataillon T (2006) Distribution of fitness effects among beneficial mutations before selection in experimental populations of bacteria. *Nature Genetics* 38:484-488. https://doi.org/10.1038/ng1751
[57] Good BH, Rouzine IM, Balick DJ, et al. (2012) Distribution of fixed beneficial mutations and the rate of adaptation in asexual populations. *Proceedings of the National Academy of Sciences* 109:4950-4955. https://doi.org/10.1073/pnas.1119910109
[58] de Boer CG, Vaishnav ED, Sadeh R, et al. (2020) Deciphering eukaryotic gene-regulatory logic with 100 million random promoters. *Nature Biotechnology* 38:56-65. https://doi.org/10.1038/s41587-019-0315-8
[59] Vaishnav ED, de Boer CG, Molinet J, et al. (2022) The evolution, evolvability and engineering of gene regulatory DNA. *Nature* 603:455-463. https://doi.org/10.1038/s41586-022-04506-6
[60] Lagator M, Sarikas S, Acar H, et al. (2017) Regulatory network structure determines patterns of intermolecular epistasis. *eLife* 6. https://doi.org/10.7554/elife.28921
[61] Aguilar-Rodríguez J, Payne JL, Wagner A (2017) A thousand empirical adaptive landscapes and their navigability. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-016-0045
[62] Colosimo PF, Hosemann KE, Balabhadra S, et al. (2005) Widespread Parallel Evolution in Sticklebacks by Repeated Fixation of Ectodysplasin Alleles. *Science* 307:1928-1933. https://doi.org/10.1126/science.1107239
[63] Chan YF, Marks ME, Jones FC, et al. (2010) Adaptive Evolution of Pelvic Reduction in Sticklebacks by Recurrent Deletion of a Pitx1 Enhancer. *Science* 327:302-305. https://doi.org/10.1126/science.1182213
[64] Reid NM, Proestou DA, Clark BW, et al. (2016) The genomic landscape of rapid repeated evolutionary adaptation to toxic pollution in wild fish. *Science* 354:1305-1308. https://doi.org/10.1126/science.aah4993
[65] Yeaman S, Hodgins KA, Lotterhos KE, et al. (2016) Convergent local adaptation to climate in distantly related conifers. *Science* 353:1431-1433. https://doi.org/10.1126/science.aaf7812
[66] Stuart YE, Veen T, Weber JN, et al. (2017) Contrasting effects of environment and genetics generate a continuum of parallel evolution. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-017-0158
[67] Nosil P, Villoutreix R, de Carvalho CF, et al. (2018) Natural selection and the predictability of evolution in Timema stick insects. *Science* 359:765-770. https://doi.org/10.1126/science.aap9125
[68] Bolnick DI, Barrett RDH, Oke KB, et al. (2018) (Non)Parallel Evolution. *Annual Review of Ecology, Evolution, and Systematics* 49:303-330. https://doi.org/10.1146/annurev-ecolsys-110617-062240
[69] Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128
[70] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z
[71] Mackay TFC (2014) Epistasis and quantitative traits: using model organisms to study gene–gene interactions. *Nature Reviews Genetics* 15:22-33. https://doi.org/10.1038/nrg3627
[72] Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008
[73] Huang W, Richards S, Carbone MA, et al. (2012) Epistasis dominates the genetic architecture of Drosophila quantitative traits. *Proceedings of the National Academy of Sciences* 109:15553-15559. https://doi.org/10.1073/pnas.1213423109
[74] Forsberg SKG, Bloom JS, Sadhu MJ, et al. (2017) Accounting for genetic interactions improves modeling of individual quantitative trait phenotypes in yeast. *Nature Genetics* 49:497-503. https://doi.org/10.1038/ng.3800
