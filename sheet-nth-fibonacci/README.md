# Nth Fibonacci Number

Intermediate | dsa-sheet | basics | make-it-fast

The Fibonacci numbers start `F(0) = 0`, `F(1) = 1`, and every next number is the sum of the previous two. Return `F(n)`.

The starter code follows the definition directly. It is correct but takes far too long once `n` reaches 40 or so. Make it fast.

### Examples

**Example 1**

Input:

```python
nth_fibonacci(10)
```

Output:

```text
55
```

0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55.

**Example 2**

Input:

```python
nth_fibonacci(0)
```

Output:

```text
0
```

### Constraints

- `0 <= n <= 50000`
- The answer can have more than 10,000 digits. Python integers handle that without overflow.
