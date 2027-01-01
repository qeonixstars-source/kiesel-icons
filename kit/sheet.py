import sys,glob,os,io,cairosvg
from PIL import Image,ImageDraw
def rend(p,s):
  t=open(p).read().replace('currentColor','#fff'); return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=t.encode(),output_width=s,output_height=s))).convert('RGBA')
def sheet(ps,out,cols=10,s=130):
  rows=-(-len(ps)//cols);W=Image.new('RGB',(cols*(s+20),rows*(s+34)),'#141414');d=ImageDraw.Draw(W)
  for i,p in enumerate(ps):
    x=i%cols*(s+20)+10;y=i//cols*(s+34)+6
    im=rend(p,s);W.paste(im,(x,y),im);d.text((x,y+s+6),os.path.basename(p)[:-4],fill='#999')
  W.save(out)
if __name__=='__main__':
  ps=sorted(glob.glob(sys.argv[1]+'/*.svg'))
  sheet(ps[:70],sys.argv[2]+'1.png');sheet(ps[70:],sys.argv[2]+'2.png')
