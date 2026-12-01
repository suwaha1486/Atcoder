N = int(input())
S = input()

ans= []
for i in range(N):
    if S[i] == 'A':
        ans.append('Alpha')
    elif S[i] == 'B':
        ans.append('Bravo')
    elif S[i] == 'C':
        ans.append('Charlie')

print(*ans, sep = ' ')