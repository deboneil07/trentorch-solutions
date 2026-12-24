def fib(n: int):
    if n == 0:
        return (0, 1)
    a, b = fib(n // 2)
    c = a * (2*b - a)
    d = a*a + b*b

    if n % 2 == 0:
        return (c,d)
    else:
        return (d, c+d)

def nth_fibonacci(n: int) -> int:
    return fib(n)[0]
