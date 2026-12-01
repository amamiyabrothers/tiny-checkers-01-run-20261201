import json,os,urllib.request as R
U=os.getenv("MAKEFUN_ENV_URL") or exit("MAKEFUN_ENV_URL is not set")
G=((1,1),(-1,1),(1,-1),(-1,-1))
def nb(i,a,b):
 r=i//4;f=i%4*2+r%2;x=f+a;y=r+b
 return y*4+(x-y%2)//2 if 0<=x<8 and 0<=y<8 else-1
N=[[nb(i,a,b) for a,b in G] for i in range(32)]
J=[[nb(i,2*a,2*b) for a,b in G] for i in range(32)]
S=[];Y=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;S.append(2*(2<=f<=5)-2*(f%7==0)+r*3+4*(r==0)+12*(r==6));Y.append((1<=f<=6 and 1<=r<=6)+2*(2<=f<=5 and 2<=r<=5))
V=[0,[100+x for x in S],[140+x for x in Y],[-100-x for x in S[::-1]],[-140-x for x in Y[::-1]]]
W=[0,100,140,-100,-140];T=0;D=0;L=[[0,0] for _ in range(64)]
class X(Exception):pass
def dr(p,s):return(0,1,2,3) if p%2==0 else(0,1) if s==0 else(2,3)
def jp(b,i,p,s,a,c,o):
 k=p%2==0
 for d in dr(p,s):
  m=N[i][d];l=J[i][d]
  if m<0 or l<0 or b[l]:continue
  q=b[m]
  if not q or(q-1)//2==s:continue
  b[m]=0;b[i]=0;w=not k and(l>=28,l<4)[s];b[l]=p+1 if w else p
  if w:o.append((a+(l,),c+(m,)))
  else:
   n=len(o);jp(b,l,p,s,a+(l,),c+(m,),o)
   if len(o)==n:o.append((a+(l,),c+(m,)))
  b[m]=q;b[i]=p;b[l]=0
def gn(b,s):
 c=[];t=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for d in dr(p,s):
    m=N[i][d];l=J[i][d]
    if m<0:continue
    if b[m]==0:t.append(((i,m),()))
    elif l>=0 and not b[l] and(b[m]-1)//2!=s:jp(b,i,p,s,(i,),(),c);break
 return c or t
def od(m,b,s,t,k=None):
 def w(x):
  v=0
  for c in x[1]:v+=100+200*(b[c]%2==0)
  p=b[x[0][0]]
  if p%2==1 and(x[0][-1]>=28,x[0][-1]<4)[p==3]:v+=50
  if k and x in k:v+=40
  return -v
 m.sort(key=w)
 if t and t in m:m.remove(t);m.insert(0,t)
 return m
def ap(b,c,v):
 global Z,Q
 pa,cs=v;q=b[pa[0]];cv=[];c-=V[q][pa[0]]
 for x in cs:cv.append(b[x]);c-=V[b[x]][x];Z-=W[b[x]];Q-=1;b[x]=0
 b[pa[0]]=0;w=q%2==1 and(pa[-1]>=28,pa[-1]<4)[q==3]
 if w:Z+=40 if q==1 else-40
 np=q+1 if w else q;b[pa[-1]]=np;return c+V[np][pa[-1]],q,w,cv
def un(b,v,q,w,cv):
 global Z,Q
 pa,cs=v;b[pa[-1]]=0;b[pa[0]]=q
 if w:Z-=40 if q==1 else-40
 for x,u in zip(cs,cv):b[x]=u;Z+=W[u];Q+=1
def sr(b,c,s,d,a,e,p,n,q=0):
 global D,T,Z,Q
 D+=1;T+=1
 if D>B:raise X
 if n>=40:return 0
 if q:
  t=(c+int(Z*(24-Q)/96))*(1-2*s)
  if t>=e:return e
  if t>a:a=t
  m=gn(b,s)
  if not m:return -10**5+p
  if not m[0][1]:return a
  m=od(m,b,s,None)
 else:
  k=(bytes(b),s,n);y=H.get(k);t=None
  if y and y[0]>=d:
   t=y[3]
   if y[2]==0 or y[2]==1 and y[1]>=e or y[2]==2 and y[1]<=a:return y[1]
  if d<=0:return sr(b,c,s,d,a,e,p,n,1)
  m=gn(b,s)
  if not m:return -10**5+p
  m=od(m,b,s,t,L[p] if p<64 else None)
 r=-10**6;bm=None;f=a
 for v in m:
  nc,qq,w,cv=ap(b,c,v)
  z=-sr(b,nc,1-s,d-1,-e,-f,p+1,0 if v[1] else n+1,q)
  un(b,v,qq,w,cv)
  if z>r:r=z;bm=v
  if z>f:
   f=z
   if f>=e:
    if not q and not v[1] and p<64 and L[p][0]!=v:L[p][1]=L[p][0];L[p][0]=v
    break
 if not q:H[k]=(d,r,2 if r<=a else 1 if r>=e else 0,bm)
 return f if q else r
def ch(b,s,ls,n):
 global D,H,B,Z,Q
 if len(ls)==1:return ls[0]
 ms=[]
 for x in ls:
  pa=tuple((r:=int(x[i+1])-1)*4+(ord(x[i])-97-r%2)//2 for i in range(0,len(x),2));cs=[]
  for a2,c2 in zip(pa,pa[1:]):
   if abs(c2-a2)>=7:cs.append(next(N[a2][d] for d in range(4) if J[a2][d]==c2))
  ms.append((pa,tuple(cs)))
 c=sum(V[x][i] for i,x in enumerate(b) if x);Z=0;Q=0
 for x in b:
  if x:Z+=W[x];Q+=1
 bm=ms[0];D=0;H={};B=(60000,30000,15000)[(T>=2e7)+(T>=28e6)]
 for k in L:k[0]=k[1]=0
 d=1
 try:
  while d<=12:
   cb=None;cv=-10**6;f=-10**6;md=od(list(ms),b,s,None)
   if bm in md:md.remove(bm);md.insert(0,bm)
   for v in md:
    nc,qq,w,cv2=ap(b,c,v)
    z=-sr(b,nc,1-s,d-1,-10**6,-f,1,0 if v[1] else n+1)
    un(b,v,qq,w,cv2)
    if z>cv:cv=z;cb=v
    if z>f:f=z
   bm=cb;d+=1
 except X:pass
 return next((x for x,v in zip(ls,ms) if v==bm),ls[0])
def pt(p,y):
 q=R.Request(U+p,json.dumps(y).encode(),{"content-type":"application/json"})
 with R.urlopen(q) as r:return json.load(r)
while(g:=pt("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  a=g["position"].split();b=[".bBwW".index(x) for x in a[0]];g=pt("/move",{"game":g["game"],"move":ch(b,a[1]=="w",g["legal_moves"],int(a[2]))})
