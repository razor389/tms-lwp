# L27-04 · Smooth construction and the common interval

25 December 2026 · [Card](L27.md) · [Manuscript](../tex/construction.tex)
· [Offline copy](../review/2026-12-25-construction.html)
· [Flow](L27-01-flow.md) · [Limit](L27-02-limit.md)
· [Independent audit](L27-03-audit.md)

**Verdict.** Accept (L27.1)–(L27.2) and Lemmas 1–4.
The smooth restart hypothesis of L26 §7 is discharged.
In Lemma 4 take $K$ to be any nondegenerate closed
**subinterval** of the indicated half as in L25 Lemma 3.

## Local construction

Use the original slices of §1, $|p|\le A_1$, $Q_p\ge q_1>0$,
smooth real $F_0,F_1$, $q_*=(F_1,\partial_x F_0)\in H^\infty$,
$dx,dt$ and positive component norms. There are uniform
$r,c_*>0$ such that if $\|q_*\|_\infty\le r/2$ then for
$M_3=\|q_*\|_{H^3}$, $T_*=c_* /(1+M_3)$, $J_*=[-T_*,T_*]$,
$$
 \begin{aligned}
 q=dF&\in C(J_*,H^\infty),\qquad Q\ge Q_p/2,\qquad
                  \sup_{J_*}\|q\|_\infty\le3r/4,\\
 \sup_{J_*}\|q(t)\|_{\dot H^k}&\lesssim_k\|q_*\|_{\dot H^k},
                    \quad k=0,1,\ldots .                          \tag{1}
 \end{aligned}
$$
The actual initial value fixes the free height constant.
Uniqueness includes timelike $C^2$ competitors on full slabs
with perturbation slopes continuous in $H^3$ on compact
subintervals and the same two traces. Constants allow the
plane family, cutoffs and displayed orders.

For $J_R=\chi(D_x/R)$ take $R,R'\ge1$ with $D=\min(R,R')$
and $C D^{-3/2}M_3\le r/8$. The solutions of the symmetric
cutoff equations in §2 with initial values $J_R q_*$ satisfy
$$
 \begin{aligned}
 \|\partial_t v_R-\mathsf A^i(v_R)\partial_i v_R\|_{C(J_*,L^2)}
    &\lesssim_a R^{1-a}\|q_*\|_{\dot H^a} &&(a\ge1),\\
 \|v_R-v_{R'}\|_{C(J_*,L^2)}
    &\lesssim_a D^{-a}\|q_*\|_{\dot H^a} &&(a>0).
                                                                    \tag{2}
 \end{aligned}
$$
These are real orders. The second holds also for the limit
$R'=\infty$. Convergence holds with any fixed number of spatial
and time derivatives.

## Proof checks

- The spacetime inverse in the spatial block makes
  $\mathsf S\mathsf A^i$ symmetric. Before normalization one
  spatial eigenvalue can be $-3$ on a timelike plane.
  The physical initial velocity enters as
  $n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0)\circ D_p^{-1}$.
  Keep the graph shift and $\varrho\,dt\,dx=n\,dt\,d\mu_g$.
- The energy derivative costs
  $C_k(|p|+\|v_R\|_\infty)\|\partial_x v_R\|_\infty E_{k,R}$.
  The $R^{-1}$ first moment pays the $R$ on the inner
  derivative. The [flow tests](L27-01-flow.md) give a nonzero
  outer commutator. For $K_0$ large then $c_*$ small the
  bootstrap $K_0M_3,7r/8$ improves to $K_0M_3/2,3r/4$.
  All higher estimates use the same local interval.
- Spatial curl is preserved. The mixed defect is
  $(J_R^2-1)\partial_i(v_R)_{\rm t}$. At output $J_{D/4}$
  both outer cutoffs are identities and the projected
  difference starts at zero. Integration by parts in the
  kernel removes the derivative on the input difference.
  Only the high tails of the solutions in $L^2$ remain.
  The proof extends to real orders by truncating the initial
  data sharply at $D$ and using fixed cutoff comparison.
  The [referee](L27-03-audit.md) independently uses the filtered
  data at adjacent scales and sums $\sum_{j\ge0}2^{-aj}$.
- Transition data attain both powers in (2). Even with all
  input below $D$, a cubic product can reach the transition
  annulus on the first time derivative. Thus neither the
  initial high tail alone nor a constant uniform over orders
  suffices. See [Limit §4](L27-02-limit.md) for the general
  plane test. On the temporal tilt of §5 the raw coordinate
  energy has $E'_1(0)=-8\ell_0\eta^3\|\partial_x h_1\|_2^2+
  O(\eta^4)$ against $B(0)^2 E_1(0)=O(\eta^4)$.

## Common time and boundary

Put $2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$ and
$e=\|q_*\|_{H^{1+\gamma}}$. Take $e\le c\sqrt\Delta$ in the
strict case and $e+Z_*\le c$ at equality, with the weighted
$\ell^6$ trace of §6. Use L25 from zero on either existing
half of length at most one. Decreasing $c$ once gives
$\sup\|q\|_\infty\le r/4$, $Q\ge3Q_p/4$, small $E$ and
$\mathcal I\le1$. L26 then gives all integer bounds in (1)
from zero. In particular $\sup\|q\|_{H^3}\le C_3 M_3$.
Restart from a slice within $c_* /(2(1+C_3 M_3))$ of a
putative maximal end. Uniqueness on the overlap proves
existence on $[-1,1]$, or $[-1/n_p,1/n_p]$ in physical
time. For $s>8/3$ use $\gamma=\min(s-2,3/4)$.
The common interval is independent of $M_3$. The actual
restart length may approach zero along smooth sequences.

Finite overlap transfers the block estimates in §6. The
height ball is necessary even among square integrable heights.
For $F_0=L^{-1/2}\psi(x/L)$ with nonzero smooth low frequency
Schwartz profile and $F_1=0$, $L\to\infty$, the slope norms
of every fixed nonnegative order remain bounded while
$\|P_0 F_0\|_2\asymp L$. A fixed small amplitude is allowed.

The first unsupported comparison in this manuscript is
$$
 \sup_{[-1,1]}\|q^1-q^0\|_2\stackrel{?}{\lesssim}
                      \|q_*^1-q_*^0\|_2                          \tag{3}
$$
for two smooth graphs at one plane with a constant independent
of higher norms. [L28](L28.md) tests the normal Jacobi equation
on a single graph first. Passage to finite increments, positive
real orders with time suprema inside the sums, rough limits and
localization require separate arguments. The unweighted endpoint
remains open.

The offline copy reproduces 371 formulas and 43 labels.
Native TeX layout is unchecked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L27.md) | (L27.1)–(L27.2) | 8A076E171F34 |
| [Flow](L27-01-flow.md) | (1)–(15) | 1A8A10B705A4 |
| [Limit](L27-02-limit.md) | (1)–(13) | 401D6E1D6CE5 |
| [Audit](L27-03-audit.md) | (A1)–(A8) | 4B41A9518F4E |
| [Manuscript](../tex/construction.tex) | eq:sm-identity, eq:sm-res, eq:sm-rate, eq:sm-low, eq:sm-common | CF0679C22C1B |
| [L25](../tex/counting.tex) | eq:cnt-trace, eq:cnt-gap | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | eq:hi-goal, §7 | A0BFF4CCCF0C |
