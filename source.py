import json,os,time,bisect,urllib.request as U
from itertools import combinations
from collections import deque
from heapq import heappush as HP,heappop as HO
V=os.getenv("MAKEFUN_ENV_URL")
F=10**9
EV=0x0F0F0F0F;OD=EV<<4;F0=0x01010101;F7=F0<<7;FL=0xFFFFFFFF
SF=(lambda m:((m&EV&~F0)<<3|(m&OD)<<4)&FL,lambda m:((m&EV)<<4|(m&OD&~F7)<<5)&FL,lambda m:((m&EV&~F0)>>5|(m&OD)>>4),lambda m:((m&EV)>>4|(m&OD&~F7)>>3))
ST=[];JP=[]
for q in range(32):
 for d in range(4):
  m=SF[d](1<<q);x=m.bit_length()-1 if m else-1;ST.append(x)
  m=SF[d](1<<x) if x>=0 else 0;JP.append(m.bit_length()-1 if m else-1)
RM=[sum(1<<i for i in range(32)if i//4==r)for r in range(8)]
BR=(1<<1)|(1<<3);BRW=(1<<28)|(1<<30);CE=sum(1<<i for i in(9,10,13,14,17,18,21,22));ED=sum(1<<i for i in(0,7,8,15,16,23,24,31));DC=(1<<3)|(1<<7);DCW=(1<<28)|(1<<24)
WMG=[101, 114, 28, 9, 11, 3, -9, -2, 10, 10, 3, -5, -3, 1, -1, 7]
WEG=[66, 87, -4, 1, -6, -3, 0, 10, 17, 6, -3, 15, -4, 8, 4, 2]
WT=[[WMG[i]*p+WEG[i]*(24-p)for i in range(16)]for p in range(25)]
def E(b,w,k):
 bm=b&~k;bk=b&k;wm=w&~k;wk=w&k;e=~(b|w)&FL;W=WT[min(24,b.bit_count()+w.bit_count())]
 e1=bm&EV;o1=bm&OD;mbm=(((e1&~F0)<<3|(o1<<4))&FL)|(((e1<<4)|((o1&~F7)<<5))&FL)
 e2=wm&EV;o2=wm&OD;mwm=(((e2&~F0)>>5)|(o2>>4))|((e2>>4)|((o2&~F7)>>3))
 e3=bk&EV;o3=bk&OD;mkb=((((e3&~F0)<<3|(o3<<4))&FL)|(((e3<<4)|((o3&~F7)<<5))&FL)|(((e3&~F0)>>5)|(o3>>4))|((e3>>4)|((o3&~F7)>>3)))&e
 e4=wk&EV;o4=wk&OD;mkw=((((e4&~F0)<<3|(o4<<4))&FL)|(((e4<<4)|((o4&~F7)<<5))&FL)|(((e4&~F0)>>5)|(o4>>4))|((e4>>4)|((o4&~F7)>>3)))&e
 s=(W[0]*(bm.bit_count()-wm.bit_count())+W[1]*(bk.bit_count()-wk.bit_count())
 +W[2]*((bm&RM[0]).bit_count()-(wm&RM[7]).bit_count())+W[3]*((bm&RM[1]).bit_count()-(wm&RM[6]).bit_count())
 +W[4]*((bm&RM[2]).bit_count()-(wm&RM[5]).bit_count())+W[5]*((bm&RM[3]).bit_count()-(wm&RM[4]).bit_count())
 +W[6]*((bm&RM[4]).bit_count()-(wm&RM[3]).bit_count())+W[7]*((bm&RM[5]).bit_count()-(wm&RM[2]).bit_count())
 +W[8]*((bm&RM[6]).bit_count()-(wm&RM[1]).bit_count())
 +W[9]*((bm&BR).bit_count()-(wm&BRW).bit_count())+W[10]*((bm&CE).bit_count()-(wm&CE).bit_count())
 +W[11]*((bk&CE).bit_count()-(wk&CE).bit_count())+W[12]*((bk&ED).bit_count()-(wk&ED).bit_count())
 +W[13]*((bk&DC).bit_count()-(wk&DCW).bit_count())+W[14]*((mbm&e).bit_count()-(mwm&e).bit_count())
 +W[15]*(mkb.bit_count()-mkw.bit_count()))//24
 mb=bm.bit_count()*10+bk.bit_count()*13;mw=wm.bit_count()*10+wk.bit_count()*13
 return s+(18*(mb-mw)*24//(mb+mw)if mb+mw else 0)
EV2=lambda b,w,k,s:(E(b,w,k)if s==0 else-E(b,w,k))+5
PK=lambda f,t,c,cr,pb,cn:f|(t<<5)|(c<<10)|(cr<<42)|pb|(cn<<103)
def G(b,w,k,s,qo=0):
 us,tm=(b,w) if s==0 else(w,b);oc=b|w;fi=2*s;cw=(0xF0000000,0xF)[s];out=[];ap=out.append
 for src,ds,kg in((us&~k,(fi,fi+1),0),(us&k,(0,1,2,3),1)):
  for d in ds:
   ld=SF[d](SF[d](src)&tm)&~oc&FL;iv=SF[3-d]
   while ld:
    lb=ld&-ld;ld^=lb;la=lb.bit_length()-1;mi=iv(lb).bit_length()-1;fr=iv(1<<mi).bit_length()-1
    if not kg and(cw>>la)&1:ap(PK(fr,la,1<<mi,1,la<<43,1))
    else:H(fr,la,kg,ds,oc&~((1<<fr)|(1<<mi)),tm&~(1<<mi),1<<mi,cw,out,la<<43,1)
 if out or qo:return out
 for src,ds,im in((us&~k,(fi,fi+1),1),(us&k,(0,1,2,3),0)):
  for d in ds:
   tg=SF[d](src)&~oc&FL;iv=SF[3-d]
   while tg:
    lb=tg&-tg;tg^=lb;to=lb.bit_length()-1;fr=iv(lb).bit_length()-1
    ap(PK(fr,to,0,(cw>>to)&1 if im else 0,to<<43,1))
 return out
def H(st,sq,kg,ds,oc,tm,tk,cw,out,pb,cn):
 aj=0;ap=out.append
 for d in ds:
  la=JP[sq*4+d]
  if la<0 or(oc>>la)&1:continue
  mi=ST[sq*4+d]
  if not(tm>>mi)&1:continue
  aj=1;t=tk|(1<<mi);pb2=pb|(la<<(43+5*cn))
  if not kg and(cw>>la)&1:ap(PK(st,la,t,1,pb2,cn+1))
  else:H(st,la,kg,ds,oc&~(1<<mi),tm&~(1<<mi),t,cw,out,pb2,cn+1)
 if not aj and tk:ap(PK(st,sq,tk,0,pb,cn))
def A(b,w,k,s,mv):
 cp=mv>>10&0xFFFFFFFF;bf=1<<(mv&31);bt=1<<((mv>>5)&31)
 if s==0:nb,nw=(b&~bf)|bt,w&~cp
 else:nb,nw=b&~cp,(w&~bf)|bt
 nk=k&~(cp|bf)
 if(k&bf)or(mv>>42)&1:nk|=bt
 return nb,nw,nk,cp
N=0;HD=1;TT={};TTON=1;CUT=1;HIS={};CUM=0.0;GCUM=0.0;NCUM=0;NGCUM=0
def _K(b,w,k,s):return b|(w<<32)|(k<<64)|(s<<96)
def _cf(b,w,k):return((b&k).bit_count(),(b&~k).bit_count(),(w&k).bit_count(),(w&~k).bit_count())
def _bd(sl):
 for sp in sl:
  sp=sp[0]+sp[1]
  def rc(i,pool,b,w,k):
   if i>3:yield b,w,k;return
   for c in combinations(pool,sp[i]):
    B=sum(1<<x for x in c)
    yield from rc(i+1,[x for x in pool if x not in c],*((b|B,w,k|B),(b|B,w,k),(b,w|B,k|B),(b,w|B,k))[i])
  yield from rc(0,range(32),0,0,0)
def _t4(b,w,k,s):
 e=T4R.get(_cf(b,w,k))
 if e is None:return None
 ks,vs=e;key=_K(b,w,k,s);i=bisect.bisect_left(ks,key)
 if i<len(ks)and ks[i]==key:return vs[i]
 return None
def _sv(boards):
 st={}
 for b,w,k in boards:
  z=_K(b,w,k,0);st[z]=len(st);st[z|1<<96]=len(st)
 n=len(st);rv=[[]for _ in range(n)];nd=[0]*n;mx=[0]*n;D=[0]*n;hp=[];iL=[]
 for key,i in st.items():
  s=(key>>96)&1;b=key&FL;w=(key>>32)&FL;k=(key>>64)&FL;ms=G(b,w,k,s)
  if not ms:D[i]=-1;iL.append(i);continue
  cnt=0;m=0;bw=None
  for mv in ms:
   nb,nw,nk,cp=A(b,w,k,s,mv);j=st.get(_K(nb,nw,nk,s^1))
   if j is not None:rv[j].append(i);cnt+=1
   else:
    v=_t4(nb,nw,nk,s^1)
    if v is None:cnt+=1
    elif v>0:m=max(m,v)
    elif bw is None or-v+1<bw:bw=-v+1
  nd[i]=cnt if bw is None else-1;mx[i]=m
  if bw is not None:HP(hp,(bw,i))
  elif not cnt:D[i]=-(m+2);iL.append(i)
 def pL(j):
  for i in rv[j]:
   if not D[i]:HP(hp,(-D[j],i))
 for j in iL:pL(j)
 while hp:
  dc_,j=HO(hp)
  if D[j]:continue
  D[j]=dc_+1
  for i in rv[j]:
   if D[i]:continue
   if dc_>mx[i]:mx[i]=dc_
   nd[i]-=1
   if not nd[i]:D[i]=-(mx[i]+2);pL(i)
 return{key:(D[i]-1 if D[i]>0 else D[i]+1)for key,i in st.items()if D[i]}
def _reg(out):
 gr={}
 for key,v in out.items():
  b=key&FL;w=(key>>32)&FL;k=(key>>64)&FL
  gr.setdefault(_cf(b,w,k),[]).append((key,v))
 for cfg,lst in gr.items():
  lst.sort();T4R[cfg]=([x[0]for x in lst],[x[1]for x in lst])
def _spc(nm):
 n=int(nm);o=((n//1000,n//100%10),(n//10%10,n%10));return[o]if o[0]==o[1]else[o,(o[1],o[0])]
T4R={};_reg(_sv(_bd([((a,b),(c,n-a-b-c))for n in range(4)for a in range(n+1)for b in range(n-a+1)for c in range(n-a-b+1)])))
for _nm,_est in zip('3010,2020,2110,2011,1210,1111,3020,3001,2101'.split(','),[28,17,73,60,73,63,440,27,81]):
 _reg(_sv(_bd(_spc(_nm))))
def S(b,w,k,s,q,d,a,be,p):
 global N;N+=1
 if N>HD:1/0
 if q>=40:return 0
 t=_t4(b,w,k,s)
 if t and q+abs(t)<=40:return 100000-abs(t) if t>0 else abs(t)-100000
 if d<=0:
  if p>28:return EV2(b,w,k,s)
  cs=G(b,w,k,s,1)
  if not cs:
   us=b if s==0 else w;em=~(b|w)&FL;fi=2*s
   if not(SF[fi](us)|SF[fi+1](us)|SF[fi^2](us&k)|SF[fi^3](us&k))&em:return-100000+p
   return EV2(b,w,k,s)
  bs=-F;aa=a
  for mv in cs:
   nb,nw,nk,cp=A(b,w,k,s,mv);v=-S(nb,nw,nk,s^1,0,d-1,-be,-aa,p+1)
   if v>bs:bs=v
   if v>aa:aa=v
   if aa>=be:break
  return bs
 hm=None
 if TTON:
  en=TT.get(b|(w<<32)|(k<<64)|(s<<96))
  if en:
   ed,fl,sv,hm=en
   if CUT and ed>=d and q+ed<40:
    if fl==0 or(fl==1 and sv>=be)or(fl==2 and sv<=a):return sv
 ms=G(b,w,k,s)
 if not ms:return-100000+p
 if hm is None and d>=4:d-=1
 if ms[0]>>10&(1<<33)-1:ms.sort(key=lambda mv:(mv>>10&(1<<33)-1).bit_count(),reverse=True)
 else:ms.sort(key=lambda mv:HIS.get((mv&1023)|(s<<10),0),reverse=True)
 if hm in ms:ms.remove(hm);ms.insert(0,hm)
 bs,bm=-F,ms[0];aa=a;fst=1;mi=0
 for mv in ms:
  nb,nw,nk,cp=A(b,w,k,s,mv)
  rd=d-1-(1 if d>=3 and not cp and mi>=3 else 0)
  if fst:v=-S(nb,nw,nk,s^1,0 if cp else q+1,rd,-be,-aa,p+1)
  else:
   v=-S(nb,nw,nk,s^1,0 if cp else q+1,rd,-aa-1,-aa,p+1)
   if v>aa and rd<d-1:v=-S(nb,nw,nk,s^1,0 if cp else q+1,d-1,-aa-1,-aa,p+1)
   if aa<v<be:v=-S(nb,nw,nk,s^1,0 if cp else q+1,d-1,-be,-aa,p+1)
  fst=0;mi+=1
  if v>bs:bs,bm=v,mv
  if v>aa:
   aa=v
   if aa>=be:
    if not cp:HIS[(mv&1023)|(s<<10)]=HIS.get((mv&1023)|(s<<10),0)+d*d
    break
 if TTON:TT[b|(w<<32)|(k<<64)|(s<<96)]=(d if q+d<40 else-1,1 if bs>=be else 2 if bs<=a else 0,bs,bm)
 return bs
def CH(pos):
 global N,HD,CUM,GCUM,NCUM,NGCUM
 TT.clear();HIS.clear()
 if PL<=1:GCUM=0.0;NGCUM=0
 t0=time.time()
 pt=pos.split();b=w=k=0
 for i,c in enumerate(pt[0]):
  z=1<<i
  if c in"bB":b|=z
  elif c in"wW":w|=z
  if c.isupper():k|=z
 s=pt[1]!="b";q=int(pt[2]);ms=G(b,w,k,s)
 def dc(mv):
  n=(mv>>103)&15;return "".join("abcdefgh"[((x&3)<<1)|((x>>2)&1)]+str(x//4+1) for x in[mv&31]+[(mv>>(43+5*i))&31 for i in range(n)])
 if (b|w).bit_count()<=5:
  t=_t4(b,w,k,s)
  if t and t>0:
   bk=None
   for mv in ms:
    nb,nw,nk,cp=A(b,w,k,s,mv);tc=_t4(nb,nw,nk,s^1)
    if tc is not None and tc<1:
     kk=((0 if cp else q+1)+abs(tc)>40,abs(tc))
     if bk is None or kk<bk[0]:bk=(kk,mv)
   if bk:return dc(bk[1])
 if len(ms)==1:return dc(ms[0])
 pc=b.bit_count()+w.bit_count();z=(pc<=16)+(pc<=10)
 bg=(1.071e4,1.53e4,2.754e4)[z]*((.55 if PL>=60 else .75 if PL>=40 else 1)*(.85 if GM>=13 else 1))*min(1,max(.18,(1.95e7-NCUM)/max(8.2e5,(25-GM)*8.2e5)))*(1 if NGCUM<9.4e5 else .35 if NGCUM<1.29e6 else .15)*(.3 if CUM>330 else 1);HD=bg*1.5;bm=ms[0];N=0
 for dp in range(1,30):
  if dp>1 and N>0.4*HD:break
  try:
   a=-F
   for mv in ms:
    nb,nw,nk,cp=A(b,w,k,s,mv)
    v=-S(nb,nw,nk,s^1,0 if cp else q+1,dp-1,-F,-a,1)
    if v>a:a,bm=v,mv
  except:break
  ms.remove(bm);ms.insert(0,bm)
 _e=time.time()-t0;CUM+=_e;GCUM+=_e;NCUM+=N;NGCUM+=N
 return dc(bm)
def post(p,bd):return json.load(U.urlopen(U.Request(V+p,data=json.dumps(bd).encode(),headers={"content-type":"application/json"})))
GM=0;PL=0
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 GM+=1;PL=0
 while g["status"]=="your_move":
  PL+=1
  g=post("/move",{"game":g["game"],"move":CH(g["position"])})