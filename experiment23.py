def add_matrices(A, B):
    result = [[A[i][j] + B[i][j] for j in range(len(A[0]))]
              for i in range(len(A))]
    return result


def transpose_matrix(A):
    result = [[A[j][i] for j in range(len(A))]
              for i in range(len(A[0]))]
    return result


def multiply_matrices(A, B):
    result = [[sum(A[i][k] * B[k][j] for k in range(len(B)))
               for j in range(len(B[0]))]
              for i in range(len(A))]
    return result


A = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

B = [[9, 8, 7],
     [6, 5, 4],
     [3, 2, 1]]


print("Addition of matrices:")
for row in add_matrices(A, B):
    print(row)


print("\nTranspose of matrix A:")
for row in transpose_matrix(A):
    print(row)


print("\nMultiplication of matrices:")
for row in multiply_matrices(A, B):
    print(row)