import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    X = np.array(x,dtype = float)
    pmf = np.where(X ==1, p, 1.0-p) #np.where(condition, value_if_true, value_if_false)
    mean = p
    variance = p*(1-p)
    return {
        "pmf": pmf,
        "mean" : mean,
        "variance" : variance
    }