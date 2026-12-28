# L6-03 · Independent review of annular observation

24 December 2026 · [Question](L6.md) · [Conventions](../notes/notation.md)

## Independent calculation

I tested (L6.1)–(L6.3) and the Codazzi localization below from the
card and the audited inputs before reading the proposed proofs.
All four statements are supported on a given smooth exact graph.

Take the affine chart $y=C_p X$ of the original slices, renamed
$(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$, $Q(p+C_p^Tq)\ge Q_p/2$,
$q=dF\in C(J,H^\infty)$, $2/3\le\gamma\le3/4$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$. Use closed
$K\subseteq I\subseteq J$, $0<|K|\le |J|\le1$, dyadic
$\lambda=2^j\ge2$, $r=\lambda^{-1}$, $1\le M=\mu_k\le\lambda$.
Use [L5-04 (1)](L5-04-result.md) on $I$ with one interior anchor
$t_*$ for every restriction and sign, and $\mathcal I(I)\le\eta_0$.
Constants and smallness thresholds are uniform as in [L6](L6.md),
including $\lambda/M$ unbounded. The first two estimates need no
optical budget. Write $L_p=|p|+E$, $\delta_p=L_p E$ and
$\delta=\gamma-1/2$. Use positive component norms in $dx,dt$.
Only observation uses a finite positive measure $\sigma$ on $K$.

### Traces

Let $G$ be any locally $C^1$ one-form up to the faces with
$\mathcal E_K(G)=\sup_K\|G\|_2+\|\mathcal LG\|_{L^1_KL^2_x}$
finite. A trace issue precedes the estimates since
[L1-01 (C5)](L1-01-current.md) assumes strong continuity.
Apply (C1)–(C4) first with a spatial cutoff of radius $R$ to the
real and imaginary parts. Use $Y=e_0$, $T=-nH_q\,dt$,
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
The sum of the two integrals of $S[G]\!(T,Y)d\mu_g$ is a uniformly
positive quadratic form in $dx$ by (C3), including the mixed term
with the shift. The cutoff error is $O(R^{-1}|K|E_G(K)^2)$.
The other terms are dominated after spatial integration by
$C(B^2 E_G(K)^2+\|\mathcal LG\|_2 E_G(K))$. Thus the face energy
is absolutely continuous for the actual representatives. Local
continuity and the uniform $L^2$ bound give weak continuity by
density. The positive matrix of the form varies continuously in
$L^\infty$ on the fixed smooth graph by L0. Freezing it at any
limit time gives convergence of norms there, hence strong $L^2$
continuity. This proves (C5) here too, in both directions from
any time. In particular no trace is discarded at an atom.

### The frozen slope and frame

Use the cells and windows of L6.A, with $r\le |K|$, so
$r\le |W_m|\le9r$. At a minimizing time $s_m$,
$\sqrt r B(s_m)\le\eta_m$, $\eta_m^2=\mathcal I(W_m)$.
Set $v=v_x=s_j(s_m,x)$, $A=A_x=e^{(j)}(s_m,x)$ and
$\omega_y=1+|y-x|/r$ in this calculation. From L0 (G3)–(G5),
$$
 \|q-s_j\|_\infty\lesssim\sqrt r B,\qquad
 \|\partial s_j\|_\infty\lesssim r^{-1/2}B.
$$
These give $|q(s_m,y)-v|\lesssim \omega_y\eta_m$. For $h=q-v$ set
$$
 R_v=\varrho_q-\varrho_v-d\varrho_v[h],\qquad
 J_v^\alpha=\delta^\alpha_0 R_v-h_{\rm t}\partial_{q_\alpha}R_v .
$$
The frozen $v$ is constant in all differentiations.
By $dq=0$ and L1 (C8), $\partial_\alpha J_v^\alpha=0$.
Since $d^2\varrho_0=Q_p^{-1}m^{-1}$,
$J_v^0=(2Q_p)^{-1}|h|^2+O(E|h|^2)$,
$|J_v^i|\lesssim |h|^2$. This is a coordinate density in $dt\,dy$.
For $W=r^{-3}\omega_y^{-12}$ we have $|\partial_y W|\le12W/r$
almost everywhere. Integration with a cutoff and passage to the
limit are valid since $W$ is integrable and $h$ bounded.
Consequently $|\partial_s\int W J_v^0|\lesssim r^{-1}\int W J_v^0$.
Both directions cost a fixed exponential over $W_m$. Thus
$\|q(s)-v\|_{x,r}\lesssim\eta_m$ for every $s\in W_m$.

The full partial-frame derivative in L0 (G8)–(G9) costs
$O(E\Lambda_j)$ covariantly. Restoring the coordinate derivative
adds $O(L_p\Lambda_j)$. Spatial integration at $s_m$, followed by
time integration at $y$, gives
$|e^{(j)}(s,y)-A|\lesssim L_p \omega_y\eta_m$ and
$|s_j(s,y)-v|\lesssim \omega_y\eta_m$. For $l>j$ the projection and Gram
steps in (G6)–(G9) give on each slice
$$
 e^{(l)}-e^{(l-1)}
  =-U_q\otimes(q_l e)+O(E\mu_l^{-\delta}|q_l|).                  \tag{R1}
$$
Indeed the Gram change costs $O(|q_l|^2)$, and replacing
$U_{s_l},e^{(l-1)}$ by the terminal coefficients costs
$O(\sum_{i\ge l}\|q_i\|_\infty)$ in the linear coefficient.
Every $P_l$, $l>j$, and $\mathsf S_j$ is bounded in $L^2(W\,dy)$
by the sixth moment of its absolute kernel, using
$\omega_z/\omega_y\le1+|y-z|/r$. Apply them to $q-v$. Sum the common
linear term as $q-s_j$ and the errors absolutely, using
$\delta\ge1/6$. This proves (L6.1), with zero frame error for
$L_p=0$.

### Projection and the stationary columns

For a fixed $t\in C_m\cap K^\iota$ work at one output point $x$.
Keep $v,A$ constant until after convolution. Put
$Y_s(x)=\|G(s)\|_{x,r}$, $Z_s(x)=\|\mathcal LG(s)\|_{x,r}$.
Every smooth matrix multiplier on a fixed enlarged annulus with
uniform derivatives has kernel bounded by $C_N r^{-3}\omega_y^{-N}$
at $(x,y)$. Its spatial derivative before parameter evaluation
costs $C/r$ more. We use these bounds also after shifts of size $r$.

Use the coordinate matrices
$$
 D_qG=(-\varrho_q H_q^{0\beta}G_\beta,G_i),\qquad
 R_q^iG=(\varrho_q H_q^{i\beta}G_\beta,(\delta_{ih}G_0)_{h=1}^3).
$$
For $\mathcal LG=(f,dG)$ put $S=(-\varrho_q f,(dG)_{0i})$.
Direct divergence and curl give
$\partial_t D_qG=\partial_i R_q^iG+S$. For $U=D_v^{-1}D_qG$,
$$
 (\partial_t-D_v^{-1}R_v^i\partial_i)U
  =D_v^{-1}\partial_i(R_q^iG-R_v^iU)+D_v^{-1}S .               \tag{R2}
$$
Both $U-G$ and $R_q^iG-R_v^iU$ are bounded by
$CL_p|q-v||G|$ pointwise. Projecting these products costs
$CL_p\eta_m Y_s(x)$ by weighted Cauchy–Schwarz, including
inputs above the output. Strong traces and (R2) in distributions
give the integrated equation after smooth annular projection.
Equivalently, the projected time derivative belongs to $L^1_s L^2_y$
for fixed parameters, so Duhamel applies in that band.

Write $\mathcal T^0$ for the translation average with kernel
$\varrho_v r^{-4}K^\iota(A^{-1}h/r)$ in $dh=d\tau\,dz$,
$h=(\tau,z)$. Its integral vanishes by $\det A=1/\varrho_v$.
For $P=(t,y)$ and $R=P+h$ the actual chord and this test have
support in $|h|<r/3$, $r/64<\iota\tau<r/8$ by L2 and smallness.
Along the two vertical segments through $s_m$ and the intervening
spatial segment,
$$
 |F(R)-F(P)-v(h)|\lesssim r \omega_y\eta_m .
$$
Here each integrated tail costs
$\int_{W_m}\sqrt r B\lesssim r\eta_m$.
The same estimate holds replacing $v$ with $s_j(P)$. Thus the
profile argument error is $O(L_p \omega_y\eta_m)$ by L2.A.
The density difference at $R$ has weighted norm $O(L_p\eta_m)$.
Its local mean over $|z|<r$ costs at most $CL_p \omega_y^6\eta_m$.
The frozen denominator is one, and L2-04 (4) bounds the actual
denominator away from zero by its preceding comparison. Hence
$|\alpha(P)|\lesssim L_p \omega_y^6\eta_m$. For any of the smooth
multipliers above, the projected error between
$G_*^\iota=e^{-T}\mathcal T_j^\iota(e^TG)$ and $\mathcal T^0G$
at $(t,x)$ is bounded by
$$
 C L_p\eta_m\,r^{-1}\int_{W_m}Y_s(x)\,ds .
$$
Indeed subtract the two frames at $P,R$ from $A$ one at a time.
For fixed $z$ the two weights at $y,y+z$ are comparable.
Apply weighted Cauchy–Schwarz to each frame or density error
times $G(s,y+z)$. The polynomial losses on the other terms are
absorbed by choosing $N\ge24$. The constant matrices cancel.

With $\zeta=\xi/\lambda$ the multiplier for the frozen average
of the homogeneous evolution in (R2) is
$$
 H(\zeta)=\varrho_v\int K^\iota(A^{-1}\theta)
     e^{\mathrm i\theta_{\rm sp}\cdot\zeta}
     \exp(\mathrm i\theta^0D_v^{-1}R_v^i\zeta_i)\,d\theta .
$$
At $v=0,A=I_4$ the real matrix in the exponential has eigenvalues
$\pm|\zeta|,0,0$ before multiplication by $\mathrm i\theta^0$.
The time factors have real parts at least $\cos(3/16)$, with
value one on each stationary column. The spatial factor is at least
$|\zeta|^2\cos(3/4)$ for $1/3\le|\zeta|\le3$ by L2.B.
Compactness gives a smooth inverse on this annulus by perturbation,
without choosing perturbed eigenvectors. Use $\chi_1 H^{-1}$,
$\chi_1$ smooth, compactly supported in the open annulus and
one on the support of $\pi$.

Apply $(\chi_1 H^{-1})(rD_x)\Pi_\lambda$ to both averages.
For the frozen one integrate (R2) over each signed time shift.
All intermediate propagators are smooth on the enlarged annulus
since $\lambda|\tau|\le1$. The divergence derivative on the
projected kernel costs $1/r$ and the source costs no derivative.
This gives
$$
 |\Pi_\lambda G(t,x)|\le C\int r^{-3}\omega_y^{-12}
       |\Pi_\lambda G_*^\iota(t,y)|\,dy+
 C L_p\eta_m\left(Y_t(x)+r^{-1}\int_{W_m}Y_s(x)\,ds\right)
 +C\int_{W_m}Z_s(x)\,ds.                                       \tag{R3}
$$
The sign of the time shift changes only the direction of integration.
Since $\|Y_s\|_2+r^{3/2}\|Y_s\|_\infty\lesssim\|G(s)\|_2$ and
likewise for the source, the last two terms interpolate to cost
$r^{-1}$ times their data at $z=6$. The first term is a fixed
integrable majorant at each of $z=2,6,\infty$. This proves (L6.2).

### Absorption with arbitrary observation measures

On either closed half of $K$ write $V=G_*^\iota$. L2-04 (4)–(5)
are scalar kernel estimates, applicable to $e^TG$ without a
Codazzi assumption. The frame trace and curl before commutation
are the frame entries of $\mathcal LG$ plus $O(B^2)|G|$ by
L1 (C2). The commutator costs $C\mathcal I(K) E_G(K)$ by (5)
and Fubini at fixed displacement. The reconstruction subtracts
the corresponding connection and bracket for $V$. Thus, with
$E_0=E_G(K)$ and $F_0=\mathcal F_G(K)$,
$$
 E_V(K^\iota)\lesssim E_0,\qquad
 \mathcal F_V(K^\iota)\lesssim F_0+\mathcal I(K)E_0.             \tag{R4}
$$
Interior kernel support and local differentiation give admissibility
up to both faces. The trace argument applies. By (4) and the
$O(\delta_p)$ frame deviations, the difference from the flat
spacetime convolution costs $C\delta_p E_0$ uniformly in time.
For the sharp spatial band projection $P$ on
$a\lambda\le|\xi|\le b\lambda$, $0<a<1<b$, the flat spatial
factor has size at most $C(a^2+b^{-1})$ outside the band.
In particular $\|(1-P)V(s)\|_2\lesssim
(\delta_p+a^2+b^{-1})E_0$ on the entire half.

Choose an interior $s$ by averaging $\|d_x V_{\rm sp}\|_2$
over the half in $dt$, with cost at most $4\mathcal F_V/|K|$.
Set $w_0=\Delta_x^{-1}\operatorname{div}_x PV_{\rm sp}(s)$,
$w_1=PV_0(s)$. The Fourier identity
$|\xi\wedge z|^2=|\xi|^2|z|^2-|\xi\cdot z|^2$ shows that replacing
$PV_{\rm sp}$ by $\partial_x w_0$ costs
$4\mathcal F_V/(a\lambda|K|)$. Keep $\lambda|K|\ge a^{-1}$
in this argument. The data $(\lambda w_0,\mathrm i w_1)$
have norm $\lesssim a^{-1}E_0$. Use L4-02 (B7)–(B9) on $I$
with smooth radial input equal to one on this band. Both signs
enter together. The complement estimate includes all three spatial
derivatives and all discarded output frequencies. With
$\Delta=D+D^2$, $\mathfrak e=\Delta+\mathcal J+(\lambda/M)\mathcal J$
the comparison input has size $C_{a,b}E_0$. Its full trace error
and integrated forcing cost at most $C_{a,b}(E+\Delta+\mathfrak e)E_0$.
The local second derivatives of $\psi_f$ and continuity of its
energy rows follow as after (B7). For $R=V-d\psi_f$ use the current
from $s$ in both directions with its full curl. This gives
$$
 \mathcal E_{K^\iota}(R)\le C F_0+
 \left[C(a^2+b^{-1}+\delta_p+\mathcal I(K))
       + C_{a,b}(E+\Delta+\mathfrak e)\right]E_0 .              \tag{R5}
$$
Here $e^{C\mathcal I(K)}$ is bounded by a uniform constant
for $\eta_0\le1$. Crucially the first $C$ is independent of $a,b$.

For $(p_t,z)=(2,\infty),(3,6)$ normalize by the respective factors
$$
 \Omega_2=\lambda^{3/2}\sqrt{m_r\log(1+\sigma(K)/m_r)},\qquad
 \Omega_3=\lambda m_r^{1/3}.
$$
Both decrease under restriction, by monotonicity in the two masses.
Use zero cost on zero restrictions. On this fixed graph and scale
let $C_*$ be the supremum of the quotient of the observation norm
by $\Omega_{p_t}\mathcal E_K(G)$ for nonzero inputs over **all**
subintervals and measures. It is finite by Bernstein and
$\sigma(K)\le(1+\lambda |K|)m_r$. For $\lambda|K|<a^{-1}$ this
already gives a uniform bound depending on $a$.
For longer intervals sum the cell errors of (R3) in $\ell^{p_t}$
with mass at most $m_r$ per cell. They cost
$C(\sqrt{\mathcal I(K)}E_0+F_0)$ after normalization since
$\sum_m\eta_m^2\lesssim\mathcal I(K)$ and
$\sum_m\mathcal F_G(W_m)\lesssim F_0$ by overlap.
Closed cells and halves can count atoms twice each at their
common endpoints, costing a fixed factor.
For the comparison apply L5-04 (7) on the original phases,
$\alpha=1$, extending the restricted measure by zero to $I$.
Sum the signs by triangle inequality and use spatial $L^1$
kernel boundedness of $\Pi_\lambda$. The $L^{3,2}$ estimate gives
$L^3$ by the dyadic layer bound in L5. For $R$ use $C_*$ and (R5).
We obtain the normalized bound
$$
 C_{a,b}(E_0+F_0)+C_* (\epsilon_* E_0+C'F_0),                     \tag{R6}
$$
with $C'$ independent of the band and $\epsilon_*$ the bracket
in (R5) times a fixed constant.

Split $K$ into $P_*$ intervals of equal source integral by
continuity in $dt$, or keep one when $F_0=0$. Apply (R6) on each,
using the local source and $E_0$ as an upper bound for the energy.
Combining in $\ell^{p_t}$ leaves coefficient at most
$P_*^{1/p_t}\epsilon_*+C'P_*^{1/p_t-1}$ on $C_*(E_0+F_0)$.
Choose $P_*$ large, then $a$ small and $b$ large, then
$\varepsilon,\eta_0$ small to make it at most $1/2$ for both pairs.
Taking the supremum proves (L6.3). For input from one face
the replacement of $E_0$ costs (C5), including $e^{C\mathcal I(K)}$.
The ball uses Bernstein with $\sigma(K)^{1/p_t}$ directly.

### Localized differences for the Codazzi columns

The substitution $E_G(K)\lesssim D_j(J)$ for the full column
would be unsupported. Take $K=I=J$ of fixed small length less than
$C_0/2$ and a nonzero small smooth slope from L0-02 (E15) with
fixed frequency support at the initial time and nonzero Hessian.
The series gives $\sup_J\sum_l\mu_l\|q_l\|_\infty$ arbitrarily
small by the geometric tail. For $\lambda=M^2\to\infty$ the
budgets hold, including $(\lambda/M)\mathcal J=\int_I\Lambda_k^2$
with $\mu_k=M$.
For a nonzero column the left side stays fixed while $D_j(J)\to0$
by summability of the $b_l$.
Here is a separate calculation reaching the localized conclusion.
Use L2-04's definition $D_j=D_j(J)=\sum_l\min(1,r\mu_l)b_l(J)$.

Fix a column of $w_{ab}=\Theta(e_a,e_b)$. At the output $(t,x)$
subtract the **constant** $c=w^{[j]}(t,x)$ from all entries under
test, using the solved form of L0-02 (E11). Set
$Y_s^c(x)=\|w(s)-c\|_{x,r}$. Then for $s\in W_m$,
$$
 \|Y_s^c\|_2+r^{3/2}\|Y_s^c\|_\infty\lesssim D_j,\qquad
 |c|\lesssim r^{-1}\eta_m .                                    \tag{R7}
$$
For the first inequality, $w(s)-w^{[j]}(t)$ costs $CD_j$ in
global $L^2$ by (E1), integrating the low increments in time
and using the high values. It remains to bound the difference
$w^{[j]}(t,y)-w^{[j]}(t,x)$. By (E1),
$\|\partial_x w^{[j]}\|_2\lesssim\sum_{l\le j}\mu_l b_l$.
For the supremum write $d_l=\|q_l(t)\|_\infty$. By L1 (B4)
applied to the coefficient in
$w^{[j]}=\mathsf F(s_j,e^{(j)})\partial_x s_j$,
$$
 \|\partial_x w^{[j]}\|_\infty
 \lesssim \sum_{l\le j}\mu_l^2 d_l+
                 \left(\sum_{l\le j}\mu_l d_l\right)^2
 \lesssim \lambda^{3/2}\sum_{l\le j}\mu_l b_l .
$$
Use $\sum d_l\lesssim E$ and Bernstein on $q_l$ only.
Integrating the squared differences at fixed displacement
against the weight gains $r$ in norm at both endpoints.
Finally $\partial_x s_j(t,x)=(\partial_x\mathsf S_j)(q(t)-v_x)(x)$
costs $C r^{-1}\eta_m$ by (L6.1), proving the second bound.

For $Z=w-c$ use the scalar frame equations. Define matrices
$B^\alpha Z=\varrho_q(\sum_a m^{aa}e_a^\alpha Z_a,
(e_0^\alpha Z_i-e_i^\alpha Z_0)_i)$. Then
$$
 \partial_\alpha(B^\alpha Z)=\varrho_q\mathcal S'
                         +(\partial_\alpha B^\alpha)Z,           \tag{R8}
$$
where $\mathcal S'$ retains the trace and $0i$ curls of L0 (E10).
The contracted coefficient derivative costs $CB^2$ by
$\partial_\alpha(\varrho_q e_a^\alpha)=\varrho_q\operatorname{div}_{\mathbf g}e_a$.
All frozen matrices differ from the actual ones by $O(L_p\eta_m)$
in $\|\cdot\|_{x,r}$ by (L6.1).
Freeze (R8) at $v,A$ and repeat (R2) with $D=B^0$, $R^i=-B^i$.
At the flat point $B^0=m$ and $(B^0)^{-1}(-B^i)\zeta_i$
acts by $(\zeta\cdot Z_{\rm sp},\zeta Z_0)$ as before.
Constants in space are harmless after annular projection.
Indeed the nonconstant parts of $B^\alpha$ and their first
derivatives lie in $C(K,L^2)$ on the fixed smooth graph.
In the products defining $Y_l$ the increments $q_l$ are summable
with these derivatives by smoothness and L0 (G2), and the Gram
map is smooth. This justifies the projected equation for $Z$.
Only this admissibility check uses the higher norms.

Before evaluating the frozen parameters insert a larger smooth
annular cutoff on $\varrho_q\mathcal S'$. Its $L^2$ cost is
$CB(s)^2 D_j$ by (E1), using one spatial derivative on low increments.
On the other source term use (R7) with $CB(s)^2 Y_s^c$.
Both averages annihilate $c$. Thus (R3) for $w$ has
$\Pi_\lambda\mathcal T_j^\iota w$ in the main term and total error
in $L^z_x$ bounded by
$$
 C\lambda^{3(1/2-1/z)}(L_p\eta_m+\eta_m^2)D_j .                \tag{R9}
$$
Use L2-04 (5)–(6) and the reconstruction following them for
$G_b^\iota=e^{-T}\mathcal T_j^\iota w_{\cdot b}$ on $K^\iota$.
These give $\mathcal E_{K^\iota}(G_b^\iota)\lesssim D_j$ since
$\mathcal I(K)\le\eta_0$. In $\Pi_\lambda(e^T G_b^\iota)$ freeze
$e$ at $A_x$. The product error satisfies (R9) by (L6.1).
Apply (L6.3) to $G_b^\iota$ on that half and sum the errors as
before, using $\sum\eta_m^2\lesssim\mathcal I(K)$.

For $\mathsf A=\mathsf T,\mathsf G$ of L1 (B2) use
$$
 \Pi_\lambda(\mathsf A w)(x)=
 \mathsf A(v,A)\Pi_\lambda w(x)
 +\Pi_\lambda((\mathsf A-\mathsf A(v,A))(w-c))(x)
 +(\Pi_\lambda\mathsf A)(x)c .
$$
The middle term obeys (R9) by (L6.1) and (R7). For the last one
L1 (B4) with two spatial derivatives on low increments gives
$$
 \|\Pi_\lambda\mathsf A\|_2
 \lesssim L_p\sum_l \min(1,r^2\mu_l^2)\mu_l^{-1}b_l
 \lesssim L_p r D_j .
$$
Bernstein before multiplication and (R7) finish the estimate.
Annular inversion of the three spatial derivatives gives
$\lambda\Pi_\lambda q$. For $|K|<r$ use (E1) and one spatial
derivative on low increments directly for $w,\Theta$, and block
support for $\partial q,\lambda q$, followed by Bernstein.
At $j=0$ the ball also costs $D_0(J)$ by direct summation.
Thus both observation estimates hold on
$\Pi_\lambda(w,\Theta,\partial q,\lambda q)$ with right side
$C\Omega_{p_t}D_j(J)$, with no sum over optical intervals.

## Attempts to break the estimates

### Concurrent concentrations on an exact graph

Two possible strengthenings already fail in part A. Fix a
dyadic $\lambda$ large enough that $1+r\le C_0\lambda$ and
take $M=1$, $K=I=J=[0,r]$. Then $W_m=K$ for every cell meeting it.
Use any admissible plane. Let $g_0$ be real radial Schwartz with
nonzero smooth nonnegative Fourier transform supported in
$3/4<|\xi|<5/4$. For $n_*$ scales take
$\nu_l=8^{l-1}\nu_1$, $1\le l\le n_*$, with $\nu_1$
dyadic at least $16\lambda$. In this test put $\nu=\nu_{n_*}$,
$\beta=a\nu^{-\delta}$ for fixed small $a>0$, and
$\alpha=e^{-8\nu}$. Prescribe
$$
 F(0)=0,\qquad q_{\rm t}(0,x)=\alpha\beta
                 \sum_{l=1}^{n_*} g_0(\nu_l x).
$$
The data before multiplication by $\alpha$ have
$H^{1+\gamma}$ slope norm $\lesssim a$ by disjoint supports and
the geometric sum of $(\nu_l/\nu)^{2\delta}$.

To verify the full time span, use the recursion in L0-02 (E15)
with these unscaled data. Its individual degree bounds are valid
for $|t|\le r$ by the same induction before summing. Multiply degree
$d$ by $\alpha^d$. By its support bound, the sum of degrees $d\ge2$
in $C(J,H^2)$ costs at most
$$
 C a\nu^{1-\gamma}
 \sum_{d\ge2} d^{1-\gamma}2^{1-d}d^{-2}
               (\alpha e^{2\nu r})^d
       =o(\alpha\beta).
$$
The convergence persists at every fixed spatial order. The integral
equation gives smoothness in time and $q=dF$ as in (E15). Thus the
solutions are exact with the timelike margin and $E\lesssim a\alpha$.
The remainder also costs $o(\alpha\beta)$ in $\sup_J B$ by
three-dimensional Bernstein.

Each linear slope packet costs in supremum norm
$C\alpha\beta/(1+\nu_l t)$. Indeed the time and spatial
multipliers at unit scale are $\cos(t|\xi|)$ and
$\mathrm i\,\xi|\xi|^{-1}\sin(t|\xi|)$, with time and position
rescaled by $\nu_l$. For $|x|<t/2$ integrate in radius once,
using the phase derivative lower bound $\nu_l t/2$.
For $|x|\ge t/2$ use the angular integral $4\pi\sin s/s$ and
its first derivative at $s=\nu_l|x|\,|\xi|$. Use volume at
small scaled time. Each packet meets boundedly many blocks with
uniform $L^1$ kernels and disjoint index ranges across packets.
Consequently $\eta_m^2\lesssim n_*(\alpha\beta)^2$ by integrating
$\nu_l(1+\nu_l t)^{-2}$ for each packet.
The optical budgets also hold for large $n_*$, since for $M=1$
the cutoff sum is bounded by $CE$ and $\lambda$ is fixed.

All linear packets miss $\mathsf S_j$ at every time.
At $x=t=0$ they add with the same sign, and the top packet is
recovered by summing its boundedly many blocks. Hence
$$
 \frac{|q(0,0)-v_0|}{\eta_m}\gtrsim\sqrt{n_*},\qquad
 \frac{\sqrt r\,B(0)}{\eta_m}
     \gtrsim\sqrt{\frac{r\nu}{n_*}} .                            \tag{R10}
$$
Here $v_0$ means $v_x$ at spatial origin. The same construction
works on $[-r,0]$. This falsifies both a pointwise replacement
in (L6.1) and the shortcut $\sqrt r\sup_{W_m}B\lesssim\eta_m$.
The recentered conserved integral and the common coefficient in
(R1) avoid these losses.

### Tilt, curls and measures

For $q=0$ on any plane the normalized current has $T=e_0=\partial_t$
and the signed propagators reduce to the two flat phases. As a
local tilted check take $\xi=(-1,\omega)$ with $|\omega|=1$,
$q=\kappa(x\cdot\omega-t)\xi$ and $V=m^{-1}\xi$.
Direct multiplication gives $\mathbf g_q V=(1+\kappa\ell(V))\xi$,
$\varrho_q=1+\kappa\ell(V)>0$ for small $\kappa$ and
$H_q(\xi,\xi)=0$, so the equation holds for either time tilt.
This checks signs locally. The infinite transverse profile is
outside the global data class.

Take $M=1$, $K=I=J=[0,1]$ on the plane with $\pi$ nonzero and
$\lambda$ large. A stationary transverse field $W_\lambda=\lambda^{3/2}
W(\lambda x)$ on the plane, $\|W\|_2=1$, smooth with divergence
zero and Fourier support in a patch where $\pi\ne0$, tests both
zero modes by the two independent polarizations. The form
$G=(0,W_\lambda)$ has vanishing divergence and $0i$ curls.
On unit time its two observations have sizes
$\lambda^{3/2},\lambda$ up to constants, which would violate
(L6.3) with spatial curls omitted. Its actual source costs
$\simeq\lambda$. Multiplying by a smooth cutoff $\chi(t/h)$ equal
to one near zero and supported in $|t|<h$, $h\ll r$, costs
$O(1+\lambda h)$ in integrated source. An atom at zero still
sees both full sizes, although the inward chord vanishes there
when $h<r/64$. This checks the need for the local source cost.

For ordinary time on a subset of measure $d$ the two costs are
bounded by $C\lambda\sqrt{\log(1+\lambda d)}$ and
$C\lambda^{2/3}\min(1,(\lambda d)^{1/3})$.
For one unit sample per closed cell the maximum mass is at most
three. An arbitrarily large number of samples with repetitions
within one cell must instead use the actual mass there. A measure
of total mass $m$ supported at one point gives factors proportional
to $m^{1/2}$ and $m^{1/3}$, attained in the face example. Under
nonuniform masses there is no ordering assumption on the source
and observation partitions.

## Cross-check against the proposed proofs

### Recovery calculation

[L6-01](L6-01-recovery.md) (A1)–(A7) and (B1)–(B8) are
supported. In (A4) differentiating $Q(p+C_p^Tq)^{1/2}/\sqrt{Q_p}$
gives the claimed second derivative $\varrho_q a_q^2H_q$.
The term $-h_{\rm t}Z^0$ converts the negative time square of
the Taylor form to a positive one. The terminal coefficient
argument (A6) agrees with (R1) also for every intermediate partial
frame. In (B1) the straight segment estimate uses the local
$L^2$ mean at each intermediate time, with translations by
at most $r/3$. This avoids pointwise estimates at either end.
Both the signs in (B4) converting back from the time density and
the sign of the translation in (B5) are correct. At either sign
the real lower bounds $\cos(5/8)$ and $\cos(5/32)$ apply to
the respective factors on the stated enlargement.

The conditional argument (C1)–(C7) also passes. With
$w^\circ=\mathsf S_{j-4}w(t)$ fixed in time, the leftover
$\bar B^i\partial_i w^\circ$ has zero projection. Both scalar
kernels have zero mass, so the nonconstant spatial remainder has
cost $r\|\partial_xw^\circ\|_2$. For the passage to the physical
components, $\mathsf S_{j-4} C$ times $w^\circ$ is supported
in $|\xi|\le\lambda/4$. The two derivatives in (C6) retain
$rD_j$ even for a low input. In (C7) the weighted $L^6$ kernel
scales as $r^{3/2-3+1/2}=r^{-1}$. This pays for
$\|\partial_x\mathsf F\|_3$ without losing another power. When
$j<4$ the chosen low part vanishes and each weight in $D_j$ is
at least $1/8$. This calculation differs from the constant
subtraction (R7)–(R8).

### Transfer calculation

[L6-02](L6-02-transfer.md) (C1)–(C12) are supported given
(L6.2). The hypotheses match L4 and L5 on $I$. Absolute bounds
on the commutator in (C4) suffice for unrestricted fields, keeping
both input time and output time terms in the kernel. In (C7),
$\|D_0^{-2}d_0\|_2\lesssim\beta_0^{-2}E_P$ follows since
$\lambda\|w_0\|_2\le\beta_0^{-1}\|\partial_xw_0\|_2$.
The residual estimate (C8) retains both the transverse part and
the entire off-band complementary trace. Its source coefficient
is independent of the band. Short intervals use (C9) directly.
The additional claim about $L^{3,2}$ works by summing squared
distribution integrals over each cover, using concavity of
$x^{2/3}$. This changes the source and energy factors of (R6)
to $n_*^{-1/2}$ and $\sqrt{n_*}$ as in (C11).
In the short-interval localization after (C12), differentiating
the two terms of $U_a$ once costs $C\mu_a^2\|q_a\|_2$ by
L1 (B4). Their sizes and this derivative bound give the asserted
$\min(1,\mu_a/\lambda)$ gain.

The curl plateau contains the entire temporal profile at the
face. There the averaged field retains a transverse component
of fixed size. Thus (C6) would fail with the averaged bound
at a prescribed face. In the Gaussian example $x_k=(k,Z_k)/\lambda$
the square of the functional has off-diagonal expectations
$K_h$ exactly as stated since the variance is $h I_2$.
After $z=y/\sqrt h$ the residual phase tends to $-|y|^2/(2a)$
and the integrand for $hK_h$ is dominated by
$C\mathbf1_{[a_-,a_+]}(a)e^{-|y|^2/2}$, $a_->0$.
The real part of the limit is
$\int 2\pi\chi_1(a,0)^2/(1+a^{-2})\,da>0$.
Testing the unit constant vector of sample weights divides
the expected square by $L_*$, leaving $\gtrsim\log L_*$.
The time mean inserts a squared modulus bounded below and keeps
the same majorant. Jensen's inequality restores $c/\lambda$
in the squared ordinary-time observation. Compact support inside
$\{\pi\ne0\}$ makes the data finite, the forms are closed, and
the time component has no $|\zeta|$ loss. The other temporal
sign gives the conjugate phase calculation after spatial reflection
of the sample points. This test requires no M0 input.

### Synthesis and refinements

[L6-04](L6-04-result.md) (1)–(19) are supported. I first checked
version 8124053317E6 and then the revision listed below. The
revision specifies unitary Fourier normalization and adds the
Lorentz argument following (18). The following checks include
the stronger statements.

* For (3)–(4), expand the difference of products in the order
  shown there. The $U$ difference times the second slice block
  costs $C E\sup_l\|\Delta s_l\|_X$. The other sum is, up to sign,
  $\mathcal A_{k'}\Delta s_{k'}+
  \sum_{l<k'}(\mathcal A_l-\mathcal A_{l+1})\Delta s_l$.
  Changing the left product, the middle $U$ and the right product
  costs in total $C(1+L_p^2)\sum_l(d_l^1+d_l^2)=O(E)$ in
  $L^\infty$. The end coefficient costs $O(L_p)$.
  The normalization has $O(1)$ derivative in $Y$ and $O(L_p)$
  derivative in the slope. This proves (4) for either norm and
  for point values. At any anchor $\bar s$ the initial relative
  slope costs $C r\Lambda_j(\bar s)$ in local mean. The argument
  preceding (R1) propagates that estimate. For $l<j$ use
  $\mathsf S_l\mathsf S_j=\mathsf S_l$ after obtaining the
  uniform bound for $\Delta s_j$ by convolution. These checks
  justify the sharper choice of anchor.
* For (5) the bound after the cell sum is
  $Cr\int_K\Lambda_j^2$. The sequence $\sqrt r\,\Lambda_j$
  is the convolution of $\sqrt{\mu_l}\|q_l\|_\infty$ against
  $2^{-|j-l|/2}$. Its $\ell^2$ norm costs $CB$ on that slice.
  For (6)–(9), apply the local weighted norm to the straight
  segment at each fixed displacement as in L6-01 (B1).
  Projection is on the **whole** product in (7). Keeping
  $\Pi_\lambda\mathcal H$ in the source is legitimate because
  the frozen group, shifts and inverse act by scalar or matrix
  convolutions on that projected input. Thus the simultaneous
  bound uses
  $$
   \left(\sum_{j,m}
      \left(\int_{W_m}\|\Pi_\lambda\mathcal H(s)\|_2\,ds\right)^2
    \right)^{1/2}
    \lesssim\int_K
      \left(\sum_j\|\Pi_\lambda\mathcal H(s)\|_2^2\right)^{1/2} ds
    \lesssim\mathcal F_G(K).
  $$
  Here each $j$ uses its own grid. The first step sums in
  $\ell^1_m$ before $\ell^2_j$, the second uses finite overlap
  on a common input. This gives the stated sum of the normalized
  cell suprema without exchanging a supremum and a scale sum.
* In (10)–(15), the $p_t=2$ case uses the lower bound
  $\log 2$ for nonzero restricted measures. For each fixed
  $2<p_t<\infty$, $1/p_t+1/p_x=1/2$, the distribution power
  $2/p_t\le1$ gives the same squared cover inequality.
  L5-04 (7) applies with these exponents. The coefficient on
  $\mathfrak S$ in (15) is correct even for atoms at all cuts.
  No upper bound for the number of time cells is required in
  the absorbed estimate. The phases are those of $I$ throughout.
* In (16)–(18), the coefficient of $B^2$ in the source bound is
  controlled by the **array** of all four columns by L1 (C6).
  At $z\ge6$ the exponent $\theta_z=3(1/2-1/z)\ge1$ gives
  $(\mu_l/\lambda)^{\theta_z}\le\mu_l/\lambda$ for every
  low input, with equality at $z=6$. The proof of (18) uses
  only $L^3\cdot L^6\subset L^2$ for the differentiated
  coefficient. Interpolating for $p_t>3$ gives the ordinary
  estimate by raising the spatial inequality to $p_t$, leaving
  power three on the $L^6$ norm.
* For the added Lorentz assertion at $p_t>3$, keep
  $\theta_z=3(1/2-1/z)$ also at $2\le z<6$.
  L6-01 (C2)–(C7) apply with all suprema on $K$, including
  to $G_{\rm col}=e^{-T}w$ since $e^{-T}$ obeys L1 (B4)
  with factor $L_p$. The low product has support below
  $\lambda/4$ and the high part costs $O(L_p rD_j(K))$
  before multiplication by $w^\circ$. This verifies the added
  argument. Independently, (R7)–(R9) work with $K$ replacing
  $J$ in every $b_l$, and the coefficient $e^{-T}$ can be
  included in $\mathsf A$ there. Interpolate (R9) in space
  before taking any observation norm, giving $\lambda^{3/p_t}$
  for the error. Its squared Lorentz cost on the cover is bounded by
  $$
    C(\lambda^3 m_r)^{2/p_t}D_j(K)^2
       \sum_m (L_p\eta_m+\eta_m^2)^2 .
  $$
  Apply (1) to the averaged columns on their whole halves.
  This proves the refinement also by constant subtraction.

## Boundary of the conclusion

The next unsupported implication is the positive interval sum.
In (19) the factor of $\lambda$ comes from the definition of
$B^2$ after dividing the projected $\lambda q_j$ estimate by
$\lambda$ and squaring. Given admissible pieces $K_{j,a}$ on a
common evolution, one sufficient test for a bootstrap with bound
$\eta$ would be
$$
 \|P_0q\|_{L^2_JL^\infty_x}^2+
 \sum_{j\ge1}\lambda\sum_a
   \log(1+\lambda|K_{j,a}|)\,D_j(K_{j,a})^2
 \stackrel{?}{\le}c\eta
$$
for $c$ below the reciprocal of twice the uniform estimate
constant after squaring. This is a sufficient criterion from
absolute summation. Failure of that criterion alone would leave
open a sharper estimate using the same evolution. No interval
count, construction, Jacobi stability or Cauchy conclusion is
assumed here.

## Local versions

The earlier synthesis read for comparison had SHA-256
`8124053317E6924C0C134DAE0DFECF3F484DEA24014ADC0D4C5C4AAC1FAD8EDF`.
The reviewed versions and essential inputs follow.

| File | Locator | SHA-256 |
|---|---|---|
| [L6](L6.md) | Setting, A–C | `8A59FCCD6F835E5BFFB28B69B4EF77E88DE0E46A1FD63E9A262B083ECC1A3D59` |
| [L6-01-recovery](L6-01-recovery.md) | (A1)–(C7), tests | `A82A1237A6F9D1486557B9C08089FAF83C96582510BDDEDD5B17BFC0D8F6E0B5` |
| [L6-02-transfer](L6-02-transfer.md) | (C1)–(C12), tests and localization | `875EDD822692A69EA6B3CA35EB08DC520AFA8774BE5C225587AF4DD56E2ABCD8` |
| [L6-04-result](L6-04-result.md) | (1)–(19), refinement after (18) | `314073B00788176E8263373DBB1F401B17240DFC95485B0E33600DFD23B9BF65` |
| [notation](../notes/notation.md) | Chart, frames, spatial blocks | `F19C3033D2F362B9DD81B9489F5E5B77D0E8E64FA827549015217BC0791E2A04` |
| [L0-01-geometry](L0-01-geometry.md) | (G1)–(G10) | `C4F7A45D3F079F555601D4F7743A76D400961DF59A4E0B613F9E3C5D8AF9726D` |
| [L0-02-energy](L0-02-energy.md) | (E1)–(E4), (E7)–(E12), (E15) | `69B891CCC57797A5FD8C4B894CD723651DBC1590ECF222949788717A2C021105` |
| [L0-04-result](L0-04-result.md) | (1)–(2), (6)–(9) | `D3AA92EC7352AB02FA2EA5B59334B091DAD42BE1000154F8C3F6B4E037EE6FEB` |
| [L1-01-current](L1-01-current.md) | (C1)–(C10) | `5E965E162F255ECCBF86AED5545D5B059D1D139E0E8C271D5677648FBB22C7E5` |
| [L1-02-reconstruction](L1-02-reconstruction.md) | (B1)–(B4), (B10) | `3A8E1E07937E2F7CFE392A1C808ACD016B04828D709B5AF9658481B71A0C87B9` |
| [L2](L2.md) | A–B | `585378C787092CF4895C4357BBEA397635B09DA29B48FF215B71A6087DE0B0E2` |
| [L2-04-result](L2-04-result.md) | (1)–(7), reassembly | `D13B131FD99B75A1B1D9C418FAD5398D4E62E7A3179A016352F9E6F072E843B6` |
| [L3-04-result](L3-04-result.md) | (10) and adjacent parallel limit | `47582C77F0D36B8AAF31699695A302185A8C7B76B3EBF40D5F5AC3942A41A79D` |
| [L4-02-error](L4-02-error.md) | (B4)–(B10) | `340891FE77CE9077A78236E59080AF6A1ABE75E8BDC69C2973ED7233D73500EC` |
| [L4-04-result](L4-04-result.md) | (1)–(2), (8)–(10) | `490EEDC2A1A40D81CDD42D0AB2EF061E21B1C272AB24C4FD2FB68C377E88B031` |
| [L5-04-result](L5-04-result.md) | (1), (6)–(9) | `4EC3D07D5F48ADDF0F710C78F711C70038A1075F0C848F88ED91D58C8862733D` |
