K = int(input())
A = list(map(int, input().split()))

A.sort()

if A[-1] != 9:
    print(-1)
else:
    print(A[0])