A = []
B = []
C = [[0,0,0], [0,0,0], [0,0,0]]

print("Enter the elements of the first matrix:")

for i in range(3):
   row = list(map(int, input().split()))
   A.append(row)

print("Enter the elements of the second matrix:")

for i in range(3):
    row = list(map(int, input().split()))
    B.append(row)

for i in range(3):
    for j in range(3):
        C[i][j] = A[i][j] + B[i][j]

print("Result matrix is:")
for row in C:
    print(*row)
