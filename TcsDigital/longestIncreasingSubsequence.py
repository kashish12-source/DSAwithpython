# Input: arr[] = [3, 10, 2, 1, 20]
# Output: 3
# Explanation: The longest increasing subsequence is 3, 10, 20

# Input: arr[] = [30, 20, 10]
# Output:1
# Explanation: The longest increasing subsequences are [30], [20] and [10]

# Input: arr[] = [2, 2, 2]
# Output: 1
# Explanation:  We consider only strictly increasing subsequences, therefore the longest increasing subsequence is [2].

# Input: arr[] = [3, 4, 5, 1, 2, 3, 4]
# Output: 4
# Explanation: The longest strictly increasing subsequence is [1, 2, 3, 4], which gives a maximum length of 4. (Note: [3, 4, 5] is also an increasing subsequence, but its length is only 3).

arr = [3, 4, 5, 1, 2, 3, 4]

dp = [1] * len(arr)

for i in range(len(arr)):
    for j in range(i):
        if arr[i] > arr[j]:
            dp[i] = max(dp[i], dp[j] + 1)

print(max(dp))
