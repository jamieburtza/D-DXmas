exec(open(__file__.replace('heroes.py','sculpt.py')).read())
only=sys.argv[4:] and [int(x) for x in sys.argv[4]]or range(4)
sm=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
grey=lambda x:np.repeat(np.clip(x,0,1)[:,None],3,1)
def face(h):
    m=(h.hd+h.neck)>.35;ch=h.j;body=h.rest[:NB];low=ch['neck'][1]-.75;k=(m[:NB]&(body[:,1]>low))|(h.hand[:NB]>.55)
    v=h.v[:NB];keep=k[F].any(1);f=F[keep];ft=FT[keep]
    key=np.stack([f.ravel(),ft.ravel()],1);u,inv=np.unique(key,axis=0,return_inverse=True);f2=inv.reshape(f.shape)
    # smooth once in position space so there are no seams
    uu,i2=np.unique(f,return_inverse=True);sv,sf,_=subdiv(v[uu],i2.reshape(f.shape),np.zeros((len(uu),2)));n=normals(sv,sf);_,uf,suv=subdiv(np.pad(VT[u[:,1]],((0,0),(0,1))),f2,VT[u[:,1]])
    a=sf.ravel();b=uf.ravel();nv=np.zeros((len(suv),3));nn=nv.copy();nv[b]=sv[a];nn[b]=n[a];s=VT
    bi=np.zeros((len(suv),2));bi[:]=suv;h.add('skin',nv,uf,bi,None,nn)
def cross(h,y,m=None):
    b=h.v[:NB];k=(np.abs(b[:,1]-y)<.35)&((h.arm+h.fore+h.hand)[:NB]<.3) if m is None else m;q=b[k];return np.abs(q[:,0]).max(),(q[:,2].max()-q[:,2].min())/2,(q[:,2].max()+q[:,2].min())/2
def folds(th,v,n,seed,amp):
    r=np.random.default_rng(seed);o=0
    for k in range(5):o=o+np.sin(th*(n+k*2-3)+r.uniform(0,6.3)+v*r.uniform(-1,1)*1.2)*r.uniform(.5,1)
    o=o/2.6;return amp*(np.abs(o+.25)**.8*np.sign(o+.25))
def skirt(h,name,yt,yb,off,flare,n,seed,amp,a0=0,a1=2*np.pi,uvs=(6,5),hem=0,nu=220):
    w,d,c=cross(h,yt)
    def fn(u,v):
        th=a0+(a1-a0)*u;e=folds(th,v,n,seed,1);r=1+0*v;x=np.sin(th)*(w+off)*1.;z=np.cos(th)*(d+off);gr=flare*v**1.15+amp*sm(v,0,.5)*e*(.35+v);L=unit(np.stack([x/(w*w),z/(d*d)],1))
        y=yt+(yb-yt)*v+hem*np.sin(th*7+seed)*v**6;return np.stack([x+L[:,0]*gr,y,z+L[:,1]*gr+c],1)
    h.grid(name,fn,nu,60,uvs,a1-a0>6.2,shade=lambda u,v:grey(.72+.26*folds(a0+(a1-a0)*u,v,n,seed,1)*sm(v,0,.35)-.18*v**3))
def cloak(h,name,yb,arc_,off,flare,seed,amp=.32,n=13,front=.0,up=.15,uvs=(7,8),drop=0):
    ny=h.j['neck'][1];sw=max(np.abs(h.j['l-shoulder'][0]),1.4)+.35+off;sy=h.j['l-shoulder'][1]+.35;nz=h.j['neck'][2]
    def fn(u,v):
        th=np.pi+(u-.5)*arc_;s=np.sin(th);c=np.cos(th);e=folds(th,v,n,seed,1)
        k=sm(v,0,.16);q=np.clip((v-.12)/.88,0,1);rx=.62+(sw-.62)*k;rz=.66+(1.12+off-.66)*k
        x=s*(rx+flare*.8*q**1.1);z=c*(rz+flare*q**1.1)+nz-.12*k;am=amp*e*sm(v,.08,.5)*(.4+.75*q)
        x=x+s*am;z=z+c*am;y=ny+up-(ny+up-sy)*sm(v,0,.2)*1.0-.28*np.abs(c)*0-(sy-yb)*q;y=y-.35*np.abs(s)**6*k*(1-q);return np.stack([x,y,z],1)
    h.grid(name,fn,240,90,uvs,shade=lambda u,v:grey(.7+.28*folds(np.pi+(u-.5)*arc_,v,n,seed,1)*sm(v,.08,.4)-.2*v**4))
def cowl(h,name,r=.5,seed=1,y=0,front=1):
    c=h.j['neck']
    def fn(u,v):
        th=u*2*np.pi;p=v*2*np.pi;R=.88+.5*np.clip(-np.cos(th),0,1)*.6;q=r*(.62+.5*np.clip(-np.cos(th),0,1)+.14*np.sin(th*5+seed)+.08*np.sin(th*11+v*9))
        return np.stack([np.sin(th)*(R*1.12+q*np.cos(p)*.8),c[1]+y-.12-.25*np.cos(th)*front+q*np.sin(p)*.62+.05*np.sin(th*9+p*2),c[2]+np.cos(th)*(R+q*np.cos(p)*.9)+.02],1)
    h.grid(name,fn,120,28,(8,2),shade=lambda u,v:grey(.75+.25*np.sin(v*2*np.pi)))
def ring(h,name,y,off,hh,uvs=(10,.6),bulge=.04,tilt=0):
    w,d,c=cross(h,y)
    def fn(u,v):
        th=u*2*np.pi;p=v*2*np.pi;t=off+.1*np.cos(p);return np.stack([np.sin(th)*(w+t),y+hh*np.clip(np.sin(p)*1.6,-1,1)+tilt*np.sin(th),np.cos(th)*(d+t)+c],1)
    h.grid(name,fn,120,14,uvs,True)
def headframe(h):
    b=h.v[:NB][h.hd[:NB]>.8];ey=(h.v[idx('helper-l-eye')].mean(0)+h.v[idx('helper-r-eye')].mean(0))/2;top=b[:,1].max();bk=b[:,2].min();fr=b[:,2].max();c=A([0,top-1.15,(bk+ey[2])/2+.05]);ra=A([np.abs(b[(np.abs(b[:,1]-ey[1])<.2)][:,0]).max()*.93,1.17,(ey[2]-bk)/2+.12]);return ey,c,ra
def tint(c,n,var=.16):
    k=rng.normal(size=(n,1));return np.clip(A(c)*(1+var*k)+rng.normal(size=(n,3))*.012,0,1)
def scalp(h,ey,c,line=.78):
    m=h.hd[:NB]>.6
    def ok(p):
        x=np.abs(p[:,0]);fr=ey[1]+line-.5*np.clip(x-.42,0,1)+.05*noise3(p,6,3);ear=(x>.6)&(np.abs(p[:,2]-c[2]-.05)<.42)&(p[:,1]<ey[1]+.2);side=(p[:,2]<c[2]+.36)&(p[:,1]>ey[1]+.12)|(p[:,2]<c[2]-.1);return ((p[:,1]>fr)|side)&(p[:,1]>ey[1]-.85)&~ear
    return m,ok
def hair(h,n,col,length,style,width=.02,line=.78,puff=.1,seg=12,bald=0,lay=.26):
    ey,c,ra=headframe(h);m,ok=scalp(h,ey,c,line);k0=ok
    if bald:ok=lambda p:k0(p)&~((p[:,1]>ey[1]+.62)&(p[:,2]>c[2]-.75))
    p,nn=h.sample(m,n,ok);n=len(p);L=length*rng.uniform(.8,1.1,n);lift=rng.uniform(.25,1.15,n);clump=noise3(p,5,11)
    def step(p,d,L,t):
        g=style(p,d,t,ey,c,ra).astype(float);g[:,0]*=np.where(p[:,2]<c[2]-.2,.05,1);bel=np.clip((c[1]-.3-p[:,1])/.8,0,1);g=g+np.stack([-p[:,0]*.5*bel*(np.abs(p[:,0])>.5),0*bel,-(p[:,2]-c[2]+.15)*.12*bel],1);g[:,0]+=.1*np.sin(p[:,1]*3+clump*5)*(t>.3)
        d=unit(d*.42+unit(g)*.58+rng.normal(size=p.shape)*.035);p=p+d*L[:,None]
        q=(p-c)/ra;R=rn(q,axis=1);tgt=1+puff*lift;inn=(p[:,1]>c[1]-.35);p=np.where((inn&((R<tgt)|(R>tgt+.12)))[:,None],c+q/np.maximum(R,1e-6)[:,None]*ra*tgt[:,None],p)
        dd,ii=h.kd.query(p);nr=h.n[ii];s=((p-h.v[ii])*nr).sum(1);mg=np.where(p[:,1]<h.j['neck'][1]+.1,lay+.12*lift,.05+.08*lift);return p+nr*np.maximum(mg-s,0)[:,None],d
    t0=style(p,nn,0,ey,c,ra).astype(float);t0[:,0]*=np.where(p[:,2]<c[2]-.2,.05,1);h.strands('hair',p,unit(nn*.35+unit(t0)),L,rng.uniform(.6,1.3,n)*width,tint(np.asarray(col),n,.22)*(1+.12*clump[:,None]),step,seg,lambda P:unit((P-c)/ra**2*A([1,.55,1])))
def beard(h,n,col,length,width=.016,wide=.72,top=.34,full=1,name='hair',tache=True):
    M=h.j['mouth'];ey,c,ra=headframe(h);b=h.v[:NB];mz=b[(np.abs(b[:,0])<.15)&(np.abs(b[:,1]-M[1])<.15)&(h.hd[:NB]>.5)][:,2].max()
    side=np.abs(b[:,0]);m=(h.hd[:NB]+h.neck[:NB]*.6>.4)&(b[:,1]<M[1]+1.3)
    def ok(p):
        x=np.abs(p[:,0]);return (p[:,1]<M[1]-.0+np.clip(x-.4,0,1)**1.4*2.6+.04*noise3(p,7,4))&(p[:,1]>M[1]-.95)&(p[:,2]>c[2]+.12)&~((x<.3)&(np.abs(p[:,1]-M[1])<.14))&~((x>.6)&(p[:,2]<c[2]+.3)&(p[:,1]>M[1]+.55))
    p,nn=h.sample(m,n,ok);n=len(p);L=length*rng.uniform(.7,1.1,n)*(1-.62*np.clip(np.abs(p[:,0])/wide,0,1)**1.3)*np.clip(1.15-(p[:,1]-M[1]+.5)*.55,.35,1.2)
    def step(p,d,L,t):
        g=A([0,-1,.16])+np.stack([-p[:,0]*.55*t,0*t*p[:,0],0*p[:,0]],1);d=unit(d*.6+g*.4+rng.normal(size=p.shape)*.07);p=p+d*L[:,None];dd,ii=h.kd.query(p);nr=h.n[ii];s=((p-h.v[ii])*nr).sum(1);return p+nr*np.maximum(.04-s,0)[:,None]*(dd<.4)[:,None],d
    h.strands(name,p,nn,L,rng.uniform(.7,1.3,n)*width,tint(col,n),step,8,lambda P:unit((P-A([0,M[1]-.1,c[2]+.2]))*A([1,.35,1])))
    if tache:
        k=n//6;x=rng.uniform(-.34,.34,k);y=M[1]+rng.uniform(.13,.24,k)-np.abs(x)*.16;q=np.stack([x,y,np.full(k,mz+.05)],1);_,ii=h.kd.query(q,k=4);rt=h.v[ii].mean(1);rt[:,0]=x;nr=h.n[ii].mean(1)
        def st(p,d,L,t):
            d=unit(d*.5+np.stack([np.sign(p[:,0])*.42,-.8-0*p[:,0]-t*.5,.1-0*p[:,0]],1)*.45+rng.normal(size=p.shape)*.05);p=p+d*L[:,None];dd,ii=h.kd.query(p);nr=h.n[ii];s=((p-h.v[ii])*nr).sum(1);return p+nr*np.maximum(.035-s,0)[:,None]*(dd<.4)[:,None],d
        h.strands(name,rt,nr*.4+A([0,-1.,0]),rng.uniform(.32,.62,k)*min(1.4,.7+length*.35),np.full(k,width),tint(col,k),st,7,lambda P:unit(P-A([0,M[1]+.1,mz-.6])))
def brows(h,col,thick=1,lift=0,n=420,tilt=0):
    for q,s in(('l',1),('r',-1)):
        e=h.v[idx(f'helper-{q}-eye')].mean(0);t=rng.random(n);x=abs(e[0])-.2+.5*t;y=e[1]+.235+lift+.1*np.sin(np.pi*np.clip(t*.95+.05,0,1)*.85)-.05*t**3+tilt*(t-.5)+rng.normal(size=n)*.028*thick*(1-.6*t);p=np.stack([s*x,y,np.full(n,e[2]+.2)],1)
        dd,ii=h.kd.query(p,k=5);w=1/(dd+.02);w/=w.sum(1,keepdims=True);z=(h.v[ii][:,:,2]*w).sum(1);p[:,2]=z+.012;nr=h.n[ii[:,0]]
        step=lambda p,d,L,t:(p+d*L[:,None],unit(d*.8+A([s*.2,-.1,-.06])))
        h.strands('hair',p,np.stack([s*np.full(n,.8),.55-.7*t,nr[:,2]*.25],1),rng.uniform(.08,.14,n),np.full(n,.0055*thick),tint(col,n),step,3,lambda P:np.tile(A([0,.25,1.]),(len(P),1)))
def lashes(h,col=(.05,.03,.02),n=130,k=1):
    for q,s in(('l',1),('r',-1)):
        e=h.v[idx(f'helper-{q}-eye')];c=e.mean(0);R=(e[:,0].max()-e[:,0].min())/2;t=rng.random(n);b=h.v[:NB];x=c[0]+(t-.5)*2*R*.86;y=c[1]+.105*np.sqrt(np.clip(1-((t-.5)*1.9)**2,0,1));p=np.stack([x,y,np.full(n,c[2]+R*1.02)],1);_,ii=h.kd.query(p);p=h.v[ii]*.5+p*.5;p[:,2]=np.maximum(p[:,2],h.v[ii][:,2])+.005
        h.strands('hair',p,np.stack([(t-.5)*1.1,np.full(n,.05),np.ones(n)],1),np.full(n,.075*k),np.full(n,.0035),np.tile(A(col),(n,1)),lambda p,d,L,t:(p+d*L[:,None],unit(d+A([0,.35,0]))),3,lambda P:np.tile(A([0,.4,1.]),(len(P),1)))
def base(h):
    ey,c,ra=headframe(h);e=h.v[idx('helper-l-eye')];return {'head':c,'top':A([0,h.v[:NB][h.hd[:NB]>.8][:,1].max(),c[2]]),'eyeL':h.v[idx('helper-l-eye')].mean(0),'eyeR':h.v[idx('helper-r-eye')].mean(0),'eyeX':e.mean(0)+A([(e[:,0].max()-e[:,0].min())/2,0,0]),'side':c+A([ra[0],0,0]),'neck':h.j['neck'],'chest':A([0,h.j['l-shoulder'][1]-1.35,h.v[:NB][(np.abs(h.v[:NB,0])<.3)&(np.abs(h.v[:NB,1]-h.j['l-shoulder'][1]+1.35)<.3)][:,2].max()]),'shL':h.j['l-shoulder'],'shR':h.j['r-shoulder'],'pelvis':h.j['pelvis'],'elL':h.j['lE'],'elR':h.j['rE'],'wrL':h.j['lW'],'wrR':h.j['rW'],'kneeL':h.j['l-knee'],'kneeR':h.j['r-knee']}
def feet(h,name,off=.1,sole='leather2'):
    b=h.v[:NB]
    for sd,s in(('l',1),('r',-1)):
        q=b[(h.foot[:NB]>.55)&(b[:,0]*s>0)];an=h.j[sd+'-ankle'];ax=q[q[:,2]>q[:,2].max()-.4].mean(0)-an;ax[1]=0;ax=unit(ax);sx=np.cross([0,1,0],ax);t=(q-an)@ax;x=(q-an)@sx;y=q[:,1]-h.floor;t0,t1=t.min()-.1,t.max()+.12;S=np.linspace(t0,t1,34);Lo=[];Hi=[];Tp=[]
        for z in S:
            k=np.abs(t-np.clip(z,t0+.25,t1-.35))<.22;Lo.append(x[k].min());Hi.append(x[k].max());Tp.append(min(y[k].max(),1.15))
        from scipy.ndimage import gaussian_filter1d as gf
        Lo,Hi,Tp=[gf(A(z),2.2,mode='nearest') for z in(Lo,Hi,Tp)]
        def fn(u,v,sc=0,cap=9):
            i=lambda a:np.interp(v,np.linspace(0,1,34),a);z=t0+(t1-t0)*v;e=np.clip(1-np.abs(v*2-1)**7,0,1)**.5;th=u*2*np.pi;lo,hi,tp=i(Lo),i(Hi),i(Tp)+off;cx=(lo+hi)/2;w=(hi-lo)/2+off+sc;cs=np.cos(th);sn=np.sin(th);X=cx+np.sign(cs)*np.abs(cs)**.75*w*e;Y=np.where(sn>0,.16+(tp-.16)*np.abs(sn)**.8*(.35+.65*e),.16*(1-np.abs(sn)**.4));Y=np.minimum(Y,cap)+.018*np.sin(z*16)*(sn>.2)*(v>.45)*(v<.8);return an*A([1,0,1])+A([0,h.floor,0])+ax*z[:,None]+sx*X[:,None]+A([0,1,0])*Y[:,None]
        h.grid(name,fn,48,46,(2,2),True);h.grid(sole,lambda u,v:fn(u,v,.05,.17),40,30,(2,2),True)
def boots(h,name,top=.62,off=.13,foot=None):
    ky=h.j['l-knee'][1];ay=h.j['l-ankle'][1]
    for s in(1,-1):
        m=((h.shin+h.foot)[:NB]>.5)&(h.rest[:NB,0]*s>0)&(h.rest[:NB,1]<ay+(ky-ay)*top)&(h.rest[:NB,1]>ay-.12);h.shell(name,m,lambda r,u:off+.07*sm(r[:,1],ay+.4,ay+1.8)+.05*np.exp(-((r[:,1]-ay)/.35)**2),12,lambda v:.05*noise3(v*A([1,2.4,1]),3.2,5)*sm(-v[:,1],-h.floor-2.6,-h.floor-1.2),4,sub=1)
    feet(h,foot or name,off*.8)
def trousers(h,name,off=.09,uv_=6):
    m=((h.leg+h.shin+wsum(['pelvis','root','spine05']))[:NB]>.45)&(h.rest[:NB,1]<h.j['spine-1'][1]+.6);h.shell(name,m,off+.05,16,lambda v:.075*noise3(v*A([1,2.4,1]),2.6,8),uv_,rim=False,sub=1)
def torso(h,name,off,smooth,sleeve=0,uvs=7,noise=None,low=None,neck=.0,sub=0):
    w=(h.arm+h.fore+h.hand)[:NB];m=(w<.5)&((h.hd+h.neck)[:NB]<.55);r=h.rest[:NB]
    if sleeve:m=((h.hd+h.neck)[:NB]<.55)&(h.hand[:NB]<.35)
    m&=r[:,1]>(low if low is not None else h.j['pelvis'][1]-.2);m&=r[:,1]<h.j['neck'][1]+neck;h.shell(name,m,off,smooth,noise,uvs,sub=sub)
def wr(a,s,f=1.5):
    def g(v):
        q=noise3(v*A([1,2.2,1]),f,s);k=noise3(v*A([1.4,2.6,1.2]),f*2.1,s+1);return a*(1.7*(np.abs(q)**.7*np.sign(q))+.6*k)
    return g

if 0 in only: # Navarion: weathered knight
    t=macro('male',.34,.72,.05,.35);t.update({'chin/chin-width-incr':.45,'chin/chin-prominent-incr':.3,'nose/nose-hump-incr':.45,'head/head-square':.3,'eyebrows/eyebrows-trans-down':.6,'cheek/*cheek-bones-incr':.5,'cheek/*cheek-volume-decr':.4,'forehead/forehead-nubian-incr':.2})
    h=Hero(t,{'r':dict(at=(-.95,-4.0,1.75),pole=(-.6,-.2,-1),axis=(.12,.55,1),fwd=(-.05,-1,.45),curl=1.2),'l':dict(at=(1.25,-3.0,2.5),pole=(1,-.5,-.6),axis=(-.75,.45,.25),fwd=(-.35,-.35,1),curl=1.25)})
    face(h);H=(.23,.145,.09);skin(h,0,(.72,.52,.41),dict(lip=(.58,.34,.29),hair=H,stubble=.5,age=.75,scar=(.42,-.05),bag=.45,dirt=1))
    hair(h,5200,H,2.5,lambda p,d,t,ey,c,ra:np.stack([np.sign(p[:,0])*.35*(t<.3),-.75-.5*t+0*p[:,0],-.75*(t<.4)-.1+0*p[:,0]],1),.019,.80,.12)
    beard(h,5200,H,.5,.013);brows(h,A(H)*.8,1.35,-.03)
    trousers(h,'chain',.09,4);boots(h,'steel2',.97,.17);py=h.j['pelvis'][1];sy=h.j['l-shoulder'][1]
    torso(h,'chain',.16,16,1,4,wr(.02,5),py-.6,.35,1)
    skirt(h,'chain',py+.75,py-2.3,.2,.45,9,3,.1,uvs=(15,5));skirt(h,'cloth1',py+.8,py-2.95,.3,.55,8,5,.2,-.62,.62,(2.5,4),nu=70);skirt(h,'cloth1',py+.8,py-3.0,.3,.6,8,6,.2,np.pi-.7,np.pi+.7,(2.5,4),nu=70)
    w=(h.arm+h.fore)[:NB];r=h.rest[:NB];m=(w<.28)&((h.hd+h.neck)[:NB]<.25)&(r[:,1]>py+1.55)&(r[:,1]<h.j['neck'][1]-.35)&(np.abs(r[:,0])<1.55);h.shell('steel',m,lambda q,u:.34+.12*np.exp(-(q[:,0]/.4)**2)*(q[:,2]>0),44,None,4,sub=1)
    ring(h,'leather',py+.95,.36,.17);ring(h,'steel2',py+1.35,.28,.2);ring(h,'steel2',py+1.62,.27,.14)
    for q in((h.fore[:NB]>.6)&(r[:,0]>0),(h.fore[:NB]>.6)&(r[:,0]<0)):h.shell('steel',q,.22,18,None,3,sub=1)
    cloak(h,'cloak1',h.floor+.35,2.9,.42,1.0,4);cowl(h,'cloak1',.3,3,-.05)
    m=base(h);h.write(0,m)
if 1 in only: # Georgiana: hooded rogue
    t=macro('female',.1,.3,-.25,.4);t.update({'cheek/*cheek-bones-incr':.5,'chin/chin-triangle':.35,'nose/nose-scale-vert-decr':.2,'nose/nose-point-up':.3,'eyes/*eye-corner2-up':.45,'eyes/*eye-scale-incr':.12,'mouth/mouth-angles-up':.25,'eyebrows/eyebrows-angle-up':.4})
    h=Hero(t,{'r':dict(at=(-1.35,-2.75,2.2),pole=(-1,-.6,-.6),axis=(.25,.75,.75),fwd=(.35,-.45,.85),curl=1.2),'l':dict(at=(1.45,-3.7,.9),pole=(1,.1,-1),axis=(-.1,-.35,-1),fwd=(-.1,-1,.35),curl=1.2)})
    face(h);H=(.42,.13,.05);skin(h,1,(.83,.62,.51),dict(lip=(.70,.33,.30),hair=H,age=.08,freckle=.6,bag=.2,lid=1,scar=(-.55,-.42),dirt=.7))
    hair(h,6000,H,3.1,lambda p,d,t,ey,c,ra:np.stack([np.sign(p[:,0]+.12)*(.75 if t<.25 else .12)+0*p[:,0],-.45-.6*t+0*p[:,0],np.where(p[:,2]>c[2],.05,-.2)],1),.017,.76,.1,14);brows(h,A(H)*.95,.75,.03,330,tilt=.05)
    r=h.rest[:NB];py=h.j['pelvis'][1];trousers(h,'cloth2',.08);boots(h,'leather',.98,.13);torso(h,'cloth1',.15,40,1,6,wr(.05,2),py-.3,.05,1)
    w=(h.arm+h.fore)[:NB];m=(w<.45)&((h.hd+h.neck)[:NB]<.2)&(r[:,1]>py+.3)&(r[:,1]<h.j['l-shoulder'][1]+.35);h.shell('leather',m,.27,45,wr(.012,6,3),9,sub=1)
    skirt(h,'leather',py+.6,py-1.5,.14,.55,8,3,.1,.2,np.pi*.93,(5,2),nu=110);skirt(h,'leather',py+.6,py-1.5,.14,.55,8,9,.1,np.pi*1.07,2*np.pi-.2,(5,2),nu=110);skirt(h,'cloth1',py+.6,py-1.95,.1,.45,9,2,.16)
    ring(h,'leather2',py+.85,.27,.15);ring(h,'leather2',py+.55,.3,.08,tilt=.22)
    for q in((h.fore[:NB]>.6)&(r[:,0]>0),(h.fore[:NB]>.6)&(r[:,0]<0)):h.shell('leather',q,.12,10,None,5,sub=1)
    cloak(h,'cloak1',h.floor+1.6,3.6,.22,.9,8,.3,14);ey,c,ra=headframe(h)
    def hood(u,v):
        k=v;th=(u-.5)*2*(2.32+(np.pi-2.32)*sm(v,.02,.34));x=np.sin(th)*(ra[0]+.32+.1*np.sin(k*3));y=c[1]+.12+np.cos(th)*(ra[1]+.3)*1.0;z=c[2]+ra[2]*.62+.12-k*(ra[2]*1.62+.62);cl=np.sqrt(np.clip(1-np.clip(np.clip(k-.32,0,1)/.67,0,1)**2.3,0,1));x=x*cl;y=c[1]+(y-c[1])*np.where(y>c[1],.25+.75*cl,1)+.1*np.sin(k*3.1)-.55*np.clip(-np.cos(th),0,1)*(1-k*.2);e=.045*np.sin(th*5+k*7)+.03*np.sin(k*21+th*3);return np.stack([x*(1+e*.5),y+e,z],1)
    h.grid('cloak1',hood,120,60,(4,3),shade=lambda u,v:grey(.8+.15*np.sin(u*31+v*7)));cowl(h,'cloak1',.42,5,-.02)
    h.write(1,base(h))
if 2 in only: # Hollis: silver-haired wizard
    t=macro('female',.24,-.1,-.45,.55);t.update({'cheek/*cheek-bones-incr':.75,'cheek/*cheek-volume-decr':.4,'head/head-oval':.4,'chin/chin-height-incr':.15,'nose/nose-scale-horiz-decr':.3,'eyes/*eye-corner2-up':.5,'neck/neck-scale-vert-incr':.3})
    h=Hero(t,{'r':dict(at=(-1.5,-1.9,2.7),pole=(-1,-.9,-.3),axis=(0,1,.04),fwd=(.3,-.1,1),curl=1.15),'l':dict(at=(1.55,-1.5,2.7),pole=(1,-1,-.2),axis=(-.95,.15,.3),fwd=(.28,.35,.9),curl=.28,thumb=.1)})
    face(h);H=(.74,.70,.64);skin(h,2,(.86,.69,.60),dict(lip=(.68,.38,.36),hair=H,age=.32,bag=.3,lid=1.1,dirt=.35))
    hair(h,7500,H,6.0,lambda p,d,t,ey,c,ra:np.stack([np.sign(p[:,0]+.02)*(.8 if t<.12 else .03)+.12*np.sin(p[:,1]*2.4+p[:,0]*3),-.8+0*p[:,0],np.where(p[:,2]>c[2]+.2,-.35 if t<.3 else -.02,-.25 if t<.2 else 0)],1),.016,.80,.11,20);brows(h,A(H)*.72,.7,.04,300,tilt=.06)
    r=h.rest[:NB];py=h.j['pelvis'][1];sy=h.j['l-shoulder'][1];torso(h,'robe',.17,42,1,6,wr(.055,4),py,.12,1)
    skirt(h,'robe',py+1.35,h.floor+.06,.12,1.75,12,4,.34,uvs=(9,9),nu=300);skirt(h,'robe2',py+1.35,h.floor+.0,.2,1.9,7,7,.2,-.33,.33,(1.6,8),nu=60)
    for sd,s in(('l',1),('r',-1)):
        E,T=h.j[sd+'E'],h.j[sd+'W'];d=unit(T-E);dn=A([0,-1,0.]);dn=unit(dn-d*(dn@d));sx=np.cross(d,dn)
        def slv(u,v,E=E,T=T,d=d,dn=dn,sx=sx):
            th=u*2*np.pi;k=v;p=E+(T-E)*(k*.98)[:,None]-d*.25;ra_=.52+.25*k;dr=2.2*k**1.7*np.clip(np.cos(th),0,1)**1.4;e=.06*np.sin(th*6+k*4)*k;return p+(dn*(np.cos(th)*(ra_+e)+dr)[:,None])+sx*(np.sin(th)*(ra_+e))[:,None]
        h.grid('robe',slv,90,40,(4,4),True,shade=lambda u,v:grey(.82+.16*np.sin(u*2*np.pi*6+v*4)*v))
    ring(h,'gold',py+1.45,.2,.16,(8,.6));ring(h,'gold',py+1.05,.3,.07,(8,.4),tilt=-.25);cloak(h,'cloak1',h.floor+.12,3.0,.3,1.5,11,.34,14);cowl(h,'robe2',.3,8,0)
    h.write(2,base(h))
if 3 in only: # Jamison: old healer
    t=macro('male',.75,.15,.35,.12);t.update({'nose/nose-volume-incr':.55,'nose/nose-hump-incr':.3,'cheek/*cheek-volume-incr':.3,'eyes/*eye-bag-incr':.6,'mouth/mouth-angles-up':.5,'forehead/forehead-trans-backward':.2})
    h=Hero(t,{'r':dict(at=(-1.6,-1.7,2.8),pole=(-1,-.9,-.3),axis=(0,1,.05),fwd=(.25,-.05,1),curl=1.15),'l':dict(at=(1.05,-2.9,2.4),pole=(1,-.6,-.6),axis=(-.15,1,.1),fwd=(-.55,.05,.8),curl=.95)})
    face(h);H=(.70,.67,.62);skin(h,3,(.76,.55,.45),dict(lip=(.60,.36,.32),hair=H,age=1,bag=.5,stubble=.2,dirt=.3))
    ey,c,ra=headframe(h);hair(h,4600,H,2.4,lambda p,d,t,ey,c,ra:np.stack([np.sign(p[:,0])*.25*(t<.4)+.1*np.sin(p[:,1]*4),-.8+0*p[:,0],-.35*(t<.4)+0*p[:,0]],1),.018,.80,.14,12,1);beard(h,8000,H,2.3,.015);brows(h,H,1.9,-.01,560)
    r=h.rest[:NB];py=h.j['pelvis'][1];torso(h,'robe',.24,42,1,5,wr(.09,3),py,.12,1);skirt(h,'robe',py+1.2,h.floor+.12,.2,1.05,11,3,.3,uvs=(8,8),nu=280);skirt(h,'robe2',py+1.2,h.floor+.6,.3,1.1,7,6,.16,-.36,.36,(1.5,7),nu=60)
    for sd in'lr':
        E,T=h.j[sd+'E'],h.j[sd+'W'];d=unit(T-E);dn=A([0,-1,0.]);dn=unit(dn-d*(dn@d));sx=np.cross(d,dn)
        def slv(u,v,E=E,T=T,d=d,dn=dn,sx=sx):
            th=u*2*np.pi;k=v;p=E+(T-E)*(k*.95)[:,None]-d*.25;ra_=.58+.1*k;dr=.75*k**1.7*np.clip(np.cos(th),0,1)**1.3;e=.05*np.sin(th*6+k*6);return p+dn*(np.cos(th)*(ra_+e)+dr)[:,None]+sx*(np.sin(th)*(ra_+e))[:,None]
        h.grid('robe',slv,90,40,(4,4),True,shade=lambda u,v:grey(.8+.18*np.sin(u*2*np.pi*6+v*6)))
    ring(h,'leather',py+1.25,.27,.14);cloak(h,'cloak1',h.floor+.7,3.3,.34,1.0,14,.3,13);cowl(h,'cloak1',.45,9,.02);feet(h,'leather2',.1)
    h.write(3,base(h))
