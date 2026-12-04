import urllib.request as u,json,os,sys
U=os.environ["MAKEFUN_ENV_URL"]
N=26000;M=100000
S=[];J=[];A=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);a=0
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+d;y=f+e
  if 0<=x<8 and 0<=y<8:
   t=x*4+(y>>1);S+=[t];a|=1<<t;z=x+d;w=y+e;J+=[z*4+(w>>1) if 0<=z<8 and 0<=w<8 else -1]
  else:S+=[-1];J+=[-1]
 A+=[a]
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Q=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
T={};K=[0]*256;H=[0]*2048;D=[0];L=[0];B=[0]
def E(b,w,k,s):
 a=c=0;m=b|w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if b>>q&1:v=1;z=q
  else:v=-1;z=31-q
  if k>>q&1:a+=v*200;c+=v*Q[z]
  else:a+=v*100;c+=v*P[z]
 v=a+c+int(a*(24-(b|w).bit_count())/96)
 return v*(1-2*s)
def V(o,q,g,i,v,t,n,O,c):
 a=0;z=q*4
 for d in i:
  l=J[z+d]
  if l<0 or v>>l&1:continue
  y=S[z+d]
  if t>>y&1==0:continue
  a=1;x=n|1<<y
  if g==0 and l>>2==c:O.append((o|l<<5|1024,x))
  else:V(o,l,g,i,v^1<<y,t^1<<y,x,O,c)
 if a==0 and n:O.append((o|q<<5,n))
 return a
def G(b,w,k,s):
 u=(b,w)[s];t=(w,b)[s];o=b|w;c=7-7*s;C=[];Z=[]
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=k>>q&1;i=(0,1,2,3) if g else((0,1),(2,3))[s]
  if t&A[q] and V(q,q,g,i,o^l,t,0,C,c):continue
  z=q*4
  for d in i:
   y=S[z+d]
   if y>=0 and o>>y&1==0:Z.append((q|y<<5|(1024 if g==0 and y>>2==c else 0),0))
 return(C,1) if C else(Z,0)
def Y(b,w,k,s,p,t):
 f=p&31;r=p>>5&31;c=p>>10&1;x=1<<f;z=1<<r
 if s==0:B2=b^x|z;W2=w&~t
 else:W2=w^x|z;B2=b&~t
 K2=k&~t
 if k>>f&1:K2^=x|z
 elif c:K2|=z
 return B2,W2,K2
def X(b,w,k,s,q,g,y,d,a,e):
 D[0]+=1
 if L[0] and D[0]>=L[0]:B[0]=1;return 0
 if q>=40:return 0
 h=(b,w,k,s);v=T.get(h) if g<400 else None;u=-1
 if d<0:d=0
 if v and v[0]>=d:
  f=v[1]
  if f>M-200:f-=y
  elif f<-M+200:f+=y
  if v[2]==1 or v[2]==2 and f>=e or v[2]==3 and f<=a:return f
  u=v[3]
 n,z=G(b,w,k,s)
 if not n:return -M+y
 if g>=400:return 0
 if y>=128 or d<=0 and z==0:return E(b,w,k,s)
 C=1<<30;O=[]
 for p,t in n:
  if p==u:o=6*C
  elif t:o=5*C+(t.bit_count()*4+(t&k).bit_count())*2+(p>>10&1)
  elif p>>10&1:o=4*C
  elif p==K[y*2]:o=3*C+1
  elif p==K[y*2+1]:o=3*C
  else:
   o=H[s*1024+(p&1023)]
   if o>C-1:o=C-1
  O.append((-o,p,t))
 O.sort();a0=a;bs=-M-1;bp=O[0][1]
 for _,p,t in O:
  B2,W2,K2=Y(b,w,k,s,p,t)
  v=-X(B2,W2,K2,s^1,0 if t else q+1,g+1,y+1,d-1,-e,-a)
  if B[0]:return 0
  if v>bs:bs=v;bp=p
  if v>a:a=v
  if a>=e:
   if t==0 and p>>10&1==0:
    if K[y*2]!=p:K[y*2+1]=K[y*2];K[y*2]=p
    H[s*1024+(p&1023)]+=d*d+1
   break
 f=bs
 if f>M-200:f+=y
 elif f<-M+200:f-=y
 T[h]=(d,f,3 if bs<=a0 else 2 if bs>=e else 1,bp)
 return bs
def R(b,w,k,s,q,g):
 n,z=G(b,w,k,s)
 if len(n)==1:return n
 O=n[:];F=n[0];D[0]=0
 for d in range(1,65):
  L[0]=0 if d==1 else N;B[0]=0;A=-M-1;W=[]
  for p,t in O:
   B2,W2,K2=Y(b,w,k,s,p,t)
   v=-X(B2,W2,K2,s^1,0 if t else q+1,g+1,1,d-1,-M-1,-A)
   if B[0]:break
   W.append((v,p,t))
   if v>A:A=v
  if B[0]:break
  W.sort(key=lambda x:-x[0]);O=[(p,t) for v,p,t in W];F=O[0]
  if W[0][0]>=M-200:break
 return[F]+[x for x in O if x!=F]
def i(n):return(ord(n[1])-49)*4+((ord(n[0])-97)>>1)
def m(v):
 f=i(v[:2]);t=i(v[-2:]);k=0
 for j in range(2,len(v),2):
  a=v[j-2:j];b=v[j:j+2]
  if abs(ord(b[1])-ord(a[1]))==2:k|=1<<i(chr((ord(a[0])+ord(b[0]))//2)+chr((ord(a[1])+ord(b[1]))//2))
 return f,t,k
def o(p):
 z=p.split();b=w=k=0
 for j,c in enumerate(z[0]):
  if c!='.':
   x=1<<j
   if c in'bB':b|=x
   else:w|=x
   if c.isupper():k|=x
 return b,w,k,z[1]=='w',int(z[2])
def p(t,d):
 r=u.Request(U+t,data=json.dumps(d).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:return{"_":1}
def C(g):
 b,w,k,s,q=o(g["position"]);l={m(v):v for v in g["legal_moves"]}
 O=[x for x in[l.get((p&31,p>>5&31,t)) for p,t in R(b,w,k,s,q,g.get("plies",0))] if x]
 return O or list(g["legal_moves"])
while 1:
 g=p("/game",{})
 if"_"in g:sys.exit(g["_"])
 if g["status"]=="done":break
 while g["status"]=="your_move":
  for v in C(g):
   h=p("/move",{"game":g["game"],"move":v})
   if"_"not in h:g=h;break
  else:g=p("/resign",{"game":g["game"]})
