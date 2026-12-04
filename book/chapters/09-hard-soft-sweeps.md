# Chapter 9. Hard and soft sweeps

**Status: Verified (selective sweeps occur); hard versus soft sweep frequency Contested.** Strong positive selection leaves a local footprint of reduced diversity, a skewed frequency spectrum and long haplotypes, and classic cases such as lactase persistence and the maize domestication gene tb1 are confirmed by functional work. Theory also shows that adaptation from standing variation or recurrent mutation can produce soft sweeps with weaker footprints. Whether soft sweeps dominate adaptation in humans, Drosophila or crops is disputed, because demography and background selection can produce the same patterns.

Related notes in this repository: [hitchhiking-sweeps](../../theories/hitchhiking-sweeps/THEORY.md), [soft-sweep](../../theories/soft-sweep/THEORY.md), [kaplan-coalescent-hitchhiking](../../theories/kaplan-coalescent-hitchhiking/THEORY.md), [braverman-hitchhiking-sfs](../../theories/braverman-hitchhiking-sfs/THEORY.md), [wiehe-stephan-hitchhiking-alpha-v](../../theories/wiehe-stephan-hitchhiking-alpha-v/THEORY.md), [genetic-draft](../../theories/genetic-draft/THEORY.md), [fay-wu-h](../../theories/fay-wu-h/THEORY.md).

## 9.1 Statement and history

### 9.1.1 Statement of the theory

Populations adapt to novel environments through selection on new mutations or on pre-existing genetic variation [44]. In a hard sweep, a single new mutation rises to fixation, reducing linked neutral heterozygosity as a function of recombination distance [1, 9]. In a soft sweep, several copies contribute from standing variation, recurrent mutation or migration, leaving weaker footprints [9, 10, 11].

### 9.1.2 History and key papers

Maynard Smith and Haigh showed that when a favourable substitution occurs, heterozygosity at linked neutral loci is reduced, by an amount that falls with recombination distance from the selected site [1]. Kaplan, Hudson and Langley described this hitchhiking effect with the coalescent and showed that in regions of low crossing over, strongly selected substitutions can substantially reduce the number of polymorphic sites [2]. Fay and Wu showed that hitchhiking also produces an excess of high-frequency derived variants, a pattern they measured with the statistic H [3]. Kim and Stephan, and later Nielsen and colleagues, turned the spatial pattern of reduced variation and skewed frequency spectrum into composite likelihood tests that also estimate the location and strength of selection [4, 5]. A different family of tests looks for long haplotypes around alleles that rose in frequency too fast for recombination to break them down [6, 7, 8].

These models described a hard sweep. Hermisson and Pennings asked what happens when selection acts on alleles already present in the population; using diffusion theory, they found that adaptation from standing variation is favoured when selection is weak or when the selection coefficient and mutation rate are both high, and that sweeps in which several copies of the allele contribute, which they called soft sweeps, have weaker footprints [9]. Pennings and Hermisson then showed with coalescent theory that recurrent mutation or migration during the selective phase can also make soft sweeps likely for realistic mutation rates [10]. Przeworski, Coop and Wall showed that selection on standing variation can leave a weak signature and often removes rare alleles, unlike the pattern that genome scans had been designed to find [11].

## 9.2 What the theory predicts

### 9.2.1 Footprint of a hard sweep

A hard sweep produces reduced diversity centred on the selected site, an excess of rare and of high-frequency derived alleles nearby, and one long haplotype at high frequency [3, 4, 7].

### 9.2.2 Footprint of a soft sweep

A soft sweep leaves several haplotypes at high frequency, each carrying the adaptive allele, so diversity is reduced less and haplotype homozygosity is spread over two or more haplotypes (Figure 9.1) [10, 12]. For incomplete and standing-variation sweeps, the haplotype statistic nSL retains at least as much power as classic single-population methods while resisting recombination rate variation [49].

### 9.2.3 When soft sweeps are expected

With recurrent mutation, soft sweeps become common in samples once the population-scaled beneficial mutation rate θ = 4Neu (where Ne is effective population size and u is the beneficial mutation rate) approaches 0.1 and dominate when θ is above 1 (Figure 9.2a); they are also expected when the allele was already present before selection began [9, 10]. Compared with new mutations, adaptation from standing variation is likely to lead to faster evolution, the fixation of more small-effect alleles and the spread of more recessive alleles [44].

### 9.2.4 Reliability of scans

Empirical genome scans should miss many targets of selection, and more of them when the favoured allele is recessive or was previously neutral standing variation [13]. Haplotype tests including nSL retain sensitivity to demographic assumptions [49], so discriminating standing-variation from de novo sweeps relies on combining statistics under explicit models [45].

## 9.3 Evidence for

### 9.3.1 Human case studies

Long-range haplotype tests identified strong candidate sweeps, including genes for skin pigmentation and hair-follicle development, and pairs of genes in the same pathway selected in the same population [6, 8]. Lactase persistence in east Africa arose from mutations different from the European one, on different haplotypes, and the African alleles show extended haplotype homozygosity consistent with a sweep within the last ~7,000 years [14]. Voight and colleagues found widespread signals of recent selection on alleles that had not yet reached fixation [7]. Using Approximate Bayesian Computation on seven strong human sweeps, Peter, Huerta-Sanchez and Nielsen inferred that ADH1B, LCT and EDAR seemed to sweep from new mutations, ASPM and PSCA were most likely affected by standing variation, TRPV6 showed selection, and G6PD fitted neither neutral nor sweep models, presumably owing to balancing selection [45]. With nSL on HapMap3 Yoruban data, Ferrer-Admetlla and colleagues found strong evidence of selection on lipid-metabolism genes [49].

### 9.3.2 Soft sweeps in Drosophila

At the insecticide-resistance locus Ace in D. melanogaster, multiple resistance alleles evolved quickly and repeatedly within populations, which implies an effective population size large enough that adaptation is not limited by mutation [15]. Garud and colleagues developed the H12 and H2/H1 statistics and found that the top 50 peaks in North American flies are more easily produced by soft than by hard sweeps (Figure 9.1) [12].

### 9.3.3 Machine learning

S/HIC and its unphased successor diploS/HIC classify windows as hard sweep, soft sweep, linked or neutral and are robust to misspecified demography [16, 17]. Applied to six human populations, S/HIC suggested that soft sweeps account for most recent adaptation [18].

### 9.3.4 Theory overviews

Stephan, and Hermisson and Pennings, summarise how sweep models extend to population structure, interference among sweeps and adaptation from standing variation [19, 20].

## 9.4 Evidence against, and difficulties

### 9.4.1 Hard sweeps may be rare in humans

In 179 human genomes, the trough in diversity around human-specific amino acid substitutions is no deeper than around synonymous substitutions, suggesting that classic sweeps were not the dominant mode of human adaptation over the last ~250,000 years [21]. Pritchard, Pickrell and Coop argued that polygenic adaptation, which leaves no classic sweep signature, may be more important [22].

### 9.4.2 Soft sweep claims are disputed

Jensen argued that empirical and experimental evidence does not yet support models in which adaptation is not limited by mutation [23]. Harris, Sackman and Jensen re-examined three studies that reported pervasive soft sweeps and found that the methods give very high false-positive rates under hard sweep and neutral models with realistic demography [24]. Fluctuating selection can also maintain polymorphisms without fixation: in a North American orchard, Bergland and colleagues found hundreds of seasonally oscillating polymorphisms in D. melanogaster, consistent with balancing selection maintaining alleles likely millions of years old [55].

### 9.4.3 Demography

Empirical outlier scans miss many, in some cases most, targets of selection; the false-discovery rate is higher after a bottleneck, for recessive alleles and for selection on standing variation, so the loci found are an unrepresentative subset [13]. Harris and colleagues found that hard sweeps under a well-fitted demographic history can explain data that had been read as soft sweeps [24].

### 9.4.4 Background selection

Purifying selection at linked sites also reduces diversity and skews the frequency spectrum, so sweep scans need a null model that includes it (Chapter 8) [19]. SweepFinder therefore typically used only variable sites; Huber and colleagues showed in simulations that adding invariable sites, outgroup fixed differences and locally reduced effective population size for background selection improves power and localisation while controlling mutation rate variation [59].

## 9.5 Status and reasoning

### 9.5.1 Status label and its reasons

**Sweeps are verified; the relative frequency of hard and soft sweeps is contested.** Individual sweeps are confirmed by functional and phenotypic work [14, 25], and theory for soft sweeps is well established [9, 10]. Genome-wide claims that one mode dominates conflict with each other [18, 21, 24], and the answer depends on demographic models that are themselves uncertain.

### 9.5.2 What would change the verdict

Settling the relative frequency of hard and soft sweeps requires separating selection modes without fragile demographic assumptions. Classifiers need validation with low false-positive rates under realistic demographic models [24] that also include mutation rate variation and background selection [59]. Temporal series from ancient DNA [30, 56] and evolve-and-resequence experiments [51] track allele trajectories directly across selection, though ancient datasets remain limited by postmortem damage, fragmentation, low coverage and typically low sample size [56]. Functionally anchored benchmarks are also needed beyond humans and Drosophila [需补引: cross-taxon empirical benchmarks comparing hard and soft sweep frequencies across plants, animals and microbes].

## 9.6 Plants, crops and grapevine

### 9.6.1 Maize

Wang and colleagues found that the effects of selection on teosinte branched1 (tb1) during maize domestication were limited to the regulatory region of the gene and could not be detected in its protein-coding region; high recombination and a prolonged domestication period probably limited them [26]. Studer, Zhao, Ross-Ibarra and Doebley later showed that a Hopscotch transposon insertion in this regulatory region enhances tb1 expression and partly explains the greater apical dominance of maize; the insertion predates domestication by at least 10,000 years, so selection acted on standing variation [25]. Genome-wide, Hufford and colleagues found evidence for recovery of diversity after domestication, likely introgression from wild relatives, and stronger selection during domestication than during improvement [27].

### 9.6.2 Grapevine

Across 472 Vitis accessions, Liang and colleagues found selective sweeps associated with berry edibility and stress resistance [28]. In 345 wild and cultivated grapes, Xiao and colleagues inferred with machine learning that soft sweeps were the dominant signal of artificial selection, and that genes for aromatic compounds were enriched in regions that were both selected and introgressed from wild European grapes [29].

### 9.6.3 Clonal crops

In a clonally propagated crop, a cultivar is a single genotype, so a sweep happens among cultivars by breeders choosing parents, not within a population. Scans across cultivars therefore mix selection, pedigree structure and introgression, and need a demographic null that includes them [28, 29].

## 9.7 How to test it with public data

### 9.7.1 Data

Phased population genomes come from public resources including the 1000 Genomes Project for humans, the Drosophila Genetic Reference Panel, maize HapMap panels, and published grapevine resequencing panels [28, 29]. Larger sample sizes improve detection precision [48]. Experimental Pool-Seq [52] and ancient DNA transects [30] provide temporal data.

### 9.7.2 Tools

For composite likelihood scans of site frequency spectra [5], SweepFinder2 improves sensitivity, robustness to mutation rate variation and background selection, and recombination-map support [47], while SweeD offers a parallelised, checkpointed extension running up to 22 times faster sequentially than SweepFinder, scaling to thousands of sequences and calculating neutral spectra from demographic models [48]. Selscan computes iHS [7]; nSL detects incomplete hard and soft sweeps without a genetic map and resists recombination rate variation [49]. H12 and H2/H1 target soft-sweep structure [12], diploS/HIC classifies unphased data [17], and CLUES approximates full likelihoods over ancestral recombination graphs [57]. Nulls use msprime or discoal.

### 9.7.3 Analysis

Fit a demographic model to putatively neutral sites far from genes, then simulate neutral data and hard and soft sweeps under that model. Compute scan statistics on real and simulated data and set thresholds from simulations, not empirical percentiles [13]. Classify windows as hard or soft only if simulations show the classes can be separated for your sample size and demography [24]. Outgroup fixed differences and local effective population size reductions can control mutation rate variation and background selection [59]. The script [`scripts/ch09_sweeps_figures.py`](../scripts/ch09_sweeps_figures.py) computes the probability that a sample shows more than one origin of an adaptive allele (Figure 9.2).

### 9.7.4 What would break the theory

A strong, functionally confirmed adaptive allele with no reduction of linked diversity and no haplotype structure, in a region with normal recombination, would break the theory.

## 9.8 Recent discoveries, 2015–2026

### 9.8.1 Time-series and evolve-and-resequence data observe sweeps directly

In 2010, Burke and colleagues resequenced D. melanogaster after over 600 generations of laboratory selection for accelerated development (∼20% faster) and found differentiation at several dozen regions among 688,520 intermediate-frequency SNPs without classic sweeps fixing new unconditionally advantageous mutations, pointing towards incomplete or soft sweeps [32]. Since 2015, direct time series have traced selection across genomes [30, 56]. Mathieson and colleagues scanned 230 ancient West Eurasians (6500 to 300 BC; 163 newly reported, including Anatolian Neolithic farmers and a 5600 to 300 BC Samara steppe transect), detecting selection on diet, pigmentation, immunity and two episodes on height [30]. Skoglund and Mathieson reviewed how prehistoric human genomes record agricultural expansions across Africa, Europe and Oceania and natural selection shaping phenotypic diversity, though Asia and Africa remain understudied [31]. Dehasque and colleagues noted that ancient DNA time series quantify selection before, during and after allele shifts, while postmortem damage, fragmentation, low coverage and typically low sample size remain constraints [56].

In experimental evolution, Long and colleagues reviewed evolve-and-resequence studies across RNA, bacteria, yeast and D. melanogaster, attributing outcome differences largely to starting population size, pre-existing variation, recombination rate and adaptive landscapes [51]. Across twelve E. coli populations sequenced every 500 generations through 60,000 generations, Good and colleagues observed sustained rapid molecular adaptation with competing beneficial variants, quasi-stable coexistence in most populations, and shifting targets from epistasis and contingency [50]. Exposing 10 D. simulans replicates to a new temperature regime, Barghi and colleagues found convergent phenotypes and 99 selected alleles (mean selection coefficient s = 0.059), each rising in only a subset of replicates, fitting redundancy and quantitative trait models better than independent sweeps [33]. Buffalo and Coop showed analytically that temporal autocovariance in neutral allele-frequency changes over tens of generations estimates additive fitness variance, drift-effective population size and the linked-selection variance share [54]. From contemporary genomes, CLUES improved power to detect selection relative to nSL and SDS in simulations, inferred the MCM6 trajectory in Europeans and the EDAR trajectory in Han Chinese (finding EDAR much older than previously claimed), and found evidence of strong selection, particularly within the last 5,000 years, at ASIP, KITLG and TYR, much older selection at OCA2/HERC2, and no evidence of selection on TYRP1 [57].

### 9.8.2 Machine-learning detection of sweeps and its limits

Schrider and Kern reviewed supervised machine learning as an emerging paradigm in population genomics whose recent applications outperform competing methods yet remain underused [35]. S/HIC and diploS/HIC classify windows as hard sweep, soft sweep, linked or neutral while resisting misspecified demography [16, 17]; applied to six human populations, S/HIC suggested that soft sweeps account for most recent adaptation [18]. Beyond summary statistics, Flagel, Brandvain and Schrider encoded sequence alignments as images for likelihood-free convolutional neural networks (CNNs) applied to a number of evolutionary questions, finding that CNNs frequently match or exceed the accuracy of current methods, including on problems without detailed theoretical treatments [42].

Other frameworks model correlated statistics directly. Sugden and colleagues introduced SWIF(r), a probabilistic method trained on demographic simulations that models the joint distributions of selection statistics and calculates posterior sweep probabilities per site; in 45 ‡Khomani San hunter-gatherers of southern Africa, SWIF(r) found adaptive enrichment in metabolism and obesity genes [43]. Mughal and DeGiorgio introduced Trendsetter, a penalised regression method using trend filtering and regularisation for spatially correlated statistics; Trendsetter classifies hard and soft sweeps, resists extensive missing data and strong background selection, has power comparable to similar current approaches, and recovered LCT in Europeans and EDAR in East Asians plus novel human candidates [58]. Yet classifiers remain sensitive to training assumptions: Harris, Sackman and Jensen re-examined soft-sweep claims and found very high false-positive rates under realistic demographic neutral and hard-sweep models [24].

### 9.8.3 Polygenic adaptation signals weaker than first claimed

In 2014, Berg and Coop combined additive GWAS effect sizes with a neutral genetic-value drift model across populations and reported putative local polygenic adaptation signals in the Human Genome Diversity Panel for height and several other traits, noting caveats [36]. In 2016, Field and colleagues introduced the singleton density score (SDS) and applied it to over 3,000 human genomes, reporting that Europeans were likely to have experienced selection over the past ∼100 generations (2,000 to 3,000 years) on skin and hair pigmentation and height [39].

Re-analyses in homogeneous biobank data weakened the height claim [37, 38]. Earlier studies relied on GIANT Consortium meta-analysis effect sizes; repeating them in the UK Biobank, Sohail and colleagues showed that polygenic adaptation signals built from many sub-significant SNPs are extremely sensitive to uncorrected population stratification, implying cautious interpretation of typical polygenic scores [37]. Independently in the UK Biobank, Berg and colleagues found European polygenic height signals were strongly attenuated or absent, provided evidence that prior analyses were confounded by stratification, and concluded strong polygenic adaptation on height now lacks support and GWAS stratification corrections may not always suffice [38]. Novembre and Barton advised treading lightly when interpreting polygenic tests of selection [40], and Barton, Hermisson and Nordborg emphasised great care when interpreting GWAS-based claims about human variation [41]. Reviewing polygenic adaptation broadly, Barghi, Hermisson and Schlötterer argued that most adaptation processes are polygenic, identifying locus heterogeneity and replicate non-parallelism as hallmarks of redundancy [34].

## 9.9 Common mistakes

- Using empirical outliers as proof of selection without a simulated neutral distribution [13].
- Calling a sweep soft because several haplotypes are present, without checking that an old hard sweep or a bottleneck could give the same result [24].
- Treating reduced diversity alone as a sweep; background selection [19, 59], mutation rate variation [59] and recombination rate variation [49] also confound diversity and sweep statistics.
- Reporting outlier candidates as domestication genes without functional or association evidence, given empirical scan false-discovery rates [13] and the functional work needed for targets such as tb1 [25].

## 9.10 Open questions

### 9.10.1 What share of adaptation proceeds by hard sweeps, soft sweeps or polygenic shifts in different species [18, 22, 24]?

Estimates diverge even within one species. In humans, diversity around amino acid substitutions suggested classic sweeps were rare [21] and polygenic adaptation was proposed as a larger contributor [22], whereas S/HIC inferred that soft sweeps accounted for most recent adaptation [18] and Harris, Sackman and Jensen showed hard sweeps under realistic demography mimic soft sweeps [24]. Genomic panels exist for humans and Drosophila [12, 18, 21], alongside laboratory studies showing almost 5,000 deviating SNPs (false discovery rate < 0.005%) after 15 generations [53], incomplete or soft sweeps over 600 generations [32], and redundant polygenic shifts [33]. Jointly inferring demography, background selection and selection across temporal and natural datasets would clarify species shares [24, 51, 56].

### 9.10.2 Can hard and soft sweeps be told apart once demography, background selection and sweep age are uncertain?

Bottlenecks and old hard sweeps can leave multiple haplotypes mimicking soft sweeps [24], while background selection [19, 59] and mutation rate variation [59] distort diversity and frequency spectra. Simulations show that statistics such as nSL remain sensitive to demographic assumptions [49], and re-analyses of human, fly and viral studies reported very high false-positive rates for soft-sweep calls under realistic demography [24]. Newer methods incorporate background selection [59], resist it [58] or integrate over ancestral recombination graphs [57]. Benchmarking classifiers across wide uncertainty in demography, background selection and sweep age, anchored by ancient DNA or experimental time series observing trajectories directly, would show where hard and soft sweeps remain separable [24, 56, 57].

### 9.10.3 How should sweep scans be done in clonal perennial crops where recombination happens only in breeding crosses?

Hitchhiking models describe how recombination and crossing over restrict linked footprints in sexual populations [1, 2], whereas in a clonally propagated crop each cultivar is one genotype and sweeps occur among cultivars as breeders select parents [28, 29]. Resequencing panels exist for grapevine, including 472 Vitis accessions [28] and 345 wild and cultivated grapes [29], where scans mix selection with pedigree structure and introgression [28, 29]. Sweep-scan frameworks calibrated for clonal perennial breeding remain underdeveloped [需补引: dedicated sweep-scan methodology for clonal perennial crops]. Simulating demographic and pedigree nulls representing clonal propagation, episodic crossing and wild introgression, tested against functionally confirmed targets, would establish reliable scan procedures.

### 9.10.4 How common are sweeps from standing variation in humans and in crops?

Adaptation from standing variation is likely to proceed faster, fix more small-effect alleles and spread more recessive alleles than new mutations [44], but its weak footprint and loss of rare alleles cause scans to miss many targets [11, 13]. In humans, Approximate Bayesian Computation across seven strong sweeps inferred that ASPM and PSCA were most likely affected by standing variation whereas ADH1B, LCT and EDAR seemed to sweep from new mutations [45]. In maize, the Hopscotch insertion at tb1 predates domestication by at least 10,000 years [25], while genome-wide crop estimates remain sparse [需补引: genome-wide estimates of standing-variation sweep frequency in crops]. Estimating allele ages with ancient DNA, wild progenitors and genealogy-based trajectories would quantify standing-variation sweep rates [25, 45, 56, 57].

### 9.10.5 How can a sweep be told apart from a polygenic shift at the same locus?

Polygenic adaptation shifts allele frequencies subtly across many loci [36, 54], yet larger-effect loci can resemble sweeps and uncorrected stratification can inflate polygenic tests [37, 38]. Signals of selection on European polygenic height scores were strongly attenuated or absent in UK Biobank re-analyses, which indicated stratification confounding [37, 38]. Experimental evolution in D. simulans showed genetic redundancy creates locus heterogeneity and replicate non-parallelism rather than uniform sweeps [33, 34], while temporal autocovariance estimates linked-selection variance from polygenic fitness variation over tens of generations [54]. Separating a sweep from a polygenic shift at the same locus requires combining stratification-controlled effect estimates with temporal trajectories and replicate comparisons [34, 37, 38, 54].

### 9.10.6 How much of adaptive introgression is a sweep?

Beneficial alleles acquired from related lineages may accelerate adaptation in new environments, raising the question of how often introgressed variants leave sweep footprints rather than persisting polymorphically [46]. In humans, modern and ancient genomes have identified multiple regions with strong evidence for archaic adaptive introgression using statistical methods detecting introgressed fragments and testing for positive selection [46]. In crops, wild-relative introgression contributed to maize diversity recovery [27], and grapevine aromatic-compound genes were enriched in regions both selected and introgressed from wild European grapes [29]; cross-species estimates of sweep fractions remain scarce [需补引: cross-species estimates of the fraction of adaptive introgression producing selective sweeps]. Jointly modelling admixture timing, donor divergence and selection in modern and ancient genomes would measure how often introgressed variants sweep [46, 56].

## Figures

![Figure 9.1](../figures/ch09/published/garud2015_fig4.png)

**Figure 9.1.** Haplotype homozygosity statistics for hard (red, top row) and soft (blue, bottom row) sweeps. Each square has sides that represent haplotype frequencies from 0 to 1. H1 is the sum of squared haplotype frequencies (the coloured area); H12 combines the two most common haplotypes before squaring, so it detects hard and soft sweeps with more similar power; H2 excludes the most common haplotype and is larger for soft sweeps, so H2/H1 helps to tell the two apart. Reproduced unchanged from Garud NR, Messer PW, Buzbas EO, Petrov DA (2015) Recent selective sweeps in North American Drosophila melanogaster show signatures of soft sweeps. *PLoS Genetics* 11:e1005004, Figure 4. https://doi.org/10.1371/journal.pgen.1005004. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 9.2](../figures/ch09/fig09_2_soft_sweep_probability.png)

**Figure 9.2.** (a) Probability that a sample of n copies, taken when an adaptive allele from recurrent mutation reaches fixation, carries more than one independent origin of the allele, as a function of θ = 4Neu, from the Ewens sampling formula: 1 − ∏ i / (i + θ) for i = 1 … n − 1, following Pennings and Hermisson (2006). (b) The footprints of hard and soft sweeps and what can mimic them. Computed values; made with [`scripts/ch09_sweeps_figures.py`](../scripts/ch09_sweeps_figures.py).

## References

1. Maynard Smith J, Haigh J (1974) The hitch-hiking effect of a favourable gene. *Genetical Research* 23:23-35. https://doi.org/10.1017/s0016672300014634
2. Kaplan NL, Hudson RR, Langley CH (1989) The "hitchhiking effect" revisited. *Genetics* 123:887-899. https://doi.org/10.1093/genetics/123.4.887
3. Fay JC, Wu CI (2000) Hitchhiking Under Positive Darwinian Selection. *Genetics* 155:1405-1413. https://doi.org/10.1093/genetics/155.3.1405
4. Kim Y, Stephan W (2002) Detecting a Local Signature of Genetic Hitchhiking Along a Recombining Chromosome. *Genetics* 160:765-777. https://doi.org/10.1093/genetics/160.2.765
5. Nielsen R, Williamson S, Kim Y, et al. (2005) Genomic scans for selective sweeps using SNP data. *Genome Research* 15:1566-1575. https://doi.org/10.1101/gr.4252305
6. Sabeti PC, Reich DE, Higgins JM, et al. (2002) Detecting recent positive selection in the human genome from haplotype structure. *Nature* 419:832-837. https://doi.org/10.1038/nature01140
7. Voight BF, Kudaravalli S, Wen X, et al. (2006) A Map of Recent Positive Selection in the Human Genome. *PLoS Biology* 4:e72. https://doi.org/10.1371/journal.pbio.0040072
8. Sabeti PC, Varilly P, Fry B, et al. (2007) Genome-wide detection and characterization of positive selection in human populations. *Nature* 449:913-918. https://doi.org/10.1038/nature06250
9. Hermisson J, Pennings PS (2005) Soft Sweeps. *Genetics* 169:2335-2352. https://doi.org/10.1534/genetics.104.036947
10. Pennings PS, Hermisson J (2006) Soft Sweeps II—Molecular Population Genetics of Adaptation from Recurrent Mutation or Migration. *Molecular Biology and Evolution* 23:1076-1084. https://doi.org/10.1093/molbev/msj117
11. Przeworski M, Coop G, Wall JD (2005) THE SIGNATURE OF POSITIVE SELECTION ON STANDING GENETIC VARIATION. *Evolution* 59:2312-2323. https://doi.org/10.1111/j.0014-3820.2005.tb00941.x
12. Garud NR, Messer PW, Buzbas EO, et al. (2015) Recent Selective Sweeps in North American Drosophila melanogaster Show Signatures of Soft Sweeps. *PLOS Genetics* 11:e1005004. https://doi.org/10.1371/journal.pgen.1005004
13. Teshima KM, Coop G, Przeworski M (2006) How reliable are empirical genomic scans for selective sweeps? *Genome Research* 16:702-712. https://doi.org/10.1101/gr.5105206
14. Tishkoff SA, Reed FA, Ranciaro A, et al. (2007) Convergent adaptation of human lactase persistence in Africa and Europe. *Nature Genetics* 39:31-40. https://doi.org/10.1038/ng1946
15. Karasov T, Messer PW, Petrov DA (2010) Evidence that Adaptation in Drosophila Is Not Limited by Mutation at Single Sites. *PLoS Genetics* 6:e1000924. https://doi.org/10.1371/journal.pgen.1000924
16. Schrider DR, Kern AD (2016) S/HIC: Robust Identification of Soft and Hard Sweeps Using Machine Learning. *PLOS Genetics* 12:e1005928. https://doi.org/10.1371/journal.pgen.1005928
17. Kern AD, Schrider DR (2018) diploS/HIC: An Updated Approach to Classifying Selective Sweeps. *G3 Genes|Genomes|Genetics* 8:1959-1970. https://doi.org/10.1534/g3.118.200262
18. Schrider DR, Kern AD (2017) Soft Sweeps Are the Dominant Mode of Adaptation in the Human Genome. *Molecular Biology and Evolution* 34:1863-1877. https://doi.org/10.1093/molbev/msx154
19. Stephan W (2019) Selective Sweeps. *Genetics* 211:5-13. https://doi.org/10.1534/genetics.118.301319
20. Hermisson J, Pennings PS (2017) Soft sweeps and beyond: understanding the patterns and probabilities of selection footprints under rapid adaptation. *Methods in Ecology and Evolution* 8:700-716. https://doi.org/10.1111/2041-210x.12808
21. Hernandez RD, Kelley JL, Elyashiv E, et al. (2011) Classic Selective Sweeps Were Rare in Recent Human Evolution. *Science* 331:920-924. https://doi.org/10.1126/science.1198878
22. Pritchard JK, Pickrell JK, Coop G (2010) The Genetics of Human Adaptation: Hard Sweeps, Soft Sweeps, and Polygenic Adaptation. *Current Biology* 20:R208-R215. https://doi.org/10.1016/j.cub.2009.11.055
23. Jensen JD (2014) On the unfounded enthusiasm for soft selective sweeps. *Nature Communications* 5:5281. https://doi.org/10.1038/ncomms6281
24. Harris RB, Sackman A, Jensen JD (2018) On the unfounded enthusiasm for soft selective sweeps II: Examining recent evidence from humans, flies, and viruses. *PLOS Genetics* 14:e1007859. https://doi.org/10.1371/journal.pgen.1007859
25. Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
26. Wang RL, Stec A, Hey J, et al. (1999) The limits of selection during maize domestication. *Nature* 398:236-239. https://doi.org/10.1038/18435
27. Hufford MB, Xu X, van Heerwaarden J, et al. (2012) Comparative population genomics of maize domestication and improvement. *Nature Genetics* 44:808-811. https://doi.org/10.1038/ng.2309
28. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
29. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
[30] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[31] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[32] Burke MK, Dunham JP, Shahrestani P, et al. (2010) Genome-wide analysis of a long-term evolution experiment with Drosophila. *Nature* 467:587-590. https://doi.org/10.1038/nature09352
[33] Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128
[34] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z
[35] Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
[36] Berg JJ, Coop G (2014) A Population Genetic Signal of Polygenic Adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412
[37] Sohail M, Maier RM, Ganna A, et al. (2019) Polygenic adaptation on height is overestimated due to uncorrected stratification in genome-wide association studies. *eLife* 8. https://doi.org/10.7554/elife.39702
[38] Berg JJ, Harpak A, Sinnott-Armstrong N, et al. (2019) Reduced signal for polygenic adaptation of height in UK Biobank. *eLife* 8. https://doi.org/10.7554/elife.39725
[39] Field Y, Boyle EA, Telis N, et al. (2016) Detection of human adaptation during the past 2000 years. *Science* 354:760-764. https://doi.org/10.1126/science.aag0776
[40] Novembre J, Barton NH (2018) Tread Lightly Interpreting Polygenic Tests of Selection. *Genetics* 208:1351-1355. https://doi.org/10.1534/genetics.118.300786
[41] Barton N, Hermisson J, Nordborg M (2019) Why structure matters. *eLife* 8. https://doi.org/10.7554/elife.45380
[42] Flagel L, Brandvain Y, Schrider DR (2018) The Unreasonable Effectiveness of Convolutional Neural Networks in Population Genetic Inference. *Molecular Biology and Evolution* 36:220-238. https://doi.org/10.1093/molbev/msy224
[43] Sugden LA, Atkinson EG, Fischer AP, et al. (2018) Localization of adaptive variants in human genomes using averaged one-dependence estimation. *Nature Communications* 9. https://doi.org/10.1038/s41467-018-03100-7
[44] Barrett R, Schluter D (2008) Adaptation from standing genetic variation. *Trends in Ecology & Evolution* 23:38-44. https://doi.org/10.1016/j.tree.2007.09.008
[45] Peter BM, Huerta-Sanchez E, Nielsen R (2012) Distinguishing between Selective Sweeps from Standing Variation and from a De Novo Mutation. *PLoS Genetics* 8:e1003011. https://doi.org/10.1371/journal.pgen.1003011
[46] Racimo F, Sankararaman S, Nielsen R, et al. (2015) Evidence for archaic adaptive introgression in humans. *Nature Reviews Genetics* 16:359-371. https://doi.org/10.1038/nrg3936
[47] DeGiorgio M, Huber CD, Hubisz MJ, et al. (2016) SweepFinder2: increased sensitivity, robustness and flexibility. *Bioinformatics* 32:1895-1897. https://doi.org/10.1093/bioinformatics/btw051
[48] Pavlidis P, Živković D, Stamatakis A, et al. (2013) SweeD: Likelihood-Based Detection of Selective Sweeps in Thousands of Genomes. *Molecular Biology and Evolution* 30:2224-2234. https://doi.org/10.1093/molbev/mst112
[49] Ferrer-Admetlla A, Liang M, Korneliussen T, et al. (2014) On Detecting Incomplete Soft or Hard Selective Sweeps Using Haplotype Structure. *Molecular Biology and Evolution* 31:1275-1291. https://doi.org/10.1093/molbev/msu077
[50] Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
[51] Long A, Liti G, Luptak A, et al. (2015) Elucidating the molecular architecture of adaptation via evolve and resequence experiments. *Nature Reviews Genetics* 16:567-582. https://doi.org/10.1038/nrg3937
[52] Schlötterer C, Kofler R, Versace E, et al. (2014) Combining experimental evolution with next-generation sequencing: a powerful tool to study adaptation from standing genetic variation. *Heredity* 114:431-440. https://doi.org/10.1038/hdy.2014.86
[53] OROZCO‐terWENGEL P, Kapun M, Nolte V, et al. (2012) Adaptation of Drosophila to a novel laboratory environment reveals temporally heterogeneous trajectories of selected alleles. *Molecular Ecology* 21:4931-4941. https://doi.org/10.1111/j.1365-294x.2012.05673.x
[54] Buffalo V, Coop G (2019) The Linked Selection Signature of Rapid Adaptation in Temporal Genomic Data. *Genetics* 213:1007-1045. https://doi.org/10.1534/genetics.119.302581
[55] Bergland AO, Behrman EL, O'Brien KR, et al. (2014) Genomic Evidence of Rapid and Stable Adaptive Oscillations over Seasonal Time Scales in Drosophila. *PLoS Genetics* 10:e1004775. https://doi.org/10.1371/journal.pgen.1004775
[56] Dehasque M, Ávila-Arcos MC, Díez-del-Molino D, et al. (2020) Inference of natural selection from ancient DNA. *Evolution Letters* 4:94-108. https://doi.org/10.1002/evl3.165
[57] Stern AJ, Wilton PR, Nielsen R (2019) An approximate full-likelihood method for inferring selection and allele frequency trajectories from DNA sequence data. *PLOS Genetics* 15:e1008384. https://doi.org/10.1371/journal.pgen.1008384
[58] Mughal MR, DeGiorgio M (2018) Localizing and Classifying Adaptive Targets with Trend Filtered Regression. *Molecular Biology and Evolution* 36:252-270. https://doi.org/10.1093/molbev/msy205
[59] Huber CD, DeGiorgio M, Hellmann I, et al. (2015) Detecting recent selective sweeps while controlling for mutation rate and background selection. *Molecular Ecology* 25:142-156. https://doi.org/10.1111/mec.13351
