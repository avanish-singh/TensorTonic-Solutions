import numpy as np

def low_rank_approximation(A: list, r: int) -> np.ndarray:
    """
    Returns the best rank-r float64 approximation.
    """
    A_value = np.array(A, dtype = np.float64)
    U,s,Vt = np.linalg.svd(A_value, full_matrices = False)

    U_r = U[:, :r] 
    s_r = np.diag(s[:r])
    Vt_r = Vt[:r, :]

    result = U_r @ s_r @ Vt_r
    return np.array(result, dtype = np.float64)