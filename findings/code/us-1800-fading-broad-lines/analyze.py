"""US 1800: every number in the write-up. Needs numpy only. Run: python3 analyze.py
Part 1: broad-line fade between the 2002 and 2024 spectra, scaled to the same narrow [O III] 5007 flux.
Part 2: yearly light curve. Part 3: the same measurement on neighbours."""
import csv,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));C=299792.458
def load(f):return list(csv.DictReader(open(os.path.join(H,f))))
SP={}
for y in('2002','2024'):
    r=[x for x in load('spectra.csv') if x['spectrum']==y];SP[y]=[np.array([float(x[k]) for x in r]) for k in('wavelength_A','flux','ivar')]
def fit(A,y,v):
    M=(A*v[:,None]).T@A;p=np.linalg.solve(M,(A*v[:,None]).T@y);c=(v*(y-A@p)**2).sum()
    return p,np.sqrt(np.diag(np.linalg.inv(M))*max(1,c/(len(y)-A.shape[1]))),c
def zero(y):
    """Redshift from the peak of [O III] 5007"""
    w,f,v=SP[y];q=(w/1.134>4995)&(w/1.134<5030)&(v>0);x=w[q];i=np.argmax(f[q]);s=slice(max(0,i-4),i+5);g=f[q][s]-np.median(f[q]);return (x[s]*g).sum()/g.sum()/5008.24-1
def area(y,z,win,side,mask=()):
    """Flux above a straight continuum drawn between two side bands, no line model"""
    w,f,v=SP[y];r=w/(1+z);c=np.zeros(r.size,bool)
    for a,b in side:c|=(r>a)&(r<b)
    c&=v>0;q=(r>win[0])&(r<win[1])&(v>0)
    p=np.polyfit(r[c],f[c],1);k=q.copy()
    for a,b in mask:k&=~((r>a)&(r<b))
    dw=np.gradient(w);sig=np.std(f[c]-np.polyval(p,r[c]));e=sig*np.sqrt((dw[k]**2).sum())
    return ((f-np.polyval(p,r))*dw)[k].sum(),np.hypot(e,sig/np.sqrt(c.sum())*dw[k].sum())
def gau(r,l,s):return np.exp(-.5*((r-l)/s)**2)
def broad(y,z,line):
    """Model fit: one broad Gaussian (width and shift searched) plus narrow lines and a curved continuum"""
    l0,lo,hi,N=dict(Hb=(4862.7,4600,5130,(4862.7,4960.3,5008.2)),Ha=(6564.6,6270,6860,(6564.6,6549.9,6585.3,6718.3,6732.7,6302.)))[line]
    w,f,v=SP[y];r=w/(1+z);q=(r>lo)&(r<hi)&(v>0);q&=~((r>4905)&(r<4935));r,f,v=r[q],f[q],v[q];t=(r-l0)/100;b=None
    for ns in(150,220,300,380):
        nar=[gau(r,l,l*ns/C) for l in N]
        for fw in range(2000,9001,500):
            for sh in(-800,-400,0,400,800):
                s=l0*fw/2.3548/C;A=np.c_[gau(r,l0*(1+sh/C),s),np.ones(r.size),t,t*t,np.array(nar).T];p,e,c=fit(A,f,v)
                if b is None or c<b[0]:b=(c,p[0]*s*2.5066*(1+z),e[0]*s*2.5066*(1+z),fw)
    return b[1:]
if __name__=='__main__':
    O={};R={}
    for y in SP:
        z=zero(y);O[y]=area(y,z,(4990,5030),((4978,4988),(5035,5060)))
        R[y]=dict(Hb=area(y,z,(4790,4935),((4740,4785),(5060,5120)),((4854,4871),(4905,4935))),Ha=area(y,z,(6470,6660),((6400,6450),(6760,6800)),((6542,6556),(6558,6571),(6578,6592))),fHb=broad(y,z,'Hb'),fHa=broad(y,z,'Ha'))
        print(y,'z([O III]) = %.4f'%z,' [O III] 5007 = %.0f +- %.0f'%O[y],*[f'{k} {v[0]:.0f}+-{v[1]:.0f}'+(f' FWHM {v[2]}' if len(v)>2 else '') for k,v in R[y].items()])
    k=O['2002'][0]/O['2024'][0];print('scale applied to 2024: %.3f'%k)
    for n,t in(('Hb','H-beta, no line model'),('fHb','H-beta, fitted'),('Ha','H-alpha, no line model'),('fHa','H-alpha, fitted')):
        a,b=R['2002'][n],R['2024'][n];x=a[0]/b[0];print('%s: fell by %.1f (+- %.1f) scaled to [O III]; %.1f as calibrated'%(t,x/k,x/k*np.hypot(a[1]/a[0],b[1]/b[0]),x))
    print('broad H-beta / [O III]: 2002 %.2f, 2024 %.2f'%tuple(R[y]['fHb'][0]/O[y][0] for y in SP))
    L=load('light_curve.csv')
    for b in dict.fromkeys(r['band'] for r in L):
        q=[(float(r['year']),float(r['mag'])) for r in L if r['band']==b];f=max(q,key=lambda s:s[1]);print(f'{b}: first {q[0][0]:.1f} {q[0][1]:.2f}, faintest {f[0]:.1f} {f[1]:.2f}, last {q[-1][0]:.1f} {q[-1][1]:.2f}')
    N=load('neighbours.csv')
    for s in dict.fromkeys(r['survey'] for r in N):
        q=[r for r in N if r['survey']==s];o=np.array([float(r['change_mag']) for r in q if r['target']=='no']);t=[float(r['change_mag']) for r in q if r['target']=='yes'][0]
        print(f'{s}: US 1800 {t:+.2f} mag; {len(o)} neighbours median {np.median(o):+.3f}, largest {abs(o).max():.3f}')
