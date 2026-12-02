#!/usr/bin/env python3
"""Xuất các trang GitHub Pages sang khối HTML tuỳ chỉnh cho WordPress.com (https://yomihubproject.wordpress.com).

WordPress.com gói Free không chạy JavaScript và không nạp tệp CSS riêng, nên script này:
  * đọc giao diện chung assets/yomi.css, tính sẵn biến màu (chế độ sáng) và color-mix(),
    rồi ghi thẳng vào thuộc tính style="…" của từng phần tử;
  * tách trang song ngữ thành 2 bản (vi / en); nút VI/EN thành liên kết sang trang WordPress kia;
  * đổi liên kết nội bộ sang đường dẫn WordPress (trang không có bản WordPress → link GitHub Pages);
  * bỏ phần chỉ chạy được bằng JS (nút sáng/tối, menu điện thoại, tìm kiếm, nút chép, SHA-256 chờ xác minh…);
  * bản WordPress của Tử Vi và Office không chứa liên kết tới YomiHub (giữ quy ước cũ);
  * Game Mod: Kho Extension (JS đọc extensions.json) được dựng sẵn thành thẻ tĩnh, bỏ dòng "đang kiểm tra bản mới".

Dùng (cần beautifulsoup4 + soupsieve):
    python3 tools/wp_export.py                 # xuất tất cả vào wp-export/
    python3 tools/wp_export.py hub aa          # chỉ một số phần: hub, aa, office, gm, yp
Sau đó dán nội dung từng tệp vào trang WordPress tương ứng (mẫu Blank) – sửa theo ID trang, không tạo trang mới.
"""
import os
import posixpath
import re
import sys

from bs4 import BeautifulSoup, Comment, NavigableString
import soupsieve as sv

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_site as B  # noqa: E402

ROOT = B.ROOT
BASE = B.SITE_URL
OUT = os.path.join(ROOT, 'wp-export')

# Đường dẫn trang trên WordPress (sửa ở đây nếu đổi slug)
WP = {
    'hub': {'vi': {'index': '/', 'download': '/tai-ve/', 'guide': '/huong-dan/', 'privacy': '/chinh-sach-quyen-rieng-tu/'},
            'en': {'index': '/en/', 'download': '/en-download/', 'guide': '/en-guide/', 'privacy': '/en-privacy/'}},
    'aa': {'vi': {'index': '/tu-vi-ung-dung/', 'download': '/tu-vi-ung-dung/tai-xuong/', 'guide': '/tu-vi-ung-dung/huong-dan/',
                  'privacy': '/tu-vi-ung-dung/chinh-sach-quyen-rieng-tu/'},
           'en': {'index': '/applied-astrology/', 'download': '/applied-astrology/download/', 'guide': '/applied-astrology/guide/',
                  'privacy': '/applied-astrology/privacy/'}},
    'office': {'vi': {'index': '/yomi-office/', 'download': '/yomi-office/tai-xuong/', 'guide': '/yomi-office/huong-dan/',
                      'privacy': '/yomi-office/chinh-sach-quyen-rieng-tu/'},
               'en': {'index': '/yomi-office-en/', 'download': '/yomi-office-en/download/', 'guide': '/yomi-office-en/guide/',
                      'privacy': '/yomi-office-en/privacy/'}},
    'yp': {'vi': {'about': '/yomi-project/', 'links': '/yomi-project/lien-ket/'},
           'en': {'about': '/yomi-project-en/', 'links': '/yomi-project-en/links/'}},
    'gm': {'vi': {'index': '/game-mod/', 'download': '/game-mod/tai-ve/', 'guide': '/game-mod/huong-dan/',
                  'privacy': '/game-mod/chinh-sach-quyen-rieng-tu/', 'credits': '/game-mod/tac-gia/'},
           'en': {'index': '/game-mod-en/', 'download': '/game-mod-en/download/', 'guide': '/game-mod-en/guide/',
                  'privacy': '/game-mod-en/privacy/', 'credits': '/game-mod-en/credits/'}},
}
# Bản WordPress không liên kết tới YomiHub
NO_HUB = {'aa', 'office'}


def out_name(pid, key, lang):
    if pid == 'hub':
        return (key if lang == 'vi' else 'en_' + key) + '.html'
    if pid == 'aa':
        return f'applied-astrology/{lang}_{key}.html'
    if pid == 'office':
        return f'yomi-office/{lang}_{key}.html'
    if pid == 'gm':
        return f'game-mod/{lang}_{key}.html'
    if pid == 'yp':
        return f'yomi-project/{"projects" if key == "about" else key}-{lang}.html'
    raise KeyError(pid)


# --------------------------------------------------------------------------------------------
# CSS
# --------------------------------------------------------------------------------------------
def css_blocks(s):
    i, out = 0, []
    while i < len(s):
        j = s.find('{', i)
        if j < 0:
            break
        sel = s[i:j].strip()
        depth, k = 1, j + 1
        while depth and k < len(s):
            if s[k] == '{':
                depth += 1
            elif s[k] == '}':
                depth -= 1
            k += 1
        out.append((sel, s[j + 1:k - 1]))
        i = k
    return out


def decls(body):
    parts, cur, d = [], '', 0
    for ch in body:
        if ch == '(':
            d += 1
        if ch == ')':
            d -= 1
        if ch == ';' and d == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    parts.append(cur)
    res = []
    for p in parts:
        if ':' in p:
            k, v = p.split(':', 1)
            k, v = k.strip().lower(), v.strip()
            if k and v:
                res.append((k, v))
    return res


def split_selectors(sel):
    out, cur, d = [], '', 0
    for ch in sel:
        if ch in '([':
            d += 1
        elif ch in ')]':
            d -= 1
        if ch == ',' and d == 0:
            out.append(cur.strip())
            cur = ''
        else:
            cur += ch
    out.append(cur.strip())
    return [s for s in out if s]


CSS_TEXT = re.sub(r'/\*.*?\*/', '', open(os.path.join(ROOT, 'assets/yomi.css'), encoding='utf-8').read(), flags=re.S)
ROOT_VARS, PRODUCT_VARS, RULES = {}, {}, []
for _sel, _body in css_blocks(CSS_TEXT):
    if _sel.startswith('@'):
        continue  # @font-face, @media (bản WordPress dùng bố cục máy tính + lưới tự co giãn)
    for _s in split_selectors(_sel):
        if _s == ':root':
            ROOT_VARS.update({k: v for k, v in decls(_body) if k.startswith('--')})
        elif re.fullmatch(r'\.p-(\w+)', _s):
            PRODUCT_VARS.setdefault(_s[3:], {}).update({k: v for k, v in decls(_body) if k.startswith('--')})
        elif 'data-theme' in _s or _s.startswith('html:not('):
            continue  # chế độ tối
        else:
            RULES.append((_s, [(k, v) for k, v in decls(_body) if not k.startswith('--')]))

SKIP_PROPS = {'transition', 'animation', '-webkit-font-smoothing', 'cursor', 'backdrop-filter', '-webkit-backdrop-filter',
              'scroll-behavior', 'will-change', 'scroll-margin-top', 'scroll-padding-top', 'isolation', 'color-scheme',
              'scrollbar-width', '-webkit-text-size-adjust', 'perspective', 'transform', 'filter', 'outline', 'outline-offset',
              'text-underline-offset', 'appearance', 'z-index'}
SKIP_SEL = re.compile(r'::?(hover|focus|active|visited|before|after|focus-visible|placeholder|marker|selection|target|focus-within|-webkit[\w-]*)\b')

NAMED = {'transparent': (0, 0, 0, 0.0), 'white': (255, 255, 255, 1.0), 'black': (0, 0, 0, 1.0)}


def parse_color(c):
    c = c.strip().lower()
    if c in NAMED:
        return NAMED[c]
    m = re.fullmatch(r'#([0-9a-f]{3}|[0-9a-f]{6})', c)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = ''.join(x * 2 for x in h)
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)
    m = re.fullmatch(r'rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)', c)
    if m:
        return (float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4) or 1))
    raise ValueError(c)


def fmt_color(rgba):
    r, g, b, a = rgba
    if a >= 0.999:
        return '#%02x%02x%02x' % (round(r), round(g), round(b))
    return 'rgba(%d, %d, %d, %.3g)' % (round(r), round(g), round(b), a)


def color_mix(m):
    a_str, pct, b_str = m.group(1), float(m.group(2)) / 100, m.group(3)
    a, b = parse_color(a_str), parse_color(b_str)
    alpha = a[3] * pct + b[3] * (1 - pct)
    if alpha <= 0:
        return 'transparent'
    ch = [(a[i] * a[3] * pct + b[i] * b[3] * (1 - pct)) / alpha for i in range(3)]
    return fmt_color((ch[0], ch[1], ch[2], alpha))


COLOR_RE = r'(#[0-9a-fA-F]{3,6}|rgba?\([^()]*\)|transparent|white|black)'


def resolve(v, varmap, depth=0):
    def rep(m):
        name, fb = m.group(1).strip(), (m.group(2) or '').strip()
        return resolve(varmap.get(name, fb), varmap, depth + 1) if depth < 8 else fb
    v = re.sub(r'var\(\s*(--[\w-]+)\s*(?:,\s*([^()]*))?\)', rep, v)
    for _ in range(3):
        v = re.sub(r'color-mix\(\s*in srgb\s*,\s*' + COLOR_RE + r'\s+([\d.]+)%\s*,\s*' + COLOR_RE + r'\s*\)', color_mix, v)
    return v


def spec(s):
    ids = s.count('#')
    cls = len(re.findall(r'\.[\w-]+|\[[^\]]+\]', s)) + len(re.findall(r'(?<!:):(?!:)[\w-]+', s))
    types = len(re.findall(r'(?:^|[\s>+~(])([a-z][a-z0-9]*)', re.sub(r'::?[\w-]+', ' ', s)))
    return (ids, cls, types)


INHERIT = ['color', 'font-family', 'line-height', 'font-weight', 'letter-spacing', 'text-align', 'font-style', 'font-size']
INH_TAGS = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'a', 'p', 'li', 'ul', 'ol', 'dl', 'dt', 'dd', 'code', 'small', 'strong', 'b', 'em',
            'summary', 'details', 'blockquote', 'span', 'table', 'th', 'td', 'hr', 'div', 'section', 'article', 'nav', 'aside'}
# Bố cục cần đổi vì WordPress không có @media
EXTRA = {
    'site-header': 'position:relative',
    'eco-inner': 'flex-wrap:wrap;padding-top:6px;padding-bottom:6px',
    'eco-nav': 'flex-wrap:wrap',
    'eco-actions': 'margin-left:auto',
    'product-inner': 'flex-wrap:wrap;padding-top:8px;padding-bottom:8px',
    'tabs': 'flex-wrap:wrap;overflow:visible',
    'hero-split': 'display:flex;flex-wrap:wrap;align-items:center;gap:32px',
    'hero-text': 'flex:1 1 420px;min-width:0',
    'hero-visual': 'flex:1 1 300px;min-width:0',
    'guide-layout': 'display:flex;flex-wrap:wrap;align-items:flex-start;gap:28px',
    'guide-sidebar': 'flex:0 1 280px;min-width:0;position:relative;top:auto;max-height:none',
    'guide-main': 'flex:1 1 480px;min-width:0',
    'page-head-icon': 'flex-wrap:wrap',
    'dl-item': 'display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px',
    'stats': 'grid-template-columns:repeat(auto-fit, minmax(min(200px, 100%), 1fr))',
    'footer-grid': 'grid-template-columns:repeat(auto-fit, minmax(min(170px, 100%), 1fr))',
    'lang-opt': 'text-decoration:none;display:inline-block',
}
REMOVE = ('.skip-link, .to-top, .theme-toggle, .menu-toggle, .guide-search-box, .dl-hash-box, .btn-copy, .toc-details, '
          '.search-no-results, .lang-suggestion-banner, script, noscript, template, input, style')


# --------------------------------------------------------------------------------------------
# Liên kết
# --------------------------------------------------------------------------------------------
PAGE_INDEX = {pg['path']: pg for pg in B.all_pages()}


def target_of(url, page):
    """→ (đường dẫn trong site, phần #, trang đích hoặc None) cho liên kết tương đối."""
    if not url or re.match(r'^(https?:|mailto:|#|data:|/|javascript:)', url):
        return None
    path, _, frag = url.partition('#')
    path = path.split('?')[0]
    base = posixpath.dirname(page['path'])
    full = posixpath.normpath(posixpath.join(base, path)) if path not in ('', './') else posixpath.normpath(base or '.')
    if path.endswith('/') or path in ('', './') or os.path.isdir(os.path.join(ROOT, full)):
        full = posixpath.join(full, 'index.html') if full != '.' else 'index.html'
    full = full.lstrip('./') if full.startswith('./') else full
    return full, frag, PAGE_INDEX.get(full)


def map_link(url, page, lang):
    t = target_of(url, page)
    if t is None:
        return url, None
    full, frag, tp = t
    frag = ('#' + frag) if frag else ''
    if tp is None:
        return BASE + full + frag, None
    tlang = lang if tp['lang'] == 'bi' else tp['lang']
    wp = WP.get(tp['product'], {}).get(tlang, {}).get(tp['key'])
    if wp:
        return wp + frag, tp
    q = '?lang=en' if tp['lang'] == 'bi' and tlang == 'en' else ''
    return BASE + full + q + frag, tp


# --------------------------------------------------------------------------------------------
# Chuyển đổi
# --------------------------------------------------------------------------------------------
def convert(page, lang):
    pid = page['product']
    varmap = dict(ROOT_VARS)
    varmap.update(PRODUCT_VARS.get(pid, {}))
    soup = BeautifulSoup(open(os.path.join(ROOT, page['path']), encoding='utf-8').read(), 'html.parser')
    soup.html['lang'] = lang
    body = soup.body

    for c in body.find_all(string=lambda x: isinstance(x, Comment)):
        c.extract()
    # 1 ngôn ngữ
    if page['lang'] == 'bi':
        for t in body.select('.en-only' if lang == 'vi' else '.vi-only'):
            t.decompose()
    for t in body.select(REMOVE):
        t.decompose()
    # Nút VI/EN của trang song ngữ → liên kết sang trang WordPress tương ứng
    for b in body.select('button.lang-opt[data-switch-lang]'):
        to = b['data-switch-lang']
        a = soup.new_tag('a', attrs={'class': 'lang-opt' + (' active' if to == lang else '')})
        wp = WP.get(pid, {}).get(to, {}).get(page['key'])
        a['href'] = wp or (BASE + page['path'] + ('?lang=en' if to == 'en' else ''))
        a.string = b.get_text(strip=True)
        b.replace_with(a)
    # Liên kết có bản riêng cho từng ngôn ngữ (data-href-vi / data-href-en, data-wp-href)
    for a in body.select('a[data-href-%s]' % lang):
        a['href'] = a['data-href-%s' % lang]
    for a in body.select('a[data-wp-href], a[data-wp-href-%s]' % lang):
        wp = a.get('data-wp-href-%s' % lang) or a.get('data-wp-href')
        a['href'] = wp
        u = a.select_one('.yp-link-row-url')
        if u:
            u.string = wp
    # Danh bạ liên kết: đưa ô WordPress lên trước ô GitHub Pages
    for grid in body.select('.yp-links-grid'):
        gh = grid.select_one(':scope > [data-platform-group="gh"]')
        wpt = grid.select_one(':scope > [data-platform-group="wp"]')
        if gh and wpt:
            gh.insert_before(wpt.extract())
    # Hướng dẫn YomiHub: mục lục do JS dựng → dựng sẵn
    for ul in body.select('ul.toc-list, #toc-list'):
        if not ul.find('li'):
            for h in body.select('.guide-main h2'):
                sec = h if h.get('id') else h.find_parent(id=True)
                if not sec or not sec.get('id'):
                    continue
                li = soup.new_tag('li')
                a = soup.new_tag('a', href='#' + sec['id'], attrs={'class': 'toc-link'})
                a.string = h.get_text(' ', strip=True)
                li.append(a)
                ul.append(li)
    # Game Mod: dựng sẵn Kho Extension từ game-mod/extensions.json
    grid = body.select_one('#gm-ext-grid')
    if grid is not None:
        import json
        cat = json.load(open(os.path.join(ROOT, 'game-mod/extensions.json'), encoding='utf-8'))
        exts = cat.get('extensions', [])
        meta = body.select_one('#gm-ext-meta')
        if meta is not None:
            meta.clear()
            meta.append(f'{len(exts)} extension chính thức · cập nhật {cat.get("updated", "")}' if lang == 'vi'
                        else f'{len(exts)} official extensions · updated {cat.get("updated", "")}')
        for e in exts:
            name = (e.get('name') or {}).get(lang) or (e.get('name') or {}).get('en') or e.get('id')
            card = soup.new_tag('div', attrs={'class': 'ext-card'})
            head = soup.new_tag('div', attrs={'class': 'ext-head'})
            head.append(soup.new_tag('img', attrs={'class': 'ext-icon', 'src': 'icons/%s.png' % e.get('id'), 'alt': name, 'width': '38', 'height': '38'}))
            tw = soup.new_tag('div')
            nm = soup.new_tag('div', attrs={'class': 'ext-name'})
            nm.string = name
            ver = soup.new_tag('div', attrs={'class': 'ext-ver'})
            ver.string = 'ID: %s · v%s' % (e.get('id'), e.get('version', ''))
            tw.append(nm)
            tw.append(ver)
            head.append(tw)
            card.append(head)
            badges = soup.new_tag('div', attrs={'class': 'ext-badges'})
            if e.get('modType'):
                t = soup.new_tag('span', attrs={'class': 'ext-tag'})
                t.string = str(e['modType']).upper()
                badges.append(t)
            if e.get('contentNote'):
                t = soup.new_tag('span', attrs={'class': 'ext-tag ext-tag-warn'})
                t.string = 'Lưu ý' if lang == 'vi' else 'Notice'
                badges.append(t)
            card.append(badges)
            note = e.get('contentNote')
            if note:
                n = soup.new_tag('div', attrs={'class': 'ext-note'})
                n.string = note.get(lang) or note.get('en', '') if isinstance(note, dict) else str(note)
                card.append(n)
            if e.get('repo'):
                a = soup.new_tag('a', attrs={'class': 'ext-repo', 'href': 'https://github.com/' + e['repo']})
                a.string = e['repo'] + ' ↗'
                card.append(a)
            grid.append(card)
    for t in body.select('#gm-ext-fallback, #gm-rel-status'):
        t.decompose()
    for t in body.select('.dl-size'):
        if re.search(r'Chờ|[Pp]ending', t.get_text()):
            t.decompose()
    for t in body.select('.dl-btn svg'):
        t.replace_with('⬇')
    for t in body.find_all('svg'):
        t.decompose()
    for btn in body.find_all('button'):
        btn.decompose()
    # Các bước đánh số (CSS ::before) → số viết sẵn
    for ol in body.select('ol.steps'):
        for i, li in enumerate(ol.find_all('li', recursive=False), 1):
            badge = soup.new_tag('span', attrs={'class': 'wp-step'})
            badge.string = str(i)
            li.insert(0, badge)
    for path in body.select('.chapter .path'):
        for i, sp in enumerate(path.find_all('span', recursive=False)):
            if i:
                sp.insert_before(NavigableString('› '))

    # Liên kết + ảnh
    no_hub = pid in NO_HUB
    for el in body.find_all(href=True):
        if el.decomposed or el.attrs is None:
            continue
        new, tp = map_link(el['href'], page, lang)
        if no_hub and tp and tp['product'] == 'hub':
            col = el.find_parent(class_='footer-col')
            if 'eco-link' in (el.get('class') or []):
                el.decompose()
            elif col:
                col.decompose()
            elif el.parent is not None:
                el.unwrap()
            continue
        el['href'] = new
    for el in body.find_all(src=True):
        t = target_of(el['src'], page)
        if t:
            el['src'] = BASE + t[0]
        if el.get('srcset'):
            del el['srcset']

    # Tính style
    computed = {}
    order = 0
    for s, ds in RULES:
        if SKIP_SEL.search(s):
            continue
        try:
            targets = sv.select(s, soup)
        except Exception:
            continue
        if not targets:
            continue
        sp = spec(s)
        for el in targets:
            for k, v in ds:
                if k in SKIP_PROPS:
                    continue
                imp = '!important' in v
                v = resolve(v.replace('!important', '').strip(), varmap)
                key = (1 if imp else 0, sp, order)
                order += 1
                cur = computed.setdefault(id(el), {})
                if k not in cur or cur[k][0] <= key:
                    cur[k] = (key, v)

    step_style = ('display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;margin-right:10px;'
                  'border-radius:50%;font-size:0.8rem;font-weight:800;vertical-align:middle;'
                  f'background:{resolve("var(--accent)", varmap)};color:{resolve("var(--accent-ink)", varmap)}')

    def walk(el, inh):
        own = computed.get(id(el), {})
        props = {}
        if el.name in INH_TAGS:
            for k in INHERIT:
                if k in inh and k not in own and not (k == 'font-size' and el.name in ('h1', 'h2', 'h3', 'h4', 'code', 'small')):
                    props[k] = inh[k]
        for k, (_, v) in sorted(own.items(), key=lambda x: x[1][0]):
            props[k] = v
        if el.get('style'):
            props.update({k: resolve(v, varmap) for k, v in decls(el['style'])})
        for c in (el.get('class') or []):
            props.update(decls(EXTRA.get(c, '')))
        if 'wp-step' in (el.get('class') or []):
            props = dict(decls(step_style))
        if el.name == 'li' and el.parent is not None and 'steps' in (el.parent.get('class') or []):
            props['padding-left'] = '0'
        if props.get('display') == 'none':
            el.decompose()
            return
        # WordPress.com bỏ overflow-x, overflow-wrap, list-style trong style="…" → đổi sang thuộc tính được giữ lại
        if 'overflow-x' in props:
            props.setdefault('overflow', props.pop('overflow-x'))
        if 'overflow-wrap' in props:
            props.pop('overflow-wrap')
            props.setdefault('word-break', 'break-word')
        if 'list-style' in props:
            ls = props.pop('list-style')
            if 'none' in ls:
                props.setdefault('list-style-type', 'none')
        if props.get('position') == 'sticky':
            props['position'] = 'relative'
        inh2 = dict(inh)
        for k in INHERIT:
            if k in props and not (k == 'font-size' and re.search(r'(em|%)$', props[k])):
                inh2[k] = props[k]
        if props:
            el['style'] = ';'.join(f'{k}:{v}' for k, v in props.items())
        for c in list(el.find_all(recursive=False)):
            walk(c, inh2)

    walk(body, {})
    for t in body.find_all(['header', 'main', 'footer', 'nav', 'aside', 'section', 'article']):
        t.name = 'div'
    for el in body.find_all(True):
        for a in list(el.attrs):
            if a == 'class' or a.startswith('data-') or a.startswith('aria-') or a in ('role', 'tabindex', 'hreflang', 'lang', 'loading', 'decoding', 'title'):
                del el[a]
    body.name = 'div'
    if body.get('class'):
        del body['class']
    body['style'] = body.get('style', '') + ';margin:0;min-height:100vh;width:100%'
    html = re.sub(r'\n\s*\n+', '\n', str(body))
    return '<!-- wp:html -->\n' + html + '\n<!-- /wp:html -->\n'


def main(only):
    n = 0
    for page in B.all_pages():
        pid = page['product']
        if pid not in WP or (only and pid not in only):
            continue
        for lang in (['vi', 'en'] if page['lang'] == 'bi' else [page['lang']]):
            html = convert(page, lang)
            path = os.path.join(OUT, out_name(pid, page['key'], lang))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                f.write(html)
            n += 1
            print(f'{out_name(pid, page["key"], lang):42} → {WP[pid][lang][page["key"]]:45} {len(html):>8,} B')
    print(f'{n} trang WordPress')


if __name__ == '__main__':
    main(set(sys.argv[1:]))
