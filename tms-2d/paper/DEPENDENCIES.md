# Proof of the endpoint theorem

The [paper](review/endpoint.pdf) now contains proofs of its
inputs. [P11](verification/P11.md) records the review of the
assembled argument. This is a verification draft for expert
reading. No supplementary result is assumed.

The target is [D70 Theorem 1.1](../review/D70.pdf#page=4)
restricted to $s=7/3$ with ordinary Cauchy data in physical
time. The lifespan, margin, continuity on a common interval,
local traces and comparison allowing possible contact all
remain part of the theorem. The map below gives the dependencies
of this proof, without any assertion of optimality.

## Mathematical order

Read [§1](tex/problem.tex) for the hypotheses and
[§2](tex/localization.tex) for the reduction. The tangent
plane cutoff in §2 is proved independently of the flow.
Use the following order to check the assertions used in that
reduction. Each record links to the corresponding proof.

| Proof | Inputs actually used | Conclusion and review |
| --- | --- | --- |
| [§3](tex/plane.tex) and [§4.1, §§4.3–4](tex/inputs.tex) | Exact graph near a fixed plane, temporary slope bounds | Chart, normal identity, full frame derivative and positive one-form energy. [P02](verification/P02.md), [P05](verification/P05.md) |
| [§7](tex/operator.tex) | Mixed phase derivatives, height and Fourier derivatives of the correction | Fixed-time operator bound with unrestricted spatial output. [P10a](verification/P10.md) |
| [§8](tex/optics.tex) | Graph equations and short interval bounds (6.1) | Smoothing, rays, mixed derivative and Hessian estimates. [P10b](verification/P10.md) |
| [§9](tex/waves.tex) | §§7–8, exact graph equation | Proposition 6.1, including the wave error in operator norm and angular strips of width at least a wavelength. [P10b–c](verification/P10.md) |
| [§6](tex/observation.tex) | Frame and energy, Proposition 6.1 | Proposition 4.2 with arbitrary input and nonzero curl. Single-time matching and output projection. [P07](verification/P07.md) |
| [§10](tex/codazzi.tex) | Frame and energy, solved row (3.6), pointwise part of (8.2) | Reconstruction and translation of frame components and sources under the temporary graph bounds. [P08](verification/P08.md) |
| [§§11.1–2](tex/propagation.tex) | §10, chord identities of §6, one-form energy (4.6) | Averaged equations (11.2) and energy propagation (5.2) from either face. [P08](verification/P08.md) |
| [§11.3](tex/propagation.tex) | (11.2), (4.3), spatial inverse and solved row | Integrated recovery (5.3), completing Proposition 5.1. [P09](verification/P09-review.md) |
| [§5](tex/closing.tex) | Proposition 5.1 | Summation on the graph partition and strict improvement, proving Proposition 4.1. [P06](verification/P06.md) |
| [§12](tex/jacobi.tex) | (3.8), §4.5, Propositions 4.1 and 4.2 | Forced ordinary energy estimate for arbitrary smooth tests. [P02](verification/P02.md) |
| [§13](tex/smooth.tex) | Symmetric system, frame, energy, Proposition 4.1 | Smooth construction, order-three estimate and continuation. [P05](verification/P05.md) |
| [§14](tex/flow.tex) | §§12–13 and Proposition 4.1 | Smooth differences, limit in the data topology, physical plane flow and restart. Proposition 1.2. [P03](verification/P03.md) |
| [§15](tex/traces.tex) | Physical equation and the comparison class alone | Traces through contact and the energy tangent. [P04](verification/P04.md) |
| [§16](tex/comparison.tex) | §§14–15, the independent cutoff of §2 | Physical speed and identification on shrinking balls, completing Proposition 1.3. [P04](verification/P04.md) |
| [§2](tex/localization.tex) | Propositions 1.2 and 1.3 | One exterior and finitely many interior solutions, common interval and continuity. Theorem 1.1. [P01](verification/P01.md) |

The estimates of §§6–11 are proved on a smooth exact graph.
None relies on the conclusion of Proposition 4.1. The profile
width used to establish Proposition 4.2 can be fixed first.
The width for §11 is chosen to absorb the errors in (11.6)
and after (11.9) before setting the graph thresholds. Only
then does §5 set the size of the initial slope.

## Scope and exclusions

The [supplements](supplements/README.md) separate sharpness,
additional observation estimates, uniform stability, other
trace orders and second-data questions. In D70 numbering
the proof omits §§10, 20, 34–37, 40, 42, 45, 49, 51 and
53–58. It uses a fixed averaging profile, a single initial
optical trace and ordinary time square norms. It omits
arbitrary-time trace inversion, Lorentz refinements, general
observation measures, the half-order parts of §§38–39 and
the lattice assembly in §52. The order-three estimate serves
the limiting argument. Persistence at all orders is a
separate assertion.

## Reading the verification record

P01–P07 and P10 retain their original numbering and record
the conditional status when each step was reviewed.
See [P11](verification/P11.md) for the change of section
numbers. The opening questions [P07a](verification/P07a.md),
[P08a](verification/P08a.md) and [P09](verification/P09.md)
are historical. [P12](verification/P12.md) identifies the
editions used for the introduction. These references give
context only. [P13](verification/P13.md) checks (6.4) and
its use for (4.3) from the reader-facing text alone.
