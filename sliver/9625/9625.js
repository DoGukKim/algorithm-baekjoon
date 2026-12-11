// TimeComplexity: O(K)
// SpaceComplexity: O(K)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");

const K = Number(input[0]);
const dp = Array.from({ length: K + 1 }, () => [0, 0]);
dp[0] = [1, 0];
dp[1] = [0, 1];

for (let n = 2; n <= K; n++) {
  dp[n][0] = dp[n - 1][0] + dp[n - 2][0];
  dp[n][1] = dp[n - 1][1] + dp[n - 2][1];
}

console.log(dp[K][0], dp[K][1]);
