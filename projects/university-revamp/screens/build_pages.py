"""Builds the seven non-home drafts (desktop + mobile) from ../source/. A tiny runtime renders
the canvas template syntax in the browser, so filters, tabs and toggles keep working."""
import re, pathlib
from menu import snippet, clean

here = pathlib.Path(__file__).parent
SCREENS = {'Programs': 'programs', 'Program': 'program', 'Professor': 'professor', 'Events': 'events',
           'Campus': 'campuses', 'Search': 'search', 'Notes': 'notes'}
LINKS = {'Main': 'home', **SCREENS}

RUNTIME = r"""
class DCLogic{constructor(p){this.props=p||{}}setState(s){Object.assign(this.state,s);draw()}}
const look=(s,p)=>p.split('.').reduce((o,k)=>o==null?o:o[k],s);
const fill=(t,s)=>t.replace(/\{\{\s*([\w.]+)\s*\}\}/g,(_,p)=>look(s,p)??'');
function walk(node,s){
  if(node.nodeType===3){node.textContent=fill(node.textContent,s);return}
  if(node.nodeType!==1&&node.nodeType!==11)return;
  const tag=node.localName;
  if(tag==='sc-for'||tag==='sc-if'){
    const v=look(s,node.getAttribute(tag==='sc-for'?'list':'value').replace(/[{}\s]/g,''));
    const rows=tag==='sc-for'?v.map(x=>({...s,[node.getAttribute('as')]:x})):(v?[s]:[]);
    for(const r of rows){const f=document.createDocumentFragment();node.childNodes.forEach(c=>f.append(c.cloneNode(true)));[...f.childNodes].forEach(c=>walk(c,r));node.before(f)}
    node.remove();return}
  for(const a of [...(node.attributes||[])]){
    if(!a.value.includes('{{'))continue;
    if(a.name.startsWith('on')){const fn=look(s,a.value.replace(/[{}\s]/g,''));node.removeAttribute(a.name);
      node.addEventListener(a.name==='onchange'?'input':a.name.slice(2),fn)}
    else node.setAttribute(a.name,fill(a.value,s))}
  [...node.childNodes].forEach(c=>walk(c,s))}
"""

DRAW = r"""
const logic=new Component({});
function draw(){
  const root=document.getElementById('root'),el=document.activeElement,id=el&&el.id,at=el&&el.selectionStart;
  const f=document.getElementById('tpl').content.cloneNode(true);const s=logic.renderVals();
  [...f.childNodes].forEach(c=>walk(c,s));root.replaceChildren(f);
  const bar=root.querySelector('header>div');
  if(bar){bar.classList.add('bar');bar.insertAdjacentHTML('beforeend','<button class="menu" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"></path></svg></button>')}
  if(id){const n=document.getElementById(id);n.focus();if(at!=null)n.setSelectionRange(at,at)}}
draw();
"""

CSS = """<style>
.menu{display:none}
.m{width:375px;margin:0 auto;overflow-x:hidden}
.m .bar{padding:10px 16px!important;gap:8px!important;flex-wrap:nowrap!important}
.m .bar>a:first-child{font-size:17px!important;flex:1}
.m .bar>nav,.m .bar>div{display:none!important}
.m .menu{display:grid;place-items:center;flex:none;width:44px;height:44px;border-radius:999px;border:1px solid #D5DBE3;background:none;color:#0B1F3A}
.m section{padding-left:16px!important;padding-right:16px!important}
.m section[style*="96px"]{padding-bottom:56px!important}
.m section[style*="64px 32px"],.m section[style*="56px 32px"]{padding-top:32px!important}
.m [style*="padding: 56px;"],.m [style*="padding: 40px 48px"]{padding:32px 20px!important}
.m [style*="flex: 1 1"],.m [style*="flex: 999"]{flex-basis:100%!important;max-width:100%!important;box-sizing:border-box}
.m [style*="grid-template-columns: repeat(auto"]{grid-template-columns:minmax(0,1fr)!important}
.m h1{font-size:40px!important;line-height:1!important}
.m h2{font-size:26px!important;line-height:1.15!important}
.m [style*="font-size: 34px"]{font-size:28px!important}
.m [style*="font-size: 26px"]{font-size:18px!important}
.m [style*="font-size: 19px"],.m [style*="font-size: 18px; line-height"]{font-size:16px!important;line-height:1.55!important}
.m [style*="min-height: 560px"]{min-height:360px!important}
.m form[style*="border-radius: 999px"]{height:60px}
.m input[style*="font-size: 56px"]{font-size:24px!important;width:0}
.m #root>div>div[style*="padding: 32px"]{padding:16px!important}
.m [style*="height: 96px"]{height:56px!important}
.m div:has(>[style*="min-width: 140px"]){width:100%;display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px!important}
.m [style*="min-width: 140px"]{min-width:0!important;padding:14px 12px!important}
.m [style*="min-width: 140px"]>div:last-child{font-size:22px!important;white-space:nowrap}
.m a>span[aria-hidden][style*="width: 48px"]{display:none!important}
</style>"""

FOOTER = re.search(r'<footer.*?</footer>', (here / '../source/Main.dc.html').read_text(encoding='utf-8'), re.S).group(0)

for name, slug in SCREENS.items():
    src = clean((here / f'../source/{name}.dc.html').read_text(encoding='utf-8'))
    head = re.search(r'<helmet>(.*?)</helmet>', src, re.S).group(1)
    body = re.search(r'</helmet>(.*?)</x-dc>', src, re.S).group(1)
    if name != 'Search':
        i = body.rindex('</div>')
        body = body[:i] + FOOTER + body[i:]
    logic = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', src, re.S).group(1)
    for view, cls in (('desktop', ''), ('mobile', 'm')):
        tpl = re.sub(r'href="(\w+)\.dc\.html"', lambda m: f'href="{LINKS[m[1]]}-{view}.html"', body)
        page = (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f'<title>{slug.title()} — {view}</title>\n{head}{CSS}\n</head>\n<body>\n'
                f'<div id="root" class="{cls}"></div>\n<template id="tpl">{tpl}</template>\n'
                f'<script>{RUNTIME}{logic}{DRAW}</script>\n{snippet(view)}</body>\n</html>\n')
        (here / f'{slug}-{view}.html').write_text(page, encoding='utf-8')
print('ok')
