let array = [];
const container = document.getElementById("array-container");
const startBtn = document.getElementById("startBtn");

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

function generateArray() {
  array = [];
  container.innerHTML = "";

  for (let i = 0; i < 20; i++) {
    const value = Math.floor(Math.random() * 100) + 10;
    array.push(value);
  }

  drawArray(array, []);
}

function drawArray(arr, active) {
  container.innerHTML = "";

  arr.forEach((val, idx) => {
    const bar = document.createElement("div");
    bar.classList.add("bar");
    bar.style.height = `${val * 2}px`;

    if (active.includes(idx)) {
      bar.classList.add("active");
    }

    container.appendChild(bar);
  });
}

function bubbleSortSteps(arr) {
  const a = arr.slice();
  const steps = [];
  const n = a.length;
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n - i - 1; j++) {
      steps.push({ array: a.slice(), active: [j, j + 1] });
      if (a[j] > a[j + 1]) {
        [a[j], a[j + 1]] = [a[j + 1], a[j]];
        steps.push({ array: a.slice(), active: [j, j + 1] });
      }
    }
  }
  return steps;
}

function selectionSortSteps(arr) {
  const a = arr.slice();
  const steps = [];
  const n = a.length;
  for (let i = 0; i < n; i++) {
    let minIdx = i;
    for (let j = i + 1; j < n; j++) {
      steps.push({ array: a.slice(), active: [minIdx, j] });
      if (a[j] < a[minIdx]) minIdx = j;
    }
    if (minIdx !== i) {
      [a[i], a[minIdx]] = [a[minIdx], a[i]];
      steps.push({ array: a.slice(), active: [i, minIdx] });
    }
  }
  return steps;
}

async function startSort() {
  startBtn.disabled = true;
  const algo = document.getElementById("algorithm").value;
  let steps = null;

  try {
    // try server first with a short timeout
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 3000);
    const response = await fetch("http://127.0.0.1:5000/sort", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ array, algorithm: algo }),
      signal: controller.signal
    });
    clearTimeout(timeout);

    if (response.ok) {
      steps = await response.json();
    } else {
      console.warn("Server responded with error, falling back to client-side sort");
    }
  } catch (err) {
    console.warn("Fetch failed, using client-side sorting:", err);
  }

  if (!steps) {
    if (algo === "bubble") {
      steps = bubbleSortSteps(array);
    } else {
      steps = selectionSortSteps(array);
    }
  }

  for (const step of steps) {
    drawArray(step.array, step.active);
    await sleep(200);
  }

  // update local array to the final sorted state
  if (steps && steps.length) {
    array = Array.isArray(steps[steps.length - 1].array)
      ? steps[steps.length - 1].array.slice()
      : array;
  }

  startBtn.disabled = false;
}

generateArray();
startBtn.addEventListener("click", startSort);

document.getElementById("generateBtn").addEventListener("click", generateArray);
