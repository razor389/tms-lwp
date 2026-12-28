# L47-03b · Independent review of the paired operators

26 December 2026. Submitted copy `review/2026-12-26-publication-06-submitted/sections/operators.tex`,
SHA-256 `A25402A928A8CAB861704C5E9239FB2B847AC1A5061BF367FABC9D1BA360D383`.
Mathematical inputs are the submitted §§1–7 as stated, the definitions
and calculation in §8, `../tex/krs.sty` and elementary analysis.

**Verdict.** (8.12)–(8.19) and all three conclusions of (8.6) are
supported. No unsupported line found in this range. This is a fixed
slice result for either common sign, with $dx,dy,d\xi$ and unrestricted
spatial output. Neither representation uses characteristic flux.

Use (1.2), (2.2)–(2.4), (2.10), (7.1), (7.4)–(7.5),
(7.10)–(7.11), (7.21)–(7.22). Keep the admissible plane, launch and
slab parameters, $t\in I$ including the faces, (8.1), small $E,D$ and
$0\le\theta\le1$. By (8.3) the high tail costs
$\tau\lesssim E M^{1/2-\gamma}$ even at $M=1$. For both signs, one
frequency derivative cancels the factor $\epsilon\lambda$ at
$\eta=\epsilon\xi/\lambda$. Each further $M\partial_\xi$ costs at most
$C_0$ times the label derivative of (7.10). Thus (8.7), first row,
supplies (8.10) through order nine, using one extra scaled spatial
derivative of $\partial_\xi C$ for the $w$ term. Without further
frequency derivatives the degree-zero bounds extend to every
$\xi\ne0$. Only these jets enter the review.

**(8.12), lines 192–232.** At actual heights the chord split (8.8)
is exact. Replacing column $i$ of $A_\theta$ by $p_c$ gives
$(B_\theta)_i$. Every column increment is parallel to $a$, proving
affinity also for the replaced determinant. Column divergence of the
adjugate vanishes by antisymmetry against commuting second derivatives.
Thus $\partial_\theta(e_\theta J_\theta)=\mathrm{div}_\xi(e_\theta
B_\theta)$, giving the minus sign on the gradient term. For $W_\lambda$
integrate on truncated annuli first. The boundary is bounded by
$C L^3W_\lambda(L)$ at either radius. After integrating in $\theta$,
both volume terms are dominated by $C W_\lambda$. Differentiating the
untruncated integral absolutely would require a divergent first moment.

**(8.13)–(8.16), lines 236–332.** Direct Hölder in frequency then
on $Q_i$ gives the squared Hilbert–Schmidt cost on a cap $\kappa$,
$$
 (2\pi)^{-3}M^{-3}|\kappa|\int_0^\infty
       \rho^2 W_\lambda(\rho)\,d\rho
 = \frac{|\kappa|}{4\pi}\frac{(\lambda/M)^3}{8\pi}.
$$
Summing disjoint caps by Cauchy–Schwarz against their data norms
recovers the full preliminary cost. This makes $H_*$ finite. The
improvement acts directly on the whole sphere.

After the box cutoffs, Parseval at each frequency gives (8.15) from
five derivatives in eight variables. Uniform absolute tails follow by
the inverse weight sum. For (8.14), Cauchy–Schwarz in the modes
bounds the integrand by
$$
 C L_0\Big(\sum_n\langle n\rangle^{-5}|F_n|^2\Big)^{1/2}
      \Big(\sum_{n'}\langle n'\rangle^{-5}|H_{n'}|^2\Big)^{1/2}.
$$
Indeed $(1+|n|^2+|n'|^2)^2\ge(1+|n|^2)(1+|n'|^2)$.
Integrate by Cauchy–Schwarz and use the two adjoint norms separately,
since $5>4$. The two square roots of $W_\lambda$ occur exactly once
each. No sum of frequency suprema is used. Endpoint evaluation is
on the smooth box amplitudes before restriction to $z_x,z_y$.

For $1-J_\theta$ and $-4\xi\cdot B_\alpha/(\lambda^2+|\xi|^2)$,
the constant coefficients cost $D+\tau$, the three linear coefficients
cost one through five box derivatives. Use $\partial_\xi p_c$ and
$p_c/|\xi|$ with $|\xi|^2/(\lambda^2+|\xi|^2)\le1$. Each actual
$a_h$ costs $\tau$ by (8.9) on either compressed pair. On the diagonal
the left operator before subtraction is $S_{\theta,i}S_{\theta,i}^*$.
The multiplier costs one. Hence (8.16) absorbs against the already
finite supremum, with no dependence on $\lambda/M$ in the threshold.

**(8.17)–(8.18), lines 336–395.** For distant boxes, integrate the
mixed derivative of $\Psi$ along the chord. Its error in $v_\theta$
costs $O(D)$ since $M|x-y|/R_0=O(1)$. Independent heights cost
$O(\tau/R_0)$. The five box and four additional frequency derivatives
of $v_\theta$ use (8.7) through order nine. Iterating the displayed
adjoint four times costs $R_0^{-4}$ with at most $5+4$ derivatives
of $B$. Division by $W_\lambda$ for (8.14) is bounded on the annulus,
also for nearby boxes. Heights are substituted last. The cube sum
costs $\sum_{k\ge1}O(k^2 k^{-4})<\infty$. For compact inputs use
monotone exhaustion of squared output norms, then density. On finite
unions the column times its adjoint uses precisely
$\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$ with nine total derivatives
by Leibniz. Exhaustion for each column input gives the global bound.

**(8.19) and comparison, lines 397–422.** In $g(1-J_\theta)$ and
$\partial_\xi g\cdot B_\alpha$ the constant terms retain a small
factor even after differentiation. In the second amplitude use
$\lambda\partial_\xi g$ and $p_c/\lambda$. Nine scaled derivatives
cost at most $\|G\|_{C^{10}}$ since $M/\lambda\le1$. Apply (8.17)
and sum before using (8.9) on the linear terms. Integration over
$0\le\alpha\le\theta$ on compact tests gives the stated bound.

On every admissible affine graph $q=0$, the time phase cancels,
$D=\tau=0$ and comparison is exact. A normalized input confined to
an arbitrarily small cap has column norm one for a profile equal to
one there. No cap gain in the final norm is implicit. The comparison
concerns smooth profiles only and supplies no mixed-sign estimate.
