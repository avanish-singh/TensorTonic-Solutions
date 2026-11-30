import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    X = np.array(x, dtype = float)
    P = np.array(p, dtype = float)
    expectedValue = np.sum(X*P)
    return float(expectedValue)