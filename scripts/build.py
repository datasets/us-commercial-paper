#!/usr/bin/env python3
"""US commercial paper: what companies and banks pay to borrow for up to 90 days (daily) and how much they owe (weekly),
from the Federal Reserve.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request, zipfile
from pathlib import Path
from xml.etree.ElementTree import iterparse
ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.federalreserve.gov/releases/cp/data/FRB_cp_xml.zip"
RAW = ROOT / "archive" / "frb-commercial-paper.csv.gz"
WHO = {"strong_company": ("RIFSPPNAAD", "AA nonfinancial commercial paper rate"), "weaker_company": ("RIFSPPNA2P2D", "A2/P2 nonfinancial"), "strong_bank": ("RIFSPPFAAD", "AA financial commercial paper rate"), "asset_backed": ("RIFSPPAAAD", "AA asset-backed commercial paper rate")}
# series: (file, column, words in the Fed's own description)
RATES = {f"{code}{n:02d}_N.B": (f"{who}_{n}_day", f"{'Overnight' if n == 1 else f'{n}-day'} {name}") for who, (code, name) in WHO.items() for n in (1, 7, 30, 60, 90)}
SUMS = {"DTBSPCK.WW": ("total", "Total commercial paper outstanding; seasonally adjusted"), "DTBSPCKN.WW": ("companies", "Nonfinancial commercial paper outstanding; seasonally adjusted"), "DTBSPCKF.WW": ("banks_and_financial_firms", "Financial commercial paper outstanding; seasonally adjusted"),
        "DTBSPCKA.WW": ("asset_backed", "Asset-backed commercial paper outstanding; seasonally adjusted"), "DTBSPCKO.WW": ("other", "Other commercial paper outstanding; seasonally adjusted"), "DTBSPCK_N.WW": ("total_not_adjusted", "Total commercial paper outstanding")}
NEED = {**RATES, **SUMS}; PART = {**dict.fromkeys(RATES, "RATES"), **dict.fromkeys(SUMS, "OUTST")}
def fetch():
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=300).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
    z = zipfile.ZipFile(io.BytesIO(b)); out, part, cur = {}, None, None
    for ev, el in iterparse(z.open(next(n for n in z.namelist() if n.endswith("_data.xml"))), events=("start", "end")):   # over 100 MB unpacked: read piece by piece
        tag = el.tag.rsplit("}", 1)[-1]
        if ev == "start" and tag == "DataSet": part = el.get("id")
        elif ev == "start" and tag == "Series":
            cur, obs, said = el.get("SERIES_NAME"), {}, []
            if PART.get(cur) == part: assert (el.get("UNIT"), el.get("UNIT_MULT")) == (("Percent", "1") if part == "RATES" else ("Currency", "1000000")), ("unit changed", cur, el.attrib)
        elif ev == "end" and tag == "AnnotationText" and cur: said.append(el.text or "")
        elif ev == "end" and tag == "Obs" and PART.get(cur) == part and el.get("OBS_VALUE") not in ("-9999", "ND", "") and el.get("OBS_STATUS") != "ND": obs[el.get("TIME_PERIOD")] = float(el.get("OBS_VALUE"))
        elif ev == "end" and tag == "Series":
            if PART.get(cur) == part: assert any(s.startswith(NEED[cur][1]) and ("seasonally" in s) == ("seasonally" in NEED[cur][1]) for s in said) and cur not in out, ("series changed", cur, said); out[cur] = obs
            cur = None; el.clear()
    assert set(out) == set(NEED), ("series gone", set(NEED) - set(out)); return out
live = "--offline" not in sys.argv
if live:
    V = fetch(); RAW.write_bytes(gzip.compress(("series,date,value\n" + "".join(f"{s},{d},{v:g}\n" if PART[s] == "RATES" else f"{s},{d},{v:.3f}\n" for s in NEED for d, v in sorted(V[s].items()))).encode(), 9, mtime=0))
else:
    V = {s: {} for s in NEED}
    for r in csv.DictReader(gzip.open(RAW, "rt")): V[r["series"]][r["date"]] = float(r["value"])
date = datetime.date.fromisoformat
days = sorted({d for s in RATES for d in V[s]}); weeks = sorted(V["DTBSPCK.WW"])
assert days[0] == "1997-01-02" and len(days) >= 7480 and all((date(b) - date(a)).days <= 6 for a, b in zip(days, days[1:])), ("days missing", days[0], len(days))
assert weeks[0] == "2001-01-03" and len(weeks) >= 1355 and all((date(b) - date(a)).days == 7 for a, b in zip(weeks, weeks[1:])), ("weeks missing", weeks[0], len(weeks))
if live: assert (datetime.date.today() - date(days[-1])).days <= 12 and (datetime.date.today() - date(weeks[-1])).days <= 24, ("source has stopped", days[-1], weeks[-1])
for s, (c, _) in RATES.items():   # a rate may be blank for weeks when few deals are made, but not for half a year
    assert (date(days[-1]) - date(max(V[s]))).days <= 180, ("a rate has stopped", c, max(V[s]))
rates, sums = [], []
for d in days:
    r = {"date": d, **{c: f"{V[s][d]:.2f}" if d in V[s] else "" for s, (c, _) in RATES.items()}}
    assert all(not r[c] or -.5 <= float(r[c]) <= 20 for c in list(r)[1:]), ("implausible", r)
    a, b = r["strong_company_30_day"], r["weaker_company_30_day"]; r["extra_cost_weaker_company_30_day"] = f"{float(b) - float(a):.2f}" if a and b else ""
    assert not (a and b) or -3 <= float(b) - float(a) < 9, ("gap implausible", r)
    rates.append(r)
gaps = [float(r["extra_cost_weaker_company_30_day"]) for r in rates if r["extra_cost_weaker_company_30_day"]]
assert sum(g < -.3 for g in gaps) <= 15 and sum(g < 0 for g in gaps[-20:]) <= 5, "weaker firms cheaper than strong ones: columns mixed up?"   # single odd days exist, such as 3 May 2021
for w in weeks:
    v = {c: V[s].get(w) for s, (c, _) in SUMS.items()}; assert all(x is not None for x in v.values()) and 600e3 < v["total"] < 4e6, ("implausible", w, v)
    assert abs(sum(x for c, x in v.items() if c not in ("total", "total_not_adjusted")) - v["total"]) < 2, ("parts do not add up", w, v)
    sums.append({"week": w, **{c: f"{x / 1000:.1f}" for c, x in v.items()}})
for name, rs in (("rates", rates), ("amounts", sums)):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as h: x = csv.DictWriter(h, list(rs[0]), lineterminator="\n"); x.writeheader(); x.writerows(rs)
print(len(rates), "days to", days[-1], "|", len(sums), "weeks to", sums[-1])
