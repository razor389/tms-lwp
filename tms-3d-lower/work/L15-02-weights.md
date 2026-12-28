# L15.02 · Weighted translations and a sharp test on exact graphs

24 December 2026 · [Card](L15.md) · [Conventions](../notes/notation.md)
· [Frame](../tex/frame.tex) · [Differentiated sources](../tex/source.tex)

## Result and inputs

Both (L15.1) and (L15.2) hold. Write
$$
 \mathfrak m_j=\omega_j\mu_j^\gamma,\qquad
 \sigma_+=1-\gamma-\nu_+,\qquad \sigma_-=\gamma-\nu_-,\qquad
 \kappa=\min(\sigma_+,\sigma_-).
$$
The gain $\theta^{\sigma_-}$ is optimal uniformly over the weights.
At either zero gap uniformity fails for the positive sequence
kernel and also for the integrated source differences. The latter
claim uses admissibility of the horizontal plane and $C_0>0$.
The two tests are given separately below.

Work on the original graph slices. Use $y=C_p X=(t,x)$ of
the frame module, $|p|\le A_1$, $Q_p\ge q_1>0$ and $q=dF$ for
the perturbation in that chart. Assume a smooth exact graph,
$q\in C(J,H^\infty)$, $0<|J|\le1$, $J$ closed,
$2/3\le\gamma\le3/4$, and $\sup_J E_t$ small,
$E_t=\|q(t)\|_{H^{1+\gamma}}$. Thus $Q(p+C_p^Tq)\ge Q_p/2$.
Use $dx,dt$ and positive component norms throughout. The column
$e_0$ can differ from $T$. Write $F_l$ for the common cutoff
of $F_{\rm src}=\mathcal S$ or $\varrho_q\mathcal S$ as in the
source module, where $\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
Use all frame columns, with the trace and curl signs of that
module. All upper bounds are uniform in time, the chosen face,
subinterval, frequency cutoffs and higher norms, using only the
plane bounds, fixed cutoff and indicated parameters.
There is no condition on $\mathcal I(J)$.

| Input or comparison | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L15.md) | (L15.1)–(L15.2) | 6F7706F66371 |
| [Notation](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | Lemma 1, eq:frame-solved, eq:frame-recurrence, eq:frame-normalization, §3.1 | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-slots, eq:src-form, eq:src-lambda, eq:src-bracket, eq:src-pair, eq:src-main | 002E316EA05A |
| [Source for the supplement](../tex/source.tex) | eq:src-frame, eq:src-input, eq:src-residual, eq:src-product, eq:src-step, proof of eq:src-D | 002E316EA05A |
| [Comparison](L0-02-energy.md) | (E1), (E11)–(E13) | 69B891CCC577 |
| [Comparison](L0-04-result.md) | (7)–(9) | D3AA92EC7352 |
| [Comparison](L2-04-result.md) | (5)–(6), summation before (9) | D13B131FD99B |

The argument uses the two TeX modules and spatial Fourier calculus.
The L0 and L2 formulas are comparisons after deriving the estimates.
No propagation or optical estimate enters.

## Increments, projections and mixed norms

Use $\mathsf S_l=\chi(D_x/\mu_l)$, $D_x=-\mathrm i\partial_x$,
$\mu_l=2^l$, $P_l=\mathsf S_l-\mathsf S_{l-1}$, $\mathsf S_{-1}=0$,
$s_l=\mathsf S_l q$, $q_l=P_l q$ for $l\ge0$. Include the ball.
Write $\Delta_l$ for the last difference of a cutoff array and recall
$$
 \alpha_l=\mu_l\|q_l\|_2,\qquad
 \beta_l=\alpha_l+\sum_{\alpha=0}^3\|\partial_\alpha q_l\|_2,\qquad
 \Lambda_l=\sum_i\min(\mu_i,\mu_l)\|q_i\|_\infty,\qquad
 B^2=\sum_i\mu_i\|q_i\|_\infty^2.
$$
All four derivatives are coordinate derivatives, with inward limits
at each face. For $M=\mu_l$ use the bracket
$[V]_{l,r}=\|V\|_r+M^{-1}\sum_{\alpha=0}^3\|\partial_\alpha V\|_r$.
The spatial bracket omits the exterior time derivative.

Mixed Hölder suffices here. For example the full sum of unshifted
sources has cost at most $C\int_I B^2\|\partial_xq\|_2\,dt$
in $L^1_I L^2_x$ by the frame estimate and the solved row.
For translations the derivative must still be assigned to its
input scale. In the spatial Fourier convention with unitary
transform, $d\xi=\rho^2\,d\rho\,d\omega$, any angular sector of
aperture $\zeta\le1$ in $|\xi|\le 2M$ has volume at most
$C\zeta^2M^3$. Cauchy–Schwarz in Fourier inversion costs
$C\zeta M^{3/2}$ from $L^2$ to $L^\infty$ on one sector.
On $O(\zeta^{-2})$ bounded-overlap sectors the angular sum by
Cauchy–Schwarz costs $C\zeta^{-1}$ times the square sum, bounded
by Plancherel. The argument below uses the whole spatial block.
There is no half-wave representation or characteristic flux input.

For each $l$ the solved form and the exact time equation give
two cutoff arrays of the same type,
$$
 w^{[l]}=C^i(s_l,Y_l)\partial_i s_l,\qquad
 V_l=A^i(s_l)\partial_i s_l,\qquad V_\infty=\partial_t q.
 \tag{1}
$$
Here $C^i$ includes $a_{s_l}$, the solved time row and both
normalized columns. The coefficients are smooth on a common
ball. The arrays start at zero at $l=-1$.
The actual time derivative of $s_l$ is $\mathsf S_l\partial_t q$.
Equality of this derivative with $V_l$ can fail at low output on
a time tilt, as in the frame module §3.2.

Use $r_l=\beta_l$ for the full bracket and $r_l=\alpha_l$ for
the spatial one. In either convention each coefficient $C_l$ of
(1) satisfies
$$
 [C_l]_{l,\infty}\lesssim 1,\qquad
 [\Delta_l C]_{l,2}\lesssim r_l/M .
$$
Indeed $Y_l-Y_{l-1}=-(U_{s_l}\otimes q_l)Y_{l-1}$.
Apply eq:src-pair and the mean value formula on the segment
of coefficient arguments. Each scaled derivative of the
arguments costs $O(1)$ in $L^\infty$. For either array $Z_l$
of (1), expand
$$
 \Delta_l Z=C_l^i\partial_i q_l+
                  (\Delta_l C^i)\partial_i s_{l-1}.
$$
The scaled $L^2$ cost of the first term is $C r_l$ by spatial
Bernstein, also applied to $\partial_t q_l$ in the full case.
The other term costs $C(r_l/M)\Lambda_l$ since
$[\partial_xs_{l-1}]_{l,\infty}\lesssim\Lambda_l$.
Now $\Lambda_l\lesssim M E_t$ by eq:src-lambda. Thus
$$
 [\Delta_l Z]^x_{l,2}\lesssim\alpha_l,\qquad
 [\Delta_l Z]_{l,2}\lesssim\beta_l.
 \tag{2}
$$
For $\Delta_l F_{\rm src}=F_l-F_{l-1}$ the corresponding costs
are $CB^2\alpha_l$ and $CB^2\beta_l$ by eq:src-main, for either
density. The summed increments converge through one derivative
in $C(J,L^2)$ by the smooth frame convergence, the solved
equation and rapid decay of $\beta_l$ on each fixed graph.
Higher norms only justify convergence.

No Fourier localization of these increments is needed.
For $j\le l$ use $L^2$ boundedness, including $j=0$ and all
high inputs returning to the ball. For $j>l$ use
$\|P_j Z\|_2\lesssim\mu_j^{-1}\|\partial_x Z\|_2$ by the
annular support of the output. Therefore, with
$d_v(a)=\sum_l\min(1,a\mu_l)v_l$,
$$
 \beta_j+\|P_j w\|_2\lesssim d_{\alpha(t)}(\mu_j^{-1}),\qquad
 \|P_j F_{\rm src}\|_2\lesssim B^2 d_{\alpha(t)}(\mu_j^{-1}).
 \tag{3}
$$
In the first inequality $P_j\partial_t q$ comes from $V_\infty$,
and the spatial derivatives cost $C\alpha_j$.
Replacing $\beta_j$ by $C\alpha_j$ individually would omit
high inputs to the time row.

## Fixed translations before the frequency sum

For any closed $I\subseteq J$ of positive length, use
$b_l(I)=\mu_l\sup_I\|q_l\|_2+
\sum_{\alpha=0}^3\sup_I\|\partial_\alpha q_l\|_2$.
Fix $|h|=|(\tau,z)|\le C_0 a$, $0<a\le1$,
$I_\tau=I\cap(I-\tau)$ and $\delta_h Z(P)=Z(P+h)-Z(P)$.
If $a\mu_l\le1$, use the fundamental theorem of calculus,
$$
 \delta_h\Delta_l Z(t,x)=
 \int_0^1(\tau\partial_t+z\cdot\partial_x)\Delta_l Z(t+s\tau,x+sz)\,ds .
$$
Spatial translation preserves $L^2$. For either sign of $\tau$,
$I_\tau+s\tau\subset I$ by convexity, and $t\mapsto t+s\tau$
has Jacobian one for each fixed $s,h$. If $a\mu_l>1$, use
both endpoint values, with the same change at $s=0,1$.
The field uses $\beta_l\le b_l(I)$ and the time supremum.
The source uses the integral of $B^2\beta_l$ on the shifted
segment or at each endpoint. Sum and then take the displacement
supremum. With zero cost for the empty intersection this gives
$$
 \begin{aligned}
 \sup_{|h|\le C_0a}\sup_{I_\tau}\|\delta_h w\|_2
    &\lesssim_{C_0}d_{b(I)}(a),\\
 \mathcal D_I(a)=\sup_{|h|\le C_0a}\int_{I_\tau}
                    \|\delta_h F_{\rm src}(t)\|_2\,dt
    &\lesssim_{C_0}\int_I B^2 d_{\beta(t)}(a)\,dt
      \le\mathcal I(I)d_{b(I)}(a).
 \end{aligned} \tag{4}
$$
Both faces are included. For $\tau=0$ the spatial brackets
give the same slice costs with $\alpha_l(t)$ in place of
$\beta_l(t)$. A measurable choice of $\tau$ depending on $t$
need not preserve the measure of a time set. The change above
precedes any choice of a maximizing displacement.

## The positive sequence kernel

Take $0<\omega_j\le1$, $\nu_\pm\ge0$, $\kappa>0$ with
$\omega_j/\omega_l\le 2^{\nu_+(j-l)_++\nu_-(l-j)_+}$.
For $v_l\ge0$ and $0<\theta\le1$, write
$\|v\|_{\gamma,\omega}=\|(\mathfrak m_l v_l)\|_{\ell^2}$.
For the input $\mathfrak m_l v_l$ in
$\mathfrak m_j d_v(\theta/\mu_j)$ the nonnegative coefficient is
$$
 \frac{\mathfrak m_j}{\mathfrak m_l}\min(1,\theta 2^{l-j})
 \le
 \begin{cases}
 \theta 2^{-\sigma_+(j-l)} & l\le j,\\
 \min(1,\theta 2^{l-j})\,2^{-\sigma_-(l-j)} & l>j .
 \end{cases} \tag{5}
$$
On $0<l-j\le\log_2(1/\theta)$ the second row grows with
exponent $1-\sigma_-\ge1/4$, so its sum costs
$C\theta^{\sigma_-}$. Beyond the split its sum costs at most
$C\theta^{\sigma_-}/\sigma_-$. The other row sums to
$C\theta/\sigma_+$. Extend the input by zero to negative
indices and sum the norms of its shifted copies. This proves
$$
 \|(d_v(\theta/\mu_j))_j\|_{\gamma,\omega}
 \lesssim
 \left(\frac{\theta}{\sigma_+}
         +\frac{\theta^{\sigma_-}}{\sigma_-}\right)
 \|v\|_{\gamma,\omega}.
 \tag{6}
$$
The proof works first for finite sums and then by monotonicity.
There is no use of $\inf_j\omega_j$.

With $\theta=1$ in (3), (6) gives the two slice bounds of
(L15.2) with $E_{\gamma,\omega}(t)=\|\alpha(t)\|_{\gamma,\omega}$.
In (4) use Minkowski in $\ell^2$ on the middle expression,
then (6) on each slice and the just established time row,
$$
 \begin{aligned}
 \|(\mathcal D_I(\theta/\mu_j))_j\|_{\gamma,\omega}
 &\lesssim_{C_0}\int_I B^2
           \|(d_{\beta(t)}(\theta/\mu_j))_j\|_{\gamma,\omega}\,dt\\
 &\lesssim_{\kappa,C_0}\theta^{\sigma_-}
                    \int_I B^2 E_{\gamma,\omega}(t)\,dt .
 \end{aligned} \tag{7}
$$
Equations (2), (4), (6) and (7) prove the claims.

### Numerical tests

* For $\omega_j=2^{-\nu_-j}$ and $\theta=2^{-k}$, a single
  unit input $\mathfrak m_k v_k=1$ gives output
  $2^{-\sigma_- k}$ at $j=0$. If $\sigma_-=0$, the choice
  $\theta=1$ gives output one for every $0\le j\le k$.
* For $\omega_j=2^{-\nu_+(K-j)_+}$ the first row of (5)
  is exact on $0\le l\le j\le K$. At $\sigma_+=0$ a unit
  input at $l=0$ gives $\theta$ at all those outputs.
  The family tests uniformity in the weights, also if
  $\nu_-=0$ when every individual weight is nondecreasing
  and bounded below by its own $\omega_0$.
* The two gap factors in (6) are optimal up to absolute constants
  for this positive kernel. For the increasing ramp use
  $\mathfrak m_l v_l=(K+1)^{-1/2}$ on $0\le l\le K$ and zero
  elsewhere. Outputs $K/2\le j\le K$ include the first row
  through difference $\lfloor K/2\rfloor$. For the decreasing
  weight use the same input and $0\le j\le K/2$ for the second
  row. Let $K\to\infty$ for fixed $\theta,\sigma_\pm$.
  The geometric tail starting at
  $\max(1,\lceil\log_2(1/\theta)\rceil)$ alone gives
  $c\theta^{\sigma_-}/\sigma_-$. At either zero gap with
  $\theta=1$ these longer inputs give linear growth in $K$.
  This last growth tests a numerical majorant.

### Order needed for the chord estimates

Suppose an average at radius $r=\mu_j^{-1}$ annihilates constants
and has kernel bounded with respect to $dt'\,dy$ by
$C r^{-4}\mathbf 1_{|h|\le C_0r}$, $h=(t'-t,y-x)$.
For its action on the source, subtract the value at the base
point. At fixed $h$ integrate the $L^2_x$ norm over $I_\tau$
before integrating $dh$. Its cost is bounded by (4), as
$r^{-4}\int_{|h|\le C_0r}dh=O_{C_0}(1)$.
For a commuted kernel with the same cancellation and the extra
factor
$$
 B(t)^2+B(t+\tau)^2+
     r^{-1}\int_{I\cap[t-C_0r,t+C_0r]}B(s)^2\,ds ,
$$
use $\sup_{I_\tau}\|\delta_h w\|_2$.
The integral of the extra factor for fixed $h$ is at most
$(2+2C_0)\mathcal I(I)$ by translation and Fubini. Thus the
common cost is $C_{C_0}\mathcal I(I)d_{b(I)}(r)$.
This is the order in L2-04 (5)–(6), conditional here on the
kernel hypotheses. The source alone also permits (7).

Indeed, set $A_l(I)=\mu_l\sup_I\|q_l\|_2$. Taking suprema in
(3) for each fixed output and each derivative separately gives
$b_j(I)\lesssim d_{A(I)}(\mu_j^{-1})$. Thus (6) gives
$\|b(I)\|_{\gamma,\omega}\lesssim_\kappa\|A(I)\|_{\gamma,\omega}$
with the individual time suprema still inside both sums.
The first unsupported replacement in this calculation would be
$$
 \|b(I)\|_{\gamma,\omega}\stackrel{?}{\lesssim}
                \sup_{t\in I}E_{\gamma,\omega}(t).
 \tag{8}
$$
As a norm exchange, even the slope part fails on $K$ normalized
coordinates $\mathfrak m_l\alpha_l(t)$ which are smooth bumps
of height one with disjoint time supports. The costs are
$\sqrt K$ and one. This is a numerical test only. For exact
graphs a propagation proof is separate. Formula (7) has the
order of L0-04 (9) and does not require (8).

## Exact test of the integrated differences

Assume $p=0$ is allowed and $C_0>0$. Choose a real even
Schwartz function $\psi$ with $\widehat\psi$ supported in
the unit ball and $\psi(0)=1$. For fixed small $0<\eta<1/4$
put
$$
 V(y)=\psi(\eta y)\cos(3y_1/2),\qquad
 V_-=\chi(D_y)V,\qquad
 \lambda=2^k,\quad k\ge0 .
$$
In this test only, $y=\lambda x$ is a spatial profile variable.
Use initial height and velocity
$$
 F(0)=0,\qquad \partial_t F(0)=A V(\lambda x),\qquad
 0<A\lambda^{\gamma-1/2}\le c_* .
 \tag{9}
$$
These compatible data have $H^{1+\gamma}$ slope size
comparable to $A\lambda^{\gamma-1/2}$. Section 3.1 of the
frame module with $R=2\lambda$ gives smooth exact timelike
graphs on either side of zero for $|t|\le(\log 2)/(4\lambda)$,
with small $\sup E_t$ if $c_*$ is small. This is the only
existence input.

On the initial face $q=(AV,0)$ in profile variables and
$\partial_t q=(0,A\lambda\partial_y V)$ by the solved row.
Since $1<|\xi|<2$ on the profile support, the only possibly
active indices for both are $l=k,k+1$. Set
$S_{k-1}=0$, $S_k=V_-$, $S_{k+1}=V$, $v_l=S_l-S_{l-1}$
for these two steps. Thus $s_l=(AS_l,0)$ there.
The projection matrices and Gram matrices are diagonal,
$Y_l=I_4+O(A^2)$, and the normalized columns are
$e_0=a_q\partial_t$, $e_i=\partial_i$ in the limit.
Every $\mathbf D_i e_a$ vanishes on this face. Indeed
$\partial_i e_0=(\partial_i a_q)\partial_t$ cancels the
connection term, and $\partial_i q_j^{\rm sp}=0$.

Write $D_{0,\infty}$ for the limiting unnormalized connection
in the coordinate time direction. In eq:frame-recurrence the
two slots use $H_{s_l}q_l=-A v_l\partial_t+O(A^3)$ and
$H_{s_l}\partial_t s_l=(0,A\lambda\partial_y S_l)$.
Consequently
$$
 \begin{aligned}
 (D_{0,\infty})^i{}_0&=-A^2\lambda\sum_l v_l\partial_{y_i} S_l
                  +O(A^4\lambda),\\
 (D_{0,\infty})^0{}_i&=-A^2\lambda\sum_l v_l\partial_{y_i} S_{l-1}
                  +O(A^4\lambda).
 \end{aligned}
$$
The derivative of the Gram normalization at $G=m$ sends
$H$ to $-\tfrac12m^{-1}H$. Thus eq:frame-normalization gives
$K_{0,\infty}=\tfrac12(D_{0,\infty}-m^{-1}D_{0,\infty}^Tm)
+O(A^4\lambda)$. In the mixed entries the two terms add,
$$
 (\mathbf D_t e_0)^i=-\tfrac12 A^2\lambda
   (V\partial_{y_i}V+V\partial_{y_i}V_- - V_-\partial_{y_i}V)
    +O(A^4\lambda).
 \tag{10}
$$
This uses $\sum_l v_l\partial_y(S_l+S_{l-1})
=V\partial_y V+V\partial_y V_- - V_-\partial_y V$.
All remainders in these expansions are bounded at the indicated
size in $H^1_y$ and $L^\infty_y$ after removal of the displayed
powers. There are two steps with fixed Schwartz profiles,
smooth bounded coefficients on a common neighborhood and a
factor of the profile or its derivative in each error. Taylor's
formula and a profile derivative give these bounds uniformly
in $k$. Later steps have $q_l=\partial_t q_l=0$ at this face.

The $b=0$ signed trace in eq:src-slots equals
$-2\Theta(\mathbf D_{e_0}e_0,e_0)$.
Here $\Theta_{i0}=a_q A\lambda\partial_{y_i}V$ and
$\Theta_{00}=\Theta_{ij}=0$. The factors $a_q$ and either
choice $1,\varrho_q$ equal $1+O(A^2)$.
For this component of either source we obtain
$$
 F_{\rm src}^{\rm tr,0}(0,x)=A^3\lambda^2(H+R_A)(\lambda x),\qquad
 H=\partial_y V\cdot(V\partial_y V+V\partial_y V_- - V_-\partial_y V),
 \qquad\|R_A\|_{H^1_y}\lesssim A^2 .
 \tag{11}
$$
The coefficient $H$ is nonzero for a fixed sufficiently small
$\eta$. In $C^1_{\rm loc}$ as $\eta\to0$, $V\to v=\cos(3y_1/2)$
and $V_-\to\chi(3\mathbf e_1/2)v$ by Fourier inversion on the
two translated bumps, evenness and dominated convergence.
Thus $H\to v|\partial_y v|^2$ locally, nonzero at $y_1=\pi/6$.
Fix $\eta$ before shrinking $c_*$.

As a nonzero Schwartz function $H$ has
$\|\partial_{y_1}H\|_2>0$. By strong convergence of the
difference quotient in $L^2$ and (11),
$\|(H+R_A)(\cdot+d\mathbf e_1)-(H+R_A)\|_2\ge c d$
for $0<d\le d_*$ with $0<d_*\le C_0$, uniformly in small $A$.
Take $d=d_*\min(1,a\lambda)$, $h=(0,d\mathbf e_1/\lambda)$.
The displacement is allowed at scale $a$ and
$$
 \|\delta_h F_{\rm src}(0)\|_2\gtrsim A^3\lambda^{1/2}\min(1,a\lambda),
 \qquad
 B(0)^2 E_{\gamma,\omega}(0)\lesssim A^3\lambda^{1/2}\mathfrak m_k .
 \tag{12}
$$
For the right bound, $B(0)^2\lesssim A^2\lambda$ and the two
adjacent input weights differ by a factor at most two when
$\sigma_\pm\ge0$. The change of spatial variable costs
$\lambda^{-3/2}$ in $L^2$.

For any finite set of output indices $\mathcal A$, fix the
corresponding spatial shifts at $a=\theta/\mu_j$. Divide
the time integrals by $|I|$ and shrink $I$ to the face.
The source and both factors on the right are continuous in
their indicated norms by smoothness. Hence on sufficiently
short positive intervals the ratio of the left side of (7)
to $\int_I B^2 E_{\gamma,\omega}$ is bounded below by
$$
 c\left(\sum_{j\in\mathcal A}
 \left[\frac{\mathfrak m_j}{\mathfrak m_k}
               \min(1,\theta 2^{k-j})\right]^2\right)^{1/2}.
 \tag{13}
$$
The interval can depend on the finite set, graph, weights and
$\theta$. No time length independent of $\lambda$ is claimed.

* With $\omega_j=2^{-\nu_-j}$, $\theta=2^{-k}$, $j=0$,
  (13) gives $c\theta^{\sigma_-}$, proving optimality of the
  exponent in (7). At $\sigma_-=0$ and $\theta=1$ all
  $0\le j\le k$ give at least $c\sqrt{k+1}$ together.
* With $\omega_j=2^{-\nu_+(K-j)_+}$, $k=0$ and $\theta=1$,
  $\sigma_+=0$ gives at least $c\sqrt{K+1}$ on $0\le j\le K$.
  If desired when $\nu_->0$, one fixed weight can contain
  arbitrarily long increasing ramps. Start at one, decrease
  by at most $\nu_-$ in base-two logarithm per step until
  reaching $2^{-\nu_+K}$, then increase at rate $\nu_+$
  for $K$ steps. Repeat with $K\to\infty$ and choose $k$ at
  the start of each increasing ramp. The adjacent bounds imply
  all the ratio bounds.
* For positive gaps the decreasing weight and
  $0\le j\le k-\lceil\log_2(1/\theta)\rceil$ as $k\to\infty$
  give $c\theta^{\sigma_-}/\sqrt{\sigma_-}$ by summing squares.
  The increasing ramp with $k=0$ and $K\to\infty$ gives
  $c\theta/\sqrt{\sigma_+}$. These lower bounds concern
  the integrated source differences. No obstruction to
  projected slice bounds or to (8) follows from them.

This completes the main calculation. In particular the exact
test realizes one column of the numerical kernel and makes
no assertion of linear growth from many independent inputs.

## Supplement · Sharp dependence on the gaps for actual sources

This refinement is independent of the use of the positive sum
$d_v$ in (3)–(7). Keep the same smooth graph and write
$$
 \begin{aligned}
 J_m(v)^2&=\sum_{l\le m}\mu_l^2 v_l^2,&
 L_m(v)^2&=\sum_{l>m}v_l^2,\\
 K_a(v)^2&=\sum_{l\ge0}\min(1,a\mu_l)^2 v_l^2
          =a^2 J_m(v)^2+L_m(v)^2,&
 m&=\lfloor\log_2(1/a)\rfloor,\quad 0<a\le1.
 \end{aligned}
$$
Here $K_a(v)$ is a scalar sequence norm. It is unrelated to the
connection array $K_{\alpha,l}$ of the frame.
We prove, with $z_l(t)=\|P_l F_{\rm src}(t)\|_2$,
$$
 \begin{aligned}
 K_a(\beta(t))&\lesssim K_a(\alpha(t)),&
 K_a(z(t))&\lesssim B^2 K_a(\alpha(t)),\\
 \mathcal D_I(a)&\lesssim_{C_0}
       \int_I B^2 K_a(\alpha(t))\,dt .
 \end{aligned} \tag{S1}
$$
In particular the first two bounds of (L15.2) hold uniformly
even at either or both zero gaps. For positive gaps (7) sharpens to
$$
 \|(\mathcal D_I(\theta/\mu_j))_j\|_{\gamma,\omega}
 \lesssim_{C_0}
 \left(\frac{\theta}{\sqrt{\sigma_+}}
       +\frac{\theta^{\sigma_-}}{\sqrt{\sigma_-}}\right)
 \int_I B^2 E_{\gamma,\omega}(t)\,dt .
 \tag{S2}
$$
The constants in (S1) and (S2) are independent of both gaps.
By (13) the dependence displayed in (S2) is optimal up to fixed
factors over the admissible weight family when $p=0$ is allowed.

### Connection derivatives and the product at a cutoff

Set $d_l=\|q_l\|_\infty$, $c_l=\sqrt{\mu_l}d_l$ at the chosen
time. Two sequences to pair against $\mu_l\beta_l$ satisfy
$$
 \|(\Lambda_l/\sqrt{\mu_l})_l\|_{\ell^2}\lesssim B,\qquad
 \|(\Lambda_l/\mu_l)_l\|_{\ell^2}\lesssim E_t .
 \tag{S3}
$$
The first sequence is the convolution of $c$ with
$2^{-|l-i|/2}$ after zero extension. For the other one, put
$\delta=\gamma-1/2$. Bernstein gives
$d_i\lesssim\mu_i^{-\delta} f_i$,
$f_i=\mu_i^{1+\gamma}\|q_i\|_2$, $\|f\|_{\ell^2}\lesssim E_t$.
The two geometric sums on $i\le l$ and $i>l$ give
$\Lambda_l/\mu_l\lesssim\mu_l^{-\delta} E_t$ uniformly since
$1/6\le\delta\le1/4$.

Use $D_l$ for all unnormalized connection entries and $C_l$
for any smooth coefficient of $(s_l,Y_l)$ below. Put
$\partial=\partial_\alpha$ for a fixed exterior coordinate
derivative and $r_l=\beta_l$ if it is temporal, $\alpha_l$
otherwise. By (1)–(2) and their coefficient estimates,
$$
 \|\partial C_l\|_\infty\lesssim\Lambda_l,\quad
 \|\Delta_l C\|_2\lesssim\alpha_l/\mu_l,\quad
 \|\partial\Delta_l C\|_2\lesssim r_l .
 \tag{S4}
$$
The first bound uses $\|\partial Y_l\|_\infty\lesssim\Lambda_l$
from eq:src-frame and eq:src-input. The connection satisfies
$$
 \begin{aligned}
 \|\partial D_l\|_\infty&\lesssim\sqrt{\mu_l}B\Lambda_l,\\
 \|\Delta_l D\|_2&\lesssim \alpha_l\Lambda_l/\mu_l,\qquad
 \|\partial\Delta_l D\|_2\lesssim\sqrt{\mu_l}B r_l .
 \end{aligned} \tag{S5}
$$
Here are details to keep large $B$ under control. Differentiate
eq:src-step at index $i$. As in the proof of eq:src-D the norm
of $\partial D_i-R_i\partial D_{i-1}$ in $L^\infty$ is at most
$C(\Lambda_i^2+d_i\mu_i^{3/2}B)$. In particular the twice
temporal derivative of $s_i$ or $s_{i-1}$ uses eq:src-residual,
with its factor $d_i$. Consecutive products of $R_i$ are bounded.
Sum over $i\le l$, using
$$
 \sum_{i\le l}\Lambda_i^2\le \Lambda_l
          \sum_{i\le l} C\sqrt{\mu_i}B,\qquad
 \sum_{i\le l}d_i\mu_i^{3/2}\le
            \sqrt{\mu_l}\sum_{i\le l}\mu_i d_i .
$$
This proves the first bound. In $\Delta_l D$ the terms are
$(R_l-I_4)D_{l-1}$ and the two inhomogeneous terms of
eq:src-step. Each contains one $q_l$, and either $D_{l-1}$
or a first derivative of $s_l$ or $s_{l-1}$. The latter factors
cost $C\Lambda_l$, proving the undifferentiated bound.
Differentiating and using the first bound just proved gives
$$
 \|\partial\Delta_l D\|_2\lesssim
 r_l\Lambda_l+\frac{\alpha_l}{\mu_l}
   \left(\Lambda_l^2+\sqrt{\mu_l}B\Lambda_l+\mu_l^{3/2}B\right).
$$
Use both $\Lambda_l\lesssim\sqrt{\mu_l}B$ and
$\Lambda_l\lesssim E_t\mu_l$. The last inequality of (S5)
follows with only one power of $B$.

For $Z=C,D$ telescope the product at the common cutoff,
$$
 (\partial Z_m)\partial_x s_m
  =\sum_{l\le m}\left[
       (\partial\Delta_l Z)\partial_x s_l+
       (\partial Z_{l-1})\partial_x q_l\right].
$$
All products can be taken as tensor products in positive
component norms. From (S3)–(S5),
$$
 \begin{aligned}
 \|(\partial C_m)\partial_x s_m\|_2
   &\lesssim\sum_{l\le m}\Lambda_l r_l
       \lesssim E_t J_m(r),\\
 \|(\partial D_m)\partial_x s_m\|_2
   &\lesssim B\sum_{l\le m}\sqrt{\mu_l}\Lambda_l r_l
       \lesssim B^2 J_m(r).
 \end{aligned} \tag{S6}
$$
For the derivative on the last factor, bounded spatial Fourier
overlap gives $\|\partial\partial_x s_m\|_2\lesssim J_m(r)$.
This includes the actual projection of $\partial_t q$.
The products $C_m^i\partial_i s_m$ in (1) and
$F_m=\mathfrak C_m[D_m,\partial_x s_m]$ in eq:src-product now
satisfy
$$
 \|\partial V_m\|_2+\|\partial w^{[m]}\|_2\lesssim J_m(r),
 \qquad
 \|\partial F_m\|_2\lesssim B^2J_m(r).
 \tag{S7}
$$
For the undifferentiated $L^2$ norms use $J_m(\alpha)$ on
the right since $\|\partial_x s_m\|_2\lesssim J_m(\alpha)$.
This proof uses only the common cutoff product and preserves
the square sum on the low inputs.

### The tail and the integral

Bounded overlap gives
$\|\partial_x(q-s_m)\|_2\lesssim L_m(\alpha)$.
By (S4)–(S5), Cauchy–Schwarz and geometric summation,
$$
 \|C_\infty-C_m\|_2\lesssim \mu_m^{-1}L_m(\alpha),\qquad
 \|D_\infty-D_m\|_2\lesssim B\mu_m^{-1/2}L_m(\alpha).
$$
In the source first split off $\partial_x(q-s_m)$ times
the full coefficient and connection. Each remaining difference
multiplies $\partial_x s_m$. Against the coefficient difference
use $\Lambda_m\lesssim E_t\mu_m$ and $\|D_\infty\|_\infty\lesssim B^2$.
Against the connection difference use
$\Lambda_m\lesssim\sqrt{\mu_m}B$. Thus
$$
 \begin{aligned}
 \|\partial_t q-V_m\|_2+\|w-w^{[m]}\|_2&\lesssim L_m(\alpha),\\
 \|F_{\rm src}-F_m\|_2&\lesssim B^2 L_m(\alpha).
 \end{aligned} \tag{S8}
$$

For a field $Z$ and cutoff approximation $Z_m$, Plancherel and
bounded overlap give
$$
 K_a\big((\|P_l Z\|_2)_l\big)\lesssim
 \|Z-Z_m\|_2+a\|Z_m\|_{H^1_x}.
$$
Insert (S7)–(S8) with spatial exterior derivatives for $V_m,F_m$.
This proves the first two bounds in (S1), including
$\|\partial_i q_l\|_2\lesssim\alpha_l$. For the third bound
apply the segment calculation of (4) once to $F_m$ and the
two endpoint values to the full tail. By (S7)–(S8) the cost is
$$
 C_{C_0}\int_I B^2\big(a J_m(\beta)+L_m(\alpha)\big)\,dt
 \lesssim_{C_0}\int_I B^2 K_a(\alpha)\,dt ,
$$
using $aJ_m(\beta)\le K_a(\beta)$ and the first bound of
(S1). The same calculation for the field gives
$\sup_{|h|\le C_0a}\sup_{I_\tau}\|\delta_h w\|_2
\lesssim_{C_0}\sup_I K_a(\alpha(t))$.
This last supremum can be taken separately at each scale,
without estimating their sum by a single slice supremum.

For (S2) apply Minkowski to (S1), then interchange the two
nonnegative sums on each slice. Explicitly,
$$
 \sum_j\mathfrak m_j^2 K_{\theta/\mu_j}(\alpha)^2
 =\sum_l\mathfrak m_l^2\alpha_l^2
  \sum_j\left[
      \frac{\mathfrak m_j}{\mathfrak m_l}\min(1,\theta2^{l-j})
                         \right]^2.
$$
The inner sum is at most
$C(\theta^2/\sigma_++\theta^{2\sigma_-}/\sigma_-)$ by squaring
(5) before summation. This proves (S2) with the claimed gap
dependence. The lower tests (12)–(13) realize the column norms.

### The weighted slice conclusions at zero gap

For completeness, the following positive combination passes
from the first line of (S1) to every weight with $\sigma_\pm\ge0$.
Let $t_l=\mu_l^2$, $h_l=\mathfrak m_l^2$. The ratio conditions say
$h_l$ is nondecreasing and $h_l/t_l$ is nonincreasing.
For $t\ge0$ put
$$
 f(t)=\sup_l h_l\min(1,t/t_l),\qquad
 G(t)=\inf_{s>0} f(s)(1+t/s).
$$
One has $f(t_l)=h_l$. Monotonicity of $f(t)$ and of $f(t)/t$
in opposite directions shows $f\le G\le2f$, with $G(0)=0$.
As an infimum of increasing affine functions $G$ is
nondecreasing and concave. Put $t_{-1}=0$ and
$b_j^*=(G(t_j)-G(t_{j-1}))/(t_j-t_{j-1})$.
These slopes decrease to some $b_\infty^*\ge0$, hence
$$
 G(t_l)=b_\infty^* t_l+
 \sum_{j\ge0} (b_j^*-b_{j+1}^*)t_j\min(1,t_l/t_j).
$$
Taking consecutive differences verifies the formula including
the first interval. The squared inequalities of (S1) at
$a=\mu_j^{-1}$ apply term by term to the sum. The linear term
uses the same squared inequalities divided by $a^2$ and monotone
convergence as $a\downarrow0$. Since $h_l\le G(t_l)\le2h_l$,
$$
 \|\beta(t)\|_{\gamma,\omega}\lesssim E_{\gamma,\omega}(t),\qquad
 \|z(t)\|_{\gamma,\omega}\lesssim B(t)^2 E_{\gamma,\omega}(t)
$$
with no gap loss. Thus the zero-gap failures of the integrated
differences and the success of the spatial projections concern
distinct estimates. The separate propagation question (8)
is unchanged.
