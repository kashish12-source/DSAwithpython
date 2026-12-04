# Given an integer n, for every positive integer i <= n, the task is to print,

# "FizzBuzz" if i is divisible by 3 and 5,
# "Fizz" if i is divisible by 3,
# "Buzz" if i is divisible by 5
# "i" as a string, if none of the conditions are true.
# Examples:

# Input: n = 3
# Output: ["1", "2", "Fizz"]

# Input: n = 10
# Output: ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz"]

# Input: n = 20
# Output: ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz", "16", "17", "Fizz", "19", "Buzz"]


n = 20
res = []
for i in range(1,n+1):
    if i %3 ==0 and i%5 ==0:
        res.append("FizzBuzz")
    elif i%3 ==0:
        res.append("Fizz")
    elif i%5==0:
        res.append("Buzz")
    else:
        res.append(str(i))
print(res)
