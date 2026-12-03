document.addEventListener("click", event => {
  const button = event.target.closest("button");
  const menu = document.querySelector("details[open]");
  if (menu && !menu.contains(event.target)) menu.open = false;
  if (!button) return;
  if (button.dataset.open) document.getElementById(button.dataset.open).showModal();
  if (button.hasAttribute("data-close")) button.closest("dialog").close();
  if (button.dataset.toast) {
    document.getElementById(button.dataset.toast).textContent = "La notification de test a bien été affichée.";
  }
});
document.addEventListener("keydown", event => {
  const menu = document.querySelector("details[open]");
  if (event.key === "Escape" && menu) {
    menu.open = false;
    menu.querySelector("summary").focus();
  }
});
matchMedia("(min-width: 761px)").addEventListener("change", event => {
  if (event.matches) document.querySelector("#drawer[open]")?.close();
});
