# Chapter 44. Community assembly, coexistence and biodiversity

**Status: A Partly verified (selection, drift, dispersal and niche differences each carry empirical support, yet strict per-capita equivalence lacks general backing and static abundance patterns cannot separate underlying mechanisms; modern evidence [1, 2, 5, 24, 28, 31, 86, 101]); B Verified (higher plant richness increases biomass productivity and temporal stability in experiments and tracks higher biomass in wild-ecosystem syntheses, while extrapolation to broader extents remains unsettled; modern evidence [20, 61, 62, 68, 72, 73, 106, 107]); C Contested (mass-and-temperature models fit broad average rates, yet comparative studies disagree over 3/4 scaling, 2/3 scaling and logarithmic curvature; modern evidence [74, 75, 76, 77, 78, 80, 81]).**

## 44.1 Statement and history

### 44.1.1 Statement of the theory

Community assembly asks a straightforward question: which processes determine which species live in a locality and how many coexist there [6]? At the broadest level, species composition and diversity respond to four classes of process: selection (deterministic fitness differences among species), ecological drift (stochastic fluctuations in abundance), speciation (the origin of new species) and dispersal (the movement of organisms across space) [1]. Speciation and dispersal supply new species to a locality; drift, selection and ongoing dispersal then reshape their relative abundances [1].

Coexistence mechanisms fall into two categories: stabilising mechanisms strengthen negative intraspecific interactions relative to interspecific ones, while equalising mechanisms minimise average fitness differences between species [3]. Neutral theory occupies one extreme of this spectrum, assuming that trophically similar species are demographically equivalent per capita [4]. It represents the limiting case in which stabilising mechanisms are absent and average fitness is equivalent across species [5].

### 44.1.2 History and key papers

Modern community theory grew out of a 1959 essay asking why there are so many kinds of animals [7]. A year later, in 1960, a trophic argument proposed that producers, carnivores and decomposers are resource-limited and compete interspecifically, whereas herbivores are rarely limited by food and seem controlled chiefly by predators [16]. In 1962, analyses of large assemblages reported a lognormal abundance distribution with interlocked parameters [17]. The equilibrium theory of insular zoogeography followed in 1963 [10], and two 1966 papers addressed food-web complexity alongside species diversity [11] and surveyed competing concepts for latitudinal diversity gradients [12].

A 1970 model argued that seed and seedling predators in lowland tropical forests depress adult tree density and widen conspecific spacing [15]. In 1978, high diversity in tropical rain forests and coral reefs was framed as a nonequilibrium condition in which severe disturbances block competitive equilibrium [14]. Empirical tests of diversity and ecosystem functioning gained momentum in 1996 with grassland studies linking biodiversity to productivity and sustainability [13], followed by 1999 European grassland experiments showing log-linear declines in biomass as species are lost [20]. In 1997, a fractal network model derived the 3/4 metabolic power law [21]. That same year, a unified theory of biogeography and relative species abundance was applied to tropical rain forests and coral reefs [8], later elaborated in 2005 through neutral theory and the hypothesis of functional equivalence [9].

## 44.2 What the theory predicts

### 44.2.1 Neutral theory of biodiversity: drift, dispersal and speciation

The unified neutral theory of biodiversity sets species differences aside, assigning every individual the same per capita probabilities of reproducing and dying [30]. By centring on ecological drift, dispersal limitation and speciation, the framework supplies quantitative null models against which adaptation and selection can be tested [23]. Both mathematically and historically, it connects closely with neutral population genetics (Chapter 3) [24]. Its joint likelihood for a dispersal-limited local community takes the form of an enhanced Ewens sampling formula [25].

Analytical solutions predict Fisher’s log series for the metacommunity and fewer rare species locally, because rare species face higher extinction risk and slower re-immigration in local communities [22]. Treating speciation as an instantaneous singleton event produces unrealistic species lifetimes, speciation rates and rare-species counts. Replacing it with gradual, protracted speciation resolves those anomalies and predicts incipient-species diversity [27]. A simple model also suggests that ecological equivalence can evolve readily in species-rich communities constrained by dispersal and recruitment, such as Barro Colorado Island forest [4].

![Figure 44.5](../figures/ch44/fig44_5_neutral_vs_niche_community_assembly.png)

**Figure 44.5. Neutral theory versus niche theory in ecological community assembly.** (a) Under neutral theory, species in a community are ecologically equivalent, with identical per-capita birth, death and dispersal rates [9, 30]. Local diversity and relative abundances are shaped by ecological drift (random demographic fluctuations), immigration from the metacommunity under dispersal limitation, and speciation (new lineages) [8, 23]. Coexistence is then transient, and species abundances perform a slow random walk. (b) Niche theory emphasises functional trait differences, such as partitioning between sun and shade canopy positions, shallow and deep roots, and specialised natural enemies [3, 7]. These differences create stabilising niche differences and negative frequency dependence, in which rare species gain a recovery advantage because intraspecific competition exceeds interspecific competition, so coexistence is actively stabilised by resource partitioning and frequency-dependent feedback [3, 5]. Both neutral and niche mechanisms can generate remarkably similar static species abundance distributions (SAD), with few common and many rare species, a case of equifinality, so distinguishing them requires dynamic, trait-based or experimental tests [1, 5, 28]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [1, 3, 5, 7, 8, 9, 23, 28, 30].

### 44.2.2 Niche theory: stabilising mechanisms for coexistence

Coexistence theory defines stable coexistence by a species’ ability to recover over the long term from low density [3]. Stabilising mechanisms (resource partitioning, frequency-dependent predation and spatiotemporal fluctuations) are required for stable coexistence, while equalising mechanisms narrow fitness inequalities [3]. In a consumer–resource model connecting modern coexistence theory with contemporary niche theory, resource supply ratios play an equalising role, impact niche overlap is stabilising, and requirement niche overlap can contribute to both without altering coexistence qualitatively [33].

Field manipulations bear this out. In serpentine annual plant experiments, niche differences lifted Shannon diversity over 50 per cent above an unstabilised null model after two generations, with species growing faster when rare [31]. Evidence from tropical forest plants similarly supports micro-topographic niches, regeneration trade-offs, Janzen–Connell pest effects and negative density dependence [35], while targeted tests identify pathogens as important to plant coexistence [36]. At broader scales, metacommunities (local communities linked by dispersal; Chapter 32) span patch-dynamics, species-sorting, mass-effects and neutral paradigms [39].

![Figure 44.1](../figures/ch44/fig44_1_chesson_coexistence.png)

**Figure 44.1. Stabilising and equalising mechanisms in modern coexistence theory.** Panel (a) shows a theoretical phase diagram relating stabilising niche differences to average fitness inequality: stable coexistence occurs when stabilising mechanisms overcome fitness ratios, equalising mechanisms reduce average fitness inequalities, negative niche differences generate priority effects and alternative stable states, and neutral equivalence lies at zero niche difference and equal fitness. Panel (b) shows an illustrative invasibility criterion plotting per capita growth rate against focal species relative abundance, contrasting positive growth when rare and a stable interior equilibrium under stabilising niches against neutral equivalence and competitive exclusion, anchored by serpentine annual plant experiments in which growth rose when rare and niche differences raised Shannon diversity by over 50%. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig44_1_chesson_coexistence.py`](../scripts/fig44_1_chesson_coexistence.py).
Data source: [3, 5, 31, 33, 133]; [NEEDS SOURCE: public dataset for this panel].

### 44.2.3 Species–area and latitudinal diversity gradients

Every ecological community displays a hollow species-abundance distribution (SAD) with many rare species and few common ones, a shape fitted by dozens of models [48]. Across landmasses, species–area relationships (SARs) for amphibians, birds and mammals curve upwards in a triphasic logarithmic trajectory that collapses onto a single universal function once area is rescaled by mean range size; endemics–area relationships approximate a power law with slope near 1 [40].

A meta-analysis of nearly 600 latitudinal diversity gradients confirmed poleward declines, finding steeper regional than local slopes, stronger gradients with body mass and trophic level, and weaker gradients in freshwaters [44], although exceptions occur [43]. Over 30 hypotheses compete to explain this gradient [43], weighing time and area against diversification rates [41] or temperature kinetics [42]. Marine bivalves tracked over 11 million years support an “out of the tropics” model [45], whereas sister-species ages in birds and mammals point to faster recent speciation and extinction at high latitudes [46].

## 44.3 Evidence for

### 44.3.1 Macroecological patterns fitted by neutral and niche models

Even though strict individual equivalence lacks general empirical support, neutral theory still reproduces basic biodiversity patterns [24]. An analytical neutral solution fitted Barro Colorado Island tree abundances better than the lognormal distribution while using fewer free parameters [22], and a simplified sampling formula made rapid maximum-likelihood parameter estimation practical [25]. Across wider tests, however, performance drops: in several empirical datasets, the neutral zero-sum multinomial failed to outperform the lognormal 95% of the time and did not win in a majority of cases [51].

Broad statistical constraints capture much of the same variation. Across 15,848 bird, mammal, plant and butterfly communities globally, a maximum-entropy truncated log-series predicted 83% to 93% of rank-abundance variation from richness and total abundance alone [52]. Commonness–rarity scaling laws likewise operate at similar rates across microorganisms and macroorganisms over 30 orders of magnitude [55]. Spatial turnover proves harder to match: for tropical tree beta diversity (turnover with distance) in Panama, Ecuador and Peru, neutral theory aligned with intermediate scales yet departed overall [56].

### 44.3.2 Biodiversity–ecosystem function experiments

Biodiversity loss forced ecologists to ask how losing species alters ecosystem functioning [59]. Across eight European grassland sites, reducing plant richness produced a log-linear drop in average aboveground biomass [20]; Price-equation partitioning of BIODEPTH revealed positive overall complementarity alongside zero mean selection [65]. In a 7-year grassland experiment, 16-species plots reached 2.7 times monoculture biomass [61]. A decade-long prairie study showed that higher richness also boosted temporal stability through portfolio and overyielding effects [62].

Syntheses confirm the pattern across wider datasets. Across 44 plant experiments, mixtures averaged 1.7 times monoculture biomass, outperforming the average monoculture in 79% of cases and the best monoculture in 12%, with complementarity strengthening over time [68]. Meta-analyses estimate that 21–40% species loss reduces plant production by 5–10% [60], while 67 field studies show biomass rising with richness in wild ecosystems [73]. Whether these experimental gains continue to grow and hold across broader spaces and longer times remains open: upscaling to broader spatial extents is uncertain [64], and theory predicts nonlinear scale dependence [72].

![Figure 44.2](../figures/ch44/fig44_2_richness_productivity.png)

**Figure 44.2. Plant species richness and ecosystem productivity across experiments and time.** Panel (a) shows aboveground biomass against plant species richness in grassland experiments, where mixtures averaged 1.7 times greater biomass than monocultures across 44 experiments and 16-species plots reached 2.7 times monoculture biomass over 7 years. Panel (b) illustrates how saturating early richness effects become stronger and more linear through time over 13- and 15-year grassland experiments as complementarity rises. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig44_2_richness_productivity.py`](../scripts/fig44_2_richness_productivity.py).
Data source: [61, 67, 68]; [NEEDS SOURCE: public dataset for this panel].

### 44.3.3 Metabolic scaling in ecology

The metabolic theory of ecology holds that metabolic rate (energy and material uptake, transformation and expenditure) varies with size and temperature and thereby sets ecological rates, a claim backed by compiled data [74]. A fractal branching-tube model derived 3/4 scaling [21]. Kinetics and allometry fitted resting metabolic rates across microbes, ectotherms, endotherms and plants from 0° to 40°C [80], and one compilation of basal rates yielded exponents including 3/4 while excluding 2/3 [78].

Whether quarter-power scaling is a general law, and which network model explains it, remain open. Writing mammalian basal metabolic rate against mass M as BMR = a·M^b (with exponent b), an analysis of 619 mammal species found BMR ∝ M^(2/3) [75], and a re-analysis of mammals and birds could not reject 2/3 [77]. Basal rates also exhibit convex logarithmic curvature, failing a vascular model [76]. Non-fractal networks yield exponents from 2/3 to 3/4 [79], while core assumptions remain partly untested [81] or uncompared against dynamic energy budgets [82].

## 44.4 Evidence against, and difficulties

### 44.4.1 Neutral and niche models fit the same patterns

Species-abundance distributions cannot resolve the relative weight of niches and neutrality [5]. An analytical proof verified on a Panamanian forest dataset showed that, at high diversity, a strong niche model yields the exact same asymptotic species-abundance distribution as the neutral model; a neutral fit therefore cannot infer absent niche structure [28]. Coexistence theories that satisfy average fitness equivalence generate identical patterns as well [24]. Empirical fits also conflict: an analytical neutral solution beat the lognormal on Barro Colorado Island trees [22], yet the zero-sum multinomial failed to beat it 95% of the time across datasets [51].

Critics argue that equal success probabilities lack a grounding in coexistence theory [53] and that limited dispersal varies among species [84]. Other ecologists retain neutral theory’s stochasticity, sampling and dispersal limitation without accepting strict equivalence [26]. Mathematical syntheses bridge the divide by unifying niche and neutral dynamics as selection-dominated and drift-dominated phases [85], or by embedding both within Lotka–Volterra models with immigration and stochasticity [29].

### 44.4.2 Trait differences contradict species equivalence

Species differ systematically in functional traits, defined as morphological, physiological and phenological characters that influence fitness indirectly via growth, reproduction and survival [87]. Across 2,548 plant species at 175 sites, leaf traits form a global leaf economics spectrum largely independent of biome [90]. Three-quarters of the variation across six major vascular-plant traits lies within a two-dimensional plane of body size and leaf economics [89].

Across >3 million trees in >140,000 plots globally, wood density, specific leaf area and maximum height consistently influenced competition; intraspecific competition exceeded interspecific competition, yet trait dissimilarity weakened competition little or not at all [88]. In a 25-hectare Amazonian plot (>1,100 tree species), co-occurring trees were often less similar than neutral predictions, with concurrent convergence and divergence pointing to at least two niche processes [86]. Observational inference still faces tight limits. Competition can mimic environmental filtering [91] or exclude less related taxa [34], and phenomenological trait-dispersion analyses do not identify coexistence mechanisms [37].

### 44.4.3 Experiments are short relative to community dynamics

Ecological theory focuses mainly on long-term asymptotic behaviour, whereas shorter experiments often capture transient dynamics [96]. Most biodiversity experiments lasted up to about 5 years [67]. Yet in two grassland experiments running 13 and 15 years, initially saturating richness effects grew stronger and more linear through time as complementarity rose [67]. Across 44 plant experiments, net diversity effects and the frequency of mixtures outperforming the best species likewise increased through time [68].

Across 26 long-term grassland and forest experiments, diversity effects strengthened primarily through gains in high-diversity plots combined with declines in low-diversity grasslands tied to soil characteristics [97]. In 17 grassland experiments spanning 147 species, 84% promoted ecosystem functioning at least once across years, sites, functions and environmental change [66]. Debate persists over how well such plots mirror nature: critics contend that random-draw plots do not mimic non-random natural losses or offsetting gains [95], whereas others argue that experimental artefacts likely underestimate real-world effects [69].

## 44.5 Status and reasoning

### 44.5.1 Status label and its reasons

Statement A is graded **Partly verified**. Selection, drift, dispersal and speciation each have empirical evidence [1]: niche differentiation has been tested directly in serpentine plants [31] and Amazonian trees [86], selection and ‘drift’ have been partitioned in grassland microbes [101], dispersal and niche assembly have been estimated in grassland [2], and models bridge niche and neutral regimes [29, 85]. Strict per capita equivalence, however, lacks general support [24], and abundance patterns cannot separate mechanisms [5, 28].

Statement B is graded **Verified**. Independent grassland and forest experiments directly show higher productivity [20, 61, 107] and stability [62, 70] at higher plant richness, backed by experimental syntheses [60, 68] and wild-ecosystem syntheses [73, 106]. Remaining uncertainties over upscaling to wider spatial extents [64, 72] and realistic turnover [95] apply to extrapolation beyond controlled plots.

Statement C is graded **Contested**. Mass-and-temperature models fit broad average metabolic rates [80] and ecological patterns [74], yet empirical studies conflict over 3/4 scaling [78], 2/3 scaling [75, 77] and logarithmic curvature [76]. Non-fractal networks yield varied exponents [79], and core assumptions remain partly untested [81] or uncompared across theories [82].

### 44.5.2 What would change the verdict

For Statement A, phylogenetic bin-based analysis (iCAMP) reached 0.93–0.99 accuracy on simulations and partitioned warming grassland microbes into 38% homogeneous selection and 59% ‘drift’ [101], while models predict transitions between selection- and drift-dominated phases [85]. Applying such partitions across diverse taxa will test when neutral approximations actually hold.

Even after standardisation, biodiversity effect sizes vary with grain, extent and pool size [99], and biodiversity changes reversed direction across scales in nearly 10% of multi-scale studies [100]. For Statement B, broader frameworks tracking species losses and gains together have been proposed [95]; pairing such designs with multi-scale data will test how far plot-level effects transfer to nature. For Statement C, targeted manipulations of regeneration, body shape, condition, temperature and oxygen have been proposed to contrast dynamic energy budget and network theories directly [82].

## 44.6 Plants, crops and grapevine

### 44.6.1 Plant community diversity experiments

Species richness alone does not capture plant community functioning. In grassland plots varying both species and functional diversity, functional composition and functional diversity were the principal factors explaining plant productivity, nitrogen and light penetration [19]. Across 2 decades of global grassland experiments, phylogenetic diversity explained significantly more biomass variation than species richness or functional-group number [109]. Across 16 North American and European grassland experiments, neither nutrient addition nor drought altered complementarity-driven diversity–functioning relationships [108].

Similar patterns hold in forests and croplands. After 8 years in a Chinese subtropical forest experiment, findings pointed to strong positive tree-diversity effects on productivity and carbon accumulation [107]. Across >770,000 plots in 44 countries, a 10% biodiversity loss corresponded to a 3% productivity loss on average [106]. In 4-year intercropping trials on low-phosphorus soil, maize overyielded by 43% via faba bean phosphorus mobilisation, and faba bean overyielded by 26% [105]. A second-order meta-analysis (5,160 studies) found that agricultural diversification enhances biodiversity and ecosystem services without compromising yields [110].

### 44.6.2 Vineyard biodiversity and soil microbes

Across multiscale viticultural zones, grape-associated microbial biogeography correlates nonrandomly with regional, varietal and climatic factors and may associate with downstream quality [112]. Sequencing of grape must from eight vineyards across four California regions revealed defined regional bacterial and fungal biogeography during early fermentation, alongside cultivar and year-of-production influences [111]. In grape, must and wine, *Saccharomyces* and non-*Saccharomyces* yeasts may contribute differently to wine qualities [115].

Vineyard management also structures soil microbial communities. In Napa Valley vineyards, cover crops, tillage and conventional, organic or biodynamic management shaped soil bacterial communities in association with pH and soil carbon and nitrogen pools, with hierarchical effects within soil types or regions [113]. In a 10-year experiment in Rheingau, Germany, integrated management shifted soil fungal composition away from organic and biodynamic regimes without changing fungal richness; it also lowered bacterial richness relative to organic soils, while topsoil fungal richness peaked under between-row cover crops [114].

## 44.7 How to test it with public data

### 44.7.1 Data

Large public repositories now support direct tests of community theory. BioTIME supplies .csv and .SQL time series containing 8,777,413 abundance records for 44,440 plant and animal species across 547,161 marine, freshwater and terrestrial locations (1874–2016) [116]. BIEN compiles roughly 81 million botanical occurrence records (c. 375,000 species), c. 915,000 trait observations, 110,000 plots and 100 New World phylogenies [118].

Tara Oceans analysed 7.2 terabases from 243 global samples (>40 million nonredundant sequences; >35,000 species in 139 prokaryote-enriched samples) [119], while the Earth Microbiome Project supplies an exact-sequence ribosomal RNA catalogue [120]. Essential biodiversity variables integrate sparse data with models and remote sensing [117]. Analysts using long-term datasets must separate external anthropogenic change from natural turnover and account for design modifications or false alerts [121].

### 44.7.2 Tools

The R package `untb` provides analytical, visualisation and simulation tools for ecological drift under unified neutral theory [30], while `bien` queries BIEN via PostgreSQL functions [118]. For diversity estimation, the R package `iNEXT` computes sample-size- and coverage-based rarefaction and extrapolation for Hill numbers (richness, Shannon diversity and Simpson diversity) [125].

`Phylocom` computes phylogenetic community structure, trait similarity, null models and phylogenetic signal [123]; `picante` analyses phylogenetic and trait diversity in R [124]; and `FD` measures distance-based functional diversity including functional dispersion (FDis) [94]. Within multivariate joint modelling [127], `HMSC` (R and Matlab) fits Bayesian joint species distribution models combining environment, traits, phylogenies and species associations [126]. A dedicated methodological toolkit also supports time-series early-warning detection [128].

### 44.7.3 Analysis

Hill numbers unify richness, Shannon’s entropy and Simpson’s index into effective numbers of species, differing only in how strongly they weight rarer taxa [129]. Raw Shannon–Wiener and Gini–Simpson indices measure entropy, so comparing them directly distorts similarity; converting them to effective numbers corrects this and recovers the Jaccard, Sørensen, Horn and Morisita–Horn indices [122].

Abundance and sampling effort bias raw richness, so valid comparisons rely on individual- or sample-based rarefaction, although area- and individual-based standardisations can differ [130]. Even after standardisation, effect sizes depend on grain, extent and pool size, favouring scale-independent metrics such as Hurlbert’s Probability of Interspecific Encounter [99] alongside multi-scale rarefaction [100]. Inferring assembly processes draws on beta-diversity null models [38], phylogenetic bin-based null models (iCAMP) [101], joint models [127] and trait-based coexistence tests [37].

### 44.7.4 What would break the framework

Neutral equivalence fails whenever manipulated frequency-dependent per capita growth rates demonstrate strong stabilising niches overcoming fitness inequalities [5]; static abundance distributions, however, cannot separate strong niche models from neutral models at high diversity [28]. Experimental biodiversity–function inferences fail to generalise if non-random natural losses and offsetting gains diverge from random-draw plots [95], or if diversity ceases to buffer multi-stressor change [70]. Early-warning indicators break down once uncertainty quantification reveals severe false-alarm or missed-signal rates [131]. Efficient first-principles theories likewise fail when empirical data contradict their predictions [132].

## 44.8 Recent discoveries, 2015–2026

### 44.8.1 A conceptual synthesis of community ecology

A 2010 conceptual synthesis proposed organising community ecology around four classes of process (selection, drift, speciation and dispersal), pointing out that competing models emphasise different combinations of those four [1]. Basic terminology still lacks consensus: a textbook analysis and survey of 100 ecology professionals reported widespread confusion over “community”, “assemblage”, “guild” and “ensemble” [135].

Priority effects, arising from niche preemption and niche modification driven by arrival order, create historical contingency; when regional pools contain capable species and local dynamics are rapid, they produce alternative stable states, transient states or compositional cycles [133]. Regional species pools are themselves dynamic, shaped by metacommunity dynamics over short timescales and by speciation, extinction and dispersal over long timescales [134]. A consumer–resource synthesis linked contemporary niche theory with modern coexistence theory: resource supply ratios are equalising, impact overlap is stabilising, and requirement overlap contributes to both without altering coexistence qualitatively [33]. A mathematical framework showed that demographic and environmental stochasticity combine into predictable community structure [103]. Statistically, `HMSC` unified environment, traits, phylogenies and species associations inside Bayesian joint models while noting that observational data remain correlative [126]. Meanwhile, iCAMP partitioned warming grassland microbes into 38% homogeneous selection and 59% ‘drift’, with warming lowering ‘drift’ and raising selection primarily on Bacillales [101]. Whether selection, drift, dispersal and speciation yield a single unifying theory of communities remains open.

![Figure 44.3](../figures/ch44/fig44_3_four_processes_continuum.png)

**Figure 44.3. Four processes of community assembly and the niche–neutral continuum.** Panel (a) illustrates how speciation and dispersal add species to local communities while selection, ecological drift and ongoing dispersal shape relative abundances, with neutral equivalence as the special limit without stabilising niche differences. Panel (b) contrasts a selection-dominated niche phase with a drift-dominated neutral phase and shows the quantitative partition of homogeneous selection (38%) and ‘drift’ (59%) estimated in a warming grassland microbial community. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig44_3_four_processes_continuum.py`](../scripts/fig44_3_four_processes_continuum.py).
Data source: [1, 5, 85, 101]; [NEEDS SOURCE: public dataset for this panel].

### 44.8.2 Tipping points and early-warning signals

A 2001 synthesis covering lakes, coral reefs, oceans, forests and arid lands showed that gradual forcing can be broken by abrupt state shifts after resilience loss [137]. Quantifying resilience divides into two main approaches: critical slowing down methods (slower recovery from small perturbations) and probabilistic estimates of alternative states derived from long time series or satellite imagery [138]. Mean exit time (the time required to cross a threshold) was later derived to estimate resilience from time series and applied to a grazed plant model, lake cyanobacteria and Pleistocene–Holocene climate data [143].

Biological systems suffer from low signal-to-noise ratios, motivating spatial autocorrelation and trait indicators alongside abundance [140]. Across five freshwater ecosystems with sudden, persistent transitions, four common indicators varied in reliability, showed low agreement and required system-specific knowledge to pick state variables [104]. Combined abundance and trait indicators best predicted stock recovery in a trait-based model and fisheries data [141]. Deep learning trained on possible transition models predicted qualitative features of the new state with higher sensitivity and fewer false positives [142]. Counterexamples complicate prediction: spatial pattern formation can let ecosystems evade catastrophic tipping [144], abrupt shifts can follow rapid external drivers or interacting disturbances [145], and trait evolution can alter tipping feedbacks [139]. Whether tipping points can be reliably foreseen from early-warning signals remains unresolved.

![Figure 44.4](../figures/ch44/fig44_4_early_warning_tipping.png)

**Figure 44.4. Early-warning signals and their limits before ecological tipping points.** Panel (a) illustrates critical slowing down—slower recovery from small perturbations, rising variance and rising autocorrelation—alongside flickering between alternative states before a threshold. Panel (b) contrasts indicator detection more than a year before food-web reorganisation completed in a 3-year whole-lake manipulation with variable reliability and low agreement among four indicators across five natural freshwater transitions. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig44_4_early_warning_tipping.py`](../scripts/fig44_4_early_warning_tipping.py).
Data source: [98, 104, 165, 166]; [NEEDS SOURCE: public dataset for this panel].

### 44.8.3 Hypotheses for the latitudinal gradient

Plant and animal fossils and phylogenies show that tropical regions sourced nearly all groups, mixing ancient and recent lineages; this aligns with broad tropical extent over the past 10–50 million years and climatic stability setting terrestrial and marine baselines (even where marine gradients decouple from temperature and productivity), augmented by biotic interactions [150]. Comparative analyses of Neotropical animals and plants identify Amazonia as the primary diversity source, explained mainly by lineage occupation time and high continental dispersal over tens of millions of years [149].

Available data suggest that current per capita speciation peaks in temperate zones while net diversification stays similar across latitudes, whereas clades preceding the Eocene thermal maximum exhibit peak tropical rates, consistent with age and area [47]. Recent temperate speciation may reflect ecological opportunity (as in northern stickleback lakes), while accumulated tropical richness keeps total species production highest through evolutionary momentum [47]. A time-calibrated phylogeny of 31,526 ray-finned fish tips (11,638 with genetic data) found fastest marine speciation in cold, species-poor, high-latitude waters with high endemism, rejecting tropical-cradle mechanisms for marine fishes [148]. Because verbal hypotheses fit multiple patterns, mechanistic eco-evolutionary models tested against geographic, phylogenetic and trait data have been proposed [147]. Whether higher tropical diversity stems primarily from speciation, extinction or dispersal remains unsettled.

## 44.9 Common mistakes

- Inferring neutrality from species-abundance fits. At high diversity, strong niche models produce the exact same asymptotic distribution as neutral models [28], and abundance patterns cannot resolve niches versus neutrality [5].
- Comparing raw richness or raw entropies across samples or scales. Abundance and sampling effort bias richness [130], raw entropies distort similarity unless converted to effective numbers [122], and rankings can reverse across scales [100].
- Reading observational trait or phylogenetic clustering as environmental filtering. Competition can mimic filtering [91] and eliminate less related taxa [34].
- Equating short random-draw plots with natural biodiversity loss. Complementarity strengthens plant diversity effects through time [67, 68], while random draws omit non-random losses and offsetting gains [95].
- Treating generic early-warning indicators as reliable collapse forecasts. Indicators showed variable reliability and low agreement in freshwater shifts [104], models exhibit severe error rates [131], and spatial patterns can evade tipping [144].

## 44.10 Open questions

### 44.10.1 How many species are there on Earth?

In 2013, 388 ecologists compiled 100 fundamental ecological questions [18]. Earth’s total species count still has no settled answer because limited sampling rules out direct quantification and indirect assumptions remain controversial [153]. Higher-taxonomy scaling predicts ~8.7 million (± 1.3 million SE) eukaryotic species (~2.2 million ± 0.18 million SE marine), leaving 86% of existing species on Earth and 91% of ocean species undescribed [153]. By contrast, a marine register (~226,000 described eukaryotes) estimates 0.7–1.0 million marine species and judges totals well over 1 million unlikely [154]. Arthropod syntheses average approximately 5.5 million insects (80% undiscovered) and 7 million terrestrial arthropods [152]. Scaling laws combined with a lognormal model predict up to 1 trillion (10¹²) microbial species [55], while Tara Oceans [119] and the Earth Microbiome Project [120] continue expanding microbial catalogues. Broader field sampling paired with molecular inventories will be required to narrow global richness estimates.

### 44.10.2 What causes the latitudinal diversity gradient?

Over 30 hypotheses exist for the latitudinal diversity gradient [43], some of them circular [49], yet its primary causes remain unresolved [41, 147]. Data reject the standard energy–richness hypothesis and only partly match physiological tolerance [160]. Kinetic arguments stress temperature-dependent rates [42], Rapoport’s rule ties narrower tropical tolerances to coexistence [158], and reviews find stronger tropical biotic interactions [159]. Fossils and phylogenies support tropical extent and climatic stability [150] as well as Amazonian dispersal [149], and deep-time records restrict tropical peaks to cold icehouse intervals including the past 30 million years [151]. Yet birds and mammals [46], broader clades [47] and marine fishes [148] show faster recent speciation at high latitudes. Testing mechanistic eco-evolutionary models jointly against fossil, geographic, phylogenetic and trait datasets offers the clearest way to separate speciation, extinction and dispersal.

### 44.10.3 Can early-warning signals work in practice?

Generic early-warning signals have been proposed for tipping points in ecosystems [98] and Earth-system tipping elements [173]. Supporting evidence comes from yeast [163] and cyanobacterial microcosms [164], a 3-year whole-lake manipulation that detected signals over a year before food-web transition completed [165], flickering 10–30 years before lake eutrophication [166], and arid vegetation patchiness [172]. Practical forecasting, however, remains unproven. Ice-core records indicate noise-induced Dansgaard–Oeschger shifts with limited predictability [162]; 30–60 year marine and semi-arid grassland series showed limited indicator utility [169]; regional shifts can unfold slowly [146]; models expose severe error rates [131]; and five freshwater transitions showed low agreement [104]. Recent work investigates trait-based indicators [141], spatial toolkits [167] and model-trained deep-learning algorithms [142]. Evaluating these methods with explicit error rates across monitored ecosystems will determine whether early-warning signals work reliably in practice.

### 44.10.4 Is there a unifying theory of communities?

Selection, drift, speciation and dispersal supply a general conceptual scheme [1], alongside stabilising and equalising coexistence mechanisms [3] and four metacommunity paradigms [39]. Whether they coalesce into one unifying theory of communities remains open. Empirical metacommunities often fit multiple paradigms while linking weakly to underlying assumptions [136]; niche–neutral balance shifts across taxa, gradients and scales [2], with nearly 10% of multi-scale studies reversing direction [100]; priority effects create historical contingency [133]; and regional pools remain dynamic [134]. Recent theoretical work pursues selection–drift phase-transition models [85], structured stochasticity frameworks [103] and efficient first-principles theories [132]. Confronting multi-scale models with manipulative experiments and dynamic species-pool data across taxa will show how far any single quantitative theory can predict community assembly.

## References

[1] Vellend M (2010) Conceptual Synthesis in Community Ecology. *The Quarterly Review of Biology* 85:183-206. https://doi.org/10.1086/652373
[2] Weiher E, Freund D, Bunton T, et al. (2011) Advances, challenges and a developing synthesis of ecological community assembly theory. *Philosophical Transactions of the Royal Society B: Biological Sciences* 366:2403-2413. https://doi.org/10.1098/rstb.2011.0056
[3] Chesson P (2000) Mechanisms of Maintenance of Species Diversity. *Annual Review of Ecology and Systematics* 31:343-366. https://doi.org/10.1146/annurev.ecolsys.31.1.343
[4] Hubbell SP (2006) NEUTRAL THEORY AND THE EVOLUTION OF ECOLOGICAL EQUIVALENCE. *Ecology* 87:1387-1398. https://doi.org/10.1890/0012-9658(2006)87[1387:ntateo]2.0.co;2
[5] Adler PB, HilleRisLambers J, Levine JM (2007) A niche for neutrality. *Ecology Letters* 10:95-104. https://doi.org/10.1111/j.1461-0248.2006.00996.x
[6] Chase JM (2003) Community assembly: when should history matter? *Oecologia* 136:489-498. https://doi.org/10.1007/s00442-003-1311-7
[7] Hutchinson GE (1959) Homage to Santa Rosalia or Why Are There So Many Kinds of Animals? *The American Naturalist* 93:145-159. https://doi.org/10.1086/282070
[8] Hubbell SP (1997) A unified theory of biogeography and relative species abundance and its application to tropical rain forests and coral reefs. *Coral Reefs* 16:S9-S21. https://doi.org/10.1007/s003380050237
[9] Hubbell SP (2005) Neutral theory in community ecology and the hypothesis of functional equivalence. *Functional Ecology* 19:166-172. https://doi.org/10.1111/j.0269-8463.2005.00965.x
[10] MacArthur RH, Wilson EO (1963) AN EQUILIBRIUM THEORY OF INSULAR ZOOGEOGRAPHY. *Evolution* 17:373-387. https://doi.org/10.1111/j.1558-5646.1963.tb03295.x
[11] Paine RT (1966) Food Web Complexity and Species Diversity. *The American Naturalist* 100:65-75. https://doi.org/10.1086/282400
[12] Pianka ER (1966) Latitudinal Gradients in Species Diversity: A Review of Concepts. *The American Naturalist* 100:33-46. https://doi.org/10.1086/282398
[13] Tilman D, Wedin D, Knops J (1996) Productivity and sustainability influenced by biodiversity in grassland ecosystems. *Nature* 379:718-720. https://doi.org/10.1038/379718a0
[14] Connell JH (1978) Diversity in Tropical Rain Forests and Coral Reefs. *Science* 199:1302-1310. https://doi.org/10.1126/science.199.4335.1302
[15] Janzen DH (1970) Herbivores and the Number of Tree Species in Tropical Forests. *The American Naturalist* 104:501-528. https://doi.org/10.1086/282687
[16] Hairston NG, Smith FE, Slobodkin LB (1960) Community Structure, Population Control, and Competition. *The American Naturalist* 94:421-425. https://doi.org/10.1086/282146
[17] Preston FW (1962) The Canonical Distribution of Commonness and Rarity: Part I. *Ecology* 43:185. https://doi.org/10.2307/1931976
[18] Sutherland WJ, Freckleton RP, Godfray HCJ, et al. (2013) Identification of 100 fundamental ecological questions. *Journal of Ecology* 101:58-67. https://doi.org/10.1111/1365-2745.12025
[19] Tilman D, Knops J, Wedin D, et al. (1997) The Influence of Functional Diversity and Composition on Ecosystem Processes. *Science* 277:1300-1302. https://doi.org/10.1126/science.277.5330.1300
[20] Hector A, Schmid B, Beierkuhnlein C, et al. (1999) Plant Diversity and Productivity Experiments in European Grasslands. *Science* 286:1123-1127. https://doi.org/10.1126/science.286.5442.1123
[21] West GB, Brown JH, Enquist BJ (1997) A General Model for the Origin of Allometric Scaling Laws in Biology. *Science* 276:122-126. https://doi.org/10.1126/science.276.5309.122
[22] Volkov I, Banavar JR, Hubbell SP, et al. (2003) Neutral theory and relative species abundance in ecology. *Nature* 424:1035-1037. https://doi.org/10.1038/nature01883
[23] Rosindell J, Hubbell SP, Etienne RS (2011) The Unified Neutral Theory of Biodiversity and Biogeography at Age Ten. *Trends in Ecology & Evolution* 26:340-348. https://doi.org/10.1016/j.tree.2011.03.024
[24] Chave J (2004) Neutral theory and community ecology. *Ecology Letters* 7:241-253. https://doi.org/10.1111/j.1461-0248.2003.00566.x
[25] Etienne RS (2005) A new sampling formula for neutral biodiversity. *Ecology Letters* 8:253-260. https://doi.org/10.1111/j.1461-0248.2004.00717.x
[26] Alonso D, Etienne R, Mckane A (2006) The merits of neutral theory. *Trends in Ecology & Evolution* 21:451-457. https://doi.org/10.1016/j.tree.2006.03.019
[27] Rosindell J, Cornell SJ, Hubbell SP, et al. (2010) Protracted speciation revitalizes the neutral theory of biodiversity. *Ecology Letters* 13:716-727. https://doi.org/10.1111/j.1461-0248.2010.01463.x
[28] Chisholm RA, Pacala SW (2010) Niche and neutral models predict asymptotically equivalent species abundance distributions in high-diversity ecological communities. *Proceedings of the National Academy of Sciences* 107:15821-15825. https://doi.org/10.1073/pnas.1009387107
[29] Haegeman B, Loreau M (2011) A mathematical synthesis of niche and neutral theories in community ecology. *Journal of Theoretical Biology* 269:150-165. https://doi.org/10.1016/j.jtbi.2010.10.006
[30] Hankin RKS (2007) Introducing untb, an R Package For Simulating Ecological Drift Under the Unified Neutral Theory of Biodiversity. *Journal of Statistical Software* 22. https://doi.org/10.18637/jss.v022.i12
[31] Levine JM, HilleRisLambers J (2009) The importance of niches for the maintenance of species diversity. *Nature* 461:254-257. https://doi.org/10.1038/nature08251
[33] Letten AD, Ke P, Fukami T (2017) Linking modern coexistence theory and contemporary niche theory. *Ecological Monographs* 87:161-177. https://doi.org/10.1002/ecm.1242
[34] Mayfield MM, Levine JM (2010) Opposing effects of competitive exclusion on the phylogenetic structure of communities. *Ecology Letters* 13:1085-1093. https://doi.org/10.1111/j.1461-0248.2010.01509.x
[35] Wright JS (2002) Plant diversity in tropical forests: a review of mechanisms of species coexistence. *Oecologia* 130:1-14. https://doi.org/10.1007/s004420100809
[36] Bever JD, Mangan SA, Alexander HM (2015) Maintenance of Plant Species Diversity by Pathogens. *Annual Review of Ecology, Evolution, and Systematics* 46:305-325. https://doi.org/10.1146/annurev-ecolsys-112414-054306
[37] Adler PB, Fajardo A, Kleinhesselink AR, et al. (2013) Trait‐based tests of coexistence mechanisms. *Ecology Letters* 16:1294-1306. https://doi.org/10.1111/ele.12157
[38] Chase JM, Myers JA (2011) Disentangling the importance of ecological niches from stochastic processes across scales. *Philosophical Transactions of the Royal Society B: Biological Sciences* 366:2351-2363. https://doi.org/10.1098/rstb.2011.0063
[39] Leibold MA, Holyoak M, Mouquet N, et al. (2004) The metacommunity concept: a framework for multi‐scale community ecology. *Ecology Letters* 7:601-613. https://doi.org/10.1111/j.1461-0248.2004.00608.x
[40] Storch D, Keil P, Jetz W (2012) Universal species–area and endemics–area relationships at continental scales. *Nature* 488:78-81. https://doi.org/10.1038/nature11226
[41] Mittelbach GG, Schemske DW, Cornell HV, et al. (2007) Evolution and the latitudinal diversity gradient: speciation, extinction and biogeography. *Ecology Letters* 10:315-331. https://doi.org/10.1111/j.1461-0248.2007.01020.x
[42] Brown JH (2014) Why are there so many species in the tropics? *Journal of Biogeography* 41:8-22. https://doi.org/10.1111/jbi.12228
[43] Willig MR, Kaufman DM, Stevens RD (2003) Latitudinal Gradients of Biodiversity: Pattern, Process, Scale, and Synthesis. *Annual Review of Ecology, Evolution, and Systematics* 34:273-309. https://doi.org/10.1146/annurev.ecolsys.34.012103.144032
[44] Hillebrand H (2004) On the Generality of the Latitudinal Diversity Gradient. *The American Naturalist* 163:192-211. https://doi.org/10.1086/381004
[45] Jablonski D, Roy K, Valentine JW (2006) Out of the Tropics: Evolutionary Dynamics of the Latitudinal Diversity Gradient. *Science* 314:102-106. https://doi.org/10.1126/science.1130880
[46] Weir JT, Schluter D (2007) The Latitudinal Gradient in Recent Speciation and Extinction Rates of Birds and Mammals. *Science* 315:1574-1576. https://doi.org/10.1126/science.1135590
[47] Schluter D (2016) Speciation, Ecological Opportunity, and Latitude. *The American Naturalist* 187:1-18. https://doi.org/10.1086/684193
[48] McGill BJ, Etienne RS, Gray JS, et al. (2007) Species abundance distributions: moving beyond single prediction theories to integration within an ecological framework. *Ecology Letters* 10:995-1015. https://doi.org/10.1111/j.1461-0248.2007.01094.x
[49] Rohde K (1992) Latitudinal Gradients in Species Diversity: The Search for the Primary Cause. *Oikos* 65:514. https://doi.org/10.2307/3545569
[51] McGill BJ (2003) A test of the unified neutral theory of biodiversity. *Nature* 422:881-885. https://doi.org/10.1038/nature01583
[52] White EP, Thibault KM, Xiao X (2012) Characterizing species abundance distributions across taxa and ecosystems using a simple maximum entropy model. *Ecology* 93:1772-1778. https://doi.org/10.1890/11-2177.1
[53] Clark JS (2012) The coherence problem with the Unified Neutral Theory of Biodiversity. *Trends in Ecology & Evolution* 27:198-202. https://doi.org/10.1016/j.tree.2012.02.001
[55] Locey KJ, Lennon JT (2016) Scaling laws predict global microbial diversity. *Proceedings of the National Academy of Sciences* 113:5970-5975. https://doi.org/10.1073/pnas.1521291113
[56] Condit R, Pitman N, Leigh EG, et al. (2002) Beta-Diversity in Tropical Forest Trees. *Science* 295:666-669. https://doi.org/10.1126/science.1066854
[59] Cardinale BJ, Duffy JE, Gonzalez A, et al. (2012) Biodiversity loss and its impact on humanity. *Nature* 486:59-67. https://doi.org/10.1038/nature11148
[60] Hooper DU, Adair EC, Cardinale BJ, et al. (2012) A global synthesis reveals biodiversity loss as a major driver of ecosystem change. *Nature* 486:105-108. https://doi.org/10.1038/nature11118
[61] Tilman D, Reich PB, Knops J, et al. (2001) Diversity and Productivity in a Long-Term Grassland Experiment. *Science* 294:843-845. https://doi.org/10.1126/science.1060391
[62] Tilman D, Reich PB, Knops JMH (2006) Biodiversity and ecosystem stability in a decade-long grassland experiment. *Nature* 441:629-632. https://doi.org/10.1038/nature04742
[64] Loreau M, Naeem S, Inchausti P, et al. (2001) Biodiversity and Ecosystem Functioning: Current Knowledge and Future Challenges. *Science* 294:804-808. https://doi.org/10.1126/science.1064088
[65] Loreau M, Hector A (2001) Partitioning selection and complementarity in biodiversity experiments. *Nature* 412:72-76. https://doi.org/10.1038/35083573
[66] Isbell F, Calcagno V, Hector A, et al. (2011) High plant diversity is needed to maintain ecosystem services. *Nature* 477:199-202. https://doi.org/10.1038/nature10282
[67] Reich PB, Tilman D, Isbell F, et al. (2012) Impacts of Biodiversity Loss Escalate Through Time as Redundancy Fades. *Science* 336:589-592. https://doi.org/10.1126/science.1217909
[68] Cardinale BJ, Wright JP, Cadotte MW, et al. (2007) Impacts of plant diversity on biomass production increase through time because of species complementarity. *Proceedings of the National Academy of Sciences* 104:18123-18128. https://doi.org/10.1073/pnas.0709069104
[69] Duffy JE (2009) Why biodiversity is important to the functioning of real‐world ecosystems. *Frontiers in Ecology and the Environment* 7:437-444. https://doi.org/10.1890/070195
[70] Hautier Y, Tilman D, Isbell F, et al. (2015) Anthropogenic environmental changes affect ecosystem stability via biodiversity. *Science* 348:336-340. https://doi.org/10.1126/science.aaa1788
[72] Gonzalez A, Germain RM, Srivastava DS, et al. (2020) Scaling‐up biodiversity‐ecosystem functioning research. *Ecology Letters* 23:757-776. https://doi.org/10.1111/ele.13456
[73] Duffy JE, Godwin CM, Cardinale BJ (2017) Biodiversity effects in the wild are common and as strong as key drivers of productivity. *Nature* 549:261-264. https://doi.org/10.1038/nature23886
[74] Brown JH, Gillooly JF, Allen AP, et al. (2004) TOWARD A METABOLIC THEORY OF ECOLOGY. *Ecology* 85:1771-1789. https://doi.org/10.1890/03-9000
[75] White CR, Seymour RS (2003) Mammalian basal metabolic rate is proportional to body mass 2/3. *Proceedings of the National Academy of Sciences* 100:4046-4049. https://doi.org/10.1073/pnas.0436428100
[76] Kolokotrones T, Van Savage, Deeds EJ, et al. (2010) Curvature in metabolic scaling. *Nature* 464:753-756. https://doi.org/10.1038/nature08920
[77] Dodds PS, Rothman DH, Weitz JS (2001) Re-examination of the “3/4-law” of Metabolism. *Journal of Theoretical Biology* 209:9-27. https://doi.org/10.1006/jtbi.2000.2238
[78] Savage VM, Gillooly JF, Woodruff WH, et al. (2004) The predominance of quarter‐power scaling in biology. *Functional Ecology* 18:257-282. https://doi.org/10.1111/j.0269-8463.2004.00856.x
[79] Banavar JR, Moses ME, Brown JH, et al. (2010) A general basis for quarter-power scaling in animals. *Proceedings of the National Academy of Sciences* 107:15816-15820. https://doi.org/10.1073/pnas.1009974107
[80] Gillooly JF, Brown JH, West GB, et al. (2001) Effects of Size and Temperature on Metabolic Rate. *Science* 293:2248-2251. https://doi.org/10.1126/science.1061967
[81] Price CA, Weitz JS, Savage VM, et al. (2012) Testing the metabolic theory of ecology. *Ecology Letters* 15:1465-1474. https://doi.org/10.1111/j.1461-0248.2012.01860.x
[82] Kearney MR, White CR (2012) Testing Metabolic Theories. *The American Naturalist* 180:546-565. https://doi.org/10.1086/667860
[84] Clark JS (2009) Beyond neutral science. *Trends in Ecology & Evolution* 24:8-15. https://doi.org/10.1016/j.tree.2008.09.004
[85] Fisher CK, Mehta P (2014) The transition between the niche and neutral regimes in ecology. *Proceedings of the National Academy of Sciences* 111:13111-13116. https://doi.org/10.1073/pnas.1405637111
[86] Kraft NJB, Valencia R, Ackerly DD (2008) Functional Traits and Niche-Based Tree Community Assembly in an Amazonian Forest. *Science* 322:580-582. https://doi.org/10.1126/science.1160662
[87] Violle C, Navas M, Vile D, et al. (2007) Let the concept of trait be functional!. *Oikos* 116:882-892. https://doi.org/10.1111/j.0030-1299.2007.15559.x
[88] Kunstler G, Falster D, Coomes DA, et al. (2016) Plant functional traits have globally consistent effects on competition. *Nature* 529:204-207. https://doi.org/10.1038/nature16476
[89] Díaz S, Kattge J, Cornelissen JHC, et al. (2016) The global spectrum of plant form and function. *Nature* 529:167-171. https://doi.org/10.1038/nature16489
[90] Wright IJ, Reich PB, Westoby M, et al. (2004) The worldwide leaf economics spectrum. *Nature* 428:821-827. https://doi.org/10.1038/nature02403
[91] Cadotte MW, Tucker CM (2017) Should Environmental Filtering be Abandoned? *Trends in Ecology & Evolution* 32:429-437. https://doi.org/10.1016/j.tree.2017.03.004
[94] Laliberté E, Legendre P (2010) A distance‐based framework for measuring functional diversity from multiple traits. *Ecology* 91:299-305. https://doi.org/10.1890/08-2244.1
[95] Wardle DA (2016) Do experiments exploring plant diversity–ecosystem functioning relationships inform how biodiversity loss impacts natural ecosystems? *Journal of Vegetation Science* 27:646-653. https://doi.org/10.1111/jvs.12399
[96] Hastings A (2004) Transients: the key to long-term ecological understanding? *Trends in Ecology & Evolution* 19:39-45. https://doi.org/10.1016/j.tree.2003.09.007
[97] Guerrero-Ramírez NR, Craven D, Reich PB, et al. (2017) Diversity-dependent temporal divergence of ecosystem functioning in experimental ecosystems. *Nature Ecology & Evolution* 1:1639-1642. https://doi.org/10.1038/s41559-017-0325-1
[98] Scheffer M, Bascompte J, Brock WA, et al. (2009) Early-warning signals for critical transitions. *Nature* 461:53-59. https://doi.org/10.1038/nature08227
[99] Chase JM, Knight TM (2013) Scale‐dependent effect sizes of ecological drivers on biodiversity: why standardised sampling is not enough. *Ecology Letters* 16:17-26. https://doi.org/10.1111/ele.12112
[100] Chase JM, McGill BJ, McGlinn DJ, et al. (2018) Embracing scale‐dependence to achieve a deeper understanding of biodiversity and its change across communities. *Ecology Letters* 21:1737-1751. https://doi.org/10.1111/ele.13151
[101] Ning D, Yuan M, Wu L, et al. (2020) A quantitative framework reveals ecological drivers of grassland microbial community assembly in response to warming. *Nature Communications* 11:4717. https://doi.org/10.1038/s41467-020-18560-z
[103] Shoemaker LG, Sullivan LL, Donohue I, et al. (2020) Integrating the underlying structure of stochasticity into community ecology. *Ecology* 101:e02922. https://doi.org/10.1002/ecy.2922
[104] Gsell AS, Scharfenberger U, Özkundakci D, et al. (2016) Evaluating early-warning indicators of critical transitions in natural aquatic ecosystems. *Proceedings of the National Academy of Sciences* 113:E8089-E8095. https://doi.org/10.1073/pnas.1608242113
[105] Li L, Li SM, Sun JH, et al. (2007) Diversity enhances agricultural productivity via rhizosphere phosphorus facilitation on phosphorus-deficient soils. *Proceedings of the National Academy of Sciences* 104:11192-11196. https://doi.org/10.1073/pnas.0704591104
[106] Liang J, Crowther TW, Picard N, et al. (2016) Positive biodiversity-productivity relationship predominant in global forests. *Science* 354:aaf8957. https://doi.org/10.1126/science.aaf8957
[107] Huang Y, Chen Y, Castro-Izaguirre N, et al. (2018) Impacts of species richness on productivity in a large-scale subtropical forest experiment. *Science* 362:80-83. https://doi.org/10.1126/science.aat6405
[108] Craven D, Isbell F, Manning P, et al. (2016) Plant diversity effects on grassland productivity are robust to both nutrient enrichment and drought. *Philosophical Transactions of the Royal Society B: Biological Sciences* 371:20150277. https://doi.org/10.1098/rstb.2015.0277
[109] Cadotte MW, Cardinale BJ, Oakley TH (2008) Evolutionary history and the effect of biodiversity on plant productivity. *Proceedings of the National Academy of Sciences* 105:17012-17017. https://doi.org/10.1073/pnas.0805962105
[110] Tamburini G, Bommarco R, Wanger TC, et al. (2020) Agricultural diversification promotes multiple ecosystem services without compromising yield. *Science Advances* 6:eaba1715. https://doi.org/10.1126/sciadv.aba1715
[111] Gilbert JA, van der Lelie D, Zarraonaindia I (2014) Microbial terroir for wine grapes. *Proceedings of the National Academy of Sciences* 111:5-6. https://doi.org/10.1073/pnas.1320471110
[112] Bokulich NA, Thorngate JH, Richardson PM, et al. (2014) Microbial biogeography of wine grapes is conditioned by cultivar, vintage, and climate. *Proceedings of the National Academy of Sciences* 111:E139-E148. https://doi.org/10.1073/pnas.1317377110
[113] Burns KN, Bokulich NA, Cantu D, et al. (2016) Vineyard soil bacterial diversity and composition revealed by 16S rRNA genes: Differentiation by vineyard management. *Soil Biology and Biochemistry* 103:337-348. https://doi.org/10.1016/j.soilbio.2016.09.007
[114] Hendgen M, Hoppe B, Döring J, et al. (2018) Effects of different management regimes on microbial biodiversity in vineyard soils. *Scientific Reports* 8:9393. https://doi.org/10.1038/s41598-018-27743-0
[115] Capozzi V, Garofalo C, Chiriatti MA, et al. (2015) Microbial terroir and food innovation: The case of yeast biodiversity in wine. *Microbiological Research* 181:75-83. https://doi.org/10.1016/j.micres.2015.10.005
[116] Dornelas M, Antão LH, Moyes F, et al. (2018) BioTIME: A database of biodiversity time series for the Anthropocene. *Global Ecology and Biogeography* 27:760-786. https://doi.org/10.1111/geb.12729
[117] Jetz W, McGeoch MA, Guralnick R, et al. (2019) Essential biodiversity variables for mapping and monitoring species populations. *Nature Ecology & Evolution* 3:539-551. https://doi.org/10.1038/s41559-019-0826-1
[118] Maitner BS, Boyle B, Casler N, et al. (2018) The bien r package: A tool to access the Botanical Information and Ecology Network (BIEN) database. *Methods in Ecology and Evolution* 9:373-379. https://doi.org/10.1111/2041-210x.12861
[119] Sunagawa S, Coelho LP, Chaffron S, et al. (2015) Structure and function of the global ocean microbiome. *Science* 348:1261359. https://doi.org/10.1126/science.1261359
[120] Thompson LR, Sanders JG, McDonald D, et al. (2017) A communal catalogue reveals Earth’s multiscale microbial diversity. *Nature* 551:457-463. https://doi.org/10.1038/nature24621
[121] Magurran AE, Baillie SR, Buckland ST, et al. (2010) Long-term datasets in biodiversity research and monitoring: assessing change in ecological communities through time. *Trends in Ecology & Evolution* 25:574-582. https://doi.org/10.1016/j.tree.2010.06.016
[122] Jost L (2006) Entropy and diversity. *Oikos* 113:363-375. https://doi.org/10.1111/j.2006.0030-1299.14714.x
[123] Webb CO, Ackerly DD, Kembel SW (2008) Phylocom: software for the analysis of phylogenetic community structure and trait evolution. *Bioinformatics* 24:2098-2100. https://doi.org/10.1093/bioinformatics/btn358
[124] Kembel SW, Cowan PD, Helmus MR, et al. (2010) Picante: R tools for integrating phylogenies and ecology. *Bioinformatics* 26:1463-1464. https://doi.org/10.1093/bioinformatics/btq166
[125] Hsieh TC, Ma KH, Chao A (2016) iNEXT: an R package for rarefaction and extrapolation of species diversity (H ill numbers). *Methods in Ecology and Evolution* 7:1451-1456. https://doi.org/10.1111/2041-210x.12613
[126] Ovaskainen O, Tikhonov G, Norberg A, et al. (2017) How to make more out of community data? A conceptual framework and its implementation as models and software. *Ecology Letters* 20:561-576. https://doi.org/10.1111/ele.12757
[127] Warton DI, Blanchet FG, O’Hara RB, et al. (2015) So Many Variables: Joint Modeling in Community Ecology. *Trends in Ecology & Evolution* 30:766-779. https://doi.org/10.1016/j.tree.2015.09.007
[128] Dakos V, Carpenter SR, Brock WA, et al. (2012) Methods for Detecting Early Warnings of Critical Transitions in Time Series Illustrated Using Simulated Ecological Data. *PLoS ONE* 7:e41010. https://doi.org/10.1371/journal.pone.0041010
[129] Hill MO (1973) Diversity and Evenness: A Unifying Notation and Its Consequences. *Ecology* 54:427-432. https://doi.org/10.2307/1934352
[130] Gotelli NJ, Colwell RK (2001) Quantifying biodiversity: procedures and pitfalls in the measurement and comparison of species richness. *Ecology Letters* 4:379-391. https://doi.org/10.1046/j.1461-0248.2001.00230.x
[131] Boettiger C, Hastings A (2012) Quantifying limits to detection of early warning for critical transitions. *Journal of The Royal Society Interface* 9:2527-2539. https://doi.org/10.1098/rsif.2012.0125
[132] Marquet PA, Allen AP, Brown JH, et al. (2014) On Theory in Ecology. *BioScience* 64:701-710. https://doi.org/10.1093/biosci/biu098
[133] Fukami T (2015) Historical Contingency in Community Assembly: Integrating Niches, Species Pools, and Priority Effects. *Annual Review of Ecology, Evolution, and Systematics* 46:1-23. https://doi.org/10.1146/annurev-ecolsys-110411-160340
[134] Mittelbach GG, Schemske DW (2015) Ecological and evolutionary perspectives on community assembly. *Trends in Ecology & Evolution* 30:241-247. https://doi.org/10.1016/j.tree.2015.02.008
[135] Stroud JT, Bush MR, Ladd MC, et al. (2015) Is a community still a community? Reviewing definitions of key terms in community ecology. *Ecology and Evolution* 5:4757-4765. https://doi.org/10.1002/ece3.1651
[136] Logue JB, Mouquet N, Peter H, et al. (2011) Empirical approaches to metacommunities: a review and comparison with theory. *Trends in Ecology & Evolution* 26:482-491. https://doi.org/10.1016/j.tree.2011.04.009
[137] Scheffer M, Carpenter S, Foley JA, et al. (2001) Catastrophic shifts in ecosystems. *Nature* 413:591-596. https://doi.org/10.1038/35098000
[138] Scheffer M, Carpenter SR, Dakos V, et al. (2015) Generic Indicators of Ecological Resilience: Inferring the Chance of a Critical Transition. *Annual Review of Ecology, Evolution, and Systematics* 46:145-167. https://doi.org/10.1146/annurev-ecolsys-112414-054242
[139] Dakos V, Matthews B, Hendry AP, et al. (2019) Ecosystem tipping points in an evolving world. *Nature Ecology & Evolution* 3:355-362. https://doi.org/10.1038/s41559-019-0797-2
[140] Clements CF, Ozgul A (2018) Indicators of transitions in biological systems. *Ecology Letters* 21:905-919. https://doi.org/10.1111/ele.12948
[141] Clements CF, McCarthy MA, Blanchard JL (2019) Early warning signals of recovery in complex systems. *Nature Communications* 10:1681. https://doi.org/10.1038/s41467-019-09684-y
[142] Bury TM, Sujith RI, Pavithran I, et al. (2021) Deep learning for early warning signals of tipping points. *Proceedings of the National Academy of Sciences* 118:e2106140118. https://doi.org/10.1073/pnas.2106140118
[143] Arani BMS, Carpenter SR, Lahti L, et al. (2021) Exit time as a measure of ecological resilience. *Science* 372:eaay4895. https://doi.org/10.1126/science.aay4895
[144] Rietkerk M, Bastiaansen R, Banerjee S, et al. (2021) Evasion of tipping in complex systems through spatial pattern formation. *Science* 374:eabj0359. https://doi.org/10.1126/science.abj0359
[145] Ratajczak Z, Carpenter SR, Ives AR, et al. (2018) Abrupt Change in Ecological Systems: Inference and Diagnosis. *Trends in Ecology & Evolution* 33:513-526. https://doi.org/10.1016/j.tree.2018.04.013
[146] Hughes TP, Linares C, Dakos V, et al. (2013) Living dangerously on borrowed time during slow, unrecognized regime shifts. *Trends in Ecology & Evolution* 28:149-155. https://doi.org/10.1016/j.tree.2012.08.022
[147] Pontarp M, Bunnefeld L, Cabral JS, et al. (2019) The Latitudinal Diversity Gradient: Novel Understanding through Mechanistic Eco-evolutionary Models. *Trends in Ecology & Evolution* 34:211-223. https://doi.org/10.1016/j.tree.2018.11.009
[148] Rabosky DL, Chang J, Title PO, et al. (2018) An inverse latitudinal gradient in speciation rate for marine fishes. *Nature* 559:392-395. https://doi.org/10.1038/s41586-018-0273-1
[149] Antonelli A, Zizka A, Carvalho FA, et al. (2018) Amazonia is the primary source of Neotropical biodiversity. *Proceedings of the National Academy of Sciences* 115:6034-6039. https://doi.org/10.1073/pnas.1713819115
[150] Fine PVA (2015) Ecological and Evolutionary Drivers of Geographic Variation in Species Diversity. *Annual Review of Ecology, Evolution, and Systematics* 46:369-392. https://doi.org/10.1146/annurev-ecolsys-112414-054102
[151] Mannion PD, Upchurch P, Benson RBJ, et al. (2014) The latitudinal biodiversity gradient through deep time. *Trends in Ecology & Evolution* 29:42-50. https://doi.org/10.1016/j.tree.2013.09.012
[152] Stork NE (2018) How Many Species of Insects and Other Terrestrial Arthropods Are There on Earth? *Annual Review of Entomology* 63:31-45. https://doi.org/10.1146/annurev-ento-020117-043348
[153] Mora C, Tittensor DP, Adl S, et al. (2011) How Many Species Are There on Earth and in the Ocean? *PLoS Biology* 9:e1001127. https://doi.org/10.1371/journal.pbio.1001127
[154] Appeltans W, Ahyong ST, Anderson G, et al. (2012) The Magnitude of Global Marine Species Diversity. *Current Biology* 22:2189-2202. https://doi.org/10.1016/j.cub.2012.09.036
[158] Stevens GC (1989) The Latitudinal Gradient in Geographical Range: How so Many Species Coexist in the Tropics. *The American Naturalist* 133:240-256. https://doi.org/10.1086/284913
[159] Schemske DW, Mittelbach GG, Cornell HV, et al. (2009) Is There a Latitudinal Gradient in the Importance of Biotic Interactions? *Annual Review of Ecology, Evolution, and Systematics* 40:245-269. https://doi.org/10.1146/annurev.ecolsys.39.110707.173430
[160] Currie DJ, Mittelbach GG, Cornell HV, et al. (2004) Predictions and tests of climate‐based hypotheses of broad‐scale variation in taxonomic richness. *Ecology Letters* 7:1121-1134. https://doi.org/10.1111/j.1461-0248.2004.00671.x
[162] Ditlevsen PD, Johnsen SJ (2010) Tipping points: Early warning and wishful thinking. *Geophysical Research Letters* 37:L19703. https://doi.org/10.1029/2010gl044486
[163] Dai L, Vorselen D, Korolev KS, et al. (2012) Generic Indicators for Loss of Resilience Before a Tipping Point Leading to Population Collapse. *Science* 336:1175-1177. https://doi.org/10.1126/science.1219805
[164] Veraart AJ, Faassen EJ, Dakos V, et al. (2012) Recovery rates reflect distance to a tipping point in a living system. *Nature* 481:357-359. https://doi.org/10.1038/nature10723
[165] Carpenter SR, Cole JJ, Pace ML, et al. (2011) Early Warnings of Regime Shifts: A Whole-Ecosystem Experiment. *Science* 332:1079-1082. https://doi.org/10.1126/science.1203672
[166] Wang R, Dearing JA, Langdon PG, et al. (2012) Flickering gives early warning signals of a critical transition to a eutrophic lake state. *Nature* 492:419-422. https://doi.org/10.1038/nature11655
[167] Kéfi S, Guttal V, Brock WA, et al. (2014) Early Warning Signals of Ecological Transitions: Methods for Spatial Patterns. *PLoS ONE* 9:e92097. https://doi.org/10.1371/journal.pone.0092097
[169] Bestelmeyer BT, Ellison AM, Fraser WR, et al. (2011) Analysis of abrupt transitions in ecological systems. *Ecosphere* 2:art129. https://doi.org/10.1890/es11-00216.1
[172] Kéfi S, Rietkerk M, Alados CL, et al. (2007) Spatial vegetation patterns and imminent desertification in Mediterranean arid ecosystems. *Nature* 449:213-217. https://doi.org/10.1038/nature06111
[173] Lenton TM, Held H, Kriegler E, et al. (2008) Tipping elements in the Earth's climate system. *Proceedings of the National Academy of Sciences* 105:1786-1793. https://doi.org/10.1073/pnas.0705414105
