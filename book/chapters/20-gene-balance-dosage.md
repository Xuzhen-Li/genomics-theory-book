# Chapter 20. The gene balance (dosage) hypothesis

**Status: Dosage-balance effects and reciprocal retention of dosage-sensitive genes Verified; as a general rule for which duplicates are kept, Partly verified.** Many gene products function in fixed proportions within complexes, pathways and regulatory networks. Altering the dose of some genes while leaving their partners fixed is harmful. This premise explains why changing one chromosome is worse than changing the whole genome, and it predicts that genes kept after whole-genome duplication are rarely kept after small-scale duplication, and vice versa. Both patterns hold across plants, animals, yeast and ciliates. Yet dosage compensation and erratic single-gene responses restrict how far the rule goes.

Related notes in this repository: [gene-balance-dosage](../../theories/gene-balance-dosage/THEORY.md), [fractionation-diploidization-after-wgd](../../theories/fractionation-diploidization-after-wgd/THEORY.md), [allopolyploidy-secondary-polyploidy](../../theories/allopolyploidy-secondary-polyploidy/THEORY.md), [ddc-subfunctionalization](../../theories/ddc-subfunctionalization/THEORY.md), [kondrashov-2002-purifying-both-paralogs](../../theories/kondrashov-2002-purifying-both-paralogs/THEORY.md).

## 20.1 Statement and history

### 20.1.1 Statement of the theory

Papp, Pál and Hurst coined the balance hypothesis around a direct biochemical premise: shifting the relative concentrations of subunits in a protein complex can be harmful. In yeast, both under- and overexpression of complex subunits depress fitness, and members of large gene families seldom belong to complexes, matching the expectation that single-gene duplication of a subunit triggers imbalance [6]. The quantitative contrast is sharp. Across 816 essential yeast genes, 37% of those whose heterozygous deletion trimmed fitness by less than 5% belonged to complexes, whereas over 88% of genes with a fitness deficiency above 15% interacted with other proteins; among genes whose artificial overexpression proved lethal, 47% encoded complex subunits, compared with 8% of genes whose overexpression produced no clear fitness effect [6]. Co-expression tracked dosage sensitivity just as closely: over 80% of interacting pairs with a mean heterozygous fitness deficiency above 15% were co-expressed, against 20% of pairs with a deficiency below 5% [6]. Freeling and Thomas argued that tetraploidies and balanced segmental duplications seed genomes with genes for complex molecular machines and cascades, such as transcription factors, while most other duplicates are purged; the surviving “functional modules” arise as by-products of purifying selection [7]. Subsequent reviews drew these threads together, tying gene balance to gene expression, quantitative traits, dosage compensation, aneuploid syndromes, copy number variants and duplicate gene fate [8, 9, 10].

Assembly kinetics can either soften or amplify these stoichiometric effects. Veitia analysed oligomer assembly and proposed that, under certain initial concentrations and equilibrium constants, shifting one subunit to 0.5× or 1.5× alters finished oligomer levels less than proportionally, providing a kinetic buffer against dosage sensitivity [68]. Birchler and Veitia illustrated the unbuffered extreme with a regulatory trimer: in a heuristic assembly model, halving the bridge subunit pushed trimer yield to 200% of the balanced level, while raising that subunit to 1.5 times the balanced amount cut yield to 67% (Figure 20.3) [8]. Veitia, Bottani and Birchler later proposed that assembly masks degradation signals, leaving excess unassembled subunits preferentially targeted for degradation and partly relieving the imbalance [10]. Reviewing the field in 2015, Veitia and Potier observed that single-gene deletions, duplications and misregulation, alongside aneuploidy, can induce stoichiometric imbalances inside macromolecular complexes and cellular networks and impair their function [57]. Such perturbations can underlie inherited or somatic genetic disorders, including Mendelian diseases, aneuploid syndromes and cancer [57]. Cells also deploy diverse responses that blunt the transcriptomic and proteomic consequences of altered gene dosage [57].

### 20.1.2 History and key papers

Genetic balance traces back to classical cytogenetics: adding or removing single chromosomes (aneuploidy) disturbs the phenotype far more than scaling the entire genome (ploidy) [1]. In *Datura stramonium*, Blakeslee isolated trisomics for each of the 12 chromosomes and observed that secondary trisomics carrying an isochromosome of one arm accentuated aspects of the matching primary-trisomic phenotype [1]. Birchler and Newton examined dosage series across chromosome arms spanning roughly one-third of the maize genome, finding that specific proteins correlated mostly negatively with segmental dosage, alongside a smaller set of positive correlations [2]. Across maize and *Drosophila* aneuploid series, the dominant trans-acting signature is an inverse dosage effect: monosomics elevate unlinked target products towards twofold, while the corresponding trisomics depress them towards two-thirds of diploid levels [9]. Whole-genome scaling behaves differently. In a maize ploidy series from monoploid to tetraploid, transcript abundance per cell for most of 18 assayed genes scaled proportionally with gene dose, keeping expression per genome nearly constant [3].

Birchler and colleagues proposed that regulatory systems evolved so that the stoichiometry of regulatory complex components governs target expression; because most dosage-dependent regulators act negatively, this architecture accounts for both gene up-regulation in monosomics and dosage compensation on hemizygous sex chromosomes [4]. Veitia likewise showed that transcription-factor haploinsufficiency often stems from disturbed stoichiometry and non-linear transcriptional synergy, not simply from reduced expression [5]. This line of enquiry now spans a full century. Surveying that history in 2022, Birchler and Veitia recalled how early experiments in the flowering plant *Datura stramonium* and the fruit fly *Drosophila melanogaster* established that adding a single extra chromosome to a karyotype is far more damaging than adding a complete chromosome set, a pattern repeated across eukaryotic species [56]. Earlier, in a 2009 review, Edger and Pires set the gene balance hypothesis alongside gain of function, subfunctionalization, increased gene dosage and functional buffering as frameworks for nuclear gene fate following whole-genome duplication and diploidization [58].

## 20.2 What the theory predicts

### 20.2.1 Aneuploidy versus ploidy

Altering a slice of the genome should disturb expression more broadly and inflict greater harm than scaling the whole genome [1, 11]. Single-subunit perturbations follow the same logic. Halving or elevating one member of a complex while its partners remain fixed should generate equivalent imbalance (Figure 20.3) [8, 68].

### 20.2.2 Reciprocal retention

Genes encoding complex subunits, signalling components and transcription factors should be over-retained after whole-genome duplication and under-retained after small-scale duplication (Figure 20.2) [12, 13]. The two duplication modes leave opposite retention signatures.

![Figure 20.5](../figures/ch20/fig20_5_dosage_balance_complex_stoichiometry.png)

**Figure 20.5. Gene balance and reciprocal retention: stoichiometric constraints on duplicate gene fate.** The three panels compare what happens to duplicates after whole-genome duplication (WGD) and after small-scale duplication (SSD) under the gene balance hypothesis [1, 6, 7]. (a) WGD doubles all subunits of a balanced 1:1:1 protein complex together, giving 2:2:2, so stoichiometry is preserved and the change is tolerated. If one duplicate subunit is later lost, for example one copy of B, the ratio becomes 2A : 1B : 2C, with excess unassembled A and C. This stoichiometric imbalance is deleterious, so purifying selection favours keeping all the co-duplicated subunits. (b) SSD duplicates only one subunit, for example A alone, giving 2A : 1B : 1C. The resulting unbalanced complex is deleterious, and the extra copy of A is quickly purged. (c) Dosage-insensitive genes, such as standalone monomer enzymes, have no stoichiometric constraint, so their duplicates are freely lost after WGD and freely retained after SSD. Dosage-sensitive subunits of complexes and signalling regulators are therefore preferentially retained after WGD but purged after SSD, whereas dosage-insensitive genes show the opposite pattern. This contrast is reciprocal retention [12, 13]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [1, 6, 7, 12, 13].

### 20.2.3 Copy number variation

Population copy-number variation should be scarce at these loci. Genes retained after whole-genome duplication should rarely vary in copy number within populations (Figure 20.4) [14].

### 20.2.4 Coordinated loss

After whole-genome duplication, pathway or complex partners should be lost together [15].

### 20.2.5 Coordinated response

Dosage-sensitive genes should shift in concert when ploidy changes [16].

## 20.3 Evidence for

### 20.3.1 Aneuploidy in yeast and plants

Haploid yeast strains carrying an extra copy of almost any chromosome share cell-cycle progression defects, elevated glucose uptake and heightened sensitivity to agents that disrupt protein synthesis or folding, reflecting excess protein production and compositional imbalance [17]. Torres and colleagues recovered 13 of the 16 possible disomic haploid strains. Yeast artificial chromosomes bearing human or mouse DNA neither delayed the cell cycle nor slowed proliferation; the shared growth defects therefore track extra yeast gene products, not excess DNA alone [17]. Genomic stability suffers as well. Across 13 budding-yeast disomes, Sheltzer and colleagues detected one or more forms of genomic instability in every strain, with loss of a human-DNA artificial chromosome climbing 1.7- to 3.3-fold in 9 of the 13; meanwhile, five of five matched trisomes proved more resistant to genotoxic damage than the isogenic disomes [69]. Oromendia, Dodgson and Amon then showed that aneuploid budding yeast readily accumulate aggregates of endogenous proteins and hard-to-fold reporters, with the proteasome and Hsp90 impaired in many strains [70].

Proteomic and plant data corroborate these physiological defects. Quantitative proteomics in aneuploid budding yeast showed that protein abundance scales broadly with chromosome copy number [66]. A second proteomic analysis in budding yeast found that posttranslational mechanisms attenuate excess subunits of multi-protein complexes when their encoding genes are overrepresented [67]. In *Arabidopsis thaliana*, the five trisomies exhibit a wider spread of expression shifts than diploids, triploids and tetraploids; genes located elsewhere in the genome range from unaffected to down-regulated towards the inverse of the imbalance, 2/3 [11].

### 20.3.2 Retention after whole-genome duplication

Following the most recent whole-genome duplication in an *Arabidopsis* ancestor, 28.6% of genes in syntenic blocks remained paired, one homeolog was preferentially (1.6×) targeted for loss across 85% of the genome, and retention islands held connected genes [18]. The cumulative effect on regulatory repertoires is substantial. Modelling the three whole-genome duplications of *Arabidopsis* indicates that they supplied over 90% of the expansion in transcription factors, signal transducers and developmental genes over the past 350 million years [19]. In *Paramecium tetraurelia*, most of nearly 40,000 genes originated from at least three whole-genome duplications; genes sharing a pathway or complex exhibit parallel loss patterns, and highly expressed genes are over-retained, pointing to dosage constraints [15, 20].

### 20.3.3 Reciprocal retention

Every duplication mechanism retains genes with a distinct bias, and ancient tetraploidy leaves a retained gene set reciprocal to that of tandem duplication [12]. Recasting retention by Gene Ontology category after the *Arabidopsis* tetraploidy, Freeling and Thomas found transcription-factor activity 156% above expectation and two classes of protein kinases 153% above expectation, whereas DNA repair sat 29% below expectation [7]. Across angiosperms, the most strongly reciprocally retained families face tighter constraints on sequence and expression divergence, with regulatory and signalling families outranking multiprotein complex families [13]. In *Arabidopsis*, tomato and maize, whole-genome duplicates experience stronger constraint than small-scale duplicates, and duplicates carrying protein interactions are more constrained under either mode [21]. Interaction retention shows the same split. In *Arabidopsis*, 23% of block duplicates kept over half of their interaction partners, against 6% of tandem duplicates, while 48% of tandem duplicates shared no partner at all, against 30% of block duplicates [21].

### 20.3.4 Human ohnologs

Roughly 30% of human protein-coding genes descend from two ancient whole-genome duplications; these ohnologs have seldom experienced subsequent small-scale duplication, rarely vary in copy number, and account for 75% of previously reported Down syndrome candidate genes lacking other copy-number changes [14]. Tetrapod gene families confirm that avoidance: only 6.7% of ancient ohnologs (449/6,742) later underwent small-scale duplication, compared with 10.1% of ancient non-ohnologs (1,109/10,976) [14]. Population copy-number variation follows a clear gradient. Entire coding sequences fell within a copy-number variant for 22.6% of ohnologs (1,648/7,294), versus 29.3% of all protein-coding genes and 36.6% of small-scale duplicates (Figure 20.4) [14]. More than 60% of ohnologs (63.6%; 4,638/7,294) showed neither later small-scale duplication nor copy-number variation, against 32.4% of non-ohnologs [14].

Dosage-sensitive genes frequently link to human disease [22]. Rice and McLysaght found that genes encompassed solely by pathogenic copy-number variants comprised 25.2% developmental genes, 33.9% protein-complex members and 37.6% ohnologs, against 14.3%, 23.4% and 26.9% among genes covered exclusively by benign variants [40]. Synteny comparisons across six amniote vertebrates and six invertebrate outgroups identify ohnologs representing roughly 20 to 35% of human genes [43], and these genes are significantly overrepresented in potentially pathogenic human copy-number variants relative to nonpathogenic sets [44].

### 20.3.5 Immediately after doubling

The dosage signature appears immediately. In synthetic autopolyploids of *A. thaliana*, putatively dosage-balance-sensitive gene groups show smaller and more coordinated responses to genome doubling than dosage-insensitive groups [16].

## 20.4 Evidence against, and difficulties

### 20.4.1 Dosage compensation

Aneuploidy is widespread in wild yeast isolates, where many amplified genes are expressed below dosage expectation; compensation operates on over 30% of amplified genes, and compensated loci display elevated rates of gene amplification [23]. Specific genetic modifiers govern this resilience. In wild *Saccharomyces cerevisiae*, tolerance of chromosome amplification maps to the RNA-binding translational regulator Ssd1, which is defective in laboratory strain W303 and acts via mitochondrial physiology and relief of proteostasis stress [65]. Higher background ploidy also softens selected costs: five of five yeast trisomes proved more resistant to genotoxic damage than their matching disomes [69]. In Down syndrome, a sizeable fraction of triplicated chromosome 21 genes undergoes dosage compensation in some tissues while escaping it in others, showing that copy-number constraint varies across tissues [14]. Such buffering dampens the imbalance penalties assumed by the hypothesis.

### 20.4.2 Expression does not always follow dose

Following genome doubling in *A. thaliana*, transcriptome size does not simply double, and single-gene responses vary widely [16]. In trisomies, transcription factors and their targets often shift discordantly [11].

### 20.4.3 Other explanations for retention

Subfunctionalization and neofunctionalization also preserve duplicates [24, 25], placing dosage effects within a pluralistic evolutionary framework [26]. Balance is only one dosage mechanism. Paralogs that persist appear to be favoured from the outset primarily by a protein dosage effect, a separate dosage argument distinct from stoichiometric balance [27].

### 20.4.4 Dosage constraints may not be permanent

Dosage constraints delay loss without guaranteeing permanence. Total expression of two copies can drift until one copy contributes so little that its loss is no longer opposed [20].

## 20.5 Status and reasoning

### 20.5.1 Status label and its reasons

**Dosage-balance effects and reciprocal retention: verified. As a general rule for duplicate retention: partly verified.** Maize, yeast and *Arabidopsis* all display stronger perturbations under aneuploidy than under whole-genome ploidy shifts [2, 11, 17]. Angiosperms, vertebrates and ciliates alike show reciprocal retention of regulatory and complex-forming genes, paired with the predicted constraints on divergence [13, 14, 15, 19]. Yet exceptions limit generalisation. Dosage compensation buffers many copy-number shifts [23], individual gene responses vary widely [16], and alternative evolutionary fates account for numerous retained duplicates [24].

### 20.5.2 What would change the verdict

The verified grade would erode if regulatory and complex-forming genes survived equally well after whole-genome and small-scale duplication, or if aneuploidy and ploidy changes perturbed expression to similar degrees. Genetic background complicates the aneuploidy evidence. In wild *Saccharomyces cerevisiae*, tolerance of chromosome amplification maps to Ssd1, which is defective in laboratory strain W303, and loss of *SSD1* reproduces numerous aneuploidy signatures previously taken as eukaryotic responses [65]. Across 20 flowering plants, a large class of genes often tied to essential housekeeping functions returns convergently to single-copy status after both genome-wide and smaller-scale duplications [59]. Should severe aneuploidy defects prove contingent on sensitised laboratory strains, the scope of the verified claim would contract; conversely, showing that dosage balance governs retention across broad gene classes could lift the general-rule grade. Comparing single-copy and regulatory gene retention across duplication modes should show whether either verdict needs revision.

## 20.6 Plants, crops and grapevine

### 20.6.1 Subgenome dominance

Following a tetraploidy 5-12 million years ago in maize, gene loss proceeded unevenly between the two subgenomes, with genes on the less fractionated subgenome expressed at higher levels; ongoing fractionation among inbred lines continues to generate maize diversity [28]. *Brassica rapa* shows parallel asymmetry. Genes of its least fractionated subgenome (LF) dominate expression over those of the two more fractionated subgenomes (MF1 and MF2), and dominantly expressed genes resist fractionation more effectively (Figure 20.1) [29].

### 20.6.2 Retained functions

After ancient polyploidy in *Arabidopsis*, signal transduction and transcription genes were preferentially retained while DNA repair genes were preferentially lost [30]. Gene balance helps explain why polyploid crops preserve specific gene repertoires [8, 12]. Even so, duplication seldom remains permanent across all classes. Across 20 flowering plants, genes often involved in essential housekeeping functions return convergently to single-copy status after duplication [59]; across 37 angiosperms, an intermediate class enriched in regulatory genes is frequently retained for tens of millions of years after whole-genome duplication before appearing to revert largely to singletons [50].

### 20.6.3 Grapevine

Grapevine has experienced no recent genome duplication. Its haploid content derives from three ancestral genomes, so its retained duplicates trace back to that ancient event [31]. The white-berry somatic variant Tempranillo Blanco carries a catastrophic genome rearrangement causing hemizygous deletion of 313 genes, including the functional copy of the MYB genes for berry-skin anthocyanin; these rearranged chromosomes are not transmitted sexually [32].

### 20.6.4 Clonal crops

Vegetative propagation permits a clone to survive partial monosomy, allowing clonal crops to sustain dosage alterations that sexual lineages would purge [32]. Such lines provide natural tests of plant tolerance to imbalance.

## 20.7 How to test it with public data

### 20.7.1 Data

Empirical tests draw on four classes of public data. These cover expression across aneuploid and ploidy series [11, 16], syntenic genes and duplication modes in plant genomes [18, 21], population copy-number variants [14, 23] and subgenome-resolved expression in polyploids [28, 29].

### 20.7.2 Tools

These analyses build directly on Chapter 19. They combine its synteny and duplication tools with Gene Ontology enrichment tests on retained and lost gene classes [19, 30].

### 20.7.3 Analysis

Three analyses form the standard workflow. (1) Rank gene families by retention after whole-genome versus small-scale duplication and test where regulatory and complex functions fall in that ranking [13]. (2) Compare expression shifts on the varied chromosome against the rest of the genome in aneuploids [11]. (3) Test whether genes kept after whole-genome duplication show lower copy-number variation in a resequenced population [14]. Expected retention trajectories for dosage-sensitive and neutral genes under both duplication modes are computed by [`scripts/ch20_gene_balance_figures.py`](../scripts/ch20_gene_balance_figures.py) (Figure 20.2). Heuristic trimer yields are plotted by [`scripts/fig20_3_complex_assembly.py`](../scripts/fig20_3_complex_assembly.py) (Figure 20.3), and published copy-number frequencies of human ohnologs by [`scripts/fig20_4_ohnolog_cnv.py`](../scripts/fig20_4_ohnolog_cnv.py) (Figure 20.4).

### 20.7.4 What would break the theory

Two outcomes would falsify the hypothesis. It would fail if regulatory and complex genes were retained equally after whole-genome and small-scale duplication, or if aneuploidy and ploidy changes affected expression to comparable degrees.

## 20.8 Recent discoveries, 2015–2026

### 20.8.1 Inferring dosage sensitivity from human constraint data

In 2010, Huang and colleagues mapped 1,079 haplosufficient human genes repeatedly disrupted by copy-number variation across 8,458 apparently healthy individuals and predicted haploinsufficiency probabilities for 12,443 genes [41]. Examining 60,706 human exomes in the Exome Aggregation Consortium (ExAC), Lek and colleagues identified 3,230 genes showing near-complete depletion of predicted protein-truncating variants, 72% lacking an established human disease phenotype [35]. Cohort sizes expanded rapidly thereafter. Across 141,456 humans (125,748 exomes and 15,708 genomes) in the Genome Aggregation Database (gnomAD), Karczewski and colleagues catalogued 443,769 high-confidence predicted loss-of-function variants and ordered human protein-coding genes along a continuum of inactivation tolerance [33]. From 60,706 human exomes, Cassa and colleagues estimated selection coefficients against heterozygous protein-truncating variants, finding the strongest selection concentrated in embryonic lethal mouse knockouts, Mendelian disease-associated genes and transcriptional regulators [37]. Because standard constraint metrics lose statistical power on the shortest ~25% of genes, Zeng and colleagues built GeneBayes, pairing a population-genetics model with machine learning on gene features to infer the constraint metric s het [39]. Using 76,156 human genomes from gnomAD, Chen and colleagues assembled a genome-wide constraint map (Gnocchi), reporting stronger average constraint across protein-coding than non-coding sequences and enrichment of constrained non-coding regions for known regulatory elements and complex-disease variants [38].

Interpreting these constraint scores requires care. Fuller and colleagues demonstrated that population-genetic indices of intolerance to protein-truncating variants, including the widely used probability of being loss-of-function intolerant (pLI), measure the strength of selection on heterozygotes, not dominance or haploinsufficiency [36]. Direct human copy-number evidence comes from 59,898 ExAC exomes, in which Ruderfer and colleagues characterised rare genic copy-number variants (<0.5% frequency; mean 0.81 deleted and 1.75 duplicated genes per individual) and estimated an empirical intolerance index that correlated moderately with single-nucleotide-variant constraint and independently with evolutionary conservation [42]. Rice and McLysaght showed that pathogenic human copy-number variants are significantly enriched for developmental genes and for genes with higher evolutionary copy-number conservation across mammals, pointing to single-gene dosage sensitivity as a frequent cause of pathogenicity [40]. Harmonising and meta-analysing rare copy-number variants from nearly one million humans across 54 disorders, Collins and colleagues delineated 163 dosage-sensitive segments and trained an ensemble machine-learning model to predict haploinsufficiency (pHaplo, deletion intolerance) and triplosensitivity (pTriplo, duplication intolerance) probabilities across all autosomal genes, identifying 2,987 haploinsufficient and 1,559 triplosensitive genes, of which 648 were uniquely triplosensitive [34].

### 20.8.2 Ancient duplications placed on the plant tree

In 2011, Jiao and colleagues analysed sequenced plant genomes alongside more than 12.6 million expressed-sequence-tag sequences, reporting clusters of gene duplications near 319 and 192 million years ago and implicating two ancestral whole-genome duplications shortly before the diversification of extant seed plants and extant angiosperms [54]. That conclusion soon drew methodological scrutiny. Reanalysing the same phylogenomic data with an updated molecular dating algorithm, Ruprecht and colleagues found that the sharp bimodality of the age distribution may stem from technical and methodological issues, lacks robustness, and leaves little phylogenomic dating support for two ancient ancestral plant whole-genome duplications [47]. Reviewing the problem in 2018, Clark and Donoghue noted that although whole-genome duplication marks nearly all fundamental land-plant lineages, event timings remain loosely constrained, and showed that molecular-clock analyses of multigene datasets can tighten timing estimates [49]. To accommodate gene-tree and reconciliation uncertainty alongside shifting duplication and loss rates across the species tree, Zwaenepoel and Van de Peer introduced a probabilistic reconciliation method built on amalgamated likelihood estimation and applied it to proposed ancient whole-genome duplications in land plants [48].

By sequencing vegetative transcriptomes across 1,124 Archaeplastida species, the One Thousand Plant Transcriptomes Initiative reported that large gene-family expansions preceded the origins of green plants, land plants and vascular plants, whereas whole-genome duplications are inferred to have recurred across the evolution of flowering plants and ferns [45]. Gymnosperm evidence shifted too. Where an earlier spruce genome analysis had detected no duplications, Li and colleagues analysed transcriptomes from 24 gymnosperms and 3 outgroups, recovering evidence for three ancient genome duplications: two within major conifer clades (Pinaceae and cupressophyte conifers) and one in *Welwitschia* (Gnetales) [46]. Inside flowering plants, phylogenomic analyses of Compositae (Asteraceae) and allied families by Barker and colleagues suggested that Compositae and Calyceraceae share a paleotetraploid ancestor, while all sampled Compositae except *Barnadesia* underwent a subsequent second genome duplication, leaving most Compositae descended from a paleohexaploid [51]. Comparing 9,178 angiosperm core gene families across 37 flowering plant species, Li and colleagues observed consistent gene duplicability (either predominantly single-copy or multicopy) across most families, alongside an intermediate class enriched in regulatory genes that frequently persists in duplicate for tens of millions of years after whole-genome duplication before appearing to revert largely to singleton status, pointing to possible dosage-balance sensitivity [50].

## 20.9 Common mistakes

Four recurring errors distort interpretations of gene balance. The first treats every retained duplicate as a product of dosage balance, overlooking alternative fates that remain common [24, 26]. The second assumes expression scales automatically with gene dose, ignoring the wide spread in measured responses [16, 23]. The third compares retention across genes without separating whole-genome duplicates from small-scale duplicates [19, 21]. The fourth conflates selection for higher absolute dosage of a single gene with selection to maintain stoichiometric balance among interacting partners [6, 27].

## 20.10 Open questions

### 20.10.1 How much of the cost of imbalance is removed by dosage compensation, and does this differ between taxa?

In wild yeast isolates, dosage compensation operates on more than 30% of amplified genes, and compensated loci display elevated rates of gene amplification [23]. Tolerance of chromosome amplification in wild *Saccharomyces cerevisiae* maps to the RNA-binding translational regulator Ssd1 [65], while posttranslational attenuation in budding yeast dampens excess subunits of multi-protein complexes even though overall protein levels broadly scale with copy number [67]. Plant responses are equally heterogeneous. In synthetic *A. thaliana* autopolyploids, individual gene responses to genome doubling vary widely [16]. Comparative transcriptomic and proteomic assays across aneuploid and polyploid taxa are needed to quantify how much imbalance cost compensation removes.

### 20.10.2 Why do regulatory families show stronger reciprocal retention than complex subunits?

Among strongly reciprocally retained angiosperm gene families, regulatory and signalling families outrank multiprotein complex families [13]. The same tilt recurs at broader taxonomic scale. Across 9,178 angiosperm core gene families in 37 flowering plants, the intermediate class frequently kept in duplicate for tens of millions of years after whole-genome duplication before appearing to revert largely to singleton status is likewise overrepresented in regulatory genes, whereas single-copy families are enriched for genome stability and organelle function [50]. Testing whether stoichiometric constraints operate differently in multi-subunit complexes and transcriptional networks across duplication modes will be needed to account for this ranking.

### 20.10.3 What drives subgenome dominance, and is it caused by selection against loss of the dominant copy?

In maize, gene loss after tetraploidy has proceeded unevenly across the two subgenomes, with genes on the less fractionated subgenome showing higher expression [28]. In *Brassica rapa*, genes on the least fractionated subgenome dominate expression over the two more fractionated subgenomes, and dominantly expressed genes resist fractionation more strongly [29]. Cause and consequence remain entangled. Comparing newly formed and ancient polyploids to separate initial subgenome expression asymmetry from subsequent gene loss offers a way to test whether selection against losing the dominant copy drives biased fractionation.

### 20.10.4 How do vegetatively propagated crops tolerate large hemizygous regions?

The grapevine somatic variant Tempranillo Blanco survives a catastrophic genome rearrangement carrying a hemizygous deletion of 313 genes, including the functional copy of the MYB genes for berry-skin anthocyanin, even though the rearranged chromosomes are not transmitted sexually [32]. Because vegetative propagation bypasses meiosis, clonal crops can sustain partial monosomy that sexual lineages would eliminate [32]. Two explanations compete for this survival. Measuring allele-specific expression and fitness across hemizygous somatic rearrangements in clonal crops would separate how much tolerance stems from dosage compensation versus relaxed selection during vegetative growth.

### 20.10.5 Does dosage constrain regulatory evolution as it constrains coding evolution?

In angiosperms, the most strongly reciprocally retained gene families face tighter constraints on both sequence and expression divergence [13], whereas in *A. thaliana* trisomies transcription factors and their targets often shift discordantly [11]. A review of gene dosage imbalances notes that single-gene deletions, duplications and misregulation, alongside aneuploidy, can provoke stoichiometric imbalances in macromolecular complexes and cellular networks [57]. Human genomes add direct non-coding evidence. A mutational constraint map built from 76,156 human genomes showed that constrained non-coding regions are enriched for known regulatory elements, and that more constrained regulatory elements tend to govern more constrained protein-coding genes [38]. Yet population-genetic measures of intolerance to protein-truncating variants track the strength of selection on heterozygotes, not dominance or haploinsufficiency [36]. Combining non-coding constraint maps with copy-number datasets and experimental expression perturbations would test directly whether regulatory constraint reflects dosage sensitivity.

### 20.10.6 Is reciprocal retention a universal rule?

Reciprocal retention between ancient tetraploidy and tandem duplicates is well documented in plants [12], and in *Paramecium tetraurelia* genes sharing a pathway or complex show shared loss patterns after whole-genome duplication [15]. Human ohnologs seldom experience later small-scale duplication [14], are significantly overrepresented in potentially pathogenic copy-number variants [44], and represent roughly 20 to 35% of human genes [43]. Exceptions and transient states complicate the picture. Across 20 flowering plants, a large set of genes often tied to essential housekeeping functions reverts convergently to single-copy status after both genome-wide and smaller-scale duplications [59]; across 37 angiosperms, an intermediate class enriched in regulatory genes often stays duplicated for tens of millions of years after whole-genome duplication before appearing to turn largely into singletons [50]. Plant duplication ages also remain loosely constrained [49]. Wider phylogenomic testing across eukaryotic lineages is required to establish how generally reciprocal retention applies.

### 20.10.7 How does dosage explain which aneuploidies are tolerated?

Aneuploidy slows cell proliferation in every normal cell type analysed, yet it is a hallmark of cancer and appears repeatedly after experimental evolution in microorganisms [61]. In haploid laboratory yeast, extra chromosomes trigger cell-cycle progression defects and sensitivity to conditions disrupting protein synthesis and folding [17]. Tolerance and even conditional advantage still emerge. In budding yeast, certain isogenic aneuploid strains outgrow euploids under suboptimal conditions [66], loss of function in *UBP6* improves growth across four aneuploid strains by blunting proteome shifts [63], heightened protein turnover lowers reactive oxygen species and lifts fitness in most aneuploid strains [67], and wild *Saccharomyces cerevisiae* isolates tolerate chromosome amplification via Ssd1 [65]. Across 10,522 human cancer genomes, aneuploidy correlates with *TP53* mutation and exhibits cancer-specific arm-level distributions [64]. Disentangling dosage-sensitive loci from genetic modifiers and proteostasis capacity across systems will be necessary to predict which aneuploidies are tolerated.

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
