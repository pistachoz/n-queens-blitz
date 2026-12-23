import os
f=os.listdir("/input")[0]
d=os.open("/input/"+f,0)
n,k,*c=map(int,os.read(d,999).split())
P=0,1,0,0,2,10,4,40,92,352,724,2680,14200
w=2*((P[n]+7)//8)or 2;h=0;g=os.open("/bot/data/c%d.hex"%n,0)
while c:r,q,*c=c;h|=int(os.pread(g,w,(r*n+q)*w),16)
os.write(os.open("/output/"+f[:-3]+".out",577),b"%d"%(P[n]-h.bit_count()))
