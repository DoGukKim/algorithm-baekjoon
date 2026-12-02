# TimeComplexity: O(N)
# SpaceComplexity: O(N)
import os
import sys

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", encoding="utf-8")


def main() -> None:
    input = sys.stdin.readline
    stack: list[str] = []
    out: list[str] = []

    commands = {
        "push": stack.append,
        "pop": lambda: stack.pop() if stack else "-1",
        "size": lambda: str(len(stack)),
        "empty": lambda: "0" if stack else "1",
        "top": lambda: stack[-1] if stack else "-1",
    }

    for _ in range(int(input())):
        cmd, *args = input().split()
        result = commands[cmd](*args)

        if result is not None:
            out.append(result)

    print("\n".join(out))


main()
