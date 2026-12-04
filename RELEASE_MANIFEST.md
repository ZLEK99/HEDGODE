# Release manifest

## Public review-stage files

- `README.md` and `DISCLOSURE.md`
- `configs/experimental_settings.json`
- `configs/hyperparameters.json`
- `configs/random_seeds.json`
- `configs/graph_ode_solver.json`
- `docs/MODEL_INTERFACE.md`
- `docs/DATA_FEATURES.md`
- `docs/PREPROCESSING.md`
- `docs/NODE_REGION_CONSTRUCTION.md`
- `docs/TRAINING_AND_EVALUATION.md`
- `docs/DATA_MANIFEST.md`
- `preprocessing/*.py`
- `results/efficiency_pems04.csv`
- `results/branch_similarity/*.csv`
- `figures/branch_cosine_comparison.{png,pdf}`
- `analysis/plot_branch_similarity.py`

## Explicitly excluded

- `model.py`, `ODE.py`, `layer.py`, `engine.py`, `utils.py`, and `util.py`
- all `train*.py` and executable experiment launchers
- datasets and generated NPZ archives
- checkpoints, predictions, optimizer states, and logs
- machine paths, usernames, credentials, and environment-specific metadata
- unresolved intermediate result tables that do not match the final manuscript

## Planned complete release

The post-acceptance package is planned to add the complete model and training
source, dependency lock/environment file, preprocessing entry points, final
experiment commands, and checkpoint/data acquisition instructions.

