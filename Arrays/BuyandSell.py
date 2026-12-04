# Input: prices[] = [7, 10, 1, 3, 6, 9, 2]
# Output: 8
# Explanation: Buy for price 1 and sell for price 9. 

# Input: prices[] = [7, 6, 4, 3, 1]
# Output: 0
# Explanation: Since the array is sorted in decreasing order, 0 profit can be made without making any transaction.

arr = [7, 10, 1, 3, 6, 9, 2]
res = 0
min_val = arr[0]
for i in range(1,len(arr)):
    min_val = min(min_val,arr[i])

    res = max(res,arr[i] -min_val)

print(res)