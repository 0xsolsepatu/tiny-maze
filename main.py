from glob import*
p,=glob('/input/*')
l=open(p).read().split()
i=1;o=''
while l[i:]:
 r=int(l[i]);i+=2
 g='#'*(w:=len(l[i])+1)+'#'.join(l[i:i+r])+'#'*w;i+=r
 e=g.index('E');f=s={g.index('S')};k=0
 while f and e not in f:
  k+=1;f={x+d for x in f for d in(1,-1,w,-w)if g[x+d]!='#'}-s;s|=f
 o+=f'{k*(e in f)or-1}\n'
open('/output/'+p[7:-2]+'out','w').write(o)
