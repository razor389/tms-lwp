# L40-03d · Independent review of the critical variation norm

26 December 2026 · [Card](L40.md) · [Calculation](L40-02c-critical.md)
at $\mathtt{E3461F8701C6}$ · [Conventions](../notes/notation.md)

**Finding.** I find both bounds in (2) supported on the stated
smooth planes, (3)–(10) supported, and (1) supported for the
constructed physical solutions, including the height estimate.
The logarithmic threshold, its constant and the Besov obstruction
in §5 hold with two repairs below. The first failure as written
is the choice of the last shell in lines 386–388 for the whole
range $1/2<\rho\le1$. The forced high input at line 396 also
needs its frequency-dependent term.

## 1. Scope and the two lower bounds

Take finite $A>r=7/4$, $b=A-1$, $\gamma=3/4$. Take a smooth
exact L27 solution in the fixed chart $C_p$, $|p|\le A_1$,
$Q_p\ge q_1>0$, with $\|q(0)\|_{H^r}$ sufficiently small
independently of $b$. Use $q=dF$, $P=p+C_p^Tq$,
$Q=Q(P)\ge3Q_p/4$, $a_q=Q^{-1/2}$, $H=\mathbf g_q^{-1}$.
On the same slices $T=-nHdt$, $n=(-H^{00})^{-1/2}$,
$\partial_t=nT+n^2H^{0i}\partial_i$ and
$n\,dt\,d\mu_g=\sqrt{Q/Q_p}\,dt\,dx$. All norms are positive
component norms in $dt,dx$. Use $K$ from zero in either half
of $[-1,1]$, the separate block suprema of $X_a$ and
$\mathcal Y[K]$, and spatial $P_j$ including the ball. Put
$E_a=X_{a+1}(q)+X_a(\partial q)$, $E=E_\gamma$, $Q'=E_b$.
L31 eq:lim-regularity bounds $E_a$ by the initial $H^{a+1}$
norm up to a fixed order constant for $a=\gamma,b$.

Write $L_qv=\partial_\alpha(a_qH^{\alpha\beta}\partial_\beta v)$,
$D=(H^{00})^{-1}\square_{\mathbf g}$, $A^{\alpha\beta}
=H^{\alpha\beta}/H^{00}$. Use the $L^6$ representatives and
the L39 §4 smooth inverse $\mathcal P y=a_qv$ on each fixed
graph. Project the two initial entries and the **scalar**
$L_qv$ at input $k$ and solve, leaving the operator unchanged.
Set $e_k=\|P_kdv(0)\|_2+\|P_kL_qv\|_{L^1_K L^2}$.
L28 eq:jac-increment and L39 eq:st-plane on the traversal give
$C\min(1,2^{\gamma(k-j)})e_k$ at output $j$ for $dv$.
The same holds for $dy$. Indeed L40-01c (3) gives the upper
order, and at zero order
$$
 \|d(a_qv)\|_2\lesssim\|dv\|_2,\qquad
 \|d(\mathcal P-1)y\|_2
 \lesssim\sum_i\|f_i\|_\infty(\|f_i\|_\infty+\|df_i\|_3)
                  \|dy\|_2\lesssim E^2\|dy\|_2.
$$
Here $f_i=\nu(q)-\nu(\mathsf S_iq)$, $\|f_i\|_\infty
\lesssim 2^{-i/4}E$ and $\|da_q\|_3+\|df_i\|_3\lesssim E$.
Use $\|P_i y\|_6\lesssim\|dy\|_2$ and absorb. Both maps
are linear on this graph. After weighting, the kernel is
$2^{-(k-j)_+/2-(j-k)_+/4}$ acting on $2^{k/2}e_k$.
Young in $\ell^1$ and summation of the nonnegative integrals
prove the first line of (2) and $\|dy\|_{\mathcal Y[K]}
\lesssim F_{\mathcal Y}$.
Finite input sums converge blockwise by the zero order estimate.

For (3) fix $\sigma=5/8$, $d=1-\sigma=3/8$,
$B=B_\sigma$ and $Z=\|(z_j)_j\|_2$ with
$z_j=\mu_j^{-\sigma}\|P_jdy\|_\infty$.
L25 has $\beta=8/13$, $\alpha=3/13$ and strict gap
$\gamma-\sigma-\alpha/2=1/104$. At this fixed gap
eq:cnt-trace and eq:cnt-gap give $\|B\|_{L^2_K}\lesssim
\|q(0)\|_{H^r}$ after a lower order threshold choice.
For $\lambda=\mu_j$, $j\ge1$, the cutoff
$2^{\lfloor8j/13\rfloor}$ makes each variable cost in
eq:cnt-fixed at most $C\lambda^{3/13}$. L25 §2 arranges
eq:trf-budget on the resulting pieces. For a homogeneous
input of energy $e=\|P_kdy(t_0)\|_2$, any $t_0\in K$, the
two one-form energies including divergence and curl on $K$
are $O(e)$ and $O(\mu_k e)$ for $dy$ and
$(\mathbf D dy)(\cdot,e_a)$ by L39 §2. That step uses
$B_{1/2}\le B$. The first bound in eq:trf-goal with ordinary
time and $p_t=2$ costs $C\lambda\sqrt{1+j}$ per piece.
Sum squares of the actual forms over pieces. Recovering
$\partial_xdy$ costs in addition $C\lambda B_{1/2}\mu_k e$
in slice supremum before annular inversion by eq:st-count,
integrated once on $K$. Thus
$$
 \mu_j^{-\sigma}\|P_jdy\|_{L^2_KL^\infty}
 \lesssim \sqrt{1+j}\,\mu_j^{-1/104}
          2^{-|k-j|/2}\mu_k^{1/2}e .
$$
Both signs and stationary modes are covered by L24. The
ball follows by Bernstein. For $X_{1/2}$ the same kernel
without $\sqrt{1+j}\,\mu_j^{-1/104}$ follows by the two
energy bounds. Young in $\ell^2$ proves (3) for homogeneous
solutions. Use impulses with zero height and velocity $Dy(s)$,
since $A^{00}=1$. Restrict each to its oriented traversal
before Minkowski. This gives (3) from any $t_0$, with the
outer $L^1$ on the source. The same count at $\sigma=1/2$
would leave $\mu_j^{1/6}$ in place of $\mu_j^{-1/104}$.

## 2. The signed source and products

The upward unit normals use the signed ambient metric.
Thus $c'_j=-f_j\cdot f_j/2$, $dc'_j=-f_j\cdot df_j$.
For $V=(H^{00})^{-1}\Theta_{\alpha\beta}\Theta^{\alpha\beta}$
the identity $(D+V)\nu=0$ and the unit square of $\nu_j$
give $(D+V)(1+c'_j)=\mathcal B_j$ as in L40-01c (2).
The sum of $[D,P_j]y$ is zero. The terms left in
$\mathcal R$ have the three positive signs of eq:st-source,
with $\mathcal P Dy=(H^{00})^{-1}L_qv-\mathcal R$.
This retains the time term for $-a_qH^{0\beta}\partial_\beta v$.

Use $B_l,\widehat B_l$ of L40-02c §2 and $M_a=\|dy\|_{H^a}$
on a slice. For a smooth coefficient of $q,\mathsf S_jq$,
the spatial increment at scale $\mu_l^{-1}$ contributes
$$
 \sum_i\min(1,\mu_i/\mu_l)\|P_iq\|_\infty
 \lesssim \mu_l^{-\sigma}B_l
$$
since $\min(d,\sigma)>1/16$. The kernel norm in $L^{3/2}$
adds $\mu_l$, paired with $\|\partial q\|_3$. Applying
this first in the solved time row and again after truncation
gives $\|P_l(C\partial q,C\mathsf S_j\partial q)\|_\infty
\lesssim \mu_l^d B_l$, including $l=0$.

For $R=P_j,\mathsf S_j$ the commutators are
$[A^{\alpha\beta},R]\partial_i dy$ with $i$ spatial.
For coefficients through $j-6$ only wave indices near $j$
survive. The first kernel moment gives $\lambda^d BM_a$
at order $a$. Inside the projection, coefficients above
$j+4$ require comparable inputs of either sign and cost
$\lambda^a BM_a\sum_{l>j+4}\mu_l^{d-a}\lesssim\lambda^d BM_a$,
even at $a=1/2$. Near $j$, and above it outside the projection,
put the differentiated lower wave in supremum at cost
$C\lambda^{1+\sigma}Z$. After removing the constant,
the weighted coefficient costs $C_b\lambda^{-1}Q'$ at $b$
and $C\lambda^{-5/4}E$ at $1/2$. This gives (4) since
$1+\sigma-5/4=d$. For $y=q_\alpha$ the differentiated
lower sum costs $\lambda^{1+d}B$ instead, yielding
$C_b\lambda^d B E_a$ at $a=\gamma,b$.

In $\mathsf S_jDq$ use $Dq_\alpha
=-(\partial_\alpha A^{\mu\nu})\partial_\mu q_\nu$.
The same high return and the low bound $\lambda^dB$ give
$C_b\lambda^d B E_a$. Commuting and applying the chain rule
give this bound also for $D\nu_j$. The factor $f_j$ gains
$\lambda^{-1/8}$ by L40-01c (4)–(5) at $\gamma,b$.
The other terms of $\mathcal B_j$ have a truncated first
derivative. Through $j+5$ the two suprema cost
$C\lambda^d B_j$, and a separated higher factor has annular
output. In $dc'_j$ use $\|f_j\|_{H^a}\lesssim_b E_a/\lambda$
against the low $df_j$, or $\|f_j\|_\infty\lesssim
\lambda^{-\sigma}B_j$ against a separated higher $df_j$.
For $df_j$ at $l>j+5$ and $f_j$ at $k\ge l-4$ the sum is
bounded by $C_b E_a\sum_{k\ge j+2}\mu_k^{d-1}B_k
\lesssim_b E_a\lambda^{-\sigma}B_j$. This proves (5)
including cancellations of large inputs into the ball.

For (6) place the lower coefficient in supremum by $H^{13/8}$.
A lower $g$ through $l$ costs $C\mu_l\|g\|_{H^{1/2}}$
in supremum by geometric summation. The upper factor uses
$L^2$ and outputs $k\le l+C$ sum with $2^{-b(l-k)}$.
The argument applies with separate block suprema. At order
$1/2$ the high coefficient needs only $3/2$ derivatives in
this term. The constant part enters only the low coefficient.

The slice bounds on $c'_j$ from the square are
$E\lambda^{-\sigma-1/8}B_j$ at $13/8$ and
$C_b Q'\lambda^{-\sigma}B_j$ at $b+1$. In the high norm
the three powers left after (4) and (6) are $-3/8,-1/8,-1/4$.
At $1/2$ only the first is needed. Use eq:st-split at
$B_{1/2}$ for the low portions of $\mathcal B_j,dc'_j$.
On annuli their products cost $CB^2\|P_jdy\|_2$ before
weighting and sum with the output kernel above. The high
portions cost $C_b E_a\widehat B_jz_j$ since
$d+\sigma-1=0$ and $-\sigma+\sigma=0$. At $1/2$ use
$a=\gamma$. The height ball uses $\|P_0y\|_\infty
\lesssim\|y\|_6\lesssim M_{1/2}$. Apply Cauchy–Schwarz
in $j$ and restore the exterior $A^{\alpha\beta}$ by (6).
I get both lines of (7), with $Q'$ occurring only linearly.
Now $\sum_j\|c'_j\|_{H^{13/8}}\lesssim E^2$ uniformly by
the tail bound, so inversion at $1/2$ costs a constant.
The previous $\mathcal Y[K]$ estimate controls $M_{1/2}$
and its initial value. In (3) absorb
$CE\|B\|_{L^2_K}\|Z\|_{L^2_K}$ with a fixed lower reserve.
This gives (8) without using the high estimate.

## 3. Covariant propagation, reconstruction and inversion

To check (9) first take $Dy=0$, $z=dy$, $b=m+\delta$,
$m=\lfloor b\rfloor$, $0\le\delta<1$. For $m=0$ the
closed divergence-free form uses L40-01 (2) immediately.
For $m\ge1$ set $T_m=\mathbf D^m z$, taking the outer
derivative as the one-form slot. Curl acts by curvature
on $\mathbf D^{m-1}z$. For divergence start with
$\square_{\mathbf g}z=\mathbf{Ric}\cdot z$ and commute
the remaining derivatives by eq:hi-slot, including their
slots. Gauss and $\mathbf{Ric}=-\Theta H\Theta$ contribute
two derivatives of $q$ distributed on two factors.
Each connection introduces a differentiated $q$.
For $w=q,z$ use the homogeneous rows
$$
 \partial_t w_i=\partial_i w_{\rm t},\qquad
 \partial_t w_{\rm t}=-2A^{0i}\partial_iw_{\rm t}
                         -A^{ij}\partial_iw_j .
$$
Thus after removing smooth factors of $q$, every source
is a product of spatial derivatives of $q$ and $z$, of
total order $m+1$ with at least two differentiated graph
factors and one wave factor. Smooth multipliers and their
adjoints map $H^1$ by the $L^\infty$ and spatial derivative
$L^3$ bounds. At input and output indices $k,j$ this gives
$C_b 2^{-|k-j|}$ by forward and adjoint estimates. Restore
them last on $H^\delta$ or $X_\delta$.

For highest frequency $\Lambda=\mu_k$ use the $H^\delta$
cost $\Lambda^\delta$ on a slice. Put the top input in
$L^2$, moving all derivative powers except those indicated
below to $\Lambda$. Extra graph factors sum at cost $CE$.
With $\widetilde z_k=\sum_{l\le k}2^{-\sigma(k-l)}z_l$,
the two bounds are
$$
 \begin{array}{c|c|c}
 \text{top} & \text{weighted top cost} & \text{lower suprema}\\ \hline
 z & \Lambda^{\delta+m-1-b}M_b & \Lambda^{2d} B_k^2\\
 q & \Lambda^{\delta+m-b-1}Q' & \Lambda^{d+\sigma}B_k\widetilde z_k .
 \end{array}
$$
In the first row retain one derivative on each of two
lower graph factors, in the second one on a second graph
factor. The exponents sum to $-1/4$ and zero. Both lower
sequences are square summable, giving (10) on summing in
$k$, without any output separation. The time integral is
bounded by $C_b\int B^2 M_b+C_bQ'\|B\|_2\|Z\|_2$.

For reconstruction the total order is $m$. Terms with
no differentiated graph factor have type
$C(q)\partial_x^m z$. In purely spatial derivative slots
the leading coefficient is identity. For the other terms
with $z$ highest, a lower graph derivative costs
$C\Lambda^{3/4} E$. The output suprema for $j\le k+C_m$
cost at most $C_b\sqrt{1+k}\Lambda^\delta$ times uniform
$L^2$. This gives a summable
$C_b\sqrt{1+k}\Lambda^{-1/8} E X_{b-1/8}(z)$.
With $q$ highest this last output procedure could lose
$\sqrt{1+k}$ at $\delta=0$. Indeed disjoint time peaks at
unit $L^2$ size in each band through $k$ realize such a
loss for general paths. Instead sum the lower $z$ in
$L^4$ at cost $\sum_{l\le k}\mu_l^{3/4}\sup_K\|P_lz\|_2
\lesssim\Lambda^{1/4} X_{1/2}(z)$. At output $j$,
$L^{4/3}\to L^2$ costs $\mu_j^{3/4}$. Thus the kernel
on $\Lambda^{b+1}\sup_K\|P_k q\|_2$ is
$$
 \mu_j^{3/4+\delta}\Lambda^{m+1/4-(b+1)}
 =2^{-(3/4+\delta)(k-j)},\qquad j\le k+C_m .
$$
It sums in the difference index, also for output zero.
Use the singleton estimate at the initial face, invert
spatial derivatives on annuli and retain $X_{1/2}$ for the
ball. Interpolate $X_{b-1/8}$ between $X_{1/2}$ and $X_b$
and absorb by Young. L40-01 (2) at order $\delta$, (10)
and (3) on every prefix now leave a Gronwall coefficient
$C_b B^2$. This yields (9) for homogeneous waves. The same
oriented impulses as in §1 give the general result without
time derivatives of the source.

On paths $\|f_j\|_\infty\lesssim\lambda^{-1/4}E$ and
$X_{b+1}(f_j)\lesssim_b Q'$. The square gives
$X_{13/8}(c'_j)\lesssim E^2\lambda^{-1/4}$,
$X_{b+1}(c'_j)\lesssim_b E Q'\lambda^{-1/4}$.
Apply (6) term by term to $(\mathcal P-1)g$. Choose a
fixed index depending on $b$ so the upper tail multiplying
$X_b(g)$ costs at most $1/4$ using $E\le1$. On the other
indices use $X_{1/2}(g)$. This gives the inverse with
additional cost $C_b(1+Q')X_{1/2}(g)$, also on a slice.
For $dc'_jP_jy$ the coefficient above $j$ costs
$C_b EQ'$ at $b$ times the annular height supremum
$C\lambda^{1/2}\sup_K\|P_jdy\|_2$. This sums in
$\mathcal Y[K]$. Through $j$ its supremum costs
$CE^2\lambda^{3/4}$, leaving $\lambda^{-1/4}$ against
the weighted block of $dy$. The same tail split works.
Use the $L^6$ representative for the ball. For $d(a_qv)$
and the reciprocal, apply (6) on the slope and this same
split with $E,Q'$ on the differentiated coefficient.
Consequently conversion in both directions costs the
additional term at lines 331–335. The index choice never
changes the data threshold.

Apply the slice inverse to $g=Dy$ in eq:st-source. By
(6)–(8) and Cauchy–Schwarz, on any prefix $K'$,
$$
 \|Dy\|_{L^1_{K'}H^b}
 \lesssim_b F_b+(1+Q')F_{\mathcal Y}+\int_{K'} B^2 M_b\,dt .
$$
Here $F_a$ sums the initial $dv$ and $L^1_K L_qv$ in the
indicated norms. Use (9), the initial conversion and (8).
Gronwall for the prefix bounds and the full path conversion
give (2) since $\|g\|_{\mathcal Y}\lesssim_b\|g\|_{H^b}$.

## 4. Common plane and physical transfer

Along a compatible smooth data segment the $H^r$ and
$H^{b+1}$ sizes are bounded by their endpoint sums. On
a parameter step $\eta$, eq:cmp-solved at integer order
$m+1$ for $m>b+2$ gives $O_{\rm pair}(\eta)$ for the
slope increment at that order and its time derivative at
$m$ by symmetry and the solved row. The fixed higher bounds
come from L27. The two increment factors in eq:cmp-source
then give $O_{\rm pair}(\eta^2)$ in $L^1H^b$ after the
full divergence. Sum (2) and take the mesh to zero first.
The lower input also converges since $H^b$ embeds into
$\mathcal Y$. L31 approximation on a common reserve and
passage on finite output lists give both difference estimates
for the constructed paths.

Take two L35 traces in $H^{A+1}\times H^A$, slopes $G^i$
bounded by $M$ in $H^r$, $Q(G^i)\ge q_0>0$, and $J$ of L39.
Write $D_*=G^1-G^0$, $M_A=\sum_i\|G^i\|_{H^A}$ and
$W=\phi^1-\phi^0$.
If the tolerance on $\|D_*\|_\infty$ fails, Fourier splitting
gives a fixed lower bound for $\|D_*\|_2\lesssim\|D_*\|_{\mathcal Y}$.
Use the individual $X_r,X_A$ estimates of eq:fl-flow.
Otherwise use the finitely many common groups of eq:st-number
and eq:st-trace. The centered affine functions and velocities
cancel in the difference. For $a=1/2,b,A$ and integer $k>A$
the weighted input $n$ to output $l$ kernel is
$$
 2^{-(k-a)(l-n)_+-(1+a)(n-l)_+}.
$$
For $l>n$ take $k$ derivatives of the cutoff products and
use Poincaré on each undifferentiated centered primitive.
For $l<n$ move the derivative of an annular divergence
primitive to the cutoff or output. The primitive and its
local mean gain $2^{-n}$ in $L^2$ by inversion and overlap.
The synthesis profiles have bounded square sums of derivatives
through $k$ and give the same kernel. Take separate input
suprema before summation. Young in $\ell^1$ applies to
each group at $1/2$. Sum over the bounded number of groups,
including groups containing infinitely many disjoint cells.
At $b,A$ use the square estimates of L40-01d (2), including
the singleton plane costs. Hence the product term sums at
cost $C_{M,q_0,A} M_A\|D_*\|_{\mathcal Y}$.

For $(s,y)=X/R$, $(t,x)=(n_ps,D_p(y+\beta_ps))$ the trace
velocity is $n_p^{-1}(f_1-\beta_p\cdot\partial_y f_0)$
at $D_p^{-1}x$. The return time row is
$n_p q_{\rm t}+(D_p\beta_p)\cdot q_{\rm sp}$. Here
$dt=n_p ds$, $dx=(\det D_p)dy$, $0<c'\le n_p\le1$,
and the weak integral factor is $R^3/\sqrt{Q_p}$.
For physical slope $(v,w)$ the lapse, shift and density
are $\sqrt{Q/(1+|w|^2)}$, $vw/(1+|w|^2)$ and $\sqrt Q$.
The spatial linear maps have uniform finite band overlap,
translations preserve slice norms and fixed dilation uses
a shift on annuli and finitely many low outputs. L33 Lemma 7
applies by local $H^r$ control with $r>5/3$. Agreement from
$B_{4R}(Ri)$ reaches $B_{4R-|\tau|}(Ri)$ in either direction,
covering the synthesis supports.

If the lower reserve requires a smaller radius, eq:fl-flow
on the original $J$ gives uniform $H^r$ sizes, common margin
and $H^A$ sizes at most $C_{M,q_0,A}M_A$. Restart at a
bounded number of faces chosen only by lower parameters.
Uniqueness identifies the paths. Iterate the lower comparison
first, then the higher one, summing path norms over this
finite cover. This gives the two bounds
$$
 \|d_XW\|_{\mathcal Y[J]}\lesssim_{M,q_0}\|D_*\|_{\mathcal Y},
 \qquad
 \|d_XW\|_{X_b(J)}\lesssim_{M,q_0,A}
       \|D_*\|_{H^b}+M_A\|D_*\|_{\mathcal Y}.
$$
Recover the height at $A$
on annuli and integrate the time derivative on the ball
from zero, retaining $\|P_0W(0)\|_2$.

## 5. Sharpness, repairs and limits

Only the second input of the high bounds is changed here.
By finite overlap, uniformly for $1/2<\rho\le1$,
$$
 \|g\|_{\mathcal Y}
 \le \Big(\sum_{j\ge0}(1+j)^{-2\rho}\Big)^{1/2}
        \|((1+j)^\rho\mu_j^{1/2}\|P_jg\|_2)_j\|_2
 \lesssim (2\rho-1)^{-1/2}\|g\|_{\mathcal H_\rho}.
$$
Apply inside $L^1_K$ for forcing. For $\rho>1$ use monotonicity.

Use the corrected L40-02b test of L40-03a §§1, 3–5. Fix
$M>0$, $0<q_0\le1$, $0<|\tau_*|\le R/2$ and small fixed
tilt $p=(0,c,0,0)$ in the admissible family. Since
$d_p=\det D_p=\sqrt{Q_p}$, $n_p=1$, $\beta_p=0$.
Use $t=\tau$, $t_*=\tau_*$ and velocity
$\eta(z)(q_{\rm t}(0,D_pz)+h g_K(D_pz))$. In this section
$K$ is the last shell, $S_K=\sum_{k=k_0}^K k^{-1}$,
$\lambda=2^j/d_p$ and $d=\varepsilon\lambda^{-7/4}$.
For the radial data of L40-02b §1, integration with
$d\xi=\varrho^2d\varrho\,d\omega$ gives, on shell $k$,
$$
 2^{k/2}\|g_{K,k}\|_2\lesssim S_K^{-1/2}/k,\qquad
 \left(\frac{\sin(t_*|D_x|)}{|D_x|}g_{K,k}\right)(0)
 \gtrsim S_K^{-1/2}/k .
$$
The two signs combine to give the integral of
$\chi_0(2^{-k}\varrho)\sin^2(t_*\varrho)d\varrho/\varrho$,
bounded below for $k\ge k_0$ by one integration by parts.
The cap estimate $\int_{\rm cap}\varrho^{-3}d\xi
\lesssim\theta^2$ at aperture $\theta$ loses its gain on
summing the $O(\theta^{-2})$ caps. The common height event
has size at least $c_*\sqrt{S_K}$.

At fixed $K$, prescribe the modulated graph (2) of L40-02b
on that face, with unit $L^2$ profile inside the high-value
set. Its exact evolution from L27 back to zero and restart
have $\|q\|_{X_{a}}\lesssim_a d\lambda^a$ at $a=r,A$ by
the launch bounds and L31. The constants are independent
of $K$ for sufficiently large $j$ depending on $K$.
For the homogeneous variation $V$, writing $V_0$ for the
free height and $B'=(c/d_p)q_1$, the crucial sign is plus.
Indeed $L_q B'=0$ by translation,
$\partial_\alpha(a_qH^{\alpha\beta})=2H^{\alpha\beta}
\partial_\alpha a_q$ by harmonicity and
$\partial((1+B')a_q)=O(|q||\partial q|)$.
Thus the residual of $(1+B')V_0$ divided by $d\lambda$
in $L^1 L^2$ costs $O_K(\lambda^{-1}+d\lambda^{3/2})=o_K(1)$.
L28 controls the slope error, giving the lower bound
$c_*d\lambda^A\sqrt{S_K}$ at the projected observation
in L40-02b (6). With the corrected launch, (8) gives the
same bound on the physical difference divided by $|h|$ in
the limit $h\to0$. The tilt covers the velocity support
so $Q\ge1$ initially. L30 takes agreement from $B_3$ to
$B_2$ and L29 controls the projected quotient tails on $B_1$.
This uses one output on an actual graph, with both time signs.

* **Lines 386–388.** The proposed $K=\lceil\exp(1/(2\rho-1))\rceil$
  equals three at $\rho=1$ and may lie below the fixed $k_0$.
  Take $K=\lceil k_0\exp(1/(2\rho-1))\rceil$. Now
  $S_K\asymp(2\rho-1)^{-1}$ throughout the range and
  $$
   \|g_K\|_{\mathcal H_\rho}^2
   \lesssim S_K^{-1}\sum_{k=k_0}^K k^{2\rho-2}
   \le K^{2\rho-1}\lesssim_{k_0}1.
  $$
  For $\rho\le1/2$ let $K\to\infty$ and bound by the
  $\rho=1/2$ norm. The fixed spatial map has finite overlap
  and the cutoff is bounded uniformly for $1/2\le\rho\le1$
  by its rapidly decreasing Fourier kernel and weight ratio
  $\lesssim\langle\xi-\xi'\rangle^3$.
* **Lines 393–397.** For zero-data forcing the transition
  limit in L40-03a §5 costs the norms of
  $(a_qH^{00})(0)g_K$ up to constants. Subtracting the plane
  coefficient leaves $O_K(d\lambda)$ in $H^1$ and
  $O_{K,A}(d\lambda^{A-1})$ in $H^{A-1}$. Only the former
  enters the lower factor. A fixed $O_K(1)$ high bound does
  not follow for $A>11/4$. Use instead
  $$
   \frac{O_{K,A}(1+d\lambda^{A-1})}{d\lambda^A}
    =O_{K,A,\varepsilon}(\lambda^{7/4-A}+\lambda^{-1})=o_K(1).
  $$
  The homogeneous and physical high inputs already cost
  $O_{K,A}(1)$. First take the quotient or transition limit
  at fixed $K,j$, then $j\to\infty$ at fixed $K$.

Consequently the best high estimate constant is bounded
below by $c(2\rho-1)^{-1/2}$ for $1/2<\rho\le1$ on a
fixed class containing these tests, and diverges at and
below $1/2$. For $1<p\le\infty$ the Besov input is at
most $C_p S_K^{-1/2}$ by the $\ell^p$ norm of $1/k$,
finite overlap and the single cutoff kernel in §4.
The forcing correction vanishes at fixed $K$ since $H^1$
controls $B^{1/2}_{2,p}$. This rules out every such $p$
while (1) and (2) give $p=1$. These failures allow unbounded
higher data and use a fixed nonzero tilt.

The extension with the time and constants controlled by
$H^{r'}$ slopes, $5/3<r'<7/4$, remains separate. For the
particular exponents in (3) and the lower line of (4), one
would need
$$
 1+(1-\sigma)/(2+2\sigma)-\sigma<1/2,\qquad
 1+\sigma+1/2-r'\le1-\sigma .
$$
These imply $r'>\sqrt5-1/2$. This tests the displayed
majorants only. It gives no counterexample to comparison
at a lower background order or to unweighted existence at
$s=8/3$.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1) | 106394EE7625 |
| [Calculation](L40-02c-critical.md) | (1)–(10), §5, lines 386–397 | E3461F8701C6 |
| [Conventions](../notes/notation.md) | Chart, signs, blocks | F19C3033D2F3 |
| [Tensor propagation](L40-01-energy.md) | (2) | 63B6986F62A9 |
| [Tensor audit](L40-03-energy.md) | §§1–2 | 5722B26FDFD1 |
| [Normal reduction](L40-01c-normal.md) | (2)–(8), §5 | 9E1BE6B2BC7A |
| [Physical reduction](L40-01d-physical.md) | (2), restarts | 6EB3A342C2C1 |
| [Reduction audit](L40-03c-normal.md) | §§1–4 | BC4BEDD100F4 |
| [Focused test](L40-02b-focus.md) | §§1–5 with corrected chart and (7) | 7EF5E8373493 |
| [Test audit](L40-03a-sharp.md) | §§1, 3–5 | 985BBFEB56F1 |
| [One-form observation](../tex/transfer.tex) | eq:trf-budget, eq:trf-goal, Lemma 2 | CD946C94DD26 |
| [Counting](../tex/counting.tex) | eq:cnt-scales, eq:cnt-fixed, eq:cnt-trace, eq:cnt-gap | 4B6C648D4DDB |
| [Higher energy](../tex/higher.tex) | eq:hi-slot | A0BFF4CCCF0C |
| [Construction](../tex/construction.tex) | Lemma 4 | CF0679C22C1B |
| [Jacobi forcing](../tex/jacobi.tex) | eq:jac-increment | 6EC8BB96984C |
| [Smooth comparison](../tex/comparison.tex) | eq:cmp-energy, eq:cmp-solved, eq:cmp-source | 55FF8359763C |
| [Smooth cones](../tex/balls.tex) | Lemma 1 | 349BA2C1F077 |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-regularity | 7E3A111AEA50 |
| [Physical cones](../tex/local.tex) | Lemma 7 | 3336B178A42D |
| [Physical flow](../tex/flow.tex) | eq:fl-data, eq:fl-flow, §7 | 7D2DE3FFE08C |
| [Stability](../tex/stability.tex) | §§2–6, eq:st-plane, eq:st-count, eq:st-coeff, eq:st-source, eq:st-split, eq:st-number | 8EB95FB7CF9D |
