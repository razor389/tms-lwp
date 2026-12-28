# L26-02 · Mixed cubic sources at every integer order

25 December 2026 · [Card](L26.md) · [Conventions](../notes/notation.md)
· Independent calculation for review

Both the projected estimate and the spacetime estimate in (L26.2)
hold. The time power is sharp under the stated hypotheses. We can
use one fixed ordered triple of Hölder exponents, sum the extra
inputs on each slice and avoid any order-dependent absorption.

## Statement and first Hölder test

Use a smooth exact graph in the original slices of [L25 §1](../tex/counting.tex),
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ in
$(t,x)=C_pX$, $Q=Q(p+C_p^Tq)\ge Q_p/2$. Write
$\Theta=Q^{-1/2}\partial q$ for the upward normal,
$T=-nH_qdt$, $n=(-H_q^{00})^{-1/2}$,
$\partial_t=nT+\beta_{\rm sh}$ and
$dV_{\mathbf g}=\sqrt{Q/Q_p}\,dt\,dx=n\,dt\,d\mu_g$.
Use positive component norms in $dt,dx$.
Take closed intervals $K\subseteq J$ with $0<h=|K|\le |J|\le1$,
$2/3\le\gamma\le3/4$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$,
$\mathcal I(J)=\int_J B^2dt\le1$. Use L25 (cnt-sizes) at
$\sigma=1/2$, including the ball and the time suprema inside
$H_\gamma(K)$.

For integer $m\ge2$ use $V_r=\mathbf D^{r-1}\Theta$ outermost
first. Contract all $m$ slots of $V_{m-1}$ with the L13 columns
$e_{a_i}$ to form $w_A$, and do the same on
$\mathbf D_\nu V_{m-1}$ to form $G_{A,\nu}$, leaving $\nu$
in coordinates. Keep all lists $A$ with entries in $\{0,1,2,3\}$.
Write $\mathcal E=\sup_K\|G\|_2+
\|(\mathbf D^\nu G_\nu,dG)\|_{L^1_KL^2_x}$. For $\lambda=2^j$ set
$$
 Y(a)=L^{1/a}_K L^z_x,\qquad 1/z=1/2-a,\qquad
 \psi_j(a)=h^{a/3}\min(1,(\lambda h)^{2a/3})\lambda^{7a/3-1}.
$$
We prove
$$
 \begin{aligned}
 \|P_j(w,\partial_x^{m-1}q)\|_{Y(a)}
   &\lesssim_m\psi_j(a)\mathcal E,
   &&j\ge0,\quad a\in\{1/3,11/28,12/28,13/28\},\\
 \big\||V_{r_1}||V_{r_2}||V_{r_3}|\big\|_{L^1_KL^2_x}
   &\lesssim_m h^{2\gamma-1}H_\gamma(K)^2\mathcal E,
   && r_i\ge1,\quad \sum_i r_i=m+1 .
 \end{aligned}                                                     \tag{1}
$$
The single $\varepsilon$ depends on plane bounds, fixed profiles and
the finite exponent set below. Constants are uniform in $\gamma$,
cutoffs in the sums, higher norms, length and time direction.

For three factors in $Y(a_i)$, $\sum a_i=1$ gives both Hölder
identities. At $\gamma=2/3$ and $\lambda h\ge1$ the two low
derivative factors have L25 powers $7a_i/3-2/3$. A field one
derivative below $G$ should cost $7a_i/3-1$. Equal reciprocals
$1/3$ leave $1/9$ on each of the first two and $-2/9$ on the
third. These powers suffice once the third factor always has
the largest frequency. The neutral choice $(2/7,2/7,3/7)$
alone leaves no summable kernel in the third index at equality.
We check both equal exponents and the $1/28$ shift below.

## Slice comparison used here

Put $D^{[r]}=\|\partial_x^r q\|_2=\|q\|_{\dot H^r}$ with
ordered derivatives. At each time we use
$$
 D^{[m]}\simeq_m\|V_m\|_2\simeq_m\|G\|_2,\qquad
 \|w\|_6+\|\partial_x^{m-1}q\|_6\lesssim_m D^{[m]}.               \tag{2}
$$
Here is a derivation. By (frame-symbols) and (frame-solved),
$\mathbf\Gamma^\alpha_{\mu\nu}=U_q^\alpha\partial_\mu q_\nu$,
$\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$ and
$H_q^{00}\partial_tq_{\rm t}=-2H_q^{0i}\partial_iq_{\rm t}
-H_q^{ij}\partial_iq_j^{\rm sp}$. Thus all entries of $V_r$
are sums of
$$
 A(q)R_s,\qquad R_s=\prod_{b=1}^d\partial_x^{s_b}q,\qquad
 s_b\ge1,\qquad \sum_b s_b=r .                                  \tag{3}
$$
Each new derivative adds one to the total, solving time rows
before expanding. All coefficients are smooth on the uniform
ball. With the first $r$ slots spatial the single-factor term is
$a_q\partial_x^r q$ including the last time component.

For $Z_l=\|\partial_x^l q\|_{2r/l}$, $Z_0=\|q\|_\infty$,
integration by parts of one derivative against
$|\partial_x^l q|^{2r/l-2}\partial_x^l q$ gives
$Z_l^2\le C_r Z_{l-1}Z_{l+1}$ by Hölder for $0<l<r$.
Use smooth compact approximation and subtract
$l(r-l)\log C_r/2$ from $\log Z_l$ for discrete convexity.
Hence $\|R_s\|_2\lesssim_r\|q\|_\infty^{d-1}D^{[r]}$.
This proves the upper estimate. Differentiate (3) once at
order $m-1$ and apply $\|f\|_6\lesssim\|\partial_x f\|_2$
before bounded frame multiplication. For this last inequality
bound $|f|^4$ on each coordinate line by
$4\int|f|^3|\partial_i f|\,dx^i$, integrate the product of
the three square roots using Cauchy–Schwarz twice, then use
Hölder on the three integrals and pass by approximation.

Absorbing $C_m E D^{[m]}$ would not give one threshold. For the
reverse estimate normalize $D^{[m]}=1$ by
$q(x)\mapsto q(\rho x)$, $V_r(x)\mapsto\rho^r V_r(\rho x)$,
$\rho=(D^{[m]})^{-1/(m-3/2)}$ when nonzero. We use only the
scaled spatial identities. The following quantities are invariant
and bounded by $CE$,
$$
 \|q\|_\infty+\|q\|_{\dot H^{3/2}}+\|\partial_x q\|_3+
 \sup_x\int |x-y|^{-2}|\partial_xq(y)|\,dy .
$$
Before scaling use (frame-slope), $L^2$ outside radius one
and $L^{10/3}$ inside for the last integral. Bernstein costs
$\sum_l\mu_l^{8/5}\|P_lq\|_2\lesssim E$ for that derivative.
For $1\le r<m$ put $p_r=2m/r$, $\beta_1=3$ and $\beta_r=2$
for $r\ge2$. Then $\beta_r<p_r$ and $\|V_r\|_{\beta_r}\lesssim_m1$
by (3) for $r=1$ and the upper estimate interpolating
$\dot H^{3/2},\dot H^m$ on $q$ for $r\ge2$.

From each $x$ at least half the directions have
$\int_0^\infty|\partial_xq(x+s\omega)|ds\lesssim1$ by polar
coordinates. Along those rays
$|\omega^i\partial_i V_r|\lesssim_m |V_{r+1}|+|\partial_x q||V_r|$.
Apply Gronwall backwards from distances in $[R,2R]$ and average
in distance and those directions. Enlarging to the whole sphere
gives kernels $C_m R^{-3}$ on $|x|\le2R$ for $|V_r|$ and
$C_m|x|^{-2}$ there for $|V_{r+1}|$. With $p_m=2$ this gives
$$
 \|V_r\|_{p_r}\lesssim_m
 R^{-3(1/\beta_r-1/p_r)}+R^{1-3/(2m)}\|V_{r+1}\|_{p_{r+1}}
$$
by Young, since $1-1/(2m)>2/3$. If $\|V_m\|_2\to0$ on
normalized slices, take upper limits then $R\to\infty$ successively
downwards. Every $\|V_r\|_{p_r}$ tends to zero. Differentiating
$\partial_i q_\nu=a_q^{-1}(V_1)_{i\nu}$ spatially expresses
$\partial_x^m q$ as bounded coefficients times products of $V_r$
of total order $m$, since each connection adds one $V_1$.
Hölder contradicts the normalization. This proves (2) by frame
invertibility, with the zero case immediate.

## Mixed norms and the angular sum

For $j\ge1$, [L25 (cnt-fields), (cnt-opt), (cnt-times), (cnt-finite)](../tex/counting.tex)
give
$$
 \|P_jG\|_{Y(a)}\lesssim_m\lambda\psi_j(a)\mathcal E,\qquad
 \|\lambda P_jq\|_{Y(a)}\lesssim
     \lambda^{1-\gamma}\psi_j(a)c_j(K).                           \tag{4}
$$
Use the first at $28a=11,12,13$ and the second at $28a=8,9$,
and both at $a=1/3$.
Smoothness through both faces and (3) with the bounded first
frame derivative ensure finiteness of $\mathcal E$ in advance.
Apply the unrestricted one-form bound to each list $A$ before
finite summation. The hypothesis on $E$ is common to all lists.
Each projected field is the output of the estimate. The count
$N_j\lesssim1+(\lambda h)^{1/3}$ costs
$\lambda^{2a}\min(N_j,\lambda h)^a$ by adding ordinary
$1/a$ powers across pieces. This gives (4) in both time regimes.

For clarity, the cap calculation behind this input uses
$d\xi=\rho^2d\rho\,d\omega$ and phase
$\epsilon\rho\widetilde u(t,x,\epsilon\xi/\rho)$ for both signs.
For $\psi_f$ in [L22 (err-waves)](../tex/error.tex), differentiation
replaces $\lambda^{-1}$ by
$\mathrm i\epsilon(\rho/\lambda)d\widetilde u$ before integration
against the fixed annular plateau. On a cap of aperture $\theta$
the volume is $O(\lambda^3\theta^2)$, giving
$C\lambda^{3/2}\theta\|f_\epsilon\|_2$ for each row of
$(\lambda\psi_f,d\psi_f)$ in the supremum norm. On the plane,
constant normalized data on a plateau cap attain this order for
$\lambda\psi_f$ at the focus. On a piece of length $d$,
[L23 (disp-set)](../tex/dispersion.tex)
gives the mixed cost $\lambda^{2a}\min(1,\lambda d\theta^2)^a$.
Summing cap norms by Cauchy–Schwarz would cost $\theta^{-1}$.
Instead, the angular squares sum to one inside the same-sign
kernel (disp-kernel), so (4) uses the full-aperture bound and
finite summation over signs. [L24 (trf-goal)](../tex/transfer.tex)
includes both stationary modes and leakage. No new characteristic
flux is required by (1). A direct sheet estimate representing
one factor would require the trace of the other two in product,
with full absolute components here, against $nb\,dt\,d\mu_\gamma$
at fixed exact optical level. A contracted gradient would instead
insert $L'=b^{-1}L$ in the corresponding slot. The corrected
phase is not assumed to give exact sheets.

## Projection and multiplication

Include $a=1/3$ throughout the projection proof. For the ball
use (2) and fixed-scale Bernstein from $6$ to $z\ge6$.
For $j\ge1$ invert the projected spatial gradient by
$-\mathrm i\xi_i/|\xi|^2$ with a smooth enlarged annular cutoff,
summing over $i$. Denote the multipliers by $T_{ji}$.
Their $L^z\to L^z$ cost is $C\lambda^{-1}$ by kernel scaling.
Write $D=D^{[m]}(t)$ in this section.

First, $\partial_iw=G_i+C_iw$ where $C_i$ inserts
$e^{-1}\mathbf D_i e$ in each slot, so
$|C_i|\lesssim_m B^2$ by the full L13 estimate. The sum
$\sum_i T_{ji}P_j(C_iw)$ has $L^z$ cost at most
$C_m\lambda^{3a-2}B^2D$ by (2) from $L^6$. It also costs at
most $C_m\lambda^{3a-1}D$ by subtracting
$\sum_i T_{ji}P_jG_i$ from $P_j w$, using Bernstein from
$L^2$ and $L^6$ respectively. This avoids a separate connection
bound in $L^3$. With $\eta_j=\min(1,\lambda^{-1/2}B)$,
$$
 \|\eta_j^2\|_{L^{1/a}_K}\le\|\eta_j\|_{L^{1/a}_K}
 \le\min(h^a,\lambda^{-a}\mathcal I(K)^a),\qquad
 \lambda^{3a-1}\min(h^a,\lambda^{-a})\le\psi_j(a).                \tag{5}
$$
Indeed $1/a>2$. For $\lambda h\le1$ use the first cost in
the minimum, and otherwise $\lambda^{2a-1}\le\psi_j(a)$.
Together with (4) this proves the $w$ bound.

For the slope work one derivative higher. Inverting the spatial
rows of (3) at order $m$ gives
$$
 \partial_i\partial_x^{m-1}q=A(q,e)G_i+\sum_s A_s(q)R_s,
 \qquad d\ge2,\qquad \sum_b s_b=m .                             \tag{6}
$$
For every coefficient here,
$\|\Delta_y A\|_\infty\lesssim_m \min(1,|y|^{1/2}B)$ for
$\Delta_y f(x)=f(x-y)-f(x)$. In fact
$\sum_l\min(1,\mu_l|y|)\|q_l\|_\infty\lesssim |y|^{1/2}B$
by Cauchy–Schwarz. This treats $q$ and all $\mathsf S_lq$.
Telescope the products of $I-U_{\mathsf S_lq}\otimes q_l$
from (frame-definition). Differences on $U$ carry summable
$\|q_l\|_\infty$, and the surrounding products and smooth Gram
normalization are bounded by (frame-slope) and Lemma 1 of L13.
Therefore
$$
 \|[P_j,A]G_i\|_z\lesssim_m\lambda^{3a}\eta_jD.                  \tag{7}
$$
Apply Young from $L^2$ with the absolute kernel
$\lambda^3|K_*(\lambda y)|\min(1,|y|^{1/2}B)$ in
$L^{1/(1-a)}$, $K_*$ Schwartz. The commutator need not be
annular. A subsequent $T_{ji}$ acts on the full expression.

For the lower products use homogeneous blocks $\dot q_l$ formed
by extending the cutoff differences to $l\in\mathbb Z$. Write
$d_l'=\|\dot q_l(t)\|_\infty$. Then
$$
 \sum_l d_l'\lesssim E,\qquad
 \sum_l\mu_l(d_l')^2\lesssim B(t)^2.                              \tag{8}
$$
For $l\ge1$ use L13. At $l\le0$ only $P_0q,P_1q$ enter.
Use Bernstein with $\mu_l^{3/2}$ on their $L^2$ norms for
the first sum and uniform kernel $L^1$ on their supremum
norms for the second.

Group a pure $R_s$ in (6) by maximum input $M=2^k$, choosing
one first on ties. Place it in $L^2$ at cost $C_m M^{s_1-m}D$
and all others in $L^\infty$. After extracting their powers
of $M$, one remaining sum satisfies
$$
 \sum_{l\le k}(\mu_l/M)^{s_b}d_l'\lesssim M^{-1/2}B
$$
by (8) since $s_b\ge1$. Each further sum costs $CE$.
The group has $L^2$ norm at most $C_m M^{-1/2}BD$ and support
in $|\xi|\le 2m M$, including zero. Hence
$$
 \|\Delta_y R_s\|_2\lesssim_m
 BD\sum_M\min(1,M|y|)M^{-1/2}\lesssim_m |y|^{1/2}BD .
$$
Combine this with $\|R_s\|_2\lesssim_m D$ from (3) and the
coefficient increment. The zero integral of the annular kernel
and then Bernstein give
$$
 \|P_j(A_s R_s)\|_2\lesssim_m\eta_jD,\qquad
 \|P_j(A_s R_s)\|_z\lesssim_m\lambda^{3a}\eta_jD.                 \tag{9}
$$
This includes all high inputs returning to low frequencies.
Using only the undifferenced group bounds down to $M=0$ would
diverge. For $A P_jG_i$ use (4). Apply $T_{ji}$, (7), (9)
and (5) to (6), obtaining the remaining projected estimate.

## Absolute sum for the mixed sources

Extend $\psi_k$ to all integers and put $\widetilde c_k=c_k(K)$
for $k\ge1$, $\widetilde c_k=\mu_k^{1+\gamma}(b_0(K)+b_1(K))$
otherwise. Then $\|\widetilde c\|_{\ell^2}\lesssim H_\gamma(K)$
by (cnt-envelope) and the geometric low tail. We have
$$
 \begin{aligned}
 \mu_k^{m-1}\|\dot q_k\|_{Y(a)}
   &\lesssim_m\psi_k(a)\mathcal E &&(28a=11,12,13),\\
 \mu_k\|\dot q_k\|_{Y(a)}
   &\lesssim\psi_k(a)\mu_k^{1-\gamma}\widetilde c_k
       &&(28a=8,9).
 \end{aligned}                                                    \tag{10}
$$
Both lines also hold at $a=1/3$. For $k\ge1$ use smooth annular
inversion in the first line of (1) and use (4) directly for
the lower derivatives. Below that range apply Bernstein
with $L^2$ cost $C_m\mu_k^{-m}D^{[m]}$ in the first line and
$C(b_0+b_1)$ in the second. Here $\psi_k=h^a\mu_k^{3a-1}$.

Expand the three entries by (3). Bound the coefficients outside
the product. For a term of total order $m+1$ with $d\ge3$ factors,
order its homogeneous indices by $k_1\ge k_2\ge k_3\ge\cdots$
breaking ties by position. After Bernstein on each input,
$$
 \prod_b\mu_{k_b}^{s_b}\le
       \mu_{k_1}^{m-1}\mu_{k_2}\mu_{k_3}.                       \tag{11}
$$
Keep one derivative on the second and third factors and assign
all others to the first. This also works below the unit scale.
At each time take spatial Hölder and sum the extra factors in
$L^\infty_x$ by (8), costing $(CE)^{d-3}$. Tonelli permits this
before time Hölder because the target is $L^1_KL^2_x$.

First take $a_i=1/3$, $z_i=6$ on all three inputs. For the
shift test assign $(a_1,a_2,a_3)=(11,8,9)/28$ in this order,
even on ties. Both give $\sum_i 1/z_i=1/2$, $\sum_i a_i=1$.
For the two lower inputs put $\Delta=\gamma-2/3\in[0,1/12]$.
In either time regime,
$$
 \mu_k^{-\Delta}\min(1,(\mu_k h)^{2a_i/3})\le h^\Delta
 \quad (i=2,3)
$$
since $2a_i/3\ge\Delta$. Drop the first minimum. The residual
frequency factor in (10) is
$2^{-(k_1-k_2)/9-(k_1-k_3)/9}$ for equal exponents and
$2^{-(k_1-k_3)/12}$ for the shift. The former also has enough
decay on $k_1\ge k_2\ge k_3$ when all three indices are negative.
Thus the cost at $k_1\ge k_2\ge k_3$ is at most
$$
 C_m h^{1/3+2\Delta}\mathcal E\,
 2^{-(k_1-k_3)/12}\widetilde c_{k_2}\widetilde c_{k_3}.          \tag{12}
$$
Sum first over $k_1\ge k_2$, leaving
$C2^{-(k_2-k_3)/12}$. Young on the two square sums proves (1),
since $1/3+2\Delta=2\gamma-1$. Smoothness and geometric low
tails justify passage from finite sums. No product orthogonality
or propagation estimate on the extra inputs enters. Parallel,
transverse and cancelling inputs have the same bound, also after
any single uniformly $L^2$-bounded output projection.

As a slice check put $x_l=\mu_l^{1/2}d_l'$. Using (11) with
$L^2$ on the first input and supremum norms elsewhere costs
$$
 C_m D^{[m]}\sum_k\left(\sum_{l\le k}2^{-(k-l)/2}x_l\right)^2
 \lesssim_m D^{[m]} B^2
$$
by Young and (8). This needs no integrated mass hypothesis.

## Exact tests and boundary

Fix any admissible plane. Choose real Schwartz displacement
$\alpha\psi$ with zero velocity. Take $\widehat\psi$ to be a
nonnegative smooth nonzero bump near the first unit coordinate
vector times $e^{\mathrm i\pi/4}$ plus its conjugate reflection.
Use a small enough support that $\chi(\xi)-\chi(2\xi)>0$ there.
Every $\partial_1^r\psi(0)$ is nonzero, also after this annular
projection, since $\Re(\mathrm i^r e^{\mathrm i\pi/4})\ne0$.

For these data one can construct exact graphs without general
local theory. Expand the solved slope equation in powers of
$\alpha$, $q_\alpha=\sum_{l\ge1}\alpha^l v_l$. The constant
matrices $A^i(0)$ are symmetric by (frame-solved). The terms
of degree $r\ge2$, including the differentiated factor, have
total coefficient bound $C^r$ by the rational expansion.
Use the free group for $v_1$ and zero-data Duhamel for each
higher coefficient. By support addition
$\operatorname{supp}\widehat v_l\subset\{|\xi|\le 2l\}$.
For $0\le t\le1$,
$$
 \|\widehat v_l(t)\|_1+\|\widehat v_l(t)\|_2\le \mathfrak a_l e^{lt},
 \qquad \mathfrak a_l=\sum_{r=2}^l C^r
       \sum_{l_1+\cdots+l_r=l,\ l_i\ge1}\prod_i \mathfrak a_{l_i}
       \quad(l\ge2).
$$
Indeed use convolution and unitarity, choosing $\mathfrak a_1$ to
bound the linear data. The derivative costs $2l$ and the
integral of $e^{ls}$ up to $t$ costs $e^{lt}/l$.
The partial sums of $\sum \mathfrak a_l z^l$ are at most
$2\mathfrak a_1 z$ for small positive $z$ by induction using
$\sum_{r\ge2}(2C\mathfrak a_1 z)^r\le \mathfrak a_1 z$.
Thus on $[0,1]$ the series converges for small $|\alpha|$
in every fixed spatial
Sobolev order, with $q_\alpha=\alpha v_1+O(\alpha^2)$.
Time derivatives follow by the solved equation. Integrating
the time component recovers a height with this gradient by the
spatial rows and compatible initial data. The uniform margin
follows from smallness.

For $R=2^j\to\infty$, $\alpha=\delta R^{1/2-\gamma}$ with
$\delta>0$ fixed small, take $q(t,x)=q_\alpha(Rt,Rx)$,
scaling the height by $R^{-1}$, and $J=K=[0,R^{-1}]$.
Then $E\simeq H_\gamma(K)\simeq\delta$ and
$B^2\lesssim \alpha^2R$. Indeed
$$
 \sup_K\big(\|P_lq\|_2+R^{-1}\|P_l\partial q\|_2\big)
 \lesssim \alpha R^{-3/2}\min(1,(\mu_l/R)^{-4})
$$
by scaling and the unscaled Sobolev bounds. Sum both geometric
tails and use Bernstein for $B$. The initial annulus supplies
the lower bounds. Thus $\mathcal I(K)\lesssim\alpha^2$,
$e-I_4=O(\alpha)$ by summing the frame factors, and
$\partial e=O(\alpha R)$ by (frame-main) and the connection.
In scaled variables $V_r/(\alpha R^r)$ converges to
$Q_p^{-1/2}\partial^r v_1$ in $C_t(L^2_x\cap L^\infty_x)$
for each fixed $r$. All spatial first-direction entries needed
for fixed $m$ stay nonzero on a common open set near zero.
Since $\|\partial G\|_2\lesssim_m\alpha R^{m+1-3/2}$, we get
$$
 \begin{aligned}
 \mathcal E&\simeq_m\alpha R^{m-3/2},\\
 \|P_j w\|_{Y(a)},\ \|P_j\partial_x^{m-1}q\|_{Y(a)}
   &\simeq_m\alpha R^{m-5/2+2a},\\
 \Big\|\prod_i|V_{r_i}|\Big\|_{L^1_K L^2_x}
   &\simeq_m\alpha^3 R^{m-3/2}
     \simeq_m h^{2\gamma-1} H_\gamma(K)^2\mathcal E .
 \end{aligned}                                                    \tag{13}
$$
For the projected lower bounds use the same convergence after
the fixed annular projection in scaled variables. This tests
$\lambda h=1$ and proves sharpness of the cubic time power.

Replacing $\partial_x^{m-1}q$ by $q$ in the ball estimate fails.
Use $R\downarrow0$, $\alpha=\delta R^{3/2}$, $J=K=[0,1]$.
Then $E\lesssim\delta$, $B^2\lesssim\alpha^2$ by the ball
supremum and the scaled high Sobolev tails. As above
$|\partial e|\lesssim\alpha R+\alpha^2$ and
$\mathcal E\lesssim_m\alpha R^{m-3/2}$. The ball preserves
the linear profile, so $\|P_0q\|_{Y(a)}\gtrsim\alpha R^{-3/z}$,
giving divergent ratio at least $c_m R^{3a-m}$.

No smooth construction for arbitrary compatible data is supplied
by this special series. The first missing construction bound for
a regularized slope $v_R$ is uniformity in the cutoff of
$$
 \sup_{|t-t_0|\le c/(1+\|q(t_0)\|_{H^3})}
 \|v_R(t)\|_{H^3}\stackrel{?}{\lesssim}\|q(t_0)\|_{H^3}.
$$
The unweighted mass implication at $\gamma=2/3$ and the Jacobi
potential alone remain separate. This calculation awaits independent
review.

## Local versions

Only elementary arguments and reviewed modules enter. L8 and
M0-09 supplied leads, including the order-$m$ variant of (6).

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L26.md) | (L26.2), projection | 2AE752F6CB97 |
| [Conventions](../notes/notation.md) | Plane chart, blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | frame-symbols, frame-solved, frame-definition, frame-main, frame-slope | B24472725A08 |
| [L22](../tex/error.tex) | err-phase, err-waves, err-rows | 8433DCA10741 |
| [L23](../tex/dispersion.tex) | disp-kernel, disp-set | DB6E57711D97 |
| [L24](../tex/transfer.tex) | trf-goal, §§3–5 | CD946C94DD26 |
| [L25](../tex/counting.tex) | cnt-sizes, cnt-opt, cnt-fields, cnt-times, cnt-finite, cnt-envelope | 4B6C648D4DDB |
| [Earlier proof](L8-04-result.md) | (6)–(17) | 0100205AC34C |
| [Earlier audit](L8-03-audit.md) | (R6)–(R7) | 91B95F5D37CD |
| [Jacobi](M0-09-result.md) | (2)–(4) | 7400816B4E6F |
