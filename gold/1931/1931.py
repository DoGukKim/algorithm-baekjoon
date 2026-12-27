# TimeComplexity: O(N log N)
# SpaceComplexity: O(N)
import sys

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline
n = int(input())
meetings = [tuple[int, ...](map(int, input().split())) for _ in range(n)]

meetings.sort(key=lambda m: (m[1], m[0]))

count = 0
last_end = 0
for start, end in meetings:
    if start >= last_end:
        count += 1
        last_end = end

print(count)
