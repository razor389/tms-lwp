---
name: krs-geometry
description: "Compute Lorentzian geometry, null decompositions, optical normalizations, Codazzi stress currents and characteristic flux in KRS conventions for timelike minimal graphs."
---

# KRS Geometry

Start with notes/notation.md. Translate the source variables once. Keep $\mathbf g,g,m$ and $\mathbf D,\nabla$ distinct. Use $\Theta$ for the immersion, $k$ for the time slices, $\theta$ for their two-surfaces. Specify the normal orientation and whether $L'$ or $L$ differentiates. Check the flat phase $u=-t+x\cdot\omega$. Write the coarea measure including lapse factors before taking a supremum.

For a tensor calculation, expand first in coordinates or at a point in a parallel frame, then decompose into $(L,\underline L,e_A)$. Verify an identity in a second way by contraction, an affine graph, or a nontrivial jet with tools/algebra.py. Distinguish the Codazzi tensor identity from an identity for scalar components. Keep every connection term when contracting with a variable frame.

For a flux estimate:
- Write the oriented current, both boundary terms and the divergence. Complete squares in an orthonormal frame with time axis $\mathbf T$. Separate coercivity constants from perturbative coefficients.
- At an approximate phase $v$, bound the negative quadratic error explicitly by the eikonal defect under two-sided normalization. Evaluate the effect of the weight derivative before time integration. Test both signs of the defect.
- List controlled components, especially the missing double-transversal component. Check whether a proposed curvature contraction actually uses only those components. Retain $\mathbf{Ric}_{LL}$ in Raychaudhuri. A hypersurface average does not bound a single generator.
- Report the invariant identity, sign test, analytic bound, regularity of its coefficients, and the first term still needing an estimate. For a frame argument verify all components of $\mathbf D Y$, including its antisymmetric part.
