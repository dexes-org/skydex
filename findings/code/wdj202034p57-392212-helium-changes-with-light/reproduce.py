#!/usr/bin/env python3
"""Reads the tables beside this file and prints the numbers quoted on the page (numpy only)."""
import csv,os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
def rd(f): return list(csv.DictReader(open(os.path.join(H,f))))
def wave(ph,y,e):
    A=np.c_[np.ones(len(ph)),np.cos(2*np.pi*ph),np.sin(2*np.pi*ph)]/e[:,None]; V=np.linalg.inv(A.T@A); c=V@(A.T@(y/e)); m=(y/e**2).sum()/(1/e**2).sum()
    return np.hypot(c[1],c[2]),np.sqrt((V[1,1]+V[2,2])/2),(np.arctan2(c[2],c[1])/2/np.pi)%1,(((y-m)/e)**2).sum(),((y/e-A@c)**2).sum()
for f,g,v in [('S11_lines.csv', ['lines'], 'strength_vs_mean_pct_of_continuum'), ('S11_light.csv', ['band'], 'brightness_vs_mean_pct')]:
    r=rd(f)
    for k in dict.fromkeys(tuple(x[a] for a in g) for x in r):
        q=[x for x in r if tuple(x[a] for a in g)==k]; p,y,e=(np.array([float(x[a]) for x in q]) for a in ('phase',v,'error'))
        print('%-60s half swing %.2f +- %.2f, highest at phase %.2f, chi2 steady %.0f, with the clock %.0f, points %d'%((' / '.join(k),)+wave(p,y,e)+(len(q),)))
