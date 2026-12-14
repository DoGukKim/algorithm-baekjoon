// TimeComplexity: O(N log N)
// SpaceComplexity: O(N)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
const input = fs.readFileSync(path, "utf8").trim().split("\n");

const N = Number(input[0]);
const numbers = input[1]
  .split(" ")
  .map(Number)
  .sort((a, b) => a - b);
const X = Number(input[2]);

let left = 0;
let right = N - 1;
let count = 0;

while (left < right) {
  const sum = numbers[left] + numbers[right];
  if (sum === X) {
    count++;
    left++;
    right--;
  } else if (sum < X) {
    left++;
  } else {
    right--;
  }
}

console.log(count);
