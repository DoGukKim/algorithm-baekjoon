# TimeComplexity: O(P + N)
# SpaceComplexity: O(N)
import sys

read = sys.stdin if sys.platform == "linux" else open("input.txt")
input = list(map(int, read.read().strip().split()))

print(input)
