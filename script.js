// theme toggle (remembers the choice; falls back to the system setting)
(function () {
  var root = document.documentElement, key = "theme";
  try { var saved = localStorage.getItem(key); if (saved) root.setAttribute("data-theme", saved); } catch (e) {}
  var btn = document.querySelector(".theme-toggle");
  if (btn) btn.addEventListener("click", function () {
    var dark = root.getAttribute("data-theme") === "dark" ||
      (!root.getAttribute("data-theme") && window.matchMedia("(prefers-color-scheme: dark)").matches);
    var next = dark ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem(key, next); } catch (e) {}
  });
})();

// publication filter
(function () {
  var buttons = document.querySelectorAll(".filters button");
  var groups = document.querySelectorAll("[data-group]");
  buttons.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-filter");
      buttons.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      groups.forEach(function (g) { g.hidden = !(f === "all" || g.getAttribute("data-group") === f); });
    });
  });
})();

// entrance animation and current-section highlight in the header
(function () {
  var root = document.documentElement;
  if (!("IntersectionObserver" in window)) return;
  root.classList.add("js");
  var items = document.querySelectorAll(".reveal");
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
  }, { rootMargin: "0px 0px -8% 0px" });
  items.forEach(function (el) { io.observe(el); });

  var links = {};
  document.querySelectorAll('.nav a[href^="#"]').forEach(function (a) { links[a.getAttribute("href").slice(1)] = a; });
  var spy = new IntersectionObserver(function (es) {
    es.forEach(function (en) {
      if (!en.isIntersecting) return;
      Object.keys(links).forEach(function (k) { links[k].classList.toggle("active", k === en.target.id); });
    });
  }, { rootMargin: "-30% 0px -60% 0px" });
  Object.keys(links).forEach(function (k) { var s = document.getElementById(k); if (s) spy.observe(s); });
})();
