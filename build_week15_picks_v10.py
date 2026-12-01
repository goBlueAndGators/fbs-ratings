"""Build the Week 15 Spread Picks slate (conference championship week, Dec 4-5, 2026)
from v10 FBS ratings and EdgeBets median lines re-captured Nov 30, 2026 (last
EdgeBets fetch 6:30 a.m. ET, same lines as the morning capture). Same model as
Weeks 9-14: model home spread = -(0.485 * (home composite - away composite)
+ 3.55). Pick when |model - market| >= 2.5. Bands: A 7 or more, B 4 to 6.9, C 2.5 to 3.9. Paper only, flat $100 per pick at -110.

NOTE: this rebuild supersedes the v9 slate built the same morning (10 picks,
2A/2B/6C). v10 is through games of Saturday, November 28, 2026, so Week 14
results are now in the ratings; the rankings were rebuilt before the picks
were made. Confirmed Nov 30: keep HFA 0 on the five
neutral-site title games.

NEUTRAL-SITE NOTE: five of the ten title games are at neutral sites (Big 12 in
Arlington, ACC in Charlotte, MAC in Detroit, SEC in Atlanta, Big Ten in
Indianapolis). The 3.55 term in the formula is a home-field advantage, and there
is no home team at a neutral site, so for those five games the model uses HFA 0:
model spread = -(0.485 * (second-listed composite - first-listed composite)).
The second-listed team is the reference side, as in prior weeks. Matchup strings
use "vs" for neutral-site games and "at" for campus-site games.
"""
import csv, json, os
_HERE = os.path.dirname(os.path.abspath(__file__))

RATINGS = os.path.join(_HERE, "data", "fbs_ratings_2026_v10_12stat.csv")

# EdgeBets name -> ratings CSV name
ALIAS = {
    'Miami': 'Miami (FL)', 'USC': 'Southern California', 'South Florida': 'South Fla.',
    'UL Monroe': 'ULM', 'Florida International': 'FIU', 'San José State': 'San Jose St.',
    'Georgia Southern': 'Ga. Southern', 'Northern Illinois': 'NIU',
    'Middle Tennessee': 'Middle Tenn.', 'Western Kentucky': 'Western Ky.',
    'Florida Atlantic': 'Fla. Atlantic', 'Kennesaw State': 'Kennesaw St.',
    'New Mexico State': 'New Mexico St.', 'Missouri State': 'Missouri St.',
    'Texas State': 'Texas St.', 'Boise State': 'Boise St.', 'Ohio State': 'Ohio St.',
    'Michigan State': 'Michigan St.', 'Oklahoma State': 'Oklahoma St.',
    'Kansas State': 'Kansas St.', 'Iowa State': 'Iowa St.',
    'Mississippi State': 'Mississippi St.', 'Penn State': 'Penn St.',
    'San Diego State': 'San Diego St.', 'Washington State': 'Washington St.',
    'Florida State': 'Florida St.', 'Arkansas State': 'Arkansas St.',
    'Arizona State': 'Arizona St.', 'Georgia State': 'Georgia St.',
    'Utah State': 'Utah St.', 'Colorado State': 'Colorado St.',
    'Fresno State': 'Fresno St.', 'Jacksonville State': 'Jacksonville St.',
    'Southern Miss': 'Southern Miss.', 'Oregon State': 'Oregon St.',
    'Army': 'Army West Point', 'Ball State': 'Ball St.',
    'Central Michigan': 'Central Mich.',
    'North Dakota State': 'North Dakota St.',
}
# Display names for the log and the board (Week 11 log style)
DISPLAY = {'Southern California': 'USC'}

ratings = {}
with open(RATINGS) as f:
    for row in csv.DictReader(f):
        ratings[row['team']] = float(row['composite'])

def rating(name):
    key = ALIAS.get(name, name)
    if key not in ratings:
        raise KeyError(f'no rating for {name} (mapped to {key})')
    return ratings[key]

def disp(name):
    key = ALIAS.get(name, name)
    return DISPLAY.get(key, key)

# (date, away, home, market home spread, neutral_site; negative = home favored)
# EdgeBets median lines, Fri Dec 4 to Sat Dec 5, 2026, captured ~7:20 a.m. ET
# Nov 30, 2026 (last EdgeBets fetch 6:30 a.m. ET). No Thursday Dec 3 game and
# no other FBS game on EdgeBets for Dec 3-5; the SWAC title game (Alabama A&M
# at Prairie View A&M) is FCS and not listed. Spreads are quoted from the
# second-listed team's side on EdgeBets. Neutral-site games: Big 12, ACC, MAC,
# SEC, Big Ten title games.
GAMES = [
    ('2026-12-04', 'Jacksonville State', 'Liberty', -13.5, False),
    ('2026-12-04', 'Louisiana Tech', 'Georgia Southern', -3.25, False),
    ('2026-12-04', 'San Diego State', 'Boise State', -16.5, False),
    ('2026-12-04', 'Texas Tech', 'Utah', -2.5, True),
    ('2026-12-04', 'North Dakota State', 'New Mexico', -7.0, False),
    ('2026-12-05', 'Wake Forest', 'Miami', -3.25, True),
    ('2026-12-05', 'Toledo', 'Buffalo', 7.5, True),
    ('2026-12-05', 'Texas', 'Georgia', -9.5, True),
    ('2026-12-05', 'North Texas', 'UTSA', -7.5, False),
    ('2026-12-05', 'Indiana', 'UCLA', 13.75, True),
]

def fmt_market(x):
    # trim trailing zeros: -25.5, -7, -10.25
    s = f'{x:.2f}'.rstrip('0').rstrip('.')
    return s if s.startswith('-') or s == '0' else s

def fav_text(team, spread):
    # spread is the favorite's margin (positive number); text "Team -X"
    return f"{team} -{fmt_market(abs(spread))}"

picks, no_picks = [], []
for date, away, home, market, neutral in GAMES:
    hfa = 0.0 if neutral else 3.55
    model = -(0.485 * (rating(home) - rating(away)) + hfa)
    diff = abs(model - market)
    if diff < 2.5:
        no_picks.append((date, away, home, market, model, diff))
        continue
    band = 'A' if diff >= 7 else ('B' if diff >= 4 else 'C')
    pick_home = model < market
    if pick_home:
        pick_team, pick_line = disp(home), market
    else:
        pick_team, pick_line = disp(away), -market
    pick_text = f"{pick_team} {'+' if pick_line > 0 else '-'}{fmt_market(abs(pick_line))}"
    if model < 0:
        model_text = fav_text(disp(home), model)
    else:
        model_text = fav_text(disp(away), model)
    if market < 0:
        market_text = fav_text(disp(home), market)
    else:
        market_text = fav_text(disp(away), market)
    sep = 'vs' if neutral else 'at'
    picks.append({
        'weekLabel': 'Week 15', 'gameDate': date,
        'matchup': f"{disp(away)} {sep} {disp(home)}",
        'pickText': pick_text, 'marketText': market_text,
        'modelText': model_text, 'difference': round(diff, 2),
        'band': band,
    })

picks.sort(key=lambda p: -p['difference'])
from collections import Counter
bands = Counter(p['band'] for p in picks)
print(f'{len(GAMES)} games, {len(picks)} picks '
      f"(A {bands.get('A',0)}, B {bands.get('B',0)}, C {bands.get('C',0)}), "
      f'{len(no_picks)} no pick')

lines = []
lines.append('# Week 15 Spread Picks, December 4 to 5, 2026 (Conference Championship Week)')
lines.append('')
lines.append('Built November 30, 2026, before the Friday games kicked off.')
lines.append('Same model as Weeks 9, 10, 11, 12, 13 and 14: expected home spread from the version 10')
lines.append('FBS ratings through games of Saturday, November 28, 2026, using')
lines.append('model home spread = -(0.485 times (home composite minus away composite) + 3.55).')
lines.append("Note: this slate rebuilds the Week 15 slate from v10; the")
lines.append('v9 slate built the same morning (10 picks, 2 Band A, 2 Band B, 6 Band C) is')
lines.append('superseded. Week 14 results are now in the ratings. Confirmed Nov 30:')
lines.append('keep HFA 0 on the five neutral-site title games.')
lines.append('Market lines are the EdgeBets median lines re-captured Nov 30, 2026 (last')
lines.append('EdgeBets fetch 6:30 a.m. ET, same lines as the morning capture). Pick rule, as in Weeks 9, 10, 11, 12, 13 and 14: a pick whenever')
lines.append('the model disagrees with the market by 2.5 points or more. Bands: A 7 points or more,')
lines.append('B 4 to 6.9 points, C 2.5 to 3.9 points.')
lines.append('Paper tracking only, flat 100 dollars per pick at minus 110, no real bets placed.')
lines.append('')
lines.append('Neutral-site note: five of the ten title games are at neutral sites (Big 12 in')
lines.append('Arlington, ACC in Charlotte, MAC in Detroit, SEC in Atlanta, Big Ten in')
lines.append('Indianapolis). The 3.55 term is a home-field advantage and there is no home team')
lines.append('at a neutral site, so those five games are priced with HFA 0: model spread =')
lines.append('-(0.485 times (second-listed composite minus first-listed composite)). The')
lines.append('second-listed team is the reference side, as in prior weeks. Matchup strings use')
lines.append('"vs" for neutral-site games and "at" for campus-site games.')
lines.append('')
lines.append(f"Slate: {len(GAMES)} priced games. Picks: {len(picks)} total, "
             f"{bands.get('A',0)} Band A, {bands.get('B',0)} Band B, {bands.get('C',0)} Band C.")
lines.append(f"No pick (disagreement under 2.5 points): {len(no_picks)} games.")
lines.append('')
lines.append('No Thursday Dec 3 game and no other FBS game on EdgeBets for Dec 3 to 5; the')
lines.append('SWAC title game (Alabama A&M at Prairie View A&M) is FCS and not listed on')
lines.append('EdgeBets. Championship week is ten title games only.')
lines.append('')
if no_picks:
    lines.append('No pick (disagreement under 2.5 points): ' +
                 ', '.join(f"{disp(a)} at {disp(h)}" for _, a, h, _, _, _ in no_picks) + '.')
    lines.append('')
lines.append('Home teams were taken from the EdgeBets listing order (away at home) and spot')
lines.append('checked against the EdgeBets matchup pages.')
lines.append('')
lines.append('## Picks, largest disagreement first')
lines.append('')
lines.append('| Band | Difference | Game | Pick | Market | Model |')
lines.append('|---|---|---|---|---|---|')
for p in picks:
    lines.append(f"| {p['band']} | {p['difference']:.2f} | {p['matchup']} | {p['pickText']} | "
                 f"{p['marketText']} | {p['modelText']} |")
lines.append('')
lines.append(f"All {len(picks)} picks replace the superseded v9 Week 15 picks on the Spread Picks Dashboard as pending Week 15 picks.")
lines.append('Combined Weeks 9, 10, 11, 12, 13 and 14 record before Week 15 grading: 149 wins,')
lines.append('133 losses, 3 pushes, plus 245.59 dollars paper on 28,500 dollars wagered.')
open(os.path.join(_HERE, 'week15_picks_2026_11_30_v10.md'), 'w').write('\n'.join(lines) + '\n')
with open(os.path.join(_HERE, 'week15_picks_2026_11_30_v10.json'), 'w') as f:
    json.dump(picks, f, indent=2)
for p in picks:
    print(p['band'], f"{p['difference']:.2f}", p['matchup'], '|', p['pickText'],
          '|', p['marketText'], '|', p['modelText'])
