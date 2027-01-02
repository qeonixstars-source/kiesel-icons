import json,os,re,io,sys,shutil,glob,subprocess,multiprocessing as mp
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cairosvg,numpy as np
from PIL import Image,ImageDraw,ImageFont
from build import *
import over,new,outline,touch,io,json,os,re
R=os.path.abspath('..');PNG=f'{R}/png';TODO=json.load(open('todo.json'))
m=json.load(open('../manifest.json'))
MAST=set(MM)
NAMES=sorted(set(TODO)|set(O)|{'file-plus'}|set(new.N))
def geo(n):
    if n in new.N:return new.N[n][2]
    return center(raw(n)) if (n in TODO or n=='file-plus') else O[n]
def one(n):
    a=export(n,geo(n),'svg','android','kiesel_');b=export(n,outline.variant(n,new),'outline','android-outline','kiesel_outline_')
    return n,a[1],a[2]+['outline '+e for e in b[2]],b[1]
def export(n,g,DS,DA,PRE):
    if n not in MAST:g=touch.tidy(g,'spark' in n or 'star' in n or n in('astroid','planet','prompt','ai-brain','ai-chat'))
    t=svg(g);e=[];open(f'{R}/{DS}/{n}.svg','w').write(t)
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=t.encode(),output_width=768,output_height=768))).split()[3];b=np.array(im)>127
    ys,xs=np.where(b);k=32
    if min(xs.min(),ys.min())/k<.95 or (max(xs.max(),ys.max())+1)/k>23.05:e.append('live')
    a=Image.new('1',(768,768));d=ImageDraw.Draw(a)
    for p in sorted(parts(g),key=lambda q:-q.convex_hull.area):
        d.polygon([(x*k,y*k) for x,y in p.exterior.coords],fill=1)
        for h in p.interiors:d.polygon([(x*k,y*k) for x,y in h.coords],fill=0)
    import scipy.ndimage as nd
    df=nd.binary_erosion(np.array(a)^b,iterations=2).sum()
    if df:e.append(f'curve {df}')
    if re.search(r'stroke|opacity|nan|#',t):e.append('structure')
    d_=re.search(r' d="([^"]+)"',t)[1]
    open(f'{R}/{DA}/{PRE}{n.replace("-","_")}.xml','w').write(f'<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">\n    <path android:fillColor="#FF000000" android:fillType="evenOdd" android:pathData="{d_}"/>\n</vector>\n')
    for s in(24,48,96):
        A=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=t.encode(),output_width=s,output_height=s))).split()[3]
        for col,v in(('white',255),('black',0)):Image.merge('LA',(Image.new('L',(s,s),v),A)).save(f'{PNG}/{"" if DS=="svg" else "outline-"}{col}/{s}/{n}.png',optimize=True)
    return n,t,e
if __name__=='__main__':
    for d in('svg','android','outline','android-outline','lists','png'):shutil.rmtree(f'{R}/{d}',ignore_errors=True);os.makedirs(f'{R}/{d}')
    for col in('white','black','outline-white','outline-black'):
        for s in(24,48,96):os.makedirs(f'{PNG}/{col}/{s}')
    with mp.Pool() as p:res=p.map(one,NAMES,chunksize=16)
    print(len(res),[ (n,e) for n,t,e,_ in res if e])
    seen={};
    for n,t,e,_ in res:seen.setdefault(t,[]).append(n)
    print('dups',[v for v in seen.values() if len(v)>1]);print('bytes',sum(len(t) for _,t,_,_ in res),max((len(t),n) for n,t,_,_ in res))
    print('missing',{i['name'] for i in m['icons']}-set(NAMES),'extras',sorted(set(NAMES)-{i['name'] for i in m['icons']}))
    for i in m['icons']:i['status']='reviewed'
    m['extras']=sorted(set(NAMES)-{i['name'] for i in m['icons']}-set(new.N));m['version']='1.6.1'
    m['expansion']=[{'name':n,'category':a.split(':')[0],'tags':t} for n,(a,t,_) in new.N.items()];json.dump(m,open(f'{R}/manifest.json','w'),indent=1)
    f=ImageFont.load_default(size=11);F=ImageFont.load_default(size=26);cat={}
    for i in m['icons']:
        for c_ in i['categories'] or ['other']:cat.setdefault(c_,[]).append(i['name'])
    cat['extras']=m['extras']
    for x in m['expansion']:cat.setdefault('new-'+x['category'],[]).append(x['name'])
    pages=[]
    def page(ns,title):
        r=-(-len(ns)//10);W=Image.new('RGB',(10*150+40,r*130+90),'#141414');d=ImageDraw.Draw(W);d.text((24,24),title,fill='white',font=F)
        for i,n in enumerate(ns):
            x=20+i%10*150;y=84+i//10*130;im=Image.open(f'{PNG}/white/96/{n}.png').convert('RGBA').resize((76,76),3);W.paste(im,(x+37,y),im)
            q=n if d.textlength(n,font=f)<144 else n[:22]+'…';d.text((x+75-d.textlength(q,font=f)/2,y+86),q,fill='#9a9a9a',font=f)
        return W
    for c_ in sorted(cat):
        ns=sorted(cat[c_]);k=-(-len(ns)//100)
        for j in range(k):
            P=page(ns[j*100:j*100+100],f'{c_}  {j+1}/{k}');P=P.convert('L').quantize(24);P.save(f'{R}/lists/{c_}-{j+1}.png',optimize=True);pages.append(P)
    pages=[q.convert('L') for q in pages]
    pages[0].save(f'{R}/lists/all-lists.pdf',save_all=True,append_images=pages[1:],resolution=110)
    for src,out in(('white','overview'),('outline-white','overview-outline')):
        C=48;W=Image.new('RGB',(C*56+40,-(-len(NAMES)//C)*56+40),'#141414')
        for i,n in enumerate(NAMES):
            im=Image.open(f'{PNG}/{src}/48/{n}.png').convert('RGBA').resize((38,38),3);W.paste(im,(29+i%C*56,29+i//C*56),im)
        W.save(f'{R}/lists/{out}.png',optimize=True)
    print(W.size,len(pages))
    import table;table.main()
    import browse;browse.main()
