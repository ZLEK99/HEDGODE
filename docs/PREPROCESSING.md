# Data preprocessing instructions

## Common protocol

1. Arrange raw observations chronologically as `[time, node, feature]`.
2. Construct timestamp-derived features specified in `DATA_FEATURES.md`.
3. Construct the fixed node–region mapping following
   `NODE_REGION_CONSTRUCTION.md` and aggregate the region observations.
4. Generate chronological sliding windows without random shuffling before the
   split.
5. Use a 60%/20%/20% chronological train/validation/test split.
6. Compute the observation-channel mean and standard deviation from the
   training partition only; use the same statistics for validation/test
   inverse transformation.

## SST-Bohai

- input/output window: 35/7 daily steps;
- append sine and cosine encodings of day-of-year;
- do not append time-of-day or day-of-week;
- save node and region windows using matching chronological indices.

## PeMS04

- input/output window: 12/12 five-minute steps;
- retain flow, occupancy, and speed;
- append time-of-day and day-of-week;
- save node and region windows using matching chronological indices.

The scripts under `preprocessing/` expose the non-model windowing and hierarchy
construction logic. Dataset source files are not redistributed in this package.

