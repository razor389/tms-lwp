# L57 · Physical assembly and interval estimates

27 December 2026 · Independent derivation for [§18](L57.md)

Assuming the trace square estimate below, the construction gives
existence, regularity, (1.5) and uniqueness in Theorem 1. In fact
every closed interval $K\subseteq J=[-R/2,R/2]$ of positive length
satisfies
$$
 \mathcal I(P,K)\lesssim |K|^{2r-3}
 \left(\|G\|_{\dot H^r}^2+R^{-2r}\|G\|_2^2\right).
 \tag{1}
$$
Here $R$ is chosen from the lower order and margin alone. The
cell estimates (11)–(13) below give spatial tails for §19.

## Inputs and scope

Frozen article of 27 December 2026, edition 15. The table gives
source lines and the first twelve hexadecimal digits of SHA-256.

| Input | Locator | SHA-256 |
|---|---|---|
| [Input](../review/2026-12-27-publication-15-final/sections/theorem.tex) | §1 lines 10–99, (1.1)–(1.6), definitions and target only | 7BA10FD03844 |
| [Input](../review/2026-12-27-publication-15-final/sections/geometry.tex) | §2 lines 20–78, (2.1)–(2.4), lines 95–99 and 154–206 for the connection check | 13622645D624 |
| [Input](../review/2026-12-27-publication-15-final/sections/traces.tex) | §2 lines 7–19, Lemma 3 on local traces | 651A0D6CA847 |
| [Input](../review/2026-12-27-publication-15-final/sections/completion.tex) | §15 lines 10–15 and 180–219, Proposition 41, (15.4)–(15.6) | 61C5D5860187 |
| [Input](../review/2026-12-27-publication-15-final/sections/cones.tex) | §17 lines 11–24 and 189–211, Proposition 44, (17.1), (17.8)–(17.9) | 000FA001E00B |

Work in $X=(\tau,z)$ with $m=\operatorname{diag}(-1,1,1,1)$,
$P=d_X\phi$, $Q(P)=1+m^{-1}(P,P)$. Take real data as in (1.4),
$s>8/3$, $a=s-1$, $r=\min(a,7/4)$, $\Delta=r-5/3$,
$\rho=2r-3=1/3+2\Delta$. Thus $G=(\phi_1,\partial_z\phi_0)$
has $\|G\|_{H^r}\le M$ and $Q(G)\ge q_0>0$. All component
norms use positive Euclidean lengths and Lebesgue measure.

At $R=2^{-k}$, $k\ge0$, take $i\in\mathbb Z^3$, $z_i=Ri$,
$p_i=G(z_i)$, $c_i=\phi_0(z_i)$. Use (17.8) at time zero,
with $\chi_*\in C_c^\infty(B_3)$ equal to one on $B_2$,
$$
 H_i(y)=R^{-1}(\phi_0(z_i+Ry)-c_i)-p_i'\cdot y,\qquad
 E_i=\left(\chi_*(\phi_1(z_i+R\,\cdot)-p_{i0}),
                  \partial_y(\chi_* H_i)\right).
$$
For any set of cells $\mathcal A$ write
$$
 W_b(\mathcal A)^2=\sum_{i\in\mathcal A}
             (|p_i|^2+\|E_i\|_{H^b}^2),\qquad b=r,a.
$$
The additional hypothesis from L57 is
$$
 R^{3-2b}W_b(\mathbb Z^3)^2\lesssim_b
         \|G\|_{\dot H^b}^2+R^{-2b}\|G\|_2^2 .
 \tag{2}
$$
For the tail statement on converging data use this linear trace
estimate also on compatible differences. The maps defining $p_i,E_i$
are linear before the plane charts are chosen. One may first multiply
the difference by a positive scalar small enough for $M=1$, $q_0=1/2$
and then cancel that scalar in (2).

## One radius and the physical solutions

Sobolev embedding gives continuous $G$, $\phi_0\in C^1$ and
$|p_i|\le A_1=C(M+1)$, uniformly for $5/3\le r\le7/4$.
Use $q_1=q_0$ for the plane family. Denote the matrices and
coefficients of (2.2) at $p_i$ by $C_i,D_i,n_i,\beta_i$.
Both matrices and their inverses are uniformly bounded,
$0<c_*\le n_i\le1$. Constants below may depend on this family
and the fixed profiles. Dependence on a higher order is indicated.

Set $F_0^i=(\chi_* H_i)\circ D_i^{-1}$ and take the normalized
slope trace
$$
 v_i(x)= C_i^{-T}E_i(D_i^{-1}x)
   =\left(n_i^{-1}((E_i)_{\rm t}-\beta_i\cdot E_i'),
                         D_i^{-T} E_i'\right)(D_i^{-1}x).
 \tag{3}
$$
The spatial row is $\partial_x F_0^i$. The Fourier change of
variables gives $\|v_i\|_{H^b}\lesssim_b\|E_i\|_{H^b}$ for
every fixed $b=r,a$, with a uniform lower order constant.
Poincaré on $B_3$ bounds $\|\chi_*H_i\|_2$ by $C\|E_i'\|_2$.
Consequently $\|P_0 F_0^i\|_2\lesssim\|E_i\|_2$ and
$\|F_0^i\|_{H^{a+1}}\lesssim_a\|E_i\|_{H^a}$ by the gradient.

By (17.9) with the sampled plane,
$e_i=\|v_i\|_{H^r}\le C_* M R^{r-3/2}$. Choose the largest
dyadic $R\le1$ with
$$
 C_*(M+1)R^{r-3/2}\le c\Delta^{3/4}
 \tag{4}
$$
for $c$ at most half the small constant of Proposition 41.
This is possible since $r-3/2>0$. In particular
$e_i\le c\sqrt\Delta$. The choice uses no bound on $\phi_0$
at frequency zero or on the data above order $r$ of the slope.
Proposition 41 gives $q^i=dF^i$ on $I=[-1,1]$ with
$$
 \|q^i\|_{X_b(I)}+\|\partial_{t,x} q^i\|_{X_{b-1}(I)}
    \lesssim_b\|E_i\|_{H^b},\qquad
 \|F^i\|_{X_s(I)}\lesssim_a\|E_i\|_{H^a}.
 \tag{5}
$$

Put $\sigma=\tau/R$, $y_i=(z-z_i)/R$ and
$Y_i=C_i(\sigma,y_i)=(n_i\sigma,D_i(y_i+\beta_i\sigma))$.
On $J\times\mathbb R^3$ use
$$
 \begin{aligned}
 \phi^i(X)&=c_i+p_i\cdot(\tau,z-z_i)+R F^i(Y_i),\\
 P^i(X)&=p_i+C_i^T q^i(Y_i),\\
 \partial_\tau P^i&=R^{-1}C_i^T
      \big[(n_i\partial_t+(D_i\beta_i)\cdot\partial_x)q^i\big](Y_i),\\
 \partial_{z_m}P^i&=R^{-1}C_i^T
      \big[((D_i)_{\cdot m}\cdot\partial_x)q^i\big](Y_i).
 \end{aligned}
 \tag{6}
$$
In particular
$$
 \partial_\tau\phi^i=p_{i0}
   +n_iq^i_{\rm t}(Y_i)+(D_i\beta_i)\cdot(q^i)'(Y_i).
$$
The last term cancels the correction in (3) at $\tau=0$.
At a mixed tilt, dropping $-\beta_i\cdot E_i'$ would leave
velocity error $\beta_i\cdot E_i'$, nonzero for compatible data
with perturbation gradient parallel to the spatial tilt away from
the center. The initial height on $B_{2R}(z_i)$ is exactly
$\phi_0$, and the full initial slope there is $G$.

The changes preserve the slices, with
$dx=R^{-3}\det D_i\,dz$ and $dt\,dx=R^{-4}\sqrt{Q_{p_i}}\,d\tau\,dz$.
The geometric volume is
$n\,d\tau\,d\mu_g=\sqrt{Q(P^i)}\,d\tau\,dz
=R^4\varrho_{q^i}\,dt\,dx$.
Proposition 41 solves the physical divergence equation for
$c_i/R+p_i\cdot(\sigma,y)+F^i(C_i(\sigma,y))$.
For a test $\zeta(X)$ the pairing of
$Q(P^i)^{-1/2}m^{-1}P^i$ with $d_X\zeta$ in $d\tau\,dz$
becomes $R^3$ times the same pairing in $d\sigma\,dy$ with
test $\zeta(R\sigma,z_i+Ry)$. It vanishes. The margin is
$Q(P^i)\ge3Q_{p_i}/4\ge3q_0/4$ on the whole patch solution.

The strong derivatives in (6) hold through the signed time faces.
For a path in $C H^\theta\cap C^1 H^{\theta-1}$ a translation by $t v$
contributes $v\cdot\partial_x$ by the Fourier difference quotient,
bounded from $H^\theta$ to $H^{\theta-1}$ by $|v|$. Use strong continuity
of translation on the other term. The linear spatial map and
time dilation are fixed on each patch. Apply this with $\theta=a,s$
to $q^i,F^i$ and use the time regularity of Proposition 41.

## Patching in the original coordinates

Use cylinders $J\times B_{5R/4}(z_i)$. At a point $(\tau,z)$
of an overlap center the physical cone at $z$, starting at time
zero with radius $5R/8$, ending after $|\tau|\le R/2$ in the
appropriate sign. Its closed base lies in both agreement balls,
since $5/4+5/8=15/8<2$. The two global patch solutions have
the required local orders $r$ and $5/3$ and the positive margins
on a neighborhood of the cone. Proposition 44 makes their
slopes equal there on the cone. The height constant is zero on
the base. This identifies both heights and slopes throughout
the overlap, including the faces.

Choose $\psi\in C_c^\infty(B_1)$ nonnegative and positive on
$\overline B_{\sqrt3/2}$, and set
$\eta(y)=\psi(y)/\sum_{i\in\mathbb Z^3}\psi(y-i)$.
The denominator is periodic and positive by nearest lattice
point rounding. Then $\eta_i(z)=\eta(y_i)$ form a partition
with bounded overlap and supports strictly inside the cylinders.
Define $\phi,P$ by the common local values. The weak equation
holds by locality, or by testing with $\eta_i\zeta$ and summing
the identical fluxes on overlaps. The margin transfers pointwise.
Writing $d_X\eta_i=(0,R^{-1}\partial_y\eta(y_i))$, we have
$$
 \begin{aligned}
 d_X\phi&=\sum_i\eta_i P^i+\sum_i(d_X\eta_i)\phi^i=P,\\
 \partial_X P&=\sum_i\eta_i\partial_XP^i
                   +\sum_i P^i\otimes d_X\eta_i
             =\sum_i\eta_i\partial_XP^i .
 \end{aligned}
 \tag{7}
$$
Each last cancellation uses $\sum_i d_X\eta_i=0$ with full
local values. The sums are locally finite. The cancellation need
not hold for a subset of cells or after normalized input projection.

## Projecting after multiplication

Use (1.2) in $x$ for inputs $P_l^x$ and in $z$ for outputs
$P_j^z$, both for $j,l\ge0$ with the ball included. These are
spatial Fourier multipliers, with no time quantization. First
take finitely many cells in $\mathcal A$. At fixed $l$ form
$$
 S_l=\sum_{i\in\mathcal A}\omega(y_i)
       \left(M_i f_l^i(Y_i)+\mathbf1_{l=0} d_i(\sigma)\right),
 \qquad f_l^i=P_l^x f^i .
$$
Here $\omega$ is any of the fixed compact smooth profiles in
$B_1$ and $M_i$ are uniformly bounded constant matrices.
For the plane terms use $|d_i|\le b_i$ on $|\sigma|\le1/2$,
putting factors $y_m$ into the profiles. Each application uses
only a finite sum of these expressions. All external powers of
$R$ from (6)–(7) are kept separately.

For a closed $K\subseteq J$ of positive length write $h=|K|/R$,
$K_i=n_i K/R$ and put
$$
 \begin{aligned}
 \mathcal B_l^2&=\sum_{i\in\mathcal A}
       \left(\sup_{I}\|f_l^i(t)\|_2^2+\mathbf1_{l=0} b_i^2\right),\\
 \mathcal H_l(K)^2&=\sum_{i\in\mathcal A}
       \left(n_i^{-1}\|f_l^i\|_{L^2_{K_i}L^\infty_x}^2+
                                      \mathbf1_{l=0}h b_i^2\right).
 \end{aligned}
$$
For $0\le d\le N$ integral,
$$
 \begin{aligned}
 \sup_J\|\partial_z^d S_l\|_2
    &\lesssim_N R^{3/2}(\mu_l/R)^d \mathcal B_l,\\
 \|\partial_z^d S_l\|_{L^2_K L^\infty_z}
    &\lesssim_N R^{1/2}(\mu_l/R)^d \mathcal H_l(K).
 \end{aligned}
 \tag{8}
$$
Indeed, with $v$ derivatives on a profile the spatial cost is
$R^{-v}(\mu_l/R)^{d-v}$ by Bernstein, including $l=0$.
Bounded overlap gives a sum of squares pointwise before any
output projection. For the first line integrate in $z$, use
the Jacobian of $D_i/R$, and take each cell supremum in time.
For the second take the spatial supremum inside the cell square
sum as an upper bound, then integrate with $d\tau=(R/n_i)dt$.
In particular the spatial projection, which destroys support,
has not yet acted.

For $\theta>0$ choose an even integer $N>\theta$ and put
$$
 A_{\theta,N}(d)=
 \begin{cases}
  2^{\theta d},&d\le0,\\
  2^{-(N-\theta)d},&d>0 .
 \end{cases}
$$
For $j\le k+l$ use the $L^1$ kernel of $P_j^z$ with $d=0$.
For $j>k+l$ invert $(-\Delta_z)^{N/2}$ on its annulus,
at kernel $L^1$ cost $C_N\mu_j^{-N}$. Thus
$$
 \begin{aligned}
 \mu_j^\theta\sup_J\|P_j^z S_l\|_2
    &\lesssim_N R^{3/2-\theta} A_{\theta,N}(j-k-l)
                          \mu_l^\theta\mathcal B_l,\\
 \mu_j^{1/2}\|P_j^z S_l\|_{L^2_K L^\infty_z}
    &\lesssim_N A_{1/2,N}(j-k-l)\mu_l^{1/2}\mathcal H_l(K).
 \end{aligned}
 \tag{9}
$$
Take $N>1/2$ also in the second line. Its lack of an external
$R$ follows from $R^{1/2}\mu_{k+l}^{1/2}=\mu_l^{1/2}$.
Sum in $l$ by the triangle inequality at each $j$ and then in
$\ell_j^2$ by convolution after zero extension. The shift $k$
does not affect the $\ell^1$ kernel norm. The smallest energy
weight used below is $b-1\ge2/3$ and the observation weight is
$1/2$. Every return to $j=0$ is summable. Choose $N=2$ for
$r,r-1,1/2$, and an even $N>s$ for the higher estimates.
This leaves the threshold (4) independent of $a$.

**Commutator check.** The most differentiated cutoff term for
the slope would require, with $g_{i,l}=M_i(P_l^x\partial_{t,x}q^i)(Y_i)$,
$$
 R^{-1}\sum_{i\in\mathcal A}[P_j^z,\eta_i]g_{i,l}
 =R^{-1}P_j^z\sum_{i\in\mathcal A}\eta_i g_{i,l}
     -R^{-1}\sum_{i\in\mathcal A}\eta_i P_j^z g_{i,l}.
$$
In the integral kernel the difference is
$\eta_i(w)-\eta_i(z)$. Using just its Lipschitz estimate would
cost $2^{k-j}$, losing at low output for $b-1<1$ and giving
insufficient decay at high output for $b-1\ge1$. The first
term is exactly (9). For the second use overlap after $P_j^z$
has acted on each input, with its $L^2$ bound. This term vanishes
for $j>k+l+C$ by the uniform spatial distortion of $D_i$.
For the finitely many additional shifts $0<j-k-l\le C$ enlarge
the constant in (9). Consequently the sum of the commutators
over $l$, weighted by $\mu_j^{b-1}$ in $\ell_j^2 L^\infty_J L_z^2$,
costs at most
$$
 C_b R^{3/2-b}\|A_{b-1,N}\|_{\ell^1}
 \left(\sum_{i\in\mathcal A}
            \|\partial_{t,x}q^i\|_{X_{b-1}(I)}^2\right)^{1/2}.
 \tag{10}
$$
Here the time derivative is a separate input in (5).
No pointwise time Bernstein inequality is used. The direct
first term of this calculation suffices for synthesis, and no
cutoff evolution equation is required.

## Cell tails and the interval power

Write $U_{\mathcal A}=\sum_{i\in\mathcal A}\eta_iP^i$,
$V_{\mathcal A}=\sum_{i\in\mathcal A}\eta_i\partial_XP^i$,
$Z_{\mathcal A}=\sum_{i\in\mathcal A}P^i\otimes d_X\eta_i$.
By (5), (6), (9),
$$
 \|U_{\mathcal A}\|_{X_b(J)}
 +\|V_{\mathcal A}\|_{X_{b-1}(J)}
 +\|Z_{\mathcal A}\|_{X_{b-1}(J)}
 \lesssim_b R^{3/2-b}W_b(\mathcal A).
 \tag{11}
$$
The last two terms both cost $R^{-1}R^{3/2-(b-1)}$.
For $Z_{\mathcal A}$ use $\partial_y\eta$ as the profile and
bound the input $X_{b-1}$ by $X_b$. These give bounds before
the full cancellation (7).

For each $K_i$ split at zero into the two signed halves,
omitting zero lengths. For either resulting interval of length
$h_i^\pm\le n_i h\le1$, (15.5) and (4) give
$$
 \mathcal I(q^i,K_i^\pm)
 \lesssim (h_i^\pm)^\rho e_i^2+
          \Delta^{-3}(h_i^\pm)^{3\rho}e_i^6
 \lesssim (h_i^\pm)^\rho e_i^2 ,
$$
since $1+6\Delta=3\rho$ and $\Delta^{-3}e_i^4\le c^4$.
The squared observation adds across disjoint interiors. Apply
the second line of (9) with $f^i=q^i$, $b_i=|p_i|$. It yields
$$
 \begin{aligned}
 \mathcal I(U_{\mathcal A},K)
  &\lesssim\sum_{i\in\mathcal A}
       \left(h|p_i|^2+n_i^{-1}\mathcal I(q^i,K_i)\right)\\
  &\lesssim h^\rho W_r(\mathcal A)^2.
 \end{aligned}
 \tag{12}
$$
Indeed $h\le h^\rho$ and $n_i^{\rho-1}$ is uniformly bounded.
The estimate is simultaneous for all such $K$, with no factor
depending on a minimum interval length. Since $2r-3=\rho$,
(2) with $\mathcal A=\mathbb Z^3$ in (12) gives (1).

For the separate height products put
$\Phi_{\mathcal A}=\sum_{i\in\mathcal A}\eta_i\phi^i$,
$L_{\mathcal A}=\sum_{i\in\mathcal A}(d_X\eta_i)\phi^i$.
Use the profiles $\eta,\partial_y\eta$ and each multiplied by
$y_m$, the constants $c_i$, the affine terms
$R(p_{i0}\sigma+p_i'\cdot y_i)$, and (5) for $RF^i$. This gives
$$
 \|\Phi_{\mathcal A}\|_{X_s(J)}
 +\|L_{\mathcal A}\|_{X_a(J)}
 \lesssim_a R^{3/2-s}
        \left(\|(c_i)_{i\in\mathcal A}\|_{\ell^2}
                     +R W_a(\mathcal A)\right).
 \tag{13}
$$
The constants are square summable. Apply point evaluation in
$H^2$ to $\phi_0(z_i+R\,\cdot)$ times a fixed compact smooth
cutoff equal to one near zero, square and sum by bounded overlap.
Then $R^3\sum_i|c_i|^2\lesssim\sum_{d=0}^2
R^{2d}\|\partial_z^d\phi_0\|_2^2$. The same proof applies to
height differences.

All product series converge in the indicated norms. For finite
sets of cells and fixed $K$, the input block tails in (9) vanish by (5)
and the finite observations. The limits agree in distributions
with the local products, since the original block series converge
in $C L^2$ and each affine term was inserted only once. For
arbitrary sets of cells, (11)–(13) bound every omitted subset by
the corresponding square tail. The limits agree locally by
local finiteness. Equivalently one can take each fixed output
limit in $C L^2$ and then use Fatou on the squared bounds,
using Bernstein for the fixed observation block. Taking the
supremum over intervals in (12) after this gives the same
estimate for the weighted observation of the tail.

Finite products are continuous into the indicated Sobolev
spaces. By finite Fourier overlap,
$\sup_J\|V\|_{H^b}\lesssim_b\|V\|_{X_b(J)}$ for these paths.
Thus the limits and their first derivatives from (7) converge
uniformly in the corresponding Sobolev spaces. In particular
$\phi\in C H^s\cap C^1 H^a$ and $P\in C H^a\cap C^1 H^{a-1}$
on $J$, with one-sided derivatives at the ends. For the full
height use the sharper estimate
$$
 \sup_J\|P_0\phi\|_2\le\|P_0\phi_0\|_2+
                              (R/2)\sup_J\|P_0P_{\rm t}\|_2,
 \qquad
 \mu_j\|P_j\phi\|_2\lesssim\|P_jP'\|_2\quad(j\ge1).
$$
These follow by integration and annular inversion. Together
with (2), (11) and (1) at $|K|=R\le1$ they prove both lines
of (1.5), since $r\le b$ and $R$ depends only on $M,q_0,r$
and fixed profiles. In particular no singular factor in $R$
is needed in front of the initial height ball.

For an arbitrary competitor in Theorem 1, Lemma 3 supplies the
local traces through the faces. Apply Proposition 44 on a cone
centered at any desired $z$ with base at zero and radius larger
than $|\tau|$, using the sign of $\tau$. The constructed slope
has order $r$ and the competitor has order $5/3$. Equality
of data fixes the height constant on every such cone. This
proves uniqueness on the common slab.

## Checks and use in §19

* For one constant plane on a cell, $P^i=p_i$,
  $P_{k+d}^z(\eta_i p_i)=p_i(P_d^y\eta)(y_i)$ for each
  $d\ge1$. Some such block is nonzero since a nonzero compact
  smooth function cannot be band limited. This gives lower
  bounds of order $R^{3/2-b}|p_i|$ in $X_b$ and
  $(|K|/R)|p_i|^2$ in the squared observation. Such a cell
  occurs for data constant in slope on $B_{3R}(z_i)$, obtained
  by cutting off a small affine height and velocity farther out.
  These tests concern separate products. The full partition
  cancels its derivatives. Even at the flat chart, multiplication
  by $\eta$ can return an arbitrarily high annular input to the
  ball. Choose a smooth Fourier profile on the annulus with
  nonzero pairing against $\widehat\eta(-\xi)$, possible by
  analyticity. For either flat packet
  $f(t)=\exp(\pm\mathrm i t\sqrt{-\Delta_x})f(0)$ with that
  initial profile, the product has nonzero Fourier value at
  zero for a time neighborhood of zero. This tests only (9).
* For smooth compatible approximants under the same data bounds,
  all estimates use the same radius and constants. The physical
  coordinate connection is
  $\mathbf\Gamma^\gamma_{\alpha\beta}
    =Q(P)^{-1}(m^{-1}P)^\gamma\partial_\alpha P_\beta$.
  The slope bound and margin control it in $L^\infty_JL^2_z$
  by (11). For a smooth normalized patch under §2 smallness,
  $C_i^{-1}e\circ Y_i$ is a physical orthonormal frame. Its
  **full** covariant derivative in direction $V$ is
  $R^{-1} C_i^{-1}(\mathbf D_{C_i V}e)(Y_i)$.
  With $B_i^2=\sum_l\mu_l\|P_l^x q^i\|_\infty^2$ the cost is
  $C R^{-1}B_i(n_i\tau/R)^2$ in $L^\infty_z$ by the constant
  chart change and Proposition 2, hence $C n_i^{-1}\mathcal I(q^i,K_i)$
  in $L^1_KL^\infty_z$. A symmetric multiplier deformation by
  itself leaves the skew entries uncontrolled. Assembly requires
  no global choice of frame across the overlaps.
* At fixed $R$, (2) and the sampling bound following (13)
  give uniformly vanishing tails on $\{|i|>L\}$ for convergent
  data sequences. Apply the bounds to differences from the limit,
  then handle finitely many earlier terms. Thus (11)–(13) give
  uniform spatial tails, including the weighted intervals in (12).
  Bounded data alone can translate a fixed compact example by
  lattice vectors escaping to infinity.
* Proposition 41 states continuity at a fixed plane. For a finite
  set of cells in §19 the sequence can use the limit planes $p_i$.
  Relative to the sampled traces of the sequence, add
  $(\chi_*\,\delta p_{i0},\partial_y(\chi_*\,\delta p_i'\cdot y))$
  with $\delta p_i=p_i^{(n)}-p_i$. Its $H^b$ cost is
  $O_b(|\delta p_i|)$ and (4) has slack. Keep the individual
  constants $c_i^{(n)}$. The cone argument identifies the resulting
  patches on the partition supports. For the resulting differences
  on any finite set $\mathcal A$, (9) gives
  $$
   \sup_{K\subseteq J}|K|^{-\rho}
         \mathcal I([U_{\mathcal A}],K)
   \lesssim R^{-\rho}\sum_{i\in\mathcal A}
        n_i^{\rho-1}\mathcal M_\rho([q^i])^2 .
  $$
  Here $K$ ranges over closed intervals of positive length and
  $\mathcal M_\rho$ is (15.4). This avoids any appeal to
  continuity with respect to moving charts.

The first conditional line of this derivation is (2). The remaining
theorem obligations for §19 are continuous dependence in the
stated norms, the local flow, persistence and (1.6). No endpoint
estimate at $\Delta=0$ is used. The checks here are self-checks
of this calculation, pending fresh review of the integrated text.
