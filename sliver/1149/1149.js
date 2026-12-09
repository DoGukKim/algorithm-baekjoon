// TimeComplexity: O(N)
// SpaceComplexity: O(N)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");
const N = Number(input[0]);
const cost = input
  .slice(1, N + 1)
  .map((line) => line.trim().split(/\s+/).map(Number));

const dp = Array.from({ length: N }, () => [0, 0, 0]);
dp[0] = [...cost[0]];

for (let i = 1; i < N; i++) {
  dp[i][0] = cost[i][0] + Math.min(dp[i - 1][1], dp[i - 1][2]);
  dp[i][1] = cost[i][1] + Math.min(dp[i - 1][0], dp[i - 1][2]);
  dp[i][2] = cost[i][2] + Math.min(dp[i - 1][0], dp[i - 1][1]);
}

console.log(Math.min(...dp[N - 1]));
