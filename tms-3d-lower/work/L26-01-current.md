# L26-01 · Higher covariant derivatives on the original slices

25 December 2026 · [Card](L26.md) · [Conventions](../notes/notation.md)

## Statement on a given graph

Use the plane chart $y=C_pX=(t,x)$ of L25, $|p|\le A_1$,
$Q_p\ge q_1>0$, $P=p+C_p^Tq$, $Q(P)\ge Q_p/2$.
Take a smooth exact graph with $q=dF\in C(J,H^\infty)$,
$J$ closed, $0<|J|\le1$, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
Use the $B,\mathcal I,H_\gamma$ of L25 at $\sigma=1/2$.
Write $D^{[m]}=\|q(t)\|_{\dot H^m}=\|\partial_x^m q(t)\|_2$
using ordered derivatives and positive coordinate norms in $dx$,
with $D^{[0]}=\|q(t)\|_2$. Time integration uses $dt$.
The symbol $m^{-1}$ in metric expressions denotes the flat dual.
Elsewhere $m$ indexes the integer derivative order.

For $V_r=\mathbf D^{r-1}\Theta$ with outermost derivative first,
$m\ge2$, $W=V_{m-1}$, let $e_A$ denote the ordered list of
$m$ frame columns with each label ranging from zero to three.
Put $w_A=W(e_A)$, $G_{A,\nu}=(\mathbf D_\nu W)(e_A)$ and
$\mathcal LG=(\mathbf D^\nu G_\nu,dG)$, keeping $\nu$ in
coordinates. For any closed $K\subseteq J$ with $h=|K|>0$,
$s_0\in K$, the following bounds hold even at arbitrary finite mass.
$$
 \begin{aligned}
 \|G(t)\|_2&\simeq_m D^{[m]}(t),&
 \|\mathcal LG(t)\|_2&\lesssim_m B(t)^2\|G(t)\|_2,\\
 \mathcal E_K(G)&=\sup_K\|G\|_2+\|\mathcal LG\|_{L^1_K L^2_x}
 \lesssim_m e^{C_m\mathcal I(K)}D^{[m]}(s_0),\\
 \sup_K\|q(t)\|_{\dot H^m}&\lesssim_m
       e^{C_m\mathcal I(K)}D^{[m]}(s_0),&
 \sup_K\|q(t)\|_{H^m}&\lesssim_m
       e^{C_m\mathcal I(K)}\|q(s_0)\|_{H^m}.
 \end{aligned}                                                   \tag{1}
$$
The last line includes $m=0,1$. One $\varepsilon$ suffices at all
orders. It depends only on the plane bounds and fixed cutoffs here.
The constants are uniform over the stated range of $\gamma$,
directions of time, intervals and smooth exact approximants satisfying
the hypotheses. No higher norm enters them. The spacetime estimate
of (L26.2) is separate. Its power is tested below.

## Trace and curl

Write $H=H_q=\mathbf g^{-1}$, $a_q=Q(P)^{-1/2}$ and
$U_q=H(\ell+q)$, $\ell=C_p^{-T}p$. With upward normal,
$\Theta=a_q\partial q$ and
$\mathbf\Gamma^\sigma_{\alpha\beta}=U_q^\sigma\partial_\alpha q_\beta$.
The derivative of the normal along a tangent vector $X_1$ is
tangent and pairs against $X_2$ as $-\Theta(X_1,X_2)$ by
orthogonality. Taking the tangent and normal
parts of the zero ambient curvature therefore gives
$$
 \mathbf R_{\rho\eta\mu\nu}
 =\Theta_{\rho\mu}\Theta_{\eta\nu}-\Theta_{\rho\nu}\Theta_{\eta\mu},
 \qquad
 \mathbf D_\mu\Theta_{\nu\eta}=\mathbf D_\nu\Theta_{\mu\eta}.
$$
Here $\mu,\nu$ give the commutator in that order. Minimality gives
$H^{\mu\nu}\Theta_{\mu\nu}=0$, hence
$\mathbf{Ric}=-\Theta H\Theta$ and $\mathbf D^\mu\Theta_{\mu\eta}=0$.
On a covariant tensor $Z_I$ write
$(\mathscr R_{\mu\nu}Z)_I=-\sum_b\mathbf R^\sigma{}_{i_b\mu\nu}
 Z_{I_b^\sigma}$ with $I_b^\sigma$ replacing slot $b$ by $\sigma$.
By Codazzi and the vanishing divergence,
$$
 \begin{aligned}
 \square_{\mathbf g}\Theta_{\alpha\eta}
 &=H^{\mu\nu}(\mathscr R_{\mu\alpha}\Theta)_{\nu\eta}\\
 &=\mathbf{Ric}^\sigma{}_\alpha\Theta_{\sigma\eta}
   -(\Theta:\Theta)\Theta_{\alpha\eta}
   +(\Theta H\Theta H\Theta)_{\alpha\eta}
 =-(\Theta:\Theta)\Theta_{\alpha\eta}.
 \end{aligned}                                                   \tag{2}
$$
The contraction $\Theta:\Theta=\operatorname{tr}(H\Theta H\Theta)$
is signed. A rank-one null $\Theta$ has zero contraction and can
have nonzero positive norm.

Commuting the inner and then outer wave derivative gives
$$
 \begin{aligned}
 (\square_{\mathbf g}\mathbf D Z)_{\alpha I}
      -(\mathbf D_\alpha\square_{\mathbf g}Z)_I
 &= H^{\mu\nu}\big((\mathscr R_{\mu\alpha}\mathbf D Z)_{\nu I}
                +\mathbf D_\mu(\mathscr R_{\nu\alpha}Z)_I\big)\\
 &=\mathbf{Ric}^\sigma{}_\alpha\mathbf D_\sigma Z_I
   -\sum_b\big(2\mathbf R^\sigma{}_{i_b\mu\alpha}
                         \mathbf D^\mu Z_{I_b^\sigma}
       +(\mathbf D^\mu\mathbf R^\sigma{}_{i_b\mu\alpha})
                         Z_{I_b^\sigma}\big).
 \end{aligned}                                                   \tag{3}
$$
Indeed $H^{\mu\nu}\mathbf R^\sigma{}_{\nu\mu\alpha}
=-\mathbf{Ric}^\sigma{}_\alpha$ on the derivative slot.
All free indices in the first line are differentiated covariantly.
For $Z=V_r$ the last sum has types $(1,1,r+1)$ and $(1,2,r)$
by Gauss. Differentiating a contraction increments one order
since $\mathbf D H=0$. Starting with (2) gives only cubics of
total order $m+1$ in $\square_{\mathbf g}W$.

Set $J_{A,\mu\nu}=\sum_b(\mathbf D_\nu W)
(e_A[b\leftarrow\mathbf D_\mu e_{a_b}])$. Direct differentiation gives
$$
 \begin{aligned}
 \mathbf D^\nu G_{A,\nu}&=(\square_{\mathbf g}W)(e_A)
                                  +H^{\mu\nu}J_{A,\mu\nu},\\
 (dG_A)_{\mu\nu}&=(\mathscr R_{\mu\nu}W)(e_A)
                                +J_{A,\mu\nu}-J_{A,\nu\mu}.
 \end{aligned}
$$
The free derivative index is covariant in this calculation.
L13 gives bounded $e,e^{-1}$ and $\|\mathbf D e\|_\infty\lesssim B^2$
including time. The stress multiplier alone sees the symmetric part
of $\mathbf D e_0$. The displayed terms require every column and
the antisymmetric entries as well. Thus $|V_m|\simeq_m |G|$ and
$$
 |\mathcal LG|\lesssim_m B^2|G|+
 \sum_{\substack{r_1+r_2+r_3=m+1\\r_i\ge1}}
 |V_{r_1}||V_{r_2}||V_{r_3}| .                                  \tag{4}
$$

## Solving the time rows and summing on a slice

With $q_{\rm t}$ the time component, the equations on the exact
graph are
$$
 \partial_t q_i^{\rm sp}=\partial_i q_{\rm t},\qquad
 \partial_t q_{\rm t}
 =-\frac{2H^{0i}\partial_iq_{\rm t}+H^{ij}\partial_iq_j^{\rm sp}}
              {H^{00}},\qquad -H^{00}\ge1/2 .
$$
Write these as $\partial_t q=A^i(q)\partial_iq$. Then
$\partial_t^2 q=dA^i(q)[A^k\partial_k q]\partial_iq+
A^i\partial_i(A^k\partial_k q)$. At every further time derivative,
apply $\partial_x^s(A^i(q)\partial_iq)$ on a factor
$\partial_x^s q$. Each connection inserts one first derivative.
This gives a finite expansion of $V_r$ into terms
$$
 A_s(q)\prod_{b=1}^d\partial_x^{s_b}q,\qquad
 s_b\ge1,\qquad \sum_b s_b=r .                                   \tag{5}
$$
Coefficients are smooth and bounded at every fixed order.
With the first $r$ slots spatial the linear term is
$a_q\partial_x^r q$ with the last component unrestricted.
Two-factor coefficients are $O_r(|p|+|q|)$ since $U_q$,
$d a_q$ and $d A^i(q)$ vanish at $p=q=0$.

All projections here use spatial Fourier multipliers $D_x=-i\partial_x$,
$\mathsf S_j=\chi(D_x/2^j)$, $P_j=\mathsf S_j-\mathsf S_{j-1}$
for $j\ge0$, $\mathsf S_{-1}=0$, with the smooth even cutoff
of L13 equal to one on the unit ball and zero outside radius two.
They commute with $\partial_t$.
For clarity, in L13 the high input $q_k=P_kq$, $k>j$, enters the
actual time row of $\mathsf S_j q$ as
$$
 \mathsf S_j(A^i\partial_iq_k)=\partial_i\mathsf S_j(A^iq_k)
                            -\mathsf S_j((\partial_i A^i)q_k).
$$
The $L^1$ differentiated kernel and the $L^{3/2}$ kernel both cost
$O(2^j)$, using $\|\partial_x q\|_3\lesssim E$ in the second term.
For $k\le j$ direct differentiation costs $O(2^k)$. Thus the L13
sum with $d_j=\|q_j\|_\infty$ is bounded by
$C\sum_{j,k\ge0}2^{-|j-k|/2}(2^{j/2}d_j)(2^{k/2}d_k)\lesssim B^2$.
There is no replacement of the equation by its cutoff analogue.

For homogeneous norms use
$\dot q_l=(\chi(D_x/\mu_l)-\chi(2D_x/\mu_l))q$,
$\mu_l=2^l$, $l\in\mathbb Z$. Put $d_l^*=\|\dot q_l\|_\infty$,
$x_l=\mu_l^{1/2}d_l^*$. Then
$$
 \sum_l d_l^*\lesssim E,\qquad \sum_l x_l^2\lesssim B^2,\qquad
 \sup_k\mu_k^m\|\dot q_k\|_2\lesssim_m D^{[m]} .
$$
For $l\ge1$ use L13 and the definitions. For $l\le0$ the input
$q_0+q_1$ suffices, with Bernstein gain $\mu_l^{3/2}$ on $L^2$
for the first sum and bounded $L^1$ kernels on $L^\infty$
for the second. The last bound is annular Plancherel.

Expand only the differentiated factors in (5). Sort the input
indices $k\ge l\ge\cdots$ with ties by slot. For total order $m$
and $d\ge2$ keep one derivative on $l$ and bound every other
frequency power by $\mu_k$ per derivative. This uses ratios
$\mu_j/\mu_k\le1$ even below one. Put the first input in $L^2$.
Bernstein and absolute summation give a cost at most
$$
 C_m D^{[m]}\Big(\sum_j d_j^*\Big)^{d-2}
        \sum_l d_l^*\sum_{k\ge l}2^{l-k}
 \lesssim_m E^{d-1}D^{[m]} .                                     \tag{6}
$$
Use the linear term directly. This proves the upper comparison,
also for the spatial derivative of every term of order $m-1$.
Consequently $\|w\|_6\lesssim_m D^{[m]}$, and the same holds for
each bare product in (5) of order $m-1$, by Sobolev before frame
contraction. Indeed for a compact scalar $v$, bound $|v|^4$
by the line integral of $|\partial_i |v|^4|$ in each direction.
Multiplying the three square roots and integrating by repeated
Cauchy–Schwarz gives $\|v\|_6^4\le\prod_i\|\partial_i |v|^4\|_1^{1/3}
\lesssim\|v\|_6^3\|\partial_xv\|_2$. Approximate in $H^1$.

For the products in (4) there are $d\ge3$ differentiated factors
of total order $m+1$. Keep one derivative on each of the second
and third indices $l,n\le k$. The cost $\mu_k^{m-1}\mu_l\mu_n$
now gives
$$
 \begin{aligned}
 \Big\|\prod_{i=1}^3 |V_{r_i}|\Big\|_2
 &\lesssim_m D^{[m]}\sum_{k\in\mathbb Z}
       \Big(\sum_{l\le k}2^{-(k-l)/2}x_l\Big)^2
 \lesssim_m D^{[m]} B^2.                                        \tag{7}
 \end{aligned}
$$
All remaining inputs use $\sum d_l^*\lesssim E\le1$.
The one-sided kernel is in $\ell^1$. These sums retain coincident
indices and every output including cancellation to the ball,
without an output orthogonality assumption. Smoothness identifies
the differentiated series and the bounds are uniform in partial
sums. There is no half-wave sign restriction.

## Reverse comparison with a common threshold

Absorbing $C_m E D^{[m]}$ from (6) would require a new smallness
test at each order. Instead, on the original slice,
$$
 \|q\|_\infty+\|q\|_{\dot H^{3/2}}
 +\sup_x\int_{\mathbb R^3}\frac{|\partial_x q(y)|}{|x-y|^2}\,dy
 \lesssim E .                                                     \tag{8}
$$
Use $\|\partial_x q\|_{10/3}\lesssim\sum_{l\ge0}
\mu_l^{8/5}\|q_l\|_2\lesssim E$ by Bernstein and $1+\gamma-8/5\ge1/15$.
The kernel on the unit ball belongs to $L^{10/7}$, and outside
it belongs to $L^2$. For $D^{[m]}>0$, rescale the slice to
$q(\rho x)$, $\rho^r V_r(\rho x)$ where
$\rho=(D^{[m]})^{-1/(m-3/2)}$. This preserves (5), (8) and the
spatial covariant derivative equations, and sets $D^{[m]}=1$.
Only the slice quantities are rescaled. Zero $D^{[m]}$ is immediate.

Take $p_r=2m/r$, $Y_r=\|V_r\|_{p_r}$ for $1\le r\le m$.
For $r<m$ set $\beta_r=(2m-1/2)/r$. Then $\|V_r\|_{\beta_r}\lesssim_m1$.
Indeed the Bernstein exponent for $\partial_x^r q$ in $L^{\beta_r}$
is $3/2+r(1-3/(2m-1/2))$, strictly between $3/2$ and $m$
already at the extreme indices $1$ and $m-1$. Sum on homogeneous
annuli by (8) below one and $D^{[m]}=1$ above. Apply Hölder in
(5) since $\sum_b 1/\beta_{s_b}=1/\beta_r$.

For each center $x$, (8) in polar coordinates gives at least half
the directions $\omega$ with $\int_0^\infty|\partial_x q(x+s\omega)|ds
\lesssim1$. Along each such ray,
$|\partial_\omega V_r|\le |V_{r+1}|+C_m|\partial_x q||V_r|$
by the full connection on the spatial derivative, including all
time slots of $V_r$. Gronwall backwards from $x+d\omega$ to $x$
costs at most $C_m$. Average over these directions and $R<d<2R$
and enlarge the positive integrals to all directions. Thus
$$
 |V_r(x)|\lesssim_m R^{-3}\int_{|z|\le2R}|V_r(x+z)|\,dz+
       \int_{|z|\le2R}|z|^{-2}|V_{r+1}(x+z)|\,dz .
$$
Young from $\beta_r,p_{r+1}$ respectively, with the second kernel
in $L^{2m/(2m-1)}$ since $2m/(2m-1)<3/2$, gives for every $R>0$
$$
 Y_r\lesssim_m R^{-d_r}+R^{a_*}Y_{r+1},\qquad
 d_r=3(1/\beta_r-1/p_r)>0,\qquad a_*=1-3/(2m)>0 .
$$
Choosing $R=Y_{r+1}^{-1/(d_r+a_*)}$, or passing to $R=\infty$
if $Y_{r+1}=0$, gives $Y_r\lesssim_m Y_{r+1}^{d_r/(d_r+a_*)}$.
Conversely, differentiate $\partial_i q_\nu=a_q^{-1}(V_1)_{i\nu}$
spatially $m-1$ times. A coefficient derivative inserts $V_1$,
and $\partial_i V_r$ consists of the corresponding $V_{r+1}$
and connection terms with $V_1,V_r$. Hölder gives
$$
 1\lesssim_m\sum_{\substack{s_b\ge1\\\sum_b s_b=m}}\prod_b Y_{s_b}
 \quad\Longrightarrow\quad Y_m\ge c_m>0 .                         \tag{9}
$$
Indeed all powers of $Y_m$ obtained on the right are strictly
positive. Undo the common scaling of $D^{[m]}$ and $\|V_m\|_2$.
This proves the reverse comparison. Now (4), (7) and (9) give
the first line of (1).

## The current and both time directions

Use $T=-nH\,dt$, $n=(-H^{00})^{-1/2}$, $\partial_t=nT+\beta_{\rm sh}$,
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$\varrho_q=Q_p^{-1/2}/a_q$. By L16, $|n-1|+|\beta_{\rm sh}|+
|\varrho_q-1|+|e-I_4|\lesssim\delta_p=E(|p|+E)$.
For one column take
$S=G\otimes G-\mathbf g H(G,G)/2$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$. The product rule
and torsion freeness give
$$
 \begin{aligned}
 \varrho_q^{-1}\partial_\alpha(\varrho_q\mathfrak j^\alpha)
 &=-G(e_0)\mathbf D^\nu G_\nu-G^\alpha e_0^\beta(dG)_{\alpha\beta}
                         -S^{\alpha\beta}\mathbf D_\alpha(e_0)_\beta,\\
 \varrho_q\mathfrak j^0\,dx&= S(T,e_0)d\mu_g\simeq |G|^2dx .
 \end{aligned}                                                   \tag{10}
$$
In the $e$ frame $2S(e_0,e_0)=\sum_a G(e_a)^2$, and
$T=e_0+O(\delta_p)$ gives positivity. The upper face has positive
sign. The spatial cutoff error at radius $R$ costs
$O(R^{-1}\int_K\|G\|_2^2dt)\to0$ by smoothness and (6).
Sum the upper face energies over $A$ to get $\mathcal F$.
By Cauchy–Schwarz and the first line of (1),
$$
 |\mathcal F'|\lesssim B^2\mathcal F+
      \sqrt{\mathcal F}\|\mathcal LG\|_2\lesssim_m B^2\mathcal F .
$$
Integrate in both directions from $s_0$, then integrate the
source estimate, absorbing $1+C_m\mathcal I(K)$ in the exponential.
At order one use $\Theta(\cdot,e_b)$ in (10). The free equations
then contain only the terms with $\mathbf D e_b$ by Codazzi and
the vanishing trace, and $|\Theta|\simeq|\partial_x q|$ by the
solved time rows. For order zero, L16 uses
$R(v)=\varrho_v-1-m^{-1}(\ell,v)$,
$\mathfrak h^\alpha=\delta^\alpha_0 R(q)-q_{\rm t}R_{v_\alpha}(q)$.
The graph equation and $dq=0$ give $\partial_\alpha\mathfrak h^\alpha=0$,
with $\mathfrak h^0=(1/(2Q_p)+O(\delta_p))|q|^2$ in $dx$.
Thus $\sup_K\|q(t)\|_2\le(1+C\delta_p)\|q(s_0)\|_2$.
Adding this to the homogeneous bounds proves (1).

Separately, assume $\mathcal I(J)\le1$ and the second line of
(L26.2) on every subinterval. Put $U=\sup_I\|G\|_2$ and
$P_*=\|\mathcal LG\|_{L^1_I L^2_x}$. By (4), L19 with unit weights
and margin $1-\gamma\ge1/4$, and L16 for $s\in I$,
$$
 P_*\le C_m\big(\mathcal I(I)U+|I|^{1/3}E^2(U+P_*)\big),\qquad
 U\le C(\|G(s)\|_2+P_*).
$$
Here $H_\gamma(I)\lesssim E$ already includes each time supremum
inside the square sum. Cut from $s_0$ in either direction using
$|I|+\mathcal I(I)\le\tau_m$. Taking $C'_m(\tau_m+\tau_m^{1/3})
\le1/2$ absorbs $P_*$ after substitution, with $E\le1$ unchanged.
By continuity of this additive budget at most
$2+(h+\mathcal I(K))/\tau_m$ pieces suffice for all frequencies.
Iterate the face bound and sum $P_*$. The slice proof of (1)
uses neither this assumption on the mixed products nor the partition.

## Order four and concentration on exact graphs

Fix any admissible plane. Let $\psi_0$ be real even Schwartz,
bandlimited with $\psi_0(0)=1$, and put
$\psi=(4\psi_0(x)-\psi_0(2x))/3=1+O(|x|^4)$,
$f_*=(x^1)^2\psi/2$. Use $F(0)=F_t(0)=\alpha f_*$,
$\alpha>0$ small, with support of the data transforms in
$|\xi|\le R_0$, $R_0\ge1$ fixed. The power series argument of
L13, eq:frame-series, applies because $H_0=m^{-1}$ for every
normalized plane and the solved coefficients are rational with
uniform analytic radius. On $[0,t_*]$, $t_*=(\log 2)/(2R_0)$,
it gives exact smooth slopes $q_\alpha=\alpha\,df+O(\alpha^2)$
in every fixed $C_t H^k_x$, where $f$ solves the flat wave with
both traces $f_*$. Indeed the $n$-th term is homogeneous of degree
$n$ in the initial amplitude. Fixing one sufficiently small
amplitude in the absolutely convergent bounds (including the
polynomial support factors at order $k$) gives the quadratic
remainder for all smaller amplitudes. Time derivatives follow by
the solved rows. In particular $E+\sup B\lesssim\alpha$ and
$Q(P)\ge Q_p/2$. These data need no spatial cutoff.

At $t=x=0$, $q_\alpha=0$. Write $S_1=\mathbf D\Theta$ and
$r=z=Q_p^{-1/2}\alpha$ to track the two tensor degrees separately.
Modulo symmetry the first two arrays have the following leading
entries, with every unlisted entry of order $O(\alpha^2)$.
$$
 (\Theta_{00},\Theta_{11})=(r,r)+O(\alpha^2),\qquad
 ((S_1)_{000},(S_1)_{011})=(z,z)+O(\alpha^2),\qquad
 |V_3|+|V_4|=O(\alpha^2) .
$$
Indeed each pair of flat time derivatives gives $\Delta_x$ and
the fourth and fifth derivatives of the linear height vanish here.
As a tilt check, on a pure spatial tilt in direction one,
$(V_2)_{111}/a_0=-3\ell_1\alpha^2$ exactly, since
$\partial_1\log a_q=-U_q^\rho\partial_1q_\rho$ and each
connection on $\Theta_{11}$ contributes $-\ell_1\alpha^2$
after division by $a_0$.

Apply (3) to $Z=\Theta$. In $(\square_{\mathbf g} S_1)_{000}$
the cubic coefficients in units of $r^2 z$ are $-6$ from the
derivative of (2), $-1$ from $\mathbf{Ric}^0{}_0$ and $-4$
from the two slots with $\mathbf R^1{}_{010}=r^2$ to leading
order. The curvature derivative vanishes to this order since
$\Theta_{\sigma0}$ selects $\sigma=0$ and the first pair of
lower curvature indices is antisymmetric. Differentiate the
cubic in direction zero. At leading order $\mathbf D_0\Theta$
replaces the same diagonal pattern $r$ by $z$, while
$\mathbf D_0 S_1=O(\alpha^2)$. The differentiated zero term
still vanishes since $\mathbf D_0\Theta_{\sigma0}$ selects
$\sigma=0$ too. In (3) for $Z=S_1$ all terms involving
$\mathbf D S_1$ are $O(\alpha^4)$, and the curvature derivative
again vanishes to cubic order because $(S_1)_{\sigma00}$ selects
$\sigma=0$. Using $e=I_4+O(\alpha)$ and the frame error in (4)
at $m=4$ gives
$$
 \mathbf D^\nu G_{(0,0,0,0),\nu}=-22rz^2+O(\alpha^4),\qquad
 B^2|G|+|\Theta|^2|W|=O(\alpha^4).                                \tag{11}
$$
This defeats the pointwise truncation for arbitrarily small data.
The term $|\Theta||V_2|^2$ in (4) has precisely the missing size.
As a numerical sign check, summing the four coordinate indices
directly at $r=z=1$ in the leading arrays, with diagonal signs
$(-1,1,1,1)$, returned $(-6,-1,-4,0)$ in (3) for $\Theta$
and zero for the curvature derivative on $S_1$.

For the power of $h$, take dyadic $\lambda\to\infty$,
$\alpha=\eta\lambda^{1/2-\gamma}$, $\eta>0$ fixed small, and use
$q(t,x)=q_\alpha(\lambda t,\lambda x)$ on $K=J=[0,t_*/\lambda]$,
scaling the height perturbation by $\lambda^{-1}$.
This preserves the exact equation. Bernstein with the original
$L^2,H^4$ bounds gives
$$
 \|P_jq(t)\|_\infty\lesssim\alpha
 \min\big((\mu_j/\lambda)^{3/2},(\mu_j/\lambda)^{-5/2}\big).
$$
Hence $B^2\lesssim\lambda\alpha^2$ and $\mathcal I(K)\lesssim\alpha^2$.
Scaling costs $\lambda^{\gamma-1/2}$ for the homogeneous slope norm
and $\lambda^{-3/2}$ in $L^2$. The initial trace gives the lower
bound and L19 gives the upper one in $E\simeq H_\gamma(K)\simeq\eta$.
In the original profile variables,
$V_r/(\alpha\lambda^r)\to Q_p^{-1/2}\partial^{r+1}f$ in
$C_t(L^2_x\cap L^\infty_x)$ at each fixed order by (5) and
the solved rows. The restriction of $f_*$ to the first axis is
nonzero, decaying and real analytic by compact Fourier support.
None of its derivatives vanishes identically. For each fixed
triple choose a common point where the three required derivatives
are nonzero. This persists on an open spacetime set by continuity.
Thus for $r_i\ge1$, $\sum r_i=m+1$, using (1) for $\mathcal E$,
$$
 \begin{aligned}
 \mathcal E_K(G)&\simeq_m\alpha\lambda^{m-3/2},\\
 \Big\|\prod_i |V_{r_i}|\Big\|_{L^1_K L^2_x}
 &\simeq_m \alpha^3\lambda^{m-3/2}
 \simeq_m h^{2\gamma-1}H_\gamma(K)^2\mathcal E_K(G).              \tag{12}
 \end{aligned}
$$
The constants here may depend on the profile. This tests the
positive product under the mass hypothesis, including equality
at $\gamma=2/3$. It gives no lower bound for a signed sum.

## Conditional continuation

Let $\Delta=\gamma-2/3$, $e_{\rm in}=\|q(t_0)\|_{H^{1+\gamma}}$.
For $\Delta>0$ take $e_{\rm in}\le c\sqrt\Delta$. For $\Delta=0$
take $e_{\rm in}+Z_{\rm in}\le c$ with
$Z_{\rm in}=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jq(t_0)\|_2)_j\|_{\ell^6}$.
By L25 on each existing closed interval of length at most one
starting at that face in either direction, $Q(P)\ge3Q_p/4$,
$E+H_\gamma(J)\lesssim e_{\rm in}$ and
$$
 \mathcal I(K)\lesssim h^{2\gamma-1} e_{\rm in}^2+
 \begin{cases}
   \Delta^{-3} h^{1+6\Delta}e_{\rm in}^6,&\Delta>0,\\
   h Z_{\rm in}^6,&\Delta=0 .
 \end{cases}
$$
Choose $c$ once to give $E\le\varepsilon$ and mass at most one.
Thus (1) controls every fixed integer order up to any putative
finite open end at distance at most one. In particular the $H^3$
slope is bounded. The solved rows bound $\partial_t q$ in each
$H^k$ by finitely many higher orders. Integration gives a common
strong smooth limiting slope in all $H^k$, with curl-free spatial
part. Integrating $q_{\rm t}$ from the initial height supplies
the limiting height. Given smooth local existence at that trace,
glue at the end using the solved rows for all time derivatives.
Smooth uniqueness would give a canonical continuation.

The first unsupported construction step here is existence for a
general compatible smooth trace $q_*$ inside the coefficient ball,
$$
 \exists\,\tau>0,\quad q\in C([-\tau,\tau],H^\infty),\qquad
 q(0)=q_*,\qquad \partial_t q=A^i(q)\partial_i q,\quad dq=0 .
$$
The special series above uses a fixed Fourier radius. Regularized
equations require their own estimates. No comparison, rough
uniqueness, continuous dependence or unrestricted endpoint
implication is used. This is a derivation for independent review.

## Versions checked

| Local file | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L26.md) | (L26.1), (L26.2), return to the graph | 2AE752F6CB97 |
| [Notation](../notes/notation.md) | Chart, signs, spatial blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | eq:frame-symbols, eq:frame-solved, eq:frame-main, eq:frame-slope, eq:frame-series | B24472725A08 |
| [L14](../tex/source.tex) | eq:src-solved, Codazzi before eq:src-slots | 002E316EA05A |
| [L16](../tex/current.tex) | eq:cur-first, eq:cur-div, eq:cur-energy, eq:cur-slope, eq:cur-positive | 726E074326D3 |
| [L19](../tex/propagation.tex) | eq:pr-weights, eq:pr-after | 38C7D1A39BB5 |
| [L25](../tex/counting.tex) | eq:cnt-chart, eq:cnt-sizes, eq:cnt-trace, eq:cnt-gap | 4B6C648D4DDB |
| [L8 lead](L8-04-result.md) | (3)–(9), (16)–(18), continuation | 0100205AC34C |
| [Earlier audit lead](L8-03-audit.md) | (R4), (R5), (R7), (R8) | 91B95F5D37CD |
