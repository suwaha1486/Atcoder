N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

if A == B:
    print("Yes")
    exit()

for i in range(N):
    if A[i] != B[i]:
        first_diff_idx = i
        break

for i in range(N - 1, -1, -1):
    if A[i] != B[i]:
        last_diff_idx = i
        break

# A[first_diff_idx]を last_diff_idx に挿入した時
# AとBの[fist_diff_idx:last_diff_idx+1]が一致するかを確認するか
flg_A = (A[first_diff_idx + 1:last_diff_idx + 1] + [A[first_diff_idx]] 
         == B[first_diff_idx:last_diff_idx + 1])

flg_B = (A[first_diff_idx:last_diff_idx + 1] 
         == B[first_diff_idx + 1:last_diff_idx + 1] + [B[first_diff_idx]])

if flg_A or flg_B:
    print("Yes")
else:
    print("No")