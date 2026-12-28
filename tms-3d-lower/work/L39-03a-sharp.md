# L39-03a · Independent audit of physical sharpness

26 December 2026 · [Card](L39.md) · [Calculation](L39-02-sharp.md)

**Review.** Sections 1–5 of L39-02 support (3), (5), (6), the lower
examples for (7) and the height conclusions. The upper moduli
use (L39.1) on the slab where that estimate holds. I found no
missing implication in the lower bounds. Two low-frequency
clarifications are given below. Fix $s\ge8/3$ finite,
$a=s-1$, $r=\min(a,7/4)$, $\gamma=r-1$, $M>0$, $0<q_0\le1$
and $0<|\tau_*|\le R/2$ as in L39-02. Constants in lower
bounds may depend on this time and the fixed tilt. No estimate
of a higher norm of the individual data is assumed uniform.

## 1. Independent characteristic calculation

Take the affine velocity and spatial slope $(h,c)$
with a wave $f(u)$, $u=z_1-v\tau$. The vector
$\partial_\tau+v\partial_1$ is null precisely when
$v^2+(h+cv)^2=1$. The positive root gives (1), including
$v'(0)=-c/(1+c^2)$. With $S=f'(u)$ put
$$
 D=v+(h+cv)(c+S),\qquad E=1+(c+S)^2 .
$$
Expanding the physical metric gives
$2D\,d\tau\,du+E\,du^2+|dz_\perp|^2$, with $D>0$ for
these small slopes. Thus $Q=D^2$, $dV_{\mathbf g}=D\,d\tau\,dz$,
$H(d\tau,du)=1/D$, $H(du,du)=0$ and
$\Theta=D^{-1}S'\,du\otimes du$ is trace free.
Here $n=D/\sqrt E$, the shift is
$(h-vS)(c+S)e_1/E$, and $b^{-1}=n/D$ for future $L'=Hdu$.
The spatial substitution has unit Jacobian and preserves every
physical slice.

At $h=0$ write $B=D/\sqrt{1+c^2}$. Define
$\rho'=E/(2D)$, $\rho(0)=0$, and $F'(\rho(u))=1/B(u)$.
The opposite characteristic $\tau+\rho(u)$ has past raised
covector since $H(d\tau,d(\tau+\rho(u)))=-E/(2D^2)$.
It gives the variation
$$
 V=B(u)[F(\tau+\rho(u))-F(\rho(u))]=B I .
$$
Indeed for $U=(\partial_\tau+v\partial_1)V=B F'(\tau+\rho(u))$
the vertical divergence with coefficient $D^{-1}H$ is
$$
 -ED^{-3}(\partial_\tau+v\partial_1)U
 +2D^{-2}\partial_u U+(D^{-2})'U=0.
$$
The $F''$ terms cancel by $\rho'$, the $F'$ terms by $B/D$
constant. The physical traces are $(0,1)$. Since $p_*=-1/\rho'$,
this verifies both signs in (4). We have $|I|\simeq|\tau|$ and
$I,I_u$ uniformly Lipschitz in $u$ using only $S,S'$.

## 2. Cutoffs, quotient and projections

Use (2). On $B_4$ the spatial slope has length at least
$3c/4$ while both velocities have size at most $c/4$.
Outside, the velocities vanish, including on the outer cutoff.
Hence $Q(G)\ge1$. For a cutoff exponential the off-diagonal
$L^2(dz)$ cost at output $l$ is
$C_m2^{3l/2-m\max(j,l)}$ for $|l-j|>3$ by Fourier translation.
This includes $l=0$. The near cost is bounded, the derivative
on $\eta$ gains $2^{-j}$, and $w_l/w_j\le\sqrt{1+|l-j|}$.
Thus the required square and sixth sums are small independently
of the finite band set. L35 gives small slopes on the fixed slab
after reducing $c,\delta,|h|$ and smooth bounds uniform in $h$
at each fixed band set.

For the averaged divergence in L39-02 §1, multiplication by $e_0$
gives the displayed positive energy with the term
$+\tfrac12\partial_\tau\mathcal A^{\alpha\beta}e_\alpha e_\beta$
and forcing $-Fe_0$. The outward contribution in elapsed time
is $\pm\nu_i\mathcal A^{i\beta}e_\beta e_0-2\mathcal E\le0$
by smallness. The cone retains $B_2$ through both faces.
This proves agreement for the matched wave. For $\Phi_0+hV$
the residual is $O_{\mathcal J}(h^2)$ by the preceding full
divergence identity, so the slope quotient differs from $d_XV$
on $B_2$ by $O_{\mathcal J}(|h|)$ in $L^2$. By L35 eq:fl-balls
and exhaustion the actual quotient is globally bounded in
$C_JL^2$ by $C\|\eta\|_2$. The model gradient is bounded
pointwise. Thus the exterior error on $B_1$ is $O_m(2^{-mj})$
by both kernel tails, even after division by $h$.

On $B_1$, $P_j\partial_1 V=\frac c{1+c^2}I P_j S'+O(2^{-j})$
by the first kernel moment on $[P_j,I]S'$ and on $BI_u$.
The symbol is one at both selected signs and zero on the other
chosen bands. The translated sine has squared integral tending
uniformly to $|B_1|/2$. This proves (5). For $K\le j\le K^2$
the exponential errors relative to the main term are at most
$C_*\delta^{-1}D_K^{1/6}(1+K^2)^{2/3}2^{-(1-\gamma)K}$.
Choose $h$ last to absorb the finite quotient errors simultaneously.
We have $\sum_j(w_j\delta_j)^6=\delta^6$, and the output
square sum after division by $h$
dominates $c_*\delta^2D_K^{2/3}(1+K^2)^{-2\sigma}$.
Thus (6) diverges at $\sigma=0$ and costs at least
$c_*\sigma^{-1/3}$ for $K=\lceil\exp(1/\sigma)\rceil$,
$\sigma\downarrow0$. The fixed
compact direction has bounded $G_\alpha$ uniformly near $1/6$.

## 3. Powers, additional moduli and height

At $h=2^{-j}$ the phase separation tends to $-c\tau_* /(1+c^2)$.
L35 charges $O(|h|\delta_j2^{-rj})$ globally for removing the
velocity mismatch. This proves (3) with initial slope difference
$(h\eta,0)$ in temporal-first order. The same argument works
at slope amplitude $\delta 2^{-aj}$ for an additional $H^a$
bound. No upper comparison at $a-1>\gamma$ follows.

Conditionally on (L39.1), interpolate the two sequence norms
separately between orders $\gamma,r$. At equality, split at
$j=\lfloor\log_2(1/D)\rfloor$ with $D$ now the initial distance
of §4. For $\gamma<d<r$ both geometric sums are dominated by
the central weight $D^{r-d}L_D^{\alpha-1/2}$. At $d=r$ the
tail instead costs $(\sum_{1+j\ge L_D}(1+j)^{3\alpha-3/2})^{1/3}$.
This proves (7). The single mode tests its first line.
In the second, every $2^{j-K}$ is nonzero modulo three.
The mismatch relative to the smallest main term is
$O_*(K^{2/3}2^{-(1-r/4)K})=o(1)$. The $\asymp K$ bands
give $K^{1/2}K^{\alpha-2/3}=K^{\alpha-1/6}$ as asserted.

Annular inversion of the spatial derivative and integration
of $P_0\partial_\tau W$ give L39-02 §5. For compact data one may take
$g\ne0$ real in $C_c^\infty$ in the rescaled low example.
The slope is $O(\varepsilon)$ in every fixed positive Sobolev
order, while $\|P_0\phi_0\|_2\to\|g\|_2$. To test the time factor
on the projected ball itself, use $f=0$ and
$P_0 W(\tau)/\tau\to hP_0\eta\ne0$ in $L^2$ since $\int\eta>0$.
Local equality with $h\tau$ alone would not identify this projection.

The first open strengthening here remains
$\|d_XW\|_{X_{2/3}(J)}\lesssim\|G^1-G^0\|_{H^{2/3}}$
for arbitrary weighted backgrounds. The fixed smooth direction
cannot distinguish the two input norms in this test.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L39.md) | (L39.1), step 3 | BB7328C85D19 |
| [Draft](L39-02-sharp.md) | §§1–5, (1)–(7) | A1A40C4FF444 |
| [Conventions](../notes/notation.md) | Physical slope, signs and projections | F19C3033D2F3 |
| [L35](../tex/flow.tex) | Lemma 1, eq:fl-data through eq:fl-balls, §7 | 7D2DE3FFE08C |
| [L38](L38-04-result.md) | (1), definition of $G_\alpha$, (3) | 4306F178054A |
