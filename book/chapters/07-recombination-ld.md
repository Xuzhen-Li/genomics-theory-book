# Chapter 7. Recombination landscapes and linkage disequilibrium

**Status: Verified.** Simulation and empirical data confirm the core theory: genetic drift generates linkage disequilibrium (LD), recombination breaks it down, and 4Nc governs expected r². Broad-scale LD-based recombination maps agree with pedigree and direct crossover maps. In many species, recombination concentrates in hotspots. Mammals rely mainly on PRDM9 to place these hotspots; plants lack PRDM9 and concentrate crossovers near gene promoters. Two questions stay open: how to separate recombination from demography and selection in LD maps, and why crossover profiles vary so widely across species.

Related notes in this repository: [hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md), [barton-1995-linkage-limits](../../theories/barton-1995-linkage-limits/THEORY.md), [gene-conversion](../../theories/gene-conversion/THEORY.md), [otto-barton-1997-recombination-modifier](../../theories/otto-barton-1997-recombination-modifier/THEORY.md).

## 7.1 Statement and history

### 7.1.1 Statement of the theory

For two biallelic loci with allele frequencies pA and pB, the linkage disequilibrium coefficient is D = pAB − pA pB. Two normalised measures are standard: D′ = D / Dmax, where Dmax is the maximum |D| permitted by the allele frequencies, and r² = D² / [pA (1 − pA) pB (1 − pB)]. Missing a single haplotype suffices for D′ to reach 1. By contrast, r² reaches 1 only when both loci share the same minor-allele frequency (Figure 7.3b) [30, 84, 85]. Lewontin’s bounds mean that high r² reflects allele-frequency matching alongside allelic association, so it cannot be read as physical proximity alone [30, 85]. Hedrick cautioned that gametic disequilibrium measures must always be interpreted under these frequency constraints [84].

Using an identity-by-descent argument, Sved related LD to the probability that a chromosome segment is homozygous by descent, giving the approximation E[r²] ≈ 1/(1 + 4Nc) [3]. Under recurrent mutation and genetic drift, Ohta and Kimura derived the steady-state expectation E[r²] ≈ (10 + ρ) / (22 + 13ρ + ρ²), where ρ = 4Nec [31, 82]. The two curves diverge most at low ρ. At ρ = 1, the Ohta–Kimura expectation is 0.3056 against 0.5000 for Sved; at ρ = 50, they converge to 0.0189 and 0.0196 (Figure 7.3a). Hill and Weir derived the sampling variances of squared LD in finite populations [86], while Hill analysed the estimation of D and related statistics in random-mating samples [64]. Sampling n haplotypes imposes a floor near 1/n on observed r²: with n = 50, equilibrium r² cannot be estimated below roughly 0.02 even if the true population value is smaller (Figure 7.3a) [32, 64, 86].

Hudson’s coalescent with recombination ties LD directly to genealogies (Chapter 5) [4]. Under the neutral infinite-sites model, McVean proved that LD equals the covariance in coalescence times between genomic positions, showing how population growth, bottlenecks and structure alter LD [34]. Two sampling stages shape observed disequilibrium. One is gametic sampling across generations (governed by effective population size Ne and mating structure), and the other is finite sampling of n individuals; variance is identical under monoecy (with or without random selfing) and random-pairing dioecy, and slightly higher under monogamy [32]. Two-locus neutral sampling distributions support tests for unusual LD and maximum-likelihood or composite-likelihood estimation of recombination [33]. Lewontin showed that D′ is not genuinely independent of allele frequency and that no multilocus association measure can satisfy that property in general [30]. Nordborg and Tavaré reviewed how demographic history leaves its own LD signature in a sample, independent of recombination [107].

### 7.1.2 History and key papers

Lewontin and Kojima examined the evolutionary dynamics of complex polymorphisms, defining when linkage and epistasis sustain multilocus associations [83]. Lewontin next analysed how selection and linkage interact in multilocus systems [1]. Hill and Robertson then studied the joint effect of population size N and recombination fraction c on pairwise LD. Starting from linkage equilibrium, mean D remains zero. Mean D², however, rises before falling as loci fix, and within-line r² depends on N and c [2]. Earlier, the same authors had shown that linkage restricts the response to artificial selection when favourable alleles arise on different backgrounds [110]. After deriving the steady state under drift and recurrent mutation [82], Ohta and Kimura analysed LD between two segregating nucleotide sites under a steady mutational flux in a finite population [31]. Pritchard and Przeworski tested these predictions against human data [5]; Slatkin treated LD both as a sensitive probe of evolutionary forces and as a mapping tool [6]; and Flint-Garcia and colleagues reviewed plant LD structure and its use in association mapping [7]. Across 19 genomic regions, Reich and colleagues found that LD around common alleles typically extends 60 kb in a United States population of north-European descent (pointing to a demographic event roughly 27,000–53,000 years ago), compared with much shorter tracts in a Nigerian population [35]. Li and Stephens introduced a multilocus statistical model tying SNP haplotypes directly to recombination without assuming discrete LD blocks, enabling chromosome-wide estimation of fine-scale rates and hotspots [36]. McVean, Awadalla and Fearnhead followed with a coalescent composite-likelihood method for estimating recombination from sequence data, forming the core of LDhat [103]. Stumpf and McVean reviewed population-genetic recombination estimators and their shared assumptions [104].

## 7.2 What the theory predicts

### 7.2.1 Decay with distance

Expected r² declines with physical distance. Its decay rate is governed by 4Nc (never by c alone), levelling off at a sample-size floor (Figure 7.2). Under two-stage sampling, finite sample size n adds to the variance of observed disequilibrium alongside gametic drift governed by Ne [32]. Both the Ohta–Kimura and Sved curves decrease with ρ, yet they diverge at low ρ, and adding 1/n shifts the entire curve upward (Figure 7.3a) [3, 31, 64]. Comparing decay distances across studies therefore demands matching n, minor-allele-frequency cutoffs and LD statistics [6, 84].

### 7.2.2 Mating system and history

Selfing lowers effective recombination, and bottlenecks shrink N. Both extend LD. Genealogically, bottlenecks, growth and population structure reshape LD by altering the covariance of coalescence times between linked sites [34, 107]. Consider a 50:50 admixture of two populations differing by 0.40 in allele frequency at each of two loci: initial disequilibrium is D0 = 0.0400 and initial r² is 0.0256. Disequilibrium then decays as Dt = (1 − r)^t D0, yielding r² half-lives of 346.4 generations at r = 0.001, 34.5 generations at r = 0.01 and 6.8 generations at r = 0.05 (Figure 7.4a) [108, 109]. Admixture LD can thus persist between loosely linked markers for many generations after ordinary drift–recombination LD has vanished.

### 7.2.3 Fine-scale maps from LD

When recombination varies along chromosomes, multi-SNP LD patterns allow estimation of a population-scaled recombination map. Up to scaling, it should match pedigree or crossover maps. Multilocus haplotype models infer fine-scale rate variation without assuming block-like LD [36], while recurrent neural networks trained on genotype alignments predict recombination profiles straight from sequence columns [62]. Because LD methods estimate ρ = 4Nec, conversion to centimorgans requires an Ne specific to the same sample and epoch [15, 104, 105]. Changes in population size alter two-locus likelihoods, so constant-size composite likelihoods can mis-scale local rates [105].

### 7.2.4 Heterogeneity

When crossovers cluster tightly, a tiny fraction of the genome carries most recombination. In eukaryotes, SPO11-induced meiotic double-strand breaks (DSBs) concentrate in permissive chromatin instead of occurring uniformly along chromosomes [48, 125]. In a computed hotspot profile where 5% of windows have a 20-fold elevated rate, the hottest 5% of sequence captures 51% of all recombination, giving a Lorenz Gini coefficient of 0.4628 (Figure 7.4b). Under uniform rates, Gini equals 0. This concentration illustrates the qualitative hotspot prediction, not any specific empirical map [8, 9].

### 7.2.5 Allele-frequency bounds on r²

When |D′| = 1, r²_max equals 1.0000 if both loci sit at frequency 0.50 or both sit at 0.20. The same holds at frequencies 0.80 and 0.20. Complementary coding equates their minor-allele frequencies. Yet if one locus is at 0.50 and the other at 0.10, r²_max drops to 0.1111 despite |D′| = 1 (Figure 7.3b) [30, 85]. Association scans that use r² as a proxy for distance therefore understate LD whenever marker and causal allele frequencies disagree [84, 85].

### 7.2.6 Interference and the obligate crossover

Most sexual eukaryotes require at least one crossover per bivalent while suppressing additional crossovers nearby on the same chromosome [70, 74]. Gamma and renewal models space crossovers more evenly than a Poisson process, quantifying interference strength through a shape parameter [91, 92]. Pedigree maps detect interference in humans and show that its strength differs between sexes [93]. The beam-film model frames crossover designation as mechanical stress relief along the chromosome axis [94]. Local recombination rates are therefore not independent across intervals. Raising or lowering crossover frequency at one site alters the probability of another nearby [74, 94].

## 7.3 Evidence for

### 7.3.1 Hotspots in humans

Using SNP data from European and African samples, McVean and colleagues found local recombination rates spanning four orders of magnitude, with 50% of recombination occurring in under 10% of the sequence and hotspots spaced on average every 200 kb or less [8]. Myers and colleagues mapped over 25,000 hotspots and proposed a two-stage model in which hotspots arise stochastically under constrained broad-scale rates [9]. Models that represent hotspots explicitly sharpen these estimates [10]. An early survey of 74 human genes detected clear hotspot evidence in 47% (35 of 74); G+C content and nucleotide diversity tracked local rate, yet no primary sequence motif predicted exact hotspot positions consistently [37]. Human MHC class II displays strongly punctate recombination, and subsequent studies uncovered intense, tightly localised gene conversion inside human crossover hotspots [8, 95].

### 7.3.2 Agreement with pedigrees

A human pedigree map built from 1,257 meioses linked recombination to cytogenetic bands and sequence features while showing differences between maternal and paternal maps [11]. Later Icelandic pedigrees separated fine-scale rate variation across sexes, populations and individuals [102]. Coop and colleagues mapped crossovers at high resolution. They documented extensive fine-scale variation among humans [101]. In Drosophila, LDhelmet maps derived from LD agree broadly with experimental genetic maps (Figure 7.1) [12]. Parent–offspring whole-genome sequencing in humans has also produced sequence-level crossover maps, revealing fewer crossovers inside transcribed regions [39]. Single-sperm sequencing identified factors governing which breaks resolve as crossovers [38].

### 7.3.3 PRDM9

Human and mouse studies identified the histone methyltransferase PRDM9 as a primary determinant of meiotic recombination hotspots [13, 14, 96]. Variation at PRDM9 strongly alters hotspot activity and meiotic instability in humans [97]. Demography-aware maps across 26 human populations confirmed that PRDM9 polymorphism drives inter-population differences in recombination profiles [15]. PRDM9 is a zinc-finger protein. It binds specific DNA motifs, trimethylates histone H3 at lysines 4 and 36, and promotes hotspot recruitment to the chromosome axis [40, 98]. In mice, recombination is steered away from functional elements, matching PRDM9 targeting of intergenic motifs while avoiding promoters [100].

![Figure 7.6](../figures/ch07/fig07_6_prdm9_hotspot_designation.png)

**Figure 7.6. PRDM9 hotspot designation, motif erosion and plant promoter hotspots.** Left: in mammals and other vertebrates with a complete *PRDM9* ortholog, the PRDM9 zinc-finger array binds a target sequence motif and its PR/SET domain deposits H3K4me3 and H3K36me3, and hotspots associate with the chromosome axis, where SPO11 makes the double-strand break [13, 14, 40]. Repair that uses a mutated ("cold") homologue as template can copy the inactivated motif over the active motif by biased gene conversion, driving motif erosion and favouring new PRDM9 zinc-finger alleles in a Red Queen-like cycle of rapid hotspot turnover [14, 15, 41]. Right: in plants such as *Arabidopsis thaliana* (and in vertebrates that have lost *PRDM9*), hotspots instead lie in open chromatin at gene promoters and terminators, marked by low nucleosome density, H2A.Z, H3K4me3 and low DNA methylation, and these hotspots are evolutionarily more stable [16, 42]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [13, 14, 15, 16, 40, 41, 42].

### 7.3.4 Plants

Arabidopsis thaliana lacks PRDM9. Its crossovers rise towards gene promoters and terminators, with hotspots tied to H2A.Z, H3K4me3, low nucleosome density and low DNA methylation [16]. LD across 19 accessions placed hotspots preferentially in intergenic regions [17]. Global samples show LD decaying within roughly 1 cM or 250 kb [18], shrinking to within 50 kb in a 96-individual sample [19]. An ultra-high-density map exceeding 17,000 crossovers revealed suppression across structural variants [20]. Tetrad resequencing in A. thaliana separated crossover-associated gene conversions from shorter non-crossover conversions averaging about 25–50 bp [69]. In maize, recombination is stable and predictable across diverse lines and correlates with genetic load [123]. In potato, meiotic crossovers track open chromatin and are enriched for Stowaway transposons [124].

### 7.3.5 Molecular outcomes of a double-strand break

Spo11 catalyses meiosis-specific double-strand breaks [125]. The double-strand-break repair model explains both crossover and non-crossover outcomes [87]. In yeast, non-crossovers and crossovers diverge in timing and genetic control [88], and high-resolution mapping recovered both classes genome-wide [89]. Hunter reviewed meiotic recombination as a single process that repairs programmed breaks while shuffling alleles [90]. Gene conversion without crossing over still transfers alleles between homologues [69, 95]. A local conversion tract is distinct from a map-altering crossover.

![Figure 7.5](../figures/ch07/fig07_5_dsb_repair_crossover_noncrossover.png)

**Figure 7.5. Molecular outcomes of a meiotic double-strand break.** Programmed SPO11 cleavage on one homologue (blue, carrying flanking markers A and B), followed by 5′→3′ resection, exposes 3′ single-stranded DNA overhangs that invade the intact homologous duplex (orange, markers a and b) to form a D-loop and prime new DNA synthesis. Second-end capture produces a double Holliday junction (dHJ, pathway 3a), whose resolution can exchange flanking markers (A–b and a–B) alongside a local gene conversion tract [38, 69]. Alternatively, synthesis-dependent strand annealing (SDSA, pathway 3b) dissociates the extended strand and re-anneals it to the broken homologue, yielding a non-crossover (parental flanking markers A–B and a–b) with a local gene conversion tract [69]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [38, 69].

## 7.4 Evidence against, and difficulties

### 7.4.1 LD maps are not pure recombination maps

Selection, demography and population structure all shape LD. Spence and Song built a demography-aware estimator specifically because demographic history confounds cross-population comparisons [15], while Chan and colleagues tested robustness to positive selection via simulation [12]. Dapper and Payseur demonstrated that demographic history alters hotspot detection from LD [106]. Even under neutrality, low-recombination regions display higher variance and heavier tails in FST sampling distributions, raising outlier false positives when local recombination rate is ignored [65]. Kamm and colleagues confirmed that two-locus likelihoods under variable population size shift fine-scale rate estimates [105].

### 7.4.2 Large-scale variation

Across 62 animal, plant and fungal species, crossover rates drop in chromosome centres relative to chromosome ends, especially on long chromosomes, a pattern that centromere position does not explain [21]. Stapley and colleagues documented wide variation in recombination rate and distribution across taxa, populations, individuals and sexes [22]. Uniform-rate models therefore mislead. In Drosophila pseudoobscura, Utah flies exhibit 8% higher genome-wide crossover rates on average than Arizona flies, with QST–FST divergence consistent with local adaptation [66]. Human sex differences are wide enough that a sex-averaged map represents a compromise, accurately describing neither sex [11, 102].

### 7.4.3 Hotspot turnover

Meiotic drive acts against PRDM9 binding motifs (weakly, as estimated in humans), and PRDM9 polymorphism reshapes recombination profiles across populations [14, 15]. One population’s map rarely transfers cleanly to another. Across 225 vertebrate species, lineages retaining complete PRDM9 orthologs show rapid evolution of predicted DNA-binding affinity [41], whereas finches lacking PRDM9 maintain conserved promoter-associated hotspots [42]. The hotspot paradox arises because the drive that recruits a motif simultaneously erodes it, forcing PRDM9 zinc fingers to acquire new targets continually [14, 98]. In dogs, PRDM9 loss coincides with a stabilised recombination profile centred on promoters [44, 99].

### 7.4.4 Genome size and chromatin

Larger plant genomes exhibit lower crossover rates per megabase. Chromatin marks further govern where crossovers land [23]. In homozygous A. thaliana inbred lines carrying almost no polymorphism, megabase-scale crossover profiles still mirror hybrids and are largely predicted by chromatin features [68].

### 7.4.5 High r² without physical linkage

High r² alone does not prove tight linkage. Following admixture, D decays as (1 − r)^t, allowing loosely linked loci to stay correlated for tens or hundreds of generations (Figure 7.4a) [108, 109]. Unmodelled population structure and stratification inflate r² between distant markers [119]. Epistatic selection can preserve allelic combinations that recombination would otherwise break [1, 83]. Phasing errors introduce spurious haplotype joins, creating or erasing LD [118]. Conversely, mismatched allele frequencies cap r² tightly even when |D′| = 1 (Figure 7.3b) [85].

### 7.4.6 Evolutionary costs of low recombination

When selected sites are linked, Hill–Robertson interference lowers the efficacy of selection [2, 110]. Muller’s ratchet and allied arguments frame recombination as a route to regenerate high-fitness genotypes eroded by mutation and drift [111]. Background selection depresses linked neutral diversity, hitting low-recombination regions hardest [112]. Linked selection therefore shapes diversity along chromosomes even though baseline LD theory is neutral (Chapter 8) [112, 113]. Barton quantified how linkage limits natural selection [113], and Otto and Barton showed that recombination can be favoured by lifting those limits [114]. Inversions suppress recombination in heterozygotes, keeping coadapted allele sets intact [115]. Supergenes work similarly. Suppressed recombination bundles alternative phenotypes together [116]. On sex chromosomes, arrest of recombination leads to degeneration of the non-recombining chromosome [117].

## 7.5 Status and reasoning

### 7.5.1 Status label and its reasons

**Verified.** Simulation and empirical data confirm the drift–recombination theory of LD, and LD-based maps match pedigree and experimental maps at broad scales [8, 11, 12]. Quantitative expectations differ in detail. The Ohta–Kimura and Sved curves agree closely at high ρ and separate at low ρ, yet both predict declining r² as 4Nc increases (Figure 7.3a) [3, 31]. Hotspots and their main determinants are firmly established in mammals and Arabidopsis [13, 16]. Remaining difficulties lie in inference, not the core theory: untangling recombination from demography and selection, and explaining stark differences among species [15, 21].

### 7.5.2 What would change the verdict

Two findings would downgrade the Verified label. First, pedigree or gamete-based crossover maps [47] in randomly mating populations could show that LD fails to decay with distance according to 4Nc [2, 3]. Second, broad-scale LD maps could diverge systematically from direct crossover maps even after demography [15] and structural variants [20] are modelled. Either way, practical deployment of LD maps and genome scans would shift while leaving core theory intact. Demographic effects act on LD through coalescence-time covariances [34], and neutral FST distributions carry greater variance and heavier tails where recombination is low, making local rate accounting essential in genome scans [65].

## 7.6 Plants, crops and grapevine

### 7.6.1 Plants recombine differently

Gaut and colleagues argued that plant recombination is generally higher and more variable than in animals, playing a central role in plant genome evolution [24]. Over 80 plant meiosis genes are now known [25]. Crossover counts can also be pushed upward. In Arabidopsis hybrids carrying recq4 and figl1 mutations, crossovers multiplied several-fold and the usual male excess reversed [26]. The same anti-crossover mutations elevate recombination in crops [120]. Across 57 flowering plant species (665 chromosomes), crossovers per chromosome stay within a narrow band (one to five or six) despite huge differences in genome size [73].

### 7.6.2 Mating system

Arabidopsis is predominantly self-fertilising. Even so, historical outcrossing and recombination keep LD decaying within tens to hundreds of kilobases [18, 19]. Flint-Garcia and colleagues noted that selfing versus outcrossing, alongside population structure and hotspots, strongly shapes plant LD patterns [7].

### 7.6.3 Grapevine

In wild French grapevine, LD ceased to be significant past 1.4 cM, whereas an earlier cultivated grapevine study detected significant LD up to 16.8 cM (about 12 times further), pointing to domestication bottlenecks and vegetative propagation [27]. Across more than 1,000 USDA accessions, however, cultivated grape LD decayed quickly, consistent with a weak bottleneck plus millennia of vegetative propagation, though cultivars sit inside a dense network of close pedigree ties [28]. Within a 279-cultivar panel, LD extent spanned 9 to 458 kb across genetic pools and genomic regions [29]. These figures are not directly comparable. They stem from different samples, marker sets and LD statistics. Separately, a gap-free telomere-to-telomere assembly (PN_T2T) of the selfed cultivar PN40024 annotated 19 centromeres and 36 telomeres while identifying nine genomic hotspots of residual heterozygosity [55].

### 7.6.4 Why clonality matters

Vegetative propagation locks existing LD in place. Only sexual generations break it down. Close kinship among cultivars inflates r² unless relatedness enters the model. In the 279-cultivar grapevine panel, kinship-corrected LD reached 0.2 at physical distances ranging from 9 to 458 kb depending on genetic pool and genomic region [29].

### 7.6.5 Breeding and the recombination landscape

Plant breeding relies on few crossovers per chromosome, keeping favourable haplotypes intact across generations [122]. Raising crossover numbers can release hidden variation, yet it risks breaking allelic combinations already assembled by selection or breeders [121, 122]. Epstein and colleagues evaluated how recombination profiles alter breeding outcomes, including retention of favourable haplotypes [121]. Controlled recombination alters crossover rate or placement. As a breeding tool, its trade-off is losing the linkage that protects useful blocks [120, 122].

## 7.7 How to test it with public data

### 7.7.1 Data

Testing requires phased or unphased SNPs from a resequencing panel with known relationships, paired with a genetic map from an experimental cross. Unphased genotypes still yield r². Haplotype-based estimators require phasing, and phase errors themselves generate spurious LD [118].

### 7.7.2 Tools

Choice of software depends on the goal. PLINK or PopLDdecay computes r² decay, while LDhat, LDhelmet or pyrho infers fine-scale maps [10, 12, 15, 103]. Relate and similar genealogical tools estimate recombination alongside genome-wide history [58].

### 7.7.3 Analysis

The workflow runs in four steps. (1) Remove close relatives or model kinship, checking for population structure and recent admixture before interpreting long-range r² [109, 119]. (2) Calculate r² against distance at a fixed sample size and minor-allele-frequency threshold, fit the Hill–Robertson, Ohta–Kimura or Sved expectation, and report the 1/n floor [2, 3, 31]. (3) Infer a fine-scale map and compare it against a genetic map at 1 Mb resolution, converting ρ to c only with an Ne estimated from the same sample [15, 105]. (4) Test hotspot enrichment near promoters [16]. The script [`scripts/ch07_recombination_ld_figures.py`](../scripts/ch07_recombination_ld_figures.py) generates the expected decay curves (Figure 7.2); [`scripts/fig07_3_ld_equilibrium_bounds.py`](../scripts/fig07_3_ld_equilibrium_bounds.py) and [`scripts/fig07_4_admixture_ld_lorenz.py`](../scripts/fig07_4_admixture_ld_lorenz.py) produce the equilibrium bounds and the admixture and hotspot curves (Figures 7.3 and 7.4).

### 7.7.4 What would break the theory

Two observations would falsify the theory. Either LD fails to decline with distance in a randomly mating sample, or LD maps disagree with pedigree maps at broad scales after demography is modelled.

## 7.8 Recent discoveries, 2015–2026

### 7.8.1 PRDM9 and the fast turnover of recombination hotspots

Beyond establishing PRDM9 as a hotspot determinant (Subsection 7.3.3), a 2010 study documented self-destructive drive against hotspot motifs in humans and chimpanzees [14], and a 2018 review noted that programmed double-strand breaks (DSBs) fail to repair properly without PRDM9 [40]. Binding alone does not guarantee a hotspot. Mapping human PRDM9 binding in a transfected human cell line showed that most bound sites never become hotspots; motifs recruiting KRAB-ZNF proteins and TRIM28 predicted local recombination suppression, and PRDM9 zinc fingers also drove preferential homo-multimerisation of diverged alleles [45]. In mice, humanising the PRDM9 DNA-binding domain shifted DSB hotspots and restored fertility in sterile male subspecies hybrids, implying that lineage-specific motif erosion raises asymmetric PRDM9 binding between homologues and promotes hybrid sterility [46]. Mouse single-sperm sequencing identified factors deciding which DSBs become crossovers [38], while human parent–offspring sequencing mapped crossovers at sequence resolution and detected fewer crossovers in transcribed regions [39]. Across 225 vertebrates, Baker and colleagues inferred at least six partial and three complete PRDM9 losses, finding rapid evolution of predicted binding affinity only in taxa with the intact ortholog [41]; finches [42] and yeast [43], both lacking PRDM9, keep promoter-localised or largely fixed hotspots.

### 7.8.2 Complete assemblies resolve recombination near centromeres and satellites

In 2022, the Telomere-to-Telomere Consortium released the 3.055 billion–base pair human genome T2T-CHM13, adding nearly 200 million base pairs and 1,956 predicted genes (99 predicted to be protein coding), completing all centromeric satellite arrays, recent segmental duplications and the short arms of all five acrocentric chromosomes [49]. Using T2T-CHM13, Altemose and colleagues mapped 189.9 megabases (6.2% of the genome) of pericentromeric and centromeric repeats. Their map revealed multimegabase structural rearrangements, layered repeat expansions tied to centromere position, and high structural, epigenetic and sequence variation across chromosome X centromeres [50]. Epigenetic profiling across T2T-CHM13 mapped 32.28 million CpGs and 166,058 previously unresolved chromatin immunoprecipitation sequencing peaks while estimating kinetochore localisation variability across six individuals [51]. Variant calling across 3,202 short-read and 17 long-read human genomes uncovered hundreds of thousands of variants per sample in newly resolved regions and cut false positives in 269 medically relevant genes by up to 12-fold [52]. Plant centromeres soon saw similar progress. An ultra-long-read assembly of all five Arabidopsis centromeres uncovered retrotransposons interrupting centromere organisation, sequence homogenisation, and repressive DNA methylation that keeps centromeres out of meiotic crossover repair [53]. Assembling 346 centromeres across 66 A. thaliana and 2 Arabidopsis lyrata accessions further showed that A. thaliana centromere repeat arrays sit inside linkage blocks despite ongoing satellite turnover, matching unidirectional gene conversion or unequal sister-chromatid crossover in sequence diversification [54]. In grapevine, the gap-free PN_T2T assembly (Subsection 7.6.3) adds 69 Mb over 12X.v0 [55].

### 7.8.3 Recombination maps inferred from genealogies, including ancient samples

In 2019, a scalable algorithm inferred whole-genome histories across human data from the 1000 Genomes Project, Simons Genome Diversity Project and UK Biobank [57]. Relate, scaling past 10,000 sequences, estimated branch lengths and mutation ages, built joint genealogical histories for 26 human populations, and sharpened inference of natural selection [58]. Ancient DNA anchors these genealogies in time. Wohns and colleagues merged modern and ancient human genomes into a unified genealogy that dates relationships and infers ancestral locations [56]. Speidel and colleagues adapted Relate for deeply sequenced ancient genomes and introduced Colate, a tool that estimates coalescence rates between low-coverage genomes without phasing or imputation, applying it to 278 present-day and 430 ancient DNA samples (>0.5x mean coverage) [59]. Demography-aware Bayesian sampling with ARGweaver-D inferred archaic introgression, estimating 3% of the Neanderthal genome as putatively introgressed from ancient humans around 200–300 kya and predicting 1% of the Denisovan genome from an unsequenced, deeply diverged archaic hominin [61]. At biobank scale, ARG-Needle reconstructed genome-wide genealogies for 337,464 UK Biobank participants, detecting 134 rare and ultra-rare complex-trait associations (frequencies 0.0007–0.1%) versus 64 from imputation [60]. Benchmarking ARGweaver, Relate and tsinfer+tsdate under neutral coalescent simulations showed that ARGweaver estimated locus-specific pairwise coalescence times and posterior distributions most accurately, though with lower scalability, while all three tended to overestimate short coalescence times and underestimate long ones [63]. For direct rate estimation, the recurrent neural network ReLERNN predicted genome-wide recombination profiles from genotype alignments without LD summaries, cutting bias relative to earlier tools and tying population-specific variation in African Drosophila melanogaster to inversion frequencies [62].

## 7.9 Common mistakes

1. Comparing LD decay distances across studies that differ in sample size, MAF filter or marker type.
2. Reading high r² between distant markers as tight linkage when population structure, admixture or kinship produced it [108, 119].
3. Assuming |D′| = 1 implies r² = 1 when allele frequencies disagree (Figure 7.3b) [85].
4. Converting ρ = 4Nc to c using an Ne mismatched to the sample [105].
5. Applying one population’s hotspot map to another.
6. Calling FST or coalescent-summary outliers in genome scans without accounting for local recombination rate, inflating low-recombination false positives even under neutrality [65].
7. Taking inferred ancestral recombination graph coalescence times at face value, ignoring systematic overestimation of short times and underestimation of long ones [63].
8. Treating unphased or poorly phased haplotypes as though phase errors could not generate LD [118].

## 7.10 Open questions

### 7.10.1 How fast do plant crossover hotspots turn over, given that they depend on chromatin rather than on PRDM9?

In PRDM9-bearing species, self-destructive drive removes hotspot-recruiting motifs from the human genome [14], and predicted binding affinity evolves rapidly across vertebrates with complete PRDM9 orthologs [41]. Finches [42] and yeast [43] lack PRDM9 and maintain conserved or largely fixed hotspots. Plants lack PRDM9 as well [16]. Across 57 flowering plant species, broad-scale crossover profiles track relative chromosome size and gene distribution [73]. Maize recombination profiles stay stable and predictable across diverse lines [123], and potato crossovers align with open chromatin [124], yet fine-scale hotspot turnover rates between closely related plant species remain unquantified in the sources cited here. High-density crossover and SPO11-1-oligonucleotide maps exist for Arabidopsis thaliana [20, 67], alongside comparative genetic maps across 57 flowering plants [73]. Resolving turnover rates will take fine-scale crossover or DSB maps built under uniform protocols in closely related plant species and populations, testing directly whether individual promoter hotspots persist or shift as chromatin accessibility and sequence diverge.

### 7.10.2 How should LD in clonal crops be modelled when sexual generations are few and pedigrees are dense?

Two-locus LD theory accounts for population size and recombination [2] alongside mating structure [32]. Clonal crops add complications that standard models miss. Across more than 1,000 USDA accessions, cultivated grape LD decayed quickly, matching a weak bottleneck and millennia of vegetative propagation, yet cultivars remain linked by a dense network of close pedigrees [28]. Wild French grapevine lost significant LD past 1.4 cM, whereas cultivated grapevine showed significant LD up to 16.8 cM [27]; in a 279-cultivar panel, kinship-corrected LD dropped to 0.2 between 9 and 458 kb [29]. Separately, the gap-free PN40024 assembly retained nine genomic hotspots of heterozygous sites despite nine generations of selfing [55]. Admixture theory supplies the decay law for sexually mixed populations [108, 109], yet clonal crops combine frozen haplotypes with tangled pedigrees. Progress demands models combining clonal propagation, somatic mutation and cultivar pedigrees, tested against phased resequencing data.

### 7.10.3 Can raised crossover rates in breeding lines be used without breaking favourable haplotypes?

Each chromosome typically experiences one to two crossovers [71], or one to five or six across 57 flowering plant species [73]. Sparse recombination per generation constrains breeding programmes [26]. Boosting crossovers genome-wide risks disrupting favourable linked haplotypes [121, 122]. Meiotic recombination has been elevated nearly eightfold in hybrid plants [26], and identical anti-crossover mutations increase crossovers in crops [120]; in Arabidopsis, extra HEI10 copies combined with RECQ4A and RECQ4B mutations produced superrecombining lines capable of driving large crossover gains in crops [71]. Juxtaposing heterozygous and homozygous segments in A. thaliana also remodels crossovers through interference without changing total chiasmata [72]. Testing practical utility requires multi-generation crop breeding trials that target elevated recombination to chosen intervals, or restrict it to early crosses before restoring wild-type rates, tracking genetic gain alongside haplotype retention [121, 122].

### 7.10.4 Why do species without PRDM9 keep hotspots at promoters, and what stabilises them?

Meiotic recombination begins with SPO11-induced double-strand breaks, and across many species (including plants) DSB hotspots occupy nucleosome-depleted regions [48, 125]. Birds [42] and canids, which appear to lack functional PRDM9 [44, 99], focus recombination near gene promoters or CpG-rich regions. Budding yeast and Arabidopsis follow suit. Yeast hotspots overlap low-nucleosome-density promoters, and Arabidopsis crossovers climb towards gene promoters and terminators [16], yet none of the sources cited here experimentally tests what halts promoter hotspot erosion in these lineages. Across 225 vertebrates, Baker and colleagues inferred at least six partial and three complete PRDM9 losses [41]. Fine-scale dog LD maps show elevated recombination near CpG-rich promoters, pointing to biased gene conversion as a plausible source of high CpG content [44]; finches [42] and yeast [43] keep conserved or largely fixed hotspots, and A. thaliana hotspots associate with H2A.Z and low DNA methylation [16]. Identifying the stabilising force will require experimental perturbation of promoter chromatin, nucleosome occupancy and biased gene conversion in PRDM9-lacking taxa.

### 7.10.5 What shapes crossover interference and assurance across taxa?

Sexually reproducing eukaryotes usually enforce at least one obligatory crossover per bivalent for chromosome segregation (assurance) while suppressing nearby crossovers (interference), yet crossover counts per chromosome still vary across taxa and individuals [70, 74, 77]. How genetic interference [75] operates and how crossovers are regulated stay central questions [74], with patterning mechanisms still largely unresolved [77]. Gamma and renewal models capture spacing statistics [91, 92], and the beam-film model offers a mechanical hypothesis [94]. Molecular mechanisms still vary across lineages. In Arabidopsis thaliana, imaging and modelling support diffusion-mediated HEI10 coarsening, where higher and lower HEI10 dosage yield weaker and stronger interference respectively [76]; ASY1 also mediates interference [81], and heterozygosity junctions remodel crossovers via interference [72]. In Drosophila pseudoobscura, genome-wide crossover rates diverge between populations under putative local selection [66], while megabase-scale profiles in A. thaliana inbred lines persist despite minimal polymorphism [68]. Testing whether coarsening acts generally calls for live-cell imaging and perturbation of axis and pro-crossover proteins across diverse eukaryotes.

### 7.10.6 How does the plant epigenome shape the recombination landscape?

Meiotic crossover frequency varies along chromosomes under hierarchical control, including DNA and histone methylation [79]. In Arabidopsis thaliana, SPO11-1-oligonucleotide mapping showed DSB enrichment at AT-rich, nucleosome-depleted promoters and certain DNA transposons, whereas retrotransposons acted as coldspots [67]. Findings in met1 mutants diverge. Choi and colleagues reported epigenetic activation of meiotic DSBs near centromeres [67], whereas Yelina and colleagues observed unchanged cytogenetic DSB foci and proposed that centromere-proximal DSBs are blocked from maturing into interfering crossovers [80]. In 2012, Yelina and colleagues reported higher centromere-proximal crossovers in met1 alongside pericentromeric decreases and distal increases [79]; in 2015, they documented pericentromeric decreases and euchromatic increases driven mainly by redistribution of interfering crossovers [80]. Disrupting H3K9me2 and non-CG methylation (kyp/suvh4 suvh5 suvh6 or cmt3) raised pericentromeric DSBs and crossovers [78], repressive DNA methylation excludes centromeres from meiotic crossover repair [53], and lowering ASY1 shifted crossovers towards subtelomeres [81]. Joint profiling in repeat-rich crops is now needed to test whether epigenetic mutants can unlock pericentromeric recombination without triggering aneuploidy.

## Figures

![Figure 7.1](../figures/ch07/published/chan2012_fig5.png)

**Figure 7.1.** Comparison of LDhelmet estimates with the experimental genetic map of Singh and colleagues in Drosophila melanogaster. Black, the experimental map with confidence intervals; blue, the LDhelmet estimate for the North American sample (RAL); red, the estimate for the African sample (RG). LDhelmet estimates were converted to cM/Mb by normalising them to the same total genetic distance. Reproduced unchanged from Chan AH, Jenkins PA, Song YS (2012) Genome-wide fine-scale recombination rate variation in Drosophila melanogaster. *PLoS Genetics* 8:e1003090, Figure 5. https://doi.org/10.1371/journal.pgen.1003090. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 7.2](../figures/ch07/fig07_2_ld_decay.png)

**Figure 7.2.** (a) Expected r² against distance under the Sved approximation 1/(1 + 4Nc) plus 1/n for a sample of n = 50, for an outcrossing population with ρ = 4Nc = 1 per kb, the same population with selfing (F = 0.95, effective c scaled by 1 − F), and a small population with ρ = 0.02 per kb. (b) Points to check when reading an LD decay plot. Computed values; made with [`scripts/ch07_recombination_ld_figures.py`](../scripts/ch07_recombination_ld_figures.py).

![Figure 7.3](../figures/ch07/fig07_3_ld_equilibrium_bounds.png)

**Figure 7.3.** Two-locus LD equilibrium and allele-frequency bounds. (a) Expected r² against ρ = 4Nec. The Ohta–Kimura curve is (10 + ρ) / (22 + 13ρ + ρ²); the Sved curve is 1/(1 + ρ). At ρ = 1 the values are 0.3056 and 0.5000; at ρ = 50 they are 0.0189 and 0.0196. Adding 1/n raises the Ohta–Kimura curve, so at ρ = 50 a sample of 50 haplotypes has expectation 0.0389. (b) Upper bound r²_max when |D′| = 1. The bound is 1.0000 when both loci have frequency 0.50, and 0.1111 when the frequencies are 0.50 and 0.10. Computed values; made with [`scripts/fig07_3_ld_equilibrium_bounds.py`](../scripts/fig07_3_ld_equilibrium_bounds.py).

![Figure 7.4](../figures/ch07/fig07_4_admixture_ld_lorenz.png)

**Figure 7.4.** Admixture LD decay and hotspot concentration. (a) After a 50:50 mixture with allele-frequency differences of 0.40 at both loci, D0 = 0.0400 and r²_0 = 0.0256. The half-life of r² is 346.4 generations at r = 0.001, 34.5 generations at r = 0.01 and 6.8 generations at r = 0.05. (b) Lorenz curves of recombination against sequence. Uniform rates follow the diagonal. A computed rate profile with 50 hotspot windows of rate 20 among 1,000 windows places 51% of recombination in the hottest 5% of sequence; the Gini coefficient is 0.4628, against 0 for uniform rates. Computed values; made with [`scripts/fig07_4_admixture_ld_lorenz.py`](../scripts/fig07_4_admixture_ld_lorenz.py).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 7.7](../figures/external/P_ch01_thomas_hunt_morgan_1891.jpg)

**Figure 7.7.** Thomas Hunt Morgan in 1891, before his Drosophila work. He later found sex-linked inheritance in Drosophila, evidence for linkage and the chromosome theory. Unknown author; U.S. National Library of Medicine. Source: Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Thomas_Hunt_Morgan.jpg. Licence: Public domain.

![Figure 7.8](../figures/external/SCH_ch07_linkage_and_linkage_disequilibrium.png)

**Figure 7.8.** Linkage within a family and linkage disequilibrium in a population. By William S. Bush and Jason H. Moore. Source: Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Linkage_and_Linkage_Disequilibrium.png; originally in *PLoS Computational Biology*, https://doi.org/10.1371/journal.pcbi.1002822. Licence: CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/).

![Figure 7.9](../figures/external/SCH_ch07_dsb_repair_homologous_recombination.png)

**Figure 7.9.** Models of DNA double-strand break repair that act through homologous recombination, including gene conversion. By Camille Gelot, Indiana Magdalou and Bernard S. Lopez. Source: Wikimedia Commons; originally in *Genes* (2015), https://doi.org/10.3390/genes6020267. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 7.10](../figures/external/GAP_ch07_crossover_interference_integrated_model.jpg)

**Figure 7.10.** An integrated model of crossover interference: formation of one crossover lowers the chance of another nearby. Reproduced from Rafiei N, Ronceret A (2023) Crossover interference mechanism: New lessons from plants. *Frontiers in Cell and Developmental Biology* 11:1156766, Figure 1. https://doi.org/10.3389/fcell.2023.1156766. Licence: CC BY.

## References

1. Lewontin RC (1964) The interaction of selection and linkage. I. General considerations; heterotic models. *Genetics* 49:49-67. https://doi.org/10.1093/genetics/49.1.49
2. Hill WG, Robertson A (1968) Linkage disequilibrium in finite populations. *Theoretical and Applied Genetics* 38:226-231. https://doi.org/10.1007/BF01245622
3. Sved JA (1971) Linkage disequilibrium and homozygosity of chromosome segments in finite populations. *Theoretical Population Biology* 2:125-141. https://doi.org/10.1016/0040-5809(71)90011-6
4. Hudson RR (1983) Properties of a neutral allele model with intragenic recombination. *Theoretical Population Biology* 23:183-201. https://doi.org/10.1016/0040-5809(83)90013-8
5. Pritchard JK, Przeworski M (2001) Linkage Disequilibrium in Humans: Models and Data. *The American Journal of Human Genetics* 69:1-14. https://doi.org/10.1086/321275
6. Slatkin M (2008) Linkage disequilibrium — understanding the evolutionary past and mapping the medical future. *Nature Reviews Genetics* 9:477-485. https://doi.org/10.1038/nrg2361
7. Flint-Garcia SA, Thornsberry JM, Buckler ES (2003) Structure of Linkage Disequilibrium in Plants. *Annual Review of Plant Biology* 54:357-374. https://doi.org/10.1146/annurev.arplant.54.031902.134907
8. McVean GAT, Myers SR, Hunt S, et al. (2004) The Fine-Scale Structure of Recombination Rate Variation in the Human Genome. *Science* 304:581-584. https://doi.org/10.1126/science.1092500
9. Myers S, Bottolo L, Freeman C, et al. (2005) A Fine-Scale Map of Recombination Rates and Hotspots Across the Human Genome. *Science* 310:321-324. https://doi.org/10.1126/science.1117196
10. Auton A, McVean G (2007) Recombination rate estimation in the presence of hotspots. *Genome Research* 17:1219-1227. https://doi.org/10.1101/gr.6386707
11. Kong A, Gudbjartsson DF, Sainz J, et al. (2002) A high-resolution recombination map of the human genome. *Nature Genetics* 31:241-247. https://doi.org/10.1038/ng917
12. Chan AH, Jenkins PA, Song YS (2012) Genome-Wide Fine-Scale Recombination Rate Variation in Drosophila melanogaster. *PLoS Genetics* 8:e1003090. https://doi.org/10.1371/journal.pgen.1003090
13. Baudat F, Buard J, Grey C, et al. (2010) PRDM9 Is a Major Determinant of Meiotic Recombination Hotspots in Humans and Mice. *Science* 327:836-840. https://doi.org/10.1126/science.1183439
14. Myers S, Bowden R, Tumian A, et al. (2010) Drive Against Hotspot Motifs in Primates Implicates the PRDM9 Gene in Meiotic Recombination. *Science* 327:876-879. https://doi.org/10.1126/science.1182363
15. Spence JP, Song YS (2019) Inference and analysis of population-specific fine-scale recombination maps across 26 diverse human populations. *Science Advances* 5:eaaw9206. https://doi.org/10.1126/sciadv.aaw9206
16. Choi K, Zhao X, Kelly KA, et al. (2013) Arabidopsis meiotic crossover hot spots overlap with H2A.Z nucleosomes at gene promoters. *Nature Genetics* 45:1327-1336. https://doi.org/10.1038/ng.2766
17. Kim S, Plagnol V, Hu TT, et al. (2007) Recombination and linkage disequilibrium in Arabidopsis thaliana. *Nature Genetics* 39:1151-1155. https://doi.org/10.1038/ng2115
18. Nordborg M, Borevitz JO, Bergelson J, et al. (2002) The extent of linkage disequilibrium in Arabidopsis thaliana. *Nature Genetics* 30:190-193. https://doi.org/10.1038/ng813
19. Nordborg M, Hu TT, Ishino Y, et al. (2005) The Pattern of Polymorphism in Arabidopsis thaliana. *PLoS Biology* 3:e196. https://doi.org/10.1371/journal.pbio.0030196
20. Rowan BA, Heavens D, Feuerborn TR, et al. (2019) An Ultra High-Density Arabidopsis thaliana Crossover Map That Refines the Influences of Structural Variation and Epigenetic Features. *Genetics* 213:771-787. https://doi.org/10.1534/genetics.119.302406
21. Haenel Q, Laurentino TG, Roesti M, et al. (2018) Meta‐analysis of chromosome‐scale crossover rate variation in eukaryotes and its significance to evolutionary genomics. *Molecular Ecology* 27:2477-2497. https://doi.org/10.1111/mec.14699
22. Stapley J, Feulner PGD, Johnston SE, et al. (2017) Variation in recombination frequency and distribution across eukaryotes: patterns and processes. *Philosophical Transactions of the Royal Society B: Biological Sciences* 372:20160455. https://doi.org/10.1098/rstb.2016.0455
23. Henderson IR (2012) Control of meiotic recombination frequency in plant genomes. *Current Opinion in Plant Biology* 15:556-561. https://doi.org/10.1016/j.pbi.2012.09.002
24. Gaut BS, Wright SI, Rizzon C, et al. (2007) Recombination: an underappreciated factor in the evolution of plant genomes. *Nature Reviews Genetics* 8:77-84. https://doi.org/10.1038/nrg1970
25. Mercier R, Mézard C, Jenczewski E, et al. (2015) The Molecular Biology of Meiosis in Plants. *Annual Review of Plant Biology* 66:297-327. https://doi.org/10.1146/annurev-arplant-050213-035923
26. Fernandes JB, Séguéla-Arnaud M, Larchevêque C, et al. (2018) Unleashing meiotic crossovers in hybrid plants. *Proceedings of the National Academy of Sciences* 115:2431-2436. https://doi.org/10.1073/pnas.1713078114
27. Barnaud A, Laucou V, This P, et al. (2010) Linkage disequilibrium in wild French grapevine, Vitis vinifera L. subsp. silvestris. *Heredity* 104:431-437. https://doi.org/10.1038/hdy.2009.143
28. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
29. Nicolas SD, Péros JP, Lacombe T, et al. (2016) Genetic diversity, linkage disequilibrium and power of a large grapevine (Vitis vinifera L) diversity panel newly designed for association studies. *BMC Plant Biology* 16:74. https://doi.org/10.1186/s12870-016-0754-z
[30] Lewontin RC (1988) On measures of gametic disequilibrium. *Genetics* 120:849-852. https://doi.org/10.1093/genetics/120.3.849
[31] Ohta T, Kimura M (1971) Linkage disequilibrium between two segregating nucleotide sites under the steady flux of mutations in a finite population. *Genetics* 68:571-580. https://doi.org/10.1093/genetics/68.4.571
[32] Weir BS, Hill WG (1980) Effect of mating structure on variation in linkage disequilibrium. *Genetics* 95:477-488. https://doi.org/10.1093/genetics/95.2.477
[33] Hudson RR (2001) Two-Locus Sampling Distributions and Their Application. *Genetics* 159:1805-1817. https://doi.org/10.1093/genetics/159.4.1805
[34] McVean GAT (2002) A Genealogical Interpretation of Linkage Disequilibrium. *Genetics* 162:987-991. https://doi.org/10.1093/genetics/162.2.987
[35] Reich DE, Cargill M, Bolk S, et al. (2001) Linkage disequilibrium in the human genome. *Nature* 411:199-204. https://doi.org/10.1038/35075590
[36] Li N, Stephens M (2003) Modeling Linkage Disequilibrium and Identifying Recombination Hotspots Using Single-Nucleotide Polymorphism Data. *Genetics* 165:2213-2233. https://doi.org/10.1093/genetics/165.4.2213
[37] Crawford DC, Bhangale T, Li N, et al. (2004) Evidence for substantial fine-scale variation in recombination rates across the human genome. *Nature Genetics* 36:700-706. https://doi.org/10.1038/ng1376
[38] Hinch AG, Zhang G, Becker PW, et al. (2019) Factors influencing meiotic recombination revealed by whole-genome sequencing of single sperm. *Science* 363:eaau8861. https://doi.org/10.1126/science.aau8861
[39] Halldorsson BV, Palsson G, Stefansson OA, et al. (2019) Characterizing mutagenic effects of recombination through a sequence-level genetic map. *Science* 363:eaau1043. https://doi.org/10.1126/science.aau1043
[40] Paigen K, Petkov PM (2018) PRDM9 and Its Role in Genetic Recombination. *Trends in Genetics* 34:291-300. https://doi.org/10.1016/j.tig.2017.12.017
[41] Baker Z, Schumer M, Haba Y, et al. (2017) Repeated losses of PRDM9-directed recombination despite the conservation of PRDM9 across vertebrates. *eLife* 6:e24133. https://doi.org/10.7554/elife.24133
[42] Singhal S, Leffler EM, Sannareddy K, et al. (2015) Stable recombination hotspots in birds. *Science* 350:928-932. https://doi.org/10.1126/science.aad0843
[43] Lam I, Keeney S (2015) Nonparadoxical evolutionary stability of the recombination initiation landscape in yeast. *Science* 350:932-937. https://doi.org/10.1126/science.aad0814
[44] Auton A, Rui Li Y, Kidd J, et al. (2013) Genetic Recombination Is Targeted towards Gene Promoter Regions in Dogs. *PLoS Genetics* 9:e1003984. https://doi.org/10.1371/journal.pgen.1003984
[45] Altemose N, Noor N, Bitoun E, et al. (2017) A map of human PRDM9 binding provides evidence for novel behaviors of PRDM9 and other zinc-finger proteins in meiosis. *eLife* 6:e28383. https://doi.org/10.7554/elife.28383
[46] Davies B, Hatton E, Altemose N, et al. (2016) Re-engineering the zinc fingers of PRDM9 reverses hybrid sterility in mice. *Nature* 530:171-176. https://doi.org/10.1038/nature16931
[47] Peñalba JV, Wolf JBW (2020) From molecules to populations: appreciating and estimating recombination rate variation. *Nature Reviews Genetics* 21:476-492. https://doi.org/10.1038/s41576-020-0240-1
[48] Tock AJ, Henderson IR (2018) Hotspots for Initiation of Meiotic Recombination. *Frontiers in Genetics* 9:521. https://doi.org/10.3389/fgene.2018.00521
[49] Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
[50] Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376:eabl4178. https://doi.org/10.1126/science.abl4178
[51] Gershman A, Sauria MEG, Guitart X, et al. (2022) Epigenetic patterns in a complete human genome. *Science* 376:eabj5089. https://doi.org/10.1126/science.abj5089
[52] Aganezov S, Yan SM, Soto DC, et al. (2022) A complete reference genome improves analysis of human genetic variation. *Science* 376:eabl3533. https://doi.org/10.1126/science.abl3533
[53] Naish M, Alonge M, Wlodzimierz P, et al. (2021) The genetic and epigenetic landscape of the Arabidopsis centromeres. *Science* 374:eabi7489. https://doi.org/10.1126/science.abi7489
[54] Wlodzimierz P, Rabanal FA, Burns R, et al. (2023) Cycles of satellite and transposon evolution in Arabidopsis centromeres. *Nature* 618:557-565. https://doi.org/10.1038/s41586-023-06062-z
[55] Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10:uhad061. https://doi.org/10.1093/hr/uhad061
[56] Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375:eabi8264. https://doi.org/10.1126/science.abi8264
[57] Kelleher J, Wong Y, Wohns AW, et al. (2019) Inferring whole-genome histories in large population datasets. *Nature Genetics* 51:1330-1338. https://doi.org/10.1038/s41588-019-0483-y
[58] Speidel L, Forest M, Shi S, et al. (2019) A method for genome-wide genealogy estimation for thousands of samples. *Nature Genetics* 51:1321-1329. https://doi.org/10.1038/s41588-019-0484-x
[59] Speidel L, Cassidy L, Davies RW, et al. (2021) Inferring Population Histories for Ancient Genomes Using Genome-Wide Genealogies. *Molecular Biology and Evolution* 38:3497-3511. https://doi.org/10.1093/molbev/msab174
[60] Zhang BC, Biddanda A, Gunnarsson ÁF, et al. (2023) Biobank-scale inference of ancestral recombination graphs enables genealogical analysis of complex traits. *Nature Genetics* 55:768-776. https://doi.org/10.1038/s41588-023-01379-x
[61] Hubisz MJ, Williams AL, Siepel A (2020) Mapping gene flow between ancient hominins through demography-aware inference of the ancestral recombination graph. *PLOS Genetics* 16:e1008895. https://doi.org/10.1371/journal.pgen.1008895
[62] Adrion JR, Galloway JG, Kern AD (2020) Predicting the Landscape of Recombination Using Deep Learning. *Molecular Biology and Evolution* 37:1790-1808. https://doi.org/10.1093/molbev/msaa038
[63] Brandt DYC, Wei X, Deng Y, et al. (2022) Evaluation of methods for estimating coalescence times using ancestral recombination graphs. *Genetics* 221:iyac044. https://doi.org/10.1093/genetics/iyac044
[64] Hill WG (1974) Estimation of linkage disequilibrium in randomly mating populations. *Heredity* 33:229-239. https://doi.org/10.1038/hdy.1974.89
[65] Booker TR, Yeaman S, Whitlock MC (2020) Variation in recombination rate affects detection of outliers in genome scans under neutrality. *Molecular Ecology* 29:4274-4279. https://doi.org/10.1111/mec.15501
[66] Samuk K, Manzano-Winkler B, Ritz KR, et al. (2020) Natural Selection Shapes Variation in Genome-wide Recombination Rate in Drosophila pseudoobscura. *Current Biology* 30:1517-1528.e6. https://doi.org/10.1016/j.cub.2020.03.053
[67] Choi K, Zhao X, Tock AJ, et al. (2018) Nucleosomes and DNA methylation shape meiotic DSB frequency in Arabidopsis thaliana transposons and gene regulatory regions. *Genome Research* 28:532-546. https://doi.org/10.1101/gr.225599.117
[68] Lian Q, Solier V, Walkemeier B, et al. (2022) The megabase-scale crossover landscape is largely independent of sequence divergence. *Nature Communications* 13:3828. https://doi.org/10.1038/s41467-022-31509-8
[69] Wijnker E, Velikkakam James G, Ding J, et al. (2013) The genomic landscape of meiotic crossovers and gene conversions in Arabidopsis thaliana. *eLife* 2:e01426. https://doi.org/10.7554/elife.01426
[70] Henderson IR, Bomblies K (2021) Evolution and Plasticity of Genome-Wide Meiotic Recombination Rates. *Annual Review of Genetics* 55:23-43. https://doi.org/10.1146/annurev-genet-021721-033821
[71] Serra H, Lambing C, Griffin CH, et al. (2018) Massive crossover elevation via combination of HEI10 and recq4a recq4b during Arabidopsis meiosis. *Proceedings of the National Academy of Sciences* 115:2437-2442. https://doi.org/10.1073/pnas.1713071115
[72] Ziolkowski PA, Berchowitz LE, Lambing C, et al. (2015) Juxtaposition of heterozygous and homozygous regions causes reciprocal crossover remodelling via interference during Arabidopsis meiosis. *eLife* 4:e03708. https://doi.org/10.7554/elife.03708
[73] Brazier T, Glémin S (2022) Diversity and determinants of recombination landscapes in flowering plants. *PLOS Genetics* 18:e1010141. https://doi.org/10.1371/journal.pgen.1010141
[74] Otto SP, Payseur BA (2019) Crossover Interference: Shedding Light on the Evolution of Recombination. *Annual Review of Genetics* 53:19-44. https://doi.org/10.1146/annurev-genet-040119-093957
[75] Berchowitz L, Copenhaver G (2010) Genetic Interference: Don’t Stand So Close to Me. *Current Genomics* 11:91-102. https://doi.org/10.2174/138920210790886835
[76] Morgan C, Fozard JA, Hartley M, et al. (2021) Diffusion-mediated HEI10 coarsening can explain meiotic crossover positioning in Arabidopsis. *Nature Communications* 12:4674. https://doi.org/10.1038/s41467-021-24827-w
[77] Pazhayam NM, Turcotte CA, Sekelsky J (2021) Meiotic Crossover Patterning. *Frontiers in Cell and Developmental Biology* 9:681123. https://doi.org/10.3389/fcell.2021.681123
[78] Underwood CJ, Choi K, Lambing C, et al. (2018) Epigenetic activation of meiotic recombination near Arabidopsis thaliana centromeres via loss of H3K9me2 and non-CG DNA methylation. *Genome Research* 28:519-531. https://doi.org/10.1101/gr.227116.117
[79] Yelina NE, Choi K, Chelysheva L, et al. (2012) Epigenetic Remodeling of Meiotic Crossover Frequency in Arabidopsis thaliana DNA Methyltransferase Mutants. *PLoS Genetics* 8:e1002844. https://doi.org/10.1371/journal.pgen.1002844
[80] Yelina NE, Lambing C, Hardcastle TJ, et al. (2015) DNA methylation epigenetically silences crossover hot spots and controls chromosomal domains of meiotic recombination in Arabidopsis. *Genes & Development* 29:2183-2202. https://doi.org/10.1101/gad.270876.115
[81] Lambing C, Kuo PC, Tock AJ, et al. (2020) ASY1 acts as a dosage-dependent antagonist of telomere-led recombination and mediates crossover interference in Arabidopsis. *Proceedings of the National Academy of Sciences* 117:13647-13658. https://doi.org/10.1073/pnas.1921055117
[82] Ohta T, Kimura M (1969) Linkage disequilibrium at steady state determined by random genetic drift and recurrent mutation. *Genetics* 63:229-238. https://doi.org/10.1093/genetics/63.1.229
[83] Lewontin RC, Kojima K (1960) The evolutionary dynamics of complex polymorphisms. *Evolution* 14:458-472. https://doi.org/10.1111/j.1558-5646.1960.tb03113.x
[84] Hedrick PW (1987) Gametic disequilibrium measures: proceed with caution. *Genetics* 117:331-341. https://doi.org/10.1093/genetics/117.2.331
[85] VanLiere JM, Rosenberg NA (2008) Mathematical properties of the r2 measure of linkage disequilibrium. *Theoretical Population Biology* 74:130-137. https://doi.org/10.1016/j.tpb.2008.05.006
[86] Hill WG, Weir BS (1988) Variances and covariances of squared linkage disequilibria in finite populations. *Theoretical Population Biology* 33:54-78. https://doi.org/10.1016/0040-5809(88)90004-4
[87] Szostak JW, Orr-Weaver TL, Rothstein RJ, Stahl FW (1983) The double-strand-break repair model for recombination. *Cell* 33:25-35. https://doi.org/10.1016/0092-8674(83)90331-8
[88] Allers T, Lichten M (2001) Differential timing and control of noncrossover and crossover recombination during meiosis. *Cell* 106:47-57. https://doi.org/10.1016/S0092-8674(01)00416-0
[89] Mancera E, Bourgon R, Brozzi A, Huber W, Steinmetz LM (2008) High-resolution mapping of meiotic crossovers and non-crossovers in yeast. *Nature* 454:479-485. https://doi.org/10.1038/nature07135
[90] Hunter N (2015) Meiotic recombination: the essence of heredity. *Cold Spring Harbor Perspectives in Biology* 7:a016618. https://doi.org/10.1101/cshperspect.a016618
[91] Foss E, Lande R, Stahl FW, Steinberg CM (1993) Chiasma interference as a function of genetic distance. *Genetics* 133:681-691. https://doi.org/10.1093/genetics/133.3.681
[92] McPeek MS, Speed TP (1995) Modeling interference in genetic recombination. *Genetics* 139:1031-1044. https://doi.org/10.1093/genetics/139.2.1031
[93] Broman KW, Weber JL (2000) Characterization of human crossover interference. *The American Journal of Human Genetics* 66:1911-1926. https://doi.org/10.1086/302923
[94] Zhang L, Liang Z, Hutchinson J, Kleckner N (2014) Crossover patterning by the beam-film model: analysis and implications. *PLoS Genetics* 10:e1004042. https://doi.org/10.1371/journal.pgen.1004042
[95] Jeffreys AJ, May CA (2004) Intense and highly localized gene conversion activity in human meiotic crossover hot spots. *Nature Genetics* 36:151-156. https://doi.org/10.1038/ng1287
[96] Parvanov ED, Petkov PM, Paigen K (2010) Prdm9 controls activation of mammalian recombination hotspots. *Science* 327:835. https://doi.org/10.1126/science.1181495
[97] Berg IL, Neumann R, Lam KWG, et al. (2010) PRDM9 variation strongly influences recombination hot-spot activity and meiotic instability in humans. *Nature Genetics* 42:859-863. https://doi.org/10.1038/ng.658
[98] Grey C, Baudat F, de Massy B (2018) PRDM9, a driver of the genetic map. *PLOS Genetics* 14:e1007479. https://doi.org/10.1371/journal.pgen.1007479
[99] Axelsson E, Webster MT, Ratnakumar A, et al. (2012) Death of PRDM9 coincides with stabilization of the recombination landscape in the dog genome. *Genome Research* 22:51-63. https://doi.org/10.1101/gr.124123.111
[100] Brick K, Smagulova F, Khil P, Camerini-Otero RD, Petukhova GV (2012) Genetic recombination is directed away from functional genomic elements in mice. *Nature* 485:642-645. https://doi.org/10.1038/nature11089
[101] Coop G, Wen X, Ober C, Pritchard JK, Przeworski M (2008) High-resolution mapping of crossovers reveals extensive variation in fine-scale recombination patterns among humans. *Science* 319:1395-1398. https://doi.org/10.1126/science.1151851
[102] Kong A, Thorleifsson G, Gudbjartsson DF, et al. (2010) Fine-scale recombination rate differences between sexes, populations and individuals. *Nature* 467:1099-1103. https://doi.org/10.1038/nature09525
[103] McVean GAT, Awadalla P, Fearnhead P (2002) A coalescent-based method for detecting and estimating recombination from gene sequences. *Genetics* 160:1231-1241. https://doi.org/10.1093/genetics/160.3.1231
[104] Stumpf MPH, McVean GAT (2003) Estimating recombination rates from population-genetic data. *Nature Reviews Genetics* 4:959-968. https://doi.org/10.1038/nrg1227
[105] Kamm JA, Spence JP, Chan J, Song YS (2016) Two-locus likelihoods under variable population size and fine-scale recombination rate estimation. *Genetics* 203:1381-1399. https://doi.org/10.1534/genetics.115.184820
[106] Dapper AL, Payseur BA (2018) Effects of demographic history on the detection of recombination hotspots from linkage disequilibrium. *Molecular Biology and Evolution* 35:335-353. https://doi.org/10.1093/molbev/msx272
[107] Nordborg M, Tavaré S (2002) Linkage disequilibrium: what history has to tell us. *Trends in Genetics* 18:83-90. https://doi.org/10.1016/S0168-9525(02)02557-X
[108] Chakraborty R, Weiss KM (1988) Admixture as a tool for finding linked genes and detecting that difference from allelic association between loci. *Proceedings of the National Academy of Sciences* 85:9119-9123. https://doi.org/10.1073/pnas.85.23.9119
[109] Pfaff CL, Parra EJ, Bonilla C, et al. (2001) Population structure in admixed populations: effect of admixture dynamics on the pattern of linkage disequilibrium. *The American Journal of Human Genetics* 68:198-207. https://doi.org/10.1086/316935
[110] Hill WG, Robertson A (1966) The effect of linkage on limits to artificial selection. *Genetical Research* 8:269-294. https://doi.org/10.1017/S0016672300010156
[111] Felsenstein J (1974) The evolutionary advantage of recombination. *Genetics* 78:737-756. https://doi.org/10.1093/genetics/78.2.737
[112] Charlesworth B, Morgan MT, Charlesworth D (1993) The effect of deleterious mutations on neutral molecular variation. *Genetics* 134:1289-1303. https://doi.org/10.1093/genetics/134.4.1289
[113] Barton NH (1995) Linkage and the limits to natural selection. *Genetics* 140:821-841. https://doi.org/10.1093/genetics/140.2.821
[114] Otto SP, Barton NH (1997) The evolution of recombination: removing the limits to natural selection. *Genetics* 147:879-906. https://doi.org/10.1093/genetics/147.2.879
[115] Kirkpatrick M (2010) How and why chromosome inversions evolve. *PLoS Biology* 8:e1000501. https://doi.org/10.1371/journal.pbio.1000501
[116] Thompson MJ, Jiggins CD (2014) Supergenes and their role in evolution. *Heredity* 113:1-8. https://doi.org/10.1038/hdy.2014.20
[117] Charlesworth B, Charlesworth D (2000) The degeneration of Y chromosomes. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 355:1563-1572. https://doi.org/10.1098/rstb.2000.0717
[118] Browning SR, Browning BL (2011) Haplotype phasing: existing methods and new developments. *Nature Reviews Genetics* 12:703-714. https://doi.org/10.1038/nrg3054
[119] Price AL, Patterson NJ, Plenge RM, Weinblatt ME, Shadick NA, Reich D (2006) Principal components analysis corrects for stratification in genome-wide association studies. *Nature Genetics* 38:904-909. https://doi.org/10.1038/ng1847
[120] Mieulet D, Aubert G, Bres C, et al. (2018) Unleashing meiotic crossovers in crops. *Nature Plants* 4:1010-1016. https://doi.org/10.1038/s41477-018-0311-x
[121] Epstein R, Sajai N, Zelkowski M, Zhou A, Robbins KR, Pawlowski WP (2023) Exploring impact of recombination landscapes on breeding outcomes. *Proceedings of the National Academy of Sciences* 120:e2205785119. https://doi.org/10.1073/pnas.2205785119
[122] Taagen E, Bogdanove AJ, Sorrells ME (2020) Counting on crossovers: controlled recombination for plant breeding. *Trends in Plant Science* 25:455-465. https://doi.org/10.1016/j.tplants.2019.12.017
[123] Rodgers-Melnick E, Bradbury PJ, Elshire RJ, et al. (2015) Recombination in diverse maize is stable, predictable, and associated with genetic load. *Proceedings of the National Academy of Sciences* 112:3823-3828. https://doi.org/10.1073/pnas.1413864112
[124] Marand AP, Jansky SH, Zhao H, et al. (2017) Meiotic crossovers are associated with open chromatin and enriched with Stowaway transposons in potato. *Genome Biology* 18:203. https://doi.org/10.1186/s13059-017-1326-8
[125] Keeney S, Giroux CN, Kleckner N (1997) Meiosis-specific DNA double-strand breaks are catalyzed by Spo11, a member of a widely conserved protein family. *Cell* 88:375-384. https://doi.org/10.1016/S0092-8674(00)81876-0
