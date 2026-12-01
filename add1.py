# Input : [1, 2, 4]
# Output : 125
# Explanation: 124 + 1 = 125 

# Input : [9, 9, 9]
# Output: 1000
# Explanation: 999 + 1 = 1000 
val = [9,9,9]

res = 0

for i in val:
    res = res * 10 + i

res = res + 1

print(res)
