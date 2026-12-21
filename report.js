const form = document.querySelector("#form");
const device = document.querySelector("#device");
const details = document.querySelector("#details");
const note = document.querySelector("#note");
const message = document.querySelector("#message");
const help = message.textContent;
const empty = note.textContent;

form.addEventListener("input", () => {
  details.setCustomValidity("");
  message.textContent = help;
  const parts = [device.value, details.value.trim()];
  note.textContent = parts.filter(Boolean).join("\n") || empty;
});

form.addEventListener("reset", () => {
  details.setCustomValidity("");
  note.textContent = empty;
  message.textContent = help;
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!details.value.trim()) {
    details.setCustomValidity("Describe the problem first.");
    details.reportValidity();
    return;
  }

  try {
    await navigator.clipboard.writeText(note.textContent);
    message.textContent = "Copied. Give the note to the lab assistant.";
  } catch {
    message.textContent = "Select the note and copy it, or show it at the desk.";
  }
});
