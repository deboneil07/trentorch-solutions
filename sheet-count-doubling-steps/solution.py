import math as m
def count_doubling_steps(n: int) -> int:
    return (n-1).bit_length()
