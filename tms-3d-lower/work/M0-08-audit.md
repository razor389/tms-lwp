# M0-08 · Independent test of the Jacobi pairing

24 December 2026 · [M0.A and C](M0.md) · [L7](L7.md) · [Conventions](../notes/notation.md)

**Verdict.** (M0.3) is supported even with absolute values in the
integrand, conditionally on small slope and bounded mass of the
given smooth exact graph. The time factor $h^{2\gamma-1}$ below
is sharp. The unrestricted bound (M0.1) remains separate.
I derived (1)–(4) before reading the proposed proof.

## Hypotheses

Use $y=C_p X$, renamed $(t,x)$, in the original graph foliation,
$|p|\le A_1$, $Q_p\ge q_1>0$, $Q(p+C_p^Tq)\ge Q_p/2$.
Assume $q=dF\in C(J,H^\infty)$ solves the minimal graph equation,
$0<|J|\le1$, $2/3\le\gamma\le3/4$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ and
$\mathcal I(J)=\int_J\sum_l\mu_l\|P_lq(t)\|_\infty^2\,dt\le1$.
Let $K\subseteq J$ be any closed interval of length $h>0$.
Write $\Theta=a_q\partial q$,
$\mathcal V=H_q^{\alpha\mu}H_q^{\beta\nu}\Theta_{\alpha\beta}
\Theta_{\mu\nu}$ and $|\Theta|$ for the positive component norm.
We have $|\mathcal V|\lesssim|\Theta|^2$ in this chart.
Use $dx,dt$ in the norms.

For a smooth scalar $Z$ with spatial $\dot H^1$ representative
in $L^6$ let $G=dZ$ be locally $C^1$ through both faces, with
$$
 \mathcal E_K(G)=\sup_K\|G(t)\|_2+
  \|(\mathbf D^\alpha G_\alpha,dG)\|_{L^1_KL^2_x}<\infty.
$$
Spatial decay to zero also suffices for the low frequency argument.
Use $b_l(K)$, $D_j(K)$ of [L6-04 (2)](L6-04-result.md),
$c_j=\mu_j^\gamma D_j(K)$ and $H=H_\gamma(K)$ of
[L2-04 (1)](L2-04-result.md). Thus $\|c\|_2\lesssim H$
by [L0-04 (8)](L0-04-result.md). All constants and smallness
thresholds below are uniform through the stated endpoints in
$\gamma$, both time directions, lengths, frequency truncations,
planes and higher graph norms. They can depend on the plane
bounds, fixed cutoffs, profiles, $C_0\ge2$ and the finite set of
mixed exponents below.

## Three separate frequency grids

At $\lambda=2^j\ge2$ choose the largest dyadic
$M\le\min(\lambda,(\lambda^2/h)^{1/3})$, $M=2^k$.
For $I\subseteq K$ put
$\Lambda_k=\sum_l\min(M,\mu_l)\|P_lq(t)\|_\infty$ and
$$
 A(I)=M^2|I|/\lambda,\qquad
 B_*(I)=(\lambda/M)\mathcal J_k(I),\qquad
 \mathcal J_k(I)=\int_I\Lambda_k^2/M\,dt .
$$
By [L0-04 (2)](L0-04-result.md), $\mathcal J_k\lesssim\mathcal I$.
Cut $K$ from either face at fixed small increments of
$A+B_*+\mathcal I$. Since $D^2=A B_*$ and
$M(1+M|I|)\le2\lambda$ on each piece, all L6 budgets hold.
Continuity gives an interior $t_*$ with
$|I|\Lambda_k(t_*)^2\le 2M\mathcal J_k(I)$.
Keep that anchor for both signs on the piece and all restrictions.
If $\lambda h\ge1$ both $A(K), B_*(K)\lesssim(\lambda h)^{1/3}$.
Otherwise $M=\lambda$ and both are bounded.
Thus $N_j\lesssim1+(\lambda h)^{1/3}$.

Write $\|Y\|_{v}=\|Y\|_{L^{1/v}_K L^{1/(1/2-v)}_x}$ in this
calculation only, $0<v<1/2$. Take $v$ in
$\{7,8,9\}/28$ on $\Theta$, in $\{11,12,13\}/28$ on $Z$.
The ordinary time estimate in L6-04 (1)–(2) on each piece costs
$\lambda^{2v}\min(1,(\lambda |I|)^v)$ times the input, for
$P_j\Theta$ or $P_jG$. Bound each input by its value on $K$.
Adding the $1/v$ powers replaces the minimum by
$$
 \min(N_j,\lambda h)^v
 \lesssim(\lambda h)^{v/3}\min(1,(\lambda h)^{2v/3}).
$$
Only the spatial outputs are projected. Recover $P_j Z$ by the
spatial gradient and the multipliers $-\mathrm i\xi_i/|\xi|^2$
times a smooth enlargement of the annulus, with kernel norm
$O(\lambda^{-1})$ in $L^1_x$. Consequently
$$
 \begin{aligned}
 \|P_j\Theta\|_v&\lesssim
 h^{v/3+\gamma-2/3}\lambda^{(7v-2)/3}c_j,\\
 \|P_j Z\|_v&\lesssim
 h^{v/3}\lambda^{(7v-3)/3}\mathcal E_K(G).
 \end{aligned}                                                    \tag{1}
$$
The first line uses
$\lambda^{2/3-\gamma}\min(1,(\lambda h)^{2v/3})\le h^{\gamma-2/3}$
since $2v/3\ge1/6>1/12\ge\gamma-2/3$.

These lines include $j=0$. L6 bounds the $\Theta$ ball with
factor $h^v$. Telescope $P_0 Z$ into annuli
$\chi(2^{-m}D_x)-\chi(2^{1-m}D_x)$, $m\le0$.
Each costs $C2^{m(3v-1)}\|\nabla_x Z(t)\|_2$ in the spatial norm
by annular inversion and Bernstein. Here $3v>1$.
The omitted cutoff tends to zero as $m\to-\infty$ by the
$L^6\to L^\infty$ factor $C2^{m/2}$, or by dominated convergence
in its kernel if $Z(t,x)\to0$ at infinity. The representative matters.
Adding an arbitrary constant leaves $dZ$ unchanged and can make
$\||\Theta|^2 Z\|_{L^1_K L^2_x}$ arbitrarily large when
$\Theta\not\equiv0$.

## Summing through the endpoint

For the indices $(j,l,m)$ of $\Theta,\Theta,Z$ start with
$(v_1,v_2,v_3)=(8,8,12)/28$. Subtract $1/28$ from $v$ at the
largest index and add it at the smallest, ordering ties by slot.
The time reciprocals sum to one and the spatial reciprocals to
$1/2$. Thus (1) and Hölder give, with
$s_*=\max(j,l,m)-\min(j,l,m)$,
$$
 \|\,|P_j\Theta|\,|P_l\Theta|\,|P_m Z|\,\|_{L^1_KL^2_x}
 \lesssim h^{2\gamma-1}2^{-s_*/12} c_j c_l\,\mathcal E_K(G).
                                                                    \tag{2}
$$
This uses independent admissible partitions for the three estimates.
There is no multiplication of counts on a common refinement.
Without the transfer of reciprocals the powers at $\gamma=2/3$
give no decay in $m$. Even one pair of nonzero $c_j,c_l$
leaves that absolute majorant divergent.

Summing $m$ in (2) costs
$C(1+|j-l|)2^{-|j-l|/12}$ by separating the interval between
$j,l$ from its two tails. The remaining convolution costs
$C\|c\|_2^2$ by Cauchy–Schwarz and summability.
Finite partial sums converge to the fields on each smooth slice
by the approximate identity, so Fatou gives
$$
 \|\mathcal V Z\|_{L^1_KL^2_x}
 \lesssim\||\Theta|^2 Z\|_{L^1_K L^2_x}
 \lesssim h^{2\gamma-1}H^2\mathcal E_K(dZ).                     \tag{3}
$$
All product outputs are covered, including the ball.
Bounded coefficients in the contraction cost their suprema.
No flux or angular gain enters (3).

## Forced and homogeneous fields

Suppose $(\square_{\mathbf g}+\mathcal V)Z=F_Z$ with
$f_*=\|F_Z\|_{L^1_KL^2_x}<\infty$. Write $U=\sup_K\|dZ(t)\|_2$.
Initially take $U<\infty$. For finiteness of the potential source use
$\|P_0Z\|_\infty+\|(1-P_0)Z\|_2\lesssim\|\nabla_x Z\|_2$ by the
same low annuli and Plancherel. The smooth graph has bounded
$\|\Theta\|_4^2+\|\Theta\|_\infty^2$. Thus
$\mathcal E_K(dZ)\le U+f_*+\|\mathcal V Z\|_{L^1_KL^2_x}$ is finite,
since $dG=0$ and $\mathbf D^\alpha G_\alpha=F_Z-\mathcal V Z$.
By [L2-04 (10)](L2-04-result.md), $H\lesssim e^{C\mathcal I(K)}E$
from either face of $K$. Fix $\varepsilon$ sufficiently small first
for L6 and L2, then for absorption in (3) and in L6-04 (10).

Using $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$ and
$|e_0(Z)|\lesssim|dZ|$ gives
$$
 \begin{aligned}
 \||\Theta|^2 Z\|_{L^1_KL^2_x}
 &\lesssim h^{2\gamma-1}H^2(U+f_*),\\
 \int_{K\times\mathbb R^3}|\mathcal V Z\,e_0(Z)|\,dV_{\mathbf g}
 &\lesssim h^{2\gamma-1}H^2 U(U+f_*),\\
 U&\lesssim \|dZ(s)\|_2+f_*,\qquad s\in K .
 \end{aligned}                                                    \tag{4}
$$
Insert the first bound into the current estimate
$U\lesssim e^{C\mathcal I(K)}(\|dZ(s)\|_2+f_*+
\|\mathcal V Z\|_{L^1_KL^2_x})$ for the last line.
Setting $F_Z=0$ proves (M0.3) since $H_\gamma(K)\le H_\gamma(J)$.

Finiteness of $U$ can start from one finite-energy face $s$
with the stated spatial representative. Set $W=Z-Z(s,\cdot)$,
$t=s\pm r$ and integrate
$\varrho_q\mathfrak j^0+|W|^2$ using
[L1-01 (C1)–(C4)](L1-01-current.md) for $G=dZ$ on
$|x|\le R+c(h-r)$ up to the opposite face.
The spatial boundary term is $\le0$ for large $c$ since
$|\mathfrak j^i|\lesssim\mathfrak j^0$ in either direction.
The interior derivative of this integral $Y_R$ costs
$$
 C_q Y_R+C\sqrt{Y_R}
  \big(\|F_Z(t)\|_2+\|\mathcal V(t)Z(s)\|_2\big).
$$
Here $C_q$ may depend on smooth norms for finiteness alone.

Use $|\partial_t W|\le|G|$ and the previous frequency split at $s$.
Integrate for $\sqrt{Y_R+1}$ and send $R\to\infty$.
This bounds both $U$ and $\sup_K\|W(t)\|_2$. The omitted low cutoff
on $W$ tends to zero by $L^2$ Bernstein, so the representative
argument also applies at the other times.

For a smooth cutoff $\zeta$ with bounded derivatives and uniformly
compact spatial support, (4) applies to $\zeta Z$ with source
$$
 \zeta F_Z+2H_q(d\zeta,dZ)+(\square_{\mathbf g}\zeta)Z .
$$
These terms are finite by the same split of $Z$ and fixed support.
The cutoff costs remain in this formula. This gives no comparison
theorem on different rough metrics.

## A short exact example for the time power

Fix any admissible plane. Choose a nonzero real Schwartz function
$f_0$ with Fourier support in a fixed annulus, $f_1=\kappa\Delta f_0$
for small fixed $\kappa>0$, and let $f$ solve the flat wave equation
with these data at zero. For amplitude $a\downarrow0$ use the
fixed-frequency construction in [M0-05 (R9)](M0-05-audit.md).
It gives exact minimal graphs $q_a=dF_a$ on $[0,1]$ with
$q_a=a\,df+O(a^2)$ in $C^1_t H^4_x$.
Indeed the series bounds [M0-03 (6)–(7)](M0-03-result.md) use
only fixed upper support here. The degree-$n$ nonlinear source costs
$C a^2 2^{-n/2}$ in the algebra norm and has support $O(n)$.
Multiplication by $(1+n)^5$ is summable. Integration by the flat
group then the time equation give the stated error.

The normal component of an ambient translation is a homogeneous
Jacobi field. Write $X_\beta$ for the tangent columns of the
immersion and put $z=\bar m(\nu,A)$ for constant $A$.
Differentiating the normal gives
$\partial_\alpha z=-\Theta_\alpha{}^\beta\bar m(X_\beta,A)$.
Its divergence equals $-\mathcal V z$ by Codazzi, vanishing mean
curvature and $\mathbf D_\alpha X_\beta=\Theta_{\alpha\beta}\nu$
with the flat ambient derivative on the ambient index.
Take $A=-\mathcal E_0\partial_t$ tangent to the background
plane in the normalized chart. By [L0-01 (G1)](L0-01-geometry.md)
$\mathcal E_{q_a}\partial_t=\mathcal E_0\partial_t+
q_a(\partial_t)(0,1)$, so $z=a_{q_a}q_a(\partial_t)$. Then
$$
 Z_a=z/a\longrightarrow Q_p^{-1/2}\partial_t f,\qquad
 a^{-2}\mathcal V[q_a]\longrightarrow
 Q_p^{-1}\mathcal Q_f,\qquad \mathcal Q_f=\partial^2 f:_m\partial^2 f .
$$
The first convergence holds in $C^1_tH^4_x$ and the second in
$C_tL^2_x$ by the smooth coefficients and the stated error.
The fields decay spatially. At zero the sign of the integral is
fixed by
$$
 \int_{\mathbb R^3}\mathcal Q_f\,\partial_t f\,\partial_t^2 f\,dx
 =\kappa\!\int_{\mathbb R^3}
 \big((\Delta f_0)^2+|\partial_x^2 f_0|^2
       -2\kappa^2|\nabla_x\Delta f_0|^2\big)(\Delta f_0)^2\,dx>0 .
$$
Continuity keeps this integral positive on $[0,c]$ for fixed $c>0$.

Take dyadic $\lambda\to\infty$, $a=\lambda^{-1}$ and $K=J=[0,c/\lambda]$.
The graph height and the Jacobi scalar
$$
 \widehat F(t,x)=\lambda^{-1}F_a(\lambda t,\lambda x),\qquad
 \widehat Z(t,x)=\lambda^{1/2}Z_a(\lambda t,\lambda x)
$$
solve the respective equations after scaling.

In particular $\widehat q=q_a(\lambda t,\lambda x)$ and
$\widehat{\mathcal V}=\lambda^2\mathcal V[q_a]\!(\lambda t,\lambda x)$.
They obey the timelike margin, $E\lesssim a\lambda^{\gamma-1/2}=o(1)$,
$\mathcal I(K)\lesssim a^2$ and $\sup_K\|d\widehat Z\|_2\lesssim1$.
For the mass, below $\lambda$ use the uniform bound $Ca$ on each
slope block and sum $\mu_l$. Above $\lambda$ the fixed $H^4$ bound
in unscaled coordinates gives $Ca(\mu_l/\lambda)^{-5/2}$ by Bernstein.
Integrating over length $c/\lambda$ proves the claim.
Thus $H_\gamma(K)\lesssim a\lambda^{\gamma-1/2}$ by L2.

After the substitution $(t',x')=(\lambda t,\lambda x)$ the
four powers of $\lambda$ from the three factors cancel the
Jacobian. The scaled density tends uniformly to one and the
L0 frame to the identity by $E=o(1)$. Dividing the signed pairing
by $a^2$ therefore gives the positive limit
$Q_p^{-2}\int_0^c\int\mathcal Q_f\,\partial_t f\,\partial_t^2 f\,dx'\,dt'$.
The integrands converge in $L^1$ by the $L^2,L^\infty,L^2$
convergences on the fixed slab. Thus any uniform replacement of
$h^{2\gamma-1}$ by $o(h^{2\gamma-1})$ in (4) fails, already for
homogeneous fields. The same applies to (3) since
$\mathcal E_K(d\widehat Z)\lesssim1$ by (4).

## Review of the two proofs

I checked [M0-07 (F1)–(F4)](M0-07-forcing.md) and
[M0-09 (1)–(4)](M0-09-result.md). The estimates above require
only $\mathcal I(K)\le1$ when L2 and L6 are applied on $K$
itself. They extend to any pair of components of
$w,\Theta,\Theta(\cdot,e_b),\partial q$,
since each enjoys the same bound in (1).
In M0-07 the transfer of $1/84$ works across $y=1$ because the
slopes of $\partial_a\log_2 W_{r,a}$ as a function of $\log_2 y$
are at least $7/3$ on both sides. The gain is $1/36$ in its
exponent. M0-09 gets $1/12$ by (2). Its spatial Sobolev proof
also covers the limiting spatial exponent six in M0-07.
The two uses of Cauchy–Schwarz give
$\|Z\|_6^6\lesssim\|Z\|_6^{9/2}\|\partial_xZ\|_2^{3/2}$,
and the derivative of the cutoff costs the $L^6$ tail.

For the vertical variable, [L0-01 (G1)–(G3)](L0-01-geometry.md)
give $\varrho_q a_q^2=a_q/\sqrt{Q_p}$ and
$\|d a_q\|_3+\|d(a_q^{-1})\|_3\lesssim (|p|+E) E$,
using the solved time component. The translation above in the
vertical direction gives $(\square_{\mathbf g}+\mathcal V)a_q=0$.
Expanding $a_q(\square_{\mathbf g}+\mathcal V)(a_q v)$
therefore leaves $a_q^2\square_{\mathbf g}v+
2a_q H_q(d a_q,dv)$, the stated weighted divergence.
Hölder with exponents three and six verifies both directions of
the energy equivalence on the chosen representative.
This also checks the sign of the forcing and its conversion in
M0-09. The argument uses no estimate for $\mathcal V$ alone.

## Inputs

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Chart, spatial projections and volume | F19C3033D2F3 |
| [Parent conventions](../../notes/notation.md) | Upward normal and Codazzi | CC6E497A2751 |
| [M0](M0.md) | A, C | BABAB7C2EDEA |
| [L7](L7.md) | Hypotheses and interval budgets | B359D4E548DC |
| [Geometry](L0-01-geometry.md) | (G1)–(G3) | C4F7A45D3F07 |
| [Frame](L0-04-result.md) | (1), (2), (8) | D3AA92EC7352 |
| [Current](L1-01-current.md) | (C1)–(C5) | 5E965E162F25 |
| [Propagation](L2-04-result.md) | (1), (9)–(10) | D13B131FD99B |
| [Observation](L6-04-result.md) | (1)–(2), (10), (18) and the ball | 314073B00788 |
| [Small graphs](M0-03-result.md) | (6)–(7) | 10908E1049C2 |
| [Exact expansion](M0-05-audit.md) | (R9)–(R10) | 3077C3DD93FF |
| [Count](L7-04-result.md) | (3)–(6) | 8BC8E2A85622 |
| [Independent proof](M0-07-forcing.md) | (F1)–(F4) | 08701EE1F897 |
| [Synthesis](M0-09-result.md) | (1)–(4), conjugation and boundary | 7400816B4E6F |
