A = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
n = 0
sa = 0
sb = 0
sc = 0
while n < len(A):
    if A[n] > 1 and A[n] < 10:
        sa = sa + A[n]
        if A[n] > 7:
            sb = sb + A[n]
        elif A[n] <= 3:
            sc = sc + A[n]
    n = n + 1

print(sa, sb, sc)