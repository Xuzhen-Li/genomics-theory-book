# Chapter 16. Junk DNA and the ENCODE debate

**Status: A large non-functional fraction of the human genome Verified; the reading of ENCODE’s 80% biochemical activity as function Rejected.** Comparative genomics finds that about 5–11% of the human genome is under purifying selection, depending on method and on how fast functional sequence turns over. A corrected mutational-load calculation sets an upper limit of 15%, while a later analysis argued that any such bound depends strongly on the fitness effects of new mutations. Biochemical activity, such as transcription or protein binding, is common across most of the genome but does not by itself show that a sequence has a function that selection maintains. The exact functional fraction remains contested within the range set by these methods.

Related notes in this repository: [c-value-junk-dna](../../theories/c-value-junk-dna/THEORY.md), [selfish-dna](../../theories/selfish-dna/THEORY.md), [mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md), [drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md).

## 16.1 Statement and history

### 16.1.1 Statement of the theory

The idea that a large part of most eukaryotic genomes has no organism-level function rests on old observations and basic genetic principles, among them the C-value paradox (Chapter 15) and mutational load [1, 2]. In 1972 Ohno used “junk DNA” for sequences that do not encode a useful product, arguing that much of the genome is the remains of genes that have lost their original role [55]. In 1980 two papers in *Nature* argued that much repetitive DNA spreads because it is good at replicating itself within genomes, not because it helps the organism. Doolittle and Sapienza wrote that selection within genomes will produce DNAs whose only “function” is survival within genomes, such as transposable elements, so that no phenotypic function need be assigned to them [3]; Orgel and Crick called such DNA a parasite and examined it as the natural selection of preferred replicators [4]. A selected-effect function is a capacity that selection maintains; a causal-role activity is what a sequence does, whether or not selection maintains it [6, 56]. Whether a sequence has a function maintained by selection, or only spreads by its own replication, is the question that the rest of this chapter examines.

### 16.1.2 History and key papers

In 2012 the ENCODE Consortium mapped transcription, transcription factor binding, chromatin structure and histone modifications across the human genome and wrote that these data “enabled us to assign biochemical functions for 80% of the genome” [5]. It was one of many announcements of the demise of junk DNA [1]. Graur and colleagues replied that it contradicts estimates that less than 10% of the genome is conserved by purifying selection, and that it rests on the causal-role definition of function, applied inconsistently and with an emphasis on statistical sensitivity over specificity [6]. Doolittle asked how the number of ENCODE-style elements would scale in genomes much larger than ours, and argued that the likely answers are that ENCODE’s definition counts many sites that are not functional in the usual biological sense, or that the same functions are spread more diffusely in larger genomes [7]. Several ENCODE investigators later agreed that biochemically active regions cover a much larger fraction of the genome than evolutionarily conserved regions, and that biochemical, evolutionary and genetic evidence must be combined [8]. Brunet and Doolittle then argued that Kellis and colleagues had not distinguished causal-role activity from selected-effect function, and that better assays of activity cannot by themselves settle a disagreement about what “function” means [56]. Kellis and colleagues replied that biochemical catalogues include both selected-effect elements and causal-role elements, and that variation in both can affect human biology and disease [57].

In 2015, Palazzo and Lee noted that speculation has centred on genomic regions transcribed into RNA at low levels, advocating that in the absence of functional data the appropriate null hypothesis is that the RNA in question is junk [28]. In 2017 Graur used mutational load to argue that the functional fraction of the human genome cannot exceed 25%. A 2019 correction restored a factor of 2 omitted from the mean-fitness equation and revised the numerical ceiling to 15% [11, 58]. In 2020 Galeota-Sprung, Sniegowski and Ewens argued that a load bound based on an ideal mutation-free genotype is not empirically relevant, because such a genotype is vanishingly unlikely in a finite population, and that any load limit depends strongly on the selection coefficients of new deleterious mutations [59]. In 2020, an ENCODE perspective reported that the project launched in 2003 to map functional elements in the human genome and in its third phase generated nearly a million human and more than 300,000 mouse candidate cis-regulatory element (cCRE) annotations that may serve functional roles in regulating gene expression [29]. In 2024 Kuderna and colleagues aligned 239 primate genomes and identified regulatory elements constrained in primates but not across other placental mammals [60].

## 16.2 What the theory predicts

### 16.2.1 Function implies constraint

DNA with a function maintained by selection should accumulate fewer substitutions and indels than neutral DNA, so the constrained fraction estimates the selected-effect functional fraction [9, 10]. Constraint measured on a deep alignment of close relatives can recover lineage-specific selected sequence that a wider mammal alignment misses [10, 60].

### 16.2.2 Load limits function

With a fixed mutation rate, the number of new harmful mutations per generation grows with the functional fraction; a maximum tolerable fertility sets an upper limit (Figure 16.2) [11]. Under Graur’s model the mean fitness is w = (1 − 2 μ_del)^n, where μ_del is the deleterious mutation rate per functional site and n is the number of functional sites; replacement fertility 1/w cannot rise without bound [11, 58]. After the 2019 correction, that argument placed the ceiling at 15% [58]. Galeota-Sprung and colleagues instead compared the mean fitness with the fittest genotype likely to exist, and concluded that mutational load is unlikely to set a tight ceiling unless deleterious mutations have large effects [59].

### 16.2.3 Most of the genome is dispensable

Deleting large non-coding regions without conserved elements should often have no visible effect [12].

### 16.2.4 Junk is mostly repeat-derived

The non-functional fraction should consist largely of transposable elements and their remnants, some of which are co-opted [13, 14]. Compact plant genomes should carry few repeats, whereas large crop genomes should be dominated by transposable-element DNA (Figure 16.4) [61, 62, 63].

## 16.3 Evidence for

### 16.3.1 Constraint is a small fraction

PhastCons conserved elements cover about 3–8% of the human genome but much more of the compact genomes of *Drosophila* (37–53%), *Caenorhabditis elegans* (18–37%) and yeast (47–68%) [9]. With 29 mammals, at least 5.5% of the human genome is under purifying selection [15]. Allowing for turnover, Rands and colleagues estimated 8.2% (7.1–9.2%), and only 2.2% has kept constraint in both human and mouse since their divergence (Figure 16.1) [10]. With 240 mammal genomes, at least 332 million bases (about 10.7%) are constrained; of 101 million significantly constrained single bases, 80% lie outside protein-coding exons and half have no ENCODE annotation [16]. Using distinct definitions, fitCons scores indicate that 4.2–7.5% of human nucleotides influenced fitness since the human–chimpanzee divergence [30], 240-mammal single-base phyloP scores identify 3.3% as significantly constrained [35], and ExtRaINSIGHT estimates ~0.4–0.7% as ultraselected [33]. Kuderna and colleagues found that 3.1% of human bases were nominally constrained across 239 primates, compared with 7.1% across 240 mammals at the same phyloP threshold, and that primate phastCons elements cover 5.1% of the human genome (Figure 16.3) [60]. These percentages are not interchangeable: they count different units, use different alignments and apply different false-discovery thresholds.

### 16.3.2 Upper limit from load

For a constant population size, the extra fertility needed to offset mutational load depends on the number of functional sites, the mutation rate and the share of deleterious mutations. After correcting an omitted factor of 2, Graur concluded that the functional fraction cannot exceed 15% and is probably lower if positive epistasis among deleterious mutations is common (Figure 16.2) [11, 58]. The published 2017 abstract had given 25%; the corrected text is the figure used here [58].

### 16.3.3 Deletions

Mice homozygous for deletions of 1,511 kb and 845 kb of non-coding gene desert, together containing 1,243 sequences conserved between humans and rodents, were indistinguishable from wild type in morphology, reproductive fitness, growth and longevity [12].

### 16.3.4 Repeats

About half of the human genome is recognised as transposable elements by alignment to consensus sequences, and a more sensitive method suggests 66–69% is repetitive or repeat-derived [13].

### 16.3.5 ENCODE itself

The 2020 registry of candidate cis-regulatory elements, built from selected data types associated with gene regulation, contains 926,535 human elements covering 7.9% of the genome and 339,815 mouse elements covering 3.4% [17]. That registry is close to the constraint estimates in Figure 16.3 and far below the 80% biochemical-activity figure of 2012 [5, 17].

## 16.4 Evidence against, and difficulties

### 16.4.1 Turnover hides function

Functional elements that are short-lived or lineage-specific leave little long-lasting constraint, so pan-mammalian conservation underestimates function; about half of mouse constrained non-coding sequence is predicted not to be shared with rat [10, 18]. Kuderna and colleagues detected 111,318 DNase I hypersensitivity sites and 267,410 transcription-factor binding sites that are constrained in primates but not across other placental mammals, which is direct evidence that some selected regulatory sequence is lineage-specific [60].

### 16.4.2 Neutral reference

Constraint estimates assume that ancient transposon-derived reference sequences evolve neutrally; Pheasant and Mattick argued that this assumption may be wrong and that much more than 5% of the genome may be functional [19].

### 16.4.3 Co-option

Transposable elements provide enhancers, promoters, silencers and boundary elements [14], and 280,000 non-coding elements in the 29-mammal alignment were exapted from mobile elements [15]; some “junk” becomes function. In mammals, transposable elements can also modify 3D chromatin architecture and give rise to novel regulatory genes [47], and fusion with host exons could generate new vertebrate genes, such as the bat transcriptional regulator *KARABINER* [49].

### 16.4.4 What counts as function

Kellis and colleagues argued that biochemical, evolutionary and genetic approaches give complementary information [8]. Selected effect and causal role definitions answer different questions, and the debate is partly about words [6, 7, 56]. Kellis and colleagues accepted the distinction and argued that both classes of element can matter for human traits and disease [57]. Because enhancers and promoters regularly initiate bi-directional transcription, discerning functional non-coding transcripts from pervasive transcription remains a challenge [37], and Palazzo and Lee advocated treating an uncharacterised non-coding RNA as junk as the null hypothesis [28].

### 16.4.5 Load bounds depend on the fitness model

Galeota-Sprung and colleagues showed that the fitness of a genotype with no deleterious mutations is not a realistic reference point in a finite human population, and that the fitness of the fittest genotype likely to exist depends strongly on the selection coefficient s [59]. With s = 10^−2 they found little support for a tight load ceiling; with much smaller s the distribution of fitness becomes narrow. A load argument therefore cannot by itself close the functional-fraction question [59].

## 16.5 Status and reasoning

### 16.5.1 Status label and its reasons

**Large non-functional fraction: verified. ENCODE 80% as function: rejected.** Independent comparative methods put the constrained fraction of the human genome at about 5–11% [9, 10, 15, 16], the corrected mutational-load calculation caps it at 15% [11, 58], and large non-coding deletions can be harmless [12]. The 80% figure measures biochemical activity, not function maintained by selection; ENCODE’s own later registry covers 7.9% [8, 17]. Where the functional fraction lies within the range set by constraint and load, and how much is lineage-specific, remains open [10, 18, 59, 60]. Figure 16.3 shows that published estimates cluster well below 80% and that they are not one number.

### 16.5.2 What would change the verdict

Overturning the verdict that most of the human genome is non-functional would depend on evidence of purifying selection across most non-coding DNA, or of consistent fitness effects after deleting large non-conserved regions. Pheasant and Mattick argued that the neutral-reference assumption may be wrong [19], and short-lived or lineage-specific functional elements leave little long-lasting constraint [10, 18]. Single-base phyloP scores from 240 mammals identified 3.3% of the human genome as significantly constrained [35]. ExtRaINSIGHT estimated from the depletion of rare variants in 71,702 genomes that ~0.4–0.7% of the human genome is ultraselected [33]. A constraint map from 76,156 human genomes reported stronger average constraint in protein-coding than in non-coding sequences [36]. In zebrafish, deleting 25 selected long non-coding RNAs showed none was required for embryogenesis, viability or fertility [43]. A larger functional share is possible if the neutral-reference assumption fails or turnover hides lineage-specific function. A weaker load bound, as argued by Galeota-Sprung and colleagues, would widen the range still allowed by demography without by itself raising the constraint estimates [59].

## 16.6 Plants, crops and grapevine

### 16.6.1 Crucifers

In nine Brassicaceae genomes, at least 17% of the *Arabidopsis thaliana* genome appears to be under selection, nearly a quarter of it outside coding regions, much of it in about 90,000 conserved non-coding sequences that population genomics shows are under purifying selection [20]. As in animals, the compact genome has a larger constrained share than the human genome [9]. The sequenced *Arabidopsis* genome is about 125 Mb, and transposons account for at least 10% of it [61]. The bladderwort *Utricularia gibba* has an 82 Mb genome with about 28,500 genes, a typical plant gene number, and only 3% repetitive DNA, including retrotransposons that amount to about 2.5% of the genome [62]. A complex plant can therefore develop with little intergenic DNA. That observation supports the claim that most extra DNA in larger genomes is dispensable, while leaving open how much of the remaining non-coding sequence is under selection [1, 62].

### 16.6.2 Maize

The B73 maize genome is about 2.3 Gb, and nearly 85% of it is transposable elements [63]. Open chromatin (MNase-hypersensitive regions) covers less than 1% of the maize genome but explains about 40% of heritable variance in diverse traits, so less than 3% of the genome may account for most phenotypic variation [21]. Distal cis-regulatory elements act over long distances [22]. Across 13 plant species, distal regulatory elements are common, especially in large genomes, and most have been moved away from their genes by transposon proliferation, while some were created by transposons [23]. A Hopscotch transposon inserted in a regulatory region of tb1 acts as an enhancer and contributed to maize domestication [24]. More than 85% of the maize genome is ascribed to past transposition, with element families showing diverse survival strategies [50], and stable unmethylated DNA can reveal potentially expressed genes and cis-regulatory elements in crop genomes [52]. The annotated bread-wheat assembly assigned 14.066 Gb to chromosomes, and transposable elements account for 84.7% of that sequence, with similar shares in the A, B and D subgenomes [64]. A genome of that size can still carry a selected regulatory fraction, but the repeat share shows that most of the DNA is not gene sequence. Figure 16.4 places wheat and maize with high repeat content and *Utricularia* and *Arabidopsis* with low repeat content.

### 16.6.3 Grapevine

The 2007 draft assembly of PN40024 totalled 487 Mb, and repetitive or transposable-element sequence averaged 41.4% of that assembly [65]. The later gap-free reference is 494.87 Mb, and 66.47% of it is annotated as repetitive, of which transposable elements are 63.90% [25]. The rise in annotated repeats mainly reflects better recovery of centromeric and other repeat-rich sequence, not a biological expansion of the genome. In grapevine cultivars and their wild progenitors, strong purifying selection acts against structural variants, yet independent large inversions at the berry colour locus have driven convergent phenotypic evolution [53]. A catastrophic rearrangement deleting 313 genes caused somatic loss of berry colour in Tempranillo Blanco [54]. White grapes show how repeat DNA can matter: a retrotransposon insertion in *VvmybA1* is associated with loss of skin colour [26], and together with mutations in the adjacent *VvMYBA2* it underlies a common origin of white cultivars [27]. Such cases show co-option or damage by transposons, not that most repeats are functional.

## 16.7 How to test it with public data

### 16.7.1 Data

Relevant datasets include multi-species alignments (Zoonomia 240 mammals for human [16]; the 239-primate alignment of Kuderna and colleagues [60]; crucifer alignments for *Arabidopsis* [20]), ENCODE and plant chromatin accessibility maps [17, 23], plant genome assemblies with repeat annotations [25, 61, 62, 63, 64], and population variation for within-species constraint.

### 16.7.2 Tools

Useful tools include phastCons, GERP and phyloP for conservation [9], indel-based neutral models for turnover [10], and RepeatMasker for repeats [13].

### 16.7.3 Analysis

(1) Estimate the constrained fraction from alignments, and how it changes with the divergence of the species used [10, 60]. (2) Compare the overlap of biochemical annotations with constraint [8, 16]. (3) Compute the mutational load implied by a given functional fraction, using the corrected Graur equation and stating the assumed deleterious rate [11, 58]. (4) For a plant genome, report assembly size and the annotated repeat or transposable-element share from the same paper [25, 62, 63, 64]. The script [`scripts/ch16_junk_dna_figures.py`](../scripts/ch16_junk_dna_figures.py) does the human load calculation (Figure 16.2). The script [`scripts/fig16_3_functional_fraction_estimates.py`](../scripts/fig16_3_functional_fraction_estimates.py) draws the published human estimates (Figure 16.3). The script [`scripts/fig16_4_plant_genome_repeat_content.py`](../scripts/fig16_4_plant_genome_repeat_content.py) draws genome size against repeat content for five plants (Figure 16.4).

### 16.7.4 What would break the theory

The theory would be broken by evidence that most of the genome is under selection, for example deletions of large non-conserved regions with consistent fitness effects, or population data showing purifying selection across most non-coding DNA.

## 16.8 Recent discoveries, 2015–2026

### 16.8.1 Evolutionary constraint maps against biochemical activity

In its third phase, ENCODE generated nearly a million human and more than 300,000 mouse candidate cis-regulatory element annotations from marks such as open chromatin, histone modifications and transcription factor binding sites that may serve functional roles in regulating gene expression [29]. The Zoonomia Project assembled 131 eutherian mammal genomes, all but 9 previously uncharacterised, and aligned 240 species representing more than 80% of mammalian families [34]. Single-base phyloP scores from 240 mammals identified 3.3% of the human genome as significantly constrained and likely functional, with stronger enrichment for variants explaining common disease heritability than other functional annotations [35]. Kuderna and colleagues then built a 239-species primate alignment, found 3.1% of human bases nominally constrained across primates and 7.1% across 240 mammals at the same phyloP threshold, and identified 111,318 DNase I hypersensitivity sites and 267,410 transcription-factor binding sites with primate-specific constraint [60]. Those primate-specific elements were enriched for human variants that affect gene expression and complex traits [60].

Other selection-based methods define distinct quantities. Gulko and colleagues clustered positions by ENCODE fingerprints in three human cell types and estimated fitness-consequence (fitCons) probabilities from polymorphism and divergence, indicating that 4.2–7.5% of human nucleotides influenced fitness since the human–chimpanzee divergence and suggesting limited impact of recent turnover on functional content [30]. Within humans, gnomAD aggregated 125,748 exomes and 15,708 genomes to classify protein-coding genes by tolerance to inactivation using 443,769 high-confidence predicted loss-of-function variants [32]. For non-coding DNA, a sequence constraint map from 11,257 human whole genomes and 16,384 heptamers differed substantially from interspecies conservation, placed regulatory elements among the most constrained regions, and showed up to 52-fold enrichment for known pathogenic variants over unconstrained regions (21-fold over the genome average) [31]. A map from 76,156 gnomAD genomes (Gnocchi) reported stronger average constraint in coding than non-coding sequences, with constrained non-coding regions enriched for known regulatory elements and complex-trait disease variants [36]. Measuring rare-variant depletion (“ultraselection”) across 71,702 gnomAD genomes, ExtRaINSIGHT estimated that ~0.4–0.7% of the human genome is ultraselected, implying ~0.26–0.51 strongly deleterious mutations per generation [33]. These quantities are defined differently, and comparing each of them with biochemical annotations could help clarify how selected function relates to active chromatin.

### 16.8.2 The functional share of long non-coding RNAs

Pervasive transcription generates numerous long non-coding RNAs (lncRNAs), while enhancers and promoters regularly initiate bi-directional transcription, making it difficult to discern functional transcripts within a vast transcriptome [37]. Present-day lncRNA annotations also face trade-offs between quality and size that long-read sequencing technologies promise to improve [39]. Palazzo and Lee questioned assuming that low-level non-coding transcripts are functional simply because they exist, advocating that in the absence of functional data the appropriate null hypothesis is that the RNA in question is junk [28].

Observational atlases and experimental perturbations address different questions across species, cell types and assays. Integrating FANTOM5 CAGE data across 1,829 human primary cell and tissue samples, Hon and colleagues mapped 27,919 human lncRNA genes, reported that most intergenic lncRNAs originate from enhancers rather than promoters, and combined expression, genetic and conservation data to identify 19,175 potentially functional human lncRNAs [38]. Across seven organs in seven species (human, rhesus macaque, mouse, rat, rabbit, opossum and chicken), Sarropoulos and colleagues found approximately 15,000 to 35,000 candidate lncRNAs per species, most showing species specificity, with a developmental transition towards more lineage- and organ-specific transcripts [40]. Experimentally, a CRISPRi screen of ~17,000 lncRNAs across seven human cell lines found ~500 influencing cell growth, suggesting biological function, often limited to just one cell type [41]. In human dermal fibroblasts, antisense knockdown of 285 lncRNAs paired with CAGE molecular phenotyping highlighted functional roles for *ZNF213-AS1* and *lnc-KHDC3L-2* [42]. By contrast, CRISPR-Cas9 deletion of 25 selected zebrafish lncRNAs altered transcription of neighbouring genes in some mutants, yet none was required for embryogenesis, viability or fertility; at *lnc-phox2bb*, abnormal development resulted from removing putative DNA regulatory elements rather than the transcript itself [43]. A 2021 review reported that lncRNAs can modulate chromatin function, nuclear bodies, cytoplasmic mRNA stability and translation, and signalling pathways [44]. Because atlases, human cell-line screens and zebrafish knockouts test distinct assays and organisms, transcript-specific perturbations across broader contexts could help clarify what share of lncRNAs is functional.

### 16.8.3 Transposable elements as a source of regulatory elements

Transposable elements (TEs) are major components of eukaryotic genomes whose impact on genome evolution, function and disease remains intensely interrogated [46]. Chuong, Elde and Feschotte described TEs as a prolific source of tightly regulated, biochemically active non-coding elements, such as transcription factor-binding sites and non-coding RNAs, arguing that host–TE conflicts facilitate co-option into host gene-regulatory networks while noting the difficulty of interpreting phenotypic effects [45]. In mammals, where TEs comprise about half of the genome, sequences capable of recruiting host transcription machinery may affect host transcription after transposition ceases, donating enhancers and promoters, modifying 3D chromatin architecture and giving rise to novel regulatory genes including non-coding RNAs and transcription factors [47].

Empirical work documents regulatory novelty and family-level diversity across lineages. In liver from six primate species analysed with H3K27ac and H3K4me1 ChIP-seq and RNA-seq, 63% of tested human cis-regulatory elements showed similar activity across species and only 16% of conserved elements overlapped TEs, whereas newly evolved elements were enriched in young TEs (including LTRs and SVAs) that significantly affected gene expression [48]. In luciferase reporter assays across 69 TE subfamilies in that study, 95.6% could act as transcriptional activators or repressors [48]. Fusion between TEs and host exons could also generate new functional vertebrate genes: the bat gene *KARABINER* arose by this process and retains part of the TE, allowing its protein to bind across the genome as a transcriptional regulator [49]. In maize, where more than 85% of the genome stems from past transposition and individual insertions have been causally linked to dramatic phenotypic changes, family-level modelling of intact TEs revealed diverse survival strategies rather than a single homogeneous class [50]. None of these studies shows that most TE DNA is functional, and because biochemical activity in chromatin or reporter assays differs from function maintained by selection, measuring organismal fitness effects of TE-derived elements could help clarify how often co-option is adaptive.

## 16.9 Common mistakes

- Equating biochemical activity with function [6, 8, 56].
- Treating “junk” as a claim that no non-coding DNA matters; the claim concerns most, not all [1, 55].
- Using conservation across distant species as the full functional fraction, ignoring turnover [18, 60].
- Reading a transposon insertion of large effect, such as those at tb1 or the grape colour locus, as evidence that most repeats are functional [24, 26].
- Quoting Graur’s uncorrected 25% ceiling after the 2019 correction to 15% [11, 58].
- Treating every published percentage in Figure 16.3 as the same quantity [10, 16, 30, 33, 35, 60].

## 16.10 Open questions

### 16.10.1 How much functional DNA is lineage-specific and missed by conservation?

Pan-mammalian conservation misses short-lived elements: only 2.2% of the human genome keeps constraint in both human and mouse [10], and turnover hides lineage-specific function [10, 18]. Yet fitCons scores suggest recent turnover has had limited impact on human functional content [30], whereas a constraint map from 11,257 human genomes differs substantially from interspecies conservation [31] and a 76,156-genome map reported constrained non-coding regions enriched for known regulatory elements [36]. Kuderna and colleagues found thousands of regulatory elements constrained in primates but not across other placental mammals [60]. Comparing within-species constraint maps with multi-species alignments could help clarify how much lineage-specific DNA is under selection.

### 16.10.2 How should function be defined so that biochemical and evolutionary data can be compared?

Activity and constraint differ: counting active sites can include regions without selected function [7], whereas combining biochemical, evolutionary and genetic evidence was advocated [8]. Brunet and Doolittle argued that causal-role activity and selected-effect function answer different questions [56], and Kellis and colleagues accepted that distinction while defending the biomedical use of both classes of element [57]. ENCODE’s third phase annotated nearly a million human candidate cis-regulatory elements that may serve functional roles in regulating gene expression [29]; pervasive transcription makes it difficult to discern functional non-coding transcripts [37], and Palazzo and Lee advocated treating an uncharacterised non-coding RNA as junk in the absence of functional data [28]. Explicit frameworks linking biochemical marks to selected effects would clarify how such datasets should be compared.

### 16.10.3 In large crop genomes such as maize, what fraction of non-coding DNA is under selection?

In maize, open chromatin covers less than 1% of the genome yet explains about 40% of heritable trait variance [21], while transposons moved most distal plant regulatory elements away from their genes and created some [23]. Nearly 85% of the B73 maize genome is transposable elements [63], and 84.7% of the assembled bread-wheat genome is transposable elements [64]. 26 maize lines show high gene-content variation across the pan-genome [51]. Single-tissue unmethylated DNA can reveal potentially expressed genes and cis-regulatory elements in crop genomes [52]. Pairing such maps with population constraint data could help clarify what fraction of maize or wheat non-coding DNA is under selection.

### 16.10.4 In clonal grapevine, are new transposon insertions an important source of variation among clones?

The gap-free grapevine reference is 494.87 Mb and 66.47% repetitive [25], and a retrotransposon insertion in *VvmybA1* is associated with loss of skin colour [26]. In clonally propagated grapevines, structural variants accrue as recessive heterozygotes despite strong purifying selection against them [53], whereas somatic loss of berry colour in Tempranillo Blanco stemmed from a catastrophic rearrangement deleting 313 genes [54]. Comparing somatic transposon insertions with other structural rearrangements across clonal populations could help clarify how much clonal variation new insertions generate.

### 16.10.5 What share of the genome is functional by a selection-based definition?

The estimates below are defined differently from one another (Figure 16.3). Multi-species alignments found about 3–8% of the human genome conserved with phastCons [9], at least 5.5% constrained across 29 mammals [15], 8.2% when turnover is allowed for [10] and at least 10.7% constrained across 240 mammals [16]. Single-base phyloP scores from 240 mammals identified 3.3% as significantly constrained [35]. Across 239 primates, 3.1% of bases were nominally constrained and primate phastCons elements covered 5.1% [60]. fitCons scores indicate that 4.2–7.5% of human nucleotides influenced fitness since the human–chimpanzee divergence [30], and ExtRaINSIGHT estimates ~0.4–0.7% as ultraselected [33]. The corrected mutational-load calculation caps the functional fraction at 15% [11, 58], while Galeota-Sprung and colleagues argued that the load ceiling depends on the fitness effects of new mutations [59]. A constraint map from 76,156 human genomes reported stronger average constraint in coding than in non-coding sequences [36]. Combining such whole-genome maps with turnover models could help settle where the selected fraction lies.

### 16.10.6 How many long non-coding RNAs are functional?

Transcriptome surveys catalogued 27,919 human lncRNA genes in FANTOM5 [38] and approximately 15,000 to 35,000 candidate lncRNAs per species across seven species [40]. Annotations still face trade-offs between quality and size that long-read sequencing promises to improve [39]. Combining expression, genetic and conservation data identifies 19,175 potentially functional human lncRNAs [38]. In experimental tests, ~500 of ~17,000 tested lncRNAs influenced growth across seven human cell lines, often in just one cell type [41], 285 were knocked down with molecular phenotyping in human dermal fibroblasts [42], and none of 25 deleted zebrafish lncRNAs was required for embryogenesis, viability or fertility [43]. Enhancers and promoters regularly initiate bi-directional transcription [37], and Palazzo and Lee advocated treating an uncharacterised non-coding RNA as junk when functional data are absent [28]. Perturbations separating RNA effects from DNA elements across more tissues could help clarify how many lncRNAs are functional.

### 16.10.7 How should function be assigned to an element that is active but not conserved?

Biochemically active regions cover far more of the genome than conserved sequences [8]. ENCODE’s third phase annotated nearly a million human candidate cis-regulatory elements [29], and its 2020 registry contains 926,535 human elements covering 7.9% of the genome [17]. Transposable elements provide enhancers, promoters, silencers and boundary elements [14]. Transposable elements are a prolific source of biochemically active non-coding sequences whose co-option may be facilitated by host–TE conflict [45], and can donate mammalian enhancers and promoters or modify 3D chromatin architecture [47]. In liver from six primate species, newly evolved cis-regulatory elements were enriched in young transposable elements, and 95.6% of tested transposable elements, drawn from 69 subfamilies, can function as either transcriptional activators or repressors in luciferase reporter assays [48]. Pairing within-species selection signals with endogenous genetic perturbations in relevant cell types could help clarify when non-conserved active elements carry selected function.

## Figures

![Figure 16.1](../figures/ch16/published/rands2014_fig3.png)

**Figure 16.1.** Constraint and turnover for different classes of human functional element. A. The total quantities of constrained sequence estimated for the present day by extrapolation for different element types. B. The estimated rate of turnover (b parameter) for different types of constrained element. Reproduced unchanged from Rands CM, Meader S, Ponting CP, Lunter G (2014) 8.2% of the human genome is constrained: variation in rates of turnover across functional element classes in the human lineage. *PLoS Genetics* 10:e1004525, Figure 3. https://doi.org/10.1371/journal.pgen.1004525. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 16.2](../figures/ch16/fig16_2_mutational_load_limit.png)

**Figure 16.2.** (a) Births per woman needed to keep a population at constant size against the functional fraction of the human genome, when each zygote receives U = 2Gufp new deleterious mutations (G = 3.1 × 10⁹ bp, u = 1.2 × 10⁻⁸ per bp per generation, p the share of mutations in functional DNA that are deleterious) and mean fitness is exp(−U). Dashed lines mark the 8.2% under constraint [10] and ENCODE’s 80% [5]. (b) Reading the curve and its assumptions. A calculation in the spirit of Graur (2017); made with [`scripts/ch16_junk_dna_figures.py`](../scripts/ch16_junk_dna_figures.py); it is deterministic. The 15% ceiling used in the text is the value after Graur’s 2019 correction [58].

![Figure 16.3](../figures/ch16/fig16_3_functional_fraction_estimates.png)

**Figure 16.3.** Published estimates and bounds on the functional or constrained share of the human genome. Points are single published values; the diamond is Rands and colleagues’ 8.2% estimate with its 7.1–9.2% interval; bars are published ranges without a quoted midpoint; open circles with arrows are lower bounds. The dashed line marks ENCODE’s 2012 biochemical-activity figure of 80% [5]. Drawn for this book from the estimates in [5, 9, 10, 11, 15, 16, 17, 30, 33, 35, 58, 60]; made with [`scripts/fig16_3_functional_fraction_estimates.py`](../scripts/fig16_3_functional_fraction_estimates.py).

![Figure 16.4](../figures/ch16/fig16_4_plant_genome_repeat_content.png)

**Figure 16.4.** Genome size against annotated repeat or transposable-element content for five plants. *Utricularia gibba*, 82 Mb and 3% repeats [62]; *Arabidopsis thaliana*, 125 Mb and at least 10% transposons, plotted at that lower bound [61]; *Vitis vinifera*, 494.87 Mb and 66.47% repeats [25]; *Zea mays*, 2.3 Gb and nearly 85% transposable elements, plotted at 85% [63]; *Triticum aestivum*, 14.066 Gb assigned to chromosomes and 84.7% transposable elements [64]. Drawn for this book; made with [`scripts/fig16_4_plant_genome_repeat_content.py`](../scripts/fig16_4_plant_genome_repeat_content.py).

## References

1. Palazzo AF, Gregory TR (2014) The Case for Junk DNA. *PLoS Genetics* 10:e1004351. https://doi.org/10.1371/journal.pgen.1004351
2. Eddy SR (2012) The C-value paradox, junk DNA and ENCODE. *Current Biology* 22:R898-R899. https://doi.org/10.1016/j.cub.2012.10.002
3. Doolittle WF, Sapienza C (1980) Selfish genes, the phenotype paradigm and genome evolution. *Nature* 284:601-603. https://doi.org/10.1038/284601a0
4. Orgel LE, Crick FHC (1980) Selfish DNA: the ultimate parasite. *Nature* 284:604-607. https://doi.org/10.1038/284604a0
5. The ENCODE Project Consortium (2012) An integrated encyclopedia of DNA elements in the human genome. *Nature* 489:57-74. https://doi.org/10.1038/nature11247
6. Graur D, Zheng Y, Price N, et al. (2013) On the immortality of television sets: “function” in the human genome according to the evolution-free gospel of ENCODE. *Genome Biology and Evolution* 5:578-590. https://doi.org/10.1093/gbe/evt028
7. Doolittle WF (2013) Is junk DNA bunk? A critique of ENCODE. *Proceedings of the National Academy of Sciences* 110:5294-5300. https://doi.org/10.1073/pnas.1221376110
8. Kellis M, Wold B, Snyder MP, et al. (2014) Defining functional DNA elements in the human genome. *Proceedings of the National Academy of Sciences* 111:6131-6138. https://doi.org/10.1073/pnas.1318948111
9. Siepel A, Bejerano G, Pedersen JS, et al. (2005) Evolutionarily conserved elements in vertebrate, insect, worm, and yeast genomes. *Genome Research* 15:1034-1050. https://doi.org/10.1101/gr.3715005
10. Rands CM, Meader S, Ponting CP, et al. (2014) 8.2% of the human genome is constrained: variation in rates of turnover across functional element classes in the human lineage. *PLoS Genetics* 10:e1004525. https://doi.org/10.1371/journal.pgen.1004525
11. Graur D (2017) An Upper Limit on the Functional Fraction of the Human Genome. *Genome Biology and Evolution* 9:1880-1885. https://doi.org/10.1093/gbe/evx121
12. Nóbrega MA, Zhu Y, Plajzer-Frick I, et al. (2004) Megabase deletions of gene deserts result in viable mice. *Nature* 431:988-993. https://doi.org/10.1038/nature03022
13. de Koning APJ, Gu W, Castoe TA, et al. (2011) Repetitive Elements May Comprise Over Two-Thirds of the Human Genome. *PLoS Genetics* 7:e1002384. https://doi.org/10.1371/journal.pgen.1002384
14. Sundaram V, Wysocka J (2020) Transposable elements as a potent source of diverse cis-regulatory sequences in mammalian genomes. *Philosophical Transactions of the Royal Society B: Biological Sciences* 375:20190347. https://doi.org/10.1098/rstb.2019.0347
15. Lindblad-Toh K, Garber M, Zuk O, et al. (2011) A high-resolution map of human evolutionary constraint using 29 mammals. *Nature* 478:476-482. https://doi.org/10.1038/nature10530
16. Christmas MJ, Kaplow IM, Genereux DP, et al. (2023) Evolutionary constraint and innovation across hundreds of placental mammals. *Science* 380:eabn3943. https://doi.org/10.1126/science.abn3943
17. The ENCODE Project Consortium (2020) Expanded encyclopaedias of DNA elements in the human and mouse genomes. *Nature* 583:699-710. https://doi.org/10.1038/s41586-020-2493-4
18. Ponting CP, Hardison RC (2011) What fraction of the human genome is functional? *Genome Research* 21:1769-1776. https://doi.org/10.1101/gr.116814.110
19. Pheasant M, Mattick JS (2007) Raising the estimate of functional human sequences. *Genome Research* 17:1245-1253. https://doi.org/10.1101/gr.6406307
20. Haudry A, Platts AE, Vello E, et al. (2013) An atlas of over 90,000 conserved noncoding sequences provides insight into crucifer regulatory regions. *Nature Genetics* 45:891-898. https://doi.org/10.1038/ng.2684
21. Rodgers-Melnick E, Vera DL, Bass HW, et al. (2016) Open chromatin reveals the functional maize genome. *Proceedings of the National Academy of Sciences* 113:E3177-E3185. https://doi.org/10.1073/pnas.1525244113
22. Ricci WA, Lu Z, Ji L, et al. (2019) Widespread long-range cis-regulatory elements in the maize genome. *Nature Plants* 5:1237-1249. https://doi.org/10.1038/s41477-019-0547-0
23. Lu Z, Marand AP, Ricci WA, et al. (2019) The prevalence, evolution and chromatin signatures of plant regulatory elements. *Nature Plants* 5:1250-1259. https://doi.org/10.1038/s41477-019-0548-z
24. Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
25. Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10:uhad061. https://doi.org/10.1093/hr/uhad061
26. Kobayashi S, Goto-Yamamoto N, Hirochika H (2004) Retrotransposon-Induced Mutations in Grape Skin Color. *Science* 304:982-982. https://doi.org/10.1126/science.1095011
27. Walker AR, Lee E, Bogs J, et al. (2007) White grapes arose through the mutation of two similar and adjacent regulatory genes. *The Plant Journal* 49:772-785. https://doi.org/10.1111/j.1365-313X.2006.02997.x
28. Palazzo AF, Lee ES (2015) Non-coding RNA: what is functional and what is junk? *Frontiers in Genetics* 6. https://doi.org/10.3389/fgene.2015.00002
29. The ENCODE Project Consortium, Abascal F, Acosta R, et al. (2020) Perspectives on ENCODE. *Nature* 583:693-698. https://doi.org/10.1038/s41586-020-2449-8
30. Gulko B, Hubisz MJ, Gronau I, et al. (2015) A method for calculating probabilities of fitness consequences for point mutations across the human genome. *Nature Genetics* 47:276-283. https://doi.org/10.1038/ng.3196
31. di Iulio J, Bartha I, Wong EHM, et al. (2018) The human noncoding genome defined by genetic diversity. *Nature Genetics* 50:333-337. https://doi.org/10.1038/s41588-018-0062-7
32. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
33. Dukler N, Mughal MR, Ramani R, et al. (2022) Extreme purifying selection against point mutations in the human genome. *Nature Communications* 13. https://doi.org/10.1038/s41467-022-31872-6
34. Zoonomia Consortium, Genereux DP, Serres A, et al. (2020) A comparative genomics multitool for scientific discovery and conservation. *Nature* 587:240-245. https://doi.org/10.1038/s41586-020-2876-6
35. Sullivan PF, Meadows JRS, Gazal S, et al. (2023) Leveraging base-pair mammalian constraint to understand genetic variation and human disease. *Science* 380. https://doi.org/10.1126/science.abn2937
36. Chen S, Francioli LC, Goodrich JK, et al. (2024) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0
37. Kopp F, Mendell JT (2018) Functional Classification and Experimental Dissection of Long Noncoding RNAs. *Cell* 172:393-407. https://doi.org/10.1016/j.cell.2018.01.011
38. Hon CC, Ramilowski JA, Harshbarger J, et al. (2017) An atlas of human long non-coding RNAs with accurate 5′ ends. *Nature* 543:199-204. https://doi.org/10.1038/nature21374
39. Uszczynska-Ratajczak B, Lagarde J, Frankish A, et al. (2018) Towards a complete map of the human long non-coding RNA transcriptome. *Nature Reviews Genetics* 19:535-548. https://doi.org/10.1038/s41576-018-0017-y
40. Sarropoulos I, Marin R, Cardoso-Moreira M, et al. (2019) Developmental dynamics of lncRNAs across mammalian organs and species. *Nature* 571:510-514. https://doi.org/10.1038/s41586-019-1341-x
41. Liu SJ, Horlbeck MA, Cho SW, et al. (2017) CRISPRi-based genome-scale identification of functional long noncoding RNA loci in human cells. *Science* 355. https://doi.org/10.1126/science.aah7111
42. Ramilowski JA, Yip CW, Agrawal S, et al. (2020) Functional annotation of human long noncoding RNAs via molecular phenotyping. *Genome Research* 30:1060-1072. https://doi.org/10.1101/gr.254219.119
43. Goudarzi M, Berg K, Pieper LM, et al. (2019) Individual long non-coding RNAs have no overt functions in zebrafish embryogenesis, viability and fertility. *eLife* 8. https://doi.org/10.7554/elife.40815
44. Statello L, Guo CJ, Chen LL, et al. (2021) Gene regulation by long non-coding RNAs and its biological functions. *Nature Reviews Molecular Cell Biology* 22:96-118. https://doi.org/10.1038/s41580-020-00315-9
45. Chuong EB, Elde NC, Feschotte C (2017) Regulatory activities of transposable elements: from conflicts to benefits. *Nature Reviews Genetics* 18:71-86. https://doi.org/10.1038/nrg.2016.139
46. Bourque G, Burns KH, Gehring M, et al. (2018) Ten things you should know about transposable elements. *Genome Biology* 19. https://doi.org/10.1186/s13059-018-1577-z
47. Fueyo R, Judd J, Feschotte C, et al. (2022) Roles of transposable elements in the regulation of mammalian transcription. *Nature Reviews Molecular Cell Biology* 23:481-497. https://doi.org/10.1038/s41580-022-00457-y
48. Trizzino M, Park Y, Holsbach-Beltrame M, et al. (2017) Transposable elements are the primary source of novelty in primate gene regulation. *Genome Research* 27:1623-1633. https://doi.org/10.1101/gr.218149.116
49. Cosby RL, Judd J, Zhang R, et al. (2021) Recurrent evolution of vertebrate transcription factors by transposase capture. *Science* 371. https://doi.org/10.1126/science.abc6405
50. Stitzer MC, Anderson SN, Springer NM, et al. (2021) The genomic ecosystem of transposable elements in maize. *PLOS Genetics* 17:e1009768. https://doi.org/10.1371/journal.pgen.1009768
51. Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
52. Crisp PA, Marand AP, Noshay JM, et al. (2020) Stable unmethylated DNA demarcates expressed genes and their cis-regulatory space in plant genomes. *Proceedings of the National Academy of Sciences* 117:23991-24000. https://doi.org/10.1073/pnas.2010250117
53. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
54. Carbonell-Bejerano P, Royo C, Torres-Pérez R, et al. (2017) Catastrophic Unbalanced Genome Rearrangements Cause Somatic Loss of Berry Color in Grapevine. *Plant Physiology* 175:786-801. https://doi.org/10.1104/pp.17.00715
55. Ohno S (1972) So much "junk" DNA in our genome. *Brookhaven Symposia in Biology* 23:366-370. No DOI. Bibliographic details checked against PubMed PMID 5065367.
56. Brunet TDP, Doolittle WF (2014) Getting “function” right. *Proceedings of the National Academy of Sciences* 111:E3365. https://doi.org/10.1073/pnas.1409762111
57. Kellis M, Wold B, Snyder MP, et al. (2014) Reply to Brunet and Doolittle: Both selected effect and causal role elements can influence human biology and disease. *Proceedings of the National Academy of Sciences* 111:E3366. https://doi.org/10.1073/pnas.1410434111
58. Graur D (2019) Corrigendum to: “An Upper Limit on the Functional Fraction of the Human Genome”. *Genome Biology and Evolution* 11:3158. https://doi.org/10.1093/gbe/evz231
59. Galeota-Sprung B, Sniegowski P, Ewens W (2020) Mutational Load and the Functional Fraction of the Human Genome. *Genome Biology and Evolution* 12:273-281. https://doi.org/10.1093/gbe/evaa040
60. Kuderna LFK, Ulirsch JC, Rashid S, et al. (2024) Identification of constrained sequence elements across 239 primate genomes. *Nature* 625:735-742. https://doi.org/10.1038/s41586-023-06798-8
61. The Arabidopsis Genome Initiative (2000) Analysis of the genome sequence of the flowering plant Arabidopsis thaliana. *Nature* 408:796-815. https://doi.org/10.1038/35048692
62. Ibarra-Laclette E, Lyons E, Hernández-Guzmán G, et al. (2013) Architecture and evolution of a minute plant genome. *Nature* 498:94-98. https://doi.org/10.1038/nature12132
63. Schnable PS, Ware D, Fulton RS, et al. (2009) The B73 Maize Genome: Complexity, Diversity, and Dynamics. *Science* 326:1112-1115. https://doi.org/10.1126/science.1178534
64. The International Wheat Genome Sequencing Consortium (IWGSC), Appels R, Eversole K, et al. (2018) Shifting the limits in wheat research and breeding using a fully annotated reference genome. *Science* 361:eaar7191. https://doi.org/10.1126/science.aar7191
65. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
