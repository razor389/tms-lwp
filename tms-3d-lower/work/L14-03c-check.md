# L14-03c · Time derivative of an empty input block

24 December 2026 · Independent check

**Verdict.** [L14-03b (1)](L14-03b-source.md) is false whenever
the admissible family contains a plane with $\ell_0\ne0$.
The witness (2)–(6) works for either density and for every
allowed cutoff. It concerns the pointwise-in-time estimate
with the full bracket, column $b=0$ and spatial frequency $j=1$.

## A local identity

Use the fixed plane chart and source definitions. Suppose $P_1q=0$
on the entire face and $s_0=0$ at a point there. At that point write
$$
 \partial_t q_1=\rho\,dt,\qquad z_i=\partial_i(s_0)_{\rm t},
 \qquad W_{ih}=\partial_i(s_0)^{\rm sp}_h,\qquad a_0=Q_p^{-1/2}.
$$
The first equality follows from the mixed rows. Both $Y$'s are
$I_4$ and both $D$'s vanish by eq:src-step. Write
$r_\alpha=\partial_\alpha s_0$, so
$\partial_\alpha s_1=r_\alpha+\delta_{\alpha0}\rho\,dt$.
With $\sharp=m^{-1}$, time differentiation of the two terms
of $Z_{\alpha,1}$ gives
$$
 \partial_t(\Delta_1D_\alpha)
 =a_0^2\rho\big((dt)^\sharp\otimes r_\alpha-
 r_\alpha^\sharp\otimes dt-\delta_{\alpha0}\rho(dt)^\sharp\otimes dt\big).
$$
Normalization takes the $m$-skew part since $dC_m[H]=-m^{-1}H/2$.
This drops just the last summand. The resulting matrix sends
$\partial_t$ to $-a_0^2\rho\sum_i(r_\alpha)_i\partial_i$
and $\partial_i$ to $-a_0^2\rho(r_\alpha)_i\partial_t$.
The common solved form divided by $a_0$ has rows
$(\operatorname{tr}W,z)$ and $(z_i,W_{i\cdot})$.
All derivatives on other factors multiply zero connection.
As $(r_0)_i=z_i$, the two signed time slots and the spatial
slots of the trace give, respectively,
$$
 \partial_t(\Delta_1F_{\rm src})_{\rm trace}
 =a_0^3\rho\left(2|z|^2-(\operatorname{tr}W)^2-|W|^2\right).
$$
Both densities are one at the point. This computation allows
arbitrary $(r_0)_{\rm t}$.

## Realization

For (2), $P_1q=0$ by support. At zero $s_0=z=0$ and
$W=\epsilon\,\mathbf e_1\otimes\mathbf e_1$. For fixed
$\lambda\ge16$ the compatible slopes have Fourier radius
$2\lambda$ and size $O_\lambda(\epsilon)$ in $H^{1+\gamma}$.
The frame series on $|t|\le(\log 2)/(4\lambda)$ gives exact
graphs with the same size bound and $Q\ge Q_p/2$.

Expanding eq:src-solved, the quadratic spatial tilt terms are
odd under $x\mapsto-x$. Among the time tilt terms only the two
high inputs survive $P_1$, giving (3). Normalize inverse Fourier
measure so $\widehat\psi$ has mass one. The four ordered
opposite-sign pairs of distinct carriers have total mass
$4/16$. Each sees $P_1>1/2$ and the symmetrized symbol
$|\xi-\eta|^2/2\ge2\lambda^2$. All other pairs are killed.
Hence the projected product in (3) is at least $\lambda^2/4$.
The $O_\lambda(\epsilon^3)$ Taylor remainder stays of that order
by the integrable projection kernel. Thus $\rho\ne0$ for small
$\epsilon>0$, giving $-2a_0^3\epsilon^2\rho$ and positive
$L^2(dx)$ norm by continuity.

The failed step would be to remove $\partial_t q_j$ when the
derivative lands on the new block in eq:src-step. Keep $\beta_j$
in the full estimate of (L14.2). This test leaves the spatial
bracket unchanged.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Task](L14.md) | (L14.2) | B1DC47916EF9 |
| [Test](L14-03b-source.md) | (1)–(6) | BB8FDAFC86C0 |
| [Source](../tex/source.tex) | eq:src-solved, eq:src-slots, eq:src-form, eq:src-step, eq:src-main | 002E316EA05A |
| [Frame](../tex/frame.tex) | eq:frame-normalization, §3.1 | B24472725A08 |
