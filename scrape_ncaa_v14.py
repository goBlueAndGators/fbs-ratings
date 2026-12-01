"""Scrape NCAA.com FBS team stat tables for the v14 refresh (through Nov 28, 2026).

Fetches each category's paginated table (p1/p2/p3, 50 rows per page) from
ncaa.com, parses rows, and writes partials in the same formats as the v6/v4
files. Records come from the NCAA.com FBS standings page (overall W-L),
cross-checked against the Winning Percentage table (team/742).

Usage: python3 scrape_ncaa_v14.py
Writes into partials/ with the v10 (records/off/def/scoring/tom) and v8
(redzone/thirddown/sacks) names. Validates 138 teams per file, identical
team sets, and games totals vs records, printing any discrepancies.
"""
import csv
import re
import time
import urllib.request
from html.parser import HTMLParser

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
BASE = "https://www.ncaa.com/stats/football/fbs/current/team"
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "partials")

CATEGORIES = {
    # id: (outfile, header, extractor(row cells) -> tuple)
    "21": ("total_offense_v10.csv",
           ["Team", "Games", "Plays", "Yards", "YardsPerPlay", "YardsPerGame"],
           # table cols: Rank, Team, G, Plays, YDS, Yds/Play, Off TDs, YPG
           lambda c: (c[1], c[2], c[3], c[4], f"{float(c[5]):.2f}", f"{float(c[7]):.1f}")),
    "22": ("total_defense_v10.csv",
           ["Team", "Games", "Plays", "YardsAllowed", "YardsAllowedPerPlay", "YardsAllowedPerGame"],
           # table cols: Rank, Team, G, Plays, YDS, Yds/Play, Off TDs, Opp TDs, YPG
           lambda c: (c[1], c[2], c[3], c[4], f"{float(c[5]):.2f}", f"{float(c[8]):.1f}")),
    "27": ("scoring_offense_v10.csv",
           ["Team", "Games", "PointsPerGame"],
           lambda c: (c[1], c[2], f"{float(c[10]):.1f}")),
    "28": ("scoring_defense_v10.csv",
           ["Team", "Games", "PointsAllowedPerGame"],
           lambda c: (c[1], c[2], f"{float(c[10]):.2f}")),
    "29": ("turnover_margin_v10.csv",
           ["Team", "Games", "TurnoverMarginPerGame"],
           lambda c: (c[1], c[2], f"{float(c[10]):.2f}")),
    "703": ("redzone_offense_v8.csv",
            ["Team", "Games", "RedZoneScorePct"],
            lambda c: (c[1], c[2], f"{float(c[8]):.3f}")),
    "704": ("redzone_defense_v8.csv",
            ["Team", "Games", "RedZoneScorePctAllowed"],
            lambda c: (c[1], c[2], f"{float(c[8]):.3f}")),
    "699": ("third_down_offense_v8.csv",
            ["Team", "Games", "ThirdDownPct"],
            lambda c: (c[1], c[2], f"{float(c[5]):.3f}")),
    "701": ("third_down_defense_v8.csv",
            ["Team", "Games", "ThirdDownPctAllowed"],
            lambda c: (c[1], c[2], f"{float(c[5]):.3f}")),
    "466": ("sacks_v8.csv",
            ["Team", "Games", "SacksPerGame"],
            lambda c: (c[1], c[2], f"{float(c[5]):.2f}")),
}


class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.cur = None
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.cur = []
        if tag in ("td", "th") and self.cur is not None:
            self.cell = ""

    def handle_data(self, data):
        if self.cell is not None:
            self.cell += data

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cur is not None and self.cell is not None:
            self.cur.append(self.cell.strip())
            self.cell = None
        if tag == "tr" and self.cur is not None:
            self.rows.append(self.cur)
            self.cur = None


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def table_rows(html):
    p = TableParser()
    p.feed(html)
    # data rows: first cell is a rank number or '-' (tie), second cell is team
    return [r for r in p.rows if len(r) >= 3 and (r[0].isdigit() or r[0] == "-")]


def main():
    all_teams = {}
    for cat, (outfile, header, extract) in CATEGORIES.items():
        rows = []
        hdr = None
        for page in ("", "/p2", "/p3"):
            html = fetch(f"{BASE}/{cat}{page}")
            text = re.sub(r"<[^>]+>", " ", html)
            m = re.search(r"Last updated\s+(Sunday, [^ ]+ \d+, \d+ [^ ]+ [ap]m)\s+-\s+Through games\s+((Saturday|Sunday), [^ ]+ \d+, \d+)", text)
            if m:
                hdr = (m.group(1), m.group(2))
            rows += table_rows(html)
            time.sleep(0.6)
        teams = {}
        for r in rows:
            vals = extract(r)
            if vals[0] in teams:
                raise SystemExit(f"DUP team {vals[0]} in category {cat}")
            teams[vals[0]] = vals
        print(f"cat {cat}: {len(teams)} teams, header={hdr}")
        all_teams[cat] = teams
        with open(f"{OUT}/{outfile}", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(header)
            for t in sorted(teams):
                w.writerow(teams[t])

    # Records from the standings page (overall W-L), cross-checked vs team/742.
    html = fetch("https://www.ncaa.com/standings/football/fbs")
    time.sleep(0.6)
    p = TableParser()
    p.feed(html)
    records = {}
    for r in p.rows:
        if len(r) == 10 and r[1].isdigit() and r[2].isdigit() and r[3].isdigit() and r[4].isdigit():
            records[r[0]] = (r[0], r[3], r[4])
    print(f"standings records: {len(records)} teams")
    with open(f"{OUT}/records_v10.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Team", "Wins", "Losses"])
        for t in sorted(records):
            w.writerow(records[t])

    # Winning percentage table cross-check.
    rows = []
    for page in ("", "/p2", "/p3"):
        rows += table_rows(fetch(f"{BASE}/742{page}"))
        time.sleep(0.6)
    wp = {r[1]: (r[2], r[3]) for r in rows}
    print(f"winning-pct table: {len(wp)} teams")
    mism = [(t, records[t][1:], wp[t]) for t in records if t in wp and
            (records[t][1], records[t][2]) != wp[t]]
    print("records vs winning-pct mismatches:", mism if mism else "none")
    missing_wp = [t for t in records if t not in wp]
    print("records teams missing from winning-pct table:", missing_wp)

    # Validation: identical team sets, games totals vs records.
    ref = set(records)
    for cat, teams in all_teams.items():
        s = set(teams)
        print(f"cat {cat}: team-set diff vs records: missing={sorted(ref - s)} extra={sorted(s - ref)}")
        gdiff = [(t, teams[t][1], int(records[t][1]) + int(records[t][2]))
                 for t in s & ref if int(teams[t][1]) != int(records[t][1]) + int(records[t][2])]
        print(f"cat {cat}: games-total diffs vs records: {gdiff if gdiff else 'none'}")


if __name__ == "__main__":
    main()
