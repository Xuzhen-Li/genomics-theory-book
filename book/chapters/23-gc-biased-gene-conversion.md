# Chapter 23. GC-biased gene conversion

**Status: GC-biased gene conversion in mammals and birds, Verified; as a widespread force in eukaryotes and plants, Partly verified.** When a heterozygote carrying a G or C allele and an A or T allele recombines, heteroduplex mismatch repair can convert one allele into the other. If conversion favours G and C, those alleles enter more than half of the gametes. Where crossovers are frequent, this acts like weak selection for GC. GC-biased gene conversion (gBGC) explains the correlation between recombination and GC content in human and other mammalian genomes, the GC profile of birds, and many false signals of positive selection. Indirect evidence points to gBGC across many eukaryotes and plants, yet direct tetrad studies in plants and fungi find no net bias.

Related notes in this repository: [gc-biased-gene-conversion](../../theories/gc-biased-gene-conversion/THEORY.md), [gene-conversion](../../theories/gene-conversion/THEORY.md), [begun-aquadro-recombination-diversity](../../theories/begun-aquadro-recombination-diversity/THEORY.md), [hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md).

## 23.1 Statement and history

### 23.1.1 Statement of the theory

Nagylaki showed that biased gene conversion shifts allele frequencies in a large population much like natural selection: when conversion favours one allele over another, the disfavoured variant is pushed to low frequency, allowing populations to diverge [1]. Most such events probably occur during meiosis, where repair preferences at recombination-induced heteroduplex mismatches shape base composition across yeast, invertebrate, and mammalian genomes [2]. Building on this mechanism, Galtier and colleagues proposed that biased gene conversion explains the large-scale variation in mammalian GC content, the isochores [3]. In population-genetic terms, the population-scaled strength of conversion is B = 4Ne·b, where Ne is effective population size and b is the conversion bias. Mutation and conversion then set an equilibrium GC content. That equilibrium equals GC* = 1 / (1 + λe^(−B)), with λ denoting the ratio of G or C to A or T mutation relative to the reverse (Figure 23.2). Fitting mutation bias and polarisation error jointly recovers the same parameter B = 4Ne b from derived allele frequency spectra [11]. Across phylogenetically diverse genomes, mutation bias strongly drives genomic G + C composition, yet direct selection and/or biased gene conversion as a by-product still alter it substantially [61].

### 23.1.2 History and key papers

Substitution patterns supplied the decisive test. Across 14.3 Mb of primate noncoding DNA, the GC content towards which sequences evolve tracks local crossover rate closely [4]. Expanding the analysis to 1 Gb of primate noncoding DNA confirmed that equilibrium GC content correlates with crossover rate and tracks male crossover rate more tightly than female rate, ruling out selectionist models of isochores and pointing to biased gene conversion in recombination hotspots [5]. Duret and Galtier summarised the core evidence: AT/GC heterozygotes yield more GC than AT gametes, giving GC alleles an edge in high-recombination regions that both builds isochores and drives deleterious AT→GC mutations to fixation [6].

In 2014, an analysis of high-coverage whole-genome sequences from African hunter-gatherer and agricultural human populations with primate outgroups estimated a gene-conversion strength of Nb ≈ 0.05 to 0.09 [60]. A 2015 comparative review noted that evolving recombination maps and the association between larger population sizes and higher GC content both agree with the gBGC hypothesis [57]. In yeast, genome-wide tetrad maps detected a GC bias in converted sequences, with GC content 1.4% higher than expected at converted marker sites [74]. Selection and conversion still had to be separated jointly. Capra and colleagues fitted a combined model whose predicted tracts span about 0.3% of the human and chimpanzee genomes while accounting for 1.2% of human–chimpanzee nucleotide differences [69]. Kostka and colleagues pressed the same question on the fastest-evolving human loci, including HAR1, asking how much of that acceleration reflects gBGC instead of a change in selection [73].

## 23.2 What the theory predicts

### 23.2.1 GC follows recombination

Coding and noncoding DNA should respond alike. In both, equilibrium GC content should rise with local crossover rate (Figure 23.2) [4, 5].

### 23.2.2 Transmission bias

During meiosis in AT/GC heterozygotes, conversion tracts should transmit GC alleles more than half the time [7, 8]. Crossovers and non-crossovers need not share the same bias. In yeast, the distortion concentrates in crossovers [18], whereas at some human hotspots it is confined to non-crossovers [70] (Figure 23.3).

![Figure 23.5](../figures/ch23/fig23_5_gbgc_repair_bias_conversion_tract.png)

**Figure 23.5. GC-biased gene conversion (gBGC): recombination-driven transmission bias toward G and C.** (a) Mechanism inside a meiotic recombination heteroduplex [2, 6, 7, 8]. At a recombination hotspot, a double-strand break and strand invasion between heterozygous parental duplexes (G:C vs. A:T) form a heteroduplex conversion tract carrying a G:T or A:C mismatch. Meiotic mismatch repair resolves the mismatch preferentially toward G:C (>50%), producing a non-Mendelian excess of G:C gametes (3 G:C : 1 A:T) more often than the reverse (1 G:C : 3 A:T). (b) Population-genetic consequence [1, 4, 5, 6, 13, 20]. Local GC content rises alongside local recombination rate (r) across recombination hotspots, while the fixation probability (u) of AT→GC mutations is elevated above the neutral baseline and that of GC→AT mutations is depressed. Because gBGC acts with an effective selection-like parameter B = 4Ne·b, it drives AT→GC substitutions even for neutral or weakly deleterious variants and can mimic positive selection in substitution patterns. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [1, 2, 4, 5, 6, 7, 8, 13, 20].

### 23.2.3 Population size and mating

Demography and mating systems both scale gBGC. Its strength should grow with effective population size and outcrossing, and decline under selfing or asexuality [9, 10].

### 23.2.4 Footprints in polymorphism

Weak-to-strong (AT→GC) mutations should segregate at higher frequencies than strong-to-weak mutations [11]. The footprint reaches almost everywhere. In high-quality human genomic data, background selection and gBGC together affect as much as 95% of variants across synonymous sites and non-transcribed regions, biasing demographic inference strongly [54].

### 23.2.5 Interference with selection

Inside hotspots, gBGC should speed up substitution, pushing even protein-harming AT→GC changes forward and imitating positive selection [12, 13]. Fast evolution alone proves nothing about adaptation. A weak-to-strong excess in a rapidly evolving region is therefore insufficient evidence of adaptive change (Figure 23.4) [73].

## 23.3 Evidence for

### 23.3.1 Direct transmission in humans

Across 98 human meioses, non-crossover conversions transmitted GC alleles at 68% of AT/GC heterozygous sites [7]. Single-molecule sequencing of sperm crossovers at two hotspots likewise showed preferential GC transmission during crossing over, opposing the mutational bias of recombination [8]. A larger human study identifying 3,176 SNP and 61 indel conversions yielded a matching 67.6% GC bias at non-crossovers, with maternal conversions occurring 2.17 times as often as paternal ones [40]. Yet the two pathways can diverge sharply. At two sperm hotspots, non-crossovers spanning the central heterozygous marker transmitted G or C in 71% and 68% of events, while crossovers at the same markers hovered near 50% [70] (Figure 23.3).

### 23.3.2 Mammals

Among 33 mammalian genomes, third-codon-position GC evolution tracks body mass and genome size, matching gBGC expectations [14]. Across placental mammals, gBGC strength spans two orders of magnitude while scaling with effective population size and recombination rate, reaching its lowest values in apes [15]. Genome-wide human averages look modest. Overall human gBGC sits in the nearly neutral range, yet hotspot concentration subjects 1–2% of the genome to strong gBGC [11].

### 23.3.3 Birds and other vertebrates

Across 48 bird genomes, lineages with larger populations and shorter generations carry higher GC content at both coding and noncoding sites, and GC rises with recombination rate [16]. Broadening the comparison to 44 vertebrates, including reptiles, shows that karyotype governs third-codon-position GC content in line with gBGC [17]. Direct pedigree measurements concur. In a collared flycatcher pedigree, 267 non-crossover events displayed a 0.18 transmission bias favouring G and C over A and T [58]. Because finches lack PRDM9, their recombination localises to gene promoters and stays conserved over millions of years [59].

Chromosome architecture sharpens these gradients. Chicken microchromosomes and distal regions of macrochromosomes exhibit elevated substitution rates and stronger GC bias, consistent with biased gene conversion [75]. In the zebra finch, equilibrium GC content at third codon positions correlates with recombination rate, leaving subtelomeric genes (including genes on microchromosomes shorter than 15 Mb) more GC-rich than subcentromeric genes [76]. Across 8,423 genes in the Ficedula flycatcher lineage, weak-to-strong substitution rates climb with recombination while strong-to-weak rates drop, an opposing pattern expected under gBGC and not under Hill–Robertson interference alone [71].

### 23.3.4 Yeast and eukaryotes generally

Converted tracts in yeast tetrads showed a 1.4% GC increase over the marker sites involved in recombination [74], and GC over-transmission in yeast is specific to crossovers, pointing to mismatch repair [18]. Among 17 eukaryotes with a significant relation between GC content and chromosome size, 15 fit gBGC across all four major groups studied [19]. Causality can run the other way too. In the yeast *Saccharomyces cerevisiae*, constructing *URA3* gene variants with 63% GC content instead of 31% or 43% substantially raised mutation rates alongside mitotic and meiotic recombination rates [62].

### 23.3.5 Asexuals

Without meiosis, conversion stalls. Obligately asexual stick insects exhibit arrested gBGC compared with their sexual relatives [10].

### 23.3.6 Spurious selection

Human exons with accelerated evolution harbour clusters of weak-to-strong substitutions in zones of high male recombination [12]. Such bursts produce false positive-selection signals in genome scans [13]; in primates they also promote the fixation of deleterious amino acid changes [20], and in human populations they aid the spread of disease-causing alleles [21]. Among 202 human accelerated regions, 154 are best explained by acceleration without gBGC, 38 by gBGC alone, and 10 by both; HAR1 and HAR3 sit in the gBGC class [73] (Figure 23.4). Pathogenic variation clusters in the same tracts. Predicted gBGC segments show 2.4-fold and 1.9-fold enrichments for disease-associated polymorphisms across two catalogues of pathogenic sites [69].

Estimates of adaptive evolution suffer comparable distortion. Restricting counts to GC-conservative substitutions drops the estimated share of adaptive 0-fold changes from 48% to 22% in great tits and from 64% to 53% in zebra finches [72]. Across birds, the expected link between life-history traits and dN/dS emerges only after separating out changes affected by gBGC [22]. In six fowl species (Galloanserae) and six catarrhine primates, recombination and gBGC jointly decrease dN/dS, while gBGC inflates estimates of the adaptive substitution rate for AT→GC mutations [56].

## 23.4 Evidence against, and difficulties

### 23.4.1 No bias in tetrads

Whole-genome sequencing of complete tetrad products in *Saccharomyces*, *Neurospora*, *Chlamydomonas*, and *Arabidopsis* revealed wide differences in conversion rates (from 2% of markers converted in yeast to about 0.005% in the two plants), yet no significant net AT→GC bias in any species, even though three display a positive GC–recombination correlation [23]. In *Arabidopsis* tetrads, non-crossover conversions are very rare and short [24].

### 23.4.2 Recombination is also mutagenic

Human de novo mutations cluster near crossovers [25], and single sperm crossover molecules carry more de novo mutations than nonrecombinant ones, mostly C:G→T:A transitions, especially at CpG sites [8]. Correlation alone cannot prove conversion bias. Still, an analysis of more than 130,000 human de novo mutations showed that large-scale mutation-rate variation neither generates large-scale GC-content variation nor maintains human isochores [47].

### 23.4.3 Mutation can win

Mutation can outpace conversion. In rice, noncoding GC content correlates with recombination, yet GC content has declined in rice and its partly outcrossing wild progenitor, suggesting that mutation is stronger than gBGC there [26].

### 23.4.4 Selection on codons is confounded

Most preferred grass codons end in G or C, forcing analysts to rely on noncoding sites to separate gBGC from codon selection [27]. Animal datasets demand similar separation. Across 30 nonmodel animal species, splitting GC-conservative from GC-changing mutations detected translational selection in large-Ne taxa, whereas gBGC was widespread and acted as the main force governing the fate of AT↔GC mutations [55].

### 23.4.5 Fitness effects

By creating a fixation load independent of population size, gBGC can keep recessive deleterious mutations at intermediate frequencies [28]. That non-adaptive force is easy to mistake for selection. Across five human populations, derived alleles favoured by gBGC appear homozygous 42.2% to 62.8% more often than derived alleles at unbiased sites, raising the predicted burden of recessive disease [60]. Ignoring gBGC also inflates estimates of adaptive substitution, a bias that fitting a demographic model to neutral variants fails to remove [72].

## 23.5 Status and reasoning

### 23.5.1 Status label and its reasons

**gBGC in mammals and birds: verified. As a widespread force in eukaryotes and plants: partly verified.** Direct observations in human meioses and sperm establish transmission bias [7, 8], while substitution and polymorphism patterns across mammals and birds fit the model quantitatively [5, 11, 15, 16]. Comparative evidence points to gBGC in many eukaryotes [19], and population genomics detects it in most plant species studied [29]. Direct fungal and plant data complicate the picture. Tetrad sequencing in plants and fungi found no net bias [23], and mutation appears to dominate GC change in rice [26].

### 23.5.2 What would change the verdict

Human recombination is itself mutagenic [8, 25]. Verified status in mammals and birds would come under challenge if large samples of meioses showed no transmission bias and mutation fully explained recombination–GC correlations without conversion. Changing the partly verified status in eukaryotes and plants hinges on reconciling population-genomic signals with two counterexamples: tetrad studies that found no significant net AT→GC bias in *Saccharomyces*, *Neurospora*, *Chlamydomonas*, and *Arabidopsis* [23], and rice, where mutation appears stronger than gBGC [26]. Comparative results add further complications: across taxa, mutation bias drives G + C composition alongside direct selection and/or biased gene conversion [61]; in 30 animal species, gBGC strength was uncorrelated with Ne [55]; and GC heterogeneity can bias phylogenetic, selection, and codon-usage analyses [68]. Direct meiotic data combined with bias-corrected analyses will decide whether those verdicts shift.

## 23.6 Plants, crops and grapevine

### 23.6.1 Seed plants

Across more than 200 seed plants, genic GC content varies continuously from GC-poor, homogeneous genomes to GC-rich, heterogeneous ones, punctuated by several independent episodes of enrichment in which gBGC could play a significant role [30]. Joint effects of gene structure, recombination, and gBGC may explain most patterns of coding GC content in angiosperms [31]. Evidence also extends beyond nuclear chromosomes. Plastomes from eight cycad genera provided the first report of plastomic gBGC in seed plants, linking reduced substitution rates and GC-biased mutations in inverted repeats to gBGC [66].

### 23.6.2 Mating system

Selfing shrinks effective population size and effective recombination while depleting heterozygous sites, giving biased conversion towards GC fewer chances to act [9]. Rice species bear out that expectation. In *Oryza*, equilibrium GC content correlates positively with recombination at both third codon positions and noncoding sites, and the selfing species *O. sativa* and *O. glaberrima* carry lower equilibrium GC content than more outcrossing relatives [27]. That noncoding correlation is decisive: because most preferred grass codons end in G or C, a coding-only pattern could reflect selection on codon usage instead of gBGC [27].

### 23.6.3 Grapevine and perennial crops

Population transcriptomes across 11 angiosperms show synonymous base compositions far from mutation–drift equilibrium in most genomes, with widespread gBGC outweighing selection on codon usage [29]. Grapevine (*Vitis vinifera*) follows the same trajectory. As in most surveyed species, its direction-of-selection statistic for weak-to-strong changes rises with gene GC content, matching the signature expected under gBGC (Figure 23.1) [29].

### 23.6.4 Clonal propagation

gBGC acts solely through meiosis. Because a clonally propagated cultivar bypasses meiosis across generations of cuttings, gBGC stalls inside the clone just as in obligate asexuals [10]. The GC profile of grapevine was shaped by its sexual ancestors.

## 23.7 How to test it with public data

### 23.7.1 Data

Public datasets supply everything needed for a test. Analysts combine recombination maps or crossover datasets [24, 25], population polymorphism data paired with an outgroup for polarisation [11, 29], and genome alignments for substitution patterns [5].

### 23.7.2 Tools

Inference relies on two main modelling approaches. Population-genetic models jointly estimate gBGC, selection, and mutation bias from derived allele frequency spectra while accounting for polarisation errors [11, 29]; phylogenetic models track nonstationary base composition across trees [15, 22].

### 23.7.3 Analysis

Site-frequency spectra provide the first check. Counting weak-to-strong and strong-to-weak polymorphisms exposes gBGC when weak-to-strong changes shift towards higher frequencies [11]. At the substitution scale, noncoding equilibrium GC content can be correlated with local recombination rate [4, 27], while comparative contrasts pit selfing against outcrossing relatives or sexual against asexual lineages [10, 27]. Before reading dN/dS or the share of adaptive substitutions, GC-changing substitutions should be separated from GC-conservative ones [71, 72]. Equilibrium GC content under mutation bias and gBGC is computed by [`scripts/ch23_gbgc_figures.py`](../scripts/ch23_gbgc_figures.py) (Figure 23.2), whereas [`scripts/fig23_3_gc_transmission.py`](../scripts/fig23_3_gc_transmission.py) and [`scripts/fig23_4_har_gbgc_classes.py`](../scripts/fig23_4_har_gbgc_classes.py) draw published transmission shares and human accelerated region classes (Figures 23.3 and 23.4).

### 23.7.4 What would refute it

Refutation requires two negative results. Finding no transmission bias in large samples of meioses, alongside recombination–GC correlations fully accounted for by mutation, would overturn the hypothesis.

## 23.8 Recent discoveries, 2015–2026

### 23.8.1 Complete assemblies and GC content around hotspots

Telomere-to-telomere assemblies have opened repetitive regions missing from earlier references. T2T-CHM13 supplied a gapless 3.055 billion-base-pair human genome for all chromosomes except Y, adding nearly 200 million base pairs across centromeric satellite arrays, recent segmental duplications, and all five acrocentric short arms [32]. Segmental duplications formed nearly one-third of that added sequence, raising the human genome-wide estimate from 5.4% to 7.0% (218 Mbp) [33], while pericentromeric and centromeric repeats accounted for 6.2% of the genome (189.9 megabases), complete with multimegabase rearrangements and layered repeat expansions [34]. Epigenetic mapping across T2T-CHM13 resolved 32.28 million CpGs and 166,058 previously unresolved chromatin immunoprecipitation sequencing peaks [35]. Subsequent gapless assemblies completed the 62,460,029-base-pair human Y chromosome, adding over 30 million base pairs to GRCh38-Y [36], and resolved X and Y chromosomes across five great apes and the siamang gibbon, contrasting dynamic Y-chromosome rearrangements with more stable X chromosomes [37].

None of these assemblies directly measured gBGC. Even so, resolving repetitive and homologous loci brings previously inaccessible segments within reach of recombination and base-composition studies. Fine-scale meiotic work has also probed hotspot control and gene conversion. In a transfected human cell line, PRDM9 bound promoters frequently despite low local recombination; although PRDM9 localises almost all meiotic recombination sites in humans and mice, most bound loci never become hotspots, and motifs linked to KRAB-ZNF and TRIM28 predict localised suppression [38]. In mice, single-sperm sequencing mapped factors governing whether double-strand breaks become crossovers [39].

Human pedigree mapping of 3,176 SNP and 61 indel conversions estimated non-crossover rates of 7.0 for SNPs and 5.8 for indels per megabase per generation; the same events carried a 67.6% GC bias and a 65.6% preference for shorter indels [40]. Sex and parental age shaped conversion sharply. Maternal conversions were longer and 2.17 times more frequent, rising with maternal but not paternal age; in older mothers they also occurred disproportionately outside double-strand break regions and within relatively low-GC regions [40]. Across closely related mammals, maximum-likelihood coding-sequence analysis detected pervasive gBGC varying strongly among species and genes; its intensity correlates positively with Ne in mammals and is estimated to explain up to 60% of total synonymous substitutions between AT and GC [41].

### 23.8.2 De novo mutation spectra compared with gBGC predictions

In 2012, whole-genome sequencing of 78 Icelandic parent–offspring trios estimated an average human de novo mutation rate of 1.20 × 10⁻⁸ per nucleotide per generation at a mean father’s age of 29.7 years, rising by about two mutations per paternal year [42]. Larger datasets soon partitioned sex, age, and regional effects. Across 1,548 Icelandic trios with 108,778 de novo mutations, counts climbed by 1.51 per year from fathers and 0.37 per year from mothers; maternal age lowered CpG>TpG mutations by 0.26% per year and raised C>G mutations by 0.33% per year, while excess maternal C>G mutations and age-related maternal non-crossover conversions clustered in regions such as a 20 megabase segment on chromosome 8p [43]. Follow-up human analyses argued that spermatogenesis does not drive male mutation bias: a substantial fraction of mutations are non-replicative, while maternal age may affect early embryonic mutations [45]. From ~36 million singleton variants in 3,560 human genomes, fine-scale mutability was inferred to depend jointly on adjacent nucleotide context and features including GC content, replication timing, and recombination rate [49].

Direct comparisons with base composition tell against a purely mutational account of isochores. Analysing more than 130,000 human de novo mutations from three datasets showed that large-scale mutation-rate variation is modest, generates no large-scale GC-content variation, and fails to maintain isochores; weaker-than-expected correlations between mutation rate and interspecific divergence were attributed to biased gene conversion altering fixation probabilities [47]. Comparative germline studies document broad taxonomic shifts without testing gBGC. Olive baboons (*Papio anubis*) showed a per-generation rate of 0.57 × 10⁻⁸ per base pair, roughly half the human rate, yet a similar roughly 4:1 male bias that casts doubt on cell-division tracking [44]. Trio estimates in chimpanzees, gorillas, and orangutans exceeded the human yearly rate by a combined factor of 1.48 ± 0.08 [51], while 10 primate genomes revealed evolving mutation spectra paired with more clocklike CpG transitions [52]. Across 151 trios from 68 vertebrate species, per-generation rates varied 40-fold, with male bias present in mammals and birds yet absent in reptiles and fishes; species with larger long-term effective population sizes also tended to have lower rates [50].

## 23.9 Common mistakes

Four recurring mistakes distort inference around gBGC. Reading an excess of AT→GC substitutions in a gene as positive selection mistakes conversion for adaptation [12, 13]. Studying third codon positions alone entangles gBGC with codon selection [27]. Ignoring polarisation errors in derived allele frequency spectra biases estimated parameters [11], and assuming that base composition sits at equilibrium skews inference as well [29].

## 23.10 Open questions

### 23.10.1 Why do direct tetrad studies find no bias while population data detect gBGC?

Direct meiotic assays and population data currently disagree. Whole-tetrad sequencing in *Saccharomyces*, *Neurospora*, *Chlamydomonas*, and *Arabidopsis* found no significant net AT→GC conversion bias despite large differences in conversion rates [23], whereas population transcriptomes of 11 angiosperms pointed to widespread gBGC [29]. Direct pedigree analyses in animals point the other way, detecting GC bias at non-crossover conversions in humans [40] and in a collared flycatcher [58]. Sequencing larger samples of meiotic products across plants and fungi will test whether this mismatch stems from low statistical power when conversions are rare, taxon-specific repair, or confounding in population data.

### 23.10.2 What is the molecular mechanism: mismatch repair at crossovers, or something else?

No single pathway accounts for all observed bias. In yeast, GC over-transmission is specific to crossovers and points to mismatch repair [18], whereas strong human gBGC concentrates in hotspots spanning 1–2% of the genome [11] and occurs at non-crossover conversions as well [7]. Regulatory complexity and feedback blur the mechanism further: PRDM9 binding alone does not dictate hotspot formation in human cells [38], and elevated GC content itself raises mutation and recombination rates in yeast [62]. Direct molecular studies of heteroduplex repair across crossover and non-crossover pathways in diverse taxa are needed to test whether mismatch repair alone explains gBGC.

### 23.10.3 Is gBGC an adaptation that counteracts the mutational load of recombination?

Single crossover molecules from human sperm carry excess de novo mutations, mainly C:G→T:A transitions at CpG sites, and biased gene conversion opposes that mutational bias [8]. That opposition makes an adaptive hypothesis tempting. Yet counterevidence weighs heavily: human non-crossover conversions also show a 67.6% GC bias and occur disproportionately outside double-strand break regions and in relatively low-GC regions in older mothers [40], while human mutation-rate variation does not maintain large-scale GC isochores [47]. Weighing conversion bias against recombination-associated mutagenesis across diverse taxa offers a direct test of whether gBGC is adaptive or a by-product of DNA repair.

### 23.10.4 How much do gBGC and mutation each contribute to GC change in crops?

In rice and its partly outcrossing wild progenitor, noncoding GC content correlates with recombination, yet overall GC content has declined, suggesting that mutation outweighs gBGC there [26]. Crop recombination maps carry constraints of their own. Fine-scale data show that recombination in diverse maize is historically stable and linked to deleterious mutation loads [65], whereas structural variants suppress crossovers locally in *Arabidopsis thaliana* [63]. Jointly estimating mutation spectra, recombination maps, and gBGC across domesticated crops and their wild relatives is required to partition how much mutation and conversion each contribute to crop GC evolution.

### 23.10.5 Is GC-biased gene conversion present in plants, and how strong is it?

Nuclear gBGC in plants remains inferred, not directly measured. Population transcriptomes of 11 angiosperms indicate widespread gBGC [29], interactions of gene structure, recombination, and gBGC may explain most angiosperm coding GC patterns [31], and equilibrium GC content in *Oryza* rises with recombination while falling in selfers [27], consistent with reduced gBGC under selfing [9]. Direct assays have not confirmed that signal. Tetrad sequencing in *Arabidopsis* and *Chlamydomonas* found no net bias [23].

Recent plant genomic studies have mapped recombination, not nuclear gBGC. In *Arabidopsis thaliana*, double-strand breaks enrich AT-rich nucleosome-depleted promoters and certain DNA transposons [64], while structural variants suppress local crossovers in *A. thaliana* [63]. In maize, recombination stays stable and associates with deleterious mutations [65]. Outside the nuclear genome, evidence for plant gBGC currently comes from cycad plastome inverted repeats, where reduced substitution rates and GC-biased mutations are associated with gBGC [66]. Direct measurement of nuclear gBGC strength awaits large meiotic samples across contrasting mating systems.

### 23.10.6 How much of codon-usage pattern is really gBGC?

Separating codon selection from gBGC remains hard. Both forces shift synonymous base composition. Across phylogenetically diverse genomes, mutation bias drives G + C composition strongly, yet direct selection and/or biased gene conversion modify it substantially, raising fourfold redundant sites above neutral expectation [61]. Grass genomes pose a sharp confound: most preferred codons end in G or C, requiring noncoding sites to separate selection from gBGC [27], while gBGC can mimic positive selection [13]. In 30 nonmodel animal species, separating GC-conservative from GC-changing mutations detected translational selection only in large-Ne species, whereas widespread gBGC governed AT↔GC mutations independently of Ne [55]. Across six fowl species and six catarrhine primates, gBGC caused overestimation of adaptive AT→GC substitution rates [56]. Extending GC-conservative analyses to plants and other eukaryotes will pin down how much codon bias reflects gBGC.

### 23.10.7 How does gBGC bias divergence-based dating?

Divergence-based dating relies on steady substitution rates. In practice, both gBGC and mutation vary across lineages. Base-composition heterogeneity among loci and taxa can bias phylogenetic tree reconstruction, selection tests, and codon-usage estimation [68]. Placental-mammal gBGC strength spans two orders of magnitude and scales with effective population size and recombination [15], while avian gBGC conceals life-history effects on dN/dS until affected changes are separated out [22]. Mutation processes shift alongside conversion: 10 primate genomes show molecular-clock variation and changing mutation spectra with more clocklike CpG transitions [52]; nonhuman great apes have higher yearly trio mutation rates than humans, aligning divergence times with fossils [51]; human mutation spectra evolve over short timescales [48]; and vertebrate per-generation rates vary 40-fold across 68 species [50]. Comparing dates from GC-conservative sites, CpG transitions, and nonstationary models offers a direct way to quantify how gBGC distorts molecular dates.

## Figures

![Figure 23.1](../figures/ch23/published/clement2017_fig4.png)

**Figure 23.1.** DoS statistics as a function of GC3 and expression level. Correlation between GC3 and DoS computed on WS changes (left panel) or between expression level (measured through RPKM) and DoS computed on UP changes (right). Pearson correlation coefficients are given for each species (red: significant at the 5% level, blue non-significant). Reproduced unchanged from Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLoS Genetics* 13:e1006799, Figure 4. https://doi.org/10.1371/journal.pgen.1006799. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 23.2](../figures/ch23/fig23_2_gc_equilibrium.png)

**Figure 23.2.** (a) Equilibrium GC content as a function of the population-scaled strength of biased conversion, B = 4Ne·b, for mutation from G or C to A or T one, two or four times as frequent as the reverse. GC* = 1 / (1 + λe^(−B)), where λ is the mutation bias. (b) What the model shows. Made with [`scripts/ch23_gbgc_figures.py`](../scripts/ch23_gbgc_figures.py); the calculation is deterministic.

![Figure 23.3](../figures/ch23/fig23_3_gc_transmission.png)

**Figure 23.3.** Published GC transmission at converted heterozygous sites. (a) Share of converted products carrying the G or C allele. The dashed line marks Mendelian transmission at 50%. Human non-crossover conversions transmit GC alleles at 68% [7] and 67.6% [40]. At sperm hotspots F and K, non-crossovers transmit the G or C allele at 71% and 68%, whereas crossovers at the same markers transmit it at 51% and 48% [70]. (b) What the comparison shows. Made with [`scripts/fig23_3_gc_transmission.py`](../scripts/fig23_3_gc_transmission.py).

![Figure 23.4](../figures/ch23/fig23_4_har_gbgc_classes.png)

**Figure 23.4.** Human accelerated regions and the path from conversion bias to a false selection signal. (a) Classification of 202 human accelerated regions: 154 acceleration without gBGC, 38 gBGC alone, and 10 both [73]. (b) Schematic: repair that favours G or C raises weak-to-strong substitution and can fix deleterious GC alleles, so a fast GC-biased region can look like positive selection [12, 20, 73]. Made with [`scripts/fig23_4_har_gbgc_classes.py`](../scripts/fig23_4_har_gbgc_classes.py).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 23.6](../figures/external/revbayes2024_fig5_posterior_params.jpg)

**Figure 23.6.** Example posterior parameter estimates from polymorphism-aware models in RevBayes, which separate balancing selection and GC-biased gene conversion. Reproduced from Braichenko S, Borges R, Kosiol C (2024) Polymorphism-Aware Models in RevBayes: Species Trees, Disentangling Balancing Selection, and GC-Biased Gene Conversion. *Molecular Biology and Evolution* 41:msae138, Fig. 5. https://doi.org/10.1093/molbev/msae138. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
## References

1. Nagylaki T (1983) Evolution of a large population under gene conversion. *Proceedings of the National Academy of Sciences* 80:5941-5945. https://doi.org/10.1073/pnas.80.19.5941
2. Marais G (2003) Biased gene conversion: implications for genome and sex evolution. *Trends in Genetics* 19:330-338. https://doi.org/10.1016/S0168-9525(03)00116-1
3. Galtier N, Piganeau G, Mouchiroud D, et al. (2001) GC-Content Evolution in Mammalian Genomes: The Biased Gene Conversion Hypothesis. *Genetics* 159:907-911. https://doi.org/10.1093/genetics/159.2.907
4. Meunier J, Duret L (2004) Recombination Drives the Evolution of GC-Content in the Human Genome. *Molecular Biology and Evolution* 21:984-990. https://doi.org/10.1093/molbev/msh070
5. Duret L, Arndt PF (2008) The Impact of Recombination on Nucleotide Substitutions in the Human Genome. *PLoS Genetics* 4:e1000071. https://doi.org/10.1371/journal.pgen.1000071
6. Duret L, Galtier N (2009) Biased Gene Conversion and the Evolution of Mammalian Genomic Landscapes. *Annual Review of Genomics and Human Genetics* 10:285-311. https://doi.org/10.1146/annurev-genom-082908-150001
7. Williams AL, Genovese G, Dyer T, et al. (2015) Non-crossover gene conversions show strong GC bias and unexpected clustering in humans. *eLife* 4:e04637. https://doi.org/10.7554/eLife.04637
8. Arbeithuber B, Betancourt AJ, Ebner T, et al. (2015) Crossovers are associated with mutation and biased gene conversion at recombination hotspots. *Proceedings of the National Academy of Sciences* 112:2109-2114. https://doi.org/10.1073/pnas.1416622112
9. Glémin S, Bazin E, Charlesworth D (2006) Impact of mating systems on patterns of sequence polymorphism in flowering plants. *Proceedings of the Royal Society B: Biological Sciences* 273:3011-3019. https://doi.org/10.1098/rspb.2006.3657
10. Bast J, Parker DJ, Dumas Z, et al. (2018) Consequences of Asexuality in Natural Populations: Insights from Stick Insects. *Molecular Biology and Evolution* 35:1668-1677. https://doi.org/10.1093/molbev/msy058
11. Glémin S, Arndt PF, Messer PW, et al. (2015) Quantification of GC-biased gene conversion in the human genome. *Genome Research* 25:1215-1228. https://doi.org/10.1101/gr.185488.114
12. Berglund J, Pollard KS, Webster MT (2009) Hotspots of Biased Nucleotide Substitutions in Human Genes. *PLoS Biology* 7:e1000026. https://doi.org/10.1371/journal.pbio.1000026
13. Ratnakumar A, Mousset S, Glémin S, et al. (2010) Detecting positive selection within genomes: the problem of biased gene conversion. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:2571-2580. https://doi.org/10.1098/rstb.2010.0007
14. Romiguier J, Ranwez V, Douzery EJP, et al. (2010) Contrasting GC-content dynamics across 33 mammalian genomes: Relationship with life-history traits and chromosome sizes. *Genome Research* 20:1001-1009. https://doi.org/10.1101/gr.104372.109
15. Lartillot N (2013) Phylogenetic Patterns of GC-Biased Gene Conversion in Placental Mammals and the Evolutionary Dynamics of Recombination Landscapes. *Molecular Biology and Evolution* 30:489-502. https://doi.org/10.1093/molbev/mss239
16. Weber CC, Boussau B, Romiguier J, et al. (2014) Evidence for GC-biased gene conversion as a driver of between-lineage differences in avian base composition. *Genome Biology* 15:549. https://doi.org/10.1186/s13059-014-0549-1
17. Figuet E, Ballenghien M, Romiguier J, et al. (2015) Biased Gene Conversion and GC-Content Evolution in the Coding Sequences of Reptiles and Vertebrates. *Genome Biology and Evolution* 7:240-250. https://doi.org/10.1093/gbe/evu277
18. Lesecque Y, Mouchiroud D, Duret L (2013) GC-Biased Gene Conversion in Yeast Is Specifically Associated with Crossovers: Molecular Mechanisms and Evolutionary Significance. *Molecular Biology and Evolution* 30:1409-1419. https://doi.org/10.1093/molbev/mst056
19. Pessia E, Popa A, Mousset S, et al. (2012) Evidence for Widespread GC-biased Gene Conversion in Eukaryotes. *Genome Biology and Evolution* 4:675-682. https://doi.org/10.1093/gbe/evs052
20. Galtier N, Duret L, Glémin S, et al. (2009) GC-biased gene conversion promotes the fixation of deleterious amino acid changes in primates. *Trends in Genetics* 25:1-5. https://doi.org/10.1016/j.tig.2008.10.011
21. Necşulea A, Popa A, Cooper DN, et al. (2011) Meiotic recombination favors the spreading of deleterious mutations in human populations. *Human Mutation* 32:198-206. https://doi.org/10.1002/humu.21407
22. Bolívar P, Guéguen L, Duret L, et al. (2019) GC-biased gene conversion conceals the prediction of the nearly neutral theory in avian genomes. *Genome Biology* 20:5. https://doi.org/10.1186/s13059-018-1613-z
23. Liu H, Huang J, Sun X, et al. (2017) Tetrad analysis in plants and fungi finds large differences in gene conversion rates but no GC bias. *Nature Ecology & Evolution* 2:164-173. https://doi.org/10.1038/s41559-017-0372-7
24. Wijnker E, Velikkakam James G, Ding J, et al. (2013) The genomic landscape of meiotic crossovers and gene conversions in Arabidopsis thaliana. *eLife* 2:e01426. https://doi.org/10.7554/eLife.01426
25. Halldorsson BV, Palsson G, Stefansson OA, et al. (2019) Characterizing mutagenic effects of recombination through a sequence-level genetic map. *Science* 363:eaau1043. https://doi.org/10.1126/science.aau1043
26. Jiang N, Yin D, Ou S, et al. (2026) Rapid GC content evolution in rice through GC-biased gene conversion and selection for translation efficiency. *Nature Communications* 17:8381. https://doi.org/10.1038/s41467-026-75279-z
27. Muyle A, Serres-Giardi L, Ressayre A, et al. (2011) GC-Biased Gene Conversion and Selection Affect GC Content in the Oryza Genus (rice). *Molecular Biology and Evolution* 28:2695-2706. https://doi.org/10.1093/molbev/msr104
28. Glémin S (2010) Surprising Fitness Consequences of GC-Biased Gene Conversion: I. Mutation Load and Inbreeding Depression. *Genetics* 185:939-959. https://doi.org/10.1534/genetics.110.116368
29. Clément Y, Sarah G, Holtz Y, et al. (2017) Evolutionary forces affecting synonymous variations in plant genomes. *PLOS Genetics* 13:e1006799. https://doi.org/10.1371/journal.pgen.1006799
30. Serres-Giardi L, Belkhir K, David J, et al. (2012) Patterns and Evolution of Nucleotide Landscapes in Seed Plants. *The Plant Cell* 24:1379-1397. https://doi.org/10.1105/tpc.111.093674
31. Glémin S, Clément Y, David J, et al. (2014) GC content evolution in coding regions of angiosperm genomes: a unifying hypothesis. *Trends in Genetics* 30:263-270. https://doi.org/10.1016/j.tig.2014.05.002
[32] Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
[33] Vollger MR, Guitart X, Dishuck PC, et al. (2022) Segmental duplications and their variation in a complete human genome. *Science* 376:eabj6965. https://doi.org/10.1126/science.abj6965
[34] Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376:eabl4178. https://doi.org/10.1126/science.abl4178
[35] Gershman A, Sauria MEG, Guitart X, et al. (2022) Epigenetic patterns in a complete human genome. *Science* 376:eabj5089. https://doi.org/10.1126/science.abj5089
[36] Rhie A, Nurk S, Cechova M, et al. (2023) The complete sequence of a human Y chromosome. *Nature* 621:344-354. https://doi.org/10.1038/s41586-023-06457-y
[37] Makova KD, Pickett BD, Harris RS, et al. (2024) The complete sequence and comparative analysis of ape sex chromosomes. *Nature* 630:401-411. https://doi.org/10.1038/s41586-024-07473-2
[38] Altemose N, Noor N, Bitoun E, et al. (2017) A map of human PRDM9 binding provides evidence for novel behaviors of PRDM9 and other zinc-finger proteins in meiosis. *eLife* 6:e28383. https://doi.org/10.7554/elife.28383
[39] Hinch AG, Zhang G, Becker PW, et al. (2019) Factors influencing meiotic recombination revealed by whole-genome sequencing of single sperm. *Science* 363:eaau8861. https://doi.org/10.1126/science.aau8861
[40] Halldorsson BV, Hardarson MT, Kehr B, et al. (2016) The rate of meiotic gene conversion varies by sex and age. *Nature Genetics* 48:1377-1384. https://doi.org/10.1038/ng.3669
[41] Galtier N (2021) Fine-scale quantification of GC-biased gene conversion intensity in mammals. *Peer Community Journal* 1:e17. https://doi.org/10.24072/pcjournal.22
[42] Kong A, Frigge ML, Masson G, et al. (2012) Rate of de novo mutations and the importance of father’s age to disease risk. *Nature* 488:471-475. https://doi.org/10.1038/nature11396
[43] Jónsson H, Sulem P, Kehr B, et al. (2017) Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature* 549:519-522. https://doi.org/10.1038/nature24018
[44] Wu FL, Strand AI, Cox LA, et al. (2020) A comparison of humans and baboons suggests germline mutation rates do not track cell divisions. *PLOS Biology* 18:e3000838. https://doi.org/10.1371/journal.pbio.3000838
[45] Gao Z, Moorjani P, Sasani TA, et al. (2019) Overlooked roles of DNA damage and maternal age in generating human germline mutations. *Proceedings of the National Academy of Sciences* 116:9491-9500. https://doi.org/10.1073/pnas.1901259116
[47] Smith TCA, Arndt PF, Eyre-Walker A (2018) Large scale variation in the rate of germ-line de novo mutation, base composition, divergence and diversity in humans. *PLOS Genetics* 14:e1007254. https://doi.org/10.1371/journal.pgen.1007254
[48] Harris K, Pritchard JK (2017) Rapid evolution of the human mutation spectrum. *eLife* 6:e24284. https://doi.org/10.7554/elife.24284
[49] Carlson J, Locke AE, Flickinger M, et al. (2018) Extremely rare variants reveal patterns of germline mutation rate heterogeneity in humans. *Nature Communications* 9:3753. https://doi.org/10.1038/s41467-018-05936-5
[50] Bergeron LA, Besenbacher S, Zheng J, et al. (2023) Evolution of the germline mutation rate across vertebrates. *Nature* 615:285-291. https://doi.org/10.1038/s41586-023-05752-y
[51] Besenbacher S, Hvilsom C, Marques-Bonet T, et al. (2019) Direct estimation of mutations in great apes reconciles phylogenetic dating. *Nature Ecology & Evolution* 3:286-292. https://doi.org/10.1038/s41559-018-0778-x
[52] Moorjani P, Amorim CEG, Arndt PF, et al. (2016) Variation in the molecular clock of primates. *Proceedings of the National Academy of Sciences* 113:10607-10612. https://doi.org/10.1073/pnas.1600374113
[54] Pouyet F, Aeschbacher S, Thiéry A, et al. (2018) Background selection and biased gene conversion affect more than 95% of the human genome and bias demographic inferences. *eLife* 7:e36317. https://doi.org/10.7554/elife.36317
[55] Galtier N, Roux C, Rousselle M, et al. (2018) Codon Usage Bias in Animals: Disentangling the Effects of Natural Selection, Effective Population Size, and GC-Biased Gene Conversion. *Molecular Biology and Evolution* 35:1092-1103. https://doi.org/10.1093/molbev/msy015
[56] Rousselle M, Laverré A, Figuet E, et al. (2019) Influence of Recombination and GC-biased Gene Conversion on the Adaptive and Nonadaptive Substitution Rate in Mammals versus Birds. *Molecular Biology and Evolution* 36:458-471. https://doi.org/10.1093/molbev/msy243
[57] Mugal CF, Weber CC, Ellegren H (2015) GC‐biased gene conversion links the recombination landscape and demography to genomic base composition. *BioEssays* 37:1317-1326. https://doi.org/10.1002/bies.201500058
[58] Smeds L, Mugal CF, Qvarnström A, et al. (2016) High-Resolution Mapping of Crossover and Non-crossover Recombination Events by Whole-Genome Re-sequencing of an Avian Pedigree. *PLOS Genetics* 12:e1006044. https://doi.org/10.1371/journal.pgen.1006044
[59] Singhal S, Leffler EM, Sannareddy K, et al. (2015) Stable recombination hotspots in birds. *Science* 350:928-932. https://doi.org/10.1126/science.aad0843
[60] Lachance J, Tishkoff SA (2014) Biased Gene Conversion Skews Allele Frequencies in Human Populations, Increasing the Disease Burden of Recessive Alleles. *The American Journal of Human Genetics* 95:408-420. https://doi.org/10.1016/j.ajhg.2014.09.008
[61] Long H, Sung W, Kucukyildirim S, et al. (2018) Evolutionary determinants of genome-wide nucleotide composition. *Nature Ecology & Evolution* 2:237-240. https://doi.org/10.1038/s41559-017-0425-y
[62] Kiktev DA, Sheng Z, Lobachev KS, et al. (2018) GC content elevates mutation and recombination rates in the yeast Saccharomyces cerevisiae. *Proceedings of the National Academy of Sciences* 115:E7109-E7118. https://doi.org/10.1073/pnas.1807334115
[63] Rowan BA, Heavens D, Feuerborn TR, et al. (2019) An Ultra High-Density Arabidopsis thaliana Crossover Map That Refines the Influences of Structural Variation and Epigenetic Features. *Genetics* 213:771-787. https://doi.org/10.1534/genetics.119.302406
[64] Choi K, Zhao X, Tock AJ, et al. (2018) Nucleosomes and DNA methylation shape meiotic DSB frequency in Arabidopsis thaliana transposons and gene regulatory regions. *Genome Research* 28:532-546. https://doi.org/10.1101/gr.225599.117
[65] Rodgers-Melnick E, Bradbury PJ, Elshire RJ, et al. (2015) Recombination in diverse maize is stable, predictable, and associated with genetic load. *Proceedings of the National Academy of Sciences* 112:3823-3828. https://doi.org/10.1073/pnas.1413864112
[66] Wu CS, Chaw SM (2015) Evolutionary Stasis in Cycad Plastomes and the First Case of Plastome GC-Biased Gene Conversion. *Genome Biology and Evolution* 7:2000-2009. https://doi.org/10.1093/gbe/evv125
[68] Romiguier J, Roux C (2017) Analytical Biases Associated with GC-Content in Molecular Evolution. *Frontiers in Genetics* 8:16. https://doi.org/10.3389/fgene.2017.00016
[69] Capra JA, Hubisz MJ, Kostka D, et al. (2013) A Model-Based Analysis of GC-Biased Gene Conversion in the Human and Chimpanzee Genomes. *PLoS Genetics* 9:e1003684. https://doi.org/10.1371/journal.pgen.1003684
[70] Odenthal-Hesse L, Berg IL, Veselis A, et al. (2014) Transmission Distortion Affecting Human Noncrossover but Not Crossover Recombination: A Hidden Source of Meiotic Drive. *PLoS Genetics* 10:e1004106. https://doi.org/10.1371/journal.pgen.1004106
[71] Bolívar P, Mugal CF, Nater A, et al. (2016) Recombination Rate Variation Modulates Gene Sequence Evolution Mainly via GC-Biased Gene Conversion, Not Hill–Robertson Interference, in an Avian System. *Molecular Biology and Evolution* 33:216-227. https://doi.org/10.1093/molbev/msv214
[72] Corcoran P, Gossmann TI, Barton HJ, et al. (2017) Determinants of the Efficacy of Natural Selection on Coding and Noncoding Variability in Two Passerine Species. *Genome Biology and Evolution* 9:2987-3007. https://doi.org/10.1093/gbe/evx213
[73] Kostka D, Hubisz MJ, Siepel A, et al. (2012) The Role of GC-Biased Gene Conversion in Shaping the Fastest Evolving Regions of the Human Genome. *Molecular Biology and Evolution* 29:1047-1057. https://doi.org/10.1093/molbev/msr279
[74] Mancera E, Bourgon R, Brozzi A, et al. (2008) High-resolution mapping of meiotic crossovers and non-crossovers in yeast. *Nature* 454:479-485. https://doi.org/10.1038/nature07135
[75] Webster MT, Axelsson E, Ellegren H (2006) Strong Regional Biases in Nucleotide Substitution in the Chicken Genome. *Molecular Biology and Evolution* 23:1203-1216. https://doi.org/10.1093/molbev/msk008
[76] Nabholz B, Künstner A, Wang R, et al. (2011) Dynamic Evolution of Base Composition: Causes and Consequences in Avian Phylogenomics. *Molecular Biology and Evolution* 28:2197-2210. https://doi.org/10.1093/molbev/msr047
