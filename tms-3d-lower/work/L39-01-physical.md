# L39-01 · Physical stability by grouping compatible traces

26 December 2026 · [Card](L39.md) · [Conventions](../notes/notation.md)
· [Common plane](L38-04-result.md)

**Calculation for review.** Under L35 eq:fl-data with common
$M,q_0,r$, put $\rho=r-3/2$, $\gamma=r-1$, $\Delta=r-5/3$,
$W=\phi^1-\phi^0$, $V_*=G^1-G^0$. Take the L35 solutions.
There is a dyadic $R=2^{-k}>0$ depending only on these bounds
and the fixed profiles such that on $J=[-R/2,R/2]$,
$$
 \begin{aligned}
 \|d_X W\|_{Y_\gamma[J]}&\le C\|V_*\|_{Y_\gamma},\\
 \|d_X W\|_{X_a(J)}&\le C(a^{-1}+(2/3-a)^{-1})\|V_*\|_{H^a}
                  &&(\Delta=0,\ 0<a<2/3).
 \end{aligned}                                                       \tag{1}
$$
Here $X_b$ is the $\ell^2$ norm of $x_j^b=2^{bj}\sup_J\|P_j\cdot\|_2$
and $Y_b[J]$ adds $\|(w_j x_j^b)_j\|_6$ at $\Delta=0$,
$w_j=\sqrt{1+j}$. A single slice gives $Y_b$.
All projections are spatial and include $j=0$. Norms use positive
$d\tau,dz$ in physical coordinates $X=(\tau,z)$. The constant
$C$ allows $M,q_0,r$ and the profiles, uniformly in higher norms
and placement. Restriction gives the same estimates on smaller
slabs. The second line retains the weight on each background.
Section 5 also transfers the grouped input of L38-04.

## 1. Mixed norms and the failed step

At one input frequency first use mixed Hölder on the partition,
placing cutoffs in $L^\infty_{\tau,z}$ and each field in
$L^\infty_\tau L^2_z$. Bounded spatial overlap gives
$$
 \left\|\sum_i\zeta_i U_i\right\|_{L^\infty_\tau L^2_z}
 \lesssim \left(\sum_i\|U_i\|_{L^\infty_\tau L^2_z}^2\right)^{1/2}.
$$
Apply the output projection **after** this sum. At equality,
writing $A_{li}=w_l x_l^\gamma(U_i)$, Minkowski gives
$\|A\|_{\ell_l^6\ell_i^2}\le\|A\|_{\ell_i^2\ell_l^6}$.
Applying L38 separately in every cell would require the reverse
estimate on the inputs to this argument. For $N$ cells the reverse
cost is at most $N^{1/3}$ by Hölder in $i$ and
$\ell_i^2\subset\ell_i^6$ at each $l$. Section 6 forces this cost.
We use a bounded number of common-plane comparisons.

First reduce to $\|V_*\|_\infty\le\tau_0$ with $\tau_0>0$ a
fixed small slope tolerance. Splitting the Fourier integral at
$\Lambda$ bounds the supremum by
$C(\Lambda^{3/2}\|V_*\|_2+\Lambda^{-\rho}\|V_*\|_{\dot H^r})$.
Thus
$$
 \|V_*\|_\infty\le C(2M+1)^{3/(2r)}\|V_*\|_2^{\rho/r}.
$$
If the tolerance fails, $\|V_*\|_2$ has a positive lower bound.
L35 eq:fl-flow and eq:fl-equality give
$\|d_X\phi^\nu\|_{Y_r[J]}\lesssim (1+R^{-r})M$ at the fixed
radius, for $\nu=0,1$. This proves (1) in this case. Only the
individual upper norms at order $r$ have been used.

## 2. A common plane and a compatible localization operator

Use $\sigma=\tau/R$, $y=z/R$, $V^\nu(y)=G^\nu(Ry)$ and
$h^\nu(y)=R^{-1}\phi_0^\nu(Ry)$. For $i\in\mathbb Z^3$ choose
$$
 p_i=\begin{cases}
 0& |G^0(Ri)|\le\tau_0,\\
 G^0(Ri)& |G^0(Ri)|>\tau_0.
 \end{cases}
$$
These planes satisfy $|p_i|\le C(M+1)$ and
$Q_{p_i}\ge\min(q_0,1)$. Group indices in sets $D$ on which
$p_i=p_D$ is fixed, with distinct centers separated by at least
$20$ within a group. All nonzero planes will be singletons.
Write $B_i=B_8(i)$, $\langle h\rangle_i=|B_i|^{-1}\int_{B_i}h$,
$\eta_i=\eta(y-i)$ for a smooth cutoff supported in $B_8$ and
one on $B_4$. Define
$$
 \begin{aligned}
 H_D^\nu&=h^\nu-p_{D,\rm sp}\cdot y,\\
 f^\nu_{D,0}&=\sum_{i\in D}\eta_i(H_D^\nu-\langle H_D^\nu\rangle_i),
 &f^\nu_{D,1}&=\sum_{i\in D}\eta_i(V^\nu_{\rm t}-p_{D,\rm t}),\\
 E_D^\nu&=(f^\nu_{D,1},\partial_y f^\nu_{D,0}).
 \end{aligned}                                                       \tag{2}
$$
The full slope is $V^\nu$ on $B_4(i)$ at launch for $i\in D$.
On each such ball the change of height is a constant. Write
$\mathcal L_D V$ for this slope cutoff at $p=0$ for a compatible
$V=(v,\partial_y h)$. In particular
$E_D^1-E_D^0=\mathcal L_D(V^1-V^0)$, with no sampled difference.

For a list $F_D$ let
$d_l^b(F)=(\sum_D x_l^b(F_D)^2)^{1/2}$, using one slice on
traces. Uniformly for $0\le b\le7/4$,
$$
 \begin{aligned}
 d_l^b((\mathcal L_D V)_D)&\lesssim
       \sum_{n\ge0} K_b(l-n)x_n^b(V),\\
 K_b(e)&=2^{-(2-b)e_+-(1+b)(-e)_+}.
 \end{aligned}                                                       \tag{3}
$$
Indeed for $V_n=P_n V$ the sum of squared local $L^2$ norms
is bounded by overlap. Poincaré on $B_i$ controls the primitive
minus its mean by the spatial row. This bounds the output in
$\ell_D^2L^2_y$ by $C\|V_n\|_2$ since the supports inside each
group are disjoint. Applying two spatial derivatives before
projection costs $C2^{2n}$ by the product rule and Bernstein,
giving the claimed decay for $l>n$ by annular inversion.
For $n>l$, each component of $V_n$ is a divergence of a vector
with multiplier $-\mathrm i\xi/|\xi|^2$ and $L^2$ norm at most
$2^{1-n}\|V_n\|_2$. Move the derivative onto the output or
$\eta_i$ to get cost $C2^{l-n}\|V_n\|_2$. The spatial primitive
has multiplier $-\mathrm i\xi\cdot/|\xi|^2$ on the spatial row.
For the term with $\partial_y\eta_i$, subtracting its mean costs
at most twice its $L^2(B_i)$ norm, so this term costs
$C2^{-n}\|V_n\|_2$. This includes $l=0$. For $n=0$ only the
Poincaré and derivative bounds were needed.

Young applies to (3) in $\ell_l^2$ and, after inserting
$w_l/w_n\le w_{|l-n|}$, in $\ell_l^6$. The constants are
uniform in $b$. The argument passes from finite lists and
finite frequency sums by the displayed bounds, local convergence
of the mean-subtracted primitives and the summable tails.
In particular the factor order is $\ell_l^6\ell_D^2$.

## 3. Uniformly many admissible launches

Split $V^\nu=V^\nu_0+V^\nu_>$ at the scaled ball with
$V^\nu_>=\sum_{n\ge1}P_n V^\nu$.
For $n\ge1$, $P_n V^\nu=(P_{k+n}G^\nu)(R\,\cdot)$.
Consequently (3) applied to $V^\nu_>$ gives
$$
 \|d^r((\mathcal L_D V^\nu_>)_D)\|_2
 +\mathbf1_{\{\Delta=0\}}\|w\,d^r((\mathcal L_D V^\nu_>)_D)\|_6
 \lesssim R^\rho M .                                                \tag{4}
$$
Here one may sum (3) directly on the input terms $n\ge1$,
using $w_n\le w_{k+n}$. This bound holds for every grouping.
For the ball $V^\nu_0=(\mathsf S_kG^\nu)(R\,\cdot)$,
$$
 \|V^\nu-V^\nu_0\|_\infty+
 \sum_{m=1}^2\|\partial_y^m V^\nu_0\|_\infty\lesssim R^\rho M.
$$
The high part follows by Bernstein and summing $2^{-\rho n}$.
For the low derivatives use Fourier Cauchy–Schwarz with
$R^m(\int_{|\xi|\le2/R}|\xi|^{2m-2r}\,d\xi)^{1/2}
\lesssim R^\rho$. Put
$$
 c_i^2=\sum_{\nu=0,1}\|V^\nu_0-p_i\|_{H^2(B_i)}^2 .
$$
It follows that $\sup_i c_i\lesssim R^\rho M+2\tau_0$ by
centering at $i$. On zero-plane indices,
$\sum c_i^2\lesssim R^{-3}M^2$ by overlap and the unit
Fourier support bound for $V_0^\nu$. If $CR^\rho M\le\tau_0/2$,
each nonzero-plane index has $|V^0_0|\ge\tau_0/2$ on $B_1(i)$.
Hence their number is at most $C R^{-3}M^2/\tau_0^2$ by overlap.

For a group $D$ the low contribution to each $E_D^\nu$ has
$H^2$ norm at most $C(\sum_{i\in D}c_i^2)^{1/2}$ by (2),
Poincaré and disjointness. This controls $Y_r$ since $2-r\ge1/4$.
Choose $\delta>0$ small enough that the cost of both this bound
at $\delta$ and (4) at $R^\rho M\le\delta$, including the chart
constants below, lies within L31 eq:lim-small and L38-04 (1).
This uses $c\sqrt\Delta$ at strict order and $c$ at equality.
Choose $\tau_0$ small and then $R$ dyadic within L35 so the
requirements above hold and $\sup_i c_i\le\delta/2$.

Keep each nonzero plane by itself. For zero-plane indices use
residue classes modulo $20$ in all coordinates. Enumerate each
class and close a group as soon as its sum of $c_i^2$ reaches
$\delta^2/2$. The sum is then at most $3\delta^2/4$. The last
group can be infinite with sum at most $\delta^2/2$. There are
at most
$$
 N\lesssim 20^3+R^{-3}M^2(\delta^{-2}+\tau_0^{-2})                   \tag{5}
$$
groups. In every group both traces are admissible. The heights
in (2) are in $L^2$ by Poincaré and overlap, using a single
bounded ball for each nonzero plane. Their spatial gradients
are in $H^r$, giving $H^{r+1}$ heights. Thus no artificial
exterior boundary or extension of an affine slope in $L^2$
is needed.

## 4. Comparison on cones and reconstruction

In a group put $p=p_D$ and use the L34 eq:asm-chart matrices
$$
 \begin{gathered}
 D_p=(I_3+p_{\rm sp}p_{\rm sp}^T)^{1/2},\quad
 n_p=\sqrt{Q_p}/\det D_p,\qquad \beta_p=p_{\rm t}D_p^{-2}p_{\rm sp},\\
 (t,x)=C_p(\sigma,y)=(n_p\sigma,D_p(y+\beta_p\sigma)),\\
 q_D^\nu(0)=C_p^{-T}E_D^\nu\circ D_p^{-1},\qquad
 F_{D,1}^\nu=n_p^{-1}
 (f_{D,1}^\nu-\beta_p\cdot\partial_y f_{D,0}^\nu)\circ D_p^{-1}.
 \end{gathered}
$$
The height trace is $f_{D,0}^\nu\circ D_p^{-1}$. Use L31 with
order $r$, $q_D^\nu=dF_D^\nu$. The physical height
$R(p\cdot(\sigma,y)+F_D^\nu(C_p(\sigma,y)))$ has slope
$p+U_D^\nu$, $U_D^\nu=C_p^T q_D^\nu\circ C_p$. In particular
the time row of $U_D^\nu$ is
$(n_p\partial_tF_D^\nu+(D_p\beta_p)\cdot\partial_x F_D^\nu)\circ C_p$.
We have $0<c\le n_p\le1$, $dt=n_p\,d\sigma$,
$dx=\det D_p\,dy$ and $\det C_p=\sqrt{Q_p}$. For $P=p+U_D^\nu$
the chart flux is $C_p Q(P)^{-1/2}m^{-1}P$. The weak physical
integral pulls back with factor $R^3/\det C_p$. Chart volume
before dilation is $\sqrt{Q(P)/Q_p}\,dt\,dx$ and
$Q(P)\ge3Q_p/4$. On physical slices with $P=(v,w)$,
$$
 \mathbf g=m+P\otimes P,\quad T=-n\mathbf g^{-1}d\tau,\quad
 n=\sqrt{Q(P)/(1+|w|^2)},\quad
 \partial_\tau=nT+vw/(1+|w|^2),\quad
 n\,d\tau\,d\mu_g=\sqrt{Q(P)}\,d\tau\,dz .
$$
All coordinates keep the original slices. Both chart maps have
uniform finite block overlap by $\xi_y=D_p^T\xi_x$, also at the
ball. Spatial translations depending on time preserve the slice
norm and $n_p[-1/2,1/2]\subset[-1,1]$.

Write $I=[-1/2,1/2]$, $U_D=U_D^1-U_D^0$, $E_D=E_D^1-E_D^0$.
For the first line of (1) put $\mathcal B=Y_\gamma$.
For the second take $\mathcal B=X_a$ with one-time norm
equivalent to $H^a$. By L38-04 (1),
$$
 \|U_D\|_{\mathcal B[I]}\lesssim C_a\|E_D\|_{\mathcal B},\qquad
 C_a=1\text{ in the first case},\quad
 C_a=a^{-1}+(2/3-a)^{-1}\text{ in the second}.                         \tag{6}
$$
Apply L33 Lemma 7 in physical variables separately for each
$\nu$ and each $i\in D$. Both solutions have local $H^{5/3}$
slopes and positive margin. L35 provides the reference weighted
block supremum at equality by eq:fl-equality. At strict order
the power $r-5/3>0$ provides it. Fixed smooth spatial
multiplication preserves either bound by the product estimate
below. The initial slopes agree on $B_{4R}(Ri)$, hence they
agree on $B_{4R-|\tau|}(Ri)$ in either direction up to the
included faces. This compares the actual solutions before
any addition. Constants in the height can vary from cell to cell.

Let $\zeta$ be the L34 partition profile supported in $B_2$,
$\Pi_D(y)=\sum_{i\in D}\zeta(y-i)$. On $I$ we have
$$
 d_XW(R\sigma,Ry)=\sum_D\Pi_D(y)U_D(\sigma,y),\qquad
 x_l^b\left(\sum_D\Pi_D U_D\right)
 \lesssim\sum_n K_b(l-n)d_n^b((U_D)_D).                              \tag{7}
$$
Indeed for each fixed derivative through order two,
$\sum_D|\partial^m\Pi_D(y)|^2\lesssim1$ by overlap, even for
infinite groups. Apply the mixed estimate of Section 1 to each
input frequency. Two derivatives before projection give
$C2^{2(n-l)}$ for $l>n$. For $l<n$ use the same divergence
inversion as in (3), paying $C2^{l-n}$ on the sum, including
the terms with $\partial\Pi_D$. Each square sum bounds the time
supremum of the squared spatial norm by the sum of the separate
suprema. No disjointness is asserted after projection.

Combine (3), (6) and (7) in the mixed sequence norms.
The square sums commute. At equality the weighted output first
has order $\ell_l^6\ell_D^2$. Pass to $\ell_D^2\ell_l^6$
by Minkowski for (6), then back to $\ell_l^6\ell_D^2$ on
the input at cost at most $N^{1/3}$ by (5) and Section 1.
This gives a scaled estimate with constant $C C_a N^{1/3}$,
with $N^{1/3}$ unnecessary for the square norms alone.

Finally for the scaled input $V_*(R\,\cdot)$ the ball costs
$C R^{-3/2}\|V_*\|_2$ and higher $x_n^b$ equal
$R^{b-3/2}x_{k+n}^b(V_*)$. For an output $U(\tau/R,z/R)$
the physical $x_j^b$ equal $R^{3/2-b}x_{j-k}^b(U)$ for
$j>k$, with $w_j\le w_k w_{j-k}$. Each $0\le j\le k$
costs at most $C 2^{bj}R^{3/2}\sup_I\|U\|_2$, controlled by
$X_b(I)$ by finite overlap and Plancherel. All these costs
are uniform in the stated orders at fixed $R$. This proves (1).

## 5. Height and the grouped refinement

For either pair of norms in (1), the corresponding height
estimate has output order increased by one and right hand
side enlarged by $\|P_0W(0)\|_2$. Indeed
$$
 \sup_J\|P_0 W\|_2\le\|P_0W(0)\|_2+(R/2)\sup_J\|P_0\partial_\tau W\|_2,
 \qquad 2^j\sup_J\|P_j W\|_2\le 2\sup_J\|P_j\partial_z W\|_2
 \quad(j\ge1).
$$
No summation of the height constants in (2) occurs.

At equality let $0\le\alpha<1/6$, $B_m^*=\{j:2^m\le1+j<2^{m+1}\}$.
With L38-04's norms we also obtain
$$
 \begin{aligned}
 \|d_X W\|_{X_{\gamma,\alpha}(J)}
 &=\|((1+j)^\alpha x_j^\gamma(d_XW,J))_j\|_2\\
 &\lesssim (1/6-\alpha)^{-1/3}\|V_*\|_{G_\alpha},\\
 \|V_*\|_{G_\alpha}
 &=\left\|\left(2^{(\alpha+1/3)m}
    \|(x_j^\gamma(V_*))_{j\in B_m^*}\|_6\right)_m\right\|_2 .
 \end{aligned}                                                       \tag{8}
$$
Hölder on each $B_m^*$ gives $\|V_*\|_2\lesssim\|V_*\|_{G_\alpha}$,
so Section 1 still applies. A translation by $h$ in the block
index with zero extension moves $m$ by at most
$1+\log_2(1+|h|)$. The ratio of group weights is bounded by
$(2+2|h|)^{1/2}$. Taking the sixth norm on each receiving group,
then summing the neighboring groups in $\ell^2_m$, costs at most
$C(1+|h|)^{1/2}(1+\log(1+|h|))$. Thus (3), the finite chart
overlap and the fixed dilation are bounded on this input uniformly
in $\alpha$. The output uses (7) with ratio at most
$(1+|l-n|)^\alpha$. Use the grouped estimate of L38-04 in
(6), commuting $\ell_D^2$ with $\ell_m^2$ and using the
$N^{1/3}$ comparison inside each input group. This proves (8)
with no additional singular factor as $\alpha\uparrow1/6$.

## 6. Tests and scope

**Sampling.** A velocity $A\psi(2^j z)$ with $\psi(0)\ne0$
smooth compact, zero height and $A=\epsilon 2^{-\rho j}$
(divide by $w_j$ at equality) has bounded $A_r$ and a fixed
positive margin for small $\epsilon$. Its $Y_\gamma$ cost is
at most $C A 2^{(\gamma-3/2)j}$ times $w_j$ at equality,
by $L^2$ below $j$ and two derivatives above. The sample
at zero has size comparable to $A$. Thus a linear estimate
for that sample fails even with the individual upper bounds.

**Separated frequencies.** At equality fix $k$, take zero
heights, $G^0=0$, and let the second velocity be
$$
 t_N\sum_{m=1}^N w_{j_m}^{-1}2^{(3/2-\gamma)j_m}
       \psi(2^{j_m}(z-Ri_m)),\qquad
 j_m=2k+4m,\quad i_m=(20m,0,0),\quad t_N=\epsilon 2^{-j_N}.
$$
Here $\psi$ is a real nonzero smooth bump in $1/4<|z|<1/2$.
At order $b=\gamma,r$ the $l$th weighted block of one summand
costs at most
$C t_N 2^{(b-\gamma)j_m} w_{|l-j_m|}2^{-c|l-j_m|}$
by $L^2$ below and four derivatives above. Young and
$\sum w_j^{-3}<\infty$ give $A_r(G^1)\lesssim\epsilon$,
$\|V_*\|_{Y_\gamma}\lesssim t_N N^{1/6}$. The margin is uniform.
In each indicated singleton patch the entire bump is retained
and the others vanish. At $l=j_m-k$ its weighted size is
$c_\psi R^{\gamma-3/2} t_N w_l/w_{j_m}\gtrsim_R t_N$ by dilation.
The coefficient is positive since the annular multiplier is
one on the unit sphere and the compact bump has nonzero Fourier
transform on some part of the open nonvanishing region.
The square sum of the local norms therefore costs at least
$c_R t_N\sqrt N$. At order $\gamma$ it is the **linear bound**
that fails. The upper order $r$ ensures finiteness for each
fixed pair, whereas L34 eq:asm-disjoint allows actual divergence
at order $r$.

**One frequency.** Replace all $j_m$ by a common large $j$ and
take $t_N=\epsilon 2^{-j}/\sqrt N$. The same upper estimates
now have $\sqrt N$ by disjointness before projection, also for
the differentiated inputs. At $j$ restrict to balls of a fixed
multiple of $2^{-j}$ at the centers capturing positive projected
mass of the scaled bump. The other contributions in each such
ball, divided by the amplitude, cost
$C_A\sum_{n\ne m}(2^{j-k}|n-m|)^{-A}$ by kernel decay.
This is uniformly small for large $j-k$ and $A>1$.
The global weighted order $\gamma$ cost is comparable to
$t_N\sqrt N$, as predicted by the spatial square sum.

**Affine flux check.** No wave representation enters (3)–(8).
For comparison, on the flat unit chart take $u_\omega=y\cdot\omega-\sigma$,
$L'=L=\partial_\sigma+\omega\cdot\partial_y$, $n=b=1$.
The unitary inverse transform on a cap $\kappa$ of aperture
$\vartheta$ uses
$(2\pi)^{-3/2} e^{\pm i\lambda' u_\omega}
 f(\pm\lambda'\omega)(\lambda')^2\,d\lambda'\,d\omega$
at $\lambda'\sim\lambda$. Differentiation gives the third
radial power and the raised null covector. Coarea and radial
Plancherel give radial cost
$\|(\lambda')^3 f\|_{L^2(d\lambda'\,d\omega)}
\lesssim\lambda\||\xi|f\|_{L^2(d\xi)}$ on that shell.
Angular Cauchy–Schwarz gives a further $|\kappa|^{1/2}\lesssim
\vartheta$ times the supremum of the other factor's $L$ slot
in $L^2(d\sigma\,d\mu_\gamma)$ on $u_\omega=\text{constant}$.
Summing $O(\vartheta^{-2})$ disjoint caps by triangle and
data Cauchy–Schwarz costs $\vartheta^{-1}$. Representing
$dZ_v$ against $\Theta$ would need $\Theta(L,\cdot)$ flux.
Representing the contracted column of $\Theta$ instead needs
$L(Z_v)$ flux, or the remaining $\Theta(L,\cdot)$ for two
columns. With exact phase $L'=b^{-1}L$ the squared coarea
weight would be $n/b$. No assertion of such a representation
on these physical graphs is used.

**Boundary.** This is a global estimate on the common slab.
The identification on physical cones uses equality. An arbitrary
shrinking-ball version in fractional restriction norms does
not follow by this partition. L35 eq:fl-balls gives the two-sided
$L^2$ comparison on such balls. With only the lower data bounds,
(1) uses $\gamma=3/4$ for $s>11/4$. The first further question
at weighted equality is whether
$\|d_XW\|_{X_{2/3}(J)}\lesssim\|V_*\|_{H^{2/3}}$.
The argument would transfer this from a common plane, where
L38-04 (3) remains open. No conjectural endpoint input was used.
The tests here are self-checks. Independent review is pending.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L39.md) | (L39.1), steps 1–2 | BB7328C85D19 |
| [Conventions](../notes/notation.md) | Plane, frame and spatial blocks | F19C3033D2F3 |
| [L31](../tex/completion.tex) | Lemma 1, eq:lim-small, eq:lim-regularity | 7E3A111AEA50 |
| [L33](../tex/local.tex) | §§1–2, Lemma 7 | 3336B178A42D |
| [L34](../tex/assembly.tex) | Lemmas 2–4, eq:asm-disjoint, eq:asm-chart, eq:asm-out | A0A8C1491A0F |
| [L35](../tex/flow.tex) | Lemma 1, eq:fl-data through eq:fl-balls, eq:fl-height | 7D2DE3FFE08C |
| [L37](../tex/overview.tex) | Theorem 1 and eq:ov-geometry | 8081BFC7CF03 |
| [L38 affine check](L38-02-sharp.md) | §1, Fourier and flux conventions | 4EEE747F0B66 |
| [L38 comparison](L38-04-result.md) | (1), grouped input norms, remaining question (3) | 4306F178054A |
