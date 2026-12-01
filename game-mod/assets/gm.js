/* Yomi-Game Mod Launcher website – bilingual switch, GitHub Releases loader, Extensions catalog loader */
(function () {
  var LANG_KEY = 'gm_landing_lang';
  var REPO_API = 'https://api.github.com/repos/YomiHub-Project/Yomi-Game-Mode/releases/latest';
  var REPO_URL = 'https://github.com/YomiHub-Project/Yomi-Game-Mode';
  var EXT_CATALOG_URL = 'https://yomihub-project.github.io/Yomi-Website/game-mod/extensions.json';
  var html = document.documentElement;

  function readStorage(k) {
    try {
      return window.localStorage.getItem(k);
    } catch (_) {
      return null;
    }
  }

  function writeStorage(k, v) {
    try {
      window.localStorage.setItem(k, v);
    } catch (_) {}
  }

  function syncMeta(lang) {
    var tAttr = lang === 'en' ? 'data-title-en' : 'data-title-vi';
    var dAttr = lang === 'en' ? 'data-desc-en' : 'data-desc-vi';
    var nextTitle = html.getAttribute(tAttr);
    if (nextTitle) document.title = nextTitle;
    var nextDesc = html.getAttribute(dAttr);
    if (nextDesc) {
      var meta = document.querySelector('meta[name="description"]');
      if (meta) meta.setAttribute('content', nextDesc);
    }
  }

  function setLang(l) {
    var norm = l === 'en' ? 'en' : 'vi';
    html.setAttribute('lang', norm);
    writeStorage(LANG_KEY, norm);
    syncMeta(norm);
  }

  // Apply initial language immediately before paint
  (function initLang() {
    var q = '';
    try {
      q = (window.location.search.match(/[?&]lang=(vi|en)\b/i) || [])[1] || '';
      q = q.toLowerCase();
    } catch (_) {}
    var saved = q || readStorage(LANG_KEY);
    if (saved === 'vi' || saved === 'en') {
      html.setAttribute('lang', saved);
      if (q) writeStorage(LANG_KEY, q);
    } else {
      html.setAttribute('lang', 'vi');
    }
  })();

  window.toggleLanguage = function () {
    setLang((html.getAttribute('lang') || 'vi') === 'vi' ? 'en' : 'vi');
  };

  function formatBytes(bytes) {
    if (typeof bytes !== 'number' || !isFinite(bytes) || bytes <= 0) return '';
    if (bytes >= 1024 * 1024) return (bytes / (1024 * 1024)).toFixed(2) + ' MB';
    if (bytes >= 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return bytes + ' B';
  }

  function initHeaderAndScroll() {
    var hd = document.querySelector('header');
    var bt = document.querySelector('.nav-toggle');
    if (hd && bt) {
      bt.addEventListener('click', function () {
        var open = hd.classList.toggle('open');
        bt.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    }

    var topBtn = document.querySelector('.to-top');
    if (topBtn) {
      window.addEventListener('scroll', function () {
        topBtn.classList.toggle('show', window.scrollY > 520);
      }, { passive: true });
      topBtn.addEventListener('click', function () {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      });
    }
  }

  function initCopyButtons() {
    var buttons = document.querySelectorAll('.btn-copy[data-copy-text]');
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var text = btn.getAttribute('data-copy-text') || '';
        if (!text) return;

        function markCopied() {
          btn.classList.add('copied');
          var vi = btn.querySelector('.vi-only');
          var en = btn.querySelector('.en-only');
          var origVi = vi ? vi.textContent : '';
          var origEn = en ? en.textContent : '';
          if (vi) vi.textContent = 'Đã chép!';
          if (en) en.textContent = 'Copied!';
          setTimeout(function () {
            btn.classList.remove('copied');
            if (vi) vi.textContent = origVi;
            if (en) en.textContent = origEn;
          }, 1600);
        }

        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(markCopied).catch(function () {
            fallbackCopy(text, markCopied);
          });
        } else {
          fallbackCopy(text, markCopied);
        }
      });
    });

    function fallbackCopy(text, done) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand('copy');
        done();
      } catch (_) {}
      document.body.removeChild(ta);
    }
  }

  function initReleaseLoader() {
    var root = document.getElementById('gm-download-root');
    if (!root) return;

    var statusEl = document.getElementById('gm-rel-status');
    var cards = Array.prototype.slice.call(root.querySelectorAll('a.dl-card[data-asset-match]'));

    fetch(REPO_API, { headers: { Accept: 'application/vnd.github+json' } })
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(function (rel) {
        if (!rel || !rel.tag_name || !Array.isArray(rel.assets)) {
          throw new Error('Invalid release payload');
        }
        var tag = rel.tag_name;
        var ver = tag.replace(/^v/i, '');
        var updatedCount = 0;

        cards.forEach(function (card) {
          var suffix = (card.getAttribute('data-asset-match') || '').toLowerCase();
          var exact = (card.getAttribute('data-asset-exact') || '').toLowerCase();
          var matched = null;

          for (var i = 0; i < rel.assets.length; i++) {
            var a = rel.assets[i];
            if (!a || !a.name) continue;
            var nameLower = a.name.toLowerCase();
            if (exact && nameLower === exact) {
              matched = a;
              break;
            }
            if (suffix && nameLower.indexOf(suffix) !== -1) {
              matched = a;
              break;
            }
          }

          if (matched && matched.browser_download_url) {
            card.hidden = false;
            card.setAttribute('href', matched.browser_download_url);
            card.setAttribute('title', matched.name);
            var codeEl = card.querySelector('.dl-filename');
            if (codeEl) codeEl.textContent = matched.name;
            var sizeEl = card.querySelector('.dl-size');
            if (sizeEl) {
              var formatted = formatBytes(matched.size);
              if (formatted) sizeEl.textContent = ' · ' + formatted;
            }
            updatedCount++;
          } else {
            card.hidden = true;
          }
        });

        document.querySelectorAll('[data-rel-ver]').forEach(function (el) {
          el.textContent = ver;
        });
        document.querySelectorAll('[data-rel-tag]').forEach(function (el) {
          el.textContent = tag;
        });

        if (statusEl) {
          var dateStr = rel.published_at ? rel.published_at.slice(0, 10) : '';
          statusEl.textContent = '';
          var spanVi = document.createElement('span');
          spanVi.className = 'vi-only';
          spanVi.textContent = 'Đang hiển thị bản phát hành mới nhất từ GitHub: ' + tag +
            (dateStr ? ' (' + dateStr + ')' : '') +
            ' · Đã đồng bộ ' + updatedCount + ' tệp.';
          var spanEn = document.createElement('span');
          spanEn.className = 'en-only';
          spanEn.textContent = 'Showing latest GitHub Release: ' + tag +
            (dateStr ? ' (' + dateStr + ')' : '') +
            ' · Synced ' + updatedCount + ' assets.';
          var link = document.createElement('a');
          link.href = rel.html_url || (REPO_URL + '/releases/tag/' + encodeURIComponent(tag));
          link.textContent = 'GitHub Releases ↗';
          statusEl.appendChild(spanVi);
          statusEl.appendChild(spanEn);
          statusEl.appendChild(link);
        }
      })
      .catch(function () {
        if (statusEl) {
          statusEl.textContent = '';
          var spanVi = document.createElement('span');
          spanVi.className = 'vi-only';
          spanVi.textContent = 'Không lấy được API GitHub lúc này — đang dùng liên kết dự phòng cố định v0.0.8; MSI và Android chưa được xác minh.';
          var spanEn = document.createElement('span');
          spanEn.className = 'en-only';
          spanEn.textContent = 'Could not reach GitHub API right now — showing static v0.0.8 fallback links; MSI and Android availability is unverified.';
          var link = document.createElement('a');
          link.href = REPO_URL + '/releases';
          link.textContent = 'GitHub Releases ↗';
          statusEl.appendChild(spanVi);
          statusEl.appendChild(spanEn);
          statusEl.appendChild(link);
        }
      });
  }

  function makeInitials(name, id) {
    var words = (name || id || '?').trim().split(/\s+/);
    if (words.length >= 2) return (words[0][0] + words[1][0]).toUpperCase();
    return (id || name || '?').slice(0, 3).toUpperCase();
  }

  function initExtensionsCatalog() {
    var grid = document.getElementById('gm-ext-grid');
    if (!grid) return;

    var metaEl = document.getElementById('gm-ext-meta');
    var fallbackEl = document.getElementById('gm-ext-fallback');

    fetch('./extensions.json', { cache: 'no-cache' })
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(function (data) {
        var list = data && Array.isArray(data.extensions) ? data.extensions : [];
        if (list.length === 0) throw new Error('Empty catalog');

        if (fallbackEl) fallbackEl.style.display = 'none';
        grid.textContent = '';

        if (metaEl) {
          metaEl.textContent = '';
          var mVi = document.createElement('span');
          mVi.className = 'vi-only';
          mVi.textContent = 'Đã nạp từ extensions.json: ' + list.length + ' extension chính thức' +
            (data.updated ? ' · Cập nhật: ' + data.updated : '');
          var mEn = document.createElement('span');
          mEn.className = 'en-only';
          mEn.textContent = 'Loaded from extensions.json: ' + list.length + ' official extensions' +
            (data.updated ? ' · Updated: ' + data.updated : '');
          metaEl.appendChild(mVi);
          metaEl.appendChild(mEn);
        }

        list.forEach(function (ext) {
          var card = document.createElement('div');
          card.className = 'ext-card';

          var head = document.createElement('div');
          head.className = 'ext-head';

          var iconPath = ext.icon ? String(ext.icon) : ('icons/' + (ext.id || 'ext') + '.png');
          var nameVi = (ext.name && ext.name.vi) || ext.id || 'Extension';
          var nameEn = (ext.name && ext.name.en) || nameVi;

          var img = document.createElement('img');
          img.className = 'ext-icon';
          img.width = 38;
          img.height = 38;
          img.alt = nameEn;
          img.src = iconPath;
          img.addEventListener('error', function () {
            var badge = document.createElement('span');
            badge.className = 'ext-badge-fallback';
            badge.textContent = makeInitials(nameEn, ext.id);
            if (img.parentNode) img.parentNode.replaceChild(badge, img);
          });
          head.appendChild(img);

          var titleWrap = document.createElement('div');
          var nameEl = document.createElement('div');
          nameEl.className = 'ext-name';
          var sVi = document.createElement('span');
          sVi.className = 'vi-only';
          sVi.textContent = nameVi;
          var sEn = document.createElement('span');
          sEn.className = 'en-only';
          sEn.textContent = nameEn;
          nameEl.appendChild(sVi);
          nameEl.appendChild(sEn);
          titleWrap.appendChild(nameEl);

          var verEl = document.createElement('div');
          verEl.className = 'ext-ver';
          verEl.textContent = 'ID: ' + (ext.id || '—') + (ext.version ? ' · v' + ext.version : '');
          titleWrap.appendChild(verEl);

          head.appendChild(titleWrap);
          card.appendChild(head);

          var badges = document.createElement('div');
          badges.className = 'ext-badges';

          if (ext.modType) {
            var tTag = document.createElement('span');
            tTag.className = 'ext-tag';
            tTag.textContent = String(ext.modType).toUpperCase();
            badges.appendChild(tTag);
          }

          if (ext.nsfw) {
            var nsfwTag = document.createElement('span');
            nsfwTag.className = 'ext-tag ext-tag-nsfw';
            nsfwTag.textContent = '18+ NSFW';
            badges.appendChild(nsfwTag);
          }

          if (ext.singlePlayerOnly || ext.contentNote) {
            var warnTag = document.createElement('span');
            warnTag.className = 'ext-tag ext-tag-warn';
            var wVi = document.createElement('span');
            wVi.className = 'vi-only';
            wVi.textContent = 'Lưu ý';
            var wEn = document.createElement('span');
            wEn.className = 'en-only';
            wEn.textContent = 'Notice';
            warnTag.appendChild(wVi);
            warnTag.appendChild(wEn);
            badges.appendChild(warnTag);
          }

          if (badges.childNodes.length > 0) {
            card.appendChild(badges);
          }

          if (ext.contentNote) {
            var noteEl = document.createElement('div');
            noteEl.className = 'ext-note';
            if (typeof ext.contentNote === 'object') {
              var nVi = document.createElement('span');
              nVi.className = 'vi-only';
              nVi.textContent = ext.contentNote.vi || ext.contentNote.en || '';
              var nEn = document.createElement('span');
              nEn.className = 'en-only';
              nEn.textContent = ext.contentNote.en || ext.contentNote.vi || '';
              noteEl.appendChild(nVi);
              noteEl.appendChild(nEn);
            } else {
              noteEl.textContent = String(ext.contentNote);
            }
            card.appendChild(noteEl);
          }

          if (ext.repo) {
            var repoLink = document.createElement('a');
            repoLink.className = 'ext-repo';
            repoLink.href = 'https://github.com/' + ext.repo;
            repoLink.textContent = ext.repo + ' ↗';
            card.appendChild(repoLink);
          }

          grid.appendChild(card);
        });
      })
      .catch(function () {
        if (metaEl) {
          metaEl.textContent = '';
          var eVi = document.createElement('span');
          eVi.className = 'vi-only';
          eVi.textContent = 'Chưa đọc được ./extensions.json (thường gặp khi mở trực tiếp qua file:// hoặc tệp chưa được xuất bản). Hãy dùng đường dẫn kho: ' + EXT_CATALOG_URL;
          var eEn = document.createElement('span');
          eEn.className = 'en-only';
          eEn.textContent = 'Could not load ./extensions.json (common when opening locally via file:// or before the catalog is published). Use the repo URL: ' + EXT_CATALOG_URL;
          metaEl.appendChild(eVi);
          metaEl.appendChild(eEn);
        }
        if (fallbackEl) fallbackEl.style.display = 'block';
      });
  }

  document.addEventListener('DOMContentLoaded', function () {
    syncMeta((html.getAttribute('lang') || 'vi') === 'en' ? 'en' : 'vi');
    initHeaderAndScroll();
    initCopyButtons();
    initReleaseLoader();
    initExtensionsCatalog();
  });
})();
