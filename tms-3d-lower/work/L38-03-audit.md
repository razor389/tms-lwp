# L38-03 · Normal variation and grouped traces

26 December 2026 · [Card](L38.md) · [Calculation](L38-02b-normal.md)
· [Conventions](../notes/notation.md)

**Assessment.** I find L38-02b (1) and (13) supported with the
indicated smallness and the weight on both sides at equality.
For $\Delta>0$ this gives (L38.1) with separate block suprema.
At $\Delta=0$ the unweighted $H^{2/3}$ input in (L38.1) remains
open. Section 5 below gives a weaker sufficient trace condition
than the one in (1) for the unweighted output. I tested the
commuted equations and input powers from the card before reading
the calculation. I take the listed local results as inputs.
No estimate from A16 enters this audit.

## 1. Domain of the estimates

Take the fixed slice chart of L27 with $|p|\le A_1$,
$Q_p\ge q_1>0$, $P=p+C_p^Tq$, $q=dF$ and $Q(P)\ge3Q_p/4$.
Write $H=\mathbf g^{-1}$, $a_q=Q(P)^{-1/2}$,
$\Theta=a_q\partial q$. Keep $T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$
and $dV_{\mathbf g}=(a_0/a_q)\,dt\,dx=n\,dt\,d\mu_g$.
Use positive component lengths and $dx,dt$ for norms.
For $I=[-1,1]$, $2/3\le\gamma\le3/4$, $r=1+\gamma$,
$\Delta=\gamma-2/3$, use $\epsilon_r=\sqrt\Delta$ at positive
gap and $\epsilon_r=1$ at equality. Write $\lambda_j=2^j$,
$p_j=\sqrt{1+j}$ and
$$
 \|x\|_{\mathcal S}=\|x\|_2+
           \mathbf1_{\Delta=0}\|(p_jx_j)\|_6,\qquad
 \|f\|_{Y_s[K]}=\|(\lambda_j^s\sup_K\|P_j f\|_2)_j\|_{\mathcal S}.
$$
Here $P_0$ is the spatial ball and the sequence norms are
counting norms. Write $Y_s$ at a single time. For the smooth
exact L27 graph assume $\|q(0)\|_{Y_r}\le c\epsilon_r$,
equivalent up to fixed factors to L37 smallness. On either
closed half $K$ write
$$
 E=\|q\|_{Y_r[K]}+\|\partial q\|_{Y_\gamma[K]},\quad
 b_j=\sqrt{\lambda_j}\|P_j q\|_\infty,\quad B=\|(b_j)\|_2,\quad
 \mathfrak b=\|B\|_{L^2_K}.
$$
Then $E\lesssim c\epsilon_r$ and $\mathfrak b\lesssim c+c^3$
by L25, L27 and L31. In L31 the $l=j$ term of $c_j(K)$
controls the time row too. The strict mass term costs
$\Delta^{-3}(c\sqrt\Delta)^6=c^6$. All subsequent constants
use just the plane bounds, fixed profiles and the indicated
exponents, uniformly in $\gamma$, higher norms, truncation
indices and time direction. For the linear estimate use a
smooth $v$ with $dv$ and its derivatives continuous into
$H^\infty$, fixing the height in $L^6$ by one constant.
The estimate under review is
$$
 \|dv\|_{Y_\gamma[I]}\lesssim
 \|dv(0)\|_{Y_\gamma}+\|L_qv\|_{L^1_IY_\gamma},\qquad
 L_qv=\partial_\alpha(a_qH^{\alpha\beta}\partial_\beta v).
$$
For two constructed slopes satisfying the same threshold at
the same plane, replace $dv$ by their difference and drop
the source.

For $z=dv$, $A_q=a_qH$, $\pi=-A_q^{0\beta}z_\beta$,
$R_j^\alpha=[P_j,A_q^{\alpha\beta}]z_\beta$,
$$
 \partial_t P_j\pi=\partial_i(A_q^{i\beta}P_jz_\beta+R_j^i)-P_jL_qv,
 \qquad L_qP_jv=P_jL_qv-\partial_\alpha R_j^\alpha .
$$
The term $-\partial_t R_j^0$ persists. A direct absolute bound
on the unsmoothed potential also has a difficulty. In the L28
triple with a high $\Theta_i$ and two low factors the
$\lambda_i^\gamma$ output weight would cancel the entire
$\lambda_i^{-\gamma}$ energy gain. Its positive time reciprocal
$a$ would still cost $\lambda_i^{7a/3}$. This tests that proof
method only.

## 2. Free scalar and all input frequencies

Set $A=H/H^{00}$, $D=A^{\mu\nu}\partial_{\mu\nu}$.
Harmonicity gives $H^{00}D=\square_{\mathbf g}$. For $Dy=0$
and $M=\mathbf D(dy)$, use $G_{b,\alpha}=M_{\alpha\beta}e_b^\beta$.
Symmetry and the covector commutator give
$$
 \begin{aligned}
 \mathbf D^\alpha M_{\alpha\beta}
  &=-H^{\alpha\eta}\mathbf R^\mu{}_{\alpha\eta\beta}\partial_\mu y
    =\mathbf{Ric}_\beta{}^\mu\partial_\mu y,\\
 \mathbf D_\alpha M_{\eta\beta}-\mathbf D_\eta M_{\alpha\beta}
  &=-\mathbf R^\mu{}_{\beta\alpha\eta}\partial_\mu y .
 \end{aligned}
$$
Thus $\mathcal L G_b=(\mathbf D^\alpha G_{b,\alpha},dG_b)$
has exactly the frame derivatives in L38-02b lines 105–111.
Here $\mathbf{Ric}=-\Theta H\Theta$ and all of $\mathbf D e$
costs $O(B^2)$. The spatial rows of $M$ recover
$\partial_xdy$ with error $\|\mathbf\Gamma\|_3\|dy\|_6
\lesssim E\|\partial_xdy\|_2$, since $\mathbf\Gamma=U_q\partial q$.
The $00$ entry follows from $H^{\alpha\beta}M_{\alpha\beta}=0$.
Hence $\|M\|_2\simeq\|\partial_xdy\|_2$.

Let $U=\sum_b(\sup_K\|G_b\|_2+\|\mathcal L G_b\|_{L^1_KL^2})$.
For $w_b=e_by$ use $\partial_iw_b=G_{b,i}+dy(\mathbf D_i e_b)$.
In $L^{1/a}_K L^{1/(1/2-a)}_x$ for $28a=11,12,13$,
L25 applied to $G_b$ and inversion of the projected spatial
gradient give cost $C\lambda_j^{7a/3-1}U$ on annuli.
For the error use $\|\mathbf D_i e_b\|_3\lesssim E$ from L26
and its $L^\infty$ bound from L13. Bernstein from $2$ and $6$
after projection gives the smaller of
$C\lambda_j^{3a-1}U$ and $C\lambda_j^{3a-2} B^2 U$ on a slice.
The $L^{1/a}_K$ norm of the minimum after factoring out
$C\lambda_j^{3a-1}U$ is at most $(\mathfrak b^2/\lambda_j)^a$.
Thus $2a-1\le7a/3-1$ suffices. The ball follows from
$\|w_b\|_6\lesssim U$. In L28's triple for $\Theta_i,\Theta_l,w_{b,j}$
the exponents before shifting are $(2,2,3)/7$. Moving $1/28$
from a highest to a lowest index gives the summable factor
$2^{-(\max-\min)/12}$. Summing first in $j$ costs at most
$C(1+|i-l|)2^{-|i-l|/12}$. The two graph envelopes are in
$\ell^2$ with norm $O(E)$. This proves (4) with no output
restriction. L16 at any $s\in K$ now gives
$$
 U\lesssim\|dy(s)\|_{H^1}+(\mathfrak b^2+E^2)U .
$$
Finiteness before absorption follows on each fixed smooth graph
from smooth Sobolev gradients. L16 separately gives the order
zero estimate for $dy$.

For each $j\ge1$ the optimized L25 cuts use
$M_{\rm cut}=2^k\le\lambda_j$ and the additive length, error
and mass budgets in eq:cnt-budgets. The count satisfies
$N_j\lesssim1+\lambda_j^{1/3}R'_j$,
$\|R'\|_{3/2}\lesssim\mathfrak b^{4/3}$. The pieces work
simultaneously for $dy$ and all $G_b$, since L24 admits
arbitrary input support and both signs including the stationary
modes. Summing squared time observations gives the factor
$\lambda_j p_j\sqrt{N_j}$. To gain one derivative use
$\partial_xdy=G_{\rm sp}e^{-1}+\mathbf\Gamma_{\rm sp}dy$ in
components. The L26 frame modulus times the projection kernel
has $L^2$ norm $O(\lambda_j B)$. The commutator thus costs
$C\lambda_j B U$ in supremum. The same bound holds for
$\mathbf\Gamma_{\le j+5}dy$ after projection from $L^6$,
using (7). Above $j+5$ only comparable $dy$ returns, costing
$$
 C\lambda_j^{3/2} B U\sum_{l>j+5}\lambda_l^{-1/2}
 \lesssim\lambda_j B U .
$$
Invert with an enlarged annular multiplier on the whole
projected derivative. This gives (5), including the second
branch, with the ball treated by order zero.

Project both initial entries at $k$. For the energy and the
observation divided by $\lambda_j p_j\sqrt{N_j}$ the cost is
$C\min(1,2^{k-j})\|P_kdy(s)\|_2$. After weighting, both
tails decay at least as $2^{-|k-j|/4}$ and absorb $p_j/p_k$.
This justifies the separate suprema. For
$Z_j=\lambda_j^{-1/2}\|P_jdy\|_\infty$ and $Z=\|(Z_j)\|_2$,
the remaining observation weight in (6) is
$p_j(\lambda_j^{-1/6-\Delta}+\lambda_j^{-\Delta}\sqrt{R'_j})$.
At strict order multiply by $\sqrt\Delta$. At equality use
$\ell^3\ell^6\subset\ell^2$ on the second term.

For $Dy=f$ the retarded velocity impulse is exactly $f(\tau)$
since $A^{00}=1$. Restrict each homogeneous solution to the
oriented interval from its launch before applying Minkowski.
This costs the outer $L^1_KY_\gamma$. The fixed-graph
construction in lines 218–238 suffices. Conjugation by
$\mathsf S(q)^{1/2}$ makes the principal matrices symmetric.
Inserting a self-adjoint cutoff on both sides leaves no
derivative on the cutoff in the energy identity. Removing
either cutoff costs $C_q 2^{-N}\|z\|_{H^{m+2}}$ in $H^m$
for the first order system at cutoff $2^N$. The same argument
allows smooth zeroth order rows in the vertical system.
For compact smooth homogeneous traces the gradient hypothesis
also follows locally by uniqueness on shrinking balls, with
speed exceeding the uniform principal matrix norms in every
unit direction, comparing to the constructed solution.

## 3. Product and normal corrections

Write $w_j=1$ for $\Delta>0$ and $w_j=p_j$ otherwise.
For $s=\gamma,r$ the lower output kernel for products of a
high block at $l$ and frequencies through $l+C$ is
$2^{s(k-l)}$ on $k\le l+C$. The weights add at most
$\sqrt{1+|l-k|}$. For a smooth coefficient of $q,\mathsf S_jq$
the increment at $l$ costs $C\lambda_l^a\|P_lq\|_2$ with
$a=0,3$ spatial derivatives by telescoping both arguments.
This adds $2^{-(3-r)(k-l)}$ above $l$. With
$\sigma_0=19/12$ and $\rho_0=r-\sigma_0\ge1/12$ the
high multiplier in $H^{\sigma_0}$ acting on $Y_\gamma$
leaves $w_l\lambda_l^{3/2-\sigma_0}$, uniformly summable.
The same bounds hold with block suprema. For an $L^6$
height the ball acts by bounded convolution followed by
finite overlap and the annuli use gradient inversion.

Set $B_j=\sum_l2^{-|j-l|/16}b_l$. At spatial displacement
$h$ a coefficient difference costs
$C\sum_l\min(1,\lambda_l|h|)\lambda_l^{-1/2}b_l$.
Against the $P_j$ kernel its $L^{3/2}$ norm costs at most
$C\sqrt{\lambda_j} B_j$. Commuting first in the solved
time row, then in the product with $\partial q$ or
$\mathsf S_i\partial q$, proves (7) since $\|\partial q\|_3
\lesssim E$. This includes $\mathbf\Gamma$.

For $R=P_j,\mathsf S_j$ every term in $[D,R]y$ has the
form $[A,R]\partial_i dy$ with spatial $i$. Put
$M_y=\|dy(t)\|_{Y_\gamma}$ and $\lambda=\lambda_j$.
The three costs in $Y_\gamma$ are bounded respectively by
$$
 \begin{aligned}
 &C\lambda^\gamma w_j\lambda^{-1/2} B
                      \lambda^{1-\gamma}M_y/w_j,\\
 &C\lambda^\gamma w_j B M_y
                \sum_{l>j+4}\lambda_l^{1/2-\gamma}/w_l,\\
 &C E\lambda^{3/2} Z\sum_{l>j+4}\lambda_l^{-1}.
 \end{aligned}
$$
These use the kernel difference through $j+4$, comparable
returns inside $R$, and the high coefficient outside $R$.
The second sum converges uniformly since $\gamma-1/2\ge1/6$.
Thus (8) holds also on the ball. Inserting $y=q_\alpha$
uses $Z(t)\lesssim B(t)$
by (7) and $\|(B_j)\|_2\lesssim B$.

Use the ambient signed pairing and $\nu=a_q(-m^{-1}P,1)$,
$\nu_j=\nu(\mathsf S_jq)$, $f_j=\nu-\nu_j$.
Both $\nu$ and $\nu_j$ have signed unit square. By L28,
$D\nu=-V\nu$ with $V=(H^{00})^{-1}\Theta_{\alpha\beta}
\Theta^{\alpha\beta}$. Consequently for
$h_j=\nu\cdot\nu_j=1+c_j'$, $c_j'=-f_j\cdot f_j/2$,
$$
 (D+V)h_j=f_j\cdot D\nu_j+
 A^{\alpha\beta}(2\partial_\alpha\nu-\partial_\alpha\nu_j)
                         \cdot\partial_\beta\nu_j=\mathscr B_j .
$$
This uses only the product rule on $\nu_j\cdot\nu_j$.
The product with $P_j y$ gives (9), keeping both mixed rows.
On an affine background all corrections vanish. At $p=0$
the local test $F=f(x^1-t)$ has $\Theta$ of null rank one,
$V=0$ and $f_j\cdot f_j=0$. This checks the signs pointwise
and supplies no finite-energy example.

For (10) the identity $D q_\alpha=-(\partial_\alpha A^{\mu\nu})
\partial_\mu q_\nu$ follows by differentiating $DF=0$.
In $\mathsf S_jDq$ the two low inputs cost $C\sqrt\lambda B E$.
The high returns have the second sum above with $E$ replacing
$M_y$. Thus (8) and the chain rule give
$\|D\nu_j\|_{Y_\gamma}\lesssim\sqrt\lambda B E$.
Multiplying by $f_j$ gains $E\lambda^{-\rho_0}$ by the
tail in $H^{\sigma_0}$. For low output use
$C\lambda\|f_j\|_\infty\|D\nu_j\|_3\lesssim\lambda B^2$.
In the other products the factor $\mathsf S_j\partial q$
costs $C\sqrt\lambda B_j$ in supremum. Above $j+5$ pair it
with each high coefficient block and use annular overlap.
Below use the two tame terms. This proves the first row.

For $dc_j'=-f_j\cdot df_j$ use
$\|f_j\|_{Y_\gamma}\lesssim E/\lambda$,
$\|f_j\|_\infty\lesssim\lambda^{-1/2}B_j$ and the same low
estimate for $df_j$. Pair the high $df_j$ at $l$ with
$\mathsf S_{l-5}f_j$ by annular overlap. In the rest sum
first through $l\le k+4$ at $f_j$ frequency $k$. The cost
is $CE\sum_{k\ge j+2}\lambda_k^{-1/2}B_k
\lesssim CE\lambda^{-1/2}B_j$. For projection back to
$\mathsf S_j$, comparable high inputs cost
$C\sum_{k\ge j} B_k^2\lesssim B^2$. Replacing every $B_k$
by $B$ before this sum would fail.

## 4. Inversion, absorption and comparison

For $\mathcal P y=\sum_j h_jP_jy$, the tail estimates give
$\|c_j'\|_{X_{\sigma_0}}\lesssim E^2\lambda_j^{-2\rho_0}$
and $\|dc_j'\|_{Y_\gamma[K]}\lesssim E^2\lambda_j^{-\rho_0}$.
Thus $\mathcal P-1$ is small on $Y_\gamma$ and its differentiated
action is small on gradients in $Y_\gamma[K]$. For smooth data
first solve for $y-a_qv$ in $L^2$ using the summable supremum
of $c_j'$. All derivatives of these coefficients have rapid
decay in $j$ in every fixed Sobolev order on this graph.
Hence $(\mathcal P-1)a_qv$ is smooth Sobolev even with only
an $L^6$ representative of the height. The equation recovers
smoothness of the difference. The same multiplier bounds
apply to $a_q^{\pm1}$ and their derivatives. One constant
chosen at time zero suffices by L28.

With $\mathcal P y=a_qv$, $(D+V)\mathcal P y=(H^{00})^{-1}L_qv$.
The unweighted commutators sum to zero by convergence on
smooth gradients. The remaining ones cost
$CEB(BM_y+EZ)$ by (8) and
$\|c_j'\|_{H^{\sigma_0}}\lesssim E\lambda_j^{-1/2-\rho_0}B_j$.
The low coefficients in (10) give $CB^2\|P_jdy\|_2$ at $j\ge1$,
summed after output projection by the positive-order kernel
of §3. Summing these input costs absolutely would require an
unavailable $\ell^1$ bound. For the high coefficients use
$\|P_jy\|_\infty\lesssim\lambda_j^{-1/2}Z_j$ on annuli and
$\|P_jdy\|_\infty=\lambda_j^{1/2} Z_j$. The cost is
$CE\sum_j(B_j+\lambda_j^{-\rho_0}B)Z_j\lesssim CEBZ$.
Use the height multiplier for $\mathscr B_0P_0y$, costing
$CEBM_y$. These bounds prove (12). In (3) the coefficients
to absorb are $C(\mathfrak b^2+E\mathfrak b)$ and
$CE\mathfrak b/\epsilon_r$, both $O(c^2)$. A common decrease
of $c$ suffices. This proves the forced estimate (1).

In L29's exact segment with increment $\tau$, the fixed-pair
energy through four spatial derivatives costs $O_{\rm pair}(\tau)$
for the slope increment in $H^4$ and its time row in $H^3$.
Indeed the $H^8$ bound controls every coefficient through four
spatial derivatives in supremum, including the term linear in
the increment in eq:cmp-solved. Differentiating the quadratic
flux remainder once in spacetime and up to twice more in space
retains two such small factors. Its $L^1_IH^2$ cost dominates
the $L^1_IY_\gamma$ cost. The resulting errors sum to
$O_{\rm pair}(\tau)$ on a uniform mesh. Taking the mesh to
zero proves (13). For rough constructed slopes L31 gives
$C_IH^r$ convergence of compatible approximations within a
fixed reserve. The initial $H^r$ controls $Y_\gamma$. Pass on
finite output sets then increase them.

At equality, combining L28 with (1) on input $k$ gives the
minimum in lines 521–524. For $0<a<\gamma$ the weighted tails
are $2^{-a(k-j)}$ for $j<k$ and at most $2^{-(\gamma-a)(j-k)}$
for $j\ge k$. This proves the stated $H^a$ to $X_a$ bound
also for the projected forcing, by Minkowski.

## 5. A grouped corollary at weighted equality

Keep $\Delta=0$ and the same graph hypotheses. For
$0\le\alpha<1/6$ write $\delta=1/6-\alpha$,
$B_m^*=\{j:2^m\le1+j<2^{m+1}\}$, $m\ge0$. Define
$$
 \begin{aligned}
 x_j(f)&=\lambda_j^\gamma\|P_jf\|_2,\qquad
 g_m(f)=2^{(\alpha+1/3)m}\|x(f)\|_{\ell^6(B_m^*)},\qquad
 \|f\|_{G_\alpha}=\|(g_m(f))\|_2,\\
 \|z\|_{X_{\gamma,\alpha}}&=
 \|((1+j)^\alpha\lambda_j^\gamma\sup_I\|P_jz\|_2)_j\|_2 .
 \end{aligned}
$$
Then under the smooth variation hypotheses of (1),
$$
 \|dv\|_{X_{\gamma,\alpha}}\lesssim
 \delta^{-1/3}
 \big(\|dv(0)\|_{G_\alpha}+\|L_qv\|_{L^1_I G_\alpha}\big).       \tag{A}
$$
The same comparison holds for differences of the constructed
slopes with the initial difference alone on the right.

**Proof.** Project the data and source of the linear problem,
keeping the graph fixed. For one input group $m$ the $L^2$
trace norm is at most $C2^{-\gamma(2^m-1)}2^{-\alpha m}g_m$
by finite Fourier overlap and $\ell^6$ to $\ell^2$ on $2^m$
indices. The same bound applies pointwise to the source.
Use $u_m=g_m(dv(0))+\int_I g_m(L_qv)\,dt$, so $\|(u_m)\|_2$
is bounded by the parenthesis in (A). For output group $i<m$
use L28 on each half and geometric summation in $j\in B_i^*$.
Its contribution is bounded by
$$
 C\,2^{\alpha(i-m)}2^{\gamma(2^{i+1}-2-2^m+1)}u_m .             \tag{B}
$$
The kernel is bounded at $m=i+1$ and decreases at least
geometrically in $m-i$ beyond it.

To keep the stated $\delta$ dependence, set $d_*=\lceil1/\delta\rceil$
and $J_h=\{m:hd_*\le m<(h+1)d_*\}$. Apply (1) once to the
sum of the inputs in $J_h$. For each trace or source slice
the $Y_\gamma$ norm is at most
$$
 C\big\|(2^{\delta m}g_m)_{m\in J_h}\big\|_6
 \lesssim 2^{\delta h d_*}\|(g_m)_{m\in J_h}\|_2 .
$$
Indeed $(p_j^{-1})_j\in\ell^3$ and the
repeated projections have bounded overlap even at group
boundaries. Use this inequality before integrating the source
in time, with $\|(g_m(L_qv))_{m\in J_h}\|_2$ inside that
integral. For output groups $i\in J_k$, $k\ge h$, conversion
from the weighted sixth norm in (1) to $X_{\gamma,\alpha}$
costs at most $C d_*^{1/3}2^{-\delta k d_*}$ by Hölder,
first within each $B_i^*$ and then across $J_k$. Thus the
kernel in $k-h$ costs $C d_*^{1/3}2^{-(k-h)}$. Young and
Minkowski give (A) on this range. For $k<h$ use (B) on
the individual groups. All decompositions hold first for
finite sums. Fixed-graph smooth energy gives convergence
of the projected solutions and finite-output passage suffices.
The segment proof of §4 works since $H^2$ controls $G_\alpha$
uniformly. The rough passage uses $H^r$ at the initial face.

**Size of the trace.** With $H^\gamma_\alpha$ the slice version
of $X_{\gamma,\alpha}$ one has
$$
 Y_\gamma\subsetneq G_\alpha\subsetneq H^\gamma_\alpha .
$$
The first inclusion uses $2^{-\delta m}\in\ell^3_m$, the
second uses $|B_m^*|=2^m$. One nonzero $x_j$ in each large
group, of size $2^{-(\alpha+1/3)m}/(1+m)$ and
$2^{-\alpha m}/(1+m)$ respectively, witnesses strictness.
In particular (A) at $\alpha=0$ still requires more than
$H^\gamma$.

For ordinary $Y_\gamma$ input apply Hölder directly to (1).
The cost is $\|((1+j)^{\alpha-1/2})_j\|_3\lesssim\delta^{-1/3}$.
It is sharp already at $t=0$. On $j\in4\mathbb N$ up to
a finite cutoff take $p_jx_j=(1+j)^{(\alpha-1/2)/2}$.
The input weighted sixth power and target square are comparable
to $\sum_{j\in4\mathbb N}(1+j)^{-1-3\delta}$ through the cutoff.
The unweighted input square stays bounded. Realize these
tests by real velocity packets with Fourier support near
$\pm2^j(1,0,0)$ and zero height. The $j$ symbol is one at
the centers and neighboring projections only change constants.
Finite Schwartz tests admit compact approximations in $H^2$.
Use the plane graph or scale each finite trace into the L27
ball against zero for finite differences. At $\alpha=1/6$
this disproves the bound from ordinary $Y_\gamma$ by logarithmic
growth. It makes no assertion about $G_{1/6}$.

## 6. First missing implication

Removing the variation weight at $\Delta=0$ would first require
replacing the use of (6) at L38-02b lines 207–208. Even one
index $j$ with $d_j=1$, $R'_j=\eta>0$ violates a uniform
bound on the proposed majorant by $\|d\|_2$ as $j$ grows.
The count and energy norms allow this numerical test. It
does not realize a graph. A sufficient test retaining the
actual coefficient sum is to bound the right-hand sum of
(11) in $L^1_KH^{2/3}$ by
$$
 o_{c\to0}(1)\big(\|dy\|_{X_{2/3}(K)}
                    +\|Dy\|_{L^1_KH^{2/3}}\big)
$$
uniformly over the same graphs and smooth gradients. The free
energy part of §2 already holds with unweighted $\ell^2$,
and the multiplier estimates of §§3–4 still hold in that
norm. This would allow absorption without a separate endpoint
observation bound. The comparison here concerns a common
plane. It supplies neither physical localization nor
differentiability of the rough flow.

## Inputs checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L38.md) | (L38.1), tests 1–3 | D1300C4EAE11 |
| [Calculation](L38-02b-normal.md) | §§1–6, (1)–(13) | AAE96CADC374 |
| [Conventions](../notes/notation.md) | Chart, frames and spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | Lemma 1, eq:frame-main | B24472725A08 |
| [Current](../tex/current.tex) | Lemma 1, eq:cur-energy | 726E074326D3 |
| [Transfer](../tex/transfer.tex) | Lemma 2, eq:trf-budget, eq:trf-goal | CD946C94DD26 |
| [Counting](../tex/counting.tex) | Lemmas 1–3, eq:cnt-opt, eq:cnt-times, eq:cnt-finite, eq:cnt-prop | 4B6C648D4DDB |
| [Higher](../tex/higher.tex) | §2, eq:hi-gauss, §4 proof of Lemma 4 | A0BFF4CCCF0C |
| [Construction](../tex/construction.tex) | eq:sm-symmetric, Lemma 4 | CF0679C22C1B |
| [Jacobi](../tex/jacobi.tex) | Lemmas 1–3, eq:jac-block, eq:jac-vertical, eq:jac-increment | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | §2, eq:cmp-solved, eq:cmp-source | 55FF8359763C |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-count, eq:lim-weight | 7E3A111AEA50 |
| [Overview](../tex/overview.tex) | §2, eq:ov-small | 8081BFC7CF03 |
