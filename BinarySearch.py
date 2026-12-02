# Binary Search 
arr = [0,1,2,3,4,5,6,7,7,8]
start = 0 
end = len(arr)-1
target = 16
while(start<=end):
    mid = start +(end-start)//2

    if arr[mid ] == target:
        print("Target found ")
        break
    else:
        if arr[mid]>target:
            end = mid -1
        else:
            start = mid+1
else:
    print("Target Not found ")