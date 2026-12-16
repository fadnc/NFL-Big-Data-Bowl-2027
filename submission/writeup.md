# Through the break

**A Combine tracking measure of speed retention through a Dagger route bend**

A receiver can post a fast 40-yard time and still give up speed during a route break. We used Combine tracking to measure how much speed wide receivers carried through the exit bend of Dagger Route Left. We then asked whether receivers with higher exit speed retention also had more separation at pass release in their first NFL regular season.

**The result was positive in development and near zero in the next draft class.** Among 31 receivers drafted in 2023–2024, exit speed retention had a Spearman correlation of **0.42** with first-season separation. Across 11 receivers in the frozen 2025 check, the correlation was **0.055**. The most defensible application today is to use the measurement to locate clips for film review.

On film, start with three questions. **Where did the receiver slow down? How much speed did they carry out? How quickly did they get it back?** The worked example in the final section shows all three on one clip.

## 1. Who entered the analysis

We linked Combine participation to later regular-season tracking at player and player-play grain. The linked sample included 83 wide receivers with 88 Dagger attempts. A player entered the final comparison with an assigned Dagger entry and exit and at least 20 eligible NFL separation observations. A player contributed one metric value and one NFL outcome, regardless of how many attempts or routes they had.

| Draft class | Linked WRs | Both Dagger phases at 15° | Both phases and ≥20 NFL observations |
| --- | ---: | ---: | ---: |
| 2023 | 32 | 19 | 16 |
| 2024 | 28 | 18 | 15 |
| 2025 | 23 | 13 | 11 |
| **Total** | **83** | **50** | **42** |

The NFL outcome is each player's mean supplied separation at pass release over eligible routes in their draft-year regular season. Plays needed offensive wide or slot alignment, a supplied route label, matching player tracking, a finite nonnegative separation value, and a game date after the player's Combine. Nullified plays were excluded. Targeted and untargeted routes could contribute. We use the supplied numerical scale because the field's units and reference-defender convention remain unverified.

## 2. Measure the exit bend consistently

Dagger often has two changes of direction. A detector that picks the strongest turn can switch between the entry to the middle leg and its exit. We processed contiguous 100 ms planar samples with a seven-sample cubic Savitzky–Golay filter. We then looked for opposite-direction heading changes over 0.4-second spans, separated by 1.3–3.5 seconds. The intervening segment needed at least three consecutive moving samples within 15° of its median heading. If similarly strong candidates placed a phase more than two samples apart, that phase remained ambiguous.

We compared 15° and 20° minimum turn angles against approximate visual frame marks from all 88 traces. Detector markers were hidden while making those marks. The 15° detector matched both visual marks within 0.4 seconds on **36 of 50 assigned attempts**. The 20° detector matched **19 of 25**. We selected 15° for the number of correctly localized pairs. A separate AI pass examined 25 shuffled difficult traces. Of 14 comparable exits, **12** of the 15° detector anchors and **14** of the first-pass visual anchors agreed with the second pass within 0.4 seconds. These are sample-specific timing checks on planar traces, with no human or video reference.

![Three example Dagger trajectories with visual and detected anchors](../figures/dagger_visual_annotation.png)

*Figure 1. Dots show visual marks. Crosses and plus signs show detector anchors. The incomplete example illustrates why the rule allows an exit to remain unassigned.*

We define exit speed retention in an inclusive **±0.5 s** window around the exit anchor. Divide the median speed of the last three samples by the median speed of the first three. Exclude windows whose first-three-sample median is below half the segment's interior 90th-percentile speed. Take the median across accepted attempts for each player. The ratio is dimensionless. A value of 0.90 means the end-of-window median was 90% of the start-of-window median.

## 3. Stress-test the NFL relationship

We selected exit retention from six initial development associations. In those same 31 players, removing any one receiver left the correlation between **0.37 and 0.49**. Shifting the window by 0.2 seconds earlier or later gave **0.28** and **0.40**, respectively. Replacing mean separation with the median gave **0.39**. Neither draft year's individual bootstrap interval excluded zero.

| Comparison | Players | Rank association | 95% player-bootstrap interval |
| --- | ---: | ---: | --- |
| Pooled 2023–2024 | 31 | 0.421 | 0.066 to 0.681 |
| 2023 alone | 16 | 0.344 | −0.195 to 0.756 |
| 2024 alone | 15 | 0.425 | −0.067 to 0.743 |
| Frozen 2025 check | 11 | 0.055 | −0.700 to 0.750 |

Partial rank correlations reduced the development estimate to **0.40** with a draft-class indicator and **0.39** with eligible route count added. Among the 29 players with both sprint splits recorded, adjustment for those splits, draft class and route count reduced the estimate from **0.43 to 0.30** on the same players. These were post hoc, descriptive sensitivity checks. Route opportunity occurs during the NFL season and was used only in the sensitivity analysis.

Selection also matters. Among the 50 development receivers with at least 20 eligible NFL observations, the 31 with a usable exit metric had a median of **199** separation observations. The 19 without a usable metric had **174**. Their median player mean separations were **3.080** and **3.119** in source units, respectively. This limits what the selected sample can tell us about other receivers. Coverage assignment, route mix, play design and quarterback timing remain possible explanations for between-player separation differences.

## 4. Does tracking add to sprint timing?

We compared ridge models with 40-yard and 10-yard timing, with and without exit retention. The same two draft-class splits and players were used for both models, and median imputation and scaling were fitted inside each training fold. On pooled cross-class predictions, adding retention lowered mean absolute error (MAE) from **0.459 to 0.396** source units. The training-mean benchmark had MAE **0.408**. In the forward comparison, training on 2023 and predicting 2024, retention reduced ridge MAE by **0.034**, with a 95% paired player-bootstrap interval of **−0.085 to 0.015**.

![Dagger anchor coverage and paired ridge error differences](../figures/submission_dagger_evidence.png)

*Figure 2. Negative MAE changes favor adding retention. Intervals resample paired prediction errors, conditional on the fitted models. The pooled comparison includes a reverse-time fold.*

The development findings show why retention is worth studying. They also reuse the players who informed feature selection. The 2025 result has a wide interval around a near-zero estimate, so the study offers limited evidence for ranking prospects on this metric.

## 5. What a receiver coach can see

Start the clip half a second before the marked exit bend. Watch the receiver approach, change direction, and take the first strides out. Read the path and speed trace together. The location trace can show *where* speed changed. Use film to check which steps or body movements occurred there.

| Feature | What it measures | What to look for on film |
| --- | --- | --- |
| **Speed carried out** | Typical exit speed as a percentage of typical approach speed. | Does the receiver come out ready to accelerate? Compare the same drill across repeat attempts. |
| **Speed dip** | The lowest speed in the window relative to approach speed. | Did the slowdown start before the bend, right at it, or during the first strides out? |
| **Sharpest braking** | The fastest brief drop in speed over the window. | Review the steps around that instant. A short brake and a gradual slowdown can produce a similar total dip. |
| **Return to speed** | Time from the post-bend low point until speed reaches 95% of approach speed. | Count the strides it takes to get moving again. If recovery falls outside the clip, extend the review rather than assigning a time. |
| **Path directness** | Straight-line displacement divided by the distance actually traveled. | Compare where the receiver ran with the intended route. A rounder path can be part of the drill, so judge the path against the assignment. |

![A real Dagger attempt with the exit bend, speed dip, and approach and exit samples marked](../figures/dagger_coach_features.png)

*Figure 3. This receiver dipped about 8% below approach speed, then finished the window at 109% of approach speed. The end-to-start ratio alone would hide the slowdown. The dashed line marks the bend center.*

Return to speed was observable in **8 of 50** assigned attempts. Another **38** had no qualifying post-bend dip and **4** dipped but had yet to recover when the window ended. Those are different clip outcomes. A single average recovery time would conceal them. Sharpest braking and path directness were exploratory context measures. Their exit-phase development correlations with separation were **−0.24** and **−0.23**, respectively.

**Example coaching cue.** If the clip shows a speed dip before the bend and a quick return after it, review the approach strides and compare another repetition. If the receiver is still below approach speed at the end of the clip, look at the next few strides before diagnosing the issue. Use repeat drills and video-linked phase labels before applying the measures to player evaluation.

Data source. Michael Lopez, Ally Blake, Tom Bliss, Addison Howard, and Paul Mooney. [NFL Big Data Bowl 2027](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027), Kaggle, 2026.
