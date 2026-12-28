---
name: tms-multilinear
description: "Derive KRS-style bilinear and trilinear estimates from wave superpositions or weighted flux, and check angular and Littlewood–Paley summability at endpoint regularity."
---

# Geometric Multilinear Estimates

Start with notes/energy.md. Identify the exact multilinear integral and the measure in the intended proof. First test mixed Hölder and the precise available Strichartz exponents. If these fail, locate the unsummed power and the component requiring a geometric contraction.

For a wave superposition specify $d\xi=\rho^2d\rho\,d\omega$, data normalization, sign, phase dependence on $\rho$, amplitude, angular cap and spatial cutoff. Differentiate before applying radial Plancherel. Check the contraction with $\mathbf D u$ and translate to $L$ with the correct power of $b$. For a profile supported at scale $\lambda$, justify replacing coarea by the thickened flux using a reproducing kernel. If the amplitude depends on $\rho$, bound its Fourier expansion or supply a different argument.

Separate a single cap, paired caps, the full sphere and slab summation. Reversing which input is represented requires the corresponding flux estimate for the other input. Track every power of cap area and both signs. Test high-high to low, low-high, parallel and transverse interactions. A symbol vanishing for parallel null covectors is only useful after tracking radial factors, output scale and projections.

Return a bound with the precise norms on both inputs, summation order, and the first failure of almost orthogonality if unresolved. Include a flat packet example testing the sharpest power. Use tools/scales.py for arithmetic only.
