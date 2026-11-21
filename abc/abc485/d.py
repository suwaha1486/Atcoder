N = int(input())
S = input()

left = 0
right = N - 1

abc_cnt = [0] * 3

for i in range(N):
    idx = ord(S[i]) - ord('A')
    abc_cnt[idx] += 1

    if min(abc_cnt) > 0:
        left = i + 1
        break

abc_cnt = [0] * 3

for i in range(N - 1, -1, -1):
    idx = ord(S[i]) - ord('A')
    abc_cnt[idx] += 1

    if min(abc_cnt) > 0:
        right = i - 1
        break

if left > right:
    print(0)
    exit()

last_pos = [-1] * 3
ans = 0

for r in range(left, right + 1):
    idx = ord(S[r]) - ord('A')
    last_pos[idx] = r

    min_pos = min(last_pos)

    if min_pos >= left:
        ans += min_pos - left + 1

print(ans)