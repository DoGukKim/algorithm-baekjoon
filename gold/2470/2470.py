# TimeComplexity: O(N log N)
# SpaceComplexity: O(N)
import sys

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline

n = int(input())
arr = sorted(map(int, input().split()))

lp, rp = 0, n - 1
best = float("inf")
answer = []

while lp < rp:
    total = arr[lp] + arr[rp]

    if abs(total) < best:
        best = abs(total)
        answer = [arr[lp], arr[rp]]

    if total == 0:
        break
    elif total > 0:
        rp -= 1
    else:
        lp += 1

print(*answer)
