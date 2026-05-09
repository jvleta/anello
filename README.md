ANELLO

## Planned Features

### Nonlinear Material Algorithms
- Return-mapping plasticity (radial return for von Mises, with isotropic/kinematic hardening).
- Incremental-iterative nonlinear solver support (`Newton–Raphson`, `modified Newton`, `arc-length` for snap-through).
- Consistent tangent stiffness generation for faster convergence.
- Viscoelastic/creep models (e.g., Prony series, time-hardening).

### Geometric/Structural Nonlinearity
- Large-deflection beam theory (co-rotational or total Lagrangian).
- Post-buckling path-following.
- Imperfection sensitivity (initial crookedness, residual stress).

### Loads & Boundary Conditions
- Distributed and thermal loads.
- Combined loading (pressure + axial + bending).
- Prescribed displacement/rotation boundary conditions with mixed constraints.

### Solver Infrastructure
- Adaptive stepping and automatic load incrementation.
- Convergence diagnostics + line search.
- Sparse matrix assembly and solver backends.
- Verification suite with analytical benchmarks.
