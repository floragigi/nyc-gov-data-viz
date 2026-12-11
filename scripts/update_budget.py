#!/usr/bin/env python3
"""Pull agency budget totals from NYC Open Data and write data/budget.json.

Source: "Expense Budget" (dataset mwzb-yiwb) on data.cityofnewyork.us, published by OMB.
The script picks the most recent adopted budget (the June publication) and sums
adopted_budget_amount by agency. Run it from the repo root:

    python3 scripts/update_budget.py
"""
import json
import pathlib
import urllib.parse
import urllib.request
from datetime import datetime, timezone

DATASET = "mwzb-yiwb"
API = f"https://data.cityofnewyork.us/resource/{DATASET}.json"
PAGE = f"https://data.cityofnewyork.us/d/{DATASET}"
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "budget.json"


def query(**params):
    url = API + "?" + urllib.parse.urlencode({"$" + k: v for k, v in params.items()})
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "nyc-gov-map"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def main():
    pubs = query(select="publication_date,fiscal_year", group="publication_date,fiscal_year",
                 order="publication_date DESC", limit="50")
    # Adopted budgets are published at the end of June; other months are preliminary or executive plans.
    adopted = [p for p in pubs if p["publication_date"][4:6] == "06"]
    if not adopted:
        raise SystemExit("No adopted budget publication found")
    pub, fy = adopted[0]["publication_date"], adopted[0]["fiscal_year"]

    rows = query(select="agency_number,agency_name,sum(adopted_budget_amount) as amount",
                 where=f"publication_date='{pub}' AND fiscal_year='{fy}'",
                 group="agency_number,agency_name", order="agency_number", limit="1000")
    agencies = {}
    for r in rows:
        agencies[r["agency_number"]] = {"name": r["agency_name"].strip(), "adopted": round(float(r.get("amount") or 0))}
    total = sum(a["adopted"] for a in agencies.values())

    out = {
        "source": "NYC Open Data, Expense Budget (Office of Management and Budget)",
        "dataset": DATASET,
        "url": PAGE,
        "measure": "adopted_budget_amount, summed by agency",
        "fiscal_year": int(fy),
        "publication_date": f"{pub[:4]}-{pub[4:6]}-{pub[6:]}",
        "fetched": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "total": total,
        "agencies": agencies,
    }
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    if {k: v for k, v in old.items() if k != "fetched"} == {k: v for k, v in out.items() if k != "fetched"}:
        print(f"No change: FY{fy} adopted budget published {out['publication_date']}")
        return
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(f"Wrote {OUT.name}: FY{fy} adopted, published {out['publication_date']}, "
          f"{len(agencies)} agencies, ${total / 1e9:.1f}B")


if __name__ == "__main__":
    main()
