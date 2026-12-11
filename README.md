# G5 and FBS College Football Ratings

A rating system for all 138 FBS college football teams, plus a focused
ranking of the 70 team Group of Five pool, and a spread model built on
the ratings. The ratings are descriptive and transparent: 12 equally
weighted components, each scaled 0 to 100, averaged into one composite
number per team. The spread model turns the ratings into picks against
market lines, tracked as paper only bets.

## What this is

Two rankings come out of one computation. The FBS list ranks all 138
teams. The G5 list ranks the 70 team pool of Group of Five programs.
The same team can have a different composite in each list, because each
component is scaled across the pool being ranked.

The current ratings in data/ are version 14 for the G5 pool and version
10 for FBS, through games played Saturday, November 28, 2026.

Top of the FBS list: Wake Forest 84.98, Georgia 84.56, Notre Dame
80.27, Miami (FL) 79.28, Utah 76.55. Top of the G5 pool: Liberty
83.57, New Mexico 79.27, Georgia Southern 77.25, North Dakota State
75.11, Toledo 73.58. UTEP is last in both lists.

## The playoff field

If the season ended today, the model field is the top 5 conference
champs plus the next 7 teams. Wake Forest, Georgia, Utah, and Indiana
take the four byes. The full bracket is in
cfp_model_field_2026_11_30.png, built from the version 10 ratings
through games played Saturday, November 28, 2026. Champs are
projected: the highest rated team in each conference.

After the conference championship games, the version 11 ratings
produced a model field of Georgia, Wake Forest, Indiana, and Utah
with byes, then Notre Dame, Miami (FL), Iowa, Liberty, Arizona,
Tennessee, Louisville, and Georgia Southern. The committee field
announced December 6, 2026 shares 8 of those 12 teams.
cfp_field_vs_actual_2026_12_11.png puts the two fields side by
side. cfp_title_odds_2026_12_11.png plays both brackets through
with the version 11 ratings and the spread formula from this repo:
Georgia and Wake Forest are near co favorites in either bracket at
about 23 percent each, and the seeding swing moves Indiana from
10.0 percent with a bye to 4.3 percent as the actual 9 seed, while
Notre Dame rises from 10.9 percent to 17.1 percent with the real
bye.

## The 12 components

Every component is a season to date rate or rank for the team, drawn
from NCAA official statistics except Strength of Record, which comes
from ESPN.

1. Win percentage
2. Offensive yards per play
3. Offensive points per game
4. Defensive yards allowed per play, inverted so fewer allowed scores higher
5. Defensive points allowed per game, inverted
6. Turnover margin per game
7. Strength of Record, the ESPN FPI Resume national rank, inverted so a better rank scores higher
8. Red zone score percentage, offense
9. Red zone score percentage allowed, defense, inverted
10. Third down conversion percentage, offense
11. Third down conversion percentage allowed, defense, inverted
12. Sacks per game

## How the ratings are built

Each component is scaled 0 to 100 across the pool being ranked, using
min max scaling. Defensive components are inverted so that fewer yards
or points allowed scores higher. Strength of Record is scaled by
national rank within the pool, so the best rank in the pool scores 100
and the worst scores 0. The composite rating is the simple mean of the
12 component scores, each rounded to two decimals. Ranks are ordinal by
composite, with no ties in the current lists.

The G5 pool is the 70 teams of the five Group of Five conferences plus
the rebuilt Pac 12 and flagged independents, as listed in
data/g5_conferences.csv. The full membership history and every data
note are in methodology.md.

## The spread model

The spread model compares the ratings with the market line for a game.

Start with the home team rating minus the away team rating. Multiply
that difference by 0.485. Add 3.55 for home field advantage. Take the
negative of the total. The result is the model spread for the home
team. A negative result means the home team is favored by that many
points, and a positive result means the away team is favored. At
neutral sites there is no home field advantage, so use 0 in place of
3.55.

A pick is made when the absolute difference between the model spread
and the market spread is 2.5 points or more. Picks are grouped by the size
of that difference. Band A is 7 points or more, Band B is 4 to 6.9 points,
Band C is 2.5 to 3.9 points. The side picked is the team the model
says is underpriced relative to the market line.

## Honest record

These are hypothetical paper bets, tracked at flat 100 dollars per
pick at minus 110, with no real money wagered and no sportsbook
account used. No profit is guaranteed, and past paper results do not
predict future results.

Through Week 14, the season record is 149 wins, 133 losses, and 3
pushes, for plus 245.59 dollars in paper profit on 28,500 dollars
wagered. By band: Band A is 21 wins and 23 losses, minus 390.89
dollars. Band B is 24 wins, 26 losses, and 1 push, minus 418.16
dollars. Band C is 104 wins, 84 losses, and 2 pushes, plus 1,054.64
dollars. Band C has carried the season so far, while Bands A and B
are underwater, and that split may not hold.

## How to run it

Python 3, standard library only. There are no third party packages to
install, so no requirements file is included.

Step 1, collect the data. Run the scraper:

```
python3 scrape_ncaa_v14.py
```

That writes the NCAA tables into partials/. The Strength of Record
file is not collected by this script. It comes from the ESPN FPI
Resume view, which blocks direct fetches, so collect it separately
and save it as sor_espn_v9.csv in partials/. The method used for
version 14 is described in methodology.md.

Step 2, compute the ratings. From the repo root:

```
python3 compute_ratings_12stat.py partials records_v10.csv total_offense_v10.csv total_defense_v10.csv scoring_offense_v10.csv scoring_defense_v10.csv turnover_margin_v10.csv redzone_offense_v8.csv redzone_defense_v8.csv third_down_offense_v8.csv third_down_defense_v8.csv sacks_v8.csv sor_espn_v9.csv data/g5_ratings_2026_v14_12stat.csv data/fbs_ratings_2026_v10_12stat.csv
```

Running that command reproduces the two ratings files in data/. The
script validates that it sees 138 teams and a 70 team G5 pool, and it
prints the top and bottom team of each list.

Step 3, build picks. The pick builder is the Week 15 championship
week example:

```
python3 build_week15_picks_v10.py
```

It reads data/fbs_ratings_2026_v10_12stat.csv and writes
week15_picks_2026_11_30_v10.md and week15_picks_2026_11_30_v10.json.
The game list and market lines are written into the script as the
Week 15 example. Replace them with your own slate and lines to price
a different week.

## Data sources

NCAA official statistics, published on NCAA.com: team tables for won
lost percentage, total offense, total defense, scoring offense,
scoring defense, turnover margin, red zone offense and defense, third
down offense and defense, and sacks, plus the FBS standings page for
records. Strength of Record comes from the ESPN Football Power Index
Resume view. Users fetch their own data. This repo ships the computed
ratings, not the raw scraped tables, and partials/ is excluded from
version control.

## Repo layout

```
compute_ratings_12stat.py     the ratings engine
scrape_ncaa_v14.py            the NCAA.com scraper
build_week15_picks_v10.py     the Week 15 pick builder, an example slate
cfp_model_field_2026_11_30.png   the 12 team playoff field graphic, from the version 10 ratings
cfp_field_vs_actual_2026_12_11.png   the model field against the actual committee field, from the version 11 ratings
cfp_title_odds_2026_12_11.png   title chances in both brackets, from the version 11 ratings
methodology.md                full version history, v1 through v14, with data notes
data/g5_ratings_2026_v14_12stat.csv   the current G5 ratings
data/fbs_ratings_2026_v10_12stat.csv  the current FBS ratings
data/g5_conferences.csv       conference for each of the 70 G5 pool teams
.gitignore                    keeps raw scraped tables, caches, and local config out of version control
LICENSE                       the MIT License
```

## Caveats

The ratings are descriptive, not predictive in any deep sense. All 12
components are equally weighted, with no strength of schedule,
opponent, or recency adjustment. Min max scaling is sensitive to the
pool extremes, so one outstanding team can stretch a scale. Strength
of Record is a results based resume metric, so it overlaps win
percentage by design. The spread model is a simple linear fit with two
constants, 0.485 and 3.55, and a modest paper edge. It is not a money
making system, and the record by band shows the edge is concentrated
in Band C.

## License

This repo is released under the MIT License. See LICENSE for the full text.
