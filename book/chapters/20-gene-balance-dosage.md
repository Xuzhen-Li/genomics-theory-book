# Chapter 20. The gene balance (dosage) hypothesis

**Status: Dosage-balance effects and reciprocal retention of dosage-sensitive genes Verified; as a general rule for which duplicates are kept, Partly verified.** The gene balance hypothesis says that the products of many genes work in fixed proportions, in complexes, pathways and regulatory networks, so that changing the dose of some genes but not of their partners is harmful. It explains why changing one chromosome is worse than changing the whole genome, and it predicts that genes kept after whole-genome duplication are rarely kept after small-scale duplication, and the reverse. Both patterns are found in plants, animals, yeast and ciliates. Dosage compensation and the variable response of genes to dose limit how far the rule goes.

Related notes in this repository: [gene-balance-dosage](../../theories/gene-balance-dosage/THEORY.md), [fractionation-diploidization-after-wgd](../../theories/fractionation-diploidization-after-wgd/THEORY.md), [allopolyploidy-secondary-polyploidy](../../theories/allopolyploidy-secondary-polyploidy/THEORY.md), [ddc-subfunctionalization](../../theories/ddc-subfunctionalization/THEORY.md), [kondrashov-2002-purifying-both-paralogs](../../theories/kondrashov-2002-purifying-both-paralogs/THEORY.md).

## 20.1 Statement and history

### 20.1.1 Statement of the theory

Papp, Pál and Hurst named the balance hypothesis: an imbalance in the concentrations of subunits of a protein complex can be harmful. In yeast, both under- and overexpression of complex subunits lower fitness, and members of large gene families are rarely involved in complexes, as expected if single-gene duplication of a subunit creates imbalance [6]. Among 816 essential yeast genes, 37% of those whose heterozygous deletion reduced fitness by less than 5% were complex members, whereas more than 88% of genes with a fitness deficiency greater than 15% interacted with other proteins; of genes whose artificial overexpression was lethal, 47% encoded complex members, against 8% of genes whose overexpression had no clear fitness effect [6]. Interacting pairs were also co-expressed more often when dosage mattered: more than 80% of pairs with a mean heterozygous fitness deficiency greater than 15% were co-expressed, against only 20% of pairs with a deficiency less than 5% [6]. Freeling and Thomas argued that tetraploidies and balanced segmental duplications inject genes for subunits of complex machines and cascades, such as transcription factors, while most other duplicates are removed; the retained “functional modules” are by-products of purifying selection [7]. Later reviews joined these strands: gene balance links gene expression, quantitative traits, dosage compensation, aneuploid syndromes, copy number variants and the fate of duplicated genes [8, 9, 10]. Veitia analysed oligomer assembly and proposed that, for some initial concentrations and equilibrium constants, changing one subunit to 0.5× or 1.5× produces a less than proportional change in the finished oligomer, a buffer that can reduce dosage sensitivity [68]. Birchler and Veitia illustrated an unbuffered case with a regulatory trimer: in a heuristic assembly, halving the bridge subunit raised trimer yield to 200% of the balanced value, and raising that subunit to 1.5 times the balanced amount lowered yield to 67% (Figure 20.3) [8]. Veitia, Bottani and Birchler further proposed that complex formation can mask degradation signals, so that unassembled subunits present in excess are preferentially degraded and the imbalance is partly relieved [10]. In a 2015 review, Veitia and Potier noted that single-gene deletions, duplications and misregulation, as well as aneuploidy, can cause stoichiometric imbalances within macromolecular complexes and cellular networks and lead to their malfunction [57]. Such alterations can be responsible for inherited or somatic genetic disorders, including Mendelian diseases, aneuploid syndromes and cancer [57]. Cells can also counteract the transcriptomic and proteomic effects of gene dosage alterations through varied cellular responses [57].

### 20.1.2 History and key papers

The idea of genetic balance goes back to the early days of genetics: adding or removing single chromosomes (aneuploidy) affects the phenotype more than changing the number of whole genomes (ploidy) [1]. In *Datura stramonium*, Blakeslee recovered trisomics for each of the 12 chromosomes, and secondary trisomics carrying an isochromosome of one arm accentuated part of the corresponding primary-trisomic phenotype [1]. Birchler and Newton studied dosage series of chromosome arms that together span about one-third of the maize genome and found that specific proteins correlate mostly negatively with the dose of particular regions, with some positive correlations [2]. In maize and *Drosophila* aneuploid series, a common trans-acting response is an inverse dosage effect: monosomics raise unlinked target products toward about twofold, and the corresponding trisomics lower them toward about two-thirds of the diploid amount [9]. In a maize ploidy series from monoploid to tetraploid, by contrast, the transcript level per cell of most of 18 genes is proportional to gene dose, so that expression per genome is about equal [3]. Birchler and colleagues proposed that regulatory mechanisms evolved so that the stoichiometry of the parts of regulatory complexes affects target gene expression; because most dosage-dependent regulators act negatively, this can explain the up-regulation of genes in monosomics and dosage compensation of hemizygous sex chromosomes [4]. Veitia showed that haploinsufficiency of transcription factors often reflects altered stoichiometry and non-linear transcriptional synergy rather than lower expression as such [5]. Retracing a century of this work in 2022, Birchler and Veitia recalled that early experiments with the flowering plant *Datura stramonium* and the fruit fly *Drosophila melanogaster* revealed that adding an extra chromosome to a karyotype was much more detrimental than adding a whole set of chromosomes, a phenomenon recapitulated across eukaryotic species [56]. In a 2009 review, Edger and Pires placed the gene balance hypothesis alongside gain of function, subfunctionalization, increased gene dosage and functional buffering as theories addressing nuclear gene fate after whole-genome duplication and diploidization [58].

## 20.2 What the theory predicts

### 20.2.1 Aneuploidy versus ploidy

Changing part of the genome should alter expression more widely and harm more than changing the whole genome [1, 11]. The same imbalance should appear when one subunit of a complex is halved or raised while its partners stay fixed (Figure 20.3) [8, 68].

### 20.2.2 Reciprocal retention

Genes in complexes, signalling and transcription should be over-retained after whole-genome duplication and under-retained after small-scale duplication (Figure 20.2) [12, 13].

![Figure 20.5](../figures/ch20/fig20_5_dosage_balance_complex_stoichiometry.png)

**Figure 20.5. Gene balance and reciprocal retention: stoichiometric constraints on duplicate gene fate.** The three panels compare what happens to duplicates after whole-genome duplication (WGD) and after small-scale duplication (SSD) under the gene balance hypothesis [1, 6, 7]. (a) WGD doubles all subunits of a balanced 1:1:1 protein complex together, giving 2:2:2, so stoichiometry is preserved and the change is tolerated. If one duplicate subunit is later lost, for example one copy of B, the ratio becomes 2A : 1B : 2C, with excess unassembled A and C. This stoichiometric imbalance is deleterious, so purifying selection favours keeping all the co-duplicated subunits. (b) SSD duplicates only one subunit, for example A alone, giving 2A : 1B : 1C. The resulting unbalanced complex is deleterious, and the extra copy of A is quickly purged. (c) Dosage-insensitive genes, such as standalone monomer enzymes, have no stoichiometric constraint, so their duplicates are freely lost after WGD and freely retained after SSD. Dosage-sensitive subunits of complexes and signalling regulators are therefore preferentially retained after WGD but purged after SSD, whereas dosage-insensitive genes show the opposite pattern. This contrast is reciprocal retention [12, 13]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [1, 6, 7, 12, 13].

### 20.2.3 Copy number variation

Genes kept after whole-genome duplication should rarely vary in copy number in populations (Figure 20.4) [14].

### 20.2.4 Coordinated loss

Genes of one pathway or complex should be lost together after whole-genome duplication [15].

### 20.2.5 Coordinated response

Dosage-sensitive genes should respond to a change in ploidy in a coordinated way [16].

## 20.3 Evidence for

### 20.3.1 Aneuploidy in yeast and plants

Haploid yeast strains with extra copies of almost any chromosome share defects in cell cycle progression, increased glucose uptake and sensitivity to conditions that interfere with protein synthesis and folding, which reflect extra protein production and imbalance in protein composition [17]. Torres and colleagues recovered 13 of the 16 possible disomic haploid strains; yeast artificial chromosomes carrying human or mouse DNA did not delay the cell cycle or slow proliferation, so the shared growth defects track extra yeast gene products rather than extra DNA alone [17]. In 13 budding-yeast disomes, Sheltzer and colleagues found one or more forms of genomic instability in every strain, and chromosome loss of a human-DNA artificial chromosome rose 1.7- to 3.3-fold in 9 of the 13; five of five matched trisomes were more resistant to genotoxic damage than the isogenic disomes [69]. Oromendia, Dodgson and Amon then showed that aneuploid budding yeast are prone to aggregation of endogenous proteins and of hard-to-fold reporters, with the proteasome and Hsp90 compromised in many strains [70]. In budding yeast, quantitative proteomics in aneuploid strains showed that protein levels largely scale with chromosome copy number [66]. A second proteomic analysis of aneuploid budding yeast found that posttranslational mechanisms attenuate the expression of multi-protein complex subunits when their encoding genes are in excess [67]. In *Arabidopsis thaliana*, the five trisomies show a greater spread of expression changes than diploids, triploids and tetraploids; genes elsewhere in the genome range from no effect to reduced expression approaching the inverse of the imbalance, 2/3 [11].

### 20.3.2 Retention after whole-genome duplication

After the most recent whole-genome duplication in an *Arabidopsis* ancestor, 28.6% of genes in syntenic blocks kept a pair, one homeolog was preferentially (1.6×) targeted for loss over 85% of the genome, and islands of retention contain connected genes [18]. Modelling the three whole-genome duplications of *Arabidopsis* shows that they account for more than 90% of the increase in transcription factors, signal transducers and developmental genes in the last 350 million years [19]. In *Paramecium tetraurelia*, most of nearly 40,000 genes arose through at least three whole-genome duplications; genes of the same pathway or complex have common patterns of loss, and highly expressed genes are over-retained, which points to dosage constraints [15, 20].

### 20.3.3 Reciprocal retention

Each mode of duplication retains genes in a biased way, and genes retained after ancient tetraploidy are reciprocally related to genes retained after tandem duplication [12]. Restating retention by Gene Ontology category after the *Arabidopsis* tetraploidy, Freeling and Thomas reported transcription-factor activity at 156% above expectation and two classes of protein kinases at 153% above expectation, with DNA repair 29% below expectation [7]. Gene families most strongly reciprocally retained in angiosperms show stronger constraints on sequence and expression divergence, and regulatory and signalling families rank above those for multiprotein complexes [13]. In *Arabidopsis*, tomato and maize, retained duplicates from whole-genome duplication are more constrained than those from small-scale duplication, and duplicates with protein interactions are more constrained in both [21]. In *Arabidopsis*, 23% of block duplicates kept more than half of their interaction partners, against 6% of tandem duplicates, and 48% of tandem duplicates shared no partner, against 30% of block duplicates [21].

### 20.3.4 Human ohnologs

About 30% of human protein-coding genes are related through two whole-genome duplications; these ohnologs have rarely undergone later small-scale duplication, rarely vary in copy number, and 75% of previously reported candidate genes for Down syndrome are ohnologs with no other copy number change [14]. In tetrapod gene families, 6.7% of ancient ohnologs (449/6,742) later underwent small-scale duplication, against 10.1% of ancient non-ohnologs (1,109/10,976) [14]. Whole coding sequences of ohnologs lay inside a copy-number variant for 22.6% of ohnologs (1,648/7,294), against 29.3% of all protein-coding genes and 36.6% of genes duplicated by small-scale duplication (Figure 20.4) [14]. Over 60% of ohnologs (63.6%; 4,638/7,294) had neither later small-scale duplication nor copy-number variation, against 32.4% of non-ohnologs [14]. Dosage-sensitive genes are often associated with disease [22]. Rice and McLysaght found that genes covered only by pathogenic copy-number variants were developmental genes in 25.2% of cases, protein-complex members in 33.9% and ohnologs in 37.6%, against 14.3%, 23.4% and 26.9% for genes covered only by benign variants [40]. Ohnologs, which amount to about 20 to 35% of human genes, can be identified by synteny comparisons across six amniote vertebrates and six invertebrate outgroups [43], and they are significantly overrepresented in potentially pathogenic human copy-number variants compared with nonpathogenic sets [44].

### 20.3.5 Immediately after doubling

In synthetic autopolyploids of *A. thaliana*, putatively dosage-balance-sensitive gene groups show smaller and more coordinated responses to genome doubling than dosage-insensitive groups [16].

## 20.4 Evidence against, and difficulties

### 20.4.1 Dosage compensation

Aneuploidy is common in wild yeast isolates, which express many amplified genes at lower than expected levels; compensation acts at more than 30% of amplified genes, and the compensated genes show elevated rates of gene amplification [23]. In wild *Saccharomyces cerevisiae*, tolerance of chromosome amplification maps to the RNA-binding translational regulator Ssd1, which is defective in laboratory strain W303 and acts through mitochondrial physiology and mitigation of proteostasis stress [65]. Raising the background ploidy also weakens some costs: five of five yeast trisomes were more resistant to genotoxic damage than the matching disomes [69]. In Down syndrome, a substantial share of triplicated chromosome 21 genes is dosage-compensated in some tissues and not in others, so copy-number constraint is not uniform across tissues [14]. Buffering of this kind weakens the cost of imbalance assumed by the hypothesis.

### 20.4.2 Expression does not always follow dose

After genome doubling in *A. thaliana*, transcriptome size does not simply double, and individual gene responses are highly variable [16]. In the trisomies, transcription factors and their targets often change in discordant ways [11].

### 20.4.3 Other explanations for retention

Subfunctionalization and neofunctionalization also keep duplicates [24, 25], and dosage effects are one part of a pluralistic framework [26]. Paralogs that persist appear to be favoured from the start mainly by a protein dosage effect, which is a different dosage argument from balance [27].

### 20.4.4 Dosage constraints may not be permanent

Dosage constraints can delay loss, but the summed expression of two copies can drift until one copy contributes so little that its loss is no longer opposed [20].

## 20.5 Status and reasoning

### 20.5.1 Status label and its reasons

**Dosage-balance effects and reciprocal retention: verified. As a general rule for duplicate retention: partly verified.** Stronger effects of aneuploidy than of ploidy are seen in maize, yeast and *Arabidopsis* [2, 11, 17]. Reciprocal retention of regulatory and complex-forming genes is found in angiosperms, vertebrates and ciliates, with the expected constraints on divergence [13, 14, 15, 19]. But compensation buffers many dose changes [23], individual gene responses are variable [16], and other fates explain many retained duplicates [24].

### 20.5.2 What would change the verdict

The verified verdict would weaken if regulatory and complex-forming genes were retained equally after whole-genome and small-scale duplication, or if aneuploidy and ploidy changes produced similar effects on expression. In wild *Saccharomyces cerevisiae*, tolerance of chromosome amplification maps to Ssd1, which is defective in laboratory strain W303, and loss of *SSD1* recapitulates myriad aneuploidy signatures previously taken as eukaryotic responses [65]. In 20 flowering plants, a large set of genes, often involved in essential housekeeping functions, is convergently restored to single-copy status after genome-wide and smaller-scale duplication events [59]. The verdict could narrow if strong aneuploidy defects depended on sensitised laboratory strains, and the general-rule grade could rise if dosage balance were shown to govern retention across broad gene classes. Comparing retention of single-copy and regulatory gene classes across duplication modes could help clarify whether the verdict should change.

## 20.6 Plants, crops and grapevine

### 20.6.1 Subgenome dominance

In maize, after a tetraploidy 5-12 million years ago, gene loss has been uneven between the two subgenomes, and genes of the less fractionated subgenome are overexpressed; ongoing fractionation among inbreds adds to maize diversity [28]. In *Brassica rapa*, genes of the least fractionated subgenome (LF) are dominantly expressed over those of the two more fractionated subgenomes (MF1 and MF2), and dominantly expressed genes tend to resist fractionation (Figure 20.1) [29].

### 20.6.2 Retained functions

In *Arabidopsis*, signal transduction and transcription genes were preferentially retained after ancient polyploidy and DNA repair genes preferentially lost [30]. The gene balance hypothesis helps explain why polyploid crops keep particular gene sets [8, 12]. In 20 flowering plants, genes often involved in essential housekeeping functions are convergently restored to single-copy status after duplication [59]; in 37 angiosperms, an intermediate class overrepresented in regulatory genes is often retained for tens of millions of years after whole-genome duplication before appearing to become largely singletons [50].

### 20.6.3 Grapevine

The grapevine genome has not undergone a recent genome duplication, and its haploid content derives from three ancestral genomes, so the duplicates it keeps date from that old event [31]. The white berry somatic variant Tempranillo Blanco carries a catastrophic genome rearrangement with hemizygous deletion of 313 genes, including the functional copy of the MYB genes for berry skin anthocyanin; the rearranged chromosomes are not transmitted sexually [32].

### 20.6.4 Clonal crops

A clone can survive partial monosomy because it is propagated vegetatively, so clonal crops can carry dose changes that would be removed in sexual lineages [32]. These are natural tests of how plants tolerate imbalance.

## 20.7 How to test it with public data

### 20.7.1 Data

Tests draw on four kinds of public data: expression in aneuploid and ploidy series [11, 16], syntenic genes and duplication modes in plant genomes [18, 21], copy number variants in populations [14, 23] and subgenome-resolved expression in polyploids [28, 29].

### 20.7.2 Tools

The analyses use the synteny and duplication tools of Chapter 19, together with gene ontology enrichment for retained and lost classes [19, 30].

### 20.7.3 Analysis

(1) Rank gene families by retention after whole-genome versus small-scale duplication and test the ranking for regulatory and complex functions [13]. (2) Compare expression changes on and off the varied chromosome in aneuploids [11]. (3) Test whether genes kept after whole-genome duplication vary less in copy number in a resequenced population [14]. The script [`scripts/ch20_gene_balance_figures.py`](../scripts/ch20_gene_balance_figures.py) computes the expected retention of dosage-sensitive and neutral genes after the two kinds of duplication (Figure 20.2). The heuristic trimer yields are drawn by [`scripts/fig20_3_complex_assembly.py`](../scripts/fig20_3_complex_assembly.py) (Figure 20.3). Published copy-number frequencies of human ohnologs are drawn by [`scripts/fig20_4_ohnolog_cnv.py`](../scripts/fig20_4_ohnolog_cnv.py) (Figure 20.4).

### 20.7.4 What would break the theory

The hypothesis would be broken if regulatory and complex genes were retained equally after whole-genome and small-scale duplication, or if aneuploidy and ploidy changes had similar effects on expression.

## 20.8 Recent discoveries, 2015–2026

### 20.8.1 Inferring dosage sensitivity from human constraint data

In 2010, Huang and colleagues mapped 1,079 haplosufficient human genes repeatedly compromised by copy-number variation among 8,458 apparently healthy individuals and predicted haploinsufficiency probabilities for 12,443 genes [41]. In 60,706 human exomes from the Exome Aggregation Consortium (ExAC), Lek and colleagues identified 3,230 genes with near-complete depletion of predicted protein-truncating variants, 72% having no currently established human disease phenotype [35]. In 141,456 humans (125,748 exomes and 15,708 genomes) in the Genome Aggregation Database (gnomAD), Karczewski and colleagues identified 443,769 high-confidence predicted loss-of-function variants and classified human protein-coding genes along a spectrum of tolerance to inactivation [33]. From 60,706 human exomes, Cassa and colleagues estimated selection coefficients against heterozygous protein-truncating variants, finding the strongest selection enriched in embryonic lethal mouse knockouts, Mendelian disease-associated genes and regulators of transcription [37]. Widely used metrics are severely underpowered for the shortest ~25% of genes, and Zeng and colleagues developed GeneBayes, combining a population-genetics model with machine learning on gene features to infer the constraint metric s het [39]. Across 76,156 human genomes in gnomAD, Chen and colleagues constructed a genome-wide constraint map (Gnocchi), reporting stronger average constraint in protein-coding than in non-coding sequences and enrichment of constrained non-coding regions for known regulatory elements and complex-disease variants [38].

Fuller and colleagues clarified that population-genetic measures of intolerance to protein-truncating variants, including the widely adopted probability of being loss-of-function intolerant (pLI), reflect the strength of selection acting on heterozygotes rather than dominance or haploinsufficiency [36]. Direct copy-number evidence in humans comes from 59,898 ExAC exomes, where Ruderfer and colleagues characterised rare genic copy-number variants (<0.5% frequency; average 0.81 deleted and 1.75 duplicated genes per individual) and estimated an empirical intolerance index correlating moderately with single-nucleotide-variant constraint and independently with evolutionary conservation [42]. Rice and McLysaght showed that pathogenic human copy-number variants are significantly enriched for developmental genes and genes with greater evolutionary copy-number conservation across mammals, implicating dosage sensitivity of individual genes as a common cause of pathogenicity [40]. Harmonising and meta-analysing rare copy-number variants from nearly one million humans across 54 disorders, Collins and colleagues defined 163 dosage-sensitive segments and trained an ensemble machine-learning model predicting haploinsufficiency (pHaplo, deletion intolerance) and triplosensitivity (pTriplo, duplication intolerance) probabilities for all autosomal genes, identifying 2,987 haploinsufficient and 1,559 triplosensitive genes, including 648 that were uniquely triplosensitive [34].

### 20.8.2 Ancient duplications placed on the plant tree

In 2011, Jiao and colleagues analysed sequenced plant genomes and more than 12.6 million expressed-sequence-tag sequences, reporting gene duplications concentrated near 319 and 192 million years ago and implicating two ancestral whole-genome duplications shortly before the diversification of extant seed plants and extant angiosperms [54]. Reanalysing those phylogenomic data with an updated molecular dating algorithm, however, Ruprecht and colleagues found that the strong bimodality of the age distribution may result from technical and methodological issues, is not robust, and leaves little evidence from phylogenomic dating for two ancient ancestral plant whole-genome duplications [47]. In a 2018 review, Clark and Donoghue noted that although whole-genome duplication is characteristic of almost all fundamental land-plant lineages, event timings are loosely constrained, and showed that molecular-clock analyses of multigene datasets can improve timing estimates [49]. To account for gene-tree and reconciliation uncertainty alongside varying duplication and loss rates across the species tree, Zwaenepoel and Van de Peer developed a probabilistic reconciliation method based on amalgamated likelihood estimation and applied it to proposed ancient whole-genome duplications in land plants [48].

Sequencing vegetative transcriptomes of 1,124 species across Archaeplastida, the One Thousand Plant Transcriptomes Initiative reported that large gene-family expansions preceded the origins of green plants, land plants and vascular plants, whereas whole-genome duplications are inferred to have occurred repeatedly throughout the evolution of flowering plants and ferns [45]. In gymnosperms, where an earlier spruce genome analysis had failed to detect duplications, Li and colleagues analysed transcriptomes of 24 gymnosperms and 3 outgroups, presenting evidence for three ancient genome duplications, two in major conifer clades (Pinaceae and cupressophyte conifers) and one in *Welwitschia* (Gnetales) [46]. Within flowering plants, phylogenomic analyses of Compositae (Asteraceae) and related families by Barker and colleagues suggested that Compositae and Calyceraceae share a paleotetraploid ancestor and that all sampled Compositae except *Barnadesia* underwent a successive second genome duplication, making most Compositae descendants of a paleohexaploid [51]. Comparing 9,178 angiosperm core gene families across 37 flowering plant species, Li and colleagues observed, for most gene families, consistent gene duplicability (either primarily single-copy or multicopy) alongside an intermediate class overrepresented in regulatory genes that is often retained in duplicate for tens of millions of years after whole-genome duplication before appearing to return largely to singleton status, suggesting that these genes may be dosage-balance-sensitive [50].

## 20.9 Common mistakes

- Treating every retained duplicate as dosage-balanced; other fates are common [24, 26].
- Assuming that expression follows gene dose; responses vary widely [16, 23].
- Comparing retention without separating whole-genome from small-scale duplicates [19, 21].
- Confusing selection for more dosage of one gene with selection for balance among partners [6, 27].

## 20.10 Open questions

### 20.10.1 How much of the cost of imbalance is removed by dosage compensation, and does this differ between taxa?

In wild yeast isolates, dosage compensation acts at more than 30% of amplified genes, and compensated genes show elevated rates of gene amplification [23]. Tolerance of chromosome amplification in wild *Saccharomyces cerevisiae* maps to the RNA-binding translational regulator Ssd1 [65], and in budding yeast posttranslational mechanisms attenuate excess subunits of multi-protein complexes even though protein levels largely scale with copy number [67]. In synthetic *A. thaliana* autopolyploids, individual gene responses to genome doubling are highly variable [16]. Comparative transcriptomic and proteomic measurements across aneuploid and polyploid taxa would clarify how much cost compensation removes.

### 20.10.2 Why do regulatory families show stronger reciprocal retention than complex subunits?

Among strongly reciprocally retained angiosperm gene families, regulatory and signalling families rank above those for multiprotein complexes [13]. Across 9,178 angiosperm core gene families in 37 flowering plants, the intermediate class that is often retained in duplicate for tens of millions of years after whole-genome duplication before appearing to return largely to singleton status is likewise overrepresented in regulatory genes, whereas single-copy families are enriched in genome stability and organelle function [50]. Testing how stoichiometric constraints differ between multi-subunit complexes and transcriptional networks across duplication modes could help settle this.

### 20.10.3 What drives subgenome dominance, and is it caused by selection against loss of the dominant copy?

In maize, gene loss after tetraploidy has been uneven between the two subgenomes, and genes of the less fractionated subgenome are overexpressed [28]. In *Brassica rapa*, genes of the least fractionated subgenome are dominantly expressed over those of the two more fractionated subgenomes, and dominantly expressed genes tend to resist fractionation [29]. Comparing newly formed and older polyploids to separate initial expression asymmetry between subgenomes from subsequent gene loss could help clarify whether selection against losing the dominant copy drives biased fractionation.

### 20.10.4 How do vegetatively propagated crops tolerate large hemizygous regions?

The grapevine somatic variant Tempranillo Blanco survives a catastrophic genome rearrangement with a hemizygous deletion of 313 genes, including the functional copy of the MYB genes for berry skin anthocyanin, although the rearranged chromosomes are not transmitted sexually [32]. Because vegetative propagation bypasses meiosis, clonal crops can maintain partial monosomy that would be removed in sexual lineages [32]. Measuring allele-specific expression and fitness across hemizygous somatic rearrangements in clonal crops would clarify how much survival reflects dosage compensation rather than relaxed selection during vegetative growth.

### 20.10.5 Does dosage constrain regulatory evolution as it constrains coding evolution?

In angiosperms, gene families most strongly reciprocally retained show stronger constraints on both sequence and expression divergence [13], while in *A. thaliana* trisomies transcription factors and their targets often change in discordant ways [11]. A review of gene dosage imbalances notes that single-gene deletions, duplications and misregulation, as well as aneuploidy, can cause stoichiometric imbalances in macromolecular complexes and cellular networks [57]. In humans, a mutational constraint map from 76,156 genomes showed that constrained non-coding regions are enriched for known regulatory elements and that more constrained regulatory elements tend to regulate more constrained protein-coding genes [38]. Population-genetic measures of intolerance to protein-truncating variants reflect the strength of selection acting on heterozygotes and not dominance or haploinsufficiency [36]. Pairing non-coding constraint maps with copy-number data and experimental expression perturbations could help clarify whether constraint on regulatory regions reflects dosage sensitivity.

### 20.10.6 Is reciprocal retention a universal rule?

Reciprocal retention between ancient tetraploidy and tandem duplicates is documented in plants [12]. In *Paramecium tetraurelia*, genes of the same pathway or complex share loss patterns after whole-genome duplication [15]. In humans, ohnologs rarely undergo later small-scale duplication [14] and are significantly overrepresented in potentially pathogenic copy-number variants [44], and they amount to about 20 to 35% of human genes [43]. In 20 flowering plants, a large set of genes, often involved in essential housekeeping functions, is convergently restored to single-copy status after genome-wide and smaller-scale duplications [59]. In 37 angiosperms, an intermediate class overrepresented in regulatory genes is often retained for tens of millions of years after whole-genome duplication before appearing to become largely singletons [50]. The timings of plant duplications are loosely constrained [49]. Phylogenomic tests across wider eukaryotic lineages could help resolve how universal reciprocal retention is.

### 20.10.7 How does dosage explain which aneuploidies are tolerated?

Aneuploidy decreases cell proliferation in all normal cells analysed, yet is a hallmark of cancer and is frequently recovered after experimental evolution of microorganisms [61]. In haploid laboratory yeast, extra chromosomes cause defects in cell cycle progression and sensitivity to conditions interfering with protein synthesis and folding [17]. In budding yeast, some isogenic aneuploid strains outgrow euploids under suboptimal conditions [66], loss of function in *UBP6* improves growth in four aneuploid strains by attenuating proteome changes [63], increased protein turnover reduces reactive oxygen species and improves fitness in most aneuploid strains [67], and wild *Saccharomyces cerevisiae* isolates tolerate chromosome amplification via Ssd1 [65]. In 10,522 human cancer genomes, aneuploidy correlates with *TP53* mutation and shows cancer-specific arm-level patterns [64]. Separating dosage-sensitive loci from genetic modifiers and proteostasis capacity across systems would clarify which aneuploidies are tolerated.

## Figures

![Figure 20.1](../figures/ch20/published/cheng2012_fig3.png)

**Figure 20.1.** Gene densities and dominance of gene expression in the three subgenomes of B. rapa along the chromosomes of A. thaliana. The vertical grey lines are the separators of the 24 AK blocks. Red lines and crosses represent subgenome LF, while green and blue ones represent subgenomes MF1 and MF2, respectively. Gene densities are indicated above the lines and dominance of gene expression below. Gene densities were estimated by a window of 1,000 genes with a step of 1 gene moving through the reference genome A. thaliana. The ratio of syntenic genes in each of the three B. rapa subgenomes for each window was calculated and plotted. For the gene expression, we used a window of 60 genes with a step of 1 gene sliding through the 1,675 A. thaliana genes that have three retained syntenic orthologs in B. rapa. For each window, we counted the number of genes that have the highest expression among syntenic paralogs for each of the three subgenomes. The expression dominance was then plotted as crossed with the ratio of the highest expressed genes in each subgenome. Reproduced unchanged from Cheng F, Wu J, Fang L, et al. (2012) Biased gene fractionation and dominant gene expression among the subgenomes of *Brassica rapa*. *PLoS ONE* 7:e36442, Figure 3. https://doi.org/10.1371/journal.pone.0036442. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 20.2](../figures/ch20/fig20_2_reciprocal_retention.png)

**Figure 20.2.** (a) Expected share of duplicate pairs still duplicated over 40 million years. One copy is lost at a neutral rate of 0.1 per million years, scaled by the fixation probability of the loss relative to a neutral change. After a whole-genome duplication, losing one copy of a dosage-sensitive gene creates imbalance (s = 10⁻⁴ against the loss); after a small-scale duplication of such a gene the extra copy is the imbalance, so its loss is favoured with the same s; dosage-insensitive genes are neutral. Ne = 10⁴. (b) What the model shows. Made with [`scripts/ch20_gene_balance_figures.py`](../scripts/ch20_gene_balance_figures.py); the calculation is deterministic.

![Figure 20.3](../figures/ch20/fig20_3_complex_assembly.png)

**Figure 20.3.** Heuristic yield of a regulatory trimer when the dose of the bridge subunit changes. (a) Relative trimer yield at three published doses of subunit B: 1.5 gives 200% of the balanced yield, 3 gives 100%, and 4.5 gives 67% [8]. The dashed line marks the balanced yield. The values are the heuristic example in Birchler and Veitia (2010), not a fit to a measured assembly reaction. (b) What the heuristic shows. Made with [`scripts/fig20_3_complex_assembly.py`](../scripts/fig20_3_complex_assembly.py).

![Figure 20.4](../figures/ch20/fig20_4_ohnolog_cnv.png)

**Figure 20.4.** Copy-number variation of human protein-coding genes. (a) Share of genes whose whole coding sequence lies inside a copy-number variant: ohnologs 22.6% (1,648/7,294), all protein-coding genes 29.3% (6,136/20,907), and genes duplicated by small-scale duplication 36.6% (3,306/9,027) [14]. The dashed line marks the genome average. (b) What the comparison shows. Made with [`scripts/fig20_4_ohnolog_cnv.py`](../scripts/fig20_4_ohnolog_cnv.py).

## References

1. Birchler JA, Veitia RA (2007) The Gene Balance Hypothesis: From Classical Genetics to Modern Genomics. *The Plant Cell* 19:395-402. https://doi.org/10.1105/tpc.106.049338
2. Birchler JA, Newton KJ (1981) Modulation of protein levels in chromosomal dosage series of maize: the biochemical basis of aneuploid syndromes. *Genetics* 99:247-266. https://doi.org/10.1093/genetics/99.2.247
3. Guo M, Davis D, Birchler JA (1996) Dosage Effects on Gene Expression in a Maize Ploidy Series. *Genetics* 142:1349-1355. https://doi.org/10.1093/genetics/142.4.1349
4. Birchler JA, Bhadra U, Bhadra MP, et al. (2001) Dosage-Dependent Gene Regulation in Multicellular Eukaryotes: Implications for Dosage Compensation, Aneuploid Syndromes, and Quantitative Traits. *Developmental Biology* 234:275-288. https://doi.org/10.1006/dbio.2001.0262
5. Veitia RA (2002) Exploring the etiology of haploinsufficiency. *BioEssays* 24:175-184. https://doi.org/10.1002/bies.10023
6. Papp B, Pál C, Hurst LD (2003) Dosage sensitivity and the evolution of gene families in yeast. *Nature* 424:194-197. https://doi.org/10.1038/nature01771
7. Freeling M, Thomas BC (2006) Gene-balanced duplications, like tetraploidy, provide predictable drive to increase morphological complexity. *Genome Research* 16:805-814. https://doi.org/10.1101/gr.3681406
8. Birchler JA, Veitia RA (2010) The gene balance hypothesis: implications for gene regulation, quantitative traits and evolution. *New Phytologist* 186:54-62. https://doi.org/10.1111/j.1469-8137.2009.03087.x
9. Birchler JA, Veitia RA (2012) Gene balance hypothesis: Connecting issues of dosage sensitivity across biological disciplines. *Proceedings of the National Academy of Sciences* 109:14746-14753. https://doi.org/10.1073/pnas.1207726109
10. Veitia RA, Bottani S, Birchler JA (2008) Cellular reactions to gene dosage imbalance: genomic, transcriptomic and proteomic effects. *Trends in Genetics* 24:390-397. https://doi.org/10.1016/j.tig.2008.05.005
11. Hou J, Shi X, Chen C, et al. (2018) Global impacts of chromosomal imbalance on gene expression in Arabidopsis and other taxa. *Proceedings of the National Academy of Sciences* 115:E11321-E11330. https://doi.org/10.1073/pnas.1807796115
12. Freeling M (2009) Bias in Plant Gene Content Following Different Sorts of Duplication: Tandem, Whole-Genome, Segmental, or by Transposition. *Annual Review of Plant Biology* 60:433-453. https://doi.org/10.1146/annurev.arplant.043008.092122
13. Tasdighian S, Van Bel M, Li Z, et al. (2017) Reciprocally Retained Genes in the Angiosperm Lineage Show the Hallmarks of Dosage Balance Sensitivity. *The Plant Cell* 29:2766-2785. https://doi.org/10.1105/tpc.17.00313
14. Makino T, McLysaght A (2010) Ohnologs in the human genome are dosage balanced and frequently associated with disease. *Proceedings of the National Academy of Sciences* 107:9270-9274. https://doi.org/10.1073/pnas.0914697107
15. Aury JM, Jaillon O, Duret L, et al. (2006) Global trends of whole-genome duplications revealed by the ciliate Paramecium tetraurelia. *Nature* 444:171-178. https://doi.org/10.1038/nature05230
16. Song MJ, Potter BI, Doyle JJ, et al. (2020) Gene Balance Predicts Transcriptional Responses Immediately Following Ploidy Change in Arabidopsis thaliana. *The Plant Cell* 32:1434-1448. https://doi.org/10.1105/tpc.19.00832
17. Torres EM, Sokolsky T, Tucker CM, et al. (2007) Effects of Aneuploidy on Cellular Physiology and Cell Division in Haploid Yeast. *Science* 317:916-924. https://doi.org/10.1126/science.1142210
18. Thomas BC, Pedersen B, Freeling M (2006) Following tetraploidy in an Arabidopsis ancestor, genes were removed preferentially from one homeolog leaving clusters enriched in dose-sensitive genes. *Genome Research* 16:934-946. https://doi.org/10.1101/gr.4708406
19. Maere S, De Bodt S, Raes J, et al. (2005) Modeling gene and genome duplications in eukaryotes. *Proceedings of the National Academy of Sciences* 102:5454-5459. https://doi.org/10.1073/pnas.0501102102
20. Gout JF, Lynch M (2015) Maintenance and Loss of Duplicated Genes by Dosage Subfunctionalization. *Molecular Biology and Evolution* 32:2141-2148. https://doi.org/10.1093/molbev/msv095
21. Defoort J, Van de Peer Y, Carretero-Paulet L (2019) The evolution of gene duplicates in angiosperms and the impact of protein-protein interactions and the mechanism of duplication. *Genome Biology and Evolution* 11:2292-2305. https://doi.org/10.1093/gbe/evz156
22. Rice AM, McLysaght A (2017) Dosage-sensitive genes in evolution and disease. *BMC Biology* 15:78. https://doi.org/10.1186/s12915-017-0418-y
23. Hose J, Yong CM, Sardi M, et al. (2015) Dosage compensation can buffer copy-number variation in wild yeast. *eLife* 4:e05462. https://doi.org/10.7554/eLife.05462
24. Conant GC, Wolfe KH (2008) Turning a hobby into a job: How duplicated genes find new functions. *Nature Reviews Genetics* 9:938-950. https://doi.org/10.1038/nrg2482
25. MacCarthy T, Bergman A (2007) The limits of subfunctionalization. *BMC Evolutionary Biology* 7:213. https://doi.org/10.1186/1471-2148-7-213
26. Conant GC, Birchler JA, Pires JC (2014) Dosage, duplication, and diploidization: clarifying the interplay of multiple models for duplicate gene evolution over time. *Current Opinion in Plant Biology* 19:91-98. https://doi.org/10.1016/j.pbi.2014.05.008
27. Kondrashov FA, Rogozin IB, Wolf YI, et al. (2002) Selection in the evolution of gene duplications. *Genome Biology* 3:research0008.1. https://doi.org/10.1186/gb-2002-3-2-research0008
28. Schnable JC, Springer NM, Freeling M (2011) Differentiation of the maize subgenomes by genome dominance and both ancient and ongoing gene loss. *Proceedings of the National Academy of Sciences* 108:4069-4074. https://doi.org/10.1073/pnas.1101368108
29. Cheng F, Wu J, Fang L, et al. (2012) Biased Gene Fractionation and Dominant Gene Expression among the Subgenomes of Brassica rapa. *PLoS ONE* 7:e36442. https://doi.org/10.1371/journal.pone.0036442
30. Blanc G, Wolfe KH (2004) Functional divergence of duplicated genes formed by polyploidy during Arabidopsis evolution. *The Plant Cell* 16:1679-1691. https://doi.org/10.1105/tpc.021410
31. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
32. Carbonell-Bejerano P, Royo C, Torres-Pérez R, et al. (2017) Catastrophic Unbalanced Genome Rearrangements Cause Somatic Loss of Berry Color in Grapevine. *Plant Physiology* 175:786-801. https://doi.org/10.1104/pp.17.00715
[33] Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
[34] Collins RL, Glessner JT, Porcu E, et al. (2022) A cross-disorder dosage sensitivity map of the human genome. *Cell* 185:3041-3055.e25. https://doi.org/10.1016/j.cell.2022.06.036
[35] Exome Aggregation Consortium, Lek M, Karczewski KJ, et al. (2016) Analysis of protein-coding genetic variation in 60,706 humans. *Nature* 536:285-291. https://doi.org/10.1038/nature19057
[36] Fuller ZL, Berg JJ, Mostafavi H, et al. (2019) Measuring intolerance to mutation in human genetics. *Nature Genetics* 51:772-776. https://doi.org/10.1038/s41588-019-0383-1
[37] Cassa CA, Weghorn D, Balick DJ, et al. (2017) Estimating the selective effects of heterozygous protein-truncating variants from human exome data. *Nature Genetics* 49:806-810. https://doi.org/10.1038/ng.3831
[38] Chen S, Francioli LC, Goodrich JK, et al. (2024) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0
[39] Zeng T, Spence JP, Mostafavi H, et al. (2024) Bayesian estimation of gene constraint from an evolutionary model with gene features. *Nature Genetics* 56:1632-1643. https://doi.org/10.1038/s41588-024-01820-9
[40] Rice AM, McLysaght A (2017) Dosage sensitivity is a major determinant of human copy number variant pathogenicity. *Nature Communications* 8:14366. https://doi.org/10.1038/ncomms14366
[41] Huang N, Lee I, Marcotte EM, et al. (2010) Characterising and Predicting Haploinsufficiency in the Human Genome. *PLoS Genetics* 6:e1001154. https://doi.org/10.1371/journal.pgen.1001154
[42] Exome Aggregation Consortium, Ruderfer DM, Hamamsy T, et al. (2016) Patterns of genic intolerance of rare copy number variation in 59,898 human exomes. *Nature Genetics* 48:1107-1111. https://doi.org/10.1038/ng.3638
[43] Singh PP, Arora J, Isambert H (2015) Identification of Ohnolog Genes Originating from Whole Genome Duplication in Early Vertebrates, Based on Synteny Comparison across Multiple Genomes. *PLOS Computational Biology* 11:e1004394. https://doi.org/10.1371/journal.pcbi.1004394
[44] McLysaght A, Makino T, Grayton HM, et al. (2014) Ohnologs are overrepresented in pathogenic copy number mutations. *Proceedings of the National Academy of Sciences* 111:361-366. https://doi.org/10.1073/pnas.1309324111
[45] One Thousand Plant Transcriptomes Initiative (2019) One thousand plant transcriptomes and the phylogenomics of green plants. *Nature* 574:679-685. https://doi.org/10.1038/s41586-019-1693-2
[46] Li Z, Baniaga AE, Sessa EB, et al. (2015) Early genome duplications in conifers and other seed plants. *Science Advances* 1:e1501084. https://doi.org/10.1126/sciadv.1501084
[47] Ruprecht C, Lohaus R, Vanneste K, et al. (2017) Revisiting ancestral polyploidy in plants. *Science Advances* 3:e1603195. https://doi.org/10.1126/sciadv.1603195
[48] Zwaenepoel A, Van de Peer Y (2019) Inference of Ancient Whole-Genome Duplications and the Evolution of Gene Duplication and Loss Rates. *Molecular Biology and Evolution* 36:1384-1404. https://doi.org/10.1093/molbev/msz088
[49] Clark JW, Donoghue PCJ (2018) Whole-Genome Duplication and Plant Macroevolution. *Trends in Plant Science* 23:933-945. https://doi.org/10.1016/j.tplants.2018.07.006
[50] Li Z, Defoort J, Tasdighian S, et al. (2016) Gene Duplicability of Core Genes Is Highly Consistent across All Angiosperms. *The Plant Cell* 28:326-344. https://doi.org/10.1105/tpc.15.00877
[51] Barker MS, Li Z, Kidder TI, et al. (2016) Most Compositae (Asteraceae) are descendants of a paleohexaploid and all share a paleotetraploid ancestor with the Calyceraceae. *American Journal of Botany* 103:1203-1211. https://doi.org/10.3732/ajb.1600113
[54] Jiao Y, Wickett NJ, Ayyampalayam S, et al. (2011) Ancestral polyploidy in seed plants and angiosperms. *Nature* 473:97-100. https://doi.org/10.1038/nature09916
[56] Birchler JA, Veitia RA (2022) One Hundred Years of Gene Balance: How Stoichiometric Issues Affect Gene Expression, Genome Evolution, and Quantitative Traits. *Cytogenetic and Genome Research* 161:529-550. https://doi.org/10.1159/000519592
[57] Veitia RA, Potier MC (2015) Gene dosage imbalances: action, reaction, and models. *Trends in Biochemical Sciences* 40:309-317. https://doi.org/10.1016/j.tibs.2015.03.011
[58] Edger PP, Pires JC (2009) Gene and genome duplications: the impact of dosage-sensitivity on the fate of nuclear genes. *Chromosome Research* 17:699-717. https://doi.org/10.1007/s10577-009-9055-9
[59] De Smet R, Adams KL, Vandepoele K, et al. (2013) Convergent gene loss following gene and genome duplications creates single-copy families in flowering plants. *Proceedings of the National Academy of Sciences* 110:2898-2903. https://doi.org/10.1073/pnas.1300127110
[61] Sheltzer JM, Amon A (2011) The aneuploidy paradox: costs and benefits of an incorrect karyotype. *Trends in Genetics* 27:446-453. https://doi.org/10.1016/j.tig.2011.07.003
[63] Torres EM, Dephoure N, Panneerselvam A, et al. (2010) Identification of Aneuploidy-Tolerating Mutations. *Cell* 143:71-83. https://doi.org/10.1016/j.cell.2010.08.038
[64] Taylor AM, Shih J, Ha G, et al. (2018) Genomic and Functional Approaches to Understanding Cancer Aneuploidy. *Cancer Cell* 33:676-689.e3. https://doi.org/10.1016/j.ccell.2018.03.007
[65] Hose J, Escalante LE, Clowers KJ, et al. (2020) The genetic basis of aneuploidy tolerance in wild yeast. *eLife* 9:e52063. https://doi.org/10.7554/elife.52063
[66] Pavelka N, Rancati G, Zhu J, et al. (2010) Aneuploidy confers quantitative proteome changes and phenotypic variation in budding yeast. *Nature* 468:321-325. https://doi.org/10.1038/nature09529
[67] Dephoure N, Hwang S, O'Sullivan C, et al. (2014) Quantitative proteomic analysis reveals posttranslational responses to aneuploidy in yeast. *eLife* 3:e03023. https://doi.org/10.7554/elife.03023
[68] Veitia RA (2003) Nonlinear Effects in Macromolecular Assembly and Dosage Sensitivity. *Journal of Theoretical Biology* 220:19-25. https://doi.org/10.1006/jtbi.2003.3105
[69] Sheltzer JM, Blank HM, Pfau SJ, et al. (2011) Aneuploidy Drives Genomic Instability in Yeast. *Science* 333:1026-1030. https://doi.org/10.1126/science.1206412
[70] Oromendia AB, Dodgson SE, Amon A (2012) Aneuploidy causes proteotoxic stress in yeast. *Genes & Development* 26:2696-2708. https://doi.org/10.1101/gad.207407.112
