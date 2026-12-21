import os
e=os.environ
a=e["MAKEFUN_INPUT_DIR"];b=e["MAKEFUN_OUTPUT_DIR"]
f=os.listdir(a)[0]
n,k,*c=map(int,os.read(os.open(a+"/"+f,0),9999).split())
P=0,1,0,0,2,10,4,40,92,352,724,2680,14200
W=0,2,1,1,2,4,2,10,24,88,182,670,3550
w=W[n];h=0;g=open(__file__[:-7]+"data/c%d.hex"%n,"rb")
for i in range(0,len(c),2):
 g.seek((c[i]*n+c[i+1])*w);h|=int(g.read(w),16)
os.write(os.open(b+"/"+f[:-3]+".out",577),str(P[n]-h.bit_count()).encode())
