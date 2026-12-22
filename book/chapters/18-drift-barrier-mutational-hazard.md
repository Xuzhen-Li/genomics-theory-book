# Chapter 18. The drift-barrier and mutational-hazard hypotheses

**Status: Drift barrier to mutation-rate evolution Partly verified; mutational hazard as the main cause of genome architecture Contested.** The drift-barrier hypothesis says that selection lowers mutation rates until the advantage of a further improvement is too small to be seen against random genetic drift, so that species with smaller effective population sizes (Ne) have higher mutation rates. Comparisons across microbes and across vertebrates find the predicted negative relation, but it is noisy and depends on how Ne is estimated. The related mutational-hazard hypothesis says that extra DNA such as introns and intergenic sequence is a weak mutational liability that accumulates only where drift is strong. It explains some patterns well, but a phylogenetically corrected test found no support, and plant mitochondria contradict its simplest prediction.

Related notes in this repository: [drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md), [lynch-conery-2003-genome-complexity](../../theories/lynch-conery-2003-genome-complexity/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md), [mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md), [mutation-accumulation](../../theories/mutation-accumulation/THEORY.md), [mutational-hazard-hypothesis](../../theories/mutational-hazard-hypothesis/THEORY.md).

## 18.1 Statement and history

### 18.1.1 Statement of the theory

Lynch proposed that selection pushes mutation rates down to a lower limit set by the power of random genetic drift, not by physiological limits [5]. In the formal treatment, an antimutator is favoured only while the genome-wide reduction in the deleterious mutation rate, ΔU, remains larger than the power of drift: about 1/Ne in an asexual population, and about 1/(2 Ne s) in a freely recombining sexual population, where s is the heterozygous effect of a deleterious mutation (Figure 18.3a) [45]. With refined estimates for a bacterium with a tiny genome and a unicellular eukaryote with a large genome, Sung and colleagues concluded that the mutation rate scales negatively with both Ne and the amount of coding DNA, the target for harmful mutations (Figure 18.2) [6]. The hypothesis also explains error-prone polymerases and argues against selection fine-tuning gene-specific mutation rates [7]. The same reasoning applied to genome structure is the mutational-hazard hypothesis. In this framework, selection stops lowering the mutation rate once the advantage of removing additional deleterious load is too small to be seen against random genetic drift (Figure 18.2). Extra DNA is treated as a weak mutational liability: if its cost scaled simply with length, the length that reaches a diploid barrier of 1/(2 Ne) would be shorter in larger populations (Figure 18.3b). Lynch also applied the drift barrier to transcription and translation, whose error rates per nucleotide or codon are orders of magnitude higher than replication error rates, as expected if transient errors are under weaker selection than permanent changes to the genome (Figure 18.4) [5]. Lynch and Hagner developed a related drift-barrier theory for intermolecular interactions, such as a transcription factor and its DNA binding sites, where mutation pressure towards reduced affinity conflicts with selective pressure for greater interaction; conditional on maintaining a critical level of molecular recognition, their theory suggests that most evolution at key binding-interface sites is a simple consequence of random genetic drift rather than adaptive fine-tuning [52].

### 18.1.2 History and key papers

Kimura asked how natural selection adjusts mutation rates. He re-examined the idea that the rate minimizes the sum of mutational and substitutional load, and the alternative that only selection toward lower rates is effective, so that present rates are at the physical or physiological limit that selection can reach [1]. Drake found that DNA-based microbes whose genomes differ about 6,500-fold in size have mutation rates per genome that vary only about 2.5-fold, around 0.0033 per replication, so that the rate per base pair is inversely proportional to genome size [2]; higher eukaryotes have 0.1-100 mutations per genome per sexual generation [3]. Sniegowski and colleagues argued that most mutations with effects are harmful, that selection for higher rates through beneficial mutations is unlikely to matter in sexual populations, and that the physiological cost of fidelity may set the rate [4]. Turning to genome architecture, Lynch and Conery argued that the increases in introns, mobile elements and duplicate genes from prokaryotes to multicellular eukaryotes arose passively after long-term reductions in population size [8]. Each novel feature of the eukaryotic gene, such as an intron or a regulatory element, raises the rate of mutation to defective alleles; this disadvantage is weak and can be overwhelmed by drift in species with small Ne [9, 10]. In organelles, where Ne is similar in animals and plants, the size of the hazard depends on the mutation rate, so genomes with low mutation rates should accumulate more non-coding DNA [11]. Lynch extended the argument to complexity in general [12, 13]. In 2008 he set out the cellular, developmental and population-genetic determinants of mutation-rate evolution, and in 2011 he derived the lower bound imposed by drift for asexual and sexual populations [44, 45]. Charlesworth and Barton, reviewing the 2003 genome-complexity paper, accepted the broad correlation between DNA content and Ne but noted that silent-site diversity estimates Ne only under restrictive assumptions, including similar mutation rates, and that the spread of a slightly deleterious mutation is nearly threshold-like in Ne s [47]. Daubin and Moran argued that bacterial genome size varies by at least an order of magnitude while non-coding DNA stays near 15%, that polymorphism is a poor guide to long-term bacterial Ne, and that genome-wide Ka/Ks in 23 bacterial pairs showed no clear relation to genome size [65]. Lynch and Conery replied that limited duplicate-gene retention and scarce mobile elements in prokaryotes remain consistent with efficient selection, and that endosymbiont gene loss fits a fall in Ne [66]. Earlier, in 1999, Stoltzfus proposed constructive neutral evolution, invoking biased variation, epistatic interactions and excess capacities [43]. In 2011, Fernández and Lynch reported a phylogenetically broad inverse relation between the power of drift and the structural integrity of protein subunits, hypothesising secondary selection for stabilising protein-protein interactions in small populations [46]. In 2012, Kong and colleagues sequenced 78 Icelandic parent-offspring trios (average father’s age 29.7), reporting an average de novo mutation rate of 1.20 × 10⁻⁸ per nucleotide per generation and an increase of about two mutations per year with father’s age [32].

## 18.2 What the theory predicts

### 18.2.1 Mutation rate and Ne

Across species, the mutation rate per generation should fall as Ne rises, with a log-log slope near −1 if Ne is the main factor (Figure 18.2) [6, 7]. Because free recombination weakens the association between a fidelity modifier and the mutations it causes, the sexual barrier sits higher than the asexual barrier at the same Ne, and the gap widens when deleterious mutations have smaller effects (Figure 18.3a) [45].

![Figure 18.5](../figures/ch18/fig18_5_drift_barrier_fidelity_traits_ne.png)

**Figure 18.5. The drift-barrier hypothesis: effective population size sets the ceiling on molecular fidelity.** (a) The incremental selective advantage of further improvement in molecular fidelity (Δs) falls as fidelity rises from left to right. Selection can keep improving fidelity only while Δs is larger than the power of genetic drift; below that threshold, further changes are effectively neutral. The drift barrier is higher in a lineage with small N_e (for example multicellular eukaryotes), so adaptation stalls earlier, at a higher mutation or error rate. It is lower in a lineage with large N_e (for example prokaryotes and unicellular microbes), so selection pushes fidelity further, to a lower mutation or error rate [5, 6, 7]. (b) Three kinds of trait constrained by the drift barrier. (1) DNA replication and repair fidelity: the per-base mutation rate μ scales inversely with N_e across lineages [6, 7]. (2) Transcription and translation accuracy: error-proofing improves only until Δs falls below the drift threshold, and transcription and translation error rates are several orders of magnitude higher than DNA replication error rates. (3) Genome streamlining and the control of introns and transposable elements: weakly deleterious insertions accumulate when N_e is small, because purifying selection cannot overcome genetic drift [8]. The figure draws the drift threshold as about 1/(2N_e). The chapter gives the formal thresholds for the mutation rate: about 1/N_e in an asexual population, and about 1/(2N_e s) in a freely recombining sexual population, where s is the heterozygous effect of a deleterious mutation [45]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [5, 6, 7, 8, 45].

### 18.2.2 Target size

At equal Ne, species with more coding DNA should have lower rates per site [6].

### 18.2.3 Genome size and drift

Lineages with smaller Ne should carry more introns, mobile elements and intergenic DNA [8, 10]. An insertion whose disadvantage is smaller than about 1/(2 Ne) is expected to behave as effectively neutral, so the length of extra DNA that can accumulate should be greater where Ne is smaller (Figure 18.3b) [8, 47].

### 18.2.4 Organelles

Organelle genomes with low mutation rates should be larger and richer in non-coding DNA than those with high rates [11, 14].

### 18.2.5 Transcription, translation and splicing

Error rates of transcription, translation and splicing should be higher than replication error rates, because each error is transient, and they should fall as Ne rises if the same drift barrier applies (Figure 18.4) [5]. A stricter form of the argument allows large-Ne species to reduce the harm of errors locally, gene by gene, rather than by costly global proofreading [68].

## 18.3 Evidence for

### 18.3.1 Microbes

Rates per genome are nearly constant across DNA-based microbes [2], and the combination of a small-genome bacterium and a large-genome eukaryote fits a rate that falls with Ne and with coding DNA [6]. Sung and colleagues estimated 9.78 × 10⁻⁹ base substitutions per site per cell division in *Mesoplasma florum* and 6.76 × 10⁻¹¹ in *Chlamydomonas reinhardtii*; across taxa, the genome-wide rate in coding DNA, uGe, accounted for 84% of the variation with Ne [6].

### 18.3.2 Vertebrates

In 151 parent-offspring trios from 68 species of mammals, fishes, birds and reptiles, the rate per generation varied 40-fold; species with larger long-term Ne tended to have lower rates per generation, as the drift barrier predicts (Figure 18.1) [15]. Wang and Obbard compiled 140 mutation-accumulation and parent-offspring studies covering 134 eukaryotic species. After accounting for phylogeny and generation time, the log-log gradient of nucleotide diversity on mutation rate was 0.535 (95% CI 0.259–0.832), below the gradient of 1 expected if mutation rate and Ne were independent, which is the pattern expected if larger-Ne populations have lower mutation rates [67].

### 18.3.3 Bacterial genomes

Across bacteria, the genome-wide ratio of replacement to silent substitutions, a measure of drift, falls as genome size rises, so drift promotes genome reduction in bacteria [16]. In 153 prokaryotes, Ne shapes the size of the pan-genome [17].

### 18.3.4 Animal genomes

In asellid isopods, 11 independent shifts from surface water to groundwater were followed by less effective selection and genomes about 25% larger on average, with no link between genome size and body size or growth rate [18].

### 18.3.5 Organelles

Silent substitution rates in plant mitochondria are less than a third of those in chloroplasts [19], and plant mitochondrial genomes change rapidly in structure but slowly in sequence [20]. Their large, non-coding-rich genomes, such as the 773,279 bp grape mitochondrial genome [21], fit the hazard prediction for a low mutation rate [11, 14].

## 18.4 Evidence against, and difficulties

### 18.4.1 Phylogeny

In Lynch and Conery’s set of about 30 species, accounting for phylogeny removed every significant association between Neu and gene number, intron size and number, transposon number or genome size [22]. A later reanalysis reached the same conclusion under alternative trees and branch lengths [71]. Whitney and Garland, citing Charlesworth and Barton, noted that Ne is confounded with developmental rate and body size [22, 47]. Charlesworth and Barton also noted that transposable-element insertions in groups such as Drosophila are mostly at low frequency, so fixation of insertions is not the whole explanation of element abundance [47]. Daubin and Moran found that bacterial genome size did not track genome-wide Ka/Ks in the pairs then available, and that small-Ne symbionts tend to lose genes rather than accumulate non-coding DNA [65].

### 18.4.2 The Ne estimate

In the vertebrate trios, Ne was estimated from substitution rates to avoid circularity. The relation was found for the harmonic mean of Ne over the past million years, but it was not significant for the most recent time point or for the mean over the past 100,000 years [15]. Generation time, age at maturity and fecundity were the key traits behind the variation in rates [15].

### 18.4.3 Plant mitochondria

Two *Silene* species with recent large increases in mitochondrial mutation rate have the largest known mitochondrial genomes, 6.7 and 11.3 Mb, full of non-coding DNA, contrary to the hazard prediction [23]. Plant mitochondrial features can instead be explained by DNA repair: gene conversion keeps measured rates in genes low, while break-induced replication expands non-coding regions [24]. In *Arabidopsis*, disrupting the *mutS* mismatch-repair-family gene *MSH1* increases mitochondrial and plastid variant frequencies approximately 10-fold to 1,000-fold [53]. In *Silene noctiflora*, mitochondrial genomes from two populations differ by 19 entire chromosomes filled with presumably dispensable sequence [54]. Tests of the hazard hypothesis in organelles both agree and disagree with it [14].

### 18.4.4 Is mutation blind?

Monroe and colleagues reported that mutations in *Arabidopsis thaliana* are halved in gene bodies and reduced by two-thirds in essential genes [25], which would mean selection on local rates. Liu and Zhang found that the extra mutations in that analysis were enriched in polynucleotide tracts with low sequencing quality, likely errors, and saw no such pattern in yeast or humans [26]. Spontaneous mutation rate also shows density-associated plasticity, up to 23-fold lower at higher population densities in bacteria and eukaryotes [61]. Genomic G + C composition is strongly driven by mutation bias yet substantially modified by direct selection and/or biased gene conversion [62].

### 18.4.5 Other limits

Physiological costs of fidelity could set rates instead of drift [1, 4]. Transcription error rates also fail a simple monotonic ranking by Ne: Xiong and colleagues summarised measured rates of 8.23 × 10⁻⁵ in *Escherichia coli*, 4.67 × 10⁻⁵ in *Buchnera aphidicola* and 4.1 × 10⁻⁶ in *Caenorhabditis elegans*, and argued that large-Ne species can tolerate higher global error rates if selection makes the consequences of those errors locally benign [68, 69].

## 18.5 Status and reasoning

### 18.5.1 Status label and its reasons

**Drift barrier: partly verified. Mutational hazard as the main cause of genome architecture: contested.** The negative relation between mutation rate and Ne is found in microbes and vertebrates [6, 15], and the theory makes clear, testable predictions [7]. But the relation is noisy, depends on the time window used for Ne, and competes with life-history traits [15]. For genome architecture, some comparisons support the role of drift [16, 18], but the phylogenetically corrected test did not [22], and plant mitochondria show that high mutation rates can come with huge genomes [23, 24].

### 18.5.2 What would change the verdict

Five laboratories analysing one rhesus macaque pedigree reported almost a twofold variation in estimated rates, although the difference was not statistically significant [38]. Thomas and colleagues suggested, from a model of reproductive longevity, that variation in life-history traits alone can explain per-generation mutation-rate variation among primates [36]. In *Escherichia coli*, bidirectional shifts in mutation rate were observed as early as 59 generations, broadly consistent with the drift-barrier hypothesis, while mutator genotypes may sometimes be promoted by positive selection [60]. The theory would be broken by a strong positive relation between Ne and mutation rate after phylogenetic correction, or by consistently larger non-coding content in lineages with larger Ne. Standardised pedigree estimates that separate long-term Ne from life-history traits, and phylogenetically controlled comparisons of non-coding content, could help clarify whether either verdict should change.

## 18.6 Plants, crops and grapevine

### 18.6.1 Mutation rates

*A. thaliana* mutation accumulation lines give about 7 × 10⁻⁹ substitutions per site per generation, mostly G:C→A:T transitions [27, 28]; single-nucleotide mutations are more frequent in transposable elements and centromeric regions [28]. In a phylogenetic meta-analysis, the plant clade root was estimated at 3.66 × 10⁻⁹ per base pair per generation, but duckweed was near 0.22 × 10⁻⁹ while other plants averaged about 19.8 × 10⁻⁹; the authors noted that high rates in most plants might reflect the lack of a segregated germline [67].

### 18.6.2 Somatic mutation in perennials

In 754 genomes from tissues of eight plant species, perennials accumulated fewer mutations per unit time in shoot apical meristem than in root tips, but annuals did not, consistent with selection on somatic rates where shoot mutations can be transmitted [29]. The point at which the germline of plants is set aside is less certain than once thought [30]. Sequencing two terminal branches of a 234-year-old oak tree revealed a low number of fixed somatic single-nucleotide variants [56], and in *Arabidopsis* the number of DNA replications in the cell lineage leading to gametes is independent of life span [59].

### 18.6.3 Grapevine clones

In 15 Zinfandel clones, heterozygous somatic mutations were most frequent in intergenic space and more frequent in introns than in exons, repetitive intergenic space was a major source of clone diversity, and clones carried putatively harmful mutations [31]. A long-lived clone is a lineage with a small effective size and no recombination, the conditions under which drift is strongest; harmful somatic mutations can accumulate unless selection among cells and branches removes them.

### 18.6.4 Plant organelles

Plant mitochondria, including grapevine’s, are the main counterexample and test case for the hazard hypothesis [21, 23, 24].

## 18.7 How to test it with public data

### 18.7.1 Data

Public datasets for testing these hypotheses include mutation rates from trios and mutation accumulation lines [15, 28], diversity data to estimate Ne, genome sizes and intron counts, and organelle genomes with substitution rates [23].

### 18.7.2 Tools

Analytical tools include phylogenetic generalised least squares for comparisons across species [15, 22], PSMC for long-term Ne [15], and dN/dS as a measure of the efficiency of selection [16, 18].

### 18.7.3 Analysis

(1) Regress log mutation rate on log Ne with phylogenetic correction and compare time windows for Ne [15]. (2) Test genome size or intron density against dN/dS within a clade with repeated shifts in Ne [18]. (3) In clones of a perennial crop, compare somatic mutation density in genes and in repeats [31]. The script [`scripts/ch18_drift_barrier_figures.py`](../scripts/ch18_drift_barrier_figures.py) computes the stationary mutation rate in a simple drift-barrier model (Figure 18.2). The script [`scripts/fig18_3_drift_barrier_thresholds.py`](../scripts/fig18_3_drift_barrier_thresholds.py) plots the asexual and sexual barrier values of ΔU and an illustrative cost of extra DNA (Figure 18.3). The script [`scripts/fig18_4_error_rate_barriers.py`](../scripts/fig18_4_error_rate_barriers.py) plots transcription and translation error rates compiled by Lynch (Figure 18.4).

### 18.7.4 What would break the theory

The theory would be broken by a strong positive relation between Ne and mutation rate after phylogenetic correction, or by consistently larger non-coding content in lineages with larger Ne.

## 18.8 Recent discoveries, 2015–2026

### 18.8.1 Mutation rates and spectra measured directly across species

In 2012, sequencing 78 Icelandic parent-offspring trios (average father’s age 29.7) gave a human de novo mutation rate of 1.20 × 10⁻⁸ per nucleotide per generation, increasing by about two mutations per year of father’s age [32]. In 1,548 Icelandic trios, Jónsson and colleagues found increases of 0.37 de novo mutations per year from mothers (95% CI 0.32–0.43) and 1.51 per year from fathers (95% CI 1.45–1.57), alongside age-dependent shifts in maternal mutation types [33]. Proposed causes differ. In human germline datasets, Gao and colleagues reported that male mutation bias is not driven by spermatogenesis and that a substantial fraction of mutations are not replicative in origin [34]. Comparing olive baboon (*Papio anubis*) and human pedigrees, Wu and colleagues estimated a baboon rate of 0.57 × 10⁻⁸ per base pair per generation with an approximately 4:1 male bias, casting further doubt on the assumption that germline mutations track cell divisions [35]. By contrast, sequencing 30 owl monkeys (*Aotus nancymaae*) yielded 0.81 × 10⁻⁸ per site per generation, and Thomas and colleagues suggested from a reproductive-longevity model that life-history traits alone can explain per-generation rate variation among primates, and perhaps among a wide range of multicellular organisms [36]. In chimpanzee, gorilla and orangutan trios, Besenbacher and colleagues estimated yearly rates higher than the human rate by factors of 1.50 ± 0.10, 1.51 ± 0.23 and 1.42 ± 0.22 respectively, suggesting a likely recent human slowdown [37].

Pipeline choices also affect comparisons: across five laboratories analysing one rhesus macaque pedigree, Bergeron and colleagues reported almost a twofold variation in estimated rates, although the difference was not statistically significant [38]. In mouse and human primary fibroblasts, somatic mutation rates were almost two orders of magnitude higher than germline rates, with both significantly higher in mice than in humans [40]. Mutation spectra also evolve: using SNV variation as a proxy, Harris and Pritchard found spectrum differences among species and human populations, including a European TCC → TTC burst about 15,000 to 2000 years ago, perhaps due to a genetic modifier [39]. Matrix factorisation of human population data identified nine germline mutational components, with mechanisms proposed for seven [41], and across 10 primate species spectra varied while CpG transitions were more clock-like than other substitutions [42]. In *Arabidopsis thaliana*, Monroe and colleagues reported halved rates in gene bodies and a two-thirds reduction in essential genes [25], whereas Liu and Zhang attributed the excess mutations to sequencing errors in polynucleotide tracts and saw no such pattern in yeast or humans [26]. Bénitière and colleagues analysed 3,496 transcriptome samples from 53 metazoan species and found that genome-wide alternative-splicing rates rose as proxies of Ne fell; the pattern was dominated by low-abundance isoforms that were depleted of functional splicing events, consistent with a drift barrier on splicing accuracy [70].

### 18.8.2 Constructive neutral evolution as a proposed non-adaptive route to complexity

In 1999, Stoltzfus proposed constructive neutral evolution as a neutral framework invoking biased variation, epistatic interactions and excess capacities (illustrated by models of scrambled ciliate genes, gRNA-mediated RNA editing, the transition from self-splicing to spliceosomal splicing and duplicate-gene retention) to account for a complex series of steps giving rise to novel structures or operations [43]. Reviewing the framework two decades later, Muñoz-Gómez and colleagues explained in a perspective how constructive neutral evolution alters the order of events in accounts of complexity, listed cellular features that may have become more complex through it, and discussed strategies to distinguish neutral from adaptive origins [48]. From a drift-barrier perspective, Lynch and Hagner modelled intermolecular interactions, such as a transcription factor and its DNA binding sites, where mutation pressure towards reduced affinity conflicts with selective pressure for greater interaction; conditional on maintaining a critical level of molecular recognition, their theory suggests that most evolution at key binding-interface sites is a simple consequence of random genetic drift rather than adaptive fine-tuning [52].

Introducing point mutations solely designed to increase surface hydrophobicity in 12 symmetric complexes from *Escherichia coli* caused all 12 to form supramolecular assemblies in vitro and in *Saccharomyces cerevisiae*, with four forming micrometre-long fibrils from a single point mutation; analysis of 7,471 symmetric complexes showed hydrophilic buffering at geometric hot spots, suggesting that negative selection counterbalances this self-assembly propensity [51]. Through ancestral protein reconstruction of vertebrate haemoglobin, Pillai and colleagues showed that the heterotetramer evolved from an ancient monomer via a noncooperative homodimer, and that reintroducing just two post-duplication historical substitutions into the ancestral protein triggers strong tetramerisation, lowers oxygen affinity and confers cooperativity by recruiting an intrinsic structural linkage [49]. Focusing on persistence, Hochberg and colleagues combined ancestral reconstruction of steroid hormone receptors with structural bioinformatics across hundreds of multimer families to show that a hydrophobic mutational ratchet can entrench complexes: buried interface sites accumulate hydrophobic substitutions that are neutral in multimers but deleterious in monomers, preventing reversion through purifying selection [50]. They concluded that it is likely that many protein complexes persist because a simple ratchet-like mechanism entrenches them, even when they are functionally gratuitous [50].

## 18.9 Common mistakes

- Comparing species without phylogenetic correction [22].
- Treating Ne estimated from diversity as independent of the mutation rate used to obtain it [15].
- Accepting local mutation-rate differences without checking for sequencing errors [26].
- Assuming the mutational hazard is the only possible cause of extra DNA; repair mechanisms and selfish elements also act [8, 24].

## 18.10 Open questions

### 18.10.1 How much of mutation-rate variation is due to Ne, and how much to generation time and other life-history traits?

Across 68 vertebrate species, per-generation mutation rates fall with million-year harmonic-mean Ne, yet generation time, age at maturity and fecundity are key predictors and the Ne relation is not significant over shorter windows [15]. In primates, a reproductive-longevity model suggests life-history variation alone can explain per-generation rates [36], whereas olive baboon and human pedigrees share an approximately 4:1 male bias that questions cell-division tracking [35], and great-ape trios suggest a recent human yearly slowdown [37]. Standardised pedigree data across wider clades could help separate drift from life-history effects.

### 18.10.2 Is genome expansion in small populations general once phylogeny is controlled?

Accounting for phylogeny in Lynch and Conery’s dataset removed every significant link between Neu and genome-complexity traits [22], whereas 11 groundwater shifts in asellid isopods were followed by less effective selection and genomes about 25% larger [18]. In birds and mammals, data provide evidence for an "accordion" model balancing transposable element gain against large segmental deletions [64], while across 101 seed-plant species repeat turnover shifts above about 10 Gbp so the largest genomes are only about 55% repetitive [63]. Additional phylogenetically controlled clade comparisons could help clarify how generally small Ne drives expansion.

### 18.10.3 What explains huge mitochondrial genomes with high mutation rates?

Two *Silene* species combine high mitochondrial mutation rates with 6.7 and 11.3 Mb genomes [23], whereas DNA repair via gene conversion and break-induced replication offers an alternative explanation [24]. Disrupting *MSH1* in *Arabidopsis* raises organelle variant frequencies approximately 10-fold to 1,000-fold [53], *Silene noctiflora* populations differ in whole chromosomes filled with presumably dispensable sequence [54], and across 84 eukaryotes 84% of the variance in the mitochondrial-to-nuclear ratio of nonsynonymous-to-synonymous substitution ratios (ω) could be explained by differences in mutation rate [55]. Comparative DNA-repair and inheritance studies across plants could help clarify these expansions.

### 18.10.4 Do long-lived clonal crops such as grapevine accumulate harmful somatic mutations, and how fast?

Fifteen Zinfandel grapevine clones carried putatively harmful somatic mutations [31], yet in eight plant species perennials accumulated fewer mutations per unit time in shoot meristems than root tips [29]. Studies report a low number of fixed somatic mutations in a 234-year-old oak [56], only a tenfold higher per-generation rate than *Arabidopsis* in a 100-times-larger *Eucalyptus melliodora* tree [57], lower per-year somatic rates than annuals in a *Populus trichocarpa* tree with stems evolving independently for 330 years [58], and life-span-independent germline replications in *Arabidopsis* [59]. Sampling clonal crops of known age could help clarify accumulation rates.

### 18.10.5 Does the drift barrier set the lower limit of the mutation rate, or only part of it?

Mutation rates scale negatively with Ne and coding DNA in microbes [6] and with long-term Ne across vertebrates [15]. In *Escherichia coli*, rapid bidirectional rate shifts occurred as early as 59 generations, broadly consistent with the drift-barrier hypothesis while indicating that positive selection may promote mutator genotypes [60]. Theory also suggests that intermolecular binding interfaces meander under drift once critical recognition is maintained [52]. Separately, spontaneous mutation rate varies plastically with population density across domains of life, with up to 23-fold lower rates at higher densities in bacteria and eukaryotes [61], and five laboratories analysing one rhesus macaque pedigree reported almost a twofold spread in estimates [38]. Standardised multi-species estimates separating drift, plasticity and fidelity costs could help clarify how much of the lower limit the drift barrier sets.

### 18.10.6 Is there evidence for mutational hazard in plant genomes?

Mutational-hazard theory links extra non-coding DNA to small Ne [8], yet phylogenetic reanalysis of Lynch and Conery’s dataset removed every significant association with Neu [22]. In plant mitochondria, two *Silene* species pair high mutation rates with 6.7 and 11.3 Mb genomes [23], DNA repair offers an alternative account [24], and *Silene noctiflora* populations differ by 19 entire chromosomes filled with presumably dispensable sequence [54]. Across 101 seed-plant species, repeat turnover shifts above about 10 Gbp so the largest genomes are only about 55% repetitive [63], whereas data from birds and mammals provide evidence for an "accordion" model of transposable element expansion counteracted by large segmental deletions [64]. Phylogenetically controlled tests pairing nuclear Ne with repeat and deletion dynamics across plants could help clarify whether mutational hazard shapes plant genome size.

### 18.10.7 Can mutation bias evolve under selection at all?

In *Arabidopsis thaliana*, Monroe and colleagues reported lower rates in gene bodies and essential genes [25], whereas Liu and Zhang attributed the extra mutations to sequencing errors in polynucleotide tracts and saw no such pattern in yeast or humans [26]. Using SNV variation as a proxy, mutation spectra differ among species and human populations, including a European TCC → TTC burst about 15,000 to 2000 years ago, perhaps due to a genetic modifier [39]. Human data reveal nine germline mutational components [41], spectra change across 10 primate species [42], and *Escherichia coli* shows rapid evolution of mutation rate and spectrum [60]. Genomic G + C composition is strongly driven by mutation bias yet substantially modified by direct selection and/or biased gene conversion [62]. Mapping mutational modifiers and testing their fitness effects could help clarify whether selection shapes mutation bias.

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
