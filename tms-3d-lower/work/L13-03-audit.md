# L13-03 · Independent review of the graph frame

24 December 2026 · [Card](L13.md) · [Manuscript](../tex/frame.tex)

I first derived the cutoff, projection and tail bounds from the card
and conventions, then checked the manuscript and both calculations.
I found no unsupported implication in the frame lemma.

| Assertion | Review under the stated smooth graph hypotheses |
|---|---|
| (L13.1) | Supported, including the ball. The solved equation for the truncated slope would fail at the first time derivative. |
| (L13.2) | Supported for every coordinate and column. The positive term uses the preceding normal factor squared. |
| (L13.3) | Supported in positive component norms, with smooth convergence on each fixed graph through both faces. |
| (L13.4) | Supported even for the absolute sum of changes. A bound by the squared tail alone fails on exact graphs. |

Take every $|p|\le A_1$, $Q_p\ge q_1>0$, every closed normalized
$J$ with $0<|J|\le1$, and a smooth exact graph with
$q=dF\in C(J,H^\infty)$, $E_t=\|q(t)\|_{H^{1+\gamma}}$,
$E=\sup_J E_t\le\varepsilon$,
$2/3\le\gamma\le3/4$. The threshold and constants in the four
estimates use only $A_1,q_1$ and the fixed cutoff. They apply at
each time, including either face in the increasing $t$ coordinate.
The example families may use shrinking intervals. The physical
theorem is background to this module.

## Plane, signs and time row

Completing the physical plane square gives the mixed column
$D_p^2\beta_p=p_0p_{\rm sp}$ and remaining time coefficient
$-Q_p/(1+|p_{\rm sp}|^2)$. In particular $\det C_p=\sqrt{Q_p}$
and $\ell_0=p_0/(\det D_p\sqrt{Q_p})$. Set
$h=C_p^{-T}mC_p^{-1}=m-\ell\otimes\ell$, $r_v=\ell+v$.
The rank-one inverse gives
$$
 \mathbf g_v=h+r_v\otimes r_v,\qquad
 U_v=a_v^2h^{-1}r_v,\qquad
 H_v=h^{-1}-a_v^2(h^{-1}r_v)\otimes(h^{-1}r_v).
$$
The upward unit normal pairs with the vertical vector to give
$+a_v$, yielding $\Theta^v=a_v\partial v$ for closed $v$.
The shift has components $n^2 H_q^{0i}$, since
$T=-nH_q\,dt$ and $\partial_t=nT+\beta_{\rm sh}$.
The spacetime density in $dt\,dx$ is
$\sqrt{Q(P)/Q_p}=n\sqrt{\det g}$. These agree with §1.
All slice estimates below use $dx$.

Differentiating the transformed divergence flux
$a_qh^{-1}r_q$ in $q$ gives $a_qH_q$. Thus
$\partial_t q_{{\rm sp},i}=\partial_i q_{\rm t}$ and
$$
 \partial_t q_{\rm t}
 =-(2H_q^{0i}\partial_i q_{\rm t}
       +H_q^{ij}\partial_i q_{{\rm sp},j})/H_q^{00}.
$$
Write the system as $\partial_tq=A^i(q)\partial_iq$.
For the kernel $L_l$ of $\mathsf S_l$ the exponent in
$\|\partial^a_xL_l\|_p$ is $a+3(1-1/p)$ on $\mu_l$.
On an enlarged reproducing cutoff the pairs $(a,p)=(0,2)$
and $(1,6/5)$ both cost $\mu_j^{3/2}$. By finite overlap
and Cauchy–Schwarz,
$$
 \sum_j(d_j+\|\partial_x q_j\|_3)
 \lesssim
 \|(\mu_j^{1/2-\gamma})\|_{\ell^2}
 \|(\mu_j^{1+\gamma}\|q_j\|_2)\|_{\ell^2}\lesssim E .
$$
This puts every slope in a common coefficient ball. Split the
input into $s_l$ and $z=q-s_l$. The first costs
$C\sum_{j\le l}\mu_jd_j$. The second costs
$$
 \|\mathsf S_l(A^i(q)\partial_i z)\|_\infty
 \lesssim
 (\|\partial_xL_l\|_1+\|L_l\|_{3/2}\|\partial_xq\|_3)\|z\|_\infty
 \lesssim\mu_l(1+E)\sum_{j>l} d_j .                         \tag{R1}
$$
Integration by parts places the derivative on the kernel or
the coefficient. This covers both Fourier signs and arbitrarily
low output. The sharper residual (T5) also checks out. In the
commutator, integrating $\min(1,\mu_k|y|)$ against $|L_l(y)|$
costs $C\min(1,\mu_k/\mu_l)$, with an extra $\mu_l$ against
$|\partial_xL_l|$. When both inputs exceed $l$, the differentiated
coefficient costs at most $C\mu_l^{3/2-\gamma}E_t$ after applying
the $L^2$ kernel. Multiplication by $\sum_{j>l}d_j\le\Lambda_l/\mu_l$
gives $CE_t\mu_l^{1/2-\gamma}\Lambda_l$ as claimed.

## Projection and absolute variation

Fix $\partial=\partial_\alpha$, $v=s_j$, $w=s_{j-1}$, $z=v-w$,
$R=I_4-U_v\otimes z$. Direct differentiation of the inverse gives
$$
 \partial U_v=a_v^2h^{-1}\partial v-2(\partial v)(U_v)U_v
             =a_v^2H_v\partial v-(\partial v)(U_v)U_v .
$$
Also $\mathbf g_v R U_w=r_v-a_w^2 z$.
After canceling $-U_v\otimes\partial z$, the difference of the
two connection rows acting on the previous seed is
$$
 (U_v-RU_w)\otimes\partial w
   -(\partial U_v+(\partial v)(U_v)U_v)\otimes z
 =a_w^2 H_vz\otimes\partial w-a_v^2 H_v\partial v\otimes z . \tag{R2}
$$
Independently, the preceding normal pairs with the new tangent
map to give $+a_w z$, and the derivative of the new normal pairs
with it to give $-a_v\partial v$. The discarded spacelike
component has signed row $-a_v zY_{j-1}$. This recovers (R2)
and the negative Gram increment in (P9). At $q=0$ the resulting
frame is $I_4$ for every plane. For a small null profile
$v=\lambda(x^1-t)\xi$, $\xi=d(x^1-t)$, $\ell=\kappa\,dt$,
one has $\mathbf g_v m^{-1}\xi=(1+\kappa\lambda)\xi$ and
$a_v^2=(1+\kappa^2)/(1+\kappa\lambda)^2$. These give exactly
the two distinct factors in the null test of L13-01. The profile
has infinite transverse volume and serves only to check signs.

The products of $R$ cost $\exp(C\sum d_j)$.
By (R2), $\|D_{\alpha,j}\|_\infty\lesssim\sum_{k\le j}d_k\Lambda_k
\lesssim E\Lambda_j$ by monotonicity. Thus subtracting the
preceding array without transport costs $C d_j\Lambda_j$.
For $C(G)=(m^{-1}G)^{-1/2}$ the series near $I_4$ commutes with
$m^{-1}G$ and is self-adjoint relative to $m$, so $C^T G C=m$.
Proximity to $I_4$ gives positive time component and determinant
$+\varrho_v^{-1}$ for $Y_j C(G_j)$. The coordinate expression
$$
 D C(G)+Y\,dC_G[D^T\mathbf g_vY+Y^T\mathbf g_vD]
$$
for each normalized derivative is linear in $D=D_{\alpha,j}$,
with coefficient change $O(d_j)$ since $Y_j-Y_{j-1}=O(d_j)$.
Hence, writing $K_j=\mathbf D^{s_j} e^{(j)}$,
$\|K_j-K_{j-1}\|_\infty\lesssim d_j\Lambda_j$. This covers
the full matrix, including its skew part.

Set $c_j=\mu_j^{1/2}d_j$, $B_{>l}=\|1_{j>l}c_j\|_{\ell^2}$.
For every $l\ge-1$ the diagonal sums satisfy
$$
 \sum_{j>l}d_j\Lambda_j
 =\sum_{j>l,k\ge0} 2^{-|j-k|/2}c_jc_k
 \lesssim B_{>l}^2+
 \left(\sum_{k\le l}\mu_k d_k\right)\sum_{j>l}d_j
 \lesssim B B_{>l}.                                         \tag{R3}
$$
Both inequalities follow by Cauchy–Schwarz on each diagonal
and summing the geometric weights. This remains uniform for
arbitrarily many blocks. The case $l=-1$ supplies the full bound.
Small $E$ allows large $B$ even on one face. For example a velocity
$\eta\lambda^{1/2-\gamma}\psi(\lambda x)$ with a fixed nonzero
Schwartz annular profile and zero height has $E_0\simeq\eta$
and $B(0)\simeq\eta\lambda^{1-\gamma}$.

On each fixed graph the solved rows inductively give all time
derivatives continuous into each spatial $H^b$. Time integration
identifies the one-sided derivatives. Bernstein then gives rapid
block decay uniformly on $J$ at every fixed derivative order.
The factorial-weighted product norm in §2 is submultiplicative,
so the products converge in every such norm. In particular the
limit of $K_j$ is $\mathbf D e$ by convergence of the ordinary
derivatives and of $\mathbf\Gamma^{s_j}$. Higher norms enter
only this identification and qualitative convergence. Integrating
(R3) bounds the sum of $L^1_J L^\infty_x$ tails by
$C\|B\|_{L^2(J)}\|B_{>l}\|_{L^2(J)}\to0$. This argument provides
no uniform rate from $E$ alone and takes no separate time supremum
inside that sum.

## Exact tests and first failed strengthenings

The bandlimited examples all fit §3.1 by taking $R$ above the
upper edge of the initial support. At zero the linear matrices
exchange the time and respective spatial entries and vanish on
the others. For degree $n$ in the data, the derivative multiplier
cost $Rn$ times the integral of $e^{Rn|t|}$ from zero in either
direction is bounded in absolute value by $e^{Rn|t|}$. For arity
$m'$ the ratio to the claimed majorant is thus bounded by
$C^{m'}(2C_1\eta)^{m'-1}$ since
$\sum_{i=1}^{n-1}i^{-2}(n-i)^{-2}\le8n^{-2}\sum_{i\ge1}i^{-2}$.
The series converges with every fixed polynomial weight on
$R|t|\le(\log 2)/2$, and $\sup_J\|q\|_{H^{1+\gamma}}\lesssim\eta$.
The mixed rows recover the height and smallness keeps $Q\ge Q_p/2$.
This suffices also for the tests in L13-02 without invoking
the later construction. The different scalar majorant in L13-01
obeys its stated equation by implicit differentiation.

* **Truncating before solving fails.** For $F_1=V=a\psi(Mx)
  \cos(\lambda x_1)$, $F_0=V/\lambda$ in (T13), write $\psi_M=\psi(Mx)$.
  Then $|\partial_x V|^2-V\Delta_x V$ equals
  $a^2[\lambda^2 \psi_M^2+(|\partial_x\psi_M|^2-\psi_M\Delta_x\psi_M)\cos^2(\lambda x_1)]$.
  Thus for fixed nonzero pure time tilt and $\lambda\gg M=\mu_l$,
  $s_l=0$ on the face but
  $\partial_t(s_l)_{\rm t}(0,0)=2\ell_0\lambda a^2+
  O(|\ell_0|M^2a^2/\lambda+\lambda a^3)$.
  Here $a=\eta M^{3/2}\lambda^{-1-\gamma}$ gives $E_0\simeq\eta$.
  This verifies §3.2 at $M=1$ and rules out keeping only
  $\Lambda_l^2/M$ in (T5). Formula (R1) uses the exact slope.
* **The squared tail alone fails.** In §3.3 the high temporal
  blocks fix the spatial columns of $Y_0$ and change only the
  temporal Gram entry. Thus the normalized spatial columns agree
  on the whole face. At the origin the first spatial column is $\partial_1$
  and $(\partial_1 q)(\partial_1)=A$, giving the exact difference
  $-A\epsilon(1-\epsilon^2)^{-1}\partial_t$ in the manuscript.
  This is linear in $\epsilon$ against $B_{>0}^2\simeq
  \lambda\epsilon^2$. The mixed term of (R3) has the required size.
* **The time derivative also sees the mixed term.** In (T14)
  put $m_*=\kappa\alpha$. At the origin, by parity, the low
  array vanishes and all high steps have
  $\partial_t v=\partial_t w=m_*dx^1$. Differentiate (R2) in
  the high amplitude at $\delta=0$. All transport factors are
  then identity and the sum of the differentiated high blocks
  is $dt$. The derivative of the limiting array before normalization
  is $-m_* Q_p^{-1}(\partial_t\otimes dx^1+\partial_1\otimes dt)$.
  Its $m$-skew symmetry makes the first variation of the Gram
  derivative zero. The remainder is $O(m_*\delta^2)$ by smoothness
  and boundedly many active high steps. Thus (T14) survives
  normalization at arbitrary separation and realizes the product
  with weight $(\kappa/\lambda)^{1/2}$.

The next independent issue is the estimate for two time derivatives.
With $F_0=0$ in the first test, the face has
$\partial_t q_{\rm t}=0$, $\partial_t\beta_{\rm sh}=(\ell_0+V)\partial_xV$
and $n^2=1-2\ell_0 V-V^2$. Differentiating the solved row gives
$2(\ell_0+V)|\partial_x V|^2+n^2\Delta_x V$. At $M=1$ the ratio
of the projected size to $M\Lambda_l$ grows like
$|\ell_0|\eta\lambda^{1-\gamma}$. The line
$\|\partial_t^2s_l\|_\infty\lesssim\mu_l\Lambda_l$ therefore fails.
The proposed $\mu_l^{3/2} B$ estimate and its use in differentiated
sources require a separate proof. Neither enters this review.

## Checked local versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L13.md) | (L13.1)–(L13.4) | 41471C5BB48B |
| [Conventions](../notes/notation.md) | Chart, signs, blocks | F19C3033D2F3 |
| [Manuscript](../tex/frame.tex) | §§1–3, including both examples | B24472725A08 |
| [Projection](L13-01-projection.md) | (P1)–(P13), stress tests | 8099D865A1E9 |
| [Time row](L13-02-time.md) | (T1)–(T14), second time derivative | EF604CB61F39 |

I also read manuscript draft 947CF7820111. The revised version
specifies spatial Fourier support and the plane family for the
examples. The review uses no paper estimate and makes no change
to the status of the physical theorem or endpoint.
