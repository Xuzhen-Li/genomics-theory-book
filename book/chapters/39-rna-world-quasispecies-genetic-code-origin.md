# Chapter 39. The RNA world, quasispecies and the origin of the genetic code

**Status: A Partly verified (in vitro evolution reports ribozyme-catalysed RNA polymerisation and structures establish an RNA peptidyl transferase, yet autonomous self-replication remains unachieved and RNA-first origins unresolved; modern evidence [4, 24, 25, 28, 31, 33, 56]); B Verified (mutagenesis and fidelity experiments show quasispecies effects or fitness loss in poliovirus, coxsackievirus B3, alphaviruses and ExoN-deficient coronaviruses, though theory separates lethal mutagenesis from error catastrophe; modern evidence [64, 65, 67, 68, 75, 136]); C Partly verified (statistical tests find non-random single-base error tolerance, while optimality is contested and its route remains open; modern evidence [41, 42, 43, 44, 49]).**

## 39.1 Statement and history

### 39.1.1 Statement of the theory

All extant life relies on DNA genomes and protein enzymes [1]. The RNA world hypothesis proposes an earlier era, about 4 billion years ago [2], in which RNA carried both genetic information and catalytic phenotype [1]. Catalytic RNAs, known as ribozymes [23], unite replication and catalysis to offer a potential solution to the RNA-or-protein dilemma [5]. Enclosing replicating RNAs and catalysts inside a compartment, or protocell, would allow natural selection among competing cellular entities [6]. This chapter also examines viral quasispecies [36], the error threshold in error-prone replicators [34], the origin of the genetic code [3, 44], and major evolutionary transitions in information storage and transmission [7].

### 39.1.2 History and key papers

A 1965 paper addressed the evolution of the genetic code [19], and two 1968 papers examined the origin of the genetic code [11] and the evolution of the genetic apparatus [12]. In 1971, a study analysed the self-organisation of matter and the evolution of biological macromolecules [17]. A co-evolution theory of the genetic code followed in 1975 [18].

In 1982, a 413 bp intervening sequence in *Tetrahymena thermophila* 26S rRNA excised itself, cyclised and ligated exons in vitro without proteins [13]. In 1983, ribonuclease P RNA moieties from *E. coli* (M1 RNA) and *B. subtilis* (P-RNA) cleaved tRNA precursors as true catalysts in vitro [14]. The proteins alone lacked activity [14]. In 1986, a paper on the origin of life and the RNA world appeared [10], alongside a model for RNA-catalysed RNA replication based on a shortened *T. thermophila* intervening sequence [21]. Later milestones included a 1999 study on the chemical aetiology of nucleic acid structure [20], the 2000 *Haloarcula marismortui* large ribosomal subunit structure lacking proteins at its peptide-bond active site [22], and a 2002 paper on error catastrophe and antiviral strategy [16].

## 39.2 What the theory predicts

### 39.2.1 Ribozymes can catalyse replication and metabolism

The RNA world hypothesis rests on the premise that some RNA sequences can catalyse RNA replication without protein enzymes [24, 25]. Such ribozymes use nucleoside triphosphates [24] to form 3′,5′-phosphodiester bonds [23]. They also extend primers accurately across general RNA templates [25]. To maintain heritable information across generations, an RNA polymerase ribozyme must copy structured functional RNAs, including itself, with high efficiency and fidelity [31], replicating genotypes and expressing phenotypes for Darwinian life [28].

Molecular cooperation among RNAs would facilitate early evolution [2]. The contemporary ribosome still retains an all-RNA peptide-bond active site [33]. Under non-enzymatic replication, the first heritable RNAs need not have improved replication; they could instead have been metabolic ribozymes or structural RNAs enhancing protocell survival or reproduction [78].

![Figure 39.5](../figures/ch39/fig39_5_rna_world_ribozyme_replication.png)

**Figure 39.5. The RNA world: dual informational and catalytic roles of RNA.** (a) In the RNA world hypothesis [1, 2, 10], a single RNA molecule performs both genotype and phenotype roles: its linear nucleotide sequence (A, U, G, C) encodes genetic information, while folding into a three-dimensional structure creates a catalytic ribozyme active site, as in self-splicing introns [13] and ribonuclease P [14]. In the modern DNA–RNA–protein world, this dual role is split into a division of labour that separates chemically stable DNA storage from protein enzyme catalysis, with RNA acting as an intermediary. (b) In a ribozyme-catalysed RNA replication cycle [1, 6], a folded ribozyme replicase binds a single-stranded RNA template and incorporates activated ribonucleotides (NTPs) by Watson–Crick base pairing (A–U, G–C) to extend a complementary strand in the 5′ → 3′ direction. After strand separation, the complementary strand acts as a template for a new copy of the original sequence; imperfect copying introduces heritable mutations that fuel molecular Darwinian selection. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [1, 2, 6, 10, 13, 14].

### 39.2.2 The error threshold limits genome length

Quasispecies theory describes RNA virus populations as mutant clouds of related variants [36, 37]. The virus ensemble itself can become the unit of selection [36]. That shift arises through complementation or interference among variants within a mutant spectrum [38].

The error threshold is the critical copying fidelity below which the fittest genotype deterministically disappears, limiting the genome length that selection can maintain [34]. Primordial replication must have been error-prone [34]. Early replicators are therefore thought to have been short [34]. Still, the threshold depends on the fitness surface (see Chapter 41): neutral and compensatory mutations can raise the phenotypic error threshold so that a functional phenotype persists [34]. Theoretical studies also examine multilevel selection and compartmentalisation for maintaining information [35], while experiments show RNA fragments forming cooperative networks that outgrow selfish cycles [40].

![Figure 39.1](../figures/ch39/fig39_1_quasispecies_error_catastrophe.png)

**Figure 39.1. Viral quasispecies, error catastrophe and fitness surfaces.** Panel (a) Schematic of a viral quasispecies as a mutant cloud clustered about a consensus genotype below the error threshold, contrasted with infectivity collapse when ribavirin pushes poliovirus across the threshold (a 9.7-fold increase in mutagenesis accompanying a 99.3% loss in genome infectivity). Panel (b) Conceptual comparison of single-nucleotide mutational fitness surfaces in poliovirus with the formal distinction between deterministic error catastrophe and ecological lethal mutagenesis. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch39_rna_world_figures.py`](../scripts/ch39_rna_world_figures.py).
Data source: [36, 64, 70, 136]; [NEEDS SOURCE: public dataset for this panel].

### 39.2.3 The code as a frozen accident, stereochemical or adaptive

The standard genetic code, which matches mRNA codons and cognate tRNAs [43] to amino acids [44], is nearly universal and non-random [44, 45]. Four hypotheses address its origin [44]. The frozen accident hypothesis holds that the code became fixed in a common ancestor, with later codon reassignments mostly precluded by deleterious effects [44] and by inhibition of horizontal gene transfer [45]. In the stereochemical theory, assignments reflect physicochemical affinity between amino acids and cognate codons or anticodons [44]. Coevolution theory links code structure to amino acid biosynthesis pathways [44]. Error-minimisation theory proposes that selection minimised the adverse effects of point mutations and translation errors [44], leaving erroneous codons synonymous or encoding chemically similar amino acids [41]. These mechanisms are not mutually exclusive [44, 47].

![Figure 39.2](../figures/ch39/fig39_2_genetic_code_error_tolerance.png)

**Figure 39.2. Error tolerance in the standard genetic code.** Panel (a) Standard codon table arranged by its four-column structure (second codon position), marking hydrophobic U-second-position codons and hydrophilic A-second-position codons. Panel (b) Comparison of single-base error costs in the natural code against random alternative codes under polar-requirement and translation-bias weightings, alongside partial-optimisation trajectories on a rugged fitness surface. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch39_rna_world_figures.py`](../scripts/ch39_rna_world_figures.py).
Data source: [41, 42, 43, 50]; [NEEDS SOURCE: public dataset for this panel].

## 39.3 Evidence for

### 39.3.1 Ribozyme ligase and polymerase experiments

In vitro selection from random-sequence RNA pools isolated ligase ribozymes forming 3′,5′-phosphodiester bonds 7 million times faster than the uncatalysed reaction [23]. Evolved polymerase ribozymes extended RNA primers using nucleoside triphosphates [24]. On templates, they added up to six mononucleotides with up to 1,000-fold higher efficiency for complementary than mismatched nucleotides [24], and up to 14 nucleotides on general templates (1088 of 1100 sequenced nucleotides matched) [25].

Recombining separate lineages yielded a polymerase ribozyme synthesising RNAs up to 95 nucleotides long, including an active hammerhead endonuclease ribozyme [26]. Two cross-replicating ligase ribozymes catalysed each other’s synthesis from four oligonucleotide substrates, amplifying exponentially [27]. Their doubling time was about 1 hour [27]. Later ribozymes amplified short RNAs [28], copied structured templates using triplets [29], and performed rolling-circle synthesis [55]. Others reverse-transcribed up to 32 deoxynucleotides [32] or synthesised long products in eutectic ice [57].

![Figure 39.3](../figures/ch39/published/kristoffersen2022_fig6.jpg)

**Figure 39.3.** Steps of a viroid-like replication cycle catalysed by RNA alone. (A) Illustration of the µHHz (−) and (+) strand. (B) Schematic illustration of RNA-catalysed viroid-like replication comprising RNA-catalysed rolling-circle synthesis (steps 1–3), resection (steps 4–5) and self-circularisation (steps 6–7), alongside (C–D) gel analysis of RNA-catalysed circularisation and replication products. Reproduced unchanged from Kristoffersen EL, Burman M, Noy A, Holliger P (2022) Rolling circle RNA synthesis catalyzed by RNA. *eLife* 11:e75186. https://doi.org/10.7554/eLife.75186 (Figure 6; PMC8937235). Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

### 39.3.2 The ribosome peptidyl transferase is RNA

The ribosome translates mRNA to protein [59]. The 2.4-angstrom crystal structure of the *Haloarcula marismortui* large subunit (2833 of 3045 nucleotides; 27 of 31 proteins) showed proteins everywhere on its surface except the peptide-bond active site [22]. Structures with substrate analogues established that the ribosome is a ribozyme [33]. Both analogues contact conserved domain V 23S rRNA residues exclusively, with no protein side-chain atoms closer than about 18 angstroms to the peptide bond being synthesised [33].

Around 90% of prokaryotic rRNA forms a universal common core [62]. That core was already finalised by the last universal common ancestor (LUCA), whereas Asgard archaea and eukaryotes later accreted rRNA [59]. Ribosomal proteins support a model in which proto-peptides bound rRNA and lengthened into globular domains [61]. tRNAs may have formed from ligated hairpin-like RNAs [63].

### 39.3.3 Viral quasispecies experiments

Treating poliovirus with ribavirin caused a 9.7-fold mutagenesis increase and a 99.3% loss in genome infectivity after one cycle, demonstrating error catastrophe [64]. Ribavirin passage selected a polymerase substitution (G64S) [66]. It conferred resistance via higher fidelity [66]. In animals, however, high-fidelity poliovirus generated less diversity, lost neurotropism and became attenuated, whereas chemical mutagenesis restored pathogenesis and showed complementation [65].

Nine coxsackievirus B3 mutator polymerase variants replicated normally in culture yet were attenuated in vivo [67]. Chikungunya and Sindbis virus mutators at residue 483 were likewise attenuated in mammalian and insect models [68]. Deep sequencing mapped poliovirus fitness surfaces (see Chapter 41) [70]. Engineering stop-mutation-prone codons attenuated coxsackievirus B3 and influenza A viruses [74]. Coronaviruses encode a 3′-to-5′ proofreading exoribonuclease (nsp14-ExoN): removing ExoN made CoVs up to 300-fold more sensitive to ribavirin and 5-fluorouracil, with a 16-fold mutation rise in 5-fluorouracil-treated SARS-CoV [75].

## 39.4 Evidence against, and difficulties

### 39.4.1 Ribozyme replicators are short and inaccurate

Creating a true RNA replicase that catalyses its own replication remains an experimental challenge [78]. Cross-replicating ligases assemble from four oligonucleotide substrates [27]. An evolved class I polymerase ribozyme did synthesise its ancestral class I ligase and complements from nucleoside triphosphates as three separate strands, yet disabling mutations left only a very small fraction of the assembled ligases catalytically active [31].

Similarly, while a higher-fidelity polymerase propagated a hammerhead ribozyme, a low-fidelity predecessor quickly lost function; autonomous evolution of polymerase-complexity enzymes still needs further fidelity gains [56]. RNA folding impedes copying of structured templates [29]. Duplex stability also hinders strand separation [55]. Comparative analysis of two mutagenised ribozymes indicates that a 0.999 per-digit copying fidelity raises the phenotypic error threshold well above 7,000 nucleotides, an order of magnitude more accurate than in vitro-generated polymerase ribozymes [34].

### 39.4.2 Prebiotic RNA synthesis is difficult

Four objections have been raised against the RNA world: RNA is too complex prebiotically, inherently unstable, rarely catalytic among long sequences and catalytically limited [5]. Direct assembly of ribonucleotides from free ribose and nucleobases also fails [80]. Ribose is hard to form selectively, purine addition to ribose is inefficient, and canonical pyrimidines do not add to ribose at all [80].

Simulated primitive-Earth experiments yield intractable mixtures. That result prompted proposals that another replicating molecule [4] or a simpler genetic system [8] preceded RNA, and that modern RNA components were replaced like “My Grandfather’s Axe” [85]. A review further indicates that completing chemical evolution requires at least eight mutually exclusive conditions (including reductive gas, alkaline pH, freezing and wet–dry cycles), pointing to connected dynamic environments instead of one setting [89]. Laboratory syntheses show chemical possibility under chosen conditions; they do not establish early-Earth history.

### 39.4.3 Optimality of the code is contested

How optimal the code looks depends on weighting. Weighting for translation biases leaves only 1 in every million random codes more efficient than the natural code [41]. Under unweighted polar-requirement comparisons, 0.02% of random codes perform better [42].

Exploring codon-series swaps on a rugged fitness surface (see Chapter 41) found numerous more robust codes, placing the standard code about halfway up a moderate-height local peak and suggesting partial optimisation halted by codon-reassignment costs [43]. A deterministic code–message coevolution model produced codes with substantial, though non-optimal, error correction [48]. Neutral expansion can reach comparable levels. In a neutral stepwise-addition model, 22% of codes under certain conditions matched or exceeded standard error minimisation, suggesting a neutral by-product of expansion [49]; a review similarly argues that error minimisation is likely a by-product of code expansion [45]. Other models invoke selection for protein diversity in a four-column code [50], selection of 20 amino acids covering chemistry space [52], or a de novo peptide–RNA partnership [51].

## 39.5 Status and reasoning

### 39.5.1 Status label and its reasons

Statement A is graded **Partly verified**. It holds that ribozymes can catalyse RNA replication chemistry. Independent in vitro experiments report ribozyme ligation [23], template polymerisation [24, 25], ribozyme synthesis [26, 28, 29] and hammerhead propagation [56], while structures establish an RNA peptidyl transferase [33]. However, no polymerase ribozyme replicates itself autonomously owing to fidelity limits [31, 56], and an RNA-first origin remains unresolved [4, 8].

Statement B is graded **Verified**. It states that RNA viruses behave as quasispecies near an error threshold. Independent mutagenesis and fidelity experiments in poliovirus [64, 65], coxsackievirus B3 [67], alphaviruses [68] and ExoN-deficient coronaviruses [75] show mutant-cloud effects or fitness loss. Theory nonetheless separates ecological lethal mutagenesis from error catastrophe [136].

Statement C is graded **Partly verified**. It states that the genetic code is non-random in error tolerance while its route remains open. Independent statistical tests find non-random single-base error tolerance [41, 42, 43], yet efficiency depends on weightings [41] and more robust random codes exist [43]. Neutral expansion can also match standard error minimisation [49], alongside coevolution [44], stereochemical [46] and peptide–RNA [51] proposals.

### 39.5.2 What would change the verdict

Current polymerases show improved amplification [28], processivity [30] and fidelity, yet autonomous evolution of polymerase-sized ribozymes still demands further fidelity gains [56]. Achieving continuous self-replication of a polymerase ribozyme from monomers would strengthen Statement A towards **Verified**. Other findings pull in the opposite direction. Synthetase symmetries motivate a de novo peptide–RNA partnership [51], and non-canonical RNA bases direct peptide growth on RNA [91]. Demonstrating a self-sustaining peptide–RNA system without ribozyme replicases would weaken the RNA-first framing.

Statement B has a clear falsification condition. Finding diverse RNA viruses that tolerate large mutation-rate increases without proofreading or fitness loss would challenge error-threshold generality. For Statement C, one scenario proposes experimentally testable amino-acid recognition by proto-tRNAs [45], while another posits reflexive peptide–RNA coding [51]. Experimental tests of these proposals could separate adaptive error minimisation from neutral expansion, stereochemistry and coevolution.

## 39.6 Plants, crops and grapevine

### 39.6.1 Viroids as RNA replicators in plants

Viroids are the smallest autonomous infectious nucleic acids [100]. These plant-infecting agents are single-stranded, circular, non-protein-coding RNAs [99] of roughly 250 to 430 nucleotides [106]. They replicate by rolling-circle mechanisms redirecting host DNA-dependent RNA polymerases [105] in nuclei (family *Pospiviroidae*, including potato spindle tuber viroid) or chloroplasts (family *Avsunviroidae*, including peach latent mosaic viroid and eggplant latent viroid) [99, 106, 109]. Some cleave intermediates via embedded hammerhead ribozymes [98, 105].

Viroids have been hypothesised as relics of a precellular RNA world [96, 97], whereas plant retrozymes (non-autonomous retrotransposons harbouring hammerhead ribozymes that produce circular RNAs) offer an alternative source [111]. Deep sequencing of grapevine small RNAs identified Grapevine latent viroid (GLVd) [101]. It initiated independent infection in grapevine seedlings [101]. Spontaneous mutation rates are 1/400 per site in chrysanthemum chlorotic mottle viroid [98] and 1/1,000 to 1/800 in eggplant latent viroid, compared with 1/7,000 to 1/3,800 in potato spindle tuber viroid [109]. Surveys also uncovered viroid-like circular RNAs [103], fungal ambiviruses [104] and bacterial-hosted obelisks [102].

### 39.6.2 Plant RNA viruses as quasispecies

Plant viruses cause economic losses [119]. Viral population structure can explain host-resistance breakdown and host shifting [116]. In tobacco mosaic virus and cucumber mosaic virus, quasispecies cloud size remained constant on one host but shifted to new host-associated levels after host transfer, indicating control by host–virus interactions [117].

In tobacco etch virus, estimating recombination within coinfected cells gave 3.427 × 10⁻⁵ recombination events per nucleotide site per generation (similar to its mutation rate), compared with 7.762 × 10⁻⁸ assuming population-wide recombination [121]. Narrow genetic bottlenecks during transmission and within-host spread occur regularly in multicellular hosts [122], and five fitness barriers impede alternative gene orders in a positive-strand RNA virus [123]. Viruses in wild plants are usually asymptomatic [124] and can be mutualists [118, 124]. High-throughput sequencing expands plant virome surveillance [119, 120], though experimental quasispecies data for grapevine RNA viruses are lacking [NEEDS SOURCE: quasispecies diversity studies of grapevine RNA viruses].

## 39.7 How to test it with public data

### 39.7.1 Data

Petabase-scale searching of 5.7 million samples (10.2 petabases) via Serratus detected well over 10⁵ novel RNA viruses from the RNA-dependent RNA polymerase gene [125]. The project also established a free database [125]. Mining 5,131 metatranscriptomes and 1,344 plant transcriptomes yielded 11,378 viroid-like circular RNAs in 4,409 species-level clusters [103]. Global surveys identified 29,959 distinct obelisks (90% identity), including in roughly 7% (29/440) of stool and roughly 50% (17/32) of oral human metatranscriptomes [102].

Bioinformatic searches also identified nearly 2,700 twister ribozymes [113] and the bacterial classes twister sister, pistol and hatchet [114]. The SEREB database supplies cross-validated rRNA sequences across known phyla [62]. Viral mutation resources include a dataset for 23 viruses [132], serially passaged poliovirus deep sequencing [70] and in vivo HIV-1 peripheral blood mononuclear cell and plasma sequences [127].

### 39.7.2 Tools

Infernal 1.1 builds covariance models (probabilistic profiles of RNA sequence and secondary structure) from structurally annotated alignments to search sequence databases [126]. It uses profile hidden Markov model filters [126]. Those filters give roughly 100-fold acceleration over its previous version and roughly 10,000-fold over unfiltered searches [126].

MAFFT version 7 performs multiple sequence alignment with sequence-addition, direction-adjustment, constrained and parallel options [129], and IQ-TREE 2 performs maximum-likelihood phylogenetic inference with sequence-evolution models [130]. Serratus provides cloud-based petabase-scale alignment for viral discovery [125]. Written in C++, PFOR2 runs 3 to 8 times faster than PFOR and identifies replicating circular RNAs from small or long RNA sequencing without homology assumptions [101]. For RNA-seq count data, DESeq2 uses shrinkage estimation for dispersions and fold changes [128]. Within-host viral sequencing methods measure diversity across scales [131].

### 39.7.3 Analysis

Curated rates give 10⁻⁸ to 10⁻⁶ substitutions per nucleotide per cell infection (s/n/c) for DNA viruses and 10⁻⁶ to 10⁻⁴ s/n/c for RNA viruses [132]. Substitutions are four times more common than indels [132]. Rates also show an apparent negative correlation with genome size [132, 137]. In infections and purified polymerases, RNA virus copying errors range from 10⁻³ to 10⁻⁶ per nucleotide incorporated [135].

HIV-1 premature stop codons in peripheral blood mononuclear cells gave (4.1 ± 1.7) × 10⁻³ mutations per base per cell (98% host A3 deaminases, 2% reverse transcriptase), with plasma sequences 44 times lower [127]. Lethal-mutation methods also measured viroid rates [98, 109]. Error-reduced deep sequencing quantified poliovirus single-nucleotide fitness values [70]. Evolutionary rates rise linearly in slow-mutating viruses but plateau in fast-mutating viruses, consistent with a deleterious-mutation speed limit (compare Chapter 18) [133].

### 39.7.4 What would break the framework

Error-threshold theory predicts that copying fidelity limits genome length [34], while coronavirus proofreading maintains large RNA genomes [135]. Stable high-mutation replication in large RNA viruses lacking proofreading would challenge these limits. Under lethal-mutagenesis theory, fewer than one infectious progeny per cell on average suffices for extinction [136]. Persistence below that threshold would refute the model. Experimentally, mutagenesis reduces poliovirus infectivity [64], mutators attenuate coxsackievirus B3 in vivo [67], and stop-mutation-prone codons attenuate coxsackievirus B3 and influenza A [74]. If such perturbations failed to reduce viral fitness, core predictions would break.

## 39.8 Recent discoveries, 2015–2026

### 39.8.1 Prebiotic nucleotide chemistry

A 2009 synthesis showed that activated pyrimidine ribonucleotides can form from cyanamide, cyanoacetylene, glycolaldehyde, glyceraldehyde and inorganic phosphate via arabinose amino-oxazoline and anhydronucleoside intermediates [80]. That pathway bypasses free ribose [80].

In 2015, ultraviolet-driven reductive homologation of hydrogen cyanide with hydrogen sulphide and Cu(I)–Cu(II) photoredox cycling yielded precursors of ribonucleotides, amino acids and lipids together [81]. A strictly regioselective pathway followed in 2016 [82]. It formed purine nucleosides (A and G) in high yield [82]. In 2019, an abiotic scheme using hydroxylamine or hydroxylamine disulfonate and wet–dry cycles accumulated both purine and pyrimidine RNA nucleoside mono- and diphosphates in one pot [83]. By 2020, pyrimidine ribonucleoside intermediates also yielded stereo-, regio- and furanosyl-selective deoxyadenosine and deoxyinosine alongside cytidine and uridine, supporting possible prebiotic coexistence of RNA and DNA nucleosides [84].

Electric discharges and laser plasma impacts in an NH₃–CO–H₂O reducing atmosphere produced RNA nucleobases via formamide [88], and flow chemistry achieved uninterrupted multistep synthesis of 2-aminooxazole [138]. Proposed settings include warm little ponds [87], volcanic hot springs with wet–dry cycles [139] and mineral-guided post-impact paths [86]. Protometabolic chemistry also progressed. Ferrous iron drove pyruvate and glyoxylate to form 9 of 11 Krebs-cycle intermediates (including all 5 universal precursors), plus four amino acids with hydroxylamine and metallic iron [141]. At 100 °C, greigite, magnetite and awaruite catalysed CO₂ fixation with H₂ to formate (up to 200 mM), acetate (up to 100 µM), pyruvate (up to 10 µM), methanol (up to 100 µM) and methane [140]. Metabolic analyses also identified reflexively autocatalytic food-generated networks, suggesting that autocatalytic networks preceded RNA and proteins [142].

![Figure 39.4](../figures/ch39/fig39_4_prebiotic_chemistry_ribozymes.png)

**Figure 39.4. From prebiotic nucleotide chemistry to protocell copying and evolved polymerase ribozymes.** Panel (a) Unified prebiotic pathways from simple feedstocks to purine and pyrimidine ribonucleotides and coexisting purine deoxyribonucleosides under cyanosulfidic or wet–dry regimes. Panel (b) Non-enzymatic template copying via imidazolium-bridged dinucleotides and helper oligomers inside citrate-chelated fatty acid or oleic acid/phospholipid blended vesicles. Panel (c) Milestones in directed evolution of RNA polymerase ribozymes, including triplet-based segment synthesis, rolling-circle synthesis and high-fidelity propagation of a hammerhead ribozyme. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/ch39_rna_world_figures.py`](../scripts/ch39_rna_world_figures.py).
Data source: [29, 55, 56, 81, 83, 84, 144, 148, 150]; [NEEDS SOURCE: public dataset for this panel].

### 39.8.2 Non-enzymatic copying inside model protocells

Protocell experiments in 2013 showed that magnesium chelators, including citrate, isocitrate and oxalate, stabilise fatty acid vesicles in Mg²⁺ while permitting Mg²⁺-dependent non-enzymatic RNA synthesis [92]. They also protect RNA from degradation [92].

In 2016, short 5′-activated oligonucleotides catalysed one-pot primer extension across mixed-sequence four-letter templates, enabling bead-immobilised synthesis of part of an active hammerhead ribozyme [143]. Kinetic and NMR studies showed that 5′-phosphoryl-2-methylimidazole-activated monomers form a highly reactive imidazolium-bridged dinucleotide intermediate [144]. That intermediate binds templates before primer attack [144]. Activation with 2-aminoimidazole in 2017 accelerated monomer addition and trimer-assisted copying of mixed-sequence templates [145]. In 2018, citrate-chelated Mg²⁺ increased fatty acid membrane permeability to short oligomers up to tetramers (enhanced by elevated temperature), enabling non-enzymatic copying of four-letter RNA templates inside vesicles [148].

Non-enzymatic ligation of 3′-amino-modified tetranucleotides with an N-alkyl imidazole catalyst copied RNA templates and assembled long oligonucleotides inside vesicles [146]. Freeze–thaw cycles assembled RNA polymerase ribozymes from oligomers no longer than 30 nucleotides without external activation [153]. In the virtual circular genome (VCG) model, protocell genomes consist of short oligonucleotides mapping to both strands of a circular sequence [147]. Tests of a 12-nucleotide VCG (all 247 oligomers of lengths 2 to 12) showed prolonged equilibration [93]. Continuous extension required temperature fluctuations and in situ activation [93]. Cationic amphipathic peptides as short as three amino acids localise RNA to phospholipid and fatty acid membranes [149]. Oleic acid/phospholipid blended vesicles combine Mg²⁺ stability with nucleotide permeability, supporting non-enzymatic RNA replication and ribosomal translation [150].

### 39.8.3 Evolved polymerase ribozymes

In 2016, an evolved RNA polymerase ribozyme synthesised structured functional RNAs (including aptamers and ribozymes) and replicated short RNA sequences in a protein-free form of PCR [28]. In 2017, an evolved polymerase ribozyme also functioned as a reverse transcriptase [32]. It incorporated all four dNTPs up to 32 deoxynucleotides [32].

In 2018, a heterodimeric triplet polymerase ribozyme used trinucleotide triphosphates that cooperatively unravelled stable RNA secondary structures, supporting primer-free, bidirectional synthesis and copying its own catalytic subunit’s plus and minus strands in segments [29]. Those segments assembled into an active ribozyme [29]. In 2020, an evolved class I polymerase synthesised its ancestral class I ligase and complements from nucleoside triphosphates as three strands, yet disabling mutations left only a very small fraction active, indicating that fidelity impedes self-sustained RNA evolution [31].

In 2021, a promoter-based polymerase ribozyme clamped onto templates to increase processivity [30], while directed evolution revealed tertiary structural remodelling in a polymerase catalytic core escaping an apparent local fitness optimum [54]. A triplet polymerase reported in 2022 performed rolling-circle synthesis yielding concatemers and copied a self-cleaving, re-circularising hammerhead ribozyme [55]. In 2024, a higher-fidelity polymerase propagated a hammerhead ribozyme through repeated cycles of reciprocal synthesis and selection, evolving higher-fitness variants (improved replicability with slightly lower cleavage activity) [56]. A low-fidelity predecessor quickly lost function [56]. Separately, lysine decapeptides enabled ribozyme synthesis at near-physiological Mg²⁺ (≥1 mM) inside protocells [154]. RNA–protein replicators diversified into host–parasite ecosystems [155], and a self-encoded RNA replicase evolved into a five-lineage cooperative network [79].

## 39.9 Common mistakes

1. Neither prebiotic synthesis nor in vitro ribozymes prove how life began. Whether life began with RNA or an earlier replicating system remains unsolved [4, 8].
2. Viral lethal mutagenesis is distinct from Eigen’s error catastrophe. Lethal-mutagenesis extinction depends on both mutation rate and infectious progeny per cell, with no runaway genetic signature separating declining from stable populations [136].
3. Assuming all RNA viruses lack proofreading or hold a fixed quasispecies cloud size contradicts observation. Coronaviruses encode a 3′-to-5′ exoribonuclease (nsp14-ExoN) [77]. It provides proofreading and mutagen resistance [75], while cloud size in tobacco mosaic virus and cucumber mosaic virus varies with host [117].
4. Concluding that error-minimisation selection alone made the standard genetic code globally optimal does not hold up. Fitness-surface analyses place the code on the slope of a moderate-height local peak [43]. Neutral stepwise expansion can match or exceed its error minimisation [49].
5. Treating viroids as confirmed RNA world relics goes beyond current evidence. Viroid traits resemble candidate primitive replicons [96, 97], yet plant retrozymes provide an alternative candidate source for circular RNA plant pathogens [111].

## 39.10 Open questions

### 39.10.1 Can RNA replicate itself with enough fidelity?

Strong reasons suggest an RNA-based era preceded DNA and protein life [1]. Yet autonomous self-replication remains unachieved [31, 56]. Evolved polymerase ribozymes still cannot replicate complex RNAs of their own size without disabling mutations [31, 56].

Evolved ribozymes have nonetheless gained substantial capabilities. Some amplify short RNAs [28] or copy structured templates and segments of their catalytic subunit with triplets [29]. Others catalyse rolling-circle synthesis of a circular hammerhead ribozyme [55] and clamp onto promoters for processivity [30]. Directed evolution has also remodelled active-site tertiary structure [54], while another variant propagates and evolves a hammerhead ribozyme with improved fidelity [56]. Comparative analysis of two mutagenised ribozymes suggests that neutral and compensatory mutations raise the phenotypic error threshold above 7,000 nucleotides at 0.999 copying fidelity per digit per replication [34], while a self-encoded RNA replicase evolved into a five-lineage cooperative network [79]. Combining higher fidelity, processivity and strand separation within one ribozyme, and testing continuous autonomous replication of its full sequence, could clarify how far protein-free RNA replication can go.

### 39.10.2 How did the genetic code arise?

The origin of translation poses a catch-22. High fidelity depends on complex RNAs and proteins that could not evolve without accurate translation [53]. Code-origin hypotheses therefore remain unresolved [44, 47].

Across 337 RNA binding sites for 8 amino acids (18,551 nucleotides), cognate codons (P ≈ 5.3 × 10⁻⁴⁵) and anticodons (P ≈ 2.1 × 10⁻⁴⁶) were enriched, suggesting a stereochemical era for about 75% of amino acids but about 21% of codons [46]. The 20 encoded amino acids cover chemistry space better than random sets drawn from 1,913 alternatives [52], while other models invoke partial optimisation [43] or four-column protein-diversity selection [50]. Synthetase phylogenies support late tryptophan addition after TyrRS–TrpRS divergence [156], radiation from class IIA GlyRS [157], or opposite-strand peptide–RNA coding [51]. One scenario proposes experimentally testable proto-tRNA amino-acid recognition [45]. Testing such recognition and building coupled synthetic replication–translation systems could resolve how stereochemistry, coevolution, expansion and selection produced the code.

### 39.10.3 Was there a pre-RNA world?

Unsolved problems in prebiotic RNA origin leave open whether life began with RNA or an earlier system [8, 85]. Electric discharges and cyanide reactions yield peptide nucleic acid (PNA) components, including N-(2-aminoethyl)glycine [158]. Four-carbon threofuranosyl nucleic acid (TNA) cross-pairs with RNA and DNA [159]. Engineered enzymes transcribe DNA to and from synthetic polymers (HNA, CeNA, LNA and TNA) [160].

Metabolism-first models link alkaline hydrothermal vents to the Wood–Ljungdahl pathway [161] and natural proton gradients [162], alongside ferrous-iron Krebs-cycle analogues [141], mineral-catalysed CO₂ fixation [140] and autocatalytic networks [142]. LUCA reconstructions infer an anaerobic, H₂-dependent organism [94], specifically an acetogen living roughly 4.2 Ga with a genome of at least 2.5 Mb [95]. Warm-pond [87] and chemical-evolution [90] models explore routes towards RNA. Testing continuous geochemical synthesis of alternative backbones and experimental genetic takeover into RNA could settle whether RNA had chemical predecessors.

### 39.10.4 How did RNA and peptides co-evolve?

How early systems advanced to coupled nucleic-acid–protein biology remains open [91, 164]. Wet–dry cycles with α-hydroxy acids and α-amino acids form depsipeptides enriched in amide linkages [165]. Non-canonical nucleobases in tRNAs and rRNAs mediate peptide growth directly on RNA, creating peptide-decorated RNA chimeras [91].

Lysine-rich or ribosomal-core peptides enhance RNA polymerase ribozyme activity at near-physiological Mg²⁺ inside protocells [154], while short ornithine-containing peptides transition from phase separation to specific double-stranded DNA binding [166]. Ribosomal structures indicate that unstructured proto-peptides near the peptidyl transferase centre lengthened into folded domains alongside exit-tunnel maturation [59, 61, 167], and 40 conserved fragments across ancient non-homologous folds are enriched for nucleic-acid and iron–sulphur binding [168]. Opposite-strand synthetase coding motivates a reciprocal peptide–RNA partnership [163]. An RNA-world model invokes early nonspecific chaperones [15]. Experimental systems coupling RNA-templated peptide synthesis to RNA replication fidelity and folding would clarify how and when RNA–peptide coevolution began.

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 39.6](../figures/external/P_james_watson_1960.jpg)

**Figure 39.6.** James D. Watson, 1960. Newspaper Enterprise Association; Library of Congress. Source: Wikimedia Commons. Licence: Public domain.

![Figure 39.7](../figures/external/P_mccarty_crick_watson.jpg)

**Figure 39.7.** Maclyn McCarty with Francis Crick and James D. Watson. Photo: Marjorie McCarty; from Lederberg J, Gotschlich EC (2005) *PLoS Biology* 3:e341, https://doi.org/10.1371/journal.pbio.0030341. Source: Wikimedia Commons. Licence: CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/).

## References

[1] Joyce GF (2002) The antiquity of RNA-based evolution. *Nature* 418:214-221. https://doi.org/10.1038/418214a
[2] Higgs PG, Lehman N (2015) The RNA World: molecular cooperation at the origins of life. *Nature Reviews Genetics* 16:7-17. https://doi.org/10.1038/nrg3841
[3] Pressman A, Blanco C, Chen IA (2015) The RNA World as a Model System to Study the Origin of Life. *Current Biology* 25:R953-R963. https://doi.org/10.1016/j.cub.2015.06.016
[4] Robertson MP, Joyce GF (2012) The Origins of the RNA World. *Cold Spring Harbor Perspectives in Biology* 4:a003608. https://doi.org/10.1101/cshperspect.a003608
[5] Bernhardt HS (2012) The RNA world hypothesis: the worst theory of the early evolution of life (except for all the others)a. *Biology Direct* 7:23. https://doi.org/10.1186/1745-6150-7-23
[6] Joyce GF, Szostak JW (2018) Protocells and RNA Self-Replication. *Cold Spring Harbor Perspectives in Biology* 10:a034801. https://doi.org/10.1101/cshperspect.a034801
[7] Szathmáry E, Smith JM (1995) The major evolutionary transitions. *Nature* 374:227-232. https://doi.org/10.1038/374227a0
[8] Leslie E. O (2004) Prebiotic Chemistry and the Origin of the RNA World. *Critical Reviews in Biochemistry and Molecular Biology* 39:99-123. https://doi.org/10.1080/10409230490460765
[10] Gilbert W (1986) Origin of life: The RNA world. *Nature* 319:618. https://doi.org/10.1038/319618a0
[11] Crick FHC (1968) The origin of the genetic code. *Journal of Molecular Biology* 38:367-379. https://doi.org/10.1016/0022-2836(68)90392-6
[12] Orgel LE (1968) Evolution of the genetic apparatus. *Journal of Molecular Biology* 38:381-393. https://doi.org/10.1016/0022-2836(68)90393-8
[13] Kruger K, Grabowski PJ, Zaug AJ, et al. (1982) Self-splicing RNA: Autoexcision and autocyclization of the ribosomal RNA intervening sequence of tetrahymena. *Cell* 31:147-157. https://doi.org/10.1016/0092-8674(82)90414-7
[14] Guerrier-Takada C, Gardiner K, Marsh T, et al. (1983) The RNA moiety of ribonuclease P is the catalytic subunit of the enzyme. *Cell* 35:849-857. https://doi.org/10.1016/0092-8674(83)90117-4
[15] Poole AM, Jeffares DC, Penny D (1998) The Path from the RNA World. *Journal of Molecular Evolution* 46:1-17. https://doi.org/10.1007/pl00006275
[16] Eigen M (2002) Error catastrophe and antiviral strategy. *Proceedings of the National Academy of Sciences* 99:13374-13376. https://doi.org/10.1073/pnas.212514799
[17] Eigen M (1971) Selforganization of matter and the evolution of biological macromolecules. *Die Naturwissenschaften* 58:465-523. https://doi.org/10.1007/bf00623322
[18] Wong JTF (1975) A Co-Evolution Theory of the Genetic Code. *Proceedings of the National Academy of Sciences* 72:1909-1912. https://doi.org/10.1073/pnas.72.5.1909
[19] Woese CR (1965) On the evolution of the genetic code. *Proceedings of the National Academy of Sciences* 54:1546-1552. https://doi.org/10.1073/pnas.54.6.1546
[20] Eschenmoser A (1999) Chemical Etiology of Nucleic Acid Structure. *Science* 284:2118-2124. https://doi.org/10.1126/science.284.5423.2118
[21] Cech TR (1986) A model for the RNA-catalyzed replication of RNA. *Proceedings of the National Academy of Sciences* 83:4360-4363. https://doi.org/10.1073/pnas.83.12.4360
[22] Ban N, Nissen P, Hansen J, et al. (2000) The Complete Atomic Structure of the Large Ribosomal Subunit at 2.4 Å Resolution. *Science* 289:905-920. https://doi.org/10.1126/science.289.5481.905
[23] Bartel DP, Szostak JW (1993) Isolation of New Ribozymes from a Large Pool of Random Sequences. *Science* 261:1411-1418. https://doi.org/10.1126/science.7690155
[24] Ekland EH, Bartel DP (1996) RNA-catalysed RNA polymerization using nucleoside triphosphates. *Nature* 382:373-376. https://doi.org/10.1038/382373a0
[25] Johnston WK, Unrau PJ, Lawrence MS, et al. (2001) RNA-Catalyzed RNA Polymerization: Accurate and General RNA-Templated Primer Extension. *Science* 292:1319-1325. https://doi.org/10.1126/science.1060786
[26] Wochner A, Attwater J, Coulson A, et al. (2011) Ribozyme-Catalyzed Transcription of an Active Ribozyme. *Science* 332:209-212. https://doi.org/10.1126/science.1200752
[27] Lincoln TA, Joyce GF (2009) Self-Sustained Replication of an RNA Enzyme. *Science* 323:1229-1232. https://doi.org/10.1126/science.1167856
[28] Horning DP, Joyce GF (2016) Amplification of RNA by an RNA polymerase ribozyme. *Proceedings of the National Academy of Sciences* 113:9786-9791. https://doi.org/10.1073/pnas.1610103113
[29] Attwater J, Raguram A, Morgunov AS, et al. (2018) Ribozyme-catalysed RNA synthesis using triplet building blocks. *eLife* 7:e35255. https://doi.org/10.7554/elife.35255
[30] Cojocaru R, Unrau PJ (2021) Processive RNA polymerization and promoter recognition in an RNA World. *Science* 371:1225-1232. https://doi.org/10.1126/science.abd9191
[31] Tjhung KF, Shokhirev MN, Horning DP, et al. (2020) An RNA polymerase ribozyme that synthesizes its own ancestor. *Proceedings of the National Academy of Sciences* 117:2906-2913. https://doi.org/10.1073/pnas.1914282117
[32] Samanta B, Joyce GF (2017) A reverse transcriptase ribozyme. *eLife* 6:e31153. https://doi.org/10.7554/elife.31153
[33] Nissen P, Hansen J, Ban N, et al. (2000) The Structural Basis of Ribosome Activity in Peptide Bond Synthesis. *Science* 289:920-930. https://doi.org/10.1126/science.289.5481.920
[34] Kun Á, Santos M, Szathmáry E (2005) Real ribozymes suggest a relaxed error threshold. *Nature Genetics* 37:1008-1011. https://doi.org/10.1038/ng1621
[35] Takeuchi N, Hogeweg P (2012) Evolutionary dynamics of RNA-like replicator systems: A bioinformatic approach to the origin of life. *Physics of Life Reviews* 9:219-263. https://doi.org/10.1016/j.plrev.2012.06.001
[36] Domingo E, Sheldon J, Perales C (2012) Viral Quasispecies Evolution. *Microbiology and Molecular Biology Reviews* 76:159-216. https://doi.org/10.1128/mmbr.05023-11
[37] Lauring AS, Andino R (2010) Quasispecies Theory and the Behavior of RNA Viruses. *PLoS Pathogens* 6:e1001005. https://doi.org/10.1371/journal.ppat.1001005
[38] Andino R, Domingo E (2015) Viral quasispecies. *Virology* 479-480:46-51. https://doi.org/10.1016/j.virol.2015.03.022
[40] Vaidya N, Manapat ML, Chen IA, et al. (2012) Spontaneous network formation among cooperative RNA replicators. *Nature* 491:72-77. https://doi.org/10.1038/nature11549
[41] Freeland SJ, Hurst LD (1998) The Genetic Code Is One in a Million. *Journal of Molecular Evolution* 47:238-248. https://doi.org/10.1007/pl00006381
[42] Haig D, Hurst LD (1991) A quantitative measure of error minimization in the genetic code. *Journal of Molecular Evolution* 33:412-417. https://doi.org/10.1007/bf02103132
[43] Novozhilov AS, Wolf YI, Koonin EV (2007) Evolution of the genetic code: partial optimization of a random code for robustness to translation error in a rugged fitness landscape. *Biology Direct* 2:24. https://doi.org/10.1186/1745-6150-2-24
[44] Koonin EV, Novozhilov AS (2009) Origin and evolution of the genetic code: The universal enigma. *IUBMB Life* 61:99-111. https://doi.org/10.1002/iub.146
[45] Koonin EV, Novozhilov AS (2017) Origin and Evolution of the Universal Genetic Code. *Annual Review of Genetics* 51:45-62. https://doi.org/10.1146/annurev-genet-120116-024713
[46] Yarus M, Widmann JJ, Knight R (2009) RNA–Amino Acid Binding: A Stereochemical Era for the Genetic Code. *Journal of Molecular Evolution* 69:406-429. https://doi.org/10.1007/s00239-009-9270-1
[47] Knight RD, Freeland SJ, Landweber LF (1999) Selection, history and chemistry: the three faces of the genetic code. *Trends in Biochemical Sciences* 24:241-247. https://doi.org/10.1016/s0968-0004(99)01392-4
[48] Ardell DH, Sella G (2002) No accident: genetic codes freeze in error–correcting patterns of the standard genetic code. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences* 357:1625-1642. https://doi.org/10.1098/rstb.2002.1071
[49] Massey SE (2008) A Neutral Origin for Error Minimization in the Genetic Code. *Journal of Molecular Evolution* 67:510-516. https://doi.org/10.1007/s00239-008-9167-4
[50] Higgs PG (2009) A four-column theory for the origin of the genetic code: tracing the evolutionary pathways that gave rise to an optimized code. *Biology Direct* 4:16. https://doi.org/10.1186/1745-6150-4-16
[51] Carter CW, Wills PR (2018) Interdependence, Reflexivity, Fidelity, Impedance Matching, and the Evolution of Genetic Coding. *Molecular Biology and Evolution* 35:269-286. https://doi.org/10.1093/molbev/msx265
[52] Ilardo M, Meringer M, Freeland S, et al. (2015) Extraordinarily Adaptive Properties of the Genetically Encoded Amino Acids. *Scientific Reports* 5:9414. https://doi.org/10.1038/srep09414
[53] Wolf YI, Koonin EV (2007) On the origin of the translation system and the genetic code in the RNA world by means of natural selection, exaptation, and subfunctionalization. *Biology Direct* 2:14. https://doi.org/10.1186/1745-6150-2-14
[54] Portillo X, Huang YT, Breaker RR, et al. (2021) Witnessing the structural evolution of an RNA enzyme. *eLife* 10:e71557. https://doi.org/10.7554/elife.71557
[55] Kristoffersen EL, Burman M, Noy A, et al. (2022) Rolling circle RNA synthesis catalyzed by RNA. *eLife* 11:e75186. https://doi.org/10.7554/elife.75186
[56] Papastavrou N, Horning DP, Joyce GF (2024) RNA-catalyzed evolution of catalytic RNA. *Proceedings of the National Academy of Sciences* 121:e2321592121. https://doi.org/10.1073/pnas.2321592121
[57] Attwater J, Wochner A, Pinheiro VB, et al. (2010) Ice as a protocellular medium for RNA replication. *Nature Communications* 1:76. https://doi.org/10.1038/ncomms1076
[59] Bowman JC, Petrov AS, Frenkel-Pinter M, et al. (2020) Root of the Tree: The Significance, Evolution, and Origins of the Ribosome. *Chemical Reviews* 120:4848-4878. https://doi.org/10.1021/acs.chemrev.9b00742
[61] Kovacs NA, Petrov AS, Lanier KA, et al. (2017) Frozen in Time: The History of Proteins. *Molecular Biology and Evolution* 34:1252-1260. https://doi.org/10.1093/molbev/msx086
[62] Bernier CR, Petrov AS, Kovacs NA, et al. (2018) Translation: The Universal Structural Core of Life. *Molecular Biology and Evolution* 35:2065-2076. https://doi.org/10.1093/molbev/msy101
[63] Tamura K (2015) Origins and Early Evolution of the tRNA Molecule. *Life* 5:1687-1699. https://doi.org/10.3390/life5041687
[64] Crotty S, Cameron CE, Andino R (2001) RNA virus error catastrophe: Direct molecular test by using ribavirin. *Proceedings of the National Academy of Sciences* 98:6895-6900. https://doi.org/10.1073/pnas.111085598
[65] Vignuzzi M, Stone JK, Arnold JJ, et al. (2006) Quasispecies diversity determines pathogenesis through cooperative interactions in a viral population. *Nature* 439:344-348. https://doi.org/10.1038/nature04388
[66] Pfeiffer JK, Kirkegaard K (2003) A single mutation in poliovirus RNA-dependent RNA polymerase confers resistance to mutagenic nucleotide analogs via increased fidelity. *Proceedings of the National Academy of Sciences* 100:7289-7294. https://doi.org/10.1073/pnas.1232294100
[67] Gnädig NF, Beaucourt S, Campagnola G, et al. (2012) Coxsackievirus B3 mutator strains are attenuated in vivo. *Proceedings of the National Academy of Sciences* 109:E2294-E2303. https://doi.org/10.1073/pnas.1204022109
[68] Rozen-Gagnon K, Stapleford KA, Mongelli V, et al. (2014) Alphavirus Mutator Variants Present Host-Specific Defects and Attenuation in Mammalian and Insect Models. *PLoS Pathogens* 10:e1003877. https://doi.org/10.1371/journal.ppat.1003877
[70] Acevedo A, Brodsky L, Andino R (2014) Mutational and fitness landscapes of an RNA virus revealed through population sequencing. *Nature* 505:686-690. https://doi.org/10.1038/nature12861
[74] Moratorio G, Henningsson R, Barbezange C, et al. (2017) Attenuation of RNA viruses by redirecting their evolution in sequence space. *Nature Microbiology* 2:17088. https://doi.org/10.1038/nmicrobiol.2017.88
[75] Smith EC, Blanc H, Vignuzzi M, et al. (2013) Coronaviruses Lacking Exoribonuclease Activity Are Susceptible to Lethal Mutagenesis: Evidence for Proofreading and Potential Therapeutics. *PLoS Pathogens* 9:e1003565. https://doi.org/10.1371/journal.ppat.1003565
[77] Minskaia E, Hertzig T, Gorbalenya AE, et al. (2006) Discovery of an RNA virus 3′→5′ exoribonuclease that is critically involved in coronavirus RNA synthesis. *Proceedings of the National Academy of Sciences* 103:5108-5113. https://doi.org/10.1073/pnas.0508200103
[78] Szostak JW (2012) The eightfold path to non-enzymatic RNA replication. *Journal of Systems Chemistry* 3:2. https://doi.org/10.1186/1759-2208-3-2
[79] Mizuuchi R, Furubayashi T, Ichihashi N (2022) Evolutionary transition from a single RNA replicator to a multiple replicator network. *Nature Communications* 13:1460. https://doi.org/10.1038/s41467-022-29113-x
[80] Powner MW, Gerland B, Sutherland JD (2009) Synthesis of activated pyrimidine ribonucleotides in prebiotically plausible conditions. *Nature* 459:239-242. https://doi.org/10.1038/nature08013
[81] Patel BH, Percivalle C, Ritson DJ, et al. (2015) Common origins of RNA, protein and lipid precursors in a cyanosulfidic protometabolism. *Nature Chemistry* 7:301-307. https://doi.org/10.1038/nchem.2202
[82] Becker S, Thoma I, Deutsch A, et al. (2016) A high-yielding, strictly regioselective prebiotic purine nucleoside formation pathway. *Science* 352:833-836. https://doi.org/10.1126/science.aad2808
[83] Becker S, Feldmann J, Wiedemann S, et al. (2019) Unified prebiotically plausible synthesis of pyrimidine and purine RNA ribonucleotides. *Science* 366:76-82. https://doi.org/10.1126/science.aax2747
[84] Xu J, Chmela V, Green NJ, et al. (2020) Selective prebiotic formation of RNA pyrimidine and DNA purine nucleosides. *Nature* 582:60-66. https://doi.org/10.1038/s41586-020-2330-9
[85] Hud NV, Cafferty BJ, Krishnamurthy R, et al. (2013) The Origin of RNA and “My Grandfather’s Axe”. *Chemistry & Biology* 20:466-474. https://doi.org/10.1016/j.chembiol.2013.03.012
[86] Benner SA, Bell EA, Biondi E, et al. (2020) When Did Life Likely Emerge on Earth in an RNA‐First Process? *ChemSystemsChem* 2:e2000009. https://doi.org/10.1002/syst.202000009
[87] Pearce BKD, Pudritz RE, Semenov DA, et al. (2017) Origin of the RNA world: The fate of nucleobases in warm little ponds. *Proceedings of the National Academy of Sciences* 114:11327-11332. https://doi.org/10.1073/pnas.1710339114
[88] Ferus M, Pietrucci F, Saitta AM, et al. (2017) Formation of nucleobases in a Miller–Urey reducing atmosphere. *Proceedings of the National Academy of Sciences* 114:4306-4311. https://doi.org/10.1073/pnas.1700010114
[89] Kitadai N, Maruyama S (2018) Origins of building blocks of life: A review. *Geoscience Frontiers* 9:1117-1153. https://doi.org/10.1016/j.gsf.2017.07.007
[90] Higgs PG (2017) Chemical Evolution and the Evolutionary Definition of Life. *Journal of Molecular Evolution* 84:225-235. https://doi.org/10.1007/s00239-017-9799-3
[91] Müller F, Escobar L, Xu F, et al. (2022) A prebiotically plausible scenario of an RNA–peptide world. *Nature* 605:279-284. https://doi.org/10.1038/s41586-022-04676-3
[92] Adamala K, Szostak JW (2013) Nonenzymatic Template-Directed RNA Synthesis Inside Model Protocells. *Science* 342:1098-1100. https://doi.org/10.1126/science.1241888
[93] Ding D, Zhou L, Mittal S, et al. (2023) Experimental Tests of the Virtual Circular Genome Model for Nonenzymatic RNA Replication. *Journal of the American Chemical Society* 145:7504-7515. https://doi.org/10.1021/jacs.3c00612
[94] Weiss MC, Sousa FL, Mrnjavac N, et al. (2016) The physiology and habitat of the last universal common ancestor. *Nature Microbiology* 1:16116. https://doi.org/10.1038/nmicrobiol.2016.116
[95] Moody ERR, Álvarez-Carretero S, Mahendrarajah TA, et al. (2024) The nature of the last universal common ancestor and its impact on the early Earth system. *Nature Ecology & Evolution* 8:1654-1666. https://doi.org/10.1038/s41559-024-02461-1
[96] Diener TO (1989) Circular RNAs: relics of precellular evolution? *Proceedings of the National Academy of Sciences* 86:9370-9374. https://doi.org/10.1073/pnas.86.23.9370
[97] Flores R, Gago-Zachert S, Serra P, et al. (2014) Viroids: Survivors from the RNA World? *Annual Review of Microbiology* 68:395-414. https://doi.org/10.1146/annurev-micro-091313-103416
[98] Gago S, Elena SF, Flores R, et al. (2009) Extremely High Mutation Rate of a Hammerhead Viroid. *Science* 323:1308. https://doi.org/10.1126/science.1169202
[99] Navarro B, Flores R, Di Serio F (2021) Advances in Viroid-Host Interactions. *Annual Review of Virology* 8:305-325. https://doi.org/10.1146/annurev-virology-091919-092331
[100] Di Serio F, Flores R, Verhoeven JTJ, et al. (2014) Current status of viroid taxonomy. *Archives of Virology* 159:3467-3478. https://doi.org/10.1007/s00705-014-2200-6
[101] Zhang Z, Qi S, Tang N, et al. (2014) Discovery of Replicating Circular RNAs by RNA-Seq and Computational Algorithms. *PLoS Pathogens* 10:e1004553. https://doi.org/10.1371/journal.ppat.1004553
[102] Zheludev IN, Edgar RC, Lopez-Galiano MJ, et al. (2024) Viroid-like colonists of human microbiomes. *Cell* 187:6521-6536.e18. https://doi.org/10.1016/j.cell.2024.09.033
[103] Lee BD, Neri U, Roux S, et al. (2023) Mining metatranscriptomes reveals a vast world of viroid-like circular RNAs. *Cell* 186:646-661.e4. https://doi.org/10.1016/j.cell.2022.12.039
[104] Forgia M, Navarro B, Daghino S, et al. (2023) Hybrids of RNA viruses and viroid-like elements replicate in fungi. *Nature Communications* 14:2591. https://doi.org/10.1038/s41467-023-38301-2
[105] Flores R, Grubb D, Elleuch A, et al. (2011) Rolling-circle replication of viroids, viroid-like satellite RNAs and hepatitis delta virus: Variations on a theme. *RNA Biology* 8:200-206. https://doi.org/10.4161/rna.8.2.14238
[106] Flores R, Navarro B, Delgado S, et al. (2020) Viroid pathogenesis: a critical appraisal of the role of RNA silencing in triggering the initial molecular lesion. *FEMS Microbiology Reviews* 44:386-398. https://doi.org/10.1093/femsre/fuaa011
[109] López-Carrasco A, Ballesteros C, Sentandreu V, et al. (2017) Different rates of spontaneous mutation of chloroplastic and nuclear viroids as determined by high-fidelity ultra-deep sequencing. *PLOS Pathogens* 13:e1006547. https://doi.org/10.1371/journal.ppat.1006547
[111] Cervera A, Urbina D, de la Peña M (2016) Retrozymes are a unique family of non-autonomous retrotransposons with hammerhead ribozymes that propagate in plants through circular RNAs. *Genome Biology* 17:135. https://doi.org/10.1186/s13059-016-1002-4
[113] Roth A, Weinberg Z, Chen AGY, et al. (2014) A widespread self-cleaving ribozyme class is revealed by bioinformatics. *Nature Chemical Biology* 10:56-60. https://doi.org/10.1038/nchembio.1386
[114] Weinberg Z, Kim PB, Chen TH, et al. (2015) New classes of self-cleaving ribozymes revealed by comparative genomics analysis. *Nature Chemical Biology* 11:606-610. https://doi.org/10.1038/nchembio.1846
[116] Acosta-Leal R, Duffy S, Xiong Z, et al. (2011) Advances in Plant Virus Evolution: Translating Evolutionary Insights into Better Disease Management. *Phytopathology®* 101:1136-1148. https://doi.org/10.1094/phyto-01-11-0017
[117] Schneider WL, Roossinck MJ (2001) Genetic Diversity in RNA Virus Quasispecies Is Controlled by Host-Virus Interactions. *Journal of Virology* 75:6566-6571. https://doi.org/10.1128/jvi.75.14.6566-6571.2001
[118] Roossinck MJ (2011) The good viruses: viral mutualistic symbioses. *Nature Reviews Microbiology* 9:99-108. https://doi.org/10.1038/nrmicro2491
[119] Rubio L, Galipienso L, Ferriol I (2020) Detection of Plant Viruses and Disease Management: Relevance of Genetic Diversity and Evolution. *Frontiers in Plant Science* 11:1092. https://doi.org/10.3389/fpls.2020.01092
[120] Maclot F, Candresse T, Filloux D, et al. (2020) Illuminating an Ecological Blackbox: Using High Throughput Sequencing to Characterize the Plant Virome Across Scales. *Frontiers in Microbiology* 11:578064. https://doi.org/10.3389/fmicb.2020.578064
[121] Tromas N, Zwart MP, Poulain M, et al. (2014) Estimation of the in vivo recombination rate for a plant RNA virus. *Journal of General Virology* 95:724-732. https://doi.org/10.1099/vir.0.060822-0
[122] Zwart MP, Elena SF (2015) Matters of Size: Genetic Bottlenecks in Virus Infection and Their Potential Impact on Evolution. *Annual Review of Virology* 2:161-179. https://doi.org/10.1146/annurev-virology-100114-055135
[123] Willemsen A, Zwart MP, Tromas N, et al. (2016) Multiple Barriers to the Evolution of Alternative Gene Orders in a Positive-Strand RNA Virus. *Genetics* 202:1503-1521. https://doi.org/10.1534/genetics.115.185017
[124] Roossinck MJ (2015) Plants, viruses and the environment: Ecology and mutualism. *Virology* 479-480:271-277. https://doi.org/10.1016/j.virol.2015.03.041
[125] Edgar RC, Taylor B, Lin V, et al. (2022) Petabase-scale sequence alignment catalyses viral discovery. *Nature* 602:142-147. https://doi.org/10.1038/s41586-021-04332-2
[126] Nawrocki EP, Eddy SR (2013) Infernal 1.1: 100-fold faster RNA homology searches. *Bioinformatics* 29:2933-2935. https://doi.org/10.1093/bioinformatics/btt509
[127] Cuevas JM, Geller R, Garijo R, et al. (2015) Extremely High Mutation Rate of HIV-1 In Vivo. *PLOS Biology* 13:e1002251. https://doi.org/10.1371/journal.pbio.1002251
[128] Love MI, Huber W, Anders S (2014) Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. *Genome Biology* 15:550. https://doi.org/10.1186/s13059-014-0550-8
[129] Katoh K, Standley DM (2013) MAFFT Multiple Sequence Alignment Software Version 7: Improvements in Performance and Usability. *Molecular Biology and Evolution* 30:772-780. https://doi.org/10.1093/molbev/mst010
[130] Minh BQ, Schmidt HA, Chernomor O, et al. (2020) IQ-TREE 2: New Models and Efficient Methods for Phylogenetic Inference in the Genomic Era. *Molecular Biology and Evolution* 37:1530-1534. https://doi.org/10.1093/molbev/msaa015
[131] Lauring AS (2020) Within-Host Viral Diversity: A Window into Viral Evolution. *Annual Review of Virology* 7:63-81. https://doi.org/10.1146/annurev-virology-010320-061642
[132] Sanjuán R, Nebot MR, Chirico N, et al. (2010) Viral Mutation Rates. *Journal of Virology* 84:9733-9748. https://doi.org/10.1128/jvi.00694-10
[133] Sanjuán R (2012) From Molecular Genetics to Phylodynamics: Evolutionary Relevance of Mutation Rates Across Viruses. *PLoS Pathogens* 8:e1002685. https://doi.org/10.1371/journal.ppat.1002685
[135] Domingo E, García-Crespo C, Lobo-Vega R, et al. (2021) Mutation Rates, Mutation Frequencies, and Proofreading-Repair Activities in RNA Virus Genetics. *Viruses* 13:1882. https://doi.org/10.3390/v13091882
[136] Bull JJ, Sanjuán R, Wilke CO (2007) Theory of Lethal Mutagenesis for Viruses. *Journal of Virology* 81:2930-2939. https://doi.org/10.1128/jvi.01624-06
[137] Sanjuán R, Domingo-Calap P (2016) Mechanisms of viral mutation. *Cellular and Molecular Life Sciences* 73:4433-4448. https://doi.org/10.1007/s00018-016-2299-6
[138] Ritson DJ, Battilocchio C, Ley SV, et al. (2018) Mimicking the surface and prebiotic chemistry of early Earth using flow chemistry. *Nature Communications* 9:1821. https://doi.org/10.1038/s41467-018-04147-2
[139] Damer B, Deamer D (2020) The Hot Spring Hypothesis for an Origin of Life. *Astrobiology* 20:429-452. https://doi.org/10.1089/ast.2019.2045
[140] Preiner M, Igarashi K, Muchowska KB, et al. (2020) A hydrogen-dependent geochemical analogue of primordial carbon and energy metabolism. *Nature Ecology & Evolution* 4:534-542. https://doi.org/10.1038/s41559-020-1125-6
[141] Muchowska KB, Varma SJ, Moran J (2019) Synthesis and breakdown of universal metabolic precursors promoted by iron. *Nature* 569:104-107. https://doi.org/10.1038/s41586-019-1151-1
[142] Xavier JC, Hordijk W, Kauffman S, et al. (2020) Autocatalytic chemical networks at the origin of metabolism. *Proceedings of the Royal Society B: Biological Sciences* 287:20192377. https://doi.org/10.1098/rspb.2019.2377
[143] Prywes N, Blain JC, Del Frate F, et al. (2016) Nonenzymatic copying of RNA templates containing all four letters is catalyzed by activated oligonucleotides. *eLife* 5:e17756. https://doi.org/10.7554/elife.17756
[144] Walton T, Szostak JW (2016) A Highly Reactive Imidazolium-Bridged Dinucleotide Intermediate in Nonenzymatic RNA Primer Extension. *Journal of the American Chemical Society* 138:11996-12002. https://doi.org/10.1021/jacs.6b07977
[145] Li L, Prywes N, Tam CP, et al. (2017) Enhanced Nonenzymatic RNA Copying with 2-Aminoimidazole Activated Nucleotides. *Journal of the American Chemical Society* 139:1810-1813. https://doi.org/10.1021/jacs.6b13148
[146] Zhou L, O'Flaherty DK, Szostak JW (2020) Template‐Directed Copying of RNA by Non‐enzymatic Ligation. *Angewandte Chemie International Edition* 59:15682-15687. https://doi.org/10.1002/anie.202004934
[147] Zhou L, Ding D, Szostak JW (2021) The virtual circular genome model for primordial RNA replication. *RNA* 27:1-11. https://doi.org/10.1261/rna.077693.120
[148] O’Flaherty DK, Kamat NP, Mirza FN, et al. (2018) Copying of Mixed-Sequence RNA Templates inside Model Protocells. *Journal of the American Chemical Society* 140:5171-5178. https://doi.org/10.1021/jacs.8b00639
[149] Kamat NP, Tobé S, Hill IT, et al. (2015) Electrostatic Localization of RNA to Protocell Membranes by Cationic Hydrophobic Peptides. *Angewandte Chemie International Edition* 54:11735-11739. https://doi.org/10.1002/anie.201505742
[150] Jin L, Kamat NP, Jena S, et al. (2018) Fatty Acid/Phospholipid Blended Membranes: A Potential Intermediate State in Protocellular Evolution. *Small* 14:1704077. https://doi.org/10.1002/smll.201704077
[153] Mutschler H, Wochner A, Holliger P (2015) Freeze–thaw cycles as drivers of complex ribozyme assembly. *Nature Chemistry* 7:502-508. https://doi.org/10.1038/nchem.2251
[154] Tagami S, Attwater J, Holliger P (2017) Simple peptides derived from the ribosomal core potentiate RNA polymerase ribozyme function. *Nature Chemistry* 9:325-332. https://doi.org/10.1038/nchem.2739
[155] Furubayashi T, Ueda K, Bansho Y, et al. (2020) Emergence and diversification of a host-parasite RNA ecosystem through Darwinian evolution. *eLife* 9:e56038. https://doi.org/10.7554/elife.56038
[156] Fournier GP, Alm EJ (2015) Ancestral Reconstruction of a Pre-LUCA Aminoacyl-tRNA Synthetase Ancestor Supports the Late Addition of Trp to the Genetic Code. *Journal of Molecular Evolution* 80:171-185. https://doi.org/10.1007/s00239-015-9672-1
[157] Kim Y, Opron K, Burton ZF (2019) A tRNA- and Anticodon-Centric View of the Evolution of Aminoacyl-tRNA Synthetases, tRNAomes, and the Genetic Code. *Life* 9:37. https://doi.org/10.3390/life9020037
[158] Nelson KE, Levy M, Miller SL (2000) Peptide nucleic acids rather than RNA may have been the first genetic molecule. *Proceedings of the National Academy of Sciences* 97:3868-3871. https://doi.org/10.1073/pnas.97.8.3868
[159] Schöning KU, Scholz P, Guntha S, et al. (2000) Chemical Etiology of Nucleic Acid Structure: The α-Threofuranosyl-(3'→2') Oligonucleotide System. *Science* 290:1347-1351. https://doi.org/10.1126/science.290.5495.1347
[160] Pinheiro VB, Taylor AI, Cozens C, et al. (2012) Synthetic Genetic Polymers Capable of Heredity and Evolution. *Science* 336:341-344. https://doi.org/10.1126/science.1217622
[161] Martin W, Russell MJ (2007) On the origin of biochemistry at an alkaline hydrothermal vent. *Philosophical Transactions of the Royal Society B: Biological Sciences* 362:1887-1926. https://doi.org/10.1098/rstb.2006.1881
[162] Lane N, Martin WF (2012) The Origin of Membrane Bioenergetics. *Cell* 151:1406-1416. https://doi.org/10.1016/j.cell.2012.11.050
[163] Carter C (2015) What RNA World? Why a Peptide/RNA Partnership Merits Renewed Experimental Attention. *Life* 5:294-320. https://doi.org/10.3390/life5010294
[164] Frenkel-Pinter M, Samanta M, Ashkenasy G, et al. (2020) Prebiotic Peptides: Molecular Hubs in the Origin of Life. *Chemical Reviews* 120:4707-4765. https://doi.org/10.1021/acs.chemrev.9b00664
[165] Forsythe JG, Yu S, Mamajanov I, et al. (2015) Ester‐Mediated Amide Bond Formation Driven by Wet–Dry Cycles: A Possible Path to Polypeptides on the Prebiotic Earth. *Angewandte Chemie International Edition* 54:9871-9875. https://doi.org/10.1002/anie.201503792
[166] Longo LM, Despotović D, Weil-Ktorza O, et al. (2020) Primordial emergence of a nucleic acid-binding protein via phase separation and statistical ornithine-to-arginine conversion. *Proceedings of the National Academy of Sciences* 117:15731-15739. https://doi.org/10.1073/pnas.2001989117
[167] Lupas AN, Alva V (2017) Ribosomal proteins as documents of the transition from unstructured (poly)peptides to folded proteins. *Journal of Structural Biology* 198:74-81. https://doi.org/10.1016/j.jsb.2017.04.007
[168] Alva V, Söding J, Lupas AN (2015) A vocabulary of ancient peptides at the origin of folded proteins. *eLife* 4:e09410. https://doi.org/10.7554/elife.09410
