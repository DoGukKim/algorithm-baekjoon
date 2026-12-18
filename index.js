// TimeComplexity: O(N log N)
// SpaceComplexity: O(N)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");
