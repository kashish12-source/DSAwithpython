# Input: s = "geeksforgeeks"
# Output: 'f'
# Explanation: 'f' is the first character in the string which does not repeat.

# Input: s = "racecar"
# Output: 'e'
# Explanation: 'e' is the only character in the string which does not repeat.

# Input: "aabbccc"
# Output: '$'
# Explanation: All the characters in the given string are repeating.
s = "aabbccc"
res = {}
for i in range(len(s)):
    if s[i] in res:
        res[s[i]] +=1
    else:
        res[s[i]] = 1

for key , val in res.items():
    if val == 1:
        print(key)
        break
else:
    print("$")