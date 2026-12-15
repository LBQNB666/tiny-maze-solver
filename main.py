from glob import*
f,=glob('/input/*');_,*a=open(f).read().split();o=''
while a:
 r,c=map(int,a[:2]);g='#'.join(a[2:r+2])+'#'* -~c;a=a[r+2:];d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-c-1,x+c+1,x-1,x+1:
   if g[y:y+1]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=f"{d.get(g.index('E'),-1)}\n"
open('/output/'+f[7:-2]+'out','w').write(o)