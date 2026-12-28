# L37-03b · Independent review of the overview and scale comparison

26 December 2026 · [Card](L37.md) · [Manuscript](../tex/overview.tex)
· [Fixed inputs](L36.md)

**Assessment.** Theorem 1 agrees with L35 Lemma 1. The proof
guide uses the fixed L13–35 inputs within their hypotheses.
Lemma 2, Theorem 3 and both claims at internal tangency are
supported. The scale estimate below holds also at weighted
equality. I checked the local launch, exterior comparison and
scale change before reading the overview. I use the L36 inputs
as reviewed lemmas and check their use here.

In the first version 64999270E76A the first incorrect locator
was L35 (1.10). The last display in that section is (1.9).
The first potentially false bound was the multiplier assertion
if only orders one and two were bounded. Multiplication by
$z_1$ on translates of any fixed nonzero compact smooth function
has unbounded cost already in $L^2$. The revision corrects the
locator and includes order zero. I compared all changes, including
the chart blocks, anchored phase, L25 (4.3), Jacobi representative,
dual hypothesis, trace class, time orientation and eq:ov-nested.
The final 30 equation references resolve among 41 distinct labels.
The 29 links lead to the 23 matching L36 manuscript versions.
This check concerns source and mathematics. Native layout is
outside this review.

## 1. The physical flow and the guide

Use $X=(\tau,z)$, $P=d_X\phi=(v,w)$, $Q=1-v^2+|w|^2$,
$\mathbf g=m+P\otimes P$, $H=\mathbf g^{-1}$. The equation
gives $\partial_\tau(v/\sqrt Q)=\partial_i(w_i/\sqrt Q)$.
For smooth graphs $H^{\alpha\beta}\partial_\alpha P_\beta=0$,
so the contraction of $\mathbf\Gamma^\lambda_{\alpha\beta}
=(HP)^\lambda\partial_\alpha P_\beta$ vanishes. Also
$T=-nH\,d\tau$, $n^2=Q/(1+|w|^2)$,
$\partial_\tau-nT=vw/(1+|w|^2)$ and
$n\,d\tau\,d\mu_g=\sqrt Q\,d\tau\,dz$.
Use positive component norms in Lebesgue measure.

Take $a=s-1$, $r=\min(a,7/4)$, $\rho=r-3/2$,
$\gamma=r-1$, $\Delta=r-5/3$, $5/3\le r\le7/4$, $s$ finite.
Write $d_j^r(V)=2^{rj}\|P_jV\|_2$ including the ball.
The lower norm is $A_r(V)=\|V\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(V)$,
$Z(V)=\|(\sqrt{1+j}\,d_j^{5/3}(V))_j\|_{\ell^6}$.
The radius uses $A_r(G)\le M$, $q_0$, $r$ and fixed profiles.
The energy orders, time row, height ball, time supremum inside
each block and both observation denominators agree with L35 §1.
The $L^2$ comparison on $B_{L-h}$ uses constructed solutions
and gains $h$ for the height increment. Equality propagates in
the larger local timelike class with $L^\infty_\tau H^{5/3}_z$
slopes up to included faces, by L33 Lemmas 1 and 7. Persistence,
continuity on compact subintervals and divergence at either
finite end use L35 §7.

**Guide check.** L13–19 use the full $\mathbf D e_a$ including
the time row, the trace and curl of one-forms, translated
sources, reconstruction and the mean-corrected chord.
In the normalized chart $q=dF$ the upward graph form is
$\Theta=Q(P)^{-1/2}\partial q$. For $2^{-|l-j|/8}$ the
weight margins are at least $1/8$. Under the temporary bounds
on either smooth half, L25 (4.3) is exactly eq:cnt-prop.
For closed $K\subseteq I$ it gives
$$
 \begin{aligned}
 b_l(K)&=2^l\sup_K\|P_lq\|_2+
          \sum_\alpha\sup_K\|P_l\partial_\alpha q\|_2,\\
 d_j^r(q;K)&\le c_j(K)=2^{\gamma j}\sum_l
       \min(1,2^{l-j})b_l(K)\lesssim C_j,\\
 C_j^2&=\sum_l2^{-|l-j|/4}d_l^r(q_*)^2 .
 \end{aligned}                                                     \tag{1}
$$
The bound for $c_j(K)$ enters the observation. The trace $q_*$
is at the original face of $I$.

L20–24 use $0\le k\le j$, $M_k=2^k$, $\lambda=2^j$.
On a piece $D$ the two variable costs have product
$M_k|D|\mathcal J_k(D)$ and $M_k(1+M_k|D|)\le2\lambda$.
This gives the stated transverse radius. On the coarse graph
$L'=\mathbf g_{\rm cut}^{-1}du$ is affine,
$b^{-1}=-T_{\rm cut}u$, $bL'=T_{\rm cut}+N$.
The flat phase at anchor $t_D$ is $y\cdot\omega-(t-t_D)$.
The corrected phase has separate operator estimates, with both
signs and the angular sum. L24 tests the residual on both sides
of the launch using all admissible forms and subintervals.

L25 at optical weight $1/2$ gives $\sum_k\mathcal J_k(K)
\lesssim X=\mathcal I(q,K)$. For $h=|K|>0$ and $X>0$ the
interior crossing has $1/16<2^{3k-2j}h/\mathcal J_k(K)\le1$,
hence at most two $j$ for each $k$. Both boundary choices
cost $O(1)$ as does the zero-mass case. This gives
$\|R\|_{3/2}\lesssim h^{1/3}X^{2/3}$. Squaring the
$\lambda q$ observation and dividing by $\lambda$ gives
$\lambda^{1-2\gamma}=\lambda^{3-2r}$. The ball costs $O(hC_0^2)$.
At positive gap the excess costs
$C\Delta^{-1}h^{1/3+2\Delta}X^{2/3}\|q_*\|_{H^r}^2$
before absorption. At equality it costs
$C h^{1/3}X^{2/3}Z(q_*)^2$ by convolution and Hölder.
Cubing the coefficients gives the remainders in eq:ov-gap.
Choosing $c$ small in eq:ov-small improves both bounds strictly,
since $\Delta^{-3}(c\sqrt\Delta)^6=c^6$. Smooth high tails
give continuity from either face. The uniform quadratic criterion
uses $\Delta^{-3}(c\Delta^{3/4})^4=c^4$.

At equality on any subset of outputs the constant-count
coefficient against $(1+j)C_j^2$ after division by $F_{5/3}(h)$
is bounded by $C(1+|j-\nu|)^2 2^{-|j-\nu|/3}$,
$\nu=\log_2(1/h)$. The other coefficient costs
$C(1+\nu)h^{2/9}(h^{-1/3}X)^{2/3}$, bounded by eq:ov-gap
on the small branch. This checks L35 eq:fl-weight.

L26–27 give a common smooth lifespan after the cutoff limit.
For the normal variation $Q^{-1/2}v'$ with its $L^6$
representative L28 uses the signed contraction
$\Theta_{\alpha\beta}\Theta^{\alpha\beta}$. Changing the
time reciprocals $(8,8,12)/28$ by adding $1/28$ at the
lowest index and subtracting it at the highest gives
$2^{-(\max-\min)/12}$. The dual comparison in L29 assumes
the trace difference is in $\dot H^{-1}$. L30–31 pass to
physical balls and strong limits. L32 also uses the fixed
count $k=\lfloor2j/3\rfloor$ before closure. L33 supplies
the one-sided reference criterion. L34 eq:asm-disjoint
shows why the cell square sum must stay inside the weighted
sixth power norm. L35 Lemmas 2 and 3 feed the global
continuity proof in §4 there.

## 2. Intrinsic size and compatibility

Use the unit ball $B$ and $W(y)=G(x+Ry)$ as in §3. For the
averaged differences of eq:ov-diff,
$$
 D_h(\partial_yW;B)=R^{-1/2}D_{Rh}(\partial_zG;B_R(x)).
$$
The same factor applies to the gradient norm. In the full
space the translation estimate gives kernel
$C\sqrt{1+|l-j|}\,2^{-|l-j|/4}$ on the weighted inputs at
equality, by $\gamma\ge2/3$, $1-\gamma\ge1/4$. For the reverse,
the Fourier weight on $\partial W$ at output $j$ integrates
$|e^{\mathrm i 2^{-j}h\cdot\xi}-1|^2$ over $|h|\le1$.
It is strictly positive on $1/2\le2^{-j}|\xi|\le2$ with
a uniform minimum by compactness. Use $L^2$ at zero and
$\sum_j(1+j)^{-3/2}<\infty$ to recover $\ell^2$ from the
weighted $\ell^6$. Restriction kills constants in the
gradient. At strict order, summing the kernels over $2^{-j}$
above a separation $s'\le1$ gives $(s')^{-3-2\gamma}$
up to uniform factors. Larger separations cost the gradient
norm. The resulting physical double integral has factor
$R^{2\rho}$ before taking the square root. A nonconstant
linear velocity on the ball shows why the first term remains.

For the extension $\Phi_i(y)=(1+i)y/|y|-iy$, the three
coefficients $(6,-8,3)$ give moments $(1,-1,1)$ at powers
$0,1,2$. The jet identities of §3 hold throughout the collar
by polynomial evaluation at $i=-1$. The radial image there has
radius at least $5/8$. For two collar points the squared
distance is
$$
 |y-y'|^2=(t-t')^2+(1+t)(1+t')|\omega-\omega'|^2 .
$$
After reflection the two factors change to $i^2$ and
$(1-it)(1-it')$. The expansion factor in distance is at most
three, and the inverse Jacobian is bounded. Across the inner
seam $|\Phi_i(y)-y'|\le5|y-y'|$. Thus $D_{8h}$ pays every
reflected pair with a fixed loss. The first derivative sum
cancels the interior gradient exactly. For the centered height
$H_0$, the two Hessian sums cancel the interior Hessian and
the interior gradient, respectively. Differences of lower
derivatives gain $h$ by integrating on segments inside $B$.
The cost $h^{1-\gamma}$ times even $\sqrt{1+j}$ for
$h=2^{-j}$ is summable. The seam matches through order two on
smooth traces and the exterior cutoff vanishes near the outer
edge. Hence no boundary distribution enters.

Subtracting the mean uses Poincaré. Evaluation of the centered
extension at zero costs its $H^r$ norm, uniformly since
$r-3/2\ge1/6$. This permits subtracting $W(0)$ instead.
Taking the gradient after height extension gives the compatible
row. For finite $A_r(G)$ the smooth frequency truncations
converge by summable tails, including the weight. They preserve
the spatial gradient, and the same estimates applied to their
differences pass the extensions to the limit.

For the card's $B_8$ norm, dilation by eight and its inverse
have bounded block overlap, so $\mathcal A_R(G;x)\simeq
\mathcal N_{8R}(G;x)$. For any ambient competitor $V$ in
the card set $F=V-V(0)$ on $B_8$, $\partial H_0=F_{\rm sp}$,
$H_0(0)=0$. The cutoff of L36-03 (1) obeys
$$
 A_r\big(\eta F+(0,H_0\partial\eta)\big)
 \lesssim A_r(V)+\|H_0\partial\eta\|_{H^2}
 \lesssim A_r(V).                                                  \tag{2}
$$
Indeed $\|H_0\partial\eta\|_{H^2}\lesssim
\|F\|_\infty+\|\partial F\|_{L^2(B_8)}$. This includes the
velocity, differentiated cutoff and ball. All constants above
are uniform down to $\Delta=0$ with the stipulated weight.

## 3. The end, exterior and order of quantifiers

For a multiplier bounded through order two including order
zero, the weighted matrix bound is
$C\sqrt{1+|j-l|}\,2^{-(2-r)(j-l)_+-r(l-j)_+}$.
Both tails sum uniformly. Finite frequency approximation and
bounded overlap under a fixed dilation also give strong
continuity of the trace in the dilation factor at every
positive radius.

Choose $T_0$ at $M=1$, margin $1/2$, given $r$ and profiles
before choosing the exterior trace time $\tau_e$ with
$d_e=|\tau_*-\tau_e|<T_0$. Only now take $L$ large.
The cutoff $\chi_L$ in §4 tends strongly to zero as a multiplier
on each fixed trace in $A_r$ by $H^2$ spatial tails on finite
frequency sums and the uniform matrix estimate. The compatible
height term has $H^2$ norm $O(L^{-1})\|\phi(\tau_e)\|_{H^2}$.
The cut slope is therefore small in $A_r$ and $L^\infty$,
and the cut data retain their full Sobolev orders. L35 applies
through the end. For $|z|>2L+d_e$ choose the base radius
strictly between the elapsed time and $|z|-2L$. L33 Lemma 7
applies on each compact truncation with the cut solution as
reference. The original solution only needs its bounds through
the current face. This supplies an exterior region of regularity.

If all points were regular, a finite interior cover together
with that exterior would give a common final time interval,
a positive minimum of the finitely many margins and a uniform
global $A_r$ bound by a fixed partition of unity. This
contradicts L35 eq:fl-restart. The singular set is closed by
definition, bounded by the exterior comparison, and nonempty.
It is determined before $A,q_0$ or the trace time. Convergence
of the L36 moving centers would not suffice. Even distances
$\sqrt d$ tend to zero while exceeding any fixed multiple of
$d$ for small $d$.

Fix any singular $x$ and any permitted time with
$0<d=|\tau_*-\tau|<1/8$. If the strict reverse of
eq:ov-concentration held, adding the ambient trace difference
to competitors in both directions gives eq:ov-enlarge.
Take $R>d$ preserving strict smallness at this one trace.
Use $p=P(\tau,x)$ with $|p|\le A$, $Q_p\ge q_0$ only at $x$.
The extension from §3 goes to $C_p^{-T}E\circ D_p^{-1}$.
The time row before composition is
$n_p^{-1}(f_1-\beta_p\cdot\partial f_0)$. The matrices and
inverses are uniformly bounded on this family and
$0<n_p\le1$. With the chart and extension constants absorbed,
L31 Lemma 1 at slope order $r$ gives $|t|\le1$ and margin
$3Q_p/4$ at size $c(A,q_0)\epsilon_r$, where
$\epsilon_r=\sqrt\Delta$ at strict order and $1$ at equality.
The chart density is $\sqrt{Q/Q_p}$ and the weak integral
changes by $R^3/\det C_p$ as in L34 §4. Matching the center
height gives both physical traces on $B_R(x)$.

The new reference has bounded localized $A_r$ up to physical
time distance $R$. L31 eq:lim-regularity gives its weight at
equality. At strict order the factor $\sqrt{1+j}2^{-\Delta j}$
is bounded for the fixed gap, which suffices for L33.
For every $0\le t'<d$ compare up to
$\tau+\operatorname{sgn}(\tau_*-\tau)t'$ on the cone of base
$B_R(x)$. The common region contains $B_{R-d}(x)$ independent
of $t'$. An interior cutoff proves regularity, a contradiction.
A launch with exactly $R=d$ would leave no such neighborhood.
For center $y$ with $|x-y|\le H_0-d$ the same argument assuming
bounds at $y$ enlarges $H_0$ to $R>H_0$ before launching.
This also treats equality in the distance condition.

## 4. Scale comparison and a sharp trace test

For arbitrary finite $A_r$ traces, $0<d\le h$ and
$|x_*-x|\le h-d$, I obtain
$$
 \mathcal N_d(G;x_*)\lesssim(d/h)^\rho\mathcal N_h(G;x).           \tag{3}
$$
Write $\theta=d/h$, $z_0=(x_*-x)/h$,
$k=\lfloor\log_2(1/\theta)\rfloor$. For any ambient competitor
$V$ at radius $h$, take
$W(y)=\eta(y)(V(z_0+\theta y)-V(z_0))$ with fixed smooth
compact $\eta=1$ on $B_1$. The image of the open unit ball is
inside the large open ball even at tangency. The values used
outside it may come from any extension. A direct block bound is
$$
 d_i^r(W)\lesssim\theta^\rho
    \sum_{l\ge0}2^{-|l-k-i|/6}d_l^r(V).                           \tag{4}
$$
For $l\le k$, Bernstein and the mean value bound give
$H^2$ cost $C\theta 2^{(1-\rho)l}d_l^r(V)$, buying
$2^{-(2-r)i}$ at output $i$. For $l=k+n$, $n>0$, the
subtracted sample costs $C\theta^\rho 2^{-\rho n}d_l^r(V)$
in $H^2$. The rescaled block costs
$C\theta^\rho 2^{-rn}d_l^r(V)$ in $L^2$, with a factor
$C2^{2n}$ for the product in $H^2$. Taking the better bound
gives $2^{-r(n-i)_+-(2-r)(i-n)_+}$ after weighting the output,
including $i=0$. This proves (4). Apply Young in $\ell^2$
and at equality in $\ell^6$, since
$(1+k+i)/(1+l)\le1+|l-k-i|$. This even permits the shifted
output weight $\sqrt{1+k+i}$. Taking the infimum proves (3).

The shorter proof of eq:ov-nested cuts only blocks with
$\theta 2^l\le1$. Their summed $H^2$ cost is bounded by
$C\theta^\rho\|V\|_{H^r}$ by Cauchy–Schwarz. At the remaining
inputs the global rescaled annuli satisfy $2^i\simeq\theta2^l$
with finite overlap in both directions, also for $i=0$.
The weighted output costs $C\theta^{r-3/2}$ times the input,
since $i\le l+O(1)$. Both proofs give the stronger lower
bound when the pointwise assumptions are at $x_*$ itself.
This differs from the preceding launch at $x$. Taking
$h=8R$, $x=x_*$, $2d<R\le4d$, gives (L37.1).

**Sharpness on traces.** Let $h=1$, $d=2^{-n}$, $n\ge4$,
$x_*=0$, $x=(1-d)\mathbf e_1$, $m'=2n$. With $\omega_j=1$
at strict order and $\omega_j=\sqrt{1+j}$ at equality, take
$$
 G(z)=\left(\delta 2^{-\rho m'}\psi(2^{m'}z)/\omega_{m'},0\right)
$$
for a fixed nonzero real smooth bump in $1/4<|z|<1/2$.
These are compatible zero-height data with margin at least
$1/2$ for small $\delta$. Both samples vanish. The $L^2$ and
second derivative bounds give
$d_l^r(G)\lesssim(\delta/\omega_{m'})
2^{-r(m'-l)_+-(2-r)(l-m')_+}$, so $\mathcal N_1(G;x)
\le A_r(G)\lesssim\delta$. In unit variables at scale $d$
use the single intrinsic difference $j=m'-n$ and restrict
both points to $2^{-j}B_{1/2}$. The rescaled gradient
difference there has strictly positive squared integral.
This gives
$$
 \mathcal N_d(G;0)\gtrsim
 \delta d^\rho\,\omega_{m'-n}/\omega_{m'}\gtrsim\delta d^\rho .
$$
Thus no extra factor tending to zero with $d/h$ holds in (3)
even at weighted equality and internal tangency. This example
tests the trace inequality only.

## 5. Scope

A single annulus at $j$ separates $Z$ and $H^{5/3}$ by order
$\sqrt{1+j}$. The first unresolved graph estimate in §5 is
$$
 \mathcal I(q,K)\stackrel{?}{\lesssim}
       |K|^{1/3}\|q_*\|_{H^{5/3}}^2
$$
under the temporary bounds without the extra trace weight.
The reference condition in L33 would still require proof or
replacement. No unrestricted endpoint result enters the review.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [L37](L37.md) | (L37.1), tests 1–4 | 9A25198C5524 |
| [Overview](../tex/overview.tex) | §§1–5, eq:ov-nested | 8081BFC7CF03 |
| [L36](L36.md) | L13–35 version table | C6002FF74329 |
| [Composition](L36-05-result.md) | (1)–(5) | 896141FDB35D |
| [Restart](L36-03-restart.md) | (1)–(4) | 0D0AB56EA4CB |
| [Transfer](../tex/transfer.tex) | Lemmas 1–3 | CD946C94DD26 |
| [Counting](../tex/counting.tex) | Lemmas 1–3, eq:cnt-prop | 4B6C648D4DDB |
| [Jacobi](../tex/jacobi.tex) | Lemmas 1–3 | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | Lemmas 1–3 | 55FF8359763C |
| [Completion](../tex/completion.tex) | Lemmas 1–3, eq:lim-regularity | 7E3A111AEA50 |
| [Uniqueness](../tex/uniqueness.tex) | Lemmas 3–5, eq:path-count | 6963A4D21C4D |
| [Cones](../tex/local.tex) | Lemmas 1 and 7, §3 | 3336B178A42D |
| [Assembly](../tex/assembly.tex) | Lemmas 1–4, eq:asm-disjoint, §4 | A0A8C1491A0F |
| [Flow](../tex/flow.tex) | Lemmas 1–3, eq:fl-weight, §§4 and 7 | 7D2DE3FFE08C |
