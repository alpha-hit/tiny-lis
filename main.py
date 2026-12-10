from bisect import*
import os
n=next
f=os.listdir(i:='/input/')[0]
d=map(int,open(i+f).read().split());w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*n(d):
 a=[]
 for _ in[0]*n(d):x=n(d);j=bisect_left(a,x);a[j:j+1]=[x]
 print(len(a),file=w)