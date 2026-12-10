"""Shared by both build scripts: mobile menu, and mobile layout on narrow windows."""
COPY = [  # developer notes in the canvas -> placeholders
    ('Portrait · professorPortrait', '[PORTRAIT]'),
    ('Google Map · ACF map_location', '[MAP]'),
    ('This block renders the ACF field <strong>main_body_content</strong>. Give each program a short overview', 'Give each program a short overview'),
    ('Give each program a short overview of what students study, the kind of work they do and where it can lead.', '[PROGRAM OVERVIEW: what students study, the kind of work they do and where it can lead.]'),
    ('Long-form content keeps a comfortable 68-character measure so it reads easily on any screen.', '[SECOND PARAGRAPH]'),
    ('Page banner subtitle — set per program with the pageBanner() subtitle field.', '[PROGRAM SUBTITLE]'),
    ('The professor&#39;s bio comes from the post content. Write a few sentences about their research, their teaching style and what students can expect in class.', '[PROFESSOR BIO: research, teaching style and what students can expect in class.]'),
    ('A second paragraph can cover office hours, publications or a favourite course.', '[OFFICE HOURS AND PUBLICATIONS]'),
    ('Event excerpt goes here, one or two lines long.', '[EVENT SUMMARY]'),
    ('A past event, kept for reference on the Past Events page.', '[EVENT SUMMARY]'),
    ('A short excerpt of the post, trimmed to about eighteen words, then a read-more link.', '[POST EXCERPT]'),
]


def clean(text):
    for old, new in COPY:
        text = text.replace(old, new)
    return text


def snippet(view):
    links = ''.join(f'<a href="{h}">{t}</a>' for t, h in [
        ('About', '#'), ('Programs', f'programs-{view}.html'), ('Events', f'events-{view}.html'),
        ('Campuses', f'campuses-{view}.html'), ('Blog', '#')])
    return """<style>
/* 44px touch targets and small-screen fixes */
.m header .bar>a:first-child,.m footer a,.m nav[aria-label=Breadcrumb] a{display:inline-flex;align-items:center;min-height:44px}
.m a:has(>.arrow):not([class]),.m a[href^="events-"]:not([class]):has(>.arrow),.m a[href="#"]:not([class]):has(>.arrow){display:inline-flex;align-items:center;gap:4px;min-height:44px}
.m .dot{position:relative}.m .dot::after{content:"";position:absolute;inset:-18px -4px}
.m button[style*="height: 40px"]{height:44px!important}
#root.m a[style*="padding: 10px"]{display:flex!important;align-items:center;min-height:44px;box-sizing:border-box}
#root.m input[style*="font-size: 56px"]{min-height:44px}
#root.m a[style*="padding: 10px 16px"]{display:inline-flex!important}
.m a[style*="padding: 12px 20px; border-radius: 999px"]{min-height:44px;box-sizing:border-box}
.m .sec>div[style*="520px"]>div:first-child{flex-wrap:wrap;column-gap:12px}
.m article>a[style*="padding: 20px"]{flex-wrap:wrap;gap:12px!important}
.m div[style*="translate(-50%%, -100%%)"]:first-of-type>div[style*="nowrap"]{margin-left:32px}
.m footer{margin-top:56px!important}
.m footer>div{padding-left:16px!important;padding-right:16px!important;gap:32px!important}
.m footer>div>div{flex:1 1 100%%!important}
.m nav[aria-label=Breadcrumb]{align-items:center}
#mnav{display:none}
.m #mnav.open{display:flex;flex-direction:column;padding:8px 16px 20px;border-top:1px solid #E2E6EC;background:#F6F7F9;font:500 17px Inter,sans-serif}
#mnav a{display:flex;align-items:center;min-height:48px;color:#0B1F3A;text-decoration:none;border-bottom:1px solid #EEF1F5}
#mnav a.btn{justify-content:center;border:1px solid #D5DBE3;border-radius:999px;margin-top:12px;font-weight:600;font-size:15px}
#mnav a.accent{background:#F4D35E;border-color:#F4D35E}
@media (max-width:760px){.m{width:auto!important}}
</style>
<script>
(function(){
const LINKS='%s',VIEW='%s',mq=matchMedia('(max-width:760px)');
function layout(){const w=document.getElementById('root')||document.body.firstElementChild;w.classList.toggle('m',VIEW==='mobile'||mq.matches)}
mq.addEventListener('change',layout);layout();
document.addEventListener('click',e=>{
  const b=e.target.closest('.menu');if(!b)return;
  const head=b.closest('header');let n=head.querySelector('#mnav');
  if(!n){const notes=location.pathname.includes('notes-');
    head.insertAdjacentHTML('beforeend','<nav id="mnav" aria-label="Mobile">'+LINKS+(notes
      ?'<a class="btn accent" href="#">My notes</a><a class="btn" href="home-'+VIEW+'.html">Log out</a>'
      :'<a class="btn" href="notes-'+VIEW+'.html">Log in</a><a class="btn accent" href="#">Apply</a>')+'</nav>');
    n=head.querySelector('#mnav')}
  b.setAttribute('aria-expanded',n.classList.toggle('open'));
});
})();
</script>""" % (links, view)
