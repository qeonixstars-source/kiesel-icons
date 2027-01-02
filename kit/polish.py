"""1.6 review of every single icon: redraws that the big sheets asked for."""
from touch import *
from touch import _hc
from ext import g_plus,g_minus,g_x,off
from outline import outline
import build
def lineauto(n):
    build.MODE['on']=True
    try:return center(auto(n))
    finally:build.MODE['on']=False
OLD={'wallet':lineauto('wallet')}
RR=lambda g,w=1.7:U(*[R(p,w) if p.area>14 else p for p in parts(g)])
# ---- layout
_bl=(B(7,12,3.3,9.4,2.2),B(17,12,3.3,5.8,2.2));_ln=L(2.3,(1.4,12),(22.6,12))
OV['align-center-horizontal']=U(_ln,*_bl);OO['align-center-horizontal']=U(D(_ln,*_bl),*[R(b) for b in _bl])
for k in(OV,OO):k['align-center-vertical']=rot(k['align-center-horizontal'],-90,(12,12))
OV['axis-3d']=U(line([(3.2,2.8),(3.2,20.8),(21.2,20.8)],2.5),L(2.4,(8.6,15.4),(10.6,13.4)),L(2.4,(14.4,9.6),(16.4,7.6)))
OV['chart-quadrant']=U(line([(2.6,2.6),(2.6,21.4),(21.4,21.4)],2.4),L(1.9,(13,2.6),(13,17.8)),L(1.9,(6.2,10.6),(21.4,10.6)),*[c(x,y,1.5) for x,y in((8.2,6.2),(18.2,5),(8.6,14.8),(18.2,15.4))])
def _ch(y):return L(2,(8.6,y+3.1),(12,y),(15.4,y+3.1))
OV['book-up-2']=D(OV['book'],_ch(4.9),_ch(9.4))
# ---- calendar
for n,g in(('calendar-days',U(*[c(x,y,1.05) for x in(8.2,12,15.8) for y in(13.4,17.2)])),('calendar-range',U(L(1.8,(7.8,13.4),(12.6,13.4)),L(1.8,(11.4,17.2),(16.2,17.2))))):OO[n]=U(OO['calendar'],g)
# ---- chess: one clean foot for all
for n in('chess-rook','chess-king','chess-bishop','chess-pawn'):
    P_=sorted(parts(center(raw(n))),key=lambda p:p.centroid.y);x0,y0,x1,y1=P_[-1].bounds;ft=B((x0+x1)/2,y1-2.2,(x1-x0)/2,2.2,1.9)
    rest=U(*P_[:-1]) if len(P_)>1 else P_[0];OV[n]=center(U(big(soft(D(rest,halo(ft,1.3)),.35,0)),ft))

# ---- weather
_rn=lambda *X:U(*[L(2.1,(x,19.4),(x-.9,22)) for x in X])
for k in('moon','sun'):
    g=fit(center(raw('cloud-'+k)),12.4,8.6,h=15.6);OV[f'cloud-{k}-rain']=center(U(g,_rn(6,10,14)));OO[f'cloud-{k}-rain']=center(U(fit(outline(center(raw('cloud-'+k))),12.4,8.6,h=15.6),_rn(6,10,14)))
# ---- cup
_st=[L(2,(x,2.2),(x,4.6)) for x in(6,10.2,14.4)]
def _hd(w=2.1):return soft(D(hull(c(17.6,13,3.9),c(17.6,14.4,3.9)),hull(c(17.6,13,3.9-w),c(17.6,14.4,3.9-w)),rect(0,0,16.6,24)),.2)
_cu=P((2.6,7.8,1.4),(17.4,7.8,1.4),(17.4,21.8,5),(2.6,21.8,5))
OV['coffee']=center(U(*_st,_cu,_hd()));OO['coffee']=center(U(*_st,R(_cu),_hd()))
# ---- database: three even slabs
def _sl(y,h):return soft(D(U(rect(2.6,y,21.4,y+h),ell(12,y+h,9.4,3)),ell(12,y,9.4,3)),.55,0)
OV['database']=U(ell(12,4.4,9.4,3),_sl(5.9,3.6),_sl(11,3.6),_sl(16.1,3.5));OO['database']=lineauto('database')
OV['wallet']=center(gap(D(P((1.8,3.2,3.4),(18.6,3.2,2.6),(18.6,7.2,.5),(21,7.2,2.4),(21,21.6,3.6),(1.8,21.6,3.6)),L(1.7,(5.6,7.3),(24,7.3)).intersection(rect(0,0,24,8.2))),D(B(19,14.4,3.8,2.8,1.6),c(18.4,14.4,.95)),1.3));OO['wallet']=OLD['wallet']
OV['wallet-plain']=center(D(P((1.8,3.2,3.4),(18.6,3.2,2.6),(18.6,7.2,.5),(21,7.2,2.4),(21,21.6,3.6),(1.8,21.6,3.6)),L(1.7,(5.6,7.3),(24,7.3)).intersection(rect(0,0,24,8.2)),c(15.6,12.6,1.25)))
# ---- files with a mark in the corner
_f=fit(raw('file'),13.6,11.6,h=20.6)
MK={'braces-corner':both(line([(-1.5,-4.2),(-2.7,-4),(-2.9,-1.4),(-4.3,0),(-2.9,1.4),(-2.7,4),(-1.5,4.2)],1.8),0),
 'code-corner':both(L(2,(-1.7,-2.9),(-4.5,0),(-1.7,2.9)),0),
 'chart-pie':U(D(c(-.4,.4,4.5),rect(-.4,-9,9,.4)),m(c(0,0,4.5).intersection(rect(0,-9,9,0)),.9,-.9)),
 'headphone':U(line(ar(0,.6,3.7,180,360),1.9),both(B(-3.5,2.5,1.45,2.3,1.1),0)),
 'music':U(c(-1.5,3,2.1),L(1.9,(-.3,3),(-.3,-3.9),(2.9,-2.7))),
 'scan':U(both(U(L(1.7,(-1.9,-4),(-4,-4),(-4,-1.9)),L(1.7,(-1.9,4),(-4,4),(-4,1.9))),0),c(0,0,1.5)),
 'video-camera':U(B(-1.5,0,3.5,3,1.3),P((2.9,0,.4),(5.4,-2.6,.6),(5.4,2.6,.6))),
 'volume':U(P((-4.6,-1.7,.6),(-2.9,-1.7,.3),(.2,-4.3,.8),(.2,4.3,.8),(-2.9,1.7,.3),(-4.6,1.7,.6)),arc(-.2,0,3.6,-45,45,1.8)),
 'type-corner':U(L(2.1,(-3.5,-3.3),(3.5,-3.3)),L(2.1,(0,-3.3),(0,3.7)))}
for k,g in MK.items():
    g=m(g,6.4,17.2);OV['file-'+k]=center(U(bite(_f,g,1.35),g))
_zp=U(*[B(9.2+dx,y,.95,.8,.35) for dx,y in((0,4.6),(1.4,7),(0,9.4))],D(B(9.9,14.6,1.9,2.7,1.2),c(9.9,15.4,.7)))
OV['file-archive']=D(raw('file'),_zp);OO['file-archive']=U(outline(raw('file')),_zp)
for n in('folder-archive','folder-search-2'):OO[n]=inv(raw(n))
# ---- animals
OV['fish']=center(U(D(path((5.6,12),(8,7.6,11.6,5.8,14.6,5.8),(18.8,5.8,21.6,8.8,22.8,12),(21.6,15.2,18.8,18.2,14.6,18.2),(11.6,18.2,8,16.4,5.6,12)),c(18.4,10.8,1.15),arc(18.2,12,4.6,140,220,1.5)),P((6.4,12,.8),(1.2,6.6,1.6),(2.6,12,1.4),(1.2,17.4,1.6)),P((10.4,5.6,.5),(13,2.4,1.4),(16,4.6,.5)),P((10.4,18.4,.5),(13,21.6,1.4),(16,19.4,.5))))
OV['snail']=center(U(D(c(9.8,11.8,8.2),m(sc(spir(),.95),9.8,11.8)),line([(2.4,21.4),(16.4,21.4)]+bez((16.4,21.4),(20.4,21.4),(20.6,18),(20.6,12)),2.9),L(1.7,(20.4,11),(18.9,7.2)),L(1.7,(20.8,11),(22.6,7.2)),c(18.9,7.2,1.2),c(22.6,7.2,1.2)))
_lb=c(12,14,8.2);OO['ladybug']=center(U(R(_lb,1.8),L(1.8,(12,6.4),(12,21.6)),*[c(x,y,1.15) for x in(8.2,15.8) for y in(12,16.2)],half(12,5,3.4),both(L(1.7,(9.6,2.8),(8.2,1.4)))))
# ---- plants and food
OV['rose']=center(U(D(c(12,8,6.8),m(sc(spir(),.8),12,8)),L(2.2,(12,15),(12,22.4)),both(ell(7.6,19,3.9,1.9,32))))
OV['groceries']=center(U(P((3,11.6,.9),(21,11.6,.9),(19.6,22.4,2.8),(4.4,22.4,2.8)),D(rot(D(B(16.4,8,2.3,7,2.3),*[L(1.3,(13,y+1),(18,y-1)) for y in(4,7)]),14,(16.4,8)),rect(0,10.1,24,24)),D(c(8,7.6,3.9),rect(0,10.1,24,24)),line(bez((8,4),(8,2.8),(8.6,1.8),(9.8,1.6)),1.8)))
OV['pizza']=center(U(line(bez((2.6,5.6),(8,2.2),(16,2.2),(21.4,5.6)),3.2),D(path((4,8.4),(9.2,5.8,14.8,5.8,20,8.4),(20.6,8.8,20.7,9.3,20.4,9.8),(13.2,21.6),(12.6,22.6,11.4,22.6,10.8,21.6),(3.6,9.8),(3.3,9.3,3.4,8.8,4,8.4)),c(9.2,10.8,1.5),c(14.8,11.6,1.5),c(11.9,16,1.4))))
_ct=outline(center(raw('tree-pine')));OO['christmas-tree']=center(U(fit(_ct,12,13.6,h=18),fit(O['star'],12,2.9,w=5),c(10.4,15.6,1),c(13.8,16.6,1),c(12.2,11.6,.95)))
OO['cheese']=center(U(R(P((1.8,9.2,1.2),(14.4,2.4,2.4),(22.2,6.6,2),(22.2,9.2,.6)),1.6),R(P((1.8,10.4,.6),(22.2,10.4,.6),(22.2,21.6,2.8),(1.8,21.6,2.8))),c(8,15.6,1.6),c(15.8,17.2,1.3),c(14.4,13.6,.9)))
OO['baseball']=U(R(c(12,12,11)),rot(both(arc(-1.2,12,7.6,-60,60,1.7)),-45,(12,12)).intersection(c(12,12,10.5)),rot(both(U(*[L(1.5,(6.4,y),(8.6,y)) for y in(8.6,12,15.4)])),-45,(12,12)))
# ---- things
_ar=U(L(2.2,(12,22.6),(12,3)),L(2.2,(8.6,5.6),(12,2.2),(15.4,5.6)));_bw=line(ar(12,17.6,11,200,340),2.3)
OV['bow-arrow']=center(rot(gap(U(_bw,L(1.6,(2,13.9),(12,18.8),(22,13.9))),_ar,1.2),45,(12,12)))
OV['brain-cog']=D(center(raw('brain-cog')),c(12,12,1.6))
OV['building-complex-plus']=place_badge(m(raw('building-complex'),-1,-1),g_plus(4,2.6),18.6,18.2)
def _wv(x,y):return line(bez((x,y),(x+1.6,y-1.6),(x+3,y-1.6),(x+4.6,y))+bez((x+4.6,y),(x+6.2,y+1.6),(x+7.4,y+1.6),(x+9,y)),2.1)
OV['dam']=center(U(P((2,2.6,1.6),(8,2.6,1.6),(11.4,21.4,1.6),(2,21.4,1.6)),_wv(11.2,7),_wv(12.2,12.4),_wv(13.2,17.8)))
_rl=D(B(12,8.4,10.6,4.8,2.4),L(1.6,(5.2,0),(5.2,20)),L(1.6,(18.8,0),(18.8,20)));_rb=U(D(c(12,13,3.9),c(12,13,1.4)),P((9.4,16.4,.4),(14.6,16.4,.4),(15.4,22.6,.8),(12,20.6,.5),(8.6,22.6,.8)))
OV['diploma']=center(gap(_rl,_rb,1.3))
def _rg():return [c(12+7.6*math.cos(math.radians(a)),13+7.6*math.sin(math.radians(a)),3.7) for a in(-90,30,150)]
OO['graph-ring']=lineauto('graph-ring');OV['graph-ring']=center(U(soft(D(D(c(12,13,8.7),c(12,13,6.5)),*[q.buffer(1.2) for q in _rg()]),.2),*_rg()))
OV['helicopter']=center(U(L(2.1,(6,2.6),(22,2.6)),L(2,(14,2.6),(14,6)),D(path((9.4,6.4),(15,6.4),(19.6,6.4,22.4,9.6,22.4,13.4),(22.4,15.6,21,16.8,18.8,16.8),(12.4,16.8),(9.2,16.8,8.2,14.6,7.6,12.4),(7.2,10.6),(7,8,7.6,6.4,9.4,6.4)),path((15.4,8.6),(18,8.8,19.8,10.4,20.2,12.6),(15.4,12.6))),L(2.3,(1.9,10),(9,10.4)),L(2.1,(1.9,7.4),(1.9,12.6)),L(1.9,(11.6,16),(11.6,20.6)),L(1.9,(17.6,16),(17.6,20.6)),L(2.1,(8.4,21.3),(21.4,21.3))))
_us=lambda x,y,k=1:U(c(x,y-2.3*k,2.3*k),path((x-4.2*k,y+4.4*k),(x-4.2*k,y+1.9*k,x-2.2*k,y+1.1*k,x,y+1.1*k),(x+2.2*k,y+1.1*k,x+4.2*k,y+1.9*k,x+4.2*k,y+4.4*k)))
OV['id-card-lanyard']=center(U(both(L(2.1,(6.8,1.4),(11,5.6))),D(B(12,15.4,7.8,7.4,3.2),_us(12,15.2,.95),L(1.6,(10.6,9.9),(13.4,9.9)))))
OV['jacket']=center(D(U(P((7.2,1.8,1.2),(16.8,1.8,1.2),(17.8,22.4,1.8),(6.2,22.4,1.8)),both(P((7.4,1.8,1),(4.2,3.6,2.4),(1,16.4,1.3),(4.8,17.8,1.1),(7.6,10,.4)))),P((9.2,0,0),(14.8,0,0),(12,8,.5)),L(1.6,(12,7),(12,24)),both(L(1.5,(7.9,15.4),(9.6,15.4)))))
_mk=rot(gap(P((8.2,10.6,.8),(15.8,10.6,.8),(13.8,23,1.6),(10.2,23,1.6)),c(12,6,5),1.25),45,(12,12))
OV['karaoke']=center(U(fit(_mk,11.2,13.8,h=17.6),m(U(c(-1.6,3.2,2.2),L(1.9,(-.3,3),(-.3,-3.4),(2.9,-2.2))),5.2,5.6)))
OV['lectern']=center(U(line([(16,6.4),(16,2.6),(12.4,2.6)],2.1),P((1.8,7.4,1.4),(22.2,7.4,1.4),(19.4,13.6,1.6),(4.6,13.6,1.6)),P((9.2,15,.5),(14.8,15,.5),(14.8,19.2,.3),(9.2,19.2,.3)),L(2.5,(6.2,20.8),(17.8,20.8))))
OO['light-switch']=U(R(B(12,12,7.4,10.8,3.8)),B(12,9,2.5,2.9,1.2),L(1.7,(10.3,16.2),(13.7,16.2)))
_aw=U(D(c(0,-1.4,3.5),c(0,-1.4,1.3)),P((-2.6,1.8,.3),(2.6,1.8,.3),(3,6,.6),(0,4.4,.4),(-3,6,.6)));OV['mail-badge']=place_badge(m(raw('mail'),-1,-1),_aw,18,16.6)
for s,g in(('minus',g_minus(4,2.6)),('plus',g_plus(4,2.6))):OV['map-'+s]=place_badge(m(raw('map'),-1,-1),g,18.6,18.4)
OV['medal']=center(U(D(c(12,15.8,6.9),digit(1,12,15.8,7,2)),both(P((3.6,1.4,1.2),(8.8,1.4,.8),(11.3,6.2,.4),(11.3,7.6,.3),(7.6,8.8,.6)))))
OV['microscope']=center(U(B(8.6,7.6,2.8,4.6,1.4),L(2.4,(7.6,1.9),(9.6,1.9)),L(2.2,(4.6,15.6),(12.6,15.6)),line([(12.8,6)]+ar(12.6,13.2,7.2,-82,62),2.4),L(2.5,(3.6,21.4),(20.4,21.4))))
OV['park']=center(U(fit(raw('tree-deciduous'),7.2,11.6,h=20.6),L(2,(15.6,13.4),(22.4,13.4)),L(2.2,(15,17.2),(22.9,17.2)),L(2,(16.4,17.2),(16.4,21)),L(2,(21.5,17.2),(21.5,21))))
_ru=rot(D(B(12,12,3.5,11.4,1.4),*[L(1.5,(14,y),(17,y)) for y in(4.4,7.6,16.4,19.6)]),-45,(12,12));_pc=rot(D(P((9.2,.8,1.4),(14.8,.8,1.4),(14.8,18,.6),(12,23.6,1),(9.2,18,.6)),L(1.4,(8,4.6),(16,4.6))),45,(12,12))
OV['pencil-ruler']=center(gap(_ru,_pc,1.3))
OV['printer-3d']=center(U(line([(2.8,21.2),(2.8,2.8),(21.2,2.8),(21.2,21.2)],2.3),P((9,5.4,.5),(15,5.4,.5),(15,8.2,.6),(12,11.2,.7),(9,8.2,.6)),B(12,16,3.3,2.4,1),L(2.2,(7,21.2),(17,21.2))))
OV['radius']=D(c(12,12,11),c(12,12,2.3),L(1.9,(12,12),(18.4,18.4)),c(18,18,1.7))
_sr=lineauto('saudi-riyal');OV['saudi-riyal']=center(_sr.buffer(.12))
OV['shower-head']=center(rot(U(L(2.5,(12,1.6),(12,5)),half(12,12,7.2).buffer(.1),L(2.2,(4.4,14.4),(19.6,14.4)),*[c(x,y,1.15) for x,y in((7.4,18.2),(12,18.2),(16.6,18.2),(9.6,21.8),(14.4,21.8))]),-45,(12,12)))
OV['smartphone-user-round']=place_badge(m(B(9.6,11,7.2,10.4,3.4),0,0),_us(0,0,1.25),17.2,16.4)
OV['tent-tree']=center(U(gap(fit(raw('tree-pine'),17.8,11.2,h=20.4),D(P((8.6,7.4,1.6),(17.4,21.6,1.2),(.2,21.6,1.2)),P((8.6,13.6,.6),(12.2,23,0),(5,23,0))),1.3)))
OV['toy-brick']=center(U(B(7,5,3.5,2.6,1.3).union(rect(3.5,5,10.5,7.5)),B(17,5,3.5,2.6,1.3).union(rect(13.5,5,20.5,7.5)),P((1.8,9,1),(22.2,9,1),(22.2,21.2,3),(1.8,21.2,3))))
_b1=P((7,1.6,1.6),(20.4,1.6,1),(18.4,14,.7),(8.8,14,.7));_b2=P((8.8,15.4,.7),(18.4,15.4,.7),(20.2,22.6,1.8),(7,22.6,1.8))
OO['blender']=center(U(R(_b1,1.7),L(1.7,(13.2,5.8),(16,5.8)),L(1.7,(13.2,9.4),(15.8,9.4)),line([(7.4,3.4),(3.8,3.4),(3.8,10.6)],2),R(_b2,1.5),c(13.6,19.1,1)))
OO['mailbox']=center(U(R(P((1.4,4,5.6),(22.6,4,5.6),(22.6,17,2),(1.4,17,2))),L(1.7,(11.6,5),(11.6,16)),L(1.7,(5.6,10),(8,10)),L(1.7,(15.4,12.4),(15.4,9),(18.2,9)),L(2.4,(12,18.4),(12,22.4))))
OO['volume-off']=off(outline(center(raw('volume-1'))))
# own icons seen through their filled shape
INV=('multiple-choice','ui-search-bar')
_pb=B(12,12,10.8,4,4);OO['ui-progress-bar']=U(R(_pb,1.7),L(2.4,(5.6,12),(12.6,12)))
raw.cache_clear()
for n in('ball-wave',):NEW[n]=U(fit(OV['beach-ball'],12,8.2,h=13.6),line([(1.8+i*.51,20.2-.9*math.sin(i*.63)) for i in range(41)],2.2))
for n in('karaoke','coffee','lectern','jacket','snail','rose','groceries','dam','diploma','graph-ring','id-card-lanyard','medal','microscope','park','pizza','fish','helicopter','toy-brick','bow-arrow','chocolate-bar'):
    if n in OV:NEW.setdefault(n,OV[n])
# ---- second look
OV['chess-rook']=center(U(D(P((5.4,1.6,1),(18.6,1.6,1),(18.6,7.4,2.2),(5.4,7.4,2.2)),L(1.7,(9.7,0),(9.7,3.2)),L(1.7,(14.3,0),(14.3,3.2))),P((8.4,8.9,.4),(15.6,8.9,.4),(17,16.4,.5),(7,16.4,.5)),B(12,20,7.2,2.2,1.9)))
OV['ball-wave']=NEW['ball-wave']
OO['jacket']=RR(OV['jacket'],1.6)
OV['lectern']=center(U(line([(16,6.4),(16,2.6),(12.4,2.6)],2.1),P((1.8,7.4,1.4),(22.2,7.4,1.4),(19.4,13.6,1.6),(4.6,13.6,1.6)),rect(9.4,15.1,14.6,20.5),L(2.5,(6.2,20.8),(17.8,20.8))))
from outline import badge
# ---- 1.6.1: Lucide's own poses, filled with clean cuts
from svgpathtools import parse_path as _pp
# ---- languages: two bubbles with tails (picked by the owner)
def _wen(x,y,s,w):
    k=s/5
    g=U(L(w,(-5*k,-2.7*k),(5*k,-2.7*k)),L(w,(0,-5.2*k),(0,-2.7*k)),line(bez((3.1*k,-2.7*k),(2.4*k,1*k),(-.5*k,3.9*k),(-4.5*k,5.3*k)),w),line(bez((-3.1*k,-2.7*k),(-2.4*k,1*k),(.5*k,3.9*k),(4.5*k,5.3*k)),w))
    return m(g,x,y)
def _a(x,y,h,w,qf=.47,f=.72):
    t=y-h/2+w/2;b=y+h/2-w/2;q=(b-t)*qf
    return soft(U(L(w,(x-q,b),(x,t),(x+q,b)),L(w*.88,(x-q*f,t+(b-t)*f),(x+q*f,t+(b-t)*f))),0,.1)
def _wn(x,y,s,w,f=3.3,h=5.3):
    k=s/5;X=lambda q:line(bez((q*f*k,-2.5*k),(q*2.5*k,.9*k),(-q*.6*k,3.7*k),(-q*4.7*k,h*k)),w)
    return soft(m(U(L(w,(-5*k,-2.5*k),(5*k,-2.5*k)),L(w,(0,-5.4*k),(0,-2.5*k)),X(1),X(-1)),x,y),0,.06)
def _bb(x,y,a,b,r,side):
    k=-1 if side=='l' else 1
    return U(B(x,y,a,b,r),P((x+k*(a-1),y+b-3,.5),(x+k*(a-6.2),y+b-.6,.5),(x+k*(a-1),y+b+3.1,1)))
_b1,_b2=_bb(8.4,7.2,7.6,6.5,4.3,'l'),_bb(16.7,16.4,6.7,5.8,3.9,'r')
OV['languages']=center(U(D(soft(D(_b1,_b2.buffer(1.3)),.3,0),_wn(7.6,6.1,3.2,1.25,3.6,4.8)),D(_b2,_a(16.7,16.2,7.8,1.4,.5,.74))))
OO['languages']=center(U(soft(D(R(_b1,1.6),_b2.buffer(1.2)),.3,0),_wn(7.8,6.7,2.75,1.3,3.7,4.9),R(_b2,1.6),_a(16.7,16.3,6.2,1.25,.5,.77)))
def _reg(d,w=1.0,n=24):
    """closed region of an svg path, grown by half a stroke"""
    return Polygon([(z.real,z.imag) for q in _pp(d) for z in (q.point(i/n) for i in range(n))]).buffer(0).buffer(w,quad_segs=Q)
def _ln(d,w,n=24):return line([(z.real,z.imag) for q in _pp(d) for z in (q.point(i/n) for i in range(n+1))],w)
for n in('rat','origami','salad'):OO[n]=lineauto(n)
_tail=_reg('M11 6.5a4.5 4.5 0 1 0-9 0 2.5 2.5 0 0 0 5 0C7 10 3 11 3 17c0 2.8 2.2 5 5 5h2V15Z',1)
_sq=U(_reg('M18 6a4 4 0 0 0-4 4 7 7 0 0 0-7 7c0 3 2 5 4 5h5L15 19l4-2h1a2 2 0 0 0 2-2v-2a4 4 0 0 0-4-4Z',1),P((14,9,.6),(18.4,2.4,.9),(19.4,8.4,.4)),L(2,(9,22),(16,22)))
_hp=_reg('M13 17a3 3 0 0 1 2.2 5H16a3 3 0 0 1 3-3h4v8h-4Z',.01)
def _cutbody(b,t,w=1.35):return U(soft(D(t,halo(b,w)),.4,.3),b)
_body=D(_sq,c(18,13,1.2),_ln('M12.6 17a3.2 3.2 0 0 1 3 2.6',1.6))
OV['squirrel']=center(_cutbody(_body,U(_reg('M11 6.5a4.5 4.5 0 1 0-9 0 2.5 2.5 0 0 0 2.4 2.5C4.4 11 3 13 3 17c0 2.8 2.2 5 5 5L8 17C8 12 11 11 11 6.5Z',1))))
_rb_=U(_reg('M12 7.04A7 7 0 0 0 4 14.015 4 4 0 0 0 8 18H16a3 3 0 0 1 1.5-3.4L20.4 13.49a1.5 1.5 0 0 0 1.5-2.1L20 8.8 17 4.9Z',1),c(19,6,4))
OV['rat']=center(U(D(U(_rb_,soft(D(c(13.6,5,3.9),c(19,6,5.35)),.5,0)),c(17.3,11.9,1.2),arc(19,6,4.7,166,215,1.4),_ln('M11 13a3.2 3.2 0 0 1 2.6 3.2',1.6)),L(2.1,(8,18),(16,18)),_ln('M8 18H4a2 2 0 0 0 0 4h9',2.1)))
_ol=OO['origami'];_oh=sorted([Polygon(h) for p in parts(_ol) for h in p.interiors],key=lambda h:-h.area)
OV['origami']=D(silhouette(_ol),*[h.buffer(.12) for h in _oh[1:]])   # wing filled, the other folds stay open
_lf=m(_reg('M19.496 12a2.5 2.5 0 0 0 .399-2.214A2 2 0 0 0 20.32 6.5 2 2 0 0 0 19 3a2 2 0 0 0-1.5.68 2 2 0 0 0-3.287.424 2.5 2.5 0 0 0-3.189 2.06A3 3 0 0 0 12 12Z',1),0,-.9)
_lf=soft(D(_lf,rect(0,10.3,24,24),L(1.6,(11.6,11.5),(16,7.1))),.25,0);_to=soft(D(c(8,9.3,4.3),rect(0,10.3,24,24),_lf.buffer(1.3),hull(c(13,6,3),c(13.5,9,3.4))),.3,0)
OV['salad']=center(U(_to,_lf,_reg('M4 12.8a1 1 0 0 0-.99 1.133A9 9 0 0 0 12 21a9 9 0 0 0 8.99-7.067A1 1 0 0 0 20 12.8z',1),L(2.2,(8,21.4),(16,21.4))))
def _sz(g):x0,y0,x1,y1=g.bounds;return center(sc(g,min(22.4/(x1-x0),22.4/(y1-y0)),(12,12)))
OO['squirrel']=center(U(*[_ln(d,1.95) for d in('M15.236 22a3 3 0 0 0-2.2-5','M16 20a3 3 0 0 1 3-3h1a2 2 0 0 0 2-2v-2a4 4 0 0 0-4-4V4','M18 6a4 4 0 0 0-4 4 7 7 0 0 0-7 7c0-5 4-5 4-10.5a4.5 4.5 0 1 0-9 0 2.5 2.5 0 0 0 5 0C7 10 3 11 3 17c0 2.8 2.2 5 5 5h10')],c(18,13,1.2)))
def _blade(x,y,l,w,a):
    b=path((x,y-w/2),(x-l*.55,y-w/2),(x-l*.82,y-w/2,x-l*.95,y-w*.05,x-l,y+w*.5),(x,y+w/2)).buffer(.25);return b,rot(b,a,(x,y))
def kA(o):
    h=B(12,18.4,10.8,3.9,3.9);b=_blade(19,15.2,18.5,5.6,42)[1];b=D(b,h.buffer(1.3));p=(c(5.2,18.4,1.15),c(18.8,18.4,1.15))
    return U(R(h),*p,R(b)) if o else U(D(h,*p),b)
OV['pocket-knife']=_sz(kA(0));OO['pocket-knife']=_sz(kA(1))
for s,g in(('minus',g_minus(4,2.6)),('plus',g_plus(4,2.6))):OO['map-'+s]=center(badge(m(lineauto('map'),-1,-1),m(g,18.6,18.4)))
_t1=D(P((7.2,8.4,1.5),(14.6,21.6,1.2),(-.2,21.6,1.2)),P((7.2,14.4,.6),(10.4,23,0),(4,23,0)));_t2=m(sc(raw('tree-pine'),.82,(12,12)),7.3,.9)
OV['tent-tree']=center(gap(_t2,_t1,1.2));OO['tent-tree']=center(gap(outline(_t2),_t1,1.2))
OO['download']=raw('download');OO['dot']=raw('dot')
OO['pizza']=center(U(line(bez((2.6,5.6),(8,2.2),(16,2.2),(21.4,5.6)),3),R(path((4,8.4),(9.2,5.8,14.8,5.8,20,8.4),(20.6,8.8,20.7,9.3,20.4,9.8),(13.2,21.6),(12.6,22.6,11.4,22.6,10.8,21.6),(3.6,9.8),(3.3,9.3,3.4,8.8,4,8.4)),1.8),c(9.8,11.4,1.2),c(14.2,12,1.2),c(12,15.8,1.1)))
raw.cache_clear()
LADY=OO.pop('ladybug')
def late(N):
    """not filled versions of own icons; needs the finished list N of new.py"""
    raw=lambda n:center(N[n][2])
    OO['whale']=inv(raw('whale'))
    OO['mushroom']=inv(raw('mushroom'),1.7)
    OO['candle']=center(U(RR(raw('candle'),1.6)))

    OO['lantern']=inv(center(raw('lantern')),1.5)
    _md=center(raw('meditation'));_hd_=min(parts(_md),key=lambda p:p.centroid.y)
    OO['meditation']=D(_md,c(_hd_.centroid.x,_hd_.centroid.y,1.35))
    OO['treasure-chest']=RR(center(raw('treasure-chest')),1.7)
    _sd=sorted(parts(center(raw('sim-dual'))),key=lambda p:-p.area)
    OO['sim-dual']=U(*[R(silhouette(p),1.6) for p in _sd[:2]],*[D(silhouette(p),p) for p in _sd[:2]]) if len(_sd)>1 else OO.get('sim-dual') or outline(center(raw('sim-dual')))
    OO['ladybug']=LADY
    for n in('temperature-up','temperature-down'):
        P=sorted(parts(raw(n)),key=lambda p:p.centroid.x);OO[n]=U(outline(P[0]),*P[1:])
