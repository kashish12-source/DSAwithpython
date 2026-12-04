# Input: arr[] = [1, 1, 2, 2, 3, 4, 4]
# Output: 3

arr = [1, 1, 2, 2, 3, 4, 4]

d = {}
for i in arr:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
for key,val in d.items():
    if val ==1:
        print(key)
        break
else:
    print("All the elemnts are duplicate ")