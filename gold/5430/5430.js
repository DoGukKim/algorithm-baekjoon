// TimeComplexity: O(p + n)
// SpaceComplexity: O(n)
const fs = require("fs");
const path = fs.existsSync("input.txt") ? "input.txt" : "/dev/stdin";
let input = fs.readFileSync(path, "utf8").trim().split("\n");

const T = Number(input[0]);
const answer = [];

for (let t = 0; t < T; t++) {
  const p = input[t * 3 + 1];
  const n = Number(input[t * 3 + 2]);
  const arr = JSON.parse(input[t * 3 + 3]);

  let head = 0;
  let tail = n - 1;
  let isReversed = false;
  let isError = false;

  for (let i = 0; i < p.length; i++) {
    if (p[i] === "D") {
      if (head > tail) {
        isError = true;
        break;
      }

      if (isReversed) tail--;
      else head++;
    }

    if (p[i] === "R") {
      isReversed = !isReversed;
    }
  }

  if (isError) {
    answer.push("error");
    continue;
  }

  const rest = arr.slice(head, tail + 1);
  if (isReversed) rest.reverse();
  answer.push(`[${rest.join(",")}]`);
}

console.log(answer.join("\n"));
