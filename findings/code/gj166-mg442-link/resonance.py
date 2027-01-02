"""Integrate a supplied ensemble with the giants and massless particles. Simulation time is in days."""

from solve import *
from time import time, perf_counter
import rebound, sys
from scipy.integrate import solve_ivp

AU0 = 61200.0
names = [10, 1, 2, 3, 4, 5, 6, 7, 8]
dyn = Path("work/integration")
so = "X Y Z VX VY VZ".split()
chants = {
    "Pluto": (3, 2),
    "2000QN252": (5, 4),
    "2011KW48": (3, 2),
    "2002GJ166": (3, 2),
    "2002GJ166_detuned": (3, 2),
}
files = dict(
    short28="front28.csv",
    front28="front28.csv",
    back28="front28.csv",
    long28="long28.csv",
    post28="post28.csv",
)
settings = dict(
    short28=(0.25, 2e5, 32, 5.0, 1e5),
    front28=(0.4, 1e7, 32, 30.0, 2.5e5),
    back28=(-0.25, 1e7, 32, 25.0, 2.5e5),
    long28=(0.4, 1e8, 3, 80.0, 5e5),
    post28=(0.35, 1e7, 23, 35.0, 2.5e5),
)


def bodies(t):
    return np.array(
        [
            np.r_[pos, vel] / au
            for pos, vel in [
                eph[0, k].compute_and_differentiate(t + 2400000.5) for k in names
            ]
        ]
    )


def independent(z, T, times, step=3.0):
    values = np.asarray(z).reshape(-1, 6)
    lo = min(T, np.min(times) - 1, AU0)
    hi = max(T, np.max(times) + 1, AU0)
    k = np.arange(lo - 3, hi + 3 + step, step)
    sp = CubicSpline(
        k,
        np.stack([eph[0, j].compute(k + 2400000.5).T / au for j in names], axis=1),
        axis=0,
        extrapolate=False,
    )

    def func(t, s):
        y = s.reshape(-1, 6)
        delta = sp(t)[None, :] - y[:, None, :3]
        force = (gmasses[None, :] / np.sum(delta * delta, axis=2) ** 1.5)[
            :, :, None
        ] * delta
        return np.column_stack([y[:, 3:], force.sum(1)]).ravel()

    def solve(end):
        if abs(end - T) < 1e-10:
            return None
        s = solve_ivp(
            func,
            (T, end),
            values.ravel(),
            method="DOP853",
            dense_output=True,
            rtol=3.0e-13,
            atol=1.1e-15,
            max_step=17.0,
        )
        assert s.success
        return s.sol

    prev = solve(lo)
    nxt = solve(hi)

    def retrieve(t):
        t = np.atleast_1d(t)
        res = np.empty((len(t), len(values), 6))
        for j, f in [(t < T, prev), (t > T, nxt)]:
            if np.sum(j):
                res[j] = f(t[j]).T.reshape(-1, len(values), 6)
        res[t == T] = values
        return res

    return retrieve


def giants(t):
    b = bodies(t)
    m = np.r_[gmasses[:5].sum(), gmasses[5:]]
    z = np.vstack([np.average(b[:5], axis=0, weights=gmasses[:5]), b[5:]])
    return m, z


def new_ic(d):
    t = d["T"].iloc[0]
    assert np.all(d["T"] == t)
    m, pl = giants(t)
    z = np.vstack([pl, d[so].to_numpy()])
    p, v = elements_to_vector(z[:, :3], z[:, 3:])
    return np.r_[m, np.zeros(len(d))], np.column_stack([p, v])


def get_sim(d, dt=0.4):
    m, z = new_ic(d)
    s = rebound.Simulation()
    s.G = 1.0
    for q, (x, y, h, vx, vy, vz) in zip(m, z):
        s.add(m=q, x=x, y=y, z=h, vx=vx, vy=vy, vz=vz)
    s.N_active = 5
    s.testparticle_type = 0
    s.move_to_com()
    s.integrator = "whfast"
    s.dt = float(dt * 365.25)
    s.ri_whfast.safe_mode = 0
    s.ri_whfast.keep_unsynchronized = 1
    return s


def angles(z):
    # Standard barycentric instantaneous Kepler variables. All masses in GM units.
    r = z[..., :3]
    v = z[..., 3:]
    h = np.cross(r, v)
    n = np.stack([-h[..., 1], h[..., 0], h[..., 1] * 0], axis=-1)
    O = np.arctan2(n[..., 1], n[..., 0])
    f = unit(n)
    g = np.cross(unit(h), f)
    evec = np.cross(v, h) / mu - unit(r)
    dot = lambda x, y: np.sum(x * y, axis=-1)
    e = norm(evec)
    a = 1.0 / (2.0 / norm(r) - dot(v, v) / mu)
    w = np.arctan2(dot(evec, g), dot(evec, f))
    # E-anomaly components avoid explicit true anomaly.
    E = np.arctan2(dot(r, v) / np.sqrt(mu * a), 1.0 - norm(r) / a)
    M = E - e * np.sin(E)
    inc = np.arccos(np.clip(h[..., 2] / norm(h), -1.0, 1.0))
    return dict(a=a, e=e, inc=inc, O=O, w=w, p=O + w, l=M + O + w)


def phi(A, j, k, idx, l=0):
    return (
        j * A["l"][:, idx]
        - k * A["l"][:, 0, None]
        - (j - k - l) * A["p"][:, idx]
        - l * A["O"][:, idx]
    )


def integrate(s, yrs, cad, logs=0):
    m = int(round(cad / abs(s.dt / 365.25)))
    out = np.empty((1 + int(round(yrs / (m * abs(s.dt / 365.25)))), s.N, 6))
    time = np.empty(len(out))
    t = perf_counter()
    energy = s.energy()
    for i in range(len(out)):
        if i:
            s.steps(m)
            s.synchronize()
        s.serialize_particle_data(xyzvxvyvz=out[i])
        time[i] = s.t / 365.25
        if logs and i % logs == 0:
            print("time", round(time[i]), round(perf_counter() - t, 1), flush=True)
    print(
        "timing",
        len(out),
        s.N,
        "step yr",
        s.dt / 365.25,
        "elapsed",
        round(perf_counter() - t, 2),
        "energy",
        s.energy() / energy - 1.0,
        flush=True,
    )
    return time, out


def run(tag="long100", dt=0.45, nyr=100e6, n=32, cad=90.0, window=2.5e5):
    q = pd.read_csv(Path("duo/dynamics") / files[tag])
    out = dyn / tag
    out.mkdir(parents=True, exist_ok=True)
    assert not (out / "states.csv").exists()
    q.to_csv(out / "states.csv", index=False)
    s = get_sim(q, dt)
    E = s.energy()
    start = time()
    phase = np.zeros((len(q), 5))
    phase[:, 4] = np.inf
    phase[:, 2] = np.inf
    phase[:, 3] = -np.inf
    groups = {
        nm: (np.array(i) + 1, chants[nm]) for nm, i in q.groupby("name").indices.items()
    }
    m = int(np.ceil(nyr / window))
    live = np.ones(len(q), dtype=bool)
    for k in range(m):
        t, z = integrate(s, window, cad)
        e = s.energy() / E - 1.0
        with np.errstate(invalid="ignore", divide="ignore"):
            a = angles(z[:, 4:])
            d = norm(z[:, 5:, :3] - z[:, 4:5, :3])
            ph = np.full((len(t), len(q)), np.nan)
            for nm, (idx, (j, l)) in groups.items():
                ph[:, idx - 1] = phi(a, j, l, idx)
            ok = np.all(np.isfinite(ph), axis=0)
            live &= ok
            y = np.rad2deg(np.unwrap(ph, axis=0))
            w = y - y[:1] + phase[:, 1]
            phase[:, 1] = w[-1]
            phase[:, 2] = np.minimum(phase[:, 2], w.min(0))
            phase[:, 3] = np.maximum(phase[:, 3], w.max(0))
            phase[:, 4] = np.minimum(phase[:, 4], d.min(0))
            delta = phase[:, 3] - phase[:, 2]
            x = q[["name", "clone", "typ"]].copy()
            x["window"] = k
            x["t0"] = t[0]
            x["t1"] = t[-1]
            x["cumulative"] = delta
            x["local"] = np.ptp(y, axis=0)
            x["center"] = np.degrees(np.angle(np.exp(1j * ph).mean(0))) % 360.0
            x["global_turns"] = phase[:, 1] / 360.0
            x["distance"] = d.min(0)
            x["nearest"] = phase[:, 4]
            x["bound"] = live
            x["librating"] = live & (delta < 360.0)
            for key in ["a", "e", "inc"]:
                v = a[key][:, 1:]
                v = np.degrees(v) if key == "inc" else v
                x[key + "min"] = v.min(0)
                x[key + "max"] = v.max(0)
                x[key + "ave"] = v.mean(0)
            x["err"] = e
            x.to_csv(
                out / "windows.csv",
                mode="a",
                header=(k == 0),
                index=False,
                float_format="%.9g",
            )
            if k < 4 or k % 8 == 0 or k == m - 1:
                print(
                    "progress",
                    k + 1,
                    "/",
                    m,
                    "%.2f Myr" % (t[-1] / 1.0e6),
                    "elapsed %.1f" % (time() - start),
                    x.groupby("name").librating.sum().to_dict(),
                    flush=True,
                )
                # Limited stored trace to check full-cycle and secular evolutions.
                ix = np.flatnonzero(q.clone.eq(0))
                np.savez_compressed(
                    out / ("trace%03d.npz" % k),
                    time=t,
                    ph=ph[:, ix].astype("f4"),
                    names=q.iloc[ix].name.to_numpy(str),
                    **{
                        u: a[u][:, ix + 1].astype("f4")
                        for u in ("a", "e", "inc", "w", "p")
                    }
                )
            if k % 8 == 7:
                path = out / ("resume%03d.bin" % k)
                s.save_to_file(str(path))
                np.savez_compressed(
                    path.with_suffix(".npz"), phase=phase, live=live, E=E
                )
        if not np.isfinite(e) or abs(e) > 0.00001:
            raise ArithmeticError(e)
    print(
        x.groupby("name")
        .agg(
            n=("clone", "size"),
            nlib=("librating", "sum"),
            width=("cumulative", "median"),
            dmin=("nearest", "min"),
        )
        .to_string()
    )


if __name__ == "__main__":
    tag = sys.argv[1] if len(sys.argv) > 1 else "short28"
    run(tag, *settings[tag])
