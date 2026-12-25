# Chapter 14. Population structure: isolation by distance and shifting balance

**Status: Isolation by distance Verified; shifting balance Contested.** Genetic differentiation grows with geographic distance in plants, animals and humans. Where direct estimates of dispersal exist, Rousset’s regression of FST/(1 − FST) on distance agrees with them better than earlier indirect methods. Wright’s shifting balance theory proposes that drift in small demes and selection between demes move a species from one adaptive peak to a higher one. In models, the mechanism works. Few natural observations are explained better by it than by simpler processes, and its third phase faces strong theoretical obstacles.

Related notes in this repository: [isolation-by-distance](../../theories/isolation-by-distance/THEORY.md), [stepping-stone-model](../../theories/stepping-stone-model/THEORY.md), [island-model](../../theories/island-model/THEORY.md), [rousset-ibd-from-pairwise-fst](../../theories/rousset-ibd-from-pairwise-fst/THEORY.md), [weir-cockerham-fst](../../theories/weir-cockerham-fst/THEORY.md), [whitlock-fluctuating-fst](../../theories/whitlock-fluctuating-fst/THEORY.md), [shifting-balance](../../theories/shifting-balance/THEORY.md), [metapopulation](../../theories/metapopulation/THEORY.md), [wade-mccauley-extinction-recolonization](../../theories/wade-mccauley-extinction-recolonization/THEORY.md), [slatkin-ibd-from-pairwise-m](../../theories/slatkin-ibd-from-pairwise-m/THEORY.md).

## 14.1 Statement and history

### 14.1.1 Statement of the theory

In *Isolation by distance* (1943), Sewall Wright started with the simplest model of structure, the island model: each subgroup mates at random apart from a fraction of migrants drawn randomly from the whole species [2]. He set it against a continuous population where mates come from nearby, allowing local differentiation to grow with distance. Local mating breaks range-wide uniformity. Genetic differentiation accumulates with spatial separation instead of staying even across the species. Wright argued that these local differences matter because they feed selection between groups, “a more effective mechanism for adaptive advance of the species as a whole than does the mass selection which is all that can occur under panmixia” [2]. His shifting balance theory runs through three phases: (I) drift in a small deme carries it across a valley of lower fitness, (II) selection pulls it onto a new and higher peak, and (III) migration exports the new gene combination until the species as a whole reaches the higher peak [5].

Rousset derived F-statistics for one-dimensional models and coalescence times for two-dimensional models, proposing a regression of pairwise FST/(1 − FST) on distance along linear habitats, or on the logarithm of distance in two dimensions; the slope estimates the product of population density and the second moment of parental dispersal distance (Figure 14.2) [8]. Write population density as D and that second moment as σ². The regression links FST/(1 − FST) directly to local demography and dispersal [8].

### 14.1.2 History and key papers

Sewall Wright set out his view of evolution in a subdivided species in *Evolution in Mendelian populations* (1931) [1]. In *The genetical structure of populations*, he introduced F-statistics to quantify structure across several hierarchical levels [3]. Kimura and Weiss formalised the stepping-stone model, restricting migration to neighbouring colonies and deriving how genetic correlation falls with distance [4]. Modern estimation began with Weir and Cockerham’s estimator of F-statistics [6].

In 1987, Slatkin reviewed geographic variation as a balance between gene flow and local mutation, drift and selection, contrasting direct monitoring of ongoing movement with indirect inference from spatial allele frequencies [35]. He later demonstrated that M̂ = (1/FST − 1)/4, the gene flow implied by an island model, declines regularly with geographic distance in both equilibrium and non-equilibrium populations, almost independently of the mutation rate when mutation is low [7]. In 2008, Jost proved a sharp limit on fixation indices. When gene diversity is high, GST and its relatives necessarily approach zero even when subpopulations share no alleles, and they fail to track differentiation monotonically [37]. In 2013, Bhatia and colleagues found that differing estimation methods drove major shifts, sometimes more than twofold, in published pairwise FST estimates for HapMap populations between genotyping arrays and sequence data [36].

### 14.1.3 F-statistics, estimators and what FST does not measure

Wright’s F-statistics track correlations of genes at three levels [3, 91]. FIS measures the correlation of genes within individuals relative to their subpopulation, FST measures the correlation within a subpopulation relative to the total, and FIT joins both via (1 − FIT) = (1 − FIS)(1 − FST). Nei partitioned gene diversity into mean within-subpopulation diversity, HS, and total diversity, HT, defining GST = (HT − HS)/HT; under the usual heterozygosity definition, it equals FST for two alleles [85]. Cockerham framed the same quantities as intraclass correlations that can be estimated only relative to the least related genes in the sample [98]. Weir and Cockerham then derived moment estimators for FST, FIT and FIS that account for sample size, population count and multiple alleles [6]. Weir and Hill later allowed population-specific and between-population coancestry, still referenced to the mean coancestry across population pairs [96]. Migration breaks the independence assumed by the 1984 estimator. Weir and Goudet therefore restated structure, relatedness and inbreeding relative to a reference set of alleles [97].

Hudson, Slatkin and Maddison estimated FST from frequencies at polymorphic sites, treating each site as a separate locus, and tested it against a cladistic count of migration events on a gene tree [86]. Each method won under different regimes. Without recombination, the cladistic count did better; at recombination rates resembling eukaryotic nuclear genes, FST pulled ahead; at very low migration (Nm = 0.1), FST beat the cladistic method at every recombination rate tested [86]. The estimator now widely called Hudson’s is a ratio of averages across sites, and Bhatia and colleagues demonstrated that averaging ratios, averaging numerators and denominators separately, or filtering rare variants can shift pairwise FST by more than twofold [36]. Slatkin expressed FST as a ratio of mean coalescence times: the time until two genes enter the same subpopulation depends on the migration matrix, whereas the time for two genes already in one subpopulation to coalesce depends on the total population size [87]. That coalescent view yields FST for the finite island model and for one- and two-dimensional stepping-stone models, along with the rate at which FST approaches equilibrium [87].

FST is a relative measure. When within-population diversity rises, FST drops even if populations share no alleles [88, 89, 37]. Charlesworth demonstrated that FST responds strongly to within-population diversity: when linked selection strips more variation from some loci than others, differences in FST among loci can arise solely from that variation in diversity [88]. Hedrick pointed out that the maximum GST lies below mean within-population homozygosity, leaving highly variable loci with low GST even under complete allele turnover; he defined standardised GST as the observed value divided by that maximum [89, 90]. For k populations, the ceiling is (k − 1)(1 − HS)/((k − 1) + HS) [90, 92]. Jost’s D relies on a multiplicative partition of the effective number of alleles: D = [n/(n − 1)] (HT − HS)/(1 − HS) [37]. When two populations share no alleles, D stays at 1 across every value of HS while GST drops toward zero (Figure 14.3a) [37].

Allele frequencies constrain alternative indices too. Jakobsson, Edge and Rosenberg proved that the frequency M of the most frequent allele caps the values FST can attain; with M drawn uniformly between 0 and 1, the mean maximum FST is about 0.3585 (Figure 14.3b) [94]. Alcala and Rosenberg later confirmed that GST′ and Jost’s D face parallel frequency bounds, keeping their maxima well below 1 as a function of M [95]. Whitlock argued against replacing FST with G′ST or D: both depend heavily on mutation rate, and D is tied to the specific locus measured, making it a poor guide to demography [93]. Ryman and Leimar countered that GST remains useful, while Verity and Nichols concluded that GST can measure differentiation effectively but occasionally needs D or G′ST alongside it [130, 131]. Meirmans and Hedrick recommended reporting FST together with either F′ST or D [92].

## 14.2 What the theory predicts

### 14.2.1 Isolation by distance

Local dispersal makes pairwise differentiation climb with distance. In one dimension, FST/(1 − FST) rises linearly with distance with slope 1/(4Dσ²); in two dimensions, it rises linearly with log distance with slope 1/(4πDσ²) (Figure 14.2) [8]. Inside a two-dimensional continuum model with density-dependent regulation, the classical Malécot formula breaks down when neighbourhood size is small, yet approximates identity accurately at large neighbourhood sizes through an effective dispersal rate σe, effective density ρe and local interaction scale κ [38].

### 14.2.2 Island model as a special case

Distance vanishes when migrants can arrive from anywhere. Every pair of demes differs equally, with no relation to geographic separation [2, 7].

![Figure 14.5](../figures/ch14/fig14_5_population_structure_models_island_stepping_stone_ibd.png)

**Figure 14.5. Classic spatial models of population structure and gene flow.** (a) In Wright's island model, every deme exchanges migrants at the same rate m through a shared migrant pool, whatever the distance between demes. There is no effect of spatial distance, and at equilibrium F_ST ≈ 1 / (4N_e m + 1) under idealised assumptions [1, 2, 20]. (b) In the stepping-stone model, gene flow is restricted to adjacent demes, shown in one dimension (for example a river or coastline) and in two dimensions (a grid of patches). In the one-dimensional drawing each arrow is labelled m/2, the share of migrants a deme receives from one neighbour. Differentiation grows with distance, most strongly in one dimension [4]. (c) Continuous isolation by distance: limited dispersal (σ) across continuous space produces a smooth gradient of ancestry. The local neighbourhood size is 4πDσ², and the genetic distance F_ST / (1 − F_ST) between pairs rises with geographic distance [2, 8]. (d) Continent–island model: one-way immigration at rate m from a large source population, where the allele has frequency p_0, reaches a small island where local selection has strength s. One-way gene flow can swamp local adaptation on the island unless s > m. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [1, 2, 4, 8, 20].

### 14.2.3 Plants differ by mating and dispersal

Outcrossing and woody species should show less differentiation. Seed dispersal should govern structure in maternally inherited markers [9, 10].

### 14.2.4 Shifting balance

Everything hinges on phase III. If it works, populations split into many small, partly isolated demes should adapt faster on rugged fitness surfaces than large panmictic populations, with new adaptations spreading outward from local demes across the range [5, 11]. In deterministic numerical models of phase III, mostly involving 2–9 loci, a favoured gene combination usually fixes even when migration sits two orders of magnitude below selection for dominant alleles, or one order below for recessive alleles, including under two-way migration [48].

### 14.2.5 Island, stepping-stone, isolation by distance and isolation by environment

Four spatial models make distinct predictions for pairwise differentiation. In the island model, every deme draws migrants from one shared pool, so FST depends on migrant count and ignores geographic distance [1, 2]. In the stepping-stone model, demes trade migrants only with immediate neighbours, and genetic correlation decays with step count [4]. Isolation by distance casts that constraint into continuous space: mates come from nearby, and similarity falls off with distance [2]. Wright later compared self-fertilisation, brother–sister mating and unequal parental dispersal in continuous populations, linking neighbourhood size to population density and the standard deviation of parental dispersal [132]. Barton and Wilson tied genealogies to geography, proving that when neighbourhood size is large, only a tiny fraction of gene pairs are closely related, and only that fraction carries information on current gene flow [101].

Isolation by environment makes a separate claim: gene flow drops between dissimilar habitats, so differentiation tracks ecological distance once geographic distance is factored out [22, 103, 104]. In a meta-analysis of 106 studies, Shafer and Wolf estimated a mean isolation-by-ecology effect of 0.34 (95% CI 0.24–0.42), falling to 0.26 (95% CI 0.13–0.37) after controlling for spatial autocorrelation; accounting for spatial autocorrelation weakened correlations with environmental variables but left correlations with phenotypes intact [103]. Orsini and colleagues separated isolation by dispersal limitation, isolation by adaptation and monopolisation, connecting each process to patterns of isolation by distance and isolation by environment [104]. Gene flow spans a wide range across taxa. Slatkin’s 1985 review treated migration, gamete movement, extinction and recolonisation, and extranuclear DNA movement as forms of gene flow, concluding that levels differ sharply among species [99]. Comparing FST, rare alleles and maximum likelihood as indirect estimators of Nm or neighbourhood size, Slatkin and Barton found that FST and rare alleles agreed closely in demographically stable populations [100]. Rousset pushed regression down to the individual level to estimate neighbourhood size in finely sampled continuous populations; in a kangaroo-rat population, the genetic and demographic estimates matched within a factor of two [102].

### 14.2.6 Principal components: geometry and pitfalls

Principal component analysis places individuals from a genotype matrix onto axes capturing the largest shares of genotypic covariance [105, 107]. Patterson, Price and Reich gave the method a statistical foundation and identified a sharp phase change: in a fixed large dataset, differentiation below a threshold stays essentially undetectable, while differentiation just past that threshold becomes easy to spot [105]. PCA also links directly to coalescent trees. McVean derived the projection of SNP samples onto principal components from mean coalescence times between pairs of haploid genomes, connecting PCA to migration, isolation, admixture and FST [107]. Engelhardt and Stephens placed admixture models and PCA under one matrix-factorisation roof: both approximate the genotype matrix as a product of lower-rank matrices, separated only by their constraints [109].

Under isolation by distance, the leading principal components form sinusoidal functions of geographic position, so a map of those axes can resemble a migration wave even with no migration at all (Figure 14.4) [34]. François and colleagues simulated range expansion and admixture and found that across wide parameter ranges, gradients in the first principal-component map run perpendicular to the expansion axis, not along it [108]. Sampling and linkage distort the axes as well. Uneven sampling alters individual spacing along each axis, while linkage disequilibrium can drag an axis toward a single long haplotype block instead of genome-wide ancestry [34, 110]. Reading PCA as a model spanned by its top components, van Waaij and colleagues proposed checking fit through the covariance of residuals between observed and predicted genotypes [110]. Price and colleagues used principal components to control for stratification in association studies, a statistical adjustment quite distinct from reading a component as a past migration route [106].

### 14.2.7 STRUCTURE, ADMIXTURE and limits of identifiability

STRUCTURE assigns individuals to K clusters assuming Hardy–Weinberg and linkage equilibrium within each cluster, while its admixture model lets individuals draw ancestry from multiple clusters [30]. Falush, Stephens and Pritchard extended the framework to linked loci and correlated allele frequencies, enabling inference of older admixture and local ancestry along chromosomes [111]. ADMIXTURE fits the same likelihood via a faster block-relaxation algorithm [31]. Both methods assume K ancestral populations that are internally homogeneous and present in the sample. A bar plot is not a history. Lawson, van Dorp and Falush demonstrated that isolation by distance, ghost admixture, unbalanced sampling and a poor choice of K all generate neat STRUCTURE and ADMIXTURE bar plots [32]. Evanno, Regnaut and Goudet found that the estimated log probability of the data often misses the true K, whereas an ad hoc ΔK statistic recovered the uppermost hierarchical level across the scenarios they tested [112].

Sampling design and priors reshape the inferred clusters. Kalinowski found that forcing individuals from many populations into too few clusters often contradicts hierarchical history, letting sample size dominate cluster membership [114]. Puechmaille and Wang both confirmed that unbalanced sampling warps assignments and estimates of K; Wang traced much of the failure to the default ancestry prior, which assumes equal source contributions [28, 116]. With limited data, Hubisz and colleagues incorporated sample-group information to detect weaker structure than either the original model or PCA could resolve [113]. Reproducibility is shaky as well: Gilbert and colleagues reanalysed published STRUCTURE runs and failed to reproduce the reported cluster number in 30% of cases [115]. Later tools tackled resolution and speed: fineSTRUCTURE uses haplotype chunks instead of unlinked markers to uncover finer structure [117], while fastSTRUCTURE and sNMF estimate comparable ancestry coefficients far more rapidly [118, 119]. To test whether an admixture model actually fits, Garcia-Erill and Albrechtsen checked residual correlations, because a misspecified model leaves individuals with shared histories carrying correlated residuals [120]. A fitted Q matrix therefore summarises the data under stated assumptions, not an identified roster of ancestral populations [32, 120].

### 14.2.8 f-statistics, TreeMix and D-statistics

When divergence follows a tree, allele-frequency covariances track its branches. Admixture adds paths that a tree cannot represent. Reich and colleagues introduced methods for estimating ancestry without accurate ancestral proxies and applied them to reconstruct Indian population history [121]. Patterson and colleagues released f2, f3 and f4 statistics in ADMIXTOOLS: f3 and f4 test whether an unmixed tree can account for the observed covariances, and the f4-ratio estimates an admixture proportion under a specified phylogeny [124]. A negative f3 or a nonzero f4 rejects a simple tree, yet a zero value does not by itself rule out admixture [124, 126]. Peter framed f-statistics as branch lengths or paths on a phylogeny, supplied coalescent derivations, and warned that population substructure complicates these tests [126]. Lipson reviewed what f4-statistics and admixture graphs can and cannot establish [128]. MixMapper constructs a scaffold tree first and grafts admixed populations onto it using allele-frequency moments [127]. TreeMix fits a graph of splits and mixtures directly to genome-wide allele frequencies; across 55 human populations and across 82 dog breeds and wild canids, a bifurcating tree fell short of the data [125].

The D-statistic tests site patterns directly. On an ordered set (P1, P2, P3, O), it compares the discordant patterns ABBA and BABA [122, 123]. Durand and colleagues established that D is insensitive to ancestral population sizes but assumes panmictic ancestral populations, meaning ancestral subdivision can mimic recent admixture [123]. Chapter 12 applies D and the related fd statistic to test introgression between species; within a species, the same statistics ask whether structure is tree-like or reticulate [123, 129]. Martin, Davey and Jiggins found that windowed D inflates where genetic diversity is low, leaving fd as the better scan for introgressed loci [129]. A tree, a bar plot and a principal-component map can all be fitted to the same genomes; f-statistics and D ask the narrower question of whether allele-frequency covariances demand an admixture edge.

## 14.3 Evidence for

### 14.3.1 Isolation by distance is widespread

Slatkin detected isolation by distance in allozyme datasets from gulls and pocket gophers [7]. In 51 populations of eastern collared lizards, plots of pairwise FST against distance tested regional equilibrium and weighed gene flow against drift. The inferred patterns matched regional histories [12]. In the Florida Scrub-Jay (*Aphelocoma coerulescens*), genome-wide SNPs and pedigree records detected isolation by distance within ~10 km, stronger in male–male and male–female pairs than in female–female pairs, matching observed sex differences in dispersal and reproduced by parameterised coalescent simulations [40].

### 14.3.2 Humans

Average genetic differentiation across Europe is low. Yet in 3,000 Europeans genotyped at over half a million sites, the first two axes of genetic variation reproduce a map of Europe [13]. Effective migration surfaces pinpoint barriers where similarity drops off faster than expected, documented in elephants, humans and *Arabidopsis thaliana* [14]. Across 1.9 million shared long genomic segments in 2,257 Population Reference Sample (POPRES) Europeans, a pair from neighbouring populations shares roughly 2–12 genetic common ancestors over the past 1,500 years, a count that decays exponentially with geographic distance [39].

### 14.3.3 Plants

Sharbel and colleagues detected highly significant isolation by distance across 142 Eurasian *A. thaliana* accessions [15]. Among 1,135 sequenced *A. thaliana* lines, genetic distance rises with geographic distance across the entire range for relict lineages, whereas non-relicts exhibit that rise only over short ranges and at rates that vary sharply by region (Figure 14.1) [16]. Fine-scale plant studies confirm the two-dimensional prediction. Kinship declines with the logarithm of distance, yielding a slope (the Sp statistic) that can be compared directly across species [17].

### 14.3.4 Plant life history

In allozyme surveys, outcrossing and woody species carried higher within-population diversity and lower differentiation among populations [9]. Phylogenetic correction separates the two genomes cleanly. Nuclear structure tracks the mating system, while organelle structure tracks seed dispersal and range size [10]. These patterns back Loveless and Hamrick’s earlier proposal that pollination and seed-dispersal ecology sets genetic structure in plants [18].

### 14.3.5 Shifting balance in models

In a spatially explicit model with local, random migration of discrete individuals, phase III operates across a far wider set of conditions than earlier models implied [19]. Wade and Goodnight contended that local extinction and colonisation are widespread, and that drift within demes converts non-additive into additive variance, expanding the scope for local adaptation [11]. Laboratory experiments back parts of this claim. In arrays of the flour beetle *Tribolium castaneum*, imposed interdemic selection via differential dispersion from high-fitness to low-fitness demes raised mean fitness significantly over random-migration controls, with the strongest gain when imposed every two generations [49].

## 14.4 Evidence against, and difficulties

### 14.4.1 FST rarely gives Nm

The island-model equation FST ≈ 1/(4Nm + 1) rests on unrealistic assumptions, so FST captures population structure well yet seldom delivers an accurate migrant count [20]. Under high gene diversity, GST and related fixation indices slide toward zero even when no alleles are shared [37, 88]. Choices of single-SNP estimator, across-SNP combining rule and SNP filtering can also shift FST estimates widely [36]. Raw FST values therefore mislead easily. A low FST alone does not mean populations exchange ancestry freely, and a high FST at a low-diversity locus alone does not mean migration is rare [88, 91, 94]. Comparing FST across loci, marker types or species without reporting HS or the allele-frequency spectrum mistakes a relative statistic for an absolute distance [92, 93].

### 14.4.2 Distance is not the only cause

Environment isolates populations too. Differentiation can follow ecological distance instead of geographic distance, a split that partial Mantel tests handle poorly and that model-based tools such as BEDASSLE untangle [21, 22]. Simulations confirm that partial Mantel tests stay heavily biased under spatial autocorrelation [45]. In a survey of 70 gradient studies, 74.3% showed significant isolation by environment (37.1% alone and 37.1% alongside distance), compared with 20.0% for distance alone [47].

### 14.4.3 Equilibrium

Natural populations rarely sit at equilibrium. Recent colonisation creates spatial patterns distinct from equilibrium isolation by distance [7, 12]; in *A. thaliana*, the recently expanded non-relict lineage displays isolation by distance only over short distances (Figure 14.1) [16]. Continuous-space simulations demonstrate that most standard summary statistics diverge sharply from well-mixed expectations, especially when Wright’s neighbourhood size is < 100 and sampling is spatially clustered, while low dispersal combined with clustered sampling causes site-frequency-spectrum methods to infer overly turbulent demographic histories [43].

### 14.4.4 Shifting balance lacks decisive evidence

Coyne, Barton and Turelli mounted a broad critique of the theory: phases I and II can happen, yet moving between peaks rarely requires drift; adaptations that do depend on drift to fix are often blocked from spreading by gene-flow barriers; assembling complex adaptations out of separate peak shifts in different demes is difficult; and few natural observations are explained better by Wright’s three-phase process than by simpler mechanisms [5]. The exchange continued without agreement [23, 24]. Theory also supplies easier paths off a local peak. Slight environmental fluctuations enable deterministic peak shifts more readily than drift [51], and large populations under mass selection alone can escape local peaks by fixing jointly beneficial mutations simultaneously at single-gene map distances [54].

### 14.4.5 Principal components and clustering are not histories

Sinusoidal principal components are the built-in geometry of isolation by distance, so a colour gradient across a map is no proof of a migration wave [34, 108]. Two discrete populations split apart on the first axis, while isolation by distance bends into an arch in the plane of the first two components (Figure 14.4). STRUCTURE and ADMIXTURE presuppose discrete ancestral populations; even when that assumption breaks down, the bar plots still look tidy [32, 109]. Tidy bars do not validate the model. Uneven sampling, a forced small K and a default ancestry prior assuming equal source contributions all alter the inferred clusters [28, 114, 116]. Residual checks expose the mismatch: correlated errors in a PCA or admixture fit mean the chosen model fails to describe the genotypes [110, 120].

### 14.4.6 A tree is a null model, not a default history

f-statistics and D-statistics test whether allele-frequency covariances fit a tree [123, 124, 126]. They cannot pinpoint the geographic route of gene flow, and ancestral subdivision can imitate recent admixture [123]. Windowed D performs poorly for locating introgressed tracts because low diversity inflates it [129]. TreeMix graphs shift with the populations included and the number of migration edges allowed [125]. A failed tree null is not a full history. It flags reticulation or a misspecified tree without delivering a complete demographic account [126, 128].

## 14.5 Status and reasoning

### 14.5.1 Status label and its reasons

**Isolation by distance: verified. Shifting balance: contested.** Differentiation climbs with distance across diverse taxa, and the regression slope carries a precise demographic interpretation [8, 13, 16]. Shifting balance stands on weaker ground. Models confirm that it can run under particular conditions [19], yet the empirical case that it accounts for adaptation better than alternative processes remains weak [5], and the dispute stays unresolved [11, 23, 24].

### 14.5.2 What would change the verdict

The verified status of isolation by distance would erode if equilibrium populations with limited dispersal repeatedly failed to show rising differentiation with distance. Continuous-space simulations already warn that most standard summary statistics depart substantially from well-mixed expectations, particularly when Wright’s neighbourhood size is < 100 and sampling is spatially clustered [43]. Natural cases could still shift the verdict on shifting balance. Documented examples that exclude simpler routes across fitness valleys would move the theory past its contested label. Theory points to stiff competition and long waits: waiting for compensatory mutations (phase zero) takes tens or hundreds of thousands of generations unless selection relaxes [53], bottleneck-induced variance increases can drive deterministic peak shifts faster than shifting balance alone [50], and large asexual populations cross wide valleys quickly whenever intermediates sit near neutrality [55].

## 14.6 Plants, crops and grapevine

### 14.6.1 Wild plants

Pollen dispersal, seed dispersal and the mating system together shape plant population structure [10, 18]. Selfing *A. thaliana* gives a clear contrast. Relict lineages display strong isolation by distance, while the lineage that spread after the last glaciation shows a much weaker gradient (Figure 14.1) [16].

### 14.6.2 Maize

Variation in admixture proportions between ancient maize and *Zea mays* ssp. *mexicana* accounts for a key share of maize diversity at individual loci and additive variation in agronomic traits [25]. Models built on discrete clusters or simple distance alone fall short.

### 14.6.3 Grapevine

Across more than 1,000 grape samples, Myles and colleagues found support for a Near East origin alongside introgression from local wild grapes as cultivation spread into Europe [26]. Analysing 3,525 accessions, Dong and colleagues inferred that harsh Pleistocene climate fragmented wild grape habitats into separate ecotypes, followed by nearly simultaneous domestications in Western Asia and the Caucasus [27]. Yet 204 *Vitis vinifera* genomes backed a single Western Asian domestication paired with pervasive European wild introgression [57]. Among cultivars, distance counts for little. Human movement and a dense parent–offspring network among elite cultivars govern structure [26], while planting clones of one genotype across many regions breaks the tie between geography and genotype. One of 28 archaeological grape seeds, dated to ~1100 CE, matched ‘Savagnin Blanc’ genetically, which the authors cite as evidence for 900 years of unbroken vegetative propagation [58].

### 14.6.4 Clonal perennials generally

Because people move clones around, sampling multiple plants of the same cultivar inflates apparent clusters. Strip out clonal duplicates before running any structure analysis [26, 28]. Across clonal plants more broadly, repeatedly sampling the same genetic individual and using inconsistent clonal-diversity indices bias population-genetic estimates, prompting standardised frameworks validated on simulations and seagrass microsatellites (*Posidonia oceanica* and *Cymodocea nodosa*) [59].

## 14.7 How to test it with public data

### 14.7.1 Data

Tests require georeferenced genomes. Standard public datasets include the 1,135 *A. thaliana* lines [16], wild grape accessions with collection sites [27] and human panels [13].

### 14.7.2 Tools

Differentiation can be estimated with Weir and Cockerham’s FST estimator [6] or the Hudson site-frequency estimator evaluated by Bhatia and colleagues [36, 86]. Spatial patterns can be tested with Mantel and Rousset regressions [8] or mapped with EEMS [14]. Mixed patterns call for joint tools. Use conStruct to model continuous and discrete structure together [29], and BEDASSLE to separate environment from distance [21]. Principal components require checking that isolation by distance is not being misread as migration [34, 107], and STRUCTURE or ADMIXTURE demand caution [30, 31, 32]. When the question is whether divergence fits a tree, turn to f-statistics, TreeMix or D [123, 124, 125].

### 14.7.3 Analysis

(1) Compute pairwise FST/(1 − FST) between sampling sites and regress it on distance or log distance [8]. (2) Report HS, the allele-frequency spectrum and the estimator; never compare raw FST across marker types without that context [36, 92, 94]. (3) Fit models containing both continuous and discrete structure before naming clusters [29]. (4) Test environment against geography [21]. (5) Plot principal components against geographic coordinates as well as against each other [34]. (6) Whenever clusters are fitted, inspect residual correlations and refuse to treat bar plots as histories [32, 120]. (7) If admixture is the question, test the tree null with f-statistics or D before drawing a graph [124, 126].

Three scripts reproduce this chapter’s numerical figures. [`scripts/ch14_population_structure_figures.py`](../scripts/ch14_population_structure_figures.py) computes equilibrium FST/(1 − FST) for stepping-stone and island models (Figure 14.2). [`scripts/fig14_3_fst_heterozygosity_jost_d.py`](../scripts/fig14_3_fst_heterozygosity_jost_d.py) plots how GST varies with HS and with the frequency of the most frequent allele (Figure 14.3). [`scripts/fig14_4_pca_ibd_sinusoids.py`](../scripts/fig14_4_pca_ibd_sinusoids.py) simulates principal components under isolation by distance (Figure 14.4).

### 14.7.4 What would break the theory

Isolation by distance fails if species with limited dispersal show no relationship between genetic and geographic distance at equilibrium. Shifting balance faces a plainer test. It requires a documented natural case in which an adaptation needed drift in a small deme before spreading across the species.

## 14.8 Recent discoveries, 2015–2026

### 14.8.1 Inversions and supergenes in structured populations

Chromosomal inversions can lock local adaptation into large non-recombining blocks. In 2006, Kirkpatrick and Barton modelled an inversion capturing locally adapted alleles between exchanging or hybridising populations and proved it can spread purely by suppressing recombination, without drift or epistasis; if it also traps recessive deleterious mutations, it can stabilise at intermediate frequency [61]. Recent reviews report that inversions are widespread across taxa, often old and large, and frequently linked to mating systems, social organisation, environmental adaptation and reproductive isolation, with balancing selection often maintaining them [62]. Inversions continue to evolve through new mutations, within-arrangement recombination and gene flux between arrangements, while divergent selection, balancing selection or both maintain polymorphism with effects that shift over an inversion’s age and range [63].

Resequencing 1,506 wild sunflowers across three species (*Helianthus annuus*, *H. petiolaris* and *H. argophyllus*) uncovered 37 non-recombining haplotype blocks spanning 1–100 Mbp tied to ecological traits, soil and climate, including a 77-day flowering difference in *H. argophyllus* [67]. In deer mice (*Peromyscus maniculatus*), a 41-megabase inversion associated with tail length and coat colour reaches 90% frequency in the forest ecotype, drops across a habitat transition and disappears in the prairie ecotype, implicating divergent selection despite heavy gene flow [68]. In the butterfly *Heliconius numata*, mimicry superalleles arose from an introgressed chromosomal inversion kept in balanced polymorphism [70]. In *Solenopsis* fire ants, phylogenies of 365 haploid males traced a colony-organisation supergene variant that evolved in one species and jumped repeatedly to others through introgressive hybridisation [69]. Not all inversion divergence reflects adaptation. Simulations indicate that private recessive deleterious mutations on both arrangements can produce overdominance and non-adaptive divergence while depressing homokaryotype fitness [66].

### 14.8.2 Spatial structure read from ancient genomes

Ancient DNA puts time directly into population structure. Prehistoric modern human genomes now record population turnovers across every inhabited continent, especially agricultural expansions in Africa, Europe and Oceania, along with selection shaping present-day phenotypes [75]. A genome-wide scan of 230 ancient West Eurasians (6500–300 BC) linked Anatolian Neolithic farmers to the source population of Europe’s first farmers and detected selection at loci tied to diet, pigmentation, immunity and height [74]. Over 1,600 imputed ancient genomes later mapped a genomic boundary running from the Black Sea to the Baltic between differentiated Mesolithic hunter-gatherers; farming drove near-complete hunter-gatherer replacement across much of the region west of that line, whereas no major ancestry shift occurred to the east until Yamnaya-related ancestry spread across western Eurasia around 5,000 BP [83]. Pairing that dataset of more than 1,600 imputed ancient genomes with over 400,000 UK Biobank samples, ancestry-specific polygenic risk scores indicated that height differences between Northern and Southern Europe track differential Steppe ancestry, not selection [84].

Geostatistical mapping of European Holocene ancient DNA resolved a two-pronged Neolithic farmer expansion, while the westward Yamnaya migration moved at least twice as fast alongside a drop in broad-leaf forest [80]. Relatedness shifted with farming too. Across 1,785 ancient humans spanning 45,000 years, runs of homozygosity longer than 4 centimorgan point to low rates of first-cousin or closer unions in most groups, followed by a sharp drop in background parental relatedness coinciding with or soon after sedentary agriculture [81]. Nonparametric methods now build unified genealogies across modern and ancient human genomes to constrain relationships and infer ancestral geographic locations [82].

## 14.9 Common mistakes

- Converting FST into a number of migrants per generation [20].
- Comparing FST among loci or species without reporting HS or the allele-frequency spectrum [88, 94].
- Treating Jost’s D or G′ST as a replacement for FST when the question is migration or drift [93].
- Reading STRUCTURE or ADMIXTURE clusters as real populations when the data reflect isolation by distance or drift [29, 32].
- Ignoring how uneven sampling distorts the inferred number of clusters [28, 116].
- Using a non-spatial island model as the null for hierarchy tests (see [Appendix B](appendix-b-methods-distances-gene-flow-frequency-spectrum.md), section B.4.2) or outlier-locus scans (section B.4.5) when isolation by distance is present [33, 133].
- Reading gradients in principal components as proof of past migrations when continuous spatial variation produces the same pattern alone [34, 108].
- Treating a TreeMix edge or a nonzero D as a full demographic history, or a zero D as proof that admixture never happened [123, 125, 126].

## 14.10 Open questions

### 14.10.1 How can continuous and discrete structure be separated in species sampled unevenly in space?

STRUCTURE fails to recover population structure reliably under uneven sampling [28], whereas conStruct models continuous and discrete structure together [29]. Clustered sampling combined with low dispersal shifts common summary statistics, and discretising space in stepping-stone models creates artefacts that can worsen at finer resolutions [43]. Existing tools still fall short. A review catalogues persistent gaps in the statistical toolbox of spatial population genetics [44].

### 14.10.2 How much of differentiation is due to environment rather than distance?

Ecological variation can isolate populations independently of geographic distance [22]. In a survey of 70 gradient studies, 74.3% reported significant isolation by environment, including 37.1% showing both environment and distance effects, against 20.0% showing distance alone, although both adaptive and non-adaptive processes generate non-random gene flow [47]. Analytical methods bring their own bias. Under biased gene flow, resistance-distance methods can mislead compared with coalescence-based inference [46].

### 14.10.3 Is there any natural case of a complete shifting-balance process?

Both sides remain deadlocked. Critics concluded that few natural observations are explained better by Wright’s three-phase process than by simpler mechanisms [5], while defenders stressed metapopulation structure and drift-driven conversion of non-additive variance [11]. Deterministic models indicate that phase III is not the theory’s weak spot [48], and laboratory *Tribolium castaneum* arrays responded to imposed interdemic selection [49], yet small environmental shifts can trigger deterministic peak shifts more readily than drift [51].

### 14.10.4 In clonal crops such as grapevine, how should structure be modelled when people, not dispersal, move genotypes?

Standard dispersal models fit cultivated grapevine poorly. Its structure reflects human movement, dense parent–offspring networks among elite cultivars and wild introgression [26], while genomic studies split between dual domestications in Western Asia and the Caucasus [27] and a single Western Asian domestication with pervasive European wild introgression [57]. Across 2,096 cultivars genotyped at 20 microsatellites, clusters tracked human use, geography, family groups and admixture [56]. Repeatedly sampling the same genetic individual also risks biasing population-genetic analyses of clonal plants [59].

### 14.10.5 Is shifting balance ever needed to explain adaptation?

Spatially explicit models confirm that Wright’s process works under some conditions [19], deterministic models find phase III viable [48] and laboratory *Tribolium castaneum* arrays gain fitness under imposed interdemic selection [49], yet whether wild adaptation ever requires it stays contested [5]. Several mechanisms cross a fitness valley without drift. Slight environmental fluctuations enable deterministic peak shifts more readily than drift [51], bottleneck-induced variance increases can trigger faster variance-induced peak shifts [50], jointly beneficial mutations at single-gene map distances can fix simultaneously under mass selection in large populations [54], and large asexual populations cross wide valleys whenever intermediates are nearly neutral [55]. Waiting for compensatory mutations can also consume tens or hundreds of thousands of generations [53].

### 14.10.6 How much does a fluctuating environment shape structure?

Natural demographic parameters rarely stay constant. Population sizes, migration rates, extinction and recolonisation vary across both space and time [52]. Theory predicts that fluctuating demographic parameters generally raise a species’ FST, with spatial variation exerting a much larger effect than temporal variation, rendering some species unsuitable for indirect genetic estimates of migration [52]. That variation compounds the failure of FST ≈ 1/(4Nm + 1) once island-model assumptions break down [20]. Environmental fluctuations can also bend fitness functions enough to allow deterministic peak shifts without drift [51], while bottlenecks altering phenotypic variance can move mean fitness peaks deterministically [50].

### 14.10.7 How can dispersal be estimated reliably from genomes?

Rousset’s regression slope estimates density times the second moment of parental dispersal distance [8]. Long shared haplotype blocks open another route. In POPRES Europeans, shared genetic ancestors fall off exponentially with geographic distance [39]; in Eastern European POPRES samples, diffusion (σ≈50–100 km/gen, last centuries) paired with accelerating growth accounts for that exponential decay in block sharing [41]. Varying block lengths track simulated time-varying migration and population sizes, yielding an integrated POPRES analysis of structure and growth over ∼3,000 years [42]. Florida Scrub-Jay coalescent simulations parameterised by observed dispersal curves, density and immigration accurately reconstructed sex-specific isolation-by-distance patterns [40]. Yet in continuous-geography simulations, low dispersal with clustered sampling caused site-frequency-spectrum inference to report overly turbulent histories despite little mean systematic bias [43]. These simulations point to the need for methods that explicitly model continuous, heterogeneous geography [46].

## Figures

![Figure 14.1](../figures/ch14/published/genomes2016_fig3.jpg)

**Figure 14.1.** Genetic and geographic distances between accessions. (A) The trimodal distribution of pairwise genetic distances among accessions. (B) Geographic locations of relicts (red) and non-relicts (blue) in Eurasia and North Africa, with pairs of nearly identical accessions at least 1 km apart connected by green lines. (C) Genetic distances of relict pairs. (D) Genetic distance increases globally with geographic distance for relicts but for non-relicts only over short distances. (E) At regional scales, the rate at which genetic distance scales with geographic distance varies greatly among geographic regions for non-relicts. Reproduced unchanged from Alonso-Blanco C, Andrade J, Becker C, et al. (1001 Genomes Consortium) (2016) 1,135 genomes reveal the global pattern of polymorphism in *Arabidopsis thaliana*. *Cell* 166:481-491, Figure 3. https://doi.org/10.1016/j.cell.2016.05.063. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 14.2](../figures/ch14/fig14_2_isolation_by_distance.png)

**Figure 14.2.** (a) Equilibrium FST/(1 − FST) between demes against distance, from the exact identity-by-descent recursion for 2,000 demes of 50 diploids on a ring: stepping-stone migration to neighbours with m = 0.1 and mutation rate 10⁻⁶ or 5 × 10⁻⁴, and an island model with the same m. The dotted line has Rousset’s slope 1/(4Dσ²) = 0.05. With the higher mutation rate the line bends at distances near σ/√(2u), about 10 steps. (b) How to read the slope. Made with [`scripts/ch14_population_structure_figures.py`](../scripts/ch14_population_structure_figures.py); the calculation is deterministic.

![Figure 14.3](../figures/ch14/fig14_3_fst_heterozygosity_jost_d.png)

**Figure 14.3.** FST falls as within-population diversity rises, even when differentiation is complete. (a) Two equal populations that share no alleles, each with m equally frequent alleles, so HS = 1 − 1/m. Nei’s GST falls from 1 at m = 1 to 0.333 at HS = 0.500 and 0.032 at HS = 0.938, while Jost’s D remains 1. The dashed curve is Hedrick’s maximum GST for two populations, (1 − HS)/(1 + HS); the private-allele series sits on that maximum [37, 85, 90]. (b) Biallelic GST against the frequency M of the more frequent allele. The grey curve is the maximum GST attainable at that M for two populations. Identical populations at p = 0.50 have GST = 0. Populations at 0.90 and 0.10 have GST = 0.640. Populations at 0.95 and 0.55 have M = 0.75 and GST = 0.213. Populations at 0.99 and 0.81 have M = 0.90 and GST = 0.090, below the maximum of 0.111 at M = 0.90 [94]. Made with [`scripts/fig14_3_fst_heterozygosity_jost_d.py`](../scripts/fig14_3_fst_heterozygosity_jost_d.py); the calculation is deterministic.

![Figure 14.4](../figures/ch14/fig14_4_pca_ibd_sinusoids.png)

**Figure 14.4.** Principal components under isolation by distance. (a) In a schematic one-dimensional sample of 240 haploid genomes and 800 loci, PC1 and PC2 are wave-like functions of position. PC1 accounts for 0.0305 of the variance and PC2 for 0.0260. (b) The same individuals in the plane of PC1 and PC2 form an arch, coloured by position: left third, middle third and right third. (c) When 70% of samples are drawn from the left third, the waves remain but the spacing of points changes. (d) Two discrete populations separate into two clouds on PC1. The simulation uses seed 20261126 and is not a fit to a published genotype matrix. The geometry follows Novembre and Stephens (2008) [34]. Made with [`scripts/fig14_4_pca_ibd_sinusoids.py`](../scripts/fig14_4_pca_ibd_sinusoids.py).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 14.6](../figures/external/gone2_2025_fig2_demographic_inference.png)

**Figure 14.6.** GONE2 estimates of historical effective population size in simulated scenarios, showing how population structure, low depth and genotyping error distort LD-based demographic inference. Reproduced from Santiago E, Köpke C, Caballero A (2025) Accounting for population structure and data quality in demographic inference with linkage disequilibrium methods. *Nature Communications* 16:6054, Fig. 2. https://doi.org/10.1038/s41467-025-61378-w. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

1. Wright S (1931) Evolution in Mendelian populations. *Genetics* 16:97-159. https://doi.org/10.1093/genetics/16.2.97
2. Wright S (1943) Isolation by distance. *Genetics* 28:114-138. https://doi.org/10.1093/genetics/28.2.114
3. Wright S (1949) The genetical structure of populations. *Annals of Eugenics* 15:323-354. https://doi.org/10.1111/j.1469-1809.1949.tb02451.x
4. Kimura M, Weiss GH (1964) The stepping stone model of population structure and the decrease of genetic correlation with distance. *Genetics* 49:561-576. https://doi.org/10.1093/genetics/49.4.561
5. Coyne JA, Barton NH, Turelli M (1997) Perspective: a critique of Sewall Wright’s shifting balance theory of evolution. *Evolution* 51:643-671. https://doi.org/10.1111/j.1558-5646.1997.tb03650.x
6. Weir BS, Cockerham CC (1984) Estimating F-statistics for the analysis of population structure. *Evolution* 38:1358-1370. https://doi.org/10.1111/j.1558-5646.1984.tb05657.x
7. Slatkin M (1993) Isolation by distance in equilibrium and non-equilibrium populations. *Evolution* 47:264-279. https://doi.org/10.1111/j.1558-5646.1993.tb01215.x
8. Rousset F (1997) Genetic differentiation and estimation of gene flow from F-statistics under isolation by distance. *Genetics* 145:1219-1228. https://doi.org/10.1093/genetics/145.4.1219
9. Hamrick JL, Godt MJW (1996) Effects of life history traits on genetic diversity in plant species. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 351:1291-1298. https://doi.org/10.1098/rstb.1996.0112
10. Duminil J, Fineschi S, Hampe A, et al. (2007) Can Population Genetic Structure Be Predicted from Life‐History Traits? *The American Naturalist* 169:662-672. https://doi.org/10.1086/513490
11. Wade MJ, Goodnight CJ (1998) Perspective: the theories of Fisher and Wright in the context of metapopulations: when nature does many small experiments. *Evolution* 52:1537-1553. https://doi.org/10.1111/j.1558-5646.1998.tb02235.x
12. Hutchison DW, Templeton AR (1999) Correlation of pairwise genetic and geographic distance measures: inferring the relative influences of gene flow and drift on the distribution of genetic variability. *Evolution* 53:1898-1914. https://doi.org/10.1111/j.1558-5646.1999.tb04571.x
13. Novembre J, Johnson T, Bryc K, et al. (2008) Genes mirror geography within Europe. *Nature* 456:98-101. https://doi.org/10.1038/nature07331
14. Petkova D, Novembre J, Stephens M (2016) Visualizing spatial population structure with estimated effective migration surfaces. *Nature Genetics* 48:94-100. https://doi.org/10.1038/ng.3464
15. Sharbel TF, Haubold B, Mitchell‐Olds T (2000) Genetic isolation by distance in Arabidopsis thaliana: biogeography and postglacial colonization of Europe. *Molecular Ecology* 9:2109-2118. https://doi.org/10.1046/j.1365-294X.2000.01122.x
16. Alonso-Blanco C, Andrade J, Becker C, et al. (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063
17. Vekemans X, Hardy OJ (2004) New insights from fine‐scale spatial genetic structure analyses in plant populations. *Molecular Ecology* 13:921-935. https://doi.org/10.1046/j.1365-294X.2004.02076.x
18. Loveless MD, Hamrick JL (1984) Ecological Determinants of Genetic Structure in Plant Populations. *Annual Review of Ecology and Systematics* 15:65-95. https://doi.org/10.1146/annurev.es.15.110184.000433
19. Peck SL, Ellner SP, Gould F (1998) A spatially explicit stochastic model demonstrates the feasibility of Wright’s shifting balance theory. *Evolution* 52:1834-1839. https://doi.org/10.1111/j.1558-5646.1998.tb02260.x
20. Whitlock MC, McCauley DE (1999) Indirect measures of gene flow and migration: FST≠1/(4Nm+1). *Heredity* 82:117-125. https://doi.org/10.1038/sj.hdy.6884960
21. Bradburd GS, Ralph PL, Coop GM (2013) Disentangling the effects of geographic and ecological isolation on genetic differentiation. *Evolution* 67:3258-3273. https://doi.org/10.1111/evo.12193
22. Wang IJ, Bradburd GS (2014) Isolation by environment. *Molecular Ecology* 23:5649-5662. https://doi.org/10.1111/mec.12938
23. Coyne JA, Barton NH, Turelli M (2000) Is Wright’s shifting balance process important in evolution? *Evolution* 54:306-317. https://doi.org/10.1111/j.0014-3820.2000.tb00033.x
24. Goodnight CJ, Wade MJ (2000) The ongoing synthesis: a reply to Coyne, Barton, and Turelli. *Evolution* 54:317-324. https://doi.org/10.1111/j.0014-3820.2000.tb00034.x
25. Yang N, Wang Y, Liu X, et al. (2023) Two teosintes made modern maize. *Science* 382:eadg8940. https://doi.org/10.1126/science.adg8940
26. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
27. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
28. Puechmaille SJ (2016) The program structure does not reliably recover the correct population structure when sampling is uneven: subsampling and new estimators alleviate the problem. *Molecular Ecology Resources* 16:608-627. https://doi.org/10.1111/1755-0998.12512
29. Bradburd GS, Coop GM, Ralph PL (2018) Inferring Continuous and Discrete Population Genetic Structure Across Space. *Genetics* 210:33-52. https://doi.org/10.1534/genetics.118.301333
30. Pritchard JK, Stephens M, Donnelly P (2000) Inference of Population Structure Using Multilocus Genotype Data. *Genetics* 155:945-959. https://doi.org/10.1093/genetics/155.2.945
31. Alexander DH, Novembre J, Lange K (2009) Fast model-based estimation of ancestry in unrelated individuals. *Genome Research* 19:1655-1664. https://doi.org/10.1101/gr.094052.109
32. Lawson DJ, van Dorp L, Falush D (2018) A tutorial on how not to over-interpret STRUCTURE and ADMIXTURE bar plots. *Nature Communications* 9:3258. https://doi.org/10.1038/s41467-018-05257-7
33. Meirmans PG (2012) The trouble with isolation by distance. *Molecular Ecology* 21:2839-2846. https://doi.org/10.1111/j.1365-294X.2012.05578.x
34. Novembre J, Stephens M (2008) Interpreting principal component analyses of spatial population genetic variation. *Nature Genetics* 40:646-649. https://doi.org/10.1038/ng.139
[35] Slatkin M (1987) Gene Flow and the Geographic Structure of Natural Populations. *Science* 236:787-792. https://doi.org/10.1126/science.3576198
[36] Bhatia G, Patterson N, Sankararaman S, et al. (2013) Estimating and interpreting F ST : The impact of rare variants. *Genome Research* 23:1514-1521. https://doi.org/10.1101/gr.154831.113
[37] Jost L (2008) G ST and its relatives do not measure differentiation. *Molecular Ecology* 17:4015-4026. https://doi.org/10.1111/j.1365-294x.2008.03887.x
[38] Barton NH, Depaulis F, Etheridge AM (2002) Neutral Evolution in Spatially Continuous Populations. *Theoretical Population Biology* 61:31-48. https://doi.org/10.1006/tpbi.2001.1557
[39] Ralph P, Coop G (2013) The Geography of Recent Genetic Ancestry across Europe. *PLoS Biology* 11:e1001555. https://doi.org/10.1371/journal.pbio.1001555
[40] Aguillon SM, Fitzpatrick JW, Bowman R, et al. (2017) Deconstructing isolation-by-distance: The genomic consequences of limited dispersal. *PLOS Genetics* 13:e1006911. https://doi.org/10.1371/journal.pgen.1006911
[41] Ringbauer H, Coop G, Barton NH (2017) Inferring Recent Demography from Isolation by Distance of Long Shared Sequence Blocks. *Genetics* 205:1335-1351. https://doi.org/10.1534/genetics.116.196220
[42] Al-Asadi H, Petkova D, Stephens M, et al. (2019) Estimating recent migration and population-size surfaces. *PLOS Genetics* 15:e1007908. https://doi.org/10.1371/journal.pgen.1007908
[43] Battey CJ, Ralph PL, Kern AD (2020) Space is the Place: Effects of Continuous Spatial Structure on Analysis of Population Genetic Data. *Genetics* 215:193-214. https://doi.org/10.1534/genetics.120.303143
[44] Bradburd GS, Ralph PL (2019) Spatial Population Genetics: It's About Time. *Annual Review of Ecology, Evolution, and Systematics* 50:427-449. https://doi.org/10.1146/annurev-ecolsys-110316-022659
[45] Guillot G, Rousset F (2013) Dismantling the Mantel tests. *Methods in Ecology and Evolution* 4:336-344. https://doi.org/10.1111/2041-210x.12018
[46] Lundgren E, Ralph PL (2019) Are populations like a circuit? Comparing isolation by resistance to a new coalescent‐based method. *Molecular Ecology Resources* 19:1388-1406. https://doi.org/10.1111/1755-0998.13035
[47] Sexton JP, Hangartner SB, Hoffmann AA (2014) GENETIC ISOLATION BY ENVIRONMENT OR DISTANCE: WHICH PATTERN OF GENE FLOW IS MOST COMMON? *Evolution* 68:1-15. https://doi.org/10.1111/evo.12258
[48] Crow JF, Engels WR, Denniston C (1990) PHASE THREE OF WRIGHT'S SHIFTING-BALANCE THEORY. *Evolution* 44:233-247. https://doi.org/10.1111/j.1558-5646.1990.tb05194.x
[49] Wade MJ, Goodnight CJ (1991) Wright's Shifting Balance Theory: An Experimental Study. *Science* 253:1015-1018. https://doi.org/10.1126/science.1887214
[50] Whitlock MC (1995) VARIANCE-INDUCED PEAK SHIFTS. *Evolution* 49:252-259. https://doi.org/10.1111/j.1558-5646.1995.tb02237.x
[51] Whitlock MC (1997) FOUNDER EFFECTS AND PEAK SHIFTS WITHOUT GENETIC DRIFT: ADAPTIVE PEAK SHIFTS OCCUR EASILY WHEN ENVIRONMENTS FLUCTUATE SLIGHTLY. *Evolution* 51:1044-1048. https://doi.org/10.1111/j.1558-5646.1997.tb03951.x
[52] Whitlock MC (1992) TEMPORAL FLUCTUATIONS IN DEMOGRAPHIC PARAMETERS AND THE GENETIC VARIANCE AMONG POPULATIONS. *Evolution* 46:608-615. https://doi.org/10.1111/j.1558-5646.1992.tb02069.x
[53] Phillips PC (1996) Waiting for a compensatory mutation: phase zero of the shifting-balance process. *Genetical Research* 67:271-283. https://doi.org/10.1017/s0016672300033759
[54] Weinreich DM, Chao L (2005) RAPID EVOLUTIONARY ESCAPE BY LARGE POPULATIONS FROM LOCAL FITNESS PEAKS IS LIKELY IN NATURE. *Evolution* 59:1175-1182. https://doi.org/10.1111/j.0014-3820.2005.tb01769.x
[55] Weissman DB, Desai MM, Fisher DS, et al. (2009) The rate at which asexual populations cross fitness valleys. *Theoretical Population Biology* 75:286-300. https://doi.org/10.1016/j.tpb.2009.02.006
[56] Bacilieri R, Lacombe T, Le Cunff L, et al. (2013) Genetic structure in cultivated grapevines is linked to geography and human selection. *BMC Plant Biology* 13:25. https://doi.org/10.1186/1471-2229-13-25
[57] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-27487-y
[58] Ramos-Madrigal J, Runge AKW, Bouby L, et al. (2019) Palaeogenomic insights into the origins of French grapevine diversity. *Nature Plants* 5:595-603. https://doi.org/10.1038/s41477-019-0437-5
[59] Arnaud‐haond S, Duarte CM, Alberto F, et al. (2007) Standardizing methods to address clonality in population studies. *Molecular Ecology* 16:5115-5139. https://doi.org/10.1111/j.1365-294x.2007.03535.x
[61] Kirkpatrick M, Barton N (2006) Chromosome Inversions, Local Adaptation and Speciation. *Genetics* 173:419-434. https://doi.org/10.1534/genetics.105.047985
[62] Wellenreuther M, Bernatchez L (2018) Eco-Evolutionary Genomics of Chromosomal Inversions. *Trends in Ecology & Evolution* 33:427-440. https://doi.org/10.1016/j.tree.2018.04.002
[63] Faria R, Johannesson K, Butlin RK, et al. (2019) Evolving Inversions. *Trends in Ecology & Evolution* 34:239-248. https://doi.org/10.1016/j.tree.2018.12.005
[66] Berdan EL, Blanckaert A, Butlin RK, et al. (2021) Deleterious mutation accumulation and the long-term fate of chromosomal inversions. *PLOS Genetics* 17:e1009411. https://doi.org/10.1371/journal.pgen.1009411
[67] Todesco M, Owens GL, Bercovich N, et al. (2020) Massive haplotypes underlie ecotypic differentiation in sunflowers. *Nature* 584:602-607. https://doi.org/10.1038/s41586-020-2467-6
[68] Hager ER, Harringmeyer OS, Wooldridge TB, et al. (2022) A chromosomal inversion contributes to divergence in multiple traits between deer mouse ecotypes. *Science* 377:399-405. https://doi.org/10.1126/science.abg0718
[69] Stolle E, Pracana R, López-Osorio F, et al. (2022) Recurring adaptive introgression of a supergene variant that determines social organization. *Nature Communications* 13. https://doi.org/10.1038/s41467-022-28806-7
[70] Jay P, Whibley A, Frézal L, et al. (2018) Supergene Evolution Triggered by the Introgression of a Chromosomal Inversion. *Current Biology* 28:1839-1845.e3. https://doi.org/10.1016/j.cub.2018.04.072
[74] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[75] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[80] Racimo F, Woodbridge J, Fyfe RM, et al. (2020) The spatiotemporal spread of human migrations during the European Holocene. *Proceedings of the National Academy of Sciences* 117:8989-9000. https://doi.org/10.1073/pnas.1920051117
[81] Ringbauer H, Novembre J, Steinrücken M (2021) Parental relatedness through time revealed by runs of homozygosity in ancient DNA. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-25289-w
[82] Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375. https://doi.org/10.1126/science.abi8264
[83] Allentoft ME, Sikora M, Refoyo-Martínez A, et al. (2024) Population genomics of post-glacial western Eurasia. *Nature* 625:301-311. https://doi.org/10.1038/s41586-023-06865-0
[84] Irving-Pease EK, Refoyo-Martínez A, Barrie W, et al. (2024) The selection landscape and genetic legacy of ancient Eurasians. *Nature* 625:312-320. https://doi.org/10.1038/s41586-023-06705-1
[85] Nei M (1973) Analysis of gene diversity in subdivided populations. *Proceedings of the National Academy of Sciences* 70:3321-3323. https://doi.org/10.1073/pnas.70.12.3321
[86] Hudson RR, Slatkin M, Maddison WP (1992) Estimation of levels of gene flow from DNA sequence data. *Genetics* 132:583-589. https://doi.org/10.1093/genetics/132.2.583
[87] Slatkin M (1991) Inbreeding coefficients and coalescence times. *Genetical Research* 58:167-175. https://doi.org/10.1017/S0016672300029827
[88] Charlesworth B (1998) Measures of divergence between populations and the effect of forces that reduce variability. *Molecular Biology and Evolution* 15:538-543. https://doi.org/10.1093/oxfordjournals.molbev.a025953
[89] Hedrick PW (1999) Perspective: highly variable loci and their interpretation in evolution and conservation. *Evolution* 53:313-318. https://doi.org/10.1111/j.1558-5646.1999.tb03767.x
[90] Hedrick PW (2005) A standardized genetic differentiation measure. *Evolution* 59:1633-1638. https://doi.org/10.1111/j.0014-3820.2005.tb01814.x
[91] Holsinger KE, Weir BS (2009) Genetics in geographically structured populations: defining, estimating and interpreting FST. *Nature Reviews Genetics* 10:639-650. https://doi.org/10.1038/nrg2611
[92] Meirmans PG, Hedrick PW (2011) Assessing population structure: FST and related measures. *Molecular Ecology Resources* 11:5-18. https://doi.org/10.1111/j.1755-0998.2010.02927.x
[93] Whitlock MC (2011) G′ST and D do not replace FST. *Molecular Ecology* 20:1083-1091. https://doi.org/10.1111/j.1365-294X.2010.04996.x
[94] Jakobsson M, Edge MD, Rosenberg NA (2013) The relationship between FST and the frequency of the most frequent allele. *Genetics* 193:515-528. https://doi.org/10.1534/genetics.112.144758
[95] Alcala N, Rosenberg NA (2019) GST′, Jost’s D, and FST are similarly constrained by allele frequencies: a mathematical, simulation, and empirical study. *Molecular Ecology* 28:1624-1636. https://doi.org/10.1111/mec.15000
[96] Weir BS, Hill WG (2002) Estimating F-statistics. *Annual Review of Genetics* 36:721-750. https://doi.org/10.1146/annurev.genet.36.050802.093940
[97] Weir BS, Goudet J (2017) A unified characterization of population structure and relatedness. *Genetics* 206:2085-2103. https://doi.org/10.1534/genetics.116.198424
[98] Cockerham CC (1973) Analyses of gene frequencies. *Genetics* 74:679-700. https://doi.org/10.1093/genetics/74.4.679
[99] Slatkin M (1985) Gene flow in natural populations. *Annual Review of Ecology and Systematics* 16:393-430. https://doi.org/10.1146/annurev.es.16.110185.002141
[100] Slatkin M, Barton NH (1989) A comparison of three indirect methods for estimating average levels of gene flow. *Evolution* 43:1349-1368. https://doi.org/10.1111/j.1558-5646.1989.tb02587.x
[101] Barton NH, Wilson I (1995) Genealogies and geography. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 349:49-59. https://doi.org/10.1098/rstb.1995.0090
[102] Rousset F (2000) Genetic differentiation between individuals. *Journal of Evolutionary Biology* 13:58-62. https://doi.org/10.1046/j.1420-9101.2000.00137.x
[103] Shafer ABA, Wolf JBW (2013) Widespread evidence for incipient ecological speciation: a meta-analysis of isolation-by-ecology. *Ecology Letters* 16:940-950. https://doi.org/10.1111/ele.12120
[104] Orsini L, Vanoverbeke J, Swillen I, et al. (2013) Drivers of population genetic differentiation in the wild: isolation by dispersal limitation, isolation by adaptation and isolation by colonization. *Molecular Ecology* 22:5983-5999. https://doi.org/10.1111/mec.12561
[105] Patterson N, Price AL, Reich D (2006) Population structure and eigenanalysis. *PLoS Genetics* 2:e190. https://doi.org/10.1371/journal.pgen.0020190
[106] Price AL, Patterson NJ, Plenge RM, et al. (2006) Principal components analysis corrects for stratification in genome-wide association studies. *Nature Genetics* 38:904-909. https://doi.org/10.1038/ng1847
[107] McVean G (2009) A genealogical interpretation of principal components analysis. *PLoS Genetics* 5:e1000686. https://doi.org/10.1371/journal.pgen.1000686
[108] François O, Currat M, Ray N, et al. (2010) Principal component analysis under population genetic models of range expansion and admixture. *Molecular Biology and Evolution* 27:1257-1268. https://doi.org/10.1093/molbev/msq010
[109] Engelhardt BE, Stephens M (2010) Analysis of population structure: a unifying framework and novel methods based on sparse factor analysis. *PLoS Genetics* 6:e1001117. https://doi.org/10.1371/journal.pgen.1001117
[110] van Waaij J, Li S, Garcia-Erill G, et al. (2023) Evaluation of population structure inferred by principal component analysis or the admixture model. *Genetics* 225:iyad157. https://doi.org/10.1093/genetics/iyad157
[111] Falush D, Stephens M, Pritchard JK (2003) Inference of population structure using multilocus genotype data: linked loci and correlated allele frequencies. *Genetics* 164:1567-1587. https://doi.org/10.1093/genetics/164.4.1567
[112] Evanno G, Regnaut S, Goudet J (2005) Detecting the number of clusters of individuals using the software STRUCTURE: a simulation study. *Molecular Ecology* 14:2611-2620. https://doi.org/10.1111/j.1365-294X.2005.02553.x
[113] Hubisz MJ, Falush D, Stephens M, et al. (2009) Inferring weak population structure with the assistance of sample group information. *Molecular Ecology Resources* 9:1322-1332. https://doi.org/10.1111/j.1755-0998.2009.02591.x
[114] Kalinowski ST (2011) The computer program STRUCTURE does not reliably identify the main genetic clusters within species: simulations and implications for human population structure. *Heredity* 106:625-632. https://doi.org/10.1038/hdy.2010.95
[115] Gilbert KJ, Andrew RL, Bock DG, et al. (2012) Recommendations for utilizing and reporting population genetic analyses: the reproducibility of genetic clustering using the program STRUCTURE. *Molecular Ecology* 21:4925-4930. https://doi.org/10.1111/j.1365-294X.2012.05754.x
[116] Wang J (2017) The computer program STRUCTURE for assigning individuals to populations: easy to use but easier to misuse. *Molecular Ecology Resources* 17:981-990. https://doi.org/10.1111/1755-0998.12650
[117] Lawson DJ, Hellenthal G, Myers S, et al. (2012) Inference of population structure using dense haplotype data. *PLoS Genetics* 8:e1002453. https://doi.org/10.1371/journal.pgen.1002453
[118] Raj A, Stephens M, Pritchard JK (2014) fastSTRUCTURE: variational inference of population structure in large SNP data sets. *Genetics* 197:573-589. https://doi.org/10.1534/genetics.114.164350
[119] Frichot E, Mathieu F, Trouillon T, et al. (2014) Fast and efficient estimation of individual ancestry coefficients. *Genetics* 196:973-983. https://doi.org/10.1534/genetics.113.160572
[120] Garcia-Erill G, Albrechtsen A (2020) Evaluation of model fit of inferred admixture proportions. *Molecular Ecology Resources* 20:936-949. https://doi.org/10.1111/1755-0998.13171
[121] Reich D, Thangaraj K, Patterson N, et al. (2009) Reconstructing Indian population history. *Nature* 461:489-494. https://doi.org/10.1038/nature08365
[122] Green RE, Krause J, Briggs AW, et al. (2010) A draft sequence of the Neandertal genome. *Science* 328:710-722. https://doi.org/10.1126/science.1188021
[123] Durand EY, Patterson N, Reich D, et al. (2011) Testing for ancient admixture between closely related populations. *Molecular Biology and Evolution* 28:2239-2252. https://doi.org/10.1093/molbev/msr048
[124] Patterson N, Moorjani P, Luo Y, et al. (2012) Ancient admixture in human history. *Genetics* 192:1065-1093. https://doi.org/10.1534/genetics.112.145037
[125] Pickrell JK, Pritchard JK (2012) Inference of population splits and mixtures from genome-wide allele frequency data. *PLoS Genetics* 8:e1002967. https://doi.org/10.1371/journal.pgen.1002967
[126] Peter BM (2016) Admixture, population structure, and F-statistics. *Genetics* 202:1485-1501. https://doi.org/10.1534/genetics.115.183913
[127] Lipson M, Loh PR, Levin A, et al. (2013) Efficient moment-based inference of admixture parameters and sources of gene flow. *Molecular Biology and Evolution* 30:1788-1802. https://doi.org/10.1093/molbev/mst099
[128] Lipson M (2020) Applying f4-statistics and admixture graphs: theory and examples. *Molecular Ecology Resources* 20:1658-1667. https://doi.org/10.1111/1755-0998.13230
[129] Martin SH, Davey JW, Jiggins CD (2015) Evaluating the use of ABBA–BABA statistics to locate introgressed loci. *Molecular Biology and Evolution* 32:244-257. https://doi.org/10.1093/molbev/msu269
[130] Ryman N, Leimar O (2009) GST is still a useful measure of genetic differentiation — a comment on Jost’s D. *Molecular Ecology* 18:2084-2087. https://doi.org/10.1111/j.1365-294X.2009.04187.x
[131] Verity R, Nichols RA (2014) What is genetic differentiation, and how should we measure it—GST, D, neither or both? *Molecular Ecology* 23:4216-4225. https://doi.org/10.1111/mec.12856
[132] Wright S (1946) Isolation by distance under diverse systems of mating. *Genetics* 31:39-59. https://doi.org/10.1093/genetics/31.1.39
[133] Lotterhos KE, Whitlock MC (2014) Evaluation of demographic history and neutral parameterization on the performance of FST outlier tests. *Molecular Ecology* 23:2178-2192. https://doi.org/10.1111/mec.12725
