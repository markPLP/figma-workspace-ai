"""Builds plain HTML drafts (desktop + mobile) from the canvas snapshot in ../source/."""
import re, pathlib
from menu import snippet, clean

here = pathlib.Path(__file__).parent
src = (here / '../source/Main.dc.html').read_text(encoding='utf-8')
src = clean(src)
head = re.search(r'<helmet>(.*?)</helmet>', src, re.S).group(1)
body = re.search(r'</helmet>(.*?)</x-dc>', src, re.S).group(1)

for blob, name in {'5dcd73a2': 'library-hero', 'fbf592e5': 'bus', '68fabda8': 'apples', '3451beb7': 'bread'}.items():
    body = re.sub(r'/_blob/%s\w+' % blob, f'../source/img/{name}.jpg', body)

# slider: the canvas template becomes static markup plus a little script
body = re.sub(r'<sc-if value="\{\{s(\d)\}\}"[^>]*>(<img )(.*?)</sc-if>',
              lambda m: f'{m[2]}data-slide="{m[1]}" {"" if m[1] == "0" else "hidden "}{m[3]}', body, flags=re.S)
dots = ''.join(f'<button class="dot{" on" if i == 0 else ""}" aria-label="Show slide {i+1}"></button>' for i in range(3))
body = re.sub(r'<sc-for .*?</sc-for>', dots, body, flags=re.S)
for old, new in {'onClick="{{prev}}"': 'id="prev"', 'onClick="{{next}}"': 'id="next"', '{{num}}': '<span id="num">1</span>',
                 '{{slide.kicker}}': 'Transportation', '{{slide.title}}': 'Free transportation',
                 '{{slide.body}}': 'All students get a free unlimited bus card.',
                 '{{slide.cta1}}': 'Learn more', '{{slide.cta2}}': 'Bus routes'}.items():
    body = body.replace(old, new)

# class + component hooks for the mobile overrides
def hook(marker, attrs, count=1):
    global body
    assert marker in body, marker
    body = body.replace(marker, f'{attrs} {marker}', count)

hook('style="position: sticky;', 'data-ds="Header"')
hook('style="max-width: 1280px; margin: 0 auto; padding: 16px 32px;', 'class="bar"')
hook('aria-label="Main"', 'class="mainnav"')
hook('style="display: flex; gap: 8px; align-items: center">\n      <a href="Search', 'class="actions"')
body = body.replace('>Log in</a>', ' class="deskonly">Log in</a>').replace('>Apply</a>\n    </div>',
    ' class="deskonly">Apply</a>\n      <button class="menu" aria-label="Menu">'
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"></path></svg></button>\n    </div>', 1)
hook('style="padding: 16px">', 'class="herowrap"')
hook('style="position: relative; border-radius: 32px;', 'class="hero" data-ds="Hero"')
hook('style="position: relative; max-width: 1280px; width: 100%; box-sizing: border-box; margin: 0 auto; padding: 120px', 'class="herobody"')
hook('style="flex: 1 1 600px;', 'class="col"')
hook('style="flex: 1 1 360px;', 'class="col"')
hook('style="display: flex; gap: 8px; background: #fff;', 'class="search" data-ds="Search bar"')
hook('aria-label="I am a"', 'class="paths" data-ds="Audience pathways"')
body = body.replace('style="max-width: 1280px; margin: 0 auto; padding: 96px', 'class="sec" style="max-width: 1280px; margin: 0 auto; padding: 96px')
body = body.replace('style="max-width: 1280px; margin: 96px auto 0;', 'class="sec band" style="max-width: 1280px; margin: 96px auto 0;')
hook('style="position: relative; border-radius: 28px;', 'data-ds="Slider"')
hook('style="position: absolute; left: 0; top: 0; bottom: 0;', 'class="slidebody"')
body = body.replace('flex: 1 1 520px;', 'flex: 1 1 520px; box-sizing: border-box;')
hook('style="background: #0B1F3A; color: #fff; border-radius: 32px;', 'class="programs"')
hook('style="margin-top: 112px;', 'data-ds="Footer"')

css = """<style>
body{margin:0} [hidden]{display:none} .menu{display:none}
.dot{width:8px;height:8px;border-radius:999px;border:0;padding:0;cursor:pointer;background:rgba(255,255,255,.45)}
.dot.on{width:28px;background:#F4D35E}
.m{width:375px;margin:0 auto;overflow-x:hidden}
.m .bar{padding:10px 16px!important;gap:8px!important;flex-wrap:nowrap!important}
.m .bar>a{font-size:17px!important;flex:1}
.m .mainnav,.m .deskonly{display:none!important}
.m .menu{display:grid;place-items:center;width:44px;height:44px;border-radius:999px;border:1px solid #D5DBE3;background:none;color:#0B1F3A}
.m .herowrap{padding:8px!important}
.m .hero{min-height:0!important;border-radius:28px!important}
.m .herobody{padding:96px 20px 24px!important;gap:20px!important;flex-direction:column;align-items:stretch!important}
.m .col{flex:none!important}
.m h1{font-size:52px!important;line-height:.95!important}
.m .col p{font-size:16px!important}
.m .search{flex-wrap:wrap;border-radius:24px!important;padding:12px!important}
.m .search input{min-height:44px;width:0}
.m .search a{width:100%;text-align:center;box-sizing:border-box}
.m .paths{padding:0 20px 20px!important}
.m .paths>div{grid-template-columns:1fr!important}
.m .sec{padding-left:16px!important;padding-right:16px!important}
.m .sec:not(.band){padding-top:56px!important}
.m .band{margin-top:56px!important}
.m h2{font-size:32px!important;line-height:1.1!important}
.m [data-ds=Slider]{height:520px!important}
.m [data-ds=Slider]>div[aria-hidden]{background:linear-gradient(180deg,rgba(11,31,58,.3),rgba(11,31,58,.92) 70%)!important}
.m .slidebody{padding:24px!important;right:0}
.m h3{font-size:32px!important;line-height:1.1!important}
.m .sec>div[style*="520px"]{flex-basis:100%!important;padding:20px!important}
.m .sec>div[style*="520px"] h2{font-size:26px!important}
.m .programs{padding:32px 20px!important;border-radius:28px!important}
.m .programs div[style*="grid"]{grid-template-columns:1fr!important}
.m .programs a[style*="min-height"]{min-height:150px!important}
.m footer{margin-top:56px!important}
.m footer>div{padding-left:16px!important;padding-right:16px!important;gap:32px!important}
.m footer>div>div{flex:1 1 100%!important}
</style>"""

js = """<script>
const S=[['Transportation','Free transportation','All students get a free unlimited bus card.','Learn more','Bus routes'],
['Wellbeing','An apple a day','Our dentistry program recommends eating apples.','Dentistry','Health center'],
['Dining','Free food','Fictional University offers lunch plans for those in need.','Meal plans','Apply']];
let i=0;const box=document.querySelector('.slidebody'),dots=[...document.querySelectorAll('.dot')];
function show(k){i=(k+3)%3;document.querySelectorAll('[data-slide]').forEach(e=>e.hidden=+e.dataset.slide!==i);
dots.forEach((d,n)=>d.classList.toggle('on',n===i));document.getElementById('num').textContent=i+1;
[box.querySelector('h3').previousElementSibling,box.querySelector('h3'),box.querySelector('h3').nextElementSibling,...box.querySelectorAll('a')].forEach((e,n)=>e.textContent=S[i][n]);}
document.getElementById('prev').onclick=()=>show(i-1);document.getElementById('next').onclick=()=>show(i+1);
dots.forEach((d,n)=>d.onclick=()=>show(n));
</script>"""

# photo on each program card (CC0 / public domain, see ../refs/refs.md)
for name, alt in {'Biology': 'Hand adjusting a microscope', 'Math': 'Wooden abacus', 'English': 'Open book',
                  'Chemistry': 'Row of laboratory flasks'}.items():
    pat = r'(<a href="[^"]*" class="lift" style="padding: 28px; border-radius: 20px;[^>]*>)((?:(?!</a>).)*>%s</span>)' % name
    img = (f'<img src="../source/img/program-{name.lower()}.jpg" alt="{alt}" style="display: block; width: calc(100% + 56px); '
           'height: 160px; object-fit: cover; margin: -28px -28px 8px">')
    body, n = re.subn(pat, lambda m: m[1].replace('lift"', 'lift" data-ds="Program card"').replace('border-radius: 20px;', 'border-radius: 20px; overflow: hidden; gap: 12px;') + img + m[2], body, flags=re.S)
    assert n == 1, name

LINKS = {'Main': 'home', 'Programs': 'programs', 'Program': 'program', 'Events': 'events', 'Campus': 'campuses', 'Search': 'search', 'Notes': 'notes'}
for view, cls in (('desktop', ''), ('mobile', 'm')):
    linked = re.sub(r'href="(\w+)\.dc\.html"', lambda m: f'href="{LINKS[m[1]]}-{view}.html"', body)
    page = (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>Home — {view}</title>\n{head}{css}\n</head>\n<body>\n<div class="{cls}">{linked}</div>\n{js}\n{snippet(view)}</body>\n</html>\n')
    assert '{{' not in body and '<sc-' not in body
    (here / f'home-{view}.html').write_text(page, encoding='utf-8')
print('ok')
