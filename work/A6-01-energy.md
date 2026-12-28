# A6-01 · Energy of the spatially regularized system

21 December 2026 · [Card](A6.md) · [Construction](A6-01-limit.md) · [Result](A6-01.md)

## Plane and coefficient ball

Take $m_{\rm flat}=\operatorname{diag}(-1,1,1,1)$, denoted by $m$
in metric identities. In energy subscripts $m$ is a derivative order.
Fix $|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$.
Use the slice-preserving chart of [A5-01 (C1)–(C3)](A5-01-coordinates.md),
$$
 y=(\tau,z)=C(t,x)=(n_pt,D_p(x+\beta_p t)),\qquad
 \ell=C^{-T}p,\qquad C^T m C=m+p\otimes p .
$$
For a prospective slope $v$ set
$$
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\qquad
 Q(p+C^T v)=1+m^{-1}(p+C^T v,p+C^T v).
$$
The bounds on $C,C^{-1},\ell$ permit a fixed $0<d_*<1$ such that
on $|v|\le d_*$,
$$
 2|\ell|d_*+d_*^2\le1/4,\qquad Q(p+C^T v)\ge Q_p/2 .
$$
Thus $\|\mathbf g_v^{-1}-m^{-1}\|_{\rm op}\le1/3$ by the inverse
series. All coefficient derivatives at each fixed order are uniformly
bounded on a neighborhood of this ball. Constants below allow
$A_1,q_1$ and the fixed cutoff profile.

If $v=d_y F$, the equation $\mathbf g_v^{\alpha\beta}
\partial_{\alpha\beta}F=0$ and the mixed derivative identities solve
for $\partial_\tau v=H^i(v)\partial_i v$, where spatial indices run
from 1 to 3 and repeated spatial indices are summed. In terms of
the **spacetime** inverse,
$$
 \begin{aligned}
 H^i(v)&=\begin{pmatrix}
 -2\mathbf g_v^{0i}/\mathbf g_v^{00}&-\mathbf g_v^{il}/\mathbf g_v^{00}\\
 \delta_k^i&0
 \end{pmatrix},\qquad
 \mathsf S(v)=\operatorname{diag}(-\mathbf g_v^{00},(\mathbf g_v^{kl})),\\
 \mathsf S(v) H^i(v)&=\begin{pmatrix}2\mathbf g_v^{0i}&\mathbf g_v^{il}\\
                   \mathbf g_v^{ki}&0\end{pmatrix},\qquad
 \tfrac12 I_4\le\mathsf S(v)\le 2I_4 .
 \end{aligned} \tag{E1}
$$
This verifies symmetry for each $i$, including the shift term.

The distinction between charts can be seen in the stress
$S[w]=w\otimes w-\tfrac12\mathbf g\,\mathbf g^{-1}(w,w)$.
Pointwise for either chart, with $s$ its time coordinate,
$T=-n\mathbf g^{-1}ds$ and $\partial_s=nT+\beta_{\rm sh}$,
$$
 w^T\mathsf S w=\frac{2}{n}S[w]\big(T,\partial_s\big)
  = w(T)^2+|w_{\rm sp}|_g^2+2n^{-1}w(T)w(\beta_{\rm sh}) .
$$
Indeed the mixed inverse entries cancel on substituting $T$ into
the middle expression. At $p=(4/3,4/3,0,0)$ one has $Q_p=1$,
$n_p=3/5$, $\beta_p^1=16/25$. In the original coordinates the spatial
inverse block at the plane is $I-p_{\rm sp}p_{\rm sp}^T/Q_p$,
with eigenvalue $(1-p_0^2)/Q_p=-7/9$ along $p_{\rm sp}$.
The candidate $\mathsf S_x$ already fails positivity, whereas
$\mathsf S_y(0)=I_4$. We use the positive matrix in $y$ with
Lebesgue measure $dz$.

## Derivative products

Write $\partial_z^l h$ for the full array of spatial derivatives of
order $l$. We verify [S1-01 (8)](S1-01.md) for $p_0=\infty$ or $6$,
$p_l=2$ or $6$ (here $p_i$ denote exponents). For $l\ge1$,
$0\le j\le l$, define $1/p_j=(1-j/l)/p_0+(j/l)/p_l$. Then
$$
 X_j:=\|\partial_z^j h\|_{p_j}
 \lesssim_l X_0^{1-j/l}X_l^{j/l}. \tag{E2}
$$
For smooth compactly supported arrays, integrate one derivative
off the first copy of $\partial_z^j h$ in the pairing with
$|\partial_z^j h|^{p_j-2}\partial_z^j h$ at $0<j<l$.
The absolute value is bounded by
$$
 C_l\int|\partial_z^{j-1}h|\,|\partial_z^{j+1}h|\,
                   |\partial_z^j h|^{p_j-2}\,dz
 \le C_l X_{j-1}X_{j+1} X_j^{p_j-2},
$$
using $2/p_j=1/p_{j-1}+1/p_{j+1}$. Thus $X_j^2\le
C_l X_{j-1}X_{j+1}$. For positive norms
$\log X_j-\tfrac12 j(l-j)\log C_l$ is discretely convex.
Compare with the chord between the endpoints. A zero derivative
norm for compactly supported $h$ forces $h=0$.
Approximation by compactly supported smooth functions in sufficiently
high Sobolev order, including uniform convergence of all indicated
derivatives, proves (E2) for $H^\infty=\bigcap_{b\ge0} H^b$.
We apply this also to smooth functions of $v$ after subtracting
the constant value at zero.

For any fixed smooth coefficient $A$ on the ball and $l\ge1$,
$$
 \|\partial_z^l A(v)\|_2\lesssim_l\|\partial_z^l v\|_2 . \tag{E3}
$$
In the chain rule, a product of $d$ positive orders $a_i$ with
$\sum_i a_i=l$ has $L^2$ cost at most
$C_l\|v\|_\infty^{d-1}\|\partial_z^l v\|_2$ by (E2) with
exponents $2l/a_i$ and Hölder. This includes the linear term.
The same interpolation on two different inputs and the weighted
arithmetic-geometric mean inequality give
$$
 \|fg\|_{H^l}\lesssim_l \|f\|_\infty\|g\|_{H^l}
                       +\|g\|_\infty\|f\|_{H^l}. \tag{E4}
$$
For example, at total order $l$ in a Leibniz term with $j$
derivatives on $f$, the first product on the right has weight
$1-j/l$ and the second $j/l$. At order zero use Hölder directly.

## Cutoff, commutators and energy

Fix a real even $\rho\in C^\infty_c(\mathbb R^3)$ equal to one
on the unit ball and zero outside radius two. Let $R\ge1$ be real,
$J_R=\rho(-i\partial_z/R)$ and $K_R(z)=R^3 K(Rz)$ its kernel.
It is self-adjoint, commutes with derivatives and
$\|J_R\|_{L^a\to L^a}\le K_0:=\|K\|_1$ for $1\le a\le\infty$.
It need not be idempotent. Consider
$$
 \partial_\tau v=J_R\big(H^i(v)\partial_i J_R v\big),\qquad v=q_R,
 \qquad |v|\le d_* . \tag{E5}
$$
These auxiliary equations use only the algebraic coefficients of (E1).
We make no gradient or minimality assumption on $q_R$.
For $U=\|\partial_z v\|_\infty$ and with $H^i,\mathsf S$ evaluated
at $v$,
$$
 \|\partial_\tau v\|_\infty\le D U,\qquad
 \|\partial_\tau\mathsf S\|_\infty+\|\partial_i(\mathsf S H^i)\|_\infty
       \lesssim U , \tag{E6}
$$
where $D=K_0^2\sum_i\sup_{|v|\le d_*}\|H^i(v)\|_{\rm op}$ suffices.
The constant part of $H^i$ is allowed.

For $w=\partial_z^\alpha v$, $l=|\alpha|$, define
$$
 B_\alpha=\sum_{0<\gamma\le\alpha}\binom{\alpha}{\gamma}
       (\partial_z^\gamma H^i)\partial_i J_R\partial_z^{\alpha-\gamma}v .
$$
Differentiating the equation and moving the outer $J_R$ onto
$\mathsf S w$ gives the exact identity in real $L^2(dz)$,
$$
 \begin{aligned}
 \frac{d}{d\tau}\langle w,\mathsf S w\rangle
  ={}&\langle w,(\partial_\tau\mathsf S)w\rangle
       -\langle J_R w,\partial_i(\mathsf S H^i)J_Rw\rangle\\
   &+2\langle [J_R,\mathsf S]w,H^i\partial_i J_R w\rangle
       +2\langle J_R(\mathsf S w),B_\alpha\rangle .
 \end{aligned} \tag{E7}
$$
Here $[J_R,\mathsf S]=J_R\mathsf S-\mathsf S J_R$.
The second term follows by symmetry and integration by parts.
Spatial cutoff errors tend to zero since $J_R w\in L^2$ and the
coefficients are bounded.

The commutator kernel is
$K_R(h)(\mathsf S(z-h)-\mathsf S(z))$. Hence
$$
 \|[J_R,\mathsf S]w\|_2\le
 R^{-1}\||h|K(h)\|_1\|\partial_z\mathsf S\|_\infty\|w\|_2,\qquad
 \|\partial_i J_R w\|_2\lesssim R\|w\|_2 . \tag{E8}
$$
The derivative estimate is Plancherel on the input cutoff.
Equivalently, using $P_0=J_1$ and $P_j=J_{2^j}-J_{2^{j-1}}$ for
$j\ge1$ on $w$, the product of the two bounds costs at most
$$
 C U\|w\|_2\sum_{2^j\le 4R,\ j\ge0}(2^j/R)\|P_jw\|_2
 \lesssim U\|w\|_2^2 .
$$
The scaled weights have bounded square sum from the unit ball to
the transition band. Larger differentiated inputs vanish.
No product output restriction occurs, even for cancellation to zero.
The square sum here precedes any time supremum.

For $l\ge2$ take $k=|\gamma|$. Apply (E2) to
$\partial_z H^i(v)$ and $\partial_z J_Rv$ with endpoints
$\infty,2$ and order $l-1$. Their high fractions are
$(k-1)/(l-1)$ and $(l-k)/(l-1)$, so the reciprocals of the Lebesgue
exponents sum to $1/2$. Each low norm costs $C U$ and each high norm
at most $C_l\|\partial_z^l v\|_2$ by (E3). Thus
$$
 \|B_\alpha\|_2\lesssim_l U\|\partial_z^l v\|_2 .
$$
For $l=1$ put the coefficient derivative in $L^\infty$, and
$B_0=0$. Summing (E7) proves, for every integer $m\ge0$,
$$
 \boxed{\begin{aligned}
 E_{m,R}&=\sum_{|\alpha|\le m}\langle\partial_z^\alpha v,
             \mathsf S(v)\partial_z^\alpha v\rangle,\qquad
 a_m\|v\|_{H^m}^2\le E_{m,R}\le b_m\|v\|_{H^m}^2,\\
 |E_{m,R}'|&\le C_m U E_{m,R}.
 \end{aligned}} \tag{E9}
$$
Here $a_m>0$ and $b_m,C_m<\infty$ are uniform in the plane,
radius and solution. This proves [the requested (A6)](A6.md).
The argument at fixed $R$ needs only band support and $C^1$ time
regularity in $H^3$, as furnished in [the construction](A6-01-limit.md).
The [tilted data test](A6-01-tests.md) checks the possible size of
$\partial_\tau\mathsf S$ at zero perturbation slope.
