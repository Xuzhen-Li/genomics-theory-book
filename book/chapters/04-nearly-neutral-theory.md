# Chapter 4. The nearly neutral theory

**Status: Partly verified.** The central prediction, that the efficacy of selection against slightly deleterious mutations rises with effective population size (Ne), is supported by comparisons across mammals, animals and plants and between selfing and outcrossing relatives. What remains open is the shape of the distribution of fitness effects (DFE) on which every quantitative prediction depends, what Ne means across long timescales, and how to separate near neutrality from linked selection.

Related notes in this repository: [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md), [ohta-1972-population-size-rate](../../theories/ohta-1972-population-size-rate/THEORY.md), [drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md), [mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md).

## 4.1 Statement and history

### 4.1.1 Statement of the theory

Ohta suggested in 1972 that much molecular evolution involves nearly neutral mutations whose selection coefficients vary in time and space [1], and in 1973 that slightly deleterious substitutions should be fixed faster in small populations [2]. The key quantity is the product Ne·s. A mutation behaves as effectively neutral when |Ne·s| is of order 1 or less; the same mutation is purged in a large population and can drift to fixation in a small one. Kimura’s diffusion formula makes that statement quantitative. For genic selection in a diploid population, the fixation probability of a mutant at initial frequency p is u(p) = (1 − e^(−4 Ne s p)) / (1 − e^(−4 Ne s)); a new mutation has p = 1/(2Ne), and as s approaches 0 the fixation probability approaches 1/(2Ne) [70]. The substitution rate relative to a neutral mutation is therefore 2 Ne u. When |4 Ne s| is much less than 1 the relative rate is close to 1; when 4 Ne s is large and negative the rate falls far below 1; when 4 Ne s is large and positive the rate approaches 4 Ne s for small s (Figure 4.3) [70]. Papers do not all use the same cutoff: some call a mutation effectively neutral when |Ne s| < 1, others when |2 Ne s| < 1 or |4 Ne s| < 1, so the numerical boundary has to be stated with the scaling. In this framework, many genome features are proposed to arise from three weak forces—mutation, genetic drift and selection at its limit of efficacy—whose effects are small per generation but substantial over long timescales and highly sensitive to population size [6]. The near-neutrality range depends on Ne, which is influenced by linked selected loci, and on molecular chaperones such as heat shock protein 90 [4].

### 4.1.2 History and key papers

Ohta summarised the theory in 1992 [3] and later extended it to gene regulation, arguing that the range of near neutrality depends on Ne and that drift can matter for regulatory evolution [4]. Ohta and Gillespie placed it in the history of neutral theories [5], and Akashi and colleagues summarised its structure and evidence in 2012 [6]. In 1979, Kimura proposed a model in which selection coefficients against mutants follow a gamma distribution, defining the effectively neutral mutation rate for alleles with selection coefficients between 0 and 1/(2Ne); average heterozygosity then rises much more slowly with Ne than under a constant neutral fraction [32]. In 1999, Gillespie simulated eight models and classified their substitution rates as population size grows into Ohta (decreasing), Kimura (near the mutation rate) and Darwin (increasing without bound) domains [33].

The quantitative models came in two families. In the shift model, every new mutation is deleterious relative to the current allele, and mean fitness is reset after each fixation. In the fixed, or house-of-cards, model the distribution of mutant effects is fixed, so a population that has climbed toward higher fitness produces mostly deleterious mutations but still produces some advantageous ones [5, 71]. Ohta and Tachida simulated nearly neutral mutations whose selection coefficients also fluctuate among local populations; larger populations selected more effectively, and heterozygosity rose more steeply with population size when the population was subdivided [71]. Tachida then showed that when 4Nσ is of order 1, where σ is the standard deviation of mutant effects, both advantageous and nearly neutral mutations are fixed, and the substitution rate falls as 4Nσ rises [72]. Ohta and Tachida extended the same framework to subdivided populations with local extinction and recolonisation: extinction and low migration make selection less effective than in a panmictic population of the same total size [73]. Araki and Tachida later found that cyclic bottlenecks can inflate the variance of the substitution rate when the reduced-size phase is long enough, because fitness falls in only some populations and advantageous substitutions follow after recovery [74]. Charlesworth and Eyre-Walker argued that a class of slightly deleterious mutations implies a class of slightly advantageous back-mutations, and that population expansion can then cause a short-lived rise in the substitution rate; island–mainland comparisons were consistent with that prediction [75].

Lynch and Conery extended the logic from single mutations to genome architecture: duplicate genes, introns and mobile elements may have spread passively when long-term Ne fell as organisms became larger [7]. This drift-barrier argument is treated in Chapter 18 [8].

## 4.2 What the theory predicts

### 4.2.1 Rate depends on Ne

Species with small Ne should fix more slightly deleterious nonsynonymous changes, so dN/dS should be higher in small-Ne lineages. If synonymous substitutions are neutral, dN/dS is the mean of 2 Ne u(s) over the DFE of new nonsynonymous mutations. Under a deleterious gamma DFE with a fixed mean |s|, that mean falls as Ne rises, and a DFE with more mass near neutrality (smaller gamma shape) falls more slowly (Figure 4.4). However, a 2014 synthesis noted that some mechanisms tend to make the Ne–rate relationship positive and others negative, that they can act simultaneously, and that the relationship depends on whether neutral, adaptive or deleterious evolution is considered [35], and simulations show a linked selected locus can raise deleterious substitution rates as population size grows [33]. If slightly advantageous back-mutations are present, a sudden increase in Ne can raise the substitution rate for a short time, so a single comparison of rates need not be monotonic in Ne [75].

### 4.2.2 Polymorphism depends on Ne

πN/πS should fall as Ne (or πS) rises. In Kimura’s 1979 gamma-distribution model, average heterozygosity also rises much more slowly with Ne than under a constant neutral fraction [32]. The ratio πN/πS is useful because it tracks the share of nonsynonymous mutations that are effectively neutral, and that share shrinks as Ne grows if the DFE itself stays similar [12, 85]. Chen, Glémin and Lascoux found that log(πN/πS) fell linearly with log(πS) across animals and plants, which is the polymorphism form of the same prediction [12].

### 4.2.3 Mating system matters

Selfing reduces Ne, so selfers should show weaker selection on slightly deleterious mutations than their outcrossing relatives [9]. At equilibrium, models predict stronger differences in divergence (Dn/Ds) than polymorphism (πN/πS), though selfing exposes recessive alleles to selection [9]. In Capsella grandiflora, an outcrosser with a large Ne, Slotte and colleagues estimated that about 40% of amino-acid substitutions were fixed by positive selection and that the share of nearly neutral amino-acid mutations was low, in contrast to the selfing relative Arabidopsis thaliana [82].

### 4.2.4 Bottlenecks shift load

Populations that pass through bottlenecks, including domesticated crops, may carry more segregating or fixed slightly deleterious variants (Chapter 10). In dogs, domestication bottlenecks and strong artificial selection for breed traits increased deleterious variants [66]. Bottlenecks also change substitution rates in nearly neutral models: Araki and Tachida found that a reduced-Ne phase can raise the variance of the evolutionary rate when that phase lasts longer than about 0.1/u generations, where u is the mutation rate [74].

### 4.2.5 Adaptive proportions follow

The estimated proportion of adaptive substitutions α should rise with Ne, partly because nonadaptive substitutions become rarer. Across 13 eukaryotic species pairs, the relative adaptive rate ωa correlated positively with Ne while nearly neutral nonadaptive substitutions declined [36]. Galtier’s survey of 44 animal species pairs found that α rose with synonymous diversity mainly because the non-adaptive substitution rate fell, while the adaptive rate itself did not rise with diversity (Figure 4.1) [11]. Across annual sunflowers, Strasburg and colleagues found that the rate of adaptive divergence rose with Ne [81]. Gossmann and colleagues, analysing nine plant species pairs, found little evidence of adaptive amino-acid substitution except in a sunflower comparison, and suggested that modest plant Ne could contribute to that result [80].

## 4.3 Evidence for

### 4.3.1 Mammals

Using body mass as a proxy for low Ne, Popadin and colleagues found that large mammals have a 43% higher ratio of nonsynonymous to synonymous substitution in mitochondrial genes than small mammals [10].

### 4.3.2 Animals

In 44 animal species pairs, the non-adaptive rate of amino-acid substitution fell with species diversity, while the adaptive rate did not change; the variation in α among species was driven mainly by slightly deleterious fixations (Figure 4.1) [11]. Across 76 non-model animals, diversity was predicted by parental-investment life-history traits rather than geographic range or invasive status [38].

### 4.3.3 Plants and animals together

In 34 animal and 28 plant species, log(πN/πS) fell linearly with log(πS), as predicted. The slope was weaker in plants, which was traced to a higher mutation rate in long-lived plants [12]. The same study fitted gamma DFEs and found that animals had a higher median shape parameter than plants (0.13 versus 0.082), so a larger share of plant amino-acid mutations lay toward the nearly neutral end of the fitted distribution [12]. A later synthesis of plant DFEs reported that perennials had a higher median π0/π4 than annuals, while the shape of the deleterious DFE was similar, with a wider range of shapes among perennials [85].

### 4.3.4 Selfers

Selection on synonymous codons is weaker in selfing Arabidopsis thaliana and Capsella rubella than in their outcrossing relatives [13]. In Eichhornia paniculata, the transition to selfing brought a larger fraction of effectively neutral sites (Nes < 1) and, at the same time, stronger purging of recessive deleterious mutations [14]. The C. rubella genome showed genomic consequences of a shift to selfing less than 200,000 years ago [15]. Foxe and colleagues found that synonymous diversity in C. rubella was greatly reduced relative to the outcrossing progenitor C. grandiflora, and that most C. rubella haplotypes were a subset of grandiflora variation, consistent with a recent founding of the selfing species [83]. In 13 Silene species, Muyle and colleagues found higher diversity and more efficient selection against deleterious mutations and for beneficial mutations in dioecious species than in hermaphroditic or gynodioecious relatives [88].

### 4.3.5 Drosophila versus Arabidopsis

Wright and Andolfatto attributed the weaker constraint and fewer canonical signatures of positive selection in Arabidopsis to its smaller Ne and stronger population structure [16].

## 4.4 Evidence against, and difficulties

### 4.4.1 The DFE is not one shape

Galtier found that a gamma DFE fits poorly across animals because the shape parameter differs strongly among taxa; adding a class of lethal mutations fixed this, and the inferred power of drift varied at least 500-fold between species [17]. Huber and colleagues found that the DFE differs between species in a way best fitted by Fisher’s geometric model, with humans having a higher share of strongly deleterious mutations than Drosophila [18]. Earlier, from 47,576 coding SNPs in 35 humans, Boyko and colleagues inferred a leptokurtic distribution predicting 27–29% neutral or nearly neutral (|s| < 0.01%) and 30–42% moderately deleterious (0.01% < |s| < 1%) mutations [39]. Eyre-Walker, Woolfit and Phelps fitted a gamma distribution with shape 0.23 to human amino-acid mutations and estimated that 19% were effectively neutral (Ne s < 1) if Ne = 10,000 [76]. Keightley and Eyre-Walker jointly inferred demography and a gamma DFE, estimating a shape near 0.2 in human populations and near 0.35 in Drosophila, with nearly neutral mutations less frequent in Drosophila [77]. Because the share of mutations inside the nearly neutral band depends on that shape (Figures 4.2 and 4.4), a single gamma shape cannot be carried from one taxon to another without a test.

### 4.4.2 Load and recent demography

Lohmueller and colleagues reported proportionally more deleterious variation in Europeans than in Africans [19], but Simons and colleagues argued that the deleterious load is insensitive to recent population history [20], and Do and colleagues found no evidence that selection has been less effective at removing deleterious mutations in Europeans [21]. Recent bottlenecks change the frequency spectrum before they change the per-genome load. A 2015 review emphasised that estimating human mutation load depends on dominance and selection-coefficient distributions, which remained poorly characterised then [67]. Williamson and colleagues showed that selection and population growth leave similar marks on the frequency spectrum, so the neutral class has to be used to estimate demography before selection on other classes is inferred [79].

### 4.4.3 Other forces mimic it

Akashi and colleagues noted that adaptive evolution, linked selection, changes in the DFE and weak selection can explain the same patterns, and that the model is sensitive to parameters [6]. Ellegren and Galtier surveyed why diversity varies among species and within genomes [22]. In Drosophila melanogaster, background selection explained up to 70% of autosomal diversity variation at the 100-kb scale [51], and Hill–Robertson interference reduced adaptive evolution by approximately 27% [49]. Across 40 obligately sexual eukaryotes, selection removed more linked neutral diversity in larger-census species [52]. Joint inference of demography and purifying selection was presented as an evolutionarily appropriate null model [48], and a 2022 review highlighted a potentially important role for population size change in Lewontin’s paradox [54]. Chen, Glémin and Lascoux found that the nearly neutral prediction that the share of effectively neutral mutations tracks local Ne held well in small-Ne species, but in large-Ne species the fit improved when linked positive selection was added [87].

## 4.5 Status and reasoning

### 4.5.1 Status label and its reasons

**Partly verified.** The qualitative prediction that the efficacy of selection scales with Ne is repeatedly confirmed [10, 11, 12, 13]. The quantitative theory is not: estimates of how many mutations are nearly neutral depend on the assumed DFE [17, 18], and the predicted effect of recent bottlenecks on load has not been found in human data [20, 21]. Figure 4.2 shows why the DFE shape matters: under a gamma DFE with a fixed mean, the share of mutations in the nearly neutral band changes by large factors with the shape parameter. Figure 4.4 shows the same dependence for the substitution rate: with mean |s| = 10^−4, the DFE-averaged rate falls faster for shape 0.4 than for shape 0.2.

### 4.5.2 What would change the verdict

Moving the status from Partly verified to Verified requires showing that quantitative predictions of substitution rates, polymorphism ratios and mutation load hold across taxa once the DFE, dominance and linked selection are jointly accounted for [6, 17, 48, 67]. That includes separating drift from background selection and Hill–Robertson interference [49, 51, 52] and testing whether large-sample site frequency spectrum DFE estimates predict divergence without arbitrary shape assumptions [41, 43]. Conversely, consistent with section 4.7.4, the status would move down to Contested or Rejected if the πN/πS–Ne relationship disappeared across species once mutation rate, demography and linked selection were controlled for [12, 48, 54], or if non-equilibrium population history accounted for the patterns [54].

## 4.6 Plants, crops and grapevine

### 4.6.1 Mating system

The mating-system comparison is the plant equivalent of the body-size comparison in mammals [9, 13, 14]. Selfing in maize exposes recessive variants and allows purging [23]. Capsella supplies a particularly close contrast, because the selfing species C. rubella arose recently from the outcrossing species C. grandiflora [15, 83]. Chen, Bataillon, Glémin and Lascoux reviewed plant DFEs and concluded that mating system and longevity are the life-history traits with the clearest effects on πN/πS and related summaries [85].

### 4.6.2 Domestication

Lu and colleagues proposed that the bottleneck and selection of domestication cause deleterious mutations to accumulate in rice, a cost of domestication [24]. Moyers and colleagues summarised the evidence in animals and plants [25], and Dwivedi and colleagues discussed how deleterious variants could be identified and removed in breeding, noting that some may be favoured in domesticates [26]. Domesticated Asian rice (Oryza sativa) carried about 3–4% more deleterious alleles than wild O. rufipogon, enriched in low-recombination regions, with simulations suggesting that the shift to selfing may have been the dominant factor [69]; dog domestication bottlenecks and breed selection similarly increased deleterious variants [66].

### 4.6.3 Clonal crops

In cassava, the domestication bottleneck and clonal propagation increased the number of deleterious alleles by 26%, and limited recombination prevented them from being purged; breeding has masked the most damaging recessive mutations in heterozygous state [27]. Balloux, Lehmann and de Meeûs showed that clonal reproduction changes heterozygosity, genotypic diversity and coalescence times in different directions, so a single Ne taken from sexual diploids does not describe a partly clonal population [91].

### 4.6.4 Grapevine

Cultivated grapes carry more deleterious mutations in heterozygous state than their wild ancestors, partly because clonal propagation shelters recessive mutations [28]. Structural variants in grapevine face strong purifying selection, particularly inversions and translocations, yet accrue as recessive heterozygotes in clonal lineages [68]. Xiao and colleagues found continuous gene flow from European wild grapes into cultivated grapes over approximately the past 2,000 years, with both adaptive and maladaptive introgression [29]. In a long-lived clonal crop, Ne, generation time and the number of sexual generations since domestication all differ from an annual crop, so each must be stated before a nearly neutral prediction is tested.

## 4.7 How to test it with public data

### 4.7.1 Data

Public resequencing panels are available for pairs of related species that differ in mating system or Ne. Koenig and colleagues analysed whole-genome resequencing of 50 Capsella rubella and 13 C. grandiflora accessions, with raw reads under ENA accession PRJEB6689 [84]. Wild and cultivated grapevine panels are available from Liang and colleagues and from Dong and colleagues [30, 31].

### 4.7.2 Tools

Tests use 0-fold and 4-fold site classes; πN and πS by population (see [Appendix B](appendix-b-methods-distances-gene-flow-frequency-spectrum.md), section B.3.1); DFE inference (polyDFE, fastDFE, DFE-alpha); deleteriousness predictors such as SIFT or GERP only as a secondary check. DFE-alpha jointly estimates a deleterious DFE and a simple population-size change from polymorphism frequencies [77]. The later DoFE implementation estimates α after fitting that DFE, because slightly deleterious polymorphisms otherwise bias α downward [78]. polyDFE infers a deleterious-plus-beneficial DFE and α from polymorphism, and ignoring beneficial polymorphism biases both estimates [43]; polyDFEv2.0 adds likelihood-ratio tests of whether two frequency spectra share a DFE [90]. fastDFE fits one or more DFEs from a site-frequency spectrum and can include genomic covariates [89]. Grapes, used by Galtier, fits polymorphism and divergence jointly [11].

### 4.7.3 Analysis

(1) Compute πN/πS and πS per population. (2) Plot log(πN/πS) against log(πS) across species or populations, as in [12]. (3) Fit the DFE with and without a lethal class [17]. (4) Compare the share of sites with |Nes| < 1, stating whether the cutoff is |Ne s|, |2 Ne s| or |4 Ne s|. (5) Use joint demography–purifying-selection inference where both shape neutral variation [48]. (6) For a clonal crop, compare the derived-allele frequency spectrum of predicted deleterious variants between wild and cultivated samples and report homozygous and heterozygous counts separately. The script [`scripts/ch04_nearly_neutral_figures.py`](../scripts/ch04_nearly_neutral_figures.py) computes Kimura’s fixation probability and the nearly neutral share under gamma DFEs (Figure 4.2). The script [`scripts/fig04_3_kimura_substitution_vs_ne.py`](../scripts/fig04_3_kimura_substitution_vs_ne.py) plots substitution rates for fixed selection coefficients (Figure 4.3). The script [`scripts/fig04_4_dfe_weighted_rate_vs_ne.py`](../scripts/fig04_4_dfe_weighted_rate_vs_ne.py) averages those rates over gamma DFEs (Figure 4.4).

### 4.7.4 What would break the theory

The theory would be broken by finding no relationship between πN/πS and Ne across species once mutation rate and demography are accounted for.

## 4.8 Recent discoveries, 2015–2026

### 4.8.1 Distribution of fitness effects inferred from tens of thousands of genomes

In 2007, a review noted that the deleterious DFE is complex and multi-modal and varies across species and genomic regions [40]. Applying Fit∂a∂i to site frequency spectra from 1,300 Europeans (ESP6400), 1,298 Danes (LuCamp) and 432 Europeans (1000 Genomes), Kim and colleagues inferred 0.38–0.84 fold fewer strongly deleterious nonsynonymous mutations (|s| > 0.01) and 1.24–1.43 fold more weakly deleterious ones (|s| < 0.001) than earlier estimates; a point mass at neutrality plus a gamma distribution fit better than a gamma alone in two datasets, suggesting a larger role for nearly neutral forces in humans [41].

In 60,706 ExAC exomes, Lek and colleagues found 3,230 genes nearly depleted of predicted protein-truncating variants, 72% without an established disease phenotype [44]. In gnomAD (125,748 exomes and 15,708 genomes), Karczewski and colleagues identified 443,769 high-confidence predicted loss-of-function variants and ranked coding genes by tolerance to inactivation [45]. Using 76,156 gnomAD genomes, Chen and colleagues built a whole-genome constraint map showing stronger average constraint in coding than non-coding DNA, with constrained non-coding regions enriched for regulatory elements and complex-trait variants [46]. Applying ExtRaINSIGHT to 71,702 gnomAD v3 genomes, Dukler and colleagues estimated that about 0.4–0.7% of the human genome is under extreme purifying selection (“ultraselection”), implying about 0.26–0.51 strongly deleterious mutations per generation, with abundant ultraselection in ancient miRNAs, neuronal protein-coding genes and splice sites but only modest levels in ultraconserved elements [47].

Tataru and colleagues inferred a deleterious-plus-beneficial DFE and α from unfolded site frequency spectra without divergence data, showing that ignoring beneficial polymorphism substantially biases both estimates [43]. However, in Booker’s simulations, frequent, mildly beneficial mutations and the deleterious DFE were accurately recovered, but when beneficial mutations were strongly selected and rare, very few segregated at any one time and the strength of positive selection was underestimated [42]. In 24 plant genomes, Chen, Bataillon, Glémin and Lascoux found that conditioning the frequency spectrum on SIFT-score changes helped separate beneficial from deleterious amino-acid mutations [86]. Sendrowski and Bataillon released fastDFE for joint inference of several DFEs from site-frequency spectra, including covariates that may shift the DFE between genomic regions [89].

### 4.8.2 Beneficial mutations and diminishing returns in long-term experiments

In 2013, Wiser and colleagues reported that mean fitness in 12 Escherichia coli populations appeared to increase without bound over 50,000 generations, consistent with a power law that they also derived from a model incorporating clonal interference and diminishing-returns epistasis [55]. Earlier, in 2011 and 2014, experiments in bacteria and yeast reported diminishing-returns epistasis, in which beneficial mutations tended to have smaller effects on fitter genetic backgrounds [63, 64, 65].

Across 264 complete genomes from 12 E. coli populations over 50,000 generations, populations keeping the ancestral mutation rate supported a model where most fixed mutations are beneficial, the beneficial fraction declines as fitness rises, and neutral mutations accumulate steadily [57]. Metagenomic sequencing of those 12 populations every 500 generations through 60,000 generations found that, although the rate of fitness gain declines, molecular evolution shows signatures of rapid adaptation throughout, with multiple beneficial variants competing in each population, long-term quasi-stable coexistence arising spontaneously in most populations, and evidence that selection targets change over time as epistasis and historical contingency alter the strength of selection on different genes [56]. In 2017, Lenski reviewed the dynamics of adaptation and genome evolution in the 12 E. coli populations his team had maintained for more than 25 years and 60,000 generations [61].

A re-analysis of microbial evolution datasets across viruses, bacteria and yeast reported a general rule of declining adaptability with little idiosyncrasy across systems [60]. In E. coli started from steps along a single evolutionary trajectory, Wünsche and colleagues showed that declining adaptability was best explained by smaller beneficial effect sizes driven by global negative genetic interactions rather than changes in mutation identity [62]. In Saccharomyces cerevisiae, a study tracking about 500,000 lineages found a beneficial DFE that was neither exponential nor monotonic, with reproducible early small-effect adaptation outcompeted by rarer large-effect mutations [58]. Over about 10,000 generations in 205 S. cerevisiae populations (124 haploid, 81 diploid) across three environments, Johnson and colleagues likewise found repeatable declining adaptability, steady mutation accumulation, parallelism and historical contingency, but—unlike E. coli—no long-term coexistence or highly elevated mutation rates [59].

## 4.9 Common mistakes

- Confusing Ne with census size; a crop grown on millions of hectares may have a small long-term Ne.
- Treating a predicted deleterious variant as a measured fitness loss.
- Comparing load between populations using only counts of derived alleles without separating homozygous and heterozygous states.
- Neglecting the contribution of beneficial mutations to polymorphism data when inferring the DFE and α from site frequency spectra, which can substantially bias both estimates [43].
- Inferring demographic history from neutral sites near functional elements without accounting for background selection or purifying selection, which can skew estimated population growth rates [48, 51].
- Mixing the cutoffs |Ne s| < 1, |2 Ne s| < 1 and |4 Ne s| < 1, or haploid and diploid scalings of Kimura’s formula, without stating which convention is used [32, 70].
- Treating synonymous sites as a neutral reference when codon usage is itself under weak selection, as in the selfing–outcrossing comparisons of Arabidopsis and Capsella [13].
- Using a folded frequency spectrum to fit a DFE that includes beneficial mutations; unfolding needs an outgroup, and polarisation error then has to be modelled [43, 89].

## 4.10 Open questions

### 4.10.1 What is the shape of the DFE in plants, and does it differ between annual and perennial species?

Comparative studies of selection efficacy have focused more heavily on animals than plants, and DFE differences affect πN/πS alongside Ne [12]. Across 28 plant species, longevity played a major role in synonymous diversity, as did mating system; the weaker log(πN/πS)–log(πS) slope in plants disappeared after rescaling πS by mutation rate, yet DFE differences still contributed to πN/πS variation [12]. In the annual plant Eichhornia paniculata, the transition to selfing was accompanied by a change in the inferred DFE [14], while in the clonally propagated crops cassava and grapevine, recessive deleterious variants were reported to be masked in the heterozygous state [27, 28, 68]. Chen, Bataillon, Glémin and Lascoux compared annual and perennial plants drawn from earlier plant polymorphism studies: perennials had a higher median π0/π4, and the deleterious DFE shape was similar, with a wider spread of shapes among perennials [85]. That comparison is not a matched pair of annual and perennial relatives analysed with the same sampling design. Settling the question requires matched genome-wide polymorphism and mutation-rate data from paired annual and perennial plants analysed with flexible DFE models [85].

### 4.10.2 What does Ne mean for a clonally propagated crop with few sexual generations since domestication?

In cassava, the domestication bottleneck and clonal propagation together increased the number of deleterious alleles by 26%, while limited recombination prevented purging and breeding masked damaging recessive mutations in heterozygous state [27]. In grapevine, studies have reported a protracted 22,000-year pre-domestication population decline [28], clonal propagation sheltering recessive deleterious SNPs [28] and allowing structural variants to accrue as recessive heterozygotes [68], and about 2,000 years of continuous gene flow from European wild grapes [29]. Balloux, Lehmann and de Meeûs derived coalescence effective sizes for clonal and partly clonal diploids and showed that allelic diversity and genotypic diversity respond differently as the clonal rate rises [91]. That theory is for neutral markers in an island model; it does not by itself give the Ne that enters |Ne s| for slightly deleterious mutations in a crop with rare sex, dominance and introgression. Settling the question requires explicit theoretical models and simulations combining clonal propagation, rare sexual generations, dominance and introgression, tested against phased haplotype data from wild and cultivated clonal crops [91].

### 4.10.3 How much of the Ne effect on dN/dS comes from linked selection rather than drift?

Small population size reduces the effectiveness of selection relative to drift [34], background selection reduces the efficacy of selection at linked sites [51], and adaptive evolution, linked selection, changes in the DFE and weak selection can often explain the same patterns [6]. In Drosophila melanogaster, background selection explained up to 70% of 100-kb diversity variation across chromosome arms [51], and Hill–Robertson interference reduced adaptive amino-acid substitution by about 27% [49]. Across 40 obligately sexual eukaryotes, selection removed more linked neutral diversity in larger-census species [52], and temporal evolve-and-resequence data show sizable short-term genome-wide selection [53]. Conversely, a 2022 review judged it unlikely that direct selection and hitchhiking are sufficient to explain Lewontin’s paradox without contributions from other factors, and highlighted a potentially important role for population size change [54]. Chen, Glémin and Lascoux found that adding linked positive selection improved the fit of the nearly neutral prediction in large-Ne species [87]. Settling the question requires comparative recombination maps, polymorphism, divergence and joint demography–selection inference across species [48, 50, 52].

### 4.10.4 What is the shape of the distribution of fitness effects between strongly deleterious and neutral?

This middle region governs the nearly neutral class, yet its functional form remains uncertain and estimates differ between studies [41]. A 2007 review noted that the deleterious DFE is complex and multi-modal [40]. Later studies reached different forms: patterns consistent with a leptokurtic distribution in 35 humans [39], a point mass plus gamma fitting better than gamma alone in two of three large European datasets [41], a gamma plus lethal class across animals [17], and Fisher’s geometric model for humans versus Drosophila [18]. Data from 71,702 human genomes were used to estimate that about 0.4–0.7% of the genome is under ultraselection [47], while strongly selected rare beneficial mutations may be difficult to detect from the unfolded site frequency spectrum [42]. Settling this requires large samples, linked-site data and joint deleterious–beneficial inference [41, 42, 43].

### 4.10.5 How does effective size vary along the genome, and does the nearly neutral zone move with it?

Because the range of near neutrality depends on an effective population size that is influenced by selected linked loci [4], and selection means that Ne varies across the genome [34], the nearly neutral boundary (|Ne·s| of order 1) should shift along chromosomes. In Drosophila melanogaster, background selection shapes diversity across autosomes including long introns and intergenic regions [51], and adaptive substitution correlates positively with recombination and negatively with gene density [49]. Deleterious variants are enriched in low-recombination regions in Asian rice [69] and purged faster in high-recombination regions during maize selfing [23]. However, recombination landscapes vary temporally, altering local background-selection effects between past and present [51], and non-equilibrium demography complicates inference [48, 54]. Settling this requires high-resolution recombination maps and joint demographic–selection models across genomic windows in multiple taxa [48, 51, 52].

### 4.10.6 Is the relation between population size and selection efficiency the same in plants and animals?

Across 34 animal and 28 plant species, log(πN/πS) fell linearly with log(πS), but the weaker plant slope disappeared after rescaling πS by mutation rate, which appears to reflect higher mutation rates in long-lived plants [12]. In animals, longevity and propagule size best explained the variation in πS among species in one study [12], and traits related to parental investment predicted diversity in 76 non-model species in another [38]; in plants, longevity played a major role as well as mating system [12]. For adaptation, a 2012 analysis of 13 eukaryotic species pairs found a positive ωa–Ne correlation [36], whereas a 2020 study of 50 animal species from ten groups found a timescale-dependent relationship: ωa correlated positively with θ among closely related low-θ taxa, but not at larger taxonomic scales [50]. In 2012, Leffler and colleagues described the question of what determines genetic diversity within species as unresolved and argued for reviving it [37]. Settling the comparison requires homogeneous plant datasets matched to animal studies with direct mutation-rate estimates [12, 50].

## Figures

![Figure 4.1](../figures/ch04/published/galtier2016_fig3.png)

**Figure 4.1.** Effect of species neutral genetic diversity on protein divergence parameters. Each dot is one species pair (blue: vertebrates; green: invertebrates). a: non-adaptive rate; b: non-synonymous/synonymous ratio; c: adaptive rate; d: proportion of adaptive non-synonymous substitutions. X-axis: synonymous heterozygosity of the focal species. Reproduced unchanged from Galtier N (2016) Adaptive protein evolution in animals and the effective population size hypothesis. *PLoS Genetics* 12:e1005774, Figure 3. https://doi.org/10.1371/journal.pgen.1005774. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 4.2](../figures/ch04/fig04_2_fixation_and_dfe.png)

**Figure 4.2.** (a) Relative fixation probability of a new mutation, S/(1−e^−S) with S = 4Ns; the band |S| < 1 is shaded. (b) Share of new mutations with |4Ns| < 1 under gamma DFEs (shape 0.2 and 0.4, mean |s| = 0.01) as Ne grows. Computed values; made with [`scripts/ch04_nearly_neutral_figures.py`](../scripts/ch04_nearly_neutral_figures.py).

![Figure 4.3](../figures/ch04/fig04_3_kimura_substitution_vs_ne.png)

**Figure 4.3.** Kimura substitution rates for mutations with fixed selection coefficients. (a) Substitution rate relative to a neutral mutation, 2 Ne u, against Ne for s = −10^−4, −10^−5, 0, +10^−5 and +10^−4, using the diploid genic formula u = (1 − e^(−2s)) / (1 − e^(−4 Ne s)). (b) The same rates plotted against 4 Ne s fall on Kimura’s curve; open markers show two (s, Ne) pairs that share 4 Ne s = −4 or +4. The band |4 Ne s| < 1 is shaded. Computed values; made with [`scripts/fig04_3_kimura_substitution_vs_ne.py`](../scripts/fig04_3_kimura_substitution_vs_ne.py). The fixation formula follows [70].

![Figure 4.4](../figures/ch04/fig04_4_dfe_weighted_rate_vs_ne.png)

**Figure 4.4.** Nearly neutral boundaries and DFE-averaged substitution rates. (a) Gamma densities of deleterious |s| with shapes 0.2 and 0.4 and mean |s| = 10^−4, plotted on a log10 |s| scale. Dashed and dotted lines mark |s| = 1/(4 Ne) for Ne = 10,000 and Ne = 10^6. (b) Mean substitution rate relative to neutrality after averaging Kimura’s formula over each DFE. Both means fall as Ne rises, and the decline is steeper for the larger shape. Computed illustration, not an empirical DFE; made with [`scripts/fig04_4_dfe_weighted_rate_vs_ne.py`](../scripts/fig04_4_dfe_weighted_rate_vs_ne.py).

## References

1. Ohta T (1972) Population size and rate of evolution. *Journal of Molecular Evolution* 1:305-314. https://doi.org/10.1007/BF01653959
2. Ohta T (1973) Slightly deleterious mutant substitutions in evolution. *Nature* 246:96-98. https://doi.org/10.1038/246096a0
3. Ohta T (1992) The Nearly Neutral Theory of Molecular Evolution. *Annual Review of Ecology and Systematics* 23:263-286. https://doi.org/10.1146/annurev.es.23.110192.001403
4. Ohta T (2002) Near-neutrality in evolution of genes and gene regulation. *Proceedings of the National Academy of Sciences* 99:16134-16137. https://doi.org/10.1073/pnas.252626899
5. Ohta T, Gillespie JH (1996) Development of Neutral and Nearly Neutral Theories. *Theoretical Population Biology* 49:128-142. https://doi.org/10.1006/tpbi.1996.0007
6. Akashi H, Osada N, Ohta T (2012) Weak Selection and Protein Evolution. *Genetics* 192:15-31. https://doi.org/10.1534/genetics.112.140178
7. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
8. Lynch M, Ackerman MS, Gout JF, et al. (2016) Genetic drift, selection and the evolution of the mutation rate. *Nature Reviews Genetics* 17:704-714. https://doi.org/10.1038/nrg.2016.104
9. Glémin S (2007) Mating Systems and the Efficacy of Selection at the Molecular Level. *Genetics* 177:905-916. https://doi.org/10.1534/genetics.107.073601
10. Popadin K, Polishchuk LV, Mamirova L, et al. (2007) Accumulation of slightly deleterious mutations in mitochondrial protein-coding genes of large versus small mammals. *Proceedings of the National Academy of Sciences* 104:13390-13395. https://doi.org/10.1073/pnas.0701256104
11. Galtier N (2016) Adaptive Protein Evolution in Animals and the Effective Population Size Hypothesis. *PLOS Genetics* 12:e1005774. https://doi.org/10.1371/journal.pgen.1005774
12. Chen J, Glémin S, Lascoux M (2017) Genetic Diversity and the Efficacy of Purifying Selection across Plant and Animal Species. *Molecular Biology and Evolution* 34:1417-1428. https://doi.org/10.1093/molbev/msx088
13. Qiu S, Zeng K, Slotte T, et al. (2011) Reduced Efficacy of Natural Selection on Codon Usage Bias in Selfing Arabidopsis and Capsella Species. *Genome Biology and Evolution* 3:868-880. https://doi.org/10.1093/gbe/evr085
14. Arunkumar R, Ness RW, Wright SI, et al. (2015) The Evolution of Selfing Is Accompanied by Reduced Efficacy of Selection and Purging of Deleterious Mutations. *Genetics* 199:817-829. https://doi.org/10.1534/genetics.114.172809
15. Slotte T, Hazzouri KM, Ågren JA, et al. (2013) The Capsella rubella genome and the genomic consequences of rapid mating system evolution. *Nature Genetics* 45:831-835. https://doi.org/10.1038/ng.2669
16. Wright SI, Andolfatto P (2008) The Impact of Natural Selection on the Genome: Emerging Patterns in Drosophila and Arabidopsis. *Annual Review of Ecology, Evolution, and Systematics* 39:193-213. https://doi.org/10.1146/annurev.ecolsys.39.110707.173342
17. Galtier N, Rousselle M (2020) How Much Does Ne Vary Among Species? *Genetics* 216:559-572. https://doi.org/10.1534/genetics.120.303622
18. Huber CD, Kim BY, Marsden CD, et al. (2017) Determining the factors driving selective effects of new nonsynonymous mutations. *Proceedings of the National Academy of Sciences* 114:4465-4470. https://doi.org/10.1073/pnas.1619508114
19. Lohmueller KE, Indap AR, Schmidt S, et al. (2008) Proportionally more deleterious genetic variation in European than in African populations. *Nature* 451:994-997. https://doi.org/10.1038/nature06611
20. Simons YB, Turchin MC, Pritchard JK, et al. (2014) The deleterious mutation load is insensitive to recent population history. *Nature Genetics* 46:220-224. https://doi.org/10.1038/ng.2896
21. Do R, Balick D, Li H, et al. (2015) No evidence that selection has been less effective at removing deleterious mutations in Europeans than in Africans. *Nature Genetics* 47:126-131. https://doi.org/10.1038/ng.3186
22. Ellegren H, Galtier N (2016) Determinants of genetic diversity. *Nature Reviews Genetics* 17:422-433. https://doi.org/10.1038/nrg.2016.58
23. Roessler K, Muyle A, Diez CM, et al. (2019) The genome-wide dynamics of purging during selfing in maize. *Nature Plants* 5:980-990. https://doi.org/10.1038/s41477-019-0508-7
24. Lu J, Tang T, Tang H, et al. (2006) The accumulation of deleterious mutations in rice genomes: a hypothesis on the cost of domestication. *Trends in Genetics* 22:126-131. https://doi.org/10.1016/j.tig.2006.01.004
25. Moyers BT, Morrell PL, McKay JK (2018) Genetic Costs of Domestication and Improvement. *Journal of Heredity* 109:103-116. https://doi.org/10.1093/jhered/esx069
26. Dwivedi SL, Heslop-Harrison P, Spillane C, et al. (2023) Evolutionary dynamics and adaptive benefits of deleterious mutations in crop gene pools. *Trends in Plant Science* 28:685-697. https://doi.org/10.1016/j.tplants.2023.01.006
27. Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845
28. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape (Vitis vinifera ssp. vinifera) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
29. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
30. Liang Z, Duan S, Sheng J, et al. (2019) Whole-genome resequencing of 472 Vitis accessions for grapevine diversity and demographic history analyses. *Nature Communications* 10:1190. https://doi.org/10.1038/s41467-019-09135-8
31. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
32. Kimura M (1979) Model of effectively neutral mutations in which selective constraint is incorporated. *Proceedings of the National Academy of Sciences* 76:3440-3444. https://doi.org/10.1073/pnas.76.7.3440
33. Gillespie JH (1999) The Role of Population Size in Molecular Evolution. *Theoretical Population Biology* 55:145-156. https://doi.org/10.1006/tpbi.1998.1391
34. Charlesworth B (2009) Effective population size and patterns of molecular evolution and variation. *Nature Reviews Genetics* 10:195-205. https://doi.org/10.1038/nrg2526
35. Lanfear R, Kokko H, Eyre-Walker A (2014) Population size and the rate of evolution. *Trends in Ecology & Evolution* 29:33-41. https://doi.org/10.1016/j.tree.2013.09.009
36. Gossmann TI, Keightley PD, Eyre-Walker A (2012) The Effect of Variation in the Effective Population Size on the Rate of Adaptive Molecular Evolution in Eukaryotes. *Genome Biology and Evolution* 4:658-667. https://doi.org/10.1093/gbe/evs027
37. Leffler EM, Bullaughey K, Matute DR, et al. (2012) Revisiting an Old Riddle: What Determines Genetic Diversity Levels within Species? *PLoS Biology* 10:e1001388. https://doi.org/10.1371/journal.pbio.1001388
38. Romiguier J, Gayral P, Ballenghien M, et al. (2014) Comparative population genomics in animals uncovers the determinants of genetic diversity. *Nature* 515:261-263. https://doi.org/10.1038/nature13685
39. Boyko AR, Williamson SH, Indap AR, et al. (2008) Assessing the Evolutionary Impact of Amino Acid Mutations in the Human Genome. *PLoS Genetics* 4:e1000083. https://doi.org/10.1371/journal.pgen.1000083
40. Eyre-Walker A, Keightley PD (2007) The distribution of fitness effects of new mutations. *Nature Reviews Genetics* 8:610-618. https://doi.org/10.1038/nrg2146
41. Kim BY, Huber CD, Lohmueller KE (2017) Inference of the Distribution of Selection Coefficients for New Nonsynonymous Mutations Using Large Samples. *Genetics* 206:345-361. https://doi.org/10.1534/genetics.116.197145
42. Booker TR (2020) Inferring Parameters of the Distribution of Fitness Effects of New Mutations When Beneficial Mutations Are Strongly Advantageous and Rare. *G3 Genes|Genomes|Genetics* 10:2317-2326. https://doi.org/10.1534/g3.120.401052
43. Tataru P, Mollion M, Glémin S, et al. (2017) Inference of Distribution of Fitness Effects and Proportion of Adaptive Substitutions from Polymorphism Data. *Genetics* 207:1103-1119. https://doi.org/10.1534/genetics.117.300323
44. Exome Aggregation Consortium, Lek M, Karczewski KJ, et al. (2016) Analysis of protein-coding genetic variation in 60,706 humans. *Nature* 536:285-291. https://doi.org/10.1038/nature19057
45. Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7
46. Chen S, Francioli LC, Goodrich JK, et al. (2024) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0
47. Dukler N, Mughal MR, Ramani R, et al. (2022) Extreme purifying selection against point mutations in the human genome. *Nature Communications* 13:4312. https://doi.org/10.1038/s41467-022-31872-6
48. Johri P, Charlesworth B, Jensen JD (2020) Toward an Evolutionarily Appropriate Null Model: Jointly Inferring Demography and Purifying Selection. *Genetics* 215:173-192. https://doi.org/10.1534/genetics.119.303002
49. Castellano D, Coronado-Zamora M, Campos JL, et al. (2016) Adaptive Evolution Is Substantially Impeded by Hill–Robertson Interference in Drosophila. *Molecular Biology and Evolution* 33:442-455. https://doi.org/10.1093/molbev/msv236
50. Rousselle M, Simion P, Tilak MK, et al. (2020) Is adaptation limited by mutation? A timescale-dependent effect of genetic diversity on the adaptive substitution rate in animals. *PLOS Genetics* 16:e1008668. https://doi.org/10.1371/journal.pgen.1008668
51. Comeron JM (2014) Background Selection as Baseline for Nucleotide Variation across the Drosophila Genome. *PLoS Genetics* 10:e1004434. https://doi.org/10.1371/journal.pgen.1004434
52. Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural Selection Constrains Neutral Diversity across A Wide Range of Species. *PLOS Biology* 13:e1002112. https://doi.org/10.1371/journal.pbio.1002112
53. Buffalo V, Coop G (2020) Estimating the genome-wide contribution of selection to temporal allele frequency change. *Proceedings of the National Academy of Sciences* 117:20672-20680. https://doi.org/10.1073/pnas.1919039117
54. Charlesworth B, Jensen JD (2022) How Can We Resolve Lewontin’s Paradox? *Genome Biology and Evolution* 14:evac096. https://doi.org/10.1093/gbe/evac096
55. Wiser MJ, Ribeck N, Lenski RE (2013) Long-Term Dynamics of Adaptation in Asexual Populations. *Science* 342:1364-1367. https://doi.org/10.1126/science.1243357
56. Good BH, McDonald MJ, Barrick JE, et al. (2017) The dynamics of molecular evolution over 60,000 generations. *Nature* 551:45-50. https://doi.org/10.1038/nature24287
57. Tenaillon O, Barrick JE, Ribeck N, et al. (2016) Tempo and mode of genome evolution in a 50,000-generation experiment. *Nature* 536:165-170. https://doi.org/10.1038/nature18959
58. Levy SF, Blundell JR, Venkataram S, et al. (2015) Quantitative evolutionary dynamics using high-resolution lineage tracking. *Nature* 519:181-186. https://doi.org/10.1038/nature14279
59. Johnson MS, Gopalakrishnan S, Goyal J, et al. (2021) Phenotypic and molecular evolution across 10,000 generations in laboratory budding yeast populations. *eLife* 10:e63910. https://doi.org/10.7554/elife.63910
60. Couce A, Tenaillon OA (2015) The rule of declining adaptability in microbial evolution experiments. *Frontiers in Genetics* 6:99. https://doi.org/10.3389/fgene.2015.00099
61. Lenski RE (2017) Experimental evolution and the dynamics of adaptation and genome evolution in microbial populations. *The ISME Journal* 11:2181-2194. https://doi.org/10.1038/ismej.2017.69
62. Wünsche A, Dinh DM, Satterwhite RS, et al. (2017) Diminishing-returns epistasis decreases adaptability along an evolutionary trajectory. *Nature Ecology & Evolution* 1:0061. https://doi.org/10.1038/s41559-016-0061
63. Khan AI, Dinh DM, Schneider D, et al. (2011) Negative Epistasis Between Beneficial Mutations in an Evolving Bacterial Population. *Science* 332:1193-1196. https://doi.org/10.1126/science.1203801
64. Chou HH, Chiu HC, Delaney NF, et al. (2011) Diminishing Returns Epistasis Among Beneficial Mutations Decelerates Adaptation. *Science* 332:1190-1192. https://doi.org/10.1126/science.1203799
65. Kryazhimskiy S, Rice DP, Jerison ER, et al. (2014) Global epistasis makes adaptation predictable despite sequence-level stochasticity. *Science* 344:1519-1522. https://doi.org/10.1126/science.1250939
66. Marsden CD, Ortega-Del Vecchyo D, O’Brien DP, et al. (2016) Bottlenecks and selective sweeps during domestication have increased deleterious genetic variation in dogs. *Proceedings of the National Academy of Sciences* 113:152-157. https://doi.org/10.1073/pnas.1512501113
67. Henn BM, Botigué LR, Bustamante CD, et al. (2015) Estimating the mutation load in human genomes. *Nature Reviews Genetics* 16:333-343. https://doi.org/10.1038/nrg3931
68. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
69. Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution* msw296. https://doi.org/10.1093/molbev/msw296
70. Kimura M (1962) On the probability of fixation of mutant genes in a population. *Genetics* 47:713-719. https://doi.org/10.1093/genetics/47.6.713
71. Ohta T, Tachida H (1990) Theoretical study of near neutrality. I. Heterozygosity and rate of mutant substitution. *Genetics* 126:219-229. https://doi.org/10.1093/genetics/126.1.219
72. Tachida H (1991) A study on a nearly neutral mutation model in finite populations. *Genetics* 128:183-192. https://doi.org/10.1093/genetics/128.1.183
73. Ohta T, Tachida H (1992) Theoretical study of near neutrality. II. Effect of subdivided population structure with local extinction and recolonization. *Genetics* 130:917-923. https://doi.org/10.1093/genetics/130.4.917
74. Araki H, Tachida H (1997) Bottleneck effect on evolutionary rate in the nearly neutral mutation model. *Genetics* 147:907-914. https://doi.org/10.1093/genetics/147.2.907
75. Charlesworth J, Eyre-Walker A (2007) The other side of the nearly neutral theory, evidence of slightly advantageous back-mutations. *Proceedings of the National Academy of Sciences* 104:16992-16997. https://doi.org/10.1073/pnas.0705456104
76. Eyre-Walker A, Woolfit M, Phelps T (2006) The distribution of fitness effects of new deleterious amino acid mutations in humans. *Genetics* 173:891-900. https://doi.org/10.1534/genetics.106.057570
77. Keightley PD, Eyre-Walker A (2007) Joint inference of the distribution of fitness effects of deleterious mutations and population demography based on nucleotide polymorphism frequencies. *Genetics* 177:2251-2261. https://doi.org/10.1534/genetics.107.080663
78. Eyre-Walker A, Keightley PD (2009) Estimating the rate of adaptive molecular evolution in the presence of slightly deleterious mutations and population size change. *Molecular Biology and Evolution* 26:2097-2108. https://doi.org/10.1093/molbev/msp119
79. Williamson SH, Hernandez R, Fledel-Alon A, et al. (2005) Simultaneous inference of selection and population growth from patterns of variation in the human genome. *Proceedings of the National Academy of Sciences* 102:7882-7887. https://doi.org/10.1073/pnas.0502300102
80. Gossmann TI, Song BH, Windsor AJ, et al. (2010) Genome wide analyses reveal little evidence for adaptive evolution in many plant species. *Molecular Biology and Evolution* 27:1822-1832. https://doi.org/10.1093/molbev/msq079
81. Strasburg JL, Kane NC, Raduski AR, et al. (2011) Effective population size is positively correlated with levels of adaptive divergence among annual sunflowers. *Molecular Biology and Evolution* 28:1569-1580. https://doi.org/10.1093/molbev/msq270
82. Slotte T, Foxe JP, Hazzouri KM, et al. (2010) Genome-wide evidence for efficient positive and purifying selection in Capsella grandiflora, a plant species with a large effective population size. *Molecular Biology and Evolution* 27:1813-1821. https://doi.org/10.1093/molbev/msq062
83. Foxe JP, Slotte T, Stahl EA, et al. (2009) Recent speciation associated with the evolution of selfing in Capsella. *Proceedings of the National Academy of Sciences* 106:5241-5245. https://doi.org/10.1073/pnas.0807679106
84. Koenig D, Hagmann J, Li R, et al. (2019) Long-term balancing selection drives evolution of immunity genes in Capsella. *eLife* 8:e43606. https://doi.org/10.7554/eLife.43606
85. Chen J, Bataillon T, Glémin S, et al. (2022) What does the distribution of fitness effects of new mutations reflect? Insights from plants. *New Phytologist* 233:1613-1619. https://doi.org/10.1111/nph.17826
86. Chen J, Bataillon T, Glémin S, et al. (2022) Hunting for beneficial mutations: conditioning on SIFT scores when estimating the distribution of fitness effect of new mutations. *Genome Biology and Evolution* 14:evab151. https://doi.org/10.1093/gbe/evab151
87. Chen J, Glémin S, Lascoux M (2020) From drift to draft: how much do beneficial mutations actually contribute to predictions of Ohta’s slightly deleterious model of molecular evolution? *Genetics* 214:1005-1018. https://doi.org/10.1534/genetics.119.302869
88. Muyle A, Martin H, Zemp N, et al. (2021) Dioecy is associated with high genetic diversity and adaptation rates in the plant genus Silene. *Molecular Biology and Evolution* 38:805-818. https://doi.org/10.1093/molbev/msaa229
89. Sendrowski J, Bataillon T (2024) fastDFE: fast and flexible inference of the distribution of fitness effects. *Molecular Biology and Evolution* 41:msae070. https://doi.org/10.1093/molbev/msae070
90. Tataru P, Bataillon T (2019) polyDFEv2.0: testing for invariance of the distribution of fitness effects within and across species. *Bioinformatics* 35:2868-2869. https://doi.org/10.1093/bioinformatics/bty1060
91. Balloux F, Lehmann L, de Meeûs T (2003) The population genetics of clonal and partially clonal diploids. *Genetics* 164:1635-1644. https://doi.org/10.1093/genetics/164.4.1635
