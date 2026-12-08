# Initial data audit

Day 1 of the NFL Big Data Bowl 2027 research roadmap, December 8, 2026.

## Inventory and duplicate records

Scanned 9 CSVs recursively under `data/`. They contain 23,434,208 rows across files and occupy 2,306,796,939 bytes (2.148 GiB). Other entries are zero-byte scaffold files (`data/external/.gitkeep`, `data/interim/.gitkeep`, `data/processed/.gitkeep`, `data/raw/.gitkeep`). The row total sums tables with different grains. Polars streaming independently reproduced all nine row counts and all headers.

| Dataset under data/ | Bytes | Rows | Columns | Exact duplicate groups | Excess duplicate rows |
| --- | --- | --- | --- | --- | --- |
| `combine_results.csv` | 39,964 | 510 | 18 | 0 | 0 |
| `combine_tracking.csv` | 83,788,174 | 463,189 | 14 | 0 | 0 |
| `game_tracking_2023.csv` | 335,463,637 | 3,665,443 | 12 | 0 | 0 |
| `game_tracking_2024.csv` | 717,952,893 | 7,827,944 | 12 | 0 | 0 |
| `game_tracking_2025.csv` | 1,022,575,093 | 11,160,903 | 12 | 0 | 0 |
| `games.csv` | 43,174 | 1,002 | 7 | 0 | 0 |
| `player_career_successes.csv` | 13,801 | 510 | 9 | 0 | 0 |
| `player_play.csv` | 146,879,042 | 314,197 | 64 | 0 | 0 |
| `players.csv` | 41,161 | 510 | 10 | 0 | 0 |

## Schema and missingness

| Dataset | Inferred DuckDB types | Fields with missing values | Nonmissing tokens failing inferred type |
| --- | --- | --- | --- |
| `combine_results.csv` | BIGINT (8), VARCHAR (1), DOUBLE (9) | 9 | 0 |
| `combine_tracking.csv` | BIGINT (3), VARCHAR (4), TIMESTAMP (1), DOUBLE (6) | 0 | 0 |
| `game_tracking_2023.csv` | BIGINT (3), TIMESTAMP (1), DOUBLE (7), VARCHAR (1) | 1 | 0 |
| `game_tracking_2024.csv` | BIGINT (3), TIMESTAMP (1), DOUBLE (7), VARCHAR (1) | 1 | 0 |
| `game_tracking_2025.csv` | BIGINT (3), TIMESTAMP (1), DOUBLE (7), VARCHAR (1) | 1 | 0 |
| `games.csv` | BIGINT (4), VARCHAR (3) | 0 | 0 |
| `player_career_successes.csv` | BIGINT (9) | 0 | 0 |
| `player_play.csv` | BIGINT (22), VARCHAR (15), TIME (1), DOUBLE (18), BOOLEAN (8) | 45 | 0 |
| `players.csv` | BIGINT (5), VARCHAR (4), DATE (1) | 3 | 194 |

The [data dictionary](../research/data_dictionary.md) lists every column in source order with its inferred type, missing count and cast failures. The [notebook](../notebooks/01_data_audit.ipynb) shows sample records. Missingness includes CSV empty fields, literal `NA`, and SQL NULL. The audit leaves all source values intact. Some missing fields may reflect applicability to a role or event, which requires documentation.

Game `event` labels are absent in roughly 93% of tracking rows. In Combine results, `three_cone` is missing in 330 of 510 rows, `short_shuttle` in 309, and `vertical` in 72. The one inferred column that failed a full-file type check was `players.birth_date`. All 510 tokens match the `XX-XX-XX` shape. Parsing as day-month-two-digit year succeeded for all 510, versus 214 as month-day-two-digit year. A generic `DATE` cast failed for 194. Day-first encoding is supported by the values. The century convention remains unverified, so keep the original strings.

## Candidate identifiers

- `nfl_id` is the player identifier candidate across player, Combine, career, play, and game tracking tables. `draft_year` is available for a future consistency check in the tables that include it.
- `game_id` is shared by game metadata, game tracking and player-play records. `game_key` is an alternate within-file identifier candidate. `game_id` + `play_id` is the candidate play identifier. Add `nfl_id` for player-play grain, then `time` for a tracking sample.
- In Combine tracking, `event_id`, `drill_type`, `drill_name` and `attempt` describe candidate event and drill scope. Add `entity_type`, `nfl_id` where available, and `time` for a candidate tracking sample. The table evaluates two candidate frames. Preserve raw identifiers until their scope is established.
- There is no explicit frame ID in the observed headers. Timestamp-based keys remain candidates. Only within-file completeness and multiplicity were checked.


| File | Candidate fields | Incomplete rows | Repeated complete groups | Excess complete rows |
| --- | --- | --- | --- | --- |
| `combine_results.csv` | `nfl_id` | 0 | 0 | 0 |
| `combine_results.csv` | `draft_year`, `nfl_id` | 0 | 0 | 0 |
| `combine_tracking.csv` | `event_id`, `entity_type`, `nfl_id`, `time` | 0 | 0 | 0 |
| `combine_tracking.csv` | `draft_year`, `event_id`, `drill_type`, `drill_name`, `attempt`, `entity_type`, `nfl_id`, `time` | 0 | 0 | 0 |
| `game_tracking_2023.csv` | `game_id`, `play_id`, `nfl_id`, `time` | 0 | 0 | 0 |
| `game_tracking_2024.csv` | `game_id`, `play_id`, `nfl_id`, `time` | 0 | 0 | 0 |
| `game_tracking_2025.csv` | `game_id`, `play_id`, `nfl_id`, `time` | 0 | 0 | 0 |
| `games.csv` | `game_id` | 0 | 0 | 0 |
| `games.csv` | `game_key` | 0 | 0 | 0 |
| `player_career_successes.csv` | `nfl_id` | 0 | 0 | 0 |
| `player_play.csv` | `game_id`, `play_id` | 0 | 85,109 | 199,243 |
| `player_play.csv` | `game_id`, `play_id`, `nfl_id` | 0 | 0 | 0 |
| `players.csv` | `nfl_id` | 0 | 0 | 0 |
| `players.csv` | `draft_year`, `nfl_id` | 0 | 0 | 0 |

## Positions, drills, seasons and events

Counts refer to rows in the listed file. A game event label can repeat across player rows. Season types are preserved as stored.

| Dataset | Field | Nonmissing labels and row counts | Missing rows |
| --- | --- | --- | --- |
| `combine_results.csv` | `draft_year` | `2023` (160), `2024` (177), `2025` (173) | 0 |
| `combine_results.csv` | `combine_position` | `DB` (122), `DL` (118), `OL` (121), `TE` (42), `WR` (107) | 0 |
| `combine_tracking.csv` | `draft_year` | `2023` (136,097), `2024` (147,815), `2025` (179,277) | 0 |
| `combine_tracking.csv` | `entity_type` | `BALL` (32,095), `PLAYER` (431,094) | 0 |
| `combine_tracking.csv` | `drill_type` | `FORTY_YARD_DASH` (41,500), `SHORT_SHUTTLE` (11,690), `SKILL_DRILLS_DB` (94,623), `SKILL_DRILLS_DL` (77,428), `SKILL_DRILLS_LB` (3,263), `SKILL_DRILLS_OL` (61,129), `SKILL_DRILLS_TE` (37,222), `SKILL_DRILLS_WR` (120,383), `THREE_CONE_DRILL` (15,951) | 0 |
| `combine_tracking.csv` | `attempt` | `1` (247,474), `10` (11,056), `11` (8,639), `12` (6,335), `13` (4,980), `14` (3,572), `15` (1,836), `16` (668), `17` (74), `2` (75,934), `3` (23,012), `4` (13,486), `5` (14,046), `6` (14,237), `7` (14,697), `8` (12,616), `9` (10,527) | 0 |
| `game_tracking_2023.csv` | `event` | `autoevent_passinterrupted` (4,237), `autoevent_playaction` (96), `ball_snap` (50,813), `dropped_pass` (807), `field_goal_attempt` (2), `first_contact` (28,345), `fumble` (496), `fumble_defense_recovered` (304), `fumble_offense_recovered` (316), `handoff` (14,053), `huddle_break_offense` (25), `huddle_start_offense` (15), `lateral` (151), `line_set` (1,610), `man_in_motion` (1,827), `out_of_bounds` (6,082), `pass_arrived` (23,967), `pass_forward` (31,422), `pass_outcome_caught` (18,845), `pass_outcome_incomplete` (10,862), `pass_outcome_interception` (754), `pass_outcome_touchdown` (646), `pass_shovel` (134), `pass_tipped` (561), `penalty_accepted` (6), `penalty_declined` (6), `penalty_flag` (52), `play_action` (8,274), `play_submit` (1,264), `qb_kneel` (493), `qb_sack` (2,104), `qb_slide` (419), `qb_sneak` (293), `qb_spike` (77), `qb_strip_sack` (249), `run` (2,899), `run_attempt` (41), `safety` (10), `shift` (397), `snap_direct` (108), `tackle` (29,011), `touchback` (39), `touchdown` (1,174), `two_point_conversion` (91) | 3,422,066 |
| `game_tracking_2024.csv` | `event` | `autoevent_passinterrupted` (9,302), `autoevent_playaction` (2,348), `ball_snap` (108,626), `dropped_pass` (1,718), `first_contact` (64,745), `fumble` (1,309), `fumble_defense_recovered` (727), `fumble_offense_recovered` (787), `handoff` (31,977), `huddle_break_offense` (22), `huddle_start_offense` (13), `kick_recovered` (4), `lateral` (494), `line_set` (2,942), `man_in_motion` (3,054), `out_of_bounds` (12,225), `pass_arrived` (48,877), `pass_forward` (64,826), `pass_outcome_caught` (39,397), `pass_outcome_incomplete` (22,030), `pass_outcome_interception` (1,369), `pass_outcome_touchdown` (1,451), `pass_shovel` (289), `pass_tipped` (1,106), `penalty_accepted` (13), `penalty_declined` (2), `penalty_flag` (92), `play_action` (17,841), `play_submit` (2,648), `punt_fake` (1), `punt_land` (1), `qb_kneel` (1,018), `qb_sack` (4,386), `qb_slide` (783), `qb_sneak` (743), `qb_spike` (180), `qb_strip_sack` (480), `run` (6,177), `run_attempt` (659), `safety` (21), `snap_direct` (122), `tackle` (64,072), `touchback` (110), `touchdown` (2,604), `two_point_conversion` (103), `two_point_play` (1) | 7,306,249 |
| `game_tracking_2025.csv` | `event` | `autoevent_passinterrupted` (11,209), `ball_snap` (154,839), `dropped_pass` (2,971), `first_contact` (91,278), `fumble` (1,540), `fumble_defense_recovered` (1,001), `fumble_offense_recovered` (956), `handoff` (46,564), `huddle_break_offense` (34), `huddle_start_offense` (11), `lateral` (701), `line_set` (4,207), `man_in_motion` (5,653), `out_of_bounds` (16,484), `pass_arrived` (68,478), `pass_forward` (91,231), `pass_outcome_caught` (54,929), `pass_outcome_incomplete` (31,977), `pass_outcome_interception` (2,141), `pass_outcome_touchdown` (2,178), `pass_shovel` (334), `pass_tipped` (1,984), `penalty_accepted` (20), `penalty_declined` (5), `penalty_flag` (225), `play_action` (25,740), `play_submit` (3,869), `qb_kneel` (1,591), `qb_sack` (6,039), `qb_slide` (1,158), `qb_sneak` (1,073), `qb_spike` (307), `qb_strip_sack` (682), `run` (7,513), `run_attempt` (580), `safety` (43), `shift` (26), `snap_direct` (450), `tackle` (91,186), `touchback` (232), `touchdown` (4,016), `two_point_conversion` (210) | 10,425,238 |
| `games.csv` | `season` | `2023` (334), `2024` (334), `2025` (334) | 0 |
| `games.csv` | `season_type` | `POST` (39), `PRE` (147), `REG` (816) | 0 |
| `player_play.csv` | `lined_up_position` | `BOX_SAFETY` (266), `C` (14,959), `CB` (35,017), `EDGE` (38,398), `EXTRA_OL` (1), `FB` (228), `G` (48,507), `HIGH_SAFETY` (25,608), `INTERIOR_LINE` (30,301), `MLB` (1,824), `OLB` (6,362), `RB` (320), `SLOT_CB` (14,537), `SLOT_WR` (18,755), `T` (42,851), `TE` (6,803), `WR` (28,077) | 1,383 |
| `players.csv` | `draft_year` | `2023` (160), `2024` (177), `2025` (173) | 0 |
| `players.csv` | `nfl_position` | `C` (20), `CB` (60), `DB` (5), `DE` (36), `DT` (47), `FB` (1), `FS` (25), `G` (51), `ILB` (2), `MLB` (1), `NT` (5), `OLB` (30), `RB` (1), `SS` (28), `T` (50), `TE` (42), `WR` (106) | 0 |

Combine tracking has 56 distinct nonmissing drill names. Counts below include all entity types.

| Observed drill name | Tracking rows |
| --- | --- |
| `BACK_PEDAL_AND_90_DEGREE_BREAK_TO_BALL` | 8,422 |
| `BACK_PEDAL_AND_REACT` | 6,505 |
| `BACK_PEDAL_AND_TRANSITION_45_DEGREE_REACTION` | 21,569 |
| `BLOCK_EXPLOSION` | 2,330 |
| `BODY_CONTROL_DRILL` | 6,611 |
| `BOX_DRILL` | 9,439 |
| `CIRCUS_ROUTE_LEFT` | 4,739 |
| `COMEBACK_ROUTE_RIGHT` | 9,266 |
| `CORNER_ROUTE` | 6,467 |
| `CURL_ROUTE_RIGHT` | 7,993 |
| `DAGGER_ROUTE_LEFT` | 9,917 |
| `END_ZONE_FADE_RIGHT` | 2,290 |
| `FIVE_YARD_WAVE_DRILL_SLIDE_AND_SHUFFLE` | 18,087 |
| `FLAT_ROUTE_LEFT` | 3,066 |
| `FORTY_YARD_DASH` | 41,500 |
| `FOUR_BAG_AGILITY_DRILL` | 11,709 |
| `FOUR_BAG_SHUFFLE_DRILL` | 365 |
| `FRONT_START_WAVE_DRILL_AND_LATERAL_REACTION` | 12,845 |
| `GAUNTLET_DRILL` | 38,228 |
| `GO_ROUTE_RIGHT` | 9,843 |
| `HOOK_ROUTE_RIGHT` | 3,986 |
| `IN_ROUTE_LEFT` | 3,842 |
| `LINE` | 3,552 |
| `LINE_DRILL` | 11,895 |
| `OL_PULL_DRILL_DEEP_SHORT_PULL_LEFT` | 4,412 |
| `OL_PULL_DRILL_FOLD_BLOCK_RIGHT` | 4,706 |
| `OL_PULL_DRILL_LONG_PULL_RIGHT` | 4,720 |
| `OVER_SHOULDER_ADJUST` | 12,149 |
| `OVER_THE_SHOULDER_ADJUST` | 762 |
| `PASS_PRO-MIRROR_DRILL` | 7,020 |
| `PASS_PRO_MIRROR_DRILL` | 3,401 |
| `PASS_RUSH_DRILL` | 10,285 |
| `PASS_RUSH_DROP` | 10,752 |
| `POST_CORNER_ROUTE_LEFT` | 4,289 |
| `POST_CORNER_ROUTE_RIGHT` | 10,517 |
| `RED_ZONE_FADE_RIGHT` | 6,256 |
| `RUN_AND_CLUB_DRILL` | 8,180 |
| `RUN_THE_HOOP_DRILL` | 9,120 |
| `SCREEN_DRILL` | 8,031 |
| `SHORT_SHUTTLE` | 11,690 |
| `SHORT_ZONE_BREAKS` | 9,044 |
| `SHORT_ZONE_BREAK_FLAT_WHEEL` | 2,374 |
| `SHORT_ZONE_BREAK_FORWARD` | 1,256 |
| `SHORT_ZONE_BREAK_INSIDE` | 1,534 |
| `SHUFFLE_SPRINT_AND_COD_DRILL` | 386 |
| `SLANT_ROUTE_LEFT` | 5,320 |
| `SLOT_SAIL_ROUTE_RIGHT` | 9,524 |
| `SLOT_STRIKE_ROUTE_LEFT` | 8,457 |
| `SPEED_OUT_LEFT` | 1,675 |
| `SPEED_OUT_ROUTE_LEFT` | 5,619 |
| `TERYL_AUSTIN_DRILL_1` | 7,765 |
| `TERYL_AUSTIN_DRILL_2` | 9,514 |
| `THREE_CONE_DRILL` | 15,951 |
| `WAVE_DRILL` | 477 |
| `WHEEL_ROUTE_LEFT` | 3,323 |
| `W_DRILL` | 10,214 |

## Cadence and coordinate coverage

Adjacent timestamps were sorted within candidate streams. Combine stream fields are `draft_year`, `event_id`, `drill_type`, `drill_name`, `attempt`, `entity_type`, and `nfl_id`. Game stream fields are `game_id`, `play_id`, and `nfl_id`. The 100 ms percentage uses all deltas, including tied timestamps, and excludes the first parsed timestamp of each stream. Sorting tests interval spacing and does not establish file order or explain long gaps.

| Dataset | Timestamp range | Unparsed | Streams | 0 ms | 0 < Δ < 100 ms | 100 ms | >100 ms | Max Δ (ms) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `combine_tracking.csv` | 2023-03-02 20:09:33.900000 to 2025-03-02 21:22:17.600000 | 0 | 6,861 | 0 | 0 | 456,328 (100.00%) | 0 | 100.0 |
| `game_tracking_2023.csv` | 2023-08-04 00:12:43.100000 to 2024-02-12 03:45:37.200000 | 0 | 50,911 | 0 | 0 | 3,614,529 (100.00%) | 3 | 200.0 |
| `game_tracking_2024.csv` | 2024-08-02 00:11:49.800000 to 2025-02-10 03:16:49.900000 | 0 | 108,720 | 0 | 0 | 7,719,221 (100.00%) | 3 | 800.0 |
| `game_tracking_2025.csv` | 2025-08-01 00:13:30.200000 to 2026-02-09 03:22:50.600000 | 0 | 155,313 | 0 | 0 | 11,005,588 (100.00%) | 2 | 200.0 |

Tracking exposes two planar coordinate columns. Ranges below use the source scale.

| Dataset | x range | y range |
| --- | --- | --- |
| `combine_tracking.csv` | 1.3 to 103.9 | -11.4598 to 66.2828 |
| `game_tracking_2023.csv` | -5.89 to 126.73 | -7.29 to 61.24 |
| `game_tracking_2024.csv` | -6.33 to 125.66 | -8.13 to 63.96 |
| `game_tracking_2025.csv` | -5.86 to 127.4 | -8.78 to 63.05 |

The supplied `a` range starts at zero for Combine and for 2023–2024 game tracking, while the 2025 game file includes negative values. The audit provides no basis for treating `a` as consistently signed tangential acceleration across files.

## Mass, orientation, vertical position and ball data

- **Player mass:** `combine_results.combine_weight` is present. Missing 0/510 rows. Observed range 154–374. Its unit and measurement protocol are unknown. This is a static Combine field.
- **Orientation:** Game tracking supplies `o` (inferred body orientation), with missing rows of 2023 0/3,665,443, 2024 0/7,827,944, 2025 0/11,160,903. Combine tracking supplies `dir`, but has no `o` field or explicit body orientation.
- **Vertical position:** No tracking file has a `z` coordinate. `combine_results.vertical` is a different, non-time-resolved result field, missing 72/510 rows.
- **Ball tracking:** Combine `entity_type` explicitly identifies the entity types shown below. All 54 nonmissing ball `nfl_id` tokens also appear on `PLAYER` rows in the same file. Keep `entity_type` in entity selections. Game tracking has no entity-type field or explicit ball identifier, and every game tracking row has an `nfl_id`. Game `event` annotations supply labels rather than ball coordinates.

| Combine entity type | Rows | Missing nfl_id | Distinct nonmissing nfl_id tokens |
| --- | --- | --- | --- |
| `BALL` | 32,095 | 0 | 54 |
| `PLAYER` | 431,094 | 0 | 510 |


## Provenance and evidence limits

**Verified from the files:** Dimensions, column names, parsed values, counts, observed ranges, and timestamp differences. The official NFL announcement describes selected 2023–2025 Combine cohorts in five position groups and says the Combine observations were captured using Zebra tracking chips. [NFL Football Operations, 2027 edition](https://operations.nfl.com/platforms-initiatives/innovation/big-data-bowl#2027_edition)

**Inferred:** Row grain, candidate key roles, and the customary interpretations of short tracking fields. The observed 100 ms interval is consistent with nominal 10 Hz. The timestamp window and season suffix describe different things.

**Unknown:** Physical units for `x`, `y`, `s`, `a`, `dis`, `dir`, `o`, `combine_weight`, and `vertical`, plus coordinate conventions, tracking field computation, timestamp timezone, clock synchronization, and event semantics. The public competition Data page did not expose a readable field-level reference during the audit, and no documentation was supplied in the local data directory. [Competition Data page](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/data)


## Candidate metric feasibility

All 12 candidates remain unvalidated. Feasibility here means that specified inputs appear in the audited data.

| Candidate | Day 1 feasibility | Evidence and prerequisites |
| --- | --- | --- |
| 1. Peak acceleration | Feasible from planar tracking | Use `s` and `time` for a tangential estimate once speed semantics and window rules are confirmed. `a` is supplied, with its definition and sign convention pending. |
| 2. Peak deceleration | Feasible from planar tracking | Use a signed speed change with `s` and `time` after confirming semantics. A supplied `a` value alone does not establish braking. |
| 3. Speed retention ratio | Feasible with segmentation | `s` and `time` cover the required observations. Entry and exit windows and a minimum entry speed are needed. |
| 4. Reacceleration time | Feasible with segmentation | `s` and `time` support timing between a speed minimum and a recovery threshold. Gaps and unreached thresholds need explicit treatment. |
| 5. Curvature-adjusted speed | Feasible, noise-sensitive | Planar `x`, `y`, `time` and supplied `s` are available. Penalty scale and low-speed handling depend on verified units and signal quality. |
| 6. Integrated squared jerk | Feasible as an exploratory planar measure | `x`, `y` and `time` support planar derivatives. Tracking cadence, gaps and noise materially constrain a third derivative. |
| 7. Directional efficiency | Feasible with segmentation | Planar `x` and `y` support net displacement and path length. Choose comparable intervals and handle zero movement. |
| 8. Cut Recovery Index | Conditional proxy | `x`, `y`, `s` and `time` support a candidate after cut boundaries and the recovery reference are established. |
| 9. Centripetal acceleration | Feasible as a planar estimate | `x`, `y` and `time` support a normal acceleration estimate after unit verification and stability checks. |
| 10. Momentum Alignment Index | Conditional proxy | Planar motion direction is available or derivable. Independent intended-direction labels and Combine body orientation were not found. Direction-only alignment can cancel mass mathematically; physical vector magnitude requires verified mass. |
| 11. Post-Cut Movement Stability Index | Conditional proxy | Post-cut heading and speed variability could be assessed with `x`, `y`, `dir`, `s` and `time` once cuts and windows are established. |
| 12. Aerial Jump Capture | Direct evaluation unsupported | There is no `z` or airborne ground truth. The static `vertical` result and Combine ball rows cannot identify airborne intervals. |

## Reproduction

Run the [audit notebook](../notebooks/01_data_audit.ipynb) from the repository root or notebook directory with the project environment. DuckDB scans one CSV at a time with two threads, a 2 GB buffer-manager limit, and temporary spill storage under `.dist/`. Only schemas, samples and aggregates enter Python. Exact duplicate groups compare all parsed field strings, retaining empty fields and literal `NA` as separate tokens. Excess rows sum each duplicate group's size minus one. The profiler uses sampled type inference and checks all nonmissing field tokens for castability.
