# Chapter 12. Introgression and hybrid speciation

**Status: Introgression Verified; homoploid hybrid speciation Partly verified.** Genome data show that gene flow between species is common, that introgressed alleles can be adaptive, as for EPAS1 in Tibetans, mimicry genes in Heliconius and highland adaptation in maize, and that much introgressed ancestry is removed by selection. Hybridization can also found new species, most clearly through allopolyploidy in plants; hybrid speciation without a change in ploidy has strong support in only a few cases, such as the wild sunflowers and the Italian sparrow.

Related notes in this repository: [introgression-hybrid-swarm](../../theories/introgression-hybrid-swarm/THEORY.md), [rieseberg-complementary-gene-hybrid-speciation](../../theories/rieseberg-complementary-gene-hybrid-speciation/THEORY.md), [hybrid-zone-dynamics](../../theories/hybrid-zone-dynamics/THEORY.md), [barton-hybrid-sink-barrier](../../theories/barton-hybrid-sink-barrier/THEORY.md), [bateson-dobzhansky-muller-incompatibilities](../../theories/bateson-dobzhansky-muller-incompatibilities/THEORY.md), [allopolyploidy-secondary-polyploidy](../../theories/allopolyploidy-secondary-polyploidy/THEORY.md).

## 12.1 Statement and history

### 12.1.1 Statement of the theory

Introgression is the movement of alleles from one species or population into another through hybridization and repeated backcrossing. Abbott and colleagues described the opposite effects of hybridization on speciation: it can slow or reverse divergence through gene flow, accelerate it through adaptive introgression, or create a species almost at once through allopolyploidy [2]. Harrison and Larson stressed that species boundaries are semipermeable, with gene exchange varying across the genome [3]. Many groups of closely related species have reticulate phylogenies, as recent genomic analyses show in many insects and vertebrates and in microbes and plants; in multicellular eukaryotes, hybridization and introgression among related species are probably more important than lateral gene transfer in disrupting strictly tree-like phylogenies, and can affect all parts of the tree of life, not only recent species at the tips [39]. Whole-genome studies have documented ancient hybridization in a diverse array of taxa, including mammals, birds, fish, fungi and insects, and adaptive introgression in an increasing number of systems, although demonstrating the adaptive function of introgressed regions remains difficult [40].

### 12.1.2 History and key papers

Botanists long believed that hybridization, especially followed by chromosome doubling (allopolyploidy), was an important source of new species, while it was seen as unimportant in animals; Mallet summarised new genetic evidence that hybrid speciation without polyploidy is also more common than thought in plants and animals [1]. Genome-wide tests for introgression came from human evolution. The Neanderthal genome sequence showed that Neanderthals share more variants with present-day Eurasians than with sub-Saharan Africans, implying gene flow into the ancestors of non-Africans [4]. Green and colleagues defined D from counts of the discordant site patterns ABBA and BABA, and estimated that 1–4% of the genomes of present-day non-Africans derives from Neanderthals [4]. For the ordered set (P1, P2, P3, O), D = (nABBA − nBABA) / (nABBA + nBABA); ABBA is the pattern in which P2 and P3 share the derived allele and P1 carries the ancestral allele, and BABA is the pattern in which P1 and P3 share the derived allele (Figure 12.3) [4, 5]. Durand and colleagues derived the expectation of the D statistic, which compares the two discordant gene trees ABBA and BABA in a four-taxon tree; it is insensitive to ancestral population sizes but assumes randomly mating ancestral populations [5]. Patterson and colleagues released these and related f statistics as ADMIXTOOLS, including the f4-ratio, which estimates an admixture proportion as a ratio of two f4 statistics under a specified phylogeny [6]. In 2014, Sankararaman and colleagues systematically inferred Neanderthal haplotypes across 1,004 present-day human genomes, reporting enrichment for keratin-filament genes in high-frequency regions and gene enrichment in regions depleted of Neanderthal ancestry, implying selection to remove Neanderthal genetic material [26]. By 2015, Racimo and colleagues reviewed statistical methods developed to detect archaic introgressed fragments in modern human genomes and test whether positive selection had acted on them, noting increasing evidence for beneficial archaic variants that may have accelerated adaptation [37].

## 12.2 What the theory predicts

### 12.2.1 Asymmetric gene trees

Without gene flow, incomplete lineage sorting makes ABBA and BABA site patterns equally common; gene flow between P3 and P2 creates an excess of ABBA, so D > 0 (Figure 12.2) [5]. Patterson’s D is a genome-wide test of that asymmetry. The related fd statistic estimates the fraction of introgression in a window and is the preferred scan for introgressed loci (Figure 12.3) [17].

### 12.2.2 Selection sorts introgressed ancestry

If foreign alleles are often deleterious in the new background, introgressed ancestry should be depleted in low-recombination regions and near selected genes [7, 8]. Because a foreign allele is removed together with linked deleterious alleles when recombination is rare, retained introgressed ancestry should be more common where recombination is high (Figure 12.4) [7, 62]. If some are adaptive, they should rise to high frequency where they help, for example along an environmental gradient (Figure 12.1) [9]. How clines and hybrid zones act as barriers to gene flow is treated in [Chapter 12b](12b-clines-tension-zones-gene-flow-barriers.md).

### 12.2.3 Hybrid speciation

A homoploid hybrid species should carry a mosaic of parental genomes, be reproductively isolated from both parents, and owe that isolation to hybridization [10].

## 12.3 Evidence for

### 12.3.1 Archaic introgression in humans

Tibetans carry an EPAS1 haplotype, linked to high-altitude adaptation, that was introduced from Denisovans or a related population; its pattern makes incomplete lineage sorting an unlikely explanation [11]. The candidate region is a 32.7 kb stretch of EPAS1. A five-SNP motif, AGGAA, matches the Denisovan haplotype and is common in the 40 Tibetans sequenced, absent from the 40 Han individuals in the same study, and nearly absent from worldwide samples [11]. This Tibetan EPAS1 haplotype came from the East Asian-specific Denisovan introgression event and remained selectively neutral for a long time before positive selection occurred, possibly concurrent with permanent inhabitation of the Tibetan Plateau after the Last Glacial Maximum [38].

### 12.3.2 Mimicry in Heliconius

Three co-mimics, H. melpomene, H. timareta and H. elevatus, have exchanged genes at the two regions that control mimicry pattern [12]. Across twenty Heliconius genome assemblies, gene flow has obscured ancient relationships over large parts of the genome, and introgressed loci are underrepresented in low-recombination and gene-rich regions, consistent with purging of foreign alleles linked to incompatibility loci [62].

### 12.3.3 Animals generally

Hedrick compared adaptive introgression with new mutation and standing variation and listed examples including MHC genes, pesticide resistance in mice, black coat colour in wolves and beak traits in Darwin’s finches [13]. Edelman and Mallet concluded that introgression is an important source of variation for adaptation, especially when species expand their range or face changing environments [14].

### 12.3.4 Selection against introgression

Schumer and colleagues inferred ancestry in 690 swordtail individuals from three hybrid populations. In all three, ancestry from the minor parent is more common in regions of high recombination and with fewer selected sites, and the same pattern appears in human and archaic admixture [7]. Simulations show that deleterious variation alone can produce such correlations, and that admixture can temporarily lower the load of a small population [8]. Using estimates of Neanderthal inbreeding and mutational fitness effects, Harris and Nielsen inferred that Neanderthals had at least 40% lower fitness than humans on average, which predicts reduced Neanderthal introgression near genes without invoking epistasis [33].

### 12.3.5 Homoploid hybrid species

Linkage mapping showed extensive genomic reorganization in the hybrid sunflower Helianthus anomalus relative to its parents H. annuus and H. petiolaris, including parental structural differences and rearrangements associated with hybrid speciation [64]. In wild sunflowers, species in the most extreme habitats are ancient hybrids, and most of their trait differences can be recreated by complementary gene action in synthetic hybrids, with the same combinations of parental chromosome segments [15]. Those three hybrid species are H. anomalus on sand dunes, H. deserticola on the desert floor and H. paradoxus in salt marshes [15]. The Italian sparrow genome is a mosaic of its two parent species, with novel divergence concentrated on the Z chromosome and in genes for traits that separate the species [16]. In Darwin’s finches, a cross-island migrant bred with a native species to form a self-perpetuating hybrid population reproductively isolated from both parents [43]. The immigrant was a Geospiza conirostris male from Española, more than 100 km from Daphne Major; the lineage bred endogamously from the second generation, and reproductive isolation was established in three generations [43]. Genetic markers also supported an avian hybrid-species interpretation for the Amazonian golden-crowned manakin [44].

## 12.4 Evidence against, and difficulties

### 12.4.1 Hybrid speciation is rarely proven

Schumer, Rosenthal and Andolfatto proposed criteria for homoploid hybrid speciation and concluded that, although hybridization is common, strong evidence for its role in speciation is limited to a few cases [10].

### 12.4.2 D is not a map of introgression

In small genomic windows, D is inflated where effective population size is low, so its outliers cluster in regions of low diversity; the related ƒd statistic is better for locating introgressed loci [17]. Martin, Davey and Jiggins defined fd = S(P1, P2, P3, O) / S(P1, PD, PD, O), where S is the numerator of D and PD is whichever of P2 or P3 has the higher derived-allele frequency at that site; unlike windowed D, fd is not inflated simply because diversity is low (Figure 12.3) [17]. D can also be raised by ancestral population structure [5]. A sensitivity analysis showed that D depends primarily on population size scaled by generations since divergence, and the authors advise applying it only with critical reservation where population sizes are large relative to branch lengths [42].

### 12.4.3 Neutral or harmful introgression

Much introgressed ancestry is removed by selection [7], and introgressed segments can carry deleterious variants or reduce yield [18, 19].

### 12.4.4 Separating introgression from shared ancestry

Shared haplotypes can result from incomplete lineage sorting; tests need haplotype length, divergence or explicit models [11, 17].

## 12.5 Status and reasoning

### 12.5.1 Status label and its reasons

**Introgression: verified. Homoploid hybrid speciation: partly verified.** Gene flow between species is detected with several independent methods and in many groups [4, 12, 14], and adaptive introgression is supported by functional and environmental evidence [9, 11]. Hybrid speciation without polyploidy meets strict criteria in only a few systems [10, 15, 16].

### 12.5.2 What would change the verdict

Confirming homoploid hybrid speciation requires mosaic parental ancestry, reproductive isolation from both parents and evidence that hybridization caused that isolation [10]. Whole-genome reviews note that several new homoploid hybrid speciation events have been reported, though determining their frequency in nature remains challenging [40]. Avian studies add a pedigree-documented, reproductively isolated lineage in Darwin’s finches [43] and the golden-crowned manakin, with its unique golden-coloured display crown [44]. HyDe-CNN selects among candidate hybridization scenarios while allowing for linked loci; it was trained and tested on coalescent simulations and applied to Heliconius butterflies [45]. More systems meeting all three criteria across diverse clades could help upgrade homoploid hybrid speciation, whereas introgression would lose its Verified grade only if ancestral structure and incomplete lineage sorting explained gene-flow signals across taxa.

## 12.6 Plants, crops and grapevine

### 12.6.1 Plants

Suarez-Gonzalez, Lexer and Cronk argue that plant studies of adaptive introgression should combine four lines of evidence, introgression, selection, phenotype and fitness, and that the last two are rarely measured [20]. In autotetraploid Arabidopsis arenosa on serpentine soils in the Austrian Alps, several alleles with selective-sweep signatures appear to have been introgressed from A. lyrata [65]. In Populus trichocarpa, a telomeric region of chromosome 15 carries P. balsamifera ancestry and candidate genes for local adaptation, including PRR5 and COMT1 [66]. Burgarella and colleagues noted that most crops still exchange alleles with wild relatives despite reduced genetic variability, and argued that screening existing wild introgression in cultivated gene pools may uncover diversity relevant for crop adaptation to environmental change [58].

### 12.6.2 Maize

Using 189 individuals from nine sympatric maize–mexicana populations, Hufford and colleagues found introgression in both directions, except near cross-incompatibility and domestication loci, and evidence suggestive of adaptive mexicana alleles in highland maize [21]. Calfee and colleagues found that most mexicana ancestry in maize entered over 1,000 generations ago, is depleted in low-recombination regions and near domestication genes, and increases with elevation (Figure 12.1) [9]. Yang and colleagues traced modern maize to admixture between ancient maize and mexicana in the highlands of Mexico about 4,000 years after domestication began [22]. Mexicana introgression also lowers the prevalence of deleterious alleles in highland maize [23]. Specific highland mexicana introgressions include the 13 Mb inversion Inv4m, which alters expression of photosynthesis and chloroplast-physiology genes [55], and the phospholipase gene HPC1, which modulates phosphatidylcholine levels and has an adaptive effect partly through earlier flowering [56].

### 12.6.3 Sunflower

Wild introgressions brought more than 3,000 new genes into cultivated sunflower and lowered load in coding sequence but mostly reduced yield and quality, and introgressions from more distant species were more often harmful [19].

### 12.6.4 Grapevine

Myles and colleagues found evidence of introgression from local wild grapes as cultivated grapes moved into Europe [24]. With 3,525 accessions, Dong and colleagues inferred that domestication occurred concurrently about 11,000 years ago in Western Asia and the Caucasus, and that the Western Asian domesticates introgressed with ancient wild western ecotypes as they dispersed into Europe [25]. TreeMix inferred a migration edge from the western wild ecotype Syl-W into a population ancestral to European wine-grape groups, with estimated weight 0.114, and a further edge into the western European wine group with weight 0.292 [25]. Xiao and colleagues found continuous gene flow from European wild grapes into wine grapes over the past ~2,000 years; introgressed regions were enriched for aroma genes but also raised the deleterious burden [18]. Because grape cultivars are propagated clonally, an introgressed segment present in a widely planted cultivar is copied without recombination for as long as the cultivar is grown. The two studies differ on the number of domestication events: an analysis of 204 Vitis vinifera genomes supported a single domestication in Western Asia, followed by numerous and pervasive introgressions from European wild populations [57]. Structural variants accrue as recessive heterozygotes in clonally propagated grapevine lineages despite strong purifying selection [50].

## 12.7 How to test it with public data

### 12.7.1 Data

Testing requires whole genomes from at least three ingroup taxa and an outgroup, for example maize, mexicana and parviglumis with Tripsacum, or cultivated, European wild and Asian wild grapes with another Vitis species [9, 18].

### 12.7.2 Tools

Analyses can use ADMIXTOOLS for D and f statistics [6], Dsuite or ABBABABAwindows for ƒd in windows [17], local ancestry callers such as ELAI, Ancestry_HMM or RFMix, and msprime simulations for null models.

### 12.7.3 Analysis

(1) Compute genome-wide D with block jackknife standard errors [5]. (2) Locate introgressed regions with ƒd or local ancestry, not with windowed D [17]. (3) Test whether introgressed ancestry correlates with recombination and gene density [7, 9]. (4) For candidate adaptive introgression, require high frequency in the recipient, long haplotypes and an environmental or phenotypic link [20]. The script [`scripts/ch12_introgression_figures.py`](../scripts/ch12_introgression_figures.py) simulates D under incomplete lineage sorting and gene flow (Figure 12.2). The ABBA–BABA patterns and the fd denominator are drawn by [`scripts/fig12_3_abba_baba_fd.py`](../scripts/fig12_3_abba_baba_fd.py) (Figure 12.3). The recombination barrier is drawn by [`scripts/fig12_4_recombination_barrier.py`](../scripts/fig12_4_recombination_barrier.py) (Figure 12.4).

### 12.7.4 What would break the theory

Introgression would be refuted if D statistics became zero once ancestral structure and rate variation were modelled, in all cases thought to show gene flow. Hybrid speciation would fail if candidate hybrid lineages were not reproductively isolated from their parents.

## 12.8 Recent discoveries, 2015–2026

### 12.8.1 Maps of archaic introgression in present-day humans

In 2014, a Neanderthal haplotype map across 1,004 present-day humans reported keratin-filament gene enrichment in high-frequency regions, disease-risk alleles, and an approximately fivefold reduction of Neanderthal ancestry on the X chromosome [26]. Surveying archaic sequences worldwide, including 35 Melanesian Islands individuals, Vernot and colleagues found Neanderthal DNA in all non-African genomes surveyed but significant Denisovan ancestry only in Melanesians, suggesting multiple Neanderthal interbreeding events and one Denisovan event [27]. Across 257 high-coverage genomes from 120 populations, including 20 Oceanians, Sankararaman and colleagues found larger average Denisovan than Neanderthal fragments in Oceanians (p = 0.00004), implying more recent Denisovan admixture, and more South Asian Denisovan ancestry than models expected (p = 0.0013) [28]. Both ancestries were depleted near genes, on chromosome X and near testis-expressed genes (p = 1.2 × 10⁻⁷ to 3.2 × 10⁻⁷ for Denisovan; 2.2 × 10⁻³ to 2.9 × 10⁻³ for Neanderthal), suggesting that reduced male fertility may be a general feature of mixtures of human populations diverged by >500,000 years [28]. By contrast, a reference-free analysis of 5,639 Eurasian and Oceanian genomes found Denisovan ancestry in East and South Asia and Papuans with two components differing in similarity to the Altai Denisovan, indicating at least two admixture events [29]. Applying IBDmix without a modern reference population to 2,504 diverse individuals revealed stronger Neanderthal ancestry in African individuals than previously thought, explained by back-migration predominantly from ancestral Europeans and early human gene flow into Neanderthals [30]. Across more than 300 genomes spanning the past 50,000 years, Iasi and colleagues attributed the vast majority of Neanderthal gene flow to one shared extended period 50,500–43,500 years ago, followed rapidly by most positive and negative selection [31].

### 12.8.2 Machine-learning detection of introgressed segments

Schrider and Kern reviewed supervised machine learning as a new paradigm in computational population genomics, noting applications that outperformed competing methods and arguing that the approach remained underutilised [46]. To locate introgressed loci, Schrider and colleagues developed FILET (Finding Introgressed Loci via Extra-Trees), combining summary statistics across two populations with greater power than competing methods and, in most situations, inferring donor and recipient direction [47]. Applied to outbred diploid Drosophila sechellia and D. simulans genomes, FILET confirmed appreciable recent introgression, some possibly adaptive, primarily from D. simulans to D. sechellia [47]. For adaptive introgression, Gower and colleagues trained convolutional neural networks (CNNs) on simulated genotype matrices from donor, recipient and related non-introgressed populations without specifying an analytical allele-frequency model, separating adaptive introgression from neutrality and selective sweeps [48]. Their CNN reached 95% accuracy on simulated data even for unphased genomes, declined only moderately under heterosis, and was applied as a proof of concept to phased and unphased human datasets to detect adaptive introgression candidates [48]. Accounting for linked loci in four-taxon tests (((P1, P2), P3), Out), Blischak, Barker and Gutenkunst developed HyDe-CNN using CNNs on windowed pairwise nucleotide divergence (dXY) matrices; trained on coalescent simulations, it accurately selected hybridization models across a wide parameter space and was applied to Heliconius butterflies [45]. Combining deep learning with Approximate Bayesian Computation, Mondal, Bertranpetit and Lao inferred Eurasian demographic history and found support for a third archaic introgression in all Asian and Oceanian populations, related to the Neanderthal–Denisova clade or diverged early from the Denisova lineage [49].

### 12.8.3 Introgression and structural variants in crop and wild relatives

In grapevine, assembling the heterozygous Chardonnay genome showed that one in seven genes is hemizygous due to structural variants (SVs), and population comparisons with wild progenitors showed strong purifying selection against SVs, particularly inversions and translocations [50]. SVs still accrue as recessive heterozygotes in clonally propagated grapevine lineages and mark wild–cultivated divergence outliers, including independent large, complex inversions at the sex-determination and berry-colour loci [50]. In wild sunflowers, resequencing 1,506 individuals across Helianthus annuus, H. petiolaris and H. argophyllus identified 37 non-recombining haplotype blocks (1–100 Mbp) frequently associated with SVs, often appearing to represent introgressions from other, possibly extinct congeners, and controlling traits including a 77-day flowering difference in H. argophyllus [53]. In highland maize, transcriptomic profiling across nine tissues showed that the 13 Mb inversion Inv4m, introgressed from Zea mays ssp. mexicana, strongly affects photosynthesis and chloroplast-physiology gene expression, although causal alleles inside Inv4m were not confidently identified [55]. A separate highland mexicana introgression at HPC1 carries a protein-impairing polymorphism that modulates phosphatidylcholine levels and has an adaptive effect partly via earlier flowering [56]. Pangenome studies of two other crops report structural variation without describing it as introgression. In tomato, long-read sequencing of 100 diverse lines captured 238,490 SVs, revealed large-scale intermixing of diverse genotypes and showed that SVs modified fruit flavour, size and production [51]; a graph pangenome from 838 genomes raised average estimated heritability across 20,323 expression and metabolite traits from 0.33 to 0.41, a 24% increase [52]. In barley, chromosome-scale assemblies of 20 varieties and sequencing of 300 gene-bank accessions revealed abundant large inversions, one probably the product of mutation breeding and another tightly linked to a locus involved in the expansion of geographical range [54].

## 12.9 Common mistakes

- Reading the value of D as the proportion of admixture.
- Using windowed D to locate introgressed genes [17].
- Calling any hybrid lineage a hybrid species without evidence that hybridization caused reproductive isolation [10].
- Assuming introgressed alleles at high frequency are adaptive without a null model that includes demography and selection against introgression [8].

## 12.10 Open questions

### 12.10.1 How often does introgression supply adaptive alleles compared with standing variation and new mutation [13, 14]?

Comparative surveys of animals have documented cases of adaptive introgression alongside new mutation and standing variation, including MHC genes, mouse pesticide resistance, wolf coat colour and finch beak traits [13], and have concluded that introgression is an important adaptive source particularly during range expansion or environmental change [14]. Because demonstrating the adaptive function of introgressed regions remains difficult [40], and plant studies rarely measure phenotype and fitness alongside introgression and selection signals [20], the relative contribution of introgression versus mutation and standing variation remains uncertain. Systematic comparisons pairing ancestry inference with phenotypic and fitness tests across ecological transitions could help settle how frequently introgression supplies adaptive alleles.

### 12.10.2 How many proposed homoploid hybrid species meet strict criteria [10]?

Strict criteria require a candidate homoploid hybrid species to combine a mosaic of parental genomes with reproductive isolation from both parents that arose because of hybridization, and Schumer, Rosenthal and Andolfatto concluded that strong evidence was limited to a few cases [10]. Wild sunflowers [15] and the Italian sparrow [16] have strong support, while recent avian studies add a pedigree-tracked Darwin’s finch lineage [43] and the golden-crowned manakin [44]. Whole-genome reviews note that several new homoploid hybrid speciation events have been reported, yet determining their frequency in nature remains challenging [40]. HyDe-CNN selects among candidate hybridization scenarios while allowing for linked loci; it was trained and tested on coalescent simulations and applied to Heliconius butterflies [45]. Combining such model-selection tools with direct crossing and genetic tests of hybrid-derived reproductive isolation across candidate taxa could help resolve how many proposed hybrid species satisfy all three criteria.

### 12.10.3 In clonal crops such as grapevine, how much introgressed load is hidden in heterozygotes, and can breeding separate it from useful wild alleles [18]?

In wine grapes, continuous gene flow from European wild grapes over the past ~2,000 years enriched introgressed regions for aroma genes while raising the deleterious burden [18]. In Chardonnay, one in seven genes is hemizygous due to structural variants, which accrue as recessive heterozygotes in clonally propagated grapevine lineages despite strong purifying selection [50]. Wild introgressions in cultivated sunflower mostly reduced yield and quality [19]. In clonally propagated crops, copying an introgressed segment without recombination (as in 12.6.4) could shelter linked deleterious variants. Screening existing wild introgression in cultivated gene pools has been proposed to guide crop adaptation and breeding [58]. Haplotype-resolved genomes paired with experimental crosses and recombination mapping could help clarify how much introgressed load is masked in heterozygotes and whether breeding can unlink it from useful alleles.

### 12.10.4 How much introgressed DNA is adaptive, and how much is merely tolerated?

Genome-wide reviews suggest that adaptive introgression may be common, although introgressed variation between many species is selected against throughout much of the genome [41]. The Tibetan EPAS1 haplotype remained selectively neutral for a long time before positive selection occurred [38]. This implies that a segment now at high frequency may have been merely tolerated for much of its history. In Heliconius butterflies, introgressed loci are underrepresented in low-recombination and gene-rich regions, yet an inversion that traps a colour-pattern switch locus is inferred to have been transferred between lineages by introgression [62]. In humans, Racimo and colleagues noted ongoing challenges in inferring positive selection on archaic fragments [37]; in crops, detecting adaptive introgression faces methodological hurdles [58], and plant studies rarely measure phenotype and fitness [20]. Pairing demographic null models with time-series genomes and direct fitness assays could help resolve what fraction of retained introgressed DNA is adaptive rather than merely tolerated.

### 12.10.5 Where and how fast is deleterious introgression purged?

In humans, both Denisovan and Neanderthal ancestries are depleted near genes, on chromosome X and near testis-expressed genes [28]. Model-based human analyses attributed purging mainly to many weakly deleterious alleles from smaller Neanderthal populations [32] or to higher Neanderthal mutational load without invoking epistasis [33]. By contrast, Petr and colleagues found no long-term genome-wide removal of Neanderthal DNA over the last 55,000 years once African–non-African gene flow was accounted for, reporting strongest selection in regulatory regions [34]. Mathematical models and whole-genome simulations predict that purging is most rapid in early post-admixture generations and depends on aggregate recombination [36], while methods estimating selection strength and timing have been applied in Mimulus guttatus [35]. Pairing such timing-aware methods with ancient time-series genomes across taxa could help settle where and how fast deleterious introgression is purged.

### 12.10.6 How can incomplete lineage sorting be separated from introgression in rapid radiations?

A sensitivity analysis of the D statistic was consistent with incomplete lineage sorting being the main confounding factor in gene-flow detection, by diluting the signal [42]. In Lake Malawi cichlids, sequencing 134 individuals across 73 species revealed only 0.1–0.25% average interspecific divergence and 82% shared heterozygosity, leaving no single species tree adequate [59]. Pervasive autosomal introgression in the Anopheles gambiae complex made the whole-genome consensus phylogeny differ from the historical branching order most often located on the X chromosome [61], and gene flow obscured ancient relationships across large genomic swathes in 20 Heliconius assemblies [62]. In ten wild diploid strawberries, low-recombination regions had reduced incomplete lineage sorting and introgression and concentrated species-tree signal [63], while complementary phylogenomic tests detected widespread ancient and recent introgression across 155 Drosophila genomes [60]. Integrating recombination-stratified phylogenomics with haplotype-level coalescent models could help resolve branching order from gene flow in rapid radiations.

## Figures

![Figure 12.1](../figures/ch12/published/calfee2021_fig2.png)

**Figure 12.1.** Distribution of mexicana ancestry by elevation. (A) Genome-wide ancestry estimates (NGSAdmix) for reference maize, mexicana and parviglumis individuals, grouped by sampling location. (B) Genome-wide mexicana ancestry for sympatric maize (triangles) and mexicana (circles) individuals (n = 305) along an elevational gradient, coloured by sampling location; lines show the best linear fit for each subspecies. Reproduced unchanged from Calfee E, Gates D, Lorant A, Perkins MT, Coop G, Ross-Ibarra J (2021) Selective sorting of ancestral introgression in maize and teosinte along an elevational cline. *PLoS Genetics* 17:e1009810, Figure 2. https://doi.org/10.1371/journal.pgen.1009810. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 12.2](../figures/ch12/fig12_2_d_statistic.png)

**Figure 12.2.** (a) Expected D = (ABBA − BABA)/(ABBA + BABA) from a coalescent simulation of one lineage from each of P1, P2, P3 and an outgroup, tree ((P1,P2),P3),O with splits at 0.5, 1.0 and 3.0 (units of 2N generations), when a fraction f of P2 lineages is traced to P3 at time 0.1 or 0.4. Site patterns are proportional to the lengths of the internal branches shared by P2 and P3 (ABBA) or P1 and P3 (BABA), summed over 50,000 loci. Without gene flow D is close to zero; small deviations are sampling noise. (b) What raises D besides introgression. Made with [`scripts/ch12_introgression_figures.py`](../scripts/ch12_introgression_figures.py), seed 20261126.

![Figure 12.3](../figures/ch12/fig12_3_abba_baba_fd.png)

**Figure 12.3.** (a) Four-taxon tree ((P1, P2), P3), O and the discordant site patterns ABBA and BABA. Orange marks the derived allele. D = (nABBA − nBABA) / (nABBA + nBABA) [4, 5]. (b) Genome-wide D tests an excess of shared derived alleles. In small windows, D variance rises where diversity is low, whereas fd divides the numerator S of D by a denominator that tracks the same diversity: fd = S(P1, P2, P3, O) / S(P1, PD, PD, O), where PD is P2 or P3, whichever has the higher derived-allele frequency [17]. Made with [`scripts/fig12_3_abba_baba_fd.py`](../scripts/fig12_3_abba_baba_fd.py).

![Figure 12.4](../figures/ch12/fig12_4_recombination_barrier.png)

**Figure 12.4.** (a) Schematic curve: retained ancestry from the minor parent rises with local recombination rate. The curve is illustrative and is not fitted to a published table; the direction follows swordtail hybrid populations and Heliconius genomes [7, 62]. (b) Linked-selection interpretation: foreign alleles that remain linked to deleterious alleles are removed where recombination is low, and more ancestry is retained where recombination is high [7, 62]. Made with [`scripts/fig12_4_recombination_barrier.py`](../scripts/fig12_4_recombination_barrier.py).

## References

1. Mallet J (2007) Hybrid speciation. *Nature* 446:279-283. https://doi.org/10.1038/nature05706
2. Abbott R, Albach D, Ansell S, et al. (2013) Hybridization and speciation. *Journal of Evolutionary Biology* 26:229-246. https://doi.org/10.1111/j.1420-9101.2012.02599.x
3. Harrison RG, Larson EL (2014) Hybridization, Introgression, and the Nature of Species Boundaries. *Journal of Heredity*. https://doi.org/10.1093/jhered/esu033
4. Green RE, Krause J, Briggs AW, et al. (2010) A Draft Sequence of the Neandertal Genome. *Science* 328:710-722. https://doi.org/10.1126/science.1188021
5. Durand EY, Patterson N, Reich D, et al. (2011) Testing for Ancient Admixture between Closely Related Populations. *Molecular Biology and Evolution* 28:2239-2252. https://doi.org/10.1093/molbev/msr048
6. Patterson N, Moorjani P, Luo Y, et al. (2012) Ancient Admixture in Human History. *Genetics* 192:1065-1093. https://doi.org/10.1534/genetics.112.145037
7. Schumer M, Xu C, Powell DL, et al. (2018) Natural selection interacts with recombination to shape the evolution of hybrid genomes. *Science* 360:656-660. https://doi.org/10.1126/science.aar3684
8. Kim BY, Huber CD, Lohmueller KE (2018) Deleterious variation shapes the genomic landscape of introgression. *PLOS Genetics* 14:e1007741. https://doi.org/10.1371/journal.pgen.1007741
9. Calfee E, Gates D, Lorant A, et al. (2021) Selective sorting of ancestral introgression in maize and teosinte along an elevational cline. *PLOS Genetics* 17:e1009810. https://doi.org/10.1371/journal.pgen.1009810
10. Schumer M, Rosenthal GG, Andolfatto P (2014) HOW COMMON IS HOMOPLOID HYBRID SPECIATION? *Evolution* 68:1553-1560. https://doi.org/10.1111/evo.12399
11. Huerta-Sánchez E, Jin X, Asan, et al. (2014) Altitude adaptation in Tibetans caused by introgression of Denisovan-like DNA. *Nature* 512:194-197. https://doi.org/10.1038/nature13408
12. The Heliconius Genome Consortium (2012) Butterfly genome reveals promiscuous exchange of mimicry adaptations among species. *Nature* 487:94-98. https://doi.org/10.1038/nature11041
13. Hedrick PW (2013) Adaptive introgression in animals: examples and comparison to new mutation and standing variation as sources of adaptive variation. *Molecular Ecology* 22:4606-4618. https://doi.org/10.1111/mec.12415
14. Edelman NB, Mallet J (2021) Prevalence and Adaptive Impact of Introgression. *Annual Review of Genetics* 55:265-283. https://doi.org/10.1146/annurev-genet-021821-020805
15. Rieseberg LH, Raymond O, Rosenthal DM, et al. (2003) Major Ecological Transitions in Wild Sunflowers Facilitated by Hybridization. *Science* 301:1211-1216. https://doi.org/10.1126/science.1086949
16. Elgvin TO, Trier CN, Tørresen OK, et al. (2017) The genomic mosaicism of hybrid speciation. *Science Advances* 3:e1602996. https://doi.org/10.1126/sciadv.1602996
17. Martin SH, Davey JW, Jiggins CD (2015) Evaluating the Use of ABBA–BABA Statistics to Locate Introgressed Loci. *Molecular Biology and Evolution* 32:244-257. https://doi.org/10.1093/molbev/msu269
18. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
19. Huang K, Jahani M, Gouzy J, et al. (2023) The genomics of linkage drag in inbred lines of sunflower. *Proceedings of the National Academy of Sciences* 120:e2205783119. https://doi.org/10.1073/pnas.2205783119
20. Suarez-Gonzalez A, Lexer C, Cronk QCB (2018) Adaptive introgression: a plant perspective. *Biology Letters* 14:20170688. https://doi.org/10.1098/rsbl.2017.0688
21. Hufford MB, Lubinksy P, Pyhäjärvi T, et al. (2013) The Genomic Signature of Crop-Wild Introgression in Maize. *PLoS Genetics* 9:e1003477. https://doi.org/10.1371/journal.pgen.1003477
22. Yang N, Wang Y, Liu X, et al. (2023) Two teosintes made modern maize. *Science* 382:eadg8940. https://doi.org/10.1126/science.adg8940
23. Wang L, Beissinger TM, Lorant A, et al. (2017) The interplay of demography and selection during maize domestication and expansion. *Genome Biology* 18:215. https://doi.org/10.1186/s13059-017-1346-4
24. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
25. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
[26] Sankararaman S, Mallick S, Dannemann M, et al. (2014) The genomic landscape of Neanderthal ancestry in present-day humans. *Nature* 507:354-357. https://doi.org/10.1038/nature12961
[27] Vernot B, Tucci S, Kelso J, et al. (2016) Excavating Neandertal and Denisovan DNA from the genomes of Melanesian individuals. *Science* 352:235-239. https://doi.org/10.1126/science.aad9416
[28] Sankararaman S, Mallick S, Patterson N, et al. (2016) The Combined Landscape of Denisovan and Neanderthal Ancestry in Present-Day Humans. *Current Biology* 26:1241-1247. https://doi.org/10.1016/j.cub.2016.03.037
[29] Browning SR, Browning BL, Zhou Y, et al. (2018) Analysis of Human Sequence Data Reveals Two Pulses of Archaic Denisovan Admixture. *Cell* 173:53-61.e9. https://doi.org/10.1016/j.cell.2018.02.031
[30] Chen L, Wolf AB, Fu W, et al. (2020) Identifying and Interpreting Apparent Neanderthal Ancestry in African Individuals. *Cell* 180:677-687.e16. https://doi.org/10.1016/j.cell.2020.01.012
[31] Iasi LNM, Chintalapati M, Skov L, et al. (2024) Neanderthal ancestry through time: Insights from genomes of ancient and present-day humans. *Science* 386. https://doi.org/10.1126/science.adq3010
[32] Juric I, Aeschbacher S, Coop G (2016) The Strength of Selection against Neanderthal Introgression. *PLOS Genetics* 12:e1006340. https://doi.org/10.1371/journal.pgen.1006340
[33] Harris K, Nielsen R (2016) The Genetic Cost of Neanderthal Introgression. *Genetics* 203:881-891. https://doi.org/10.1534/genetics.116.186890
[34] Petr M, Pääbo S, Kelso J, et al. (2019) Limits of long-term selection against Neandertal introgression. *Proceedings of the National Academy of Sciences* 116:1639-1644. https://doi.org/10.1073/pnas.1814338116
[35] Aeschbacher S, Selby JP, Willis JH, et al. (2017) Population-genomic inference of the strength and timing of selection against gene flow. *Proceedings of the National Academy of Sciences* 114:7061-7066. https://doi.org/10.1073/pnas.1616755114
[36] Veller C, Edelman NB, Muralidhar P, et al. (2023) Recombination and selection against introgressed DNA. *Evolution* 77:1131-1144. https://doi.org/10.1093/evolut/qpad021
[37] Racimo F, Sankararaman S, Nielsen R, et al. (2015) Evidence for archaic adaptive introgression in humans. *Nature Reviews Genetics* 16:359-371. https://doi.org/10.1038/nrg3936
[38] Zhang X, Witt KE, Bañuelos MM, et al. (2021) The history and evolution of the Denisovan- EPAS1 haplotype in Tibetans. *Proceedings of the National Academy of Sciences* 118. https://doi.org/10.1073/pnas.2020803118
[39] Mallet J, Besansky N, Hahn MW (2015) How reticulated are species? *BioEssays* 38:140-149. https://doi.org/10.1002/bies.201500149
[40] Taylor SA, Larson EL (2019) Insights from genomes into the evolutionary importance and prevalence of hybridization in nature. *Nature Ecology & Evolution* 3:170-177. https://doi.org/10.1038/s41559-018-0777-y
[41] Martin SH, Jiggins CD (2017) Interpreting the genomic landscape of introgression. *Current Opinion in Genetics & Development* 47:69-74. https://doi.org/10.1016/j.gde.2017.08.007
[42] Zheng Y, Janke A (2018) Gene flow analysis method, the D-statistic, is robust in a wide parameter space. *BMC Bioinformatics* 19. https://doi.org/10.1186/s12859-017-2002-4
[43] Lamichhaney S, Han F, Webster MT, et al. (2018) Rapid hybrid speciation in Darwin’s finches. *Science* 359:224-228. https://doi.org/10.1126/science.aao4593
[44] Barrera-Guzmán AO, Aleixo A, Shawkey MD, et al. (2017) Hybrid speciation leads to novel male secondary sexual ornamentation of an Amazonian bird. *Proceedings of the National Academy of Sciences* 115. https://doi.org/10.1073/pnas.1717319115
[45] Blischak PD, Barker MS, Gutenkunst RN (2021) Chromosome‐scale inference of hybrid speciation and admixture with convolutional neural networks. *Molecular Ecology Resources* 21:2676-2688. https://doi.org/10.1111/1755-0998.13355
[46] Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
[47] Schrider DR, Ayroles J, Matute DR, et al. (2018) Supervised machine learning reveals introgressed loci in the genomes of Drosophila simulans and D. sechellia. *PLOS Genetics* 14:e1007341. https://doi.org/10.1371/journal.pgen.1007341
[48] Gower G, Picazo PI, Fumagalli M, et al. (2021) Detecting adaptive introgression in human evolution using convolutional neural networks. *eLife* 10. https://doi.org/10.7554/elife.64669
[49] Mondal M, Bertranpetit J, Lao O (2019) Approximate Bayesian computation with deep learning supports a third archaic introgression in Asia and Oceania. *Nature Communications* 10. https://doi.org/10.1038/s41467-018-08089-7
[50] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[51] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
[52] Zhou Y, Zhang Z, Bao Z, et al. (2022) Graph pangenome captures missing heritability and empowers tomato breeding. *Nature* 606:527-534. https://doi.org/10.1038/s41586-022-04808-9
[53] Todesco M, Owens GL, Bercovich N, et al. (2020) Massive haplotypes underlie ecotypic differentiation in sunflowers. *Nature* 584:602-607. https://doi.org/10.1038/s41586-020-2467-6
[54] Jayakodi M, Padmarasu S, Haberer G, et al. (2020) The barley pan-genome reveals the hidden legacy of mutation breeding. *Nature* 588:284-289. https://doi.org/10.1038/s41586-020-2947-8
[55] Crow T, Ta J, Nojoomi S, et al. (2020) Gene regulatory effects of a large chromosomal inversion in highland maize. *PLOS Genetics* 16:e1009213. https://doi.org/10.1371/journal.pgen.1009213
[56] Barnes AC, Rodríguez-Zapata F, Juárez-Núñez KA, et al. (2022) An adaptive teosinte mexicana introgression modulates phosphatidylcholine levels and is associated with maize flowering time. *Proceedings of the National Academy of Sciences* 119. https://doi.org/10.1073/pnas.2100036119
[57] Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-27487-y
[58] Burgarella C, Barnaud A, Kane NA, et al. (2019) Adaptive Introgression: An Untapped Evolutionary Mechanism for Crop Adaptation. *Frontiers in Plant Science* 10. https://doi.org/10.3389/fpls.2019.00004
[59] Malinsky M, Svardal H, Tyers AM, et al. (2018) Whole-genome sequences of Malawi cichlids reveal multiple radiations interconnected by gene flow. *Nature Ecology & Evolution* 2:1940-1955. https://doi.org/10.1038/s41559-018-0717-x
[60] Suvorov A, Kim BY, Wang J, et al. (2022) Widespread introgression across a phylogeny of 155 Drosophila genomes. *Current Biology* 32:111-123.e5. https://doi.org/10.1016/j.cub.2021.10.052
[61] Fontaine MC, Pease JB, Steele A, et al. (2015) Extensive introgression in a malaria vector species complex revealed by phylogenomics. *Science* 347. https://doi.org/10.1126/science.1258524
[62] Edelman NB, Frandsen PB, Miyagi M, et al. (2019) Genomic architecture and introgression shape a butterfly radiation. *Science* 366:594-599. https://doi.org/10.1126/science.aaw2090
[63] Feng C, Wang J, Liston A, et al. (2023) Recombination Variation Shapes Phylogeny and Introgression in Wild Diploid Strawberries. *Molecular Biology and Evolution* 40. https://doi.org/10.1093/molbev/msad049
[64] Rieseberg LH, Van Fossen C, Desrochers AM (1995) Hybrid speciation accompanied by genomic reorganization in wild sunflowers. *Nature* 375:313-316. https://doi.org/10.1038/375313a0
[65] Arnold BJ, Lahner B, DaCosta JM, et al. (2016) Borrowed alleles and convergence in serpentine adaptation. *Proceedings of the National Academy of Sciences* 113:8320-8325. https://doi.org/10.1073/pnas.1600405113
[66] Suarez-Gonzalez A, Hefer CA, Christe C, et al. (2016) Genomic and functional approaches reveal a case of adaptive introgression from Populus balsamifera (balsam poplar) in P. trichocarpa (black cottonwood). *Molecular Ecology* 25:2427-2442. https://doi.org/10.1111/mec.13539
