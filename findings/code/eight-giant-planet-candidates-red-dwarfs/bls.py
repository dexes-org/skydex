import numpy as np,numba as nb,pandas as pd
def prep(L):
    "join light curves of one star: per (field,rcid,fid) median-subtracted, error floor from scatter; returns t,x,e,fid"
    T=[];X=[];E_=[];F=[]
    for l in L:
        k=(l['catflags']==0)&(l['magerr']<.25)&np.isfinite(l['hmjd'])&np.isfinite(l['mag']);t=l['hmjd'][k];m=l['mag'][k].astype(float);e=l['magerr'][k].astype(float)
        if len(t)<40:continue
        x=m-np.median(m);s=1.48*np.median(abs(x));e=np.maximum(e,0);f=max(1.,s/np.median(e));T.append(t);X.append(x);E_.append(e*f);F.append(np.full(len(t),l['fid']))
    if not T:return None
    t,x,e,f=map(np.concatenate,(T,X,E_,F));o=np.argsort(t);return t[o],x[o],e[o],f[o]
@nb.njit(fastmath=True,cache=True)
def coarse(tl,wl,f0,df,n,nb_,ndur,wt,wx):
    "fold only the faint points; score = best sum in a window of nb bins; then expected"
    out=np.zeros(n,np.float32);h=np.zeros(nb_+4)
    for i in range(n):
        f=f0+i*df;h[:]=0
        for j in range(len(tl)):
            p=tl[j]*f;p-=np.floor(p);h[int(p*nb_)]+=wl[j]
        h[nb_]=h[0];b=0.
        for k in range(nb_):
            v=h[k]+h[k+1]
            if v>b:b=v
        out[i]=b
    return out
@nb.njit(fastmath=True,cache=True)
def full(t,x,w,P,q,npb):
    "box fit at one period: returns best SNR, phase, depth, n_in; duration set given (fraction q)"
    n=len(t);f=1/P;bb=np.zeros((3,npb*2))
    for j in range(n):
        p=t[j]*f;p-=np.floor(p);k=int(p*npb);bb[0,k]+=w[j];bb[1,k]+=w[j]*x[j];bb[2,k]+=1
    for r in range(3):
        for k in range(npb):bb[r,k+npb]=bb[r,k]
    m=max(1,int(round(q*npb)));best=0.;bp=0;bd=0.;bn=0.
    W=0.;Y=0.
    for k in range(npb):W+=bb[0,k];Y+=bb[1,k]
    a=0.;b=0.;c=0.
    for k in range(m):a+=bb[0,k];b+=bb[1,k];c+=bb[2,k]
    for k in range(npb):
        if c>=5 and a>0 and W-a>0:
            d=b/a-(Y-b)/(W-a);s=d/np.sqrt(1/a+1/(W-a))
            if s>best:best=s;bp=k;bd=d;bn=c
        a+=bb[0,k+m]-bb[0,k];b+=bb[1,k+m]-bb[1,k];c+=bb[2,k+m]-bb[2,k]
    return best,(bp+m/2)/npb,bd,bn
def search(t,x,e,Pmin=.8,Pmax=12.,M=.5,R=.5,ntop=300):
    z=np.clip(x,-3*e,1.5*0+1.)/e;t=t-t[0];T=t[-1];lo=z>2.
    if lo.sum()<4:return None
    q0=lambda P:1.0*0.0427*(R)*(M)**(-1/3)*P**(-2/3)*1.8  # duration/period for central transit incl planet ~ (R*(1+k))/(pi a)
    wl=np.minimum(z[lo],5.);res=[]
    for a,b in((Pmin,2.),(2.,5.),(5.,Pmax)):
        q=q0((a*b)**.5);nbin=max(20,int(1.4/q));df=q/3/T;n=int((1/a-1/b)/df)+1;c=coarse(t[lo],wl,1/b,df,n,nbin,2,0.,0.);k=np.argpartition(-c,min(ntop,n-1))[:ntop]
        for i in k:res.append((1/b+i*df,df,q))
    w=1/e**2;xx=np.minimum(x,.6);B=(0,)
    for f,df,q in res:
        for g in np.linspace(f-df,f+df,5):
            for qq in(q,q*.6):
                s=full(t,xx,w,1/g,qq,int(5/qq))
                if s[0]>B[0]:B=(s[0],1/g,s[1],s[2],s[3],qq)
    return B
