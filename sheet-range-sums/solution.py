from itertools import accumulate

def range_sums(nums: list[int], queries: list[list[int]]) -> list[int]:
    sm = [0] * (len(nums) + 1)
    sm[1] = nums[0]

    for i in range(1, len(nums)):
        sm[i+1]  = sm[i] + nums[i]
    return [sm[right + 1] - sm[left] for left,right in queries]
