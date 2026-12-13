# Chapter 14. Population structure: isolation by distance and shifting balance

**Status: Isolation by distance Verified; shifting balance Contested.** Genetic differentiation that grows with geographic distance is found in plants, animals and humans, and where direct estimates of dispersal exist, Rousset’s regression of FST/(1 − FST) on distance agrees with them better than earlier indirect methods. Wright’s shifting balance theory, in which drift in small demes and selection between demes move a species from one adaptive peak to a higher one, is possible in models, but few observations are explained better by it than by simpler processes, and its third phase faces strong theoretical obstacles.

Related notes in this repository: [isolation-by-distance](../../theories/isolation-by-distance/THEORY.md), [stepping-stone-model](../../theories/stepping-stone-model/THEORY.md), [island-model](../../theories/island-model/THEORY.md), [rousset-ibd-from-pairwise-fst](../../theories/rousset-ibd-from-pairwise-fst/THEORY.md), [weir-cockerham-fst](../../theories/weir-cockerham-fst/THEORY.md), [whitlock-fluctuating-fst](../../theories/whitlock-fluctuating-fst/THEORY.md), [shifting-balance](../../theories/shifting-balance/THEORY.md), [metapopulation](../../theories/metapopulation/THEORY.md), [wade-mccauley-extinction-recolonization](../../theories/wade-mccauley-extinction-recolonization/THEORY.md), [slatkin-ibd-from-pairwise-m](../../theories/slatkin-ibd-from-pairwise-m/THEORY.md).

## 14.1 Statement and history

### 14.1.1 Statement of the theory

In *Isolation by distance* (1943) Sewall Wright used the simplest model of structure, the island model, in which each subgroup mates at random except for a fraction of migrants drawn at random from the whole species, and contrasted it with a continuous population in which mates come from nearby, so that local differentiation grows with distance [2]. He argued that such local differences matter because they provide a basis for selection between groups, “a more effective mechanism for adaptive advance of the species as a whole than does the mass selection which is all that can occur under panmixia” [2]. When mating is local rather than range-wide, genetic differentiation accumulates with spatial separation instead of remaining uniform across the species. The shifting balance theory has three phases: (I) drift in a small deme carries it across a valley of lower fitness, (II) selection takes it to a new and higher peak, and (III) the deme exports the new gene combination by migration and the species as a whole moves to the higher peak [5]. Whereas isolation by distance describes how restricted dispersal shapes spatial differentiation, the shifting balance theory treats subdivision into small demes as a route to adaptive change across multiple fitness peaks. Rousset derived F-statistics for one-dimensional models and coalescence times for two-dimensional models, and proposed regressing pairwise FST/(1 − FST) on distance along linear habitats, or on the logarithm of distance in two dimensions; the slope estimates the product of population density and the second moment of parental dispersal distance (Figure 14.2) [8]. Writing population density as D and the second moment of parental dispersal distance as σ², this regression connects FST/(1 − FST) directly to local demography and dispersal [8].

### 14.1.2 History and key papers

Sewall Wright set out his view of evolution in a subdivided species in *Evolution in Mendelian populations* (1931) [1]. His F-statistics, set out in *The genetical structure of populations*, gave a way to measure structure at several levels [3]. Kimura and Weiss formalised the stepping-stone model, in which colonies exchange migrants only with neighbours, and showed how the genetic correlation between colonies decreases with distance [4]. Modern estimation of structure started with Weir and Cockerham’s estimator of F-statistics [6]. In 1987, Slatkin reviewed geographic variation as a balance between mutation, drift and local selection versus gene flow, contrasting direct monitoring of ongoing movement with indirect inference from spatial gene-frequency distributions [35]. Slatkin showed that M̂ = (1/FST − 1)/4, the gene flow implied by an island model, falls with geographic distance in a regular way in both equilibrium and non-equilibrium populations, nearly independently of the mutation rate when it is small [7]. In 2008, Jost showed that the fixation index GST and its relatives necessarily approach zero when gene diversity is high, even if subpopulations share no alleles, and are not monotonic with differentiation [37]. In 2013, Bhatia and colleagues showed that differing estimation methods largely caused published FST estimates for pairs of HapMap populations to change, in some cases more than twofold, between genotyping arrays and sequence data [36].

## 14.2 What the theory predicts

### 14.2.1 Isolation by distance

With local dispersal, pairwise differentiation rises with distance: linearly in FST/(1 − FST) in one dimension, and linearly against log distance in two, with slope 1/(4Dσ²) or 1/(4πDσ²) (Figure 14.2) [8]. In a two-dimensional continuum model with density-dependent regulation, the classical Malécot formula fails when neighbourhood size is small, but approximates identity accurately for large neighbourhood size via effective dispersal rate σe, effective density ρe and local interaction scale κ [38].

### 14.2.2 Island model as a special case

If migrants come from anywhere, all pairs are equally different and there is no relation with distance [2, 7].

### 14.2.3 Plants differ by mating and dispersal

Outcrossing and woody species should be less differentiated, and seed dispersal should set structure for maternally inherited markers [9, 10].

### 14.2.4 Shifting balance

If phase III works, populations with many small, partly isolated demes should adapt faster on rugged landscapes than large panmictic ones, and new adaptations should spread from local demes across the range [5, 11]. In deterministic numerical models of phase III, mostly with 2–9 loci, a favoured combination usually fixes even when migration is two orders of magnitude below selection for dominant alleles, or one order for recessive alleles, including under two-way migration [48].

## 14.3 Evidence for

### 14.3.1 Isolation by distance is widespread

Slatkin detected isolation by distance in allozyme data from gulls and pocket gophers [7]. In 51 populations of eastern collared lizards, plots of pairwise FST against distance were used to test for regional equilibrium and to weigh gene flow against drift, with results consistent with the regions’ histories [12]. In the Florida Scrub-Jay (*Aphelocoma coerulescens*), genome-wide SNPs and pedigree data revealed isolation by distance within ~10 km, stronger in male–male and male–female than female–female comparisons, consistent with observed sex differences in dispersal and reconstructed by parameterised coalescent simulations [40].

### 14.3.2 Humans

In 3,000 Europeans genotyped at over half a million sites, a map of Europe emerges from the first two axes of genetic variation, despite low average differentiation [13]. Effective migration surfaces show where similarity decays faster than expected, for example across barriers, in elephants, humans and *Arabidopsis thaliana* [14]. From 1.9 million shared long genomic segments in 2,257 Population Reference Sample (POPRES) Europeans, a pair in neighbouring populations was found to share around 2–12 genetic common ancestors from the last 1,500 years, dropping off exponentially with geographic distance [39].

### 14.3.3 Plants

Sharbel and colleagues found highly significant isolation by distance among 142 *A. thaliana* accessions from Eurasia [15]. In 1,135 sequenced *A. thaliana* lines, genetic distance rises with geographic distance across the whole range for the relict lineages, but for non-relicts only over short distances, and the rate at which it rises differs between regions (Figure 14.1) [16]. Fine-scale studies in plant populations show kinship falling with the logarithm of distance, as the theory predicts in two dimensions, and the slope (the Sp statistic) can be compared across species [17].

### 14.3.4 Plant life history

In allozyme surveys, outcrossing and woody species had more diversity within populations and less differentiation among them [9]. After phylogenetic correction, nuclear structure is related mainly to the mating system, and organelle structure to seed dispersal and range size [10]. Loveless and Hamrick had argued that the ecology of pollination and seed dispersal sets genetic structure in plants [18].

### 14.3.5 Shifting balance in models

In a spatially explicit model with local, random migration of discrete individuals, phase III works under a much broader set of conditions than earlier models suggested [19]. Wade and Goodnight argued that local extinction and colonisation are common and that drift within demes converts non-additive into additive variance, increasing the potential for local adaptation [11]. In laboratory arrays of the flour beetle *Tribolium castaneum*, imposed interdemic selection through differential dispersion from high-fitness to low-fitness demes significantly increased average fitness relative to random-migration controls, with the largest response when imposed every two generations [49].

## 14.4 Evidence against, and difficulties

### 14.4.1 FST rarely gives Nm

The island-model formula FST ≈ 1/(4Nm + 1) rests on many unrealistic assumptions, so FST measures structure well but seldom gives an accurate number of migrants [20]. Moreover, GST and related fixation indices approach zero under high gene diversity even without shared alleles [37], and FST estimates can diverge widely depending on single-SNP estimation, combining across SNPs and SNP selection [36].

### 14.4.2 Distance is not the only cause

Environment can also isolate populations, so differentiation may follow ecological rather than geographic distance; partial Mantel tests handle this poorly, and model-based methods such as BEDASSLE separate the two [21, 22]. Simulations confirm that partial Mantel tests remain strongly biased under spatial autocorrelation [45], and a survey of 70 gradient studies found significant isolation by environment in 74.3% (37.1% alone, 37.1% with distance) versus 20.0% for distance alone [47].

### 14.4.3 Equilibrium

Recent colonisation leaves patterns that differ from equilibrium isolation by distance [7, 12]; in *A. thaliana*, the non-relict lineage spread recently and shows isolation by distance only at short range (Figure 14.1) [16]. Continuous-space simulations show most common summary statistics differ substantially from well-mixed expectations, especially with Wright’s neighbourhood size < 100 and spatially clustered sampling, while low dispersal with clustered sampling led site-frequency-spectrum inference to infer more turbulent demographic histories [43].

### 14.4.4 Shifting balance lacks decisive evidence

Coyne, Barton and Turelli concluded that phases I and II can occur but that drift is often unnecessary to move between peaks, that barriers to gene flow often stop the spread of adaptations whose fixation needed drift, that it is hard to assemble complex adaptations from peak shifts in different demes, and that few observations from nature are better explained by Wright’s three-phase process than by other processes [5]. The exchange continued without agreement [23, 24]. Theoretical models also suggest that slight environmental fluctuations allow deterministic peak shifts more readily than drift [51], and that large populations can escape local peaks by simultaneously fixing jointly beneficial mutations at single-gene map distances under mass selection alone [54].

## 14.5 Status and reasoning

### 14.5.1 Status label and its reasons

**Isolation by distance: verified. Shifting balance: contested.** The predicted rise of differentiation with distance is found across taxa, and its slope has a precise interpretation [8, 13, 16]. For the shifting balance, models show that it can work under some conditions [19], but the empirical case that it explains adaptation better than other processes is weak [5], and the dispute has not been settled [11, 23, 24].

### 14.5.2 What would change the verdict

The verified status of isolation by distance would be weakened if equilibrium populations with limited dispersal repeatedly showed no rise in differentiation with distance. Continuous-space simulations show that most common summary statistics differ substantially from well-mixed expectations, especially when Wright’s neighbourhood size is < 100 and sampling is spatially clustered [43]. Natural cases that rule out simpler routes across fitness valleys could move the shifting balance theory beyond its contested status. Theory offers alternatives and delays: waiting for compensatory mutations (phase zero) takes tens or hundreds of thousands of generations unless selection relaxes [53], bottleneck-induced variance increases can drive deterministic peak shifts faster than shifting balance alone [50], and large asexual populations can cross wide valleys quickly when intermediates are close to neutral [55].

## 14.6 Plants, crops and grapevine

### 14.6.1 Wild plants

Plant structure is set by pollen and seed dispersal and the mating system [10, 18]. Selfing *A. thaliana* shows strong isolation by distance among relicts, weaker among the lineage that spread after the last glaciation (Figure 14.1) [16].

### 14.6.2 Maize

Variation in the proportion of admixture between ancient maize and *Zea mays* ssp. *mexicana* is a key component of maize diversity at individual loci and in additive variation for agronomic traits [25], so a model of discrete populations or of simple distance alone is not enough.

### 14.6.3 Grapevine

In over 1,000 grape samples, Myles and colleagues found support for a Near East origin and introgression from local wild grapes as cultivation moved into Europe [26]. With 3,525 accessions, Dong and colleagues inferred that harsh Pleistocene climate separated wild grape ecotypes through habitat fragmentation, and that domestication happened at about the same time in Western Asia and the Caucasus [27]. For cultivars, structure is shaped less by distance than by human movement and by a dense network of parent–offspring relationships among elite cultivars [26]; clones of one genotype planted in many regions break the link between geography and genotype. However, 204 *Vitis vinifera* genomes supported a single Western Asian domestication with pervasive European wild introgression [57]. One of 28 archaeological grape seeds, dated to ~1100 CE, was a genetic match to ‘Savagnin Blanc’, which the authors give as evidence for 900 years of uninterrupted vegetative propagation [58].

### 14.6.4 Clonal perennials generally

Because a clone is spread by people, sampling several plants of the same cultivar inflates apparent clusters; remove clonal duplicates before any analysis of structure [26, 28]. More generally, population genetic studies of clonal plants face bias from repeatedly sampling identical genetic individuals and inconsistent clonal-diversity indices, motivating standardised frameworks tested on simulations and seagrass microsatellites (*Posidonia oceanica* and *Cymodocea nodosa*) [59].

## 14.7 How to test it with public data

### 14.7.1 Data

Tests use georeferenced genomes, such as the 1,135 *A. thaliana* lines [16], wild grape accessions with collection sites [27], or human panels [13].

### 14.7.2 Tools

Useful tools include Weir and Cockerham’s estimator of FST [6], Mantel and Rousset regressions [8], EEMS [14], conStruct for continuous and discrete structure [29], BEDASSLE for environment versus distance [21], and STRUCTURE or ADMIXTURE used with care [30, 31, 32].

### 14.7.3 Analysis

(1) Compute pairwise FST/(1 − FST) between sampling sites and regress it on distance or log distance [8]. (2) Fit models with both continuous and discrete structure before naming clusters [29]. (3) Test environment against geography [21]. The script [`scripts/ch14_population_structure_figures.py`](../scripts/ch14_population_structure_figures.py) computes the equilibrium FST/(1 − FST) for a stepping-stone and an island model (Figure 14.2).

### 14.7.4 What would break the theory

Isolation by distance would fail in species with limited dispersal that show no relation of genetic to geographic distance at equilibrium. For the shifting balance theory, a decisive test would be a documented case where an adaptation needed drift in a small deme and then spread across the species.

## 14.8 Recent discoveries, 2015–2026

### 14.8.1 Inversions and supergenes in structured populations

In 2006, Kirkpatrick and Barton showed in a theoretical model that an inversion capturing locally adapted alleles between exchanging or hybridising populations can spread by suppressing recombination without needing drift or epistasis, and can be stabilised at intermediate frequency if it captures recessive deleterious mutations [61]. Recent reviews report that inversions are taxonomically widespread, often old and large, and commonly linked to phenotypes including mating systems, social organisation, environmental adaptation and reproductive isolation, with balancing selection commonly facilitating their maintenance [62]. Inversions also evolve through new mutations, within-arrangement recombination and gene flux between arrangements, while divergent selection, balancing selection or both maintain polymorphisms with roles that vary over an inversion’s lifetime and distribution [63]. Resequencing 1,506 wild sunflowers across three species (*Helianthus annuus*, *H. petiolaris* and *H. argophyllus*) identified 37 non-recombining haplotype blocks of 1–100 Mbp linked to ecological traits, soil and climate, including a 77-day flowering difference in *H. argophyllus* [67]. In deer mice (*Peromyscus maniculatus*), a 41-megabase inversion linked to tail length and coat colour reaches 90% frequency in the forest ecotype, decreases across a habitat transition and is absent from the prairie ecotype, with divergent selection implicated despite high gene flow [68]. In the butterfly *Heliconius numata*, mimicry superalleles originated from an introgressed chromosomal inversion maintained in balanced polymorphism [70]. In *Solenopsis* fire ants, phylogenies of 365 haploid males showed that a colony-organisation supergene variant evolved in one species and spread repeatedly to others via introgressive hybridisation [69]. Simulations further indicate that private recessive deleterious mutations on both arrangements can generate overdominance and non-adaptive divergence while degrading homokaryotype fitness [66]. Together, these results suggest that large non-recombining blocks can shape local patterns of differentiation across habitats and could help clarify how coadapted allele combinations persist under gene flow.

### 14.8.2 Spatial structure read from ancient genomes

Prehistoric modern human genomes now document population transformations on every inhabited continent, particularly agricultural expansions in Africa, Europe and Oceania, while recording selection shaping present-day phenotypic diversity [75]. A genome-wide scan of 230 ancient West Eurasians (6500–300 BC) showed that Anatolian Neolithic farmers were members of the source population of Europe’s first farmers and detected selection at loci associated with diet, pigmentation, immunity and height [74]. More than 1,600 imputed ancient genomes later revealed a genomic boundary from the Black Sea to the Baltic separating differentiated Mesolithic hunter-gatherers; farming brought near-total hunter-gatherer replacement in many areas west of this boundary, whereas no substantial ancestry shifts occurred to the east until Yamnaya-related ancestry spread across western Eurasia about 5,000 BP [83]. Using that same dataset of more than 1,600 imputed ancient genomes alongside over 400,000 UK Biobank samples, ancestry-specific polygenic risk scores indicated that height differences between Northern and Southern Europe are associated with differential Steppe ancestry rather than selection [84]. Geostatistical mapping of European Holocene ancient DNA revealed a two-pronged Neolithic farmer expansion, whereas the westward Yamnaya migration proceeded at least twice as fast and coincided with broad-leaf forest reduction [80]. Across 1,785 ancient humans spanning 45,000 years, runs of homozygosity longer than 4 centimorgan showed low rates of first-cousin or closer unions across most populations and a marked decay in background parental relatedness coinciding with or shortly after sedentary agriculture [81]. Nonparametric methods now infer unified genealogies of modern and ancient human genomes to constrain relationships and estimate ancestral geographical locations [82]. These time-series studies suggest that modern spatial genetic gradients can reflect prehistoric turnovers and demographic changes, so ancient genomes could help clarify how closely natural populations approach equilibrium isolation by distance.

## 14.9 Common mistakes

- Converting FST into a number of migrants per generation [20].
- Reading STRUCTURE or ADMIXTURE clusters as real populations when the data reflect isolation by distance or drift [29, 32].
- Ignoring the effect of uneven sampling on the number of clusters [28].
- Using a non-spatial island model as the null for tests of hierarchy (see [Appendix B](appendix-b-methods-distances-gene-flow-frequency-spectrum.md), section B.4.2) or outlier loci (section B.4.5) when there is isolation by distance [33].
- Reading gradients in principal components as evidence of past migrations; similar patterns arise from continuous spatial variation alone [34].

## 14.10 Open questions

### 14.10.1 How can continuous and discrete structure be separated in species sampled unevenly in space?

STRUCTURE does not reliably recover the correct population structure when sampling is uneven [28], whereas conStruct models continuous and discrete structure jointly [29]. Clustered sampling with low dispersal alters common summary statistics, and discretising the landscape in stepping-stone models introduces artefacts that in some cases are exacerbated at higher resolutions [43]. A review highlights gaps in the statistical toolbox of spatial population genetics [44]. Testing joint continuous–discrete models across uneven sampling schemes could help clarify where discrete barriers genuinely exist.

### 14.10.2 How much of differentiation is due to environment rather than distance?

Ecological variation can isolate populations independently of geographic distance [22]. In a survey of 70 gradient studies, 74.3% showed significant isolation by environment, including 37.1% with both environment and distance effects, versus 20.0% showing distance alone, though both adaptive and non-adaptive processes can produce non-random gene flow [47]. Meanwhile, resistance-distance methods can mislead under biased gene flow compared with coalescence-based inference [46]. Methods explicitly modelling continuous, heterogeneous geography could help settle how much differentiation stems from environment.

### 14.10.3 Is there any natural case of a complete shifting-balance process?

Critics concluded that few natural observations are explained better by Wright’s three-phase process than by simpler mechanisms [5], whereas defenders emphasised metapopulation structure and drift-driven conversion of non-additive variance [11]. Deterministic models indicate that phase III is not where the theory’s weaknesses lie [48], and laboratory *Tribolium castaneum* arrays responded to imposed interdemic selection [49], yet small environmental changes can drive deterministic peak shifts more readily than drift [51]. Documenting both a drift-driven peak shift and its spread in nature could help settle this debate.

### 14.10.4 In clonal crops such as grapevine, how should structure be modelled when people, not dispersal, move genotypes?

Cultivated grapevine structure reflects human movement, dense parent–offspring networks among elite cultivars and wild introgression [26], while genomic studies infer either dual domestications in Western Asia and the Caucasus [27] or a single Western Asian domestication with pervasive European wild introgression [57]. Across 2,096 cultivars genotyped at 20 microsatellites, clusters tracked human use, geography, family groups and admixture [56]. Repeatedly sampling the same genetic individual potentially biases population-genetic studies of clonal plants [59]. Clone-filtered, pedigree-aware models could help clarify structure in crops moved by people.

### 14.10.5 Is shifting balance ever needed to explain adaptation?

Although spatially explicit models show that Wright’s process can work under some conditions [19], deterministic models find phase III viable [48] and laboratory *Tribolium castaneum* arrays gain fitness under imposed interdemic selection [49], whether natural adaptation ever needs it remains contested [5]. Several theoretical alternatives bypass drift-driven valley crossing: slight environmental fluctuations enable deterministic peak shifts more readily than drift [51], bottleneck-induced variance increases can produce faster variance-induced peak shifts [50], jointly beneficial mutations at single-gene map distances can fix simultaneously under mass selection in large populations [54], and large asexual populations can cross wide valleys when intermediates are nearly neutral [55]. Waiting for compensatory mutations can also take tens or hundreds of thousands of generations [53]. Measuring fitness landscapes in wild populations could help settle whether shifting balance is ever necessary.

### 14.10.6 How much does a fluctuating environment shape structure?

Population sizes, migration rates, extinction and recolonisation may vary in space and time [52]. Theoretical results show that fluctuations in demographic parameters generally increase the FST of a species, with spatial demographic variation affecting FST much more than temporal variation, and that these properties make some species unsuitable for indirect genetic measures of migration [52]. This adds to the failure of FST ≈ 1/(4Nm + 1) when island-model assumptions break down [20]. Environmental fluctuations can also shift fitness functions enough to allow deterministic peak shifts without drift [51], while bottlenecks altering phenotypic variance can shift mean fitness peaks deterministically [50]. Pairing long-term demographic records with time-series genomic sampling across variable environments could help clarify how strongly fluctuations shape population structure.

### 14.10.7 How can dispersal be estimated reliably from genomes?

Rousset’s regression slope estimates density times the second moment of parental dispersal distance [8]. In POPRES Europeans, shared genetic ancestors drop off exponentially with geographic distance [39]. In Eastern European POPRES samples, diffusion (σ≈50–100 km/gen, last centuries) with accelerating growth can explain exponential block-sharing decay with distance [41]. Varying block lengths can reveal simulated time-varying migration and population sizes and gave an integrated POPRES structure and growth analysis (∼3,000 years) [42]. Florida Scrub-Jay coalescent simulations parameterised by observed dispersal curve, density and immigration accurately reconstructed sex-specific isolation-by-distance patterns [40]. In continuous-geography simulations, low dispersal with clustered sampling led site-frequency-spectrum inference to infer more turbulent histories, despite little average systematic bias [43]. Simulations highlight the need for methods explicitly modelling continuous, heterogeneous geography [46]. Comparing block-sharing and coalescent estimates against direct tracking data in more taxa could help clarify their reliability.

## Figures

![Figure 14.1](../figures/ch14/published/genomes2016_fig3.jpg)

**Figure 14.1.** Genetic and geographic distances between accessions. (A) The trimodal distribution of pairwise genetic distances among accessions. (B) Geographic locations of relicts (red) and non-relicts (blue) in Eurasia and North Africa, with pairs of nearly identical accessions at least 1 km apart connected by green lines. (C) Genetic distances of relict pairs. (D) Genetic distance increases globally with geographic distance for relicts but for non-relicts only over short distances. (E) At regional scales, the rate at which genetic distance scales with geographic distance varies greatly among geographic regions for non-relicts. Reproduced unchanged from Alonso-Blanco C, Andrade J, Becker C, et al. (1001 Genomes Consortium) (2016) 1,135 genomes reveal the global pattern of polymorphism in *Arabidopsis thaliana*. *Cell* 166:481-491, Figure 3. https://doi.org/10.1016/j.cell.2016.05.063. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 14.2](../figures/ch14/fig14_2_isolation_by_distance.png)

**Figure 14.2.** (a) Equilibrium FST/(1 − FST) between demes against distance, from the exact identity-by-descent recursion for 2,000 demes of 50 diploids on a ring: stepping-stone migration to neighbours with m = 0.1 and mutation rate 10⁻⁶ or 5 × 10⁻⁴, and an island model with the same m. The dotted line has Rousset’s slope 1/(4Dσ²) = 0.05. With the higher mutation rate the line bends at distances near σ/√(2u), about 10 steps. (b) How to read the slope. Made with [`scripts/ch14_population_structure_figures.py`](../scripts/ch14_population_structure_figures.py); the calculation is deterministic.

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
