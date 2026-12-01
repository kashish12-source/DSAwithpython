arr = [1, 2, 2, 3, 4, 4, 4, 5, 5]

freq = {}
for i in arr:
    if i in freq:
        freq[i] +=1
    else:
        freq[i] =1
arr.clear()
for key in freq.keys():
    arr.append(key)
print(arr)

    
