def has_duplicate(nums: list[int]) -> bool:
    st = set()
    for i in range(len(nums)):
        if (nums[i] not in st):
            st.add(nums[i])
        else:
            return True
    return False
