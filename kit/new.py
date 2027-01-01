"""Kiesel expansion 1.1: hand-drawn concepts + missing badge variants"""
from build import *
import over,simple
from over import place_badge,SQ
N={}   # name -> (category, tags, geometry)
from touch import NEW as TOUCH,digit
def add(cat,name,tags,g): N[name]=(cat,tags.split(),center(TOUCH.get(name,g)))
L=lambda w,*p:line(list(p),w)
B=box
P=lambda *p,k=.6:poly(list(p),k)
m=mv
R_=lambda n,h=None,w=None,x=12,y=12:fit(raw(n),x,y,h=h,w=w) if h or w else cen(raw(n),x,y)
flip=lambda g,x=12:A.scale(g,-1,1,origin=(x,0))
both=lambda g,x=12:U(g,flip(g,x))
rect=lambda x0,y0,x1,y1:Polygon([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
gap=lambda a,b,w=1.35:U(soft(D(a,halo(b,w)),.35,0),b)       # b sits in front of a
ell=lambda x,y,rx,ry:A.scale(c(x,y,1),rx,ry,origin=(x,y))
face=lambda x=3.4,y=11.5,r=1.25:both(c(12-x,y,r))
bolt_=lambda h:fit(M['zap'],0,0,h=h)
note_=lambda h:fit(raw('music'),0,0,h=h)
page=B(12,12,8,10.3,4.4)
# ---------------- school
H=over.build.SIL['house']
add('school','homework','study assignment house book task',D(H,m(R_('book-open',w=9.4,x=0,y=0),12,14)))
add('school','timetable','schedule lessons plan week periods',U(B(12,4.3,10.2,2.5,2.2),B(5,11.6,3.2,3,1.9),B(5,19,3.2,2.6,1.9),B(12,13.2,2.6,4.6,1.9),B(12,20.3,2.6,1.5,1.2),B(19,10.2,3.2,1.6,1.3),B(19,17.6,3.2,4,1.9)))
LA=simple.fresh.AA(-4.6,-5,4.6,5,1.95)
add('school','grade','mark score result a plus exam',D(page,m(sc(LA,.92),10.3,12.6),m(sc(g_plus(3,2.1),.78),16.4,7.6)))
add('school','exam','test paper timed clock',place_badge(D(m(page,-1.4,-.6),L(2,(7.4,7),(13.6,7)),L(2,(7.4,11.2),(11.6,11.2)),L(2,(7.4,15.4),(9.4,15.4))),g_clock(5,1.8),17.4,17.2))
add('school','report-card','grades certificate results star',D(page,m(g_star(8),12,8.4),L(2,(8,15),(16,15)),L(2,(8,18.6),(13,18.6))))
add('school','multiple-choice','quiz test answers options',D(page,c(7.9,7,1.5),L(2,(11.8,7),(16.2,7)),D(c(7.9,12,2.3),c(7.9,12,.95)),L(2,(11.8,12),(16.2,12)),c(7.9,17,1.5),L(2,(11.8,17),(16.2,17))))
add('school','flashcards','learn vocabulary study cards',gap(B(15,12.6,6.3,8.6,3.4,10),D(B(9.4,11.6,6.6,8.9,3.6,-7),m(rot(sc(g_quest(2.1),1.05),-7),9.3,11.2))))
add('school','user-swap','substitute teacher replacement cover exchange',place_badge(R_('user',h=18,x=10,y=11),U(soft(U(L(1.9,(-3.9,-1.7),(3.4,-1.7)),L(1.9,(1.3,-3.8),(3.6,-1.7)),L(1.9,(3.9,2),(-3.4,2)),L(1.9,(-1.3,4.1),(-3.6,2))),0,.25)),17.6,17.4))
add('school','running-late','late absence hurry time',place_badge(R_('person-running',h=19.5,x=9.6,y=12),g_clock(4.5,1.7),18.4,17.6))
bd=B(12,9.8,10.6,7.6,3.6)
add('school','whiteboard','board lesson presentation draw',U(D(bd,line([(6.4,11.8)]+[(6.4+i*.55,10+2*math.sin(i*.75+1.2)) for i in range(0,14)],2)),L(2.4,(8.2,18.4),(6.4,22)),L(2.4,(15.8,18.4),(17.6,22))))
add('school','teacher','lesson lecture class board',gap(U(B(13.6,8.6,9.2,6.8,3.2)),U(c(6.6,11.6,2.7),P((1.6,15.6,2.4),(11.6,15.6,2.4),(11.6,23,1.6),(1.6,23,1.6)))))
dr=lambda x:D(B(x,11.3,4.5,9.6,2.2),L(1.7,(x-1.5,5.6),(x+1.5,5.6)),L(1.7,(x-1.5,8.8),(x+1.5,8.8)),L(1.9,(x+1.5,13.4),(x+1.5,15)))
add('school','lockers','storage cabinet changing room',U(dr(7),dr(17),L(2.2,(5,22),(5,21)),L(2.2,(19,22),(19,21))))
add('school','lunch-tray','canteen cafeteria food meal',D(B(12,12,10.8,8.6,3.8),D(c(9,12.6,4.3),c(9,12.6,2.1)),c(18.2,7.6,2),L(2,(16.6,12.4),(16.6,16.6)),L(2,(19.9,12.4),(19.9,16.6))))
half=lambda x,y,r:c(x,y,r).intersection(rect(x-r,y-r,x+r,y))
add('school','protractor','angle geometry math degrees',D(soft(U(half(12,17.6,10.8),B(12,17.6,10.8,1.6,1.5)),.9,0),soft(half(12,15.6,4.6),.8,0),*[line([(12+8.1*math.cos(math.radians(a)),17.6-8.1*math.sin(math.radians(a))),(12+12*math.cos(math.radians(a)),17.6-12*math.sin(math.radians(a)))],1.35) for a in(40,90,140)]))
add('school','set-square','triangle geometry ruler math',D(P((2,.6,3),(23.2,22,3.4),(2,22,3.4)),P((6.4,10.4,1.5),(13.6,17.8,1.6),(6.4,17.8,1.6))))
add('school','abacus','count math numbers beads',U(D(B(12,12,10.4,10.4,4),B(12,12,7.9,7.9,2)),*[L(1.3,(4,y),(20,y)) for y in(8.1,12.1,16.1)],*[B(x,y,1.35,1.75,1.1) for x,y in((7.2,8.1),(10.4,8.1),(16.6,8.1),(8.6,12.1),(16.4,12.1),(7.2,16.1),(13.6,16.1),(16.8,16.1))]))
add('school','diploma','graduation degree certificate scroll',gap(U(B(12,10.2,9.2,4.6,1.6),both(B(3,10.2,1.9,5.6,1.8))),U(c(12,13.4,3.9),P((8.9,15,0),(15.1,15,0),(15.8,23,1),(12,20.6,.6),(8.2,23,1)))))
add('school','pencil-case','pouch stationery zipper bag',U(D(B(12,16,10.8,6.1,4.6),L(1.7,(4.6,14),(15.6,14)),c(18,14,1.35)),L(3,(7.4,8),(6.6,3.4)),P((10.6,8.6,0),(10.6,4.4,.4),(12.3,1.4,.9),(14,4.4,.4),(14,8.6,0)),L(3,(17,8),(17.8,4.6))))
add('school','glue-stick','adhesive craft stationery',U(soft(P((8.6,1.8,2.2),(15.4,3.6,1.4),(15.4,7,.6),(8.6,7,.6)),.3,0),D(B(12,15.3,5.4,6.9,2.2),L(1.7,(3,18.2),(21,18.2)))))
add('school','pencil-sharpener','sharpen stationery',D(P((2,7.4,3),(22,4.4,3),(22,19.6,3),(2,16.6,3)),c(14.6,12,3.2),L(1.8,(6,9.8),(6,14.2))))
add('school','crayon','draw color kids wax',rot(U(P((9.9,5,.5),(10.9,1,.9),(13.1,1,.9),(14.1,5,.5)),D(B(12,14.4,4,8.6,1.8),L(1.6,(6,9.6),(18,9.6)),L(1.6,(6,19.2),(18,19.2)))),45,(12,12)))
add('school','fraction','math divide numerator',U(B(12,5,3.4,3.2,2),L(2.6,(3.2,12),(20.8,12)),B(12,19,3.4,3.2,2)))
add('school','exponent','power math x squared formula',U(L(3,(3.6,10),(12.6,20.4)),L(3,(12.6,10),(3.6,20.4)),line([(16,5.2),(16.6,3.7),(18.2,3.2),(19.8,3.9),(20,5.5),(16.2,10),(20.8,10)],2.2)))
add('school','periodic-element','chemistry atom table science',D(SQ,L(2.3,(8.4,9),(8.4,17)),L(2.3,(14,9),(14,17)),L(2.3,(8.4,13),(14,13)),L(1.7,(16,6.2),(17.2,5.5),(17.2,8.6))))
add('school','school-bag','backpack rucksack satchel',U(D(B(12,13.2,7.6,9,5.6),L(1.7,(7.6,9.2),(16.4,9.2)),D(B(12,17,4.9,3.4,2),B(12,17,3.4,2,1)),),D(B(12,4.4,3.6,3.2,2.8),B(12,5,1.6,2,1.2)),both(B(2.9,15.4,1.3,3.6,1.3))))
add('school','desk','table study work furniture',U(B(12,8,10.8,1.8,1.5),L(2.6,(4,11),(4,19)),D(B(17.3,15.4,3.7,4.2,1.7),L(1.8,(16.4,14.6),(18.2,14.6)))))
# ---------------- stylus
sty=simple.sty
ST=cen(sty(),12.2,11.8)
TIP=(3.9,20.1)
add('stylus','stylus','pen digital tablet s-pen draw',ST)
for n,t,g in(('charging','power battery zap',bolt_(9)),('settings','config cog gear',g_gear(4.5,8,1.5)),('check','connected ok',g_check(2.5)),('x','disconnected remove',g_x(3.8,2.4)),('plus','add pair',g_plus(3.8,2.4)),('sync','pair refresh',g_sync(3.5,2.1)),('sparkles','ai magic',g_spark(4.7)),('search','find lost',g_search(1.1)),('exclamation-point','warning alert',sc(g_excl(),1.05)),('bluetooth','wireless pair connect',line([(-2.9,-2.8),(2.8,2.6),(0,5.2),(0,-5.2),(2.8,-2.6),(-2.9,2.8)],1.5))):
    add('stylus','stylus-'+n,'pen digital '+t,place_badge(cen(sty(),10.8,10.8),g,17.9,17.6))
add('stylus','stylus-off','pen digital disabled',off(rot(ST,-90,(12,12)),) if 0 else U(soft(D(ST,slash().buffer(1.4)),.4,0),slash()))
SU=m(sc(sty(),.84),14.4,9.4)
tip=(14.4-8.7*.84,9.4+8.7*.84)
add('stylus','stylus-tap','click touch press',U(SU,arc(*tip,4.6,95,175,2),))
add('stylus','stylus-double-tap','click touch twice',U(m(SU,1,-1),arc(tip[0]+1,tip[1]-1,4.1,95,175,1.9),arc(tip[0]+1,tip[1]-1,7.4,98,172,1.9)))
add('stylus','stylus-hover','air proximity float',U(m(SU,1,-2.6),*[L(2.1,(x,21.6),(x+.9,21.6)) for x in(2.6,7.2,11.8,16.4,21)]))
add('stylus','stylus-write','handwriting note ink',U(m(SU,1,-2.4),line([(6.4,21.4)]+[(8+i*.5,21-1.1*math.sin(i*.62)) for i in range(0,26)],2.2)))
add('stylus','stylus-tilt','angle shading degrees',U(SU,L(2.3,(3.4,21.4),(20.6,21.4)),arc(tip[0],tip[1]+1,11.4,-26,-2,2.1)))
add('stylus','stylus-pressure','force sensitivity weight',U(m(SU,1,-2.8),P((2,20.2,.9),(22,17.8,1.6),(22,23,1.6),(2,22.6,.9))))
TB=D(B(11,13,9.8,8.6,4))
add('stylus','stylus-tablet','drawing tablet note device',gap(m(TB,-.2,.8),m(sc(sty(),.66),16.2,8.2)))
add('stylus','palm-rejection','hand touch ignore tablet',off(R_('hand',h=20.5)))
wv=lambda w,a=3.3:line([(3.2+i*.44,12-a*math.sin(i*2*math.pi/40)) for i in range(41)],w)
for n,w in(('thin',1.7),('medium',3.2),('thick',5.4)):add('stylus','stroke-'+n,'line width brush size',wv(w))
add('stylus','stroke-tapered','pressure line calligraphy brush',Polygon([(2.5+i*.47,12-3.3*math.sin(i*2*math.pi/40)-(.5+2.6*math.sin(i*math.pi/40))) for i in range(41)]+[(2.5+i*.47,12-3.3*math.sin(i*2*math.pi/40)+(.5+2.6*math.sin(i*math.pi/40))) for i in range(40,-1,-1)]).buffer(.3))
add('stylus','brush-size','width diameter dots',U(c(4,12,1.5),c(9.6,12,2.6),c(18.2,12,4.6)))
add('stylus','color-wheel','palette hue picker',D(c(12,12,10.8),c(12,12,3.5),*[line([(12+2*math.cos(math.radians(a)),12+2*math.sin(math.radians(a))),(12+13*math.cos(math.radians(a)),12+13*math.sin(math.radians(a)))],1.5) for a in range(30,390,60)]))
add('stylus','marker','felt pen draw highlighter',rot(U(P((9.8,4.6,.3),(9.8,2,.5),(14.2,.6,.9),(14.2,4.6,.3)),P((7.6,10.6,1.2),(9.4,5.9,.6),(14.6,5.9,.6),(16.4,10.6,1.2)),B(12,17.5,4.4,5.5,2)),225,(12,12)))
# ---------------- phone & ui
PH=B(12,12,6.9,10.9,4);FR=D(PH,B(12,12,4.7,8.7,2.2))
add('devices','smartphone-island','phone punch hole notch',D(PH,L(2.1,(10.6,4.4),(13.4,4.4))))
add('devices','smartphone-fold','foldable phone hinge book',U(P((1.8,4.4,2.6),(11.1,2,1.2),(11.1,22,1.2),(1.8,19.6,2.6)),P((22.2,4.4,2.6),(12.9,2,1.2),(12.9,22,1.2),(22.2,19.6,2.6))) )
add('devices','smartphone-flip','foldable phone clamshell',U(D(P((5.2,2.4,3),(18.8,2.4,3),(17.4,10.9,1.1),(6.6,10.9,1.1)),L(1.8,(11,5.2),(13,5.2))),P((6.6,12.7,1.1),(17.4,12.7,1.1),(18.8,21.8,3),(5.2,21.8,3))))
add('devices','home-screen','apps launcher phone grid',D(PH,*[B(x,y,1.1,1.1,.8) for x in(8.4,12,15.6) for y in(6,10)],L(2.3,(8.6,18.6),(15.4,18.6))))
add('devices','app-drawer','launcher apps swipe phone',D(PH,soft(L(2.1,(9.4,8),(12,5.4),(14.6,8)),.3),*[B(x,y,1.1,1.1,.8) for x in(8.4,12,15.6) for y in(13.2,17.4)]))
add('devices','quick-settings','control center toggles phone',D(PH,L(2.6,(8.7,6.4),(10.2,6.4)),L(2.6,(13.8,6.4),(15.3,6.4)),L(2.6,(8.7,10.6),(10.2,10.6)),L(2.6,(13.8,10.6),(15.3,10.6)),L(2,(8.6,15.4),(15.4,15.4))))
add('devices','bottom-sheet','drawer panel phone modal',U(FR,soft(B(12,18,4.7,5.2,1.8).intersection(rect(0,0,24,22)),.1),) .difference(L(1.5,(10.9,15.2),(13.1,15.2))))
add('devices','dialog','modal popup alert phone',U(FR,B(12,12,3.1,2.9,1.4)))
add('devices','toast-message','snackbar notification phone',U(FR,L(2.4,(10.3,17.2),(13.7,17.2))))
add('devices','notification-banner','heads up push phone',D(PH,B(12,6.6,4.2,1.9,1.3)))
add('devices','always-on-display','aod clock lock screen phone',D(PH,D(c(12,9.2,3.5),soft(L(1.3,(12,7.4),(12,9.4),(13.2,10.2)),.1)),L(1.8,(10.6,17.4),(13.4,17.4))))
add('devices','screen-record','capture video phone',D(PH,D(c(12,11.6,3.8),c(12,11.6,2))))
add('devices','screenshot','capture crop phone',U(raw('scan'),B(12,12,3.6,6,2.2)))
add('devices','split-screen','multitasking phone window',U(B(12,6.3,6.9,5.2,3),B(12,17.7,6.9,5.2,3)))
add('devices','one-handed-mode','reachability phone small',gap(D(PH,B(12,12,4.7,8.7,2.2)),B(14.6,16,5.6,6.6,2.2)) if 0 else U(FR,B(13,15.2,2.5,4.3,1.2)))
add('devices','sim-dual','card mobile network',gap(P((2.6,2,2.6),(9.6,2,2),(13,5.6,1.4),(13,17,2.6),(2.6,17,2.6)),D(P((9,6.6,2.6),(17,6.6,2),(21.4,11,1.6),(21.4,22.2,2.6),(9,22.2,2.6)),B(15.2,16.4,2.5,2.5,1.2))))
G5=U(line([(18+3.9*math.cos(math.radians(a)),12+5.7*math.sin(math.radians(a))) for a in range(-38,-361,-8)],2.6),L(2.6,(18.8,12.3),(21.9,12.3)))
add('connectivity','network-5g','mobile data signal',soft(U(U(L(2.6,(9.6,6.3),(4.1,6.3),(3.6,11.2)),line([(5.9+3.7*math.cos(math.radians(a)),13.9+3.8*math.sin(math.radians(a))) for a in range(-128,146,8)],2.6)),G5),0,.4))
add('connectivity','network-4g','mobile data signal lte',soft(U(line([(8.4,17.8),(8.4,6.3),(2.6,14.2),(10.6,14.2)],2.6),G5),0,.4))
PT=R_('pointer',h=14.6,x=12,y=15.4);ft=min((p for g in parts(PT) for p in g.exterior.coords),key=lambda p:p[1])
add('gestures','gesture-tap','touch click finger',U(PT,arc(ft[0],ft[1]+2,5,195,345,2.1)))
add('gestures','gesture-double-tap','touch twice finger',U(m(PT,0,1.4),arc(ft[0],ft[1]+3.2,4.6,200,340,1.9),arc(ft[0],ft[1]+3.2,7.9,208,332,1.9)))
ar=lambda a:rot(soft(U(L(2.4,(-5.6,0),(5,0)),L(2.4,(2.6,-2.7),(5.3,0),(2.6,2.7))),0,.3),a)
add('gestures','gesture-swipe-right','slide finger next',U(m(PT,0,1),m(ar(0),12,3.4)));add('gestures','gesture-swipe-left','slide finger back',U(m(PT,0,1),m(ar(180),12,3.4)))
add('gestures','gesture-swipe-up','slide finger scroll',U(m(PT,-3.4,0),m(ar(-90),20,9)));add('gestures','gesture-swipe-down','slide finger scroll',U(m(PT,-3.4,0),m(ar(90),20,9)))
add('gestures','gesture-long-press','hold touch finger',gap(D(c(ft[0],ft[1]+2.2,7.4),c(ft[0],ft[1]+2.2,5.2)),PT))
dd=lambda a:rot(g_arrow(0,.95),a)
add('gestures','pinch-out','zoom in spread fingers',U(c(8.6,15.4,2.9),c(15.4,8.6,2.9),m(dd(225),3.9,20.1),m(dd(45),20.1,3.9)))
add('gestures','pinch-in','zoom out fingers',U(c(4.2,19.8,2.9),c(19.8,4.2,2.9),m(dd(45),9,15),m(dd(225),15,9)))
bar=B(12,12,10.8,4.9,4.4)
add('ui','ui-button','cta press click component',gap(m(bar,0,-2.6),m(fit(raw('mouse-pointer-2'),0,0,h=10),16.6,16.6)))
add('ui','ui-stepper','number increment quantity component',D(bar,L(1.5,(12,5),(12,19)),L(2.1,(5.2,12),(8.4,12)),m(sc(g_plus(2.9,2.1),.95),17,12)))
add('ui','ui-dropdown','select menu component',D(bar,L(2.1,(5.6,12),(11.4,12)),L(2.1,(15.4,11),(17.2,12.9),(19,11))))
add('ui','ui-search-bar','find input component',D(bar,m(sc(g_search(.9),.82),6.8,12.2),L(2.1,(12.6,12),(18.6,12))))
add('ui','ui-slider','range volume component',U(L(2.8,(2.6,12),(8,12)),c(13,12,4),L(2.8,(18.4,12),(21.4,12))))
add('ui','ui-progress-bar','loading component',D(B(12,12,10.8,3.9,3.8),L(3.2,(14.4,12),(18.9,12))))
add('ui','ui-radio-group','options choice component',U(D(c(5,6.4,3.6),c(5,6.4,1.4)),L(2.8,(12.4,6.4),(21,6.4)),D(c(5,17.6,3.6),c(5,17.6,1.75)),L(2.8,(12.4,17.6),(18,17.6)),c(5,6.4,.01)))
add('ui','ui-tabs','navigation component',U(B(5.6,5.6,4.4,2.8,2),L(2.4,(14,6.6),(15,6.6)),L(2.4,(19.6,6.6),(20.6,6.6)),B(12,15.6,10.8,5.7,3.4)))
add('ui','ui-carousel','slider gallery component',U(B(12,9.6,6.2,7.4,3.4),both(soft(B(.9,9.6,3.4,5.4,1.8).intersection(rect(1,0,8,24)),.5)),c(12,21,1.5),both(c(7.4,21,1.2))))
add('ui','ui-tooltip','hint popover component',D(soft(U(B(12,10,10.8,6.6,4),P((7,15,0),(17,15,0),(12,22,1.4))),.2,.8),L(2.1,(7,10),(17,10))))
add('ui','ui-avatar-stack','group members component',gap(gap(D(c(18,12,4.9),) ,c(12.4,12,4.9)),c(6.4,12,5.2)))
add('ui','ui-chips','tags filter component',U(D(B(7.2,7.2,6,3.3,3.1),L(1.8,(5,7.2),(6.4,8.6),(9,5.9))),B(18.6,7.2,3.6,3.3,3.1),B(5.6,16.8,4.4,3.3,3.1),B(16.8,16.8,5.4,3.3,3.1)))
add('ui','ui-accordion','collapse expand component',U(D(B(12,5.2,10.8,3.6,2.8),L(1.9,(15.6,4.4),(17.2,6),(18.8,4.4))),L(2.3,(4.6,12),(17,12)),D(B(12,18.8,10.8,3.6,2.8),L(1.9,(15.6,18),(17.2,19.6),(18.8,18)))))
add('ui','ui-pagination','pages dots component',U(c(4,12,2.2),L(4.4,(10.4,12),(14,12)),c(20.2,12,2.2)))
add('ui','ui-skeleton','loading placeholder component',U(c(5.6,6.6,4),L(2.6,(13,4.8),(21,4.8)),L(2.6,(13,9),(18,9)),B(12,17.4,10.6,4.4,3)))
# ---------------- media & ai
def sk(num,fwd):
    a=arc(12,13,9,-58,212,2.5);a=U(a,P((10.8,.6,1),(17.4,4.9,1),(10.8,9.2,1))) if 0 else a
    h=P((15.2,.9,1),(15.2,9.3,1),(21.2,5.1,1.1)) if 0 else None
    g=U(arc(12,13,8.9,-25,245,2.5),L(2.5,(8.2,5),(12.6,5)),P((11.8,.9,.9),(18,5,1),(11.8,9.1,.9)))
    g=soft(U(arc(12,13,8.9,0,262,2.5),P((11,.4,.9),(17,4.4,1),(11,8.4,.9))),0,.3)
    return U(g if fwd else flip(g),num)
d1=L(1.9,(8.4,11.2),(9.8,10.4),(9.8,16.2));d0=D(B(14,13.3,2.5,3.9,2.3),B(14,13.3,.75,2.1,.7));d3=line([(7.6,10.5),(10.2,10.5),(8.9,12.6),(10.5,13.5),(10.3,15.6),(8.6,16.2),(7.4,15.6)],1.8)
add('media','skip-forward-10','seconds seek player',sk(U(digit(1,9,13.3,7,1.8),digit(0,14,13.3,7,1.8)),True));add('media','skip-back-10','seconds rewind player',sk(U(digit(1,9,13.3,7,1.8),digit(0,14,13.3,7,1.8)),False))
add('media','skip-forward-30','seconds seek player',sk(U(digit(3,9.3,13.3,7,1.7),digit(0,14.5,13.3,7,1.7)),True));add('media','skip-back-30','seconds rewind player',sk(U(digit(3,9.3,13.3,7,1.7),digit(0,14.5,13.3,7,1.7)),False))
add('media','lyrics','song text karaoke',D(raw('message-square'),m(note_(8.4),12,10.4)))
add('media','equalizer-bars','music playing sound',U(*[L(3.2,(x,20.4),(x,y)) for x,y in((3.4,12),(9.1,5),(14.9,14.6),(20.6,8.4))]))
add('media','vinyl','record album music player',gap(c(15,12,8.2).difference(c(15,12,1.5)),B(7.6,12,6.2,8.8,2.8)))
add('media','autoplay','repeat play next',U(raw('rotate-cw'),m(g_play(1.02),11.9,12.2)))
add('media','video-call','facetime meeting chat',D(raw('message-square'),U(B(10.6,10.5,3.7,3.2,1.9),P((15.1,10.5,.4),(17.7,8.2,.7),(17.7,12.8,.7)))))
add('media','karaoke','sing microphone party',U(R_('mic-vocal',h=17.5,x=9.6,y=13.6),m(note_(8.6),19,5.4)))
add('media','podcast-studio','mic show audio broadcast',U(B(12,8.4,3.4,5.4,3.3),L(2.4,(12,18),(12,21.2)),L(2.4,(8.6,21.6),(15.4,21.6)),both(arc(12,8.8,8.2,140,215,2.3)),) )
add('media','live','broadcast stream on air record',U(c(12,12,3.6),both(arc(12,12,8,135,225,2.5)),both(arc(12,12,11.6,140,220,2)) if 0 else both(L(.1,(12,12),(12.01,12)))))
add('media','story','status ring camera social',U(*[arc(12,12,9.7,a+9,a+111,2.3) for a in(-90,30,150)],c(12,12,6)))
add('ai','robot-happy','bot assistant ai face',U(D(B(12,13.6,8.9,7.6,5.2),face(3.6,12.4,1.55),arc(12,14,3.3,35,145,1.8)),L(2.3,(12,6),(12,3.4)),c(12,2.9,1.9),both(B(1.9,13.6,1.1,2.9,1.1))))
add('ai','prompt','ai input ask generate',gap(D(m(bar,0,2.4),L(2.1,(5.8,14.4),(12.2,14.4))),m(g_spark(5.2),18.2,7)))
add('ai','ai-chat','assistant bot conversation sparkle',D(raw('message-square'),m(g_spark(5),12,10.4)))
add('ai','ai-brain','intelligence machine learning',gap(R_('brain',h=19,x=10.8,y=13),m(g_spark(5),18.4,5.6)))
add('ai','wand-stars','magic ai generate',U(m(rot(D(B(0,0,2.3,9.6,1.7),L(1.5,(-4,-4.9),(4,-4.9))),45),9.2,14.8),m(g_spark(4.2),6,5.2),m(g_spark(3.1),19.8,16.4),c(20.4,2.9,1.3) if 0 else m(g_spark(.1),20,20) if 0 else c(12.9,3.2,1.25)))
# ---------------- home
add('home','thermostat','temperature heating climate',D(c(12,12,10.8),D(c(12,12,7.4),c(12,12,5.3),P((12,12,0),(2,26,0),(22,26,0))),L(2.1,(12,12),(14.6,8.9))))
add('home','smart-lock','door wireless security',U(R_('lock',h=15.5,x=9.3,y=14.6),arc(14.6,8.4,4.4,-82,-4,2.1),arc(14.6,8.4,7.7,-82,-4,2.1)))
add('home','doorbell','ring visitor chime',D(B(12,12,5.9,10.9,4.4),c(12,7,1.6),D(c(12,15.4,3.5),c(12,15.4,1.6))))
add('home','curtains','window blinds drapes',U(L(2.5,(2.4,3.4),(21.6,3.4)),both(path((3,6),(10.9,6),(10.6,12.6,8.2,15.4,5.9,16.4),(7.6,17.6,7.8,19.6,7.6,21.6),(3,21.6)).buffer(-.7).buffer(.7))))
add('home','kettle','boil water tea',U(D(P((7.4,7.4,3),(16,7.4,3),(18.4,21.6,3),(5,21.6,3)),L(1.7,(4,17.6),(20,17.6))),L(2.3,(10.4,4.6),(13,4.6)),L(2.5,(6.4,11.6),(3.4,8.6)),soft(arc(17,12.3,4.3,-95,78,2.3),0)))
add('home','toaster','bread breakfast',U(D(B(12,15,10,6.6,4.2),c(17.6,13.2,1.35),L(1.8,(17.6,16.2),(17.6,17.6)),L(1.9,(6,13.4),(12,13.4))),B(11,5.4,5.4,3.2,2.6).difference(rect(0,7.1,24,10)),both(L(2.4,(5.6,21.8),(5.6,22.1)))))
add('home','oven','cook bake stove',D(B(12,12,9.8,10.6,3.8),c(6.6,5.6,1.2),c(10.2,5.6,1.2),L(1.9,(14.6,5.6),(17.8,5.6)),D(B(12,15,6.6,4.9,2.4),L(2,(8.6,13.4),(15.4,13.4)))))
add('home','dishwasher','clean plates kitchen',D(B(12,12,9.8,10.6,3.8),L(1.9,(6.4,5.6),(9.6,5.6)),c(17.4,5.6,1.2),D(c(12,14.8,5.2),c(12,14.8,3.1))))
add('home','smart-speaker','voice assistant home audio',U(D(B(12,13,7.2,9.4,5.6),ell(12,8,4.2,1.7)),) .difference(U(*[c(x,y,.95) for x,y in((8.6,14),(12,14.6),(15.4,14),(9.4,17.8),(12.1,18.4),(14.8,17.8))])))
add('home','outlet','socket plug power electricity',D(SQ,D(c(12,12,6.8),c(12,12,5)),c(9.7,12,1.25),c(14.3,12,1.25)))
add('home','light-switch','toggle lamp wall',D(B(12,12,7.4,10.4,3.8),D(B(12,12,3.9,6.4,2.2),B(12,8.9,2.3,2.1,1.1))))
add('home','frying-pan','cook kitchen skillet',U(D(c(8.9,15.1,7.7),D(c(8.9,15.1,5.4),c(8.9,15.1,3.7))),L(3.3,(15.4,8.6),(20.8,3.2))))
add('home','candle','light flame relax',U(D(B(12,16.6,4.6,5.8,2),L(1.7,(10,11),(10,14.6))),path((12,1),(14.6,3.8,14.9,5.2,14.6,6.6),(14.2,8.4,13.2,9,12,9),(10.8,9,9.8,8.4,9.4,6.6),(9.1,5.2,9.4,3.8,12,1)).buffer(.1)))
add('home','hanger','clothes wardrobe fashion',soft(U(line([(9.3,6)]+[(12+2.5*math.cos(math.radians(a)),5.4+2.5*math.sin(math.radians(a))) for a in range(180,425,12)]+[(12,9.2),(12,11)],2.3),P((12,9.6,1.2),(23,18.2,1.9),(21.2,20.6,1.6),(2.8,20.6,1.6),(1,18.2,1.9)).difference(P((12,13.4,1),(17.2,17.6,.9),(6.8,17.6,.9)))),0,.3))
add('home','clothes-iron','laundry press steam',U(D(path((2,17.4),(2,12.4,6.4,9.4,11.4,9.4),(16.6,9.4),(19.6,9.4),(21.8,17.4)).buffer(-.5).buffer(1),L(1.9,(9,13.6),(15,13.6))),L(2.6,(8.6,5.6),(16.4,5.6),(18.2,9.6)),L(2.4,(2.4,21),(21.6,21))))
# ---------------- food
add('food','sushi','japanese rice fish',U(path((1.8,10.6),(1.8,6,7,3.8,12.4,3.8),(18,3.8,22.2,6.4,22.2,10.6),(22.2,12.6,20.6,13,18.6,12.4),(14.4,11.2,9.6,11.2,5.4,12.6),(3.2,13.2,1.8,12.6,1.8,10.6)).difference(U(L(1.5,(8.4,2.6),(10,13)),L(1.5,(14.6,2.6),(16,13)))),path((3.6,16.2),(8.6,13,15.4,13,20.4,16),(21.4,20,19.6,21,17,21),(7,21),(4.4,21,2.6,20,3.6,16.2))))
add('food','bubble-tea','boba drink milk tea',U(D(P((4.4,8.6,.9),(19.6,8.6,.9),(17.6,22.8,2.8),(6.4,22.8,2.8)),c(9.4,19.2,1.15),c(12.4,16.9,1.15),c(15,19.4,1.15)),B(12,5.7,8.4,1.45,1.3),L(2.1,(13.2,4),(14.8,.9))))
add('food','french-fries','fast food potato',U(*[gapf for gapf in(L(2.5,(6.4,10),(5.4,5)),L(2.5,(10.2,10),(9.9,2.6)),L(2.5,(13.9,10),(14.2,3.8)),L(2.5,(17.6,10),(18.8,5.4)))]).difference(P((3.9,8.9,0),(12,12.4,0),(20.1,8.9,0),(20.1,24,0),(3.9,24,0))).union(path((4.2,10.4),(8,13.2,16,13.2,19.8,10.4),(18.4,22.4),(5.6,22.4)).buffer(-.6).buffer(1)))
add('food','taco','mexican snack tortilla',U(path((1.6,19),(1.6,11.4,6.6,6.4,12.4,6.4),(18.2,6.4,22.6,11.4,22.6,19),(22.6,20.6,21.6,21,20.4,21),(3.8,21),(2.6,21,1.6,20.6,1.6,19)).difference(U(c(8,16.2,1.1),c(13,12.8,1.1),c(16.6,17,1.1))),arc(12.1,18.6,14.2,-122,-58,0.1) if 0 else U(c(6,6.2,1.9),c(10.4,3.9,2.1),c(15.4,4.1,2.1),c(19.4,6.9,1.8)).difference(ell(12.1,18.4,11.9,13.4))))
add('food','watermelon','fruit summer slice',U(D(soft(c(12,6,13.2).intersection(rect(-2,6.2,26,22)),0),).difference(U()).intersection(c(12,6,10.2)).buffer(-.7).buffer(.7).difference(U(L(1.7,(8.6,9.4),(8.8,10)),L(1.7,(15.4,9.4),(15.2,10)),L(1.7,(12,11.4),(12,12.2)))),arc(12,6,12.9,7,173,2.5)))
add('food','strawberry','fruit berry',gap(D(path((3.4,11.4),(3.4,7.6,6.4,6,12,6),(17.6,6,20.6,7.6,20.6,11.4),(20.6,16.6,15.4,22.8,12,22.8),(8.6,22.8,3.4,16.6,3.4,11.4)),c(8,13.4,1.05),c(12,15.4,1.05),c(16,13.4,1.05),c(10.2,18.9,1),c(13.9,18.9,1)),soft(U(L(2.6,(12,5.6),(12,1.9)),P((5.6,5.6,1),(12,3.2,1),(18.4,5.6,1),(14.8,7.1,.8),(12,9.8,1),(9.2,7.1,.8))),.2,.4),1.1))
add('food','mushroom','fungi vegetable',U(D(path((1.6,12),(1.6,5.6,6.4,1.6,12,1.6),(17.6,1.6,22.4,5.6,22.4,12),(22.4,13.8,21.4,14.4,19.8,14.4),(4.2,14.4),(2.6,14.4,1.6,13.8,1.6,12)),c(8,7.4,1.9),c(14.4,5.6,1.35),c(16.6,10.2,1.6)),P((8.4,15.9,.5),(15.6,15.9,.5),(16.6,22.6,2.4),(7.4,22.6,2.4))))
add('food','pancakes','breakfast stack syrup',U(B(12,20.2,10,1.9,1.8),B(12,15,9.2,1.9,1.8),D(path((2.8,9.8),(2.8,8,4,7.4,6,7.4),(18,7.4),(20,7.4,21.2,8,21.2,9.8),(21.2,11.4,20,11.8,18,11.8),(6,11.8),(4,11.8,2.8,11.4,2.8,9.8))),B(12,4.2,2.9,1.8,1.1)))
add('food','toast','bread breakfast slice',D(path((5,21.6),(4,21.6,3.6,21,3.6,20),(3.6,11.6),(1,9.6,1,3,7,2.6),(17,2.6),(23,3,23,9.6,20.4,11.6),(20.4,20),(20.4,21,20,21.6,19,21.6)),fit(M['heart'],12,12.4,w=8)))
add('food','jam-jar','honey preserve spread',U(B(12,3.8,6.6,2,1.4),D(B(12,14.8,8.6,7.7,4),B(12,15.2,4.8,3.2,1.6))))
add('food','chili-pepper','spicy hot food',gap(path((15.6,7),(20.6,7.2,21.8,10.6,20.4,14),(18,20,10.4,22.4,3.4,21.8),(1.8,21.6,1.8,20.2,3.2,19.8),(8.6,18.2,10.2,14.4,10.6,11),(11,8.2,12.8,6.9,15.6,7)),soft(U(L(2.5,(15.8,6.4),(18.4,2)),B(15.8,6.4,3.6,1.5,1.3,14)),0,.3),1.0))
# ---------------- weather & space
TH=R_('thermometer',h=21,x=7.6,y=12)
add('weather','temperature-up','hot warmer heat',U(TH,m(g_arrow(0,1.25),18,8)));add('weather','temperature-down','cold cooler frost',U(TH,m(g_arrow(180,1.25),18,8)))
add('weather','humidity','water percent moisture',D(R_('droplet',h=21.8),c(9.2,12.6,1.25),c(14.6,17.4,1.25),L(1.8,(14.6,12.2),(9.4,17.8))))
add('weather','uv-index','sun protection skin',U(R_('sun',h=21.8).difference(c(12,12,0.1))).difference(U(L(1.5,(10.6,10.6),(10.6,12.2),(11.3,13.3),(12.7,13.3),(13.4,12.2),(13.4,10.6)))))
add('weather','snowman','winter snow christmas',U(D(c(12,16.6,6.1),c(12,14.9,1),c(12,18.3,1)),D(c(12,7.3,4),both(c(10.5,7,.75))).difference(c(12,16.6,7.2)),L(2.1,(7.8,4.1),(16.2,4.1)),B(12,2.2,2.5,1.5,.8),both(L(1.9,(3,11),(5.3,12.8)))))
add('weather','moon-full','lunar phase night',D(c(12,12,10.6),c(8.6,8.6,2.2),c(15.6,12.6,1.5),c(10,16,1.7),c(15.4,6.8,1)))
add('weather','moon-new','lunar phase night',D(c(12,12,10.6),c(12,12,8.3)))
add('weather','moon-quarter','lunar phase half night',U(D(c(12,12,10.6),c(12,12,8.3)),soft(c(12,12,7).intersection(rect(12.6,0,24,24)),.8,0)))
add('space','planet','saturn ring astronomy',gap(D(ell(0,0,12.4,4.4),ell(0,0,10.1,2.3)),c(0,0,0.01)).union(Point(0,0).buffer(.001)) if 0 else rot(U(D(ell(12,12,12.2,4.3),ell(12,12,9.8,2.2),c(12,12,7.9).intersection(rect(0,0,24,12.3))),D(c(12,12,6.6),D(ell(12,12,12.2+1.3,4.3+1.25),rect(0,0,24,12)),)).difference(rect(0,0,0,0)),-24,(12,12)))
add('space','shooting-star','comet wish night',U(m(fit(M['star'],0,0,w=12.8),15.8,8.4),L(2.4,(7.4,13.6),(2.6,18.4)),L(2.4,(10.6,16.8),(6.4,21)),L(2.4,(5.4,9.6),(3.8,11.2)) ))
add('space','ufo','alien spaceship saucer',U(D(half(12,10.4,5.4),L(1.6,(9.5,8.4),(10.4,7.2))),D(ell(12,12.6,11,3.6),both(c(6.4,12.8,1)),c(12,13.6,1)).difference(rect(0,0,0,0)),L(2.1,(7.4,18.6),(6.2,21.4)),L(2.1,(12,19),(12,21.8)),L(2.1,(16.6,18.6),(17.8,21.4))))
# ---------------- travel, places, play
add('travel','passport','travel id border document',D(page,D(c(12,9.8,4.2),ell(12,9.8,1.55,2.7)) if 0 else D(c(12,9.8,4),L(1.3,(7,9.8),(17,9.8)),D(ell(12,9.8,2.3,4.4),ell(12,9.8,1.0,3.9))),L(2,(9,18),(15,18))))
add('travel','traffic-light','signal stop go street',U(D(B(12,12,5.2,10.8,4),*[c(12,y,1.9) for y in(6,12,18)]),both(P((5.6,5,.4),(5.6,8.4,.8),(3,5.4,.9)),12),both(P((5.6,11,.4),(5.6,14.4,.8),(3,11.4,.9)))))
add('travel','skateboard','skate sport street',U(soft(line([(1.9,8),(4.8,11.2),(19.2,11.2),(22.1,8)],3),0,1),both(c(7,16.4,2.5))))
_t=m(sc(simple.OV['tree-palm'],.78),3.2,-.3)
add('travel','island','beach vacation palm sea',U(_t,soft(D(half(12,20.4,8.2).intersection(rect(0,15.2,24,20.4)),_t.buffer(1.1)),.35,0),L(2.2,(5,22.4),(19,22.4))))
add('travel','summit','mountain peak flag goal',U(D(raw('mountain')) if 0 else P((1.4,22,2.4),(8.6,9.4,2),(12.4,14.4,1),(15,11.4,1.6),(22.6,22,2.4)),L(2,(8.6,10),(8.6,2)),P((8.6,1.2,.5),(15.4,3.7,1),(8.6,6.4,.5))))
add('travel','windmill','wind energy turbine power',U(P((11,13.4,.3),(13,13.4,.3),(14,22.8,.8),(10,22.8,.8)),*[rot(path((12,8.2),(10.4,6.4,10.8,2.4,12,-1),(13.6,2,13.8,6,12,8.2)).buffer(.35),a,(12,10)) for a in(0,120,240)],c(12,10,1.5)))
add('travel','lantern','camping light night',U(arc(12,6,4,190,350,2.1),B(12,7.3,4.6,1.5,1),D(B(12,13.8,5.9,3.9,2),path((12,10.9),(14,13,13.9,16.3,12,16.3),(10.1,16.3,10,13,12,10.9))),B(12,20.5,6.9,1.7,1.3)))
add('gaming','potion','magic bottle flask elixir',D(U(B(12,2.9,3.2,1.5,1.1),soft(U(c(12,15,7.9),rect(9.8,5.8,14.2,9)),.2,1)),D(c(12,15,5.6),rect(0,0,24,14.4),c(12,15,0)) if 0 else U(line([(6.9,13.4),(9,12.6),(12,13.9),(15,15),(17.1,14.2)],1.8),c(13.8,18.3,1.05),c(9.6,17.2,1.2))))
add('gaming','treasure-chest','loot reward gold',U(D(path((1.6,11),(1.6,6,4.4,3.4,8,3.4),(16,3.4),(19.6,3.4,22.4,6,22.4,11)).buffer(-.5).buffer(.8),),D(B(12,17,10.6,4.6,2.2))).difference(B(12,12.8,3.4,3.3,1.8)).union(B(12,12.8,1.9,1.9,1.1)))
add('gaming','coin-stack','money points currency',U(*[B(8,y,6.6,1.55,1.5) for y in(20.6,16.1,11.6)],*[B(17.6,y,0,0,0) if 0 else B(18.8,y,3.4,1.55,1.4) for y in(20.6,16.1)],D(c(16.8,7,5),L(1.8,(16.8,5.2),(16.8,8.8)))))
add('gaming','heart-half','health life damage',U(D(M24['heart'],rect(12,0,24,24)).intersection(rect(0,0,12,24)),D(M24['heart'],M24['heart'].buffer(-2.1)).intersection(rect(11.9,0,24,24))))
add('gaming','level-up','rank upgrade shield chevrons',D(raw('shield'),L(2.2,(8.4,11),(12,7.6),(15.6,11)),L(2.2,(8.4,16),(12,12.6),(15.6,16))))
add('gaming','arcade-machine','retro game cabinet',U(D(P((5.4,1.6,2),(18.6,1.6,2),(18.6,11.4,1),(20.4,15.6,1.2),(3.6,15.6,1.2),(5.4,11.4,1)),B(12,6.8,4.2,2.9,1.3),L(1.9,(8,13.4),(9,13.4)),c(15.2,13.4,.95)),D(P((4.9,17.1,.5),(19.1,17.1,.5),(19.1,22.6,1.4),(4.9,22.6,1.4)),L(1.7,(10.8,19.9),(13.2,19.9)))))
add('sports','basketball-hoop','net sport score',U(D(B(12,7.2,10.4,6.2,3),D(B(12,8,4.2,3,1.1),B(12,8,2.5,1.5,.4))),L(2.1,(5.8,15.4),(18.2,15.4)),L(1.9,(7.6,16),(9.2,22)),L(1.9,(12,16),(12,22)),L(1.9,(16.4,16),(14.8,22)),L(1.7,(8.6,19.4),(15.4,19.4))))
add('sports','bowling-pin','strike sport',D(path((12,1.2),(14.6,1.2,15.6,3,15.4,5),(15.2,7.4,14.4,8.4,15,10.4),(15.6,12.4,17.4,14,17.2,17.4),(17,20.6,15.8,22.8,14.6,22.8),(9.4,22.8),(8.2,22.8,7,20.6,6.8,17.4),(6.6,14,8.4,12.4,9,10.4),(9.6,8.4,8.8,7.4,8.6,5),(8.4,3,9.4,1.2,12,1.2)),L(1.5,(7,6.9),(17,6.9)),L(1.5,(7,9.7),(17,9.7))))
add('sports','yo-yo','toy play trick',U(D(c(12,15,7.8),D(c(12,15,4.4),c(12,15,2.4))),L(1.9,(12,6.5),(12,4.6)),D(c(12,2.9,2.3),c(12,2.9,.7)) if 0 else arc(12,2.9,1.5,0,360,1.6)))
# ---------------- health
add('health','tooth','dentist dental teeth',path((12,4.2),(13.6,3.6,15,2,17.2,2),(20.6,2,22,5,21.6,8.6),(21.2,12.4,19.4,14,18.8,17.4),(18.2,20.6,17.6,22.6,16,22.6),(13.8,22.6,14.2,15.4,12,15.4),(9.8,15.4,10.2,22.6,8,22.6),(6.4,22.6,5.8,20.6,5.2,17.4),(4.6,14,2.8,12.4,2.4,8.6),(2,5,3.4,2,6.8,2),(9,2,10.4,3.6,12,4.2)))
add('health','face-mask','medical protection virus',U(D(path((4.6,8.2),(8,7.6,10,5.4,12,5.4),(14,5.4,16,7.6,19.4,8.2),(19.4,13),(19.4,17.6,15,20.4,12,20.4),(9,20.4,4.6,17.6,4.6,13)),L(1.8,(8.4,11),(15.6,11)),L(1.8,(9,14.8),(15,14.8))),both(soft(line([(4.6,9.4),(2,9),(1.9,12.6),(5.2,15.8)],1.9),0,.3))))
add('health','sleep','zzz night rest bedtime',U(R_('moon',h=17.5,x=9.8,y=13.8),line([(15.4,2.4),(20.8,2.4),(15.4,8.4),(20.8,8.4)],2.2)))
add('health','meditation','yoga calm mindfulness relax',U(c(12,4.3,3.2),soft(U(P((9,8.9,1.4),(15,8.9,1.4),(15.4,18,1),(8.6,18,1)),both(L(2.3,(9.4,10.4),(6.4,15.4),(3.4,16.6))),L(3.6,(4.8,20.4),(19.2,20.4)) ),0,.5)))
add('health','first-aid-kit','medical emergency case',U(D(B(12,14,10.8,7.8,4),m(g_plus(3.9,2.5),12,14)),D(B(12,6.2,4.6,4,2.8),B(12,7.4,2.4,3.1,1.2)).difference(rect(0,6.1,24,24)) ))
# ---------------- animals
ears=lambda x,y,r:both(c(x,y,r))
def head(g,*cut):return D(soft(g,0,.5),*cut)
add('animals','bear','animal face teddy cute',head(U(ears(5.4,5.6,3.6),B(12,13,9.8,8.6,7.6)),face(4,11.4,1.3),D(ell(12,15.8,4.1,3.2),ell(12,14.7,1.5,1.05),L(1,(12,15),(12,17)))))
add('animals','fox','animal face cute',head(P((3,1.6,1.3),(8.4,5.6,1),(15.6,5.6,1),(21,1.6,1.3),(22,12.6,3),(12,22.6,2.6),(2,12.6,3)),face(4.1,11.4,1.3),ell(12,18.6,1.7,1.25)))
add('animals','bunny','rabbit face easter cute',head(U(both(ell(8,6.3,2.6,5.6)),B(12,15.6,8.2,6.9,6.4)),face(3.4,14.2,1.25),ell(12,17.2,1.35,1),both(L(1.6,(8,4.6),(8,8)))))
add('animals','penguin','bird animal cold linux',U(D(path((12,1.4),(17.2,1.4,19.4,5.4,19.4,12.4),(19.4,18.6,16.6,21.4,12,21.4),(7.4,21.4,4.6,18.6,4.6,12.4),(4.6,5.4,6.8,1.4,12,1.4)),soft(D(U(both(c(9.6,8.6,2.9)),ell(12,15,4.9,5.1)),),0,.5).difference(U(both(c(9.9,8.4,1.15)),P((10,10.7,.5),(14,10.7,.5),(12,13.2,.7))))),both(ell(8.4,21.7,2.7,1.25))))
add('animals','owl','bird night wise learn',head(P((3.2,1.6,1),(8,4,2),(16,4,2),(20.8,1.6,1),(20.8,14,6),(12,23.4,6),(3.2,14,6)),both(D(c(8.2,10.2,3),c(8.2,10.2,1.35))),P((10.7,13,.4),(13.3,13,.4),(12,15.9,.6)),both(L(1.6,(9.6,18.4),(10.4,19.2)))))
add('animals','frog','animal face green cute',head(U(ears(6.6,6.2,4.1),B(12,14.2,10.6,7.2,6.8)),both(c(6.6,6.6,1.6)),arc(12,10.6,6.6,38,142,1.9)))
add('animals','pig','animal face farm cute',head(U(both(P((3,2.4,1.2),(9.6,5,1.4),(4,10.4,1.4))),B(12,13,9.6,8.8,7.8)),face(4.6,11,1.25),D(ell(12,15.6,4.1,2.9),both(c(10.5,15.6,.85)))))
add('animals','koala','animal face australia cute',head(U(ears(4.6,7.4,3.7),B(12,13,7.9,8.4,6.8)),face(3.9,11.4,1.2),ell(12,14.6,1.7,2.7)))
add('animals','chick','bird easter baby cute',U(D(c(12,13.2,9),face(3.9,11,1.3),P((9.7,13.4,.7),(14.3,13.4,.7),(12,17,.9))),L(1.9,(12,4.6),(12,1.9)),L(1.9,(9.4,4.4),(8.2,2.6)),L(1.9,(14.6,4.4),(15.8,2.6)),both(L(2,(9.2,21.8),(8.4,22.6)))))
add('animals','bee','insect honey nature',U(D(ell(12,15,8.9,6),L(1.7,(9,7),(9,23)),L(1.7,(14,7),(14,23)),c(17.8,13.6,1)),rot(ell(8.8,5.2,2.7,4),-22,(8.8,5.2)),rot(ell(14.8,4.9,2.7,4),18,(14.8,4.9)),).difference(D(ell(12,15,10.2,7.3),ell(12,15,8.95,6.05))))
add('animals','butterfly','insect nature spring',U(both(soft(U(path((10.6,11.4),(9.6,5.6,6.4,2.6,3.2,2.6),(.9,2.6,.9,5.6,1.6,8.4),(2.4,11.6,4.4,12.6,6,12.6),(10.6,12.6)),path((10.6,13),(6,13),(3.6,13.6,3,16.4,4,18.8),(5.2,21.6,8.4,21.4,9.6,18.6),(10.2,17.2,10.6,15,10.6,13))),.6,.4)),L(1.9,(12,9),(12,19)),both(L(1.7,(12,7.4),(9.6,3.2)))).difference(both(c(5,7.4,1.3))))
add('animals','ladybug','insect beetle luck nature',U(D(c(12,14,8.6),L(1.5,(12,8),(12,24)),both(c(8.3,13,1.35)),both(c(8.9,17.8,1.15)),c(12,4.6,5.6)),soft(D(c(12,6,4.1),rect(0,9,24,12)),.4),both(L(1.7,(10,3),(8.4,1.6)))))
add('animals','whale','ocean sea animal',U(D(path((1.6,13.2),(1.6,8.4,5.6,7,9.2,7),(14.8,7,15.8,13.2,18,13.2),(19.4,13.2,19.4,10.4,18.2,9.2),(16.8,7.8,17.4,6.4,18.8,6.8),(20.2,7.2,20.6,7.8,20.6,7.8),(21.2,6.8,22.6,6.4,22.9,7.6),(23.2,9.2,22.2,10.4,22.2,12.6),(22.2,18.4,17.6,21.4,11.6,21.4),(5,21.4,1.6,18.4,1.6,13.2)),c(6,13,1.15),arc(7.2,13.4,5,55,125,0.1) if 0 else L(1.6,(3,17),(7.4,17.4))),L(1.9,(8.4,5),(8.4,3.8)),both(arc(6.4,3.8,2,-90,0,1.7),8.4)))
add('animals','octopus','ocean sea tentacles animal',soft(U(D(path((4.4,10),(4.4,4.6,7.8,1.6,12,1.6),(16.2,1.6,19.6,4.6,19.6,10),(19.6,15.6),(4.4,15.6)),face(3,10,1.35)),both(line([(6,14.4),(5.6,18.4),(4.2,20.4),(1.9,20.6)],2.6)),both(line([(10,14.6),(9.9,19.6),(8.4,22)],2.5))),0,.35))
# ---------------- party & seasonal, pebbles
add('party','champagne','toast celebrate new year glasses',U(m(rot(U(P((-2.9,-8.6,.8),(2.9,-8.6,.8),(2.2,2,2),(-2.2,2,2)).difference(L(1.3,(-4,-4.6),(4,-4.6))),L(1.9,(0,1),(0,7.4)),L(2,(-2.2,7.8),(2.2,7.8))),16),6.9,13.6),m(rot(U(P((-2.9,-8.6,.8),(2.9,-8.6,.8),(2.2,2,2),(-2.2,2,2)).difference(L(1.3,(-4,-4.6),(4,-4.6))),L(1.9,(0,1),(0,7.4)),L(2,(-2.2,7.8),(2.2,7.8))),-16),17.1,13.6),L(1.8,(12,1.4),(12,3))))
add('party','firework','new year celebrate explosion',U(*[line([(12+r0*math.cos(math.radians(a)),12+r0*math.sin(math.radians(a))),(12+r1*math.cos(math.radians(a)),12+r1*math.sin(math.radians(a)))],2.2) for a,r0,r1 in[(i*45,4.6 if i%2==0 else 5.4,9.8 if i%2==0 else 8) for i in range(8)]],c(12,12,1.9),*[c(12+10*math.cos(math.radians(a)),12+10*math.sin(math.radians(a)),1.2) for a in(22.5,112.5,202.5,292.5)]))
add('party','christmas-tree','xmas holiday winter',U(D(soft(U(P((12,3.4,1),(17.4,10,1),(6.6,10,1)),P((12,6,1),(19.2,15,1.1),(4.8,15,1.1)),P((12,10,1),(21,20,1.2),(3,20,1.2))),.2,.3),c(10.4,11.4,1),c(14.2,13.8,1),c(9,16.8,1),c(14.6,17.6,1)),L(3,(12,21),(12,22)),m(fit(M['star'],0,0,w=6.4),12,3) ))
add('party','pumpkin','halloween jack o lantern',U(D(U(ell(7,14,5.4,7.6),ell(12,14,5.4,8.2),ell(17,14,5.4,7.6)),both(P((6,13,.5),(8.1,9.8,.6),(10.2,13,.5))),soft(P((5.8,15.4,.5),(8.8,16.6,.5),(10.4,15.9,.4),(12,17,.4),(13.6,15.9,.4),(15.2,16.6,.5),(18.2,15.4,.5),(15.4,19.6,1.6),(8.6,19.6,1.6)),.2)),L(2.4,(12,5),(13,2.2))))
add('party','easter-egg','spring holiday decorated',D(R_('egg',h=21.6),line([(2,10.4),(5.4,8.4),(8.7,10.4),(12,8.4),(15.3,10.4),(18.6,8.4),(22,10.4)],1.8),L(1.8,(2,16.4),(22,16.4)),) )
add('party','balloons','birthday celebrate',U(gap(ell(15.9,7.6,5.2,6.2),ell(8,8.8,5.6,6.7)),line([(8,16.6),(8.6,19),(11.2,22.6)],1.8),line([(16.2,15),(15.4,18.6),(12.8,22.6)],1.8)))
add('shapes','pebble','stone rock kiesel smooth',path((1.8,14),(1.8,8.6,7,4.8,12.8,5),(18.6,5.2,22.4,9,22.2,13.4),(22,18,17.6,19.6,11.6,19.6),(5.4,19.6,1.8,18.4,1.8,14)))
add('shapes','pebbles','stones zen balance stack kiesel',U(path((2,19),(2,16.4,6,15.6,12,15.6),(18,15.6,22,16.6,22,19.2),(22,21.8,18,22.6,12,22.6),(6,22.6,2,21.8,2,19)),path((4.6,11.2),(4.4,8.8,8,8.2,12.6,8.2),(17,8.2,19.6,9.2,19.6,11.4),(19.6,13.6,16.4,14.2,12,14.2),(7.6,14.2,4.8,13.6,4.6,11.2)),path((7.6,4.4),(7.6,2.2,10,1.4,12.4,1.4),(15,1.4,16.8,2.6,16.6,4.4),(16.4,6.2,14.4,6.8,12,6.8),(9.4,6.8,7.6,6.4,7.6,4.4))))
add('shapes','blob','organic shape abstract',path((3,11),(3.4,5,8.6,1.6,13,2.4),(17.4,3.2,17.4,6.4,19.6,8.4),(22.4,11,22.4,15.6,19,18.4),(15.4,21.4,11,20,8.2,21),(4.6,22.2,2.6,17,3,11)))
add('shapes','speech-heart','love message chat like',raw('message-square-heart') if 0 else soft(U(fit(M['heart'],12,10.4,w=21),P((5.4,14,0),(11,18,0),(4.6,21.8,1.2))),.3,.8))
# ---------------- 1.2: calmer, second reference round (own drawings)
DC=c(12,12.6,9.4)
Zz=lambda x,y,a,w:soft(line([(x-a,y-a),(x+a,y-a),(x-a,y+a),(x+a,y+a)],w),.1)
hd=lambda *p:soft(line(list(p),1.9),.2)
add('time','snooze','alarm sleep later zzz clock',gap(D(c(10.6,13.4,9),hd((10.6,8.6),(10.6,13.6),(13.6,15.2))),Zz(18.6,5.2,2.6,2.2)))
al=U(D(c(12,13.2,8.9)),both(L(2.3,(2.5,6.4),(5.9,3.1))))
for n,t,g in(('exclamation-point','missed warning',sc(g_excl(),1.1)),('zap','quick fast',bolt_(9.6)),('heart','favorite',g_heart(8.6)),('moon','bedtime sleep',fit(raw('moon'),0,0,h=7.8))):add('time','alarm-clock-'+n,'wake '+t,D(al,m(g,12,13)))
tm=U(c(12,14,8.6),L(2.4,(9.8,2.3),(14.2,2.3)),both(L(2.3,(19.2,5.2),(20.6,6.6))))
for n,t,g in(('zap','quick fast sprint',bolt_(9.6)),('pause','hold wait',both(L(2.1,(-1.9,-2.4),(-1.9,2.4)),0)),('play','start run',g_play(.95)),('check','done finished',g_check(2.3))):add('time','timer-'+n,'stopwatch '+t,D(tm,m(g,12,14)))
GL_=D(raw('hourglass'),L(.1,(0,0),(.1,0)))
def hour(t,b):
    sh=soft(U(P((5.2,2.6,0),(18.8,2.6,0),(18.8,6.4,3),(13.6,12,1.6),(18.8,17.6,3),(18.8,21.4,0),(5.2,21.4,0),(5.2,17.6,3),(10.4,12,1.6),(5.2,6.4,3)),L(2.4,(4.4,2.4),(19.6,2.4)),L(2.4,(4.4,21.6),(19.6,21.6))),.2,.5)
    return D(sh,*([P((7.9,4.9,.8),(16.1,4.9,.8),(15.5,6.7,1),(12,10.2,1),(8.5,6.7,1))] if t else []),*([P((7.9,19.1,.8),(16.1,19.1,.8),(15.5,17.3,1),(12,13.8,1),(8.5,17.3,1))] if b else []))
add('time','hourglass-start','wait time begin sand',hour(0,1));add('time','hourglass-end','wait time over sand',hour(1,0))
add('shapes','hearts','love couple likes',gap(fit(M['heart'],15.8,14.8,w=13.4),fit(M['heart'],8.9,9.2,w=15.6),1.3))
def burst(n,R,r,d=1.3):return m(P(*[((R if i%2==0 else r)*math.sin(math.pi*i/n),-(R if i%2==0 else r)*math.cos(math.pi*i/n),d) for i in range(2*n)]),12,12)
BU=burst(10,11.2,8.5)
add('shapes','starburst','new sale sticker seal',BU)
for n,t,g in(('percent','sale discount offer',U(L(2,(-2.9,2.9),(2.9,-2.9)),c(-2.8,-2.5,1.45),c(2.8,2.5,1.45))),('check','verified approved',g_check(2.5)),('star','award best',g_star(8.6)),('heart','love favorite',g_heart(8.4)),('exclamation-point','attention news',sc(g_excl(),1.1))):add('shapes','starburst-'+n,'seal sticker '+t,D(BU,m(g,12,12)))
# calendar with a heavy header band: content stands free in the window
CB=D(B(12,12,10.4,10.4,6.2),B(12,13.8,8,6.3,4.2));dy=13.8
dig=lambda *p:line(list(p),2)
three=lambda x:U(line([(x-1.6,11.2),(x+1.3,11.2),(x-.1,13.2)],1.8),line([(x-.3+1.75*math.cos(math.radians(a)),14.8+1.65*math.sin(math.radians(a))) for a in range(-75,150,8)],1.8))
for n,t,g in(('','empty month',U()),('-date','number day 31',U(three(9.6),L(1.9,(13.4,11.9),(14.8,11),(14.8,16.5)))),('-week','row days',U(*[c(x,dy,1.25) for x in(8,12,16)])),('-month','grid days',U(*[c(x,y,1.15) for x in(8.2,12,15.8) for y in(12.1,15.6)])),('-check','done',m(g_check(2.3),12,dy)),('-x','cancel',m(g_x(3.3,2.2),12,dy)),('-plus','add event',m(g_plus(3.4,2.2),12,dy)),('-minus','remove event',m(g_minus(3.4,2.2),12,dy)),('-star','special event',m(g_star(7.6),12,dy)),('-heart','date love',m(g_heart(7.2),12,dy)),('-clock','time appointment',D(c(12,dy,3.9),hd((12,11.8),(12,13.9),(13.4,14.8)))),('-zap','quick event',m(bolt_(7.8),12,dy)),('-moon','night holiday',fit(raw('moon'),12,dy,h=7)),('-pen','edit event',m(g_pen(7.6),12,dy)),('-user','meeting person',m(sc(g_user(1),.95),12,dy-.9)),('-list','agenda tasks',U(L(1.9,(8.4,12),(15.6,12)),L(1.9,(8.4,15.7),(12.8,15.7))))):
    add('calendar','calendar-band'+n,'schedule '+t,U(CB,g))
_ck=lambda y:soft(line([(6.3,y),(7.5,y+1.2),(9.7,y-1.1)],1.8),0,.2)
add('calendar','calendar-tasks','checklist todo agenda',D(soft(U(B(12,13.2,10,9.2,5),both(L(2.4,(7.6,2.9),(7.6,5)))),0,.3),_ck(10.6),_ck(16.2),L(1.9,(13.2,10.7),(17.6,10.7)),L(1.9,(13.2,16.3),(17.6,16.3))))
def trh(g=None):
    return U(D(P((4.4,7.6,.6),(19.6,7.6,.6),(18.8,22.6,4.2),(5.2,22.6,4.2)),*([L(2,(9.7,12),(9.7,17.4)),L(2,(14.3,12),(14.3,17.4))] if g is None else [m(g,12,14.8)])),L(2.3,(3.2,7),(20.8,7)),arc(12,6.6,3.6,180,360,2.2))
add('ui','trash-handle','delete bin remove',trh());add('ui','trash-handle-x','delete bin remove',trh(g_x(3.4,2.1)))
ps=P((3.4,1.6,4.2),(20.6,1.6,4.2),(20.6,16.4,2.6),(12,23.2,2.6),(3.4,16.4,2.6))
add('travel','pin-square','marker label location',ps)
for n,t,g in(('plus','add',g_plus(3.9,2.1)),('minus','remove',g_minus(3.9,2.1)),('check','done visited',g_check(2.3)),('x','delete',g_x(3.8,2.1)),('star','favorite',g_star(8.6))):add('travel','pin-square-'+n,'marker location '+t,D(ps,m(g,12,10.2)))
add('school','book-spine','notebook cover read',D(raw('book'),L(1.5,(8.3,0),(8.3,15.4))))
wb=rot(D(B(12,12,10.4,10.4,6.2),B(13.9,12,6.1,8,4.2)),0,(12,12))
add('ui','window-band-arrow-out','open external link share',U(wb,m(rot(soft(U(L(2,(-3,0),(2.6,0)),L(2,(.3,-2.6),(2.9,0),(.3,2.6))),0,.25),-45),13.7,12.2)))
# same band idea for panels
for n,a,t in(('left',0,'sidebar'),('right',180,'sidebar'),('bottom',-90,'footer dock')):
    add('ui','window-band-'+n,'panel layout '+t,rot(D(B(12,12,10.4,10.4,6.2),B(13.9,12,6.1,8,4.2)),a,(12,12)))
def ring(g):
    return D(U(m(sc(O['bell'],.9,(12,12)),0,.4),both(soft(arc(12,12.6,11.4,207,232,2.2),0))),m(g,12,10.8) if not g.is_empty else g)
for n,t,g in(('check','done',g_check(2.2)),('plus','add',g_plus(3.3,2.1)),('x','mute stop',g_x(3.2,2.1)),('exclamation-point','urgent',sc(g_excl(),.82)),('zap','instant',bolt_(7.6))):add('time','bell-ring-'+n,'notification alarm '+t,ring(g))
HAND=len(N)
# ---------------- missing badge variants, built like the rest of the set
GL={'plus':g_plus(3.8,2.45),'minus':g_minus(3.8,2.5),'check':g_check(2.5),'x':g_x(3.8,2.45),'star':g_star(9.4),'heart':g_heart(9),'lock':g_lock(1.1),'clock':g_clock(4.7,1.75),'cog':g_gear(4.6,8,1.5),'search':g_search(1.12),'pen':g_pen(9),
 'arrow-up':g_arrow(0,1.15),'arrow-down':g_arrow(180,1.15),'arrow-right':g_arrow(90,1.15),'sparkles':g_spark(5),'user':g_user(1.12),'exclamation-point':sc(g_excl(),1.05),'question-mark':sc(g_quest(2.1),1.05),'zap':bolt_(9.4),'sync':g_sync(3.6,2.15),'shield':g_shield(1.15),'key':g_key(1.08),'bell':U(m(fit(max(parts(raw('bell')),key=lambda q:q.area),0,0,h=7.6),0,-1.1),L(1.9,(-.8,4.6),(.8,4.6))),'play':g_play(1.05),'dot':c(0,0,3.4),'pin':fit(raw('map-pin'),0,0,h=10)}
TG={'plus':'add new','minus':'remove','check':'done ok','x':'delete cancel','star':'favorite','heart':'like love','lock':'secure private','clock':'time recent','cog':'settings','search':'find','pen':'edit','arrow-up':'upload','arrow-down':'download','arrow-right':'move next','sparkles':'ai magic','user':'person account','exclamation-point':'warning alert','question-mark':'help','zap':'fast power','sync':'refresh','shield':'security safe','key':'access','bell':'reminder notify','play':'start','dot':'unread new','pin':'location','off':'disabled'}
MX='''folder:star sparkles exclamation-point question-mark shield play bell zap
image:check x heart star lock search pen clock cog user
calendar:star lock user pen exclamation-point question-mark bell zap pin sparkles
mail:lock star heart sparkles user sync shield arrow-right
message-square:clock star user bell sparkles cog pen question-mark zap search
message-circle:lock clock star user bell sparkles cog pen zap dot
bell:x clock heart star cog user lock pen sync exclamation-point
bookmark:star heart clock pen lock sparkles
heart:check lock clock star search sparkles exclamation-point
star:heart clock lock sparkles user
map-pin:star heart lock clock user exclamation-point question-mark sparkles cog
cloud:lock plus minus x search user key pen question-mark heart
house:check x lock search star user clock shield exclamation-point zap pen
shield:sparkles star clock key heart search sync zap
clock:star heart lock sync user bell pen question-mark
book:star clock cog pen play question-mark sparkles pin
camera:check x plus minus cog lock star sparkles sync zap
video:check x plus minus cog lock star sparkles user clock
lock:check x plus minus clock cog user key sync off
smartphone:check x plus minus cog lock search sync sparkles user bell heart star off play exclamation-point
tablet:check x plus cog lock sync sparkles pen off
laptop:cog lock search sync sparkles user plus heart exclamation-point
monitor:lock search sync sparkles user plus heart exclamation-point clock
database:lock key user sync star clock exclamation-point
server:lock check x key sync sparkles exclamation-point clock minus
credit-card:lock off search clock heart sync star exclamation-point
shopping-bag:plus minus check x heart star search clock lock off
shopping-cart:check x heart clock search arrow-right off
tag:check minus heart star search pen sparkles lock off
package:heart star clock lock cog shield exclamation-point
mic:plus check x cog lock sparkles
globe:search star heart cog shield user zap sync sparkles
printer:cog off sync exclamation-point clock plus
clipboard:search heart user star lock cog sparkles exclamation-point question-mark
notepad:plus check x pen star heart lock clock search sparkles
notebook:plus check x star heart lock clock search sparkles
sticky-note:star heart lock clock pen sparkles pin search
wifi:check x plus exclamation-point question-mark search
eye:check plus x cog lock search sparkles
trash:x plus clock check exclamation-point
music:plus check x heart star search sparkles off
headphones:plus check x
gamepad-2:plus check x cog off heart star zap
trophy:star plus check heart
gift:plus check heart star x
graduation-cap:plus check star clock search
key-round:plus check x cog off
phone:check plus heart clock star lock cog user
pen:check plus x cog lock sparkles star
palette:plus check star sparkles heart cog
keyboard:cog plus check x
mouse:plus cog check x
briefcase:check x star user clock search cog
wallet:plus minus check x lock heart star
ticket:star heart user clock lock
bot:sparkles heart zap cog lock search
car:plus check x heart cog lock star zap-2
bus:clock check x star
bike:plus check
plane:check x clock star heart
terminal:sparkles plus check
layers:check x lock star sparkles cog
puzzle:plus check x cog star sparkles
battery:check x heart off
newspaper:plus star check clock
settings:check x lock sparkles user
download:check x cog
fingerprint-pattern:check x lock
paw-print:plus heart
coffee:clock heart plus
utensils:clock plus heart
pill:check plus clock
dumbbell:plus check clock
lightbulb:plus check star sparkles
rocket:plus star
flag:check plus x star
umbrella:check plus
tv:check plus x cog heart star'''
skipped=[];RX={}
small={'heart','star','clock','lock','bookmark','mouse','pill','user'}
for row in MX.split('\n'):
    b,ss=row.split(':')
    for s in ss.split():
        n=f'{b}-{s}'
        if n in ALL or n in O or n in N or n=='car-zap-2' or (b not in ALL and b not in O):skipped.append(n);continue
        base={'smartphone':center(D(PH,L(2,(10.9,4.4),(13.1,4.4)))),'tablet':B(12,12,8.9,10.8,4),'house':center(H),'package':simple.align.PK,'wallet':over.OV['wallet-plain']}.get(b) or center(raw(b))
        if b=='tag' and s=='off':
            sl=L(2.5,(20.9,3.1),(3.1,20.9));g=U(soft(D(base,sl.buffer(1.4)),.4,0),sl)
        elif s=='off':g=off(base)
        elif b=='headphones':g=U(base,m(sc(GL[s],.8),12,12.4))
        elif b=='battery':
            g=U(over.BT,m({'check':sc(g_check(2.3),.95),'x':g_x(3,2.1),'heart':g_heart(6.2)}[s],over.hx,over.hy))
        else:
            top=b in('message-circle','lightbulb','car','bus')
            x0,y0,x1,y1=base.bounds;k=min(1.1,19.2/max(x1-x0,y1-y0));base=sc(base,k,(12,12));x0,y0,x1,y1=base.bounds
            dy=(22.8-y1) if top else (1.2-y0 if y1-y0>15 else 11-(y0+y1)/2)
            base=m(base,1.2-x0,dy);bb_=base.bounds
            x=min(18.2,bb_[2]-1.6) if b!='wifi' else 18;y=max(5.4,bb_[1]+1.2) if top else min(18.2,bb_[3]-1.4)
            gl=m(GL[s],x,y);cut=[]
            for p in parts(base):
                for q in parts(soft(D(p,halo(gl,1.35)),.4,0)):
                    if q.area>.97*p.area or q.area>max(2.2,min(7,.45*p.area)):cut.append(q)
            g=U(*cut,gl)
        if s!='off' and b not in('headphones','battery'):RX[n]=(b,base,gl,None if b in('smartphone','tablet','house','package','wallet') else k)
        cat=next((i for i in [b]),b);N[n]=('variants:'+b,(b.replace('-',' ')+' '+TG[s]).split(),center(g))
# not filled versions that need more air than the filled ones
def _rings():
    from outline import outline
    e=outline(ring(Polygon()))
    for n,g in(('check',g_check(2)),('plus',g_plus(3,1.9)),('x',g_x(3,1.9)),('exclamation-point',sc(g_excl(),.75)),('zap',bolt_(6.4))):build.OUTLINE['bell-ring-'+n]=U(e,m(sc(g,.88),12,11.2))
import build
_rings()
from touch import inv
for n in('multiple-choice','ui-search-bar','owl','pumpkin','outlet','butterfly','ufo','strawberry','robot-happy','lockers','ladybug'):build.OUTLINE[n]=inv(N[n][2] if n in N else build.raw(n))
import polish
polish.late(N)

if __name__=='__main__':
    print(HAND,len(N)-HAND,'skipped',skipped);import sheet,shutil
    print('clash',[n for n in N if n in ALL or n in O])
    shutil.rmtree('n',ignore_errors=True);os.makedirs('n')
    for n,(a,t,g) in N.items():open(f'n/{n}.svg','w').write(svg(g))
    K_=list(N)
    sheet.sheet([f'n/{n}.svg' for n in K_[:90]],'n1.png',15,110);sheet.sheet([f'n/{n}.svg' for n in K_[90:HAND]],'n2.png',15,110)
    r=K_[HAND:];sheet.sheet([f'n/{n}.svg' for n in r[:240]],'n3.png',20,72);sheet.sheet([f'n/{n}.svg' for n in r[240:]],'n4.png',20,72)
