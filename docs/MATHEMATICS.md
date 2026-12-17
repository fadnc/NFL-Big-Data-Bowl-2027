# Mathematics of planar movement

The implementation estimates planar kinematics from sampled positions. Use U for one source coordinate unit and seconds for time. Physical distance units and the processing behind source-supplied speed and acceleration fields remain unverified. The observed positions and timestamps are supplied fields. Derived quantities and proxies below all remain unvalidated. [Signal audit](../reports/wr_signal_processing.md) · [Registry](../research/metric_registry.md)

## State and derivatives

Let **r**(t) = (x(t), y(t)) denote planar position. Displacement is Δ**r** = **r**(t₂) − **r**(t₁), in U. Velocity **v** = d**r**/dt has units U/s, and speed is s = ‖**v**‖. Acceleration **a** = d**v**/dt has units U/s². For moving samples, its tangential component is aₜ = ds/dt = (**v** · **a**)/s. A positive value indicates increasing speed.

Planar curvature is κ = |vₓaᵧ − vᵧaₓ| / s³ in U⁻¹. Normal acceleration magnitude is aₙ = s²κ = |vₓaᵧ − vᵧaₓ|/s in U/s². It describes how rapidly direction changes at the observed speed. Low-speed masking guards both division steps.

Jerk **j** = d**a**/dt has units U/s³. Higher derivatives amplify sampling and tracking noise. The pilot compares raw finite differences with cubic Savitzky–Golay local polynomial filters. Seven samples form the pilot default. The filter estimates the first derivative directly, then the metric code uses finite differences for higher derivatives. Comparisons mask boundaries and split missing or irregular intervals rather than interpolating across gaps. [Tracking implementation](../src/preprocessing/tracking.py)

## Windows and candidate metrics

A phase spans an inclusive window around an anchor. The default metric window is ±0.5 s. Let e and q denote median speeds in the first and last three samples. Let L = Σ‖**r**ᵢ₊₁ − **r**ᵢ‖, the sampled path length. The floor is half the segment's interior 90th-percentile speed for the Dagger analyses. [Feature implementation](../src/features/cut_windows.py) · [Phase audit](../reports/dagger_route_phases.md)

| Metric | Formula or proposed definition | Units and interpretation | Status and validation |
| --- | --- | --- | --- |
| M01 Peak acceleration | max(0, max aₜ) | U/s², largest gain in speed around the bend | Implemented. Check sample rate, filters, and window sensitivity. |
| M02 Peak deceleration | max(0, −min aₜ) | U/s², sharpest braking in the window | Implemented. Compare video-linked events and sampling sensitivity. |
| M03 Speed retention | q/e if e reaches the floor | Dimensionless. Above one means higher exit reference speed. | Implemented and explored. Recheck repeatability and forward validity. |
| M04 Reacceleration time | t₉₅ − t_min, first time after the post-anchor minimum with s ≥ 0.95e | s, time to regain approach speed | Implemented. Keep no qualifying dip, low entry, and right censoring distinct. |
| M05 Curvature-adjusted speed | median of s/(1 + κeΔt) over supported samples | U/s. eΔt is a length scale, with Δt = 0.1 s. | Implemented. The curvature penalty is a pilot choice. |
| M06 Integrated squared jerk | ∫ ‖**j**‖² dt, trapezoidal sum | U²/s⁵, accumulated changes in acceleration | Implemented. Check duration, smoothing and noise sensitivity. |
| M07 Directional efficiency | ‖**r**end − **r**start‖ / L for L > 0 | Dimensionless, directness relative to the sampled path | Implemented. Compare only like route phases and instructions. |
| M08 Cut Recovery Index | Proposed combination of q/e and recovery time | Units depend on fixed normalization | Proxy. Select weights, scales and reference outcomes before fitting. |
| M09 Centripetal acceleration | max aₙ on moving samples | U/s², peak normal acceleration of the planar path | Implemented. Verify coordinate scale and low-speed behavior. |
| M10 Momentum Alignment Index | Proposed cosine similarity of **p** and an intended direction **d** | Dimensionless for cosine alignment. For constant positive mass m, **p** = m**v** has the direction of **v**. | Proxy. Require an independent intended direction and verified mass for physical momentum magnitude. |
| M11 Post-Cut Movement Stability | Proposed composite of heading and speed variability after the bend | Dimensionless after specification of scales | Proxy. Define reference movement, normalization and repeatability criteria. |
| M12 Aerial Jump Capture | Proposed airborne detection from independent vertical or video evidence | Event label or duration if observable | Unsupported by current planar signals. Validate against ground truth. |
| M13 Acceleration Asymmetry | Proposed paired left-minus-right tangential acceleration summary | U/s² before normalization | Derived candidate pending comparable drills, matched windows, and verified directions. |

The models use no inverse dynamics. Acceleration of a planar tracking point is insufficient to infer ground reaction force, foot traction, limb loading, or airborne status.
