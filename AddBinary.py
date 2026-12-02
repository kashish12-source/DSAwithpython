# nput: s1 = "1101", s2 = "111" 
# Output: "10100"  
s1 = "00100"

s2 = "010"

i = len(s1)-1
j = len(s2)-1

carry = 0
res = ""
while i>=0 or j>=0 or carry:
    total = carry 
    if i>=0:
        total+=int(s1[i])
        i-=1
    if j>=0:
        total += int(s2[j])
        j-=1
    res = str(total%2) + res
    carry = total//2
j = 0
while j <len(res) -1 and res[j] =="0":
    j+=1
    
print(res[j:])

