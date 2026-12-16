# Chapter 29. Pangenomes, organelle-to-nucleus transfer and horizontal gene transfer

**Status: Gene content variation within species (pangenomes), Verified; ongoing transfer of organelle DNA to the nucleus, Verified; horizontal gene transfer in prokaryotes, Verified; horizontal gene transfer as a source of genes in plants and animals, Partly verified; whether accessory genes are mostly adaptive or neutral, Contested; claims of extensive horizontal transfer into the human and tardigrade genomes, Rejected.** A single genome does not hold all the genes of a species. Genes vary in presence among individuals, move from organelles into the nucleus, and sometimes cross species boundaries. This chapter treats three related claims: that a species is better described by a pangenome than by one reference genome, that organelle genomes keep sending DNA to the nucleus, and that genes cross species boundaries often enough to matter.

Related notes in this repository: [endosymbiosis-organelle-origin](../../theories/endosymbiosis-organelle-origin/THEORY.md), [organelle-plastid-muller-ratchet](../../theories/organelle-plastid-muller-ratchet/THEORY.md), [c-value-junk-dna](../../theories/c-value-junk-dna/THEORY.md), [pangenome-hgt-organelle-transfer](../../theories/pangenome-hgt-organelle-transfer/THEORY.md).

## 29.1 Statement and history

### 29.1.1 Statement of the theory

Tettelin and colleagues sequenced six strains of *Streptococcus agalactiae* and described the species by a pan-genome: a core genome shared by all isolates, about 80% of any single genome, plus a dispensable genome of partially shared and strain-specific genes. Extrapolation suggested that new genes would keep appearing even after hundreds of genomes [1]. More generally, a pangenome is the set of all genes present in a species, comprising core genes present in all genomes and accessory genes present in only some; pangenomes arise through horizontal gene gain from other species and differential gene loss, and have been described in both prokaryotes and eukaryotes [49]. Across plant species, variable gene groups are commonly enriched for biotic and abiotic stress genes [3]. A second claim concerns organelle DNA: chloroplasts descend from cyanobacteria. Endosymbiotic theory predicts that bacterial genes entered the eukaryotic lineage through the ancestors of organelles, in episodes tied to the endosymbioses [5]. Alongside organelle-to-nucleus transfer, horizontal transfer is a recognized mechanism of adaptation in bacteria and archaea, and cases between prokaryotes and eukaryotes and between multicellular eukaryotes are also known [8].

### 29.1.2 History and key papers

In 2005, the *Streptococcus agalactiae* study noted that a single genome sequence does not reflect how genetic variability drives pathogenesis within a bacterial species and limits genome-wide screens for vaccine candidates or antimicrobial targets [1]. Also in 2005, Medini and colleagues noted that, given the vast number of unique genes, a bacterial species’ pan-genome might be orders of magnitude larger than any single genome [47]. Baumdicker, Hess and Pfaffelhuber formalized gene gain from an unbounded reservoir and gene loss along a genealogy as the infinitely many genes model, which can separate neutral from adaptive diversity in gene content [2]. By 2015, next-generation sequencing had shifted genome analyses from single or few genomes to hundreds or thousands of genomes [48]. The concept then spread to plants, where single reference genomes were found not to represent the diversity within a species [3]. In organelle evolution, comparison of the *Arabidopsis* genome with cyanobacterial genomes suggested that about 4,500 nuclear genes, about 18% of the total, were acquired from the cyanobacterial ancestor of plastids [4]. In horizontal gene transfer, bacteria have obtained a significant share of their genetic diversity from distantly related organisms [6]. Doolittle argued that if lateral transfer is not trivial in extent, the history of life cannot properly be represented as a tree [7].

## 29.2 What the theory predicts

### 29.2.1 Pangenomes larger than one genome

Assemblies of several individuals of a species should reveal genes absent from the reference, and the number of genes should rise with each genome added (Figures 29.1 and 29.2) [1, 9]. In microbial pangenome graphs, gene families can be classified by presence/absence and genomic neighbourhood into persistent, cloud and one or several shell partitions [50].

### 29.2.2 Accessory genes with different properties

If accessory genes are partly adaptive, they should be enriched for conditionally useful functions such as defence [3, 10]; if they are mostly neutral, their turnover should scale with effective population size [11]. Mechanistic, ecological and evolutionary drivers of and barriers to horizontal gene transfer—including conflict between host chromosomes and the mobile genetic elements that mediate gene exchange—are likely to structure pangenomes [49].

### 29.2.3 Ongoing organelle transfer

Transfer of organelle DNA into the nucleus should be measurable in the laboratory and should leave young insertions that vary within species [12, 13, 14]. In eukaryotes, mitochondrial DNA colonisation of the nuclear genome is ongoing and plays a role in genomic variability; an analysis of 23 eukaryotic species indicated that some mitochondrial regions that populated nuclear genomes can be considered hotspots [67].

### 29.2.4 Horizontal transfer with a signature

A transferred gene should be nested within the donor lineage in phylogenies, physically linked to host DNA and absent from close relatives of the recipient [15, 16]. Bacterial genes transferred into eukaryotes have been classified into two broad types: those maintaining pre-existing functions and those providing new functionality, including altered host nutrition, protection and adaptation to extreme environments [59].

## 29.3 Evidence for

### 29.3.1 Bacterial pangenomes

*S. agalactiae* has a vast gene reservoir [1]. Across bacterial species, genome fluidity correlates with synonymous diversity of the core genome, a measure of effective population size, but not with genome size, phylogeny or recombination rate [11]. In partitioned pangenome graphs of isolate genomes from 439 species and metagenome-assembled genomes from 78 species, the proportion of the shell genome—genes present at intermediate frequencies—was independent of genome size [50].

### 29.3.2 Plant pangenomes

About 20% of *Brassica oleracea* genes are affected by presence/absence variation, including genes for disease resistance, flowering time and glucosinolate metabolism (Figure 29.1) [9]. A pan-genome of 54 *Brachypodium distachyon* lines contains nearly twice the number of genes found in any individual genome; genes present in only some lines are enriched for defence and development, evolve faster and lie closer to transposable elements [10]. The 26 founders of the maize nested association mapping population carry more than 103,000 pan-genes, about a third of them found in all genotypes [17]. A tomato pan-genome of 725 accessions revealed 4,873 genes absent from the reference genome [18]. A soybean graph-based pangenome built from 26 newly assembled and three previously reported genomes found variations undetectable by single-reference short-read mapping [54]; fragmented assemblies of 721 pan-*Zea* individuals annotated 58,944 genes, approximately 44.34% of them dispensable [57].

### 29.3.3 Human pangenome

A draft human pangenome of 47 phased diploid assemblies added 119 million base pairs of polymorphic euchromatic sequence and 1,115 gene duplications relative to the reference GRCh38 [19]. Roughly 90 million of those added base pairs derive from structural variation; in short-read analyses, this reference reduced small-variant discovery errors by 34% and increased structural variants detected per haplotype by 104% compared with GRCh38-based workflows [19].

### 29.3.4 Measured transfer from plastids

Transfer of plastid DNA to the nucleus occurs in about one in 16,000 tobacco pollen grains [12]. Transfer is much more frequent in the male germline: 13 events among 146,000 progeny of transplastomic fathers, against one atypical event among 273,000 transplastomic ovules [13].

### 29.3.5 Young organelle insertions

Nuclear mitochondrial DNA ranges from none or few copies in *Drosophila* to more than 500 in human, rice and *Arabidopsis* [20]. In maize it varies dramatically among inbred lines and even between sources of the same line [14]. Among 66,083 human genomes, more than 99% of people carried at least one of 1,637 nuclear mitochondrial segments, more than 90% of those evaluated inserted after humans diverged from apes, and new germline insertions occur in about one in 10⁴ births [21]. Across 85 eukaryotic genomes, the amount of nuclear mitochondrial DNA correlates strongly with genome size, suggesting that insertion may be limited by the frequency of double-strand breaks [22], although an earlier survey of 13 species found no clear correlation [20]. In mammals, large numbers of nuclear mitochondrial segments in platypus and opossum led authors to hypothesise an earlier colonisation before the prototherian–therian divergence, approximately 160–210 million years ago, with evolution differing between primate and non-primate genomes [67].

### 29.3.6 Horizontal transfer in eukaryotes

Wolbachia DNA, from short pieces to nearly the whole bacterial genome, is found in the genomes of four insect and four nematode species, and some of it is transcribed [23]. Ferns acquired the photoreceptor neochrome from hornworts; the two diverged about 179 million years ago, long after the split of the two plant lineages [15]. The parasitic plant *Striga hermonthica* carries a nuclear gene that clusters with genes of its sorghum host [24]. Cultivated sweet potato contains *Agrobacterium* T-DNA, and one region was found in all 291 cultigens examined but not in close wild relatives [16]. Flowering plants exchange standard mitochondrial genes frequently [25], and the mitochondrial genome of *Amborella* contains six genome equivalents of foreign mitochondrial DNA from green algae, mosses and other angiosperms [26]. A systematic survey of 218 diverse insect genomes reported 1,410 genes acquired via 741 distinct transfers from non-metazoan donors; in diamondback moths, males lacking the transferred gene LOC105383139 after CRISPR-Cas9 editing courted females significantly less [62].

## 29.4 Evidence against, and difficulties

### 29.4.1 Contamination

A tardigrade genome was reported with about one-sixth of its genes acquired by horizontal transfer [27]. Independent sequencing found no support: at most 1–2% of genes were candidates, and the earlier signal came from undetected contamination [28]. Screening with Conterminator reported 2,161,746 contaminated sequences in RefSeq, 114,035 in GenBank and 14,148 in NR [63]. In 43 published arthropod genomes from Ensembl Metazoa, contaminants far outnumbered horizontally transferred genes and were a major confounder of their detection [65].

### 29.4.2 Annotation errors

Errors from fragmented assemblies, contamination and mis-assembly accumulate over many genomes and distort prokaryotic pangenomes unless they are corrected [29]. Furthermore, methods that classify gene families by occurrence usually lack multivariate statistical models to infer partitions and the optimal number of classes, and do not account for genome organisation [50].

### 29.4.3 The human case

The initial analysis of the human genome was reported to contain over 100 genes acquired from bacteria during vertebrate evolution, a claim that was immediately and repeatedly rebutted [25]. About 40 genes were exclusively shared by humans and bacteria, and gene loss combined with sample size effects and rate variation was a more plausible explanation [30]. A 2015 study reported 145 horizontally transferred human genes; reanalysis of those listed with the highest certainty, and of 17 genes from the 2001 genome article, found little or no evidence for transfer [31].

### 29.4.4 Episodic, not continuous, transfer

Phylogenies of eukaryotic gene families with prokaryotic homologues suggest that gene transfer from bacteria to eukaryotes was episodic and coincided with the origins of mitochondria and plastids. Patchy gene distributions reflect differential loss, and continuous lineage-specific transfer, although it sometimes occurs, does not contribute to long-term gene content [5]. In a critical analysis, Martin argued that unlike prokaryotes, eukaryotes show no detectable cumulative effects of lateral gene transfer and do not exhibit pangenomes [66]. Another review noted that whether lateral transfer in eukaryotes is important and widespread remains controversial [61].

### 29.4.5 Incongruent gene trees are not always transfer

In grapevine mitochondrial DNA, incongruence among gene trees was no greater than among chloroplast genes, and the authors attributed it to reconstruction artefacts, too few characters and paralogy rather than rampant transfer [32].

### 29.4.6 Neutral or adaptive pangenomes

Accessory gene turnover in bacteria fits largely neutral evolution [11]. Under the infinitely many genes model, the distributed genome of *Prochlorococcus* fitted neutrality, while that of *Synechococcus* deviated clearly from it [2]. In bacterial population genetics, untangling selection and demography is complicated by the lack of neutral polymorphism, promiscuous genetic exchanges and ill-defined populations, prompting calls for new theory accounting for pervasive selection and strong genetic linkage [51].

### 29.4.7 Instability of new insertions

Plastid DNA newly integrated in the tobacco nucleus is often deleted again, in somatic cells or in meiosis, so integration is balanced by removal [33].

## 29.5 Status and reasoning

### 29.5.1 Status label and its reasons

**Pangenome variation: verified.** Genes absent from the reference genome are found in every well-sampled species, from bacteria [1] to crops [9, 10, 17] and humans [19]. **Ongoing organelle-to-nucleus transfer: verified,** measured directly in tobacco [12, 13] and seen as young insertions that vary within maize and humans [14, 21]. **Horizontal transfer in prokaryotes: verified** [6, 8]. **Horizontal transfer in plants and animals: partly verified,** with well-documented cases [15, 16, 23, 26] but little long-term contribution to eukaryotic gene content [5]. **Adaptive versus neutral accessory genes: contested** [2, 10, 11]. **Extensive transfer into the human and tardigrade genomes: rejected,** because the signal came from gene loss, rate variation and contamination [25, 28, 30, 31].

### 29.5.2 What would change the verdict

The verified verdicts on pangenome variation and ongoing organelle transfer would be weakened if new assemblies stopped uncovering variable genes in well-sampled species, or if organelle insertions proved uniformly ancient and fixed. For accessory genes, current models of pangenome evolution have shortcomings and our view of pangenome variation remains phenomenological and incomplete [49]. For eukaryotic horizontal transfer, failure to eliminate contaminants explained the extensive tardigrade transfer claim [28] and reanalysis found little or no evidence for transfer in the highest-certainty human candidates [31], while a critical analysis argued that eukaryotes show no detectable cumulative effects of lateral transfer [66].

## 29.6 Plants, crops and grapevine

### 29.6.1 Crop pangenomes

Genes for disease resistance, flowering and quality traits are often among the variable genes [9, 18]. In barley, pan-genome assemblies of 20 varieties revealed large inversions, one probably the product of mutation breeding [34]. In 33 genetically diverse rice accessions, a graph-based pangenome identified 171,072 structural variations and 25,549 gene copy number variations [55]. To include wild relatives, researchers have proposed genus-wide super-pangenomes [56].

### 29.6.2 Grapevine pangenome

A graph-based grapevine pangenome built from 18 new phased telomere-to-telomere assemblies and 11 published assemblies, with resequencing of 466 cultivars, mapped 148 loci for 29 traits; including structural variants raised estimated heritability by 22.78% on average [35].

### 29.6.3 Hemizygosity in clones

In the highly heterozygous Chardonnay genome, one in seven genes is hemizygous because of structural variants, and such variants accrue as recessive heterozygotes in clonally propagated lineages [36]. In a clonal crop the two haplotypes of one plant already differ in gene content.

### 29.6.4 Grapevine organelles

The grapevine mitochondrial genome is 773,279 nt long, and 42.4% of the chloroplast genome has been incorporated into it; the only evidence for horizontal transfer into it involves fragments of two closteroviruses that cause leafroll disease [32].

### 29.6.5 Transfer in crops

Sweet potato is a naturally transgenic food crop [16], and the processes that remove plastid insertions from the nucleus may also remove plant transgenes [33].

## 29.7 How to test it with public data

### 29.7.1 Data

Tests use multiple genome assemblies of one species [9, 17, 19, 35], bacterial isolate collections [1], and organelle and nuclear assemblies of the same individual [21, 32].

### 29.7.2 Tools

Prokaryote pangenome clustering uses Roary [37] and Panaroo [29], while PPanGGOLiN partitions microbial pangenome graphs into persistent, cloud and shell partitions [50]. Pangenome graphs are built and analysed with minigraph [38], vg [39], Minigraph-Cactus directly from whole-genome alignments [43] and Giraffe for mapping in polymorphic regions [42], and contamination filtering precedes any horizontal transfer call [28].

### 29.7.3 Analysis

(1) Build gene presence/absence tables and plot pangenome and core size against the number of genomes (Figures 29.1 and 29.2) [9]. (2) Fit a model of gene gain and loss to separate neutral from adaptive turnover [2]. (3) Find organelle-derived segments by aligning organelle genomes to nuclear assemblies, and compare their age and frequency within the species [20, 21]. (4) For each horizontal transfer candidate, require phylogenetic nesting in the donor, physical linkage to host DNA and absence in close relatives [16, 31]. The script [`scripts/ch29_pangenome_figures.py`](../scripts/ch29_pangenome_figures.py) shows how pangenome size grows under open and closed models (Figure 29.2).

### 29.7.4 What would refute it

The claims would be refuted by additional genomes that add no new genes in well-sampled species, by organelle insertions that are all ancient and fixed, or by horizontal transfer candidates that all disappear after contamination filtering.

## 29.8 Recent discoveries, 2015–2026

### 29.8.1 The draft human pangenome

The existing human reference genome is a linear composite of merged haplotypes from more than 20 people, with a single individual contributing most of the sequence, and it contains biases and errors within a framework that does not represent global human genomic variation [40]. One review noted that as thousands of genomes were sequenced, a single reference genome came to be seen as inadequate for many purposes [45]. Another review noted that excluding much common human variation introduces pervasive reference bias, motivating graph-based models built from representative human cohorts [46]. To create a graph-based, telomere-to-telomere representation of global human genomic diversity, the Human Pangenome Reference Consortium launched an international effort [40]. In 2023, the consortium presented a first human pangenome reference containing 47 phased, diploid assemblies from genetically diverse individuals [19]. Relative to GRCh38, the pangenome added 119 million base pairs of euchromatic polymorphic sequence—roughly 90 million derived from structural variation—and 1,115 gene duplications, while revealing new alleles at structurally complex loci [19]. Used with short-read data, it reduced small-variant discovery errors by 34% and increased structural variants detected per haplotype by 104% compared with GRCh38-based workflows [19]. Alongside this resource, graphical pangenome algorithms have been developed for alignment, variant calling and genotyping, though whether pangenome graphs will replace linear references remains unclear [41]. Minigraph-Cactus constructs pangenome graphs directly from whole-genome alignments, scaled to 90 human haplotypes from the consortium (and was also demonstrated on *Drosophila melanogaster*), with accuracy improved by using the Telomere-to-Telomere CHM13 reference [43]. Giraffe improves mapping of pangenomes in polymorphic regions containing single-nucleotide polymorphisms and structural variants with standard computational resources [42]. PanGenie combines a haplotype-resolved pangenome reference with short-read k-mer counts; at 30-fold coverage it ran more than 4 times faster than mapping-based approaches and achieved better genotype concordances for almost all tested variant types and coverages, especially for large insertions (≥50 bp) and variants in repetitive regions [44].

### 29.8.2 Horizontal transfer in animals and the contamination problem

In 2008, a study of bdelloid rotifers reported many telomeric genes appearing to originate in bacteria, fungi and plants—some transcribed with functional spliceosomal introns, and one apparent bacterial gene yielding an active enzyme in *Escherichia coli* [58]. In 2015, an analysis of 26 animal species (10 primates, 12 flies and four nematodes) and a simplified analysis of 14 further vertebrates reported tens or hundreds of active foreign genes, largely concerned with metabolism, and at least 33 new horizontally acquired human genes [60]. In 2017, reanalysis of the highest-certainty candidates among the 145 human genes reported in that 2015 study, alongside 17 genes from the 2001 human genome article, found little or no evidence for horizontal gene transfer [31]. In tardigrades, a 2015 genome analysis reported that approximately one-sixth of genes were horizontally acquired, including stress-tolerance families [27], whereas independent sequencing of *Hypsibius dujardini* in 2016 detected a low level of horizontal transfer and showed that the earlier claim was an artefact of failing to eliminate contaminants before assembly [28]. Reviews also diverged: one classified bacterial transfers into eukaryotes as maintaining pre-existing functions or providing new ones such as altered host nutrition, protection and adaptation to extreme environments [59], another noted that whether eukaryotic lateral transfer is important and widespread remains controversial [61], and a critical analysis argued that eukaryotes show no detectable cumulative effects of lateral transfer [66]. By contrast, a systematic survey of 218 high-quality insect genomes identified 1,410 genes acquired via 741 distinct non-metazoan transfers; lepidopterans carried the highest average number, intron-containing transferred genes showed substantially higher expression, and CRISPR-Cas9 editing of LOC105383139 significantly reduced male courtship of females in diamondback moths [62].

## 29.9 Common mistakes

- Calling a gene horizontally transferred without excluding contamination [28].
- Treating a gene absent from distant species as transferred when differential loss explains its distribution [5, 30].
- Reading pangenome size without correcting annotation errors [29].
- Counting organelle insertions in a nuclear assembly as stable genes; many are deleted again [33].

## 29.10 Open questions

### 29.10.1 How much plant pangenome variation is adaptive, and how much is drift and transposon activity?

Across plant species, variable gene groups are commonly enriched for biotic and abiotic stress genes [3], and in *Brachypodium distachyon* accessory genes are enriched for defence and development, evolve faster and lie closer to transposable elements [10]. In 66 cultivated and wild rice accessions, coding genes likewise show extensive presence/absence variation [53]. Yet current models of pangenome evolution have shortcomings [49].

### 29.10.2 Why do some species accumulate many more organelle insertions than others?

Nuclear mitochondrial DNA ranges from none or few copies in *Drosophila* to more than 500 in human, rice and *Arabidopsis* [20]. Its abundance correlates strongly with genome size across 85 eukaryotic genomes, suggesting limitation by double-strand breaks [22], whereas a 13-species survey found no clear correlation [20]. In mammals, species-specific dynamics and divergent primate versus non-primate evolution further shape these insertions [67]. Comparing insertion and deletion rates across wider taxonomic samples could help clarify what governs accumulation.

### 29.10.3 How often does horizontal transfer between plants occur outside parasitic relationships?

Parasitic plants such as *Striga hermonthica* carry nuclear genes clustering with host genes [24], and flowering plants frequently exchange standard mitochondrial genes [25]. More broadly, whether lateral gene transfer in eukaryotes is important and widespread remains controversial [61].

### 29.10.4 How should a pangenome reference for a clonal crop represent the two haplotypes of each cultivar?

In clonal grapevine, one in seven Chardonnay genes is hemizygous as structural variants accrue as recessive heterozygotes [36]. A graph-based grapevine pangenome using 18 phased telomere-to-telomere assemblies and 11 published assemblies improved trait mapping and heritability estimates [35]. Although pangenome graphs can relate multiple sequence and coordinate systems [41] and be built directly from whole-genome alignments [43], whether they will replace linear references remains unclear [41].

### 29.10.5 Are accessory genes adaptive or neutral?

Across bacteria, genome fluidity correlates with core-genome synonymous diversity, fitting largely neutral turnover [11]; under the infinitely many genes model, *Prochlorococcus* fitted neutrality whereas *Synechococcus* deviated clearly [2]. Conversely, *Brachypodium distachyon* accessory genes are enriched for defence and development [10], and in PPanGGOLiN graphs of 439 isolate species and 78 metagenome-assembled species, shell-genome proportions were independent of genome size, presumably reflecting intermediate-frequency genes involved in adaptation [50]. Yet current models of pangenome evolution have shortcomings and leave pangenome variation phenomenological [49], while bacterial population genetics struggles to untangle selection from demography amid pervasive selection, strong linkage, promiscuous exchange and ill-defined populations [51].

### 29.10.6 How should graph pangenomes be represented and used routinely?

Single linear references exclude common variation and introduce pervasive reference bias [46], motivating graph-based models of related genomes [41]. Tools take distinct approaches: minigraph [38] and vg [39] work with pangenome graphs, Minigraph-Cactus builds graphs directly from whole-genome alignments and scaled to 90 human haplotypes [43], Giraffe improves mapping in polymorphic regions with standard computational resources [42], and PanGenie combines a haplotype-resolved pangenome with short-read k-mer counts for faster genotyping, especially for large insertions (≥50 bp) and repetitive regions [44]. Although 47 phased diploid human assemblies added 119 million base pairs of polymorphic euchromatic sequence relative to GRCh38 [19], it remains unclear whether pangenome graphs will replace linear references [41]. Benchmarking graph structures and coordinate conventions across more species could help clarify how to adopt them.

### 29.10.7 How can contamination be separated from real transfer?

Contamination repeatedly confounds horizontal transfer inference. A tardigrade genome was reported with about one-sixth of its genes horizontally acquired [27], whereas independent sequencing showed that the earlier signal came from undetected contamination [28]; likewise, reanalysis of highest-certainty candidates among 145 reported human transfers found little or no supporting evidence [31]. Public databases hold widespread errors, with Conterminator reporting 2,161,746 contaminated sequences in RefSeq, 114,035 in GenBank and 14,148 in NR [63]. Across 43 Ensembl Metazoa arthropod assemblies, contaminants far outnumbered horizontally transferred genes; combining sequence similarity and synteny helped distinguish them when adequate reference databases were available, prompting recommendations for automated decontamination at submission [65]. Eighteen detection programs published over six years each carry distinct strengths and weaknesses [64]. Pairing independent assemblies with synteny-based screening and cleaner reference databases could help settle disputed claims.

## Figures

![Figure 29.1](../figures/ch29/published/golicz2016_fig2.png)

**Figure 29.1.** Model describing the sizes of core and pangenome. Every genome added using (a) all genes and (b) orthologous gene clusters. Red points correspond to mean value. The pangenome size increases with each added line up to 61,379 genes (35,853 gene families), and extrapolation of pangenome size leads to a predicted pangenome of 63,865±31 genes (37,766±62 gene families). The size of the core genome diminishes with every added line to 49,895 genes (28,532 gene families) with a predicted core genome size of 49,740±164 genes (28,496±91 gene families). ±corresponds to s.e. Reproduced unchanged from Golicz AA, Bayer PE, Barker GC, et al. (2016) The pangenome of an agronomically important crop plant *Brassica oleracea*. *Nature Communications* 7:13390, Figure 2. https://doi.org/10.1038/ncomms13390. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 29.2](../figures/ch29/fig29_2_pangenome_growth.png)

**Figure 29.2.** (a) Pangenome size as genomes are added, when the k-th genome brings 4,000 × k^(−α) genes not seen before, for α = 0.5 (open), 1.0 and 1.5 (closed), starting from 30,000 genes; the core genome shrinks towards 24,000 genes. The values are illustrative. (b) What the model shows. Made with [`scripts/ch29_pangenome_figures.py`](../scripts/ch29_pangenome_figures.py); the calculation is deterministic.

## References

1. Tettelin H, Masignani V, Cieslewicz MJ, et al. (2005) Genome analysis of multiple pathogenic isolates of Streptococcus agalactiae: Implications for the microbial “pan-genome”. *Proceedings of the National Academy of Sciences* 102:13950-13955. https://doi.org/10.1073/pnas.0506758102
2. Baumdicker F, Hess WR, Pfaffelhuber P (2012) The Infinitely Many Genes Model for the Distributed Genome of Bacteria. *Genome Biology and Evolution* 4:443-456. https://doi.org/10.1093/gbe/evs016
3. Bayer PE, Golicz AA, Scheben A, et al. (2020) Plant pan-genomes are the new reference. *Nature Plants* 6:914-920. https://doi.org/10.1038/s41477-020-0733-0
4. Martin W, Rujan T, Richly E, et al. (2002) Evolutionary analysis of Arabidopsis, cyanobacterial, and chloroplast genomes reveals plastid phylogeny and thousands of cyanobacterial genes in the nucleus. *Proceedings of the National Academy of Sciences* 99:12246-12251. https://doi.org/10.1073/pnas.182432999
5. Ku C, Nelson-Sathi S, Roettger M, et al. (2015) Endosymbiotic origin and differential loss of eukaryotic genes. *Nature* 524:427-432. https://doi.org/10.1038/nature14963
6. Ochman H, Lawrence JG, Groisman EA (2000) Lateral gene transfer and the nature of bacterial innovation. *Nature* 405:299-304. https://doi.org/10.1038/35012500
7. Doolittle WF (1999) Phylogenetic Classification and the Universal Tree. *Science* 284:2124-2128. https://doi.org/10.1126/science.284.5423.2124
8. Soucy SM, Huang J, Gogarten JP (2015) Horizontal gene transfer: building the web of life. *Nature Reviews Genetics* 16:472-482. https://doi.org/10.1038/nrg3962
9. Golicz AA, Bayer PE, Barker GC, et al. (2016) The pangenome of an agronomically important crop plant Brassica oleracea. *Nature Communications* 7:13390. https://doi.org/10.1038/ncomms13390
10. Gordon SP, Contreras-Moreira B, Woods DP, et al. (2017) Extensive gene content variation in the Brachypodium distachyon pan-genome correlates with population structure. *Nature Communications* 8:2184. https://doi.org/10.1038/s41467-017-02292-8
11. Andreani NA, Hesse E, Vos M (2017) Prokaryote genome fluidity is dependent on effective population size. *The ISME Journal* 11:1719-1721. https://doi.org/10.1038/ismej.2017.36
12. Huang CY, Ayliffe MA, Timmis JN (2003) Direct measurement of the transfer rate of chloroplast DNA into the nucleus. *Nature* 422:72-76. https://doi.org/10.1038/nature01435
13. Sheppard AE, Ayliffe MA, Blatch L, et al. (2008) Transfer of Plastid DNA to the Nucleus Is Elevated during Male Gametogenesis in Tobacco. *Plant Physiology* 148:328-336. https://doi.org/10.1104/pp.108.119107
14. Lough AN, Roark LM, Kato A, et al. (2008) Mitochondrial DNA Transfer to the Nucleus Generates Extensive Insertion Site Variation in Maize. *Genetics* 178:47-55. https://doi.org/10.1534/genetics.107.079624
15. Li FW, Villarreal JC, Kelly S, et al. (2014) Horizontal transfer of an adaptive chimeric photoreceptor from bryophytes to ferns. *Proceedings of the National Academy of Sciences* 111:6672-6677. https://doi.org/10.1073/pnas.1319929111
16. Kyndt T, Quispe D, Zhai H, et al. (2015) The genome of cultivated sweet potato contains Agrobacterium T-DNAs with expressed genes: An example of a naturally transgenic food crop. *Proceedings of the National Academy of Sciences* 112:5844-5849. https://doi.org/10.1073/pnas.1419685112
17. Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
18. Gao L, Gonda I, Sun H, et al. (2019) The tomato pan-genome uncovers new genes and a rare allele regulating fruit flavor. *Nature Genetics* 51:1044-1051. https://doi.org/10.1038/s41588-019-0410-2
19. Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
20. Richly E, Leister D (2004) NUMTs in Sequenced Eukaryotic Genomes. *Molecular Biology and Evolution* 21:1081-1084. https://doi.org/10.1093/molbev/msh110
21. Wei W, Schon KR, Elgar G, et al. (2022) Nuclear-embedded mitochondrial DNA sequences in 66,083 human genomes. *Nature* 611:105-114. https://doi.org/10.1038/s41586-022-05288-7
22. Hazkani-Covo E, Zeller RM, Martin W (2010) Molecular Poltergeists: Mitochondrial DNA Copies (numts) in Sequenced Nuclear Genomes. *PLoS Genetics* 6:e1000834. https://doi.org/10.1371/journal.pgen.1000834
23. Dunning Hotopp JC, Clark ME, Oliveira DCSG, et al. (2007) Widespread Lateral Gene Transfer from Intracellular Bacteria to Multicellular Eukaryotes. *Science* 317:1753-1756. https://doi.org/10.1126/science.1142490
24. Yoshida S, Maruyama S, Nozaki H, et al. (2010) Horizontal Gene Transfer by the Parasitic Plant Striga hermonthica. *Science* 328:1128. https://doi.org/10.1126/science.1187145
25. Bergthorsson U, Adams KL, Thomason B, et al. (2003) Widespread horizontal transfer of mitochondrial genes in flowering plants. *Nature* 424:197-201. https://doi.org/10.1038/nature01743
26. Rice DW, Alverson AJ, Richardson AO, et al. (2013) Horizontal Transfer of Entire Genomes via Mitochondrial Fusion in the Angiosperm Amborella. *Science* 342:1468-1473. https://doi.org/10.1126/science.1246275
27. Boothby TC, Tenlen JR, Smith FW, et al. (2015) Evidence for extensive horizontal gene transfer from the draft genome of a tardigrade. *Proceedings of the National Academy of Sciences* 112:15976-15981. https://doi.org/10.1073/pnas.1510461112
28. Koutsovoulos G, Kumar S, Laetsch DR, et al. (2016) No evidence for extensive horizontal gene transfer in the genome of the tardigrade Hypsibius dujardini. *Proceedings of the National Academy of Sciences* 113:5053-5058. https://doi.org/10.1073/pnas.1600338113
29. Tonkin-Hill G, MacAlasdair N, Ruis C, et al. (2020) Producing polished prokaryotic pangenomes with the Panaroo pipeline. *Genome Biology* 21:180. https://doi.org/10.1186/s13059-020-02090-4
30. Salzberg SL, White O, Peterson J, et al. (2001) Microbial Genes in the Human Genome: Lateral Transfer or Gene Loss? *Science* 292:1903-1906. https://doi.org/10.1126/science.1061036
31. Salzberg SL (2017) Horizontal gene transfer is not a hallmark of the human genome. *Genome Biology* 18:85. https://doi.org/10.1186/s13059-017-1214-2
32. Goremykin VV, Salamini F, Velasco R, et al. (2008) Mitochondrial DNA of Vitis vinifera and the Issue of Rampant Horizontal Gene Transfer. *Molecular Biology and Evolution* 26:99-110. https://doi.org/10.1093/molbev/msn226
33. Sheppard AE, Timmis JN (2009) Instability of Plastid DNA in the Nuclear Genome. *PLoS Genetics* 5:e1000323. https://doi.org/10.1371/journal.pgen.1000323
34. Jayakodi M, Padmarasu S, Haberer G, et al. (2020) The barley pan-genome reveals the hidden legacy of mutation breeding. *Nature* 588:284-289. https://doi.org/10.1038/s41586-020-2947-8
35. Liu Z, Wang N, Su Y, et al. (2024) Grapevine pangenome facilitates trait genetics and genomic breeding. *Nature Genetics* 56:2804-2814. https://doi.org/10.1038/s41588-024-01967-5
36. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
37. Page AJ, Cummins CA, Hunt M, et al. (2015) Roary: rapid large-scale prokaryote pan genome analysis. *Bioinformatics* 31:3691-3693. https://doi.org/10.1093/bioinformatics/btv421
38. Li H, Feng X, Chu C (2020) The design and construction of reference pangenome graphs with minigraph. *Genome Biology* 21:265. https://doi.org/10.1186/s13059-020-02168-z
39. Garrison E, Sirén J, Novak AM, et al. (2018) Variation graph toolkit improves read mapping by representing genetic variation in the reference. *Nature Biotechnology* 36:875-879. https://doi.org/10.1038/nbt.4227
40. Wang T, Antonacci-Fulton L, Howe K, et al. (2022) The Human Pangenome Project: a global resource to map genomic diversity. *Nature* 604:437-446. https://doi.org/10.1038/s41586-022-04601-8
41. Eizenga JM, Novak AM, Sibbesen JA, et al. (2020) Pangenome Graphs. *Annual Review of Genomics and Human Genetics* 21:139-162. https://doi.org/10.1146/annurev-genom-120219-080406
42. Sirén J, Monlong J, Chang X, et al. (2021) Pangenomics enables genotyping of known structural variants in 5202 diverse genomes. *Science* 374:abg8871. https://doi.org/10.1126/science.abg8871
43. Hickey G, Monlong J, Ebler J, et al. (2024) Pangenome graph construction from genome alignments with Minigraph-Cactus. *Nature Biotechnology* 42:663-673. https://doi.org/10.1038/s41587-023-01793-w
44. Ebler J, Ebert P, Clarke WE, et al. (2022) Pangenome-based genome inference allows efficient and accurate genotyping across a wide spectrum of variant classes. *Nature Genetics* 54:518-525. https://doi.org/10.1038/s41588-022-01043-w
45. Sherman RM, Salzberg SL (2020) Pan-genomics in the human genome era. *Nature Reviews Genetics* 21:243-254. https://doi.org/10.1038/s41576-020-0210-7
46. Paten B, Novak AM, Eizenga JM, et al. (2017) Genome graphs and the evolution of genome inference. *Genome Research* 27:665-676. https://doi.org/10.1101/gr.214155.116
47. Medini D, Donati C, Tettelin H, et al. (2005) The microbial pan-genome. *Current Opinion in Genetics & Development* 15:589-594. https://doi.org/10.1016/j.gde.2005.09.006
48. Vernikos G, Medini D, Riley DR, et al. (2015) Ten years of pan-genome analyses. *Current Opinion in Microbiology* 23:148-154. https://doi.org/10.1016/j.mib.2014.11.016
49. Brockhurst MA, Harrison E, Hall JPJ, et al. (2019) The Ecology and Evolution of Pangenomes. *Current Biology* 29:R1094-R1103. https://doi.org/10.1016/j.cub.2019.08.012
50. Gautreau G, Bazin A, Gachet M, et al. (2020) PPanGGOLiN: Depicting microbial diversity via a partitioned pangenome graph. *PLOS Computational Biology* 16:e1007732. https://doi.org/10.1371/journal.pcbi.1007732
51. Rocha EPC (2018) Neutral Theory, Microbial Practice: Challenges in Bacterial Population Genetics. *Molecular Biology and Evolution* 35:1338-1347. https://doi.org/10.1093/molbev/msy078
53. Zhao Q, Feng Q, Lu H, et al. (2018) Pan-genome analysis highlights the extent of genomic variation in cultivated and wild rice. *Nature Genetics* 50:278-284. https://doi.org/10.1038/s41588-018-0041-z
54. Liu Y, Du H, Li P, et al. (2020) Pan-Genome of Wild and Cultivated Soybeans. *Cell* 182:162-176.e13. https://doi.org/10.1016/j.cell.2020.05.023
55. Qin P, Lu H, Du H, et al. (2021) Pan-genome analysis of 33 genetically diverse rice accessions reveals hidden genomic variations. *Cell* 184:3542-3558.e16. https://doi.org/10.1016/j.cell.2021.04.046
56. Khan AW, Garg V, Roorkiwal M, et al. (2020) Super-Pangenome by Integrating the Wild Side of a Species for Accelerated Crop Improvement. *Trends in Plant Science* 25:148-158. https://doi.org/10.1016/j.tplants.2019.10.012
57. Gui S, Wei W, Jiang C, et al. (2022) A pan-Zea genome map for enhancing maize improvement. *Genome Biology* 23:178. https://doi.org/10.1186/s13059-022-02742-7
58. Gladyshev EA, Meselson M, Arkhipova IR (2008) Massive Horizontal Gene Transfer in Bdelloid Rotifers. *Science* 320:1210-1213. https://doi.org/10.1126/science.1156407
59. Husnik F, McCutcheon JP (2018) Functional horizontal gene transfer from bacteria to eukaryotes. *Nature Reviews Microbiology* 16:67-79. https://doi.org/10.1038/nrmicro.2017.137
60. Crisp A, Boschetti C, Perry M, et al. (2015) Expression of multiple horizontally acquired genes is a hallmark of both vertebrate and invertebrate genomes. *Genome Biology* 16:50. https://doi.org/10.1186/s13059-015-0607-3
61. Danchin EGJ (2016) Lateral gene transfer in eukaryotes: tip of the iceberg or of the ice cube? *BMC Biology* 14:101. https://doi.org/10.1186/s12915-016-0330-x
62. Li Y, Liu Z, Liu C, et al. (2022) HGT is widespread in insects and contributes to male courtship in lepidopterans. *Cell* 185:2975-2987.e10. https://doi.org/10.1016/j.cell.2022.06.014
63. Steinegger M, Salzberg SL (2020) Terminating contamination: large-scale search identifies more than 2,000,000 contaminated entries in GenBank. *Genome Biology* 21:115. https://doi.org/10.1186/s13059-020-02023-1
64. Cornet L, Baurain D (2022) Contamination detection in genomic data: more is not enough. *Genome Biology* 23:60. https://doi.org/10.1186/s13059-022-02619-9
65. Francois CM, Durand F, Figuet E, et al. (2020) Prevalence and Implications of Contamination in Public Genomic Resources: A Case Study of 43 Reference Arthropod Assemblies. *G3 Genes|Genomes|Genetics* 10:721-730. https://doi.org/10.1534/g3.119.400758
66. Martin WF (2017) Too Much Eukaryote LGT. *BioEssays* 39:1700115. https://doi.org/10.1002/bies.201700115
67. Calabrese FM, Balacco DL, Preste R, et al. (2017) NumtS colonization in mammalian genomes. *Scientific Reports* 7:16357. https://doi.org/10.1038/s41598-017-16750-2
