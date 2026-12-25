# Chapter 35. Gene regulation theory: the operon, the central dogma and regulatory networks

**Status: A Verified. Mutant and reporter experiments in Escherichia coli confirm repressor–operator control of the lac operon, and sequence-specific transcription-factor binding is well established in eukaryotes (modern evidence [17, 18, 19, 46, 47, 49]). B Partly verified. Translation and mRNA–protein coupling have been measured directly in yeast, Escherichia coli and mammalian cells, whereas reverse transcription and the prohibition of protein-to-nucleic-acid sequence flow lack direct experimental tests in the cited studies (modern evidence [6, 7, 22, 23, 26, 34, 37, 39]). C Partly verified. Combinatorial lac control and synthetic circuits have been tested directly in Escherichia coli, while network motifs rest mainly on statistical surveys and eukaryotic distal-enhancer logic remains poorly predicted (modern evidence [10, 18, 19, 29, 31, 32, 49, 76, 77, 78]).**

## 35.1 Statement and history

### 35.1.1 Statement of the theory

Cells within an organism carry generally identical genomes yet adopt starkly different states. Gene regulation theory explains how: each cell type keeps selected sets of genes transcriptionally active and others silent, synthesising its own distinct set of RNAs [1]. Three ideas anchor this framework: genetic regulatory mechanisms in protein synthesis, proposed in 1961 [4]; the central dogma of molecular biology, set out in 1970 [5]; and the control of animal body-plan development by large, hierarchical gene regulatory networks [2]. Transcription factors recognise specific DNA sequences to regulate chromatin and transcription [48]. Over evolutionary time, rewiring of developmental gene regulatory networks drives body-plan evolution [2].

### 35.1.2 History and key papers

Enzyme induction was first described as an all-or-none phenomenon in 1957 [11]. Four years later, the 1961 proposal of genetic regulatory mechanisms in protein synthesis [4] appeared alongside evidence for an unstable intermediate carrying information from genes to ribosomes [12]; a formal model of allosteric transitions followed in 1965 [13]. By 1969, theorists were scaling beyond single loci. One study analysed metabolic stability and epigenesis in randomly constructed genetic nets [16], while another built a theory of gene regulation for higher cells from two observations: most of the genome stays inactive, and different cell types synthesise different RNAs [1]. In 1970, Crick articulated the central dogma of molecular biology [5], the same year viral RNA-dependent DNA polymerase was reported in virions of Rous sarcoma virus [14] and RNA tumour viruses [15].

Non-coding RNA entered regulatory genetics in 1993, when *Caenorhabditis elegans* *lin-4* proved to encode non-coding RNAs of approximately 22 and 61 nt complementary to *lin-14* mRNA [7]. In 1998, double-stranded RNA was shown to drive potent, specific genetic interference in the same nematode [8]. Network motifs were defined in 2002 [10]. A decade later, the 2012 ENCODE survey assigned biochemical functions to 80% of the human genome [9].

## 35.2 What the theory predicts

### 35.2.1 The operon: negative control by a repressor

Thermodynamic models of transcription rest on a simple premise: gene expression scales with the equilibrium probability that RNA polymerase occupies a promoter [20]. In the *Escherichia coli* *lac* operon, negative control operates through Lac repressor binding at operator sites, where tetrameric repressors can bridge separate operators via DNA looping to strengthen repression [17]. The *lac* cis-regulatory region computes an input function of LacI and cAMP-receptor protein (CRP) [19]. Thermodynamic modelling predicts cooperative interaction between CRP and repressor-mediated DNA looping [18]. Across the *Escherichia coli* lactose utilisation network, positive feedback loops are associated with multistability, though feedback alone does not guarantee it. A mathematical model and phase diagram predict how bistable switching and hysteresis shift with system parameters and collapse into an ultrasensitive graded response [21].

![Figure 35.1](../figures/ch35/fig35_1_lac_operon_control.png)

**Figure 35.1. Negative and combinatorial control of the *Escherichia coli* *lac* operon.** Panel (a) shows the three chromosomal *lac* operators (O1, O2 and O3), tetrameric Lac repressor bridging operators via DNA looping, and CRP binding at the *lac* promoter. Panel (b) shows the quantitative cis-regulatory input function of *lacZYA* expression across combinations of cAMP and IPTG, illustrating the four plateau levels and four thresholds reported in living cells. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch35_gene_regulation_figures.py`](../scripts/ch35_gene_regulation_figures.py).
Data source: [17, 18, 19] [NEEDS SOURCE: public dataset for this panel].

### 35.2.2 The central dogma: sequence to RNA to protein

The central dogma stipulates that sequence information passes from DNA through RNA to protein and never returns from protein to nucleic acid [NEEDS SOURCE: formal statement of the sequence-transfer rules of the central dogma], following the 1961 report of an unstable intermediate carrying information from genes to ribosomes for protein synthesis [12]. Unidirectional information flow does not make mRNA a reliable proxy for protein. In budding yeast, ribosome profiling uncovered extensive translational control of absolute protein abundance and stress responses [22]. In mammalian cells, metabolic pulse labelling across more than 5,000 genes indicated predominantly translational control of cellular protein abundance, with no correlation between mRNA and protein half-lives [23]. Reviews document substantial post-transcriptional, translational and protein-degradation control of steady-state protein abundance [24] and conclude that transcript levels alone cannot predict protein levels across many scenarios [25]. Even where mRNA and protein levels correlate reasonably well, their scaling remains intensely debated [27]. Stochasticity in transcription and translation compounds this decoupling, generating cell-to-cell variation from microbes to metazoans [28].

![Figure 35.5](../figures/ch35/fig35_5_central_dogma_information_flow_extensions.png)

**Figure 35.5. The central dogma of molecular biology: sequence information flows and extensions.** (a) Sequence information transfer map formulated by Crick [5], distinguishing universal general transfers (solid arrows: DNA replication, transcription DNA → RNA, and translation RNA → Protein), biological special transfers within nucleic acids (dashed arrows: reverse transcription RNA → DNA [14, 15] and viral RNA replication RNA → RNA), forbidden sequence-back transfers from protein to nucleic acids (crossed red dotted arrows), and prion-like conformational templating (dotted amber loop on Protein, which propagates protein fold rather than amino-acid sequence and is marked as a contested extension [6]). (b) Summary of Crick’s three classes of information transfer [5, 6, 14, 15]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [5, 6, 14, 15].

### 35.2.3 Regulatory networks as logic circuits

Extending single-promoter regulation to networks treats cis-regulatory DNA as a computational device: multiple transcription factors bind specific regulatory sites, making transcription rate a function of active input concentrations [19]. Mathematical modelling of the *Escherichia coli* *lacZYA* regulatory region indicated that a few mutations could convert its complex wild-type response into purer AND-like or OR-like logic [19]. At network scale, transcriptional wiring breaks down into network motifs, defined as interconnection patterns recurring significantly more often than expected in randomised networks [10, 29]. Much of the known direct transcriptional network of *Escherichia coli* consists of repeated instances of three highly significant motifs [29], and recurring motifs appear from bacteria to humans [30]. Synthetic circuits built from non-specialised repressors in *Escherichia coli* tested this circuit view directly. Two mutually inhibitory promoters generated a bistable toggle switch flipped by transient chemical or thermal induction [32], while three repressors produced a noisy oscillator, the repressilator, with periods of hours [31].

## 35.3 Evidence for

### 35.3.1 Genetics of the lac operon

Targeted disruption of the three chromosomal *lac* operators tested DNA looping directly. Removing either auxiliary operator (O2 or O3) weakened repression by wild-type tetrameric Lac repressor approximately 2- to 3-fold, whereas deleting both reduced repression by more than 50-fold. Left on its own, O1 achieved only approximately 20-fold repression, matching dimeric active Lac repressor on the wild-type operon and indicating tetramer-mediated DNA looping [17]. In living *Escherichia coli*, GFP reporter assays across about a hundred combinations of cAMP and isopropyl β-D-thiogalactoside mapped a complex *lacZYA* input function with four plateau levels and four thresholds [19]. A subsequent analysis pointed out that those measurements disagreed sharply with expectations from known molecular mechanisms, then quantitatively explained combinatorial *lac* promoter control through cooperative interaction between CRP and LacR-mediated DNA looping [18]. Single-cell assays in *Escherichia coli* also quantified stochasticity, showing that intrinsic and extrinsic noise both contribute substantially to clonal variation [33].

### 35.3.2 Reverse transcription and prions as limits of the dogma

Several biochemical exceptions test the limits of the central dogma. In 1970, viral RNA-dependent DNA polymerase was reported in virions of Rous sarcoma virus [14] and RNA tumour viruses [15]. RNA sequences can also diverge from the genomic template after transcription: adenosine-to-inosine RNA editing by ADAR enzymes recodes a limited set of mammalian protein-coding genes while targeting repetitive intronic and untranslated RNAs most frequently [38].

Prions pose a stranger challenge. In sheep and goat scrapie, six lines of evidence showed that infectivity requires a protein, whereas five nucleic-acid-modifying procedures failed to inactivate the agent [6]. Mammalian prions appear devoid of nucleic acid and template the post-translational conversion of host cellular PrP into a high-β-sheet isoform. Even so, the amino-acid sequence remains encoded by the host chromosomal *PrP* gene [34], while conformation and glycosylation patterns may encode strain phenotypes [35]. Nor are prions confined to disease. Screening approximately 700 wild *Saccharomyces* strains uncovered [PSI+] or [MOT3+] in many isolates and unknown prions in one-third of strains [37], consistent with proposals that prions act as heritable molecular memories [36].

### 35.3.3 Chromatin-accessibility and binding maps of regulatory logic

Open chromatin reflects dynamic physical access to DNA [44]. It is assayed by DNase I sensitivity and by ATAC-seq from 500–50,000 cells [43]. Mapping across 125 human cell and tissue types located ∼2.9 million DNase I hypersensitive sites covering virtually all known validated cis-regulatory elements and linked ∼580,000 distal sites to target promoters [42]. ENCODE phase III added 5,992 new datasets and registered 926,535 human and 339,815 mouse candidate cis-regulatory elements covering 7.9% and 3.4% of their respective genomes [40], while 111 reference human epigenomes showed that disease- and trait-associated variants concentrate in tissue-specific marks [41].

High-density DNase I footprinting across 243 human cell and tissue types pushed mapping to nucleotide scale, resolving about 4.5 million transcription-factor footprints within about 1.6 million hypersensitive sites. Regulatory enrichment of trait-associated variants fell almost entirely inside these footprints [45]. Complementary assays determined 830 binding profiles representing 239 specificities for human transcription factors [46] and measured >1,000 transcription factors across 131 eukaryotes [47].

![Figure 35.2](../figures/ch35/published/vierstra2020_fig1.jpg)

**Figure 35.2.** A nucleotide-resolution atlas of TF occupancy on the human genome. (a) DNase I cleavage patterns (RELB locus in CD8+ T cells). Top, windowed DNase I cleavage density. Below, per-nucleotide cleavage and footprint posterior probabilities within two DHSs. (b) Heat map of footprint posterior probabilities integrating 243 biosamples. Rows are individual biosamples grouped by tissue or organ systems; columns are individual nucleotides. Black fills to right of heat maps indicate overlapping DHSs in biosample. Below, DHS sequence scaled by footprint prevalence. Grey boxes, consensus footprints in one or more cell or tissue types (footprint posterior >0.99). (c) Consensus map of TF occupancy derived from 243 biosamples covering 1.6 million DHSs providing expansive nucleotide-resolution annotation of regulatory DNA. (d) Proportion of DHSs with footprints at given sequencing depth. Dashed red lines and dot show read depth (tags per 250 million uniquely mapped reads) at which footprint is detected in 90% of DHSs. (e) Histogram of footprint location relative to DHS peak summit. Dashed red lines represent average size of a DHS peak (203 bp). Reproduced unchanged from Vierstra J, Lazar J, Sandstrom R, et al. (2020) Global reference mapping of human transcription factor footprints. *Nature* 583:729-736. https://doi.org/10.1038/s41586-020-2528-x. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 35.3](../figures/ch35/fig35_3_chromatin_accessibility_footprints.png)

**Figure 35.3. Cell-type-specific chromatin accessibility and transcription-factor footprints at a human regulatory locus.** Panel (a) compares open-chromatin profiles across distinct human cell types from single-cell and bulk accessibility atlases, illustrating wholesale modulation of accessibility across cell contexts. Panel (b) zooms in on nucleotide-resolution DNase I footprints marking individual transcription-factor binding sites within an accessible element. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch35_gene_regulation_figures.py`](../scripts/ch35_gene_regulation_figures.py).
Data source: [40, 45, 71].

## 35.4 Evidence against, and difficulties

### 35.4.1 Eukaryotic regulation is not operon-like

Human transcriptional control bears little resemblance to a single promoter-proximal operator. The human genome likely harbours hundreds of thousands of enhancers, with a typical gene situated among tens of enhancers that communicate dynamically with core promoters through diversified transcriptional machineries and higher-order spatial organisation [3]. Thousands of transcription factors, cofactors and chromatin regulators govern human cell states [51], including a catalogue of over 1,600 likely human transcription factors with defined binding motifs for two-thirds of them [48]. Core motifs alone fall short of explaining recognition: flanking A- or T-rich stretches, homodimer orientation and spacing preferences, and base-stacking interactions all contribute substantially to human transcription-factor binding [46]. In macrophages and B cells, collaborative binding of the shared factor PU.1 with small sets of lineage-determining transcription factors establishes cell-specific binding sites [49]. During development, specificity and robustness rely on direct and indirect cooperativity [50].

### 35.4.2 Non-coding RNA extends the dogma

Metazoan ∼22 nt microRNAs help sculpt most mammalian mRNAs [52]. Verified regulators also exist among long non-coding RNAs (lncRNAs). Human *HOTAIR* (2.2 kb) represses 40 kb of *HOXD* in trans via Polycomb Repressive Complex 2 [53], chromatin maps in four mouse cell types identified approximately 1,600 conserved lincRNAs [54], and a CRISPRi screen of ∼17,000 lncRNAs across seven human cell lines found ∼500 influencing cell growth, often in just one cell type [67].

Yet pervasive bidirectional transcription at enhancers and promoters makes separating functional transcripts from background noise difficult [56]. Critics argued that ENCODE’s 80% biochemical-function estimate [9] clashes with less than 10% purifying-selection conservation in humans (Chapter 16) [60] and proposed junk as the null hypothesis for uncharacterised ncRNAs [59]. Direct genetic tests reinforce that caution. Dissection of 12 lncRNA loci in mouse cell lines showed that 5 altered a neighbouring gene in cis without requiring the lncRNA transcript itself [61], and some putative lncRNAs encode functional micropeptides such as myoregulin [63] and SPAR [64].

### 35.4.3 Regulatory elements depend on cell type and context

Regulatory elements are not constitutively active. Chromatin accessibility shifts dynamically with developmental cues and external stimuli [44]. Footprinting across 243 human cell and tissue types showed that cell-context-dependent cis-regulation operates chiefly through wholesale modulation of accessibility at regulatory DNA, instead of differential transcription-factor occupancy inside already accessible elements [45]. Single-cell ATAC-seq uncovered cell-to-cell accessibility variance across eight cell types tied to specific trans-factors [73]. Combinatorial indexing of ∼100,000 single cells across 13 adult mouse tissues identified ∼400,000 differentially accessible elements [69], while >1.3 million nuclei from 30 adult and 15 fetal human tissues mapped ∼1.2 million candidate cis-regulatory elements across 222 cell types [71]. Profiling 410 primary tumours across 23 human cancer types further identified enhancers driving molecular subtypes and survival differences [70]. At population scale, GTEx version 8 documented tissue-specific regulatory genetics in which cell-type composition is a key factor [72].

## 35.5 Status and reasoning

### 35.5.1 Status label and its reasons

Statement A is graded Verified within its tested scope. Experiments in *Escherichia coli* directly test Lac repressor action across three operators [17], combinatorial *lacZYA* input mapping [19] and cooperative DNA looping [18]. Outside bacteria, human transcription engages hundreds of thousands of distal enhancers [3] and over 1,600 likely transcription factors [48], so operon control does not generalise directly.

Statement B is graded Partly verified. Empirical studies measure translation directly in budding yeast [22] and quantify mRNA–protein coupling in mammalian [23] and *Escherichia coli* cells [26], yet reverse transcription enters the cited record only through its 1970 discovery, and direct experimental tests of the absence of protein-to-nucleic-acid sequence transfer lie outside the cited studies. Statement C is also graded Partly verified. Combinatorial *lac* control [18, 19] and synthetic circuits [31, 32] have been tested directly in *Escherichia coli*, whereas network motifs rest mainly on statistical enrichment [10, 29] and reviews [30] without resolving whether motifs reflect adaptive selection or neutral by-products [NEEDS SOURCE: evolutionary test of adaptive selection versus neutral by-products for network motifs].

### 35.5.2 What would change the verdict

Deep sequence models now span wide genomic windows: Enformer integrates up to 100 kb of DNA sequence to predict gene expression [75], and Borzoi predicts cell-type- and tissue-specific RNA-seq coverage across transcription, splicing and polyadenylation [79]. Yet benchmark tests expose clear limits. Perturbation evaluations show that Enformer misses causal distal-enhancer effects at medium to long distances [76], while tests on paired personal genomes and transcriptomes reveal limited accuracy and frequent errors in predicting the direction of cis-regulatory variant effects [77, 78].

Large-scale causal screens now interrogate regulatory wiring directly. CRISPRi-FlowFISH tested >3,500 potential enhancer–gene connections [81], multiplex dCas9-KRAB perturbation of 5,920 candidate enhancers identified 664 cis enhancer–gene pairs [82], and genome-scale Perturb-seq targeted all expressed genes across >2.5 million human cells [80]. Observational mapping lags far behind: across 220 gene–trait pairs anchored by coding variants, homeostatic eQTL colocalisation implicated only 8% of genes, transcription-wide association 2%, and regulatory annotations with distance 4% [83]. Revising these verdicts will require sequence models trained on richer perturbation datasets that accurately predict distal enhancer effects and personal-genome variant directions, alongside tests distinguishing selected function from biochemical activity.

## 35.6 Plants, crops and grapevine

### 35.6.1 Cis-regulatory variants in crop domestication

Many genetic changes underlying crop domestication reside in cis-regulatory elements, modifying expression level, developmental timing or tissue specificity without altering coding sequences [88]. Maize (*Zea mays* ssp. *mays*) provides a classic case: the domestication gene *teosinte branched1* (*tb1*) is expressed at twice the level of the teosinte allele [84]. This regulatory shift traces far upstream. A selective sweep of ≈60–90 kb upstream of *tb1* contains no predicted genes [85], and an upstream *Hopscotch* transposable-element insertion acts as an enhancer of *tb1* expression [86].

Other crops combine regulatory and coding changes. In rice, a single-nucleotide polymorphism in the 5′ regulatory region of *qSH1* caused loss of seed shattering [90], whereas coding mutations in *PROG1* drove the shift from prostrate wild rice to erect cultivated rice [92, 93]; in sorghum, promoter and intronic variants reduced shattering [91]. In tomato, cis-regulatory variation in *SP5G* promoted day-neutral flowering [95], and long-read sequencing of 100 tomato lines identified 238,490 structural variants [100]. Deliberate promoter editing puts this mechanism to work: CRISPR/Cas9 promoter edits in tomato generated quantitative variation in fruit size, inflorescence branching and plant architecture [89], while promoter editing of maize *CLE* genes increased grain-yield-related traits [99].

### 35.6.2 A retrotransposon insertion in a MYB gene and white grapes

Berry skin colour in cultivated grapevine (*Vitis vinifera*) depends on anthocyanin accumulation regulated by MYB transcription factors [101, 105]. In white *V. vinifera* cultivars, a retrotransposon-induced mutation in *VvmybA1* tracks with loss of pigmentation [101], and *Gret1* insertion into the *VvmybA1* promoter shows strong association with the white-fruited phenotype [104]. The inserted element silences transcription: in white berries, *VvMYBA1* is not transcribed because a retrotransposon sits in its promoter [102]. Across over 200 *V. vinifera* accessions, *Gret1* occupies the same site in white-fruited individuals, while excision-derived polymorphisms associate with red or pink fruit [104].

Yet the colour locus houses two adjacent regulators, *VvMYBA1* and *VvMYBA2*. All 55 white cultivars carried a *VvMYBA2* allele, suggesting a common origin for extant white cultivars [102]. Across 141 accessions, quantitative analysis showed that five polymorphisms distributed across *VvMybA1*, *VvMybA2* and *VvMybA3* explained 84% of berry anthocyanin variation [106]. White berries also arise independently through structural mutations. Deletion of functional alleles produced somatic white mutants such as Pinot Blanc [103] and Tempranillo Blanco [107], and large inversions at the berry-colour locus have driven convergent evolution [110]. Comparative ripening transcriptomes show greater variation among red cultivars than between red and white cultivars [108].

## 35.7 How to test it with public data

### 35.7.1 Data

The ENCODE data portal hosts over 13,000 datasets with curated metadata, unifying ENCODE, Roadmap Epigenomics, modENCODE and modERN [116]. Building on the 2012 ENCODE release [9], phase III added 5,992 experimental datasets and registered 926,535 human and 339,815 mouse candidate cis-regulatory elements via the SCREEN server [40]. Alongside it, the NIH Roadmap Epigenomics Consortium compiled 111 reference human epigenomes profiling histone modifications, DNA accessibility, DNA methylation and RNA expression across primary cells and tissues [41].

Population cohorts and single-cell atlases extend these reference maps. Geuvadis profiled mRNA and microRNA in lymphoblastoid cell lines from 462 individuals of the 1000 Genomes Project [121], while GTEx version 8 comprises 15,201 RNA-sequencing samples across 49 tissues from 838 postmortem donors [72]. At single-cell resolution, public references include the Human Cell Atlas framework [118], Tabula Sapiens (nearly 500,000 cells from 24 human tissues) [117], human fetal gene expression and chromatin-accessibility atlases across 15 organs [68, 120], and Tabula Muris [119].

### 35.7.2 Tools

Bulk regulatory assays depend on a standard toolchain. MACS calls ChIP-seq peaks by modelling tag shift sizes and local genomic biases with a dynamic Poisson distribution [125], DESeq2 tests differential RNA-seq counts [126], BEDTools compares and intersects genomic intervals [123], and deepTools2 handles normalisation, clustering and visualisation for deep-sequencing data [124]. For sequence motifs, JASPAR 2024 expands on JASPAR 2022 [129] by curating non-redundant transcription-factor binding profiles across taxa alongside genomic tracks and extraction tools [128]. FIMO scans DNA sequences with position-specific scoring matrices to compute *P*-values and *q*-values [127].

Single-cell workflows centre on SCANPY with ANNDATA [132] and on Seurat for spatial reconstruction, cross-dataset anchoring and weighted-nearest-neighbour multimodal integration [133, 134, 135], backed by benchmarked best-practice tutorials [136]. End-to-end single-cell chromatin-accessibility analysis runs in ArchR, which processes over 1.2 million cells in 8 h on a standard Unix laptop [130], and in Signac, which scales past 700,000 cells alongside Seurat [131]. Statistical fine-mapping tools prioritise candidate causal variants directly from GWAS summary statistics [137].

### 35.7.3 Analysis

Stratified LD score regression partitions complex-trait heritability across functional and cell-type-specific annotations from GWAS summary statistics [138]. Extending the method to continuous annotations showed that low-LD variants carry larger per-SNP heritability, roughly half explained by annotations such as DNase I hypersensitive sites [142]. Fine-mapping paired with chromatin marks narrows non-coding risk variants to active regulatory elements in relevant cell types [139, 141]. Across 21 autoimmune diseases, ∼90% of candidate causal variants were non-coding and ∼60% mapped to immune-cell enhancers [140].

Linking enhancers to target genes takes dedicated models. Applied across 131 human cell types and tissues, the activity-by-contact model trained on CRISPRi-FlowFISH perturbations [81] connected 5,036 GWAS signals to 2,249 unique genes across 72 traits [143]. At network scale, SCENIC infers transcription-factor regulons from scRNA-seq [144], SCENIC+ reconstructs enhancer-driven gene regulatory networks from joint accessibility and expression data [145], and CellOracle simulates in silico transcription-factor perturbations on multi-omic networks [146].

### 35.7.4 What would break the framework

The regulatory-annotation framework stands or falls on causal prediction. It would face serious challenge if biochemical marks and sequence models consistently failed to predict causal expression changes in native cells. Critics already argue that assigning function to 80% of the human genome contradicts less than 10% evolutionary conservation under purifying selection (Chapter 16) [60]. In human genetics, baseline eQTLs explain only a small fraction of GWAS signals [83, 147, 148]. Deep sequence models likewise show weak distal-enhancer capture [76] and poor accuracy on personal-genome expression variation [77, 78]. Systematic failure of genome-scale perturbations to confirm predicted enhancer–gene links would further undermine current regulatory maps.

## 35.8 Recent discoveries, 2015–2026

### 35.8.1 Single-cell atlases of regulation

The Human Cell Atlas proposed defining every human cell type through molecular profiles linked to location and morphology [118]. Tabula Sapiens profiled nearly 500,000 cells from 24 human tissues and organs, characterising more than 400 cell types alongside tissue-specific expression and cell-type-specific RNA splicing [117]. Single-nucleus RNA sequencing across eight archived frozen human tissues mapped both shared and tissue-resident cell populations and tied cell types to monogenic and complex disease genes [151]. In blood, weighted-nearest-neighbour analysis of 211,000 human peripheral blood mononuclear cells using up to 228 antibodies resolved lymphoid subpopulations multimodally [134].

Combinatorial indexing profiled single-cell RNA and chromatin accessibility across 15 human fetal organs [68, 120] and sampled around 2 million cells from 61 mouse embryos between gestation days 9.5 and 13.5, recovering hundreds of cell types and 56 developmental trajectories [150]. Parallel adult and embryonic atlases covered 20 mouse organs (>100,000 cells) [119], >90,000 zebrafish embryonic cells [152], the entire planarian *Schmidtea mediterranea* [153], almost 50,000 *Caenorhabditis elegans* larval cells [149], >80,000 lineage-resolved *C. elegans* embryonic cells [154], and >10,000 *Arabidopsis thaliana* root cells defining epidermal differentiation trajectories [155, 156].

Chromatin-accessibility atlases carried single-cell mapping directly to cis-regulatory elements. Profiling ∼100,000 cells across 13 adult mouse tissues catalogued ∼400,000 differentially accessible elements [69]. In humans, >1.3 million nuclei from 30 adult and 15 fetal tissues catalogued open chromatin across ∼1.2 million candidate cis-regulatory elements in 222 cell types [71].

### 35.8.2 Regulatory atlases across tissues

ENCODE phase III catalogued 926,535 human and 339,815 mouse candidate cis-regulatory elements [40]. DNase I footprinting across 243 human cell and tissue types resolved about 4.5 million transcription-factor footprints [45], while FANTOM5 CAGE data catalogued 27,919 human lncRNA genes across 1,829 samples and found that most intergenic lncRNAs originate from enhancers [65]. On the genetic side, GTEx version 8 mapped cis and trans expression and splicing QTLs across 15,201 RNA-sequencing samples from 49 tissues of 838 donors, finding regulatory associations for almost every gene [72]. Cross-population GWAS meta-analyses across 628,000 individuals identified ∼5,000 new loci for 220 phenotypes [122].

Yet most disease-associated non-coding variants show no detectable effect in standard adult postmortem eQTL surveys, potentially because relevant cell types or dynamic states were never sampled [147]. Across 220 gene–trait pairs anchored by coding variants, homeostatic eQTL colocalisation implicated only 8% of genes, transcription-wide association 2%, and regulatory annotations with distance 4% [83]. Systematic comparison explained much of this divide: cis-eQTLs cluster near transcription start sites of genes under relaxed selective constraint with simpler regulatory architectures, whereas GWAS hits lie farther from start sites near strongly constrained genes governed by complex multi-tissue regulation [148]. High-throughput perturbations now test candidate variants directly. Massively parallel reporter assays screened 32,373 eQTL and control variants to identify 842 expression-modulating alleles [159], saturation mutagenesis measured >30,000 substitutions and deletions across 20 disease-associated elements [158], and CRISPRi perturbations [81, 82] paired with activity-by-contact maps across 131 cell types linked 5,036 GWAS signals to 2,249 genes [143].

### 35.8.3 Sequence-to-expression deep models

Early deep-learning architectures focused on local sequence features: DeepBind modelled DNA- and RNA-binding protein specificities [164], DeepSEA predicted single-nucleotide chromatin effects [163], and Basset predicted DNase-seq accessibility across 164 cell types [165]. Later convolutional networks predicted cell-type-specific epigenetic and transcriptional profiles across chromosomes [162], while deep splice-junction predictors estimated that 9%–11% of pathogenic mutations in rare genetic disorders act via cryptic splicing [170]. Xpresso showed that promoter sequences and mRNA-stability features alone explained 59% and 71% of steady-state mRNA variation in human and mouse, respectively [166]. Base-resolution architectures then began extracting cis-regulatory syntax from sequence. BPNet uncovered soft syntax rules and helical periodicity of Nanog binding among pluripotency factors [161], DeepSTARR predicted developmental and housekeeping enhancer activity in *Drosophila melanogaster* S2 cells and designed functional synthetic enhancers [167], and neural networks trained on millions of random yeast promoters mapped promoter fitness surfaces and regulatory evolution [168].

Enformer integrated long-range interactions up to 100 kb, improving expression prediction and variant-effect scoring on natural variants and massively parallel reporter assays [75]. More recently, Borzoi predicted cell-type- and tissue-specific RNA-seq coverage across transcription, splicing and polyadenylation [79], and Nucleotide Transformer pre-trained DNA foundation models [169]. Independent benchmarks exposed sharp limits. Enformer captures promoter determinants yet misses causal distal-enhancer effects at medium to long distances [76], and four state-of-the-art models explain personal transcriptome variation across individuals poorly while frequently mispredicting the direction of cis-regulatory variant effects [77, 78].

![Figure 35.4](../figures/ch35/fig35_4_sequence_to_expression_models.png)

**Figure 35.4. Reference-genome versus personal-genome performance of sequence-to-expression deep models.** Panel (a) contrasts predicted and observed gene expression across genes on the reference genome for long-range sequence models integrating up to 100 kb. Panel (b) illustrates the drop in predictive accuracy and frequent direction-of-effect errors when evaluating cis-regulatory variants across individuals in paired personal genome and transcriptome cohorts. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch35_gene_regulation_figures.py`](../scripts/ch35_gene_regulation_figures.py).
Data source: [75, 76, 77, 78].

## 35.9 Common mistakes

Equating biochemical activity or open chromatin with selected regulatory function is a common error. ENCODE assigned biochemical functions to 80% of the human genome [9], yet evolutionary critics pointed out that less than 10% of the human genome shows conservation under purifying selection; biochemical activity alone does not establish selected biological function (Chapter 16) [60].

A second error is assuming that mRNA abundance predicts protein abundance. In *Escherichia coli*, single-cell mRNA and protein levels for the same gene showed no correlation [26]. In mammalian cells, protein abundance is controlled predominantly at translation, with no correlation between mRNA and protein half-lives [23], and transcript levels alone cannot predict protein levels across many scenarios, especially during dynamic transitions [25].

Treating an eQTL or GWAS association as proof of a causal regulatory mechanism is equally misleading. Most disease-associated variants sit inside putative regulatory regions yet show no detectable effect on gene expression [147]. Across 220 gene–trait pairs anchored by protein-coding variants, colocalisation implicated just 8% of genes as explaining GWAS associations through baseline expression [83], and cis-eQTLs and GWAS hits systematically favour distinct classes of genes and regulatory architectures [148].

Deleting a lncRNA locus does not by itself prove that the RNA transcript is functional. Genetic dissection of 12 lncRNA loci in mouse cell lines showed that 5 altered neighbouring gene expression in cis via promoter enhancer-like activity, transcription or splicing, without requiring the lncRNA transcript itself [61].

Reference-genome accuracy from a sequence model also fails to carry over to personal genomes or distal enhancers. Although Enformer predicts reference-genome expression well [75], perturbation benchmarks show that it largely ignores causal distal-enhancer effects [76].

## 35.10 Open questions

### 35.10.1 How well can sequence alone predict expression?

Current deep-learning models predict steady-state expression across genes on a reference genome with substantial accuracy. Enformer integrates up to 100 kb of sequence [75], Borzoi predicts tissue-specific RNA-seq coverage across transcription, splicing and polyadenylation [79], and Nucleotide Transformer pre-trains foundation models across 3,202 human and 850 multi-species genomes [169]. In simpler or local settings, models also capture causal syntax: DeepSTARR predicts enhancer activity in *Drosophila* S2 cells and designs synthetic enhancers [167].

For human personal genomes and distal regulation, the problem stays open. Testing Enformer against five deep perturbation assays showed that it captures promoter determinants while missing causal distal-enhancer effects at medium to long distances [76]. Benchmarks on paired personal genomes and transcriptomes likewise reveal limited accuracy across individuals and frequent errors in predicting the direction of cis-regulatory variant effects [77, 78]. Training and evaluating sequence models on larger endogenous perturbation datasets and diverse personal-genome cohorts could clarify how much causal regulatory logic sequence alone can capture.

### 35.10.2 Through which regulatory element does each GWAS variant act?

Connecting individual risk variants to their causal regulatory elements and target genes remains unresolved (Chapter 30). Although GTEx version 8 mapped cis and trans eQTLs for almost every gene across 49 human tissues [72], most disease-associated variants show no detectable effect in standard adult postmortem eQTL surveys [147]. Systematic comparison exposes why: cis-eQTLs cluster near transcription start sites of genes under relaxed selective constraint, whereas GWAS hits lie farther away near strongly constrained genes with complex multi-tissue regulatory architectures [148]. Even inside fine-mapped autoimmune loci, ∼60% of candidate causal variants fell in immune-cell enhancers, yet only 10–20% disrupted recognisable transcription-factor motifs [140].

Activity-by-contact maps across 131 cell types linked 5,036 GWAS signals to 2,249 genes [143], and CRISPRi screens directly test enhancer–gene pairs [81, 82] and gene perturbations [80]. Extending context-specific eQTL surveys and endogenous CRISPR perturbation maps into developmental and stimulated cell states could help resolve how non-coding GWAS variants act.

### 35.10.3 How many regulatory interactions are functional rather than noise?

Pervasive transcription in mammalian genomes produces thousands of long non-coding RNAs and bidirectional transcripts from enhancers and promoters, blurring the boundary between functional interactions and transcriptional noise [56, 58]. Catalogue-based studies argue for broad function. FANTOM5 CAGE profiling catalogued 27,919 human lncRNA genes and combined conservation, eQTL and trait-overlap evidence to identify 19,175 potentially functional lncRNAs [65], while reviews document roles for lncRNAs in chromatin modulation, nuclear bodies, translation and cis-regulation [57, 58, 66].

Functional screens and evolutionary analyses yield far smaller estimates. A CRISPRi screen of ∼17,000 lncRNAs across seven human cell lines found ∼500 affecting cell growth, mostly in a single cell type [67], and some putative lncRNAs encode functional micropeptides such as myoregulin [63] and SPAR [64]. Evolutionary critiques argue that biochemical activity vastly exceeds the less than 10% of the human genome under purifying selection (Chapter 16) [60] and propose junk as the appropriate null hypothesis for uncharacterised ncRNAs [59], while locus deletions remain hard to interpret in vivo [62]. Systematic perturbation frameworks that disentangle DNA-element effects, transcription itself and RNA-transcript activity across diverse cell types could help clarify what fraction of regulatory interactions is genuinely functional.

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 35.6](../figures/external/P_oswald_avery_1937.jpg)

**Figure 35.6.** Oswald T. Avery, 1937. The Avery–MacLeod–McCarty experiment showed that DNA is the genetic material. Photographer unknown; cropped from a Rockefeller Institute staff photograph, U.S. National Library of Medicine. Source: Wikimedia Commons. Licence: Public domain.

![Figure 35.7](../figures/external/P_francis_crick_1969.jpg)

**Figure 35.7.** Francis Crick lecturing in Mainz, Germany, 1969. Unknown author; Wellcome Collection. Source: Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Francis_Crick_1969.jpg. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

[1] Britten RJ, Davidson EH (1969) Gene Regulation for Higher Cells: A Theory. *Science* 165:349-357. https://doi.org/10.1126/science.165.3891.349
[2] Davidson EH, Erwin DH (2006) Gene Regulatory Networks and the Evolution of Animal Body Plans. *Science* 311:796-800. https://doi.org/10.1126/science.1113832
[3] Levine M, Cattoglio C, Tjian R (2014) Looping Back to Leap Forward: Transcription Enters a New Era. *Cell* 157:13-25. https://doi.org/10.1016/j.cell.2014.02.009
[4] Jacob F, Monod J (1961) Genetic regulatory mechanisms in the synthesis of proteins. *Journal of Molecular Biology* 3:318-356. https://doi.org/10.1016/s0022-2836(61)80072-7
[5] Crick F (1970) Central Dogma of Molecular Biology. *Nature* 227:561-563. https://doi.org/10.1038/227561a0
[6] Prusiner SB (1982) Novel Proteinaceous Infectious Particles Cause Scrapie. *Science* 216:136-144. https://doi.org/10.1126/science.6801762
[7] Lee RC, Feinbaum RL, Ambros V (1993) The C. elegans heterochronic gene lin-4 encodes small RNAs with antisense complementarity to lin-14. *Cell* 75:843-854. https://doi.org/10.1016/0092-8674(93)90529-y
[8] Fire A, Xu S, Montgomery MK, et al. (1998) Potent and specific genetic interference by double-stranded RNA in Caenorhabditis elegans. *Nature* 391:806-811. https://doi.org/10.1038/35888
[9] The ENCODE Project Consortium (2012) An integrated encyclopedia of DNA elements in the human genome. *Nature* 489:57-74. https://doi.org/10.1038/nature11247
[10] Milo R, Shen-Orr S, Itzkovitz S, et al. (2002) Network Motifs: Simple Building Blocks of Complex Networks. *Science* 298:824-827. https://doi.org/10.1126/science.298.5594.824
[11] Novick A, Weiner M (1957) ENZYME INDUCTION AS AN ALL-OR-NONE PHENOMENON. *Proceedings of the National Academy of Sciences* 43:553-566. https://doi.org/10.1073/pnas.43.7.553
[12] Brenner S, Jacob F, Meselson M (1961) An Unstable Intermediate Carrying Information from Genes to Ribosomes for Protein Synthesis. *Nature* 190:576-581. https://doi.org/10.1038/190576a0
[13] Monod J, Wyman J, Changeux JP (1965) On the nature of allosteric transitions: A plausible model. *Journal of Molecular Biology* 12:88-118. https://doi.org/10.1016/s0022-2836(65)80285-6
[14] Temin HM, Mizutani S (1970) Viral RNA-dependent DNA Polymerase: RNA-dependent DNA Polymerase in Virions of Rous Sarcoma Virus. *Nature* 226:1211-1213. https://doi.org/10.1038/2261211a0
[15] Baltimore D (1970) Viral RNA-dependent DNA Polymerase: RNA-dependent DNA Polymerase in Virions of RNA Tumour Viruses. *Nature* 226:1209-1211. https://doi.org/10.1038/2261209a0
[16] Kauffman SA (1969) Metabolic stability and epigenesis in randomly constructed genetic nets. *Journal of Theoretical Biology* 22:437-467. https://doi.org/10.1016/0022-5193(69)90015-0
[17] Oehler S, Eismann ER, Krämer H, et al. (1990) The three operators of the lac operon cooperate in repression. *The EMBO Journal* 9:973-979. https://doi.org/10.1002/j.1460-2075.1990.tb08199.x
[18] Kuhlman T, Zhang Z, Saier MH, et al. (2007) Combinatorial transcriptional control of the lactose operon of Escherichia coli. *Proceedings of the National Academy of Sciences* 104:6043-6048. https://doi.org/10.1073/pnas.0606717104
[19] Setty Y, Mayo AE, Surette MG, et al. (2003) Detailed map of a cis-regulatory input function. *Proceedings of the National Academy of Sciences* 100:7702-7707. https://doi.org/10.1073/pnas.1230759100
[20] Bintu L, Buchler NE, Garcia HG, et al. (2005) Transcriptional regulation by the numbers: models. *Current Opinion in Genetics & Development* 15:116-124. https://doi.org/10.1016/j.gde.2005.02.007
[21] Ozbudak EM, Thattai M, Lim HN, et al. (2004) Multistability in the lactose utilization network of Escherichia coli. *Nature* 427:737-740. https://doi.org/10.1038/nature02298
[22] Ingolia NT, Ghaemmaghami S, Newman JRS, et al. (2009) Genome-Wide Analysis in Vivo of Translation with Nucleotide Resolution Using Ribosome Profiling. *Science* 324:218-223. https://doi.org/10.1126/science.1168978
[23] Schwanhäusser B, Busse D, Li N, et al. (2011) Global quantification of mammalian gene expression control. *Nature* 473:337-342. https://doi.org/10.1038/nature10098
[24] Vogel C, Marcotte EM (2012) Insights into the regulation of protein abundance from proteomic and transcriptomic analyses. *Nature Reviews Genetics* 13:227-232. https://doi.org/10.1038/nrg3185
[25] Liu Y, Beyer A, Aebersold R (2016) On the Dependency of Cellular Protein Levels on mRNA Abundance. *Cell* 165:535-550. https://doi.org/10.1016/j.cell.2016.03.014
[26] Taniguchi Y, Choi PJ, Li GW, et al. (2010) Quantifying E. coli Proteome and Transcriptome with Single-Molecule Sensitivity in Single Cells. *Science* 329:533-538. https://doi.org/10.1126/science.1188308
[27] Buccitelli C, Selbach M (2020) mRNAs, proteins and the emerging principles of gene expression control. *Nature Reviews Genetics* 21:630-644. https://doi.org/10.1038/s41576-020-0258-4
[28] Raj A, van Oudenaarden A (2008) Nature, Nurture, or Chance: Stochastic Gene Expression and Its Consequences. *Cell* 135:216-226. https://doi.org/10.1016/j.cell.2008.09.050
[29] Shen-Orr SS, Milo R, Mangan S, et al. (2002) Network motifs in the transcriptional regulation network of Escherichia coli. *Nature Genetics* 31:64-68. https://doi.org/10.1038/ng881
[30] Alon U (2007) Network motifs: theory and experimental approaches. *Nature Reviews Genetics* 8:450-461. https://doi.org/10.1038/nrg2102
[31] Elowitz MB, Leibler S (2000) A synthetic oscillatory network of transcriptional regulators. *Nature* 403:335-338. https://doi.org/10.1038/35002125
[32] Gardner TS, Cantor CR, Collins JJ (2000) Construction of a genetic toggle switch in Escherichia coli. *Nature* 403:339-342. https://doi.org/10.1038/35002131
[33] Elowitz MB, Levine AJ, Siggia ED, et al. (2002) Stochastic Gene Expression in a Single Cell. *Science* 297:1183-1186. https://doi.org/10.1126/science.1070919
[34] Prusiner SB (1998) Prions. *Proceedings of the National Academy of Sciences* 95:13363-13383. https://doi.org/10.1073/pnas.95.23.13363
[35] Collinge J (2001) Prion Diseases of Humans and Animals: Their Causes and Molecular Basis. *Annual Review of Neuroscience* 24:519-550. https://doi.org/10.1146/annurev.neuro.24.1.519
[36] Shorter J, Lindquist S (2005) Prions as adaptive conduits of memory and inheritance. *Nature Reviews Genetics* 6:435-450. https://doi.org/10.1038/nrg1616
[37] Halfmann R, Jarosz DF, Jones SK, et al. (2012) Prions are a common mechanism for phenotypic inheritance in wild yeasts. *Nature* 482:363-368. https://doi.org/10.1038/nature10875
[38] Nishikura K (2010) Functions and Regulation of RNA Editing by ADAR Deaminases. *Annual Review of Biochemistry* 79:321-349. https://doi.org/10.1146/annurev-biochem-060208-105251
[39] Eisenberg E, Levanon EY (2018) A-to-I RNA editing — immune protector and transcriptome diversifier. *Nature Reviews Genetics* 19:473-490. https://doi.org/10.1038/s41576-018-0006-1
[40] The ENCODE Project Consortium, Abascal F, Acosta R, et al. (2020) Expanded encyclopaedias of DNA elements in the human and mouse genomes. *Nature* 583:699-710. https://doi.org/10.1038/s41586-020-2493-4
[41] Roadmap Epigenomics Consortium, Kundaje A, Meuleman W, et al. (2015) Integrative analysis of 111 reference human epigenomes. *Nature* 518:317-330. https://doi.org/10.1038/nature14248
[42] Thurman RE, Rynes E, Humbert R, et al. (2012) The accessible chromatin landscape of the human genome. *Nature* 489:75-82. https://doi.org/10.1038/nature11232
[43] Buenrostro JD, Giresi PG, Zaba LC, et al. (2013) Transposition of native chromatin for fast and sensitive epigenomic profiling of open chromatin, DNA-binding proteins and nucleosome position. *Nature Methods* 10:1213-1218. https://doi.org/10.1038/nmeth.2688
[44] Klemm SL, Shipony Z, Greenleaf WJ (2019) Chromatin accessibility and the regulatory epigenome. *Nature Reviews Genetics* 20:207-220. https://doi.org/10.1038/s41576-018-0089-8
[45] Vierstra J, Lazar J, Sandstrom R, et al. (2020) Global reference mapping of human transcription factor footprints. *Nature* 583:729-736. https://doi.org/10.1038/s41586-020-2528-x
[46] Jolma A, Yan J, Whitington T, et al. (2013) DNA-Binding Specificities of Human Transcription Factors. *Cell* 152:327-339. https://doi.org/10.1016/j.cell.2012.12.009
[47] Weirauch MT, Yang A, Albu M, et al. (2014) Determination and Inference of Eukaryotic Transcription Factor Sequence Specificity. *Cell* 158:1431-1443. https://doi.org/10.1016/j.cell.2014.08.009
[48] Lambert SA, Jolma A, Campitelli LF, et al. (2018) The Human Transcription Factors. *Cell* 172:650-665. https://doi.org/10.1016/j.cell.2018.01.029
[49] Heinz S, Benner C, Spann N, et al. (2010) Simple Combinations of Lineage-Determining Transcription Factors Prime cis-Regulatory Elements Required for Macrophage and B Cell Identities. *Molecular Cell* 38:576-589. https://doi.org/10.1016/j.molcel.2010.05.004
[50] Spitz F, Furlong EEM (2012) Transcription factors: from enhancer binding to developmental control. *Nature Reviews Genetics* 13:613-626. https://doi.org/10.1038/nrg3207
[51] Lee TI, Young RA (2013) Transcriptional Regulation and Its Misregulation in Disease. *Cell* 152:1237-1251. https://doi.org/10.1016/j.cell.2013.02.014
[52] Bartel DP (2018) Metazoan MicroRNAs. *Cell* 173:20-51. https://doi.org/10.1016/j.cell.2018.03.006
[53] Rinn JL, Kertesz M, Wang JK, et al. (2007) Functional Demarcation of Active and Silent Chromatin Domains in Human HOX Loci by Noncoding RNAs. *Cell* 129:1311-1323. https://doi.org/10.1016/j.cell.2007.05.022
[54] Guttman M, Amit I, Garber M, et al. (2009) Chromatin signature reveals over a thousand highly conserved large non-coding RNAs in mammals. *Nature* 458:223-227. https://doi.org/10.1038/nature07672
[56] Kopp F, Mendell JT (2018) Functional Classification and Experimental Dissection of Long Noncoding RNAs. *Cell* 172:393-407. https://doi.org/10.1016/j.cell.2018.01.011
[57] Statello L, Guo CJ, Chen LL, et al. (2021) Gene regulation by long non-coding RNAs and its biological functions. *Nature Reviews Molecular Cell Biology* 22:96-118. https://doi.org/10.1038/s41580-020-00315-9
[58] Mattick JS, Amaral PP, Carninci P, et al. (2023) Long non-coding RNAs: definitions, functions, challenges and recommendations. *Nature Reviews Molecular Cell Biology* 24:430-447. https://doi.org/10.1038/s41580-022-00566-8
[59] Palazzo AF, Lee ES (2015) Non-coding RNA: what is functional and what is junk? *Frontiers in Genetics* 6:2. https://doi.org/10.3389/fgene.2015.00002
[60] Graur D, Zheng Y, Price N, et al. (2013) On the Immortality of Television Sets: "Function" in the Human Genome According to the Evolution-Free Gospel of ENCODE. *Genome Biology and Evolution* 5:578-590. https://doi.org/10.1093/gbe/evt028
[61] Engreitz JM, Haines JE, Perez EM, et al. (2016) Local regulation of gene expression by lncRNA promoters, transcription and splicing. *Nature* 539:452-455. https://doi.org/10.1038/nature20149
[62] Bassett AR, Akhtar A, Barlow DP, et al. (2014) Considerations when investigating lncRNA function in vivo. *eLife* 3:e03058. https://doi.org/10.7554/elife.03058
[63] Anderson DM, Anderson KM, Chang CL, et al. (2015) A Micropeptide Encoded by a Putative Long Noncoding RNA Regulates Muscle Performance. *Cell* 160:595-606. https://doi.org/10.1016/j.cell.2015.01.009
[64] Matsumoto A, Pasut A, Matsumoto M, et al. (2017) mTORC1 and muscle regeneration are regulated by the LINC00961-encoded SPAR polypeptide. *Nature* 541:228-232. https://doi.org/10.1038/nature21034
[65] Hon CC, Ramilowski JA, Harshbarger J, et al. (2017) An atlas of human long non-coding RNAs with accurate 5′ ends. *Nature* 543:199-204. https://doi.org/10.1038/nature21374
[66] Gil N, Ulitsky I (2020) Regulation of gene expression by cis-acting long non-coding RNAs. *Nature Reviews Genetics* 21:102-117. https://doi.org/10.1038/s41576-019-0184-5
[67] Liu SJ, Horlbeck MA, Cho SW, et al. (2017) CRISPRi-based genome-scale identification of functional long noncoding RNA loci in human cells. *Science* 355:eaah7111. https://doi.org/10.1126/science.aah7111
[68] Domcke S, Hill AJ, Daza RM, et al. (2020) A human cell atlas of fetal chromatin accessibility. *Science* 370:eaba7612. https://doi.org/10.1126/science.aba7612
[69] Cusanovich DA, Hill AJ, Aghamirzaie D, et al. (2018) A Single-Cell Atlas of In Vivo Mammalian Chromatin Accessibility. *Cell* 174:1309-1324.e18. https://doi.org/10.1016/j.cell.2018.06.052
[70] Corces MR, Granja JM, Shams S, et al. (2018) The chromatin accessibility landscape of primary human cancers. *Science* 362:eaav1898. https://doi.org/10.1126/science.aav1898
[71] Zhang K, Hocker JD, Miller M, et al. (2021) A single-cell atlas of chromatin accessibility in the human genome. *Cell* 184:5985-6001.e19. https://doi.org/10.1016/j.cell.2021.10.024
[72] The GTEx Consortium, Aguet F, Anand S, et al. (2020) The GTEx Consortium atlas of genetic regulatory effects across human tissues. *Science* 369:1318-1330. https://doi.org/10.1126/science.aaz1776
[73] Buenrostro JD, Wu B, Litzenburger UM, et al. (2015) Single-cell chromatin accessibility reveals principles of regulatory variation. *Nature* 523:486-490. https://doi.org/10.1038/nature14590
[75] Avsec Ž, Agarwal V, Visentin D, et al. (2021) Effective gene expression prediction from sequence by integrating long-range interactions. *Nature Methods* 18:1196-1203. https://doi.org/10.1038/s41592-021-01252-x
[76] Karollus A, Mauermeier T, Gagneur J (2023) Current sequence-based models capture gene expression determinants in promoters but mostly ignore distal enhancers. *Genome Biology* 24:56. https://doi.org/10.1186/s13059-023-02899-9
[77] Sasse A, Ng B, Spiro AE, et al. (2023) Benchmarking of deep neural networks for predicting personal gene expression from DNA sequence highlights shortcomings. *Nature Genetics* 55:2060-2064. https://doi.org/10.1038/s41588-023-01524-6
[78] Huang C, Shuai RW, Baokar P, et al. (2023) Personal transcriptome variation is poorly explained by current genomic deep learning models. *Nature Genetics* 55:2056-2059. https://doi.org/10.1038/s41588-023-01574-w
[79] Linder J, Srivastava D, Yuan H, et al. (2025) Predicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation. *Nature Genetics* 57:949-961. https://doi.org/10.1038/s41588-024-02053-6
[80] Replogle JM, Saunders RA, Pogson AN, et al. (2022) Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq. *Cell* 185:2559-2575.e28. https://doi.org/10.1016/j.cell.2022.05.013
[81] Fulco CP, Nasser J, Jones TR, et al. (2019) Activity-by-contact model of enhancer–promoter regulation from thousands of CRISPR perturbations. *Nature Genetics* 51:1664-1669. https://doi.org/10.1038/s41588-019-0538-0
[82] Gasperini M, Hill AJ, McFaline-Figueroa JL, et al. (2019) A Genome-wide Framework for Mapping Gene Regulation via Cellular Genetic Screens. *Cell* 176:377-390.e19. https://doi.org/10.1016/j.cell.2018.11.029
[83] Connally NJ, Nazeen S, Lee D, et al. (2022) The missing link between genetic association and regulatory function. *eLife* 11:e74970. https://doi.org/10.7554/elife.74970
[84] Doebley J, Stec A, Hubbard L (1997) The evolution of apical dominance in maize. *Nature* 386:485-488. https://doi.org/10.1038/386485a0
[85] Clark RM, Linton E, Messing J, et al. (2004) Pattern of diversity in the genomic region near the maize domestication gene tb1. *Proceedings of the National Academy of Sciences* 101:700-707. https://doi.org/10.1073/pnas.2237049100
[86] Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
[88] Swinnen G, Goossens A, Pauwels L (2016) Lessons from Domestication: Targeting Cis-Regulatory Elements for Crop Improvement. *Trends in Plant Science* 21:506-515. https://doi.org/10.1016/j.tplants.2016.01.014
[89] Rodríguez-Leal D, Lemmon ZH, Man J, et al. (2017) Engineering Quantitative Trait Variation for Crop Improvement by Genome Editing. *Cell* 171:470-480.e8. https://doi.org/10.1016/j.cell.2017.08.030
[90] Konishi S, Izawa T, Lin SY, et al. (2006) An SNP Caused Loss of Seed Shattering During Rice Domestication. *Science* 312:1392-1396. https://doi.org/10.1126/science.1126410
[91] Lin Z, Li X, Shannon LM, et al. (2012) Parallel domestication of the Shattering1 genes in cereals. *Nature Genetics* 44:720-724. https://doi.org/10.1038/ng.2281
[92] Jin J, Huang W, Gao JP, et al. (2008) Genetic control of rice plant architecture under domestication. *Nature Genetics* 40:1365-1369. https://doi.org/10.1038/ng.247
[93] Tan L, Li X, Liu F, et al. (2008) Control of a key transition from prostrate to erect growth in rice domestication. *Nature Genetics* 40:1360-1364. https://doi.org/10.1038/ng.197
[95] Soyk S, Müller NA, Park SJ, et al. (2017) Variation in the flowering gene SELF PRUNING 5G promotes day-neutrality and early yield in tomato. *Nature Genetics* 49:162-168. https://doi.org/10.1038/ng.3733
[99] Liu L, Gallagher J, Arevalo ED, et al. (2021) Enhancing grain-yield-related traits by CRISPR–Cas9 promoter editing of maize CLE genes. *Nature Plants* 7:287-294. https://doi.org/10.1038/s41477-021-00858-5
[100] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
[101] Kobayashi S, Goto-Yamamoto N, Hirochika H (2004) Retrotransposon-Induced Mutations in Grape Skin Color. *Science* 304:982. https://doi.org/10.1126/science.1095011
[102] Walker AR, Lee E, Bogs J, et al. (2007) White grapes arose through the mutation of two similar and adjacent regulatory genes. *The Plant Journal* 49:772-785. https://doi.org/10.1111/j.1365-313x.2006.02997.x
[103] Yakushiji H, Kobayashi S, Goto-yamamoto N, et al. (2006) A Skin Color Mutation of Grapevine, from Black-Skinned Pinot Noir to White-Skinned Pinot Blanc, Is Caused by Deletion of the Functional VvmybA1 Allele. *Bioscience, Biotechnology, and Biochemistry* 70:1506-1508. https://doi.org/10.1271/bbb.50647
[104] This P, Lacombe T, Cadle-Davidson M, et al. (2007) Wine grape (Vitis vinifera L.) color associates with allelic variation in the domestication gene VvmybA1. *Theoretical and Applied Genetics* 114:723-730. https://doi.org/10.1007/s00122-006-0472-2
[105] Lijavetzky D, Ruiz-García L, Cabezas JA, et al. (2006) Molecular genetics of berry colour variation in table grape. *Molecular Genetics and Genomics* 276:427-435. https://doi.org/10.1007/s00438-006-0149-1
[106] Fournier-Level A, Le Cunff L, Gomez C, et al. (2009) Quantitative Genetic Bases of Anthocyanin Variation in Grape (Vitis vinifera L. ssp. sativa) Berry: A Quantitative Trait Locus to Quantitative Trait Nucleotide Integrated Study. *Genetics* 183:1127-1139. https://doi.org/10.1534/genetics.109.103929
[107] Carbonell-Bejerano P, Royo C, Torres-Pérez R, et al. (2017) Catastrophic Unbalanced Genome Rearrangements Cause Somatic Loss of Berry Color in Grapevine. *Plant Physiology* 175:786-801. https://doi.org/10.1104/pp.17.00715
[108] Massonnet M, Fasoli M, Tornielli GB, et al. (2017) Ripening Transcriptomic Program in Red and White Grapevine Varieties Correlates with Berry Skin Anthocyanin Accumulation. *Plant Physiology* 174:2376-2396. https://doi.org/10.1104/pp.17.00311
[110] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[116] Davis CA, Hitz BC, Sloan CA, et al. (2018) The Encyclopedia of DNA elements (ENCODE): data portal update. *Nucleic Acids Research* 46:D794-D801. https://doi.org/10.1093/nar/gkx1081
[117] The Tabula Sapiens Consortium, Jones RC, Karkanias J, et al. (2022) The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. *Science* 376:eabl4896. https://doi.org/10.1126/science.abl4896
[118] Regev A, Teichmann SA, Lander ES, et al. (2017) The Human Cell Atlas. *eLife* 6:e27041. https://doi.org/10.7554/elife.27041
[119] The Tabula Muris Consortium, et al. (2018) Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. *Nature* 562:367-372. https://doi.org/10.1038/s41586-018-0590-4
[120] Cao J, O’Day DR, Pliner HA, et al. (2020) A human cell atlas of fetal gene expression. *Science* 370:eaba7721. https://doi.org/10.1126/science.aba7721
[121] The Geuvadis Consortium, Lappalainen T, Sammeth M, et al. (2013) Transcriptome and genome sequencing uncovers functional variation in humans. *Nature* 501:506-511. https://doi.org/10.1038/nature12531
[122] Sakaue S, Kanai M, Tanigawa Y, et al. (2021) A cross-population atlas of genetic associations for 220 human phenotypes. *Nature Genetics* 53:1415-1424. https://doi.org/10.1038/s41588-021-00931-x
[123] Quinlan AR, Hall IM (2010) BEDTools: a flexible suite of utilities for comparing genomic features. *Bioinformatics* 26:841-842. https://doi.org/10.1093/bioinformatics/btq033
[124] Ramírez F, Ryan DP, Grüning B, et al. (2016) deepTools2: a next generation web server for deep-sequencing data analysis. *Nucleic Acids Research* 44:W160-W165. https://doi.org/10.1093/nar/gkw257
[125] Zhang Y, Liu T, Meyer CA, et al. (2008) Model-based Analysis of ChIP-Seq (MACS). *Genome Biology* 9:R137. https://doi.org/10.1186/gb-2008-9-9-r137
[126] Love MI, Huber W, Anders S (2014) Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. *Genome Biology* 15:550. https://doi.org/10.1186/s13059-014-0550-8
[127] Grant CE, Bailey TL, Noble WS (2011) FIMO: scanning for occurrences of a given motif. *Bioinformatics* 27:1017-1018. https://doi.org/10.1093/bioinformatics/btr064
[128] Rauluseviciute I, Riudavets-Puig R, Blanc-Mathieu R, et al. (2024) JASPAR 2024: 20th anniversary of the open-access database of transcription factor binding profiles. *Nucleic Acids Research* 52:D174-D182. https://doi.org/10.1093/nar/gkad1059
[129] Castro-Mondragon JA, Riudavets-Puig R, Rauluseviciute I, et al. (2022) JASPAR 2022: the 9th release of the open-access database of transcription factor binding profiles. *Nucleic Acids Research* 50:D165-D173. https://doi.org/10.1093/nar/gkab1113
[130] Granja JM, Corces MR, Pierce SE, et al. (2021) ArchR is a scalable software package for integrative single-cell chromatin accessibility analysis. *Nature Genetics* 53:403-411. https://doi.org/10.1038/s41588-021-00790-6
[131] Stuart T, Srivastava A, Madad S, et al. (2021) Single-cell chromatin state analysis with Signac. *Nature Methods* 18:1333-1341. https://doi.org/10.1038/s41592-021-01282-5
[132] Wolf FA, Angerer P, Theis FJ (2018) SCANPY: large-scale single-cell gene expression data analysis. *Genome Biology* 19:15. https://doi.org/10.1186/s13059-017-1382-0
[133] Satija R, Farrell JA, Gennert D, et al. (2015) Spatial reconstruction of single-cell gene expression data. *Nature Biotechnology* 33:495-502. https://doi.org/10.1038/nbt.3192
[134] Hao Y, Hao S, Andersen-Nissen E, et al. (2021) Integrated analysis of multimodal single-cell data. *Cell* 184:3573-3587.e29. https://doi.org/10.1016/j.cell.2021.04.048
[135] Stuart T, Butler A, Hoffman P, et al. (2019) Comprehensive Integration of Single-Cell Data. *Cell* 177:1888-1902.e21. https://doi.org/10.1016/j.cell.2019.05.031
[136] Luecken MD, Theis FJ (2019) Current best practices in single‐cell RNA‐seq analysis: a tutorial. *Molecular Systems Biology* 15:e8746. https://doi.org/10.15252/msb.20188746
[137] Schaid DJ, Chen W, Larson NB (2018) From genome-wide associations to candidate causal variants by statistical fine-mapping. *Nature Reviews Genetics* 19:491-504. https://doi.org/10.1038/s41576-018-0016-z
[138] ReproGen Consortium, Finucane HK, et al. (2015) Partitioning heritability by functional annotation using genome-wide association summary statistics. *Nature Genetics* 47:1228-1235. https://doi.org/10.1038/ng.3404
[139] Maurano MT, Humbert R, Rynes E, et al. (2012) Systematic Localization of Common Disease-Associated Variation in Regulatory DNA. *Science* 337:1190-1195. https://doi.org/10.1126/science.1222794
[140] Farh KKH, Marson A, Zhu J, et al. (2015) Genetic and epigenetic fine mapping of causal autoimmune disease variants. *Nature* 518:337-343. https://doi.org/10.1038/nature13835
[141] Trynka G, Sandor C, Han B, et al. (2013) Chromatin marks identify critical cell types for fine mapping complex trait variants. *Nature Genetics* 45:124-130. https://doi.org/10.1038/ng.2504
[142] Gazal S, Finucane HK, Furlotte NA, et al. (2017) Linkage disequilibrium–dependent architecture of human complex traits shows action of negative selection. *Nature Genetics* 49:1421-1427. https://doi.org/10.1038/ng.3954
[143] Nasser J, Bergman DT, Fulco CP, et al. (2021) Genome-wide enhancer maps link risk variants to disease genes. *Nature* 593:238-243. https://doi.org/10.1038/s41586-021-03446-x
[144] Aibar S, González-Blas CB, Moerman T, et al. (2017) SCENIC: single-cell regulatory network inference and clustering. *Nature Methods* 14:1083-1086. https://doi.org/10.1038/nmeth.4463
[145] Bravo González-Blas C, De Winter S, Hulselmans G, et al. (2023) SCENIC+: single-cell multiomic inference of enhancers and gene regulatory networks. *Nature Methods* 20:1355-1367. https://doi.org/10.1038/s41592-023-01938-4
[146] Kamimoto K, Stringa B, Hoffmann CM, et al. (2023) Dissecting cell identity via network inference and in silico gene perturbation. *Nature* 614:742-751. https://doi.org/10.1038/s41586-022-05688-9
[147] Umans BD, Battle A, Gilad Y (2021) Where Are the Disease-Associated eQTLs? *Trends in Genetics* 37:109-124. https://doi.org/10.1016/j.tig.2020.08.009
[148] Mostafavi H, Spence JP, Naqvi S, et al. (2023) Systematic differences in discovery of genetic effects on gene expression and complex traits. *Nature Genetics* 55:1866-1875. https://doi.org/10.1038/s41588-023-01529-1
[149] Cao J, Packer JS, Ramani V, et al. (2017) Comprehensive single-cell transcriptional profiling of a multicellular organism. *Science* 357:661-667. https://doi.org/10.1126/science.aam8940
[150] Cao J, Spielmann M, Qiu X, et al. (2019) The single-cell transcriptional landscape of mammalian organogenesis. *Nature* 566:496-502. https://doi.org/10.1038/s41586-019-0969-x
[151] Eraslan G, Drokhlyansky E, Anand S, et al. (2022) Single-nucleus cross-tissue molecular reference maps toward understanding disease gene function. *Science* 376:eabl4290. https://doi.org/10.1126/science.abl4290
[152] Wagner DE, Weinreb C, Collins ZM, et al. (2018) Single-cell mapping of gene expression landscapes and lineage in the zebrafish embryo. *Science* 360:981-987. https://doi.org/10.1126/science.aar4362
[153] Plass M, Solana J, Wolf FA, et al. (2018) Cell type atlas and lineage tree of a whole complex animal by single-cell transcriptomics. *Science* 360:eaaq1723. https://doi.org/10.1126/science.aaq1723
[154] Packer JS, Zhu Q, Huynh C, et al. (2019) A lineage-resolved molecular atlas of C. elegans embryogenesis at single-cell resolution. *Science* 365:eaax1971. https://doi.org/10.1126/science.aax1971
[155] Ryu KH, Huang L, Kang HM, et al. (2019) Single-Cell RNA Sequencing Resolves Molecular Relationships Among Individual Plant Cells. *Plant Physiology* 179:1444-1456. https://doi.org/10.1104/pp.18.01482
[156] Denyer T, Ma X, Klesen S, et al. (2019) Spatiotemporal Developmental Trajectories in the Arabidopsis Root Revealed Using High-Throughput Single-Cell RNA Sequencing. *Developmental Cell* 48:840-852.e5. https://doi.org/10.1016/j.devcel.2019.02.022
[158] Kircher M, Xiong C, Martin B, et al. (2019) Saturation mutagenesis of twenty disease-associated regulatory elements at single base-pair resolution. *Nature Communications* 10:3583. https://doi.org/10.1038/s41467-019-11526-w
[159] Tewhey R, Kotliar D, Park DS, et al. (2016) Direct Identification of Hundreds of Expression-Modulating Variants using a Multiplexed Reporter Assay. *Cell* 165:1519-1529. https://doi.org/10.1016/j.cell.2016.04.027
[161] Avsec Ž, Weilert M, Shrikumar A, et al. (2021) Base-resolution models of transcription-factor binding reveal soft motif syntax. *Nature Genetics* 53:354-366. https://doi.org/10.1038/s41588-021-00782-6
[162] Kelley DR, Reshef YA, Bileschi M, et al. (2018) Sequential regulatory activity prediction across chromosomes with convolutional neural networks. *Genome Research* 28:739-750. https://doi.org/10.1101/gr.227819.117
[163] Zhou J, Troyanskaya OG (2015) Predicting effects of noncoding variants with deep learning–based sequence model. *Nature Methods* 12:931-934. https://doi.org/10.1038/nmeth.3547
[164] Alipanahi B, Delong A, Weirauch MT, et al. (2015) Predicting the sequence specificities of DNA- and RNA-binding proteins by deep learning. *Nature Biotechnology* 33:831-838. https://doi.org/10.1038/nbt.3300
[165] Kelley DR, Snoek J, Rinn JL (2016) Basset: learning the regulatory code of the accessible genome with deep convolutional neural networks. *Genome Research* 26:990-999. https://doi.org/10.1101/gr.200535.115
[166] Agarwal V, Shendure J (2020) Predicting mRNA Abundance Directly from Genomic Sequence Using Deep Convolutional Neural Networks. *Cell Reports* 31:107663. https://doi.org/10.1016/j.celrep.2020.107663
[167] de Almeida BP, Reiter F, Pagani M, et al. (2022) DeepSTARR predicts enhancer activity from DNA sequence and enables the de novo design of synthetic enhancers. *Nature Genetics* 54:613-624. https://doi.org/10.1038/s41588-022-01048-5
[168] Vaishnav ED, de Boer CG, Molinet J, et al. (2022) The evolution, evolvability and engineering of gene regulatory DNA. *Nature* 603:455-463. https://doi.org/10.1038/s41586-022-04506-6
[169] Dalla-Torre H, Gonzalez L, Mendoza-Revilla J, et al. (2025) Nucleotide Transformer: building and evaluating robust foundation models for human genomics. *Nature Methods* 22:287-297. https://doi.org/10.1038/s41592-024-02523-z
[170] Jaganathan K, Kyriazopoulou Panagiotopoulou S, McRae JF, et al. (2019) Predicting Splicing from Primary Sequence with Deep Learning. *Cell* 176:535-548.e24. https://doi.org/10.1016/j.cell.2018.12.015
