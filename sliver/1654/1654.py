# TimeComplexity: O(K log L)  (L = 가장 긴 랜선)
# SpaceComplexity: O(K)
import sys

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline

k, n = map(int, input().split())
cables = [int(input()) for _ in range(k)]

lp, rp = 1, max(cables)
answer = 0

while lp <= rp:
    pivot = (lp + rp) // 2
    count = sum(cable // pivot for cable in cables)

    if count >= n:
        answer = pivot
        lp = pivot + 1
    else:
        rp = pivot - 1

print(answer)
