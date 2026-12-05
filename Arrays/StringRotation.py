# Input: s1 = "abcd", s2 = "cdab"
# Output: true
# Explanation: After 2 right rotations, s1 will become equal to s2.

# Input: s1 = "aab", s2 = "aba"
# Output: true
# Explanation: After 1 left rotation, s1 will become equal to s2.

# Input: s1 = "abcd", s2 = "acbd"
# Output: false
# Explanation: Strings are not rotations of each other.


s= "abcd"

s_2 = "acdb"

# The optimized approach is by using string conotation 

if len(s)!=len(s_2):
    print(False)
else:
    temp = s+s
    if s_2 in temp:
        print(True)
    else:
        print(False)


# if len(s) != len(s_2):
#     print(False)
# else:
#     n = len(s)
#     s_1 =list(s)

#     f=False
#     while(n!=0):
#         res = ""
#         temp = s_1[-1]
#         for i in range(len(s_1)-1,0,-1):
#             s_1[i] =s_1[i-1]
#         s_1[0] = temp
#         res = "".join(s_1)
#         if res == s_2:
#             f =True
#             break
#         n-=1

# print(f)



