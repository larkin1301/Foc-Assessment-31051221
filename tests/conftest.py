from pathlib import Path
import pytest

from infrastructure.csv_loader import load_space_from_csv
from query.query_layer import QueryLayer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "sampledata" / "planets.csv"


@pytest.fixture(scope="session")
def csv_path():
    return CSV_PATH


@pytest.fixture(scope="session")
def space(csv_path):
    if not csv_path.exists():
        pytest.skip(f"CSV not found at {csv_path}")
    return load_space_from_csv(str(csv_path))


@pytest.fixture()
def ql(space):
    return QueryLayer(space)
