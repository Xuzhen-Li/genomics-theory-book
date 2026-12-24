# Chapter 15. The C-value enigma

**Status: Decoupling of genome size from gene number Verified; its causes Partly verified.** Haploid DNA content (the C-value) varies tens of thousands of times among eukaryotes, with no relation to organismal complexity or gene number. Among plants, recorded sizes now run from compact carnivorous genomes near 61 Mb to the 160.45 Gb genome of the fork fern *Tmesipteris oblanceolata*, a span of about 2,500-fold (Figure 15.3) [63, 66]. Genome sequences have shown where the extra DNA is: mostly transposable elements and other repeats, with polyploidy adding further variation. Why some lineages keep more of it is less settled. Differences in the rates of transposon amplification and DNA removal are well documented; selection through cell size and development time (the nucleotype) has good correlational and some population-level support; the role of small effective population size is disputed.

Related notes in this repository: [c-value-junk-dna](../../theories/c-value-junk-dna/THEORY.md), [cavalier-smith-1978-nucleoskeletal-c-value](../../theories/cavalier-smith-1978-nucleoskeletal-c-value/THEORY.md), [lynch-conery-2003-genome-complexity](../../theories/lynch-conery-2003-genome-complexity/THEORY.md), [drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md), [selfish-dna](../../theories/selfish-dna/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md).

## 15.1 Statement and history

### 15.1.1 Statement of the theory

Organisms with similar complexity, and even related species, can differ many-fold in DNA content. Gregory attributes the name C-value paradox to Thomas (1971): DNA amount is constant within a species because it is the stuff of genes, yet it is unrelated to expected gene number [2, 57, 58]. Gregory preferred the name C-value enigma: genome size varies more than 200,000-fold among eukaryotes and bears no relation to organismal complexity, but the origins of this variation and the reasons for its clearly non-random distribution remain unclear [2]. The paradox is largely dissolved once most DNA is recognised as non-coding; the enigma is the set of questions that remain about where that DNA comes from, how it is gained and lost, and why its amount is distributed non-randomly [58]. Two families of explanation were proposed [2]. Mutation-pressure theories see most extra DNA as junk or selfish DNA, spread by its own replication [4, 5], and genome size as the balance of gains and losses (Figure 15.2) [3]. Petrov’s mutational-equilibrium model makes that balance explicit: genome size settles where DNA loss through small deletions equals DNA gain through longer insertions, without requiring selection for an optimal size (Figure 15.4) [60]. Optimal-DNA theories emphasise the strong correlation of DNA content with cell and nuclear volume. Cavalier-Smith’s skeletal-DNA hypothesis treats nuclear DNA amount as a determinant of nuclear volume, and therefore of cell volume, so that selection on cell size can adjust genome size [6, 59]. A third, non-adaptive explanation links eukaryotic genome expansion to long-term reductions in effective population size, under which selection is less able to remove slightly harmful insertions [8]. Sequencing shows that extra DNA sits mainly in repeats rather than genes [10]. Whole-genome duplication adds further shifts in DNA content [27]. The enigma therefore separates where extra DNA resides from why lineages retain different amounts of it through gain-and-loss mechanisms, cellular selection, polyploidy and effective population size.

### 15.1.2 History and key papers

Mirsky and Ris found that the amount of DNA per chromosome set is constant among the cells of an organism and between egg and sperm, but varies among species in a way that is not in proportion to the number of genes and is related to cell mass [1]. Thomas reviewed chromosome organisation in 1971 and framed the mismatch between constant DNA content and gene number as the C-value paradox [57]. Cavalier-Smith argued that DNA has functions unrelated to coding, setting cell volume through replication origins and nuclear volume through its bulk, so that DNA content is adjusted to cell size [6]. In 2005 he restated the skeletal-DNA theory: nuclear DNA content, together with how tightly that DNA is packed, sets nuclear volume, and the wide spread of genome sizes follows from the wide spread of cell volumes [59]. Bennett had already shown that cell cycle and meiosis durations rise with DNA content in plants, and that annual species have less DNA than perennials [7]. Gregory concluded that the evidence favours a nucleotypic view, in which bulk DNA has direct effects on cell size and division rate that selection can act on [2], and in 2005 he reviewed the parallel patterns in plants and animals and urged a shared attack on the enigma [58]. Petrov’s 2002 model treated genome size as a mutational equilibrium between small deletions and longer insertions [60]. Lynch and Conery proposed a third, non-adaptive explanation: genome expansion in eukaryotes is a passive outcome of long-term reductions in effective population size, in which selection is less able to remove slightly harmful mutations that add DNA [8]. Whitney and Garland later reanalysed that comparison with phylogenetic correction and found no significant association of Neu with genome size [9]. Later comparative genomics allowed direct studies of long-term gain and loss. In 2017, Kapusta, Suh and Feschotte analysed birds and mammals over the past 100 million years, reporting evidence for an ‘accordion’ model in which transposable element gains were counteracted by large segmental deletions [31]. In 2020, Blommaert reviewed the debate, noting that whether genome size is neutral or selected may remain open and highlighting combining modern sequencing with experimental evolution [30].

## 15.2 What the theory predicts

### 15.2.1 No relation with gene number

Genome size should vary far more than gene number, and the difference should be repeat DNA [10].

### 15.2.2 Repeat dynamics

Large genomes should contain many high-copy transposon families and recent bursts, small ones few, and DNA removal by small deletions and recombination should vary among lineages [11, 12]. Under Petrov’s equilibrium model, a lower deletion rate per nucleotide should leave a larger genome, and long-term size differences among animals should track differences in those deletion rates [60]. In plants, deletion-biased repair of double-strand breaks is predicted to shrink genomes when insertions do not keep pace [61, 62]. Under simple repeat accumulation, the largest seed-plant genomes might be expected to consist almost entirely of repetitive sequences [33]. In birds and mammals, an accordion model links transposable element gains to counteracting large segmental deletions [31].

![Figure 15.5](../figures/ch15/fig15_5_genome_size_gain_loss_balance_repeats.png)

**Figure 15.5. Genome size as a dynamic balance between DNA gain and DNA loss.** (a) Genome size is the net balance of processes that add DNA and processes that remove it. Gains include LTR retrotransposon bursts (copy-and-paste insertions), whole-genome and segmental duplications, and tandem repeat expansion. Losses include unequal homologous recombination, which leaves solo-LTRs, illegitimate recombination and small deletions, and purifying selection against excess DNA, which is strongest at high effective population size (Ne) [11, 12, 31]. (b) Contrasting outcomes. A compact genome such as Arabidopsis thaliana (about 135 Mb) has densely packed coding genes, little intergenic space and low transposable element content, kept low by a high deletion rate or strong purging. An expanded repeat-rich genome, such as those of maize, conifers or salamanders (more than 2–20 Gb), has a similar number of coding genes spread across large intergenic regions and is dominated by nested retrotransposon blocks and tandem repeats. Large genomes therefore hold vastly more repeats rather than more genes, which is the repeat-based answer to the C-value enigma [11, 12, 33]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [11, 12, 31, 33].

### 15.2.3 Nucleotype

Genome size should correlate with cell size, cell cycle duration and the traits that depend on them, such as stomatal size and density and minimum generation time [7, 13]. Because a cell must contain its genome, genome size sets a lower bound on cell size; smaller genomes should therefore allow smaller guard cells, denser packing of stomata and veins, and a higher upper limit on area-based photosynthesis (Figure 15.4) [64]. In diploid herbaceous plants, geometrical scaling constraints predict an isometric genome size–cell volume relation, giving a 1/3 exponent for cell diameter and membrane-transport-limited division processes, and no relation for metabolism-limited processes [37].

### 15.2.4 Population size

If drift drives expansion, genome size should be larger in lineages with smaller effective population size, after phylogenetic correction [8, 9]. Where selection efficacy falls, repeat elements should be less efficiently purged by purifying selection, as tested in subterranean asellid isopods [34].

## 15.3 Evidence for

### 15.3.1 The range

Eukaryotic genomes vary more than 60,000-fold in size, not explained by gene number, in comparisons of more than 500 species [10]. A later survey of nearly 20,000 eukaryotic genomes likewise places the range at over 61,000-fold [63]. In plants, Pellicer, Fay and Leitch reported *Paris japonica* at 1C = 152.23 pg, extending the angiosperm range to about 2,400-fold [14, 15]. Fernández and colleagues later give that angiosperm record as 148.89 Gb/1C and report a larger eukaryotic genome in the fork fern *Tmesipteris oblanceolata*, at 160.45 ± 0.81 Gb/1C, about 7% larger than *P. japonica* and about 1,190 times an *Arabidopsis thaliana* genome of 135 Mb (Figure 15.3) [63]. They write that this discovery extends the known genome-size range to over 61,000-fold among eukaryotes and about 2,500-fold among plants [63]. The Plant DNA C-values database and its animal and fungal counterparts hold values for more than 10,000 species [16, 17]. Among vertebrates, assemblies now include the 32-gigabase-pair Mexican axolotl (*Ambystoma mexicanum*) genome [39]. They also include the chromosome-quality genome of the Australian lungfish (*Neoceratodus forsteri*), the largest known animal genome at about 14× the human genome [40].

### 15.3.2 Repeats make the difference

In maize, nested retrotransposons account for more than 60% of the *Adh1* region and at least half of the nuclear DNA [18]. *Oryza australiensis* gained more than 90,000 retrotransposon copies in the last 3 million years and doubled its genome without polyploidy [19]. In cotton (*Gossypium*), genomes from 880 to 2,460 Mb are 40–65% transposable elements, one family of gypsy-like retrotransposons, Gorge3, accounts for a major fraction of the change, and LTR retrotransposons tripled genome size over the 5–10 million years since the genus arose [20]. However, a consistent bioinformatic comparison of 101 seed-plant species spanning 0.06–148.9 Gbp revealed a shift in repeat-sequence turnover above about 10 Gbp, leaving the largest genomes only about 55% repetitive [33].

### 15.3.3 DNA loss balances gain

Laupala crickets, with a genome 11 times larger than *Drosophila*, lose DNA more than 40 times more slowly [12]. Petrov found that genome size in animals scales as a negative 1.3 power of the deletion rate per nucleotide, and interpreted that relation as evidence that size is held near a mutational equilibrium [60]. In rice and *Arabidopsis*, unequal homologous and illegitimate recombination remove retrotransposons quickly; most intact elements in plants are less than 3 million years old [21]. Across five angiosperms, the same mechanisms act with different relative efficiencies, and larger genomes have many families with more than 10,000 copies [11]. In *Arabidopsis thaliana*, double-strand-break repair left a net loss of DNA, mainly through single-strand annealing and non-homologous end-joining, whereas barley showed only a very weak net loss [62]. Over the past 100 million years in birds and mammals, transposable element gains were counteracted by large segmental deletions, with birds and bats having more compact genomes than flightless relatives yet more dynamic DNA gain and loss [31].

### 15.3.4 Small genomes have little intergenic DNA

The bladderwort *Utricularia gibba* has an 82 Mb genome with a typical number of plant genes and almost no intergenic DNA, despite at least three whole-genome duplications [22]. In the related carnivorous genus *Genlisea*, Greilhuber and colleagues measured 1C values of 63 Mb in *G. margaretae* and 64 Mb in *G. aurea*, then the smallest recorded angiosperm genomes [65]. Fleischmann and colleagues later placed the smallest value in *G. tuberosa*, at about 61 Mb, with some strains of *G. aurea* near 64 Mb, while other *Genlisea* genomes reach about 1,700 Mb [66]. A draft assembly of *G. aurea* covered 43.4 Mb of a 63.6 Mb genome and found fewer genes and shorter non-coding regions than in *Mimulus guttatus* [67]. Vu and colleagues compared *G. nigrocaulis* (86 Mb) with *G. hispidula* (1,550 Mb): the small genome was interpreted as shrinkage by retroelement silencing and deletion-biased double-strand-break repair from an ancestor of 400–800 Mb, while the large genome expanded by whole-genome duplication and retrotransposition [61]. The sequenced *Arabidopsis thaliana* genome is about 125 Mb [68]. *Utricularia*, the smallest *Genlisea* genomes and *Arabidopsis* show that a plant gene set can be kept in a small genome (Figure 15.3) [22, 66, 68].

### 15.3.5 Nucleotype effects

Across 101 angiosperms, genome size is positively related to guard cell length and epidermal cell area and negatively to stomatal density [13]. Flowering plants alone underwent rapid genome downsizing in the early Cretaceous, which allowed smaller cells and more veins and stomata per leaf area [23]. Large-genome plant genera are less species-rich, large-genome species are rarer in extreme environments and have lower maximum photosynthetic rates [24]. Across 11 published datasets on diploid herbaceous plants, genome size scaling with cell size and S-phase duration matched geometrical predictions [37]. Across vascular plants, angiosperm genome downsizing restructured leaf mesophyll cell packing, sustaining carbon dioxide (CO₂) diffusion [38]. Roddy and colleagues found that genome size strongly predicts meristematic cell volume (R² = 0.98) and, less tightly, final guard-cell volume in terrestrial vascular plants (R² = 0.48). Across 210 vascular species, the upper 90th quantile of area-based photosynthetic rate fell with genome size, with a slope of −0.18 ± 0.03, and a nearly identical slope appeared among angiosperms alone [64].

### 15.3.6 Selection within a species

In maize landraces and highland teosinte, genome size and repeat content fall with altitude in parallel in Mesoamerica and South America, population structure alone cannot explain the clines, and genome size is negatively related to the rate of cell production, which affects flowering time (Figure 15.1) [25, 26].

## 15.4 Evidence against, and difficulties

### 15.4.1 Correlation is not cause

Most nucleotype evidence is comparative; the relation between genome size and cell size is weak within trees and shrubs [13] and weak in a teosinte experiment, where the effect on cell production was stronger [25]. In diploid herbaceous plants, overall cell cycle duration did not match the 1/3 geometrical scaling prediction, and the relationship consists of S-phase duration, which has the predicted 1/3 exponent, and a genome-size-independent threshold reflecting G1 and G2 phase duration [37].

### 15.4.2 Population size

Lynch and Conery reported that Neu explained 66% of genome-size variation across about 30 taxa from bacteria to vertebrates [8, 9]. After phylogenetic correction, Whitney and Garland found no significant association of Neu (effective population size times mutation rate) with genome size, gene number, intron size or number, transposon number, transposon fraction or other genomic traits in that dataset; the phylogenetically corrected genome-size regression had P = 0.137 [9]. They concluded that the dataset then available did not support a mechanistic link between Ne and those genomic attributes [9]. Conversely, 11 groundwater shifts in asellid isopods showed higher dN/dS (non-synonymous to synonymous substitution ratio) and a 25% average genome size increase without a polymorphism correlation [34]. In bacteria and eukaryotes, a gene’s energetic burden generally declines in larger cells [35].

### 15.4.3 Selection may not be needed

Differences in the activity of mechanisms of amplification and deletion could explain current variation in plant genome size without selection, though they do not exclude it [21].

### 15.4.4 Polyploidy confounds

Genome size changes by whole-genome duplication, and polyploid genomes are plastic in chromosome number, transposon activity and DNA loss, so C-value comparisons must separate ploidy from repeat content [27]. *Genlisea* shows both routes in one genus: *G. hispidula* became allotetraploid and reached 1,550 Mb, while *G. nigrocaulis* shrank to 86 Mb, and Fleischmann and colleagues found that ploidy and genome size were not tightly coupled across the genus [61, 66]. After duplication, diploidization can remove DNA again, so a large C-value need not record the original chromosome doubling alone [27].

## 15.5 Status and reasoning

### 15.5.1 Status label and its reasons

**Decoupling from gene number: verified. Causes: partly verified.** The range of genome size, its independence of gene number and its basis in repeats and polyploidy are documented by sequencing and large databases [10, 17, 18, 20]. The balance of transposon gain and DNA loss is shown directly [11, 12, 19]. Nucleotype selection has broad correlational support and a few population-level cases [13, 23, 25], while the effective population size explanation is not supported once phylogeny is controlled [9].

### 15.5.2 What would change the verdict

The Verified grade would be broken by close relatives showing large genome-size differences not due to repeats or ploidy, or by a strong positive gene-number–genome-size relation across eukaryotes. Reconciling the conflicting evidence could help move the causes beyond Partly verified. Whitney and Garland found no phylogenetically corrected association of Neu with genome size across Lynch and Conery’s species [9]. Conversely, 11 asellid isopod groundwater shifts linked reduced selection efficacy to a 25% average genome-size increase [34]. Seed-plant repeat turnover shifts above about 10 Gbp [33]. A study across vascular plants links angiosperm genome downsizing to leaf CO₂ diffusion [38]. Reallocation of phosphorus (and eventually nitrogen) from DNA to RNA under sustained selection for rapid growth in nutritionally limited environments has been argued to lead to genome streamlining in eukaryotes [36]. Blommaert highlighted combining sequencing with experimental evolution [30]. Multi-clade tests could help clarify these mechanisms.

## 15.6 Plants, crops and grapevine

### 15.6.1 Plants as the best test

Plants span about 2,500-fold in genome size, from compact Lentibulariaceae genomes near 61 Mb to *Tmesipteris oblanceolata* at 160.45 Gb, and plant data link genome size to stomata, cell size, generation time and ecology (Figure 15.3) [7, 13, 24, 63, 66].

### 15.6.2 Maize

Maize is a classic large, repeat-rich genome [18]. Genome size is smaller in landraces than in teosintes and, in maize, falls with altitude [26]; Bilinski and colleagues connect this to selection on flowering time through the rate of cell division (Figure 15.1) [25]. Assemblies of 26 diverse maize lines revealed high variation in the total gene set [50]. A complete 2,178.6 Mb assembly of Mo17 resolved all ten centromeres and a 26.8 Mb nucleolar organiser region [45].

### 15.6.3 Rice and cotton

Retrotransposon bursts doubled the genome of *O. australiensis* [19] and tripled genome size in *Gossypium* lineages [20]. Within cultivated rice (*Oryza sativa*), a pan-genome of 33 diverse accessions uncovered 171,072 structural variations and 25,549 gene copy number variations [52].

### 15.6.4 Grapevine

The grapevine reference, from the Pinot Noir-derived line PN40024, revealed an ancestral hexaploidization shared by major groups of flowering plants [28]. That first assembly totals 487 Mb, close to a previously reported genome size of 475 Mb, and the paper reports no recent whole-genome duplication in grapevine; three approaches estimated that 41.4% of the genome is repetitive or transposable-element DNA [28]. The gap-free assembly of PN40024 is 69 Mb longer than the first version and 67% of it is annotated as repeats [29]. Grapevine is therefore a moderately sized plant genome, larger than *Arabidopsis* or *Utricularia* and far smaller than maize, with a substantial repeat fraction [28, 29]. In Chardonnay, Cabernet Sauvignon and wild progenitors, structural variants experience strong purifying selection yet accrue as recessive heterozygotes in clonal cultivars [55]. A super-pangenome of nine wild North American grape genomes captured haplotype variation within and across species [56]. In a clonally propagated crop, a new transposon insertion or deletion in one plant is copied to all of its cuttings, so somatic changes in repeats can separate clones of one cultivar; measuring them needs long-read assemblies of several clones.

## 15.7 How to test it with public data

### 15.7.1 Data

Public data sources include the Plant DNA C-values database [17] and animal and fungal databases [16], genome assemblies with repeat annotations, and flow cytometry and low-coverage sequencing of populations [25].

### 15.7.2 Tools

Analyses use RepeatMasker, EDTA or RepeatExplorer for repeat content, LTR insertion dating from the divergence of the two long terminal repeats [21], and phylogenetic comparative methods such as phylogenetic generalised least squares [9].

### 15.7.3 Analysis

(1) Partition genome size into genes, repeat families and other DNA in related species [20]. (2) Date LTR insertions and estimate deletion rates [11, 21]. (3) Test genome size against cell size or environment within a species while controlling for population structure [25]. The script [`scripts/ch15_c_value_figures.py`](../scripts/ch15_c_value_figures.py) simulates genome size under insertion and deletion (Figure 15.2). Published 1C values from compact to giant plant genomes are plotted by [`scripts/fig15_3_plant_genome_size_spectrum.py`](../scripts/fig15_3_plant_genome_size_spectrum.py) (Figure 15.3). The mutational-equilibrium and nucleotype schematics are drawn by [`scripts/fig15_4_equilibrium_and_nucleotype.py`](../scripts/fig15_4_equilibrium_and_nucleotype.py) (Figure 15.4).

### 15.7.4 What would break the theory

The descriptive part of the theory would be broken by large genome size differences between close relatives that are not due to repeats or ploidy, or by a strong positive relation between gene number and genome size across eukaryotes.

## 15.8 Recent discoveries, 2015–2026

### 15.8.1 Complete assemblies resolve previously missing repeats

In humans, the Telomere-to-Telomere Consortium presented T2T-CHM13, a complete 3.055 billion–base pair sequence addressing the remaining 8% left unfinished since 2000, with gapless assemblies for all chromosomes except Y; it added nearly 200 million base pairs (1956 gene predictions, 99 predicted to be protein coding) and completed centromeric satellites, recent segmental duplications and five acrocentric short arms [41]. T2T-CHM13 maps showed pericentromeric and centromeric repeats form 6.2% of the human genome (189.9 megabases), revealing multimegabase rearrangements, layered repeat expansions linked to centromere position and high chromosome X centromere variation [42]. Segmental duplications formed nearly one-third of the added sequence, raising the human estimate from 5.4% to 7.0% (218 million base pairs), while 91% of the newly resolved 68.3 Mbp better represented copy number variation across 268 human genomes [43]. Ultra-long reads resolved all five *Arabidopsis* centromeres, showing sequence homogenisation, retrotransposon disruption and repressive DNA methylation [44]. In maize line Mo17, a 2,178.6 Mb single-contig-per-chromosome assembly resolved TAG repeat arrays up to 235 kb, a 26.8 Mb nucleolar organiser region with 2,974 45S rDNA copies and transposon insertions, and all ten centromeres [45].

Long reads and optical mapping assembled the 32-gigabase-pair Mexican axolotl (*Ambystoma mexicanum*) genome, with an expansion of introns and intergenic regions largely attributable to multiplication of long terminal repeat retroelements, and with evidence that intron size in developmental genes is under constraint [39]. A chromosome-quality Australian lungfish (*Neoceratodus forsteri*) assembly, about 14× the human genome, attributed its size mostly to huge intergenic regions and introns that are about 90% repetitive (mainly long interspersed nuclear elements) with active transposable elements expanding differently from salamanders [40]. Across 101 seed-plant species spanning 0.06–148.9 Gbp analysed consistently, repeat turnover shifted fundamentally above about 10 Gbp, leaving the largest genomes only about 55% repetitive [33]. In 2024, flow cytometry placed *Tmesipteris oblanceolata* at 160.45 Gb/1C, above the angiosperm record of *Paris japonica* [63]. Extending complete assemblies across more taxa could help clarify how repeat architecture scales with genome size.

### 15.8.2 Pangenomes reveal structural variation within species

A review from bacteria to humans noted that a single reference genome is inadequate for many purposes, motivating pan-genomes [48]. A plant review observed that single references omit within-species diversity and that variable gene groups are commonly enriched for biotic and abiotic stress annotations [49]. Long-read sequencing of 15 human genomes resolved 99,604 insertions, deletions and inversions [47]. The Human Pangenome Reference Consortium built a human pangenome reference from 47 phased, diploid assemblies, adding 119 million base pairs of euchromatic polymorphic sequences and 1,115 gene duplications over GRCh38, cutting short-read small-variant errors by 34% and raising structural variants per haplotype by 104% [46].

Pan-genome studies in crops include the following. Twenty-six maize lines showed high gene-set variation beyond a core set and aided trait mapping [50]. A soybean pan-genome from 26 assemblies plus three earlier genomes enabled genotyping across 2,898 accessions [51]. A 33-accession rice pan-genome found 171,072 structural variations and 25,549 gene copy number variations, detecting trait-associated variants missed by single-reference SNP workflows [52]. Nanopore sequencing of 100 diverse tomato lines captured 238,490 structural variants, and combining quantitative genetics with genome editing showed how multiple structural variants that changed gene dosage and expression levels modified fruit flavour, size and production, and how epistasis among four structural variants allowed introduction of a harvesting trait [53]. Twenty barley assemblies catalogued presence/absence variants and revealed abundant large inversion polymorphisms, and whole-genome shotgun sequencing of 300 gene bank accessions was used to explore structural variants for quantitative genetic analysis [54]. In grapevine, one in seven Chardonnay genes is hemizygous based on structural variants, which accrued as recessive heterozygotes in clonal lineages despite purifying selection [55]. Nine wild North American grape genomes formed a super-pangenome capturing haplotype variation within and across species, and pangenome-wide association with it identified loci associated with salt tolerance [56]. Comparing haplotype-resolved pangenomes across populations could help clarify how structural variants contribute to within-species genome-size variation.

## 15.9 Common mistakes

- Treating genome size as a measure of complexity or gene number [10].
- Comparing C-values across species without separating polyploidy from repeat content [27].
- Running comparative analyses of genome size without phylogenetic correction [9].
- Assuming that a large genome is all junk, or all functional; the C-value enigma is about the causes and effects of non-coding DNA, not a claim about its function [2].

## 15.10 Open questions

### 15.10.1 How much of plant genome size variation is shaped by selection on cell size and development, and how much by mechanism alone?

Differences in amplification and deletion mechanisms could explain current plant genome-size variation without selection, though without excluding it [21]. Conversely, parallel altitudinal clines in maize and highland teosinte link smaller genomes to faster cell production and flowering time [25]. In diploid herbaceous plants, genome size matches geometrical scaling for cell size and S-phase duration but not total cell-cycle duration [37]. In a study across vascular plants, angiosperm genome downsizing restructured leaf mesophyll packing for CO₂ diffusion [38]. Separating neutral turnover from selection across clades could help clarify their relative contributions.

### 15.10.2 Why do some lineages lose DNA quickly and others slowly?

DNA loss is more than 40 times slower in Laupala crickets than in *Drosophila* [12]. Across five angiosperms, recombination and deletion mechanisms act with different relative efficiencies [11]. In birds and mammals over 100 million years, transposable element gains balanced large segmental deletions, with more dynamic turnover in compact bird and bat genomes [31]. Repeat turnover shifts above about 10 Gbp in seed plants [33]. In animals, methylation and small RNAs likely restrain transposon activity [32]. Comparing deletion pathways across lineages could help clarify these rate differences.

### 15.10.3 Does effective population size matter once phylogeny and mechanism are controlled?

Lynch and Conery proposed that reduced effective population size lets slightly harmful DNA insertions accumulate [8]. Yet Whitney and Garland found no significant association between Neu and genome size across that dataset after phylogenetic correction [9]. Conversely, 11 groundwater shifts in asellid isopods showed higher transcriptome-wide dN/dS and an average 25% genome size increase, without a polymorphism correlation [34]. Separately, energetic calculations found that a gene’s cost generally declines in larger cells [35]. Testing independent demographic shifts alongside repeat turnover could help settle this disagreement.

### 15.10.4 How much do repeats vary among clones of one grapevine cultivar?

The gap-free PN40024 assembly added 69 Mb over the first version and annotated 67% of the genome as repeats [29]. Comparisons of Chardonnay, Cabernet Sauvignon and wild progenitors showed that structural variants face strong purifying selection yet accrue as recessive heterozygotes in clonally propagated lineages [55]. A super-pangenome of nine wild North American grape genomes further captured haplotype variation within and across species [56]. Comparing long-read assemblies across somatic clones of individual cultivars could help clarify how rapidly repeats diverge during clonal propagation.

### 15.10.5 Is there one causal model for why some genomes are big and others small?

Gregory noted that the origins of eukaryotic genome size variation and its non-random distribution remain unclear [2]. Amplification and deletion differences could explain plant genome size variation without selection [21]. Birds and mammals fit an accordion balance between transposable element gains and large segmental deletions [31]. Seed plants above about 10 Gbp show shifting repeat turnover [33]. Across 161 animal species, genome size links to transposon dynamics balanced by deletion, methylation and small RNAs [32]. Lynch and Conery invoked effective population size [8]. Phylogenetically corrected reanalysis found no Neu link [9]. Conversely, subterranean isopods linked lower selection efficacy to repeat-driven expansion [34]. Phosphorus and nitrogen reallocation has been argued as a streamlining route in eukaryotes [36]. Blommaert noted neutrality versus selection may remain open [30]. Joint multi-clade tests could help clarify whether clade-specific models are needed.

### 15.10.6 Do transposable elements or polyploidy dominate genome-size change, by clade?

Both transposable element dynamics and whole-genome duplication alter genome size, yet their relative weights across clades remain unresolved. Without polyploidy, retrotransposon bursts doubled the genome of *Oryza australiensis* [19]. Retrotransposons likewise tripled genome size in *Gossypium* lineages [20]. Across five angiosperms, large genomes carry many retrotransposon families exceeding 10,000 copies [11]. In rice and *Arabidopsis*, unequal homologous and illegitimate recombination remove intact elements rapidly [21]. Conversely, whole-genome duplication changes genome size and makes polyploid genomes plastic in chromosome number, transposon activity and DNA loss [27]. Repeat turnover shifts above about 10 Gbp in seed plants [33]. Across 161 animal species, genome size links to transposon amplification or contraction [32]. In birds and mammals, transposable element gains balance large segmental deletions [31]. Partitioning polyploidy and repeat turnover across dated phylogenies could help clarify which force dominates in each clade.

### 15.10.7 Is genome size an adaptation through cell size and cell-cycle duration?

Plant cell-cycle and meiosis durations rise with DNA content; annuals carry less DNA than perennials [7]. Across 101 angiosperms, genome size tracks cell size positively and stomatal density negatively, weakly in trees and shrubs [13]. Large-genome species are rarer in extreme environments and have lower maximum photosynthetic rates [24]. Early Cretaceous downsizing enabled smaller cells, denser veins and stomata [23]. In a study across vascular plants, angiosperm genome downsizing restructured leaf mesophyll packing for CO₂ diffusion [38]. Maize and teosinte clines link smaller genomes to faster cell production [25]. In diploid herbaceous plants, cell-cycle duration departs from 1/3 scaling, and the relationship includes a genome-size-independent threshold reflecting G1/G2 phase duration [37]. Reallocation of phosphorus and nitrogen from DNA to RNA has been argued to lead to genome streamlining under sustained selection for rapid growth in nutritionally limited environments [36]. Experiments could help clarify adaptive causes.

## Figures

![Figure 15.1](../figures/ch15/published/bilinski2018_fig1.png)

**Figure 15.1.** Genome size and repeat content by altitude in *Zea* taxa. (A-D) Maize landraces from Mesoamerica (MA) or South America (SA). (E-H) Highland teosinte *Z. mays* ssp. *mexicana*. Only teosinte populations above 2000 m that do not show admixture are included. (A,E) total genome size, (B,F) total transposable element content, (C,G) 180 bp knob repeat content, (D,H) TR1 knob repeat content. Dashed lines represent the best fit linear regression. Reproduced unchanged from Bilinski P, Albert PS, Berg JJ, et al. (2018) Parallel altitudinal clines reveal trends in adaptive evolution of genome size in *Zea mays*. *PLoS Genetics* 14:e1007162, Figure 1. https://doi.org/10.1371/journal.pgen.1007162. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 15.2](../figures/ch15/fig15_2_genome_size_balance.png)

**Figure 15.2.** (a) Simulated haploid genome size over 10 million years for three lineages with the same 60 Mb of genes and single-copy DNA. Transposable element insertions arrive at random (on average 50 Mb per million years) and repeat DNA is removed by small deletions with a half-life of 1 million years (A) or 20 million years (B); lineage C is A with a burst of 600 Mb of new copies at 4 million years. (b) What the model shows. Made with [`scripts/ch15_c_value_figures.py`](../scripts/ch15_c_value_figures.py), seed 20261126.

![Figure 15.3](../figures/ch15/fig15_3_plant_genome_size_spectrum.png)

**Figure 15.3.** Published haploid genome sizes from compact to giant plant genomes, on a log scale. *Genlisea tuberosa* about 61 Mb [66]; *G. aurea* 63.6 Mb [67]; *Utricularia gibba* 82 Mb [22]; *Arabidopsis thaliana* about 125 Mb [68]; *Vitis vinifera* 475 Mb [28]; *Paris japonica* 148.89 Gb and *Tmesipteris oblanceolata* 160.45 Gb [63]. Values come from different papers and methods and are not one comparative dataset. Made with [`scripts/fig15_3_plant_genome_size_spectrum.py`](../scripts/fig15_3_plant_genome_size_spectrum.py).

![Figure 15.4](../figures/ch15/fig15_4_equilibrium_and_nucleotype.png)

**Figure 15.4.** (a) Schematic of Petrov’s mutational-equilibrium argument: total DNA gain from large insertions rises as the quarter power of genome size, and total DNA loss from small deletions rises linearly, so the two rates meet at an equilibrium size. Axes are arbitrary; the exponents follow [60]. (b) Schematic of the nucleotype path: genome size sets a lower bound on cell size, smaller genomes allow smaller guard cells and denser stomata and veins, and the upper limit of area-based photosynthesis can rise [13, 64]. Made with [`scripts/fig15_4_equilibrium_and_nucleotype.py`](../scripts/fig15_4_equilibrium_and_nucleotype.py).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 15.6](../figures/external/GAP_ch15_te_dynamics_genome_expansion_contraction_simulation.png)

**Figure 15.6.** PrinTE forward simulations of how transposable element insertions and deletions drive genome expansion and contraction (simulated data). Reproduced from Benson CW, Chen TH, Thomson SJ, Deng CH, Ou S (2026) PrinTE: a forward simulation framework for studying the role of transposable elements in genome expansion and contraction. *Nature Communications*, Fig. 3. https://doi.org/10.1038/s41467-026-78884-0. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

1. Mirsky AE, Ris H (1951) The desoxyribonucleic acid content of animal cells and its evolutionary significance. *Journal of General Physiology* 34:451-462. https://doi.org/10.1085/jgp.34.4.451
2. Gregory TR (2001) Coincidence, coevolution, or causation? DNA content, cell size, and the C-value enigma. *Biological Reviews of the Cambridge Philosophical Society* 76:65-101. https://doi.org/10.1017/S1464793100005595
3. Petrov DA (2001) Evolution of genome size: new approaches to an old problem. *Trends in Genetics* 17:23-28. https://doi.org/10.1016/S0168-9525(00)02157-0
4. Orgel LE, Crick FHC (1980) Selfish DNA: the ultimate parasite. *Nature* 284:604-607. https://doi.org/10.1038/284604a0
5. Doolittle WF, Sapienza C (1980) Selfish genes, the phenotype paradigm and genome evolution. *Nature* 284:601-603. https://doi.org/10.1038/284601a0
6. Cavalier-Smith T (1978) Nuclear volume control by nucleoskeletal DNA, selection for cell volume and cell growth rate, and the solution of the DNA C-value paradox. *Journal of Cell Science* 34:247-278. https://doi.org/10.1242/jcs.34.1.247
7. Bennett MD (1972) Nuclear DNA content and minimum generation time in herbaceous plants. *Proceedings of the Royal Society of London. Series B. Biological Sciences* 181:109-135. https://doi.org/10.1098/rspb.1972.0042
8. Lynch M, Conery JS (2003) The Origins of Genome Complexity. *Science* 302:1401-1404. https://doi.org/10.1126/science.1089370
9. Whitney KD, Garland T (2010) Did Genetic Drift Drive Increases in Genome Complexity? *PLoS Genetics* 6:e1001080. https://doi.org/10.1371/journal.pgen.1001080
10. Elliott TA, Gregory TR (2015) What’s in a genome? The C-value enigma and the evolution of eukaryotic genome content. *Philosophical Transactions of the Royal Society B: Biological Sciences* 370:20140331. https://doi.org/10.1098/rstb.2014.0331
11. Vitte C, Bennetzen JL (2006) Analysis of retrotransposon structural diversity uncovers properties and propensities in angiosperm genome evolution. *Proceedings of the National Academy of Sciences* 103:17638-17643. https://doi.org/10.1073/pnas.0605618103
12. Petrov DA, Sangster TA, Johnston JS, et al. (2000) Evidence for DNA Loss as a Determinant of Genome Size. *Science* 287:1060-1062. https://doi.org/10.1126/science.287.5455.1060
13. Beaulieu JM, Leitch IJ, Patel S, et al. (2008) Genome size is a strong predictor of cell size and stomatal density in angiosperms. *New Phytologist* 179:975-986. https://doi.org/10.1111/j.1469-8137.2008.02528.x
14. Pellicer J, Fay MF, Leitch IJ (2010) The largest eukaryotic genome of them all? *Botanical Journal of the Linnean Society* 164:10-15. https://doi.org/10.1111/j.1095-8339.2010.01072.x
15. Pellicer J, Hidalgo O, Dodsworth S, et al. (2018) Genome Size Diversity and Its Impact on the Evolution of Land Plants. *Genes* 9:88. https://doi.org/10.3390/genes9020088
16. Gregory TR, Nicol JA, Tamm H, et al. (2007) Eukaryotic genome size databases. *Nucleic Acids Research* 35:D332-D338. https://doi.org/10.1093/nar/gkl828
17. Pellicer J, Leitch IJ (2020) The Plant DNA C‐values database (release 7.1): an updated online repository of plant genome size data for comparative studies. *New Phytologist* 226:301-305. https://doi.org/10.1111/nph.16261
18. SanMiguel P, Tikhonov A, Jin YK, et al. (1996) Nested Retrotransposons in the Intergenic Regions of the Maize Genome. *Science* 274:765-768. https://doi.org/10.1126/science.274.5288.765
19. Piegu B, Guyot R, Picault N, et al. (2006) Doubling genome size without polyploidization: Dynamics of retrotransposition-driven genomic expansions in Oryza australiensis , a wild relative of rice. *Genome Research* 16:1262-1269. https://doi.org/10.1101/gr.5290206
20. Hawkins JS, Kim H, Nason JD, et al. (2006) Differential lineage-specific amplification of transposable elements is responsible for genome size variation in Gossypium. *Genome Research* 16:1252-1261. https://doi.org/10.1101/gr.5282906
21. Bennetzen JL, Ma J, Devos KM (2005) Mechanisms of Recent Genome Size Variation in Flowering Plants. *Annals of Botany* 95:127-132. https://doi.org/10.1093/aob/mci008
22. Ibarra-Laclette E, Lyons E, Hernández-Guzmán G, et al. (2013) Architecture and evolution of a minute plant genome. *Nature* 498:94-98. https://doi.org/10.1038/nature12132
23. Simonin KA, Roddy AB (2018) Genome downsizing, physiological novelty, and the global dominance of flowering plants. *PLOS Biology* 16:e2003706. https://doi.org/10.1371/journal.pbio.2003706
24. Knight CA, Molinari NA, Petrov DA (2005) The Large Genome Constraint Hypothesis: Evolution, Ecology and Phenotype. *Annals of Botany* 95:177-190. https://doi.org/10.1093/aob/mci011
25. Bilinski P, Albert PS, Berg JJ, et al. (2018) Parallel altitudinal clines reveal trends in adaptive evolution of genome size in Zea mays. *PLOS Genetics* 14:e1007162. https://doi.org/10.1371/journal.pgen.1007162
26. Díez CM, Gaut BS, Meca E, et al. (2013) Genome size variation in wild and cultivated maize along altitudinal gradients. *New Phytologist* 199:264-276. https://doi.org/10.1111/nph.12247
27. Leitch AR, Leitch IJ (2008) Genomic Plasticity and the Diversity of Polyploid Plants. *Science* 320:481-483. https://doi.org/10.1126/science.1153585
28. The French–Italian Public Consortium for Grapevine Genome Characterization (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
29. Shi X, Cao S, Wang X, et al. (2023) The complete reference genome for grapevine (Vitis vinifera L.) genetics and breeding. *Horticulture Research* 10:uhad061. https://doi.org/10.1093/hr/uhad061
[30] Blommaert J (2020) Genome size evolution: towards new model systems for old questions. *Proceedings of the Royal Society B: Biological Sciences* 287. https://doi.org/10.1098/rspb.2020.1441
[31] Kapusta A, Suh A, Feschotte C (2017) Dynamics of genome size evolution in birds and mammals. *Proceedings of the National Academy of Sciences* 114. https://doi.org/10.1073/pnas.1616702114
[32] Canapa A, Barucca M, Biscotti MA, et al. (2016) Transposons, Genome Size, and Evolutionary Insights in Animals. *Cytogenetic and Genome Research* 147:217-239. https://doi.org/10.1159/000444429
[33] Novák P, Guignard MS, Neumann P, et al. (2020) Repeat-sequence turnover shifts fundamentally in species with large genomes. *Nature Plants* 6:1325-1329. https://doi.org/10.1038/s41477-020-00785-x
[34] Lefébure T, Morvan C, Malard F, et al. (2017) Less effective selection leads to larger genomes. *Genome Research* 27:1016-1028. https://doi.org/10.1101/gr.212589.116
[35] Lynch M, Marinov GK (2015) The bioenergetic costs of a gene. *Proceedings of the National Academy of Sciences* 112:15690-15695. https://doi.org/10.1073/pnas.1514974112
[36] Hessen DO, Jeyasingh PD, Neiman M, et al. (2010) Genome streamlining and the elemental costs of growth. *Trends in Ecology & Evolution* 25:75-80. https://doi.org/10.1016/j.tree.2009.08.004
[37] Šímová I, Herben T (2012) Geometrical constraints in the scaling relationships between genome size, cell size and cell cycle length in herbaceous plants. *Proceedings of the Royal Society B: Biological Sciences* 279:867-875. https://doi.org/10.1098/rspb.2011.1284
[38] Théroux-Rancourt G, Roddy AB, Earles JM, et al. (2021) Maximum CO 2 diffusion inside leaves is limited by the scaling of cell size and genome size. *Proceedings of the Royal Society B: Biological Sciences* 288:20203145. https://doi.org/10.1098/rspb.2020.3145
[39] Nowoshilow S, Schloissnig S, Fei JF, et al. (2018) The axolotl genome and the evolution of key tissue formation regulators. *Nature* 554:50-55. https://doi.org/10.1038/nature25458
[40] Meyer A, Schloissnig S, Franchini P, et al. (2021) Giant lungfish genome elucidates the conquest of land by vertebrates. *Nature* 590:284-289. https://doi.org/10.1038/s41586-021-03198-8
[41] Nurk S, Koren S, Rhie A, et al. (2022) The complete sequence of a human genome. *Science* 376:44-53. https://doi.org/10.1126/science.abj6987
[42] Altemose N, Logsdon GA, Bzikadze AV, et al. (2022) Complete genomic and epigenetic maps of human centromeres. *Science* 376. https://doi.org/10.1126/science.abl4178
[43] Vollger MR, Guitart X, Dishuck PC, et al. (2022) Segmental duplications and their variation in a complete human genome. *Science* 376:eabj6965. https://doi.org/10.1126/science.abj6965
[44] Naish M, Alonge M, Wlodzimierz P, et al. (2021) The genetic and epigenetic landscape of the Arabidopsis centromeres. *Science* 374. https://doi.org/10.1126/science.abi7489
[45] Chen J, Wang Z, Tan K, et al. (2023) A complete telomere-to-telomere assembly of the maize genome. *Nature Genetics* 55:1221-1231. https://doi.org/10.1038/s41588-023-01419-6
[46] Liao WW, Asri M, Ebler J, et al. (2023) A draft human pangenome reference. *Nature* 617:312-324. https://doi.org/10.1038/s41586-023-05896-x
[47] Audano PA, Sulovari A, Graves-Lindsay TA, et al. (2019) Characterizing the Major Structural Variant Alleles of the Human Genome. *Cell* 176:663-675.e19. https://doi.org/10.1016/j.cell.2018.12.019
[48] Sherman RM, Salzberg SL (2020) Pan-genomics in the human genome era. *Nature Reviews Genetics* 21:243-254. https://doi.org/10.1038/s41576-020-0210-7
[49] Bayer PE, Golicz AA, Scheben A, et al. (2020) Plant pan-genomes are the new reference. *Nature Plants* 6:914-920. https://doi.org/10.1038/s41477-020-0733-0
[50] Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
[51] Liu Y, Du H, Li P, et al. (2020) Pan-Genome of Wild and Cultivated Soybeans. *Cell* 182:162-176.e13. https://doi.org/10.1016/j.cell.2020.05.023
[52] Qin P, Lu H, Du H, et al. (2021) Pan-genome analysis of 33 genetically diverse rice accessions reveals hidden genomic variations. *Cell* 184:3542-3558.e16. https://doi.org/10.1016/j.cell.2021.04.046
[53] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
[54] Jayakodi M, Padmarasu S, Haberer G, et al. (2020) The barley pan-genome reveals the hidden legacy of mutation breeding. *Nature* 588:284-289. https://doi.org/10.1038/s41586-020-2947-8
[55] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[56] Cochetel N, Minio A, Guarracino A, et al. (2023) A super-pangenome of the North American wild grape species. *Genome Biology* 24:290. https://doi.org/10.1186/s13059-023-03133-2
57. Thomas CA (1971) The genetic organization of chromosomes. *Annual Review of Genetics* 5:237-256. https://doi.org/10.1146/annurev.ge.05.120171.001321
58. Gregory TR (2005) The C-value enigma in plants and animals: a review of parallels and an appeal for partnership. *Annals of Botany* 95:133-146. https://doi.org/10.1093/aob/mci009
59. Cavalier-Smith T (2005) Economy, speed and size matter: evolutionary forces driving nuclear genome miniaturization and expansion. *Annals of Botany* 95:147-175. https://doi.org/10.1093/aob/mci010
60. Petrov DA (2002) Mutational equilibrium model of genome size evolution. *Theoretical Population Biology* 61:531-544. https://doi.org/10.1006/tpbi.2002.1605
61. Vu GTH, Schmutzer T, Bull F, et al. (2015) Comparative genome analysis reveals divergent genome size evolution in a carnivorous plant genus. *The Plant Genome* 8. https://doi.org/10.3835/plantgenome2015.04.0021
62. Vu GTH, Cao HX, Reiss B, et al. (2017) Deletion-bias in DNA double-strand break repair differentially contributes to plant genome shrinkage. *New Phytologist* 214:1712-1721. https://doi.org/10.1111/nph.14490
63. Fernández P, Amice R, Bruy D, et al. (2024) A 160 Gbp fork fern genome shatters size record for eukaryotes. *iScience* 27:109889. https://doi.org/10.1016/j.isci.2024.109889
64. Roddy AB, Théroux-Rancourt G, Abbo T, et al. (2020) The scaling of genome size and cell size limits maximum rates of photosynthesis with implications for ecological strategies. *International Journal of Plant Sciences* 181:75-87. https://doi.org/10.1086/706186
65. Greilhuber J, Borsch T, Müller K, et al. (2006) Smallest angiosperm genomes found in Lentibulariaceae, with chromosomes of bacterial size. *Plant Biology* 8:770-777. https://doi.org/10.1055/s-2006-924101
66. Fleischmann A, Michael TP, Rivadavia F, et al. (2014) Evolution of genome size and chromosome number in the carnivorous plant genus Genlisea (Lentibulariaceae), with a new estimate of the minimum genome size in angiosperms. *Annals of Botany* 114:1651-1663. https://doi.org/10.1093/aob/mcu189
67. Leushkin EV, Sutormin RA, Nabieva ER, et al. (2013) The miniature genome of a carnivorous plant Genlisea aurea contains a low number of genes and short non-coding sequences. *BMC Genomics* 14:476. https://doi.org/10.1186/1471-2164-14-476
68. The Arabidopsis Genome Initiative (2000) Analysis of the genome sequence of the flowering plant Arabidopsis thaliana. *Nature* 408:796-815. https://doi.org/10.1038/35048692
