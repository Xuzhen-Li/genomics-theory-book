# Genomics Theory Book

English | [中文](README.zh.md)

A book about classic theories in genetics and genome evolution, and how well each one has held up. Every chapter states the theory and its history, lists what it predicts, weighs the evidence for and against, and gives a status label: **Verified**, **Partly verified**, **Contested** or **Rejected**. Each chapter also covers plants and crops, including grapevine and other clonally propagated perennials, and explains how to test the theory with public data.

- Contents: [INDEX.md](INDEX.md)
- Status of each theory: [STATUS.md](STATUS.md)
- Chapters: [`chapters/`](chapters/)
- Figures: [`figures/`](figures/), one folder per chapter; reproduced published figures are in `figures/chNN/published/`
- Figure scripts: [`scripts/`](scripts/)

## How the book is written

- Every reference was checked against Crossref or OpenAlex (title, authors, year, journal, DOI), and its abstract or full text was read before it was cited. Claims are limited to what those sources report.
- Chapters 1–30 place figures in an end-of-chapter block with Figure 1 as an openly licensed published figure (CC BY or CC0) where one exists. Chapters 31 onward embed figures inline in the relevant section and number them in reading order. A reproduced published figure is reproduced unchanged, with authors, year, title, journal, figure number, DOI and licence in the caption. Where no open figure exists, the book uses a redrawing marked “Redrawn after” its source, or its own schematic or simulation.
- Own figures follow one house style: text at least 6 pt, text contrast at least 4.5:1, and no text on borders. Each script fixes its random seed (20261126) and can be rerun.
- Each chapter links to the related short theory notes in [`../theories/`](../theories/).

## Rerunning the figures

```bash
cd book/scripts
python -B ch01_mendel_figures.py ../figures/ch01
python -B fig01_4_polygenic_convergence.py ../figures/ch01
python -B fig01_5_mendel_f2_counts.py ../figures/ch01
python -B fig01_6_haldane_tetrasomic.py ../figures/ch01
python -B ch02_hwe_figures.py ../figures/ch02
python -B fig02_4_definetti_xlinked_hwe.py ../figures/ch02
python -B fig02_5_selfing_fis_equilibrium.py ../figures/ch02
python -B fig02_6_hwe_test_power.py ../figures/ch02
python -B ch03_neutral_figures.py ../figures/ch03
python -B fig03_3_fixation_neutral_identities.py ../figures/ch03
python -B fig03_4_dfe_spectrum_nearly_neutral.py ../figures/ch03
python -B ch04_nearly_neutral_figures.py ../figures/ch04
python -B fig04_3_kimura_substitution_vs_ne.py ../figures/ch04
python -B fig04_4_dfe_weighted_rate_vs_ne.py ../figures/ch04
python -B fig04_5_gamma_dfe_ne_scaling.py ../figures/ch04
python -B fig04_6_demography_gbgc_alpha.py ../figures/ch04
python -B ch05_coalescent_figures.py ../figures/ch05
python -B fig05_4_kingman_waiting_times.py ../figures/ch05
python -B fig05_5_iicr_demography_structure.py ../figures/ch05
python -B ch06_molecular_clock_figures.py ../figures/ch06
python -B fig06_3_overdispersed_clock.py ../figures/ch06
python -B fig06_4_time_dependent_rates.py ../figures/ch06
python -B ch07_recombination_ld_figures.py ../figures/ch07
python -B fig07_3_ld_equilibrium_bounds.py ../figures/ch07
python -B fig07_4_admixture_ld_lorenz.py ../figures/ch07
python -B ch08_linked_selection_figures.py ../figures/ch08
python -B fig08_3_sweep_bgs_footprints.py ../figures/ch08
python -B fig08_4_lewontin_paradox.py ../figures/ch08
python -B fig08_5_bgs_vs_recurrent_hitchhiking.py ../figures/ch08
python -B fig08_6_lewontin_ceiling.py ../figures/ch08
python -B ch09_sweeps_figures.py ../figures/ch09
python -B fig09_3_soft_sweep_regimes.py ../figures/ch09
python -B fig09_4_spatial_sweep_signatures.py ../figures/ch09
python -B fig09_5_ewens_standing_transition.py ../figures/ch09
python -B fig09_6_spatial_rs_footprints.py ../figures/ch09
python -B ch10_genetic_load_figures.py ../figures/ch10
python -B fig10_3_haldane_muller_dominance.py ../figures/ch10
python -B fig10_4_inbreeding_masked_load.py ../figures/ch10
python -B ch11_muller_ratchet_figures.py ../figures/ch11
python -B fig11_3_haigh_click_rate_phase.py ../figures/ch11
python -B fig11_4_hill_robertson_cost_of_sex.py ../figures/ch11
python -B fig11_5_haigh_recombination_transition.py ../figures/ch11
python -B fig11_6_epistasis_fisher_muller.py ../figures/ch11
python -B ch12_introgression_figures.py ../figures/ch12
python -B fig12_3_abba_baba_fd.py ../figures/ch12
python -B fig12_4_recombination_barrier.py ../figures/ch12
python -B fig12_5_d_versus_fd.py ../figures/ch12
python -B fig12_6_purging_tracts.py ../figures/ch12
python -B ch12b_clines_figures.py ../figures/ch12b
python -B fig12b_4_cline_width_stepped_tails.py ../figures/ch12b
python -B fig12b_5_barrier_coupling_ld.py ../figures/ch12b
python -B ch13_fisher_geometric_figures.py ../figures/ch13
python -B fig13_3_kimura_fixation_cost_complexity.py ../figures/ch13
python -B fig13_4_ftns_split_orr_steps.py ../figures/ch13
python -B ch14_population_structure_figures.py ../figures/ch14
python -B fig14_3_fst_heterozygosity_jost_d.py ../figures/ch14
python -B fig14_4_pca_ibd_sinusoids.py ../figures/ch14
python -B ch15_c_value_figures.py ../figures/ch15
python -B fig15_3_plant_genome_size_spectrum.py ../figures/ch15
python -B fig15_4_equilibrium_and_nucleotype.py ../figures/ch15
python -B ch16_junk_dna_figures.py ../figures/ch16
python -B fig16_3_functional_fraction_estimates.py ../figures/ch16
python -B fig16_4_plant_genome_repeat_content.py ../figures/ch16
python -B fig16_5_graur_load_bound.py ../figures/ch16
python -B fig16_6_cvalue_genome_partition.py ../figures/ch16
python -B ch17_selfish_dna_figures.py ../figures/ch17
python -B fig17_3_copy_number_equilibrium.py ../figures/ch17
python -B fig17_4_genome_size_te_bursts.py ../figures/ch17
python -B ch18_drift_barrier_figures.py ../figures/ch18
python -B fig18_3_drift_barrier_thresholds.py ../figures/ch18
python -B fig18_4_error_rate_barriers.py ../figures/ch18
python -B ch19_duplication_figures.py ../figures/ch19
python -B fig19_3_duplicate_fate_routes.py ../figures/ch19
python -B fig19_4_plant_retention_asymmetry.py ../figures/ch19
python -B fig19_5_duplicate_halflife_survival.py ../figures/ch19
python -B fig19_6_walsh_neo_versus_pseudo.py ../figures/ch19
python -B ch20_gene_balance_figures.py ../figures/ch20
python -B fig20_3_complex_assembly.py ../figures/ch20
python -B fig20_4_ohnolog_cnv.py ../figures/ch20
python -B ch21_polyploidy_figures.py ../figures/ch21
python -B fig21_3_minority_cytotype_fitness.py ../figures/ch21
python -B fig21_4_kpg_wgd_dates.py ../figures/ch21
python -B ch22_fractionation_figures.py ../figures/ch22
python -B fig22_3_te_methylation_dosage.py ../figures/ch22
python -B fig22_4_class_bias_ratios.py ../figures/ch22
python -B fig22_5_short_deletion_bias.py ../figures/ch22
python -B fig22_6_subgenome_asymmetry.py ../figures/ch22
python -B ch23_gbgc_figures.py ../figures/ch23
python -B fig23_3_gc_transmission.py ../figures/ch23
python -B fig23_4_har_gbgc_classes.py ../figures/ch23
python -B ch24_codon_usage_figures.py ../figures/ch24
python -B fig24_3_bulmer_equilibrium.py ../figures/ch24
python -B fig24_4_separating_forces.py ../figures/ch24
python -B ch25_centromere_drive_figures.py ../figures/ch25
python -B fig25_3_female_meiosis_drive.py ../figures/ch25
python -B fig25_4_satellite_turnover_routes.py ../figures/ch25
python -B fig25_5_female_male_meiosis_cost.py ../figures/ch25
python -B fig25_6_satellite_cenpa_suppressor.py ../figures/ch25
python -B ch26_sex_chromosome_figures.py ../figures/ch26
python -B fig26_3_faster_x_ne_scaling.py ../figures/ch26
python -B fig26_4_strata_degeneration.py ../figures/ch26
python -B ch27_dmi_figures.py ../figures/ch27
python -B fig27_3_bdmi_fitness_ridge.py ../figures/ch27
python -B fig27_4_higher_order_snowball.py ../figures/ch27
python -B ch28_epigenetic_inheritance_figures.py ../figures/ch28
python -B fig28_3_inter_vs_transgenerational.py ../figures/ch28
python -B fig28_4_sequence_vs_epiallele.py ../figures/ch28
python -B ch29_pangenome_figures.py ../figures/ch29
python -B fig29_3_arabidopsis_pangenome_occupancy.py ../figures/ch29
python -B fig29_4_hgt_call_criteria.py ../figures/ch29
python -B ch30_missing_heritability_figures.py ../figures/ch30
python -B fig30_3_height_heritability_estimators.py ../figures/ch30
python -B fig30_4_omnigenic_cis_trans.py ../figures/ch30
python -B ch31_quantitative_figures.py ../figures/ch31
python -B ch32_colonisation_figures.py ../figures/ch32
python -B ch33_coevolution_figures.py ../figures/ch33
python -B ch34_immune_receptor_figures.py ../figures/ch34
python -B ch35_gene_regulation_figures.py ../figures/ch35
python -B ch36_regulation_form_figures.py ../figures/ch36
python -B ch37_robustness_figures.py ../figures/ch37
python -B ch38_floral_abc_figures.py ../figures/ch38
python -B ch39_rna_world_figures.py ../figures/ch39
python -B ch40_domains_endosymbiosis_figures.py ../figures/ch40
python -B ch41_fitness_landscapes_figures.py ../figures/ch41
python -B ch42_time_series_adna_figures.py ../figures/ch42
python -B ch43_local_adaptation_rescue_figures.py ../figures/ch43
python -B fig44_1_chesson_coexistence.py ../figures/ch44
python -B fig44_2_richness_productivity.py ../figures/ch44
python -B fig44_3_four_processes_continuum.py ../figures/ch44
python -B fig44_4_early_warning_tipping.py ../figures/ch44
python -B fig45_1_plasticity_first_accommodation.py ../figures/ch45
python -B fig45_2_niche_construction_inheritance.py ../figures/ch45
python -B fig45_3_plasticity_evidence_continuum.py ../figures/ch45
python -B fig45_4_eco_evolutionary_feedbacks.py ../figures/ch45
python -B fig46_1_hamiltons_rule_levels.py ../figures/ch46
python -B fig46_2_monogamy_social_chromosome.py ../figures/ch46
python -B fig46_3_parent_of_origin_imprinting.py ../figures/ch46
python -B fig46_4_crispr_homing_gene_drive.py ../figures/ch46
python -B fig47_1_crispr_spacer_memory.py ../figures/ch47
python -B fig47_2_defence_islands.py ../figures/ch47
python -B fig47_3_holobiont_vs_community.py ../figures/ch47
python -B fig47_4_trained_immunity.py ../figures/ch47
python -B fig48_1_loop_extrusion_domains.py ../figures/ch48
python -B fig48_2_enhancer_condensates.py ../figures/ch48
python -B fig48_3_lncrna_modes.py ../figures/ch48
python -B fig48_4_plant_chromatin_architecture.py ../figures/ch48
python -B fig49_1_morphogen_reaction_diffusion.py ../figures/ch49
python -B fig49_2_turing_digits_skin.py ../figures/ch49
python -B fig49_3_reprogramming_cell_atlases.py ../figures/ch49
python -B fig49_4_callus_regeneration.py ../figures/ch49
python -B fig50_1_auxin_phyllotaxis.py ../figures/ch50
python -B fig50_2_flc_cold_memory.py ../figures/ch50
python -B fig50_3_c4_grass_origins.py ../figures/ch50
python -B fig50_4_grapevine_sex_locus.py ../figures/ch50
python -B fig51_1_prebiotic_synthesis_routes.py ../figures/ch51
python -B fig51_2_protocell_rna_copying.py ../figures/ch51
python -B fig51_3_luca_reconstructions.py ../figures/ch51
python -B fig51_4_minimal_synthetic_cells.py ../figures/ch51
python -B fig52_1_snowflake_yeast_multicellularity.py ../figures/ch52
python -B fig52_2_cne_and_evolutionary_ratchets.py ../figures/ch52
python -B fig52_3_cheater_suppression_transitions.py ../figures/ch52
python -B fig52_4_cancer_multicellular_breakdown.py ../figures/ch52
python -B fig53_1_ani_recombination_discontinuities.py ../figures/ch53
python -B fig53_2_pangenome_growth_and_u_curve.py ../figures/ch53
python -B fig53_3_rhizobia_agrobacterium_pangenomes.py ../figures/ch53
python -B fig53_4_expanded_tree_of_life_uncultured.py ../figures/ch53
python -B fig54_1_viral_origin_hypotheses_chimeric.py ../figures/ch54
python -B fig54_2_giant_virus_genomes_diversity.py ../figures/ch54
python -B fig54_3_viral_megataxonomy_networks.py ../figures/ch54
python -B fig54_4_plant_viroids_grapevine_mixed_infections.py ../figures/ch54
python -B fig55_1_betalactamase_landscape_constrained_paths.py ../figures/ch55
python -B fig55_2_drug_sequences_collateral_sensitivity_steering.py ../figures/ch55
python -B fig55_3_community_assembly_family_convergence.py ../figures/ch55
python -B fig55_4_vineyard_botrytis_fungicide_resistance.py ../figures/ch55
python -B fig56_1_multistage_clonal_evolution_heterogeneity.py ../figures/ch56
python -B fig56_2_normal_tissue_somatic_mutations_clones.py ../figures/ch56
python -B fig56_3_petos_paradox_scaling_defences.py ../figures/ch56
python -B fig56_4_plant_somatic_variants_grapevine_chimerism.py ../figures/ch56
python -B fig57_1_selection_force_evolutionary_theories.py ../figures/ch57
python -B fig57_2_mortality_diversity_extrinsic_scaling.py ../figures/ch57
python -B fig57_3_epigenetic_clocks_noise_mortality.py ../figures/ch57
python -B fig57_4_hallmarks_interventions_plant_ageing.py ../figures/ch57
python -B fig58_1_predictive_processing_visuomotor_mismatch.py ../figures/ch58
python -B fig58_2_engram_labelling_systems_consolidation.py ../figures/ch58
python -B fig58_3_drosophila_connectome_constrained_models.py ../figures/ch58
python -B fig59_1_ffl_motif_dynamics.py ../figures/ch59
python -B fig59_2_expression_noise_decomposition.py ../figures/ch59
python -B fig59_3_fba_essentiality_evolution.py ../figures/ch59
python -B fig60_1_variation_graph_sv.py ../figures/ch60
python -B fig60_2_complete_chromosome.py ../figures/ch60
python -B fig60_3_sv_counts_technologies.py ../figures/ch60
python -B fig60_4_grapevine_structural_variants.py ../figures/ch60
python -B fig61_1_tree_sequence_arg.py ../figures/ch61
python -B fig61_2_supervised_ml_workflow.py ../figures/ch61
python -B fig61_3_protein_structure_scale.py ../figures/ch61
python -B fig61_4_sequence_to_function.py ../figures/ch61
python -B fig62_1_crispr_dsb_repair_vs_prime_editing.py ../figures/ch62
python -B fig62_2_anopheles_gene_drive_dynamics.py ../figures/ch62
python -B fig62_3_minimal_bacterial_genome_reduction.py ../figures/ch62
python -B appA_status_figures.py ../figures/appA
```

Needs Python 3 with numpy and matplotlib (Liberation Sans font recommended). Outputs are PNG and SVG.

## Licence

Book text and the book’s own figures: CC BY 4.0. Scripts: MIT, as for the rest of the repository. Reproduced published figures keep their original licence (stated in each caption). See [LICENSE.md](LICENSE.md).
