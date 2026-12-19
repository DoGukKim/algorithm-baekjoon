# TimeComplexity: O(N)
# SpaceComplexity: O(N)
import sys
from collections import deque

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline

n = int(input())
graph = [[] for _ in range(n + 1)]
for i in range(n - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (n + 1)
parent[1] = 1
queue = deque([1])

while queue:
    current = queue.popleft()
    for next in graph[current]:
        if parent[next] != 0:
            continue
        parent[next] = current
        queue.append(next)

print("\n".join(map(str, parent[2:])))
