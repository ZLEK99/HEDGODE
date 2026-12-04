# HEDGODE

This repository is a public preview of HEDGODE, a hierarchical graph neural
ordinary differential equation model for spatiotemporal forecasting.

## What is included

```text
HEDGODE/
├── config/                 # Example experimental configuration
├── datasets/               # Dataset interface and expected organization
├── models/                 # Public HEDGODE model interface
├── utils/                  # Evaluation metrics
├── docs/                   # Data and experiment specifications
├── requirements.txt
└── README.md
```

## Public interface

```python
from models import HEDGODE

model = HEDGODE(config)
prediction = model(node_inputs, region_inputs, node_graph, region_graph)
```

The public interface records the expected inputs and outputs without exposing
the consolidated Graph ODE, cross-scale transfer, or training implementation.

## Configuration

`config/example_config.json` records the principal settings used in the
revision, including sequence lengths, random seeds, node–region counts, and the
fixed-step Euler configuration.

## Data

Raw and processed arrays are not included. `docs/DATA_FEATURES.md` and
`docs/DATA_MANIFEST.md` describe the expected features, splits, shapes, and file
organization. Public datasets should be obtained under their respective terms.

## Evaluation

MAE, RMSE, and MAPE implementations are provided in `utils/metrics.py`. The
evaluation and reporting protocol is summarized in
`docs/EXPERIMENT_PROTOCOL.md`.

## Availability

The consolidated implementation and checkpoint instructions are planned for
the archival release upon publication.

