N = int(input())
C = list(map(int, input().split()))

ans = [10 ** 7] * N

color_change_pos = None

for i in range(1, N):
    if C[i] != C[i - 1]:
        color_change_pos = i - 1
    if color_change_pos is not None:
        ans[i] = i - color_change_pos

color_change_pos = None

for i in range(N - 2, -1, -1):
    if C[i] != C[i + 1]:
        color_change_pos = i + 1
    if color_change_pos is not None:
        ans[i] = min(ans[i], color_change_pos - i)

print(*ans, sep=" ")