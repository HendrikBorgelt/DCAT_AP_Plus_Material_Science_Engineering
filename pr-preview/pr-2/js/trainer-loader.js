/* Loader of the training workspace (see docs/training/ and trainer/).
 *
 * Runs on every page, but only does something on pages with a workspace element:
 *
 *   <div class="dpmse-trainer" data-pattern="<pattern id>" markdown> task text </div>
 *
 * The workspace module (docs/training/app/trainer.js, ~500 KB, ~160 KB gzipped) and its stylesheet are loaded
 * the first time such a page is shown. Material's instant navigation swaps pages without a
 * reload; document$ emits on every page, so workspaces are mounted (and the ones of pages that
 * are gone are freed) on each emission.
 */
(function () {
  "use strict";
  var script = document.currentScript;
  var base = new URL("../training/app/", script ? script.src : location.href);
  var modulePromise = null;

  function ensureStylesheet() {
    if (document.querySelector("link[data-dpmse-trainer]")) return;
    var link = document.createElement("link");
    link.rel = "stylesheet";
    link.href = new URL("trainer.css", base).href;
    link.setAttribute("data-dpmse-trainer", "");
    document.head.appendChild(link);
  }

  function run() {
    var hosts = document.querySelectorAll(".dpmse-trainer");
    if (modulePromise) {
      modulePromise.then(function (m) { m.unmountDetached(); });
    }
    if (!hosts.length) {
      document.documentElement.classList.remove("dpmse-focus", "dpmse-nav-open");
      return;
    }
    ensureStylesheet();
    modulePromise = modulePromise || import(new URL("trainer.js", base).href);
    modulePromise.then(function (m) {
      hosts.forEach(function (host) { m.mount(host); });
    }).catch(function (err) {
      hosts.forEach(function (host) {
        var note = document.createElement("p");
        note.className = "dpmse-trainer__error";
        note.textContent = "The training workspace could not be loaded: " + err.message;
        host.prepend(note);
      });
    });
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(run);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else {
    run();
  }
})();
