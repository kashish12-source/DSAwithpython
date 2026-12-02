# Input: s = "[{()}]"
# Output: true
# Explanation:  All the brackets are well-formed.

# Input:  s = "([{]})"
# Output: false
# Explanation: The expression is not balanced because there is a closing ']' before the closing '}'.

# s  = "(){[()()]}"
# stack = []
# opening = '[{('


# for i in range(len(s)):
#     if s[i] in opening:
#         stack.append(s[i])
#     else :
#         if s[i] == ']' and stack[-1] == '[':
#             stack.pop()
#         elif s[i] =='}'and stack[-1] == '{':
#             stack.pop()
#         elif s[i] == ')'and stack[-1] =='(':
#             stack.pop()
# if len(stack) ==0:
#     print("Valid Parenthese")
# else:
#     print("Invalid Parenthese")
    
s = "([{{}{}}])"
stack = []
opening = "{({"

for i in range (len(s)):
    if s[i] in opening:
        stack.append(s[i])
    else:
        if s[i] == '}' and stack[-1] =='{':
            stack.pop()
        elif s[i] ==']' and stack[-1] == '[':
            stack.pop()
        elif s[i] == ')'and stack[-1] == '(':
            stack.pop()
if len(stack ) == 0:
    print("Valid parenteheis")
else:
    print("NOt valid ")
