"""1.4: one letter A with a clearly open counter, calm notebook and notepad. Loaded by simple.py before new.py."""
from build import *
import build,over,align
from over import place_badge
L=lambda w,*p:line(list(p),w)
B=box;m=mv
def AA(x0,y0,x1,y1,w=None,bar=.69):
    """letter A that fills the given box; the counter always stays open"""
    w=w or max(1.75,min(2.9,.2*(x1-x0)));h=w/2;cx=(x0+x1)/2;t,b=(cx,y0+h),y1-h;yb=y0+(y1-y0)*bar
    f=(yb-t[1])/(b-t[1]);dx=(x1-x0)/2-h
    return soft(U(line([(x0+h,b),t,(x1-h,b)],w),line([(cx-dx*f,yb),(cx+dx*f,yb)],w*.9)),0,.12)
def swap(n,*pts,grow=0):
    """replace the old A (the part closest to each point) by the new one, same place and size"""
    for line_ in(False,True):
        MODE['on']=line_;P_=parts(auto(n));MODE['on']=False
        for p in pts:
            k=min(range(len(P_)),key=lambda i:P_[i].distance(Point(p)));x0,y0,x1,y1=P_[k].bounds
            P_[k]=AA(x0-grow,y0-grow*.6,x1+grow,y1,max(1.5,min(2.05,.17*(x1-x0))) if line_ else None)
        (OUTLINE if line_ else OV)[n]=U(*P_)
for n,p in {'a-arrow-down':[(6.5,11)],'a-arrow-up':[(6.5,11)],'a-large-small':[(6.5,11),(18.5,12)],'case-sensitive':[(6.5,11)],'case-upper':[(6.5,11)],'letter-spacing':[(12,12)],'letters':[(12,6)],'text-initial':[(6.5,8)],'spell-check':[(8,8)],'spell-check-2':[(12,8)],'baseline':[(12,8)],'languages':[(17,18)]}.items():swap(n,*p)
for n in('arrow-down-a-z','arrow-up-a-z'):swap(n,(18,4),grow=.5)
for n in('arrow-down-z-a','arrow-up-z-a'):swap(n,(18,17),grow=.5)
OV['letter-a']=AA(2.4,2,21.6,22,3.2);OUTLINE['letter-a']=AA(3,2.4,21,21.6,2.05)
OV['ad']=D(B(12,12,10.8,8.4,4.6),AA(4.2,7.6,11.6,16.4,1.85),soft(D(soft(path((13.2,7.8),(15.6,7.8),(18.4,7.8,20,9.4,20,12),(20,14.6,18.4,16.2,15.6,16.2),(13.2,16.2)),.3),path((15.05,9.6),(15.6,9.6),(17.3,9.6,18.15,10.4,18.15,12),(18.15,13.6,17.3,14.4,15.6,14.4),(15.05,14.4))),.1,0))
OV['book-a']=soft(D(OV['book'],AA(7.4,4.4,16.6,14.2,1.95)),.12,0)
# ---- notebook and notepad: one soft sheet, the rings grow out of its edge
def sheet_(body,ps,*cuts):
    g=soft(U(body,*[L(2.5,*p) for p in ps]),0,.45)
    return soft(D(g,*cuts),.2,0) if cuts else g
NB=B(13,12,9,10.6,5.2);RL=[((2.3,y),(8,y)) for y in(7,12,17)]
NP=B(12,13,9.2,9.6,5.2);RT=[((x,2.3),(x,8)) for x in(7.2,12,16.8)]
nl=lambda *s:[L(2,(x0,y),(x1,y)) for x0,x1,y in s]
OV['notebook']=sheet_(NB,RL,*nl((11,16.6,7.4)))
OV['notebook-text']=sheet_(NB,RL,*nl((9.4,16.8,7.6),(9.4,16.8,12),(9.4,13.4,16.4)))
OV['notebook-tabs']=U(sheet_(B(11,12,7,10.6,4.6),RL),*[B(21.1,y,1.55,2.4,1.3) for y in(6.3,12,17.7)])
OV['notebook-dot']=place_badge(m(sheet_(NB,RL),-.5,.6),c(0,0,3.6),18.8,5)
OV['notebook-pen']=place_badge(m(OV['notebook'],-.5,-.4),g_pen(10.4),17.9,17.2)
OV['notebook-pen']=U(*[p for p in parts(OV['notebook-pen']) if p.area>4])
O['notepad']=sheet_(NP,RT,*nl((8,16,10.2)))
OV['notepad-text']=sheet_(NP,RT,*nl((7.8,16.2,10),(7.8,16.2,14),(7.8,12.4,18)))
_r=D(NP,NP.buffer(-2.1));_cut=[L(1.9,(0,y),(24,y)) for y in(10.4,15.8)]+[L(1.9,(9,18),(9,26)),L(1.9,(15,18),(15,26))]
OV['notepad-text-dashed']=U(soft(D(_r,*_cut),.5,0),*[L(2.5,(x,2.3),(x,5.6)) for x in(7.2,12,16.8)],*nl((8.6,15.4,11.6),(8.6,12.6,15.8)))

# letters on tiles and in between lines
for n,g in(('square-letter-a',raw('square')),('circle-letter-a',raw('circle'))):OV[n]=D(g,AA(7.1,6.3,16.9,17.1,2.15))
swap('line-height',(12,12))
# ---- hand drawn not filled variants
W_=1.95
R=lambda g,w=W_:D(g,g.buffer(-w,quad_segs=Q))
OO=OUTLINE
OO['square-letter-a']=U(R(raw('square')),AA(7.6,7,16.4,16.8,1.9));OO['circle-letter-a']=U(R(raw('circle')),AA(7.6,6.8,16.4,16.4,1.9))
OO['book-a']=U(D(OV['book'],B(12.3,9,6.4,5.2,2.6)),AA(8.6,5.6,15.8,12.6,1.5))
OO['ad']=U(R(B(12,12,10.8,8.4,4.6)),AA(5,8.2,11.8,15.8,1.6),R(soft(path((13.3,8.2),(15.4,8.2),(17.8,8.2,19,9.6,19,12),(19,14.4,17.8,15.8,15.4,15.8),(13.3,15.8)),.3),1.6))
OO['calendar']=soft(U(R(B(12,13.2,9.8,9.2,5)),U(L(W_,(7.6,2.6),(7.6,5.4)),L(W_,(16.4,2.6),(16.4,5.4))),L(1.7,(3,9),(21,9))),0,.25)
pl=poly([(2.4,2.2,3),(23,12,3.4),(2.4,21.8,3),(6.2,12,2.4)],.6);_s=U(R(pl,1.8),L(1.8,(4,12),(12.4,12)).intersection(pl))
OO['send-horizontal']=_s;OO['send']=rot(_s,-45,(12,12))
def _door(bx,x0,x1):
    a=soft(U(L(2.1,(x0,12),(x1-.5,12)),L(2.1,(x1-3.3,8.5),(x1,12),(x1-3.3,15.5))),0,.3);return U(soft(D(R(bx),halo(a,1.3)),.3,0),a)
OO['log-in']=_door(B(15,12,7.4,10.3,4.4),2,14.4);OO['log-out']=_door(B(9,12,7.4,10.3,4.4),9.6,21.8)
_t=O['tag'];_ts=silhouette(_t);_h=Polygon(max(_t.interiors,key=lambda q:Polygon(q).area)).centroid
OO['tag']=U(R(_ts),c(_h.x+.5,_h.y+.5,1.3))
_f=fit(OO['tag'],14,10,h=17.6);_b=m(fit(_ts,14,10,h=17.6),-4.2,4.2)
OO['tags']=U(soft(big(D(R(_b,1.9),halo(fit(_ts,14,10,h=17.6),1.2),Polygon([(0,0),(12,0),(12,10.4),(0,10.4)]))),.4,0),_f)
fat=lambda s:fit(shaft().buffer(8),12,12,size=s)
OO['pen']=R(fat(20),1.75)
def _pencil(s):
    p=fat(s);x0,y0,x1,y1=p.bounds;k=5.6*s/20;cx,cy=x1-k,y0+k;return U(R(p,1.7),L(1.6,(cx-6,cy-6),(cx+6,cy+6)).intersection(p))
OO['pencil']=_pencil(20);_u=L(W_,(14.6,20.6),(20.8,20.6))
OO['pen-line']=U(m(R(fat(17.6),1.7),-.8,-1),_u);OO['pencil-line']=U(m(_pencil(17.6),-.8,-1),_u)
H_=build.SIL['house'];x_,y_=(H_.bounds[0]+H_.bounds[2])/2,H_.bounds[3]
OO['house']=U(R(H_),line([(x_-2.7,y_-.9),(x_-2.7,y_-5.6)]+[(x_-2.7*math.cos(math.radians(a)),y_-5.6-2.7*math.sin(math.radians(a))) for a in range(9,181,9)]+[(x_+2.7,y_-.9)],1.85).intersection(H_))
_e=silhouette(O['eye']);OO['eye']=U(R(_e),D(c(12,12,3.35),c(12,12,1.5)))
_k=silhouette(O['camera']);_kx,_ky=12,_k.bounds[3]-7.5
OO['camera']=U(R(_k),D(c(_kx,_ky,4.1),c(_kx,_ky,2.2)))
OO['hand-fist']=U(R(B(12,12,9.6,9.8,6)),*[L(1.7,(x,3),(x,8.2)) for x in(7.4,12,16.6)],line([(3.4,11.1)]+[(13.4+2*math.cos(math.radians(a)),13.1+2*math.sin(math.radians(a))) for a in range(-90,91,6)]+[(9.4,15.1)],1.7))
OO['message-square-heart']=U(R(OV['message-square']),fit(M['heart'],12,10.4,w=7.6));OO['message-minus']=U(R(OV['message-square']),L(2,(9,10.4),(15,10.4)))
OO['circle-arrow-left']=U(R(c(12,12,10.4)),soft(U(L(2,(8,12),(16,12)),L(2,(11,8.8),(7.8,12),(11,15.2))),0,.2))
PH_=B(12,12,6.9,10.9,4)
OO['home-screen']=U(R(PH_),*[c(x,y,1.05) for x in(9.3,12,14.7) for y in(6.6,10.2)],L(1.8,(9.8,18.2),(14.2,18.2)))
OO['app-drawer']=U(R(PH_),soft(L(1.8,(9.9,7.6),(12,5.7),(14.1,7.6)),.2),*[c(x,y,1.05) for x in(9.3,12,14.7) for y in(13,16.6)])
OO['quick-settings']=U(R(PH_),*[L(1.9,(x,y),(x+.9,y)) for x in(8.9,14.2) for y in(6.8,10.4)],L(1.8,(9.2,14.8),(14.8,14.8)))
_cp=center(silhouette(raw('cpu')))
OV['cpu-ai']=D(_cp,AA(6.6,7.6,13.6,16.4,1.8),L(1.9,(16.1,8.6),(16.1,15.4)));OO['cpu-ai']=U(R(_cp,1.8),AA(7.2,8.2,13.3,15.8,1.5),L(1.6,(15.9,9),(15.9,15)))
_pn=m(g_pen(10.4),18.2,17.2);_nb=m(OV['notebook'],-.7,-.4);OV['notebook-pen']=center(U(big(bite(_nb,_pn,1.35)),_pn))
OO['notebook-pen']=center(U(big(bite(m(sheet_(NB,RL),-.7,-.4).difference(m(sheet_(NB,RL),-.7,-.4).buffer(-W_)),_pn,1.35)),L(1.9,(10.3,7),(15.9,7)),_pn))
_sl=line([(20.9,3.1),(3.1,20.9)],2.5);OO['tag-off']=U(soft(D(center(OO['tag']),_sl.buffer(1.4)),.3,0),_sl)
_st=O['star'];OO['star-half']=center(U(R(_st),_st.intersection(Polygon([(0,0),(12,0),(12,24),(0,24)]))))
F_=O['folder'];RF=R(F_)
OO['folder-closed']=U(RF,L(W_,(2.5,10.6),(21.5,10.6)).intersection(F_))
_fl=poly([(5.8,11,2.2),(23,11,2.4),(20.2,20.4,2.6),(1.7,20.4,2.8)],.6);_bk=T(folderbody(),135.5,138,11,11.7,.9)
def _open(*x):return U(soft(U(D(R(_bk),_fl,Polygon([(0,18.4),(24,18.4),(24,24),(0,24)])),R(_fl,1.85)),0,.3),*x)
OO['folder-open']=_open();OO['folder-open-dot']=_open(c(12.7,15.7,1.35))
def _io(inn):
    f=m(sc(F_,.92,(12,12)),.9 if inn else .9,0);y=13
    a=soft(U(L(2.1,(2.1,y),(11.4,y)),line([(8.6,y-3.2),(11.9,y),(8.6,y+3.2)] if inn else [(5.4,y-3.2),(2.1,y),(5.4,y+3.2)],2.1)),0,.2)
    return U(soft(D(R(f),Polygon([(0,y-(2.4 if inn else 5.4)),(7,y-(2.4 if inn else 5.4)),(7,y+(2.4 if inn else 5.4)),(0,y+(2.4 if inn else 5.4))])),.4,0),a)
OO['folder-input']=_io(True);OO['folder-output']=_io(False)
OO['folder-root']=U(RF,D(c(12,13,2.9),c(12,13,1.15)),L(1.9,(12,15.4),(12,20.4)).intersection(F_))
OO['grade']=U(R(B(12,12,8,10.3,4.4)),AA(6.9,8.6,13.9,17.2,1.6),m(sc(g_plus(3,2.1),.66),15.3,8))
# ---- clipboard: one sheet, one clip, one even gap
_cb=B(12,12.9,9,9.7,4.2);_cl=B(12,3.9,3.7,2.6,2.1)
OV['clipboard']=U(soft(D(_cb,halo(_cl,1.35)),.85,0),_cl)
OO['clipboard']=U(soft(D(R(_cb),halo(_cl,1.25)),.3,0),_cl)
build.BODY['clipboard']=(12,15)
# ---- languages: open counters in both letters
def _lang(w,a):
    z=soft(U(L(w,(7.4,2.3),(7.4,5)),L(w,(2.3,5.3),(12.5,5.3)),line(bez((10.3,5.3),(9.5,9.6),(7.2,12.7),(2.8,14.9)),w),line(bez((4.5,8.9),(5.5,11.6),(8,13.8),(11.2,14.9)),w)),0,.12)
    return U(z,AA(12.1,11.2,22.9,22.6,a))
OV['languages']=_lang(2.15,2.3);OO['languages']=_lang(1.7,1.8)
for n,a in(('clipboard-copy',-90),('clipboard-paste',90)):
    g=m(g_arrow(a,1.3),18.2,15.6);OV[n]=center(U(bite(m(OV['clipboard'],-.9,0),g,1.35),g));OO[n]=center(U(bite(m(OO['clipboard'],-.9,0),g,1.35,.3),g))
raw.cache_clear()
