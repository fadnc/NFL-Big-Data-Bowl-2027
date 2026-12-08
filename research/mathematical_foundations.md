# Mathematical foundations

For a verified position series **r**(t), velocity is d**r**/dt, acceleration is d**v**/dt, and jerk is d**a**/dt. Speed is the norm of velocity. Tangential acceleration is the time derivative of speed. For a planar path with nonzero speed, curvature is |vₓaᵧ − vᵧaₓ| / ‖**v**‖³ and normal acceleration magnitude is speed squared times curvature.

The project assumes nominal 10 Hz tracking. Verify timestamps and gaps before using a 0.1 s sample interval. Document coordinate units, the derivative and smoothing methods, edge handling, and thresholds for unstable ratios. Derivatives amplify tracking noise, particularly jerk. Any force or momentum interpretation requires documenting the assumptions and availability of mass.
