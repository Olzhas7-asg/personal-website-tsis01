(function () {
  var SUP = ["kk", "ru", "en"];
  var CONTACT_EMAIL = "nurlanolzhas9@gmail.com"; /* public contact address chosen by the author */

  function pick() {
    var q = new URLSearchParams(location.search).get("lang");
    if (SUP.indexOf(q) > -1) return q;
    try { var s = localStorage.getItem("lang"); if (SUP.indexOf(s) > -1) return s; } catch (e) {}
    var n = (navigator.language || "en").slice(0, 2);
    return SUP.indexOf(n) > -1 ? n : "en";
  }
  function t(l, k) { return (I18N[l] && I18N[l][k]) || I18N.en[k] || k; }

  function apply(l) {
    document.documentElement.lang = l;
    document.querySelectorAll("[data-i18n]").forEach(function (e) { e.textContent = t(l, e.dataset.i18n); });
    document.querySelectorAll("[data-i18n-alt]").forEach(function (e) { e.alt = t(l, e.dataset.i18nAlt); });
    document.title = t(l, "meta." + document.body.dataset.page);
    document.querySelectorAll(".langs button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.lang === l)); });
    document.querySelector(".langs").setAttribute("aria-label", t(l, "langlabel"));
    try { localStorage.setItem("lang", l); } catch (e) {}
    var u = new URL(location.href); u.searchParams.set("lang", l); history.replaceState(null, "", u);
    window.CUR = l;
  }

  document.addEventListener("DOMContentLoaded", function () {
    var f = document.getElementById("cf");
    document.querySelectorAll(".langs button").forEach(function (b) {
      b.addEventListener("click", function () { apply(b.dataset.lang); if (f) f.dispatchEvent(new Event("relang")); });
    });
    /* keep the chosen language when navigating between pages */
    document.querySelectorAll("nav a, a.card, .brand").forEach(function (a) {
      a.addEventListener("click", function (e) { e.preventDefault(); location.href = a.getAttribute("href") + "?lang=" + window.CUR; });
    });
    apply(pick());
    if (!f) return;

    var rules = {
      n: { k: "ct.eName", ok: function (v) { return v.trim().length >= 2; } },
      e: { k: "ct.eEmail", ok: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); } },
      m: { k: "ct.eMsg", ok: function (v) { return v.trim().length >= 10; } }
    };
    function check(show) {
      var all = true;
      Object.keys(rules).forEach(function (r) {
        var i = document.getElementById(r), good = rules[r].ok(i.value);
        i.setAttribute("aria-invalid", String(!good));
        document.getElementById("err-" + r).textContent = (!good && show) ? t(window.CUR, rules[r].k) : "";
        if (!good) all = false;
      });
      return all;
    }
    f.addEventListener("relang", function () { if (f.dataset.tried) check(true); });
    f.addEventListener("submit", function (ev) {
      ev.preventDefault(); f.dataset.tried = "1";
      var out = document.getElementById("res");
      if (!check(true)) { out.textContent = ""; return; }
      out.textContent = t(window.CUR, "ct.ok");
      if (CONTACT_EMAIL) {
        location.href = "mailto:" + CONTACT_EMAIL + "?subject=" + encodeURIComponent(document.getElementById("n").value) + "&body=" + encodeURIComponent(document.getElementById("m").value);
      } else { out.textContent += " " + t(window.CUR, "ct.noaddr"); }
    });
  });
})();
