N = int(input())
L = [None]
P = [None]

for i in range(N):
    l, p = map(int, input().split())
    L.append(l)
    P.append(p)

INF = 10 ** 15

if L[N] > N:
    print(-1)
    exit()

# dp[i][lev] = i番目とのエンカウント後、
# レベルlevに到達するための最小消費体力
dp = [[INF] * (N + 1) for _ in range(N)]
dp[0][1] = 0

for i in range(1, N):
    for lev in range(1, i + 2):
        # 倒せないとき
        if lev <= L[i]:
            dp[i][lev] = dp[i-1][lev]
        # 倒せるとき
        else:
            dp[i][lev] = min(
                dp[i-1][lev],
                dp[i-1][lev-1] + P[i]
            )

if dp[N-1][L[N]] == INF:
    print(-1)
else:
    print(dp[N-1][L[N]] + P[N])