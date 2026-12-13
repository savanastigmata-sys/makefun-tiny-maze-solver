from glob import*
f,=glob('/input/*')
w=open('/output/%sout'%f[7:-2],'w').write
t=open(f).read().split()[1:]
while t:
 R,C=map(int,t[:2]);g='#'.join(t[2:2+R]);t=t[2+R:];v={j for j,x in enumerate(g)if x>'#'};d={g.find('S'):0};q=[*d]
 for p in q:
  for n in{p-1,p+1,p-C-1,p+C+1}&v:v-={n};q+=[n];d[n]=d[p]+1
 w(f"{d.get(g.find('E'),-1)}\n")