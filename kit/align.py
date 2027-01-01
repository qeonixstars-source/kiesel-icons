"""1.3: fewer parts, one clear cut per icon. Loaded by simple.py before anything uses these bases."""
from build import *
import build,over
L=lambda w,*p:line(list(p),w)
P=lambda *p,k=.6:poly(list(p),k)
m=mv
B=box
# book: one cover, one page slot that opens to the right
OV['book']=soft(D(P((3.6,1.8,4.6),(20.4,1.8,4),(20.4,22.2,2.6),(3.6,22.2,4.6)),line([(8,18),(26,18)],1.9)),.35,0)
# parcel seen from the front: tape and label
OV['package']=soft(D(B(12,12,10.2,10.2,5.6),Polygon([(9.3,0),(14.7,0),(14.7,8.9),(9.3,8.9)]).buffer(-.5).buffer(.5),L(1.9,(14.6,17.6),(17.6,17.6))),.45,0)
PK=soft(D(B(12,12,10.2,10.2,5.6),Polygon([(9.3,0),(14.7,0),(14.7,8.9),(9.3,8.9)]).buffer(-.5).buffer(.5)),.45,0)   # without label, for badges
build.PLAIN['package']=PK
def hexa(r,d): return P(*[(12+r*math.sin(math.radians(60*i)),12-r*math.cos(math.radians(60*i)),d) for i in range(6)])
OV['box']=D(hexa(11.3,3),soft(U(L(1.9,(7.5,9.5),(12,12.1),(16.5,9.5)),L(1.9,(12,12.1),(12,17.3))),0,.3))
def glass():
    return soft(U(P((5.2,2.6,0),(18.8,2.6,0),(18.8,6.4,3),(13.6,12,1.6),(18.8,17.6,3),(18.8,21.4,0),(5.2,21.4,0),(5.2,17.6,3),(10.4,12,1.6),(5.2,6.4,3)),L(2.4,(4.4,2.4),(19.6,2.4)),L(2.4,(4.4,21.6),(19.6,21.6))),.2,.5)
OV['hourglass']=D(glass(),P((8.3,5.3,.8),(15.7,5.3,.8),(12,9.5,1.1)),arc(12,20.6,4.1,212,328,1.7))
dia=P((12,2.8,2.6),(23.2,9,2.2),(12,15.2,2.6),(.8,9,2.2))
OV['graduation-cap']=U(dia,soft(D(path((5.4,9),(18.6,9),(18.6,16.6),(18.6,18.2,15.6,20.6,12,20.6),(8.4,20.6,5.4,18.2,5.4,16.6)),dia.buffer(1.4,quad_segs=Q)),.5,0),L(2.1,(21.3,9.6),(21.3,17.2)))
# paper plane in one piece
pl=D(P((2.4,2.2,3),(23,12,3.4),(2.4,21.8,3),(6.2,12,2.4)),L(1.9,(4,12),(12,12)))
OV['send-horizontal']=pl;OV['send']=center(rot(pl,-45,(12,12)))
def door(box_,x0,x1):
    a=soft(U(L(2.3,(x0,12),(x1-.5,12)),L(2.3,(x1-3.5,8.3),(x1,12),(x1-3.5,15.7))),0,.3);return U(soft(D(box_,halo(a,1.35)),.4,0),a)
OV['log-in']=door(B(15,12,7.4,10.3,4.4),2,15.4);OV['log-out']=door(B(9,12,7.4,10.3,4.4),9,21.8)
g6=mv(D(soft(U(c(0,0,7.9),*[rot(L(5.6,(0,-4),(0,-8.1)),i*60) for i in range(6)]),.3,1.2),c(0,0,3.7)),12,12)
O['settings']=g6
tg=O['tag'];ft=fit(tg,14,10,h=17.6);bk=m(ft,-4.2,4.2)
OV['tags']=U(soft(big(D(bk,halo(ft,1.35),Polygon([(0,0),(12,0),(12,10.4),(0,10.4)]))),.6,0),ft)
OV['sun-dim']=U(c(12,12,5.3),*[c(12+9.6*math.cos(math.radians(45*i)),12+9.6*math.sin(math.radians(45*i)),1.2) for i in range(8)])
build.BODY.update({'book':(12,8.9),'package':(12,13.2)})
OV['book-search']=soft(D(OV['book'],mv(g_search(.95),12,8.9)),.25,0)
# one star shape everywhere
OV['sparkle']=fit(g_spark(5),12,12,size=21.6)
OV['sparkles']=U(fit(g_spark(5),10.6,13.2,size=18.8),mv(g_spark(3.7),19.3,4.7),c(3.7,20.3,1.7))
for _n in('broom-sparkles','mop-sparkles','toothbrush-sparkles','wand-sparkles'):
    o=[]
    for p in parts(auto(_n)):
        x0,y0,x1,y1=p.bounds;w=x1-x0
        o.append(mv(g_spark(3.7 if w>5.2 else 2.7),(x0+x1)/2,(y0+y1)/2) if w<7.5 and abs(w-(y1-y0))<.8 else p)
    OV[_n]=U(*o)
