from collections import defaultdict

def count_pairs_with_sum(nums: list[int], target: int) -> int:
    stat = defaultdict(int)
    pr = 0
    for x in nums:
        tg = target - x
        pr += stat[tg]
        stat[x]+=1
    return pr
