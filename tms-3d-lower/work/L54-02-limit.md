# L54-02 · Strong completion on the original slices

27 December 2026 · [Card](L54.md) · [Edition 12](../review/2026-12-27-publication-12-final/main.tex)

Independent derivation from the frozen text through §14. The passage
on physical balls in §5 below takes only the smooth cone inequality
of [L54](L54.md) as a further premise. The target uses the strict
part of [L31-04](L31-04-result.md). No rough uniqueness is assumed.

## 1. Statement and approximation

Fix $|p|\le A_1$, $Q_p\ge q_1>0$, $I=[-1,1]$ in the chart (2.2),
$y=(t,x)=C_p X$, $X=(\tau,z)$. Put
$$
 5/3<a<\infty,\quad r=\min(a,7/4),\quad
 \Delta=r-5/3,\quad \rho_\sigma=\min(2\sigma-3,1)
 \quad(\sigma=r,a).
$$
For real compatible $v=(F_1,\partial_xF_0)\in H^a$ assume
$e_{\rm in}=\|v\|_{H^r}\le c\sqrt\Delta$. Use positive component
norms, $dt\,dx$ and (1.2)–(1.3), including the ball. For $0<\rho\le1$
write
$$
 \mathcal M_\rho(V)^2=
 \sup_{K\subseteq I} |K|^{-\rho}
 \sum_{j\ge0}\mu_j\|P_j V\|_{L^2_KL^\infty_x}^2
$$
over all positive length closed intervals, including $I$.

The smooth slope map has a unique continuous extension in the
$H^a$ trace topology with $q=dF$, $q(0)=v$, $Q(P(q))\ge3Q_p/4$,
$$
 \begin{aligned}
 q&\in C(I,H^a)\cap C^1(I,H^{a-1}),\\
 \|q\|_{X_\sigma(I)}+\|\partial_{t,x}q\|_{X_{\sigma-1}(I)}
     &\lesssim_\sigma\|v\|_{H^\sigma},\\
 \mathcal I(q,K)&\lesssim h^{\rho_r} e_{\rm in}^2+
                 \Delta^{-3} h^{3\rho_r} e_{\rm in}^6,\qquad h=|K|,\\
 \mathcal M_{\rho_\sigma}(q)&\lesssim_\sigma\|v\|_{H^\sigma}.
 \end{aligned}                                                     \tag{1}
$$
Continuity includes all these norms. The first estimate for paths
at $r$ and the two-term mass bound are uniform in $\Delta>0$.
The last estimate allows a fixed gap. A single $c$ depending on the
plane bounds and fixed cutoffs suffices at every order. The height
is recovered modulo a constant, or in $X_{a+1}$ on including its
initial ball in $L^2$. All bounds apply uniformly to smooth
approximants with the stated trace bound.

Use a real even smooth compactly supported multiplier
$\eta(-\mathrm i\partial_x/\mu_m)$ with $0\le\eta\le1$, equal to
one near zero, on both initial fields. This preserves the gradient,
all Sobolev thresholds, and convergence in $H^a$ for $v$. The cutoff
$\chi$ in (1.2) need not be contractive. The gradient of $F_0$ is
continuous and bounded by Sobolev embedding, so a representative
of $F_0$ is $C^1$ with at most linear growth. This also follows
by locally integrating its mollified gradient and fixing one value.
The multiplier therefore acts on $F_0$ and preserves constants.
Proposition 32 yields smooth **exact** graphs on both halves from
zero. Only the data are regularized in this argument.

## 2. Output tails and the time equation

Take any smooth admissible sequence Cauchy in $H^a$ at the trace.
At either $\sigma$, the initial arrays
$d_l^*=\mu_l^\sigma\|P_l v\|_2$ have uniformly vanishing $\ell^2$
tails by finite overlap and the Cauchy property. For
$D_j=\mu_j^\sigma\sup_I\|P_jq\|_2$ and an integer $k>\sigma$,
(14.18)–(14.21) give
$$
 \|D\|_{\ell^2}\lesssim_{\sigma,k}\|v\|_{H^\sigma},\qquad
 \sum_{j\ge J}D_j^2\lesssim_{\sigma,k}
  \sum_{l\ge J}(d_l^*)^2+
  \sum_{l<J}2^{-2(k-\sigma)(J-l)}(d_l^*)^2.                     \tag{2}
$$
Split at $J/2$ for uniform decay. The high inputs returning
to the ball already have the factor $\mu_j/\mu_l$ in (14.20).
By (14.1) the finitely many lower outputs of a difference are
bounded in $X_\sigma$ by $C_{\sigma,J}\|[v]\|_2$, with brackets
denoting differences. Hence the slopes are Cauchy in $X_\sigma$ and
$C(I,H^\sigma)$. Sobolev embedding gives uniform convergence and
the margin passes. Spatial derivatives cost at most $C D_j$ after
weighting by $\mu_j^{\sigma-1}$.

The time equation (2.7) is $\partial_t q=A^i(q)\partial_iq$.
Write $s_l=\mathsf S_l q$, $s_{-1}=0$, $q_l=P_lq$,
$A_l^i=A^i(s_l)$ and telescope the right side. Its $l$th
increment is
$$
 G_l=A_l^i\partial_i q_l+
 \int_0^1 dA^i(s_{l-1}+\theta q_l)[q_l]\,d\theta\,
                                      \partial_i s_{l-1}.        \tag{3}
$$
These are spatial Fourier multipliers followed by ordinary
products. No time cutoff or change of evolution occurs. In
particular $A_l^i\partial_i s_l$ need not equal $\partial_t s_l$.
All intermediate arguments lie in the coefficient ball by (13.2)
and uniform $L^\infty$ bounds of the low passes. Each spatial
derivative of order $m$ on a low slope costs
$C_m\mu_l^m e_{\rm in}$ in $L^\infty$. Put the explicit $q_l$
factor or its derivatives in $L^2$ and the other factors in
$L^\infty$. For $m=0,k$ this gives
$$
 \|\partial_x^mG_l(t)\|_2\lesssim_k
               \mu_l^{m+1}\|q_l(t)\|_2 .
$$
Thus for every spatial output $j$, including zero,
$$
 \mu_j^{\sigma-1}\sup_I\|P_j\partial_t q\|_2
 \lesssim_k
 \sum_{l\ge j}2^{-(\sigma-1)(l-j)}D_l+
 \sum_{l<j}2^{-(k+1-\sigma)(j-l)}D_l .                            \tag{4}
$$
Use $m=0$ for the first sum and invert $k$ derivatives on the
annular output for the second. In particular no high frequency
support property of the nonlinear increments is required.

Equivalently the entire commutator $[P_j,A^i(q)]\partial_iq$
is the sum over $l$ of
$$
 [P_j,A_l^i]\partial_i q_l+
 P_j\big((A_l^i-A_{l-1}^i)\partial_i s_{l-1}\big)
 +(A_l^i-A^i(q))\partial_i P_j q_l .
$$
The first bracket integrates
$(A_l^i(x-y)-A_l^i(x))\partial_iq_l(x-y)$ against the kernel
of $P_j$. For $l\gg j$, even into the ball, its absolute
$L^2$ cost is $C\mu_l\|q_l\|_2$. For $j\gg l$ its second
term vanishes and the $k$ differentiated product estimate
applies. Terms containing $P_j q_l$ have only bounded overlap
in $j-l$. These give precisely the summable costs in (4).
This use of the commutator recovers the time row after evolution.
It gives no top order commuted energy estimate on a rough graph.

Both kernels in (4) are in $\ell^1$. Restricting outputs to
$j\ge J$, the $\ell^2$ norm costs at most
$$
 C_{\sigma,k}\big(\|D_{\ge J/2}\|_{\ell^2}
       +2^{-(k+1-\sigma)J/2}\|D\|_{\ell^2}\big).
$$
For finite outputs use
$$
 \|[\partial_tq]\|_{C L^2}
 \lesssim\|\partial_x[q]\|_{C L^2}+
        \|[q]\|_{C L^\infty}\|\partial_x q^0\|_{C L^2}
$$
by subtracting the two solved equations. This tends to zero
by (2) at $r$. We obtain convergence in $X_{\sigma-1}$ for
every derivative and thus in $C(I,H^{\sigma-1})$. Integrating
the time row identifies the limit derivative through the faces
and across zero. One may take $k=2$ for the lower order and
for all $\sigma\le2$ take $k=3$ to keep constants uniform.

## 3. Normalized observations

Work first on either unit half from zero and take an arbitrary
$K$ inside it, $h=|K|>0$. Write $X_j(K)$ as in (12.1). For
$\sigma=r$, Proposition 32 gives (12.2) on every such $K$.
The restricted sum (12.15) retains $h^{\rho_r}$, so the
argument of (14.22), with $X=\mathcal I(q,K)\le1$, gives
$$
 h^{-\rho_r}\sum_{j\ge J}X_j(K)
 \lesssim(1+\Delta^{-1})
 \sum_{l\ge0}2^{-(J-l)_+/4}\mu_l^{2r}\|P_lv\|_2^2 .             \tag{5}
$$
Indeed the restricted $\ell^6$ norm is bounded by the restricted
$\ell^2$ norm and summing (1.7) over $j\ge J$ gives this kernel.
Restricting the whole-half bound alone would leave $h^{-\rho_r}$
on the right. The two-term bound in (1) also explains why the
uniform quadratic consequence of (12.2) there uses
$e_{\rm in}\le c\Delta^{3/4}$.

Here is a separate calculation covering both orders and giving
the sharper power for higher data. For $5/3<\sigma<2$ put
$$
 \begin{aligned}
 B_l^{(\sigma)}&=\mu_l^{\sigma-1} b_l(I),\\
 D_j^{(\sigma)}&=\mu_j^{\sigma-1}\mathfrak D_j(I)
 =\sum_{l\le j}2^{-(2-\sigma)(j-l)}B_l^{(\sigma)}
   +\sum_{l>j}2^{-(\sigma-1)(l-j)}B_l^{(\sigma)} .
 \end{aligned}                                                     \tag{6}
$$
Here (4.11) and (6.1) define $b_l,\mathfrak D_j$ by suprema
and a positive sum, extended to the union of the halves.
By (2)–(4), $B^{(\sigma)}$ has $\ell^2$ norm $O(\|v\|_{H^\sigma})$
and uniformly vanishing tails. The same holds for $D^{(\sigma)}$
at cost $O((2-\sigma)^{-1})$ by convolution, splitting inputs
again at $J/2$.

For $j\ge1$ use (12.12) **at the admissible lower order $r$**.
Its factor $\mu_j^{-\rho_r}c_j(K)^2$ equals
$\mu_j\mathfrak D_j(K)^2\le\mu_j^{-\rho_\sigma}(D_j^{(\sigma)})^2$.
The optimized count (12.6) gives $N_j\lesssim1+(\mu_jh)^{1/3}$
on the actual interval $K$. This counts pieces for each output
separately. Both signs were included before observation, and
the squared $L^2$ time norms of the original fields add over
the pieces. With $y=\mu_jh$,
$$
 h^{-\rho_\sigma}X_j(K)
 \lesssim y^{-\rho_\sigma}(1+y^{1/3})\log(1+y)(D_j^{(\sigma)})^2
 \lesssim (1+(\sigma-5/3)^{-1})(D_j^{(\sigma)})^2 .              \tag{7}
$$
For $y\le1$ use $y^{1-\rho_\sigma}\le1$, and for $y>1$
the excess power is $y^{-2(\sigma-5/3)}$. At the ball
$X_0\lesssim h b_0(I)^2$ suffices. Thus (7) gives uniform
normalized tails at fixed $\sigma$ with the square of the
constant in (1) at most $C(2-\sigma)^{-2}(1+(\sigma-5/3)^{-1})$.
For $\sigma\ge2$, avoid the zero gap in (6). Bernstein gives
$$
 h^{-1}\sum_{j\ge J}X_j(K)
 \lesssim\sum_{j\ge J}\mu_j^4\sup_I\|P_jq\|_2^2,                \tag{8}
$$
which has the required bound and tail by (2).

For a difference, the finitely many outputs below $J$ have
normalized sum at most
$C h^{1-\rho_\sigma}\mu_J^4\|[v]\|_2^2$ by Bernstein and
(14.1). For the other outputs apply the individual tails.
If $K$ crosses zero, split there, using additivity of the
squared observation and $h_\pm^\rho\le h^\rho$ on each part.
Thus convergence holds in $\mathcal M_{\rho_\sigma}$. Indeed
each fixed block converges in $C L^\infty$ and the uniform
tail passes by finite sums. For $\sigma<2$ this also proves
$\mathcal I(q,K)=o(h^{\rho_\sigma})$ uniformly on compact
sets of admissible data by taking $J$ first and then $h\to0$.

## 4. Equation, height, comparison

The trace is $v$ by strong convergence. Both spatial curl
and $\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$ pass.
Set $F(t)=F_0+\int_0^t q_{\rm t}(s)\,ds$, so $dF=q$.
Fixing one initial value gives local $C^1$ convergence of
the heights. With $\mathcal P(w)=a_w C_p m^{-1}P(w)$ from
§14, $\mathcal P(q)-\mathcal P(0)$ converges in $C L^2$
along the smooth graphs by boundedness of its differential
on the common ball. Hence $\partial_\alpha\mathcal P^\alpha(q)=0$
in distributions, equivalent to (1.1) for
$\phi=c_0+p\cdot X+F(C_p X)$ since the chart Jacobian is constant.
Equation (2.7) also passes in $C L^2$ by §2 above.

When $P_0 F_0\in L^2$, annular inversion of the spatial
gradient gives $\mu_j\|P_jF\|_2\le2\|P_jq\|_2$ for $j\ge1$.
Use $\|P_0 F(t)\|_2\le\|P_0 F_0\|_2+\sup_I\|P_0 q_{\rm t}\|_2$
at the ball. This gives
$$
 \|F\|_{X_{a+1}(I)}\lesssim_a\|P_0 F_0\|_2+\|v\|_{H^a}
$$
and continuity by the same calculation on differences,
including $C H^{a+1}\cap C^1 H^a$.

Both inequalities (14.1) persist for limits at the same plane.
For the negative norm assume only $[v]\in\dot H^{-1}$ and use a
common smoothing multiplier on the two data sets. It converges
strongly on $[v]$ in that norm. To see convergence through time
write
$$
 \partial_t q=\partial_i(A^i(0)q)
             +(A^i(q)-A^i(0))\partial_i q .                     \tag{9}
$$
The first term converges in $C\dot H^{-1}$ by $C L^2$
convergence of $q$. The second converges in
$C(I,L^1\cap L^2)$ by $C(L^2\cap L^\infty)$ convergence
of the coefficient difference and $C L^2$ convergence of
the spatial derivative. This suffices for $C\dot H^{-1}$
since $|\xi|^{-2}$ is integrable on the unit ball in dimension
three and bounded outside. Integrate (9) for each increment
$q(t)-q(0)$, then take differences. This proves
$$
 [q]\in C(I,\dot H^{-1}),\qquad
 \sup_I\|[q]\|_{\dot H^{-1}}\lesssim\|[v]\|_{\dot H^{-1}} .
$$
Strong convergence of differences in this last norm requires
convergence of their traces in that norm.

The argument for (1) applies to any admissible smooth sequence
Cauchy in $H^a$ at the trace. Interleaving sequences and using density
gives independence of approximations. For a convergent sequence
of rough data approximate each term with error below $1/m$
in the trace and the listed path norms, then apply the smooth
Cauchy argument. This proves continuity and uniqueness of the
continuous extension.

## 5. Physical comparison and the frame

The original slices remain fixed. In (2.2),
$0<c_1\le n_p\le1$, $dt=n_p\,d\tau$, $dx=(\det D_p)\,dz$,
and $\partial_\tau=n_p\partial_t+(D_p\beta_p)\cdot\partial_x$
on pullbacks. Thus $[-1,1]$ in physical time is covered and
$$
 d_X f=C_p^T q(C_p X),\qquad
 \partial_Xd_X f=C_p^T(\partial_{t,x}q)(C_pX)C_p .
$$
As at the end of §14, $\xi_z=D_p^T\xi_x$ has uniformly bounded
dyadic overlap including the ball. The spatial translation is
an isometry at each time, so one can insert the neighboring
input blocks before taking suprema or mixed norms. In (1) the
normalized squared time integral picks up $n_p^{\rho_\sigma-1}$
in addition to the bounded spatial and component factors.
This proves the corresponding estimates, tails and continuity
for the perturbation at fixed $p$ in physical variables. For its
height invert $\partial_z f$ on the physical annuli and integrate
$P_0\partial_\tau f$ from the physical ball $P_0 f(0)$.

For two fixed, possibly distinct planes take the physical trace
smallness in the smooth cone premise and decrease the common
constant to allow chart conversion. In the physical trace the
normalized smoothing acts on all four perturbation entries
by the scalar symbol $\eta(D_p^{-T}\xi_z/\mu_m)$, contractive
in physical $H^r$ as well. By (13.2) and chart equivalence the
uniform reserve for the smooth comparison on any new face
persists. Keep the affine heights and choose the initial height
constants to converge. On each fixed finite ball the full
$d_X W$ and $W$ converge in $C_\tau L^2_z$ by local convergence.
Consequently for $W=\phi^1-\phi^0$, $\tau,\tau_0\in[-1,1]$
and $d_*=|\tau-\tau_0|<R$ the smooth premise gives
$$
 \begin{aligned}
 \|d_XW(\tau)\|_{L^2(B_{R-d_*})}
   &\lesssim \|d_XW(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau)-W(\tau_0)\|_{L^2(B_{R-d_*})}
   &\lesssim d_*\|d_XW(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}
$$
The second line follows by integrating the first on the
common smaller ball in either orientation. This uses no
global $L^2$ difference between distinct affine slopes.

For the frame the full connection estimate (2.13) also passes.
A stress multiplier sees only the symmetric deformation,
whereas the needed quantity here has every entry
$\partial_\alpha e_a^\beta+U_q^\beta(\partial_\alpha q_\nu)e_a^\nu$.
The columns converge uniformly by (2.12) and
$\sum_{l>J}\sup_I\|q_l\|_\infty
\lesssim 2^{-(r-3/2)J}\|q\|_{X_r}$, using bounded products
and smooth Gram normalization. At fixed $J$ the connection
$K_J$ in (2.13) converges in $C L^\infty$ by finite cutoffs
of $q,\partial q$, including the actual $\mathsf S_J\partial_t q$.
On smooth approximants the remaining normalized cost satisfies
$$
 h^{-\rho_r}\|\mathbf D e-K_J\|_{L^1_KL^\infty}
 \lesssim \mathcal M_{\rho_r}(q)
       \left(h^{-\rho_r}\sum_{j>J}X_j(K)\right)^{1/2}.
$$
This tends to zero uniformly by (5). The product of connection
coefficients and columns converges in $C L^2$ by (2.6) and
(1), so the limit equals the full distributional covariant
derivative. For pointwise bounds, take a subsequence with
summable successive differences in $\mathcal I(\cdot,I)^{1/2}$
and in $L^1_I L^\infty$ for the full covariant derivatives.
At almost every time this gives convergence of the weighted
block array in $\ell^2 L^\infty$ and of the derivatives in
$L^\infty$, so (2.13) passes there. A bound for the symmetric
part alone would not justify this step.

## 6. Stress tests and boundary

Choose real Schwartz $\psi$ supported in frequency in an annulus with
$((\chi(D_x)-\chi(2D_x))\psi)(0)\ne0$. For $\sigma<2$ as above
take $F_0=0$, $F_1=\epsilon\lambda^{3/2-\sigma}\psi(\lambda x)$,
$\lambda=2^j$, with $\epsilon$ fixed sufficiently small at the
given strict gap. These compatible data satisfy the lower
threshold and Proposition 32 supplies exact timelike graphs.
By (4) and Bernstein
$\|P_j\partial_t q_{\rm t}\|_\infty
\lesssim_\sigma\epsilon\lambda^{5/2-\sigma}$.
The projected initial size at zero persists up to a fixed
fraction on either side for $h=c_\sigma/\lambda$. Hence
$X_j(K)\gtrsim_\sigma\epsilon^2 h^{2\sigma-3}$. The little-oh
statement cannot hold on a whole bounded ball at that order.
For $\sigma\ge2$ one fixed nonzero initial block already
costs order $h$.

At the other end take $F_0=\nu^{3/2}\psi(\nu x)$, $F_1=0$
as $\nu\downarrow0$. The initial slope tends to zero in $H^a$
while $\|P_0F_0\|_2=\|\psi\|_2$ eventually. For $F_0=0$,
$F_1=\nu^2\psi(\nu x)$ the positive trace norm tends to zero
like $\nu^{1/2}$ while its negative norm grows like $\nu^{-1/2}$.
These exact smooth data isolate the two extra trace hypotheses.

The first unsupported comparison step for a competitor is to
control its consistency error on a short interval. In the
small fixed-plane model, after recovering the time row, with
$E=\sup_t\|w(t)\|_{H^{1+\gamma}}$ and $w_j=\mathsf S_jw$,
the next test is
$$
 \|\partial_t w_j-A^i(w_j)\partial_i w_j\|_{C L^2}
 \ \stackrel{?}{\lesssim}\
 (|p|+E)E^2\mu_j^{-(2\gamma-1/2)},\qquad \gamma=2/3 .
$$
Estimate (4) gives no such cancellation. Neither the short
comparison nor local uniqueness for arbitrary distributional
competitors follows from density. This note is an independent
calculation with self-tests, pending fresh review of the integrated text.

## Frozen inputs

SHA-256 prefixes refer to [edition 12](../review/2026-12-27-publication-12-final/main.tex), 27 December 2026.

| Section file | Prefix | Labels used |
|---|---|---|
| [theorem](../review/2026-12-27-publication-12-final/sections/theorem.tex) | 7BA10FD03844 | eq:graph, eq:blocks, eq:paths |
| [introduction](../review/2026-12-27-publication-12-final/sections/introduction.tex) | 5707F50777AA | eq:envelope-outline |
| [geometry](../review/2026-12-27-publication-12-final/sections/geometry.tex) | 13622645D624 | eq:chart, eq:coefficients, eq:connection, eq:solved, prop:frame, eq:frame, eq:frame-control |
| [sources](../review/2026-12-27-publication-12-final/sections/sources.tex) | F56409F9D2C0 | eq:displacement-sizes |
| [propagation](../review/2026-12-27-publication-12-final/sections/propagation.tex) | 45392886B548 | eq:propagation-norms |
| [counting](../review/2026-12-27-publication-12-final/sections/counting.tex) | 740662B9B540 | eq:count-mass, eq:count-result, eq:count-opt, eq:count-block, eq:count-tail |
| [smooth](../review/2026-12-27-publication-12-final/sections/smooth.tex) | 98B7E6FD008C | prop:smooth, eq:smooth-data, eq:smooth-bounds |
| [comparison](../review/2026-12-27-publication-12-final/sections/comparison.tex) | 19407752ACB0 | eq:comparison, flux before eq:increment-source, prop:real-orders, eq:real-block through eq:mass-tail, final chart paragraph |
