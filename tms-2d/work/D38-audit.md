# D38 · Increments of the Codazzi source

23 December 2026 · [Question](D38.md) · [§22](../review/D38.pdf#page=92) · [TeX](../tex/source.tex) · [Next calculation](D39.md)

## Result and dependencies

[Proposition 22.1](../review/D38.pdf#page=92) proves (21.16)
for the approximants specified in §21.8. The graph is
a given smooth solution on $J$, $0<|J|\le1$, with
$E=\sup_J\|q\|_{H^{4/3}}\le e_*$, $\mathcal I(J)\le1$ in
the slice-preserving chart (2.3). The estimates are
slice-wise, including one-sided derivatives at both faces,
with no frequency restriction on $J$. Keep
$1/3\le\sigma\le7/8$, $b_l=\mu_l^{-\sigma}h_l$ with
the separate suprema in (21.1), and $\mu=\mu_l$.
The time tilt is $\kappa=\ell_0=p_0/(\sqrt{Q_p}\sqrt{1+|p_{\rm sp}|^2})$.

| Pages | Calculation | Inputs |
|---|---|---|
| [92–93](../review/D38.pdf#page=92) | Trace, difference, connection and density | (2.2)–(2.5), (5.4), (11.7)–(11.9), §21.8 |
| [94](../review/D38.pdf#page=94) | Terms returning to low frequency | (5.5), (5.7), (11.3)–(11.4), (11.13) |
| [95–97](../review/D38.pdf#page=95) | Full derivative and the two bounds | (11.5), (11.7)–(11.8), (11.11), (21.1) |
| [98–99](../review/D38.pdf#page=98) | Compatible data and prescribed norm | §2.3, separate mass in §21.3, (21.9)–(21.10) |
| [100–102](../review/D38.pdf#page=100) | Two time jets and the surviving divergence | (11.7), (11.9), (11.13)–(11.14), (22.4)–(22.6) |

The earlier calculations [D11b](D11-increments.md) and
[D11d §§3–5](D11-tests.md) were checked against the manuscript.
No external analytic estimate or proposed lifespan enters.

## The line that fails

It would suffice to have
$\|\partial_t^2s_k\|_\infty\lesssim\mu_k^{3/2}B$
in the differentiated recurrence at every level.
This already fails at the ball by (11.14). That example
alone cannot rule out cancellation in the source because
$s_0=0$ there. Also, the replacement
$\partial_t s_k=\mathsf A^i(s_k)\partial_i s_k$
would change the actual connection. Use the solved row
in $\Theta^{[k]}$ and keep $\mathsf S_k\partial_tq$ in
the connection. Minimality and Codazzi are used on the
exact graph only.

The time derivative in (5.7) and the spatial divergence
in (11.13) leave the quadratic expression
$$
 -4\kappa\big((\Delta_x F)^2-|\partial_x q_{\rm t}|^2\big)\,dt
$$
modulo terms costing $C\mu_k^{3/2}B$ after $\mathsf S_k$.
Here $\Delta_x$ is flat. The quadratic vanishes on a
single flat null Hessian. A high oscillatory velocity
with a separate low height tests its nonzero part.

Choose one $j\ge l$ with $|\kappa|E\mu_j^{1/6}\le\mu^{1/2}$
for all $k\le l$. For pairs ordered $n\le m$ with $n\le j$,
the lower derivative costs $C\mu_n^{1/2}B$ in $L^\infty$,
the upper one $CE\mu_m^{-1/3}$ in $L^2$.
Summing and applying the output kernel in $L^2$ costs
$C|\kappa|\mu_k BE\mu_j^{1/6}\lesssim\mu_k\mu^{1/2}B$.
In (11.7) a second derivative still has an undifferentiated
block next to it. This gives (22.11)–(22.12) with only
the two inputs above $j$ set aside. The computation
bounds the whole spatial derivative with $B^2 b_l$.

## Restoring the two high inputs

The exceptional contribution $G_k$ enters only
$\partial_tD_{0,k}$ in the source, by (22.13). The
Gram derivative acts on the full connection. Both
choices of source use $dx$ and positive component norms.
The factor $\varrho_{s_k}=Q_p^{-1/2}/a_{s_k}$ goes into
the coefficient before taking a difference. On the graph
$\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.

* The $L^1$ to $L^2$ cost of the output, including the
  ball, gives $\|G_k\|_2\lesssim|\kappa|\mu_k\mathcal T_j$
  using finite overlap on the two inputs. On keeping
  the last increment one gets the sharper error
  $C|\kappa|d_l\Lambda_l^x\mathcal T_j$ in (22.14),
  with $d_l\Lambda_l^x\lesssim B_{\le l}^2$.
* For a bound proportional to $b_l$, estimate the weighted
  square in (22.15) with $R_{k,j}=(\mu_k E_{>j})^{6/5}B^{4/5}$.
  Keeping the factor $\mu_k^{-1/2}$ in $d_k$ yields
  $2^{-7(l-k)/10}$ in (22.16). Bounding all $R_{k,j}$
  by the last value first would lose half a derivative.
  In (22.17) the coefficient before $B_{\le l} b_l$ is
  $|\kappa|\mu^{-3/2}R_{l,j}=
  B^{4/5}(\mu^{-3/2}|\kappa|^5E_{>j}^6)^{1/5}$.

Thus $p_0=0$ permits $CB^2 b_l$ for the full derivative.
For other planes both alternatives improve the requested
bounds. No Fourier support of a partial frame is assumed.

## Sharpness for these approximants

[Proposition 22.2](../review/D38.pdf#page=98) applies to
arbitrary nonnegative costs $\Psi(p,\mu,E),\Phi(p,\mu,E)$
in (22.18). For any admissible plane with $\kappa\ne0$,
level $l\ge0$ and sufficiently small prescribed
$E=\varepsilon>0$, use (22.21) with
$M=\Lambda\mu^2(|\kappa|\varepsilon)^{-6}$, where
$\Lambda$ is large in terms of the trial constant.
The amplitude can be tuned at this fixed carrier by the
uniformly convergent construction (21.10). The solution
has $Q\ge Q_p/2$ and $b_l\simeq A$ on either half of
$|t|\le c/(2\mu M)$. The separate mass of $q$ controls
the low output of the nonlinear time row in $L^2$
through $\mu\|q\|_2\|\partial_xq\|_2$.

On the face, each level below $l$ has zero slope block.
Its second time derivative can still be nonzero. In
particular (22.23) holds at $l$ and at $l-1$ when present.
The latter enters the first term of the increment in
(11.7), while $m^{-1}dt=-\partial_t$ fixes the other sign.
The Lorentzian skew part adds them with coefficient
$(1+\mathbf 1_{\{l\ge1\}})/2$. The preceding source
derivative is zero, since both of its undifferentiated
factors vanish. For column one the two terms in
(22.4) yield the two summands of $\mathcal P$ in
(22.20), and $m^{00}=-1$ gives the minus sign in (22.26).
At the origin $\mathcal P(0)\ge 2r_0^3$. Both density
choices have the same leading term.

The lower bound for the scaled derivative is
$c\mu A^2|\mathfrak h|$ in $L^2(dx)$, with
$|\mathfrak h|/A\simeq\Lambda^{1/6}$.
After absorbing the $CB^2 b_l$ term, the two necessary
costs are
$$
 \Psi\gtrsim_C|\kappa|,\qquad
 \Phi\gtrsim_C\mu^{-3/2}|\kappa|^5\varepsilon^6 .
$$
The estimates are uniform as $\kappa$ tends to zero.
For a fixed nonzero temporal tilt this excludes
$o(E^6)$ at the ball. Since all data lie below $2\mu M$,
either retained tail vanishes on that face for
$\mu_j\ge2\mu M$. This proves the stated order of the
largest uniform threshold depending only on $p,\mu,E$.
The statement concerns the original increments. A change
of approximants, a translation of the full source and
sharpness of local well-posedness are separate questions.

## Review and remaining estimate

Independent derivations checked the two-slot identity,
the frequency split and the tilted test. Fresh referees
checked §§22.1–22.5 and §§22.6–22.10 separately, including
the stronger scale dependence and the example with its
preceding cutoff. Neither identified a blocking gap
under the stated inputs. [Finite checks](../tools/check.py)
test the sign in the time row, the Gram derivative on
the ball and an annulus, the two contractions and the
scaling powers. Human verification remains pending.

The first open bound in the draft is
[(22.29)](../review/D38.pdf#page=102) for a fixed space
and time displacement of the full source. [D39](D39.md)
will check summation and an alternative choice of time
rows. Propagation of $W_\sigma$, (1.7) and the nonlinear
theorem remain pending.
