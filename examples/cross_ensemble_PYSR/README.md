# Cross-Ensemble Intrinsic Topological Machine Learning & PySR Symbolic Regression

This directory contains the cross-ensemble intrinsic symbolic regression and machine learning analysis pipeline for the `topoHBNet` project and PNAS manuscript:
**"Interfacial oxygen restores hydrogen peroxide formation at charged silicone–water interfaces"**

---

## 1. Physical Motivation & Analysis Architecture

### 1.1 Why Pool All 6 Ensembles at $W=S=1$?
Rather than imposing an artificial sliding-window block average or restricting discovery to single trajectories where macroscopic state parameters ($E_{\mathrm{Lang}}$, $\varepsilon_{\mathrm{eff}}$, surface charge $\sigma$, interfacial $\mathrm{O}_2$) have zero variance, this pipeline directly pools all $6 \times 8,001 = 48,006$ frames ($W=S=1$) across the complete $2 \times 3$ state space:
1. `cp2k_aimd_nofield-without-O2_truncatedtraj` (Uncharged, $\mathrm{O}_2$-free)
2. `cp2k_aimd_nofield-with-O2-interface_truncatedtraj` (Uncharged, interfacial $\mathrm{O}_2$)
3. `cp2k_aimd_nofield-with-O2-water_truncatedtraj` (Uncharged, bulk $\mathrm{O}_2$)
4. `cp2k_aimd_charged-surface-without-O2_truncatedtraj` (Charged, $\mathrm{O}_2$-free)
5. `cp2k_aimd_charged-surface-with-O2-interface_truncatedtraj` (Charged, interfacial $\mathrm{O}_2$, reactive)
6. `cp2k_aimd_charged-surface-with-O2-water_truncatedtraj` (Charged, bulk $\mathrm{O}_2$)

### 1.2 Unbiased Intrinsic Discovery (No Pre-Imposed Volcano)
In single-trajectory regressions, constants like $E_{\mathrm{Lang}}$ cannot appear because their variance is zero within the trajectory. Across the pooled 48,006 frames, however, both local topological fluctuations (e.g., $\beta_1$, $C_{\triangle}$, $f_{\mathrm{LBHB}}$, Grotthuss wire length, $S_{n\mathrm{D}m\mathrm{A}}$) and macroscopic boundary parameters ($E_{\mathrm{Lang}}$, $E_{\mathrm{Poisson}}$, $\varepsilon_{\mathrm{eff}}$, $\sigma$) vary simultaneously.

**Crucially, no mathematical form (such as a Gaussian window or "volcano law") is pre-imposed.** PySR searches the open space of analytical expressions using fundamental physical operators:
$$\mathcal{O} = \{ +, -, \times, /, \exp, \ln \}$$
with strict structural constraints:
- Nested transcendental functions (e.g. $\exp(\exp(x))$) are strictly forbidden (`nested_constraints={"exp": {"exp": 0, "log": 0}, "log": {"exp": 0, "log": 0}}`).
- Maximum complexity is bounded ($L \le 20$ tree nodes, `maxdepth=10`) with adaptive parsimony scaling (`parsimony=1e-5`, `adaptive_parsimony_scaling=1000.0`) to give multi-variable cross-ensemble laws enough room for subtree crossover without overfitting.
- Chemical species counts (`OH_minus`, `H2O`, `H3O_plus`, `O2`, etc.) are strictly excluded from the predictor matrix $X$ to prevent trivial atom-conservation / stoichiometric leakage, and RF-guided pre-screening (`--select-k-features 25`) retains all 23 core topological/electrostatic invariants plus the highest-signal coordination microstates.
- SIMD-aligned mini-batch evaluation (`batching=True`, `batch_size=4096`) and balanced island cycles (`ncycles_per_iteration=2500`, `populations=576`) provide fast evolutionary updates across the 48,006 frames.

### 1.3 Subprocess Isolation & Zero-Leak Architecture
To guarantee 100% stability across all 30 evolutionary runs (3 target properties $\times$ 10 random seeds) on supercomputer nodes:
- Each independent PySR evolutionary run executes in its own **isolated OS subprocess** (`start_new_session=True`).
- When an evolutionary run completes and writes its Pareto front to disk, the child process exits immediately via `os._exit(0)`.
- The Linux kernel instantly reaps all child Julia worker processes, resets open file descriptors (`ulimit -n 65536`), and releases all physical RAM back to the operating system.
- An integrated watchdog monitor tracks execution time (with a 45-minute timeout and automatic retry up to 3 attempts), preventing any hanging processes or inter-worker socket deadlocks from stalling the master job.

---

## 2. Directory Structure

```text
cross_ensemble_PYSR/
├── correlate_cross_ensemble_intrinsic.py   # Main analysis, RF attribution & PySR pipeline
├── equilibration_utils.py                  # Module for equilibration & trajectory tools
├── run_cross_ensemble_pysr.sh             # SLURM submission script for WHU-HPC (9a14a)
└── README.md                               # This documentation
```

---

## 3. Execution on Wuhan University Supercomputer (WHU-HPC)

### 3.1 Upload to Supercomputer
From your local terminal, sync this directory to the supercomputer:
```bash
# Upload cross_ensemble_PYSR to WHU-HPC
rsync -avzP /Users/siqi/GitHub/topoHBNet/examples/cross_ensemble_PYSR/ \
    tangsiqi@hpc.whu.edu.cn:/scratch/tangsiqi/topoHBNet/examples/cross_ensemble_PYSR/
```

### 3.2 Submit the SLURM Batch Job
Log in to the supercomputer and submit the job to the 192-core `9a14a` partition. The submission script will automatically archive any prior results to `cross_ensemble_correlation_results_backup` and run cleanly from scratch:
```bash
ssh tangsiqi@hpc.whu.edu.cn
cd /scratch/tangsiqi/topoHBNet/examples/cross_ensemble_PYSR

# Submit job (192 CPU cores on partition 9a14a, runs cleanly from scratch without partition time cutoffs)
sbatch run_cross_ensemble_pysr.sh
```

### 3.3 Monitor Job Progress
```bash
# Check queue status
squeue -u tangsiqi

# Follow live output logs
tail -f cross_pysr_*.log
```

### 3.4 Fast Interactive Dry-Run / Smoke Test
To verify the Julia and PySR runtime on a login node or interactive session without waiting for a full 10-run evolution:
```bash
conda activate topoHBNet_env

# Run a quick 2-generation test with 1 seed on 16 cores
python -u correlate_cross_ensemble_intrinsic.py \
    --examples-dir .. \
    --output-dir test_quick_pysr \
    --target-var LBHB_Fraction \
    --run-pysr \
    --pysr-iterations 2 \
    --pysr-runs 1 \
    --pysr-procs 16 \
    --batching
```

---

## 4. Pipeline Outputs & Artifacts

All outputs will be saved in `cross_ensemble_correlation_results/`:

| Artifact | Format | Description |
| :--- | :---: | :--- |
| `aligned_cross_ensemble_topology_transport.csv` | CSV | Unified master dataset ($48,006$ frames $\times$ all descriptors). |
| `raw_data_csv/system_level_summary_table.csv` | CSV | Average physical metrics ($E_{\mathrm{Lang}}$, $\varepsilon_{\mathrm{eff}}$, $\beta_1$, etc.) per system. |
| `cross_correlation_heatmap.png` / `.csv` | PNG / CSV | Pearson cross-correlation matrix across all physical descriptors. |
| `cross_ensemble_clusters_tnn_space.png` | PNG | K-Means clustering visualization in topological embedding space (PC1 vs PC2). |
| `cross_ensemble_cluster_statistics.csv` | CSV | Physical properties and composition breakdown for each topological cluster. |
| `species_predictability_leaderboard.png` / `.csv` | PNG / CSV | Random Forest cross-validated $R^2$ scores across all 15 reactive species. |
| `rf_feature_importance_<target>.png` / `.csv` / `.json` | Multi | 10-seed Random Forest feature attribution ranking (mean $\pm$ std). |
| `discovered_physical_law_<target>.md` | Markdown | Publication-ready analytical report with Pareto front, consensus equations, and descriptor stability. |
| `raw_data_csv/pysr_consensus_equations_<target>.csv` | CSV | Voting leaderboard for discovered mathematical laws across 10 random seeds. |
| `raw_data_csv/pysr_feature_stability_<target>.csv` | CSV | Recurrence frequency of each physical descriptor across all evolved equations. |

---

## 5. Command-Line Arguments Reference

```text
usage: correlate_cross_ensemble_intrinsic.py [-h] [--examples-dir EXAMPLES_DIR]
                                             [--output-dir OUTPUT_DIR]
                                             [--target-var TARGET_VAR [TARGET_VAR ...]]
                                             [--n-clusters N_CLUSTERS]
                                             [--include-transport-features]
                                             [--run-pysr]
                                             [--pysr-iterations PYSR_ITERATIONS]
                                             [--pysr-runs PYSR_RUNS]
                                             [--pysr-populations PYSR_POPULATIONS]
                                             [--pysr-population-size PYSR_POPULATION_SIZE]
                                             [--pysr-ncycles-per-iteration PYSR_NCYCLES]
                                             [--pysr-maxsize PYSR_MAXSIZE]
                                             [--pysr-procs PYSR_PROCS]
                                             [--batching] [--no-batching]
                                             [--batch-size BATCH_SIZE]
```

