# Chapter 18. The drift-barrier and mutational-hazard hypotheses

**Status: Drift barrier to mutation-rate evolution Partly verified; mutational hazard as the main cause of genome architecture Contested.** Under the drift-barrier hypothesis, selection drives mutation rates downward until further gain becomes too slight to register against random genetic drift. Smaller effective population sizes (Ne) therefore yield higher mutation rates. Comparisons across microbes and vertebrates recover this negative scaling, though the relationship is noisy and depends on how Ne is estimated. The related mutational-hazard hypothesis treats extra DNA such as introns and intergenic sequence as a weak mutational liability that accumulates only where drift is strong. It accounts for several patterns, yet a phylogenetically corrected test found no support, and plant mitochondria contradict its simplest prediction.

Related notes in this repository: [drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md), [lynch-conery-2003-genome-complexity](../../theories/lynch-conery-2003-genome-complexity/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md), [mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md), [mutation-accumulation](../../theories/mutation-accumulation/THEORY.md), [mutational-hazard-hypothesis](../../theories/mutational-hazard-hypothesis/THEORY.md).

## 18.1 Statement and history

### 18.1.1 Statement of the theory

Lynch proposed that selection lowers mutation rates only to a floor set by random genetic drift, stopping short of physiological limits [5]. Antimutators face a clear threshold. An antimutator allele is favoured only while the genome-wide reduction in the deleterious mutation rate, ΔU, exceeds the power of drift: roughly 1/Ne in an asexual population, and roughly 1/(2 Ne s) in a freely recombining sexual population, where s denotes the heterozygous effect of a deleterious mutation (Figure 18.3a) [45]. Drawing on refined estimates from a tiny-genome bacterium and a large-genome unicellular eukaryote, Sung and colleagues concluded that mutation rates scale negatively with both Ne and coding DNA content, the target for harmful mutations (Figure 18.2) [6]. This framework also explains error-prone polymerases and argues against gene-by-gene selective fine-tuning of mutation rates [7].

Applying the same logic to genome structure yields the mutational-hazard hypothesis. Selection ceases to depress the mutation rate once clearing additional deleterious load produces an advantage too weak to overcome random genetic drift (Figure 18.2). Under this view, extra DNA imposes a mild mutational liability; if its cost scales simply with length, the span that reaches a diploid barrier of 1/(2 Ne) shrinks in larger populations (Figure 18.3b). Lynch extended the drift barrier to transcription and translation as well. Per nucleotide or codon, those error rates sit orders of magnitude above replication error rates, matching the expectation that transient mistakes experience weaker selection than permanent genomic alterations (Figure 18.4) [5]. Lynch and Hagner formulated a parallel drift-barrier model for intermolecular interactions, such as a transcription factor and its DNA binding sites, where mutation pressure toward reduced affinity opposes selection for tighter binding. Conditional on maintaining a critical level of molecular recognition, their theory indicates that most evolution at key binding-interface sites reflects random genetic drift, not adaptive fine-tuning [52].

### 18.1.2 History and key papers

Kimura asked how natural selection adjusts mutation rates. He weighed two possibilities: that the rate minimises the sum of mutational and substitutional load, or that only downward selection is effective, leaving present rates at the physical or physiological limit selection can reach [1]. Drake subsequently found that DNA-based microbes differing roughly 6,500-fold in genome size vary only about 2.5-fold in per-genome rate, near 0.0033 per replication, making the per-base-pair rate inversely proportional to genome size [2]. Higher eukaryotes experience 0.1-100 mutations per genome per sexual generation [3]. Sniegowski and colleagues argued that most mutations with effects are harmful, so selection for higher rates through beneficial mutations is unlikely to matter in sexual populations; the physiological cost of fidelity may set the rate instead [4].

Lynch and Conery turned this population-genetic lens onto genome architecture. They argued that the expansion of introns, mobile elements and duplicate genes from prokaryotes to multicellular eukaryotes proceeded passively after prolonged reductions in population size [8]. Every added feature of a eukaryotic gene, from an intron to a regulatory element, raises the chance of mutating to a defective allele; in low-Ne species, drift can overwhelm so slight a penalty [9, 10]. Organelles offered a complementary test. Because animal and plant organelles share comparable Ne, hazard strength tracks the mutation rate itself, implying that low-mutation organelle genomes should accumulate more non-coding DNA [11]. Lynch later broadened this argument to complexity in general [12, 13]. He laid out the cellular, developmental and population-genetic determinants of mutation-rate evolution in 2008, then derived explicit asexual and sexual drift bounds in 2011 [44, 45].

Critiques appeared quickly. Reviewing the 2003 genome-complexity paper, Charlesworth and Barton accepted a broad correlation between DNA content and Ne, but warned that silent-site diversity estimates Ne only under restrictive assumptions such as comparable mutation rates, and that the spread of a slightly deleterious mutation responds to Ne s in a nearly threshold-like way [47]. Daubin and Moran raised bacterial counterarguments: genome size spans at least an order of magnitude while non-coding DNA stays near 15%, polymorphism poorly tracks long-term bacterial Ne, and genome-wide Ka/Ks across 23 bacterial pairs bears no clear link to genome size [65]. Lynch and Conery responded that scarce mobile elements and limited duplicate-gene retention in prokaryotes remain compatible with efficient selection, while endosymbiont gene loss fits declining Ne [66]. Earlier, in 1999, Stoltzfus had proposed constructive neutral evolution from biased variation, epistatic interactions and excess capacities [43]. In 2011, Fernández and Lynch documented a phylogenetically broad inverse association between drift intensity and the structural integrity of protein subunits, hypothesising secondary selection for stabilising protein-protein interactions in small populations [46]. In 2012, Kong and colleagues sequenced 78 Icelandic parent-offspring trios (average father’s age 29.7), measuring a mean de novo mutation rate of 1.20 × 10⁻⁸ per nucleotide per generation and roughly two additional mutations per year of father’s age [32].

## 18.2 What the theory predicts

### 18.2.1 Mutation rate and Ne

Across species, per-generation mutation rates should decline as Ne increases, with a log-log slope near −1 when Ne dominates (Figure 18.2) [6, 7]. Free recombination raises the floor. By weakening the association between a fidelity modifier and the mutations it generates, recombination places the sexual barrier above the asexual barrier at equal Ne, and the gap widens as deleterious effects grow smaller (Figure 18.3a) [45].

![Figure 18.5](../figures/ch18/fig18_5_drift_barrier_fidelity_traits_ne.png)

**Figure 18.5. The drift-barrier hypothesis: effective population size sets the ceiling on molecular fidelity.** (a) The incremental selective advantage of further improvement in molecular fidelity (Δs) falls as fidelity rises from left to right. Selection can keep improving fidelity only while Δs is larger than the power of genetic drift; below that threshold, further changes are effectively neutral. The drift barrier is higher in a lineage with small N_e (for example multicellular eukaryotes), so adaptation stalls earlier, at a higher mutation or error rate. It is lower in a lineage with large N_e (for example prokaryotes and unicellular microbes), so selection pushes fidelity further, to a lower mutation or error rate [5, 6, 7]. (b) Three kinds of trait constrained by the drift barrier. (1) DNA replication and repair fidelity: the per-base mutation rate μ scales inversely with N_e across lineages [6, 7]. (2) Transcription and translation accuracy: error-proofing improves only until Δs falls below the drift threshold, and transcription and translation error rates are several orders of magnitude higher than DNA replication error rates. (3) Genome streamlining and the control of introns and transposable elements: weakly deleterious insertions accumulate when N_e is small, because purifying selection cannot overcome genetic drift [8]. The figure draws the drift threshold as about 1/(2N_e). The chapter gives the formal thresholds for the mutation rate: about 1/N_e in an asexual population, and about 1/(2N_e s) in a freely recombining sexual population, where s is the heterozygous effect of a deleterious mutation [45]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [5, 6, 7, 8, 45].

### 18.2.2 Target size

Coding target size shifts the barrier. At equal Ne, species with more coding DNA should have lower per-site rates [6].

### 18.2.3 Genome size and drift

Lineages with smaller Ne should accumulate more introns, mobile elements and intergenic DNA [8, 10]. Insertions with disadvantages below roughly 1/(2 Ne) behave as effectively neutral. Small-Ne genomes can therefore accommodate longer stretches of extra DNA (Figure 18.3b) [8, 47].

### 18.2.4 Organelles

Low-mutation organelle genomes should be larger than high-rate ones. They should also carry more non-coding DNA [11, 14].

### 18.2.5 Transcription, translation and splicing

Errors in transcription, translation and splicing are transient. Their rates should therefore exceed replication error rates, and decline as Ne rises where the same drift barrier governs them (Figure 18.4) [5]. A stricter formulation allows large-Ne species to reduce the harm of errors locally, gene by gene, avoiding costly global proofreading [68].

## 18.3 Evidence for

### 18.3.1 Microbes

Per-genome mutation rates stay nearly constant across DNA-based microbes [2]. Pairing a small-genome bacterium with a large-genome eukaryote matches a rate that drops with both Ne and coding DNA [6]. The contrast is stark. Sung and colleagues estimated 9.78 × 10⁻⁹ base substitutions per site per cell division in *Mesoplasma florum*, versus 6.76 × 10⁻¹¹ in *Chlamydomonas reinhardtii*; across taxa, the coding-DNA genome-wide rate, uGe, accounted for 84% of the variation with Ne [6].

### 18.3.2 Vertebrates

Across 151 parent-offspring trios spanning 68 species of mammals, fishes, birds and reptiles, per-generation mutation rates varied 40-fold. Species with larger long-term Ne tended to show lower per-generation rates, matching the drift-barrier prediction (Figure 18.1) [15]. Broader eukaryotic data point the same way. Compiling 140 mutation-accumulation and parent-offspring studies across 134 eukaryotic species, Wang and Obbard controlled for phylogeny and generation time and obtained a log-log gradient of nucleotide diversity on mutation rate of 0.535 (95% CI 0.259–0.832), below the gradient of 1 expected if mutation rate and Ne were independent, as expected when larger-Ne populations evolve lower rates [67].

### 18.3.3 Bacterial genomes

Across bacteria, the genome-wide ratio of replacement to silent substitutions, an index of drift, declines as genome size increases. Drift thus promotes genome reduction in bacteria [16]. Among 153 prokaryotes, Ne also shapes pan-genome size [17].

### 18.3.4 Animal genomes

In asellid isopods, 11 independent shifts from surface water to groundwater led to less effective selection and genomes averaging roughly 25% larger. Body size and growth rate showed no link to genome size [18].

### 18.3.5 Organelles

Silent substitution rates in plant mitochondria sit below a third of chloroplast rates [19]. Plant mitochondrial genomes evolve fast in structure yet slowly in sequence [20]. Their large, non-coding-rich architectures, exemplified by the 773,279 bp grape mitochondrial genome [21], accord with the hazard expectation for low mutation rates [11, 14].

## 18.4 Evidence against, and difficulties

### 18.4.1 Phylogeny

Once phylogeny is taken into account in Lynch and Conery’s sample of roughly 30 species, every significant association between Neu and gene number, intron size and number, transposon number or genome size vanishes [22]. Reanalysis across alternative trees and branch lengths left that verdict unchanged [71]. Citing Charlesworth and Barton, Whitney and Garland observed that Ne is confounded with developmental rate and body size [22, 47]. Charlesworth and Barton also noted that transposable-element insertions in groups such as Drosophila mostly persist at low frequency, so fixation alone cannot explain element abundance [47]. Among bacteria, Daubin and Moran found that genome size failed to track genome-wide Ka/Ks in the pairs then available, and small-Ne symbionts tend to shed genes instead of accumulating non-coding DNA [65].

### 18.4.2 The Ne estimate

To avoid circularity, the vertebrate trio analysis inferred Ne from substitution rates. The negative relation held for the harmonic mean of Ne across the past million years, yet disappeared at the most recent time point and across the past 100,000 years [15]. Time window matters. Generation time, age at maturity and fecundity were the key traits behind rate variation [15].

### 18.4.3 Plant mitochondria

Two *Silene* species with recent surges in mitochondrial mutation rate carry the largest mitochondrial genomes known, at 6.7 and 11.3 Mb, packed with non-coding DNA in direct contradiction to the hazard prediction [23]. DNA repair offers an alternative mechanism. Gene conversion keeps measured rates low inside genes, whereas break-induced replication expands non-coding regions [24]. Disrupting the *mutS* mismatch-repair-family gene *MSH1* in *Arabidopsis* elevates mitochondrial and plastid variant frequencies approximately 10-fold to 1,000-fold [53]. In *Silene noctiflora*, mitochondrial genomes from two populations differ by 19 entire chromosomes filled with presumably dispensable sequence [54]. Organelle tests of the hazard hypothesis remain split between supporting and conflicting outcomes [14].

### 18.4.4 Is mutation blind?

Monroe and colleagues reported that *Arabidopsis thaliana* mutations drop by half in gene bodies and by two-thirds in essential genes [25], implying selection on local rates. That claim met immediate challenge. Re-examining the dataset, Liu and Zhang found the excess mutations concentrated in low-quality polynucleotide tracts, likely sequencing errors, and detected no equivalent pattern in yeast or humans [26]. Spontaneous mutation rates also display density-associated plasticity, falling up to 23-fold at higher population densities in bacteria and eukaryotes [61]. Genomic G + C composition is strongly driven by mutation bias yet substantially modified by direct selection and/or biased gene conversion [62].

### 18.4.5 Other limits

Physiological costs of fidelity may set mutation rates instead of drift [1, 4]. Transcription error rates also resist a simple monotonic ordering by Ne. Summarising measured rates, Xiong and colleagues reported 8.23 × 10⁻⁵ in *Escherichia coli*, 4.67 × 10⁻⁵ in *Buchnera aphidicola* and 4.1 × 10⁻⁶ in *Caenorhabditis elegans*, arguing that large-Ne species can tolerate higher global error rates whenever selection renders the local consequences of those errors benign [68, 69].

## 18.5 Status and reasoning

### 18.5.1 Status label and its reasons

**Drift barrier: partly verified. Mutational hazard as the main cause of genome architecture: contested.** Microbes and vertebrates both exhibit the predicted inverse scaling between mutation rate and Ne [6, 15], and the theory yields sharp, testable predictions [7]. Yet the scaling is noisy, sensitive to the time window chosen for Ne, and competes with life-history traits [15]. Evidence on genome architecture is more divided. Several comparisons support an effect of drift [16, 18], whereas the phylogenetically corrected test failed to do so [22], and plant mitochondria demonstrate that high mutation rates can coexist with huge genomes [23, 24].

### 18.5.2 What would change the verdict

Analysing a single rhesus macaque pedigree, five laboratories reported nearly twofold variation in estimated rates, though the spread fell short of statistical significance [38]. Life-history models pose a direct rival. From a reproductive-longevity framework, Thomas and colleagues suggested that life-history variation alone can explain per-generation mutation-rate differences across primates [36]. In *Escherichia coli*, bidirectional rate shifts appeared as early as 59 generations, broadly fitting the drift-barrier hypothesis while allowing positive selection to promote mutator genotypes at times [60]. Either a strong positive link between Ne and mutation rate after phylogenetic correction, or consistently larger non-coding content in large-Ne lineages, would break the theory. Settling whether either verdict warrants revision will require standardised pedigree estimates that separate long-term Ne from life-history traits, paired with phylogenetically controlled comparisons of non-coding content.

## 18.6 Plants, crops and grapevine

### 18.6.1 Mutation rates

Mutation-accumulation lines of *A. thaliana* yield roughly 7 × 10⁻⁹ substitutions per site per generation, dominated by G:C→A:T transitions [27, 28]. Single-nucleotide mutations occur more densely in transposable elements and centromeric regions [28]. Across plants as a whole, rates span a wide range. A phylogenetic meta-analysis placed the plant clade root at 3.66 × 10⁻⁹ per base pair per generation, yet duckweed sat near 0.22 × 10⁻⁹ while other plants averaged roughly 19.8 × 10⁻⁹; the authors suggested that elevated rates in most plants may reflect the absence of a segregated germline [67].

### 18.6.2 Somatic mutation in perennials

Across 754 genomes sampled from tissues of eight plant species, perennials accumulated fewer mutations per unit time in shoot apical meristems than in root tips, a contrast absent in annuals and consistent with selection on somatic rates where shoot mutations can be transmitted [29]. When plant germlines actually separate remains less certain than once assumed [30]. Fixed somatic counts stay low in long-lived trees. Sequencing two terminal branches of a 234-year-old oak uncovered few fixed somatic single-nucleotide variants [56], and in *Arabidopsis* the count of DNA replications along the cell lineage leading to gametes is independent of life span [59].

### 18.6.3 Grapevine clones

In 15 Zinfandel clones, heterozygous somatic mutations occurred most frequently in intergenic space and more often in introns than exons; repetitive intergenic regions supplied a major share of clone diversity, and clones carried putatively harmful variants [31]. Long-lived clones experience intense drift. Because a clonal lineage combines a small effective size with no recombination, harmful somatic mutations can accumulate unless selection among cells and branches removes them.

### 18.6.4 Plant organelles

Plant mitochondria are the main counterexample to the hazard hypothesis. Including grapevine’s, they remain its central test case [21, 23, 24].

## 18.7 How to test it with public data

### 18.7.1 Data

Public datasets are already in place for testing these hypotheses. Relevant records combine mutation rates from trios and mutation-accumulation lines [15, 28], diversity data for estimating Ne, genome sizes and intron counts, and organelle genomes paired with substitution rates [23].

### 18.7.2 Tools

Standard comparative methods cover the main steps. Interspecific analyses rely on phylogenetic generalised least squares [15, 22], PSMC estimates long-term Ne [15], and dN/dS indexes the efficiency of selection [16, 18].

### 18.7.3 Analysis

Empirical tests follow three direct routes. (1) Regress log mutation rate on log Ne under phylogenetic correction, comparing alternative time windows for Ne [15]. (2) Within a clade that has undergone repeated shifts in Ne, test genome size or intron density against dN/dS [18]. (3) Across clones of a perennial crop, compare somatic mutation density in genes and in repeats [31].

Companion scripts generate the chapter’s model and summary plots. The script [`scripts/ch18_drift_barrier_figures.py`](../scripts/ch18_drift_barrier_figures.py) computes the stationary mutation rate in a simple drift-barrier model (Figure 18.2). The script [`scripts/fig18_3_drift_barrier_thresholds.py`](../scripts/fig18_3_drift_barrier_thresholds.py) plots the asexual and sexual barrier values of ΔU alongside an illustrative cost of extra DNA (Figure 18.3). The script [`scripts/fig18_4_error_rate_barriers.py`](../scripts/fig18_4_error_rate_barriers.py) plots transcription and translation error rates compiled by Lynch (Figure 18.4).

### 18.7.4 What would break the theory

Clear falsification criteria apply. The theory would break if Ne showed a strong positive relation with mutation rate after phylogenetic correction, or if lineages with larger Ne consistently carried more non-coding content.

## 18.8 Recent discoveries, 2015–2026

### 18.8.1 Mutation rates and spectra measured directly across species

Sequencing 78 Icelandic parent-offspring trios in 2012 (average father’s age 29.7) established a human de novo mutation rate of 1.20 × 10⁻⁸ per nucleotide per generation, rising by roughly two mutations per year of father’s age [32]. Expanding to 1,548 Icelandic trios, Jónsson and colleagues measured annual increases of 0.37 de novo mutations from mothers (95% CI 0.32–0.43) and 1.51 from fathers (95% CI 1.45–1.57), accompanied by age-dependent shifts in maternal mutation types [33]. Proposed mechanisms diverge. Analysing human germline datasets, Gao and colleagues reported that male mutation bias is not driven by spermatogenesis and that a substantial fraction of mutations are non-replicative in origin [34]. Comparing olive baboon (*Papio anubis*) and human pedigrees, Wu and colleagues estimated a baboon rate of 0.57 × 10⁻⁸ per base pair per generation alongside an approximately 4:1 male bias, eroding the assumption that germline mutations simply track cell divisions [35]. Sequencing 30 owl monkeys (*Aotus nancymaae*) yielded 0.81 × 10⁻⁸ per site per generation, and Thomas and colleagues suggested from a reproductive-longevity model that life-history traits alone can explain per-generation rate variation across primates, and perhaps across a wide range of multicellular organisms [36]. In chimpanzee, gorilla and orangutan trios, Besenbacher and colleagues estimated annual rates exceeding the human rate by factors of 1.50 ± 0.10, 1.51 ± 0.23 and 1.42 ± 0.22 respectively, pointing to a likely recent slowdown in humans [37].

Analytical choices also sway cross-species comparisons. Across five laboratories analysing a single rhesus macaque pedigree, Bergeron and colleagues documented nearly twofold variation in estimated rates, although the difference did not reach statistical significance [38]. In mouse and human primary fibroblasts, somatic mutation rates sat nearly two orders of magnitude above germline rates, with both significantly higher in mice than in humans [40]. Mutation spectra evolve as well. Using SNV variation as a proxy, Harris and Pritchard detected spectrum differences among species and human populations, including a European TCC → TTC burst roughly 15,000 to 2000 years ago, perhaps owing to a genetic modifier [39]. Matrix factorisation of human population data resolved nine germline mutational components, with mechanisms proposed for seven [41], while across 10 primate species spectra diverged and CpG transitions behaved more clock-like than other substitutions [42]. In *Arabidopsis thaliana*, Monroe and colleagues reported halved rates in gene bodies and a two-thirds drop in essential genes [25], whereas Liu and Zhang traced the excess mutations to sequencing errors in polynucleotide tracts and found no corresponding pattern in yeast or humans [26]. Turning to splicing, Bénitière and colleagues analysed 3,496 transcriptome samples across 53 metazoan species and found genome-wide alternative-splicing rates rising as Ne proxies declined; low-abundance isoforms depleted of functional splicing events dominated the trend, fitting a drift barrier on splicing accuracy [70].

### 18.8.2 Constructive neutral evolution as a proposed non-adaptive route to complexity

In 1999, Stoltzfus introduced constructive neutral evolution as a neutral framework drawing on biased variation, epistatic interactions and excess capacities, illustrated through scrambled ciliate genes, gRNA-mediated RNA editing, the shift from self-splicing to spliceosomal splicing and duplicate-gene retention, to explain a complex series of steps giving rise to novel structures or operations [43]. Two decades later, Muñoz-Gómez and colleagues revisited the concept. In a perspective, they explained how constructive neutral evolution reorders the sequence of events in accounts of complexity, listed cellular features that may have grown complex by this route, and discussed strategies for separating neutral from adaptive origins [48]. Approaching the problem through the drift barrier, Lynch and Hagner modelled intermolecular interactions such as a transcription factor and its DNA binding sites, where mutation pressure toward reduced affinity contends with selection for greater interaction. Conditional on maintaining a critical level of molecular recognition, their theory indicates that most change at key binding-interface sites arises from random genetic drift, not adaptive fine-tuning [52].

Introducing point mutations designed solely to raise surface hydrophobicity in 12 symmetric complexes from *Escherichia coli* drove all 12 to form supramolecular assemblies in vitro and in *Saccharomyces cerevisiae*, with four yielding micrometre-long fibrils from a single point mutation; an analysis of 7,471 symmetric complexes revealed hydrophilic buffering at geometric hot spots, suggesting that negative selection counterbalances this self-assembly propensity [51]. Through ancestral protein reconstruction of vertebrate haemoglobin, Pillai and colleagues showed that the heterotetramer evolved from an ancient monomer via a noncooperative homodimer, and that reintroducing just two post-duplication historical substitutions into the ancestral protein triggers strong tetramerisation, lowers oxygen affinity and confers cooperativity by recruiting an intrinsic structural linkage [49]. Once formed, complexes can lock in place. Combining ancestral reconstruction of steroid hormone receptors with structural bioinformatics across hundreds of multimer families, Hochberg and colleagues demonstrated a hydrophobic mutational ratchet: buried interface sites accumulate hydrophobic substitutions that are neutral in multimers yet deleterious in monomers, preventing reversion via purifying selection [50]. They concluded that many protein complexes likely persist because a simple ratchet-like mechanism entrenches them, even when functionally gratuitous [50].

## 18.9 Common mistakes

Four recurring errors distort tests of these hypotheses. Comparing species without phylogenetic correction invalidates cross-taxon inference [22], while Ne estimated from diversity cannot be treated as independent of the mutation rate used to obtain it [15]. Local mutation-rate differences should not be accepted before checking for sequencing errors [26]. Nor is mutational hazard the sole possible cause of extra DNA, since repair mechanisms and selfish elements also act [8, 24].

## 18.10 Open questions

### 18.10.1 How much of mutation-rate variation is due to Ne, and how much to generation time and other life-history traits?

Across 68 vertebrate species, per-generation mutation rates decline with million-year harmonic-mean Ne, yet generation time, age at maturity and fecundity remain key predictors and the Ne trend disappears over shorter windows [15]. In primates, a reproductive-longevity model indicates that life-history variation alone can explain per-generation rates [36], whereas olive baboon and human pedigrees share an approximately 4:1 male bias that challenges cell-division tracking [35], and great-ape trios point to a recent human annual slowdown [37]. Drift and life history remain entangled. Standardised pedigree datasets spanning wider clades are needed to separate the two effects.

### 18.10.2 Is genome expansion in small populations general once phylogeny is controlled?

Phylogenetic control in Lynch and Conery’s dataset erased every significant link between Neu and genome-complexity traits [22], yet 11 groundwater shifts in asellid isopods brought less effective selection and genomes roughly 25% larger [18]. Large genomes follow additional dynamics. Bird and mammal datasets provide evidence for an "accordion" model balancing transposable-element gain against large segmental deletions [64], while across 101 seed-plant species repeat turnover shifts above roughly 10 Gbp so that the largest genomes remain only about 55% repetitive [63]. Broader phylogenetically controlled clade comparisons are needed to establish how generally small Ne drives expansion.

### 18.10.3 What explains huge mitochondrial genomes with high mutation rates?

Two *Silene* species pair high mitochondrial mutation rates with 6.7 and 11.3 Mb genomes [23], while DNA repair through gene conversion and break-induced replication provides an alternative explanation [24]. Experimental and comparative data point to repair and rate effects. Disrupting *MSH1* in *Arabidopsis* raises organelle variant frequencies approximately 10-fold to 1,000-fold [53], *Silene noctiflora* populations differ in whole chromosomes filled with presumably dispensable sequence [54], and across 84 eukaryotes 84% of the variance in the mitochondrial-to-nuclear ratio of nonsynonymous-to-synonymous substitution ratios (ω) can be explained by differences in mutation rate [55]. Explaining these expansions calls for comparative DNA-repair and inheritance studies across plants.

### 18.10.4 Do long-lived clonal crops such as grapevine accumulate harmful somatic mutations, and how fast?

Fifteen Zinfandel grapevine clones carried putatively harmful somatic mutations [31], yet across eight plant species perennials accumulated fewer mutations per unit time in shoot meristems than in root tips [29]. Long-lived trees point to restrained somatic accumulation. A 234-year-old oak showed few fixed somatic mutations [56], a *Eucalyptus melliodora* tree 100 times larger than *Arabidopsis* had only a tenfold higher per-generation rate [57], a *Populus trichocarpa* tree with stems evolving independently for 330 years showed lower annual somatic rates than annuals [58], and germline replications in *Arabidopsis* proved independent of life span [59]. Sampling clonal crops of known age is needed to pin down true accumulation rates.

### 18.10.5 Does the drift barrier set the lower limit of the mutation rate, or only part of it?

Mutation rates scale negatively with Ne and coding DNA in microbes [6] and with long-term Ne across vertebrates [15]. In *Escherichia coli*, rapid bidirectional rate shifts occurred as early as 59 generations, broadly consistent with the drift-barrier hypothesis while indicating that positive selection may promote mutator genotypes [60]. Theory also indicates that intermolecular binding interfaces meander under drift once critical recognition holds [52]. Plasticity and measurement spread complicate the floor. Across domains of life, spontaneous mutation rates vary plastically with population density, dropping up to 23-fold at higher densities in bacteria and eukaryotes [61], and five laboratories analysing one rhesus macaque pedigree reported nearly a twofold spread in estimates [38]. Determining how much of the lower limit the drift barrier sets requires standardised multi-species estimates that separate drift, plasticity and fidelity costs.

### 18.10.6 Is there evidence for mutational hazard in plant genomes?

Mutational-hazard theory ties extra non-coding DNA to small Ne [8], yet phylogenetic reanalysis of Lynch and Conery’s dataset removed every significant association with Neu [22]. Plant mitochondria pose a sharper challenge. Two *Silene* species combine high mutation rates with 6.7 and 11.3 Mb genomes [23], DNA repair supplies an alternative account [24], and *Silene noctiflora* populations differ by 19 entire chromosomes filled with presumably dispensable sequence [54]. In nuclear genomes, repeat turnover across 101 seed-plant species shifts above roughly 10 Gbp so that the largest genomes are only about 55% repetitive [63], whereas bird and mammal data provide evidence for an "accordion" model in which large segmental deletions counteract transposable-element expansion [64]. Whether mutational hazard shapes plant genome size awaits phylogenetically controlled tests that pair nuclear Ne with repeat and deletion dynamics across plants.

### 18.10.7 Can mutation bias evolve under selection at all?

In *Arabidopsis thaliana*, Monroe and colleagues reported lower rates in gene bodies and essential genes [25], whereas Liu and Zhang attributed the excess mutations to sequencing errors in polynucleotide tracts and found no such pattern in yeast or humans [26]. Mutation spectra themselves clearly evolve. Using SNV variation as a proxy, spectra differ among species and human populations, including a European TCC → TTC burst about 15,000 to 2000 years ago, perhaps owing to a genetic modifier [39]. Human datasets reveal nine germline mutational components [41], spectra shift across 10 primate species [42], and *Escherichia coli* exhibits rapid evolution of both mutation rate and spectrum [60]. Genomic G + C composition is strongly driven by mutation bias yet substantially modified by direct selection and/or biased gene conversion [62]. Settling whether selection shapes mutation bias depends on mapping mutational modifiers and testing their fitness effects directly.

## Figures

![Figure 18.1](../figures/ch18/published/bergeron2023_fig3.png)

**Figure 18.1.** Predictors of interspecific variation in GMRs (germline mutation rates). a–c, Significant positive associations are found using phylogenetic regression (PGLS) between the modelled per-generation mutation rates and three life-history traits: species-specific mean generation time (a), age at sexual maturity (b) and the number of offspring per generation (c). In total there are 55 species with modelled per-generation rates, including 32 mammalian and 15 avian species. In c, the plot shows the median, the interquartile range and the maximum and minimum excluding outliers. d, Species-specific average per-generation mutation rates are negatively associated with the harmonic mean of the effective population size (Ne) over the past 1 million years, using phylogenetic regression (PGLS). Figure reproduced unchanged, caption with one sentence reworded, from Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291, Figure 3. https://doi.org/10.1038/s41586-023-05752-y. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 18.2](../figures/ch18/fig18_2_drift_barrier.png)

**Figure 18.2.** (a) Mean genome-wide deleterious mutation rate U at the stationary state of a drift-barrier model, against Ne. U moves on a ladder of steps of 25%; mutations that worsen fidelity are four times as common as those that improve it, and a step down carries an advantage equal to the share c of the load it removes that stays linked to it (c = 1 fully linked, c = 0.05 recombining). The dotted line has slope −1. (b) What the model shows. Made with [`scripts/ch18_drift_barrier_figures.py`](../scripts/ch18_drift_barrier_figures.py); the calculation is deterministic.

![Figure 18.3](../figures/ch18/fig18_3_drift_barrier_thresholds.png)

**Figure 18.3.** Drift-barrier thresholds. (a) Smallest genome-wide reduction ΔU that still lies above the barrier derived by Lynch: 1/Ne in an asexual population, and 1/(2 Ne s) under free recombination for s = 0.01 and s = 0.001. (b) Illustrative mutational cost of extra DNA, s = uL with u = 10⁻⁸ per site per generation. Horizontal lines mark 1/(2 Ne) for Ne = 10⁴, 10⁶ and 10⁸. The calculation is not a fitted dataset. Made with [`scripts/fig18_3_drift_barrier_thresholds.py`](../scripts/fig18_3_drift_barrier_thresholds.py); the calculation is deterministic. The barrier formulae follow [45].

![Figure 18.4](../figures/ch18/fig18_4_error_rate_barriers.png)

**Figure 18.4.** Transcription and translation error rates compiled by Lynch. (a) Transcription error rates per base: *Escherichia coli* 1 × 10⁻⁵, *Saccharomyces cerevisiae* 2 × 10⁻⁶ to 3 × 10⁻⁴, and wheat 1 × 10⁻³. The yeast value is a range, not a single mean. (b) Translation error rates per codon: *E. coli* 6 × 10⁻⁴, yeast 2 × 10⁻³, rabbit reticulocytes 3 × 10⁻⁴, and mouse liver 1 × 10⁻³. The estimates come from different methods. Made with [`scripts/fig18_4_error_rate_barriers.py`](../scripts/fig18_4_error_rate_barriers.py). Values follow [5].
## References

1. Kimura M (1967) On the evolutionary adjustment of spontaneous mutation rates. *Genetical Research* 9:23-34. https://doi.org/10.1017/S0016672300010284
2. Drake JW (1991) A constant rate of spontaneous mutation in DNA-based microbes. *Proceedings of the National Academy of Sciences* 88:7160-7164. https://doi.org/10.1073/pnas.88.16.7160
3. Drake JW, Charlesworth B, Charlesworth D, et al. (1998) Rates of Spontaneous Mutation. *Genetics* 148:1667-1686. https://doi.org/10.1093/genetics/148.4.1667
4. Sniegowski PD, Gerrish PJ, Johnson T, et al. (2000) The evolution of mutation rates: separating causes from consequences. *BioEssays* 22:1057-1066. https://doi.org/10.1002/1521-1878(200012)22:12%3C1057::AID-BIES3%3E3.0.CO;2-W
5. Lynch M (2010) Evolution of the mutation rate. *Trends in Genetics* 26:345-352. https://doi.org/10.1016/j.tig.2010.05.003
6. Sung W, Ackerman MS, Miller SF, et al. (2012) Drift-barrier hypothesis and mutation-rate evolution. *Proceedings of the National Academy of Sciences* 109:18488-18492. https://doi.org/10.1073/pnas.1216223109
7. Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
8. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
9. Lynch M (2002) Intron evolution as a population-genetic process. *Proceedings of the National Academy of Sciences* 99:6118-6123. https://doi.org/10.1073/pnas.092595699
10. Lynch M (2006) The Origins of Eukaryotic Gene Structure. *Molecular Biology and Evolution* 23:450-468. https://doi.org/10.1093/molbev/msj050
11. Lynch M, Koskella B, Schaack S (2006) Mutation Pressure and the Evolution of Organelle Genomic Architecture. *Science* 311:1727-1730. https://doi.org/10.1126/science.1118884
12. Lynch M (2007) The frailty of adaptive hypotheses for the origins of organismal complexity. *Proceedings of the National Academy of Sciences* 104:8597-8604. https://doi.org/10.1073/pnas.0702207104
13. Lynch M, Bobay LM, Catania F, et al. (2011) The Repatterning of Eukaryotic Genomes by Random Genetic Drift. *Annual Review of Genomics and Human Genetics* 12:347-366. https://doi.org/10.1146/annurev-genom-082410-101412
14. Smith DR (2016) The mutational hazard hypothesis of organelle genome evolution: 10 years on. *Molecular Ecology* 25:3769-3775. https://doi.org/10.1111/mec.13742
15. Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291. https://doi.org/10.1038/s41586-023-05752-y
16. Kuo CH, Moran NA, Ochman H (2009) The consequences of genetic drift for bacterial genome complexity. *Genome Research* 19:1450-1454. https://doi.org/10.1101/gr.091785.109
17. Bobay LM, Ochman H (2018) Factors driving effective population size and pan-genome evolution in bacteria. *BMC Evolutionary Biology* 18:153. https://doi.org/10.1186/s12862-018-1272-4
18. Lefébure T, Morvan C, Malard F, et al. (2017) Less effective selection leads to larger genomes. *Genome Research* 27:1016-1028. https://doi.org/10.1101/gr.212589.116
19. Wolfe KH, Li WH, Sharp PM (1987) Rates of nucleotide substitution vary greatly among plant mitochondrial, chloroplast, and nuclear DNAs. *Proceedings of the National Academy of Sciences* 84:9054-9058. https://doi.org/10.1073/pnas.84.24.9054
20. Palmer JD, Herbon LA (1988) Plant mitochondrial DNA evolved rapidly in structure, but slowly in sequence. *Journal of Molecular Evolution* 28:87-97. https://doi.org/10.1007/BF02143500
21. Goremykin VV, Salamini F, Velasco R, et al. (2008) Mitochondrial DNA of Vitis vinifera and the Issue of Rampant Horizontal Gene Transfer. *Molecular Biology and Evolution* 26:99-110. https://doi.org/10.1093/molbev/msn226
22. Whitney KD, Garland T (2010) Did Genetic Drift Drive Increases in Genome Complexity? *PLoS Genetics* 6:e1001080. https://doi.org/10.1371/journal.pgen.1001080
23. Sloan DB, Alverson AJ, Chuckalovcak JP, et al. (2012) Rapid Evolution of Enormous, Multichromosomal Genomes in Flowering Plant Mitochondria with Exceptionally High Mutation Rates. *PLoS Biology* 10:e1001241. https://doi.org/10.1371/journal.pbio.1001241
24. Christensen AC (2013) Plant Mitochondrial Genome Evolution Can Be Explained by DNA Repair Mechanisms. *Genome Biology and Evolution* 5:1079-1086. https://doi.org/10.1093/gbe/evt069
25. Monroe JG, Srikant T, Carbonell-Bejerano P, et al. (2022) Mutation bias reflects natural selection in Arabidopsis thaliana. *Nature* 602:101-105. https://doi.org/10.1038/s41586-021-04269-6
26. Liu H, Zhang J (2022) Is the Mutation Rate Lower in Genomic Regions of Stronger Selective Constraints? *Molecular Biology and Evolution* 39:msac169. https://doi.org/10.1093/molbev/msac169
27. Ossowski S, Schneeberger K, Lucas-Lledó JI, et al. (2010) The Rate and Molecular Spectrum of Spontaneous Mutations in Arabidopsis thaliana. *Science* 327:92-94. https://doi.org/10.1126/science.1180677
28. Weng ML, Becker C, Hildebrandt J, et al. (2019) Fine-Grained Analysis of Spontaneous Mutation Spectrum and Frequency in Arabidopsis thaliana. *Genetics* 211:703-714. https://doi.org/10.1534/genetics.118.301721
29. Wang L, Ji Y, Hu Y, et al. (2019) The architecture of intra-organism mutation rate variation in plants. *PLOS Biology* 17:e3000191. https://doi.org/10.1371/journal.pbio.3000191
30. Lanfear R (2018) Do plants have a segregated germline? *PLOS Biology* 16:e2005439. https://doi.org/10.1371/journal.pbio.2005439
31. Vondras AM, Minio A, Blanco-Ulate B, et al. (2019) The genomic diversification of grapevine clones. *BMC Genomics* 20:972. https://doi.org/10.1186/s12864-019-6211-2
[32] Kong A, Frigge ML, Masson G, et al. (2012) Rate of de novo mutations and the importance of father’s age to disease risk. *Nature* 488:471-475. https://doi.org/10.1038/nature11396
[33] Jónsson H, Sulem P, Kehr B, et al. (2017) Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature* 549:519-522. https://doi.org/10.1038/nature24018
[34] Gao Z, Moorjani P, Sasani TA, et al. (2019) Overlooked roles of DNA damage and maternal age in generating human germline mutations. *Proceedings of the National Academy of Sciences* 116:9491-9500. https://doi.org/10.1073/pnas.1901259116
[35] Wu FL, Strand AI, Cox LA, et al. (2020) A comparison of humans and baboons suggests germline mutation rates do not track cell divisions. *PLOS Biology* 18:e3000838. https://doi.org/10.1371/journal.pbio.3000838
[36] Thomas GWC, Wang RJ, Puri A, et al. (2018) Reproductive Longevity Predicts Mutation Rates in Primates. *Current Biology* 28:3193-3197.e5. https://doi.org/10.1016/j.cub.2018.08.050
[37] Besenbacher S, Hvilsom C, Marques-Bonet T, et al. (2019) Direct estimation of mutations in great apes reconciles phylogenetic dating. *Nature Ecology & Evolution* 3:286-292. https://doi.org/10.1038/s41559-018-0778-x
[38] Bergeron LA, Besenbacher S, Turner T, et al. (2022) The Mutationathon highlights the importance of reaching standardization in estimates of pedigree-based germline mutation rates. *eLife* 11:e73577. https://doi.org/10.7554/elife.73577
[39] Harris K, Pritchard JK (2017) Rapid evolution of the human mutation spectrum. *eLife* 6:e24284. https://doi.org/10.7554/elife.24284
[40] Milholland B, Dong X, Zhang L, et al. (2017) Differences between germline and somatic mutation rates in humans and mice. *Nature Communications* 8:15183. https://doi.org/10.1038/ncomms15183
[41] Seplyarskiy VB, Soldatov RA, Koch E, et al. (2021) Population sequencing data reveal a compendium of mutational processes in the human germ line. *Science* 373:1030-1035. https://doi.org/10.1126/science.aba7408
[42] Moorjani P, Amorim CEG, Arndt PF, et al. (2016) Variation in the molecular clock of primates. *Proceedings of the National Academy of Sciences* 113:10607-10612. https://doi.org/10.1073/pnas.1600374113
[43] Stoltzfus A (1999) On the Possibility of Constructive Neutral Evolution. *Journal of Molecular Evolution* 49:169-181. https://doi.org/10.1007/pl00006540
[44] Lynch M (2008) The Cellular, Developmental and Population-Genetic Determinants of Mutation-Rate Evolution. *Genetics* 180:933-943. https://doi.org/10.1534/genetics.108.090456
[45] Lynch M (2011) The Lower Bound to the Evolution of Mutation Rates. *Genome Biology and Evolution* 3:1107-1118. https://doi.org/10.1093/gbe/evr066
[46] Fernández A, Lynch M (2011) Non-adaptive origins of interactome complexity. *Nature* 474:502-505. https://doi.org/10.1038/nature09992
[47] Charlesworth B, Barton NH (2004) Genome Size: Does Bigger Mean Worse? *Current Biology* 14:R233-R235. https://doi.org/10.1016/j.cub.2004.02.054
[48] Muñoz-Gómez SA, Bilolikar G, Wideman JG, et al. (2021) Constructive Neutral Evolution 20 Years Later. *Journal of Molecular Evolution* 89:172-182. https://doi.org/10.1007/s00239-021-09996-y
[49] Pillai AS, Chandler SA, Liu Y, et al. (2020) Origin of complexity in haemoglobin evolution. *Nature* 581:480-485. https://doi.org/10.1038/s41586-020-2292-y
[50] Hochberg GKA, Liu Y, Marklund EG, et al. (2020) A hydrophobic ratchet entrenches molecular complexes. *Nature* 588:503-508. https://doi.org/10.1038/s41586-020-3021-2
[51] Garcia-Seisdedos H, Empereur-Mot C, Elad N, et al. (2017) Proteins evolve on the edge of supramolecular self-assembly. *Nature* 548:244-247. https://doi.org/10.1038/nature23320
[52] Lynch M, Hagner K (2015) Evolutionary meandering of intermolecular interactions along the drift barrier. *Proceedings of the National Academy of Sciences* 112:E30-E38. https://doi.org/10.1073/pnas.1421641112
[53] Wu Z, Waneka G, Broz AK, et al. (2020) MSH1 is required for maintenance of the low mutation rates in plant mitochondrial and plastid genomes. *Proceedings of the National Academy of Sciences* 117:16448-16455. https://doi.org/10.1073/pnas.2001998117
[54] Wu Z, Cuthbert JM, Taylor DR, et al. (2015) The massive mitochondrial genome of the angiosperm Silene noctiflora is evolving by gain or loss of entire chromosomes. *Proceedings of the National Academy of Sciences* 112:10185-10191. https://doi.org/10.1073/pnas.1421397112
[55] Havird JC, Sloan DB (2016) The Roles of Mutation, Selection, and Expression in Determining Relative Rates of Evolution in Mitochondrial versus Nuclear Genomes. *Molecular Biology and Evolution* 33:3042-3053. https://doi.org/10.1093/molbev/msw185
[56] Schmid-Siegert E, Sarkar N, Iseli C, et al. (2017) Low number of fixed somatic mutations in a long-lived oak tree. *Nature Plants* 3:926-929. https://doi.org/10.1038/s41477-017-0066-9
[57] Orr AJ, Padovan A, Kainer D, et al. (2020) A phylogenomic approach reveals a low somatic mutation rate in a long-lived plant. *Proceedings of the Royal Society B: Biological Sciences* 287:20192364. https://doi.org/10.1098/rspb.2019.2364
[58] Hofmeister BT, Denkena J, Colomé-Tatché M, et al. (2020) A genome assembly and the somatic genetic and epigenetic mutation rate in a wild long-lived perennial Populus trichocarpa. *Genome Biology* 21:259. https://doi.org/10.1186/s13059-020-02162-5
[59] Watson JM, Platzer A, Kazda A, et al. (2016) Germline replications and somatic mutation accumulation are independent of vegetative life span in Arabidopsis. *Proceedings of the National Academy of Sciences* 113:12226-12231. https://doi.org/10.1073/pnas.1609686113
[60] Wei W, Ho WC, Behringer MG, et al. (2022) Rapid evolution of mutation rate and spectrum in response to environmental and population-genetic challenges. *Nature Communications* 13:4752. https://doi.org/10.1038/s41467-022-32353-6
[61] Krašovec R, Richards H, Gifford DR, et al. (2017) Spontaneous mutation rate is a plastic trait associated with population density across domains of life. *PLOS Biology* 15:e2002731. https://doi.org/10.1371/journal.pbio.2002731
[62] Long H, Sung W, Kucukyildirim S, et al. (2018) Evolutionary determinants of genome-wide nucleotide composition. *Nature Ecology & Evolution* 2:237-240. https://doi.org/10.1038/s41559-017-0425-y
[63] Novák P, Guignard MS, Neumann P, et al. (2020) Repeat-sequence turnover shifts fundamentally in species with large genomes. *Nature Plants* 6:1325-1329. https://doi.org/10.1038/s41477-020-00785-x
[64] Kapusta A, Suh A, Feschotte C (2017) Dynamics of genome size evolution in birds and mammals. *Proceedings of the National Academy of Sciences* 114:E1460-E1469. https://doi.org/10.1073/pnas.1616702114
[65] Daubin V, Moran NA (2004) Comment on "The Origins of Genome Complexity". *Science* 306:978. https://doi.org/10.1126/science.1098469
[66] Lynch M, Conery JS (2004) Response to Comment on "The Origins of Genome Complexity". *Science* 306:978. https://doi.org/10.1126/science.1100559
[67] Wang Y, Obbard DJ (2023) Experimental estimates of germline mutation rate in eukaryotes: a phylogenetic meta-analysis. *Evolution Letters* 7:216-226. https://doi.org/10.1093/evlett/qrad027
[68] Xiong K, McEntee JP, Porfirio DJ, et al. (2017) Drift Barriers to Quality Control When Genes Are Expressed at Different Levels. *Genetics* 205:397-407. https://doi.org/10.1534/genetics.116.192567
[69] Traverse CC, Ochman H (2016) Conserved rates and patterns of transcription errors across bacterial growth states and lifestyles. *Proceedings of the National Academy of Sciences* 113:3311-3316. https://doi.org/10.1073/pnas.1525329113
[70] Bénitière F, Necsulea A, Duret L (2024) Random genetic drift sets an upper limit on mRNA splicing accuracy in metazoans. *eLife* 13:RP93629. https://doi.org/10.7554/eLife.93629
[71] Whitney KD, Boussau B, Baack EJ, et al. (2011) Drift and Genome Complexity Revisited. *PLoS Genetics* 7:e1002092. https://doi.org/10.1371/journal.pgen.1002092
