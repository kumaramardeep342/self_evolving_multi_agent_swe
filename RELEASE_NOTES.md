# Release `v1.0.0` : Initial Audited 40-Scenario ADAS Benchmark

**Release Date:** November 29, 2026  
**Scope:** ASPICE `SYS.2` (Requirements) $\leftrightarrow$ `SYS.5` (Verification) across ADAS & SOTIF scenarios

## 1. What’s Included in `v1.0.0`

- **Frozen Benchmark Corpus (`dataset/dataset.json`):** 40 curated automotive scenarios spanning longitudinal control, lateral intervention, integrated cruising, and SOTIF degraded-sensor conditions.
- **Audited Artifact Counts:**
  - **40** scenarios (`AUTO-(LONG|LAT|CRUISE|SOTIF)-XXX`)
  - **63** `decomposition_targets` (sub-intents / operational modes)
  - **49** `formal_requirements` (`SYS.2` specifications with ASIL and `timing_ftti_ms` bounds)
  - **56** `verification_test_cases` (`SYS.5` test vectors across `Nominal_Operational`, `Boundary_Equivalence`, and `Negative_Fault_Injection`)
- **Schema & Deterministic Validation:** Validated against `dataset/schema.json` and deterministic invariant checks (`validate_scenarios.py`, `compile_dataset.py`, `count_per_scenario.py`, and summary/assertion audit scripts under `dataset/scripts/`).

## 2. Intention & Baseline Purpose

- Establishes a **fixed, versioned ground-truth baseline (`v1.0.0`)** so model comparisons (`Qwen3.5-9B`, `Qwen3.8-27B`, `gpt-oss-20b`), baseline architectures (Monolithic vs. Generic MAS vs. Self-Evolving MAS), and component ablations (`A1–A5`) are evaluated against an unchanging dataset.
- Enables reproducible tracking of **Pass@1**, **bipartite traceability closure ($\tau_{\text{graph}}$)**, **Backward Transfer ($\text{BWT} \ge 0$)**, and **Defect Recurrence ($\rho_{\text{defect}}$)** prior to dataset expansion or rule refinement.

## 3. Known Limitations & Improvement Targets for `v1.1+`

- **Timing / Latency Test Coverage:** Current `verification_test_cases` contain `0` entries explicitly tagged for timing/latency tolerance (`Timing_Tolerance`); adding dedicated timing/latency test vectors is targeted for a future minor release (`v1.1.0`) after initial benchmarking.
- **Scenario & Assertion Depth:** Post-benchmark error analysis across the 40 scenarios will guide targeted additions of edge/negative test cases and schema/provenance refinements without altering `v1.0.0` baseline results.