# L38-03a · Independent sharpness audit on one plane

26 December 2026 · [Card](L38.md) · [Report under review](L38-02-sharp.md)
· [Conventions](../notes/notation.md)

**Verdict.** The lower bounds (9), (12) and the counterexamples
to (1), (13) in L38-02 are supported. The phase tests hold at any prescribed
$0<|t_*|\le1$ in the launch chart of any fixed admissible
$p$, for arbitrarily small positive launch thresholds. They
apply to a single time trace and hence also to separate block
suprema. A higher order on the right in (1) measures the
initial variation or difference. The individual backgrounds
have no uniform higher bound. The signed slice test (13)
leaves the time-integrated estimate open. At weighted equality
the example also forces an operator constant at least
$c(1/6-\alpha)^{-1/3}$ as $\alpha\uparrow1/6$.

Use $I=[-1,1]$, $A_r(G)=\|G\|_{H^r}+\mathbf1_{r=5/3}Z(G)$,
$\epsilon_r=\sqrt{r-5/3}$ for $r>5/3$ and $\epsilon_{5/3}=1$.
With $w_j=\sqrt{1+j}$, $\lambda_j=2^j$, write
$$
 Z(G)=\|(w_j\lambda_j^{5/3}\|P_jG\|_2)_{j\ge0}\|_{\ell^6},
 \qquad \|G\|_{a,\alpha}=\|((1+j)^\alpha\lambda_j^a
                            \|P_jG\|_2)_{j\ge0}\|_{\ell^2}.
$$

## 1. Independent test before reading the proposed proof

On the zero reference plane launch a small local spatial tilt
$\eta>0$. The exact local height and speed are
$$
 F_\eta=\eta x^1+f(x^1-c_\eta t),\qquad
 c_\eta=(1+\eta^2)^{-1/2},\qquad c_\eta'=-\eta c_\eta^3 .
$$
Indeed $Q=(1+\eta^2)(1+\eta c_\eta^2 f')^2$, and the Hessian
is the square of a null covector times $f''$. Use compact
height and velocity traces agreeing with these on $B_5$.
For $r\in[5/3,7/4]$, $\gamma=r-1$, $\lambda_j=2^j$,
take $f'=\sum_j\delta_j\lambda_j^{-r}\cos(\lambda_j\,\cdot)$
on finitely many separated indices. Varying $\eta$ gives
$$
 \partial_\eta\partial_1 F_\eta
 =1+t c_\eta'\sum_j \delta_j\lambda_j^{-\gamma}
                      \sin(\lambda_j(x^1-c_\eta t)).
$$
The initial velocity direction includes $-c_\eta'f'$. Even
retaining that term, the direction has bounded $A_r$ under
L38-02 (6). For two tilts separated by $h$, choose
$0<|h|\lambda_{\max\mathcal J}\ll1$ for the finite frequency
set $\mathcal J$. Then
$|\sin(\lambda_j(c_{\eta+h}-c_\eta)t_*/2)|\gtrsim
|h|\lambda_j$ simultaneously on the set. The global slope
quotient is bounded in $C_I L^2$ by L29 Lemma 1, so dividing
by $h$ does not enlarge the projection errors from outside
the cone. Section 2 below verifies this localization. This
gives the loss of one derivative for matched data. Removing
the velocity term is needed for a fixed purely low direction.

At equality the map of sequence
amplitudes to the weighted output at slope order $\gamma$ is
diagonal from $\ell^6$ to $\ell^2$, with multiplier
$(1+j)^{\alpha-1/2}$ acting on $w_j\delta_j$. Its norm on any
finite index set is
$$
 \left(\sum_j (1+j)^{3\alpha-3/2}\right)^{1/3}
$$
by Hölder, with equality for $(w_j\delta_j)^6$ proportional
to the summand. The ordinary $\ell^2$ constraint on $\delta_j$
costs a bounded factor by the same calculation at $\alpha=0$.
The divergent boundary is $\alpha=1/6$. The pure low input
and exact graph realization at that boundary require the
additional argument in Section 3.

## 2. Fixed chart, launch and local comparison

Keep $X=(\tau,z)$, $y=(t,x)=C_pX$ as in L29 eq:cmp-chart,
$P=p+C_p^Tq$, $q=dF$, $\ell=C_p^{-T}p$,
$a_q=Q(P)^{-1/2}$. The shift contributes
$D_p\beta_p\cdot\partial_x$ to $\partial_\tau$ on $F$.
Use $dt,dx$ and positive coordinate norms. In identities
$dV_{\mathbf g}=(a_0/a_q)\,dt\,dx=n\,dt\,d\mu_g$.
For $H_w=\mathbf g_w^{-1}$, $\xi=(-c,\omega)$ with
$H_w(\xi,\xi)=0$, differentiate in a constant direction $d_*$.
This gives
$$
 c' H_w(\xi,dt)=-H_w(\xi,\ell+w)H_w(\xi,d_*).
$$
At $w=0$ the two factors on the right before the minus
sign are $\ell_0+\omega\cdot\ell_{\rm sp}$ and
$d_{*0}+\omega\cdot d_{*\rm sp}$. Thus for $p\ne0$ take
$d_*=dt$ and choose $\omega$ off the first zero set.
For a physical spatial change the extra restriction
$D_p\beta_p\cdot\omega\ne n_p$ is attainable since $n_p>0$.
The cutoff correction in L38-02 lines 292–297 cancels
the entire physical time row. At $p=0$ the zero tilt is
degenerate. For $w=(0,\eta e)$ and $0<e\cdot\omega<1$ the
formula gives $c'=-\eta(e\cdot\omega)/(1+\eta^2)$ for $dt$,
and the spatial derivative in L38-02 lines 150–155 for
$d_{*\rm sp}\perp e$. A tangent rotation contributes its
actual speed as a factor.

With $D=m^{-1}(P_w,C_p^T\xi)$, $E_\xi=m^{-1}(C_p^T\xi,C_p^T\xi)$
one has $Q_wE_\xi=D^2$. For $s=f'(u)$, $u=\xi\cdot y$,
$$
 Q(P_w+sC_p^T\xi)=Q_w(1+sD/Q_w)^2,\qquad
 Q(P_w+sC_p^T\xi) E_\xi=(D+sE_\xi)^2 .
$$
Hence $H_q(du,du)=0$, $\Theta=a_q f''\,du\otimes du$,
$\operatorname{tr}_{\mathbf g}\Theta=\mathcal V=0$ for the
signed square $\mathcal V$. Here $L'=H_qdu$ is future,
$b^{-1}=-T(u)=nH_q(dt,du)\simeq1$, $L=bL'=T+N$.
The graph is timelike with $Q\ge3Q_p/4$ for sufficiently
small $|w|+\|s\|_\infty$.

For traces (7) the cutoff of each exponential has projected
$L^2$ size $O(1)$ on $|l-j|\le3$ and
$O_m(2^{3l/2}2^{-m\max(l,j)})$ otherwise by Fourier translation.
The height cutoff derivative costs one extra $\lambda_j^{-1}$.
After weighting, the far kernel is summable in $|l-j|$
also for $w_l/w_j\le(1+|l-j|)^{1/2}$, including $l=0$.
Thus $A_r\lesssim |w|+\delta$. Take $|w|+\delta$ small
against the minimum applicable constant times $\epsilon_r$
in L27–31 and the requested threshold, with room for the
low perturbation. L27 Lemma 4 supplies $Q\ge3Q_p/4$ on
$I=[-1,1]$, small $C_I H^r$ and $\mathcal I\le1$ on each
half. L31 agrees on smooth data. L28 applies separately
on these two halves.

In L29 eq:cmp-solved the lateral quadratic form on the ball
of radius $5-2|t|$ is
$\pm\mathsf S\mathsf A^i\nu_i-2\mathsf S$. At zero slope
the characteristic speeds are $0,0,\pm1$, so both forms
are nonpositive by smallness. Gronwall on the compact
cone gives equality for exact slopes and their linearizations,
and the heights agree by time integration. The argument on
backward cones from exterior points gives support enlargement
by $2|t|$ for compact variations. For projection on $B_1$ the
discarded fields outside $B_3$ cost $O_m(\lambda_j^{-m})$
for each $m$ by the kernel tails in $L^1$ and $L^2$,
using bounded explicit derivatives of the heights and the
global $L^2$ bounds. In particular no extension of the
uncut wave as a finite-energy graph is needed.

On $B_1$ the multiplier at $\pm\lambda_j\omega$ equals one
and all other separated indices and constants are annihilated.
The $L^2$ norm of any phase translate of the sine tends
uniformly to $(|B_1|/2)^{1/2}$ by integrating the double
frequency. For one index $h=\tau_0/\lambda_j$ in (8)
therefore gives sizes $\gtrsim\delta_j\lambda_j^{-r}$ for
the finite difference and $\gtrsim\delta_j\lambda_j^{-\gamma}$
for the variation. Removal of the velocity perturbation costs
$O(|h|\delta_j\lambda_j^{-r})$ and $O(\delta_j\lambda_j^{-r})$
respectively by L29 Lemma 1 and L28 eq:jac-increment.
For any fixed finite initial order the remaining direction
is bounded. The ratio grows as at least
$c\delta_j\lambda_j^{a-\gamma}$ at output order $a>\gamma$.
For finite Hölder exponent $\beta>r-a$ the corresponding
lower bound is $c\delta_j\lambda_j^{a-r+\beta}$.
The single weighted factor $\delta_j=\delta/w_j$ cannot
offset either strict power.

## 3. Opposite branch and logarithmic powers

One global $L^2$ cost of removing the velocity term over
many scales would not suffice for much higher output blocks.
The exact correction in L38-02 (10) avoids this problem.
With $\bar\xi=(-\bar c,\omega)$ at the negative root,
$2H_q(\xi,\bar\xi)$ is close to four. Thus $R'=O(s)$,
$R''=O(|s'|)$, and $G(\sigma)=\sigma+R(\sigma)$ is increasing
onto the line with $G'\simeq1$. The eikonal equation for
$\bar u=\bar\xi\cdot y+R(u)$ reduces to the displayed
definition of $R'$ since $H_q(\xi,\xi)=0$. Its raised
covector is past, so the future orientation would use
$-\bar u$. Harmonic graph coordinates give
$\square_{\mathbf g}\bar u=R''H_q(\xi,\xi)=0$.
Consequently $W=B_*(\bar u)-B_*(G(u))$ solves the scalar
wave equation, and $v_{\rm cor}=a_q^{-1}W$ solves the
vertical equation by L28 eq:jac-vertical. At $t=0$,
$$
 W=0,\qquad \partial_t W=(c-\bar c)B_*'(G(x\cdot\omega))
     =a_q c's_f(x\cdot\omega).
$$
This cancels precisely the term $-c's_f$ in the velocity
of $d_*\cdot y-t c's_f(u)$. There is no derivative of
$a_q^{-1}$ left in the initial velocity correction.

Put $\varepsilon_f=\|s_f\|_\infty+\|s_f'\|_\infty$.
The two arguments differ by $(c-\bar c)t$, and $B_*',B_*''$
are $O(\varepsilon_f)$ using $G'\simeq1$. Thus $W,dW,d^2W$
are $O(\varepsilon_f)$ on the uncut slab. In
$$
 dv_{\rm cor}=\sqrt{Q_w}\left((1+s_fD/Q_w)dW
                    +(D/Q_w)W s_f'(u)\xi\right)
$$
the first term is Lipschitz with bounded constant. For
the second, the commutator $[P_j,W]s_f'(u)$ is bounded by
$C\lambda_j^{-1}\|\partial_xW\|_\infty\|s_f'\|_\infty$
by the first absolute kernel moment. The remaining term
uses $\|P_js_f'(u)\|_\infty=\delta_j\lambda_j^{-\gamma}$.
This verifies (11) without a bound for $s_f''$.

At $r=5/3$, take $\mathcal J=[J,J^2]\cap4\mathbb Z$ and
$D_J=\sum_{\mathcal J}(1+j)^{-1}\simeq\log J$,
$\delta_j=\delta D_J^{-1/6}(1+j)^{-2/3}$.
The weighted sixth norm is $\delta$ and the unweighted
square sum is $O(\delta^2D_J^{-1/3}J^{-1/3})$. The relative
error from (11) and localization is at most
$$
 C\left(\delta 2^{-\gamma J}+
 \delta^{-1}D_J^{1/6}(1+J^2)^{2/3}2^{-(1-\gamma)J}\right)=o(1).
$$
The main coefficient $t_*c'$ is fixed and nonzero. Thus
all lower bounds hold simultaneously at the same time.
For $\sigma=1/6-\alpha\ge0$ the weighted trace satisfies
$$
 \begin{aligned}
 \|dv(t_*)\|_{\gamma,\alpha}^2
 &\gtrsim \delta^2 D_J^{-1/3}
              \sum_{j\in\mathcal J}(1+j)^{-1-2\sigma}\\
 &\gtrsim \delta^2 D_J^{2/3}(1+J^2)^{-2\sigma}.
 \end{aligned}
$$
At $\sigma=0$ this diverges, as it does for every larger
log power. For $0<\sigma\ll1$ choose
$J=\lceil\exp(1/\sigma)\rceil$. Then $(1+J^2)^{-\sigma}$
stays bounded below and $D_J^{1/3}\simeq \sigma^{-1/3}$.
The compact input is fixed, with uniformly bounded
$\|\cdot\|_{\gamma,\alpha}$ near $\alpha=1/6$, or with any
fixed Sobolev order. This gives the stated lower constant.
The matching upper bound $O(\sigma^{-1/3})$ for the diagonal
sequence map follows from $\sum_j(1+j)^{-1-3\sigma}\lesssim \sigma^{-1}$.
It supplies no upper estimate on general graphs.

For the finite comparison use precisely the affine path
of compact traces varying only the fixed low direction.
Fix $J$ before sending $h$ to zero. L27 bounds the integer
norms uniformly for this path, with constants depending
on $J$. Commuting L29 eq:cmp-solved to order $m$ uses
$H^{m+4}$ for coefficients and gives $O_J(|h|)$ for the
slope difference in $C_I H^m$ and in $C_I^1 H^{m-1}$
for $m\ge1$. Taylor's formula in eq:cmp-source then gives
$O_J(|h|)$ in $L^1_I L^2$ for the vertical source of
the height quotient. L28 eq:jac-increment on differences of
quotients makes their slopes Cauchy in $C_I L^2$. Compact
support gives the required $L^6$ representative. Higher
integer bounds and the solved time row give a smooth limit,
identified locally by the cone argument. Hence the finite
projected sum retains at least half the linear lower bound
for some $0<|h_J|$ sufficiently small. No uniform rate in
$J$ or differentiability at rough traces is used.

## 4. Affine test and the first unresolved estimate

For $q=0$ the multiplier $a_0$ is constant and the energy
of each $P_jdv$ is conserved, including $P_0$. For the
affine cap calculation $u=x\cdot\omega-t$, $L'=L$,
$n=b=1$. Differentiating either sign contributes
$\pm i\rho L'$ after raising. Radial Plancherel contributes
$\rho^6 d\rho\,d\omega$ bounded by $C\lambda^2\rho^2d\xi$
on the shell. Cauchy–Schwarz in angle gives the aperture
factor, lost upon triangle summation over the caps. For
an exact optical function the coarea density $nb$ times
$b^{-2}$ gives $n/b$ in the squared integral. These checks
justify the model calculation only.

For (13) use L38-02 lines 398–406. At $p=0$ only mixed
Hessian rows survive and their signed contraction times
$Z_v$ is $-2a_q^5|\partial_xq_{\rm t}|^2$. For fixed
$p$ the solved equation gives $\Theta_{00}=O(A^2\lambda)$,
and the rescaled leading profile is
$-2a_0^3|\partial\psi|^2$ with positive homogeneous
$\gamma$ norm. Smoothness in $A$ on fixed support gives
$$
 \|\mathcal V Z_v(0)\|_{H^\gamma}\simeq A^2\lambda^{1/2+\gamma},
 \qquad \|dZ_v(0)\|_{H^\gamma}\lesssim 1+A\lambda^{\gamma-1/2}.
$$
Here $A=\delta_j\lambda^{1/2-\gamma}$. The scaled bump
costs $O(\delta_j)$ in $H^r$ and $O(w_j\delta_j)$ in $Z$
at equality by the weighted Fourier square bound. Below
$\lambda$ use $\|P_l q\|_\infty\lesssim A$ and above it
use $C_m A(\lambda/\lambda_l)^m$. Thus $B^2\lesssim
A^2\lambda$ and $A^2\lambda\to\infty$. The ratio in (13)
grows at least like $\lambda^{\gamma-1/2}$. Integrating
the source size over a length $\lambda^{-1}$ would give
just $\delta_j^2\lambda^{1/2-\gamma}$.

For the direct source approach the first unsupported line is
$$
 \left(\sum_j\lambda_j^{2\gamma}
   \|P_j(\mathcal V Z_v)\|_{L^1_I L^2_x}^2\right)^{1/2}
 \stackrel{?}{\lesssim}\|dv(0)\|_{H^\gamma}.
$$
Indeed L28 eq:jac-block at $a=1/4$ charges
$\lambda^{7/6-\gamma}$ after the high output weight for
two equal high inputs and the scalar ball. Eq:jac-kernel
charges $\lambda^{\gamma-1/12}$. Neither positive exponent
is a lower bound. A repair along this route would require
an integrated gain for the signed interactions and control
of the divergence commutator including the temporal row
in L38-02 (3). The examples here leave (L38.1) itself
undecided.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L38.md) | (L38.1), step 2 | D1300C4EAE11 |
| [Draft](L38-02-sharp.md) | §§1–6, (1)–(13) | 4EEE747F0B66 |
| [Conventions](../notes/notation.md) | Chart, signs and spatial blocks | F19C3033D2F3 |
| [L27](../tex/construction.tex) | Lemma 4, eq:sm-small and eq:sm-common | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | Lemmas 1–3, eq:jac-block, eq:jac-kernel, eq:jac-vertical and eq:jac-increment | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | §1 and Lemma 1, eq:cmp-chart, eq:cmp-solved through eq:cmp-remainder | 55FF8359763C |
| [L31](../tex/completion.tex) | §1, eq:lim-small and Lemma 1 | 7E3A111AEA50 |
| [L35](../tex/flow.tex) | §6.2, eq:fl-tilt and eq:fl-tilt-data | 7D2DE3FFE08C |
| [L37](../tex/overview.tex) | eq:ov-norms, eq:ov-data, eq:ov-small | 8081BFC7CF03 |
