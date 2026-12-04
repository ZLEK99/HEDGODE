# Processed-data manifest

Expected processed split files:

```text
<dataset>/<window>/train.npz
<dataset>/<window>/val.npz
<dataset>/<window>/test.npz
<dataset>/<window>/train_cluster.npz
<dataset>/<window>/val_cluster.npz
<dataset>/<window>/test_cluster.npz
<dataset>/adj_mat.pkl
<dataset>/adj_mat_cluster.pkl
<dataset>/transmit.csv
```

Each split archive contains `x`, `y`, `x_offsets`, and `y_offsets`. Node inputs
have shape `[samples, input_length, nodes, node_features]`; region inputs use
the same sample/window ordering with `regions` in place of `nodes`.

Processed arrays are omitted from the GitHub supplement because of repository
size and data-redistribution constraints. The preprocessing specification and
non-model scripts are included, while source-data access follows the respective
dataset terms.

