# Chapter 13. Fisher’s fundamental theorem and geometric model

**Status: Fundamental theorem Verified (as an exact statement about the change due to selection); geometric model Partly verified.** Read as Price and Ewens read it, the fundamental theorem is a mathematical result: the part of the change in mean fitness caused by natural selection equals the additive genetic variance in fitness. Field estimates of that variance in plants and animals now show that it is often well above zero. The geometric model correctly predicts that most mutations are harmful, that the chance of benefit falls with mutation size, and that beneficial effects are often near exponential when a population is close to its optimum; its prediction of a strong cost of complexity, and its use as a general model of epistasis, have only partial support.

Related notes in this repository: [fisher-geometric-model](../../theories/fisher-geometric-model/THEORY.md), [orr-exponential-factors](../../theories/orr-exponential-factors/THEORY.md), [price-equation](../../theories/price-equation/THEORY.md), [rockman-qtn-versus-polygenes](../../theories/rockman-qtn-versus-polygenes/THEORY.md), [berg-coop-polygenic-adaptation](../../theories/berg-coop-polygenic-adaptation/THEORY.md), [infinitesimal-polygenic](../../theories/infinitesimal-polygenic/THEORY.md), [haldane-cost-of-selection](../../theories/haldane-cost-of-selection/THEORY.md), [fisher-fundamental-theorem](../../theories/fisher-fundamental-theorem/THEORY.md).

## 13.1 Statement and history

### 13.1.1 Statement of the theory

In *The Genetical Theory of Natural Selection* (1930) R. A. Fisher stated two ideas that shaped the genetics of adaptation. The first is the fundamental theorem of natural selection, in his words: “The rate of increase in fitness of any organism at any time is equal to its genetic variance in fitness at that time.” Price, followed by Ewens, made clear that Fisher meant a partial change: the change in mean fitness obtained by replacing genotypic fitnesses with their additive genetic values and keeping these fixed while gene frequencies change [1, 2]. Fisher attributed the rest of the change to a deterioration of the “environment”. Read this way, the theorem holds without restrictive assumptions about the mating system, the fitness values or the number of loci, but it describes only that partial change [2]. In one generation, that partial change in mean absolute fitness due to selection is VA(W)/W̄, where VA(W) is the additive genetic variance in absolute fitness and W̄ is mean absolute fitness [1]; total mean fitness need not rise overall because the environment, dominance and epistasis also change [4, 5].

The second idea is a geometric model of adaptation. An organism is a point in a space of n independent traits, with a single optimum; a mutation is a random step of size r. Fisher showed that a very small step has almost a 50% chance of improving fitness, but that the chance falls quickly as r grows relative to the distance to the optimum and as n grows (Figure 13.2). He concluded that adaptation uses mutations of very small effect. For a phenotype at distance d from the optimum, Fisher’s large-n approximation gives the probability that a random mutation is beneficial as 1 − Φ(x), where x = r√n/(2d) and Φ is the cumulative distribution function of the standard normal distribution; for n = 2 the approximation is poor and no mutation larger than 2d can be beneficial (Figure 13.2).

### 13.1.2 History and key papers

For decades it was unclear how Fisher derived it or what he meant, because mean fitness obviously does not always rise [1]. In 1989, Ewens put forward an interpretation under which the theorem is mathematically correct despite multi-locus cases in which mean fitness can decrease, while arguing that it has less biological value than Fisher claimed [41]. Frank and Slatkin argued that the textbook reading, mean fitness always increases, is not what Fisher meant, and that the misunderstanding comes partly from the contrast between Fisher’s and Wright’s views of evolution [3]. Frank derived the theorem from the Price equation and showed how it relates to Robertson’s covariance theorem, the Lande–Arnold regression analysis of selection and Hamilton’s rule [4]. Queller later suggested that the Price equation is the most fundamental theorem of evolution because it can derive Fisher’s fundamental theorem along with Fisher’s average-excess equation, Robertson’s secondary theorem of natural selection and the breeder’s equation [38]. Grafen put the theorem back into Fisher’s model of total fitness, with terms for the deterioration of the environment and for density dependence, and showed that it deals only with directional selection on the underlying traits, with further terms for stabilizing selection and new mutational variance [5]. In 2015, Grafen had earlier derived the theorem using a non-genetic definition of reproductive value and individual contributions to demographic population size [37].

Most small beneficial mutations are, however, lost by drift [6], so the steps that fix are larger than Fisher expected. Orr followed a population through a whole adaptive walk to the optimum and found that the effects of the substitutions fall off roughly exponentially, a few of large effect and many of small effect, and that this result is insensitive to the fitness function and the distribution of mutation effects [7, 8]. Orr also calculated the rate of adaptation and found that complex organisms, with more independent traits, adapt much more slowly when mutations have the same size, at least as fast as 1/n, a cost of complexity larger than Fisher had suggested [9].

## 13.2 What the theory predicts

### 13.2.1 The rate of adaptation is set by the additive variance in fitness

The change in mean absolute fitness due to selection in one generation is VA(W)/W̄, where VA(W) is the additive genetic variance in absolute fitness [1, 10]. Mean fitness need not rise overall, because the environment, dominance and epistasis also change [4, 5].

### 13.2.2 Most mutations are harmful, and large ones are rarely beneficial

In the geometric model the chance that a random mutation is beneficial is about 1 − Φ(x), with x = r√n/(2d) for a population at distance d from the optimum (Figure 13.2). In a 2014 review, Bataillon and Bailey noted that phenotypic fitness landscape models predict the distribution of fitness effects of all mutations from the initial level of adaptation and the strength of stabilising selection [65].

### 13.2.3 Fixed effects are roughly exponential

During an adaptive walk to a fixed optimum, the factors fixed have a roughly exponential distribution of phenotypic effect [7]. In 2006, Orr showed that rare beneficial mutations in the model are asymptotically exponential [48]; under stabilising selection near an optimum, Martin and Lenormand derived beta distributions for beneficial and fixed effects, recovering the exponential as a subcase [49].

### 13.2.4 Complexity costs

The rate of adaptation falls with the number of independent traits n [9].

### 13.2.5 Epistasis follows from geometry

Because fitness is a curved function of phenotype, mutations that are beneficial alone can be less beneficial, or harmful, together; the sign of epistasis depends on how far the population is from the optimum [11]. In a 2009 phenotypic model, Gros and colleagues showed that either positive or negative epistasis could be selected for, depending on organismal complexity and the balance between selection efficiency and drift [50].

### 13.2.6 Hybrid fitness

The same landscape predicts heterosis in crosses of inbred lines, breakdown in later generations and Haldane’s rule [12, 13].

## 13.3 Evidence for

### 13.3.1 The theorem as mathematics

Price, Ewens, Lessard, Frank and Grafen give derivations under very general conditions; there is no dispute about the result once the partial change is defined [1, 2, 4, 5].

### 13.3.2 Additive variance in fitness is real and often large

In the partridge pea *Chamaecrista fasciculata*, Sheth and colleagues found substantial VA(W) for ongoing adaptation at the home site and at a site outside the range, with genotype-by-environment interaction [14]. In three pedigreed populations of the same plant studied over three years in the wild, Kulbaba and colleagues found significant VA(W) in all populations and years, predicting a rise in mean fitness of 0.83 to 6.12 seeds per individual and, in two cases, rescue of declining populations [15]. In 19 long-term studies of wild birds and mammals, Bonnet and colleagues found that additive variance in relative fitness is often substantial and on average twice the earlier estimates [16]. Older compilations put the gain in mean fitness from selection at 0.1–30% per generation, typically 1–10% [17], and recent estimates from additive variance in fitness are nearly always below 20% and usually below 10% [18].

### 13.3.3 Beneficial mutations behave as the geometric model expects in microbes

In 60 populations of *Escherichia coli* compensating for an antibiotic-resistance cost, beneficial mutations arose at about 10⁻⁵ per genome per generation and their average effect depended on the distance to the optimum, as the model predicts [19]. In *Pseudomonas aeruginosa*, beneficial rifampicin-resistance mutations were exponentially distributed when the wild type was moderately or highly fit [20]. Fixed beneficial mutations had a distribution with a positive mode, because drift and clonal interference remove most small ones [6]. Beneficial effects among 665 single-step *Pseudomonas fluorescens* mutations were indistinguishable from an exponential across environments [62]. With minimised lineage competition in *E. coli*, beneficial mutations arose at order 10⁻⁵ per genome per generation with a 1% mean selective advantage [64].

### 13.3.4 Few traits in practice

With arbitrary interactions among traits, the distribution of mutation effects looks like that of a model with far fewer independent traits; across species with different gene numbers, mutations tend to be more deleterious, less variable and less skewed in more complex organisms, as predicted, but the differences are limited [21]. Tenaillon summarised the qualitative and quantitative support from experimental evolution [22]. Using a model linking equilibrium drift load to phenotypic complexity, Tenaillon and colleagues compared bacteriophage X174 and vesicular stomatitis virus from viral evolution experiments [55].

### 13.3.5 Hybrids

A geometric landscape for hybrid genotypes fitted genomic data from *Mytilus* mussels and published data from *Zea*, *Populus*, *Senecio*, *Mus*, *Teleogryllus* and *Drosophila*, including heterosis in crosses of inbred maize, using landscapes like those in Figure 13.1 [13].

## 13.4 Evidence against, and difficulties

### 13.4.1 The theorem is easy to misread

It does not say that mean fitness always increases; the change it describes cannot be observed directly, because the “environment” term includes the effects of the population on itself [3, 5]. Okasha argued that whether the theorem has real biological significance remains unresolved and depends on accepting Fisher’s non-standard notion of environmental change [39].

### 13.4.2 Measuring VA(W) is hard

Shaw and Shaw argued that the expectation that VA(W) is negligible, together with severe statistical problems in estimating it, explains why there are so few estimates [10]. Bonnet and colleagues noted that most available estimates rely on Gaussian assumptions inappropriate for fitness data, and used simulations to confirm a log-normal analogue in which between-generation change in mean relative fitness exceeds the latent additive variance [43].

### 13.4.3 The cost of complexity is not clearly seen

Welch and Waxman found that modular pleiotropy reduces Orr’s cost only a little, but there is little evidence for or against such a cost in nature [23]. Martin and Lenormand found only limited differences in mutation effects across species of very different complexity [21]. In mice, most skeletal QTLs affected few traits while per-trait effect size increased with pleiotropy, suggesting no cost of complexity [57].

### 13.4.4 Not all distributions are exponential

When the wild type was far from the optimum, beneficial mutations in *P. aeruginosa* were biased towards large effects, explained by the biochemistry of rifampicin binding rather than by population genetic theory [20]. In two viruses, Rokyta and colleagues rejected an exponential tail in favour of a right-truncated distribution with an upper bound, finding beneficial fitness effects consistent with a uniform distribution [63].

### 13.4.5 Epistasis depends on details

Empirical fitness landscapes show that epistasis is common but depends on the fitness measure, the mutations chosen and the environment [24]. Near the optimum the geometric model itself produces rough landscapes with sign epistasis, so it fits many patterns and can be hard to falsify [11]. Moreover, empirical variance-component studies across traits and species indicate that additive variance typically accounts for over half, and often close to 100%, of total genetic variance, even when gene-level interactions exist [46].

### 13.4.6 Moving optima

When the environment changes, the distribution of fixed effects depends on the rate of change relative to the adaptive potential of the population, not only on the landscape [25]. Extending Fisher’s model to multiple environmental peaks, Martin and Lenormand showed that substitution and adaptation rates in a two-habitat metapopulation with high migration depend critically on the geometry of the phenotype–fitness landscape [52].

### 13.4.7 Large or small effects?

Many identified causal variants have large effects, and about 22% of 331 identified changes are cis-regulatory [26]; Rockman argued that these discoverable alleles are not representative and that evolution often works through many small-effect variants [27]. In sexual *Drosophila* selected for over 600 generations, adaptation was not associated with classic sweeps of new advantageous mutations [28].

## 13.5 Status and reasoning

### 13.5.1 Status label and its reasons

**Fundamental theorem: verified as an exact result; geometric model: partly verified.** The theorem, correctly stated as the partial change due to selection, is a proven identity [1, 2, 5], and its key quantity, VA(W), is measurable and often well above zero in plants and animals [15, 16]. The geometric model is a useful approximation: its predictions on the fraction of beneficial mutations, their distribution near the optimum and hybrid fitness are supported in microbes and crosses [13, 19, 20], while the cost of complexity and the exponential distribution of fixed factors are only partly supported [20, 21, 23].

### 13.5.2 What would change the verdict

For the fundamental theorem, nothing empirical would overturn its Verified grade as a mathematical identity, because any failure would mean the partial change was measured wrongly. Shaw and Shaw argued that severe statistical problems in estimating VA(W) explain why there are so few estimates [10]; the “environment” term includes the effects of the population on itself [3, 5]. Its practical standing could weaken if the statistical barriers persist. Frank noted that criticism of Price-equation applications concerns dropping the second evolutionary component, not the equivalence [36]. For the geometric model, falsification rests on beneficial mutation rates and effects not changing with distance to the optimum or showing no relation to pleiotropy; the cost of complexity is not clearly seen [21, 23], and it fits many patterns and can be hard to falsify [11]. Clearer evidence could shift its Partly verified grade.

## 13.6 Plants, crops and grapevine

### 13.6.1 Wild plants

The best direct estimates of VA(W) in plants come from *Chamaecrista fasciculata*, where significant additive variance for lifetime fitness was found across populations, years and sites [14, 15]. In 517 *Arabidopsis thaliana* lines grown with different rainfall in Spain and Germany, selection was strongest at the hot and dry site, where 63% of lines died and selection changed the frequency of about 5% of genome-wide variants [29].

### 13.6.2 Maize domestication

The teosinte branched1 (tb1) locus is a large-effect QTL for apical dominance; the maize allele is expressed at twice the level of the teosinte allele [30], and a Hopscotch transposon insertion that acts as an enhancer predates domestication by at least 10,000 years, so selection used standing variation [31]. Large-effect loci such as tb1 fit the first steps of an adaptive walk; across 18 domestication traits, landraces have lower heritabilities than teosinte and a larger loss of additive than of dominance variance [32].

### 13.6.3 Heterosis

Simon and colleagues showed that a geometric model explains heterosis in published yield data from crosses of inbred maize lines [13].

### 13.6.4 Grapevine and clonal perennials

The theorem applies to sexual generations. A clonally propagated grapevine cultivar has no generation-to-generation response, so in grapes selection acts mainly at the rare seedling generations, among crosses of a few elite cultivars that form a dense pedigree network [33]. Cultivated grapes carry more deleterious mutations in the heterozygous state than wild grapes, in part because clonal propagation shelters recessive mutations [34]. One reading in geometric terms is that a successful heterozygous cultivar sits close to the optimum while its selfed or seedling offspring fall further away.

## 13.7 How to test it with public data

### 13.7.1 Data

Suitable datasets include pedigreed field studies with lifetime fitness (seed set and survival), such as published *Chamaecrista* data [15], genome-wide selection experiments such as the *Arabidopsis* rainfall experiment [29], and fitness measurements of single and double mutants from microbial experimental evolution [19, 24].

### 13.7.2 Tools

Useful tools include Aster models or animal models (MCMCglmm, ASReml, brms) for VA(W) [10, 16], polyDFE or similar tools for distributions of fitness effects, and simple simulations of the geometric model.

### 13.7.3 Analysis

(1) Estimate VA(W) and W̄ and predict the change in mean fitness VA(W)/W̄ [10]. (2) Fit the geometric model to single-mutant and double-mutant fitness to estimate n and the distance to the optimum [11, 22]. (3) Compare the effect sizes of fixed substitutions in adapting lines with an exponential distribution [7]. The script [`scripts/ch13_fisher_geometric_figures.py`](../scripts/ch13_fisher_geometric_figures.py) compares Fisher’s formula with simulated mutations (Figure 13.2).

### 13.7.4 What would break the theory

For the theorem, nothing empirical: it is an identity, and a failure would mean the partial change was measured wrongly. For the geometric model, falsification would come from beneficial mutation rates and effects that do not change with distance to the optimum, or no relation between pleiotropy and the effects of mutations.

## 13.8 Recent discoveries, 2015–2026

### 13.8.1 Effect-size distributions in saturated GWAS and the geometric model

In 1998, Orr showed that during an adaptive walk to a fixed optimum in Fisher’s geometric model, fixed substitutions have a roughly exponential phenotypic effect distribution [7]. In a human height genome-wide association study (GWAS) of 5.4 million individuals of diverse ancestries, Yengo and colleagues found that 12,111 independent single-nucleotide polymorphisms (SNPs) accounted for nearly all common SNP-based heritability, clustered in 7,209 segments covering about 21% of the genome [78]. Out of sample, those 12,111 SNPs explained 40% of phenotypic variance in European-ancestry populations (45% for all HapMap 3 SNPs) but about 10–20% (14–24% for HapMap 3) in other ancestries, where mapping remains unsaturated [78]. From whole-genome sequences of 25,465 unrelated European-ancestry individuals, Wainschtein and colleagues estimated heritability at 0.68 (standard error 0.10) for height and 0.30 (standard error 0.10) for body mass index, enriched among low-frequency, low-linkage-disequilibrium, especially protein-altering variants, consistent with negative selection [79]. Across 28 human complex traits in the UK Biobank (N = 126,752), Zeng and colleagues detected significant (P < 0.05/28) selection signatures in 23 traits, with effect-size and allele-frequency relations consistent with negative selection [80]. Across 33 traits (average N = 361k), O’Connor and colleagues found heritability spread ∼4× more evenly among common than low-frequency SNPs and proposed that negative selection purges large-effect mutations in critical regions, flattening common-variant associations [81]. Separately, Boyle and colleagues proposed an “omnigenic” model in which interconnected regulatory networks allow genes outside core pathways to explain most heritability [84]. Simons and colleagues modelled a trait’s genetic architecture under multidimensional stabilising selection, reporting that its predicted single-parameter GWAS-variance distribution fitted height and body mass index data well [82], while Hayward and Sella modelled polygenic adaptation after an optimum shift as rapid small frequency shifts followed by longer stabilising selection [86]. If negative and stabilising selection shape these architectures, as the studies above suggest, comparing them with the exponential fixed-effect prediction of Fisher’s geometric model could help clarify when adaptation uses polygenic shifts rather than fixed steps.

### 13.8.2 Long-term experimental evolution of adaptation

In 2013, Wiser and colleagues showed that after 50,000 generations over 20 years in a constant environment, fitness gains in *Escherichia coli* populations from the Long-Term Evolution Experiment showed no sign of levelling off, instead following a power-law trajectory dependent on epistasis and clonal interference [68]. Analysing 264 complete genomes from those 12 *E. coli* populations over 50,000 generations, Tenaillon and colleagues found that populations retaining the ancestral mutation rate supported a model where most fixed mutations were beneficial, the beneficial fraction declined as fitness rose, and neutral mutations accumulated steadily [77]. Metagenomic sequencing at 500-generation intervals through 60,000 generations in the 12 populations led Good and colleagues to report continuous competition among beneficial variants, spontaneous quasi-stable coexistence in most populations, and changing targets of selection as epistasis and historical contingency altered selection on different genes [69]. Re-analysing microbial evolution datasets across viruses, bacteria and yeast, Couce and Tenaillon found a consistent inverse relation between adaptability and initial fitness [71]. In *E. coli* populations started along a single trajectory, Wünsche and colleagues found that declining adaptability was best explained by smaller beneficial effect sizes under negative interactions having a greater influence on the effect than on the identity of available mutations [72]. In budding yeast, however, Bakerlee and colleagues constructed all combinations of 10 missense mutations across six environments, and showed that global fitness-correlated trends emerged from specific idiosyncratic interactions [76]. Across 205 *Saccharomyces cerevisiae* populations (124 haploid and 81 diploid) evolved for about 10,000 generations in three environments, Johnson and colleagues also found repeatable declining adaptability and historical contingency, but, unlike in *E. coli*, neither long-term coexistence nor highly elevated mutation rates [73]. Assaying hundreds of adaptive yeast mutants across subtle environmental shifts, Kinsler and colleagues suggested that adaptive mutations are locally modular near their evolution condition yet globally pleiotropic in distant environments [75].

## 13.9 Common mistakes

- Saying that the theorem proves that mean fitness always increases [3].
- Treating additive variance in a trait as additive variance in fitness.
- Reading the exponential distribution of fixed factors as a distribution of new mutations [7].
- Using a high fraction of large-effect causal alleles in the literature as a measure of their role in evolution [27].
- Assuming that the number of genes measures the complexity n in the geometric model [21].

## 13.10 Open questions

### 13.10.1 How variable is VA(W) between years and sites, and how much does it predict the real change in mean fitness?

Field estimates in *Chamaecrista fasciculata* found significant VA(W) across three populations and three years [15], and recent estimates of the per-generation change in mean fitness from additive variance in fitness are nearly always below 20% and usually below 10% [18]. Evidence for responses matching predictions is often missing in wild populations, which the authors say can be explained by statistical parameter-estimation issues and by biological mechanisms that interfere with the response [44]; many estimates rely on Gaussian assumptions inappropriate for fitness data [43]. Multi-year, multi-site pedigreed studies combining non-Gaussian models with observed changes in mean fitness could help clarify how reliably VA(W) predicts realised evolution.

### 13.10.2 What is the effective number of traits n for real organisms, and does it differ between plants and animals?

In Orr’s model, the cost of complexity scales with the number of independent traits n [9], yet Martin and Lenormand found only limited differences in mutation effects across species with different gene numbers [21]. Lourenço and colleagues showed that contradictory complexity estimates are to be expected when universal pleiotropy fails, and that mutation-accumulation experiments measure only the mean number of traits affected per mutation whereas drift load informs only on total trait number [54]. Comparing standardised estimates of effective trait number across plant and animal taxa could help clarify whether n differs systematically between them.

### 13.10.3 When do large-effect alleles, such as domestication QTL, dominate adaptation, and when do many small-effect variants?

When large-effect alleles or many small-effect variants dominate adaptation remains open [27, 35]; Rockman argued that discoverable large-effect alleles are not representative and evolution often works through many small-effect variants [27]. In human height, 12,111 independent common SNPs capture nearly all common-variant heritability [78], while whole-genome sequence data implicate rare variants as a major source of remaining heritability [79], and Barghi and colleagues described locus heterogeneity and non-parallelism between replicated populations as hallmarks of polygenic adaptation [87]. Comparing complete effect-size architectures across domestication and natural selection regimes could help clarify when large-effect alleles dominate.

### 13.10.4 Can the geometric model predict heterosis and inbreeding depression in clonal crops such as grapevine?

Simon and colleagues showed that Fisher’s geometric model fits hybrid fitness and heterosis across several empirical datasets, including inbred maize crosses [13]. Cultivated grapes carry more deleterious mutations in the heterozygous state than wild grapes, in part because clonal propagation shelters recessive mutations [34]. Testing whether geometric landscapes fitted to cross-progeny and selfed-seedling fitness data can predict heterosis and inbreeding depression in clonal perennial pedigrees could help clarify the model’s scope in such crops.

### 13.10.5 Is the effect-size distribution of adaptive mutations exponential as the geometric model says?

Under Fisher’s geometric model, substitutions fixed during an adaptive walk follow a roughly exponential distribution of phenotypic effect [7], and rare beneficial mutations are asymptotically exponential [48]. Under stabilising selection near an optimum, Martin and Lenormand derived beta distributions for beneficial and fixed effects, recovering the exponential as a subcase when a moderate to large number of weakly correlated traits are under selection [49]. Beneficial effects in *Pseudomonas fluorescens* were indistinguishable from an exponential [62], whereas, in two viruses, an exponential tail was rejected in favour of a right-truncated distribution, with beneficial effects consistent with a uniform distribution [63]. In humans, height GWAS implicate 12,111 common SNPs [78], while UK Biobank analyses detect selection signatures in 23 traits consistent with negative selection [80]. Comparing standing-variant architectures with fixed-substitution effects across populations at known distances from their optima could help settle when adaptive effects are exponential.

### 13.10.6 How many effective dimensions does a phenotype have, given pleiotropy?

In Orr’s model the rate of adaptation falls with the number of independent traits n [9], and some authors have suggested that pleiotropy can impede evolutionary progress, a so-called cost of complexity [57]. Analyses of mouse skeletal QTLs [57] and yeast, nematode and mouse deletion mutants [56] reported restricted pleiotropy, and Wagner and Zhang concluded that quantitative estimates favour variational modularity over universal pleiotropy [58]. By contrast, Hill and Zhang showed that models with variable pleiotropic effects on all traits can mimic apparent modularity depending on significance thresholds [59], while Paaby and Rockman noted that disparate definitions of pleiotropy hamper empirical tests [60]. In yeast, Kinsler and colleagues suggested that adaptive mutations are locally modular near their evolution condition yet globally pleiotropic in distant environments [75]. Multi-environment mutant assays paired with threshold-independent statistical models could help resolve how many effective phenotypic dimensions govern adaptation.

### 13.10.7 Is any empirical use of the partial-change reading of the fundamental theorem possible?

Read as the partial change in mean fitness due to selection, Fisher’s fundamental theorem is mathematically exact [1, 2], and Grafen argued that it quantifies natural selection in a Mendelian system [37]. Field studies report substantial additive genetic variance in relative fitness in wild animals [16], and variance-component data indicate that additive variance typically exceeds half of total genetic variance for complex traits [46]. Yet Frank noted that omitting the second component of evolutionary change from Price-equation applications draws criticism in dynamic analyses [36]; responses to selection are often missing in the wild [44]; and generalised linear models tend to suit fitness data better than Gaussian assumptions [43]. Pairing non-Gaussian VA(W) estimates with measurements of environmental change across generations could help clarify whether the partial-change reading has practical predictive use.

## Figures

![Figure 13.1](../figures/ch13/published/simon2018_fig2.jpg)

**Figure 13.1.** Fisher’s geometric model generates a flexible series of fitness landscapes for hybrid genotypes. The left-hand panels show a schematic representation of the model, with n = 2 traits, each under optimizing selection of differing strengths. The right-hand panels show how the expected fitness varies for hybrids with different hybrid index h and interpopulation heterozygosity p12. (A) All of the parental divergence is maladaptive, with no tendency for their alleles to be coadapted; hybrid fitness increases with heterozygosity. (B) The parental lines are optimal; the hybrid index is under symmetrical diversifying selection. (C) Only one of the parental lines is maladapted. Reproduced unchanged from Simon A, Bierne N, Welch JJ (2018) Coadapted genomes and selection on hybrids: Fisher’s geometric model explains a variety of empirical patterns. *Evolution Letters* 2:472-498, Figure 2. https://doi.org/10.1002/evl3.66. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 13.2](../figures/ch13/fig13_2_fisher_geometric_model.png)

**Figure 13.2.** (a) Probability that a random mutation of size r is beneficial for a phenotype at distance d from the optimum in n dimensions, against the scaled size x = r√n/(2d). Points: 20,000 random mutations per point for n = 2, 10 and 50; line: Fisher’s large-n result 1 − Φ(x). For n = 2 the approximation is poor and no mutation larger than 2d can be beneficial. (b) What the curve means and what it leaves out; drift removes most small beneficial mutations, so the steps that fix are larger than Fisher expected. Made with [`scripts/ch13_fisher_geometric_figures.py`](../scripts/ch13_fisher_geometric_figures.py), seed 20261126.

## References

1. Price GR (1972) Fisher’s ‘fundamental theorem’ made clear. *Annals of Human Genetics* 36:129-140. https://doi.org/10.1111/j.1469-1809.1972.tb00764.x
2. Lessard S (1997) Fisher’s Fundamental Theorem of Natural Selection Revisited. *Theoretical Population Biology* 52:119-136. https://doi.org/10.1006/tpbi.1997.1324
3. Frank SA, Slatkin M (1992) Fisher’s fundamental theorem of natural selection. *Trends in Ecology & Evolution* 7:92-95. https://doi.org/10.1016/0169-5347(92)90248-A
4. Frank SA (1997) The Price equation, Fisher’s fundamental theorem, kin selection, and causal analysis. *Evolution* 51:1712-1729. https://doi.org/10.1111/j.1558-5646.1997.tb05096.x
5. Grafen A (2021) A simple completion of Fisher’s fundamental theorem of natural selection. *Ecology and Evolution* 11:735-742. https://doi.org/10.1002/ece3.6918
6. Rozen DE, de Visser JAGM, Gerrish PJ (2002) Fitness Effects of Fixed Beneficial Mutations in Microbial Populations. *Current Biology* 12:1040-1045. https://doi.org/10.1016/s0960-9822(02)00896-5
7. Orr HA (1998) The population genetics of adaptation: the distribution of factors fixed during adaptive evolution. *Evolution* 52:935-949. https://doi.org/10.1111/j.1558-5646.1998.tb01823.x
8. Orr HA (2005) The genetic theory of adaptation: a brief history. *Nature Reviews Genetics* 6:119-127. https://doi.org/10.1038/nrg1523
9. Orr HA (2000) Adaptation and the cost of complexity. *Evolution* 54:13-20. https://doi.org/10.1111/j.0014-3820.2000.tb00002.x
10. Shaw RG, Shaw FH (2014) Quantitative genetic study of the adaptive process. *Heredity* 112:13-20. https://doi.org/10.1038/hdy.2013.42
11. Blanquart F, Achaz G, Bataillon T, et al. (2014) Properties of selected mutations and genotypic landscapes under Fisher’s geometric model. *Evolution* 68:3537-3554. https://doi.org/10.1111/evo.12545
12. Fraïsse C, Gunnarsson PA, Roze D, et al. (2016) The genetics of speciation: Insights from Fisher’s geometric model. *Evolution* 70:1450-1464. https://doi.org/10.1111/evo.12968
13. Simon A, Bierne N, Welch JJ (2018) Coadapted genomes and selection on hybrids: Fisher’s geometric model explains a variety of empirical patterns. *Evolution Letters* 2:472-498. https://doi.org/10.1002/evl3.66
14. Sheth SN, Kulbaba MW, Pain RE, et al. (2018) Expression of additive genetic variance for fitness in a population of partridge pea in two field sites. *Evolution* 72:2537-2545. https://doi.org/10.1111/evo.13614
15. Kulbaba MW, Sheth SN, Pain RE, et al. (2019) Additive genetic variance for lifetime fitness and the capacity for adaptation in an annual plant. *Evolution* 73:1746-1758. https://doi.org/10.1111/evo.13830
16. Bonnet T, Morrissey MB, de Villemereuil P, et al. (2022) Genetic variance in fitness indicates rapid contemporary adaptive evolution in wild animals. *Science* 376:1012-1016. https://doi.org/10.1126/science.abk0853
17. Burt A (1995) The evolution of fitness. *Evolution* 49:1-8. https://doi.org/10.1111/j.1558-5646.1995.tb05954.x
18. Hendry AP, Schoen DJ, Wolak ME, et al. (2018) The Contemporary Evolution of Fitness. *Annual Review of Ecology, Evolution, and Systematics* 49:457-476. https://doi.org/10.1146/annurev-ecolsys-110617-062358
19. Sousa A, Magalhães S, Gordo I (2012) Cost of Antibiotic Resistance and the Geometry of Adaptation. *Molecular Biology and Evolution* 29:1417-1428. https://doi.org/10.1093/molbev/msr302
20. MacLean RC, Buckling A (2009) The Distribution of Fitness Effects of Beneficial Mutations in Pseudomonas aeruginosa. *PLoS Genetics* 5:e1000406. https://doi.org/10.1371/journal.pgen.1000406
21. Martin G, Lenormand T (2006) A general multivariate extension of Fisher’s geometrical model and the distribution of mutation fitness effects across species. *Evolution* 60:893-907. https://doi.org/10.1111/j.0014-3820.2006.tb01169.x
22. Tenaillon O (2014) The Utility of Fisher’s Geometric Model in Evolutionary Genetics. *Annual Review of Ecology, Evolution, and Systematics* 45:179-201. https://doi.org/10.1146/annurev-ecolsys-120213-091846
23. Welch JJ, Waxman D (2003) Modularity and the cost of complexity. *Evolution* 57:1723-1734. https://doi.org/10.1111/j.0014-3820.2003.tb00581.x
24. Bank C (2022) Epistasis and Adaptation on Fitness Landscapes. *Annual Review of Ecology, Evolution, and Systematics* 53:457-479. https://doi.org/10.1146/annurev-ecolsys-102320-112153
25. Matuszewski S, Hermisson J, Kopp M (2014) Fisher’s geometric model with a moving optimum. *Evolution* 68:2571-2588. https://doi.org/10.1111/evo.12465
26. Stern DL, Orgogozo V (2008) The loci of evolution: how predictable is genetic evolution? *Evolution* 62:2155-2177. https://doi.org/10.1111/j.1558-5646.2008.00450.x
27. Rockman MV (2012) The QTN program and the alleles that matter for evolution: all that’s gold does not glitter. *Evolution* 66:1-17. https://doi.org/10.1111/j.1558-5646.2011.01486.x
28. Burke MK, Dunham JP, Shahrestani P, et al. (2010) Genome-wide analysis of a long-term evolution experiment with Drosophila. *Nature* 467:587-590. https://doi.org/10.1038/nature09352
29. Exposito-Alonso M, 500 Genomes Field Experiment Team, Burbano HA, et al. (2019) Natural selection on the Arabidopsis thaliana genome in present and future climates. *Nature* 573:126-129. https://doi.org/10.1038/s41586-019-1520-9
30. Doebley J, Stec A, Hubbard L (1997) The evolution of apical dominance in maize. *Nature* 386:485-488. https://doi.org/10.1038/386485a0
31. Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
32. Yang CJ, Samayoa LF, Bradbury PJ, et al. (2019) The genetic architecture of teosinte catalyzed and constrained maize domestication. *Proceedings of the National Academy of Sciences* 116:5643-5652. https://doi.org/10.1073/pnas.1820997116
33. Myles S, Boyko AR, Owens CL, et al. (2011) Genetic structure and domestication history of the grape. *Proceedings of the National Academy of Sciences* 108:3530-3535. https://doi.org/10.1073/pnas.1009363108
34. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape ( Vitis vinifera ssp. vinifera ) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
35. Bomblies K, Peichel CL (2022) Genetics of adaptation. *Proceedings of the National Academy of Sciences* 119:e2122152119. https://doi.org/10.1073/pnas.2122152119
[36] Frank SA (2012) Natural selection. IV. The Price equation *. *Journal of Evolutionary Biology* 25:1002-1019. https://doi.org/10.1111/j.1420-9101.2012.02498.x
[37] Grafen A (2015) Biological Fitness and the Fundamental Theorem of Natural Selection. *The American Naturalist* 186:1-14. https://doi.org/10.1086/681585
[38] Queller DC (2017) Fundamental Theorems of Evolution. *The American Naturalist* 189:345-353. https://doi.org/10.1086/690937
[39] Okasha S (2008) Fisher's Fundamental Theorem of Natural Selection—A Philosophical Analysis. *The British Journal for the Philosophy of Science* 59:319-351. https://doi.org/10.1093/bjps/axn010
[41] Ewens WJ (1989) An interpretation and proof of the fundamental theorem of natural selection. *Theoretical Population Biology* 36:167-180. https://doi.org/10.1016/0040-5809(89)90028-2
[43] Bonnet T, Morrissey MB, Kruuk LEB (2019) Estimation of Genetic Variance in Fitness, and Inference of Adaptation, When Fitness Follows a Log-Normal Distribution. *Journal of Heredity* 110:383-395. https://doi.org/10.1093/jhered/esz018
[44] Pujol B, Blanchet S, Charmantier A, et al. (2018) The Missing Response to Selection in the Wild. *Trends in Ecology & Evolution* 33:337-346. https://doi.org/10.1016/j.tree.2018.02.007
[46] Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008
[48] Orr HA (2006) The distribution of fitness effects among beneficial mutations in Fisher's geometric model of adaptation. *Journal of Theoretical Biology* 238:279-285. https://doi.org/10.1016/j.jtbi.2005.05.001
[49] Martin G, Lenormand T (2008) The Distribution of Beneficial and Fixed Mutation Fitness Effects Close to an Optimum. *Genetics* 179:907-916. https://doi.org/10.1534/genetics.108.087122
[50] Gros PA, Le Nagard H, Tenaillon O (2009) The Evolution of Epistasis and Its Links With Genetic Robustness, Complexity and Drift in a Phenotypic Model of Adaptation. *Genetics* 182:277-293. https://doi.org/10.1534/genetics.108.099127
[52] Martin G, Lenormand T (2015) The fitness effect of mutations across environments: Fisher's geometrical model with multiple optima. *Evolution* 69:1433-1447. https://doi.org/10.1111/evo.12671
[54] Lourenço J, Galtier N, Glémin S (2011) COMPLEXITY, PLEIOTROPY, AND THE FITNESS EFFECT OF MUTATIONS. *Evolution* 65:1559-1571. https://doi.org/10.1111/j.1558-5646.2011.01237.x
[55] Tenaillon O, Silander OK, Uzan JP, et al. (2007) Quantifying Organismal Complexity using a Population Genetic Approach. *PLoS ONE* 2:e217. https://doi.org/10.1371/journal.pone.0000217
[56] Wang Z, Liao BY, Zhang J (2010) Genomic patterns of pleiotropy and the evolution of complexity. *Proceedings of the National Academy of Sciences* 107:18034-18039. https://doi.org/10.1073/pnas.1004666107
[57] Wagner GP, Kenney-Hunt JP, Pavlicev M, et al. (2008) Pleiotropic scaling of gene effects and the ‘cost of complexity’. *Nature* 452:470-472. https://doi.org/10.1038/nature06756
[58] Wagner GP, Zhang J (2011) The pleiotropic structure of the genotype–phenotype map: the evolvability of complex organisms. *Nature Reviews Genetics* 12:204-213. https://doi.org/10.1038/nrg2949
[59] Hill WG, Zhang XS (2012) On the Pleiotropic Structure of the Genotype–Phenotype Map and the Evolvability of Complex Organisms. *Genetics* 190:1131-1137. https://doi.org/10.1534/genetics.111.135681
[60] Paaby AB, Rockman MV (2013) The many faces of pleiotropy. *Trends in Genetics* 29:66-73. https://doi.org/10.1016/j.tig.2012.10.010
[62] Kassen R, Bataillon T (2006) Distribution of fitness effects among beneficial mutations before selection in experimental populations of bacteria. *Nature Genetics* 38:484-488. https://doi.org/10.1038/ng1751
[63] Rokyta DR, Beisel CJ, Joyce P, et al. (2008) Beneficial Fitness Effects Are Not Exponential for Two Viruses. *Journal of Molecular Evolution* 67:368-376. https://doi.org/10.1007/s00239-008-9153-x
[64] Perfeito L, Fernandes L, Mota C, et al. (2007) Adaptive Mutations in Bacteria: High Rate and Small Effects. *Science* 317:813-815. https://doi.org/10.1126/science.1142284
[65] Bataillon T, Bailey SF (2014) Effects of new mutations on fitness: insights from models and data. *Annals of the New York Academy of Sciences* 1320:76-92. https://doi.org/10.1111/nyas.12460
[68] Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
[69] Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
[71] Couce A, Tenaillon OA (2015) The rule of declining adaptability in microbial evolution experiments. *Frontiers in Genetics* 6. https://doi.org/10.3389/fgene.2015.00099
[72] Wünsche A, Dinh DM, Satterwhite RS, et al. (2017) Diminishing-returns epistasis decreases adaptability along an evolutionary trajectory. *Nature Ecology & Evolution* 1. https://doi.org/10.1038/s41559-016-0061
[73] Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10. https://doi.org/10.7554/elife.63910
[75] Kinsler G, Geiler-Samerotte K, Petrov DA (2020) Fitness variation across subtle environmental perturbations reveals local modularity and global pleiotropy of adaptation. *eLife* 9. https://doi.org/10.7554/elife.61271
[76] Bakerlee CW, Nguyen Ba AN, Shulgina Y, et al. (2022) Idiosyncratic epistasis leads to global fitness–correlated trends. *Science* 376:630-635. https://doi.org/10.1126/science.abm4774
[77] Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
[78] Yengo L, Vedantam S, Marouli E, et al. (2022) A saturated map of common genetic variants associated with human height. *Nature* 610:704-712. https://doi.org/10.1038/s41586-022-05275-y
[79] Wainschtein P, Jain D, Zheng Z, et al. (2022) Assessing the contribution of rare variants to complex trait heritability from whole-genome sequence data. *Nature Genetics* 54:263-273. https://doi.org/10.1038/s41588-021-00997-7
[80] Zeng J, de Vlaming R, Wu Y, et al. (2018) Signatures of negative selection in the genetic architecture of human complex traits. *Nature Genetics* 50:746-753. https://doi.org/10.1038/s41588-018-0101-4
[81] O'Connor LJ, Schoech AP, Hormozdiari F, et al. (2019) Extreme Polygenicity of Complex Traits Is Explained by Negative Selection. *The American Journal of Human Genetics* 105:456-476. https://doi.org/10.1016/j.ajhg.2019.07.003
[82] Simons YB, Bullaughey K, Hudson RR, et al. (2018) A population genetic interpretation of GWAS findings for human quantitative traits. *PLOS Biology* 16:e2002985. https://doi.org/10.1371/journal.pbio.2002985
[84] Boyle EA, Li YI, Pritchard JK (2017) An Expanded View of Complex Traits: From Polygenic to Omnigenic. *Cell* 169:1177-1186. https://doi.org/10.1016/j.cell.2017.05.038
[86] Hayward LK, Sella G (2022) Polygenic adaptation after a sudden change in environment. *eLife* 11. https://doi.org/10.7554/elife.66697
[87] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z
