"""1.2: calm hand, pointer, palm tree and stylus shapes; everything that uses them follows"""
from build import *
import over,align,fresh
L=lambda w,*p:line(list(p),w)
m=mv
# ---- hands: capsule fingers on one soft palm
def palm_(top=11.6): return path((5.9,top),(21.9,top),(21.9,15),(21.9,19.8,18.6,22.8,14,22.8),(10.9,22.8,9,22.3,7.25,20.46),(5.9,18.4))
THUMB=L(3.7,(3.2,13.4),(8.6,19.2))
def fing(x,y): return L(3.1,(x,y),(x,14))
def handg(tops): return soft(U(palm_(),THUMB,*[fing(x,y) for x,y in zip((7.45,11.75,16.05,20.35),tops)]),.25,.45)
OV['hand']=handg((5.2,2.8,3.6,6.4))
knuck=lambda *xs:U(*[L(1.25,(x,7),(x,12.4)) for x in xs])
body=lambda top,e=(7.45,20.46):path((7.1,top+3),(7.1,top+1,8.4,top,10,top),(18,top),(20.6,top,21.9,top+1.6,21.9,top+4),(21.9,15.2),(21.9,19.8,18.8,22.8,14.4,22.8),(11.2,22.8,9.2,22.3,*e),(7.1,18.4))
OV['pointer']=soft(D(U(body(9.6),L(3.9,(9.05,3.4),(9.05,15)),L(3.7,(3.6,13.6),(8.8,19.2))),L(1.3,(13.1,8),(13.1,12.3)),L(1.3,(17.4,8),(17.4,12.3))),.25,.4)
OV['hand-metal']=soft(D(U(body(9.6),L(3.7,(8.95,3.4),(8.95,15)),L(3.7,(20.05,3.9),(20.05,15)),L(3.7,(3.6,13.6),(8.8,19.2))),L(1.3,(14.5,8),(14.5,12.3))),.25,.4)
OV['hand-grab']=soft(D(U(body(7.4,(7.38,19.78)),L(3.7,(3.8,12.6),(8.8,18.6))),L(1.3,(11,6),(11,10.6)),L(1.3,(14.6,6),(14.6,10.6)),L(1.3,(18.2,6),(18.2,10.6))),.25,.4)
fb=box(12,12,9.6,9.8,6)
OV['hand-fist']=soft(D(fb,L(1.35,(7.4,0),(7.4,8)),L(1.35,(12,0),(12,8)),L(1.35,(16.6,0),(16.6,8)),line([(2,10.9)]+[(13.6+2.05*math.cos(math.radians(a)),12.95+2.05*math.sin(math.radians(a))) for a in range(-90,91,6)]+[(9.6,15)],1.5)),.35,0)
# flat open palm with cuff
def flat():
    h=path((6.6,13.2),(8.6,11.8,11,11.8,12.6,13),(15.8,13),(18,13,18.4,15,17.4,16),(20,13.7),(21.8,12.2,24,14.2,22.4,15.9),(17.6,20.2),(16.2,21.4,14.8,21.8,13,21.8),(10.4,21.8),(9,21.8,7.8,21.2,6.6,20.6))
    return soft(U(D(h,L(1.45,(11.4,16.7),(15.6,16.7))),box(3,16.9,2,4.9,1.6)),.3,.3)
FL=flat()
OV['hand-helping']=FL
OV['hand-heart']=U(FL,fit(M['heart'],14.2,6,w=10.4))
OV['hand-coins']=U(FL,c(10.8,7.6,3),c(17.2,5,3.6).difference(L(1.5,(17.2,3.9),(17.2,6.1))))
dome=c(13.4,8.8,6.6).intersection(Polygon([(0,0),(24,0),(24,8.2),(0,8.2)]))
OV['hand-platter']=U(m(FL,0,1.2),soft(dome,.5,0),L(1.9,(6,10),(20.8,10)),c(13.4,1.7,1.2))
# ---- palm tree: one trunk, five identical leaves
def leaf(a,s=1,f=1):
    g=path((0,0),(2.4,-3.6,7,-3.9,9.9,1.5),(10.3,2.5,9.3,3,8.5,2.3),(6.2,.7,3.2,.3,0,1.6)).buffer(.25)
    return rot(A.scale(sc(g,s),f,1,origin=(0,0)),a)
def palmtree(h=True):
    lv=U(*[m(x,12.6,7.6) for x in(leaf(8),leaf(-8,1,-1),leaf(52,.86),leaf(-52,.86,-1),leaf(-46,.8))])
    tr=path((11.4,7.6),(14,7.6),(14.9,12.6,14.9,17.6,13.6,22.6),(8.6,22.6),(11,17.6,11.8,12.6,11.4,7.6)).buffer(.2)
    return lv,tr
lv,tr=palmtree()
OV['tree-palm']=soft(U(lv,tr),.25,.35)
# ---- stylus: barrel and nib, nothing else
def sty(n=True):
    g=P_=poly([(-2.75,-11.4,2.75),(2.75,-11.4,2.75),(2.75,5.4,1.6),(.55,11.9,.9),(-.55,11.9,.9),(-2.75,5.4,1.6)],.6)
    return rot(soft(D(g,Polygon([(-4,6.9),(4,6.9),(4,8.1),(-4,8.1)])),.22,0),45)
_h=fit(M['heart'],12,12,w=21.8)
OV['heart-handshake']=soft(D(_h,line([(13.4,1),(13.2,5.2),(8.9,9.4)]+[(10.35+2.05*math.cos(math.radians(a)),10.85+2.05*math.sin(math.radians(a))) for a in range(225,44,-9)]+[(14.1,10.1),(20.6,16.4)],1.6),L(1.6,(11.6,15.2),(14.6,18.2))),.35,0)
import touch
import polish
