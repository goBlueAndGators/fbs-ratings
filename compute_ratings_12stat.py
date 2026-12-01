"""Compute the 12-component ratings from NCAA/ESPN partials.

Usage: python3 compute_ratings_12stat.py <partials_dir> <records> <total_off> <total_def>
  <scoring_off> <scoring_def> <turnover> <redzone_off> <redzone_def>
  <third_off> <third_def> <sacks> <sor> <g5_out> <fbs_out>

Scaling: every component min-max scaled 0-100 across the pool being ranked
(all 138 for FBS, the 70 team G5 pool for G5). Defensive stats, red zone
defense and third down defense are inverted. SOR is scaled by national rank
within the pool (lowest rank number scores highest).
Composite is the mean of the 12 rounded component scores.
G5 team names use the canonical forms from the v8 G5 file; FBS team names
use the NCAA display names from the partials.
"""
import csv
import sys

CANON = {
    "Oregon St.": "Oregon State",
    "North Dakota St.": "North Dakota State",
    "Boise St.": "Boise State",
    "Western Mich.": "Western Michigan",
    "South Fla.": "USF",
    "Army West Point": "Army",
    "Texas St.": "Texas State",
    "Massachusetts": "UMass",
    "App State": "Appalachian State",
    "Fresno St.": "Fresno State",
    "Fla. Atlantic": "Florida Atlantic",
    "Ga. Southern": "Georgia Southern",
    "New Mexico St.": "New Mexico State",
    "Eastern Mich.": "Eastern Michigan",
    "Arkansas St.": "Arkansas State",
    "Colorado St.": "Colorado State",
    "Kennesaw St.": "Kennesaw State",
    "Middle Tenn.": "Middle Tennessee",
    "Western Ky.": "Western Kentucky",
    "San Diego St.": "San Diego State",
    "Missouri St.": "Missouri State",
    "Central Mich.": "Central Michigan",
    "Utah St.": "Utah State",
    "Washington St.": "Washington State",
    "Kent St.": "Kent State",
    "Ball St.": "Ball State",
    "Sacramento St.": "Sacramento State",
    "San Jose St.": "San Jose State",
    "Jacksonville St.": "Jacksonville State",
}

# Conference for each canonical G5 team, from data/g5_conferences.csv
# (the 70 team G5 pool; identical in every version since v5).
import os
_HERE = os.path.dirname(os.path.abspath(__file__))
CONF = {}
with open(os.path.join(_HERE, "data", "g5_conferences.csv")) as f:
    for r in csv.DictReader(f):
        CONF[r["team"]] = r["conference"]


def load(path):
    with open(path) as f:
        return {r["Team"]: r for r in csv.DictReader(f)}


def main():
    (d, rec_f, off_f, def_f, soff_f, sdef_f, tom_f, rzoff_f, rzdef_f,
     tdoff_f, tddef_f, sacks_f, sor_f, g5_out, fbs_out) = sys.argv[1:]
    import os
    rec = load(os.path.join(d, rec_f))
    off = load(os.path.join(d, off_f))
    dfn = load(os.path.join(d, def_f))
    soff = load(os.path.join(d, soff_f))
    sdef = load(os.path.join(d, sdef_f))
    tom = load(os.path.join(d, tom_f))
    rzoff = load(os.path.join(d, rzoff_f))
    rzdef = load(os.path.join(d, rzdef_f))
    tdoff = load(os.path.join(d, tdoff_f))
    tddef = load(os.path.join(d, tddef_f))
    sacks = load(os.path.join(d, sacks_f))
    sor = load(os.path.join(d, sor_f))

    teams = []
    for t, r in rec.items():
        w, l = int(r["Wins"]), int(r["Losses"])
        g = w + l
        teams.append({
            "partial": t,
            "wins": w, "losses": l, "games": g,
            "win_pct": w / g,  # exact fraction for scoring; displayed rounded to 3
            "off_ypp": float(off[t]["YardsPerPlay"]),
            "off_ypg": float(off[t]["YardsPerGame"]),
            "off_ppg": float(soff[t]["PointsPerGame"]),
            "def_ypp": float(dfn[t]["YardsAllowedPerPlay"]),
            "def_ypg": float(dfn[t]["YardsAllowedPerGame"]),
            "def_ppg": float(sdef[t]["PointsAllowedPerGame"]),
            "tom": float(tom[t]["TurnoverMarginPerGame"]),
            "sor_rank": int(sor[t]["SORRank"]),
            "rz_off": float(rzoff[t]["RedZoneScorePct"]),
            "rz_def": float(rzdef[t]["RedZoneScorePctAllowed"]),
            "td_off": float(tdoff[t]["ThirdDownPct"]),
            "td_def": float(tddef[t]["ThirdDownPctAllowed"]),
            "sacks": float(sacks[t]["SacksPerGame"]),
        })
    assert len(teams) == 138, len(teams)

    def score(pool, key, invert=False):
        vals = [x[key] for x in pool]
        lo, hi = min(vals), max(vals)
        out = {}
        for x in pool:
            v = 100 * (hi - x[key]) / (hi - lo) if invert else 100 * (x[key] - lo) / (hi - lo)
            out[x["partial"]] = round(v, 2)
        return out

    def rank_pool(pool, canonical):
        s = {
            "win_pct": score(pool, "win_pct"),
            "off_ypp": score(pool, "off_ypp"),
            "off_ppg": score(pool, "off_ppg"),
            "def_ypp": score(pool, "def_ypp", invert=True),
            "def_ppg": score(pool, "def_ppg", invert=True),
            "tom": score(pool, "tom"),
            "sor": score(pool, "sor_rank", invert=True),
            "rz_off": score(pool, "rz_off"),
            "rz_def": score(pool, "rz_def", invert=True),
            "td_off": score(pool, "td_off"),
            "td_def": score(pool, "td_def", invert=True),
            "sacks": score(pool, "sacks"),
        }
        rows = []
        for x in pool:
            sc = {k: v[x["partial"]] for k, v in s.items()}
            comp = round(sum(sc.values()) / 12, 2)
            rows.append((x, sc, comp))
        rows.sort(key=lambda r: -r[2])
        out = []
        for i, (x, sc, comp) in enumerate(rows, 1):
            name = CANON.get(x["partial"], x["partial"]) if canonical else x["partial"]
            out.append({
                "rank": i, "team": name, "conference": CONF.get(name, "") if canonical else "",
                "wins": x["wins"], "losses": x["losses"], "win_pct": x["win_pct"],
                "off_ypp": x["off_ypp"], "off_ypg": x["off_ypg"], "off_ppg": x["off_ppg"],
                "def_ypp": x["def_ypp"], "def_ypg": x["def_ypg"], "def_ppg": x["def_ppg"],
                "tom": x["tom"], "sor_rank": x["sor_rank"],
                "rz_off": x["rz_off"], "rz_def": x["rz_def"],
                "td_off": x["td_off"], "td_def": x["td_def"], "sacks": x["sacks"],
                "scores": sc, "composite": comp, "partial": x["partial"],
            })
        return out

    g5_pool = [x for x in teams if CANON.get(x["partial"], x["partial"]) in CONF]
    assert len(g5_pool) == 70, len(g5_pool)
    g5 = rank_pool(g5_pool, canonical=True)
    fbs = rank_pool(teams, canonical=False)
    g5_rank_by_partial = {r["partial"]: r["rank"] for r in g5}

    g5_fields = ["rank", "team", "conference", "wins", "losses", "win_pct",
                 "off_ypp", "off_ypg", "off_ppg", "def_ypp", "def_ypg", "def_ppg",
                 "turnover_margin_pg", "sor_rank", "rz_off_pct", "rz_def_pct_allowed",
                 "td_off_pct", "td_def_pct_allowed", "sacks_pg",
                 "win_pct_score", "off_ypp_score", "off_ppg_score", "def_ypp_score",
                 "def_ppg_score", "tom_score", "sor_score", "rz_off_score",
                 "rz_def_score", "td_off_score", "td_def_score", "sacks_score", "composite"]
    with open(g5_out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(g5_fields)
        for r in g5:
            sc = r["scores"]
            w.writerow([r["rank"], r["team"], r["conference"], r["wins"], r["losses"],
                        f"{r['win_pct']:.3f}", f"{r['off_ypp']:.2f}", f"{r['off_ypg']:.1f}",
                        f"{r['off_ppg']:.1f}", f"{r['def_ypp']:.2f}", f"{r['def_ypg']:.1f}",
                        f"{r['def_ppg']:.2f}", f"{r['tom']:.2f}", r["sor_rank"],
                        f"{r['rz_off']:.3f}", f"{r['rz_def']:.3f}", f"{r['td_off']:.3f}",
                        f"{r['td_def']:.3f}", f"{r['sacks']:.2f}",
                        f"{sc['win_pct']:.2f}", f"{sc['off_ypp']:.2f}", f"{sc['off_ppg']:.2f}",
                        f"{sc['def_ypp']:.2f}", f"{sc['def_ppg']:.2f}", f"{sc['tom']:.2f}",
                        f"{sc['sor']:.2f}", f"{sc['rz_off']:.2f}", f"{sc['rz_def']:.2f}",
                        f"{sc['td_off']:.2f}", f"{sc['td_def']:.2f}", f"{sc['sacks']:.2f}",
                        f"{r['composite']:.2f}"])
    fbs_fields = [c for c in g5_fields if c != "conference"] + ["g5_pool_rank"]
    with open(fbs_out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(fbs_fields)
        for r in fbs:
            sc = r["scores"]
            w.writerow([r["rank"], r["team"], r["wins"], r["losses"],
                        f"{r['win_pct']:.3f}", f"{r['off_ypp']:.2f}", f"{r['off_ypg']:.1f}",
                        f"{r['off_ppg']:.1f}", f"{r['def_ypp']:.2f}", f"{r['def_ypg']:.1f}",
                        f"{r['def_ppg']:.2f}", f"{r['tom']:.2f}", r["sor_rank"],
                        f"{r['rz_off']:.3f}", f"{r['rz_def']:.3f}", f"{r['td_off']:.3f}",
                        f"{r['td_def']:.3f}", f"{r['sacks']:.2f}",
                        f"{sc['win_pct']:.2f}", f"{sc['off_ypp']:.2f}", f"{sc['off_ppg']:.2f}",
                        f"{sc['def_ypp']:.2f}", f"{sc['def_ppg']:.2f}", f"{sc['tom']:.2f}",
                        f"{sc['sor']:.2f}", f"{sc['rz_off']:.2f}", f"{sc['rz_def']:.2f}",
                        f"{sc['td_off']:.2f}", f"{sc['td_def']:.2f}", f"{sc['sacks']:.2f}",
                        f"{r['composite']:.2f}",
                        g5_rank_by_partial.get(r["partial"], "")])
    print(f"G5 top: {g5[0]['team']} {g5[0]['composite']:.2f}; last: {g5[-1]['team']} {g5[-1]['composite']:.2f}")
    print(f"FBS top: {fbs[0]['team']} {fbs[0]['composite']:.2f}; last: {fbs[-1]['team']} {fbs[-1]['composite']:.2f}")


if __name__ == "__main__":
    main()
