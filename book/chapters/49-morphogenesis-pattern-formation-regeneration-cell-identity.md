# Chapter 49. Morphogenesis, pattern formation, regeneration and cell identity

**Status: A Partly verified. Graded morphogens pattern tissues in *Drosophila*, chick, mouse, zebrafish, human embryonic stem cells and *Arabidopsis thaliana*, yet perturbations show that readout also depends on signalling duration, concentration-change rate, gene networks and cell sorting (modern evidence [27, 28, 30, 58, 60, 83, 153]). B Partly verified. In vivo perturbations corroborate Turing-type networks in mouse hair follicles, mammalian palate, catshark fins and zebrafish skin, and support a digit network; however, zebrafish relies on pigment-cell interactions, hair follicles include mesenchymal self-organisation, and models remain underdetermined (modern evidence [36, 40, 42, 43, 64, 67, 68, 69]). C Verified. Independent tests show that defined transcription factors reprogram mouse and human somatic cells to pluripotency and directly convert mouse somatic cells both in culture and in vivo (modern evidence [8, 12, 17, 18, 79, 80, 81]).**

## 49.1 Statement and history

### 49.1.1 Statement of the theory

Biological pattern formation asks how structures and shapes arise [1]. Two foundational ideas dominate the field: Lewis Wolpert’s positional information and Alan Turing’s reaction-diffusion system [1]. Long-range signals called morphogens supply spatial cues, which gene regulatory networks (Chapter 35) convert into cell fates and tissue growth [5]. Wolpert’s French Flag Problem framed this question abstractly without prescribing a single gradient model [6]. Reaction-diffusion models explain how self-regulated periodic patterns emerge [4], and a proposed scheme outlines three ways both mechanisms work together [1].

Mechanical forces shape embryos alongside biochemical signals. Actin-myosin networks generate tension, and adhesive complexes transmit it across tissues to alter cell shape, position and gene expression [2]. Cross-talk between fate-specifying genes and shape-generating cellular machinery is beginning to explain how organs assemble robustly [7]. In adult animals, regeneration relies on pluripotent stem cells, lineage-restricted progenitors or dedifferentiation [3].

### 49.1.2 History and key papers

Modern experiments on patterning and cell-identity plasticity began in 1952, when researchers reported transplanting living nuclei from blastula cells into enucleated frogs’ eggs [16]. In the same year, Turing proposed a reaction-diffusion system capable of generating periodic patterns from a homogeneous state [9]; his paper on the chemical basis of morphogenesis appeared in the *Bulletin of Mathematical Biology* in 1990 [10]. Positional information and the spatial pattern of cellular differentiation were formulated in 1969 [15]. Diffusion in embryogenesis was analysed in 1970 [14], followed in 1972 by a theory of biological pattern formation [13] that was later summarised as local self-enhancement coupled with long-range inhibition [20].

Molecular demonstrations arrived in the late 1980s. In 1987, a single transfected cDNA converted mouse C3H10T1/2 embryonic fibroblasts into stable myoblasts [12]. In 1988, an exponential Bicoid protein gradient was measured directly in *Drosophila* embryos [11], and in 1995 stripe rearrangements on *Pomacanthus* angelfish matched a Turing simulation [9]. In *Arabidopsis* shoot meristems, *WUSCHEL* (*WUS*) was identified as a homeodomain stem-cell regulator in 1998 [22], followed by the *WUS*-*CLAVATA* feedback loop in 2000 [21]. A 2004 review pulled together planarian regeneration studies on blastemas, morphallaxis and neoblasts [19]. Reprogramming then reached pluripotency: in 2006, Oct3/4, Sox2, c-Myc and Klf4 generated induced pluripotent stem (iPS) cells from mouse fibroblasts [8], and in 2007 human iPS cells were derived using those same four factors [17] or the combination OCT4, SOX2, NANOG and LIN28 [18].

## 49.2 What the theory predicts

### 49.2.1 Positional information from morphogen gradients

A morphogen is a locally produced, secreted molecule that acts at a distance to pattern tissues [23]. In the simplest case, a gradient forms through diffusion from a local source balanced by clearance, while effector binding affinities and co-regulators set target-gene responses [25]. Transport kinetics differ sharply across signals. In the *Drosophila* wing, Decapentaplegic (Dpp) and Wingless (Wg) differ in production, effective diffusion, degradation and immobile fraction, and Dpp spreading requires Dynamin-dependent endocytosis [31].

Concentration alone rarely dictates cell fate. Target readout also depends on exposure duration and target-cell state [25], including cellular competence and pathway feedback [23]. In both the *Drosophila* blastoderm and the vertebrate neural tube, opposing gradients activate transcriptional networks that place boundaries without strict morphogen thresholds [24]. A ventral neural-tube Sonic hedgehog (Shh) model predicts a neutral point for each Gli target, where altering binding affinity produces opposite effects [29]. Together, gradient formation and downstream circuits provide robustness and scaling [5], keeping tissue proportions intact across sizes [60].

![Figure 49.1](../figures/ch49/fig49_1_morphogen_reaction_diffusion.png)

**Figure 49.1. Morphogen gradients and reaction–diffusion patterning.** Panel (a) shows an exponential Bicoid protein gradient along the anterior–posterior axis of the *Drosophila* embryo together with target-gene responses shaped by concentration, signalling duration and downstream transcriptional networks. Panel (b) illustrates local self-activation and long-range inhibition in a Turing-type reaction–diffusion system, including multi-component networks with cell-autonomous factors capable of patterning with equally diffusing signals. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig49_1_morphogen_reaction_diffusion.py`](../scripts/fig49_1_morphogen_reaction_diffusion.py).
Data source: [11, 20, 25, 30, 36, 59, 83]; [NEEDS SOURCE: public dataset for this panel].

### 49.2.2 Reaction–diffusion patterning (Turing)

Turing’s reaction-diffusion theory proposes that interacting diffusible molecules break embryonic symmetry to generate self-organised patterns [34], yielding stationary periodic structures known as Turing patterns [69]. Local activation paired with long-range inhibition is a necessary condition [68]. In practice, this works through local self-enhancement and long-range inhibition [20] in an activator-inhibitor system [43] with a characteristic spatial wavelength [66].

Simplified two-component rules no longer hold generally [34]. Automated mathematical analysis showed that adding cell-autonomous components lets Turing networks pattern with equally diffusing signals or any combination of diffusion coefficients [36]. A minimal periodic-patterning model predicts three mechanism-independent classes of stripe orientation: production-rate gradients, parameter gradients and diffusion or growth anisotropies [39]. Self-organisation also occurs in vitro. In micropatterned human embryonic stem cell gastruloids differentiated with BMP4, BMP4 induces its inhibitor NOGGIN in a reaction-diffusion circuit paired with edge-sensing receptor relocalisation [38]. Randomised presomitic mesoderm cells from vertebrate embryos likewise self-organise into miniature structures with an intrinsic length scale via Notch-dependent oscillator synchronisation [37].

### 49.2.3 Mechanical forces shape tissues

Mechanical forces alter cell size, shape, number, position and gene expression [2]. Force generation by actin-myosin networks and transmission across adhesive complexes drive self-organising morphogenesis, while long-range transmission, mechanosensing and extrinsic forces tune cell fate [2]. Cortical actin and adhesion jointly set cell surface tension [56]. Across folding, flow, hollowing and branching, mechanics and geometry act alongside biochemistry as morphogenetic information modules [45], linked by mechanochemical feedback [44].

In *Drosophila* gastrulation, an effective viscous model predicted tissue flow with close to 90% accuracy from myosin density and anisotropy alone, using one time-dependent and two constant parameters [46]. In *Drosophila* pupal wings, cells generate and respond to epithelial tension under extracellular matrix constraints [47]. Differential proliferation in wing discs builds circumferential tension that orients peripheral divisions [52], while smooth muscle in chick and human gut confines growing layers so elastic buckling folds them into villi [49].

![Figure 49.5](../figures/ch49/fig49_5_mechanical_forces_tissue_morphogenesis.png)

**Figure 49.5. Mechanical forces shape tissues: from subcellular tension to epithelial folding.** (a) Cellular force generators. In an animal epithelium, the contractile actomyosin cortex produces cortical tension that is transmitted between cells through E-cadherin adherens junctions, and the epithelium rests on the extracellular matrix (ECM) [2, 56]. In the plant inset, internal turgor pressure pushes against the cell wall, and anisotropic cellulose microfibrils guide directional growth. (b) Apical constriction and invagination. Contraction of an apical actomyosin ring turns columnar epithelial cells into wedge-shaped cells, which bends the flat sheet inward into a furrow or invagination [2]. (c) Differential growth and elastic buckling. A rapidly growing epithelium attached to a stiffer or slower-growing substrate builds up compressive stress, which is released by mechanical buckling into villi or folds [49]. (d) A mechanochemical feedback loop. Gene expression and signalling set cytoskeletal, adhesion and cell-wall mechanics; these generate tissue stress, strain and geometry; and mechanotransduction, through factors such as YAP/TAZ, Piezo and cortical microtubules, feeds back on gene expression [7, 44, 45]. Conceptual illustration generated for this book with Gemini Nano Banana.
Data source: [2, 7, 44, 45, 49, 56].

## 49.3 Evidence for

### 49.3.1 Measured morphogen gradients

In 0 to 4 hr *Drosophila* embryos, Bicoid forms an exponential nuclear gradient that is absent or reduced in nine of 11 *bcd* alleles [11]. Protein-age timers reveal an anterior-to-posterior age gradient supporting a synthesis-diffusion-degradation mechanism [59]. Four proteins encode almost enough positional information, measured in bits, to specify every cell along the body axis [61].

In chick neural cells, Sonic hedgehog (SHH) concentration converts into proportional signalling duration via Patched 1 (PTC1) upregulation [27]. In the mouse neural tube, a three-factor network decodes Shh, buffers fluctuations and confers hysteresis [30], while modelling antiparallel gradient decoding defines intermediate positions [57]. Removing 30% of cells from zebrafish blastulae triggers elevated Lefty levels that rescale Nodal germ layers within 2 hours; reducing or hindering Lefty blocks that scaling [60]. Confined human embryonic stem cell colonies form concentric germ layers through BMP4 inhibitors and an Activin-Nodal gradient [63], where BMP4 acts by concentration while many Nodal targets track the rate of concentration change [58]. In *Arabidopsis thaliana* roots, four PLETHORA proteins form additive, dosage-dependent gradients [28].

### 49.3.2 Turing-like patterns in digits and skin

In mouse skin, transgenic DKK overexpression lowered hair-follicle density while moderate WNT suppression caused clustering, corroborating a WNT-DKK reaction-diffusion model in vivo [42]. Within hair follicles, an epidermal FGF-WNT-BMP prepattern normally directs dermal condensation, yet suppressing it exposes latent TGFβ-driven mesenchymal self-organisation [67]. In the mammalian palate, *Shh*-marked rugae still form when growth is inhibited, excising a ruga induces bifurcating *Shh* stripes, and perturbations identify FGF and Shh as an activator-inhibitor pair [43].

Experimental evidence supports a Bmp-Sox9-Wnt Turing network that reproduces digit patterns [40], and reducing distal *Hox* dosage without morphogen signalling causes extreme polydactyly in mice [41]. In catshark (*Scyliorhinus canicula*) fins, Bmp or Wnt perturbations match a spatially modulated Bmp-Sox9-Wnt model [64]. After laser ablation in zebrafish skin, stripes regenerate through pigment-cell interactions [69] that preserve local activation and long-range inhibition, making the mechanism mathematically equivalent to a Turing system [68]. Stripes on *Pomacanthus* angelfish also match a Turing simulation [9], and feather-tract bead experiments implicate SHH, FGF-4 and inhibitory BMPs [70].

![Figure 49.2](../figures/ch49/fig49_2_turing_digits_skin.png)

**Figure 49.2. Experimental tests of Turing-like periodic patterns in skin, palate and appendages.** Panel (a) depicts mouse hair-follicle spacing under transgenic DKK overexpression and moderate WNT suppression alongside the epidermal FGF–WNT–BMP prepattern and latent TGFβ-driven mesenchymal self-organisation. Panel (b) compares periodic *Shh* stripes in mammalian palatal rugae, spatially modulated Bmp–Sox9–Wnt patterning in mouse digits and catshark pectoral fins, and pigment-cell interactions generating stripes in zebrafish skin. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig49_2_turing_digits_skin.py`](../scripts/fig49_2_turing_digits_skin.py).
Data source: [40, 42, 43, 64, 67, 69]; [NEEDS SOURCE: public dataset for this panel].

### 49.3.3 Reprogramming to pluripotency

A handful of transcription factors can reverse terminal differentiation. OSKM (Oct3/4, Sox2, c-Myc, Klf4) reprogrammed mouse fibroblasts without Nanog into induced pluripotent stem (iPS) cells able to contribute to embryos [8], and later reprogrammed adult human dermal fibroblasts [17]. Within 48 hr in human fibroblasts, Oct4, Sox2 and Klf4 act as pioneer factors [76] that engage silent chromatin [74], though H3K9me3 domains impede binding [76] and OSK inactivates somatic enhancers [73]. Reprogramming typically moves from an early stochastic phase into a late Sox2-led hierarchical phase [77]. Combining Mbd3 depletion with OSKM under naive conditions, however, drove deterministic reprogramming near 100% efficiency within seven days in both mouse and human cells [75].

Defined factors also drive direct lineage conversion, or transdifferentiation. One cDNA converted mouse fibroblasts into myoblasts [12], Ascl1, Brn2 and Myt1l produced neurons in vitro [79], Gata4, Mef2c and Tbx5 generated cardiomyocyte-like cells [80], and Ngn3, Pdx1 and Mafa converted adult mouse pancreatic exocrine cells into β-cells in vivo [81]. Even so, the underlying mechanisms remain poorly understood [71].

![Figure 49.3](../figures/ch49/fig49_3_reprogramming_cell_atlases.png)

**Figure 49.3. Transcription-factor reprogramming and single-cell reference atlases of cell identity.** Panel (a) summarises reprogramming of mouse and human fibroblasts to induced pluripotent stem cells by Oct3/4, Sox2, c-Myc and Klf4 and direct conversion of somatic cells into myoblasts, neurons, cardiomyocyte-like cells and pancreatic β-cells. Panel (b) outlines single-cell transcriptomic reference atlases characterising more than 400 cell types across 24 human tissues in Tabula Sapiens and developmental trajectories across mouse gastrulation and organogenesis. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig49_3_reprogramming_cell_atlases.py`](../scripts/fig49_3_reprogramming_cell_atlases.py).
Data source: [8, 12, 17, 79, 80, 81, 108, 113, 114]; [NEEDS SOURCE: public dataset for Panel (a)].

## 49.4 Evidence against, and difficulties

### 49.4.1 Are gradients too noisy for the precision observed?

Equating positional information with a rigid French Flag Model oversimplifies Wolpert’s French Flag Problem, which admitted gradient-free self-organising solutions [6]. Real morphogen gradients rely on rich regulatory feedback [26], and systems analyses focus on robustness, precision, scaling and noise handling [84]. Chick neural cells integrate SHH concentration and duration via PTC1-mediated temporal adaptation [27]. Optogenetic Bicoid inactivation in *Drosophila* embryos shows a similar rule: anterior fates tied to higher concentration require longer signalling input [83].

Antiparallel gradients in the neural tube are messy near the centre, where maximum-likelihood network decoding defines intermediate positions [57]. In early *Drosophila* embryos, jointly decoding four gap genes specifies position to 1% accuracy, breaking with expectations of gradual refinement [82]. Posterior *Drosophila* gap domains shift via a damped oscillator independent of maternal Caudal [85], and logical modelling suggests that dynamic gap inputs are essential for pair-rule stripes [86]. In mouse and chick spinal cord, later progenitor-pool proportions depend on differentiation rates and cannot be explained by early signalling alone [62].

### 49.4.2 Turing models are underdetermined by data

Relating two-component Turing models to realistic multi-component biological networks has proved difficult [34]. Automated analysis showed that once cell-autonomous components are included, Turing networks can pattern with equally diffusing signals or any combination of diffusion coefficients [36]. Fitting a Turing model to a periodic pattern therefore does not identify the underlying mechanism. Stripe orientation shows comparable mechanism-independent behaviour across reaction-diffusion, cell-based and mechanical models [39].

Alternative and hybrid mechanisms also build periodic structures. In somitogenesis, a local progressive oscillatory reaction-diffusion model explains size regulation and outperformed long-range gradient models in FGF-inhibition and tissue-cutting experiments [65]. Avian limb condensations couple a two-galectin reaction-diffusion-adhesion network to synchronised Hes1 oscillations [66]. In hair follicles, suppressing the epidermal reaction-diffusion prepattern exposes latent TGFβ-driven mesenchymal self-organisation [67], while human gastruloids pair BMP4-NOGGIN inhibition with edge-sensing receptor relocalisation [38]. Confronting mathematical models with live experimental dynamics remains hard [35].

### 49.4.3 Mechanics and gene networks are hard to combine

Linking fate-controlling genes to shape-generating cellular machines remains a steep challenge [7]. Mechanical forces drive morphogenesis while modulating gene expression and cell fate [2], creating mechanochemical feedback loops [44] that merge deterministic genetic programmes with self-organised mechanical and geometrical feedback [45].

In *Drosophila* pupal epithelia, cell shape changes, rearrangements and divisions all contribute globally, yet local contributions show wide spatiotemporal variation and unexpected stress couplings [48], alongside extracellular matrix constraints [47]. How stress and deformation steer cell behaviour remains unresolved. An Active Tension Network model acts like a fluid on short timescales and a solid on long timescales, predicting isogonal deformations in *Drosophila* embryos [50]. Vertex dynamics models, which represent epithelial cells as polygons or polyhedra whose vertices move under forces, are complex enough that biological assumptions are hard to separate from implementation choices [87].

## 49.5 Status and reasoning

### 49.5.1 Status label and its reasons

Statement A is graded Partly verified. Direct tests confirm that graded morphogens pattern tissues in *Drosophila* embryos [11, 59], chick [27] and mouse [30] neural tubes, zebrafish blastulae [60], human embryonic stem cells [58, 63] and *Arabidopsis thaliana* roots [28]. Perturbations and modelling show, however, that readout also depends on signalling duration [27, 83], concentration-change rate [58], gene regulatory networks [30, 57, 82] and cell sorting [153], fitting Wolpert’s French Flag Problem [6].

Statement B is also graded Partly verified. In vivo perturbations corroborate Turing-type networks in mouse [42] and epidermal [67] hair-follicle patterning, mammalian palate [43], catshark fins [64] and zebrafish skin [69], and support a digit network [40]. Even so, zebrafish stripes rely on pigment-cell interactions [69] instead of diffusing molecules [68], hair follicles include latent mesenchymal self-organisation [67], and multi-component models remain underdetermined by data [34, 36].

Statement C is graded Verified. Independent tests show that defined factors reprogram mouse [8] and human [17, 18] somatic cells to pluripotency and directly convert mouse somatic cells in culture [12, 79, 80] and in vivo [81], though the mechanisms remain unclear [71, 72]. Mechanics [2, 7], plant [89] and animal [3, 90] regeneration, and single-cell atlases [88] are left ungraded.

### 49.5.2 What would change the verdict

Systems analyses focus on robustness, precision, scaling and noise handling [84], while Wolpert’s problem left room for gradient-free solutions [6]. Time-resolved perturbations that separate concentration, duration and network feedback across more species would refine Statement A; finding that boundaries routinely form without graded readout would weaken it.

Multi-component analyses keep uncovering new reaction-diffusion mechanisms [34], while simulation software illustrates varied Turing patterns [4]. Perturbations that cleanly separate Turing instabilities from chemotactic, oscillatory or mechanical mechanisms would strengthen Statement B, whereas explaining putative Turing patterns without reaction-diffusion instability would shift B towards Contested. For Statement C, systematic functional failure of reprogrammed cells would challenge the Verified grade, while defining barriers inside intact tissues would clarify its in vivo scope. Proposed schemes already link positional information to reaction-diffusion [1] and couple forces to patterning via mechanochemical feedback [44].

## 49.6 Plants, crops and grapevine

### 49.6.1 Shoot and root meristem patterning

Plant stem-cell niches reside in meristems and drive most post-embryonic development [91]. In *Arabidopsis* shoot meristems, losing the homeodomain protein *WUSCHEL* (*WUS*) misspecifies stem cells [22]. Across shoot and floral meristems (Chapter 38), *CLAVATA* (*CLV1*, *CLV2*, *CLV3*) represses *WUS*, while *WUS* induces meristem identity and *CLV3* [21]. In *Arabidopsis* roots, a vascular-adjacent auxin maximum sets up a distal organiser [95], explained by PIN-facilitated transport and diffusion [32], while four PLETHORA proteins form additive, dosage-dependent gradients [28].

Polar auxin transport and primordium sinks regulate phyllotaxis [33], matching *Arabidopsis* divergence angles in simulation [94], while the DII-VENUS sensor maps relative cellular auxin across *Arabidopsis thaliana* [93]. At the *Arabidopsis* shoot apex, mechanical stress aligns cortical microtubules [55], amplifies meristem growth variability through katanin [53] and restricts sepal tip growth [51]. Turgor tests and modelling likewise define distinct mechanical zones within tomato shoot meristems [54].

### 49.6.2 Regeneration from callus in plants

After injury, plants reprogram somatic cells via wound cascades, auxin and cytokinin [89]. Callus is an unorganised cell mass [97] that regenerates roots or shoots under distinct hormone ratios [96]; in *Arabidopsis*, WIND1 promotes it via B-type ARR signalling [98]. *Arabidopsis* callus derived from diverse organs resembles a root meristem tip and requires lateral-root pathways [99]. Xylem pericycle cells supply the source for shoots regenerating from root and hypocotyl explants [100], while a middle callus layer uses WOX5, PLT1, PLT2 and ARR12 for auxin synthesis and cytokinin sensitivity [96]. Shoot regeneration also requires PLT3, PLT5 and PLT7 acting via PLT1, PLT2 and CUC2 [107], alongside cytokinin-promoted H3K27me3 removal before ARR and HD-ZIP III activate *WUS* [103].

Maize *Bbm* and *Wus2* recovered calli from over 40% of recalcitrant PHH5G explants and stimulated transformation in sorghum, sugarcane and indica rice [105]. Developmental regulators have also induced gene-edited meristems de novo in dicotyledonous plants without tissue culture [102]. In *Vitis vinifera* L., CRISPR/Cas9 regenerated albino *VvPDS* Neo Muscat plants from embryonic calli [104] and reached 100% *IdnDH* mutation in Chardonnay cell mass and regenerated plants [106].

![Figure 49.4](../figures/ch49/fig49_4_callus_regeneration.png)

**Figure 49.4. Plant callus regeneration pathways and applications in crops and grapevine.** Panel (a) diagrams injury-induced somatic reprogramming in *Arabidopsis* via wound cascades (WIND1 through B-type ARR signalling), auxin and cytokinin into an unorganised callus resembling a root meristem tip (via lateral root pathways and xylem pericycle cells), whose middle layer uses WOX5, PLT1, PLT2 and ARR12 for auxin production and cytokinin sensitivity before regenerating roots or shoots under distinct hormone ratios; shoot regeneration further requires PLT3, PLT5 and PLT7 (acting via PLT1, PLT2 and CUC2) and cytokinin-promoted H3K27me3 removal prior to ARR and HD-ZIP III activation of *WUS*. Panel (b) summarises applied developmental-regulator and CRISPR/Cas9 regeneration outcomes: maize *Bbm* and *Wus2* recovering calli from over 40% of recalcitrant PHH5G explants and promoting transformation in sorghum, sugarcane and indica rice; culture-free de novo induction of edited meristems in dicotyledonous plants; and CRISPR/Cas9 regeneration of albino *VvPDS* Neo Muscat plants from embryonic calli and 100% *IdnDH* mutation in Chardonnay cell mass and regenerated plants in *Vitis vinifera* L. Schematic drawn for this book with illustrative values, not an empirical dataset; made with [`scripts/fig49_4_callus_regeneration.py`](../scripts/fig49_4_callus_regeneration.py).
Data source: [89, 96, 97, 98, 99, 100, 102, 103, 104, 105, 106, 107].

## 49.7 How to test it with public data

### 49.7.1 Data

The Human Cell Atlas Project aims to build an open reference connecting molecular profiles with location and morphology across human tissues [88]. Human reference atlases include Tabula Sapiens (nearly 500,000 cells, 24 tissues, over 400 cell types) [108], a single-nucleus atlas (209,126 nuclei across eight frozen tissues and 16 donors) [111] and a lung atlas (approximately 75,000 cells across 58 populations) [112]. Mouse resources include Tabula Muris (over 100,000 cells from 20 organs) [110], a gastrulation map (116,312 cells spanning 6.5 to 8.5 days post-fertilisation) [114] and the Mouse Organogenesis Cell Atlas (approximately 2 million cells from 61 embryos across 9.5 to 13.5 days of gestation) [113].

Regeneration data include the 32-gigabase-pair genome of the Mexican axolotl (*Ambystoma mexicanum*) [109]. Experimental in vitro datasets cover mouse Lgr5(+) crypt-villus organoids [118], human cerebral organoids [117], micropatterned human embryonic stem cell colonies [63] and mouse gastruloids [115, 116].

### 49.7.2 Tools

Single-cell datasets are integrated across platforms and modalities by anchoring [124] or weighted-nearest neighbour analysis [122]. Trajectory inference orders cells along differentiation paths, as in Monocle [129], while PAGA preserves global manifold topology to reconcile clustering with trajectories [123]. RNA velocity estimates expression-state time derivatives from unspliced and spliced mRNAs [120]. From that base, scVelo generalises velocity to transient states through dynamical modelling [119], and CellRank pairs trajectory inference with RNA velocity for directed fate mapping [121].

For cell engineering, CellNet scores how closely engineered cells match target gene regulatory networks [128], and Mogrify predicts transdifferentiation factors across 173 human cell types and 134 tissues [126]. For imaging and mechanics, TrackMate 7 integrates segmentation directly into Fiji [130], MorphoGraphX quantifies 4D curved-surface morphogenesis [92], TissueMiner analyses epithelial dynamics [127], Chaste implements vertex dynamics models [87] and PhysiCell simulates 3D multicellular mechanics and biotransport [125].

### 49.7.3 Analysis

A standard single-cell RNA-sequencing workflow runs through quality control, normalisation, data correction, feature selection, dimensionality reduction and downstream analysis [133]. Anchoring merges scRNA-seq with chromatin, protein and spatial data [124], whereas weighted-nearest neighbour analysis combines multimodal transcriptomes with antibody profiles [122].

Benchmarking 45 trajectory methods across 110 real and 229 synthetic datasets showed that tool choice depends mostly on dimensionality and topology [134]. Snapshot inference rests on explicit mathematical approximations [131], whereas clonal tracing tests how well expression accounts for haematopoietic fate choices [132]. Both scVelo [119] and CellRank [121] infer dynamical velocity, intermediate states and fate potentials. In epithelia, multiscale formalisms [48], continuum models [47] and TissueMiner [127] connect cell choreography directly to tissue deformation and stress.

### 49.7.4 What would break the framework

Dynamic inference from single-cell snapshots hits fundamental limits outside its defining approximations [131], and trajectory accuracy shifts with dimensionality and topology [134]. Steady-state RNA velocity fails when shared splicing rates or steady-state assumptions break down [119]. Preprocessing choices also propagate into downstream results [133]. In haematopoiesis, clonal tracing exposed a wide gap in explaining fate choices from expression alone [132]. Systematic divergence between true clonal lineages and inferred trajectories, or failure of spliced-unspliced ratios to predict future states, would undercut snapshot-based fate inference; pairing clonal barcoding with live imaging directly tests those limits.

## 49.8 Recent discoveries, 2015–2026

### 49.8.1 Positional information and reaction–diffusion as two big ideas

A 2015 synthesis examined how Wolpert’s positional information and Turing’s reaction-diffusion relate, proposing three ways they combine to shape form [1]. Theory has since extended reaction-diffusion to realistic multi-component networks, challenging simplified two-component tenets [34]. Reviews have also surveyed cell-cell communication acting alone or alongside positional cues from cyanobacteria to mammals [35].

In early *Drosophila* embryos, fluorescent timers revealed an anterior-to-posterior Bicoid age gradient supporting synthesis-diffusion-degradation [59], and optogenetic Bicoid inactivation showed that higher-concentration anterior fates require longer input [83]. Jointly decoding four gap genes specifies position to 1% accuracy early in development [82], while modelling traced shifting posterior gap domains to a damped oscillator independent of maternal Caudal [85]. In the neural tube, maximum-likelihood decoding of antiparallel gradients still defines intermediate positions despite messy inputs [57]. Removing 30% of cells from zebrafish blastulae raises levels of the diffusive Nodal inhibitor Lefty, rescaling germ layers within 2 hours [60]. In human embryonic stem cells, BMP4 acts by concentration whereas many Nodal targets track the rate of concentration change [58]; in vitro, mouse embryonic stem cell gastruloids self-organise three body axes and collinear *Hox* expression [115].

Reviews have brought together feedback between fate genes and shape-generating machines [7], mechanochemical feedback [44] and programmed versus self-organised morphogenetic information [45]. On the empirical side, an effective viscous model predicted *Drosophila* gastrulation flow with close to 90% accuracy from myosin density and anisotropy alone [46]. Even so, gradient formation and circuit logic still pose unsolved problems [5].

### 49.8.2 Cellular basis of regeneration

A 2011 review contrasted planarians, which regenerate via adult pluripotent stem cells, with several vertebrates that deploy lineage-restricted progenitors, spanning stem-cell recruitment and dedifferentiation [3]. Even closely related salamanders diverge. In 2014, Cre-loxP tracing showed that limb muscle regenerates by myofibre dedifferentiation into proliferating PAX7(−) blastema cells in the newt *Notophthalmus viridescens*, yet from resident PAX7(+) cells in the axolotl *Ambystoma mexicanum* [146].

In axolotl limbs, single-cell transcriptomics and Brainbow tracing found no preexisting skeletal stem cell; heterogeneous fibroblasts shed adult features to form multipotent skeletal progenitors running an embryonic limb programme, while periskeletal cells extend bone [138]. Live Brainbow imaging of axolotl digits showed that platelet-derived growth factor-driven fibroblast migration is required for blastema formation [143], and profiling over 25,000 axolotl limb cells mapped cell diversity alongside putative blastema trajectories [139]. Sequencing the 32-gigabase-pair axolotl genome suggested that species-restricted genes may contribute to limb regeneration and showed that *Pax7* compensates for missing *Pax3* [109].

In adult zebrafish fins, clonal imaging of the blastema (a progenitor mass enabling appendage regeneration) showed resident cells resetting proximodistal positional information into a scalable pre-pattern, with calcineurin governing progeny divisions [144]. In *Xenopus laevis* tadpoles, single-cell sequencing identified regeneration-organising cells that relocate to the amputation plane and secrete ligands inducing progenitor proliferation [136]. Whole-animal *Schmidtea mediterranea* atlases mapped nearly all cell types [141] and built a regeneration lineage tree [140]. In a 4-mm ear-punch assay, *Acomys* spp. and *Oryctolagus cuniculus* regenerated completely, with blastema formation and cell-cycle progression in *A. cahirinus*, whereas *Mus musculus* and MRL/MpJ mice formed scars [145], establishing *Acomys* as a non-scarring mammalian model [135].

### 49.8.3 Single-cell atlases of development

High-throughput single-cell profiling catalysed the Human Cell Atlas Project, an open reference aiming to define all human cell types by molecular profiles, location and morphology [88]. Tabula Sapiens profiled nearly 500,000 cells across 24 human tissues, many from the same donor, characterising over 400 cell types, tissue-specific expression, cell-type-specific RNA splicing, T-cell clonal distribution and B-cell mutation rates (Chapter 34) [108]. A single-nucleus atlas of 209,126 nuclei from eight frozen human tissues across 16 donors mapped resident populations and candidate disease-associated cell types [111]. A human lung atlas of approximately 75,000 cells defined 58 populations, including 14 previously unknown ones; comparing it with mouse identified 17 molecular cell types gained or lost in lung evolution alongside expression switches [112].

In mouse, Tabula Muris profiled over 100,000 cells across 20 organs [110], a gastrulation map of 116,312 cells (6.5 to 8.5 days post-fertilisation) exposed early mesoderm defects in *Tal1*−/− chimeras [114], and the Mouse Organogenesis Cell Atlas profiled approximately 2 million cells from 61 embryos (9.5 to 13.5 days of gestation), resolving hundreds of cell types and 56 trajectories [113]. Comparable atlases have profiled over 90,000 zebrafish embryonic cells [150], reconstructed branching trajectories to 25 zebrafish cell types [151], mapped frog embryos through early organogenesis [152], resolved adult *Hydra* trajectories [149], and mapped planarian cell types [141] and lineage trees [140]. Yet haematopoietic clonal tracing still shows a wide gap in how well expression accounts for fate choices [132].

## 49.9 Common mistakes

1. Positional information is often mistaken for a static threshold mechanism. Wolpert’s French Flag Problem abstracted patterning without prescribing a single gradient model [6]. Readout also depends on duration in chick neural cells [27] and *Drosophila* [83], concentration-change rate for Nodal targets in human embryonic stem cells [58] and regulatory networks in the mouse neural tube [30].
2. A successful Turing fit does not prove that diffusing molecules drive the pattern. Once cell-autonomous components are included, Turing networks can pattern with equally diffusing signals or any combination of diffusion coefficients [36]. Zebrafish stripes arise from pigment-cell interactions [69] that preserve local activation and long-range inhibition without matching classical diffusing-molecule predictions [68].
3. Regeneration mechanisms do not generalise freely across species or tissues. Muscle regenerates via myofibre dedifferentiation in *Notophthalmus viridescens* but from PAX7(+) cells in *Ambystoma mexicanum* [146], and axolotl limb blastemas consist of lineage-restricted progenitors instead of pluripotent cells [155].
4. In vitro conversions and organoids should not be equated with intact organs. Directly converted cells fail to silence starting-population programmes adequately and establish unintended gene regulatory networks [128]. Mouse gastruloids [115] and human cerebral organoids [117] model selected features in vitro.
5. Single-cell clusters and inferred trajectories are not proven cell lineages. Snapshot inference operates under strict approximation limits [131], trajectory accuracy varies with topology [134], and haematopoietic clonal tracing shows a wide gap in explaining fate choices from expression alone [132].

## 49.10 Open questions

### 49.10.1 How is precision achieved?

How morphogen-controlled tissues achieve both robustness and scaling remains hard to explain [5], and how positional information and self-organising reaction-diffusion systems combine to pattern tissues remains open [1]. In *Drosophila* embryos, four Bicoid precision measures (neighbouring-cell differences, molecular arrival limits, Hunchback readout noise and inter-embryo reproducibility) each sit near 10% [154]. Four proteins encode almost enough bits to specify every cell along the axis [61], and jointly decoding four gap genes pushes positional accuracy to 1% early in development [82].

Several mechanisms add to this precision. They include Bicoid temporal integration in *Drosophila* [83], concentration-change rate sensing for Nodal targets in human embryonic stem cells [58], maximum-likelihood decoding of antiparallel neural-tube gradients [57], dynamic transcriptional networks [23, 24], cell sorting after noisy Shh signalling in the zebrafish neural tube [153] and mechanochemical feedback [44, 45]. Simultaneous live measurements of morphogen dynamics, network activity, cell sorting and mechanics under targeted perturbations across systems will be needed to determine how gradient reading and self-organisation jointly achieve precision.

### 49.10.2 Why do mammals regenerate so little?

Why mammals have such poor regenerative ability remains a long-standing puzzle [145], and animal regeneration as a whole is still poorly understood [3]. Mechanisms diverge sharply across phyla. Planarians rely on adult pluripotent cNeoblasts [90], whereas axolotl limbs use lineage-restricted progenitors that keep tissue memory [155], connective-tissue proximodistal control [147] and fibroblast dedifferentiation into multipotent skeletal progenitors [138]. *Xenopus* tadpole tails depend on regeneration-organising cells [136], and muscle uses myofibre dedifferentiation in newts versus PAX7(+) cells in axolotls [146]. Plants take a different route, reprogramming somatic cells after injury via wound cascades and hormones [89].

Mammals themselves include rare exceptions. In a 4-mm ear-punch assay, *Acomys* spp. and *Oryctolagus cuniculus* regenerated completely (with blastema formation and cell-cycle progression in *A. cahirinus*), whereas *Mus musculus* and MRL/MpJ mice formed scars [145]. That contrast has motivated *Acomys* [135] and comparative salamander [137] studies; cyclic in vivo OSKM expression also improved muscle-injury recovery in older wild-type mice [156]. Why mammals regenerate so little, and how dedifferentiation varies across species, remain open; comparing cell-cycle progression and wound signalling in scarring versus non-scarring mammals offers a direct test.

### 49.10.3 What restricts developmental potency?

In 1952, researchers first reported transplanting living nuclei from blastula cells into enucleated frogs’ eggs [16]. Decades later, Oct3/4, Sox2, c-Myc and Klf4 reprogrammed mouse fibroblasts into pluripotent iPS cells [8], raising basic questions about the epigenetic stability of differentiated states [72], yet reprogramming mechanisms remain poorly understood [71]. Single-cell sequencing of mouse fibroblast-to-neuron conversion found a relatively homogeneous early Ascl1 response, followed by a competing myogenic programme and variable transgene dynamics that cap efficiency [157]. Pioneer factors run into heterochromatin limits [74], while collaborative OSK binding directs both somatic-enhancer inactivation and pluripotency-enhancer selection [73].

Mogrify predicts conversion factors across 173 human cell types [126], cyclic in vivo OSKM ameliorated ageing hallmarks in progeroid mice [156], and *Arabidopsis thaliana* restricts regenerative pluripotency to the middle callus layer [96]. The Human Cell Atlas [88], Tabula Sapiens [108] and RNA velocity [120] map cell states in detail, yet what restricts potency in vivo and how cell types arise remain open. Directly comparing chromatin barriers, competing programmes and niches between culture and intact tissues should show why only some cells can adopt new identities.

### 49.10.4 How do cell types evolve?

Cell types are basic units of multicellular life, yet how the first animal cell types emerged and diversified remains obscure [160]. Single-cell atlases now cover almost 50,000 *Caenorhabditis elegans* larval cells [159], adult *Hydra* trajectories [149], planarian transcriptomes [141] and lineage trees [140], zebrafish embryonic cell maps [150] and trajectories [151], frog embryos [152], 20 mouse organs in Tabula Muris [110], the Human Cell Atlas [88] and Tabula Sapiens [108].

Comparing human and mouse lung atlases identified 17 molecular cell types gained or lost in lung evolution alongside expression switches [112]. Catshark pectoral fins and mouse limbs appear to have spatially reorganised a conserved Bmp-Sox9-Wnt Turing network [64]. Meanwhile, the axolotl genome lacks *Pax3*, yet *Pax7* mutation resembles combined *Pax3*−/− and *Pax7*−/− mouse phenotypes [109]. Integrating cross-species atlases with regulatory-network analyses and lineage tracing across more phyla will be needed to explain how cell types arise and evolve.

## Additional figures from open sources

The figures below come from open-access papers, Wikimedia Commons and public-domain sources. Each caption gives the source and licence.

![Figure 49.6](../figures/external/spatial2024_fig2_clustering_ari.jpg)

**Figure 49.6.** Comparison of spatial transcriptomics clustering methods, evaluated by adjusted Rand index (ARI). Reproduced from Hu Y, Xie M, Li Y, et al. (2024) Benchmarking clustering, alignment, and integration methods for spatial transcriptomics. *Genome Biology* 25:212, Fig. 2. https://doi.org/10.1186/s13059-024-03361-0. Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## References

[1] Green JBA, Sharpe J (2015) Positional information and reaction-diffusion: two big ideas in developmental biology combine. *Development* 142:1203-1211. https://doi.org/10.1242/dev.114991
[2] Heisenberg CP, Bellaïche Y (2013) Forces in Tissue Morphogenesis and Patterning. *Cell* 153:948-962. https://doi.org/10.1016/j.cell.2013.05.008
[3] Tanaka EM, Reddien PW (2011) The Cellular Basis for Animal Regeneration. *Developmental Cell* 21:172-185. https://doi.org/10.1016/j.devcel.2011.06.016
[4] Kondo S, Miura T (2010) Reaction-Diffusion Model as a Framework for Understanding Biological Pattern Formation. *Science* 329:1616-1620. https://doi.org/10.1126/science.1179047
[5] Kicheva A, Briscoe J (2023) Control of Tissue Development by Morphogens. *Annual Review of Cell and Developmental Biology* 39:91-121. https://doi.org/10.1146/annurev-cellbio-020823-011522
[6] Sharpe J (2019) Wolpert's French Flag: what's the problem? *Development* 146:dev185967. https://doi.org/10.1242/dev.185967
[7] Gilmour D, Rembold M, Leptin M (2017) From morphogen to morphogenesis and back. *Nature* 541:311-320. https://doi.org/10.1038/nature21348
[8] Takahashi K, Yamanaka S (2006) Induction of Pluripotent Stem Cells from Mouse Embryonic and Adult Fibroblast Cultures by Defined Factors. *Cell* 126:663-676. https://doi.org/10.1016/j.cell.2006.07.024
[9] Kondo S, Asai R (1995) A reaction–diffusion wave on the skin of the marine angelfish Pomacanthus. *Nature* 376:765-768. https://doi.org/10.1038/376765a0
[10] Turing A (1990) The chemical basis of morphogenesis. *Bulletin of Mathematical Biology* 52:153-197. https://doi.org/10.1016/s0092-8240(05)80008-4
[11] Driever W, Nüsslein-Volhard C (1988) A gradient of bicoid protein in Drosophila embryos. *Cell* 54:83-93. https://doi.org/10.1016/0092-8674(88)90182-1
[12] Davis RL, Weintraub H, Lassar AB (1987) Expression of a single transfected cDNA converts fibroblasts to myoblasts. *Cell* 51:987-1000. https://doi.org/10.1016/0092-8674(87)90585-x
[13] Gierer A, Meinhardt H (1972) A theory of biological pattern formation. *Kybernetik* 12:30-39. https://doi.org/10.1007/bf00289234
[14] Crick F (1970) Diffusion in Embryogenesis. *Nature* 225:420-422. https://doi.org/10.1038/225420a0
[15] Wolpert L (1969) Positional information and the spatial pattern of cellular differentiation. *Journal of Theoretical Biology* 25:1-47. https://doi.org/10.1016/s0022-5193(69)80016-0
[16] Briggs R, King TJ (1952) Transplantation of living nuclei from blastula cells into enucleated frogs’ eggs. *Proceedings of the National Academy of Sciences* 38:455-463. https://doi.org/10.1073/pnas.38.5.455
[17] Takahashi K, Tanabe K, Ohnuki M, et al. (2007) Induction of Pluripotent Stem Cells from Adult Human Fibroblasts by Defined Factors. *Cell* 131:861-872. https://doi.org/10.1016/j.cell.2007.11.019
[18] Yu J, Vodyanik MA, Smuga-Otto K, et al. (2007) Induced Pluripotent Stem Cell Lines Derived from Human Somatic Cells. *Science* 318:1917-1920. https://doi.org/10.1126/science.1151526
[19] Reddien PW, Alvarado AS (2004) FUNDAMENTALS OF PLANARIAN REGENERATION. *Annual Review of Cell and Developmental Biology* 20:725-757. https://doi.org/10.1146/annurev.cellbio.20.010403.095114
[20] Meinhardt H, Gierer A (2000) Pattern formation by local self-activation and lateral inhibition. *BioEssays* 22:753-760. https://doi.org/10.1002/1521-1878(200008)22:8<753::aid-bies9>3.0.co;2-z
[21] Schoof H, Lenhard M, Haecker A, et al. (2000) The Stem Cell Population of Arabidopsis Shoot Meristems Is Maintained by a Regulatory Loop between the CLAVATA and WUSCHEL Genes. *Cell* 100:635-644. https://doi.org/10.1016/s0092-8674(00)80700-x
[22] Mayer KFX, Schoof H, Haecker A, et al. (1998) Role of WUSCHEL in Regulating Stem Cell Fate in the Arabidopsis Shoot Meristem. *Cell* 95:805-815. https://doi.org/10.1016/s0092-8674(00)81703-1
[23] Sagner A, Briscoe J (2017) Morphogen interpretation: concentration, time, competence, and signaling dynamics. *WIREs Developmental Biology* 6:e271. https://doi.org/10.1002/wdev.271
[24] Briscoe J, Small S (2015) Morphogen rules: design principles of gradient-mediated embryo patterning. *Development* 142:3996-4009. https://doi.org/10.1242/dev.129452
[25] Rogers KW, Schier AF (2011) Morphogen Gradients: From Generation to Interpretation. *Annual Review of Cell and Developmental Biology* 27:377-407. https://doi.org/10.1146/annurev-cellbio-092910-154148
[26] Lander AD (2007) Morpheus Unbound: Reimagining the Morphogen Gradient. *Cell* 128:245-256. https://doi.org/10.1016/j.cell.2007.01.004
[27] Dessaud E, Yang LL, Hill K, et al. (2007) Interpretation of the sonic hedgehog morphogen gradient by a temporal adaptation mechanism. *Nature* 450:717-720. https://doi.org/10.1038/nature06347
[28] Galinha C, Hofhuis H, Luijten M, et al. (2007) PLETHORA proteins as dose-dependent master regulators of Arabidopsis root development. *Nature* 449:1053-1057. https://doi.org/10.1038/nature06206
[29] Cohen M, Page KM, Perez-Carrasco R, et al. (2014) A theoretical framework for the regulation of Shh morphogen-controlled gene expression. *Development* 141:3868-3878. https://doi.org/10.1242/dev.112573
[30] Balaskas N, Ribeiro A, Panovska J, et al. (2012) Gene Regulatory Logic for Reading the Sonic Hedgehog Signaling Gradient in the Vertebrate Neural Tube. *Cell* 148:273-284. https://doi.org/10.1016/j.cell.2011.10.047
[31] Kicheva A, Pantazis P, Bollenbach T, et al. (2007) Kinetics of Morphogen Gradient Formation. *Science* 315:521-525. https://doi.org/10.1126/science.1135774
[32] Grieneisen VA, Xu J, Marée AFM, et al. (2007) Auxin transport is sufficient to generate a maximum and gradient guiding root growth. *Nature* 449:1008-1013. https://doi.org/10.1038/nature06215
[33] Reinhardt D, Pesce ER, Stieger P, et al. (2003) Regulation of phyllotaxis by polar auxin transport. *Nature* 426:255-260. https://doi.org/10.1038/nature02081
[34] Landge AN, Jordan BM, Diego X, et al. (2020) Pattern formation mechanisms of self-organizing reaction-diffusion systems. *Developmental Biology* 460:2-11. https://doi.org/10.1016/j.ydbio.2019.10.031
[35] Schweisguth F, Corson F (2019) Self-Organization in Pattern Formation. *Developmental Cell* 49:659-677. https://doi.org/10.1016/j.devcel.2019.05.019
[36] Marcon L, Diego X, Sharpe J, et al. (2016) High-throughput mathematical analysis identifies Turing networks for patterning with equally diffusing signals. *eLife* 5:e14022. https://doi.org/10.7554/elife.14022
[37] Tsiairis CD, Aulehla A (2016) Self-Organization of Embryonic Genetic Oscillators into Spatiotemporal Wave Patterns. *Cell* 164:656-667. https://doi.org/10.1016/j.cell.2016.01.028
[38] Etoc F, Metzger J, Ruzo A, et al. (2016) A Balance between Secreted Inhibitors and Edge Sensing Controls Gastruloid Self-Organization. *Developmental Cell* 39:302-315. https://doi.org/10.1016/j.devcel.2016.09.016
[39] Hiscock TW, Megason SG (2015) Orientation of Turing-like Patterns by Morphogen Gradients and Tissue Anisotropies. *Cell Systems* 1:408-416. https://doi.org/10.1016/j.cels.2015.12.001
[40] Raspopovic J, Marcon L, Russo L, et al. (2014) Digit patterning is controlled by a Bmp-Sox9-Wnt Turing network modulated by morphogen gradients. *Science* 345:566-570. https://doi.org/10.1126/science.1252960
[41] Sheth R, Marcon L, Bastida MF, et al. (2012) Hox Genes Regulate Digit Patterning by Controlling the Wavelength of a Turing-Type Mechanism. *Science* 338:1476-1480. https://doi.org/10.1126/science.1226804
[42] Sick S, Reinker S, Timmer J, et al. (2006) WNT and DKK Determine Hair Follicle Spacing Through a Reaction-Diffusion Mechanism. *Science* 314:1447-1450. https://doi.org/10.1126/science.1130088
[43] Economou AD, Ohazama A, Porntaveetus T, et al. (2012) Periodic stripe formation by a Turing mechanism operating at growth zones in the mammalian palate. *Nature Genetics* 44:348-351. https://doi.org/10.1038/ng.1090
[44] Hannezo E, Heisenberg CP (2019) Mechanochemical Feedback Loops in Development and Disease. *Cell* 178:12-25. https://doi.org/10.1016/j.cell.2019.05.052
[45] Collinet C, Lecuit T (2021) Programmed and self-organized flow of information during morphogenesis. *Nature Reviews Molecular Cell Biology* 22:245-265. https://doi.org/10.1038/s41580-020-00318-6
[46] Streichan SJ, Lefebvre MF, Noll N, et al. (2018) Global morphogenetic flow is accurately predicted by the spatial distribution of myosin motors. *eLife* 7:e27454. https://doi.org/10.7554/elife.27454
[47] Etournay R, Popović M, Merkel M, et al. (2015) Interplay of cell dynamics and epithelial tension during morphogenesis of the Drosophila pupal wing. *eLife* 4:e07090. https://doi.org/10.7554/elife.07090
[48] Guirao B, Rigaud SU, Bosveld F, et al. (2015) Unified quantitative characterization of epithelial tissue development. *eLife* 4:e08519. https://doi.org/10.7554/elife.08519
[49] Shyer AE, Tallinen T, Nerurkar NL, et al. (2013) Villification: How the Gut Gets Its Villi. *Science* 342:212-218. https://doi.org/10.1126/science.1238842
[50] Noll N, Mani M, Heemskerk I, et al. (2017) Active tension network model suggests an exotic mechanical state realized in epithelial tissues. *Nature Physics* 13:1221-1226. https://doi.org/10.1038/nphys4219
[51] Hervieux N, Dumond M, Sapala A, et al. (2016) A Mechanical Feedback Restricts Sepal Growth and Shape in Arabidopsis. *Current Biology* 26:1019-1028. https://doi.org/10.1016/j.cub.2016.03.004
[52] Mao Y, Tournier AL, Hoppe A, et al. (2013) Differential proliferation rates generate patterns of mechanical tension that orient tissue growth. *The EMBO Journal* 32:2790-2803. https://doi.org/10.1038/emboj.2013.197
[53] Uyttewaal M, Burian A, Alim K, et al. (2012) Mechanical Stress Acts via Katanin to Amplify Differences in Growth Rate between Adjacent Cells in Arabidopsis. *Cell* 149:439-451. https://doi.org/10.1016/j.cell.2012.02.048
[54] Kierzkowski D, Nakayama N, Routier-Kierzkowska AL, et al. (2012) Elastic Domains Regulate Growth and Organogenesis in the Plant Shoot Apical Meristem. *Science* 335:1096-1099. https://doi.org/10.1126/science.1213100
[55] Hamant O, Heisler MG, Jönsson H, et al. (2008) Developmental Patterning by Mechanical Signals in Arabidopsis. *Science* 322:1650-1655. https://doi.org/10.1126/science.1165594
[56] Lecuit T, Lenne PF (2007) Cell surface mechanics and the control of cell shape, tissue patterns and morphogenesis. *Nature Reviews Molecular Cell Biology* 8:633-644. https://doi.org/10.1038/nrm2222
[57] Zagorski M, Tabata Y, Brandenberg N, et al. (2017) Decoding of position in the developing neural tube from antiparallel morphogen gradients. *Science* 356:1379-1383. https://doi.org/10.1126/science.aam5887
[58] Heemskerk I, Burt K, Miller M, et al. (2019) Rapid changes in morphogen concentration control self-organized patterning in human embryonic stem cells. *eLife* 8:e40526. https://doi.org/10.7554/elife.40526
[59] Durrieu L, Kirrmaier D, Schneidt T, et al. (2018) Bicoid gradient formation mechanism and dynamics revealed by protein lifetime analysis. *Molecular Systems Biology* 14:e8355. https://doi.org/10.15252/msb.20188355
[60] Almuedo-Castillo M, Bläßle A, Mörsdorf D, et al. (2018) Scale-invariant patterning by size-dependent inhibition of Nodal signalling. *Nature Cell Biology* 20:1032-1042. https://doi.org/10.1038/s41556-018-0155-7
[61] Dubuis JO, Tkačik G, Wieschaus EF, et al. (2013) Positional information, in bits. *Proceedings of the National Academy of Sciences* 110:16301-16308. https://doi.org/10.1073/pnas.1315642110
[62] Kicheva A, Bollenbach T, Ribeiro A, et al. (2014) Coordination of progenitor specification and growth in mouse and chick spinal cord. *Science* 345:1254927. https://doi.org/10.1126/science.1254927
[63] Warmflash A, Sorre B, Etoc F, et al. (2014) A method to recapitulate early embryonic spatial patterning in human embryonic stem cells. *Nature Methods* 11:847-854. https://doi.org/10.1038/nmeth.3016
[64] Onimaru K, Marcon L, Musy M, et al. (2016) The fin-to-limb transition as the re-organization of a Turing pattern. *Nature Communications* 7:11582. https://doi.org/10.1038/ncomms11582
[65] Cotterell J, Robert-Moreno A, Sharpe J (2015) A Local, Self-Organizing Reaction-Diffusion Model Can Explain Somite Patterning in Embryos. *Cell Systems* 1:257-269. https://doi.org/10.1016/j.cels.2015.10.002
[66] Bhat R, Glimm T, Linde-Medina M, et al. (2019) Synchronization of Hes1 oscillations coordinates and refines condensation formation and patterning of the avian limb skeleton. *Mechanisms of Development* 156:41-54. https://doi.org/10.1016/j.mod.2019.03.001
[67] Glover JD, Wells KL, Matthäus F, et al. (2017) Hierarchical patterning modes orchestrate hair follicle morphogenesis. *PLOS Biology* 15:e2002117. https://doi.org/10.1371/journal.pbio.2002117
[68] Watanabe M, Kondo S (2015) Is pigment patterning in fish skin determined by the Turing mechanism? *Trends in Genetics* 31:88-96. https://doi.org/10.1016/j.tig.2014.11.005
[69] Nakamasu A, Takahashi G, Kanbe A, et al. (2009) Interactions between zebrafish pigment cells responsible for the generation of Turing patterns. *Proceedings of the National Academy of Sciences* 106:8429-8434. https://doi.org/10.1073/pnas.0808622106
[70] Jung HS, Francis-West PH, Widelitz RB, et al. (1998) Local Inhibitory Action of BMPs and Their Relationships with Activators in Feather Formation: Implications for Periodic Patterning. *Developmental Biology* 196:11-23. https://doi.org/10.1006/dbio.1998.8850
[71] Takahashi K, Yamanaka S (2016) A decade of transcription factor-mediated reprogramming to pluripotency. *Nature Reviews Molecular Cell Biology* 17:183-193. https://doi.org/10.1038/nrm.2016.8
[72] Hanna JH, Saha K, Jaenisch R (2010) Pluripotency and Cellular Reprogramming: Facts, Hypotheses, Unresolved Issues. *Cell* 143:508-525. https://doi.org/10.1016/j.cell.2010.10.008
[73] Chronis C, Fiziev P, Papp B, et al. (2017) Cooperative Binding of Transcription Factors Orchestrates Reprogramming. *Cell* 168:442-459.e20. https://doi.org/10.1016/j.cell.2016.12.016
[74] Iwafuchi-Doi M, Zaret KS (2016) Cell fate control by pioneer transcription factors. *Development* 143:1833-1837. https://doi.org/10.1242/dev.133900
[75] Rais Y, Zviran A, Geula S, et al. (2013) Deterministic direct reprogramming of somatic cells to pluripotency. *Nature* 502:65-70. https://doi.org/10.1038/nature12587
[76] Soufi A, Donahue G, Zaret KS (2012) Facilitators and Impediments of the Pluripotency Reprogramming Factors' Initial Engagement with the Genome. *Cell* 151:994-1004. https://doi.org/10.1016/j.cell.2012.09.045
[77] Buganim Y, Faddah DA, Cheng AW, et al. (2012) Single-Cell Expression Analyses during Cellular Reprogramming Reveal an Early Stochastic and a Late Hierarchic Phase. *Cell* 150:1209-1222. https://doi.org/10.1016/j.cell.2012.08.023
[79] Vierbuchen T, Ostermeier A, Pang ZP, et al. (2010) Direct conversion of fibroblasts to functional neurons by defined factors. *Nature* 463:1035-1041. https://doi.org/10.1038/nature08797
[80] Ieda M, Fu JD, Delgado-Olguin P, et al. (2010) Direct Reprogramming of Fibroblasts into Functional Cardiomyocytes by Defined Factors. *Cell* 142:375-386. https://doi.org/10.1016/j.cell.2010.07.002
[81] Zhou Q, Brown J, Kanarek A, et al. (2008) In vivo reprogramming of adult pancreatic exocrine cells to β-cells. *Nature* 455:627-632. https://doi.org/10.1038/nature07314
[82] Petkova MD, Tkačik G, Bialek W, et al. (2019) Optimal Decoding of Cellular Identities in a Genetic Network. *Cell* 176:844-855.e15. https://doi.org/10.1016/j.cell.2019.01.007
[83] Huang A, Amourda C, Zhang S, et al. (2017) Decoding temporal interpretation of the morphogen Bicoid in the early Drosophila embryo. *eLife* 6:e26258. https://doi.org/10.7554/elife.26258
[84] Lander AD (2011) Pattern, Growth, and Control. *Cell* 144:955-969. https://doi.org/10.1016/j.cell.2011.03.009
[85] Verd B, Clark E, Wotton KR, et al. (2018) A damped oscillator imposes temporal order on posterior gap gene expression in Drosophila. *PLOS Biology* 16:e2003174. https://doi.org/10.1371/journal.pbio.2003174
[86] Clark E (2017) Dynamic patterning by the Drosophila pair-rule network reconciles long-germ and short-germ segmentation. *PLOS Biology* 15:e2002439. https://doi.org/10.1371/journal.pbio.2002439
[87] Fletcher AG, Osborne JM, Maini PK, et al. (2013) Implementing vertex dynamics models of cell populations in biology within a consistent computational framework. *Progress in Biophysics and Molecular Biology* 113:299-326. https://doi.org/10.1016/j.pbiomolbio.2013.09.003
[88] Regev A, Teichmann SA, Lander ES, et al. (2017) The Human Cell Atlas. *eLife* 6:e27041. https://doi.org/10.7554/elife.27041
[89] Ikeuchi M, Favero DS, Sakamoto Y, et al. (2019) Molecular Mechanisms of Plant Regeneration. *Annual Review of Plant Biology* 70:377-406. https://doi.org/10.1146/annurev-arplant-050718-100434
[90] Reddien P (2012) The cellular and molecular basis for planarian regeneration. *The FASEB Journal* 26. https://doi.org/10.1096/fasebj.26.1_supplement.84.3
[91] Heidstra R, Sabatini S (2014) Plant and animal stem cells: similar yet different. *Nature Reviews Molecular Cell Biology* 15:301-312. https://doi.org/10.1038/nrm3790
[92] Barbier de Reuille P, Routier-Kierzkowska AL, Kierzkowski D, et al. (2015) MorphoGraphX: A platform for quantifying morphogenesis in 4D. *eLife* 4:e05864. https://doi.org/10.7554/elife.05864
[93] Brunoud G, Wells DM, Oliva M, et al. (2012) A novel sensor to map auxin response and distribution at high spatio-temporal resolution. *Nature* 482:103-106. https://doi.org/10.1038/nature10791
[94] Smith RS, Guyomarc'h S, Mandel T, et al. (2006) A plausible model of phyllotaxis. *Proceedings of the National Academy of Sciences* 103:1301-1306. https://doi.org/10.1073/pnas.0510457103
[95] Sabatini S, Beis D, Wolkenfelt H, et al. (1999) An Auxin-Dependent Distal Organizer of Pattern and Polarity in the Arabidopsis Root. *Cell* 99:463-472. https://doi.org/10.1016/s0092-8674(00)81535-4
[96] Zhai N, Xu L (2021) Pluripotency acquisition in the middle cell layer of callus is required for organ regeneration. *Nature Plants* 7:1453-1460. https://doi.org/10.1038/s41477-021-01015-8
[97] Ikeuchi M, Sugimoto K, Iwase A (2013) Plant Callus: Mechanisms of Induction and Repression. *The Plant Cell* 25:3159-3173. https://doi.org/10.1105/tpc.113.116053
[98] Iwase A, Mitsuda N, Koyama T, et al. (2011) The AP2/ERF Transcription Factor WIND1 Controls Cell Dedifferentiation in Arabidopsis. *Current Biology* 21:508-514. https://doi.org/10.1016/j.cub.2011.02.020
[99] Sugimoto K, Jiao Y, Meyerowitz EM (2010) Arabidopsis Regeneration from Multiple Tissues Occurs via a Root Development Pathway. *Developmental Cell* 18:463-471. https://doi.org/10.1016/j.devcel.2010.02.004
[100] Atta R, Laurens L, Boucheron‐Dubuisson E, et al. (2009) Pluripotency of Arabidopsis xylem pericycle underlies shoot regeneration from root and hypocotyl explants grown in vitro. *The Plant Journal* 57:626-644. https://doi.org/10.1111/j.1365-313x.2008.03715.x
[102] Maher MF, Nasti RA, Vollbrecht M, et al. (2020) Plant gene editing through de novo induction of meristems. *Nature Biotechnology* 38:84-89. https://doi.org/10.1038/s41587-019-0337-2
[103] Zhang TQ, Lian H, Zhou CM, et al. (2017) A Two-Step Model for de Novo Activation of WUSCHEL during Plant Shoot Regeneration. *The Plant Cell* 29:1073-1087. https://doi.org/10.1105/tpc.16.00863
[104] Nakajima I, Ban Y, Azuma A, et al. (2017) CRISPR/Cas9-mediated targeted mutagenesis in grape. *PLOS ONE* 12:e0177966. https://doi.org/10.1371/journal.pone.0177966
[105] Lowe K, Wu E, Wang N, et al. (2016) Morphogenic Regulators Baby boom and Wuschel Improve Monocot Transformation. *The Plant Cell* 28:1998-2015. https://doi.org/10.1105/tpc.16.00124
[106] Ren C, Liu X, Zhang Z, et al. (2016) CRISPR/Cas9-mediated efficient targeted mutagenesis in Chardonnay (Vitis vinifera L.). *Scientific Reports* 6:32289. https://doi.org/10.1038/srep32289
[107] Kareem A, Durgaprasad K, Sugimoto K, et al. (2015) PLETHORA Genes Control Regeneration by a Two-Step Mechanism. *Current Biology* 25:1017-1030. https://doi.org/10.1016/j.cub.2015.02.022
[108] The Tabula Sapiens Consortium, Jones RC, Karkanias J, et al. (2022) The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. *Science* 376:eabl4896. https://doi.org/10.1126/science.abl4896
[109] Nowoshilow S, Schloissnig S, Fei JF, et al. (2018) The axolotl genome and the evolution of key tissue formation regulators. *Nature* 554:50-55. https://doi.org/10.1038/nature25458
[110] The Tabula Muris Consortium, et al. (2018) Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. *Nature* 562:367-372. https://doi.org/10.1038/s41586-018-0590-4
[111] Eraslan G, Drokhlyansky E, Anand S, et al. (2022) Single-nucleus cross-tissue molecular reference maps toward understanding disease gene function. *Science* 376:eabl4290. https://doi.org/10.1126/science.abl4290
[112] Travaglini KJ, Nabhan AN, Penland L, et al. (2020) A molecular cell atlas of the human lung from single-cell RNA sequencing. *Nature* 587:619-625. https://doi.org/10.1038/s41586-020-2922-4
[113] Cao J, Spielmann M, Qiu X, et al. (2019) The single-cell transcriptional landscape of mammalian organogenesis. *Nature* 566:496-502. https://doi.org/10.1038/s41586-019-0969-x
[114] Pijuan-Sala B, Griffiths JA, Guibentif C, et al. (2019) A single-cell molecular map of mouse gastrulation and early organogenesis. *Nature* 566:490-495. https://doi.org/10.1038/s41586-019-0933-9
[115] Beccari L, Moris N, Girgin M, et al. (2018) Multi-axial self-organization properties of mouse embryonic stem cells into gastruloids. *Nature* 562:272-276. https://doi.org/10.1038/s41586-018-0578-0
[116] van den Brink SC, Baillie-Johnson P, Balayo T, et al. (2014) Symmetry breaking, germ layer specification and axial organisation in aggregates of mouse embryonic stem cells. *Development* 141:4231-4242. https://doi.org/10.1242/dev.113001
[117] Lancaster MA, Renner M, Martin CA, et al. (2013) Cerebral organoids model human brain development and microcephaly. *Nature* 501:373-379. https://doi.org/10.1038/nature12517
[118] Sato T, Vries RG, Snippert HJ, et al. (2009) Single Lgr5 stem cells build crypt-villus structures in vitro without a mesenchymal niche. *Nature* 459:262-265. https://doi.org/10.1038/nature07935
[119] Bergen V, Lange M, Peidli S, et al. (2020) Generalizing RNA velocity to transient cell states through dynamical modeling. *Nature Biotechnology* 38:1408-1414. https://doi.org/10.1038/s41587-020-0591-3
[120] La Manno G, Soldatov R, Zeisel A, et al. (2018) RNA velocity of single cells. *Nature* 560:494-498. https://doi.org/10.1038/s41586-018-0414-6
[121] Lange M, Bergen V, Klein M, et al. (2022) CellRank for directed single-cell fate mapping. *Nature Methods* 19:159-170. https://doi.org/10.1038/s41592-021-01346-6
[122] Hao Y, Hao S, Andersen-Nissen E, et al. (2021) Integrated analysis of multimodal single-cell data. *Cell* 184:3573-3587.e29. https://doi.org/10.1016/j.cell.2021.04.048
[123] Wolf FA, Hamey FK, Plass M, et al. (2019) PAGA: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. *Genome Biology* 20:59. https://doi.org/10.1186/s13059-019-1663-x
[124] Stuart T, Butler A, Hoffman P, et al. (2019) Comprehensive Integration of Single-Cell Data. *Cell* 177:1888-1902.e21. https://doi.org/10.1016/j.cell.2019.05.031
[125] Ghaffarizadeh A, Heiland R, Friedman SH, et al. (2018) PhysiCell: An open source physics-based cell simulator for 3-D multicellular systems. *PLOS Computational Biology* 14:e1005991. https://doi.org/10.1371/journal.pcbi.1005991
[126] The FANTOM Consortium, Rackham OJL, Firas J, et al. (2016) A predictive computational framework for direct reprogramming between human cell types. *Nature Genetics* 48:331-335. https://doi.org/10.1038/ng.3487
[127] Etournay R, Merkel M, Popović M, et al. (2016) TissueMiner: A multiscale analysis toolkit to quantify how cellular processes create tissue dynamics. *eLife* 5:e14334. https://doi.org/10.7554/elife.14334
[128] Cahan P, Li H, Morris SA, et al. (2014) CellNet: Network Biology Applied to Stem Cell Engineering. *Cell* 158:903-915. https://doi.org/10.1016/j.cell.2014.07.020
[129] Trapnell C, Cacchiarelli D, Grimsby J, et al. (2014) The dynamics and regulators of cell fate decisions are revealed by pseudotemporal ordering of single cells. *Nature Biotechnology* 32:381-386. https://doi.org/10.1038/nbt.2859
[130] Ershov D, Phan MS, Pylvänäinen JW, et al. (2022) TrackMate 7: integrating state-of-the-art segmentation algorithms into tracking pipelines. *Nature Methods* 19:829-832. https://doi.org/10.1038/s41592-022-01507-1
[131] Weinreb C, Wolock S, Tusi BK, et al. (2018) Fundamental limits on dynamic inference from single-cell snapshots. *Proceedings of the National Academy of Sciences* 115:E2467-E2476. https://doi.org/10.1073/pnas.1714723115
[132] Weinreb C, Rodriguez-Fraticelli A, Camargo FD, et al. (2020) Lineage tracing on transcriptional landscapes links state to fate during differentiation. *Science* 367:eaaw3381. https://doi.org/10.1126/science.aaw3381
[133] Luecken MD, Theis FJ (2019) Current best practices in single‐cell RNA‐seq analysis: a tutorial. *Molecular Systems Biology* 15:e8746. https://doi.org/10.15252/msb.20188746
[134] Saelens W, Cannoodt R, Todorov H, et al. (2019) A comparison of single-cell trajectory inference methods. *Nature Biotechnology* 37:547-554. https://doi.org/10.1038/s41587-019-0071-9
[135] Maden M, Varholick JA (2020) Model systems for regeneration: the spiny mouse, Acomys cahirinus. *Development* 147:dev167718. https://doi.org/10.1242/dev.167718
[136] Aztekin C, Hiscock TW, Marioni JC, et al. (2019) Identification of a regeneration-organizing cell in the Xenopus tail. *Science* 364:653-658. https://doi.org/10.1126/science.aav9996
[137] Joven A, Elewa A, Simon A (2019) Model systems for regeneration: salamanders. *Development* 146:dev167700. https://doi.org/10.1242/dev.167700
[138] Gerber T, Murawala P, Knapp D, et al. (2018) Single-cell analysis uncovers convergence of cell identities during axolotl limb regeneration. *Science* 362:eaaq0681. https://doi.org/10.1126/science.aaq0681
[139] Leigh ND, Dunlap GS, Johnson K, et al. (2018) Transcriptomic landscape of the blastema niche in regenerating adult axolotl limbs at single-cell resolution. *Nature Communications* 9:5153. https://doi.org/10.1038/s41467-018-07604-0
[140] Plass M, Solana J, Wolf FA, et al. (2018) Cell type atlas and lineage tree of a whole complex animal by single-cell transcriptomics. *Science* 360:eaaq1723. https://doi.org/10.1126/science.aaq1723
[141] Fincher CT, Wurtzel O, de Hoog T, et al. (2018) Cell type transcriptome atlas for the planarian Schmidtea mediterranea. *Science* 360:eaaq1736. https://doi.org/10.1126/science.aaq1736
[143] Currie JD, Kawaguchi A, Traspas RM, et al. (2016) Live Imaging of Axolotl Digit Regeneration Reveals Spatiotemporal Choreography of Diverse Connective Tissue Progenitor Pools. *Developmental Cell* 39:411-423. https://doi.org/10.1016/j.devcel.2016.10.013
[144] Tornini VA, Puliafito A, Slota LA, et al. (2016) Live Monitoring of Blastemal Cell Contributions during Appendage Regeneration. *Current Biology* 26:2981-2991. https://doi.org/10.1016/j.cub.2016.08.072
[145] Gawriluk TR, Simkin J, Thompson KL, et al. (2016) Comparative analysis of ear-hole closure identifies epimorphic regeneration as a discrete trait in mammals. *Nature Communications* 7:11164. https://doi.org/10.1038/ncomms11164
[146] Sandoval-Guzmán T, Wang H, Khattak S, et al. (2014) Fundamental Differences in Dedifferentiation and Stem Cell Recruitment during Skeletal Muscle Regeneration in Two Salamander Species. *Cell Stem Cell* 14:174-187. https://doi.org/10.1016/j.stem.2013.11.007
[147] Nacu E, Glausch M, Le HQ, et al. (2013) Connective tissue cells, but not muscle cells, are involved in establishing the proximo-distal outcome of limb regeneration in the axolotl. *Development* 140:513-518. https://doi.org/10.1242/dev.081752
[149] Siebert S, Farrell JA, Cazet JF, et al. (2019) Stem cell differentiation trajectories in Hydra resolved at single-cell resolution. *Science* 365:eaav9314. https://doi.org/10.1126/science.aav9314
[150] Wagner DE, Weinreb C, Collins ZM, et al. (2018) Single-cell mapping of gene expression landscapes and lineage in the zebrafish embryo. *Science* 360:981-987. https://doi.org/10.1126/science.aar4362
[151] Farrell JA, Wang Y, Riesenfeld SJ, et al. (2018) Single-cell reconstruction of developmental trajectories during zebrafish embryogenesis. *Science* 360:eaar3131. https://doi.org/10.1126/science.aar3131
[152] Briggs JA, Weinreb C, Wagner DE, et al. (2018) The dynamics of gene expression in vertebrate embryogenesis at single-cell resolution. *Science* 360:eaar5780. https://doi.org/10.1126/science.aar5780
[153] Xiong F, Tentner AR, Huang P, et al. (2013) Specified Neural Progenitors Sort to Form Sharp Domains after Noisy Shh Signaling. *Cell* 153:550-561. https://doi.org/10.1016/j.cell.2013.03.023
[154] Gregor T, Tank DW, Wieschaus EF, et al. (2007) Probing the Limits to Positional Information. *Cell* 130:153-164. https://doi.org/10.1016/j.cell.2007.05.025
[155] Kragl M, Knapp D, Nacu E, et al. (2009) Cells keep a memory of their tissue origin during axolotl limb regeneration. *Nature* 460:60-65. https://doi.org/10.1038/nature08152
[156] Ocampo A, Reddy P, Martinez-Redondo P, et al. (2016) In Vivo Amelioration of Age-Associated Hallmarks by Partial Reprogramming. *Cell* 167:1719-1733.e12. https://doi.org/10.1016/j.cell.2016.11.052
[157] Treutlein B, Lee QY, Camp JG, et al. (2016) Dissecting direct reprogramming from fibroblast to neuron using single-cell RNA-seq. *Nature* 534:391-395. https://doi.org/10.1038/nature18323
[159] Cao J, Packer JS, Ramani V, et al. (2017) Comprehensive single-cell transcriptional profiling of a multicellular organism. *Science* 357:661-667. https://doi.org/10.1126/science.aam8940
[160] Arendt D (2008) The evolution of cell types in animals: emerging principles from molecular studies. *Nature Reviews Genetics* 9:868-882. https://doi.org/10.1038/nrg2416
