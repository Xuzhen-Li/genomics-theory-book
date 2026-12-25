# Chapter 13. Fisher’s fundamental theorem and geometric model

**Status: Fundamental theorem Verified (as an exact statement about the change due to selection); geometric model Partly verified.** Read as Price and Ewens read it, the part of the change in mean fitness caused by natural selection equals the additive genetic variance in fitness. The theorem itself is a mathematical result. Field estimates from plants and animals now place that variance well above zero in many populations. The geometric model gets key patterns right: most mutations are harmful, larger mutations have a lower chance of benefit, and beneficial effects often approximate an exponential near an optimum. Its prediction of a heavy cost of complexity, along with its use as a general epistasis model, receives only partial support.

Related notes in this repository: [fisher-geometric-model](../../theories/fisher-geometric-model/THEORY.md), [orr-exponential-factors](../../theories/orr-exponential-factors/THEORY.md), [price-equation](../../theories/price-equation/THEORY.md), [rockman-qtn-versus-polygenes](../../theories/rockman-qtn-versus-polygenes/THEORY.md), [berg-coop-polygenic-adaptation](../../theories/berg-coop-polygenic-adaptation/THEORY.md), [infinitesimal-polygenic](../../theories/infinitesimal-polygenic/THEORY.md), [haldane-cost-of-selection](../../theories/haldane-cost-of-selection/THEORY.md), [fisher-fundamental-theorem](../../theories/fisher-fundamental-theorem/THEORY.md).

## 13.1 Statement and history

### 13.1.1 Statement of the theory

In *The Genetical Theory of Natural Selection* (1930), R. A. Fisher introduced two ideas that shaped adaptation genetics [88]. The first is the fundamental theorem of natural selection. In Fisher’s words: “The rate of increase in fitness of any organism at any time is equal to its genetic variance in fitness at that time.” Price, followed by Ewens, clarified that Fisher meant a partial change: replace genotypic fitnesses with their additive genetic values, hold those values fixed while allele frequencies shift, and measure the resulting change in mean fitness [1, 2, 41]. Everything else Fisher assigned to deterioration of the “environment”. Under this reading, the theorem requires no restrictive assumptions on mating system, fitness values or locus count, though it describes only that partial component [2]. Over one generation, selection’s partial change in mean absolute fitness equals VA(W)/W̄, where VA(W) is the additive genetic variance in absolute fitness and W̄ is mean absolute fitness [1]. Total mean fitness can still decline because environment, dominance and epistasis change simultaneously [4, 5].

That same partition follows from the Price equation. Let z denote a trait, w absolute fitness and Δz the offspring–parent difference; then W̄ Δz̄ = Cov(w, z) + E[w Δz] [89]. Setting z equal to fitness and retaining its additive component gives the partial change Δ_NS W̄ = VA(W)/W̄. Robertson’s secondary theorem states that evolutionary change in any trait equals its additive genetic covariance with relative fitness, Δz̄ = Cov_A(w/W̄, z) [90, 4]. When z is fitness itself, that covariance reduces to the additive variance of relative fitness, matching Fisher’s partial term. Assuming breeding values predict the selection differential converts the secondary theorem into the breeder’s equation and, across correlated traits, into Lande’s Δz̄ = Gβ [96, 97]. Fisher’s earlier split between average excess and average effect was the single-locus precursor to this additive accounting [98].

The second idea is a geometric model of adaptation. An organism sits as a point in a space of n independent traits with one optimum, and a mutation moves it a random step of size r. Very small steps improve fitness nearly 50% of the time, yet that chance drops steeply as r grows relative to distance from the optimum or as n rises (Figure 13.2). Fisher concluded that adaptation relies on mutations of very small effect. For a phenotype at distance d from the optimum, his large-n approximation sets the probability of benefit at 1 − Φ(x), where x = r√n/(2d) and Φ is the standard normal cumulative distribution function. At n = 2 the approximation is poor, and no step larger than 2d can be beneficial (Figure 13.2). In the calculation plotted for this chapter, Fisher’s formula returns P_ben = 0.4801 at x = 0.05, 0.1587 at x = 1 and 0.0228 at x = 2 (Figure 13.3).

Kimura’s revision adds fixation. In a large population, a new beneficial mutation with advantage s fixes with probability roughly 2s, so most small beneficial mutations are lost [94, 95]. Weighting each mutation by min(1, 2s) moves adaptive contributions away from the smallest jumps. In a 20-trait simulation with fitness exp(−z²/2) starting at distance 1 from the optimum, expected contribution peaks at intermediate scaled size x = 0.682, reaching 0.02156 where the probability of benefit is 0.2575 (Figure 13.3a). That same geometry creates a cost of complexity: at fixed mutation size r/d = 0.40, simulated probability of benefit drops from 0.4330 at n = 2 to 0.2748 at n = 10 and 0.0820 at n = 50 (Figure 13.3b).

![Figure 13.3](../figures/ch13/fig13_3_kimura_fixation_cost_complexity.png)

**Figure 13.3.** Fisher’s geometric model after Kimura’s fixation weighting, and the cost of complexity. (a) Probability that a random mutation is beneficial against the scaled size x = r√n/(2d). The black curve is Fisher’s large-n result 1 − Φ(x); blue points are 20,000 mutations at each x in n = 20 dimensions. The orange curve is the expected contribution E[min(1, 2s)] when fitness is exp(−z²/2) and the phenotype starts at distance 1 from the optimum. That contribution peaks at x = 0.682, where it equals 0.02156 and the simulated probability of benefit is 0.2575. Fisher’s formula gives 0.4801 at x = 0.05, 0.1587 at x = 1 and 0.0228 at x = 2. (b) Simulated probability of benefit against the number of traits n for three fixed mutation sizes, 20,000 mutations per point. At r/d = 0.40 the probability falls from 0.4330 at n = 2 to 0.2748 at n = 10 and 0.0820 at n = 50. Made with [`scripts/fig13_3_kimura_fixation_cost_complexity.py`](../scripts/fig13_3_kimura_fixation_cost_complexity.py), seed 20261126.

### 13.1.2 History and key papers

For decades, Fisher’s derivation and intended meaning puzzled geneticists. Mean fitness obviously does not always climb [1]. Moran proved that with two epistatic loci, no adaptive topography need exist for mean fitness to ascend, and mean fitness can drop even under constant genotypic fitnesses [92]. Ewens confirmed that mean fitness increases when fitnesses are additive, which is the exact slice isolated by the partial theorem [91]. Karlin’s two-locus review documented the same divergence once recombination and epistasis enter [93]. In 1989, Ewens offered an interpretation under which the theorem stays mathematically correct despite multi-locus declines in mean fitness, while judging its biological value lower than Fisher claimed [41]. Frank and Slatkin added that the textbook slogan that mean fitness always rises misreads Fisher, a confusion rooted partly in the clash between Fisher’s and Wright’s evolutionary views [3].

Later work connected these threads through the Price equation. Frank derived Fisher’s theorem from the Price equation and linked it to Robertson’s covariance theorem, the Lande–Arnold regression analysis of selection and Hamilton’s rule [4, 99]. Queller went further, calling the Price equation the most fundamental theorem of evolution because it yields Fisher’s fundamental theorem, Fisher’s average-excess equation, Robertson’s secondary theorem of natural selection and the breeder’s equation alike [38]. Bijma framed that same Robertson–Price identity as the bridge joining animal breeding to evolutionary biology [100]. Morrissey, Kruuk and Wilson cautioned that the breeder’s equation requires a causal interpretation observational field data seldom provide, making the Robertson–Price identity the safer empirical statement [101]. Placing the theorem back inside Fisher’s full fitness model with environmental deterioration and density dependence, Grafen proved that it addresses only directional selection on underlying traits, leaving stabilising selection and new mutational variance to further terms [5]. Earlier, in 2015, Grafen had derived the theorem from a non-genetic definition of reproductive value and individual contributions to demographic population size [37].

Drift alters the geometric picture as well. Most tiny beneficial mutations are lost before fixing [6], so fixed steps run larger than Fisher expected. Tracking an entire adaptive walk towards an optimum, Orr demonstrated that fixed substitution effects decline roughly exponentially, with a few large steps and many small ones, a pattern insensitive to both the fitness function and the mutation-effect distribution [7, 8]. Orr also computed the rate of adaptation: when mutation size stays fixed, complex organisms with more independent traits adapt much more slowly, at least as steeply as 1/n, imposing a cost of complexity heavier than Fisher had anticipated [9].

## 13.2 What the theory predicts

### 13.2.1 The rate of adaptation is set by the additive variance in fitness

In one generation, selection’s change in mean absolute fitness equals VA(W)/W̄, where VA(W) is the additive genetic variance in absolute fitness [1, 10]. Overall mean fitness can still decline because environment, dominance and epistasis shift concurrently [4, 5]. Total change therefore splits as ΔW̄ = VA(W)/W̄ + Δ_E W̄, with the remainder gathering dominance, epistasis, recombination, frequency dependence, density dependence and any external shift in fitnesses [1, 5, 41]. VA(W)/W̄ cannot be negative. Whenever mean fitness falls, the remainder carries the entire drop.

Figure 13.4a works through that split. Two haploid loci recombine freely. Haplotype fitnesses are AB 1.00, Ab 1.25, aB 1.25 and ab 0.85, with starting frequencies 0.05, 0.45, 0.45 and 0.05, placing the two beneficial single mutants at high frequency in repulsion. Mean fitness begins at 1.2175. One generation later it drops by 0.060637 to 1.156863, while the partial term VA/W̄ starts at 0.000462 and stays positive throughout. By generation 12, mean fitness reaches 1.116982. Recombination breaks apart the high-fitness single mutants and generates the low-fitness double mutant, making the environmental remainder negative and larger than the partial gain. Identical arithmetic holds under frequency- or density-dependent fitnesses: selection raises the additive term even as mean fitness drops [5, 92, 93].

![Figure 13.4](../figures/ch13/fig13_4_ftns_split_orr_steps.png)

**Figure 13.4.** The Price–Ewens split and the decline of fixed steps. (a) A haploid two-locus population with free recombination. Fitnesses are AB 1.00, Ab 1.25, aB 1.25 and ab 0.85; starting frequencies are 0.05, 0.45, 0.45 and 0.05. Mean fitness falls from 1.2175 to 1.156863 in the first generation, a drop of 0.060637, while the partial change VA/W̄ starts at 0.000462 and remains positive. At generation 12 mean fitness is 1.116982. (b) Mean fitness advantage of the mutation fixed at each step of 800 adaptive walks in 12 dimensions. The mean falls from 0.09041 at step 1 to 0.01590 at step 10. (c) The 7,996 pooled fixed advantages, mean 0.04551 and median 0.03113, with an exponential density of the same mean. Made with [`scripts/fig13_4_ftns_split_orr_steps.py`](../scripts/fig13_4_ftns_split_orr_steps.py), seed 20261126.

### 13.2.2 Most mutations are harmful, and large ones are rarely beneficial

In the geometric model, a random mutation in a population at distance d from the optimum is beneficial with probability about 1 − Φ(x), where x = r√n/(2d) (Figure 13.2). Large jumps almost always overshoot. Applying Kimura’s fixation weight min(1, 2s) shifts the mutations that actually drive adaptation towards intermediate sizes (Figure 13.3a) [94, 95]. In a 2014 review, Bataillon and Bailey observed that phenotypic fitness-surface models predict the fitness-effect distribution of all mutations from initial adaptation level and stabilising selection strength [65]. Waxman and Welch demonstrated that unequal selection across traits deforms Fisher’s sphere into Haldane’s ellipse without altering the qualitative drop in benefit probability with mutation size [106]. Placing the same geometric mutation scheme in mutation–selection–drift equilibrium, Hartl and Taubes obtained a mean absolute deviation from the optimum that scales with the square root of n [107]. Poon and Otto applied a related compensatory argument to small populations, where beneficial mutations can offset the fixation of deleterious ones [136].

![Figure 13.5](../figures/ch13/fig13_5_fisher_geometric_model_adaptive_walk.png)

**Figure 13.5. Fisher’s geometric model: mutation size, pleiotropy, and the adaptive walk.** (a) Random pleiotropic mutations in a two-trait phenotype space. The population is at the current phenotype P, which lies a distance z from the fitness optimum O (the chapter writes this distance as d). A mutation is beneficial if it lands inside the circle of radius z centred on O, because it then moves the phenotype closer to O. Very small random mutations (r ≪ z, the small circle around P) land inside that beneficial zone about half the time. Large mutations with r > 2z (the outer dashed circle around P) overshoot the optimum in every direction and are always deleterious, so none of them is beneficial [8, 22]. As the number of traits n rises, the chance that a mutation of a given size is beneficial falls sharply [9]. (b) An adaptive walk from an ancestral phenotype toward O follows Orr’s roughly exponential pattern of step sizes: the first steps, far from the optimum, can be large, and later steps become progressively smaller fine-tuning steps as the optimum is approached, because pleiotropy makes large leaps risky near the optimum [7, 8]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [7, 8, 9, 22].

### 13.2.3 Fixed effects are roughly exponential

During an adaptive walk to a fixed optimum, fixed factors have a roughly exponential distribution of phenotypic effect [7]. Related models yield similar behaviour. Gillespie’s mutational model likewise treats adaptation as successive fixation of extreme draws from the mutation-effect distribution [108]. Orr’s simulation of the geometric walk reproduced that decline across successive factors [109]. He subsequently modelled DNA-sequence adaptation as a walk drawing beneficial steps from the extreme tail of the effect distribution [110], and derived the distribution of fitness effects among beneficial mutations [111]. Experimentally, Bataillon, Zhang and Kassen measured the cost of adaptation and beneficial mutation effects in *Pseudomonas fluorescens* [137].

Analytical extensions sharpened these predictions. In 2006, Orr proved that rare beneficial mutations in the model are asymptotically exponential [48]. Near an optimum under stabilising selection, Martin and Lenormand derived beta distributions for both beneficial and fixed effects, recovering the exponential as a subcase [49]. Martin later derived the isotropic geometric model as a local approximation to a complex phenotypic network [113].

Figure 13.4b–c tracks 800 walks in 12 dimensions from distance 1, using half-normal mutation lengths of scale 0.35 and fixation probability min(1, 2s). Fixed advantages shrink steadily across steps. Mean advantage drops from 0.09041 at step 1 to 0.01590 by step 10. Pooled across all 7,996 fixed steps, the mean advantage is 0.04551 and the median 0.03113. An exponential density matching that mean (rate 21.9736) tracks the right-skewed histogram closely without coinciding with it (Figure 13.4c).

### 13.2.4 Complexity costs

Adaptation slows as the number of independent traits n grows [9]. That slowdown defines the cost of complexity. Holding mutation size fixed, Orr’s bound falls at least as steeply as 1/n, because rising n shrinks both the probability of benefit and the useful component of each beneficial step [9]. Figure 13.3b illustrates the first effect: at r/d = 0.80, simulated benefit probability drops from 0.3674 at n = 2 to 0.0020 at n = 50. Haldane’s earlier cost of selection captures a separate constraint, counting the selective deaths required to substitute an allele [104]. Barton and Partridge reviewed both constraints alongside linkage and the supply of useful variation [105].

### 13.2.5 Epistasis follows from geometry

Fitness is a curved function of phenotype. Two mutations that help individually can therefore yield less benefit together, or turn harmful, with the sign of epistasis set by distance to the optimum [11]. Close to the optimum, beneficial mutations typically exhibit diminishing-returns epistasis; when one step pushes a trait past the optimum, combinations produce sign epistasis [11, 114]. Martin and Lenormand’s shifted distributions predict an accompanying dominance shift: as background fitness climbs, beneficial mutations become less dominant while deleterious ones become more dominant [21, 49]. Using a 2009 phenotypic model, Gros and colleagues demonstrated that selection can favour either positive or negative epistasis depending on organismal complexity and the balance between selection efficiency and drift [50].

### 13.2.6 Hybrid fitness

The same geometric surface extends to crosses. It predicts heterosis in crosses between inbred lines, hybrid breakdown in later generations and Haldane’s rule [12, 13].

## 13.3 Evidence for

### 13.3.1 The theorem as mathematics

Once the partial change is defined, the theorem is beyond dispute. Price, Ewens, Lessard, Frank and Grafen have all proved it under very general conditions [1, 2, 4, 5].

### 13.3.2 Additive variance in fitness is real and often large

Wild populations often carry measurable additive variance in fitness. In the partridge pea *Chamaecrista fasciculata*, Sheth and colleagues detected substantial VA(W) for ongoing adaptation both at the home site and outside the species range, alongside genotype-by-environment interaction [14]. Across three pedigreed wild populations of the same species tracked for three years, Kulbaba and colleagues estimated significant VA(W) in every population and year, predicting mean fitness gains of 0.83 to 6.12 seeds per individual and evolutionary rescue in two declining populations [15]. Analysing 19 long-term datasets on wild birds and mammals, Bonnet and colleagues established that additive variance in relative fitness is often substantial, averaging twice the values in earlier studies [16]. Older compilations placed per-generation fitness gains from selection at 0.1–30%, typically 1–10% [17], whereas recent estimates built from additive variance in fitness nearly always stay below 20% and usually below 10% [18].

### 13.3.3 Beneficial mutations behave as the geometric model expects in microbes

Microbial evolution experiments supply the most direct tests of the geometric model. In 60 *Escherichia coli* populations compensating for an antibiotic-resistance cost, beneficial mutations arose at roughly 10⁻⁵ per genome per generation, with mean effects scaling with distance to the optimum as predicted [19]. Tracking adaptive walks in *Aspergillus nidulans*, Schoustra and colleagues observed short walks with shrinking successive gains, matching approach towards an optimum [124]. Burch and Chao recorded small-step adaptation in RNA phage φ6 across a rugged fitness surface [125]. Advantageous mutations remain a minority. Measuring the distribution of fitness effects of single-nucleotide substitutions in vesicular stomatitis virus, Sanjuán, Moya and Elena saw beneficial effects in the minority [126], matching Eyre-Walker and Keightley’s review concluding that advantageous mutations are rare compared with deleterious ones [127]. Elena and Lenski summarised microbial evolution experiments as rapid adaptation with frequent gene-level parallelism [128].

Larger replicated experiments filled in epistasis and tail distributions. Evolving 115 *E. coli* populations at 42.2 °C, Tenaillon and colleagues observed convergence across genes and protein complexes, with epistasis separating at least two adaptive routes [129]. Across 40 evolving yeast populations, Lang and colleagues documented pervasive hitchhiking and clonal interference [130]. Bank, Hietpas, Jensen and Bolon surveyed an intragenic fitness surface and measured widespread epistasis among amino-acid replacements [131]. In *Pseudomonas aeruginosa*, beneficial rifampicin-resistance mutations followed an exponential distribution whenever the wild type started at moderate or high fitness [20]. Fixed beneficial mutations display a positive mode because drift and clonal interference eliminate most tiny-effect steps [6]. Across environments, beneficial effects among 665 single-step *Pseudomonas fluorescens* mutations were indistinguishable from an exponential [62]. When lineage competition was minimised in *E. coli*, beneficial mutations arose at order 10⁻⁵ per genome per generation with a 1% mean selective advantage [64].

### 13.3.4 Few traits in practice

Effective dimensionality runs far below gene count. Under arbitrary interactions among traits, mutation-effect distributions resemble geometric models with far fewer independent traits; comparing species with different gene counts, mutations tend to be more deleterious, less variable and less skewed in more complex organisms, matching the predicted direction though the gaps stay modest [21]. Tenaillon summarised both the qualitative and quantitative backing from experimental evolution [22]. Linking equilibrium drift load to phenotypic complexity, Tenaillon and colleagues also compared bacteriophage X174 and vesicular stomatitis virus using viral evolution data [55].

### 13.3.5 Hybrids

Geometric fitness surfaces fit empirical hybrid data well. Models matching those in Figure 13.1 fitted genomic data from *Mytilus* mussels and published datasets from *Zea*, *Populus*, *Senecio*, *Mus*, *Teleogryllus* and *Drosophila*, capturing heterosis in inbred maize crosses [13].

## 13.4 Evidence against, and difficulties

### 13.4.1 The theorem is easy to misread

The theorem never states that mean fitness always rises. Its partial change cannot be observed directly because Fisher’s “environment” term absorbs the population’s effects on itself [3, 5]. Figure 13.4a gives a clean numerical check: the partial term stays positive while mean fitness falls by 0.060637 in the first generation. Okasha contended that the theorem’s biological significance remains unsettled and hinges on accepting Fisher’s non-standard definition of environmental change [39]. Frequency-dependent selection produces the same qualitative split whenever the allele frequency favoured by selection differs from the frequency that maximises mean fitness [5, 93]. The textbook claim that evolution maximises fitness does not follow from the theorem [3, 92].

### 13.4.2 Measuring VA(W) is hard

Estimating VA(W) accurately in nature is difficult. Shaw and Shaw attributed the scarcity of field estimates to two factors: a widespread prior belief that VA(W) is negligible, and severe statistical obstacles to estimation [10]. Bonnet and colleagues added that most published estimates rest on Gaussian assumptions ill-suited to fitness data; their simulations verified a log-normal analogue in which between-generation change in mean relative fitness exceeds the latent additive variance [43].

### 13.4.3 The cost of complexity is not clearly seen

The predicted cost of complexity rarely stands out in nature. Welch and Waxman calculated that modular pleiotropy softens Orr’s cost only slightly, yet empirical evidence either for or against that cost remains sparse [23]. Across species differing widely in complexity, Martin and Lenormand detected only limited shifts in mutation effects [21]. In mice, most skeletal QTLs affected few traits while per-trait effect size rose with pleiotropy, suggesting no cost of complexity [57]. Wagner and Altenberg argued that complex adaptation demands a genotype–phenotype map able to alter one function without disrupting others [133]. Asking whether modularity is required for evolvability, Hansen concluded that intermediate integration can outperform both universal pleiotropy and complete independence [134]. Modelling the evolution of pleiotropy directly, Guillaume and Otto saw genes specialise when joint functions create strong trade-offs [135]. An isotropic Gaussian fitness surface and universal pleiotropy are sufficient modelling assumptions, not conditions every real organism satisfies [106, 113].

### 13.4.4 Not all distributions are exponential

Exponential tails do not fit every system. When the wild type started far from the optimum, beneficial mutations in *P. aeruginosa* skewed towards large effects, a pattern driven by the biochemistry of rifampicin binding, not population genetic theory [20]. Studying two viruses, Rokyta and colleagues rejected an exponential tail in favour of a right-truncated distribution with an upper bound, measuring beneficial fitness effects consistent with a uniform distribution [63].

### 13.4.5 Epistasis depends on details

Epistasis is widespread on empirical fitness surfaces, yet details govern its form. Fitness measure, chosen mutations and environment all change what is observed [24]. Near an optimum, the geometric model spontaneously generates rough fitness surfaces with sign epistasis; that flexibility lets it fit many patterns and weakens falsifiability [11]. Weinreich, Watson and Chao defined sign epistasis as a reversal in the sign of a mutation’s effect across backgrounds, proving that it blocks some shortest routes to a high-fitness genotype [114]. In β-lactamase, Weinreich and colleagues identified only a few selectively accessible mutational paths towards a fitter allele [115], whereas Poelwijk and colleagues reconstructed an empirical fitness map offering several accessible routes [116]. Reviewing empirical fitness surfaces, De Visser and Krug reported that ruggedness and diminishing returns are both common, ruling out a single smooth peak as the general case [117]. Fragata and colleagues integrated those empirical findings into broader fitness-surface theory [118], while Phillips framed epistasis as a structural property of genetic systems, not a residual left over from an additive model [119].

Diminishing returns appear repeatedly in evolving microbes. Both Chou and colleagues and Khan and colleagues measured diminishing-returns epistasis among beneficial mutations in microbial populations [120, 121], and MacLean, Perron and Gardner recorded the same pattern for rifampicin resistance in *Pseudomonas aeruginosa* [122]. Kryazhimskiy and colleagues demonstrated that global epistasis keeps fitness gains predictable even when replicate lines accumulate different mutations [123]. Outside Fisher’s framework, Kauffman and Levin’s NK model offers a discrete rugged alternative: adaptation traverses a surface whose ruggedness depends on the number of interacting sites, not distance from a phenotypic optimum [132]. Meanwhile, empirical variance-component compilations across traits and species show that additive variance still accounts for over half, and often close to 100%, of total genetic variance despite pervasive gene-level interactions [46].

### 13.4.6 Moving optima

Real environmental optima seldom sit still. Under environmental change, the distribution of fixed effects depends on the rate of change relative to the population’s adaptive potential, beyond the fitness surface alone [25]. Extending Fisher’s model to multiple environmental peaks, Martin and Lenormand established that substitution and adaptation rates in a high-migration, two-habitat metapopulation depend heavily on the geometry of the phenotype–fitness surface [52].

### 13.4.7 Large or small effects?

Published causal variants skew towards large effects. Roughly 22% of 331 identified evolutionary changes are cis-regulatory [26]. Rockman countered that these easily discovered alleles are unrepresentative, and that evolution frequently advances via many small-effect variants [27]. Selection experiments reinforce that view: sexual *Drosophila* selected for over 600 generations adapted without classic sweeps of new advantageous mutations [28].

## 13.5 Status and reasoning

### 13.5.1 Status label and its reasons

**Fundamental theorem: verified as an exact result; geometric model: partly verified.** Stated properly as selection’s partial change, the theorem is an exact mathematical identity [1, 2, 5]. Its core quantity, VA(W), can be measured and frequently lies well above zero in wild plants and animals [15, 16]. The geometric model is a productive approximation. Its predictions for beneficial mutation fractions, effect distributions near an optimum and hybrid fitness align with microbial and cross data [13, 19, 20], whereas the cost of complexity and exponential fixed factors gain only partial backing [20, 21, 23].

### 13.5.2 What would change the verdict

No empirical result can overturn the fundamental theorem’s Verified grade as a mathematical identity. Any mismatch means the partial change was mismeasured. Practical utility is another matter: Shaw and Shaw attributed the shortage of VA(W) estimates to severe statistical barriers [10], and Fisher’s “environment” term folds in the population’s own effects [3, 5]. If those statistical hurdles persist, the theorem’s applied standing could weaken. Frank clarified that criticism of Price-equation applications targets dropping the second evolutionary component, not the mathematical equivalence itself [36]. For the geometric model, falsification would follow if beneficial mutation rates and effects showed no dependence on distance to the optimum or no tie to pleiotropy; so far, the cost of complexity stays elusive [21, 23], and the model’s flexibility makes clean falsification hard [11].

## 13.6 Plants, crops and grapevine

### 13.6.1 Wild plants

The strongest direct plant estimates of VA(W) come from *Chamaecrista fasciculata*. Significant additive variance for lifetime fitness appeared across populations, years and field sites [14, 15]. Whole-genome field experiments confirm strong selection as well: across 517 *Arabidopsis thaliana* lines grown under varying rainfall in Spain and Germany, selection peaked at the hot, dry site, killing 63% of lines and shifting allele frequencies at roughly 5% of genome-wide variants [29].

### 13.6.2 Maize domestication

The teosinte branched1 (tb1) locus is a major QTL for apical dominance. Maize alleles express at twice the level of teosinte alleles [30], driven by an enhancer-like Hopscotch transposon insertion predating domestication by at least 10,000 years, meaning selection used standing variation [31]. Large-effect loci like tb1 resemble the opening steps of an adaptive walk. Across 18 domestication traits, landraces display lower heritabilities than teosinte and suffered steeper losses in additive than in dominance variance [32].

### 13.6.3 Heterosis

The geometric model also accounts for crop heterosis. Simon and colleagues fitted it successfully to published yield data from inbred maize crosses [13].

### 13.6.4 Grapevine and clonal perennials

The theorem applies to sexual generations. Clonally propagated grapevine cultivars experience no generation-to-generation response, confining selection primarily to rare seedling generations arising from crosses among a few elite cultivars linked in a dense pedigree network [33]. Cultivated grapes harbour more heterozygous deleterious mutations than wild grapes, partly because clonal propagation shelters recessive alleles [34]. In geometric terms, a successful heterozygous cultivar sits near an optimum, whereas its selfed or seedling progeny disperse further away.

## 13.7 How to test it with public data

### 13.7.1 Data

Three kinds of public dataset fit these tests. Suitable sources include pedigreed field studies tracking lifetime fitness (seed set and survival), such as published *Chamaecrista* records [15], genome-wide selection experiments like the *Arabidopsis* rainfall trial [29], and single- plus double-mutant fitness assays from microbial experimental evolution [19, 24].

### 13.7.2 Tools

Standard software covers every step. Aster models or animal models (MCMCglmm, ASReml, brms) estimate VA(W) [10, 16]; polyDFE and comparable packages infer distributions of fitness effects; simple numerical scripts simulate the geometric model.

### 13.7.3 Analysis

1. Estimate VA(W) and W̄ to predict selection’s partial change VA(W)/W̄, then compare with observed change. Any gap sits in the remainder Δ_E W̄. The partial theorem has not failed [10, 1].
2. Fit the geometric model to single- and double-mutant fitnesses. This estimates effective dimensionality n and distance to the optimum [11, 22].
3. Test the fixed-effect tail directly. Compare effect sizes of fixed substitutions in adapting lines against an exponential distribution [7].

Three repository scripts reproduce the chapter plots. [`scripts/ch13_fisher_geometric_figures.py`](../scripts/ch13_fisher_geometric_figures.py) compares Fisher’s formula with simulated mutations (Figure 13.2); [`scripts/fig13_3_kimura_fixation_cost_complexity.py`](../scripts/fig13_3_kimura_fixation_cost_complexity.py) adds Kimura’s fixation weight and the cost of complexity (Figure 13.3); [`scripts/fig13_4_ftns_split_orr_steps.py`](../scripts/fig13_4_ftns_split_orr_steps.py) computes the two-locus split and adaptive-walk steps (Figure 13.4).

Field analyses carry three measurement caveats. Hereford, Hansen and Houle demonstrated that unstandardised selection gradients resist comparison across studies, one reason measured VA(W) need not equal realised fitness change [102]. Kruuk and colleagues estimated low fitness heritability in wild red deer, showing that VA(W) can stay small even when fitness varies [103]. Reviewing fitness definitions for such calculations, Orr stressed that the right fitness metric depends on life cycle [112].

### 13.7.4 What would break the theory

Nothing empirical can break the fundamental theorem. Because it is a mathematical identity, a discrepancy implies the partial change was measured wrongly. Falsifying the geometric model requires showing either that beneficial mutation rates and effects do not vary with distance to the optimum, or that pleiotropy bears no relation to mutation effects.

## 13.8 Recent discoveries, 2015–2026

### 13.8.1 Effect-size distributions in saturated GWAS and the geometric model

In 1998, Orr established that substitutions fixed during an adaptive walk to a fixed optimum in Fisher’s geometric model follow a roughly exponential phenotypic effect distribution [7]. Massive human GWAS now offer a contrasting dataset. Across 5.4 million individuals of diverse ancestries, Yengo and colleagues mapped 12,111 independent single-nucleotide polymorphisms (SNPs) for human height that capture nearly all common SNP-based heritability, clustered within 7,209 segments spanning roughly 21% of the genome [78]. Out of sample, those 12,111 SNPs account for 40% of phenotypic variance in European-ancestry cohorts (45% for all HapMap 3 SNPs), dropping to roughly 10–20% (14–24% for HapMap 3) in other ancestries where mapping stays unsaturated [78]. Using whole-genome sequences from 25,465 unrelated European-ancestry individuals, Wainschtein and colleagues estimated heritability at 0.68 (standard error 0.10) for height and 0.30 (standard error 0.10) for body mass index, enriched in low-frequency, low-linkage-disequilibrium, and especially protein-altering variants, consistent with negative selection [79].

Biobank-scale cohorts point to negative and stabilising selection. Across 28 human complex traits in the UK Biobank (N = 126,752), Zeng and colleagues detected significant (P < 0.05/28) selection signatures in 23 traits, with effect sizes and allele frequencies matching negative selection [80]. Analysing 33 traits (average N = 361k), O’Connor and colleagues measured heritability distributed ∼4× more evenly across common than low-frequency SNPs, proposing that negative selection removes large-effect variants in critical regions and flattens common-variant signals [81]. Separately, Boyle and colleagues proposed an “omnigenic” model in which interconnected regulatory networks allow genes outside core pathways to account for most heritability [84]. Simons and colleagues modelled genetic architecture under multidimensional stabilising selection, reporting that its predicted single-parameter GWAS-variance distribution fitted height and body mass index data well [82], while Hayward and Sella modelled polygenic adaptation after an optimum shift as rapid small frequency shifts followed by prolonged stabilising selection [86]. Comparing these architectures shaped by negative and stabilising selection against Fisher’s exponential fixed-effect prediction clarifies when adaptation proceeds by polygenic shifts and when by discrete fixed steps.

### 13.8.2 Long-term experimental evolution of adaptation

Adaptation can run for tens of thousands of generations without stopping. In 2013, Wiser and colleagues reported that after 50,000 generations over 20 years in a constant environment, fitness gains in *Escherichia coli* populations from the Long-Term Evolution Experiment showed no plateau, tracking instead a power-law curve governed by epistasis and clonal interference [68]. Sequencing 264 complete genomes across those 12 *E. coli* populations over 50,000 generations, Tenaillon and colleagues observed that lines keeping the ancestral mutation rate matched a model where most fixed mutations are beneficial, the beneficial fraction drops as fitness rises, and neutral mutations accumulate steadily [77]. Metagenomic sequencing every 500 generations through 60,000 generations in those 12 populations led Good and colleagues to document persistent competition among beneficial variants, spontaneous quasi-stable coexistence in most populations, and shifting targets of selection as epistasis and historical contingency altered gene-level selection [69].

Fitter starting genotypes adapt more slowly. Re-analysing microbial evolution datasets across viruses, bacteria and yeast, Couce and Tenaillon established a consistent inverse relation between adaptability and initial fitness [71]. In *E. coli* populations launched along a single trajectory, Wünsche and colleagues traced declining adaptability primarily to negative interactions shrinking beneficial effect sizes, altering effect magnitude more strongly than the identity of available mutations [72]. In budding yeast, however, Bakerlee and colleagues built all combinations of 10 missense mutations across six environments, demonstrating that global fitness-correlated trends arise from specific idiosyncratic interactions [76]. Tracking 205 *Saccharomyces cerevisiae* populations (124 haploid and 81 diploid) over roughly 10,000 generations in three environments, Johnson and colleagues likewise saw repeatable declining adaptability and historical contingency, yet neither the long-term coexistence nor the strongly elevated mutation rates seen in *E. coli* [73]. Assaying hundreds of adaptive yeast mutants across subtle environmental shifts, Kinsler and colleagues concluded that adaptive mutations act as locally modular near their evolution condition yet globally pleiotropic in distant environments [75].

## 13.9 Common mistakes

- Claiming the theorem proves mean fitness always rises [3].
- Treating a mean-fitness drop as a counter-example to the partial theorem. The remainder Δ_E W̄ can be negative while VA(W)/W̄ stays positive (Figure 13.4a) [1, 92].
- Dropping Kimura’s fixation weight. Doing so misreads Fisher’s geometric model as predicting fixation of the tiniest beneficial steps (Figure 13.3a) [94, 95].
- Confusing additive variance in a trait with additive variance in fitness.
- Mistaking fixed factors’ exponential distribution for that of new mutations [7].
- Published causal alleles skew towards large effects. That bias does not measure their evolutionary role [27].
- Equating gene count with complexity n in the geometric model [21].

## 13.10 Open questions

### 13.10.1 How variable is VA(W) between years and sites, and how much does it predict the real change in mean fitness?

Field estimates in *Chamaecrista fasciculata* detected significant VA(W) across three populations and three years [15], whereas recent estimates put the per-generation change in mean fitness from additive variance in fitness nearly always below 20% and usually below 10% [18]. Yet wild populations often fail to match predicted responses. Authors attribute that gap to statistical parameter-estimation problems and biological mechanisms that interfere with the response [44]; many estimates also rest on Gaussian assumptions ill-suited to fitness data [43].

### 13.10.2 What is the effective number of traits n for real organisms, and does it differ between plants and animals?

Effective trait count n remains hard to pin down. In Orr’s model, the cost of complexity scales with independent trait number n [9], yet Martin and Lenormand observed only modest shifts in mutation effects across species with different gene counts [21]. Lourenço and colleagues proved that conflicting complexity estimates are expected whenever universal pleiotropy fails: mutation-accumulation experiments capture only mean traits affected per mutation, whereas drift load reflects total trait number [54].

### 13.10.3 When do large-effect alleles, such as domestication QTL, dominate adaptation, and when do many small-effect variants?

The balance between large-effect alleles and polygenic variants remains open [27, 35]. Rockman argued that easily discovered large-effect alleles are unrepresentative, with evolution frequently proceeding through many small-effect variants [27]. Human height illustrates the polygenic pole. There, 12,111 independent common SNPs capture nearly all common-variant heritability [78], whole-genome sequences point to rare variants as a major source of remaining heritability [79], and Barghi and colleagues flagged locus heterogeneity and non-parallelism across replicate populations as signatures of polygenic adaptation [87].

### 13.10.4 Can the geometric model predict heterosis and inbreeding depression in clonal crops such as grapevine?

Geometric models already fit several sexual cross datasets. Simon and colleagues fitted Fisher’s geometric model to hybrid fitness and heterosis across multiple empirical studies, including inbred maize crosses [13]. Clonal crops add complications: cultivated grapes carry more heterozygous deleterious mutations than wild grapes, in part because clonal propagation shelters recessive alleles [34]. Fitting geometric fitness surfaces to cross-progeny and selfed-seedling data offers a direct test of heterosis and inbreeding depression across clonal perennial pedigrees.

### 13.10.5 Is the effect-size distribution of adaptive mutations exponential as the geometric model says?

Under Fisher’s geometric model, fixed substitutions along an adaptive walk follow a roughly exponential phenotypic effect distribution [7], and rare beneficial mutations are asymptotically exponential [48]. Near an optimum under stabilising selection, Martin and Lenormand derived beta distributions for beneficial and fixed effects, recovering the exponential as a subcase when a moderate to large number of weakly correlated traits experience selection [49]. Empirical datasets split sharply. Beneficial effects in *Pseudomonas fluorescens* were indistinguishable from an exponential [62], whereas in two viruses an exponential tail was rejected in favour of a right-truncated distribution with beneficial effects consistent with a uniform distribution [63]. In humans, height GWAS implicate 12,111 common SNPs [78], while UK Biobank analyses detect negative-selection signatures across 23 traits [80].

### 13.10.6 How many effective dimensions does a phenotype have, given pleiotropy?

In Orr’s model, adaptation slows as independent trait number n rises [9], and some authors have suggested that pleiotropy can impede evolutionary progress through a cost of complexity [57]. Empirical estimates pull in opposite directions. Mouse skeletal QTLs [57] and yeast, nematode and mouse deletion mutants [56] reported restricted pleiotropy, leading Wagner and Zhang to conclude that quantitative estimates favour variational modularity over universal pleiotropy [58]. By contrast, Hill and Zhang proved that models assigning variable pleiotropic effects across all traits can produce apparent modularity depending on significance thresholds [59], while Paaby and Rockman pointed out that disparate definitions of pleiotropy hamper empirical tests [60]. In yeast, Kinsler and colleagues offered a middle view: adaptive mutations appear locally modular near their evolution condition yet globally pleiotropic in distant environments [75].

### 13.10.7 Is any empirical use of the partial-change reading of the fundamental theorem possible?

Read as selection’s partial change in mean fitness, Fisher’s fundamental theorem is mathematically exact [1, 2], and Grafen argued that it quantifies natural selection in a Mendelian system [37]. Field studies measure substantial additive genetic variance in relative fitness across wild animals [16], and variance-component surveys confirm that additive variance typically exceeds half of total genetic variance for complex traits [46]. Practical prediction still faces serious hurdles. Frank noted that omitting the second evolutionary component from Price-equation applications draws criticism in dynamic analyses [36]; selection responses are often absent in the wild [44]; and generalised linear models fit fitness data better than Gaussian assumptions [43].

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
