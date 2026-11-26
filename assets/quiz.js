// Componente de quiz reutilizable por todas las lecciones HTML.
//
// Uso:
//   <div class="quiz" data-quiz>
//     <p class="q">1. She ___ to work every day.</p>
//     <div class="opts">
//       <button data-opt="a">goes</button>
//       <button data-opt="b" data-correct>go</button>
//     </div>
//   </div>
//
// Sin JavaScript el HTML sigue siendo legible; el feedback es la mejora.

(function () {
  "use strict";

  var TOTAL = 0;
  var RIGHT = 0;

  function feedback(quiz, ok, text) {
    var fb = quiz.querySelector(".fb");
    if (!fb) {
      fb = document.createElement("p");
      fb.className = "fb";
      quiz.appendChild(fb);
    }
    fb.className = "fb " + (ok ? "ok" : "no");
    fb.textContent = text;
  }

  function handle(button, quiz) {
    if (quiz.dataset.answered) return;
    quiz.dataset.answered = "1";

    var buttons = quiz.querySelectorAll("button[data-opt]");
    buttons.forEach(function (b) {
      b.disabled = true;
      if (b.hasAttribute("data-correct")) b.classList.add("correct");
    });

    var ok = button.hasAttribute("data-correct");
    if (!ok) button.classList.add("wrong");

    TOTAL += 1;
    if (ok) RIGHT += 1;

    var explain = quiz.getAttribute("data-explain") || "";
    feedback(quiz, ok, ok ? "Correcto. " + explain : "Todavía no. " + explain);

    var score = document.querySelector("[data-score]");
    if (score) {
      score.textContent = RIGHT + " / " + TOTAL + " correctas";
    }
  }

  function init() {
    document.querySelectorAll("[data-quiz]").forEach(function (quiz) {
      var already = false;
      quiz.querySelectorAll("button[data-opt]").forEach(function (button) {
        button.addEventListener("click", function () { handle(button, quiz); });
        if (button.hasAttribute("data-correct") || button.classList.contains("correct")) {
          already = true;
        }
      });
      if (already) quiz.dataset.answered = "1";
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
