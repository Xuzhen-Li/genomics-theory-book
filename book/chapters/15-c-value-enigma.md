# Chapter 15. The C-value enigma

**Status: Decoupling of genome size from gene number Verified; its causes Partly verified.** Haploid DNA content (the C-value) varies tens of thousands of times across eukaryotes, independent of organismal complexity or gene number. Among plants, recorded sizes span about 2,500-fold, from compact carnivorous genomes near 61 Mb to the 160.45 Gb genome of the fork fern *Tmesipteris oblanceolata* (Figure 15.3) [63, 66]. Genome sequences settled where the extra DNA sits: mostly transposable elements and other repeats, with polyploidy adding further shifts. Why some lineages retain far more of it remains open. Rate differences in transposon amplification and DNA removal are well documented. Selection acting through cell size and development time (the nucleotype) has solid correlational backing and some population-level support, whereas the role of small effective population size remains disputed.

Related notes in this repository: [c-value-junk-dna](../../theories/c-value-junk-dna/THEORY.md), [cavalier-smith-1978-nucleoskeletal-c-value](../../theories/cavalier-smith-1978-nucleoskeletal-c-value/THEORY.md), [lynch-conery-2003-genome-complexity](../../theories/lynch-conery-2003-genome-complexity/THEORY.md), [drift-barrier-hypothesis](../../theories/drift-barrier-hypothesis/THEORY.md), [selfish-dna](../../theories/selfish-dna/THEORY.md), [nearly-neutral-theory](../../theories/nearly-neutral-theory/THEORY.md).

## 15.1 Statement and history

### 15.1.1 Statement of the theory

Species of similar complexity, even close relatives, can differ many-fold in DNA content. Gregory attributes the term C-value paradox to Thomas (1971): DNA content stays constant within a species because it carries the genes, yet bears no relation to expected gene number [2, 57, 58]. Gregory preferred C-value enigma. Eukaryotic genome size spans more than 200,000-fold with no link to complexity, leaving the origins of this variation and its clearly non-random distribution unresolved [2]. Once most DNA is recognised as non-coding, the paradox largely dissolves. What stays behind is a set of concrete questions: where that DNA comes from, how it is gained and lost, and why its amount varies non-randomly across taxa [58]. Two families of explanation emerged [2]. Mutation-pressure theories treat most extra DNA as junk or selfish DNA spreading by its own replication [4, 5], setting genome size as a balance of gains and losses (Figure 15.2) [3]. Petrov’s mutational-equilibrium model makes this balance explicit: genome size settles where DNA loss from small deletions matches DNA gain from longer insertions, requiring no selection for an optimal size (Figure 15.4) [60]. Optimal-DNA theories build on the tight correlation of DNA content with cell and nuclear volume. In Cavalier-Smith’s skeletal-DNA hypothesis, nuclear DNA amount sets nuclear volume and thus cell volume, allowing selection on cell size to tune genome size [6, 59]. A third, non-adaptive proposal ties eukaryotic genome expansion to long-term drops in effective population size, which weaken selection against slightly harmful insertions [8]. Sequencing shows that extra DNA sits mainly in repeats, not in genes [10]. Whole-genome duplication introduces further shifts in DNA content [27].

### 15.1.2 History and key papers

Mirsky and Ris found that DNA per chromosome set stays constant across the cells of an organism and between egg and sperm. Across species, however, it varies out of proportion to gene number and tracks cell mass instead [1]. Reviewing chromosome organisation in 1971, Thomas coined the C-value paradox for this mismatch between constant DNA content and gene number [57]. Cavalier-Smith proposed non-coding roles for DNA, arguing that replication origins set cell volume and bulk DNA sets nuclear volume, so DNA content adjusts to cell size [6]. In 2005 he restated the skeletal-DNA theory: nuclear DNA content and its packing density jointly set nuclear volume, and the huge spread of genome sizes follows from the huge spread of cell volumes [59]. Bennett had already shown that plant cell-cycle and meiosis durations lengthen with DNA content, with annuals carrying less DNA than perennials [7]. Gregory judged the evidence to favour a nucleotypic view, where bulk DNA directly alters cell size and division rate and exposes genome size to selection [2]. In 2005 he reviewed parallel patterns in plants and animals and called for a joint effort on the enigma [58]. Petrov’s 2002 model cast genome size as a mutational equilibrium between small deletions and longer insertions [60]. Lynch and Conery offered a third, non-adaptive explanation: eukaryotic genome expansion follows passively from long-term declines in effective population size, under which selection struggles to purge slightly harmful DNA-adding mutations [8]. Whitney and Garland later reanalysed that dataset with phylogenetic correction and found no significant association between Neu and genome size [9]. Comparative genomics then opened direct studies of long-term gain and loss. In 2017, Kapusta, Suh and Feschotte analysed birds and mammals across the past 100 million years, reporting support for an ‘accordion’ model in which large segmental deletions offset transposable element gains [31]. In 2020, Blommaert reviewed the debate, judging neutrality versus selection still open and urging work that pairs modern sequencing with experimental evolution [30].

## 15.2 What the theory predicts

### 15.2.1 No relation with gene number

Genome size should vary far more than gene number. The gap should consist of repeat DNA [10].

### 15.2.2 Repeat dynamics

Large genomes should hold many high-copy transposon families and recent bursts, small genomes few. DNA removal by small deletions and recombination should vary across lineages [11, 12]. Under Petrov’s equilibrium model, a lower deletion rate per nucleotide leaves a larger genome, and long-term size differences among animals should follow deletion-rate differences [60]. In plants, deletion-biased double-strand-break repair is predicted to shrink genomes whenever insertions lag behind [61, 62]. Under simple repeat accumulation, the largest seed-plant genomes might be expected to be almost entirely repetitive [33]. For birds and mammals, the accordion model pairs transposable element gains with offsetting large segmental deletions [31].

![Figure 15.5](../figures/ch15/fig15_5_genome_size_gain_loss_balance_repeats.png)

**Figure 15.5. Genome size as a dynamic balance between DNA gain and DNA loss.** (a) Genome size is the net balance of processes that add DNA and processes that remove it. Gains include LTR retrotransposon bursts (copy-and-paste insertions), whole-genome and segmental duplications, and tandem repeat expansion. Losses include unequal homologous recombination, which leaves solo-LTRs, illegitimate recombination and small deletions, and purifying selection against excess DNA, which is strongest at high effective population size (Ne) [11, 12, 31]. (b) Contrasting outcomes. A compact genome such as Arabidopsis thaliana (about 135 Mb) has densely packed coding genes, little intergenic space and low transposable element content, kept low by a high deletion rate or strong purging. An expanded repeat-rich genome, such as those of maize, conifers or salamanders (more than 2–20 Gb), has a similar number of coding genes spread across large intergenic regions and is dominated by nested retrotransposon blocks and tandem repeats. Large genomes therefore hold vastly more repeats rather than more genes, which is the repeat-based answer to the C-value enigma [11, 12, 33]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [11, 12, 31, 33].

### 15.2.3 Nucleotype

Genome size should track cell size, cell-cycle duration and dependent traits such as stomatal size, stomatal density and minimum generation time [7, 13]. A cell must fit its genome. Genome size thus sets a floor on cell size, so smaller genomes should permit smaller guard cells, denser stomata and veins, and a higher ceiling on area-based photosynthesis (Figure 15.4) [64]. In diploid herbaceous plants, geometrical scaling constraints predict an isometric genome size–cell volume relation: a 1/3 exponent for cell diameter and membrane-transport-limited division processes, and no relation for metabolism-limited processes [37].

### 15.2.4 Population size

If drift drives expansion, lineages with smaller effective population sizes should carry larger genomes after phylogenetic correction [8, 9]. Lower selection efficacy should weaken purifying selection against repeats. Subterranean asellid isopods provided a test of this prediction [34].

## 15.3 Evidence for

### 15.3.1 The range

Comparisons across more than 500 species show eukaryotic genome size varying over 60,000-fold, beyond what gene number can explain [10]. A later survey of nearly 20,000 eukaryotic genomes puts the span above 61,000-fold [63]. In plants, Pellicer, Fay and Leitch measured *Paris japonica* at 1C = 152.23 pg, pushing the angiosperm range to roughly 2,400-fold [14, 15]. Fernández and colleagues list that angiosperm record as 148.89 Gb/1C and report an even larger eukaryotic genome in the fork fern *Tmesipteris oblanceolata* at 160.45 ± 0.81 Gb/1C. That is about 7% larger than *P. japonica* and roughly 1,190 times a 135 Mb *Arabidopsis thaliana* genome (Figure 15.3) [63]. As they note, this brings the recorded range above 61,000-fold in eukaryotes and near 2,500-fold in plants [63]. The Plant DNA C-values database and its animal and fungal counterparts hold entries for more than 10,000 species [16, 17]. Vertebrate assemblies now reach extreme sizes too. They include the 32-gigabase-pair Mexican axolotl (*Ambystoma mexicanum*) [39] and the chromosome-quality genome of the Australian lungfish (*Neoceratodus forsteri*), the largest known animal genome at about 14× the human genome [40].

### 15.3.2 Repeats make the difference

In maize, nested retrotransposons make up over 60% of the *Adh1* region and at least half of nuclear DNA [18]. *Oryza australiensis* doubled its genome without polyploidy by adding more than 90,000 retrotransposon copies over the past 3 million years [19]. Cotton (*Gossypium*) genomes span 880 to 2,460 Mb and are 40–65% transposable elements; one gypsy-like retrotransposon family, Gorge3, accounts for much of that shift, and LTR retrotransposons tripled genome size in the 5–10 million years since the genus arose [20]. Giant genomes depart from this simple curve. A uniform bioinformatic comparison of 101 seed-plant species spanning 0.06–148.9 Gbp revealed a shift in repeat-sequence turnover above about 10 Gbp, leaving the largest genomes only about 55% repetitive [33].

### 15.3.3 DNA loss balances gain

Laupala crickets carry genomes 11 times larger than *Drosophila* and lose DNA more than 40 times more slowly [12]. Petrov found that animal genome size scales as the negative 1.3 power of the deletion rate per nucleotide, taking that slope as evidence that size stays near mutational equilibrium [60]. In rice and *Arabidopsis*, unequal homologous and illegitimate recombination clear retrotransposons rapidly. Most intact elements in plants are under 3 million years old [21]. Across five angiosperms, the same mechanisms operate at differing relative efficiencies, while larger genomes accumulate many families exceeding 10,000 copies [11]. In *Arabidopsis thaliana*, double-strand-break repair produces a net DNA loss, mainly via single-strand annealing and non-homologous end-joining; barley shows only a very weak net loss [62]. Over the past 100 million years in birds and mammals, large segmental deletions offset transposable element gains, and birds and bats maintain more compact genomes than flightless relatives alongside faster DNA turnover [31].

### 15.3.4 Small genomes have little intergenic DNA

Despite at least three whole-genome duplications, the bladderwort *Utricularia gibba* packs a typical plant gene set into 82 Mb with almost no intergenic DNA [22]. In the related carnivorous genus *Genlisea*, Greilhuber and colleagues recorded 1C values of 63 Mb in *G. margaretae* and 64 Mb in *G. aurea*, then the smallest known angiosperm genomes [65]. Fleischmann and colleagues later set the minimum in *G. tuberosa* near 61 Mb, with some *G. aurea* strains close to 64 Mb, while other *Genlisea* genomes reach about 1,700 Mb [66]. A draft assembly of *G. aurea* covered 43.4 Mb of a 63.6 Mb genome, yielding fewer genes and shorter non-coding regions than in *Mimulus guttatus* [67]. Comparing *G. nigrocaulis* (86 Mb) with *G. hispidula* (1,550 Mb), Vu and colleagues attributed the small genome to shrinkage from a 400–800 Mb ancestor via retroelement silencing and deletion-biased double-strand-break repair, and the large genome to whole-genome duplication and retrotransposition [61]. The sequenced *Arabidopsis thaliana* genome measures about 125 Mb [68]. Taken together, *Utricularia*, the tiniest *Genlisea* species and *Arabidopsis* show that a plant gene set fits inside a small genome (Figure 15.3) [22, 66, 68].

### 15.3.5 Nucleotype effects

Across 101 angiosperms, genome size correlates positively with guard-cell length and epidermal cell area, and negatively with stomatal density [13]. Early Cretaceous rapid genome downsizing occurred only in flowering plants, allowing smaller cells and denser leaf veins and stomata [23]. Large-genome plant genera hold fewer species; large-genome species are scarcer in extreme habitats and reach lower maximum photosynthetic rates [24]. Across 11 published datasets on diploid herbaceous plants, genome size scaled with cell size and S-phase duration as geometry predicts [37]. Across vascular plants, angiosperm genome downsizing restructured leaf mesophyll cell packing and sustained carbon dioxide (CO₂) diffusion [38]. Roddy and colleagues found that genome size tightly predicts meristematic cell volume (R² = 0.98) and more loosely predicts final guard-cell volume in terrestrial vascular plants (R² = 0.48). Across 210 vascular species, the upper 90th quantile of area-based photosynthetic rate declined with genome size at a slope of −0.18 ± 0.03. Angiosperms alone showed almost the same slope [64].

### 15.3.6 Selection within a species

In both Mesoamerica and South America, maize landraces and highland teosinte show parallel altitudinal declines in genome size and repeat content. Population structure alone cannot explain these clines. Genome size also correlates negatively with cell-production rate, which affects flowering time (Figure 15.1) [25, 26].

## 15.4 Evidence against, and difficulties

### 15.4.1 Correlation is not cause

Most nucleotype support is comparative. Genome size tracks cell size only weakly within trees and shrubs [13], and weakly in a teosinte experiment where the effect on cell production stood out more clearly [25]. In diploid herbaceous plants, overall cell-cycle duration missed the 1/3 geometrical scaling prediction: S-phase duration follows the predicted 1/3 exponent, but total duration also includes a genome-size-independent threshold reflecting G1 and G2 phase length [37].

### 15.4.2 Population size

Lynch and Conery reported that Neu accounted for 66% of genome-size variation across about 30 taxa from bacteria to vertebrates [8, 9]. Phylogenetic correction changed that picture. Reanalysing the same dataset, Whitney and Garland found no significant association of Neu (effective population size times mutation rate) with genome size, gene number, intron size or number, transposon number, transposon fraction or other genomic traits, with P = 0.137 for the phylogenetically corrected genome-size regression [9]. They concluded that the available dataset did not support a mechanistic link between Ne and those genomic attributes [9]. A different pattern appeared across 11 groundwater transitions in asellid isopods: higher dN/dS (non-synonymous to synonymous substitution ratio) and a 25% average genome-size increase, though with no polymorphism correlation [34]. Across bacteria and eukaryotes, a gene’s energetic burden generally drops in larger cells [35].

### 15.4.3 Selection may not be needed

Differing activity in amplification and deletion mechanisms could explain current plant genome-size variation without selection. That still does not rule selection out [21].

### 15.4.4 Polyploidy confounds

Whole-genome duplication shifts genome size. Polyploid genomes remain plastic in chromosome number, transposon activity and DNA loss, so C-value comparisons must separate ploidy from repeat content [27]. *Genlisea* exhibits both trajectories inside one genus: *G. hispidula* became allotetraploid and expanded to 1,550 Mb, while *G. nigrocaulis* shrank to 86 Mb, and Fleischmann and colleagues found ploidy and genome size only loosely coupled across the genus [61, 66]. Subsequent diploidization can strip DNA back out, so a high C-value need not reflect the initial doubling alone [27].

## 15.5 Status and reasoning

### 15.5.1 Status label and its reasons

**Decoupling from gene number: verified. Causes: partly verified.** Sequencing and large databases document the range of genome size, its independence from gene number and its grounding in repeats and polyploidy [10, 17, 18, 20]. Direct evidence shows transposon gain balanced by DNA loss [11, 12, 19]. Nucleotype selection has broad correlational backing plus a few population-level cases [13, 23, 25]. Once phylogeny is controlled, the effective-population-size explanation loses support [9].

### 15.5.2 What would change the verdict

Two findings would break the Verified rating: close relatives with large genome-size gaps unrelated to repeats or ploidy, or a strong positive relation between gene number and genome size across eukaryotes. Reconciling conflicting findings could move the causes past Partly verified. Whitney and Garland found no phylogenetically corrected link between Neu and genome size across Lynch and Conery’s species [9]. Yet 11 groundwater shifts in asellid isopods paired weaker selection efficacy with a 25% average genome-size increase [34]. Seed-plant repeat turnover shifts above about 10 Gbp [33]. A vascular-plant study ties angiosperm genome downsizing to leaf CO₂ diffusion [38]. Others argue that shifting phosphorus (and eventually nitrogen) from DNA to RNA under sustained selection for fast growth in nutrient-poor habitats streamlines eukaryotic genomes [36]. Blommaert urged pairing sequencing with experimental evolution [30].

## 15.6 Plants, crops and grapevine

### 15.6.1 Plants as the best test

Plant genome sizes span about 2,500-fold. They run from compact Lentibulariaceae genomes near 61 Mb to *Tmesipteris oblanceolata* at 160.45 Gb, tying genome size to stomata, cell size, generation time and ecology (Figure 15.3) [7, 13, 24, 63, 66].

### 15.6.2 Maize

Maize is a classic large, repeat-rich genome [18]. Landraces carry smaller genomes than teosintes, and maize genome size drops with altitude [26]. Bilinski and colleagues link this cline to selection on flowering time via cell-division rate (Figure 15.1) [25]. Assemblies of 26 diverse maize lines uncovered wide variation across the total gene set [50]. A complete 2,178.6 Mb Mo17 assembly resolved all ten centromeres and a 26.8 Mb nucleolar organiser region [45].

### 15.6.3 Rice and cotton

Retrotransposon bursts drive rapid genome expansion. They doubled the genome of *O. australiensis* [19] and tripled genome size in *Gossypium* lineages [20]. In cultivated rice (*Oryza sativa*), a pan-genome of 33 diverse accessions uncovered 171,072 structural variations and 25,549 gene copy number variations [52].

### 15.6.4 Grapevine

The grapevine reference, derived from the Pinot Noir line PN40024, revealed an ancestral hexaploidization shared across major flowering-plant lineages [28]. That first assembly spans 487 Mb, near an earlier 475 Mb estimate, with no recent whole-genome duplication reported; three methods placed repetitive or transposable-element DNA at 41.4% of the genome [28]. The gap-free PN40024 assembly adds 69 Mb over version one, with 67% annotated as repeats [29]. Grapevine sits in the middle of the plant range. It exceeds *Arabidopsis* and *Utricularia*, falls well short of maize, and still carries a large repeat fraction [28, 29]. In Chardonnay, Cabernet Sauvignon and wild progenitors, structural variants face strong purifying selection yet accumulate as recessive heterozygotes in clonal cultivars [55]. A super-pangenome built from nine wild North American grape genomes captured haplotype diversity within and across species [56]. Because clonal propagation copies any new transposon insertion or deletion into every cutting, somatic repeat differences can separate clones of one cultivar; detecting them requires long-read assemblies from several clones.

## 15.7 How to test it with public data

### 15.7.1 Data

Public testing draws on three main sources. They are the Plant DNA C-values database [17] plus animal and fungal databases [16], repeat-annotated genome assemblies, and population flow cytometry alongside low-coverage sequencing [25].

### 15.7.2 Tools

Repeat content is estimated with RepeatMasker, EDTA or RepeatExplorer, and LTR insertion ages come from divergence between the two long terminal repeats [21]. Cross-species tests need phylogenetic correction. Phylogenetic generalised least squares is a standard option [9].

### 15.7.3 Analysis

(1) Partition genome size into genes, repeat families and other DNA across related species [20]. (2) Date LTR insertions and estimate deletion rates [11, 21]. (3) Test genome size against cell size or environment within a species while controlling for population structure [25]. Three scripts generate the chapter’s figures. [`scripts/ch15_c_value_figures.py`](../scripts/ch15_c_value_figures.py) simulates genome size under insertion and deletion (Figure 15.2); [`scripts/fig15_3_plant_genome_size_spectrum.py`](../scripts/fig15_3_plant_genome_size_spectrum.py) plots published 1C values from compact to giant plant genomes (Figure 15.3); [`scripts/fig15_4_equilibrium_and_nucleotype.py`](../scripts/fig15_4_equilibrium_and_nucleotype.py) draws the mutational-equilibrium and nucleotype schematics (Figure 15.4).

### 15.7.4 What would break the theory

Two outcomes would refute the descriptive claim. One is large genome-size differences among close relatives that neither repeats nor ploidy explain; the other is a strong positive relation between gene number and genome size across eukaryotes.

## 15.8 Recent discoveries, 2015–2026

### 15.8.1 Complete assemblies resolve previously missing repeats

The Telomere-to-Telomere Consortium released T2T-CHM13, a complete 3.055 billion–base pair human sequence finishing the remaining 8% left unresolved since 2000. Every chromosome except Y is gapless. The assembly added nearly 200 million base pairs (1956 gene predictions, 99 predicted to be protein coding) and closed centromeric satellites, recent segmental duplications and five acrocentric short arms [41]. T2T-CHM13 maps showed that pericentromeric and centromeric repeats account for 6.2% of the human genome (189.9 megabases), exposing multimegabase rearrangements, layered repeat expansions tied to centromere position and high variation at the chromosome X centromere [42]. Segmental duplications made up nearly one-third of the added sequence, lifting the human share from 5.4% to 7.0% (218 million base pairs), and 91% of the newly resolved 68.3 Mbp better represented copy number variation across 268 human genomes [43]. Ultra-long reads also resolved all five *Arabidopsis* centromeres, showing sequence homogenisation, retrotransposon disruption and repressive DNA methylation [44]. In maize line Mo17, a 2,178.6 Mb single-contig-per-chromosome assembly resolved TAG repeat arrays up to 235 kb, a 26.8 Mb nucleolar organiser region holding 2,974 45S rDNA copies and transposon insertions, plus all ten centromeres [45].

Giant genomes have begun yielding to long-read assemblies too. Long reads and optical mapping assembled the 32-gigabase-pair Mexican axolotl (*Ambystoma mexicanum*) genome; intron and intergenic expansion stems mainly from long terminal repeat retroelements, though intron size in developmental genes shows signs of constraint [39]. A chromosome-quality Australian lungfish (*Neoceratodus forsteri*) assembly, roughly 14× the human genome, owes most of its bulk to vast intergenic regions and introns that are about 90% repetitive (chiefly long interspersed nuclear elements), with active transposable elements expanding differently from salamanders [40]. Consistent analysis of 101 seed-plant species spanning 0.06–148.9 Gbp showed a fundamental shift in repeat turnover above about 10 Gbp, leaving the largest genomes only about 55% repetitive [33]. In 2024, flow cytometry placed *Tmesipteris oblanceolata* at 160.45 Gb/1C, surpassing the angiosperm record of *Paris japonica* [63].

### 15.8.2 Pangenomes reveal structural variation within species

Single reference genomes fall short for many applications. Reviews spanning bacteria to humans trace the rise of pan-genomes to this gap [48], and plant reviews note that single references miss intraspecific diversity, with variable gene sets frequently enriched for biotic and abiotic stress annotations [49]. Long-read sequencing of 15 human genomes resolved 99,604 insertions, deletions and inversions [47]. Building on 47 phased diploid assemblies, the Human Pangenome Reference Consortium added 119 million base pairs of euchromatic polymorphic sequence and 1,115 gene duplications over GRCh38, cutting short-read small-variant errors by 34% and raising structural variants per haplotype by 104% [46].

Crop pangenomes show comparable hidden variation. Twenty-six maize lines showed wide gene-set variation outside the core genome and aided trait mapping [50]. A soybean pan-genome built from 26 assemblies plus three earlier genomes enabled genotyping across 2,898 accessions [51]. A 33-accession rice pan-genome uncovered 171,072 structural variations and 25,549 gene copy number variations, picking up trait-associated variants missed by single-reference SNP workflows [52]. Nanopore sequencing of 100 diverse tomato lines captured 238,490 structural variants. Pairing quantitative genetics with genome editing showed how multiple dosage- and expression-altering structural variants shaped fruit flavour, size and production, while epistasis among four structural variants enabled introduction of a harvesting trait [53]. Twenty barley assemblies catalogued presence/absence variants and abundant large inversion polymorphisms, while whole-genome shotgun sequencing of 300 gene bank accessions explored structural variants for quantitative genetic analysis [54]. In grapevine, structural variants leave one in seven Chardonnay genes hemizygous; despite purifying selection, those variants accumulate as recessive heterozygotes in clonal lineages [55]. Nine wild North American grape genomes formed a super-pangenome capturing within- and across-species haplotype diversity, enabling pangenome-wide association that pinpointed loci linked to salt tolerance [56].

## 15.9 Common mistakes

- Treating genome size as a measure of complexity or gene number [10].
- Comparing C-values across species without separating polyploidy from repeat content [27].
- Running comparative analyses of genome size without phylogenetic correction [9].
- Assuming a large genome is either all junk or all functional. The C-value enigma asks about the causes and effects of non-coding DNA, without declaring its function [2].

## 15.10 Open questions

### 15.10.1 How much of plant genome size variation is shaped by selection on cell size and development, and how much by mechanism alone?

Differences in amplification and deletion mechanisms could explain current plant genome-size variation without selection. Still, those differences do not exclude selection [21]. Parallel altitudinal clines in maize and highland teosinte point the other way, tying smaller genomes to faster cell production and flowering time [25]. In diploid herbaceous plants, genome size fits geometrical scaling for cell size and S-phase duration, yet misses total cell-cycle duration [37]. Across vascular plants, angiosperm genome downsizing also restructured leaf mesophyll packing for CO₂ diffusion [38].

### 15.10.2 Why do some lineages lose DNA quickly and others slowly?

DNA loss rates diverge steeply across clades. Laupala crickets lose DNA more than 40 times more slowly than *Drosophila* [12]. Across five angiosperms, recombination and deletion mechanisms run at different relative efficiencies [11]. Over 100 million years in birds and mammals, transposable element gains balanced large segmental deletions, with faster turnover in compact bird and bat genomes [31]. Repeat turnover shifts above about 10 Gbp in seed plants [33]. In animals, methylation and small RNAs likely restrain transposon activity [32].

### 15.10.3 Does effective population size matter once phylogeny and mechanism are controlled?

Lynch and Conery proposed that smaller effective population sizes let slightly harmful DNA insertions accumulate [8]. Phylogenetic correction did not bear this out. In that same dataset, Whitney and Garland found no significant association between Neu and genome size [9]. In asellid isopods, 11 groundwater transitions show a contrasting pattern: higher transcriptome-wide dN/dS and an average 25% genome-size increase, though no correlation with polymorphism [34]. Energetic calculations also find that a gene’s cost generally falls in larger cells [35].

### 15.10.4 How much do repeats vary among clones of one grapevine cultivar?

Repeats make up most of the grapevine genome. The gap-free PN40024 assembly added 69 Mb over version one and annotated 67% of the genome as repeats [29]. Comparisons of Chardonnay, Cabernet Sauvignon and wild progenitors showed that structural variants face strong purifying selection yet accumulate as recessive heterozygotes in clonally propagated lineages [55]. A super-pangenome of nine wild North American grape genomes further captured haplotype variation within and across species [56].

### 15.10.5 Is there one causal model for why some genomes are big and others small?

Gregory noted that the origins of eukaryotic genome-size variation and its non-random distribution remain unclear [2]. Each proposed mechanism explains only part of the spread. Amplification and deletion differences could account for plant genome-size variation without selection [21]. Birds and mammals fit an accordion balance between transposable element gains and large segmental deletions [31]. Seed plants above about 10 Gbp undergo shifting repeat turnover [33]. Across 161 animal species, genome size tracks transposon dynamics balanced by deletion, methylation and small RNAs [32]. Population-size evidence pulls in opposite directions: Lynch and Conery invoked effective population size [8], phylogenetically corrected reanalysis found no Neu link [9], yet subterranean isopods paired weaker selection efficacy with repeat-driven expansion [34]. Phosphorus and nitrogen reallocation has also been proposed as a streamlining route in eukaryotes [36]. Blommaert noted that neutrality versus selection may remain open [30].

### 15.10.6 Do transposable elements or polyploidy dominate genome-size change, by clade?

Both transposable element dynamics and whole-genome duplication alter genome size, yet their relative weights across clades remain unsettled. Without polyploidy, retrotransposon bursts doubled the genome of *Oryza australiensis* [19] and tripled genome size in *Gossypium* lineages [20]. Across five angiosperms, large genomes carry many retrotransposon families exceeding 10,000 copies [11]. In rice and *Arabidopsis*, unequal homologous and illegitimate recombination clear intact elements rapidly [21]. Polyploidy acts alongside repeat turnover. Whole-genome duplication shifts genome size and makes polyploid genomes plastic in chromosome number, transposon activity and DNA loss [27]. Repeat turnover shifts above about 10 Gbp in seed plants [33]. Across 161 animal species, genome size tracks transposon amplification or contraction [32], while in birds and mammals transposable element gains balance large segmental deletions [31].

### 15.10.7 Is genome size an adaptation through cell size and cell-cycle duration?

Plant cell-cycle and meiosis durations rise with DNA content; annuals carry less DNA than perennials [7]. Across 101 angiosperms, genome size tracks cell size positively and stomatal density negatively, though weakly in trees and shrubs [13]. Large-genome species appear less often in extreme environments and reach lower maximum photosynthetic rates [24]. Early Cretaceous downsizing allowed smaller cells and denser veins and stomata [23]. Across vascular plants, angiosperm genome downsizing restructured leaf mesophyll packing for CO₂ diffusion [38], while maize and teosinte clines tie smaller genomes to faster cell production [25]. Scaling predictions do not hold everywhere. In diploid herbaceous plants, cell-cycle duration departs from 1/3 scaling because of a genome-size-independent threshold reflecting G1/G2 phase duration [37]. Shifting phosphorus and nitrogen from DNA to RNA has also been proposed to drive genome streamlining under sustained selection for rapid growth in nutritionally limited environments [36].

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
