"""Refit the orbit(s) in this folder and print the elements and the predicted position.

Needs numpy, scipy, pandas, numba, jplephem and JPL's de440s.bsp
(https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp); set DE440S to its path.
"""
import os, sys, json, datetime
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import orbit as ob

O = pd.read_csv(os.path.join(HERE, 'observations.csv'), dtype={'station': str, 'tracklet': str})
S = pd.read_csv(os.path.join(HERE, 'stations.csv'), dtype={'station': str}).set_index('station')
seeds = json.load(open(os.path.join(HERE, 'seeds.json')))
iso = lambda t: (datetime.datetime(1858, 11, 17) + datetime.timedelta(days=float(t))).date().isoformat()

def vectors(g):
    t = ob.tdb(g.mjd_utc.values); P = ob.earth(t)
    for k, (_, r) in enumerate(g.iterrows()):
        if r.station == 'C51': P[k] += np.array([r.sat_x, r.sat_y, r.sat_z]) / ob.AU
        else: s = S.loc[r.station]; P[k] += ob.topo(r.mjd_utc, s.lon, s.rho_cos, s.rho_sin)
    return t, P, ob.unit(g.ra.values, g.dec.values)

def solve(g, seed):
    t, P, U = vectors(g); o = ob.Obs(t, P, U, g.sigma.values); t0 = seed['epoch_mjd']
    st, chi = ob.fit(np.array(seed['state']), t0, o)
    z = o.unsort(o.wres(st, t0).reshape(-1, 2)); key = (g.tracklet + g.station + np.floor(g.mjd_utc - 0.7).astype(str)).values
    Z = pd.DataFrame(z).groupby(key); chi_t = ((Z.mean().mul(np.sqrt(Z.size()), axis=0) ** 2).sum().sum()) / max(2, 2 * Z.ngroups - 6)
    return st, t0, ob.modes(st, t0, o, max(1., np.sqrt(chi_t))), np.sqrt((o.res(st, t0) ** 2).mean())

for nm, seed in seeds.items():
    g = O[O.name == nm].reset_index(drop=True); use = g[g.used == 1].reset_index(drop=True)
    st, t0, MD, rms = solve(use, seed); el = ob.elements(st)
    print(f"{nm}: {len(use)} positions over {np.ptp(use.mjd_utc.values):.1f} d, rms {rms:.2f} arcsec")
    print(f"  q={el['q']:.5f} au  e={el['e']:.5f}  i={el['i']:.4f}  node={el['node']:.4f}  peri={el['peri']:.4f} deg  P={el['P']:.3f} yr  perihelion {iso(t0 - el['dtp'])}  T_J={ob.tisserand(el['a'], el['e'], el['i']):.3f}")
    sub = use[use.source.isin(['ITF', 'MPC'])].reset_index(drop=True)
    if len(sub) < len(use):
        s2, _, _, _ = solve(sub, seed); h = use[~use.source.isin(['ITF', 'MPC'])].reset_index(drop=True)
        d = np.hypot(*ob.Obs(*vectors(h)).res(s2, t0).reshape(-1, 2).T)
        print(f"  {len(h)} extra positions lie {d.min():.2f}-{d.max():.2f} arcsec from the orbit fitted without them")
    E = ob.ephemeris(st, t0, MD, [seed['predict_mjd']])[0]
    print(f"  {iso(seed['predict_mjd'])}: RA {E['ra'][0]:.3f}  Dec {E['dec'][0]:+.3f} deg  1-sigma {E['sig_major'][0]:.1f} arcsec")
