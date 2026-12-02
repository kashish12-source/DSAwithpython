# Input: s = "GeeksforGeeks"
# Output: "skeeGrofskeeG"
# Explanation : The first character G moves to last position, the second character e moves to second-last and so on.

s = 'GeeksforGeeks'
res =""
for i in range(len(s)-1,-1,-1):
    res+=s[i]
print(res)
