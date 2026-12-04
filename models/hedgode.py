"""Public HEDGODE interface for the supplementary repository."""


class HEDGODE:
    """Interface of the hierarchical spatiotemporal forecasting model."""

    def __init__(self, config):
        self.config = config

    def forward(self, node_inputs, region_inputs, node_graph, region_graph):
        """Return forecasts with shape `[batch, horizon, nodes, 1]`."""
        raise NotImplementedError(
            "The consolidated implementation is reserved for the archival release."
        )

    __call__ = forward

