import { setTagColours } from "./dynamicTagColours.js";
import { prevSlide, nextSlide } from "./carousel.js";
import { addPreventMenuListener } from "./preventMenu.js";

setTagColours();

document.addEventListener("DOMContentLoaded", function () {
  const toggle = document.querySelector(".menu-toggle");
  const menu = document.querySelector(".menu-items");
  const feedbackButton = document.querySelector(".feedback-tab");
  const feedbackModal = document.querySelector("#feedback-modal");

  toggle.addEventListener("click", () => {
    const isOpen = menu.classList.toggle("open");
    toggle.setAttribute("aria-expanded", isOpen);
  });
  addPreventMenuListener();

  if (feedbackButton && feedbackModal instanceof HTMLDialogElement) {
    feedbackButton.addEventListener("click", () => feedbackModal.showModal());
    feedbackModal.addEventListener("click", (event) => {
      if (event.target === feedbackModal) {
        feedbackModal.close();
      }
    });
  }

  if (document.querySelector(".carousel")) {
    const carouselButtonNext = document.querySelector(".carousel__buttons--next");
    const carouselButtonPrev = document.querySelector(".carousel__buttons--prev");
    carouselButtonNext.addEventListener("click", nextSlide);
    carouselButtonPrev.addEventListener("click", prevSlide);
  }
});
