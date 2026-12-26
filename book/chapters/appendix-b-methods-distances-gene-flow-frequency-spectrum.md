# Appendix B. Methods: distances, gene flow and the frequency spectrum

This appendix covers fifteen methods and models documented in the repository source notes that are omitted from the main chapters. Each entry sets out the question addressed, the required data, the quantity computed, the failure modes, and which chapters (if any) draw on the method.

## B.1 How to use this appendix

These entries are analytical tools, not stand-alone theories. They span models of allele number and drift, measures of diversity and genetic distance, estimators of differentiation and gene flow, and two tests of neutrality. Every entry follows a five-part layout. **Purpose** states the biological question. **Input** specifies the required data. **What it computes** explains the calculation in words and defines each symbol. **Assumptions and where it fails** sets out the underlying conditions and explains how violations distort inference. **Where it is used in this book** identifies chapters that apply the method or its output, stating plainly when none do. Bracketed numbers mark claims drawn from the cited papers; unnumbered statements reflect the judgement of the linked source note. Section B.6 summarizes all fifteen methods in a single lookup table.

One caveat runs through every entry. Cultivated grapevines are propagated by cuttings, so multiple vines of a given cultivar are copies of a single genotype, not independent draws from a sexual gene pool. Human movement has also carried lineages across regions, and grapevine underwent two separate domestications [2]. After filtering out clones and close relatives, the source notes retain only the wild *Vitis sylvestris* accessions of Dong et al. [2] as a contrast set, noting explicitly that Dong et al. did not apply these methods. The closing clause of each “Assumptions” section flags the specific distortion most damaging to that method.

## B.2 Models and tools from neutral theory

### B.2.1 Infinite-alleles model

**Purpose.** Predicts how many neutral alleles a finite population can sustain at a single locus when every mutation generates a previously unseen allele [1].

**Input.** The effective population size *N*e (the size of an idealized random-mating population experiencing the same rate of drift) and the per-locus, per-generation mutation rate *u* [1].

**What it computes.** At neutrality, the effective number of alleles equals 4*N*e*u* + 1 [1]. Because the pool of possible allelic states is treated as astronomical, recurrent mutation to an identical state never occurs. Two gene copies that are identical in state (sharing the same observable form) must therefore be identical by descent (derived from the same ancestral gene copy) [1].

**Assumptions and where it fails.** The model requires a finite sexual population with a well-defined *N*e and negligible back or recurrent mutation [1]. SNP arrays assay a finite, predominantly biallelic state space where same-site SNPs and repeated insertions of a single transposable-element family recur, making the model a poor fit for such data. A cultivar collection has no single *N*e, and clonal identity by state cannot be equated with identity by descent.

**Where it is used in this book.** No chapter introduces the model by name. Even so, both the sampling theory of Ewens (1972) in [Chapter 5](05-coalescent.md) and the Ewens sampling formula underlying Figure 9.2a in [Chapter 9](09-hard-soft-sweeps.md) rest upon it. Elsewhere in Chapter 5 the text shifts to the infinite-sites model, a distinct mutational framework. Source note: [infinite-alleles](../../theories/infinite-alleles/THEORY.md).

### B.2.2 Kimura–Ohta mean time to fixation

**Purpose.** Computes the mean number of generations a newly arisen mutant requires to reach fixation (frequency one), conditioned strictly on mutations that eventually fix [3].

**Input.** The effective population size *N*e and the mutant’s initial frequency *p* [3].

**What it computes.** Using a diffusion approximation, Kimura and Ohta derived both the mean time to fixation conditional on non-loss and, separately, the mean time to loss conditional on non-fixation [3]. For a neutral mutation entering at frequency *p*, the mean time to fixation equals minus 4*N*e times (1 − *p*)/*p* times the natural logarithm of (1 − *p*). As *p* tends to zero, this limit converges on 4*N*e generations. Monte Carlo simulations verified the results under both neutrality and genic selection [3].

**Assumptions and where it fails.** The 4*N*e expectation requires neutrality alongside a finite, randomly mating population with a meaningful *N*e [3]. Grafted cuttings bypass the sexual random walk to fixation, clone age tracks no fixation clock, and clone-private variants represent no substitutions en route to fixation.

**Where it is used in this book.** This formula does not appear in the main chapters. Chapter 3 reviews a subsequent Kimura and Ohta paper (1971) addressing the polymorphism phase, whereas Chapter 4 relies on the fixation probability of a new mutation (Figure 4.2), leaving fixation time aside. Source note: [kimura-ohta-time-to-fixation](../../theories/kimura-ohta-time-to-fixation/THEORY.md).

### B.2.3 Kimura random genetic drift (1955)

**Purpose.** Traces how both the allele-frequency distribution and heterozygosity evolve over time under random genetic drift alone [4].

**Input.** The effective population size *N*e (denoted *N* in Kimura’s original paper, written *N*e here for consistency across the appendix), the initial allele frequency *p* (or initial heterozygosity *H*0), and elapsed time *t* in generations [4].

**What it computes.** Earlier work by Fisher and Wright characterized the asymptotic state of steady decay; Kimura solved the complete time-dependent trajectory leading into it [4]. Under a continuous (diffusion) formulation, the allele-frequency density across unfixed classes expands as a series of Gegenbauer polynomial terms, each decaying exponentially with *t*/*N*e [4]. In this diffusion approximation, heterozygosity falls at a per-generation rate of 1/(2*N*e): *H*t = *H*0 e^(−*t*/2*N*e) [4]. The matching discrete-generation factor is (1 − 1/(2*N*e))^t. Starting from *p* = 0.5, the distribution across unfixed classes flattens almost completely after roughly 2*N*e generations [4].

**Assumptions and where it fails.** The solution requires a randomly mating diploid population of effective size *N*e with non-overlapping generations and no selection, mutation, or migration [4]. Grafted clones bypass random gamete sampling, clone age does not measure generation time *t*, and clonal identity by descent inflates apparent heterozygosity.

**Where it is used in this book.** The main text neither cites this paper nor applies the heterozygosity-decay equation. Chapter 14 cites Kimura and Weiss on stepping-stone models, a separate study. Source note: [kimura-stochastic-drift](../../theories/kimura-stochastic-drift/THEORY.md).

## B.3 Diversity and distance

### B.3.1 Nei–Li nucleotide diversity

**Purpose.** Quantifies DNA polymorphism within a population (nucleotide diversity, *π*) and net divergence between a pair of populations [5].

**Input.** Homologous DNA sequences sampled from one or two populations, the frequency *x*i of each sequence, and the proportion *r*ij of differing sites between sequences *i* and *j* [5]. Nei and Li originally developed the framework for mitochondrial DNA restriction-site data [5].

**What it computes.** *π* equals the mean number of nucleotide differences per site between two randomly drawn sequences, calculated as the sum of *x*i × *x*j × *r*ij across all sequence pairs [5]. Written this way, the expression represents the population form weighted by *x*i *x*j. Obtaining an unbiased estimator from a sample of *n* sequences requires multiplying by *n*/(*n* − 1), a correction that separates the two forms by a factor of 10/9 when *n* = 10. Both the main chapters and programs such as pixy average differences across distinct sequence pairs, which yields the sample form. For two closely related populations *X* and *Y*, net divergence *δ* = *π*XY − (*π*X + *π*Y)/2 strips out shared ancestral polymorphism [5].

**Assumptions and where it fails.** Calculation requires homologous sequences, excluding ascertained SNP-array genotypes. Clones create spurious pairwise identity that distorts *π*, and a nursery block does not constitute a population.

**Where it is used in this book.** *π* appears in Chapters [4](04-nearly-neutral-theory.md), [5](05-coalescent.md) and [8](08-linked-selection.md). Chapter 4 calculates *π*N and *π*S by population, Chapter 5 pairs *π* with Watterson’s *θ* and Tajima’s *D*, and Chapter 8 tracks *π* across genomic windows against recombination rate. None of those chapters cites Nei and Li. Source note: [nei-li-nucleotide-diversity](../../theories/nei-li-nucleotide-diversity/THEORY.md).

### B.3.2 Nei genetic distance

**Purpose.** Quantifies genetic divergence between populations from allele frequencies so that distance increases with time since isolation [6].

**Input.** Allele frequencies obtained from random samples of individuals across two or more populations [6].

**What it computes.** Distance is defined as *D* = −ln *I*, where *I* denotes the normalized identity of genes between the two populations [6]. *D* tracks accumulated allelic differences per locus. When the annual rate of gene substitution stays constant, *D* scales linearly with divergence time under sexual isolation and, in certain migration models, linearly with geographic distance or area [6]. The measure applies to any organism regardless of ploidy or mating system [6].

**Assumptions and where it fails.** Linearity with divergence time depends on a constant substitution rate [6]. A principal-component plot of cultivars is no distance tree, a cultivar panel does not form a pair of random populations, and clonal propagation generates spurious gene identity.

**Where it is used in this book.** This distance is not discussed by name in the chapters. Figure 14.1 of [Chapter 14](14-population-structure.md) shows pairwise genetic distances among *Arabidopsis thaliana* accessions, reproduced from published work. Source note: [nei-genetic-distance](../../theories/nei-genetic-distance/THEORY.md).

### B.3.3 Nei unbiased heterozygosity and distance (1978)

**Purpose.** Removes the systematic bias introduced when average heterozygosity and genetic distance are estimated from small individual sample sizes [7].

**Input.** Allele frequencies scored across many loci from a small sample of individuals [7].

**What it computes.** Nei analyzed the small-sample bias in sample heterozygosity and sample genetic distance, then derived unbiased formulas for both quantities [7]. A small number of individuals suffices for average heterozygosity whenever many loci are assayed and heterozygosity is low. Under low heterozygosity in both groups and large genetic distance, a small sample likewise suffices for estimating genetic distance [7].

**Assumptions and where it fails.** Reliable estimation demands a random sample of individuals alongside many loci [7]. Linked or ascertained array markers fail that standard, clones manufacture spurious heterozygosity, and a nursery accession list is no small sexual sample.

**Where it is used in this book.** No chapter cites or applies these estimators. Source note: [nei-unbiased-distance](../../theories/nei-unbiased-distance/THEORY.md).

### B.3.4 Kimura two-parameter distance

**Purpose.** Estimates evolutionary distance and base-substitution rate between two homologous sequences while treating transitions and transversions separately [8].

**Input.** Two aligned homologous sequences. *P* is the proportion of sites showing a transition difference (purine to purine, or pyrimidine to pyrimidine) and *Q* is the proportion showing a transversion difference (purine interchanged with pyrimidine). Computing an annual rate additionally requires the divergence time *T* [8].

**What it computes.** Per-site distance equals *K* = −½ ln[(1 − 2*P* − *Q*) × √(1 − 2*Q*)] [8]. The yearly substitution rate is *k* = *K*/(2*T*) [8]. For synonymous changes at third codon positions, the corresponding component *K*′S equals −½ ln(1 − 2*P* − *Q*) [8]. In globin genes, synonymous substitutions accumulate far faster than amino-acid-altering substitutions [8].

**Assumptions and where it fails.** The formula requires aligned homologous sequences, excluding chip genotypes, and *T* must represent the divergence time of separated lineages [8]. Grafted clones skip germline time *T*, clone age cannot stand in for *T*, and clonal identity by state distorts both *P* and *Q*.

**Where it is used in this book.** No chapter mentions this distance. Figure 6.2 of [Chapter 6](06-molecular-clock.md) incorporates pairwise distances when simulating molecular-clock variation, without invoking this formula. Source note: [kimura-two-parameter-distance](../../theories/kimura-two-parameter-distance/THEORY.md).

### B.3.5 Tajima–Nei distance

**Purpose.** Estimates the mean number of substitutions per site between two homologous sequences when substitution rates vary among nucleotide pairs [9].

**Input.** Two aligned homologous DNA sequences [9].

**What it computes.** Allowing unequal rates across nucleotide pairs, the estimator yields the average number of substitutions per site, *δ* [9]. Derived under the equal-input model, it performs well in simulations across diverse substitution patterns whenever *δ* does not exceed 1, breaking down in fewer cases than comparable methods proposed at the time [9]. A companion procedure estimates nucleotide changes caused by insertions and deletions [9].

**Assumptions and where it fails.** Simulation support covers only values of *δ* up to 1 [9]. SNP chips are not DNA sequences, two cultivars are not two species, and clone age does not measure divergence time.

**Where it is used in this book.** None of the chapters applies this distance. Chapter 5 cites Tajima’s 1983 and 1989 papers on pairwise differences and Tajima’s *D*, which address distinct statistics. Source note: [tajima-nei-distance](../../theories/tajima-nei-distance/THEORY.md).

## B.4 Differentiation and gene flow

### B.4.1 Nei gene-diversity partition (*G*ST)

**Purpose.** Decomposes the total gene diversity of a subdivided population into within-subpopulation and between-subpopulation components, yielding both absolute and relative indices of differentiation [10].

**Input.** Allele frequencies from two or more subpopulations, with optional nested groupings [10].

**What it computes.** Total gene diversity *H*T (the probability that two randomly drawn genes differ) equals mean within-subpopulation diversity *H*S plus between-subpopulation diversity *D*ST [10]. The relative differentiation coefficient *G*ST = *D*ST/*H*T reduces to a weighted average of *F*ST for biallelic loci [10]. This identity holds for any number of alleles, any mating system, and any combination of mutation, selection, and migration [10]. As definitional extensions, the source note also lists the absolute between-subpopulation diversity excluding self-comparisons, *D*m = *s* *D*ST/(*s* − 1) for *s* subpopulations, along with Nei’s *R*ST = *D*m/*H*S. That *R*ST differs from Slatkin’s (1995) microsatellite *R*ST, a separate statistic. For deeper hierarchical nesting, the same source note records *H*T = *H*C + *D*CS + *D*ST.

**Assumptions and where it fails.** Although the algebra requires neither equilibrium nor a fixed mating system [10], the subpopulations must represent genuine sexual demes. A vineyard or cultivar label is no subpopulation, clones fabricate spurious gene identity, and dual domestication reflects two origins that cannot be forced into a single hierarchy.

**Where it is used in this book.** *G*ST does not appear in the chapters. [Chapter 14](14-population-structure.md) quantifies differentiation with Wright’s *F*ST. Source note: [nei-gst](../../theories/nei-gst/THEORY.md).

### B.4.2 Excoffier analysis of molecular variance (AMOVA)

**Purpose.** Partitions molecular variation within a species across nested levels of population subdivision by incorporating divergence among DNA haplotypes [11].

**Input.** A matrix of squared distances between all pairs of sampled haplotypes (such as mitochondrial DNA haplotypes), paired with a hierarchical assignment of populations to groups [11].

**What it computes.** Pairwise haplotype distances enter an analysis-of-variance framework to produce variance components and *F*-statistic analogs termed phi-statistics, capturing the correlation of haplotypic diversity at each level [11]. Substituting alternative distance matrices for different data types or evolutionary assumptions leaves the framework intact [11]. Significance is assessed by permutation, bypassing the normality requirement of standard analysis of variance [11]. In human mitochondrial DNA, incorporating molecular divergence among haplotypes sharpened resolution of population subdivision [11].

**Assumptions and where it fails.** The grouping scheme must mirror a biologically meaningful hierarchy. Dual domestication represents two independent origins instead of a single nested hierarchy, clonal identity by descent creates false shared haplotypes, and a vineyard does not form a deme.

**Where it is used in this book.** No chapter runs AMOVA. [Chapter 14](14-population-structure.md) refers to tests of hierarchical structure only within its list of common pitfalls. Source note: [excoffier-amova](../../theories/excoffier-amova/THEORY.md).

### B.4.3 Slatkin conditional average frequency

**Purpose.** Provides an approximate estimate of overall gene flow among local populations [12].

**Input.** Allele frequencies across multiple local populations and the count of local populations in which each allele appears [12].

**What it computes.** Grouped by the number of local populations an allele occupies, the conditional average frequency is the mean frequency of all alleles present in exactly that many populations [12]. In infinite-alleles simulations combining selection, mutation, and drift, this curve remains nearly invariant to selection strength and mutation rate while responding strongly to gene flow [12]. Across 16 species the metric varied substantially, revealing very low gene flow in several taxa, especially salamanders [12].

**Assumptions and where it fails.** The approach presupposes the infinite-alleles mutation model [12]. Biallelic SNP chips violate that assumption, clonal copies distort occupancy counts and generate false private alleles, and a nursery block does not function as a deme.

**Where it is used in this book.** This statistic is unused in the main text. Chapter 14 instead presents the island-model relation linking *F*ST to migrant number, a separate estimator. Source note: [slatkin-conditional-frequency-gene-flow](../../theories/slatkin-conditional-frequency-gene-flow/THEORY.md).

### B.4.4 Slatkin private-allele estimator

**Purpose.** Estimates the mean number of migrants *N*m exchanged among local populations [13].

**Input.** Allele frequencies across several local populations, focusing on private alleles (those restricted to a single population), together with the number of sampled individuals per population [13].

**What it computes.** Simulations show an approximately linear relationship between the logarithm of *N*m and the logarithm of the mean private-allele frequency, *p*(1) [13]. Rarer private alleles imply higher *N*m. Aside from *N*m and sample size, the relationship changes little across other parameters, and sample-size dependence admits a rough correction [13]. Across 16 species, estimated *N*m spanned values from well above 1 to below 0.1, corroborating Slatkin’s (1981) qualitative findings [12, 13].

**Assumptions and where it fails.** Estimation requires samples of known size drawn from local populations of a single subdivided species [13]. Clonal identity by descent and nursery sports manufacture spurious private alleles, and a vineyard block does not represent a local population.

**Where it is used in this book.** No chapter applies this estimator or treats private alleles. Source note: [slatkin-private-allele-gene-flow](../../theories/slatkin-private-allele-gene-flow/THEORY.md).

### B.4.5 Lewontin–Krakauer test

**Purpose.** Evaluates whether among-population differentiation varies more widely across loci than a common breeding structure permits, treating excess variance as evidence of selection [14].

**Input.** Allele frequencies at multiple polymorphic loci across several populations, or across multiple time points within one population [14].

**What it computes.** For each locus, the apparent inbreeding coefficient equals *F* = *s*(*p*)²/(*p*(1 − *p*)), where *s*(*p*)² is the among-population variance in allele frequency and *p* is the mean frequency [14]. In this appendix, *s*(*p*)² uses denominator *n*, the number of populations. Literature usage splits between *n* and *n* − 1, a difference of a factor of two when only two populations are compared; the choice here is an editorial convention not attributed to the 1973 paper. Because shared breeding structure affects every locus alike, significant heterogeneity of *F* across loci indicates selection, and the original paper supplies both the statistical properties of *F* and heterogeneity tests [14]. Global human polymorphic genes exhibited highly significant heterogeneity, whereas temporal allele-frequency series in *Dacus oleae* did not [14].

**Assumptions and where it fails.** Sampled groups must share one uniform breeding structure [14]. Dual domestication and human translocation break that premise, grafted cultivars and vineyards do not act as demes, clonal identity by descent distorts *F*, and a principal-component plot cannot substitute for a table of outlier loci.

**Where it is used in this book.** No chapter cites this test by name. [Chapter 14](14-population-structure.md) cautions against adopting a non-spatial island model as the null for hierarchical or outlier tests under isolation by distance. [Chapter 9](09-hard-soft-sweeps.md) examines empirical outlier scans and lists treating empirical outliers as proof of selection without a simulated neutral distribution among its common mistakes. [Chapter 12](12-introgression-hybrid-speciation.md) observes that *D* outliers cluster inside low-diversity regions. [Appendix A](appendix-a-rejected-claims-pitfalls.md) likewise states that empirical outliers cannot establish selection absent a simulated neutral distribution. Source note: [lewontin-krakauer-fst-outliers](../../theories/lewontin-krakauer-fst-outliers/THEORY.md).

## B.5 Tests on polymorphism, divergence and the genealogy

### B.5.1 Hudson–Kreitman–Aguadé (HKA) test

**Purpose.** Evaluates the neutral-theory prediction that genomic regions evolving quickly between species should also carry greater polymorphism within species [15].

**Input.** Sequence data spanning at least two genomic regions: an interspecific comparison measuring divergence, paired with an intraspecific polymorphism sample covering the same regions in at least one species [15].

**What it computes.** Under a constant-rate neutral model, loci with elevated interspecific divergence should display elevated intraspecific polymorphism; the HKA test provides a conservative statistical check of that proportionality [15]. Comparing *Drosophila melanogaster* and *D. sechellia*, the test rejected neutrality across *Adh* and its 5′ flanking region in a direction consistent with balanced polymorphism in the coding sequence [15].

**Assumptions and where it fails.** Application requires comparable homologous regions, an intraspecific sample, and a genuine interspecific comparison [15]. A cultivar panel equates neither to two species nor to a random sample, clonal identity by descent generates spurious polymorphism, and domestication is no species split.

**Where it is used in this book.** No chapter applies the HKA test. Chapter 3 relies on the McDonald–Kreitman test (Figure 3.3), a distinct comparison of polymorphism and divergence. Source note: [hka-test](../../theories/hka-test/THEORY.md).

### B.5.2 Fu–Li tests of neutrality

**Purpose.** Tests whether all mutations in a DNA sample conform to neutrality by contrasting variants on external versus internal branches of the sample genealogy [16].

**Input.** A random sample of DNA sequences drawn from a single population [16].

**What it computes.** External mutations sit on terminal branches leading to single sequences, whereas internal mutations lie on branches shared by multiple sequences [16]. Under neutrality, the expected number of external mutations equals *θ* = 4*N*e*μ* (with *μ* the mutation rate per gene per generation), independent of sample size [16]. Selection shifts the external-mutation count away from this expectation while affecting internal counts far less [16]. Pairing these properties with two standard estimators of *θ* yields a family of statistics, including Fu and Li’s *D* and *F* [16].

**Assumptions and where it fails.** Valid inference requires a random sample from a single population [16]. Demographic histories that mimic selection also shift external mutation counts. Clone-private SNPs do not qualify as external mutations, and clonal identity by descent manufactures them artificially.

**Where it is used in this book.** None of the chapters applies these tests. [Chapter 5](05-coalescent.md) computes Tajima’s *D*, which does not separate external from internal branches. Source note: [fu-li-tests](../../theories/fu-li-tests/THEORY.md).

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

Begin with the biological question, verify that the available data satisfy the input column, and turn to the listed section for assumptions and failure modes. Because the source notes identify clones and close relatives as a hazard for every method listed here, filter them out before applying any of these tools to a clonal crop such as grapevine.

![Figure B.3](../figures/external/F_appB_methods_selection_overview.png)

**Figure B.3. Decision-flow overview of population genomic methods covered in Appendix B.** Depending on the evolutionary question and data type (allele frequencies, multi-locus genotypes, or aligned DNA sequences), the guide routes readers to four method families: **(a) Neutral theory models (Section B.2)** for baseline drift and fixation expectations (infinite-alleles model $\theta = 4N_e\mu$, Kimura–Ohta mean fixation time $4N_e$, and Kimura's 1955 diffusion model); **(b) Diversity and genetic distance (Section B.3)** for within-population polymorphism and pairwise divergence (Nei–Li nucleotide diversity $\pi$, Nei genetic distance $D$ and unbiased heterozygosity $H$, Kimura two-parameter distance, and Tajima–Nei distance); **(c) Differentiation and gene flow (Section B.4)** for population structure, migration rate $N_m$, and outlier detection (Nei $G_{ST}$, Excoffier AMOVA, Slatkin conditional average frequency and private-allele estimators, and the Lewontin–Krakauer test); and **(d) Polymorphism, divergence, and genealogy tests (Section B.5)** for distinguishing neutrality from selection or demography (Hudson–Kreitman–Aguadé HKA test and Fu–Li $D$ and $F$ tests). Bottom panels summarize the primary assumptions and caveats for each family. Schematic prepared for this book. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## Additional figures from open sources

The figures below are drawn from open-access papers, Wikimedia Commons, and public-domain collections. Each caption states the original source and licence.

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
