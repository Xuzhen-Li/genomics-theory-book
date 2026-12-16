# Chapter 30. Missing heritability and the omnigenic model

**Status: The gap between genome-wide significant hits and family-based heritability, Verified; most of that gap is hidden in many variants of small effect, Verified (largely closed for human height); rare variants and inflated family estimates as the remaining gap, Partly verified; the omnigenic model of core and peripheral genes, Contested.** Twin and family studies estimated high heritability for many human traits, but the first genome-wide association studies (GWAS) found variants that explained only a small part of it. This gap was called missing heritability. The omnigenic model proposes why associations are spread across most of the genome: regulatory networks are so interconnected that almost every gene expressed in a relevant cell type affects a small set of core genes.

Related notes in this repository: [infinitesimal-polygenic](../../theories/infinitesimal-polygenic/THEORY.md), [rockman-qtn-versus-polygenes](../../theories/rockman-qtn-versus-polygenes/THEORY.md), [berg-coop-polygenic-adaptation](../../theories/berg-coop-polygenic-adaptation/THEORY.md), [lande-1975-mutation-maintained-va](../../theories/lande-1975-mutation-maintained-va/THEORY.md), [missing-heritability-omnigenic](../../theories/missing-heritability-omnigenic/THEORY.md).

## 30.1 Statement and history

### 30.1.1 Statement of the theory

Heritability, introduced by Wright and Fisher as an estimable population parameter, remains key to the response to selection and to the prediction of disease risk [2]. The infinitesimal model, in which a trait is the sum of very many small effects, has a long history in quantitative genetics and can be justified as the limit of a Mendelian model with many loci [3]. When the first GWAS appeared, the genetic components expected for common traits and diseases were not found [4]. Hundreds of associated variants explained only a small proportion of familial clustering, and the remaining, missing heritability became a question in its own right [5]. Two families of explanation followed. Either GWAS lacked the power to find many weak effects and missed rare variants, or family studies overestimated heritability through genetic interactions, shared environment or violated assumptions [6]. Multiple methods have been developed to estimate narrow-sense heritability, h², using single-nucleotide polymorphisms (SNPs) in unrelated individuals from array, imputed or whole-genome sequence data [41]. Simulations based on real whole-genome sequences show that such SNP-heritability estimates can be highly sensitive to assumptions about the frequencies, effect sizes and linkage disequilibrium of underlying causal variants [41]. Over its first decade, the GWAS design facilitated discoveries in population and complex-trait genetics, disease biology and translation towards new therapeutics, with studies in the following decade predicted to use millions of imputed array samples and hundreds of thousands of whole-genome sequences [39].

### 30.1.2 History and key papers

Fisher interpreted the correlation between relatives under Mendelian inheritance, introduced the variance as the measure of variability and ascribed fractions of the total variance to its causes [1]. For height, by 2010 about 40 variants had been identified that together explained about 5% of variation, against a twin heritability of about 80% [6]. In 2017 Boyle, Li and Pritchard proposed the omnigenic model: association signals are spread across most of the genome, including near many genes without an obvious link to disease, because all genes expressed in disease-relevant cells can affect the functions of core genes, and most heritability comes from genes outside core pathways [7]. Liu, Li and Pritchard then gave a formal model in which weak trans-eQTL effects of peripheral genes act through the expression of core genes [8]. In their 2019 formal model, genetic contributions partition into direct core-gene effects and indirect peripheral trans effects; if core genes tend to be co-regulated, peripheral variation can be amplified until weak trans effects drive nearly all genetic variance [8].

## 30.2 What the theory predicts

### 30.2.1 Heritability hidden, not missing

If most heritability lies in many small effects, all SNPs fitted together should explain much more variance than significant hits, and hits should capture more heritability as samples grow (Figure 30.2) [9, 10]. Estimators binning SNPs by allele frequency and linkage disequilibrium are less sensitive to causal-architecture assumptions [41], while a closed-form biobank-scale estimator is robust across genetic architectures in analytical results and simulations [42].

### 30.2.2 Rare variants

If causal variants are rarer than array SNPs, whole-genome sequence data should recover heritability missed by arrays [11, 12]. Consistent with negative selection, low-frequency variants in low linkage disequilibrium show enriched heritability, especially when protein-altering [11], and sufficiently large samples can uncover rare and low-frequency coding variants of moderate-to-large effect in polygenic human phenotypes [40].

### 30.2.3 Inflated denominators

If family estimates are inflated by interactions or shared environment, methods that avoid those biases should give lower heritability (Figure 30.1) [13, 14].

### 30.2.4 Omnigenic architecture

If the omnigenic model holds, association signals should cover most of the genome, and most heritability should come from genes outside core pathways [7, 8]. Interconnected regulatory networks are proposed to make all genes expressed in disease-relevant cells liable to affect core gene function [7]; stratified LD score regression detected heritability enrichment near tissue-specifically expressed genes for 34 of 48 traits [53].

## 30.3 Evidence for

### 30.3.1 All SNPs together

Fitting 294,831 SNPs in 3,925 unrelated people explained 45% of the variance in height; most of the heritability was not missing but had not been detected because individual effects were too small to pass stringent tests [9]. The approach was made available in the GCTA software [15]. For six diseases, phenotype correlation–genotype correlation regression estimated that common variants explain 41–68% of heritability (mean 60%) [16]. In a simulation comparison using real whole-genome sequences, methods that bin SNPs by minor allele frequency and linkage disequilibrium proved less sensitive to architectural assumptions and confounding across array, imputed and sequence data [41].

### 30.3.2 Height as a test case

In 253,288 people, 697 significant variants explained one-fifth of the heritability of height, while all common variants together captured 60%, pointing to thousands of causal variants [10]. In 5.4 million people, 12,111 independent significant SNPs accounted for nearly all common SNP heritability of height; they cluster in 7,209 segments covering about 21% of the genome [17]. Out of sample in European-ancestry populations, those 12,111 SNPs explained 40% of phenotypic variance versus 45% for all HapMap 3 SNPs [17]; 83 coding variants of 0.1–4.8% minor-allele frequency reached effects up to 2 centimetres per allele [40].

### 30.3.3 Polygenicity, not confounding

LD Score regression showed that polygenicity accounts for most of the inflation of test statistics in many large GWAS [18]. For schizophrenia, at least 71% of 1-Mb regions harbour at least one risk variant [19]. In 28 traits in the UK Biobank, on average 6% of SNPs had nonzero effects, together explaining 22% of phenotypic variance [20]. Across 32 GWAS, normal-mixture modelling showed wide diversity in polygenicity: psychiatric and mental-health traits appeared most polygenic, with a continuum of small effects, whereas most other traits, including major chronic diseases, involved clusters of distinct effect magnitudes [43].

### 30.3.4 Rare variants

Whole-genome sequence data on 25,465 unrelated people gave heritability of 0.68 for height and 0.30 for body mass index, with enrichment for low-frequency variants in low linkage disequilibrium; rare variants are a major source of the still-missing heritability [11]. Across 22 traits in 394,783 UK Biobank exomes, rare coding burden explained 1.3% (s.e. = 0.03%) of phenotypic variance on average [44]; 454,787 UK Biobank exomes found 564 trait-associated genes, with 91% of rare-variant associations independent of common-variant signals [45].

### 30.3.5 Biased family estimates

Relatedness disequilibrium regression in 54,888 Icelanders with both parents genotyped, which avoids most environmental bias, estimated heritability at 55.4% for height and 17.0% for educational attainment, suggesting that some other estimates are inflated by environmental effects (Figure 30.1) [14]. Alleles that parents do not transmit still affect the child; for educational attainment, the effect of the nontransmitted polygenic score was 29.9% of that of the transmitted score [21]. In a GWAS of educational attainment in about 3 million individuals, direct effects controlling for parental polygenic indices accounted for roughly half the polygenic index’s association with educational attainment and other phenotypes, alongside strong mate-pair assortment [62].

### 30.3.6 A cross with full power

In a large yeast cross, detected loci explained nearly the entire additive contribution to heritable variation for 46 traits [22].

### 30.3.7 Selection flattens architectures

Negative selection purges large-effect mutations in critical regions and leaves common associations spread over thousands of less critical regions; heritability is spread about four times more evenly among common than among low-frequency SNPs [23]. Signatures of negative selection appear in 23 of 28 traits [20], in line with models in which variants affecting a trait also affect fitness [12, 24]. Across 33 traits, selective constraint also prevented functionally important regions from harbouring common SNPs with greatly increased causal effect sizes [23]; the 23 UK Biobank traits showing negative-selection signatures included reproductive, cardiovascular and anthropometric traits and educational attainment [20].

## 30.4 Evidence against, and difficulties

### 30.4.1 Interactions and the denominator

Estimates of total heritability assume no epistasis; under interaction models total heritability may be much smaller, and 80% of the missing heritability for Crohn’s disease could be due to interactions if the disease involves three pathways [13]. Against this, additive variance typically accounts for over half, and often close to 100%, of genetic variance [25]; in twin data on 17,804 traits, 69% of traits fit a model with additive genetic variation only [26]. In the yeast cross, gene–gene interactions contributed from near zero to about 50% of heritability, depending on the trait [22].

### 30.4.2 SNP heritability has its own biases

SNP-based estimates can be highly sensitive to uneven linkage disequilibrium among SNPs, with bias up or down depending on the architecture [27]. Restricted maximum likelihood underestimates the heritability due to common variants in case–control designs [16]. Whole-genome sequence simulations confirm strong sensitivity to assumptions about causal-variant frequency, effect size and linkage disequilibrium [41], and across 22 UK Biobank traits existing biobank-scale methods differed by up to 30% from a closed-form architecture-independent estimator [42].

### 30.4.3 Core genes are hard to find

The omnigenic model assumes a relatively small number of core genes for each disease; it may underestimate biological complexity, and the search for core genes should not guide experimental design [28]. The genes with the most critical biological effects often differ from those with the strongest common-variant associations [23]. Moreover, currently identified cis-eQTLs explain only a small fraction of GWAS signals; GWAS and cis-eQTL hits are systematically different in distance to transcription start sites, selective constraint and regulatory complexity, implying bias towards different types of variant [47].

### 30.4.4 Large-effect candidate genes did not replicate

Eighteen historical candidate genes for depression, each studied ten or more times, showed no clear association in samples of 62,138 to 443,264 people, and were no more associated with depression than other genes [29].

### 30.4.5 Transferability

The 12,111 height SNPs explain about 40% of phenotypic variance in people of European ancestry but only about 10–20% in other ancestries [17], and the omnigenic model has been used to explain why polygenic scores transfer poorly between populations [30]. Across 2008–2017, 67% of polygenic-scoring studies used exclusively European-ancestry participants and 3.8% studied African, Hispanic or Indigenous cohorts [55]; available polygenic risk scores are several times more accurate in European-ancestry individuals than in other ancestries [54].

## 30.5 Status and reasoning

### 30.5.1 Status label and its reasons

**The gap: verified.** Early GWAS hits explained a small share of family-based heritability [5, 6]. **Hidden in many small effects: verified,** because all SNPs together explain far more variance than hits [9, 16], polygenicity rather than confounding inflates test statistics [18], and for height the gap with common SNP heritability has closed [10, 17]. **Rare variants and biased family estimates as the remaining gap: partly verified** [11, 14, 21]; interactions are possible but the data point to mainly additive variance [13, 25, 26]. **Omnigenic model: contested.** Highly spread associations are well established [19, 20], but the specific split into a few core and many peripheral genes is debated [8, 23, 28].

### 30.5.2 What would change the verdict

The conclusion that most missing heritability lies in many small effects would be weakened if very large GWAS stopped gaining variance explained well below SNP-heritability, or if within-family designs confirmed high twin estimates while sequence data added nothing. Across 22 UK Biobank traits, rare coding variant burden explained 1.3% (s.e. = 0.03%) of phenotypic variance on average, indicating a modest coding contribution to missing heritability [44]. For regulatory mechanisms, systematic differences between GWAS and cis-eQTL hits imply bias towards different variant types, supporting complementary functional approaches alongside new eQTL studies [47]. Meanwhile, polygenic score accuracy declines along the genetic ancestry continuum, with a Pearson correlation of −0.95 with genetic distance across 84 traits [58].

## 30.6 Plants, crops and grapevine

### 30.6.1 Architectures differ

In *Arabidopsis*, a GWAS of 107 phenotypes found many common alleles of major effect, unlike human GWAS, although population structure made true associations hard to separate from false ones [31]. In maize, nearly a million plants of 5,000 recombinant inbred lines showed no single large-effect locus for flowering time but numerous small-effect loci, and a simple additive model predicted flowering time accurately [32]. In 517 rice landraces, loci found for 14 agronomic traits explained about 36% of phenotypic variance on average [33].

### 30.6.2 Genomic prediction

Breeders do not need to find each locus. In simulations, estimating the effects of about 50,000 marker haplotypes together with Bayesian methods predicted genetic values with an accuracy of 0.85, against 0.32 when only the biggest effects were included [34].

### 30.6.3 Grapevine

In a panel of 279 grapevine cultivars phenotyped for 127 traits, denser markers increased the share of genetic variance explained by SNPs, 489 reliable loci were found, and prediction accuracy exceeded 0.42 for half of the response variables [35]. Across populations, genomic prediction of cross means reached an average predictive ability of 0.6, and within crosses 0.26 [36]. Including structural variants from a grapevine pangenome raised estimated heritability by 22.78% on average [37]; in a heterozygous clonal crop, part of the hidden heritability may lie in variants that SNP arrays do not tag.

## 30.7 How to test it with public data

### 30.7.1 Data

Publicly available resources include GWAS summary statistics for height and other traits [10, 17], individual-level data from biobanks and family cohorts [11, 14], and public plant panels [31, 33, 35].

### 30.7.2 Tools

Software used for these analyses includes PLINK for association and quality control [38], GCTA for SNP heritability [15], LD-weighted kinship methods [27], LD Score regression [18] and genomic prediction models [34].

### 30.7.3 Analysis

(1) Compare the variance explained by significant hits with SNP heritability from all SNPs [9]. (2) Check that test statistic inflation is due to polygenicity, not stratification [18]. (3) Compare heritability from array SNPs, sequence data and within-family designs [11, 14]. (4) Partition heritability among gene sets to test whether a few core genes carry a large share [7, 23]. The script [`scripts/ch30_missing_heritability_figures.py`](../scripts/ch30_missing_heritability_figures.py) shows how the share of heritability in significant hits depends on sample size and the number of causal variants (Figure 30.2).

### 30.7.4 What would refute it

The hidden-heritability explanation would be refuted by very large GWAS whose hits stop gaining heritability far below SNP heritability, or by within-family designs that confirm high twin estimates while sequence data add nothing.

## 30.8 Recent discoveries, 2015–2026

### 30.8.1 Saturation of common-variant GWAS and the contribution of rare variants

In 2014, a GWAS of 253,288 individuals found 697 significant variants explaining one-fifth of adult height heritability while all common variants captured 60% [10]. By 2022, a GWAS of 5.4 million individuals of diverse ancestries showed that 12,111 independent SNPs accounted for nearly all common SNP-based heritability of height, clustering in 7,209 non-overlapping segments averaging around 90 kb across about 21% of the genome [17]. Out of sample, these SNPs explained 40% of phenotypic variance in European-ancestry populations (45% for HapMap 3 SNPs) versus around 10–20% (14–24%) in other ancestries, indicating saturation for European-ancestry populations while further research is needed in other ancestries [17]. Across 32 GWAS, normal-mixture modelling predicted that sample sizes needed to capture most GWAS heritability range from a few hundred thousand to multiple millions, depending on effect-size distributions [43]. Sequence-based simulations showed SNP-heritability estimators are sensitive to frequency, effect-size and linkage disequilibrium assumptions, although methods binning SNPs by minor allele frequency and linkage disequilibrium are less sensitive [41], and across 22 UK Biobank traits existing biobank-scale methods differed by up to 30% from a closed-form architecture-independent estimator [42]. For rarer alleles, 83 coding variants (minor-allele frequency 0.1–4.8%) altered adult height by up to 2 centimetres per allele [40]. Whole-genome sequences of 25,465 unrelated European-ancestry individuals gave heritability estimates of 0.68 (standard error 0.10) for height and 0.30 (standard error 0.10) for body mass index, with low-frequency variants in low linkage disequilibrium enriched, implying that rare variants are a major source of still-missing heritability [11]. Exome sequencing of 454,787 UK Biobank participants found 564 genes associated with 3,994 health-related traits (P ≤ 2.18 × 10⁻¹¹), with 91% of rare-variant signals independent of common ones [45]. Yet across 22 traits in 394,783 UK Biobank exomes, rare coding burden explained only 1.3% (s.e. = 0.03%) of phenotypic variance on average—mostly from ultrarare loss-of-function variants—and approximately 2% for schizophrenia and bipolar disorder, indicating a modest coding contribution to missing heritability [44].

### 30.8.2 The mismatch between GWAS signals and expression QTLs

Analysing 15,201 RNA-sequencing samples across 49 tissues from 838 postmortem donors, the GTEx version 8 atlas detected cis and trans regulatory associations for gene expression and splicing in almost all genes and showed that cell-type composition is key to understanding tissue regulation [49]. In blood from 31,684 eQTLGen participants, cis-eQTLs were detected for 88% of genes and distal trans-eQTLs for 37% of 10,317 tested trait-associated variants, with lower trans replication partly reflecting low power and cell-type confounding, while expression of 13% of genes correlated with polygenic scores for 1,263 phenotypes [50]. Integrating expression with GWAS summary statistics across 48 traits (average N = 169,331) via stratified LD score regression detected tissue-specific heritability enrichment (FDR < 5%) near specifically expressed genes for 34 traits [53]. In three major immune subpopulations, however, a joint likelihood framework found shared genetic effects for autoimmune-disease loci and eQTLs in only ~25% of examined loci, suggesting that most risk mechanisms are unlikely to involve changes in basal gene expression [52]. Applying mediated expression score regression to 42 traits (average N = 323,000) and 48 GTEx tissues showed that only 11 ± 2% of heritability on average was mediated by assayed gene expression levels [51]. Across 220 gene–trait pairs where coding variants influence a complex trait or its Mendelian cognate, baseline expression implicated only 8% of genes by colocalisation, 2% by transcription-wide association and 4% by regulatory annotations and distance [48]. A review noted that opportunistic adult postmortem surveys may miss dynamic, context-specific regulation in disease-relevant cell states [46]. Moreover, cis-eQTLs cluster near transcription start sites in genes with relaxed constraint and simpler regulation, whereas GWAS hits do not and lie near strongly constrained genes with complex regulatory landscapes, with natural selection hindering discovery of functionally relevant eQTLs [47].

### 30.8.3 Portability of polygenic scores across ancestries

In 2008–2017, 67% of polygenic-scoring studies used exclusively European-ancestry participants, 19% only East Asian-ancestry participants and 3.8% African, Hispanic or Indigenous cohorts, with European-derived scores performing worse in non-European samples (African ancestry: t = −5.97, df = 24, p = 3.7 × 10⁻⁶) [55]. Available polygenic risk scores are several times more accurate in European-ancestry individuals than in other ancestries, so current clinical use may exacerbate health disparities [54]. In the 5.4-million-person height GWAS, similar effect sizes across ancestries indicated that linkage disequilibrium and allele-frequency differences likely explain the drop from 40% variance explained in European ancestry to around 10–20% elsewhere [17]. Modelling estimated that linkage disequilibrium and minor-allele-frequency differences explain 70–80% of relative accuracy loss of European-based scores in African ancestry for body mass index and type 2 diabetes, suggesting mostly shared common causal variants across continents [56]. Within the UK Biobank across 245 traits, Northwestern European-trained scores lost accuracy already within Europe and declined across nine sub-continental ancestry groups in proportion to genetic distance [57]. Across 84 traits in ATLAS (n = 36,778) and UK Biobank (n = 487,409), accuracy fell continuously with genetic distance (mean Pearson correlation −0.95), dropping 14% between closest and furthest deciles among ATLAS European-ancestry individuals under UK Biobank white British training [58]. Even within one UK Biobank ancestry group, accuracy depended on socio-economic status, age, sex and GWAS design [63]; in ~3 million individuals, an educational-attainment polygenic index explained 12–16% of variance, yet direct effects controlling for parental indices accounted for roughly half its association magnitude [62]. Under the omnigenic model, Mathieson argued that most GWAS variant effects vary between populations, potentially restricting some scores to matching ancestry and environment [30]. PRS-CSx couples multipopulation summary statistics via a shared continuous shrinkage prior and improved non-European prediction of quantitative traits and schizophrenia [59]. PolyPred combined functionally informed fine-mapping with BOLT-LMM for +7% (South Asians) to +32% (Africans) gains across 49 UK Biobank traits, while PolyPred+ added Biobank Japan data for +24% over BOLT-LMM (+12% over PolyPred) across 23 traits in East Asians [60]. A 2024 review describes both genetic and modifiable risk factors limiting transferability across global populations [61].

## 30.9 Common mistakes

- Forgetting that heritability is a population parameter that compares the importance of genes and environment within a given population [2].
- Reading the variance explained by significant hits as the total genetic contribution [9].
- Trusting small candidate-gene studies with large effects [29].
- Assuming that a polygenic score built in one ancestry predicts equally well in another [17, 30].

## 30.10 Open questions

### 30.10.1 How much of the remaining gap comes from rare variants, and how much from inflated family estimates?

Early explanations pitted undetected rare variants against inflated family estimates [6]. Whole-genome sequence data on 25,465 unrelated European-ancestry individuals gave heritability estimates of 0.68 for height and 0.30 for body mass index, pointing to rare variants in low linkage disequilibrium as a major source of remaining heritability [11], whereas rare coding burden across 22 UK Biobank traits explained only 1.3% (s.e. = 0.03%) of phenotypic variance on average [44]. Meanwhile, direct effects controlling for parental indices accounted for roughly half of the educational-attainment polygenic index’s association [62].

### 30.10.2 Can core genes be identified, and do they carry a measurable share of heritability?

The omnigenic model proposes interconnected networks linking expressed genes to core genes [7] and a formal partition into direct core-gene effects and indirect peripheral trans effects [8], whereas critics contend that assuming relatively few core genes may underestimate common-disease complexity and should not guide experimental design [28]. Although heritability is enriched near tissue-specifically expressed genes for 34 of 48 traits [53], GWAS hits and cis-eQTLs target systematically different variant classes [47].

### 30.10.3 Why do selfing plants such as *Arabidopsis* show more large-effect loci than outcrossing maize?

In *Arabidopsis*, a GWAS of 107 phenotypes found many common alleles of major effect, although population structure made true associations hard to separate from false ones [31]. By contrast, nearly a million plants across 5,000 maize recombinant inbred lines showed numerous small-effect loci and no single large-effect locus for flowering time [32].

### 30.10.4 How much of the heritability of grapevine traits lies in structural variants and hemizygous regions?

In 279 grapevine cultivars phenotyped for 127 traits, denser markers raised the share of genetic variance explained by SNPs and identified 489 reliable loci [35]. Adding structural variants from a grapevine pangenome increased estimated heritability by 22.78% on average [37].

### 30.10.5 How much heritability will rare variants explain in the end?

In 25,465 unrelated European-ancestry individuals with whole-genome sequences, estimated heritability reached 0.68 (standard error 0.10) for height and 0.30 (standard error 0.10) for body mass index, with enrichment among low-frequency variants in low linkage disequilibrium, implying a major rare-variant contribution to still-missing heritability [11]. Exome sequencing of 454,787 UK Biobank participants found 564 trait-associated genes, with 91% of rare-variant signals independent of common ones [45], and 83 coding variants of 0.1–4.8% frequency altered height by up to 2 centimetres per allele [40]. Yet rare coding burden across 22 UK Biobank traits explained only 1.3% (s.e. = 0.03%) of phenotypic variance on average [44]. Large multi-ancestry whole-genome datasets capturing non-coding rare variation could help settle how much total heritability rare variants ultimately explain.

### 30.10.6 Is the omnigenic model testable?

Boyle, Li and Pritchard proposed that interconnected regulatory networks make all genes expressed in disease-relevant cells liable to affect core genes [7], and Liu, Li and Pritchard formalised this as direct core-gene effects plus weak trans-eQTL effects mediated through peripheral genes onto co-regulated core genes [8]. Critics argue that assuming relatively few core genes may underestimate common-disease complexity and should not guide experimental design [28]. Empirically, while heritability is enriched near tissue-specifically expressed genes for 34 of 48 traits [53], baseline expression implicated only 2–8% of genes across 220 Mendelian-cognate gene–trait pairs [48], GWAS and cis-eQTL hits differ systematically in constraint and regulatory complexity [47], and postmortem adult surveys may miss dynamic context-specific regulation [46]. Systematic perturbation assays and dynamic trans-eQTL mapping in disease-relevant cell states could help clarify whether the core-versus-peripheral split yields falsifiable predictions.

### 30.10.7 How can cross-ancestry prediction be improved?

In 2008–2017, 67% of polygenic-scoring studies used exclusively European-ancestry cohorts [55], and score accuracy drops within Europe and across ancestry groups in proportion to genetic distance [57] as well as continuously along the genetic ancestry continuum [58]. Modelling estimates that linkage disequilibrium and minor-allele-frequency differences explain 70–80% of relative accuracy loss of European-based scores in African ancestry for body mass index and type 2 diabetes [56], while accuracy also varies within one ancestry group by socio-economic status, age, sex and GWAS design [63]. Multipopulation summary-statistic methods such as PRS-CSx [59] and functionally informed fine-mapping methods such as PolyPred and PolyPred+ [60] improve non-European prediction, while a 2024 review notes both genetic and modifiable barriers [61]. Larger diverse GWAS, ancestry-continuum modelling and fine-mapping could help clarify how far cross-ancestry gaps can be narrowed.

## Figures

![Figure 30.1](../figures/ch30/published/young2019_fig1.png)

**Figure 30.1.** Comparison of heritability estimates from RDR and Sib-Regression in Iceland to Swedish twin studies. The error bars give 95% confidence intervals for the estimates. The estimates are taken from Young et al. 2018. The RDR and Sib-Regression estimates are from Icelandic samples, and the Swedish twin estimates are taken from various publications utilising the Swedish twin registry. Reference numbers in the original caption are replaced by author names or removed. Reproduced unchanged from Young AI (2019) Solving the missing heritability problem. *PLOS Genetics* 15:e1008222, Figure 1. https://doi.org/10.1371/journal.pgen.1008222. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 30.2](../figures/ch30/fig30_2_gwas_capture.png)

**Figure 30.2.** (a) Share of SNP heritability (h² = 0.5) carried by genome-wide significant variants as GWAS sample size grows, when heritability is spread over 1,000, 10,000 or 100,000 independent causal variants with exponentially distributed contributions; a variant counts as found when its expected test statistic reaches the threshold for P = 5 × 10⁻⁸. The values are illustrative. (b) What the model shows. Made with [`scripts/ch30_missing_heritability_figures.py`](../scripts/ch30_missing_heritability_figures.py); the calculation is deterministic.

## References

1. Fisher RA (1919) The correlation between relatives on the supposition of Mendelian inheritance. *Transactions of the Royal Society of Edinburgh* 52:399-433. https://doi.org/10.1017/S0080456800012163
2. Visscher PM, Hill WG, Wray NR (2008) Heritability in the genomics era — concepts and misconceptions. *Nature Reviews Genetics* 9:255-266. https://doi.org/10.1038/nrg2322
3. Barton NH, Etheridge AM, Véber A (2017) The infinitesimal model: Definition, derivation, and implications. *Theoretical Population Biology* 118:50-73. https://doi.org/10.1016/j.tpb.2017.06.001
4. Maher B (2008) Personal genomes: The case of the missing heritability. *Nature* 456:18-21. https://doi.org/10.1038/456018a
5. Manolio TA, Collins FS, Cox NJ, et al. (2009) Finding the missing heritability of complex diseases. *Nature* 461:747-753. https://doi.org/10.1038/nature08494
6. Young AI (2019) Solving the missing heritability problem. *PLOS Genetics* 15:e1008222. https://doi.org/10.1371/journal.pgen.1008222
7. Boyle EA, Li YI, Pritchard JK (2017) An Expanded View of Complex Traits: From Polygenic to Omnigenic. *Cell* 169:1177-1186. https://doi.org/10.1016/j.cell.2017.05.038
8. Liu X, Li YI, Pritchard JK (2019) Trans Effects on Gene Expression Can Drive Omnigenic Inheritance. *Cell* 177:1022-1034.e6. https://doi.org/10.1016/j.cell.2019.04.014
9. Yang J, Benyamin B, McEvoy BP, et al. (2010) Common SNPs explain a large proportion of the heritability for human height. *Nature Genetics* 42:565-569. https://doi.org/10.1038/ng.608
10. Wood AR, Esko T, Yang J, et al. (2014) Defining the role of common variation in the genomic and biological architecture of adult human height. *Nature Genetics* 46:1173-1186. https://doi.org/10.1038/ng.3097
11. Wainschtein P, Jain D, Zheng Z, et al. (2022) Assessing the contribution of rare variants to complex trait heritability from whole-genome sequence data. *Nature Genetics* 54:263-273. https://doi.org/10.1038/s41588-021-00997-7
12. Eyre-Walker A (2010) Genetic architecture of a complex trait and its implications for fitness and genome-wide association studies. *Proceedings of the National Academy of Sciences* 107:1752-1756. https://doi.org/10.1073/pnas.0906182107
13. Zuk O, Hechter E, Sunyaev SR, et al. (2012) The mystery of missing heritability: Genetic interactions create phantom heritability. *Proceedings of the National Academy of Sciences* 109:1193-1198. https://doi.org/10.1073/pnas.1119675109
14. Young AI, Frigge ML, Gudbjartsson DF, et al. (2018) Relatedness disequilibrium regression estimates heritability without environmental bias. *Nature Genetics* 50:1304-1310. https://doi.org/10.1038/s41588-018-0178-9
15. Yang J, Lee SH, Goddard ME, et al. (2011) GCTA: A Tool for Genome-wide Complex Trait Analysis. *The American Journal of Human Genetics* 88:76-82. https://doi.org/10.1016/j.ajhg.2010.11.011
16. Golan D, Lander ES, Rosset S (2014) Measuring missing heritability: Inferring the contribution of common variants. *Proceedings of the National Academy of Sciences* 111:E5272-E5281. https://doi.org/10.1073/pnas.1419064111
17. Yengo L, Vedantam S, Marouli E, et al. (2022) A saturated map of common genetic variants associated with human height. *Nature* 610:704-712. https://doi.org/10.1038/s41586-022-05275-y
18. Bulik-Sullivan BK, Loh PR, Finucane HK, et al. (2015) LD Score regression distinguishes confounding from polygenicity in genome-wide association studies. *Nature Genetics* 47:291-295. https://doi.org/10.1038/ng.3211
19. Loh PR, Bhatia G, Gusev A, et al. (2015) Contrasting genetic architectures of schizophrenia and other complex diseases using fast variance-components analysis. *Nature Genetics* 47:1385-1392. https://doi.org/10.1038/ng.3431
20. Zeng J, de Vlaming R, Wu Y, et al. (2018) Signatures of negative selection in the genetic architecture of human complex traits. *Nature Genetics* 50:746-753. https://doi.org/10.1038/s41588-018-0101-4
21. Kong A, Thorleifsson G, Frigge ML, et al. (2018) The nature of nurture: Effects of parental genotypes. *Science* 359:424-428. https://doi.org/10.1126/science.aan6877
22. Bloom JS, Ehrenreich IM, Loo WT, et al. (2013) Finding the sources of missing heritability in a yeast cross. *Nature* 494:234-237. https://doi.org/10.1038/nature11867
23. O'Connor LJ, Schoech AP, Hormozdiari F, et al. (2019) Extreme Polygenicity of Complex Traits Is Explained by Negative Selection. *The American Journal of Human Genetics* 105:456-476. https://doi.org/10.1016/j.ajhg.2019.07.003
24. Simons YB, Bullaughey K, Hudson RR, et al. (2018) A population genetic interpretation of GWAS findings for human quantitative traits. *PLOS Biology* 16:e2002985. https://doi.org/10.1371/journal.pbio.2002985
25. Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008
26. Polderman TJC, Benyamin B, de Leeuw CA, et al. (2015) Meta-analysis of the heritability of human traits based on fifty years of twin studies. *Nature Genetics* 47:702-709. https://doi.org/10.1038/ng.3285
27. Speed D, Hemani G, Johnson M, et al. (2012) Improved Heritability Estimation from Genome-wide SNPs. *The American Journal of Human Genetics* 91:1011-1021. https://doi.org/10.1016/j.ajhg.2012.10.010
28. Wray NR, Wijmenga C, Sullivan PF, et al. (2018) Common Disease Is More Complex Than Implied by the Core Gene Omnigenic Model. *Cell* 173:1573-1580. https://doi.org/10.1016/j.cell.2018.05.051
29. Border R, Johnson EC, Evans LM, et al. (2019) No Support for Historical Candidate Gene or Candidate Gene-by-Interaction Hypotheses for Major Depression Across Multiple Large Samples. *American Journal of Psychiatry* 176:376-387. https://doi.org/10.1176/appi.ajp.2018.18070881
30. Mathieson I (2021) The omnigenic model and polygenic prediction of complex traits. *The American Journal of Human Genetics* 108:1558-1563. https://doi.org/10.1016/j.ajhg.2021.07.003
31. Atwell S, Huang YS, Vilhjálmsson BJ, et al. (2010) Genome-wide association study of 107 phenotypes in Arabidopsis thaliana inbred lines. *Nature* 465:627-631. https://doi.org/10.1038/nature08800
32. Buckler ES, Holland JB, Bradbury PJ, et al. (2009) The Genetic Architecture of Maize Flowering Time. *Science* 325:714-718. https://doi.org/10.1126/science.1174276
33. Huang X, Wei X, Sang T, et al. (2010) Genome-wide association studies of 14 agronomic traits in rice landraces. *Nature Genetics* 42:961-967. https://doi.org/10.1038/ng.695
34. Meuwissen THE, Hayes BJ, Goddard ME (2001) Prediction of Total Genetic Value Using Genome-Wide Dense Marker Maps. *Genetics* 157:1819-1829. https://doi.org/10.1093/genetics/157.4.1819
35. Flutre T, Le Cunff L, Fodor A, et al. (2022) A genome-wide association and prediction study in grapevine deciphers the genetic architecture of multiple traits and identifies genes under many new QTLs. *G3 Genes|Genomes|Genetics* 12:jkac103. https://doi.org/10.1093/g3journal/jkac103
36. Brault C, Segura V, This P, et al. (2022) Across-population genomic prediction in grapevine opens up promising prospects for breeding. *Horticulture Research* 9:uhac041. https://doi.org/10.1093/hr/uhac041
37. Liu Z, Wang N, Su Y, et al. (2024) Grapevine pangenome facilitates trait genetics and genomic breeding. *Nature Genetics* 56:2804-2814. https://doi.org/10.1038/s41588-024-01967-5
38. Chang CC, Chow CC, Tellier LC, et al. (2015) Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience* 4:7. https://doi.org/10.1186/s13742-015-0047-8
39. Visscher PM, Wray NR, Zhang Q, et al. (2017) 10 Years of GWAS Discovery: Biology, Function, and Translation. *The American Journal of Human Genetics* 101:5-22. https://doi.org/10.1016/j.ajhg.2017.06.005
40. Marouli E, Graff M, Medina-Gomez C, et al. (2017) Rare and low-frequency coding variants alter human adult height. *Nature* 542:186-190. https://doi.org/10.1038/nature21039
41. Haplotype Reference Consortium, Evans LM, Tahmasbi R, et al. (2018) Comparison of methods that use whole genome data to estimate the heritability and genetic architecture of complex traits. *Nature Genetics* 50:737-745. https://doi.org/10.1038/s41588-018-0108-x
42. Hou K, Burch KS, Majumdar A, et al. (2019) Accurate estimation of SNP-heritability from biobank-scale data irrespective of genetic architecture. *Nature Genetics* 51:1244-1251. https://doi.org/10.1038/s41588-019-0465-0
43. Zhang Y, Qi G, Park JH, et al. (2018) Estimation of complex effect-size distributions using summary-level statistics from genome-wide association studies across 32 complex traits. *Nature Genetics* 50:1318-1326. https://doi.org/10.1038/s41588-018-0193-x
44. Weiner DJ, Nadig A, Jagadeesh KA, et al. (2023) Polygenic architecture of rare coding variation across 394,783 exomes. *Nature* 614:492-499. https://doi.org/10.1038/s41586-022-05684-z
45. Backman JD, Li AH, Marcketta A, et al. (2021) Exome sequencing and analysis of 454,787 UK Biobank participants. *Nature* 599:628-634. https://doi.org/10.1038/s41586-021-04103-z
46. Umans BD, Battle A, Gilad Y (2021) Where Are the Disease-Associated eQTLs? *Trends in Genetics* 37:109-124. https://doi.org/10.1016/j.tig.2020.08.009
47. Mostafavi H, Spence JP, Naqvi S, et al. (2023) Systematic differences in discovery of genetic effects on gene expression and complex traits. *Nature Genetics* 55:1866-1875. https://doi.org/10.1038/s41588-023-01529-1
48. Connally NJ, Nazeen S, Lee D, et al. (2022) The missing link between genetic association and regulatory function. *eLife* 11:e74970. https://doi.org/10.7554/elife.74970
49. The GTEx Consortium, Aguet F, Anand S, et al. (2020) The GTEx Consortium atlas of genetic regulatory effects across human tissues. *Science* 369:1318-1330. https://doi.org/10.1126/science.aaz1776
50. Võsa U, Claringbould A, Westra HJ, et al. (2021) Large-scale cis- and trans-eQTL analyses identify thousands of genetic loci and polygenic scores that regulate blood gene expression. *Nature Genetics* 53:1300-1310. https://doi.org/10.1038/s41588-021-00913-z
51. Yao DW, O’Connor LJ, Price AL, et al. (2020) Quantifying genetic effects on disease mediated by assayed gene expression levels. *Nature Genetics* 52:626-633. https://doi.org/10.1038/s41588-020-0625-2
52. Chun S, Casparino A, Patsopoulos NA, et al. (2017) Limited statistical evidence for shared genetic effects of eQTLs and autoimmune-disease-associated loci in three major immune-cell types. *Nature Genetics* 49:600-605. https://doi.org/10.1038/ng.3795
53. Finucane HK, Reshef YA, Anttila V, et al. (2018) Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types. *Nature Genetics* 50:621-629. https://doi.org/10.1038/s41588-018-0081-4
54. Martin AR, Kanai M, Kamatani Y, et al. (2019) Clinical use of current polygenic risk scores may exacerbate health disparities. *Nature Genetics* 51:584-591. https://doi.org/10.1038/s41588-019-0379-x
55. Duncan L, Shen H, Gelaye B, et al. (2019) Analysis of polygenic risk score usage and performance in diverse human populations. *Nature Communications* 10:3328. https://doi.org/10.1038/s41467-019-11112-0
56. Wang Y, Guo J, Ni G, et al. (2020) Theoretical and empirical quantification of the accuracy of polygenic scores in ancestry divergent populations. *Nature Communications* 11:3865. https://doi.org/10.1038/s41467-020-17719-y
57. Privé F, Aschard H, Carmi S, et al. (2022) Portability of 245 polygenic scores when derived from the UK Biobank and applied to 9 ancestry groups from the same cohort. *The American Journal of Human Genetics* 109:12-23. https://doi.org/10.1016/j.ajhg.2021.11.008
58. Ding Y, Hou K, Xu Z, et al. (2023) Polygenic scoring accuracy varies across the genetic ancestry continuum. *Nature* 618:774-781. https://doi.org/10.1038/s41586-023-06079-4
59. Ruan Y, Lin YF, Feng YCA, et al. (2022) Improving polygenic prediction in ancestrally diverse populations. *Nature Genetics* 54:573-580. https://doi.org/10.1038/s41588-022-01054-7
60. Weissbrod O, Kanai M, Shi H, et al. (2022) Leveraging fine-mapping and multipopulation training data to improve cross-population polygenic risk scores. *Nature Genetics* 54:450-458. https://doi.org/10.1038/s41588-022-01036-9
61. Kachuri L, Chatterjee N, Hirbo J, et al. (2024) Principles and methods for transferring polygenic risk scores across global populations. *Nature Reviews Genetics* 25:8-25. https://doi.org/10.1038/s41576-023-00637-2
62. Okbay A, Wu Y, Wang N, et al. (2022) Polygenic prediction of educational attainment within and between families from genome-wide association analyses in 3 million individuals. *Nature Genetics* 54:437-449. https://doi.org/10.1038/s41588-022-01016-z
63. Mostafavi H, Harpak A, Agarwal I, et al. (2020) Variable prediction accuracy of polygenic scores within an ancestry group. *eLife* 9:e48376. https://doi.org/10.7554/elife.48376
