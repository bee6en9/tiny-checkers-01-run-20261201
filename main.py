import os,json
import http.client as H
def q(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and not(r+f)%2 else-1
SB=[[]for _ in range(32)];JB=[[]for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for a,b in((1,1),(1,-1)):
  t=q(r+a,f+b)
  if t>=0:SB[s].append(t)
  l=q(r+2*a,f+2*b)
  if t>=0 and l>=0:JB[s].append((t,l))
SW=[[31-t for t in SB[31-s]]for s in range(32)]
JW=[[(31-o,31-l)for o,l in JB[31-s]]for s in range(32)]
SK=[SB[s]+SW[s]for s in range(32)]
JK=[JB[s]+JW[s]for s in range(32)]
A=[0,0,2,4,7,11,16,0];PM=[0]*32;PK=[0]*32;NM=['']*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:
  if f in(2,6):v+=8
  elif f==4:v+=4
 PM[s]=v;PK[s]=3*(min(f,7-f)+min(r,7-r))-6;NM[s]='abcdefgh'[f]+str(r+1)
PW=[PM[31-s]for s in range(32)];QW=[PK[31-s]for s in range(32)]
PT=(PM,PW);KT=(PK,QW)
def R(s,k,a,b,c,d,sd,p,e,out):
 J=JK[s] if k else JB[s] if sd==0 else JW[s]
 op=c|d;em=~(a|b|c|d)&0xFFFFFFFF;f=0
 for o,l in J:
  if op>>o&1 and em>>l&1:
   f=1;nb=1<<l;no=1<<o;ns=1<<s
   if k:a2=a;b2=(b&~ns)|nb
   else:a2=(a&~ns)|nb;b2=b
   if not k and l>>2==7-7*sd:out.append((tuple(p+[l]),e|no,1))
   else:R(l,k,a2,b2,c&~no,d&~no,sd,p+[l],e|no,out)
 if not f and len(p)>1:out.append((tuple(p),e,0))
def G(a,b,c,d,sd):
 em=~(a|b|c|d)&0xFFFFFFFF;out=[];m=a|b
 while m:
  x=m&-m;m^=x;s=x.bit_length()-1
  R(s,bool(b&x),a,b,c,d,sd,[s],0,out)
 if out:return out
 m=a|b
 while m:
  x=m&-m;m^=x;s=x.bit_length()-1;k=b&x
  T=SK[s] if k else(SB[s] if sd==0 else SW[s])
  for t in T:
   if em>>t&1:out.append(((s,t),0,0 if k else(1 if t>>2==7-7*sd else 0)))
 return out
def P(b,T):
 s=0
 while b:
  l=b&-b;s+=T[l.bit_length()-1];b^=l
 return s
def E(a,b,c,d,sd):
 x=a.bit_count();y=b.bit_count();z=c.bit_count();w=d.bit_count()
 m=100*(x-z)+130*(y-w);n=x+y+z+w
 return m+P(a,PT[sd])+P(b,KT[sd])-P(c,PT[1-sd])-P(d,KT[1-sd])+m*(24-n)//96
M=10**5;TT={};N=[0];BG=8000
def ap(a,b,c,d,x):
 p,e,cr=x;f=p[0];t=p[-1];fb=1<<f;tb=1<<t
 if b&fb:b=(b&~fb)|tb
 elif cr:b|=tb;a&=~fb
 else:a=(a&~fb)|tb
 return a,b,c&~e,d&~e
def S(a,b,c,d,sd,D,A,B,pl,nc,tp):
 N[0]+=1
 if N[0]>BG:raise StopIteration
 if nc>=40 or tp>=400:return 0
 if len(TT)>3e5:TT.clear()
 k=(a,b,c,d,sd,nc,tp)
 t=TT.get(k)
 if t and t[0]>=D:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=B:return t[1]
  if t[2]==2 and t[1]<=A:return t[1]
 mv=G(a,b,c,d,sd)
 if not mv:return-M+pl
 if D<=0:
  cp=[x for x in mv if x[1]]
  if not cp:return E(a,b,c,d,sd)
  mv=cp
 mv.sort(key=lambda x:(x==t[3] if t else False,x[1].bit_count(),x[2]),reverse=True)
 best=-M;bestm=None;ao=A
 for x in mv:
  nb=ap(a,b,c,d,x)
  v=-S(nb[2],nb[3],nb[0],nb[1],1-sd,D-1,-B,-ao,pl+1,0 if x[1] else nc+1,tp+1)
  if v>best:best=v;bestm=x
  if v>ao:ao=v
  if ao>=B:break
 fl=0
 if best<=A:fl=2
 elif best>=B:fl=1
 TT[k]=(D,best,fl,bestm)
 return best
def RT(a,b,c,d,sd,nc,tp):
 mv=G(a,b,c,d,sd)
 if len(mv)==1:return mv[0],0
 mv.sort(key=lambda x:(x[1].bit_count(),x[2]),reverse=True)
 best=mv[0];bs=-M;D=1
 while D<26:
  N[0]=0
  try:
   A=-M;cur=None;cb=-M
   for x in mv:
    nb=ap(a,b,c,d,x)
    v=-S(nb[2],nb[3],nb[0],nb[1],1-sd,D-1,-M,-A,1,0 if x[1] else nc+1,tp+1)
    if v>cb:cb=v;cur=x
    if v>A:A=v
   best=cur;bs=cb;D+=1
  except StopIteration:break
 return best,bs
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:18080')
p=U.split('://',1)[1];h,po=(p.split('/',1)[0].split(':')+['80'])[:2]
cn=H.HTTPConnection(h,int(po))
def Z(a,b):
 cn.request('POST',a,json.dumps(b))
 return json.loads(cn.getresponse().read())
def Y(s):
 t=s.split();B=[0]*4
 for i,ch in enumerate(t[0]):
  v='bBwW'.find(ch)
  if v>=0:B[v]|=1<<i
 sd=t[1]!='b'
 if sd:B[0],B[1],B[2],B[3]=B[2],B[3],B[0],B[1]
 return B[0],B[1],B[2],B[3],sd,int(t[2])
while 1:
 g=Z('/game',{})
 if g.get('status')=='done':break
 n=g['game']
 while g.get('status')=='your_move':
  a,b,c,d,sd,nc=Y(g['position'])
  m,sc=RT(a,b,c,d,sd,nc,g['plies'])
  if sc<=-M+100:
   g=Z('/resign',{'game':n});break
  g=Z('/move',{'game':n,'move':''.join(NM[s] for s in m[0])})
 print(n,g.get('outcome'),g.get('opponent_rating'),g.get('colour'))
