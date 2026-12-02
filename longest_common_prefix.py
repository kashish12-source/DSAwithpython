# Input: arr[] = [“geeksforgeeks”, “geeks”, “geek”, “geezer”]
# Output: “gee”
# Explanation: “gee” is the longest common prefix in all the given strings: “geeksforgeeks”, “geeks”, “geeks” and “geezer”.

# Input: arr[] = [“apple”, “ape”, “april”]
# Output : “ap”
# Explanation: “ap” is the longest common prefix in all the given strings: “apple”, “ape” and “april”.

# Input: arr[] = [“hello”, “world”]
# Output: “”

data = ['geeksforgeeks','geeks','geek','geezer']
data.sort()
first = data[0]
last = data[-1]
minlen = min(len(first), len(last))
res = ""
i = 0
while i <= minlen:
    if first[i] == last[i]:
        res+=first[i]
        i+=1
    else:
        break
print(res)

    

            
    
    

