# Player linkage and research cohort

Day 2 audit of nine competition CSVs. The player universe contains **510** unique IDs. The primary cohort contains **401** (78.6%) with Combine results and player tracking plus at least one linked, post-Combine regular-season NFL player-play and tracking stream.

## Relational integrity

Checked complete and unique player, result, career, game, player-play, Combine frame, and NFL frame keys. The three season files had disjoint game IDs and the combined tracking stream key was unique. Player-play rows are unique at (game_id, play_id, nfl_id). Raw NFL frames link many-to-one at that key when a player-play record exists. Collapsing tracking to that key supports a one-to-zero-or-one join to player-play. Join tests also check play and game grain independently. The foreign-key tests are empirical checks on this release.

Combine tracking contains 431,094 PLAYER frames and 32,095 BALL frames. All 54 of 54 BALL identifier tokens also appear in player metadata. Ball observations were excluded before player linkage and all drill coverage counts.

### Foreign-key and reverse-coverage checks

For a tracking child, rows count frames and keys count distinct child keys at the indicated grain. Year-specific checks use all seasons of the parent relation except for the explicit games_YEAR comparison. Unused parent keys in those rows include other seasons. `Max child rows/key` measures matched multiplicity at the stated grain.

| Relationship (key) | Season | Child rows | Incomplete | Orphan rows | Orphan keys | Matched keys | Unused parent keys | Max child rows/key |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| career -> players (nfl_id) | all | 510 | 0 | 0 | 0 | 510 | 0 | 1 |
| combine_players -> players (nfl_id) | all | 431,094 | 0 | 0 | 0 | 510 | 0 | 1,305 |
| combine_players -> players (nfl_id, draft_year) | all | 431,094 | 0 | 0 | 0 | 510 | 0 | 1,305 |
| combine_players -> results (nfl_id, draft_year) | all | 431,094 | 0 | 0 | 0 | 510 | 0 | 1,305 |
| plays -> games (game_id) | all | 314,197 | 0 | 0 | 0 | 1,001 | 1 | 812 |
| plays -> players (nfl_id) | all | 314,197 | 0 | 0 | 0 | 497 | 13 | 3,942 |
| plays -> tracks (game_id, play_id, nfl_id) | all | 314,197 | 0 | 1,750 | 1,750 | 312,447 | 2,497 | 1 |
| results -> players (nfl_id) | all | 510 | 0 | 0 | 0 | 510 | 0 | 1 |
| results -> players (nfl_id, draft_year) | all | 510 | 0 | 0 | 0 | 510 | 0 | 1 |
| tracking_2023 -> games (game_id) | 2023 | 3,665,443 | 0 | 0 | 0 | 333 | 669 | 29,855 |
| tracking_2023 -> games_2023 (game_id) | 2023 | 3,665,443 | 0 | 0 | 0 | 333 | 1 | 29,855 |
| tracking_2023 -> players (nfl_id) | 2023 | 3,665,443 | 0 | 0 | 0 | 156 | 354 | 98,097 |
| tracking_2023 -> plays (game_id, play_id, nfl_id) | 2023 | 3,665,443 | 0 | 31,830 | 449 | 50,462 | 263,735 | 340 |
| tracking_2023 -> plays_at_play_grain (game_id, play_id) | 2023 | 3,665,443 | 0 | 9,939 | 139 | 31,551 | 83,403 | 776 |
| tracking_2024 -> games (game_id) | 2024 | 7,827,944 | 0 | 0 | 0 | 334 | 668 | 46,087 |
| tracking_2024 -> games_2024 (game_id) | 2024 | 7,827,944 | 0 | 0 | 0 | 334 | 0 | 46,087 |
| tracking_2024 -> players (nfl_id) | 2024 | 7,827,944 | 0 | 0 | 0 | 318 | 192 | 88,790 |
| tracking_2024 -> plays (game_id, play_id, nfl_id) | 2024 | 7,827,944 | 0 | 62,071 | 857 | 107,863 | 206,334 | 688 |
| tracking_2024 -> plays_at_play_grain (game_id, play_id) | 2024 | 7,827,944 | 0 | 3,572 | 49 | 40,282 | 74,672 | 1,544 |
| tracking_2025 -> games (game_id) | 2025 | 11,160,903 | 0 | 0 | 0 | 334 | 668 | 57,058 |
| tracking_2025 -> games_2025 (game_id) | 2025 | 11,160,903 | 0 | 0 | 0 | 334 | 0 | 57,058 |
| tracking_2025 -> players (nfl_id) | 2025 | 11,160,903 | 0 | 0 | 0 | 448 | 62 | 93,873 |
| tracking_2025 -> plays (game_id, play_id, nfl_id) | 2025 | 11,160,903 | 0 | 86,957 | 1,191 | 154,122 | 160,075 | 241 |
| tracking_2025 -> plays_at_play_grain (game_id, play_id) | 2025 | 11,160,903 | 0 | 1,441 | 14 | 42,530 | 72,424 | 1,413 |
| tracks -> games (game_id) | all | 22,654,290 | 0 | 0 | 0 | 1,001 | 1 | 57,058 |
| tracks -> players (nfl_id) | all | 22,654,290 | 0 | 0 | 0 | 497 | 13 | 278,149 |
| tracks -> plays (game_id, play_id, nfl_id) | all | 22,654,290 | 0 | 180,858 | 2,497 | 312,447 | 1,750 | 688 |
| tracks -> plays_at_play_grain (game_id, play_id) | all | 22,654,290 | 0 | 14,952 | 202 | 114,363 | 591 | 1,544 |

## Temporal eligibility

Use `games.season_type = REG` and `games.season >= draft_year`. The earliest timestamp across the game's tracking streams supplies the observed game date. It must fall on a strictly later calendar day than the same player's last observed Combine tracking timestamp. A game with no observed tracking date cannot enter the strict cohort. The latest Combine date is a conservative cutoff for players with multiple events. Only raw available timestamps were compared.

Tracking supplied dates for 1,001/1,002 game records. The first eight digits of game_id parse as a date for 1,002 games. Of pairs with both dates, 776 match, 225 have tracking one day later, and 0 have another difference. The ID date is a diagnostic. The timestamp timezone and kickoff time remain undocumented.

Games absent from both tracking and player-play: `2023100108` (2023 REG, week 4, WAS at PHI).

29,595 NFL tracking streams begin in a calendar year different from the file's season suffix. 0 streams begin outside the earliest game tracking date and its following day. 0 of 6,310 Combine attempt streams contain endpoint years inconsistent with draft_year.

| Status | Distinct player-games | Players | Games |
| --- | --- | --- | --- |
| eligible | 7,902 | 401 | 815 |
| non_regular | 2,559 | 492 | 186 |

| Draft year | Earliest Combine date | Latest Combine date | Earliest eligible NFL date | Latest eligible NFL date |
| --- | --- | --- | --- | --- |
| 2023 | 2023-03-02 | 2023-03-05 | 2023-09-08 | 2026-01-05 |
| 2024 | 2024-02-29 | 2024-03-03 | 2024-09-06 | 2026-01-05 |
| 2025 | 2025-02-27 | 2025-03-02 | 2025-09-05 | 2026-01-05 |

## Cohort and opportunity

| Position | Universe | Combine tracked | Any player-play | Any NFL tracking | Eligible REG player-play | Primary | Primary rate | Linked eligible plays | Drills with primary players | Drills with ≥20 primary players |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WR | 107 | 107 | 106 | 106 | 83 | 83 | 77.6% | 35,343 | 18 | 17 |
| DB | 122 | 122 | 118 | 118 | 96 | 96 | 78.7% | 66,887 | 12 | 11 |
| DL | 118 | 118 | 115 | 115 | 98 | 98 | 83.1% | 52,591 | 17 | 11 |
| OL | 121 | 121 | 120 | 120 | 91 | 91 | 75.2% | 86,543 | 11 | 11 |
| TE | 42 | 42 | 38 | 38 | 33 | 33 | 78.6% | 7,510 | 13 | 10 |

| Draft year | Universe | Primary | Primary rate | Recorded draft pick | Recorded draft pick in primary | Career games active = 0 | Median eligible games | Median eligible seasons |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2023 | 160 | 132 | 82.5% | 116 | 113 | 22 | 30.0 | 3.0 |
| 2024 | 177 | 144 | 81.4% | 141 | 130 | 24 | 20.0 | 2.0 |
| 2025 | 173 | 125 | 72.3% | 126 | 109 | 42 | 13.0 | 1.0 |

| Position | Draft year | Universe | Primary |
| --- | --- | --- | --- |
| WR | 2023 | 39 | 32 |
| WR | 2024 | 31 | 28 |
| WR | 2025 | 37 | 23 |
| DB | 2023 | 35 | 30 |
| DB | 2024 | 50 | 41 |
| DB | 2025 | 37 | 25 |
| DL | 2023 | 37 | 32 |
| DL | 2024 | 37 | 29 |
| DL | 2025 | 44 | 37 |
| OL | 2023 | 37 | 28 |
| OL | 2024 | 46 | 34 |
| OL | 2025 | 38 | 29 |
| TE | 2023 | 12 | 10 |
| TE | 2024 | 13 | 12 |
| TE | 2025 | 17 | 11 |

With a recorded draft pick, 352/383 players enter the primary cohort. With no recorded pick, 49/127 enter it. Missing pick status is described as recorded missingness.

13 audited players lack both NFL sources. Their nfl_id values are `56363`, `56648`, `57660`, `57743`, `58293`, `58326`, `58374`, `58407`, `58417`, `58455`, `58515`, `58737`, `59000`.

The audited player universe is the union of IDs supplied by the nine files after filtering Combine observations to PLAYER. 21 players have positive career games active but do not qualify for the primary cohort. Participation rates use that universe, which is already a selected competition sample. No supplied denominator represents all Combine attendees. Missing NFL play or tracking coverage can reflect no appearances, position-specific opportunity, or competition sampling. Observed games and plays count the supplied records, and career totals have an unverified cutoff, so they are retained only to characterize selection. Later draft classes have shorter potential follow-up.

## Position-by-drill coverage

Attempt grain is (nfl_id, draft_year, event_id, drill_type, drill_name, attempt) on PLAYER rows. Duration is the timestamp difference between first and last samples, with no extra sample interval added. The coverage grid spans 310 position-by-type-by-name combinations. Across 6,310 PLAYER attempts and 431,094 frames, the counts missing time, XY, and motion fields are 0, 0, and 0, respectively. Raw label variants are retained. The full Parquet grid includes empty cells, separate total and primary counts, attempt duration summaries, and counts of frames missing time, XY, or supplied motion fields. No-attempt cells have null duration and zero counts. The table below collapses drill types by exact drill name and reports unique primary-cohort players, so repeated attempts do not inflate sample size.

| Position | Four most-covered drills (primary unique players) |
| --- | --- |
| WR | `DAGGER_ROUTE_LEFT` (83), `GAUNTLET_DRILL` (83), `SLANT_ROUTE_LEFT` (83), `OVER_SHOULDER_ADJUST` (80) |
| DB | `BACK_PEDAL_AND_90_DEGREE_BREAK_TO_BALL` (96), `BACK_PEDAL_AND_TRANSITION_45_DEGREE_REACTION` (96), `BOX_DRILL` (96), `W_DRILL` (95) |
| DL | `PASS_RUSH_DRILL` (98), `FOUR_BAG_AGILITY_DRILL` (94), `FRONT_START_WAVE_DRILL_AND_LATERAL_REACTION` (94), `RUN_AND_CLUB_DRILL` (94) |
| OL | `FIVE_YARD_WAVE_DRILL_SLIDE_AND_SHUFFLE` (91), `OL_PULL_DRILL_FOLD_BLOCK_RIGHT` (90), `PASS_RUSH_DROP` (90), `SCREEN_DRILL` (89) |
| TE | `FLAT_ROUTE_LEFT` (33), `HOOK_ROUTE_RIGHT` (33), `GAUNTLET_DRILL` (32), `IN_ROUTE_LEFT` (32) |

| Drill | WR | DB | DL | OL | TE |
| --- | --- | --- | --- | --- | --- |
| `BACK_PEDAL_AND_90_DEGREE_BREAK_TO_BALL` | 0 | 96 | 0 | 0 | 0 |
| `BACK_PEDAL_AND_REACT` | 0 | 0 | 51 | 0 | 0 |
| `BACK_PEDAL_AND_TRANSITION_45_DEGREE_REACTION` | 0 | 96 | 0 | 0 | 0 |
| `BLOCK_EXPLOSION` | 0 | 0 | 0 | 0 | 30 |
| `BODY_CONTROL_DRILL` | 0 | 0 | 93 | 0 | 0 |
| `BOX_DRILL` | 0 | 96 | 0 | 0 | 0 |
| `CIRCUS_ROUTE_LEFT` | 23 | 0 | 0 | 0 | 0 |
| `COMEBACK_ROUTE_RIGHT` | 75 | 0 | 0 | 0 | 0 |
| `CORNER_ROUTE` | 0 | 0 | 0 | 0 | 22 |
| `CURL_ROUTE_RIGHT` | 79 | 0 | 0 | 0 | 0 |
| `DAGGER_ROUTE_LEFT` | 83 | 0 | 0 | 0 | 0 |
| `END_ZONE_FADE_RIGHT` | 0 | 0 | 0 | 0 | 21 |
| `FIVE_YARD_WAVE_DRILL_SLIDE_AND_SHUFFLE` | 0 | 0 | 0 | 91 | 0 |
| `FLAT_ROUTE_LEFT` | 0 | 0 | 0 | 0 | 33 |
| `FORTY_YARD_DASH` | 73 | 81 | 77 | 73 | 28 |
| `FOUR_BAG_AGILITY_DRILL` | 0 | 0 | 94 | 0 | 0 |
| `FOUR_BAG_SHUFFLE_DRILL` | 0 | 0 | 3 | 0 | 0 |
| `FRONT_START_WAVE_DRILL_AND_LATERAL_REACTION` | 0 | 0 | 94 | 0 | 0 |
| `GAUNTLET_DRILL` | 83 | 93 | 0 | 0 | 32 |
| `GO_ROUTE_RIGHT` | 74 | 0 | 0 | 0 | 0 |
| `HOOK_ROUTE_RIGHT` | 0 | 0 | 0 | 0 | 33 |
| `IN_ROUTE_LEFT` | 0 | 0 | 0 | 0 | 32 |
| `LINE` | 0 | 29 | 0 | 0 | 0 |
| `LINE_DRILL` | 0 | 65 | 0 | 0 | 0 |
| `OL_PULL_DRILL_DEEP_SHORT_PULL_LEFT` | 0 | 0 | 0 | 77 | 0 |
| `OL_PULL_DRILL_FOLD_BLOCK_RIGHT` | 0 | 0 | 0 | 90 | 0 |
| `OL_PULL_DRILL_LONG_PULL_RIGHT` | 0 | 0 | 0 | 73 | 0 |
| `OVER_SHOULDER_ADJUST` | 80 | 0 | 0 | 0 | 23 |
| `OVER_THE_SHOULDER_ADJUST` | 0 | 0 | 0 | 0 | 10 |
| `PASS_PRO-MIRROR_DRILL` | 0 | 0 | 0 | 63 | 0 |
| `PASS_PRO_MIRROR_DRILL` | 0 | 0 | 0 | 28 | 0 |
| `PASS_RUSH_DRILL` | 0 | 0 | 98 | 0 | 0 |
| `PASS_RUSH_DROP` | 0 | 0 | 0 | 90 | 0 |
| `POST_CORNER_ROUTE_LEFT` | 60 | 0 | 0 | 0 | 0 |
| `POST_CORNER_ROUTE_RIGHT` | 74 | 0 | 0 | 0 | 0 |
| `RED_ZONE_FADE_RIGHT` | 76 | 0 | 0 | 0 | 0 |
| `RUN_AND_CLUB_DRILL` | 0 | 0 | 94 | 0 | 0 |
| `RUN_THE_HOOP_DRILL` | 0 | 0 | 90 | 0 | 0 |
| `SCREEN_DRILL` | 0 | 0 | 0 | 89 | 0 |
| `SHORT_SHUTTLE` | 22 | 21 | 31 | 42 | 15 |
| `SHORT_ZONE_BREAKS` | 0 | 0 | 35 | 0 | 0 |
| `SHORT_ZONE_BREAK_FLAT_WHEEL` | 0 | 0 | 16 | 0 | 0 |
| `SHORT_ZONE_BREAK_FORWARD` | 0 | 0 | 16 | 0 | 0 |
| `SHORT_ZONE_BREAK_INSIDE` | 0 | 0 | 15 | 0 | 0 |
| `SHUFFLE_SPRINT_AND_COD_DRILL` | 0 | 0 | 3 | 0 | 0 |
| `SLANT_ROUTE_LEFT` | 83 | 0 | 0 | 0 | 0 |
| `SLOT_SAIL_ROUTE_RIGHT` | 76 | 0 | 0 | 0 | 0 |
| `SLOT_STRIKE_ROUTE_LEFT` | 78 | 0 | 0 | 0 | 0 |
| `SPEED_OUT_LEFT` | 28 | 0 | 0 | 0 | 0 |
| `SPEED_OUT_ROUTE_LEFT` | 55 | 0 | 0 | 0 | 0 |
| `TERYL_AUSTIN_DRILL_1` | 0 | 78 | 0 | 0 | 0 |
| `TERYL_AUSTIN_DRILL_2` | 0 | 89 | 0 | 0 | 0 |
| `THREE_CONE_DRILL` | 18 | 18 | 40 | 36 | 14 |
| `WAVE_DRILL` | 0 | 0 | 3 | 0 | 0 |
| `WHEEL_ROUTE_LEFT` | 0 | 0 | 0 | 0 | 32 |
| `W_DRILL` | 0 | 95 | 0 | 0 | 0 |

## NFL outcome observability

Evidence counts use strict-cohort regular-season player-plays with matching tracking and `play_nullified_by_penalty = N`. A route segment is counted when a supplied route label is present and the player's stream bounds span internally consistent play-level snap and pass-forward timestamps. This checks window availability. It does not establish exact route start or end, sample completeness, or a reference route.

| Position | Player-plays | Off. targets | Separation rows | Separation players | Route + window rows | Route + window players | Def. rows | Assignment rows | Assignment players | Own arrival labels on targets | Arrival labels on both teams |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WR | 35,343 | 6,513 | 30,956 | 83 | 30,954 | 83 | 0 | 0 | 0 | 5,003 | 3,659 |
| DB | 63,994 | 2 | 9 | 1 | 9 | 1 | 63,968 | 39,581 | 92 | 2 | 2 |
| DL | 50,407 | 0 | 0 | 0 | 0 | 0 | 50,406 | 29,052 | 98 | 0 | 0 |
| OL | 82,848 | 3 | 10 | 9 | 10 | 9 | 0 | 0 | 0 | 2 | 2 |
| TE | 7,510 | 1,325 | 6,563 | 33 | 6,565 | 33 | 0 | 0 | 0 | 1,096 | 866 |

- **Receiver separation.** The supplied `separation_at_pass_forward` exists on a subset. Its units, reference defender, timing convention, and coverage mechanism need the field specification. Tracking alone cannot establish nearest-defender separation over all defenders because the export contains selected players.
- **Route efficiency.** Supplied `route_ran` and time-bounded player tracks permit exploratory segment coverage checks. Route intent, required endpoint, and a ground-truth route efficiency label are absent.
- **Coverage.** `team_coverage_type`, `coverage_assignment`, and `coverage_assignment_at_snap` are supplied for a subset of defensive records. No verified receiver-to-defender responsibility map or independent success label was identified.
- **Contested catches.** `target` and `pass_result` provide target and play-result context, and some targets have pass-arrival tags. The NFL files provide no explicit ball trajectory, catch-point separation, defender contact label, or verified contested-catch annotation. Even a shared pass-arrival tag across both teams is evidence of tracking availability only. A directly observed contested-catch outcome is unsupported.

| Position | Target pass_result | Target rows |
| --- | --- | --- |
| DB | C | 2 |
| OL | C | 2 |
| OL | I | 1 |
| TE | C | 941 |
| TE | I | 359 |
| TE | IN | 25 |
| WR | C | 4,096 |
| WR | I | 2,232 |
| WR | IN | 185 |

## Research feasibility by position

- **WR:** 83 independent primary players, including 74 in the go route and 83 in the gauntlet. The supplied separation field spans 83 independent WRs, and labeled routes with an observable snap-to-pass window span 83. Start with WR for movement-to-NFL research because the drill and outcome coverage support a concrete position-specific question.
- **DB:** 96 independent primary players and 96 in the 45-degree backpedal transition. Coverage assignments span 92 DBs and support follow-up work once assignment semantics and a defensive outcome are established.
- **DL:** 98 independent primary players, with 90 in Run the Hoop. There is a substantial drill cohort for curved movement. NFL pass-rush opportunity and label definitions require separate review.
- **OL:** 91 independent primary players and 91 in the five-yard wave. Lateral movement has usable coverage. Comparable opponent and blocking context will be needed for evaluating NFL performance.
- **TE:** 33 independent primary players. The smaller sample and mixed receiving and blocking roles favor a secondary, role-stratified analysis where coverage permits.

## Reproduction and outputs

Run the [linkage notebook](../notebooks/02_player_linkage.ipynb) from the repository root or notebooks directory. DuckDB uses two threads and a 3 GB buffer-manager limit. Each game CSV is reduced to player-play streams before linkage. Polars handles the compact tables and writes Zstandard-compressed Parquet. No raw Combine-to-NFL frame join is used.

- `data/interim/player_cohort.parquet` has one row per audited player ID, including flags and counts for exclusion or inclusion.
- `data/interim/drill_coverage.parquet` has one row per position, drill type, and drill name.
- `data/interim/player_linkage_summary.parquet` stores exact counts in section, subject, stratum, metric, value format.
- [Cohort by position](../figures/player_cohort_by_position.png) and [drill coverage](../figures/combine_drill_coverage.png) visualize independent player counts.
