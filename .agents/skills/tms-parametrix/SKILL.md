---
name: tms-parametrix
description: "Build or audit frequency-dependent eikonal phases, wave packet or Fourier integral parametrices, and Strichartz losses on a rough graph background."
---

# Rough Parametrix

Read notes/optics.md. Write the wave frequency $\lambda$, background cutoff $M$, slab length, integrated bootstrap budget, angular aperture, physical packet radius and chosen metric in one place. Use the KRS convention for the sign of the phase. Reserve $b$ for null lapse.

Derive the phase correction from the ambient null vector. Distinguish $du+c\,dh$ from $d(u+ch)$. Expand both the principal defect and the wave operator on the corrected phase, including lower-order and amplitude terms. State which Hessian is covariant for which metric. Test the affine-background limit and the case of an exactly parallel plane wave.

Prove or label as hypotheses the low-frequency phase construction, lapse and angular estimates, injectivity on each slab, and compatibility of the two metric cutoffs. Pointwise eikonal error controls only one part of a Fourier integral operator estimate. Check input/output frequency leakage, angular derivatives, mixed Hessian, normalization of initial data, inversion, error in the forcing norm, and composition over all slab boundaries.

Run tools/scales.py to check exponents, then justify the number of intervals with an additive budget argument. Check both a single concentration and many separated bursts. Keep lossless local estimates, global interval losses, and the dyadic and angular sums on different lines. End with the strongest operator bound actually proved and the exact missing estimate.
