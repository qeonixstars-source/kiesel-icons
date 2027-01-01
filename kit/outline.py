"""Not filled variants: the same shape as a 1.9 line, small cut-outs turn into solid marks."""
from lib import *
LW=1.95
def parts(g): return [p for p in getattr(g,'geoms',[g]) if not p.is_empty]
def hollow(q,w=LW,keep=.95):
    """ring of q; areas that would leave only a thin slit inside stay solid"""
    for w,keep in((w,keep),(1.55,.55)) if w>1.9 else((w,keep),):     # lighter line for slim parts
        core=q.buffer(-w,quad_segs=Q).buffer(-keep,quad_segs=Q).buffer(keep,quad_segs=Q)
        core=U(*[p for p in parts(core) if p.area>2.2]) if not core.is_empty else core
        if not core.is_empty:break
    big_=max([p.area for p in parts(core)],default=0)
    if core.area<.1*q.area and q.area<32:core=Polygon()   # no pinholes in small marks
    elif core.area<.05*q.area and q.area>25:core=Polygon()
    elif big_>12:core=U(*[p for p in parts(core) if p.area>4.6])
    return q.difference(core),core
def outline(g):
    out=[];P=parts(g);used=set()
    for p in P:      # parts that sit inside a small cut-out belong to that mark
        for h in p.interiors:
            h=Polygon(h)
            if h.buffer(-1.9).area<=16:used|={i for i,q in enumerate(P) if q is not p and h.contains(q)}
    for i,p in enumerate(P):
        if i in used:continue
        ext=Polygon(p.exterior);win,mark=[],[]
        for h in p.interiors:
            h=Polygon(h);b=h.buffer(2.7).exterior      # a mark sits in thick material, a window has a thin frame
            thin=b.intersection(ext).length/b.length<.88
            (win if thin or h.buffer(-1.9).area>16 else mark).append(h)
        q=D_(ext,win);ring,core=hollow(q)
        if core.is_empty:out.append(p);continue
        inner=core.buffer(-.85,quad_segs=Q);o=[ring]
        for h in mark:
            k=h.intersection(inner) if not core.contains(h.buffer(.8)) else h
            k=soft(k,.3,0)
            if k.area<.45*h.area:
                if not core.intersects(h):o[0]=o[0].difference(h)
                else:o.append(k)
                continue
            isl=[q for j,q in enumerate(P) if j in used and h.contains(q)]
            co=k.buffer(-1.8);o.append(k.difference(U(*isl)) if isl else k.difference(co) if co.area>2.5 else k)
        out.append(U(*o))
    return soft(U(*out),.12,.12)
def D_(a,b):
    return a.difference(unary_union(b)) if b else a

def badge(base,g,gap=1.35):
    """open line around the badge"""
    from ext import bite,LINE
    LINE['on']=True
    try:return U(bite(base,g,gap,.3),g)
    finally:LINE['on']=False
def built(g):
    from ext import REC,KEY
    r=REC.get(KEY(g))
    return badge(outline(r[0]),r[1]) if r else None
def variant(n,new):
    """not filled version of icon n"""
    from build import raw,auto,fam,base_of,center,MODE,OV,O,ALL,CL,OUTLINE,bb,lines
    from ext import off,cen
    if n in OUTLINE:return center(OUTLINE[n])
    if n.endswith('-off') and n!='tag-off':
        b=n[:-4]
        if b in ALL or b in O or b in new.N:return off(variant(b,new))
    if n in new.N:
        if n in new.RX:
            b,base,gl,k=new.RX[n]
            if k:
                v=variant(b,new);x0,y0,x1,y1=base.bounds
                B_=fit(v,(x0+x1)/2,(y0+y1)/2,w=x1-x0)
            else:B_=outline(base)
            return center(badge(B_,gl))
        g=new.N[n][2];r=built(g);return center(r) if r is not None else outline(g)
    if n in OV or n in O:
        g=center(raw(n));r=built(g);return center(r) if r is not None else outline(g)
    def line(f):
        MODE['on']=True
        try:return center(f())
        finally:MODE['on']=False
    if n in CL:return line(lambda:raw.__wrapped__(n))
    b=base_of(n)
    if b:
        g=fam(n,b)
        if g is not None and not g.equals(auto(n)):
            if (b in OV or b in O) and b not in OUTLINE and b not in build.BODY:
                r=built(g);return center(r) if r is not None else outline(center(g))
            return line(lambda:fam(n,b))
    return line(lambda:auto(n))
import build
from shapely.geometry import Polygon
from ext import cen
def _linebase(b):
    n=b;build.MODE['on']=False
    try:
        x,y=build.bb(build.lines(n));g=cen(build.OUTLINE[n],x,y) if n in build.OUTLINE else outline(build.raw(n)) if n in build.OV or n in build.O else None
    finally:build.MODE['on']=True
    return g if g is not None else build.auto(n)
build.LINEBASE=_linebase;build.HOLLOW=outline
