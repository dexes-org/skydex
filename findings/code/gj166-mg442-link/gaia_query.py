import requests, hashlib, json, time, io, sys
from pathlib import Path
import pandas as pd

t = Path("duo/refs")
s = pd.read_csv("duo/full28.csv")
k = ["GJ166201404", "GJ16620230616", "GJ16620150612", "GJ16620150525"]
s = s[s.ref.isin(k)]
j = s.groupby("ref")[["pra", "pde"]].mean()
j = j.reindex([n for n in k if n in j.index])


def gaia(f):
    c = " OR ".join(
        "1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%.8f,%.8f,0.206))"
        % (row.pra, row.pde)
        for row in f.itertuples()
    )
    u = "https://gea.esac.esa.int/tap-server/tap/sync"
    x = (
        "SELECT TOP 38000 source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe,ra_error,dec_error,parallax FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 14 AND 20 AND ruwe<1.4 AND pmra is not null AND ("
        + c
        + ")"
    )
    p = dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=x)
    r = requests.get(u, params=p, timeout=(12, 100))
    print(f.index.tolist(), r.status_code, len(r.content), r.text[:92], flush=True)
    if r.status_code == 429:
        raise SystemExit()
    if r.status_code == 429:
        raise SystemExit("Gaia archive rate limit")
    if not r.ok:
        return
    a = pd.read_csv(io.BytesIO(r.content))
    a.columns = [
        "Source",
        "RA_ICRS",
        "DE_ICRS",
        "pmRA",
        "pmDE",
        "Gmag",
        "BP-RP",
        "RUWE",
        "e_RA_ICRS",
        "e_DE_ICRS",
        "Plx",
    ]
    assert len(a) < 38000
    with (t / "receipts").open("a") as h:
        print(
            json.dumps(
                dict(
                    url=r.url,
                    sha256=hashlib.sha256(r.content).hexdigest(),
                    time=r.headers.get("date"),
                )
            ),
            file=h,
        )
    for nm, row in f.iterrows():
        d = a[
            ((a.RA_ICRS - row.pra) ** 2 * 0.90 + (a.DE_ICRS - row.pde) ** 2) < 0.203**2
        ]
        src = t / (nm + ".tsv")
        if src.exists():
            continue
        lines = d.to_csv(sep="\t", index=False).splitlines()
        src.write_text("\n".join([lines[0], "unit", "---"] + lines[1:]) + "\n")
        print(nm, len(d), flush=True)


if __name__ == "__main__":
    for i in range(0, len(j), 2):
        g = j.iloc[i : i + 2]
        g = g.loc[[n for n in g.index if not (t / (n + ".tsv")).exists()]]
        if not len(g):
            continue
        try:
            gaia(g)
        except Exception as e:
            print(str(e)[:104])
        time.sleep(6)
