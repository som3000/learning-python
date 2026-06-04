const width = 100;
// let stepSize = 1;
const height = 100;
function myNoise(xMin, xMax, itersNum = 2, inStepSize = 1) {
  const obj = {};
  for (let iterIndex = 1; iterIndex <= itersNum; iterIndex++) {
    const stepSize = inStepSize / 2 ** (iterIndex - 1);
    for (let x = xMin; x <= xMax; x += stepSize) {
      obj[x] = obj[x] || 0;
      obj[x] += Math.random() * height / 2 ** (iterIndex - 1);
    }
  }
  return obj;
}

const obj = myNoise(0, width, 2, 1);
const arr = Object.entries(obj).map((x) => [Number(x[0]),x[1]]).sort((a, b) =>
  a[0] - b[0]
);
// console.log(arr);

for (const val of arr) {
  // vertex(parseInt(val[0]), val[1]);
  console.log(val[0], val[1]);
}

// console.log(myNoise(0, 20, 2));
