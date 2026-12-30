# TimeComplexity: O(N log N)
# SpaceComplexity: O(N)
import sys

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline

n = int(input())
arr = sorted(map(int, input().split()))
x = int(input())

lp, rp = 0, n - 1
count = 0

while lp < rp:
    total = arr[lp] + arr[rp]

    if total == x:
        count += 1
        lp += 1
        rp -= 1
    elif total > x:
        rp -= 1
    else:
        lp += 1

print(count)
