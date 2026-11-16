N = int(input())
A = list(map(int, input().split()))

# [l,..., r]で[r, l ,.., r-1]にする
# その際に，A_l != A_r and A_r!= A_(r-1)となる最短を考える
# A_rと同じA_lをあらかじめカウントしておき，引く

cnt = [0] * N
tmp_cnt = [0] * (N + 1)

for i in range(N):
    cnt[i] = tmp_cnt[A[i]]
    tmp_cnt[A[i]] += 1

ans = 1

for r in range(1, N):
    if A[r] == A[r - 1]:
        continue

    ans += r -cnt[r]

print(ans)