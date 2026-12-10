# NYC Gov Map

A zoomable orbit map of New York City government. City Hall is at the centre and each ring sits one step further from the Mayor:

1. **Mayor's office**: OMB, Law, OTI, MOCS, Mayor's Office of Operations
2. **Agencies that report through a deputy mayor**, grouped by portfolio: public safety, health and human services, housing and economy, operations, education and culture
3. **Independently elected**: City Council, Comptroller, Public Advocate, Borough Presidents, District Attorneys

Bubble area shows each body's operating budget or headcount (use the toggle at the top). Click an agency to see its key people, the software it uses, facts, and what it cares about. Every entry has the date it was added.

## Files

- `index.html`: the map (one file: HTML, CSS and JavaScript; loads [d3](https://d3js.org) from cdnjs)
- `data/agencies.json`: all the content. Edit this file to update the map.

## Updating the data

Each agency in `data/agencies.json` looks like this:

```json
{
  "id": "nypd",
  "short": "NYPD",
  "name": "Police Department",
  "group": "safety",
  "budget_millions": 6100,
  "headcount": 49000,
  "people":     [{ "name": "…", "title": "…", "added": "2026-12-10", "verified": false }],
  "software":   [{ "name": "…", "use": "…", "added": "2026-12-10", "verified": false }],
  "facts":      [{ "text": "…", "source": "…", "added": "2026-12-10", "verified": false }],
  "priorities": [{ "text": "…", "context": "…", "added": "2026-12-10", "verified": false }]
}
```

- `group` is one of `hall`, `core`, `safety`, `hhs`, `econ`, `ops`, `edu`, `elect`. It decides the ring and colour.
- `added` is the date the entry was entered (YYYY-MM-DD).
- `verified: false` shows an "unverified" tag. Set it to `true` once checked. Leave it out for entries you know are right.
- Change `updated` at the top of the file when you make a round of edits; the map shows it as "Data as of".

## Caveats

Budget and headcount figures are rounded estimates of the FY2026 adopted budget. Names and other entries marked unverified were pre-filled from general knowledge and need checking.

## Running it locally

The page loads its data with `fetch`, so open it through a web server rather than as a file:

```bash
python3 -m http.server
```

Then visit http://localhost:8000. On GitHub Pages it works as is.
