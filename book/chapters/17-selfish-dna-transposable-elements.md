# Chapter 17. Selfish DNA and transposable elements

**Status: Spread of transposable elements as selfish DNA Verified; a regular adaptive role for them Partly verified.** Transposable elements occur in almost all eukaryotes, spread by copying themselves within and between genomes, and are mostly harmful near genes. Hosts silence them, and selection removes many insertions. Population genomics in plants and animals now measures this directly. Copy number can settle where transposition balances excision, deleterious insertions and ectopic recombination. Bursts of LTR retrotransposons enlarge genomes, while solo-LTR formation and illegitimate recombination strip DNA out. Some insertions become useful alleles or regulatory elements, and transposition can respond to stress. A later useful effect, however, does not show that most elements persist because they help the host.

Related notes in this repository: [selfish-dna](../../theories/selfish-dna/THEORY.md), [genome-shock](../../theories/genome-shock/THEORY.md), [c-value-junk-dna](../../theories/c-value-junk-dna/THEORY.md), [lynch-conery-2003-genome-complexity](../../theories/lynch-conery-2003-genome-complexity/THEORY.md), [mutation-selection-balance](../../theories/mutation-selection-balance/THEORY.md), [mcclintock-te](../../theories/mcclintock-te/THEORY.md).

## 17.1 Statement and history

### 17.1.1 Statement of the theory

In 1980 two papers in *Nature* set out the selfish DNA view. Doolittle and Sapienza argued that within-genome selection produces DNA with no phenotypic expression whose sole “function” is genomic survival, and placed transposable elements and middle-repetitive sequences in that class [3]. They viewed the phenotype paradigm (explaining sequences by their benefit to the organism) as a poor default for DNA able to replicate inside the genome [3]. Orgel and Crick framed such sequences as natural selection among preferred replicators inside the genome, calling any DNA that spreads without raising organismal fitness a genomic parasite [4]. Both papers appeared together and made the same claim: presence alone never proves usefulness to the organism [3, 4].

Hickey then used a population genetic model to show that selfish sequences need not be neutral to the host. They can inflict heavy fitness costs and still spread, because sex carries them into new genomes [5]. Charlesworth and Charlesworth modelled family copy number under transposition, excision, selection on copy number and drift. Stable equilibrium required either regulated transposition or fitness falling ever faster as copies accumulate [6]. Reviewing *Drosophila* transposable elements, Charlesworth and Langley concluded that transposition maintains families while one or more opposing forces restrain them [79]. In the synergistic-cost approximation used later in this chapter, mean copy number settles near n* = (u − v − a) / b when u > v + a. Otherwise it drops to zero. Here u is the transposition rate, v the excision rate, a a linear cost per copy, and b an extra cost rising with copy number (Figure 17.3) [6, 79]. Ectopic recombination between elements at different sites can generate that rising cost, since unequal exchange creates deleterious rearrangements more often as copy number climbs [80, 81].

Transposable elements are mobile genetic parasites capable of exponential self-propagation inside a genome. Classic theory identified two potentially escalating checks on that spread: regulated transposition and purifying selection [41]. Small RNAs enter the picture too. A 2020 review traced emergent links between transcriptional control by small RNAs and the role of insertions in structural mutation and host-gene regulation [41]. Earlier work on repetitive DNA cast the same balance as a general eukaryotic problem, with transposition, deletion, selection and drift jointly setting repetitive DNA load [82].

### 17.1.2 History and key papers

McClintock documented mutable loci in maize that arose at high frequency in her cultures, affected many characters and produced variegated expression; she argued that the same mechanism underlies variegation across all organisms [1]. In 1984 she examined how a genome may react to conditions for which it is unprepared [2]. Today transposable elements sit in a hierarchy built on transposition mechanism, sequence similarity and structure [7]. They form the largest component of many plant genomes, including at least half of maize [8], and bursts can double genome size without polyploidy [9]. The B73 maize genome spans 2.3 gigabases. Nearly 85% consists of transposable elements, with LTR retrotransposons exceeding 75% [97, 115]. Werren surveyed selfish genetic elements more broadly as sources of genetic conflict, new genes, regulation and new species [10].

Population tests of containment followed the models. Montgomery, Charlesworth and Langley counted three copia-like families on chromosomes from a natural *D. melanogaster* population. Simple selection against insertional mutations failed to explain their chromosomal distribution, so the authors proposed that recombination between elements at different sites helps stabilise copy number [80]. Langley, Montgomery, Hudson, Kaplan and Charlesworth then modelled asymmetric pairing and unequal exchange, comparing predicted *roo*/B104 distributions with observed counts across regions of differing exchange [81]. Brookfield later cast mobile elements as ecological agents inside the genome competing for insertion sites and host control [83].

Through diverse invasion strategies, transposable elements occupy a large fraction of nearly all eukaryotic genomes. A 2020 review noted that host genetic and environmental factors adjust element activity, diversification and fate, producing sharp variation across eukaryotes [42]. Evading host control is only part of the story. A 2019 review argued that some elements also evolved commensal or mutualistic strategies that lower propagation costs and open paths to co-option [43].

## 17.2 What the theory predicts

### 17.2.1 Sex helps elements spread

Sex lets harmful elements spread. Even when they lower fitness, elements should expand in sexual populations yet remain scarce or absent in old asexual lineages (Figure 17.2) [5, 11].

![Figure 17.6](../figures/ch17/fig17_6_te_classes_structure_spread_by_sex.png)

**Figure 17.6. Major transposable element classes and why sex enables selfish spread.** (a) Structures of the major TE classes. Class I retrotransposons move by copy-and-paste through an RNA intermediate. LTR retrotransposons carry *gag* and *pol*, which encodes reverse transcriptase and integrase, between long terminal repeats (LTRs) and target site duplications (TSDs). Autonomous LINEs have a 5′ UTR, ORF1, ORF2 encoding endonuclease and reverse transcriptase, and a poly(A) tail. Non-autonomous SINEs have an internal Pol III promoter and a poly(A) tail, and borrow the LINE ORF2 machinery for transposition. Class II DNA transposons move by cut-and-paste and carry a transposase gene between terminal inverted repeats (TIRs) and TSDs. (b) In a sexual population, outcrossing and recombination let a selfish TE copy onto chromosomes of uninfected hosts each generation, so it can spread through the gene pool despite the fitness cost to the host. In an old asexual or clonal lineage, inheritance is vertical only and there is no transfer between lineages, so harmful TEs stay trapped in infected lineages, which accumulate TE insertions, lose fitness and are removed by lineage selection [5, 11]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [5, 11].

### 17.2.2 Most insertions are harmful

Insertions should stay rare in natural populations. They should also sit near genes less often than insertion-site patterns alone predict [6, 12].

### 17.2.3 Hosts fight back

Hosts should evolve silencing systems, and those systems should carry costs [13, 14]. In animal gonadal cells, PIWI-interacting RNAs and PIWI proteins silence elements both post-transcriptionally and transcriptionally [44]. Silencing brings collateral risk. Repressive epigenetic marks curb selfish replication, yet their inadvertent spread into neighbouring genes can jeopardise host fitness [45].

![Figure 17.5](../figures/ch17/fig17_5_te_silencing_pirna_rdna.png)

**Figure 17.5. Host silencing of transposable elements: animal piRNAs and plant RdDM.** (a) In the animal germline, antisense piRNAs from piRNA clusters load onto Aubergine/PIWI and guide cleavage of sense TE mRNA, a form of post-transcriptional silencing. The cleavage products become sense piRNAs, which load onto Ago3. Ago3 cleaves antisense transcripts, and the resulting antisense piRNAs return to Aubergine/PIWI, so the ping-pong cycle amplifies both kinds of piRNA. The PIWI–piRNA complex also enters the nucleus, where it guides H3K9me2/3 histone methylation at target TE loci and establishes silenced TE heterochromatin [13, 44]. (b) In plants, RNA-directed DNA methylation (RdDM) begins when Pol IV transcribes a TE locus. RDR2 and DCL3 turn these transcripts into 24-nt siRNAs, which load onto AGO4. The 24-nt siRNA–AGO4 complex pairs with a scaffold transcript made by Pol V and leads to DRM2, which deposits DNA methylation in the CG, CHG and CHH contexts, together with H3K9me2, so the TE becomes silenced heterochromatin [13, 24]. Bottom: repressive marks such as H3K9me2 and DNA methylation can spread from a silenced TE into a neighbouring host gene, lower that gene's expression and impose a fitness cost of silencing itself [14, 45, 47]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [13, 14, 24, 44, 45, 47].

### 17.2.4 Invasions happen

Elements should move between species and sweep through new hosts [15].

### 17.2.5 Occasional use

A minority of insertions should be co-opted as regulatory elements or yield large-effect alleles [16, 17]. Current utility never proves adaptation on its own. Gould and Vrba distinguished adaptation, a feature built by selection for its present role, from exaptation, a feature that now raises fitness but was not built by selection for that role [103]. An insertion that later donates a regulatory sequence can therefore count as an exaptation even when the original insertion was selfish or neutral.

### 17.2.6 Copy-number equilibrium

When transposition exceeds excision plus the linear cost per insertion, copy number should climb until a copy-number-dependent cost halts growth (Figure 17.3) [6, 79]. Changing the rates shifts the balance. Higher transposition u should raise equilibrium copy number, whereas higher excision v or steeper cost b should lower it [6, 79, 81]. In the numerical example used here, u = 0.02, v = 0.002, a = 0.003 and b = 0.0005 yield n* = 30, matching the equilibrium drawn in Figure 17.2.

### 17.2.7 Bursts, solo-LTRs and genome size

LTR retrotransposon bursts should enlarge genomes, while recombination between an element's two LTRs should leave solo-LTRs and strip away DNA [89, 90, 108]. Illegitimate recombination should also delete element sequence, even in compact genomes such as *Arabidopsis thaliana* [88]. Genome size therefore tracks gain against loss. Transposition alone does not dictate it (Figure 17.4) [106, 110].

### 17.2.8 Host silencing with a cost

Silencing machinery should itself evolve. As hosts repress elements, repressive marks should at times spill into flanking genes [13, 14, 45]. In animals, piRNA pathways and KRAB zinc-finger proteins should track active families; in plants, RNA-directed DNA methylation and 24-nucleotide siRNAs should fill the same role [44, 98, 101].

## 17.3 Evidence for

### 17.3.1 Invasion and hybrid dysgenesis

Crosses between *Drosophila melanogaster* P and M strains cause sterility, mutation and male recombination in one direction alone [18]. P strains carry 30-50 P-element copies. M strains carry none, and P elements transpose in dysgenic hybrids [19]. A P element from *D. willistoni* differs from the *D. melanogaster* copy at a single base, pointing to horizontal transfer between species [15].

### 17.3.2 Sex and asexuality

Retrotransposon reverse transcriptases turned up in every animal phylum tested. Only bdelloid rotifers, an ancient asexual group, lacked them [11].

### 17.3.3 Selection keeps insertions rare

Most *Drosophila* insertions sit at low frequency in nature. Population geneticists read that skew as evidence of selection against individual copies [12]. Pooled sequencing of more than 550 South African flies showed that over 80% of insertions in *D. melanogaster* and *D. simulans* remain below frequency 0.2, with high recent activity across many families [20]. Across 32 long-read *D. melanogaster* reference genomes from five climatic regions, adding population variation boosted detected insertions by 58%. That dataset uncovered hundreds of insertions linked to gene expression variation alongside new variants likely to contribute to adaptive evolution in the species [46].

### 17.3.4 Plants

In 211 *Arabidopsis thaliana* accessions, thousands of recent transpositions span half of the 326 annotated families. Insertions land across the genome. Selection rapidly purges them from gene-rich regions [21]. Across more than 1,000 accessions, insertions arise nearly as often as base substitutions, while mobilisation shifts with genetic and environmental factors [22]. In 216 accessions, most of 23,095 TE presence/absence variants stay rare and track local extremes of gene expression and DNA methylation [23].

### 17.3.5 Silencing and its cost

Overlapping epigenetic mechanisms silence elements [13]. In *A. thaliana*, methylated elements near genes cut expression and bear signatures of purifying selection, showing that silencing carries its own fitness cost [14]. *A. lyrata* holds two to three times as many element copies and runs less effective RNA-directed DNA methylation than *A. thaliana* [24]. In *D. melanogaster* and *D. simulans*, repressive H3K9me2 marks spread up to 20 kb from over 50% of euchromatic elements, creating selection against insertions [47]. Genome-wide evidence for such epigenetic effects spans mammals, insects and plants [45]. A *DDM1* mutation that reduces repeat methylation mobilised the CACTA element *CAC1* in *Arabidopsis*, directly tying lost silencing to transposition [112].

### 17.3.6 Containment by ectopic exchange

Simple insertional selection failed to fit all *Drosophila* data. Two of three copia-like families showed no shortage of X-linked copies, so the authors proposed that ectopic recombination stabilises copy number and leaves more elements where crossing-over is restricted [80]. The later unequal-exchange model predicted excess elements in proximal low-exchange regions. Observed *roo*/B104 distributions matched that qualitative prediction, though distal regions lacked the build-up expected if unequal exchange simply tracked normal crossing-over [81]. These results back containment by a copy-number-dependent cost while leaving the exact mix of excision, selection and ectopic exchange open [79, 81].

### 17.3.7 Arms races in animals and plants

In *Drosophila*, discrete small-RNA loci act as master regulators of transposons, and the Piwi–piRNA pathway mounts an adaptive defence in the transposon arms race [99, 100]. piRNA-guided genome defence pairs ping-pong cleavage with nuclear chromatin silencing [44]. Mammals rely on KRAB zinc-finger proteins that recruit KAP1 to silence foreign DNA; segmental duplication expanded this family, and several members bind transposable elements [101]. *ZNF91* and *ZNF93* evolved rapidly to repress SVA and L1 until L1PA3 escaped *ZNF93* roughly 12.5 million years ago [74]. A genome-wide survey showed that most human KRAB zinc-finger proteins bind transposable elements, even after many targets lost mobility, and that some conserved fragments later became regulatory platforms [102].

In plants, RNA-directed DNA methylation is the main small-RNA pathway repressing subsets of transposons and genes at the transcriptional level, dependent on Pol IV and Pol V [98]. Plants and animals differ in how they establish, maintain and modify DNA methylation, with plant methylation typically maintained in CG, CHG and CHH contexts [113]. Twenty-four-nucleotide siRNAs guide de novo methylation of many plant elements [13, 98]. When methylation spills from an element into a neighbouring gene, the host pays a fitness cost for silencing it [14, 45].

### 17.3.8 Bursts, DNA loss and genome size

Do plants hold a one-way ticket to genomic obesity? Bennetzen and Kellogg asked that question because retrotransposon amplification inflates genomes unless DNA is also deleted [90]. In barley, *BARE-1* averages 13.7 × 10³ full-length copies (2.9% of the genome), and solo-LTRs outnumber expectations from intact elements, fitting intra-chromosomal recombination between LTRs [91]. At Evolution Canyon, wild barley on the drier slope carried more *BARE-1* copies and lost less DNA via recombination [92]. In rice, solo-LTR formation by unequal homologous recombination balanced amplifications of three *gypsy*-like families over the past 5 million years [89]. In *Arabidopsis*, illegitimate recombination removed at least fivefold more DNA than unequal homologous recombination [88]. Across eight plant genomes, retrotransposition arrived in bursts; recent bursts explained most genome-size differences before recombination and deletion trimmed copies back [104]. In *Gossypium*, a threefold size gap among diploids stems mainly from lineage-specific LTR retrotransposon amplification, which DNA loss can reverse [105, 109].

The Morex barley assembly covers 4.79 Gb, with 3.70 Gb (80.8%) annotated as transposable elements, mostly truncated [95]. An earlier 454 barley survey placed almost 60% of reads in known element families and another 9% in novel repeats [111]. The grapevine PN40024 assembly spans 487 Mb, of which 41.4% is repetitive or transposable-element sequence [96]. Among vertebrates, salamander genomes stretch from about 14 to 120 Gb. Shotgun surveys of six plethodontids recovered recognisable transposable elements in 25.18% to 47.52% of reads, led by Ty3/*gypsy*, figures the authors regarded as underestimates [93]. The axolotl genome is 32 Gb. Repeats make up 65.6% of its contig assembly, with LTR retroelements the largest repeat class (Figure 17.4) [94]. By contrast, *Drosophila* dead-on-arrival copies of the non-LTR element *Helena* shed DNA rapidly, confirming that deletion strips unconstrained sequence [107].

## 17.4 Evidence against, and difficulties

### 17.4.1 Mating system effects are not simple

In *Capsella*, one selfing species holds slightly more copies than its outcrossing relative, while the other holds markedly fewer; cross-species comparisons also depend on the reference genome used [25]. Selfing *A. thaliana* has a smaller genome than *A. lyrata*. Numerous small deletions account for most of that reduction [26].

### 17.4.2 Not only parasites

Elements supply regulatory sequences and have been widely co-opted across genomes [16, 17]. Industrial melanism in British peppered moths offers a classic case: the causative mutation is a transposable element inserted in *cortex* around 1819 [27]. A *Hopscotch* insertion acts as an enhancer of the maize domestication gene *tb1* [28].

### 17.4.3 Response to stress

Stress can wake dormant elements. In *Arabidopsis*, heat activates the retrotransposon *ONSEN*, producing new insertions in stressed progeny lacking siRNAs but not in stressed wild-type plants [29]. Transposition rates appear positively selected at the edge of the *A. thaliana* niche [22]. A 2014 study showed that *A. thaliana* *ONSEN* gained a heat-responsive element that recruits host heat-shock transcription factors [48]. In maize seedlings, four to nine element families associate with up to 20% of genes up-regulated under abiotic stresses [50]. These cases support part of McClintock’s view [2], yet they do not show that hosts maintain elements for their benefit.

### 17.4.4 Annotation

Measured copy numbers depend on the search method. Annotation pipelines recover different numbers of families and require benchmarking against curated libraries [30, 31]. In vertebrate genomics, proper annotation stays a bottleneck where superficial analyses have produced misleading evolutionary claims [51]. Calling polymorphic insertions from short-read plant population data has proved similarly difficult [52]. Published TE percentages also vary with assembly completeness: salamander shotgun surveys underestimate total TE content, so comparing them directly with finished plant annotations requires a methods caveat [93, 95].

### 17.4.5 Co-option is not the default explanation

Kidwell and Lisch reviewed transposable elements as sources of variation and noted that well-documented cases of useful element-derived traits were still few, though growing [84]. Lisch later asked how much transposons matter to plant evolution, pressing for tests that separate adaptation from raw variation [85]. Tenaillon, Hollister and Gaut framed transposition, deletion and population processes as three linked pieces: an insertion can grow common because it transposed, escaped deletion, or persisted under selection or drift [86]. Bennetzen and Wang observed that element origins bear the hallmarks of selfish DNA, even alongside co-opted genes and regulatory sequences [87]. Utility after the fact settles little. Reporter activity, an expression link or a later useful allele does not show that most insertions persisted because they help the host (Figure 17.4) [17, 85, 103].

## 17.5 Status and reasoning

### 17.5.1 Status label and its reasons

**Selfish spread: verified. Regular adaptive role: partly verified.** Element invasion, horizontal transfer, rarity in natural populations, purging near genes and host silencing have all been observed directly [14, 15, 18, 20, 21]. Spread needs no host benefit [3, 5]. Excision, selection and ectopic recombination can restrain copy number [6, 79, 81]. Many co-opted elements and some large-effect adaptive insertions are known [17, 27, 28], yet they represent a small fraction of all insertions, and whether hosts retain active elements for those gains remains unproven [10, 17, 85]. Any later useful effect counts as exaptation unless evidence shows that selection maintained the insertion for that role [103].

### 17.5.2 What would change the verdict

The selfish-spread verdict would fall if element families rose in frequency only when raising host fitness, or if old asexual lineages teemed with active retrotransposons spreading between individuals. Measurement limits still get in the way. EDTA [30] and RepeatModeler2 [31] build element libraries for new genomes, yet calling polymorphic insertions accurately in short-read plant population data remains hard [52]. Epigenetic silencing of an element can also spill into neighbouring genes and jeopardise host fitness [45]. A 2020 review urged wider comparative work on element dynamics, fitness effects and host control across the tree of life [41]. Only accurate population-scale catalogues paired with cross-taxon measurements of selection and silencing costs will show whether adaptive insertions are rare exceptions or a routine evolutionary force.

## 17.6 Plants, crops and grapevine

### 17.6.1 Maize, rice and barley

Nested retrotransposons make up most of the maize genome [8], and three families doubled the genome of *Oryza australiensis* in 3 million years [9]. The B73 draft spans 2.3 Gb. Nearly 85% consists of transposable elements, with LTR retrotransposons exceeding 75% of that assembly [97, 115]. Past transposition accounts for over 85% of the maize sequence, and family-level analyses in the reference genome uncover diverse survival strategies shaped by both element features and genomic context [53]. Long-read assemblies of 26 diverse maize genomes placed 2.102 to 2.162 Gb of scaffolds and recovered the transposable-element-rich portion of the genome [114]. In 3,000 rice genomes, over 50,000 insertion polymorphisms from 32 retrotransposon families sit mostly at very low frequency [32]. In barley, *BARE-1* shows both amplification and solo-LTR loss [91, 92], and transposable elements make up 80.8% of the Morex assembly [95].

### 17.6.2 Tomato and citrus

In 602 tomato accessions, 337 families account for 6,906 insertion polymorphisms; at least 40 associate with large shifts in agronomic or metabolic traits, mostly without a tagging SNP [33]. Long-read nanopore sequencing of 100 diverse tomato lines also captured 238,490 structural variants. Quantitative genetics and genome editing showed how multiple variants altering gene dosage and expression changed fruit flavour, size and production [56]. Citrus offers a clear parallel. Blood oranges arose from a *Copia*-like insertion next to *Ruby*, whose cold-dependent colour reflects stress induction of the element [34].

### 17.6.3 Grapevine

A retrotransposon insertion in *VvmybA1* tracks the loss of skin colour in white cultivars [35], and with mutations in adjacent *VvMYBA2* it underlies the common origin of white grapes [36]. The PN40024 draft spans 487 Mb, near the 475 Mb size estimate cited in that paper. Repetitive or transposable-element sequence accounts for 41.4% of the assembly, with class I elements outnumbering class II elements and helitrons [96]. Broader structural-variant comparisons across Chardonnay, Cabernet Sauvignon and population samples revealed strong purifying selection against structural variants. At the berry colour locus, independent large, complex inversions marked wild–cultivated divergence outliers [57]. Grape MITEs amplified and stayed active during domestication and breeding, often landing in untranslated regions. They remain highly polymorphic among cultivars [37].

### 17.6.4 Clonal perennials

Clones of a grape cultivar accumulate somatic mutations during repeated vegetative propagation. Across three Pinot noir clones, mobile-element insertion polymorphisms were the most frequent difference between clones (Figure 17.1), and four highly variable elements showed confirmed polymorphism in all Pinot clones registered in France [38]. Comparing 15 Zinfandel winegrape clones against a contiguous reference further revealed elevated CpG, CHG and CHH transition mutations in repetitive intergenic space, pointing to that fraction as a main driver of clonal genome diversification [58]. Clonal lineages lack meiosis. Without meiotic assortment into new genomes, each insertion stays locked in its lineage, and selection acts on whole clones.

## 17.7 How to test it with public data

### 17.7.1 Data

Public resequencing panels offer both long and short reads. Key datasets include 1001 Genomes *A. thaliana* [21, 22], 3,000 rice genomes [32], tomato accessions [33] and clones of a single grape cultivar [38].

### 17.7.2 Tools

Standard pipelines handle both discovery and genotyping. EDTA and RepeatModeler2 build element libraries for new genomes [30, 31], while McClintock runs multiple insertion callers on short reads [39].

### 17.7.3 Analysis

(1) Call insertion polymorphisms and their frequencies, then compare the site frequency spectrum against SNPs [20]. (2) Test for fewer insertions near genes than expected [21]. (3) Compare copy numbers between related outcrossing and selfing or clonal lineages, controlling for reference bias [25]. (4) Check whether mean copy number fits a balance of transposition, excision and copy-number-dependent cost (Figure 17.3) [6, 79]. (5) Separate a later useful insertion from the default expectation of selfish or neutral persistence (Figure 17.4) [85, 103]. The script [`scripts/ch17_selfish_dna_figures.py`](../scripts/ch17_selfish_dna_figures.py) simulates element spread in sexual and asexual hosts (Figure 17.2). The script [`scripts/fig17_3_copy_number_equilibrium.py`](../scripts/fig17_3_copy_number_equilibrium.py) plots the copy-number equilibrium (Figure 17.3). The script [`scripts/fig17_4_genome_size_te_bursts.py`](../scripts/fig17_4_genome_size_te_bursts.py) plots published genome sizes, TE or repeat content, and co-option criteria (Figure 17.4).

### 17.7.4 What would break the theory

Two findings would break the theory. One is element families rising in frequency only when they raise host fitness; the other is old asexual lineages packed with active retrotransposons spreading between individuals.

## 17.8 Recent discoveries, 2015–2026

### 17.8.1 Transposable-element-derived regulatory elements

Transposable elements donate regulatory sequences and have been widely co-opted across genomes [17]. In mammals, they make up roughly half the genome. Retained sequences can still alter host transcription long after losing mobility, supplying enhancers and promoters, shifting three-dimensional chromatin structure, and generating non-coding RNAs and transcription factors [59]. Even where present-day copies lack ancestral activity, mammalian copies can act as enhancers, promoters, silencers and boundary elements [62]. In liver tissue from six primate species, 63% of tested human cis-regulatory elements showed conserved activity across species, and just 16% of conserved elements overlapped transposable elements. Newly evolved elements were enriched instead in young insertions, including LTRs and SVAs, that markedly altered gene expression [60]. In luciferase reporter assays of 69 element subfamilies, 95.6% of tested elements functioned as transcriptional activators or repressors in that assay [60]. Exon fusions between elements and host genes can also build new functional genes: the bat gene *KARABINER* arose this way, keeping element sequence that lets its protein bind genome-wide as a transcriptional regulator [61].

Plants show parallel patterns. Across 13 plant species, element proliferation pushed most distal cis-regulatory elements farther from target genes while also seeming to generate many of those elements directly [63]. In *Capsella rubella*, 4.2% of polymorphic elements tracked nearby gene expression variation. Frequent insertions at *FLOWERING LOCUS C* (*FLC*) could explain 12.5% of natural flowering-time variation, including a recent 3′ UTR insertion that alters mRNA stability, lowers steady-state expression and promotes flowering [64]. In *A. thaliana* accumulation lines, H2A.Z steered *Ty1/copia* insertions away from essential genes into environmentally responsive genes, and epigenetic silencing of new copies could shift flowering time [65].

### 17.8.2 RAG recombinase and its proposed transposon origin

Jawed vertebrate adaptive immunity depends on V(D)J recombination catalysed by RAG1 and RAG2 to assemble diverse antigen receptors [70]. The system traces back to DNA transposons. In 2005, Kapitonov and Jurka showed that the roughly 600-amino-acid RAG1 catalytic core shares strong similarity and the DDE catalytic triad with *Transib* DNA transposases. Recombination signal sequences likewise derive from *Transib* terminal inverted repeats, and the authors proposed that RAG2 arose separately in jawed vertebrates [66]. Later work found *TransibSU* transposons encoding both RAG1-like and RAG2-like proteins in green sea urchin, a starfish and an oyster. Those authors reconstructed a hypothetical *TransibVDJ* transposon that may have spawned V(D)J recombinases around 500 million years ago at the start of vertebrate evolution [69].

In 2016, researchers reported *ProtoRAG*, a lancelet DNA transposon family. Flanked by 5-bp target site duplications and terminal inverted repeats resembling recombination signal sequences, it carries tail-to-tail, intron-containing *RAG1*-like and *RAG2*-like genes [67]. Recently active in the lancelet germline, *ProtoRAG* proteins mediated excision, host DNA recombination, transposition and low-efficiency rejoining via mechanisms akin to vertebrate RAGs. Those parallels led the authors to call *ProtoRAG* a molecular “living fossil” of the RAG transposon [67]. Cryo-electron microscopy structures of amphioxus *ProtoRAG* transposase then mapped the residues and domains behind molecular domestication into RAG1–RAG2 recombinase. Two jawed-vertebrate-specific adaptations, arginine 848 in RAG1 and an acidic region in RAG2, together suppress transposition more than 1,000-fold [68]. Debate still lingers. Even though *ProtoRAG* looks like an evolutionary relative of *RAG1* and *RAG2*, evidence that RAG1 can drive V(D)J recombination without RAG2 has also been read as a sign of separate origins for the two RAG genes [70].

### 17.8.3 Long reads reveal polymorphic insertions missed by short reads

Short reads miss many insertions. Studying transposable-element polymorphism has lagged behind other mutations in plants because calling polymorphic insertions accurately from short-read population data is hard [52]. Across 32 high-quality long-read *Drosophila melanogaster* genomes from five climatic regions, incorporating population variation increased detected transposable-element insertions by 58%, while short-read callers missed 26% to 57% of long-read insertions [46]. That *D. melanogaster* study also flagged hundreds of elements tied to gene expression variation and new variants likely to aid adaptive evolution in the species [46].

Long-read and multi-platform assemblies resolve wide structural variation in other organisms too, though those studies report structural variants broadly, not transposable-element insertions alone. Human trios show the scale of the gap. Across three human trios, combining long-read, short-read and strand-specific sequencing with optical mapping detected 818,054 indels (<50 bp), 27,622 structural variants (≥50 bp) and 156 inversions per genome. That yield is three- to sevenfold higher than in standard high-throughput studies such as the 1000 Genomes Project [72]. Long-read sequencing resolved 99,604 insertions, deletions and inversions across 15 human genomes, spanning coding and noncoding regulatory loci [71]. Across 64 diverse human genomes, it added confirmed structural variants and mapped quantitative trait loci that may influence gene expression [73]. Crop panels tell the same story. Long-read nanopore sequencing of 100 tomato lines captured 238,490 structural variants, several modifying fruit traits [56]. A 33-accession rice pan-genome uncovered 171,072 structural variants and 25,549 gene copy number variations, opening up association mapping invisible to SNPs on a single reference [55]. Grapevine alignments likewise showed purifying selection against structural variants alongside recessive accrual in clones [57]. Scaling population long-read sequencing to more species will measure how much polymorphic insertion and trait variation short-read surveys overlook.

## 17.9 Common mistakes

- Reading a few co-opted insertions as proof that most elements are useful [17, 40].
- Reading “selfish” as “harmless”; selfish DNA can spread while lowering fitness [5].
- Comparing copy numbers between species on one reference genome without correcting for reference bias [25].
- Treating an insertion catalogue from one caller as complete [30, 39].
- Treating reporter activity or a later useful effect as proof that selection maintained the insertion for that role [85, 103].
- Reading a larger genome as unchecked transposition without measuring solo-LTR formation and other DNA loss [88, 90, 108].

## 17.10 Open questions

### 17.10.1 How often do insertions contribute to adaptation, compared with SNPs?

In *A. thaliana*, insertions arise almost as often as base substitutions [22]. In 602 tomato accessions, at least 40 insertions track large trait shifts, mostly without a tagging SNP [33]. In *Capsella rubella*, frequent insertions at *FLC* could explain 12.5% of natural flowering-time variation [64]. Calling polymorphic elements in short-read plant panels remains hard [52]. Direct comparisons of insertion and SNP effects in multi-species long-read panels are needed to gauge their relative adaptive weight.

### 17.10.2 How do silencing, selection and mating system together set copy number?

In *Capsella*, two selfing species diverge in opposite directions from their outcrossing relative, and the answer shifts with the reference genome [25]. *A. lyrata* carries two to three times more element copies and runs weaker RNA-directed DNA methylation than *A. thaliana* [24]. Silencing also carries a price. Repressive marks can spread to neighbouring genes and jeopardise host fitness [45], while lower element content in *D. simulans* than *D. melanogaster* tracks stronger epigenetic effects and higher host silencing factors [47]. Parallel measurements across mating systems and silencing pathways are needed to disentangle how these forces interact.

### 17.10.3 Is stress-induced transposition a host adaptation, an element adaptation, or a by-product?

McClintock proposed that genomes react to conditions for which they are unprepared [2], yet an siRNA pathway blocks transgenerational *ONSEN* insertions in heat-stressed wild-type *A. thaliana* [29]. Mechanisms pull in different directions. A 2014 study showed *ONSEN* recruiting host heat-shock transcription factors to exploit heat stress [48]. A 2010 study found prolonged heat activating multiple *A. thaliana* repeats alongside nucleosome loss and heterochromatin decondensation [49]. In maize seedlings, allelic variation at several element insertions correlates tightly with stress-responsive gene up-regulation [50]. Only tests of heritable fitness effects under natural stress will establish which mechanism dominates.

### 17.10.4 How much clonal variation in grapevine comes from new insertions, and how stable are they?

Grape MITEs amplified and stayed active through domestication and breeding, leaving high polymorphism across cultivars [37]. In three Pinot noir clones, mobile-element insertions were the most frequent difference between clones, and four variable elements held up across all French-registered Pinot clones [38]. Somatic divergence goes beyond insertions. Sequencing 15 Zinfandel clones revealed elevated CpG, CHG and CHH transition mutations in repetitive intergenic space, driving clonal genome diversification [58]. Long-read comparisons across clonal lineages of known age will pin down insertion rates, somatic stability and phenotypic impact.

### 17.10.5 How do host silencing systems co-evolve with transposable elements?

Overlapping epigenetic mechanisms silence elements [13], yet their co-evolution with active families stays only partly mapped. Molecular gaps persist. In animal gonadal cells, PIWI-interacting RNAs and PIWI proteins drive ping-pong cleavage and nuclear chromatin silencing, though many factors’ exact roles remain unknown [44]. In primates, a 2014 study showed *ZNF91* and *ZNF93* evolving rapidly to repress SVA and L1 retrotransposons until L1PA3 deleted its binding site and escaped *ZNF93* about 12.5 million years ago [74]. Silencing carries trade-offs when repressive marks spill into neighbouring genes and jeopardise fitness [45], a cost quantified for H3K9me2 in *D. melanogaster* and *D. simulans* [47]. A 2020 review urges comparative work on element dynamics, fitness effects and host control across the tree of life [41]. Linking mechanistic assays with those comparative datasets will trace how silencing systems and elements track one another over time.

### 17.10.6 Why do transposable-element loads differ so much between species?

Element content varies sharply across eukaryotes as element biology interacts with host genetics and environment [42]. Assembled vertebrate genomes range from 4–60% transposable elements, with ray-finned fishes and amphibians generally showing broader diversity than birds and mammals [51]. Most mammalian genomes are one-third to one-half element-derived, dominated by LINE and SINE retrotransposons [77]. Over the past 100 million years, bird and mammal genomes fit an accordion model balancing lineage-specific expansion against large segmental deletions. Despite faster DNA gain and loss, birds and bats stay more compact than flightless relatives [76]. Plant genomes show a turnover shift too. Across 101 seed plants, repeat turnover changes above about 10 Gbp, keeping even the largest genomes near 55% repetitive [75], while maize families follow distinct survival strategies [53]. Published summaries put grapevine at 41.4% repetitive or TE sequence, maize at nearly 85% TE, barley at 80.8% TE, and the axolotl contig assembly at 65.6% repetitive sequence, though annotation methods differ (Figure 17.4) [94, 95, 96, 97]. Uniform cross-species measurements of insertion, deletion and family-level turnover are needed to expose what sets species-level loads.

### 17.10.7 Do transposable-element bursts accompany stress or polyploidy?

Retrotransposition bursts can double a genome without polyploidy, as three families did in *Oryza australiensis* over 3 million years [9], while environmental factors modulate transposition in *A. thaliana* [22]. Activation does not guarantee transmission. Under heat in *A. thaliana*, a 2014 study showed *ONSEN* recruiting host heat-shock factors to generate extrachromosomal DNA [48], and a 2010 study saw prolonged heat activate repeats alongside nucleosome loss and heterochromatin decondensation [49]. Even so, siRNAs block transgenerational *ONSEN* insertions in wild-type plants [29]. Plant polyploidisation often triggers transposition bursts, probably via relaxed epigenetic control, raising short-term mutation and regulatory-change rates and potentially aiding rearrangements and diploidisation; how much this contributes to diploidisation and fractionation bias remains unclear [78]. Uniform insertion calling across stress-exposed populations and recent versus ancient polyploids will show when activation produces heritable bursts.

## Figures

![Figure 17.1](../figures/ch17/published/carrier2012_fig3.png)

**Figure 17.1.** Number of SSR, SNP, indel and mobile element polymorphisms with PN115 per Mb of genome sequence for each clone. In red PN386, in blue PN583 and in green PN777. Reproduced unchanged from Carrier G, Le Cunff L, Dereeper A, et al. (2012) Transposable elements are a major cause of somatic polymorphism in *Vitis vinifera* L. *PLoS ONE* 7:e32973, Figure 3. https://doi.org/10.1371/journal.pone.0032973. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

![Figure 17.2](../figures/ch17/fig17_2_element_invasion.png)

**Figure 17.2.** (a) Mean copy number of one element family per host genome after it enters 5% of a population of 1,000 diploid hosts with two copies each; five runs for sexual hosts and five for asexual hosts. Copies transpose at rate u = 0.02 and are excised at rate v = 0.002 per copy per generation, and host fitness is exp(−an − bn²/2) with a = 0.003 and b = 0.0005. The dotted line is the deterministic equilibrium n* = (u − v − a)/b = 30. (b) What the model shows. Made with [`scripts/ch17_selfish_dna_figures.py`](../scripts/ch17_selfish_dna_figures.py), seed 20261126.

![Figure 17.3](../figures/ch17/fig17_3_copy_number_equilibrium.png)

**Figure 17.3.** Copy-number equilibrium under transposition, excision and a cost that rises with copy number. (a) Equilibrium copies n* = (u − v − a) / b against transposition rate u, for b = 0.00025, 0.0005 and 0.001, with excision rate v = 0.002 and linear cost a = 0.003. The middle curve is the value used in Figure 17.2; at u = 0.02 it gives n* = 30. (b) The same equilibrium against excision rate v, for u = 0.02, a = 0.003 and b = 0.0005. At v = 0.002, n* = 30; at v = 0.017, n* = 0. The formula is the synergistic-cost approximation discussed by Charlesworth and Charlesworth (1983) and Charlesworth and Langley (1989) [6, 79]. Made with [`scripts/fig17_3_copy_number_equilibrium.py`](../scripts/fig17_3_copy_number_equilibrium.py).

![Figure 17.4](../figures/ch17/fig17_4_genome_size_te_bursts.png)

**Figure 17.4.** Genome size, transposable-element content, and criteria for co-option. (a) Published genome size against annotated TE or repeat content: *Vitis vinifera*, 487 Mb assembly and 41.4% repetitive/TE sequence [96]; *Zea mays* B73, 2.3 Gb and nearly 85% TE, plotted at 85% [97]; *Hordeum vulgare* Morex, 4.79 Gb assembly and 80.8% TE [95]; *Ambystoma mexicanum*, 32 Gb genome and 65.6% repetitive sequence of the contig assembly [94]. Annotation methods differ. (b) Four criteria used before an insertion is called co-opted rather than selfish or neutral: current use is not enough; assay activity is not function; a few co-opted copies remain a small share of insertions; persistence can be selfish or neutral after mobility is lost [17, 85, 103]. Made with [`scripts/fig17_4_genome_size_te_bursts.py`](../scripts/fig17_4_genome_size_te_bursts.py).

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 17.7](../figures/external/P_mcclintock_lab_1947.jpg)

**Figure 17.7.** Barbara McClintock in her laboratory at the Department of Genetics, Carnegie Institution, Cold Spring Harbor, New York, 1947. She discovered transposable elements in maize. Photo: Smithsonian Institution/Science Service. Source: Wikimedia Commons. Licence: Public domain.

![Figure 17.8](../figures/external/GAP_ch17_solo_ltr_ectopic_recombination.png)

**Figure 17.8.** Formation of a solo LTR by ectopic recombination between the two LTRs of an LTR retrotransposon. Reproduced from Kejnovsky et al. (2025) *Plant Biology*, Fig. 3. https://doi.org/10.1111/plb.70057. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

1. McClintock B (1950) The origin and behavior of mutable loci in maize. *Proceedings of the National Academy of Sciences* 36:344-355. https://doi.org/10.1073/pnas.36.6.344
2. McClintock B (1984) The Significance of Responses of the Genome to Challenge. *Science* 226:792-801. https://doi.org/10.1126/science.15739260
3. Doolittle WF, Sapienza C (1980) Selfish genes, the phenotype paradigm and genome evolution. *Nature* 284:601-603. https://doi.org/10.1038/284601a0
4. Orgel LE, Crick FHC (1980) Selfish DNA: the ultimate parasite. *Nature* 284:604-607. https://doi.org/10.1038/284604a0
5. Hickey DA (1982) Selfish DNA: a sexually-transmitted nuclear parasite. *Genetics* 101:519-531. https://doi.org/10.1093/genetics/101.3-4.519
6. Charlesworth B, Charlesworth D (1983) The population dynamics of transposable elements. *Genetical Research* 42:1-27. https://doi.org/10.1017/S0016672300021455
7. Wicker T, Sabot F, Hua-Van A, et al. (2007) A unified classification system for eukaryotic transposable elements. *Nature Reviews Genetics* 8:973-982. https://doi.org/10.1038/nrg2165
8. SanMiguel P, Tikhonov A, Jin YK, et al. (1996) Nested Retrotransposons in the Intergenic Regions of the Maize Genome. *Science* 274:765-768. https://doi.org/10.1126/science.274.5288.765
9. Piegu B, Guyot R, Picault N, et al. (2006) Doubling genome size without polyploidization: Dynamics of retrotransposition-driven genomic expansions in Oryza australiensis , a wild relative of rice. *Genome Research* 16:1262-1269. https://doi.org/10.1101/gr.5290206
10. Werren JH (2011) Selfish genetic elements, genetic conflict, and evolutionary innovation. *Proceedings of the National Academy of Sciences* 108:10863-10870. https://doi.org/10.1073/pnas.1102343108
11. Arkhipova I, Meselson M (2000) Transposable elements in sexual and ancient asexual taxa. *Proceedings of the National Academy of Sciences* 97:14473-14477. https://doi.org/10.1073/pnas.97.26.14473
12. Lee YCG, Langley CH (2010) Transposable elements in natural populations of Drosophila melanogaster. *Philosophical Transactions of the Royal Society B: Biological Sciences* 365:1219-1228. https://doi.org/10.1098/rstb.2009.0318
13. Slotkin RK, Martienssen R (2007) Transposable elements and the epigenetic regulation of the genome. *Nature Reviews Genetics* 8:272-285. https://doi.org/10.1038/nrg2072
14. Hollister JD, Gaut BS (2009) Epigenetic silencing of transposable elements: A trade-off between reduced transposition and deleterious effects on neighboring gene expression. *Genome Research* 19:1419-1428. https://doi.org/10.1101/gr.091678.109
15. Daniels SB, Peterson KR, Strausbaugh LD, et al. (1990) Evidence for horizontal transmission of the P transposable element between Drosophila species. *Genetics* 124:339-355. https://doi.org/10.1093/genetics/124.2.339
16. Feschotte C (2008) Transposable elements and the evolution of regulatory networks. *Nature Reviews Genetics* 9:397-405. https://doi.org/10.1038/nrg2337
17. Chuong EB, Elde NC, Feschotte C (2017) Regulatory activities of transposable elements: from conflicts to benefits. *Nature Reviews Genetics* 18:71-86. https://doi.org/10.1038/nrg.2016.139
18. Kidwell MG, Kidwell JF, Sved JA (1977) Hybrid dysgenesis in Drosophila melanogaster: a syndrome of aberrant traits including mutation, sterility and male recombination. *Genetics* 86:813-833. https://doi.org/10.1093/genetics/86.4.813
19. Bingham PM, Kidwell MG, Rubin GM (1982) The molecular basis of P-M hybrid dysgenesis: The role of the P element, a P-strain-specific transposon family. *Cell* 29:995-1004. https://doi.org/10.1016/0092-8674(82)90463-9
20. Kofler R, Nolte V, Schlötterer C (2015) Tempo and Mode of Transposable Element Activity in Drosophila. *PLOS Genetics* 11:e1005406. https://doi.org/10.1371/journal.pgen.1005406
21. Quadrana L, Bortolini Silveira A, Mayhew GF, et al. (2016) The Arabidopsis thaliana mobilome and its impact at the species level. *eLife* 5:e15716. https://doi.org/10.7554/eLife.15716
22. Baduel P, Leduque B, Ignace A, et al. (2021) Genetic and environmental modulation of transposition shapes the evolutionary potential of Arabidopsis thaliana. *Genome Biology* 22:138. https://doi.org/10.1186/s13059-021-02348-5
23. Stuart T, Eichten SR, Cahn J, et al. (2016) Population scale mapping of transposable element diversity reveals links to gene regulation and epigenomic variation. *eLife* 5:e20777. https://doi.org/10.7554/eLife.20777
24. Hollister JD, Smith LM, Guo YL, et al. (2011) Transposable elements and small RNAs contribute to gene expression divergence between Arabidopsis thaliana and Arabidopsis lyrata. *Proceedings of the National Academy of Sciences* 108:2322-2327. https://doi.org/10.1073/pnas.1018222108
25. Ågren J, Wang W, Koenig D, et al. (2014) Mating system shifts and transposable element evolution in the plant genus Capsella. *BMC Genomics* 15:602. https://doi.org/10.1186/1471-2164-15-602
26. Hu TT, Pattyn P, Bakker EG, et al. (2011) The Arabidopsis lyrata genome sequence and the basis of rapid genome size change. *Nature Genetics* 43:476-481. https://doi.org/10.1038/ng.807
27. Hof AEv, Campagne P, Rigden DJ, et al. (2016) The industrial melanism mutation in British peppered moths is a transposable element. *Nature* 534:102-105. https://doi.org/10.1038/nature17951
28. Studer A, Zhao Q, Ross-Ibarra J, et al. (2011) Identification of a functional transposon insertion in the maize domestication gene tb1. *Nature Genetics* 43:1160-1163. https://doi.org/10.1038/ng.942
29. Ito H, Gaubert H, Bucher E, et al. (2011) An siRNA pathway prevents transgenerational retrotransposition in plants subjected to stress. *Nature* 472:115-119. https://doi.org/10.1038/nature09861
30. Ou S, Su W, Liao Y, et al. (2019) Benchmarking transposable element annotation methods for creation of a streamlined, comprehensive pipeline. *Genome Biology* 20:275. https://doi.org/10.1186/s13059-019-1905-y
31. Flynn JM, Hubley R, Goubert C, et al. (2020) RepeatModeler2 for automated genomic discovery of transposable element families. *Proceedings of the National Academy of Sciences* 117:9451-9457. https://doi.org/10.1073/pnas.1921046117
32. Carpentier MC, Manfroi E, Wei FJ, et al. (2019) Retrotranspositional landscape of Asian rice revealed by 3000 genomes. *Nature Communications* 10:24. https://doi.org/10.1038/s41467-018-07974-5
33. Domínguez M, Dugas E, Benchouaia M, et al. (2020) The impact of transposable elements on tomato diversity. *Nature Communications* 11:4058. https://doi.org/10.1038/s41467-020-17874-2
34. Butelli E, Licciardello C, Zhang Y, et al. (2012) Retrotransposons Control Fruit-Specific, Cold-Dependent Accumulation of Anthocyanins in Blood Oranges. *The Plant Cell* 24:1242-1255. https://doi.org/10.1105/tpc.111.095232
35. Kobayashi S, Goto-Yamamoto N, Hirochika H (2004) Retrotransposon-Induced Mutations in Grape Skin Color. *Science* 304:982-982. https://doi.org/10.1126/science.1095011
36. Walker AR, Lee E, Bogs J, et al. (2007) White grapes arose through the mutation of two similar and adjacent regulatory genes. *The Plant Journal* 49:772-785. https://doi.org/10.1111/j.1365-313X.2006.02997.x
37. Benjak A, Boué S, Forneck A, et al. (2009) Recent amplification and impact of MITEs on the genome of grapevine (Vitis vinifera L.). *Genome Biology and Evolution* 1:75-84. https://doi.org/10.1093/gbe/evp009
38. Carrier G, Le Cunff L, Dereeper A, et al. (2012) Transposable Elements Are a Major Cause of Somatic Polymorphism in Vitis vinifera L. *PLoS ONE* 7:e32973. https://doi.org/10.1371/journal.pone.0032973
39. Nelson MG, Linheiro RS, Bergman CM (2017) McClintock: An Integrated Pipeline for Detecting Transposable Element Insertions in Whole-Genome Shotgun Sequencing Data. *G3 Genes|Genomes|Genetics* 7:2763-2778. https://doi.org/10.1534/g3.117.043893
40. Bourque G, Burns KH, Gehring M, et al. (2018) Ten things you should know about transposable elements. *Genome Biology* 19:199. https://doi.org/10.1186/s13059-018-1577-z
[41] Kelleher ES, Barbash DA, Blumenstiel JP (2020) Taming the Turmoil Within: New Insights on the Containment of Transposable Elements. *Trends in Genetics* 36:474-489. https://doi.org/10.1016/j.tig.2020.04.007
[42] Wells JN, Feschotte C (2020) A Field Guide to Eukaryotic Transposable Elements. *Annual Review of Genetics* 54:539-561. https://doi.org/10.1146/annurev-genet-040620-022145
[43] Cosby RL, Chang NC, Feschotte C (2019) Host–transposon interactions: conflict, cooperation, and cooption. *Genes & Development* 33:1098-1116. https://doi.org/10.1101/gad.327312.119
[44] Czech B, Munafò M, Ciabrelli F, et al. (2018) piRNA-Guided Genome Defense: From Biogenesis to Silencing. *Annual Review of Genetics* 52:131-157. https://doi.org/10.1146/annurev-genet-120417-031441
[45] Choi JY, Lee YCG (2020) Double-edged sword: The evolutionary consequences of the epigenetic silencing of transposable elements. *PLOS Genetics* 16:e1008872. https://doi.org/10.1371/journal.pgen.1008872
[46] Rech GE, Radío S, Guirao-Rico S, et al. (2022) Population-scale long-read sequencing uncovers transposable elements associated with gene expression variation and adaptive signatures in Drosophila. *Nature Communications* 13:1948. https://doi.org/10.1038/s41467-022-29518-8
[47] Lee YCG, Karpen GH (2017) Pervasive epigenetic effects of Drosophila euchromatic transposable elements impact their evolution. *eLife* 6:e25762. https://doi.org/10.7554/elife.25762
[48] Cavrak VV, Lettner N, Jamge S, et al. (2014) How a Retrotransposon Exploits the Plant's Heat Stress Response for Its Activation. *PLoS Genetics* 10:e1004115. https://doi.org/10.1371/journal.pgen.1004115
[49] Pecinka A, Dinh HQ, Baubec T, et al. (2010) Epigenetic Regulation of Repetitive Elements Is Attenuated by Prolonged Heat Stress in Arabidopsis. *The Plant Cell* 22:3118-3129. https://doi.org/10.1105/tpc.110.078493
[50] Makarevitch I, Waters AJ, West PT, et al. (2015) Transposable Elements Contribute to Activation of Maize Genes in Response to Abiotic Stress. *PLoS Genetics* 11:e1004915. https://doi.org/10.1371/journal.pgen.1004915
[51] Sotero-Caio CG, Platt RN, Suh A, et al. (2017) Evolution and Diversity of Transposable Elements in Vertebrate Genomes. *Genome Biology and Evolution* 9:161-177. https://doi.org/10.1093/gbe/evw264
[52] Catlin NS, Josephs EB (2022) The important contribution of transposable elements to phenotypic variation and evolution. *Current Opinion in Plant Biology* 65:102140. https://doi.org/10.1016/j.pbi.2021.102140
[53] Stitzer MC, Anderson SN, Springer NM, et al. (2021) The genomic ecosystem of transposable elements in maize. *PLOS Genetics* 17:e1009768. https://doi.org/10.1371/journal.pgen.1009768
[55] Qin P, Lu H, Du H, et al. (2021) Pan-genome analysis of 33 genetically diverse rice accessions reveals hidden genomic variations. *Cell* 184:3542-3558.e16. https://doi.org/10.1016/j.cell.2021.04.046
[56] Alonge M, Wang X, Benoit M, et al. (2020) Major Impacts of Widespread Structural Variation on Gene Expression and Crop Improvement in Tomato. *Cell* 182:145-161.e23. https://doi.org/10.1016/j.cell.2020.05.021
[57] Zhou Y, Minio A, Massonnet M, et al. (2019) The population genetics of structural variants in grapevine domestication. *Nature Plants* 5:965-979. https://doi.org/10.1038/s41477-019-0507-8
[58] Vondras AM, Minio A, Blanco-Ulate B, et al. (2019) The genomic diversification of grapevine clones. *BMC Genomics* 20:972. https://doi.org/10.1186/s12864-019-6211-2
[59] Fueyo R, Judd J, Feschotte C, et al. (2022) Roles of transposable elements in the regulation of mammalian transcription. *Nature Reviews Molecular Cell Biology* 23:481-497. https://doi.org/10.1038/s41580-022-00457-y
[60] Trizzino M, Park Y, Holsbach-Beltrame M, et al. (2017) Transposable elements are the primary source of novelty in primate gene regulation. *Genome Research* 27:1623-1633. https://doi.org/10.1101/gr.218149.116
[61] Cosby RL, Judd J, Zhang R, et al. (2021) Recurrent evolution of vertebrate transcription factors by transposase capture. *Science* 371:eabc6405. https://doi.org/10.1126/science.abc6405
[62] Sundaram V, Wysocka J (2020) Transposable elements as a potent source of diverse cis -regulatory sequences in mammalian genomes. *Philosophical Transactions of the Royal Society B: Biological Sciences* 375:20190347. https://doi.org/10.1098/rstb.2019.0347
[63] Lu Z, Marand AP, Ricci WA, et al. (2019) The prevalence, evolution and chromatin signatures of plant regulatory elements. *Nature Plants* 5:1250-1259. https://doi.org/10.1038/s41477-019-0548-z
[64] Niu XM, Xu YC, Li ZW, et al. (2019) Transposable elements drive rapid phenotypic variation in Capsella rubella. *Proceedings of the National Academy of Sciences* 116:6908-6913. https://doi.org/10.1073/pnas.1811498116
[65] Quadrana L, Etcheverry M, Gilly A, et al. (2019) Transposition favors the generation of large effect mutations that may facilitate rapid adaption. *Nature Communications* 10:3421. https://doi.org/10.1038/s41467-019-11385-5
[66] Kapitonov VV, Jurka J (2005) RAG1 Core and V(D)J Recombination Signal Sequences Were Derived from Transib Transposons. *PLoS Biology* 3:e181. https://doi.org/10.1371/journal.pbio.0030181
[67] Huang S, Tao X, Yuan S, et al. (2016) Discovery of an Active RAG Transposon Illuminates the Origins of V(D)J Recombination. *Cell* 166:102-114. https://doi.org/10.1016/j.cell.2016.05.032
[68] Zhang Y, Cheng TC, Huang G, et al. (2019) Transposon molecular domestication and the evolution of the RAG recombinase. *Nature* 569:79-84. https://doi.org/10.1038/s41586-019-1093-7
[69] Kapitonov VV, Koonin EV (2015) Evolution of the RAG1-RAG2 locus: both proteins came from the same transposon. *Biology Direct* 10:20. https://doi.org/10.1186/s13062-015-0055-8
[70] Carmona LM, Schatz DG (2017) New insights into the evolutionary origins of the recombination‐activating gene proteins and V(D)J recombination. *The FEBS Journal* 284:1590-1605. https://doi.org/10.1111/febs.13990
[71] Audano PA, Sulovari A, Graves-Lindsay TA, et al. (2019) Characterizing the Major Structural Variant Alleles of the Human Genome. *Cell* 176:663-675.e19. https://doi.org/10.1016/j.cell.2018.12.019
[72] Chaisson MJP, Sanders AD, Zhao X, et al. (2019) Multi-platform discovery of haplotype-resolved structural variation in human genomes. *Nature Communications* 10:1784. https://doi.org/10.1038/s41467-018-08148-z
[73] Ebert P, Audano PA, Zhu Q, et al. (2021) Haplotype-resolved diverse human genomes and integrated analysis of structural variation. *Science* 372:eabf7117. https://doi.org/10.1126/science.abf7117
[74] Jacobs FMJ, Greenberg D, Nguyen N, et al. (2014) An evolutionary arms race between KRAB zinc-finger genes ZNF91/93 and SVA/L1 retrotransposons. *Nature* 516:242-245. https://doi.org/10.1038/nature13760
[75] Novák P, Guignard MS, Neumann P, et al. (2020) Repeat-sequence turnover shifts fundamentally in species with large genomes. *Nature Plants* 6:1325-1329. https://doi.org/10.1038/s41477-020-00785-x
[76] Kapusta A, Suh A, Feschotte C (2017) Dynamics of genome size evolution in birds and mammals. *Proceedings of the National Academy of Sciences* 114:E1460–E1469. https://doi.org/10.1073/pnas.1616702114
[77] Platt RN, Vandewege MW, Ray DA (2018) Mammalian transposable elements and their impacts on genome evolution. *Chromosome Research* 26:25-43. https://doi.org/10.1007/s10577-017-9570-z
[78] Vicient CM, Casacuberta JM (2017) Impact of transposable elements on polyploid plant genomes. *Annals of Botany* 120:195-207. https://doi.org/10.1093/aob/mcx078
[79] Charlesworth B, Langley CH (1989) The population genetics of Drosophila transposable elements. *Annual Review of Genetics* 23:251-287. https://doi.org/10.1146/annurev.ge.23.120189.001343
[80] Montgomery EA, Charlesworth B, Langley CH (1987) A test for the role of natural selection in the stabilization of transposable element copy number in a population of Drosophila melanogaster. *Genetical Research* 49:31-41. https://doi.org/10.1017/S0016672300026707
[81] Langley CH, Montgomery EA, Hudson RR, Kaplan NL, Charlesworth B (1988) On the role of unequal exchange in the containment of transposable element copy number. *Genetical Research* 52:223-235. https://doi.org/10.1017/S0016672300027695
[82] Charlesworth B, Sniegowski P, Stephan W (1994) The evolutionary dynamics of repetitive DNA in eukaryotes. *Nature* 371:215-220. https://doi.org/10.1038/371215a0
[83] Brookfield JFY (2005) The ecology of the genome — mobile DNA elements and their hosts. *Nature Reviews Genetics* 6:128-136. https://doi.org/10.1038/nrg1524
[84] Kidwell MG, Lisch D (1997) Transposable elements as sources of variation in animals and plants. *Proceedings of the National Academy of Sciences* 94:7704-7711. https://doi.org/10.1073/pnas.94.15.7704
[85] Lisch D (2013) How important are transposons for plant evolution? *Nature Reviews Genetics* 14:49-61. https://doi.org/10.1038/nrg3374
[86] Tenaillon MI, Hollister JD, Gaut BS (2010) A triptych of the evolution of plant transposable elements. *Trends in Plant Science* 15:471-478. https://doi.org/10.1016/j.tplants.2010.05.003
[87] Bennetzen JL, Wang H (2014) The contributions of transposable elements to the structure, function, and evolution of plant genomes. *Annual Review of Plant Biology* 65:505-530. https://doi.org/10.1146/annurev-arplant-050213-035811
[88] Devos KM, Brown JKM, Bennetzen JL (2002) Genome size reduction through illegitimate recombination counteracts genome expansion in Arabidopsis. *Genome Research* 12:1075-1079. https://doi.org/10.1101/gr.132102
[89] Vitte C, Panaud O (2003) Formation of solo-LTRs through unequal homologous recombination counterbalances amplifications of LTR retrotransposons in rice Oryza sativa L. *Molecular Biology and Evolution* 20:528-540. https://doi.org/10.1093/molbev/msg055
[90] Bennetzen JL, Kellogg EA (1997) Do plants have a one-way ticket to genomic obesity? *The Plant Cell* 9:1509-1514. https://doi.org/10.1105/tpc.9.9.1509
[91] Vicient CM, Suoniemi A, Anamthawat-Jónsson K, et al. (1999) Retrotransposon BARE-1 and its role in genome evolution in the genus Hordeum. *The Plant Cell* 11:1769-1784. https://doi.org/10.1105/tpc.11.9.1769
[92] Kalendar R, Tanskanen J, Immonen S, Nevo E, Schulman AH (2000) Genome evolution of wild barley (Hordeum spontaneum) by BARE-1 retrotransposon dynamics in response to sharp microclimatic divergence. *Proceedings of the National Academy of Sciences* 97:6603-6607. https://doi.org/10.1073/pnas.110587497
[93] Sun C, Shepard DB, Chong RA, et al. (2012) LTR retrotransposons contribute to genomic gigantism in plethodontid salamanders. *Genome Biology and Evolution* 4:168-183. https://doi.org/10.1093/gbe/evr139
[94] Nowoshilow S, Schloissnig S, Fei JF, et al. (2018) The axolotl genome and the evolution of key tissue formation regulators. *Nature* 554:50-55. https://doi.org/10.1038/nature25458
[95] Mascher M, Gundlach H, Himmelbach A, et al. (2017) A chromosome conformation capture ordered sequence of the barley genome. *Nature* 544:427-433. https://doi.org/10.1038/nature22043
[96] Jaillon O, Aury JM, Noel B, et al. (2007) The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla. *Nature* 449:463-467. https://doi.org/10.1038/nature06148
[97] Schnable PS, Ware D, Fulton RS, et al. (2009) The B73 maize genome: complexity, diversity, and dynamics. *Science* 326:1112-1115. https://doi.org/10.1126/science.1178534
[98] Matzke MA, Mosher RA (2014) RNA-directed DNA methylation: an epigenetic pathway of increasing complexity. *Nature Reviews Genetics* 15:394-408. https://doi.org/10.1038/nrg3683
[99] Brennecke J, Aravin AA, Stark A, et al. (2007) Discrete small RNA-generating loci as master regulators of transposon activity in Drosophila. *Cell* 128:1089-1103. https://doi.org/10.1016/j.cell.2007.01.043
[100] Aravin AA, Hannon GJ, Brennecke J (2007) The Piwi-piRNA pathway provides an adaptive defense in the transposon arms race. *Science* 318:761-764. https://doi.org/10.1126/science.1146484
[101] Wolf G, Greenberg D, Macfarlan TS (2015) Spotting the enemy within: Targeted silencing of foreign DNA in mammalian genomes by the Krüppel-associated box zinc finger protein family. *Mobile DNA* 6:17. https://doi.org/10.1186/s13100-015-0050-8
[102] Imbeault M, Helleboid PY, Trono D (2017) KRAB zinc-finger proteins contribute to the evolution of gene regulatory networks. *Nature* 543:550-554. https://doi.org/10.1038/nature21683
[103] Gould SJ, Vrba ES (1982) Exaptation—a missing term in the science of form. *Paleobiology* 8:4-15. https://doi.org/10.1017/S0094837300004310
[104] El Baidouri M, Panaud O (2013) Comparative genomic paleontology across plant kingdom reveals the dynamics of TE-driven genome evolution. *Genome Biology and Evolution* 5:954-965. https://doi.org/10.1093/gbe/evt025
[105] Hawkins JS, Kim HR, Nason JD, Wing RA, Wendel JF (2006) Differential lineage-specific amplification of transposable elements is responsible for genome size variation in Gossypium. *Genome Research* 16:1252-1261. https://doi.org/10.1101/gr.5282906
[106] Petrov DA (2002) Mutational equilibrium model of genome size evolution. *Theoretical Population Biology* 61:531-544. https://doi.org/10.1006/tpbi.2002.1605
[107] Petrov DA, Lozovskaya ER, Hartl DL (1996) High intrinsic rate of DNA loss in Drosophila. *Nature* 384:346-349. https://doi.org/10.1038/384346a0
[108] Vitte C, Panaud O (2005) LTR retrotransposons and flowering plant genome size: emergence of the increase/decrease model. *Cytogenetic and Genome Research* 110:91-107. https://doi.org/10.1159/000084941
[109] Hawkins JS, Proulx SR, Rapp RA, Wendel JF (2009) Rapid DNA loss as a counterbalance to genome expansion through retrotransposon proliferation in plants. *Proceedings of the National Academy of Sciences* 106:17811-17816. https://doi.org/10.1073/pnas.0904339106
[110] Bennetzen JL, Ma J, Devos KM (2005) Mechanisms of recent genome size variation in flowering plants. *Annals of Botany* 95:127-132. https://doi.org/10.1093/aob/mci008
[111] Wicker T, Taudien S, Houben A, et al. (2009) A whole-genome snapshot of 454 sequences exposes the composition of the barley genome and provides evidence for parallel evolution of genome size in wheat and barley. *The Plant Journal* 59:712-722. https://doi.org/10.1111/j.1365-313X.2009.03911.x
[112] Miura A, Yonebayashi S, Watanabe K, et al. (2001) Mobilization of transposons by a mutation abolishing full DNA methylation in Arabidopsis. *Nature* 411:212-214. https://doi.org/10.1038/35075612
[113] Law JA, Jacobsen SE (2010) Establishing, maintaining and modifying DNA methylation patterns in plants and animals. *Nature Reviews Genetics* 11:204-220. https://doi.org/10.1038/nrg2719
[114] Hufford MB, Seetharam AS, Woodhouse MR, et al. (2021) De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes. *Science* 373:655-662. https://doi.org/10.1126/science.abg5289
[115] Baucom RS, Estill JC, Chaparro C, et al. (2009) Exceptional diversity, non-random distribution, and rapid evolution of retroelements in the B73 maize genome. *PLoS Genetics* 5:e1000732. https://doi.org/10.1371/journal.pgen.1000732
