# Draws the channel banners into brand/assets.
# Run from the repo root: python3 brand/tools/banners.py
import random,math
from playwright.sync_api import sync_playwright
def wob(pts,a=2.2):
    d=f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        L=math.hypot(x2-x1,y2-y1) or 1; nx,ny=-(y2-y1)/L,(x2-x1)/L; k=random.uniform(-a,a)
        d+=f" Q{(x1+x2)/2+nx*k:.0f} {(y1+y2)/2+ny*k:.0f} {x2:.0f} {y2:.0f}"
    return d
def P(d,ink,w=3.5,fill='none'): return f'<path d="{d}" fill="{fill}" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def curve(a,c,b,ink,w=1.8): return P(f"M{a[0]} {a[1]} Q{c[0]} {c[1]} {b[0]} {b[1]}",ink,w)
def kite(x,y,s,ang,col,ink,tail=True,w=3.5):
    r=math.radians(ang); R=lambda px,py:(x+(px*math.cos(r)-py*math.sin(r))*s, y+(px*math.sin(r)+py*math.cos(r))*s)
    t,rt,b,l=R(0,-50),R(34,-12),R(0,52),R(-34,-12)
    off=max(3,s*3.5)
    out='<path d="M'+' L'.join(f"{p[0]+off:.0f} {p[1]+off*.8:.0f}" for p in [t,rt,b,l])+f'Z" fill="{col}"/>'
    out+=P(wob([t,rt,b,l,t]),ink,w)+P(wob([t,b]),ink,w*.7)+P(wob([l,rt]),ink,w*.7)
    if tail:
        p=[b]; cx,cy=b
        for i in range(1,6): p.append((cx-i*16*s+ (14*s if i%2 else -14*s), cy+i*24*s))
        out+=P(wob(p,9*s),ink,w*.55)
        for q in p[2::2]: out+=f'<path d="M{q[0]-9*s:.0f} {q[1]-6*s:.0f} L{q[0]+9*s:.0f} {q[1]+6*s:.0f} L{q[0]+9*s:.0f} {q[1]-6*s:.0f} L{q[0]-9*s:.0f} {q[1]+6*s:.0f}Z" fill="{col}"/>'
    return out,b
def fig(x,gy,s,ink,hand=(34,-78),other=(-22,-48),lean=0,w=4):
    H=(x+lean*s,gy-106*s); neck=(x+lean*.8*s,gy-90*s); hip=(x,gy-46*s)
    sh=(neck[0],neck[1]+10*s); hd=(x+hand[0]*s,gy+hand[1]*s)
    r=14*s; circ=[(H[0]+r*math.cos(i/9*6.283),H[1]+r*math.sin(i/9*6.283)) for i in range(10)]
    o=P(wob(circ,1.5),ink,w*s**.4)+P(wob([neck,hip]),ink,w*s**.4)+P(wob([(x-18*s,gy),hip,(x+20*s,gy)]),ink,w*s**.4)
    o+=P(wob([sh,hd]),ink,w*s**.4)+P(wob([sh,(x+other[0]*s,gy+other[1]*s)]),ink,w*s**.4)
    return o,(round(hd[0]),round(hd[1]))
def ground(x1,x2,y,ink): return P(wob([(x1+(x2-x1)*i/6,y+random.uniform(-2,2)) for i in range(7)]),ink,3.5)
def text(x,y,t,sz,ink): return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{ink}">{t}</text>'

def linkedin():
    random.seed(4); ink='#0D1C29'; o=''
    o+=text(470,150,"Working on what",86,ink)+text(470,242,"comes next.",86,ink)+text(470,306,"Strategy, ops and AI · benkite.au",30,ink)
    k,b=kite(1462,112,1.55,28,'#E8401C',ink); o+=k
    o+=ground(1080,1584,370,ink)
    f,h=fig(1270,370,1.25,ink,hand=(38,-86),lean=6); o+=f+curve(h,(1420,250),(round(b[0]),round(b[1])),ink,2.4)
    f,_=fig(1180,370,1.05,ink,hand=(30,-112),other=(-26,-60)); o+=f
    f,_=fig(1108,370,.9,ink,hand=(36,-72),other=(-24,-92)); o+=f
    return 1584,396,'#A9D2EE',o,"Working on what comes next. Three stick figures and a red kite."
def x():
    random.seed(11); ink='#F1EBDD'; o=''
    o+=text(80,170,"Learning out loud.",108,ink)+text(84,236,"Tech, business and AI.",40,ink)+text(84,288,"Some thoughts less filtered than others.",40,ink)
    for (fx,s,kx,ky,ks,a) in [(540,.7,640,372,.34,30),(690,.95,850,335,.5,22),(880,.75,975,90,.62,-14),(1060,1.15,1215,128,1.05,24),(1250,.85,1395,300,.55,40),(1385,.7,1410,70,.66,18)]:
        k,b=kite(kx,ky,ks,a,'#2E5BD8',ink,tail=ks>.45,w=3); o+=k
        f,h=fig(fx,462,s,ink,lean=4); o+=f+curve(h,((h[0]+b[0])/2+40,(h[1]+b[1])/2+30),(round(b[0]),round(b[1])),ink)
    o+=ground(470,1500,462,ink)
    return 1500,500,'#1A2136',o,"Learning out loud. A crowd of stick figures flying blue kites."
def github():
    random.seed(7); ink='#22140C'; o=''
    o+=text(60,128,"Not an engineer.",76,ink)+text(60,214,"Building anyway.",76,ink)+text(62,272,"Ben Kite · benkite.au",26,ink)
    o+=ground(640,1280,286,ink)
    # builder crouched over a half-made kite
    r=15; o+=P(wob([(742+r*math.cos(i/9*6.283),182+r*math.sin(i/9*6.283)) for i in range(10)],1.5),ink,4)
    o+=P(wob([(745,197),(726,240)]),ink,4)+P(wob([(726,240),(760,256),(748,286)]),ink,4)+P(wob([(726,240),(712,286),(686,286)]),ink,4)
    o+=P(wob([(740,208),(778,232),(806,226)]),ink,4)+P(wob([(740,210),(756,250),(800,262)]),ink,4)
    o+='<path d="M848 196 L896 236 L848 240Z" fill="#F2B705"/>'
    o+=P(wob([(848,194),(848,284)]),ink,4)+P(wob([(800,238),(896,236)]),ink,4)+P(wob([(848,194),(896,236),(848,284)]),ink,3)
    o+=P(wob([(905,286),(960,268)]),ink,4)+P(wob([(920,268),(958,286)]),ink,4)
    k,b=kite(1180,92,1.1,30,'#F2B705',ink); o+=k
    f,h=fig(1040,286,1.05,ink,lean=6); o+=f+curve(h,(1140,200),(round(b[0]),round(b[1])),ink,2.2)
    return 1280,320,'#EFAE86',o,"Not an engineer, building anyway. One stick figure builds a yellow kite, another flies one."

with sync_playwright() as p:
    br=p.chromium.launch()
    for fn,name in [(linkedin,'linkedin-banner'),(x,'x-header'),(github,'github-header')]:
        w,h,bg,body,alt=fn()
        pg=br.new_page(viewport={'width':w,'height':h})
        pg.set_content(f'<body style="margin:0"><svg width="{w}" height="{h}" style="display:block;background:{bg};font-family:\'Iowan Old Style\',Palatino,Georgia,serif">{body}</svg>')
        pg.screenshot(path=f'brand/assets/{name}.png')
