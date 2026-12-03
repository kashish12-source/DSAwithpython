# Input: n = 8
# Output: true
# Explanation: 8 is equal to 2 raised to 3 (23 = 8).
# Input: n = 98
# Output: false
# Explanation: 98 cannot be obtained by any power of 2.
# Input: n = 1
# Output: true
# Explanation: 1 is equal to 2 raised to 0 (20 = 1).
n = 98
f=True
if n<=0:
    f= False
else: 
  if n!= 1:
    while(n!=1):
        val = n 
        if (val%2==0):
            n = val//2
        else:
            f =False
            break

print(f)