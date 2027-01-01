from masters import *
O={}
MM=M24
def T(g,cx=136,cy=136,tx=12,ty=12,s=1): # 272-space -> 24-space with (cx,cy)->(tx,ty)
    return mv(A.scale(g,K*s,K*s,origin=(0,0)),tx-cx*K*s,ty-cy*K*s)
def D(a,*b): return a.difference(U(*b))
def cen(g,x=12,y=12): b=g.bounds; return mv(g,x-(b[0]+b[2])/2,y-(b[1]+b[3])/2)
def big(g): return max(getattr(g,'geoms',[g]),key=lambda q:q.area)
# ---------- glyphs, centred on 0,0, about 6-7 units
def g_plus(a=3.55,w=2.3): return soft(U(line([(-a+w/2,0),(a-w/2,0)],w),line([(0,-a+w/2),(0,a-w/2)],w)),0,.27)
def g_minus(a=3.4,w=2.4): return line([(-a+w/2,0),(a-w/2,0)],w)
def g_x(a=3.7,w=2.35): return rot(g_plus(a,w),45)
def g_check(w=2.4): return soft(line([(-2.75,.35),(-.9,2.2),(2.75,-1.9)],w),0,.2)
def g_arrow(a=0,s=1): # up, rotated clockwise by a
    g=soft(U(line([(-2.5,-.55),(0,-3),(2.5,-.55)],2.3),Polygon([(-2.6,-.3),(0,-3),(2.6,-.3)]),line([(0,-2),(0,3)],2.3)),.25,.25); return sc(rot(g,a),s)
def g_clock(r=3.9,w=1.55): return D(c(0,0,r),soft(line([(-.1,-1.9),(.05,.25),(1.45,1.35)],w),.2))
def g_gear(R=4,n=8,hole=1.45,tw=None):
    tw=tw or R*.52; t=U(c(0,0,R*.78),*[rot(line([(0,-R*.5),(0,-R+tw/2)],tw),i*360/n) for i in range(n)])
    g=soft(t,0,R*.1); return D(g,c(0,0,hole)) if hole else g
def g_heart(w=7): return fit(M['heart'],0,.2,w=w)
def g_star(w=7.4): return fit(M['star'],0,-.1,w=w)
def g_user(s=1): return sc(U(c(0,-2,1.75),D(poly([(-3,.2,1.6),(3,.2,1.6),(3.5,4,1.8),(-3.5,4,1.8)]),c(0,-2,2.7))),s)
def g_lock(s=1,key=False):
    b=box(0,1.5,3.2,2.55,1.7); sh=U(arc(0,-1.6,1.75,180,360,1.5),line([(-1.75,-1.6),(-1.75,.5)],1.5),line([(1.75,-1.6),(1.75,.5)],1.5)); return sc(U(b,sh),s)
def g_key(s=1,h=.95): return sc(soft(U(D(c(-2.5,0,2.35),c(-2.5,0,h)),line([(-.6,0),(3.6,0)],1.7),line([(3.7,0),(3.7,1.5)],1.6),line([(1.15,0),(1.15,1.2)],1.5)),0,.2),s)
def g_pen(h=8): return fit(shaft(),0,0,h=h)
def g_search(s=1): return sc(U(D(c(-.7,-.7,3.15),c(-.7,-.7,1.35)),box(3.15,3.15,1.35,1.05,.5,45)),s)
def g_shield(s=1): return sc(path((0,-4.1),(.9,-3.5,2,-3.05,2.9,-2.9),(3.4,-2.8,3.6,-2.5,3.6,-2),(3.8,1.2,2.6,3,.6,4),(.2,4.2,-.2,4.2,-.6,4),(-2.6,3,-3.8,1.2,-3.6,-2),(-3.6,-2.5,-3.4,-2.8,-2.9,-2.9),(-2,-3.05,-.9,-3.5,0,-4.1)),s)
def g_excl(): return U(line([(0,-2.9),(0,.1)],2.35),c(0,3.45,1.25))
def g_quest(w=2.1): return U(line([(1.95*math.cos(math.radians(q)),-1.75+1.95*math.sin(math.radians(q))) for q in range(-170,62,4)]+[(0,.3),(0,.5)],w),c(0,3.7,1.25))
def g_play(s=1): return sc(poly([(-2.6,-4.1,1.5),(4,0,1.5),(-2.6,4.1,1.5)],.6),s)
def g_spark(r=4.2,q=.17): 
    o=[]
    for i in range(8): o.append((*( (r if i%2==0 else r*.36)*np.array([math.sin(math.radians(45*i)),-math.cos(math.radians(45*i))])),.9 if i%2==0 else 1.1))
    return poly(o,.6)
def g_bookmark(s=1): return sc(poly([(-2.5,-3.4,1.4),(2.5,-3.4,1.4),(2.5,3.8,.9),(0,1.7,.6),(-2.5,3.8,.9)],.6),s)
def g_chev(s=1): return sc(U(soft(line([(-1.6,-2.3),(-3.9,0),(-1.6,2.3)],2.1),.3),soft(line([(1.6,-2.3),(3.9,0),(1.6,2.3)],2.1),.3)),s)
def g_sync(r=3.1,w=1.9):
    h=U(arc(0,0,r,195,318,w),poly([(.75,-1.05,.5),(4.35,-4.2,.7),(4.35,-.75,.8)]))
    return U(h,rot(h,180))
def g_ccw(r=2.9,w=2):
    return U(arc(0,0,r,-122,150,w),poly([(-4.3,-3.9,.7),(-.7,-.9,.7),(-4.3,-.55,.8)]))
def g_leaf(): return D(path((-3,2.6),(-4.2,-1.6,-1,-3.6,3,-3.7),(3.6,-3.7,3.7,-3.5,3.7,-3),(3.6,1.2,1,4.4,-3,2.6)).buffer(.2),line([(-3.6,3.3),(.6,-.7)],1.2))
def g_steth(): return soft(U(line([(-3.4,-3.5),(-3.4,-1.6)],1.7),arc(-1.5,-1.6,1.9,0,180,1.7),line([(.4,-3.5),(.4,-1.6)],1.7),line([(-1.5,.3),(-1.5,1.4)],1.7),arc(.6,1.6,2.1,10,180,1.6),c(2.75,.6,1.6)),0,.35)
def g_group(): return g_user(.9)
def slash(w=2.5,a=(3.1,3.1),b=(20.9,20.9)): return line([a,b],w)
def off(g,gap=1.45,a=(3.1,3.1),b=(20.9,20.9)):
    return U(soft(D(g,slash(2.5,(a[0]-3,a[1]-3),(b[0]+3,b[1]+3)).buffer(gap,quad_segs=Q)),.45,0),slash(2.5,a,b))
def halo(g,gap=1.4):
    """negative outline: the badge silhouette grown by an even gap (holes ignored, tiny notches closed)"""
    f=U(*[Polygon(p.exterior) for p in getattr(g,'geoms',[g])])
    return f.buffer(gap+.9,quad_segs=Q).buffer(-.9,quad_segs=Q)
KEY=lambda g:(round(g.area/g.length**2,6),round((g.bounds[2]-g.bounds[0])/(g.bounds[3]-g.bounds[1]),3))   # same for moved or scaled copies
REC={}   # area of a badge icon -> (base, badge), so that outline.py can rebuild it as a line icon
LINE={'on':False}
def bite(base,g,gap=1.4,r=.4,keep=2.2):
    b=soft(base.difference(halo(g,gap)),r,0)
    if LINE['on']:keep=.9
    W_=getattr(base,'geoms',[base])
    b=U(*[p for p in getattr(b,'geoms',[b]) if p.area>keep and not(p.area<3.6 and any(w.area>2.3*p.area and w.intersects(p) for w in W_))])   # no leftovers of a cut part
    REC[KEY(U(b,g))]=(base,g)
    return b
# ---------- masters
O.update(MM)
# ---------- folders
F=T(folderbody(),135.5,138)
def fcut(g,y=13.5,x=12): return D(F,mv(g,x,y))
def fbadge(g,cx=18.3,cy=17.9,r=5.5): return cen2(U(bite(mv(F,-.9,-.9),mv(g,cx,cy)),mv(g,cx,cy)))
def cen2(g): return cen(g)
O['folder']=F
for n,g in {'plus':g_plus(3.5),'x':g_x(3.5),'check':g_check(),'code':g_chev(.95),'dot':c(0,0,2.1),'down':g_arrow(180),'up':g_arrow(0),'heart':g_heart(7.2),'clock':g_clock(4),'cog':g_gear(4.1,8,1.35),
  'bookmark':g_bookmark(1.02),'user':g_user(1),'pen':g_pen(7.6),'search-2':g_search(1),'lock':g_lock(1),'key':g_key(1.1),'sync':g_sync()}.items(): O['folder-'+n]=fcut(g,13.3 if n in('heart','clock','cog','sync','user','lock','bookmark') else 13.5)
O['folder-user']=fcut(g_user(1),12.6);O['folder-lock']=fcut(g_lock(1),13.6)
O['folder-users']=fcut(U(mv(g_user(.92),-1.9,0),D(mv(g_user(.92),2.7,0),mv(U(c(0,-2,1.75),poly([(-3,.2,1.6),(3,.2,1.6),(3.5,4,1.8),(-3.5,4,1.8)])),-1.9,0).buffer(1))),12.6)
O['folder-search']=fbadge(g_search(1.05),18,17.8,5.2)
O['folder-plus-corner']=fbadge(g_plus(3.7,2.4),18.4,17.9,5.3)
O['folder-closed']=soft(D(F,Polygon([(0,9.1),(24,9.1),(24,10.6),(0,10.6)])),.45,0)
O['folder-symlink']=fcut(fit(M['forward'],0,0,w=8.6),13.4)
O['folder-kanban']=fcut(U(line([(-3.7,-2.6),(-3.7,2.6)],2.1),line([(0,-2.6),(0,-.1)],2.1),line([(3.7,-2.6),(3.7,1.4)],2.1)),13.6)
O['folder-git']=fcut(U(D(c(0,0,3),c(0,0,1.15)),line([(-6,0),(-2.4,0)],1.9),line([(2.4,0),(6,0)],1.9)))
O['folder-git-2']=fcut(U(D(c(-3,2.2,2.05),c(-3,2.2,.7)),D(c(3.2,-1.5,2.05),c(3.2,-1.5,.7)),line([(-3,-3.4),(-3,.8)],1.8),line([(3.2,0)]+[(3.2*1-2.2+2.2*math.cos(q),.3+1.9*math.sin(q)) for q in np.linspace(0,math.pi/2,16)]+[(-1.4,2.2)],1.7)),13.2)
O['folder-root']=soft(D(F,U(D(c(12,12.4,2.9),c(12,12.4,1.1)),Polygon([(11,14.8),(13,14.8),(13,22),(11,22)]))),.35,0)
def hexa(r,d): return poly([(r*math.sin(math.radians(60*i)),-r*math.cos(math.radians(60*i)),d) for i in range(6)])
O['folder-box']=fcut(D(hexa(4.5,1),line([(-3.2,-1.75),(0,.15),(3.2,-1.75)],1.25),line([(0,.15),(0,3.6)],1.25)),13.5)
O['folder-archive']=D(F,*[box(12+(.95 if i%2 else -.95),6.9+1.75*i,.95,.88,.35) for i in range(4)],D(box(12,16,1.95,2.1,1),box(12,16.35,.7,.75,.4)))
def io(right_in):
    f=soft(U(T(folderbody(),135.5,138,12.9,12,.94)),0,0); y=13.4
    a=soft(U(line([(2.3,0),(9,0)],2.5),mv(g_arrow(90),0,0)) if 0 else U(),0) if 0 else None
    if right_in: a=soft(U(line([(2.2,y),(11,y)],2.5),line([(9.6,y-3),(12.7,y),(9.6,y+3)],2.5),Polygon([(9.6,y-3),(12.7,y),(9.6,y+3)])),.3,.3)
    else: a=soft(U(line([(3,y),(13,y)],2.5),line([(5.6,y-3),(2.5,y),(5.6,y+3)],2.5),Polygon([(5.6,y-3),(2.5,y),(5.6,y+3)])),.3,.3)
    return cen(U(big(soft(D(f,*( [a.buffer(1.45,quad_segs=Q),Polygon([(0,y-2.7),(6,y-2.7),(6,y+2.7),(0,y+2.7)])] if right_in else [U(line([(5.6,y-3),(5.6,y+3)],2.5),Polygon([(0,y-4.25),(5.6,y-4.25),(5.6,y+4.25),(0,y+4.25)]),line([(3,y),(13,y)],2.5)).buffer(1.3,quad_segs=Q)] )),.55,0 if right_in else 1)),a))
O['folder-input']=io(True);O['folder-output']=io(False)
def fopen(g=None):
    back=T(folderbody(),135.5,138,11,11.6,.9)
    flap=poly([(5.6,11,2.2),(23.2,11,2.4),(20.4,20.2,2.6),(2.2,20.2,2.8)],.6)
    r=soft(D(back,flap.buffer(1.35,quad_segs=Q)),.95,0); r=MultiPolygon([p for p in getattr(r,'geoms',[r]) if p.area>4]) if hasattr(r,'geoms') else r
    f=flap if g is None else D(flap,mv(g,12.6,15.6))
    return cen(U(r,f))
O['folder-open']=fopen();O['folder-open-dot']=fopen(c(0,0,1.9))
fs=lambda x,y,s:T(folderbody(),135.5,138,x,y,s)
O['folder-tree']=cen(U(fs(16.6,6.6,.56),fs(16.6,17.4,.56),soft(U(line([(3.1,3),(3.1,14.4)],2.3),line([(3.1,14.4)]+[(6.1-3*math.cos(q),14.4+3*math.sin(q)) for q in np.linspace(0,math.pi/2,16)]+[(7.9,17.4)],2.3),line([(3.1,7),(7.9,7)],2.3)),0,.4)))
O['folder-network']=cen(U(fs(12,8.6,.76),line([(12,17),(12,19.4)],2.2),D(U(c(12,19.6,2.2),line([(3.4,19.6),(20.6,19.6)],2.3)),U())))
# ---------- images
def img(s=1,cx=12,cy=12): return T(MM and U(frame().difference(window()),c(97,113,25)),137.5,136.5,cx,cy,s)
def ibadge(g,r=5.3,cx=18.2,cy=17.5): return cen(U(bite(img(.98,11,11),mv(g,cx,cy)),mv(g,cx,cy)))
for n,g in {'plus':g_plus(3.7,2.4),'minus':g_minus(3.7,2.5),'down':g_arrow(180,1.05),'up':g_arrow(0,1.05),'play':mv(g_play(.92),-.2,0),'exclamation-point':mv(g_excl(),0,-.6),'sparkles':g_spark(4.3)}.items(): O['image-'+n]=ibadge(g)
O['image-off']=off(A.scale(img(),-1,1,origin=(12,12)))
def ups():
    a=soft(U(line([(17.4,2.6),(21.4,2.6),(21.4,6.6)],2.4),line([(16.6,7.4),(20.6,3.4)],2.4),Polygon([(17.4,2.6),(21.4,2.6),(21.4,6.6)])),.25,.3)
    return cen(U(bite(img(.9,10,13.2),a),a))
O['image-upscale']=ups()
# ---------- users
ox,oy=12-141.5*K,12-138.5*K
def place(g): return mv(A.scale(g,K,K,origin=(0,0)),ox,oy)
def dome(): return path((46,214),(46,170,82,144,125,144),(168,144,204,170,204,214),(204,224,198,229,188,229),(62,229),(52,229,46,224,46,214))
def ub(g,round_=False,r=5.35,cx=16.98,cy=16.78):
    b=dome() if round_ else torso().difference(c(125,85,58)); b=place(b)
    h=place(c(125,85,41 if round_ else 39));o=U(h,big(bite(b,mv(g,cx,cy),1.4,.3)),mv(g,cx,cy));REC[KEY(o)]=(U(h,b),mv(g,cx,cy));return cen(o)
B={'check':g_check(),'clock':g_clock(4),'cog':g_gear(4.1,8,1.4),'exclamation-point':mv(g_excl(),-.6,-.7),'key':mv(g_key(.98),.4,0),'lock':g_lock(.98),'minus':g_minus(3.6,2.4),'pen':mv(g_pen(7.6),.3,-.1),'question-mark':mv(g_quest(),.1,-.6),'search':mv(g_search(.98),.1,.1),'shield':g_shield(.95),'star':g_star(8),'x':g_x()}
for n,g in B.items():
    O['user-'+n]=ub(g);O['user-round-'+n]=ub(g,True)
O['user-plus']=ub(g_plus(3.6,2.3))
O['user-round-plus']=ub(g_plus(),True)
O['user-round-arrow-left']=ub(g_arrow(-90,1.05),True)
O['user-round-stethoscope']=ub(mv(g_steth(),.2,-.2),True,5.5)
def full(round_,s=1.12): 
    t=dome() if round_ else torso_users_solo()
    return cen(T(U(c(125,85,41 if round_ else 39),t),125,137,12,12,s))
def torso_users_solo(): return soft(poly([(64,133,38),(186,133,38),(212,229,54),(38,229,54)],.6).difference(c(125,85,56)),3,0)
O['user']=full(False);O['user-round']=full(True)
def grp(round_):
    h=c(125,85,41 if round_ else 39);t=dome() if round_ else torso_users_solo()
    a=T(U(h,t),125,137,9,12,1); bk=T(U(c(125,85,33),(dome() if round_ else torso_users_solo())),125,137,16.8,12.4,.88)
    aa=T(U(h,t,Polygon([(100,120),(150,120),(150,150),(100,150)])),125,137,9,12,1).buffer(1.4,quad_segs=Q)
    r=soft(D(bk,aa),.35,0);return cen(U(a,*[p for p in getattr(r,'geoms',[r]) if p.area>1.5]))
O['user-group']=grp(False);O['user-round-group']=grp(True)
# ---------- trash / volume / pens
bn=T(bin_(),130,137)
O['trash-leaf']=D(bn,mv(g_leaf(),12,13.6));O['trash-rotate-ccw']=D(bn,mv(g_ccw(),12.1,13.6))
O['trash-off']=off(cen(bn))
def vol(*g): return cen(T(U(speaker(),*g),136,137))
w1=arc(150,137,46,-44,44,25);w2=arc(150,137,87,-44,44,25)
O['volume']=vol();O['volume-1']=vol(w1);O['volume-2']=vol(w1,w2)
O['volume-off']=off(T(U(speaker(),arc(150,137,56,-46,46,25)),124,137,12,12,1.08))
def penc(s=20): return fit(shaft(),12,12,size=s)
def pencil(s=20,q=5.35):
    p=penc(s);x0,y0,x1,y1=p.bounds;k=s/20;cx,cy=x1-q*k,y0+(q-.3)*k;d=.76
    return soft(D(p,line([(cx-5*k,cy-5.05*k),(cx+5*k,cy+5.05*k)],1.4*max(k,.9))),.3,0)
O['pen']=penc(19);O['pencil']=pencil(19)
O['pencil-line']=cen(U(T(U(),0,0) if 0 else mv(pencil(17),-1.4,-1.4),line([(14.2,20.2),(20.6,20.2)],2.4)))
O['pen-off']=off(penc(20));O['pencil-off']=off(pencil(20,4.3))
O['pencil-sparkles']=cen(U(mv(pencil(17.4),-1,1),mv(g_spark(3.5),5.2,5.6),mv(g_spark(3.1),18.9,18.4)))
def ruler():
    r=box(12,12,11.6,3.7,1.6); t=[line([(x,6),(x,11.6)],1.35) for i,x in enumerate((4.5,19.5))]
    return rot(D(r,*t),45,(12,12))
p=penc(20)
O['pencil-ruler']=cen(U(p,soft(D(ruler(),p.buffer(1.35,quad_segs=Q)),.4,0)))
def pentool():
    nib=path((12,2.6),(13.4,2.6,14.2,4,15.2,5.9),(17.4,9.6),(18.6,11.8,18.4,12.9,17.8,14.4),(16.4,17.6),(16,18.6,15.4,18.9,14.6,18.9),(9.4,18.9),(8.6,18.9,8,18.6,7.6,17.6),(6.2,14.4),(5.6,12.9,5.4,11.8,6.6,9.6),(8.8,5.9),(9.8,4,10.6,2.6,12,2.6))
    g=U(D(nib,c(12,12.2,1.9),line([(12,0),(12,11)],1.25)),line([(9.1,21.4),(14.9,21.4)],2.4)); return cen(rot(soft(g,.2,0),-135,(12,12)))
O['pen-tool']=pentool()
# ---------- singles
O['file-plus']=D(T(box(137,135.5,81,91,44),137,135.5),mv(g_plus(3.6),12,12))
def bell(): return U(path((12,2.2),(15.9,2.2,18,4.9,18.2,8.3),(18.4,11.4,19,12.9,20.3,14.6),(21.4,16,20.6,17.5,18.9,17.5),(5.1,17.5),(3.4,17.5,2.6,16,3.7,14.6),(5,12.9,5.6,11.4,5.8,8.3),(6,4.9,8.1,2.2,12,2.2)),soft(c(12,17.9,4.1).intersection(Polygon([(0,19.1),(24,19.1),(24,24),(0,24)])),.45,0))
O['bell']=cen(bell())
O['bell-off']=off(cen(bell()))
O['bell-ring']=cen(U(rot(sc(bell(),.9,(12,12)),8,(12,12)),arc(12,12,10.2,200,230,2.3),arc(12,12,10.2,-46,-16,2.3)))
O['bookmark']=poly([(5.2,2.6,3.8),(18.8,2.6,3.8),(18.8,22.8,3.4),(12,17.2,2.4),(5.2,22.8,3.4)],.6)
O['camera']=cen(D(soft(U(box(12,13.2,10.1,7.6,4.6),poly([(6,8,0),(8.4,3,1.6),(15.6,3,1.6),(18,8,0)])),0,1),D(c(12,13.3,4.35),c(12,13.3,2.05)),c(18.4,9.6,1.05)))
O['cloud']=cen(U(c(7.3,14.2,5.1),c(12.6,10.6,6.6),c(17.6,14.7,4.6),Polygon([(7.3,12),(17.6,12),(17.6,19.3),(7.3,19.3)])));O['cloud']=soft(O['cloud'],0,1.2)
O['download']=cen(U(soft(U(line([(12,3.2),(12,11)],3),line([(8,9.2),(12,13.3),(16,9.2)],3),Polygon([(8,9.2),(12,13.3),(16,9.2)])),.2,.9),path((2.6,16.4),(2.6,14.4,5.4,14.4,5.4,16.4),(5.4,17.6,5.9,18.1,7.1,18.1),(16.9,18.1),(18.1,18.1,18.6,17.6,18.6,16.4),(18.6,14.4,21.4,14.4,21.4,16.4),(21.4,19.5,19.9,20.9,16.9,20.9),(7.1,20.9),(4.1,20.9,2.6,19.5,2.6,16.4))))
O['eye']=D(path((12,4.6),(16.9,4.6,20.4,7.6,22.3,10.7),(22.9,11.6,22.9,12.4,22.3,13.3),(20.4,16.4,16.9,19.4,12,19.4),(7.1,19.4,3.6,16.4,1.7,13.3),(1.1,12.4,1.1,11.6,1.7,10.7),(3.6,7.6,7.1,4.6,12,4.6)),D(c(12,12,4.45),D(c(12,12,2.3),c(13.1,10.9,0.01))))
O['house']=cen(soft(D(U(poly([(12,1.4,2.6),(22.8,10.6,1.9),(20.2,13.4,1.4),(3.8,13.4,1.4),(1.2,10.6,1.9)],.6),poly([(4.3,10,0),(19.7,10,0),(19.7,21.8,3.2),(4.3,21.8,3.2)])),path((9.6,24),(9.6,16),(9.6,14.6,10.6,13.7,12,13.7),(13.4,13.7,14.4,14.6,14.4,16),(14.4,24))),.35,.4))
O['lock']=cen(D(U(box(12,15,8.6,6.9,4),D(U(c(12,7.4,5.5),Polygon([(6.5,7.4),(17.5,7.4),(17.5,11),(6.5,11)])),U(c(12,7.4,3),Polygon([(9,7.4),(15,7.4),(15,8.2),(9,8.2)])))),U(c(12,14,1.65),line([(12,14),(12,17.1)],1.9))))
O['mail']=D(box(12,12,10.4,8.1,4.6),soft(line([(5.9,8.7),(10.5,12.4),(12,13.1),(13.5,12.4),(18.1,8.7)],2.2),0,.8))
O['map-pin']=cen(D(path((12,1.8),(17,1.8,20.6,5.5,20.6,10.2),(20.6,15,16.8,18.7,14,21.4),(12.8,22.5,11.2,22.5,10,21.4),(7.2,18.7,3.4,15,3.4,10.2),(3.4,5.5,7,1.8,12,1.8)),c(12,10.2,3.2)))
O['mic']=cen(U(box(12,7.6,3.9,6.1,3.9,k=.56),arc(12,9.8,7.1,12,168,2.4),line([(12,16.9),(12,20)],2.4),line([(8.9,20.7),(15.1,20.7)],2.4)));O['mic']=soft(O['mic'],0,.3)
O['music']=cen(soft(U(c(6.1,17.9,3.7),c(17.7,15.7,3.7),line([(8.6,17.6),(8.6,5.6)],2.4),line([(20.2,15.4),(20.2,3.6)],2.4),poly([(7.4,3.8,1.6),(21.4,1.2,1.6),(21.4,7,.6),(7.4,9.6,.6)])),0,.5))
O['settings']=mv(D(soft(U(c(0,0,7.9),*[rot(line([(0,-6),(0,-8.2)],4.5),i*45) for i in range(8)]),.3,1.3),c(0,0,3.5)),12,12)
O['shopping-cart']=cen(soft(U(line([(2.8,3.6),(4.6,3.6),(5.6,5)]+[(6.6,9)],2.5),poly([(5,5.4,.8),(22.4,5.4,2.4),(20.4,15.8,2.6),(7,15.8,2)],.6),c(9.2,20,2.05),c(17.8,20,2.05)),.3,.3))
O['wifi']=cen(U(c(12,18.8,2),*[arc(12,18.8,r,-90-44,-90+44,2.6) for r in(5.6,10,14.4)]));O['wifi']=fit(O['wifi'],w=21.6)
O['battery']=cen(U(D(box(10.6,12,9.4,7,4.4),box(10.6,12,6.9,4.5,2.4)),box(10.6-2.5,12,2.6,2.7,1.2) if 0 else U(),box(22,12,1.15,2.9,1.1)))
O.pop('') if '' in O else None
O['users']=fit(O['users'],w=21.9)
O.pop('user-round-lock')
if __name__=='__main__':
    import os,glob
    os.makedirs('svg',exist_ok=True)
    for k,g in O.items():
        b=g.bounds
        if b[0]<.95 or b[1]<.95 or b[2]>23.05 or b[3]>23.05: print('out',k,[round(v,2) for v in b])
        open('svg/'+k+'.svg','w').write(svg(g))
