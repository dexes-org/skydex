"""Run from repository root with numpy and scipy. Parent data and fit conventions: PR 6612."""
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

root = Path("findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple")
z, g, t = [np.genfromtxt(root/name, delimiter=",", names=True, dtype=None,
                         encoding="utf8") for name in ("ztf.csv","gaia_g.csv","tess_s91.csv")]
time = np.concatenate([a["bjd_tdb"] for a in (z,g,t)])
flux = np.concatenate([a["rel_flux"] for a in (z,g,t)])
band = np.r_[1*(z["band"]=="zr"), np.full(len(g),2), np.full(len(t),3)]
f = t["rel_flux"]
sigma = np.r_[np.maximum(z["rel_err"],np.where(band[:len(z)]==0,.05,.02)),
              np.maximum(g["rel_err"],.015),
              np.full(len(t),1.4826*np.median(abs(f-np.median(f))))]
cycle = np.rint((time-2460775.31398)/.840017)
dt = (time-2460775.31398-cycle*.840017)*1440
# Fixed-cycle local fits. Retain a wide margin around the eclipse.
keep = abs(dt)<160
dt,cycle,time,flux,band,sigma = [x[keep] for x in (dt,cycle,time,flux,band,sigma)]
inc = np.deg2rad(86.95)
parallax, photocentre = 9.423486, 1.362611

def orbit(time, period=1152.5336, e=.67315, omega=279.78345, offset=0):
    w = np.deg2rad(omega)
    M = 2*np.pi*(time-2457936.875-456.05325-offset)/period
    E = M.copy()
    for _ in range(15):
        E -= (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    assert np.max(abs(E-e*np.sin(E)-M))<1e-10
    x,y = np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
    u,v = x*np.cos(w)-y*np.sin(w),x*np.sin(w)+y*np.cos(w)
    return v,np.column_stack([u,v*np.cos(inc)])

def fit(mask, wave, fixed=None):
    def residual(p):
        dp,epoch,width,q = p[:4]
        amp = p[8] if fixed is None else fixed
        d = dt-epoch-cycle*dp*.00144-amp*wave
        shape = np.clip((1-2*abs(d)/width)/(1-q),0,1)
        return ((flux-1+p[4:8][band]*shape)/sigma)[mask]
    best = None
    for start in [-4,0,4]:
        p = [0,0,62,.14,.31,.30,.25,.215,start]
        lo = [-6,-15,35,0,0,0,0,0,-12]
        hi = [6,15,90,.8,1,1,1,1,12]
        if fixed is not None:
            p,lo,hi = p[:-1],lo[:-1],hi[:-1]
            p[0] = start/2
        r = least_squares(residual,p,bounds=(lo,hi),loss="soft_l1",f_scale=2,
                          x_scale="jac",max_nfev=1000)
        if r.success and (best is None or r.cost<best.cost):
            best = r
    assert best is not None
    return best

wave,xy = orbit(time)
rho = np.linalg.norm(xy,axis=1)
all_data = band>=0
dips = (band==2)&(flux<.90)
def shifts(amp, projection):
    a = abs(amp)*60/499.004784*parallax/np.sin(inc)
    factor = (1/flux[dips]-1)*projection[dips]
    return np.outer(factor,[abs(a-photocentre),a+photocentre])

def geometry(xy):
    vec = xy[dips]*(1/flux[dips,None]-1)
    norm = np.linalg.norm(vec,axis=1)
    ang = np.rad2deg(np.arccos(np.clip(vec[0]@vec[2]/(norm[0]*norm[2]),-1,1)))
    return np.array([norm[0]/norm[1],norm[0]/norm[2],ang])

print("ratios 1/2, 1/3 and angle 1-3",geometry(xy))
print("static blend ratios",geometry(np.ones_like(xy))[:2])
for label,mask in [('all',all_data),('omit Gaia',band!=2),('omit ZTF',band>=2)]:
    result = fit(mask,wave)
    print(label,result.x, 'twice loss gain',2*(fit(mask,wave,0).cost-result.cost))
    if label=='all':
        amp = result.x[-1]
        print('formal error',np.sqrt(np.linalg.pinv(result.jac.T@result.jac)[-1,-1]))
        print('BJD, flux, projection, same/opposite shifts (mas)')
        print(np.c_[time[dips],flux[dips],rho[dips],shifts(amp,rho)].tolist())
        print('RV km/s',2*np.pi*abs(amp)*60*299792.458/(1152.5336*86400*np.sqrt(1-.67315**2)))
        dark = photocentre/parallax*np.sin(inc)*499.004784/60
        print('dark amplitude',dark,'loss penalties',
              [2*(fit(mask,wave,a).cost-result.cost) for a in [dark,-dark]])

# Remove whole non-TESS eclipse cycles, including any repeated exposures.
values = []
for k in np.unique(cycle[(abs(dt)<60)&(band<3)]):
    r = fit((cycle!=k)|(band==3),wave)
    values.append(r.x[-1])
    print('omit',int(k),r.x[-1])
print('deletion range',min(values),max(values))
for change in [dict(period=1152.5336+s*16.595) for s in [-1,1]] + [
        dict(e=.67315+s*.129) for s in [-1,1]] + [
        dict(offset=s*50) for s in [-1,1]] + [dict(omega=279.78345+s*15) for s in [-1,1]]:
    v,r = orbit(time,**change)
    a = fit(all_data,v).x[-1]
    print(change,a,geometry(r),shifts(a,np.linalg.norm(r,axis=1)).round(3).tolist())

# Joint sensitivity experiment, uniform box, not a posterior.
rng = np.random.default_rng(12431632)
p,e,i,w,h = rng.uniform(-1,1,(5,100000))
M = 2*np.pi*(time[dips,None]-2457936.875-456.05325-50*h)/(1152.5336+16.595*p)
e = .67315+.129*e
E = M.copy()
for _ in range(15):
    E -= (E-e*np.sin(E)-M)/(1-e*np.cos(E))
assert np.max(abs(E-e*np.sin(E)-M))<1e-10
w = np.deg2rad(279.78345+15*w)
a,b = np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
u = a*np.cos(w)-b*np.sin(w)
v = (a*np.sin(w)+b*np.cos(w))*np.cos(np.deg2rad(86.95+4*i))
angle = np.rad2deg(np.arctan2(abs(u[0]*v[2]-v[0]*u[2]),u[0]*u[2]+v[0]*v[2]))
print('angle stress test',np.percentile(angle,[0,5,50,95,100]),np.sum(angle>150),np.sum(angle>90))
