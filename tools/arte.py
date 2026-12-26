"""Genera las ilustraciones de la web (img/*.svg y la textura de papel)."""
import math, random, os, re
from PIL import Image
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
R,D,B,V,VO,OC,M,P,T='#a81f3f','#6d1029','#e9b7ae','#76823a','#3f4822','#d99a2c','#8d6079','#f5f3ee','#33121f'
f=lambda n:f'{n:.1f}'
def leaf(x,y,l,a,c,w=.2,vein=VO):
    w*=l
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})"><path fill="{c}" d="M0 0C{f(l*.25)} {f(-w)} {f(l*.7)} {f(-w)} {f(l)} 0C{f(l*.7)} {f(w*.9)} {f(l*.3)} {f(w)} 0 0"/>'
     f'<path fill="{vein}" opacity=".28" d="M0 0Q{f(l*.5)} {f(w*.2)} {f(l)} 0C{f(l*.7)} {f(w*.9)} {f(l*.3)} {f(w)} 0 0"/>'
     f'<path fill="none" stroke="{vein}" stroke-width="{f(max(1,l*.018))}" stroke-linecap="round" d="M{f(l*.04)} 1Q{f(l*.5)} {f(-w*.12)} {f(l*.9)} -1"/></g>')
def crown(r,c,s):
    p=f'M{f(-r*.24)} {f(r*.86)}L{f(-r*.42)} {f(r*1.4)}L{f(-r*.16)} {f(r*1.2)}L{f(-r*.02)} {f(r*1.5)}L{f(r*.14)} {f(r*1.2)}L{f(r*.42)} {f(r*1.38)}L{f(r*.24)} {f(r*.86)}Z'
    return f'<path fill="{c}" stroke="{s}" stroke-width="{f(r*.035)}" stroke-linejoin="round" d="{p}"/>'
def body(r): return f'M0 {f(-r)}C{f(r*.62)} {f(-r*1.04)} {f(r*1.08)} {f(-r*.5)} {f(r*1.02)} {f(r*.1)}C{f(r*.96)} {f(r*.66)} {f(r*.5)} {f(r*.98)} 0 {f(r*.96)}C{f(-r*.52)} {f(r*.98)} {f(-r)} {f(r*.64)} {f(-r*1.03)} {f(r*.06)}C{f(-r*1.06)} {f(-r*.5)} {f(-r*.6)} {f(-r*1.02)} 0 {f(-r)}Z'
def pome(x,y,r,a=0,opened=False,seed=1):
    g=random.Random(seed); s=f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})">'+crown(r,'#8c1733',D)
    s+=f'<path fill="{R}" d="{body(r)}"/><path fill="{D}" opacity=".5" d="M{f(r*.62)} {f(-r*.8)}C{f(r*1.12)} {f(-r*.4)} {f(r*1.12)} {f(r*.3)} {f(r*.8)} {f(r*.62)}C{f(r*.5)} {f(r*.98)} {f(-r*.2)} {f(r*1.03)} {f(-r*.5)} {f(r*.84)}C{f(r*.3)} {f(r*.8)} {f(r*.84)} {f(r*.1)} {f(r*.62)} {f(-r*.8)}Z"/>'
    if opened:
        s+=f'<path fill="#f3d9c4" stroke="{D}" stroke-width="{f(r*.03)}" d="M{f(-r*.1)} {f(-r*.72)}C{f(r*.5)} {f(-r*.66)} {f(r*.72)} {f(-r*.1)} {f(r*.52)} {f(r*.4)}C{f(r*.3)} {f(r*.74)} {f(-r*.36)} {f(r*.72)} {f(-r*.6)} {f(r*.3)}C{f(-r*.84)} {f(-r*.2)} {f(-r*.6)} {f(-r*.7)} {f(-r*.1)} {f(-r*.72)}Z"/>'
        pts=[]
        for _ in range(900):
            t=g.uniform(0,6.283);q=math.sqrt(g.random())*r*.53;px,py=q*math.cos(t)-r*.05,q*math.sin(t)*1.02
            if abs(px+r*.05-py*.25)<r*.035 or abs(py-r*.1+px*.3)<r*.035: continue
            if all((px-u)**2+(py-v)**2>(r*.135)**2 for u,v in pts): pts.append((px,py))
        for u,v in pts:
            an=math.degrees(math.atan2(v,u)); s+=f'<g transform="translate({f(u)} {f(v)}) rotate({f(an)})"><ellipse rx="{f(r*.078)}" ry="{f(r*.056)}" fill="{g.choice([R,"#c42f50","#8c1733"])}"/><circle cx="{f(-r*.02)}" cy="{f(-r*.018)}" r="{f(r*.014)}" fill="#fbe3dc"/></g>'
    else:
        s+=f'<path fill="none" stroke="#e98a8f" stroke-width="{f(r*.07)}" stroke-linecap="round" d="M{f(-r*.72)} {f(-r*.1)}Q{f(-r*.68)} {f(-r*.56)} {f(-r*.3)} {f(-r*.74)}"/>'
    return s+'</g>'
def flower(x,y,r,a):
    s=f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})">'
    for k in (-62,62,-32,32,0): s+=f'<g transform="rotate({k})"><path fill="{["#d9502f","#e36a3c"][k%64==0]}" d="M0 0C{f(r*.5)} {f(-r*.3)} {f(r*.55)} {f(-r*1.05)} 0 {f(-r*1.1)}C{f(-r*.55)} {f(-r*1.05)} {f(-r*.5)} {f(-r*.3)} 0 0"/></g>'
    return s+f'<path fill="#8c1733" d="M{f(-r*.3)} {f(-r*.2)}Q0 {f(-r*.42)} {f(r*.3)} {f(-r*.2)}L{f(r*.12)} {f(r*.4)}H{f(-r*.12)}Z"/><g stroke="{OC}" stroke-width="{f(r*.05)}" stroke-linecap="round"><path d="M0 {f(-r*.35)}V{f(-r*.75)}M{f(-r*.1)} {f(-r*.35)}L{f(-r*.24)} {f(-r*.68)}M{f(r*.1)} {f(-r*.35)}L{f(r*.24)} {f(-r*.68)}"/></g></g>'
def bz(p,t):
    a,b,c,d=p;u=1-t
    q=[u**3*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t**3*d[i] for i in (0,1)]
    v=[3*u*u*(b[i]-a[i])+6*u*t*(c[i]-b[i])+3*t*t*(d[i]-c[i]) for i in (0,1)]
    return q[0],q[1],math.degrees(math.atan2(v[1],v[0]))
def branch(p,n,l,w=7,cols=(V,'#8b9648','#5b672c'),seed=3,lw=.2,start=.08):
    g=random.Random(seed);s=f'<path fill="none" stroke="#5a3b2a" stroke-width="{w}" stroke-linecap="round" d="M{p[0][0]} {p[0][1]}C{p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}"/>'
    for i in range(n):
        t=start+(1-start)*i/n;x,y,a=bz(p,t);sg=1 if i%2 else -1
        s+=leaf(x,y,l*(1.05-.35*t)*g.uniform(.85,1.12),a+sg*g.uniform(34,58),g.choice(cols),lw)
    x,y,a=bz(p,1);return s+leaf(x,y,l*.75,a,cols[0],lw)
def suave(m):
    # Tono acuarela: cada color pierde saturación y se acerca al papel
    c=[int(m[1][i:i+2],16) for i in (0,2,4)]; g=sum(c)/3
    return '#'+''.join(f'{round((v*.86+g*.14)*.66+p*.34):02x}' for v,p in zip(c,(251,246,240)))
def save(n,w,h,s,extra=''):
    s=re.sub('#([0-9a-f]{6})',suave,s).replace('SALVIA','#e6ebdc')
    open(f'{O}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {extra}>{s}</svg>')

# Rama de granado
s=branch([(-10,60),(150,40),(330,90),(520,60)],13,118,8,seed=4)
s+=branch([(120,52),(170,140),(170,230),(120,340)],9,100,6,seed=8)
s+=branch([(300,72),(350,130),(400,190),(395,270)],7,92,5,seed=9)
s+=pome(118,372,74,8)+pome(268,212,88,-9,True,5)+pome(400,322,54,-6)+flower(500,120,46,150)
save('rama',590,500,s)
# Ramita de olivo
s=branch([(10,150),(130,60),(270,60),(410,110)],17,92,4,('#7d8a4a','#98a266','#5b672c'),5,.13,.04)
for x,y in((120,112),(212,98),(300,108)): s+=f'<ellipse cx="{x}" cy="{y}" rx="12" ry="16" fill="{VO}"/><path d="M{x-5} {y-7}q2-4 5-4" stroke="#b9c08a" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
save('olivo',490,210,s)
save('granada',260,330,pome(130,162,104,-6,True,11)+leaf(128,59,92,-28,V)+leaf(126,59,66,-150,'#8b9648'))

# Panorámica
g=random.Random(7)
def cy(x,y,h,c=VO,c2='#2f371a'): w=h*.13; return f'<path fill="{c}" d="M{f(x)} {f(y-h)}C{f(x+w*1.2)} {f(y-h*.6)} {f(x+w*1.3)} {f(y-h*.15)} {f(x+w*.5)} {f(y)}H{f(x-w*.5)}C{f(x-w*1.3)} {f(y-h*.15)} {f(x-w*1.1)} {f(y-h*.6)} {f(x)} {f(y-h)}"/><path fill="{c2}" opacity=".6" d="M{f(x)} {f(y-h)}C{f(x+w*1.2)} {f(y-h*.6)} {f(x+w*1.3)} {f(y-h*.15)} {f(x+w*.5)} {f(y)}H{f(x)}Q{f(x+w*.5)} {f(y-h*.4)} {f(x)} {f(y-h)}"/>'
def tower(x,y,w,h,c='#c9775a',arch=0,roof=False):
    s=f'<path fill="{c}" d="M{x} {y}V{y-h}H{x+w}V{y}Z"/><path fill="#8f4637" opacity=".55" d="M{x+w*.66:.1f} {y}V{y-h}H{x+w}V{y}Z"/>'
    if roof: s+=f'<path fill="#8c3b30" d="M{x-6} {y-h}L{x+w/2:.1f} {y-h-w*.34:.1f}L{x+w+6} {y-h}Z"/>'
    else:
        n=max(3,int(w//13));u=w/(2*n-1)
        for i in range(n): s+=f'<path fill="{"#a9583f" if i>=n*.66 else c}" d="M{x+2*i*u:.1f} {y-h+1}v-9h{u:.1f}v9Z"/>'
    for i in range(arch): 
        ax=x+w*(i+1)/(arch+1); s+=f'<path fill="{D}" opacity=".75" d="M{ax-5:.1f} {y-h+42}v-14a5 5.5 0 0 1 10 0v14Z"/>'
    return s
s='<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#b79db0"/><stop offset="1" stop-color="#e3c6c4"/></linearGradient></defs>'
s+='<path fill="url(#a)" d="M0 300L90 236L190 262L330 168L420 196L560 96L640 138L720 74L830 150L900 118L1020 190L1130 142L1260 214L1380 178L1500 240L1600 206V520H0Z"/>'
s+='<path fill="#fffdfa" d="M720 74L830 150L806 158L780 140L762 166L738 138L716 160L694 132L664 150L640 138Z M560 96L640 138L618 152L596 136L578 160L552 136L530 146L508 134Z M330 168L374 182L352 200L334 188L310 204L292 192Z M900 118L972 162L940 168L916 150L896 164L868 134Z M1130 142L1196 178L1160 186L1134 170L1104 180L1086 163Z"/>'
s+='<path fill="#b08098" opacity=".55" d="M0 350C200 280 380 330 560 290S980 260 1180 300S1480 290 1600 270V520H0Z"/>'
s+='<path fill="#8b9648" d="M0 420C160 400 300 350 480 322C640 300 1010 300 1160 326C1330 356 1480 380 1600 372V560H0Z"/>'
for x,y,h in((452,334,60),(478,330,80),(1186,336,84),(1214,342,62),(1240,348,72)): s+=cy(x,y,h,'#5b672c')
s+=tower(520,322,44,60)+tower(556,326,96,36)+tower(640,324,58,112,arch=2)+tower(690,326,110,44)+tower(742,322,40,74,arch=1)
s+=tower(790,324,150,62,'#d58d6c',arch=6,roof=True)+tower(846,322,64,126,arch=3)+tower(930,326,120,38)+tower(1040,326,48,86,arch=2)+tower(1084,328,72,46)
s+='<path fill="none" stroke="#5a3b2a" stroke-width="2" d="M546 262v-40"/><path fill="#a81f3f" d="M546 222q14-6 26 1v13q-12-6-26-1Z"/>'
for i in range(46):
    x=500+i*15+g.uniform(-5,5);s+=f'<circle cx="{f(x)}" cy="{f(338+g.uniform(-6,14))}" r="{f(g.uniform(12,21))}" fill="{g.choice([V,"#5b672c","#8b9648"])}"/>'
# Albaicín
s+='<path fill="#5b672c" d="M0 440C180 420 340 420 520 404S960 400 1140 410S1440 420 1600 408V620H0Z"/>'
for row,(y0,n) in enumerate(((452,20),(494,17))):
    for i in range(n):
        w=g.uniform(56,92);x=i*1640/n-30+g.uniform(-12,12);h=g.uniform(40,66);y=y0+g.uniform(-6,10)
        s+=f'<path fill="{g.choice(["#fbf7f0","#f3e6da","#f7ede2"])}" d="M{f(x)} {f(y+60)}V{f(y-h*.3)}H{f(x+w)}V{f(y+60)}Z"/><path fill="#b98f8a" opacity=".45" d="M{f(x+w*.7)} {f(y+60)}V{f(y-h*.3)}H{f(x+w)}V{f(y+60)}Z"/><path fill="{g.choice(["#b95c43","#a84f3a","#c56f50"])}" d="M{f(x-5)} {f(y-h*.3)}L{f(x+w*.18)} {f(y-h*.3-17)}H{f(x+w*.82)}L{f(x+w+5)} {f(y-h*.3)}Z"/>'
        for k in range(2): s+=f'<path fill="{T}" opacity=".7" d="M{f(x+w*(.2+.28*k))} {f(y+8)}v-9a4.500 4.500 0 0 1 9 0v9Z"/>'
        if g.random()<.42: s+=cy(x+w+4,y+26,g.uniform(60,104))
# iglesia
s+='<path fill="#f7ede2" d="M286 520V372H340V520Z"/><path fill="#b98f8a" opacity=".5" d="M322 520V372H340V520Z"/><path fill="#b95c43" d="M280 372L313 338L346 372Z"/><path fill="none" stroke="#33121f" stroke-width="2.500" d="M313 338v-22m-7 8h14"/><path fill="#33121f" opacity=".75" d="M304 420v-22a9 9 0 0 1 18 0v22Z"/>'
s+=f'<path fill="SALVIA" d="M0 552C200 530 420 556 640 544S1080 530 1280 548S1520 540 1600 534V640H0Z"/>'
save('panorama',1600,600,s,'preserveAspectRatio="xMidYMax slice"')

# Mesa: cubiertos cruzados y copas
def glass(x,y,wine): return f'<g transform="translate({x} {y})"><path fill="#fff" opacity=".28" d="M-34-150H34C38-92 26-62 0-60C-26-62-38-92-34-150Z"/><path fill="{wine}" d="M-36-116H36C34-82 22-62 0-60C-22-62-34-82-36-116Z"/><path fill="none" stroke="{D}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" d="M-34-150H34C38-92 26-62 0-60C-26-62-38-92-34-150ZM0-60V0M-26 2Q0-8 26 2"/></g>'
fork=f'<g fill="{D}"><path d="M-17-150h7v46h6.500v-46h7v46h6.500v-46h7v56q0 20-12 24L6 110q0 12-6 12t-6-12L-5-70q-12-4-12-24Z"/></g>'
knife=f'<path fill="{D}" d="M-6 110L-5-20H-10V-150Q14-140 12-60L6-20V110q0 12-6 12t-6-12Z"/>'
s=f'<g transform="translate(200 170) rotate(-34)">{fork}</g><g transform="translate(200 170) rotate(34)">{knife}</g>'
save('cubiertos',400,310,s)
save('brindis',260,200,f'<g transform="rotate(12 80 180)">{glass(84,180,"#e36a7f")}</g><g transform="rotate(-12 180 180)">{glass(176,180,OC)}</g>'+f'<g stroke="{OC}" stroke-width="4" stroke-linecap="round"><path d="M130 22V4M112 26L102 12M148 26L158 12"/></g>')
# Autobús
s=f'<path fill="{D}" opacity=".18" d="M30 262H620V276H30Z"/><path fill="{R}" d="M50 250V84Q50 50 86 50H548Q588 50 598 96L612 178V250Z"/><path fill="{D}" opacity=".45" d="M50 250V212H612V250Z"/><path fill="{P}" d="M50 176H611L612 186H50Z"/>'
for i in range(5): s+=f'<rect x="{78+i*82}" y="76" width="70" height="76" rx="10" fill="#f9e3d2"/><path fill="#fff" opacity=".7" d="M{86+i*82} 140L{118+i*82} 80h14L{100+i*82} 146Z"/>'
s+=f'<path fill="#f9e3d2" d="M500 76H548Q566 78 572 104L582 152H500Z"/><path stroke="{D}" stroke-width="3" d="M490 60V244" fill="none"/><circle cx="598" cy="214" r="9" fill="{OC}"/>'
for x in(154,506): s+=f'<circle cx="{x}" cy="250" r="34" fill="{T}"/><circle cx="{x}" cy="250" r="15" fill="{B}"/>'
s+=f'<path fill="{P}" d="M262 214c-9-12-26-4-20 9 4 8 20 18 20 18s16-10 20-18c6-13-11-21-20-9Z"/>'
s+=f'<path d="M50 74C20 90 14 118 4 128M50 100C28 112 24 140 10 154" fill="none" stroke="{D}" stroke-width="4" stroke-linecap="round"/>'
save('autobus',640,290,s)
# Floreros de cerámica de Fajalauza
AZ,VJ='#2f5f9e','#3f7d5c'
def rosa(x,y,r,c,c2):
    s=f'<g transform="translate({x} {y})">'
    for k in range(7): s+=f'<ellipse transform="rotate({k*51.4:.1f}) translate(0 {f(-r*.5)})" rx="{f(r*.52)}" ry="{f(r*.5)}" fill="{c}" stroke="{c2}" stroke-width="1.6"/>'
    s+=f'<circle r="{f(r*.6)}" fill="{c}"/>'
    for q,a in((.62,0),(.46,130),(.3,250),(.15,20)): s+=f'<path transform="rotate({a})" fill="none" stroke="{c2}" stroke-width="{f(r*.07)}" stroke-linecap="round" d="M{f(-r*q)} 0A{f(r*q)} {f(r*q)} 0 1 1 {f(r*q*.5)} {f(r*q*.86)}"/>'
    return s+'</g>'
def marga(x,y,r,c='#ffffff',a=0): return f'<g transform="translate({x} {y}) rotate({a})">'+''.join(f'<ellipse transform="rotate({k*30}) translate(0 {f(-r*.62)})" rx="{f(r*.17)}" ry="{f(r*.4)}" fill="{c}" stroke="#c9a9a4" stroke-width="1.2"/>' for k in range(12))+f'<circle r="{f(r*.27)}" fill="{OC}"/><circle cx="{f(r*.06)}" cy="{f(r*.06)}" r="{f(r*.16)}" fill="#b97a1c" opacity=".5"/></g>'
def clavel(x,y,r,a,c,c2):
    s=f'<g transform="translate({x} {y}) rotate({a})">'
    for q,o in((1,c2),(.78,c),(.52,c2)):
        p=f'M0 {f(r*.3)}';n=9
        for k in range(n+1):
            t=math.radians(-168+156*k/n);p+=f'L{f(r*q*math.cos(t))} {f(r*q*math.sin(t))}'
            if k<n: t+=math.radians(156/n/2);p+=f'L{f(r*q*.84*math.cos(t))} {f(r*q*.84*math.sin(t))}'
        s+=f'<path fill="{o}" stroke="{c}" stroke-width="1" stroke-linejoin="round" d="{p}Z"/>'
    return s+f'<path fill="{V}" d="M{f(-r*.2)} {f(r*.12)}H{f(r*.2)}L{f(r*.1)} {f(r*.6)}H{f(-r*.1)}Z"/></g>'
def tallo(x0,y0,x,y,h=1):
    mx,my=(x0*2+x)/3,(y0+y*1.4)/2.4
    s=f'<path fill="none" stroke="#5b672c" stroke-width="4" stroke-linecap="round" d="M{x0} {y0}Q{f(mx)} {f(my)} {x} {y}"/>'
    if h:
        px,py=.25*x0+.5*mx+.25*x,.25*y0+.5*my+.25*y;an=math.degrees(math.atan2(y-y0,x-x0));s+=leaf(px,py,46,an+38,V)+leaf(px,py,42,an-42,'#8b9648')
    return s
def jarron(x,y,h,perfil,deco,n):
    d=f'M{-perfil[0][0]} {-h}'
    pts=[(w,-h+h*t) for w,t in perfil]
    def lado(ps,sg):
        o=''
        for (w0,y0),(w1,y1) in zip(ps,ps[1:]): m=(y0+y1)/2;o+=f'C{f(sg*w0)} {f(m)} {f(sg*w1)} {f(m)} {f(sg*w1)} {f(y1)}'
        return o
    w,b=pts[0][0],pts[-1][0]
    p=f'M{w} {-h}'+lado(pts,1)+f'L{-b} 0'+lado(pts[::-1],-1)+'Z'
    return (f'<g transform="translate({x} {y})"><clipPath id="j{n}"><path d="{p}"/></clipPath><path fill="#ffffff" d="{p}"/><g clip-path="url(#j{n})">{deco}<path fill="#7d8fb0" opacity=".2" d="M{max(q[0] for q in pts)*.42:.0f} {-h}h400V0H{b*.3:.0f}Q{max(q[0] for q in pts)*.9:.0f} {-h*.4:.0f} {max(q[0] for q in pts)*.42:.0f} {-h}"/></g>'
      f'<path fill="none" stroke="{AZ}" stroke-width="3.5" stroke-linejoin="round" d="{p}"/><ellipse cy="{-h}" rx="{w}" ry="{w*.16:.1f}" fill="#dfe6f0" stroke="{AZ}" stroke-width="3.5"/></g>')
banda=lambda y,g=5,c=AZ:f'<path stroke="{c}" stroke-width="{g}" d="M-200 {y}H200"/>'
ondas=lambda y,c=AZ:f'<path fill="none" stroke="{c}" stroke-width="3" d="M-180 {y}'+'q9 -14 18 0t18 0'*10+'"/>'
def motivo(y,k):
    s=f'<g transform="translate(0 {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><path fill="none" stroke="{VJ}" stroke-width="4" d="M0 34V74M0 62C-30 66-54 44-58 14M0 62C30 66 54 44 58 14"/>'
    for sg in(-1,1):
        for px,py,an in((22,60,-70),(42,50,-20),(54,32,-100)): s+=f'<ellipse transform="translate({sg*px} {py}) rotate({sg*an})" rx="13" ry="5.5" fill="{VJ}"/>'
        s+=f'<circle cx="{sg*58}" cy="6" r="9" fill="{AZ}"/>'
    return s+f'<path fill="{AZ}" d="M-10-24L-16-44L-6-36L0-48L6-36L16-44L10-24Z"/><circle r="29" cy="4" fill="#fff" stroke="{AZ}" stroke-width="5"/>'+''.join(f'<circle cx="{a}" cy="{b+4}" r="4" fill="{AZ}"/>' for a,b in((0,0),(-11,-6),(11,-6),(-11,7),(11,7),(0,-13),(0,14)))+'</g>'
RO,RC='#c4475f','#f0b9b4'
s=f'<ellipse cx="400" cy="604" rx="345" ry="15" fill="#d9c3b8" opacity=".6"/>'
c=(400,330)
for x,y in((400,92),(300,130),(505,128),(238,214),(566,212),(345,200),(458,196),(400,262)): s+=tallo(400,330,x,y,y<215)
s+=branch([(400,326),(330,250),(250,200),(196,110)],12,56,4,seed=6,lw=.17,start=.35)+branch([(400,326),(470,250),(545,190),(612,96)],12,56,4,seed=9,lw=.17,start=.35)
s+=clavel(300,122,40,-14,RO,'#dd7c88')+clavel(508,120,42,14,RO,'#dd7c88')+marga(238,212,40)+marga(570,210,42,a=12)+rosa(400,96,46,RC,RO)+rosa(343,206,48,'#d9707f',D)+rosa(460,202,50,RC,RO)+marga(400,166,34,a=8)+rosa(402,272,42,'#f3d6a4','#c08a35')
s+=flower(290,282,30,-60)+flower(514,284,30,60)
s+=jarron(400,600,275,((62,0),(48,.14),(118,.5),(56,.92),(66,1)),banda(-252)+ondas(-237)+banda(-222,4,VJ)+motivo(-140,1.12)+banda(-52,4,VJ)+ondas(-38)+banda(-22),1)
for x,y in((128,330),(196,318),(162,282),(92,372),(228,366)): s+=tallo(160,440,x,y,0)
s+=leaf(160,436,80,-150,V)+leaf(160,436,84,-32,'#8b9648')+leaf(160,430,70,-118,'#8b9648')
s+=marga(94,366,30)+rosa(162,280,36,'#f3d6a4','#c08a35')+marga(126,326,30,a=10)+rosa(204,322,38,'#d9707f',D)+clavel(236,374,30,40,RO,'#dd7c88')+rosa(158,376,38,RC,RO)
s+=jarron(160,602,170,((30,0),(25,.2),(82,.62),(40,1)),banda(-150,4)+banda(-128,4,VJ)+motivo(-74,.72)+ondas(-22)+banda(-10,4),2)
for x,y in((610,344),(660,300),(706,352),(640,388)): s+=tallo(655,470,x,y,0)
s+=leaf(655,466,74,-30,V)+leaf(655,466,70,-148,'#8b9648')+branch([(655,466),(690,420),(730,390),(752,330)],8,38,3,seed=2,lw=.16,start=.2)
s+=clavel(612,350,32,-24,RO,'#dd7c88')+rosa(662,304,38,RC,RO)+marga(712,352,30)+rosa(650,398,38,'#d9707f',D)
s+=jarron(655,602,140,((36,0),(30,.16),(66,.6),(58,.9),(44,1)),banda(-124,4)+''.join(f'<path stroke="{AZ if k%2 else VJ}" stroke-width="4" fill="none" d="M{k*17} -104Q{k*25} -56 {k*17} -20"/>' for k in range(-4,5))+banda(-108,4,VJ)+banda(-14,5),3)
save('floreros',800,630,s)
# Favicon y papel
save('icono',100,100,pome(50,40,34,0))
r=random.Random(1);im=Image.new('L',(240,240))
rows=[r.gauss(0,.8) for _ in range(240)];cols=[r.gauss(0,.8) for _ in range(240)]
im.putdata([int(max(0,min(255,251+rows[i//240]+cols[i%240]+r.gauss(0,1.1)))) for i in range(57600)])
Image.merge('RGB',(im,im.point(lambda v:v-2),im.point(lambda v:v-6))).save(f'{O}/papel.png',optimize=True)
