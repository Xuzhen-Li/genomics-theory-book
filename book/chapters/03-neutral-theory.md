# Chapter 3. The neutral theory of molecular evolution

**Status: Partly verified.** The core predictions hold: most variants that reach fixation or appear as polymorphism are neutral or slightly deleterious rather than advantageous, the neutral substitution rate equals the mutation rate, and functionally constrained sites evolve more slowly. What is not settled is how much adaptive substitution and linked selection add, and how far neutral models can be used as the default for polymorphism. Two recent perspectives disagree on this point [1, 2].

Related notes in this repository: [neutral-theory](../../theories/neutral-theory/THEORY.md), [mcdonald-kreitman](../../theories/mcdonald-kreitman/THEORY.md), [kimura-1962-fixation-probability](../../theories/kimura-1962-fixation-probability/THEORY.md), [kimura-ohta-1971-polymorphism-phase](../../theories/kimura-ohta-1971-polymorphism-phase/THEORY.md), [infinite-sites-watterson](../../theories/infinite-sites-watterson/THEORY.md).

## 3.1 Statement and history

### 3.1.1 Statement of the theory

The theory does not claim that most mutations are neutral. It claims that most new mutations are either deleterious and removed, or neutral; that advantageous mutations are rare; and that the variants seen as polymorphism or divergence are mostly neutral. In contrast to the Darwinian theory of evolution by natural selection, the neutral theory emphasises random genetic drift, arising from finite population size, and mutation pressure as the main causes of molecular evolution [8]. Mutation is the ultimate source of all genetic variation [31], and under the modern view silent and replacement substitutions respond to different evolutionary forces [9].

### 3.1.2 History and key papers

Electrophoresis in the mid-1960s showed that natural populations carry far more protein variation than expected: in *Drosophila pseudoobscura* [3] and in human enzymes [4]. In 1968 Kimura calculated the rate of evolution in terms of nucleotide substitutions and argued that it was so high that many of the mutations involved must be neutral [5]. King and Jukes reached a similar view from protein sequence comparisons and called it non-Darwinian evolution [6]. Kimura and Ohta then proposed that protein polymorphism is a phase of molecular evolution: random drift of neutral mutations in finite populations accounts for the variation within species as well as the substitutions between them [7]. In 1973 Ohta introduced slightly deleterious mutant substitutions in evolution [30]. Kimura restated the theory in 1991 with compensatory neutral evolution added [8], and Ohta and Gillespie described how it changed into its nearly neutral form (Chapter 4), noting the shift of interest from protein to DNA evolution and that the nearly neutral version explained the widest range of phenomena [9]. Fifty years after Kimura’s 1968 paper, Kern and Hahn argued that genome-scale data reject the universality of the neutral theory [1], whereas Jensen and colleagues rejected that assessment and maintained that the foundational ideas of Kimura and Ohta remain correct [2].

## 3.2 What the theory predicts

### 3.2.1 Rate equals mutation rate

For neutral alleles, the substitution rate per generation equals the mutation rate, independent of population size; diversity, in contrast, scales with Neμ (Figure 3.2). The mutation rate itself is an evolving trait: the drift-barrier hypothesis proposes that natural selection acts primarily to improve replication fidelity, with the ultimate limit set by random genetic drift [31].

### 3.2.2 Constraint slows evolution

Sites under stronger functional constraint (for example nonsynonymous versus synonymous sites) evolve more slowly. Variants at phylogenetically conserved sites are more likely than variants at phylogenetically variable sites to have deleterious effects on fitness [47].

### 3.2.3 Polymorphism and divergence are linked

The ratio of nonsynonymous to synonymous change should be the same within and between species. This is the basis of the McDonald–Kreitman (MK) test (Figure 3.3) [10]. If observed substitutions are neutral, the ratio of replacement to synonymous fixed differences between species should equal the ratio of replacement to synonymous polymorphisms within species [10].

### 3.2.4 Diversity tracks population size

Neutral diversity should be proportional to Ne. Using a Gamma plus lethal distribution of fitness effects across metazoan species, Galtier and Rousselle estimated that the power of drift varies by a factor of at least 500 between large-Ne and small-Ne animals, an order of magnitude more than among-species variation in genetic diversity [32]. Across 34 animal and 28 plant species, the log of πN/πS decreased linearly with the log of πS as predicted by the nearly neutral theory [34].

## 3.3 Evidence for

### 3.3.1 Constraint

In eleven *Adh* sequences from *Drosophila melanogaster*, Kreitman found 43 polymorphisms, of which only one changed an amino acid, implying that most amino-acid changes at this locus are deleterious [11].

### 3.3.2 Distribution of fitness effects (DFE)

Across species and regions, advantageous mutations are rare and the DFE of deleterious mutations is complex [12]. In the outcrossing plant *Capsella grandiflora*, selection is strong in coding regions and weak in most noncoding regions; nearly all intergenic sites are close to neutral (Figure 3.1) [13]. In large human exome datasets (1,300 Europeans from ESP6400, 1,298 Danes from LuCamp and 432 Europeans from the 1000 Genomes Project), Fit∂a∂i inferred 0.38–0.84 fold fewer strongly deleterious mutations (|s| > 0.01) and 1.24–1.43 fold more weakly deleterious mutations (|s| < 0.001) than previous estimates, suggesting a larger role for nearly neutral forces in human evolution [39].

### 3.3.3 Plants with modest Ne

An MK-type analysis that models slightly deleterious mutations found little evidence of adaptive amino-acid substitution in nine plant species pairs, except sunflowers [14]. In *Arabidopsis*, synonymous divergence predicts silent polymorphism, pointing to mutation-rate variation, and rates of protein divergence correlate mostly with gene expression [15]. Across 28 plant species, longevity and mating system play major roles in explaining synonymous diversity [34].

### 3.3.4 Primates and humans

In 44 animal species pairs, the proportion of adaptive substitutions was high in most groups but not in humans and primates [16].

### 3.3.5 Defenders of the theory

They argue that many claims of positive selection rest on methods with high false-positive rates [17], and that the foundations laid by Kimura and Ohta remain correct [2].

## 3.4 Evidence against

### 3.4.1 Excess adaptive substitution

McDonald and Kreitman found more fixed replacement differences at *Adh* between *Drosophila* species than the polymorphism data predicted, and proposed adaptive fixation [10]. Smith and Eyre-Walker estimated that 45% of amino-acid substitutions between *D. simulans* and *D. yakuba* were fixed by selection [18]. Sella and colleagues argued that in *Drosophila* adaptation may be common and strong enough that linkage to adaptive mutations affects the fate of neutral alleles as much as drift does [19]. Forward simulations further show that in the presence of slightly deleterious mutations, MK estimates of α severely underestimate the true rate of adaptation even when polymorphisms below 50% frequency are excluded [43].

### 3.4.2 Widespread adaptive substitution in animals

Galtier found a major contribution of adaptive evolution to amino-acid substitution across major metazoan phyla except humans and primates [16]. Williamson and colleagues found reduced neutral diversity around recent functional substitutions in *Capsella*, a sign of recent sweeps [13]. In North American *Drosophila melanogaster* from the *Drosophila* Genetic Reference Panel, all top 50 candidate peaks of recent, strong adaptation showed multiple high-frequency haplotypes consistent with soft selective sweeps [46].

### 3.4.3 Lewontin’s paradox

Neutral diversity does not scale with census population size across species as simply as expected; Leffler and colleagues called for this riddle to be revisited [20]. In 76 animal species, diversity was best predicted by life-history traits related to parental investment, not by geographic range [21]. Linked selection is one proposed explanation (Chapter 8). Across 40 obligately sexual eukaryote species, Corbett-Detig and colleagues showed that the reduction of linked neutral diversity by natural selection correlates positively with proxies for census population size [35].

### 3.4.4 A selectionist programme

Hahn argued for a selection theory of molecular evolution [22], and Kern and Hahn argued that genome-scale data reject the universality of the neutral theory [1]. A review of divergence-, diversity- and haplotype-based tests notes that their application has detected pervasive adaptive molecular evolution in multiple species [45].

## 3.5 Status and reasoning

### 3.5.1 Status label and its reasons

**Partly verified.** The parts of the theory about constraint and the rarity of advantageous mutations are among the most repeated results in molecular evolution [12]. The claim that adaptive substitutions are rare among fixed differences is species-dependent: it fits humans and many plants [14, 16] but not *Drosophila* or many animals [16, 18]. Even there, much of the variation in the adaptive proportion α among species comes from the rate of fixation of slightly deleterious changes rather than from the rate of adaptive change [16, 23], which is a nearly neutral prediction. Rousselle and colleagues found that the adaptive substitution rate tracks diversity among closely related low-diversity species but not at larger taxonomic scales [24]. Johri and colleagues recommended that inference should start from a baseline model that includes mutation, recombination, demography, purifying selection and background selection [25]. This is the practical form of the debate: neutrality is the null to be rejected, but the null must include the deleterious mutations and linked effects that the theory itself predicts.

### 3.5.2 What would change the verdict

The status would move down to Contested or Rejected if estimates of α approached 1 across most species and site classes after accounting for slightly deleterious mutations, demography and background selection, matching the refutation criterion in 3.7.4 [25, 45]. It would also weaken if direct selection and hitchhiking alone proved sufficient to explain the narrow range of genetic diversity across species without non-equilibrium demography [36]. Conversely, the status would move toward Verified if biologically realistic baseline models accounted for most genome-wide polymorphism and divergence outside a limited set of adaptive loci [25], and if cross-species variation in α continued to be driven primarily by the efficiency of purifying selection rather than by higher adaptive substitution rates [16, 23].

## 3.6 Plants, crops and grapevine

### 3.6.1 Plants show lower adaptive proportions than Drosophila

The pattern in Gossmann and colleagues has been linked to modest plant Ne [14]. In *Capsella*, positive and negative selection on noncoding sequence appear much rarer than in animal genomes [13].

### 3.6.2 Arabidopsis

The 1,135 genomes panel gives a standard data set for tests of neutrality and demography in a selfing plant [26].

### 3.6.3 Rice

Deleterious variants in Asian rice were examined for signals of a potential cost of domestication (Chapter 10) [27]. A fitness consequence (fitCons) map built from 1,477 rice accessions and 11 Oryzeae reference genomes placed about 9% of the rice genome in classes where more than half of bases would probably have a fitness consequence if mutated, and about 2% under weak negative selection [48].

### 3.6.4 Grapevine

Zhou and colleagues inferred a protracted population decline before domestication and found that cultivated grapes carry more deleterious mutations in heterozygous state than their wild ancestors, partly because clonal propagation shelters recessive mutations [28]. A subsequent study of structural variants in Chardonnay, Cabernet Sauvignon and population samples found strong purifying selection against structural variants, particularly inversions and translocations, yet these variants still accrue as recessive heterozygotes in clonally propagated lineages [49]. Liang and colleagues resequenced 472 *Vitis* accessions covering 48 species and inferred a recent expansion and contraction of Ne in domesticated grapes [29]. Analysis of 3,525 cultivated and wild accessions worldwide further inferred concurrent domestications about 11,000 years ago in Western Asia and the Caucasus [50]. Any neutrality test in grape must therefore separate demography and clonal sheltering from selection.

## 3.7 How to test it with public data

### 3.7.1 Data

Polymorphism from a resequencing panel of one species (for example [29] or [26]) and divergence to an outgroup species with a public genome.

### 3.7.2 Tools

Site-frequency spectra at 0-fold and 4-fold degenerate sites, then DFE-based MK estimators such as DFE-alpha, polyDFE or Grapes, with demography fitted to synonymous sites as the background. Tataru and colleagues developed a hierarchical probabilistic framework that infers both the DFE (including deleterious and beneficial mutations) and α from polymorphism data alone, using an outgroup only to obtain an unfolded site frequency spectrum [41]. Simulations warn, however, that unfolded site frequency spectrum methods underestimate the strength of positive selection when beneficial mutations are strongly selected and rare [40].

### 3.7.3 Analysis

(1) Classify coding sites as 0-fold and 4-fold. (2) Build site-frequency spectra. (3) Fit the DFE of nonsynonymous mutations. (4) Estimate α and ωa with bootstrap intervals. (5) Repeat in bins of recombination rate; a positive slope of diversity with recombination points to linked selection. The script [`scripts/ch03_neutral_figures.py`](../scripts/ch03_neutral_figures.py) simulates the neutral expectation that the substitution rate equals the mutation rate while diversity grows with N (Figure 3.2).

### 3.7.4 What would refute the strong form

Estimates of α near 1 across most species and site classes after correcting for slightly deleterious mutations and demography. Current estimates do not show this.

## 3.8 Recent discoveries, 2015–2026

### 3.8.1 Mutation is not random with respect to gene function in Arabidopsis

Large surveys of de novo mutations in *Arabidopsis thaliana* challenged the assumption that mutations occur randomly with respect to their consequences [51]. Monroe and colleagues reported that mutation frequency in *A. thaliana* is reduced by half inside gene bodies and by two-thirds in essential genes, that epigenomic and physical features explain over 90% of variance in genome-wide mutation bias surrounding genes, and that observed mutation frequencies around genes predict natural polymorphism in *Arabidopsis* accessions (r = 0.96) [51]. They also found that genes under stronger purifying selection have lower mutation rates [51]. Earlier work in *A. thaliana* had already shown non-uniform mutational input: in mismatch-repair-deficient mutation-accumulation lines, Belfield and colleagues found that mismatch repair deficiency disproportionately increases single-nucleotide variants in genes rather than nongenic regions, indicating that mismatch repair preferentially protects genes from mutation [53]. In mutation-accumulation lines of the *A. thaliana* reference accession, Weng and colleagues estimated a haploid single-nucleotide mutation rate of 6.95 × 10⁻⁹ (SE ± 2.68 × 10⁻¹⁰) per site per generation, with higher frequencies in transposable elements and centromeric regions, and 23% of unique single-nucleotide mutations coinciding with biallelic SNPs in the 1001 Genomes population [52].

This claim of lower mutation rates in selectively constrained regions is disputed. Liu and Zhang analysed large mutational datasets from baker’s yeast and humans and found no such trend in yeast and an opposite trend in humans that disappeared after controlling for confounders [54]. They further reported that the *Arabidopsis* study identified substantially more mutations than the original data-generating studies, that these extra mutations were enriched in polynucleotide tracts with relatively low sequencing quality and were likely sequencing errors, and that those polynucleotide variants could produce the purported trend [54]. Theoretically, the drift-barrier hypothesis also provides a formal counter-argument to the view that selection fine-tunes gene-specific mutation rates [31].

### 3.8.2 Constraint maps from large human samples replace the nearly neutral class with measured values

Large human sequencing cohorts have made it possible to quantify purifying selection directly from the depletion of observed variation relative to mutational expectations. In 2016, the Exome Aggregation Consortium analysed 60,706 human exomes, averaging one variant every eight bases, and identified 3,230 genes with near-complete depletion of predicted protein-truncating variants, 72% of which had no established human disease phenotype at that time [56]. Scaling up to 125,748 exomes and 15,708 genomes in gnomAD, Karczewski and colleagues identified 443,769 high-confidence predicted loss-of-function variants and classified human protein-coding genes along a continuous spectrum of tolerance to inactivation [55].

Extending constraint mapping beyond coding regions required whole-genome datasets and refined mutational models. Using 76,156 human genomes from gnomAD, Chen and colleagues built the Gnocchi whole-genome constraint map, finding stronger average constraint in protein-coding than in non-coding sequences, and enrichment of constrained non-coding regions for regulatory elements and complex-trait variants [57]. Applying ExtRaINSIGHT to 71,702 gnomAD v3 genomes, Dukler and colleagues estimated that about 0.4–0.7% of the human genome is under extreme purifying selection (“ultraselection”), implying about 0.26–0.51 strongly deleterious mutations per generation, with abundant ultraselection in ancient miRNAs, neuronal genes and splice sites but only modest levels in ultraconserved elements [60]. Comparative genomics across 240 placental mammals in Zoonomia complemented within-species depletion: single-base phyloP scores identified 3.3% of the human genome as significantly constrained and enriched for common disease heritability [58], while at least 332 million bases (about 10.7%) were unusually conserved relative to neutrally evolving repeats, with 80% of 101 million significantly constrained single bases lying outside protein-coding exons [59].

### 3.8.3 Long-term experiments show continuing adaptation where the neutral picture predicts stasis

In 2013, Wiser and colleagues demonstrated that in the *Escherichia coli* Long-Term Evolution Experiment in a constant environment, fitness gains showed no evidence of levelling off after 50,000 generations, instead following a power-law relationship dependent on epistasis and clonal interference [61]. Subsequent whole-genome analyses examined the molecular dynamics of the same experiment. Analysing 264 complete genomes from 12 *E. coli* populations over 50,000 generations, Tenaillon and colleagues found that populations retaining the ancestral mutation rate supported a model in which most fixed mutations are beneficial, the beneficial fraction declines as fitness rises, and neutral mutations accumulate at a constant rate [63]. Using metagenomic sequencing at 500-generation intervals through 60,000 generations across the 12 populations, Good and colleagues showed that although the rate of fitness gain declines, signatures of rapid adaptation persist throughout, with competing beneficial variants, spontaneous long-term quasi-stable coexistence in most populations, and shifting targets of selection driven by epistasis and historical contingency [62].

Experiments in eukaryotes show both shared and system-specific features. High-resolution lineage tracking of about 500,000 *Saccharomyces cerevisiae* lineages showed that early adaptation is reproducible, but initial small-effect mutations are soon outcompeted by rarer large-effect mutations that introduce replicate variability [64]. Across 205 *S. cerevisiae* populations evolved for about 10,000 generations, Johnson and colleagues observed repeatable declining adaptability coupled with steady mutation accumulation, widespread genetic parallelism and historical contingency, but—unlike *E. coli*—neither long-term coexistence nor populations with highly elevated mutation rates [65]. In 10 replicates of *Drosophila simulans* exposed to a new temperature regime, Barghi and colleagues uncovered a polygenic adaptive response involving 99 selected alleles (mean s = 0.059) with high genetic redundancy, where each selected allele rose in frequency in only a subset of replicates [66].

## 3.9 Common mistakes

- Reading “neutral theory” as “most mutations are neutral”. The theory says most fixed or segregating variants are neutral; most new mutations in coding DNA are deleterious.
- Treating a significant MK test as evidence of adaptation without modelling slightly deleterious polymorphism.
- Taking long-term Ne as the census size of a crop.
- Inferring past population expansion from synonymous polymorphism without accounting for genetic draft, which can distort site frequency spectra under intermediate rates of adaptation and produce false signals of expansion [43].
- Treating unfolded site frequency spectrum estimates of positive selection as complete when beneficial mutations are strongly selected and rare, because such variants contribute little to standing polymorphism and lead to underestimates of positive selection [40].

## 3.10 Open questions

### 3.10.1 How much of genome-wide diversity is shaped by linked selection, and does this explain Lewontin’s paradox?

This question remains open because while linked selection reduces neutral diversity across genomes and correlates with proxies for census population size in 40 obligately sexual eukaryotes [35], it may not be sufficient on its own to explain why diversity varies far less than census size [33, 36]. Across animals, the inferred power of drift varies by at least 500-fold, an order of magnitude more than genetic diversity itself [32]. Charlesworth and Jensen argue that direct selection and genetic hitchhiking are unlikely to resolve Lewontin’s paradox without non-equilibrium population size changes that keep many species far from equilibrium diversity [36]. Time-series genomic data from three evolve-and-resequence studies show that selection has a sizable genome-wide impact over short timescales [38]. Settling the question requires jointly quantifying linked selection, recombination landscapes and non-equilibrium demography across taxa with wide-ranging census sizes [33, 36].

### 3.10.2 How reliable are α estimates when demography is complex, as in crops with bottlenecks and clonal propagation?

Estimating α requires separating slightly deleterious polymorphism from adaptive divergence, which is sensitive to demographic history [42]. Eyre-Walker and Keightley showed that population size differences between the divergence and polymorphism phases can cause α to be over- or underestimated by a predictable factor [42], and Messer and Petrov showed that genetic draft can distort synonymous site frequency spectra so that demographic inference falsely detects past expansion [43]. Crops compound these difficulties: Asian rice has regions of putative selective sweeps and underwent a mating-system shift from outcrossing to predominantly selfing during domestication [27], while cultivated grapevines underwent a protracted population decline and clonal propagation that shelters recessive deleterious single-nucleotide and structural variants in heterozygous state [28, 49]. Settling reliability requires simulation-validated estimators that explicitly model clonal sheltering, mating-system shifts and linked selection together [27, 28, 43].

### 3.10.3 How much adaptive substitution happens in noncoding regulatory DNA of plants?

The estimates of adaptive amino-acid substitution in plants cited in this chapter come from protein-coding loci [14, 15]. In *Capsella grandiflora*, Williamson and colleagues found strong selection and signatures of recent sweeps in coding and conserved noncoding regions, yet suggested that both positive and negative selection on plant noncoding sequence are considerably rarer than in animal genomes [13]. In rice, a fitCons map identified about 2% of the genome under weak negative selection, frequently at candidate regulatory sites including 1,000 potentially active enhancers, showing that functional noncoding constraint can be mapped [48]. By comparison, large human and mammalian datasets have mapped extensive noncoding constraint, with 80% of 101 million significantly constrained single bases in Zoonomia lying outside protein-coding exons [57, 59]. Settling the adaptive share in plant regulatory DNA requires multi-species plant alignments paired with population genomic and epigenomic maps across diverse lineages [需补引: multi-species plant noncoding α estimates].

### 3.10.4 What share of substitutions is adaptive, by taxon and by site class?

Published estimates of α vary sharply across taxa and genomic compartments. In 2006, Eyre-Walker reviewed initial estimates suggesting that roughly 50% of amino-acid substitutions and a substantial fraction of noncoding substitutions in *Drosophila* are adaptive, with higher estimates in microorganisms but little evidence in humans [44]. In 2009, Eyre-Walker and Keightley estimated about 50% adaptive amino-acid substitutions and about 20% in introns in *Drosophila*, while noting that human coding α could be as high as 40% if downward bias from a population-size decline is considered [42]. Across 44 non-model animal pairs, Galtier found a major contribution of adaptive evolution to amino-acid substitution across major metazoan phyla except humans and primates, with the correlation of the adaptive proportion with effective population size driven mainly by more efficient purifying selection in large populations [16], and Moutinho and colleagues noted that adaptive rates vary substantially within genomes by gene density, recombination, mutation rate and gene function [23]. Accounting for segregating beneficial mutations also changes α estimates [41]. Settling the exact shares requires uniform methods that model segregating beneficial variants, demography and linked selection across taxa and site classes [23, 41].

### 3.10.5 Does non-random mutation weaken the neutral null for genome-wide comparisons?

If mutation rates vary systematically with functional constraint, age, sex or genomic context, neutral expectations that treat mutation as uniform can be biased. In *Arabidopsis thaliana*, Monroe and colleagues reported lower mutation rates in gene bodies and essential genes [51], but Liu and Zhang found no such trend in yeast, found an opposite trend in humans that disappeared after controlling for confounders, and reported that extra low-quality polynucleotide mutations in the *Arabidopsis* data were likely sequencing errors that could produce the trend [54]. Independently of functional targeting, mutation rates and spectra vary strongly by parental age, sex and genomic region: in 2012, Kong and colleagues showed that human de novo mutations increase by about two per year of paternal age [67], and in 1,548 Icelandic trios Jónsson and colleagues found increases of 1.51 per year from fathers and 0.37 per year from mothers, including a 20 Mb region on chromosome 8p with up to 50-fold higher maternal C>G mutation rate [68]. Across 68 vertebrate species, per-generation mutation rates vary 40-fold with life-history traits and long-term Ne [69]. Settling how much this weakens the neutral null requires direct pedigree and mutation-accumulation maps across taxa to separate true mutational bias from sequencing artefacts and selection [54, 69].

### 3.10.6 Is the neutral theory still useful as a null after linked selection is included?

In 2014, Comeron showed that background selection alone can explain up to 70% of variation in diversity across *Drosophila melanogaster* chromosome arms at the 100-kb scale and proposed using background selection as a baseline for inferring additional selection and demography [37]. Johri and colleagues similarly argued that population genomic inference should begin from a biologically relevant baseline model tuned to the details of each analysis [25]. Yet challenges remain: non-equilibrium demography may be needed alongside linked selection to explain diversity patterns [36], temporal genomic data show sizable short-term genome-wide selection in evolve-and-resequence studies [38], and polygenic adaptation with high genetic redundancy in *Drosophila simulans* produces heterogeneous genomic signals that do not fit independent selective sweeps [66]. Whether a baseline enriched with background selection still functions as an extension of the neutral theory or becomes a distinct selection-centred framework depends on testing how much residual variation in natural populations requires positive or balancing selection beyond that baseline [25, 37].

## Figures

![Figure 3.1](../figures/ch03/published/williamson2014_fig1.png)

**Figure 3.1.** Estimates of negative and positive selection on coding and noncoding sites in *Capsella grandiflora*. A) Proportion of sites in each bin of purifying selection strength, by site type; B) proportion of divergent sites fixed by positive selection; C) rate of adaptive substitution relative to neutral divergence. Error bars are 95% bootstrap intervals. Reproduced unchanged from Williamson RJ, Josephs EB, Platts AE, et al. (2014) Evidence for widespread positive and negative selection in coding and conserved noncoding regions of *Capsella grandiflora*. *PLoS Genetics* 10:e1004622, Figure 1. https://doi.org/10.1371/journal.pgen.1004622. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 3.2](../figures/ch03/fig03_2_neutral_rate_sim.png)

**Figure 3.2.** Neutral Wright–Fisher simulation: the substitution rate stays close to the mutation rate for all population sizes, while the number of segregating sites grows with N. Simulated data; made with [`scripts/ch03_neutral_figures.py`](../scripts/ch03_neutral_figures.py).

![Figure 3.3](../figures/ch03/fig03_3_mk_test_schematic.png)

**Figure 3.3.** The McDonald–Kreitman table and the estimate of the adaptive proportion α. Schematic drawn for this book, after [10] and [18].

## References

1. Kern AD, Hahn MW (2018) The Neutral Theory in Light of Natural Selection. *Molecular Biology and Evolution* 35:1366-1371. https://doi.org/10.1093/molbev/msy092
2. Jensen JD, Payseur BA, Stephan W, et al. (2019) The importance of the Neutral Theory in 1968 and 50 years on: A response to Kern and Hahn 2018. *Evolution* 73:111-114. https://doi.org/10.1111/evo.13650
3. Lewontin RC, Hubby JL (1966) A molecular approach to the study of genic heterozygosity in natural populations. II. Amount of variation and degree of heterozygosity in natural populations of Drosophila pseudoobscura. *Genetics* 54:595-609. https://doi.org/10.1093/genetics/54.2.595
4. Harris H (1966) C. Genetics of Man Enzyme polymorphisms in man. *Proceedings of the Royal Society of London. Series B. Biological Sciences* 164:298-310. https://doi.org/10.1098/rspb.1966.0032
5. Kimura M (1968) Evolutionary Rate at the Molecular Level. *Nature* 217:624-626. https://doi.org/10.1038/217624a0
6. King JL, Jukes TH (1969) Non-Darwinian Evolution. *Science* 164:788-798. https://doi.org/10.1126/science.164.3881.788
7. Kimura M, Ohta T (1971) Protein Polymorphism as a Phase of Molecular Evolution. *Nature* 229:467-469. https://doi.org/10.1038/229467a0
8. Kimura M (1991) Recent development of the neutral theory viewed from the Wrightian tradition of theoretical population genetics. *Proceedings of the National Academy of Sciences* 88:5969-5973. https://doi.org/10.1073/pnas.88.14.5969
9. Ohta T, Gillespie JH (1996) Development of Neutral and Nearly Neutral Theories. *Theoretical Population Biology* 49:128-142. https://doi.org/10.1006/tpbi.1996.0007
10. McDonald JH, Kreitman M (1991) Adaptive protein evolution at the Adh locus in Drosophila. *Nature* 351:652-654. https://doi.org/10.1038/351652a0
11. Kreitman M (1983) Nucleotide polymorphism at the alcohol dehydrogenase locus of Drosophila melanogaster. *Nature* 304:412-417. https://doi.org/10.1038/304412a0
12. Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
13. Williamson RJ, Josephs EB, Platts AE, et al. (2014) Evidence for Widespread Positive and Negative Selection in Coding and Conserved Noncoding Regions of Capsella grandiflora. *PLoS Genetics* 10:e1004622. https://doi.org/10.1371/journal.pgen.1004622
14. Gossmann TI, Song BH, Windsor AJ, et al. (2010) Genome Wide Analyses Reveal Little Evidence for Adaptive Evolution in Many Plant Species. *Molecular Biology and Evolution* 27:1822-1832. https://doi.org/10.1093/molbev/msq079
15. Slotte T, Bataillon T, Hansen TT, et al. (2011) Genomic Determinants of Protein Evolution and Polymorphism in Arabidopsis. *Genome Biology and Evolution* 3:1210-1219. https://doi.org/10.1093/gbe/evr094
16. Galtier N (2016) Adaptive Protein Evolution in Animals and the Effective Population Size Hypothesis. *PLOS Genetics* 12:e1005774. https://doi.org/10.1371/journal.pgen.1005774
17. Nei M, Suzuki Y, Nozawa M (2010) The Neutral Theory of Molecular Evolution in the Genomic Era. *Annual Review of Genomics and Human Genetics* 11:265-289. https://doi.org/10.1146/annurev-genom-082908-150129
18. Smith NGC, Eyre-Walker A (2002) Adaptive protein evolution in Drosophila. *Nature* 415:1022-1024. https://doi.org/10.1038/4151022a
19. Sella G, Petrov DA, Przeworski M, et al. (2009) Pervasive Natural Selection in the Drosophila Genome? *PLoS Genetics* 5:e1000495. https://doi.org/10.1371/journal.pgen.1000495
20. Leffler EM, Bullaughey K, Matute DR, et al. (2012) Revisiting an Old Riddle: What Determines Genetic Diversity Levels within Species? *PLoS Biology* 10:e1001388. https://doi.org/10.1371/journal.pbio.1001388
21. Romiguier J, Gayral P, Ballenghien M, et al. (2014) Comparative population genomics in animals uncovers the determinants of genetic diversity. *Nature* 515:261-263. https://doi.org/10.1038/nature13685
22. Hahn MW (2008) TOWARD A SELECTION THEORY OF MOLECULAR EVOLUTION. *Evolution* 62:255-265. https://doi.org/10.1111/j.1558-5646.2007.00308.x
23. Moutinho AF, Bataillon T, Dutheil JY (2020) Variation of the adaptive substitution rate between species and within genomes. *Evolutionary Ecology* 34:315-338. https://doi.org/10.1007/s10682-019-10026-z
24. Rousselle M, Simion P, Tilak MK, et al. (2020) Is adaptation limited by mutation? A timescale-dependent effect of genetic diversity on the adaptive substitution rate in animals. *PLOS Genetics* 16:e1008668. https://doi.org/10.1371/journal.pgen.1008668
25. Johri P, Aquadro CF, Beaumont M, et al. (2022) Recommendations for improving statistical inference in population genomics. *PLOS Biology* 20:e3001669. https://doi.org/10.1371/journal.pbio.3001669
26. Alonso-Blanco C, Andrade J, Becker C, et al. (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063
27. Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution*:msw296. https://doi.org/10.1093/molbev/msw296
28. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
29. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
30. Ohta T (1973) Slightly Deleterious Mutant Substitutions in Evolution. *Nature* 246:96-98. https://doi.org/10.1038/246096a0
31. Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
32. Galtier N, Rousselle M (2020) How Much Does Ne Vary Among Species? *Genetics* 216:559-572. https://doi.org/10.1534/genetics.120.303622
33. Ellegren H, Galtier N (2016) Determinants of genetic diversity. *Nature Reviews Genetics* 17:422-433. https://doi.org/10.1038/nrg.2016.58
34. Chen J, Glémin S, Lascoux M (2017) Genetic Diversity and the Efficacy of Purifying Selection across Plant and Animal Species. *Molecular Biology and Evolution* 34:1417-1428. https://doi.org/10.1093/molbev/msx088
35. Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural Selection Constrains Neutral Diversity across A Wide Range of Species. *PLOS Biology* 13:e1002112. https://doi.org/10.1371/journal.pbio.1002112
36. Charlesworth B, Jensen JD (2022) How Can We Resolve Lewontin’s Paradox? *Genome Biology and Evolution* 14:evac096. https://doi.org/10.1093/gbe/evac096
37. Comeron JM (2014) Background Selection as Baseline for Nucleotide Variation across the Drosophila Genome. *PLoS Genetics* 10:e1004434. https://doi.org/10.1371/journal.pgen.1004434
38. Buffalo V, Coop G (2020) Estimating the genome-wide contribution of selection to temporal allele frequency change. *Proceedings of the National Academy of Sciences* 117:20672-20680. https://doi.org/10.1073/pnas.1919039117
39. Kim BY, Huber CD, Lohmueller KE (2017) Inference of the Distribution of Selection Coefficients for New Nonsynonymous Mutations Using Large Samples. *Genetics* 206:345-361. https://doi.org/10.1534/genetics.116.197145
40. Booker TR (2020) Inferring Parameters of the Distribution of Fitness Effects of New Mutations When Beneficial Mutations Are Strongly Advantageous and Rare. *G3 Genes|Genomes|Genetics* 10:2317-2326. https://doi.org/10.1534/g3.120.401052
41. Tataru P, Mollion M, Glémin S, et al. (2017) Inference of Distribution of Fitness Effects and Proportion of Adaptive Substitutions from Polymorphism Data. *Genetics* 207:1103-1119. https://doi.org/10.1534/genetics.117.300323
42. Eyre-Walker A, Keightley PD (2009) Estimating the Rate of Adaptive Molecular Evolution in the Presence of Slightly Deleterious Mutations and Population Size Change. *Molecular Biology and Evolution* 26:2097-2108. https://doi.org/10.1093/molbev/msp119
43. Messer PW, Petrov DA (2013) Frequent adaptation and the McDonald–Kreitman test. *Proceedings of the National Academy of Sciences* 110:8615-8620. https://doi.org/10.1073/pnas.1220835110
44. Eyre-Walker A (2006) The genomic rate of adaptive evolution. *Trends in Ecology & Evolution* 21:569-575. https://doi.org/10.1016/j.tree.2006.06.015
45. Booker TR, Jackson BC, Keightley PD (2017) Detecting positive selection in the genome. *BMC Biology* 15:98. https://doi.org/10.1186/s12915-017-0434-y
46. Garud NR, Messer PW, Buzbas EO, et al. (2015) Recent Selective Sweeps in North American Drosophila melanogaster Show Signatures of Soft Sweeps. *PLOS Genetics* 11:e1005004. https://doi.org/10.1371/journal.pgen.1005004
47. Kono TJY, Lei L, Shih CH, et al. (2018) Comparative Genomics Approaches Accurately Predict Deleterious Variants in Plants. *G3 Genes|Genomes|Genetics* 8:3321-3329. https://doi.org/10.1534/g3.118.200563
48. Joly-Lopez Z, Platts AE, Gulko B, et al. (2020) An inferred fitness consequence map of the rice genome. *Nature Plants* 6:119-130. https://doi.org/10.1038/s41477-019-0589-3
49. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
50. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
51. Monroe JG, Srikant T, Carbonell-Bejerano P, et al. (2022) Mutation bias reflects natural selection in Arabidopsis thaliana. *Nature* 602:101-105. https://doi.org/10.1038/s41586-021-04269-6
52. Weng ML, Becker C, Hildebrandt J, et al. (2019) Fine-Grained Analysis of Spontaneous Mutation Spectrum and Frequency in Arabidopsis thaliana. *Genetics* 211:703-714. https://doi.org/10.1534/genetics.118.301721
53. Belfield EJ, Ding ZJ, Jamieson FJC, et al. (2018) DNA mismatch repair preferentially protects genes from mutation. *Genome Research* 28:66-74. https://doi.org/10.1101/gr.219303.116
54. Liu H, Zhang J (2022) Is the Mutation Rate Lower in Genomic Regions of Stronger Selective Constraints? *Molecular Biology and Evolution* 39:msac169. https://doi.org/10.1093/molbev/msac169
55. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
56. Exome Aggregation Consortium, Lek M, Karczewski KJ, et al. (2016) Analysis of protein-coding genetic variation in 60,706 humans. *Nature* 536:285-291. https://doi.org/10.1038/nature19057
57. Chen S, Francioli LC, Goodrich JK, et al. (2024) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0
58. Sullivan PF, Meadows JRS, Gazal S, et al. (2023) Leveraging base-pair mammalian constraint to understand genetic variation and human disease. *Science* 380:eabn2937. https://doi.org/10.1126/science.abn2937
59. Christmas MJ, Kaplow IM, Genereux DP, et al. (2023) Evolutionary constraint and innovation across hundreds of placental mammals. *Science* 380:eabn3943. https://doi.org/10.1126/science.abn3943
60. Dukler N, Mughal MR, Ramani R, et al. (2022) Extreme purifying selection against point mutations in the human genome. *Nature Communications* 13:4312. https://doi.org/10.1038/s41467-022-31872-6
61. Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
62. Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
63. Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
64. Levy SF, Blundell JR, Venkataram S, et al. (2015) Quantitative evolutionary dynamics using high-resolution lineage tracking. *Nature* 519:181-186. https://doi.org/10.1038/nature14279
65. Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10:e63910. https://doi.org/10.7554/elife.63910
66. Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128
67. Kong A, Frigge ML, Masson G, et al. (2012) Rate of de novo mutations and the importance of father’s age to disease risk. *Nature* 488:471-475. https://doi.org/10.1038/nature11396
68. Jónsson H, Sulem P, Kehr B, et al. (2017) Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature* 549:519-522. https://doi.org/10.1038/nature24018
69. Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291. https://doi.org/10.1038/s41586-023-05752-y
