# Input: s = "i.like.this.program.very.much" 
# Output: much.very.program.this.like.i
# Explanation: The words in the input string are reversed while maintaining the dots as separators, 

s = "i.like.this.program.very.much"
ls = s.split('.')
print(ls)
rev =[]
for i in range(len(ls)-1,-1,-1):
    rev.append(ls[i])

res= '.'.join(rev)

print(res)
