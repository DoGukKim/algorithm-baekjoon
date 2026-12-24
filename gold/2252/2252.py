import sys
from collections import deque

if sys.platform != "linux":
    sys.stdin = open("input.txt")
input = sys.stdin.readline

n, m = map(int, input().split())

graph = [[] for _ in range(n + 1)]
count = [0] * (n + 1)
for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    count[b] += 1

queue = deque(i for i in range(1, n + 1) if count[i] == 0)

line = []
while queue:
    cur = queue.popleft()
    line.append(cur)
    for nxt in graph[cur]:
        count[nxt] -= 1
        if count[nxt] == 0:
            queue.append(nxt)

print(*line)
