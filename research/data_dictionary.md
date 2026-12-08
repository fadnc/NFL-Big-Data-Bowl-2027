# Data dictionary

Day 1 profile of the local CSVs. Field names, missing counts, and type-check failure counts are observed. DuckDB inferred the proposed types from a CSV sample, then checked nonmissing tokens across the entire file with `TRY_CAST`. A zero failure count confirms castability, while semantics and preferred storage types still require review. `BIGINT` identifiers are categorical keys. Missing counts include empty parsed fields, literal `NA`, and any SQL NULL. Some fields may be absent by design for particular roles, plays or drill types.

See the [audit report](../reports/initial_data_audit.md) for dimensions, duplicate counts, key checks, cadence, source documentation, and quantity availability. The [audit notebook](../notebooks/01_data_audit.ipynb) contains sample records and the scans.

## Observed and inferred meaning

- `x` and `y` are the available planar coordinates. Both are source observations. Sensor and processing details at the field level, spatial units, axis conventions, and origin remain unverified.
- `time` is parseable as a timestamp in the tracking inputs. Timestamp differences are measured in time units. Timezone and clock synchronization are unknown.
- `s`, `a`, `dis`, `dir`, and game-only `o` are source-provided fields. Inferred meanings are speed, acceleration, displacement, movement direction, and orientation, respectively. Computation conventions and units are unverified.
- Combine `vertical` is a result-level field with no timestamp. It likely denotes a jump-test result. `combine_weight` is the available mass-related field, with units and measurement protocol pending. Neither field supplies time-resolved measurements.
- Career outcome measurement windows, game season-type mappings, drill attempt scope, and event annotation timing and semantics need source definitions. Keep raw labels and distinguish the filename season suffix, `games.season`, Combine `draft_year`, and timestamp calendar year.
- Source spelling is preserved, including `visitor_team_win_probility_added`. Preserve the raw `birth_date` and `game_clock` representations until encoding and semantics are confirmed.

## Observed CSV fields

Tables preserve source column order. Missing percentages are computed over the dataset rows shown in each section.


### `combine_results.csv`

510 rows × 18 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `draft_year` | `BIGINT` | 0 (0.00%) | 0 |
| `nfl_id` | `BIGINT` | 0 (0.00%) | 0 |
| `combine_position` | `VARCHAR` | 0 (0.00%) | 0 |
| `combine_height` | `DOUBLE` | 0 (0.00%) | 0 |
| `combine_weight` | `BIGINT` | 0 (0.00%) | 0 |
| `hand_size` | `DOUBLE` | 0 (0.00%) | 0 |
| `arm_length` | `DOUBLE` | 0 (0.00%) | 0 |
| `wing_span` | `DOUBLE` | 0 (0.00%) | 0 |
| `ten_yd_split` | `DOUBLE` | 85 (16.67%) | 0 |
| `forty` | `DOUBLE` | 86 (16.86%) | 0 |
| `vertical` | `DOUBLE` | 72 (14.12%) | 0 |
| `broad_jump` | `BIGINT` | 87 (17.06%) | 0 |
| `three_cone` | `DOUBLE` | 330 (64.71%) | 0 |
| `short_shuttle` | `DOUBLE` | 309 (60.59%) | 0 |
| `bench_reps` | `BIGINT` | 318 (62.35%) | 0 |
| `ngs_athleticism_score` | `BIGINT` | 0 (0.00%) | 0 |
| `ngs_college_production_score` | `BIGINT` | 1 (0.20%) | 0 |
| `ngs_final_score` | `BIGINT` | 1 (0.20%) | 0 |

### `combine_tracking.csv`

463,189 rows × 14 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `draft_year` | `BIGINT` | 0 (0.00%) | 0 |
| `event_id` | `VARCHAR` | 0 (0.00%) | 0 |
| `nfl_id` | `BIGINT` | 0 (0.00%) | 0 |
| `entity_type` | `VARCHAR` | 0 (0.00%) | 0 |
| `time` | `TIMESTAMP` | 0 (0.00%) | 0 |
| `drill_type` | `VARCHAR` | 0 (0.00%) | 0 |
| `drill_name` | `VARCHAR` | 0 (0.00%) | 0 |
| `attempt` | `BIGINT` | 0 (0.00%) | 0 |
| `x` | `DOUBLE` | 0 (0.00%) | 0 |
| `y` | `DOUBLE` | 0 (0.00%) | 0 |
| `s` | `DOUBLE` | 0 (0.00%) | 0 |
| `a` | `DOUBLE` | 0 (0.00%) | 0 |
| `dis` | `DOUBLE` | 0 (0.00%) | 0 |
| `dir` | `DOUBLE` | 0 (0.00%) | 0 |

### `game_tracking_2023.csv`

3,665,443 rows × 12 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `game_id` | `BIGINT` | 0 (0.00%) | 0 |
| `play_id` | `BIGINT` | 0 (0.00%) | 0 |
| `nfl_id` | `BIGINT` | 0 (0.00%) | 0 |
| `time` | `TIMESTAMP` | 0 (0.00%) | 0 |
| `x` | `DOUBLE` | 0 (0.00%) | 0 |
| `y` | `DOUBLE` | 0 (0.00%) | 0 |
| `s` | `DOUBLE` | 0 (0.00%) | 0 |
| `a` | `DOUBLE` | 0 (0.00%) | 0 |
| `dis` | `DOUBLE` | 0 (0.00%) | 0 |
| `o` | `DOUBLE` | 0 (0.00%) | 0 |
| `dir` | `DOUBLE` | 0 (0.00%) | 0 |
| `event` | `VARCHAR` | 3,422,066 (93.36%) | 0 |

### `game_tracking_2024.csv`

7,827,944 rows × 12 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `game_id` | `BIGINT` | 0 (0.00%) | 0 |
| `play_id` | `BIGINT` | 0 (0.00%) | 0 |
| `nfl_id` | `BIGINT` | 0 (0.00%) | 0 |
| `time` | `TIMESTAMP` | 0 (0.00%) | 0 |
| `x` | `DOUBLE` | 0 (0.00%) | 0 |
| `y` | `DOUBLE` | 0 (0.00%) | 0 |
| `s` | `DOUBLE` | 0 (0.00%) | 0 |
| `a` | `DOUBLE` | 0 (0.00%) | 0 |
| `dis` | `DOUBLE` | 0 (0.00%) | 0 |
| `o` | `DOUBLE` | 0 (0.00%) | 0 |
| `dir` | `DOUBLE` | 0 (0.00%) | 0 |
| `event` | `VARCHAR` | 7,306,249 (93.34%) | 0 |

### `game_tracking_2025.csv`

11,160,903 rows × 12 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `game_id` | `BIGINT` | 0 (0.00%) | 0 |
| `play_id` | `BIGINT` | 0 (0.00%) | 0 |
| `nfl_id` | `BIGINT` | 0 (0.00%) | 0 |
| `time` | `TIMESTAMP` | 0 (0.00%) | 0 |
| `x` | `DOUBLE` | 0 (0.00%) | 0 |
| `y` | `DOUBLE` | 0 (0.00%) | 0 |
| `s` | `DOUBLE` | 0 (0.00%) | 0 |
| `a` | `DOUBLE` | 0 (0.00%) | 0 |
| `dis` | `DOUBLE` | 0 (0.00%) | 0 |
| `o` | `DOUBLE` | 0 (0.00%) | 0 |
| `dir` | `DOUBLE` | 0 (0.00%) | 0 |
| `event` | `VARCHAR` | 10,425,238 (93.41%) | 0 |

### `games.csv`

1,002 rows × 7 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `game_id` | `BIGINT` | 0 (0.00%) | 0 |
| `game_key` | `BIGINT` | 0 (0.00%) | 0 |
| `season` | `BIGINT` | 0 (0.00%) | 0 |
| `season_type` | `VARCHAR` | 0 (0.00%) | 0 |
| `week` | `BIGINT` | 0 (0.00%) | 0 |
| `home_team_abbr` | `VARCHAR` | 0 (0.00%) | 0 |
| `visitor_team_abbr` | `VARCHAR` | 0 (0.00%) | 0 |

### `player_career_successes.csv`

510 rows × 9 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `nfl_id` | `BIGINT` | 0 (0.00%) | 0 |
| `career_offensive_snaps` | `BIGINT` | 0 (0.00%) | 0 |
| `career_defensive_snaps` | `BIGINT` | 0 (0.00%) | 0 |
| `career_special_teams_snaps` | `BIGINT` | 0 (0.00%) | 0 |
| `career_games_active` | `BIGINT` | 0 (0.00%) | 0 |
| `career_games_started` | `BIGINT` | 0 (0.00%) | 0 |
| `ap_all_pro_1st_team` | `BIGINT` | 0 (0.00%) | 0 |
| `ap_all_pro_2nd_team` | `BIGINT` | 0 (0.00%) | 0 |
| `pro_bowl_original_ballot` | `BIGINT` | 0 (0.00%) | 0 |

### `player_play.csv`

314,197 rows × 64 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `game_id` | `BIGINT` | 0 (0.00%) | 0 |
| `play_id` | `BIGINT` | 0 (0.00%) | 0 |
| `team_abbr` | `VARCHAR` | 0 (0.00%) | 0 |
| `nfl_id` | `BIGINT` | 0 (0.00%) | 0 |
| `lined_up_position` | `VARCHAR` | 1,383 (0.44%) | 0 |
| `play_description` | `VARCHAR` | 0 (0.00%) | 0 |
| `quarter` | `BIGINT` | 0 (0.00%) | 0 |
| `down` | `BIGINT` | 0 (0.00%) | 0 |
| `yards_to_go` | `BIGINT` | 0 (0.00%) | 0 |
| `possession_team` | `VARCHAR` | 0 (0.00%) | 0 |
| `yardline_side` | `VARCHAR` | 4,102 (1.31%) | 0 |
| `yardline_number` | `BIGINT` | 0 (0.00%) | 0 |
| `game_clock` | `TIME` | 0 (0.00%) | 0 |
| `pre_snap_home_score` | `BIGINT` | 0 (0.00%) | 0 |
| `pre_snap_visitor_score` | `BIGINT` | 0 (0.00%) | 0 |
| `play_direction` | `VARCHAR` | 50 (0.02%) | 0 |
| `pre_snap_home_team_win_probability` | `DOUBLE` | 3 (0.00%) | 0 |
| `pre_snap_visitor_team_win_probability` | `DOUBLE` | 3 (0.00%) | 0 |
| `home_team_win_probability_added` | `DOUBLE` | 6 (0.00%) | 0 |
| `visitor_team_win_probility_added` | `DOUBLE` | 6 (0.00%) | 0 |
| `expected_points_added` | `DOUBLE` | 0 (0.00%) | 0 |
| `expected_points` | `DOUBLE` | 0 (0.00%) | 0 |
| `offense_formation` | `VARCHAR` | 5,335 (1.70%) | 0 |
| `receiver_alignment` | `VARCHAR` | 4,597 (1.46%) | 0 |
| `pass_result` | `VARCHAR` | 103,636 (32.98%) | 0 |
| `pass_length` | `BIGINT` | 129,458 (41.20%) | 0 |
| `play_nullified_by_penalty` | `VARCHAR` | 0 (0.00%) | 0 |
| `penalty_yards` | `BIGINT` | 293,447 (93.40%) | 0 |
| `pre_penalty_yards_gained` | `BIGINT` | 0 (0.00%) | 0 |
| `yards_gained` | `BIGINT` | 0 (0.00%) | 0 |
| `team_coverage_man_zone` | `VARCHAR` | 38,919 (12.39%) | 0 |
| `team_coverage_type` | `VARCHAR` | 38,919 (12.39%) | 0 |
| `in_motion_at_ball_snap` | `BOOLEAN` | 158,231 (50.36%) | 0 |
| `target` | `BOOLEAN` | 0 (0.00%) | 0 |
| `rec_yards` | `BIGINT` | 307,937 (98.01%) | 0 |
| `rush_yards` | `BIGINT` | 314,175 (99.99%) | 0 |
| `yards_after_catch` | `BIGINT` | 307,937 (98.01%) | 0 |
| `fumble` | `BIGINT` | 314,124 (99.98%) | 0 |
| `fumble_lost` | `BIGINT` | 314,124 (99.98%) | 0 |
| `route_ran` | `VARCHAR` | 260,889 (83.03%) | 0 |
| `separation_at_pass_forward` | `DOUBLE` | 267,460 (85.12%) | 0 |
| `cushion` | `DOUBLE` | 210,445 (66.98%) | 0 |
| `expected_yards_after_catch` | `DOUBLE` | 305,221 (97.14%) | 0 |
| `dropback_duration` | `DOUBLE` | 253,394 (80.65%) | 0 |
| `extended_sack_allowed` | `DOUBLE` | 253,394 (80.65%) | 0 |
| `pass_rushers_encountered` | `BIGINT` | 253,394 (80.65%) | 0 |
| `peak_pressure_probability_allowed` | `DOUBLE` | 256,169 (81.53%) | 0 |
| `pressure_allowed` | `BOOLEAN` | 253,394 (80.65%) | 0 |
| `sack_allowed` | `DOUBLE` | 253,394 (80.65%) | 0 |
| `time_to_pressure_allowed` | `DOUBLE` | 309,227 (98.42%) | 0 |
| `quick_pressure` | `BOOLEAN` | 310,434 (98.80%) | 0 |
| `unblocked_pressure` | `BOOLEAN` | 227,359 (72.36%) | 0 |
| `blitzing` | `BOOLEAN` | 113,470 (36.11%) | 0 |
| `player_get_off` | `DOUBLE` | 270,195 (86.00%) | 0 |
| `sack` | `DOUBLE` | 227,362 (72.36%) | 0 |
| `tackle` | `BIGINT` | 302,301 (96.21%) | 0 |
| `assist` | `BIGINT` | 302,301 (96.21%) | 0 |
| `caused_forced_fumble` | `BIGINT` | 302,301 (96.21%) | 0 |
| `recovered_fumble` | `BOOLEAN` | 311,983 (99.30%) | 0 |
| `tackle_for_loss` | `BOOLEAN` | 302,301 (96.21%) | 0 |
| `time_to_pressure` | `DOUBLE` | 310,393 (98.79%) | 0 |
| `time_to_qb_hurry` | `DOUBLE` | 310,318 (98.77%) | 0 |
| `coverage_assignment` | `VARCHAR` | 241,545 (76.88%) | 0 |
| `coverage_assignment_at_snap` | `VARCHAR` | 242,072 (77.04%) | 0 |

### `players.csv`

510 rows × 10 columns.

| Field | Inferred type | Missing rows | Nonmissing cast failures |
| --- | --- | --- | --- |
| `nfl_id` | `BIGINT` | 0 (0.00%) | 0 |
| `display_name` | `VARCHAR` | 0 (0.00%) | 0 |
| `draft_year` | `BIGINT` | 0 (0.00%) | 0 |
| `nfl_position` | `VARCHAR` | 0 (0.00%) | 0 |
| `birth_date` | `DATE` | 0 (0.00%) | 194 |
| `college_name` | `VARCHAR` | 0 (0.00%) | 0 |
| `college_conference` | `VARCHAR` | 0 (0.00%) | 0 |
| `draft_round` | `BIGINT` | 127 (24.90%) | 0 |
| `draft_pick_within_round` | `BIGINT` | 127 (24.90%) | 0 |
| `draft_overall_pick` | `BIGINT` | 127 (24.90%) | 0 |

## Day 2 relationships and cohort artifacts

The [player linkage report](../reports/player_linkage_report.md) documents all forward and reverse coverage checks. These relationships are observed in the local release.

| Relation | Validated grain and linkage |
| --- | --- |
| Player metadata, Combine results, career summaries | `nfl_id` is unique in each and all 510 IDs match. `draft_year` agrees where available for the Combine and player records. Career summary time windows remain unverified. |
| Combine player tracking | Filter to `entity_type = 'PLAYER'` before linking on `(nfl_id, draft_year)`. All 510 players match Combine results and metadata. The parent grain for observation counts is the player. Attempt grain is `(nfl_id, draft_year, event_id, drill_type, drill_name, attempt)`. |
| Combine ball tracking | `entity_type = 'BALL'` selects 32,095 observations. All 54 ball `nfl_id` tokens overlap player IDs. Treat these as raw entity tokens and keep them out of player linkage. |
| Games | `game_id` is unique. All observed play and tracking game IDs match. Game `2023100108` appears in metadata without supplied player-play or tracking rows. |
| Player-play | `(game_id, play_id, nfl_id)` is unique. Of 314,197 rows, 312,447 match a tracking stream and 1,750 do not. |
| NFL tracking | `(game_id, play_id, nfl_id, time)` is unique. The three annual files have disjoint game IDs, and their game metadata seasons agree with the file labels. Of 314,944 player-play streams, 2,497 lack a matching player-play row. Aggregate to stream or player grain before any cross-source linkage. |

The primary cohort flag requires player metadata, Combine results, observed Combine player participation and at least one game tracking stream linked to an NFL player-play in an eligible game. Eligible games have `games.season_type = 'REG'`, `games.season >= draft_year`, and an observed game date strictly after the player's last observed Combine day. The observed game date is the calendar date of the earliest supplied tracking timestamp for the game. `game_id` date prefixes are a diagnostic. Timezone, kickoff time and official event dates remain unverified.

| Generated artifact | Grain and field meanings |
| --- | --- |
| `data/interim/player_cohort.parquet` | One row per audited `nfl_id` (510). Source presence flags and `all_*` counts describe release coverage. `eligible_player_plays`, `eligible_games` and `eligible_seasons` summarize player-play coverage after chronology filters. `eligible_tracked_plays` counts player-plays with a matched stream. `eligible_nfl_tracking_streams` also includes track-only streams. `in_primary_cohort` is true for 401 players. First and last eligible dates are observed date bounds. |
| `data/interim/drill_coverage.parquet` | One row per `(combine_position, drill_type, drill_name)` (310 combinations). `primary_*` fields apply to the strict cohort. The other counts include all matching Combine PLAYER observations. Duration is the first-to-last timestamp span in seconds, summarized over attempts. Cells with no attempts have zero counts and null duration. Missingness fields count frames with missing time, either coordinate, or any of the supplied motion fields. |
| `data/interim/player_linkage_summary.parquet` | One row per `(section, subject, stratum, metric)`. The `value` column contains an integer count. For tracking foreign-key relationships, child rows are weighted by frames while keys and unused parents are counted at the stated relationship grain. |

`separation_at_pass_forward`, `route_ran`, `team_coverage_type`, and the two coverage assignment fields are supplied annotations. Their availability was audited on eligible linked plays. Defender association, route endpoints, coverage success and a contested-catch label remain unverified. See the [outcome observability section](../reports/player_linkage_report.md#nfl-outcome-observability).
