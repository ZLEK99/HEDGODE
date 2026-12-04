# Training and evaluation protocol

## Training

- initialize Python, NumPy, and PyTorch with the selected seed;
- use the dataset-specific values in `configs/hyperparameters.json`;
- optimize validation MAE with Adam and select the checkpoint with minimum
  validation loss after curriculum completion;
- use isolated output directories for every dataset, variant, and seed;
- never reuse an optimizer state across different structural variants.

Conceptual invocation used by the consolidated training package:

```text
python <trainer> --dataset <name> --device cuda:0 --seed <seed> \
  --context-channels 4 --context-fusion concat_mlp \
  --partition-strategy fixed --solver euler --step-size 0.25
```

## Evaluation

1. Load the best validation checkpoint.
2. Disable gradient computation and enable evaluation mode.
3. Preserve test-set chronological order.
4. Inverse-transform predictions with training-set observation statistics.
5. Compute MAE, RMSE, and MAPE separately for every horizon and report their
   arithmetic mean across horizons.
6. For five-seed experiments, report the arithmetic mean and sample standard
   deviation (`ddof=1`) over seeds 2022--2026.

## Representation analysis

Extract the four pre-fusion branch outputs of the Full model and compute the
mean position-wise cosine similarity over test samples, history steps, and
nodes. The released matrices can be plotted with:

```bash
python analysis/plot_branch_similarity.py --input <matrix.csv> --output <stem>
```

