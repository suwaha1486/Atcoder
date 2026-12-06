from collections import deque

N = int(input())
A = [list(map(int, input().split())) for _ in range(N)]

# BFS
q = deque()
q.append((0, 0))

kyori = [[-1] * N for _ in range(N)]
kyori[0][0] = 0

while q:
    x, y = q.popleft()
    is_even = kyori[x][y] % 2 == 0

    for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        nx, ny = x + dx, y + dy

        if 0 <= nx < N and 0 <= ny < N and kyori[nx][ny] == -1:
            smaller = A[nx][ny] < A[x][y]
            larger = A[nx][ny] > A[x][y]

            if (is_even and smaller) or (not is_even and larger):
                kyori[nx][ny] = kyori[x][y] + 1
                q.append((nx, ny))

if kyori[N - 1][N - 1] == -1:
    print(-1)
else:
    print(kyori[N - 1][N - 1] + 1)