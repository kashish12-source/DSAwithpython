def factorial(n):
    if n == 1 or n==0:
        return 1
    
    return n*factorial(n-1)

def binomial(i,j):
    output = factorial(i)//(factorial(j)*factorial(i-j))

    return output

n = int(input("Enter the no. here : "))
for i in range(n):
    for j in range(i+1):
        print(binomial(i,j),end="  ")
    print()

