#!/usr/bin/env python3
"""Plot a released branch-cosine CSV without requiring the core model."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True,
                        help="output stem; .png and .pdf are added")
    args = parser.parse_args()

    with args.input.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.reader(handle))
    labels = rows[0][1:]
    matrix = np.asarray([[float(value) for value in row[1:]] for row in rows[1:]])
    if matrix.shape != (len(labels), len(labels)):
        raise ValueError("input must contain a square labeled similarity matrix")

    fig, ax = plt.subplots(figsize=(5.0, 4.2))
    image = ax.imshow(matrix, vmin=-1.0, vmax=1.0, cmap="coolwarm")
    ax.set_xticks(range(len(labels)), labels)
    ax.set_yticks(range(len(labels)), labels)
    ax.set_title("Branch Cosine Similarity")
    for row in range(len(labels)):
        for column in range(len(labels)):
            ax.text(column, row, f"{matrix[row, column]:.2f}",
                    ha="center", va="center", fontsize=9,
                    color="white" if abs(matrix[row, column]) > 0.55 else "black")
    fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output.with_suffix(".png"), dpi=300, bbox_inches="tight")
    fig.savefig(args.output.with_suffix(".pdf"), bbox_inches="tight")


if __name__ == "__main__":
    main()
