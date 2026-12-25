# Chapter 31. Quantitative genetics and the response to selection

**Status: Evolution by natural selection Partly verified (modern evidence [33, 35, 48, 57]); Price equation as a general partition of evolutionary change Verified as a mathematical identity (modern evidence [8, 10, 11]); multivariate selection response and quantitative genetics Partly verified as a short-term mathematical framework and Partly verified for long-term evolutionary trajectories (modern evidence [23, 27, 45, 52]).**

Related notes in this repository: [price-equation](../../theories/price-equation/THEORY.md), [multivariate-response-breeder-equation](../../theories/multivariate-response-breeder-equation/THEORY.md).

## 31.1 Statement and history

### 31.1.1 Statement of the theory

Charles Darwin and Alfred Russel Wallace introduced evolution by natural selection in 1858 [1]. Darwin set out the full argument in 1859 [2]. Within a population, individuals vary in traits, part of that variation is heritable, and survival and reproduction differ among individuals [1, 2]. Heritable variants favouring survival or reproduction grow more common across generations, altering populations and driving divergence [1, 2]. Drawing an analogy with artificial selection in domesticated species, Darwin argued that both processes shift population means [2].

### 31.1.2 History and key papers

In 1918, R. A. Fisher reconciled biometry with Mendelian inheritance. He introduced variance to partition variability into its constituent causes [7]. Sewall Wright and Fisher went on to define heritability as a dimensionless population parameter, which Jay Lush brought into livestock breeding [16, 20].

In 1970, George R. Price partitioned mean trait change into fitness–trait covariance and parent–offspring differences [5]. In 1972, he applied that decomposition to Fisher’s fundamental theorem (see Chapter 13; Chapter 1 treats Mendelian inheritance), showing that it describes the partial fitness change caused by selection [6]. His formulation also underpinned kin and group selection [8].

Multivariate theory followed soon after. In 1979, Russell Lande expressed single-generation multivariate response as the product of the additive genetic variance–covariance matrix and a selection gradient vector [3]. In 1983, Lande and Stevan J. Arnold used multiple regression to separate direct from indirect selection [4].

## 31.2 What the theory predicts

### 31.2.1 The Price equation: an exact partition of change

Under natural selection, heritable traits raising survival or reproduction shift in mean across generations [1, 2]. Price cast this single-generation change in exact mathematical form [5]. Let z denote trait value, w absolute fitness, w̄ mean ancestral fitness, and Δz the offspring–parent trait difference. Then

Δz̄ = Cov(w, z)/w̄ + E(wΔz)/w̄

where Cov(w, z)/w̄ is the covariance between relative fitness (w/w̄) and trait value (selection), and E(wΔz)/w̄ is the fitness-weighted parent–offspring difference (transmission bias, encompassing mutation, recombination, or environmental shifts) [5, 6]. When E(wΔz) = 0, Δz̄ reduces to Cov(w, z)/w̄ [5]. Queller proposed the Price equation as evolution’s most fundamental theorem, deriving from it Fisher’s average-excess equation, Robertson’s secondary theorem, the breeder’s equation, and Fisher’s fundamental theorem [11]. Frank showed that the ratio of selection to transmission bias provides a unifying framework for diverse problems, including multilevel selection [10].

![Figure 31.1](../figures/ch31/fig31_1_price_equation_partition.png)

**Figure 31.1. The Price equation partition of evolutionary change.** A two-panel schematic decomposing a single-generation change in mean trait value (Δz̄) into the selection term (Cov(w, z)/w̄, driven by differential reproductive success) and the transmission term (E(wΔz)/w̄, driven by non-zero parent–offspring deviation such as mutation, recombination, or environmental shift). Schematic drawn for this book; made with [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py).
Data source: Conceptual model from Price (1970) and Price (1972).

### 31.2.2 Breeder’s equation and Lande’s multivariate response

Lande’s equation predicts the single-generation response of m correlated traits [3]. With mean phenotypes z̄, m × m additive genetic matrix G, and selection gradient β, it takes the form:

Δz̄ = Gβ

where β = P⁻¹s for phenotypic matrix P and selection differential s [3, 4]. Off-diagonal entries in G accelerate, slow, or deflect evolution away from β, letting traits with βᵢ = 0 evolve through genetic correlation [3, 4]. Lande and Arnold added quadratic gradients (γ) for stabilising, disruptive, and correlational selection [4].

Barton, Etheridge, and Véber proved that as additive loci M → ∞, within-family genetic values follow a normal distribution whose variance is independent of ancestral traits up to an error of order 1∕M; simulations also suggest convergence can in some cases be as fast as 1∕M [21]. For comparing evolvability across traits, Houle argued that narrow-sense heritability is almost always an inappropriate measure and proposed mean-standardised additive genetic coefficients of variation instead; across 842 estimates, fitness-related traits showed higher additive genetic and nongenetic variability [12]. Hansen and Houle derived multivariate and conditional evolvability from Lande’s equation [13]. On variance maintenance, Lande’s linked-loci model (*Drosophila*, maize, mice) concluded that mutation can sustain large variation under stabilising selection [17]. Turelli showed that equilibrium variance depends on mutation rates, effect sizes, and selection intensity; Lande’s hypothesis was not refuted, he concluded, but its validity can be determined only with additional data and mathematics [18].

![Figure 31.2](../figures/ch31/fig31_2_g_matrix_deflection.png)

**Figure 31.2. Direct selection gradients and genetic-covariance deflection in two-trait evolution.** A two-dimensional trait space illustrating the additive genetic variance–covariance ellipse (G), the directional selection gradient vector (β), and the resulting single-generation response vector (Δz̄ = Gβ), showing how strong positive or negative genetic covariance deflects the evolutionary trajectory away from β. Schematic drawn for this book; made with [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py).
Data source: Conceptual model from Lande (1979) and Lande and Arnold (1983).

![Figure 31.5](../figures/ch31/fig31_5_g_matrix_response_deflection_concept.png)

**Figure 31.5. Multivariate response to selection: the G matrix and evolutionary deflection.** (a) Lande’s multivariate breeder’s equation, Δz̄ = Gβ, in two-trait space (z₁, z₂) [3, 4]. The genetic variance–covariance matrix (G, teal ellipse) defines a major axis of greatest additive genetic variance, the genetic line of least resistance (g_max). When the selection gradient (β, coral arrow) points away from g_max, genetic covariance deflects the evolutionary response vector (Δz̄, navy arrow) toward g_max by a deflection angle θ. (b) Contrast between constrained and unconstrained responses [3, 4]. Strong genetic covariance unaligned with β yields a slow, strongly deflected response (top), whereas selection aligned with g_max or independent traits with a circular G matrix permit rapid evolution directly in the direction of selection (bottom). Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [3, 4].

### 31.2.3 The G matrix and evolution along lines of least resistance

The geometry of G captures multivariate additive genetic variance and can bias evolutionary trajectories [28]. Schluter examined adaptive radiation along genetic lines of least resistance [22]. Walsh and Blows argued that this geometric view reconciles abundant single-trait variation with strong selection through substantial multivariate constraints [25].

Empirical tests pull in different directions. Comparing observed G matrices with zero-covariance matrices, Agrawal and Stinchcombe found no net tendency for covariances to constrain adaptation because constraint and facilitation balanced out, though data heterogeneity limited certainty [26]. In contrast, Bolstad et al. found clear constraints in floral morphology across 24 *Dalechampia scandens* populations, especially in integrated traits, even though evolvabilities appeared too large for simple constraints [29]. Across >50,000 Drosophilid wings, Houle et al. observed strong positive relationships linking mutational variation, standing variation, and 40 million years of divergence, yet evolutionary rates remained very low relative to available variation, challenging simple constraints [30].

## 31.3 Evidence for

### 31.3.1 Responses to artificial selection in crops and livestock

Domesticated species supplied the earliest direct evidence. Darwin and Wallace assembled observations from natural history, morphology, biogeography, and domesticated species, with Darwin emphasising the consistent shifts produced by artificial selection [1, 2]. Modern animal breeding confirms continued rapid genetic change, often accompanied by fitness effects, and shows that quantitative traits are typically highly polygenic and adequately modelled by the infinitesimal model [15]. Genomic selection has more than doubled genetic progress in some major livestock species [66]. In maize (*Zea mays*), the Illinois Long-Term Selection Experiment ran for 103 cycles, producing nine related populations with extreme grain protein and oil concentration [54].

### 31.3.2 Selection gradients in wild populations (Lande–Arnold regression)

Lande first applied Δz̄ = Gβ to mammalian brain-to-body allometry [3]. Lande and Arnold then separated direct gradients (β, γ) from selection differentials (s) in nature [4]. Compiling 63 studies (62 species, >2,500 estimates, >80% morphological), Kingsolver et al. found exponential distributions for |β| (median 0.16) and |γ| (median 0.10, symmetric about 0) [33]. Hoekstra et al. found most |β| < 0.15, with sexual selection stronger than viability selection over months and years [34]. Across time (5,519 temporal replicates, 89 studies), Siepielski, DiBattista, and Carlson reported considerable yearly variation and frequent reversals [35]; once Morrissey and Hadfield accounted for sampling error, however, directional selection proved remarkably constant [37]. Across space (3,937 estimates, 60 studies), selection varied mainly in strength [36]. Kingsolver and Diamond (>4,600 estimates, 143 studies) saw little evidence that trade-offs or fluctuating direction strongly reduced directional selection in most systems, though correlated selection often weakened selection on size [38].

### 31.3.3 Long-term pedigrees and replicated selection lines

Multi-decade individual-based studies enable lifetime fitness estimation and direct generational linkage [46]. Animal models then separate genetic from environmental variance [44, 45]. In wild red deer (*Cervus elaphus*), Kruuk et al. found no evidence of significant total-fitness heritability, partly because environmental variance in longevity was large [47]. Across 19 wild bird and mammal populations, by contrast, Bonnet et al. found often substantial additive genetic variance in relative fitness, averaging twice previous estimates and large enough to affect population dynamics [52]. In Darwin’s finches (*Geospiza fortis*, *G. scandens*; 1972–2001), Grant and Grant showed short-term predictability alongside 30-year unpredictability driven by fluctuating environments and rare hybridisation [48].

Replicated laboratory lines test selection response directly. In *Drosophila melanogaster*, 55 generations of wing-tip height selection yielded responses of 8.6 ± 1.8, 15.1 ± 1.3, and 19.8 ± 1.5 mils in small (40), medium (200), and large (1,000) lines [55]. Selection for accelerated development across >600 generations produced ∼20% faster development through incomplete or soft sweeps [56]. In 10 replicated *Drosophila simulans* populations, thermal adaptation involved 99 selected alleles (mean s = 0.059) rising in different replicate subsets, demonstrating polygenic redundancy [57].

![Figure 31.3](../figures/ch31/published/barghi2019_fig2.jpg)

**Figure 31.3.** Adaptive response and phenotypic convergence in evolved replicates. (A) Triglyceride content and (B) resting metabolic rate (CO2 emission) of females and males in the ancestral population and in evolved replicates; (C) triglyceride content and (D) resting metabolic rate of females in each of 10 evolved replicates, compared with the ancestral population (dark khaki bands: 95% confidence intervals of the ancestral least-squares means). Bars show least-squares means and error bars 95% confidence intervals. Reproduced unchanged from Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128, Figure 2. https://doi.org/10.1371/journal.pbio.3000128. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## 31.4 Evidence against, and difficulties

### 31.4.1 Instability of the G matrix over generations

In practice, G rarely stays still. Lande’s equation assumes multivariate normality, weak or constant selection, and a stable G, yet finite population size, strong selection, linkage disequilibrium, and allele-frequency shifts all alter G [3, 4]. As Arnold et al. noted in 2008, no equations had been derived relating G stability to selection, population size, migration, and architecture [23]. Roff argued that drift alone can change G proportionally, and a survey could not reject drift as the main source of G variation [24].

Long-term field data bear this out. Across 25 years and almost 7,000 collared flycatcher (*Ficedula albicollis*) breeding attempts, Björklund, Husby, and Gustafsson documented significant, unpredictable changes in G [27]. Merilä, Sheldon, and Kruuk drew attention to the paradox of stasis: wild populations rarely show expected microevolution despite heritability and strong selection [32]. On macroevolutionary timescales, Uyeda et al. analysed >8,000 vertebrate body-size measurements and found bounded fluctuations (<1 Myr) punctuated by rare bursts (1–360 Myr) [31].

![Figure 31.4](../figures/ch31/fig31_4_predicted_vs_observed_response.png)

**Figure 31.4. Predicted versus observed multivariate response to selection in an empirical system.** A comparison of observed phenotypic shifts against predictions from Δz̄ = Gβ across multiple correlated traits, highlighting both agreement in short-term response and discrepancies caused by environmental covariance or G-matrix change. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch31_quantitative_figures.py`](../scripts/ch31_quantitative_figures.py).
Data source: [NEEDS SOURCE: public empirical dataset with estimated G matrix, selection gradients, and observed multi-trait response].

### 31.4.2 Omitted traits and environmental covariance bias selection gradients

Field estimates of β are easily distorted. Whenever omitted correlated traits affect fitness, or environmental covariances generate apparent selection without genetic response, estimated gradients become biased [4, 40]. In St Kilda Soay sheep (*Ovis aries*), Ozgul et al. showed that a 25-year decline in body size reflected climate-modified density-dependence with little evolutionary contribution [49]. Wilson et al. found that harsh environments coupled strong birthweight selection with low genetic variance, limiting microevolution [50].

Morrissey, Kruuk, and Wilson warned that observational wild studies likely violate the causal assumptions of the breeder’s equation, advocating the Robertson–Price identity instead [42]. Morrissey also distinguished direct gradients from extended gradients [41]. Statistical errors add to the problem: Stinchcombe et al. found that ≥78% of 33 *Evolution* papers (2002–2007) omitted doubling quadratic coefficients for γ [39]. Hadfield et al. showed that point-estimate BLUPs often bias tests of evolutionary change and left previously reported Soay sheep and great tit (*Parus major*) trends unsupported [43].

### 31.4.3 The Price equation is an identity, not a dynamical model

The Price equation is an exact accounting identity, not a dynamically sufficient model [5, 6]. Holding for any ancestor–descendant mapping without assumptions about genetics or mating, it requires external models of Cov(w, z) and E(wΔz) for multi-generation prediction [5, 6]. Ewens argued that Fisher’s fundamental theorem is mathematically exact yet of less biological value when mean fitness decreases in multi-locus systems [9]. Queller observed that fundamental theorems trade accuracy for simplicity [11].

## 31.5 Status and reasoning

### 31.5.1 Status label and its reasons

**Evolution by natural selection: Partly verified (modern evidence [33, 35, 48, 57]).** Evidence from Darwin and Wallace [1, 2], wild selection syntheses [33, 35], Darwin’s finches [48], and experimental evolution [57] is strong. Dynamics still vary across contexts and architectures, keeping it Partly verified.

**Price equation as a general partition of evolutionary change: Verified as a mathematical identity (modern evidence [8, 10, 11]).** Price established the algebraic decomposition of Δz̄ [5, 6]. Modern theory confirms its unifying role [8, 10, 11]. Because it is not a dynamical model, it is classed as Verified as a mathematical identity.

**Multivariate selection response and quantitative genetics: Partly verified as a short-term mathematical framework; Partly verified for long-term evolutionary trajectories (modern evidence [23, 27, 45, 52]).** Lande [3], Lande and Arnold [4], and wild fitness-variance studies [45, 52] support short-term use. Long-term extrapolation rests on G stability and environmental covariance that remain difficult to verify [3, 4, 23, 27, 32, 37]. It therefore stays Partly verified for long-term trajectories.

### 31.5.2 What would change the verdict

These verdicts can shift with new evidence. Upgrading long-term multivariate prediction from Partly verified to Verified would require replicated multi-generation wild studies showing that observed trajectories match Δz̄ = Gβ over tens to hundreds of generations, alongside analytical theory predicting how G evolves under finite population size, selection, and migration [23, 27]. Conversely, controlled studies that account for environmental covariance, omitted traits, and estimation uncertainty yet consistently fail to match single-generation predictions would weaken the short-term framework [32, 42, 43].

## 31.6 Plants, crops and grapevine

### 31.6.1 Genomic selection and multi-trait breeding indices

Domesticated plants anchored Darwin’s argument that directional selection shifts heritable traits [2], connecting agriculture to the domestication costs discussed in Chapter 10. Hazel established multi-trait selection indices [60]. Reviewing marker-assisted selection, Bernardo noted far fewer successful uses of mapped QTL than reported associations, with complex-trait QTL effect estimates often inconsistent [65]. Meuwissen, Hayes, and Goddard proposed genome-wide marker prediction, achieving simulated accuracies of 0.73 (BLUP) and 0.85 (Bayesian) against 0.32 for the largest least-squares effects [61]. Heffner, Sorrells, and Jannink outlined crop genomic selection [62], and reviews report tangible maize gains alongside genotype-by-environment and non-additive challenges [63, 64].

### 31.6.2 Heritability and genetic correlations of grapevine traits

Grapevine (*Vitis vinifera* L.) is a perennial with a long juvenile period [72, 74]. In a 279-cultivar panel (Vassal, France), Nicolas et al. found that linkage disequilibrium reached 0.2 over 9–458 kb, giving power for loci explaining >10% of variance when broad-sense heritability is >0.7 [72]. Across 127 traits and 63k SNPs, Flutre et al. detected 489 reliable QTLs and achieved prediction accuracy >0.42 for 50% of variables [68].

For anthocyanin, Fournier-Level et al. mapped a QTL explaining up to 62% of variation in Syrah × Grenache, and found five polymorphisms in three *VvMybA* genes explaining 84% across 141 cultivars [71]. In 120 Riesling × Gewurztraminer progeny, Duchêne et al. detected six phenology QTLs (budbreak, flowering, veraison), locating *VvFT* and a *CONSTANS*-like gene at flowering QTLs [70]. Costantini et al. mapped ripening, berry-size, and seed QTLs in 163 table-grape F1 progeny, noting a negative seedlessness–fruit-size correlation [73]. Across-population prediction to ten crosses (15 traits) yielded mean predictive ability of 0.6 for cross means and 0.26 within crosses [67]. Among 64 hybrids, *V. vinifera* ancestry spanned 11%–76% [69]. Combining genomic selection with polyploidisation has also been proposed [74].

## 31.7 How to test it with public data

### 31.7.1 Data

Testing quantitative-genetic predictions demands matched phenotypes, fitness components, and relatedness from pedigrees or markers [3, 4, 53]. The UK Biobank offers open genome-wide genotype and phenotype data for about 500,000 individuals [111]. Public pedigree or common-garden datasets must still be sourced before naming [NEEDS SOURCE: public pedigree or common-garden datasets for estimating G matrices and selection gradients].

### 31.7.2 Tools

Pedigree or genomic animal models estimate G and variance components [44, 51, 53, 98]. In Soay sheep, 37,037 SNPs matched pedigree heritabilities with lower standard errors [53]. Widely used software includes `MCMCglmm` [103], `lme4` [105], `sommer` [106], `BGLR` [107], `rrBLUP` [108], `GCTA` [104], and LD Score regression [109].

### 31.7.3 Analysis

Lande–Arnold regression estimates selection gradients (β, γ), doubling quadratic coefficients [4, 39]. Bayesian comparisons of G matrices use random skewers, common subspace analysis, and 4th-order covariance tensors [28], avoiding point-estimate BLUP trend tests [43]. Genomic polygenic-selection tests draw on GWAS summary statistics, resequencing, ancient DNA, or common gardens, applying overdispersion tests [82], singleton density scores [85], ancient transects [86], relatedness-matrix tests [87], and coalescent trees [89] while controlling for stratification [83, 84, 109] (Chapters 8, 9, 30).

### 31.7.4 What would break the framework

The multivariate breeder’s equation (Δz̄ = Gβ) fails if observed single-generation shifts systematically depart from Gβ even when G, β, and environmental effects are accurately measured [3, 4]. As an identity, the Price equation cannot be falsified. It is misapplied only when a non-zero E(wΔz)/w̄ term is ignored [5, 6].

## 31.8 Recent discoveries, 2015–2026

### 31.8.1 Genomic prediction and polygenic scores as quantitative genetics at SNP scale

Genome-wide association studies (GWAS) and genomic prediction have scaled quantitative genetics to millions of single-nucleotide polymorphisms (SNPs) [76]. Livestock breeding and human genetics now share the same toolkit. Wray et al. noted that livestock genomic estimated breeding values and human polygenic risk scores (PRS) rely on identical quantitative-genetic concepts, differing chiefly because smaller effective population sizes and larger families in livestock create longer linkage disequilibrium and higher relatedness than in unrelated human samples [75]. Applying GREML-LDMS to 44,126 unrelated individuals with ∼17 million imputed variants, Yang et al. estimated that imputed variants explained 56% (s.e. = 2.3%) of phenotypic variance for human height and 27% (s.e. = 2.5%) for body mass index (BMI), concluding that missing heritability was small [77].

Analysing 5.4 million individuals across diverse ancestries, Yengo et al. identified 12,111 independent height-associated SNPs in 7,209 non-overlapping genomic segments (∼21% of the genome), accounting for nearly all common SNP-based heritability [78]. Out-of-sample, these 12,111 SNPs explained 40% of variance in European-ancestry populations (45% for HapMap 3 SNPs) but only 10–20% (14–24%) in other ancestries despite similar effect sizes [78]. That decline carries clinical consequences. Martin et al. showed that Eurocentric GWAS bias makes current PRS several times more accurate in European-ancestry individuals, risking clinical health disparities [79]. Within the UK Biobank (245 traits, nine ancestry groups), Privé et al. found that prediction already drops within European ancestries and declines globally with genetic distance [80].

### 31.8.2 Genomic estimates of selection on polygenic traits

In 2014, Berg and Coop paired GWAS effect sizes with cross-population allele frequencies to test for polygenic adaptation [82]. Subsequent studies reported recent selection on human height, including two episodes in 230 ancient West Eurasians (6500–300 BC) [86] and shifts over ∼100 generations (2,000–3,000 years) detected by the singleton density score in over 3,000 genomes [85]. Re-analysis soon unsettled those findings. When Sohail et al. and Berg et al. repeated European height analyses in the more homogeneous UK Biobank in place of the GIANT meta-analysis, previous signals were strongly attenuated or absent, showing that polygenic scores built from sub-significant SNPs are highly sensitive to uncorrected population stratification [83, 84].

Edge and Coop reconstructed historical polygenic-score trajectories using coalescent trees [89]. Josephs et al. introduced conditional relatedness-matrix tests combining genomic data with common-garden traits in maize [87]. Theoretically, Yair and Coop showed that stabilising selection around a shared optimum erodes variance at shared GWAS loci, reduces portability, and can lead polygenic scores to overstate genetic differences among populations substantially [88]. Across 28 UK Biobank traits (N = 126,752), Zeng et al. detected significant signatures of selection in 23 traits, consistent with negative selection, with an average of 6% of SNPs having nonzero effects and explaining 22% of variance [90]. Experimental evolution in *D. simulans* and the adaptive-architecture framework of Barghi, Hermisson, and Schlötterer point to heterogeneity among loci and non-parallelism between replicates as hallmarks of polygenic adaptation [57, 59].

### 31.8.3 Epistasis and its share of trait variance

Additive variance usually dominates measured genetic variance. Combining empirical data with theory in 2008, Hill, Goddard, and Visscher concluded that additive variance typically accounts for over half, and often close to 100%, of total genetic variance even when genes interact [19]. Across 79 traits in 6,715 unrelated European Americans, Zhu et al. found an average dominance variance of 0.03 against 0.15 for additive variance, with no substantial dominance replicating in 11,965 individuals [95]. Across 70 traits in 254,679 unrelated UK Biobank individuals (1.1 million SNPs), Hivert et al. obtained an average additive variance of 0.208, negligible dominance variance (0.001), and an average additive-by-additive epistatic variance of 0.055 that did not differ significantly from zero because of large sampling variance; precise epistatic estimates, they concluded, require millions of unrelated individuals [92].

Variance partitioning does not settle the mechanism. Huang and Mackay showed that alternative parameterisations of genetic effects can capture most genetic variance, arguing that variance components cannot infer underlying genetic architecture [93]. In a large yeast intercross, Forsberg et al. identified capacitating interaction networks where individual additive variance depended strongly on interacting allele frequencies and accounting for interactions often improved phenotype modelling [94]. Evidence on rare variants also diverges: whole-genome sequencing of 25,465 unrelated European-ancestry individuals yielded heritability estimates of 0.68 (s.e. = 0.10) for height and 0.30 (s.e. = 0.10) for BMI, implicating rare variants in low-LD regions as a major source of missing heritability [81], whereas 394,783 UK Biobank exomes showed that rare coding variant burdens explained only 1.3% (s.e. = 0.03%) of variance on average across 22 traits [96].

## 31.9 Common mistakes

Several conceptual errors recur across quantitative-genetic studies. One is treating the Price equation as a dynamical predictive law when it is a single-generation identity requiring a transmission model [5, 6]. Another is confusing a selection differential (s) with a selection gradient (β), or inferring direct selection from correlated shifts [4]. Researchers also go astray by assuming that G stays constant long-term, or that high single-trait heritability guarantees rapid evolution despite opposing genetic covariances [3, 4, 27].

Empirical analyses and estimation steps bring their own traps. Applying the breeder’s equation to observational field studies without accounting for omitted traits or environmental covariances invites biased inference [40, 42]. Comparing narrow-sense heritabilities across traits as evolvability misleads in place of mean-standardised additive genetic variance [12, 14]. Finally, failing to double quadratic regression coefficients biases γ [39], and testing evolutionary trends with point-estimate BLUPs without accounting for uncertainty and drift distorts conclusions [43].

## 31.10 Open questions

### 31.10.1 Does G evolve predictably over long timescales?

How stable G remains over hundreds to thousands of generations, and how much macroevolutionary divergence reflects genetic constraint versus shifting adaptive surfaces, remains unresolved [3, 23]. In 2008, no analytical theory connected G stability to selection, population size, migration, and genetic architecture [23]. Empirical results conflict. Collared flycatcher G matrices shifted unpredictably over 25 years [27], whereas mutational and standing variation predicted 40 million years of Drosophilid wing divergence [30], and vertebrate body-size data showed bounded short-term fluctuations [31]. Whether evolvability itself is shaped by selection or is a by-product also remains open [97]. Settling this requires long-term comparative G estimates paired with known selection histories [23, 28].

### 31.10.2 How much do rare variants and epistasis add to response to selection?

Additive variance dominates estimated genetic variance in outbred populations [19, 92]. Even so, the contribution of rare variants and epistasis to multi-generation selection response remains uncertain. Rare variants in low-LD regions are implicated as a major source of missing heritability [81], yet rare coding burdens explained only 1.3% of variance on average [96]. Statistical epistatic variance in human GWAS is indistinguishable from zero even in 254,679 individuals [92]; by contrast, yeast intercrosses show that interacting allele frequencies alter individual additive effects [94], and model-organism reviews argue that epistasis creates hidden variation [91]. Resolving these contributions requires multi-generation genomic tracking in millions of individuals or replicated crosses [92, 94].

### 31.10.3 Is response to selection predictable over many generations?

Short-term evolution can be predicted from selection and inheritance, as in Darwin’s finches [48]. Over longer spans, fluctuating environments alter selection [48] and G matrices shift unpredictably [27]; stasis also persists in many wild populations [32]. Even in a constant environment, *Escherichia coli* fitness gains showed no evidence of levelling off after 50,000 generations under epistasis and clonal interference [58]. Plants introduce another complication. Somatic mutations in plants can be passed on to gametes, yet their rate, selective effects, and fates remain poorly understood [110], leaving open how clonal propagation, somatic variation, and long lifespans modify the selection and transmission terms of the Price equation [5] [NEEDS SOURCE: estimates of G matrices or response to selection in clonal or perennial plants]. Determining predictability’s horizon requires replicated long-term studies tracking phenotypes, environments, and genomes [48, 57].

### 31.10.4 Can selection gradients in the wild be tied to specific genes?

Disentangling environmental covariances and omitted traits from direct selection gradients in wild populations remains difficult [4, 42]. Wild GWAS identifies trait-associated regions in nature but faces challenges from spatial and temporal population structure [101]. Rockman argued that discoverable large-effect quantitative trait nucleotides may be unrepresentative of the small-effect polygenes often driving evolution [99]. Barrett and Hoekstra likewise cautioned against labelling loci adaptive without testing fitness consequences in a genomic context [100]. De novo *Agouti* mutations drove rapid coat-colour adaptation in deer mice [102]. Most adaptive traits, however, are polygenic [57]. Closing this gap requires combining wild genomic quantitative genetics [98] with experimental fitness tests of individual alleles [100].

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 31.6](../figures/external/P_alfred_russel_wallace_bhl.jpg)

**Figure 31.6.** Alfred Russel Wallace, who proposed natural selection independently of Darwin. From Wallace's letters and reminiscences, Biodiversity Heritage Library. Source: Wikimedia Commons. Licence: Public domain.

![Figure 31.7](../figures/external/wang2026_fig2_pgs_portability.png)

**Figure 31.7.** Portability of polygenic scores as a function of genetic distance from the GWAS sample, for height, weight and white blood cell count. Reproduced from Wang JY, Lin N, Zietz M, et al. (2026) Three open questions in polygenic score portability. *Nature Communications* 17:942, Fig. 2. https://doi.org/10.1038/s41467-026-68565-3. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

[1] Darwin C, Wallace AR (1858) On the tendency of species to form varieties; and on the perpetuation of varieties and species by natural means of selection. *Journal of the Proceedings of the Linnean Society of London. Zoology* 3:45-62. https://doi.org/10.1111/j.1096-3642.1858.tb02500.x

[2] Darwin C (1859) *On the Origin of Species by Means of Natural Selection*. John Murray, London. https://doi.org/10.5962/bhl.title.68064

[3] Lande R (1979) Quantitative Genetic Analysis of Multivariate Evolution, Applied to Brain: Body Size Allometry. *Evolution* 33:402-416. https://doi.org/10.2307/2407630

[4] Lande R, Arnold SJ (1983) The Measurement of Selection on Correlated Characters. *Evolution* 37:1210-1226. https://doi.org/10.2307/2408842

[5] Price GR (1970) Selection and Covariance. *Nature* 227:520-521. https://doi.org/10.1038/227520a0

[6] Price GR (1972) Fisher's ‘fundamental theorem’ made clear. *Annals of Human Genetics* 36:129-140. https://doi.org/10.1111/j.1469-1809.1972.tb00764.x

[7] Fisher RA (1918) XV.—The Correlation between Relatives on the Supposition of Mendelian Inheritance. *Transactions of the Royal Society of Edinburgh* 52:399-433. https://doi.org/10.1017/s0080456800012163

[8] Frank SA (1995) George Price’s contributions to evolutionary genetics. *Journal of Theoretical Biology* 175:373-388. https://doi.org/10.1006/jtbi.1995.0148

[9] Ewens WJ (1989) An interpretation and proof of the fundamental theorem of natural selection. *Theoretical Population Biology* 36:167-180. https://doi.org/10.1016/0040-5809(89)90028-2

[10] Frank SA (2012) Natural selection. III. Selection versus transmission and the levels of selection. *Journal of Evolutionary Biology* 25:227-243. https://doi.org/10.1111/j.1420-9101.2011.02431.x

[11] Queller DC (2017) Fundamental Theorems of Evolution. *The American Naturalist* 189:345-353. https://doi.org/10.1086/690937

[12] Houle D (1992) Comparing evolvability and variability of quantitative traits. *Genetics* 130:195-204. https://doi.org/10.1093/genetics/130.1.195

[13] Hansen TF, Houle D (2008) Measuring and comparing evolvability and constraint in multivariate characters. *Journal of Evolutionary Biology* 21:1201-1219. https://doi.org/10.1111/j.1420-9101.2008.01573.x

[14] Hansen TF, Pélabon C, Houle D (2011) Heritability is not Evolvability. *Evolutionary Biology* 38:258-277. https://doi.org/10.1007/s11692-011-9127-6

[15] Hill WG, Kirkpatrick M (2010) What Animal Breeding Has Taught Us about Evolution. *Annual Review of Ecology, Evolution, and Systematics* 41:1-19. https://doi.org/10.1146/annurev-ecolsys-102209-144728

[16] Hill WG (2014) Applications of Population Genetics to Animal Breeding, from Wright, Fisher and Lush to Genomic Prediction. *Genetics* 196:1-16. https://doi.org/10.1534/genetics.112.147850

[17] Lande R (1975) The maintenance of genetic variability by mutation in a polygenic character with linked loci. *Genetical Research* 26:221-235. https://doi.org/10.1017/s0016672300016037

[18] Turelli M (1984) Heritable genetic variation via mutation-selection balance: Lerch's zeta meets the abdominal bristle. *Theoretical Population Biology* 25:138-193. https://doi.org/10.1016/0040-5809(84)90017-0

[19] Hill WG, Goddard ME, Visscher PM (2008) Data and Theory Point to Mainly Additive Genetic Variance for Complex Traits. *PLoS Genetics* 4:e1000008. https://doi.org/10.1371/journal.pgen.1000008

[20] Visscher PM, Hill WG, Wray NR (2008) Heritability in the genomics era — concepts and misconceptions. *Nature Reviews Genetics* 9:255-266. https://doi.org/10.1038/nrg2322

[21] Barton NH, Etheridge AM, Véber A (2017) The infinitesimal model: Definition, derivation, and implications. *Theoretical Population Biology* 118:50-73. https://doi.org/10.1016/j.tpb.2017.06.001

[22] Schluter D (1996) Adaptive Radiation Along Genetic Lines of Least Resistance. *Evolution* 50:1766. https://doi.org/10.2307/2410734

[23] Arnold SJ, Bürger R, Hohenlohe PA, et al. (2008) Understanding the evolution and stability of the G-matrix. *Evolution* 62:2451-2461. https://doi.org/10.1111/j.1558-5646.2008.00472.x

[24] Roff D (2000) The evolution of the G matrix: selection or drift? *Heredity* 84:135-142. https://doi.org/10.1046/j.1365-2540.2000.00695.x

[25] Walsh B, Blows MW (2009) Abundant Genetic Variation + Strong Selection = Multivariate Genetic Constraints: A Geometric View of Adaptation. *Annual Review of Ecology, Evolution, and Systematics* 40:41-59. https://doi.org/10.1146/annurev.ecolsys.110308.120232

[26] Agrawal AF, Stinchcombe JR (2009) How much do genetic covariances alter the rate of adaptation? *Proceedings of the Royal Society B: Biological Sciences* 276:1183-1191. https://doi.org/10.1098/rspb.2008.1671

[27] Björklund M, Husby A, Gustafsson L (2013) Rapid and unpredictable changes of the G‐matrix in a natural bird population over 25 years. *Journal of Evolutionary Biology* 26:1-13. https://doi.org/10.1111/jeb.12044

[28] Aguirre JD, Hine E, McGuigan K, et al. (2014) Comparing G: multivariate analysis of genetic variation in multiple populations. *Heredity* 112:21-29. https://doi.org/10.1038/hdy.2013.12

[29] Bolstad GH, Hansen TF, Pélabon C, et al. (2014) Genetic constraints predict evolutionary divergence in Dalechampia blossoms. *Philosophical Transactions of the Royal Society B: Biological Sciences* 369:20130255. https://doi.org/10.1098/rstb.2013.0255

[30] Houle D, Bolstad GH, van der Linde K, et al. (2017) Mutation predicts 40 million years of fly wing evolution. *Nature* 548:447-450. https://doi.org/10.1038/nature23473

[31] Uyeda JC, Hansen TF, Arnold SJ, et al. (2011) The million-year wait for macroevolutionary bursts. *Proceedings of the National Academy of Sciences* 108:15908-15913. https://doi.org/10.1073/pnas.1014503108

[32] Merilä J, Sheldon BC, Kruuk LEB (2001) Explaining stasis: microevolutionary studies in natural populations. *Genetica* 112-113:199-222. https://doi.org/10.1023/a:1013391806317

[33] Kingsolver JG, Hoekstra HE, Hoekstra JM, et al. (2001) The Strength of Phenotypic Selection in Natural Populations. *The American Naturalist* 157:245-261. https://doi.org/10.1086/319193

[34] Hoekstra HE, Hoekstra JM, Berrigan D, et al. (2001) Strength and tempo of directional selection in the wild. *Proceedings of the National Academy of Sciences* 98:9157-9160. https://doi.org/10.1073/pnas.161281098

[35] Siepielski AM, DiBattista JD, Carlson SM (2009) It’s about time: the temporal dynamics of phenotypic selection in the wild. *Ecology Letters* 12:1261-1276. https://doi.org/10.1111/j.1461-0248.2009.01381.x

[36] Siepielski AM, Gotanda KM, Morrissey MB, et al. (2013) The spatial patterns of directional phenotypic selection. *Ecology Letters* 16:1382-1392. https://doi.org/10.1111/ele.12174

[37] Morrissey MB, Hadfield JD (2012) Directional selection in temporally replicated studies is remarkably consistent. *Evolution* 66:435-442. https://doi.org/10.1111/j.1558-5646.2011.01444.x

[38] Kingsolver JG, Diamond SE (2011) Phenotypic Selection in Natural Populations: What Limits Directional Selection? *The American Naturalist* 177:346-357. https://doi.org/10.1086/658341

[39] Stinchcombe JR, Agrawal AF, Hohenlohe PA, et al. (2008) Estimating nonlinear selection gradients using quadratic regression coefficients: double or nothing? *Evolution* 62:2435-2440. https://doi.org/10.1111/j.1558-5646.2008.00449.x

[40] Rausher MD (1992) The Measurement of Selection on Quantitative Traits: Biases Due to Environmental Covariances between Traits and Fitness. *Evolution* 46:616. https://doi.org/10.2307/2409632

[41] Morrissey MB (2014) Selection and evolution of causally covarying traits. *Evolution* 68:1748-1761. https://doi.org/10.1111/evo.12385

[42] Morrissey MB, Kruuk LEB, Wilson AJ (2010) The danger of applying the breeder's equation in observational studies of natural populations. *Journal of Evolutionary Biology* 23:2277-2288. https://doi.org/10.1111/j.1420-9101.2010.02084.x

[43] Hadfield JD, Wilson AJ, Garant D, et al. (2010) The Misuse of BLUP in Ecology and Evolution. *The American Naturalist* 175:116-125. https://doi.org/10.1086/648604

[44] Kruuk LEB (2004) Estimating genetic parameters in natural populations using the ‘animal model’. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 359:873-890. https://doi.org/10.1098/rstb.2003.1437

[45] Kruuk LEB, Slate J, Wilson AJ (2008) New Answers for Old Questions: The Evolutionary Quantitative Genetics of Wild Animal Populations. *Annual Review of Ecology, Evolution, and Systematics* 39:525-548. https://doi.org/10.1146/annurev.ecolsys.39.110707.173542

[46] Clutton-Brock T, Sheldon BC (2010) Individuals and populations: the role of long-term, individual-based studies of animals in ecology and evolutionary biology. *Trends in Ecology & Evolution* 25:562-573. https://doi.org/10.1016/j.tree.2010.08.002

[47] Kruuk LEB, Clutton-Brock TH, Slate J, et al. (2000) Heritability of fitness in a wild mammal population. *Proceedings of the National Academy of Sciences* 97:698-703. https://doi.org/10.1073/pnas.97.2.698

[48] Grant PR, Grant BR (2002) Unpredictable Evolution in a 30-Year Study of Darwin's Finches. *Science* 296:707-711. https://doi.org/10.1126/science.1070315

[49] Ozgul A, Tuljapurkar S, Benton TG, et al. (2009) The Dynamics of Phenotypic Change and the Shrinking Sheep of St. Kilda. *Science* 325:464-467. https://doi.org/10.1126/science.1173668

[50] Wilson AJ, Pemberton JM, Pilkington JG, et al. (2006) Environmental Coupling of Selection and Heritability Limits Evolution. *PLoS Biology* 4:e216. https://doi.org/10.1371/journal.pbio.0040216

[51] Wilson AJ, Réale D, Clements MN, et al. (2010) An ecologist’s guide to the animal model. *Journal of Animal Ecology* 79:13-26. https://doi.org/10.1111/j.1365-2656.2009.01639.x

[52] Bonnet T, Morrissey MB, de Villemereuil P, et al. (2022) Genetic variance in fitness indicates rapid contemporary adaptive evolution in wild animals. *Science* 376:1012-1016. https://doi.org/10.1126/science.abk0853

[53] Bérénos C, Ellis PA, Pilkington JG, et al. (2014) Estimating quantitative genetic parameters in wild populations: a comparison of pedigree and genomic approaches. *Molecular Ecology* 23:3434-3451. https://doi.org/10.1111/mec.12827

[54] Moose SP, Dudley JW, Rocheford TR (2004) Maize selection passes the century mark: a unique resource for 21st century genomics. *Trends in Plant Science* 9:358-364. https://doi.org/10.1016/j.tplants.2004.05.005

[55] Weber KE (1990) Increased selection response in larger populations. I. Selection for wing-tip height in Drosophila melanogaster at three population sizes. *Genetics* 125:579-584. https://doi.org/10.1093/genetics/125.3.579

[56] Burke MK, Dunham JP, Shahrestani P, et al. (2010) Genome-wide analysis of a long-term evolution experiment with Drosophila. *Nature* 467:587-590. https://doi.org/10.1038/nature09352

[57] Barghi N, Tobler R, Nolte V, et al. (2019) Genetic redundancy fuels polygenic adaptation in Drosophila. *PLOS Biology* 17:e3000128. https://doi.org/10.1371/journal.pbio.3000128

[58] Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357

[59] Barghi N, Hermisson J, Schlötterer C (2020) Polygenic adaptation: a unifying framework to understand positive selection. *Nature Reviews Genetics* 21:769-781. https://doi.org/10.1038/s41576-020-0250-z

[60] Hazel LN (1943) The genetic basis for constructing selection indexes. *Genetics* 28:476-490. https://doi.org/10.1093/genetics/28.6.476

[61] Meuwissen THE, Hayes BJ, Goddard ME (2001) Prediction of Total Genetic Value Using Genome-Wide Dense Marker Maps. *Genetics* 157:1819-1829. https://doi.org/10.1093/genetics/157.4.1819

[62] Heffner EL, Sorrells ME, Jannink J (2009) Genomic Selection for Crop Improvement. *Crop Science* 49:1-12. https://doi.org/10.2135/cropsci2008.08.0512

[63] Crossa J, Pérez-Rodríguez P, Cuevas J, et al. (2017) Genomic Selection in Plant Breeding: Methods, Models, and Perspectives. *Trends in Plant Science* 22:961-975. https://doi.org/10.1016/j.tplants.2017.08.011

[64] Voss-Fels KP, Cooper M, Hayes BJ (2019) Accelerating crop genetic gains with genomic selection. *Theoretical and Applied Genetics* 132:669-686. https://doi.org/10.1007/s00122-018-3270-8

[65] Bernardo R (2008) Molecular Markers and Selection for Complex Traits in Plants: Learning from the Last 20 Years. *Crop Science* 48:1649-1664. https://doi.org/10.2135/cropsci2008.03.0131

[66] Georges M, Charlier C, Hayes B (2019) Harnessing genomic information for livestock improvement. *Nature Reviews Genetics* 20:135-156. https://doi.org/10.1038/s41576-018-0082-2

[67] Brault C, Segura V, This P, et al. (2022) Across-population genomic prediction in grapevine opens up promising prospects for breeding. *Horticulture Research* 9:uhac041. https://doi.org/10.1093/hr/uhac041

[68] Flutre T, Le Cunff L, Fodor A, et al. (2022) A genome-wide association and prediction study in grapevine deciphers the genetic architecture of multiple traits and identifies genes under many new QTLs. *G3 Genes|Genomes|Genetics* 12:jkac103. https://doi.org/10.1093/g3journal/jkac103

[69] Migicovsky Z, Sawler J, Money D, et al. (2016) Genomic ancestry estimation quantifies use of wild species in grape breeding. *BMC Genomics* 17:478. https://doi.org/10.1186/s12864-016-2834-8

[70] Duchêne E, Butterlin G, Dumas V, et al. (2012) Towards the adaptation of grapevine varieties to climate change: QTLs and candidate genes for developmental stages. *Theoretical and Applied Genetics* 124:623-635. https://doi.org/10.1007/s00122-011-1734-1

[71] Fournier-Level A, Le Cunff L, Gomez C, et al. (2009) Quantitative Genetic Bases of Anthocyanin Variation in Grape (Vitis vinifera L. ssp. sativa) Berry: A Quantitative Trait Locus to Quantitative Trait Nucleotide Integrated Study. *Genetics* 183:1127-1139. https://doi.org/10.1534/genetics.109.103929

[72] Nicolas SD, Péros JP, Lacombe T, et al. (2016) Genetic diversity, linkage disequilibrium and power of a large grapevine (Vitis vinifera L) diversity panel newly designed for association studies. *BMC Plant Biology* 16:74. https://doi.org/10.1186/s12870-016-0754-z

[73] Costantini L, Battilana J, Lamaj F, et al. (2008) Berry and phenology-related traits in grapevine (Vitis vinifera L.): From Quantitative Trait Loci to underlying genes. *BMC Plant Biology* 8:38. https://doi.org/10.1186/1471-2229-8-38

[74] Bharati R, Sen MK, Severová L, et al. (2023) Polyploidization and genomic selection integration for grapevine breeding: a perspective. *Frontiers in Plant Science* 14:1248978. https://doi.org/10.3389/fpls.2023.1248978

[75] Wray NR, Kemper KE, Hayes BJ, et al. (2019) Complex Trait Prediction from Genome Data: Contrasting EBV in Livestock to PRS in Humans. *Genetics* 211:1131-1141. https://doi.org/10.1534/genetics.119.301859

[76] Visscher PM, Wray NR, Zhang Q, et al. (2017) 10 Years of GWAS Discovery: Biology, Function, and Translation. *The American Journal of Human Genetics* 101:5-22. https://doi.org/10.1016/j.ajhg.2017.06.005

[77] The LifeLines Cohort Study, Yang J, Bakshi A, et al. (2015) Genetic variance estimation with imputed variants finds negligible missing heritability for human height and body mass index. *Nature Genetics* 47:1114-1120. https://doi.org/10.1038/ng.3390

[78] Yengo L, Vedantam S, Marouli E, et al. (2022) A saturated map of common genetic variants associated with human height. *Nature* 610:704-712. https://doi.org/10.1038/s41586-022-05275-y

[79] Martin AR, Kanai M, Kamatani Y, et al. (2019) Clinical use of current polygenic risk scores may exacerbate health disparities. *Nature Genetics* 51:584-591. https://doi.org/10.1038/s41588-019-0379-x

[80] Privé F, Aschard H, Carmi S, et al. (2022) Portability of 245 polygenic scores when derived from the UK Biobank and applied to 9 ancestry groups from the same cohort. *The American Journal of Human Genetics* 109:12-23. https://doi.org/10.1016/j.ajhg.2021.11.008

[81] Wainschtein P, Jain D, Zheng Z, et al. (2022) Assessing the contribution of rare variants to complex trait heritability from whole-genome sequence data. *Nature Genetics* 54:263-273. https://doi.org/10.1038/s41588-021-00997-7

[82] Berg JJ, Coop G (2014) A Population Genetic Signal of Polygenic Adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412

[83] Sohail M, Maier RM, Ganna A, et al. (2019) Polygenic adaptation on height is overestimated due to uncorrected stratification in genome-wide association studies. *eLife* 8:e39702. https://doi.org/10.7554/elife.39702

[84] Berg JJ, Harpak A, Sinnott-Armstrong N, et al. (2019) Reduced signal for polygenic adaptation of height in UK Biobank. *eLife* 8:e39725. https://doi.org/10.7554/elife.39725

[85] Field Y, Boyle EA, Telis N, et al. (2016) Detection of human adaptation during the past 2000 years. *Science* 354:760-764. https://doi.org/10.1126/science.aag0776

[86] Mathieson I, Lazaridis I, Rohland N, et al. (2015) Genome-wide patterns of selection in 230 ancient Eurasians. *Nature* 528:499-503. https://doi.org/10.1038/nature16152

[87] Josephs EB, Berg JJ, Ross-Ibarra J, et al. (2019) Detecting Adaptive Differentiation in Structured Populations with Genomic Data and Common Gardens. *Genetics* 211:989-1004. https://doi.org/10.1534/genetics.118.301786

[88] Yair S, Coop G (2022) Population differentiation of polygenic score predictions under stabilizing selection. *Philosophical Transactions of the Royal Society B* 377:20200416. https://doi.org/10.1098/rstb.2020.0416

[89] Edge MD, Coop G (2019) Reconstructing the History of Polygenic Scores Using Coalescent Trees. *Genetics* 211:235-262. https://doi.org/10.1534/genetics.118.301687

[90] Zeng J, de Vlaming R, Wu Y, et al. (2018) Signatures of negative selection in the genetic architecture of human complex traits. *Nature Genetics* 50:746-753. https://doi.org/10.1038/s41588-018-0101-4

[91] Mackay TFC (2014) Epistasis and quantitative traits: using model organisms to study gene–gene interactions. *Nature Reviews Genetics* 15:22-33. https://doi.org/10.1038/nrg3627

[92] Hivert V, Sidorenko J, Rohart F, et al. (2021) Estimation of non-additive genetic variance in human complex traits from a large sample of unrelated individuals. *The American Journal of Human Genetics* 108:786-798. https://doi.org/10.1016/j.ajhg.2021.02.014

[93] Huang W, Mackay TFC (2016) The Genetic Architecture of Quantitative Traits Cannot Be Inferred from Variance Component Analysis. *PLOS Genetics* 12:e1006421. https://doi.org/10.1371/journal.pgen.1006421

[94] Forsberg SKG, Bloom JS, Sadhu MJ, et al. (2017) Accounting for genetic interactions improves modeling of individual quantitative trait phenotypes in yeast. *Nature Genetics* 49:497-503. https://doi.org/10.1038/ng.3800

[95] Zhu Z, Bakshi A, Vinkhuyzen AAE, et al. (2015) Dominance Genetic Variation Contributes Little to the Missing Heritability for Human Complex Traits. *The American Journal of Human Genetics* 96:377-385. https://doi.org/10.1016/j.ajhg.2015.01.001

[96] Weiner DJ, Nadig A, Jagadeesh KA, et al. (2023) Polygenic architecture of rare coding variation across 394,783 exomes. *Nature* 614:492-499. https://doi.org/10.1038/s41586-022-05684-z

[97] Pigliucci M (2008) Is evolvability evolvable? *Nature Reviews Genetics* 9:75-82. https://doi.org/10.1038/nrg2278

[98] Gienapp P, Fior S, Guillaume F, et al. (2017) Genomic Quantitative Genetics to Study Evolution in the Wild. *Trends in Ecology & Evolution* 32:897-908. https://doi.org/10.1016/j.tree.2017.09.004

[99] Rockman MV (2012) The QTN program and the alleles that matter for evolution: all that's gold does not glitter. *Evolution* 66:1-17. https://doi.org/10.1111/j.1558-5646.2011.01486.x

[100] Barrett RDH, Hoekstra HE (2011) Molecular spandrels: tests of adaptation at the genetic level. *Nature Reviews Genetics* 12:767-780. https://doi.org/10.1038/nrg3015

[101] Santure AW, Garant D (2018) Wild GWAS—association mapping in natural populations. *Molecular Ecology Resources* 18:729-738. https://doi.org/10.1111/1755-0998.12901

[102] Linnen CR, Kingsley EP, Jensen JD, et al. (2009) On the Origin and Spread of an Adaptive Allele in Deer Mice. *Science* 325:1095-1098. https://doi.org/10.1126/science.1175826

[103] Hadfield JD (2010) MCMC Methods for Multi-Response Generalized Linear Mixed Models: The MCMCglmm R Package. *Journal of Statistical Software* 33. https://doi.org/10.18637/jss.v033.i02

[104] Yang J, Lee SH, Goddard ME, et al. (2011) GCTA: A Tool for Genome-wide Complex Trait Analysis. *The American Journal of Human Genetics* 88:76-82. https://doi.org/10.1016/j.ajhg.2010.11.011

[105] Bates D, Mächler M, Bolker B, et al. (2015) Fitting Linear Mixed-Effects Models Using lme4. *Journal of Statistical Software* 67. https://doi.org/10.18637/jss.v067.i01

[106] Covarrubias-Pazaran G (2016) Genome-Assisted Prediction of Quantitative Traits Using the R Package sommer. *PLOS ONE* 11:e0156744. https://doi.org/10.1371/journal.pone.0156744

[107] Pérez P, de los Campos G (2014) Genome-Wide Regression and Prediction with the BGLR Statistical Package. *Genetics* 198:483-495. https://doi.org/10.1534/genetics.114.164442

[108] Endelman JB (2011) Ridge Regression and Other Kernels for Genomic Selection with R Package rrBLUP. *The Plant Genome* 4:250-255. https://doi.org/10.3835/plantgenome2011.08.0024

[109] Schizophrenia Working Group of the Psychiatric Genomics Consortium, Bulik-Sullivan BK, Loh PR, et al. (2015) LD Score regression distinguishes confounding from polygenicity in genome-wide association studies. *Nature Genetics* 47:291-295. https://doi.org/10.1038/ng.3211

[110] Schoen DJ, Schultz ST (2019) Somatic Mutation and Evolution in Plants. *Annual Review of Ecology, Evolution, and Systematics* 50:49-73. https://doi.org/10.1146/annurev-ecolsys-110218-024955

[111] Bycroft C, Freeman C, Petkova D, et al. (2018) The UK Biobank resource with deep phenotyping and genomic data. *Nature* 562:203-209. https://doi.org/10.1038/s41586-018-0579-z
