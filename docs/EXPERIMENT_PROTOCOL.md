# Experiment protocol

- Chronological train/validation/test split: 60%/20%/20%.
- Full context configuration: four branches with Concat-MLP fusion.
- Full hierarchy: fixed offline node-to-region assignment with 10 regions.
- Graph ODE solver: fixed-step Euler over `[0,1]`, step size 0.25.
- Fine-grained ablations: seed 2026.
- Multi-seed reporting: seeds 2022, 2023, 2024, 2025, and 2026.
- Metrics: horizon-wise MAE, RMSE, and MAPE, followed by the arithmetic mean
  over prediction horizons.
- Multi-seed statistics: arithmetic mean and sample standard deviation
  (`ddof=1`).

Dataset-specific window lengths and feature dimensions are described in
`config/example_config.json` and `DATA_FEATURES.md`.

