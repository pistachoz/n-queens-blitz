import os
P=(0,1,0,0,2,10,4,40,92,352,724,2680,14200)
W=(0,2,0,0,2,4,2,10,24,88,182,670,3550)
a=os.environ["MAKEFUN_INPUT_DIR"];b=os.environ["MAKEFUN_OUTPUT_DIR"]
f=[x for x in os.listdir(a) if x[-3:]==".in"][0]
d=open(a+"/"+f,"rb").read().split()
n=int(d[0]);k=int(d[1])
if not k:r=P[n]
elif not P[n]:r=0
else:
 w=W[n];h=0;g=open(os.path.dirname(__file__)+"/data/c%d.hex"%n,"rb")
 for i in range(2,2*k+2,2):
  g.seek((int(d[i])*n+int(d[i+1]))*w);h|=int(g.read(w),16)
 r=P[n]-h.bit_count()
open(b+"/"+f[:-3]+".out","w").write(str(r)+"\n")
