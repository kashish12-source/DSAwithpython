# Input: arr[] = [1, 1, 2, 2, 3, 4, 4]
# Output: 3
# Explanation: All numbers except 3 occur twice in the array.

# Input: arr[] = [1, 1, 3, 3, 4, 4, 5, 5, 7, 7, 8]
# Output: 8
# Explanation: All numbers except 8 occur twice in the array.
arr =  [1, 1, 3, 3, 4, 4, 5, 5, 7, 7, 8]
if arr[0]!=arr[1] and len(arr)>=3:
    print(arr[0])
elif arr[-1]!=arr[-2] and len(arr)>=3:
    print(arr[-1])
    
else:
    for i in range(1,len(arr)-1):
        if arr[i-1] != arr[i] and arr[i]!=arr[i+1]:
            print(arr[i])
            break
