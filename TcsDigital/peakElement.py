# Input: arr[] = [1, 2, 4, 5, 7, 8, 3]
# Output: 5
# Explanation: arr[5] = 8 is a peak element because arr[4] < arr[5] > arr[6].

# Input: arr[] = [10, 20, 15, 2, 23, 90, 80]
# Output: 1
# Explanation: Element 20 at index 1 is a peak since 10 < 20 > 15. Index 5 (value 90) is also a peak, but returning any one peak index is valid.

arr = [10, 20, 15, 2, 23, 90, 80]
def check(arr):

    if len(arr)>2:
        if arr[0] >arr[1] :
            print("Peak elemen is at index: 0")
            return
        elif arr[len(arr)-1 ]>arr[len(arr)-2]:
            print(f"The peak element is at index : {len(arr)-1}")
            return
        else:
            for i in range(1,len(arr)-1):
                if arr[i]>arr[i+1] and arr[i]>arr[i-1]:
                    print(i)
                    return
    else:
        print("The length arr must be greater 2 ")
        return 
check(arr)






