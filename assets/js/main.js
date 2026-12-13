/* iakimlabs — site scripts (no dependencies besides Bootstrap) */
(function () {
  'use strict';

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ── Header shadow on scroll ───────────────────────────── */
  var header = $('.site-header');
  var onScroll = function () { if (header) header.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ── Theme toggle ──────────────────────────────────────── */
  $$('[data-theme-toggle]').forEach(function (btn) {
    var syncTheme = function () {
      var dark = document.documentElement.getAttribute('data-bs-theme') === 'dark';
      btn.setAttribute('aria-pressed', String(dark));
    };
    syncTheme();
    btn.addEventListener('click', function () {
      var root = document.documentElement;
      var next = root.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-bs-theme', next);
      syncTheme();
      try { localStorage.setItem('theme', next); } catch (e) {}
    });
  });

  /* ── Language (Google Translate) ───────────────────────── */
  var PAGE_LANG = 'en';

  function getLang() {
    var m = document.cookie.match(/(?:^|;\s*)googtrans=\/[^/]*\/([^;]+)/);
    return m ? decodeURIComponent(m[1]) : PAGE_LANG;
  }

  function setCookie(value, maxAge) {
    var host = location.hostname;
    var parts = ['googtrans=' + value, 'path=/', 'max-age=' + maxAge, 'SameSite=Lax'];
    document.cookie = parts.join('; ');
    if (host.indexOf('.') > 0 && !/^\d+\.\d+\.\d+\.\d+$/.test(host)) {
      // Google Translate also reads the cookie on the parent domain
      var base = host.replace(/^www\./, '');
      document.cookie = parts.concat('domain=.' + base).join('; ');
    }
  }

  function setLang(code) {
    if (code === PAGE_LANG) {
      setCookie('', 0);
    } else {
      setCookie('/' + PAGE_LANG + '/' + code, 60 * 60 * 24 * 365);
    }
    location.reload();
  }

  var current = getLang();
  $$('[data-lang]').forEach(function (item) {
    var code = item.getAttribute('data-lang');
    if (code === current) item.classList.add('active');
    item.addEventListener('click', function () { if (code !== getLang()) setLang(code); });
  });
  $$('[data-lang-current]').forEach(function (el) {
    el.textContent = current.split('-')[0].toUpperCase();
  });

  // Load Google Translate only when another language is selected
  if (current !== PAGE_LANG) {
    window.googleTranslateElementInit = function () {
      /* global google */
      new google.translate.TranslateElement({ pageLanguage: PAGE_LANG, autoDisplay: false }, 'google_translate_element');
      // Fallback: drive the hidden selector if the cookie alone didn't trigger translation
      var tries = 0;
      var timer = setInterval(function () {
        var combo = $('.goog-te-combo');
        if (combo || ++tries > 40) {
          clearInterval(timer);
          if (combo && combo.value !== current) {
            combo.value = current;
            combo.dispatchEvent(new Event('change'));
          }
        }
      }, 150);
    };
    var s = document.createElement('script');
    s.src = 'https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit';
    s.async = true;
    document.body.appendChild(s);
    if (current === 'ar') document.documentElement.setAttribute('dir', 'rtl');
  }


  /* ── Studio direction carousel ────────────────────────── */
  $$('[data-studio-carousel]').forEach(function (box) {
    var slides = $$('[data-carousel-slide]', box);
    var dots = $$('[data-carousel-to]', box);
    var controls = $('[data-carousel-controls]', box);
    var rotation = $('[data-carousel-rotation]', box);
    var track = $('[data-carousel-slides]', box);
    if (slides.length < 2 || slides.length !== dots.length || !controls || !rotation || !track) return;
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
    var index = 0, timer = null, running = !reduce.matches;
    var hovered = false, touching = false, start = null;
    var interval = 6000;

    function clear() {
      if (timer !== null) window.clearTimeout(timer);
      timer = null;
    }
    function schedule() {
      clear();
      if (running && !hovered && !touching && !document.hidden) {
        timer = window.setTimeout(function () { show(index + 1); }, interval);
      }
    }
    function syncRotation() {
      rotation.textContent = running ? 'Pause' : 'Play';
      rotation.setAttribute('aria-label', running ? 'Pause automatic slides' : 'Start automatic slides');
      track.setAttribute('aria-live', running ? 'off' : 'polite');
    }
    function setRunning(value) {
      running = value;
      syncRotation();
      schedule();
    }
    function show(next) {
      index = (next + slides.length) % slides.length;
      slides.forEach(function (slide, i) { slide.hidden = i !== index; });
      dots.forEach(function (dot, i) { dot.setAttribute('aria-current', String(i === index)); });
      schedule();
    }
    function manual(next) {
      setRunning(false);
      show(next);
    }
    $('[data-carousel-prev]', box).addEventListener('click', function () { manual(index - 1); });
    $('[data-carousel-next]', box).addEventListener('click', function () { manual(index + 1); });
    dots.forEach(function (dot, i) {
      dot.addEventListener('click', function () { manual(i); });
    });
    /* Keep the requested button action even when focusin pauses rotation. */
    var rotationIntent = null;
    rotation.addEventListener('pointerdown', function () { rotationIntent = !running; });
    rotation.addEventListener('pointercancel', function () { rotationIntent = null; });
    rotation.addEventListener('click', function () {
      var next = rotationIntent === null ? !running : rotationIntent;
      rotationIntent = null;
      setRunning(next);
    });
    box.addEventListener('focusin', function (event) {
      if (!box.contains(event.relatedTarget)) setRunning(false);
    });
    box.addEventListener('mouseenter', function () { hovered = true; clear(); });
    box.addEventListener('mouseleave', function () { hovered = false; schedule(); });
    box.addEventListener('keydown', function (event) {
      if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
      event.preventDefault();
      var rtl = getComputedStyle(box).direction === 'rtl';
      manual(index + ((event.key === 'ArrowRight') !== rtl ? 1 : -1));
      dots[index].focus();
    });
    document.addEventListener('visibilitychange', schedule);
    function preferenceChanged(event) { if (event.matches) setRunning(false); }
    if (reduce.addEventListener) reduce.addEventListener('change', preferenceChanged);
    else if (reduce.addListener) reduce.addListener(preferenceChanged);
    $$('[data-carousel-art]', box).forEach(function (art) {
      art.addEventListener('touchstart', function (event) {
        start = event.touches.length === 1 ? { x: event.touches[0].clientX, y: event.touches[0].clientY } : null;
        touching = true;
        clear();
      }, { passive: true });
      art.addEventListener('touchend', function (event) {
        var first = start, last = event.changedTouches[0];
        start = null;
        touching = false;
        if (first && last && event.touches.length === 0) {
          var dx = last.clientX - first.x, dy = last.clientY - first.y;
          if (Math.abs(dx) >= 45 && Math.abs(dx) > Math.abs(dy) * 1.3) {
            var rtl = getComputedStyle(box).direction === 'rtl';
            manual(index + ((dx < 0) !== rtl ? 1 : -1));
            return;
          }
        }
        schedule();
      }, { passive: true });
      art.addEventListener('touchcancel', function () { start = null; touching = false; schedule(); }, { passive: true });
    });
    $$('[data-carousel-count]', box).forEach(function (el) { el.hidden = false; });
    controls.hidden = false;
    syncRotation();
    show(0);
  });

  /* ── Catalog filters & search ──────────────────────────── */
  var catalog = $('[data-catalog]');
  if (catalog) {
    var cards = $$('[data-app-grid] [data-app-card]');
    var empty = $('[data-empty]');
    var resultCount = $('[data-result-count]');
    var input = $('[data-search]', catalog);
    var filter = 'all';

    var apply = function () {
      var q = (input.value || '').trim().toLowerCase();
      var shown = 0;
      cards.forEach(function (c) {
        var has = function (attr, word) { return (' ' + (c.dataset[attr] || '') + ' ').indexOf(' ' + word + ' ') !== -1; };
        var okFilter = filter === 'all' || c.dataset.type === filter || has('platforms', filter) ||
          (filter === 'testing' && (has('status', 'closed-testing') || has('status', 'testflight') || has('status', 'beta')));
        var okSearch = !q || c.dataset.search.indexOf(q) !== -1;
        var show = okFilter && okSearch;
        c.hidden = !show;
        if (show) shown++;
      });
      if (empty) empty.classList.toggle('d-none', shown > 0);
      if (resultCount) resultCount.textContent = shown + (shown === 1 ? ' project' : ' projects');
    };

    $$('[data-filter]', catalog).forEach(function (btn) {
      btn.addEventListener('click', function () {
        $$('[data-filter]', catalog).forEach(function (b) { b.classList.remove('active'); b.setAttribute('aria-pressed', 'false'); });
        btn.classList.add('active');
        btn.setAttribute('aria-pressed', 'true');
        filter = btn.getAttribute('data-filter');
        apply();
      });
    });
    input.addEventListener('input', apply);
  }

  /* ── Screenshot carousel buttons ───────────────────────── */
  $$('[data-shots]').forEach(function (box) {
    var track = $('.shots__track', box);
    var step = function (dir) { track.scrollBy({ left: dir * track.clientWidth * 0.8, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); };
    var prev = $('[data-shots-prev]', box), next = $('[data-shots-next]', box);
    if (prev) prev.addEventListener('click', function () { step(-1); });
    if (next) next.addEventListener('click', function () { step(1); });
  });

  /* ── Contact form → opens the visitor's email app ──────── */
  function cleanSubject(value) { return String(value || '').replace(/[\r\n]+/g, ' ').trim(); }
  function draftUrl(address, topic, subject, message, name) {
    var line = '[' + cleanSubject(topic) + '] ' + (cleanSubject(subject) || cleanSubject(topic));
    var body = message + '\n\n— ' + name;
    return 'mailto:' + address + '?subject=' + encodeURIComponent(line) + '&body=' + encodeURIComponent(body);
  }
  var form = $('[data-mail-form]');
  if (form) {
    var fields = form.elements;
    var subjectField = fields.namedItem('subject'), topicField = fields.namedItem('topic');
    var subj = new URLSearchParams(location.search).get('subject');
    if (subj) {
      subjectField.value = cleanSubject(subj).slice(0, 180);
      if (/tester/i.test(subj)) topicField.value = 'Become a tester';
      else if (/support/i.test(subj)) topicField.value = 'App support';
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var uri = draftUrl(form.getAttribute('data-mail-to'), topicField.value, subjectField.value,
        fields.namedItem('message').value, fields.namedItem('name').value);
      var ready = $('[data-mail-ready]', form), draft = $('[data-mail-draft]', form);
      draft.setAttribute('href', uri);
      ready.hidden = false;
      location.href = uri;
    });
    $('[data-mail-submit]', form).disabled = false;
  }
})();
