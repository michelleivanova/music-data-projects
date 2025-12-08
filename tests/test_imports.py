import numpy as np
import pandas as pd


def test_numpy_and_pandas_basic():
    # NumPy basic array behavior
    arr = np.array([1, 2, 3])
    assert arr.tolist() == [1, 2, 3]

    # Pandas is importable and has a version string
    assert isinstance(pd.__version__, str) and len(pd.__version__) > 0
