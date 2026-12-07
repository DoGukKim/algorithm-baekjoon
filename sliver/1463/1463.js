// TimeComplexity: O(N)
// SpaceComplexity: O(N)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");

const N = Number(input[0]);
const dp = Array.from({ length: N + 1 }, () => 0);
dp[2] = 1;
dp[3] = 1;

for (let i = 4; i <= N; i++) {
  dp[i] = dp[i - 1] + 1;
  if (i % 2 === 0) dp[i] = Math.min(dp[i], dp[i / 2] + 1);
  if (i % 3 === 0) dp[i] = Math.min(dp[i], dp[i / 3] + 1);
}

console.log(dp[N]);
