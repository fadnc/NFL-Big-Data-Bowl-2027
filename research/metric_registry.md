# Candidate metric registry

**All 13 entries are unvalidated research candidates.** Definitions are provisional and depend on the data audit.

- **Directly measured** quantities are observations whose collection method is confirmed by source documentation. Confirm whether reported positions or times qualify before treating them as direct measurements.
- **Derived** quantities are calculated from audited observations. A signal supplied by the competition may itself be derived.
- **Proxy** measurements are computed indicators of a construct or event that is not directly observed. Mathematical computability does not establish validity.

| # | Metric | Measurement class | Working definition | Status |
| --- | --- | --- | --- | --- |
| 1 | Peak acceleration | Derived | Maximum positive tangential acceleration in a defined window. | Unvalidated |
| 2 | Peak deceleration | Derived | Magnitude of the most negative tangential acceleration in a defined window. | Unvalidated |
| 3 | Speed retention ratio | Derived | Speed at a defined exit reference divided by speed at the entry reference. Treat a near-zero denominator as undefined. | Unvalidated |
| 4 | Reacceleration time | Derived | Elapsed time from a local speed minimum to a prespecified recovery threshold. Record unreached thresholds separately. | Unvalidated |
| 5 | Curvature-adjusted speed | Derived | Speed transformed with a curvature penalty. Specify the scaling, functional form, and low-speed mask before testing. | Unvalidated |
| 6 | Integrated squared jerk | Derived | Time integral of squared jerk magnitude over a defined movement window. | Unvalidated |
| 7 | Directional efficiency | Derived | Net displacement magnitude divided by path length over a defined segment. Treat zero path length as undefined. | Unvalidated |
| 8 | Cut Recovery Index | Proxy | Candidate composite of post-cut speed recovery and recovery time. Define scaling and weights before testing. | Unvalidated |
| 9 | Centripetal acceleration | Derived | Normal acceleration magnitude computed as speed squared times curvature on a supported path segment. | Unvalidated |
| 10 | Momentum Alignment Index | Proxy | Candidate alignment of the estimated horizontal motion direction with an independently defined intended direction. Specify the reference before testing. | Unvalidated |
| 11 | Post-Cut Movement Stability Index | Proxy | Candidate summary of heading and speed variability over a defined post-cut window. Specify normalization and component weights before testing. | Unvalidated |
| 12 | Aerial Jump Capture | Proxy | Candidate detection of an airborne interval. Establish which audited signals could support detection and which reference could validate it. Leave unavailable if the necessary evidence is absent. | Unvalidated |
| 13 | Acceleration Asymmetry | Derived | Candidate within-player difference in tangential acceleration between comparable left- and right-directed drill segments. Requires verified direction conventions, comparable protocols and paired observations. Symmetry of limb loading cannot be inferred from player tracking alone. | Unvalidated |

Before evaluating each candidate, document the source signals, units, segmentation, thresholds, missing-data behavior, reliability checks, and validation design.
