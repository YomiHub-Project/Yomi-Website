/*
 * Yomi-Project website – shared shell script (all pages).
 * - Ngôn ngữ: trang song ngữ (nút VI/EN đổi ngay trong trang) và trang 2 tệp (VI/EN là liên kết).
 *   Lựa chọn lưu ở localStorage['yomi-lang']; hỗ trợ ?lang=vi|en.
 * - Giao diện sáng/tối (localStorage['yomi-theme'], mặc định theo hệ điều hành).
 * - Menu thu gọn trên điện thoại, nút lên đầu trang, giữ #anchor khi đổi ngôn ngữ.
 * Trang vẫn đọc và chuyển trang được đầy đủ khi tắt JavaScript.
 */
(function () {
  var html = document.documentElement;
  var LANG_KEY = 'yomi-lang';
  var THEME_KEY = 'yomi-theme';
  var OLD_KEYS = ['yomi-project-lang', 'gm_landing_lang', 'aa_landing_lang', 'yh-lang'];

  function read(k) { try { return localStorage.getItem(k); } catch (_) { return null; } }
  function write(k, v) { try { localStorage.setItem(k, v); } catch (_) {} }

  // ---- Theme (chạy ngay trong <head> để không nháy màu) ----
  var theme = read(THEME_KEY);
  if (theme === 'dark' || theme === 'light') html.setAttribute('data-theme', theme);

  // ---- Language ----
  // <meta name="yomi-mode" content="pair|bi">: trang 2 tệp (VI/EN riêng) hay song ngữ trong cùng tệp.
  function queryLang() {
    var m = (location.search || '').match(/[?&]lang=(vi|en)\b/i);
    return m ? m[1].toLowerCase() : null;
  }
  function storedLang() {
    var v = read(LANG_KEY);
    if (v === 'vi' || v === 'en') return v;
    for (var i = 0; i < OLD_KEYS.length; i++) {
      v = read(OLD_KEYS[i]);
      if (v === 'vi' || v === 'en') return v;
    }
    return null;
  }
  var modeMeta = document.querySelector('meta[name="yomi-mode"]');
  var isPair = !!modeMeta && modeMeta.getAttribute('content') === 'pair';
  var pageLang = (html.getAttribute('lang') || 'vi').slice(0, 2).toLowerCase();

  function syncMeta(lang) {
    var t = html.getAttribute(lang === 'en' ? 'data-title-en' : 'data-title-vi');
    if (t) document.title = t;
    var d = html.getAttribute(lang === 'en' ? 'data-desc-en' : 'data-desc-vi');
    var meta = document.querySelector('meta[name="description"]');
    if (d && meta) meta.setAttribute('content', d);
  }
  function syncLinks(lang) {
    var links = document.querySelectorAll('a[data-href-vi][data-href-en]');
    for (var i = 0; i < links.length; i++) {
      links[i].setAttribute('href', links[i].getAttribute(lang === 'en' ? 'data-href-en' : 'data-href-vi'));
    }
    var btns = document.querySelectorAll('.lang-opt[data-switch-lang]');
    for (var j = 0; j < btns.length; j++) {
      var on = btns[j].getAttribute('data-switch-lang') === lang;
      btns[j].classList.toggle('active', on);
      btns[j].setAttribute('aria-pressed', on ? 'true' : 'false');
    }
  }
  function setLang(lang, persist) {
    lang = lang === 'en' ? 'en' : 'vi';
    html.setAttribute('lang', lang);
    if (persist) write(LANG_KEY, lang);
    syncMeta(lang);
    syncLinks(lang);
    try { document.dispatchEvent(new CustomEvent('yomi:lang', { detail: lang })); } catch (_) {}
  }

  var q = queryLang();
  if (isPair) {
    // Trang 2 tệp: ngôn ngữ do tệp quyết định; ghi nhớ để các trang song ngữ dùng theo.
    if (!q) write(LANG_KEY, pageLang);
  } else {
    var initial = q || storedLang() || pageLang || 'vi';
    if (q) write(LANG_KEY, q);
    html.setAttribute('lang', initial === 'en' ? 'en' : 'vi');
  }

  // API cũ cho các nút onclick="toggleLanguage()" trong nội dung
  window.toggleLanguage = function () { setLang(html.getAttribute('lang') === 'en' ? 'vi' : 'en', true); };
  window.setYomiLang = function (l) { setLang(l, true); };

  document.addEventListener('DOMContentLoaded', function () {
    var cur = (html.getAttribute('lang') || 'vi').slice(0, 2);
    syncMeta(cur);
    syncLinks(cur);

    // Nút VI/EN của trang song ngữ
    Array.prototype.forEach.call(document.querySelectorAll('.lang-opt[data-switch-lang]'), function (b) {
      b.addEventListener('click', function () {
        setLang(b.getAttribute('data-switch-lang'), true);
        if (history.replaceState && /[?&]lang=/.test(location.search)) {
          try { var u = new URL(location.href); u.searchParams.delete('lang'); history.replaceState(null, '', u.pathname + u.search + u.hash); } catch (_) {}
        }
      });
    });
    // Liên kết VI/EN của trang 2 tệp: ghi nhớ lựa chọn + giữ #anchor
    Array.prototype.forEach.call(document.querySelectorAll('a.lang-opt[hreflang]'), function (a) {
      a.addEventListener('click', function () {
        write(LANG_KEY, a.getAttribute('hreflang'));
        if (location.hash) a.setAttribute('href', a.getAttribute('href').split('#')[0] + location.hash);
      });
    });

    // Sáng / tối
    var tb = document.querySelector('.theme-toggle');
    if (tb) tb.addEventListener('click', function () {
      var dark = html.getAttribute('data-theme') === 'dark' ||
        (!html.getAttribute('data-theme') && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches);
      var next = dark ? 'light' : 'dark';
      html.setAttribute('data-theme', next);
      write(THEME_KEY, next);
    });

    // Menu điện thoại
    var hd = document.querySelector('.site-header');
    var mb = document.querySelector('.menu-toggle');
    if (hd && mb) {
      mb.addEventListener('click', function () {
        var open = hd.classList.toggle('nav-open');
        mb.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && hd.classList.contains('nav-open')) { hd.classList.remove('nav-open'); mb.setAttribute('aria-expanded', 'false'); mb.focus(); }
      });
    }
    // Cuộn thanh trang tới mục đang mở (điện thoại)
    var curTab = document.querySelector('.tabs [aria-current="page"]');
    if (curTab && curTab.scrollIntoView) {
      var tabs = curTab.parentNode;
      if (tabs.scrollWidth > tabs.clientWidth) tabs.scrollLeft = curTab.offsetLeft - 16;
    }

    // Lên đầu trang
    var top = document.querySelector('.to-top');
    if (top) {
      window.addEventListener('scroll', function () { top.classList.toggle('show', window.scrollY > 600); }, { passive: true });
      top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
    }
  });
})();
