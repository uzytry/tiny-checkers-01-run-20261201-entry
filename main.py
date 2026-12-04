import json,os,urllib.request as U
M=2**32-1;I=10**6
a=0xE0E0E0E;b=0xF0F0F0F0;c=b>>4;d=a*8
SD=[(a,3,b,4),(c,4,d,5),(a,-5,b,-4),(c,-4,d,-3)]
def sh(x,T):a,b,c,e=T;return((x&a)<<b|(x&c)<<e)&M if b>0 else((x&a)>>-b|(x&c)>>-e)&M
S=[sh(1<<i//4,SD[i&3]).bit_length()-1 for i in range(128)]
MP=[100+[0,3,7,13,22,36,58,0][q>>2]+4*(6709248>>q&1)+5*(q<4)*(1+(q&1))for q in range(32)]
KV=[199-3*abs(2*(q&3)-3)-2*abs(2*(q>>2)-7)for q in range(32)]
VP=MP+KV+[-x for x in MP[::-1]]+[-x for x in KV]
Z=[hash((i,7))for i in range(169)]
def sm(x,K,s,e):u=2*s;k=x&K;return(sh(x,SD[u])|sh(x,SD[u+1])|sh(k,SD[2-u])|sh(k,SD[3-u]))&e
def evl(B,W,K,s,ev):
 e=M^(B|W)
 return(ev*(88+e.bit_count())//96+2*(sm(B,K,0,e).bit_count()-sm(W,K,1,e).bit_count()))*(1-2*s)
def df(a,q,kg,s,oc,th,tk,res,pa,K):
 z=0
 for d in(range(4)if kg else(2*s,2*s+1)):
  mid=S[q*4+d];land=S[mid*4+d]if~mid else-1
  if land<0 or oc>>land&1 or~th>>mid&1:continue
  z=1;t=tk|1<<mid
  if not kg and land>>2==7-7*s:
   p=a|land<<5|1024|t<<11|((t&K).bit_count()*2+t.bit_count())<<43;res.append((p,pa+(land,)))
  else:df(a,land,kg,s,oc&~t,th&~t,t,res,pa+(land,),K)
 if not z and tk:
  p=a|q<<5|tk<<11|((tk&K).bit_count()*2+tk.bit_count())<<43;res.append((p,pa))
def gc(us,th,K,s,wp):
 oc=us|th;res=[];m=us
 while m:l=m&-m;q=l.bit_length()-1;m^=l;df(q,q,K&l>0,s,oc^l,th,0,res,(q,),K)
 return res if wp else[p for p,_ in res]
def gq(us,th,K,s):
 e=M^(us|th);res=[]
 for d in range(4):
  t=sh(us*(d//2==s)or us&K,SD[d])&e
  while t:l=t&-t;to=l.bit_length()-1;t^=l;fr=S[to*4+3-d];res.append(fr|to<<5|((to>>2==7-7*s)&~(K>>fr&1))<<10)
 return res
TT={};NC=[0];BD=[0];K1=[0]*1024;HH=[0]*1024
def se(B,W,K,s,q,g,d,a,b,h,ev):
 NC[0]+=1;NC[0]>BD[0] and 1/0
 if q>=40:return 15-30*((ev>0)==(s<1))
 key=h^Z[129+q]*(q>23)
 ent=TT.get(key,0)
 if ent and ent>>19&127>=d:
  es=(ent&524287)-200000;fl=ent>>26&3
  if fl<1 or es>=b and fl<2 or es<=a and fl>1:return es
 us,th=(W,B)if s else(B,W);mv=gc(us,th,K,s,0)
 if d<=0 and not mv:return evl(B,W,K,s,ev)if sm(us,K,s,M^(B|W))else-100000
 mv=mv or gq(us,th,K,s)
 if not mv:return -100000
 if d<2 and not mv[0]>>11 and evl(B,W,K,s,ev)+200<=a:return evl(B,W,K,s,ev)
 d+=len(mv)<2
 mv.sort(key=lambda p:-((p>>43)*64+(p==ent>>28)*999+(p==K1[g])*32+HH[p&1023]//16))
 a0=a;bs=-I;o=s*64
 for i,p in enumerate(mv):
  cs=p>>11&M;fr=p&31;to=p>>5&31;fb=1<<fr;tb=1<<to;wk=K&fb>0;cr=p>>10&1
  oo=o+wk*32;o2=o+(wk|cr)*32
  nh=h^Z[128]^Z[oo+fr]^Z[o2+to];c=cs;nev=ev+VP[o2+to]-VP[oo+fr]
  while c:l=c&-c;cq=l.bit_length()-1;c^=l;ix=64-o+(K&l>0)*32+cq;nh^=Z[ix];nev-=VP[ix]
  nB,nW=(B&~cs,W^fb|tb)if s else(B^fb|tb,W&~cs);nK=K&~cs^fb*wk^tb*(wk|cr)
  nq=(q+1)*(not cs);rr=(d>2 and i>2 and not(cs|cr))*(1+(i>6))
  sc=-se(nB,nW,nK,s^1,nq,g+1,d-1-rr,-a-1 if i else-b,-a,nh,nev)
  if sc>a and(i or rr):sc=-se(nB,nW,nK,s^1,nq,g+1,d-1,-b,-a,nh,nev)
  sc-=(sc>99000)-(sc<-99000)
  if sc>bs:bs,bp=sc,p;a=max(a,sc)
  if a>=b:
   if not cs:K1[g]=p;HH[p&1023]+=d*d
   break
 TT[key]=bs+200000|d*(d>0)<<19|((bs>=b)+2*(bs<=a0))<<26|bp<<28
 return bs
def rt(B,W,K,s,q,g,bd):
 if g<5:TT.clear()
 us,th=(W,B)if s else(B,W)
 mv=gc(us,th,K,s,1)or[(p,(p&31,p>>5&31))for p in gq(us,th,K,s)]
 if len(mv)<2:return mv[0][1],0
 h=Z[128]*s;ev=0;m=B|W
 while m:l=m&-m;sq=l.bit_length()-1;m^=l;ix=(W&l>0)*64+(K&l>0)*32+sq;h^=Z[ix];ev+=VP[ix]
 NC[0]=0;BD[0]=bd;ph=dict(mv);pa,bs=mv[0][1],0
 for d in range(1,65):
  try:sc=se(B,W,K,s,q,0,d,-I,I,h,ev)
  except Exception:break
  bs=sc;pa=ph.get(TT[h^Z[129+q]*(q>23)]>>28,pa)
  if bs>99000:break
 return pa,bs
def po(pa,bo):return json.load(U.urlopen(os.getenv("MAKEFUN_ENV_URL")+pa,data=json.dumps(bo).encode()))
g=po("/game",{})
while g["status"]!="done":
 while g["status"]=="your_move":
  p,s,q=g["position"].split();B=W=K=0
  for i,ch in enumerate(p):bt=1<<i;B|=bt*(ch in'bB');W|=bt*(ch in'wW');K|=bt*(ch in'BW')
  pl=g["plies"];gm=g["game"]
  pc=(B|W).bit_count();bd=800+(130+9*pc)*(24+gm)*(400-pl)*(50-pc)//32000
  pa,sc=rt(B,W,K,s=='w',int(q),pl,bd)
  if sc<-550:g=po("/resign",{"game":gm});break
  g=po("/move",{"game":gm,"move":"".join(chr(97+y*2%8+y//4%2)+str(y//4+1)for y in pa)})
 g=po("/game",{})
