import json,os
from http.client import HTTPConnection
h,p=os.environ['MAKEFUN_ENV_URL'][7:].split(':')
C=HTTPConnection(h,int(p))
def post(a,b):
 C.request('POST',a,json.dumps(b))
 r=C.getresponse();d=json.loads(r.read());d['c']=r.status;return d
S=[];F=[(i%4)*2+(i//4&1) for i in range(32)]
def V(q,z):return q*4+(z>>1)if 0<=q<8 and 0<=z<8 else-1
for i in range(32):
 r,f=i//4,F[i];S.append([V(r+x,f+y)for x,y in((1,1),(1,-1),(-1,1),(-1,-1))])
J=[[S[S[q][t]][t]if S[q][t]>=0 else-1 for t in range(4)]for q in range(32)]
A=(0,2,4,7,11,16,22,30);Y=(1,3,5,7,7,5,3,1)
PM=[A[i//4]+Y[F[i]]//2 for i in range(32)]
PK=[Y[F[i]]+Y[i//4] for i in range(32)]
D=[(0,1),(2,3),(0,1,2,3)]
TT={};ND=0;I=1e9;BG=I;KL=[0]*256
class X(Exception):pass
def st(B,W,K,s,q,l):
 a=1<<q;u=1<<l
 if s:W=W&~a|u
 else:B=B&~a|u
 if K>>q&1:return B,W,K&~a|u
 if l>27 or l<4:return B,W,K|u
 return B,W,K&~u
def jp(B,W,K,s,q,x,l):
 a=1<<x
 if s:B&=~a
 else:W&=~a
 return (*st(B,W,K,s,q,l),not K>>q&1 and(l>27 or l<4))
def gc(B,W,K,s,q,c,o):
 e=(W,B)[s];v=B|W;k=K>>q&1;a=0
 for t in D[2 if k else s]:
  m=S[q][t];l=J[q][t]
  if ~l and (e>>m)&1 and (v>>l)&1<1:
   a=1;B2,W2,K2,cr=jp(B,W,K,s,q,m,l)
   if cr:o.append((B2,W2,K2,c+1))
   else:gc(B2,W2,K2,s,l,c+1,o)
 if not a and c>0:o.append((B,W,K,c))
def gn(B,W,K,s):
 n=(B,W)[s];v=B|W;c=[];q=[];e=(W,B)[s]
 m=n
 while m:
  b=m&-m;qq=b.bit_length()-1;m^=b;k=K>>qq&1;dr=D[2 if k else s]
  for t in dr:
   x=S[qq][t];l=J[qq][t]
   if ~l and (e>>x)&1 and (v>>l)&1<1:
    B2,W2,K2,cr=jp(B,W,K,s,qq,x,l)
    if cr:c.append((B2,W2,K2,1))
    else:gc(B2,W2,K2,s,l,1,c)
  for t in dr:
   l=S[qq][t]
   if ~l and (v>>l)&1<1:q.append((qq,l))
 return (c,1) if c else ([(*st(B,W,K,s,qq,l),0) for qq,l in q],0)
def ev(B,W,K,s):
 t=0;v=B|W;n=B;u=0
 while n:
  b=n&-n;q=b.bit_length()-1;n^=b;k=K>>q&1
  t+=175+PK[q] if k else 100+PM[q]
  for z in D[2 if k else 0]:
   l=S[q][z]
   if ~l and (v>>l)&1<1:u+=1
 n=W
 while n:
  b=n&-n;q=b.bit_length()-1;n^=b;k=K>>q&1
  t-=175+PK[31-q] if k else 100+PM[31-q]
  for z in D[2 if k else 1]:
   l=S[q][z]
   if ~l and (v>>l)&1<1:u-=1
 t+=10*u
 t+=t*(24-(B|W).bit_count())//32
 return t if s==0 else -t
def sr(B,W,K,s,d,a,b,y):
 global ND
 ND+=1
 if ND>BG:raise X
 if d>0:
  k=B,W,K,s;e=TT.get(k)
  if e and e[0]>=d:
   _,v,f,z=e
   if f==0:return v
   if f==1:a=max(a,v)
   elif v<b:b=v
   if a>=b:return v
 else:k=None;e=None
 mv,cp=gn(B,W,K,s)
 if not mv:return -100000+y
 if d<=0 and not cp:return ev(B,W,K,s)
 if e and e[3] is not None:
  z=e[3]
  for i,m in enumerate(mv):
   if m==z:mv[0],mv[i]=mv[i],mv[0];break
 elif cp and len(mv)>1:mv.sort(key=lambda m:-m[3])
 if not cp:
  for i,m in enumerate(mv):
   if m==KL[y]:mv[0],mv[i]=mv[i],mv[0];break
 bs=-I;bk=None;oa=a
 for m in mv:
  v=-sr(m[0],m[1],m[2],1-s,d-1,-b,-a,y+1)
  if v>bs:
   bs=v;bk=m
   if v>a:
    a=v
    if a>=b:
     if not cp:KL[y]=bk
     break
 if d>0:TT[k]=(d,bs,(bs>=b)+2*(bs<=oa),bk)
 return bs
def ap(B,W,K,s,ph):
 for j in range(len(ph)-1):
  a,b=ph[j],ph[j+1]
  if abs(a-b)>5:
   z=next(S[a][t]for t in range(4)if J[a][t]==b)
   B,W,K,_=jp(B,W,K,s,a,z,b)
  else:B,W,K=st(B,W,K,s,a,b)
 return B,W,K
UD=0;TL=14e6
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 TT.clear()
 while g['status']=='your_move':
  t=g['position'].split();B=W=K=0
  for i,ch in enumerate(t[0]):
   if ch in 'bB':B|=1<<i
   elif ch in 'wW':W|=1<<i
   if ch.isupper():K|=1<<i
  sd=t[1]>'b';lg=g['legal_moves'];G=g['game'];P=g['plies']
  if len(lg)<2:mv=lg[0]
  else:
   lf=(24-G)*35+max(8,40-P//2)
   BG=min(6e4,max(5e3,(TL-UD)//lf));ND=0
   ch=[]
   for m in lg:
    ph=[(ord(m[i+1])-49)*4+(ord(m[i])-97)//2 for i in range(0,len(m),2)]
    ch.append((m,ap(B,W,K,sd,ph)))
   bs=-I;mv=lg[0]
   try:
    for dp in range(1,17):
     a=-I;cur=None;cs=-I
     if bs>-I:ch.sort(key=lambda c:c[0]!=mv)
     for m,(b2,w2,k2) in ch:
      v=-sr(b2,w2,k2,1-sd,dp-1,-I,-a,1)
      if v>cs:cs=v;cur=m
      if v>a:a=v
     mv=cur;bs=cs
   except X:pass
   UD+=ND
  g=post('/move',{'game':G,'move':mv})
  if g['c']!=200:g=post('/move',{'game':G,'move':lg[0]})
