"""Count X-rays at J0821 in each Swift XRT observation of target 00038140, and list UVOT images."""
import sys,re,os,concurrent.futures as cf;from swfind import *
from astropy.io import fits;from astropy.wcs import WCS;from scipy.stats import poisson
def find(m): return [p for p in ls(f'swift/data/obs/{m}/') if '/00038140' in p]
ms=[f'{y}_{m:02d}' for y in range(2008,2013) for m in range(1,13)]
with cf.ThreadPoolExecutor(20) as ex:O=sorted(sum(ex.map(find,ms),[]))
print(O)
def get(k):
    f=k.split('/')[-1]
    if not os.path.exists(f):open(f,'wb').write(s.get(S+k,timeout=90).content)
    return f
for p in O:
    L=ls(p+'xrt/event/');I=ls(p+'xrt/products/')
    for k in [x for x in L if re.search(r'xpc.*po_cl\.evt',x)]:
        h=fits.open(get(k));t=h['EVENTS'].data;hd=h['EVENTS'].header
        i=[j for j in range(1,hd['TFIELDS']+1) if hd[f'TTYPE{j}'] in('X','Y')]
        w=WCS(naxis=2);w.wcs.ctype=[hd[f'TCTYP{j}'] for j in i];w.wcs.crval=[hd[f'TCRVL{j}'] for j in i];w.wcs.crpix=[hd[f'TCRPX{j}'] for j in i];w.wcs.cdelt=[hd[f'TCDLT{j}'] for j in i]
        x,y=w.wcs_world2pix(125.351638,23.8002,1);d=np.hypot(t['X']-x,t['Y']-y)*abs(w.wcs.cdelt[0])*3600;e=(t['PI']>=30)&(t['PI']<1000)&(t['GRADE']<=12)
        n=(e&(d<35)).sum();b=(e&(d>90)&(d<220)).sum();B=b*35**2/(220**2-90**2);h1=(e&(d<35)&(t['PI']<200)).sum()
        print(k.split('/')[-1],hd['DATE-OBS'],'exp',round(hd['EXPOSURE']),'src',n,'bkg',round(B,1),'rate/ks',round((n-B)/hd['EXPOSURE']*1e3,2),'logP',poisson.logsf(n-1,B).round(1)/2.303,'0.3-2keV',h1)
    print('  uvot',[x.split('/')[-1] for x in ls(p+'uvot/image/') if '_sk' in x],[x.split('/')[-1] for x in I][:4])
