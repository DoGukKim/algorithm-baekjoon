# TimeComplexity: O(N + K)
# SpaceComplexity: O(N + K)
import sys
from collections import deque

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline

for _ in range(int(input())):
    n, k = map(int, input().split())
    d = [0] + list(map(int, input().split()))

    graph = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)
    for _ in range(k):
        x, y = map(int, input().split())
        graph[x].append(y)
        indegree[y] += 1
    w = int(input())

    done = d[:]
    queue = deque(v for v in range(1, n + 1) if indegree[v] == 0)

    while queue:
        u = queue.popleft()
        for v in graph[u]:
            done[v] = max(done[v], done[u] + d[v])
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    print(done[w])
