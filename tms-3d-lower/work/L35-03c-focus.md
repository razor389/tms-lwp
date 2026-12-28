# L35-03c · A radial test of uniform continuity in the interval norm

26 December 2026 · Supplement to [L35](L35.md) · Fresh review pending

## Statement

Fix $5/3\le a\le2$, $s=a+1$, $r=\min(a,7/4)$ and
$\Delta=r-5/3$. In physical coordinates $X=(\tau,z)$ let
$P=d_X\phi$ solve
$$
 \partial_\alpha\big(Q(P)^{-1/2}m^{\alpha\beta}P_\beta\big)=0,
 \qquad m=\operatorname{diag}(-1,1,1,1),\qquad Q(P)=1+m^{-1}(P,P).
$$
Use $d\tau,dz$ and positive component norms. Write $G=(\phi_1,\partial_z\phi_0)$,
$\lambda=2^j$, $w_j=\sqrt{1+j}$ and use the spatial blocks $P_j$ of
[L34](../tex/assembly.tex), including the ball. The data norm is
$$
 \|(\phi_0,\phi_1)\|_{\mathcal D_a}
 =\|\phi_0\|_{H^{a+1}}+\|\phi_1\|_{H^a}
      +1_{\{a=5/3\}} Z(G),\qquad
 Z(G)=\|(w_j2^{5j/3}\|P_jG\|_2)_j\|_{\ell^6}.
$$
On a common L34 slab $J=[-R/2,R/2]$ use
$$
 \mathcal I(V,K)=\sum_{l\ge0}2^l\|P_lV\|_{L^2_K L^\infty_z}^2,\qquad
 \mathcal M_a(V;J)^2=\sup_K\frac{\mathcal I(V,K)}{F_a(|K|)},
$$
$$
 F_a(h)=
 \begin{cases}
 h^{1/3}/(1+\log_2(1/h))& a=5/3,\\
 h^{2a-3}&5/3<a\le2 .
 \end{cases}
$$
The intervals are closed, $K\subset J$, $|K|>0$.

**Claim.** On arbitrarily small data balls about zero, with initial
margin $Q(G)\ge1/2$, there are two sequences of smooth data at distance
$O(\lambda^{-1})$ in $\mathcal D_a$ whose constructed slopes satisfy
$$
 \liminf_{j\to\infty}
       \mathcal M_a(P^{1,j}-P^{0,j};J)>0 .
 \tag{1}
$$
Below we suppress the sequence index $j$ and reserve $P_j$ for projection.
One can place the witnessing intervals next to any fixed nonzero
time in $J$ on either side of zero. Thus the uniform modulus fails
for this observation alone. A convergent data sequence is a
different hypothesis. The test uses only reviewed L31–34 inputs.

## Linear profile in each plane chart

Choose a real radial Schwartz function $\psi$ with smooth nonnegative
nonzero Fourier transform supported in a thin annulus around radius
one. There $m_*(\xi)=\chi(\xi)-\chi(2\xi)\ge1/2$ by continuity
and compactness of the sphere, also for a nonradial profile $\chi$.
Use the unitary Fourier transform and put
$$
 f(s',x)=(2\pi)^{-3/2}\int e^{\mathrm i x\cdot\xi}
          \frac{\sin(s'|\xi|)}{|\xi|}
          \widehat\psi(\xi)\,d\xi .
$$
This is a real flat wave with traces $(0,\psi)$. Its spatial
Sobolev norms and those of its first derivatives are uniformly
bounded at every fixed order by the annular support. Also
$$
 \|d_{s',x}f(s')\|_\infty\lesssim(1+|s'|)^{-1}.
 \tag{2}
$$
For $|s'|\le2$ use Fourier $L^1$. With $r_*=|x|\ge|s'|/2$
and $|s'|>2$, integration in $\omega\in\mathbb S^2$ against
$d\xi=\rho^2d\rho\,d\omega$ gives
$$
 f(s',x)=\frac{4\pi(2\pi)^{-3/2}}{r_*}
           \int_0^\infty\sin(s'\rho)\sin(r_*\rho)
                           \widehat\psi(\rho)\,d\rho .
$$
Differentiate in $s'$ or $r_*$. In the remaining region each
phase $\rho(x\cdot\omega\pm s')$ has radial derivative of
modulus at least $|s'|/2$. After one differentiation of the
wave, integrate by parts once in $\rho$ for both signs.
The amplitudes and their radial derivatives have bounded
integrals on the fixed annulus.

Take $0<c<1/4$ fixed and $c'=c+\lambda^{-1}$. For $d=c,c'$
set
$$
 p_d=(d,0,0,0),\qquad n_d=\sqrt{1-d^2},\qquad
 (t,x)=C_{p_d}X=(n_d\tau,z).
$$
Here $Q_{p_d}=n_d^2$, $D_{p_d}=I_3$, $\beta_{p_d}=0$ and
$dt\,dx=n_d\,d\tau\,dz$. All chart constants are uniform.
Fix a nonzero $\tau_*\in J$. The size bounds used to choose
$J$ below are independent of $\tau_*$. In both charts use the
same path
$$
 \begin{aligned}
 \delta_j&=\delta\,w_j^{-1_{\{a=5/3\}}},\qquad
 A=\delta_j\lambda^{3/2-a},\\
 F(t,x)&=\lambda^{-1}A f(\lambda(t-n_c\tau_*),\lambda x),
 \qquad V=d_{t,x}F .
 \end{aligned}                                                     \tag{3}
$$
In particular the time offset is fixed using $c$ for both
members. For every $0\le b\le a$, uniformly on $[-1,1]$,
$$
 \begin{aligned}
 \|V(t)\|_{H^b}+\|F(t)\|_{H^{b+1}}
       &\lesssim_b A\lambda^{b-3/2},\\
 \|\partial_x V(t)\|_2&\lesssim A\lambda^{-1/2},\qquad
 \|V(t)\|_\infty\lesssim\frac{A}{1+\lambda|t-n_c\tau_*|}.
 \end{aligned}                                                     \tag{4}
$$
Only a fixed number of blocks near $j$ meet the path.
In particular at equality $Z(V(t))\lesssim w_j A\lambda^{1/6}
=\delta$. Thus the smallness of
$B_{r-1}(V(t))$ in [L32](../tex/uniqueness.tex) eq:path-data
holds for sufficiently small $\delta$ depending on the fixed order.
For $\Delta>0$ that norm divides the order $r$ bound by
$\sqrt\Delta$. The path is $C^1$ with values in $H^\infty$
for each $j$. Its spatial trace is compatible on every slice.

## Passage to exact graphs

Let $q_d$ be the exact chart solution launched with slope $V(0)$
at $p_d$ by [L31](../tex/completion.tex). The path itself solves
the constant coefficient equation at zero perturbation. In the
notation of L32 eq:path-system,
$$
 \begin{aligned}
 H_w&=C_{p_d}(m+P_w\otimes P_w)^{-1}C_{p_d}^T,\qquad
 P_w=p_d+C_{p_d}^Tw,\quad H_0=m^{-1},\\
 \mathsf A_d^i(w)&=
 \begin{pmatrix}
 -2H_w^{0i}/H_w^{00}&-H_w^{ij}/H_w^{00}\\
 \delta_l^i&0
 \end{pmatrix},\\
 \partial_t V-\mathsf A_d^i(V)\partial_i V
      &=\big(\mathsf A_d^i(0)-\mathsf A_d^i(V)\big)\partial_i V .
 \end{aligned}
$$
The lower rows of the defect vanish by the mixed curls.
The signed first row is bounded in $L^2$ by
$C\|V\|_\infty\|\partial_xV\|_2$ since the coefficients are
uniformly smooth in the small chart ball. The margin is
at least $3Q_{p_d}/4$ there and for $q_d$ by L31.
On each closed half use L32 Lemma 4, eq:path-fixed, in
$L^2$ with $B_{r-1}$ and unit duration. Its hypotheses were
checked in (4). For either time direction it gives
$$
 \sup_{|t|\le1}\|q_d(t)-V(t)\|_2
 \lesssim A^2\lambda^{-1/2}
  \int_{-1}^1\frac{dt}{1+\lambda|t-n_c\tau_*|}
 \lesssim A^2\lambda^{-3/2}\log(2+\lambda).
 \tag{5}
$$
The integration is in chart time. No data derivative of a
solution map enters. Returning to physical slopes
$\widetilde P^{\,d}=p_d+C_{p_d}^Tq_d\circ C_{p_d}$ and using
Bernstein only on the indicated output gives
$$
 \sup_{\tau\in J}\|P_j(\widetilde P^{\,d}-p_d-
             C_{p_d}^TV\circ C_{p_d})(\tau)\|_\infty
 \lesssim A^2\log(2+\lambda)=o(A).
 \tag{6}
$$
Indeed $A\lesssim\delta\lambda^{-1/6}$. The decay in (2)
is essential in this estimate.

## Physical data and the projected difference

Choose $\eta$ smooth, supported in $B_4(0)$, equal to one
on $B_3(0)$, $0\le\eta\le1$. Take the two physical data
$$
 \phi_0^d(z)=F(0,z),\qquad
 \phi_1^d(z)=d\eta(z)+n_d V_{\rm t}(0,z),\qquad d=c,c'.
 \tag{7}
$$
Only the constant part of the velocity needs a cutoff.
The heights and spatial rows coincide. The two time rows
differ by $\lambda^{-1}\eta+(n_{c'}-n_c)V_{\rm t}(0)$.
Since $|n_{c'}-n_c|\lesssim\lambda^{-1}$, (4) and the weight
bound give
$$
 \|(\phi_0^d,\phi_1^d)\|_{\mathcal D_a}\lesssim_a c+\delta+\lambda^{-1},
 \qquad \|(\phi_0^{c'}-\phi_0^c,\phi_1^{c'}-\phi_1^c)\|_{\mathcal D_a}
       \lesssim_a (1+\delta)\lambda^{-1}.
$$
The $Z$ cost of the fixed cutoff is finite by its $H^2$ norm.
The initial margin is at least $1-|\phi_1^d|^2\ge1/2$ after
fixing $c,\delta$ small and taking $j$ large. These estimates
allow an arbitrary small ball at zero and a common dyadic
radius from L34 before fixing $\tau_*$. The full solutions
$P^{\,d}$ of L34 are smooth for these data by the local smooth
construction in L31–32 applied in the L34 cells.

The data agree with those of $\widetilde P^{\,d}$ on $B_3$.
By [L33](../tex/local.tex) Lemma 7 the slopes agree on
$B_{3-|\tau|}$ throughout $J$. The hypotheses follow also
from local smoothness and the margins. Both sets of slopes
have uniform global $L^\infty$ bounds there by L31 and L34,
including the plane constants. As $R\le1/2$, on $B_1$ the
effect on $P_j$ of replacing $P^{\,d}$ by $\widetilde P^{\,d}$
is $O_N(\lambda^{-N})$ for every $N$, by the Schwartz kernel
tail beyond distance one. This is $o(A)$. The positive index
$j$ kills the constant. The indices $0,1$ of the two solutions
in (1) now correspond to $c,c'$.

Define
$$
 D(v)=(2\pi)^{-3/2}\int m_*(\xi)\cos(v|\xi|)
                                      \widehat\psi(\xi)\,d\xi .
$$
For $\tau=\tau_*+h'/\lambda$ the projected time component
of $C_{p_d}^T V\circ C_{p_d}$ at $z=0$ is exactly
$A n_dD(n_d h'+\lambda(n_d-n_c)\tau_*)$. Thus by (6),
uniformly for bounded $h'$ with $\tau\in J$,
$$
 A^{-1}P_j(P^{\,c'}_{\rm t}-P^{\,c}_{\rm t})(\tau,0)
 \longrightarrow n_c\big(D(n_c h'-c\tau_*/n_c)-D(n_c h')\big).
 \tag{8}
$$
Here $\lambda(n_{c'}-n_c)\to-c/n_c$, and the integrands for
$D$ are dominated by $|m_*\widehat\psi|$. At $h'=0$ the
limit is strictly negative. Indeed $\cos(v|\xi|)<1$ off
a null set when $v\ne0$, and $m_*\widehat\psi$ is nonnegative
and positive on a set of positive measure. Fix $\kappa>0$
so the modulus of the limit has a positive lower bound for
$|h'|\le\kappa$. Take $K_j$ of length $\kappa/\lambda$ from
$\tau_*$ toward zero. The indicated single block gives
$$
 \mathcal I(P^{\,c'}-P^{\,c},K_j)
 \gtrsim_{c,\tau_*,\psi}\lambda |K_j| A^2
 \gtrsim_{c,\tau_*,\psi,a}\delta^2 F_a(|K_j|).
 \tag{9}
$$
At $a=5/3$, $A^2=\delta^2\lambda^{-1/3}/(1+j)$,
and at $a=2$, $A^2=\delta^2\lambda^{-1}$. This proves (1).

## Scope

The unsupported strengthening of (L35.2) is a single modulus
on a bounded data ball,
$$
 \mathcal M_a(P^1-P^0;J)\le
 \omega\big(\|(\phi_0^1-\phi_0^0,\phi_1^1-\phi_1^0)\|_{\mathcal D_a}\big),
 \qquad \omega(h)\longrightarrow0\quad(h\downarrow0).
$$
Equations (7)–(9) refute it for $5/3\le a\le2$. The family
moves a full block out to arbitrarily high frequencies. Uniform
tails along a convergent sequence remain compatible with (9).
For $a>2$ the high frequency factor in [the flow draft](../tex/flow.tex)
eq:fl-split instead decays at a fixed data bound. No conclusion
about unrestricted $s=8/3$ follows. The example uses an ordinary
flat wave only as a path with the integrated defect (5).
The final comparisons and the lower bound concern exact graphs.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L35.md) | (L35.2) | F004FA6B44B4 |
| [Conventions](../notes/notation.md) | Chart, blocks and measures | F19C3033D2F3 |
| [L31](../tex/completion.tex) | Lemma 1, eq:lim-chart, eq:lim-regularity | 7E3A111AEA50 |
| [L32](../tex/uniqueness.tex) | §1, eq:path-system, eq:path-data and §6 Lemma 4, eq:path-fixed | 6963A4D21C4D |
| [L33](../tex/local.tex) | Lemma 7, propagation of equality | 3336B178A42D |
| [L34](../tex/assembly.tex) | Lemmas 1–3, eq:asm-pull, eq:asm-solution | A0A8C1491A0F |
| [L35 draft](../tex/flow.tex) | §1 eq:fl-mass and §6.2 eq:fl-split for scope only | 7D2DE3FFE08C |
