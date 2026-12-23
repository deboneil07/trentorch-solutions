import math as m

def pass_hat_k(n: int, c: int, k: int) -> float:
    if c < k or n < k:
        return 0.0
    return m.comb(c, k) / m.comb(n, k)


def mean_pass_hat_k(ns: list[int], cs: list[int], k: int) -> float:
    print("ns=", ns, "cs=", cs, "k=", k)
    return sum(pass_hat_k(n, c, k) for n,c in zip(ns, cs)) / len(ns)
