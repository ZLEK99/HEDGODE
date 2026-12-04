# HEDGODE Supplementary Material

This repository provides the experimental protocol, preprocessing utilities,
configuration records, sanitized numerical outputs, and representation-analysis
figures used in the revision.

## Included

- dataset and feature definitions used by the added experiments;
- context-channel and fusion ablation settings;
- sanitized released result tables (no local paths or checkpoint locations);
- branch-wise cosine-similarity matrices and publication figures;
- evaluation definitions and high-level model/interface pseudocode.

## Artifact availability

- the core HEDGODE model implementation;
- Node/Region Graph ODE vector fields and graph operators;
- Transmit, Gate, temporal-convolution, and decoder implementations;
- training engine, checkpoint loading logic, and trained weights;
- raw or processed datasets whose redistribution is not authorized.

The consolidated training/model implementation and checkpoint instructions are
planned for the archival release upon publication.

## Repository contents

```text
configs/       Experiment definitions and dataset dimensions
docs/          Method/interface description and feature audit
preprocessing/ Non-model data preparation and hierarchy-construction utilities
results/       Sanitized metrics and branch-similarity matrices
figures/       Reviewer-analysis figures in PNG and vector PDF
analysis/      Standalone validation/plotting utility for released matrices
```

## Verify the released branch analysis

The matrices in `results/branch_similarity/` contain the mean cosine similarity
between corresponding pre-fusion branch representations over all test samples,
time steps, and nodes. To regenerate the figures from the released matrices:

```bash
python analysis/plot_branch_similarity.py \
  --input results/branch_similarity/sst_bohai_cosine_similarity.csv \
  --output figures/sst_bohai_branch_cosine
```

Use the analogous PeMS04 CSV for the traffic panel.

## Scope of interpretation

Low off-diagonal cosine similarity supports representation diversity and argues
against complete branch collapse. It does not by itself establish causal
environment disentanglement or a one-to-one correspondence between a branch and
a physical environmental factor.

The fine-grained context-ablation table should be added only after its values
have been reconciled with the final server runs used in the manuscript. Local
intermediate outputs are intentionally excluded to avoid publishing a table
that conflicts with the submitted revision.

