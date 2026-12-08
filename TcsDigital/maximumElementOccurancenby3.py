# Input: arr[] = [2, 2, 3, 1, 3, 2, 1, 1]
# Output: [1, 2]
# Explanation: The frequency of 1 and 2 is 3, which is more than floor n/3 (8/3 = 2).

# Input: arr[] = [-5, 3, -5]
# Output: [-5]
# Explanation: The frequency of -5 is 2, which is more than floor n/3 (3/3 = 1).

# Input: arr[] = [3, 2, 2, 4, 1, 4]
# Output: [ ]
# Explanation: There is no majority element.

arr =[3, 2, 2, 4, 1, 4]

res = []
collection = {}
n = len(arr)

for i in arr:
    if i in collection:
        collection[i] +=1
        if collection[i] >n/3:
            res.append(i)
    else:
        collection[i] =1
print(res)