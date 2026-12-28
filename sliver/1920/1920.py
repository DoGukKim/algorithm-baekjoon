# TimeComplexity: O(N + M)
# SpaceComplexity: O(N + M)
import sys

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline
n = int(input())
nums = set(map(int, input().split()))
m = int(input())
targets = list(map(int, input().split()))

print("\n".join("1" if t in nums else "0" for t in targets))

# 풀이 2
# TimeComplexity: O(N log N + M)
# SpaceComplexity: O(N + M)
import sys

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline
n = int(input())
nums = sorted(map(int, input().split()))
m = int(input())
targets = list(map(int, input().split()))


def binary_search(target):
    lp, rp = 0, n - 1
    while lp <= rp:
        pivot = (lp + rp) // 2
        if nums[pivot] == target:
            return 1
        if target < nums[pivot]:
            rp = pivot - 1
        else:
            lp = pivot + 1
    return 0


print("\n".join(str(binary_search(t)) for t in targets))
