"""Writes ICONS.md and docs/icons/*.md: image tables that GitHub shows directly, also in private repos."""
import os,re,shutil
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
MAX=200
def main():
    for d in('docs/icons','docs/preview','docs/preview-outline'):
        shutil.rmtree(f'{R}/{d}',ignore_errors=True);os.makedirs(f'{R}/{d}')
    N=sorted(f[:-4] for f in os.listdir(f'{R}/svg'))
    for n in N:   # white icon on a dark tile, so it is visible in GitHub's light and dark theme
      for a,b in(('svg','preview'),('outline','preview-outline')):
        d=re.search(r' d="([^"]+)"',open(f'{R}/{a}/{n}.svg').read())[1]
        open(f'{R}/docs/{b}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 34 34" width="68" height="68"><rect x="-5" y="-5" width="34" height="34" rx="9" fill="#141414"/><path fill="#fff" fill-rule="evenodd" d="{d}"/></svg>\n')
    P=[]
    for l in sorted({n[0] for n in N}):
        g=[n for n in N if n[0]==l];k=-(-len(g)//MAX);s=-(-len(g)//k)
        for i in range(k):P.append((l.upper()+(f' {i+1}' if k>1 else ''),l+(f'-{i+1}' if k>1 else ''),g[i*s:(i+1)*s]))
    nr=1
    for i,(t,f,g) in enumerate(P):
        nav=' · '.join(([f'[← {P[i-1][0]}]({P[i-1][1]}.md)'] if i else [])+['[Alle Buchstaben](../../ICONS.md)']+([f'[{P[i+1][0]} →]({P[i+1][1]}.md)'] if i+1<len(P) else []))
        o=[f'# Icons: {t}','',f'`{g[0]}` bis `{g[-1]}`, {len(g)} Icons','',nav,'','| Nr. | Gefüllt | Nicht gefüllt | ID |','|---:|:---:|:---:|:---|']
        for n in g:o.append(f'| {nr} | <img src="../preview/{n}.svg" width="52" height="52" alt="{n}"> | <img src="../preview-outline/{n}.svg" width="52" height="52" alt="{n}, nicht gefüllt"> | `{n}`<br>[SVG](../../svg/{n}.svg) · [Outline](../../outline/{n}.svg) |');nr+=1
        open(f'{R}/docs/icons/{f}.md','w').write('\n'.join(o+['',nav,'']))
    o=['# Alle Kiesel Icons',f'','%d Icons mit Bild und ID. Tipp auf einen Buchstaben, um die Tabelle zu öffnen.'%len(N),'','| Seite | Vorschau | Von | Bis | Anzahl |','|:---|:---|:---|:---|---:|']
    for t,f,g in P:
        pick=[g[int(j*len(g)/min(3,len(g)))] for j in range(min(3,len(g)))]
        o.append(f'| [**{t}**](docs/icons/{f}.md) | '+' '.join(f'<img src="docs/preview/{n}.svg" width="36" height="36" alt="{n}">' for n in pick)+f' | `{g[0]}` | `{g[-1]}` | {len(g)} |')
    o+=['','Suchen und IDs kopieren: [`icons.html`](icons.html) herunterladen und im Browser öffnen.','']
    open(f'{R}/ICONS.md','w').write('\n'.join(o));print('ICONS.md',len(P),'pages',nr-1,'icons')
if __name__=='__main__':main()
