def basic_probability(p_a: float, p_b: float, p_a_and_b: float) -> list:
    """
    Returns four probability values in the required order. Rounding them to four decimals is optional.
    """
    unionPr = round(p_a + p_b - p_a_and_b, 4)
    a_complement = round(1 - p_a, 4)
    b_complement = round(1 - p_b, 4)
    a_outside_b = round(p_a - p_a_and_b, 4)
    return [unionPr, a_complement, b_complement, a_outside_b]
    