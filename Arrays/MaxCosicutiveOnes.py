# Input: arr[] = [0, 1, 0, 1, 1, 1, 1]
# Output: 4
# Explanation: The maximum number of consecutive 1’s in the array is 4 from index 3-6.

# Input: arr[] = [0, 0, 1, 0, 1, 0]
# Output: 2
# Explanation: The maximum number of consecutive 0’s in the array is 2 from index 0-1.

# Input: arr[] = [0, 0, 0, 0]
# Output: 4
# Explanation: The maximum number of consecutive 0’s in the array is 4.

arr = [0, 1, 0, 1, 1, 1, 1]
maxcount,count = 0,1

for i in range(1,len(arr)):
    if arr[i] == arr[i-1]:
        count+=1
    else:
        maxcount =max(maxcount,count)
        count = 1

print(max(maxcount,count))


