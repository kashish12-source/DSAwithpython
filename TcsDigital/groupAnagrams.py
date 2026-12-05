# Input: arr[] = ["act", "god", "cat", "dog", "tac"]
# Output: [["act", "cat", "tac"], ["god", "dog"]]
# Explanation: There are 2 groups of anagrams "god", "dog" make group 1. "act", "cat", "tac" make group 2.

# Input: arr[] = ["listen", "silent", "enlist", "abc", "cab", "bac", "rat", "tar", "art"]
# Output: [["abc", "cab", "bac"], ["listen", "silent", "enlist"],["rat", "tar", "art"]]
# Explanation: 
# Group 1: "abc", "bac" and "cab" are anagrams.
# Group 2: "listen", "silent" and "enlist" are anagrams.
# Group 3: "rat", "tar" and "art" are anagrams.
arr =  ["act", "god", "cat", "dog", "tac"]
res= {}
for i in arr:
    temp = ""
    x = list(i)
    x.sort()
    temp="".join(x)
    if temp not in res:
        res[temp] =[]
    res[temp].append(i)

print(list(res.values()))

