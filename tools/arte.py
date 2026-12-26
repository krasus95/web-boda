"""Ilustraciones de la web, en trazo fino: granado (Granada) y olivo (Jaén). Uso: python3 tools/arte.py"""
import math, os, random
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
PAPEL='#fcfbf7'
OL,OLA='#6f7a50','#e2e7d0'     # olivo: trazo y aguada
GR,GRA='#a04c5c','#f1d5d0'     # granada
AC,ACA='#b8963f','#f3e6bd'     # aceite
AZ,AZA='#6785ae','#e6ecf4'     # cerámica
TR='#8a7a66'                   # madera
f=lambda n:f'{n:.1f}'
def forma(d,t,a,w=1.7,dx=3,dy=3): return f'<path fill="{a}" transform="translate({dx} {dy})" d="{d}"/><path fill="none" stroke="{t}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
def linea(d,t=TR,w=2): return f'<path fill="none" stroke="{t}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'
def hoja(x,y,l,a,g=.15,w=1.6):
    k=g*l;d=f'M0 0C{f(l*.25)} {f(-k)} {f(l*.7)} {f(-k)} {f(l)} 0C{f(l*.7)} {f(k)} {f(l*.25)} {f(k)} 0 0Z'
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})">{forma(d,OL,OLA,w,2,2)}{linea(f"M{f(l*.1)} 0H{f(l*.8)}",OL,1)}</g>'
def bz(p,t):
    u=1-t;q=[u**3*p[0][i]+3*u*u*t*p[1][i]+3*u*t*t*p[2][i]+t**3*p[3][i] for i in(0,1)]
    v=[3*u*u*(p[1][i]-p[0][i])+6*u*t*(p[2][i]-p[1][i])+3*t*t*(p[3][i]-p[2][i]) for i in(0,1)]
    return q[0],q[1],math.degrees(math.atan2(v[1],v[0]))
def rama(p,n,l,g,ini=.1,sem=1,ab=(34,52)):
    r=random.Random(sem);s=linea(f'M{p[0][0]} {p[0][1]}C{p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}')
    for i in range(n):
        t=ini+(1-ini)*i/n;x,y,a=bz(p,t);s+=hoja(x,y,l*(1.05-.35*t)*r.uniform(.9,1.1),a+(1 if i%2 else -1)*r.uniform(*ab),g)
    x,y,a=bz(p,1);return s+hoja(x,y,l*.7,a,g)
def aceituna(x,y,r=8,a=0,rabo=16): return f'<g transform="translate({f(x)} {f(y)}) rotate({a})">{linea(f"M0 0V{rabo}",OL,1.4)}{forma(f"M0 {rabo}C{r*1.25} {rabo} {r*1.2} {rabo+r*2.6} 0 {rabo+r*2.7}C{-r*1.2} {rabo+r*2.6} {-r*1.25} {rabo} 0 {rabo}Z",OL,"#c9d1a4",1.6,1.5,1.5)}</g>'
def granada(x,y,r,a=0,abierta=False):
    c=f'M0 {f(-r)}C{f(r*.62)} {f(-r*1.04)} {f(r*1.08)} {f(-r*.5)} {f(r*1.02)} {f(r*.1)}C{f(r*.96)} {f(r*.66)} {f(r*.5)} {f(r*.98)} 0 {f(r*.96)}C{f(-r*.52)} {f(r*.98)} {f(-r)} {f(r*.64)} {f(-r*1.03)} {f(r*.06)}C{f(-r*1.06)} {f(-r*.5)} {f(-r*.6)} {f(-r*1.02)} 0 {f(-r)}Z'
    k=f'M{f(-r*.22)} {f(r*.95)}L{f(-r*.36)} {f(r*1.36)}L{f(-r*.13)} {f(r*1.2)}L0 {f(r*1.42)}L{f(r*.13)} {f(r*1.2)}L{f(r*.36)} {f(r*1.36)}L{f(r*.22)} {f(r*.95)}'
    s=f'<g transform="translate({x} {y}) rotate({a})">{forma(k,GR,GRA)}{forma(c,GR,GRA,1.8,4,3)}'
    if abierta:
        s+=f'<path fill="{PAPEL}" stroke="{GR}" stroke-width="1.4" d="M{f(-r*.08)} {f(-r*.68)}C{f(r*.5)} {f(-r*.62)} {f(r*.68)} {f(-r*.1)} {f(r*.5)} {f(r*.38)}C{f(r*.3)} {f(r*.68)} {f(-r*.34)} {f(r*.68)} {f(-r*.56)} {f(r*.28)}C{f(-r*.78)} {f(-r*.2)} {f(-r*.56)} {f(-r*.66)} {f(-r*.08)} {f(-r*.68)}Z"/>'
        for q,n in((0,1),(.2,6),(.39,11)):
            for i in range(n): t=6.283*i/n+q;s+=f'<circle cx="{f(-r*.04+r*q*math.cos(t))}" cy="{f(r*q*math.sin(t))}" r="{f(r*.066)}" fill="{GR}" opacity=".75"/>'
    else: s+=linea(f'M{f(-r*.7)} {f(-r*.08)}Q{f(-r*.66)} {f(-r*.5)} {f(-r*.32)} {f(-r*.68)}',GR,1.3)
    return s+'</g>'
def guarda(n,w,h,s,e=''): open(f'{O}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {e}>{s}</svg>')

# Rama de granado y rama de olivo (portada)
guarda('granado',380,300,linea('M150 98Q150 130 140 150')+linea('M250 76Q262 100 262 122')+rama([(10,190),(90,110),(200,78),(320,66)],10,72,.17,sem=4)+granada(138,200,50,5)+granada(264,158,37,-6,True))
s=rama([(370,190),(290,110),(180,78),(60,66)],20,78,.095,.04,3,(30,44))
for x,y,a in((292,128,6),(276,118,-14),(208,92,8),(192,88,-12),(128,74,4)): s+=aceituna(x,y,8.5,a,20)
guarda('olivo',380,300,s)
# Las dos ramas unidas
s=rama([(150,72),(112,76),(66,66),(16,34)],8,44,.17,.12,5)+rama([(150,72),(188,76),(234,66),(284,34)],15,46,.1,.08,6,(30,44))
guarda('union',330,130,'<g transform="translate(14 14)">'+s+aceituna(206,74,5.5,-6,9)+aceituna(222,71,5.5,8,9)+linea('M96 74V80')+granada(96,94,14,0)+'</g>')
guarda('granada',120,150,granada(58,62,42,0,True)+hoja(58,20,34,-32,.18)+hoja(58,20,26,-148,.18))
guarda('icono',100,100,f'<circle cx="50" cy="50" r="50" fill="{PAPEL}"/>'+granada(48,42,28))

# Un solo paisaje: la Alhambra con la Sierra y el mar de olivos con el castillo de Jaén
L,LA='#a9ae8f','#f1f2e6'
def capa(d,a=PAPEL,w=1.6): return f'<path fill="{a}" stroke="{L}" stroke-width="{w}" stroke-linejoin="round" d="{d}"/>'
def torre(x,y,w,h,v=1):
    n=max(3,int(w//11));u=w/(2*n-1);d=f'M{f(x)} {f(y)}V{f(y-h)}'
    for i in range(n): d+=f'v-7h{u:.1f}v7'+(f'h{u:.1f}' if i<n-1 else '')
    s=capa(d+f'V{f(y)}')
    for i in range(v): ax=x+w*(i+1)/(v+1);s+=linea(f'M{f(ax-3.5)} {f(y-h+28)}v-9a3.5 4 0 0 1 7 0v9Z',L,1.3)
    return s
s=capa('M-10 210L120 150L200 172L330 96L392 118L520 44L590 82L655 52L742 116L800 104L900 160L1010 150L1140 184L1300 170L1620 200V330H-10Z')
s+=linea('M330 96l14 22 16-8 12 16M520 44l-14 34 22-10 14 22 18-20 14 12M655 52l-8 28 20-8 14 18',L,1.2)
s+=capa('M-10 232C160 196 300 204 430 190S720 178 860 214S1000 240 1040 260V330H-10Z')
s+=torre(470,190,34,42)+torre(504,190,64,20,0)+torre(568,190,42,72,2)+torre(610,190,70,24,0)
s+=capa('M668 190V152L736 126L804 152V190Z')+linea('M668 152H804',L)+''.join(linea(f'M{x} 178v-11a4 5 0 0 1 8 0v11Z',L,1.2) for x in(680,770,787))+torre(708,190,48,84,2)+torre(804,196,60,22,0)+torre(838,200,32,52)
for x,h in((440,44),(454,34),(884,46)): s+=capa(f'M{x} {200-h}C{x+8} {200-h*.5} {x+7} 200 {x} 202C{x-7} 200 {x-8} {200-h*.5} {x} {200-h}Z',LA,1.3)
s+=capa('M1180 200C1260 130 1330 112 1400 118S1540 150 1620 190V330H1180Z')
s+=torre(1356,122,26,38)+torre(1382,122,54,16,0)+torre(1436,126,26,30)+linea('M1310 132V100M1302 110H1318',L,1.5)
s+=capa('M860 262C960 196 1080 172 1200 190S1480 236 1620 214V320H860Z',LA)
def olivo(x,y,k): return linea(f'M{f(x)} {f(y)}V{f(y-7*k)}',L,1.3)+f'<path fill="#dde2c8" stroke="{L}" stroke-width="1.1" d="M{f(x-9*k)} {f(y-7*k)}c{f(-3*k)} {f(-6*k)} {f(3*k)} {f(-11*k)} {f(8*k)} {f(-11*k)}s{f(12*k)} {f(4*k)} {f(10*k)} {f(11*k)}Z"/>'
def alto(x): t=(x-860)/760;return 262-74*math.sin(min(1,t*1.9)*math.pi/2)+(34*max(0,t-.45))
for j in range(5):
    k=.62+.2*j;paso=30*k+6
    for i in range(60):
        x=870+j*4+i*paso+(j%2)*paso/2;y=alto(x)+10+j*(13+j*2.6)
        if x<1610 and y<296: s+=olivo(x,y,k)
s+=capa('M-10 268C200 244 460 262 700 256S980 276 1100 300V330H-10Z')
guarda('paisaje',1600,300,s)

# Bodegón para el regalo: jarrón de cerámica granadina, ramas de los dos y una aceitera
def jarron(x,y,h,pf):
    pt=[(w,-h+h*t) for w,t in pf]
    def lado(q,g): return ''.join(f'C{f(g*a)} {f((b+e)/2)} {f(g*c)} {f((b+e)/2)} {f(g*c)} {f(e)}' for (a,b),(c,e) in zip(q,q[1:]))
    d=f'M{pt[0][0]} {-h}'+lado(pt,1)+f'L{-pt[-1][0]} 0'+lado(pt[::-1],-1)+'Z'
    b=lambda v,w=1.6:linea(f'M-200 {v}H200',AZ,w)
    m=f'<g transform="translate(0 {-h*.5:.0f})">'+linea('M0 24V58M0 50C-28 54-46 34-50 8M0 50C28 54 46 34 50 8','#7f9a74',1.8)
    for g in(-1,1):
        for px,py,an in((20,49,-70),(37,40,-25),(47,24,-100)): m+=f'<ellipse transform="translate({g*px} {py}) rotate({g*an})" rx="10" ry="4" fill="#a9bd9d"/>'
        m+=f'<circle cx="{g*50}" cy="2" r="5" fill="{AZ}"/>'
    m+=f'<path fill="{AZ}" d="M-7-20L-11-35L-4-30L0-38L4-30L11-35L7-20Z"/><circle r="22" fill="{PAPEL}" stroke="{AZ}" stroke-width="2.2"/>'+''.join(f'<circle cx="{a}" cy="{c}" r="2.6" fill="{AZ}"/>' for a,c in((0,0),(-9,-5),(9,-5),(-9,6),(9,6),(0,-11),(0,12)))+'</g>'
    return f'<g transform="translate({x} {y})"><clipPath id="j"><path d="{d}"/></clipPath><path fill="#fffefb" d="{d}"/><g clip-path="url(#j)"><path fill="{AZA}" d="M52 {-h}H200V0H20Q92 {-h*.45:.0f} 52 {-h}"/>{b(-h+22)}{b(-h+40)}{linea(f"M-180 {-h+34}"+"q6 -9 12 0t12 0"*16,AZ,1.3)}{m}{b(-34)}{b(-16)}</g>{linea(d,AZ,2)}<ellipse cy="{-h}" rx="{pf[0][0]}" ry="7" fill="{AZA}" stroke="{AZ}" stroke-width="2"/></g>'
def marga(x,y,r): return f'<g transform="translate({x} {y})">'+''.join(f'<ellipse transform="rotate({k*36}) translate(0 {f(-r*.62)})" rx="{f(r*.17)}" ry="{f(r*.38)}" fill="#fffefb" stroke="{TR}" stroke-width="1"/>' for k in range(10))+f'<circle r="{f(r*.24)}" fill="{ACA}" stroke="{AC}" stroke-width="1.2"/></g>'
s=linea('M70 470H560',L,1.4)
s+=rama([(280,250),(236,190),(170,140),(84,112)],9,62,.17,.24,8)+rama([(290,250),(280,170),(262,100),(270,34)],9,58,.17,.22,3)
s+=rama([(305,250),(356,190),(420,140),(520,112)],19,64,.1,.2,9,(30,44))+rama([(298,250),(330,170),(352,110),(372,40)],16,58,.1,.22,12,(30,44))
s+=linea('M170 146V158')+granada(170,186,28,4)+granada(262,150,33,-8,True)
for x,y,a in((420,152,4),(436,146,-10),(352,118,8)): s+=aceituna(x,y,7,a,12)
s+=linea('M292 250Q300 220 318 206M288 250Q270 224 226 222',OL,1.6)+marga(322,200,24)+marga(222,222,21)
s+=jarron(292,470,215,((44,0),(35,.13),(92,.5),(44,.92),(50,1)))
# Aceitera
s+=f'<g transform="translate(478 470)"><path fill="{ACA}" d="M-33-52C-36-20-34-4-26 0H26C34-4 36-20 33-52Q0-44-33-52Z"/>'+linea('M-13-104V-90C-30-80-36-52-35-28C-34-8-30 0-24 0H24C30 0 34-8 35-28C36-52 30-80 13-90V-104M-17-104H17M-7-104V-114H7V-104M32-60C48-66 50-92 66-104M33-46C54-50 60-84 70-100M-26-78C-60-92-66-36-35-26',AC,1.9)+linea('M-33-52Q0-44 33-52',AC,1.3)+'</g>'
s+=aceituna(404,452,7,72,0)+aceituna(180,456,7,-78,0)
guarda('bodegon',620,500,'<g transform="translate(0 24)">'+s+'</g>')
