function toggleLyrics(cardElement) {
  const previewView = cardElement.querySelector(".preview-view");
  const fullView = cardElement.querySelector(".full-view");
  const hint = cardElement.querySelector(".click-hint");

  if (fullView.style.display === "none" || fullView.style.display === "") {
    // Expand
    previewView.style.display = "none";
    fullView.style.display = "block";
    hint.innerHTML =
      '<i class="bi bi-arrows-collapse me-1"></i> Click to Collapse';
    cardElement.style.borderLeft = "5px solid #23d5ab";
  } else {
    // Collapse
    previewView.style.display = "block";
    fullView.style.display = "none";
    hint.innerHTML = '<i class="bi bi-arrows-expand me-1"></i> Click to Expand';
    cardElement.style.borderLeft = "none";
  }
}
