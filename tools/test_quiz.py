# -*- coding: utf-8 -*-
"""Prueba de humo del componente de quiz en un navegador real.

    python3 tools/test_quiz.py

Construye un HTML temporal con assets/quiz.js, lo abre en Chromium headless,
simula un clic correcto y uno incorrecto, y verifica que hay feedback y que el
marcador avanza. Falla con código 1 si algo no responde.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BROWSER = next((b for b in ("chromium", "chromium-browser", "google-chrome",
                            "google-chrome-stable") if shutil.which(b)), None)

FIXTURE = """<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>quiz test</title></head>
<body>
<div class="quiz" data-quiz data-explain="*am* va con *I*.">
  <p class="q">1. I ___ a teacher.</p>
  <div class="opts">
    <button data-opt="a">is</button>
    <button data-opt="b" data-correct>am</button>
    <button data-opt="c">are</button>
    <button data-opt="d">be</button>
  </div>
</div>
<div class="quiz" data-quiz data-explain="tercera persona.">
  <p class="q">2. She ___ my sister.</p>
  <div class="opts">
    <button data-opt="a">am</button>
    <button data-opt="b">are</button>
    <button data-opt="c" data-correct>is</button>
    <button data-opt="d">be</button>
  </div>
</div>
<p><span data-score>0 / 0 correctas</span></p>
<script src="quiz.js"></script>
<script>
window.addEventListener("load", function () {
  var qs = document.querySelectorAll(".quiz");
  qs[0].querySelector('button[data-opt="c"]').click();  // incorrecta
  qs[1].querySelector('button[data-opt="c"]').click();  // correcta
  var out = [];
  qs.forEach(function (q) {
    var fb = q.querySelector(".fb");
    out.push((fb ? fb.className + ":" + fb.textContent : "sin-feedback"));
  });
  out.push(document.querySelector("[data-score]").textContent);
  document.body.setAttribute("data-test", out.join(" || "));
});
</script>
</body></html>
"""


def main():
    if not BROWSER:
        print("SKIP: no hay Chromium/Chrome para la prueba de navegador")
        return 0
    tmp = tempfile.mkdtemp(prefix="quiz-test-", dir="/tmp/opencode")
    try:
        shutil.copy(os.path.join(ROOT, "assets", "quiz.js"),
                    os.path.join(tmp, "quiz.js"))
        page = os.path.join(tmp, "test.html")
        with open(page, "w", encoding="utf-8") as f:
            f.write(FIXTURE)
        out = subprocess.run(
            [BROWSER, "--headless", "--no-sandbox", "--disable-gpu",
             "--virtual-time-budget=3000", "--dump-dom", page],
            capture_output=True, text=True, timeout=60).stdout
        m = re.search(r'data-test="([^"]*)"', out)
        if not m:
            print("FAIL: el navegador no ejecutó la prueba")
            return 1
        result = m.group(1)
        print(result)
        checks = [
            ("feedback incorrecto", "fb no:" in result),
            ("feedback correcto", "fb ok:" in result),
            ("marcador 1/2", "1 / 2 correctas" in result),
            ("asteriscos limpiados", "*am*" not in result),
        ]
        failed = [name for name, ok in checks if not ok]
        if failed:
            print("FAIL: " + ", ".join(failed))
            return 1
        print("OK: el quiz responde, corrige y actualiza el marcador")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
