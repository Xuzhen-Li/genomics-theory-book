# Chapter 23. GC-biased gene conversion

**Status: GC-biased gene conversion in mammals and birds, Verified; as a widespread force in eukaryotes and plants, Partly verified.** When a heterozygote for a G or C allele and an A or T allele undergoes recombination, mismatch repair in the heteroduplex can convert one allele into the other. If conversion favours G and C, those alleles are transmitted to more than half of the gametes, and the process acts like weak selection for GC in regions with many crossovers. GC-biased gene conversion (gBGC) explains the link between recombination and GC content in human and other mammalian genomes, the GC landscape of birds, and many spurious signals of positive selection. It is supported by indirect evidence in many eukaryotes and plants, but direct tetrad studies in plants and fungi have not found a net bias.

Related notes in this repository: [gc-biased-gene-conversion](../../theories/gc-biased-gene-conversion/THEORY.md), [gene-conversion](../../theories/gene-conversion/THEORY.md), [begun-aquadro-recombination-diversity](../../theories/begun-aquadro-recombination-diversity/THEORY.md), [hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md).

## 23.1 Statement and history

### 23.1.1 Statement of the theory

Nagylaki showed that biased gene conversion changes allele frequencies in a large population much as selection does: if conversion is biased within a pair of alleles, the disfavoured allele is driven to low frequency, and this can make populations diverge [1]. Most biased conversion events probably happen during meiosis, and they affect the base composition of yeast, invertebrate and mammalian genomes; the bias is a preference when heteroduplex mismatches formed during recombination are repaired [2]. Galtier and colleagues proposed that biased gene conversion explains the large-scale variation in GC content of mammalian genomes, the isochores [3]. In the population-genetic formulation, the population-scaled strength of biased conversion is B = 4Ne·b, where Ne is the effective population size and b is the conversion bias, and equilibrium GC content is GC* = 1 / (1 + λe^(−B)), where λ is the ratio of mutation from G or C to A or T relative to the reverse (Figure 23.2). The same coefficient B = 4Ne b is estimated from derived allele frequency spectra when mutation bias and polarization error are fitted jointly [11]. Across phylogenetically diverse genomes, although genomic G + C composition is strongly driven by mutation bias, it is also substantially modified by direct selection and/or as a by-product of biased gene conversion [61].

### 23.1.2 History and key papers

The decisive tests of the biased gene conversion hypothesis came from substitution patterns. In 14.3 Mb of primate noncoding DNA, the GC content towards which sequences are evolving correlates strongly with crossover rate [4]. In 1 Gb of primate noncoding DNA, equilibrium GC content correlates with crossover rate and is more strongly correlated with male than female crossover rate, which rules out selectionist models of the isochores; the effect is most probably due to biased gene conversion in recombination hotspots [5]. Duret and Galtier summarized the evidence that AT/GC heterozygotes produce more GC than AT gametes, giving GC alleles an advantage in highly recombining regions, and that this both shapes the isochores and promotes the fixation of deleterious AT→GC mutations [6]. In 2014, an analysis of high-coverage whole-genome sequences from African hunter-gatherer and agricultural human populations with primate outgroups estimated the strength of gene conversion at Nb ≈ 0.05 to 0.09 [60]. In 2015, a comparative review noted that the evolutionary dynamics of the recombination landscape and the association between larger population sizes and higher GC content both agree with the gBGC hypothesis [57]. Genome-wide tetrad maps in yeast found a detectable GC bias in converted sequences, with GC content 1.4% higher than expected at converted marker sites [74]. Capra and colleagues then fitted a model that jointly allows selection and gBGC, and predicted tracts covering about 0.3% of the human and chimpanzee genomes and accounting for 1.2% of human–chimpanzee nucleotide differences [69]. Kostka and colleagues asked how much of the fastest human evolution, including HAR1, is explained by gBGC rather than by a change in selection [73].

## 23.2 What the theory predicts

### 23.2.1 GC follows recombination

Equilibrium GC content should increase with local crossover rate, in coding and noncoding DNA (Figure 23.2) [4, 5].

### 23.2.2 Transmission bias

In meioses of AT/GC heterozygotes, GC alleles should be transmitted more than half of the time at conversion tracts [7, 8]. The bias need not be equal for crossovers and non-crossovers: in yeast it is concentrated on crossovers [18], whereas at some human hotspots it is confined to non-crossovers [70] (Figure 23.3).

![Figure 23.5](../figures/ch23/fig23_5_gbgc_repair_bias_conversion_tract.png)

**Figure 23.5. GC-biased gene conversion (gBGC): recombination-driven transmission bias toward G and C.** (a) Mechanism inside a meiotic recombination heteroduplex [2, 6, 7, 8]. At a recombination hotspot, a double-strand break and strand invasion between heterozygous parental duplexes (G:C vs. A:T) form a heteroduplex conversion tract carrying a G:T or A:C mismatch. Meiotic mismatch repair resolves the mismatch preferentially toward G:C (>50%), producing a non-Mendelian excess of G:C gametes (3 G:C : 1 A:T) more often than the reverse (1 G:C : 3 A:T). (b) Population-genetic consequence [1, 4, 5, 6, 13, 20]. Local GC content rises alongside local recombination rate (r) across recombination hotspots, while the fixation probability (u) of AT→GC mutations is elevated above the neutral baseline and that of GC→AT mutations is depressed. Because gBGC acts with an effective selection-like parameter B = 4Ne·b, it drives AT→GC substitutions even for neutral or weakly deleterious variants and can mimic positive selection in substitution patterns. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [1, 2, 4, 5, 6, 7, 8, 13, 20].

### 23.2.3 Population size and mating

The strength of gBGC should rise with effective population size and with outcrossing, and fall with selfing or asexuality [9, 10].

### 23.2.4 Footprints in polymorphism

Weak-to-strong (AT→GC) mutations should segregate at higher frequencies than strong-to-weak ones [11]. In high-quality human genomic data, background selection and gBGC together affect as much as 95% of variants, including synonymous sites and non-transcribed regions, which can lead to strong biases in demographic inference [54].

### 23.2.5 Interference with selection

gBGC should accelerate substitutions in hotspots, including AT→GC changes that harm proteins, and mimic positive selection [12, 13]. A weak-to-strong excess in a fast-evolving region is therefore not, by itself, evidence of adaptation (Figure 23.4) [73].

## 23.3 Evidence for

### 23.3.1 Direct transmission in humans

Non-crossover gene conversions in 98 human meioses transmit GC alleles at 68% of AT/GC heterozygous sites [7]. Sequencing single crossover molecules from sperm at two hotspots shows that GC alleles are preferentially transmitted during crossing over, opposing the mutational bias of recombination [8]. A larger human study identifying 3,176 SNP and 61 indel gene conversions similarly estimated a 67.6% GC bias at non-crossover events, with a conversion rate 2.17 times greater in mothers than in fathers [40]. At two sperm hotspots, non-crossovers spanning the central heterozygous marker transmitted the G or C allele in 71% and 68% of events, whereas crossovers at the same markers stayed near 50% [70] (Figure 23.3).

### 23.3.2 Mammals

Across 33 mammalian genomes, GC-content evolution at third codon positions depends on body mass and genome size, as expected under gBGC [14]. Across placental mammals, gBGC strength spans two orders of magnitude, lowest in apes, and scales with effective population size and recombination rate [15]. In humans, genome-wide gBGC is in the nearly neutral range, but 1–2% of the genome is subject to strong gBGC because recombination is concentrated in hotspots [11].

### 23.3.3 Birds and other vertebrates

In 48 bird genomes, lineages with large populations and short generations have higher GC content in coding and noncoding sites, and GC content rises with recombination rate [16]. In 44 vertebrates, GC content at third codon positions is governed by karyotype in a way that fits gBGC, including in reptiles [17]. In a collared flycatcher pedigree, 267 non-crossovers showed a 0.18 transmission bias favouring G and C over A and T [58]. In finches lacking PRDM9, recombination localises to gene promoters and remains conserved over millions of years [59]. In the chicken genome, microchromosomes and distal regions of macrochromosomes have elevated substitution rates and a more GC-biased substitution pattern, consistent with biased gene conversion [75]. In zebra finch, equilibrium GC content at third codon positions correlates with recombination rate, and subtelomeric genes, including genes on microchromosomes shorter than 15 Mb, are more GC-rich than subcentromeric genes [76]. In 8,423 genes of the Ficedula flycatcher lineage, the weak-to-strong substitution rate rises with recombination rate and the strong-to-weak rate falls, the pattern expected under gBGC rather than under Hill–Robertson interference alone [71].

### 23.3.4 Yeast and eukaryotes generally

In yeast tetrads, converted sequences showed a 1.4% GC increase relative to the marker sites involved in recombination [74]. In yeast, the over-transmission of GC alleles is specific to crossovers and points to mismatch repair [18]. Among 17 eukaryotes with a significant relation between GC content and chromosome size, 15 fit gBGC, in all four major groups studied [19]. Conversely, in the yeast *Saccharomyces cerevisiae*, constructing *URA3* gene variants with 63% GC content instead of 31% or 43% substantially elevated mutation rates and mitotic and meiotic recombination rates [62].

### 23.3.5 Asexuals

Obligately asexual stick insects show arrested gBGC compared with their sexual relatives [10].

### 23.3.6 Spurious selection

Human exons with accelerated evolution contain clusters of weak-to-strong substitutions in regions of high male recombination [12]. gBGC can produce false signals of positive selection in genome scans [13], and it promotes the fixation of deleterious amino acid changes in primates [20] and the spread of disease-causing alleles in human populations [21]. Of 202 human accelerated regions, 154 are best explained by acceleration without gBGC, 38 by gBGC alone, and 10 by both; HAR1 and HAR3 fall in the gBGC class [73] (Figure 23.4). Predicted gBGC tracts are also enriched for disease-associated polymorphisms, with 2.4-fold and 1.9-fold enrichments in two catalogues of pathogenic sites [69]. In great tits and zebra finches, the estimated share of adaptive substitutions at 0-fold sites falls from 48% to 22% and from 64% to 53% when only GC-conservative changes are counted [72]. In birds, the expected relation between life-history traits and dN/dS appears only after changes affected by gBGC are separated out [22]. Across six fowl species (Galloanserae) and six catarrhine primates, recombination and gBGC together decrease dN/dS, whereas gBGC leads to an overestimation of the adaptive substitution rate of AT→GC mutations [56].

## 23.4 Evidence against, and difficulties

### 23.4.1 No bias in tetrads

Whole-genome sequencing of all tetrad products in *Saccharomyces*, *Neurospora*, *Chlamydomonas* and *Arabidopsis* found large differences in conversion rates (from 2% of markers converted in yeast to about 0.005% in the two plants) but no significant net AT→GC conversion bias in any species, although three species show a positive GC–recombination correlation [23]. In *Arabidopsis* tetrads, non-crossover conversions are very rare and short [24].

### 23.4.2 Recombination is also mutagenic

De novo mutations are enriched near crossovers in humans [25], and crossover molecules from sperm carry more de novo mutations than nonrecombinant ones, mostly C:G→T:A transitions and especially at CpG sites [8]. A link between recombination and base composition is therefore not, by itself, proof of conversion bias. In humans, however, analysis of more than 130,000 de novo mutations showed that large-scale mutation-rate variation does not generate large-scale GC-content variation and does not maintain human isochores [47].

### 23.4.3 Mutation can win

In rice, GC content of noncoding DNA correlates with recombination, but GC content has declined in rice and its partly outcrossing wild progenitor, which suggests that mutation is stronger than gBGC there [26].

### 23.4.4 Selection on codons is confounded

In grasses most preferred codons end in G or C, so gBGC and codon selection must be separated using noncoding sites [27]. In 30 nonmodel animal species, separating GC-conservative from GC-changing mutations detected translational selection in large-Ne species, whereas gBGC was widespread and was the main force determining the fate of AT↔GC mutations [55].

### 23.4.5 Fitness effects

gBGC can create a fixation load independent of population size and keep recessive deleterious mutations at intermediate frequency [28]. This makes it a non-adaptive force that is easy to mistake for selection. In five human populations, derived alleles favoured by gBGC are 42.2% to 62.8% more often homozygous than derived alleles at unbiased sites, which raises the predicted burden of recessive disease [60]. Ignoring gBGC can also inflate estimates of adaptive substitution, and fitting a demographic model to neutral variants does not remove that bias [72].

## 23.5 Status and reasoning

### 23.5.1 Status label and its reasons

**gBGC in mammals and birds: verified. As a widespread force in eukaryotes and plants: partly verified.** In humans, transmission bias is measured directly in meioses and sperm [7, 8], and substitution and polymorphism patterns across mammals and birds fit the model quantitatively [5, 11, 15, 16]. Comparative evidence points to gBGC in many eukaryotes [19], and population genomics detects it in most plant species studied [29]. But tetrad sequencing in plants and fungi found no net bias [23], and in rice mutation appears to dominate GC change [26].

### 23.5.2 What would change the verdict

In humans, recombination is mutagenic [8, 25]. The verified status in mammals and birds would be challenged if large samples of meioses showed no transmission bias and recombination–GC correlations proved explainable by mutation rather than conversion. Changing the partly verified status in eukaryotes and plants hinges on reconciling population-genomic evidence with tetrad studies that found no significant net AT→GC bias in *Saccharomyces*, *Neurospora*, *Chlamydomonas* and *Arabidopsis* [23], and with rice, where mutation appears stronger than gBGC [26]. Across taxa, G + C composition is strongly driven by mutation bias alongside direct selection and/or biased gene conversion [61]; in 30 animal species, gBGC strength was uncorrelated with Ne [55]; and GC heterogeneity can bias phylogenetic, selection and codon-usage analyses [68]. Direct meiotic data paired with bias-corrected analyses could help revise these verdicts.

## 23.6 Plants, crops and grapevine

### 23.6.1 Seed plants

GC content of genes varies continuously across more than 200 seed plants, from GC-poor, homogeneous genomes to GC-rich, heterogeneous ones, with several independent episodes of enrichment, and gBGC could play a significant role [30]. Interactions between gene structure, recombination and gBGC may explain most patterns of coding GC content in angiosperms [31]. Outside the nuclear genome, plastomes from eight cycad genera provided the first report of plastomic gBGC in seed plants, associating reduced substitution rates and GC-biased mutations in inverted repeats with gBGC [66].

### 23.6.2 Mating system

In plants, selfing reduces effective population size and effective recombination and makes heterozygous sites rare, so biased conversion towards GC should act less often [9]. In *Oryza*, equilibrium GC content correlates positively with recombination at both third codon positions and noncoding sites, and the selfing species *O. sativa* and *O. glaberrima* have lower equilibrium GC content than more outcrossing species [27]. The noncoding correlation matters because most preferred grass codons end in G or C, so a coding-only pattern could be selection on codon usage rather than gBGC [27].

### 23.6.3 Grapevine and perennial crops

In population transcriptomes of 11 angiosperms, base composition at synonymous sites is far from mutation–drift equilibrium in most genomes, and gBGC is widespread and stronger than selection on codon usage [29]. In grapevine (*Vitis vinifera*), as in most of these species, the direction-of-selection statistic for weak-to-strong changes rises with gene GC content, the signature expected under gBGC (Figure 23.1) [29].

### 23.6.4 Clonal propagation

gBGC acts only through meiosis. A clonally propagated cultivar experiences no meiosis between generations of cuttings, so gBGC is arrested in the clone, as it is in obligate asexuals [10]; the GC landscape of grapevine was shaped by its sexual ancestors.

## 23.7 How to test it with public data

### 23.7.1 Data

Testing gBGC uses recombination maps or crossover data [24, 25], population polymorphism data with an outgroup for polarization [11, 29], and genome alignments for substitution patterns [5].

### 23.7.2 Tools

The main tools are population genetics models that jointly estimate gBGC, selection and mutation bias from the derived allele frequency spectrum while accounting for polarization errors [11, 29], together with phylogenetic models of nonstationary base composition [15, 22].

### 23.7.3 Analysis

(1) Count weak-to-strong and strong-to-weak polymorphisms and compare their frequency spectra; a shift towards higher frequencies for weak-to-strong changes indicates gBGC [11]. (2) Correlate equilibrium GC content of noncoding regions with local recombination rate [4, 27]. (3) Compare selfing and outcrossing relatives, or sexual and asexual ones [10, 27]. (4) Separate GC-changing substitutions from GC-conservative ones before reading dN/dS or the share of adaptive substitutions [71, 72]. The script [`scripts/ch23_gbgc_figures.py`](../scripts/ch23_gbgc_figures.py) computes equilibrium GC content under mutation bias and gBGC (Figure 23.2). Published transmission shares and the classification of human accelerated regions are drawn by [`scripts/fig23_3_gc_transmission.py`](../scripts/fig23_3_gc_transmission.py) and [`scripts/fig23_4_har_gbgc_classes.py`](../scripts/fig23_4_har_gbgc_classes.py) (Figures 23.3 and 23.4).

### 23.7.4 What would refute it

The hypothesis would be refuted by finding no transmission bias in large samples of meioses and no relation between recombination and GC content that cannot be explained by mutation.

## 23.8 Recent discoveries, 2015–2026

### 23.8.1 Complete assemblies and GC content around hotspots

Telomere-to-telomere assemblies have resolved repetitive regions omitted from earlier references. T2T-CHM13 supplied a gapless 3.055 billion-base-pair human genome for all chromosomes except Y, adding nearly 200 million base pairs across centromeric satellite arrays, recent segmental duplications and all five acrocentric short arms [32]. Segmental duplications represented nearly one-third of this added sequence, increasing the human genome-wide estimate from 5.4% to 7.0% (218 Mbp) [33], while pericentromeric and centromeric repeats formed 6.2% of the genome (189.9 megabases), with multimegabase rearrangements and layered repeat expansions [34]. Epigenetic mapping across T2T-CHM13 resolved 32.28 million CpGs and 166,058 previously unresolved chromatin immunoprecipitation sequencing peaks [35]. Gapless assemblies subsequently completed the 62,460,029-base-pair human Y chromosome, adding over 30 million base pairs to GRCh38-Y [36], and resolved X and Y chromosomes across five great apes and the siamang gibbon, showing dynamic Y-chromosome rearrangements alongside more stable X chromosomes [37].

These assemblies do not measure gBGC, but resolving repetitive and homologous loci could help extend recombination and base-composition analyses into previously inaccessible regions. In parallel, fine-scale meiotic studies have examined hotspot control and gene conversion. In a transfected human cell line, PRDM9 frequently bound promoters despite low recombination, and although PRDM9 localises almost all meiotic recombination sites in humans and mice, most bound loci do not become hotspots, with KRAB-ZNF and TRIM28-linked motifs predicting localised suppression [38]. In mice, single-sperm sequencing mapped factors governing whether double-strand breaks become crossovers [39].

In humans, pedigree mapping of 3,176 SNP and 61 indel gene conversions estimated non-crossover rates of 7.0 for SNPs and 5.8 for indels per megabase per generation, a 67.6% GC bias, and a 65.6% preference for shorter indels [40]. Maternal conversions were longer and 2.17 times more frequent, rising with maternal but not paternal age and occurring disproportionately outside double-strand break regions and in relatively low-GC regions in older mothers [40]. Across closely related mammals, maximum-likelihood coding-sequence analysis showed pervasive gBGC varying strongly among species and genes, positively correlated with Ne in mammals, and estimated to explain up to 60% of total synonymous substitutions between AT and GC [41].

### 23.8.2 De novo mutation spectra compared with gBGC predictions

In 2012, whole-genome sequencing of 78 Icelandic parent–offspring trios estimated an average human de novo mutation rate of 1.20 × 10⁻⁸ per nucleotide per generation at a mean father’s age of 29.7 years, increasing by about two mutations per paternal year [42]. Larger human datasets later resolved sex, age and regional effects. Across 1,548 Icelandic trios with 108,778 de novo mutations, counts rose by 1.51 per year from fathers and 0.37 per year from mothers, while maternal age lowered CpG>TpG mutations by 0.26% per year and raised C>G mutations by 0.33% per year, with excess maternal C>G mutations and age-related maternal non-crossover gene conversions concentrated in regions such as a 20 megabase segment on chromosome 8p [43]. Further human analyses argued that male mutation bias is not driven by spermatogenesis, that a substantial fraction of mutations are non-replicative, and that maternal age may affect early embryonic mutations [45]. From ~36 million singleton variants in 3,560 human genomes, fine-scale mutability was inferred to depend jointly on adjacent nucleotide context and features including GC content, replication timing and recombination rate [49].

Directly comparing mutation variation with human base composition, analysis of more than 130,000 human de novo mutations from three datasets showed that large-scale mutation-rate variation is modest, does not generate large-scale GC-content variation, and does not maintain isochores, while weaker-than-expected correlations between mutation rate and interspecific divergence were attributed to biased gene conversion affecting fixation probabilities [47]. Comparative studies show that germline mutation parameters vary across taxa, without testing gBGC. Olive baboons (*Papio anubis*) showed a per-generation rate of 0.57 × 10⁻⁸ per base pair, roughly half the human rate, yet a similar roughly 4:1 male bias, casting doubt on cell-division tracking [44]. Trio estimates in chimpanzees, gorillas and orangutans exceeded the human yearly rate by a combined factor of 1.48 ± 0.08 [51], and 10 primate genomes showed evolving mutation spectra alongside more clocklike CpG transitions [52]. Across 151 trios from 68 vertebrate species, per-generation rates varied 40-fold, with male bias in mammals and birds but not reptiles and fishes, and species with larger long-term effective population sizes tended to have lower rates [50].

## 23.9 Common mistakes

- Reading an excess of AT→GC substitutions in a gene as positive selection [12, 13].
- Studying third codon positions alone, where codon selection is confounded with gBGC [27].
- Ignoring polarization errors in derived allele frequency spectra [11].
- Assuming that base composition is at equilibrium [29].

## 23.10 Open questions

### 23.10.1 Why do direct tetrad studies find no bias while population data detect gBGC?

Direct tetrad sequencing in *Saccharomyces*, *Neurospora*, *Chlamydomonas* and *Arabidopsis* found no significant net AT→GC conversion bias despite large differences in conversion rates [23], whereas population transcriptomes of 11 angiosperms indicated widespread gBGC [29]. By contrast, direct pedigree analyses did detect GC bias at non-crossover conversions in humans [40] and in a collared flycatcher [58]. Sequencing larger samples of meiotic products across plants and fungi could help resolve whether this mismatch reflects low statistical power when conversions are rare, taxon-specific repair or confounding in population data.

### 23.10.2 What is the molecular mechanism: mismatch repair at crossovers, or something else?

In yeast, GC over-transmission is specific to crossovers and points to mismatch repair [18], whereas in humans strong gBGC is concentrated in hotspots spanning 1–2% of the genome [11] and also occurs at non-crossover conversions [7]. Moreover, PRDM9 binding alone does not dictate hotspot formation in human cells [38], and elevated GC content itself raises mutation and recombination rates in yeast [62]. Direct molecular studies of heteroduplex repair across crossover and non-crossover pathways in diverse taxa would clarify whether mismatch repair alone explains gBGC.

### 23.10.3 Is gBGC an adaptation that counteracts the mutational load of recombination?

Single crossover molecules from human sperm carry excess de novo mutations, mainly C:G→T:A transitions at CpG sites, and biased gene conversion opposes that mutational bias [8]. Yet human non-crossover conversions also show a 67.6% GC bias and occur disproportionately outside double-strand break regions and in relatively low-GC regions in older mothers [40], while human mutation-rate variation does not maintain large-scale GC isochores [47]. Comparing conversion bias against recombination-associated mutagenesis across diverse taxa could help clarify whether gBGC is adaptive or a by-product of DNA repair.

### 23.10.4 How much do gBGC and mutation each contribute to GC change in crops?

In rice and its partly outcrossing wild progenitor, noncoding GC content correlates with recombination, yet GC content has declined, suggesting that mutation outweighs gBGC there [26]. Fine-scale maps show that recombination is historically stable and linked to deleterious mutation loads in diverse maize [65], whereas structural variants locally suppress crossovers in *Arabidopsis thaliana* [63]. Jointly estimating mutation spectra, recombination maps and gBGC across domesticated crops and their wild relatives could help settle how much mutation and conversion each contribute to crop GC evolution.

### 23.10.5 Is GC-biased gene conversion present in plants, and how strong is it?

Nuclear gBGC in plants remains inferred rather than directly measured. Population transcriptomes of 11 angiosperms indicate widespread gBGC [29], interactions of gene structure, recombination and gBGC may explain most angiosperm coding GC patterns [31], and *Oryza* equilibrium GC content rises with recombination and falls in selfers [27], consistent with reduced gBGC under selfing [9]. Yet tetrad sequencing in *Arabidopsis* and *Chlamydomonas* found no net bias [23]. Recent plant genomic studies map recombination rather than nuclear gBGC: *Arabidopsis thaliana* double-strand breaks enrich AT-rich nucleosome-depleted promoters and certain DNA transposons [64], structural variants suppress local crossovers in *A. thaliana* [63], and maize recombination is stable and tied to deleterious mutations [65]. So far, the evidence for gBGC in plants outside the nuclear genome comes from cycad plastome inverted repeats, where reduced substitution rates and GC-biased mutations are associated with gBGC [66]. Large meiotic samples across mating systems could help settle nuclear gBGC strength.

### 23.10.6 How much of codon-usage pattern is really gBGC?

Disentangling codon selection from gBGC remains difficult because both forces shift synonymous base composition. Across phylogenetically diverse genomes, G + C composition is strongly driven by mutation bias yet substantially modified by direct selection and/or biased gene conversion, with fourfold redundant sites elevated above neutral expectation [61]. In grasses, most preferred codons end in G or C, so noncoding sites are needed to separate selection from gBGC [27], and gBGC can mimic positive selection [13]. In 30 nonmodel animal species, separating GC-conservative from GC-changing mutations detected translational selection only in large-Ne species, whereas gBGC was widespread, governed AT↔GC mutations, and was uncorrelated with Ne [55]. In six fowl species and six catarrhine primates, gBGC caused overestimation of adaptive AT→GC substitution rates [56]. Extending GC-conservative analyses to plants and other eukaryotes would clarify how much codon bias reflects gBGC.

### 23.10.7 How does gBGC bias divergence-based dating?

Divergence-based dating assumes stable substitution rates, yet both gBGC and mutation vary across lineages. Base-composition heterogeneity among loci and taxa can bias phylogenetic tree reconstruction, selection tests and codon-usage estimation [68]. Placental-mammal gBGC strength spans two orders of magnitude and scales with effective population size and recombination [15], while in birds gBGC conceals life-history effects on dN/dS until affected changes are separated out [22]. Mutation processes also shift: 10 primate genomes show molecular-clock variation and changing mutation spectra with more clocklike CpG transitions [52]; nonhuman great apes have higher yearly trio mutation rates than humans, aligning divergence times with fossils [51]; human mutation spectra evolve over short timescales [48]; and vertebrate per-generation rates vary 40-fold across 68 species [50]. Comparing dates from GC-conservative sites, CpG transitions and nonstationary models could help settle how gBGC distorts molecular dates.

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
