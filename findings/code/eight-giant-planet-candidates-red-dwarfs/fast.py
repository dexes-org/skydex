"Fast version of v2.py: FFT starspot fit, integer-phase coarse search, screened refinement."
import numpy as np,numba as nb
from scipy.fft import rfft,next_fast_len
from bls import prep
@nb.njit(cache=True)
def ls(t,x,w,f0,df,n):
    "weighted sinusoid power on a frequency grid"
    o=np.zeros(n);W=w.sum()
    for i in range(n):
        f=2*np.pi*(f0+i*df);C=S=CC=SS=CS=XC=XS=0.
        for j in range(len(t)):
            c=np.cos(f*t[j]);s=np.sin(f*t[j]);C+=w[j]*c;S+=w[j]*s;CC+=w[j]*c*c;SS+=w[j]*s*s;CS+=w[j]*c*s;XC+=w[j]*x[j]*c;XS+=w[j]*x[j]*s
        CC-=C*C/W;SS-=S*S/W;CS-=C*S/W;d=CC*SS-CS*CS
        if d>1e-12:o[i]=(SS*XC*XC+CC*XS*XS-2*CS*XC*XS)/d
    return o
@nb.njit(cache=True)
def grid(k,w,wx,n):
    a=np.zeros(n);b=np.zeros(n)
    for j in range(len(k)):a[k[j]]+=w[j];b[k[j]]+=wx[j]
    return a,b
def lsfft(u,x,w,f0,f1,over=4,h=.04):
    "weighted sinusoid power on a grid of frequencies, by FFT of the data binned to h days"
    T=u[-1]+h;n=next_fast_len(int(np.ceil(over*T/h)),real=True);k=np.rint(u/h).astype(np.int64);a,b=grid(k,w,w*x,n)
    A=rfft(a);B=rfft(b);df=1/(n*h);i=np.arange(int(np.ceil(f0/df)),int(f1/df));A2=A[2*i];C=A[i].real;S=-A[i].imag;W=w.sum()
    CC=(W+A2.real)/2-C*C/W;SS=(W-A2.real)/2-S*S/W;CS=-A2.imag/2-C*S/W;d=CC*SS-CS*CS;Xc=B[i].real;Xs=-B[i].imag
    m=d>1e-6*W*W;p=np.zeros(len(i));p[m]=((SS*Xc*Xc+CC*Xs*Xs-2*CS*Xc*Xs)[m])/d[m];return i*df,p
def slow(u,y):
    "30 d running median"
    b=(u/30).astype(int);e=np.flatnonzero(np.r_[True,np.diff(b)>0,True]);c=[];v=[]
    for i,j in zip(e[:-1],e[1:]):
        if j-i>=8:c.append((b[i]+.5)*30);v.append(np.median(y[i:j]))
    return y-np.interp(u,c,v) if len(c)>3 else y
def white(t,x,e,nmax=3):
    u=t-t[0];y=slow(u,x);tot=0
    for k in range(nmax):
        y0=y-np.median(y);s=1.48*np.median(abs(y0));cl=np.clip(y0,-2.5*s,2.5*s);w=1/np.maximum(e,s*.5)**2;cl=cl-(w*cl).sum()/w.sum()
        f,p=lsfft(u,cl,w,1/60,1.05);i=p.argmax();chi=(w*cl*cl).sum()
        if p[i]/max(chi-p[i],1e-9)*min(len(cl),700)/2<18:break
        df=f[1]-f[0];g=np.linspace(f[i]-df,f[i]+df,17);q=ls(u,cl,w,g[0],g[1]-g[0],17);F=g[q.argmax()];a=2*np.pi*F*u
        A=np.c_[np.ones(len(u)),np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)];Aw=A*w[:,None];y=y-A@np.linalg.solve(A.T@Aw+1e-9*np.eye(5)*w.sum(),Aw.T@cl);tot+=1
    y=y-np.median(y);s=1.48*np.median(abs(y));return y,s*np.clip(e/np.median(e),.7,3),tot
@nb.njit(fastmath=True,cache=True)
def coarse(tl,wl,f0,df,n,nbin,out):
    m=len(tl);ph=np.empty(m,np.uint64);st=np.empty(m,np.uint64);S=2.**63;h=np.zeros(nbin+2,np.float32);ix=np.empty(m,np.int64);wf=wl.astype(np.float32)
    for j in range(m):
        a=tl[j]*f0;a-=np.floor(a);b=tl[j]*df;b-=np.floor(b);ph[j]=np.uint64(a*S);st[j]=np.uint64(b*S)
    M=np.uint64(2**63-1);sh=np.uint64(43);sh2=np.uint64(20);N=np.uint64(nbin)
    for i in range(n):
        for j in range(m):
            p=ph[j]&M;ix[j]=np.int64(((p>>sh)*N)>>sh2);ph[j]=p+st[j]
        for j in range(m):h[ix[j]+1]+=wf[j]
        h[0]=h[nbin];h[nbin+1]=h[1];b=np.float32(0)
        for j in range(m):
            k=ix[j]+1;v=h[k]+max(h[k-1],h[k+1])
            if v>b:b=v
        for j in range(m):h[ix[j]+1]=0
        out[i]=b
@nb.njit(fastmath=True,cache=True)
def full(t,w,wx,f,q,npb,B):
    n=len(t)
    m=max(1,int(round(q*npb)));L=npb+m
    for k in range(L):B[0,k]=0;B[1,k]=0;B[2,k]=0
    W=0.;Y=0.
    for j in range(n):
        p=t[j]*f;p-=np.floor(p);k=int(p*npb);B[0,k]+=w[j];B[1,k]+=wx[j];B[2,k]+=1;W+=w[j];Y+=wx[j]
    for k in range(m):
        B[0,npb+k]=B[0,k];B[1,npb+k]=B[1,k];B[2,npb+k]=B[2,k]
    a=0.;b=0.;c=0.;best=0.;bp=0;bd=0.;bn=0.
    for k in range(m):a+=B[0,k];b+=B[1,k];c+=B[2,k]
    for k in range(npb):
        if c>=5 and a>0 and W-a>0:
            d=b/a-(Y-b)/(W-a)
            if d>0:
                s=d*d*a*(W-a)/W
                if s>best:best=s;bp=k;bd=d;bn=c
        a+=B[0,k+m]-B[0,k];b+=B[1,k+m]-B[1,k];c+=B[2,k+m]-B[2,k]
    return np.sqrt(best),(bp+m/2)/npb,bd,bn
@nb.njit(fastmath=True,cache=True)
def refine(t,w,wx,F,DF,Q,keep):
    "score each listed frequency once, then a finer look at the best ones"
    n=len(F);B=np.zeros((3,4000));s=np.zeros(n)
    for i in range(n):s[i]=full(t,w,wx,F[i],Q[i],int(3/Q[i]),B)[0]
    o=np.argsort(-s)[:keep];best=(0.,0.,0.,0.,0.,0.)
    for i in o:
        for a in range(-2,3):
            f=F[i]+a*DF[i]/2
            for r in(1.,.6):
                q=Q[i]*r;v=full(t,w,wx,f,q,int(5/q),B)
                if v[0]>best[0]:best=(v[0],1/f,v[1],v[2],v[3],q)
    return best
def search(t,x,e,Pmin=.8,Pmax=12.,M=.5,R=.5,ntop=300,keep=100):
    z=np.clip(x,-3*e,1.)/e;t=t-t[0];T=t[-1];lo=z>2.
    if lo.sum()<4:return None
    tl=t[lo];wl=np.minimum(z[lo],5.);FF=[];DD=[];QQ=[]
    for a,b in((Pmin,2.),(2.,5.),(5.,Pmax)):
        q=.0427*R*M**(-1/3)*(a*b)**(-1/3)*1.8;nbin=max(20,int(1.4/q));df=q/3/T;n=int((1/a-1/b)/df)+1;c=np.empty(n,np.float32);coarse(tl,wl,1/b,df,n,nbin,c);k=np.argpartition(-c,min(ntop,n-1))[:ntop];FF.append(1/b+k*df);DD.append(np.full(len(k),df));QQ.append(np.full(len(k),q))
    w=1/e**2;xx=np.minimum(x,.6);return refine(t,w,w*xx,*map(np.concatenate,(FF,DD,QQ)),keep)
