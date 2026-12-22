const pane = document.getElementById("rightPane");

const viewport = pane.querySelector(".viewport");
const world = pane.querySelector(".world");
const paper = pane.querySelector(".paper");

const view = { x: 0, y: 0, scale: 1 };
const MIN = 0.2, MAX = 4;

function apply() {
  world.style.transform = `translate(${view.x}px, ${view.y}px) scale(${view.scale})`;
}

function zoomAt(factor, px = viewport.clientWidth / 2, py = viewport.clientHeight / 2) {
  const next = Math.min(MAX, Math.max(MIN, view.scale * factor));
  const k = next / view.scale;
  view.x = px - (px - view.x) * k;
  view.y = py - (py - view.y) * k;
  view.scale = next;
  apply();
}

function centre(scale) {
  const w = paper.width.baseVal.value, h = paper.height.baseVal.value;
  view.scale = scale;
  view.x = (viewport.clientWidth - w * scale) / 2;
  view.y = (viewport.clientHeight - h * scale) / 2;
  apply();
}

function fit() {
  const s = Math.min(
    (viewport.clientWidth - 60) / paper.width.baseVal.value,
    (viewport.clientHeight - 60) / paper.height.baseVal.value
  );
  centre(Math.min(MAX, Math.max(MIN, s)));
}

viewport.addEventListener("wheel", (e) => {
  e.preventDefault();
  const r = viewport.getBoundingClientRect();
  zoomAt(Math.exp(-e.deltaY * 0.0015), e.clientX - r.left, e.clientY - r.top);
}, { passive: false });

let last = null;
viewport.addEventListener("pointerdown", (e) => {
  if (e.button !== 0 || !e.isPrimary) return;
  last = { x: e.clientX, y: e.clientY };
  viewport.setPointerCapture(e.pointerId);
  viewport.classList.add("dragging");
});

viewport.addEventListener("pointermove", (e) => {
  if (!last || !e.isPrimary) return;
  view.x += e.clientX - last.x;
  view.y += e.clientY - last.y;
  last = { x: e.clientX, y: e.clientY };
  apply();
});

for (const type of ["pointerup", "pointercancel"]) {
  viewport.addEventListener(type, () => {
    last = null;
    viewport.classList.remove("dragging");
  });
}

viewport.addEventListener("keydown", (e) => {
  const moves = { ArrowLeft: [40, 0], ArrowRight: [-40, 0], ArrowUp: [0, 40], ArrowDown: [0, -40] };
  if (moves[e.key]) {
    view.x += moves[e.key][0];
    view.y += moves[e.key][1];
    apply();
  } else if (e.key === "+" || e.key === "=") zoomAt(1.2);
  else if (e.key === "-") zoomAt(1 / 1.2);
  else if (e.key === "0") centre(1);
  else return;
  e.preventDefault();
});

const actions = { fit, in: () => zoomAt(1.2), out: () => zoomAt(1 / 1.2)};
pane.querySelector(".canvas-controls").addEventListener("click", (e) => {
  const action = e.target.dataset.action;
  if (action) actions[action]();
});

requestAnimationFrame(() => centre(1));