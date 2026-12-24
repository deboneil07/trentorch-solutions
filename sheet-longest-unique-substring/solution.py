def longest_unique_substring(s: str) -> int:
    st = set()
    i = 0
    left = 0
    count = 0
    while i < len(s):
        while s[i] in st:
            st.discard(s[left])
            left+=1
        st.add(s[i])
        count = max(count , i - left + 1)
        i+=1
    return count
