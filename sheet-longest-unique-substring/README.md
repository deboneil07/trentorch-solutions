# Longest Substring Without Repeats

Intermediate | dsa-sheet | basics | make-it-fast

Given a string `s`, return the length of the longest substring (a run of consecutive characters) in which all characters are different.

The starter code restarts from every position and grows until it hits a repeat. Make it fast.

### Examples

**Example 1**

Input:

```python
longest_unique_substring('abcabcbb')
```

Output:

```text
3
```

The longest is `abc`.

**Example 2**

Input:

```python
longest_unique_substring('bbbbb')
```

Output:

```text
1
```

The longest is `b`.

**Example 3**

Input:

```python
longest_unique_substring('pwwkew')
```

Output:

```text
3
```

The longest is `wke`.

### Constraints

- `0 <= len(s) <= 2 * 10**5`
- `s` can contain any characters.
