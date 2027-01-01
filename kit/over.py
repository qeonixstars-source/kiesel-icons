from build import *
import build
from masters import *
O.pop('file-plus',None)
build.SIL['house']=silhouette(cen(soft(U(poly([(12,1.4,2.6),(22.8,10.6,1.9),(20.2,13.4,1.4),(3.8,13.4,1.4),(1.2,10.6,1.9)],.6),poly([(4.3,10,0),(19.7,10,0),(19.7,21.8,3.2),(4.3,21.8,3.2)])),.35,.4)))
OV['message-square']=sc(to24(bub()),1.1,(12,12))
OV['dot']=c(12,12,2.4)
OV['cog']=mv(D(soft(U(c(0,0,8.1),*[rot(line([(0,-6),(0,-9.2)],3.1),i*36) for i in range(10)]),.3,.8),c(0,0,3.2)),12,12)
CL|=set('''air-vent bug-play bug-stop bug-x biceps-flexed monitor-pc monitor-smartphone monitor-speaker wallet-minimal speech book-open-check messages-circle houses rows-2-plus-top rows-2-plus-bottom columns-2-plus-left columns-2-plus-right soap-dispenser-droplet smartphone-user-round square-check-big circle-check-big cast import picture-in-picture picture-in-picture-2 metronome baby bot-message-square train-high-speed id-card-lanyard'''.split())
# clouds: master cloud, weather/actions below get an outline
CLOUD=O['cloud']
def cloud(n,w=None):
    ls=lines(n);big=max(ls,key=lambda l:l.length);x0,y0,x1,y1=big.bounds;rest=[l for l in ls if l is not big]
    w=(x1-x0)+2.1;b=fit(CLOUD,w=w);b=mv(b,(x0+x1)/2-12,y0-1.05-b.bounds[1]);return b,rest,(x0,y0,x1,y1)
for n in ALL:
    if n.startswith('cloud-') and n not in('cloud-off','cloud-sun','cloud-moon'):
        b,rest,bx=cloud(n);suf=n[6:]
        low=[l for l in rest if l.centroid.y>bx[1]+4 and bx[0]-1<=l.centroid.x<=bx[2]+1]
        if n in('cloud-moon-rain','cloud-sun-rain'):low=[l for l in rest if l.length>.05 and abs(l.coords[0][0]-l.coords[-1][0])<.5 and l.centroid.y>16]
        sky=[l for l in rest if l not in low]
        S={'check':g_check(2.6),'cog':g_gear(4.6,8,1.5),'download':g_arrow(180,1.25),'upload':g_arrow(0,1.25),'sync':g_sync(3.7,2.2),'backup':g_ccw(3.6,2.3),'exclamation-point':sc(g_excl(),1.05),'lightning':sc(cen(MM['zap'],0,0),.62)}
        if suf in S:
            g=mv(S[suf],12,0);g=mv(g,0,21.6-g.bounds[3])
        else:
            m=2.5;g=stroke(low,m);k=b.bounds[3]
            if g.bounds[1]<k-3.2:g=mv(g,0,min(23-g.bounds[3],k-2.4-g.bounds[1]))
        r=U(bite(b,g,1.35),g)
        if sky:
            s=solidify(sky);r=U(bite(s,b,1.35,.4,.8),r)
        OV[n]=r
# clocks
disc=c(12,12,11)
def hands(ls):return soft(U(*[l.buffer(1.2,quad_segs=Q) for l in ls]),.3,0)
for i in range(1,13):
    h=[l for l in lines(f'clock-{i}') if not closed(l)];OV[f'clock-{i}']=D(disc,hands(h))
ck=D(c(12,12,10.4),hands([LineString([(11.6,6.4),(12,12.2),(14.6,14.4)])]))
def place_badge(base,g,x=17.6,y=17.6): g=mv(g,x,y);return center(U(bite(base,g,1.35),g))
G_={'arrow-down':g_arrow(180,1.15),'arrow-up':g_arrow(0,1.15),'arrow-left':g_arrow(-90,1.15),'arrow-right':g_arrow(90,1.15),'check':g_check(2.6),'plus':g_plus(4,2.6),'x':g_x(4.1,2.6),'minus':g_minus(4,2.6),'exclamation-point':sc(g_excl(),1.1)}
for s,g in G_.items():
    if f'clock-{s}' in ALL:OV[f'clock-{s}']=place_badge(mv(ck,-.8,-.8),g,18.6,18.4)
# batteries: hollow master battery, charge sits in the window
BT=O['battery'];bx=3.7+0
hole=max((Polygon(h) for p in parts(BT) for h in p.interiors),key=lambda q:q.area);hx,hy=(hole.bounds[0]+hole.bounds[2])/2,12;L0=hole.bounds[0]
bar=lambda i:line([(L0+2.75+i*3.75,10.4),(L0+2.75+i*3.75,13.6)],2.5)
OV['battery-low']=U(BT,bar(0));OV['battery-medium']=U(BT,bar(0),bar(1));OV['battery-full']=U(BT,bar(0),bar(1),bar(2))
OV['battery-charging']=U(BT,mv(sc(cen(MM['zap'],0,0),.36),hx,hy));OV['battery-plus']=U(BT,mv(g_plus(3,2.1),hx,hy));OV['battery-exclamation-point']=U(BT,mv(sc(g_excl(),.82),hx,hy-.25))
# lenses
def lens(g):
    return center(U(D(c(10.3,10.3,8.9),mv(g,10.3,10.3)) if g is not None else c(10.3,10.3,8.9),line([(16.4,16.4),(21.4,21.4)],2.7)))
OV['search-check']=lens(g_check(2.5));OV['search-x']=lens(g_x(3.8));OV['search-code']=lens(g_chev(1.05));OV['search-exclamation-point']=lens(sc(g_excl(),1.05));OV['search-slash']=lens(line([(-2.8,2.8),(2.8,-2.8)],2.4))
OV['zoom-in']=lens(g_plus(4,2.4));OV['zoom-out']=lens(g_minus(4,2.4))
sr=U(D(c(10.3,11.3,8.6),c(10.3,11.3,5.75)),box(19.2,20.2,3,1.9,1,45))
OV['search-plus']=place_badge(sr,g_plus(3.8,2.4),17.8,4.8);OV['search-sparkles']=place_badge(sr,U(g_spark(4.3),),17.8,5)
# people
def crowd_round():
    t=mv(dome(),6,0);s=mv(A.scale(dome(),.78,.8,origin=(125,229)),-56,0).difference(U(t.buffer(14,quad_segs=Q),c(131,85,54)));s=big(s);s2=A.scale(s,-1,1,origin=(131,0))
    return fit(T(U(c(131,85,40),c(60,104,27),c(202,104,27),t,soft(s,4,0),soft(s2,4,0)),131,137),w=22)
CR=grp(True);OV['users-round']=O['user-round-group'];OV['users-round']=crowd_round()
OV['users-plus']=place_badge(mv(sc(O['users'],.95,(12,12)),-.6,-1),g_plus(3.8,2.45),18.6,17.6)
OV['users-round-plus']=place_badge(mv(sc(OV['users-round'],.95,(12,12)),-.6,-1),g_plus(3.8,2.45),18.6,17.6)
for n,h in(('users-collaboration',False),('users-round-collaboration',True)):
    u=fit(full(h),0,0,h=10.4);OV[n]=center(U(mv(u,6.2,6.6),mv(u,17.8,17.4),arc(12,12,9.6,-72,-14,2.4),arc(12,12,9.6,108,166,2.4)))
# misc
OV['star-half']=center(soft(D(O['star'],Polygon([(12.1,0),(24,0),(24,24),(12.1,24)])),.5,0))
hs=fit(O['house'],0,0,h=9.6);OV['map-pin-house']=place_badge(mv(O['map-pin'],-1.4,-.6),hs,17.8,17.6);OV['map-pin-pen']=place_badge(mv(O['map-pin'],-1.4,-.6),g_pen(9.4),17.9,17.4)
OV['shopping-cart-minus']=place_badge(mv(O['shopping-cart'],-.4,1),g_minus(3.8,2.5),18.6,4.6);OV['shopping-cart-plus']=place_badge(mv(O['shopping-cart'],-.4,1),g_plus(3.8,2.5),18.4,5)
ms=box(12,12,7.6,11,6.6)
def mouse(sx):
    seg=ms.intersection(Polygon([(12,0),(24,0),(24,9.6),(12,9.6)]));r=soft(D(ms,LineString([(12.0,0),(12,9.6),(24,9.6)]).buffer(.75,cap_style='flat',join_style='mitre')),.4,0);lo=big(r)
    fill=min(parts(r),key=lambda q:q.area);rr=D(fill,fill.buffer(-1.7,quad_segs=Q));g=U(lo,fill);return g if sx>0 else A.scale(g,-1,1,origin=(12,0))
OV['mouse-right']=mouse(1);OV['mouse-left']=mouse(-1)

# corner marks on own bodies
A_=lambda n:raw(n)
SQ=raw('square')
OV['square-pen']=place_badge(mv(SQ,-.9,.9),g_pen(12),17.4,6.4)
OV['square-mouse-pointer']=place_badge(mv(SQ,-.9,-.9),fit(raw('mouse-pointer-2'),0,0,h=10.5),17.6,17.4)
OV['square-sparkles']=place_badge(D(mv(SQ,-.9,.9),mv(g_spark(2.7),8.4,15.4)),g_spark(5.2),17.2,6.6)
OV['square-plus-corner']=place_badge(mv(SQ,-.9,-.9),g_plus(4.1,2.6),18.2,18)
OV['square-kanban-plus']=place_badge(mv(raw('square-kanban'),-.9,-.9),g_plus(4,2.6),18.4,18.2)
OV['square-round-corner']=poly([(2.6,2.6,4.6),(21.4,2.6,17),(21.4,21.4,4.6),(2.6,21.4,4.6)],.58)
for s,g in(('minus',g_minus(4,2.6)),('plus',g_plus(4,2.6)),('x',g_x(4,2.55))):OV['app-window-mac-'+s]=place_badge(mv(raw('app-window-mac'),-.4,-.9),g,18.3,17.4)
OV['face-slightly-smiling-plus']=place_badge(mv(sc(raw('face-slightly-smiling'),.94,(12,12)),-.8,.8),g_plus(4,2.6),18.3,5.4)
OV['notebook-dot']=place_badge(mv(raw('notebook'),-.6,.9),c(0,0,3.6),18.2,5.2);OV['notebook-pen']=place_badge(mv(raw('notebook'),-.6,.9),g_pen(11),18,7)
OV['columns-3-cog']=place_badge(mv(raw('columns-3'),-.9,-.9),g_gear(4.7,8,1.55),17.6,17.4)
OV['house-plug']=D(build.SIL['house'],mv(fit(raw('plug'),0,0,h=10.2),12,13.2))
OV['certificate']=place_badge(D(box(12,12,10.4,8.4,4.4),line([(6.4,8.6),(13.6,8.6)],2.1),line([(6.4,12.6),(10,12.6)],2.1)),fit(raw('award'),0,0,h=11.6),17.4,16.2)
OV['file-text-sparkles']=place_badge(mv(raw('file-text') if 0 else D(raw('file'),line([(8.4,13),(13,13)],2),line([(8.4,17),(11.4,17)],2)),-.6,-.4),g_spark(4.9),17.6,17.4)
OV['external-link']=place_badge(mv(box(12,12,9.4,9.4,4.8),-1.4,1.4),rot(g_arrow(0,1.35),45),17.8,6)

MO=mv(raw('monitor'),-.6,.8)
OV['screen-share']=place_badge(MO,rot(g_arrow(0,1.3),45),18.6,5.8)
ph=D(box(0,0,3.9,6.6,2.3),c(0,3.9,1.05))
OV['monitor-smartphone']=place_badge(mv(raw('monitor'),-1,-1.4),ph,18.8,16)
OV['picture-in-picture-2']=place_badge(mv(box(12,12,10.4,8.6,4.4),-1,-1),box(0,0,4.9,3.9,2.2),17.6,17)
for n,b in(('square-check-big',mv(SQ,-1,1)),('circle-check-big',mv(raw('circle'),-.7,.7))):OV[n]=place_badge(b,sc(g_check(1.75),1.75),15.4,9.2)
def cols(a):
    g=U(D(box(9.1,12,6.9,10,4),mv(g_plus(3.7,2.3),9.1,12)),box(20.0,12,2.2,10,1.9));return center(rot(g,a,(12,12)))
OV['columns-2-plus-left']=cols(0);OV['columns-2-plus-right']=cols(180);OV['rows-2-plus-top']=cols(90);OV['rows-2-plus-bottom']=cols(-90)
OV['spade']=center(U(rounded(U(*[Polygon(l.coords).buffer(0) for l in lines('spade') if l.length>15]).buffer(1.05,quad_segs=Q)),stroke([LineString([(12,17),(12,21.6)])],2.6)))
