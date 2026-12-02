import json,os,urllib.request as U
M=2**32-1
a=0xE0E0E0E;b=0xF0F0F0F0;c=b>>4;d=a*8
SD=[(a,3,b,4),(c,4,d,5),(a,-5,b,-4),(c,-4,d,-3)]
RD=[(d,-3,c,-4),(b,-4,a,-5),(d,5,c,4),(b,4,a,3)]
def sh(x,T):a,b,c,e=T;return(((x&a)<<b|(x&c)<<e)if b>0 else((x&a)>>-b|(x&c)>>-e))&M
S=[sh(1<<i//4,SD[i&3]).bit_length()-1 for i in range(128)]
MP,KV=zip(*[(100+[0,3,7,13,22,36,58,0][q>>2]+4*(6709248>>q&1)+10*(q in(1,3))+5*(q==2),199-3*abs(2*(q&3)-3)-2*abs(2*(q>>2)-7))for q in range(32)])
Z=[hash((i,7))for i in range(169)]
def cp(us,th,K,s):
 e=M^(us|th);at=0
 for d in range(4):
  v=sh(us*(d//2==s)or us&K,SD[d])&th
  if v:at|=sh(v&sh(sh(v,SD[d])&e,RD[d]),RD[d])
 return at
def df(a,q,kg,s,oc,th,tk,res,pa):
 z=0
 for d in(range(4)if kg else(2*s,2*s+1)):
  mid=S[q*4+d];land=S[mid*4+d]if mid>=0 else-1
  if land<0 or oc>>land&1 or~th>>mid&1:continue
  z=1;t=tk|1<<mid
  if not kg and(land>>2)+7*s==7:
   p=a|land<<5|1024|t<<11;res.append((p,pa+(land,))if pa else p)
  else:df(a,land,kg,s,oc&~t,th&~t,t,res,pa+(land,)if pa else 0)
 if not z and tk:
  p=a|q<<5|tk<<11;res.append((p,pa)if pa else p)
def gc(us,th,K,s,at,wp):
 oc=us|th;res=[];m=at
 while m:l=m&-m;q=l.bit_length()-1;m^=l;df(q,q,K>>q&1,s,oc^l,th,0,res,(q,)if wp else 0)
 return res
def gq(us,th,K,s):
 e=M^(us|th);res=[]
 for d in range(4):
  t=sh(us*(d//2==s)or us&K,SD[d])&e
  while t:l=t&-t;to=l.bit_length()-1;t^=l;fr=S[to*4+3-d];res.append(fr|to<<5|(((to>>2)+7*s==7)&~(K>>fr&1))<<10)
 return res
TT={};NC=[0];BD=[0];RB=[0];K1=[0]*1024
def se(B,W,K,s,q,g,d,a,b,r,h):
 NC[0]+=1
 if NC[0]>BD[0]:raise StopIteration
 if q>=40:return 0
 key=h^Z[129+q]*(q>23)
 ent=TT.get(key,0)
 if ent and ent>>19&127>=d:
  es=(ent&524287)-200000;fl=ent>>26&3
  if fl<1 or es>=b and fl<2 or es<=a and fl>1:return es
 us,th=(W,B)if s else(B,W);at=cp(us,th,K,s)
 if d<=0 and not at:
  if not gq(us,th,K,s):return -100000
  pos=0;m=B|W;e=M^m
  while m:l=m&-m;sq=l.bit_length()-1;m^=l;sg=(B>>sq&1)*2-1;pos+=sg*(KV[sq]if K>>sq&1 else MP[sq^31*(sg<0)])
  mob=((sh(B,SD[0])|sh(B,SD[1]))&e).bit_count()-((sh(W,SD[2])|sh(W,SD[3]))&e).bit_count()
  return(pos*(120-(B|W).bit_count())//96+2*mob)*(1-2*s)
 mv=gc(us,th,K,s,at,0)if at else gq(us,th,K,s)
 if not mv:return -100000
 d+=len(mv)<2
 mv.sort(key=lambda p:-((p>>11).bit_count()+(p==ent>>28)*99+(p==K1[g])))
 a0=a;bs=-10**6;o=s*64
 for i,p in enumerate(mv):
  cs=p>>11;fr=p&31;to=p>>5&31;fb=1<<fr;tb=1<<to;wk=K>>fr&1;cr=p>>10&1
  nh=h^Z[128]^Z[o+wk*32+fr]^Z[o+(wk|cr)*32+to];c=cs
  while c:l=c&-c;cq=l.bit_length()-1;c^=l;nh^=Z[64-o+(K>>cq&1)*32+cq]
  nB=B&~cs if s else B^fb|tb;nW=W^fb|tb if s else W&~cs;nK=K&~cs^(fb|tb)*wk|tb*cr
  nq=(q+1)*(not cs);rr=d>2 and i>2 and not(cs or cr)
  sc=-se(nB,nW,nK,s^1,nq,g+1,d-1-rr,-a-1 if i else-b,-a,1,nh)
  if sc>a and(i or rr):sc=-se(nB,nW,nK,s^1,nq,g+1,d-1,-b,-a,1,nh)
  sc-=(sc>99000)-(sc<-99000)
  if sc>bs:bs,bp=sc,p;a=max(a,sc)
  if a>=b:
   if not cs:K1[g]=p
   break
 if r==0:RB[0]=bp
 TT[key]=bs+200000|d*(d>0)<<19|((bs>=b)+2*(bs<=a0))<<26|bp<<28
 return bs
def rt(B,W,K,s,q,g,bd):
 us,th=(W,B)if s else(B,W);at=cp(us,th,K,s)
 mv=gc(us,th,K,s,at,1)if at else[(p,(p&31,p>>5&31))for p in gq(us,th,K,s)]
 if len(mv)<2:return mv[0][1],0
 if g<5:TT.clear()
 h=Z[128]*s;m=B|W
 while m:l=m&-m;sq=l.bit_length()-1;m^=l;h^=Z[(W>>sq&1)*64+(K>>sq&1)*32+sq]
 NC[0]=0;BD[0]=bd;ph=dict(mv);pa,bs=mv[0][1],0
 for d in range(1,65):
  try:sc=se(B,W,K,s,q,g,d,-10**6,10**6,0,h)
  except StopIteration:break
  bs=sc;pa=ph.get(RB[0],pa)
  if bs>99000:break
 return pa,bs
def po(pa,bo):return json.load(U.urlopen(U.Request(os.getenv("MAKEFUN_ENV_URL")+pa,data=json.dumps(bo).encode())))
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p,s,q=g["position"].split();B=W=K=0
  for i,ch in enumerate(p):bt=1<<i;B|=bt*(ch in'bB');W|=bt*(ch in'wW');K|=bt*(ch in'BW')
  pl=g["plies"];gm=g["game"]
  pc=(B|W).bit_count();bd=max(1500,(3050+190*pc)*(24+gm)*(300-pl)*(48-pc)//230400)
  pa,sc=rt(B,W,K,s=='w',int(q),pl,bd)
  if sc<-550:g=po("/resign",{"game":gm});break
  g=po("/move",{"game":gm,"move":"".join(chr(97+y*2%8+y//4%2)+str(y//4+1)for y in pa)})
