A, B = map(int, input().split())

if A * 2 <= B:
    print(-1)
else:
    ans = 0
    A_sum = 0
    while A_sum < B:
        A_sum += A
        A /= 2
        ans += 1
    print(ans)