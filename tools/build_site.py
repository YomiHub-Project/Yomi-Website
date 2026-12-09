#!/usr/bin/env python3
"""Dựng lại phần khung dùng chung (head, header, menu, footer) cho mọi trang của Yomi-Website.

Mỗi trang HTML có 3 vùng do script này sinh ra, đánh dấu bằng chú thích:

    <!-- yomi:head:start --> … <!-- yomi:head:end -->        (meta chung, icon, CSS, JS)
    <!-- yomi:header:start --> … <!-- yomi:header:end -->    (thanh hệ sinh thái + menu trang)
    <!-- yomi:footer:start --> … <!-- yomi:footer:end -->    (chân trang + script riêng)

Mọi thứ nằm ngoài các vùng này (thẻ <title>, mô tả SEO, nội dung trang) là nội dung viết tay
và được giữ nguyên. Sửa menu / tên trang / chân trang ⇒ sửa cấu hình bên dưới rồi chạy:

    python3 tools/build_site.py            # cập nhật tất cả các trang
    python3 tools/build_site.py --check    # chỉ kiểm tra, báo trang nào chưa khớp (dùng cho CI)
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = 'https://yomihub-project.github.io/Yomi-Website/'
ORG_URL = 'https://github.com/YomiHub-Project'

# --------------------------------------------------------------------------------------------
# Cấu hình
# --------------------------------------------------------------------------------------------
# Nhãn các trang (vi, en)
LABELS = {
    'index': ('Trang chủ', 'Home'),
    'download': ('Tải về', 'Download'),
    'guide': ('Hướng dẫn', 'Guide'),
    'privacy': ('Quyền riêng tư', 'Privacy'),
    'credits': ('Tác giả', 'Credits'),
    'about': ('Giới thiệu', 'About'),
    'links': ('Liên kết', 'Links'),
}

# mode: 'pair' = bản Việt và bản Anh là 2 tệp riêng; 'bi' = song ngữ trong cùng một tệp (nút đổi ngôn ngữ)
PRODUCTS = [
    dict(id='hub', name=('YomiHub', 'YomiHub'), short=('YomiHub', 'YomiHub'),
         tagline=('Đọc truyện, xem phim & anime, tiểu thuyết', 'Comics, anime & novels in one app'),
         mode='pair', vi='', en='en/', logo='assets/icon-512.png',
         icons=[('icon', 'image/x-icon', 'assets/favicon.ico', 'any'), ('icon', 'image/png', 'assets/favicon-32.png', '32x32'),
                ('icon', 'image/png', 'assets/icon-192.png', '192x192'), ('apple-touch-icon', '', 'assets/apple-touch-icon.png', '')],
         repo='YomiHub-Project/YomiHub-Project', color='#6a4ce0',
         pages=['index', 'download', 'guide', 'privacy'], script='assets/site.js',
         note=('YomiHub là phần mềm mã nguồn mở. Nội dung truyện/phim đến từ trang nguồn của tiện ích bạn tự cài; YomiHub không có máy chủ lưu nội dung.',
               'YomiHub is open-source software. The extensions you install get comics and videos from their source sites. YomiHub does not host this content.')),
    dict(id='aa', name=('Yomi-Tử Vi Ứng Dụng', 'Yomi-Applied Astrology'), short=('Tử Vi', 'Astrology'),
         tagline=('Lá số Tử Vi & Âm lịch 1900–2099, ngoại tuyến', 'Natal charts & lunar calendar, fully offline'),
         mode='bi', vi='applied-astrology/', en='applied-astrology/', logo='applied-astrology/assets/logo-68.png',
         icons=[('icon', 'image/png', 'applied-astrology/assets/logo-68.png', '68x68'), ('apple-touch-icon', '', 'applied-astrology/assets/logo-68.png', '')],
         repo='YomiHub-Project/Applied-Astrology-T-Vi-', color='#c98a1b',
         pages=['index', 'download', 'guide', 'privacy'], script=None,
         note=('Dự án mã nguồn mở phục vụ nghiên cứu & ứng dụng tri thức cổ học.',
               'Open-source project for the study and practice of classical knowledge.')),
    dict(id='office', name=('Yomi-Office Open Source', 'Yomi-Office Open Source'), short=('Office', 'Office'),
         tagline=('Bộ văn phòng ngoại tuyến cho Android & Windows', 'Offline office suite for Android & Windows'),
         mode='pair', vi='yomi-office/', en='yomi-office/en/', logo='yomi-office/assets/logo.png',
         icons=[('icon', 'image/png', 'yomi-office/assets/favicon.png', ''), ('apple-touch-icon', '', 'yomi-office/assets/logo.png', '')],
         repo='YomiHub-Project/Yomi-Office-Open-Source', color='#2563eb',
         pages=['index', 'download', 'guide', 'privacy'], script='yomi-office/assets/office.js',
         note=('Microsoft Office, Word, Excel, PowerPoint là nhãn hiệu của Microsoft; Yomi-Office Open Source không liên kết với Microsoft.',
               'Microsoft Office, Word, Excel, and PowerPoint are trademarks of Microsoft; Yomi-Office Open Source is not affiliated with Microsoft.')),
    dict(id='vpn', name=('Yomi-VPN', 'Yomi-VPN'), short=('VPN', 'VPN'),
         tagline=('VPN, Tor & DNS mã hoá cho Android & Windows', 'VPN, Tor & encrypted DNS for Android & Windows'),
         mode='pair', vi='yomi-vpn/', en='yomi-vpn/en/', logo='yomi-vpn/assets/logo.png',
         icons=[('icon', 'image/png', 'yomi-vpn/assets/favicon.png', '64x64'), ('apple-touch-icon', '', 'yomi-vpn/assets/logo.png', '')],
         repo='YomiHub-Project/Yomi-VPN', color='#4f46e5',
         pages=['index', 'download', 'guide', 'privacy'], script=None,
         note=('Yomi-VPN không vận hành máy chủ VPN riêng. Cloudflare WARP, Tor, VPN Gate, AdGuard, Urban VPN, Windscribe, Hotspot Shield là nhãn hiệu/dịch vụ của chủ sở hữu tương ứng; Yomi-VPN không liên kết với họ.',
               'Yomi-VPN runs no VPN servers of its own. Cloudflare WARP, Tor, VPN Gate, AdGuard, Urban VPN, Windscribe and Hotspot Shield belong to their respective owners; Yomi-VPN is not affiliated with them.')),
    dict(id='gm', name=('Yomi-Game Mod Launcher', 'Yomi-Game Mod Launcher'), short=('Game Mod', 'Game Mod'),
         tagline=('Trình khởi chạy & quản lý mod game', 'Native game mod launcher & manager'),
         mode='bi', vi='game-mod/', en='game-mod/', logo='game-mod/assets/logo.png',
         icons=[('icon', 'image/png', 'game-mod/assets/logo.png', ''), ('apple-touch-icon', '', 'game-mod/assets/logo.png', '')],
         repo='YomiHub-Project/Yomi-Game-Mode', color='#7c4dff',
         pages=['index', 'download', 'guide', 'privacy', 'credits'], script='game-mod/assets/gm.js',
         note=('Chỉ phục vụ mod hình ảnh/skin, không hỗ trợ cheat. Tên và logo game thuộc về nhà phát hành tương ứng.',
               'Visual/skin mods only — no cheats or gameplay hacks. Game names and logos belong to their publishers.')),
    dict(id='yp', name=('Yomi-Project', 'Yomi-Project'), short=('Yomi-Project', 'Yomi-Project'),
         tagline=('Hệ sinh thái ứng dụng mã nguồn mở', 'Open-source app ecosystem'),
         mode='bi', vi='', en='', logo='assets/yomi-project-logo.png',
         icons=[('icon', 'image/png', 'assets/yomi-project-logo.png', '256x256'), ('icon', 'image/png', 'assets/yomi-project-logo-512.png', '512x512'),
                ('apple-touch-icon', '', 'assets/yomi-project-logo-512.png', '')],
         repo=None, color='#2371e1',
         pages=['about', 'links'], script=None,
         note=('Các ứng dụng thuộc Yomi-Project đều là phần mềm mã nguồn mở miễn phí, phát hành theo giấy phép GNU GPL v3.0. Hãy tải trực tiếp từ GitHub Releases chính thức để đảm bảo an toàn.',
               'All Yomi-Project apps are free, open-source software released under GNU GPL v3.0. Download only from the official GitHub Releases.')),
]
PROD = {p['id']: p for p in PRODUCTS}
# Đường dẫn riêng cho các trang của Yomi-Project
YP_PATHS = {'about': 'projects/index.html', 'links': 'links/index.html'}
# Thứ tự trong thanh chuyển dự án
SWITCHER = ['hub', 'aa', 'office', 'vpn', 'gm']


def page_path(pid, key, lang):
    p = PROD[pid]
    if pid == 'yp':
        return YP_PATHS[key]
    return (p['en'] if lang == 'en' else p['vi']) + key + '.html'


def all_pages():
    out = []
    for p in PRODUCTS:
        for key in p['pages']:
            if p['mode'] == 'pair':
                out.append(dict(product=p['id'], key=key, lang='vi', path=page_path(p['id'], key, 'vi')))
                out.append(dict(product=p['id'], key=key, lang='en', path=page_path(p['id'], key, 'en')))
            else:
                out.append(dict(product=p['id'], key=key, lang='bi', path=page_path(p['id'], key, 'vi')))
    return out


# --------------------------------------------------------------------------------------------
# Hàm dựng HTML
# --------------------------------------------------------------------------------------------
E = html.escape


def rel(from_path, to_path):
    r = os.path.relpath(to_path, os.path.dirname(from_path) or '.')
    return r.replace(os.sep, '/')


def txt(pair, lang):
    """Chữ theo ngôn ngữ trang; trang song ngữ xuất cả 2 bản (ẩn/hiện bằng CSS)."""
    vi, en = pair
    if lang == 'vi':
        return E(vi)
    if lang == 'en':
        return E(en)
    if vi == en:
        return E(vi)
    return f'<span class="vi-only">{E(vi)}</span><span class="en-only">{E(en)}</span>'


def href(page, pid, key):
    """Thuộc tính href tới một trang khác, đúng ngôn ngữ hiện tại.
    Từ trang song ngữ tới sản phẩm có 2 tệp: thêm data-href-vi / data-href-en để JS đổi theo ngôn ngữ."""
    here = page['path']
    vi = rel(here, page_path(pid, key, 'vi'))
    en = rel(here, page_path(pid, key, 'en'))
    if page['lang'] == 'en':
        return f'href="{en}"'
    if page['lang'] == 'vi' or vi == en:
        return f'href="{vi}"'
    return f'href="{vi}" data-href-vi="{vi}" data-href-en="{en}"'


def render_head(page):
    p = PROD[page['product']]
    here = page['path']
    lines = ['<meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width, initial-scale=1">',
             f'<meta name="theme-color" content="{p["color"]}">',
             f'<meta name="yomi-mode" content="{"bi" if page["lang"] == "bi" else "pair"}">']
    for relname, typ, path, sizes in p['icons']:
        attrs = f'rel="{relname}"'
        if typ:
            attrs += f' type="{typ}"'
        if sizes:
            attrs += f' sizes="{sizes}"'
        lines.append(f'<link {attrs} href="{rel(here, path)}">')
    lines.append(f'<link rel="stylesheet" href="{rel(here, "assets/yomi.css")}">')
    lines.append(f'<script src="{rel(here, "assets/yomi.js")}"></script>')
    return '\n'.join(lines)


def lang_switch(page):
    lang = page['lang']
    label = 'Ngôn ngữ / Language'
    if lang == 'bi':
        return (f'<div class="lang-switch" role="group" aria-label="{label}">'
                '<button type="button" class="lang-opt" data-switch-lang="vi" lang="vi">VI</button>'
                '<button type="button" class="lang-opt" data-switch-lang="en" lang="en">EN</button></div>')
    here = page['path']
    vi = rel(here, page_path(page['product'], page['key'], 'vi'))
    en = rel(here, page_path(page['product'], page['key'], 'en'))
    a_vi = ' active" aria-current="true' if lang == 'vi' else ''
    a_en = ' active" aria-current="true' if lang == 'en' else ''
    return (f'<div class="lang-switch" role="group" aria-label="{label}">'
            f'<a class="lang-opt{a_vi}" href="{vi}" hreflang="vi" lang="vi">VI</a>'
            f'<a class="lang-opt{a_en}" href="{en}" hreflang="en" lang="en">EN</a></div>')


def render_header(page):
    p = PROD[page['product']]
    lang = page['lang']
    here = page['path']
    about = href(page, 'yp', 'about')
    # Thanh hệ sinh thái
    sw = []
    for pid in SWITCHER:
        q = PROD[pid]
        cur = ' aria-current="true"' if pid == p['id'] else ''
        sw.append(f'<a class="eco-link" {href(page, pid, "index")}{cur}>'
                  f'<img src="{rel(here, q["logo"])}" alt="" width="20" height="20" loading="lazy">'
                  f'<span>{txt(q["short"], lang)}</span></a>')
    for key in ('about', 'links'):
        cur = ' aria-current="true"' if p['id'] == 'yp' and page['key'] == key else ''
        sw.append(f'<a class="eco-link eco-text" {href(page, "yp", key)}{cur}><span>{txt(LABELS[key], lang)}</span></a>')
    menu_label = txt(('Menu', 'Menu'), lang)
    theme_label = 'Đổi giao diện sáng/tối' if lang == 'vi' else 'Toggle light/dark theme' if lang == 'en' else 'Sáng/Tối · Light/Dark'
    top = f'''<div class="eco-bar">
  <div class="container eco-inner">
    <a class="eco-brand" {about}><img src="{rel(here, 'assets/yomi-project-logo.png')}" alt="" width="26" height="26"><span>Yomi-Project</span></a>
    <nav class="eco-nav" id="eco-nav" aria-label="{'Các dự án' if lang == 'vi' else 'Projects' if lang == 'en' else 'Dự án / Projects'}">
      {''.join(sw)}
    </nav>
    <div class="eco-actions">
      {lang_switch(page)}
      <button type="button" class="icon-btn theme-toggle" aria-label="{theme_label}" title="{theme_label}"><span class="i-sun" aria-hidden="true">☀</span><span class="i-moon" aria-hidden="true">☾</span></button>
      <button type="button" class="icon-btn menu-toggle" aria-controls="eco-nav" aria-expanded="false" aria-label="Menu"><span aria-hidden="true">☰</span><span class="menu-label">{menu_label}</span></button>
    </div>
  </div>
</div>'''
    # Thanh trang của sản phẩm
    tabs = []
    for key in p['pages']:
        cur = ' aria-current="page"' if key == page['key'] else ''
        tabs.append(f'<a class="tab" {href(page, p["id"], key)}{cur}>{txt(LABELS[key], lang)}</a>')
    actions = []
    if p['repo']:
        actions.append(f'<a class="btn btn-ghost btn-sm" href="https://github.com/{p["repo"]}">GitHub</a>')
    else:
        actions.append(f'<a class="btn btn-ghost btn-sm" href="{ORG_URL}">GitHub</a>')
    if 'download' in p['pages'] and page['key'] != 'download':
        actions.append(f'<a class="btn btn-primary btn-sm" {href(page, p["id"], "download")}>{txt(LABELS["download"], lang)}</a>')
    home = 'about' if p['id'] == 'yp' else 'index'
    bar = f'''<div class="product-bar">
  <div class="container product-inner">
    <a class="product-brand" {href(page, p['id'], home)}><img src="{rel(here, p['logo'])}" alt="" width="34" height="34"><span class="product-name">{txt(p['name'], lang)}</span></a>
    <nav class="tabs" aria-label="{'Các trang' if lang == 'vi' else 'Pages' if lang == 'en' else 'Trang / Pages'}">
      {''.join(tabs)}
    </nav>
    <div class="product-actions">{''.join(actions)}</div>
  </div>
</div>'''
    skip = txt(('Bỏ qua tới nội dung', 'Skip to content'), lang)
    return f'<a class="skip-link" href="#content">{skip}</a>\n<header class="site-header">\n{top}\n{bar}\n</header>'


def render_footer(page):
    p = PROD[page['product']]
    lang = page['lang']
    here = page['path']
    cols = []
    for pid in SWITCHER + ['yp']:
        q = PROD[pid]
        links = [f'<li><a {href(page, pid, k)}>{txt(LABELS[k], lang)}</a></li>' for k in q['pages']]
        if q['repo']:
            links.append(f'<li><a href="https://github.com/{q["repo"]}">GitHub</a></li>')
            links.append(f'<li><a href="https://github.com/{q["repo"]}/issues">{txt(("Báo lỗi", "Report a bug"), lang)}</a></li>')
        else:
            links.append(f'<li><a href="{ORG_URL}">GitHub</a></li>')
        cols.append(f'<div class="footer-col"><h2 class="footer-title">'
                    f'<img src="{rel(here, q["logo"])}" alt="" width="18" height="18" loading="lazy">{txt(q["name"], lang)}</h2>'
                    f'<ul>{"".join(links)}</ul></div>')
    script = ''
    if p['script']:
        script = f'\n<script src="{rel(here, p["script"])}"></script>'
    top_label_attr = {'vi': 'Lên đầu trang', 'en': 'Back to top'}.get(lang, 'Lên đầu trang / Back to top')
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="eco-brand" {href(page, 'yp', 'about')}><img src="{rel(here, 'assets/yomi-project-logo.png')}" alt="" width="30" height="30" loading="lazy"><span>Yomi-Project</span></a>
        <p>{txt(('Hệ sinh thái ứng dụng mã nguồn mở, miễn phí và tôn trọng quyền riêng tư cho Android, Windows và Linux.', 'Free, open-source and privacy-respecting apps for Android, Windows and Linux.'), lang)}</p>
      </div>
      {''.join(cols)}
    </div>
    <div class="footer-bottom">
      <p class="footer-note">{txt(p['note'], lang)}</p>
      <p>© 2026 Yomi-Project · GNU GPL v3.0 · <a href="https://github.com/YomiHub-Project/Yomi-Website">{txt(('Mã nguồn website', 'Website source'), lang)}</a></p>
    </div>
  </div>
</footer>
<button type="button" class="to-top" aria-label="{top_label_attr}" title="{top_label_attr}">↑</button>{script}'''


def body_tag(page):
    return f'<body class="p-{page["product"]} page-{page["key"]}">'


def replace_region(s, name, content, path):
    pat = re.compile(rf'(<!-- yomi:{name}:start -->)(.*?)(<!-- yomi:{name}:end -->)', re.S)
    if not pat.search(s):
        raise SystemExit(f'{path}: thiếu vùng <!-- yomi:{name}:start/end -->')
    return pat.sub(lambda m: m.group(1) + '\n' + content + '\n' + m.group(3), s, count=1)


def build(check=False):
    changed = []
    for page in all_pages():
        fp = os.path.join(ROOT, page['path'])
        with open(fp, encoding='utf-8') as f:
            s = f.read()
        new = replace_region(s, 'head', render_head(page), page['path'])
        new = replace_region(new, 'header', render_header(page), page['path'])
        new = replace_region(new, 'footer', render_footer(page), page['path'])
        new = re.sub(r'<body[^>]*>', body_tag(page), new, count=1)
        if new != s:
            changed.append(page['path'])
            if not check:
                with open(fp, 'w', encoding='utf-8', newline='\n') as f:
                    f.write(new)
    if check and changed:
        print('Chưa cập nhật khung:', *changed, sep='\n  ')
        return 1
    print(f'{len(all_pages())} trang · {"cần cập nhật" if check else "đã cập nhật"}: {len(changed)}')
    return 0


if __name__ == '__main__':
    sys.exit(build(check='--check' in sys.argv))
