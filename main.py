import pygame,sys,math,random,os,array
pygame.mixer.pre_init(22050,-16,1,512);pygame.init()
sc=pygame.display.set_mode((0,0));W,H=sc.get_size();clk=pygame.time.Clock()
MOB=hasattr(sys,'getandroidapilevel')or'ANDROID_ARGUMENT'in os.environ or sys.platform in('ios','android')
WH,BL,RD,YL,OR,CY,GR,LG,PR,GN,DR,BU,DK,PK=(255,255,255),(20,20,25),(230,60,60),(255,210,50),(255,130,40),(60,210,255),(70,70,80),(150,150,165),(180,60,230),(60,200,90),(180,30,50),(60,130,255),(35,35,45),(255,100,180)
bfnt,fnt,sfnt,tfnt=pygame.font.SysFont(None,80),pygame.font.SysFont(None,44),pygame.font.SysFont(None,32),pygame.font.SysFont(None,24)

def gsnd(f1,f2,dur,vol=0.25,ns=False):
 try:
  n=int(22050*dur);buf=array.array('h',[0]*n)
  for i in range(n):
   t=i/22050;f=f1+(f2-f1)*(i/n)
   v=random.uniform(-1,1)if ns else(1.0 if math.sin(2*math.pi*f*t)>0 else-1.0)
   buf[i]=int(v*32767*vol*(1-i/n))
  return pygame.mixer.Sound(buffer=buf)
 except:return None

SND={'s':gsnd(650,180,0.08,0.18),'h':gsnd(220,90,0.06,0.15,True),'k':gsnd(160,35,0.22,0.3,True),'p':gsnd(440,880,0.14,0.22),'d':gsnd(300,700,0.1,0.2),'x':gsnd(120,25,0.35,0.35,True),'u':gsnd(200,900,0.3,0.25)}
def psnd(k):
 if SND.get(k):SND[k].play()

try:bst=int(open("save.txt").read())
except:bst=0
def sv():
 try:open("save.txt","w").write(str(bst))
 except:pass

px,py,pr,hp,mhp=W//2,H//2,25,5,5
dt,dcd,ddx,ddy,trail=0,0,1.0,0.0,[]
def iw():return[["PISTOL",12,22,1.0,8,[0],YL,1,1,1,1,0],["SHOTGUN",38,19,1.0,6,[-0.22,-0.11,0,0.11,0.22],OR,1,1,1,0,100],["SMG",5,26,0.6,5,[-0.08,0,0.08],CY,1,1,1,0,200],["PLASMA",22,17,3.5,14,[0],PR,1,1,1,0,350],["ROCKET",45,14,5.0,11,[0],RD,1,1,1,0,500],["TESLA",16,28,1.8,7,[0],BU,1,1,1,0,650]]
WP=iw();PL=[1,1,1];cw,xp,st_g,df,cls_i,bc,kl,st,spt,gtm=0,0,0,1,0,0,0,0,0,0
bul,mon,ebul,prt,txt,drp,obs,brl,tur,arc,met=[],[],[],[],[],[],[],[],[],[],[]
ja,jf,fa,ff,adx,ady=False,None,False,None,0,0
shk,cmb,cmbt,shld,rage,ult,ult_t,ev_t,ev_m,tur_t=0,0,0,0,0,0,0,0,0,0

tris=[]
for _ in range(18):
 bs=random.randint(160,380);ba=random.uniform(0,6.28);va=random.uniform(0,6.28);vs=random.uniform(0.3,0.9)
 pts=[(math.cos(ba+i*2.094)*bs,math.sin(ba+i*2.094)*bs)for i in range(3)]
 col=random.choice([(24,38,54),(27,48,68),(22,33,46),(30,56,80)])
 tris.append([random.uniform(-200,W+200),random.uniform(-200,H+200),math.cos(va)*vs,math.sin(va)*vs,bs,pts,col])

dk_s=pygame.Surface((W*2+200,H*2+200)).convert()
dk_s.fill((0,0,0));dk_s.set_colorkey((255,0,255))
pygame.draw.circle(dk_s,(255,0,255),(W+100,H+100),230)
pygame.draw.circle(dk_s,(15,25,35),(W+100,H+100),230,18)

LBL={'tnt':tfnt.render("TNT",True,WH),'hp':tfnt.render("+",True,BL),'xp':tfnt.render("$",True,BL),'sh':tfnt.render("S",True,BL),'rg':tfnt.render("R",True,BL),'d1':sfnt.render("DASH",True,BL),'d0':sfnt.render("DASH",True,LG),'u1':sfnt.render("ULT",True,BL),'u0':sfnt.render("ULT",True,LG),'gh':sfnt.render("HERO",True,BL),'gg':sfnt.render("GUN",True,BL),'ub':sfnt.render("BACK",True,WH),'uu':sfnt.render("UPG",True,BL),'mm':sfnt.render("MAIN MENU",True,WH)}
def lay(w,h):
 bu,bx=pygame.Rect(w-250,30,120,80),pygame.Rect(w-110,30,80,80)
 return(185,72,280,h-250,w-280,h-250,w-280,h-510,65,w-280,h-670,55,w-430,h-480,55,bx,bu)if w>h else(140,55,220,h-420,w-220,h-420,w-220,h-640,55,w-220,h-780,48,w-360,h-600,48,bx,bu)
jr,kr,jx,jy,fx,fy,dbx,dby,dbr,wbx,wby,wbr,ubx,uby,ubr,bex,bupg=lay(W,H);kx,ky,fkx,fky=jx,jy,fx,fy

def ur(w,h):c=min(620,w-40);x=(w-c)//2;y=max(150,h//2-200);return[pygame.Rect(x,y+i*125,c,105)for i in range(3)]
def mr(w,h):c=min(440,w-60);x=(w-c)//2;y=h//2-95;return[pygame.Rect(x,y+i*98,c,78)for i in range(4)]

def mk_obs():
 obs.clear();ox,oy=W*0.24,H*0.24
 for dx in(-ox,ox):
  for dy in(-oy,oy):obs.append(pygame.Rect(int(W//2+dx-35),int(H//2+dy-35),70,70))

def add_p(x,y,c,n=8,sp=6):
 for _ in range(n):
  a=random.uniform(0,6.28);v=random.uniform(1.5,sp)
  prt.append([x,y,math.cos(a)*v,math.sin(a)*v,random.randint(15,28),c,random.randint(3,7)])

def add_t(x,y,s,c=WH):txt.append([x,y,str(s),c,35])

def boom(x,y,rad,dmg,col=OR):
 global shk;shk=max(shk,14);psnd('x');add_p(x,y,col,24,10);add_p(x,y,YL,14,7)
 for m in mon[:]:
  if math.hypot(m[0]-x,m[1]-y)<=rad:m[4]-=dmg;add_t(m[0],m[1]-15,round(dmg,1),OR)
 for b in brl[:]:
  if math.hypot(b[0]-x,b[1]-y)<=rad:brl.remove(b);boom(b[0],b[1],150,8,RD)

def rst():
 global hp,mhp,xp,kl,bc,cw,WP,PL,px,py,dt,dcd,shk,cmb,cmbt,shld,rage,ult,ult_t,ev_t,ev_m,tur_t,gtm
 base=[7,5,3][df]+[2,0,-1][cls_i];mhp=hp=max(2,base)
 xp=kl=bc=cw=dt=dcd=shk=cmb=cmbt=shld=rage=ult=ult_t=ev_t=ev_m=tur_t=gtm=0
 WP=iw();PL=[1,1,1]
 if cls_i==1:PL=[3,3,2]
 mon.clear();ebul.clear();bul.clear();trail.clear();prt.clear();txt.clear();drp.clear();brl.clear();tur.clear();arc.clear();met.clear()
 px,py=W//2,H//2;mk_obs()
 for _ in range(3):sp_brl()

def sp_brl():
 for _ in range(15):
  bx,by=random.randint(100,W-100),random.randint(100,H-100)
  if math.hypot(bx-px,by-py)>150 and not any(o.inflate(50,50).collidepoint(bx,by)for o in obs):
   brl.append([bx,by]);break

def nxt(d=1):
 global cw
 for _ in range(7):
  cw=(cw+d)%7
  if st_g==2 or cw==6 or WP[cw][10]:break

def buy(wi,si):
 global xp
 if wi==6:
  l=PL[si];c=l*35
  if l<5 and xp>=c:xp-=c;PL[si]+=1;psnd('p')
  return
 w=WP[wi]
 if not w[10]:
  if xp>=w[11]:xp-=w[11];w[10]=1;psnd('p')
  return
 l=w[7+si];c=l*25
 if l<5 and xp>=c:
  xp-=c;w[7+si]+=1;psnd('p')
  if si==0:w[3]=round(w[3]+(0.5 if wi!=2 else 0.25),2)
  elif si==1:w[1]=max(2,int(w[1]*0.82))
  elif si==2:
   if wi in(0,3,4):n=len(w[5])+1;w[5]=[round((i-(n-1)/2)*0.12,2)for i in range(n)]
   elif wi==1:n=len(w[5])+2;w[5]=[round((i-(n-1)/2)*0.09,2)for i in range(n)]
   elif wi==5:w[4]+=2
   else:w[2]+=3;w[5]=[round(a*0.75,3)for a in w[5]]

def spm(b=False,force=None):
 s=random.choice("tblr");sc_m=1.0+(gtm/60)*0.015
 mx=random.randint(50,W-50)if s in"tb"else(-40 if s=="l"else W+40)
 my=(-40 if s=="t"else H+40)if s in"tb"else random.randint(50,H-50)
 if b:
  h=round((50+bc*28)*[0.8,1,1.4][df]*sc_m,1);mon.append([mx,my,80,"B",h,h,0])
 else:
  mt=force if force else("f"if ev_m==1 else random.choices(["n","t","f","s","m"],[36,18,22,14,10])[0])
  h=round({"n":1,"t":3,"f":2,"s":2,"m":3}[mt]*sc_m,1)
  mon.append([mx,my,random.randint(45,95),mt,h,h,0])

def use_ult():
 global ult,ult_t,shld
 if ult<100:return
 ult=0;psnd('u')
 if cls_i==0:[bul.append([px,py,math.cos(i*0.174)*22,math.sin(i*0.174)*22,4.0,9,YL,0])for i in range(36)];add_t(px,py-40,"NOVA BLAST!",YL)
 elif cls_i==1:ult_t=300;add_t(px,py-40,"BULLET TIME!",CY)
 else:tur.append([px,py,600,15]);shld=360;add_t(px,py-40,"MEGA TURRET + SHIELD!",GN)

def clk_all(p):
 global st_g,df,cls_i,cw
 if st_g==0:
  rs=mr(W,H)
  if rs[0].collidepoint(p):rst();st_g=1
  elif rs[1].collidepoint(p):cls_i=(cls_i+1)%3
  elif rs[2].collidepoint(p):df=(df+1)%3
  elif rs[3].collidepoint(p):sys.exit()
  return
 if bex.collidepoint(p):sv();sys.exit()
 if bupg.collidepoint(p):st_g=2 if st_g==1 else 1;cw=cw if(st_g==2 or (cw<6 and WP[cw][10]))else 0;return
 if st_g==2:
  rs=ur(W,H);[buy(cw,i)for i,r in enumerate(rs)if r.collidepoint(p)]
  if pygame.Rect((W-220)//2,rs[-1].bottom+20,220,65).collidepoint(p):st_g=0

def hit_p():
 global hp,shld,shk,cmb,st_g
 if dt>0:return
 if shld>0:shld=0;shk=10;add_t(px,py-30,"BLOCKED!",CY);psnd('d');return
 hp-=1;shk=14;cmb=0;psnd('k');add_p(px,py,RD,14,8)
 if hp<=0:sv();st_g=0
while True:
 for e in pygame.event.get():
  if e.type==pygame.QUIT:sv();sys.exit()
  elif e.type==pygame.VIDEORESIZE:
   W,H=e.w,e.h;jr,kr,jx,jy,fx,fy,dbx,dby,dbr,wbx,wby,wbr,ubx,uby,ubr,bex,bupg=lay(W,H)
   kx,ky=(jx,jy)if not ja else(kx,ky);fkx,fky=(fx,fy)if not fa else(fkx,fky)
  elif e.type==pygame.KEYDOWN:
   if e.key==27:
    if st_g==2:st_g=1;cw=cw if(cw<6 and WP[cw][10])else 0
    elif st_g==1:st_g=0
    else:sv();sys.exit()
   elif st_g>0 and e.key in(9,101,117):st_g=2 if st_g==1 else 1;cw=cw if(st_g==2 or (cw<6 and WP[cw][10]))else 0
   elif st_g>0 and e.key in(49,50,51,52,53,54,55)and(st_g==2 or e.key==55 or WP[e.key-49][10]):cw=e.key-49
   elif st_g>0 and e.key==113:nxt(1)
   elif not MOB and st_g==1 and e.key==102:use_ult()
   elif not MOB and st_g==1 and e.key in(32,1073742049,1073742053)and dcd==0==dt:dt,dcd=10,max(25,75-PL[1]*10);psnd('d')
  elif e.type==pygame.MOUSEWHEEL and not MOB and st_g>0:nxt(1 if e.y<0 else -1)
  elif e.type==pygame.MOUSEBUTTONDOWN and not MOB:
   if e.button==1:clk_all(e.pos)
   elif e.button==3 and st_g==1 and dcd==0==dt:dt,dcd=10,max(25,75-PL[1]*10);psnd('d')
  elif MOB and e.type==pygame.FINGERDOWN:
   tx,ty=e.x*W,e.y*H
   if st_g!=1 or bex.collidepoint((tx,ty))or bupg.collidepoint((tx,ty)):
    clk_all((tx,ty))
    if st_g==2 and math.hypot(tx-wbx,ty-wby)<=wbr*1.4:nxt(1)
   elif math.hypot(tx-ubx,ty-uby)<=ubr*1.4:use_ult()
   elif math.hypot(tx-dbx,ty-dby)<=dbr*1.4 and dcd==0==dt:dt,dcd=10,max(25,75-PL[1]*10);psnd('d')
   elif math.hypot(tx-wbx,ty-wby)<=wbr*1.4:nxt(1)
   elif not ja and math.hypot(tx-jx,ty-jy)<=jr*1.5:ja,jf=True,e.finger_id
   elif not fa and math.hypot(tx-fx,ty-fy)<=jr*1.5:fa,ff=True,e.finger_id
  elif MOB and e.type==pygame.FINGERMOTION and st_g==1:
   tx,ty=e.x*W,e.y*H
   if ja and e.finger_id==jf:dx,dy=tx-jx,ty-jy;d=math.hypot(dx,dy);ddx,ddy=(dx/d,dy/d)if d>0 else(ddx,ddy);kx,ky=(jx+ddx*jr,jy+ddy*jr)if d>jr else(tx,ty)
   elif fa and e.finger_id==ff:dx,dy=tx-fx,ty-fy;d=math.hypot(dx,dy);adx,ady=(dx/d,dy/d)if d>0 else(adx,ady);fkx,fky=(fx+adx*jr,fy+ady*jr)if d>jr else(tx,ty)
  elif MOB and e.type==pygame.FINGERUP:
   if e.finger_id==jf:ja,jf,kx,ky=False,None,jx,jy
   elif e.finger_id==ff:fa,ff,fkx,fky,adx,ady=False,None,fx,fy,0,0

 if st_g==1:
  gtm+=1;sc_m=1.0+(gtm/60)*0.015;esp=min(1.85,1.0+(gtm/60)*0.006)
  spd=10+PL[0]*2;ts=(0.35 if ult_t>0 else 1.0)*esp
  if not MOB:
   k=pygame.key.get_pressed();mkx=(k[100]or k[1073741903])-(k[97]or k[1073741904]);mky=(k[115]or k[1073741905])-(k[119]or k[1073741906]);ja=mkx!=0 or mky!=0
   if ja:d=math.hypot(mkx,mky);ddx,ddy=mkx/d,mky/d
   mx,my=pygame.mouse.get_pos();ad=math.hypot(mx-px,my-py);adx,ady=((mx-px)/ad,(my-py)/ad)if ad>0 else(adx,ady);fa=pygame.mouse.get_pressed()[0]
  dcd=max(0,dcd-1);shld=max(0,shld-1);rage=max(0,rage-1);ult_t=max(0,ult_t-1)
  if ev_t>0:
   ev_t-=1
   if ev_t==0:ev_m=0
  if cmbt>0:cmbt-=1
  else:cmb=0

  if cls_i==2:
   tur_t+=1
   if tur_t>=480 and len(tur)<2:tur_t=0;tur.append([px,py,540,25]);psnd('p');add_t(px,py-30,"TURRET!",GN)
  for t in tur[:]:
   t[2]-=1;t[3]-=1
   if t[3]<=0 and mon:
    t[3]=22;nr=min(mon,key=lambda m:math.hypot(m[0]-t[0],m[1]-t[1]))
    if math.hypot(nr[0]-t[0],nr[1]-t[1])<450:
     a=math.atan2(nr[1]-t[1],nr[0]-t[0]);bul.append([t[0],t[1],math.cos(a)*20,math.sin(a)*20,1.2,6,GN,0]);psnd('s')
   if t[2]<=0:tur.remove(t)

  if ev_m==3 and random.random()<0.04:met.append([random.randint(80,W-80),random.randint(80,H-80),65])
  for mt_i in met[:]:
   mt_i[2]-=1
   if mt_i[2]<=0:
    boom(mt_i[0],mt_i[1],110,6,PR)
    if math.hypot(px-mt_i[0],py-mt_i[1])<110:hit_p()
    met.remove(mt_i)

  opx,opy=px,py
  if dt>0:dt-=1;px+=ddx*32;py+=ddy*32;trail.append([px,py,pr])
  elif ja:
   if MOB:dx,dy=kx-jx,ky-jy;d=math.hypot(dx,dy);f=min(1.0,d/jr)if d>0 else 0;px+=(dx/d)*spd*f if d>0 else 0;py+=(dy/d)*spd*f if d>0 else 0
   else:px+=ddx*spd;py+=ddy*spd
  px,py=max(pr,min(W-pr,px)),max(pr,min(H-pr,py))
  for o in obs:
   if o.inflate(pr*2,pr*2).collidepoint(px,py):px,py=opx,opy;break

  wi=cw if cw<6 else 0;w=WP[wi];st=max(0,st-1)
  if fa and(adx!=0 or ady!=0)and st==0:
   ba=math.atan2(ady,adx)
   if wi==5:
    cx,cy=px,py;hit=[]
    for _ in range(3+w[9]):
     cands=[m for m in mon if m not in hit and math.hypot(m[0]-cx,m[1]-cy)<260]
     if not cands:break
     tg=min(cands,key=lambda m:math.hypot(m[0]-cx,m[1]-cy));hit.append(tg);arc.append([cx,cy,tg[0],tg[1],8])
     tg[4]-=w[3];add_t(tg[0],tg[1]-15,round(w[3],1),BU);cx,cy=tg[0],tg[1]
    psnd('s')
   else:
    [bul.append([px,py,math.cos(ba+a)*w[2],math.sin(ba+a)*w[2],w[3],w[4],w[6],1 if wi==4 else 0])for a in(w[5]if wi!=2 else[random.choice(w[5])])]
    psnd('s')
   st=max(2,w[1]//3)if rage>0 else w[1]
   if wi==1:shk=max(shk,5)

  for b in bul[:]:
   b[0]+=b[2];b[1]+=b[3];bh=False
   for br in brl[:]:
    if math.hypot(br[0]-b[0],br[1]-b[1])<26+b[5]:brl.remove(br);boom(br[0],br[1],160,9,RD);bh=True;break
   if bh:
    if b in bul:bul.remove(b)
    continue
   if not(-20<=b[0]<=W+20 and -20<=b[1]<=H+20)or any(o.collidepoint(b[0],b[1])for o in obs):
    if b[7]:boom(b[0],b[1],120,b[4],OR)
    else:add_p(b[0],b[1],b[6],3,3)
    bul.remove(b)

  spt+=1;lim=min(55,int([22,28,36][df]*sc_m*(1.4 if ev_m==1 else 1)))
  spd_sp=max(6,int([30,24,16][df]/(sc_m*(2 if ev_m==1 else 1))))
  if spt>=spd_sp and len(mon)<lim:spt=0;spm(False)
  if len(brl)<3 and random.random()<0.005:sp_brl()

  for m in mon[:]:
   dx,dy=px-m[0],py-m[1];d=max(1,math.hypot(dx,dy));mt=m[3]
   rad={"B":64,"t":38,"f":22,"s":26,"m":32,"n":28}[mt]
   if dt>0 and PL[2]>1 and d<pr+rad+10:m[4]-=(PL[2]-1)*1.5;add_p(m[0],m[1],CY,4,5)
   if mt=="f":
    m[0]+=(dx/d)*5.6*ts;m[1]+=(dy/d)*5.6*ts
    if d<pr+rad:mon.remove(m);hit_p();continue
   else:
    rng={"B":320,"t":280,"s":460,"m":420,"n":220}[mt];sp={"B":1.1,"t":1.4,"s":1.8,"m":1.5,"n":2.6}[mt]*ts
    if d>rng:m[0]+=(dx/d)*sp;m[1]+=(dy/d)*sp
    elif mt in("s","m")and d<rng-120:m[0]-=(dx/d)*sp;m[1]-=(dy/d)*sp
    if mt=="B"and d<pr+rad:px-=(dx/d)*40;py-=(dy/d)*40;hit_p();continue
    m[2]-=ts
    if mt=="s"and 0<m[2]<=35:m[6]=math.atan2(dy,dx)
    if m[2]<=0:
     ang=m[6]if mt=="s"else math.atan2(dy,dx)
     if mt=="m":
      m[2]=170;add_p(m[0],m[1],PK,8,4)
      if len(mon)<55:mon.append([m[0]+random.randint(-30,30),m[1]+random.randint(-30,30),60,"f",round(sc_m,1),round(sc_m,1),0])
     elif mt=="s":m[2]=140;ebul.append([m[0],m[1],math.cos(ang)*19,math.sin(ang)*19,RD]);psnd('s')
     else:
      m[2]={"B":95,"t":135,"n":105}[mt]
      angs=[-0.45,-0.22,0,0.22,0.45]if mt=="B"else([-0.25,0,0.25]if mt=="t"else[0])
      [ebul.append([m[0],m[1],math.cos(ang+a)*10,math.sin(ang+a)*10,PR])for a in angs]

   for b in bul[:]:
    if math.hypot(m[0]-b[0],m[1]-b[1])<rad+b[5]:
     if b in bul:bul.remove(b)
     if b[7]:boom(b[0],b[1],120,b[4],OR)
     else:m[4]-=b[4];psnd('h');add_p(b[0],b[1],b[6],4,4);add_t(m[0]+random.randint(-15,15),m[1]-20,round(b[4],1),YL)
     break

   if m[4]<=0 and m in mon:
    psnd('k');shk=max(shk,12 if mt=="B"else 4)
    col={"B":PR,"t":DR,"f":BU,"s":OR,"m":PK,"n":GN}[mt]
    add_p(m[0],m[1],col,22 if mt=="B"else 10,9 if mt=="B"else 6)
    cmb+=1;cmbt=150;mul=min(2,1+cmb//10);ult=min(100,ult+(25 if mt=="B"else 6))
    if mt=="B":
     xp+=50*mul;hp=min(mhp,hp+2);bc+=1;ev_m=random.choice([1,2,3]);ev_t=900
     add_t(m[0],m[1]-35,["SWARM WAVE!","DARKNESS!","METEORS!"][ev_m-1],PR)
    else:
     g={"t":12,"f":6,"s":9,"m":12,"n":4}[mt]*mul;xp+=g;kl+=1
     if mul>1:add_t(m[0],m[1]-35,f"+{g} XP (x{mul})",CY)
    if random.random()<(1.0 if mt=="B"else 0.16):drp.append([m[0],m[1],random.choices(["hp","xp","sh","rg"],[30,35,20,15])[0],480])
    bst=max(bst,kl);mon.remove(m)
    if kl>0 and kl%20==0 and not any(x[3]=="B"for x in mon):spm(True)

  for eb in ebul[:]:
   eb[0]+=eb[2]*ts;eb[1]+=eb[3]*ts
   if math.hypot(px-eb[0],py-eb[1])<pr+8:ebul.remove(eb);hit_p()
   elif not(-30<=eb[0]<=W+30 and -30<=eb[1]<=H+30)or any(o.collidepoint(eb[0],eb[1])for o in obs):ebul.remove(eb)

  for d_item in drp[:]:
   d_item[3]-=1;dd=math.hypot(px-d_item[0],py-d_item[1])
   if dd<160:d_item[0]+=(px-d_item[0])/max(1,dd)*6;d_item[1]+=(py-d_item[1])/max(1,dd)*6
   if dd<pr+18:
    tp=d_item[2];psnd('p');drp.remove(d_item)
    if tp=="hp":hp=min(mhp,hp+1);add_t(px,py-30,"+1 HP",GN)
    elif tp=="xp":xp+=15;add_t(px,py-30,"+15 XP",YL)
    elif tp=="sh":shld=360;add_t(px,py-30,"SHIELD!",CY)
    elif tp=="rg":rage=300;add_t(px,py-30,"RAGE FIRE!",OR)
   elif d_item[3]<=0:drp.remove(d_item)
 sx,sy=(random.randint(-shk,shk),random.randint(-shk,shk))if shk>0 else(0,0);shk=max(0,shk-1)
 w=WP[cw if cw<6 else 0]
 if len(prt)>60:del prt[:-60]
 if len(txt)>15:del txt[:-15]
 sc.fill(BL)
 for tr in tris:
  tr[0]+=tr[2];tr[1]+=tr[3];rd_t=tr[4]
  if tr[0]<-rd_t-100:tr[0]=W+rd_t+100
  elif tr[0]>W+rd_t+100:tr[0]=-rd_t-100
  if tr[1]<-rd_t-100:tr[1]=H+rd_t+100
  elif tr[1]>H+rd_t+100:tr[1]=-rd_t-100
  tx_p=tr[0]+sx-(px-W//2)*0.07;ty_p=tr[1]+sy-(py-H//2)*0.07
  p_lst=[(int(tx_p+ox),int(ty_p+oy))for ox,oy in tr[5]]
  pygame.draw.polygon(sc,tr[6],p_lst)
  pygame.draw.polygon(sc,(38,76,105),p_lst,2)
 if st_g==0:
  tt=bfnt.render("ARENA ROGUE+",True,RD);sc.blit(tt,(W//2-tt.get_width()//2,H//2-235))
  bt=sfnt.render(f"BEST KILLS: {bst}",True,YL);sc.blit(bt,(W//2-bt.get_width()//2,H//2-155))
  rs=mr(W,H);cn=["SOLDIER (+HP/NOVA)","NINJA (FAST/SLOW-MO)","ENGINEER (TURRETS)"]
  lbs=["PLAY",f"CLASS: {cn[cls_i]}",f"MODE: {['EASY','NORM','HARD'][df]}","EXIT"];cls=[GN,PR,CY,RD]
  for i,r in enumerate(rs):
   pygame.draw.rect(sc,DK,r,border_radius=16);pygame.draw.rect(sc,cls[i],r,4,border_radius=16)
   lb=(sfnt if i==1 else fnt).render(lbs[i],True,WH);sc.blit(lb,(r.centerx-lb.get_width()//2,r.centery-lb.get_height()//2))
 else:
  for o in obs:ro=o.move(sx,sy);pygame.draw.rect(sc,DK,ro,border_radius=10);pygame.draw.rect(sc,GR,ro,3,border_radius=10)
  for br in brl:bx,by=int(br[0]+sx),int(br[1]+sy);pygame.draw.circle(sc,DR,(bx,by),24);pygame.draw.circle(sc,YL,(bx,by),24,3);bl=LBL['tnt'];sc.blit(bl,(bx-bl.get_width()//2,by-bl.get_height()//2))
  for mt_i in met:mx,my=int(mt_i[0]+sx),int(mt_i[1]+sy);pygame.draw.circle(sc,PR,(mx,my),110,2);pygame.draw.circle(sc,RD,(mx,my),int(110*(1-mt_i[2]/65)),2)
  for t in tur:tx,ty=int(t[0]+sx),int(t[1]+sy);pygame.draw.circle(sc,GN,(tx,ty),18);pygame.draw.circle(sc,WH,(tx,ty),18,2)
  for t in trail[:]:
   if st_g==1:t[2]-=2.2
   if t[2]<=2:trail.remove(t)
   else:pygame.draw.circle(sc,CY,(int(t[0]+sx),int(t[1]+sy)),int(t[2]))
  for d_item in drp:
   dx,dy=int(d_item[0]+sx),int(d_item[1]+sy);tp=d_item[2];dc={"hp":GN,"xp":YL,"sh":CY,"rg":OR}[tp]
   pygame.draw.circle(sc,dc,(dx,dy),14);pygame.draw.circle(sc,WH,(dx,dy),14,2)
   dl=LBL[tp];sc.blit(dl,(dx-dl.get_width()//2,dy-dl.get_height()//2))
  if(not MOB or fa)and(adx!=0 or ady!=0):pygame.draw.line(sc,GR,(int(px+sx),int(py+sy)),(int(px+adx*90+sx),int(py+ady*90+sy)),3)
  for a in arc[:]:
   pygame.draw.line(sc,BU,(int(a[0]+sx),int(a[1]+sy)),(int(a[2]+sx),int(a[3]+sy)),4);a[4]-=1
   if a[4]<=0:arc.remove(a)
  [pygame.draw.circle(sc,b[6],(int(b[0]+sx),int(b[1]+sy)),b[5])for b in bul];bo=None
  for m in mon:
   mx,my,mt=int(m[0]+sx),int(m[1]+sy),m[3]
   if mt=="B":bo=m;pygame.draw.circle(sc,PR,(mx,my),64);pygame.draw.circle(sc,YL,(mx,my),64,5);pygame.draw.circle(sc,DR,(mx,my),35)
   elif mt=="t":pygame.draw.circle(sc,DR,(mx,my),38);pygame.draw.circle(sc,WH,(mx,my),38,3)
   elif mt=="s":
    if 0<m[2]<=35:pygame.draw.line(sc,RD,(mx,my),(int(mx+math.cos(m[6])*900),int(my+math.sin(m[6])*900)),2)
    pygame.draw.circle(sc,OR,(mx,my),26);pygame.draw.circle(sc,RD,(mx,my),10)
   elif mt=="m":pygame.draw.circle(sc,PK,(mx,my),32);pygame.draw.circle(sc,PR,(mx,my),32,4)
   else:pygame.draw.circle(sc,BU if mt=="f"else GN,(mx,my),22 if mt=="f"else 28)
  [pygame.draw.circle(sc,eb[4],(int(eb[0]+sx),int(eb[1]+sy)),9)for eb in ebul]
  for p in prt[:]:
   if st_g==1:p[0]+=p[2];p[1]+=p[3];p[4]-=1
   if p[4]<=0:prt.remove(p)
   else:pygame.draw.circle(sc,p[5],(int(p[0]+sx),int(p[1]+sy)),max(1,int(p[6]*(p[4]/28))))
  pygame.draw.circle(sc,CY if dt>0 else(OR if rage>0 else RD),(int(px+sx),int(py+sy)),pr)
  if shld>0:pygame.draw.circle(sc,CY,(int(px+sx),int(py+sy)),pr+8,3)
  if ev_m==2 and st_g==1:sc.blit(dk_s,(int(px+sx-W-100),int(py+sy-H-100)))
  for tx in txt[:]:
   if st_g==1:tx[1]-=1.2;tx[4]-=1
   if tx[4]<=0:txt.remove(tx)
   else:tl=tfnt.render(tx[2],True,tx[3]);sc.blit(tl,(int(tx[0]+sx-tl.get_width()//2),int(tx[1]+sy)))

  if bo:
   bw=min(420,W-320);bx=(W-bw)//2;pygame.draw.rect(sc,DK,(bx,35,bw,28),border_radius=8)
   pygame.draw.rect(sc,RD,(bx,35,int(bw*max(0,bo[4]/bo[5])),28),border_radius=8);pygame.draw.rect(sc,YL,(bx,35,bw,28),2,border_radius=8)
   bt=sfnt.render(f"BOSS:{int(math.ceil(bo[4]))}/{bo[5]}",True,WH);sc.blit(bt,(W//2-bt.get_width()//2,68))
  if MOB and st_g==1:
   pygame.draw.circle(sc,GR,(jx,jy),jr,6);pygame.draw.circle(sc,LG,(int(kx),int(ky)),kr)
   pygame.draw.circle(sc,GR,(fx,fy),jr,6);pygame.draw.circle(sc,OR,(int(fkx),int(fky)),kr)
   pygame.draw.circle(sc,CY if dcd==0 else GR,(int(dbx),int(dby)),dbr);pygame.draw.circle(sc,WH,(int(dbx),int(dby)),dbr,3)
   l=LBL['d1'if dcd==0 else'd0'];sc.blit(l,(int(dbx)-l.get_width()//2,int(dby)-l.get_height()//2))
   pygame.draw.circle(sc,YL if ult>=100 else GR,(int(ubx),int(uby)),ubr);pygame.draw.circle(sc,WH,(int(ubx),int(uby)),ubr,3)
   ul2=LBL['u1'if ult>=100 else'u0'];sc.blit(ul2,(int(ubx)-ul2.get_width()//2,int(uby)-ul2.get_height()//2))
  if MOB:
   pygame.draw.circle(sc,CY if cw==6 else w[6],(int(wbx),int(wby)),wbr);pygame.draw.circle(sc,WH,(int(wbx),int(wby)),wbr,3)
   wl=LBL['gh'if cw==6 else'gg'];sc.blit(wl,(int(wbx)-wl.get_width()//2,int(wby)-wl.get_height()//2))
  if st_g==2:
   ov=pygame.Surface((W//4,H//4),pygame.SRCALPHA);ov.fill((10,10,15,215));sc.blit(pygame.transform.scale(ov,(W,H)),(0,0));rs=ur(W,H)
   ttl="HERO UPGRADES"if cw==6 else w[0]
   th=fnt.render(f"{ttl} (XP:{xp}) [Q:NEXT]",True,CY if cw==6 else w[6]);sc.blit(th,(W//2-th.get_width()//2,rs[0].top-55))
   if cw==6:
    nms=[f"MOVE SPEED ({10+PL[0]*2})",f"DASH CD ({max(25,75-PL[1]*10)})","DASH DAMAGE"]
    for i,r in enumerate(rs):
     lv=PL[i];cs=lv*35;cb=lv<5 and xp>=cs;pygame.draw.rect(sc,DK,r,border_radius=14);pygame.draw.rect(sc,GN if cb else GR,r,3,border_radius=14)
     sc.blit(sfnt.render(f"{nms[i]} [{lv}/5]",True,WH),(r.left+20,r.top+18));sc.blit(sfnt.render("MAX"if lv>=5 else f"{cs} XP",True,YL if cb else LG),(r.left+20,r.top+60))
   elif not w[10]:
    r=rs[0];cb=xp>=w[11];pygame.draw.rect(sc,DK,r,border_radius=14);pygame.draw.rect(sc,GN if cb else GR,r,3,border_radius=14)
    sc.blit(sfnt.render(f"UNLOCK {w[0]}",True,WH),(r.left+20,r.top+18));sc.blit(sfnt.render(f"COST:{w[11]} XP",True,YL if cb else LG),(r.left+20,r.top+60))
   else:
    nms=[f"DMG({w[3]})",f"SPD({w[1]})","PERK"]
    for i,r in enumerate(rs):
     lv=w[7+i];cs=lv*25;cb=lv<5 and xp>=cs;pygame.draw.rect(sc,DK,r,border_radius=14);pygame.draw.rect(sc,GN if cb else GR,r,3,border_radius=14)
     sc.blit(sfnt.render(f"{nms[i]} [{lv}/5]",True,WH),(r.left+20,r.top+18));sc.blit(sfnt.render("MAX"if lv>=5 else f"{cs} XP",True,YL if cb else LG),(r.left+20,r.top+60))
   bm=pygame.Rect((W-220)//2,rs[-1].bottom+20,220,65);pygame.draw.rect(sc,DK,bm,border_radius=12);pygame.draw.rect(sc,OR,bm,3,border_radius=12)
   ml=LBL['mm'];sc.blit(ml,(bm.centerx-ml.get_width()//2,bm.centery-ml.get_height()//2))

  sc.blit(fnt.render(f"HP:{hp}/{mhp} XP:{xp}",True,WH),(30,30))
  gn_txt="HERO"if cw==6 else w[0]
  cmb_txt=f" | x{min(2,1+cmb//10)}"if cmb>=10 else""
  sc.blit(sfnt.render(f"GUN:{gn_txt} KILLS:{kl}{cmb_txt}",True,CY if cw==6 else w[6]),(30,78))
  pygame.draw.rect(sc,DK,(30,114,180,16),border_radius=6);pygame.draw.rect(sc,YL if ult>=100 else PR,(30,114,int(180*(ult/100)),16),border_radius=6)
  sc.blit(tfnt.render("ULT [F]: READY!"if ult>=100 else f"ULT: {ult}%",True,WH),(220,113))
  sc.blit(tfnt.render(f"TIME:{gtm//60}s | DANGER x{round(1.0+(gtm/60)*0.015,2)}",True,OR),(30,138))
  if ev_m>0:sc.blit(sfnt.render(["","EVENT: SWARM","EVENT: DARKNESS","EVENT: METEORS"][ev_m],True,PR),(30,164))
  pygame.draw.rect(sc,PR if st_g==2 else GN,bupg,border_radius=15)
  ul=LBL['ub'if st_g==2 else'uu'];sc.blit(ul,(bupg.centerx-ul.get_width()//2,bupg.centery-ul.get_height()//2))
  pygame.draw.rect(sc,RD,bex,border_radius=15)
  pygame.draw.line(sc,WH,(bex.left+20,bex.top+20),(bex.right-20,bex.bottom-20),5);pygame.draw.line(sc,WH,(bex.right-20,bex.top+20),(bex.left+20,bex.bottom-20),5)
 pygame.display.flip();clk.tick(60)
