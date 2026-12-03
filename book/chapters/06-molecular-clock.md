# Chapter 6. The molecular clock

**Status: Partly verified.** Molecular divergence does accumulate roughly in proportion to time within a gene and a group of related lineages, which makes molecular dating possible. A strict, universal clock is rejected: rates differ among genes, lineages and life histories, and apparent rates depend on the timescale over which they are measured. Modern dating therefore uses relaxed clocks and careful calibration, and plant results show that generation time and growth shape per-year rates in ways that are still being worked out.

Related notes in this repository: [molecular-clock](../../theories/molecular-clock/THEORY.md), [ohta-1972-population-size-rate](../../theories/ohta-1972-population-size-rate/THEORY.md), [kimura-ohta-1971-polymorphism-phase](../../theories/kimura-ohta-1971-polymorphism-phase/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md).

## 6.1 Statement and history

### 6.1.1 Statement of the theory

Comparisons of protein sequences in the early 1960s, such as cytochrome c across species [1], suggested that the number of amino acid differences between two species grows with the time since they diverged. Zuckerkandl and Pauling described molecules as documents of evolutionary history that can be used to build a molecular phylogeny [2]. Ohta and Kimura argued that the uniformity of the rate of amino acid substitution across diverse lines is compatible with the random fixation of neutral or very slightly deleterious mutations [3]. Under strict neutrality the substitution rate equals the neutral mutation rate per unit time, which gives the clock its theoretical basis (Chapter 3). As summarised by dos Reis and colleagues, the hypothesis states that the rate of molecular evolution is constant through time and among species, enabling estimation of geological ages of divergences [38]. Kumar and Hedges grouped divergence-time methods into four generations, from strict clocks in the 1960s–1980s to branch-specific rate variation [39].

### 6.1.2 History and key papers

Bromham and Penny summarised how the constancy of rate was explained by neutrality and listed the sources of rate variation that theory predicts [4]. Kumar described four decades of use of the clock as a tool for timescales and as a null model for rates of evolution and mutation [5]. Early theoretical work linked molecular rates to neutral and nearly neutral evolution: Kimura examined the evolutionary rate at the molecular level [32], King and Jukes proposed non-Darwinian evolution [33], and Kimura and Ohta treated protein polymorphism as a phase of molecular evolution [35]. Ohta suggested that nearly neutral mutations with varying selection intensity are substituted faster in smaller populations distributed over less varied environments [36], and examined slightly deleterious mutant substitutions [37]. Langley and Fitch examined the constancy of the rate of molecular evolution [34].

## 6.2 What the theory predicts

### 6.2.1 Linearity

For a given gene, the expected number of substitutions between two lineages grows linearly with divergence time; the variance follows a Poisson process under the strictest model (Figure 6.2a).

### 6.2.2 Generation time

If mutations arise mainly at DNA replication in the germline, lineages with shorter generation times should evolve faster per year, especially at synonymous sites [6]. Alternatively, Gillooly and colleagues linked nucleotide substitution rates to body size and temperature through mass-specific metabolic energy [44].

### 6.2.3 Population size

Under the nearly neutral theory, slightly deleterious substitutions are fixed faster in small populations, so nonsynonymous rates should depend on Ne more than synonymous rates do [3]. Across 70 island–mainland comparisons, island lineages had significantly higher non-synonymous to synonymous substitution ratios, although overall rates did not differ significantly [46].

### 6.2.4 Calibration

If the clock holds, one well-dated node fixes the rate and dates all others. Parham and colleagues proposed best practices for justifying fossil calibrations [42], and Warnock and colleagues showed that Bayesian posterior dates are sensitive to calibration priors [43].

## 6.3 Evidence for

### 6.3.1 Approximate clocks are real

Divergence grows with time across many genes and groups; this is what makes the clock useful as a dating tool and null model [4, 5].

### 6.3.2 Relaxed clocks work

Models that let rates evolve along the tree make dating possible without assuming equal rates: a Bayesian model for the evolution of the rate itself [7], penalized likelihood smoothing of rates [8], relaxed phylogenetics that estimate trees and dates together under uncertain rates and calibrations [9], and Bayesian dating with multiple loci and soft fossil bounds [10]. Ho and Duchêne compared these methods and how to choose among them [11]. On three protein datasets, Lepage and colleagues found that autocorrelated CIR and lognormal models outperformed uncorrelated models [41].

### 6.3.3 Direct mutation rates

Mutation accumulation lines give the rate per generation directly. In *Arabidopsis thaliana*, five lines kept by single-seed descent for 30 generations gave 7 × 10⁻⁹ base substitutions per site per generation, mostly G:C to A:T transitions [12]; a second study after 25 generations gave 6.95 × 10⁻⁹, with mutations more frequent in transposable elements and centromeric regions [13]. Parent–offspring sequencing in *Arabidopsis*, rice and honey bee showed an approximately 3.5-fold higher mutation rate in heterozygotes [52]. In *A. thaliana*, mutation frequency is reduced by half in gene bodies and by two-thirds in essential genes [54].

### 6.3.4 Plant dating in practice

Bayesian clock dating placed the crown of the *Ampelopsis* clade of Vitaceae at 41.2 Ma (95% HPD 23.4–61.0 Ma) [14], and whole plastomes have been used to resolve relationships in *Vitis* [15]. Using five markers across 87% of angiosperm families and 137 calibrations, Magallón and colleagues estimated an Early Cretaceous crown angiosperm age [82].

## 6.4 Evidence against, and difficulties

### 6.4.1 Lineage effects

Wu and Li found higher substitution rates in rodents than in humans, with a larger difference at synonymous than nonsynonymous sites, and suggested shorter generation times as a simple explanation [6].

### 6.4.2 Life history in plants

In five large angiosperm clades, rates of molecular evolution were consistently lower in trees and shrubs than in related herbs, which also had higher variance in rate [16]. Gaut and colleagues summarised rate variation among sites, genes and plant lineages, with perennials evolving more slowly than annuals [17]. Lanfear and colleagues described methods to measure rates and their correlates with species traits [18], and showed across 138 flowering-plant families that plant height accounts for about one-fifth of among-lineage rate variation, proposing the rate of mitosis hypothesis [48].

### 6.4.3 Time-dependency

Ho and colleagues found that rates estimated over short timescales are higher than long-term rates, so extrapolating rates across timescales is invalid; this matters for studies of populations, domestication and conservation [19]. Reviews summarised time-dependent rates across animals, bacteria and viruses [49, 50], and a meta-analysis of 239 metazoan mitochondrial rate estimates showed the negative rate–age relationship persists across wide time frames [51].

### 6.4.4 Calibration conflicts

Scally and Durbin discussed how a lower than expected human mutation rate from direct estimates changes the timescale of human evolution [20]. Pedigree or mutation-accumulation rates and phylogenetic rates measure different things. Warnock and colleagues showed that a posteriori cross-validation can select erroneous calibrations and that effective time priors differ when calibrations are combined [43].

### 6.4.5 Strict clock rejected in practice

Drummond and colleagues described the strict clock and the clock-free unrooted tree as two biologically unrealistic extremes, with real evolution in between [9]. Earlier, Langley and Fitch had already examined the constancy of the rate of molecular evolution [34].

## 6.5 Status and reasoning

### 6.5.1 Status label and its reasons

**Partly verified.** Divergence accumulates with time and relaxed-clock dating is a reliable tool when calibrations are good [9, 10, 11]. The strict clock fails: rates vary with lineage, life history and timescale [6, 16, 19]. In plants it is not yet clear whether mutations track generations, cell divisions or absolute time; recent tree data point in different directions (Section 6.6), so a per-year rate borrowed from another species is an assumption that should be stated.

### 6.5.2 What would change the verdict

Moving the verdict from Partly verified to Rejected would require showing that molecular divergence has no relationship with time within a gene and clade even after correcting for mutational saturation (Section 6.7.4). Returning to a Verified strict universal clock is ruled out by documented rate variation across lineages, life histories and timescales [6, 16, 19, 60]. Confidence in relaxed-clock dating would instead increase if third- and fourth-generation methods are tested and shown to be robust to prior misspecification on large phylogenies [39], if fossil calibrations are justified a priori and implemented faithfully [42, 43], and if dating models incorporate sex-specific life histories and mutation-spectrum shifts [45, 63].

## 6.6 Plants, crops and grapevine

### 6.6.1 Long-lived trees

A 234-year-old oak carried only a few fixed somatic single-nucleotide variants, whose order could be traced along nested branches, suggesting that shoot meristem stem cells are well protected [21]. In a *Populus trichocarpa* tree with two stems evolving independently for 330 years, per-year somatic mutation and epimutation rates were lower than in annuals [22]. A *Eucalyptus* tree 100 times larger than *Arabidopsis* had a per-generation mutation rate only ten times greater [23]. Axillary meristems are set aside early with only 7–9 cell divisions [77], and 20 old-growth Sitka spruce (*Picea sitchensis*) trees showed a somatic rate of 2.7 × 10⁻⁸ per base pair within a generation yet a low per-year rate [78].

### 6.6.2 Time or growth?

In two *Shorea* species, the somatic mutation rate per metre of growth was 3.7-fold higher in the slower-growing species, giving the same rate per year; the authors concluded that somatic mutations accumulate with absolute time [24]. Johannes integrated tree studies and found that the per-year rate scales inversely with generation time (μY ∝ G⁻¹), the same power law as in mammals [25]. These are not strictly in conflict, since one compares growth rates and the other generation times, but they imply different per-year clocks (Figure 6.2b).

### 6.6.3 Inside one plant

Sequencing 754 genomes from tissues of eight species, Wang and colleagues found that mutation accumulates more slowly per unit time in shoot apical meristems than in roots in perennials, but not in annuals (Figure 6.1) [26]. Schoen and Schultz noted that somatic mutation accumulation depends on intraorganismal selection, cell-division number and shoot apical meristem structure [79].

### 6.6.4 Grapevine clones

Clones accumulate somatic mutations during centuries of propagation. In Chardonnay, 1,620 markers distinguished 15 clones [27]; in 15 Zinfandel clones somatic mutations accumulated in individual clones and subsets of clones [28]; in 23 Pinot noir clones, somatic variation (67,277 SNPs and 4,037 structural variants) was dominated by rare variants and depleted from coding regions, and about 12% of the genome lay in long runs of homozygosity [29]. Zhou and colleagues found that strong purifying selection acts against structural variants in grapevine, yet structural variants accrue as recessive heterozygotes in clonal lineages [81]. These variants measure clonal time, not sexual generations.

### 6.6.5 Dating domestication

Grape domestication dates [30, 31] depend on the mutation rate per generation and the generation time chosen. A short generation time with a per-generation rate from an annual can give dates far from those obtained with tree-like values, so both must be reported and their effect shown. Domestication history is also disputed: 204 *Vitis vinifera* genomes supported a single Western Asian domestication with European wild introgression [80], whereas 3,525 accessions supported dual domestications about 11,000 years ago [31].

## 6.7 How to test it with public data

### 6.7.1 Data

The data are coding sequences or plastomes for a group with fossil calibrations; for rates, published mutation accumulation or somatic mutation data [12, 13, 22].

### 6.7.2 Tools

The tools include BEAST-type relaxed clocks [9], MCMCTree [10], and penalized likelihood (r8s, treePL) [8].

### 6.7.3 Analysis

The analysis proceeds in four steps. (1) Fit strict and relaxed clocks and compare by marginal likelihood. (2) Check rate against life history (herb versus woody) [16]. (3) Run dating with and without each calibration to find conflicts. (4) For population-level dating, show how dates change across plausible mutation rates and generation times. The script [`scripts/ch06_molecular_clock_figures.py`](../scripts/ch06_molecular_clock_figures.py) simulates strict and relaxed clocks (Figure 6.2).

### 6.7.4 What would break the theory

No relationship between divergence and time within a gene and clade, after saturation is corrected.

## 6.8 Recent discoveries, 2015–2026

### 6.8.1 Direct germline mutation rates and parental-age effects

In 2012, sequencing 78 Icelandic trios estimated a human de novo mutation rate of 1.20 × 10⁻⁸ per nucleotide per generation at an average father’s age of 29.7 years, with paternal age adding about two mutations per year [56]. In 2017, 1,548 Icelandic trios (108,778 de novo mutations) showed maternal mutations increase by 0.37 per year (95% CI 0.32–0.43), a quarter of the 1.51 per year from fathers (95% CI 1.45–1.57), alongside maternal age-related shifts in CpG>TpG (−0.26% per year) and C>G (+0.33% per year) mutations [57]. Gao and colleagues showed that human male mutation bias is not driven by spermatogenesis, found evidence for non-replicative mutations, and uncovered a potential maternal-age effect on early embryonic mutations [58]. In olive baboons (*Papio anubis*), Wu and colleagues estimated 0.57 × 10⁻⁸ per base pair per generation with an approximately 4:1 male bias, casting doubt on cell-division tracking [59]. In owl monkeys (*Aotus nancymaae*), Thomas and colleagues estimated 0.81 × 10⁻⁸ per site per generation and showed that a reproductive-longevity model predicts primate rates [61]. Besenbacher and colleagues estimated yearly rates in chimpanzees, gorillas and orangutans 1.48 ± 0.08 times higher than the human trio-based yearly rate of about 0.43 × 10⁻⁹, suggesting a recent human slowdown [62]. Across 10 primate genomes, Moorjani and colleagues found that CpG transitions behave more clocklike than other substitutions [63]. Across 68 vertebrate species (151 trios), Bergeron and colleagues reported 40-fold per-generation rate variation, male-biased rates in mammals and birds but not reptiles and fishes, and lower rates with higher long-term effective population sizes, supporting the drift-barrier hypothesis [60].

### 6.8.2 Mutational signatures as a record of mutagenic processes

In 2013, analysis of 4,938,362 somatic mutations from 7,042 human cancers extracted more than 20 mutational signatures [65]. In 2020, Alexandrov and colleagues analysed 84,729,690 somatic mutations from 4,645 whole-genome and 19,184 exome cancer sequences, identifying 49 single-base-substitution, 11 doublet-base-substitution, 4 clustered-base-substitution and 17 small insertion-and-deletion signatures, associated with exposures and DNA-maintenance defects, though many remain of unknown cause [64]. Using nanorate sequencing (NanoSeq, fewer than five errors per billion base pairs), Abascal and colleagues showed that differentiated blood and colon cells match their stem cells in mutation load and signatures, while post-mitotic neurons accumulate somatic mutations at a constant rate without cell division [66]. Across 29 human somatic and germline cell types, Moore and colleagues found that SBS1 and SBS5/40 accounted for the majority of acquired mutations in most cell types, with spermatogonia showing the lowest rate [67]. Across 16 mammalian species (208 intestinal crypts), Cagan and colleagues found endogenous processes including 5-methylcytosine deamination and oxidative damage, a strong inverse relationship between yearly somatic rate and lifespan, and an end-of-lifespan burden varying only by a factor of about 3 despite roughly 30-fold lifespan and 40,000-fold body-mass variation [68]. In the human germline, Seplyarskiy and colleagues identified nine mutational components from population data and proposed mechanisms for seven [69]. In *Arabidopsis thaliana*, Monroe and colleagues demonstrated that epigenomic and physical features explain over 90% of variance in mutation bias surrounding genes [54].

### 6.8.3 Tip-dating with ancient genomes and calibrated clocks

Molecular dating historically assigned fossil or biogeographical calibrations to internal nodes, whereas tip-dating associates sampling dates directly with terminal sequences [70]. Rieux and Balloux reviewed how ancient DNA extended tip-calibrated phylogenies from viruses and bacteria to humans, extinct megafauna and microorganisms with scarce fossil records, enabling inference of divergence times, substitution rates, demography and mutation ages [70]. Because sampling spans are not always sufficient, Duchêne and colleagues evaluated the date-randomisation test on simulated virus data and cereal yellow dwarf virus, finding that non-overlapping 95% credible intervals between true and randomised dates reduce false detection of temporal signal, while non-uniform sampling requires a modified randomisation scheme [71]. Ancient genomes also track allele-frequency trajectories and population history over calibrated historical intervals. Mathieson and colleagues analysed 230 ancient West Eurasians (6500–300 BC), identifying Anatolian Neolithic farmers as the source of Europe’s first farmers and detecting selection at diet, pigmentation, immunity and height loci [72]. Skoglund and Mathieson reviewed how prehistoric modern human genomes improved resolution of the out-of-Africa expansion, agricultural expansions and selection, while noting that much remains unknown for Asia and Africa [73]. In horses, Fages and colleagues assembled a time series of 149 ancient animals (129 genomes at ≥1-fold coverage), identifying two extinct early lineages in Iberia and Siberia and showing that elite-racing alleles including at *MSTN* rose within the last millennium [74]. In crops, Ramos-Madrigal and colleagues sequenced a 5,310-year-old maize cob from Mexico’s Tehuacan Valley, finding it genetically closer to modern maize than teosinte yet retaining ancestral alleles at many domestication loci [75].

## 6.9 Common mistakes

- Using a single per-year rate for annuals, trees and clonal crops alike.
- Taking a rate from deep phylogenetic calibration and applying it to population splits within thousands of years, or the reverse [19].
- Reporting a date without its interval and without stating the rate and generation time.
- Treating somatic variants among clones as if they were population polymorphisms.
- Selecting fossil calibrations solely by a posteriori cross-validation without a priori evaluation of the intrinsic palaeontological, stratigraphic, geochronological and phylogenetic evidence [43].

## 6.10 Open questions

### 6.10.1 Do plant mutations accumulate with cell divisions, years or generations, and does the answer differ between meristem types?

Empirical tree studies point to different scaling relationships. In *Shorea laevis* and *S. leprosula*, somatic mutation rate per metre of growth was 3.7-fold higher in the slower-growing species, giving a constant rate per year [24], whereas a tree synthesis found that yearly rate scales inversely with generation time (μY ∝ G⁻¹) [25]. Low fixed counts in oak [21], low per-year rates in *Populus* [22], a per-generation rate in *Eucalyptus* only ten times that of *Arabidopsis* despite a 100-fold larger size [23], axillary meristems set aside after 7–9 cell divisions [77], and slower accumulation in shoot apical meristems than in roots of perennials [26] point to developmental protection, whereas Sitka spruce showed a per-generation somatic rate of 2.7 × 10⁻⁸ per base pair [78]. Settling this requires paired measurements of age, growth, cell-division counts and mutation accumulation across meristem types and species [需补引: study jointly measuring cell-division counts and somatic mutation rates across meristem types].

### 6.10.2 How should somatic mutations in clonal crops enter a population-level clock?

Clonally propagated crops accumulate somatic SNPs, structural variants and methylation polymorphisms during vegetative propagation, as documented in Chardonnay [27], Zinfandel [28] and Pinot noir [29], and clonal propagation shelters deleterious recessive mutations and structural variants in heterozygous states [30, 81]. Because these variants track clonal time rather than sexual generations, applying a sexual-generation clock to them can distort demographic and domestication estimates (Subsection 6.6.5). Schoen and Schultz noted that the total rate of somatic mutation, the distribution of selective effects and fates in the plant body, and germline sheltering remain poorly understood [79]. Settling how to incorporate somatic mutations into population-level clocks requires incorporating somatic mutation into theoretical models and empirical estimates of how far the germline is sheltered from somatic mutations [79].

### 6.10.3 How large is the time-dependency effect for nuclear genomes of plants?

Time-dependent rate estimates—higher apparent rates over short timescales than over deep calibrations—are documented in animals, bacteria and viruses [19, 49, 50], and a meta-analysis of 239 metazoan mitochondrial rate estimates showed that the negative relationship with calibration age persists across wide time frames [51]. In plants, direct nuclear mutation rates from *Arabidopsis thaliana* mutation-accumulation lines (7 × 10⁻⁹ per site per generation after 30 generations [12]; 6.95 × 10⁻⁹ after 25 generations [13]) and herbarium time series of the colonising lineage HPG1 [53] provide short-term nuclear benchmarks, but none of the sources cited here quantifies the nuclear rate-decay curve across intermediate timescales in plants. Settling this requires time-structured nuclear datasets spanning centuries to millions of years in annual and perennial plant lineages [需补引: multi-timescale meta-analysis of plant nuclear substitution rates].

### 6.10.4 Why do pedigree-based and phylogenetic substitution rates differ, and for how long?

Human pedigree sequencing yielded a yearly mutation rate of about 0.43 × 10⁻⁹, roughly half the indirect phylogenetic estimate of about 1 × 10⁻⁹ per year [20, 62], and baboon pedigree rates (0.57 × 10⁻⁸ per base pair per generation) imply an ape–Old World monkey split of 65 million years, too old for the fossil record [59]. Proposed explanations include a recent human slowdown supported by 1.48 ± 0.08-fold higher yearly rates in other great apes [62], sex-specific life histories [45], reproductive longevity [61], drift-barrier evolution [55, 60], non-clocklike mutation-spectrum shifts outside CpG transitions [63], and time-dependent purifying selection and calibration error [19, 49, 50]. Settling their relative roles and duration requires pedigree rates, life-history data and mutation spectra across deeper phylogenetic spans [60, 62, 63].

### 6.10.5 How do generation time and age effects work in long-lived plants?

Flowering-plant phylogenies show lower rates in trees and shrubs than in herbs [16] and in perennials than in annuals [17], and plant height explains about one-fifth of rate variation across 138 families [48]. In trees, somatic mutations accumulate and transmit in oak [76], axillary meristems undergo 7–9 cell divisions [77], Sitka spruce shows a high per-generation but low per-year somatic rate [78], *Shorea* shows a constant per-year rate [24], and a tree synthesis reported μY ∝ G⁻¹ [25]. Unlike mammals, where somatic rates scale inversely with lifespan across 16 species [68], the relative roles of age, generation time and meristem quiescence in long-lived plants are not yet separated by the studies cited here. Settling this requires comparative somatic and germline rate estimates across trees with known ages, generation times and branching architectures [需补引: comparative study separating age, generation time and meristem quiescence in trees].

### 6.10.6 What is the somatic mutation rate along a clonally propagated grapevine lineage?

Grapevine clone sequencing has documented substantial somatic diversity: 1,620 markers distinguishing 15 Chardonnay clones [27], intergenic and intronic somatic mutations across 15 Zinfandel clones [28], and 67,277 SNPs, 4,037 structural variants and abundant methylation polymorphisms across 23 Pinot noir clones [29], alongside recessive structural variants accruing in clonal lineages [81]. Translating clone variant counts into a per-year or per-propagation-cycle rate requires dated clonal pedigrees, and none of the grapevine studies cited here reports an absolute per-year somatic mutation rate [27, 28, 29, 80, 81]. As Schoen and Schultz noted for plants generally, somatic mutation rates and fates remain poorly understood [79]. Settling this requires sequencing historically dated grapevine clonal lineages with known propagation histories [需补引: direct per-year somatic mutation rate estimate in dated grapevine clonal pedigrees].

## Figures

![Figure 6.1](../figures/ch06/published/wang2019_fig1.png)

**Figure 6.1.** Pattern of somatic mutations in the branch leaves and roots of a peach tree. (A) Somatic mutations identified in leaves; each mutation is a number, the first ontogenetic presence is highlighted in yellow, and lightning symbols mark the putative position of shared mutations. (B) Somatic mutations identified in roots. (C) Ontogenetic trees built from all mutations in branches (green) and roots (blue). Reproduced unchanged from Wang L, Ji Y, Hu Y, et al. (2019) The architecture of intra-organism mutation rate variation in plants. *PLoS Biology* 17:e3000191, Figure 1. https://doi.org/10.1371/journal.pbio.3000191. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 6.2](../figures/ch06/fig06_2_clock_models.png)

**Figure 6.2.** (a) Pairwise distance against divergence time for 150 simulated lineage pairs under a strict clock (Poisson variation only) and a relaxed clock (lognormal lineage rates, σ = 0.5). (b) Per-year mutation rate against generation time under three models: mutations track generations (slope −1), track years (flat), or partial compensation; illustration with a reference rate of 7 × 10⁻⁹ per site per generation. Made with [`scripts/ch06_molecular_clock_figures.py`](../scripts/ch06_molecular_clock_figures.py).

## References

1. Margoliash E (1963) Primary structure and evolution of cytochrome c. *Proceedings of the National Academy of Sciences* 50:672-679. https://doi.org/10.1073/pnas.50.4.672
2. Zuckerkandl E, Pauling L (1965) Molecules as documents of evolutionary history. *Journal of Theoretical Biology* 8:357-366. https://doi.org/10.1016/0022-5193(65)90083-4
3. Ohta T, Kimura M (1971) On the constancy of the evolutionary rate of cistrons. *Journal of Molecular Evolution* 1:18-25. https://doi.org/10.1007/BF01659391
4. Bromham L, Penny D (2003) The modern molecular clock. *Nature Reviews Genetics* 4:216-224. https://doi.org/10.1038/nrg1020
5. Kumar S (2005) Molecular clocks: four decades of evolution. *Nature Reviews Genetics* 6:654-662. https://doi.org/10.1038/nrg1659
6. Wu CI, Li WH (1985) Evidence for higher rates of nucleotide substitution in rodents than in man. *Proceedings of the National Academy of Sciences* 82:1741-1745. https://doi.org/10.1073/pnas.82.6.1741
7. Thorne JL, Kishino H, Painter IS (1998) Estimating the rate of evolution of the rate of molecular evolution. *Molecular Biology and Evolution* 15:1647-1657. https://doi.org/10.1093/oxfordjournals.molbev.a025892
8. Sanderson MJ (2002) Estimating Absolute Rates of Molecular Evolution and Divergence Times: A Penalized Likelihood Approach. *Molecular Biology and Evolution* 19:101-109. https://doi.org/10.1093/oxfordjournals.molbev.a003974
9. Drummond AJ, Ho SYW, Phillips MJ, et al. (2006) Relaxed Phylogenetics and Dating with Confidence. *PLoS Biology* 4:e88. https://doi.org/10.1371/journal.pbio.0040088
10. Yang Z, Rannala B (2006) Bayesian Estimation of Species Divergence Times Under a Molecular Clock Using Multiple Fossil Calibrations with Soft Bounds. *Molecular Biology and Evolution* 23:212-226. https://doi.org/10.1093/molbev/msj024
11. Ho SYW, Duchêne S (2014) Molecular‐clock methods for estimating evolutionary rates and timescales. *Molecular Ecology* 23:5947-5965. https://doi.org/10.1111/mec.12953
12. Ossowski S, Schneeberger K, Lucas-Lledó JI, et al. (2010) The Rate and Molecular Spectrum of Spontaneous Mutations in Arabidopsis thaliana. *Science* 327:92-94. https://doi.org/10.1126/science.1180677
13. Weng ML, Becker C, Hildebrandt J, et al. (2019) Fine-Grained Analysis of Spontaneous Mutation Spectrum and Frequency in Arabidopsis thaliana. *Genetics* 211:703-714. https://doi.org/10.1534/genetics.118.301721
14. Nie ZL, Sun H, Manchester SR, et al. (2012) Evolution of the intercontinental disjunctions in six continents in the Ampelopsis clade of the grape family (Vitaceae). *BMC Evolutionary Biology* 12:17. https://doi.org/10.1186/1471-2148-12-17
15. Wen J, Harris A, Kalburgi Y, et al. (2018) Chloroplast phylogenomics of the New World grape species (Vitis, Vitaceae). *Journal of Systematics and Evolution* 56:297-308. https://doi.org/10.1111/jse.12447
16. Smith SA, Donoghue MJ (2008) Rates of Molecular Evolution Are Linked to Life History in Flowering Plants. *Science* 322:86-89. https://doi.org/10.1126/science.1163197
17. Gaut B, Yang L, Takuno S, et al. (2011) The Patterns and Causes of Variation in Plant Nucleotide Substitution Rates. *Annual Review of Ecology, Evolution, and Systematics* 42:245-266. https://doi.org/10.1146/annurev-ecolsys-102710-145119
18. Lanfear R, Welch JJ, Bromham L (2010) Watching the clock: Studying variation in rates of molecular evolution between species. *Trends in Ecology & Evolution* 25:495-503. https://doi.org/10.1016/j.tree.2010.06.007
19. Ho SYW, Phillips MJ, Cooper A, et al. (2005) Time Dependency of Molecular Rate Estimates and Systematic Overestimation of Recent Divergence Times. *Molecular Biology and Evolution* 22:1561-1568. https://doi.org/10.1093/molbev/msi145
20. Scally A, Durbin R (2012) Revising the human mutation rate: implications for understanding human evolution. *Nature Reviews Genetics* 13:745-753. https://doi.org/10.1038/nrg3295
21. Schmid-Siegert E, Sarkar N, Iseli C, et al. (2017) Low number of fixed somatic mutations in a long-lived oak tree. *Nature Plants* 3:926-929. https://doi.org/10.1038/s41477-017-0066-9
22. Hofmeister BT, Denkena J, Colomé-Tatché M, et al. (2020) A genome assembly and the somatic genetic and epigenetic mutation rate in a wild long-lived perennial Populus trichocarpa. *Genome Biology* 21:259. https://doi.org/10.1186/s13059-020-02162-5
23. Orr AJ, Padovan A, Kainer D, et al. (2020) A phylogenomic approach reveals a low somatic mutation rate in a long-lived plant. *Proceedings of the Royal Society B: Biological Sciences* 287:20192364. https://doi.org/10.1098/rspb.2019.2364
24. Satake A, Imai R, Fujino T, et al. (2024) Somatic mutation rates scale with time not growth rate in long-lived tropical trees. *eLife* 12:RP88456. https://doi.org/10.7554/elife.88456.3
25. Johannes F (2024) Allometric scaling of somatic mutation and epimutation rates in trees. *Evolution* 79:1-5. https://doi.org/10.1093/evolut/qpae150
26. Wang L, Ji Y, Hu Y, et al. (2019) The architecture of intra-organism mutation rate variation in plants. *PLOS Biology* 17:e3000191. https://doi.org/10.1371/journal.pbio.3000191
27. Roach MJ, Johnson DL, Bohlmann J, et al. (2018) Population sequencing reveals clonal diversity and ancestral inbreeding in the grapevine cultivar Chardonnay. *PLOS Genetics* 14:e1007807. https://doi.org/10.1371/journal.pgen.1007807
28. Vondras AM, Minio A, Blanco-Ulate B, et al. (2019) The genomic diversification of grapevine clones. *BMC Genomics* 20:972. https://doi.org/10.1186/s12864-019-6211-2
29. Callipo P, Robinson H, Schmidt M, et al. (2026) A dual genome-methylome map of clonal evolution in grapevine. *Genome Biology* 27:221. https://doi.org/10.1186/s13059-026-04184-x
30. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
31. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
[32] Kimura M (1968) Evolutionary Rate at the Molecular Level. *Nature* 217:624-626. https://doi.org/10.1038/217624a0
[33] King JL, Jukes TH (1969) Non-Darwinian Evolution. *Science* 164:788-798. https://doi.org/10.1126/science.164.3881.788
[34] Langley CH, Fitch WM (1974) An examination of the constancy of the rate of molecular evolution. *Journal of Molecular Evolution* 3:161-177. https://doi.org/10.1007/bf01797451
[35] Kimura M, Ohta T (1971) Protein Polymorphism as a Phase of Molecular Evolution. *Nature* 229:467-469. https://doi.org/10.1038/229467a0
[36] Ohta T (1972) Population size and rate of evolution. *Journal of Molecular Evolution* 1:305-314. https://doi.org/10.1007/bf01653959
[37] Ohta T (1973) Slightly Deleterious Mutant Substitutions in Evolution. *Nature* 246:96-98. https://doi.org/10.1038/246096a0
[38] dos Reis M, Donoghue PCJ, Yang Z (2016) Bayesian molecular clock dating of species divergences in the genomics era. *Nature Reviews Genetics* 17:71-80. https://doi.org/10.1038/nrg.2015.8
[39] Kumar S, Hedges SB (2016) Advances in Time Estimation Methods for Molecular Data. *Molecular Biology and Evolution* 33:863-869. https://doi.org/10.1093/molbev/msw026
[41] Lepage T, Bryant D, Philippe H, et al. (2007) A General Comparison of Relaxed Molecular Clock Models. *Molecular Biology and Evolution* 24:2669-2680. https://doi.org/10.1093/molbev/msm193
[42] Parham JF, Donoghue PCJ, Bell CJ, et al. (2012) Best Practices for Justifying Fossil Calibrations. *Systematic Biology* 61:346-359. https://doi.org/10.1093/sysbio/syr107
[43] Warnock RCM, Parham JF, Joyce WG, et al. (2015) Calibration uncertainty in molecular dating analyses: there is no substitute for the prior evaluation of time priors. *Proceedings of the Royal Society B: Biological Sciences* 282:20141013. https://doi.org/10.1098/rspb.2014.1013
[44] Gillooly JF, Allen AP, West GB, et al. (2005) The rate of DNA evolution: Effects of body size and temperature on the molecular clock. *Proceedings of the National Academy of Sciences* 102:140-145. https://doi.org/10.1073/pnas.0407735101
[45] Amster G, Sella G (2016) Life history effects on the molecular clock of autosomes and sex chromosomes. *Proceedings of the National Academy of Sciences* 113:1588-1593. https://doi.org/10.1073/pnas.1515798113
[46] Woolfit M, Bromham L (2005) Population size and molecular evolution on islands. *Proceedings of the Royal Society B: Biological Sciences* 272:2277-2282. https://doi.org/10.1098/rspb.2005.3217
[48] Lanfear R, Ho SYW, Jonathan Davies T, et al. (2013) Taller plants have lower rates of molecular evolution. *Nature Communications* 4:1879. https://doi.org/10.1038/ncomms2836
[49] Ho SYW, Lanfear R, Bromham L, et al. (2011) Time-dependent rates of molecular evolution. *Molecular Ecology* 20:3087-3101. https://doi.org/10.1111/j.1365-294x.2011.05178.x
[50] Ho SYW, Duchêne S, Molak M, et al. (2015) Time‐dependent estimates of molecular evolutionary rates: evidence and causes. *Molecular Ecology* 24:6007-6012. https://doi.org/10.1111/mec.13450
[51] Molak M, Ho SYW (2015) Prolonged decay of molecular rate estimates for metazoan mitochondrial DNA. *PeerJ* 3:e821. https://doi.org/10.7717/peerj.821
[52] Yang S, Wang L, Huang J, et al. (2015) Parent–progeny sequencing indicates higher mutation rates in heterozygotes. *Nature* 523:463-467. https://doi.org/10.1038/nature14649
[53] Exposito-Alonso M, Becker C, Schuenemann VJ, et al. (2018) The rate and potential relevance of new mutations in a colonizing plant lineage. *PLOS Genetics* 14:e1007155. https://doi.org/10.1371/journal.pgen.1007155
[54] Monroe JG, Srikant T, Carbonell-Bejerano P, et al. (2022) Mutation bias reflects natural selection in Arabidopsis thaliana. *Nature* 602:101-105. https://doi.org/10.1038/s41586-021-04269-6
[55] Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
[56] Kong A, Frigge ML, Masson G, et al. (2012) Rate of de novo mutations and the importance of father’s age to disease risk. *Nature* 488:471-475. https://doi.org/10.1038/nature11396
[57] Jónsson H, Sulem P, Kehr B, et al. (2017) Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature* 549:519-522. https://doi.org/10.1038/nature24018
[58] Gao Z, Moorjani P, Sasani TA, et al. (2019) Overlooked roles of DNA damage and maternal age in generating human germline mutations. *Proceedings of the National Academy of Sciences* 116:9491-9500. https://doi.org/10.1073/pnas.1901259116
[59] Wu FL, Strand AI, Cox LA, et al. (2020) A comparison of humans and baboons suggests germline mutation rates do not track cell divisions. *PLOS Biology* 18:e3000838. https://doi.org/10.1371/journal.pbio.3000838
[60] Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291. https://doi.org/10.1038/s41586-023-05752-y
[61] Thomas GWC, Wang RJ, Puri A, et al. (2018) Reproductive Longevity Predicts Mutation Rates in Primates. *Current Biology* 28:3193-3197.e5. https://doi.org/10.1016/j.cub.2018.08.050
[62] Besenbacher S, Hvilsom C, Marques-Bonet T, et al. (2019) Direct estimation of mutations in great apes reconciles phylogenetic dating. *Nature Ecology & Evolution* 3:286-292. https://doi.org/10.1038/s41559-018-0778-x
[63] Moorjani P, Amorim CEG, Arndt PF, et al. (2016) Variation in the molecular clock of primates. *Proceedings of the National Academy of Sciences* 113:10607-10612. https://doi.org/10.1073/pnas.1600374113
[64] Alexandrov LB, Kim J, Haradhvala NJ, et al. (2020) The repertoire of mutational signatures in human cancer. *Nature* 578:94-101. https://doi.org/10.1038/s41586-020-1943-3
[65] Alexandrov LB, Nik-Zainal S, Wedge DC, et al. (2013) Signatures of mutational processes in human cancer. *Nature* 500:415-421. https://doi.org/10.1038/nature12477
[66] Abascal F, Harvey LMR, Mitchell E, et al. (2021) Somatic mutation landscapes at single-molecule resolution. *Nature* 593:405-410. https://doi.org/10.1038/s41586-021-03477-4
[67] Moore L, Cagan A, Coorens THH, et al. (2021) The mutational landscape of human somatic and germline cells. *Nature* 597:381-386. https://doi.org/10.1038/s41586-021-03822-7
[68] Cagan A, Baez-Ortega A, Brzozowska N, et al. (2022) Somatic mutation rates scale with lifespan across mammals. *Nature* 604:517-524. https://doi.org/10.1038/s41586-022-04618-z
[69] Seplyarskiy VB, Soldatov RA, Koch E, et al. (2021) Population sequencing data reveal a compendium of mutational processes in the human germ line. *Science* 373:1030-1035. https://doi.org/10.1126/science.aba7408
[70] Rieux A, Balloux F (2016) Inferences from tip‐calibrated phylogenies: a review and a practical guide. *Molecular Ecology* 25:1911-1924. https://doi.org/10.1111/mec.13586
[71] Duchêne S, Duchêne D, Holmes EC, et al. (2015) The Performance of the Date-Randomization Test in Phylogenetic Analyses of Time-Structured Virus Data. *Molecular Biology and Evolution* 32:1895-1906. https://doi.org/10.1093/molbev/msv056
[72] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
[73] Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
[74] Fages A, Hanghøj K, Khan N, et al. (2019) Tracking Five Millennia of Horse Management with Extensive Ancient Genome Time Series. *Cell* 177:1419-1435.e31. https://doi.org/10.1016/j.cell.2019.03.049
[75] Ramos-Madrigal J, Smith BD, Moreno-Mayar JV, et al. (2016) Genome Sequence of a 5,310-Year-Old Maize Cob Provides Insights into the Early Stages of Maize Domestication. *Current Biology* 26:3195-3201. https://doi.org/10.1016/j.cub.2016.09.036
[76] Plomion C, Aury JM, Amselem J, et al. (2018) Oak genome reveals facets of long lifespan. *Nature Plants* 4:440-452. https://doi.org/10.1038/s41477-018-0172-3
[77] Burian A, Barbier de Reuille P, Kuhlemeier C (2016) Patterns of Stem Cell Divisions Contribute to Plant Longevity. *Current Biology* 26:1385-1394. https://doi.org/10.1016/j.cub.2016.03.067
[78] Hanlon VCT, Otto SP, Aitken SN (2019) Somatic mutations substantially increase the per-generation mutation rate in the conifer Picea sitchensis. *Evolution Letters* 3:348-358. https://doi.org/10.1002/evl3.121
[79] Schoen DJ, Schultz ST (2019) Somatic Mutation and Evolution in Plants. *Annual Review of Ecology, Evolution, and Systematics* 50:49-73. https://doi.org/10.1146/annurev-ecolsys-110218-024955
[80] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12:7240. https://doi.org/10.1038/s41467-021-27487-y
[81] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[82] Magallón S, Gómez‐Acevedo S, Sánchez‐Reyes LL, et al. (2015) A metacalibrated time‐tree documents the early rise of flowering plant phylogenetic diversity. *New Phytologist* 207:437-453. https://doi.org/10.1111/nph.13264
