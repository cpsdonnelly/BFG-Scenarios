import sys,subprocess
# usage: pages.py pdf first last [dpi] out_prefix -> composites of 2 pages side by side
from PIL import Image
pdf,a,b,dpi,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
subprocess.run(["pdftoppm","-r",dpi,"-f",str(a),"-l",str(b),"-png",pdf,out+"_t"],stderr=subprocess.DEVNULL)
import glob
fs=sorted(glob.glob(out+"_t-*.png"))
ims=[Image.open(f) for f in fs]
k=0
for i in range(0,len(ims),2):
    pair=ims[i:i+2]
    W=sum(p.width for p in pair);H=max(p.height for p in pair)
    sh=Image.new("RGB",(W,H),"white");x=0
    for p in pair: sh.paste(p,(x,0));x+=p.width
    sh.save(f"{out}_{a+i}-{a+i+len(pair)-1}.png");k+=1
for f in fs:
    import os;os.remove(f)
print(k,"sheets")
