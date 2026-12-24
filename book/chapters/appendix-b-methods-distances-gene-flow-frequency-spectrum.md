# Appendix B. Methods: distances, gene flow and the frequency spectrum

This appendix describes fifteen methods and models that have source notes in the repository but are not described in the chapters. Each entry gives the question the method answers, the data it needs, what it computes, where it fails and which chapters, if any, use it.

## B.1 How to use this appendix

The entries are tools, not stand-alone theories: models of allele number and drift, measures of diversity and distance, estimators of differentiation and gene flow, and two neutrality tests. Each has five parts. **Purpose** states the question. **Input** lists the data. **What it computes** gives the calculation in words, defining each symbol. **Assumptions and where it fails** lists what the method needs and how it misleads when that is missing. **Where it is used in this book** names the chapters that use the method or its output, and says so plainly when no chapter does. A number in square brackets marks a statement taken from the cited paper; a statement without one is the judgement of the source note linked in that entry. Section B.6 puts all fifteen methods in one table.

One caution applies to every entry. Grapevine cultivars are propagated by cuttings, so several vines of one cultivar are copies of one genotype, not independent draws from a sexual gene pool. People have also moved lineages between regions, and grapevine was domesticated in two places [2]. The source notes use only the wild *Vitis sylvestris* accessions of Dong et al. [2], after clones and close relatives are filtered out, as a contrast set; the notes state that Dong et al. did not run these methods. The last clause of each “Assumptions” part names the distortion that matters for that method.

## B.2 Models and tools from neutral theory

### B.2.1 Infinite-alleles model

**Purpose.** The model predicts how many neutral alleles a finite population can maintain at one locus when every mutation creates a new allele [1].

**Input.** The effective population size *N*e (the size of an ideal random-mating population with the same drift) and the mutation rate *u* per locus per generation [1].

**What it computes.** Under neutrality the effective number of alleles is 4*N*e*u* + 1 [1]. The number of possible alleles is taken to be astronomical, so no two mutations give the same allele. Two gene copies identical in state (the same observable form) are therefore identical by descent (copies of one ancestral gene) [1].

**Assumptions and where it fails.** The model needs a finite sexual population with a defined *N*e and negligible back or recurrent mutation [1]. SNP chips score a finite, mostly biallelic set of states, and same-site SNPs and repeated insertions of one transposable-element family recur, so the model fits them badly. In a cultivar collection there is no single *N*e, and identity by state between clones is not identity by descent.

**Where it is used in this book.** No chapter describes this model by name, but the sampling theory of Ewens (1972) in [Chapter 5](05-coalescent.md) and the Ewens sampling formula behind Figure 9.2a of [Chapter 9](09-hard-soft-sweeps.md) assume it. The rest of Chapter 5 uses the infinite-sites model, which is a different mutation model. Source note: [infinite-alleles](../../theories/infinite-alleles/THEORY.md).

### B.2.2 Kimura–Ohta mean time to fixation

**Purpose.** The formula gives the mean number of generations a new mutant gene takes to reach fixation (frequency one), counting only mutants that do fix [3].

**Input.** The effective population size *N*e and the starting frequency *p* of the mutant [3].

**What it computes.** With a diffusion approximation, Kimura and Ohta obtained the mean time to fixation excluding cases of loss, and separately the mean time to loss excluding cases of fixation [3]. For a neutral mutant starting at frequency *p*, the mean time to fixation is minus 4*N*e times (1 − *p*)/*p* times the natural logarithm of (1 − *p*). As *p* approaches zero this tends to 4*N*e generations. Monte Carlo runs checked the neutral and the genic-selection cases [3].

**Assumptions and where it fails.** The 4*N*e result needs neutrality and a finite, randomly mating population with a meaningful *N*e [3]. Grafted cuttings skip the sexual walk to fixation, clone age is not the fixation clock, and clone-private variants are not substitutions on their way to fixation.

**Where it is used in this book.** No chapter uses this formula. Chapter 3 discusses a later Kimura and Ohta paper (1971) on the polymorphism phase, and Chapter 4 uses the fixation probability of a new mutation (Figure 4.2), not the time to fixation. Source note: [kimura-ohta-time-to-fixation](../../theories/kimura-ohta-time-to-fixation/THEORY.md).

### B.2.3 Kimura random genetic drift (1955)

**Purpose.** The model describes how the distribution of allele frequencies and the heterozygosity change through time under random drift alone [4].

**Input.** The effective population size *N*e (Kimura wrote this size as *N*; it is written *N*e here to match the rest of the appendix), the starting allele frequency *p* (or starting heterozygosity *H*0), and the time *t* in generations [4].

**What it computes.** Fisher and Wright had treated the final state of steady decay; Kimura solved the full time-dependent process that leads into it [4]. In a continuous (diffusion) model, the density of allele frequency among unfixed classes is a sum of Gegenbauer polynomial terms, each decaying exponentially with *t*/*N*e [4]. Under that diffusion approximation, heterozygosity declines at the rate 1/(2*N*e) per generation: *H*t = *H*0 e^(−*t*/2*N*e) [4]. The corresponding discrete-generation factor is (1 − 1/(2*N*e))^t. When the process starts at *p* = 0.5, the distribution among unfixed classes is nearly flat after about 2*N*e generations [4].

**Assumptions and where it fails.** The solution needs a random-mating diploid population of effective size *N*e, non-overlapping generations, and no selection, mutation or migration [4]. Grafted clones skip the random sampling of gametes, clone age is not generation time *t*, and clone identity by descent fakes heterozygosity.

**Where it is used in this book.** No chapter cites this paper or uses the heterozygosity-decay formula. Chapter 14 cites Kimura and Weiss on stepping-stone models, which is a different paper. Source note: [kimura-stochastic-drift](../../theories/kimura-stochastic-drift/THEORY.md).

## B.3 Diversity and distance

### B.3.1 Nei–Li nucleotide diversity

**Purpose.** The measure describes DNA polymorphism within a population (nucleotide diversity, *π*) and net divergence between two populations [5].

**Input.** Homologous DNA sequences from one or two populations, the frequency *x*i of each sequence, and the proportion *r*ij of sites that differ between sequences *i* and *j* [5]. The paper was written for restriction-site data in mitochondrial DNA [5].

**What it computes.** *π* is the average number of nucleotide differences per site between two randomly chosen sequences: the sum over all pairs of *x*i × *x*j × *r*ij [5]. As written here this is the population form (weights *x*i *x*j). The unbiased estimator from a sample of *n* sequences multiplies that quantity by *n*/(*n* − 1). The two forms differ by a factor of 10/9 when *n* = 10. The chapters, and tools such as pixy, report the mean number of differences among distinct pairs, which is the sample form. For two closely related populations *X* and *Y*, shared ancestral polymorphism is removed by the net difference *δ* = *π*XY − (*π*X + *π*Y)/2 [5].

**Assumptions and where it fails.** The method needs homologous sequences, not ascertained SNP-chip genotypes. Clones fake pairwise identity and so distort *π*, and a nursery block is not a population.

**Where it is used in this book.** Chapters [4](04-nearly-neutral-theory.md), [5](05-coalescent.md) and [8](08-linked-selection.md) use *π*: Chapter 4 computes *π*N and *π*S per population, Chapter 5 computes *π* beside Watterson’s *θ* and Tajima’s *D*, and Chapter 8 computes *π* in windows and correlates it with recombination. None cites Nei and Li. Source note: [nei-li-nucleotide-diversity](../../theories/nei-li-nucleotide-diversity/THEORY.md).

### B.3.2 Nei genetic distance

**Purpose.** The distance measures divergence between populations from allele frequencies, so that it grows with the time of isolation [6].

**Input.** Allele frequencies from random samples of individuals in two or more populations [6].

**What it computes.** *D* = −ln *I*, where *I* is the normalized identity of genes between the two populations [6]. *D* measures accumulated allele differences per locus. If the rate of gene substitution per year is constant, *D* is linear in divergence time under sexual isolation, and in some migration models it is linear in geographic distance or area [6]. It applies to any organism, whatever its ploidy or mating scheme [6].

**Assumptions and where it fails.** The time-linearity needs a constant substitution rate [6]. A principal-component plot of cultivars is not a distance tree, a cultivar panel is not a pair of random populations, and clones fake gene identity.

**Where it is used in this book.** No chapter names this distance. Figure 14.1 of [Chapter 14](14-population-structure.md) plots pairwise genetic distance among *Arabidopsis thaliana* accessions, reproduced from a published figure. Source note: [nei-genetic-distance](../../theories/nei-genetic-distance/THEORY.md).

### B.3.3 Nei unbiased heterozygosity and distance (1978)

**Purpose.** The estimators correct the systematic bias in average heterozygosity and genetic distance estimated from few individuals [7].

**Input.** Allele frequencies at many loci from a small sample of individuals [7].

**What it computes.** Nei evaluates the bias in sample heterozygosity and in sample genetic distance and derives formulas that give unbiased estimates of both [7]. Few individuals are enough for average heterozygosity if many loci are studied and heterozygosity is low. Likewise few individuals are enough for genetic distance if the distance is large and the heterozygosity of the two groups is low [7].

**Assumptions and where it fails.** The method needs a random sample of individuals and many loci [7]. Linked or ascertained chip markers do not meet this, clones fake heterozygosity, and a nursery name list is not a small sexual sample.

**Where it is used in this book.** No chapter cites or uses this estimator. Source note: [nei-unbiased-distance](../../theories/nei-unbiased-distance/THEORY.md).

### B.3.4 Kimura two-parameter distance

**Purpose.** The distance estimates evolutionary distance and the rate of base substitution between two homologous sequences, treating transitions and transversions separately [8].

**Input.** Two aligned homologous sequences. *P* is the fraction of sites that differ by a transition (purine to purine or pyrimidine to pyrimidine) and *Q* the fraction that differ by a transversion (purine and pyrimidine interchanged). The divergence time *T* is needed for a rate [8].

**What it computes.** The distance per site is *K* = −½ ln[(1 − 2*P* − *Q*) × √(1 − 2*Q*)] [8]. The rate per year is *k* = *K*/(2*T*) [8]. For synonymous change at third codon positions, the component *K*′S is −½ ln(1 − 2*P* − *Q*) [8]. In globin genes synonymous substitutions occur at much higher rates than amino-acid-altering ones [8].

**Assumptions and where it fails.** The method needs homologous sequences, not chip genotypes, and *T* must be the divergence time of separated lineages [8]. Grafted clones skip the germline time *T*, clone age is not *T*, and clone identity by state fakes *P* and *Q*.

**Where it is used in this book.** No chapter names this distance. Figure 6.2 of [Chapter 6](06-molecular-clock.md) uses pairwise distance with simulated clock variation, but not this formula. Source note: [kimura-two-parameter-distance](../../theories/kimura-two-parameter-distance/THEORY.md).

### B.3.5 Tajima–Nei distance

**Purpose.** The distance estimates the average number of substitutions per site between two homologous sequences when substitution rates differ among nucleotide pairs [9].

**Input.** Two aligned homologous DNA sequences [9].

**What it computes.** The formula gives the average number of substitutions per site, *δ*, allowing unequal rates among nucleotide pairs [9]. It is derived for the equal-input model, and simulations show a reasonably good estimate over a wide range of substitution patterns as long as *δ* is 1 or smaller; cases where it cannot be applied are rarer than for similar methods proposed at the time [9]. A companion method estimates nucleotide changes due to insertions and deletions [9].

**Assumptions and where it fails.** The simulations support the estimate only for *δ* of 1 or smaller [9]. SNP chips are not sequences, a cultivar pair is not two species, and clone age is not divergence time.

**Where it is used in this book.** No chapter uses this distance. Chapter 5 cites Tajima’s 1983 and 1989 work on pairwise differences and Tajima’s *D*, which is different. Source note: [tajima-nei-distance](../../theories/tajima-nei-distance/THEORY.md).

## B.4 Differentiation and gene flow

### B.4.1 Nei gene-diversity partition (*G*ST)

**Purpose.** The partition splits the gene diversity of a subdivided population into within-subpopulation and between-subpopulation parts, giving absolute and relative measures of differentiation [10].

**Input.** Allele frequencies from two or more subpopulations, and optionally from nested groups [10].

**What it computes.** Total gene diversity *H*T (the probability that two random genes differ) equals the mean within-subpopulation diversity *H*S plus the between-subpopulation diversity *D*ST [10]. The relative coefficient *G*ST is *D*ST/*H*T, equivalent to a weighted-average *F*ST when there are two alleles [10]. The partition holds for any number of alleles, any mating system and any mix of mutation, selection and migration [10]. The source note also records, as definitions, the absolute between-subpopulation diversity excluding self-comparisons, *D*m = *s* *D*ST/(*s* − 1) for *s* subpopulations, and the *R*ST of Nei, *D*m/*H*S. That *R*ST is not the microsatellite *R*ST of Slatkin (1995), which is a different statistic. For deeper hierarchies the same note records *H*T = *H*C + *D*CS + *D*ST.

**Assumptions and where it fails.** The algebra needs no equilibrium or particular mating system [10], but the subpopulations must be real sexual demes. A vineyard or cultivar name is not a subpopulation, clones fake gene identity, and dual domestication is two origins, not one hierarchy.

**Where it is used in this book.** No chapter uses *G*ST. [Chapter 14](14-population-structure.md) measures differentiation with Wright’s *F*ST. Source note: [nei-gst](../../theories/nei-gst/THEORY.md).

### B.4.2 Excoffier analysis of molecular variance (AMOVA)

**Purpose.** AMOVA partitions molecular variation within a species across hierarchical levels of subdivision, using the divergence among DNA haplotypes [11].

**Input.** A matrix of squared distances among all pairs of sampled haplotypes (for example mitochondrial DNA haplotypes) and a grouping of populations into levels [11].

**What it computes.** Pairwise haplotype distances are put into an analysis-of-variance format, giving variance components and *F*-statistic analogs called phi-statistics, which reflect the correlation of haplotypic diversity at each level [11]. Other distance matrices, for other data types or evolutionary assumptions, leave the framework unchanged [11]. Significance is tested by permutation, which avoids the normality assumption of conventional analysis of variance [11]. In human mitochondrial DNA, adding molecular differences among haplotypes resolved population subdivision better [11].

**Assumptions and where it fails.** The grouping must be a biologically meaningful hierarchy. Dual domestication gives two origins, not one nested hierarchy, clonal identity by descent fakes shared haplotypes, and a vineyard is not a deme.

**Where it is used in this book.** No chapter uses AMOVA. [Chapter 14](14-population-structure.md) mentions tests of hierarchy only in its list of common mistakes. Source note: [excoffier-amova](../../theories/excoffier-amova/THEORY.md).

### B.4.3 Slatkin conditional average frequency

**Purpose.** The statistic gives a rough estimate of the overall level of gene flow among local populations [12].

**Input.** Allele frequencies in several local populations and the number of local populations in which each allele occurs [12].

**What it computes.** For each number of populations an allele occupies, the conditional average frequency is the mean frequency of the alleles found in that many populations [12]. In simulations of selection, mutation and drift under the infinite-alleles model it is approximately independent of selection intensity and mutation rate, but depends strongly on the level of gene flow [12]. Among 16 species it differed widely, with low gene flow in some, particularly salamanders [12].

**Assumptions and where it fails.** The method assumes the infinite-alleles mutation model [12]. Biallelic SNP chips violate it, clones fake occupancy and private alleles, and a nursery block is not a deme.

**Where it is used in this book.** No chapter uses this statistic. Chapter 14 gives the island-model relation between *F*ST and the number of migrants, which is a different estimate. Source note: [slatkin-conditional-frequency-gene-flow](../../theories/slatkin-conditional-frequency-gene-flow/THEORY.md).

### B.4.4 Slatkin private-allele estimator

**Purpose.** The estimator gives the average number of migrants *N*m exchanged among local populations [13].

**Input.** Allele frequencies in several local populations, in particular those of private alleles (alleles found in one population only), and the number of individuals sampled per population [13].

**What it computes.** In simulations the logarithm of *N*m is approximately linear in the logarithm of the average frequency of private alleles, *p*(1) [13]. Rarer private alleles mean larger *N*m. The relation is relatively insensitive to parameters other than *N*m and sample size, and the dependence on sample size gives a rough correction [13]. In 16 species, estimated *N*m ranged from much greater than 1 to less than 0.1, confirming the qualitative analysis of Slatkin (1981) [12, 13].

**Assumptions and where it fails.** The estimator needs samples of known size from local populations of one subdivided species [13]. Clonal identity by descent and nursery sports fake private alleles, and a vineyard block is not a local population.

**Where it is used in this book.** No chapter uses this estimator, and no chapter discusses private alleles. Source note: [slatkin-private-allele-gene-flow](../../theories/slatkin-private-allele-gene-flow/THEORY.md).

### B.4.5 Lewontin–Krakauer test

**Purpose.** The test asks whether differentiation among populations varies among loci more than a shared breeding structure allows, which would be evidence for selection [14].

**Input.** Allele frequencies at several polymorphic loci in several populations, or at several times in one population [14].

**What it computes.** For each locus the apparent inbreeding coefficient is *F* = *s*(*p*)²/(*p*(1 − *p*)), where *s*(*p*)² is the variance of allele frequency among populations and *p* the mean frequency [14]. This appendix takes the denominator of *s*(*p*)² to be *n*, the number of populations. Both *n* and *n* − 1 appear in the literature; with only two populations the two forms differ by a factor of two. That choice is a convention used here and is not attributed to the 1973 paper. Breeding structure should affect all loci alike, so significant heterogeneity of *F* among loci is taken as evidence for selection; the paper gives the statistical properties of *F* and tests of heterogeneity [14]. Human polymorphic genes showed highly significant heterogeneity worldwide, whereas temporal variation in *Dacus oleae* did not [14].

**Assumptions and where it fails.** The groups must share one breeding structure [14]. Dual domestication and human transport break that, grafted cultivars and vineyards are not demes, clonal identity by descent fakes *F*, and a principal-component plot is not a table of outlier loci.

**Where it is used in this book.** No chapter names this test. [Chapter 14](14-population-structure.md) warns against using a non-spatial island model as the null for tests of hierarchy or outlier loci when there is isolation by distance. [Chapter 9](09-hard-soft-sweeps.md) discusses empirical outlier scans and, in its list of common mistakes, using empirical outliers as proof of selection without a simulated neutral distribution. [Chapter 12](12-introgression-hybrid-speciation.md) notes that *D* outliers cluster in regions of low diversity. [Appendix A](appendix-a-rejected-claims-pitfalls.md) likewise states that empirical outliers are not proof of selection without a simulated neutral distribution. Source note: [lewontin-krakauer-fst-outliers](../../theories/lewontin-krakauer-fst-outliers/THEORY.md).

## B.5 Tests on polymorphism, divergence and the genealogy

### B.5.1 Hudson–Kreitman–Aguadé (HKA) test

**Purpose.** The test checks the neutral-theory prediction that genome regions that evolve fast between species also vary more within species [15].

**Input.** Sequence data from at least two genome regions: an interspecific comparison for divergence, and an intraspecific sample for polymorphism in the same regions from at least one species [15].

**What it computes.** Under a constant-rate neutral model, regions with high divergence between species should show high polymorphism within species, and the HKA test is a conservative statistical test of that prediction [15]. In *Drosophila melanogaster* and *D. sechellia* it rejected the model for the region around *Adh* and its 5′ flanking sequence, in a direction consistent with balanced polymorphism in the coding region [15].

**Assumptions and where it fails.** The test needs comparable homologous regions, an intraspecific sample and a real interspecific comparison [15]. A cultivar panel is not two species plus a random sample, clonal identity by descent fakes polymorphism, and domestication is not a species split.

**Where it is used in this book.** No chapter uses this test. Chapter 3 uses the McDonald–Kreitman test (Figure 3.3), a different comparison of polymorphism and divergence. Source note: [hka-test](../../theories/hka-test/THEORY.md).

### B.5.2 Fu–Li tests of neutrality

**Purpose.** The tests ask whether all mutations in a DNA sample are neutral, by comparing mutations on the external and internal branches of the sample genealogy [16].

**Input.** A random sample of DNA sequences from one population [16].

**What it computes.** External mutations arose on branches leading to single sequences, internal mutations on branches shared by several [16]. Under neutrality the expected number of external mutations is *θ* = 4*N*e*μ*, where *μ* is the mutation rate per gene per generation, independent of sample size [16]. Selection moves the external count away from this value, while the internal count is less affected [16]. Combined with two common estimates of *θ*, these properties give several tests, including Fu and Li’s *D* and *F* [16].

**Assumptions and where it fails.** The tests need a random sample from one population [16]. Demography that mimics selection also shifts the external count. Clone-private SNPs are not external mutations, and clonal identity by descent fakes them.

**Where it is used in this book.** No chapter uses these tests. [Chapter 5](05-coalescent.md) computes Tajima’s *D*, which has no external–internal split. Source note: [fu-li-tests](../../theories/fu-li-tests/THEORY.md).

## B.6 Choosing among methods

| Question | Method | Section | Input |
|---|---|---|---|
| How many neutral alleles can a finite population maintain? | Infinite-alleles model [1] | B.2.1 | *N*e, *u* |
| How long does a rare neutral mutant take to fix? | Kimura–Ohta time to fixation [3] | B.2.2 | *N*e, *p* |
| How do allele frequencies and heterozygosity change under drift alone? | Kimura 1955 drift [4] | B.2.3 | *N*e, *p* or *H*0, *t* |
| How much nucleotide polymorphism is there within or between populations? | Nei–Li *π* [5] | B.3.1 | sequences |
| How far apart are two populations in allele frequencies? | Nei distance *D* [6] | B.3.2 | allele frequencies |
| How can heterozygosity and distance be estimated from few individuals? | Nei 1978 [7] | B.3.3 | allele frequencies, many loci |
| What is the sequence distance when transitions and transversions differ? | Kimura two-parameter [8] | B.3.4 | two sequences |
| What is the sequence distance when rates differ among nucleotide pairs? | Tajima–Nei [9] | B.3.5 | two sequences |
| What share of gene diversity lies between subpopulations? | Nei *G*ST [10] | B.4.1 | allele frequencies |
| How is haplotype variance split across hierarchical levels? | AMOVA [11] | B.4.2 | haplotype distances |
| How much gene flow is implied by allele occupancy? | Slatkin conditional frequency [12] | B.4.3 | allele frequencies, occupancy |
| How many migrants are implied by private alleles? | Slatkin private alleles [13] | B.4.4 | private-allele frequencies |
| Do some loci differ among populations more than the rest? | Lewontin–Krakauer [14] | B.4.5 | allele frequencies |
| Do polymorphism and divergence scale together across regions? | HKA [15] | B.5.1 | sequences, two species |
| Do external-branch mutations differ from the neutral expectation? | Fu–Li [16] | B.5.2 | sequences |

Start from the question, check that the data match the input column, and follow the section number for assumptions and limits. The source notes treat clones and close relatives as a problem for every method here, so remove them before applying any of these methods to a clonal crop such as grapevine.

![Figure B.3](../figures/external/F_appB_methods_selection_overview.png)

**Figure B.3. Decision-flow overview of population genomic methods covered in Appendix B.** Depending on the evolutionary question and data type (allele frequencies, multi-locus genotypes, or aligned DNA sequences), the guide routes readers to four method families: **(a) Neutral theory models (Section B.2)** for baseline drift and fixation expectations (infinite-alleles model $\theta = 4N_e\mu$, Kimura–Ohta mean fixation time $4N_e$, and Kimura's 1955 diffusion model); **(b) Diversity and genetic distance (Section B.3)** for within-population polymorphism and pairwise divergence (Nei–Li nucleotide diversity $\pi$, Nei genetic distance $D$ and unbiased heterozygosity $H$, Kimura two-parameter distance, and Tajima–Nei distance); **(c) Differentiation and gene flow (Section B.4)** for population structure, migration rate $N_m$, and outlier detection (Nei $G_{ST}$, Excoffier AMOVA, Slatkin conditional average frequency and private-allele estimators, and the Lewontin–Krakauer test); and **(d) Polymorphism, divergence, and genealogy tests (Section B.5)** for distinguishing neutrality from selection or demography (Hudson–Kreitman–Aguadé HKA test and Fu–Li $D$ and $F$ tests). Bottom panels summarize the primary assumptions and caveats for each family. Schematic prepared for this book. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure B.1](../figures/external/stdpopsim2020_fig2_human_ne_methods.jpg)

**Figure B.1.** The stdpopsim library of standard models: comparison of human effective population size histories inferred by different methods. Reproduced from Adrion JR, Cole CB, Dukler N, et al. (2020) A community-maintained standard library of population genetic models. *eLife* 9:e54967, Fig. 2. https://doi.org/10.7554/eLife.54967. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure B.2](../figures/external/admixgraph2023_fig2_method_comparison.png)

**Figure B.2.** Comparison of methods for inferring admixture graphs. Reproduced from Nielsen SV, Vaughn AH, Leppälä K, et al. (2023) Bayesian inference of admixture graphs on Native American and Arctic populations. *PLOS Genetics* 19:e1010410, Fig. 2. https://doi.org/10.1371/journal.pgen.1010410. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

1. Kimura M, Crow JF (1964) The number of alleles that can be maintained in a finite population. *Genetics* 49:725-738. https://doi.org/10.1093/genetics/49.4.725
2. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
3. Kimura M, Ohta T (1969) The average number of generations until fixation of a mutant gene in a finite population. *Genetics* 61:763-771. https://doi.org/10.1093/genetics/61.3.763
4. Kimura M (1955) Solution of a process of random genetic drift with a continuous model. *Proceedings of the National Academy of Sciences* 41:144-150. https://doi.org/10.1073/pnas.41.3.144
5. Nei M, Li WH (1979) Mathematical model for studying genetic variation in terms of restriction endonucleases. *Proceedings of the National Academy of Sciences* 76:5269-5273. https://doi.org/10.1073/pnas.76.10.5269
6. Nei M (1972) Genetic distance between populations. *The American Naturalist* 106:283-292. https://doi.org/10.1086/282771
7. Nei M (1978) Estimation of average heterozygosity and genetic distance from a small number of individuals. *Genetics* 89:583-590. https://doi.org/10.1093/genetics/89.3.583
8. Kimura M (1980) A simple method for estimating evolutionary rates of base substitutions through comparative studies of nucleotide sequences. *Journal of Molecular Evolution* 16:111-120. https://doi.org/10.1007/bf01731581
9. Tajima F, Nei M (1984) Estimation of evolutionary distance between nucleotide sequences. *Molecular Biology and Evolution* 1:269-285. https://doi.org/10.1093/oxfordjournals.molbev.a040317
10. Nei M (1973) Analysis of gene diversity in subdivided populations. *Proceedings of the National Academy of Sciences* 70:3321-3323. https://doi.org/10.1073/pnas.70.12.3321
11. Excoffier L, Smouse PE, Quattro JM (1992) Analysis of molecular variance inferred from metric distances among DNA haplotypes: application to human mitochondrial DNA restriction data. *Genetics* 131:479-491. https://doi.org/10.1093/genetics/131.2.479
12. Slatkin M (1981) Estimating levels of gene flow in natural populations. *Genetics* 99:323-335. https://doi.org/10.1093/genetics/99.2.323
13. Slatkin M (1985) Rare alleles as indicators of gene flow. *Evolution* 39:53-65. https://doi.org/10.1111/j.1558-5646.1985.tb04079.x
14. Lewontin RC, Krakauer J (1973) Distribution of gene frequency as a test of the theory of the selective neutrality of polymorphisms. *Genetics* 74:175-195. https://doi.org/10.1093/genetics/74.1.175
15. Hudson RR, Kreitman M, Aguadé M (1987) A test of neutral molecular evolution based on nucleotide data. *Genetics* 116:153-159. https://doi.org/10.1093/genetics/116.1.153
16. Fu YX, Li WH (1993) Statistical tests of neutrality of mutations. *Genetics* 133:693-709. https://doi.org/10.1093/genetics/133.3.693
