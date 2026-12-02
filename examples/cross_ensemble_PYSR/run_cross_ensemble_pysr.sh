#!/bin/bash
#SBATCH --job-name=cross_pysr
#SBATCH --partition=9a14a
#SBATCH --account=tangsiqi
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=192        # Allocate all 192 CPU cores in 9a14a partition
#SBATCH --output=cross_pysr_%j.log

# ==============================================================================
# Cross-Ensemble Intrinsic Topological Symbolic Regression on WHU-HPC (9a14a)
# ==============================================================================

# Activate conda environment
source ~/miniconda3/etc/profile.d/conda.sh 2>/dev/null || source ~/.bashrc
conda activate topoHBNet_env

# Elevate file descriptor limit to prevent socket connection drops during 192-worker parallel spawning
ulimit -n 65536 2>/dev/null || ulimit -n $(ulimit -Hn) 2>/dev/null || true

# Set PySR/juliacall thread environment variables to 1 (using 192 multiprocessing workers)
export JULIA_NUM_THREADS=1
export PYTHON_JULIACALL_THREADS=1
export PYTHON_JULIACALL_HANDLE_SIGNALS=yes
export JULIA_WORKER_TIMEOUT=300
export PYTHONUNBUFFERED=1

# Restrict linear algebra libraries to 1 thread to prevent thread explosion
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export NUMEXPR_MAX_THREADS=1
export OPENBLAS_NUM_THREADS=1
export CUDA_VISIBLE_DEVICES=""

# Offline flags for PySR and Julia on compute nodes
export PYTHON_JULIAPKG_OFFLINE=yes
export JULIA_PKG_OFFLINE=true
export JULIA_DEPOT_PATH="/scratch/tangsiqi/julia_depot"

# Point to Conda's modern C++ standard library (GLIBCXX fix)
export LD_LIBRARY_PATH="$CONDA_PREFIX/lib:$LD_LIBRARY_PATH"

# Change to the submit directory
if [ -n "$SLURM_SUBMIT_DIR" ]; then
    cd "$SLURM_SUBMIT_DIR"
else
    cd "$(dirname "$0")"
fi

echo "============================================================"
echo "  Cross-Ensemble Intrinsic Topological & Symbolic Analysis"
echo "  Target Properties: LBHB_Fraction, H2O2, star_OH"
echo "  Node: $(hostname)  |  Partition: 9a14a  |  Cores: 192"
echo "  Working Dir: $(pwd)"
echo "  Conda Env: $CONDA_DEFAULT_ENV"
echo "  Start Time: $(date)"
echo "============================================================"

# Ensure clean from-scratch execution by safely archiving previous results
if [ -d "cross_ensemble_correlation_results" ]; then
    echo "  [From-Scratch Setup] Archiving previous results to cross_ensemble_correlation_results_backup..."
    rm -rf cross_ensemble_correlation_results_backup 2>/dev/null
    mv cross_ensemble_correlation_results cross_ensemble_correlation_results_backup
fi

# Run the cross-ensemble intrinsic analysis and symbolic regression pipeline
python -u correlate_cross_ensemble_intrinsic.py \
    --examples-dir .. \
    --output-dir cross_ensemble_correlation_results \
    --target-var LBHB_Fraction H2O2 star_OH \
    --n-clusters 0 \
    --run-pysr \
    --pysr-iterations 200 \
    --pysr-runs 10 \
    --pysr-populations 576 \
    --pysr-population-size 50 \
    --pysr-ncycles-per-iteration 2500 \
    --pysr-maxsize 20 \
    --pysr-maxdepth 10 \
    --pysr-parsimony 1e-5 \
    --pysr-adaptive-parsimony-scaling 1000.0 \
    --select-k-features 25 \
    --pysr-procs 192 \
    --batching \
    --batch-size 4096

EXIT_CODE=$?

echo "============================================================"
echo "  Job finished with exit code: $EXIT_CODE"
echo "  End Time: $(date)"
echo "============================================================"

exit $EXIT_CODE

