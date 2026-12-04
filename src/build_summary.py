# -*- coding: utf-8 -*-
"""Build the summary booklet.

Outputs:  ../kholase/index.html  (web)  and  ../kholase/kholase.pdf  (A4 PDF)
Usage:    python3 build_summary.py [--no-pdf]
"""
import subprocess
import sys

import build as B
import sumfigs

PDF = 'kholase.pdf'
TITLE = 'خلاصه جزوه اقتصاد خرد'
SUB = ('مرور سریع و کامل همه مفهوم‌ها، رابطه‌ها، فرمول‌ها، نکته‌ها و نمودارهای ۷۹ اسلاید: '
       'از کمیابی و ده اصل تا عرضه و تقاضا، کشش، مازاد، زیان رفاهی و موانع کارایی.')
META = 'بر پایه اسلایدهای درس دکتر علی ابراهیم‌نژاد (دانشگاه صنعتی شریف) · جزوه دانشجویی و غیررسمی · آذر ۱۴۰۵'
HEADER = 'خلاصه جزوه مبانی اقتصاد · اقتصاد خرد'


def render(src):
    sumfigs.install()
    html, items = B.extract_math(src)
    html = B.persian_digits(html)
    html = html.replace('⇒', '⇐')   # RTL text: the implication arrow must point left, in reading direction
    html = B.put_figs(html)
    return B.put_math(html, items, B.render_math(items))


def head(extra=''):
    css = (B.ROOT / 'summary.css').read_text(encoding='utf-8')
    h = B.head_bits(css + '\n' + extra)
    h = h.replace(f'<title>{B.TITLE}</title>', f'<title>{TITLE}</title>', 1)
    return h.replace('جزوه کامل فارسی مبانی اقتصاد (اقتصاد خرد) با توضیحات، مثال‌ها و تمرین‌های حل‌شده',
                     'خلاصه کامل مفهوم‌ها، رابطه‌ها، نکته‌ها و نمودارهای درس مبانی اقتصاد (اقتصاد خرد)')


def web(content, entries):
    toc = B.toc_web(entries)
    return f'''<div class="book sum" dir="rtl" lang="fa">
<header class="mast">
{B.MARK}
<div class="mast-text">
<p class="eyebrow">درس مبانی اقتصاد · خلاصه جزوه</p>
<h1>{TITLE}</h1>
<p class="sub">{SUB}</p>
<p class="meta">{META}</p>
<div class="actions web-only">
<a class="btn primary" href="{PDF}" target="_blank" rel="noopener">نسخه PDF</a>
<a class="btn" href="../">جزوه کامل</a>
<a class="btn" href="../ps01/">پاسخ تمرین سری اول</a>
<a class="btn" href="../ps02/">پاسخ تمرین سری دوم</a>
<a class="btn" href="../ps03/">پاسخ تمرین سری سوم</a>
<a class="btn" href="../quiz1/">پاسخ کوییز اول</a>
<a class="btn" href="../fasl5-masahat/">راهنمای مساحت‌های فصل ۵</a>
</div>
</div>
</header>
<div class="layout">
<nav class="toc" aria-label="فهرست"><h2>فهرست خلاصه</h2>{toc}</nav>
<main>
<details class="toc-m"><summary>فهرست خلاصه</summary>{toc}</details>
{content}
</main>
</div>
<footer class="foot">خلاصه دانشجویی و غیررسمی بر پایه اسلایدهای درس؛ در صورت تفاوت، ملاک گفته‌های استاد در کلاس است.</footer>
</div>'''


def print_body(content):
    title = (f'<div class="sumtitle print-only"><p class="eyebrow">درس مبانی اقتصاد · خلاصه جزوه</p>'
             f'<h1>{TITLE}</h1><p class="sub">{SUB}</p><p class="meta">{META}</p></div>')
    return f'<div class="book sum" dir="rtl" lang="fa">{title}<div class="layout"><main>{content}</main></div></div>'


def main(pdf_too=True):
    src = (B.ROOT / 'summary' / 'summary.html').read_text(encoding='utf-8')
    content = render(src)
    entries = B.toc_entries(content)
    out = B.REPO / 'kholase'
    out.mkdir(exist_ok=True)
    (out / 'index.html').write_text(B.full_doc(head(), web(content, entries)), encoding='utf-8')
    print(f'web: {len(entries)} headings')
    if not pdf_too:
        return
    pcss = ('@page { @top-left { content: "%s"; } }\n'
            '.sumtitle { margin: 0 0 4mm; padding-bottom: 3mm; border-bottom: 2px solid var(--ink); }\n'
            '.sumtitle h1 { font-family: var(--f-display); font-size: 24pt; margin: 1mm 0; line-height: 1.2; }\n'
            '.sumtitle .eyebrow { font-size: 9pt; } .sumtitle .sub { font-size: 9.4pt; margin: 0; color: var(--ink-2); }\n'
            '.sumtitle .meta { font-size: 8pt; color: var(--ink-2); margin: 1mm 0 0; }') % HEADER
    prn = B.OUT / 'kholase-print.html'
    prn.write_text(B.full_doc(head(pcss), print_body(content), 'print'), encoding='utf-8')
    pdf = out / PDF
    subprocess.run(['node', str(B.ROOT / 'make_pdf.js'), str(prn), str(pdf)], check=True, cwd=B.ROOT)
    outline, npages = B.outline_pages(pdf)
    titles = [(B.words(t), p) for t, p in outline]
    pages, pos = {}, 0
    for lvl, hid, text in entries:
        key = B.words(text)
        for i in range(pos, len(titles)):
            if B.contains(titles[i][0], key):
                pages[hid] = titles[i][1]
                pos = i + 1
                break
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject
    w = PdfWriter(clone_from=PdfReader(str(pdf)))
    if '/Outlines' in w._root_object:
        del w._root_object[NameObject('/Outlines')]
    parent = None
    for lvl, hid, text in entries:
        if hid in pages:
            if lvl == 1:
                parent = w.add_outline_item(text, pages[hid] - 1)
            else:
                w.add_outline_item(text, pages[hid] - 1, parent=parent)
    w.add_metadata({'/Title': TITLE + ' · مبانی اقتصاد'})
    w.page_mode = '/UseOutlines'
    with open(pdf, 'wb') as f:
        w.write(f)
    print(f'PDF: {npages} pages, {len(pages)}/{len(entries)} bookmarks -> {pdf}')


if __name__ == '__main__':
    main('--no-pdf' not in sys.argv)
