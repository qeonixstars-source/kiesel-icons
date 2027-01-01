"""Writes icons.html: one offline file with a searchable, scrollable table of every icon and its ID."""
import json,os,re
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
def main():
    m=json.load(open(f'{R}/manifest.json'));info={}
    for i in m['icons']:info[i['name']]=(i.get('categories') or ['other'],i.get('tags') or [])
    for i in m['expansion']:info[i['name']]=([i['category']],i.get('tags') or [])
    rows=[]
    for f in sorted(os.listdir(f'{R}/svg')):
        n=f[:-4];c,t=info.get(n,(['extras'],[]));d=re.search(r' d="([^"]+)"',open(f'{R}/svg/{f}').read())[1];o=re.search(r' d="([^"]+)"',open(f'{R}/outline/{f}').read())[1];rows.append([n,d,c,' '.join(t),o])
    cats=sorted({c for r in rows for c in r[2]})
    html=T.replace('@@DATA@@',json.dumps(rows,separators=(',',':')).replace('</','<\\/')).replace('@@CATS@@',''.join(f'<option value="{c}">{c}</option>' for c in cats)).replace('@@N@@',str(len(rows))).replace('@@V@@',m['version'])
    open(f'{R}/icons.html','w').write(html);print('icons.html',len(rows),'icons',round(len(html)/1e6,1),'MB')
T='''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Kiesel Icons: Tabelle</title>
<style>
:root{--bg:#141414;--fg:#fff;--dim:#a0a0a0;--line:#2a2a2a;--box:#212121;--row:72px;color-scheme:dark}
:root.light{--bg:#fafafa;--fg:#161616;--dim:#666;--line:#e2e2e2;--box:#ececec;color-scheme:light}
*{box-sizing:border-box}html,body{height:100%;margin:0}
body{display:flex;flex-direction:column;background:var(--bg);color:var(--fg);font:16px/1.35 system-ui,sans-serif}
header{padding:calc(12px + env(safe-area-inset-top)) 16px 12px;display:grid;gap:10px;border-bottom:1px solid var(--line)}
.top{display:flex;align-items:center;gap:12px}h1{font-size:19px;margin:0;flex:1}
#count{color:var(--dim);font-size:14px;font-variant-numeric:tabular-nums}
input,select,button{font:inherit;color:inherit;background:var(--box);border:0;border-radius:14px;height:44px;padding:0 14px;min-width:0}
input{width:100%}.opts{display:grid;grid-template-columns:1fr 1fr;gap:10px}#cat{grid-column:1/-1}
#theme{width:44px;padding:0;display:grid;place-items:center}
:focus-visible{outline:2px solid var(--fg);outline-offset:2px}
.row{display:grid;grid-template-columns:52px 56px minmax(0,1fr);align-items:center;gap:8px;padding:0 16px}
.head{height:36px;font-size:13px;color:var(--dim);border-bottom:1px solid var(--line);flex:none}
#scroll{flex:1;overflow-y:auto;position:relative;-webkit-overflow-scrolling:touch}
#space{position:relative}
#space .row{position:absolute;left:0;right:0;height:var(--row);border:0;border-bottom:1px solid var(--line);border-radius:0;background:none;text-align:left;cursor:pointer;width:100%}
#space .row:hover,#space .row:active{background:var(--box)}#space .row:focus-visible{outline-offset:-3px}
.no{color:var(--dim);font-size:13px;font-variant-numeric:tabular-nums}
.row svg{width:38px;height:38px;fill:currentColor;display:block}
.id{font-weight:600;overflow-wrap:anywhere;line-height:1.2}.tags{color:var(--dim);font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block}
#none{padding:48px 24px;text-align:center;color:var(--dim)}
#toast{position:fixed;left:50%;bottom:calc(24px + env(safe-area-inset-bottom));transform:translate(-50%,16px);background:var(--fg);color:var(--bg);padding:12px 18px;border-radius:16px;opacity:0;pointer-events:none;transition:.18s;width:max-content;max-width:calc(100% - 32px);overflow-wrap:anywhere}
#toast.on{opacity:1;transform:translate(-50%,0)}
@media(min-width:800px){header{grid-template-columns:auto minmax(180px,1fr) 540px;align-items:center}.opts{grid-template-columns:1fr 1fr 1fr}#cat{grid-column:auto}.row{grid-template-columns:64px 72px minmax(0,1fr)}}
@media(prefers-reduced-motion:reduce){#toast{transition:none}}
</style></head><body>
<header><div class="top"><h1>Kiesel Icons</h1><span id="count" aria-live="polite"></span><button id="theme" aria-label="Hell oder dunkel"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path fill-rule="evenodd" d="M12 2a10 10 0 1 0 0 20a10 10 0 0 0 0-20ZM12 5v14a7 7 0 0 0 0-14Z"/></svg></button></div>
<input id="q" type="search" placeholder="Suchen, z. B. bell oder folder star" aria-label="Icons suchen" autocomplete="off" autocapitalize="none" spellcheck="false">
<div class="opts"><select id="kind" aria-label="Gefüllt oder nicht gefüllt"><option value="1">Gefüllt</option><option value="4">Nicht gefüllt</option></select><select id="mode" aria-label="Was beim Antippen kopiert wird"><option value="id">Kopiert: ID</option><option value="android">Kopiert: Android</option><option value="svg">Kopiert: SVG</option></select><select id="cat" aria-label="Kategorie"><option value="">Alle Kategorien</option>@@CATS@@</select></div></header>
<div class="row head"><span>Nr.</span><span>Icon</span><span>ID</span></div>
<div id="scroll" tabindex="-1"><div id="space"></div><div id="none" hidden>Kein Icon gefunden. Die IDs und Suchwörter sind englisch.</div></div>
<div id="toast" role="status"></div>
<script>
const D=@@DATA@@,H=72,$=i=>document.getElementById(i),S=$('scroll'),P=$('space');let L=[],a=-1,b=-1,tm;
D.forEach((r,i)=>{r[6]=(r[0]+' '+r[0].replace(/-/g,' ')+' '+r[3]).toLowerCase();r[5]=i+1});
let K=1;const android=n=>(K===4?'kiesel_outline_':'kiesel_')+n.replace(/-/g,'_');
const svg=r=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="'+r[K]+'"/></svg>';
function filter(){const w=$('q').value.toLowerCase().trim().split(/\\s+/).filter(Boolean),c=$('cat').value;
 L=D.filter(r=>(!c||r[2].includes(c))&&w.every(x=>r[6].includes(x)));
 if(w.length){const k=w.join('-'),s=r=>r[0]===k?0:r[0].startsWith(k)?1:w.every(x=>r[0].includes(x))?2:3;L=L.map(r=>[s(r),r]).sort((x,y)=>x[0]-y[0]||x[1][5]-y[1][5]).map(x=>x[1])}
 P.style.height=L.length*H+'px';$('none').hidden=L.length>0;$('count').textContent=L.length.toLocaleString('de')+(L.length===D.length?' Icons':' von '+D.length.toLocaleString('de'));S.scrollTop=0;a=b=-1;draw()}
function draw(){const s=Math.max(0,Math.floor(S.scrollTop/H)-6),e=Math.min(L.length,Math.ceil((S.scrollTop+S.clientHeight)/H)+6);if(s===a&&e===b)return;a=s;b=e;const and=$('mode').value==='android';
 P.innerHTML=L.slice(s,e).map((r,i)=>'<button class="row" data-i="'+(s+i)+'" style="top:'+(s+i)*H+'px"><span class="no">'+r[5]+'</span>'+svg(r)+'<span><span class="id">'+(and?android(r[0]):r[0])+'</span><span class="tags">'+(r[3]||r[2].join(', '))+'</span></span></button>').join('')}
function toast(t){$('toast').textContent=t;$('toast').classList.add('on');clearTimeout(tm);tm=setTimeout(()=>$('toast').classList.remove('on'),1600)}
async function copy(t){try{await navigator.clipboard.writeText(t);return true}catch(e){const x=document.createElement('textarea');x.value=t;x.style.cssText='position:fixed;opacity:0';document.body.append(x);x.select();let ok=false;try{ok=document.execCommand('copy')}catch(e){}x.remove();return ok}}
P.addEventListener('click',async e=>{const k=e.target.closest('.row');if(!k)return;const r=L[k.dataset.i],o=$('mode').value,t=o==='svg'?svg(r):o==='android'?android(r[0]):r[0];toast(await copy(t)?(o==='svg'?'SVG kopiert: '+r[0]:'Kopiert: '+t):'Kopieren ging nicht: '+r[0])});
S.addEventListener('scroll',draw,{passive:true});addEventListener('resize',()=>{a=-1;draw()});$('q').addEventListener('input',filter);$('cat').addEventListener('change',filter);$('kind').addEventListener('change',()=>{K=+$('kind').value;a=-1;draw()});$('mode').addEventListener('change',()=>{a=-1;draw()});
$('theme').onclick=()=>document.documentElement.classList.toggle('light');
filter();
</script></body></html>
'''
if __name__=='__main__':main()
