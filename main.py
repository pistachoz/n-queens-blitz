import os
f=os.listdir("/input")[0]
n,k,*c=map(int,open("/input/"+f,"rb").read().split())
P=0,1,0,0,2,10,4,40,92,352,724,2680,14200
w=2*((P[n]+7)//8)or 2;h=0;g=open("/bot/data/c%d.hex"%n,"rb")
while c:r,q,*c=c;g.seek((r*n+q)*w);h|=int(g.read(w),16)
os.write(os.open("/output/"+f[:-3]+".out",577),b"%d"%(P[n]-h.bit_count()))
