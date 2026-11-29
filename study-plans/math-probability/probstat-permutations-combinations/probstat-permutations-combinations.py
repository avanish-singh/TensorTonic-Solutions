def perms_and_combs(n: int, r: int) -> list:
    """
    Returns permutations, combinations, and n factorial as integers.
    """
    N = 1
    for i in range(n):
        x = (i+1) * N
        N = x
    n_facto = N

    
    R = 1
    for j in range(r):
        y = (j+1) * R
        R = y
    r_facto = R

    Z = 1
    for k in range(n-r):
        z = (k+1) * Z
        Z = z
    Z_facto = Z

    permutation = n_facto // Z_facto

    combination = n_facto // ((r_facto) * (Z_facto))

    return [permutation, combination, n_facto]
        