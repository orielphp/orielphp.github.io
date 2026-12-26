"""Builds the whole site into ../dist from page.html, the two stylesheets, beaver.py and static/. Run: python3 src/build.py"""
import sys; sys.dont_write_bytecode=True
import re,html,itertools,pathlib,shutil
from urllib.parse import quote
import beaver
SITE='https://orielphp.github.io/' # the public address, with its closing slash
HERE=pathlib.Path(__file__).resolve().parent; OUT=HERE.parent/'dist'
PROMPT="Set up Oriel in this Laravel application. First read https://oriel.mintlify.site/introduction/installation.md and follow its requirements and installation steps in order. Then follow https://oriel.mintlify.site/introduction/getting-started.md to wire the renderer and serve the first page, and https://oriel.mintlify.site/introduction/ai.md to install the Oriel agent skills. If this application does not meet a requirement or a step fails, stop and tell me instead of working around it. When you finish, run `composer show oriel/oriel`, `npm ls @orielphp/vue3`, `npm run build` and `php artisan route:list`, and report whether both packages are listed, the build passed and the new page has a route."
def sentence(s):
    s=re.sub(r'(https://oriel\.mintlify\.site/introduction/)([\w-]+\.md)',r'<a href="\1\2">\1<wbr><b>\2</b></a>',s)
    return '<li>'+re.sub(r'`([^`]+)`',r'<code>`\1`</code>',s)+'</li>'
prompt='\n'.join(sentence(s) for s in re.split(r'(?<=\.) (?=[A-Z])',PROMPT))
assert ' '.join(html.unescape(re.sub('<[^>]+>','',prompt)).split())==PROMPT

def pond(n,x0,x1,d,m=150,front=False):
    """The ground is one line. It dips at x0, holds water, and climbs out at x1. y=0 is the ground, the water line is y=16.
    The front copy is the same water, half clear, laid over whatever floats in it. m is how far a bank reaches in."""
    m=min(m,(x1-x0)/3); basin=f'M{x0} 0C{x0+m*.5:.0f} 0 {x0+m*.35:.0f} {d} {x0+m:.0f} {d}H{x1-m:.0f}C{x1-m*.35:.0f} {d} {x1-m*.5:.0f} 0 {x1} 0'
    wave=f'M{x0-80} 16'+'q20-9 40 0t40 0'*((x1-x0+160)//80+1)
    body=wave+f'V{d+20}H{x0-80}Z'
    c=f'pc{n}{"f" if front else ""}'
    o=f'<svg class="art pond{" over" if front else ""}" viewBox="0 -4 1440 {d+12}" aria-hidden="true"><clipPath id="{c}"><path d="{basin}Z"/></clipPath><g clip-path="url(#{c})"><path class="wa drift" d="{body}"/>'
    w=740 if n=='w' else x1-x0
    if front:
        cur=''.join(f'<path class="wc" d="M{x1-w+w*a:.0f} {d*b:.0f}q10-6 20 0t20 0{"t20 0t20 0" if i%2 else ""}"/>' for i,(a,b) in enumerate(((.2,.55),(.42,.76),(.64,.5),(.76,.7))))
        o+=cur
    else: return o+'</g></svg>'
    def reed(x,k): return '<g class="reed">'+''.join(f'<path class="gr thin" d="M{x+dx*k} -2Q{x+dx*k} {-h*.6:.0f} {x+(dx+lean)*k} {-h}"/><rect class="d thin" x="{x+(dx+lean)*k-6}" y="{-h-26}" width="12" height="30" rx="6" transform="rotate({k*lean*.9:.0f} {x+(dx+lean)*k} {-h})"/>' for dx,h,lean in((0,52,-6),(20,34,8)))+f'{beaver.leaf(x-10*k,-3,-34*k,.95)}{beaver.leaf(x+30*k,-3,30*k,.8,1)}</g>'
    reeds='' if n in (1,'w') else reed(x0-46,-1)+reed(x1+44,1)
    return o+f'<path class="wl drift" d="{wave}"/></g><path class="gr" d="M-1400 0H{x0}{basin[len(f"M{x0} 0"):]}H2840"/>{reeds}</svg>'
def dip(x0,x1,d,m=150):
    """The clip for whatever floats in a pond: open air above the ground line and, below it, only the basin. In % of the pond's box, so it scales with it."""
    m=min(m,(x1-x0)/3); cub=lambda a,b,c,e,t:(1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*e
    side=[(cub(0,m*.5,m*.35,m,t/8),cub(0,0,d,d,t/8)) for t in range(9)]
    pts=[(-1440,-900),(2880,-900),(2880,0)]+[(x1-x,y) for x,y in side]+[(x0+x,y) for x,y in side[::-1]]+[(-1440,0)]
    return 'polygon('+','.join(f'{x/14.4:.2f}% {(y+4)/(d+12)*100:.1f}%' for x,y in pts)+')'
def shore(d,m):
    """A left bank on its own, its top at x=0, that covers the pond behind it."""
    c=f'0C{m*.5:.0f} 0 {m*.35:.0f} {d} {m} {d}'
    return f'<svg class="art pond shore" viewBox="0 -4 1440 {d+12}" aria-hidden="true"><path fill="#fff" d="M-3000 0H{c}v10H-3000Z"/><path class="gr" d="M-3000 0H{c}"/></svg>'
def lodge():
    """Logs stacked by length, sawn ends and chewed ends taking turns on each side."""
    o=''
    for i,(x,w) in enumerate(((140,214),(92,298),(48,384),(18,444),(-4,488))):
        k=.84; at=f'translate({x} {4+i*48}) scale({k})' if i%2 else f'translate({x+w} {4+i*48}) scale(-{k} {k})'
        o+=f'<g transform="{at}">{beaver.log(w/k,sw=5/k)}{beaver.knot(w/k*(.3 if i%2 else .74),32)}</g>'
    return f'<svg class="art mound" viewBox="0 0 480 246" aria-hidden="true">{o}{beaver.leaf(62,102,-28,.6)}{beaver.leaf(70,102,24,.7,1)}<path class="k" d="M188 249V190a52 52 0 0 1 104 0V249Z"/></svg>'
def trunk():
    twigs=(('M88 190C74 130 34 116 16 62',20),('M96 226C126 150 164 136 178 84',22),('M34 102C18 98 8 98 -6 86',10),('M150 138C168 140 182 134 196 138',10))
    fans=((14,66,-14,1.15,5),(180,88,16,1.15,5),(92,20,0,1.25,5),(-8,88,-62,.9,3),(198,138,74,.9,3),(52,124,-40,.8,2),(146,150,34,.8,2))
    lv=''
    for x,y,t,s,n in fans:
        for q in sorted(range(n),key=lambda q:-abs(q-(n-1)/2)): lv+=beaver.leaf(x,y,t+(q-(n-1)/2)*38,s*(1 if q%2==0 else .86),q%2)
    return ('<svg class="art trunk" viewBox="0 0 190 520" aria-hidden="true">'+''.join(f'<path class="lo" stroke-width="{w+10}" d="{d}"/>' for d,w in twigs)+''.join(f'<path class="lb" stroke-width="{w}" d="{d}"/>' for d,w in twigs)
     +'<path class="b" d="M52 300L72 26a20 20 0 0 1 40 0L132 300Z"/><path class="b" d="M50 398H138L148 518H40Z"/><path class="cu" d="M52 300H132L104 340V356L138 398H50L84 356V340Z"/><path class="rg" d="M80 312l14 24M104 312l-8 20M84 384l10-20M108 384l-8-18"/><path class="l" d="M80 130L74 260M108 190L112 262M72 436L68 498M114 428L118 474"/>'+lv+'</svg>')
def uri(box,body): return "url('data:image/svg+xml,"+quote(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}"><style>{fav}</style>{body}</svg>',safe="/=:,;()# ").replace('#','%23')+"')"
SORT='<svg class="ico sort" aria-hidden="true"><use href="#i-sort"/></svg>'
SPARK='<svg class="spark" viewBox="0 0 120 28" preserveAspectRatio="none" aria-hidden="true"><path class="sf" d="M0 22C12 18 14 15 24 15S38 20 48 19S62 4 74 4S88 14 96 13S110 12 120 19V28H0Z"/><path class="sl" d="M0 22C12 18 14 15 24 15S38 20 48 19S62 4 74 4S88 14 96 13S110 12 120 19"/></svg>'
STAT=f'<p class="muted">Tasks done</p><p class="n">7</p><p class="d">10 still open <svg class="ico" aria-hidden="true"><use href="#i-up"/></svg></p>{SPARK}'
CHART='<div class="chart" role="img" aria-label="Bar chart: 3, 5, 4, 8, 6 and 9 projects from May to October"><span class="ax">'+''.join(f'<i style="--y:{v}">{v}</i>' for v in (0,2,4,6,8))+'</span>'+''.join(f'<b style="--v:{v}"><span>{m}</span></b>' for v,m in zip((3,5,4,8,6,9),'May Jun Jul Aug Sep Oct'.split()))+'</div>'
PAW='<svg class="bv" viewBox="-17 -19 34 38" aria-hidden="true"><path class="d" d="M-14 -8V6a14 14 0 0 0 28 0V-8a8 8 0 0 0-8-8H-6a8 8 0 0 0-8 8Z"/><path class="h" d="M-5 5v8M5 5v8"/></svg>'
PONDS=(('w',-3000,660,116,95),(1,30,970,116),(2,270,1170,118),(3,450,1330,120),('n',425,1015,118),('m',425,1015,118))
s=(HERE/'page.html').read_text('utf-8')
# Every period is a multiple of 2.2s and every beaver owns its own moment in it, so no two in a section blink together.
turn=itertools.count()
def blinking(m):
    v=beaver.pose(m[1])
    if 'class="eye"' not in v: return v
    n=next(turn); t=(4.4,6.6)[n%2]
    return v.replace('<svg',f'<svg style="--bt:{t}s;--bd:-{n*4%9*2.2/9+t*.02:.2f}s"',1)
s=re.sub(r'\{\{b:(\w+)\}\}',blinking,s)
REP={'site':SITE,'docs':'https://oriel.mintlify.site','ghv':'https://github.com/orielphp/vue3','gh':'https://github.com/orielphp/oriel','sort':SORT,'chart':CHART,'prompt':prompt,'stat':STAT,'lodge':lodge(),'trunk':trunk(),'paw':PAW}
for p in PONDS: REP[f'pond{p[0]}']=pond(*p); REP[f'pond{p[0]}f']=pond(*p,front=True)
REP|={'shore':shore(116,95),**{f'dip{p[0]}':dip(*p[1:]) for p in PONDS}}
for a,b in REP.items(): s=s.replace('{{%s}}'%a,b)
assert '{{' not in s
shutil.copytree(HERE/'static',OUT,dirs_exist_ok=True); (OUT/'.nojekyll').touch()
(OUT/'index.html').write_text(s,'utf-8')
art=(HERE/'art.css').read_text('utf-8'); css=(HERE/'site.css').read_text('utf-8')
vals=dict(re.findall(r'--(\w+):([^;]+);',css)); fav=re.sub(r'var\(--(\w+)\)',lambda m:vals[m[1]],art)
# The HTML logs are the same drawing in three pieces: a sawn end, bark that repeats, and a chewed or a plain end.
L=beaver.log(420,sw=5.6,text=True); P=beaver.log(420,chew=False,sw=5.6,text=True)
for k,v in {'log-l':uri('0 0 44 60',L),'log-m':uri('80 0 222 60',L),'log-r':uri('354 0 66 60',L),'log-p':uri('354 0 66 60',P),
  'sprig':uri('-26 -53 72 63',f'<path class="wo" style="stroke-width:5" d="M0 10L4-10H16L20 10Z"/>'+beaver.leaf(6,-8,-30,.8)+beaver.leaf(14,-8,34,.95,1))}.items(): css=css.replace('{{%s}}'%k,v)
assert '{{' not in css
(OUT/'styles.css').write_text(css.replace('/*art*/',art),'utf-8')
(OUT/'favicon.svg').write_text(beaver.pose('mark').replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"',1).replace('aria-hidden="true">','><style>'+fav+'</style>',1),'utf-8')
print('built',OUT.name)
