from lib import *
# drawn in the pixel space of the 8x enlarged reference crops (272x272), 1 unit = K
K=.7333333/8
def to24(g):
    x0,y0,x1,y1=g.bounds; g=A.scale(g,K,K,origin=(0,0)); return mv(g,12-(x0+x1)/2*K,12-(y0+y1)/2*K)
M={}
def bolt(cx=139,cy=136,s=1,r=0):
    g=poly([(152,25,28),(190,41,24),(180,86,10),(231,108,26),(122,247,33),(85,224,26),(97,178,10),(44,151,28)],.6)
    return rot(sc(mv(g,-139,-136),s),r) if False else mv(rot(sc(mv(g,-139,-136),s),r),cx,cy)
def starp(cx,cy,ro,ri,do,di,r=0):
    return poly([(cx+(ro if i%2==0 else ri)*math.sin(math.radians(36*i+r)),cy-(ro if i%2==0 else ri)*math.cos(math.radians(36*i+r)),do if i%2==0 else di) for i in range(10)],.6)
def play(x0,x1,cy,h,d): return poly([(x0,cy-h/2,d),(x1,cy,d),(x0,cy+h/2,d)],.6)
def folderbody(): return poly([(31,47,46),(115,47,26),(145,74,22),(240,74,46),(240,229,46),(31,229,46)],.6)
def plusp(cx,cy,a,w,r=0): return rot(soft(U(line([(cx-a+w/2,cy),(cx+a-w/2,cy)],w),line([(cx,cy-a+w/2),(cx,cy+a-w/2)],w)),0,3),r,(cx,cy))
def xp(cx,cy,a,w): return rot(plusp(cx,cy,a,w),45,(cx,cy))
def shaft(): return poly([(178,40,16),(214,77,16),(98,195,34),(52,226,12),(30,218,10),(58,157,34)],.6)
def torso(): return poly([(58,134,44),(200,134,34),(214,229,46),(39,225,46)],.6)
def speaker(): return path((30,120),(30,107,38,102,52,102),(62,102),(84,102,94,66,116,50),(136,37,150,50,157,76),(168,112,168,164,157,200),(150,227,136,238,116,226),(94,210,84,173,62,173),(52,173),(38,173,30,168,30,155))
def bin_(): return soft(U(poly([(92,41,26),(168,41,26),(190,66,14),(219,66,0),(219,89,0),(41,89,0),(41,66,0),(70,66,14)],.6),line([(41,77),(219,77)],23),poly([(50,84,0),(210,84,0),(199,233,38),(61,233,38)],.6)),2,5)
def frame(): return box(137.5,136.5,103.5,94.5,56)
def window(): return poly([(59,66,34),(215,66,34),(215,162,5),(170,122,30),(75,203,7),(59,192,8)],.6)
def torso_users(): return poly([(78,133,36),(184,133,36),(210,228,54),(52,228,54)],.6).difference(c(131,85,51))
M['clock']=c(140,138,91).difference(soft(line([(135,109),(139,145),(165,168)],22),3))
M['code-hexagon']=poly([(139,38,24),(226,88,24),(226,187,24),(139,237,24),(52,187,24),(52,88,24)],.6).difference(U(soft(line([(114,114),(94,138),(114,163)],24),5),soft(line([(164,114),(184,138),(164,163)],24),5)))
M['tag']=poly([(46,46,30),(134,46,20),(240,149,34),(151,239,34),(46,136,20)],.6).difference(c(98,96,23))
def cam(): return U(box(117,136,88,88,58,-3))
M['video']=soft(U(cam(),poly([(192,104,0),(228,66,16),(243,74,12),(249,186,14),(234,197,14),(196,170,0)])),0,5).difference(rot(play(89,170,136,100,24),-2,(118,136)))
M['star-squircle']=box(135,136,92,91,56,-3.5).difference(starp(135,137,58,33,17,8,-3))
M['folder-minus']=folderbody().difference(line([(108,148),(161,148)],27))
M['gamepad-2']=box(134.5,138,105,89,60,-3).difference(U(plusp(89,140,32,23,-6),c(172,114,14.5),c(151,137,14.5),c(195,133,14.5),c(175,156,14.5)))
M['zap-contour']=poly([(118,46,24),(188,47,24),(196,90,10),(232,112,26),(146,231,34),(74,231,24),(60,185,10),(32,158,20),(42,124,20)],.6).difference(poly([(129,63,11),(149,62,9),(142,100,7),(168,116,14),(96,207,12),(79,207,9),(86,164,7),(56,149,14)],.6))
def nutp():
    v=[(131,40),(215,88),(215,186),(131,235),(47,186),(47,88)];o=[]
    for i in range(6):
        a,b=v[i],v[(i+1)%6];mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;dx,dy=131-mx,137.5-my;l=math.hypot(dx,dy)
        o+=[(*a,24),(mx+dx/l*5,my+dy/l*5,30)]
    return poly(o,.6)
M['nut']=nutp().difference(c(131,138,37))
M['search']=U(c(114,122,76).difference(c(114,122,50)),box(198,205,28,18.5,11,45))
M['heart']=path((141,59),(156,51,172,45,190,45),(224,45,245,68,245,104),(245,150,206,196,158,224),(146,231,136,231,124,224),(76,196,37,150,37,104),(37,68,58,45,92,45),(110,45,126,51,141,59))
M['calendar']=soft(U(box(138,142,96,90,56),line([(92,52),(92,70)],27),line([(184,52),(184,70)],27)),0,4).difference(box(139,155.5,73,53,32))
M['volume-x']=U(speaker(),xp(219,138,45,26))
def uplus(badge,bite=58,bc=(190,190)): return U(c(125,85,39),soft(torso().difference(U(c(125,85,58),c(bc[0],bc[1]+2,bite))),2.6,0),badge)
M['user-plus']=uplus(plusp(196,191,39,25))
M['info']=c(135,138,91).difference(U(c(135,99,13.5),line([(135,137),(135,169)],26)))
def bub(): return soft(U(box(135,126,100,79.5,56),poly([(76,200,0),(98,204,14),(134,246,20),(170,204,14),(194,200,0),(134,150,0)],.6)),2,10)
M['message-minus']=bub().difference(line([(106,126),(164,126)],25))
M['zap-squircle']=box(134,135,92,91,56,-3).difference(bolt(134,135,.52))
def crowd():
    t=torso_users();s=poly([(20,134,26),(92,134,0),(98,205,0),(3,189,26)],.6).difference(U(t.buffer(14,quad_segs=Q),c(131,85,60),c(56,102,37)))
    s2=A.scale(s,-1,1,origin=(131,0))
    return U(c(131,85,38),c(56,102,26.5),c(206,102,26.5),soft(t,3,0),soft(max(getattr(s,'geoms',[s]),key=lambda q:q.area),4,0),soft(max(getattr(s2,'geoms',[s2]),key=lambda q:q.area),4,0))
M['users']=crowd()
M['cards-tilted']=soft(U(box(90,122,62,84,38,-4),box(160,153,62,82,36,3.5)),0,3).difference(box(95,124,41,60,20,-4))
M['trash']=bin_().difference(U(line([(107,123),(107,168)],25),line([(151,123),(151,168)],25)))
def arrowcut(cx,cy,s=1): # points left
    return mv(sc(soft(U(line([(-25,-26),(-55,0),(-25,26)],24),Polygon([(-55,0),(-16,-30),(-16,30)]),line([(-40,0),(10,0)],23)),3,3),s),cx,cy)
M['circle-arrow-left']=c(140,136,91).difference(U(arc(140,136,55,-92,92,22),arrowcut(143,136,.98)))
M['zap']=bolt()
M['file-text']=box(137,135.5,81,91,44).difference(U(line([(113,112),(164,112)],25),line([(113,157),(164,157)],25)))
M['image']=U(frame().difference(window()),c(97,113,25))
M['pen-line']=U(shaft(),line([(156,208),(220,208)],26))
front=box(103,126,65.5,86,40,-7)
def deck():
    b=box(178,146,60,85,42,8).difference(U(mv(front.buffer(17,quad_segs=Q),12,-3),box(50,126,80,300,1)));b=max(getattr(b,'geoms',[b]),key=lambda q:q.area)
    return U(front.difference(bolt(103,126,.44,-3)),soft(b,5,0))
M['zap-cards']=deck()
M['square-play']=box(134,135,108,90,58).difference(play(105,186,136,104,26))
M['four-dots']=U(*[c(x,y,36.5) for x,y in((132,76),(74,135),(191,135),(132,194))])
M['star']=starp(133,136,113,67,34,16)
M['forward']=soft(path((25,206),(28,140,72,97,134,97),(134,66),(134,52,146,48,156,58),(219,126),(225,132,225,140,219,146),(156,213),(146,222,134,218,134,205),(134,174),(98,174,70,184,46,212),(38,222,25,218,25,206)),0,3)
M24={k:to24(v) for k,v in M.items()}
