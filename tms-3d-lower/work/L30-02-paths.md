# L30-02 · Comparison by paths of physical traces

26 December 2026 · [Card](L30.md) · [Conventions](../notes/notation.md)
· [Construction](../tex/construction.tex) · [One plane](../tex/comparison.tex)

**Result.** Given the speed-one agreement assertion (1) below,
both lines of (L30.1) hold with one fixed threshold. In (L30.2)
one can take the sharp cost
$\big(3\|\partial_z V\|_{2,B_R}^2+\|w\|_{2,B_R}^2\big)^{1/2}+\eta$.
The elementary reflection in §3 already suffices for comparison.

## 1. Inputs and transfer to a new face

Use $X=(\tau,z)$, $m=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m^{-1}(P,P)$, $P=d_X\phi$ and smooth exact graphs
$$
 \partial_{X^\alpha}(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0,
 \qquad Q(P)>0,\qquad \phi=c_0+p\cdot X+f .
$$
All slice and time measures here are $dz,d\tau$ in physical
coordinates, $dx,dt$ in the plane chart. Use the positive Euclidean
norm of the four components, including $\partial_\tau$. Write
$B_r=B(z_*,r)$ for any fixed center. Take as separate input for
two smooth timelike graphs on the indicated physical cone, either
$\epsilon=\pm1$ and $0<d<R$,
$$
 d_X(\phi^1-\phi^0)(a)|_{B_R}=0
 \quad\Longrightarrow\quad
 (\phi^1-\phi^0)(a+\epsilon s)|_{B_{R-s}}=C_0,\quad
 d_X(\phi^1-\phi^0)(a+\epsilon s)|_{B_{R-s}}=0
 \quad(0\le s\le d).                                                \tag{1}
$$
Here $C_0$ is the initial constant on $B_R$. Only agreement enters
from the cone argument. Its stress divergence contracts the symmetric
part of $\mathbf D T$. The full physical connection is
$\mathbf\Gamma^\alpha_{\mu\nu}
=(\mathbf g^{-1}P)^\alpha\partial_\mu P_\nu$,
$\mathbf g=m+P\otimes P$. No pointwise bound on this full array
follows from that contraction. Indeed on data with
$\partial_\tau\phi=0$ identically, $n=1$, $T=\partial_\tau$
on the face. We have $\mathbf D_i T=0$ there by the connection
formula, and $\mathbf D_T T=\nabla\log n=0$ by differentiating
$T^\flat=-n\,d\tau$ and using $\mathbf g(T,T)=-1$.
Yet on a spatial tilt $p'=(b,0,0)$ with $b\ne0$, data
$f(0,z)=\delta\lambda^{-1}\psi(\lambda z)$, $\lambda\ge2$,
$\psi$ smooth compactly supported, $\partial_z\psi(0)=0$,
$\partial_{11}\psi(0)=1$, give
$\mathbf\Gamma^1_{11}(0,0)=b\delta\lambda/(1+b^2)$.
For example at $\gamma=3/4$ take
$\delta=\varepsilon\lambda^{-1/4}$. Then
$\|\partial_z f(0)\|_{H^{7/4}}\lesssim\varepsilon$
by dilation, so L27 gives exact graphs for fixed sufficiently
small $\varepsilon$ by the transfer below. We use L29 for all
uniform comparisons of unequal slopes on one plane.

Let $2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$,
$\mu_j=2^j$ and $P_j=\chi(-i\partial_z/\mu_j)-
\chi(-i\partial_z/\mu_{j-1})$ for $j\ge1$, $P_0=\chi(-i\partial_z)$
as in L29, with the analogous chart multipliers. Define
$$
 \begin{aligned}
 Z(v)&=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jv\|_2)_j\|_{\ell^6},\\
 \mathcal A_\gamma(v)&=\|v\|_{H^{1+\gamma}}
                  +\mathbf1_{\Delta=0}Z(v),\qquad
 \sigma_\gamma=\begin{cases}\sqrt\Delta&\Delta>0,\\1&\Delta=0.\end{cases}
 \end{aligned}
$$
For $i=0,1$ take $|p^i|\le A_1$, $Q(p^i)\ge q_1>0$,
$r^i=d_X f^i$ with compatible $H^\infty$ data at zero and
$\mathcal A_\gamma(r^i(0))\le c\sigma_\gamma$. All fixed constants
can use $A_1,q_1$ and the profiles only.

Use L27 and L29 on the enlarged family
$|p|\le A_1$, $Q(p)\ge q_1/2$. At any face $\tau=a$ translate time
by $a$, absorbing $p_0a$ into the affine constant. For $p'$ spatial put
$$
 \begin{aligned}
 D_p&=(I_3+p'p'^T)^{1/2},\quad \beta_p=p_0D_p^{-2}p',
 \quad n_p=\sqrt{Q(p)}/\det D_p,\\
 (t,x)&=C_p(\tau-a,z)
       =(n_p(\tau-a),D_p(z+\beta_p(\tau-a))),\\
 r&=d_X f=C_p^Tq(t,x),\qquad
 q_{\rm t}=n_p^{-1}(\partial_\tau f-\beta_p\cdot\partial_z f),
 \quad q_{\rm sp}=D_p^{-T}\partial_z f
 \end{aligned}                                                       \tag{2}
$$
at corresponding points. The normalized trace is compatible
by the spatial chain rule. Keeping the original chart instead
translates $x$ by $D_p\beta_p a$. The change has constant Jacobian
$n_p\det D_p=\sqrt{Q(p)}$ and acts on the equation exactly as in
L29 eq:cmp-flux. The time derivative on chart functions is
$n_p\partial_t+(D_p\beta_p)\cdot\partial_x$.
In particular $0<c_1\le n_p\le1$ since
$n_p^2=1-p_0^2/(1+|p'|^2)$. Both directions up to one physical
time unit fit into $|t|\le1$.

The singular values of $C_p,D_p$ and their inverses are uniformly
bounded. Use $dx=(\det D_p)dz$ and $\xi_z=D_p^T\xi_x$ at each time.
For a fixed integer $J_0$ independent of the plane,
$$
 \|P_j r(\tau)\|_{2,z}\le C
  \sum_{|l-j|\le J_0}\|P_l q(t)\|_{2,x}.
$$
Indeed insert the sum of the chart blocks before the physical
projection and use the frequency supports and Plancherel. The
reverse estimate is identical with the inverse map, including
both balls. The bounded overlap, comparable $1+j,1+l$ and
$\mu_j^{1+\gamma},\mu_l^{1+\gamma}$ give equivalence of
$\mathcal A_\gamma$ and separately of $L^2$ across the charts.
Translations are isometries, also before taking block suprema.
All estimates are on the whole spatial slice in this step.

Consequently there are fixed $c_*>0$, $C_*\ge1$ such that
for compatible smooth traces at $a$ with
$\mathcal A_\gamma(r(a))\le c_*\sigma_\gamma$ the L27 solution
has $Q(P)\ge3Q(p)/4$ and
$$
 \begin{aligned}
 \sup_{|\tau-a|\le1}\mathcal A_\gamma(r(\tau))
      &\le C_*\mathcal A_\gamma(r(a)),\\
 \sup_{|\tau-a|\le1}\|d_X(\widetilde\phi-\phi)(\tau)\|_{2,z}
      &\le C_*\|d_X(\widetilde\phi-\phi)(a)\|_{2,z}
              \quad\text{for a pair at this same }p .
 \end{aligned}                                                       \tag{3}
$$
For the first line use L27 Lemma 4 and, at equality, L29
eq:cmp-weight from L25 eq:cnt-prop on the two halves.
For $b_l=\mu_l^{5/3}\|P_lq(0)\|_2$ this gives
$$
 (1+j)\mu_j^{10/3}\sup_{|t|\le1}\|P_jq(t)\|_2^2
 \lesssim\sum_{l\ge0}(1+|j-l|)2^{-|j-l|/4}(1+l)b_l^2 .
$$
Take $\ell^3$ in $j$ after the supremum, using the summable kernel.
This controls $Z^2$ including $j=0$. L29 eq:cmp-tail with $a=5/3$
there and integer $k=2$ gives a second proof with exponents
$2/3$ and $16/3$ on the two sides. For the second line of (3)
use L29 Lemma 1 on the two global traces. The plane cancels.
For distinct planes a nonzero constant plus an $L^2$ function
has infinite global $L^2$ norm.

## 2. A single threshold for the physical path

Write $W=\phi^1-\phi^0$, $h=|p^1-p^0|$, $h_0=\sqrt{2q_1}$.
Choose $c\le c_*/(2C_*)$ so that the original traces on
$[-1,1]$ satisfy $\mathcal A_\gamma(r^i(a))\le c_*\sigma_\gamma/2$.
Also arrange $\sup_{\tau,z}|r^i|\le h_0/4$ by
$\|r\|_\infty\lesssim\|r\|_{H^{5/3}}$, from Fourier
Cauchy–Schwarz with $\langle\xi\rangle^{-5/3}\in L^2(\mathbb R^3)$.
This choice is uniform as $\Delta\downarrow0$.

If $h\ge h_0$, then $h/2\le |d_XW|\le3h/2$ everywhere.
The slope comparison follows with factor
$3((R-d)/R)^{3/2}$ for $d=|\tau-a|<R$. The segment can fail
completely in this case. The exact planes $(2,2,0,0)$ and
$(2,-2,0,0)$ have $Q=1$ but the midpoint has $Q=-3$.

If $h<h_0$, use $p_\theta=(1-\theta)p^0+\theta p^1$,
$0\le\theta\le1$. Since $|p_\theta|\le A_1$ and
$$
 Q(p_\theta)=(1-\theta)Q(p^0)+\theta Q(p^1)
   -\theta(1-\theta)m^{-1}(p^1-p^0,p^1-p^0)
   \ge q_1-h^2/4\ge q_1/2 ,
$$
all these planes belong to the enlarged family. At time $a$
interpolate the physical height and physical velocity with the
same coefficients. The perturbation slope on $p_\theta$ is
$(1-\theta)r^0(a)+\theta r^1(a)$, so its $\mathcal A_\gamma$
is at most $c_*\sigma_\gamma/2$ by convexity before (2).
Let $\Phi_\theta$ denote the solution from these traces by (3).
The full traces and solutions have $Q\ge3q_1/8$.
Agreement (1) identifies $\Phi_0,\Phi_1$ with the given graphs
on every cone in the common time range. No interpolation of
evolved solutions or of data in different normalized charts enters.

## 3. Extension and the differentiated collar

Set $V=W(a)$, $w=\partial_\tau W(a)$, $v=V-\bar V_{B_R}$.
For clarity translate $z_*$ to zero and put $r=|z|$ in this
section. The variance identity gives
$$
 \|v\|_{2,B_R}^2
 =\frac1{2|B_R|}\int_{B_R}\int_{B_R}|V(x)-V(y)|^2\,dx\,dy
 \le16R^2\|\partial_z V\|_{2,B_R}^2 .
$$
Indeed use the line integral on $(1-t)x+ty$ with factor
$(2R)^2$ after Cauchy–Schwarz. Change $x$ on $t\le1/2$
and $y$ on $t\ge1/2$, with determinant at least $1/8$ and
image in the ball.

On $R<r<3R/2$ set $F(z)=(2R-r)z/r$ and
$E(z)=\kappa(r/R)v(F(z))$, with smooth $\kappa$ equal to one
up to $5/4$ and zero near and above $3/2$. Continue by zero.
The singular values of $dF$ are $1,(2R-r)/r,(2R-r)/r$,
all in $[1/3,1]$. Thus
$$
 \|\partial_z E\|_{2,r>R}
 \lesssim \|\partial_z V\|_{2,B_R}+R^{-1}\|v\|_{2,B_R}
 \lesssim\|\partial_z V\|_{2,B_R}.
$$
Let $\chi_\rho=\chi_0((r-R)/\rho)$, $0<\rho<R/8$,
where $\chi_0$ is smooth, one below $1/3$ and zero above $1$.
Use $(v,w)$ on the ball and on the exterior put
$$
  V_*=E+\chi_\rho(v-E),\qquad w_*=\chi_\rho w .
$$
This pair is smooth and compactly supported. The only
differentiated cutoff at scale $\rho$ is
$$
 [\partial_z,\chi_\rho](v-E)
 =\rho^{-1}\chi_0'((r-R)/\rho)(z/r)(v-E).
$$
Here $|v-E|\le2\rho\sup_{B_{R+\rho}}|\partial_z V|$.
Thus the cost of the change, including the velocity outside
the ball, satisfies
$$
 \|\partial_z(V_*-E)\|_{2,r>R}+\|w_*\|_{2,r>R}
 \lesssim R\sqrt\rho\,\sup_{B_{R+\rho}}(|\partial_z V|+|w|).
                                                                    \tag{4}
$$
The factor comes from the volume of the collar. This proves
(L30.2) by taking $\rho$ small for each given $R,V,w,\eta$.
A constant $V$ and $w=0$ show why one must allow a height
constant. No compact extension of a nonzero constant on the ball
has arbitrarily small gradient energy at fixed $R$, as also
follows from the exterior calculation in §5.

## 4. Summing the steps

First fix $a,\tau\in[-1,1]$ with $d=|\tau-a|\le1$, $d<R$.
The case $d=0$ is immediate. Take the nearby planes of §2.
Fix one extension for $\eta>0$, write $G_*=(w_*,\partial_z V_*)$
and $m_*$ for the subtracted height constant. Choose any integer
$$
 J\ge1,\qquad J\ge 2\mathcal A_\gamma(G_*)/(c_*\sigma_\gamma).
                                                                    \tag{5}
$$
At each $\theta=i/J$, $0\le i<J$, add $(V_*,w_*)/J$ to the
height and velocity traces of $\Phi_\theta$ on $p_\theta$.
Their perturbation slope stays in the ball of (3), as does the
whole same-plane data segment to these new traces. Let $\Psi_i$
be the new exact solution. On $B_R$ at $a$ its height differs
from $\Phi_{\theta+1/J}$ by $-m_*/J$ and all slope components
agree. Therefore (1) identifies their slopes on every
$B_{R-s}$ at $a+\epsilon s$, $0\le s\le d$,
$\epsilon=\operatorname{sign}(\tau-a)$. In particular
$$
 \begin{aligned}
 \sup_{0\le s\le d}
 \|d_X(\Phi_{\theta+1/J}-\Phi_\theta)(a+\epsilon s)\|_{2,B_{R-s}}
 &\le\sup_{|\tau'-a|\le1}
   \|d_X(\Psi_i-\Phi_\theta)(\tau')\|_{2,z}\\
 &\le C_* J^{-1}\|G_*\|_2 .
 \end{aligned}                                                       \tag{6}
$$
The second line applies (3) on $p_\theta$. No wave is spatially
truncated. In particular there is no commutator with a spacetime
cutoff and no differentiated time cutoff. Telescope the slopes
and take the triangle inequality in physical variables. This leaves
$C_*\|G_*\|_2$ for every $J$ in (5). L29's internal limit for
each fixed pair is already included in (3). The outer mesh may
be finite. Having removed $J$ from the bound, send $\eta\downarrow0$.
This controls the whole shrinking cone by
$C\|d_XW(a)\|_{2,B_R}$.

For $1<d\le2$ subdivide at $(a+\tau)/2$ with radii $R,R-d/2,R-d$.
Use the original solutions and their small traces from §2 at the
middle face. There are at most two factors of the comparison
constant, in either orientation. Finally for the fixed final ball
$$
 \|W(\tau)-W(a)\|_{2,B_{R-d}}
 \le\int_0^d\|\partial_\tau W(a+\epsilon s)\|_{2,B_{R-s}}\,ds
 \lesssim d\,\|d_X W(a)\|_{2,B_R}.                                 \tag{7}
$$
This proves (L30.1) under (1), with no radius restriction beyond
$R>d$, uniformly for smooth approximants satisfying the original
threshold. Pure time slopes $p^0=0$, $p^1=(b,0,0,0)$,
$0<|b|<1$ and zero perturbations give respective ratios
$((R-d)/R)^{3/2}$ and $d((R-d)/R)^{3/2}$ to the initial norm.
Thus no extra power of small $d$ is available in either line.

## 5. Sharp extension constant

Here is an independent extension for the optimal coefficients in
(L30.2). As in §3 use $z_*=0$, $r=|z|$. Take
$v=V-\bar V_{\partial B_R}$ and surface measure
$d\omega$ on the unit sphere. We first show
$$
 R\int_{\mathbb S^2}|v(R\omega)|^2\,d\omega
       \le\int_{B_R}|\partial_z V|^2\,dz .                          \tag{8}
$$
For polynomials the boundary values are finite sums of
restrictions of homogeneous harmonic polynomials. Indeed each
homogeneous polynomial of degree $l$ is a sum of
$r^{2k}H_{l-2k}$ with $H_j$ harmonic homogeneous of degree $j$.
Induct by decomposing its Laplacian first and lifting each
term via
$\Delta_z(r^{2k}H_j)=2k(2j+2k+1)r^{2k-2}H_j$ for $k\ge1$.
The remaining polynomial is harmonic. On the sphere distinct
degrees are orthogonal by Green's identity and
$\partial_r H_j=j H_j/R$ there. Write the mean-free boundary
value as $\sum_{j\ge1}Y_j(\omega)$ by degree. The harmonic
extension $\sum_{j\ge1}(r/R)^jY_j$ has gradient energy
$R\sum_{j\ge1} j\|Y_j\|_{2,\mathbb S^2}^2$ by integration by
parts, and the remainder has zero trace so its gradient is
orthogonal to this extension. This proves (8). For smooth
functions, cut off beyond the ball and convolve with Gaussians
of width tending to zero to converge in $C^1$ on the ball.
At each fixed width Taylor polynomials of the exponential
kernel converge with one derivative uniformly for both
variables on the compact sets in use, giving polynomial
approximations and hence (8).

Take $E(r,\omega)=(R/r)v(R^2/r,\omega)$ outside. Substituting
$s=R^2/r$ yields
$$
 \begin{aligned}
 \int_{r>R}|\partial_z E|^2\,dz
 &=\int_{\mathbb S^2}\int_0^R
    (|v+s\partial_s v|^2+|\nabla_{\mathbb S^2}v|^2)\,ds\,d\omega\\
 &=\int_{B_R}|\partial_z V|^2\,dz+
                R\int_{\mathbb S^2}|v(R\omega)|^2\,d\omega .
 \end{aligned}
$$
The cross term combines with $v^2$ to give $\partial_s(sv^2)$.
Cut off smoothly between $L_0$ and $2L_0$, $L_0>2R$, by a
profile between zero and one. Its derivative costs at most
$C R L_0^{-1/2}\|v\|_{\infty,B_R}$ in $L^2$ after multiplication
by $E$. Smooth at $R$ as in §3. The derivative of $E$ on the
collar is bounded by $C(\|\partial_z V\|_{\infty,B_R}
+R^{-1}\|v\|_{\infty,B_R})$, and the two values coincide at
$R$. Thus (4) holds with the extra $R^{-1}\|v\|_{\infty,B_R}$
inside its bound. First take $L_0$ large, then $\rho$ small.
By (8) the cost is
$$
 \|(w_*,\partial_z V_*)\|_2
 \le \big(3\|\partial_z V\|_{2,B_R}^2+\|w\|_{2,B_R}^2\big)^{1/2}
       +\eta .                                                       \tag{9}
$$
For $V=b\cdot z$ any subtraction leaves boundary values
$c'+R b\cdot\omega$. The exterior harmonic function
$c'R/r+(R/r)^2 R b\cdot\omega$ has least gradient energy there,
by integration by parts against the difference with any compact
extension. The outer face term is $O(r^{-1})$ as $r\to\infty$.
Its energy is
$4\pi R(c')^2+2R^3\int_{\mathbb S^2}|b\cdot\omega|^2d\omega
=4\pi R(c')^2+2|b|^2|B_R|$.
The interior already costs $|b|^2|B_R|$ in squared gradient
and the whole velocity energy on the ball. Small affine slopes
with arbitrary small constant velocity are exact timelike data.
This proves sharpness, including the necessity of an arbitrarily
small allowance at the sharp constant for compact extensions.

## 6. Cost of holding the mesh fixed

Even at $R=1$, take $p^0=0$, $p^1=(b,0,0,0)$ with $0<|b|<1/4$,
zero perturbations and face $a=0$. The exterior velocity cutoff
of §3 gives $w_*=b\chi_\rho$. For $0<\rho<1/100$, $s=1+\gamma$,
$$
 \|w_*\|_{H^s}\simeq |b|\rho^{1/2-s},\qquad
 Z(w_*)\simeq |b|\rho^{1/2-5/3}\sqrt{1+\log(1/\rho)} .              \tag{10}
$$
The $H^1,H^2$ bounds are $C|b|\rho^{-1/2}$ and
$C|b|\rho^{-3/2}$ by the collar volume. Interpolate for $H^s$.
For the weighted sum use these two bounds on $P_j w_*$ with
factors $\mu_j^{-1},\mu_j^{-2}$ respectively. Split at
$\mu_j\simeq\rho^{-1}$ and sum sixth powers. Before the
polynomial weight the exponents are $2/3$ below and $-1/3$
above the split, giving the asserted upper bound.

For the lower bounds translate by $y=5\rho(1,0,0)$.
At $1-3\rho<|z|<1-2\rho$ with $z_1/|z|>9/10$ both
$z+y,z+2y$ are outside $B_{1+\rho}$. Hence the second
difference has $L^2$ norm at least $c|b|\sqrt\rho$.
Its Fourier multiplier has modulus at most $C|y|^s|\xi|^s$.
At $s=5/3$ we can alternatively bound the norm by
$$
 C Z(w_*)\sum_{j\ge0}\min(1,\rho^2\mu_j^2)
             \mu_j^{-5/3}(1+j)^{-1/2}
 \lesssim Z(w_*)\rho^{5/3}(1+\log(1/\rho))^{-1/2}.
$$
Indeed split at $l=\lfloor\log_2(1/\rho)\rfloor$ and use
$(1+l)/(1+j)\le1+|l-j|$ against the geometric decay.
This proves (10) including the low output. The reflected
height can also cost an unbounded slope norm. For $V=bz_1$,
$R=1$ the same cap and translations have $\partial_1 V_*=b$
initially and
$\partial_1 V_*=b(2(1-\omega_1^2)/r-1)$ at both translates.
The bracket lies in $[-1,-0.62]$ there, so the same second
difference lower bound applies. These are costs of the
specific extensions. At large $R$ even the interior $L^2$
norm of a nonzero constant slope grows as $R^{3/2}$.
Taking $\rho\downarrow0$ before adapting (5) would thus
lose the hypotheses of (3).

## Boundary of the argument

The only separate smooth input on the cone is (1). The
comparison yields Cauchy control on shrinking balls for
smooth pairs. For a uniformly timelike distributional competitor
$\psi$ with continuous $H^{1+\gamma}$ perturbation slope and
the same limiting small trace, a subsequent question is whether
for smooth approximants $\phi_k$ from those data one has
$$
 \sup_{0\le s\le d}
 \|d_X(\psi-\phi_k)(a+\epsilon s)\|_{2,B_{R-s}}
       \stackrel{?}{\longrightarrow}0 .
$$
That assertion requires a rough comparison argument. Neither
the construction at rough regularity, a physical covering nor
the unrestricted endpoint is deduced here.

## Versions

The L9 files were checked against the derivation afterwards.
Only the reviewed modules and (1) enter as PDE inputs.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L30.md) | (L30.1)–(L30.2), part 2 | 810959CC36C1 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [L25](../tex/counting.tex) | eq:cnt-prop, proof of Lemma 3 | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | §1, Lemma 4, eq:sm-common | CF0679C22C1B |
| [L29](../tex/comparison.tex) | eq:cmp-chart, eq:cmp-flux, eq:cmp-energy, eq:cmp-weight, eq:cmp-tail, §4 | 55FF8359763C |
| [L29 review](L29-03-audit.md) | (A9)–(A10), physical transfer | 290589039669 |
| [L29 verdict](L29-04-result.md) | (1), (3), (4) | 731C2C35837B |
| [Earlier comparison](L9-02-comparison.md) | (3), (8), physical balls | 1EE5B2996E5D |
| [Earlier review](L9-03-audit.md) | (R11) | 27CBEF976556 |
| [Earlier verdict](L9-04-result.md) | (4) | D3BEFDE71535 |
