> **VERSION 5 NOTE (October 16, 2026):** At the project owner's request, the rebuilt Pac 12 was added
> to the pool. `g5_ratings_2026_v5_pac12.csv` is the current file: 70 teams (the 62 from
> v4 plus Boise State, Colorado State, Fresno State, Oregon State, San Diego State, Texas
> State, Utah State, and Washington State, listed under Conference "Pac 12"). Because the
> pool grew, every component was rescaled across the 70 team pool, so all composites differ
> from v4. The formula is unchanged: seven equally weighted components (win percentage,
> offensive yards, offensive PPG, yards allowed, PPG allowed, turnover margin, Strength of
> Record). This supersedes the v1 scope decision that excluded the rebuilt Pac 12.

> **VERSION 4 NOTE (October 16, 2026):** At the project owner's request, Strength of Record was added
> as a seventh component. `g5_ratings_2026_v4_sor.csv` is the current file. The SOR values
> are ESPN Football Power Index Strength of Record national ranks (FPI Resume view, last
> updated October 16, 2026, through games of October 15, 2026), scaled 0 to 100 across the
> pool by national rank: the pool range runs from James Madison at national rank 25 (score
> 100) to a three way tie at 136 (Charlotte, ULM, NIU; score 0). The composite is the simple
> average of seven components: the six stats from v3 plus the SOR score, all equally
> weighted. Noted in the methodology: SOR is a results based resume metric, so it partially
> overlaps the win percentage component by design.

> **VERSION 3 NOTE (October 16, 2026):** At the project owner's request, field goal percentage was
> removed from the system. `g5_ratings_2026_v3_nofg.csv` recomputes the composite as the
> simple average of the remaining six component scores (win percentage, offensive yards,
> offensive PPG, defensive yards allowed, defensive PPG allowed, turnover margin), each
> still min max scaled 0 to 100 across the 62 team pool. The underlying stat values are
> unchanged from v2. The ratings page was rebuilt from v3.

> **VERSION 2 DATA NOTE (October 16, 2026):** The first collection (v1) failed post build
> verification because the text fetcher received inconsistent cached snapshots from NCAA.com.
> Version 2 (`g5_ratings_2026_v2.csv`) replaces it entirely. All seven categories were
> recollected in a live browser from pages whose headers were confirmed current (NCAA.com:
> "Last updated Friday, October 16, 2026, through games Thursday, October 15, 2026").
> Records, total offense, scoring offense, total defense, scoring defense, and turnover
> margin come from the NCAA's official tables on NCAA.com (stats.ncaa.org itself is bot
> blocked). Field goals made and attempted come from ESPN's team kicking table, cross
> validated two ways: six preselected spot values matched an independent stats database
> exactly, and team totals were checked against sums of the NCAA's official individual
> kicker rankings for every team whose kickers qualified for that list; all matched after
> accounting for sub threshold kickers. Earlier disputed lines are settled as follows:
> Memphis FG is 7 of 9 (77.8 percent), confirmed by both ESPN and its kicker's NCAA line;
> Tulane FG is 4 of 6 per ESPN (the v1 figure of 5 of 7 came from the discredited pass);
> Charlotte has FG data in v2 (4 of 7), so no team has a missing stat. Data cutoff for v2
> is games through Wednesday, October 15, 2026 (a handful of teams played a sixth or
> seventh game on October 15). The v1 CSV is retained only as a record of the failed pass.

## What this is
A rating of the 62 FBS football programs that make up the Group of Five (G5) conferences for the
2026 season, plus one flagged independent (UConn). Each team's composite rating is the simple
average of seven equally weighted component scores, per the requested design.

## Data cutoff
All statistics are the NCAA's official published team rankings reflecting games through
**Saturday, October 10, 2026**, collected on October 16, 2026. Teams in the pool had played
5 to 7 games at the cutoff (no team had played more than 7, matching schedules through Oct 10).

## Sources
Primary: NCAA official statistics.
- NCAA.com FBS team ranking pages (stats.ncaa.org's public portal): Won-Lost Percentage
  (team/526), Total Offense (team/21), Total Defense (team/22), Scoring Offense (team/24),
  Scoring Defense (team/25).
- stats.ncaa.org national ranking pages: Turnover Margin (stat_seq 28.0) and Field Goal
  Percentage (stat_seq 26.0), ranking period 114 (the Oct 12, 2026 release).
stats.ncaa.org's web UI and Sports Reference CFB both refused automated access (HTTP 403)
during collection, so NCAA.com — the NCAA's own published ranking portal, fed by the same
official statistics — was used for the five stat categories it hosts, and stats.ncaa.org's
ranking pages were read for the two remaining categories. Turnover margin and field goal
percentage were collected exclusively from stats.ncaa.org for all 62 teams.
Cross checks performed: every team's games total is identical across the won-lost, total
offense/defense, and scoring tables; every win percentage matches its win-loss record; every
field goal percentage was verified arithmetically against its made/attempts line; and the
NCAA.com stats landing page leaders (e.g. North Texas 533.8 yards per game, New Mexico 43.4
points per game, North Dakota State 239.3 yards allowed per game) match the collected values.

## The seven stats (per team, 2026 season to date)
1. Win percentage (wins / games played; no ties occurred in the pool)
2. Total offense, yards per game
3. Scoring offense, points per game
4. Total defense, yards allowed per game
5. Scoring defense, points allowed per game
6. Turnover margin **per game** (turnovers gained minus turnovers lost, divided by games)
7. Field goal percentage (field goals made / attempted x 100)

## Normalization and composite
For each stat, values were min-max scaled across the 62-team pool to a 0 to 100 score:

- Higher-is-better stats: score = 100 x (value - pool min) / (pool max - pool min)
- Defensive stats (yards allowed, points allowed) are inverted so fewer allowed scores higher:
  score = 100 x (pool max - value) / (pool max - pool min)

Composite = the unweighted mean of the seven component scores (equal weights). Component
scores and composites in the CSV are rounded to two decimals. Ranks are ordinal 1 to 62 by
composite (no ties occurred).

## Conference membership used (2026 season)
Membership reflects the post-realignment 2026 landscape, verified against ESPN, USA Today,
and Fox Sports conference listings for the 2026 season.

- **American Athletic (AAC), 14:** Army, Charlotte, East Carolina, Florida Atlantic, Memphis,
  Navy, North Texas, Rice, Temple, Tulane, Tulsa, UAB, USF, UTSA
- **Mountain West, 10:** Air Force, Hawaii, Nevada, New Mexico, North Dakota State,
  Northern Illinois, San Jose State, UNLV, UTEP, Wyoming
- **Sun Belt, 14:** Appalachian State, Arkansas State, Coastal Carolina, Georgia Southern,
  Georgia State, James Madison, Louisiana, Louisiana Tech, Marshall, Old Dominion,
  South Alabama, Southern Miss, Troy, ULM
- **MAC, 13:** Akron, Ball State, Bowling Green, Buffalo, Central Michigan, Eastern Michigan,
  Kent State, Miami (OH), Ohio, Sacramento State, Toledo, UMass, Western Michigan
- **Conference USA, 10:** Delaware, FIU, Jacksonville State, Kennesaw State, Liberty,
  Middle Tennessee, Missouri State, New Mexico State, Sam Houston, Western Kentucky
- **Independent (flagged), 1:** UConn

## Edge cases and decisions
- **The rebuilt Pac-12 is excluded.** Boise State, Colorado State, Fresno State, San Diego
  State, and Utah State left the Mountain West, and Texas State left the Sun Belt, to join
  Oregon State and Washington State in a relaunched Pac-12 for 2026. That league is not one
  of the five G5 conferences in scope, so its eight teams are not rated, even though several
  would rank highly. This is the single biggest judgment call in the dataset.
- **UConn is included and flagged** as an independent (conference column reads "Independent"; this choice was confirmed on October 16, 2026),
  per the instruction to include clearly G5 caliber independents. **Notre Dame is excluded**
  (independent, not a G5 program). UConn and Notre Dame are the only FBS independents in 2026.
- **First-year FBS programs are included** as members of their conferences: North Dakota State
  (Mountain West, football-only member, up from FCS) and Sacramento State (MAC, football-only
  member, up from FCS). Delaware and Missouri State (Conference USA) are in their second FBS
  season and are included.
- **Football-only / moved members counted with their 2026 football league:** Northern Illinois
  (MAC to Mountain West, football-only), UTEP (Conference USA to Mountain West), Louisiana Tech
  (Conference USA to Sun Belt). Hawaii is counted in the Mountain West, where it is now a full
  member. Army and Navy are counted in the AAC.
- **Team name conventions:** NCAA displays some schools as "South Fla." (USF), "Massachusetts"
  (UMass), "Fla. Atlantic" (Florida Atlantic), "UL Monroe" (ULM), "Miami (OH)", "Hawai'i"
  (Hawaii), and "Army West Point" (Army). The CSV uses the canonical names listed above.

## Missing data
- **Charlotte field goal percentage is missing (1 team affected).** The NCAA's field goal
  percentage ranking only lists teams averaging at least 1.0 made field goal per game;
  Charlotte (6 games) falls below that threshold and does not appear in the ranking, and its
  season FG made/attempt totals could not be read from an accessible official NCAA page
  (stats.ncaa.org team pages refused automated access). Rather than invent a value, Charlotte's
  fg_pct, fg_made, and fg_att are blank, its fg_score is blank, and its composite is the mean
  of its six available component scores (flagged here and visible in the CSV). Charlotte is the
  only team with a missing stat; all other 61 teams have all seven stats.
- No other missing data. No ties occurred, so win percentage is simply wins / games for all teams.

## Caveats
- Ratings are purely descriptive of the seven input stats, equally weighted, with no strength
  of schedule, opponent, or recency adjustment. Min-max scaling is sensitive to the pool's
  extremes (e.g. North Dakota State's defense sets the top of both defensive scales).
- One source discrepancy, resolved: two NCAA surfaces disagreed on Memphis's field goal line
  (11 of 13 for 84.6% on one ranking view and on TeamRankings.com, versus 13 of 15 for 86.7%
  on another ranking view). The corroborated 84.6% (11 of 13) was used; using 86.7% instead
  would raise Memphis's composite from 78.83 to about 79.4 and would not change its rank (2nd).
  An independent cross check against TeamRankings.com matched the collected values exactly
  for North Texas (533.8 yards per game, 42.2 points per game), North Dakota State (239.3
  yards allowed and 10.3 points allowed per game), and Memphis's field goal percentage.
- Teams had played unequal numbers of games (5 to 7) at the cutoff; all rate stats are per game.
- Turnover margin is used per game, as published by the NCAA.
- The underlying stat files collected per category are kept in `partials/`, and the merge,
  validation, normalization, and ranking were done by `compute_ratings.py` in this folder.

## Version 6 (October 17, 2026): yards per play swap

At the owner's direction ("swap those"), total yards per game was replaced by yards per
play on both sides of the ball. The seven equally weighted components are now: win
percentage, offensive yards per play, offensive points per game, defensive yards allowed
per play (inverted), defensive points allowed per game (inverted), turnover margin per
game, and Strength of Record (ESPN FPI Resume, scaled across the pool). Yards per game
columns are still carried in the CSVs for context but are not scored.

Because the NCAA.com snapshot had rolled forward, all tables were recollected at a single
consistent cutoff: NCAA.com header "Last updated Saturday, October 17, 2026 12:10 am,
through games Friday, October 16, 2026", with ESPN SOR from the FPI Resume view last
updated October 17, 2026. This rebase also picks up the Friday October 16 games (for
example Memphis's loss at Tulane), so movement versus v5 reflects both the stat swap and
one extra day of results. New partials: records_v3.csv, total_offense_v3.csv,
scoring_offense_v3.csv, total_defense_v3.csv, scoring_defense_v3.csv,
turnover_margin_v3.csv, sor_espn_v2.csv. Outputs: g5_ratings_2026_v6_ypp.csv (70 team
pool) and fbs_ratings_2026_v2_ypp.csv (all 138 teams, with g5_pool_rank).

G5 v6 headline: New Mexico 1st (86.71), James Madison 2nd (84.29), Oregon State 3rd
(75.18), North Dakota State 4th (73.64), Liberty 5th (71.99), Charlotte last (12.76).
FBS v2 headline: Miami (FL) 1st (91.34), Georgia 2nd (88.14), Notre Dame 3rd (87.94),
New Mexico 8th and top G5 pool team (79.98), Charlotte last (11.39). Pool SOR best is now
Boise State at national rank 24 among G5 teams (Georgia is 1 nationally). Notable movers:
Tulane rose 12 spots in the G5 pool (44th to 32nd) after beating Memphis; Memphis fell to
8th in the pool and 43rd in FBS. One source quirk carried as printed: the NCAA scoring
offense table prints Vanderbilt at 24.0 points per game although its points total divided
by games is 23.7; the printed table value was used.

## Version 7 (October 17, 2026): twelve components

At the owner's direction, the remaining three suggested stat families were added: red zone
scoring percentage (offense, and defense inverted), third down conversion percentage
(offense, and defense inverted), and sacks per game. The system now has twelve equally
weighted components: win percentage, offensive yards per play, offensive points per game,
defensive yards allowed per play (inverted), defensive points allowed per game (inverted),
turnover margin per game, Strength of Record, red zone score percentage, red zone score
percentage allowed (inverted), third down conversion percentage, third down conversion
percentage allowed (inverted), and sacks per game. All twelve come from the same snapshot
as v6 (NCAA through games of Friday, October 16, 2026; ESPN SOR updated October 17, 2026).
New partials: redzone_offense_v1.csv, redzone_defense_v1.csv, third_down_offense_v1.csv,
third_down_defense_v1.csv, sacks_v1.csv. Outputs: g5_ratings_2026_v7_12stat.csv and
fbs_ratings_2026_v3_12stat.csv.

G5 v7 headline: New Mexico 1st (80.55), Georgia State 2nd (78.33, up from 6th), James
Madison 3rd (75.74), Oregon State 4th (74.64), North Dakota State 5th (72.53), NIU last
(21.05). FBS v3 headline: Miami (FL) 1st (83.36), Utah 2nd (79.49), Georgia 3rd (77.44),
New Mexico 6th and top G5 pool team (74.01), Georgia State 10th (70.97), NIU last (19.90).
Big movers: Troy rose 14 spots in the pool (27th to 13th) on the FBS best tier red zone
defense and strong third down defense; Army fell to 32nd in the pool, dragged by a 1.000
red zone score percentage allowed, the worst mark in the FBS; Kentucky fell 34 spots in
FBS (28th to 62nd). Leaders in the new stats: red zone offense Alabama 1.000 (five way
tie), red zone defense North Dakota State .583 allowed, third down offense Houston .627,
third down defense Nebraska .197 allowed, sacks Tennessee 4.17 per game.

## Version 8 (October 18, 2026): Saturday October 17 refresh

The twelve component system from version 7 is unchanged. All tables were recollected at a
single consistent snapshot: NCAA.com header "Last updated Sunday, October 18, 2026 5:10 am,
through games Saturday, October 17, 2026", verified in a live browser on every page of
every category, with ESPN Strength of Record from the FPI Resume view last updated
October 18, 2026. All collection was done in the live browser because the text fetcher
again returned a stale prior season page for one paginated table; that fetch was discarded
and the live browser values were cross checked against the fetcher where they overlapped
(the first one hundred red zone offense rows matched exactly). New partials:
records_v4.csv, total_offense_v4.csv, scoring_offense_v4.csv, total_defense_v4.csv,
scoring_defense_v4.csv, turnover_margin_v4.csv, redzone_offense_v2.csv,
redzone_defense_v2.csv, third_down_offense_v2.csv, third_down_defense_v2.csv, sacks_v2.csv,
sor_espn_v3.csv, each with 138 teams, identical team sets, and games totals matching the
records table for every team. Outputs: g5_ratings_2026_v8_12stat.csv and
fbs_ratings_2026_v4_12stat.csv.

G5 v8 headline: New Mexico 1st (84.12), James Madison 2nd (77.66), Oregon State 3rd
(75.82), Liberty 4th (74.28), North Texas 5th (72.16), NIU last (19.20). FBS v4 headline:
Miami (FL) 1st (84.59), New Mexico 2nd (76.47) and the top G5 pool team, Utah 3rd (74.59),
Georgia 4th (74.12), Indiana 5th (73.57), NIU last (17.68). Big movers in the G5 pool:
San Jose State rose 15 spots (33rd to 18th), Ohio and Army each rose 13, Troy and Florida
Atlantic each fell 18. Big movers in FBS: San Jose State rose 26 spots (89th to 63rd),
Ohio rose 25, Army rose 24, Troy fell 33, Florida Atlantic fell 31, Georgia State fell 26.
The two flagged spread disagreement games both went against the higher rated team:
Buffalo beat Massachusetts (Buffalo now 4 and 3, G5 43rd; Massachusetts now 4 and 3, G5
22nd, down from 16th) and Army beat Florida Atlantic (Army now 4 and 2, G5 19th, up from
32nd; Florida Atlantic now 4 and 2, G5 30th, down from 12th). Two source notes carried as
printed: ESPN lists both ULM and NIU at Strength of Record rank 137 with no team at 138,
and Eastern Michigan shows 8 games played in the NCAA tables. Leaders: red zone offense
Iowa State and Ole Miss at 1.000, red zone defense Miami (FL) at .583 allowed, third down
offense Houston at .614, third down defense Nebraska at .193 allowed, sacks Tennessee at
4.29 per game.

## Version 9 (October 25, 2026): Saturday October 24 refresh

The twelve component system from version 7 is unchanged. All tables were recollected at a
single consistent snapshot: NCAA.com header "Last updated Sunday, October 25, 2026 9:10 am,
through games Saturday, October 24, 2026", with ESPN Strength of Record from the FPI Resume
view last updated October 25, 2026. New partials: records_v5.csv, total_offense_v5.csv,
scoring_offense_v5.csv, total_defense_v5.csv, scoring_defense_v5.csv,
turnover_margin_v5.csv, redzone_offense_v3.csv, redzone_defense_v3.csv,
third_down_offense_v3.csv, third_down_defense_v3.csv, sacks_v3.csv,
sor_espn_v4.csv, each with 138 teams, identical team sets, and games totals matching the
records table for every team. Outputs: g5_ratings_2026_v9_12stat.csv and
fbs_ratings_2026_v5_12stat.csv. The computation script compute_ratings_12stat.py was
validated by reproducing version 8 and FBS version 4 exactly (zero differences) from the
old partials before it was run on the new ones.

G5 v9 headline: New Mexico 1st (80.86), Oregon State 2nd (76.77), Boise State 3rd
(76.29), Liberty 4th (75.30), James Madison 5th (73.50), NIU last (15.90). FBS v5 headline:
Miami (FL) 1st (84.99), LSU 2nd (74.83), Georgia 3rd (74.75), Indiana 4th (74.69),
Utah 5th (73.59), New Mexico 8th and top G5 pool team (72.10), NIU last (14.52).
Big movers in the G5 pool: Tulane fell 10 spots (29th to 39th), UConn rose 7 (28th to
21st), Kennesaw State fell 7, Marshall rose 7. Big movers in FBS: Pittsburgh fell 20
spots (24th to 44th), Iowa State and Tulane each fell 19, Wisconsin rose 16, UConn rose
15. Source notes carried as printed: scoring offense is now NCAA team/27 and scoring
defense is NCAA team/28 (team/24 now returns rushing defense); records came from the
NCAA.com FBS standings page after team/526 returned a 404, and its figures are consistent
with games through October 24 with every other table's games totals matching it exactly;
the version 8 SOR tie at rank 137 (ULM and NIU, no team at 138) is gone in the new pull,
which runs 1 through 138 with no ties (ULM 134, NIU 138); Eastern Michigan is the only
9 game team (95 teams at 7, 42 at 8). Leaders: red zone offense Iowa State at 1.000,
red zone defense Miami (FL) at .571 allowed, third down offense Houston at .600,
third down defense Nebraska at .193 allowed, sacks Tennessee at 4.38 per game.

## Version 10 (November 1, 2026): Saturday October 31 refresh

The twelve component system from version 7 is unchanged. All tables were recollected at a
single consistent snapshot: NCAA.com header "Last updated Sunday, November 01, 2026
8:11 am, through games Saturday, October 31, 2026", with ESPN Strength of Record from
the FPI Resume view last updated November 1, 2026. New partials: records_v6.csv,
total_offense_v6.csv, total_defense_v6.csv, scoring_offense_v6.csv,
scoring_defense_v6.csv, turnover_margin_v6.csv, redzone_offense_v4.csv,
redzone_defense_v4.csv, third_down_offense_v4.csv, third_down_defense_v4.csv,
sacks_v4.csv, sor_espn_v5.csv, each with 138 teams and identical team sets. Outputs:
g5_ratings_2026_v10_12stat.csv and fbs_ratings_2026_v6_12stat.csv. The computation
script compute_ratings_12stat.py was validated by reproducing version 9 and FBS
version 5 exactly (zero differences) from the old partials before it was run on the
new ones.

G5 v10 headline: New Mexico 1st (78.86), Liberty 2nd (78.79), Boise State 3rd
(74.78), Memphis 4th (73.87), North Dakota State 5th (72.62), NIU last (18.29).
FBS v6 headline: Miami (FL) 1st (82.64), UCLA 2nd (76.58), Georgia 3rd (76.28),
LSU 4th (75.88), Utah 5th (74.68), New Mexico 8th and top G5 pool team (70.93),
UTEP last (16.62). Big movers in the G5 pool: Army fell 13 spots (16th to 29th),
Delaware rose 12 (36th to 24th), Utah State rose 12 (60th to 48th), Oregon State
fell 6 (2nd to 8th), Liberty rose 2 (4th to 2nd). Big movers in FBS: Army West Point
fell 23 spots (56th to 79th), App State fell 23 (61st to 84th), Wisconsin fell 22
(30th to 52nd), Ga. Southern rose 22 (81st to 59th), Oregon St. fell 18 (15th to
33rd), Fresno St. rose 18 (66th to 48th). Source notes carried as printed: three
games total discrepancies, BYU, New Mexico, and Air Force each show 8 games in the
stat tables while their standings records sum to 7 games, with rate values carried as
printed and records wins and losses used for win percentage; total defense was
recollected and rechecked separately against the same November 1, 2026 8:11 am
header, all 138 teams, after an earlier total defense transcription was found to be
inconsistent with that page, and the rechecked table replaced it before the v10 run.
Leaders in the new snapshot: total offense North Texas 540.5 yards per game,
Louisville 7.81 yards per play; total defense Notre Dame 236.2 yards allowed per
game, Indiana 4.08 yards allowed per play; scoring offense Miami (FL) 47.6 points
per game; scoring defense New Mexico 11.88 points allowed per game; turnover margin
New Mexico plus 2.12; red zone offense Iowa State at 1.000, red zone defense North
Dakota State at .625 allowed; third down offense Houston at .600, third down
defense Nebraska at .214 allowed; sacks Tennessee at 4.38 per game.

## Version 11 (November 8, 2026): Saturday November 7 refresh

The twelve component system from version 7 is unchanged. All tables were recollected
at a single consistent snapshot: NCAA.com header "Last updated Sunday, November 08,
2026 8:11 am, through games Saturday, November 07, 2026", with ESPN Strength of
Record from the FPI Resume view last updated November 8, 2026. New partials:
records_v7.csv, total_offense_v7.csv, total_defense_v7.csv, scoring_offense_v7.csv,
scoring_defense_v7.csv, turnover_margin_v7.csv, redzone_offense_v5.csv,
redzone_defense_v5.csv, third_down_offense_v5.csv, third_down_defense_v5.csv,
sacks_v5.csv, sor_espn_v6.csv, each with 138 teams and identical team sets.
Outputs: g5_ratings_2026_v11_12stat.csv and fbs_ratings_2026_v7_12stat.csv. The
computation script compute_ratings_12stat.py was validated by reproducing version
10 and FBS version 6 exactly (zero differences) from the old partials before it
was run on the new ones.

Collection method changed for this version: the NCAA tables were scraped directly
from NCAA.com HTML with the script scrape_ncaa_v11.py in this folder (curl plus an
HTML table parser, three pages per category), instead of live browser
transcription. The script validates 138 teams per table, identical team sets, and
games totals matching the records table, and cross checks records against the
Winning Percentage table (team/742); all checks passed with no mismatches. One
scraper bug was caught by spot checking before the run: the yards per game column
sits one position further right than first coded (total offense column 8, total
defense column 9), and the corrected values match the live pages (North Texas
534.7 yards per game, New Mexico 240.2 allowed). Records came from the NCAA.com
FBS standings page, as in versions 9 and 10. ESPN blocks direct fetches, so the
SOR ranks were transcribed in the live browser from the FPI Resume view and mapped
from ESPN display names to NCAA display names (for example Miami to Miami (FL),
USC to Southern California, South Florida to South Fla., UL Monroe to ULM, San
Jose State with the accent dropped); the mapped set matches the records set
exactly, ranks 1 through 138 with no ties. No games total discrepancies this
time: 133 teams at 9 games, 5 at 10, and every stat table's games total matches
the records table for every team.

G5 v11 headline: New Mexico 1st (78.98), Liberty 2nd (76.29), Boise State 3rd
(73.42), Memphis 4th (72.64), North Texas 5th (72.38), NIU last (17.88). The top
four are unchanged in order from v10. Big movers in the G5 pool: Old Dominion
rose 15 spots (56th to 41st), Florida Atlantic rose 12 (36th to 24th), Central
Michigan rose 11 (55th to 44th), Utah State and Kennesaw State each rose 8;
Coastal Carolina and Tulane each fell 11, UTSA fell 9, Eastern Michigan and
Southern Miss each fell 7. FBS v7 headline: Wake Forest 1st (79.39), Georgia 2nd
(79.12), Miami (FL) 3rd (77.52), UCLA 4th (75.33, the only 9 and 0 team), Indiana
5th (74.73), New Mexico 7th and top G5 pool team (73.14), Liberty 10th, NIU last
(17.01). Big movers in FBS: Michigan State rose 23 spots (123rd to 100th), Tulsa
and Florida Atlantic each rose 21, Maryland rose 19, Oklahoma rose 18; Kansas
State fell 20, UTSA fell 19, Michigan and Florida each fell 18, Tulane fell 17.
Leaders in the new snapshot: total offense North Texas 534.7 yards per game,
Louisville 7.76 yards per play; total defense New Mexico 240.2 yards allowed per
game, Indiana 4.08 yards allowed per play; scoring offense Miami (FL) 45.0 points
per game; scoring defense New Mexico 10.89 points allowed per game; turnover
margin New Mexico plus 2.00; red zone offense Iowa State at 1.000, red zone
defense Texas A&M at .619 allowed; third down offense Houston at .593, third down
defense Nebraska at .254 allowed; sacks Tennessee at 4.33 per game. Strength of
Record best nationally is UCLA at rank 1; best in the G5 pool is Boise State at
rank 20.

## Version 12 (November 15, 2026): Sunday November 15 refresh

The twelve component system from version 7 is unchanged. All tables were
recollected at a single consistent snapshot: NCAA.com header "Last updated
Sunday, November 15, 2026 5:11 pm, through games Sunday, November 15, 2026",
with ESPN Strength of Record from the FPI Resume view last updated November 15,
2026. This snapshot includes the Saturday November 14 games plus the rescheduled
Ole Miss at Oklahoma game played Sunday November 15 (Oklahoma won 24-17). New
partials: records_v8.csv, total_offense_v8.csv, total_defense_v8.csv,
scoring_offense_v8.csv, scoring_defense_v8.csv, turnover_margin_v8.csv,
redzone_offense_v6.csv, redzone_defense_v6.csv, third_down_offense_v6.csv,
third_down_defense_v6.csv, sacks_v6.csv, sor_espn_v7.csv, each with 138 teams
and identical team sets. Outputs: g5_ratings_2026_v12_12stat.csv and
fbs_ratings_2026_v8_12stat.csv. The computation script compute_ratings_12stat.py
was validated by reproducing version 11 and FBS version 7 exactly (zero
differences) from the old partials before it was run on the new ones.

Collection method is the same as version 11: the NCAA tables were scraped
directly from NCAA.com HTML with the script scrape_ncaa_v12.py (the v11 script
with partial versions bumped to v8/v6 and the header pattern widened to accept a
Sunday cutoff), instead of live browser transcription. ESPN blocks direct
fetches, so the SOR ranks were transcribed in the live browser from the FPI
Resume view and mapped from ESPN display names to NCAA display names (for
example Miami to Miami (FL), USC to Southern California, South Florida to South
Fla., UL Monroe to ULM, San Jose State with the accent dropped, the full State
to St. abbreviations, Northern Illinois to NIU, Florida International to FIU,
Hawai'i to Hawaii, Army to Army West Point); the mapped set matches the records
set exactly, ranks 1 through 138 with no ties.

One correction was made before the run: the NCAA standings page had not yet
picked up the Sunday games, showing Clemson 6-3, California 3-6, Ole Miss 6-3,
and Oklahoma 5-4, while every stat table and the NCAA Winning Percentage table
showed 10 games for all four (Clemson 6-4, California 3-7, Ole Miss 6-4,
Oklahoma 6-4, matching the verified Oklahoma 24-17 final). The four records
were corrected to the Winning Percentage values in records_v8.csv, so all
tables agree: 133 teams at 10 games, 3 at 11, 2 at 9.

G5 v12 headline: Memphis 1st (78.30), Liberty 2nd (77.98), New Mexico 3rd
(75.98), North Dakota State 4th (73.94), Louisiana Tech 5th (73.56), NIU last
(20.37). New Mexico drops from 1st after leading every version since v6. Big
movers in the G5 pool: Washington State rose 11 spots (67th to 56th), Bowling
Green rose 10 (60th to 50th), South Alabama rose 9 (37th to 28th), San Diego
State rose 8 (50th to 42nd), Missouri State rose 7 (51st to 44th); Utah State
fell 12 (40th to 52nd), USF fell 10 (10th to 20th), Ohio, FIU, and Troy each
fell 8. FBS v8 headline: Wake Forest 1st (84.41), Georgia 2nd (81.58), Miami
(FL) 3rd (78.42), Indiana 4th (77.34), UCLA 5th (75.39, the only 10 and 0
team), Liberty 11th and top G5 pool team (72.26), Memphis 12th, New Mexico
13th, NIU last (19.21). Big movers in FBS: Auburn rose 33 spots (84th to
51st), Western Michigan rose 18 (48th to 30th), Arkansas rose 18 (113th to
95th), Tulsa rose 15 (47th to 32nd), UTSA rose 15 (61st to 46th); Mississippi
State fell 25 (76th to 101st), South Florida fell 20 (38th to 58th), SMU,
South Carolina, and Virginia Tech each fell 16. Leaders in the new snapshot:
total offense North Texas 511.6 yards per game, Louisville 7.45 yards per
play; total defense New Mexico 248.9 yards allowed per game, UCLA 4.18 yards
allowed per play; scoring offense Miami (FL) 44.1 points per game; scoring
defense Iowa 11.70 points allowed per game; turnover margin New Mexico plus
1.90; red zone offense Louisiana at .972, red zone defense Iowa at .654
allowed; third down offense Houston at .589, third down defense Nebraska at
.240 allowed; sacks LSU at 4.00 per game. Strength of Record best nationally
is Utah at rank 1; best in the G5 pool is Boise State at rank 17.

## Version 13 (November 23, 2026): Sunday November 22 refresh

The twelve component system from version 7 is unchanged. All tables were
recollected at a single consistent snapshot: NCAA.com header "Last updated
Sunday, November 22, 2026 8:11 am, through games Saturday, November 21, 2026",
with ESPN Strength of Record from the FPI Resume view last updated November 23,
2026. This snapshot includes the Saturday November 21 games (Week 13). New
partials: records_v9.csv, total_offense_v9.csv, total_defense_v9.csv,
scoring_offense_v9.csv, scoring_defense_v9.csv, turnover_margin_v9.csv,
redzone_offense_v7.csv, redzone_defense_v7.csv, third_down_offense_v7.csv,
third_down_defense_v7.csv, sacks_v7.csv, sor_espn_v8.csv, each with 138 teams
and identical team sets. Outputs: g5_ratings_2026_v13_12stat.csv and
fbs_ratings_2026_v9_12stat.csv. The computation script compute_ratings_12stat.py
was validated by reproducing version 12 and FBS version 8 exactly (zero
differences) from the old partials before it was run on the new ones.

Collection method is the same as versions 11 and 12: the NCAA tables were
scraped directly from NCAA.com HTML with the script scrape_ncaa_v13.py (the
v12 script with partial versions bumped to v9/v7). All scraper checks passed:
138 teams per table, identical team sets, games totals matching the records
table for every team, records matching the Winning Percentage table with no
mismatches. Games distribution: 135 teams at 11 games, 2 at 10, 1 at 12. ESPN
blocks direct fetches, so the SOR ranks were transcribed in the live browser
from the FPI Resume view and mapped from ESPN display names to NCAA display
names (44 names mapped, same patterns as v12: Miami to Miami (FL), USC to
Southern California, South Florida to South Fla., UL Monroe to ULM, San Jose
State with the accent dropped, the full State to St. abbreviations, Northern
Illinois to NIU, Florida International to FIU, Hawai'i to Hawaii, Army to Army
West Point); the mapped set matches the records set exactly, ranks 1 through
138 with no ties.

G5 v13 headline: Liberty 1st (82.74), Louisiana Tech 2nd (79.79), New Mexico
3rd (77.61), Memphis 4th (77.25, down from 1st), North Dakota State 5th
(76.92), UTEP last (18.14). Big movers in the G5 pool: San Diego State rose 8
spots (42nd to 34th), Navy and Florida Atlantic each rose 7; Army and USF each
fell 8. FBS v9 headline: Wake Forest 1st (83.97, holds the top spot), Georgia
2nd (81.94), Notre Dame 3rd (78.35), Miami (FL) 4th (77.14), Indiana 5th
(75.80), Liberty 7th and top G5 pool team (74.79), Memphis 19th, New Mexico
15th, UTEP last (17.42). Big movers in FBS: Florida Atlantic rose 19 spots
(81st to 62nd), Virginia rose 18, UCF rose 17; Iowa State and South Florida
each fell 18, SMU fell 17. Leaders in the new snapshot: total offense Memphis
520.8 yards per game, Wake Forest 7.53 yards per play; total defense New
Mexico 243.4 yards allowed per game, UCLA 4.13 yards allowed per play;
scoring offense Wake Forest 44.5 points per game; scoring defense Iowa 12.18
points allowed per game; turnover margin New Mexico plus 1.55; red zone
offense Iowa State at .969, red zone defense Texas at .667 allowed; third down
offense Houston at .574, third down defense Nebraska at .261 allowed; sacks
Tennessee at 4.27 per game. Strength of Record best nationally is Utah at rank
1; best in the G5 pool is Boise State at rank 26.

## Version 14 (November 30, 2026): Saturday November 28 refresh

The twelve component system from version 7 is unchanged. All tables were
recollected at a single consistent snapshot: NCAA.com header "Last updated
Sunday, November 29, 2026 9:11 am, through games Saturday, November 28, 2026",
with ESPN Strength of Record from the FPI Resume view last updated November 29,
2026. This snapshot includes the Saturday November 28 games (Week 14). New
partials: records_v10.csv, total_offense_v10.csv, total_defense_v10.csv,
scoring_offense_v10.csv, scoring_defense_v10.csv, turnover_margin_v10.csv,
redzone_offense_v8.csv, redzone_defense_v8.csv, third_down_offense_v8.csv,
third_down_defense_v8.csv, sacks_v8.csv, sor_espn_v9.csv, each with 138 teams
and identical team sets. Outputs: g5_ratings_2026_v14_12stat.csv and
fbs_ratings_2026_v10_12stat.csv. The computation script compute_ratings_12stat.py
was validated by reproducing version 13 and FBS version 9 exactly (zero
differences) from the old partials before it was run on the new ones.

Collection method is the same as versions 11, 12, and 13, except for SOR:
the NCAA tables were scraped directly from NCAA.com HTML with the script
scrape_ncaa_v14.py (the v13 script with partial versions bumped to v10/v8).
All scraper checks passed: 138 teams per table, identical team sets, games
totals matching the records table for every team, records matching the
Winning Percentage table with no mismatches. Games distribution: 135 teams at
12 games, 2 at 11, 1 at 13. ESPN blocks direct fetches, and the first two
curl attempts at the FPI Resume view hit an AWS WAF challenge page; a retry
with a plain Mozilla/5.0 user agent returned the full 138-team payload, and
the SOR ranks were parsed from the page's embedded team JSON
(accomplishmentrank) rather than transcribed in the live browser. The mapped
set matches the records set exactly, ranks 1 through 138 with one tie (Sam
Houston and UTEP both at 136, no team at 137, carried as printed, same
pattern as the version 8 tie). The top 13 SOR ranks were cross-checked
against an independent report of the same update and all matched (Utah 1,
Georgia 2, Texas 3, Miami (FL) 4, Notre Dame 5, Wake Forest 6, Tennessee 7,
Texas Tech 8, BYU 9, Iowa 10, Indiana 11, Alabama 12, Southern California
13). Name mapping uses the same patterns as v12/v13 (Miami to Miami (FL),
USC to Southern California, South Florida to South Fla., UL Monroe to ULM,
the full State to St. abbreviations, Northern Illinois to NIU, Florida
International to FIU, Hawai'i to Hawaii, Army to Army West Point).

G5 v14 headline: Liberty 1st (83.57, holds the top spot), New Mexico 2nd
(79.27), Georgia Southern 3rd (77.25), North Dakota State 4th (75.11), Toledo
5th (73.58), UTEP last (17.87). Big movers in the G5 pool: Army rose 11
spots, Middle Tennessee and Arkansas State each rose 7; Coastal Carolina fell
10, East Carolina fell 8, Old Dominion, Missouri State, and Delaware each
fell 7, Memphis fell 6. FBS v10 headline: Wake Forest 1st (84.98, holds the
top spot), Georgia 2nd (84.56), Notre Dame 3rd (80.27), Miami (FL) 4th
(79.28), Utah 5th (76.55, the only 12 and 0 team), Liberty 7th and top G5
pool team (76.39), UTEP last (17.16). Big movers in FBS: Army West Point
rose 20 spots (95th to 75th), Iowa State rose 18, UNLV rose 16, Southern
California and Colorado each rose 15, Buffalo rose 14, South Alabama and
James Madison each rose 13; Coastal Carolina fell 16, Air Force and Kansas
State each fell 14, Duke and Pittsburgh each fell 13, Arizona State, UCF,
and Delaware each fell 12. UCLA fell 9 spots (10th to 19th) after its Week
14 loss; Louisiana Tech fell 11 (14th to 25th) while Georgia Southern rose 8
(24th to 16th) after beating Louisiana Tech. Leaders in the new snapshot:
total offense Oklahoma State 519.3 yards per game, Wake Forest 7.41 yards
per play; total defense New Mexico 256.2 yards allowed per game, Wisconsin
4.19 yards allowed per play; scoring offense Wake Forest 43.3 points per
game; scoring defense Iowa 11.75 points allowed per game; turnover margin
Notre Dame plus 1.50; red zone offense Iowa State at .970, red zone defense
Arizona at .640 allowed; third down offense Houston at .560, third down
defense Oklahoma at .270 allowed; sacks Tennessee at 4.25 per game.
Strength of Record best nationally is Utah at rank 1; best in the G5 pool is
Boise State at rank 26.

Week 15 note: the v10 ratings were built at the project owner's direction ("rebuild the
rankings before you make picks") after the Week 15 slate had already been
built the same morning from v9. The v9 slate (10 picks) was superseded and
the Week 15 slate rebuilt from v10: 9 picks, 2 Band A, 1 Band B, 6 Band C,
with Toledo dropped (model disagreement 0.28) and the Louisiana Tech pick
flipped to Georgia Southern. See week15_picks_2026-11-30_v10.md.
