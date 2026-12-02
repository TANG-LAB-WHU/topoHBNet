#!/usr/bin/env python3

"""
Cross-Ensemble Intrinsic Topological Machine Learning & Symbolic Regression.

This script implements Step 66-level data-driven law discovery across the entire
2 x 3 orthogonal state-space matrix of electrified & non-electrified PDMS-water interfaces:
1. cp2k_aimd_nofield-without-O2_truncatedtraj
2. cp2k_aimd_nofield-with-O2-interface_truncatedtraj
3. cp2k_aimd_nofield-with-O2-water_truncatedtraj
4. cp2k_aimd_charged-surface-without-O2_truncatedtraj
5. cp2k_aimd_charged-surface-with-O2-interface_truncatedtraj
6. cp2k_aimd_charged-surface-with-O2-water_truncatedtraj

Key Principles:
- Complete parameter space (W = S = 1): Full concatenation of all 6 x 8,001 = 48,006 frames.
- Exhaustive feature incorporation: 
    * Simplicial topological invariants (n_hbonds, betti_0, betti_1, betti_2, euler_characteristic)
    * Persistent homology & graph clustering (clustering_coefficient, total_persistence, feature counts, lifetimes)
    * Water coordination states (26 states: state_0D1A ... state_free_H2O)
    * Dynamic interfacial geometry & H-bonds (Z_GDS_A, HBonds_per_Interfacial_Water, N_Interfacial_Water)
    * Electrostatic & dielectric properties (E_Poisson_peak_Vnm, E_Langevin_peak_Vnm, cos_theta_peak, eps_eff_interfacial, eps_eff_global, potential_drop_V, interface_cutoff_A, tau_HB_fs, surface_charge_mC_m2)
    * Transport metrics (LBHB_Fraction, Avg_Wire_Length, Hodge_Gradient_Pct, Hodge_Curl_Pct, Hodge_Harmonic_Pct)
- Unbiased Intrinsic Search:
    * No forced "volcano" or "gaussian" structural constraints.
    * Only physically rigorous operations (+, -, *, /, exp, log) with strict anti-nesting constraints.
- Multi-run evolutionary Pareto stability and consensus voting (10 runs with distinct seeds).
"""

import os
import sys
import json
import argparse
import re
import math
import time
import signal
import subprocess
from pathlib import Path
from collections import Counter
from typing import Optional, List, Dict, Tuple, Union, Any

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Add topoHBNet package root to sys.path
package_root = Path(__file__).resolve().parent.parent.parent
if str(package_root) not in sys.path:
    sys.path.insert(0, str(package_root))

# Try importing sklearn
try:
    from sklearn.cluster import KMeans
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import silhouette_score, calinski_harabasz_score, davies_bouldin_score
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

# Try importing seaborn
try:
    import seaborn as sns
    HAS_SEABORN = True
except ImportError:
    HAS_SEABORN = False

# Try importing PySR
try:
    import pysr
    from pysr import PySRRegressor
    HAS_PYSR = True
except ImportError:
    HAS_PYSR = False


def natural_sort_key(s: str) -> list:
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', str(s))]


def sanitize_feature_name(name: str) -> str:
    """Sanitize variable names for Julia and PySR compatibility."""
    s = str(name).strip()
    # Distinctly encode water cluster oligomers to prevent collision with peroxide (e.g. (H2O)2 -> cluster_H2O_2 vs H2O2)
    s = re.sub(r'\(H2O\)(\d+)', r'cluster_H2O_\1', s)
    s = s.replace("state_free H2O", "state_free_H2O")
    s = s.replace("*OH", "star_OH")
    s = s.replace("H3O+", "H3O_plus")
    s = s.replace("OH-", "OH_minus")
    s = s.replace("O2*-", "O2_star_minus")
    s = s.replace("HO2*", "HO2_star")
    s = s.replace("O*", "O_star")
    s = s.replace("H*", "H_star")
    s = s.replace("O2^2-", "O2_2minus")
    s = s.replace("H3O2-", "H3O2_minus")
    s = s.replace("H5O2+", "H5O2_plus")
    s = s.replace("H5O3-", "H5O3_minus")
    s = s.replace("H7O3+", "H7O3_plus")
    s = s.replace("H7O4-", "H7O4_minus")
    s = s.replace("H9O4+", "H9O4_plus")
    s = s.replace("HO2-", "HO2_minus")
    s = s.replace(" ", "_").replace("-", "_").replace("+", "_plus").replace("*", "_star")
    s = s.replace("(", "").replace(")", "").replace("^", "")
    return s


# Explicitly categorize chemical species observables (Y) and transport metrics so species never leak into predictors (X)
CHEMICAL_SPECIES_SET = {
    "cluster_H2O_2", "cluster_H2O_3", "cluster_H2O_4", "cluster_H2O_5", "cluster_H2O_6",
    "star_OH", "H_star", "H2", "H2O", "H2O2", "H3O_plus", "H3O2_minus",
    "H5O2_plus", "H5O3_minus", "H7O3_plus", "H7O4_minus", "H9O4_plus",
    "HO2_star", "HO2_minus", "O_star", "O2", "O2_star_minus", "O2_2minus",
    "OH_minus", "H3O3", "H5O4", "H4O2", "O3", "HO3"
}

TRANSPORT_METRICS_SET = {
    "LBHB_Fraction", "Avg_Wire_Length", "Hodge_Gradient_Pct", "Hodge_Curl_Pct", "Hodge_Harmonic_Pct"
}

CORE_PHYSICAL_INVARIANTS = [
    "n_hbonds", "betti_0", "betti_1", "euler_characteristic",
    "clustering_coefficient", "total_persistence_H0", "total_persistence_H1",
    "n_features_H0", "n_features_H1", "mean_lifetime_H0", "mean_lifetime_H1",
    "Z_GDS_A", "N_Interfacial_Water", "HBonds_per_Interfacial_Water", "interface_cutoff_A",
    "E_Langevin_peak_Vnm", "E_Poisson_peak_Vnm", "cos_theta_peak",
    "eps_eff_interfacial", "eps_eff_global", "potential_drop_V",
    "surface_charge_mC_m2", "tau_HB_fs"
]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Cross-Ensemble Intrinsic Topological ML & Symbolic Regression",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument('--examples-dir', type=str, default='..',
                        help='Path to the directory containing all 6 cp2k_aimd_*_truncatedtraj directories')
    parser.add_argument('--output-dir', '-o', type=str, default='cross_ensemble_correlation_results',
                        help='Output directory for cross-ensemble analysis results')
    parser.add_argument('--target-var', nargs='+', type=str, default=['LBHB_Fraction', 'H2O2', 'star_OH'],
                        help='Target variables for Random Forest attribution and PySR symbolic regression')
    parser.add_argument('--n-clusters', type=int, default=0,
                        help='Number of K-Means clusters for topological states (0 means auto-select based on 4-metric consensus)')
    parser.add_argument('--include-transport-features', action='store_true', default=True,
                        help='IncludeLBHB_Fraction as a candidate physical bridge descriptor when modeling reactive species (H2O2, star_OH)')
    
    # PySR symbolic regression options
    parser.add_argument('--run-pysr', action='store_true',
                        help='Execute PySR Symbolic Regression across the multi-trajectory dataset')
    parser.add_argument('--pysr-iterations', type=int, default=200,
                        help='Number of global iterations/generations per PySR evolutionary run')
    parser.add_argument('--pysr-runs', type=int, default=10,
                        help='Number of independent PySR runs with distinct random seeds for stability voting')
    parser.add_argument('--pysr-populations', type=int, default=576,
                        help='Number of parallel populations/islands to evolve (3x 192 cores)')
    parser.add_argument('--pysr-population-size', type=int, default=50,
                        help='Number of candidate equations per island')
    parser.add_argument('--pysr-ncycles-per-iteration', type=int, default=2500,
                        help='Number of evolutionary cycles per iteration per island')
    parser.add_argument('--pysr-maxsize', type=int, default=20,
                        help='Maximum complexity / tree nodes for discovered physical equations')
    parser.add_argument('--pysr-maxdepth', type=int, default=10,
                        help='Maximum tree depth for discovered physical equations')
    parser.add_argument('--pysr-crossover-prob', type=float, default=0.06,
                        help='Crossover probability for genetic evolution')
    parser.add_argument('--pysr-parsimony', type=float, default=1e-5,
                        help='Parsimony complexity penalty weight (calibrated for 1e-7 MSE scale)')
    parser.add_argument('--pysr-adaptive-parsimony-scaling', type=float, default=1000.0,
                        help='Adaptive parsimony scaling factor to ensure uniform exploration across complexity tiers')
    parser.add_argument('--select-k-features', type=int, default=25,
                        help='Select top-K non-zero-inflated physical features (combining core invariants + top RF coordination states) for PySR; set 0 to pass all ~53 features')
    parser.add_argument('--pysr-procs', type=int, default=192,
                        help='Number of CPU processes allocated for PySR multiprocessing on supercomputer')
    parser.add_argument('--allow-trig', action='store_true', default=False,
                        help='Allow trigonometric operators (sin, cos). Default False to enforce strictly physical algebraic & exponential scaling')
    parser.add_argument('--batching', action='store_true', default=True,
                        help='Use mini-batch evaluation for fast gradient/MSE evaluations on 48,006 frames')
    parser.add_argument('--no-batching', action='store_false', dest='batching',
                        help='Disable mini-batching, evaluate on full 48,006 frames on each step')
    parser.add_argument('--batch-size', type=int, default=4096,
                        help='Mini-batch size when batching is enabled (power-of-2 aligned for AVX SIMD vectorization)')
    parser.add_argument('--pysr-run-timeout', type=int, default=2700,
                        help='Watchdog timeout in seconds per independent PySR run (default 2700s = 45 min)')
    parser.add_argument('--pysr-max-retries', type=int, default=3,
                        help='Maximum number of retries per independent PySR run upon unexpected failure')
    parser.add_argument('--single-pysr-run-config', type=str, default=None,
                        help='Internal worker mode: path to single PySR run JSON config for isolated subprocess execution')
    
    return parser.parse_args()


# ==============================================================================
# Step 1: Load and Merge 6 Truncated Trajectories (48,006 Frames, All Features)
# ==============================================================================
def load_and_merge_all_systems(examples_dir: Path, output_dir: Path) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Traverse all 6 truncated trajectory directories, extract all features, and merge into one unified dataset."""
    expected_systems = [
        "cp2k_aimd_nofield-without-O2_truncatedtraj",
        "cp2k_aimd_nofield-with-O2-interface_truncatedtraj",
        "cp2k_aimd_nofield-with-O2-water_truncatedtraj",
        "cp2k_aimd_charged-surface-without-O2_truncatedtraj",
        "cp2k_aimd_charged-surface-with-O2-interface_truncatedtraj",
        "cp2k_aimd_charged-surface-with-O2-water_truncatedtraj"
    ]
    
    print("\n" + "=" * 80)
    print("  [Step 1] Loading and Merging 6 Trajectories into Unified Master Dataset")
    print("=" * 80)
    print(f"  Searching in: {examples_dir.resolve()}")

    candidate_dirs = []
    for s_name in expected_systems:
        p = examples_dir / s_name
        if p.exists() and p.is_dir():
            candidate_dirs.append(p)
        else:
            # Fallback for alternative naming
            matches = list(examples_dir.glob(f"*{s_name.split('_')[2]}*truncatedtraj"))
            if matches:
                candidate_dirs.append(matches[0])
            else:
                raise FileNotFoundError(f"Missing required trajectory directory: {s_name} in {examples_dir}")

    candidate_dirs = sorted(candidate_dirs, key=lambda p: natural_sort_key(p.name))
    print(f"  Found all {len(candidate_dirs)} trajectory directories:")
    for idx, d in enumerate(candidate_dirs, 1):
        print(f"    {idx}. {d.name}")

    dfs = []
    system_summaries = []

    for d in candidate_dirs:
        sys_key = d.name.replace("cp2k_aimd_", "").replace("_truncatedtraj", "")
        print(f"\n  Processing: {d.name} (Key: {sys_key})")

        # 1. Primary aligned topology & transport dataset
        main_csv = d / "topology_transport_correlation_results" / "aligned_topology_transport.csv"
        if not main_csv.exists():
            raise FileNotFoundError(f"Missing aligned_topology_transport.csv in {d}")
        df = pd.read_csv(main_csv)
        print(f"    Loaded aligned topology & transport: {df.shape[0]} frames x {df.shape[1]} columns")

        # 2. Merge Graph Clustering Coefficient
        c_csv = d / "topoHBNet-run-ml" / "raw_data_csv" / "clustering_coefficient.csv"
        if c_csv.exists():
            df_c = pd.read_csv(c_csv).rename(columns={"time_fs": "Time_fs"})
            df = pd.merge_asof(
                df.sort_values("Time_fs"),
                df_c[["Time_fs", "clustering_coefficient"]].sort_values("Time_fs"),
                on="Time_fs", direction="nearest"
            )
            print("    Merged clustering_coefficient.csv")

        # 3. Merge Persistent Homology Dynamics
        p_csv = d / "topoHBNet-run-ml" / "raw_data_csv" / "persistence_dynamics.csv"
        if p_csv.exists():
            df_p = pd.read_csv(p_csv).rename(columns={"time_fs": "Time_fs"})
            p_cols = [c for c in df_p.columns if c not in ["frame_idx", "time_ps"]]
            df = pd.merge_asof(
                df.sort_values("Time_fs"),
                df_p[p_cols].sort_values("Time_fs"),
                on="Time_fs", direction="nearest"
            )
            print("    Merged persistence_dynamics.csv")

        # 4. Merge Electrostatics & Dielectric Saturation
        ef_json = d / "interfacial_analysis_results" / "electric_field_results.json"
        if not ef_json.exists():
            raise FileNotFoundError(f"Missing electric_field_results.json in {d}")
        with open(ef_json, "r", encoding="utf-8") as f:
            ef_data = json.load(f)

        df["E_Poisson_peak_Vnm"] = ef_data["poisson_summary"]["peak_electric_field_V_per_m"] / 1e9
        df["E_Langevin_peak_Vnm"] = ef_data["langevin_summary"]["peak_electric_field_V_per_m"] / 1e9
        df["cos_theta_peak"] = ef_data["langevin_summary"]["peak_cos_theta_avg"]
        df["eps_eff_interfacial"] = ef_data["dielectric_saturation_summary"]["interfacial_eps_eff_at_dipole_peak"]
        df["eps_eff_global"] = ef_data["dielectric_saturation_summary"]["eps_eff_global_peak_ratio"]
        df["potential_drop_V"] = ef_data["poisson_summary"]["potential_drop_V"]

        # 5. Merge H-Bond Lifetime
        stat_json = d / "topoHBNet-run-ml" / "statistics_summary.json"
        tau_val = 0.0
        if stat_json.exists():
            with open(stat_json, "r", encoding="utf-8") as f:
                st_data = json.load(f)
            tau_val = st_data.get("advanced_statistics", {}).get("lifetime", {}).get("mean_fs", 0.0)
        df["tau_HB_fs"] = tau_val

        # 6. Merge Interfacial Cutoff
        inter_json = d / "interfacial_analysis_results" / "interfacial_analysis_results.json"
        cutoff_val = 0.0
        if inter_json.exists():
            with open(inter_json, "r", encoding="utf-8") as f:
                it_data = json.load(f)
            cutoff_val = it_data.get("interface_cutoff", 0.0)
        df["interface_cutoff_A"] = cutoff_val

        # 7. Add Surface Contact Charge and System Key
        df["surface_charge_mC_m2"] = -3.8 if "charged" in d.name else 0.0
        df["system_name"] = sys_key
        
        # Summary for sanity check
        summary_entry = {
            "system_name": sys_key,
            "frames": len(df),
            "E_Lang_Vnm": float(df["E_Langevin_peak_Vnm"].iloc[0]),
            "E_Poisson_Vnm": float(df["E_Poisson_peak_Vnm"].iloc[0]),
            "eps_eff_peak": float(df["eps_eff_interfacial"].iloc[0]),
            "tau_HB_fs": float(df["tau_HB_fs"].iloc[0]),
            "mean_betti_1": float(df["betti_1"].mean()) if "betti_1" in df.columns else 0.0,
            "mean_LBHB_pct": float(df["LBHB_Fraction"].mean() * 100) if "LBHB_Fraction" in df.columns else 0.0,
            "mean_H2O2": float(df["H2O2"].mean()) if "H2O2" in df.columns else 0.0,
            "mean_star_OH": float(df["*OH"].mean()) if "*OH" in df.columns else (float(df["star_OH"].mean()) if "star_OH" in df.columns else 0.0)
        }
        system_summaries.append(summary_entry)
        # Sanitize column names for this system
        df = df.rename(columns={c: sanitize_feature_name(c) for c in df.columns})
        df = df.loc[:, ~df.columns.duplicated()]

        dfs.append(df)

    # Concatenate all 6 trajectories
    df_all = pd.concat(dfs, ignore_index=True)
    df_all = df_all.loc[:, ~df_all.columns.duplicated()]

    # Fill NaNs with 0.0 (physically representing unobserved coordination states or absent transient species)
    nan_count = df_all.isna().sum().sum()
    if nan_count > 0:
        print(f"\n  [Data Hygiene] Imputing {nan_count} absent microstate/species counts with 0.0.")
        df_all = df_all.fillna(0.0)

    # Save output master CSV
    output_dir.mkdir(parents=True, exist_ok=True)
    raw_csv_dir = output_dir / "raw_data_csv"
    raw_csv_dir.mkdir(parents=True, exist_ok=True)

    master_csv = output_dir / "aligned_cross_ensemble_topology_transport.csv"
    df_all.to_csv(master_csv, index=False)
    print(f"\n  [Success] Saved Cross-Ensemble Master Dataset ({df_all.shape[0]} frames x {df_all.shape[1]} cols) to:")
    print(f"    {master_csv}")

    # Save system-level summary table
    df_summary = pd.DataFrame(system_summaries)
    summary_csv = raw_csv_dir / "system_level_summary_table.csv"
    df_summary.to_csv(summary_csv, index=False)
    print(f"  [Success] Saved System-Level Summary CSV to: {summary_csv}")
    print("\n" + df_summary.to_string(index=False))

    return df_all, {"system_summaries": system_summaries}


# ==============================================================================
# Step 2: Pearson Cross-Correlation Heatmap
# ==============================================================================
def plot_cross_correlation(df: pd.DataFrame, feature_cols: List[str], target_cols: List[str], output_dir: Path):
    """Plot cross-correlation heatmap between physical candidate features and target properties."""
    print("\n" + "=" * 80)
    print("  [Step 2] Computing Cross-Ensemble Pearson Correlation Matrix")
    print("=" * 80)

    valid_feats = [f for f in feature_cols if f in df.columns and df[f].std() > 1e-6]
    valid_targets = [t for t in target_cols if t in df.columns and df[t].std() > 1e-6]

    # Select representative subset of features for clean visualization if too many features
    key_features = [
        "E_Langevin_peak_Vnm", "E_Poisson_peak_Vnm", "eps_eff_interfacial", "tau_HB_fs",
        "surface_charge_mC_m2", "betti_1", "n_hbonds", "clustering_coefficient",
        "total_persistence_H1", "N_Interfacial_Water", "HBonds_per_Interfacial_Water", "Z_GDS_A",
        "state_2D2A", "state_1D2A", "state_1D1A", "state_2D1A", "state_1D3A", "state_2D0A",
        "LBHB_Fraction", "Hodge_Gradient_Pct", "H3O_plus", "star_OH", "H2O2"
    ]
    vis_feats = [f for f in key_features if f in df.columns and f in valid_feats]

    corr_sub = df[vis_feats].corr(method='pearson')

    # Save raw cross-correlation matrix
    raw_csv_dir = output_dir / "raw_data_csv"
    corr_csv = raw_csv_dir / "cross_correlation_matrix.csv"
    corr_sub.to_csv(corr_csv)
    print(f"  Saved full Pearson correlation matrix CSV: {corr_csv}")

    plt.figure(figsize=(14, 12))
    if HAS_SEABORN:
        sns.heatmap(
            corr_sub, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1.0, vmax=1.0,
            linewidths=0.5, cbar_kws={"label": "Pearson Correlation (r)"},
            annot_kws={"size": 8}
        )
    else:
        im = plt.imshow(corr_sub.values, cmap="RdBu_r", vmin=-1.0, vmax=1.0, aspect='auto')
        plt.colorbar(im, label="Pearson Correlation (r)")
        plt.xticks(np.arange(len(vis_feats)), vis_feats, rotation=45, ha='right', fontsize=8)
        plt.yticks(np.arange(len(vis_feats)), vis_feats, fontsize=8)

    plt.title("Cross-Ensemble Correlation: Electrostatics, Topology & Reactive Dynamics (48,006 Frames)",
              fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    out_png = output_dir / "cross_correlation_heatmap.png"
    plt.savefig(out_png, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved Cross-Correlation Heatmap plot: {out_png}")


# ==============================================================================
# Step 3: K-Means Topological Clustering across Cross-Ensemble Space
# ==============================================================================
def analyze_cross_ensemble_states(df: pd.DataFrame, n_clusters: int, output_dir: Path):
    """Cluster H-bond networks across all 48,006 frames in TNN PC space."""
    if not HAS_SKLEARN or "PC1" not in df.columns or "PC2" not in df.columns:
        print("  [Notice] Skipping K-Means state clustering (sklearn missing or PC1/PC2 absent).")
        return

    print("\n" + "=" * 80)
    print("  [Step 3] K-Means Clustering on Cross-Ensemble Topological Embedding Space")
    print("=" * 80)

    features = df[["PC1", "PC2"]].values
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features)

    # Diagnostic loop (2 to 8 clusters)
    k_range = range(2, 9)
    inertias, sil_scores, ch_scores, db_scores = [], [], [], []
    sample_size = min(8000, len(features_scaled))

    for k in k_range:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = km.fit_predict(features_scaled)
        inertias.append(km.inertia_)
        sil_scores.append(silhouette_score(features_scaled, labels, sample_size=sample_size, random_state=42))
        ch_scores.append(calinski_harabasz_score(features_scaled, labels))
        db_scores.append(davies_bouldin_score(features_scaled, labels))

    k_list = list(k_range)
    best_k_sil = k_list[np.argmax(sil_scores)]
    best_k_ch = k_list[np.argmax(ch_scores)]
    best_k_db = k_list[np.argmin(db_scores)]

    # Elbow via maximum curvature
    k_arr = np.array(k_list, dtype=float)
    inertia_arr = np.array(inertias, dtype=float)
    p1, p2 = np.array([k_arr[0], inertia_arr[0]]), np.array([k_arr[-1], inertia_arr[-1]])
    line_vec = p2 - p1
    line_len = np.linalg.norm(line_vec)
    line_unit = line_vec / line_len if line_len > 0 else line_vec
    distances = [np.linalg.norm(np.array([k_arr[i], inertia_arr[i]]) - (p1 + np.dot(np.array([k_arr[i], inertia_arr[i]]) - p1, line_unit) * line_unit)) for i in range(len(k_list))]
    best_k_elbow = k_list[np.argmax(distances)]

    vote_counts = Counter([best_k_elbow, best_k_sil, best_k_ch, best_k_db])
    max_votes = max(vote_counts.values())
    consensus_candidates = sorted([k for k, v in vote_counts.items() if v == max_votes])
    optimal_k = consensus_candidates[0]
    final_k = optimal_k if n_clusters <= 0 else n_clusters
    print(f"  [Clustering Consensus] Best K={final_k} (Elbow={best_k_elbow}, Sil={best_k_sil}, CH={best_k_ch}, DB={best_k_db})")

    # Fit final model
    kmeans = KMeans(n_clusters=final_k, random_state=42, n_init=10)
    df["Topological_State"] = kmeans.fit_predict(features_scaled)

    # Plot Diagnostics
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    axes[0, 0].plot(k_range, inertias, 'o-', color='#3498DB', lw=2)
    axes[0, 0].set_title("(a) Elbow Method", fontweight='bold')
    axes[0, 1].plot(k_range, sil_scores, 's-', color='#E74C3C', lw=2)
    axes[0, 1].set_title("(b) Silhouette Score", fontweight='bold')
    axes[1, 0].plot(k_range, ch_scores, 'D-', color='#2ECC71', lw=2)
    axes[1, 0].set_title("(c) Calinski-Harabasz Index", fontweight='bold')
    axes[1, 1].plot(k_range, db_scores, '^-', color='#9B59B6', lw=2)
    axes[1, 1].set_title("(d) Davies-Bouldin Index", fontweight='bold')
    for ax in axes.flat:
        ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "topological_clustering_diagnostics.png", dpi=300)
    plt.close()

    # Plot Cluster Space colored by System
    plt.figure(figsize=(9, 7))
    colors = ['#1F77B4', '#2CA02C', '#7F7F7F', '#C0392B', '#8E44AD', '#D35400']
    unique_systems = df["system_name"].unique()
    for s_idx, sys_name in enumerate(unique_systems):
        sub_d = df[df["system_name"] == sys_name]
        plt.scatter(sub_d["PC1"], sub_d["PC2"], s=10, alpha=0.4,
                    color=colors[s_idx % len(colors)], label=sys_name, edgecolors='none')
    plt.xlabel("Topological Neural Embedding PC1", fontsize=11)
    plt.ylabel("Topological Neural Embedding PC2", fontsize=11)
    plt.title("Cross-Ensemble Topological Embedding Space (48,006 Frames)", fontsize=12, fontweight='bold')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=9)
    plt.grid(True, alpha=0.2)
    plt.tight_layout()
    plt.savefig(output_dir / "topological_states_space.png", dpi=300)
    plt.close()

    # Profiling by State
    profile_cols = [c for c in ["LBHB_Fraction", "betti_1", "n_hbonds", "H2O2", "star_OH", "H3O_plus", "E_Langevin_peak_Vnm"] if c in df.columns]
    state_profiles = df.groupby("Topological_State")[profile_cols].mean()
    raw_csv_dir = output_dir / "raw_data_csv"
    state_profiles.to_csv(raw_csv_dir / "topological_states_profiles.csv")
    print(f"  Saved Cluster Profiles to: {raw_csv_dir / 'topological_states_profiles.csv'}")


# ==============================================================================
# Step 4: Full Predictability Benchmark Leaderboard (Random Forest R^2)
# ==============================================================================
def evaluate_all_species_predictability(df: pd.DataFrame, feature_cols: List[str], output_dir: Path):
    """Evaluate Random Forest R^2 score for every target species and transport property."""
    if not HAS_SKLEARN:
        return

    print("\n" + "=" * 80)
    print("  [Step 4] Evaluating Cross-Ensemble Topological Predictability Leaderboard")
    print("=" * 80)

    # Candidate targets
    candidate_targets = [
        "LBHB_Fraction", "H2O2", "star_OH", "H3O_plus", "OH_minus", "O2", "O2_star_minus",
        "HO2_star", "H_star", "H2", "H3O2_minus", "H5O2_plus", "Hodge_Harmonic_Pct"
    ]
    valid_targets = [t for t in candidate_targets if t in df.columns and df[t].std() > 1e-6]

    results = []
    for target in valid_targets:
        # Features exclude the target itself and metadata
        X_cols = [c for c in feature_cols if c != target and c not in ["PC1", "PC2", "system_name", "Time_fs", "frame_idx"]]
        X = df[X_cols].values
        y = df[target].values

        rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
        rf.fit(X, y)
        r2 = float(rf.score(X, y))
        results.append({"Target_Property": target, "Random_Forest_R2": r2, "Sample_Count": len(y)})
        print(f"    Target: {target:22s} | Cross-Ensemble Random Forest R^2 = {r2:.4f}")

    if results:
        df_r2 = pd.DataFrame(results).sort_values("Random_Forest_R2", ascending=False)
        raw_csv_dir = output_dir / "raw_data_csv"
        out_csv = raw_csv_dir / "all_species_topological_r2_scores.csv"
        df_r2.to_csv(out_csv, index=False)
        print(f"\n  [Success] Saved Full Species Predictability Leaderboard: {out_csv}")


# ==============================================================================
# Step 5: Random Forest Feature Importance Attribution
# ==============================================================================
def run_random_forest_attribution(df: pd.DataFrame, feature_cols: List[str], target_var: str, output_dir: Path):
    """Run Random Forest feature attribution for a specific target with 10 random seeds."""
    if not HAS_SKLEARN or target_var not in df.columns or df[target_var].std() <= 1e-6:
        return None

    print(f"\n--- Running Random Forest Feature Importance Attribution for: {target_var} ---")
    safe_name = sanitize_feature_name(target_var)

    X_cols = [c for c in feature_cols if c != target_var and c not in ["PC1", "PC2", "system_name", "Time_fs", "frame_idx"]]
    X = df[X_cols].values
    y = df[target_var].values

    importances_runs = []
    r2_runs = []

    for seed in range(42, 52):
        rf = RandomForestRegressor(n_estimators=100, random_state=seed, oob_score=True, n_jobs=-1)
        rf.fit(X, y)
        importances_runs.append(rf.feature_importances_)
        r2_runs.append(rf.oob_score_)

    imp_mean = np.mean(importances_runs, axis=0)
    imp_std = np.std(importances_runs, axis=0)
    r2_mean = float(np.mean(r2_runs))
    r2_std = float(np.std(r2_runs))

    sorted_indices = np.argsort(imp_mean)[::-1]
    sorted_features = [X_cols[i] for i in sorted_indices]
    sorted_means = imp_mean[sorted_indices]
    sorted_stds = imp_std[sorted_indices]

    # Save to CSV
    raw_csv_dir = output_dir / "raw_data_csv"
    df_imp = pd.DataFrame({
        "Rank": range(1, len(sorted_features) + 1),
        "Feature": sorted_features,
        "Importance_Mean": sorted_means,
        "Importance_Std": sorted_stds
    })
    imp_csv = raw_csv_dir / f"topological_feature_importance_{safe_name}.csv"
    df_imp.to_csv(imp_csv, index=False)

    # Save JSON
    imp_json = {
        "_target_variable": target_var,
        "_oob_R2_mean": r2_mean,
        "_oob_R2_std": r2_std,
        "feature_importances": {feat: {"mean": float(m), "std": float(s)} for feat, m, s in zip(sorted_features, sorted_means, sorted_stds)}
    }
    with open(output_dir / f"topological_importance_{safe_name}.json", "w", encoding="utf-8") as f:
        json.dump(imp_json, f, indent=4)

    # Plot top 15 features
    top_n = min(15, len(sorted_features))
    plt.figure(figsize=(9, 6))
    y_pos = np.arange(top_n)
    
    # Categorical colors
    colors = []
    for f in sorted_features[:top_n]:
        if "Langevin" in f or "Poisson" in f or "eps" in f or "potential" in f:
            colors.append("#E67E22")  # Orange: Electrostatics
        elif "betti" in f or "hbonds" in f or "persistence" in f or "clustering" in f:
            colors.append("#8E44AD")  # Purple: Topology
        elif "state" in f:
            colors.append("#27AE60")  # Green: Coordination states
        elif "GDS" in f or "Interfacial" in f:
            colors.append("#2980B9")  # Blue: Interfacial geometry
        else:
            colors.append("#7F8C8D")  # Grey: Others

    plt.barh(y_pos[::-1], sorted_means[:top_n], xerr=sorted_stds[:top_n], color=colors[::-1],
             alpha=0.88, edgecolor="none", capsize=3)
    plt.yticks(y_pos[::-1], sorted_features[:top_n], fontsize=9)
    plt.xlabel("Cross-Ensemble Relative Feature Importance", fontsize=11)
    plt.title(f"Random Forest Predictors of {target_var} Across 6 Systems\n(OOB R² = {r2_mean:.3f} ± {r2_std:.3f})",
              fontsize=12, fontweight='bold')
    plt.grid(True, alpha=0.2, axis='x')
    plt.tight_layout()
    plt.savefig(output_dir / f"topological_feature_importance_{safe_name}.png", dpi=300)
    plt.close()

    print(f"  [Success] Random Forest R^2 = {r2_mean:.3f} | Top Predictor: {sorted_features[0]} ({sorted_means[0]:.4f})")
    print(f"  Saved plot: {output_dir / f'topological_feature_importance_{safe_name}.png'}")
    return df_imp


# ==============================================================================
# Step 6: Multi-Run PySR Symbolic Regression with OS-Level Subprocess Isolation
# ==============================================================================
def run_single_pysr_worker(config_path_str: str):
    """
    Dedicated worker process running in an isolated OS process for a single PySR evolutionary run.
    When finished (or upon unrecoverable failure), it saves results and calls os._exit()
    so the OS kernel immediately reaps all child Julia workers, file descriptors, and sockets.
    """
    config_path = Path(config_path_str)
    if not config_path.exists():
        print(f"[Subprocess Worker Error] Config path does not exist: {config_path}", file=sys.stderr)
        os._exit(1)

    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    npz_path = Path(config["npz_path"])
    if not npz_path.exists():
        print(f"[Subprocess Worker Error] NPZ dataset path does not exist: {npz_path}", file=sys.stderr)
        os._exit(1)

    data = np.load(npz_path, allow_pickle=True)
    X = data["X"]
    y = data["y"]
    feature_names = list(data["feature_names"])
    target_var = str(config["target_var"])
    seed = int(config["seed"])
    run_output_dir = Path(config["run_output_dir"])
    run_output_dir.mkdir(parents=True, exist_ok=True)

    pysr_params = dict(config["pysr_params"])
    pysr_params["random_state"] = seed
    pysr_params["tempdir"] = str(run_output_dir)
    pysr_params["output_directory"] = str(run_output_dir)
    pysr_params["delete_tempfiles"] = False
    pysr_params["warm_start"] = False
    pysr_params["progress"] = False
    pysr_params["input_stream"] = "devnull"

    print(f"\n[Subprocess Worker PID {os.getpid()}] Starting Independent PySR Run (Target: {target_var}, Seed: {seed})")
    print(f"[Subprocess Worker PID {os.getpid()}] Output Dir: {run_output_dir}")
    sys.stdout.flush()

    if not HAS_PYSR:
        print("[Subprocess Worker Error] PySR is not installed in the worker environment!", file=sys.stderr)
        os._exit(1)

    try:
        regressor = PySRRegressor(**pysr_params)
        regressor.fit(X, y, variable_names=feature_names)

        pareto_df = regressor.equations_
        pareto_csv_path = run_output_dir / "pareto_front.csv"
        pareto_df.to_csv(pareto_csv_path, index=False)

        valid_eqs = pareto_df[pareto_df['complexity'] > 1]
        if len(valid_eqs) > 0:
            best_eq = valid_eqs.loc[valid_eqs['score'].idxmax()]['sympy_format']
        else:
            best_eq = regressor.sympy()

        # Canonicalize floats to 3 significant figures
        try:
            from sympy import Float
            replacements = {}
            for a in best_eq.atoms(Float):
                val = float(a)
                if val == 0:
                    replacements[a] = 0.0
                else:
                    try:
                        rounded_val = round(val, 3 - int(math.floor(math.log10(abs(val)))) - 1)
                        replacements[a] = rounded_val
                    except Exception:
                        replacements[a] = val
            rounded_eq = best_eq.xreplace(replacements)
            best_eq_str = str(rounded_eq)
        except Exception:
            best_eq_str = str(best_eq)

        result_json = {
            "status": "success",
            "seed": seed,
            "target_var": target_var,
            "best_equation": best_eq_str,
            "pareto_csv": str(pareto_csv_path)
        }
        with open(run_output_dir / "run_result.json", "w", encoding="utf-8") as f:
            json.dump(result_json, f, indent=2)

        print(f"[Subprocess Worker PID {os.getpid()}] Run Completed Successfully! Best Analytical Law: {target_var} = {best_eq_str}")
        sys.stdout.flush()

    except Exception as e:
        import traceback
        traceback.print_exc()
        sys.stderr.flush()
        result_json = {
            "status": "error",
            "seed": seed,
            "target_var": target_var,
            "error": str(e)
        }
        with open(run_output_dir / "run_result.json", "w", encoding="utf-8") as f:
            json.dump(result_json, f, indent=2)
        os._exit(1)

    # Kernel-level immediate termination: kills this subprocess and frees all 192 worker sockets
    os._exit(0)


def run_symbolic_regression_intrinsic(
    df: pd.DataFrame,
    feature_cols: List[str],
    target_var: str,
    output_dir: Path,
    rf_importance_df: Optional[pd.DataFrame] = None,
    niterations: int = 200,
    n_runs: int = 10,
    procs: int = 192,
    populations: int = 576,
    population_size: int = 50,
    ncycles_per_iteration: int = 2500,
    maxsize: int = 20,
    maxdepth: int = 10,
    crossover_prob: float = 0.06,
    parsimony: float = 1e-5,
    adaptive_parsimony_scaling: float = 1000.0,
    select_k_features: int = 25,
    allow_trig: bool = False,
    batching: bool = True,
    batch_size: int = 4096,
    run_timeout_seconds: int = 2700,
    max_retries: int = 3
) -> None:
    """
    Run 10 independent PySR evolutionary runs to discover intrinsic mathematical equations.
    Each independent run executes inside an isolated OS subprocess to guarantee zero worker accumulation,
    zero socket handle exhaustion, and zero memory leaks.
    """
    if not HAS_PYSR:
        print("\n" + "!" * 80)
        print("  [Notice] PySR is not installed in the current environment.")
        print("           When running on WHU-HPC, ensure `conda activate topoHBNet_env` is active.")
        print("           Skipping symbolic regression step for now.")
        print("!" * 80)
        return

    safe_name = sanitize_feature_name(target_var)
    print("\n" + "=" * 80)
    print(f"  [Step 6] Running Intrinsic PySR Symbolic Regression for Target: '{target_var}'")
    print(f"           Multi-Run Subprocess-Isolated Stability Selection ({n_runs} Independent Evolutionary Campaigns)")
    print("=" * 80)

    # Filter features: physically interpretable, non-constant, exclude target, chemical species, and blackbox TNN PCA
    X_cols = [
        c for c in feature_cols
        if c != target_var
        and c not in CHEMICAL_SPECIES_SET
        and c not in ["PC1", "PC2", "system_name", "Time_fs", "frame_idx"]
        and df[c].std() > 1e-6
    ]

    # Pre-screen zero-inflated rare coordination states while guaranteeing all core physical invariants are retained
    if select_k_features > 0 and len(X_cols) > select_k_features:
        mandatory_cols = [c for c in CORE_PHYSICAL_INVARIANTS if c in X_cols]
        if target_var != "LBHB_Fraction" and "LBHB_Fraction" in X_cols and "LBHB_Fraction" not in mandatory_cols:
            mandatory_cols.append("LBHB_Fraction")

        if rf_importance_df is not None and "Feature" in rf_importance_df.columns:
            ranked_cols = [c for c in rf_importance_df["Feature"].tolist() if c in X_cols]
        else:
            ranked_cols = X_cols

        selected_cols = list(mandatory_cols)
        for c in ranked_cols:
            if len(selected_cols) >= max(select_k_features, len(mandatory_cols)):
                break
            if c not in selected_cols:
                selected_cols.append(c)
        print(f"  [Feature Pre-Screening] Filtered {len(X_cols)} physical descriptors down to {len(selected_cols)} high-signal descriptors")
        print(f"                          (retaining all {len(mandatory_cols)} core topological/electrostatic invariants + top RF coordination states).")
        X_cols = selected_cols

    X_val = np.ascontiguousarray(df[X_cols].values, dtype=np.float64)
    y_val = np.ascontiguousarray(df[target_var].values, dtype=np.float64)

    print(f"  Input features count: {len(X_cols)} physical descriptors on {X_val.shape[0]} total samples.")
    print(f"  Features: {', '.join(X_cols)}")

    # Prepare persistent dataset cache for isolated worker subprocesses
    target_runs_dir = output_dir / f"pysr_runs_{safe_name}"
    target_runs_dir.mkdir(parents=True, exist_ok=True)
    npz_path = target_runs_dir / f"dataset_{safe_name}.npz"
    np.savez_compressed(npz_path, X=X_val, y=y_val, feature_names=X_cols)
    print(f"  Cached standardized input dataset to: {npz_path}")

    # Configure strictly physical operators
    binary_ops = ["+", "-", "*", "/"]
    unary_ops = ["exp", "log"]
    if allow_trig:
        unary_ops.extend(["sin", "cos"])

    # Strict anti-nesting constraints to prevent unphysical explosions like exp(exp(x)) or / inside /
    nested_constraints = {
        "exp": {"exp": 0, "log": 0},
        "log": {"exp": 0, "log": 0},
        "/": {"/": 1}
    }
    if allow_trig:
        nested_constraints["sin"] = {"sin": 0, "cos": 0}
        nested_constraints["cos"] = {"sin": 0, "cos": 0}

    # Graceful internal timeout slightly below watchdog timeout
    internal_timeout = min(2100, int(run_timeout_seconds * 0.8))

    pysr_params = {
        "niterations": niterations,
        "binary_operators": binary_ops,
        "unary_operators": unary_ops,
        "nested_constraints": nested_constraints,
        "populations": populations,
        "population_size": population_size,
        "ncycles_per_iteration": ncycles_per_iteration,
        "maxsize": maxsize,
        "maxdepth": maxdepth,
        "crossover_probability": crossover_prob,
        "parsimony": parsimony,
        "adaptive_parsimony_scaling": adaptive_parsimony_scaling,
        "procs": procs,
        "parallelism": "multiprocessing",
        "batching": batching,
        "batch_size": batch_size if batching else None,
        "warm_start": False,
        "elementwise_loss": "loss(prediction, target) = (prediction - target)^2",
        "model_selection": "best",
        "timeout_in_seconds": internal_timeout,
        "progress": False,
        "input_stream": "devnull",
        "verbosity": 1
    }

    all_runs_data = []
    best_equations = []

    script_path = str(Path(__file__).resolve())

    for run_idx in range(n_runs):
        seed = 42 + run_idx
        run_output_dir = target_runs_dir / f"run_{run_idx + 1}_{seed}"
        run_output_dir.mkdir(parents=True, exist_ok=True)

        config_dict = {
            "npz_path": str(npz_path.resolve()),
            "target_var": target_var,
            "seed": seed,
            "run_output_dir": str(run_output_dir.resolve()),
            "pysr_params": pysr_params
        }
        config_json_path = run_output_dir / "single_run_config.json"
        with open(config_json_path, "w", encoding="utf-8") as f:
            json.dump(config_dict, f, indent=2)

        run_completed = False
        for attempt in range(1, max_retries + 1):
            if attempt > 1:
                print(f"\n  [Auto-Retry] Initiating Attempt {attempt}/{max_retries} for Run {run_idx + 1} (Seed: {seed})...")
                time.sleep(5)

            print(f"\n>>> PySR Run {run_idx + 1}/{n_runs} (Seed: {seed}, Attempt: {attempt}/{max_retries}, Iterations: {niterations}) <<<")

            cmd = [
                sys.executable, "-u", script_path,
                "--single-pysr-run-config", str(config_json_path.resolve())
            ]

            log_path = run_output_dir / "pysr_evolution.log"
            start_time = time.time()
            timed_out = False

            with open(log_path, "w", encoding="utf-8") as log_file:
                # Launch isolated OS subprocess with independent process session (POSIX session leader)
                proc = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    bufsize=1,
                    start_new_session=True
                )

                try:
                    for line in proc.stdout:
                        sys.stdout.write(line)
                        sys.stdout.flush()
                        log_file.write(line)
                        log_file.flush()

                        if time.time() - start_time > run_timeout_seconds:
                            timed_out = True
                            break
                    proc.wait(timeout=15)
                except Exception as ex:
                    print(f"  [Subprocess Monitor Exception]: {ex}")

                if timed_out:
                    print(f"\n  [Watchdog Alert] Run {run_idx + 1} exceeded timeout limit of {run_timeout_seconds}s! Terminating process group...")
                    try:
                        os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                    except Exception:
                        pass
                    proc.wait()

            result_file = run_output_dir / "run_result.json"
            pareto_file = run_output_dir / "pareto_front.csv"

            if proc.returncode == 0 and result_file.exists() and pareto_file.exists():
                try:
                    with open(result_file, "r", encoding="utf-8") as rf:
                        run_res = json.load(rf)
                    if run_res.get("status") == "success":
                        pareto_df = pd.read_csv(pareto_file)
                        best_eq_str = run_res.get("best_equation", "")

                        all_runs_data.append({
                            "run": run_idx + 1,
                            "seed": seed,
                            "best_equation": best_eq_str,
                            "pareto_front": pareto_df
                        })
                        best_equations.append(best_eq_str)
                        print(f"  [Run {run_idx + 1} Success]: {target_var} = {best_eq_str}")
                        run_completed = True
                        break
                except Exception as parse_err:
                    print(f"  [Warning] Failed to parse result files for Run {run_idx + 1}: {parse_err}")

            print(f"  [Warning] PySR Run {run_idx + 1} (Seed: {seed}, Attempt {attempt}) did not complete cleanly (Exit Code: {proc.returncode}).")

        if not run_completed:
            print(f"  [Error] Run {run_idx + 1} (Seed: {seed}) failed after {max_retries} attempts.")

    if not all_runs_data:
        print(f"  [Error] No successful PySR runs completed for {target_var}.")
        return

    # Consensus Voting Analysis
    eq_counts = Counter(best_equations)
    most_common_eqs = eq_counts.most_common()

    # Feature Recurrence Analysis across all Pareto Equations
    feature_counts = {col: 0 for col in X_cols}
    total_equations = 0
    for run in all_runs_data:
        pareto = run["pareto_front"]
        for _, row in pareto.iterrows():
            total_equations += 1
            eq_str = str(row["sympy_format"])
            for col in X_cols:
                if col in eq_str:
                    feature_counts[col] += 1

    # Save Markdown Report
    md_path = output_dir / f"discovered_physical_law_{safe_name}.md"
    try:
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(f"# Cross-Ensemble Intrinsic Physical Law Discovery via PySR: `{target_var}`\n\n")
            f.write(f"This report presents the robust analytical constitutive equations discovered across the full 6-system orthogonal state space ({len(df)} production frames) using multi-run Symbolic Regression.\n\n")
            f.write(f"## 1. Experimental Settings\n")
            f.write(f"- **Target Property**: `{target_var}`\n")
            f.write(f"- **Total Samples Pooled**: {len(df)} frames (W=1, S=1 across 6 AIMD systems)\n")
            f.write(f"- **Total Independent PySR Runs**: {len(all_runs_data)}\n")
            f.write(f"- **Iterations Per Run**: {niterations}\n")
            f.write(f"- **Candidate Physical Descriptors**: {len(X_cols)} features ({', '.join([f'`{c}`' for c in X_cols])})\n\n")

            f.write(f"## 2. Robust Consensus Physical Laws (Voting Analysis)\n\n")
            f.write(f"| Rank | Discovered Analytical Law | Vote Count | Frequency | \n")
            f.write(f"| :---: | :--- | :---: | :---: |\n")
            for rank, (eq, count) in enumerate(most_common_eqs, 1):
                freq = (count / len(all_runs_data)) * 100
                f.write(f"| {rank} | `{target_var} = {eq}` | {count}/{len(all_runs_data)} | {freq:.1f}% |\n")
            f.write(f"\n")

            best_consensus_eq = most_common_eqs[0][0]
            latex_target = target_var.replace('_', '\\_')
            latex_eq = best_consensus_eq.replace('_', '\\_')
            f.write(f"> [!IMPORTANT]\n")
            f.write(f"> **Consensus Physical Law Discovered:**\n")
            f.write(f"> $${latex_target} = {latex_eq}$$\n")
            f.write(f"> This mathematical form emerged with {most_common_eqs[0][1]}/{len(all_runs_data)} consensus frequency across independent runs initialized from distinct random seeds.\n\n")

            f.write(f"## 3. Physical Descriptor Recurrence Stability Selection\n\n")
            f.write(f"| Physical Descriptor | Occurrence Count | Stability Score | Priority |\n")
            f.write(f"| :--- | :---: | :---: | :---: |\n")
            sorted_features = sorted(feature_counts.items(), key=lambda x: x[1], reverse=True)
            for feat, count in sorted_features:
                if count == 0:
                    continue
                stability = (count / total_equations) * 100 if total_equations > 0 else 0.0
                priority = "High" if stability > 50 else ("Medium" if stability > 20 else "Low")
                f.write(f"| `{feat}` | {count}/{total_equations} | {stability:.1f}% | {priority} |\n")
            f.write(f"\n")

            f.write(f"## 4. Pareto Front Details from All Independent Runs\n\n")
            for run in all_runs_data:
                f.write(f"<details>\n")
                f.write(f"<summary><b>Run {run['run']} (Seed: {run['seed']}) — Best Equation: `{run['best_equation']}`</b></summary>\n\n")
                f.write(f"| Complexity | Loss (MSE) | Score | Equation | Sympy Format |\n")
                f.write(f"| :---: | :---: | :---: | :--- | :--- |\n")
                for _, row in run["pareto_front"].iterrows():
                    f.write(f"| {row['complexity']} | {row['loss']:.6e} | {row.get('score', 0.0):.4f} | `{row['equation']}` | `{row['sympy_format']}` |\n")
                f.write(f"\n</details>\n\n")

        print(f"  [Success] Saved Markdown Report to: {md_path}")
    except Exception as e:
        print(f"  [Error] Failed to write Markdown report: {e}")

    # Export CSVs
    raw_csv_dir = output_dir / "raw_data_csv"
    eq_rows = []
    for rank, (eq, count) in enumerate(most_common_eqs, 1):
        eq_rows.append({
            "Rank": rank,
            "Target_Property": target_var,
            "Consensus_Equation": f"{target_var} = {eq}",
            "Vote_Count": count,
            "Total_Runs": len(all_runs_data),
            "Frequency_Pct": (count / len(all_runs_data)) * 100
        })
    pd.DataFrame(eq_rows).to_csv(raw_csv_dir / f"pysr_consensus_equations_{safe_name}.csv", index=False)

    stab_rows = []
    for feat, count in sorted_features:
        stab_rows.append({
            "Feature": feat,
            "Target_Property": target_var,
            "Occurrence_Count": count,
            "Total_Equations": total_equations,
            "Stability_Pct": (count / total_equations) * 100 if total_equations > 0 else 0.0
        })
    pd.DataFrame(stab_rows).to_csv(raw_csv_dir / f"pysr_feature_stability_{safe_name}.csv", index=False)
    print(f"  [Success] Saved PySR Consensus and Stability CSVs in: {raw_csv_dir}")
    return


# ==============================================================================
# Main Orchestration Pipeline
# ==============================================================================
def main():
    args = parse_args()

    # Check if invoked in single PySR subprocess worker mode
    if args.single_pysr_run_config is not None:
        run_single_pysr_worker(args.single_pysr_run_config)
        return

    examples_dir = Path(args.examples_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 80)
    print("  Cross-Ensemble Intrinsic Topological ML & Symbolic Regression Pipeline")
    print("=" * 80)
    print(f"  Examples Base Dir: {examples_dir.resolve()}")
    print(f"  Output Dir:        {output_dir.resolve()}")
    print(f"  Target Variables:  {args.target_var}")
    print(f"  Run PySR:          {args.run_pysr}")
    print("=" * 80)

    # 1. Load and merge datasets
    df_all, metadata = load_and_merge_all_systems(examples_dir, output_dir)

    # Separate feature categories: strictly isolate independent physical descriptors (X) from chemical species observables (Y)
    exclude_cols = ["system_name", "Time_fs", "frame_idx", "PC1", "PC2"]
    numeric_cols = [c for c in df_all.columns if pd.api.types.is_numeric_dtype(df_all[c]) and c not in exclude_cols]
    pure_physical_cols = [
        c for c in numeric_cols
        if c not in CHEMICAL_SPECIES_SET and c not in TRANSPORT_METRICS_SET and df_all[c].std() > 1e-6
    ]
    print(f"\n  [Feature Hygiene] Isolated {len(pure_physical_cols)} pure topological/electrostatic/structural predictors (excluded {len(CHEMICAL_SPECIES_SET)} chemical species from X to prevent stoichiometric leakage).")

    # Identify target properties
    target_list = []
    for item in args.target_var:
        parts = [sanitize_feature_name(p.strip()) for p in item.split(",") if p.strip()]
        for p in parts:
            if p in df_all.columns:
                target_list.append(p)
            else:
                # Check for unsanitized match
                for col in df_all.columns:
                    if sanitize_feature_name(col) == p or col == p:
                        target_list.append(col)
                        break

    target_list = list(dict.fromkeys(target_list))
    if not target_list:
        target_list = ["LBHB_Fraction", "H2O2", "star_OH"]
    print(f"  Final Targets to analyze: {target_list}")

    # 2. Pearson correlation (Pure physical predictors + LBHB vs Targets)
    corr_features = list(pure_physical_cols) + (["LBHB_Fraction"] if "LBHB_Fraction" in df_all.columns else [])
    corr_features = [c for c in corr_features if c not in target_list]
    plot_cross_correlation(df_all, corr_features, target_list, output_dir)

    # 3. K-Means clustering in TNN space
    analyze_cross_ensemble_states(df_all, args.n_clusters, output_dir)

    # 4. Predictability Leaderboard for all species using pure physical predictors
    evaluate_all_species_predictability(df_all, pure_physical_cols, output_dir)

    # 5. Random Forest & PySR for each target
    for target in target_list:
        print(f"\n" + "#" * 80)
        print(f"  Processing Target Property: '{target}'")
        print("#" * 80)

        # Construct physically rigorous predictor pool X:
        # - For LBHB_Fraction: strictly pure topological + interfacial + electrostatic descriptors (53 features)
        # - For reactive species (H2O2, star_OH): pure descriptors + LBHB_Fraction as physical bridge (54 features)
        feat_pool = [c for c in pure_physical_cols if c != target]
        if args.include_transport_features and target != "LBHB_Fraction" and "LBHB_Fraction" in df_all.columns:
            if "LBHB_Fraction" not in feat_pool:
                feat_pool.append("LBHB_Fraction")

        # Random Forest Attribution
        rf_imp_df = run_random_forest_attribution(df_all, feat_pool, target, output_dir)

        # PySR Symbolic Regression
        if args.run_pysr:
            run_symbolic_regression_intrinsic(
                df_all,
                feat_pool,
                target,
                output_dir,
                rf_importance_df=rf_imp_df,
                niterations=args.pysr_iterations,
                n_runs=args.pysr_runs,
                procs=args.pysr_procs,
                populations=args.pysr_populations,
                population_size=args.pysr_population_size,
                ncycles_per_iteration=args.pysr_ncycles_per_iteration,
                maxsize=args.pysr_maxsize,
                maxdepth=args.pysr_maxdepth,
                crossover_prob=args.pysr_crossover_prob,
                parsimony=args.pysr_parsimony,
                adaptive_parsimony_scaling=args.pysr_adaptive_parsimony_scaling,
                select_k_features=args.select_k_features,
                allow_trig=args.allow_trig,
                batching=args.batching,
                batch_size=args.batch_size,
                run_timeout_seconds=args.pysr_run_timeout,
                max_retries=args.pysr_max_retries
            )

    print("\n" + "=" * 80)
    print("  Cross-Ensemble Intrinsic Analysis Pipeline Completed Successfully!")
    print(f"  All outputs exported to: {output_dir.resolve()}")
    print("=" * 80)


if __name__ == "__main__":
    main()
