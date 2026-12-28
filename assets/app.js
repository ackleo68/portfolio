/* Portfolio Léo Ackermann — interactions (aucune dépendance) */
(function () {
  "use strict";

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var hoverOK = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* ---------------------------------------------------------------
     1. En-tête : filet au défilement (IntersectionObserver, pas de scroll)
  ---------------------------------------------------------------- */
  var header = document.querySelector(".site-header");
  var sentinel = document.getElementById("top-sentinel");
  if (header && sentinel && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      header.classList.toggle("is-stuck", !entries[0].isIntersecting);
    }, { threshold: 0 }).observe(sentinel);
  }

  /* ---------------------------------------------------------------
     2. Progression de lecture (barre en haut)
  ---------------------------------------------------------------- */
  var bar = document.createElement("div");
  bar.className = "read-progress";
  bar.setAttribute("aria-hidden", "true");
  document.body.appendChild(bar);
  if (!reduce) {
    var ticking = false;
    var updateBar = function () {
      ticking = false;
      var h = document.documentElement.scrollHeight - window.innerHeight;
      var y = window.scrollY || window.pageYOffset;
      var p = h > 0 ? Math.min(1, Math.max(0, y / h)) : 0;
      bar.style.transform = "scaleX(" + p.toFixed(4) + ")";
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; window.requestAnimationFrame(updateBar); }
    }, { passive: true });
    updateBar();
  }

  /* ---------------------------------------------------------------
     3. Apparition au scroll : [data-reveal], avec léger décalage
        sur les enfants directs d'un conteneur [data-stagger]
  ---------------------------------------------------------------- */
  var reveals = document.querySelectorAll("[data-reveal]");
  if (!("IntersectionObserver" in window) || reduce) {
    reveals.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add("is-in");
          io.unobserve(e.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* Filet de sécurité : si l'IntersectionObserver ne s'est pas déclenché,
     le contenu doit rester visible (jamais de texte invisible). */
  window.setTimeout(function () {
    document.querySelectorAll("[data-reveal]:not(.is-in)").forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight * 1.2) el.classList.add("is-in");
    });
  }, 2500);

  /* ---------------------------------------------------------------
     4. Compteur des chiffres (expériences)
  ---------------------------------------------------------------- */
  var counters = document.querySelectorAll("[data-count]");
  if (counters.length && !reduce && "IntersectionObserver" in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target; co.unobserve(el);
        var target = parseFloat(el.getAttribute("data-count"));
        var prefix = el.getAttribute("data-prefix") || "";
        var t0 = null, dur = 900;
        var step = function (t) {
          if (!t0) t0 = t;
          var k = Math.min(1, (t - t0) / dur);
          var eased = 1 - Math.pow(1 - k, 3);
          el.textContent = prefix + Math.round(target * eased);
          if (k < 1) requestAnimationFrame(step);
          else el.textContent = prefix + target;
        };
        requestAnimationFrame(step);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  }

  /* ---------------------------------------------------------------
     5. Cartes : léger suivi de la souris (transform seulement)
  ---------------------------------------------------------------- */
  if (hoverOK && !reduce) {
    document.querySelectorAll("[data-tilt]").forEach(function (el) {
      var raf = null, tx = 0, ty = 0;
      var apply = function () {
        raf = null;
        el.style.transform = "perspective(900px) rotateX(" + ty.toFixed(2) + "deg) rotateY(" + tx.toFixed(2) + "deg)";
      };
      el.addEventListener("pointermove", function (ev) {
        var r = el.getBoundingClientRect();
        tx = ((ev.clientX - r.left) / r.width - 0.5) * 4;
        ty = ((ev.clientY - r.top) / r.height - 0.5) * -4;
        if (!raf) raf = requestAnimationFrame(apply);
      });
      el.addEventListener("pointerleave", function () {
        el.style.transform = "";
      });
    });
  }

  /* ---------------------------------------------------------------
     6. Année du pied de page
  ---------------------------------------------------------------- */
  var y = document.querySelector("[data-year]");
  if (y) y.textContent = new Date().getFullYear();
})();

/* ---------------------------------------------------------------
   7. Filtres des projets (accueil)
--------------------------------------------------------------- */
(function () {
  "use strict";
  var bar = document.querySelector(".filters");
  if (!bar) return;
  var cards = Array.prototype.slice.call(document.querySelectorAll(".projects .proj"));
  bar.addEventListener("click", function (ev) {
    var btn = ev.target.closest("button");
    if (!btn) return;
    var f = btn.getAttribute("data-filter");
    bar.querySelectorAll("button").forEach(function (b) {
      b.setAttribute("aria-pressed", b === btn ? "true" : "false");
    });
    cards.forEach(function (c) {
      var ok = f === "all" || (c.getAttribute("data-tags") || "").split(" ").indexOf(f) > -1;
      c.classList.toggle("is-hidden", !ok);
    });
  });
})();

/* ---------------------------------------------------------------
   8. Marquer le corps prêt (retire la barre de chargement)
--------------------------------------------------------------- */
document.addEventListener("DOMContentLoaded", function () {
  document.documentElement.classList.add("keys-ready");
});


/* Portrait calé sur la hauteur exacte des deux lignes du titre */
(function () {
  var title = document.querySelector(".hero-about .hero-title");
  var frame = document.querySelector(".hero-about .portrait-frame");
  if (!title || !frame) return;
  var fit = function () {
    /* le portrait est maintenant dans la grille : on neutralise le calage */
    frame.style.height = ""; frame.style.width = ""; frame.style.top = "";
    var cp = document.querySelector(".hero-about-wrap .hero-copy-side");
    if (cp) cp.style.paddingLeft = "";
    return;
    var r = title.getBoundingClientRect();
    // photo EXACTEMENT de la hauteur des deux lignes du titre
    var hh = Math.round(r.height);
    var ww = Math.max(Math.round(hh * 1.12), 250);
    frame.style.height = hh + "px";
    frame.style.width = ww + "px";
    // le cadre est positionné en absolu : on le cale sur le haut du titre
    var box = frame.offsetParent.getBoundingClientRect();
    frame.style.top = Math.round(r.top - box.top) + "px";
    // la colonne de texte s'écarte d'autant
    var copy = document.querySelector(".hero-about-wrap .hero-copy-side");
    if (copy) copy.style.paddingLeft = (ww + 34) + "px";
  };
  fit();
  window.addEventListener("resize", fit);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  window.setTimeout(fit, 600);
})();
