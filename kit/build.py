from engine import *
import json,sys,hashlib
import engine
ALL={f[:-4] for f in os.listdir(LU) if f.endswith('.svg')}
OV={}            # hand drawn overrides: name -> geometry
RAWOV={}
STROKE=re.compile(r'^(letter-|letters$|case-|heading-|a-|hash$|at-sign|infinity|command|hd$|.*-(0-1|1-0|a-z|z-a)$|.*(ruble|rupee|dram|taka|manat|lari|tenge|naira|peso|dirham|yen|lira|riyal)$|currency|dollar|euro|bitcoin|pound|audio-waveform|binary|numbers|superscript|subscript|spell|whole-word|ligature|omega|sigma|phi$|pi$|lambda|variable|regex|type$|link|ampersand|clef|repeat|refresh|rotate|iteration|zodiac|venus|mars|non-binary|transgender|biohazard|antenna|loader|spline|tangent|equal|decimals|swords?$|unlink|lasso$|worm|waves|wind|tornado|bluetooth|recycle|webhook|shuffle|omega|percent$|underline|strikethrough|italic|bold|pilcrow|section|route$|cable$|tally|undo|redo|text-|list-|square-dashed|box-dashed|fingerprint|origami$|chart-(line|spline|bell)|axis|scale-3d|move-3d|rotate-3d|activity|line-|creative|remove-f|glasses$)')
FILLOK=set('swords sword bluetooth-connected list-video list-music'.split())
LET=re.compile(r'letter|dollar|^ad$|book-a$|captions|type|case-|copyleft|closed-caption|percent-|languages|numbers|hd$|parking|radical|square-pi$|square-sigma|square-function|euro|pilcrow|id-|code')
WIN={'calendar','image'}
BODY={};PLAIN={}
NOF=re.compile(r'^(mars|maximize|minimize|square|circle|chart|panels?|arrows?|audio|chevrons|carets|check|cable|gallery|git|grid|grip|layout|lines?|link|list|locate|margin|move|pilcrow|repeat|replace|reply|route|search|screen|text|trending|timer|tickets|tv|usb|utensils|bot-message|picture|person|playing|fish|football|guitar|hammer|flag|face|id-card|bone|brush|warehouse|hard-drive|align|badge|hand|ear|corner|table|tent|tree|phone|sun|wind|bus|lamp|layers?|volume|mouse|train|copy|columns|rows|scale|baseline|chess|ruler|redo|undo|refresh|rotate|equal|share|send|signpost|dice|ellipsis|graph|spell|gap|bean|scan|heading|user-|star-half|moon|cloud-(sun|moon)|notebook|notepad|kanban|key|laptop|receipt|power|map-pinned|bluetooth|shopping-(bag|basket)|wifi-(high|low|zero|off)|trash|package-(2|open)|house-crack|book-(open|copy|dashed)|heart-(crack|handshake|pulse)|message-(circle|square)-dashed|flask|pen-|pencil|calendar-(fold)|earth|users-(col|round-col)|thermometer|toothbrush|virus|broom|mop|keyboard|closed|calendars|shapes|decimals|door-open|star$)')
FAMOK={'map-minus','map-plus','wifi-cog'}
SKIP=set('ear car cup door map lock app house-crack id heart- book- git hop ice hat tool ship life test table cake eye tent fire can bow drum flower fan air phone hard hot hockey sun switch robot paint paper park plant pc printer-3d radio safe satellite spray square station sticker toy tower traffic truck video vote wallet weight card train trailer egg gamepad pin plug mic milk milestone brain bug box bed battery blend credit crop'.split())
SKIP-={'printer-3d'}
CORNER=set('bell mail star heart map-pin tag shopping-cart bookmark'.split())
def base_of(n):
    if NOF.match(n):return None
    p=n.split('-')
    for i in range(1,len(p)):
        b='-'.join(p[:i])
        if b in ALL and b not in SKIP:return b
    return None
def bb(ls): 
    b=U(*ls).bounds;return (b[0]+b[2])/2,(b[1]+b[3])/2
def silhouette(g): return U(*[Polygon(p.exterior) for p in parts(g)])
SIL={}
@functools.lru_cache(None)
def raw(n):
    """shape in Lucide coordinates"""
    if n in O or n in OV:
        g=OV.get(n,O.get(n));x,y=bb(lines(n)) if n in ALL else (12,12);return cen(g,x,y)
    r=special(n)
    if r is not None:return r
    if n.endswith('-off') and n[:-4] in ALL:return off(center(raw(n[:-4])))
    b=base_of(n)
    if b:
        r=fam(n,b)
        if r is not None:return r
    return auto(n)
def auto(n,ls=None,**k):
    ls=ls or lines(n);st=bool(STROKE.match(n)) and n not in FILLOK
    if n in WHEEL:k['wheels']=True
    if n in('sofa','armchair','spade','store','scan-box','car','salad'):k['join']=False
    if MODE['on'] and (st or n in HEAVY or n.startswith('person')):return stroke(ls,2.05)
    k.setdefault('small',0 if LET.search(n) else 9.6);k.setdefault('fill',not st);k.setdefault('cw',2.05)
    g=solidify(ls,**k)
    if n.startswith('person'):return U(stroke([l for l in ls if not closed(l)],2.7),*[Polygon(l.coords).buffer(1.05,quad_segs=Q) for l in ls if closed(l)]) if n not in('person-cycling','person-ellipse') else g
    if st or n in HEAVY or not list(polygonize(shapely.set_precision(U(*joined(ls)),.001))):g=heavy(ls)
    return g
def badge_glyph(n,b,d):
    suf=n[len(b)+1:];x0,y0,x1,y1=U(*d).bounds;cx,cy=(x0+x1)/2,(y0+y1)/2
    S={'cog':g_gear(4.5,8,1.5),'cog-corner':g_gear(4.5,8,1.5),'search':g_search(1.12),'search-corner':g_search(1.12),'pen':g_pen(8.8),'lock':g_lock(1.05),'locked':g_lock(1.05),'sync':g_sync(3.6,2.1),'backup':g_ccw(3.4,2.2),
       'check':g_check(2.5),'plus':g_plus(3.7,2.45),'x':g_x(3.8,2.45),'minus':g_minus(3.7,2.5),'plus-corner':g_plus(3.7,2.45),'check-corner':g_check(2.5),'x-corner':g_x(3.8,2.45),'minus-corner':g_minus(3.7,2.5),
       'exclamation-point':g_excl(),'question-mark':g_quest(2.2),'clock':g_clock(4.6,1.75),'dot':c(0,0,3.3),'heart':g_heart(8.4),'key':g_key(1.05),'arrow-down':g_arrow(180,1.1),'arrow-up':g_arrow(0,1.1),'arrow-left':g_arrow(-90,1.1),'arrow-right':g_arrow(90,1.1),'down':g_arrow(180,1.1),'up':g_arrow(0,1.1),'zap':sc(cen(MM['zap'],0,0),.5),'download':g_arrow(180,1.1),'upload':g_arrow(0,1.1)}
    if suf in S:return mv(S[suf],cx,cy)
    return solidify(d,small=0 if LET.search(n) else 9.6)
def fam(n,b):
    lb,ln=lines(b),lines(n);L=U(*lb);cov=L.intersection(U(*ln).buffer(.35)).length/L.length
    if cov<.3:return None
    F=U(*polygonize(shapely.set_precision(U(*joined(lb)),.001)))
    outer=L.intersection(silhouette(F).boundary.buffer(.4)) if not F.is_empty else L
    miss=outer.difference(U(*ln).buffer(.35)).length
    own=b in O or b in OV
    if miss<=2.0 and not own:return auto(n)
    d=details(n,b)
    if not d:return None
    B=raw(b) if not MODE['on'] else LINEBASE(b)
    if miss>2.0:
        if b in PLAIN:B=cen(HOLLOW(PLAIN[b]) if MODE['on'] else PLAIN[b],*bb(lb))
        if MODE['on']:
            MODE['on']=False;g=badge_glyph(n,b,d);MODE['on']=True;return U(bite(B,g,1.35,.3),g)
        g=badge_glyph(n,b,d);return U(bite(B,g,1.35),g)
    if b in BODY:
        g=badge_glyph(n,b,d);x,y=BODY[b];bw=g.bounds;s=min(1,11/(bw[2]-bw[0]),(10.2 if b=='book' else 11)/(bw[3]-bw[1]))
        if MODE['on']:return U(B,cen(sc(g,s*.84),x+.3,y+.1))
        return soft(B.difference(cen(sc(g,s),x,y)),.25,0)
    if b in WIN:
        g=solidify(d,small=9.6);x0,y0,x1,y1=g.bounds;hole=max((Polygon(h) for p in parts(B) for h in p.interiors),key=lambda q:q.area);hx0,hy0,hx1,hy1=hole.bounds
        if 'day' in n or 'range' in n:g=U(*[mv(sc(p,1.0,(p.centroid.x,p.centroid.y)),(p.centroid.x-12)*-.24,(p.centroid.y-16)*-.2) for p in parts(g)]);return U(B,mv(g,(hx0+hx1)/2-12,(hy0+hy1)/2-16))
        s=min(1,(hx1-hx0-2.6)/(x1-x0),(hy1-hy0-2.4)/(y1-y0));return U(B,cen(sc(g,s),(hx0+hx1)/2,(hy0+hy1)/2))
    keep=[q for l in ln for q in ([l] if l.length<.3 else merged(parts(l.difference(outer.buffer(.33))))) if q.length>.6 or l.length<.3]
    S=SIL.get(b);S=silhouette(B) if S is None else cen(S,*[(B.bounds[i]+B.bounds[i+2])/2 for i in(0,1)])
    return solidify(keep,body=S,cw=2.2,small=0 if LET.search(n) else 9.6)
def heavy(ls,w=None):
    """thickest bar weight that keeps every gap open"""
    top=lambda g:(len(parts(g)),sum(len(p.interiors) for p in parts(g)));G=U(*ls);t=top(G.buffer(1.0))
    for w in(3.3,3.0,2.7,2.45,2.3):
        if top(G.buffer(w/2+.62))==t:return stroke(ls,w)
    return stroke(ls,2.2)
def closers(n):
    """open outline + mark sitting in the opening -> solid body, mark gets a halo"""
    ls=lines(n);body=[];extra=[];rest=[]
    for l in ls:
        if not closed(l) and l.length>17 and math.dist(l.coords[0],l.coords[-1])<.62*l.length:
            k=closeup(l);body.append(k);extra.append(LineString([l.coords[-1],*k.coords[len(l.coords):]]))
        else:rest.append(l)
    if not body:return None
    E=U(*extra);P=U(*[Polygon(b.coords).buffer(0) for b in body]);mark=[];inn=[]
    comp=parts(U(*[l.buffer(1.05) for l in rest])) if rest else []
    for q in comp:
        m=[l for l in rest if q.contains(l.centroid) or q.distance(l)<.01]
        (mark if (q.distance(E)<2.0 or not P.buffer(.5).contains(q.buffer(-1.0))) and P.distance(q)<1.2 and not any(l.distance(b)<.2 for l in m for b in body) else inn).extend(m)
    g=solidify(body+inn)
    if mark:
        k=solidify(mark);g=U(bite(g,k,1.35),k)
    return g
CL=set()
LINEBASE=HOLLOW=None   # set by outline.py
OUTLINE={}        # hand drawn not filled variants
WHEEL=set('ambulance baggage-claim bus car caravan car-plug car-zap forklift luggage trailer truck truck-electric van tractor moped'.split())
HEAVY=set('dog drum helicopter hop fish shrimp ferris-wheel drafting-compass balcony anchor land-plot hiking-stick bridge chart-radar atom candy backpack blinds chart-network dna medal luggage signpost-big telescope tower-control vector-polygon vector-square waypoints tent-tree train-track person-arms-spread ship-wheel satellite scissors-line-dashed ribbon package-open microscope lighthouse radio-tower brain broccoli cigarette croissant cupcake baggage-claim binoculars chess-queen citrus drill fence flower-2 hockey-stick solar-panel spray-can tic-tac-toe watch trophy tractor salad rose graph-star- link- tally-5 cable-car'.split())
def special(n):
    if n in CL:return closers(n)
    return None
