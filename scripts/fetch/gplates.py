"""Fetch the palaeo-positions that scripts/paleo_points.py lists as missing, and merge them.

    python3 scripts/fetch/gplates.py

Calls the GPlates Web Service (reconstruct_points, model MERDITH2021) once per map time, then runs
`paleo_points.py <results>` so data/raw/paleomaps/formation_points.json is complete again.
"""
import json, pathlib, subprocess, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
REQ, RES = pathlib.Path("/tmp/paleo_request.json"), pathlib.Path("/tmp/paleo_results.json")
CHUNK = 40  # points per request


def main():
    subprocess.run([sys.executable, str(ROOT / "scripts/paleo_points.py")], check=True)
    req = json.loads(REQ.read_text())
    if not req:
        return
    res, failed = {}, []
    for t, rows in req.items():
        got = []
        for i in range(0, len(rows), CHUNK):  # short requests: long point lists timed out (2026-12-05)
            part = rows[i:i + CHUNK]
            pts = ",".join(f"{lng},{lat}" for _, lng, lat in part)
            url = f"https://gws.gplates.org/reconstruct/reconstruct_points/?points={pts}&time={t}&model=MERDITH2021"
            for attempt in range(4):
                try:
                    with urllib.request.urlopen(url, timeout=120) as r:
                        coords = json.loads(r.read())["coordinates"]
                    assert len(coords) == len(part), f"{t} Ma: {len(coords)} positions for {len(part)} points"
                    got += coords
                    break
                except Exception as e:
                    if attempt == 3:
                        print(f"GPlates request failed ({t} Ma, points {i}-{i + len(part)}): {e}", flush=True)
                        got = None
                    else:
                        time.sleep(10 * (attempt + 1))
            if got is None:
                break
        if got is None:
            failed.append(t)  # this map time stays in the list of positions to fetch; the others are merged
            continue
        res[t] = got
    RES.write_text(json.dumps(res))
    subprocess.run([sys.executable, str(ROOT / "scripts/paleo_points.py"), str(RES)], check=True)
    if failed:
        raise SystemExit(f"GPlates: {len(failed)} map time(s) not fetched ({', '.join(map(str, failed[:10]))}); run again")


if __name__ == "__main__":
    main()
