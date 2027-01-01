"""Kiesel geometry kit: exact shapes -> soft booleans -> clean cubic paths."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity as A
Q=48
def bez(p0,p1,p2,p3,n=28):
    t=np.linspace(0,1,n+1)[:,None]; p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3))
    return ((1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3).tolist()
def poly(pts,k=.58):
    """rounded polygon; pts=(x,y,reach). reach = distance along both edges where the soft corner starts"""
    n=len(pts); out=[]
    for i in range(n):
        x,y,d=pts[i]; a=np.array(pts[i-1][:2],float); b=np.array(pts[(i+1)%n][:2],float); v=np.array([x,y],float)
        if d<=0: out.append([x,y]); continue
        la,lb=np.linalg.norm(a-v),np.linalg.norm(b-v); ua,ub=(a-v)/la,(b-v)/lb
        da=min(d,la*.5 if pts[i-1][2]>0 else la); db=min(d,lb*.5 if pts[(i+1)%n][2]>0 else lb)
        s,e=v+ua*da,v+ub*db
        out+=bez(s,s-ua*da*k,e-ub*db*k,e)
    return Polygon(out).buffer(0)
def path(start,*segs):
    """closed bezier shape: each seg is (x,y) line or (c1x,c1y,c2x,c2y,x,y)"""
    out=[start];p=start
    for s in segs:
        if len(s)==2: out.append(s);p=s
        else: out+=bez(p,s[:2],s[2:4],s[4:])[1:];p=s[4:]
    return Polygon(out).buffer(0)
def box(cx,cy,hw,hh,d,rot=0,k=.62): return A.rotate(poly([(cx-hw,cy-hh,d),(cx+hw,cy-hh,d),(cx+hw,cy+hh,d),(cx-hw,cy+hh,d)],k),rot,origin=(cx,cy))
def c(x,y,r): return Point(x,y).buffer(r,quad_segs=Q)
def line(pts,w,cap='round'): return LineString(pts).buffer(w/2,quad_segs=Q,cap_style=cap,join_style='round')
def arc(cx,cy,r,a0,a1,w,cap='round'):
    n=max(16,int(abs(a1-a0)/2)); t=np.radians(np.linspace(a0,a1,n)); return line([(cx+r*math.cos(q),cy+r*math.sin(q)) for q in t],w,cap)
def U(*g): return unary_union(g)
def soft(g,r=.35,inner=None):
    """round convex corners by r, concave corners by inner"""
    i=r if inner is None else inner
    if i: g=g.buffer(i,quad_segs=Q).buffer(-i,quad_segs=Q)
    if r: g=g.buffer(-r,quad_segs=Q).buffer(r,quad_segs=Q)
    return g
def mv(g,x,y): return A.translate(g,x,y)
def sc(g,s,o=(0,0)): return A.scale(g,s,s,origin=o)
def rot(g,a,o=(0,0)): return A.rotate(g,a,origin=o)
def fit(g,cx=12,cy=12,size=None,w=None,h=None):
    x0,y0,x1,y1=g.bounds; s=1
    if size: s=size/max(x1-x0,y1-y0)
    if w: s=w/(x1-x0)
    if h: s=h/(y1-y0)
    g=sc(g,s,((x0+x1)/2,(y0+y1)/2)); return mv(g,cx-(x0+x1)/2,cy-(y0+y1)/2)
# ---------- curve fitting (Schneider) ----------
def _fit(P,t0,t1,tol,out,depth=0):
    n=len(P)
    L=np.linalg.norm(P[-1]-P[0])
    if n<=2: out.append((P[0],P[0]+t0*L/3,P[-1]+t1*L/3,P[-1]));return
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];tot=u[-1];u=u/tot
    for it in range(6):
        b0,b1,b2,b3=(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3
        A1,A2=b1[:,None]*t0,b2[:,None]*t1
        C=np.array([[np.sum(A1*A1),np.sum(A1*A2)],[np.sum(A1*A2),np.sum(A2*A2)]])
        R=P-(b0+b1)[:,None]*P[0]-(b2+b3)[:,None]*P[-1]; X=np.array([np.sum(A1*R),np.sum(A2*R)])
        det=np.linalg.det(C)
        a,b=(np.linalg.solve(C,X) if abs(det)>1e-12 else (tot/3,tot/3))
        if a<tot*.02 or b<tot*.02 or a>tot*1.2 or b>tot*1.2: a=b=tot/3
        B=[P[0],P[0]+t0*a,P[-1]+t1*b,P[-1]]
        q=b0[:,None]*B[0]+b1[:,None]*B[1]+b2[:,None]*B[2]+b3[:,None]*B[3]; e=np.linalg.norm(q-P,axis=1)
        if e.max()<tol: out.append(tuple(B));return
        d1=3*((1-u)**2)[:,None]*(B[1]-B[0])+6*((1-u)*u)[:,None]*(B[2]-B[1])+3*(u*u)[:,None]*(B[3]-B[2])
        d2=6*(1-u)[:,None]*(B[2]-2*B[1]+B[0])+6*u[:,None]*(B[3]-2*B[2]+B[1])
        den=np.sum(d1*d1,1)+np.sum((q-P)*d2,1);den[abs(den)<1e-9]=1e-9
        u=np.clip(u-np.sum((q-P)*d1,1)/den,0,1);u=np.maximum.accumulate(u)
    m=n//2 if depth>9 else int(min(max(np.argmin(abs(np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]-tot/2)),1),n-2))
    t=P[min(m+1,n-1)]-P[max(m-1,0)];t=t/np.linalg.norm(t)
    _fit(P[:m+1],t0,-t,tol,out,depth+1);_fit(P[m:],t,t1,tol,out,depth+1)
def ringpath(ring,tol,long):
    P=np.array(Polygon(ring).simplify(.0008).exterior.coords)[:-1]
    n=len(P);E=np.roll(P,-1,0)-P;l=np.linalg.norm(E,axis=1)
    f=lambda v:('%.2f'%v).rstrip('0').rstrip('.').replace('-0.','-.').replace('-.00','0') if abs(v)>=.005 else '0'
    def fm(p): return f(p[0])+' '+f(p[1])
    Ls=[i for i in range(n) if l[i]>long]
    if not Ls:
        # curve only: split at 4 points
        s=[int(k*n/4) for k in range(4)]; d='M'+fm(P[0])
        for a in range(4):
            i,j=s[a],(s[a+1] if a<3 else n); idx=[q%n for q in range(i,j+1)]
            T=lambda k:(lambda v:v/np.linalg.norm(v))(P[(k+1)%n]-P[(k-1)%n])
            o=[];_fit(P[idx],T(i),-T(j%n),tol,o)
            for b in o:d+='C'+' '.join(fm(q) for q in b[1:])
        return d+'Z'
    P=np.roll(P,-Ls[0],0);E=np.roll(E,-Ls[0],0);l=np.roll(l,-Ls[0]);d='M'+fm(P[0]);i=0
    while i<n:
        if l[i]>long: d+='L'+fm(P[(i+1)%n]);i+=1;continue
        j=i
        while j<n and l[j]<=long:j+=1
        idx=[q%n for q in range(i,j+1)]
        t0=E[i-1]/l[i-1];t1=-(E[j%n]/l[j%n])
        o=[];_fit(P[idx],t0,t1,tol,o)
        for b in o:d+='C'+' '.join(fm(q) for q in b[1:])
        i=j
    return d+'Z'
def svg(g,tol=.012,long=.45):
    g=g.buffer(0);G=[p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.area>.02]
    d=''
    for p in G:
        d+=ringpath(p.exterior,tol,long)
        for h in p.interiors:
            if Polygon(h).area>.02:d+=ringpath(h,tol,long)
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="'+d+'"/></svg>\n'
