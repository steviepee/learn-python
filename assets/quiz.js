/* Reusable quiz widget.
 *
 * Markup contract:
 *   <div class="quiz" data-answer="1">
 *     <p class="quiz-prompt">What does this print?</p>
 *     <pre><code>...</code></pre>
 *     <div class="quiz-options">
 *       <button class="quiz-option">[1, 2, 3]</button>
 *       <button class="quiz-option">[1, 2, 4]</button>
 *     </div>
 *     <div class="quiz-feedback"><p>Explanation shown after answering.</p></div>
 *   </div>
 *
 * data-answer is the zero-based index of the correct button.
 * One attempt per question: answering locks the widget. That is deliberate — committing
 * to an answer before seeing feedback is what makes retrieval practice work. Re-reading
 * the explanation without having committed feels productive and teaches almost nothing.
 */

(function () {
  function initQuiz(quiz) {
    var correctIndex = parseInt(quiz.dataset.answer, 10);
    var options = Array.prototype.slice.call(quiz.querySelectorAll(".quiz-option"));
    var feedback = quiz.querySelector(".quiz-feedback");

    options.forEach(function (option, index) {
      option.addEventListener("click", function () {
        if (quiz.dataset.answered === "true") return;
        quiz.dataset.answered = "true";

        options.forEach(function (other, otherIndex) {
          other.disabled = true;
          if (otherIndex === correctIndex) other.classList.add("correct");
        });
        if (index !== correctIndex) option.classList.add("wrong");

        if (feedback) feedback.classList.add("shown");
        quiz.dispatchEvent(
          new CustomEvent("quiz:answered", {
            bubbles: true,
            detail: { correct: index === correctIndex }
          })
        );
      });
    });
  }

  function initAll() {
    document.querySelectorAll(".quiz").forEach(initQuiz);
    trackScore();
  }

  /* Optional running score, if the page provides <span data-quiz-score></span>. */
  function trackScore() {
    var readout = document.querySelector("[data-quiz-score]");
    if (!readout) return;
    var total = document.querySelectorAll(".quiz").length;
    var answered = 0;
    var correct = 0;

    document.addEventListener("quiz:answered", function (event) {
      answered += 1;
      if (event.detail.correct) correct += 1;
      readout.textContent = correct + " / " + answered + " (of " + total + ")";
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initAll);
  } else {
    initAll();
  }
})();
