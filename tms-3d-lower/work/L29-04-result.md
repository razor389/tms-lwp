# L29-04 · Comparing smooth graphs on one plane

25 December 2026 · [Card](L29.md) · [TeX](../tex/comparison.tex)
· [Offline copy](../review/2026-12-25-comparison.html)
· [Increments](L29-01-increments.md) · [Real orders](L29-02-orders.md)
· [Fresh review](L29-03-audit.md) · [Next](L30.md)

## Verdict

Accept (L29.1), (L29.2) with a pair-dependent constant,
and (L29.3) for **every real slope order $a>-1$**.
The negative comparison in Lemma 2 removes the logarithmic
loss of the elementary summation at zero. Only the initial
difference needs a homogeneous negative norm in that lemma.
In physical variables all single-graph Sobolev bounds concern
$d_X f$ for $\phi=c_0+p\cdot X+f$. The affine slope $p$
cannot be included in the $L^2$ ball block.

Use the original slices $y=C_p X=(t,x)$ of L29 §1, $dx,dt$,
positive norms, $|p|\le A_1$, $Q_p\ge q_1>0$,
$I=[-1,1]$, $2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$.
For each compatible smooth trace $q_*=(F_1,\partial_xF_0)$
in $H^\infty$, take
$$
 \begin{aligned}
 e(w)&=\|w\|_{H^{1+\gamma}},\qquad
 Z(w)=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jw\|_2)_j\|_{\ell^6},\\
 e(q_*)&\le c\sqrt\Delta\quad(\Delta>0),\qquad
 e(q_*)+Z(q_*)\le c\quad(\Delta=0).
 \end{aligned}
$$
One sufficiently small $c$ serves all orders. For the
solutions of L27 on the same plane and with $[q]=q^1-q^0$,
$$
 \sup_I\|[q]\|_2\lesssim\|[q_*]\|_2,\qquad
 \sup_I\|[q]\|_{\dot H^{-1}}\lesssim\|[q_*]\|_{\dot H^{-1}}
       \quad([q_*]\in\dot H^{-1}).                                \tag{1}
$$
The constants are independent of higher norms, height constants,
$\gamma$, frequency cutoffs and time direction.

## Two comparisons

On the exact solution $q=q_\theta$ from the interpolated
trace take $h=dv=q_{\theta+\delta}-q_\theta$.
For $A_q=a_q H_q$ use the coordinate flux of L29 §1.
The sign of the vertical source and the estimates are
$$
 \begin{aligned}
 L_q v&=\partial_\alpha(A_q^{\alpha\beta}h_\beta)=-D,\qquad
 D=\partial_\alpha(\mathcal P(q+h)-\mathcal P(q)-A_q h)^\alpha,\\
 \|D\|_{L^1_I L^2_x}+\|D\|_{L^1_I L^{6/5}_x}
   &\lesssim_{\rm pair}\delta^2,\qquad
 \sup_I\|h\|_2\le C\delta\|[q_*]\|_2+C_{\rm pair}\delta^2 .
 \end{aligned}                                                     \tag{2}
$$
The pair bound follows from the solved difference system
in $H^2$, including the time row. The manuscript uses $H^5$
for coefficients. L29-01 §2 gives the sharper preliminary
argument with $H^3$. The chart volume factor $a_0/a_q$
has already entered L28's conversion to $L_q$. One constant
gives $v\in L^6$ on all slices. Convexity at the initial face
and L27 give $\mathcal I\le1$ on each closed half along
the entire path. Sum (2) with $\delta=1/N$ before letting
$N$ tend to infinity. The only high norm cost is then
$C_{\rm pair}/N$.

For the second estimate in (1), put
$\pi_q(v)=-A_q^{0\beta}h_\beta$. Multiplication by $A_q$
and $1/A_q^{00}$ is bounded in $\dot H^{-1}$ by the spatial
$L^3$ derivative and duality. Hence
$\|h\|_{\dot H^{-1}}\simeq\|v\|_2+\|\pi_q(v)\|_{\dot H^{-1}}$.
The chosen primitive is in $L^2$ initially and by time
integration. At any terminal $s_0\in I$ use L25's
propagation on the original half. The ratio
$(1+j)/(1+l)\le1+|j-l|$ preserves the exponential
convolution on $\ell^3$ for $Z^2$. Thus the trace is small
with room for a restart even at equality.

Restart at $s_0$ with a second finite increment divided by
its size $\eta$, prescribing height $f_*$ and linear momentum
$g_*$ for this quotient $w$. In the oriented identity
$$
 \left[\int(v\pi_q(w)-w\pi_q(v))\,dx\right]_{0}^{s_0}
             =\int_0^{s_0}\!\!\int(w L_qv-v L_q w)\,dx\,dt
$$
let $\eta\to0$ for fixed tests and first increment. The first
term costs $C_{\rm pair}\delta^2(\|\partial_x f_*\|_2+\|g_*\|_2)$
and the second vanishes by (2) on a fixed test segment.
Take the test suprema, then sum the slope bounds. L29-02
§2 instead telescopes the two nonlinear momenta. The
review (A5)–(A7) checks a third proof by a terminal linear
solution constructed on the fixed graph.

## Tails and the limits of the estimates

For $d_l=\mu_l^a\|P_lq_*\|_2$ and integer $k>\max(a,0)$,
the solution from $\mathsf S_j q_*$ costs order $k$ at
annular outputs and order zero on the ball. Compare the
discarded input with (1), gaining $\mu_j/\mu_l$ even at
$j=0$. Thus
$$
 \mu_j^{2a}\sup_I\|P_jq\|_2^2\lesssim_k
   \sum_{l\le j}2^{-2(k-a)(j-l)}d_l^2
     +\sum_{l>j}2^{-2(1+a)(l-j)}d_l^2 .                           \tag{3}
$$
Sum separately over $j\ge J$ to obtain a bound by
$C_{a,k}(\sum_{l\ge J}d_l^2+\sum_{l<J}2^{-2(k-a)(J-l)}d_l^2)$.
Spatial inversion off the ball and time integration on it
give the height estimate with additional $\|P_0F_0\|_2$.
L29-02 §3 also gives tight tails for the mass norm when the
smooth traces are Cauchy in the stated data norm at fixed
$\gamma$. At a positive gap this uses the bounded weight
$\sqrt{1+j}\,\mu_j^{-\Delta}$. At equality it uses $Z$.
This makes no claim about the rough equation.

* L29 §5 and L29-01 (15) give a tilted concentration with
  source cost divided by squared initial $L^2$ distance
  at least $cR^{3/2}$. The coherent phases in L29-01 (16)
  have step $R^{-1}$, velocity scale $\eta R^{-\rho}$ and
  tilt step $d_1/R$. Their source costs at least
  $c\eta R^{-\rho}d_1^2$ with $1+\gamma<\rho<2$.
  Thus even a uniform multiple of $\delta^2$ fails.
  One may take $d_1=R^{-b}$, $0<b<(2-\rho)/2$, so both
  endpoints tend to zero. For a proposed squared $H^a$
  step cost at $a<2$ take $\rho>a$ too. These are smooth
  exact graph tests of the source bound.
* Direct interpolation of integer estimates loses on two
  separated inputs. With only the first bound of (1) the
  upper triangular sum at $a=0$ charges one high block
  $l$ times. L29-02 §5 realizes this loss in a model.
  For (3) it recurs at $a=-1$. Failure of this majorant
  leaves propagation at $-1$ open.

## First unresolved comparison

With different physical planes, $W=\phi^1-\phi^0$ and
$d_*=|\tau-\tau_0|<R$, the next manuscript step is
$$
 \|d_X W(\tau)\|_{L^2(B_{R-d_*})}
       \stackrel{?}{\lesssim}\|d_X W(\tau_0)\|_{L^2(B_R)} .        \tag{4}
$$
[L30](L30.md) tests local agreement at physical speed one
and a smooth extension of the height modulo constants.
The unweighted endpoint and arbitrary rough competitors are
separate. The offline review copy has 289 formulas and
36 labels. Native TeX layout remains unchecked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Source](../tex/comparison.tex) | eq:cmp-energy, eq:cmp-dual, eq:cmp-tail, eq:cmp-uniform | 55FF8359763C |
| [Increments](L29-01-increments.md) | (1)–(16) | 52D1F72E867B |
| [Orders](L29-02-orders.md) | §§1–5 | FFE5C92D2806 |
| [Review](L29-03-audit.md) | (A1)–(A10) | 290589039669 |
| [Counting](../tex/counting.tex) | eq:cnt-block, eq:cnt-prop | 4B6C648D4DDB |
| [Construction](../tex/construction.tex) | eq:sm-common | CF0679C22C1B |
| [Vertical equation](../tex/jacobi.tex) | eq:jac-increment | 6EC8BB96984C |
