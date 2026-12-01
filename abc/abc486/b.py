N, M = map(int, input().split())
A = list(map(int, input().split()))
out_player = []

for _ in range(M):
    X, Y = map(int, input().split())
    A.append(Y)
    out_player.append(X)

for i in range(M):
    if out_player[i] in A:
        A.remove(out_player[i])

A.sort()
print(*A, sep = ' ')