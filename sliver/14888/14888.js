// TimeComplexity: O(4^N)
// SpaceComplexity: O(N)
const input = require("fs")
  .readFileSync("input.txt")
  .toString()
  .trim()
  .split("\n");

const N = Number(input[0].trim());
const A = input[1].trim().split(" ").map(Number);
const operators = input[2].trim().split(" ").map(Number);

let max = -Infinity;
let min = Infinity;

const calc = [
  (a, b) => a + b,
  (a, b) => a - b,
  (a, b) => a * b,
  (a, b) => Math.trunc(a / b),
];

const dfs = (index, value) => {
  if (index === N) {
    if (value > max) max = value;
    if (value < min) min = value;
    return;
  }

  for (let i = 0; i < 4; i++) {
    if (operators[i] === 0) continue;
    operators[i]--;
    dfs(index + 1, calc[i](value, A[index]));
    operators[i]++;
  }
};

dfs(1, A[0]);

console.log(`${max}\n${min}`);
