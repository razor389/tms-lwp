# L38-02b · Removing the unsmoothed Jacobi potential

26 December 2026 · [Card](L38.md) · [Normalized graph](../notes/notation.md)

We use the signed pairing of two ambient unit normals.
The signed identity in A16 (N3) is useful here. At $r=5/3$ its
old geometric sums have exponent zero. We replace them by
two square sums and the optimized count of L25. We also need
an order-one estimate for a free scalar without a separate
$L^3_t L^6_x$ estimate on curvature factors.

## 1. Claim and sizes

Use L38 on $I=[-1,1]$, $P=p+C_p^T q$, $q=dF$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $Q(P)\ge3Q_p/4$. Work in
the fixed normalized slices, $H=\mathbf g^{-1}$,
$a_q=Q(P)^{-1/2}$, $\Theta=a_q\partial q$,
$T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$,
$dV_{\mathbf g}=(a_0/a_q)\,dt\,dx=n\,dt\,d\mu_g$.
Use $dx,dt$ in all positive norms. Take $2/3\le\gamma\le3/4$,
$r=1+\gamma$, $\Delta=\gamma-2/3$, $\lambda_j=2^j$.
For block sequences $h$ put
$$
 \|h\|_{\mathcal S}=\|h\|_{\ell^2}+
 \mathbf1_{\{\Delta=0\}}\|(\sqrt{1+j}\,h_j)_j\|_{\ell^6}.
$$
Use $Y_s$ for this norm of $(\lambda_j^s\|P_j f\|_2)_j$
and $Y_s[K]$ for the same norm with $\sup_K$ inside each
entry. Thus $Y_s[K]=X_s(K)$ at strict order. Uniformly for
smooth exact backgrounds of L27 with
$\|q(0)\|_{Y_r}\le c\epsilon_r$ as in L37 and sufficiently small
$c$ I obtain, for $L_q v=\partial_\alpha
(a_q H^{\alpha\beta}\partial_\beta v)$,
$$
 \|dv\|_{Y_\gamma[I]}\lesssim
 \|dv(0)\|_{Y_\gamma}+\|L_qv\|_{L^1_I Y_\gamma}.                    \tag{1}
$$
Take smooth gradients with all derivatives continuous in $H^\infty$ and choose the $L^6$ height
representative by a single constant. Compact traces are allowed.
The constant is uniform in $\gamma$, higher norms, cutoff
parameters and both orientations. The endpoint input in (1)
includes a weight also on the variation. We return to this
distinction in §6.

For clarity the direct spatial commutation reads, with
$A_q=a_q H$, $z=dv$, $\pi=-A_q^{0\beta}z_\beta$,
$R_j^\alpha=[P_j,A_q^{\alpha\beta}]z_\beta$,
$$
 \begin{aligned}
 P_j\pi&=-A_q^{0\beta}P_jz_\beta-R_j^0,\\
 \partial_t P_j\pi&=\partial_i(A_q^{i\beta}P_j z_\beta+R_j^i)
                                      -P_j L_q v,\\
 L_q P_j v&=P_j L_q v-\partial_t R_j^0-\partial_i R_j^i .
 \end{aligned}
$$
There is no permission to discard the first commuted flux.
Instead set
$$
 A^{\alpha\beta}=H^{\alpha\beta}/H^{00},\qquad
 D=(H^{00})^{-1}\square_{\mathbf g}=A^{\alpha\beta}
                   \partial_\alpha\partial_\beta,\qquad
 V=(H^{00})^{-1}H^{\alpha\mu}H^{\beta\nu}
                    \Theta_{\alpha\beta}\Theta_{\mu\nu}.
$$
Harmonicity applies to every scalar. By L28 Lemma 2,
$(D+V)(a_q v)=(H^{00})^{-1}L_qv$. The normalization
$A^{00}=1$ removes the double time commutator and keeps both
mixed terms.

On each half $K$ write
$$
 E=\|q\|_{Y_r[K]}+\|\partial q\|_{Y_\gamma[K]},\quad
 b_j(t)=\sqrt{\lambda_j}\|P_j q(t)\|_\infty,\quad
 B(t)=\|(b_j(t))_j\|_{\ell^2},\qquad b=\|B\|_{L^2_K}.
$$
By L25 (eq:cnt-prop), L27 Lemma 4 and L31 (eq:lim-weight)
$$
 E\lesssim c\epsilon_r,\qquad b\lesssim c+c^3,\qquad
 \epsilon_r=\sqrt\Delta\ \ (\Delta>0),\quad \epsilon_r=1\ \ (\Delta=0).
 \tag{2}
$$
In particular all subsequent uses of propagation and transfer
are on given graphs with small integrated mass.

## 2. The free scalar

For a scalar $y$ write
$$
 Z_j(t)=\lambda_j^{-1/2}\|P_j dy(t)\|_\infty,\qquad
 Z(t)=\|(Z_j(t))_j\|_{\ell^2}.
$$
For $s\in K$ I claim
$$
 \|dy\|_{Y_\gamma[K]}+\epsilon_r\|Z\|_{L^2_K}
 \lesssim \|dy(s)\|_{Y_\gamma}+\|Dy\|_{L^1_KY_\gamma}.               \tag{3}
$$

**One derivative for homogeneous waves.**
First let $Dy=0$, $E_i=\|dy(s)\|_{H^i}$ for $i=0,1$.
L16 Lemma 1 gives $\sup_K\|dy\|_2\lesssim E_0$.
Put $M=\mathbf D dy$, $G_{b,\alpha}=M_{\alpha\beta}e_b^\beta$
using the L13 frame. Then
$$
 \begin{aligned}
 \mathbf D^\alpha G_{b,\alpha}
  &=\mathbf{Ric}_{\beta}{}^\mu\partial_\mu y\,e_b^\beta+
                 M_{\alpha\beta}\mathbf D^\alpha e_b^\beta,\\
 (dG_b)_{\alpha\eta}
  &=-\mathbf R^\mu{}_{\beta\alpha\eta}\partial_\mu y\,e_b^\beta+
             M_{\eta\beta}\mathbf D_\alpha e_b^\beta
                  -M_{\alpha\beta}\mathbf D_\eta e_b^\beta .
 \end{aligned}
$$
These are the covector commutator and its trace with the
L26 orientation. The signed Ricci tensor is $-\Theta H\Theta$.
The full connection is $O(B^2)$ in the frame. In coordinates
$\mathbf\Gamma=U_q\partial q$ has slice $L^3$ norm $O(E)$,
so the spatial rows, $\|dy\|_6\lesssim\|\partial_xdy\|_2$
and the solved time trace give
$\|M\|_2\simeq\|\partial_xdy\|_2$ by absorption.

Let $U$ be the sum over $b$ of $\sup_K\|G_b\|_2$ and the
$L^1_KL^2$ norms of the two displayed sources. We verify
$$
 \||\Theta|^2 |dy|\|_{L^1_KL^2}\lesssim E^2 U.                     \tag{4}
$$
Set $w_b=e_b y$. Then $\partial_i w_b=G_{b,i}+
dy(\mathbf D_i e_b)$. For $a\in\{11,12,13\}/28$ use
$Y(a)=L^{1/a}_K L^{1/(1/2-a)}_x$. L25 (eq:cnt-finite) and
spatial gradient inversion on annuli give
$\|P_j w_b\|_{Y(a)}\lesssim\lambda_j^{7a/3-1} U$
for the first term. For the error the same inverted norm
on a slice costs
$$
 C\lambda_j^{3a-1}\min(1,\lambda_j^{-1} B^2)U .
$$
Indeed $\|\mathbf D_i e_b\|_3\lesssim E$ by L26 §4,
$\|\mathbf D_i e_b\|_\infty\lesssim B^2$, and
$\|dy\|_6\lesssim U$. Use Bernstein from two or six respectively.
The minimum costs $O(\lambda_j^{-a})$ in $L^{1/a}_K$.
For the ball use $\|w_b\|_6\lesssim U$ directly.
Now $|dy|\lesssim\sum_b|w_b|$. Expand $\Theta,\Theta,w_b$
separately. Shift $(2,2,3)/7$ by adding $1/28$ on a lowest
and subtracting it on a highest frequency. With the two
L28 (eq:jac-block) estimates on $\Theta$ and the bound just
proved, the triple at $i,l,j$ costs at most
$$
 C c_i c_l 2^{-(\max(i,l,j)-\min(i,l,j))/12} U
$$
with the L25 graph envelope $\|c\|_{\ell^2}\lesssim E$.
The reciprocals sum to one in time and one half in space.
Summing in $j$ first gives a summable kernel in $i-l$ as
in L28 Lemma 1. This proves (4). L16 on each column gives
$U\lesssim E_1+(E^2+b^2)U$, so $U\lesssim E_1$.

**The observation at two.**
Use one optimized L25 partition per $j\ge1$ on $K$. For
$\lambda=\lambda_j$, $p_j=\sqrt{1+j}$ this gives
$$
 N_j\lesssim1+\lambda^{1/3}R_j',\quad
 \|R'\|_{\ell^{3/2}}\lesssim b^{4/3},\qquad
 \|P_j dy\|_{L^2_KL^\infty}
 \lesssim \lambda p_j\sqrt{N_j}\min(E_0,\lambda^{-1} E_1).
 \tag{5}
$$
Here $R'$ denotes the excess count and is independent of
the scalar. The L25 cuts use $M=2^k$ with the two additive
budgets in eq:cnt-budgets. The same bounds apply to each
original form $dy,G_b$ by L24 Lemma 2 and L25 Lemmas 1–2.
They cover both signs, the stationary components and unrestricted
input and frequency return on every piece. At two sum squares
in time before using the count. This proves the $E_0$ branch.

For the other branch recover $\partial_x dy$ from $G e^{-1}$
and $\mathbf\Gamma dy$. The commutator $[P_j,e^{-1}]G$
costs $C\lambda B U$ in spatial supremum by the
$|h|^{1/2} B$ modulus of L26 §4 and Cauchy–Schwarz on the
kernel. For $\Gamma=\mathbf\Gamma$, §3 below proves
$\|P_l\Gamma\|_\infty\lesssim\sqrt{\lambda_l}B$.
The factor through $j+5$ times $dy$ costs $C\lambda B U$
after projection from $L^6$. Above $j+5$ only $dy$ within
four indices of the coefficient returns. Its $L^2$ norm
costs $C\lambda_l^{-1} U$ and
$\lambda^{3/2}\sum_{l>j+5}\lambda_l^{-1/2}\lesssim\lambda$.
Integrate both errors in $L^2_K$ and invert the spatial
derivative after projection. This proves (5). At zero use
the $E_0$ bound with unit factor.

**Input and source.**
For each input block $k$ apply $P_k$ to both Cauchy entries.
The observed factor $\min(E_0,\lambda_j^{-1}E_1)$ and the
unscaled output $L^\infty_K L^2$ cost are bounded by
$C\min(1,2^{k-j})\|P_k dy(s)\|_2$. Weight by $\lambda_j^\gamma$
and sum by convolution. The tails have exponents
$\gamma,1-\gamma$, both at least $1/4$. The kernels preserve
$\mathcal S$ since $p_j/p_k\le\sqrt{1+|j-k|}$. Hence for some
sequence $d$ with $\|d\|_{\mathcal S}\lesssim\|dy(s)\|_{Y_\gamma}$,
$$
 \lambda_j^\gamma\sup_K\|P_jdy\|_2\lesssim d_j,\qquad
 \|Z_j\|_{L^2_K}\lesssim
 p_j\big(\lambda_j^{-1/6-\Delta}
             +\lambda_j^{-\Delta}\sqrt{R'_j}\big)d_j .
 \tag{6}
$$
Take $R'_0=0$. The first term is harmless. For the second
use $\sup_j p_j\lambda_j^{-\Delta}\lesssim1/\sqrt\Delta$
at strict order. At equality use
$\|\sqrt{R'}\|_{\ell^3}\|p d\|_{\ell^6}$, with $(p d)_j=p_jd_j$.
This proves the homogeneous bound. Convergence of partial sums
uses the $E_0$ estimate, hence also convergence of each fixed
output in the observation norm by Bernstein.

For $Dy=f$ superpose homogeneous waves of initial height zero
and velocity $f(\tau)$ from $\tau$ to $t$, oriented from $s$
to $t$. Indeed $A^{00}=1$ and the moving endpoint contributes
no height term on the first differentiation. At fixed smooth
coefficients these waves exist with smooth Sobolev gradients.
For detail, use the L27 symmetric matrices (eq:sm-symmetric)
with $q$ prescribed for the gradient system and bottom equations
$\partial_t z_i=\partial_i z_0$. For each integer $m\ge0$
differentiate through $m$ spatial derivatives, use the
symmetrizer and integrate by parts. Every positive derivative
of a coefficient is bounded with a fixed-graph constant, leaving
at most $m$ derivatives of $z$. A construction uses the
unknown $\mathsf S(q)^{1/2}z$, now with symmetric principal
matrices and bounded smooth lower coefficients, with a real
even low cutoff on each side of the spatial operator. This
bounded linear equation on $H^m$ has convergent successive
integrals by the exponential series. The same energy estimates hold
uniformly in the cutoff by self-adjointness, commuting the outer
cutoff past spatial derivatives only. The defect in $H^m$ is
$O(2^{-N})$ from the uniform $H^{m+2}$ bound at cutoff $2^N$.
The uncut energy applied to differences gives convergence
through every order. The limiting bottom equations recover
the height by time integration. Starting-time continuity
follows by uniqueness and the estimate on an interval
shrinking to the initial face. This also justifies the source
formula by differentiation for smooth Sobolev sources. For each
impulse bound its restricted observation by that of the whole
homogeneous wave, take the separate block suprema on its
oriented side and apply Minkowski. This proves (3) with the
outer $L^1$ on $Y_\gamma$.

## 3. Spatial products and the commutator

All estimates below are uniform in $\gamma$. Fix
$\sigma_0=3/2+1/12$ and let $\rho_0=r-\sigma_0\ge1/12$.
Write
$$
 B_j=\sum_{k\ge0}2^{-|j-k|/16} b_k,\qquad
 \|(B_j)_j\|_{\ell^2}\lesssim B .
$$
In positive orders $s=\gamma,r$, $Y_s$ obeys the tame
product rule with one factor in $L^\infty$. Also $H^{\sigma_0}$
multiplies $Y_\gamma$. These hold with corresponding block
suprema on paths, using $X_{\sigma_0}$ for the multiplier.
Indeed telescope the product of two low cutoffs, putting an
increment in $L^2$ and the lower sum in $L^\infty$. The output
$k$ for an increment $j$ satisfies $k\le j+C$, with summable
weighted kernel $2^{s(k-j)}$. For the multiplier as higher
input bound the lower sum by $C\lambda_j^{3/2-\gamma}
\|g\|_{Y_\gamma}$. This leaves $\lambda_j^{3/2-\sigma_0}$
even before using the multiplier's square sum. The other
ordering uses its bounded supremum. Separate constants.
Smooth coefficients of $q,\mathsf S_jq$ minus their value
at zero cost $O(E)$ in $Y_r[K]$ and after a coordinate
derivative in $Y_\gamma[K]$. For the first statement telescope
through spatial cutoffs. Each increment at $k$ has up to three
spatial derivatives in $L^2$ costing
$C\lambda_k^a\|P_k q\|_2$ at order $a$ by differentiating
the bounded coefficient of the increment. This gives the
additional upper-output kernel $2^{-(3-r)(l-k)}$ for $l>k$.
Time derivatives use the multiplier rule. The same arguments
apply in $H^{\sigma_0}$. A height $y$ multiplies $Y_\gamma$
at cost $C\|dy\|_{Y_\gamma}$ since the annuli give $H^{\sigma_0}$
and the ball has bounded supremum by the $L^6$ representative
and fixed convolution. For the ball multiplier use finite
overlap at high frequency. These arguments apply on paths.

For any such coefficient $C$, write $F'= \partial q$ for
the full array. Uniformly in the cutoff,
$$
 \|P_l(C F',C\mathsf S_j F')\|_\infty
       \lesssim\sqrt{\lambda_l} B_l.                                 \tag{7}
$$
A spatial difference of $C$ at displacement $h$ costs at most
$C'\sum_k\min(1,\lambda_k |h|)\|q_k\|_\infty$ by the chain
rule. Commuting $C$ through $P_l$ therefore costs at most
$C'\sqrt{\lambda_l}B_l\|F'\|_3$ in supremum by the kernel
$L^{3/2}$ norm with that difference. First use this on
$\partial_x q$ in the solved time row of L27. Spatial
derivatives satisfy (7) directly. For a low cutoff use
bounded convolution on each projected input. Commuting
once more proves (7), since $\|F'\|_3\lesssim E$ by Bernstein.
The same difference gives $\|P_l C\|_\infty\lesssim
\lambda_l^{-1/2}B_l$ on annuli.

For $R=P_j$ or $\mathsf S_j$, put $\lambda=\lambda_j$,
$M_y=\|dy(t)\|_{Y_\gamma}$. Then
$$
 \|[D,R]y\|_{Y_\gamma}\lesssim
              \sqrt\lambda(B M_y+ E Z).                             \tag{8}
$$
In each term $[A,R]\partial_i dy$ the index $i$ is spatial.
For the coefficient through $j+4$ only $dy$ through $j+9$
contributes, with cost in $L^2$ at most
$C\lambda^{-1/2}B\|\partial_x\mathsf S_{j+9}dy\|_2$ by
the kernel moment. For a function supported below $j+C$,
the $Y_\gamma$ norm costs at most $C\lambda^\gamma w_j$
times its $L^2$ norm, where $w_j=1$ at strict order and
$w_j=p_j$ at equality. The last derivative costs
$C\lambda^{1-\gamma}M_y/w_j$ by geometric summation.
For an index $l>j+4$ inside the projection, only comparable
inputs of $dy$ return. Their combined cost is at most
$$
 C\lambda^\gamma w_j B M_y
       \sum_{l>j+4}\lambda_l^{1/2-\gamma}/w_l
 \lesssim\sqrt\lambda B M_y .
$$
Outside the projection the $l$ coefficient costs
$C E \lambda_l^{-r}/w_l$ in $L^2$, and
$\|\partial_i R dy\|_\infty\lesssim\lambda^{3/2}Z$.
Use output below $l+C$ and sum $\lambda_l^{-1}$.
This proves (8), including the ball. In particular for
$y=q_\alpha$ the cost is $O(\sqrt\lambda B E)$ by (7).

## 4. The normal and the two coefficient ranges

Use the signed ambient pairing for $m+dz_4^2$ and define
$$
 \begin{aligned}
 \nu&=a_q(-m^{-1}P,1),\quad \nu_j=\nu(\mathsf S_j q),\\
 f_j&=\nu-\nu_j,\qquad h_j=\nu\cdot\nu_j=1+c_j',
 \qquad c_j'=-f_j\cdot f_j/2 .
 \end{aligned}
$$
The smoothed normal has unit length even though the cut slope
need not solve the equation. L28 Lemma 2 gives $D\nu=-V\nu$
in all ambient components. Thus
$$
 \begin{aligned}
 (D+V)(h_j y_j)
 &=h_j D y_j+\mathscr B_j y_j+
                2A^{\alpha\beta}\partial_\alpha c_j'\partial_\beta y_j,\\
 \mathscr B_j
 &=\nu\cdot D\nu_j+2A^{\alpha\beta}\partial_\alpha\nu\cdot\partial_\beta\nu_j\\
 &= f_j\cdot D\nu_j+
      A^{\alpha\beta}(2\partial_\alpha\nu-\partial_\alpha\nu_j)
                  \cdot\partial_\beta\nu_j .
 \end{aligned}                                                       \tag{9}
$$
The last line uses $D(\nu_j\cdot\nu_j)=0$. No second derivative
of the uncut normal remains.

For the mapping properties, $f_j$ is the slope tail times
a smooth coefficient. Thus in the path norms
$$
 \|f_j\|_{X_{\sigma_0}}\lesssim E\lambda^{-\rho_0},\quad
 \|df_j\|_{Y_\gamma[K]}\lesssim E,\quad
 \|d c_j'\|_{Y_\gamma[K]}\lesssim E^2\lambda^{-\rho_0}.
$$
On slices $\|f_j\|_\infty\lesssim\lambda^{-1/2}B_j$.
The tame product rule gives both
$\|c_j'\|_{X_{\sigma_0}}\lesssim E^2\lambda^{-2\rho_0}$
and $\|c_j'\|_{H^{\sigma_0}}\lesssim
 E\lambda^{-1/2-\rho_0} B_j$ on a slice.
For the two products in (9) set $\widehat B_j=B_j+\lambda_j^{-\rho_0} B$.
Then $\|(\widehat B_j)_j\|_{\ell^2}\lesssim B$, and
$$
 \begin{array}{c|cc}
       &\|\,\cdot\,\|_{Y_\gamma}&\|\mathsf S_j(\,\cdot\,)\|_\infty\\ \hline
 \mathscr B_j & C E\sqrt\lambda\,\widehat B_j& C\lambda B^2\\
 d c_j' & C E \lambda^{-1/2}\widehat B_j& C B^2 .
 \end{array}                                                         \tag{10}
$$
The entries are upper bounds.

First $\|D\nu_j\|_{Y_\gamma}\lesssim\sqrt\lambda B E$.
Indeed $Dq_\alpha=-(\partial_\alpha A^{\mu\nu})\partial_\mu q_\nu$.
In $\mathsf S_j Dq$ both factors through $j+5$ have
supremum $O(\sqrt\lambda B)$ by (7) and $Y_\gamma$ cost
$O(E)$. If either exceeds this range both have comparable
indices and the sum costs
$C\lambda^\gamma w_j B E\sum_{l>j+5}
 \lambda_l^{1/2-\gamma}/w_l\lesssim\sqrt\lambda B E$.
Apply (8) to $q_\alpha$. The chain rule for $D\nu_j$ adds
a product of two $\mathsf S_j F'$ with smooth multipliers,
which has the same bound. Thus $f_j\cdot D\nu_j$ fits the first
entry by its $H^{\sigma_0}$ multiplier. Its low output is
bounded by $C\lambda\|f_j\|_\infty\|D\nu_j\|_3\lesssim
\lambda B^2$. Group each remaining product as
$H' \mathsf S_j F'$ with $H'$ satisfying (7) and
$\|H'\|_{Y_\gamma}\lesssim E$. Below $j+5$ use the tame
product with each low supremum at most $C\sqrt\lambda B_j$
by geometric summation of (7). Above $j+5$ the outputs are
annular at the higher index, with the low factor bounded by
$C\sqrt\lambda B_j$. Only the lower range reaches $\mathsf S_j$.
This proves the first row.

For $dc_j'=-f_j\cdot df_j$ the low part of $df_j$ through
$j+5$ costs $C\sqrt\lambda B_j$ in supremum. Use
$\|f_j\|_{Y_\gamma}\lesssim E/\lambda$, by the tail and the
multiplier rule, and the supremum of $f_j$. In the higher part
$P_l df_j$ first pair with $\mathsf S_{l-5} f_j$. These
outputs are annular at $l$, so $\|f_j\|_\infty$ suffices.
The rest groups by $k\ge l-4$ for the index of $f_j$.
Its total $Y_\gamma$ cost is at most
$$
 C\sum_{k\ge j+2}\lambda_k^\gamma w_k
 \|P_k f_j\|_2\sqrt{\lambda_k}B_k
 \lesssim C E\sum_{k\ge j+2}\lambda_k^{-1/2} B_k
 \lesssim C E \lambda^{-1/2}B_j .
$$
For the low output only comparable high frequencies return.
Their supremum costs at most $C\sum_{k\ge j} B_k^2$ by (7)
and its coefficient version. This square sum replaces an
invalid absolute sum of scale-independent bounds at one half.

## 5. Absorption

Put $\mathcal P y=\sum_j h_j P_j y$. By the multiplier bounds
of §§3–4, both for a slice and in the stated path norms,
$$
 \|(\mathcal P-1)g\|_{Y_\gamma}\lesssim E^2\|g\|_{Y_\gamma},
 \qquad
 \|d(\mathcal P-1)y\|_{Y_\gamma}\lesssim E^2\|dy\|_{Y_\gamma}.
$$
Indeed use $c_j'$ as multiplier in the first and in the term
with $P_j dy$. For $dc_j'$ use $P_jy$ as multiplier and sum
$\lambda_j^{-\rho_0}$. The same rules give
$\|d(a_qv)\|_{Y_\gamma}\simeq\|dv\|_{Y_\gamma}$ by applying
them to $a_q$ and its reciprocal. For inversion,
$\sum_j\|c_j'\|_\infty\lesssim E^2$. On the fixed smooth
graph $\mathcal P-1$ and all its time derivatives map $L^2$
into arbitrarily high spatial orders by rapid decay of
the slope tails. Invert first by the norm series on $L^2$,
then use $y=a_qv-(\mathcal P-1)y$ and differentiate the
operator identity. For smooth gradients with only $L^6$ height,
$(\mathcal P-1)a_q v$ already belongs to every $H^m$ by the
same decay in $H^m$ and bounded derivatives of the height.
Solve for $y-a_qv$ on $L^2$. This gives an $L^6$ representative
with smooth Sobolev gradient. All such higher constants serve
only to justify operations with smooth data.

Use $\mathcal P y=a_qv$ in (9) with $y_j=P_jy$. Since
$\sum_j[D,P_j]y=0$,
$$
 \mathcal P Dy=(H^{00})^{-1}L_qv-
 \sum_{j\ge0}\big(c_j'[D,P_j]y+\mathscr B_j y_j+
          2 A^{\alpha\beta}\partial_\alpha c_j'\,\partial_\beta y_j\big).
 \tag{11}
$$
The commutators cost $C E B (B M_y+ E Z)$ in $Y_\gamma$ by
(8), the slice bound of §4 on $c_j'$ and summability of
$\lambda^{-\rho_0}$. For the last two products keep $A$ outside
the sum. Write the other coefficient $H'$ as $\mathsf S_jH'$
and the complementary high part.
For the low part the output lies below $j+C$. For $j\ge1$
the $L^2$ cost by (10) is at most
$C B^2\|P_jdy\|_2$ using spatial inversion on $y_j$.
Thus **sum these products in the output norm**, by the kernel
$2^{\gamma(k-j)}$ on $k\le j+C$, for cost $C B^2 M_y$.
For the high part the product with a factor supported below
$2\lambda$ has $Y_\gamma$ norm bounded by
$C\|H'\|_{Y_\gamma}$ times that factor's supremum, by expanding
$H'$ above $j$ and using the same kernel. Here
$\|y_j\|_\infty\lesssim\lambda^{-1/2}Z_j$,
$\|dy_j\|_\infty=\sqrt\lambda Z_j$. Thus the sum costs
$C E\sum_j\widehat B_j Z_j\lesssim E B Z$.
For the ball derivative the same estimates apply. For
$\mathscr B_0 y_0$ use the height multiplier, for cost
$C E B M_y$. All high inputs returning to the ball are included.

Writing $M_K=\|dy\|_{Y_\gamma[K]}$ and multiplying the source
by the bounded multiplier $(H^{00})^{-1}$, we have proved
$$
 \|Dy\|_{L^1_KY_\gamma}\lesssim
 \|L_qv\|_{L^1_KY_\gamma}+(b^2+E b) M_K+E b\|Z\|_{L^2_K}.
 \tag{12}
$$
In (3) the two coefficients to absorb are bounded by
$C(b^2+E b)$ and $C E b/\epsilon_r$. Both are $O(c^2)$
by (2). Take $c$ smaller once to absorb less than half,
convert at the input and on the path, and add the two halves.
This proves (1).

## 6. Finite differences and the boundary

For smooth traces on the same plane use the exact straight
data path of L29 §2 with $h=dv=q_{\theta+\delta}-q_\theta$.
The segment estimates there also give
$\sup_I(\|h\|_{H^4}+\|\partial_t h\|_{H^3})\le C_{\rm pair}\delta$.
Indeed use the symmetric energy on derivatives through four
in eq:cmp-solved and the uniform smooth path bounds through
order eight from eq:cmp-common. The Taylor remainder in
eq:cmp-source then satisfies
$$
 \|L_{q_\theta}v\|_{L^1_IY_\gamma}
 \lesssim\|D(q_\theta,h)\|_{L^1_I H^2}\le C_{\rm pair}\delta^2 .
$$
Here $D(q_\theta,h)$ denotes L29's remainder divergence.
Its time derivative of the flux has the same two powers of
$\delta$ by Leibniz. Choose one constant for each height
increment by L28 §3. Apply (1) to each increment, add on a
uniform partition and let its mesh vanish. This gives
$$
 \|q^1-q^0\|_{Y_\gamma[I]}
       \lesssim \|q^1(0)-q^0(0)\|_{Y_\gamma}.                         \tag{13}
$$
For rough constructed data use compatible smooth approximations
on the plane with a fixed reserve in the smallness threshold.
L31 gives convergence in $C_I H^r$ for both solutions.
Convergence of initial differences in $Y_\gamma$ follows
already from $H^r$. Pass first on finite sets of output blocks,
then by monotonicity. No differentiability of the solution map enters.

At weighted equality the homogeneous estimate with
**unweighted** $H^\gamma$ trace and $X_\gamma$ target remains
open here. On every $0<a<\gamma$ one does have the unweighted
$H^a$ to $X_a$ estimate. For the linear solution on input $k$
and output $j$ use the minimum of the L28 energy and (1),
$$
 C\min(1, (p_k/p_j) 2^{\gamma(k-j)})\|P_k dv(0)\|_2 .
$$
Existence on this fixed smooth graph follows by the construction
in §2 with the smooth first order terms from the vertical
equation. For $j\ge k$ the ratio is at most one and for $j<k$
use the first entry. Young gives cost
$C(a^{-1}+(\gamma-a)^{-1})$ after weighting. The same argument
works with the forced norms by projecting the source as well,
using L28 (eq:jac-increment) for the other bound, then gives
finite differences by the preceding subdivision. For a compact
trace use its ordinary height, for other traces the homogeneous
representative. At $a=\gamma$ this argument loses the upper
tail kernel. Also (6) at $\Delta=0$ alone cannot bound $Z$ by
unweighted $\ell^2$ energy. Numerically put $d_j=1$ and
$R'_j=\eta>0$ on just one arbitrarily high index. The upper
cost there grows as $p_j\sqrt\eta$ even at fixed small $\eta$.
This tests the implication from the displayed sequence norms
only. It gives no graph counterexample. One precise missing
estimate is (12) with the last term replaced by a small multiple
of the unweighted $X_{2/3}$ and free source norms at equality,
using the actual sum in (11). Physical localization is separate.

## Local inputs and comparisons

The four parent notes supply a method to test. No estimate
from the higher regularity project is used as an input.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L38.md) | (L38.1), steps 1–3 | D1300C4EAE11 |
| [Conventions](../notes/notation.md) | chart and blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | Lemma 1 | B24472725A08 |
| [Current](../tex/current.tex) | Lemma 1 | 726E074326D3 |
| [Transfer](../tex/transfer.tex) | Lemma 2, eq:trf-goal | CD946C94DD26 |
| [Counting](../tex/counting.tex) | Lemmas 1–3, eq:cnt-prop, eq:cnt-finite | 4B6C648D4DDB |
| [Higher](../tex/higher.tex) | §§2, 4–5 | A0BFF4CCCF0C |
| [Construction](../tex/construction.tex) | Lemma 4, eq:sm-symmetric | CF0679C22C1B |
| [Jacobi](../tex/jacobi.tex) | Lemmas 1–3, eq:jac-increment | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | §§1–2, eq:cmp-solved, eq:cmp-source | 55FF8359763C |
| [Completion](../tex/completion.tex) | Lemmas 1–2, eq:lim-weight | 7E3A111AEA50 |
| [Free wave](../../work/A16-01-free.md) | (F2)–(F4) | C3290D9B39B5 |
| [Commutator](../../work/A16-01-products.md) | (P1)–(P5) | CE9338B95821 |
| [Normal](../../work/A16-01-normal.md) | (N1)–(N7) | 8C78FBF3FCA3 |
| [Conversion](../../work/A16-01-energy.md) | (E2)–(E5) | AE470B537332 |
