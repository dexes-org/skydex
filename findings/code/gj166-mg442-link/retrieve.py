"""Re-fetch exactly the public NOIRLab image extensions contributing to this work. Never re-use changed bytes."""

import hashlib, json, requests, time
from pathlib import Path

if __name__ == "__main__":
    d = Path("duo/chips")
    for line in (d / "receipts.txt").read_text().splitlines():
        rec = json.loads(line)
        url = rec["url"]
        f = d / (rec["key"] + ".fits")
        assert (
            url.startswith("https://astroarchive.noirlab.edu/api/retrieve/")
            and f.parent == d
        )
        if f.is_file():
            assert hashlib.sha256(f.read_bytes()).hexdigest() == rec["sha256"]
            continue
        r = requests.get(url, timeout=85)
        r.raise_for_status()
        if hashlib.sha256(r.content).hexdigest() != rec["sha256"]:
            raise ValueError(f"Inspect FITS header changes for {f} before use")
        f.write_bytes(r.content)
        time.sleep(8.0)
