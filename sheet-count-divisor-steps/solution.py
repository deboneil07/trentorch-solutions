def count_divisor_steps(n: int) -> int:
    i = 1
    total = 0
    while (i < n + 1):
        q = n // i
        j = n // q
        total += (j  - i  + 1) * q
        i = j + 1
    return total
