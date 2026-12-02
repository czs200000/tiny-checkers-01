import os,json,urllib.request as q
U=os.environ['MAKEFUN_ENV_URL'];NB=15000
A=['abcdefgh'[(i&3)*2+((i>>2)&1)]+str(i//4+1)for i in range(32)]
def N(i,dr,df):
 r=i//4;f=(i&3)*2+(r&1);r+=dr;f+=df
 return r*4+(f//2)if 0<=r<8 and 0<=f<8 else-1
J=[];S=[]
for i in range(32):
 j=[];s=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  m=N(i,dr,df)
  if m>=0:
   s.append(m);l=N(m,dr,df)
   if l>=0:j.append((m,l,dr))
 J.append(tuple(j));S.append(tuple(s))
M=(3,3,3,3,2,3,3,2,5,6,6,5,9,10,10,9,14,15,15,14,20,22,22,20,28,30,30,28,0,0,0,0)
R=M[::-1]
K=(0,0,0,0,1,2,2,1,3,4,4,3,5,6,6,5,5,6,6,5,3,4,4,3,1,2,2,1,0,0,0,0)
V=K[::-1]
def pc(x):return x.bit_count()
def sc(b,P):
 s=0
 while b:
  x=b&-b;s+=P[x.bit_length()-1];b^=x
 return s
def ev(a,b,c,d,e):
 s=100*(pc(a)-pc(c))+175*(pc(b)-pc(d))+sc(a,M)-sc(c,R)+sc(b,K)-sc(d,V)
 return s if e==0 else-s
def cp(s,o,e,k,t,p,out,sd):
 f=0
 for m,l,dr in J[s]:
  if(k or dr==1-sd*2)and e>>m&1 and not t>>m&1 and not(o|(e&~t))>>l&1:
   if not k and((sd==0 and l>>2==7)or(sd==1 and l>>2==0)):
    out.append((p+(l,),t|1<<m));f=1
   else:
    cp(l,o,e,k,t|1<<m,p+(l,),out,sd);f=1
 if not f and len(p)>1:out.append((p,t))
def gen(a,b,c,d,sd):
 if sd==0:om,ok,em,ek=a,b,c,d
 else:om,ok,em,ek=c,d,a,b
 o=om|ok;e=em|ek;z=[]
 p=o
 while p:
  x=p&-p;s=x.bit_length()-1;p^=x
  cp(s,o^x,e,ok>>s&1,0,(s,),z,sd)
 if z:return z,[]
 r=[]
 p=o
 while p:
  x=p&-p;s=x.bit_length()-1;p^=x
  for t in S[s]:
   if not(o|e)>>t&1 and(ok>>s&1 or(sd==0 and t>>2>s>>2)or(sd==1 and t>>2<s>>2)):r.append(((s,t),0))
 return z,r
def ap(a,b,c,d,sd,m):
 p,t=m;s=p[0];e=p[-1]
 if sd==0:om,ok,em,ek=a,b,c,d
 else:om,ok,em,ek=c,d,a,b
 k=ok>>s&1
 if k:ok^=1<<s
 else:om^=1<<s
 em&=~t;ek&=~t
 if k or(sd==0 and e>>2==7)or(sd==1 and e>>2==0):ok|=1<<e
 else:om|=1<<e
 return(om,ok,em,ek)if sd==0 else(em,ek,om,ok)
T={}
nd=0
class X(Exception):pass
def sr(a,b,c,d,sd,dp,al,be,pl):
 global nd;nd+=1
 if nd>NB:raise X
 cp,qu=gen(a,b,c,d,sd)
 if not cp and not qu:return-9999+pl
 if dp<=0 and not cp:return ev(a,b,c,d,sd)
 mv=cp or qu;kk=(a,b,c,d,sd);tm=None;al0=al;be0=be
 t=T.get(kk)
 if t and t[0]>=dp:
  if t[2]==0:return t[1]
  if t[2]==1:al=max(al,t[1])
  else:be=min(be,t[1])
  if al>=be:return t[1]
  tm=t[3]
 if tm:mv.sort(key=lambda m:0 if m==tm else 1)
 elif cp:mv.sort(key=lambda m:-len(m[0]))
 bv=-99999;bm=None
 for m in mv:
  v=-sr(*ap(a,b,c,d,sd,m),1-sd,dp-1,-be,-al,pl+1)
  if v>bv:bv=v;bm=m
  if bv>al:al=bv
  if al>=be:break
 T[kk]=(dp,bv,0 if bv>al0 and bv<be0 else 1 if bv>=be0 else 2,bm)
 return bv
def go(a,b,c,d,sd):
 cp,qu=gen(a,b,c,d,sd);mv=cp or qu
 if len(mv)==1:return mv[0]
 global nd;nd=0;best=mv[0]
 if len(T)>200000:T.clear()
 for dp in range(1,14):
  try:
   al=-99999;bb=None
   for m in mv:
    v=-sr(*ap(a,b,c,d,sd,m),1-sd,dp-1,-99999,-al,1)
    if v>al:al=v;bb=m
   best=bb;mv.remove(bb);mv.insert(0,bb)
  except X:break
 return best
def ps(p,b):
 r=q.Request(U+p,data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
 try:
  with q.urlopen(r)as x:return json.load(x)
 except Exception:return None
def main():
 while 1:
  g=ps('/game',{})
  if not g or g.get('status')=='done':break
  while g.get('status')=='your_move':
   pos=g['position'];bd=pos[:32];sd=0 if pos[33]=='b'else 1;a=b=c=d=0
   for i,y in enumerate(bd):
    if y=='b':a|=1<<i
    elif y=='B':b|=1<<i
    elif y=='w':c|=1<<i
    elif y=='W':d|=1<<i
   m=go(a,b,c,d,sd);mv=''.join(A[s]for s in m[0])
   h=ps('/move',{'game':g['game'],'move':mv})
   if h is None:
    lm=g.get('legal_moves')or[]
    if not lm:break
    h=ps('/move',{'game':g['game'],'move':lm[0]})
    if h is None:break
   g=h
main()
