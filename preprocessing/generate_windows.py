#!/usr/bin/env python3
"""Generate chronological node or region windows from a prepared NPZ."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from temporal_features import append_bohai_day_of_year, append_pems_calendar


def windows(data: np.ndarray, input_length: int, output_length: int):
    x, y = [], []
    for end in range(input_length, len(data) - output_length + 1):
        x.append(data[end - input_length:end])
        y.append(data[end:end + output_length])
    return np.stack(x), np.stack(y)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True,
                        help="NPZ containing data and timestamps")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--dataset", choices=("sst_bohai", "pems04"), required=True)
    parser.add_argument("--input-length", type=int, required=True)
    parser.add_argument("--output-length", type=int, required=True)
    parser.add_argument("--region", action="store_true",
                        help="write *_cluster.npz split names")
    args = parser.parse_args()

    with np.load(args.input, allow_pickle=True) as archive:
        data = archive["data"]
        timestamps = archive["timestamps"]
    if data.shape[0] != len(timestamps) and data.shape[1] == len(timestamps):
        data = np.transpose(data, (1, 0, 2))
    if data.shape[0] != len(timestamps):
        raise ValueError("timestamp count does not match the time axis")
    data = (append_bohai_day_of_year(data, timestamps)
            if args.dataset == "sst_bohai" else append_pems_calendar(data, timestamps))
    x, y = windows(data, args.input_length, args.output_length)

    n_train = round(len(x) * 0.6)
    n_test = round(len(x) * 0.2)
    splits = {
        "train": (x[:n_train], y[:n_train]),
        "val": (x[n_train:-n_test], y[n_train:-n_test]),
        "test": (x[-n_test:], y[-n_test:]),
    }
    args.output.mkdir(parents=True, exist_ok=True)
    suffix = "_cluster" if args.region else ""
    x_offsets = np.arange(-(args.input_length - 1), 1).reshape(-1, 1)
    y_offsets = np.arange(1, args.output_length + 1).reshape(-1, 1)
    for name, (split_x, split_y) in splits.items():
        np.savez_compressed(args.output / f"{name}{suffix}.npz", x=split_x, y=split_y,
                            x_offsets=x_offsets, y_offsets=y_offsets)


if __name__ == "__main__":
    main()

