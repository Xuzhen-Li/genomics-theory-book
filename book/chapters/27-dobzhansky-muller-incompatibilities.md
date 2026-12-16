# Chapter 27. Dobzhansky–Muller incompatibilities

**Status: Dobzhansky–Muller incompatibilities as a cause of hybrid sterility and inviability, Verified; faster-than-linear accumulation (the snowball), Partly verified; the evolutionary forces that drive the diverging alleles, Contested.** Two populations that are separated can each fix new alleles that work well on their own genetic background. When the populations meet, the derived alleles from both sides are combined for the first time in hybrids, and some pairs do not work together. No intermediate genotype has to be unfit, so incompatibility can evolve without crossing a fitness valley. Since the 1990s the model has gained population genetic theory, quantitative tests and many cloned incompatibility genes in animals and plants.

Related notes in this repository: [bateson-dobzhansky-muller-incompatibilities](../../theories/bateson-dobzhansky-muller-incompatibilities/THEORY.md), [orr-snowball-incompatibilities](../../theories/orr-snowball-incompatibilities/THEORY.md), [orr-turelli-2001-dmi-waiting-time](../../theories/orr-turelli-2001-dmi-waiting-time/THEORY.md), [coyne-orr-time-course-of-isolation](../../theories/coyne-orr-time-course-of-isolation/THEORY.md), [haldane-rule](../../theories/haldane-rule/THEORY.md), [rieseberg-complementary-gene-hybrid-speciation](../../theories/rieseberg-complementary-gene-hybrid-speciation/THEORY.md), [gavrilets-1999-holey-landscape-dynamics](../../theories/gavrilets-1999-holey-landscape-dynamics/THEORY.md), [gavrilets-2000-parapatric-waiting-time](../../theories/gavrilets-2000-parapatric-waiting-time/THEORY.md), [kondrashov-2003-structured-dmi](../../theories/kondrashov-2003-structured-dmi/THEORY.md), [lynch-force-2000-dls](../../theories/lynch-force-2000-dls/THEORY.md).

## 27.1 Statement and history

### 27.1.1 Statement of the theory

The model is named after Dobzhansky and Muller. Speciation often results from the accumulation of “complementary genes”, genes that have no deleterious effect within a species but cause inviability or sterility when brought together with genes from another species [1]. Orr modelled this process and found that the number of incompatibilities rises much faster than linearly with time, so that the probability of speciation increases at least as fast as the square of the time since separation. He also showed that all hybrid incompatibilities must initially be asymmetric, that derived alleles cause hybrid problems far more often than ancestral alleles, and that complex incompatibilities among three or more loci are easier to evolve than pairwise ones [1].

Although speciation research has largely assumed that reproductive isolation stems from fixed, divergent alleles, a 2012 review noted that many studies demonstrate substantial heritable polymorphism within species for hybrid incompatibility, termed variable reproductive isolation [68]. A 2020 review further outlined three roles for intrinsic postzygotic barriers across speciation: reducing gene exchange between sympatric species pairs, evolving early between recently diverged populations or incipient species, and promoting subsequent isolation through processes such as reinforcement [61].

### 27.1.2 History and key papers

Orr and Turelli described the stochastic accumulation of incompatibilities over time, including the variable number of substitutions and of their effects, and derived waiting times to speciation; their analysis of *Drosophila* and *Bombina* data suggested that the probability that two diverged sites contribute to hybrid sterility or inviability is very small, of the order of 10⁻⁶ or less [2]. A two-locus model distinguished interactions between heterozygous loci, between heterozygous and homozygous or hemizygous loci, and between homozygous loci, which links the model to Haldane’s rule and the large X effect [3]. Coyne and Orr’s comparative data from 119, then 171, *Drosophila* hybridizations showed that postzygotic isolation increases with divergence time and appears first in hybrid males [4, 5].

In 2014, Seehausen and colleagues reviewed how genomic approaches investigate the genome-wide effects of accumulating reproductive isolation and translate speciation theory into testable genomic hypotheses [46]. Beyond the first two species groups tested for the snowball effect, a 2015 study evaluated the snowball prediction for hybrid male sterility among house mouse subspecies using comparative QTL mapping [56]. In 2021, Matute and Cooper revisited Coyne and Orr’s five comparative questions thirty years on, identifying results that remain well supported and others that seem less robust with new data while noting a continued bias towards *Drosophila* and other model systems [59].

## 27.2 What the theory predicts

### 27.2.1 Snowball

The number of incompatibilities should increase at least with the square of divergence (Figure 27.2) [1, 2]. Comparative QTL mapping in house mouse subspecies concluded that hybrid male sterility loci have snowballed [56], while pairwise crosses across all nine extant species of the *Drosophila melanogaster* subgroup found that hybrid sterility evolves faster than hybrid inviability [58].

### 27.2.2 Derived alleles are involved

Incompatibilities should involve alleles that are derived in each lineage, and should be asymmetric at first [1]. In an alternative modelling framework based on Fisher’s geometric model, Fraïsse and colleagues showed that modified fitness landscapes can also generate “speciation genes” with strong deleterious effects, complex epistasis and asymmetry [60].

### 27.2.3 Two or more loci

Hybrid failure should map to interacting loci, not to single genes [6, 7]. In whole-genome simulations of hybridising species in secondary contact, Lindtke and Buerkle found that intergenomic incompatibilities and intragenomic interactions arising from genetic pathways differed substantially in their effects on species integrity and genomic heterogeneity [54].

### 27.2.4 Rare per pair

Any one pair of diverged sites should rarely be incompatible [2].

### 27.2.5 Gene flow erodes them

With migration, neutral incompatibilities cannot be maintained; selection is needed to keep them [8]. In whole-genome simulations, intergenomic incompatibilities broke down rapidly by recombination and maintained genome-wide differentiation only under very limited conditions, whereas intragenomic pathway interactions maintained species-specific differences even under high migration rates [54].

## 27.3 Evidence for

### 27.3.1 The snowball in flies and tomatoes

In two pairs of *Drosophila* species, the number of genes involved in postzygotic isolation increases at least as fast as the square of the number of substitutions [9]. Between *Solanum* species, hybrid seed sterility QTL accumulate faster than linearly, while QTL for traits unrelated to sterility do not [10]. In F2 intercrosses between two pairs of house mouse subspecies, QTL partitioning supported a snowball for hybrid male sterility on autosomes and overall under heuristic overlap, though an alternative combined approach favoured linear accumulation on the X chromosome [56].

### 27.3.2 Interacting genes in *Drosophila*

*Lethal hybrid rescue* diverged in *D. simulans* and interacts with *Hybrid male rescue*, which diverged in *D. melanogaster*, to kill F1 hybrid males [6]. A nuclear pore protein gene that causes hybrid inviability evolved by positive selection in both lineages [11]. The *Odysseus* homeobox at a hybrid male sterility locus evolved faster in the past half million years than in the preceding 700 million [12]. *Overdrive* causes both male sterility and segregation distortion in hybrids between subspecies of *D. pseudoobscura* [13]. High-resolution mapping between *Drosophila mauritiana* and *D. simulans* likewise revealed a high density of X-linked hybrid male sterility incompatibilities accompanied by a dearth of gene flow on the X chromosome [53].

### 27.3.3 Gene duplication and loss

Movement of the male fertility gene *JYAlpha* to another chromosome in the *D. simulans* lineage leaves some hybrids with no copy, giving reproductive isolation without sequence evolution [14]. In Arabidopsis, divergent fates of duplicate genes cause recessive embryo lethality between strains [15]; in rice, reciprocal loss of the duplicated *DOPPELGANGER* genes in indica and japonica makes pollen nonfunctional [16]; in *Mimulus*, hybrids die when they lack a functional copy of the duplicated photosynthetic gene *pTAC14* (Figure 27.1) [17].

### 27.3.4 Immune genes in plants

About 2% of intraspecific crosses in *A. thaliana* give hybrid necrosis, caused by epistatic interactions that trigger autoimmune responses, in one case involving an NB-LRR gene [7]. Testing thousands of F1 hybrids found a few incompatibility hotspots, often in NLR gene clusters, such as *DANGEROUS MIX2* [18]. A 2016 review of plant hybrid incompatibilities, drawing mainly on *Arabidopsis* and rice, noted that recent work suggests they can arise as by-products of coevolution with invasive microbes in nature or with selfish genomic elements [65].

### 27.3.5 Rice sterility loci

At *S5*, indica and japonica alleles differ by two nucleotides, and a wide-compatibility allele allows fertile hybrids [19]; the locus is a killer–protector system of three linked genes [20]. Hybrid male sterility at *Sa* results from interaction between divergent alleles of two adjacent genes [21]. Between wild-type and domestic rice, a mapped sterility QTL encodes two open reading frames expressed during gametogenesis: a toxin that affects pollen development and an antidote required for pollen viability [64].

### 27.3.6 Genome scans of hybrid zones

In naturally hybridizing swordtail fish, hundreds of pairs of unlinked regions are in linkage disequilibrium and probably contribute to reproductive isolation [22]. In replicate natural hybrid populations of swordtail fish, ancestry from the minor parent occurs in genomic regions with higher recombination rates and fewer potentially deleterious genes [51], and across three *Heliconius* butterfly species recombination rate variation predicts introgression rates [50].

## 27.4 Evidence against, and difficulties

### 27.4.1 Incompatibilities segregate within species

In *D. melanogaster* recombinant inbred lines, any two haploid genomes are expected to carry 1.15 pairs of epistatically interacting alleles, so the raw material for isolation need not arise in allopatry [23]. Hybrid necrosis within *A. thaliana* points the same way [7, 18]. In a 2012 review, Cutter termed such heritable within-species polymorphism variable reproductive isolation [68], and in a natural *Mimulus guttatus* population the *hms1* hybrid male sterility allele rose to intermediate frequency under strong natural selection [62].

### 27.4.2 What drives the divergence?

Many speciation genes show positive selection [11, 12], but reviews conclude that the first steps of hybrid dysfunction are not necessarily adaptive [24] and that much of the divergence may come from mutational mechanisms or genetic conflict rather than ecological adaptation [25]. Duplication and drift play important roles in plants [17, 26]. In *Mimulus guttatus* × *M. nasutus*, fertility-restorer alleles (*Rf1*/*Rf2*) show signatures suggesting a recent sweep alongside a local mitochondrial male-sterility gene [45], whereas in *Drosophila* a drive element migrated between species and undermined hybrid sterility evolution [53].

### 27.4.3 Not all isolation is genic

In plants, translocations cause severe F1 sterility by disrupting meiosis, and inversions contribute by suppressing recombination [26]. Genomic heterogeneity in differentiation and divergence can also be produced or modified by background selection, selective sweeps, variation in recombination and mutation rates, and heterogeneous gene density rather than barrier loci alone [49].

### 27.4.4 Gene flow

In a continent–island model, neutral incompatibilities cannot be maintained with gene flow, and the maximum migration rate depends on selection [8]. A 2014 reanalysis of five species pairs found reduced diversity rather than higher absolute divergence in previously identified genomic islands, and IMa2 simulations further suggested that inferences of gene flow may be incorrect in many comparisons [47].

### 27.4.5 Plant speciation genes are often polymorphic

Most candidate speciation genes in plants show polymorphism within species, unlike in animals [27]. In a polymorphic *Mimulus guttatus* population, a 320-kb region containing the *hms1* incompatibility allele rose to intermediate frequency by strong natural selection [62], while a 2014 genomic study documented ongoing, bidirectional introgression between *M. guttatus* and *M. nasutus* [67].

## 27.5 Status and reasoning

### 27.5.1 Status label and its reasons

**Incompatibilities as a cause of hybrid sterility and inviability: verified.** Interacting loci have been cloned in *Drosophila* [6, 11, 14], *Arabidopsis* [7, 15], rice [16, 20, 21] and *Mimulus* [17], as the model requires. **The snowball: partly verified,** because the two explicit tests support it [9, 10] but are few. **The forces behind divergence: contested,** with evidence for adaptation, conflict, duplication and drift [24, 25, 26].

### 27.5.2 What would change the verdict

The verified status of Dobzhansky–Muller incompatibilities would be weakened if repeated genetic mapping attributed hybrid failure to single loci carrying ancestral alleles rather than interacting loci. Moving the snowball from partly verified towards verified or rejected depends on independent comparative tests outside the current literature bias towards *Drosophila* and other model systems [59]; repeated findings of linear accumulation with divergence would count against it. Reassessing the contested forces behind divergence is constrained by sparse empirical data on multi-gene and rapidly evolving incompatibilities, although natural hybrid systems such as a three-gene respiratory complex I incompatibility in swordtail fish now provide direct tests [43]. Evaluating models that combine positive and negative gene interactions [57] and determining how often intrinsic barriers evolve early in speciation [61] could further clarify the balance of forces.

## 27.5a Speciation with gene flow and the landscape

### 27.5a.1 Limits to incompatibilities in a continent–island model

As described in section 27.4, in a continent–island model neutral incompatibilities cannot be maintained with gene flow, and the maximum migration rate depends on selection [8]. The rest of this section takes up related cases: holey adaptive landscapes and parapatric waiting times, when populations are spatially subdivided or exchange migrants [30, 31]; the number of interactions per allele in a spatially structured population [32]; and, in isolated populations, incompatibilities produced by complementary loss of duplicate-gene copies [33].

### 27.5a.2 Holey adaptive landscapes

Gavrilets introduced a dynamical theory of speciation on a **holey adaptive landscape**, defined as a fitness landscape in which relatively infrequent well-fit combinations of genes form a contiguous set that extends throughout genotype space [30]. On such a landscape, populations can diverge by mutation and random genetic drift, and pre- and postmating reproductive isolation arise as a consequence of cumulative genetic change across allopatric, parapatric, peripatric and vicariance scenarios [30]. Rapid speciation, including the simultaneous emergence of several new species, is a plausible outcome in a population subdivided into many small subpopulations, even when subpopulations exchange several individuals per generation, and selection for local adaptation is not necessary [30]. Compared with the continent–island analysis by Bank and colleagues, cited in section 27.4, the two studies start from different assumptions: Bank and colleagues analysed a continent–island model in which the maximum gene-flow rate is limited by exogenous selection and maintenance of neutral DMIs is impossible [8]; Gavrilets modelled a holey adaptive landscape, on which isolation is a consequence of cumulative genetic change and selection for local adaptation is not required [30].

### 27.5a.3 Parapatric waiting times

For parapatric speciation under weak migration and weak mutation, Gavrilets modelled the average genetic distance between residents and immigrants as a biased random walk under the classical Dobzhansky model and its multilocus extensions [31]. If a small number of genetic changes suffices for complete isolation, mutation and drift alone can produce speciation on a timescale of 10 to 1,000 times the inverse of the mutation rate across the isolation loci, and even relatively weak selection for local adaptation can dramatically shorten that waiting time [31]. The transition itself, when intermediate forms are present, lasts orders of magnitude less than the overall waiting time, and its duration is of order one over the mutation rate across a wide range of parameters. Parapatric speciation is generally expected to be triggered by environmental change [31].

### 27.5a.4 Reading these models in cultivated plants

Chapters 2 and 12 describe grapevine histories that include domestication, later movement with introgression from wild grapes, and clonal propagation of cultivars. Those histories should not be read as subdivided wild demes walking a holey ridge, or as a weak-migration parapatric walk.

### 27.5a.5 Structured accumulation of incompatibilities

In a spatially structured population, the rate at which DMIs accumulate depends strongly on how many negative interactions an allele can have [32]. Kondrashov’s simple deterministic analysis predicts that if an allele can be incompatible with alleles at only one other locus, incompatibilities accumulate linearly with time [32]. If an allele can participate in multiple pairwise incompatibilities with alleles at different loci, the expected number of incompatibilities eventually increases quadratically [32]. This result is distinct from Orr’s snowball of complementary genes in allopatry [1]: it concerns a spatially structured population and the number of interactions per allele [32]. A test in grapevine would need to separate spatial divergence from clonal identity by descent, and from later movement or multiple origins of the kind noted above.

### 27.5a.6 Incompatibilities from duplicate genes

Lynch and Force proposed that duplicate genes and other genomic redundancies provide a substrate for interspecific incompatibilities in isolated populations through **divergent resolution** [33]. When an ancestral gene is present as two copies, one isolated population can lose function in one copy while the other population loses function in the second copy at a different chromosomal location; hybrid gametes can then lack any functional gene for that pair [33]. Because each population retains a working copy, these incompatibility factors can accumulate with essentially no within-population fitness loss even though they arise from degenerative mutations, and no change in the mode of gene action in hybrid backgrounds is required [33]. Lynch and Force argued that the model is plausible because most genomes contain many gene duplicates whose turnover is common and ongoing, and many genes have complex regulatory regions that facilitate divergent resolution in sister taxa [33]. Related cases in *Arabidopsis*, rice and *Mimulus* are described in section 27.3 [15, 16, 17]. In grapevine, a test for divergent resolution would need to separate recent duplicates at different chromosomal locations from ohnologs (paralogs retained from whole-genome duplication), which the genome paper interpreted as evidence of an ancient hexaploidization [34], and to filter out clonal identity by descent and nursery hybrids.

## 27.6 Plants, crops and grapevine

### 27.6.1 Plant speciation genes

Of 41 candidate plant speciation genes, 8 contribute to hybrid inviability and 25 to hybrid sterility; disease resistance genes underlie hybrid necrosis and chimeric mitochondrial and pentatricopeptide repeat genes underlie cytoplasmic male sterility [27]. Conflict and coevolution, duplication and drift all contribute to plant genic incompatibilities [26]. In *Mimulus guttatus* × *M. nasutus*, fertility restorers suppressing a local mitochondrial male-sterility gene show signatures consistent with local selection [45], while a 2020 review notes that whole-genome duplication is also implicated in plant adaptation and speciation [66].

### 27.6.2 Rice breeding

The indica–japonica barrier involves *S5* [19, 20], *Sa* [21] and *DPL1/DPL2* [16]. The wide-compatibility allele of *S5* lets breeders make fertile inter-subspecific hybrids [19]. In crosses between wild-type and domestic rice, a toxin–antidote sterility locus encoded by two gametogenesis-expressed open reading frames likewise creates a barrier that can prevent beneficial wild genes from moving into domestic varieties [64].

### 27.6.3 Grapevine

American wild grapes include hybrid species such as *V.* × *champinii* and *V.* × *doaniana*, and genome-wide SNPs show gene flow even between distantly related species; glacial cycles may have brought interfertile taxa into contact [28]. American grapes are an important resource for biotic and abiotic resistance [28]. Interfertility among *Vitis* species suggests that few strong incompatibilities have accumulated between them, or that they are rarely expressed; this has not been tested directly.

### 27.6.4 Sterile clonal crops

Cultivated bananas are sterile, parthenocarpic and mostly triploid hybrids propagated from clones, with multiple origins from wild hybrids between two ancestral species [29]. In clonal crops, sterility does not stop propagation, so hybrid incompatibility is a barrier to breeding rather than to the crop.

## 27.7 How to test it with public data

### 27.7.1 Data

Public datasets suitable for testing the model include segregation data from F2 and recombinant inbred populations [16, 23], hybrid zone genomes [22], QTL maps from introgression lines of species pairs at different levels of divergence [9, 10], and genome-wide SNPs for admixture in *Vitis* [28].

### 27.7.2 Tools

Useful analyses include tests of independence between unlinked markers to find interacting loci [16, 23], linkage disequilibrium scans in hybrid populations [22], and admixture graphs and f-statistics [28].

### 27.7.3 Analysis

(1) Look for two-locus genotype ratio distortion in mapping populations [23]. (2) Count incompatibility QTL in species pairs of increasing divergence and fit linear and quadratic models [10]. (3) For cloned loci, determine which alleles are derived [1]. The script [`scripts/ch27_dmi_figures.py`](../scripts/ch27_dmi_figures.py) computes the expected number of pairwise incompatibilities as divergence grows (Figure 27.2).

### 27.7.4 What would refute it

The theory would be refuted by hybrid failure mapping to single loci with ancestral alleles, or by a linear rise of incompatibilities with divergence in many independent tests.

## 27.8 Recent discoveries, 2015–2026

### 27.8.1 Mitochondrial–nuclear incompatibilities

In 2012, Burton and Barreto reviewed why mitochondrial DNA (mtDNA), though comprising ≪0.01% of an organism’s genetic material, may contribute disproportionately to hybrid incompatibilities: essentially all mtDNA functions—oxidative phosphorylation, mitochondrial protein synthesis, transcription and replication—require nuclear-encoded proteins, and in metazoans high substitution rates, absent recombination and small effective population sizes may favour compensatory nuclear evolution [35]. A 2018 review highlighted how partitioning genes between nuclear and cytoplasmic (mitochondrial and plastid) genomes creates chimeric enzyme complexes that illuminate correlated sequence changes and subunit recruitment [39].

Detailed genomic tests come from the intertidal copepod *Tigriopus californicus*. Across a reference genome (~190 megabases, 12 scaffolds, ~15,500 protein-coding genes) and seven re-sequenced populations, Barreto and colleagues reported extreme mtDNA divergence alongside elevated evolutionary rates and positive selection in nuclear genes predicted to interact with mtDNA and its encoded products, supporting compensatory nuclear evolution [37]. Pool-seq across three reciprocal crosses of *T. californicus*, which lacks sex chromosomes, suggested that mito-nuclear incompatibilities are more common than nuclear-nuclear incompatibilities overall [38]. In reciprocal F2 hybrids of *T. californicus*, mitochondria from high-fitness hybrids showed approximately two-fold greater in vitro ATP synthesis rates than those from low-fitness hybrids, and significant maternal nuclear-allele biases occurred on 5 of 12 chromosomes in high-fitness hybrids of both crosses, suggesting that matching mitonuclear genotypes are critical for high fitness [36].

In naturally hybridising swordtail fish, Moran and colleagues described a lethal mitonuclear incompatibility involving three genes whose proteins physically contact one another in respiratory complex I: homozygotes for mismatched combinations failed to complete embryonic development or died as juveniles, heterozygotes showed reduced complex I function and unbalanced mitochondrial proteome representation, survival effects were non-additive, and the genes showed accelerated evolution and evidence of interspecific transfer via hybridisation [43]. In plants, first-generation hybrids between populations of an herbaceous species showed up to 92% fitness reduction, with asymmetric survival isolation caused by cytonuclear incompatibility linearly related to chloroplast genetic distance, alongside separate germination incompatibilities [44]. In *Mimulus guttatus* × *M. nasutus*, linked fertility restorers (*Rf1*/*Rf2*) showed elevated FST, high local linkage disequilibrium and distinct haplotype structure where a local mitochondrial male-sterility gene occurs, suggesting a recent sweep driven by cytonuclear conflict [45].

Conceptually, Hill proposed in 2016 that mitonuclear coevolution in isolated populations creates between-population incompatibilities and that adaptive mitochondrial divergence can initiate animal speciation, proposing a coadapted mitonuclear genotype as defining a metazoan species [40]. In 2019, Hill proposed that local adaptation, escape from mutational load or endosymbionts could theoretically reconcile rampant mitochondrial introgression with this mitonuclear compatibility species concept [42]. A 2020 review concluded that although empirical evidence across diverse eukaryotes supports mitonuclear compensatory coevolution, its ubiquity and importance remain debated [41].

### 27.8.2 Speciation and gene flow in genomes

In 2014, Seehausen and colleagues reviewed the emerging field of speciation genomics, outlining how genomic approaches examine the genome-wide effects of accumulating reproductive isolation and genomic properties influencing speciation, and identifying gaps between theory and data [46]. Two 2017 reviews cautioned against equating regions of elevated differentiation directly with barriers to gene flow. Wolf and Ellegren noted that such signatures can arise through processes unrelated to reproductive isolation, such as linked selection [48]. Ravinet and colleagues likewise reviewed how background selection, selective sweeps, variation in recombination and mutation rates, and heterogeneous gene density can produce or modify heterogeneous genomic landscapes, complicating efforts to isolate barrier loci [49].

Empirical whole-genome studies in naturally hybridising taxa have tested how selection and recombination shape introgression. Across whole genomes of 92 individuals from three *Heliconius* butterfly species (*H. melpomene*, *H. cydno* and *H. timareta*), Martin and colleagues showed that recombination rate variation predicts introgression rates and that longer chromosomes with lower recombination rates produce stronger barriers on average than shorter ones, implying highly polygenic species barriers [50]. Using a fine-scale genetic map across replicate natural hybrid populations of swordtail fish, Schumer and colleagues found that ancestry from the minor parent occurs in genomic regions with higher recombination rates and fewer potentially deleterious genes, resembling patterns of Neanderthal ancestry in human genomes [51]. Genome-wide association and admixture mapping in naturally hybridising swordtail fish also identified potentially causative incompatibility mutations underlying malignant melanoma absent from parental populations, suggesting that different lineages carry distinct genes interacting with the same candidate gene [52]. Between *Drosophila mauritiana* and *D. simulans*, Meiklejohn and colleagues found a high density of X-linked hybrid male sterility incompatibilities and a dearth of gene flow on the X chromosome, yet a known drive element recently migrated between species and reduced local sequence divergence, undermining hybrid sterility evolution [53].

Modelling studies have examined when incompatibilities persist or sort under gene flow. In whole-genome simulations of secondary contact, Lindtke and Buerkle found that intergenomic incompatibilities broke down rapidly by recombination and maintained genome-wide differentiation only under very limited conditions, whereas intragenomic pathway interactions maintained species-specific differences even under high migration while permitting extensive introgression elsewhere [54]. In two- and four-locus models of an isolated hybrid population from a single hybridisation event, Blanckaert and Bank identified a “Goldilocks zone” of specific linkage architectures and intermediate recombination rates in which reciprocal sorting of Dobzhansky–Muller incompatibilities made hybrid speciation highly probable, depending strongly on linkage architecture, hybrid population size and initial parental contributions [55].

## 27.9 Common mistakes

- Thinking that a hybrid incompatibility must start as a fitness valley; the model needs none [1].
- Assuming incompatibilities arise only between species; they segregate within species too [18, 23].
- Treating every hybrid sterility as genic; chromosomal rearrangements also cause it [26].
- Reading positive selection at a speciation gene as proof that adaptation caused isolation [24].

## 27.10 Open questions

### 27.10.1 How common is the snowball beyond the few tested pairs?

Explicit empirical tests of the snowball effect remain scarce: beyond the early tests in *Drosophila* species pairs [9] and *Solanum* species [10], comparative QTL mapping in house mouse subspecies concluded that hybrid male sterility loci have snowballed, although one combined analysis favoured linear accumulation on the X chromosome [56]. A 2021 review noted that comparative speciation literature remains biased towards *Drosophila* and other model systems [59]. Mapping incompatibilities across additional independent clades at graded divergence times could help resolve how generally the snowball holds.

### 27.10.2 Are most incompatibilities by-products of adaptation, conflict or drift?

Reviews concluded that early substitutions behind hybrid dysfunction are not necessarily adaptive [24] and may stem from mutational mechanisms or genetic conflict rather than ecological adaptation [25]. Empirical findings remain mixed: cytonuclear conflict is implicated in a putative sweep at *Mimulus* fertility restorers [45], transposable elements are often associated with hybrid defects [63], and a *Drosophila* drive element that crossed species boundaries undermined hybrid sterility evolution [53]. Systematic population-genetic tests across unbiased sets of incompatibility loci could help clarify the relative roles of adaptation, conflict and drift.

### 27.10.3 Why do plant speciation genes often remain polymorphic within species?

Unlike animal examples, most candidate speciation genes identified in plants are polymorphic within species [27], an instance of what Cutter in 2012 termed variable reproductive isolation [68]. In a polymorphic *Mimulus guttatus* population, strong natural selection elevated a 320-kb region containing the *hms1* incompatibility allele to intermediate frequency [62], while a 2014 genomic study of *M. guttatus* and *M. nasutus* documented ongoing bidirectional introgression [67]. Distinguishing ongoing selective sweeps, balancing selection and introgression across plant incompatibility loci could help clarify why fixed differences are less frequent.

### 27.10.4 How are incompatibilities kept in the face of gene flow?

In a continent–island model, neutral incompatibilities cannot persist under gene flow without selection [8], yet naturally hybridising swordtail fish maintain hundreds of unlinked regions in linkage disequilibrium [22]. Genome scans show that recombination rate shapes introgression barriers in *Heliconius* butterflies [50] and minor-parent ancestry in swordtail hybrids [51]. Simulations suggest that intragenomic pathway interactions resist high migration better than intergenomic incompatibilities [54], and models identify linkage architectures allowing reciprocal sorting [55]. Measuring migration, linkage and selection jointly in natural hybrid zones could help settle which architectures persist.

### 27.10.5 How fast does the snowball grow in nature?

Even where incompatibilities accumulate faster than linearly, their pace across traits, chromosomes and clades remains uncertain. Faster-than-linear buildup has been reported in *Drosophila* [9] and for *Solanum* seed sterility QTL [10], whereas house mouse QTL mapping supported a snowball on autosomes but favoured linear accumulation on the X chromosome under one combined approach [56]. Across all nine extant species of the *Drosophila melanogaster* subgroup, postmating-prezygotic isolation evolved faster than hybrid inviability but slower than premating isolation, and hybrid sterility evolved faster than hybrid inviability [58]. In addition, a model incorporating positive and negative gene interactions from 10,000 yeast mutations captures both heterosis and postzygotic isolation [57], while comparative data remain biased towards model organisms [59]. Comparable mapping across additional non-model lineages could help clarify how fast incompatibilities accumulate in nature.

### 27.10.6 Which incompatibilities arise first?

Classical theory predicts that initial incompatibilities are asymmetric and involve derived alleles [1], with a very low incompatibility probability per pair of diverged sites [2], yet which genetic types arise first in nature remains open. A 2020 review outlined how intrinsic postzygotic barriers, including less obvious incompatibilities, can evolve early between recently diverged populations or incipient species [61]. In *Mimulus guttatus*, strong natural selection has elevated the *hms1* incompatibility allele to intermediate frequency within a single polymorphic population [62]. Theoretical models also differ in their predictions: modified Fisher’s geometric models generate strong-effect “speciation genes” and conflicting accumulation rates [60], whereas a model with both positive and negative gene interactions accounts for an early heterosis phase before declining hybrid fitness [57]. Fine-mapping barriers between very young population pairs could help settle which incompatibilities arise first.

### 27.10.7 What role do transposable elements and drive play in hybrid incompatibility?

Reviews point to genetic conflict as a source of hybrid dysfunction [25], including in plants [26], while questioning whether early steps are necessarily adaptive [24]; yet the overall contribution of meiotic drive and transposable elements (TEs) remains uncertain. A 2018 review found that TEs are often associated with hybrid defects that might preclude species fusion, though their role had not been systematically evaluated and their involvement outside postzygotic isolation remains relatively unknown [63]. Selfish elements clearly underlie specific barriers: a wild–domestic rice sterility QTL encodes a pollen toxin and antidote [64], and cytonuclear conflict is supported by sweep signatures at *Mimulus* fertility restorers [45]. However, between *Drosophila mauritiana* and *D. simulans*, a drive element recently migrated across species and undermined hybrid sterility evolution [53]. Systematic surveys across diverse hybridising clades could help resolve how often selfish elements and TEs build lasting isolation.

## Figures

![Figure 27.1](../figures/ch27/published/zuellig2018_fig7.png)

**Figure 27.1.** Hypothetical model for the evolution of pTAC14. Prior to gene duplication the ancestral M. guttatus-like population harbored genetic variation for pTAC14 at hl13 (different colored boxes represent genetic variation at pTAC14). During speciation, M. nasutus acquired a copy of pTAC14 harboring ‘blue’ variation (left). Similarly, the M. guttatus-specific duplication involved a closely related ‘blue’ pTAC14 variant. Contemporary variation within M. nasutus and pTAC14 variants located at hl14 resemble one another genetically due to common ancestry, while pTAC14 variants at hl13 in M. guttatus likely continue to harbor considerable genetic variation, including variants that contain functional (IM62) and non-functional (DPR102-gutt) variants. Reproduced unchanged from Zuellig MP, Sweigart AL (2018) Gene duplicates cause hybrid lethality between sympatric species of *Mimulus*. *PLoS Genetics* 14:e1007130, Figure 7. https://doi.org/10.1371/journal.pgen.1007130. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 27.2](../figures/ch27/fig27_2_dmi_snowball.png)

**Figure 27.2.** (a) Expected number of pairwise incompatibilities, p·K(K − 1)/2, after K substitutions, for per-pair probabilities p = 0.002 and 0.001, compared with linear accumulation scaled to the same count at K = 100. The values of p are far larger than the estimates of Orr and Turelli [2], to make the curvature visible, and are illustrative. (b) What the model shows. Made with [`scripts/ch27_dmi_figures.py`](../scripts/ch27_dmi_figures.py); the calculation is deterministic.

## References

1. Orr HA (1995) The population genetics of speciation: the evolution of hybrid incompatibilities. *Genetics* 139:1805-1813. https://doi.org/10.1093/genetics/139.4.1805
2. Orr HA, Turelli M (2001) The evolution of postzygotic isolation: accumulating Dobzhansky-Muller incompatibilities. *Evolution* 55:1085-1094. https://doi.org/10.1111/j.0014-3820.2001.tb00628.x
3. Turelli M, Orr HA (2000) Dominance, Epistasis and the Genetics of Postzygotic Isolation. *Genetics* 154:1663-1679. https://doi.org/10.1093/genetics/154.4.1663
4. Coyne JA, Orr HA (1989) Patterns of speciation in Drosophila. *Evolution* 43:362-381. https://doi.org/10.1111/j.1558-5646.1989.tb04233.x
5. Coyne JA, Orr HA (1997) “Patterns of speciation in Drosophila” revisited. *Evolution* 51:295-303. https://doi.org/10.1111/j.1558-5646.1997.tb02412.x
6. Brideau NJ, Flores HA, Wang J, et al. (2006) Two Dobzhansky-Muller Genes Interact to Cause Hybrid Lethality in Drosophila. *Science* 314:1292-1295. https://doi.org/10.1126/science.1133953
7. Bomblies K, Lempe J, Epple P, et al. (2007) Autoimmune Response as a Mechanism for a Dobzhansky-Muller-Type Incompatibility Syndrome in Plants. *PLoS Biology* 5:e236. https://doi.org/10.1371/journal.pbio.0050236
8. Bank C, Bürger R, Hermisson J (2012) The Limits to Parapatric Speciation: Dobzhansky–Muller Incompatibilities in a Continent–Island Model. *Genetics* 191:845-863. https://doi.org/10.1534/genetics.111.137513
9. Matute DR, Butler IA, Turissini DA, et al. (2010) A Test of the Snowball Theory for the Rate of Evolution of Hybrid Incompatibilities. *Science* 329:1518-1521. https://doi.org/10.1126/science.1193440
10. Moyle LC, Nakazato T (2010) Hybrid Incompatibility “Snowballs” Between Solanum Species. *Science* 329:1521-1523. https://doi.org/10.1126/science.1193063
11. Presgraves DC, Balagopalan L, Abmayr SM, et al. (2003) Adaptive evolution drives divergence of a hybrid inviability gene between two species of Drosophila. *Nature* 423:715-719. https://doi.org/10.1038/nature01679
12. Ting CT, Tsaur SC, Wu ML, et al. (1998) A Rapidly Evolving Homeobox at the Site of a Hybrid Sterility Gene. *Science* 282:1501-1504. https://doi.org/10.1126/science.282.5393.1501
13. Phadnis N, Orr HA (2009) A Single Gene Causes Both Male Sterility and Segregation Distortion in Drosophila Hybrids. *Science* 323:376-379. https://doi.org/10.1126/science.1163934
14. Masly JP, Jones CD, Noor MAF, et al. (2006) Gene Transposition as a Cause of Hybrid Sterility in Drosophila. *Science* 313:1448-1450. https://doi.org/10.1126/science.1128721
15. Bikard D, Patel D, Le Metté C, et al. (2009) Divergent Evolution of Duplicate Genes Leads to Genetic Incompatibilities Within A. thaliana. *Science* 323:623-626. https://doi.org/10.1126/science.1165917
16. Mizuta Y, Harushima Y, Kurata N (2010) Rice pollen hybrid incompatibility caused by reciprocal gene loss of duplicated genes. *Proceedings of the National Academy of Sciences* 107:20417-20422. https://doi.org/10.1073/pnas.1003124107
17. Zuellig MP, Sweigart AL (2018) Gene duplicates cause hybrid lethality between sympatric species of Mimulus. *PLOS Genetics* 14:e1007130. https://doi.org/10.1371/journal.pgen.1007130
18. Chae E, Bomblies K, Kim ST, et al. (2014) Species-wide Genetic Incompatibility Analysis Identifies Immune Genes as Hot Spots of Deleterious Epistasis. *Cell* 159:1341-1351. https://doi.org/10.1016/j.cell.2014.10.049
19. Chen J, Ding J, Ouyang Y, et al. (2008) A triallelic system of S5 is a major regulator of the reproductive barrier and compatibility of indica–japonica hybrids in rice. *Proceedings of the National Academy of Sciences* 105:11436-11441. https://doi.org/10.1073/pnas.0804761105
20. Yang J, Zhao X, Cheng K, et al. (2012) A Killer-Protector System Regulates Both Hybrid Sterility and Segregation Distortion in Rice. *Science* 337:1336-1340. https://doi.org/10.1126/science.1223702
21. Long Y, Zhao L, Niu B, et al. (2008) Hybrid male sterility in rice controlled by interaction between divergent alleles of two adjacent genes. *Proceedings of the National Academy of Sciences* 105:18871-18876. https://doi.org/10.1073/pnas.0810108105
22. Schumer M, Cui R, Powell DL, et al. (2014) High-resolution mapping reveals hundreds of genetic incompatibilities in hybridizing fish species. *eLife* 3:e02535. https://doi.org/10.7554/elife.02535
23. Corbett-Detig RB, Zhou J, Clark AG, et al. (2013) Genetic incompatibilities are widespread within species. *Nature* 504:135-137. https://doi.org/10.1038/nature12678
24. Presgraves DC (2010) The molecular evolutionary basis of species formation. *Nature Reviews Genetics* 11:175-180. https://doi.org/10.1038/nrg2718
25. Maheshwari S, Barbash DA (2011) The Genetics of Hybrid Incompatibilities. *Annual Review of Genetics* 45:331-355. https://doi.org/10.1146/annurev-genet-110410-132514
26. Fishman L, Sweigart AL (2018) When Two Rights Make a Wrong: The Evolutionary Genetics of Plant Hybrid Incompatibilities. *Annual Review of Plant Biology* 69:707-731. https://doi.org/10.1146/annurev-arplant-042817-040113
27. Rieseberg LH, Blackman BK (2010) Speciation genes in plants. *Annals of Botany* 106:439-455. https://doi.org/10.1093/aob/mcq126
28. Zecca G, Labra M, Grassi F (2020) Untangling the Evolution of American Wild Grapes: Admixed Species and How to Find Them. *Frontiers in Plant Science* 10:1814. https://doi.org/10.3389/fpls.2019.01814
29. Heslop-Harrison JS, Schwarzacher T (2007) Domestication, Genomics and the Future for Banana. *Annals of Botany* 100:1073-1084. https://doi.org/10.1093/aob/mcm191
30. Gavrilets S (1999) A dynamical theory of speciation on holey adaptive landscapes. *The American Naturalist* 154:1-22. https://doi.org/10.1086/303217
31. Gavrilets S (2000) Waiting time to parapatric speciation. *Proceedings of the Royal Society B: Biological Sciences* 267:2483-2492. https://doi.org/10.1098/rspb.2000.1309
32. Kondrashov AS (2003) Accumulation of Dobzhansky-Muller incompatibilities within a spatially structured population. *Evolution* 57:151-153. https://doi.org/10.1111/j.0014-3820.2003.tb00223.x
33. Lynch M, Force AG (2000) The origin of interspecific genomic incompatibility via gene duplication. *The American Naturalist* 156:590-605. https://doi.org/10.1086/316992
34. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
35. Burton RS, Barreto FS (2012) A disproportionate role for mtDNA in Dobzhansky–Muller incompatibilities? *Molecular Ecology* 21:4942-4957. https://doi.org/10.1111/mec.12006
36. Healy TM, Burton RS (2020) Strong selective effects of mitochondrial DNA on the nuclear genome. *Proceedings of the National Academy of Sciences* 117:6616-6621. https://doi.org/10.1073/pnas.1910141117
37. Barreto FS, Watson ET, Lima TG, et al. (2018) Genomic signatures of mitonuclear coevolution across populations of Tigriopus californicus. *Nature Ecology & Evolution* 2:1250-1257. https://doi.org/10.1038/s41559-018-0588-1
38. Lima TG, Burton RS, Willett CS (2019) Genomic scans reveal multiple mito‐nuclear incompatibilities in population crosses of the copepod Tigriopus californicus. *Evolution* 73:609-620. https://doi.org/10.1111/evo.13690
39. Sloan DB, Warren JM, Williams AM, et al. (2018) Cytonuclear integration and co-evolution. *Nature Reviews Genetics* 19:635-648. https://doi.org/10.1038/s41576-018-0035-9
40. Hill GE (2016) Mitonuclear coevolution as the genesis of speciation and the mitochondrial DNA barcode gap. *Ecology and Evolution* 6:5831-5842. https://doi.org/10.1002/ece3.2338
41. Hill GE (2020) Mitonuclear Compensatory Coevolution. *Trends in Genetics* 36:403-414. https://doi.org/10.1016/j.tig.2020.03.002
42. Hill GE (2019) Reconciling the Mitonuclear Compatibility Species Concept with Rampant Mitochondrial Introgression. *Integrative and Comparative Biology* 59:912-924. https://doi.org/10.1093/icb/icz019
43. Moran BM, Payne CY, Powell DL, et al. (2024) A lethal mitonuclear incompatibility in complex I of natural hybrids. *Nature* 626:119-127. https://doi.org/10.1038/s41586-023-06895-8
44. Barnard‐Kubow KB, So N, Galloway LF (2016) Cytonuclear incompatibility contributes to the early stages of speciation. *Evolution* 70:2752-2766. https://doi.org/10.1111/evo.13075
45. Case AL, Finseth FR, Barr CM, et al. (2016) Selfish evolution of cytonuclear hybrid incompatibility in Mimulus. *Proceedings of the Royal Society B: Biological Sciences* 283:20161493. https://doi.org/10.1098/rspb.2016.1493
46. Seehausen O, Butlin RK, Keller I, et al. (2014) Genomics and the origin of species. *Nature Reviews Genetics* 15:176-192. https://doi.org/10.1038/nrg3644
47. Cruickshank TE, Hahn MW (2014) Reanalysis suggests that genomic islands of speciation are due to reduced diversity, not reduced gene flow. *Molecular Ecology* 23:3133-3157. https://doi.org/10.1111/mec.12796
48. Wolf JBW, Ellegren H (2017) Making sense of genomic islands of differentiation in light of speciation. *Nature Reviews Genetics* 18:87-100. https://doi.org/10.1038/nrg.2016.133
49. Ravinet M, Faria R, Butlin RK, et al. (2017) Interpreting the genomic landscape of speciation: a road map for finding barriers to gene flow. *Journal of Evolutionary Biology* 30:1450-1477. https://doi.org/10.1111/jeb.13047
50. Martin SH, Davey JW, Salazar C, et al. (2019) Recombination rate variation shapes barriers to introgression across butterfly genomes. *PLOS Biology* 17:e2006288. https://doi.org/10.1371/journal.pbio.2006288
51. Schumer M, Xu C, Powell DL, et al. (2018) Natural selection interacts with recombination to shape the evolution of hybrid genomes. *Science* 360:656-660. https://doi.org/10.1126/science.aar3684
52. Powell DL, García-Olazábal M, Keegan M, et al. (2020) Natural hybridization reveals incompatible alleles that cause melanoma in swordtail fish. *Science* 368:731-736. https://doi.org/10.1126/science.aba5216
53. Meiklejohn CD, Landeen EL, Gordon KE, et al. (2018) Gene flow mediates the role of sex chromosome meiotic drive during complex speciation. *eLife* 7:e35468. https://doi.org/10.7554/elife.35468
54. Lindtke D, Buerkle CA (2015) The genetic architecture of hybrid incompatibilities and their effect on barriers to introgression in secondary contact. *Evolution* 69:1987-2004. https://doi.org/10.1111/evo.12725
55. Blanckaert A, Bank C (2018) In search of the Goldilocks zone for hybrid speciation. *PLOS Genetics* 14:e1007613. https://doi.org/10.1371/journal.pgen.1007613
56. Wang RJ, White MA, Payseur BA (2015) The Pace of Hybrid Incompatibility Evolution in House Mice. *Genetics* 201:229-242. https://doi.org/10.1534/genetics.115.179499
57. Dagilis AJ, Kirkpatrick M, Bolnick DI (2019) The evolution of hybrid fitness during speciation. *PLOS Genetics* 15:e1008125. https://doi.org/10.1371/journal.pgen.1008125
58. Turissini DA, McGirr JA, Patel SS, et al. (2018) The Rate of Evolution of Postmating-Prezygotic Reproductive Isolation in Drosophila. *Molecular Biology and Evolution* 35:312-334. https://doi.org/10.1093/molbev/msx271
59. Matute DR, Cooper BS (2021) Comparative studies on speciation: 30 years since Coyne and Orr. *Evolution* 75:764-778. https://doi.org/10.1111/evo.14181
60. Fraïsse C, Gunnarsson PA, Roze D, et al. (2016) The genetics of speciation: Insights from Fisher's geometric model. *Evolution* 70:1450-1464. https://doi.org/10.1111/evo.12968
61. Coughlan JM, Matute DR (2020) The importance of intrinsic postzygotic barriers throughout the speciation process. *Philosophical Transactions of the Royal Society B: Biological Sciences* 375:20190533. https://doi.org/10.1098/rstb.2019.0533
62. Sweigart AL, Flagel LE (2015) Evidence of Natural Selection Acting on a Polymorphic Hybrid Incompatibility Locus in Mimulus. *Genetics* 199:543-554. https://doi.org/10.1534/genetics.114.171819
63. Serrato-Capuchina A, Matute D (2018) The Role of Transposable Elements in Speciation. *Genes* 9:254. https://doi.org/10.3390/genes9050254
64. Yu X, Zhao Z, Zheng X, et al. (2018) A selfish genetic element confers non-Mendelian inheritance in rice. *Science* 360:1130-1132. https://doi.org/10.1126/science.aar4279
65. Chen C, E Z, Lin HX (2016) Evolution and Molecular Control of Hybrid Incompatibility in Plants. *Frontiers in Plant Science* 7:1208. https://doi.org/10.3389/fpls.2016.01208
66. Bomblies K (2020) When everything changes at once: finding a new normal after genome duplication. *Proceedings of the Royal Society B: Biological Sciences* 287:20202154. https://doi.org/10.1098/rspb.2020.2154
67. Brandvain Y, Kenney AM, Flagel L, et al. (2014) Speciation and Introgression between Mimulus nasutus and Mimulus guttatus. *PLoS Genetics* 10:e1004410. https://doi.org/10.1371/journal.pgen.1004410
68. Cutter AD (2012) The polymorphic prelude to Bateson–Dobzhansky–Muller incompatibilities. *Trends in Ecology & Evolution* 27:209-218. https://doi.org/10.1016/j.tree.2011.11.004
