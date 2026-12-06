// TimeComplexity: O(T * N)
// SpaceComplexity: O(N)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");

const T = Number(input[0]);
const answers = [];

for (let i = 1; i <= T; i++) {
  const N = Number(input[i]);
  const dp = Array.from({ length: 12 }, () => 0);
  dp[1] = 1;
  dp[2] = 2;
  dp[3] = 4;

  for (let j = 4; j <= N; j++) {
    dp[j] = dp[j - 1] + dp[j - 2] + dp[j - 3];
  }

  answers.push(dp[N]);
}

console.log(answers.join("\n"));
