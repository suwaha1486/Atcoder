N, M = map(int, input().split())

S = [input() for _ in range(N)]

faucet = [0] * N
drain = [0] * M
for i in range(N):
    for j in range(M):
        if S[i][j] == "x":
            faucet[i] += 1
            drain[j] += 1

for i in range(N):
    if faucet[i] == M:
        print("Faucet ", i + 1)
        exit()

for j in range(M):
    if drain[j] == N:
        print("Drain ", j + 1)
        exit()
        