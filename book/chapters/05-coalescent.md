# Chapter 5. The coalescent

**Status: Verified (mathematical framework).** The coalescent is the large-population limit of standard reproduction models. Its predictions for neutral variation in a randomly mating population of constant size follow directly by derivation, and most simulation and demographic inference builds on it. What remains unsettled is how often real species meet these assumptions. Population structure, linked selection, skewed offspring numbers and clonal reproduction all change the genealogy, so a history inferred under a misspecified model can be precise and wrong.

Related notes in this repository: [coalescent](../../theories/coalescent/THEORY.md), [infinite-sites-watterson](../../theories/infinite-sites-watterson/THEORY.md), [tajima-1983-nucleon-genealogy](../../theories/tajima-1983-nucleon-genealogy/THEORY.md), [ewens-sampling-formula](../../theories/ewens-sampling-formula/THEORY.md), [tajima-d](../../theories/tajima-d/THEORY.md), [stepping-stone-model](../../theories/stepping-stone-model/THEORY.md).

## 5.1 Statement and history

### 5.1.1 Statement of the theory

The coalescent turns population genetics backwards in time. Instead of following allele frequencies forward, it traces the ancestry of a sample of n gene copies back until they meet in a single common ancestor. A diploid population of size N holds 2N gene copies. Each pair of lineages merges (coalesces) with probability about 1/(2N) per generation, giving a pairwise coalescence rate of 1/(2N). When k lineages remain, there are k(k−1)/2 pairs; measured in units of 2N generations, the waiting time to the next merger follows an exponential distribution with rate k(k−1)/2. Mutations are then placed along the branches of the tree. Provided offspring numbers have small variance relative to population size, the same genealogy is the large-population limit of the Wright–Fisher model and several related exchangeable models [3, 4].

Polymorphism data reflect a unique, non-repeatable evolutionary history. The coalescent presents a coherent statistical framework for analysing those genetic polymorphisms [8]. On a diffusion time scale, genealogical and line-of-descent processes simplify and unify classical selectively neutral models, including the multiallele single-locus Wright–Fisher model, the infinite-sites model and the infinite-alleles model [28]. Mutations placed on the resulting genealogy split into external and internal branches, whose statistical properties respond differently to selective neutrality and provide a basis for testing whether mutations at a locus are neutral [30].

### 5.1.2 History and key papers

Earlier sampling theory set up the questions. Ewens derived the sampling distribution of allele counts at a selectively neutral locus and used it to test neutrality [1]. Watterson obtained the distribution of the number of segregating sites in a sample from a population with recurrent mutation and no recombination [2]. In 1982 Kingman defined the coalescent as a stochastic process [3], and he later described how those ideas took shape between 1974 and 1982 [4]. In 1983 Hudson studied an infinite-site model with crossing-over and derived the variance of the number of segregating sites with recombination [5]; that same year Tajima developed a theory of the expected relationship among DNA sequences sampled under mutation and drift, including the number of nucleotide differences between them [6]. In 1984 Tavaré reviewed genealogical and line-of-descent processes, demonstrating the central role of genealogical Markov chains and diffusion time scale approximations in classical neutral models [28]. Tajima then compared segregating sites against pairwise differences to build a test of the neutral mutation hypothesis [7]. In 1993 Fu and Li classified mutations onto external and internal branches of the genealogy and derived statistical tests of neutrality from their relationships to estimates of θ [30]. In 1994 Griffiths and Tavaré developed a coalescent sampling theory for deterministically varying population size, giving recursions and a Monte Carlo approximation for infinite-alleles, infinite-sites and finite-sites models, illustrated with mitochondrial control region data from a North American Indian tribe [29]. Rosenberg and Nordborg summarised the coalescent as a coherent statistical framework for polymorphism data [8], and Nordborg and Tavaré reviewed how linkage disequilibrium records that same genealogical history [77].

## 5.2 What the theory predicts

### 5.2.1 Kingman’s n-coalescent

Kingman’s n-coalescent is a continuous-time Markov chain on the partitions of the sample [3]. While k lineages remain, each pair coalesces independently; in units of 2N generations, the waiting time T_k to the next merger is exponential with rate k(k−1)/2 and expectation E[T_k] = 2/(k(k−1)). These waits are mutually independent. For a sample of n = 10, E[T_10] = 2/90 ≈ 0.022, E[T_3] = 2/6 ≈ 0.333 and E[T_2] = 1, summing to 1.8 across the nine waits (Figure 5.4a). The last wait alone accounts for 1/1.8 ≈ 0.556 of the expected time to the most recent common ancestor.

![Figure 5.6](../figures/ch05/fig05_6_kingman_coalescent_genealogy_mrca.png)

**Figure 5.6. Kingman's n-coalescent: tracing sampled lineages backward in time to the most recent common ancestor (MRCA).** (a) Five present-day gene copies (1–5, at t = 0) are traced backward in time. Lineages coalesce pairwise (k = 5 → 4 → 3 → 2 → 1) until all lineages meet at the MRCA. While k lineages remain, the waiting time T_k to the next coalescence has mean E[T_k] = 4N_e / [k(k − 1)] generations, so the early waits (T_5, T_4, T_3) are short and the last wait (T_2) takes about half of the total tree height on average. Neutral mutations (M1–M4, red circles) fall along the branches [3, 6]. (b) Each present-day sample carries a mutation only if it descends from the branch on which the mutation occurred: M1 is carried by samples 1 and 2, M2 only by sample 3, M3 by samples 4 and 5, and M4 by samples 1, 2 and 3. Mutations on deep internal branches therefore give intermediate-frequency variants, and mutations on tip branches give singletons [2, 6, 7, 30]. The time axis is labelled in generations scaled by 2N_e; in those units the mean waiting time is E[T_k] = 2 / [k(k − 1)], as in Section 5.2.1 [3]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [2, 3, 6, 7, 30].

### 5.2.2 Tree height and total branch length

The time to the most recent common ancestor is the sum of waiting times from n lineages down to one lineage, so E[T_MRCA] = 2(1 − 1/n). This expectation rises quickly and then approaches 2: it reaches 1.0 for n = 2, 1.8 for n = 10 and 1.95 for n = 40 (Figure 5.4b). Adding sequences therefore adds little to the expected depth of the tree. Total branch length behaves differently. While k lineages remain, mutations accumulate along k branches, giving an expected total length of E[T_total] = 2 Σ_{i=1}^{n−1} 1/i. For n = 10 this equals 2 × 2.828968… ≈ 5.66, and it continues to grow like 2 log n (Figure 5.4b). Most of that extra length sits on short external branches.

### 5.2.3 Watterson’s θ_W and Tajima’s π

Under the infinite-sites model, a mutation occurs at most once and the mutation rate enters only through θ. In a diploid population the usual scaling is θ = 4 N_e μ. Because each unit of total branch length contributes mutations at rate θ/2 and E[T_total] = 2 a_n, the expected number of segregating sites is E[S] = θ a_n, where a_n = Σ_{i=1}^{n−1} 1/i [2]. Watterson’s estimator is θ_W = S / a_n. Tajima’s π is the average number of pairwise nucleotide differences, whose expectation is also θ [6]. Both estimators share the same neutral expectation, yet their variances differ. Tajima’s theory indicates that estimates of the average number of nucleotide differences and nucleon diversity carry large stochastic variance, so increasing sample size does not reduce that variance significantly [6].

### 5.2.4 Site frequency spectrum

Let ξ_i be the number of sites at which the derived allele is present in i of n sampled copies. Under the standard neutral coalescent, E[ξ_i] = θ/i for i = 1, …, n−1 (Figure 5.2b). Rare alleles dominate this spectrum. For n = 20 and θ = 1, the expected singleton count is 1, whereas the expected count at frequency 10 is 0.1. Population growth adds singletons, decline or structure adds intermediate-frequency variants, and Tajima’s D summarises the difference between θ_W and π [7]. Under selective neutrality, the expected number of external mutations equals θ = 4 N_e μ regardless of sample size; selection tends to push this count away from expectation while affecting internal mutations less [30].

### 5.2.5 Variable population size and the IICR

When population size changes deterministically, the coalescent remains the same process running on a clock whose speed is inversely proportional to N_e(t) [29]. A bottleneck raises the coalescence rate while the population is small, whereas growth lowers it, leaving recent coalescences rare and concentrating older ones in the smaller ancestral population (Figure 5.5a). Because the pairwise coalescence rate at time t is inversely proportional to population size at that moment, the distribution of coalescence times in one genome retains information about past size [10]. The inverse instantaneous coalescence rate (IICR) is the reciprocal of that pairwise rate. In a panmictic population the IICR equals the relative size trajectory, so a bottleneck, an expansion and a constant size produce distinct IICR curves (Figure 5.5b). Still, a given curve is not unique to size change. Structure can reproduce it, so an IICR plot summarises the sample instead of recording a census history [19, 20].

### 5.2.6 Recombination, the ARG and the SMC

Along a chromosome, the genealogy changes at recombination breakpoints, leaving a genome with many correlated local trees [5]. Griffiths and Marjoram formulated ancestral inference for samples with recombination [73], and Wiuf and Hein described recombination as a point process that splits ancestral material along the sequence [74]. Coalescence and recombination events together form the ancestral recombination graph (ARG). The full ARG is awkward for long sequences. The sequentially Markovian coalescent (SMC) retains only the local tree and lets it change along the sequence as a Markov process [9]. By banning coalescence between lineages with no overlapping ancestral material, this approximation produces a process whose properties stay very close to the full coalescent with recombination [9]. Marjoram and Wall implemented that algorithm and added a modification, called SMC′, that deletes the old line only after adding the new recombinant line [75]. That change restores a class of recombinations excluded by the original SMC, namely those whose two daughter lines coalesce with each other before joining any other line, slightly improving the match to the full coalescent [75]. Chen, Marjoram and Wall then built a fast, flexible simulator of DNA sequence data [76].

### 5.2.7 Structured coalescent and incomplete lineage sorting

In a geographically structured population, two lineages can coalesce only while occupying the same deme, while migration moves lineages between demes [85, 86]. Wakeley derived the distribution of segregating sites in Wright’s island model [87], and Wilkinson-Herbots compared genealogies and differentiation under several models of structure [88]. When demes are large and migration is not rare, time scales separate: lineages scatter rapidly across demes, and the subsequent coalescence of those scattered lineages approximates a Kingman coalescent with a rescaled effective size [86]. Between species, the same logic becomes the multispecies coalescent. Gene trees can disagree with the species tree when ancestral polymorphism survives a speciation interval, producing incomplete lineage sorting [89, 90]. Large ancestral populations and short speciation intervals raise the probability of discordance [91]. Concatenating discordant loci can make standard phylogenetic estimators inconsistent [97].

### 5.2.8 Multiple-merger coalescents

Kingman’s coalescent assumes no single individual parents a non-negligible fraction of the next generation. When offspring numbers are highly skewed, three or more lineages can merge simultaneously. Pitman constructed Λ-coalescents with multiple collisions [31], Sagitov obtained the general asynchronous multiple-merger coalescent [98], and Schweinsberg treated simultaneous multiple collisions in Ξ-coalescents [99]. Möhle and Sagitov classified the coalescent generators of haploid exchangeable models [32]. Recurrent advantageous mutations also reshape genealogies, and Durrett and Schweinsberg derived the corresponding coalescent [100]. These trees are more unbalanced than Kingman trees. Because they place a larger fraction of total branch length on external branches (with shorter internal branches), their site frequency spectra are not proportional to 1/i [105].

## 5.3 Evidence for

### 5.3.1 It is a limit theorem

The coalescent is derived, not fitted. For large N, genealogies of the Wright–Fisher and related models converge directly to it [3, 4]. Forward theory independently obtained the same predictions for segregating sites, pairwise differences and allele counts [1, 2, 6].

### 5.3.2 Simulation

Hudson’s ms program became the reference for checking summary statistics. It generates samples under a Wright–Fisher neutral model with infinite sites, recombination, gene conversion, migration and changing population size [11]. Kelleher and colleagues later made exact coalescent simulation practical for millions of samples and introduced a compact store for correlated trees along a genome [12]. Using the succinct tree sequence data structure and the tskit library, msprime 1.0 runs ancestry and mutation simulations that are often many times faster and more memory efficient than specialised alternatives [34].

### 5.3.3 Inference from whole genomes

PSMC inferred human population sizes between about ten thousand and a million years ago from single diploid genomes [10]. MSMC used the first coalescence among several genomes to reach more recent times and estimate population splits, finding that the separation of non-African ancestors from Yoruba ancestors began long before 50,000 years ago [13]. MSMC2 provides the later implementation of that multiple sequentially Markovian analysis [82]. SMC++ analyses hundreds of unphased genomes [14]. Other summaries use the site frequency spectrum or identity-by-descent tracts: dadi fits demographic models to the joint spectrum of several populations [80], fastsimcoal2 fits composite likelihoods from the spectrum [81], and the length distribution of identity-by-descent tracts records fine-scale recent size history [83]. Large samples also support direct inference of size history and locus-specific mutation rates from genomic variation [84]. A 2021 review noted that next-generation sequencing expanded available data for reconstructing demographic history from thousands to hundreds of thousands of SNPs in the 2000s to thousands of full genomes in the 2020s [69]. Viral genealogies have their own coalescent summaries. Skyline plots estimate past population size from reconstructed trees [78], Bayesian skyline methods place a prior on that history [79], and phylodynamic models examine what “effective number of infections” means when transmission is skewed [114].

### 5.3.4 Genealogies at scale

Tree sequences can now be inferred across whole genomes. tsinfer handles four orders of magnitude more sequences than earlier exact methods [15], and Relate estimates genealogies, branch lengths and mutation ages for more than 10,000 sequences [16]. Both methods build on the coalescent and recover simulated histories, providing a strong internal check. Earlier likelihood methods estimated recombination rates from population genetic data and gene sequences [106, 107], and Li and Stephens modelled linkage disequilibrium and identified recombination hotspots from SNP data [108]. For local trees and ARGs, ARGweaver inferred genome-wide ancestral recombination graphs by sampling local trees [109], RENT+ reconstructed local trees from haplotypes with recombination [110], and ARGinfer sampled ARGs directly under the coalescent with recombination instead of relying on the SMC [120]. A 2024 representation stores an ARG so the same genealogy can be queried without duplicating shared branches [111].

### 5.3.5 Practice in non-model species

Beichman and colleagues surveyed coalescent-based demographic inference for non-model organisms [17], and Mather and colleagues compiled a practical guide to SMC methods [18]. The multispecies coalescent is now a standard model for species trees. Rannala and Yang estimated species divergence times and ancestral population sizes from DNA sequences across multiple loci [92], while Edwards reviewed whether a coalescent-based theory of molecular systematics was emerging [93]. Practical estimators soon followed, including a maximum pseudo-likelihood species-tree method [94], ASTRAL for genome-scale gene trees [95], and ASTRAL-III for partially resolved gene trees [96].

## 5.4 Evidence against, and difficulties

### 5.4.1 Structure mimics size change

Population structure alone can generate signals of size change. Mazet and colleagues showed that analysing n-island data under a panmictic model can yield a bottleneck estimate that is precise yet meaningless [19]. Chikhi and colleagues extended this result with the inverse instantaneous coalescence rate (IICR), showing that the same structured population of constant size gives different apparent histories depending on where the two genes are sampled (Figure 5.1) [20]. Even from a single diploid individual, maximum likelihood and model choice can distinguish instantaneous size change from a symmetric island model [66], and the non-stationary structured coalescent allows IICR calculation under changing gene flow and deme sizes [67].

### 5.4.2 Skewed offspring numbers

Highly skewed offspring numbers lead to a different genealogical limit. When a few individuals contribute a large share of the next generation, lineages coalesce in multiple mergers. Eldon and Wakeley found five possible limit processes, only one corresponding to the usual model, while the other four make sharply different predictions about diversity [21]. Mathematically, Pitman constructed Λ-coalescents with multiple collisions [31], and Möhle and Sagitov classified coalescent generators for haploid exchangeable population models allowing simultaneous multiple mergers [32]. Under infinite sites, likelihoods for multiple-collision coalescents can be computed by recursion [101], and the site frequency spectrum of a Λ-coalescent has its own expectation, variance and covariance [105]. Highly fecund marine fish and shellfish are classical candidates for sweepstakes reproduction [102], and a 2020 review treats the evolutionary genomics of high fecundity from viruses to gadids [103]. At the Atlantic cod Ckma gene, multiple-merger models accounted for the high frequency of singleton sites and indicated reproductive sweepstakes, while the same locus also showed a signature of balancing selection [104]. Across 45 genome-wide spectra, multiple-merger models fitted better than Kingman’s coalescent in most species, including *Arabidopsis thaliana* and *Zea mays*, although allele misorientation, structure and growth can also produce a U-shaped spectrum [117]. In *Mycobacterium tuberculosis*, multiple-merger models fitted 10 of 11 local outbreak data sets better than Kingman’s coalescent [115].

### 5.4.3 Linked selection

Background selection and biased gene conversion together affect as much as 95% of human variants; synonymous and non-transcribed sites are affected too, so using them for demographic inference can produce strong biases [22]. Chapter 8 treats linked selection. Simulations also show that linked selective sweeps bias demographic parameter estimates, often severely, and can lead to incorrect model selection [64]. Failing to account for background selection can positively mislead approximate Bayesian demographic inference [65].

### 5.4.4 Approximations

The full coalescent with recombination is hard to use for likelihood inference. The SMC substitutes a simpler model whose accuracy must be checked [9, 75]. Phasing switch errors can also badly distort histories inferred from phased genomes [14].

### 5.4.5 Interpretation

SMC plots are easy to over-read. Their time and size axes depend on the mutation rate and generation time, and their shape depends on sample choice [18].

## 5.5 Status and reasoning

### 5.5.1 Status label and its reasons

**Verified as a mathematical framework.** The coalescent is an exact consequence of its starting models, and its neutral predictions are confirmed by simulation and by agreement among independent statistics [3, 11, 12]. Applying it to a given species is a different matter. Whenever structure, linked selection, skewed reproduction or clonality is present, a history inferred under the standard model should be treated as a hypothesis, not a settled result [19, 20, 21, 22].

### 5.5.2 What would change the verdict

Because the coalescent is a limit theorem derived from explicit reproduction models, no empirical dataset can falsify the mathematics itself [3, 4]. Evidence that standard assumptions fail in a given system is different. Such findings change how the framework is applied and can move a specific species’ demographic inference from accepted to contested. That shift is required whenever population structure explains an observed IICR trajectory [19, 20, 67], whenever background selection, biased gene conversion or linked selective sweeps distort the sites used for inference [22, 64, 65], or whenever high-fecundity sweepstakes reproduction fits a multiple-merger process such as the Durrett–Schweinsberg coalescent better than Kingman’s coalescent [21, 58]. In each case, the standard neutral baseline must be replaced with a biologically relevant baseline model [63].

## 5.6 Plants, crops and grapevine

### 5.6.1 Selfing and structure

In *Arabidopsis thaliana*, the first phase of the 1001 Genomes Project sequenced 80 strains from diverse habitats [23]. Strong structure and selfing shrink the effective count of independent lineages below the number of plants sampled. A later survey mapped 1,135 natural inbred lines. It identified relict populations, primarily in the Iberian Peninsula, that mixed with a lineage spreading to northern latitudes from an unknown glacial refugium [70].

### 5.6.2 Domestication histories

In maize, the domestication bottleneck reduced the efficiency of purifying selection, yet young alleles show stronger purifying selection because present-day populations are very large; recent demographic change can therefore produce effects that conflict with expectations based on long-term Ne alone [24]. High-depth resequencing of 31 maize landraces and four wild teosinte individuals (*Zea mays* ssp. *parviglumis*) revealed declines in effective population size from a protracted domestication bottleneck and serial founder effects, alongside highland introgression from *Zea mays* ssp. *mexicana* that likely reduced deleterious allele prevalence [71]. In the 45-species comparison, a multiple-merger model fitted the genome-wide maize spectrum better than Kingman’s coalescent, so a Kingman domestication history is not the only reading of that spectrum [117]. Seed banks cause a related plant departure from the standard coalescent. In two wild tomato species, seed-bank parameters were inferred from ecological and genetic data [112]. Transitions to self-fertilisation can also be dated jointly with demographic history from whole-genome sequences [113].

### 5.6.3 Grapevine

Zhou and colleagues inferred a long population decline in grapes before domestication, suggesting low-intensity cultivation as its cause [25]. In 472 *Vitis* accessions, Liang and colleagues inferred a recent expansion and contraction of effective size in domesticated grapevines along with a distinct history for cultivars from the pan-Black Sea region [26]. Analyses differ on the number of domestication events. Dong and colleagues dated two concurrent domestications to about 11,000 years ago in Western Asia and the Caucasus [27]. By contrast, an analysis of 204 *Vitis vinifera* genomes supported a single domestication event in Western Asia followed by pervasive introgressions from European wild populations [72]. All of these histories depend on a mutation rate and a generation time (Chapter 6). Because the grapevine sample is structured and partly clonal, declines and expansions in SMC plots should be checked against structured models before they are read as changes in size [19, 20].

### 5.6.4 Clonal propagation

A clone adds many mitotic generations without meiosis. The coalescent counts sexual generations. Somatic generations add mutations without recombination, so a cultivar propagated for centuries is not one more generation in the population genealogy. In plants, somatic mutations are common and may accumulate and pass to gametes, depending on intraorganismal selection, the number of cell divisions between zygote and gametes, and shoot apical meristem structure [62].

## 5.7 How to test it with public data

### 5.7.1 Data

Testing uses a public resequencing panel with population labels. Suitable examples include the 1001 Genomes data [23] or published grapevine panels [26, 27].

### 5.7.2 Tools

Standard software covers each step of this workflow. Simulation uses msprime and ms [11, 12], while size-history inference uses PSMC, MSMC, MSMC2 and SMC++ [10, 13, 14, 82]. Spectrum fitting relies on dadi and fastsimcoal2 [80, 81], and genealogy inference relies on tsinfer and Relate [15, 16].

### 5.7.3 Analysis

The analysis proceeds in four steps. (1) Compute the site frequency spectrum, Watterson’s θ, π (see [Appendix B](appendix-b-methods-distances-gene-flow-frequency-spectrum.md), section B.3.1) and Tajima’s D in putatively neutral regions far from genes. (2) Run an SMC method on several individuals from different subpopulations. (3) Simulate both the inferred history and an alternative structured model of constant size, checking whether both reproduce the observed SFS and IICR [20]. (4) Report the mutation rate and generation time used. Defining a biologically relevant baseline model that characterises non-adaptive processes is recommended before testing adaptive hypotheses [63]. Three companion scripts generate the chapter’s simulated figures: [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py) simulates coalescent trees and spectra (Figure 5.2); [`scripts/fig05_4_kingman_waiting_times.py`](../scripts/fig05_4_kingman_waiting_times.py) draws the Kingman waiting times and expectations of T_MRCA and total branch length (Figure 5.4); and [`scripts/fig05_5_iicr_demography_structure.py`](../scripts/fig05_5_iicr_demography_structure.py) draws relative size histories and the pairwise IICR under panmixia and under a two-deme model of constant size (Figure 5.5).

### 5.7.4 What would break the framework

Nothing in data can falsify the mathematics itself. What data can show is that a given species departs from the model’s assumptions, for example a spectrum that no single-population history fits.

## 5.8 Recent discoveries, 2015–2026

### 5.8.1 Tree sequences and ancestral recombination graphs, including biobank-scale inference

Reviews in 2024 and 2025 survey recent progress in reconstructing and simulating ancestral recombination graphs (ARGs) [38] and the use of ARGs in population genetics [39]. Tree sequence encodings have greatly increased computational speed. Ralph and colleagues defined a general duality between sequence statistics and genealogical trees using the succinct tree sequence encoding, computing statistics by site, branch or node several orders of magnitude faster and with less memory than optimised matrix-based methods [40]. Wohns and colleagues introduced nonparametric methods to infer a unified genealogy of modern and ancient humans, using ancient samples to constrain and date relationships alongside a nonparametric estimator of ancestor geographical locations [33].

ARG inference now reaches biobank genotyping arrays. Zhang and colleagues developed ARG-Needle and inferred genome-wide genealogies for 337,464 UK Biobank individuals [35]. Across seven complex traits, genealogy-based association detected more rare and ultra-rare signals (N = 134, frequency range 0.0007–0.1%) than genotype imputation using about 65,000 sequenced haplotypes (N = 64). In 138,039 exome sequencing samples, those associations tagged underlying sequencing variants (average r = 0.72) enriched 4.8× for loss-of-function variation [35].

Accuracy and scalability still trade off across methods. In a benchmark of pairwise coalescence times under neutral coalescent simulations, Brandt and colleagues found that inferred coalescence times at each locus were most accurate in ARGweaver and often more accurate in Relate than in tsinfer+tsdate; all three methods tended to overestimate small coalescence times and underestimate large ones, and ARGweaver’s posterior stayed closer to the expected posterior than Relate’s at a substantial cost in scalability [37]. To address uncertainty at moderate scale, Deng and colleagues introduced SINGER, accelerating posterior ARG sampling by two orders of magnitude for hundreds of whole-genome sequences and improving robustness to model misspecification [36].

### 5.8.2 Deep learning for population genetic inference, including demographic history

Supervised machine learning has entered population genetic inference. Reviews in 2018, 2023 and 2024 examine supervised machine learning, and deep learning in particular, as an approach to inference [41, 47, 48]. Flagel and colleagues represented DNA sequence alignments as images and applied convolutional neural networks (CNNs) to infer demographic events, recombination maps and recent adaptation, finding that CNNs frequently matched or exceeded the accuracy of existing methods even where no likelihood approach existed [44].

For demographic history specifically, Sanchez and colleagues designed permutation-invariant artificial neural networks taking SNPs from a single population to infer past effective population size history without handcrafted summary statistics [42]. Their approach compared fairly well with an Approximate Bayesian Computation (ABC) approach based on handcrafted features, improved performance when combined with ABC, and reconstructed effective population size histories of cattle breeds [42]. Wang and colleagues introduced pg-gan, a generative adversarial network that learns to generate realistic synthetic data, recovering parameters in a simulated isolation-with-migration model and recapitulating features of 1000 Genomes Project human data [43]. Deep learning now pairs directly with ARGs too. Hejase and colleagues built SIA on a Long Short-Term Memory recurrent neural network to infer selection coefficients, allele frequency trajectories and selection onset times, recapitulating selection at LCT and detecting novel signals in European (CEU) samples at MC1R and ABCC11 [46].

Systematic comparison relies on shared simulation benchmarks. Adrion and colleagues created stdpopsim, a community-maintained library of published population genetic simulation models, and gave examples of using it to compare demographic inference methods systematically [45]. Even so, a 2023 review noted that applications of deep learning to empirical data sets mostly replicate previous findings of demography reconstruction and signals of natural selection in model organisms [47]. Both that review and a 2024 review point to interpretability and robustness as areas for further work, with the 2024 review adding efficiency as well [47, 48].

### 5.8.3 Ancient genomes as time-stamped samples in population-history and selection inference

Ancient DNA turns historical specimens into time-stamped genetic samples. It allows allele frequencies in ancestral populations to be ascertained directly [53] and anchors genealogies in directly observed historical genetic variation [51]. In 2015, Mathieson and colleagues analysed 230 West Eurasians dated between 6500 and 300 BC, showing that Anatolian Neolithic farmers were the source of Europe’s first farmers, identifying admixture into the Samara steppe from at least two external sources, and detecting selection at loci associated with diet, pigmentation, immunity and two episodes on height [49]. In a 2018 review, Skoglund and Mathieson noted that prehistoric human genomes refined the timing and structure of the out-of-Africa expansion and agricultural expansions in Africa, Europe and Oceania, while leaving much unknown about Asia and Africa [50].

Dedicated coalescent methods now make use of these ancient samples. Schiffels and colleagues sequenced 10 individuals from the late Iron Age to the middle Anglo-Saxon period near Cambridge; by analysing shared rare variants with hundreds of modern samples, they estimated that contemporary East English populations derive on average 38% of their ancestry from Anglo-Saxon migrations, and they introduced rarecoal to infer population history and fine-scale ancestry from rare variants [52]. Speidel and colleagues introduced Colate to infer coalescence rates from low-coverage ancient genomes without phasing or imputation, alongside an extension of Relate for deeply sequenced ancient genomes [51]. When applied to 278 present-day and 430 ancient samples (>0.5× mean coverage), their approach identified directional gene flow between early farmers and European hunter-gatherers and localised an elevated TCC/TTC mutation rate signal to the Late Glacial Period (about 10,000–15,000 years ago), strongest in Neolithic farmers [51]. For allele frequency time series, Schraiber and colleagues developed a Bayesian path-augmentation method and found in horse coat colour data that ignoring demographic history can significantly bias selection inference [53]. As Dehasque and colleagues noted, paleogenomic data can suffer from postmortem damage, fragmentation, low coverage and typically low sample size [54].

## 5.9 Common mistakes

1. Reading a PSMC curve as census size. If samples come from a structured species, it cannot be read as the size of one population either.
2. Using genic or low-recombination regions for demographic inference. Linked selection cannot be ignored in those regions.
3. Comparing dates across studies with inconsistent parameters. Changing the mutation rate or generation time between studies shifts inferred dates.
4. Treating a negative Tajima’s D as sufficient evidence of expansion. Selection and sampling produce negative values too.
5. Reading an IICR curve as a census history. That reading fails when the sample comes from a structured population of constant size [19, 20].
6. Using a Kingman null model alone. For a high-fecundity species, a multiple-merger alternative should be checked [21, 117].
7. Ignoring linked selection when fitting demographic models. Leaving out background selection or linked selective sweeps biases parameter estimates and demographic model selection [64, 65].
8. Inferring reproductive skew without accounting for nonequilibrium demography. Ignoring demographic change can seriously bias the inferred coalescent model [57].

## 5.10 Open questions

### 5.10.1 How much of the apparent bottleneck in crop demographic histories reflects structure and selection rather than size?

Population structure alone can generate IICR trajectories that resemble bottlenecks under panmictic models [19, 20]. Linked selective sweeps, background selection and biased gene conversion can likewise severely bias demographic parameter estimates and model choice [22, 64, 65]. In domesticated maize, the domestication bottleneck led to a decline in the efficiency of purifying selection [24], and introgression from wild teosinte (*Zea mays* ssp. *mexicana*) is likely to have reduced the prevalence of deleterious alleles [71]. Newer structured models now handle these confounders directly. Frameworks such as the Non-Stationary Structured Coalescent and piecewise stationary n-island IICR fitting allow changes in connectivity and deme sizes to be modelled explicitly [67, 68]. Joint inference of selfing transitions and demographic history is already possible from whole-genome sequences [113], yet that analysis does not by itself separate a domestication bottleneck from structure and linked selection. Separating those forces will require jointly fitting structured coalescent models and linked-selection baselines to resequencing panels of crops and their wild relatives [63, 67].

### 5.10.2 Which coalescent model fits species with high fecundity and skewed reproduction, including many trees and marine organisms?

When a few individuals produce a large fraction of the next generation, genealogies converge to multiple-merger coalescents (such as Λ- and Ξ-coalescents), departing from Kingman’s coalescent [21, 31, 32, 59]. A 2023 study noted that two points remain unresolved: whether highly fecund organisms reproduce through sweepstakes, and if they do, what relative roles neutral and selective sweepstakes play [58]. Studies of individual species report mixed outcomes. Pacific oyster data suggested rare events in which about 8% of the population is replaced by one individual’s offspring [21]; Japanese sardine data indicated high reproductive variance with few signs of recent expansion [57]; and Atlantic cod genomic data were better explained by the Durrett–Schweinsberg selective sweepstakes coalescent than by Kingman or Xi-Beta models [58]. In a 45-species comparison including *Arabidopsis thaliana* and *Zea mays*, a multiple-merger model fitted both spectra better than Kingman’s coalescent [117]. Forest trees were not included in that comparison. Resolving model choice will require whole-genome comparisons across diverse marine organisms and forest trees that explicitly test neutral and selective multiple-merger models [58, 59, 103].

### 5.10.3 How should somatic generations in clonal crops be added to the genealogy?

Somatic mutations are common in plants. They may accumulate and pass to gametes under the influence of intraorganismal selection, shoot apical meristem structure and branching, and the number of cell divisions separating the zygote from gametes [62]. Key quantities remain poorly understood, including the total somatic mutation rate, the distribution of selective effects within the plant body, and how far the germline is sheltered from somatic mutations [62]. In domesticated grapes, genomic data show more deleterious mutations in heterozygous states than in wild ancestors, due in part to clonal propagation sheltering recessive alleles [25]. Progress will depend on empirical estimates of somatic mutation rates and fitness effects across cell lineages and whole plants (including within-canopy mutation coalescent studies), together with theoretical models of plant evolutionary genetics that incorporate somatic mutation [62].

### 5.10.4 How should multiple-merger genealogies be handled in routine inference?

Both population growth and multiple mergers produce an excess of singletons, and failing to account for demography can seriously bias inferred multiple-merger models [55, 57]. Although time-changed Λ-coalescents have been constructed as limits of Cannings models with arbitrary time changes [56], a 2014 review noted that most statistical tests were developed under Kingman’s coalescent [59]. Several newer methods address this gap. When segregating sites are sufficiently numerous, approximate likelihood, minimum-distance statistics and ABC using the normalised site-frequency spectrum can distinguish exponential or algebraic growth from multiple-merger coalescents [55], and an approximate-likelihood framework under a time-inhomogeneous psi-coalescent jointly estimates coalescent and growth parameters from whole-genome data [57]. Multi-locus data can distinguish population growth from multiple-merger coalescents as well [116]. MMC-ABC jointly infers demography and selection under a Ψ-coalescent and was applied to influenza A evolution experiments [118]. SMβC extends the MSMC calculation to a Beta-coalescent and can take an ARG or sequence data as input, currently for small simultaneous samples [119]. Routine genomic use still needs scalable inference tools that jointly estimate multiple-merger parameters, demography and selection across whole genomes [57, 58, 119].

### 5.10.5 How can genealogies be built for clonal and partly selfing organisms?

Partial self-fertilisation can be incorporated into neutral ancestral recombination graphs by rescaling parameters, predicting more extensive linkage disequilibrium than under random mating [60]. Facultative sex in diploids is far less understood. Beyond simple cases, when sex is rare, gene conversion becomes a significant force reducing within-individual diversity and can dampen or entirely reverse expected genomic signatures of infrequent sex [61]. Analytical two-sample coalescent times and a multisample coalescent algorithm now accommodate facultative sex, gene conversion, selfing, population subdivision and heterogeneity in rates of sex [61]. Building realistic genealogies for these taxa will require reconstruction methods that jointly incorporate partial selfing, facultative sex, gene conversion and somatic mutation [60, 61, 62].

## Figures

![Figure 5.1](../figures/ch05/published/chikhi2018_fig1.jpg)

**Figure 5.1.** Inferred population size changes (IICR) for one- and two-dimensional stepping-stone models of constant size. In a and b the two genes were sampled in the same deme; in c and d in different demes. a, c: one-dimensional model; b, d: two-dimensional model. For comparison, each panel shows a comparable n-island model (simulated and theoretical IICR). Reproduced unchanged from Chikhi L, Rodríguez W, Grusea S, et al. (2018) The IICR (inverse instantaneous coalescence rate) as a summary of genomic diversity: insights into demographic inference and model choice. *Heredity* 120:13–24, Figure 1. https://doi.org/10.1038/s41437-017-0005-6. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 5.2](../figures/ch05/fig05_2_coalescent_times_sfs_sim.png)

**Figure 5.2.** (a) Time to the most recent common ancestor for n = 10 in 20,000 simulated coalescent trees; dashed line, the expectation 2(1 − 1/n). (b) Share of segregating sites by derived allele count, constant size versus a tenfold larger population in the recent 0.5 units of 2N generations; points, the neutral expectation proportional to 1/i. Simulation; made with [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py).

![Figure 5.3](../figures/ch05/fig05_3_coalescent_assumptions_schematic.png)

**Figure 5.3.** Assumptions of the standard coalescent and what is seen when each fails. Schematic; made with [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py).

![Figure 5.4](../figures/ch05/fig05_4_kingman_waiting_times.png)

**Figure 5.4.** Kingman expectations in units of 2N generations. (a) Expected waiting time E[T_k] = 2/(k(k−1)) while k lineages remain, for a sample of n = 10. The waits sum to E[T_MRCA] = 1.80, and the last wait is 1.00. (b) E[T_MRCA] = 2(1 − 1/n) and E[T_total] = 2 Σ_{i=1}^{n−1} 1/i against sample size. The dashed line marks 2, the limit of E[T_MRCA]. Points mark n = 10, where E[T_MRCA] = 1.80 and E[T_total] = 5.66. Made with [`scripts/fig05_4_kingman_waiting_times.py`](../scripts/fig05_4_kingman_waiting_times.py).

![Figure 5.5](../figures/ch05/fig05_5_iicr_demography_structure.png)

**Figure 5.5.** Pairwise inverse instantaneous coalescence rate (IICR) under size change and under structure. Time runs into the past in units of 2 N_0 generations. (a) Relative size N(t)/N_0 for a constant population, a bottleneck of relative size 0.2 from t = 0.5 to t = 1.0, and growth with N(t)/N_0 = exp(−t). (b) Pairwise IICR for those three panmictic histories, and for two demes of constant size with scaled migration M = 4Nm = 1 when both sampled lineages start in the same deme. In the panmictic cases the IICR equals relative size. The island IICR rises from 1.00 at t = 0 to 2.13 at t = 1 and 2.62 at t = 4, although deme sizes do not change. The island curve is calculated in the script; it is not a replot of Figure 5.1. Made with [`scripts/fig05_5_iicr_demography_structure.py`](../scripts/fig05_5_iicr_demography_structure.py).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 5.7](../figures/external/GAP_ch05_incomplete_lineage_sorting_gene_tree_species_tree.png)

**Figure 5.7.** Incomplete lineage sorting (ILS): the gene tree topology disagrees with the species tree. By Sun Jiao (Interaccoonale). Source: Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Incomplete_Lineage_Sorting.svg (rendered from SVG). Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 5.8](../figures/external/SCH_ch05_arg_recombination_events.png)

**Figure 5.8.** Examples of recombination events in an ancestral recombination graph (ARG). Reproduced from a review of ancestral recombination graph approaches to human ancestry simulation and inference, *Frontiers in Bioinformatics* 6:1878981 (2026), Figure 2. https://doi.org/10.3389/fbinf.2026.1878981. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 5.9](../figures/external/singer2025_fig2_arg_benchmark_tmrca.png)

**Figure 5.9.** Benchmark of SINGER against ARGweaver, Relate and tsinfer+tsdate on simulated data, including inferred versus true pairwise coalescence times. Reproduced from Deng Y, Nielsen R, Song YS (2025) Robust and accurate Bayesian inference of genome-wide genealogies for hundreds of genomes. *Nature Genetics* 57:2124–2135, Fig. 2. https://doi.org/10.1038/s41588-025-02317-9. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

1. Ewens WJ (1972) The sampling theory of selectively neutral alleles. *Theoretical Population Biology* 3:87-112. https://doi.org/10.1016/0040-5809(72)90035-4
2. Watterson GA (1975) On the number of segregating sites in genetical models without recombination. *Theoretical Population Biology* 7:256-276. https://doi.org/10.1016/0040-5809(75)90020-9
3. Kingman JFC (1982) The coalescent. *Stochastic Processes and their Applications* 13:235-248. https://doi.org/10.1016/0304-4149(82)90011-4
4. Kingman JFC (2000) Origins of the Coalescent: 1974-1982. *Genetics* 156:1461-1463. https://doi.org/10.1093/genetics/156.4.1461
5. Hudson RR (1983) Properties of a neutral allele model with intragenic recombination. *Theoretical Population Biology* 23:183-201. https://doi.org/10.1016/0040-5809(83)90013-8
6. Tajima F (1983) Evolutionary relationship of DNA sequences in finite populations. *Genetics* 105:437-460. https://doi.org/10.1093/genetics/105.2.437
7. Tajima F (1989) Statistical method for testing the neutral mutation hypothesis by DNA polymorphism. *Genetics* 123:585-595. https://doi.org/10.1093/genetics/123.3.585
8. Rosenberg NA, Nordborg M (2002) Genealogical trees, coalescent theory and the analysis of genetic polymorphisms. *Nature Reviews Genetics* 3:380-390. https://doi.org/10.1038/nrg795
9. McVean GAT, Cardin NJ (2005) Approximating the coalescent with recombination. *Philosophical Transactions of the Royal Society B: Biological Sciences* 360:1387-1393. https://doi.org/10.1098/rstb.2005.1673
10. Li H, Durbin R (2011) Inference of human population history from individual whole-genome sequences. *Nature* 475:493-496. https://doi.org/10.1038/nature10231
11. Hudson RR (2002) Generating samples under a Wright–Fisher neutral model of genetic variation. *Bioinformatics* 18:337-338. https://doi.org/10.1093/bioinformatics/18.2.337
12. Kelleher J, Etheridge AM, McVean G (2016) Efficient Coalescent Simulation and Genealogical Analysis for Large Sample Sizes. *PLOS Computational Biology* 12:e1004842. https://doi.org/10.1371/journal.pcbi.1004842
13. Schiffels S, Durbin R (2014) Inferring human population size and separation history from multiple genome sequences. *Nature Genetics* 46:919-925. https://doi.org/10.1038/ng.3015
14. Terhorst J, Kamm JA, Song YS (2017) Robust and scalable inference of population history from hundreds of unphased whole genomes. *Nature Genetics* 49:303-309. https://doi.org/10.1038/ng.3748
15. Kelleher J, Wong Y, Wohns AW, et al. (2019) Inferring whole-genome histories in large population datasets. *Nature Genetics* 51:1330-1338. https://doi.org/10.1038/s41588-019-0483-y
16. Speidel L, Forest M, Shi S, et al. (2019) A method for genome-wide genealogy estimation for thousands of samples. *Nature Genetics* 51:1321-1329. https://doi.org/10.1038/s41588-019-0484-x
17. Beichman AC, Huerta-Sanchez E, Lohmueller KE (2018) Using Genomic Data to Infer Historic Population Dynamics of Nonmodel Organisms. *Annual Review of Ecology, Evolution, and Systematics* 49:433-456. https://doi.org/10.1146/annurev-ecolsys-110617-062431
18. Mather N, Traves SM, Ho SYW (2020) A practical introduction to sequentially Markovian coalescent methods for estimating demographic history from genomic data. *Ecology and Evolution* 10:579-589. https://doi.org/10.1002/ece3.5888
19. Mazet O, Rodríguez W, Grusea S, et al. (2016) On the importance of being structured: instantaneous coalescence rates and human evolution—lessons for ancestral population size inference? *Heredity* 116:362-371. https://doi.org/10.1038/hdy.2015.104
20. Chikhi L, Rodríguez W, Grusea S, et al. (2018) The IICR (inverse instantaneous coalescence rate) as a summary of genomic diversity: insights into demographic inference and model choice. *Heredity* 120:13-24. https://doi.org/10.1038/s41437-017-0005-6
21. Eldon B, Wakeley J (2006) Coalescent Processes When the Distribution of Offspring Number Among Individuals Is Highly Skewed. *Genetics* 172:2621-2633. https://doi.org/10.1534/genetics.105.052175
22. Pouyet F, Aeschbacher S, Thiéry A, et al. (2018) Background selection and biased gene conversion affect more than 95% of the human genome and bias demographic inferences. *eLife* 7:e36317. https://doi.org/10.7554/eLife.36317
23. Cao J, Schneeberger K, Ossowski S, et al. (2011) Whole-genome sequencing of multiple Arabidopsis thaliana populations. *Nature Genetics* 43:956-963. https://doi.org/10.1038/ng.911
24. Beissinger TM, Wang L, Crosby K, et al. (2016) Recent demography drives changes in linked selection across the maize genome. *Nature Plants* 2:16084. https://doi.org/10.1038/nplants.2016.84
25. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
26. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
27. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
28. Tavaré S (1984) Line-of-descent and genealogical processes, and their applications in population genetics models. *Theoretical Population Biology* 26:119-164. https://doi.org/10.1016/0040-5809(84)90027-3
29. Griffiths RC, Tavare S (1994) Sampling theory for neutral alleles in a varying environment. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 344:403-410. https://doi.org/10.1098/rstb.1994.0079
30. Fu YX, Li WH (1993) Statistical tests of neutrality of mutations. *Genetics* 133:693-709. https://doi.org/10.1093/genetics/133.3.693
31. Pitman J (1999) Coalescents With Multiple Collisions. *The Annals of Probability* 27:1870-1902. https://doi.org/10.1214/aop/1022874819
32. Möhle M, Sagitov S (2001) A Classification of Coalescent Processes for Haploid Exchangeable Population Models. *The Annals of Probability* 29:1547-1562. https://doi.org/10.1214/aop/1015345761
33. Wohns AW, Wong Y, Jeffery B, et al. (2022) A unified genealogy of modern and ancient genomes. *Science* 375:eabi8264. https://doi.org/10.1126/science.abi8264
34. Baumdicker F, Bisschop G, Goldstein D, et al. (2022) Efficient ancestry and mutation simulation with msprime 1.0. *Genetics* 220:iyab229. https://doi.org/10.1093/genetics/iyab229
35. Zhang BC, Biddanda A, Gunnarsson ÁF, et al. (2023) Biobank-scale inference of ancestral recombination graphs enables genealogical analysis of complex traits. *Nature Genetics* 55:768-776. https://doi.org/10.1038/s41588-023-01379-x
36. Deng Y, Nielsen R, Song YS (2025) Robust and accurate Bayesian inference of genome-wide genealogies for hundreds of genomes. *Nature Genetics* 57:2124-2135. https://doi.org/10.1038/s41588-025-02317-9
37. Y. C. Brandt D, Wei X, Deng Y, et al. (2022) Evaluation of methods for estimating coalescence times using ancestral recombination graphs. *Genetics* 221:iyac044. https://doi.org/10.1093/genetics/iyac044
38. Lewanski AL, Grundler MC, Bradburd GS (2024) The era of the ARG: An introduction to ancestral recombination graphs and their significance in empirical evolutionary genomics. *PLOS Genetics* 20:e1011110. https://doi.org/10.1371/journal.pgen.1011110
39. Nielsen R, Vaughn AH, Deng Y (2025) Inference and applications of ancestral recombination graphs. *Nature Reviews Genetics* 26:47-58. https://doi.org/10.1038/s41576-024-00772-4
40. Ralph P, Thornton K, Kelleher J (2020) Efficiently Summarizing Relationships in Large Samples: A General Duality Between Statistics of Genealogies and Genomes. *Genetics* 215:779-797. https://doi.org/10.1534/genetics.120.303253
41. Schrider DR, Kern AD (2018) Supervised Machine Learning for Population Genetics: A New Paradigm. *Trends in Genetics* 34:301-312. https://doi.org/10.1016/j.tig.2017.12.005
42. Sanchez T, Cury J, Charpiat G, et al. (2021) Deep learning for population size history inference: Design, comparison and combination with approximate Bayesian computation. *Molecular Ecology Resources* 21:2645-2660. https://doi.org/10.1111/1755-0998.13224
43. Wang Z, Wang J, Kourakos M, et al. (2021) Automatic inference of demographic parameters using generative adversarial networks. *Molecular Ecology Resources* 21:2689-2705. https://doi.org/10.1111/1755-0998.13386
44. Flagel L, Brandvain Y, Schrider DR (2019) The Unreasonable Effectiveness of Convolutional Neural Networks in Population Genetic Inference. *Molecular Biology and Evolution* 36:220-238. https://doi.org/10.1093/molbev/msy224
45. Adrion JR, Cole CB, Dukler N, et al. (2020) A community-maintained standard library of population genetic models. *eLife* 9:e54967. https://doi.org/10.7554/elife.54967
46. Hejase HA, Mo Z, Campagna L, et al. (2022) A Deep-Learning Approach for Inference of Selective Sweeps from the Ancestral Recombination Graph. *Molecular Biology and Evolution* 39:msab332. https://doi.org/10.1093/molbev/msab332
47. Korfmann K, Gaggiotti OE, Fumagalli M (2023) Deep Learning in Population Genetics. *Genome Biology and Evolution* 15:evad008. https://doi.org/10.1093/gbe/evad008
48. Huang X, Rymbekova A, Dolgova O, et al. (2024) Harnessing deep learning for population genetic inference. *Nature Reviews Genetics* 25:61-78. https://doi.org/10.1038/s41576-023-00636-3
49. Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152
50. Skoglund P, Mathieson I (2018) Ancient Genomics of Modern Humans: The First Decade. *Annual Review of Genomics and Human Genetics* 19:381-404. https://doi.org/10.1146/annurev-genom-083117-021749
51. Speidel L, Cassidy L, Davies RW, et al. (2021) Inferring Population Histories for Ancient Genomes Using Genome-Wide Genealogies. *Molecular Biology and Evolution* 38:3497-3511. https://doi.org/10.1093/molbev/msab174
52. Schiffels S, Haak W, Paajanen P, et al. (2016) Iron Age and Anglo-Saxon genomes from East England reveal British migration history. *Nature Communications* 7:10408. https://doi.org/10.1038/ncomms10408
53. Schraiber JG, Evans SN, Slatkin M (2016) Bayesian Inference of Natural Selection from Allele Frequency Time Series. *Genetics* 203:493-511. https://doi.org/10.1534/genetics.116.187278
54. Dehasque M, Ávila-Arcos MC, Díez-del-Molino D, et al. (2020) Inference of natural selection from ancient DNA. *Evolution Letters* 4:94-108. https://doi.org/10.1002/evl3.165
55. Eldon B, Birkner M, Blath J, et al. (2015) Can the Site-Frequency Spectrum Distinguish Exponential Population Growth from Multiple-Merger Coalescents? *Genetics* 199:841-856. https://doi.org/10.1534/genetics.114.173807
56. Freund F (2020) Cannings models, population size changes and multiple-merger coalescents. *Journal of Mathematical Biology* 80:1497-1521. https://doi.org/10.1007/s00285-020-01470-5
57. Matuszewski S, Hildebrandt ME, Achaz G, et al. (2018) Coalescent Processes with Skewed Offspring Distributions and Nonequilibrium Demography. *Genetics* 208:323-338. https://doi.org/10.1534/genetics.117.300499
58. Árnason E, Koskela J, Halldórsdóttir K, et al. (2023) Sweepstakes reproductive success via pervasive and recurrent selective sweeps. *eLife* 12:e80781. https://doi.org/10.7554/elife.80781
59. Tellier A, Lemaire C (2014) Coalescence 2.0: a multiple branching of recent theoretical developments and their applications. *Molecular Ecology* 23:2637-2652. https://doi.org/10.1111/mec.12755
60. Nordborg M (2000) Linkage Disequilibrium, Gene Trees and Selfing: An Ancestral Recombination Graph With Partial Self-Fertilization. *Genetics* 154:923-929. https://doi.org/10.1093/genetics/154.2.923
61. Hartfield M, Wright SI, Agrawal AF (2016) Coalescent Times and Patterns of Genetic Diversity in Species with Facultative Sex: Effects of Gene Conversion, Population Structure, and Heterogeneity. *Genetics* 202:297-312. https://doi.org/10.1534/genetics.115.178004
62. Schoen DJ, Schultz ST (2019) Somatic Mutation and Evolution in Plants. *Annual Review of Ecology, Evolution, and Systematics* 50:49-73. https://doi.org/10.1146/annurev-ecolsys-110218-024955
63. Johri P, Aquadro CF, Beaumont M, et al. (2022) Recommendations for improving statistical inference in population genomics. *PLOS Biology* 20:e3001669. https://doi.org/10.1371/journal.pbio.3001669
64. Schrider DR, Shanku AG, Kern AD (2016) Effects of Linked Selective Sweeps on Demographic Inference and Model Selection. *Genetics* 204:1207-1223. https://doi.org/10.1534/genetics.116.190223
65. Ewing GB, Jensen JD (2016) The consequences of not accounting for background selection in demographic inference. *Molecular Ecology* 25:135-141. https://doi.org/10.1111/mec.13390
66. Mazet O, Rodríguez W, Chikhi L (2015) Demographic inference using genetic data from a single individual: Separating population size variation from population structure. *Theoretical Population Biology* 104:46-58. https://doi.org/10.1016/j.tpb.2015.06.003
67. Rodríguez W, Mazet O, Grusea S, et al. (2018) The IICR and the non-stationary structured coalescent: towards demographic inference with arbitrary changes in population structure. *Heredity* 121:663-678. https://doi.org/10.1038/s41437-018-0148-0
68. Arredondo A, Mourato B, Nguyen K, et al. (2021) Inferring number of populations and changes in connectivity under the n-island model. *Heredity* 126:896-912. https://doi.org/10.1038/s41437-021-00426-9
69. Marchi N, Schlichta F, Excoffier L (2021) Demographic inference. *Current Biology* 31:R276-R279. https://doi.org/10.1016/j.cub.2021.01.053
70. Alonso-Blanco C, Andrade J, Becker C, et al. (2016) 1,135 Genomes Reveal the Global Pattern of Polymorphism in Arabidopsis thaliana. *Cell* 166:481-491. https://doi.org/10.1016/j.cell.2016.05.063
71. Wang L, Beissinger TM, Lorant A, et al. (2017) The interplay of demography and selection during maize domestication and expansion. *Genome Biology* 18:215. https://doi.org/10.1186/s13059-017-1346-4
72. Magris G, Jurman I, Fornasiero A, et al. (2021) The genomes of 204 Vitis vinifera accessions reveal the origin of European wine grapes. *Nature Communications* 12:7240. https://doi.org/10.1038/s41467-021-27487-y
73. Griffiths RC, Marjoram P (1996) Ancestral Inference from Samples of DNA Sequences with Recombination. *Journal of Computational Biology* 3:479-502. https://doi.org/10.1089/cmb.1996.3.479
74. Wiuf C, Hein J (1999) Recombination as a Point Process along Sequences. *Theoretical Population Biology* 55:248-259. https://doi.org/10.1006/tpbi.1998.1403
75. Marjoram P, Wall JD (2006) Fast "coalescent" simulation. *BMC Genetics* 7:16. https://doi.org/10.1186/1471-2156-7-16
76. Chen GK, Marjoram P, Wall JD (2009) Fast and flexible simulation of DNA sequence data. *Genome Research* 19:136-142. https://doi.org/10.1101/gr.083634.108
77. Nordborg M, Tavaré S (2002) Linkage disequilibrium: what history has to tell us. *Trends in Genetics* 18:83-90. https://doi.org/10.1016/S0168-9525(02)02557-X
78. Pybus OG, Rambaut A, Harvey PH (2000) An Integrated Framework for the Inference of Viral Population History From Reconstructed Genealogies. *Genetics* 155:1429-1437. https://doi.org/10.1093/genetics/155.3.1429
79. Drummond AJ, Rambaut A, Shapiro B, et al. (2005) Bayesian Coalescent Inference of Past Population Dynamics from Molecular Sequences. *Molecular Biology and Evolution* 22:1185-1192. https://doi.org/10.1093/molbev/msi103
80. Gutenkunst RN, Hernandez RD, Williamson SH, et al. (2009) Inferring the Joint Demographic History of Multiple Populations from Multidimensional SNP Frequency Data. *PLOS Genetics* 5:e1000695. https://doi.org/10.1371/journal.pgen.1000695
81. Excoffier L, Dupanloup I, Huerta-Sánchez E, et al. (2013) Robust Demographic Inference from Genomic and SNP Data. *PLOS Genetics* 9:e1003905. https://doi.org/10.1371/journal.pgen.1003905
82. Schiffels S, Wang K (2020) MSMC and MSMC2: The Multiple Sequentially Markovian Coalescent. *Methods in Molecular Biology* 2090:147-166. https://doi.org/10.1007/978-1-0716-0199-0_7
83. Palamara PF, Lencz T, Darvasi A, et al. (2012) Length Distributions of Identity by Descent Reveal Fine-Scale Demographic History. *The American Journal of Human Genetics* 91:809-822. https://doi.org/10.1016/j.ajhg.2012.08.030
84. Bhaskar A, Wang YXR, Song YS (2015) Efficient inference of population size histories and locus-specific mutation rates from large-sample genomic variation data. *Genome Research* 25:268-279. https://doi.org/10.1101/gr.178756.114
85. Notohara M (1990) The coalescent and the genealogical process in geographically structured population. *Journal of Mathematical Biology* 29:59-75. https://doi.org/10.1007/BF00173909
86. Nordborg M (1997) Structured Coalescent Processes on Different Time Scales. *Genetics* 146:1501-1514. https://doi.org/10.1093/genetics/146.4.1501
87. Wakeley J (1998) Segregating Sites in Wright's Island Model. *Theoretical Population Biology* 53:166-174. https://doi.org/10.1006/tpbi.1997.1355
88. Wilkinson-Herbots HM (1998) Genealogy and subpopulation differentiation under various models of population structure. *Journal of Mathematical Biology* 37:535-585. https://doi.org/10.1007/s002850050140
89. Pamilo P, Nei M (1988) Relationships between gene trees and species trees. *Molecular Biology and Evolution* 5:568-583. https://doi.org/10.1093/oxfordjournals.molbev.a040517
90. Maddison WP (1997) Gene Trees in Species Trees. *Systematic Biology* 46:523-536. https://doi.org/10.1093/sysbio/46.3.523
91. Degnan JH, Rosenberg NA (2009) Gene tree discordance, phylogenetic inference and the multispecies coalescent. *Trends in Ecology & Evolution* 24:332-340. https://doi.org/10.1016/j.tree.2009.01.009
92. Rannala B, Yang Z (2003) Bayes Estimation of Species Divergence Times and Ancestral Population Sizes Using DNA Sequences From Multiple Loci. *Genetics* 164:1645-1656. https://doi.org/10.1093/genetics/164.4.1645
93. Edwards SV (2009) Is a new and general theory of molecular systematics emerging? *Evolution* 63:1-19. https://doi.org/10.1111/j.1558-5646.2008.00549.x
94. Liu L, Yu L, Edwards SV (2010) A maximum pseudo-likelihood approach for estimating species trees under the coalescent model. *BMC Evolutionary Biology* 10:302. https://doi.org/10.1186/1471-2148-10-302
95. Mirarab S, Reaz R, Bayzid MS, et al. (2014) ASTRAL: genome-scale coalescent-based species tree estimation. *Bioinformatics* 30:i541-i548. https://doi.org/10.1093/bioinformatics/btu462
96. Zhang C, Rabiee M, Sayyari E, et al. (2018) ASTRAL-III: polynomial time species tree reconstruction from partially resolved gene trees. *BMC Bioinformatics* 19:153. https://doi.org/10.1186/s12859-018-2129-y
97. Kubatko LS, Degnan JH (2007) Inconsistency of Phylogenetic Estimates from Concatenated Data under Coalescence. *Systematic Biology* 56:17-24. https://doi.org/10.1080/10635150601146041
98. Sagitov S (1999) The general coalescent with asynchronous mergers of ancestral lines. *Journal of Applied Probability* 36:1116-1125. https://doi.org/10.1239/jap/1032374759
99. Schweinsberg J (2000) Coalescents with Simultaneous Multiple Collisions. *Electronic Journal of Probability* 5:1-50. https://doi.org/10.1214/EJP.v5-68
100. Durrett R, Schweinsberg J (2005) A coalescent model for the effect of advantageous mutations on the genealogy of a population. *Stochastic Processes and their Applications* 115:1628-1657. https://doi.org/10.1016/j.spa.2005.04.009
101. Birkner M, Blath J (2008) Computing likelihoods for coalescents with multiple collisions in the infinitely many sites model. *Journal of Mathematical Biology* 57:435-465. https://doi.org/10.1007/s00285-008-0170-6
102. Hedgecock D, Pudovkin AI (2011) Sweepstakes Reproductive Success in Highly Fecund Marine Fish and Shellfish: A Review and Commentary. *Bulletin of Marine Science* 87:971-1002. https://doi.org/10.5343/bms.2010.1051
103. Eldon B (2020) Evolutionary Genomics of High Fecundity. *Annual Review of Genetics* 54:213-236. https://doi.org/10.1146/annurev-genet-021920-095932
104. Árnason E, Halldórsdóttir K (2015) Nucleotide variation and balancing selection at the Ckma gene in Atlantic cod: analysis with multiple merger coalescent models. *PeerJ* 3:e786. https://doi.org/10.7717/peerj.786
105. Birkner M, Blath J, Eldon B (2013) Statistical Properties of the Site-Frequency Spectrum Associated with Λ-Coalescents. *Genetics* 195:1037-1053. https://doi.org/10.1534/genetics.113.156612
106. Fearnhead P, Donnelly P (2001) Estimating Recombination Rates From Population Genetic Data. *Genetics* 159:1299-1318. https://doi.org/10.1093/genetics/159.3.1299
107. McVean G, Awadalla P, Fearnhead P (2002) A Coalescent-Based Method for Detecting and Estimating Recombination From Gene Sequences. *Genetics* 160:1231-1241. https://doi.org/10.1093/genetics/160.3.1231
108. Li N, Stephens M (2003) Modeling Linkage Disequilibrium and Identifying Recombination Hotspots Using Single-Nucleotide Polymorphism Data. *Genetics* 165:2213-2233. https://doi.org/10.1093/genetics/165.4.2213
109. Rasmussen MD, Hubisz MJ, Gronau I, et al. (2014) Genome-Wide Inference of Ancestral Recombination Graphs. *PLOS Genetics* 10:e1004342. https://doi.org/10.1371/journal.pgen.1004342
110. Mirzaei S, Wu Y (2017) RENT+: an improved method for inferring local genealogical trees from haplotypes with recombination. *Bioinformatics* 33:1021-1030. https://doi.org/10.1093/bioinformatics/btw735
111. Wong Y, Ignatieva A, Koskela J, et al. (2024) A general and efficient representation of ancestral recombination graphs. *Genetics* 228:iyae100. https://doi.org/10.1093/genetics/iyae100
112. Tellier A, Laurent SJY, Lainer H, et al. (2011) Inference of seed bank parameters in two wild tomato species using ecological and genetic data. *Proceedings of the National Academy of Sciences* 108:17052-17057. https://doi.org/10.1073/pnas.1111266108
113. Strütt S, Sellinger T, Glémin S, et al. (2023) Joint inference of evolutionary transitions to self-fertilization and demographic history using whole-genome sequences. *eLife* 12:e82384. https://doi.org/10.7554/eLife.82384
114. Frost SDW, Volz EM (2010) Viral phylodynamics and the search for an ‘effective number of infections’. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:1879-1890. https://doi.org/10.1098/rstb.2010.0060
115. Menardo F, Gagneux S, Freund F (2021) Multiple Merger Genealogies in Outbreaks of Mycobacterium tuberculosis. *Molecular Biology and Evolution* 38:290-306. https://doi.org/10.1093/molbev/msaa179
116. Koskela J (2018) Multi-locus data distinguishes between population growth and multiple merger coalescents. *Statistical Applications in Genetics and Molecular Biology* 17:20170011. https://doi.org/10.1515/sagmb-2017-0011
117. Freund F, Kerdoncuff E, Matuszewski S, et al. (2023) Interpreting the pervasive observation of U-shaped Site Frequency Spectra. *PLOS Genetics* 19:e1010677. https://doi.org/10.1371/journal.pgen.1010677
118. Sackman AM, Harris RB, Jensen JD (2019) Inferring Demography and Selection in Organisms Characterized by Skewed Offspring Distributions. *Genetics* 211:1019-1028. https://doi.org/10.1534/genetics.118.301684
119. Korfmann K, Sellinger TPP, Freund F, et al. (2024) Simultaneous Inference of Past Demography and Selection from the Ancestral Recombination Graph under the Beta Coalescent. *Peer Community Journal* 4:e33. https://doi.org/10.24072/pcjournal.397
120. Mahmoudi A, Koskela J, Kelleher J, et al. (2022) Bayesian inference of ancestral recombination graphs. *PLOS Computational Biology* 18:e1009960. https://doi.org/10.1371/journal.pcbi.1009960
