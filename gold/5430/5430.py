# TimeComplexity: O(P + N)
# SpaceComplexity: O(N)
import os
import sys
from collections import deque

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", encoding="utf-8")


input = sys.stdin.readline

T = int(input())
result = []

for _ in range(T):
    p = input().strip()
    n = int(input())
    line = input().strip()
    arr = line[1:-1].split(",") if n > 0 else []

    dq = deque(arr)

    is_reverse = False
    is_error = False

    for cmd in p:
        if cmd == "R":
            is_reverse = not is_reverse
        else:
            if len(dq) == 0:
                is_error = True
                break
            if is_reverse:
                dq.pop()
            else:
                dq.popleft()

    if is_error:
        result.append("error")
    else:
        if is_reverse:
            dq.reverse()
        result.append("[" + ",".join(dq) + "]")

for res in result:
    print(res)
