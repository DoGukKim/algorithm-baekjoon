// TimeComplexity: O(N + M)
// SpaceComplexity: O(N + M)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");

const [N, M] = input[0].split(" ").map(Number);
const nums = input[1].split(" ").map(Number);
const prefix = [0, ...nums];
for (let k = 1; k <= N; k++) prefix[k] += prefix[k - 1];

const answer = [];
for (let q = 0; q < M; q++) {
  const [i, j] = input[2 + q].split(" ").map(Number);
  answer.push(prefix[j] - prefix[i - 1]);
}

console.log(answer.join("\n"));
