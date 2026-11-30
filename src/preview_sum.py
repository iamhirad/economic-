# Preview figures at the summary's compact scale: python3 preview_sum.py name1 name2 ...
import pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import sumfigs; sumfigs.install()
from figs import FIGS
import build
names = sys.argv[1:] or list(FIGS)
cells = ''.join(f'<div style="border:1px solid #ccc;padding:4px"><div style="font:11px monospace">{n}</div><figure style="margin:0">{FIGS[n]()}</figure></div>' for n in names)
html = build.full_doc(build.head_bits(), f'<div class="book" dir="rtl" lang="fa"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;padding:6px;max-width:1200px">{cells}</div></div>')
out = build.OUT / 'sumfigs.html'; out.write_text(html, encoding='utf-8')
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1200,height:800}},deviceScaleFactor:1}});await p.goto('file://{out}',{{waitUntil:'networkidle'}});await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{build.OUT}/sumfigs.png',fullPage:true}});await b.close();}})();"""
subprocess.run(['node', '-e', js], check=True, cwd=build.ROOT)
print(build.OUT / 'sumfigs.png')
