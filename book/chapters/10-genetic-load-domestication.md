# Chapter 10. Genetic load and the cost of domestication

**Status: Partly verified.** That recurrent deleterious mutation lowers mean fitness, and that this mutation load depends mainly on the mutation rate, is a well-established result of theory, and inbreeding depression shows that populations carry many recessive deleterious alleles. The cost of domestication, an increase in the number or frequency of deleterious variants in crops and livestock, is supported in rice, cassava, sunflower, maize and grapevine, but not in soybean or in several animal breeds, and the usual genomic measures count predicted deleterious alleles rather than measured fitness.

Related notes in this repository: [mutational-genetic-load](../../theories/mutational-genetic-load/THEORY.md), [mutation-selection-balance](../../theories/mutation-selection-balance/THEORY.md), [haldane-cost-of-selection](../../theories/haldane-cost-of-selection/THEORY.md), [inbreeding-depression](../../theories/inbreeding-depression/THEORY.md), [kondrashov-1995-dangerous-range-vsd](../../theories/kondrashov-1995-dangerous-range-vsd/THEORY.md), [vavilov-centers-of-origin](../../theories/vavilov-centers-of-origin/THEORY.md).

## 10.1 Statement and history

Haldane argued that in a species at equilibrium, deleterious genes are removed by selection as fast as mutation produces them, so the loss of fitness is roughly equal to the sum of all mutation rates and independent of how harmful each mutation is; he estimated it at about 5 per cent and called it the price paid for the capacity for further evolution [1]. Twenty years later he treated the substitution of favourable alleles as a second cost, the cost of natural selection, and suggested that each substitution takes about 300 generations on average, which would limit the rate of adaptive evolution [2]. Agrawal and Whitlock define mutation load as the reduction in individual fitness caused by segregating deleterious alleles, most of small effect, and note that inbreeding, synergistic epistasis, population structure and harsh environments can all lower it by removing more mutations per selective death [3].

Inbreeding depression is the most visible part of this load. Charlesworth and Charlesworth concluded that recessive or partially recessive deleterious alleles, some maintained by mutation and some by balancing selection, are the main cause, and that overdominance seems unimportant in most cases [4]. Hedrick and Garcia-Dorado summarise how purging and genetic rescue mitigate fitness decline during inbreeding, and why neither is a reliable remedy [5].

The idea of a cost of domestication came from rice genomes: Lu and colleagues found more amino acid substitutions during rice domestication than expected from comparisons among wild species, disproportionately radical ones, and proposed that artificial selection raised the frequency of linked deleterious mutations [6]. Moyers, Morrell and McKay later defined the hypothesis as an increase in the number, frequency or proportion of deleterious variants in domesticated species [7].

## 10.2 What the theory predicts

- **Load and mutation rate.** At equilibrium, load from mutations that are not completely recessive is close to the genomic deleterious mutation rate, almost independent of their effect sizes [1, 3].
- **Bottlenecks.** A bottleneck lets mildly deleterious alleles drift up, because selection is ineffective when Ne s is below about 1, so the realised load rises and stays high; strongly deleterious recessive alleles are exposed in homozygotes and purged (Figure 10.2) [8].
- **Domestication.** Bottlenecks, selfing and hitchhiking with selected alleles should raise the number and frequency of deleterious variants in domesticates [6, 7]. Clonal propagation should shelter recessive alleles in heterozygotes [9].
- **Introgression.** Gene flow from a wild relative with larger long-term Ne should lower the load of a domesticate at the introgressed regions [10].

## 10.3 Evidence for

- **Rice.** Domesticated japonica and indica individuals contain about 3–4% more deleterious alleles than wild O. rufipogon, with deleterious variants enriched in low-recombination regions and rising in frequency within putative sweeps; simulations point to the shift to selfing as the main driver [11].
- **Cassava.** In 241 accessions, the bottleneck and clonal propagation increased the number of deleterious alleles by 26% and fixed many deleterious amino acid changes; limited recombination made purging ineffective, and breeding has kept yield by masking recessive mutations in heterozygotes [12].
- **Sunflower and relatives.** In domesticated sunflower, the remaining variation is biased towards nonsynonymous and predicted deleterious mutations, which accumulate in low-recombination regions, and similar patterns appear in globe artichoke and cardoon [13].
- **Maize.** A protracted domestication bottleneck and serial founder effects increased deleterious alleles in maize relative to teosinte, most strongly in Andean maize; introgression from Zea mays ssp. mexicana in the highlands reduced them [10].
- **Barley and soybean cultivars.** Individual cultivars carry hundreds of deleterious SNPs on average, and known phenotype-altering variants are more often predicted to be deleterious than the genome-wide average [14].
- **Wild animals.** In Alpine ibex, the well-documented recolonisation bottlenecks purged highly deleterious mutations while mildly deleterious ones accumulated, even in populations of about 1,000 individuals [8].

## 10.4 Evidence against, and difficulties

- **Soybean.** In 781 accessions, domesticated soybean carries 7.1% fewer deleterious mutations than wild soybean, with a further 1.4% reduction from landraces to improved lines, and domestication sweep regions show reduced deleterious burden (Figure 10.1) [15].
- **Animals.** Bosse and colleagues argued, with data from commercial pig and chicken lines, that domestication by itself is not a prerequisite for genetic erosion [16].
- **Humans.** European Americans carry more homozygous damaging genotypes and a higher share of nonsynonymous variants than African Americans [17], but the average burden of damaging mutations per individual is very similar [18], and no higher load is found in non-Africans when the accumulation of nonsynonymous substitutions is measured directly [19]. Henn and colleagues stress that load estimates depend on assumed dominance and selection coefficients, which are poorly known [20].
- **Measurement.** Counts of predicted deleterious alleles depend on annotation tools, reference bias and dominance, and conditionally deleterious variants can even be favoured in crops [14, 21]. The demographic histories needed to interpret load are themselves being revised [22].
- **The substitution cost.** Haldane’s limit on the rate of adaptive substitution depends on assumptions about how selection acts on many loci at once [2]; the related note in this repository discusses these assumptions.

## 10.5 Status and reasoning

**Partly verified.** Mutation load, inbreeding depression from recessive alleles and purging are supported by theory and data [1, 4, 8]. An increased deleterious burden after domestication is found in several crops [10, 11, 12, 13] but not in soybean [15] or in some livestock [16], and in most cases what is measured is a count of predicted deleterious alleles, not a fitness loss [20].

## 10.6 Plants, crops and grapevine

- **Grapevine.** Cultivated grapes carry more deleterious mutations in heterozygous form than their wild ancestors, partly because clonal propagation shelters recessive mutations [9]. Structural variants are under strong purifying selection, particularly inversions and translocations, yet accumulate as recessive heterozygotes in clonal lineages [23]. Introgression from wild European grapes brought adaptive alleles but also raised the deleterious burden, mostly hidden in heterozygotes [24]. In a Pinot Noir pedigree, crossing and cloning concealed, while selfing purged, most deleterious and structural burden [25].
- **Potato.** A clonal tetraploid crop with severe inbreeding depression: 151 diploid potatoes carried about 345,000 predicted deleterious substitutions, enriched near centromeres, and segregation distortion in F2 populations located deleterious recessive alleles [26]. Genome design that tracked homozygosity and deleterious mutations produced fertile inbred lines and vigorous hybrids [27], and deleterious mutations inferred from a deep Solanaceae phylogeny improved genomic prediction of yield [28].
- **Selfing crops.** In maize lines selfed for six generations, heterozygous putatively deleterious SNPs were lost preferentially, more quickly where recombination is high [29]. In Eichhornia paniculata, selfing populations show reduced efficacy of selection together with purging of recessive deleterious mutations [30]. Linkage drag can bring load back: wild introgressions in sunflower inbred lines reduced load in coding sequence but mostly lowered yield and quality [31].

## 10.6a Vavilov centres of origin and the domestication syndrome

Where a crop began and which traits changed under cultivation are separate questions from genetic load, yet both can shape the demography and selection that produce a cost of domestication [6, 7, 22]. Two long-standing ideas frame these questions. In Vavilov’s account, a centre of origin is a comparatively small region, mostly in mountains and foothills, where cultivated plants originated and often show striking varietal diversity [32]. The domestication syndrome is the recurring set of morphological and physiological traits that separate cultivated plants from their wild progenitors [33]. From the founding works cited here, the centres-of-origin model is proposed (awaiting test) and contested by the non-centres alternative [32, 34]. The domestication syndrome is likewise proposed (awaiting test) as a descriptive pattern [33]. Archaeobotanical data show that its traits changed slowly, over centuries to millennia, and at different rates [35, 36], and genomic tests of crop origins, including those for grapevine, do not agree (section 10.6a.1).

### 10.6a.1 Centres of origin and non-centres

Vavilov distinguished seven principal world centres of origin of cultivated plants. For most of the crops he studied, he found the regions of origin confined to comparatively small territories, mainly in mountains and foothills, and he wrote that the seven centres had developed on the basis of an extremely rich wild flora [32]. Landraces are traditional, locally adapted crop populations maintained by farmers rather than by modern breeding programmes, and wild relatives are undomesticated species or populations closely related to a crop. Harlan proposed instead that agriculture arose independently in three areas, each with a centre and a non-centre, an area in which domestication was dispersed over 5,000 to 10,000 kilometres, and that crops did not necessarily originate in centres [34].

- **Diversity versus origin.** High diversity in landraces does not by itself identify one domestication site: Vavilov himself described his primary regions as often, though not always, marked by a great diversity of forms [32], Harlan argued that crops did not necessarily originate in centres [34], and simulations of a protracted domestication show that genome-wide data can point to a single geographic locality even for crops with several origins [37].
- **Gene flow after spread.** Gene flow from local wild relatives after a crop has spread can add variation far from the first site of cultivation, as with introgression from Zea mays ssp. mexicana into highland maize [10] and from European wild grapes into cultivated grapes [24].
- **Clonal crops and grapevine.** A test of a centre of origin needs population samples of landraces and wild relatives. Grapevine is a clonally propagated perennial crop [9], so a cultivar can be carried far from where it arose without sexual recombination. A vineyard plot, or a principal component analysis of modern wine regions, is therefore not a test of a centre of origin. Large resequencing studies of grapevine give two answers. Dong and colleagues inferred two domestications, about 11,000 years ago in Western Asia and the Caucasus, from 3,525 cultivated and wild accessions [38]. Xiao and colleagues inferred, from 345 samples, a single domestication followed by continuous gene flow between European wild and cultivated grapes over the past 2,000 years, especially from the wild grapes into wine grapes [24]. Neither study tests Vavilov’s seven centres as such.
- **Testing geographic origin.** One possible test, offered as a design and not as a published procedure, compares wild relatives and landraces across the full geographic range after removing clonal duplicates and accounting for isolation by distance. It asks whether diversity and ancestral alleles concentrate in one restricted region or follow a diffuse, multi-origin or isolation-by-distance pattern. A result that points to one region must still be checked against the simulations in [37].
- **What would break the centre model.** After clonal duplicates are removed and isolation by distance is modelled, the diversity of wild relatives and landraces is not concentrated in a geographically small region.

### 10.6a.2 The domestication syndrome

Hammer set out the domestication syndrome as the group of traits that repeatedly separates domesticated plants from their wild ancestors. The term itself goes back to Faegri (1981), whom Hammer cites [33]. His examples include the tough ear rachis of barley, the opium poppy capsule that no longer scatters its seeds, and, in common bean, a shift from a climbing to a bush growth form with larger pods, seeds and flowers, an example he takes from Evans (1980) [33]. He saw the syndrome as the result of an evolutionary process that often lasts centuries or even millennia, and he divided crops into seed-propagated field crops under mass selection and vegetatively propagated garden crops under individual selection [33].

The syndrome captures real parallel shifts across many seed crops [33, 35], but its traits did not arise as one package. Archaeobotanical evidence shows that most of them changed slowly, over centuries to millennia [35]. The order differed between crop groups: in grasses, grain size and shape increased before non-shattering ears became fixed, whereas in pulses the increase in seed size may have been delayed by 2,000 to 4,000 years [36]. A survey of 203 food crops found that several typical features of the model crops, among them loss of shattering and multiple origins, are less common across the wider set [39]. In perennial fruit crops, morphological changes parallel those of annual crops, but mating-system evolution and mode of reproduction differ [40].

These two frameworks connect directly to the cost of domestication. Selection on domestication-syndrome loci can drag linked deleterious alleles to higher frequency through hitchhiking, while geographic expansion from a restricted origin or through serial founder events can reduce effective population size and raise realised load [6, 7, 10, 22]. In perennial fruit crops, clonal propagation, multiple origins and crop–wild gene flow are reported to give mild domestication bottlenecks [40]. In clonal crops where vegetative propagation preserves heterozygous lineages, recessive deleterious variants may remain sheltered rather than purged, and simulations for grape show this [9]. This complicates any simple link between domestication geography, trait evolution and mutation burden [9, 22].

## 10.7 How to test it with public data

- **Data.** Resequencing of a crop and its wild progenitor, with an outgroup; for example rice and O. rufipogon, cassava HapMap, soybean and Glycine soja, or wild and cultivated grapes [11, 12, 15, 24].
- **Tools.** SIFT, PROVEAN or GERP for annotation, or a phylogenetic likelihood ratio test such as BAD_Mutations [14]; SLiM for forward simulations with dominance; ROH callers for inbreeding.
- **Analysis.** (1) Polarise alleles with an outgroup and annotate derived alleles. (2) Count derived deleterious alleles per genome, separately as homozygous and heterozygous, and compare with synonymous counts in the same individuals [18, 19]. (3) Compare crop and wild groups with the same sample size and the same reference genome, or a graph reference, to limit reference bias. (4) Fit a demographic model and simulate under it, with additive and recessive mutations, to see whether the observed difference requires a change in selection [20]. The script [`scripts/ch10_genetic_load_figures.py`](../scripts/ch10_genetic_load_figures.py) simulates realised and masked load through a bottleneck (Figure 10.2).
- **What would break the theory.** Domesticates with smaller Ne, selfing or clonal propagation consistently showing no more, or fewer, deleterious alleles than wild relatives, across annotation methods.

## 10.8 Open questions

- How much of the predicted load reduces yield or fitness in the field?
- Why does soybean show a lower burden after domestication when rice, which also became selfing, shows a higher one [11, 15]?
- How should breeders of clonal crops such as grapevine and potato use selfing or genome design to purge load without losing heterozygosity at useful loci [25, 27]?

## 10.9 Common mistakes

- Treating the number of predicted deleterious alleles as a fitness measure [20].
- Comparing groups that differ in sample size, sequencing depth or distance to the reference genome.
- Ignoring dominance: heterozygous recessive alleles cost little until inbreeding exposes them.
- Equating load with inbreeding depression; mildly deleterious additive alleles contribute to load but little to inbreeding depression.

## Figures

![Figure 10.1](../figures/ch10/published/kim2021_fig4.png)

**Figure 10.1.** Mutation burden in wild and domesticated soybean. (a) Number of deleterious nonsynonymous alleles per accession in wild (Glycine soja, n = 345), landrace (n = 332) and improved (n = 86) soybean. (b) The same in domestication sweep regions. (c) Deleterious alleles per 100 kb of coding sequence in sweep and control regions, by group. (d) Effective population size through time inferred by PSMC for pairs of domesticated (blue) and wild (red) genomes. Each plot shows the median and interquartile range, with whiskers at 1.5 times the interquartile range. Reproduced unchanged from Kim M-S, Lozano R, Kim JH, Bae DN, Kim S-T, Park J-H, Choi MS, Kim J, Ok H-C, Park S-K, Gore MA, Moon J-K, Jeong S-C (2021) The patterns of deleterious mutations during the domestication of soybean. *Nature Communications* 12:97, Figure 4. https://doi.org/10.1038/s41467-020-20337-3. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 10.2](../figures/ch10/fig10_2_load_bottleneck.png)

**Figure 10.2.** Wright–Fisher simulation of 5,000 mildly deleterious additive loci (s = 0.002, h = 0.5) and 5,000 strongly deleterious, nearly recessive loci (s = 0.5, h = 0.02), with mutation rate 10⁻⁵ per locus, through a bottleneck from N = 5,000 to N = 100 for 2,000 generations (grey). (a) Realised load, the sum over loci of 2pq·hs + q²s. (b) Masked load of the recessive class, s·pq(1 − 2h), which inbreeding would expose. (c) What the simulation shows and what it leaves out. Loci are unlinked; values are illustrative. Made with [`scripts/ch10_genetic_load_figures.py`](../scripts/ch10_genetic_load_figures.py).

## References

1. Haldane JBS (1937) The Effect of Variation of Fitness. *The American Naturalist* 71:337-349. https://doi.org/10.1086/280722
2. Haldane JBS (1957) The cost of natural selection. *Journal of Genetics* 55:511-524. https://doi.org/10.1007/BF02984069
3. Agrawal AF, Whitlock MC (2012) Mutation Load: The Fitness of Individuals in Populations Where Deleterious Alleles Are Abundant. *Annual Review of Ecology, Evolution, and Systematics* 43:115-135. https://doi.org/10.1146/annurev-ecolsys-110411-160257
4. Charlesworth B, Charlesworth D (1999) The genetic basis of inbreeding depression. *Genetical Research* 74:329-340. https://doi.org/10.1017/s0016672399004152
5. Hedrick PW, Garcia-Dorado A (2016) Understanding Inbreeding Depression, Purging, and Genetic Rescue. *Trends in Ecology & Evolution* 31:940-952. https://doi.org/10.1016/j.tree.2016.09.005
6. Lu J, Tang T, Tang H, et al. (2006) The accumulation of deleterious mutations in rice genomes: a hypothesis on the cost of domestication. *Trends in Genetics* 22:126-131. https://doi.org/10.1016/j.tig.2006.01.004
7. Moyers BT, Morrell PL, McKay JK (2018) Genetic Costs of Domestication and Improvement. *Journal of Heredity* 109:103-116. https://doi.org/10.1093/jhered/esx069
8. Grossen C, Guillaume F, Keller LF, et al. (2020) Purging of highly deleterious mutations through severe bottlenecks in Alpine ibex. *Nature Communications* 11:1001. https://doi.org/10.1038/s41467-020-14803-1
9. Zhou Y, Massonnet M, Sanjak JS, et al. (2017) Evolutionary genomics of grape ( Vitis vinifera ssp. vinifera ) domestication. *Proceedings of the National Academy of Sciences* 114:11715-11720. https://doi.org/10.1073/pnas.1709257114
10. Wang L, Beissinger TM, Lorant A, et al. (2017) The interplay of demography and selection during maize domestication and expansion. *Genome Biology* 18:215. https://doi.org/10.1186/s13059-017-1346-4
11. Liu Q, Zhou Y, Morrell PL, et al. (2017) Deleterious variants in Asian rice and the potential cost of domestication. *Molecular Biology and Evolution*:msw296. https://doi.org/10.1093/molbev/msw296
12. Ramu P, Esuma W, Kawuki R, et al. (2017) Cassava haplotype map highlights fixation of deleterious mutations during clonal propagation. *Nature Genetics* 49:959-963. https://doi.org/10.1038/ng.3845
13. Renaut S, Rieseberg LH (2015) The Accumulation of Deleterious Mutations as a Consequence of Domestication and Improvement in Sunflowers and Other Compositae Crops. *Molecular Biology and Evolution* 32:2273-2283. https://doi.org/10.1093/molbev/msv106
14. Kono TJY, Fu F, Mohammadi M, et al. (2016) The Role of Deleterious Substitutions in Crop Genomes. *Molecular Biology and Evolution* 33:2307-2317. https://doi.org/10.1093/molbev/msw102
15. Kim MS, Lozano R, Kim JH, et al. (2021) The patterns of deleterious mutations during the domestication of soybean. *Nature Communications* 12:97. https://doi.org/10.1038/s41467-020-20337-3
16. Bosse M, Megens H, Derks MFL, et al. (2019) Deleterious alleles in the context of domestication, inbreeding, and selection. *Evolutionary Applications* 12:6-17. https://doi.org/10.1111/eva.12691
17. Lohmueller KE, Indap AR, Schmidt S, et al. (2008) Proportionally more deleterious genetic variation in European than in African populations. *Nature* 451:994-997. https://doi.org/10.1038/nature06611
18. Simons YB, Turchin MC, Pritchard JK, et al. (2014) The deleterious mutation load is insensitive to recent population history. *Nature Genetics* 46:220-224. https://doi.org/10.1038/ng.2896
19. Do R, Balick D, Li H, et al. (2015) No evidence that selection has been less effective at removing deleterious mutations in Europeans than in Africans. *Nature Genetics* 47:126-131. https://doi.org/10.1038/ng.3186
20. Henn BM, Botigué LR, Bustamante CD, et al. (2015) Estimating the mutation load in human genomes. *Nature Reviews Genetics* 16:333-343. https://doi.org/10.1038/nrg3931
21. Dwivedi SL, Heslop-Harrison P, Spillane C, et al. (2023) Evolutionary dynamics and adaptive benefits of deleterious mutations in crop gene pools. *Trends in Plant Science* 28:685-697. https://doi.org/10.1016/j.tplants.2023.01.006
22. Gaut BS, Seymour DK, Liu Q, et al. (2018) Demography and its effects on genomic variation in crop domestication. *Nature Plants* 4:512-520. https://doi.org/10.1038/s41477-018-0210-1
23. Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
24. Xiao H, Liu Z, Wang N, et al. (2023) Adaptive and maladaptive introgression in grapevine domestication. *Proceedings of the National Academy of Sciences* 120:e2222041120. https://doi.org/10.1073/pnas.2222041120
25. Xiao H, Wang Y, Liu W, et al. (2025) Impacts of reproductive systems on grapevine genome and breeding. *Nature Communications* 16:2031. https://doi.org/10.1038/s41467-025-56817-7
26. Zhang C, Wang P, Tang D, et al. (2019) The genetic basis of inbreeding depression in potato. *Nature Genetics* 51:374-378. https://doi.org/10.1038/s41588-018-0319-1
27. Zhang C, Yang Z, Tang D, et al. (2021) Genome design of hybrid potato. *Cell* 184:3873-3883.e12. https://doi.org/10.1016/j.cell.2021.06.006
28. Wu Y, Li D, Hu Y, et al. (2023) Phylogenomic discovery of deleterious mutations facilitates hybrid potato breeding. *Cell* 186:2313-2328.e15. https://doi.org/10.1016/j.cell.2023.04.008
29. Roessler K, Muyle A, Diez CM, et al. (2019) The genome-wide dynamics of purging during selfing in maize. *Nature Plants* 5:980-990. https://doi.org/10.1038/s41477-019-0508-7
30. Arunkumar R, Ness RW, Wright SI, et al. (2015) The Evolution of Selfing Is Accompanied by Reduced Efficacy of Selection and Purging of Deleterious Mutations. *Genetics* 199:817-829. https://doi.org/10.1534/genetics.114.172809
31. Huang K, Jahani M, Gouzy J, et al. (2023) The genomics of linkage drag in inbred lines of sunflower. *Proceedings of the National Academy of Sciences* 120:e2205783119. https://doi.org/10.1073/pnas.2205783119
32. Vavilov NI (1932) The process of evolution in cultivated plants. *Proceedings of the Sixth International Congress of Genetics* 1:331-342. http://www.esp.org/books/6th-congress/facsimile/contents/6th-cong-p331-vavilov.pdf
33. Hammer K (1984) Das Domestikationssyndrom. *Die Kulturpflanze* 32:11-34. https://doi.org/10.1007/BF02098682
34. Harlan JR (1971) Agricultural origins: centers and noncenters. *Science* 174:468-474. https://doi.org/10.1126/science.174.4008.468
35. Fuller DQ, Denham T, Arroyo-Kalin M, et al. (2014) Convergent evolution and parallelism in plant domestication revealed by an expanding archaeological record. *Proceedings of the National Academy of Sciences* 111:6147-6152. https://doi.org/10.1073/pnas.1308937110
36. Fuller DQ (2007) Contrasting patterns in crop domestication and domestication rates: recent archaeobotanical insights from the Old World. *Annals of Botany* 100:903-924. https://doi.org/10.1093/aob/mcm048
37. Allaby RG, Fuller DQ, Brown TA (2008) The genetic expectations of a protracted model for the origins of domesticated crops. *Proceedings of the National Academy of Sciences* 105:13982-13986. https://doi.org/10.1073/pnas.0803780105
38. Dong Y, Duan S, Xia Q, et al. (2023) Dual domestications and origin of traits in grapevine evolution. *Science* 379:892-901. https://doi.org/10.1126/science.add8655
39. Meyer RS, DuVal AE, Jensen HR (2012) Patterns and processes in crop domestication: an historical review and quantitative analysis of 203 global food crops. *New Phytologist* 196:29-48. https://doi.org/10.1111/j.1469-8137.2012.04253.x
40. Miller AJ, Gross BL (2011) From forest to field: perennial fruit crop domestication. *American Journal of Botany* 98:1389-1414. https://doi.org/10.3732/ajb.1000522
