# Input: arr[] = {4, 5, 6, 4}
# Output: true
# Explanation: 4 is the duplicate value.

# Input: arr[] = {1, 2, 3, 4}
# Output: false
# Explanation: All values are distinct.

arr =[5,5,6,4]
s = set()
for i in arr:
    if i not in s:
        s.add(i)    
    else:
        print(True)
        break
else:
    print(False)