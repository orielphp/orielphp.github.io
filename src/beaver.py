"""The Oriel beaver. Brown body, deep brown tail and feet, cream muzzle and teeth, one bark outline (W) on everything.
Two heads: `head` seen from the front, `profile` seen from the side, facing right."""
import re
W=5
def tag(v,body,cls='',extra=''): return f'<svg class="bv {cls}" viewBox="{v}" aria-hidden="true"{extra}>{body}</svg>'
def eye(x,y,mode='open',px=0,py=0,s=1):
    if mode=='open': return f'<g class="eye" style="transform-origin:{x:.1f}px {y:.1f}px"><ellipse class="k" cx="{x:.1f}" cy="{y:.1f}" rx="{7.5*s}" ry="{8.5*s}"/><circle class="w" cx="{x+2.4*s+px:.1f}" cy="{y-3*s+py:.1f}" r="{2.8*s}"/></g>'
    return f'<path class="l" d="M{x-9:.1f} {y:.1f}q9 {dict(shut=8,glad=-10)[mode]} 18 0"/>'
def ear(x,y): return f'<circle class="b" cx="{x}" cy="{y}" r="14"/><circle class="k" cx="{x}" cy="{y+1}" r="5.500"/>'
def head(x,y,look=0,down=0,rot=0,s=1,eyes='open'):
    lx=look*13; ly=down*7
    return (f'<g class="hd" style="transform-origin:{x}px {y+50*s}px"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
     +ear(-46,-42)+ear(46,-42)+'<path class="b" d="M-64 14C-64-34-38-60 0-60S64-34 64 14C64 48 38 68 0 68S-64 48-64 14Z"/>'
     +''.join(eye(d*(26-abs(look)*2)+lx*1.15,-14+ly,eyes,look*1.2) for d in(-1,1))
     +f'<g transform="translate({lx*1.7:.1f} {ly:.1f})"><path class="t" d="M-13 30H13V54a5 5 0 0 1-5 5H-8a5 5 0 0 1-5-5Z"/><path class="ts" d="M0 36V58"/>'
     '<path class="c" d="M-35 20a18 18 0 0 1 35-6a18 18 0 0 1 35 6c0 13-8 21-18 21-8 0-14-4-17-10-3 6-9 10-17 10-10 0-18-8-18-21Z"/><path class="l" d="M0 16V29C-3 36-9 40-17 40M0 29C3 36 9 40 17 40"/>'
     '<path class="k" d="M-15 4C-15-3-7-6 0-6S15-3 15 4C15 12 5 18 0 18S-15 12-15 4Z"/><path class="g" d="M-7 0q5-3 10-1"/></g></g></g>')
def profile(x,y,rot=0,s=1,eyes='open',cls='hd'):
    return (f'<g class="{cls}" style="transform-origin:{x-30}px {y+30}px"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
     # skull and lower jaw, then the teeth, then the upper lip over their roots: they hang from the front of the mouth
     '<path class="b" d="M-62 26C-66-20-44-58-4-60C24-61 42-52 52-36C66-38 80-32 88-20C95-8 94 8 84 17L56 24C58 38 50 50 34 56C18 62 2 63-14 62C-42 60-59 48-62 26Z"/>'
     '<path class="t" d="M61 12H82V35a5 5 0 0 1-5 5H66a5 5 0 0 1-5-5Z"/><path class="ts" d="M72 26V38"/>'
     '<path class="c" d="M46-17C60-25 78-23 86-13C92-4 91 8 83 15C72 23 56 23 45 18C28 11 28-8 46-17Z"/><path class="l" d="M83 16C74 24 59 24 47 18C41 15 37 10 36 4"/>'
     '<path class="k" d="M66-33C78-41 97-33 97-19C97-8 86-5 78-11C70-17 58-27 66-33Z"/><path class="g" d="M77-29q7-1 11 5"/>'+eye(26,-22,eyes)+ear(-34,-46)+'</g></g>')
def tail(x,y,rot=0,s=1,cls='tl'):
    """The paddle. Its scales are a table."""
    shape='M-8-13C18-13 28-32 70-34C130-37 178-29 178 0S130 37 70 34C28 32 18 13-8 13Z'
    g=''.join(f'<path class="h" d="M{a}-24Q{a+6} 0 {a} 24"/>' for a in(64,92,120,148))+'<path class="h" d="M44-9Q110-13 164-9M44 9Q110 13 164 9"/>'
    return f'<g class="{cls}" style="transform-origin:{x}px {y}px"><g transform="translate({x} {y}) rotate({rot}) scale({s})"><path class="d" d="{shape}"/>{g}</g></g>'
def paw(x,y,t): return f'<g transform="translate({x} {y}) rotate({t})"><path class="d" d="M-14 8V-6a14 14 0 0 1 28 0V8a8 8 0 0 1-8 8H-6a8 8 0 0 1-8-8Z"/><path class="h" d="M-5-13v8M5-13v8"/></g>'
def limb(d,w=26,cls='',end=None,fill='b',st=''):
    """A thick stroke with the outline; a disc opens the outline at the shoulder. `end`=(x,y,angle) adds a paw."""
    x,y=re.match(r'M([-\d.]+) ([-\d.]+)',d).groups(); p=''
    if end: p=paw(*end)
    return f'<g class="{cls}" style="{st}"><path d="{d}" class="lo" stroke-width="{w+2*W}"/><path d="{d}" class="l{fill}" stroke-width="{w}"/><circle class="f{fill}" cx="{x}" cy="{y}" r="{w/2+W+1}"/>{p}</g>'
def foot(x,y,f=1):
    """A webbed foot from the side, flat on the ground, toes towards f."""
    return f'<g transform="translate({x} {y}) scale({f} 1)"><path class="d" d="M-22 0V-8C-22-20-10-24 2-22C20-20 40-14 42-3Q42 0 38 0Z"/><path class="h" d="M22-10l6 7M10-13l4 8"/></g>'
def log(w,cut=True,chew=True,sw=W,stub=0,text=False):
    """A log on its side, 60 high, x from 0 to w. Left: a sawn face with rings. Right: chewed to a blunt point, or bark to the end. `text` keeps the grain clear of a label."""
    st=f'style="stroke-width:{sw:.1f}"'; a=20 if cut else 3; e=w-44 if chew else w-14
    o=''
    if stub: o+=f'<path class="wo" {st} d="M{stub} 8L{stub+7}-15H{stub+21}L{stub+24} 8Z"/><ellipse class="cu" {st} cx="{stub+14}" cy="-15" rx="8" ry="4.500"/>'
    if chew: o+=(f'<path class="cu" {st} d="M{e-10} 5H{e+6}Q{e+12} 13 {e+20} 11Q{e+24} 20 {w-9} 19Q{w-2} 25 {w-6} 31Q{w-3} 38 {w-11} 41Q{e+24} 40 {e+19} 49Q{e+11} 48 {e+5} 55H{e-10}Z"/>'
       f'<path class="rg" d="M{e+8} 21q7 4 13 2M{e+5} 32q10 3 20-1M{e+8} 42q6-3 11-1"/>')
    edge=f'Q{e+9} 10 {e+1} 17Q{e+8} 25 {e-1} 31Q{e+6} 38 {e} 44Q{e+7} 51 {e-3} 57.500' if chew else f'Q{w-2} 6 {w-2} 30Q{w-2} 54 {e} 57.500'
    left='Q6 30 20 2.500' if cut else 'Q-3 30 3 2.500'
    o+=f'<path class="wo" {st} d="M{a} 2.500H{e}{edge}H{a}{left}Z"/>'
    o+=f'<path class="hi" d="M{a+22} 11H{e-16}"/>'
    x,n=a+30,0
    while x<e-52:
        o+=f'<path class="gn" d="'+('' if text else f'M{x+n%3*9} 19q9-4 18 0t18 0')+f'M{x+22-n%2*14} {52 if text else 50}q8-4 16 0t16 0"/>'; x+=74; n+=1
    if cut: o+=f'<ellipse class="cu" {st} cx="20" cy="30" rx="17" ry="27.500"/><path class="rg" d="M20 13C27 13 31 20 31 30S27 47 20 47S9 40 9 30S13 13 20 13ZM20 22C23 22 25 25 25 30S23 38 20 38S15 35 15 30S17 22 20 22Z"/>'
    return o
def knot(x,y): return f'<path class="gn" d="M{x-13} {y}C{x-13} {y-10} {x+13} {y-10} {x+13} {y}S{x-13} {y+10} {x-13} {y}Z"/><circle class="k" cx="{x}" cy="{y}" r="3"/>'
def leaf(x,y,t,s=1,dark=0): return f'<g transform="translate({x} {y}) rotate({t}) scale({s})"><path class="lf{" l2" if dark else ""}" d="M0 2C-15-8-16-28 0-44C16-28 15-8 0 2Z"/><path class="lv" d="M0-4V-26"/></g>'
def sit():
    b='<path class="b" d="M58 156C58 100 90 74 124 74C172 74 206 118 206 176C206 214 190 238 160 238H86C64 238 54 214 58 156Z"/><path class="a" d="M66 160C66 134 80 118 94 116C104 150 108 196 96 226H88C70 224 63 200 66 160Z"/>'
    return tail(186,206,0,1)+b+foot(150,239,-1)+foot(94,239,-1)+limb('M124 158C110 180 94 186 76 182',24,end=(70,181,-86))+head(104,74,-.75,.2)
def lean():
    # front view behind an edge that crosses it at about y=307, looking down at what it holds: the body of `wave`. The arms are drawn by the page.
    return '<path class="b" d="M30 262C24 180 56 126 110 126S196 180 190 262C186 322 164 348 110 348S34 322 30 262Z"/><path class="a" d="M65 252C65 212 82 170 110 170S155 212 155 252C155 281 138 294 110 294S65 281 65 252Z"/>'+head(110,84,0,1.1)
def swim():
    # profile, pushing right; the water line is y=112
    return (f'{tail(48,104,180,.8)}<path class="b" d="M22 124C34 80 84 62 146 66C196 68 236 88 236 122C236 152 196 164 138 164C76 164 30 152 22 124Z"/>{profile(206,56,-4)}'
      +limb('M174 132C206 146 248 140 274 124',24,end=(281,121,70)))
def peek(): return '<path class="b" d="M14 160C14 116 44 100 90 100S166 116 166 160Z"/>'+head(90,72,-.3,.8)
def wave():
    b='<path class="b" d="M44 250C32 168 58 124 112 124S192 168 180 250C176 284 156 298 112 298S48 284 44 250Z"/><path class="a" d="M70 246C64 190 80 160 112 160S160 190 154 246C152 272 138 284 112 284S72 272 70 246Z"/>'
    return (tail(160,266,-16,.86)+b+foot(86,300,-1)+foot(138,300)+limb('M60 176C44 200 40 224 46 246',25,end=(47,250,176))
     +limb('M164 176C198 172 222 146 226 104',25,'arm',(227,98,6),'b','transform-origin:166px 176px')+head(112,86,.1,0,-4,1,'glad'))
def walk(load='case'):
    # upright, facing right, mid stride
    legs=foot(54,302)+foot(150,302)
    far=limb('M150 190C170 206 184 214 200 214',22,end=(204,214,90),fill='d')
    body='<path class="b" d="M40 226C36 158 66 116 118 116C168 116 192 158 186 218C182 264 160 288 114 288S44 270 40 226Z"/><path class="a" d="M176 184C186 222 172 264 138 276C124 262 124 206 140 176C152 164 170 164 178 178Z"/>'
    if load=='case':
        c='<path class="ho" d="M196 236V220H228V236"/><rect class="wd" x="170" y="236" width="84" height="54" rx="9"/><path class="l" d="M190 238V288M234 238V288"/>'
        near=limb('M112 180C132 208 164 218 204 216',24,end=(212,215,92)); extra=c
        order=tail(60,262,166,.86)+legs+body+profile(134,86,2)+extra+near
    else:
        # over the near shoulder: body, far paw, head, stick, near paw. Both paws close on the stick in front of the chest.
        lg=f'<g transform="translate(262 252) rotate(25) scale(-.72 .72)"><g transform="translate(0 -30)">{log(430,sw=W/.72,stub=0)}{knot(190,31)}</g></g>'
        order=tail(60,262,166,.86)+legs+body+limb('M176 216C192 210 206 208 222 212',22,end=(231,214,112),fill='d')+profile(146,76,-2)+limb('M100 206C112 238 142 250 170 232',25)+lg+paw(178,214,26)
    return order
def gnaw():
    # profile, upright, facing right; the trunk stands at x=300
    b='<path class="b" d="M58 222C52 150 84 112 136 112C184 112 206 150 202 214C200 262 178 292 130 292S62 268 58 222Z"/><path class="a" d="M192 176C206 220 194 270 154 284C140 266 138 206 154 174C166 162 184 164 192 176Z"/>'
    return tail(76,274,176,.86)+limb('M170 186C200 176 226 176 250 178',22,end=(254,178,90),fill='d')+b+foot(104,302)+foot(160,302)+profile(180,92,6)+limb('M124 196C156 226 206 230 246 222',24,end=(254,221,88))
def float_():
    # on its back, asleep, head up on the left; the water line is y=130
    sole=lambda x,y,t: f'<g transform="translate({x} {y}) rotate({t})"><path class="d" d="M-13 22C-18 6-27-6-27-22C-27-38-13-44 0-44S27-38 27-22C27-6 18 6 13 22Z"/><path class="h" d="M-9-36L-6-17M9-36L6-17"/></g>'
    return (tail(322,142,5,.86)+limb('M286 104C304 92 316 86 326 76',30)+sole(334,58,10)
     +limb('M150 100C160 74 186 62 214 74',24)
     +'<path class="b" d="M66 128C68 92 122 76 196 74C276 72 336 90 342 126C344 158 288 176 204 176C122 176 64 162 66 128Z"/><path class="a" d="M146 82C196 74 270 76 312 98C290 116 176 122 146 82Z"/>'
     +paw(232,84,100)+limb('M296 130C322 128 344 118 356 100',32)+sole(364,82,18)
     +limb('M132 122C150 142 184 134 206 108',25,end=(212,100,48))+head(98,64,.05,0,-10,1,'shut'))
def mark():
    # the face alone, features enlarged so they survive at 16px
    return ('<circle class="b" cx="-46" cy="-40" r="16"/><circle class="b" cx="46" cy="-40" r="16"/><path class="b" d="M-66 12C-66-36-40-62 0-62S66-36 66 12C66 50 40 70 0 70S-66 50-66 12Z"/>'
     '<circle class="k" cx="-29" cy="-18" r="10"/><circle class="k" cx="29" cy="-18" r="10"/><circle class="w" cx="-26" cy="-22" r="3.500"/><circle class="w" cx="32" cy="-22" r="3.500"/>'
     '<path class="t" d="M-17 28H17V56a6 6 0 0 1-6 6H-11a6 6 0 0 1-6-6Z"/><path class="ts" d="M0 38V60"/>'
     '<path class="c" d="M-43 20a22 22 0 0 1 43-7a22 22 0 0 1 43 7c0 15-10 24-22 24-10 0-17-5-21-12-4 7-11 12-21 12-12 0-22-9-22-24Z"/><path class="k" d="M-19 5C-19-4-9-7 0-7S19-4 19 5C19 15 6 22 0 22S-19 15-19 5Z"/>')
POSES={'sit':('20 -8 350 252',sit),'lean':('10 0 200 260',lean),'swim':('-104 -24 410 190',swim),'peek':('8 0 164 150',peek),'wave':('16 6 300 298',wave),
 'case':('-100 6 360 300',walk),'log':('-100 6 360 300',lambda:walk('log')),'gnaw':('-84 14 360 292',gnaw),'float':('0 -6 490 190',float_),'mark':('-70 -72 140 148',mark)}
def pose(n,cls=''): v,f=POSES[n]; return tag(v,f(),'bv-'+n+' '+cls)
if __name__=='__main__':
    import pathlib,sys
    css=(pathlib.Path(__file__).parent/'art.css').read_text()
    h=f'<style>:root{{--bark:#2e1b12;--brown:#a5683d;--deep:#6b3f25;--tan:#dcae7c;--cream:#fdf1df;--wood:#85522f;--leaf:oklch(72.3% .219 149.579);--leaf2:oklch(62.7% .194 149.214)}}body{{margin:20px;display:flex;flex-wrap:wrap;gap:24px;align-items:end;width:1400px}}{css}</style>'
    for n,w in dict(sit=400,lean=230,swim=440,peek=200,wave=330,case=400,log=400,gnaw=400,float=480,mark=200).items(): h+=pose(n).replace('<svg',f'<svg width="{w}"',1)
    h+=f'<svg class="art" width="420" viewBox="-5 -25 430 90">{log(420,stub=250)}{knot(300,31)}</svg>'
    for w in(64,32,16): h+=pose('mark').replace('<svg',f'<svg width="{w}"',1)
    pathlib.Path(sys.argv[1]).write_text(h)
