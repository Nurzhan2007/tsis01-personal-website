/*
 * main.js — behaviour shared by all pages:
 *   1. Language engine (detect, apply, remember)  — FR-07, FR-08
 *   2. Navigation (current page, mobile menu)    — FR-11
 *   3. Contact form validation + mailto          — FR-09, FR-10
 *   4. Reveal-on-scroll animation (respects reduced motion)
 * No external libraries. User input is never inserted as HTML.
 */
(function () {
  "use strict";

  var SUPPORTED = ["kk", "ru", "en"];
  var DEFAULT_LANG = "en";
  var STORAGE_KEY = "lang";
  var OWNER_EMAIL = "kazygulovnurzhan@gmail.com";
  var currentLang = DEFAULT_LANG;

  /* ---------- 1. Language engine ---------- */

  function safeGet(key) {
    try { return window.localStorage.getItem(key); } catch (e) { return null; }
  }
  function safeSet(key, value) {
    try { window.localStorage.setItem(key, value); } catch (e) { /* storage blocked: ignore */ }
  }

  function detectLang() {
    var fromUrl = new URLSearchParams(window.location.search).get("lang");
    if (fromUrl && SUPPORTED.indexOf(fromUrl) !== -1) return fromUrl;
    var saved = safeGet(STORAGE_KEY);
    if (saved && SUPPORTED.indexOf(saved) !== -1) return saved;
    var browser = (navigator.language || "").slice(0, 2).toLowerCase();
    if (browser === "kz") browser = "kk";
    if (SUPPORTED.indexOf(browser) !== -1) return browser;
    return DEFAULT_LANG;
  }

  // Translate a key; fall back to English, then to the key itself (visible in tests).
  function t(key) {
    var dict = I18N[currentLang] || I18N[DEFAULT_LANG];
    if (Object.prototype.hasOwnProperty.call(dict, key)) return dict[key];
    if (Object.prototype.hasOwnProperty.call(I18N[DEFAULT_LANG], key)) return I18N[DEFAULT_LANG][key];
    return key;
  }

  function applyLang(lang) {
    if (SUPPORTED.indexOf(lang) === -1) lang = DEFAULT_LANG;
    currentLang = lang;
    document.documentElement.lang = lang;

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      el.textContent = t(el.getAttribute("data-i18n"));
    });

    // data-i18n-attr="alt:home.photoAlt;aria-label:nav.menu"
    document.querySelectorAll("[data-i18n-attr]").forEach(function (el) {
      el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
        var parts = pair.split(":");
        if (parts.length === 2) el.setAttribute(parts[0].trim(), t(parts[1].trim()));
      });
    });

    var page = document.body.getAttribute("data-page");
    if (page) {
      document.title = t("meta." + page + ".title");
      var meta = document.querySelector('meta[name="description"]');
      if (meta) meta.setAttribute("content", t("meta." + page + ".desc"));
    }

    document.querySelectorAll(".lang-switch button").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-lang") === lang ? "true" : "false");
    });

    // Re-translate visible form errors after a language change.
    document.querySelectorAll(".field-error[data-err]").forEach(function (el) {
      el.textContent = t(el.getAttribute("data-err"));
    });

    safeSet(STORAGE_KEY, lang);
    updateInternalLinks(lang);
  }

  // Keep ?lang= on internal links so the language survives page changes
  // even when localStorage is blocked (review C1).
  function updateInternalLinks(lang) {
    document.querySelectorAll('a[href$=".html"], a[href*=".html#"], a[href*=".html?"]').forEach(function (a) {
      var href = a.getAttribute("href");
      if (/^(https?:|mailto:)/.test(href)) return;
      var hash = "";
      var i = href.indexOf("#");
      if (i !== -1) { hash = href.slice(i); href = href.slice(0, i); }
      href = href.split("?")[0] + "?lang=" + lang + hash;
      a.setAttribute("href", href);
    });
  }

  function initLangSwitch() {
    document.querySelectorAll(".lang-switch button").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var lang = btn.getAttribute("data-lang");
        applyLang(lang);
        // Keep the URL shareable and in sync without reloading.
        var url = new URL(window.location.href);
        url.searchParams.set("lang", lang);
        window.history.replaceState(null, "", url);
      });
    });
  }

  /* ---------- 2. Navigation ---------- */

  function initNav() {
    var page = document.body.getAttribute("data-page");
    document.querySelectorAll(".nav-links a").forEach(function (a) {
      if (a.getAttribute("data-nav") === page) a.setAttribute("aria-current", "page");
    });

    var toggle = document.querySelector(".menu-toggle");
    var links = document.getElementById("nav-links");
    if (!toggle || !links) return;

    function close() {
      toggle.setAttribute("aria-expanded", "false");
      links.classList.remove("open");
    }
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", open ? "false" : "true");
      links.classList.toggle("open", !open);
    });
    document.addEventListener("keydown", function (e) {
      // Return focus to the button so keyboard users are not lost (review A3).
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        close();
        toggle.focus();
      }
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth >= 768) close();
    });
  }

  /* ---------- 3. Contact form ---------- */

  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function setError(input, key) {
    var box = document.getElementById(input.id + "-error");
    if (key) {
      input.setAttribute("aria-invalid", "true");
      box.setAttribute("data-err", key);
      box.textContent = t(key);
    } else {
      input.removeAttribute("aria-invalid");
      box.removeAttribute("data-err");
      box.textContent = "";
    }
  }

  function initForm() {
    var form = document.getElementById("contact-form");
    if (!form) return;
    var name = form.elements["name"];
    var email = form.elements["email"];
    var message = form.elements["message"];
    var status = document.getElementById("form-status");

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      status.textContent = "";
      status.removeAttribute("data-i18n");

      var n = name.value.trim();
      var m = email.value.trim();
      var msg = message.value.trim();
      var firstBad = null;

      if (n.length < 2 || n.length > 60) { setError(name, "contact.err.name"); firstBad = firstBad || name; }
      else setError(name, null);

      if (!EMAIL_RE.test(m) || m.length > 254) { setError(email, "contact.err.email"); firstBad = firstBad || email; }
      else setError(email, null);

      if (msg.length < 10 || msg.length > 1000) { setError(message, "contact.err.message"); firstBad = firstBad || message; }
      else setError(message, null);

      if (firstBad) { firstBad.focus(); return; }

      // encodeURIComponent prevents header injection into the mailto link.
      var body = msg + "\n\n— " + n + " <" + m + ">";
      var href = "mailto:" + OWNER_EMAIL +
        "?subject=" + encodeURIComponent(t("contact.mailSubject")) +
        "&body=" + encodeURIComponent(body);

      status.setAttribute("data-i18n", "contact.ok");
      status.textContent = t("contact.ok");
      // Event lets automated tests read the generated link (tools/form_test.py).
      document.dispatchEvent(new CustomEvent("contact:mailto", { detail: href }));
      window.location.href = href;
    });
  }

  /* ---------- 4. Reveal animation ---------- */

  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("visible"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  }

  /* ---------- start ---------- */

  document.documentElement.classList.add("js");
  document.addEventListener("DOMContentLoaded", function () {
    var year = document.getElementById("year");
    if (year) year.textContent = String(new Date().getFullYear());
    applyLang(detectLang());
    initLangSwitch();
    initNav();
    initForm();
    initReveal();
  });
})();
