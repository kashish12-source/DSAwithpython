# Input: arr[] = [2, 3, -8, 7, -1, 2, 3]
# Output: 11
# Explanation: The subarray [7, -1, 2, 3] has the largest sum 11.

arr = [2, 3, -8, 7, -1, 2, 3]
res = arr[0]
curr_sum = arr[0]
for x in arr[1:]:
    curr_sum = max(x, curr_sum + x)
    res = max(res, curr_sum)

print(res)  