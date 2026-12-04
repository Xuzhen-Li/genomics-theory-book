# Chapter 8. Linked selection and Lewontin’s paradox

**Status: Verified (phenomenon); relative contributions and Lewontin’s paradox Contested.** Selection at one site reduces neutral diversity at linked sites; the positive correlation between diversity and recombination rate has been found in Drosophila, humans, birds and plants, and models of background selection and sweeps predict much of the variation in diversity along genomes. What is disputed is how much comes from background selection versus sweeps in each species, and whether linked selection can explain why diversity varies so little among species compared with population size (Lewontin’s paradox).

Related notes in this repository: [background-selection](../../theories/background-selection/THEORY.md), [hudson-kaplan-bgs-with-recombination](../../theories/hudson-kaplan-bgs-with-recombination/THEORY.md), [nordborg-charlesworth-bgs-map](../../theories/nordborg-charlesworth-bgs-map/THEORY.md), [hitchhiking-sweeps](../../theories/hitchhiking-sweeps/THEORY.md), [genetic-draft](../../theories/genetic-draft/THEORY.md), [hill-robertson-interference](../../theories/hill-robertson-interference/THEORY.md), [begun-aquadro-recombination-diversity](../../theories/begun-aquadro-recombination-diversity/THEORY.md).

## 8.1 Statement and history

### 8.1.1 Statement of the theory

Maynard Smith and Haigh showed that when a favourable substitution occurs, average heterozygosity at linked neutral loci is reduced to an extent that falls with distance; in large populations this effect could matter more than random fixation and might explain why polymorphism varies less than expected among populations of different size [1]. Kaplan, Hudson and Langley used the coalescent to describe the steady-state effect of such hitchhiking on the number of neutral polymorphic sites [2]. Charlesworth, Morgan and Charlesworth showed that selection against deleterious mutations also reduces linked neutral variability, because a new neutral variant persists only in gametes free of deleterious alleles; they called this background selection (BGS) [3]. Nordborg, Charlesworth and Charlesworth derived an approximate equation for BGS with an arbitrary genetic map and distribution of selection coefficients, which failed only with very weak selection and tight linkage [4].

Hudson and Kaplan derived an analytic expression for expected neutral diversity with deleterious mutation and recombination; on the third chromosome of *Drosophila melanogaster*, it matched low variation near the centromeres, whereas matching low variation near the tips required assuming considerably smaller selection coefficients than then-available estimates [28]. Charlesworth derived formulae for weakly selected, completely linked loci: most effects of BGS can be predicted by multiplying effective population size by the frequency of mutation-free gametes, and BGS increases the fixation rate of slightly deleterious mutations and reduces that of advantageous ones [29].

### 8.1.2 History and key papers

Hill and Robertson had shown earlier, in simulations of selection on two linked loci in small populations, that the process is specified by N·i·α, N·i·β and Nc, so that linkage limits the response to selection [5]. Gillespie proposed that recurrent sweeps act like a form of drift at linked sites (pseudohitchhiking or genetic draft), whose coalescent has multiple mergers and a different frequency spectrum [6].

In 1995, coalescent simulations by Braverman and colleagues demonstrated that simple recurrent hitchhiking predicts a large, negative Tajima’s D, and that it is not a sufficient explanation for loci with reduced segregating sites but no skew toward rare variants [31]. In 2011, Neher and Shraiman found that in a facultatively outcrossing population with rare outcrossing and recombination relative to fitness differences, the dynamics of genetic draft cannot be captured by an effective neutral model and the spectrum of quasi-neutral alleles changes from ν⁻¹ to ν⁻² [35].

## 8.2 What the theory predicts

### 8.2.1 Diversity tracks recombination

Neutral diversity should be lower in regions of low recombination and high density of selected sites, while divergence between species is not reduced by linked selection alone (Figure 8.2a). Under background selection, weakly selected mutations are more likely than strongly selected ones to produce regional patterning of variability along a chromosome in response to local recombination rates [4].

### 8.2.2 Different footprints

BGS reduces diversity with a mild skew of the frequency spectrum; sweeps leave local troughs, an excess of high-frequency derived alleles and long haplotypes (Figure 8.2b). Under recurrent partial sweeps, for a given reduction in diversity, spectrum distortion depends primarily on frequencies rapidly reached by selected alleles, so frequent low-frequency sweeps can profoundly reduce diversity while leaving the spectrum relatively unperturbed [36].

### 8.2.3 Population size

If linked selection is more effective in large populations, it should compress the range of diversity among species, which is one proposed solution to Lewontin’s paradox. In facultatively outcrossing populations where recombination is rare, Neher and Shraiman found that neutral fixation time increases only slowly with population size and depends sensitively on the ratio r/σ [35].

### 8.2.4 Efficacy of selection

Hill–Robertson interference should reduce the efficacy of selection in low-recombination regions [7]. Under background selection at completely linked loci, fixation rates increase for slightly deleterious mutations and decrease for advantageous mutations [29].

## 8.3 Evidence for

### 8.3.1 Drosophila

Begun and Aquadro found that nucleotide diversity across 20 gene regions of D. melanogaster correlates with recombination rate, while divergence does not [8]. Comeron built a genome-wide BGS map from annotations and recombination rates, without using polymorphism data, and found that BGS shapes variation across the whole genome, including long introns and intergenic regions [9]. Elyashiv and colleagues jointly inferred the parameters of BGS and sweeps and concluded that linked selection reduces diversity in D. melanogaster more than previously appreciated [10]. Sella and colleagues argued that much of the Drosophila genome is under purifying selection and that a large fraction of differences between species are adaptive [11].

### 8.3.2 Humans

Neutral diversity is reduced near conserved features, an average reduction of 19–26% on the autosomes and 12–40% on the X chromosome [12]. A BGS model explains about 60% of the variance in diversity at the megabase scale; adding sweeps does not improve the fit, and about 80% of the relevant deleterious mutations are in non-exonic regions [13]. BGS and biased gene conversion together affect up to 95% of human variants [14]. However, after correcting 1000 Genomes Project data for BGS, Enard and colleagues detected signatures of positive selection that correlated better with ENCODE-predicted regulatory sequences than with the positions of amino acid substitutions [39].

### 8.3.3 Across species

In 40 species of obligately sexual eukaryotes, Corbett-Detig and colleagues used the relationship between diversity and recombination to estimate how much selection reduces linked neutral diversity, and found that the reduction is larger in species with larger census size (Figure 8.1) [15]. Across 76 non-model animal transcriptomes, however, Romiguier and colleagues found no detectable effect of geographic range or invasive status, whereas parental-investment traits predicted diversity [46].

### 8.3.4 Birds

In 200 genomes of four Ficedula flycatcher species, a heterogeneous landscape of differentiation emerged within species and was shaped by linked selection and recombination rate variation [16]. Burri argued that long-term linked selection can mimic footprints of positive selection in genome scans [17]. Across 444 genomes from three avian clades spanning 50 million years, ρ, π, FST, PBS and dxy were correlated across clades, supporting a role of linked selection not necessarily associated with adaptation and speciation [51].

## 8.4 Evidence against, and difficulties

### 8.4.1 Lewontin’s paradox is not solved by linked selection alone

With diversity from 172 metazoan taxa and new census size estimates, Buffalo found a significant relationship between diversity and census size and a negative relationship between map length and census size, but showed that even strong and abundant linked selection is unlikely to explain the narrow range of diversity [18]. Charlesworth and Jensen argued that direct selection and hitchhiking are unlikely to be sufficient, and highlighted population size change: many species may be far from the high equilibrium diversity their census sizes imply [19]. The marine alga Emiliania huxleyi, with an astronomically large population, shows an extreme case of the paradox [20]. Across 44 non-model animal species pairs, the proportion of adaptive amino-acid substitution correlated positively with effective population size, apparently owing to more efficient purifying selection in large populations rather than faster adaptive accumulation [49].

### 8.4.2 Distinguishing modes

The long controversy between BGS and hitchhiking left fundamental questions open, especially for regions of low recombination [21]. Charlesworth and Jensen stressed how hard it is to separate the footprints of sweeps, BGS, associative overdominance and Hill–Robertson interference [22]. Estimates differ between species: sweeps add little in humans [13] but appear pervasive in Drosophila [10]. Machine learning in six human populations found evidence for widespread soft sweeps [41], whereas theory and simulation found high false-positive rates in three soft-sweep studies of humans, *Drosophila* and HIV [42].

### 8.4.3 Species differences

Cutter and Payseur noted extreme disparities among species in the strength of the diversity–recombination correlation and discussed why [23]. Across 34 animal and 28 plant genomes, longevity and propagule size best explained synonymous diversity in animals, whereas longevity and mating system played major roles in plants [48].

### 8.4.4 Model limits

BGS formulas assume strongly selected mutations; weaker mutations interfere with one another, and the standard approximations then overestimate the effect [4, 7]. In 2015, approximate Bayesian simulations found that omitting BGS can significantly bias demographic inference, and noted that simple effective-population-size rescaling lacked thorough analysis as a sufficient correction [56].

## 8.5 Status and reasoning

### 8.5.1 Status label and its reasons

**Verified as a phenomenon; contested in its quantitative role.** That selection reduces linked neutral diversity is supported in every well-studied species group [8, 9, 12, 15], and BGS models predict much of the variation along the human genome [13]. The relative weight of BGS and sweeps differs between species [10, 13], and linked selection appears insufficient to explain Lewontin’s paradox on its own [18, 19].

### 8.5.2 What would change the verdict

The verified status of the phenomenon would be challenged if diversity failed to correlate with recombination after accounting for mutation rate and gene density in a species with variable recombination (section 8.7.4). Kern and Hahn argued that ubiquitous adaptive variation rejects the universality of the neutral theory [66], whereas Johri and colleagues argued that testing adaptation requires first defining a baseline model of ubiquitous nonadaptive processes [67]. Meanwhile, current linked-selection models are unlikely to explain the diversity–census-size relationship across metazoans [18], and non-equilibrium population size changes may contribute to Lewontin’s paradox [19]. This implies that reclassifying the quantitative role requires frameworks that jointly separate linked selection and demography across taxa.

## 8.6 Plants, crops and grapevine

### 8.6.1 Arabidopsis

The level of polymorphism varies too much among genomic regions to fit standard neutral models, and is negatively correlated with gene density, as expected under linked selection [24]. Strong selfing reduces effective recombination, which should enlarge the regions affected by each selected site. In data from more than 600 *Arabidopsis thaliana* individuals, Hämälä and Tiffin presented evidence that GC-biased gene conversion hinders purging of deleterious mutations [59].

### 8.6.2 Maize

Patterns of diversity in and near genes show little evidence of selection on beneficial amino acid substitutions; the domestication bottleneck reduced the efficiency of purifying selection, and present-day expansion has strengthened it on young alleles, so the strength of linked selection changes with demography [25].

### 8.6.3 Grapevine

Cultivated grapes carry more heterozygous deleterious mutations than wild grapes, partly because clonal propagation shelters recessive mutations [26], and introgression from wild grapes brought both adaptive alleles and additional deleterious load [27]. In a clonal crop, selected sites stay linked to their neighbours for as long as a cultivar is propagated, so the regions affected by linked selection should be larger than recombination maps from sexual crosses suggest. In Chardonnay, Cabernet Sauvignon and population samples, Zhou and colleagues found strong purifying selection against structural variants, which nonetheless accrue as recessive heterozygotes in clonally propagated grapevine lineages [63].

### 8.6.4 Domestication scans

Stephan noted that the work to distinguish BGS and hitchhiking produced practical tools for finding genes involved in adaptation and domestication [21]. A domestication scan should use a BGS-based null model rather than a uniform neutral one [9, 17]. In Asian rice (*Oryza sativa*), domesticated individuals carried approximately 3–4% more deleterious alleles than wild *O. rufipogon*; deleterious variants were enriched in low-recombination regions and rose in frequency within putative sweeps similarly to synonymous SNPs [65].

## 8.7 How to test it with public data

### 8.7.1 Data

The data are population resequencing data, a genetic map and a gene annotation for the same species, and an outgroup for divergence.

### 8.7.2 Tools

The tools are windowed π and divergence (pixy, scikit-allel; see [Appendix B](appendix-b-methods-distances-gene-flow-frequency-spectrum.md), section B.3.1), recombination maps from Chapter 7, and BGS maps or composite likelihood models of linked selection [10, 13].

### 8.7.3 Analysis

The analysis proceeds in four steps. (1) Compute π, divergence and gene density in windows of 100 kb to 1 Mb. (2) Correlate π with recombination rate and gene density, controlling for divergence as a proxy for mutation rate [8]. (3) Fit a model with BGS only and with BGS plus sweeps and compare fits [13, 15]. (4) For demographic inference, use regions of high recombination far from genes [14]. The script [`scripts/ch08_linked_selection_figures.py`](../scripts/ch08_linked_selection_figures.py) computes expected BGS reductions (Figure 8.2).

### 8.7.4 What would break the theory

The theory would be broken by the absence of a correlation between diversity and recombination once mutation rate and gene density are accounted for, in a species with variable recombination.

## 8.8 Recent discoveries, 2015–2026

### 8.8.1 Constraint and diversity maps from large samples refine estimates of background selection

In 2020, Karczewski and colleagues quantified the mutational constraint spectrum from variation in 141,456 humans [68]. Using 76,156 human genomes from the Genome Aggregation Database (gnomAD), Chen and colleagues built a whole-genome mutational constraint map (genomic non-coding constraint of haploinsufficient variation, Gnocchi) with a mutational model incorporating local sequence context and regional genomic features [69]. Average constraint was stronger in protein-coding than in non-coding sequences; constrained non-coding regions were enriched for known regulatory elements and variants implicated in complex human diseases and traits, and more constrained regulatory elements tended to regulate more constrained protein-coding genes [69]. Independently, fitting a joint model of sweeps and background selection to autosomal polymorphism data from the 1000 Genomes Project indicated that regions under purifying selection are best predicted by phylogenetic conservation, with approximately 80% of deleterious mutations affecting neutral diversity occurring in non-exonic regions [13]. Non-equilibrium demography also modifies background selection in human samples: using Thousand Genomes Project sequences and forward simulations, Torres, Szpiech and Hernandez observed larger proportional decreases in neutral diversity within strong BGS regions in non-African than in African populations, replicated this in non-African ancestral segments of admixed populations, and attributed these differences to sustained or recurrent out-of-Africa bottlenecks [70]. A simulation study of MSMC and fastsimcoal2 found that, even after masking functional regions, BGS may cause mis-inference of population growth under constant size or decline, and proposed a potential correction: averaging over the distribution of fitness effects as a nuisance parameter allowed demographic inference with reasonable accuracy, even from directly selected sites [71].

### 8.8.2 Selective interference and genetic draft in large populations

In 2007, Desai and Fisher analysed asexual populations with multiple concurrent beneficial mutations and found that interference produces a steady-state fitness variation and adaptation rate that grow only logarithmically with population size and mutation rate [72]; in 2013, Neher reviewed rapid adaptation under genetic draft, where neutral diversity depends weakly on population size but strongly on the rate of adaptation, and coalescents with multiple mergers rather than Kingman’s coalescent are appropriate genealogical models [73]. Using a forward-time analysis of a nonrecombining locus, Cvijović, Good and Desai derived analytical expressions for the full site frequency spectrum under strong purifying selection, and found that neutral mutations can display sweep-like behaviour while deleterious mutations can reach substantial frequencies before extinction [75]. In that analysis, whenever BGS was strong enough to reduce genetic diversity, it also substantially distorted the low- and high-frequency ends of the spectrum, which can mimic population expansion or positive selection; these distortions become particularly important in larger samples but may have small effects in smaller samples [75]. Relaxing the assumption of negligible sweep duration, Campos and Charlesworth tested new expressions against multilocus simulations parametrised for *Drosophila melanogaster*, suggesting that crossing-over correlations with synonymous diversity and adaptive evolution rate in *Drosophila* are probably mainly caused by BGS, whereas sweeps and population-size changes are needed for frequency-spectrum distortions [76]. Over short timescales, Buffalo and Coop developed expressions for the temporal autocovariance in neutral allele-frequency changes that polygenic selection generates [78], and reported sizeable genome-wide impacts of selection in three evolve-and-resequence studies [79].

## 8.9 Common mistakes

- Using genic or low-recombination regions as neutral references for demographic inference.
- Reading every diversity trough as a selective sweep; BGS and low mutation rates also produce troughs.
- Interpreting the diversity–recombination correlation without checking whether recombination is mutagenic (divergence also correlated).
- Treating census size as the population size that sets diversity.
- Interpreting genomic islands of high relative differentiation as regions shielded from gene flow without checking absolute divergence, because reduced diversity can elevate relative differentiation even when absolute divergence is not higher [53].
- Assuming that masking functional genomic regions eliminates background selection bias in demographic inference, when a simulation study found that background selection may still cause mis-inference of population growth under constant size or decline [71].

## 8.10 Open questions

### 8.10.1 How much of Lewontin’s paradox reflects populations being far from equilibrium rather than selection?

Pairwise diversity across 172 metazoan taxa varies by two orders of magnitude while census sizes vary over several, and current linked-selection models are unlikely to explain this relationship even under strong, abundant selection [18]. Charlesworth and Jensen argued that direct selection and hitchhiking are unlikely to suffice and highlighted that many species may sit far below equilibrium diversity for their current census sizes [19]. Comparative data across 34 animal and 28 plant genomes also associate synonymous diversity with life-history traits and mating system [48]. Conversely, in the marine phytoplankton *Emiliania huxleyi*, polymorphism indicates larger past populations and frequent recombination, leading Filatov to exclude demography and asexuality and invoke strong genetic draft for its low silent diversity (π approximately 0.006) [20]. This implies that settling the question requires jointly reconstructing long-term population histories and linked selection across diverse taxa.

### 8.10.2 How strong is linked selection in clonal crops, where sexual recombination is rare?

In grapevine, genomic data indicate a protracted 22,000-year pre-domestication decline and an excess of heterozygous deleterious mutations partly caused by clonal propagation [26], while structural variants accrue as recessive heterozygotes despite purifying selection [63] and wild introgression adds further heterozygous deleterious load [27]. In cassava, deep sequencing of 241 accessions identified more than 28 million variants and found that a domestication bottleneck and clonal propagation together fixed many deleterious amino acid changes, increased deleterious alleles by 26%, and left mutations ineffectively purged owing to limited recombination [62]. None of the cited studies directly quantifies neutral diversity reduction from clonal linked selection [需补引: quantitative estimates of neutral diversity reduction caused by linked selection in clonal crops versus sexual relatives]. This implies that settling the question requires comparing neutral diversity, recombination maps and deleterious load across paired clonal cultivars and sexual wild relatives.

### 8.10.3 Can BGS maps built from annotation alone replace the need for neutral reference regions?

In *Drosophila melanogaster*, a BGS landscape built without polymorphism data explained up to 70% of autosomal diversity variation across chromosome arms at the 100 kb scale [9]. Comeron argued for using BGS as a null hypothesis, while noting caveats including incomplete annotations, temporally variable recombination landscapes, non-equilibrium demography, balancing selection and non-crossover gene conversion [37]. In humans, phylogenetic conservation predicted purifying-selection targets well, with approximately 80% of relevant deleterious mutations in non-exonic regions [13], yet BGS and GC-biased gene conversion together affected as much as 95% of variants, and conditioning on regions above 1.5 cM/Mb and on C↔G and A↔T mutations identified a set of SNPs that is mostly unaffected [14]. Moreover, a simulation study found that BGS may still cause mis-inference of population growth even after masking functional regions [71]. This implies that settling the question requires testing annotation-based BGS maps against empirical neutral reference regions.

### 8.10.4 Which mix of background selection, sweeps and interference quantitatively resolves Lewontin’s paradox?

Strong purifying selection at a nonrecombining locus can itself generate sweep-like neutral dynamics and frequency-spectrum distortions [75], whereas in simulations modelled on real human and *Drosophila* genomes, BGS rarely mimicked hitchhiking, although the authors found evidence that BGS increases the false-negative rate for hitchhiking [45]. Empirically, sweeps add little beyond BGS in humans [13] but contribute substantially in *Drosophila melanogaster* [10], where multilocus simulations suggest BGS mainly drives crossing-over correlations while sweeps and demography drive spectrum distortions [76]. Genetic draft models predict weak population-size scaling in rapidly adapting populations [73], and evolve-and-resequence data report sizeable genome-wide impacts of selection over short timescales [79]. This implies that settling the mix requires unified models combining BGS, sweeps and interference across taxa with measured recombination and census sizes.

### 8.10.5 Can polygenic selection create signals that look like linked selection?

Polygenic adaptation may occur through subtle allele-frequency shifts at many loci [82], and could allow rapid adaptation without producing classical signatures of selective sweeps [83]. Hayward and Sella modelled a sudden shift in fitness optimum analytically and described a rapid directional phase creating small frequency differences between aligned and opposed alleles, followed by a longer stabilising-selection phase [85]. In humans, combining GWAS effect sizes with drift models across the Human Genome Diversity Panel identified putative signals of local adaptation [82]. Over short timescales, random associations between neutral sites and polygenic fitness backgrounds reduce effective population size and generate temporal autocovariance [78]. None of the cited studies tests how often polygenic adaptation mimics BGS or sweeps in single-time-point scans [需补引: simulations testing whether polygenic adaptation mimics BGS or sweep signatures in single-time-point genome scans]. This implies that settling the question requires joint forward simulations evaluated with both single-time-point and temporal statistics.

### 8.10.6 How can linked selection be removed from demographic inference in practice?

Omitting BGS can bias approximate Bayesian demographic inference [56], and non-equilibrium demography amplifies human BGS differences across populations [70]. In humans, conditioning on regions above 1.5 cM/Mb and on C↔G or A↔T mutations identified a set of SNPs that is mostly unaffected by BGS or GC-biased gene conversion [14]. Joint inference frameworks estimate demography and purifying selection simultaneously: Johri, Charlesworth and Jensen inferred much slower growth in Zambian *Drosophila melanogaster* than when purifying selection was neglected [80], and a proposed method that averages over the distribution of fitness effects as a nuisance parameter allowed demographic inference with reasonable accuracy even from directly selected sites [71]. However, a 2022 review noted remaining theoretical, computational and model-violation challenges [81], alongside calls for analysis-specific nonadaptive baseline models [67]. This implies that settling best practice requires benchmarking filtering and joint-inference methods across realistic recombination and demographic regimes.

## Figures

![Figure 8.1](../figures/ch08/published/corbettdetig2015_fig1.png)

**Figure 8.1.** Estimating the impact of selection on linked neutral variation. A population genetic model with hitchhiking and background selection was fitted to neutral diversity and recombination rate in 500 kb windows. Grey points, windows; blue, model fit; red, predicted neutral diversity in the absence of selection; dashed, observed neutral diversity. A, Drosophila melanogaster (large population); B, Przewalski’s horse (small population). Reproduced unchanged from Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural selection constrains neutral diversity across a wide range of species. *PLoS Biology* 13:e1002112, Figure 1. https://doi.org/10.1371/journal.pbio.1002112. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 8.2](../figures/ch08/fig08_2_background_selection.png)

**Figure 8.2.** (a) Expected neutral diversity relative to its neutral value (B) for a site in the middle of a 2 Mb region with evenly spread deleterious mutations, as a function of local recombination rate, from B = exp(−U / (sh + R(1 − sh))) with U = 2Lu and R = cL. The formula ignores interference among selected sites, so values near zero for weak selection (sh = 0.001) are not realistic. (b) How background selection and sweeps differ and what they share. Computed values; made with [`scripts/ch08_linked_selection_figures.py`](../scripts/ch08_linked_selection_figures.py).

## References

1. Maynard Smith J, Haigh J (1974) The hitch-hiking effect of a favourable gene. *Genetical Research* 23:23-35. https://doi.org/10.1017/s0016672300014634
2. Kaplan NL, Hudson RR, Langley CH (1989) The "hitchhiking effect" revisited. *Genetics* 123:887-899. https://doi.org/10.1093/genetics/123.4.887
3. Charlesworth B, Morgan MT, Charlesworth D (1993) The effect of deleterious mutations on neutral molecular variation. *Genetics* 134:1289-1303. https://doi.org/10.1093/genetics/134.4.1289
4. Nordborg M, Charlesworth B, Charlesworth D (1996) The effect of recombination on background selection. *Genetical Research* 67:159-174. https://doi.org/10.1017/s0016672300033619
5. Hill WG, Robertson A (1966) The effect of linkage on limits to artificial selection. *Genetical Research* 8:269-294. https://doi.org/10.1017/s0016672300010156
6. Gillespie JH (2000) Genetic Drift in an Infinite Population: The Pseudohitchhiking Model. *Genetics* 155:909-919. https://doi.org/10.1093/genetics/155.2.909
7. Charlesworth B (2012) The Effects of Deleterious Mutations on Evolution at Linked Sites. *Genetics* 190:5-22. https://doi.org/10.1534/genetics.111.134288
8. Begun DJ, Aquadro CF (1992) Levels of naturally occurring DNA polymorphism correlate with recombination rates in D. melanogaster. *Nature* 356:519-520. https://doi.org/10.1038/356519a0
9. Comeron JM (2014) Background Selection as Baseline for Nucleotide Variation across the Drosophila Genome. *PLoS Genetics* 10:e1004434. https://doi.org/10.1371/journal.pgen.1004434
10. Elyashiv E, Sattath S, Hu TT, et al. (2016) A Genomic Map of the Effects of Linked Selection in Drosophila. *PLOS Genetics* 12:e1006130. https://doi.org/10.1371/journal.pgen.1006130
11. Sella G, Petrov DA, Przeworski M, et al. (2009) Pervasive Natural Selection in the Drosophila Genome? *PLoS Genetics* 5:e1000495. https://doi.org/10.1371/journal.pgen.1000495
12. McVicker G, Gordon D, Davis C, et al. (2009) Widespread Genomic Signatures of Natural Selection in Hominid Evolution. *PLoS Genetics* 5:e1000471. https://doi.org/10.1371/journal.pgen.1000471
13. Murphy DA, Elyashiv E, Amster G, et al. (2023) Broad-scale variation in human genetic diversity levels is predicted by purifying selection on coding and non-coding elements. *eLife* 12:e76065. https://doi.org/10.7554/eLife.76065
14. Pouyet F, Aeschbacher S, Thiéry A, et al. (2018) Background selection and biased gene conversion affect more than 95% of the human genome and bias demographic inferences. *eLife* 7:e36317. https://doi.org/10.7554/eLife.36317
15. Corbett-Detig RB, Hartl DL, Sackton TB (2015) Natural Selection Constrains Neutral Diversity across A Wide Range of Species. *PLOS Biology* 13:e1002112. https://doi.org/10.1371/journal.pbio.1002112
16. Burri R, Nater A, Kawakami T, et al. (2015) Linked selection and recombination rate variation drive the evolution of the genomic landscape of differentiation across the speciation continuum of Ficedula flycatchers. *Genome Research* 25:1656-1665. https://doi.org/10.1101/gr.196485.115
17. Burri R (2017) Interpreting differentiation landscapes in the light of long-term linked selection. *Evolution Letters* 1:118-131. https://doi.org/10.1002/evl3.14
18. Buffalo V (2021) Quantifying the relationship between genetic diversity and population size suggests natural selection cannot explain Lewontin’s Paradox. *eLife* 10:e67509. https://doi.org/10.7554/eLife.67509
19. Charlesworth B, Jensen JD (2022) How Can We Resolve Lewontin’s Paradox? *Genome Biology and Evolution* 14:evac096. https://doi.org/10.1093/gbe/evac096
20. Filatov DA (2019) Extreme Lewontin’s Paradox in Ubiquitous Marine Phytoplankton Species. *Molecular Biology and Evolution* 36:4-14. https://doi.org/10.1093/molbev/msy195
21. Stephan W (2010) Genetic hitchhiking versus background selection: the controversy and its implications. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:1245-1253. https://doi.org/10.1098/rstb.2009.0278
22. Charlesworth B, Jensen JD (2021) Effects of Selection at Linked Sites on Patterns of Genetic Variability. *Annual Review of Ecology, Evolution, and Systematics* 52:177-197. https://doi.org/10.1146/annurev-ecolsys-010621-044528
23. Cutter AD, Payseur BA (2013) Genomic signatures of selection at linked sites: unifying the disparity among species. *Nature Reviews Genetics* 14:262-274. https://doi.org/10.1038/nrg3425
24. Nordborg M, Hu TT, Ishino Y, et al. (2005) The Pattern of Polymorphism in Arabidopsis thaliana. *PLoS Biology* 3:e196. https://doi.org/10.1371/journal.pbio.0030196
25. Beissinger TM, Wang L, Crosby K, et al. (2016) Recent demography drives changes in linked selection across the maize genome. *Nature Plants* 2:16084. https://doi.org/10.1038/nplants.2016.84
26. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape ( Vitis vinifera ssp. vinifera ) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
27. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120

[28] Hudson RR, Kaplan NL (1995) Deleterious background selection with recombination. *Genetics* 141:1605-1617. https://doi.org/10.1093/genetics/141.4.1605

[29] Charlesworth B (1994) The effect of background selection against deleterious mutations on weakly selected, linked variants. *Genetical Research* 63:213-227. https://doi.org/10.1017/s0016672300032365

[31] Braverman JM, Hudson RR, Kaplan NL, et al. (1995) The hitchhiking effect on the site frequency spectrum of DNA polymorphisms. *Genetics* 140:783-796. https://doi.org/10.1093/genetics/140.2.783

[35] Neher RA, Shraiman BI (2011) Genetic Draft and Quasi-Neutrality in Large Facultatively Sexual Populations. *Genetics* 188:975-996. https://doi.org/10.1534/genetics.111.128876

[36] Coop G, Ralph P (2012) Patterns of Neutral Diversity Under General Models of Selective Sweeps. *Genetics* 192:205-224. https://doi.org/10.1534/genetics.112.141861

[37] Comeron JM (2017) Background selection as null hypothesis in population genomics: insights and challenges from Drosophila studies. *Philosophical Transactions of the Royal Society B: Biological Sciences* 372:20160471. https://doi.org/10.1098/rstb.2016.0471

[39] Enard D, Messer PW, Petrov DA (2014) Genome-wide signals of positive selection in human evolution. *Genome Research* 24:885-895. https://doi.org/10.1101/gr.164822.113

[41] Schrider DR, Kern AD (2017) Soft Sweeps Are the Dominant Mode of Adaptation in the Human Genome. *Molecular Biology and Evolution* 34:1863-1877. https://doi.org/10.1093/molbev/msx154

[42] Harris RB, Sackman A, Jensen JD (2018) On the unfounded enthusiasm for soft selective sweeps II: Examining recent evidence from humans, flies, and viruses. *PLOS Genetics* 14:e1007859. https://doi.org/10.1371/journal.pgen.1007859

[45] Schrider DR (2020) Background Selection Does Not Mimic the Patterns of Genetic Diversity Produced by Selective Sweeps. *Genetics* 216:499-519. https://doi.org/10.1534/genetics.120.303469

[46] Romiguier J, Gayral P, Ballenghien M, et al. (2014) Comparative population genomics in animals uncovers the determinants of genetic diversity. *Nature* 515:261-263. https://doi.org/10.1038/nature13685

[48] Chen J, Glémin S, Lascoux M (2017) Genetic Diversity and the Efficacy of Purifying Selection across Plant and Animal Species. *Molecular Biology and Evolution* 34:1417-1428. https://doi.org/10.1093/molbev/msx088

[49] Galtier N (2016) Adaptive Protein Evolution in Animals and the Effective Population Size Hypothesis. *PLOS Genetics* 12:e1005774. https://doi.org/10.1371/journal.pgen.1005774

[51] Vijay N, Weissensteiner M, Burri R, et al. (2017) Genomewide patterns of variation in genetic diversity are shared among populations, species and higher‐order taxa. *Molecular Ecology* 26:4284-4295. https://doi.org/10.1111/mec.14195

[53] Cruickshank TE, Hahn MW (2014) Reanalysis suggests that genomic islands of speciation are due to reduced diversity, not reduced gene flow. *Molecular Ecology* 23:3133-3157. https://doi.org/10.1111/mec.12796

[56] Ewing GB, Jensen JD (2015) The consequences of not accounting for background selection in demographic inference. *Molecular Ecology* 25:135-141. https://doi.org/10.1111/mec.13390

[59] Hämälä T, Tiffin P (2020) Biased Gene Conversion Constrains Adaptation in Arabidopsis thaliana. *Genetics* 215:831-846. https://doi.org/10.1534/genetics.120.303335

[62] Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845

[63] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8

[65] Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution* msw296. https://doi.org/10.1093/molbev/msw296

[66] Kern AD, Hahn MW (2018) The Neutral Theory in Light of Natural Selection. *Molecular Biology and Evolution* 35:1366-1371. https://doi.org/10.1093/molbev/msy092

[67] Johri P, Aquadro CF, Beaumont M, et al. (2022) Recommendations for improving statistical inference in population genomics. *PLOS Biology* 20:e3001669. https://doi.org/10.1371/journal.pbio.3001669

[68] Karczewski KJ, Francioli LC, Tiao G, et al. (2020) The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. https://doi.org/10.1038/s41586-020-2308-7

[69] Chen S, Francioli LC, Goodrich JK, et al. (2023) A genomic mutational constraint map using variation in 76,156 human genomes. *Nature* 625:92-100. https://doi.org/10.1038/s41586-023-06045-0

[70] Torres R, Szpiech ZA, Hernandez RD (2018) Human demographic history has amplified the effects of background selection across the genome. *PLOS Genetics* 14:e1007387. https://doi.org/10.1371/journal.pgen.1007387

[71] Johri P, Riall K, Becher H, et al. (2021) The Impact of Purifying and Background Selection on the Inference of Population History: Problems and Prospects. *Molecular Biology and Evolution* 38:2986-3003. https://doi.org/10.1093/molbev/msab050

[72] Desai MM, Fisher DS (2007) Beneficial Mutation–Selection Balance and the Effect of Linkage on Positive Selection. *Genetics* 176:1759-1798. https://doi.org/10.1534/genetics.106.067678

[73] Neher RA (2013) Genetic Draft, Selective Interference, and Population Genetics of Rapid Adaptation. *Annual Review of Ecology, Evolution, and Systematics* 44:195-215. https://doi.org/10.1146/annurev-ecolsys-110512-135920

[75] Cvijović I, Good BH, Desai MM (2018) The Effect of Strong Purifying Selection on Genetic Diversity. *Genetics* 209:1235-1278. https://doi.org/10.1534/genetics.118.301058

[76] Campos JL, Charlesworth B (2019) The Effects on Neutral Variability of Recurrent Selective Sweeps and Background Selection. *Genetics* 212:287-303. https://doi.org/10.1534/genetics.119.301951

[78] Buffalo V, Coop G (2019) The Linked Selection Signature of Rapid Adaptation in Temporal Genomic Data. *Genetics* 213:1007-1045. https://doi.org/10.1534/genetics.119.302581

[79] Buffalo V, Coop G (2020) Estimating the genome-wide contribution of selection to temporal allele frequency change. *Proceedings of the National Academy of Sciences* 117:20672-20680. https://doi.org/10.1073/pnas.1919039117

[80] Johri P, Charlesworth B, Jensen JD (2020) Toward an Evolutionarily Appropriate Null Model: Jointly Inferring Demography and Purifying Selection. *Genetics* 215:173-192. https://doi.org/10.1534/genetics.119.303002

[81] Johri P, Eyre-Walker A, Gutenkunst RN, et al. (2022) On the prospect of achieving accurate joint estimation of selection with population history. *Genome Biology and Evolution* 14:evac088. https://doi.org/10.1093/gbe/evac088

[82] Berg JJ, Coop G (2014) A Population Genetic Signal of Polygenic Adaptation. *PLoS Genetics* 10:e1004412. https://doi.org/10.1371/journal.pgen.1004412

[83] Pritchard JK, Pickrell JK, Coop G (2010) The Genetics of Human Adaptation: Hard Sweeps, Soft Sweeps, and Polygenic Adaptation. *Current Biology* 20:R208-R215. https://doi.org/10.1016/j.cub.2009.11.055

[85] Hayward LK, Sella G (2022) Polygenic adaptation after a sudden change in environment. *eLife* 11:e66697. https://doi.org/10.7554/elife.66697
