# Input: x = 62, mat[][] = [[3, 30, 38], [20, 52, 54], [35, 60, 69]]
# Output: false
# Explanation: 62 is not present in the matrix.

# Input: x = 55, mat[][] = [[18, 21, 27], [38, 55, 67]]
# Output: true
# Explanation: mat[1][1] is equal to 55.

# Input: x = 35, mat[][] = [[3, 30, 38], [20, 52, 54], [35, 60, 69]]
# Output: true
# Explanation: mat[2][0] is equal to 35.

mat = [[3, 30, 38], [20, 52, 54], [35, 60, 69]]
x = 60
f =False
for i in range(len(mat)):
    for j in range(len(mat[i])):
        if mat[i][j] == x:
            f = True
print(f)
