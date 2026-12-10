"""Packs all 16 drafts into figma-import.html: one .frame per screen, CSS scoped per frame,
photos and fonts embedded. Run after build.py and build_pages.py. Needs Chrome."""
import base64, html, json, pathlib, re, subprocess, tempfile, urllib.request

here = pathlib.Path(__file__).parent.resolve()
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
NAMES = 'home programs program professor events campuses search notes'.split()
GRAB = r"""
f.onload=()=>setTimeout(()=>{const d=f.contentDocument;
 const root=d.getElementById('root')||d.body.firstElementChild;
 const css=[];for(const s of d.styleSheets){let rules;try{rules=s.cssRules}catch(e){continue}
  for(const r of rules)if(r.selectorText)css.push([r.selectorText,r.style.cssText])}
 root.querySelectorAll('[hidden],script,template,#mnav').forEach(e=>e.remove());
 o.textContent=btoa(unescape(encodeURIComponent(JSON.stringify({css,html:root.outerHTML}))))},1500)
"""

def grab(page, width, tmp):
    wrap = tmp / 'wrap.html'
    wrap.write_text(f'<body><iframe id=f src="{(here / page).as_uri()}" style="width:{width}px;height:900px"></iframe>'
                    f'<pre id=o></pre><script>{GRAB}</script>', encoding='utf-8')
    out = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files',
                          f'--user-data-dir={tmp / "prof"}', '--virtual-time-budget=6000', '--window-size=1500,900',
                          '--dump-dom', wrap.as_uri()], capture_output=True, text=True, encoding='utf-8', timeout=120).stdout
    return json.loads(base64.b64decode(re.search(r'<pre id="o">([^<]+)</pre>', out)[1]))

def scope(selectors, frame):
    out = []
    for sel in re.split(r',(?![^()\[\]]*[\)\]])', selectors):
        sel = sel.strip()
        if sel in ('body', '*'):
            out.append(frame)
        elif ':hover' not in sel and ':focus' not in sel:
            out.append(f'{frame} {sel}')
    return ','.join(out)

def fonts():
    url = ('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800'
           '&family=Inter:wght@400;500;600&display=swap')
    get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'}), timeout=60).read()
    blocks = re.findall(r'/\* latin \*/\s*(@font-face\s*\{.*?\})', get(url).decode(), re.S)
    cache = {}
    def embed(m):
        cache.setdefault(m[1], base64.b64encode(get(m[1])).decode())
        return f'url(data:font/woff2;base64,{cache[m[1]]})'
    return '\n'.join(re.sub(r'url\((https:[^)]+)\)', embed, b) for b in blocks)

def draw_at_size(m):
    """Figma's importer ignores viewBox scaling, so scale the icon's coordinates instead."""
    tag, inner = m[1], m[2]
    size = float(re.search(r' width="([\d.]+)"', tag)[1])
    box = float(re.search(r'viewBox="0 0 ([\d.]+)', tag)[1])
    k = size / box
    num = r'-?(?:\d*\.\d+|\d+)'
    fmt = lambda v: f'{float(v) * k:.3f}'.rstrip('0').rstrip('.')
    def path(d):
        out = []
        for cmd, args in re.findall(r'([a-zA-Z])([^a-zA-Z]*)', d):
            vals = re.findall(num, args)
            if cmd in 'aA':
                vals = [v if i % 7 in (2, 3, 4) else fmt(v) for i, v in enumerate(vals)]
            else:
                vals = [fmt(v) for v in vals]
            out.append(cmd + ' '.join(vals))
        return ''.join(out)
    inner = re.sub(r' d="([^"]*)"', lambda a: f' d="{path(a[1])}"', inner)
    inner = re.sub(r' (cx|cy|r)="([\d.]+)"', lambda a: f' {a[1]}="{fmt(a[2])}"', inner)
    tag = re.sub(r'viewBox="[^"]*"', f'viewBox="0 0 {size:g} {size:g}"', tag)
    tag = re.sub(r'stroke-width="([\d.]+)"', lambda a: f'stroke-width="{fmt(a[1])}"', tag)
    return tag + inner + '</svg>'


def image(m):
    data = base64.b64encode((here / '../source/img' / m[1]).read_bytes()).decode()
    return f'src="data:image/jpeg;base64,{data}"'

frames, css = [], []
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
    for view, width, height in (('mobile', 375, 812), ('desktop', 1440, 900)):
        for name in NAMES:
            n = len(frames)
            page = grab(f'{name}-{view}.html', width, pathlib.Path(t))
            css += [f'{s}{{{body}}}' for sel, body in page['css'] if (s := scope(sel, f'#f{n}'))]
            markup = re.sub(r'src="\.\./source/img/([^"]+)"', image, page['html'])
            markup = markup.replace('min-height: 100vh', f'min-height: {height}px').replace('position: sticky', 'position: relative')
            markup = re.sub(r'(<svg[^>]*>)(.*?)</svg>', draw_at_size, markup, flags=re.S)
            bg = '#0B1F3A' if name == 'search' else '#F6F7F9'
            frames.append(f'<div class="frame" id="f{n}" style="width:{width}px;background:{bg};overflow:hidden;flex:none">{markup}</div>')
            print(n, name, view)

doc = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Fictional University</title><style>\n'
       + fonts() + '\nbody{margin:0;display:flex;align-items:flex-start;gap:80px;width:max-content}\n'
       + '\n'.join(css) + '\n</style></head><body>\n' + '\n'.join(frames) + '\n</body></html>')
(here / 'figma-import.html').write_text(doc, encoding='utf-8')
print('size', len(doc))
