// TimeComplexity: O(N)
// SpaceComplexity: O(N)
const input = require("fs")
  .readFileSync("/dev/stdin", "utf8")
  .trim()
  .split("\n");
const N = Number(input[0]);
const stack = [];
const out = [];

const COMMAND_MAP = {
  push: (x) => {
    stack.push(Number(x));
  },
  pop: () => (stack.length ? stack.pop() : -1),
  size: () => stack.length,
  empty: () => (stack.length ? 0 : 1),
  top: () => (stack.length ? stack[stack.length - 1] : -1),
};

for (let i = 1; i <= N; i++) {
  const [command, value] = input[i].trim().split(" ");
  const result = COMMAND_MAP[command](value);
  if (result !== undefined) out.push(result);
}

console.log(out.join("\n"));
