# L16-03 · Independent review of the one-form current

25 December 2026 · [Card](L16.md) · [Energy](L16-01-energy.md)
· [Geometry](L16-02-geometry.md) · [TeX](../tex/current.tex)
· [Review copy](../review/2026-12-25-current.html)

I derived the current, first variation and slope density from the
card and the frame and source modules before reading the two
calculations or the manuscript. The following verdicts concern
the given smooth graph. The last section gives a separate test of
the sharper slope estimate.

| Statement | Referee verdict |
|---|---|
| (L16.1), TeX (2.2), (2.9)–(2.10) | Supported from any single finite trace, with strong continuity through the faces. |
| (L16.2), TeX (2.3)–(2.4), (2.8) | Supported, including absolute continuity and the a.e. derivative bound at $\zeta=0$, with coefficient one for finite arrays. |
| First variation and TeX (4.1) | Supported. The order $\delta_p$ is attained uniformly over admissible planes. |
| (L16.3), TeX (3.2)–(3.3), four columns | Supported with one exponential and only the spatial derivative at the starting slice. |
| (L16.3), TeX (3.1)–(3.6), slope | Supported with factor $1+C\delta_p$ and no mass hypothesis. |
| Control of the slope ball by the derivative supremum alone | False on exact finite-energy graphs in both derivations and TeX §4.2. |
| Additional bracket and null tests of L16-02 | Supported within the indicated scopes. The plane wave is a local calculation. |
| Slope sharpness in [L16-02b](L16-02b-slope.md) | Supported on exact graphs, also by (R3) below. |

I found no blocking gap in these manuscript claims. The first
unsupported step in extending the older fixed-cutoff proof to the
new hypotheses would be to send its boundary error to zero before
obtaining a global bound. The moving cutoff repairs that step.

## Hypotheses and uniformity

Use the fixed slice-preserving chart $y=C_pX=(t,x)$ of frame (1.2),
$\phi=c_0+p\cdot X+F(C_pX)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$\ell=C_p^{-T}p$, $q=dF\in C(J,H^\infty)$ from a smooth exact graph.
Take $J$ a closed interval, $0<|J|\le1$, $2/3\le\gamma\le3/4$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$,
$\delta_p=E(|p|+E)$, and $\mathcal I(I)=\int_I B^2\,dt$ with
$B^2=\sum_{j\ge0}2^j\|P_jq\|_\infty^2$ including the ball.
All norms are positive component norms in $dt,dx$ unless indicated.
The upper bounds allow arbitrary $s,t\in J$, either order, and
every finite array with the Euclidean norm inside the function
norms. Constants and the common threshold use only $A_1,q_1,\chi$.
Fixed examples below use fixed profiles. No bound on the higher
norms enters the estimates.

Write $H=\mathbf g^{-1}=H_q$, $\varrho=\varrho_q$, $T=-nHdt$,
$\partial_t=nT+\beta_{\rm sh}$, $dV_{\mathbf g}=\varrho\,dt\,dx
=n\,dt\,d\mu_g$. Frame (2.5) costs at most
$C\|(2^{-j(\gamma-1/2)})_{j\ge0}\|_{\ell^2}E\lesssim E$ for
$\sum_j\|q_j\|_\infty$. The solved time row at high input $k>j$
in (E1) costs $C2^j(1+E)\|q_k\|_\infty$ upon moving the spatial
derivative to the kernel or to the coefficient in $L^3$. In
particular frame Lemma 1 controls every slot of $\mathbf D e$ by
$CB^2$ through the faces. Smoothness gives finite $\mathcal I(J)$.
For example $B^2\lesssim\sum_j 2^{4j}\|P_j q\|_2^2$ by Bernstein.

In the ordered product defining $Y_j$, replacing $U_{s_k}$ by
$\ell^\sharp=m^{-1}\ell$ in all terms of degree one in the
deviations costs $O(E^2)$, and the higher terms sum to
$O(\delta_p^2)$. The linear terms cancel in the Gram matrix,
so $e=I-\ell^\sharp\otimes q+O(E^2)$. Since $|\ell|\simeq|p|$,
both (E2) and (G1) hold. It suffices to reduce the frame
threshold so that $C\delta_p$ is small for all the finitely many
coercivity, speed and coefficient comparisons below. In particular
$Q(p+C_p^Tq)\ge Q_p/2$, $-H^{00}\ge1/2$ and all the slice and
frame changes of basis are uniformly bounded with bounded inverses.

## The current and the first global estimate

For one real form put $z_a=G(e_a)$, $Y=e_0$, $(f_G,K)=\mathcal LG$.
Use the Lorentzian contraction in $S=G\otimes G-\mathbf g H(G,G)/2$.
Differentiating the second term contributes $-G^\alpha\mathbf D_\beta
G_\alpha$ to the divergence. Thus for $\mathfrak j=-S^\sharp(Y)$,
$$
 \begin{aligned}
 \varrho^{-1}\partial_\alpha(\varrho\mathfrak j^\alpha)
 &=-z_0 f_G-G^\alpha Y^\beta K_{\alpha\beta}
    -\tfrac12 S^{\alpha\beta}\,{}^{(Y)}\pi_{\alpha\beta},\\
 2\mathfrak j&=|z|^2 e_0-2z_0\sum_i z_i e_i .
 \end{aligned} \tag{R1}
$$
The deformation is the sum of the two transposed derivatives.
The second line is causal and future or zero, also after summing
over real and imaginary parts and all columns. Set
$d=2\varrho\mathfrak j^0$, $V^i=2\varrho\mathfrak j^i$ and
$D=\partial_t d+\partial_i V^i$. Since $T^\flat=-n\,dt$,
$d\,dx=2S(T,Y)d\mu_g$. The conormal $dt$ gives the positive
upper face and $-dt$ gives the negative lower face.

For any spatial covector $\xi$, subtract $n\mathfrak j^0 T$
from the current to obtain a spatial vector of $g$-length at
most $n\mathfrak j^0$. Hence
$$
 |\xi\cdot(V+\beta_{\rm sh}d)|\le n|\xi|_{g^{-1}}d,\qquad
 |V|\le(1+C\delta_p)d\le2d .
$$
The expression for $2S(T,Y)$ just before TeX (2.7) expands to
$\tau_*(h^2+\sum_i h_i^2)+2vh h_1$, with $\tau_*-v=1/(\tau_*+v)$
bounded below. Thus $d\simeq |G|^2$. By Cauchy–Schwarz in (R1),
$|D|\lesssim B^2d+\sqrt d\,|\mathcal LG|$ independently of array length.

Assume only local $C^1$ regularity through the time faces,
$G(s)\in L^2$ and $\mathcal LG\in L^1_JL^2$. Traverse
$t=s+\sigma r$, $\sigma=\pm1$, $0\le r\le1$, $t\in J$. For
$R>3$ use the nonincreasing cutoff $\vartheta$ of TeX (2.9).
The derivative of $\int\vartheta(|x|+2r-R)d(t,x)\,dx$ has
boundary contribution
$$
 \int\vartheta'(|x|+2r-R)
      \left(2d+\sigma\,x\cdot V/|x|\right)\,dx\le0 .
$$
The interior term is $\int\sigma\vartheta D\,dx$. This gives
(E7) and its analogue preceding (G4) on compact supports.
For the square root regularized by $+\zeta^2$ inside the root,
the integrating factor is $\exp(-C\int_0^r B(s+\sigma r')^2dr')$.
Send $\zeta\downarrow0$ and exhaust by increasing $R$.
Monotone convergence works for each time, giving (E8) and (G4)
with the same bound simultaneously on both sides of $s$.

The error $CR^{-1}\int_J\|G(t)\|_2^2dt$ in L1-01 (C4) and
L6-04 before (10) is now finite and tends to zero. Their original
hypotheses already gave that finiteness. Also $D,V\in L^1_{t,x}$.
Consequently the fixed exhaustion gives TeX (2.10) for every
pair of times, and absolute continuity of $\mathcal M=\int d\,dx$.
Weak $L^2$ continuity follows by approximation by compact tests.
For $t_l\to t$, subtract the convergent mass on a fixed ball from
the convergent total masses. By coercivity this makes the
$L^2$ tails uniformly small for large $l$ as the ball grows.
Local continuity on that ball proves strong continuity. Freezing
the face matrix as in L16-02 also works since frame convergence
through one derivative gives continuity in $L^\infty_x$ in time.

For $\zeta>0$ divide the bound on $|\mathcal M'|$ by
$2\sqrt{\mathcal M+\zeta^2}$. After integration and passage to
zero this bounds the absolute increment of $\sqrt{\mathcal M}$
by $C\int_I (B^2\|G\|_2+\|\mathcal LG\|_2)\,dt$ for each
interval $I$ between the times. This proves absolute continuity
and the a.e. derivative bound at zero regularization as well.
In particular no constant multiplies the starting square root.

## The first variation and the examples

In (R1) one has $e_a^0=\delta_a^0+\ell_0 q_a+O(E^2)$ with $q_a$
a coordinate component here. The linear term $-\ell_0 q_{\rm t}$
in $\varrho$ cancels $+\ell_0 q_{\rm t}$ in $e_0^0$. Thus
$$
 d-|z|^2=(\ell_{\rm sp}\cdot q_{\rm sp})|z|^2
        -2\ell_0 z_0\,q_{\rm sp}\cdot z_{\rm sp}+O(E^2)|z|^2 .
 \tag{R2}
$$
This checks (E5) with $\ell^0=-\ell_0$, (G6) and TeX (2.8).
Integrate and divide by the sum of the two norms when positive.
Comparing the endpoints costs at most $C\delta_p\sup_I\|G\|_2$,
which gives (2.4). For L2-04 after (6) the bound by
$C(\delta_p+\mathcal I(J))D_j$ follows **conditional on** its
estimates for $V^\iota,\mathcal LG^\iota$. This check concerns
the face comparison only.

For the exact tests, frame (3.1) with input Fourier radius one
bounds the degree $k$ term in $H^{1+\gamma}$ by
$C\alpha k^{-2}2^{-k/2}$ on $|t|\le(\log 2)/2$. Its Fourier
radius is at most $k$, so each fixed higher norm of the slope
costs at most $C_l\alpha$ after summation. The proof works for
every admissible plane by the common analytic coefficient ball
and the same symmetric matrices at zero. The solved rows give
the time derivatives. With $\alpha$ sufficiently small these are
smooth exact timelike graphs. The fixed directional profiles can
be taken as rotations of a single profile.

For $q(0)=(0,v)$ supported in the unit Fourier ball, only $Y_0$
is needed. Set $c=Q_p^{-1}$, $A=1+\ell_{\rm sp}\cdot v$.
Then $\varrho^2=A^2+c|v|^2$ and the Gram matrix is
$m-a_q^2q\otimes q$. The spatial normalization along $v$ is
$\varrho/A$. Since $\partial_{q_{\rm t}}\log\varrho
=-\ell_0 A/\varrho^2$, one gets $e_0=\partial_t$,
$e_i^0=\ell_0v_i/\varrho$. Substitution of the unit frame
profile of TeX §4.1 gives (G8) and (4.1) exactly. Both terms
are nonnegative, and on its support their sum dominates
$c_*\alpha(|p|+\alpha)a^2$ for a uniform $c_*>0$. The sum of
the norms is comparable to one. These tests realize (R2) even
when $|p|$ tends to zero with $\alpha$. The form specified in
the dual frame is spatially compact and has finite sources.
No lower bound for a special subclass of homogeneous forms is
claimed here.

The opposite frequency extreme in TeX §4.2 gives
$\|P_0 q(0)\|_2=\alpha$ and $\|\partial_x q(0)\|_2=O(\alpha r)$.
The spatial-height variant of L16-02 gives the same orders.
Each degree $k$ actually has radius at most $kr$ there, so
the derivative supremum is $O(\alpha r)$ by direct summation
and the solved row. This verifies the failure as $r\downarrow0$
independently of the Codazzi estimate.

## The two graph applications

For each $b=0,\ldots,3$, source §1.2 gives symmetry of
$\mathbf D\Theta$ and zero trace. Thus for $G^{(b)}=\Theta(\cdot,e_b)$
the divergence is $H^{\alpha\beta}\Theta(\partial_\beta,\mathbf D_\alpha e_b)$
and the curl is the antisymmetric difference of the same uncontracted
expression, in order $\alpha,\beta$. Equivalently subtract
$m^{ca}\Theta(\mathbf D_{e_c}e_a,e_b)$ in the scalar trace of
source (1.6) and $\Theta([e_c,e_a],e_b)$ in its curl. This verifies
(E10), (G9) and TeX (3.3). The argument never differentiates
the truncated time row of source (1.7).

In the horizontal sign test of L16-02 the spatial map is
$I+(a-1)vv^T/|v|^2$, $a=(1+|v|^2)^{-1/2}$. At $v=\alpha dx^1$
the connection changes $\partial_2 e_2=(a-1)\partial_1$ to
$(a-1+\alpha^2 a^2)\partial_1=(1-a)e_1$. Also
$[e_2,e_1]=-(1-a)e_2$. Consequently the scalar curl adds
$-\alpha a(1-a)$ to $\alpha a^3(1-a)$, reversing its sign.

The solved time row and $\Theta=a_q\partial q$ give
$|w|\simeq|\Theta|\simeq|\partial_x q|$. The array has source
bounded by $CB^2|w|$, integrable in $L^1_JL^2$ by the given
regularity. Its summed mass satisfies
$|\mathcal M_*'|\le CB^2\mathcal M_*$. One integrating factor
suffices in both orientations. Also $\mathcal Lq=0$ by frame
(1.5) and the trace equation, as observed in L16-01.

For the slope put $A=1+m^{-1}(\ell,q)$, $R(q)=\varrho-A$.
The two-column determinant gives
$\varrho^2=A^2+c\,m^{-1}(q,q)$ since $m^{-1}(\ell,\ell)=1-c$.
Independently, twice differentiating the determinant using frame
(1.4) gives $d^2 R(q)=\varrho a_q^2 H$. This proves
$\partial_\alpha R_{v_\alpha}(q)=0$ by the trace equation.
Closure gives conservation of the coordinate density
$\mathfrak h^\alpha=\delta^\alpha_0R-q_{\rm t}R_{v_\alpha}$.
With $z=q_{\rm t}$ and $v=q_{\rm sp}$, direct elimination of
$R_{v_0}$ yields
$$
 \varrho\mathfrak h^0=(1+\ell_{\rm sp}\cdot v)(A-\varrho)+c|v|^2
 =c\,\frac{(1+\ell_{\rm sp}\cdot v)z^2+
                 (\varrho-\ell_0z)|v|^2}{\varrho+A}.
$$
Thus $\mathfrak h^0=(c/2)(1+O(\delta_p))|q|^2$ uniformly and
$|\mathfrak h^{\rm sp}|\lesssim|q|^2$. The integral against $dx$
is conserved by the fixed exhaustion since $\sup_J\|q\|_2\le E$.
Taking square roots of the ratio of the two coercivity bounds
gives $1+C\delta_p$ in TeX (3.2). Projection to the ball uses
the $L^2$ multiplier bound alone.

For the additional null checks of L16-02 decompose
$Hdv=\rho L+(\lambda-\rho)T$ with $\lambda=-T(v)>0$,
$\rho=|\nabla v|_g>0$. The defect coefficient is
$\lambda-\rho=-H(dv,dv)/(\lambda+\rho)$. Completing the square
in $S(L,Y)$ uses $\mathbf g(Y,Y)=-1$. At an exact level,
$\rho=b^{-1}$ cancels $b$ in $nb\,dt\,d\mu_\gamma\,du$ and the
outward conormal for $\{u\ge u_*\}$ has the minus sign. The
level-weight estimate follows by bounding only the positive
defect against $\varrho\,dt\,dx$. For $q=\kappa(u)\xi$,
$\xi=du=dx^1-dt$, one gets $H\xi=\xi^\sharp/A$, $b=A/n$
and $\partial_\kappa Z=U_q/A$ for the proposed parallel frame.
Then $\partial_\alpha(\varrho\mathfrak j^\alpha)/\varrho=2hh'/A^2$
for $G=h(t)\xi$, half from each source in (R1). This is a local
test on a parallel frame, with no global trace assertion.

## The first separate estimate

The preceding proof leaves
$$
 \left(\sum_{j\ge0}2^{2j\gamma}
             \sup_J\|P_jw(t)\|_2^2\right)^{1/2}
 \stackrel{?}{\lesssim} e^{C\mathcal I(J)}
                      \|q(s)\|_{H^{1+\gamma}} .
$$
Even granting a weighted slice bound, disjoint unit time bumps
in $m$ weighted coordinates cost $\sqrt m$ on this left side
and one with the time supremum outside the sum. This numerical
test leaves the graph question separate. A testable repair
requires an estimate on each projected equation including the
time derivative in $[e_c,P_j]w$ or a comparison with commuting
averages, together with reconstruction. No propagation or
unweighted endpoint result is used here.

## Separate test of the slope factor in TeX (3.2)

This additional calculation tests the full slope norm, independently
of the choice of multiplier for one-forms. For each admissible plane,
each $\sigma=\pm1$ and every sufficiently small $\alpha>0$, the
following examples on $J$ between $0$ and $\sigma(\log 2)/2$ have
$E\simeq\alpha$. For fixed $h_0>0$ sufficiently small they satisfy
$$
 \frac{\|q(\sigma h_0)\|_2}{\|q(0)\|_2}
       \ge 1+c_*\,\alpha(|p|+\alpha),\qquad c_*>0 .              \tag{R3}
$$
All thresholds and $h_0,c_*$ are uniform in $p,\gamma,\sigma$.

Write $z=q_{\rm t}$, $v=\partial_x F$, $\kappa=\ell_0$,
$l=\ell_{\rm sp}$ and $\mathcal P(t)=\tfrac12\partial_t\|q(t)\|_2^2$.
Integration by parts and the solved time row give
$$
 \mathcal P=\int z(\partial_t z-\operatorname{div}_x v)\,dx,\qquad
 \partial_t z-\operatorname{div}_x v
 =-\frac{2H^{0i}\partial_i z+
       (H^{ij}+H^{00}\delta_{ij})\partial_i v_j}{H^{00}} .
 \tag{R4}
$$
The coefficients on $\partial_x q$ in (R4) vanish at $q=0$.
Their linear terms come from
$H=m^{-1}-\ell^\sharp\otimes q^\sharp-q^\sharp\otimes\ell^\sharp+O(|q|^2)$,
with flat sharps. Before integration they give
$2z[(\kappa v+zl)\cdot\partial_x z-l_i v_j\partial_i v_j
-\kappa z\operatorname{div}_x v]$. Hence
$$
 \mathcal P_3=-3\kappa\int z^2\Delta_x F\,dx+
                    l\cdot\int |v|^2\partial_x z\,dx .           \tag{R5}
$$
Here $\Delta_x$ is the flat spatial Laplacian. At $p=0$ the exact
integrand of $\mathcal P$ is
$z(2z v\cdot\partial_x z-v_i v_j\partial_i v_j-z^2\Delta_x F)/(1+|v|^2)$.
Denote the integral of its numerator by $\mathcal P_{4,0}$.

For the profiles below, uniformly throughout $J$,
$$
 \mathcal P=\mathcal P_3+\mathcal P_{4,0}
       +O(|p|\alpha^4+\alpha^5),\qquad
 |\partial_t\mathcal P|\lesssim \alpha^3(|p|+\alpha).           \tag{R6}
$$
Indeed the degree-two coefficients in (R4) differ from those at
$p=0$ by $O(|p|)$ by Taylor expansion near zero tilt and uniform
boundedness away from zero tilt. The higher error in the
coefficients is $O(|q|^3)$. The series bound above gives
$\|q\|_{H^4}+\|\partial_t q\|_{H^3}\lesssim\alpha$ by the solved
rows. Use $L^2$ on $z,\partial_xq$ and $L^\infty$ on coefficients.
In differentiating (R4) the coefficient and its time derivative
both cost $C\alpha(|p|+\alpha)$ since its slope differential
is $O(|p|+|q|)$. This proves (R6) without differentiating a
big-O estimate.

Fix a nonconstant radial nonnegative real Schwartz $\psi$ with
Fourier support in $|\xi|<1/4$, for instance the square of a
real radial Schwartz function supported in frequency below $1/8$.
Take a large fixed $M$, chosen below.

* If $|\kappa|\ge |l|$ or $|\ell|\le M\alpha$, use
  $F(0)=s_*\alpha\psi$, $z(0)=\sigma s_* K\alpha\psi$,
  $s_*=\pm1$ with $\sigma s_*\kappa=|\kappa|$. Put
  $I_b=\int\psi^b|\partial_x\psi|^2\,dx>0$ for $b=1,2$ and
  $J_*=\int\psi\,\partial_i\psi\,\partial_j\psi\,\partial_{ij}\psi\,dx$.
  Parity kills the spatial tilt term. By integration by parts,
  $$
   \sigma\mathcal P_3(0)=6|\kappa|K^2 I_1\alpha^3,\qquad
   \sigma\mathcal P_{4,0}(0)=(5K^3 I_2-KJ_*)\alpha^4 .
  $$
  Choose a fixed $K>0$ making the last coefficient positive.
  For dominant temporal tilt the error of (R6) is absorbed by
  these two terms. In the small-tilt case it is $O_M(\alpha^5)$.
* If $|l|>|\kappa|$ and $|\ell|>M\alpha$, put $d_*=l/|l|$,
  $Z=|\partial_x\psi|^2$ and use $F(0)=s_*\alpha\psi$,
  $z(0)=-\sigma\alpha\,d_*\cdot\partial_x Z$. Choose the sign
  $s_*$ to make the temporal term in $\sigma\mathcal P_3(0)$
  nonnegative. The other term is exactly
  $|l|\alpha^3\int|d_*\cdot\partial_x Z|^2dx$ by integration
  by parts. The integral is positive and independent of direction
  by radial symmetry. The remaining terms are $O(\alpha^4)$.
  Fix $M$ large enough to absorb them since $|l|>M\alpha/\sqrt2$.

The profiles have compatible initial slopes in the unit Fourier
ball with norms comparable to $\alpha$ uniformly. In both cases
$\sigma\mathcal P(0)\gtrsim\alpha^3(|p|+\alpha)$.
By (R6) half this lower bound persists up to a common $h_0$
along the traversal. Integrate and divide the difference of
squared norms by $\|q(0)\|_2(\|q(\sigma h_0)\|_2+\|q(0)\|_2)
\simeq\alpha^2$ to get (R3). This tests the excess above one
in the full slope bound. It makes no claim of exponential
sharpness for the four columns.

I separately checked [L16-02b (S1)–(S5)](L16-02b-slope.md).
Its spatially tilted example has $z$ and $v$ odd and
$\partial_x v$ even, so both quartic terms integrate to zero.
This permits the smaller split $|l|>|\kappa|+\alpha$ in that
derivation. The factor $-5/3$ in (S4) comes from integrating
$2z^2 v\cdot\partial_x z$ once and adding $-z^3\Delta_x F$.
In the radial case $\int\psi^2\Delta_x\psi=-2I_1$ and
$\int\psi^3\Delta_x\psi=-3I_2$. These distinguish the cubic
and quartic coefficients in the two tests.

## Versions checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L16.md) | (L16.1)–(L16.3) | 13AADEB1C4D1 |
| [Conventions](../notes/notation.md) | Chart, frame and spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | (1.1)–(1.6), Lemma 1, (2.5), (2.8), (2.10), §3.1 | B24472725A08 |
| [Source](../tex/source.tex) | §1.2, (1.6)–(1.7) | 002E316EA05A |
| [Older current](L1-01-current.md) | (C1)–(C10), local signs after (C12) | 5E965E162F25 |
| [L1](L1-04-result.md) | (1), (3), excluding reconstruction (2) | C6F2E0B6C6CA |
| [L2](L2-04-result.md) | Face comparison after (6) | D13B131FD99B |
| [L6](L6-04-result.md) | Hypotheses on $G$, trace proof through (10) | 314073B00788 |
| [Energy](L16-01-energy.md) | (E1)–(E12), both tests | 685B3CA97BB0 |
| [Geometry](L16-02-geometry.md) | (G1)–(G10), sign, ball and null tests | CA309517A754 |
| [Slope supplement](L16-02b-slope.md) | (S1)–(S5) | 6ADD73D387C5 |
| [Manuscript](../tex/current.tex) | §§1–4, Lemmas 1–2, (1.1)–(4.1) | 726E074326D3 |
| [Style](../../tex/krs.sty) | KRS commands and shared theorem counter | 96D39B73944D |
| [Review copy](../review/2026-12-25-current.html) | Labels, links and formula annotations | 0BA5B5FA1001 |

I checked the local source locators and numbering. The review copy
matches the source in all 31 labels and 234 formula annotations.
The 27 TeX references and the local links resolve. Native TeX
compilers were unavailable, so typeset layout remains unchecked.
