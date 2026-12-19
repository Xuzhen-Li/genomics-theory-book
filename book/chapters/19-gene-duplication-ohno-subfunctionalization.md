# Chapter 19. Gene duplication: Ohno and subfunctionalization

**Status: Most new duplicates are lost, and duplication is a major source of new genes: Verified. Subfunctionalization as the main way both copies are kept: Partly verified.** Genomes gain duplicate genes at a high rate, and most copies are silenced within a few million years. The survivors are kept for several reasons: one copy gains a new function, the copies divide the functions of the ancestral gene between them, the extra dosage is useful, or a conflict between two functions of one gene is resolved. All of these happen. Which is most common depends on the organism, the kind of duplication and the age of the copies.

Related notes in this repository: [ddc-subfunctionalization](../../theories/ddc-subfunctionalization/THEORY.md), [he-zhang-2005-subneofunctionalization](../../theories/he-zhang-2005-subneofunctionalization/THEORY.md), [lynch-conery-2000-duplicate-fate](../../theories/lynch-conery-2000-duplicate-fate/THEORY.md), [lynch-force-2000-subfunctionalization](../../theories/lynch-force-2000-subfunctionalization/THEORY.md), [walsh-1995-neo-versus-pseudo](../../theories/walsh-1995-neo-versus-pseudo/THEORY.md), [kondrashov-2002-purifying-both-paralogs](../../theories/kondrashov-2002-purifying-both-paralogs/THEORY.md), [hughes-1994-gene-sharing-mdn](../../theories/hughes-1994-gene-sharing-mdn/THEORY.md), [lynch-ohely-walsh-force-2001-establishment](../../theories/lynch-ohely-walsh-force-2001-establishment/THEORY.md).

## 19.1 Statement and history

### 19.1.1 Statement of the theory

Ohno’s book *Evolution by Gene Duplication* made duplication the main source of new genes [1]. In the classical model that followed, one member of a duplicated pair usually degenerates within a few million years by accumulating harmful mutations while the other keeps the original function; on rare occasions one copy acquires a new adaptive function and both are kept [2]. That classical picture treats the extra copy as redundant and free from selection [1]. Ohno’s dilemma is that the extra copy must reach high frequency and remain free of inactivating lesions long enough to acquire rare mutations for a new function, while maintaining it by selection for the original function would restrict divergence [72]. Walsh gave the odds of the two outcomes. If null alleles are neutral and a beneficial allele with selection coefficient s arises at ρ times the rate of nulls, the probability that the beneficial allele is fixed first is ([1 − e⁻ˢ]/[ρS] + 1)⁻¹, with S = 4Ne·s. A pseudogene is the likely fate unless ρS ≫ 1, but in large populations new function can be the expected fate [3]. Here Ne denotes the effective population size, so the balance between a pseudogene and a new function can shift with population size [3]. Innovation–amplification–divergence (IAD) is a continuous-selection alternative. Before duplication the gene has a trace side activity, the innovation. When that minor activity becomes valuable, selection favours amplification, most often by extra dosage. The same selection favours mutational improvement of extra copies that need not keep the original function, the divergence. Extra copies raise the mutational target. After improvement, selection on other copies relaxes and they can become pseudogenes. Ultimately one extra copy can provide the new activity. Duplication and amplification events are described as four to eight orders of magnitude more common than improving point mutations [72] (Figure 19.3). Across the tree of life, gene duplication is prevalent, yet the processes leading to duplicate retention are not well understood [68]. Beyond neofunctionalisation and subfunctionalisation, proposed retention mechanisms include back-up compensation, dosage amplification, and structural and functional entanglement [68].

### 19.1.2 History and key papers

Two lines of work changed the classical picture of duplicate evolution. Hughes argued that copies are not free to change at random: in the tetraploid frog *Xenopus laevis* expressed duplicates are under purifying selection, and one gene often carries two functions before duplication allows each copy to specialize [4]. He called the classical picture the mutation-during-non-functionality model. Gene sharing, in which one gene encodes a protein with two functions, shows that duplication is not required for a new protein function. A period of gene sharing ordinarily precedes functionally distinct proteins; duplication then lets each daughter specialize. If the ancestral gene is not bifunctional, either one copy is silenced or both remain under purifying selection [4]. Force and colleagues proposed the duplication-degeneration-complementation (DDC) model: complementary degenerative mutations in different regulatory elements of the two copies can make both necessary, so that they are kept without any new function [2]. DDC predicts that degenerative mutations in regulatory elements can increase rather than reduce the probability of duplicate preservation, and that the usual mechanism of preservation is partitioning of ancestral functions rather than the evolution of new functions [2]. The probability of keeping both copies this way depends on gene structure, linkage, mutation rates and population size; it can be appreciable when the long-term effective population size is about 10⁵ or smaller, especially with more than two independently mutable subfunctions per gene, and partial loss-of-function mutations raise it further [5]. A common fate is partitioning of ancestral tissue-specific expression [5]. Unless there is selection against duplicates, the probability that a new duplicate becomes established is usually no less than half the neutral value of 1/(4N), and it can be much larger when neofunctionalizing mutations are common [6]. Later reviews classified these preservation routes. Conant and Wolfe treated preservation by neofunctionalization, subdivision of ancestral functions and dosage selection, with DDC as neutral subfunctionalization, escape from adaptive conflict as adaptive subfunctionalization, and IAD as dosage selection that can create novelty [21]. Innan and Kondrashov classified models by the mode of selection in early duplicate evolution; each model predicts a distinct combination of dynamics and functional properties, and their glossary separates neofunctionalization, subfunctionalization, specialization and non-functionalization [10]. Later empirical work sharpened how sequence divergence and functional overlap unfold after duplication. In 2013, Pegueroles and colleagues reported in rodents that post-duplication evolutionary rate acceleration is time-dependent and affects only one copy, in nearly all cases the novel daughter copy [70]. In 2020, Kuzmin and colleagues used single and double paralog deletions in *Saccharomyces cerevisiae* to separate duplicates with likely new essential functions from those retaining functional overlap, termed entanglement, and proposed how entanglement shapes duplicate trajectories [67].

## 19.2 What the theory predicts

### 19.2.1 High birth and death

Duplicates should arise often and most should be lost soon after [7].

### 19.2.2 Purifying selection on survivors

Surviving pairs should mostly be under purifying selection, perhaps relaxed at first [7, 8].

### 19.2.3 Fate depends on structure

Genes with more independent regulatory subfunctions should be kept more often (Figure 19.2) [2, 5].

### 19.2.4 Signatures of each fate

Neofunctionalization should leave asymmetric rates and a new function in one copy; subfunctionalization should leave complementary expression; dosage sharing should leave reduced expression of each copy [9, 10, 11]. Under IAD, extra copies should first be favoured because they raise a valuable ancestral side activity, and later one copy should improve that activity while others can be lost [72]. Under escape from adaptive conflict, each copy should improve one of two ancestral functions that could not both be optimized in a single gene [4, 16]. In plants, connected genes should be more often kept after paleotetraploidy and less often kept after tandem or transposed duplication, a reciprocity predicted by gene balance (Figure 19.4) [74].

## 19.3 Evidence for

### 19.3.1 Rates of birth and death

In several eukaryotic genomes duplicates arise at about 0.01 per gene per million years; the vast majority are silenced within a few million years, and the few survivors then experience strong purifying selection [7]. Most pairs experience a brief period of relaxed selection early in their history, and age is measured by silent-site divergence [7]. That 2000 analysis reports silencing within a few million years [7]. A later census of seven genomes again estimated the average duplication rate as on the order of 0.01 per gene per million years, and the average half-life as on the order of 4.0 million years [75].

### 19.3.2 Purifying selection on both copies

In 26 bacterial, six archaeal and seven eukaryotic genomes, most young paralogous pairs have Kn/Ks ≪ 1 and evolve at similar rates without significant asymmetry; selection on them is weaker than on unduplicated orthologs, but there is no phase of neutral evolution [8].

### 19.3.3 New functions

The primate gene for eosinophil cationic protein arose by duplication of the gene for eosinophil-derived neurotoxin about 31 million years ago and evolved under positive selection, with a rapid rise in arginine residues that probably produced its anti-pathogen function [12]. In yeast, 95% of the cases of accelerated evolution after whole-genome duplication involve only one member of a gene pair [13]. Among young *Drosophila* duplicates, neofunctionalization accounts for almost two-thirds of retained pairs, and new functions nearly always arise in the younger copy [14]. In rodents, evolutionary rate acceleration affects only one copy, in nearly all cases the novel daughter copy, averaging a 5-fold higher nonsynonymous-to-synonymous substitution ratio 4–12 million years after duplication, partly through positive selection, alongside expression divergence [70].

### 19.3.4 Escape from adaptive conflict

The yeast genes *GAL1* and *GAL3* come from one bifunctional ancestral gene, and duplication allowed the regulation of the two functions to be separated [15]. Escape from adaptive conflict is the case in which a single-copy gene is selected to perform a novel function while maintaining its ancestral function, and is constrained by detrimental pleiotropy. After duplication, one copy can improve the novel function and the other the ancestral function [16]. Des Marais and Rausher used tests for positive selection and enzyme-function assays; adaptive change in a duplicated dihydroflavonol 4-reductase gene of the anthocyanin pathway in morning glories (*Ipomoea*) is best interpreted as escape from adaptive conflict. They argue that this fate may be more common than previously believed [16].

### 19.3.5 Subfunctionalization and mixed fates

Neither neo- nor subfunctionalization alone explains the patterns of protein interaction in yeast or gene expression in human duplicates; rapid subfunctionalization followed by prolonged and substantial neofunctionalization does. He and Zhang call this mixed fate subneofunctionalization [9]. In *Arabidopsis*, 85% of 280 pairs of regulatory paralogs differ in expression across organs, and 45% of the comparisons with such an effect show complementary patterns [17]. In cotton polyploids, 10 of 40 homoeologous pairs show silencing or unequal expression in ovules, sometimes reciprocal between organs [18]. In *Saccharomyces cerevisiae*, single and double paralog deletions distinguish pairs that likely evolved new essential functions from pairs retaining overlapping functions, termed entanglement [67], and structural and functional entanglement is highlighted among duplicate retention routes in functional genomics reviews [68].

### 19.3.6 Dosage

In mammals, subfunctionalization of expression evolves slowly, and most young duplicates are down-regulated to match the expression of single-copy genes [11]. Reduced expression after duplication helps keep old duplicates that remain functionally similar [19]. In *Paramecium*, dosage constraints are major factors that oppose gene loss after whole-genome duplication [20].

## 19.4 Evidence against, and difficulties

### 19.4.1 No single fate

The models make different predictions at different stages of a duplicate’s life, and there is no consensus on how duplicates are fixed and kept [10]. Each model predicts a distinct combination of evolutionary dynamics and functional properties, but synonymous and nonsynonymous divergence is not informative for distinguishing the models [10]. The “new” function of one copy is often a secondary property that was always present [21]. Conant and Wolfe likewise treat neofunctionalization, subdivision of ancestral functions and dosage selection as distinct preservation routes, and note that different gene classes are retained after single-gene and whole-genome duplication [21].

### 19.4.2 Neutral subfunctionalization may be rare in some groups

In mammals, subfunctionalization of expression is rare among young duplicates, possibly because tandem duplicates share regulatory elements [11]; in *Drosophila* the leading fate of young pairs is neofunctionalization [14].

### 19.4.3 Classical model challenged

Hughes argued against the idea that a redundant copy drifts freely and then finds a new function [4]; copies are under purifying selection from early on [8].

### 19.4.4 Duplication type matters

Genes kept after whole-genome duplication differ from those kept after small-scale duplication, so one model may not fit both [21, 22]. In an *Arabidopsis* model of continuous small-scale duplication plus three whole-genome duplications, gene loss differs strikingly between large-scale and small-scale duplication and is biased by functional class. The three whole-genome duplications were directly responsible for more than 90% of the increase in transcription factors, signal transducers and developmental genes in the last 350 million years [73]. Kinase, transcription, protein-binding and signal-transduction genes decay slowly after whole-genome duplication and rapidly after small-scale duplication [73]. Freeling argued that each duplication mode retains genes in a biased way, and that a reciprocal relationship exists between genes retained after paleotetraploidy and genes retained after ancient tandem duplication. Only balanced gene drive, or gene balance, predicts that reciprocity [74].

## 19.5 Status and reasoning

### 19.5.1 Status label and its reasons

**Loss of most duplicates and duplication as a source of new genes: verified. Subfunctionalization as the main route: partly verified.** The high birth and death of duplicates and the purifying selection on survivors are measured in many genomes [7, 8, 23]. Cases of new function, escape from adaptive conflict and complementary expression are well documented [12, 15, 17]. Subfunctionalization explains many retained pairs, but genome-wide estimates of its share vary with organism and method, and neofunctionalization and dosage sharing are as common or more common in some groups [9, 11, 14].

### 19.5.2 What would change the verdict

The verified finding that most duplicates are lost and survivors are selectively maintained would be challenged if most young duplicates persisted neutrally for long periods, or if retained pairs lacked signs of new function, divided function or dosage effects. In *Drosophila*, six of nine gene duplications fixed or close to fixation in at least one population showed signs of positive selection and were likely beneficial because of dosage effects [71]. In *Saccharomyces cerevisiae*, paralog deletions distinguished genes with likely new essential functions from genes retaining functional overlap, termed entanglement [67]. The partly verified grade for subfunctionalisation could weaken if dosage effects or entanglement accounted for more retained pairs than complementary degeneration, and could strengthen if complementary partitioning dominated among both whole-genome and small-scale duplicates. Comparable genome-wide partitions across lineages could help clarify whether the grade should change.

## 19.6 Plants, crops and grapevine

### 19.6.1 Polyploidy in plant history

Two groups of ancient gene duplications in the ancestors of seed plants and of angiosperms, around 319 and 192 million years ago, point to whole-genome duplications and enriched regulatory genes for seed and flower development [24]. In *Arabidopsis*, genes for signal transduction and transcription were preferentially kept after ancient polyploidy and genes for DNA repair were preferentially lost; fewer than half of the pairs from the most recent event still have correlated expression [22]. Although polyploidy has often been considered an evolutionary dead end, accumulating evidence correlates polyploidisation with environmental change or stress, and the retention profile after whole-genome duplication might explain longer-term evolutionary transitions and increased biological complexity [69].

### 19.6.2 Modes of duplication

In 141 plant genomes, the number of pairs from whole-genome duplication falls exponentially with their age, while tandem and proximal duplicates show no significant decrease over time and are biased toward self-defence functions (Figure 19.1) [23]. In *Arabidopsis*, Maere and colleagues attributed about 90% of transcription factors, 92% of developmental genes, and 99% of kinases and signal-transduction genes created since Ks = 5 to the three whole-genome duplications; for many metabolic, stress and cell-death categories the large-scale share is 50–70% (Figure 19.4) [73]. Freeling described a reciprocal relationship between genes retained after paleotetraploidy and genes retained after ancient tandem duplication: more connected genes, including proteasomal proteins, protein kinases, motors and transcription factors, are less likely to be retained as tandem or transposed duplicates and more likely to be retained after paleotetraploidy [74]. Duplicates contribute to crop traits such as grain quality, fruit shape and flowering time [25].

### 19.6.3 Grapevine

The grapevine genome has not undergone a recent genome duplication, and its haploid content derives from three ancestral genomes, an arrangement shared by many dicotyledons [26]. Gene families tied to aroma have expanded [26]. Grapevine has 69 putatively functional terpene synthase genes, 20 partial ones and 63 probable pseudogenes, with a dense cluster of 45 on chromosome 18 [27]. Its stilbene synthase family has 48 genes, at least 32 potentially functional, whereas most stilbene-producing plants have two to five; both stilbene and chalcone synthase evolution are dominated by purifying selection [28]. The berry colour locus carries two very similar adjacent genes, *VvMYBA1* and *VvMYBA2*, either of which can regulate colour [29]. In Chardonnay, structural variants leave one in seven genes hemizygous and accrue as recessive heterozygotes in clonal lineages despite strong purifying selection [63]. A super-pangenome of nine wild North American grape species further captures sequence- to gene-level haplotype diversity [64].

### 19.6.4 Clonal crops

In a vegetatively propagated cultivar, each copy in a tandem cluster can be lost by somatic mutation in one clone, so clones can differ in gene copy number as well as in sequence.

## 19.7 How to test it with public data

### 19.7.1 Data

Tests use chromosome-level genomes with annotations, such as the 141 plant genomes in the Plant Duplicate Gene Database [23], alongside expression atlases across tissues for paralog pairs [11, 17].

### 19.7.2 Tools

Available tools include DupGen_finder to classify duplication modes [23], MCScanX for synteny and collinearity [30], WGDI and wgd for whole-genome duplications and Ks distributions [31, 32], and OrthoFinder for gene trees and duplication events [33].

### 19.7.3 Analysis

(1) Classify duplicates by mode and plot their numbers against Ks [23]. (2) Compare Kn/Ks between copies and with single-copy orthologs [8]. (3) Test expression for complementarity, gain in one copy, or reduced summed expression, using an outgroup to infer the ancestral state [11, 14]. The script [`scripts/ch19_duplication_figures.py`](../scripts/ch19_duplication_figures.py) simulates the DDC model (Figure 19.2). The script [`scripts/fig19_3_duplicate_fate_routes.py`](../scripts/fig19_3_duplicate_fate_routes.py) draws routes that can keep both copies after duplication (Figure 19.3). The script [`scripts/fig19_4_plant_retention_asymmetry.py`](../scripts/fig19_4_plant_retention_asymmetry.py) draws the plant retention asymmetry after whole-genome and small-scale duplication (Figure 19.4).

### 19.7.4 What would break the theory

The theory would be broken if most young duplicates survived neutrally for long periods, or if retained pairs showed no sign of new function, divided function or dosage effects.

## 19.8 Recent discoveries, 2015–2026

### 19.8.1 De novo gene birth from non-coding sequence

Before 2015, a 2011 review noted that every evolutionary lineage harbours orphan genes lacking detectable homologues, with de novo evolution from non-coding regions emerging alongside duplication and rearrangement [35]. In 2012, Carvunis and colleagues formalised a proto-gene model in *Saccharomyces cerevisiae*, identifying ~1,900 candidate proto-genes and suggesting that de novo gene birth from this reservoir may be more prevalent than sporadic duplication [34]. A 2015 review outlined competing hypotheses for de novo gene birth and noted a high death rate, although some de novo genes remain functional by integrating into gene networks [36].

Empirical work across diverse clades illustrates organism-specific patterns. In budding yeast, disrupting emerging coding sequences is generally inconsequential for fitness, whereas overexpression is enriched for adaptive effects compared with established genes [38]. Deep transcriptomics in *Saccharomyces cerevisiae* identified 213 de novo originated transcripts, about half in the opposite orientation to existing genes, suggesting that a large fraction are likely to co-evolve with pre-existing genes [42]. Across 13 closely related *Oryza* species, at least 175 de novo open reading frames were detected in *Oryza sativa* subspecies *japonica*, all present in transcriptomes, with translational evidence for 57% [40]. In *Arabidopsis thaliana*, 782 de novo genes were identified, and methylomes and transcriptomes from 84 accessions led to the hypothesis that DNA methylation lowers expression and increases the probability that new alleles spread and fix [41]. Among novel transcribed human open reading frames compared across primates, data indicate that survival is largely stochastic rather than shaped by selection [47].

How many lineage-specific or orphan genes truly arose de novo remains disputed. Weisman and colleagues showed that a novelty-free null model of homology detection failure explains the lack of detected homologues for a large number of lineage-specific genes in fungi and insects, while leaving a minority unexplained [45]. In four clades with multiple public annotations, mixing genome annotation methods increased the apparent number of lineage-specific genes by up to 15-fold, suggesting that annotation heterogeneity is a substantial source of potential artefact [46]. Conversely, a synteny-based comparison of yeast, fly and human genes to related taxa estimated under conservative criteria that complete sequence divergence accounts on average for at most a third of eukaryotic orphan and taxonomically restricted genes [39].

### 19.8.2 Gene-content variation across individuals in pangenomes

A review of pan-genomics notes that a single reference genome is inadequate for many purposes, with pan-genomes now being assembled for species from bacteria to humans [66]. In plants, pangenomes distinguish core genes found in all individuals from variable genes absent in some, with genes for biotic and abiotic stress commonly enriched among variable genes across plant species [65].

In humans, the Human Pangenome Reference Consortium assembled 47 phased, diploid assemblies from genetically diverse individuals, adding 119 million base pairs of euchromatic polymorphic sequence and 1,115 gene duplications relative to GRCh38 [53]. Analysing short-read data with this human pangenome reference reduced small variant discovery errors by 34% and increased structural variants detected per haplotype by 104% compared with GRCh38-based workflows [53].

Crop and wild plant pangenomes likewise document substantial within-species variation in gene presence and absence and in structural variants, with patterns specific to each taxon. In *Brassica oleracea*, nearly 20% of genes are affected by presence/absence variation, including genes annotated for disease resistance, flowering time, glucosinolate metabolism and vitamin biosynthesis [54]. Whole-genome assemblies of 54 *Brachypodium distachyon* lines yielded a pangenome containing nearly twice the number of genes found in any individual genome; genes present in only some lines evolve faster, lie closer to transposable elements and are enriched for conditionally beneficial functions such as defence and development [56]. In the *Oryza sativa*–*Oryza rufipogon* complex, 66 assembled accessions revealed 23 million sequence variants and extensive coding-gene presence and absence variation [59]. In tomato, sequences of 725 accessions uncovered 4,873 genes absent from the reference genome and indicated substantial gene loss during domestication, enriched for disease resistance [55]. Across eight *Brassica napus* genomes, more than 9.4% of genes contained large-effect mutations or structural variations, and presence/absence variation association mapping identified causal structural variants for agronomic traits missed by single-nucleotide polymorphism scans [58]. In soybean, a graph-based pangenome combining 26 newly assembled genomes with three earlier genomes enabled structural variation genotyping across 2,898 accessions [62]. In cultivated grapevine, structural variants make one in seven Chardonnay genes hemizygous and define wild–cultivated divergence outliers, including the sex-determination and berry colour loci [63]. Across nine wild North American grape species, a chromosome-scale super-pangenome graph captured haplotype variation from sequence to gene level and identified loci associated with salt tolerance [64].

## 19.9 Common mistakes

- Treating Ohno’s model of a redundant copy free to change as the usual fate [4, 8].
- Inferring subfunctionalization from expression differences without the ancestral state [14].
- Mixing duplicates from whole-genome and small-scale duplication in one analysis [21, 23].
- Counting genes in a family without separating functional genes from pseudogenes and fragments [27].

## 19.10 Open questions

### 19.10.1 What share of retained duplicates in plants is due to each fate, and how does it change with age?

Duplicate-evolution models make different predictions at different stages of a pair’s life, and there is no consensus on how duplicates are fixed and kept [10]. Across 141 plant genomes, whole-genome duplicate numbers fall exponentially with age whereas tandem and proximal pairs do not [23], and whole-genome duplication has a unique retention profile of duplicated genes [69]. Functional genomics provides tools to test neofunctionalisation, subfunctionalisation, back-up compensation, dosage amplification and entanglement [68]. Time-resolved ancestral-state comparisons across plant duplication modes could help clarify how each fate’s share shifts with age.

### 19.10.2 How often is the new function of a copy a secondary property that was already present?

The apparent new function of a duplicated copy is often a secondary property that was already present in the ancestral gene [21]. Rodent daughter copies showed accelerated divergence 4–12 million years after duplication [70], and deletion tests in yeast separated genes with likely new essential functions from genes retaining functional overlap [67]. These observations may not by themselves show whether an activity pre-dated duplication. Combining phylogenetic inference with functional assays of reconstructed ancestral single-copy genes could help clarify how often duplication amplifies pre-existing secondary activities.

### 19.10.3 Why are tandem duplicates in plant defence genes kept at a steady rate?

Across 141 plant genomes, tandem and proximal duplicates show no significant decline with age and are biased towards self-defence functions [23]. Crop pan-genomes also reveal extensive within-species genome content variation [60], with biotic and abiotic stress genes commonly enriched among variable genes across plant species [65]. Whether steady tandem counts reflect continuous birth-and-death turnover or selective retention of diverse stress loci remains unresolved; population-level pangenome comparisons across related plant species could help clarify these dynamics.

### 19.10.4 How do grapevine terpene and stilbene synthase clusters vary among cultivars and clones?

Grapevine carries 69 putatively functional terpene synthase genes, 20 partial genes and 63 probable pseudogenes, including a dense cluster of 45 on chromosome 18 [27], plus 48 stilbene synthase genes, at least 32 potentially functional [28]. Structural variants leave one in seven Chardonnay genes hemizygous and accrue in clonal lineages [63], while a super-pangenome of nine wild North American grape species reveals genomic diversity from sequence to gene level [64]. Haplotype-resolved pangenomes spanning cultivars and somatic clones would clarify how copy number and intact gene counts vary within both clusters.

### 19.10.5 How many orphan genes are functional and when do they become essential?

Understanding how de novo and orphan genes integrate into pre-existing functions and become essential remains an open challenge [37]. Despite a high death rate, some de novo genes persist by integrating into gene networks [36], and antagonistic co-evolution has been suggested as a possible key factor for new essential genes [37]. Existing studies point in different directions: homology detection failure explains a large number of lineage-specific genes in fungi and insects while leaving a minority unexplained [45], whereas conservative synteny comparisons in yeast, fly and human attributed on average at most a third to complete divergence [39]. Novel transcribed human open reading frames show largely stochastic survival [47], while roughly half of 213 yeast de novo transcripts overlap existing genes in the opposite orientation [42]. Combining expression, ribosome profiling and functional perturbation across populations and related species could help settle how many orphan genes are functional and when essentiality arises.

### 19.10.6 What share of retained duplicates arises by subfunctionalisation, neofunctionalisation or dosage?

Genome-wide estimates of the share of subfunctionalisation vary with organism and method [9, 11, 14]. In yeast and humans, interaction and expression patterns fit rapid subfunctionalisation followed by prolonged neofunctionalisation [9], whereas young mammalian duplicates rarely subfunctionalise expression and are mostly down-regulated [11], and almost two-thirds of young retained *Drosophila* pairs undergo neofunctionalisation [14]. Other datasets complicate any single ranking: rodent daughter copies show 5-fold rate acceleration 4–12 million years after duplication alongside expression divergence [70]; six of nine fixed or nearly fixed *Drosophila* duplications show signs of positive selection, likely because of dosage effects [71]; yeast paralog deletions implicate functional entanglement [67]; and whole-genome duplication produces distinct retention profiles [69]. Multi-clade comparisons integrating ancestral expression, dosage and genetic interactions across duplication ages could help clarify the relative share of each fate.

### 19.10.7 Which genes are specific to humans, and what do they do?

Transcriptomes of human, chimpanzee, macaque and mouse revealed over five thousand new multiexonic transcriptional events in human and/or chimpanzee, generally with little evidence of purifying selection [43]. *ARHGAP11B* drove neocortical progenitor proliferation and more elaborate brains when expressed in developing mice [49]. Three *NOTCH2NL* paralogs expressed in radial glia enhance Notch signalling and provide 1q21.1 syndrome breakpoints, suggesting they may have contributed to neocortex expansion [50]. In human fetal cortex, 35 hominid-specific duplicated genes showed robust, dynamic expression during cortical neurogenesis, and *NOTCH2NL* paralogs promoted clonal expansion of cortical progenitors by inhibiting cis Delta/Notch interactions [51]. *SRGAP2* duplicated three times exclusively in humans (~3.4, ~2.4 and ~1 million years ago), and the data suggest that incomplete duplication created a novel function, antagonising parental *SRGAP2* function, 2–3 million years ago [52]. Systematic functional assays across candidate duplicates and de novo loci could help clarify which human-specific genes have biological roles and what they do.

## Figures

![Figure 19.1](../figures/ch19/published/qiao2019_fig3.png)

**Figure 19.1.** Changes in abundance of different modes of duplicated gene pairs over time. a The distribution of number of gene pairs derived from different modes of duplication in 141 plant genomes. Genomes with abnormal Ks peaks because fragmented assembly hindered the identification of large syntenic blocks were not included. b The fitted Ks peak corresponding to the most recent WGD for each species. c–g The relationship between the log10-transformed number of different types of gene pairs and Ks peak of WGD genes from different taxa, excluding those taxa with abnormal Ks peaks due to fragmented assembly. c WGD-pairs. d TD-pairs: transposed gene pairs. e PD-pairs: proximal gene pairs. f TRD-pairs: transposed gene pairs. g DSD-pairs: dispersed gene pairs. Exponential fit and linear regression analysis were performed. The exponential equation was annotated in subplots c, f, and g; Pearson correlation coefficient (r) was annotated in subplots d and e. (In the paper, TD-pairs are tandem duplicate pairs; the caption is reproduced as published.) Reproduced unchanged from Qiao X, Li Q, Yin H, et al. (2019) Gene duplication and evolution in recurring polyploidization–diploidization cycles in plants. *Genome Biology* 20:38, Figure 3. https://doi.org/10.1186/s13059-019-1650-2. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 19.2](../figures/ch19/fig19_2_subfunctionalization.png)

**Figure 19.2.** (a) Probability that both copies of a new duplicate are kept by subfunctionalization in a DDC model, against the number of independent regulatory subfunctions per gene, z. Degenerative mutations are fixed one at a time: a null mutation of either copy (relative rate 1) or the loss of one subfunction (relative rate r per subfunction, r = 0.25, 1 or 4). A loss is fixed only if another working copy still carries that subfunction. The pair is lost when one copy becomes a null and kept when each copy has lost a subfunction that the other still carries. No new functions arise; 20,000 pairs per point. (b) What the model shows. Made with [`scripts/ch19_duplication_figures.py`](../scripts/ch19_duplication_figures.py), seed 20261126.

![Figure 19.3](../figures/ch19/fig19_3_duplicate_fate_routes.png)

**Figure 19.3.** Routes that can keep both copies after gene duplication. (a) Four routes: classical neofunctionalization, in which a redundant copy is usually lost and only rarely gains a new function [1, 4]; innovation–amplification–divergence, in which selection for an ancestral side activity first favours extra copies and then improvement of one copy [72]; DDC subfunctionalization, in which complementary degenerative losses make both copies essential [2, 5]; and escape from adaptive conflict, in which each copy improves one of two ancestral functions that could not both be optimized in a single gene [4, 16]. (b) What later work added: most copies are lost within a few million years [7]; survivors are often under purifying selection from early on [4, 8]; and later neofunctionalization can follow rapid subfunctionalization [9]. Made with [`scripts/fig19_3_duplicate_fate_routes.py`](../scripts/fig19_3_duplicate_fate_routes.py).

![Figure 19.4](../figures/ch19/fig19_4_plant_retention_asymmetry.png)

**Figure 19.4.** Retention differs after whole-genome and small-scale duplication in plants. (a) Share of Arabidopsis genes created since Ks = 5 that Maere et al. (2005) attributed to the three whole-genome duplications: about 90% of transcription factors, 92% of developmental genes, and 99% of kinases and signal-transduction genes [73]. (b) Reciprocal retention under gene balance: connected genes are more often kept after paleotetraploidy and less often kept after tandem or transposed duplication [74]. Made with [`scripts/fig19_4_plant_retention_asymmetry.py`](../scripts/fig19_4_plant_retention_asymmetry.py).

## References

1. Ohno S (1970) Evolution by Gene Duplication. *Springer, Berlin*. https://doi.org/10.1007/978-3-642-86659-3
2. Force A, Lynch M, Pickett FB, et al. (1999) Preservation of Duplicate Genes by Complementary, Degenerative Mutations. *Genetics* 151:1531-1545. https://doi.org/10.1093/genetics/151.4.1531
3. Walsh JB (1995) How often do duplicated genes evolve new functions? *Genetics* 139:421-428. https://doi.org/10.1093/genetics/139.1.421
4. Hughes AL (1994) The evolution of functionally novel proteins after gene duplication. *Proceedings of the Royal Society of London. Series B: Biological Sciences* 256:119-124. https://doi.org/10.1098/rspb.1994.0058
5. Lynch M, Force A (2000) The Probability of Duplicate Gene Preservation by Subfunctionalization. *Genetics* 154:459-473. https://doi.org/10.1093/genetics/154.1.459
6. Lynch M, O'Hely M, Walsh B, et al. (2001) The Probability of Preservation of a Newly Arisen Gene Duplicate. *Genetics* 159:1789-1804. https://doi.org/10.1093/genetics/159.4.1789
7. Lynch M, Conery JS (2000) The Evolutionary Fate and Consequences of Duplicate Genes. *Science* 290:1151-1155. https://doi.org/10.1126/science.290.5494.1151
8. Kondrashov FA, Rogozin IB, Wolf YI, et al. (2002) Selection in the evolution of gene duplications. *Genome Biology* 3:research0008.1. https://doi.org/10.1186/gb-2002-3-2-research0008
9. He X, Zhang J (2005) Rapid Subfunctionalization Accompanied by Prolonged and Substantial Neofunctionalization in Duplicate Gene Evolution. *Genetics* 169:1157-1164. https://doi.org/10.1534/genetics.104.037051
10. Innan H, Kondrashov F (2010) The evolution of gene duplications: classifying and distinguishing between models. *Nature Reviews Genetics* 11:97-108. https://doi.org/10.1038/nrg2689
11. Lan X, Pritchard JK (2016) Coregulation of tandem duplicate genes slows evolution of subfunctionalization in mammals. *Science* 352:1009-1013. https://doi.org/10.1126/science.aad8411
12. Zhang J, Rosenberg HF, Nei M (1998) Positive Darwinian selection after gene duplication in primate ribonuclease genes. *Proceedings of the National Academy of Sciences* 95:3708-3713. https://doi.org/10.1073/pnas.95.7.3708
13. Kellis M, Birren BW, Lander ES (2004) Proof and evolutionary analysis of ancient genome duplication in the yeast Saccharomyces cerevisiae. *Nature* 428:617-624. https://doi.org/10.1038/nature02424
14. Assis R, Bachtrog D (2013) Neofunctionalization of young duplicate genes in Drosophila. *Proceedings of the National Academy of Sciences* 110:17409-17414. https://doi.org/10.1073/pnas.1313759110
15. Hittinger CT, Carroll SB (2007) Gene duplication and the adaptive evolution of a classic genetic switch. *Nature* 449:677-681. https://doi.org/10.1038/nature06151
16. Des Marais DL, Rausher MD (2008) Escape from adaptive conflict after duplication in an anthocyanin pathway gene. *Nature* 454:762-765. https://doi.org/10.1038/nature07092
17. Duarte JM, Cui L, Wall PK, et al. (2006) Expression Pattern Shifts Following Duplication Indicative of Subfunctionalization and Neofunctionalization in Regulatory Genes of Arabidopsis. *Molecular Biology and Evolution* 23:469-478. https://doi.org/10.1093/molbev/msj051
18. Adams KL, Cronn R, Percifield R, et al. (2003) Genes duplicated by polyploidy show unequal contributions to the transcriptome and organ-specific reciprocal silencing. *Proceedings of the National Academy of Sciences* 100:4649-4654. https://doi.org/10.1073/pnas.0630618100
19. Qian W, Liao BY, Chang AYF, et al. (2010) Maintenance of duplicate genes and their functional redundancy by reduced expression. *Trends in Genetics* 26:425-430. https://doi.org/10.1016/j.tig.2010.07.002
20. Gout JF, Lynch M (2015) Maintenance and Loss of Duplicated Genes by Dosage Subfunctionalization. *Molecular Biology and Evolution* 32:2141-2148. https://doi.org/10.1093/molbev/msv095
21. Conant GC, Wolfe KH (2008) Turning a hobby into a job: How duplicated genes find new functions. *Nature Reviews Genetics* 9:938-950. https://doi.org/10.1038/nrg2482
22. Blanc G, Wolfe KH (2004) Functional divergence of duplicated genes formed by polyploidy during Arabidopsis evolution. *The Plant Cell* 16:1679-1691. https://doi.org/10.1105/tpc.021410
23. Qiao X, Li Q, Yin H, et al. (2019) Gene duplication and evolution in recurring polyploidization–diploidization cycles in plants. *Genome Biology* 20:38. https://doi.org/10.1186/s13059-019-1650-2
24. Jiao Y, Wickett NJ, Ayyampalayam S, et al. (2011) Ancestral polyploidy in seed plants and angiosperms. *Nature* 473:97-100. https://doi.org/10.1038/nature09916
25. Panchy N, Lehti-Shiu M, Shiu SH (2016) Evolution of Gene Duplication in Plants. *Plant Physiology* 171:2294-2316. https://doi.org/10.1104/pp.16.00523
26. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
27. Martin DM, Aubourg S, Schouwey MB, et al. (2010) Functional Annotation, Genome Organization and Phylogeny of the Grapevine (Vitis vinifera) Terpene Synthase Gene Family Based on Genome Assembly, FLcDNA Cloning, and Enzyme Assays. *BMC Plant Biology* 10:226. https://doi.org/10.1186/1471-2229-10-226
28. Parage C, Tavares R, Réty S, et al. (2012) Structural, Functional, and Evolutionary Analysis of the Unusually Large Stilbene Synthase Gene Family in Grapevine. *Plant Physiology* 160:1407-1419. https://doi.org/10.1104/pp.112.202705
29. Walker AR, Lee E, Bogs J, et al. (2007) White grapes arose through the mutation of two similar and adjacent regulatory genes. *The Plant Journal* 49:772-785. https://doi.org/10.1111/j.1365-313X.2006.02997.x
30. Wang Y, Tang H, DeBarry JD, et al. (2012) MCScanX: a toolkit for detection and evolutionary analysis of gene synteny and collinearity. *Nucleic Acids Research* 40:e49-e49. https://doi.org/10.1093/nar/gkr1293
31. Sun P, Jiao B, Yang Y, et al. (2022) WGDI: A user-friendly toolkit for evolutionary analyses of whole-genome duplications and ancestral karyotypes. *Molecular Plant* 15:1841-1851. https://doi.org/10.1016/j.molp.2022.10.018
32. Zwaenepoel A, Van de Peer Y (2019) wgd—simple command line tools for the analysis of ancient whole-genome duplications. *Bioinformatics* 35:2153-2155. https://doi.org/10.1093/bioinformatics/bty915
33. Emms DM, Kelly S (2019) OrthoFinder: phylogenetic orthology inference for comparative genomics. *Genome Biology* 20:238. https://doi.org/10.1186/s13059-019-1832-y
[34] Carvunis AR, Rolland T, Wapinski I, et al. (2012) Proto-genes and de novo gene birth. *Nature* 487:370-374. https://doi.org/10.1038/nature11184
[35] Tautz D, Domazet-Lošo T (2011) The evolutionary origin of orphan genes. *Nature Reviews Genetics* 12:692-702. https://doi.org/10.1038/nrg3053
[36] Schlötterer C (2015) Genes from scratch – the evolutionary fate of de novo genes. *Trends in Genetics* 31:215-219. https://doi.org/10.1016/j.tig.2015.02.007
[37] McLysaght A, Hurst LD (2016) Open questions in the study of de novo genes: what, how and why. *Nature Reviews Genetics* 17:567-578. https://doi.org/10.1038/nrg.2016.78
[38] Vakirlis N, Acar O, Hsu B, et al. (2020) De novo emergence of adaptive membrane proteins from thymine-rich genomic sequences. *Nature Communications* 11:781. https://doi.org/10.1038/s41467-020-14500-z
[39] Vakirlis N, Carvunis AR, McLysaght A (2020) Synteny-based analyses indicate that sequence divergence is not the main source of orphan genes. *eLife* 9:e53500. https://doi.org/10.7554/elife.53500
[40] Zhang L, Ren Y, Yang T, et al. (2019) Rapid evolution of protein diversity by de novo origination in Oryza. *Nature Ecology & Evolution* 3:679-690. https://doi.org/10.1038/s41559-019-0822-5
[41] Li ZW, Chen X, Wu Q, et al. (2016) On the Origin of De Novo Genes in Arabidopsis thaliana Populations. *Genome Biology and Evolution* 8:2190-2202. https://doi.org/10.1093/gbe/evw164
[42] Blevins WR, Ruiz-Orera J, Messeguer X, et al. (2021) Uncovering de novo gene birth in yeast using deep transcriptomics. *Nature Communications* 12:604. https://doi.org/10.1038/s41467-021-20911-3
[43] Ruiz-Orera J, Hernandez-Rodriguez J, Chiva C, et al. (2015) Origins of De Novo Genes in Human and Chimpanzee. *PLOS Genetics* 11:e1005721. https://doi.org/10.1371/journal.pgen.1005721
[45] Weisman CM, Murray AW, Eddy SR (2020) Many, but not all, lineage-specific genes can be explained by homology detection failure. *PLOS Biology* 18:e3000862. https://doi.org/10.1371/journal.pbio.3000862
[46] Weisman CM, Murray AW, Eddy SR (2022) Mixing genome annotation methods in a comparative analysis inflates the apparent number of lineage-specific genes. *Current Biology* 32:2632-2639.e2. https://doi.org/10.1016/j.cub.2022.04.085
[47] Dowling D, Schmitz JF, Bornberg-Bauer E (2020) Stochastic Gain and Loss of Novel Transcribed Open Reading Frames in the Human Lineage. *Genome Biology and Evolution* 12:2183-2195. https://doi.org/10.1093/gbe/evaa194
[49] Florio M, Albert M, Taverna E, et al. (2015) Human-specific gene ARHGAP11B promotes basal progenitor amplification and neocortex expansion. *Science* 347:1465-1470. https://doi.org/10.1126/science.aaa1975
[50] Fiddes IT, Lodewijk GA, Mooring M, et al. (2018) Human-Specific NOTCH2NL Genes Affect Notch Signaling and Cortical Neurogenesis. *Cell* 173:1356-1369.e22. https://doi.org/10.1016/j.cell.2018.03.051
[51] Suzuki IK, Gacquer D, Van Heurck R, et al. (2018) Human-Specific NOTCH2NL Genes Expand Cortical Neurogenesis through Delta/Notch Regulation. *Cell* 173:1370-1384.e16. https://doi.org/10.1016/j.cell.2018.03.067
[52] Dennis MY, Nuttle X, Sudmant PH, et al. (2012) Evolution of Human-Specific Neural SRGAP2 Genes by Incomplete Segmental Duplication. *Cell* 149:912-922. https://doi.org/10.1016/j.cell.2012.03.033
[53] Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
[54] Golicz AA, Bayer PE, Barker GC, et al. (2016) The pangenome of an agronomically important crop plant Brassica oleracea. *Nature Communications* 7:13390. https://doi.org/10.1038/ncomms13390
[55] Gao L, Gonda I, Sun H, et al. (2019) The tomato pan-genome uncovers new genes and a rare allele regulating fruit flavor. *Nature Genetics* 51:1044-1051. https://doi.org/10.1038/s41588-019-0410-2
[56] Gordon SP, Contreras-Moreira B, Woods DP, et al. (2017) Extensive gene content variation in the Brachypodium distachyon pan-genome correlates with population structure. *Nature Communications* 8:2184. https://doi.org/10.1038/s41467-017-02292-8
[58] Song JM, Guan Z, Hu J, et al. (2020) Eight high-quality genomes reveal pan-genome architecture and ecotype differentiation of Brassica napus. *Nature Plants* 6:34-45. https://doi.org/10.1038/s41477-019-0577-7
[59] Zhao Q, Feng Q, Lu H, et al. (2018) Pan-genome analysis highlights the extent of genomic variation in cultivated and wild rice. *Nature Genetics* 50:278-284. https://doi.org/10.1038/s41588-018-0041-z
[60] Della Coletta R, Qiu Y, Ou S, et al. (2021) How the pan-genome is changing crop genomics and improvement. *Genome Biology* 22:3. https://doi.org/10.1186/s13059-020-02224-8
[62] Liu Y, Du H, Li P, et al. (2020) Pan-Genome of Wild and Cultivated Soybeans. *Cell* 182:162-176.e13. https://doi.org/10.1016/j.cell.2020.05.023
[63] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[64] Cochetel N, Minio A, Guarracino A, et al. (2023) A super-pangenome of the North American wild grape species. *Genome Biology* 24:290. https://doi.org/10.1186/s13059-023-03133-2
[65] Bayer PE, Golicz AA, Scheben A, et al. (2020) Plant pan-genomes are the new reference. *Nature Plants* 6:914-920. https://doi.org/10.1038/s41477-020-0733-0
[66] Sherman RM, Salzberg SL (2020) Pan-genomics in the human genome era. *Nature Reviews Genetics* 21:243-254. https://doi.org/10.1038/s41576-020-0210-7
[67] Kuzmin E, VanderSluis B, Nguyen Ba AN, et al. (2020) Exploring whole-genome duplicate gene retention with complex genetic interaction analysis. *Science* 368:eaaz5667. https://doi.org/10.1126/science.aaz5667
[68] Kuzmin E, Taylor JS, Boone C (2022) Retention of duplicated genes in evolution. *Trends in Genetics* 38:59-72. https://doi.org/10.1016/j.tig.2021.06.016
[69] Van de Peer Y, Mizrachi E, Marchal K (2017) The evolutionary significance of polyploidy. *Nature Reviews Genetics* 18:411-424. https://doi.org/10.1038/nrg.2017.26
[70] Pegueroles C, Laurie S, Albà MM (2013) Accelerated Evolution after Gene Duplication: A Time-Dependent Process Affecting Just One Copy. *Molecular Biology and Evolution* 30:1830-1842. https://doi.org/10.1093/molbev/mst083
[71] Cardoso-Moreira M, Arguello JR, Gottipati S, et al. (2016) Evidence for the fixation of gene duplications by positive selection in Drosophila. *Genome Research* 26:787-798. https://doi.org/10.1101/gr.199323.115
[72] Bergthorsson U, Andersson DI, Roth JR (2007) Ohno's dilemma: Evolution of new genes under continuous selection. *Proceedings of the National Academy of Sciences* 104:17004-17009. https://doi.org/10.1073/pnas.0707158104
[73] Maere S, De Bodt S, Raes J, et al. (2005) Modeling gene and genome duplications in eukaryotes. *Proceedings of the National Academy of Sciences* 102:5454-5459. https://doi.org/10.1073/pnas.0501102102
[74] Freeling M (2009) Bias in Plant Gene Content Following Different Sorts of Duplication: Tandem, Whole-Genome, Segmental, or by Transposition. *Annual Review of Plant Biology* 60:433-453. https://doi.org/10.1146/annurev.arplant.043008.092122
[75] Lynch M, Conery JS (2003) The evolutionary demography of duplicate genes. *Journal of Structural and Functional Genomics* 3:35-44. https://doi.org/10.1023/A:1022696612931
