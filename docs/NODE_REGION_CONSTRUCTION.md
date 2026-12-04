# Node–region construction settings

The reported Full model uses a fixed node–region hierarchy constructed before
model training. The final experiment artifacts use 10 regions for both
SST-Bohai (135 nodes) and PeMS04 (307 nodes).

1. Construct the node graph from the dataset-specific spatial relation data.
2. Form a normalized graph Laplacian and use its low-frequency spectral
   embedding as the node descriptor.
3. Apply K-means to the spectral descriptors with `n_init=30` and
   `random_state=9`.
4. Encode the hard assignment as a binary node-to-region matrix `P` of shape
   `[N, C]`.
5. Pool the node adjacency through `P^T A P` to obtain the region relation
   structure, and aggregate node observations to construct region inputs.
6. Keep `P` fixed for training, validation, and testing in the Full model.

The adaptive-hierarchy controls used in the revision are separate comparisons:

- **Periodic latent reassignment:** update a hard assignment at a fixed
  five-epoch interval using K-means-like reassignment of exponentially averaged
  latent node-context descriptors.
- **Context-adaptive soft assignment:** calculate sample-dependent soft
  assignments from cosine similarity between time-averaged fused node-context
  descriptors and trainable region prototypes.

Neither adaptive control repeats spectral decomposition during every epoch.

