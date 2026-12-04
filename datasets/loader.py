"""Dataset interface and expected split organization."""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DatasetBundle:
    root: Path
    train: Path
    validation: Path
    test: Path
    node_adjacency: Path
    region_adjacency: Path
    node_region_assignment: Path


def load_dataset(root):
    """Describe expected processed files without bundling dataset arrays."""
    root = Path(root)
    return DatasetBundle(
        root=root,
        train=root / "train.npz",
        validation=root / "val.npz",
        test=root / "test.npz",
        node_adjacency=root / "adj_mat.pkl",
        region_adjacency=root / "adj_mat_cluster.pkl",
        node_region_assignment=root / "transmit.csv",
    )

