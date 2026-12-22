def max_subarray_sum(nums: list[int]) -> int:
    i = 1
    mx = nums[0]
    cur = nums[0]
    sb = []
    while i < len(nums):
        cur = max(nums[i], cur + nums[i])
        mx = max(cur, mx)
        i+=1
    return mx
