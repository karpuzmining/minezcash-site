(function () {
  var nav = document.querySelector("nav.main");
  var btn = nav ? nav.querySelector(".burger") : null;
  var links = nav ? nav.querySelector(".nav-links") : null;
  if (!nav || !btn || !links) return;

  function setOpen(open) {
    nav.classList.toggle("is-open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.setAttribute("aria-label", open ? "Close menu" : "Menu");
    btn.textContent = open ? "✕" : "☰";
  }

  btn.addEventListener("click", function () {
    setOpen(!nav.classList.contains("is-open"));
  });

  links.addEventListener("click", function (e) {
    if (e.target.closest("a")) setOpen(false);
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") setOpen(false);
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth > 1000) setOpen(false);
  });
})();
