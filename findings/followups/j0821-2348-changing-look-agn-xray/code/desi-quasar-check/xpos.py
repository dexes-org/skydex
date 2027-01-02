"""Do the Swift photons centre on J0821, and how often does a random spot at the same off-axis angle hold as many?"""
import glob,numpy as np
from astropy.io import fits;from astropy.wcs import WCS
ra0,de0=125.351638,23.8002;E=[];C=[];tot=0
for f in sorted(glob.glob('*xpcw3po_cl.evt.gz')):
    h=fits.open(f)['EVENTS'];t=h.data;hd=h.header;i=[j for j in range(1,hd['TFIELDS']+1) if hd[f'TTYPE{j}'] in('X','Y')]
    w=WCS(naxis=2)
    for a,b in(('ctype','TCTYP'),('crval','TCRVL'),('crpix','TCRPX'),('cdelt','TCDLT')):setattr(w.wcs,a,[hd[f'{b}{j}'] for j in i])
    e=(t['PI']>=30)&(t['PI']<1000)&(t['GRADE']<=12);r,d=w.wcs_pix2world(t['X'][e],t['Y'][e],1)
    E.append(np.c_[(r-ra0)*np.cos(np.radians(de0))*3600,(d-de0)*3600]);C.append(((hd['RA_PNT']-ra0)*np.cos(np.radians(de0))*3600,(hd['DEC_PNT']-de0)*3600))
A=np.concatenate(E);x=y=0
for _ in range(50):
    k=np.hypot(A[:,0]-x,A[:,1]-y)<30;x,y=A[k].mean(0)
n=k.sum();print('centroid offset arcsec',x.round(1),y.round(1),'sep',np.hypot(x,y).round(1),'n',n,'stat err/axis',(A[k].std(0)/n**.5).round(1))
c=np.mean(C,0);R=np.hypot(*c);print('off-axis arcmin',R/60);cnt=[]
for th in np.linspace(0,2*np.pi,3600):
    for rr in(R-60,R,R+60):
        p=c+rr*np.array([np.cos(th),np.sin(th)])
        if np.hypot(*p)>75:cnt.append((np.hypot(*(A-p).T)<35).sum())
cnt=np.array(cnt);print('random circles',len(cnt),'median',np.median(cnt),'max',cnt.max(),'frac>=57',(cnt>=57).mean())
