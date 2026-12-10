from bisect import*
import os
g=os.getenv;n=next
i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0]
d=map(int,open(i+'/'+f).read().split());w=open(o+'/'+f[:-2]+'out','w')
for _ in[0]*n(d):
 a=[]
 for _ in[0]*n(d):x=n(d);j=bisect_left(a,x);a[j:j+1]=[x]
 w.write('%d\n'%len(a))
