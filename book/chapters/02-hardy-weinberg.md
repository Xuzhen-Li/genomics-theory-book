# Chapter 2. The Hardy–Weinberg principle

**Status: Verified (as a null model).** Under random mating in a large population with no selection, mutation or migration, genotype frequencies reach p², 2pq and q² after one generation and stay there. The algebra is exact. Its value in practice is as a null model: departures are expected in real populations and tell us about mating system, structure, selection or genotyping error.

Related notes in this repository: [inbreeding-depression](../../theories/inbreeding-depression/THEORY.md), [baker-law](../../theories/baker-law/THEORY.md), [hardy-weinberg-equilibrium](../../theories/hardy-weinberg-equilibrium/THEORY.md).

## 2.1 Statement and history

### 2.1.1 Statement of the theory

Hardy–Weinberg equilibrium (HWE) describes genotype frequencies for two alleles, A and a, with frequencies p and q (= 1 − p), at an autosomal locus after one discrete generation of random mating in an indefinitely large population: allele frequencies stay p and q, and genotypes AA, Aa and aa occur at p², 2pq and q² [1, 5, 70]. The same proportions can be drawn as a parabola on a de Finetti diagram, in which each sample is a point whose coordinates are the three genotype frequencies [74]. Random mating is sufficient rather than necessary: Li showed that specific non-random patterns, termed pseudo-random mating, also yield Hardy–Weinberg proportions in autosomal and sex-linked systems with two or multiple alleles [63]. The equilibrium serves as a reference point for detecting selection, linkage, mutation, inbreeding and chance [5].

### 2.1.2 History and key papers

In 1903 Castle corrected a calculation by Yule and showed that, under random mating and equal fertility, a population remains at the genotype proportions reached when selection stops; that argument already treated stability of Mendelian genotype frequencies, although not yet the general two-allele formula [69]. In 1908 the mathematician G. H. Hardy answered a question raised by biologists: why does a dominant allele not spread until it reaches three-quarters of the population? Starting from parental genotype proportions p : 2q : r, he showed that the next generation is (p+q)² : 2(p+q)(q+r) : (q+r)², and that the distribution is stable when q² = pr [1]. Wilhelm Weinberg reached the same equilibrium independently in a lecture of 13 January 1908, published as *Über den Nachweis der Vererbung beim Menschen* [70]; Stern drew attention to Weinberg’s priority [2], and Crow and Edwards traced the history, including the earlier attempts by Castle, Yule and Pearson [3, 4]; Crow also wrote on Hardy, Weinberg and “language impediments” [62]. Edwards later stressed that constancy of allele frequency follows from Mendelian segregation itself, whereas Hardy’s random-mating step is what produces the genotype proportions [4]. Mayo summarised a century of the principle and its uses [5].

The principle was quickly extended. Wright showed that inbreeding redistributes alleles among genotypes while leaving allele frequencies unchanged in the absence of selection, and he later defined the inbreeding coefficient F, which lowers heterozygosity to 2pq(1−F) [6, 71]. Wahlund showed that pooling samples from subpopulations with different allele frequencies produces an apparent deficit of heterozygotes [7]. Haldane worked out the gametic series and equilibria for autopolyploids, where the diploid formula does not apply [8]. Exact tests of random mating were derived by Levene and by Haldane, conditioning on the observed allele counts [72, 73]. Because large-sample goodness-of-fit tests can yield spurious results when samples or genotype frequencies are small, Guo and Thompson later proposed fast algorithms for exact multiallelic tests [64], and Wigginton, Cutler and Abecasis gave an efficient biallelic implementation suitable for genome-wide data [10].

## 2.2 What the principle predicts

### 2.2.1 One generation of random mating restores p², 2pq, q² from any starting genotype frequencies at an autosomal locus

At an autosomal locus with alleles at frequencies p and q, one discrete generation of random mating in an indefinitely large population restores p², 2pq and q² from any starting genotype frequencies [1, 5]. That one-generation statement assumes equal allele frequencies in the two sexes. Graffelman and Weir showed that if male and female allele frequencies differ, the first generation of random mating equalises the allele frequencies at their average, but genotype frequencies are not yet in Hardy–Weinberg proportions; a second generation is required [77]. The same authors noted that ordinary tests of Hardy–Weinberg proportions assume equal allele frequencies in the sexes, while ordinary tests of sex differences in allele frequency assume Hardy–Weinberg proportions, and they proposed exact and likelihood-ratio procedures that separate the two hypotheses [77].

### 2.2.2 Allele frequencies do not change in the absence of drift, selection, mutation or migration

Mendelian inheritance by itself conserves variation: without evolutionary forces, p and q remain constant, so dominant alleles do not spread merely by dominance [1, 4, 5]. Hardy’s own numerical example made the same point for brachydactyly: after the first generation of random mating the frequency of the dominant phenotype stays essentially unchanged [1].

### 2.2.3 Inbreeding or selfing lowers the share of heterozygotes by the factor (1−F) without changing allele frequencies

Inbreeding or selfing reduces heterozygosity to 2pq(1−F), where F is Wright’s inbreeding coefficient [6]. Wright stated that under random mating, inbreeding or assortative mating the relative frequencies of the genetic factors remain constant, and that only selection permanently changes those frequencies [71]. Inbreeding therefore redistributes alleles into homozygotes without altering allele frequencies when selection and drift are absent [6, 71]. On a de Finetti diagram the same departure appears as a point below the Hardy–Weinberg parabola, the region of FIS > 0 (Figure 2.4a) [74].

### 2.2.4 A pooled sample from structured populations shows a heterozygote deficit (the Wahlund effect)

Pooling subpopulations with different allele frequencies yields an apparent heterozygote deficit relative to pooled-frequency expectations [7], causing markers to fail standard HWE tests even when each subpopulation is in equilibrium [33]. The Wahlund deficit is therefore another route to FIS > 0, and a single-locus test cannot by itself distinguish it from within-population inbreeding (Figure 2.4a) [7, 15]. Hierarchical F-statistics separate the two contributions once subpopulations are recognised: FIS measures departure from local panmixia, FST measures differentiation among subpopulations, and FIT combines both [88].

### 2.2.5 Clonal reproduction freezes genotypes

Clonal reproduction freezes genotypes; heterozygosity can then exceed 2pq [13]. Partial clonality slows asymptotic convergence of FIS towards zero, allowing positive and negative FIS values to persist transiently even at intermediate clonal rates [55], while simulations show that FIS and linkage disequilibrium respond noticeably only when clonality exceeds 0.95 [56].

### 2.2.6 X-linked loci, polyploids and loci under selection need their own expectations

At X-linked loci, hemizygous males are informative and sex differences in allele frequency indicate departures [11]. Because sons receive their single X chromosome from their mothers, male and female allele frequencies approach a common value by damped oscillation rather than in one generation, and female genotype frequencies reach Hardy–Weinberg proportions only as that oscillation dies out (Figure 2.4b) [11]. Graffelman and Weir therefore developed chi-square, likelihood-ratio, exact and permutation tests that use both sexes [11]. In polyploids, polysomic inheritance, tetrasomy and double reduction alter equilibrium expectations [8, 52, 54]. For more than two alleles, Hardy–Weinberg proportions generalise to pi² for homozygotes and 2pi pj for heterozygotes, and exact tests must enumerate or sample the genotype arrays compatible with the observed allele counts [64, 72]. Selection also causes departures, for instance when recessive deleterious variants are depleted in homozygotes or favoured in heterozygotes [16].

## 2.3 Evidence for

### 2.3.1 Fit in large random-mating samples

The principle is a theorem of Mendelian transmission, so the evidence for it is the evidence that its derivation holds where its assumptions hold. Large random-mating samples, such as control groups in human genotyping studies, fit it at the great majority of well-called loci. That is why a departure from Hardy–Weinberg proportions is used as a quality-control filter for genotype data [9, 10]. For the X chromosome, males are informative too, and a difference in allele frequency between the sexes signals a departure [11].

### 2.3.2 Verified extensions: selfing and population structure (F and Wahlund formulas)

The extensions are verified as well. Heterozygote deficits from selfing and population structure follow the F and Wahlund formulas, and exact theory now exists for the distribution of FIS in small, partly clonal populations [12, 13].

## 2.4 Evidence against, and limits

The principle is not contradicted, but its tests are often misused.

### 2.4.1 Low power

Salanti and colleagues found that most genetic association studies of 2002 were too small to detect even moderate inbreeding, and that some departures in control groups were not reported [14].

### 2.4.2 Wrong test

The simple chi-square test has inflated type I error at low minor-allele counts, even in samples of 1,000 individuals that include about 100 copies of the minor allele; exact tests fix this [10]. The exact null distribution of the heterozygote count, given the allele counts, was derived by Levene and by Haldane [72, 73]. Graffelman and Moreno later showed that the standard exact P value is conservative, especially at low minor-allele frequency, and that the mid P value brings the type I error closer to the nominal level and increases power [76]. For multiallelic loci, Guo and Thompson’s algorithms estimate exact significance levels without large-sample approximations [64]. Engels treated exact conditional tests of Hardy–Weinberg proportions as analogous to Fisher’s exact test, and provided full-enumeration and Monte Carlo algorithms for samples too large for earlier methods [91].

### 2.4.3 Confused causes

Waples showed that many studies do not separate statistical from biological significance, or genotyping errors from structure, selection and mating system [15]. In ExAC data, Chen and colleagues found that gain of heterozygosity suggested genotyping error, whereas loss of heterozygosity pointed to population substructure or common deletion polymorphisms [31].

### 2.4.4 Heterozygote excess

In 137,842 human genomes, Abramovs and colleagues found 161 variants with heterozygote excess; call quality and sample size limited the approach, but the set was enriched in recessive-disease genes and included known cases of heterozygote advantage at HBB and CFTR [16].

### 2.4.5 Paralogs

Collapsed duplicate loci look like loci with too many heterozygotes and skewed read ratios. McKinney and colleagues used these two properties to flag paralogs in genotyping-by-sequencing data [17].

### 2.4.6 Polyploids

Genotype calls from sequencing reads are biased by allelic bias, overdispersion and outliers [18], and equilibrium tests in autopolyploids must allow for double reduction [19]. Low coverage further motivates genotype-likelihood models for auto- and allopolyploids [50] and intermediate-flexibility priors for empirical Bayes genotyping [51].

## 2.5 Status and reasoning

### 2.5.1 Status label and its reasons

**Verified as a null model.** The derivation is exact and has been confirmed wherever its assumptions hold. No natural population meets all the assumptions exactly, so a departure is information, not a refutation. The useful question is always which assumption failed, and the answer depends on the sign of the departure, how many loci share it, and whether it tracks read depth (Figure 2.3).

### 2.5.2 What would change the verdict

Hardy’s derivation starts from Mendelian segregation: heterozygotes transmit each allele to half of their gametes [1, 4]. Hartl treated the population consequences of non-Mendelian segregation and showed that meiotic drive changes allele and genotype frequencies relative to the Mendelian null [75]. The core theorem would therefore fail as a genome-wide description if segregation itself departed systematically from 1:1 transmission. Empirically, its status as a null model would weaken if large, unstructured, randomly mating samples with accurate genotypes consistently showed directional genome-wide departures without biological or technical causes. Instead, what changes is the null itself: structured populations, autopolyploids with double reduction, and partially clonal species require extended nulls rather than abandoning the framework [19, 33, 55].

## 2.6 Plants, crops and grapevine

### 2.6.1 Selfing crops

Selfing crops show genome-wide heterozygote deficits set by the selfing rate; a heterozygote count of 2pq would itself be the surprise [6, 81]. Pavan and colleagues noted that natural populations of self-pollinating crops, and populations of inbred lines, are highly homozygous, so even modest heterozygosity can be suspicious, and they recommended filtering such loci with the inbreeding coefficient FIT rather than applying an outbred Hardy–Weinberg filter unchanged [81].

### 2.6.2 Clonal and partly clonal species

Balloux and colleagues showed that high rates of clonal reproduction raise heterozygosity and lower FST [13], and Stoeckel and Masson gave the full distribution of FIS under partial asexuality (Figure 2.1) [12]. Negative FIS across many loci is a signature of clonality; Halkett and colleagues surveyed methods to detect rare sex in mostly clonal organisms [20]. Simulations show that realistic sample sizes systematically led to gross underestimates of the clonal rate, often by one to two orders of magnitude, which led the authors to suggest that interpretations based mostly on genotypic richness should be reappraised [56]. In 241 cassava accessions, the domestication bottleneck and clonal propagation fixed many deleterious amino acid changes, limited recombination left deleterious mutations ineffectively purged, and breeding maintained yield by masking the most damaging recessive mutations in the heterozygous state [57].

### 2.6.3 Grapevine

Cultivated grapevine is propagated by cuttings, so a germplasm collection holds clones and synonyms, and a single cultivar is effectively one diploid genotype. In 4,370 accessions typed with 20 SSR markers, Laucou and colleagues found 2,836 distinct profiles and a mean heterozygosity of 0.76 among vinifera cultivars, and they set a threshold to separate clonal variation from different cultivars [21]. Lacombe and colleagues used the same markers to resolve the full parentage of 828 cultivars [22]. Myles and colleagues reported high diversity, rapid decay of linkage disequilibrium and a complex network of close pedigree relationships in more than 1,000 cultivated and wild samples [23, 24]. LD in wild French sylvestris decays much faster than in cultivars [25]. Dong and colleagues analysed 3,525 cultivated and wild accessions and proposed two concurrent domestications about 11,000 years ago [26]. A panel designed for association studies has to deal with structure and relatedness before any test of Hardy–Weinberg proportions makes sense [27]. Domesticated grapes also carry more heterozygous deleterious mutations than wild ancestors, partly through clonal sheltering [67], and structural variants accrue as recessive heterozygotes in clonal lineages, with one in seven Chardonnay genes hemizygous [68]. Xiao and colleagues compared crossing, selfing and cloning in a Pinot Noir pedigree: selfing reduces heterozygosity, cloning increases it, and successive selfing still leaves heterozygous regions where deleterious variants sit in repulsion [28].

### 2.6.4 Practical consequence

Pool unrelated cultivars only after removing clones and synonyms; treat the sample as structured; and expect heterozygosity in clonal collections to exceed random-mating values at many loci.

## 2.7 How to test it with public data

### 2.7.1 Data

A public variant call set for a crop diversity panel, for example the grapevine resequencing panels in [26] or [29], with sample metadata on origin and use.

### 2.7.2 Tools

PLINK `--hardy` or VCFtools `--hardy` for exact tests in diploids; the `HardyWeinberg` R package for X-linked markers [11]; `updog` and `hwep` for genotyping and equilibrium tests in autopolyploids [18, 19]. Additional tools include the `HardyWeinberg` package for diallelic markers [66], `ANGSD` for analyses on raw sequencing data or genotype likelihoods [59], and PLINK and R tutorials for GWAS quality control [34].

### 2.7.3 Analysis

(1) Remove clones and synonyms by identity-by-state. (2) Split by genetic cluster. (3) Run exact tests per cluster and compute FIS per locus. (4) Plot FIS against read depth and against heterozygote read-ratio deviation: loci with excess heterozygotes and skewed read ratios are paralog candidates [17]. (5) Compare the genome-wide FIS distribution with the expectations for selfing or clonality. (6) Place each locus on a de Finetti diagram and, for X-linked markers, compare male and female allele frequencies across the sample (Figure 2.4). The script [`scripts/ch02_hwe_figures.py`](../scripts/ch02_hwe_figures.py) simulates heterozygosity departures (Figure 2.2). The script [`scripts/fig02_4_definetti_xlinked_hwe.py`](../scripts/fig02_4_definetti_xlinked_hwe.py) draws the de Finetti diagram and the X-linked recursion (Figure 2.4).

### 2.7.4 What would break the principle

A random-mating, unstructured, well-genotyped sample in which many loci depart in the same direction with no selection, mating-system or technical cause. This has not been found.

## 2.8 Recent discoveries, 2015–2026

### 2.8.1 Departures from Hardy–Weinberg as quality control in biobank-scale and pangenome genotyping

In 2004, Hosking and colleagues found in 107,000 genotypes from 443 SNPs that 36 of 313 assays (11.5%) with minor allele frequency above 0.05 deviated from HWE (P < 0.05), identifying genotyping errors in 21 SNPs and nonspecific assays in five [65]. Between 2015 and 2026, human genomic resources scaled to approximately 500,000 UK Biobank participants [35], 125,748 exomes and 15,708 genomes aggregated into gnomAD, in which high-confidence predicted loss-of-function variants were identified after filtering for sequencing and annotation artefacts [36], and 53,831 TOPMed whole genomes with over 400 million variants, 97% below 1% frequency [37].

In 1000 Genomes Project chromosomes, Graffelman and colleagues found disequilibrium exceeding chance across all chromosomes, about 60% due to heterozygote excess [30]. Disequilibrium tracked extreme read depths and was 11 times higher in segmental duplications and simple tandem repeat regions, where the variants with significant disequilibrium were concentrated [30]. In 3,204 ExAC genotype distributions, Chen and colleagues observed 134 HWE departures—41 (1.3%) loss and 93 (2.9%) gain of heterozygosity—gain of heterozygosity was associated with low genotyping rate, insertion/deletion variants and high minor allele frequency, the association with indels and the excess of heterozygotes in cross-hybridisation-prone regions were confirmed in 1000 Genomes, and loss of heterozygosity pointed to natural variability such as population substructure or common deletion polymorphisms [31].

HWE filtering can distort inference: in RADseq datasets, Pearman and colleagues showed that removing loci departing from HWE after pooling across samples significantly reduces inferred population structure [32]. Hao and Storey introduced structural HWE testing to account for population structure [33]. In 150,119 UK Biobank genomes, Halldorsson and colleagues excluded SNP and indel variants with a Hardy–Weinberg P value below 10⁻³⁰, or with heterozygous excess outside 0.5–1.5, and they also reported 895,055 structural variants [78]. Shyr and colleagues argued that applying a homogeneous-sample HWE test to 60,545 multi-ethnic whole genomes is statistically invalid, and they predicted homogeneous ancestry groups so that HWE could be assessed within groups; at a P-value cutoff of 10⁻⁵ their subset test removed 0.3% of variants, compared with 19% and 22% for two coarser ancestry partitions [84]. For structural variants, Hickey and colleagues showed that variation graphs in the vg toolkit provide an effective means for short-read structural-variant genotyping [39]. Sirén and colleagues presented Giraffe, which improves mapping pangenomes in polymorphic regions containing SNPs and structural variants with standard computational resources [38]. Compared with GRCh38-based workflows, a draft human pangenome reference of 47 phased diploid assemblies reduced small-variant discovery errors by 34% and increased structural-variant detection per haplotype by 104% [40]. Ebler and colleagues genotyped structural variants with PanGenie from pangenome haplotypes and short-read k-mer counts, and they tested genotype predictions for conformance with HWE [85]. Ma and Chaisson used pangenomes to genotype copy-number-variable genes and reported that 99.25% of subgroups were in Hardy–Weinberg equilibrium, while a minority of short or poorly tagged genes showed widespread disequilibrium [86].

### 2.8.2 Runs of homozygosity and inbreeding read from ancient genomes

Ancient genomics can observe natural selection directly, using samples from before, during and after adaptation events, as in the genome-wide scan of 230 West Eurasians who lived between 6500 and 300 bc [41]; ancestry dynamics were analysed in 225 individuals from southeastern Europe and surrounding regions between 12000 and 500 bc [44], and population transformations on every inhabited continent are reviewed in [42]. Runs of homozygosity (ROH)—long homozygous tracts that arise when identical haplotypes are inherited from each parent—reflect individual demographic history [47]. ROH are universally common even in outbred human genomes [47], and in more than 2,500 individuals across 26 populations of the 1000 Genomes final phase, nearly a quarter were inbred, with around 4% showing inbreeding coefficients similar to or greater than first-cousin offspring [48].

In ancient DNA, Ringbauer and colleagues used a modern phased reference panel to detect ROH longer than 4 centimorgans robustly at ≥0.3× coverage [45]. Across 1,785 ancient humans from the last 45,000 years, they found low rates of first-cousin or closer unions in most populations and a marked decay in background parental relatedness co-occurring with or shortly after sedentary agriculture, likely linked to increasing local population sizes [45]. This aligns with four early humans buried close together in western Russia about 34,000 years ago, who came from a small effective population yet were not very closely related, which the authors suggest may mean a single social group within a larger mating network [43]. Extending haplotype sharing across individuals, Ringbauer and colleagues introduced ancIBD to detect identity-by-descent segments >8 cM at >0.25× whole-genome or >1× 1240k capture coverage, identifying relatives up to the sixth degree across 4,248 ancient Eurasians and revealing recent co-ancestry between Yamnaya and Corded Ware groups [46].

## 2.9 Common mistakes

- Using HWE as a filter in a structured or clonal sample and so discarding true loci.
- Reading a heterozygote excess as balancing selection before excluding paralogs and genotyping error.
- Reporting “consistent with HWE” from a test that had no power.
- Testing X-linked markers in females alone, ignoring hemizygous males and missing sex allele-frequency differences and genotyping errors [11].
- Applying undocumented pooled HWE filters in RADseq datasets, which can significantly reduce inferred population structure [32].

## 2.10 Open questions

### 2.10.1 How can tests for equilibrium be made reliable in polyploid crops with low-depth sequencing?

Methods developed for diploids are typically not applicable to polyploids, because duplicated chromosomes, allelic bias, overdispersion, outliers and uncertain allele dosage distort genotype calls, especially at low sequencing depth [18, 50]. In autopolyploids, double reduction—the comigration of sister-chromatid segments into the same gamete during meiosis—further alters equilibrium expectations [19]. Current tools address parts of this problem: empirical Bayes methods with intermediate-flexibility priors (`updog`) improve polyploid genotyping [18, 51], genotype-likelihood models (`EBG`) reduce estimation error at low coverage for auto- and allopolyploids [50], and likelihood and U-statistic bootstrap tests account for double reduction and uncertain genotypes [19]. Cooke, Wedge and Lunter benchmarked polyploid small-variant callers on synthetic tetraploid and hexaploid truth sets built from Genome in a Bottle diploids, and found that at 30× depth about one in 11 tetraploid and one in six hexaploid genotype calls were wrong, compared with about one in 200 diploid calls [79]. Clark and colleagues showed that Bayesian genotype calling with population-structure priors reduces error at low depth in tetraploids [80]. Those benchmarks measure genotype error, not equilibrium tests. Settling the question still requires integrating double-reduction-aware equilibrium tests directly with low-depth genotype-likelihood models and validating them on polyploid crop pedigrees or high-depth truth sets [19, 79, 80].

### 2.10.2 How much of the heterozygote excess in clonal crops reflects selection against homozygotes for linked deleterious variants, rather than clonality alone?

Clonal propagation freezes heterozygous genotypes [13], and in cassava limited recombination left deleterious mutations ineffectively purged [57], so heterozygote excess may reflect both neutral clonal preservation and selection against homozygotes carrying recessive deleterious alleles. In cassava, the domestication bottleneck and clonal propagation together increased the number of deleterious alleles by 26%, and breeding masked the most damaging recessive mutations in the heterozygous state [57]. In grapevine, domesticated cultivars carry more heterozygous deleterious mutations than their wild ancestors [67], structural variants accrue as recessive heterozygotes in clonal lineages [68], and nine generations of successive selfing in Pinot Noir still left 4.3% of the genome heterozygous where large-effect deleterious and structural variants sit in repulsion [28]. Gilbert and colleagues showed that multi-locus associative overdominance can maintain diversity in regions of low recombination when complementary deleterious haplotypes mask recessive mutations [82]. Kistler and colleagues analysed 573 manioc genomes and found that offspring were more heterozygous than expected from parental genotypes, a pattern they interpreted as selection for genome-wide heterozygosity that masks recessive deleterious mutations under clonality [83]. Those studies document heterozygosity enrichment, but they do not partition neutral clonal freezing from associative overdominance across clonal crops. That partition still requires multi-generation selfed or crossed pedigrees combined with phased assemblies and fitness assays [28, 82, 83].

### 2.10.3 How should HWE filters be set in panels that mix clones, wild samples and hybrids, so that they remove errors without removing real biology?

HWE filtering is widely used to remove genotyping errors, yet Pearman and colleagues showed in RADseq datasets that filtering schemes are rarely described in enough detail to replicate and that pooling samples before HWE filtering significantly reduces inferred population structure [32]. In crop diversity panels such as grapevine, where collections combine clonally propagated cultivars, wild relatives and interspecific hybrids [21, 27], a single pooled HWE threshold may disproportionately discard loci showing real clonality or population differentiation. While splitting by genetic cluster, removing clones by identity-by-state, and separating gain-of-heterozygosity from loss-of-heterozygosity departures help [17, 31], none of the sources cited here tests such a protocol on mixed clonal, wild and hybrid panels. Migicovsky and colleagues, analysing wild and cultivated grape breeding material, removed SNPs that failed a Hardy–Weinberg test at P < 0.001 after pooling the sample [90]. Pavan and colleagues warned that a Hardy–Weinberg filter is unsafe when a crop panel is structured or contains inbred individuals, because real loci can then be discarded [81]. Neither study is a benchmark of error removal against diversity retention in mixed clonal, wild and hybrid panels. Settling this still requires such simulations and empirical comparisons [32, 81, 90].

### 2.10.4 How should Hardy–Weinberg be tested when genotype calls are probabilistic or copy number varies?

Most next-generation sequencing methods use HWE as a prior, yet many domesticated, partially selfing and asexual organisms deviate strongly from it, so for such species and low-coverage data inbreeding coefficients should be estimated before genotypes are called [58]. Maximum-likelihood methods model sequencing error and biparental chromosome sampling [49], and `ANGSD` works from raw reads or genotype likelihoods [59]. Copy number variation poses a separate challenge: in 1000 Genomes data, Hardy–Weinberg disequilibrium was 11 times higher in segmental duplications and simple tandem repeat regions [30], loss-of-heterozygosity departures in ExAC were more likely within deletion polymorphisms [31], and low-coverage polyploid models must handle duplicated chromosomes [50]. The sources cited here treat genotype uncertainty [49, 58] and copy number variation [30, 31] separately, and none combines them in one equilibrium test. Pangenome genotypers now emit genotype likelihoods or copy-number calls and then apply a conventional Hardy–Weinberg check to the resulting calls [85, 86]. Those workflows still treat genotype uncertainty and structural-variant state as separate steps. Settling this requires statistical tests that carry both genotype likelihoods and pangenome-resolved structural-variant states into one equilibrium model, validated on long-read-resolved truth datasets [49, 85, 86].

### 2.10.5 What is the right null for polyploid, clonal and partly selfing samples?

Diploid expectations do not carry over to polyploids [52, 53], and mixed mating and clonality change them further [54, 55, 56]. In autopolyploids, mixed mating and double reduction alter equilibrium expectations; Hardy derived moment estimators for inbreeding and identity disequilibrium under polysomic inheritance, and found in simulations that the identity-disequilibrium estimator of selfing rate remains robust to double reduction [54]. In partially clonal diploids, Reichel and colleagues showed that FIS converges slowly towards zero, so both positive and negative FIS values can persist transiently even at intermediate clonal rates [55], while Stoeckel and colleagues found that genetic indices respond noticeably only when clonality exceeds 0.95 [56]. Choosing the right null therefore depends on knowing the mating system and ploidy, which may themselves be what the data are meant to reveal. Resolving this requires joint inference frameworks—combining genotypic indices, multilocus distributions and time-series data—tested across simulated and empirical mixed-mating populations [55, 56].

### 2.10.6 How much of apparent excess homozygosity is Wahlund effect and how much inbreeding?

Both population substructure (the Wahlund effect) and inbreeding produce a deficit of heterozygotes, so a single-locus HWE test cannot by itself say which is responsible [6, 7, 33]. Weir and Goudet recast population structure, relatedness and inbreeding as parameters defined explicitly relative to a reference set of alleles [60], while Hao and Storey extended HWE testing to structured populations via structural HWE [33]. At the individual level, runs of homozygosity (ROH) separate recent parental relatedness from background demographic history [45, 47], and in simulations F ROH gave accurate inbreeding estimates, while marker-frequency estimators correlated highly with identity-by-descent inbreeding when base-population allele frequencies were known [61]. FSuite remains robust to admixture [48], and expectation-maximisation methods estimate individual inbreeding from low-coverage sequencing [58]. De Meeûs and Goudet set out hierarchical F-statistics for nested population structure [88], and De Meeûs later showed that, in a single mixed sample, Wahlund effects and null alleles affect FIS and FST differently, so a positive FIS–FST correlation is not by itself a clean Wahlund diagnostic [87]. Kardos and Waples showed that low-coverage sequencing and pooling of differentiated wolf populations bias estimates of inbreeding and heterozygosity [89]. These papers supply pieces of the partition. A simultaneous comparison of structural HWE, ROH length distributions and hierarchical F-statistics on the same admixed datasets is still needed [33, 87, 88, 89].

## Figures

![Figure 2.1](../figures/ch02/published/stoeckel2014_fig1.png)

**Figure 2.1.** Discrete probability distributions of FIS at equilibrium as a function of the rate of asexuality c (c = 0, black; 0.3, grey; 0.5, purple; 0.7, blue; 0.9, green; 0.99, yellow; 0.999, light orange; 0.9999, dark orange). Reproduced unchanged from Stoeckel S, Masson J-P (2014) The exact distributions of FIS under partial asexuality in small finite populations with mutation. *PLoS ONE* 9:e85228, Figure 1. https://doi.org/10.1371/journal.pone.0085228. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 2.2](../figures/ch02/fig02_2_heterozygosity_departures_sim.png)

**Figure 2.2.** Observed heterozygosity against allele frequency under random mating and four departures: selfing, a Wahlund mixture, clonality, and collapsed paralogs. Simulated data (200 individuals per locus); made with [`scripts/ch02_hwe_figures.py`](../scripts/ch02_hwe_figures.py).

![Figure 2.3](../figures/ch02/fig02_3_reading_departures_schematic.png)

**Figure 2.3.** How to read a departure from Hardy–Weinberg proportions. Schematic drawn for this book, after the steps in [15].

![Figure 2.4](../figures/ch02/fig02_4_definetti_xlinked_hwe.png)

**Figure 2.4.** (a) De Finetti diagram of genotype frequencies. The black curve is the Hardy–Weinberg parabola. Points below the curve have FIS > 0, as expected under inbreeding or a Wahlund mixture; points above the curve have FIS < 0, as expected under heterozygote excess, including collapsed paralogs. The green triangle is an equal mixture of two Hardy–Weinberg demes with allele frequencies 0.20 and 0.80. (b) Deterministic X-linked recursion starting from female allele frequency 0.15 and male allele frequency 0.85. Allele frequencies oscillate towards a common value, and female heterozygosity approaches the Hardy–Weinberg expectation 2pq. Drawn for this book; made with [`scripts/fig02_4_definetti_xlinked_hwe.py`](../scripts/fig02_4_definetti_xlinked_hwe.py), seed 20261126. The geometry follows [74]; the X-linked recursion follows [11].

## References

1. Hardy GH (1908) Mendelian Proportions in a Mixed Population. *Science* 28:49-50. https://doi.org/10.1126/science.28.706.49
2. Stern C (1943) The Hardy-Weinberg Law. *Science* 97:137-138. https://doi.org/10.1126/science.97.2510.137
3. Crow JF (1988) Eighty years ago: the beginnings of population genetics. *Genetics* 119:473-476. https://doi.org/10.1093/genetics/119.3.473
4. Edwards AWF (2008) G. H. Hardy (1908) and Hardy–Weinberg Equilibrium. *Genetics* 179:1143-1150. https://doi.org/10.1534/genetics.104.92940
5. Mayo O (2008) A Century of Hardy–Weinberg Equilibrium. *Twin Research and Human Genetics* 11:249-256. https://doi.org/10.1375/twin.11.3.249
6. Wright S (1922) Coefficients of Inbreeding and Relationship. *The American Naturalist* 56:330-338. https://doi.org/10.1086/279872
7. Wahlund S (1928) Zusammensetzung von Populationen und Korrelationserscheinungen vom Standpunkt der Vererbungslehre aus betrachtet. *Hereditas* 11:65-106. https://doi.org/10.1111/j.1601-5223.1928.tb02483.x
8. Haldane JBS (1930) Theoretical genetics of autopolyploids. *Journal of Genetics* 22:359-372. https://doi.org/10.1007/BF02984197
9. Anderson CA, Pettersson FH, Clarke GM, et al. (2010) Data quality control in genetic case-control association studies. *Nature Protocols* 5:1564-1573. https://doi.org/10.1038/nprot.2010.116
10. Wigginton JE, Cutler DJ, Abecasis GR (2005) A Note on Exact Tests of Hardy-Weinberg Equilibrium. *The American Journal of Human Genetics* 76:887-893. https://doi.org/10.1086/429864
11. Graffelman J, Weir BS (2016) Testing for Hardy–Weinberg equilibrium at biallelic genetic markers on the X chromosome. *Heredity* 116:558-568. https://doi.org/10.1038/hdy.2016.20
12. Stoeckel S, Masson JP (2014) The Exact Distributions of FIS under Partial Asexuality in Small Finite Populations with Mutation. *PLoS ONE* 9:e85228. https://doi.org/10.1371/journal.pone.0085228
13. Balloux F, Lehmann L, de Meeûs T (2003) The Population Genetics of Clonal and Partially Clonal Diploids. *Genetics* 164:1635-1644. https://doi.org/10.1093/genetics/164.4.1635
14. Salanti G, Amountza G, Ntzani EE, et al. (2005) Hardy–Weinberg equilibrium in genetic association studies: an empirical evaluation of reporting, deviations, and power. *European Journal of Human Genetics* 13:840-848. https://doi.org/10.1038/sj.ejhg.5201410
15. Waples RS (2015) Testing for Hardy–Weinberg Proportions: Have We Lost the Plot? *Journal of Heredity* 106:1-19. https://doi.org/10.1093/jhered/esu062
16. Abramovs N, Brass A, Tassabehji M (2020) Hardy-Weinberg Equilibrium in the Large Scale Genomic Sequencing Era. *Frontiers in Genetics* 11:210. https://doi.org/10.3389/fgene.2020.00210
17. McKinney GJ, Waples RK, Seeb LW, et al. (2017) Paralogs are revealed by proportion of heterozygotes and deviations in read ratios in genotyping‐by‐sequencing data from natural populations. *Molecular Ecology Resources* 17:656-669. https://doi.org/10.1111/1755-0998.12613
18. Gerard D, Ferrão LFV, Garcia AAF, et al. (2018) Genotyping Polyploids from Messy Sequencing Data. *Genetics* 210:789-807. https://doi.org/10.1534/genetics.118.301468
19. Gerard D (2023) Double Reduction Estimation and Equilibrium Tests in Natural Autopolyploid Populations. *Biometrics* 79:2143-2156. https://doi.org/10.1111/biom.13722
20. Halkett F, Simon J, Balloux F (2005) Tackling the population genetics of clonal and partially clonal organisms. *Trends in Ecology & Evolution* 20:194-201. https://doi.org/10.1016/j.tree.2005.01.001
21. Laucou V, Lacombe T, Dechesne F, et al. (2011) High throughput analysis of grape genetic diversity as a tool for germplasm collection management. *Theoretical and Applied Genetics* 122:1233-1245. https://doi.org/10.1007/s00122-010-1527-y
22. Lacombe T, Boursiquot JM, Laucou V, et al. (2013) Large-scale parentage analysis in an extended set of grapevine cultivars (Vitis vinifera L.). *Theoretical and Applied Genetics* 126:401-414. https://doi.org/10.1007/s00122-012-1988-2
23. Myles S, Chia JM, Hurwitz B, et al. (2010) Rapid Genomic Characterization of the Genus Vitis. *PLoS ONE* 5:e8219. https://doi.org/10.1371/journal.pone.0008219
24. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
25. Barnaud A, Laucou V, This P, et al. (2010) Linkage disequilibrium in wild French grapevine, Vitis vinifera L. subsp. silvestris. *Heredity* 104:431-437. https://doi.org/10.1038/hdy.2009.143
26. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
27. Nicolas SD, Péros JP, Lacombe T, et al. (2016) Genetic diversity, linkage disequilibrium and power of a large grapevine (Vitis vinifera L) diversity panel newly designed for association studies. *BMC Plant Biology* 16:74. https://doi.org/10.1186/s12870-016-0754-z
28. Xiao H, Wang Y, Liu W, et al. (2025) Impacts of reproductive systems on grapevine genome and breeding. *Nature Communications* 16:2031. https://doi.org/10.1038/s41467-025-56817-7
29. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
30. Graffelman J, Jain D, Weir B (2017) A genome-wide study of Hardy–Weinberg equilibrium with next generation sequence data. *Human Genetics* 136:727-741. https://doi.org/10.1007/s00439-017-1786-7
31. Chen B, Cole JW, Grond-Ginsbach C (2017) Departure from Hardy Weinberg Equilibrium and Genotyping Error. *Frontiers in Genetics* 8:167. https://doi.org/10.3389/fgene.2017.00167
32. Pearman WS, Urban L, Alexander A (2022) Commonly used Hardy–Weinberg equilibrium filtering schemes impact population structure inferences using RADseq data. *Molecular Ecology Resources* 22:2599-2613. https://doi.org/10.1111/1755-0998.13646
33. Hao W, Storey JD (2019) Extending Tests of Hardy–Weinberg Equilibrium to Structured Populations. *Genetics* 213:759-770. https://doi.org/10.1534/genetics.119.302370
34. Marees AT, de Kluiver H, Stringer S, et al. (2018) A tutorial on conducting genome‐wide association studies: Quality control and statistical analysis. *International Journal of Methods in Psychiatric Research* 27:e1608. https://doi.org/10.1002/mpr.1608
35. Bycroft C, Freeman C, Petkova D, et al. (2018) The UK Biobank resource with deep phenotyping and genomic data. *Nature* 562:203-209. https://doi.org/10.1038/s41586-018-0579-z
36. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
37. Taliun D, Harris DN, Kessler MD, et al. (2021) Sequencing of 53,831 diverse genomes from the NHLBI TOPMed Program. *Nature* 590:290-299. https://doi.org/10.1038/s41586-021-03205-y
38. Sirén J, Monlong J, Chang X, et al. (2021) Pangenomics enables genotyping of known structural variants in 5202 diverse genomes. *Science* 374:abg8871. https://doi.org/10.1126/science.abg8871
39. Hickey G, Heller D, Monlong J, et al. (2020) Genotyping structural variants in pangenome graphs using the vg toolkit. *Genome Biology* 21:35. https://doi.org/10.1186/s13059-020-1941-7
40. Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
41. Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
42. Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
43. Sikora M, Seguin-Orlando A, Sousa VC, et al. (2017) Ancient genomes show social and reproductive behavior of early Upper Paleolithic foragers. *Science* 358:659-662. https://doi.org/10.1126/science.aao1807
44. Mathieson I, Alpaslan-Roodenberg S, Posth C, et al. (2018) The genomic history of southeastern Europe. *Nature* 555:197-203. https://doi.org/10.1038/nature25778
45. Ringbauer H, Novembre J, Steinrücken M (2021) Parental relatedness through time revealed by runs of homozygosity in ancient DNA. *Nature Communications* 12:5425. https://doi.org/10.1038/s41467-021-25289-w
46. Ringbauer H, Huang Y, Akbari A, et al. (2024) Accurate detection of identity-by-descent segments in human ancient DNA. *Nature Genetics* 56:143-151. https://doi.org/10.1038/s41588-023-01582-w
47. Ceballos FC, Joshi PK, Clark DW, et al. (2018) Runs of homozygosity: windows into population history and trait architecture. *Nature Reviews Genetics* 19:220-234. https://doi.org/10.1038/nrg.2017.109
48. Gazal S, Sahbatou M, Babron MC, et al. (2015) High level of inbreeding in final phase of 1000 Genomes Project. *Scientific Reports* 5:17453. https://doi.org/10.1038/srep17453
49. Maruki T, Lynch M (2015) Genotype-Frequency Estimation from High-Throughput Sequencing Data. *Genetics* 201:473-486. https://doi.org/10.1534/genetics.115.179077
50. Blischak PD, Kubatko LS, Wolfe AD (2018) SNP genotyping and parameter estimation in polyploids using low-coverage sequencing data. *Bioinformatics* 34:407-415. https://doi.org/10.1093/bioinformatics/btx587
51. Gerard D, Ferrão LFV (2020) Priors for genotyping polyploids. *Bioinformatics* 36:1795-1800. https://doi.org/10.1093/bioinformatics/btz852
52. Meirmans PG, Liu S, van Tienderen PH (2018) The Analysis of Polyploid Genetic Data. *Journal of Heredity* 109:283-296. https://doi.org/10.1093/jhered/esy006
53. Dufresne F, Stift M, Vergilino R, et al. (2014) Recent progress and challenges in population genetics of polyploid organisms: an overview of current state‐of‐the‐art molecular and statistical tools. *Molecular Ecology* 23:40-69. https://doi.org/10.1111/mec.12581
54. Hardy OJ (2016) Population genetics of autopolyploids under a mixed mating model and the estimation of selfing rate. *Molecular Ecology Resources* 16:103-117. https://doi.org/10.1111/1755-0998.12431
55. Reichel K, Masson JP, Malrieu F, et al. (2016) Rare sex or out of reach equilibrium? The dynamics of FIS in partially clonal organisms. *BMC Genetics* 17:76. https://doi.org/10.1186/s12863-016-0388-z
56. Stoeckel S, Porro B, Arnaud‐Haond S (2021) The discernible and hidden effects of clonality on the genotypic and genetic states of populations: Improving our estimation of clonal rates. *Molecular Ecology Resources* 21:1068-1084. https://doi.org/10.1111/1755-0998.13316
57. Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845
58. Vieira FG, Fumagalli M, Albrechtsen A, et al. (2013) Estimating inbreeding coefficients from NGS data: Impact on genotype calling and allele frequency estimation. *Genome Research* 23:1852-1861. https://doi.org/10.1101/gr.157388.113
59. Korneliussen TS, Albrechtsen A, Nielsen R (2014) ANGSD: Analysis of Next Generation Sequencing Data. *BMC Bioinformatics* 15:356. https://doi.org/10.1186/s12859-014-0356-4
60. Weir BS, Goudet J (2017) A Unified Characterization of Population Structure and Relatedness. *Genetics* 206:2085-2103. https://doi.org/10.1534/genetics.116.198424
61. Caballero A, Fernández A, Villanueva B, et al. (2022) A comparison of marker-based estimators of inbreeding and inbreeding depression. *Genetics Selection Evolution* 54:82. https://doi.org/10.1186/s12711-022-00772-0
62. Crow JF (1999) Hardy, Weinberg and Language Impediments. *Genetics* 152:821-825. https://doi.org/10.1093/genetics/152.3.821
63. Li CC (1988) Pseudo-random mating populations. In celebration of the 80th anniversary of the Hardy-Weinberg law. *Genetics* 119:731-737. https://doi.org/10.1093/genetics/119.3.731
64. Guo SW, Thompson EA (1992) Performing the Exact Test of Hardy-Weinberg Proportion for Multiple Alleles. *Biometrics* 48:361. https://doi.org/10.2307/2532296
65. Hosking L, Lumsden S, Lewis K, et al. (2004) Detection of genotyping errors by Hardy–Weinberg equilibrium testing. *European Journal of Human Genetics* 12:395-399. https://doi.org/10.1038/sj.ejhg.5201164
66. Graffelman J (2015) Exploring Diallelic Genetic Markers: The HardyWeinberg Package. *Journal of Statistical Software* 64. https://doi.org/10.18637/jss.v064.i03
67. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
68. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
69. Castle WE (1903) The Laws of Heredity of Galton and Mendel, and Some Laws Governing Race Improvement by Selection. *Proceedings of the American Academy of Arts and Sciences* 39:223-242. https://doi.org/10.2307/20021870
70. Weinberg W (1908) Über den Nachweis der Vererbung beim Menschen. *Jahreshefte des Vereins für vaterländische Naturkunde in Württemberg* 64:368-382. No DOI. Bibliographic details checked against Stern 1943 [2].
71. Wright S (1921) Systems of Mating. V. General Considerations. *Genetics* 6:167-178. https://doi.org/10.1093/genetics/6.2.167
72. Levene H (1949) On a Matching Problem Arising in Genetics. *The Annals of Mathematical Statistics* 20:91-94. https://doi.org/10.1214/aoms/1177730093
73. Haldane JBS (1954) An exact test for randomness of mating. *Journal of Genetics* 52:631-635. https://doi.org/10.1007/BF02985085
74. Cannings C, Edwards AWF (1968) Natural selection and the de Finetti diagram. *Annals of Human Genetics* 31:421-428. https://doi.org/10.1111/j.1469-1809.1968.tb00575.x
75. Hartl DL (1970) Population Consequences of Non-Mendelian Segregation Among Multiple Alleles. *Evolution* 24:415-423. https://doi.org/10.1111/j.1558-5646.1970.tb01772.x
76. Graffelman J, Moreno V (2013) The mid p-value in exact tests for Hardy-Weinberg equilibrium. *Statistical Applications in Genetics and Molecular Biology* 12(4). https://doi.org/10.1515/sagmb-2012-0039
77. Graffelman J, Weir BS (2018) On the testing of Hardy-Weinberg proportions and equality of allele frequencies in males and females at biallelic genetic markers. *Genetic Epidemiology* 42:34-48. https://doi.org/10.1002/gepi.22079
78. Halldorsson BV, Eggertsson HP, Moore KHS, et al. (2022) The sequences of 150,119 genomes in the UK Biobank. *Nature* 607:732-740. https://doi.org/10.1038/s41586-022-04965-x
79. Cooke DP, Wedge DC, Lunter G (2022) Benchmarking small-variant genotyping in polyploids. *Genome Research* 32:403-408. https://doi.org/10.1101/gr.275579.121
80. Clark LV, Lipka AE, Sacks EJ (2019) polyRAD: Genotype Calling with Uncertainty from Sequencing Data in Polyploids and Diploids. *G3: Genes, Genomes, Genetics* 9:663-673. https://doi.org/10.1534/g3.118.200913
81. Pavan S, Delvento C, Ricciardi L, et al. (2020) Recommendations for Choosing the Genotyping Method and Best Practices for Quality Control in Crop Genome-Wide Association Studies. *Frontiers in Genetics* 11:447. https://doi.org/10.3389/fgene.2020.00447
82. Gilbert KJ, Pouyet F, Excoffier L, et al. (2020) Transition from Background Selection to Associative Overdominance Promotes Diversity in Regions of Low Recombination. *Current Biology* 30:101-107. https://doi.org/10.1016/j.cub.2019.11.063
83. Kistler L, de Oliveira Freitas F, Gutaker RM, et al. (2025) Historic manioc genomes illuminate maintenance of diversity under long-lived clonal cultivation. *Science* 387:eadq0018. https://doi.org/10.1126/science.adq0018
84. Shyr D, Dey R, Li X, et al. (2024) Semi-supervised machine learning method for predicting homogeneous ancestry groups to assess Hardy-Weinberg equilibrium in diverse whole-genome sequencing studies. *The American Journal of Human Genetics* 111:2129-2138. https://doi.org/10.1016/j.ajhg.2024.08.018
85. Ebler J, Ebert P, Clarke WE, et al. (2022) Pangenome-based genome inference allows efficient and accurate genotyping across a wide spectrum of variant classes. *Nature Genetics* 54:518-525. https://doi.org/10.1038/s41588-022-01043-w
86. Ma W, Chaisson MJP (2025) Genotyping sequence-resolved copy number variation using pangenomes reveals paralog-specific global diversity and expression divergence of duplicated genes. *Nature Genetics* 57:2909-2919. https://doi.org/10.1038/s41588-025-02346-4
87. De Meeûs T (2018) Revisiting FIS, FST, Wahlund Effects, and Null Alleles. *Journal of Heredity* 109:446-456. https://doi.org/10.1093/jhered/esx106
88. de Meeûs T, Goudet J (2007) A step-by-step tutorial to use HierFstat to analyse populations hierarchically structured at multiple levels. *Infection, Genetics and Evolution* 7:731-735. https://doi.org/10.1016/j.meegid.2007.07.005
89. Kardos M, Waples RS (2025) Low-coverage sequencing and Wahlund effect severely bias estimates of inbreeding, heterozygosity and effective population size in North American wolves. *Molecular Ecology* 34:e17415. https://doi.org/10.1111/mec.17415
90. Migicovsky Z, Sawler J, Money D, et al. (2016) Genomic ancestry estimation quantifies use of wild species in grape breeding. *BMC Genomics* 17:478. https://doi.org/10.1186/s12864-016-2834-8
91. Engels WR (2009) Exact Tests for Hardy–Weinberg Proportions. *Genetics* 183:1431-1441. https://doi.org/10.1534/genetics.109.108977
