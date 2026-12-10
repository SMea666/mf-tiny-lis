import os
from bisect import bisect_left as b
p=os.environ.get("MAKEFUN_INPUT_DIR","/input")
f=os.listdir(p)[0]
t=iter(map(int,open(p+"/"+f).read().split()))
o=[]
for _ in range(next(t)):
 s=[]
 for _ in range(next(t)):
  x=next(t);i=b(s,x);s[i:i+1]=[x]
 o.append(str(len(s)))
open(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")+"/"+f[:-3]+".out","w").write("\n".join(o)+"\n")
