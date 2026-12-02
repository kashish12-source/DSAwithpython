# Input: arr[] = [1, 2, 0, 4, 3, 0, 5, 0]
# Output: [1, 2, 4, 3, 5, 0, 0, 0]
# Explanation: There are three 0s that are moved to the end.

# Input: arr[] = [10, 20, 30]
# Output: [10, 20, 30]
# Explanation: No change in array as there are no 0s.

# Input: arr[] = [0, 0]
# Output: [0, 0]
# Explanation: No change in array as there are all 0s.

arr = [1, 2, 0, 4, 3, 0, 5, 0]
# res =[]
# count = 0
# for i in arr:
#     if i !=0:
#         res.append(i)
#     else:
#         count+=1
# # print(count)
# if count>0:
#     for i in range(count):
#         res.append(0)
# print(res)

# without using the extra space 
j=0
for i in range(len(arr)):
    if arr[i] !=0:
        arr[i],arr[j] = arr[j],arr[i]
        j+=1
print(arr)