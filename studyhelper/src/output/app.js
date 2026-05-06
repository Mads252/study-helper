// flashcard-app.js
// Core interaction logic for the LLM Flashcard Application
// ----------------------------------------------------------
// This script assumes the HTML structure provided in the template and the
// `window.flashcardData` object that contains `cards` (array) and `total`.
// ----------------------------------------------------------
(() => {
  // ------- Configuration -------
  const STORAGE_KEY_INDEX = "flashcard-currentIndex";
  const STORAGE_KEY_FLIPPED = "flashcard-isFlipped";
  const ANIMATION_DURATION = 300; // matches CSS medium duration (0.3s)

  // ------- Cached DOM Elements -------
  const flashcardEl = document.getElementById("flashcard");
  const frontEl = document.getElementById("card-front");
  const backEl = document.getElementById("card-back");
  const progressEl = document.getElementById("progress");
  const prevBtn = document.getElementById("prev-btn");
  const nextBtn = document.getElementById("next-btn");
  const flipBtn = document.getElementById("flip-btn");
  const restartBtn = document.getElementById("restart-btn");

  // ------- State Variables -------
  const cards = window.flashcardData.cards;
  const totalCards = window.flashcardData.total;
  let currentIndex = 0;
  let isFlipped = false;
  let isAnimating = false; // prevents rapid state changes during CSS transition

  // ------- Utility Functions -------
  const saveState = () => {
    try {
      localStorage.setItem(STORAGE_KEY_INDEX, String(currentIndex));
      localStorage.setItem(STORAGE_KEY_FLIPPED, String(isFlipped));
    } catch (e) {
      // Storage quota exceeded or disabled – fail silently, app remains functional
      console.warn("Unable to persist flashcard state:", e);
    }
  };

  const loadState = () => {
    const idx = parseInt(localStorage.getItem(STORAGE_KEY_INDEX), 10);
    const flipped = localStorage.getItem(STORAGE_KEY_FLIPPED);
    if (!isNaN(idx) && idx >= 0 && idx < totalCards) currentIndex = idx;
    if (flipped === "true" || flipped === "false") isFlipped = flipped === "true";
  };

  const renderCard = () => {
    const card = cards[currentIndex];
    frontEl.textContent = card.question;
    backEl.textContent = card.answer;
    // Ensure flip state matches persisted value
    flashcardEl.classList.toggle("flipped", isFlipped);
    // Update ARIA live region – hide the side that is not visible for screen readers
    if (isFlipped) {
      frontEl.setAttribute("hidden", "");
      backEl.removeAttribute("hidden");
    } else {
      backEl.setAttribute("hidden", "");
      frontEl.removeAttribute("hidden");
    }
    updateProgress();
    updateButtonStates();
    // Update Flip button label for better UX
    flipBtn.textContent = isFlipped ? "Show Question" : "Show Answer";
  };

  const updateProgress = () => {
    progressEl.textContent = `Card ${currentIndex + 1} of ${totalCards}`;
  };

  const updateButtonStates = () => {
    prevBtn.disabled = currentIndex === 0;
    nextBtn.disabled = currentIndex === totalCards - 1;
  };

  const flipCard = () => {
    if (isAnimating) return; // ignore if a flip animation is still running
    isFlipped = !isFlipped;
    flashcardEl.classList.toggle("flipped", isFlipped);
    // Update hidden attributes for accessibility (after CSS transition start)
    if (isFlipped) {
      frontEl.setAttribute("hidden", "");
      backEl.removeAttribute("hidden");
    } else {
      backEl.setAttribute("hidden", "");
      frontEl.removeAttribute("hidden");
    }
    flipBtn.textContent = isFlipped ? "Show Question" : "Show Answer";
    saveState();
    // Temporarily block further interaction until animation ends
    isAnimating = true;
    setTimeout(() => (isAnimating = false), ANIMATION_DURATION);
  };

  const goToPrev = () => {
    if (currentIndex === 0) return;
    currentIndex--;
    isFlipped = false; // reset to question side when moving
    renderCard();
    saveState();
  };

  const goToNext = () => {
    if (currentIndex === totalCards - 1) return;
    currentIndex++;
    isFlipped = false;
    renderCard();
    saveState();
  };

  const restart = () => {
    currentIndex = 0;
    isFlipped = false;
    renderCard();
    saveState();
    // Move focus back to the flashcard for keyboard users
    flashcardEl.focus();
  };

  const handleKeydown = (e) => {
    // Ignore key events when focus is inside an input element (none in this UI)
    switch (e.key) {
      case "ArrowRight":
        e.preventDefault();
        goToNext();
        break;
      case "ArrowLeft":
        e.preventDefault();
        goToPrev();
        break;
      case " ": // spacebar
        e.preventDefault();
        flipCard();
        break;
      default:
        // do nothing for other keys
        break;
    }
  };

  const attachEventListeners = () => {
    // Click handlers – using explicit listeners rather than delegation for clarity
    flipBtn.addEventListener("click", flipCard);
    prevBtn.addEventListener("click", goToPrev);
    nextBtn.addEventListener("click", goToNext);
    restartBtn.addEventListener("click", restart);
    // Keyboard handling on the whole document (allows navigation without focusing a button)
    document.addEventListener("keydown", handleKeydown);
    // Optional: clean‑up on page unload to avoid memory leaks in SPA contexts
    window.addEventListener("beforeunload", saveState);
  };

  // ------- Initialization -------
  const init = () => {
    loadState();
    renderCard();
    attachEventListeners();
    // Ensure the flashcard element is focusable for screen‑reader users
    flashcardEl.setAttribute("tabindex", "0");
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
