def conditional_probability(p_a: float, p_b: float, p_a_and_b: float) -> list:
    """
    Returns both conditional probabilities in the required order. Rounding to four decimals is optional.
    """
    Prob_A_B = p_a_and_b / p_b
    Prob_B_A = p_a_and_b / p_a
    return (
        round(Prob_A_B, 4),
        round(Prob_B_A, 4)
    )