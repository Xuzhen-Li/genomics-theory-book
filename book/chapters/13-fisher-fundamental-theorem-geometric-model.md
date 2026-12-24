# Chapter 13. Fisher’s fundamental theorem and geometric model

**Status: Fundamental theorem Verified (as an exact statement about the change due to selection); geometric model Partly verified.** Read as Price and Ewens read it, the fundamental theorem is a mathematical result: the part of the change in mean fitness caused by natural selection equals the additive genetic variance in fitness. Field estimates of that variance in plants and animals now show that it is often well above zero. The geometric model correctly predicts that most mutations are harmful, that the chance of benefit falls with mutation size, and that beneficial effects are often near exponential when a population is close to its optimum; its prediction of a strong cost of complexity, and its use as a general model of epistasis, have only partial support.

Related notes in this repository: [fisher-geometric-model](../../theories/fisher-geometric-model/THEORY.md), [orr-exponential-factors](../../theories/orr-exponential-factors/THEORY.md), [price-equation](../../theories/price-equation/THEORY.md), [rockman-qtn-versus-polygenes](../../theories/rockman-qtn-versus-polygenes/THEORY.md), [berg-coop-polygenic-adaptation](../../theories/berg-coop-polygenic-adaptation/THEORY.md), [infinitesimal-polygenic](../../theories/infinitesimal-polygenic/THEORY.md), [haldane-cost-of-selection](../../theories/haldane-cost-of-selection/THEORY.md), [fisher-fundamental-theorem](../../theories/fisher-fundamental-theorem/THEORY.md).

## 13.1 Statement and history

### 13.1.1 Statement of the theory

In *The Genetical Theory of Natural Selection* (1930) R. A. Fisher stated two ideas that shaped the genetics of adaptation [88]. The first is the fundamental theorem of natural selection, in his words: “The rate of increase in fitness of any organism at any time is equal to its genetic variance in fitness at that time.” Price, followed by Ewens, made clear that Fisher meant a partial change: the change in mean fitness obtained by replacing genotypic fitnesses with their additive genetic values and keeping these fixed while gene frequencies change [1, 2, 41]. Fisher attributed the rest of the change to a deterioration of the “environment”. Read this way, the theorem holds without restrictive assumptions about the mating system, the fitness values or the number of loci, but it describes only that partial change [2]. In one generation, that partial change in mean absolute fitness due to selection is VA(W)/W̄, where VA(W) is the additive genetic variance in absolute fitness and W̄ is mean absolute fitness [1]; total mean fitness need not rise overall because the environment, dominance and epistasis also change [4, 5].

The same split is an application of the Price equation. If z is a trait, w absolute fitness and Δz the offspring–parent difference, then W̄ Δz̄ = Cov(w, z) + E[w Δz] [89]. Setting z equal to fitness and retaining only the additive part of fitness gives the partial change Δ_NS W̄ = VA(W)/W̄. Robertson’s secondary theorem says that the evolutionary change in any trait equals the additive genetic covariance between that trait and relative fitness, Δz̄ = Cov_A(w/W̄, z) [90, 4]. When the trait is fitness itself, that covariance is the additive variance of relative fitness, which is Fisher’s partial term. Under the further assumption that breeding values predict the selection differential, the secondary theorem reduces to the breeder’s equation and, for several correlated traits, to Lande’s Δz̄ = Gβ [96, 97]. Fisher’s earlier distinction between average excess and average effect is the single-locus ancestor of the same additive accounting [98].

The second idea is a geometric model of adaptation. An organism is a point in a space of n independent traits, with a single optimum; a mutation is a random step of size r. Fisher showed that a very small step has almost a 50% chance of improving fitness, but that the chance falls quickly as r grows relative to the distance to the optimum and as n grows (Figure 13.2). He concluded that adaptation uses mutations of very small effect. For a phenotype at distance d from the optimum, Fisher’s large-n approximation gives the probability that a random mutation is beneficial as 1 − Φ(x), where x = r√n/(2d) and Φ is the cumulative distribution function of the standard normal distribution; for n = 2 the approximation is poor and no mutation larger than 2d can be beneficial (Figure 13.2). In the calculation drawn for this chapter, Fisher’s formula gives P_ben = 0.4801 at x = 0.05, 0.1587 at x = 1 and 0.0228 at x = 2 (Figure 13.3).

Kimura’s revision adds fixation. A new beneficial mutation with advantage s fixes with probability about 2s in a large population, so most small beneficial mutations are lost [94, 95]. Weighting each mutation by min(1, 2s) therefore shifts the mutations that contribute to adaptation away from the smallest steps. In a 20-trait simulation with fitness exp(−z²/2) and distance 1 from the optimum, that expected contribution peaks at the intermediate scaled size x = 0.682, where it equals 0.02156 and the probability of benefit is 0.2575 (Figure 13.3a). The same geometry produces a cost of complexity: at fixed mutation size r/d = 0.40, the simulated probability of benefit falls from 0.4330 at n = 2 to 0.2748 at n = 10 and 0.0820 at n = 50 (Figure 13.3b).

![Figure 13.3](../figures/ch13/fig13_3_kimura_fixation_cost_complexity.png)

**Figure 13.3.** Fisher’s geometric model after Kimura’s fixation weighting, and the cost of complexity. (a) Probability that a random mutation is beneficial against the scaled size x = r√n/(2d). The black curve is Fisher’s large-n result 1 − Φ(x); blue points are 20,000 mutations at each x in n = 20 dimensions. The orange curve is the expected contribution E[min(1, 2s)] when fitness is exp(−z²/2) and the phenotype starts at distance 1 from the optimum. That contribution peaks at x = 0.682, where it equals 0.02156 and the simulated probability of benefit is 0.2575. Fisher’s formula gives 0.4801 at x = 0.05, 0.1587 at x = 1 and 0.0228 at x = 2. (b) Simulated probability of benefit against the number of traits n for three fixed mutation sizes, 20,000 mutations per point. At r/d = 0.40 the probability falls from 0.4330 at n = 2 to 0.2748 at n = 10 and 0.0820 at n = 50. Made with [`scripts/fig13_3_kimura_fixation_cost_complexity.py`](../scripts/fig13_3_kimura_fixation_cost_complexity.py), seed 20261126.

### 13.1.2 History and key papers

For decades it was unclear how Fisher derived it or what he meant, because mean fitness obviously does not always rise [1]. Moran showed that with two loci and epistasis there need be no adaptive topography that mean fitness climbs, and mean fitness can fall under constant genotypic fitnesses [92]. Ewens showed that mean fitness increases when fitnesses are additive, which is the case the partial theorem isolates [91]. Karlin’s survey of two-locus selection recorded the same failure of mean fitness to track the change caused by selection once recombination and epistasis are present [93]. In 1989, Ewens put forward an interpretation under which the theorem is mathematically correct despite multi-locus cases in which mean fitness can decrease, while arguing that it has less biological value than Fisher claimed [41]. Frank and Slatkin argued that the textbook reading, mean fitness always increases, is not what Fisher meant, and that the misunderstanding comes partly from the contrast between Fisher’s and Wright’s views of evolution [3]. Frank derived the theorem from the Price equation and showed how it relates to Robertson’s covariance theorem, the Lande–Arnold regression analysis of selection and Hamilton’s rule [4, 99]. Queller later suggested that the Price equation is the most fundamental theorem of evolution because it can derive Fisher’s fundamental theorem along with Fisher’s average-excess equation, Robertson’s secondary theorem of natural selection and the breeder’s equation [38]. Bijma later set out the same Robertson–Price identity as the bridge between animal breeding and evolutionary biology [100]. Morrissey, Kruuk and Wilson argued that the breeder’s equation needs a causal interpretation that observational field data often cannot supply, and that the Robertson–Price identity is the safer empirical statement [101]. Grafen put the theorem back into Fisher’s model of total fitness, with terms for the deterioration of the environment and for density dependence, and showed that it deals only with directional selection on the underlying traits, with further terms for stabilizing selection and new mutational variance [5]. In 2015, Grafen had earlier derived the theorem using a non-genetic definition of reproductive value and individual contributions to demographic population size [37].

Most small beneficial mutations are, however, lost by drift [6], so the steps that fix are larger than Fisher expected. Orr followed a population through a whole adaptive walk to the optimum and found that the effects of the substitutions fall off roughly exponentially, a few of large effect and many of small effect, and that this result is insensitive to the fitness function and the distribution of mutation effects [7, 8]. Orr also calculated the rate of adaptation and found that complex organisms, with more independent traits, adapt much more slowly when mutations have the same size, at least as fast as 1/n, a cost of complexity larger than Fisher had suggested [9].

## 13.2 What the theory predicts

### 13.2.1 The rate of adaptation is set by the additive variance in fitness

The change in mean absolute fitness due to selection in one generation is VA(W)/W̄, where VA(W) is the additive genetic variance in absolute fitness [1, 10]. Mean fitness need not rise overall, because the environment, dominance and epistasis also change [4, 5]. The total change is therefore ΔW̄ = VA(W)/W̄ + Δ_E W̄, where the remainder collects dominance, epistasis, recombination, frequency dependence, density dependence and any external change in the fitnesses themselves [1, 5, 41]. Because VA(W)/W̄ cannot be negative, a fall in mean fitness is always carried by that remainder.

Figure 13.4a is a worked case of that split. Two haploid loci recombine freely. Haplotype fitnesses are AB 1.00, Ab 1.25, aB 1.25 and ab 0.85, and the starting frequencies are 0.05, 0.45, 0.45 and 0.05, so the two beneficial single mutants are common and in repulsion. Mean fitness starts at 1.2175. After one generation it is 1.156863, a drop of 0.060637, while the partial term VA/W̄ at the start is 0.000462 and stays positive. By generation 12 mean fitness is 1.116982. Recombination breaks the high-fitness single mutants and builds the low-fitness double mutant, so the environmental remainder is negative and larger than the partial gain. The same arithmetic applies when fitnesses themselves depend on frequency or density: selection can raise the additive part while mean fitness falls [5, 92, 93].

![Figure 13.4](../figures/ch13/fig13_4_ftns_split_orr_steps.png)

**Figure 13.4.** The Price–Ewens split and the decline of fixed steps. (a) A haploid two-locus population with free recombination. Fitnesses are AB 1.00, Ab 1.25, aB 1.25 and ab 0.85; starting frequencies are 0.05, 0.45, 0.45 and 0.05. Mean fitness falls from 1.2175 to 1.156863 in the first generation, a drop of 0.060637, while the partial change VA/W̄ starts at 0.000462 and remains positive. At generation 12 mean fitness is 1.116982. (b) Mean fitness advantage of the mutation fixed at each step of 800 adaptive walks in 12 dimensions. The mean falls from 0.09041 at step 1 to 0.01590 at step 10. (c) The 7,996 pooled fixed advantages, mean 0.04551 and median 0.03113, with an exponential density of the same mean. Made with [`scripts/fig13_4_ftns_split_orr_steps.py`](../scripts/fig13_4_ftns_split_orr_steps.py), seed 20261126.

### 13.2.2 Most mutations are harmful, and large ones are rarely beneficial

In the geometric model the chance that a random mutation is beneficial is about 1 − Φ(x), with x = r√n/(2d) for a population at distance d from the optimum (Figure 13.2). Kimura’s fixation weight min(1, 2s) then favours intermediate steps among the mutations that contribute to adaptation (Figure 13.3a) [94, 95]. In a 2014 review, Bataillon and Bailey noted that phenotypic fitness landscape models predict the distribution of fitness effects of all mutations from the initial level of adaptation and the strength of stabilising selection [65]. Waxman and Welch showed that unequal selection on the traits turns Fisher’s sphere into Haldane’s ellipse without changing the qualitative decline of the chance of benefit with mutation size [106]. Hartl and Taubes placed the same geometric mutation model in a mutation–selection–drift equilibrium and found that the mean absolute deviation from the optimum grows with the square root of n [107]. Poon and Otto used a related compensatory argument for small populations, in which beneficial mutations can offset the fixation of deleterious ones [136].

![Figure 13.5](../figures/ch13/fig13_5_fisher_geometric_model_adaptive_walk.png)

**Figure 13.5. Fisher’s geometric model: mutation size, pleiotropy, and the adaptive walk.** (a) Random pleiotropic mutations in a two-trait phenotype space. The population is at the current phenotype P, which lies a distance z from the fitness optimum O (the chapter writes this distance as d). A mutation is beneficial if it lands inside the circle of radius z centred on O, because it then moves the phenotype closer to O. Very small random mutations (r ≪ z, the small circle around P) land inside that beneficial zone about half the time. Large mutations with r > 2z (the outer dashed circle around P) overshoot the optimum in every direction and are always deleterious, so none of them is beneficial [8, 22]. As the number of traits n rises, the chance that a mutation of a given size is beneficial falls sharply [9]. (b) An adaptive walk from an ancestral phenotype toward O follows Orr’s roughly exponential pattern of step sizes: the first steps, far from the optimum, can be large, and later steps become progressively smaller fine-tuning steps as the optimum is approached, because pleiotropy makes large leaps risky near the optimum [7, 8]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [7, 8, 9, 22].

### 13.2.3 Fixed effects are roughly exponential

During an adaptive walk to a fixed optimum, the factors fixed have a roughly exponential distribution of phenotypic effect [7]. Gillespie’s mutational-landscape model likewise treats adaptation as the successive fixation of the more extreme draws from the distribution of mutation effects [108]. Orr’s simulation of the geometric walk found the same decline in successive factors [109]. Orr later treated adaptation of DNA sequences as a walk whose beneficial steps are drawn from the extreme tail of the distribution of effects [110], and derived the distribution of fitness effects among beneficial mutations [111]. Bataillon, Zhang and Kassen measured the cost of adaptation and the effects of beneficial mutations in *Pseudomonas fluorescens* [137]. In 2006, Orr showed that rare beneficial mutations in the model are asymptotically exponential [48]; under stabilising selection near an optimum, Martin and Lenormand derived beta distributions for beneficial and fixed effects, recovering the exponential as a subcase [49]. Martin later derived the isotropic geometric model as a local approximation to a complex phenotypic network [113].

Figure 13.4b–c follows 800 walks in 12 dimensions from distance 1, with half-normal mutation lengths of scale 0.35 and fixation probability min(1, 2s). The mean advantage of the mutation fixed at step 1 is 0.09041; by step 10 it is 0.01590. The 7,996 pooled fixed advantages have mean 0.04551 and median 0.03113. An exponential density with that mean, rate 21.9736, follows the right-skewed histogram without being identical to it (Figure 13.4c).

### 13.2.4 Complexity costs

The rate of adaptation falls with the number of independent traits n [9]. Orr’s bound is at least as steep as 1/n when mutation size is held fixed, because both the chance of benefit and the useful fraction of a beneficial step shrink as n grows [9]. Figure 13.3b shows the first of those effects: at r/d = 0.80 the simulated chance of benefit is 0.3674 at n = 2 and 0.0020 at n = 50. Haldane’s earlier cost of selection is a different limit: the number of selective deaths needed to substitute an allele [104]. Barton and Partridge reviewed both kinds of limit, together with linkage and the supply of useful variation [105].

### 13.2.5 Epistasis follows from geometry

Because fitness is a curved function of phenotype, mutations that are beneficial alone can be less beneficial, or harmful, together; the sign of epistasis depends on how far the population is from the optimum [11]. Near the optimum, beneficial mutations tend to show diminishing-returns epistasis, and combinations can show sign epistasis when one mutation moves a trait past the optimum [11, 114]. Martin and Lenormand’s shifted distributions likewise predict that beneficial mutations become less dominant, and deleterious mutations more dominant, as the background fitness rises [21, 49]. In a 2009 phenotypic model, Gros and colleagues showed that either positive or negative epistasis could be selected for, depending on organismal complexity and the balance between selection efficiency and drift [50].

### 13.2.6 Hybrid fitness

The same landscape predicts heterosis in crosses of inbred lines, breakdown in later generations and Haldane’s rule [12, 13].

## 13.3 Evidence for

### 13.3.1 The theorem as mathematics

Price, Ewens, Lessard, Frank and Grafen give derivations under very general conditions; there is no dispute about the result once the partial change is defined [1, 2, 4, 5].

### 13.3.2 Additive variance in fitness is real and often large

In the partridge pea *Chamaecrista fasciculata*, Sheth and colleagues found substantial VA(W) for ongoing adaptation at the home site and at a site outside the range, with genotype-by-environment interaction [14]. In three pedigreed populations of the same plant studied over three years in the wild, Kulbaba and colleagues found significant VA(W) in all populations and years, predicting a rise in mean fitness of 0.83 to 6.12 seeds per individual and, in two cases, rescue of declining populations [15]. In 19 long-term studies of wild birds and mammals, Bonnet and colleagues found that additive variance in relative fitness is often substantial and on average twice the earlier estimates [16]. Older compilations put the gain in mean fitness from selection at 0.1–30% per generation, typically 1–10% [17], and recent estimates from additive variance in fitness are nearly always below 20% and usually below 10% [18].

### 13.3.3 Beneficial mutations behave as the geometric model expects in microbes

In 60 populations of *Escherichia coli* compensating for an antibiotic-resistance cost, beneficial mutations arose at about 10⁻⁵ per genome per generation and their average effect depended on the distance to the optimum, as the model predicts [19]. Schoustra and colleagues followed adaptive walks in *Aspergillus nidulans* and found short walks whose successive fitness gains became smaller, as a walk toward an optimum predicts [124]. Burch and Chao found that adaptation of RNA phage φ6 proceeded by small steps on a rugged landscape [125]. Sanjuán, Moya and Elena measured the distribution of fitness effects of single-nucleotide substitutions in vesicular stomatitis virus and found that beneficial effects were a minority [126]. Eyre-Walker and Keightley reviewed distributions of fitness effects and concluded that advantageous mutations are uncommon relative to deleterious ones [127]. Elena and Lenski summarised microbial evolution experiments as showing rapid adaptation whose genetic basis is often parallel at the gene level [128]. Tenaillon and colleagues evolved 115 *E. coli* populations at 42.2 °C and found convergence among genes and protein complexes, with epistasis shaping at least two adaptive paths [129]. Lang and colleagues tracked 40 evolving yeast populations and found pervasive hitchhiking and clonal interference [130]. Bank, Hietpas, Jensen and Bolon surveyed an intragenic landscape and found extensive epistasis among amino-acid replacements [131]. In *Pseudomonas aeruginosa*, beneficial rifampicin-resistance mutations were exponentially distributed when the wild type was moderately or highly fit [20]. Fixed beneficial mutations had a distribution with a positive mode, because drift and clonal interference remove most small ones [6]. Beneficial effects among 665 single-step *Pseudomonas fluorescens* mutations were indistinguishable from an exponential across environments [62]. With minimised lineage competition in *E. coli*, beneficial mutations arose at order 10⁻⁵ per genome per generation with a 1% mean selective advantage [64].

### 13.3.4 Few traits in practice

With arbitrary interactions among traits, the distribution of mutation effects looks like that of a model with far fewer independent traits; across species with different gene numbers, mutations tend to be more deleterious, less variable and less skewed in more complex organisms, as predicted, but the differences are limited [21]. Tenaillon summarised the qualitative and quantitative support from experimental evolution [22]. Using a model linking equilibrium drift load to phenotypic complexity, Tenaillon and colleagues compared bacteriophage X174 and vesicular stomatitis virus from viral evolution experiments [55].

### 13.3.5 Hybrids

A geometric landscape for hybrid genotypes fitted genomic data from *Mytilus* mussels and published data from *Zea*, *Populus*, *Senecio*, *Mus*, *Teleogryllus* and *Drosophila*, including heterosis in crosses of inbred maize, using landscapes like those in Figure 13.1 [13].

## 13.4 Evidence against, and difficulties

### 13.4.1 The theorem is easy to misread

It does not say that mean fitness always increases; the change it describes cannot be observed directly, because the “environment” term includes the effects of the population on itself [3, 5]. Figure 13.4a is a numerical case: the partial term stays positive while mean fitness falls by 0.060637 in the first generation. Okasha argued that whether the theorem has real biological significance remains unresolved and depends on accepting Fisher’s non-standard notion of environmental change [39]. Frequency-dependent selection gives the same qualitative split whenever the frequency favoured by selection is not the frequency that maximises mean fitness [5, 93]. The textbook sentence that evolution maximises fitness is therefore not a consequence of the theorem [3, 92].

### 13.4.2 Measuring VA(W) is hard

Shaw and Shaw argued that the expectation that VA(W) is negligible, together with severe statistical problems in estimating it, explains why there are so few estimates [10]. Bonnet and colleagues noted that most available estimates rely on Gaussian assumptions inappropriate for fitness data, and used simulations to confirm a log-normal analogue in which between-generation change in mean relative fitness exceeds the latent additive variance [43].

### 13.4.3 The cost of complexity is not clearly seen

Welch and Waxman found that modular pleiotropy reduces Orr’s cost only a little, but there is little evidence for or against such a cost in nature [23]. Martin and Lenormand found only limited differences in mutation effects across species of very different complexity [21]. In mice, most skeletal QTLs affected few traits while per-trait effect size increased with pleiotropy, suggesting no cost of complexity [57]. Wagner and Altenberg argued that complex adaptations require a genotype–phenotype map that can change one function without disrupting others [133]. Hansen asked whether modularity is necessary for evolvability and concluded that intermediate integration can be more evolvable than either universal pleiotropy or complete independence [134]. Guillaume and Otto modelled the evolution of pleiotropy itself and found that genes often specialise when joint function imposes a strong trade-off [135]. The geometric model’s isotropic Gaussian landscape and universal pleiotropy are therefore sufficient assumptions, not descriptions that every organism meets [106, 113].

### 13.4.4 Not all distributions are exponential

When the wild type was far from the optimum, beneficial mutations in *P. aeruginosa* were biased towards large effects, explained by the biochemistry of rifampicin binding rather than by population genetic theory [20]. In two viruses, Rokyta and colleagues rejected an exponential tail in favour of a right-truncated distribution with an upper bound, finding beneficial fitness effects consistent with a uniform distribution [63].

### 13.4.5 Epistasis depends on details

Empirical fitness landscapes show that epistasis is common but depends on the fitness measure, the mutations chosen and the environment [24]. Near the optimum the geometric model itself produces rough landscapes with sign epistasis, so it fits many patterns and can be hard to falsify [11]. Weinreich, Watson and Chao defined sign epistasis as a change in the sign of a mutation’s effect across backgrounds, and showed that it removes some shortest paths to a high-fitness genotype [114]. Weinreich and colleagues found that only a few mutational paths to a fitter β-lactamase allele were selectively accessible [115]. Poelwijk and colleagues reconstructed an empirical landscape in which several paths were accessible [116]. De Visser and Krug reviewed empirical landscapes and found that ruggedness and diminishing returns are both common, so a single smooth peak is not the general case [117]. Fragata and colleagues placed those landscapes inside a broader fitness-landscape theory [118]. Phillips reviewed epistasis as a structural feature of genetic systems rather than a residual from an additive model [119]. Chou and colleagues and Khan and colleagues both found diminishing-returns epistasis among beneficial mutations in evolving microbes [120, 121]. MacLean, Perron and Gardner found the same pattern for rifampicin resistance in *Pseudomonas aeruginosa* [122]. Kryazhimskiy and colleagues found that global epistasis made fitness gains predictable even when the mutations differed among lines [123]. Kauffman and Levin’s NK landscapes are the discrete rugged alternative: adaptation walks on a landscape whose ruggedness is set by the number of interacting sites, not by distance to a phenotypic optimum [132]. Moreover, empirical variance-component studies across traits and species indicate that additive variance typically accounts for over half, and often close to 100%, of total genetic variance, even when gene-level interactions exist [46].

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

(1) Estimate VA(W) and W̄ and predict the partial change in mean fitness VA(W)/W̄, then compare that prediction with the observed change; a gap is the remainder Δ_E W̄, not a failure of the partial theorem [10, 1]. (2) Fit the geometric model to single-mutant and double-mutant fitness to estimate n and the distance to the optimum [11, 22]. (3) Compare the effect sizes of fixed substitutions in adapting lines with an exponential distribution [7]. The script [`scripts/ch13_fisher_geometric_figures.py`](../scripts/ch13_fisher_geometric_figures.py) compares Fisher’s formula with simulated mutations (Figure 13.2). The script [`scripts/fig13_3_kimura_fixation_cost_complexity.py`](../scripts/fig13_3_kimura_fixation_cost_complexity.py) adds Kimura’s fixation weight and the cost of complexity (Figure 13.3). The script [`scripts/fig13_4_ftns_split_orr_steps.py`](../scripts/fig13_4_ftns_split_orr_steps.py) computes the two-locus split and the adaptive-walk steps (Figure 13.4). Hereford, Hansen and Houle showed that field selection gradients are hard to compare unless they are standardised, which is one reason a measured VA(W) need not match a realised change in mean fitness [102]. Kruuk and colleagues found low heritability of fitness in a wild red deer population, a reminder that VA(W) can be small even when fitness varies [103]. Orr reviewed fitness as the quantity these calculations require, and noted that the right fitness measure depends on the life cycle [112].

### 13.7.4 What would break the theory

For the theorem, nothing empirical: it is an identity, and a failure would mean the partial change was measured wrongly. For the geometric model, falsification would come from beneficial mutation rates and effects that do not change with distance to the optimum, or no relation between pleiotropy and the effects of mutations.

## 13.8 Recent discoveries, 2015–2026

### 13.8.1 Effect-size distributions in saturated GWAS and the geometric model

In 1998, Orr showed that during an adaptive walk to a fixed optimum in Fisher’s geometric model, fixed substitutions have a roughly exponential phenotypic effect distribution [7]. In a human height genome-wide association study (GWAS) of 5.4 million individuals of diverse ancestries, Yengo and colleagues found that 12,111 independent single-nucleotide polymorphisms (SNPs) accounted for nearly all common SNP-based heritability, clustered in 7,209 segments covering about 21% of the genome [78]. Out of sample, those 12,111 SNPs explained 40% of phenotypic variance in European-ancestry populations (45% for all HapMap 3 SNPs) but about 10–20% (14–24% for HapMap 3) in other ancestries, where mapping remains unsaturated [78]. From whole-genome sequences of 25,465 unrelated European-ancestry individuals, Wainschtein and colleagues estimated heritability at 0.68 (standard error 0.10) for height and 0.30 (standard error 0.10) for body mass index, enriched among low-frequency, low-linkage-disequilibrium, especially protein-altering variants, consistent with negative selection [79]. Across 28 human complex traits in the UK Biobank (N = 126,752), Zeng and colleagues detected significant (P < 0.05/28) selection signatures in 23 traits, with effect-size and allele-frequency relations consistent with negative selection [80]. Across 33 traits (average N = 361k), O’Connor and colleagues found heritability spread ∼4× more evenly among common than low-frequency SNPs and proposed that negative selection purges large-effect mutations in critical regions, flattening common-variant associations [81]. Separately, Boyle and colleagues proposed an “omnigenic” model in which interconnected regulatory networks allow genes outside core pathways to explain most heritability [84]. Simons and colleagues modelled a trait’s genetic architecture under multidimensional stabilising selection, reporting that its predicted single-parameter GWAS-variance distribution fitted height and body mass index data well [82], while Hayward and Sella modelled polygenic adaptation after an optimum shift as rapid small frequency shifts followed by longer stabilising selection [86]. If negative and stabilising selection shape these architectures, as the studies above suggest, comparing them with the exponential fixed-effect prediction of Fisher’s geometric model could help clarify when adaptation uses polygenic shifts rather than fixed steps.

### 13.8.2 Long-term experimental evolution of adaptation

In 2013, Wiser and colleagues showed that after 50,000 generations over 20 years in a constant environment, fitness gains in *Escherichia coli* populations from the Long-Term Evolution Experiment showed no sign of levelling off, instead following a power-law trajectory dependent on epistasis and clonal interference [68]. Analysing 264 complete genomes from those 12 *E. coli* populations over 50,000 generations, Tenaillon and colleagues found that populations retaining the ancestral mutation rate supported a model where most fixed mutations were beneficial, the beneficial fraction declined as fitness rose, and neutral mutations accumulated steadily [77]. Metagenomic sequencing at 500-generation intervals through 60,000 generations in the 12 populations led Good and colleagues to report continuous competition among beneficial variants, spontaneous quasi-stable coexistence in most populations, and changing targets of selection as epistasis and historical contingency altered selection on different genes [69]. Re-analysing microbial evolution datasets across viruses, bacteria and yeast, Couce and Tenaillon found a consistent inverse relation between adaptability and initial fitness [71]. In *E. coli* populations started along a single trajectory, Wünsche and colleagues found that declining adaptability was best explained by smaller beneficial effect sizes under negative interactions having a greater influence on the effect than on the identity of available mutations [72]. In budding yeast, however, Bakerlee and colleagues constructed all combinations of 10 missense mutations across six environments, and showed that global fitness-correlated trends emerged from specific idiosyncratic interactions [76]. Across 205 *Saccharomyces cerevisiae* populations (124 haploid and 81 diploid) evolved for about 10,000 generations in three environments, Johnson and colleagues also found repeatable declining adaptability and historical contingency, but, unlike in *E. coli*, neither long-term coexistence nor highly elevated mutation rates [73]. Assaying hundreds of adaptive yeast mutants across subtle environmental shifts, Kinsler and colleagues suggested that adaptive mutations are locally modular near their evolution condition yet globally pleiotropic in distant environments [75].

## 13.9 Common mistakes

- Saying that the theorem proves that mean fitness always increases [3].
- Treating a fall in mean fitness as a counter-example to the partial theorem, when the remainder Δ_E W̄ can be negative while VA(W)/W̄ stays positive (Figure 13.4a) [1, 92].
- Reading Fisher’s geometric model as a claim that the mutations which fix are the smallest beneficial ones, without Kimura’s fixation weight (Figure 13.3a) [94, 95].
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

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 13.6](../figures/external/P_darwin_cameron_1868.jpg)

**Figure 13.6.** Charles Darwin, photographed by Julia Margaret Cameron around 1868. Alfred Stieglitz Collection, Art Institute of Chicago; restored by Adam Cuerden. Source: Wikimedia Commons. Licence: Public domain.

![Figure 13.7](../figures/external/P_ch13_ronald_fisher_portrait_1953.jpg)

**Figure 13.7.** Ronald A. Fisher in 1953. He proposed the fundamental theorem of natural selection and the geometric model. Unknown photographer; Barr Smith Library, University of Adelaide. Source: Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Fisher_1953.jpg. Licence: Public domain.

![Figure 13.8](../figures/external/P_hms_beagle_conrad_martens.jpg)

**Figure 13.8.** HMS Beagle in the seaways of Tierra del Fuego, painted by Conrad Martens during the voyage of the Beagle (1831–1836). Source: Wikimedia Commons. Licence: Public domain.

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
88. Fisher RA (1930) The Genetical Theory of Natural Selection. Clarendon Press, Oxford. https://doi.org/10.5962/bhl.title.27468
89. Price GR (1970) Selection and Covariance. *Nature* 227:520-521. https://doi.org/10.1038/227520a0
90. Robertson A (1966) A mathematical model of the culling process in dairy cattle. *Animal Science* 8:95-108. https://doi.org/10.1017/S0003356100037752
91. Ewens WJ (1969) Mean Fitness Increases when Fitnesses are Additive. *Nature* 221:1076. https://doi.org/10.1038/2211076a0
92. Moran PAP (1963) On the nonexistence of adaptive topographies. *Annals of Human Genetics* 27:383-393. https://doi.org/10.1111/j.1469-1809.1963.tb01535.x
93. Karlin S (1975) General two-locus selection models: Some objectives, results and interpretations. *Theoretical Population Biology* 7:364-398. https://doi.org/10.1016/0040-5809(75)90025-8
94. Kimura M (1962) On the probability of fixation of mutant genes in a population. *Genetics* 47:713-719. https://doi.org/10.1093/genetics/47.6.713
95. Kimura M (1983) The Neutral Theory of Molecular Evolution. Cambridge University Press, Cambridge. https://doi.org/10.1017/CBO9780511623486
96. Lande R (1979) Quantitative Genetic Analysis of Multivariate Evolution, Applied to Brain: Body Size Allometry. *Evolution* 33:402-416. https://doi.org/10.2307/2407630
97. Lande R, Arnold SJ (1983) The Measurement of Selection on Correlated Characters. *Evolution* 37:1210-1226. https://doi.org/10.2307/2408842
98. Fisher RA (1941) Average excess and average effect of a gene substitution. *Annals of Eugenics* 11:53-63. https://doi.org/10.1111/j.1469-1809.1941.tb02272.x
99. Frank SA (1995) George Price’s contributions to evolutionary genetics. *Journal of Theoretical Biology* 175:373-388. https://doi.org/10.1006/jtbi.1995.0148
100. Bijma P (2020) The Price equation as a bridge between animal breeding and evolutionary biology. *Philosophical Transactions of the Royal Society B* 375:20190360. https://doi.org/10.1098/rstb.2019.0360
101. Morrissey MB, Kruuk LEB, Wilson AJ (2010) The danger of applying the breeder’s equation in observational studies of natural populations. *Journal of Evolutionary Biology* 23:2277-2288. https://doi.org/10.1111/j.1420-9101.2010.02084.x
102. Hereford J, Hansen TF, Houle D (2004) Comparing strengths of directional selection: how strong is strong? *Evolution* 58:2133-2143. https://doi.org/10.1111/j.0014-3820.2004.tb01592.x
103. Kruuk LEB, Clutton-Brock TH, Slate J, et al. (2000) Heritability of fitness in a wild mammal population. *Proceedings of the National Academy of Sciences* 97:698-703. https://doi.org/10.1073/pnas.97.2.698
104. Haldane JBS (1957) The cost of natural selection. *Journal of Genetics* 55:511-524. https://doi.org/10.1007/BF02984069
105. Barton NH, Partridge L (2000) Limits to natural selection. *BioEssays* 22:1075-1084. https://doi.org/10.1002/1521-1878(200012)22:12<1075::AID-BIES5>3.0.CO;2-M
106. Waxman D, Welch JJ (2005) Fisher’s Microscope and Haldane’s Ellipse. *The American Naturalist* 166:447-457. https://doi.org/10.1086/444404
107. Hartl DL, Taubes CH (1998) Towards a theory of evolutionary adaptation. *Genetica* 102-103:525-533. https://doi.org/10.1023/A:1017071901530
108. Gillespie JH (1984) Molecular Evolution Over the Mutational Landscape. *Evolution* 38:1116-1129. https://doi.org/10.1111/j.1558-5646.1984.tb00380.x
109. Orr HA (1999) The evolutionary genetics of adaptation: a simulation study. *Genetical Research* 74:207-214. https://doi.org/10.1017/S0016672399004164
110. Orr HA (2002) The population genetics of adaptation: the adaptation of DNA sequences. *Evolution* 56:1317-1330. https://doi.org/10.1111/j.0014-3820.2002.tb01446.x
111. Orr HA (2003) The Distribution of Fitness Effects Among Beneficial Mutations. *Genetics* 163:1519-1526. https://doi.org/10.1093/genetics/163.4.1519
112. Orr HA (2009) Fitness and its role in evolutionary genetics. *Nature Reviews Genetics* 10:531-539. https://doi.org/10.1038/nrg2603
113. Martin G (2014) Fisher’s Geometrical Model Emerges as a Property of Complex Integrated Phenotypic Networks. *Genetics* 197:237-255. https://doi.org/10.1534/genetics.113.160325
114. Weinreich DM, Watson RA, Chao L (2005) Perspective: Sign Epistasis and Genetic Constraint on Evolutionary Trajectories. *Evolution* 59:1165-1174. https://doi.org/10.1111/j.0014-3820.2005.tb01768.x
115. Weinreich DM, Delaney NF, DePristo MA, et al. (2006) Darwinian Evolution Can Follow Only Very Few Mutational Paths to Fitter Proteins. *Science* 312:111-114. https://doi.org/10.1126/science.1123539
116. Poelwijk FJ, Kiviet DJ, Weinreich DM, et al. (2007) Empirical fitness landscapes reveal accessible evolutionary paths. *Nature* 445:383-386. https://doi.org/10.1038/nature05451
117. de Visser JAGM, Krug J (2014) Empirical fitness landscapes and the predictability of evolution. *Nature Reviews Genetics* 15:480-490. https://doi.org/10.1038/nrg3744
118. Fragata I, Blanckaert A, Dias Louro MA, et al. (2019) Evolution in the light of fitness landscape theory. *Trends in Ecology & Evolution* 34:69-82. https://doi.org/10.1016/j.tree.2018.10.009
119. Phillips PC (2008) Epistasis — the essential role of gene interactions in the structure and evolution of genetic systems. *Nature Reviews Genetics* 9:855-867. https://doi.org/10.1038/nrg2452
120. Chou HH, Chiu HC, Delaney NF, et al. (2011) Diminishing Returns Epistasis Among Beneficial Mutations Decelerates Adaptation. *Science* 332:1190-1192. https://doi.org/10.1126/science.1203799
121. Khan AI, Dinh DM, Schneider D, et al. (2011) Negative Epistasis Between Beneficial Mutations in an Evolving Bacterial Population. *Science* 332:1193-1196. https://doi.org/10.1126/science.1203801
122. MacLean RC, Perron GG, Gardner A (2010) Diminishing Returns From Beneficial Mutations and Pervasive Epistasis Shape the Fitness Landscape for Rifampicin Resistance in Pseudomonas aeruginosa. *Genetics* 186:1345-1354. https://doi.org/10.1534/genetics.110.123083
123. Kryazhimskiy S, Rice DP, Jerison ER, et al. (2014) Global epistasis makes adaptation predictable despite sequence-level stochasticity. *Science* 344:1519-1522. https://doi.org/10.1126/science.1250939
124. Schoustra SE, Bataillon T, Gifford DR, et al. (2009) The Properties of Adaptive Walks in Evolving Populations of Fungus. *PLoS Biology* 7:e1000250. https://doi.org/10.1371/journal.pbio.1000250
125. Burch CL, Chao L (1999) Evolution by Small Steps and Rugged Landscapes in the RNA Virus φ6. *Genetics* 151:921-927. https://doi.org/10.1093/genetics/151.3.921
126. Sanjuán R, Moya A, Elena SF (2004) The distribution of fitness effects caused by single-nucleotide substitutions in an RNA virus. *Proceedings of the National Academy of Sciences* 101:8396-8401. https://doi.org/10.1073/pnas.0400146101
127. Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
128. Elena SF, Lenski RE (2003) Evolution experiments with microorganisms: the dynamics and genetic bases of adaptation. *Nature Reviews Genetics* 4:457-469. https://doi.org/10.1038/nrg1088
129. Tenaillon O, Rodríguez-Verdugo A, Gaut RL, et al. (2012) The Molecular Diversity of Adaptive Convergence. *Science* 335:457-461. https://doi.org/10.1126/science.1212986
130. Lang GI, Rice DP, Hickman MJ, et al. (2013) Pervasive genetic hitchhiking and clonal interference in forty evolving yeast populations. *Nature* 500:571-574. https://doi.org/10.1038/nature12344
131. Bank C, Hietpas RT, Jensen JD, et al. (2015) A Systematic Survey of an Intragenic Epistatic Landscape. *Molecular Biology and Evolution* 32:229-238. https://doi.org/10.1093/molbev/msu301
132. Kauffman S, Levin S (1987) Towards a general theory of adaptive walks on rugged landscapes. *Journal of Theoretical Biology* 128:11-45. https://doi.org/10.1016/S0022-5193(87)80029-2
133. Wagner GP, Altenberg L (1996) Perspective: Complex Adaptations and the Evolution of Evolvability. *Evolution* 50:967-976. https://doi.org/10.1111/j.1558-5646.1996.tb02339.x
134. Hansen TF (2003) Is modularity necessary for evolvability? Remarks on the relationship between pleiotropy and evolvability. *Biosystems* 69:83-94. https://doi.org/10.1016/S0303-2647(02)00132-6
135. Guillaume F, Otto SP (2012) Gene Functional Trade-Offs and the Evolution of Pleiotropy. *Genetics* 192:1389-1409. https://doi.org/10.1534/genetics.112.143214
136. Poon A, Otto SP (2000) Compensating for our load of mutations: freezing the meltdown of small populations. *Evolution* 54:1467-1479. https://doi.org/10.1111/j.0014-3820.2000.tb00693.x
137. Bataillon T, Zhang T, Kassen R (2011) Cost of Adaptation and Fitness Effects of Beneficial Mutations in Pseudomonas fluorescens. *Genetics* 189:939-949. https://doi.org/10.1534/genetics.111.130468
