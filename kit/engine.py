"""Turns the structure of a Lucide icon into a Kiesel shape: solid bodies, cut-out details, haloed badges."""
import os,re,math,functools
import xml.etree.ElementTree as ET
from svgpathtools import parse_path,Line
from shapely.ops import polygonize
import shapely
from ext import *
LU=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vendor','lucide','icons','')
W=2.4;CW=2.05;GAP=1.4
MODE=LINE   # True: solidify() returns the not filled variant
def flat(p):
    out=[]
    for sp in parse_path(p).continuous_subpaths():
        pts=[]
        for s in sp:
            n=1 if isinstance(s,Line) else max(6,min(40,int(s.length()*4)))
            for i in range(n+1):
                z=s.point(i/n);q=(z.real,z.imag)
                if not pts or math.dist(pts[-1],q)>1e-4: pts.append(q)
        if len(pts)==1: pts.append((pts[0][0]+.01,pts[0][1]))
        out.append(LineString(pts))
    return out
@functools.lru_cache(None)
def lines(name):
    L=[]
    for e in ET.parse(LU+name+'.svg').getroot().iter():
        t=e.tag.split('}')[-1];g=lambda k,d=0:float(e.get(k,d))
        if t=='path':L+=flat(e.get('d'))
        elif t=='circle' or t=='ellipse':
            rx,ry=(g('r'),g('r')) if t=='circle' else (g('rx'),g('ry'));cx,cy=g('cx'),g('cy')
            a=np.linspace(0,2*math.pi,65);P=[(cx+rx*math.cos(q),cy+ry*math.sin(q)) for q in a[:-1]];L.append(LineString(P+P[:1]))
        elif t=='line':L.append(LineString([(g('x1'),g('y1')),(g('x2')+(.01 if g('x1')==g('x2') and g('y1')==g('y2') else 0),g('y2'))]))
        elif t in('polyline','polygon'):
            v=[float(x) for x in re.findall(r'-?[\d.]+',e.get('points'))];P=list(zip(v[::2],v[1::2]));L.append(LineString(P+(P[:1] if t=='polygon' else [])))
        elif t=='rect':
            x,y,w,h=g('x'),g('y'),g('width'),g('height');r=float(e.get('rx',e.get('ry',0)))
            if r==0:P=[(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]
            else:
                P=[]
                for cx,cy,a0 in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
                    P+=[(cx+r*math.cos(math.radians(a0+q)),cy+r*math.sin(math.radians(a0+q))) for q in range(0,91,9)]
                P.append(P[0])
            L.append(LineString(P))
    return L
def closed(l): return l.length>.5 and len(l.coords)>3 and (l.is_ring or math.dist(l.coords[0],l.coords[-1])<.05)
def ext_ends(l,d):
    P=list(l.coords)
    if closed(l) or l.length<.1:return l
    def e(a,b):
        L=math.dist(a,b) or 1;return (a[0]+(a[0]-b[0])/L*d,a[1]+(a[1]-b[1])/L*d)
    return LineString([e(P[0],P[1])]+P+[e(P[-1],P[-2])])
def closeup(l):
    """close an almost closed outline: continue its end tangents to a corner if they meet, else a chord"""
    X=np.array(l.coords);K_=np.c_[2*X,np.ones(len(X))];so=np.linalg.lstsq(K_,(X**2).sum(1),rcond=None)[0];rr=math.sqrt(max(0,so[2]+so[0]**2+so[1]**2))
    if rr<12 and abs(np.hypot(*(X-so[:2]).T)-rr).max()<.12:
        a=np.linspace(0,2*math.pi,73);return LineString([(so[0]+rr*math.cos(q),so[1]+rr*math.sin(q)) for q in a[:-1]]+[(so[0]+rr,so[1])])
    P=[np.array(p) for p in l.coords];a,b=P[0],P[-1];ta=a-P[1];tb=b-P[-2]
    M=np.array([ta,-tb]).T
    if abs(np.linalg.det(M))>1e-6:
        s,t=np.linalg.solve(M,b-a);q=a+ta*s
        if s>0 and t>0 and np.linalg.norm(q-a)<14 and np.linalg.norm(q-b)<14:return LineString([*l.coords,tuple(q),l.coords[0]])
    return LineString([*l.coords,l.coords[0]])
def parts(g): return [p for p in getattr(g,'geoms',[g]) if not p.is_empty]
def merged(ls):
    return [ln for ln in parts(shapely.line_merge(U(*ls))) if ln.geom_type=='LineString'] if ls else []
def stroke(ls,w=W):
    g=U(*[(c(*l.interpolate(.5,True).coords[0],w*.56) if l.length<.3 else l.buffer(w/2,quad_segs=Q)) for l in ls])
    return soft(g,0,.3)
def rounded(b,rs=(3.7,3,2.4,1.8,1.3,.9,.5)):
    if len(parts(b))>1:return U(*[rounded(p,rs) for p in parts(b)])
    for r in rs:
        s=b.buffer(-r,quad_segs=Q).buffer(r,quad_segs=Q)
        if len(parts(s))==1 and max([p.area for p in parts(b.difference(s))]+[0])<min(.95,.012*b.area+.25):return s
    return soft(b,.3,0)
def joined(ls):
    """small overshoots and connectors so that touching outlines really close"""
    o=[ext_ends(l,.12) for l in ls]
    for i,l in enumerate(ls):
        if closed(l) or l.length<.3:continue
        for e in (l.coords[0],l.coords[-1]):
            for j,m in enumerate(ls):
                d=m.distance(Point(e))
                if j!=i and d<.35:
                    q=m.interpolate(m.project(Point(e))).coords[0]
                    if d>1e-6:o.append(LineString([e,(q[0]+(q[0]-e[0])*.3,q[1]+(q[1]-e[1])*.3)]))
            t=l.length
            q=[p for p in l.coords[8:-8] if math.dist(p,e)<.35]
            if q:o.append(LineString([e,(q[0][0]+(q[0][0]-e[0])*.4,q[0][1]+(q[0][1]-e[1])*.4)])) if math.dist(q[0],e)>1e-6 else None
    return o
def solidify(ls,body=None,cw=CW,close=(),fill=True,grow=1.05,rs=None,small=5.3,wheels=False,join=True):
    """ls: Lucide centre lines. returns kiesel shape"""
    ls=list(ls);WH=[]
    if close is True: ls=[closeup(l) if (not closed(l) and l.length>18) else l for l in ls]
    elif close: ls=[closeup(l) if i in close else l for i,l in enumerate(ls)]
    if body is None:
        if fill:
            F=U(*polygonize(shapely.set_precision(U(*(joined(ls) if join else [ext_ends(l,.12) for l in ls])),.001)))
            F=U(*[Polygon(p.exterior) for p in parts(F) if p.area>.4]) if not F.is_empty else F
        else:F=Polygon()
        edge=F.boundary if not F.is_empty else None
        B=rounded(F.buffer(grow,quad_segs=Q,join_style='mitre',mitre_limit=2),*([rs] if rs else [])) if edge is not None else F
        if wheels and edge is not None:
            for l in ls:
                if closed(l) and l.bounds[2]-l.bounds[0]<7.5 and abs((l.bounds[2]-l.bounds[0])-(l.bounds[3]-l.bounds[1]))<.1 and edge.distance(Polygon(l.coords).centroid)<(l.bounds[2]-l.bounds[0])/2+.4:WH.append(l)
            ls=[l for l in ls if l not in WH]
        rest=U(*ls).difference(edge.buffer(.3)) if edge is not None else U(*ls)
        if WH:rest=rest.difference(U(*[Polygon(l.coords).buffer(.4) for l in WH]))
        inside=F.buffer(-.2) if edge is not None else F
    else: B=body;F=body.buffer(-1);rest=U(*ls);inside=F
    rest=[r for r in merged(parts(rest)) if r.length>.7 or any(l.length<.3 and l.distance(r)<.01 for l in ls)]
    I=[];X=[]
    for r in rest:
        if not F.is_empty and r.length<.3:(I if F.contains(r.centroid) else X).append(r);continue
        a=r.intersection(inside) if not F.is_empty else None
        if a is not None and not a.is_empty:
            I+= [q for q in merged(parts(a)) if q.length>.5 or r.length<1]
        b=r.difference(F.buffer(.2)) if not F.is_empty else r
        X+=[q for q in parts(b) if q.geom_type=='LineString' and (q.length>.5 or r.length<.6)]
    if MODE['on']:
        lw=1.95;o=[D(B,B.buffer(-lw,quad_segs=Q))] if not B.is_empty else []
        for l in I:
            if closed(l) and max(l.bounds[2]-l.bounds[0],l.bounds[3]-l.bounds[1])<=4.1:o.append(Polygon(l.coords).buffer(.5,quad_segs=Q));continue
            k=c(*l.centroid.coords[0],1.2) if l.length<.3 else l.buffer(lw/2,quad_segs=Q);o.append(k if B.is_empty or l.length<.3 else k.intersection(B))
        if X:o.append(stroke(X,2.05))
        g=soft(U(*o),.1,.2)
        for l in WH:
            d_=Polygon(l.coords).buffer(.9,quad_segs=Q);g=U(soft(D(g,d_.buffer(1.2,quad_segs=Q)),.3,0),D(d_,d_.buffer(-lw,quad_segs=Q)))
        return g
    cut=[]
    ring=F.boundary if not F.is_empty else None
    # interior loops
    rings=[l for l in I if closed(l)]
    for l in I:
        if closed(l):
            x0,y0,x1,y1=l.bounds
            if max(x1-x0,y1-y0)<=small and not any(o is not l and Polygon(l.coords).contains(o.centroid) for o in I):cut.append(Polygon(l.coords).buffer(.55,quad_segs=Q));continue
            cut.append(l.buffer(cw*.46,quad_segs=Q));continue
        if l.length<.3:cut.append(c(*l.centroid.coords[0],cw*.6));continue
        P=list(l.coords)
        for a,b in((P[0],P[1]),(P[-1],P[-2])):
            if body is None and ring.distance(Point(a))<.75:
                L=math.dist(a,b);cut.append(LineString([a,(a[0]+(a[0]-b[0])/L*2.2,a[1]+(a[1]-b[1])/L*2.2)]).buffer(cw/2,cap_style='flat'))
        cut.append(l.buffer(cw/2,quad_segs=Q))
    G=B
    if cut:G=soft(B.difference(soft(U(*cut),0,.3)),.3,0)
    if WH:
        D_=U(*[Polygon(l.coords).buffer(.85,quad_segs=Q) for l in WH]);G=soft(G.difference(D_.buffer(1.3,quad_segs=Q)),.3,0)
    G=U(*[p for p in parts(G) if p.area>.45])
    if WH:G=U(G,D_)
    if X:
        S=stroke(X)
        for p in parts(S):
            if not G.is_empty and p.distance(B)>.02 and p.distance(B)<GAP:G=soft(G.difference(p.buffer(GAP,quad_segs=Q)),.3,0)
        G=soft(U(G,S),0,.35)
    return G
def missing(name,base):
    """true if the icon leaves out part of the base outline (=> a corner badge)"""
    a=U(*lines(base)).difference(U(*lines(name)).buffer(.35));return a.length
def details(name,base):
    b=U(*lines(base)).buffer(.33);o=[]
    for l in lines(name):
        if l.length<.3:
            if not b.contains(l.centroid) or not any(m.length<.3 and m.distance(l)<.3 for m in lines(base)):o.append(l)
            continue
        d=l.difference(b);o+=[q for q in merged(parts(d)) if q.length>.6]
    return o
def center(g):
    x0,y0,x1,y1=g.bounds;s=min(1,22/max(x1-x0,y1-y0));return cen(sc(g,s,((x0+x1)/2,(y0+y1)/2)))
def safe(g):
    """keep Lucide placement, only nudge into the live area"""
    x0,y0,x1,y1=g.bounds
    if x1-x0>22 or y1-y0>22:return center(g)
    dx=max(0,1-x0) or min(0,23-x1);dy=max(0,1-y0) or min(0,23-y1);return mv(g,dx,dy)
