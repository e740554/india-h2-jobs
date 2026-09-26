/* Input-aware motion. Data and keyboard operations remain immediate. */
(function () {
  "use strict";
  const root = document.documentElement;
  document.addEventListener("keydown", function () {
    root.dataset.input = "keyboard";
  }, { capture: true });
  document.addEventListener("pointerdown", function () {
    root.dataset.input = "pointer";
  }, { capture: true, passive: true });

  const modes = document.getElementById("modeToggle");
  if (!modes) return;
  const indicator = document.createElement("span");
  indicator.className = "mode-indicator";
  indicator.setAttribute("aria-hidden", "true");
  modes.appendChild(indicator);
  function positionIndicator() {
    const active = modes.querySelector('[aria-pressed="true"]');
    if (!active) return;
    const group = modes.getBoundingClientRect();
    const button = active.getBoundingClientRect();
    indicator.style.transform = "translateX(" + (button.left - group.left) + "px) scaleX(" + button.width + ")";
  }
  positionIndicator();
  modes.classList.add("has-indicator");
  new MutationObserver(positionIndicator).observe(modes, {
    subtree: true, attributes: true, attributeFilter: ["aria-pressed"]
  });
  if (typeof ResizeObserver === "function") new ResizeObserver(positionIndicator).observe(modes);
  if (document.fonts) document.fonts.ready.then(positionIndicator);
})();
