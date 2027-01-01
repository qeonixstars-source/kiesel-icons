"""Finds small flaws: python3 lint.py [svg|outline]  ->  crumbs, pinholes, hairlines, clogged gaps"""
import os,re,sys,multiprocessing as mp
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from svgpathtools import parse_path
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
def load(f):
    d=re.search(r' d="([^"]+)"',open(f).read())[1];g=None;R=[]
    for s in d.split('M')[1:]:
        P=[]
        for q in parse_path('M'+s):
            n=1 if type(q).__name__=='Line' else 10
            P+=[(z.real,z.imag) for z in (q.point(i/n) for i in range(n))]
        if len(P)>2:R.append(Polygon(P).buffer(0))
    for r in sorted(R,key=lambda r:-r.area):g=r if g is None else g.symmetric_difference(r)
    return g.buffer(0)
ps=lambda g:[p for p in getattr(g,'geoms',[g]) if not p.is_empty]
def check(f):
    g=load(f);e={}
    crumbs=[p.area for p in ps(g) if p.area<1.3]
    holes=[Polygon(h) for p in ps(g) for h in p.interiors];pin=[h.area for h in holes if h.area<.7]
    thin=[p.area for p in ps(g.difference(g.buffer(-.5).buffer(.53))) if p.area>.07]
    clog=[p.area for p in ps(g.buffer(.4).buffer(-.43).difference(g)) if p.area>.07]
    if crumbs:e['crumb']=len(crumbs)
    if pin:e['pinhole']=len(pin)
    if thin:e['thin']=round(sum(thin),2)
    if clog:e['clog']=round(sum(clog),2)
    return os.path.basename(f)[:-4],e
def run(d,names=None):
    F=sorted(f'../{d}/{f}' for f in os.listdir(f'../{d}') if not names or f[:-4] in names)
    with mp.Pool() as p:return {n:e for n,e in p.map(check,F,chunksize=20) if e}
if __name__=='__main__':
    r=run(sys.argv[1] if len(sys.argv)>1 else 'svg');from collections import Counter
    print(len(r),Counter(k for e in r.values() for k in e))
    for k in('crumb','pinhole','thin','clog'):print(k,' '.join(f'{n}:{e[k]}' for n,e in sorted(r.items(),key=lambda x:-x[1].get(k,0)) if k in e))
