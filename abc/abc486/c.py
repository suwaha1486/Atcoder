N, K = map(int, input().split())
S = input()

cnt = 0
for i in range(K):
    o_flg = False
    for j in range(i, N, K):
        if S[j] == 'o' and not o_flg:
            cnt += 1
            o_flg = True
        elif S[j] == '.' and o_flg:
            o_flg = False

print(cnt)
