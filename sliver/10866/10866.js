// 10866 덱
// TimeComplexity: O(N^2)
// SpaceComplexity: O(N)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");

const N = Number(input[0]);

const deque = [];
const results = [];

const commands = {
  push_front: (x) => {
    deque.unshift(x);
  },
  push_back: (x) => {
    deque.push(x);
  },
  pop_front: () => deque.shift() ?? -1,
  pop_back: () => deque.pop() ?? -1,
  size: () => deque.length,
  empty: () => (deque.length === 0 ? 1 : 0),
  front: () => deque[0] ?? -1,
  back: () => deque[deque.length - 1] ?? -1,
};

for (let i = 1; i <= N; i++) {
  const [command, value] = input[i].trim().split(" ");
  const result = commands[command](value);
  if (result !== undefined) results.push(result);
}

console.log(results.join("\n"));
