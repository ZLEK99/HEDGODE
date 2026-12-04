#!/usr/bin/env python3
"""Build the fixed spectral node-to-region assignment used by the protocol."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from sklearn.cluster import KMeans


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adjacency", type=Path, required=True,
                        help="symmetric non-negative node adjacency in NPY format")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--regions", type=int, default=10)
    parser.add_argument("--embedding-dim", type=int, default=20)
    parser.add_argument("--seed", type=int, default=9)
    args = parser.parse_args()

    adjacency = np.load(args.adjacency).astype(np.float64)
    degree = adjacency.sum(axis=1)
    inv_sqrt = np.zeros_like(degree)
    positive = degree > 1e-12
    inv_sqrt[positive] = degree[positive] ** -0.5
    laplacian = np.eye(len(adjacency)) - (
        inv_sqrt[:, None] * adjacency * inv_sqrt[None, :])
    _, eigenvectors = np.linalg.eigh(laplacian)
    embedding = eigenvectors[:, :min(args.embedding_dim, len(adjacency))]
    labels = KMeans(n_clusters=args.regions, n_init=30,
                    random_state=args.seed).fit_predict(embedding)
    assignment = np.eye(args.regions, dtype=np.float32)[labels]
    region_adjacency = assignment.T @ adjacency @ assignment

    args.output.mkdir(parents=True, exist_ok=True)
    np.savetxt(args.output / "transmit.csv", assignment, delimiter=",")
    np.save(args.output / "adj_mat_cluster.npy", region_adjacency)
    np.save(args.output / "node_region_labels.npy", labels)


if __name__ == "__main__":
    main()
