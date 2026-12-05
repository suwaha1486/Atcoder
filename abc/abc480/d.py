N, Q = map(int, input().split())
A = list(map(int, input().split()))

A_accum = [0] * (N + 1)
for i in range(N):
    A_accum[i + 1] = A_accum[i] + A[i]

accum_accum = [0] * (N + 1)
for i in range(N):
    accum_accum[i + 1] = accum_accum[i] + A_accum[i + 1]

# L, Rがどのブロックに入るかを判定
# (b - 1)b / 2 < pos <= b(b + 1) / 2
# そのブロックの中での位置を求める
# b_in = pos - (b - 1)b / 2
# Aに関して累積和を取得しておく
# 同ブロック内と異なるブロック内で分ける

from math import isqrt

def get_pos(pos):
    b = (isqrt(8 * pos - 7) + 1) // 2
    b_in = pos - (b - 1) * b // 2
    return b, b_in

for _ in range(Q):
    L, R = map(int, input().split())
    L_b, L_b_in = get_pos(L)
    R_b, R_b_in = get_pos(R)
    
    query_ans = 0

    if L_b == R_b:
        query_ans = A_accum[R_b_in] - A_accum[L_b_in - 1]
        print(query_ans)
        continue

    query_ans += A_accum[L_b] - A_accum[L_b_in - 1]
    query_ans += accum_accum[R_b - 1] - accum_accum[L_b]
    query_ans += A_accum[R_b_in]    
    print(query_ans)

        

    