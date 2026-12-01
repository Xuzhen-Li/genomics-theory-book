# Chapter 5. The coalescent

**Status: Verified (mathematical framework).** The coalescent is the large-population limit of the standard models of reproduction, and its predictions for neutral variation in a randomly mating population of constant size follow by derivation. It is the basis of most simulation and demographic inference. What is not settled is how often real species meet its assumptions: population structure, linked selection, skewed offspring numbers and clonal reproduction all change the genealogy, and a history inferred from a misspecified model can be precise and wrong.

Related notes in this repository: [coalescent](../../theories/coalescent/THEORY.md), [infinite-sites-watterson](../../theories/infinite-sites-watterson/THEORY.md), [tajima-1983-nucleon-genealogy](../../theories/tajima-1983-nucleon-genealogy/THEORY.md), [ewens-sampling-formula](../../theories/ewens-sampling-formula/THEORY.md), [tajima-d](../../theories/tajima-d/THEORY.md), [stepping-stone-model](../../theories/stepping-stone-model/THEORY.md).

## 5.1 Statement and history

### 5.1.1 Statement of the theory

The coalescent turns population genetics backwards in time. Instead of following allele frequencies forward, it follows the ancestry of a sample of n gene copies until they meet in a single common ancestor. In a population of 2N gene copies, each pair of lineages merges (coalesces) with probability about 1/(2N) per generation, so with k lineages the waiting time to the next merger is roughly exponential with rate k(k−1)/2 in units of 2N generations. Mutations are then placed on the branches of the tree.

Polymorphism data reflect a unique, non-repeatable evolutionary history, and the coalescent presents a coherent statistical framework for analysing genetic polymorphisms [8]. On a diffusion time scale, genealogical and line-of-descent processes simplify and unify classical selectively neutral models, including the multiallele single-locus Wright–Fisher model, the infinite-sites model and the infinite-alleles model [28]. Mutations placed on the resulting genealogy can be partitioned into those on external branches and those on internal branches, whose statistical properties depend differently on selective neutrality and provide a basis for testing whether mutations at a locus are neutral [30].

### 5.1.2 History and key papers

Earlier sampling theory set up the questions. Ewens derived the sampling distribution of allele counts at a selectively neutral locus and used it to test neutrality [1]. Watterson obtained the distribution of the number of segregating sites in a sample from a population with recurrent mutation and no recombination [2]. Kingman defined the coalescent as a stochastic process in 1982 [3] and later described how the ideas formed between 1974 and 1982 [4]. In 1983 Hudson studied an infinite-site model with crossing-over and derived the variance of the number of segregating sites with recombination [5], and Tajima developed a theory of the expected relationship among DNA sequences sampled under mutation and drift, including the number of nucleotide differences between them [6]. In 1984 Tavaré reviewed genealogical and line-of-descent processes, demonstrating the central role of genealogical Markov chains and diffusion time scale approximations in classical neutral models [28]. Tajima then compared the two estimates of variation, segregating sites and pairwise differences, to build a test of the neutral mutation hypothesis [7]. In 1993 Fu and Li classified mutations into external and internal branches of the genealogy and derived statistical tests of neutrality from their relationships to estimates of θ [30]. In 1994 Griffiths and Tavaré developed a coalescent sampling theory for deterministically varying population size, giving recursions and a Monte Carlo approximation for infinite-alleles, infinite-sites and finite-sites models, illustrated with mitochondrial control region data from a North American Indian tribe [29]. Rosenberg and Nordborg summarised the coalescent as a coherent statistical framework for polymorphism data [8].

## 5.2 What the theory predicts

### 5.2.1 Tree shape

For n = 10, the expected time to the most recent common ancestor is 2(1 − 1/n) = 1.8 units of 2N generations, and more than half of it is spent waiting for the last two lineages to merge (Figure 5.2a).

### 5.2.2 Variation

Under infinite sites, the expected number of segregating sites is θ times the sum of 1/i for i = 1 to n − 1, and the expected pairwise difference is θ [2, 6]. Tajima’s theory indicates that estimates of the average number of nucleotide differences and nucleon diversity have a large stochastic variance, so increasing sample size does not reduce that variance significantly [6].

### 5.2.3 Site frequency spectrum

The expected number of sites with i derived copies is proportional to 1/i (Figure 5.2b). Population growth adds singletons; decline or structure adds intermediate-frequency variants; Tajima’s D summarises the difference [7]. Under selective neutrality, the expected number of external mutations equals θ = 4Ne·μ regardless of sample size, and this number is likely to deviate from expectation under selection while internal mutations are less affected [30].

### 5.2.4 Recombination

Along a chromosome the genealogy changes at recombination breakpoints, so a genome carries many correlated local trees [5]. This is the basis of the sequentially Markovian approximation [9]. By banning coalescence between lineages with no overlapping ancestral material, the approximation yields a Markovian process along a sequence with properties very similar to the full coalescent with recombination [9].

### 5.2.5 Demography leaves a trace

Because the coalescence rate at time t is inversely proportional to population size at that time, the distribution of coalescence times in one genome carries information about past size [10].

## 5.3 Evidence for

### 5.3.1 It is a limit theorem

The coalescent is derived, not fitted: for large N, the genealogies of the Wright–Fisher and related models converge to it [3, 4]. Its predictions for segregating sites, pairwise differences and allele counts were obtained independently from forward theory [1, 2, 6].

### 5.3.2 Simulation

Hudson’s ms program generates samples under a Wright–Fisher neutral model with infinite sites, recombination, gene conversion, migration and changing population size, and became the reference for checking statistics [11]. Kelleher and colleagues made exact coalescent simulation practical for millions of samples and introduced a compact store for correlated trees along a genome [12]. Building on the succinct tree sequence data structure and the tskit library, msprime 1.0 implements ancestry and mutation simulations that are often many times faster and more memory efficient than specialised alternatives [34].

### 5.3.3 Inference from whole genomes

PSMC inferred human population sizes between about ten thousand and a million years ago from single diploid genomes [10]. MSMC used the first coalescence among several genomes to reach more recent times and to estimate population separation, and found that the separation of non-African ancestors from Yoruba ancestors began long before 50,000 years ago [13]. SMC++ analyses hundreds of unphased genomes [14]. A 2021 review noted that next-generation sequencing expanded available data from thousands to hundreds of thousands of SNPs in the 2000s to thousands of full genomes in the 2020s for reconstructing demographic history [69].

### 5.3.4 Genealogies at scale

Tree sequences can now be inferred for whole genomes: tsinfer handles four orders of magnitude more sequences than earlier exact methods [15], and Relate estimates genealogies, branch lengths and mutation ages for more than 10,000 sequences [16]. These methods are built on the coalescent and recover simulated histories, which is a strong internal check.

### 5.3.5 Practice in non-model species

Beichman and colleagues surveyed coalescent-based demographic inference for non-model organisms [17], and Mather and colleagues gave a practical guide to SMC methods [18].

## 5.4 Evidence against, and difficulties

### 5.4.1 Structure mimics size change

Mazet and colleagues showed that population structure alone can generate signals of population size change, and that a bottleneck inferred from an n-island model under a panmictic model can be precise and meaningless [19]. Chikhi and colleagues extended this with the inverse instantaneous coalescence rate (IICR), showing that the same sample from a structured population of constant size gives different apparent histories depending on where the two genes were sampled (Figure 5.1) [20]. Using a single diploid individual, maximum likelihood and model choice can distinguish instantaneous size change from a symmetric island model [66], and the non-stationary structured coalescent allows computation of the IICR under changing gene flow and deme sizes [67].

### 5.4.2 Skewed offspring numbers

When a few individuals contribute a large share of the next generation, the genealogy is described by a different limit process with multiple mergers. Eldon and Wakeley found five possible limit processes, only one of which corresponds to the usual model, and the others make very different predictions about diversity [21]. Mathematically, Pitman constructed Λ-coalescents with multiple collisions [31], and Möhle and Sagitov classified coalescent generators for haploid exchangeable population models, allowing simultaneous multiple mergers [32].

### 5.4.3 Linked selection

Background selection and biased gene conversion together affect as much as 95% of human variants; synonymous and non-transcribed sites are also affected, and using them for demographic inference can produce strong biases [22]. Chapter 8 treats linked selection. Simulations also show that linked selective sweeps can bias demographic parameter estimates, often severely, and can lead to incorrect model selection [64], and that failing to account for background selection can positively mislead approximate Bayesian demographic inference [65].

### 5.4.4 Approximations

The full coalescent with recombination is hard to use for likelihood inference; the SMC replaces it with a simpler model whose accuracy has to be checked [9]. Phasing switch errors can badly distort histories inferred from phased genomes [14].

### 5.4.5 Interpretation

SMC plots are easy to over-read; their time and size axes depend on the mutation rate and generation time, and their shape depends on sample choice [18].

## 5.5 Status and reasoning

### 5.5.1 Status label and its reasons

**Verified as a mathematical framework.** The coalescent is an exact consequence of the models it starts from and its neutral predictions are confirmed by simulation and by the agreement of independent statistics [3, 11, 12]. Its application to a given species is a different matter: whenever structure, linked selection, skewed reproduction or clonality are present, a history inferred under the standard model should be treated as a hypothesis, not a result [19, 20, 21, 22].

### 5.5.2 What would change the verdict

Because the coalescent is a limit theorem derived from explicit reproduction models, no empirical dataset can falsify the mathematics itself [3, 4]. What would change how the framework is applied—or move a specific species’ demographic inference from accepted to contested—is evidence that the standard assumptions fail in that system. Demonstrating that population structure accounts for an observed IICR trajectory [19, 20, 67], that background selection, biased gene conversion or linked selective sweeps distort the sites used for inference [22, 64, 65], or that high-fecundity sweepstakes reproduction fits a multiple-merger process such as the Durrett–Schweinsberg coalescent better than Kingman’s coalescent [21, 58] requires replacing the standard neutral baseline with a biologically relevant baseline model [63].

## 5.6 Plants, crops and grapevine

### 5.6.1 Selfing and structure

In *Arabidopsis thaliana* the first phase of the 1001 Genomes Project sequenced 80 strains from diverse habitats [23]; strong structure and selfing mean that the effective number of independent lineages is smaller than the number of plants sampled. A subsequent map of 1,135 natural inbred lines identified relict populations, primarily in the Iberian Peninsula, that mixed with a lineage spreading to northern latitudes from an unknown glacial refugium [70].

### 5.6.2 Domestication histories

In maize, the domestication bottleneck reduced the efficiency of purifying selection, while young alleles show stronger purifying selection because present-day populations are very large; recent demographic change can have effects that conflict with expectations based on long-term Ne alone [24]. High-depth resequencing of 31 maize landraces and four wild teosinte individuals (*Zea mays* ssp. *parviglumis*) further revealed declines in effective population size from a protracted domestication bottleneck and serial founder effects, alongside introgression from *Zea mays* ssp. *mexicana* in highland regions that likely reduced deleterious allele prevalence [71].

### 5.6.3 Grapevine

Zhou and colleagues inferred a long population decline in grapes before domestication and suggested it reflects low-intensity cultivation [25]. In 472 *Vitis* accessions Liang and colleagues inferred a recent expansion and contraction of effective size in domesticated grapevines and a distinct history for cultivars from the pan-Black Sea region [26]. Dong and colleagues dated two concurrent domestications to about 11,000 years ago in Western Asia and the Caucasus [27]. By contrast, an analysis of 204 *Vitis vinifera* genomes supported a single domestication event in Western Asia followed by pervasive introgressions from European wild populations [72], so these two analyses differ on the number of domestication events. All of these histories depend on a mutation rate and a generation time (Chapter 6), and the grapevine sample is structured and partly clonal, so declines and expansions in SMC plots should be checked against structured models before they are read as changes in size [19, 20].

### 5.6.4 Clonal propagation

A clone adds many mitotic generations without meiosis. The coalescent counts sexual generations; somatic generations add mutations without recombination, so a cultivar propagated for centuries is not one more generation in the population genealogy. In plants, somatic mutations are common and may accumulate and pass to gametes depending on intraorganismal selection, the number of cell divisions between zygote and gametes, and shoot apical meristem structure [62].

## 5.7 How to test it with public data

### 5.7.1 Data

The data are a public resequencing panel with population labels, such as the 1001 Genomes data [23] or published grapevine panels [26, 27].

### 5.7.2 Tools

The tools include msprime and ms for simulation [11, 12]; PSMC, MSMC and SMC++ for size history [10, 13, 14]; and tsinfer and Relate for genealogies [15, 16].

### 5.7.3 Analysis

The analysis proceeds in four steps: (1) Compute the site frequency spectrum, Watterson’s θ, π (see [Appendix B](appendix-b-methods-distances-gene-flow-frequency-spectrum.md), section B.3.1) and Tajima’s D in putatively neutral regions far from genes. (2) Run an SMC method on several individuals from different subpopulations. (3) Simulate the inferred history and an alternative structured model of constant size, and check whether both reproduce the observed SFS and IICR [20]. (4) Report the mutation rate and generation time used. Defining a biologically relevant baseline model that characterises non-adaptive processes is recommended before testing adaptive hypotheses [63]. The script [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py) simulates coalescent trees and spectra (Figure 5.2).

### 5.7.4 What would break the framework

Nothing in data can falsify the mathematics; what data can show is that a given species departs from its assumptions, for example a spectrum that no single-population history fits.

## 5.8 Recent discoveries, 2015–2026

### 5.8.1 Tree sequences and ancestral recombination graphs, including biobank-scale inference

Reviews in 2024 and 2025 describe recent progress in reconstructing and simulating ancestral recombination graphs (ARGs) [38] and the use of ARGs in population genetics [39]. Ralph and colleagues defined a general duality between sequence statistics and genealogical trees using the succinct tree sequence encoding, computing statistics by site, branch or node several orders of magnitude faster and with less memory than optimised matrix-based methods [40]. Wohns and colleagues introduced nonparametric methods to infer a unified genealogy of modern and ancient humans, using ancient samples to constrain and date relationships and introducing a nonparametric estimator of ancestor geographical locations [33].

Scaling to biobank genotyping arrays, Zhang and colleagues developed ARG-Needle and inferred genome-wide genealogies for 337,464 UK Biobank individuals [35]. Across seven complex traits, genealogy-based association detected more rare and ultra-rare signals (N = 134, frequency range 0.0007–0.1%) than genotype imputation using about 65,000 sequenced haplotypes (N = 64), and in 138,039 exome sequencing samples those associations tagged underlying sequencing variants (average r = 0.72) enriched 4.8× for loss-of-function variation [35].

Benchmarking pairwise coalescence times under neutral coalescent simulations, Brandt and colleagues found that inferred coalescence times at each locus were most accurate in ARGweaver and often more accurate in Relate than in tsinfer+tsdate; all three methods tended to overestimate small coalescence times and underestimate large ones, and the ARGweaver posterior was closer to the expected posterior than Relate’s, at a substantial cost in scalability [37]. To address uncertainty at moderate scale, Deng and colleagues introduced SINGER, accelerating posterior ARG sampling by two orders of magnitude for hundreds of whole-genome sequences and improving robustness to model misspecification [36].

### 5.8.2 Deep learning for population genetic inference, including demographic history

Reviews in 2018, 2023 and 2024 describe supervised machine learning, and deep learning in particular, as an approach to population genetic inference [41, 47, 48]. Flagel and colleagues represented DNA sequence alignments as images and applied convolutional neural networks (CNNs) to infer demographic events, recombination maps and recent adaptation, finding that CNNs frequently matched or exceeded the accuracy of existing methods even where no likelihood approach existed [44].

For demographic history specifically, Sanchez and colleagues designed permutation-invariant artificial neural networks taking SNPs from a single population to infer past effective population size history without handcrafted summary statistics [42]. Their approach compared fairly well with an Approximate Bayesian Computation (ABC) approach based on handcrafted features, improved performance when combined with ABC, and was applied to reconstruct effective population size histories of cattle breeds [42]. Wang and colleagues introduced pg-gan, a generative adversarial network that learns to generate realistic synthetic data, recovering parameters in a simulated isolation-with-migration model and recapitulating features of 1000 Genomes Project human data [43]. Deep learning has also been coupled directly to ARGs: Hejase and colleagues built SIA on a Long Short-Term Memory recurrent neural network to infer selection coefficients, allele frequency trajectories and selection onset times, recapitulating selection at LCT and detecting novel signals in European (CEU) samples at MC1R and ABCC11 [46].

Adrion and colleagues created stdpopsim, a community-maintained library of published population genetic simulation models, and gave examples of using it to compare demographic inference methods systematically [45]. A 2023 review noted that applications of deep learning to empirical data sets mostly replicate previous findings of demography reconstruction and signals of natural selection in model organisms [47]; that review and a 2024 review both discuss interpretability and robustness, and the 2024 review also efficiency, as areas for further work [47, 48].

### 5.8.3 Ancient genomes as time-stamped samples in population-history and selection inference

Ancient DNA allows allele frequencies in ancestral populations to be ascertained directly [53] and anchors genealogies in directly observed historical genetic variation [51]. In 2015, Mathieson and colleagues analysed 230 West Eurasians dated between 6500 and 300 BC, showing that Anatolian Neolithic farmers were the source of Europe’s first farmers, identifying admixture into the Samara steppe from at least two external sources, and detecting selection at loci associated with diet, pigmentation, immunity and two episodes on height [49]. A 2018 review by Skoglund and Mathieson noted that prehistoric human genomes refined the timing and structure of the out-of-Africa expansion and agricultural expansions in Africa, Europe and Oceania, while leaving much unknown about Asia and Africa [50].

Schiffels and colleagues sequenced 10 individuals from the late Iron Age to the middle Anglo-Saxon period near Cambridge and, by analysing shared rare variants with hundreds of modern samples, estimated that on average the contemporary East English population derives 38% of its ancestry from Anglo-Saxon migrations; they also introduced rarecoal, which infers population history and fine-scale ancestry from rare variants [52]. Speidel and colleagues introduced Colate to infer coalescence rates from low-coverage ancient genomes without phasing or imputation, alongside an extension of Relate for deeply sequenced ancient genomes [51]. Applied to 278 present-day and 430 ancient samples (>0.5× mean coverage), their approach identified directional gene flow between early farmers and European hunter-gatherers and localised an elevated TCC/TTC mutation rate signal to the Late Glacial Period (about 10,000–15,000 years ago), strongest in Neolithic farmers [51]. For allele frequency time series, Schraiber and colleagues developed a Bayesian path-augmentation method and found in horse coat colour data that ignoring demographic history can significantly bias selection inference [53]. Dehasque and colleagues noted that paleogenomic data can suffer from postmortem damage, fragmentation, low coverage and typically low sample size [54].

## 5.9 Common mistakes

- Reading a PSMC curve as census size, or as size of one population when the samples come from a structured species.
- Using genic or low-recombination regions for demographic inference without considering linked selection.
- Changing the mutation rate or generation time between studies and then comparing dates.
- Treating a negative Tajima’s D as proof of expansion; selection and sampling also produce it.
- Ignoring background selection or linked selective sweeps when fitting demographic models, which can bias parameter estimates and demographic model selection [64, 65].
- Inferring reproductive skew without accounting for nonequilibrium demography, which can seriously bias the inferred coalescent model [57].

## 5.10 Open questions

### 5.10.1 How much of the apparent bottleneck in crop demographic histories reflects structure and selection rather than size?

Population structure alone can generate IICR trajectories that resemble bottlenecks under panmictic models [19, 20], while linked selective sweeps, background selection and biased gene conversion can severely bias demographic parameter estimates and model choice [22, 64, 65]. In domesticated maize, the domestication bottleneck led to a decline in the efficiency of purifying selection [24], and introgression from wild teosinte (*Zea mays* ssp. *mexicana*) is likely to have reduced the prevalence of deleterious alleles [71]. New frameworks—including the Non-Stationary Structured Coalescent and piecewise stationary n-island IICR fitting—now allow changes in connectivity and deme sizes to be modelled explicitly [67, 68]. Settling this question will require jointly fitting structured coalescent models and linked-selection baselines to resequencing panels of crops and their wild relatives [63, 67] [需补引: empirical studies applying non-stationary structured coalescent or joint structure-selection inference directly to crop domestication bottlenecks].

### 5.10.2 Which coalescent model fits species with high fecundity and skewed reproduction, including many trees and marine organisms?

When a few individuals produce a large fraction of the next generation, genealogies converge to multiple-merger coalescents (such as Λ- and Ξ-coalescents) rather than Kingman’s coalescent [21, 31, 32, 59]. A 2023 study stated that it still needs to be determined whether highly fecund organisms reproduce through sweepstakes and, if they do, the relative roles of neutral and selective sweepstakes [58]. Studies of individual species report different outcomes: Pacific oyster data suggested rare events in which about 8% of the population is replaced by one individual’s offspring [21]; Japanese sardine data indicated high reproductive variance with few signs of recent expansion [57]; and Atlantic cod genomic data were better explained by the Durrett–Schweinsberg selective sweepstakes coalescent than by Kingman or Xi-Beta models [58]. Settling this question requires whole-genome comparisons across diverse marine organisms and forest trees that explicitly test neutral and selective multiple-merger models [58, 59] [需补引: empirical multiple-merger coalescent tests in forest trees].

### 5.10.3 How should somatic generations in clonal crops be added to the genealogy?

Somatic mutations are common in plants and may accumulate and pass to gametes, shaped by intraorganismal selection, the number of cell divisions separating the zygote from gametes, and shoot apical meristem structure and branching [62]. However, the total rate of somatic mutation, the distribution of selective effects within the plant body, and the degree to which the germline is sheltered from somatic mutations remain poorly understood [62]. In domesticated grapes, genomic data show more deleterious mutations in heterozygous states than in wild ancestors, due in part to clonal propagation sheltering recessive alleles [25]. Settling this question requires empirical estimates of somatic mutation rates and fitness effects across cell lineages and whole plants—including within-canopy mutation coalescent studies—and incorporating somatic mutation into theoretical models of plant evolutionary genetics [62].

### 5.10.4 How should multiple-merger genealogies be handled in routine inference?

Both population growth and multiple mergers produce an excess of singletons, and failing to account for demography can seriously bias inferred multiple-merger models [55, 57]. Although time-changed Λ-coalescents have been constructed as limits of Cannings models with arbitrary time changes [56], a 2014 review noted that most statistical tests were developed under Kingman’s coalescent [59]. Several approaches have been proposed: approximate likelihood, minimum-distance statistics and ABC using the normalised site-frequency spectrum can distinguish exponential or algebraic growth from multiple-merger coalescents when segregating sites are sufficiently numerous [55], and an approximate-likelihood framework under a time-inhomogeneous psi-coalescent jointly estimates coalescent and growth parameters from whole-genome data [57]. Settling this question requires scalable inference tools that jointly estimate multiple-merger parameters, demography and selection across whole genomes [57, 58] [需补引: general-purpose ARG or tree-sequence inference tools supporting multiple-merger coalescents].

### 5.10.5 How can genealogies be built for clonal and partly selfing organisms?

Partial self-fertilisation can be incorporated into neutral ancestral recombination graphs by rescaling parameters, predicting more extensive linkage disequilibrium than under random mating [60]. By contrast, in diploid organisms with facultative sex, little has been known beyond simple cases; when sex is rare, gene conversion becomes a significant force reducing within-individual diversity and can reduce or entirely reverse expected genomic signatures of infrequent sex [61]. Analytical two-sample coalescent times and a multisample coalescent algorithm now accommodate facultative sex, gene conversion, selfing, population subdivision and heterogeneity in rates of sex [61]. Settling this question requires genealogy-reconstruction methods that jointly incorporate partial selfing, facultative sex, gene conversion and somatic mutation [60, 61, 62] [需补引: ARG inference methods explicitly incorporating facultative sex and gene conversion].

## Figures

![Figure 5.1](../figures/ch05/published/chikhi2018_fig1.jpg)

**Figure 5.1.** Inferred population size changes (IICR) for one- and two-dimensional stepping-stone models of constant size. In a and b the two genes were sampled in the same deme; in c and d in different demes. a, c: one-dimensional model; b, d: two-dimensional model. For comparison, each panel shows a comparable n-island model (simulated and theoretical IICR). Reproduced unchanged from Chikhi L, Rodríguez W, Grusea S, et al. (2018) The IICR (inverse instantaneous coalescence rate) as a summary of genomic diversity: insights into demographic inference and model choice. *Heredity* 120:13–24, Figure 1. https://doi.org/10.1038/s41437-017-0005-6. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 5.2](../figures/ch05/fig05_2_coalescent_times_sfs_sim.png)

**Figure 5.2.** (a) Time to the most recent common ancestor for n = 10 in 20,000 simulated coalescent trees; dashed line, the expectation 2(1 − 1/n). (b) Share of segregating sites by derived allele count, constant size versus a tenfold larger population in the recent 0.5 units of 2N generations; points, the neutral expectation proportional to 1/i. Simulation; made with [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py).

![Figure 5.3](../figures/ch05/fig05_3_coalescent_assumptions_schematic.png)

**Figure 5.3.** Assumptions of the standard coalescent and what is seen when each fails. Schematic; made with [`scripts/ch05_coalescent_figures.py`](../scripts/ch05_coalescent_figures.py).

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
