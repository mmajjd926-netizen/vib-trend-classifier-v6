import json,os,math
def q(a,p=.5):
 a=sorted(a)
 return a[int(p*(len(a)-1))]
def s(a):
 m=q(a)
 return m,max(.06,1.5*q([abs(x-m) for x in a]))
def f(t,v):
 m=len(t)
 y=[math.log(x) for x in v]
 u=sorted(y)
 r=range(m)
 e=.4
 for k in range(2,m-3):
  g=u[k]-u[k-1]
  p=u[k+(m-k)//4]
  d=p-u[k//2]
  if g>=e and d>=1.1 and p-u[k-1]>=.7:
   h=[j for j in range(m) if y[j]>=u[k]]
   l=len(h)
   a=h[0]
   c=h[-1]
   if(l>=m//8 or c-a<2*l)and(h[-3]-h[2]>=l-4 or d>=2 and(d>=2.6 or l<15 or t[c]-t[a]<14 or c<m-1)):
    e=g
    r=h
 t=[t[i] for i in r]
 y=[y[i] for i in r]
 m=len(t)
 if m<15 or t[-1]-t[0]<14:
  return'insufficient_data',None
 g=max(.5,7*q([abs(y[i]-y[i-1]) for i in range(1,m)]))
 z=[y[2]]+y+[y[m-3]]
 c=[i for i in range(m) if min(z[i],z[i+2])-g<=y[i]<=max(z[i],z[i+2])+g]or range(m)
 w=2 if t[-1]-t[0]<=500 else 1
 a={}
 for i in c:
  a.setdefault(int(w*t[i]),[]).append(i)
 a=list(a.values())
 x=[t[k[(len(k)-1)//2]] for k in a]
 v=[q([y[j] for j in k]) for k in a]
 e=[k[0] for k in a]
 n=len(a)
 z=(q(v,.2)+q(v,.8))/2
 p=q([i for i in v if i<=z]or[z])
 d=q([i for i in v if i>z]or[z])
 z=(p+d)/2
 g=d-p
 b=[i>z for i in v]
 w=[i-g*j for i,j in zip(v,b)]
 h=n//2
 i=sum(b[:h])
 j=sum(b[h:])
 u,o=v,None
 if g>=4*s(w)[1]and sum(abs(k-z)<.25*g for k in v)<=.14*n and sum(b[k]!=b[k-1]for k in range(1,n))>2 and min(i,h-i,j,n-h-j)>=3:
  u,o=w,d
 b=[k for k in range(1,n) if e[k]>5 and t[e[k]-1]-t[0]>=10 and m-e[k]>6 and t[-1]-t[e[k]-1]>=14]
 if b:
  l=b[0]
  d=b[-1]
  w=[q(u[max(0,j-1):j+2]) for j in range(n)]
  def _(k,h):
   while k>l and x[k]-x[k-1]<4 and r[e[k]]-r[e[k]-1]<2 and w[k-1]>h:
    k-=1
   return(t[e[k]-1]+t[e[k]])/2
  m=q(u)
  a=set()
  for p in sorted(range(l,n-1),key=lambda i:-w[i]):
   if w[p]<m+.18:
    break
   if p in a:
    continue
   k=j=p
   g=m+.35*(w[p]-m)
   while k>l and w[k-1]>g:
    k-=1
   while j<n-2 and w[j+1]>g:
    j+=1
   a.update(range(k,j+1))
   if k<=d and e[j+1]-e[k]>2 and x[j]-x[k]>=.8:
    b,h=s(u[:k])
    z=u[k:j+1]
    g=q(z,.75)
    if not((r[e[k]]-r[e[k]-1]>1 or x[k]-x[k-1]>=4)and x[j]-x[k]<=3 and z[0]-z[-1]>.15)and q(u[:k]+u[j+1:],.94)<b+.5*(g-b)and min(g,w[p])-b>=3*h and q(u[(j+1+n)//2:])-b<=min(.33,.45*(g-b)):
     return'spike_recovery',_(k,b+h)
  def h(a):
   m=sum(a)/n
   a=[i-m for i in a]
   z=sum(i*i for i in a)or 1
   b=c=e=f=0
   k=g=(0,l)
   for p in range(n-1,l-1,-1):
    b+=a[p]
    c+=x[p]
    e+=x[p]*x[p]
    f+=x[p]*a[p]
    if p<=d:
     o=n-p
     if b>0:
      k=min(k,(-b*b*n/(p*o)/z,p))
     i=f-x[p]*b
     j=e-2*x[p]*c+o*x[p]*x[p]-(c-o*x[p])**2/n
     if i>0 and j>0:
      g=min(g,(-i*i/j/z,p))
   return k,g
  k,g=h(u)
  p=min(k,g,h([math.exp(min(9,i-m)) for i in u])[1])[1]
  b,h=s(u[:p])
  j=next((i for i in range(p,n) if w[i]>b+1.5*h),n)
  a=[[],[],[]]
  for i in range(p,n):
   a[min(2,int(3*(x[i]-x[p])/(x[-1]-x[p])))]+=u[i],
  a[1]=a[1]or a[2]
  z,g=zip(*map(s,a))
  g=max(h,q(g))
  if(j<=d or j<n and x[j]-x[p]<=4.5)and z[2]-b>=1.9*g and q(a[1]+a[2],.3)>b+1.2*g:
   if n-p>2 and z[2]-z[1]>max(.6*g,.14*(z[2]-b))and z[2]-z[0]>1.8*g:
    if j<n and x[j]-x[p]>8 and q(u[(p+j)//2:j])<=b+.6*h:
     p=j
    else:
     a,g=s(u[:(l+p)//2])
     if w[p]>a+2*g:
      c=o=0
      k=p
      for i in range(p,l-1,-1):
       c+=u[i]-a-.4*g
       if c>o:
        o=c
        k=i
      if q(u[k:p+1])>a+g:
       p=k
    return'sustained_rise',_(p,b+h)
   k=k[1]
   a=q(u[:k])
   return'step_stable',_(k,a+max(1.5*h,.15*(q(u[k:])-a)))
 d=v[:-5]or v[:-1]
 b,h=(o,s(u)[1])if o!=None else s(d)
 j=0
 while j<6 and y[c[-1-j]]>=b+2.6*h:
  j+=1
 if 1<j<6:
  i=c[-j]
  z=[y[k] for k in c[-j:]]
  if t[-1]-(t[i-1]+t[i])/2<7 and q(z)-b>=3*h and not((r[i]-r[i-1]>1 or t[i]-t[i-1]>=2.5)and z[0]-z[-1]>=.25*(z[0]-b))and(o!=None or q(d,.94)<b+.5*(q(z)-b)):
   return'insufficient_data',None
 return'no_change',None
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for n in os.listdir(i):
 if n.endswith('.in'):
  d=json.load(open(i+'/'+n))
  json.dump(dict(zip(('label','onset_time'),f(d['timestamps'],d['values']))),open(o+'/'+n[:-3]+'.out','w'))
