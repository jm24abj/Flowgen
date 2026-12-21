
const container = document.getElementById("leftPane").parentElement;
const leftPane = document.getElementById("leftPane");
const rightPane = document.getElementById("rightPane");
const divider = document.getElementById("divider");

const MIN_SIZE = 300;

let isDragging = false;

function resizePanes(event) {
    if (!isDragging) return;

    const isVertical = window.innerWidth <= 600;
    const rect = container.getBoundingClientRect();

    const totalSize = isVertical ? rect.height : rect.width;
    const position = isVertical ? event.clientY - rect.top : event.clientX - rect.left;

    const dividerSize = isVertical ? divider.offsetHeight : divider.offsetWidth;

    const availableSize = totalSize - dividerSize;

    const newSize = Math.max(
        MIN_SIZE,
        Math.min(position, availableSize - MIN_SIZE)
    );

    const percentage = (newSize / availableSize) * 100;

    if (isVertical) {
        leftPane.style.height = percentage + "%";
        leftPane.style.width = "100%";
        rightPane.style.flex = "1";
    } else {
        leftPane.style.width = percentage + "%";
        leftPane.style.height = "100%";
        rightPane.style.flex = "1";
    }
}

divider.addEventListener("pointerdown", (event) => {
    isDragging = true;
    divider.setPointerCapture(event.pointerId);
    document.body.style.userSelect = "none";
});

divider.addEventListener("pointermove", resizePanes);

divider.addEventListener("pointerup", () => {
    isDragging = false;
    document.body.style.userSelect = "";
});

divider.addEventListener("pointercancel", () => {
    isDragging = false;
    document.body.style.userSelect = "";
});

// Keyboard accessibility
divider.addEventListener("keydown", (event) => {
    const isVertical = window.innerWidth <= 600;
    const key = isVertical ? "ArrowDown" : "ArrowRight";
    const reverseKey = isVertical ? "ArrowUp" : "ArrowLeft";

    if (event.key === key || event.key === reverseKey) {
        event.preventDefault();

        const rect = container.getBoundingClientRect();
        const currentSize = isVertical ? leftPane.offsetHeight : leftPane.offsetWidth;

        const change = event.key === key ? 20 : -20;
        const newSize = currentSize + change;

        const totalSize = isVertical ? rect.height : rect.width;
        const dividerSize = isVertical ? divider.offsetHeight : divider.offsetWidth;

        const availableSize = totalSize - dividerSize;

        const percentage = Math.max(
            MIN_SIZE,
            Math.min(newSize, availableSize - MIN_SIZE)
        ) / availableSize * 100;

        if (isVertical) {
            leftPane.style.height = percentage + "%";
        } else {
            leftPane.style.width = percentage + "%";
        }
    }
});
