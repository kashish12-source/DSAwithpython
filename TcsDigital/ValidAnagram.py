# nput: s1 = "geeks"  s2 = "kseeg"
# Output: true
# Explanation: Both the string have same characters with same frequency. So, they are anagrams.

# Input: s1 = "allergy", s2 = "allergyy"
# Output: false
# Explanation: Although the characters are mostly the same, s2 contains an extra 'y' character. Since the frequency of characters differs, the strings are not anagrams.


s1 = "allergy"
s2 = "allergyy"

if len(s1) !=len(s2):
    print(False)
else:
    s1 = sorted(s1)
    s2 = sorted(s2)
    if s1 == s2:
        print(True)
    else:
        print(False)
