# L45.2 · Propagation from one face

26 December 2026 · [Card](L45.md) · [Frozen paper](../review/2026-12-26-publication-03-final/main.tex)

**Verdict.** Parts 2 and 3 pass given the two averaged estimates
in part 1. The bound is uniform on smooth exact approximants.
One can shorten the residual proof by differentiating a matrix
of commuting flat operators on the slope and testing against
the adjoint output projection. A nonzero high return to the ball
occurs already at quadratic order on a spatially tilted graph.

## Versions and inputs

I used the frozen article through §5, 26 December 2026, in
review/2026-12-26-publication-03-final. SHA-256 prefixes and locators
follow.

| File in sections/ | Prefix | Input |
|---|---|---|
| theorem.tex, introduction.tex | 7BA10FD03844, 9EF0D1E1E845 | eq:blocks, eq:paths and the target eq:envelope-outline |
| geometry.tex | 13622645D624 | eq:chart through eq:solved, eq:smooth-class, prop:frame including eq:frame-first |
| energy.tex | 64824FCC7B06 | eq:scalar-source and the distinction from eq:column-source, eq:unit behind the average |
| sources.tex | F56409F9D2C0 | eq:displacement-sizes, eq:weight-gaps, eq:displacement-sum |
| reconstruction.tex | 49DC7541BDA3 | eq:reconstruction-maps, prop:reconstruction including singletons |

Use [L18](../tex/chords.tex), 25 December 2026, B8FFB05CA7B9,
Lemma 2, eq:ch-profiles, eq:ch-main and eq:ch-flat. Replace its
length $r$ by $a=\mu_j^{-1}$. The comparison targets in
[L19](../tex/propagation.tex), 25 December 2026, 38C7D1A39BB5,
are Lemmas 1–3, eq:pr-env and eq:pr-shift. The L19 statement
extract also displayed its product-rule calculation. Below the
flat residual uses a separate operator and duality proof.
No result on construction, dispersion or mass improvement is used.
This is a derivation check, separate from review of the integrated §6.

## A short residual on the scalar entries

Keep the normalized coordinates $y=C_p X=(t,x)$ of §2 with
$|p|\le A_1$, $Q_p\ge q_1>0$ and $q=dF\in C(J,H^\infty)$ an exact
smooth slope. Assume $0<|J|\le1$, $r=1+\gamma\in[5/3,7/4]$,
$E=\sup_J\|q\|_{H^r}\le\varepsilon_0$, with the threshold of §§2–5
and L18. Then $Q(P(q))\ge3Q_p/4$, $-H_q^{00}\ge1/2$. The graph
density is $\varrho=a_0/a_q$, so $dV_{\mathbf g}=\varrho\,dt\,dx
=n\,dt\,d\mu_g$. All norms below use $dx$ and Euclidean entry lengths.
We keep the shift and distinguish $e_0$ from $T$. Constants can depend
on $A_1,q_1$ and the fixed profiles. Set $\delta_p=E(|p|+E)$,
$D_j(I)=\mathfrak d_{1/\mu_j}(b(I))$ as in §4.

For a column $z$ define
$$
 \mathcal D z=(\operatorname{div}_x z_{\rm sp},\partial_x z_0),
 \qquad
 \mathcal Z z=(\mathcal D z,\partial_1 z,\partial_2 z,\partial_3 z)
$$
where the last array is written in columns. Extend $\mathcal D$
to arrays column by column. Since $dq=0$, $\mathcal Z q$ is the
Hessian except at $00$, where it is $\operatorname{div}_x q_{\rm sp}$.
Using the actual equation $\partial_t q=A^i(q)\partial_i q$ gives
$$
 \begin{aligned}
 (\partial_t-\mathcal D)q &= (A^i(q)-A^i(0))\partial_i q,\\
 w-a_0\mathcal Z q&=(\mathsf F(q,e)-\mathsf F(0,I_4))\partial_x q,
 \qquad w=e^T\Theta e,\\
 (\partial_t-\mathcal D)w
 &=a_0\mathcal Z((\partial_t-\mathcal D)q)
      +(\partial_t-\mathcal D)(w-a_0\mathcal Z q).
 \end{aligned}
 \tag{1}
$$
The last identity uses commutation with every column operator.
For $(\partial_t-\mathcal D)q=(d,0)$ the first term has precisely
the two mixed rows $a_0\partial_i d$ at $0i,i0$. This is a forced
flat comparison for the scalar entries. The graph equation and
the scalar and covector equations of §§3–4 stay unchanged.

For each coefficient difference $C$ on the right,
$$
 \|C\|_\infty+\sum_{\alpha=0}^3\|\partial_\alpha C\|_3
       \lesssim\delta_p .
 \tag{2}
$$
Indeed $\|q\|_\infty+\|\partial_{t,x}q\|_3\lesssim E$ by §2.
The metric differential contains $\ell+q$, $d\log a_q[h]=-h(U_q)$,
and $\mathsf C_q$ in the reconstruction map depends only on $H_q$.
The $q$ derivatives at fixed $e$ therefore have size $O(|p|+E)$.
The $e$ derivative is bounded and eq:frame-first controls both
$e-I_4$ and the actual $\partial_{t,x}e$ in the indicated norms.
This includes $\partial_t s_l=\mathsf S_l\partial_t q$ in the frame.
For the average one also needs the full $\|\mathbf D e\|_\infty
\lesssim B^2$ of eq:frame-control. A quadratic multiplier symbol
sees only the symmetric part of the lowered derivative. The curl
contains $\Theta([e_c,e_a],e_b)$, which uses the antisymmetric
difference $\mathbf D_{e_c}e_a-\mathbf D_{e_a}e_c$.

Use spatial $P_l$ on the input, and $\Pi_j=P_j$ or convolution
by $\psi_a(x)=a^{-3}\psi(x/a)$ for fixed $\psi\in C_c^\infty$
on the output. The quantization is $D_x=-\mathrm i\partial_x$,
with ordinary coefficient products. For $\|f\|_2=1$ put
$v=\Pi_j^*f$. Kernel bounds give $\|v\|_2\lesssim1$,
$\|v\|_6+\|\partial_xv\|_2\lesssim\mu_j$ even on the ball.
For $t\in I\subseteq J$ and all $\alpha$, including $0$,
$$
 \begin{aligned}
 \langle\Pi_j\partial_\alpha(C\partial_i q_l),f\rangle
 &=\langle(\partial_\alpha C)\partial_i q_l,v\rangle
   -\langle\partial_\alpha q_l,
                (\partial_i C)^*v+C^*\partial_i v\rangle,\\
 \|\Pi_j\partial_\alpha(C\partial_i q_l)\|_2
 &\lesssim\delta_p\min(\mu_j,\mu_l)b_l(I).
 \end{aligned}
 \tag{3}
$$
For $l>j$ use the displayed identity with Hölder $3,2,6$ and
$2,\infty,2$. The derivative on $C$ in the second term is essential.
For $l\le j$ expand the original derivative and use
$\|\partial_i q_l\|_6+\|\partial_i\partial_\alpha q_l\|_2
\lesssim\mu_l b_l(I)$ by spatial Bernstein. Thus no second time
derivative of $q_l$ is required. Sum (3) in (1) to obtain
$$
 \|\Pi_j(\partial_t-\mathcal D)w(t)\|_2
 \lesssim \delta_p\mu_j D_j(I).
 \tag{4}
$$
By direct integration for $s,t\in I$,
$$
 \|\Pi_j w(t)-e^{(t-s)\mathcal D}\Pi_jw(s)\|_2
 \lesssim\delta_p\mu_j|t-s|D_j(I).
 \tag{5}
$$
Indeed $\mathcal D$ has symbol $\mathrm i A(\xi)$,
$A(\xi)=\left(\begin{smallmatrix}0&\xi^T\\ \xi&0\end{smallmatrix}\right)$
real symmetric. The group is unitary and commutes with $\Pi_j$.
The oriented integral works in both time directions, with derivatives
from the interior at faces. The factor $\mu_j$ in (4) must be paid
before summing.

## Two time directions and the midpoint

Fix a positive length $I\subseteq J$. For $j\ge1$, $a\le |I|$,
use L18 on $I$ in place of its whole slab. Take $\iota=+1$ on
the first closed half and $-1$ on the second. At the midpoint
keep both. The profiles $\zeta,g_*$ are nonnegative smooth of
integral one, supported in $(1/32,1/16)$ and $|z|<1/4$, respectively,
with $g_*$ even and $\psi=-\Delta g_*$. For the graph-volume
average $V^\iota$, eq:ch-flat followed by (5) gives
$$
 \left\|V^\iota(t)-\int\zeta(v)\psi_a*w(t+\iota av)\,dv\right\|_2
   +\|V^\iota(t)-T_j^\iota w(t)\|_2\lesssim\delta_p D_j(I),
 \qquad
 T_j^\iota z=\int\zeta(v)e^{\iota av\mathcal D}(\psi_a*z)\,dv .
 \tag{6}
$$
Here $t'=t+\iota av$ gives positive measure $a\,dv$ after orienting
the integral. Spatial evenness gives convolution. The graph density
was already included in the L18 comparison. All shifted points lie
in $I$ even at $a=|I|$, and $\mu_j av\le1/16$.

Put $\eta=a\xi$ and write
$$
 p_\psi(\eta)=|\eta|^2\int e^{-\mathrm i z\cdot\eta}g_*(z)\,dz,
 \qquad Z(v)=\int e^{\mathrm i sv}\zeta(s)\,ds.
$$
With the unitary spatial Fourier transform these are convolution
and time multipliers, without additional normalization. For $\xi\ne0$
let $\pi_\sigma$ project on $2^{-1/2}(1,\sigma\xi/|\xi|)$,
$\sigma=\pm1$, and $\pi_0$ on the two stationary modes
$(0,h)$ with $\xi\cdot h=0$. The symbol is
$$
 p_\psi(\eta)
 \left(\pi_0+\sum_{\sigma=\pm1}Z(\iota\sigma|\eta|)\pi_\sigma\right).
 \tag{7}
$$
It vanishes at zero. Since $Z(-v)=\overline{Z(v)}$, the two
symbols have identical Gram matrices everywhere. On
$1/2\le|\eta|\le2$, $p_\psi\ge|\eta|^2\cos(1/2)$ and
$\operatorname{Re}Z(\pm|\eta|)\ge\cos(1/8)$ by support. Thus
$$
 \|P_jz\|_2\lesssim\|T_j^+z\|_2=\|T_j^-z\|_2
$$
for every input. On a nonzero packet supported in the positive
mode in this annulus the difference has multiplier
$2\mathrm i p_\psi\operatorname{Im}Z(|\eta|)$ with strictly positive
imaginary part. One can include the reflected conjugate negative mode
for a real test. A transverse packet instead has time multiplier one.

Set $M_j(t)=\|T_j^+w(t)\|_2$. Compare (6) at both ends of a
closed half interval using the last line of eq:ch-main. Across
halves add the two bounds through the common value of $M_j$ at the
midpoint. This gives, with coefficient one on the starting norm,
$$
 |M_j(t)-M_j(s)|
 \lesssim(\delta_p+\mathcal I(q,I))D_j(I),\qquad s,t\in I .
 \tag{8}
$$
Only after this comparison recover $P_j$. For $j=0$ or $a>|I|$
use (5) with $P_j$ directly since $\mu_j|I|\le1$. In all cases
for either initial face $s$ of $I$,
$$
 \sup_I\|P_jw(t)\|_2
 \lesssim\|S_j w(s)\|_2+(\delta_p+\mathcal I(q,I))D_j(I),
 \tag{9}
$$
where $S_j=P_j$ in the direct cases and $S_j=T_j^+$ otherwise.

## Two frequency sums

Use $\theta_j=\omega_j\mu_j^\gamma$ and the hypotheses of
eq:weight-gaps, with $\eta_+=1-\gamma-\nu_+$,
$\eta_-=\gamma-\nu_-$ and $\kappa=\min(\eta_+,\eta_-)>0$.
For the initial term $|Z|\le1$ and smoothness gives
$|p_\psi(\eta)|\lesssim\min(|\eta|^2,|\eta|^{-2})$. Thus
$$
 \theta_j\|T_j^+P_l z\|_2\lesssim\theta_l\|P_lz\|_2
 \begin{cases}
  2^{-(1+\eta_+)(j-l)},&l\le j,\\
  2^{-(2+\eta_-)(l-j)},&l>j .
 \end{cases}
 \tag{10}
$$
Only the upper frequency bound is used at $l=0$. Sum the shifts
on $\ell^2$, add the direct subset, and apply §5 on the singleton
$\{s\}$. This bounds the weighted first term by
$C E_{\gamma,\omega}(s)$ uniformly even if a gap vanishes.
The positive error matrix instead satisfies
$$
 \theta_j D_j(I)\le
 \sum_{l\le j}2^{-\eta_+(j-l)}\theta_l b_l(I)
 +\sum_{l>j}2^{-\eta_-(l-j)}\theta_l b_l(I).
 \tag{11}
$$
Its shift sum costs $C/\kappa$ by the geometric series, as in
eq:displacement-sum. This is a genuine loss for the positive matrix.
For example on $1\le l\le m$ put $\theta_l b_l=1$ and choose
$\theta_l=\omega_0 2^{\sigma l}$ there, with $\sigma=\kappa$
or $1-\kappa$, $0<\kappa\le1/8$. Use the capped weights below for
growth. At $m=\lfloor1/\kappa\rfloor$ at least half the output rows
contain at least $\lfloor m/2\rfloor$ entries of size at least $1/2$
from the corresponding side. This tests the matrix alone.

Write $A(I)=\|b(I)\|_{\gamma,\omega}+\|w\|_{X_{\gamma,\omega}(I)}$.
Using (9)–(11) and §5, including
$\omega_0\|P_0 q(s)\|_2\le E_{\gamma,\omega}(s)$, gives
$$
 A(I)\le C_0 E_{\gamma,\omega}(s)
    +C_0\kappa^{-1}(\delta_p+\mathcal I(q,I))A(I)
 \tag{12}
$$
with $C_0\ge1$ independent of the gaps. Every block supremum
preceded the sequence norm. No small mass has been assumed.

Set $h=\kappa/(4C_0)$. Require $\delta_p\le h$, sufficient uniformly
for the plane family if
$$
 E\le\min\left(\varepsilon_0,
           \frac{2h}{A_1+\sqrt{A_1^2+4h}}\right).
$$
For $p=0$ one may use $\sqrt h$ in the second slot. This is a
sufficient threshold for this proof. From either face $t_*$,
partition by increments $h$ of the continuous accumulated mass,
retaining the last remainder, merging a terminal plateau and using
one piece for zero mass. There are at most $1+\mathcal I(q,J)/h$
pieces, common to all indices. Recompute (9) on each piece $I_d$
with its own halves and its own direct subset. Keep the same weights.
At successive faces in the chosen direction,
$$
 E_{\gamma,\omega}(t_{d+1})\le A(I_d)
          \le 2C_0 E_{\gamma,\omega}(t_d).
$$
Each separate supremum on $J$ is bounded by the sum on the pieces.
The triangle inequality and geometric summation therefore give
$$
 \|b(J)\|_{\gamma,\omega}+\|w\|_{X_{\gamma,\omega}(J)}
 \le C e^{C\mathcal I(q,J)/\kappa} E_{\gamma,\omega}(t_*).
 \tag{13}
$$

For $\omega_l=2^{-\nu|l-k|}$, $0<\nu<1-\gamma$, the margin is
$\kappa=1-\gamma-\nu$. Cauchy–Schwarz on row $k$ of (11)
costs $C/\sqrt\kappa$. At $\nu=1/8$, $\kappa\ge1/8$, hence
$$
 \mu_k^\gamma\left(b_k(J)+\sup_J\|P_kw\|_2+D_k(J)\right)
 \lesssim e^{C\mathcal I(q,J)}
 \left(\sum_l2^{-|k-l|/4}\mu_l^{2r}\|q_l(t_*)\|_2^2\right)^{1/2}.
 \tag{14}
$$
More generally for $0<\sigma<1$ put $\nu_\pm=(\pm(\sigma-\gamma))_+$.
Then $\kappa\ge\min(\sigma,1-\sigma,1/4)$. If $\sigma\le\gamma$
take $\omega_l=2^{(\sigma-\gamma)l}$. Otherwise take
$\omega_l=2^{(\sigma-\gamma)(\min(l,K)-K)}$, multiply (13)
by $2^{(\sigma-\gamma)K}$ and use monotone convergence as $K\to\infty$.
Finite overlap and Plancherel give
$$
 \|b(J)\|_{\sigma,1}+\|w\|_{X_{\sigma,1}(J)}
 \lesssim_\sigma e^{C_\sigma\mathcal I(q,J)}\|q(t_*)\|_{H^{1+\sigma}}.
 \tag{15}
$$
The smallness hypothesis stays at order $r$ and may depend on $\sigma$.
The proof is uniform in the external weight cutoff, center and higher
norms on smooth exact graphs. A spatial truncation of a graph need
not be exact and would introduce extra residuals.

## Tests on exact graphs

The following checks concern (3)–(5). Take admissible purely spatial
planes, including the horizontal one for the second test. Let
$\lambda=2^k\to\infty$, $\rho$ a fixed nonzero real Schwartz function
with Fourier support in $|\xi|\le1/16$, and give the graph data
$F(0)=0$, $\partial_t F(0)=V=d f_\lambda$, $d>0$ small. Both choices
below have Fourier support in $|\xi|\le2\lambda$ and
$\|\widehat f_\lambda\|_1+\|\widehat f_\lambda\|_2\lesssim1$.

**Short existence for these tests.** Here is an elementary justification
without invoking a later existence theorem. Expand the solved equation
in amplitude $q=\sum_{m\ge1}d^m z_m$, with $z_1$ the flat evolution
of $(f_\lambda,0)$ and higher data zero. The analytic coefficients of
$A^i(q)-A^i(0)$ of degree $h\ge1$ cost $C^h$ on the uniform slope
ball by the rational formula for $H_q$ and eq:solved. Solve each higher
coefficient by the flat Duhamel formula. In the algebra
$\|z\|_{\mathcal A}=\|\widehat z\|_1+\|\widehat z\|_2$ the group is
isometric and the Fourier radius of $z_m$ is at most $2m\lambda$ by
convolution. For large fixed $R_0,R_1$ induction gives
$$
 \|z_m(t)\|_{\mathcal A}\le R_0 R_1^{m-1}m^{-2}(1+\lambda t)^{m-1}.
$$
Indeed for $h+1$ inputs of total degree $m$, the derivative costs
$2m\lambda$. Integrating $(1+\lambda s)^{m-h-1}$ costs, together
with this factor, at most $2(h+1)(1+\lambda t)^{m-1}$.
The convolution of $h+1$ copies of $(n^{-2})_{n\ge1}$ at $m$
is at most $C^h m^{-2}$ by splitting each binary sum at $m/2$.
After division by the claimed majorant the total cost is at most
$\sum_{h\ge1}2(h+1)(C'R_0/R_1)^h\le1$ for $R_1$ large. For $d<1/(4R_1)$
this gives convergence through every fixed spatial derivative on
$0\le t\le\lambda^{-1}$. The solved equation then gives smoothness
in time. It preserves $q=d_y F$ for $F=\int_0^t q_{\rm t}(s)\,ds$.
Thus these are exact graphs. The bounds in the algebra ensure the
timelike margin for small $d$. In both tests take the initial $H^r$
norm small and if necessary shorten to a positive closed interval to
keep $E$ within twice that norm and the mass arbitrarily small.
Continuity in higher Sobolev spaces also makes the block suprema
converge to their single-slice sizes in $\ell^1$ as the interval
shrinks, by summable majorants from Bernstein and eq:solved.

**A tilted return.** Fix $\ell=(0,\ell_1,0,0)$ with $\ell_1\ne0$.
Set $f_\lambda=\rho\cos(\lambda x_1)$ and $d\lambda^r\ll1$.
At time zero all $q_l$ annihilate the spatial coordinate vectors.
Consequently $Y_l$ fixes them and the Gram increments have only a
$00$ entry. Normalization leaves $e_i=\partial_i$, so $e_0=T$ on
this slice only. Put $D_\ell=\ell_1\partial_1$. Directly,
$$
 n^2=1-Q_p^{-1}V^2,\quad
 T=n^{-1}(\partial_t-V D_\ell),\quad
 a_q=a_0/n,\quad \partial_t q_{\rm t}=2V D_\ell V,\quad
 w_{ij}=w_{00}=0,\quad w_{0i}=a_0n^{-2}\partial_i V .
$$
One cannot differentiate the slice equality $e_i=\partial_i$
in time. Instead differentiate the frame product. On this slice
$\sum_l\|q_l\|_\infty\lesssim d$ and
$\sum_l\|\partial_t q_l\|_\infty\lesssim d\lambda$ by the displayed
equation and $\partial_t q_i^{\rm sp}=\partial_i V$. The quadratic time
component is $\partial_1(\ell_1 V^2)$, so its dyadic sum costs
$O(d^2\lambda)$ by the differentiated kernels up to $4\lambda$.
Hence
$$
 \partial_t e_a=-\ell^\sharp(\partial_t q)(\partial_a)+O(d^2\lambda),
 \qquad \partial_t a_q=-a_0 D_\ell V+O(d^2\lambda).
$$
Indeed in the product the linear sum is
$-\ell^\sharp\otimes q$, differentiating the remaining terms costs
$O(d^2\lambda)$, and the Gram corrections start at degree two.
Writing $\mathcal R_w=(\partial_t-\mathcal D)w$, the divergence of
the spatial column vanishes on this slice. The contributions from
the differentiated Hessian, the spatial part of $e_0$, the normal
factor $a_q$ and the column $e_i$ give
$$
 \begin{aligned}
 a_0^{-1}(\mathcal R_w)_{0i}
 &=2\partial_i(V D_\ell V)-V D_\ell\partial_i V
                -2(D_\ell V)\partial_i V+O_{L^2}(d^3\lambda^2)\\
 &=V D_\ell\partial_i V+O_{L^2}(d^3\lambda^2).
 \end{aligned}
$$
The errors use $\|\partial_x^bV\|_2+\|\partial_x^bV\|_\infty
\lesssim d\lambda^b$ for $0\le b\le2$. In particular
$$
 a_0^{-1}P_0(\mathcal R_w)_{01}
 =\tfrac12\ell_1 d^2(\rho\partial_{11}\rho-\lambda^2\rho^2)
    +O_{L^2}(d^3\lambda^2).
 \tag{16}
$$
The carrier at twice the frequency is removed and $P_0$ fixes the
remaining products. Thus the output has size comparable to
$d^2\lambda^2$ for this fixed tilt. At the face $D_0\simeq d\lambda$
and the differences $C$ in (1) cost $O(d)$ in supremum alone.
Keeping only that supremum in (3) would give $O(d^2\lambda)$ after
summation, which fails. The derivative term in (2) accommodates
(16). The bound (4) has further room since $E\simeq d\lambda^r$.

**Absolute differentiated error.** Take $p=0$ and
$f_\lambda=\rho(1+\lambda^{-r}\cos(\lambda x_1))$. Here
$E_0\simeq d$, $B(0)\lesssim d$. Again $e_i=\partial_i$ on
the slice, now with $n^2=1-V^2$ and $\partial_t q_{\rm t}=0$.
The differentiated frame product gives
$\|\partial_t e_i\|_\infty\lesssim d^2$ because
$\ell=0$, $\sum_l\|\partial_t q_l\|_\infty\lesssim d$ and
$\sum_l\|q_l\|_\infty\lesssim d$. Using the mixed entry
$w_{01}=n^{-2}\partial_1V$ on the slice,
$$
 \begin{aligned}
 (\mathcal R_w)_{11}
 &=\partial_t w_{11}-\partial_1 w_{01}
   =(n^{-1}-n^{-2})\partial_{11}V+O_{L^2}(d^3)\\
 &=\tfrac12 d^3\lambda^{2-r}\rho^3\cos(\lambda x_1)
   +O_{L^2}(d^3+d^5\lambda^{2-r}).
 \end{aligned}
$$
The remainder uses $\|\partial_x V\|_2+\|\partial_x V\|_\infty
\lesssim d$. On the two carrier balls $P_k$ has multiplier tending
uniformly to one. Hence $\mu_k^\gamma\|P_k\mathcal R_w(0)\|_2
\gtrsim d^3\lambda$ for small $d$ and large $\lambda$. In particular
the direct slice estimate
$$
 \|(\|P_j\mathcal R_w(0)\|_2)_j\|_{\gamma,1}
 \lesssim B(0)^2 E_{\gamma,1}(0)
$$
is false. This concerns the flat residual, distinct from the covariant
scalar source in §4. The time factor in (5) pays the derivative
on the short comparison.

## Remaining step

There is no unresolved estimate in parts 2–3 under the stated inputs.
For the strict bootstrap a first missing implication beyond this
argument, on a given smooth exact graph at $\gamma>2/3$, is
$$
 \mathcal I(q,J)\le1,\qquad
 \|q(t_*)\|_{H^r}\le c(\gamma)
 \quad\Longrightarrow\quad
 \sum_{j\ge0}\mu_j\|P_jq\|_{L^2_JL^\infty_x}^2
 \stackrel{?}{\le}\tfrac12 .
$$
The counting and observation estimates outlined in §1 require
separate proof. Neither this implication nor a result on the
unrestricted unweighted endpoint follows from (13).
