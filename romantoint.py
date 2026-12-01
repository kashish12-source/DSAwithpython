# You have to convert the roman no. to integer no. 
def roman_to_integer(s):

    roman_map = {
        'I' : 1,
        'V': 5 ,
        'X' : 10,
        'L' :50,
        'C':100,
        'D':500,
        'M':1000
    }

    res = 0
    i = 0
    while i < len(s):
        if i+1<len(s) and roman_map[s[i]] < roman_map[s[i+1]]:
            res += roman_map[s[i+1]] - roman_map[s[i]]
            i+=1

        else:
            res+=roman_map[s[i]]
        i+=1

    return res

s = 'Iv'
s=s.upper()

print(roman_to_integer(s))

