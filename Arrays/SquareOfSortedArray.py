# Input  : arr[] =  {-6, -3, -1, 2, 4, 5}
# Output : 1, 4, 9, 16, 25, 36 
# Input  : arr[] = {-5, -4, -2, 0, 1}
# Output : 0, 1, 4, 16, 25


arr =[-6, -3, -1, 2, 4, 5]

res = list(map(lambda x : x * x , arr))
res.sort()
print(res)
