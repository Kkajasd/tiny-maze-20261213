import glob
f,=glob.glob('/input/*')
a=open(f,'rb').read().split()
i=1;o=[]
while a[i:]:
 r,c=map(int,a[i:i+2]);w=c+1;i+=2
 g=[*b'#'*w+b'#'.join(a[i:i+r])+b'#'*w];i+=r
 e=g.index(69);q={g.index(83)};d=0
 while q:
  d+=g[e]>35;q={y for x in q for y in(x+1,x-1,x+w,x-w)if 35<g[y]and not g.__setitem__(y,0)}
 o+=[d,-1][g[e]>35],
print(*o,sep='\n',file=open('/output/'+f[7:-2]+'out','w'))