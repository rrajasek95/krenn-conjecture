# Complete Lean formalization of the Krenn–Gu equation-system conjecture

The full complex nonexistence statement is proved for every even `N ≥ 6`
and every `D ≥ 3`, using the exact upstream weighted matching definitions:

```lean
∀ N D : ℕ, N ≥ 6 → Even N → D ≥ 3 →
  ¬ ∃ W : MonochromaticQuantumGraph.WeightsN N D ℂ,
    MonochromaticQuantumGraph.EqSystemN N D W
```

The statement is in [`Challenge.lean`](Challenge.lean), which imports only
Mathlib and leaves the proof as `sorry`. [`Solution.lean`](Solution.lean)
proves the same declaration,
`MonochromaticQuantumGraph.eqSystem_no_solution_ge6_ge3`. There are no
remaining reflection, response, rotation, diagonalisation, cofactor, or
endpoint hypotheses.

The definitions are copied from the Formal Conjectures file
`FormalConjectures/Paper/MonochromaticQuantumGraph.lean` at commit
`f606af160664c5a10952e9a957b100a1cd45bbeb`.
[`KrennGu/Definitions.lean`](KrennGu/Definitions.lean) holds the same text for
the proof modules to import, and the whole proof is stated for these definitions.

The theorem
[`KrennConjecture.not_eqSystemN_three`](KrennGu/KrennConjecture.lean)
proves the ternary contradiction at every even order at least six. Restricting
a solution to three colours then supplies every `D ≥ 3`.

## Proof chain

| Step | Checked modules |
|---|---|
| Original matching sum equals coefficients of the divided quadratic in the physical-site algebra | [MatchingModel](KrennGu/MatchingModel.lean), [SiteAlgebra](KrennGu/SiteAlgebra.lean), [RootResponse](KrennGu/RootResponse.lean) |
| Actual finite Wick moments, shifted means, and replica covariance | [WickCovariance](KrennGu/WickCovariance.lean), [WickCoefficientBridge](KrennGu/WickCoefficientBridge.lean), [WickRootBridge](KrennGu/WickRootBridge.lean), [WickShiftedBridge](KrennGu/WickShiftedBridge.lean), [WickPairing](KrennGu/WickPairing.lean) |
| Physical determinant reflection and receiving-word identities | [ReflectionResponses](KrennGu/ReflectionResponses.lean), [ReflectionTensorBridge](KrennGu/ReflectionTensorBridge.lean), [WickPhysicalBridge](KrennGu/WickPhysicalBridge.lean), [PhysicalReflection](KrennGu/PhysicalReflection.lean) |
| Complete binary higher-response vanishing, including terminal degree | [OddResponseVanishing](KrennGu/OddResponseVanishing.lean), [OddRotation](KrennGu/OddRotation.lean), [WholeBinaryResponse](KrennGu/WholeBinaryResponse.lean) |
| Actual shifted binary pairings and full orthogonal covariance | [BinaryPairing](KrennGu/BinaryPairing.lean), [WickPairing](KrennGu/WickPairing.lean), [WickFinitePairing](KrennGu/WickFinitePairing.lean), [EndpointCovariance](KrennGu/EndpointCovariance.lean), [WickEvenResponse](KrennGu/WickEvenResponse.lean) |
| Literal retained tensor and finite omission source equation | [EvenResponse](KrennGu/EvenResponse.lean), [PhysicalEndpoint](KrennGu/PhysicalEndpoint.lean), [RetainedMeanWick](KrennGu/RetainedMeanWick.lean), [RetainedBinary](KrennGu/RetainedBinary.lean), [OmissionTensor](KrennGu/OmissionTensor.lean) |
| Pure even-response constancy and original-source diagonalisation | [OmissionConstancy](KrennGu/OmissionConstancy.lean), [OmissionTensor](KrennGu/OmissionTensor.lean), [OmissionCancellation](KrennGu/OmissionCancellation.lean), [CofactorResponse](KrennGu/CofactorResponse.lean), [KrennConjecture](KrennGu/KrennConjecture.lean) |
| Polynomial invariant ring and endpoint differential equations | [ReplicaCovariance](KrennGu/ReplicaCovariance.lean), [GramInvariants](KrennGu/GramInvariants.lean), [ReplicaKernel](KrennGu/ReplicaKernel.lean), [EndpointPDE](KrennGu/EndpointPDE.lean) |
| All endpoint inputs derived from the original source | [PhysicalEndpoint](KrennGu/PhysicalEndpoint.lean), [EndpointSource](KrennGu/EndpointSource.lean), [EndpointCovariance](KrennGu/EndpointCovariance.lean), [BinarySourceInterface](KrennGu/BinarySourceInterface.lean) |
| Unique colour support and the unconditional three-matching obstruction | [SupportMatching](KrennGu/SupportMatching.lean), [ForcedMatchingSum](KrennGu/ForcedMatchingSum.lean), [ThreeMatching](KrennGu/ThreeMatching.lean), [ThreeMatchingObstruction](KrennGu/ThreeMatchingObstruction.lean), [ChordObstruction](KrennGu/ChordObstruction.lean) |
| Final contradiction and the stated theorem | [KrennConjecture](KrennGu/KrennConjecture.lean), [Solution](Solution.lean) |

The response theorem concerns receiving words using at most two colours;
all departure-row parameters remain arbitrary. That scope suffices for every
omission and endpoint step. Polynomial cancellation takes place before
parameter evaluation, so zero parameter values are included. The proof uses
arbitrary complex aggregate endpoint-colour weights and assumes no positivity,
genericity, or inherited source condition on deleted graphs.

## Verification

No proof hole, custom axiom, or native-evaluation axiom occurs in the final
proof dependencies: `#print axioms` on the final theorem lists only `propext`,
`Classical.choice`, and `Quot.sound`. Every Lean file uses the module system,
and the build has no warnings other than the intended `sorry` in `Challenge.lean`.

## Reproduce

Install Lean through `elan`, then run from this directory:

```sh
lake exe cache get
lake build
```

The toolchain is Lean 4.35.0. The manifest pins Mathlib revision
`56a005855ea17e0b0958f73ec801ae140b0a1679` (tag `v4.35.0`).

## Upstream contribution and written proof

[PR #6627](https://github.com/google-deepmind/formal-conjectures/pull/6627)
records the result upstream. Formal Conjectures is a statement repository;
the complete checked proof is in this project.

The [cited research PDF](../../proofs/krenn-gu-all-orders-paper.pdf) explains
the mathematical argument.
