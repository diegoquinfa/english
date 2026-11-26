// Componente de quiz reutilizable por todas las lecciones HTML.
//
// Uso:
//   <div class="quiz" data-quiz data-explain="por qué">
//     <p class="q">1. She ___ to work every day.</p>
//     <div class="opts">
//       <button data-opt="a">go</button>
//       <button data-opt="b" data-correct>goes</button>
//     </div>
//   </div>
//   <span data-score>0 / 0 correctas</span>
//
// Sin JavaScript el HTML sigue siendo legible; el feedback es la mejora.

(function () {
  "use strict";

  var TOTAL = 0;
  var RIGHT = 0;

  function plain(text) {
    return (text || "").replace(/\*([^*]+)\*/g, "$1").trim();
  }

  function feedback(quiz, ok, text) {
    var fb = quiz.querySelector(".fb");
    if (!fb) {
      fb = document.createElement("p");
      fb.className = "fb";
      quiz.appendChild(fb);
    }
    fb.className = "fb " + (ok ? "ok" : "no");
    fb.textContent = (ok ? "Correcto. " : "Todavía no. ") + plain(text);
  }

  function handle(button, quiz) {
    if (quiz.dataset.answered === "1") return;
    quiz.dataset.answered = "1";

    var buttons = quiz.querySelectorAll("button[data-opt]");
    Array.prototype.forEach.call(buttons, function (b) {
      b.disabled = true;
      if (b.hasAttribute("data-correct")) b.classList.add("correct");
    });

    var ok = button.hasAttribute("data-correct");
    if (!ok) button.classList.add("wrong");

    TOTAL += 1;
    if (ok) RIGHT += 1;

    feedback(quiz, ok, quiz.getAttribute("data-explain"));

    var score = document.querySelector("[data-score]");
    if (score) score.textContent = RIGHT + " / " + TOTAL + " correctas";
  }

  function init() {
    var quizzes = document.querySelectorAll("[data-quiz]");
    Array.prototype.forEach.call(quizzes, function (quiz) {
      var buttons = quiz.querySelectorAll("button[data-opt]");
      Array.prototype.forEach.call(buttons, function (button) {
        button.addEventListener("click", function () {
          handle(button, quiz);
        });
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
