# TimeComplexity: O(N + M)
# SpaceComplexity: O(N + M)
import sys

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline

N, M = map(int, input().split())
nums = list(map(int, input().split()))

prefix = [0] * (N + 1)
for k in range(1, N + 1):
    prefix[k] = prefix[k - 1] + nums[k - 1]

answer = []
for _ in range(M):
    i, j = map(int, input().split())
    answer.append(prefix[j] - prefix[i - 1])

print("\n".join(map(str, answer)))
