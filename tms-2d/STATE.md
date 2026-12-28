# Two-dimensional timelike graphs · 25 December 2026

## Active project · Verification and consolidation

On every instruction to continue, advance the separate
[endpoint paper](paper/README.md) until it is complete.
**Extensions are paused, including D71.** D70 is the last
research snapshot. The [former state](STATE-D70.md) is an
archive. Its next-step instructions are inactive.

The goal is a self-contained, publication-quality proof of local
well-posedness in physical harmonic graph coordinates on
$\mathbb R^{1+2}$ at $H^{7/3}\times H^{4/3}$. Preserve the
lifespan $R=c(A,q_*)(1+M)^{-3}$, the timelike margin,
top continuity on a common interval and the uniqueness class
of [Theorem 1.1](review/D70.pdf#page=4).
The internal estimate-by-estimate review is complete. The
result remains a proposed theorem pending expert review.

## How to proceed

- Read [the dependency map](paper/DEPENDENCIES.md) and the
  [review handoff](paper/verification/P13.md). Start from its precise inputs.
  Use fresh independent derivation and adversarial referee
  agents for every essential estimate. Check the written proof
  afresh before marking the implication reviewed. Record errors,
  repairs, residual hypotheses and exact source locations.
- Write the core argument in [paper/tex](paper/tex/endpoint.tex)
  using the KRS conventions in [the notation](notes/notation.md).
  Keep motivations and proof dependencies explicit. The final
  paper must stand on its own. Keep nonessential material in the
  [supplementary notes](paper/supplements/README.md).
- Preserve the [research manuscript](review/D70.pdf), its
  [expanded source](review/D70.tex), [reader](review/D70.html),
  all files in tex/, work/, notes/ and review/, and the other
  projects. Work under paper/ and update only this project
  state for the handoff. Use [the research index](README.md)
  and [D24 audit](work/D24-audit.md) as finding aids only.
- Run the new paper checks and both project checks. Distinguish
  editorial and arithmetic checks from mathematical review.

## Current draft · 25 December 2026

The [endpoint paper](paper/review/endpoint.pdf) now gives a
proof of Theorem 1.1 in sixteen sections. The [source](paper/tex/endpoint.tex)
and [portable review package](paper/review/endpoint-review.zip)
are separate from D70. No proposition is marked required
or left with an unproved analytical input. This status records
the state of the proof and its internal checks.

- [P08](paper/verification/P08.md) proves (5.2) and (11.2).
  Subtracting the kernel mass times the value at the
  observation point puts a difference of frame components
  in both the average and its commutator.
  In (11.6) the energy error has coefficient
  $C\eta^{1/3}+C_\eta(\varepsilon+X_J)$, where
  $X_J\le2(\mathcal I(J)+|J|\varepsilon^2)$.
- [P09](paper/verification/P09-review.md) proves the integrated
  bound (5.3) on each interval of graph mass at most
  $\delta\lambda^{-1/3}$. The earlier pointwise proposal has
  been removed. This closes Proposition 5.1 and hence the
  strict improvement of §5.
- [P11](paper/verification/P11.md) covers the assembled proof,
  the comparison with the endpoint of D70 and the numbering
  of the earlier audit records. [P12](paper/verification/P12.md)
  covers the introduction, bibliography and production checks.
  The [dependency map](paper/DEPENDENCIES.md) links the
  independent derivation and referee records for all steps.
- [P13](paper/verification/P13.md) repeats the operator error
  and the one-form argument using only the portable manuscript.
  It records the last clarifications in §§6.5 and 9.2.

## Graduate lectures · 28 December 2026

The [separate course](lectures/README.md) follows the proposed
endpoint proof in sixteen lectures with worked exercises.
[Lecture 2](lectures/course.pdf#page=9) compares the plane
reduction, the AIT energy argument and the balanced gauge of
Moschidis and Rodnianski. The teaching material leaves the
manuscript and its review status unchanged.

## Next review

Continue from [P13](paper/verification/P13.md) within the
verification project. Give priority to specific mathematical
objections or corrections from expert readers. No mathematical
gap is currently identified by the internal checks. Native TeX
pagination remains untested. Do not resume D71 or extend the
theorem without a separate instruction.
