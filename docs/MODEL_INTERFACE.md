# Released method and interface description

## Context encoder

For an input tensor `X` with shape `[B, C_in, N, T]`, the Full model applies
four independent two-layer context branches:

```text
E_k = Linear(C_in, H) -> ReLU -> Linear(H, H),  k = 1,...,4
E   = ReLU(Linear(concat(E_1, E_2, E_3, E_4), H))
```

The fused tensor has shape `[B, H, N, T]` and supplies the node-level latent
state used by the hierarchical dynamics model. This document specifies tensor
interfaces and the experimental comparison, but intentionally omits executable
Graph ODE, cross-scale transfer, gating, and decoder implementations.

## Fusion controls

- `concat_mlp`: concatenate branch outputs and apply the original fusion MLP;
- `mean`: element-wise mean of branch outputs;
- `static`: globally learned softmax-normalized branch weights.

All controls preserve the fused output shape `[B, H, N, T]`.

## Branch representation analysis

For branches `i` and `j`, the released matrix reports

```text
S_ij = mean_m cosine(E_i[m], E_j[m]),
```

where `m` indexes corresponding test-sample, history-time, and node positions.
The fused representation is not used in this calculation.

## Terminology limitation

The multi-branch encoder has no explicit independence, orthogonality, mutual
information, or environment-supervision loss. The released evidence supports
the terms *multi-branch context encoding* and *representation diversity*, not
strict causal environment disentanglement.

