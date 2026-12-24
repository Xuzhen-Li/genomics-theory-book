# Chapter 6. The molecular clock

**Status: Partly verified.** Within a single gene and a clade of related lineages, molecular divergence accumulates roughly in proportion to time, which makes molecular dating feasible. Strict, universal clocks fail. Substitution rates differ among genes, lineages and life histories; substitution counts often vary more than a Poisson process predicts; and apparent rates shift with the timescale of measurement. Modern dating therefore relies on relaxed-clock models and careful calibration. In plants, generation time and growth habit shape per-year rates in ways that remain unsettled.

Related notes in this repository: [molecular-clock](../../theories/molecular-clock/THEORY.md), [ohta-1972-population-size-rate](../../theories/ohta-1972-population-size-rate/THEORY.md), [kimura-ohta-1971-polymorphism-phase](../../theories/kimura-ohta-1971-polymorphism-phase/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md).

## 6.1 Statement and history

### 6.1.1 Statement of the theory

Early protein comparisons in the 1960s, such as cytochrome c across species [1], suggested that amino acid differences between two species grow with time since divergence. In 1962, Zuckerkandl and Pauling compared haemoglobin chains and used a roughly constant rate of amino-acid change to estimate the age of the alpha- and beta-globin duplication [83]. In 1965 they set out the protein molecular-clock hypothesis. Many amino-acid replacements, they argued, leave structure and function largely unchanged and can accumulate with time [84]; molecules thus act as documents of evolutionary history for building a molecular phylogeny [2]. Fibrinopeptide sequences likewise showed that differences among mammals increase with taxonomic distance [123], while immunological distances placed a timescale on hominid evolution [122]. Fitch and Margoliash built phylogenetic trees from cytochrome c sequences, treating sequence difference directly as a record of divergence [136].

Kimura calculated that the mammalian rate of nucleotide substitution is so high that many mutations involved must be neutral, because the substitutional load of advantageous replacements would otherwise be intolerable [32]. In 1969 he restated the rate of molecular evolution in population-genetic terms: under neutrality the substitution rate equals the neutral mutation rate and is independent of population size [134]. Ohta and Kimura argued that uniform amino acid substitution rates across diverse lines fit the random fixation of neutral or very slightly deleterious mutations [3]. Strict neutrality supplies the clock's theoretical basis (Chapter 3). Under that regime, the substitution rate equals the neutral mutation rate per unit time. As dos Reis and colleagues summarised, the hypothesis states that the rate of molecular evolution stays constant through time and across species, allowing estimation of geological divergence ages [38]. Kumar and Hedges grouped divergence-time methods into four generations, spanning strict clocks in the 1960s–1980s to branch-specific rate variation [39].

### 6.1.2 History and key papers

Bromham and Penny summarised how neutrality explains rate constancy and listed the sources of rate variation predicted by theory [4]. Kumar traced four decades of the clock as both a tool for timescales and a null model for evolutionary and mutation rates [5]. Ho later reviewed how the clock moved from a strict-rate assumption to models permitting rate variation among lineages and timescales [129]. Early theoretical work linked molecular rates directly to neutral and nearly neutral evolution: Kimura examined the evolutionary rate at the molecular level [32], King and Jukes proposed non-Darwinian evolution [33], and Kimura and Ohta treated protein polymorphism as a phase of molecular evolution [35]. Ohta suggested that nearly neutral mutations with varying selection intensity substitute faster in smaller populations distributed over less varied environments [36], and analysed slightly deleterious mutant substitutions [37]. Empirical tests soon challenged strict constancy. Langley and Fitch examined the constancy of the rate of molecular evolution on a four-protein phylogeny and rejected a constant-rate Poisson model [34]. Gillespie and Langley then asked whether evolutionary rates genuinely vary, separating shifts in the mean rate from extra variance around a constant mean [135].

Under a strict Poisson clock, the index of dispersion R = Var / Mean of substitution counts along equal-length lineages equals 1. Real data rarely match that expectation. Values of R above 1 define an overdispersed clock (Figure 6.3). Gillespie argued that apparent clock constancy may be an artifact of slow evolution at individual amino acids, proposing that protein evolution is episodic, with brief bursts of rapid change separated by long slow intervals [85]. He later modelled the clock as a Poisson process with a randomly varying tick rate and concluded that natural selection in a changing environment can generate the same episodic pattern [86, 88]. After correcting for lineage effects, he estimated an average R of 7.75 for replacement substitutions and 3.3 for silent substitutions across 20 loci from three orders of mammals [87]. Takahata modelled an overdispersed clock in which the neutral mutation rate itself fluctuates [91], and Cutler reviewed stationary and nonstationary explanations of R > 1 [92]. Under the nearly neutral theory, Ohta examined the generation-time effect separately for synonymous and nonsynonymous substitutions [89, 90].

## 6.2 What the theory predicts

### 6.2.1 Linearity

For a given gene, the expected number of substitutions between two lineages grows linearly with divergence time, with variance following a Poisson process under the strictest model (Figure 6.2a). A constant-rate Poisson process yields R = 1. A strict clock fails in two distinct ways: mean rates can differ among lineages, or variance can exceed the mean even when the mean rate stays constant [92, 135]. Episodic bursts raise variance without requiring any lasting shift in the long-term mean [85, 86].

### 6.2.2 Generation time

When mutations arise mainly during germline DNA replication, lineages with shorter generation times should evolve faster per year, especially at synonymous sites [6]. Ohta predicted a stronger generation-time effect for synonymous than for nonsynonymous substitutions, because slightly deleterious amino-acid changes fix more readily in the smaller populations often accompanying long generations, partly offsetting lower mutation input per year [89, 90]. Metabolic models offer an alternative explanation. Gillooly and colleagues linked nucleotide substitution rates to body size and temperature via mass-specific metabolic energy [44]. Martin and Palumbi likewise found that animal mitochondrial DNA rates correlate with body size, metabolic rate and generation time [121].

![Figure 6.5](../figures/ch06/fig06_5_generation_time_vs_time_clock_plants.png)

**Figure 6.5. Generation-time versus absolute-time molecular clocks in plants.** Mutation accumulation over the same 100-year absolute timeline in three plant life histories. (a) An annual herb, with a generation time of about 1 year, completes about 100 sexual generations per century. Frequent germline DNA replication rounds per year let replication-driven mutations accumulate rapidly per year, giving a faster per-year substitution rate (a strong generation-time effect) [6, 16, 17]. (b) A long-lived tree, with a generation time of about 20–50 years, completes only about 2–5 sexual generations per century. Somatic mutations nevertheless accumulate in shoot meristems over absolute time, and branch somatic variants can pass to gametes and seeds, so the per-year rate is slower than in annuals but the per-generation mutation rate is higher [21, 24]. (c) A clonally propagated perennial, such as a grapevine (Vitis vinifera) clone, passes through no sexual generations, yet somatic mutations accumulate in heterozygosity over absolute time and produce intra-cultivar somatic variants such as berry-colour bud sports [27]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [6, 16, 17, 21, 24, 27].

### 6.2.3 Population size

Under the nearly neutral theory, slightly deleterious substitutions fix faster in small populations, making nonsynonymous rates depend on Ne more strongly than synonymous rates do [3]. Comparative data bear this out. Across 70 island–mainland comparisons, island lineages had significantly higher non-synonymous to synonymous substitution ratios, although overall rates did not differ significantly [46]. Bedford and colleagues found stronger overdispersion of protein clocks in mammals than in Drosophila or yeast, and on X-linked than on autosomal genes, linking both patterns to smaller effective population size [93].

### 6.2.4 Calibration

If the clock holds, one well-dated node fixes the rate and dates every other split. Calibration rarely works that cleanly. Parham and colleagues proposed best practices for justifying fossil calibrations [42], and Warnock and colleagues showed that Bayesian posterior dates are sensitive to calibration priors [43]. A fossil supplies a minimum age for a clade, not the exact date of the split, so calibrations must enter as bounds or probability distributions, never as fixed points [128, 112]. dos Reis and Yang showed that even with genome-scale data, posterior dates remain sensitive to the calibration prior and to the relaxed-clock model [110]. A rate measured over a few generations includes mutations that purifying selection will later remove, whereas a rate measured between species sits closer to the long-term substitution rate. The strict clock therefore predicts that a single rate transfers directly from pedigrees to deep phylogenies. Time-dependent rate estimates contradict that prediction: apparent rates fall as calibration age increases (Figure 6.4) [19, 49].

## 6.3 Evidence for

### 6.3.1 Approximate clocks are real

Divergence does grow with time across many genes and clades. That rough proportionality keeps the clock useful as a dating tool and a null model [4, 5]. Early haemoglobin, cytochrome c and fibrinopeptide comparisons already showed that sequence difference tracks divergence time within a given protein and taxonomic group [1, 83, 123].

### 6.3.2 Relaxed clocks work

Models that let rates evolve along a tree enable dating without equal-rate assumptions: a Bayesian model for the evolution of the rate itself [7], penalized likelihood smoothing of rates [8], relaxed phylogenetics that estimate trees and dates together under uncertain rates and calibrations [9], and Bayesian dating with multiple loci and soft fossil bounds [10]. Two main families emerged. Thorne, Kishino and Painter modelled the rate of evolution of the rate so nearby branches share correlated rates [7]; Kishino, Thorne and Bruno tested that autocorrelated approach [106], and Thorne and Kishino extended it to multiple loci [107]. Drummond and colleagues introduced uncorrelated relaxed clocks, including the uncorrelated lognormal model (UCLN), finding no significant rate autocorrelation across three large datasets [9]. Drummond and Suchard later proposed Bayesian random local clocks, assigning a shared rate to groups of branches instead of drawing every branch independently [109]. Rannala and Yang dated speciation times under an episodic clock [108]. Ho and Duchêne compared these methods and outlined how to choose among them [11]. Across three protein datasets, Lepage and colleagues found that autocorrelated CIR and lognormal models outperformed uncorrelated models [41]. Ho reviewed how tests of rate autocorrelation guide the choice between correlated and uncorrelated clocks [129].

### 6.3.3 Direct mutation rates

Mutation accumulation lines give per-generation rates directly. In *Arabidopsis thaliana*, five single-seed-descent lines kept for 30 generations gave 7 × 10⁻⁹ base substitutions per site per generation, mostly G:C to A:T transitions [12]; a second study after 25 generations gave 6.95 × 10⁻⁹, with mutations more frequent in transposable elements and centromeric regions [13]. Parent–offspring sequencing in *Arabidopsis*, rice and honey bee revealed an approximately 3.5-fold higher mutation rate in heterozygotes [52]. In *A. thaliana*, mutation frequency drops by half in gene bodies and by two-thirds in essential genes [54]. Parent–progeny sequencing of peach yielded 7.77 × 10⁻⁹ point mutations per base pair per generation in a low-heterozygosity cross, matching *Arabidopsis* closely; because peach generations are longer, its rate per unit time is lower [99].

### 6.3.4 Plant dating in practice

Plant phylogenies span clades from single genera to all angiosperms. Bayesian clock dating placed the crown of the *Ampelopsis* clade of Vitaceae at 41.2 Ma (95% HPD 23.4–61.0 Ma) [14], while whole plastomes resolved relationships within *Vitis* [15]. Using five markers across 87% of angiosperm families and 137 calibrations, Magallón and colleagues estimated an Early Cretaceous crown angiosperm age [82]. Smith, Beaulieu and Donoghue applied an uncorrelated relaxed clock to flowering plants and recovered an earlier origin than several strict-clock analyses [117]. Even so, Barba-Montoya and colleagues showed that the angiosperm timescale stays sensitive to how fossil calibrations are represented [118].

## 6.4 Evidence against, and difficulties

### 6.4.1 Lineage effects

Wu and Li found higher substitution rates in rodents than in humans, with a wider difference at synonymous than at nonsynonymous sites, pointing to shorter generation times as a simple explanation [6]. Ohta observed the same contrast in 17 mammalian genes: the generation-time effect was clearer for synonymous than for nonsynonymous substitutions, and the proportion of accepted amino-acid substitutions was roughly twice as large in the primate lineage as in the rodent lineage [89]. Expanding to 49 genes again supported a stronger generation-time effect at synonymous sites on average, while dispersion indices of both synonymous and nonsynonymous substitutions still exceeded the Poisson expectation [90]. Similar effects appear outside vertebrates. Across invertebrates, Thomas and colleagues found a generation-time effect on the rate of molecular evolution [120]. In mammals, Nabholz, Glémin and Galtier reported roughly two orders of magnitude of mitochondrial mutation-rate variation, partly explained by body mass, longevity and age of female sexual maturity [133].

### 6.4.2 Life history in plants

Across five large angiosperm clades, rates of molecular evolution stayed consistently lower in trees and shrubs than in related herbs, which also showed higher rate variance [16]. Single-locus comparisons confirm that divide. Gaut and colleagues found that palm sequences evolve more slowly than grass sequences at synonymous sites of the nuclear gene *Adh*, paralleling the slower plastid *rbcL* rate in palms: palms accumulated 2.61 × 10⁻⁹ substitutions per synonymous site per year, whereas grass *Adh* ran roughly 2.5-fold faster [94]. Andreasen and Baldwin found unequal rates between annual and perennial *Sidalcea* lineages [95]. Compiling 28 independently calibrated nuclear ribosomal ITS rates across angiosperms, Kay, Whittall and Hodges recorded rates from 0.38 × 10⁻⁹ to 8.34 × 10⁻⁹ substitutions per site per year, with herbaceous lineages averaging nearly twice the rate of woody plants [96]. Comparing *Arabidopsis*, *Medicago*, grapevine and *Populus*, Yue and colleagues found higher rates in the two annuals across most nuclear and chloroplast genes at both synonymous and nonsynonymous sites [97]. At broader scales, De La Torre and colleagues reported slower molecular evolution in gymnosperms than in flowering plants [119], while Gaut and colleagues summarised rate variation among sites, genes and plant lineages, with perennials evolving more slowly than annuals [17]. Lanfear and colleagues described methods for measuring rates and their trait correlates [18], showing across 138 flowering-plant families that plant height accounts for about one-fifth of among-lineage rate variation and proposing the rate of mitosis hypothesis [48].

### 6.4.3 Time-dependency

Ho and colleagues found that rates estimated over short timescales exceed long-term rates, making cross-timescale extrapolation invalid for studies of populations, domestication and conservation [19]. In avian and primate mitochondrial data, rates dropped from a high short-term value to a lower long-term level largely within 1–2 million years, a decline attributed mainly to purifying selection [19]. Later work corroborated time dependency in molecular rate estimates [101], and rates inferred from ancient DNA sequences likewise stood above long-term phylogenetic levels [102]. Reviews summarised time-dependent rates across animals, bacteria and viruses [49, 50], and a meta-analysis of 239 metazoan mitochondrial rate estimates showed that the negative rate–age relationship persists over wide time frames [51]. Viruses show the same decay. Time-dependent bias hinders estimates of viral evolutionary dynamics [103]; Aiewsakun and Katzourakis documented the rate decline across viral groups [104]; and Ghafari and colleagues explained a power-law decay with slope −0.65 via the successive saturation of sites evolving at different rates [105]. As Ho and Larson summarised, a clock calibrated on one timescale cannot be moved unchanged to another [100].

### 6.4.4 Calibration conflicts

Scally and Durbin discussed how a lower-than-expected human mutation rate from direct estimates shifts the timescale of human evolution [20]. Pedigree or mutation-accumulation rates and phylogenetic rates measure different quantities. In fossil dating, Warnock and colleagues showed that a posteriori cross-validation can select erroneous calibrations and that effective time priors change when calibrations are combined [43]. Ho and Phillips demonstrated that calibration uncertainty must be represented explicitly in the analysis, not collapsed to a single date [113]. Prior shape changes results directly: Warnock, Yang and Donoghue found that calibration distribution shape alters posterior dates [114], Inoue, Donoghue and Yang showed that hard bounds, soft bounds and truncated distributions yield distinct posterior times from the same fossils [112], and Barba-Montoya, dos Reis and Yang compared strategies for turning fossil calibrations into time priors [115]. In primates, dos Reis and colleagues found that both relaxed-clock choice and calibration strategy move divergence dates [116]. Even genome-scale data leave a floor of dating uncertainty set by calibrations and rate models, as shown by dos Reis, Thawornwattana and colleagues [111]. Generation-time assumptions shift ages too: Langergraber and colleagues found longer generation times in wild chimpanzees and gorillas than those commonly used in molecular dating, pushing great-ape and human divergences earlier [132].

### 6.4.5 Strict clock rejected in practice

Drummond and colleagues described the strict clock and the clock-free unrooted tree as two biologically unrealistic extremes, with real evolution in between [9]. Earlier, Langley and Fitch had already examined the constancy of the rate of molecular evolution [34]. Overdispersion persists after lineage effects are accounted for [87], and its magnitude differs among yeast, Drosophila and mammals [93]. Strict clocks fail on such data. Assuming one still understates uncertainty even when the mean rate stays useful.

## 6.5 Status and reasoning

### 6.5.1 Status label and its reasons

**Partly verified.** Divergence accumulates with time, and relaxed-clock dating works reliably when calibrations are solid [9, 10, 11]. The strict clock fails. Rates vary with lineage, life history and timescale [6, 16, 19], and substitution counts often exceed Poisson variance [34, 87, 93]. In plants it remains unresolved whether mutations track generations, cell divisions or absolute time; recent tree data point in different directions (Section 6.6). Any per-year rate borrowed from another species should therefore be stated explicitly as an assumption.

### 6.5.2 What would change the verdict

Moving the verdict from Partly verified to Rejected would require showing that molecular divergence has no relationship with time within a gene and clade even after correcting for mutational saturation (Section 6.7.4). A verified strict universal clock is already ruled out. Documented rate variation across lineages, life histories and timescales excludes it [6, 16, 19, 60]. Confidence in relaxed-clock dating would instead grow if third- and fourth-generation methods are tested and shown to be robust to prior misspecification on large phylogenies [39], if fossil calibrations are justified a priori and implemented faithfully [42, 43], and if dating models incorporate sex-specific life histories and mutation-spectrum shifts [45, 63]. Dates also become more secure when the rate applied to a node is measured on the same timescale as that node [19, 49, 100].

## 6.6 Plants, crops and grapevine

### 6.6.1 Long-lived trees

A 234-year-old oak carried only a few fixed somatic single-nucleotide variants whose order could be traced along nested branches, implying strong protection of shoot meristem stem cells [21]. In a *Populus trichocarpa* tree with two stems evolving independently for 330 years, per-year somatic mutation and epimutation rates stayed below those of annuals [22]. A *Eucalyptus* tree 100 times larger than *Arabidopsis* showed a per-generation mutation rate only ten times greater [23]. Developmental sequestration offers part of the explanation. Axillary meristems are set aside early after just 7–9 cell divisions [77]. Across 20 old-growth Sitka spruce (*Picea sitchensis*) trees, the within-generation somatic rate reached 2.7 × 10⁻⁸ per base pair while the per-year rate stayed low [78]. In peach, a per-generation mutation rate similar to *Arabidopsis* implies a lower yearly rate because generation times are longer [99].

### 6.6.2 Time or growth?

In two *Shorea* species, the somatic mutation rate per metre of growth was 3.7-fold higher in the slower-growing tree, yielding the same per-year rate; the authors concluded that somatic mutations accumulate with absolute time [24]. Integrating tree studies, Johannes found that the per-year rate scales inversely with generation time (μY ∝ G⁻¹), matching the mammalian power law [25]. These findings do not strictly conflict. One compares growth rates and the other generation times, yet they imply distinct per-year clocks (Figure 6.2b). In *Arabidopsis*, Watson and colleagues found that germline DNA replication counts and transmitted somatic mutations are nearly independent of vegetative life span [98]. That result supports a per-generation germline clock in this annual plant without settling whether long-lived trees follow years, generations or cell divisions.

### 6.6.3 Inside one plant

Mutation rates also vary across tissues within a single plant. Sequencing 754 genomes from tissues of eight species, Wang and colleagues found slower mutation accumulation per unit time in shoot apical meristems than in roots of perennials, a contrast absent in annuals (Figure 6.1) [26]. Schoen and Schultz noted that somatic mutation accumulation depends on intraorganismal selection, cell-division number and shoot apical meristem structure [79].

### 6.6.4 Grapevine clones

Clones accumulate somatic mutations during centuries of propagation. In Chardonnay, 1,620 markers distinguished 15 clones [27]; in 15 Zinfandel clones, somatic mutations accrued in individual clones and subsets of clones [28]; and in 23 Pinot noir clones, somatic variation (67,277 SNPs and 4,037 structural variants) was dominated by rare variants depleted from coding regions, with about 12% of the genome lying in long runs of homozygosity [29]. Carrier and colleagues found that transposable elements are a major cause of somatic polymorphism in *Vitis vinifera* [131]. Zhou and colleagues found strong purifying selection against structural variants in grapevine, yet structural variants still accrue as recessive heterozygotes in clonal lineages [81]. These variants measure clonal time, not sexual generations. Yue and colleagues included grapevine among perennial models whose nuclear and chloroplast rates fell below those of the annual models *Arabidopsis* and *Medicago* [97].

### 6.6.5 Dating domestication

Grape domestication dates [30, 31] depend directly on the chosen per-generation mutation rate and generation time. Parameter choice strongly affects the result. Pairing an annual per-generation rate with a short generation time can yield dates far from those obtained with tree-like values, so both must be reported alongside their effects. Myles and colleagues described grape genetic structure and domestication history from a large genotyping panel [130]. Domestication history itself remains disputed: 204 *Vitis vinifera* genomes supported a single Western Asian domestication with European wild introgression [80], whereas 3,525 accessions supported dual domestications about 11,000 years ago [31].

## 6.7 How to test it with public data

### 6.7.1 Data

Two types of public data support testing. Dating relies on coding sequences or plastomes from a group with fossil calibrations; rate tests use published mutation-accumulation or somatic mutation data [12, 13, 22].

### 6.7.2 Tools

Standard software spans Bayesian and likelihood approaches. Common tools include BEAST-type relaxed clocks [9, 124], BEAST 2 [125], MCMCTree in PAML [10, 126], and penalized likelihood packages (r8s, treePL) [8, 127].

### 6.7.3 Analysis

The analysis proceeds in four steps. (1) Fit strict and relaxed clocks and compare them by marginal likelihood. (2) Check rate against life history (herb versus woody) [16]. (3) Run dating with and without each calibration to locate conflicts. (4) For population-level dating, show how dates change across plausible mutation rates and generation times. Three accompanying scripts generate the simulation figures: [`scripts/ch06_molecular_clock_figures.py`](../scripts/ch06_molecular_clock_figures.py) simulates strict and relaxed clocks (Figure 6.2), [`scripts/fig06_3_overdispersed_clock.py`](../scripts/fig06_3_overdispersed_clock.py) compares a Poisson clock with an overdispersed clock (Figure 6.3), and [`scripts/fig06_4_time_dependent_rates.py`](../scripts/fig06_4_time_dependent_rates.py) illustrates time-dependent rates and the dating error from using a rate on the wrong timescale (Figure 6.4).

### 6.7.4 What would break the theory

Falsification has a direct criterion. Finding no relationship between divergence and time within a gene and clade, after saturation is corrected, would break the theory.

## 6.8 Recent discoveries, 2015–2026

### 6.8.1 Direct germline mutation rates and parental-age effects

In 2012, sequencing 78 Icelandic trios estimated a human de novo mutation rate of 1.20 × 10⁻⁸ per nucleotide per generation at an average father’s age of 29.7 years, with paternal age adding about two mutations per year [56]. In 2017, 1,548 Icelandic trios (108,778 de novo mutations) refined those parental effects: maternal mutations increase by 0.37 per year (95% CI 0.32–0.43), one-quarter of the 1.51 per year from fathers (95% CI 1.45–1.57), alongside maternal age-related shifts in CpG>TpG (−0.26% per year) and C>G (+0.33% per year) mutations [57]. Pure replication models soon came under pressure. Gao and colleagues showed that human male mutation bias is not driven by spermatogenesis, found evidence for non-replicative mutations, and uncovered a potential maternal-age effect on early embryonic mutations [58].

In olive baboons (*Papio anubis*), Wu and colleagues estimated 0.57 × 10⁻⁸ mutations per base pair per generation with an approximately 4:1 male bias, casting doubt on cell-division tracking [59]. In owl monkeys (*Aotus nancymaae*), Thomas and colleagues estimated 0.81 × 10⁻⁸ per site per generation and showed that a reproductive-longevity model predicts primate rates [61]. Besenbacher and colleagues estimated yearly rates in chimpanzees, gorillas and orangutans 1.48 ± 0.08 times above the human trio-based yearly rate of about 0.43 × 10⁻⁹, pointing to a recent human slowdown [62]. Across 10 primate genomes, Moorjani and colleagues found that CpG transitions behave more clocklike than other substitutions [63]. Broader vertebrate sampling revealed wide rate variation. Across 68 vertebrate species (151 trios), Bergeron and colleagues reported 40-fold per-generation rate variation, male-biased rates in mammals and birds but not reptiles and fishes, and lower rates with higher long-term effective population sizes, supporting the drift-barrier hypothesis [60].

### 6.8.2 Mutational signatures as a record of mutagenic processes

In 2013, analysis of 4,938,362 somatic mutations from 7,042 human cancers extracted more than 20 mutational signatures [65]. In 2020, Alexandrov and colleagues analysed 84,729,690 somatic mutations from 4,645 whole-genome and 19,184 exome cancer sequences, identifying 49 single-base-substitution, 11 doublet-base-substitution, 4 clustered-base-substitution and 17 small insertion-and-deletion signatures linked to exposures and DNA-maintenance defects, though many causes remain unknown [64]. Single-molecule sequencing soon reached normal tissues. Using nanorate sequencing (NanoSeq, fewer than five errors per billion base pairs), Abascal and colleagues showed that differentiated blood and colon cells match their stem cells in mutation load and signatures, while post-mitotic neurons accumulate somatic mutations at a constant rate without cell division [66].

Across 29 human somatic and germline cell types, Moore and colleagues found that SBS1 and SBS5/40 accounted for most acquired mutations in most cell types, with spermatogonia showing the lowest rate [67]. Comparative crypt data revealed strong lifespan scaling. Across 16 mammalian species (208 intestinal crypts), Cagan and colleagues identified endogenous processes including 5-methylcytosine deamination and oxidative damage, a strong inverse relationship between yearly somatic rate and lifespan, and an end-of-lifespan burden varying only by a factor of about 3 despite roughly 30-fold lifespan and 40,000-fold body-mass variation [68]. In the human germline, Seplyarskiy and colleagues identified nine mutational components from population data and proposed mechanisms for seven [69]. In *Arabidopsis thaliana*, Monroe and colleagues demonstrated that epigenomic and physical features explain over 90% of variance in mutation bias surrounding genes [54].

### 6.8.3 Tip-dating with ancient genomes and calibrated clocks

Molecular dating historically assigned fossil or biogeographical calibrations to internal nodes; tip-dating instead associates sampling dates directly with terminal sequences [70]. Ancient DNA greatly widened this approach. Rieux and Balloux reviewed how ancient DNA extended tip-calibrated phylogenies from viruses and bacteria to humans, extinct megafauna and microorganisms with scarce fossil records, enabling inference of divergence times, substitution rates, demography and mutation ages [70]. Because sampling spans are not always sufficient, Duchêne and colleagues evaluated the date-randomisation test on simulated virus data and cereal yellow dwarf virus, finding that non-overlapping 95% credible intervals between true and randomised dates reduce false detection of temporal signal, while non-uniform sampling requires a modified randomisation scheme [71].

Ancient genomes also track allele-frequency trajectories and population history over calibrated historical intervals. Mathieson and colleagues analysed 230 ancient West Eurasians (6500–300 BC), identifying Anatolian Neolithic farmers as the source of Europe’s first farmers and detecting selection at diet, pigmentation, immunity and height loci [72]. Skoglund and Mathieson reviewed how prehistoric modern human genomes improved resolution of the out-of-Africa expansion, agricultural expansions and selection, while noting that much remains unknown for Asia and Africa [73]. Domesticated species now supply comparable time series. In horses, Fages and colleagues assembled 149 ancient animals (129 genomes at ≥1-fold coverage), identifying two extinct early lineages in Iberia and Siberia and showing that elite-racing alleles including at *MSTN* rose within the last millennium [74]. In crops, Ramos-Madrigal and colleagues sequenced a 5,310-year-old maize cob from Mexico’s Tehuacan Valley, finding it genetically closer to modern maize than teosinte yet retaining ancestral alleles at many domestication loci [75].

## 6.9 Common mistakes

1. Using a single per-year rate for annuals, trees and clonal crops alike.
2. Taking a rate from deep phylogenetic calibration and applying it to population splits within thousands of years, or the reverse [19].
3. Reporting a date without its interval and without stating the assumed rate and generation time.
4. Treating clonal somatic variants as population polymorphisms.
5. Selecting fossil calibrations solely by a posteriori cross-validation without a priori evaluation of the intrinsic palaeontological, stratigraphic, geochronological and phylogenetic evidence [43].
6. Treating a Poisson clock as adequate after a relative-rate test, when the same data can still be overdispersed even if mean rates are similar [92, 135].

## 6.10 Open questions

### 6.10.1 Do plant mutations accumulate with cell divisions, years or generations, and does the answer differ between meristem types?

Empirical tree studies point to different scaling relationships. In *Shorea laevis* and *S. leprosula*, the somatic mutation rate per metre of growth was 3.7-fold higher in the slower-growing species, giving a constant rate per year [24], whereas a tree synthesis found that yearly rate scales inversely with generation time (μY ∝ G⁻¹) [25]. Several lines of evidence point to developmental protection: low fixed counts in oak [21], low per-year rates in *Populus* [22], a per-generation rate in *Eucalyptus* only ten times that of *Arabidopsis* despite a 100-fold larger size [23], axillary meristems set aside after 7–9 cell divisions [77], and slower accumulation in shoot apical meristems than in roots of perennials [26]. Sitka spruce stands apart, showing a per-generation somatic rate of 2.7 × 10⁻⁸ per base pair [78]. In *Arabidopsis*, germline replications and transmitted somatic mutations are nearly independent of vegetative life span [98]. Joint measurements in trees remain missing. None of the studies cited here pairs measurements of age, growth, cell-division counts and mutation accumulation across meristem types and species.

### 6.10.2 How should somatic mutations in clonal crops enter a population-level clock?

Clonally propagated crops accumulate somatic SNPs, structural variants and methylation polymorphisms during vegetative propagation, as documented in Chardonnay [27], Zinfandel [28] and Pinot noir [29], while clonal propagation shelters deleterious recessive mutations and structural variants in heterozygous states [30, 81]. Transposable elements are a major cause of somatic polymorphism in grapevine [131]. These variants track clonal time, not sexual generations. Applying a sexual-generation clock to them can therefore distort demographic and domestication estimates (Subsection 6.6.5). Schoen and Schultz noted that the total rate of somatic mutation, the distribution of selective effects and fates in the plant body, and germline sheltering remain poorly understood [79]. Incorporating somatic mutations into population-level clocks will require both formal theoretical models and empirical estimates of how far the germline is sheltered from somatic variation [79].

### 6.10.3 How large is the time-dependency effect for nuclear genomes of plants?

Apparent rates sit higher over short timescales than over deep calibrations. Such time-dependent rate estimates are documented in animals, bacteria and viruses [19, 49, 50], and a meta-analysis of 239 metazoan mitochondrial rate estimates showed that the negative relationship with calibration age persists across wide time frames [51]. In plants, direct nuclear mutation rates from *Arabidopsis thaliana* mutation-accumulation lines (7 × 10⁻⁹ per site per generation after 30 generations [12]; 6.95 × 10⁻⁹ after 25 generations [13]) and herbarium time series of the colonising lineage HPG1 [53] provide short-term nuclear benchmarks. Within life-history categories, Kay, Whittall and Hodges found that both the magnitude and the variance of angiosperm ITS rates tend to decrease with calibration age [96]. None of the sources cited here quantifies a nuclear rate-decay curve across intermediate timescales in plants; doing so requires time-structured nuclear datasets spanning centuries to millions of years in annual and perennial plant lineages.

### 6.10.4 Why do pedigree-based and phylogenetic substitution rates differ, and for how long?

Human pedigree sequencing yielded a yearly mutation rate of about 0.43 × 10⁻⁹, roughly half the indirect phylogenetic estimate of about 1 × 10⁻⁹ per year [20, 62]. Baboon pedigree rates (0.57 × 10⁻⁸ per base pair per generation) imply an ape–Old World monkey split of 65 million years, too old for the fossil record [59]. Several explanations compete. Candidates include a recent human slowdown supported by 1.48 ± 0.08-fold higher yearly rates in other great apes [62], sex-specific life histories [45], reproductive longevity [61], drift-barrier evolution [55, 60], non-clocklike mutation-spectrum shifts outside CpG transitions [63], and time-dependent purifying selection and calibration error [19, 49, 50]. Separating their relative roles and duration will depend on pedigree rates, life-history data and mutation spectra gathered across deeper phylogenetic spans [60, 62, 63].

### 6.10.5 How do generation time and age effects work in long-lived plants?

Flowering-plant phylogenies show lower rates in trees and shrubs than in herbs [16] and in perennials than in annuals [17], with plant height explaining about one-fifth of rate variation across 138 families [48]. Tree data pull in different directions. Somatic mutations accumulate and transmit in oak [76], axillary meristems undergo 7–9 cell divisions [77], Sitka spruce shows a high per-generation yet low per-year somatic rate [78], *Shorea* shows a constant per-year rate [24], and a tree synthesis reported μY ∝ G⁻¹ [25]. Unlike mammals, where somatic rates scale inversely with lifespan across 16 species [68], the studies cited here do not yet separate the relative roles of age, generation time and meristem quiescence in long-lived plants. Resolving them calls for comparative somatic and germline rate estimates across trees with known ages, generation times and branching architectures.

### 6.10.6 What is the somatic mutation rate along a clonally propagated grapevine lineage?

Grapevine clone sequencing has documented substantial somatic diversity: 1,620 markers distinguishing 15 Chardonnay clones [27], intergenic and intronic somatic mutations across 15 Zinfandel clones [28], and 67,277 SNPs, 4,037 structural variants and abundant methylation polymorphisms across 23 Pinot noir clones [29], alongside recessive structural variants accruing in clonal lineages [81] and transposable-element polymorphism among clones [131]. Absolute yearly rates remain unmeasured. Translating clone variant counts into a per-year or per-propagation-cycle rate requires dated clonal pedigrees, and none of the grapevine studies cited here reports an absolute per-year somatic mutation rate [27, 28, 29, 80, 81]. As Schoen and Schultz noted for plants generally, somatic mutation rates and fates remain poorly understood [79]. Measuring that rate will require sequencing historically dated grapevine clonal lineages with known propagation histories.

## Figures

![Figure 6.1](../figures/ch06/published/wang2019_fig1.png)

**Figure 6.1.** Pattern of somatic mutations in the branch leaves and roots of a peach tree. (A) Somatic mutations identified in leaves; each mutation is a number, the first ontogenetic presence is shaded in yellow, and lightning symbols mark the putative position of shared mutations. (B) Somatic mutations identified in roots. (C) Ontogenetic trees built from all mutations in branches (green) and roots (blue). Reproduced unchanged from Wang L, Ji Y, Hu Y, et al. (2019) The architecture of intra-organism mutation rate variation in plants. *PLoS Biology* 17:e3000191, Figure 1. https://doi.org/10.1371/journal.pbio.3000191. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 6.2](../figures/ch06/fig06_2_clock_models.png)

**Figure 6.2.** (a) Pairwise distance against divergence time for 150 simulated lineage pairs under a strict clock (Poisson variation only) and a relaxed clock (lognormal lineage rates, σ = 0.5). (b) Per-year mutation rate against generation time under three models: mutations track generations (slope −1), track years (flat), or partial compensation; illustration with a reference rate of 7 × 10⁻⁹ per site per generation. Made with [`scripts/ch06_molecular_clock_figures.py`](../scripts/ch06_molecular_clock_figures.py).

![Figure 6.3](../figures/ch06/fig06_3_overdispersed_clock.png)

**Figure 6.3.** Poisson and overdispersed clocks on equal-length lineages. (a) Substitution counts on 48 simulated lineages. The Poisson clock draws each count from a Poisson distribution with mean 12. The overdispersed clock first draws a gamma rate multiplier with mean 1 and shape 2, then a Poisson count. The dashed line marks the mean of 12. (b) Index of dispersion R = Var / Mean for the same two simulations. The dashed line marks the Poisson expectation R = 1. In this run R = 0.85 for the Poisson clock and R = 7.62 for the overdispersed clock. The figure is a simulation, not a replot of published counts. Published values of R greater than 1 are reported by Gillespie [87] and by Bedford, Wapinski and Hartl [93]. Made with [`scripts/fig06_3_overdispersed_clock.py`](../scripts/fig06_3_overdispersed_clock.py), seed 20261126.

![Figure 6.4](../figures/ch06/fig06_4_time_dependent_rates.png)

**Figure 6.4.** Time-dependent molecular rates. (a) Schematic decline of an apparent rate with calibration age, rate(t) = 1 + 7 exp(−t / 1.2), in arbitrary units. The dashed line marks the long-term rate. The curve illustrates the decline from a high short-term rate to a lower long-term rate described by Ho and colleagues [19, 49]; it is not fitted to their data. (b) Dating error from using a rate on the wrong timescale. A long-term rate applied to a recent split overestimates the age, and a short-term rate applied to a deep split underestimates the age. The ages are schematic. Made with [`scripts/fig06_4_time_dependent_rates.py`](../scripts/fig06_4_time_dependent_rates.py).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 6.6](../figures/external/P_linus_pauling_1962.jpg)

**Figure 6.6.** Linus Pauling. With Zuckerkandl, he proposed the molecular clock concept. Nobel Foundation portrait. Source: Wikimedia Commons. Licence: Public domain.

![Figure 6.7](../figures/external/beastx2025_fig1_phylodynamic.png)

**Figure 6.7.** Example phylodynamic analysis with BEAST X, using time-calibrated genealogies to infer evolutionary rates and population history. Reproduced from Baele G, Ji X, Hassler GW, et al. (2025) BEAST X for Bayesian phylogenetic, phylogeographic and phylodynamic inference. *Nature Methods* 22:1653–1656, Fig. 1. https://doi.org/10.1038/s41592-025-02751-x. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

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
[83] Zuckerkandl E, Pauling L (1962) Molecular disease, evolution, and genic heterogeneity. In: Kasha M, Pullman B (eds) Horizons in Biochemistry. Academic Press, New York, pp 189-225.
[84] Zuckerkandl E, Pauling L (1965) Evolutionary divergence and convergence in proteins. In: Bryson V, Vogel HJ (eds) Evolving Genes and Proteins. Academic Press, New York, pp 97-166. https://doi.org/10.1016/B978-1-4832-2734-4.50017-6
[85] Gillespie JH (1984) The molecular clock may be an episodic clock. *Proceedings of the National Academy of Sciences* 81:8009-8013. https://doi.org/10.1073/pnas.81.24.8009
[86] Gillespie JH (1986) Natural selection and the molecular clock. *Molecular Biology and Evolution* 3:138-155. https://doi.org/10.1093/oxfordjournals.molbev.a040382
[87] Gillespie JH (1989) Lineage effects and the index of dispersion of molecular evolution. *Molecular Biology and Evolution* 6:636-647. https://doi.org/10.1093/oxfordjournals.molbev.a040576
[88] Gillespie JH (1991) The Causes of Molecular Evolution. Oxford University Press, New York.
[89] Ohta T (1993) An examination of the generation-time effect on molecular evolution. *Proceedings of the National Academy of Sciences* 90:10676-10680. https://doi.org/10.1073/pnas.90.22.10676
[90] Ohta T (1995) Synonymous and nonsynonymous substitutions in mammalian genes and the nearly neutral theory. *Journal of Molecular Evolution* 40:56-63. https://doi.org/10.1007/BF00166595
[91] Takahata N (1987) On the overdispersed molecular clock. *Genetics* 116:169-179. https://doi.org/10.1093/genetics/116.1.169
[92] Cutler DJ (2000) Understanding the overdispersed molecular clock. *Genetics* 154:1403-1417. https://doi.org/10.1093/genetics/154.3.1403
[93] Bedford T, Wapinski I, Hartl DL (2008) Overdispersion of the molecular clock varies between yeast, Drosophila and mammals. *Genetics* 179:977-984. https://doi.org/10.1534/genetics.108.089185
[94] Gaut BS, Morton BR, McCaig BC, et al. (1996) Substitution rate comparisons between grasses and palms: synonymous rate differences at the nuclear gene Adh parallel rate differences at the plastid gene rbcL. *Proceedings of the National Academy of Sciences* 93:10274-10279. https://doi.org/10.1073/pnas.93.19.10274
[95] Andreasen K, Baldwin BG (2001) Unequal evolutionary rates between annual and perennial lineages of checker mallows (Sidalcea, Malvaceae): evidence from 18S-26S rDNA internal and external transcribed spacers. *Molecular Biology and Evolution* 18:936-944. https://doi.org/10.1093/oxfordjournals.molbev.a003894
[96] Kay KM, Whittall JB, Hodges SA (2006) A survey of nuclear ribosomal internal transcribed spacer substitution rates across angiosperms: an approximate molecular clock with life history effects. *BMC Evolutionary Biology* 6:36. https://doi.org/10.1186/1471-2148-6-36
[97] Yue JX, Li J, Wang D, et al. (2010) Genome-wide investigation reveals high evolutionary rates in annual model plants. *BMC Plant Biology* 10:242. https://doi.org/10.1186/1471-2229-10-242
[98] Watson JM, Platzer A, Kazda A, et al. (2016) Germline replications and somatic mutation accumulation are independent of vegetative life span in Arabidopsis. *Proceedings of the National Academy of Sciences* 113:12226-12231. https://doi.org/10.1073/pnas.1609686113
[99] Xie Z, Wang L, Wang L, et al. (2016) Mutation rate analysis via parent-progeny sequencing of the perennial peach. I. A low rate in woody perennials and a higher mutagenicity in hybrids. *Proceedings of the Royal Society B: Biological Sciences* 283:20161016. https://doi.org/10.1098/rspb.2016.1016
[100] Ho SYW, Larson G (2006) Molecular clocks: when times are a-changin'. *Trends in Genetics* 22:79-83. https://doi.org/10.1016/j.tig.2005.11.006
[101] Ho SYW, Shapiro B, Phillips MJ, et al. (2007) Evidence for time dependency of molecular rate estimates. *Systematic Biology* 56:515-522. https://doi.org/10.1080/10635150701435401
[102] Ho SYW, Kolokotronis SO, Allaby RG (2007) Elevated substitution rates estimated from ancient DNA sequences. *Biology Letters* 3:702-705. https://doi.org/10.1098/rsbl.2007.0377
[103] Duchêne S, Holmes EC, Ho SYW (2014) Analyses of evolutionary dynamics in viruses are hindered by a time-dependent bias in rate estimates. *Proceedings of the Royal Society B: Biological Sciences* 281:20140732. https://doi.org/10.1098/rspb.2014.0732
[104] Aiewsakun P, Katzourakis A (2016) Time-dependent rate phenomenon in viruses. *Journal of Virology* 90:7184-7195. https://doi.org/10.1128/JVI.00593-16
[105] Ghafari M, Simmonds P, Pybus OG, et al. (2021) A mechanistic evolutionary model explains the time-dependent pattern of substitution rates in viruses. *Current Biology* 31:4689-4696.e5. https://doi.org/10.1016/j.cub.2021.08.020
[106] Kishino H, Thorne JL, Bruno WJ (2001) Performance of a divergence time estimation method under a probabilistic model of rate evolution. *Molecular Biology and Evolution* 18:352-361. https://doi.org/10.1093/oxfordjournals.molbev.a003811
[107] Thorne JL, Kishino H (2002) Divergence time and evolutionary rate estimation with multilocus data. *Systematic Biology* 51:689-702. https://doi.org/10.1080/10635150290102456
[108] Rannala B, Yang Z (2007) Inferring speciation times under an episodic molecular clock. *Systematic Biology* 56:453-466. https://doi.org/10.1080/10635150701420643
[109] Drummond AJ, Suchard MA (2010) Bayesian random local clocks, or one rate to rule them all. *BMC Biology* 8:114. https://doi.org/10.1186/1741-7007-8-114
[110] dos Reis M, Yang Z (2013) The unbearable uncertainty of Bayesian divergence time estimation. *Journal of Systematics and Evolution* 51:30-43. https://doi.org/10.1111/j.1759-6831.2012.00236.x
[111] dos Reis M, Thawornwattana Y, Angelis K, et al. (2015) Uncertainty in the timing of origin of animals and the limits of precision in molecular timescales. *Current Biology* 25:2939-2950. https://doi.org/10.1016/j.cub.2015.09.066
[112] Inoue J, Donoghue PCJ, Yang Z (2010) The impact of the representation of fossil calibrations on Bayesian estimation of species divergence times. *Systematic Biology* 59:74-89. https://doi.org/10.1093/sysbio/syp078
[113] Ho SYW, Phillips MJ (2009) Accounting for calibration uncertainty in phylogenetic estimation of evolutionary divergence times. *Systematic Biology* 58:367-380. https://doi.org/10.1093/sysbio/syp035
[114] Warnock RCM, Yang Z, Donoghue PCJ (2012) Exploring uncertainty in the calibration of the molecular clock. *Biology Letters* 8:156-159. https://doi.org/10.1098/rsbl.2011.0710
[115] Barba-Montoya J, dos Reis M, Yang Z (2017) Comparison of different strategies for using fossil calibrations to generate the time prior in Bayesian molecular clock dating. *Molecular Phylogenetics and Evolution* 114:386-400. https://doi.org/10.1016/j.ympev.2017.07.005
[116] dos Reis M, Gunnell GF, Barba-Montoya J, et al. (2018) Using phylogenomic data to explore the effects of relaxed clocks and calibration strategies on divergence time estimation: primates as a test case. *Systematic Biology* 67:594-615. https://doi.org/10.1093/sysbio/syy001
[117] Smith SA, Beaulieu JM, Donoghue MJ (2010) An uncorrelated relaxed-clock analysis suggests an earlier origin for flowering plants. *Proceedings of the National Academy of Sciences* 107:5897-5902. https://doi.org/10.1073/pnas.1001225107
[118] Barba-Montoya J, dos Reis M, Schneider H, et al. (2018) Constraining uncertainty in the timescale of angiosperm evolution and the veracity of a Cretaceous Terrestrial Revolution. *New Phytologist* 218:819-834. https://doi.org/10.1111/nph.15011
[119] De La Torre AR, Li Z, Van de Peer Y, et al. (2017) Contrasting rates of molecular evolution and patterns of selection among gymnosperms and flowering plants. *Molecular Biology and Evolution* 34:1363-1377. https://doi.org/10.1093/molbev/msx069
[120] Thomas JA, Welch JJ, Lanfear R, et al. (2010) A generation time effect on the rate of molecular evolution in invertebrates. *Molecular Biology and Evolution* 27:1173-1180. https://doi.org/10.1093/molbev/msq009
[121] Martin AP, Palumbi SR (1993) Body size, metabolic rate, generation time, and the molecular clock. *Proceedings of the National Academy of Sciences* 90:4087-4091. https://doi.org/10.1073/pnas.90.9.4087
[122] Sarich VM, Wilson AC (1967) Immunological time scale for hominid evolution. *Science* 158:1200-1203. https://doi.org/10.1126/science.158.3805.1200
[123] Doolittle RF, Blombäck B (1964) Amino-acid sequence investigations of fibrinopeptides from various mammals: evolutionary implications. *Nature* 202:147-152. https://doi.org/10.1038/202147a0
[124] Drummond AJ, Rambaut A (2007) BEAST: Bayesian evolutionary analysis by sampling trees. *BMC Evolutionary Biology* 7:214. https://doi.org/10.1186/1471-2148-7-214
[125] Bouckaert R, Heled J, Kühnert D, et al. (2014) BEAST 2: a software platform for Bayesian evolutionary analysis. *PLoS Computational Biology* 10:e1003537. https://doi.org/10.1371/journal.pcbi.1003537
[126] Yang Z (2007) PAML 4: phylogenetic analysis by maximum likelihood. *Molecular Biology and Evolution* 24:1586-1591. https://doi.org/10.1093/molbev/msm088
[127] Smith SA, O'Meara BC (2012) treePL: divergence time estimation using penalized likelihood for large phylogenies. *Bioinformatics* 28:2689-2690. https://doi.org/10.1093/bioinformatics/bts492
[128] Donoghue PCJ, Benton MJ (2007) Rocks and clocks: calibrating the Tree of Life using fossils and molecules. *Trends in Ecology & Evolution* 22:424-431. https://doi.org/10.1016/j.tree.2007.05.005
[129] Ho SYW (2014) The changing face of the molecular evolutionary clock. *Trends in Ecology & Evolution* 29:496-503. https://doi.org/10.1016/j.tree.2014.07.004
[130] Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
[131] Carrier G, Le Cunff L, Dereeper A, et al. (2012) Transposable elements are a major cause of somatic polymorphism in Vitis vinifera L. *PLoS ONE* 7:e32973. https://doi.org/10.1371/journal.pone.0032973
[132] Langergraber KE, Prüfer K, Rowney C, et al. (2012) Generation times in wild chimpanzees and gorillas suggest earlier divergence times in great ape and human evolution. *Proceedings of the National Academy of Sciences* 109:15716-15721. https://doi.org/10.1073/pnas.1211740109
[133] Nabholz B, Glémin S, Galtier N (2008) Strong variations of mitochondrial mutation rate across mammals—the longevity hypothesis. *Molecular Biology and Evolution* 25:120-130. https://doi.org/10.1093/molbev/msm248
[134] Kimura M (1969) The rate of molecular evolution considered from the standpoint of population genetics. *Proceedings of the National Academy of Sciences* 63:1181-1188. https://doi.org/10.1073/pnas.63.4.1181
[135] Gillespie JH, Langley CH (1979) Are evolutionary rates really variable? *Journal of Molecular Evolution* 13:27-34. https://doi.org/10.1007/BF01732751
[136] Fitch WM, Margoliash E (1967) Construction of phylogenetic trees. *Science* 155:279-284. https://doi.org/10.1126/science.155.3760.279
