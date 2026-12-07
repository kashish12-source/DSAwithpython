# Input: arr[] = [0, 1, 2, 0, 1, 2]
# Output: [0, 0, 1, 1, 2, 2]
# Explanation: [0, 0, 1, 1, 2, 2] has all 0s first, then all 1s and all 2s in last.

# Input: arr[] = [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0, 1]
# Output: [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2]
# Explanation: {0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2} has all 0s first, then all 1s and all 2s in last.

arr = [0, 1, 2, 0, 1, 2]
low = 0
mid = 0
high = len(arr)-1
while(mid <= high):
    if arr[mid] == 0:
        arr[mid],arr[low] = arr[low],arr[mid]
        low+=1
        mid+=1
    elif arr[mid] == 1:
        mid+=1
    else:
        arr[mid],arr[high] = arr[high],arr[mid]
        high -=1

print(arr)