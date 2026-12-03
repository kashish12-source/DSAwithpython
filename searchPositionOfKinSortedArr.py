# Input: arr[] = [1, 3, 5, 6], k = 5
# Output: 2
# Explanation: Since 5 is found at index 2 as arr[2] = 5, the output is 2.

# Input: arr[] = [1, 3, 5, 6], k = 2
# Output: 1
# Explanation: The element 2 is not present in the array, but inserting it at index 1 will maintain the sorted order.

arr = [1, 3, 5, 6]
target = 2


for i in range(len(arr)):

    if arr[i] == target:
        print(i)
        break
    elif arr[i] >target:
        print(i)
        break
else:
    print(len(arr))
    