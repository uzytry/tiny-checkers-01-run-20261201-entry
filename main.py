import json,os,urllib.request as U
M=2**32-1;I=10**6
a=0xE0E0E0E;b=0xF0F0F0F0;c=b>>4;d=a*8
SD=[(a,3,b,4),(c,4,d,5),(a,-5,b,-4),(c,-4,d,-3)]
def sh(x,T):a,b,c,e=T;return((x&a)<<b|(x&c)<<e)&M if b>0 else(x&a)>>-b|(x&c)>>-e
S=[sh(1<<i//4,SD[i&3]).bit_length()-1 for i in range(128)]
MP=[100+b'\0\3\7\r\26$8\0'[q>>2]+4*(6709248>>q&1)+(q<4)*(5+5*(q&1))for q in range(32)]
KV=[199-3*abs(2*(q&3)-3)-2*abs(2*(q>>2)-7)for q in range(32)]
VP=MP+KV+[-x for x in MP[::-1]+KV]
Z=[hash((i,7))for i in range(169)]
def sm(x,K,s,e):u=2*s;k=x&K;return(sh(x,SD[u])|sh(x,SD[u+1])|sh(k,SD[2-u])|sh(k,SD[3-u]))&e
def evl(B,W,K,s,ev):e=M^B^W;return(ev*(88+e.bit_count())//96+2*(sm(B,K,0,e).bit_count()-sm(W,K,1,e).bit_count()))*(1-2*s)
def cv(t,K):return(t.bit_count()+(t&K).bit_count())<<43
def df(a,q,kg,s,oc,th,tk,res,pa,K):
 z=0
 for d in range(4)if kg else(2*s,2*s+1):
  mid=S[q*4+d];land=S[mid*4+d]if~mid else-1
  if land<0 or(oc>>land|~th>>mid)&1:continue
  z=1;t=tk|1<<mid
  if(land>>2==7-7*s)>kg:
   res.append((a|land<<5|1024|t<<11|cv(t,K),pa+(land,)))
  else:df(a,land,kg,s,oc&~t,th&~t,t,res,pa+(land,),K)
 if not z and tk:res.append((a|q<<5|tk<<11|cv(tk,K),pa))
def gn(B,W,K,s):
 us,th=(W,B)if s else(B,W);oc=us|th;res=[];m=us
 while m:l=m&-m;q=l.bit_length()-1;m^=l;df(q,q,K&l>0,s,oc^l,th,0,res,(q,),K)
 if res:return res
 e=M^oc
 for d in range(4):
  t=sh(us*(d//2==s)or us&K,SD[d])&e
  while t:l=t&-t;to=l.bit_length()-1;t^=l;fr=S[to*4+3-d];res.append((fr|to<<5|((to>>2==7-7*s)>K>>fr&1)<<10,(fr,to)))
 return res
TT={};NB=[0]*3;K1=[0]*1024;HH=K1[:]
def se(B,W,K,s,q,g,d,a,b,h,ev):
 NB[0]+=1;NB[0]>NB[1]and 1/0
 if q>=40:return 15-30*((ev>0)==(s<1))
 ent=TT.get(key:=h^Z[129+q]*(q>23),0)
 if ent and ent>>19&127>=d:
  es=(ent&524287)-200000;fl=ent>>26&3
  if fl<1 or(es>=b if fl<2 else es<=a):return es
 if not(mv:=[*dict(gn(B,W,K,s))]):return-100000
 if d<4 and mv[0]<2048:
  x=evl(B,W,K,s,ev)
  if x-90*d>=b or d<2 and x+200<=a or d<1:return x
 d+=len(mv)<2
 mv.sort(key=lambda p:-(p>>37+(p==ent>>28)*999+(p==K1[g])*32+HH[p&1023]>>4))
 a0=a;bs=-I;o=s*64
 for i,p in enumerate(mv):
  cs=p>>11&M;fr=p&31;to=p>>5&31;fb=1<<fr;tb=1<<to;wk=K&fb>0;cr=p>>10&1
  oo=o+wk*32;o2=o+(wk|cr)*32
  nh=h^Z[128]^Z[oo+fr]^Z[o2+to];c=cs;nev=ev+VP[o2+to]-VP[oo+fr]
  while c:l=c&-c;cq=l.bit_length()-1;c^=l;ix=64-o+(K&l>0)*32+cq;nh^=Z[ix];nev-=VP[ix]
  nB,nW=(B&~cs,W^fb|tb)if s else(B^fb|tb,W&~cs);nK=K&~cs^fb*wk^tb*(wk|cr)
  nq=(q+1)*(cs<1);rr=max(0,(d>2<i and cs|cr<1)*(1+(i>6))-(HH[p&1023]>1500))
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
 mv=gn(B,W,K,s)
 if len(mv)<2:return mv[0][1],0
 h=Z[128]*s;ev=0;m=B|W
 while m:l=m&-m;sq=l.bit_length()-1;m^=l;ix=(W&l>0)*64+(K&l>0)*32+sq;h^=Z[ix];ev+=VP[ix]
 NB[0]=0;NB[1]=bd;ph=dict(mv);pa=mv[0][1];bs=pv=ext=0
 for d in range(1,65):
  try:
   lo,hi=(pv-40,pv+40)if d>2 else(-I,I);sc=se(B,W,K,s,q,0,d,lo,hi,h,ev)
   if sc<=lo:sc=se(B,W,K,s,q,0,d,-I,hi,h,ev)
   elif sc>=hi:sc=se(B,W,K,s,q,0,d,lo,I,h,ev)
  except:break
  bs=sc;pa=ph.get(TT[h^Z[129+q]*(q>23)]>>28,pa)
  if bs>99000:break
  if d>1 and not ext and(pv-sc>70 or pv*sc<0):
   ext=1;NB[1]=NB[1]*17//10
  pv=sc
 return pa,bs
E=os.getenv("MAKEFUN_ENV_URL")
def po(pa,bo):return json.load(U.urlopen(E+pa,data=json.dumps(bo).encode()))
g=po("/game",{})
while"done"!=g["status"]:
 while"your_move"==g["status"]:
  p,s,q=g["position"].split();B=W=K=0;bt=1
  for ch in p:B|=bt*(ch in'bB');W|=bt*(ch in'wW');K|=bt*(ch in'BW');bt*=2
  pl=g["plies"];gm=g["game"];q=int(q)
  bd=min(max(1500,(375+25*(pc:=(B|W).bit_count()))*(24+gm)*(400-pl)*(56-pc)//48000),max(600,(10**7-NB[2])//(1520-55*gm-pl//2)))
  pa,sc=rt(B,W,K,s=='w',q,pl,bd);NB[2]+=NB[0]
  if sc<-550:g=po("/resign",{"game":gm});break
  g=po("/move",{"game":gm,"move":"".join(chr(97+y*2%8+y//4%2)+str(y//4+1)for y in pa)})
 g=po("/game",{})
