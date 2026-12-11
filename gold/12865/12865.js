// TimeComplexity: O(NK)
// SpaceComplexity: O(K)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");

const [N, K] = input[0].split(" ").map(Number);
const dp = Array.from({ length: K + 1 }, () => 0);

for (let i = 1; i <= N; i++) {
  const [w, v] = input[i].split(" ").map(Number);

  for (let j = K; j >= w; j--) {
    const value = dp[j - w] + v;
    dp[j] = Math.max(dp[j], value);
  }
}

console.log(dp[K]);
