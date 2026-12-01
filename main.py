import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
N=[chr(97+(i%4)*2+i//4%2)+str(i//4+1)for i in range(32)]
S=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;s=[];j=[]
 for dr in(-1,1):
  for df in(-1,1):
   a=r+dr;c=f+df
   if 0<=a<8 and 0<=c<8:
    d=a*4+(c-a%2)//2;s.append((d,dr))
    x=r+2*dr;y=f+2*df
    if 0<=x<8 and 0<=y<8:j.append((d,x*4+(y-x%2)//2))
 S.append(s);J.append(j)
MID={(i,d):m for i in range(32)for m,d in J[i]}
TT={};KI={};HI={}
NOD=0;LIM=12000
class AB(Exception):pass
def gen(b,sd):
 me='bB'if sd=='b'else'wW';fo='wW'if sd=='b'else'bB';fw=1 if sd=='b'else-1;c=[]
 for i,p in enumerate(b):
  if p in me:_cp(b,i,p,fo,fw,[i],c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p in me:
   for d,dr in S[i]:
    if b[d]=='.'and(p.isupper()or dr==fw):m.append((i,d))
 return m
def _cp(b,i,p,fo,fw,pa,out):
 r=i//4;k=p.isupper();g=0
 for m,d in J[i]:
  if b[m]in fo and b[d]=='.'and(k or d//4-r==2*fw):
   g=1;v=b[m];b[i]='.';b[m]='.'
   cr=(p=='b'and d//4==7)or(p=='w'and d//4==0)
   q=p.upper()if cr else p;b[d]=q
   if cr:out.append(tuple(pa+[d]))
   else:_cp(b,d,q,fo,fw,pa+[d],out)
   b[d]='.';b[m]=v;b[i]=p
 if not g and len(pa)>1:out.append(tuple(pa))
def ap(b,m):
 n=b[:];p=n[m[0]];n[m[0]]='.'
 for a,c in zip(m,m[1:]):
  if abs(c//4-a//4)==2:n[MID[(a,c)]]='.'
 n[m[-1]]=p.upper()if(p=='b'and m[-1]//4==7)or(p=='w'and m[-1]//4==0)else p
 return n
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p=='.':continue
  r=i//4;bl=p in'bB';fw=1 if bl else-1
  if p.islower():
   s+=(100+6*(r if bl else 7-r)+(8 if(r==0 if bl else r==7)else 0)+(4 if(i in(0,3)if bl else i in(28,31))else 0))*(1 if bl else-1)
  else:s+=150 if bl else-150
  for d,dr in S[i]:
   if b[d]=='.'and(p.isupper()or dr==fw):s+=2 if bl else-2
 return s
def order(ms,b,ttm,dep):
 def k(m):
  v=0
  for a,c in zip(m,m[1:]):
   if abs(c//4-a//4)==2:
    x=b[MID[(a,c)]];v+=150 if x.isupper()else 100
  return(0 if m==ttm else 1,-v,0 if m in KI.get(dep,())else 1,-HI.get(m,0))
 return sorted(ms,key=k)
def q(b,sd,al,be):
 global NOD
 NOD+=1
 if NOD>LIM:raise AB
 c=1 if sd=='b'else-1;st=c*ev(b)
 if st>=be:return be
 if st>al:al=st
 o='w'if sd=='b'else'b'
 for m in gen(b,sd):
  if abs(m[1]//4-m[0]//4)==2:
   v=-q(ap(b,m),o,-be,-al)
   if v>al:al=v
   if al>=be:return be
 return al
def srch(b,sd,dep,al,be,pl):
 global NOD
 NOD+=1
 if NOD>LIM:raise AB
 key=''.join(b)+sd;e=TT.get(key)
 if e and e[0]>=dep:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 if dep==0:return q(b,sd,al,be)
 o='w'if sd=='b'else'b'
 ms=gen(b,sd)
 if not ms:return-100000+pl
 ttm=e[3]if e else None;best=-10**9;bm=None;fl=2
 for m in order(ms,b,ttm,pl):
  v=-srch(ap(b,m),o,dep-1,-be,-al,pl+1)
  if v>best:best=v;bm=m
  if best>al:al=best;fl=0
  if al>=be:
   fl=1
   if len(m)==2 and abs(m[1]//4-m[0]//4)!=2:
    KI.setdefault(pl,[]);KI[pl]=([m]+KI[pl])[:2];HI[m]=HI.get(m,0)+dep*dep
   break
 TT[key]=(dep,best,fl,bm)
 return best
def root(b,sd):
 global NOD
 ms=gen(b,sd)
 if len(ms)==1:return ms[0]
 bm=ms[0];NOD=0;o='w'if sd=='b'else'b'
 for dep in range(1,40):
  try:
   al=-10**9;nb=bm
   for m in order(ms,b,bm,0):
    v=-srch(ap(b,m),o,dep-1,-10**9,-al,1)
    if v>al:al=v;nb=m
   bm=nb
  except AB:break
  if NOD>LIM:break
 return bm
def post(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+str(e.code))
if __name__=='__main__':
 while True:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   pos=g['position'].split();b=list(pos[0]);sd=pos[1]
   m=root(b,sd)
   g=post('/move',{'game':g['game'],'move':''.join(N[i]for i in m)})
  print(f"game {g['game']}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
 print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L",file=sys.stderr)
