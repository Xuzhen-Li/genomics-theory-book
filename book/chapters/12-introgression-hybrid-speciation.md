# Chapter 12. Introgression and hybrid speciation

**Status: Introgression Verified; homoploid hybrid speciation Partly verified.** Gene flow across species boundaries is widespread in genomic data. Selection removes much foreign ancestry, though specific introgressed alleles prove adaptive, as in Tibetan EPAS1, Heliconius mimicry genes and highland maize. Hybridization can also found new species. That path is clearest through allopolyploidy in plants; without a ploidy change, strong support holds in only a few cases, such as the wild sunflowers and the Italian sparrow.

Related notes in this repository: [introgression-hybrid-swarm](../../theories/introgression-hybrid-swarm/THEORY.md), [rieseberg-complementary-gene-hybrid-speciation](../../theories/rieseberg-complementary-gene-hybrid-speciation/THEORY.md), [hybrid-zone-dynamics](../../theories/hybrid-zone-dynamics/THEORY.md), [barton-hybrid-sink-barrier](../../theories/barton-hybrid-sink-barrier/THEORY.md), [bateson-dobzhansky-muller-incompatibilities](../../theories/bateson-dobzhansky-muller-incompatibilities/THEORY.md), [allopolyploidy-secondary-polyploidy](../../theories/allopolyploidy-secondary-polyploidy/THEORY.md).

## 12.1 Statement and history

### 12.1.1 Statement of the theory

Introgression moves alleles from one species or population into another through hybridization and repeated backcrossing. Hybridization pulls speciation in opposite directions: Abbott and colleagues outlined how gene flow can slow or reverse divergence, adaptive introgression can accelerate it, and allopolyploidy can create a species almost at once [2]. Harrison and Larson stressed that species boundaries are semipermeable, with gene exchange varying across the genome [3]. In Mallet’s framing, hybridization acts as an invasion of the genome. Foreign alleles enter a recipient population and undergo filtering by selection and recombination [87].

Reticulate phylogenies now appear across closely related insects, vertebrates, microbes and plants. In multicellular eukaryotes, hybridization and introgression among related species probably disrupt strictly tree-like phylogenies more often than lateral gene transfer, affecting deep branches as well as recent species at the tips [39]. Whole-genome studies document ancient hybridization in mammals, birds, fish, fungi and insects alongside a growing number of adaptive introgression cases. Demonstrating the adaptive function of foreign regions stays difficult [40]. As Payseur and Rieseberg reviewed, whether hybridization impedes or promotes speciation hangs on the balance between gene flow and reproductive isolation [86].

Homoploid hybrid speciation makes a stricter claim. A hybrid lineage must be reproductively isolated from both parents with no change in chromosome number, and hybridization itself must cause that isolation [10, 70]. Allopolyploidy can found a species in one or a few generations because chromosome doubling restores pairing. Homoploid lineages lack that immediate barrier and must build isolation from parental incompatibilities, chromosomal rearrangements or ecological novelty [70, 85].

### 12.1.2 History and key papers

Botanists long viewed hybridization, especially followed by chromosome doubling (allopolyploidy), as a major source of new plant species while dismissing it in animals. Mallet summarised genetic evidence that hybrid speciation without polyploidy is also more common than once thought in plants and animals [1]. Rieseberg reviewed experimental, theoretical and empirical studies of homoploid hybrid speciation and judged it feasible under stringent conditions, aided by rapid chromosomal evolution and a suitable hybrid habitat [70]. By 1997 he counted only eight rigorously documented natural plant examples [70].

Genome-wide tests for introgression began in human evolution. The draft Neanderthal genome shared more variants with present-day Eurasians than with sub-Saharan Africans, implying gene flow into the ancestors of non-Africans [4]. Green and colleagues defined D from counts of the discordant site patterns ABBA and BABA and estimated that 1–4% of present-day non-African genomes derives from Neanderthals [4].

For the ordered set (P1, P2, P3, O), D = (nABBA − nBABA) / (nABBA + nBABA). Under ABBA, P2 and P3 share the derived allele while P1 carries the ancestral state; under BABA, P1 and P3 share the derived allele (Figure 12.3) [4, 5]. Durand and colleagues derived the expectation of D, which compares the discordant ABBA and BABA gene trees on a four-taxon tree. The statistic ignores ancestral population sizes under random ancestral mating [5]. With population samples, allele frequencies replace single-chromosome counts. At site i,

C_ABBA(i) = (1 − p_i1) p_i2 p_i3 (1 − p_iO),
C_BABA(i) = p_i1 (1 − p_i2) p_i3 (1 − p_iO),

and D = Σ(C_ABBA − C_BABA) / Σ(C_ABBA + C_BABA) [5, 17].

Patterson and colleagues packaged D with related f statistics in ADMIXTOOLS, including f4 and the f4-ratio, which estimates an admixture proportion as a ratio of two f4 statistics under a specified phylogeny [6]. The four-population statistic is f4(P1, P2; P3, P4) = E[(p1 − p2)(p3 − p4)]. On a tree with no gene flow, f4 is zero for the configurations tested by D; gene flow makes it nonzero [6, 91]. Reich and colleagues applied related f statistics to reconstruct Indian population history [92]. Peter later showed how f statistics measure shared drift and map admixture tests onto phylogenetic branch lengths [91].

In 2014, Sankararaman and colleagues systematically inferred Neanderthal haplotypes across 1,004 present-day human genomes, reporting enrichment for keratin-filament genes in high-frequency regions and gene enrichment in regions depleted of Neanderthal ancestry, consistent with selection removing archaic DNA [26]. By 2015, Racimo and colleagues reviewed statistical methods for detecting archaic introgressed fragments in modern humans and testing them for positive selection, citing growing evidence for beneficial archaic variants that sped up adaptation [37]. Windowed D proved unreliable for locating individual loci. Martin, Davey and Jiggins showed why and proposed fd as a bounded local estimator of the admixture fraction [17]. Malinsky, Matschiner and Svardal later combined D, f4-ratio, fd, fdM and f-branch in Dsuite for genome-scale comparisons across many populations [69].

## 12.2 What the theory predicts

### 12.2.1 Asymmetric gene trees and the ABBA–BABA statistics

Without gene flow, incomplete lineage sorting produces ABBA and BABA at equal rates. Gene flow between P3 and P2 creates an excess of ABBA, pushing D > 0 (Figure 12.2) [5]. Under the multispecies coalescent, discordant gene trees arise whenever lineages fail to coalesce along the internal branch of the species tree, and both discordant topologies are equally likely when the ancestral population mates at random [123]. Patterson’s D tests that genome-wide asymmetry. Because neighbouring sites are linked, standard errors come from a block jackknife [5].

D does not estimate the admixture fraction. Green and colleagues therefore also proposed an f estimator comparing the observed numerator of D with the numerator expected if P2 were replaced by a second sample from P3 [4, 5]. Martin, Davey and Jiggins defined a dynamic version for windows,

fd = S(P1, P2, P3, O) / S(P1, PD, PD, O),

where S is the numerator of D and PD is whichever of P2 or P3 has the higher derived-allele frequency at that site [17]. Because the denominator matches the S statistic expected after complete homogenization of donor and recipient, fd estimates local introgression and is the preferred scan for introgressed loci (Figure 12.3) [17]. Small windows can still push fd outside [0, 1] when the denominator nears zero. Malinsky and colleagues resolved that instability with fdM, matching fd when derived-allele frequency in P2 is at least that in P1 and flipping the denominator sign otherwise. Centred on zero without introgression, fdM measures allele sharing between P3 and either P1 or P2 [69, 128]. Dsuite also computes f-branch, assigning correlated f4-ratio signals to specific branches of a phylogeny [69].

A Wright–Fisher simulation of ((P1, P2), P3), O reproduces this qualitative behaviour (Figure 12.5a). After a recent P1–P2 split, mean genome-wide D rises from 0.025 at f = 0 to 0.278 at f = 0.30, while fd rises from 0.009 to 0.187. After an older split, D rises from 0.052 to 0.591 and fd from 0.006 to 0.236 over the same range of f. Neither statistic equals f. Drift, incomplete lineage sorting and the donor–recipient frequency contrast all enter the calculation.

Four-taxon D does not identify the donor. Pease and Hahn therefore extended ABBA–BABA tests to five-taxon phylogenies, polarizing donor and recipient when several speciation events occur in close succession [90]. Hibbins and Hahn reviewed phylogenomic methods built on the multispecies coalescent, spanning the D statistic, phylogenetic networks and the genomic signals expected under different modes of introgression [68].

![Figure 12.7](../figures/ch12/fig12_7_introgression_abba_baba_gene_trees.png)

**Figure 12.7. Asymmetric gene trees and the ABBA–BABA (Patterson's D) test for introgression.** The four-taxon species tree is (((P1, P2), P3), O), with ancestral allele A and derived allele B; site patterns are written in the order P1, P2, P3, O. (a) With incomplete lineage sorting (ILS) alone, the two discordant gene trees ((P2, P3), P1), O (ABBA: P1 = A, P2 = B, P3 = B, O = A) and ((P1, P3), P2), O (BABA: P1 = B, P2 = A, P3 = B, O = A) are equally probable. The site counts are therefore symmetric, n(ABBA) ≈ n(BABA), and D ≈ 0. In the BABA tree the tips are drawn in the order P1, P3, P2, O, so the circles read B, B, A, A from left to right. (b) Introgression from P3 into P2 makes the ((P2, P3), P1), O genealogy more common than the ILS baseline, so ABBA sites exceed BABA sites and D = (n(ABBA) − n(BABA)) / (n(ABBA) + n(BABA)) > 0 [5]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [5].

### 12.2.2 Incomplete lineage sorting, ancestral structure and other confounds

Incomplete lineage sorting generates ABBA and BABA equally often, inflating the variance of D without creating a systematic excess [5, 123]. Ancestral population structure behaves differently. Slatkin and Pollack showed that persistent subdivision in an ancestral species unbalances the two discordant gene trees; under extreme subdivision, one discordant tree can outnumber the concordant tree [94]. Durand and colleagues likewise noted that D assumes randomly mating ancestral populations [5].

Eriksson and Manica built a spatially explicit model of modern humans and Neanderthals, showing that spatial structure can generate patterns of shared polymorphism similar to hybridization [67]. Using the doubly conditioned site-frequency spectrum, Yang and colleagues concluded that ancient structure in Africa was unlikely to explain excess Neanderthal similarity to non-Africans [93]. D alone cannot separate recent admixture from ancestral structure. Theunert and Slatkin showed that the unconditional frequency spectrum and linkage-disequilibrium decay help distinguish the two models [95]. A three-genome maximum-likelihood analysis by Lohse and Frantz under an isolation-with-migration model likewise confirmed Neanderthal admixture into Eurasians [96].

In the same simulation framework, persistent ancestral structure with migration rate 0.001 and no recent gene flow between P2 and P3 raised mean D to 0.806 and mean fd to 0.659 (Figure 12.5d). Random mating without gene flow left D at 0.019 and fd at 0.010. Recent gene flow with f = 0.25 gave D = 0.252 and fd = 0.158. High D fits both scenarios. A local scan cannot decide between them alone.

### 12.2.3 Selection sorts introgressed ancestry

When foreign alleles are deleterious in a recipient background, selection depletes introgressed ancestry in low-recombination regions and near selected genes [7, 8]. Rare recombination keeps foreign variants linked to deleterious alleles, so retained ancestry rises where recombination is high (Figure 12.4) [7, 62]. Recombination also shortens ancestry tracts after a pulse of admixture. Tract length therefore records both time since admixture and local recombination rate [100, 101, 102]. Adaptive foreign alleles move the other way, rising to high frequency where they help, such as along an environmental gradient (Figure 12.1) [9]. How clines and hybrid zones act as barriers to gene flow is covered in [Chapter 12b](12b-clines-tension-zones-gene-flow-barriers.md).

A haploid simulation of a 0.25 donor pulse carrying six deleterious alleles of effect s = 0.04 shows this sorting directly (Figure 12.6). At generation 40, mean donor ancestry is 0.000 at map length R = 0.10 morgan, 0.029 at R = 0.40, 0.086 at R = 1.00 and 0.122 at R = 2.00. Mean donor tracts shorten faster under higher recombination. At generation 10, average tract length is 27.06 loci at R = 0.10 versus 4.07 loci at R = 2.00. Adding one donor allele with advantage 0.08 at R = 0.40 lifts that allele from 0.250 to 0.487 by generation 40, while background donor ancestry drops to 0.074 and a load-only control retains 0.029. Adaptive introgression can leave a high-frequency haplotype inside a genome whose average foreign ancestry has been purged.

### 12.2.4 Hybrid speciation

A homoploid hybrid species carries a mosaic of parental genomes, is reproductively isolated from both parents, and owes that isolation to hybridization [10]. Schumer, Rosenthal and Andolfatto required three kinds of evidence: reproductive isolation from the parents, genetic evidence of hybrid origin, and evidence that hybridization caused the isolation [10]. Earlier, Rieseberg had argued that chromosomal rearrangements and a novel hybrid habitat make this outcome more likely [70], while Gross and Rieseberg emphasised ecological selection and proposed explicit tests of the ecological component [82]. Models by Buerkle and colleagues showed that the likelihood of homoploid hybrid speciation depends on isolation strength and the hybrid habitat [83]. Consensus remains partial. Researchers still disagree on required parental genome proportions, isolation mechanisms and barrier strength, and Nieto Feliner and colleagues noted that homoploid hybrid speciation and adaptive introgression lie on a continuum [71].

Allopolyploidy follows a different route. Chromosome doubling after hybridization restores meiotic pairing and isolates the new lineage from its parents in one step [85].

![Figure 12.8](../figures/ch12/fig12_8_homoploid_hybrid_speciation_routes.png)

**Figure 12.8. Homoploid hybrid speciation: reproductive isolation without a change in chromosome number.** Hybridization between two diploid parental species, A (2n, blue) and B (2n, amber), produces F₁ and recombinant hybrid lineages with a mosaic genome at the same ploidy (2n), without chromosome doubling. Reproductive isolation from both parents can then arise by three routes. (a) Chromosomal or karyotypic isolation: rearranged chromosome segments sort into a new karyotype that is fertile when homozygous, while backcrosses to either parent show disrupted pairing and reduced fertility. (b) Ecological divergence: transgressive combinations of parental traits let the hybrid lineage colonize an extreme or novel habitat that neither parent occupies, as in the hybrid sunflowers of sand dunes, desert floors and salt marshes. (c) Spatial or geographic isolation: a physical barrier limits backcrossing to the parents and lets the hybrid population diverge on its own [10, 15, 70]. Allopolyploidy, in which chromosome doubling restores pairing and isolates the new lineage in one step, is a different route and is not shown. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [10, 15, 70].

## 12.3 Evidence for

### 12.3.1 Archaic introgression in humans

Sequencing the Denisovan genome uncovered a previously unknown archaic group that contributed 4–6% of the ancestry of present-day Melanesians [118]. A high-coverage Denisovan genome then allowed direct estimates of Denisovan diversity and admixture into present-day populations [117]. The Altai Neanderthal genome revealed multiple gene-flow events among Neanderthals, Denisovans and early modern humans [116]. Gene flow ran both ways. Kuhlwilm and colleagues found early modern human ancestry entering the ancestors of Altai Neanderthals about 100,000 years ago [119].

Tibetans carry an EPAS1 haplotype introduced from Denisovans or a related population, with a haplotype pattern making incomplete lineage sorting unlikely [11]. The candidate region spans 32.7 kb of EPAS1. Its five-SNP motif, AGGAA, matches the Denisovan haplotype and is common in the 40 Tibetans sequenced, absent from the 40 Han individuals in the same study, and nearly absent worldwide [11]. Originating from the East Asian-specific Denisovan admixture event, this Tibetan EPAS1 haplotype stayed selectively neutral for a long time before positive selection acted, possibly concurrent with permanent inhabitation of the Tibetan Plateau after the Last Glacial Maximum [38]. Reviewing haplotype and frequency statistics for adaptive introgression, Racimo, Marnetto and Huerta-Sánchez noted that introgression itself alters those statistics, so selection scans on introgressed regions need a null model incorporating the introgression history [112].

### 12.3.2 Mimicry in Heliconius

Three co-mimics, H. melpomene, H. timareta and H. elevatus, exchanged genes at the two regions controlling mimicry pattern [12]. Martin and colleagues found genome-wide evidence of speciation with gene flow among Heliconius species [129]. Pardo-Diaz and colleagues sequenced regions linked and unlinked to the red colour locus across H. melpomene, H. cydno, H. timareta and H. heurippa. A segment 70 kb downstream of the colour-pattern gene showed an almost perfect genotype-by-phenotype association, consistent with adaptive introgression of the red-pattern allele [77]. Across twenty Heliconius genome assemblies, extensive gene flow obscures ancient species relationships. Introgressed loci are underrepresented in low-recombination and gene-rich regions, fitting purging of foreign alleles linked to incompatibility loci [62]. Martin and colleagues confirmed that recombination-rate variation shapes barriers to introgression across butterfly genomes, as predicted when many loci contribute to isolation [98].

### 12.3.3 Animals generally

Comparing adaptive introgression with new mutation and standing variation in animals, Hedrick listed MHC genes, pesticide resistance in mice, black coat colour in wolves and beak traits in Darwin’s finches [13]. In North American gray wolves, Anderson and colleagues traced the melanistic K-locus mutation to past hybridization with domestic dogs; the allele rose to high frequency in forested habitats and carries a molecular signature of positive selection [108]. In snowshoe hares, brown winter coats trace to cis-regulatory variation at Agouti. Jones and colleagues linked the allele to black-tailed jackrabbit introgression, sweeping where winters bring little snow [107]. Between the malaria mosquitoes Anopheles gambiae and A. coluzzii, Norris and colleagues reported adaptive introgression of insecticide resistance coincident with wider use of insecticide-treated bed nets [109].

Edelman and Mallet concluded that introgression is an important source of variation for adaptation, especially when species expand their range or face shifting environments [14]. Seehausen argued that hybridization can fuel adaptive radiations [88]. In East African cichlids, Meier and colleagues found that hybridization between two divergent lineages supplied allelic variation, including at an opsin gene, that later sorted into the rapidly formed Lake Victoria Region species flock [121].

### 12.3.4 Selection against introgression

Schumer and colleagues mapped ancestry in 690 swordtails from three hybrid populations. In all three, minor-parent ancestry is higher in high-recombination regions with fewer selected sites, mirroring human–archaic admixture [7]. Simulations confirm that deleterious variation alone produces these correlations and that admixture can briefly lower the load of a small population [8]. From Neanderthal inbreeding and mutational fitness estimates, Harris and Nielsen inferred at least 40% lower average fitness in Neanderthals than in modern humans, predicting reduced Neanderthal ancestry near genes without invoking epistasis [33]. Moran and colleagues reviewed the genomic consequences of hybridization and the variables shaping selection on hybrids [99]. Cruickshank and Hahn reanalysed genomic islands of speciation and attributed many apparent islands to reduced diversity instead of reduced gene flow, meaning a local drop in introgression must be separated from a local drop in diversity [130].

### 12.3.5 Homoploid hybrid species

Linkage mapping revealed extensive genomic reorganization in the hybrid sunflower Helianthus anomalus relative to its parents H. annuus and H. petiolaris, combining parental structural differences with rearrangements tied to hybrid speciation [64]. Ungerer and colleagues estimated parental chromosomal block sizes in H. anomalus to test whether hybrid speciation is rapid [81]. Three extreme-habitat wild sunflowers are ancient hybrids. Synthetic crosses recreate most of their trait differences via complementary gene action using the same combinations of parental chromosome segments [15]. Those three species are H. anomalus on sand dunes, H. deserticola on the desert floor and H. paradoxus in salt marshes [15].

The Italian sparrow carries a mosaic parental genome. Novel divergence concentrates on the Z chromosome and in genes controlling traits that separate the species [16]. Genotyping 751 sparrows at 14 microsatellite loci, Hermansen and colleagues found that Passer italiae is admixed across its breeding range between the house sparrow and the Spanish sparrow, carrying mitochondrial and nuclear combinations that indicate barriers to gene flow [78]. Trier and colleagues documented mito-nuclear and sex-linked reproductive barriers between the Italian sparrow and its parent species [79]. Sequencing four island populations, Runemark and colleagues found that several hybrid genomic combinations have stabilized, while certain regions are invariably inherited from the same parent [80].

In Darwin’s finches, a cross-island migrant bred with a native species to found a self-perpetuating hybrid population reproductively isolated from both parents [43]. The immigrant was a Geospiza conirostris male from Española, more than 100 km from Daphne Major; the lineage bred endogamously from the second generation and established reproductive isolation in three generations [43]. Genome sequencing of Darwin’s finches had already uncovered extensive gene flow and a shared haplotype at the beak-shape locus ALX1 [120]. Genetic markers also support hybrid origin in the Amazonian golden-crowned manakin [44].

Mavárez and colleagues proposed that Heliconius heurippa is a hybrid species, recreating its intermediate wing pattern by crossing H. melpomene and H. cydno and showing in mate-preference trials that the heurippa phenotype isolates it from both parents [72]. Salazar and colleagues added genetic evidence that introgression of the H. melpomene red band into an H. cydno background produces the heurippa pattern and drives mate choice [73]. Melo and colleagues showed assortative mating among hybrids can yield hybrid speciation [74]. Brower proposed an alternative of red-pattern mutations in peripheral H. cydno populations followed by mimicry convergence [75]. Jiggins and colleagues treated hybrid trait speciation in Heliconius as a hypothesis still requiring both isolation and hybrid-origin criteria to hold together [76].

## 12.4 Evidence against, and difficulties

### 12.4.1 Hybrid speciation is rarely proven

Applying their three-part standard, Schumer, Rosenthal and Andolfatto concluded that although hybridization is common, strong evidence for its role in homoploid speciation is limited to a few cases [10]. Rieseberg’s 1997 count of eight rigorously documented plant examples already implied that the process is uncommon beside ordinary divergence and allopolyploidy [70]. Nieto Feliner and colleagues replied that overly stringent criteria can hide cases sitting between adaptive introgression and hybrid speciation [71], while Yakimowski and Rieseberg reviewed a century of work combining genetics and ecology in homoploid hybrids [84]. Hybridization itself is undisputed. The disagreement is how often strict criteria are met.

### 12.4.2 D is not a map of introgression

In small windows, low effective population size inflates D, so outliers cluster in regions of low diversity; fd locates introgressed loci far more reliably [17]. Martin, Davey and Jiggins defined fd = S(P1, P2, P3, O) / S(P1, PD, PD, O), where S is the numerator of D and PD is whichever of P2 or P3 has the higher derived-allele frequency at that site. Low diversity alone does not inflate fd (Figure 12.3) [17].

In the simulation of Figure 12.5b, gene flow with f = 0.25 yields mean windowed D of 0.343 in windows of 5 SNPs and 0.249 in windows of 80 SNPs, against 0.051 and 0.098 for fdM. Under no gene flow, the standard deviation of windowed D falls from 0.646 at 5 SNPs to 0.314 at 80 SNPs, while fdM drops from 0.209 to 0.086 (Figure 12.5c). In those null windows, the fraction with D > 0.5 is 0.295 at 5 SNPs and 0.074 at 80 SNPs, compared with 0.024 and 0.000 for fdM > 0.5. Windowed fd itself can blow up in tiny windows. At 5 SNPs, fd ranged from −42.667 to 2.639, whereas fdM stayed between −0.975 and 1.000.

Ancestral population structure also pushes D upward [5, 67, 94]. Sensitivity testing shows that D depends primarily on population size scaled by generations since divergence, so the authors advised applying it only with critical reservation where population sizes are large relative to branch lengths [42]. Reviewing how next-generation sequencing reshaped hybridization detection, Twyford and Ennos stressed that genomic scans still need explicit demographic null models [89].

### 12.4.3 Neutral or harmful introgression

Selection removes much introgressed ancestry [7]. Foreign segments can carry deleterious variants or reduce yield [18, 19]. Spatial patterns can also arise neutrally: Currat, Ruedi, Petit and Excoffier showed that invading populations acquire a large fraction of their genes from local residents, so a geographic pattern of introgression can record range expansion as well as adaptive exchange [127].

### 12.4.4 Separating introgression from shared ancestry

Shared haplotypes can result from incomplete lineage sorting. Separating the two requires haplotype length, sequence divergence or explicit models [11, 17]. Joly, McLenachan and Lockhart proposed a statistical test asking whether genetic distances are smaller than expected under incomplete lineage sorting alone [124]. Degnan and Rosenberg reviewed gene-tree discordance under the multispecies coalescent, which defines the null model any introgression test must beat [123].

## 12.5 Status and reasoning

### 12.5.1 Status label and its reasons

**Introgression: verified. Homoploid hybrid speciation: partly verified.** Multiple independent methods detect interspecific gene flow across many clades [4, 12, 14]. Functional and environmental data likewise back adaptive introgression [9, 11]. Without polyploidy, hybrid speciation meets strict criteria in only a few systems [10, 15, 16].

### 12.5.2 What would change the verdict

Confirming homoploid hybrid speciation demands three findings together: mosaic parental ancestry, reproductive isolation from both parents, and evidence that hybridization caused that isolation [10]. Whole-genome reviews note several newly reported candidates, though determining their natural frequency remains difficult [40]. Avian studies add a pedigree-documented, reproductively isolated lineage in Darwin’s finches [43] alongside the golden-crowned manakin, with its unique golden-coloured display crown [44]. HyDe-CNN selects among candidate hybridization scenarios while allowing for linked loci, trained on coalescent simulations and applied to Heliconius butterflies [45]. More confirmed systems across diverse clades could upgrade homoploid hybrid speciation. Introgression would lose its Verified grade only if ancestral structure and incomplete lineage sorting explained gene-flow signals across taxa.

## 12.6 Plants, crops and grapevine

### 12.6.1 Plants

Suarez-Gonzalez, Lexer and Cronk argued that plant studies of adaptive introgression should pair four lines of evidence: introgression, selection, phenotype and fitness. The last two are rarely measured [20]. Field experiments in sunflowers meet that bar: Whitney, Randell and Rieseberg found that Helianthus annuus texanus, a stabilized hybrid with H. debilis, averaged 55% higher seed production than H. a. annuus across two common gardens, with herbivore-resistance traits shifted toward the more resistant H. debilis parent [110]. Measuring 10 traits across the hybrid range, the same authors found eight matching introgression of abiotic-tolerance traits from H. debilis into H. annuus [111]. In autotetraploid Arabidopsis arenosa on serpentine soils in the Austrian Alps, several alleles with selective-sweep signatures appear introgressed from A. lyrata [65]. In Populus trichocarpa, a telomeric region of chromosome 15 retains P. balsamifera ancestry carrying candidate local-adaptation genes including PRR5 and COMT1 [66].

Burgarella and colleagues noted that most crops still exchange alleles with wild relatives despite reduced genetic variability, arguing that screening existing wild introgression in cultivated gene pools may uncover diversity useful for environmental adaptation [58]. Soltis and Soltis reviewed both homoploid hybrid speciation and allopolyploidy in plants [85].

### 12.6.2 Maize

Across 189 individuals from nine sympatric maize–mexicana populations, Hufford and colleagues found bidirectional introgression except near cross-incompatibility and domestication loci, alongside signs of adaptive mexicana alleles in highland maize [21]. Calfee and colleagues showed that most mexicana ancestry entered more than 1,000 generations ago, is depleted in low-recombination regions and near domestication genes, and increases with elevation (Figure 12.1) [9]. Yang and colleagues traced modern maize to admixture between ancient maize and mexicana in the highlands of Mexico roughly 4,000 years after domestication began [22]. Mexicana introgression also trims deleterious allele burden in highland maize [23].

The 13 Mb highland mexicana inversion Inv4m alters photosynthesis and chloroplast-physiology expression [55]. Separately, the introgressed phospholipase gene HPC1 modulates phosphatidylcholine levels and confers an adaptive effect partly through earlier flowering [56].

### 12.6.3 Sunflower

Wild introgressions in cultivated sunflower often carry a cost. They brought more than 3,000 new genes and lowered coding-sequence load, yet mostly reduced yield and quality, with introgressions from more distant species more often harmful [19].

### 12.6.4 Grapevine

Myles and colleagues detected introgression from local wild grapes as cultivated grapes moved into Europe [24]. Zhou and colleagues placed the wild–cultivated divergence around 22,000 years ago. Effective population size in the cultivated lineage then declined [125]. Resequencing 472 Vitis accessions across 48 of 60 extant Vitis species, Liang and colleagues detected a recent expansion and contraction of effective population size in domesticated grapevines, with a distinct demographic history in pan-Black Sea cultivars [126]. From 3,525 accessions, Dong and colleagues inferred concurrent domestication about 11,000 years ago in Western Asia and the Caucasus, with Western Asian domesticates introgressing with ancient wild western ecotypes as they dispersed into Europe [25]. TreeMix placed migration edges from the western wild ecotype Syl-W into a population ancestral to European wine-grape groups (weight 0.114) and into the western European wine group (weight 0.292) [25].

Xiao and colleagues found continuous gene flow from European wild grapes into wine grapes over the past ~2,000 years; introgressed regions were enriched for aroma genes yet raised the deleterious burden [18]. Clonal propagation freezes those tracts in place. Once present in a widely planted cultivar, an introgressed segment is copied without recombination for as long as the cultivar is grown. Domestication counts remain disputed: an analysis of 204 Vitis vinifera genomes supported a single domestication in Western Asia, followed by numerous and pervasive introgressions from European wild populations [57]. Structural variants also accrue as recessive heterozygotes in clonally propagated grapevine lineages despite strong purifying selection [50].

## 12.7 How to test it with public data

### 12.7.1 Data

At least three ingroup whole genomes and one outgroup are required. Examples include maize, mexicana and parviglumis with Tripsacum, or cultivated, European wild and Asian wild grapes with another Vitis species [9, 18].

### 12.7.2 Tools

Core tests run in ADMIXTOOLS for D and f statistics [6] and in Dsuite for D, f4-ratio, fd, fdM and f-branch [69]. DFOIL handles five-taxon polarization [90], HyDe tests for hybrid origin [122], and TreeMix fits population splits with mixture edges [97]. Local-ancestry models of the kind reviewed by Gravel track tract lengths [102]. Null expectations come from msprime simulations.

### 12.7.3 Analysis

(1) Compute genome-wide D with block jackknife standard errors [5]. (2) Locate introgressed regions using fd, fdM or local ancestry instead of windowed D [17, 69]. (3) Test whether introgressed ancestry tracks recombination rate and gene density [7, 9]. (4) For candidate adaptive introgression, require high recipient frequency, long haplotypes and an environmental or phenotypic link [20]. (5) Compare D against an ancestral-structure model and haplotype lengths, because D alone cannot separate recent admixture from persistent structure [67, 95].

[`scripts/ch12_introgression_figures.py`](../scripts/ch12_introgression_figures.py) simulates D under incomplete lineage sorting and gene flow (Figure 12.2). [`scripts/fig12_3_abba_baba_fd.py`](../scripts/fig12_3_abba_baba_fd.py) draws the ABBA–BABA patterns and the fd denominator (Figure 12.3). [`scripts/fig12_4_recombination_barrier.py`](../scripts/fig12_4_recombination_barrier.py) draws the recombination barrier (Figure 12.4). [`scripts/fig12_5_d_versus_fd.py`](../scripts/fig12_5_d_versus_fd.py) simulates windowed D, fd and fdM (Figure 12.5), and [`scripts/fig12_6_purging_tracts.py`](../scripts/fig12_6_purging_tracts.py) simulates post-admixture purging and tract-length decay (Figure 12.6).

### 12.7.4 What would break the theory

Introgression would be refuted if D dropped to zero across every putative gene-flow case once ancestral structure and rate variation were modelled. Hybrid speciation fails if candidate hybrids lack reproductive isolation from their parents.

## 12.8 Recent discoveries, 2015–2026

### 12.8.1 Maps of archaic introgression in present-day humans

In 2014, a Neanderthal haplotype map across 1,004 present-day humans reported keratin-filament gene enrichment at high frequency, disease-risk alleles and an approximately fivefold drop in Neanderthal ancestry on the X chromosome [26]. Surveying archaic sequences worldwide including 35 Melanesian Islands individuals, Vernot and colleagues detected Neanderthal DNA in every non-African genome surveyed, with significant Denisovan ancestry restricted to Melanesians, pointing to multiple Neanderthal admixture events and one Denisovan pulse [27]. Across 257 high-coverage genomes from 120 populations including 20 Oceanians, Sankararaman and colleagues found larger average Denisovan than Neanderthal tracts in Oceanians (p = 0.00004), implying more recent Denisovan admixture, alongside higher South Asian Denisovan ancestry than models predicted (p = 0.0013) [28]. Both ancestries were depleted near genes, on chromosome X and near testis-expressed genes (p = 1.2 × 10⁻⁷ to 3.2 × 10⁻⁷ for Denisovan; 2.2 × 10⁻³ to 2.9 × 10⁻³ for Neanderthal). Reduced male fertility may follow mixtures of human groups diverged >500,000 years [28].

Scanning 5,639 Eurasian and Oceanian genomes without an archaic reference, Browning and colleagues found Denisovan ancestry across East Asia, South Asia and Papuans split into two components differing in similarity to the Altai Denisovan, indicating at least two admixture events [29]. Applying IBDmix without a modern reference panel to 2,504 diverse individuals uncovered more Neanderthal ancestry in Africans than earlier work suggested, explained mainly by back-migration from ancestral Europeans combined with early human gene flow into Neanderthals [30]. Across more than 300 genomes spanning the past 50,000 years, Iasi and colleagues attributed most Neanderthal gene flow to one shared extended period 50,500–43,500 years ago, followed rapidly by most positive and negative selection [31]. Newer callers bypass archaic references altogether. Skov and colleagues detected archaic introgression with an unadmixed outgroup and no archaic reference genome [114], while Steinrücken and colleagues built a model-based detector to examine Neanderthal ancestry on the X chromosome [115].

Dannemann, Andrés and Kelso linked introgressed Neanderthal- and Denisovan-like haplotypes to adaptive variation in human Toll-like receptors [103]. Gittelman and colleagues catalogued 126 high-frequency archaic haplotypes as candidate adaptive introgressions, enriched for immune loci including OAS1/2/3, TLR1/6/10 and TNFAIP3 [104]. Quach and colleagues showed adaptation and Neanderthal admixture both shaped human immunity [105]. Enard and Petrov likewise found that long, frequent Neanderthal tracts in modern humans are enriched for virus-interacting proteins [106].

### 12.8.2 Machine-learning detection of introgressed segments

Schrider and Kern reviewed supervised machine learning in computational population genomics, noting classifiers that beat competing tools while remaining underutilised [46]. To locate introgressed loci, Schrider and colleagues built FILET (Finding Introgressed Loci via Extra-Trees), combining two-population summary statistics for higher power and, in most cases, inferring donor and recipient direction [47]. Applied to outbred diploid Drosophila sechellia and D. simulans genomes, FILET confirmed appreciable recent introgression, some potentially adaptive, flowing primarily from D. simulans into D. sechellia [47]. For adaptive introgression, Gower and colleagues trained convolutional neural networks (CNNs) on simulated genotype matrices from donor, recipient and related non-introgressed populations without specifying an analytical allele-frequency model, separating adaptive introgression from neutrality and selective sweeps [48]. Their CNN reached 95% accuracy on simulated unphased genomes. Accuracy dipped only moderately under heterosis, and proof-of-concept scans on phased and unphased human datasets flagged adaptive introgression candidates [48].

HyDe-CNN handles linked loci in four-taxon tests (((P1, P2), P3), Out). Built by Blischak, Barker and Gutenkunst using CNNs on coalescent-simulated windowed pairwise nucleotide divergence (dXY) matrices, it accurately selected hybridization models across wide parameter space and was applied to Heliconius butterflies [45]. Pairing deep learning with Approximate Bayesian Computation, Mondal, Bertranpetit and Lao inferred Eurasian demographic history and found support for a third archaic introgression across all Asian and Oceanian populations, related to the Neanderthal–Denisova clade or an early offshoot of the Denisova lineage [49]. Outside machine learning, Setter and colleagues built VolcanoFinder to scan for the volcano-shaped diversity pattern around a selected introgressed allele [113].

### 12.8.3 Introgression and structural variants in crop and wild relatives

Assembling the heterozygous Chardonnay grapevine genome showed that one in seven genes is hemizygous because of structural variants (SVs), with wild–cultivated comparisons revealing strong purifying selection against SVs, especially inversions and translocations [50]. SVs still accrue as recessive heterozygotes in clonal grapevine lineages and mark wild–cultivated divergence outliers, including independent large, complex inversions at the sex-determination and berry-colour loci [50]. In wild sunflowers, resequencing 1,506 individuals across Helianthus annuus, H. petiolaris and H. argophyllus uncovered 37 non-recombining haplotype blocks (1–100 Mbp) frequently tied to SVs. Many appear introgressed from other, possibly extinct congeners and control major traits including a 77-day flowering difference in H. argophyllus [53]. In highland maize, nine-tissue transcriptomics showed that the 13 Mb inversion Inv4m from Zea mays ssp. mexicana strongly alters photosynthesis and chloroplast-physiology gene expression. Causal alleles inside Inv4m were not confidently identified [55]. A separate highland mexicana introgression at HPC1 carries a protein-impairing polymorphism that modulates phosphatidylcholine levels and has an adaptive effect partly via earlier flowering [56].

Pangenome studies in tomato and barley report structural variation without invoking introgression. In tomato, long-read sequencing of 100 diverse lines captured 238,490 SVs, revealed large-scale intermixing of diverse genotypes and showed that SVs modified fruit flavour, size and production [51]. A tomato graph pangenome from 838 genomes lifted average estimated heritability across 20,323 expression and metabolite traits from 0.33 to 0.41, a 24% increase [52]. In barley, chromosome-scale assemblies of 20 varieties and sequencing of 300 gene-bank accessions uncovered abundant large inversions, one probably the product of mutation breeding and another tightly linked to a locus tied to geographical range expansion [54].

## 12.9 Common mistakes

- Reading the value of D as the proportion of admixture.
- Using windowed D to locate introgressed genes [17].
- Trusting high fd in a small window when its denominator approaches zero; fdM is the bounded alternative [69].
- Treating D > 0 as proof of recent gene flow without modelling ancestral structure [67, 95].
- Calling any hybrid lineage a hybrid species without evidence that hybridization caused reproductive isolation [10].
- Assuming high-frequency introgressed alleles are adaptive without a null model incorporating demography and selection against introgression [8].
- Treating a genomic island of high differentiation as a gene-flow barrier without checking whether local diversity is simply lower [130].

## 12.10 Open questions

### 12.10.1 How often does introgression supply adaptive alleles compared with standing variation and new mutation [13, 14]?

Animal surveys document adaptive introgression beside new mutation and standing variation, spanning MHC genes, mouse pesticide resistance, wolf coat colour and finch beak traits [13]. Reviews treat introgression as a major source of adaptive alleles during range expansion or environmental shifts [14]. Still, its overall share stays uncertain. Proving adaptive function in introgressed regions remains hard [40], and plant studies rarely measure phenotype and fitness alongside ancestry and selection signals [20].

### 12.10.2 How many proposed homoploid hybrid species meet strict criteria [10]?

Strict criteria require a mosaic parental genome and reproductive isolation from both parents caused by hybridization; Schumer, Rosenthal and Andolfatto found strong support in only a few cases [10]. Wild sunflowers [15] and the Italian sparrow [16] lead the list. Recent avian studies add a pedigree-tracked Darwin’s finch lineage [43] and the golden-crowned manakin [44]. Heliconius heurippa stays contested: laboratory crosses and mate-choice tests back a hybrid origin for its wing pattern [72, 73], whereas a review argued that red-pattern mutations and mimicry convergence explain the same phenotype [75]. Whole-genome reviews note several newly reported candidates, yet determining their natural frequency remains difficult [40]. Tools such as HyDe-CNN choose among candidate hybridization scenarios while allowing for linked loci, trained on coalescent simulations and applied to Heliconius butterflies [45].

### 12.10.3 In clonal crops such as grapevine, how much introgressed load is hidden in heterozygotes, and can breeding separate it from useful wild alleles [18]?

In wine grapes, continuous gene flow from European wild grapes over the past ~2,000 years enriched introgressed regions for aroma genes while raising the deleterious burden [18]. In Chardonnay, one in seven genes is hemizygous due to structural variants, which accrue as recessive heterozygotes in clonal lineages despite strong purifying selection [50]. Cultivated sunflower shows the wider cost: wild introgressions mostly reduced yield and quality [19]. Clonal copying complicates breeding. Replicating an introgressed segment without recombination (as in 12.6.4) can shelter linked deleterious alleles, though screening existing wild introgression in cultivated gene pools has been proposed to guide crop adaptation [58].

### 12.10.4 How much introgressed DNA is adaptive, and how much is merely tolerated?

Genome-wide reviews suggest adaptive introgression may be common even though selection opposes foreign variation throughout much of the genome [41]. Timing complicates that balance. The Tibetan EPAS1 haplotype stayed selectively neutral for a long time before positive selection acted [38], implying that a high-frequency tract today may have been merely tolerated for much of its history. In Heliconius butterflies, foreign loci are underrepresented in low-recombination and gene-rich regions, yet an inversion trapping a colour-pattern switch locus appears to have moved between lineages by introgression [62]. Detection hurdles persist across taxa: Racimo and colleagues noted ongoing difficulty in inferring positive selection on human archaic fragments [37], crop studies face methodological hurdles [58], and plant studies rarely measure phenotype and fitness [20].

### 12.10.5 Where and how fast is deleterious introgression purged?

In humans, Denisovan and Neanderthal ancestries are both depleted near genes, on chromosome X and near testis-expressed genes [28]. Model-based human analyses attributed purging mainly to many weakly deleterious alleles from smaller Neanderthal populations [32] or to higher Neanderthal mutational load without invoking epistasis [33]. Ancient genomes complicate the timeline. Once African–non-African gene flow is accounted for, Petr and colleagues found no long-term genome-wide removal of Neanderthal DNA over the last 55,000 years, reporting strongest selection in regulatory regions [34]. Mathematical models and whole-genome simulations predict that purging runs fastest in early post-admixture generations and depends on aggregate recombination [36], while methods estimating selection strength and timing have been applied in Mimulus guttatus [35].

### 12.10.6 How can incomplete lineage sorting be separated from introgression in rapid radiations?

Sensitivity analyses point to incomplete lineage sorting as the main confounding factor in D-statistic tests, diluting true gene-flow signals [42]. Rapid radiations push single species trees past their limit. In Lake Malawi cichlids, sequencing 134 individuals across 73 species revealed just 0.1–0.25% average interspecific divergence and 82% shared heterozygosity, leaving no single species tree adequate [59]. In the Anopheles gambiae complex, pervasive autosomal introgression made the whole-genome consensus phylogeny differ from the historical branching order preserved mainly on the X chromosome [61], and gene flow obscured ancient relationships across large genomic swathes in 20 Heliconius assemblies [62]. In ten wild diploid strawberries, low-recombination regions showed reduced incomplete lineage sorting and introgression and concentrated species-tree signal [63], while complementary phylogenomic tests detected widespread ancient and recent introgression across 155 Drosophila genomes [60].

## Figures

![Figure 12.1](../figures/ch12/published/calfee2021_fig2.png)

**Figure 12.1.** Distribution of mexicana ancestry by elevation. (A) Genome-wide ancestry estimates (NGSAdmix) for reference maize, mexicana and parviglumis individuals, grouped by sampling location. (B) Genome-wide mexicana ancestry for sympatric maize (triangles) and mexicana (circles) individuals (n = 305) along an elevational gradient, coloured by sampling location; lines show the best linear fit for each subspecies. Reproduced unchanged from Calfee E, Gates D, Lorant A, Perkins MT, Coop G, Ross-Ibarra J (2021) Selective sorting of ancestral introgression in maize and teosinte along an elevational cline. *PLoS Genetics* 17:e1009810, Figure 2. https://doi.org/10.1371/journal.pgen.1009810. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 12.2](../figures/ch12/fig12_2_d_statistic.png)

**Figure 12.2.** (a) Expected D = (ABBA − BABA)/(ABBA + BABA) from a coalescent simulation of one lineage from each of P1, P2, P3 and an outgroup, tree ((P1,P2),P3),O with splits at 0.5, 1.0 and 3.0 (units of 2N generations), when a fraction f of P2 lineages is traced to P3 at time 0.1 or 0.4. Site patterns are proportional to the lengths of the internal branches shared by P2 and P3 (ABBA) or P1 and P3 (BABA), summed over 50,000 loci. Without gene flow D is close to zero; small deviations are sampling noise. (b) What raises D besides introgression. Made with [`scripts/ch12_introgression_figures.py`](../scripts/ch12_introgression_figures.py), seed 20261126.

![Figure 12.3](../figures/ch12/fig12_3_abba_baba_fd.png)

**Figure 12.3.** (a) Four-taxon tree ((P1, P2), P3), O and the discordant site patterns ABBA and BABA. Orange marks the derived allele. D = (nABBA − nBABA) / (nABBA + nBABA) [4, 5]. (b) Genome-wide D tests an excess of shared derived alleles. In small windows, D variance rises where diversity is low, whereas fd divides the numerator S of D by a denominator that tracks the same diversity: fd = S(P1, P2, P3, O) / S(P1, PD, PD, O), where PD is P2 or P3, whichever has the higher derived-allele frequency [17]. Made with [`scripts/fig12_3_abba_baba_fd.py`](../scripts/fig12_3_abba_baba_fd.py).

![Figure 12.4](../figures/ch12/fig12_4_recombination_barrier.png)

**Figure 12.4.** (a) Schematic curve: retained ancestry from the minor parent rises with local recombination rate. The curve is illustrative and is not fitted to a published table; the direction follows swordtail hybrid populations and Heliconius genomes [7, 62]. (b) Linked-selection interpretation: foreign alleles that remain linked to deleterious alleles are removed where recombination is low, and more ancestry is retained where recombination is high [7, 62]. Made with [`scripts/fig12_4_recombination_barrier.py`](../scripts/fig12_4_recombination_barrier.py).

![Figure 12.5](../figures/ch12/fig12_5_d_versus_fd.png)

**Figure 12.5.** Windowed D, fd and fdM in a Wright–Fisher simulation of ((P1, P2), P3), O, seed 20261126. (a) Mean genome-wide D and fd over 20 replicates against the fraction f of P2 haplotypes replaced by P3. After a recent P1–P2 split, D rises from 0.025 at f = 0 to 0.278 at f = 0.30, and fd rises from 0.009 to 0.187. After an older split, D rises from 0.052 to 0.591 and fd from 0.006 to 0.236. Neither statistic equals f. (b) After gene flow with f = 0.25, mean windowed D is 0.343 in windows of 5 SNPs and 0.249 in windows of 80 SNPs, whereas mean windowed fdM is 0.051 and 0.098. (c) Under no gene flow, the standard deviation of windowed D falls from 0.646 at 5 SNPs to 0.314 at 80 SNPs, and the standard deviation of fdM falls from 0.209 to 0.086. (d) Mean D and fd are 0.019 and 0.010 under random mating with no gene flow, 0.806 and 0.659 under persistent ancestral structure with no recent gene flow, and 0.252 and 0.158 after recent gene flow with f = 0.25. Made with [`scripts/fig12_5_d_versus_fd.py`](../scripts/fig12_5_d_versus_fd.py).

![Figure 12.6](../figures/ch12/fig12_6_purging_tracts.png)

**Figure 12.6.** Purging of introgressed ancestry after a pulse of donor ancestry at frequency 0.25, seed 20261126. Donor chromosomes carry six deleterious alleles with s = 0.04. (a) Mean donor ancestry through 40 generations at map lengths R = 0.10, 0.40, 1.00 and 2.00 morgans. At generation 40 the retained ancestry is 0.000, 0.029, 0.086 and 0.122. (b) Mean donor tract length. At generation 10 the mean lengths are 27.06, 10.65, 5.60 and 4.07 loci. (c) Donor ancestry at generation 40 against map length, under deleterious load alone and under an adaptive donor allele of advantage 0.08 plus the same load. Adaptive ancestry at generation 40 is 0.013, 0.082, 0.145 and 0.192. (d) At R = 0.40, the adaptive allele rises from 0.250 to 0.487 by generation 40, background donor ancestry falls to 0.074, and the load-only control retains 0.029. Made with [`scripts/fig12_6_purging_tracts.py`](../scripts/fig12_6_purging_tracts.py).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 12.9](../figures/external/phytop2025_fig6_ils_ih_plant_trees.jpg)

**Figure 12.9.** Phytop visualisation and recognition of incomplete lineage sorting and hybridization signals in species trees. Reproduced from Shang HY, Jia KH, Li NW, et al. (2025) Phytop: a tool for visualizing and recognizing signals of incomplete lineage sorting and hybridization using species trees output from ASTRAL. *Horticulture Research* 12:uhae330, Fig. 6. https://doi.org/10.1093/hr/uhae330. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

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
26. Sankararaman S, Mallick S, Dannemann M, et al. (2014) The genomic landscape of Neanderthal ancestry in present-day humans. *Nature* 507:354-357. https://doi.org/10.1038/nature12961
27. Vernot B, Tucci S, Kelso J, et al. (2016) Excavating Neandertal and Denisovan DNA from the genomes of Melanesian individuals. *Science* 352:235-239. https://doi.org/10.1126/science.aad9416
28. Sankararaman S, Mallick S, Patterson N, et al. (2016) The Combined Landscape of Denisovan and Neanderthal Ancestry in Present-Day Humans. *Current Biology* 26:1241-1247. https://doi.org/10.1016/j.cub.2016.03.037
29. Browning SR, Browning BL, Zhou Y, et al. (2018) Analysis of Human Sequence Data Reveals Two Pulses of Archaic Denisovan Admixture. *Cell* 173:53-61.e9. https://doi.org/10.1016/j.cell.2018.02.031
30. Chen L, Wolf AB, Fu W, et al. (2020) Identifying and Interpreting Apparent Neanderthal Ancestry in African Individuals. *Cell* 180:677-687.e16. https://doi.org/10.1016/j.cell.2020.01.012
31. Iasi LNM, Chintalapati M, Skov L, et al. (2024) Neanderthal ancestry through time: Insights from genomes of ancient and present-day humans. *Science* 386. https://doi.org/10.1126/science.adq3010
32. Juric I, Aeschbacher S, Coop G (2016) The Strength of Selection against Neanderthal Introgression. *PLOS Genetics* 12:e1006340. https://doi.org/10.1371/journal.pgen.1006340
33. Harris K, Nielsen R (2016) The Genetic Cost of Neanderthal Introgression. *Genetics* 203:881-891. https://doi.org/10.1534/genetics.116.186890
34. Petr M, Pääbo S, Kelso J, et al. (2019) Limits of long-term selection against Neandertal introgression. *Proceedings of the National Academy of Sciences* 116:1639-1644. https://doi.org/10.1073/pnas.1814338116
35. Aeschbacher S, Selby JP, Willis JH, et al. (2017) Population-genomic inference of the strength and timing of selection against gene flow. *Proceedings of the National Academy of Sciences* 114:7061-7066. https://doi.org/10.1073/pnas.1616755114
36. Veller C, Edelman NB, Muralidhar P, et al. (2023) Recombination and selection against introgressed DNA. *Evolution* 77:1131-1144. https://doi.org/10.1093/evolut/qpad021
37. Racimo F, Sankararaman S, Nielsen R, et al. (2015) Evidence for archaic adaptive introgression in humans. *Nature Reviews Genetics* 16:359-371. https://doi.org/10.1038/nrg3936
38. Zhang X, Witt KE, Bañuelos MM, et al. (2021) The history and evolution of the Denisovan- EPAS1 haplotype in Tibetans. *Proceedings of the National Academy of Sciences* 118. https://doi.org/10.1073/pnas.2020803118
39. Mallet J, Besansky N, Hahn MW (2015) How reticulated are species? *BioEssays* 38:140-149. https://doi.org/10.1002/bies.201500149
40. Taylor SA, Larson EL (2019) Insights from genomes into the evolutionary importance and prevalence of hybridization in nature. *Nature Ecology & Evolution* 3:170-177. https://doi.org/10.1038/s41559-018-0777-y
41. Martin SH, Jiggins CD (2017) Interpreting the genomic landscape of introgression. *Current Opinion in Genetics & Development* 47:69-74. https://doi.org/10.1016/j.gde.2017.08.007
42. Zheng Y, Janke A (2018) Gene flow analysis method, the D-statistic, is robust in a wide parameter space. *BMC Bioinformatics* 19. https://doi.org/10.1186/s12859-017-2002-4
43. Lamichhaney S, Han F, Webster MT, et al. (2018) Rapid hybrid speciation in Darwin’s finches. *Science* 359:224-228. https://doi.org/10.1126/science.aao4593
44. Barrera-Guzmán AO, Aleixo A, Shawkey MD, et al. (2017) Hybrid speciation leads to novel male secondary sexual ornamentation of an Amazonian bird. *Proceedings of the National Academy of Sciences* 115. https://doi.org/10.1073/pnas.1717319115
45. Blischak PD, Barker MS, Gutenkunst RN (2021) Chromosome‐scale inference of hybrid speciation and admixture with convolutional neural networks. *Molecular Ecology Resources* 21:2676-2688. https://doi.org/10.1111/1755-0998.13355
46. Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
47. Schrider DR, Ayroles J, Matute DR, et al. (2018) Supervised machine learning reveals introgressed loci in the genomes of Drosophila simulans and D. sechellia. *PLOS Genetics* 14:e1007341. https://doi.org/10.1371/journal.pgen.1007341
48. Gower G, Picazo PI, Fumagalli M, et al. (2021) Detecting adaptive introgression in human evolution using convolutional neural networks. *eLife* 10. https://doi.org/10.7554/elife.64669
49. Mondal M, Bertranpetit J, Lao O (2019) Approximate Bayesian computation with deep learning supports a third archaic introgression in Asia and Oceania. *Nature Communications* 10. https://doi.org/10.1038/s41467-018-08089-7
50. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
51. Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
52. Zhou Y, Zhang Z, Bao Z, et al. (2022) Graph pangenome captures missing heritability and empowers tomato breeding. *Nature* 606:527-534. https://doi.org/10.1038/s41586-022-04808-9
53. Todesco M, Owens GL, Bercovich N, et al. (2020) Massive haplotypes underlie ecotypic differentiation in sunflowers. *Nature* 584:602-607. https://doi.org/10.1038/s41586-020-2467-6
54. Jayakodi M, Padmarasu S, Haberer G, et al. (2020) The barley pan-genome reveals the hidden legacy of mutation breeding. *Nature* 588:284-289. https://doi.org/10.1038/s41586-020-2947-8
55. Crow T, Ta J, Nojoomi S, et al. (2020) Gene regulatory effects of a large chromosomal inversion in highland maize. *PLOS Genetics* 16:e1009213. https://doi.org/10.1371/journal.pgen.1009213
56. Barnes AC, Rodríguez-Zapata F, Juárez-Núñez KA, et al. (2022) An adaptive teosinte mexicana introgression modulates phosphatidylcholine levels and is associated with maize flowering time. *Proceedings of the National Academy of Sciences* 119. https://doi.org/10.1073/pnas.2100036119
57. Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12. https://doi.org/10.1038/s41467-021-27487-y
58. Burgarella C, Barnaud A, Kane NA, et al. (2019) Adaptive Introgression: An Untapped Evolutionary Mechanism for Crop Adaptation. *Frontiers in Plant Science* 10. https://doi.org/10.3389/fpls.2019.00004
59. Malinsky M, Svardal H, Tyers AM, et al. (2018) Whole-genome sequences of Malawi cichlids reveal multiple radiations interconnected by gene flow. *Nature Ecology & Evolution* 2:1940-1955. https://doi.org/10.1038/s41559-018-0717-x
60. Suvorov A, Kim BY, Wang J, et al. (2022) Widespread introgression across a phylogeny of 155 Drosophila genomes. *Current Biology* 32:111-123.e5. https://doi.org/10.1016/j.cub.2021.10.052
61. Fontaine MC, Pease JB, Steele A, et al. (2015) Extensive introgression in a malaria vector species complex revealed by phylogenomics. *Science* 347. https://doi.org/10.1126/science.1258524
62. Edelman NB, Frandsen PB, Miyagi M, et al. (2019) Genomic architecture and introgression shape a butterfly radiation. *Science* 366:594-599. https://doi.org/10.1126/science.aaw2090
63. Feng C, Wang J, Liston A, et al. (2023) Recombination Variation Shapes Phylogeny and Introgression in Wild Diploid Strawberries. *Molecular Biology and Evolution* 40. https://doi.org/10.1093/molbev/msad049
64. Rieseberg LH, Van Fossen C, Desrochers AM (1995) Hybrid speciation accompanied by genomic reorganization in wild sunflowers. *Nature* 375:313-316. https://doi.org/10.1038/375313a0
65. Arnold BJ, Lahner B, DaCosta JM, et al. (2016) Borrowed alleles and convergence in serpentine adaptation. *Proceedings of the National Academy of Sciences* 113:8320-8325. https://doi.org/10.1073/pnas.1600405113
66. Suarez-Gonzalez A, Hefer CA, Christe C, et al. (2016) Genomic and functional approaches reveal a case of adaptive introgression from Populus balsamifera (balsam poplar) in P. trichocarpa (black cottonwood). *Molecular Ecology* 25:2427-2442. https://doi.org/10.1111/mec.13539
67. Eriksson A, Manica A (2012) Effect of ancient population structure on the degree of polymorphism shared between modern human populations and ancient hominins. *Proceedings of the National Academy of Sciences* 109:13956-13960. https://doi.org/10.1073/pnas.1200567109
68. Hibbins MS, Hahn MW (2022) Phylogenomic approaches to detecting and characterizing introgression. *Genetics* 220:iyab173. https://doi.org/10.1093/genetics/iyab173
69. Malinsky M, Matschiner M, Svardal H (2021) Dsuite - Fast D-statistics and related admixture evidence from VCF files. *Molecular Ecology Resources* 21:584-595. https://doi.org/10.1111/1755-0998.13265
70. Rieseberg LH (1997) Hybrid Origins of Plant Species. *Annual Review of Ecology and Systematics* 28:359-389. https://doi.org/10.1146/annurev.ecolsys.28.1.359
71. Nieto Feliner G, Álvarez I, Fuertes-Aguilar J, et al. (2017) Is homoploid hybrid speciation that rare? An empiricist’s view. *Heredity* 118:513-516. https://doi.org/10.1038/hdy.2017.7
72. Mavárez J, Salazar CA, Bermingham E, et al. (2006) Speciation by hybridization in Heliconius butterflies. *Nature* 441:868-871. https://doi.org/10.1038/nature04738
73. Salazar C, Baxter SW, Pardo-Diaz C, et al. (2010) Genetic Evidence for Hybrid Trait Speciation in Heliconius Butterflies. *PLoS Genetics* 6:e1000930. https://doi.org/10.1371/journal.pgen.1000930
74. Melo MC, Salazar C, Jiggins CD, et al. (2009) Assortative mating preferences among hybrids offers a route to hybrid speciation. *Evolution* 63:1660-1665. https://doi.org/10.1111/j.1558-5646.2009.00633.x
75. Brower AVZ (2011) Hybrid speciation in Heliconius butterflies? A review and critique of the evidence. *Genetica* 139:589-609. https://doi.org/10.1007/s10709-010-9530-4
76. Jiggins CD, Salazar C, Linares M, et al. (2008) Hybrid trait speciation and Heliconius butterflies. *Philosophical Transactions of the Royal Society B* 363:3047-3054. https://doi.org/10.1098/rstb.2008.0065
77. Pardo-Diaz C, Salazar C, Baxter SW, et al. (2012) Adaptive Introgression across Species Boundaries in Heliconius Butterflies. *PLoS Genetics* 8:e1002752. https://doi.org/10.1371/journal.pgen.1002752
78. Hermansen JS, Sæther SA, Elgvin TO, et al. (2011) Hybrid speciation in sparrows I: phenotypic intermediacy, genetic admixture and barriers to gene flow. *Molecular Ecology* 20:3812-3822. https://doi.org/10.1111/j.1365-294X.2011.05183.x
79. Trier CN, Hermansen JS, Sætre GP, et al. (2014) Evidence for Mito-Nuclear and Sex-Linked Reproductive Barriers between the Hybrid Italian Sparrow and Its Parent Species. *PLoS Genetics* 10:e1004075. https://doi.org/10.1371/journal.pgen.1004075
80. Runemark A, Trier CN, Eroukhmanoff F, et al. (2018) Variation and constraints in hybrid genome formation. *Nature Ecology & Evolution* 2:549-556. https://doi.org/10.1038/s41559-017-0437-7
81. Ungerer MC, Baird SJE, Pan J, et al. (1998) Rapid hybrid speciation in wild sunflowers. *Proceedings of the National Academy of Sciences* 95:11757-11762. https://doi.org/10.1073/pnas.95.20.11757
82. Gross BL, Rieseberg LH (2005) The Ecological Genetics of Homoploid Hybrid Speciation. *Journal of Heredity* 96:241-252. https://doi.org/10.1093/jhered/esi026
83. Buerkle CA, Morris RJ, Asmussen MA, et al. (2000) The likelihood of homoploid hybrid speciation. *Heredity* 84:441-451. https://doi.org/10.1046/j.1365-2540.2000.00680.x
84. Yakimowski SB, Rieseberg LH (2014) The role of homoploid hybridization in evolution: A century of studies synthesizing genetics and ecology. *American Journal of Botany* 101:1247-1258. https://doi.org/10.3732/ajb.1400201
85. Soltis PS, Soltis DE (2009) The Role of Hybridization in Plant Speciation. *Annual Review of Plant Biology* 60:561-588. https://doi.org/10.1146/annurev.arplant.043008.092039
86. Payseur BA, Rieseberg LH (2016) A genomic perspective on hybridization and speciation. *Molecular Ecology* 25:2337-2360. https://doi.org/10.1111/mec.13557
87. Mallet J (2005) Hybridization as an invasion of the genome. *Trends in Ecology & Evolution* 20:229-237. https://doi.org/10.1016/j.tree.2005.02.010
88. Seehausen O (2004) Hybridization and adaptive radiation. *Trends in Ecology & Evolution* 19:198-207. https://doi.org/10.1016/j.tree.2004.01.003
89. Twyford AD, Ennos RA (2012) Next-generation hybridization and introgression. *Heredity* 108:179-189. https://doi.org/10.1038/hdy.2011.68
90. Pease JB, Hahn MW (2015) Detection and Polarization of Introgression in a Five-Taxon Phylogeny. *Systematic Biology* 64:651-662. https://doi.org/10.1093/sysbio/syv023
91. Peter BM (2016) Admixture, Population Structure, and F-Statistics. *Genetics* 202:1485-1501. https://doi.org/10.1534/genetics.115.183913
92. Reich D, Thangaraj K, Patterson N, et al. (2009) Reconstructing Indian population history. *Nature* 461:489-494. https://doi.org/10.1038/nature08365
93. Yang MA, Malaspinas AS, Durand EY, et al. (2012) Ancient Structure in Africa Unlikely to Explain Neanderthal and Non-African Genetic Similarity. *Molecular Biology and Evolution* 29:2987-2995. https://doi.org/10.1093/molbev/mss117
94. Slatkin M, Pollack JL (2008) Subdivision in an Ancestral Species Creates Asymmetry in Gene Trees. *Molecular Biology and Evolution* 25:2241-2246. https://doi.org/10.1093/molbev/msn172
95. Theunert C, Slatkin M (2017) Distinguishing Recent Admixture from Ancestral Population Structure. *Genome Biology and Evolution* 9:427-437. https://doi.org/10.1093/gbe/evx018
96. Lohse K, Frantz LAF (2014) Neandertal Admixture in Eurasia Confirmed by Maximum-Likelihood Analysis of Three Genomes. *Genetics* 196:1241-1251. https://doi.org/10.1534/genetics.114.162396
97. Pickrell JK, Pritchard JK (2012) Inference of Population Splits and Mixtures from Genome-Wide Allele Frequency Data. *PLoS Genetics* 8:e1002967. https://doi.org/10.1371/journal.pgen.1002967
98. Martin SH, Davey JW, Salazar C, et al. (2019) Recombination rate variation shapes barriers to introgression across butterfly genomes. *PLOS Biology* 17:e2006288. https://doi.org/10.1371/journal.pbio.2006288
99. Moran BM, Payne C, Langdon Q, et al. (2021) The genomic consequences of hybridization. *eLife* 10:e69016. https://doi.org/10.7554/eLife.69016
100. Liang M, Nielsen R (2014) The Lengths of Admixture Tracts. *Genetics* 197:953-967. https://doi.org/10.1534/genetics.114.162362
101. Pool JE, Nielsen R (2009) Inference of Historical Changes in Migration Rate From the Lengths of Migrant Tracts. *Genetics* 181:711-719. https://doi.org/10.1534/genetics.108.098095
102. Gravel S (2012) Population Genetics Models of Local Ancestry. *Genetics* 191:607-619. https://doi.org/10.1534/genetics.112.139808
103. Dannemann M, Andrés AM, Kelso J (2016) Introgression of Neandertal- and Denisovan-like Haplotypes Contributes to Adaptive Variation in Human Toll-like Receptors. *The American Journal of Human Genetics* 98:22-33. https://doi.org/10.1016/j.ajhg.2015.11.015
104. Gittelman RM, Schraiber JG, Vernot B, et al. (2016) Archaic Hominin Admixture Facilitated Adaptation to Out-of-Africa Environments. *Current Biology* 26:3375-3382. https://doi.org/10.1016/j.cub.2016.10.041
105. Quach H, Rotival M, Pothlichet J, et al. (2016) Genetic Adaptation and Neandertal Admixture Shaped the Immune System of Human Populations. *Cell* 167:643-656.e17. https://doi.org/10.1016/j.cell.2016.09.024
106. Enard D, Petrov DA (2018) Evidence that RNA Viruses Drove Adaptive Introgression between Neanderthals and Modern Humans. *Cell* 175:360-371.e13. https://doi.org/10.1016/j.cell.2018.08.034
107. Jones MR, Mills LS, Alves PC, et al. (2018) Adaptive introgression underlies polymorphic seasonal camouflage in snowshoe hares. *Science* 360:1355-1358. https://doi.org/10.1126/science.aar5273
108. Anderson TM, vonHoldt BM, Candille SI, et al. (2009) Molecular and Evolutionary History of Melanism in North American Gray Wolves. *Science* 323:1339-1343. https://doi.org/10.1126/science.1165448
109. Norris LC, Main BJ, Lee Y, et al. (2015) Adaptive introgression in an African malaria mosquito coincident with the increased usage of insecticide-treated bed nets. *Proceedings of the National Academy of Sciences* 112:815-820. https://doi.org/10.1073/pnas.1418892112
110. Whitney KD, Randell RA, Rieseberg LH (2006) Adaptive Introgression of Herbivore Resistance Traits in the Weedy Sunflower Helianthus annuus. *The American Naturalist* 167:794-807. https://doi.org/10.1086/504606
111. Whitney KD, Randell RA, Rieseberg LH (2010) Adaptive introgression of abiotic tolerance traits in the sunflower Helianthus annuus. *New Phytologist* 187:230-239. https://doi.org/10.1111/j.1469-8137.2010.03234.x
112. Racimo F, Marnetto D, Huerta-Sánchez E (2017) Signatures of Archaic Adaptive Introgression in Present-Day Human Populations. *Molecular Biology and Evolution* 34:296-317. https://doi.org/10.1093/molbev/msw216
113. Setter D, Mousset S, Cheng X, et al. (2020) VolcanoFinder: Genomic scans for adaptive introgression. *PLOS Genetics* 16:e1008867. https://doi.org/10.1371/journal.pgen.1008867
114. Skov L, Hui R, Shchur V, et al. (2018) Detecting archaic introgression using an unadmixed outgroup. *PLOS Genetics* 14:e1007641. https://doi.org/10.1371/journal.pgen.1007641
115. Steinrücken M, Spence JP, Kamm JA, et al. (2018) Model-based detection and analysis of introgressed Neanderthal ancestry in modern humans. *Molecular Ecology* 27:3873-3888. https://doi.org/10.1111/mec.14565
116. Prüfer K, Racimo F, Patterson N, et al. (2014) The complete genome sequence of a Neanderthal from the Altai Mountains. *Nature* 505:43-49. https://doi.org/10.1038/nature12886
117. Meyer M, Kircher M, Gansauge MT, et al. (2012) A High-Coverage Genome Sequence from an Archaic Denisovan Individual. *Science* 338:222-226. https://doi.org/10.1126/science.1224344
118. Reich D, Green RE, Kircher M, et al. (2010) Genetic history of an archaic hominin group from Denisova Cave in Siberia. *Nature* 468:1053-1060. https://doi.org/10.1038/nature09710
119. Kuhlwilm M, Gronau I, Hubisz MJ, et al. (2016) Ancient gene flow from early modern humans into Eastern Neanderthals. *Nature* 530:429-433. https://doi.org/10.1038/nature16544
120. Lamichhaney S, Berglund J, Almén MS, et al. (2015) Evolution of Darwin’s finches and their beaks revealed by genome sequencing. *Nature* 518:371-375. https://doi.org/10.1038/nature14181
121. Meier JI, Marques DA, Mwaiko S, et al. (2017) Ancient hybridization fuels rapid cichlid fish adaptive radiations. *Nature Communications* 8:14363. https://doi.org/10.1038/ncomms14363
122. Blischak PD, Chifman J, Wolfe AD, et al. (2018) HyDe: A Python Package for Genome-Scale Hybridization Detection. *Systematic Biology* 67:821-829. https://doi.org/10.1093/sysbio/syy023
123. Degnan JH, Rosenberg NA (2009) Gene tree discordance, phylogenetic inference and the multispecies coalescent. *Trends in Ecology & Evolution* 24:332-340. https://doi.org/10.1016/j.tree.2009.01.009
124. Joly S, McLenachan PA, Lockhart PJ (2009) A Statistical Approach for Distinguishing Hybridization and Incomplete Lineage Sorting. *The American Naturalist* 174:E54-E70. https://doi.org/10.1086/600082
125. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
126. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
127. Currat M, Ruedi M, Petit RJ, et al. (2008) The hidden side of invasions: massive introgression by local genes. *Evolution* 62:1908-1920. https://doi.org/10.1111/j.1558-5646.2008.00413.x
128. Malinsky M, Challis RJ, Tyers AM, et al. (2015) Genomic islands of speciation separate cichlid ecomorphs in an East African crater lake. *Science* 350:1493-1498. https://doi.org/10.1126/science.aac9927
129. Martin SH, Dasmahapatra KK, Nadeau NJ, et al. (2013) Genome-wide evidence for speciation with gene flow in Heliconius butterflies. *Genome Research* 23:1817-1828. https://doi.org/10.1101/gr.159426.113
130. Cruickshank TE, Hahn MW (2014) Reanalysis suggests that genomic islands of speciation are due to reduced diversity, not reduced gene flow. *Molecular Ecology* 23:3133-3157. https://doi.org/10.1111/mec.12796
