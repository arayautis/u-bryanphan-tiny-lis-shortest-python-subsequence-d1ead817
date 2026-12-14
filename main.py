import bisect as b,glob
f=glob.glob('/input/*')[0]
a=map(int,open(f).read().split());next(a);p=open('/output/'+f[7:-2]+'out','w')
for n in a:
 t=[]
 for x in map(next,[a]*n):i=b.bisect(t,x-1);t[i:i+1]=[x]
 print(len(t),file=p)
