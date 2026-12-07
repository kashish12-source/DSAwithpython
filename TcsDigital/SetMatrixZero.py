# Given a 2D matrix mat[][] of size n x m. Modify the matrix such that if mat[i][j] is 0, all the elements in the i-th row and j-th column are set to 0.

# Examples:

# Input: mat[][] = [[1, -1, 1], [-1, 0, 1], [1, -1, 1]]
# Output: [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
# Explanation: mat[1][1] = 0, so all elements in row 1 and column 1 are updated to zeroes.

# Input: mat[][] = [[0, 1, 2, 0], [3, 4, 0, 2], [1, 3, 1, 5]]
# Output: [[0, 0, 0, 0], [0, 0, 0, 0], [0, 3, 0, 0]]
# Explanation: mat[0][0], mat[1][2] and mat[0][3] are 0s, so all elements in row 0, row 1, column 0, column 2 and column 3 are updated to zeroes.


arr =  [[0, 1, 2, 0], [3, 4, 0, 2], [1, 3, 1, 5]]
n = len(arr)
m = len(arr[0])

rows = [False] *n
columns = [False]*m

for i in range(n):
    for j in range(m):
        if arr[i][j] == 0:
            rows[i] = True
            columns[j] = True

for i in range(n):
    for j in range(m):
        if rows[i] or columns[j] :

            arr[i][j] = 0

print(arr)