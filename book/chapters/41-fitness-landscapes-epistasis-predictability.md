# Chapter 41. Fitness landscapes, epistasis and the predictability of evolution

**Status: Sign epistasis restricts the accessible mutational paths Partly verified (verified for direct trajectories in small combinatorial enzyme and protein landscapes, whereas indirect paths can bypass traps in higher-dimensional or multi-peak systems and sign epistasis was rare in one genome-wide bacterial study; modern evidence [3, 8, 9, 10, 18]); diminishing-returns epistasis shapes adaptive trajectories Verified (direct experimental tests in bacteria and yeast show smaller fitness benefits on fitter genetic backgrounds and decelerating adaptation, although individual mutations and environmental shifts can alter specific interactions; modern evidence [10, 11, 12, 13, 19]); repeatability of adaptation Partly verified (phenotypic convergence and gene reuse recur across microbial experiments and several natural and domesticated lineages, yet replicate outcomes span a continuum from parallel to non-parallel alongside historical contingency, environmental heterogeneity, gene flow, clonal interference and polygenic redundancy; modern evidence [21, 22, 29, 30, 31, 32, 36, 66, 67, 68, 69]).**

## 41.1 Statement and history

### 41.1.1 Statement of the theory

A fitness landscape is the genotype–fitness map [6], projected at the molecular level from nucleotide sequence space to organismal reproductive success [7]. In adaptive-walk theory, entities occupy a space of single-mutant neighbours with ascribed fitnesses, and adaptation proceeds via fitter neighbours towards local or global optima [1]. Epistasis is non-additive interaction between mutations affecting fitness [8], and topographic complexity can arise only as a consequence of epistatic interactions [7]. Reconstructions of small mutation sets have inspired theoretical analyses of evolutionary predictability [6], while work on a β-lactamase allele concluded that biophysical pleiotropy may constrain much protein evolution [3]. These ideas connect sequence space to Chapters 13 and 31.

### 41.1.2 History and key papers

The fitness landscape long served mainly as a metaphor because little was known about its structure (see Chapter 14) [6]. In 1987, adaptive-walk theory analysed local optima and walk lengths on uncorrelated and correlated landscapes and identified two complexity limits: attainable optima approach ensemble mean properties, and at a fixed mutation rate selection can fail to reach connected optima [1]. A 2005 review noted that adaptation theory grew rapidly after experiments found morphological evolution sometimes involves a modest number of genetic changes, some of large phenotypic or fitness effect [2].

Laboratory reconstruction of unseen intermediates then allowed researchers to ask why particular paths are taken [4]. In 2005, six amino acids controlling coenzyme use in isopropylmalate dehydrogenase showed additive effects on enzyme function, epistasis confined to fitness, and nicotinamide adenine dinucleotide (NAD) use as a global optimum [5]. In 2006, a β-lactamase allele carrying five point mutations that jointly raised bacterial resistance to a clinically important antibiotic by a factor of ~100,000 was shown to have 102 of its 120 mutational trajectories inaccessible to Darwinian selection [3]. By 2014, such combinatorial studies were inspiring theoretical analyses of the predictability of evolution, and a review discussed possibilities for more realistic landscape models [6].

## 41.2 What the theory predicts

### 41.2.1 Sign epistasis restricts the accessible mutational paths

Under sign epistasis, the sign of a mutation’s fitness effect depends on its genetic background [8]. This interaction can constrain the type and order of selected mutations and make adaptive paths contingent on the first random substitution [8]. In a five-mutation β-lactamase allele, four mutations failed to increase drug resistance in some combinations, rendering 102 of 120 trajectories inaccessible to Darwinian selection and leaving many remaining trajectories with negligible probabilities of realisation [3].

Generalising pairwise epistasis to arbitrary mutation subsets revealed substantial higher-order epistasis in almost every published landscape examined [7]. On a multi-peak landscape of seven trimethoprim-resistance mutations in dihydrofolate reductase, however, epistasis restricted direct paths yet generated indirect paths involving adaptive gain and subsequent loss or change, increasing peak accessibility and delaying commitment to genotypic fate [9].

![Figure 41.1](../figures/ch41/fig41_1_sign_epistasis_paths.png)

**Figure 41.1. Accessible and inaccessible mutational paths under sign epistasis.** Panel (a) contrasts direct mutational paths on an additive landscape with the five-mutation β-lactamase landscape in which 102 of 120 trajectories are inaccessible to Darwinian selection. Panel (b) illustrates how indirect paths involving adaptive gain and subsequent loss of mutations can bypass blocked direct trajectories on seven-site dihydrofolate reductase and four-site protein GB1 landscapes. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py).
Data source: [3, 9, 18]; [NEEDS SOURCE: public dataset for this panel].

### 41.2.2 Diminishing-returns epistasis shapes adaptive trajectories

In an *Escherichia coli* population, epistasis among the first five fixed beneficial mutations became more negative with larger expected benefits, tending towards diminishing returns and supporting models of declining adaptation rates [10]. In a bacterium with a newly introduced metabolic pathway, the proportional selective benefit of three of four loci decreased on fitter backgrounds, matching a benefit–cost model [11].

In yeast lines from distinct single genotypes, lower-fitness populations adapted faster than fitter ones, reaching similar final fitness [12]. In *E. coli* populations started along one trajectory, declining adaptability reflected smaller beneficial effects on fitter backgrounds without greater similarity in new beneficial mutations, supporting global epistasis and predictable phenotypic trajectories [13]. A statistical model mapping simple mutational contributions to an unobserved trait nonlinearly onto the observed trait fitted three proteins closely [14].

![Figure 41.2](../figures/ch41/fig41_2_diminishing_returns_epistasis.png)

**Figure 41.2. Diminishing-returns epistasis across genetic backgrounds.** Panel (a) plots the selective benefit of introduced beneficial mutations against background fitness, showing declining proportional benefits on fitter backgrounds in *Escherichia coli* and in a bacterium carrying an engineered metabolic pathway. Panel (b) compares fitness gains across replicate yeast populations founded from distinct initial genotypes, showing faster adaptation from lower-fitness starting backgrounds. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py).
Data source: [10, 11, 12, 13]; [NEEDS SOURCE: public dataset for this panel].

### 41.2.3 Repeatability rises with selection strength and mutation supply

Theory is generally expected to link stronger selection and a larger supply of mutations to higher genetic repeatability [NEEDS SOURCE: theoretical derivation linking selection strength and mutation supply to genetic repeatability]. Theoretical models suggest a few potential factors driving parallel evolution, though experimental tests are needed [21]. In 40 replicate *Saccharomyces cerevisiae* populations grown in rich medium for 1,000 generations, deterministic selection favoured parallel solutions while hitchhiking and clonal interference increased stochastic variation [29].

In nature, published studies yielded mean gene-reuse probabilities of 0.32 (mapping) and 0.55 (candidate genes), declining with common-ancestor age from about 0.8 to 0.1–0.4 and higher for parallelism than convergence [22]. A catalogue of 1008 phenotype-altering alleles in animals, plants and yeasts listed more than 100 hotspots of repeated de novo mutations at orthologous loci [23]. An emerging hypothesis is that reused targets minimise pleiotropy while maximising adaptation [24].

## 41.3 Evidence for

### 41.3.1 Combinatorial landscapes of small sets of mutations

Reconstructing unseen intermediates in the laboratory provided a first view of empirical landscapes [4]. Across six amino acids controlling coenzyme use in isopropylmalate dehydrogenase, each residue contributed additively to enzyme function, with epistasis confined to fitness, and the genotype–phenotype–fitness map shows that NAD use is a global optimum [5]. In a β-lactamase allele, four of five mutations failed to increase resistance in some combinations, blocking 102 of 120 trajectories [3].

Measuring all individual point mutants in a nine-amino-acid region of yeast Hsp90 gave fitness effects remarkably consistent with a nearly neutral model (see Chapter 4) [15]. Quantifying all single mutations and double mutations between all positions in the IgG-binding domain of protein G (GB1) found that significant negative epistasis was more common than significant positive epistasis and mostly occurred between destabilising mutations, while many deleterious mutations were beneficial in at least one alternative genetic background [49]. A review distinguishes specific physical epistasis from nonspecific nonlinear-mapping epistasis [16].

### 41.3.2 Replicated experimental populations converge on the same genes

Experiments allow convergence to be quantified because the fraction of converging replicates is known [31]. In 264 complete genomes from 12 *Escherichia coli* populations over 50,000 generations, ancestral-rate lines supported a model where most fixed mutations are beneficial and that fraction declines as fitness rises, with nonsynonymous, intergenic, insertion and deletion mutations overrepresented relative to mutation-accumulation lines [28].

In 40 *Saccharomyces cerevisiae* populations over 1,000 generations, beneficial mutations recurred repeatedly alongside hitchhiking cohorts [29]. Across 205 *S. cerevisiae* populations (124 haploid, 81 diploid) over ~10,000 generations in three environments, declining adaptability accompanied widespread genetic parallelism [30]. In 15 *Pseudomonas fluorescens* populations across five environments, repeat changes spanned phenotype, gene and nucleotide levels, with higher parallelism within shared environments and in a spatially structured, multiresource environment [21].

### 41.3.3 Convergent lactase persistence variants in humans

In nine Finnish families and 236 individuals from four populations, C/T-13910 roughly 14 kb upstream of *LCT* completely associated with biochemically verified hypolactasia, and G/A-22018 associated in 229 of 236 cases [38]. In 470 Tanzanians, Kenyans and Sudanese, G/C-14010, T/G-13915 and C/G-13907 enhanced *LCT* transcription in vitro on haplotypes distinct from European C/T-13910 and each other, with C-14010 homozygosity >2.0 Mb consistent with a selective sweep over the past ~7,000 years (see Chapter 9) [37].

Sequencing 819 Africans (63 populations) and 154 non-Africans confirmed an association with lactase persistence for C-14010, G-13907 and G-13915 in *MCM6* intron 13, identified G-12962 and T-956, and detected signatures of recent positive selection in eastern Africans and central African Fulani [39]. Five variants are known—monogenic in Eurasia, mostly polygenic in Africa—yet frequency puzzles remain [40], and European analyses indicate famine and pathogen proxies explain prehistoric selection better than milk-exploitation extent [41].

## 41.4 Evidence against, and difficulties

### 41.4.1 Contingency in the citrate-use innovation of a long-term experiment

Among 12 *Escherichia coli* populations, none evolved aerobic citrate utilisation (Cit⁺) for >30,000 generations until one did by 31,500 generations [32]. Replays found no Cit⁺ mutants among 8.4 × 10¹² ancestral cells or 9 × 10¹² cells from 60 clones from the first 15,000 generations, whereas later clones showed greater tendency to evolve Cit⁺, indicating potentiation by 20,000 generations [32].

At least three clades coexisted >10,000 generations before tandem duplication captured an aerobically expressed promoter for a silent citrate transporter [33]. An early *gltA* mutation raised citrate synthase activity and helped preserve rudimentary Cit⁺, later becoming deleterious before activity-reducing *gltA* mutations evolved [35]. Recapitulation found slight ancestral benefit blocked by competition and an anti-potentiated background, making Cit⁺ likely only after restoring mutations and slower adaptation [34]. Over >65,000 generations, traits showed convergence and divergence, with potential to diverge on one timescale and converge on another [31].

![Figure 41.5](../figures/ch41/fig41_5_contingency_replay_citrate_innovation.png)

**Figure 41.5. Evolutionary contingency: historical replay and the citrate-use innovation.** (a) In the long-term *Escherichia coli* evolution experiment, started from a single frozen ancestral clone and grown in glucose-limited medium containing abundant citrate, 11 of the 12 replicate populations remained unable to import citrate aerobically (Cit−), whereas the Ara−3 population evolved aerobic citrate utilisation (Cit+) by about 31,500 generations [32]. The innovation is drawn as a three-step sequence: earlier background mutations that created a permissive genetic context (potentiation, by about 20,000 generations) [32, 35], a tandem duplication that captured an aerobically expressed promoter for the silent *citT* transporter (actualization, about 31,500 generations) [33], and later mutations that strengthened Cit+ growth (refinement) [35]. (b) Replay experiments from frozen samples of the Ara−3 lineage found no Cit+ mutants among clones from the first 15,000 generations, whereas later, potentiated clones showed a greater tendency to evolve Cit+ [32], illustrating how rare earlier mutations can reshape the accessible mutational neighbourhood [36]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [32, 33, 35, 36].

### 41.4.2 Landscapes are sampled only locally

Empirical landscapes have been constructed from all combinations of small mutation sets observed in phylogenies or experiments [6], or confined to single and double mutants near wild-type sequences or two-amino-acid subgraphs [18]. In reality, protein sequence space has higher dimensionality (20 to the power of L, for L sites) and there may be higher-order interactions among more than two sites [18]. Across all 20⁴ = 160,000 four-site protein GB1 variants, reciprocal sign epistasis blocked many direct paths, yet indirect paths involving gain and loss circumvented those traps [18].

Fluorescence assays of tens of thousands of *Aequorea victoria* green fluorescent protein (avGFP) derivatives showed a narrow landscape—3/4 of single mutants reduced fluorescence and half of four-mutation derivatives were non-fluorescent—and a model of orthologous sequence divergence predicted the extent of the epistasis detected in these data [48]. One review identifies methodological issues [6], and another describes landscape models increasingly integrated into an applicable statistical framework [17].

![Figure 41.3](../figures/ch41/published/wu2016_fig1.jpg)

**Figure 41.3.** Direct paths of adaptation are constrained by pairwise epistasis in the four-site protein GB1 fitness landscape. (A) Example subgraph connecting wild-type VDGV to the quadruple mutant WLFA and all intermediates, with bold arrows marking the single accessible direct path. (B) Number of accessible direct paths across subgraphs. (C) Prevalence of magnitude, sign and reciprocal sign epistasis across sequence-space neighbourhoods. Reproduced unchanged from Wu NC, Dai L, Olson CA, Lloyd-Smith JO, Sun R (2016) Adaptation in protein fitness landscapes is facilitated by indirect paths. *eLife* 5:e16965. https://doi.org/10.7554/eLife.16965 (Figure 1; PMC4985287). Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

### 41.4.3 Landscapes change with the environment

Epistatic interactions can change across environments [19]. All 32 (= 2⁵) combinations of the first five beneficial mutations fixed in an *Escherichia coli* population formed a smooth, single-peak diminishing-returns landscape in the selection environment [19]. In two alternative environments from 1,920 screened conditions, diminishing returns persisted overall, yet several mutations became deleterious on specific backgrounds through changing interactions rather than consistent pleiotropy [19].

Models from millions of random *Saccharomyces cerevisiae* promoters indicate that conflicting expression objectives across environments constrain expression adaptation [59]. In 16 lake–stream threespine stickleback pairs, less parallel environmental differences were associated with less parallel morphology, and likely genomic targets of selection were also less parallel [66], while in *Timema* stick insects, one morph fitted negative frequency-dependent selection, but changes in other morph frequencies remained unpredictable under multiple selective factors and environmental uncertainty [67].

## 41.5 Status and reasoning

### 41.5.1 Status label and its reasons

Sign epistasis restricting accessible paths is **Partly verified**. Studies of β-lactamase [3], dihydrofolate reductase [9] and GB1 [18] report blocked or restricted direct paths, and initial substitutions directed alternative pathways in TEM-1 β-lactamase [8]. Yet indirect paths circumvented traps in GB1 [18] and increased peak accessibility in dihydrofolate reductase [9], while sign epistasis was rare in one *Escherichia coli* population [10].

Diminishing-returns epistasis is **Verified** in laboratory microbes: direct experiments in *E. coli* [10, 13, 19], a pathway-engineered bacterium [11] and yeast [12] report smaller benefits on fitter backgrounds or faster adaptation from lower fitness, with exceptions [10, 19].

Repeatability is **Partly verified**. Microbial experiments [21, 30], human lactase persistence [37], sticklebacks [62, 63], killifish with partly shared variants [64], conifers [65], cereals [45] and gene-reuse estimates [22] report convergence or parallelism, whereas contingency [32, 34], hitchhiking [29], environmental variation and gene flow [66], and polygenic redundancy [69, 70] point to less parallel outcomes, and reviews report a mix of convergence and divergence [31, 36] along a (non)parallel continuum [68].

### 41.5.2 What would change the verdict

Empirical landscapes currently sample small combinatorial mutation sets [6] or single-protein neighbourhoods [18], whereas quantitative forecasting frameworks rest primarily on microbial, viral, cancer and immune-repertoire clade dynamics [20]. Syntheses of replaying life’s tape and of (non)parallel evolution note that convergent patterns coexist with extensive variation in mechanisms, forms and repeatability [36, 68]. Measuring higher-dimensional, multi-gene fitness landscapes across fluctuating environments could help clarify whether sign epistasis generally restricts whole-organism adaptation or is frequently bypassed along indirect paths. Direct experimental tests of diminishing-returns epistasis in sexual, multicellular and natural populations could help clarify whether its Verified grade extends beyond clonal microbes. Quantifying replicate evolutionary trajectories across ecological gradients and polygenic architectures could help resolve when natural adaptation is predictable and when contingency predominates.

## 41.6 Plants, crops and grapevine

### 41.6.1 Convergence of domestication-syndrome genes in crops

Starting 10,000 years ago, ancient peoples domesticated major crops including rice, wheat and maize by 4,000 years ago, with early gene lists tentatively suggesting diverse developmental pathways were targeted [42]. Because domestication occurred recently (<12,000 years ago) under selection with archaeological and historical records, crops serve as a good evolutionary model; mapping, association and resequencing studies reveal parallel mutations in the same pathways and proteins [43]. Molecular analyses show convergent domestication traits often involve orthologous genes or pathways, which may contribute to defining candidate genes for new crops [44]. No empirical fitness-landscape or parallel-domestication study in grapevine was located.

### 41.6.2 Parallel domestication loci in cereals

Loss of seed shattering was key in cereal domestication [45, 46]. In sorghum, *Shattering1* (*Sh1*) harbours three haplotypes—regulatory variants, a 2.2-kb deletion and an intron 4 GT-to-GG splice variant—suggesting three independent origins; rice *OsSh1* and maize *ZmSh1-1* and *ZmSh1-5.1*+*ZmSh1-5.2* indicated parallel selection across sorghum, rice and maize [45].

In rice, a 5′ regulatory SNP in *qSH1* caused shattering loss via absent abscission-layer formation and was associated with shattering among *japonica* rice, implying that it was a target of artificial selection [46]. In maize, a *Hopscotch* transposon insertion in a *tb1* regulatory region enhances expression and partially explains increased apical dominance; molecular dating indicates it predates maize domestication by at least 10,000 years, indicating selection acted on standing variation [47].

## 41.7 How to test it with public data

### 41.7.1 Data

MaveDB (https://www.mavedb.org) is an open-source public repository for large-scale measurements from multiplexed assays of variant effect (MAVEs), including deep mutational scans and massively parallel reporter assays testing thousands of variants per experiment [53]. Whole-protein measurements include the avGFP fluorescence data of 41.4.2 [48].

Longitudinal studies that produced sequence data include 264 complete genomes from 12 *Escherichia coli* populations over 50,000 generations [28], whole-genome metagenomic time series at 500-generation intervals through 60,000 generations in those 12 populations [27], and fitness measurements and sequencing of 205 haploid and diploid *Saccharomyces cerevisiae* populations evolved for ~10,000 generations in three environments [30]. Where each of these datasets is deposited has to be checked in the original paper.

### 41.7.2 Tools

Retrieving, visualising and contextualising variant-effect maps hosted in MaveDB is supported by its companion application MaveVis [53]. Quantitative analysis of combinatorial landscapes uses generalised mathematical expressions that extend pairwise epistasis to arbitrary higher-order interactions among mutation subsets [7]. To infer global epistasis from sparse mutagenesis libraries, a statistical modelling framework fits an additive unobserved trait linked by a nonlinear mapping to the measured phenotype [14]. For high-order combinatorial datasets such as a 2¹³-mutant fluorescent protein landscape, sparse computational learning strategies identify the subset of relevant epistatic interactions needed to predict phenotypes from limited measurements [51]. Where multiple molecular phenotypes such as binding and protein abundance are assayed across genetic backgrounds, neural-network thermodynamic models infer causal biophysical mutational effects and allosteric landscapes [52].

### 41.7.3 Analysis

Evaluating epistasis in public variant-effect maps begins by retrieving curated datasets through MaveDB and MaveVis [53] and fitting a global-epistasis nonlinear transformation to test how much non-additivity reflects an underlying unobserved trait before invoking specific higher-order interactions [14]. On combinatorially complete multi-mutant datasets, sparse interaction models can be trained on a fraction of genotypes to predict held-out phenotypes, while enumerating single-mutation trajectories between parental sequences quantifies evolutionary accessibility [51].

In replicated evolution experiments founded from distinct genotypes, comparing rates of fitness gain against initial background fitness tests whether global epistasis drives convergence towards similar final fitness despite distinct mutational paths [12]. Across replicated time-series sequencing datasets, tracking synchronous allele cohorts separates deterministic selection favouring parallel mutations from stochastic genetic hitchhiking and clonal interference [29].

### 41.7.4 What would break the framework

Empirical landscape analyses aim to uncover organising principles linking genotype–fitness structure to evolutionary predictability [6], while theoretical fitness-landscape models are increasingly integrated into statistical frameworks connecting evolution, molecular biology and systems biology [17]. The static single-landscape framework would break down if genotype–fitness rankings shifted unpredictably across minor environmental fluctuations, if dense higher-order epistasis across full sequence spaces defeated sparse and global-epistasis approximations, or if spontaneous ecological coexistence and frequency-dependent selection reshaped fitness faster than populations climbed local peaks. Systematic failure of static landscape predictions outside constant-environment laboratory systems would point towards dynamically coupled eco-evolutionary models instead.

## 41.8 Recent discoveries, 2015–2026

### 41.8.1 Long-term experiments beyond 60,000 generations

In 2013, the *Escherichia coli* Long-Term Evolution Experiment demonstrated that after 50,000 generations over 20 years, fitness gains showed no levelling off, following a power-law relationship dependent on epistasis and clonal interference [26]. In 264 complete genomes from those 12 populations over 50,000 generations, populations retaining the ancestral mutation rate supported a model in which most fixed mutations are beneficial, the beneficial fraction declines as fitness rises and neutral mutations accumulate at a constant rate [28]. Compared with bottlenecked mutation-accumulation lines, nonsynonymous, intergenic, insertion and deletion mutations were overrepresented, supporting the inference that most high-frequency mutations were favoured by selection [28].

Metagenomic sequencing of the 12 *E. coli* populations at 500-generation intervals through 60,000 generations showed signatures of rapid adaptation throughout the experiment despite declining fitness-gain rates, with multiple beneficial variants competing simultaneously [27]. Long-term quasi-stable coexistence arose spontaneously in most populations, evolution continued within each clade, and there is evidence that the targets of selection changed over time as epistasis and historical contingency altered the strength of selection on different genes [27]. A review covering almost 30 years and >65,000 generations summarised mixed convergence and divergence across fitness, morphology, novel resource use, mutation rates, genomic changes and polymorphisms [31].

In 205 *Saccharomyces cerevisiae* populations (124 haploid, 81 diploid) evolved for ~10,000 generations in three environments, researchers found repeatable declining adaptability coupled with steady mutation accumulation, widespread genetic parallelism and historical contingency [30]. Unlike *E. coli*, yeast populations showed neither long-term coexistence nor highly elevated mutation rates, while diploid adaptation involved heterozygous fixation and frequent loss of heterozygosity [30].

![Figure 41.4](../figures/ch41/fig41_4_long_term_fitness_trajectories.png)

**Figure 41.4. Long-term fitness trajectories and molecular evolution in experimental populations.** Panel (a) depicts sustained power-law fitness gains without a plateau in 12 *Escherichia coli* populations over 50,000 generations alongside metagenomic signatures of competing beneficial variants and coexisting clades through 60,000 generations. Panel (b) summarises repeatable declining adaptability and genetic parallelism across 205 haploid and diploid *Saccharomyces cerevisiae* populations over ~10,000 generations. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch41_fitness_landscapes_figures.py`](../scripts/ch41_fitness_landscapes_figures.py).
Data source: [26, 27, 30]; [NEEDS SOURCE: public dataset for this panel].

### 41.8.2 Genetic causes of convergent evolution

In 2013, a review distinguished parallel evolution—independent similar or identical mutations—from collateral genetic evolution via shared alleles, noting an emerging hypothesis that reused targets minimise pleiotropy while maximising adaptation [24]. A 2015 synthesis argued that higher-level predictability can emerge over long periods despite mutation-level unpredictability, noting that similar phenotypes across animals, plants and yeasts often involve independent mutations in the same genes [25].

In 15 *Pseudomonas fluorescens* populations across five environments, gene-level parallelism was higher within the same environment and in a spatially structured, multiresource environment, yet varied widely and correlated negatively with the number of available beneficial mutations [21]. Geographically separate killifish populations adapted to severe pollution showed signals of selective sweeps at variants that may confer tolerance, some shared between resistant populations, which suggests that high genetic diversity allows selection to act on existing variation [64]. Lodgepole pine and interior spruce shared 47 climate-associated genes enriched for duplicated genes despite 140 million years of separate evolution, showing that adaptation to climate can be genetically constrained [65].

A 2018 review framed replicate outcomes as a quantitative continuum from parallel to non-parallel [68]. Among 16 lake–stream threespine stickleback (*Gasterosteus aculeatus*) pairs, morphological divergence direction and likely genomic selection targets were less parallel when environmental differences were less parallel, whereas divergence magnitude was better explained by lake–stream gene flow [66]. In *Timema* stick insects, negative frequency-dependent selection likely owing to predation fitted one morph, while other morph frequencies remained unpredictable [67]. For European lactase persistence, around 7,000 pottery fat residues from more than 550 archaeological sites over the past 9,000 years suggest that selection varying with milk exploitation explains trajectories no better than uniform selection, whereas model likelihoods indicate that proxies for famine and/or increased pathogen exposure explain selection better than the extent of milk exploitation [41].

### 41.8.3 Deep mutational scanning of whole proteins

As in 41.7.1 and 41.7.2, multiplexed assays of variant effect (MAVEs) are distributed through MaveDB, and MaveVis retrieves, visualises and contextualises their maps [53]. In the avGFP landscape of 41.4.2, epistasis occurred in up to 30% of multi-mutants, mostly via stability thresholds [48].

Across all 160,000 four-site GB1 variants, indirect paths circumvented the traps noted in 41.4.2 [18]. A 2016 review distinguished specific physical epistasis from nonspecific epistasis from nonlinear property-to-fitness mapping, noting specific epistasis imposes stricter constraints and stronger contingency [16]. The nonlinear-mapping model of 41.2.2 fitted three proteins closely [14].

A comprehensive study of all 2¹³ mutants linking two phenotypically distinct *Entacmaea quadricolor* fluorescent protein variants examined epistasis up to the 13th order and found many high-order interactions but also extraordinary sparsity, which allowed phenotypes to be predicted accurately when the number of measurements was limited [51]. In a yeast tRNA, >45,000 interactions among 87 mutation pairs across >500 related genotypes showed that every pair interacted in at least 9% of backgrounds and switched from positive to negative interaction in different genotypes (false discovery rate < 0.1), and that every individual mutation switched from detrimental to beneficial in some closely related genotypes [50]. Deep mutational scanning of binding and protein abundance, fitted with neural-network thermodynamic models, mapped allostery in an SH3 domain and a PDZ domain, two of the most common protein interaction domains in humans; allosteric mutations were abundant and more likely closer to binding interfaces, at glycine residues and, in the PDZ domain, at specific residues connecting to an opposite surface [52]. In a large yeast intercross population, networks of capacitating genetic interactions made the additive variance explained by individual loci highly dependent on the allele frequencies of the interacting loci, and accounting for the interactions often improved the modelling of phenotypes for multilocus genotype classes [74].

## 41.9 Common mistakes

1. **Generalising one enzyme landscape to whole genomes.** Epistasis blocked 102 of 120 paths in five-mutation β-lactamase [3], yet sign epistasis was rare among the first five fixed beneficial mutations in one *Escherichia coli* population [10], and indirect paths bypassed blocked direct paths in dihydrofolate reductase [9] and GB1 [18].
2. **Assuming additive variance rules out epistasis.** Data and theory find additive variance typically accounts for over half, and often close to 100%, of genetic variance despite non-additive gene action [72], while additivity can emerge from epistatic networks [71].
3. **Treating one-environment landscapes as invariant.** In two alternative environments, 32 genotypes combining five *E. coli* mutations kept diminishing returns overall, yet several mutations became deleterious on specific backgrounds via changing interactions [19].
4. **Equating phenotypic convergence with identical genetics or one cause.** Ten *Drosophila simulans* replicates converged phenotypically via heterogeneous subsets of 99 selected alleles [69], while European lactase-persistence selection fitted famine and pathogen proxies better than milk-exploitation extent [41].
5. **Expecting constant-environment evolution to plateau.** Through 60,000 generations in 12 *E. coli* populations, rapid molecular adaptation, competing variants, coexistence and shifting selection targets persisted [27].

## 41.10 Open questions

### 41.10.1 How predictable is evolution in nature?

Whether replaying the tape of life would yield similar outcomes is still debated; a review of empirical and experimental studies finds many convergent patterns of adaptation alongside much variation in the mechanisms and forms that converge [36]. Biologists increasingly treat replicate populations in nature and the laboratory as lying along a quantitative continuum from parallel to non-parallel rather than as a binary phenomenon [68]. Imagining other evolutionary paths also runs into four issues: resolving the influence of contingency, imagining living organisms that differ from the ones we know, finding the relevant concepts for predicting evolution and estimating the probability of complex evolutionary events that occurred only once [25].

Empirical fitness landscapes have stimulated theoretical predictability analyses [6], and clade-competition models can forecast clade frequencies and broad genetic or phenotypic shifts in microbial, viral, cancer and immune-repertoire populations [20]. In natural *Timema* stick insect populations, however, negative frequency-dependent selection likely from predation allowed short-term forecasting of one morph, whereas frequencies of other morphs remained unpredictable under multiple selective factors and environmental uncertainty [67]. Long-term genomic and phenotypic time series across replicate wild populations paired with explicit environmental measurements could help settle when natural evolution is forecastable and could help clarify how strongly contingency limits prediction over longer timescales.

### 41.10.2 What is the shape of the beneficial tail of mutational effects?

The distribution of fitness effects (DFE) of new mutations varies between species and between coding and non-coding DNA (see Chapters 3 and 4) [54]. Advantageous mutations are rare, strongly selected ones are exponentially distributed, and the deleterious DFE is complex and multi-modal [54]. Using extreme value theory, population-genetic theory predicts that the beneficial DFE at a gene is exponential and has the same mean regardless of wild-type fitness rank [55].

Assaying 665 independently derived single-step mutations in *Pseudomonas fluorescens* across environments yielded a pre-selection beneficial DFE indistinguishable from an exponential despite marked wild-type fitness-rank variation [56]. A theoretical model of interference in large asexual populations calculates the adaptation rate and distribution of fixed mutational effects, including for exponentially distributed beneficial effects [57]. In *Escherichia coli*, 50,000 generations of adaptation followed a power-law fitness trajectory dependent on epistasis and clonal interference [26]. Direct pre-selection measurements across eukaryotes, non-coding DNA and fitter backgrounds could help resolve how general exponential invariance is.

### 41.10.3 How common is sign epistasis in regulatory landscapes?

Constructing complete fitness landscapes across vast sequence spaces remains elusive [59]. Exhaustive analysis of 1,137 complete transcription-factor binding-affinity landscapes from 129 eukaryotes found few peaks and navigability intermediate between additive and shuffled null models, with mouse sites enriched in navigable peaks and yeast diversity increasing with peak size [61]. Measuring >100 million random synthetic yeast promoters yielded models predicting ~94% of test-promoter and ~89% of native promoter-fragment expression; transcription-factor activity depended on binding-site strand, position, DNA helical face and chromatin context, and weak interactions influenced expression [58].

Neural-network models trained on millions of random *Saccharomyces cerevisiae* promoters were used to study expression divergence and indicated that regulatory evolution is rapid and subject to diminishing-returns epistasis, that regulatory mutation effect sizes follow a power law, and that conflicting expression objectives in different environments constrain expression adaptation [59]. Mutating a transcription factor and the promoter it represses, first independently and then simultaneously, revealed intermolecular epistasis that increased phenotypic variation [60]. The epistasis described in these regulatory studies is diminishing-returns [59] or intermolecular [60]; the clearest measurement of switching of interaction sign among the studies cited here is the yeast tRNA study of 41.8.3 [50]. Combinatorial fitness assays across mutated cis-regulatory elements and trans-factors could help settle how prevalent sign epistasis is in regulatory landscapes.

### 41.10.4 Does predictability extend to multicellular organisms?

Multicellular locus reuse includes >2-million-year-old *Eda* haplotypes [62] and recurrent *Pitx1* enhancer deletions [63] in sticklebacks, partly shared sweep variants in killifish [64], and 47 climate-associated genes shared by lodgepole pine and interior spruce across 140 million years [65]. Yet lake–stream sticklebacks span a continuum shaped by environment and gene flow [66], other *Timema* morph frequencies remained unpredictable beyond one morph [67], and 10 *Drosophila simulans* replicates converged on several phenotypes although each of 99 selected alleles (mean s = 0.059) increased in frequency in only a subset of the replicates [69], a pattern of heterogeneity among loci and non-parallelism between replicates that a review describes as characteristic of polygenic adaptation, where many allele combinations can achieve the same outcome [70].

The contribution of epistasis versus additive effects to trait variation is also controversial (see Chapter 31) [71, 72]. Variance-component data and theory find additive variance typically accounts for over half, and often close to 100%, of genetic variance despite non-additive gene action [72]. Conversely, additivity can emerge from epistatic networks causing hidden variation [71]: in *Drosophila melanogaster*, life-history SNPs failed to replicate between the outbred Flyland population and the inbred lines of the *Drosophila* Genetic Reference Panel (DGRP), yet the majority participated in DGRP epistatic interactions [73], and accounting for interactions often improved multilocus phenotype modelling in yeast [74]. Wild genomic time series paired with crosses could help settle how far predictability extends in multicellular species.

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
