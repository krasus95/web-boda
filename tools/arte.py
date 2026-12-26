"""Ilustraciones de la web, en trazo fino: granado (Granada) y olivo (Jaén). Uso: python3 tools/arte.py"""
import math, os, random
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
PAPEL='#faf8f4'
OL,OLA='#85876f','#ecebe2'     # olivo: trazo y aguada
GR,GRA='#a07670','#f1e5e0'     # granada
AC,ACA='#a3957a','#f1ebdc'     # aceite
AZ,AZA='#85887f','#eeeeea'     # cerámica
TR='#9a9080'                   # madera
f=lambda n:f'{n:.1f}'
def forma(d,t,a,w=1.3,dx=3,dy=3): return f'<path fill="{a}" transform="translate({dx} {dy})" d="{d}"/><path fill="none" stroke="{t}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
def linea(d,t=TR,w=1.5): return f'<path fill="none" stroke="{t}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'
def hoja(x,y,l,a,g=.15,w=1.2):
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
def aceituna(x,y,r=8,a=0,rabo=16): return f'<g transform="translate({f(x)} {f(y)}) rotate({a})">{linea(f"M0 0V{rabo}",OL,1.4)}{forma(f"M0 {rabo}C{r*1.25} {rabo} {r*1.2} {rabo+r*2.6} 0 {rabo+r*2.7}C{-r*1.2} {rabo+r*2.6} {-r*1.25} {rabo} 0 {rabo}Z",OL,"#dcdcc8",1.6,1.5,1.5)}</g>'
def granada(x,y,r,a=0,abierta=False):
    c=f'M0 {f(-r)}C{f(r*.62)} {f(-r*1.04)} {f(r*1.08)} {f(-r*.5)} {f(r*1.02)} {f(r*.1)}C{f(r*.96)} {f(r*.66)} {f(r*.5)} {f(r*.98)} 0 {f(r*.96)}C{f(-r*.52)} {f(r*.98)} {f(-r)} {f(r*.64)} {f(-r*1.03)} {f(r*.06)}C{f(-r*1.06)} {f(-r*.5)} {f(-r*.6)} {f(-r*1.02)} 0 {f(-r)}Z'
    k=f'M{f(-r*.22)} {f(r*.95)}L{f(-r*.36)} {f(r*1.36)}L{f(-r*.13)} {f(r*1.2)}L0 {f(r*1.42)}L{f(r*.13)} {f(r*1.2)}L{f(r*.36)} {f(r*1.36)}L{f(r*.22)} {f(r*.95)}'
    s=f'<g transform="translate({x} {y}) rotate({a})">{forma(k,GR,GRA)}{forma(c,GR,GRA,1.4,4,3)}'
    if abierta:
        s+=f'<path fill="{PAPEL}" stroke="{GR}" stroke-width="1.4" d="M{f(-r*.08)} {f(-r*.68)}C{f(r*.5)} {f(-r*.62)} {f(r*.68)} {f(-r*.1)} {f(r*.5)} {f(r*.38)}C{f(r*.3)} {f(r*.68)} {f(-r*.34)} {f(r*.68)} {f(-r*.56)} {f(r*.28)}C{f(-r*.78)} {f(-r*.2)} {f(-r*.56)} {f(-r*.66)} {f(-r*.08)} {f(-r*.68)}Z"/>'
        for q,n in((0,1),(.2,6),(.39,11)):
            for i in range(n): t=6.283*i/n+q;s+=f'<circle cx="{f(-r*.04+r*q*math.cos(t))}" cy="{f(r*q*math.sin(t))}" r="{f(r*.066)}" fill="{GR}" opacity=".75"/>'
    else: s+=linea(f'M{f(-r*.7)} {f(-r*.08)}Q{f(-r*.66)} {f(-r*.5)} {f(-r*.32)} {f(-r*.68)}',GR,1.3)
    return s+'</g>'
def guarda(n,w,h,s,e=''): open(f'{O}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {e}>{s}</svg>')

# Las dos ramas unidas
s=rama([(150,72),(112,76),(66,66),(16,34)],8,44,.17,.12,5)+rama([(150,72),(188,76),(234,66),(284,34)],15,46,.1,.08,6,(30,44))
guarda('union',330,130,'<g transform="translate(14 14)">'+s+aceituna(206,74,5.5,-6,9)+aceituna(222,71,5.5,8,9)+linea('M96 74V80')+granada(96,94,14,0)+'</g>')
guarda('granada',120,150,granada(58,62,42,0,True)+hoja(58,20,34,-32,.18)+hoja(58,20,26,-148,.18))
guarda('icono',100,100,f'<circle cx="50" cy="50" r="50" fill="{PAPEL}"/>'+granada(48,42,28))

# Un solo paisaje: la Alhambra con la Sierra y el mar de olivos con el castillo de Jaén
L,LA='#b9b6a8','#f3f1ea'
def capa(d,a=PAPEL,w=1.2): return f'<path fill="{a}" stroke="{L}" stroke-width="{w}" stroke-linejoin="round" d="{d}"/>'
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
def olivo(x,y,k): return linea(f'M{f(x)} {f(y)}V{f(y-7*k)}',L,1.3)+f'<path fill="#e8e6db" stroke="{L}" stroke-width="1.1" d="M{f(x-9*k)} {f(y-7*k)}c{f(-3*k)} {f(-6*k)} {f(3*k)} {f(-11*k)} {f(8*k)} {f(-11*k)}s{f(12*k)} {f(4*k)} {f(10*k)} {f(11*k)}Z"/>'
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
    m=f'<g transform="translate(0 {-h*.5:.0f})">'+linea('M0 24V58M0 50C-28 54-46 34-50 8M0 50C28 54 46 34 50 8','#9a9c86',1.4)
    for g in(-1,1):
        for px,py,an in((20,49,-70),(37,40,-25),(47,24,-100)): m+=f'<ellipse transform="translate({g*px} {py}) rotate({g*an})" rx="10" ry="4" fill="#cbccbd"/>'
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

# Los novios en el descapotable, con el gatito y el ramo (Nos casamos)
T='#5c5f4b'
def p(d,w=2.2,a='none'): return f'<path fill="{a}" stroke="{T}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'
def rueda(x,y): return f'<g transform="translate({x} {y})">'+p('M-39 1C-40-22-22-40 1-39S40-20 39 2 20 40-1 39-39 22-39 1Z',2.4,PAPEL)+p('M-25 0C-25-15-14-25 1-25S25-13 25 1 13 25-1 25-25 14-25 0Z',1.8)+p('M-8 0C-8-5-4-8 0-8S8-4 8 0 4 8 0 8-8 5-8 0ZM0-13V-20M12-6L18-9M12 7L17 10M0 13V20M-12 7L-17 10M-12-6L-18-9',1.6)+'</g>'
s=''
# brazo y ramo
s+=p('M236 196C228 160 214 122 205 92M253 190C246 158 230 120 219 88',2.2)+p('M205 93C199 88 200 78 207 76L219 74C226 76 226 86 219 89Z',2,PAPEL)
s+=p('M208 77C206 70 204 64 200 58M213 76C213 68 213 62 214 55M218 75C220 68 224 62 228 57M209 92L203 108M214 92L213 110M217 91L222 106',1.7)
for x,y,r in((198,45,12),(214,33,13),(231,44,12),(214,51,11)):
    s+=f'<g transform="translate({x} {y})">'+p(f'M{-r} 1C{-r-3} {-r*.7:.0f} {-r*.3:.0f} {-r-4} 1 {-r+1}C{r*.6:.0f} {-r-3} {r+4} {-r*.4:.0f} {r-1} 2C{r+2} {r*.8:.0f} {r*.3:.0f} {r+3} 0 {r-1}C{-r*.6:.0f} {r+3} {-r-4} {r*.6:.0f} {-r} 1Z',1.9,PAPEL)+p(f'M-4 1C-5-5 4-6 5 0C5 5-1 6-2 2',1.5)+'</g>'
s+=p('M186 53C176 52 170 57 166 64C176 66 183 62 187 56ZM242 52C252 50 259 54 264 61C254 64 246 61 241 56ZM203 22C199 14 201 8 206 2C211 9 211 16 209 21Z',1.7,PAPEL)
s+=p('M176 24L167 17M188 12L183 2M243 18L250 9M253 30L263 25',2)
# novio
s+=p('M322 166C318 176 310 184 306 210H384C382 190 372 176 350 168Z',2.2,PAPEL)
s+=p('M330 150L328 170L350 170L351 146Z',0,PAPEL)+p('M329 156V166M351 148C350 156 351 162 354 168',2.1)
s+=p('M313 112C309 118 308 122 308 126C304 131 300 135 299 138C300 141 303 141 305 141C304 144 303 146 305 148C304 151 306 152 307 153C307 159 313 161 320 159C329 157 337 150 341 143',2.2,PAPEL)
s+=p('M311 115C306 104 312 93 324 94C340 87 357 96 357 113C358 124 355 134 350 141L345 133C344 126 341 121 336 119C327 119 320 116 317 110C316 113 314 115 311 115Z',2.2,PAPEL)
s+=p('M317 110C322 101 332 98 344 100M326 113C334 108 342 107 350 110',1.5)
s+=p('M341 140C338 143 337 146 335 148M333 146L331 151M329 150L327 155M323 152L322 157M317 154L317 158M336 151L334 155M312 153L312 156',1.4)
s+=p('M336 127C342 122 348 128 344 135C342 139 338 139 337 136',2,PAPEL)+p('M310 129C313 132 317 132 320 129M311 151C314 152 316 151 317 149',1.7)
s+=p('M329 167L318 162V175ZM329 167L341 161V175Z',1.8,PAPEL)+p('M322 178L330 208M343 176L334 208M352 180L346 190L352 194',1.7)
# novia
s+=p('M262 158C258 172 242 180 236 210H306C306 194 300 184 284 178L281 158Z',2.2,PAPEL)
s+=p('M286 112C290 118 290 122 290 127C294 132 297 136 298 139C297 142 294 142 292 142C293 145 294 147 292 149C293 152 291 153 290 154C290 160 284 162 277 160C274 160 270 157 268 154',2.2,PAPEL)
s+=p('M288 114C283 98 264 94 252 103C238 113 242 132 236 146C230 160 216 166 198 166C206 172 214 173 220 172C213 179 204 182 195 181C208 190 228 189 240 180C238 186 234 190 230 193C248 191 262 178 266 162C269 150 264 142 270 132C275 124 284 122 288 114Z',2.2,PAPEL)
s+=p('M276 106C262 108 254 118 254 132C253 148 246 160 234 166M262 128C260 146 256 160 246 172',1.5)
s+=p('M280 130C283 133 286 133 289 130M280 152C282 153 285 153 287 151',1.7)+p('M262 182C270 192 286 194 296 184M271 190V208M286 191V208',1.6)
# gatito
s+=p('M112 214C101 207 103 187 111 176C106 170 105 160 108 154L107 141L117 148C121 146 126 146 130 148L140 141L139 155C142 162 140 170 136 176C145 187 146 207 136 214Z',2.2,PAPEL)
s+=p('M136 212C150 214 160 206 158 194C157 187 150 187 150 193',2.2)+p('M123 184V198M116 206C119 203 122 204 123 207C124 204 128 203 131 206',1.5)
# coche
s+=p('M46 292C36 256 52 226 96 216C140 209 184 209 226 208C280 214 350 214 414 206C480 204 548 212 580 236C598 250 602 274 596 296L590 306H54Z',2.5,PAPEL)
s+=p('M414 206C409 180 401 152 391 128M405 206C400 182 392 156 383 131C385 126 389 125 391 128',2.2)
s+=p('M226 208C222 200 226 194 236 195C246 196 250 204 249 210',2.2,PAPEL)
s+=p('M250 212C242 244 246 282 262 304M388 210C392 244 392 278 384 304M262 304H384',1.9)+p('M362 230C368 227 376 228 379 231',2.2)
s+=p('M72 232C120 222 180 222 236 224M404 222C460 216 520 222 560 238',1.5)+p('M448 214L470 215M454 220L476 221',1.6)
s+=p('M566 246C574 240 586 246 588 258C586 268 576 270 569 264C564 258 563 250 566 246Z',2,PAPEL)+p('M573 251C579 253 581 258 580 262',1.4)+p('M52 246C46 250 45 262 49 268C56 268 59 250 52 246Z',1.8,PAPEL)
s+=p('M98 306C94 250 232 246 232 306ZM420 306C418 250 554 248 552 306Z',2.2,PAPEL)
s+=p('M562 292C580 288 604 288 614 292C619 298 616 306 608 307H564ZM36 292C46 288 70 288 82 292V307H40C31 305 30 296 36 292Z',2.2,PAPEL)
s+=rueda(165,306)+rueda(486,306)
# corazón con las iniciales
s+=p('M318 294C290 274 276 258 280 240C284 226 304 224 317 240C328 223 350 226 354 240C358 258 344 276 318 294Z',2.4,PAPEL)
s+='<g transform="translate(317.5 252) scale(.78) translate(-318 -252)">'+p('M286 263L296 240L305 263M289 255H302M332 263L334 241L342 256L350 241L352 263',2.5)+p('M325 263C317 257 312 252 316 249C321 247 321 253 315 256C308 261 317 266 324 257',2)+'</g>'
# latas y suelo
s+=p('M36 300C22 304 12 318 2 326M36 302C30 312 34 324 28 332',1.5)+p('M-22 322L-2 317L3 335L-17 340ZM-22 322C-26 326-22 338-17 340M12 330L30 329L31 346L13 347ZM12 330C8 334 9 344 13 347',1.9,PAPEL)
s+=p('M-60 348H-34M40 348H122M208 348H440M530 348H650M-50 300H-24M-66 280H-30',1.8)
guarda('novios',740,370,'<g transform="translate(76 10)">'+s+'</g>')
