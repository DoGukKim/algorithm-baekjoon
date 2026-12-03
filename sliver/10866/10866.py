# TimeComplexity: O(N)
# SpaceComplexity: O(N)
import os
import sys
from collections import deque

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", encoding="utf-8")


def main() -> None:
    input = sys.stdin.readline
    dq: deque[str] = deque()
    out: list[str] = []

    commands = {
        "push_front": dq.appendleft,
        "push_back": dq.append,
        "pop_front": lambda: dq.popleft() if dq else "-1",
        "pop_back": lambda: dq.pop() if dq else "-1",
        "size": lambda: str(len(dq)),
        "empty": lambda: "0" if dq else "1",
        "front": lambda: dq[0] if dq else "-1",
        "back": lambda: dq[-1] if dq else "-1",
    }

    for _ in range(int(input())):
        cmd, *args = input().split()
        result = commands[cmd](*args)
        if result is not None:
            out.append(result)

    print("\n".join(out))


main()
