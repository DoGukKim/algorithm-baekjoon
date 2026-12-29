# TimeComplexity: O(N² + N·M)
# SpaceComplexity: O(N² + M)
import sys

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline

N, M = map(int, input().split())

P = [None]
for _ in range(N):
    prefix = [0] + list(map(int, input().split()))
    for k in range(1, N + 1):
        prefix[k] += prefix[k - 1]
    P.append(prefix)

answer = []
for _ in range(M):
    x1, y1, x2, y2 = map(int, input().split())
    total = 0
    for x in range(x1, x2 + 1):
        total += P[x][y2] - P[x][y1 - 1]
    answer.append(total)

print("\n".join(map(str, answer)))
