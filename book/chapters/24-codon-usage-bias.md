# Chapter 24. Codon usage bias

**Status: Codon usage set by a balance of selection, mutation and drift, with translational selection in highly expressed genes of large populations, Verified; translational selection as the main force in plants and other species with small populations, Partly verified.** Synonymous codons are not used equally. In bacteria, yeast and *Drosophila*, highly expressed genes favour codons matched to abundant tRNAs, and bias strength tracks effective population size and growth rate as predicted by the selection–mutation–drift model. Across species, mutation bias accounts for much of the variation; in mammals and many plants, GC-biased gene conversion exerts strong control over codon choice. Translational selection is detectable in plants, yet it stays weak overall and weakens further in selfers.

Related notes in this repository: [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md), [hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md), [gc-biased-gene-conversion](../../theories/gc-biased-gene-conversion/THEORY.md), [codon-usage-selection-mutation-drift](../../theories/codon-usage-selection-mutation-drift/THEORY.md).

## 24.1 Statement and history

### 24.1.1 Statement of the theory

Bulmer formalised the selection–mutation–drift theory around a simple balance: in a finite population, mutation pushes against selection, and highly expressed genes show steeper bias because pressure for efficient translation is stronger there [6]. In his haploid model, when mutation is rare relative to population size, the preferred codon reaches an equilibrium frequency of P = v e^(2Ne s) / (v e^(2Ne s) + u), where s denotes the selective disadvantage of the unpreferred codon, u is the mutation rate from preferred to unpreferred, and v is the reverse rate (Figure 24.3) [6]. Diploids follow the same algebra. Under semi-dominant selection, replacing 2Ne s with 4Ne s leaves the expression intact. Equilibrium depends on the ratio u/v and on Ne s; without selection, P settles at the mutational expectation v/(u + v) [6].

Akashi linked this bias directly to fidelity: in *Drosophila melanogaster*, preferred codons occur more often at amino-acid-conserved positions, pointing to selection for translational accuracy [7]. Synonymous sites are weakly selected. Codon bias is therefore maintained by a balance among selection, mutation and drift [8], with equilibrium frequency governed by effective population size Nₑ, selective advantage s, and mutation rates between synonymous states (Figure 24.2) [6]. A Bayesian population-genetic model, ROC SEMPPR, goes a step further by separating codon-specific mutation biases from selection against translational inefficiency by gene and by codon from genomic data alone [41]. Applied to *Saccharomyces cerevisiae* S288c, it showed that for particular amino acids codon usage in highly expressed genes can remain largely driven by mutation bias, so failing to account for mutation bias can misidentify an optimal codon [41].

### 24.1.2 History and key papers

The earliest codon catalogues revealed consistent synonymous choices among genes from the same or closely related genomes; Grantham and colleagues framed this as the genome hypothesis, proposing that each genome runs its own “system” for choosing codons [1]. Ikemura soon supplied a molecular correlate in *Escherichia coli*, where codon frequencies correlate with the abundance of corresponding tRNAs and optimal-codon use tracks each gene’s production level closely [2]. Yeast fits the same expression-dependent pattern. Ikemura attributed the difference in synonymous codon choice between *E. coli* and *Saccharomyces cerevisiae* to differences in their pools of isoaccepting tRNAs [3]. Cluster analysis in yeast cleanly separated highly expressed genes, with far more extreme preferences, from weakly expressed ones [4], while theory showed that modest selective differences can generate extreme bias in particular genes [5]. Quantitative indices soon followed. Sharp and Li defined the codon adaptation index, scoring a gene by how closely its codons match a highly expressed reference set from the same species [33]. Wright defined the effective number of codons, Nc, spanning 20 when each amino acid uses a single codon to 61 under equal usage, and proposed plotting Nc against GC content at synonymous sites [34].

Bulmer’s population-genetic model [6] and Akashi’s test of translational accuracy in *Drosophila melanogaster* [7] gave weak selection at synonymous sites a quantitative framework [8]. Akashi next compared polymorphism and divergence at silent sites in *Drosophila*, treating synonymous changes as a widespread class of weakly selected mutations [69]. Two major reviews later consolidated the field. Hershberg and Petrov surveyed the evidence that selection, mutation and drift jointly maintain codon bias and that preferred codons appear to be translated more accurately or efficiently [8]. Plotkin and Kudla reviewed causes and consequences across taxa, covering synonymous-mutation effects that extend beyond translation [29].

In 2011, Shah and Gilchrist integrated a nested model of protein translation with population genetics to estimate codon-specific mutation rates and elongation times quantitatively [40]. In *Saccharomyces cerevisiae*, selection for efficient ribosomal usage, genetic drift and biased mutation explained nearly all gene-level variation in codon usage bias, giving a correlation of 0.96 between observed codon counts within individual genes and model predictions [40]. Sequence-only inference came next. Gilchrist and colleagues developed ROC SEMPPR to estimate gene expression alongside codon-specific mutation bias and translational inefficiency from genomic data alone [41].

## 24.2 What the theory predicts

### 24.2.1 Expression

Highly expressed genes should use more preferred codons (Figure 24.2) [4, 6]. Because the codon adaptation index is built from a highly expressed reference set, high-scoring genes should likewise concentrate among highly expressed genes [33]. Recoding highly expressed *Escherichia coli* genes tested an alternative reading: their codon bias supports translation across the rest of the proteome [57]. Mammalian tissues behave differently. Across human and mouse tissues, codon-driven translational efficiency remained stable across cell states [56].

### 24.2.2 tRNA match

Preferred codons should match the most abundant tRNAs [2, 9]. The effect extends beyond single genes. Altering the codon bias of highly expressed *E. coli* genes affected how other genes were translated in proportion to their codon demand, suggesting that such bias preserves translational integrity for the rest of the proteome [57].

![Figure 24.5](../figures/ch24/fig24_5_codon_usage_trna_translation_selection.png)

**Figure 24.5. Codon usage bias: translational selection versus mutation bias and gBGC.** (a) Translational selection on synonymous codons [2, 3, 4, 7, 19]. Highly expressed genes are enriched for preferred codons matching abundant charged tRNAs, supporting faster elongation, higher translational accuracy, fewer misfolded proteins, and lower ribosome sequestration (stronger selection s). Lowly expressed genes carry a mix of rare, unpreferred, and common codons decoded by scarcer tRNAs, leading to slower elongation, ribosome pausing, and higher misincorporation risk under weak selection where genetic drift and mutation dominate. (b) Balance of evolutionary forces shaping observed synonymous codon frequencies [6, 8, 10, 13]. Translational selection (Ne·s, strongest in highly expressed genes and large-Ne species) competes with genome-wide mutational bias (AT vs. GC) and recombination-driven GC-biased gene conversion (gBGC, which raises GC3 in high-recombination regions independent of translation). Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [2, 3, 4, 6, 7, 8, 10, 13, 19].

### 24.2.3 Population size

Effective population size sets the ceiling on selection. Selection on codons should be stronger in species with large effective population sizes and weaker in small or selfing populations [10, 11].

### 24.2.4 Polymorphism

Mutations from unpreferred to preferred codons should segregate at higher frequencies than reverse changes [12, 13]. Polymorphism-to-divergence ratios should diverge as well. In *Drosophila simulans*, unpreferred synonymous changes should exhibit a higher ratio of polymorphism to divergence than preferred changes [69].

### 24.2.5 Mutation floor

In weakly expressed genes, codon usage should follow mutation bias and base composition [13, 14]. Stronger bias lowers the effective number of codons. A low Nc on its own, however, never reveals which codon is preferred [34].

## 24.3 Evidence for

### 24.3.1 Microbes

Selected codon usage bias in bacteria correlates closely with growth rate, and optimal-codon allele frequency spectra fit an equilibrium model; highly expressed *E. coli* genes experience persistent strong selection, whereas weakly expressed ones face very weak selection [13]. Genome architecture sets the broader scale. Across 126 genomes, tRNA gene redundancy and genome size jointly determine how strongly translational selection acts [15].

### 24.3.2 Animals

In *Drosophila*, selection favours preferred codons while mutation leans towards unpreferred ones, with stronger selection on shorter and more highly expressed genes [12]. Akashi tested this signal through polymorphism and divergence. In *D. simulans*, unpreferred synonymous changes showed a higher polymorphism-to-divergence ratio, giving an estimated selection intensity of Nes = −2.3 with a mid-95% interval from −3.6 to −1.3 [69]. *D. melanogaster* carried an excess of unpreferred fixations, pointing to weaker selection at synonymous sites along that lineage [69]. Deep population sequencing indicates that selection on preferred codons spans weak to strong regimes, with strong selection acting on 10–20% of synonymous sites in preferred codons [16]. Across 30 animal species, translational selection works where effective population size is large and fails where it is small, matching the prediction of nearly neutral theory [10].

### 24.3.3 Mechanisms

In yeast, preferred codons are not decoded faster than unpreferred ones; matching codon usage to cognate tRNA concentrations is what optimises translational efficiency [17]. Codon optimality also acts as a major determinant of mRNA stability [18]. Drummond and Wilke found conserved covariation among sequence evolution, codon usage and mRNA level in *E. coli*, yeast, worm, fly, mouse and human [19]. Molecular simulations showed that selection against misfolded proteins generated by translation errors can produce that covariation, explaining how expression, codon usage and evolutionary rate covary across taxa [19]. A slow translation “ramp” at the start of genes may reduce ribosomal traffic jams [20]. These effects extend well into metazoans. Codon composition shapes maternal mRNA clearance in zebrafish, *Xenopus*, mouse and *Drosophila* as well as expression across human tissues [52], and translation affects mRNA stability in a codon-dependent manner in human cells [51].

### 24.3.4 Plants

In *Arabidopsis thaliana*, codon preferences align with the relative abundance of isoaccepting tRNAs and track gene expression [9]. Across five *Populus* species, codon bias correlates with expression independently of base composition [21]. Population transcriptomes from 11 angiosperms show optimal-codon frequency rising with expression in all 11 species (Figure 24.1) [22]. Yet neutral processes still dominate the baseline. Across 15 eudicots, 4 monocots and 2 mosses, neutral forces appeared to underlie most codon bias alongside evidence of selection for optimal translational efficiency and mRNA folding [68].

## 24.4 Evidence against, and difficulties

### 24.4.1 Mutation between species

Much of the variation in codon usage among bacterial species appears to stem from biased mutation [13]. Mutation alone still falls short. Because bacterial mutation is consistently biased towards AT, the GC content of bacterial genomes cannot come from mutation alone [14]. Across broader taxa, genomic G + C composition is strongly driven by mutation bias yet substantially modified by direct selection and/or biased gene conversion, leaving G + C at fourfold redundant sites consistently above the neutral expectation [39].

### 24.4.2 gBGC in mammals

Human synonymous codon usage does not track tRNA abundance. Instead, recombination drives large-scale GC variation through GC-biased gene conversion, accounting for 70% of the variance among human genes [23]. Across animals broadly, gBGC is the main force setting the fate of AT↔GC mutations [10]. Because synonymous mutations affect cellular processes in all taxa, Plotkin and Kudla argued that any correlation between codon usage and GC content in mammals must be weighed against both translational selection and competing forces such as gBGC (Figure 24.4) [10, 23, 29].

### 24.4.3 gBGC in plants

Across those 11 angiosperms, gBGC acts widely at synonymous sites and outweighs selection [22]. In rice, between-gene differences in codon usage correlate tightly with GC content, reflecting a rapid GC surge in some genes [24]. Grasses compound the problem. Because most preferred codons in grasses end in G or C, translational selection and gBGC remain thoroughly confounded [25].

### 24.4.4 Other effects of synonymous sites

In an *E. coli* library of synonymous GFP variants, codon bias failed to correlate with expression; mRNA folding near the ribosome-binding site explained over half the variance in protein level [26]. In *Neurospora*, codon usage alters expression primarily through transcription [27], while in mammals certain synonymous changes disrupt splicing or mRNA stability [28]. Translation is only one of many cellular processes affected by synonymous mutations [29]. Local RNA structure also constrains synonymous sites. In *E. coli* *infA*, codon substitutions far from the start proved deleterious whenever they perturbed native 5′ RNA conformation [58]. In human reporters, splicing boosted expression of AT-rich synonymous variants partly by promoting cytoplasmic mRNA localisation [59].

Shen and colleagues built 8,341 yeast mutants across 21 endogenous genes and reported that 75.9% of synonymous mutations significantly reduced fitness relative to the wild type, yielding a distribution of fitness effects similar to that of nonsynonymous mutations [70]. The claim drew swift methodological criticism. Kruglyak and colleagues argued that the data did not support it, pointing to missing matched wild-type controls for each edited background, the treatment of technical replicates as biological replicates, and validation assays lacking biological replicates [71]. Shen and colleagues subsequently sequenced constructed mutants, found no CRISPR/Cas9 off-target edits, and reported that most synonymous mutations stayed strongly non-neutral after running the critics’ proposed experiment [72]. Even if laboratory fitness effects of this magnitude hold, they constitute a separate claim from the population-genetic pattern of codon bias in natural populations.

### 24.4.5 Measurement

Codon-bias indices absorb background base composition, and the original effective number of codons carries several known problems [30, 31]. Reference choice also shapes the score. The codon adaptation index depends directly on the highly expressed reference set chosen to score each codon [33]. By contrast, Nc quantifies unevenness across synonymous codons without naming which codon is favoured; plotting Nc against synonymous GC content tests whether observed bias exceeds the composition expectation [34].

## 24.5 Status and reasoning

### 24.5.1 Status label and its reasons

**Selection–mutation–drift balance with translational selection in large populations: verified. Translational selection as the main force in plants and small populations: partly verified.** In microbes and *Drosophila*, codon bias tracks expression, tRNA abundance and population size, and polymorphism data confirm ongoing selection [10, 12, 13, 16, 69]. Outside large populations, other forces take over. Mutation bias explains much of the divergence between species [13], human codon usage is explained mainly by gBGC [23], and gBGC outstrips detectable selection in plants [21, 22]. The laboratory report that most synonymous mutations in 21 yeast genes are strongly deleterious remains contested on experimental grounds [70, 71, 72], a debate separate from population-genetic evidence for weak selection on codon preference.

### 24.5.2 What would change the verdict

The current grades reflect an empirical divide. Selection on codon bias tracks expression and growth rate in bacteria [13], spans weak to strong intensities in *Drosophila* [16], and operates effectively in large-population animal species [10]; meanwhile, gBGC explains 70% of variance among human genes [23] and outweighs selection across 11 angiosperms [22]. Controlling for base composition, gBGC, mRNA folding and transcriptional effects would weaken the verified verdict for large populations if the excess of preferred codons in highly expressed genes vanished. For plants and small populations, separating GC-conservative from GC-changing polymorphisms could shift the partly verified verdict towards verified if translational selection proved dominant across diverse lineages, or towards rejected if selection shrank to negligible levels once gBGC and local mutation bias are removed.

## 24.6 Plants, crops and grapevine

### 24.6.1 Weak selection in plants

Across five *Populus* species, 25 codons from 18 amino acids are preferred, and the maximum likelihood estimate of synonymous selection in *P. tremula* is 4Nₑs = 0.720, firmly in the weak-selection regime [21]. Broader plant sampling tells a similar story. Across 15 eudicots, 4 monocots and 2 mosses, neutral forces appeared to underlie most codon bias alongside signals of translational and mRNA-folding selection, with monocots showing lower background compositional bias yet higher overall codon bias than dicots [68].

### 24.6.2 Selfing

Selfing erodes selection at synonymous sites. In the selfers *A. thaliana* and *Capsella rubella*, selection on synonymous codons is significantly weaker than in their outcrossing relatives, a drop not fully explained by mutational bias or biased gene conversion [11].

### 24.6.3 Grasses and rice

Codon usage in rice is strongly heterogeneous and tracks GC content [24]. Within *Oryza*, expression correlates positively with third-position GC content, pointing to selection for codons ending in G or C alongside gBGC [25]. Both forces act together. Recombination and selection for GC-rich codons linked to high translation efficiency jointly shape GC content across rice coding regions [32].

### 24.6.4 Grapevine

In grapevine (*Vitis vinifera*), optimal-codon frequency rises with expression (Figure 24.1), and the direction-of-selection statistic for unpreferred-to-preferred changes correlates significantly with expression [22]. Even perennial crops retain this signature. Grapevine stands among the perennial crops where translational selection is detectable, although gBGC remains the stronger force [22].

## 24.7 How to test it with public data

### 24.7.1 Data

Three public data types suffice for a test. One needs coding sequences and expression data for a species (for example RNA-seq in RPKM) [22], population polymorphism data with an outgroup [10, 12], and genomic tRNA gene counts [15].

### 24.7.2 Tools

Standard metrics include the codon adaptation index [33] and the effective number of codons [34] together with its improved implementation [31], supplemented by CAIcal for codon adaptation measures [35] and corrections for background base composition [30]. Each metric captures a different quantity. The codon adaptation index scores each codon from a highly expressed reference set and then scores a gene from the codons it uses [33], whereas Nc runs from 20 to 61 and can be plotted against GC content at synonymous sites [34].

### 24.7.3 Analysis

(1) Identify preferred codons as those enriched in highly versus weakly expressed genes after controlling for local GC content [21, 24]. (2) Plot preferred-codon frequency against expression [22]. (3) Compare site frequency spectra for unpreferred-to-preferred and preferred-to-unpreferred mutations, splitting GC-conservative from GC-changing changes so gBGC is not mistaken for selection [10] (Figure 24.4). Three scripts reproduce the chapter’s conceptual plots. [`scripts/ch24_codon_usage_figures.py`](../scripts/ch24_codon_usage_figures.py) computes expected preferred-codon frequencies under the selection–mutation–drift model (Figure 24.2), [`scripts/fig24_3_bulmer_equilibrium.py`](../scripts/fig24_3_bulmer_equilibrium.py) plots Bulmer’s equilibrium frequency against scaled selection (Figure 24.3), and [`scripts/fig24_4_separating_forces.py`](../scripts/fig24_4_separating_forces.py) draws the three evolutionary forces and the observations that separate them (Figure 24.4).

### 24.7.4 What would refute it

The falsification test is straightforward. Finding no relation between codon preference and either expression or tRNA abundance in species with large populations once base composition and gBGC are controlled would refute the theory.

## 24.8 Recent discoveries, 2015–2026

### 24.8.1 Non-random mutation and codon bias

Mutation-accumulation surveys in *Arabidopsis thaliana* show that mutation is not uniform across genomic features. Following 25 generations of single-seed descent in the *A. thaliana* reference accession, Weng and colleagues estimated a haploid single-nucleotide mutation rate of 6.95 × 10⁻⁹ (SE ± 2.68 × 10⁻¹⁰) per site per generation, rising in transposable elements and centromeric regions, alongside an indel rate of 1.30 × 10⁻⁹ (± 1.07 × 10⁻¹⁰) per site per generation [37]. Among 1,694 unique single-nucleotide mutations, 389 (23%) coincided with 1001 Genomes biallelic SNPs (289, or 17%, identical), and 96 of 329 indels (29%) overlapped natural indels (16, or 5%, identical), well above expectation and indicative of site-to-site rate heterogeneity [37]. Rates also drop inside genes. Drawing on larger *A. thaliana* surveys, Monroe and colleagues observed mutation frequency cut in half inside gene bodies and reduced by two-thirds in essential genes, with epigenomic and physical features explaining over 90% of variance in mutation bias surrounding genes [36]. Local mutation frequencies predicted polymorphism patterns in natural *Arabidopsis* accessions (r = 0.96), and genes under stronger purifying selection mutated more slowly [36]. How far this pattern extends beyond *A. thaliana* awaits direct mutation surveys in other taxa.

Across three species, Cano and colleagues demonstrated that the mutation spectrum proportionally influences which changes fix during protein sequence adaptation [38]. Long and colleagues found that genomic G + C composition is strongly driven by mutation bias yet substantially modified by direct selection and/or biased gene conversion, leaving G + C at fourfold redundant sites consistently elevated above the neutral expectation [39]. Neither study measured translational selection on synonymous codons, yet both warn that assuming uniform mutation across genes could confound codon-bias analyses. Mechanistic models address this separation directly. In 2011, Shah and Gilchrist modelled *Saccharomyces cerevisiae* codon usage from selection for efficient ribosomal usage, drift and biased mutation in a framework suited to organisms with high-throughput expression datasets [40]. In 2015, Gilchrist and colleagues introduced ROC SEMPPR, a Bayesian population-genetic model that recovers codon-specific mutation biases, translational inefficiencies and expression from genomic data alone; in *S. cerevisiae* S288c, its estimates tracked mutation-accumulation, tRNA-based pausing and expression datasets closely while showing that codon usage for particular amino acids in highly expressed genes can remain largely driven by mutation bias [41].

In 2022, Shen and colleagues reported that most synonymous mutations across 21 yeast genes significantly lowered laboratory fitness [70]. Kruglyak and colleagues countered that the experimental design could not support that conclusion [71]; Shen and colleagues responded with further measurements after sequencing mutants and repeating the assay with matched controls [72]. That laboratory debate stays open. Even if most synonymous mutations prove to have large fitness effects under assay conditions, the answer does not by itself replace population-genetic tests of codon bias.

### 24.8.2 Deep models predict expression from sequence

Deep neural networks have sharpened direct prediction of transcriptional and translational output from sequence. In large mammalian genomes, Kelley and colleagues used convolutional neural networks to predict cell-type-specific epigenetic and transcriptional profiles from DNA sequence alone, with variant predictions aligning well with causal human eQTL variants [44]. Agarwal and Shendure built Xpresso, a convolutional model using only promoter sequences and mRNA-stability features, which explained 59% and 71% of variation in steady-state mRNA levels in human and mouse, respectively, with promoter-proximal CpG dinucleotides strongly predicting transcriptional activity [43]. Sequence context soon stretched much further. Integrating DNA up to 100 kb away, Avsec and colleagues built Enformer, improving expression and variant-effect prediction and inferring enhancer–promoter interactions straight from DNA sequence [42].

Other models focus solely on non-coding sequence. In *Saccharomyces cerevisiae*, Cuperus and colleagues trained a convolutional neural network on half a million random 50-nucleotide 5′ UTRs to predict protein expression from Kozak composition, upstream open reading frames and secondary structure [45]. In humans, Sample and colleagues paired polysome profiling of 280,000 randomised 5′ UTRs with deep learning to predict ribosome loading across 35,212 truncated 5′ UTRs and 3,577 natural variants [46]. Also in *S. cerevisiae*, Vaishnav and colleagues used millions of random promoter sequences to learn sequence-to-expression models and study regulatory evolution [48].

Two lines of work address coding sequences more directly. Across over 20,000 mRNA datasets from 7 model organisms ranging from bacteria to human, Zrimec and colleagues predicted up to 82% of transcript-level variation from DNA sequence, proposing that co-evolution across coding and non-coding regions defines expression levels [47]. In protein engineering, Outeiral and Deane trained language models on codons instead of amino acids and outperformed published protein language models, including some with over 50 times more parameters, on species recognition, transcript and protein abundance prediction, and melting point estimation [50]. Predictive accuracy does not guarantee causal understanding. Benchmarking human transcription models against two observational studies and five deep perturbation assays, Karollus and colleagues found that while Enformer largely captures causal promoter determinants, models fail to capture causal effects of distal enhancers [49]. None of these studies tests selection on codon usage; settling how far deep models recover causal regulatory logic will require perturbation experiments spanning coding and non-coding sequences.

## 24.9 Common mistakes

Four recurring errors distort codon-bias analyses. Treating codon bias as evidence of selection without controlling for base composition is the most basic [24, 30]. Analysing GC-ending codons while ignoring gBGC creates a closely related confound [10, 23]. Two further pitfalls involve neutrality and stationarity: assuming synonymous sites are neutral when using them to estimate mutation rates or dN/dS [28], and assuming codon usage stays at equilibrium after a change in population size [12].

## 24.10 Open questions

### 24.10.1 What determines which codons are preferred, and why are C- and T-ending codons often preferred in animals?

Codon bias reflects a balance of selection, mutation and drift [8], yet the evolutionary origin of which codons become preferred remains unclear. Animals present an obvious tension. C- and T-ending codons are often preferred across animals even while gBGC dominates AT↔GC evolution [10]. Genome-wide comparisons nonetheless show G + C at fourfold redundant sites consistently elevated above the neutral expectation through selection and/or biased gene conversion [39]. Untangling preferred-codon identity demands joint analyses of tRNA repertoires, local mutation spectra and gBGC across diverse animal lineages.

### 24.10.2 How much strong selection acts on synonymous sites?

Deep population sequencing in *Drosophila melanogaster* uncovered selection spanning weak to strong intensities, with strong selection acting on 10–20% of synonymous sites in preferred codons [16]. In *Saccharomyces cerevisiae*, mechanistic models combining translation with population genetics, fitted to expression data in 2011 [40] and to genomic data alone in 2015 [41], estimated codon-specific selection and mutation parameters. How widespread strong synonymous selection is elsewhere remains unknown. Answering that question calls for deep polymorphism surveys across species that differ widely in effective population size.

### 24.10.3 Through which processes, translation, mRNA stability or transcription, do codons affect fitness?

Codon optimality acts as a major determinant of mRNA stability [18], whereas codon usage in *Neurospora* alters expression mainly through transcription [27]. Codon composition shapes maternal mRNA clearance in zebrafish, *Xenopus*, mouse and *Drosophila* alongside expression across human tissues [52]. Human cells reveal still more pathways. Translation affects mRNA stability in a codon-dependent manner [51], instability-associated codons carry longer A-site dwell times [54], GC3- and GC-dependent regulation engages ILF2 and ILF3 [55], and splicing promotes cytoplasmic localisation of AT-rich reporter mRNAs [59]. Partitioning their relative fitness contributions requires measuring these mechanisms together within single species.

### 24.10.4 How large is translational selection in long-lived perennial crops?

Synonymous selection in *Populus tremula* is weak (4Nₑs = 0.720) [21], while in grapevine (*Vitis vinifera*) both optimal-codon frequency and the direction-of-selection statistic increase with expression even as gBGC exerts a stronger pull [22]. Broader surveys across 15 eudicots, 4 monocots and 2 mosses likewise suggest that neutral forces underlie most codon bias alongside signals of translational and mRNA-folding selection [68]. Long-lived woody species remain sparsely sampled. Estimating translational selection accurately in perennials will take population-genomic datasets across more woody crops that split GC-conservative from GC-changing polymorphisms.

### 24.10.5 How strong is translational selection in plants?

Translational selection is detectable in plants, yet its strength relative to mutation bias and gBGC remains uncertain across clades. Codon preferences track tRNA abundance and expression in *Arabidopsis thaliana* [9] and correlate with expression independently of base composition across five *Populus* species, with 4Nₑs = 0.720 in *P. tremula* [21]. Across 11 angiosperms, optimal-codon frequency rises with expression even where gBGC exceeds selection [22], while selfing *A. thaliana* and *Capsella rubella* show weaker selection than outcrossing relatives [11]. Surveys of 15 eudicots, 4 monocots and 2 mosses point to neutral forces behind most bias alongside translational and mRNA-folding selection [68]. Mating system and lineage effects remain entangled. Joint analyses of polymorphism, expression and tRNA pools across varied mating systems and clades are needed to gauge how strong plant translational selection really is.

### 24.10.6 Does codon choice affect protein folding through the speed of translation?

Mistranslation-induced misfolding [19] and slow initial ramps [20] tie codon choice to protein synthesis, yet how broadly elongation speed governs folding stays open. Preferred codons were not translated faster in yeast [17]; in 2013, however, Pechmann and Frydman mapped conserved optimal and non-optimal codons onto polypeptide secondary structure across ten yeast species [64]. Direct elongation assays linked codon speed to co-translational folding and function in *Neurospora* [61] and to protein structure and function in *Drosophila* [62]. Single-gene perturbations sharpen the case. Synonymous variants shifted the folding and conformation of mammalian gamma-B crystallin [66] and disrupted folding of a single essential enzyme *in vivo*, impairing growth [65], while codon-speed proxies associate with conserved folding intermediates across prokaryotic genomes [63]. Testing how generally this operates will require measuring elongation and folding across endogenous genes.

### 24.10.7 How can mutational and selective contributions to codon bias be separated?

Disentangling mutation bias, gBGC and selection stays difficult because all three shift base composition. In bacteria, much interspecific variation appears rooted in biased mutation [13], even though bacterial mutation is consistently AT-biased [14]. In humans, gBGC explains 70% of variance [23], and across animals it dominates AT↔GC mutations [10]; genomic G + C composition reflects mutation bias reshaped by direct selection and/or biased gene conversion [39]. Non-uniform mutation complicates matters further. In *Arabidopsis thaliana*, *de novo* mutations appear non-uniformly distributed [37] and occur less often in gene bodies and essential genes [36]. Mechanistic models, including the 2011 framework [40] and ROC SEMPPR [41], already estimate codon-specific mutation and selection parameters in *Saccharomyces cerevisiae*. Pairing such models with direct mutation-accumulation maps and GC-conservative polymorphism spectra across taxa offers a route to isolating each force.

## Figures

![Figure 24.1](../figures/ch24/published/clement2017_fig3.png)

**Figure 24.1.** Relationship between the frequency of optimal codons (FOP) and expression in the 11 studied species. For each species, genes have been split into eight categories of expression (based on RPKM) of same size and the mean FOP for each category is plotted with its 95% confidence interval. Reproduced unchanged from Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLoS Genetics* 13:e1006799, Figure 3. https://doi.org/10.1371/journal.pgen.1006799. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 24.2](../figures/ch24/fig24_2_codon_selection.png)

**Figure 24.2.** (a) Expected frequency of the preferred codon for a two-codon amino acid as a function of relative expression, under the selection–mutation–drift model of Bulmer (1991). Mutation to the unpreferred codon is twice as frequent as the reverse, and the advantage of the preferred codon is s = 10⁻⁷ times relative expression. Fop = 1 / (1 + 2e^(−4Ne·s)); curves for Ne = 10⁶, 2 × 10⁵ and 2 × 10⁴. The dotted line is the mutational expectation, 1/3. The values are illustrative. (b) What the model shows. Made with [`scripts/ch24_codon_usage_figures.py`](../scripts/ch24_codon_usage_figures.py); the calculation is deterministic.

![Figure 24.3](../figures/ch24/fig24_3_bulmer_equilibrium.png)

**Figure 24.3.** Bulmer’s equilibrium frequency of a preferred synonymous codon. (a) Haploid equilibrium P = v e^(2Ne s) / (v e^(2Ne s) + u) against scaled selection 2Ne s, for mutation bias u/v = 1, 2 and 4. Here u is the mutation rate from the preferred codon to the unpreferred codon and v is the reverse rate. The dashed line marks 2Ne s = 0, where P equals the mutational expectation v/(u + v). (b) The haploid formula, the diploid semi-dominant replacement of 2Ne s by 4Ne s, and the mutational floor. Made with [`scripts/fig24_3_bulmer_equilibrium.py`](../scripts/fig24_3_bulmer_equilibrium.py); the calculation is deterministic. The formula follows [6].

![Figure 24.4](../figures/ch24/fig24_4_separating_forces.png)

**Figure 24.4.** Separating mutation bias, translational selection and GC-biased gene conversion. (a) Three forces that change synonymous codon usage. (b) Observations used to separate them: weakly expressed genes for the mutational floor, a rise of preferred codons with expression after local GC is controlled, and a split between GC-conservative and GC-changing synonymous changes. Made with [`scripts/fig24_4_separating_forces.py`](../scripts/fig24_4_separating_forces.py). The distinctions follow [10, 13, 22].

## References

1. Grantham R, Gautier C, Gouy M, et al. (1980) Codon catalog usage and the genome hypothesis. *Nucleic Acids Research* 8:197. https://doi.org/10.1093/nar/8.1.197-c
2. Ikemura T (1981) Correlation between the abundance of Escherichia coli transfer RNAs and the occurrence of the respective codons in its protein genes: A proposal for a synonymous codon choice that is optimal for the E. coli translational system. *Journal of Molecular Biology* 151:389-409. https://doi.org/10.1016/0022-2836(81)90003-6
3. Ikemura T (1985) Codon usage and tRNA content in unicellular and multicellular organisms. *Molecular Biology and Evolution* 2:13-34. https://doi.org/10.1093/oxfordjournals.molbev.a040335
4. Sharp PM, Tuohy TMF, Mosurski KR (1986) Codon usage in yeast: cluster analysis clearly differentiates highly and lowly expressed genes. *Nucleic Acids Research* 14:5125-5143. https://doi.org/10.1093/nar/14.13.5125
5. Sharp PM, Li WH (1986) An evolutionary perspective on synonymous codon usage in unicellular organisms. *Journal of Molecular Evolution* 24:28-38. https://doi.org/10.1007/BF02099948
6. Bulmer M (1991) The selection-mutation-drift theory of synonymous codon usage. *Genetics* 129:897-907. https://doi.org/10.1093/genetics/129.3.897
7. Akashi H (1994) Synonymous codon usage in Drosophila melanogaster: natural selection and translational accuracy. *Genetics* 136:927-935. https://doi.org/10.1093/genetics/136.3.927
8. Hershberg R, Petrov DA (2008) Selection on Codon Bias. *Annual Review of Genetics* 42:287-299. https://doi.org/10.1146/annurev.genet.42.110807.091442
9. Wright SI, Yau CBK, Looseley M, et al. (2004) Effects of Gene Expression on Molecular Evolution in Arabidopsis thaliana and Arabidopsis lyrata. *Molecular Biology and Evolution* 21:1719-1726. https://doi.org/10.1093/molbev/msh191
10. Galtier N, Roux C, Rousselle M, et al. (2018) Codon Usage Bias in Animals: Disentangling the Effects of Natural Selection, Effective Population Size, and GC-Biased Gene Conversion. *Molecular Biology and Evolution* 35:1092-1103. https://doi.org/10.1093/molbev/msy015
11. Qiu S, Zeng K, Slotte T, et al. (2011) Reduced Efficacy of Natural Selection on Codon Usage Bias in Selfing Arabidopsis and Capsella Species. *Genome Biology and Evolution* 3:868-880. https://doi.org/10.1093/gbe/evr085
12. Zeng K, Charlesworth B (2009) Estimating Selection Intensity on Synonymous Codon Usage in a Nonequilibrium Population. *Genetics* 183:651-662. https://doi.org/10.1534/genetics.109.101782
13. Sharp PM, Emery LR, Zeng K (2010) Forces that influence the evolution of codon bias. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:1203-1212. https://doi.org/10.1098/rstb.2009.0305
14. Hershberg R, Petrov DA (2010) Evidence That Mutation Is Universally Biased towards AT in Bacteria. *PLoS Genetics* 6:e1001115. https://doi.org/10.1371/journal.pgen.1001115
15. dos Reis M (2004) Solving the riddle of codon usage preferences: a test for translational selection. *Nucleic Acids Research* 32:5036-5044. https://doi.org/10.1093/nar/gkh834
16. Machado HE, Lawrie DS, Petrov DA (2020) Pervasive Strong Selection at the Level of Codon Usage Bias in Drosophila melanogaster. *Genetics* 214:511-528. https://doi.org/10.1534/genetics.119.302542
17. Qian W, Yang JR, Pearson NM, et al. (2012) Balanced Codon Usage Optimizes Eukaryotic Translational Efficiency. *PLoS Genetics* 8:e1002603. https://doi.org/10.1371/journal.pgen.1002603
18. Presnyak V, Alhusaini N, Chen YH, et al. (2015) Codon Optimality Is a Major Determinant of mRNA Stability. *Cell* 160:1111-1124. https://doi.org/10.1016/j.cell.2015.02.029
19. Drummond DA, Wilke CO (2008) Mistranslation-Induced Protein Misfolding as a Dominant Constraint on Coding-Sequence Evolution. *Cell* 134:341-352. https://doi.org/10.1016/j.cell.2008.05.042
20. Tuller T, Carmi A, Vestsigian K, et al. (2010) An Evolutionarily Conserved Mechanism for Controlling the Efficiency of Protein Translation. *Cell* 141:344-354. https://doi.org/10.1016/j.cell.2010.03.031
21. Ingvarsson PK (2008) Molecular evolution of synonymous codon usage in Populus. *BMC Evolutionary Biology* 8:307. https://doi.org/10.1186/1471-2148-8-307
22. Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLOS Genetics* 13:e1006799. https://doi.org/10.1371/journal.pgen.1006799
23. Pouyet F, Mouchiroud D, Duret L, et al. (2017) Recombination, meiotic expression and human codon usage. *eLife* 6:e27344. https://doi.org/10.7554/eLife.27344
24. Wang HC, Hickey DA (2007) Rapid divergence of codon usage patterns within the rice genome. *BMC Evolutionary Biology* 7:S6. https://doi.org/10.1186/1471-2148-7-S1-S6
25. Muyle A, Serres-Giardi L, Ressayre A, et al. (2011) GC-Biased Gene Conversion and Selection Affect GC Content in the Oryza Genus (rice). *Molecular Biology and Evolution* 28:2695-2706. https://doi.org/10.1093/molbev/msr104
26. Kudla G, Murray AW, Tollervey D, et al. (2009) Coding-Sequence Determinants of Gene Expression in Escherichia coli. *Science* 324:255-258. https://doi.org/10.1126/science.1170160
27. Zhou Z, Dang Y, Zhou M, et al. (2016) Codon usage is an important determinant of gene expression levels largely through its effects on transcription. *Proceedings of the National Academy of Sciences* 113:E6117-E6125. https://doi.org/10.1073/pnas.1606724113
28. Chamary JV, Parmley JL, Hurst LD (2006) Hearing silence: non-neutral evolution at synonymous sites in mammals. *Nature Reviews Genetics* 7:98-108. https://doi.org/10.1038/nrg1770
29. Plotkin JB, Kudla G (2011) Synonymous but not the same: the causes and consequences of codon bias. *Nature Reviews Genetics* 12:32-42. https://doi.org/10.1038/nrg2899
30. Novembre JA (2002) Accounting for Background Nucleotide Composition When Measuring Codon Usage Bias. *Molecular Biology and Evolution* 19:1390-1394. https://doi.org/10.1093/oxfordjournals.molbev.a004201
31. Sun X, Yang Q, Xia X (2013) An Improved Implementation of Effective Number of Codons (Nc). *Molecular Biology and Evolution* 30:191-196. https://doi.org/10.1093/molbev/mss201
32. Jiang N, Yin D, Ou S, et al. (2026) Rapid GC content evolution in rice through GC-biased gene conversion and selection for translation efficiency. *Nature Communications* 17:8381. https://doi.org/10.1038/s41467-026-75279-z
33. Sharp PM, Li WH (1987) The codon adaptation index-a measure of directional synonymous codon usage bias, and its potential applications. *Nucleic Acids Research* 15:1281-1295. https://doi.org/10.1093/nar/15.3.1281
34. Wright F (1990) The ‘effective number of codons’ used in a gene. *Gene* 87:23-29. https://doi.org/10.1016/0378-1119(90)90491-9
35. Puigbò P, Bravo IG, Garcia-Vallve S (2008) CAIcal: A combined set of tools to assess codon usage adaptation. *Biology Direct* 3:38. https://doi.org/10.1186/1745-6150-3-38
[36] Monroe JG, Srikant T, Carbonell-Bejerano P, et al. (2022) Mutation bias reflects natural selection in Arabidopsis thaliana. *Nature* 602:101-105. https://doi.org/10.1038/s41586-021-04269-6
[37] Weng ML, Becker C, Hildebrandt J, et al. (2019) Fine-Grained Analysis of Spontaneous Mutation Spectrum and Frequency in Arabidopsis thaliana. *Genetics* 211:703-714. https://doi.org/10.1534/genetics.118.301721
[38] Cano AV, Rozhoňová H, Stoltzfus A, et al. (2022) Mutation bias shapes the spectrum of adaptive substitutions. *Proceedings of the National Academy of Sciences* 119:e2119720119. https://doi.org/10.1073/pnas.2119720119
[39] Long H, Sung W, Kucukyildirim S, et al. (2018) Evolutionary determinants of genome-wide nucleotide composition. *Nature Ecology & Evolution* 2:237-240. https://doi.org/10.1038/s41559-017-0425-y
[40] Shah P, Gilchrist MA (2011) Explaining complex codon usage patterns with selection for translational efficiency, mutation bias, and genetic drift. *Proceedings of the National Academy of Sciences* 108:10231-10236. https://doi.org/10.1073/pnas.1016719108
[41] Gilchrist MA, Chen WC, Shah P, et al. (2015) Estimating Gene Expression and Codon-Specific Translational Efficiencies, Mutation Biases, and Selection Coefficients from Genomic Data Alone ‡. *Genome Biology and Evolution* 7:1559-1579. https://doi.org/10.1093/gbe/evv087
[42] Avsec Ž, Agarwal V, Visentin D, et al. (2021) Effective gene expression prediction from sequence by integrating long-range interactions. *Nature Methods* 18:1196-1203. https://doi.org/10.1038/s41592-021-01252-x
[43] Agarwal V, Shendure J (2020) Predicting mRNA Abundance Directly from Genomic Sequence Using Deep Convolutional Neural Networks. *Cell Reports* 31:107663. https://doi.org/10.1016/j.celrep.2020.107663
[44] Kelley DR, Reshef YA, Bileschi M, et al. (2018) Sequential regulatory activity prediction across chromosomes with convolutional neural networks. *Genome Research* 28:739-750. https://doi.org/10.1101/gr.227819.117
[45] Cuperus JT, Groves B, Kuchina A, et al. (2017) Deep learning of the regulatory grammar of yeast 5′ untranslated regions from 500,000 random sequences. *Genome Research* 27:2015-2024. https://doi.org/10.1101/gr.224964.117
[46] Sample PJ, Wang B, Reid DW, et al. (2019) Human 5′ UTR design and variant effect prediction from a massively parallel translation assay. *Nature Biotechnology* 37:803-809. https://doi.org/10.1038/s41587-019-0164-5
[47] Zrimec J, Börlin CS, Buric F, et al. (2020) Deep learning suggests that gene expression is encoded in all parts of a co-evolving interacting gene regulatory structure. *Nature Communications* 11:6141. https://doi.org/10.1038/s41467-020-19921-4
[48] Vaishnav ED, de Boer CG, Molinet J, et al. (2022) The evolution, evolvability and engineering of gene regulatory DNA. *Nature* 603:455-463. https://doi.org/10.1038/s41586-022-04506-6
[49] Karollus A, Mauermeier T, Gagneur J (2023) Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. *Genome Biology* 24:56. https://doi.org/10.1186/s13059-023-02899-9
[50] Outeiral C, Deane CM (2024) Codon language embeddings provide strong signals for use in protein engineering. *Nature Machine Intelligence* 6:170-179. https://doi.org/10.1038/s42256-024-00791-0
[51] Wu Q, Medina SG, Kushawah G, et al. (2019) Translation affects mRNA stability in a codon-dependent manner in human cells. *eLife* 8:e45396. https://doi.org/10.7554/elife.45396
[52] Bazzini AA, del Viso F, Moreno‐Mateos MA, et al. (2016) Codon identity regulates mRNA stability and translation efficiency during the maternal‐to‐zygotic transition. *The EMBO Journal* 35:2087-2103. https://doi.org/10.15252/embj.201694699
[54] Narula A, Ellis J, Taliaferro JM, et al. (2019) Coding regions affect mRNA stability in human cells. *RNA* 25:1751-1764. https://doi.org/10.1261/rna.073239.119
[55] Hia F, Yang SF, Shichino Y, et al. (2019) Codon bias confers stability to human mRNAs. *The EMBO Reports* 20:e48220. https://doi.org/10.15252/embr.201948220
[56] Rudolph KLM, Schmitt BM, Villar D, et al. (2016) Codon-Driven Translational Efficiency Is Stable across Diverse Mammalian Cell States. *PLOS Genetics* 12:e1006024. https://doi.org/10.1371/journal.pgen.1006024
[57] Frumkin I, Lajoie MJ, Gregg CJ, et al. (2018) Codon usage of highly expressed genes affects proteome-wide translation efficiency. *Proceedings of the National Academy of Sciences* 115:E4940-E4949. https://doi.org/10.1073/pnas.1719375115
[58] Kelsic ED, Chung H, Cohen N, et al. (2016) RNA Structural Determinants of Optimal Codons Revealed by MAGE-Seq. *Cell Systems* 3:563-571.e6. https://doi.org/10.1016/j.cels.2016.11.004
[59] Mordstein C, Savisaar R, Young RS, et al. (2020) Codon Usage and Splicing Jointly Influence mRNA Localization. *Cell Systems* 10:351-362.e8. https://doi.org/10.1016/j.cels.2020.03.001
[61] Yu CH, Dang Y, Zhou Z, et al. (2015) Codon Usage Influences the Local Rate of Translation Elongation to Regulate Co-translational Protein Folding. *Molecular Cell* 59:744-754. https://doi.org/10.1016/j.molcel.2015.07.018
[62] Zhao F, Yu CH, Liu Y (2017) Codon usage regulates protein structure and function by affecting translation elongation speed in Drosophila cells. *Nucleic Acids Research* 45:8484-8492. https://doi.org/10.1093/nar/gkx501
[63] Jacobs WM, Shakhnovich EI (2017) Evidence of evolutionary selection for cotranslational folding. *Proceedings of the National Academy of Sciences* 114:11434-11439. https://doi.org/10.1073/pnas.1705772114
[64] Pechmann S, Frydman J (2013) Evolutionary conservation of codon optimality reveals hidden signatures of cotranslational folding. *Nature Structural & Molecular Biology* 20:237-243. https://doi.org/10.1038/nsmb.2466
[65] Walsh IM, Bowman MA, Soto Santarriaga IF, et al. (2020) Synonymous codon substitutions perturb cotranslational protein folding in vivo and impair cell fitness. *Proceedings of the National Academy of Sciences* 117:3528-3534. https://doi.org/10.1073/pnas.1907126117
[66] Buhr F, Jha S, Thommen M, et al. (2016) Synonymous Codons Direct Cotranslational Folding toward Different Protein Conformations. *Molecular Cell* 61:341-351. https://doi.org/10.1016/j.molcel.2016.01.008
[68] Camiolo S, Melito S, Porceddu A (2015) New insights into the interplay between codon bias determinants in plants. *DNA Research* 22:461-470. https://doi.org/10.1093/dnares/dsv027
[69] Akashi H (1995) Inferring weak selection from patterns of polymorphism and divergence at "silent" sites in Drosophila DNA. *Genetics* 139:1067-1076. https://doi.org/10.1093/genetics/139.2.1067
[70] Shen X, Song S, Li C, et al. (2022) Synonymous mutations in representative yeast genes are mostly strongly non-neutral. *Nature* 606:725-731. https://doi.org/10.1038/s41586-022-04823-w
[71] Kruglyak L, Beyer A, Bloom JS, et al. (2023) Insufficient evidence for non-neutrality of synonymous mutations. *Nature* 616:E8-E9. https://doi.org/10.1038/s41586-023-05865-4
[72] Shen X, Song S, Li C, et al. (2024) Further Evidence for Strong Nonneutrality of Yeast Synonymous Mutations. *Molecular Biology and Evolution* 41:msae224. https://doi.org/10.1093/molbev/msae224
