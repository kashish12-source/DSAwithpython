# Input: arr[] = [2, 6, 1, 9, 4, 5, 3]
# Output: 6
# Explanation:  The longest consecutive subsequence [2, 6, 1, 4, 5, 3].

# Input: arr[] = [1,1,1,2,2,3]
# Output: 3
# Explanation: The subsequence [1, 2,3] is the longest subsequence of consecutive elements

arr = [2, 6, 1, 9, 4, 5, 3]
seen = set()
for i in arr:
    seen.add(i)
res = 0
for i in arr:
    if i in seen and i-1 not in seen:
        cur = i 
        count = 0
        while cur in seen:
            cur+=1
            count+=1
        res = max(res,count)

print(res)