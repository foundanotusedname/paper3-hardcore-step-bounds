# Formal proofs

This Lean 4.19.0 project uses Mathlib4 v4.19.0 at the revision
pinned in the Lake manifest. It contains the declarations indexed
below and their transitive project source dependencies.

Run these commands from this directory with the toolchain selected
by the included elan configuration. Lake uses Git to fetch the pinned
dependencies. The cache command fetches prebuilt Mathlib objects.

~~~sh
lake exe cache get
lake build
lake env lean Pilot.lean
~~~

The last command prints the axiom dependencies of each manuscript
entry point. Across those declarations the dependencies are
propext, Quot.sound and Classical.choice.

The 79 imported project modules match the SHA-256
records from the audited build selection_densityend17_0_build. The index records the
base manuscript, source hashes, and kernel audit provenance.
[Proof index and provenance](proof-index.json)

## Construction

- Paper3.Construction.construction · [Construction.lean](Pilot/Paper3Full/Construction.lean#L113)
- Paper3.Construction.root_realization · [Construction.lean](Pilot/Paper3Full/Construction.lean#L126)
- Paper3.Construction.lower_bounds · [Construction.lean](Pilot/Paper3Full/Construction.lean#L144)

## Comparison of sufficient criteria

- Paper3.FPSProbability.fps_comparison · [FPSTheorem.lean](Pilot/Paper3Full/FPSTheorem.lean#L22)

## Optimal asymptotics in the independent blocking class

- Paper3.ModelCriterion.criterion · [ModelCriterion.lean](Pilot/Paper3Full/ModelCriterion.lean#L47)
- Paper3.ModelTheorem.model · [ModelTheorem.lean](Pilot/Paper3Full/ModelTheorem.lean#L73)

## Uniform obstruction on the line

- Paper3.PointProcessLine.uniform_obstruction · [PointProcessLine.lean](Pilot/Paper3Full/PointProcessLine.lean#L202)
- Paper3.PointProcessLine.finite_moments · [FiniteWindow.lean](Pilot/Paper3Full/FiniteWindow.lean#L10)
- Paper3.PointProcessLine.finite_certificate · [PointProcessLine.lean](Pilot/Paper3Full/PointProcessLine.lean#L228)
- Paper3.PointProcessLine.supremum · [PointProcessLine.lean](Pilot/Paper3Full/PointProcessLine.lean#L209)
- Paper3.PointProcessLine.normalized_supremum · [PointProcessLine.lean](Pilot/Paper3Full/PointProcessLine.lean#L238)
- Paper3.LineBridge.etaStar_one · [LineBridge.lean](Pilot/Paper3Full/LineBridge.lean#L277)
