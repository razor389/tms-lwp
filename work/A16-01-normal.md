# A16-01 · Cancellation from the unit graph normal

22 December 2026 · [Products](A16-01-products.md) · [Energy](A16-01-energy.md) · [Result](A16-01.md)

Use (P1)–(P5), $r=3/4$, $s=7/4$, $\sigma=11/18$,
$\omega=1-\sigma$ and $\gamma=25/16$. All estimates in
this note are on the smooth graph of (C1). Use a dot only
for the signed ambient pairing with $\bar m=m_{\rm flat}+dz^2$
in $\mathbb R^{1+4}$. Norms sum components positively.
Let $X=(t,x,\phi)$ and
$$
 \nu=\nu(q)=Q(q)^{-1/2}(-m_{\rm flat}^{-1}q,1),\qquad
 \mathcal V=\Theta_{ab}\Theta^{ab},\qquad
 V=(\mathbf g^{00})^{-1}\mathcal V .
$$
With $D=A^{ab}\partial_a\partial_b$ from (F2), applied
componentwise, one has
$$
 D\nu=-V\nu . \tag{N1}
$$
Indeed $\partial_a\nu=-\Theta_a{}^b\partial_b X$ by
differentiating orthogonality and unit length. The tangential
part of $\square_{\mathbf g}\nu$ is
$-(\mathbf D^a\Theta_a{}^b)\partial_b X=0$ by Codazzi
and minimality. The normal part follows from
$\mathbf D_a\partial_b X=\Theta_{ab}\nu$ in flat ambient
components. Harmonicity and division by $\mathbf g^{00}$
give (N1).

For integer $m$ large, put $M=2^m$, $q_{<m}=S_m q$,
$\nu_m=\nu(q_{<m})$ and
$$
 f_m=\nu-\nu_m,\qquad
 h_m=\nu\cdot\nu_m=1+c_m,\qquad
 c_m=-\tfrac12 f_m\cdot f_m,\qquad dc_m=-f_m\cdot df_m .
 \tag{N2}
$$
Here the smoothed array is used pointwise. There is no
equation or exactness assumption on $q_{<m}$.
By the $H^s$ bound, $\|q-S_m q\|_\infty\lesssim M^{-1/4}$.
Take $m\ge m_0(A,q_*)$ so the intermediate slopes are
uniformly timelike. Then $\nu_m\cdot\nu_m=1$ exactly.
The quadratic expression in (N2) is essential.

For an arbitrary scalar $y$ the product rule gives
$$
 \begin{aligned}
 (D+V)(h_m y)
   &=h_m Dy+\mathscr B_m y+2A^{ab}(\partial_a c_m)\partial_b y,\\
 \mathscr B_m
   &=\nu\cdot D\nu_m+2A^{ab}\partial_a\nu\cdot\partial_b\nu_m\\
   &=f_m\cdot D\nu_m+
      A^{ab}(2\partial_a\nu-\partial_a\nu_m)\cdot\partial_b\nu_m .
 \end{aligned} \tag{N3}
$$
The term $(D\nu)\cdot\nu_m$ cancels $Vh_m$ by (N1).
The final line uses $D(\nu_m\cdot\nu_m)=0$. Thus only
the smoothed normal has two derivatives in (N3).

## Uniform smallness of the change of variable

On any closed subinterval $K$ all the following bounds hold
in the path norms and on each slice with the corresponding
Sobolev norms.
$$
 \begin{aligned}
 \|f_m\|_{X_s}+\|df_m\|_{X_r}&\lesssim1,&
 \|f_m\|_{X_r}&\lesssim M^{-1},&
 \|f_m\|_{X_\gamma}&\lesssim M^{-3/16},\\
 \|c_m\|_{X_\gamma}&\lesssim M^{-7/16},&
 \|dc_m\|_{X_r}&\lesssim M^{-3/16}. \tag{N4}
 \end{aligned}
$$
Indeed $f_m$ is $q-S_mq$ times a smooth coefficient of
$(q,S_mq)$. Apply (P1)–(P2) and the high support of the
difference. For $c_m$ use the first estimate of (P1) with
one $f_m$ at cost $M^{-1/4}$ in the supremum. For $dc_m$
use the second estimate of (P1) on the last product in (N2).
We will also use
$$
 \|f_m(t)\|_\infty\lesssim M^{-\sigma}B(t),\qquad
 \|f_m(t)\|_{C^\sigma}+ Z(df_m)(t)\lesssim B(t).
 \tag{N5}
$$
These follow from the high tail and (P2), (P4) for the
unsmoothed and smoothed coefficients.

## Estimates for the remaining coefficients

We prove, at each time and for $0\le j\le m$,
$$
 \boxed{\begin{aligned}
 \|\mathscr B_m\|_{H^r}&\lesssim M^\omega B,&
 \|S_j\mathscr B_m\|_\infty&\lesssim M^{2\omega}B^2,\\
 \|dc_m\|_{H^r}&\lesssim M^{-\sigma}B,&
 \|S_j dc_m\|_\infty&\lesssim M^{\omega-\sigma}B^2 .
 \end{aligned}} \tag{N6}
$$
No high graph norm is allowed in these bounds.

### Two derivatives on the smoothed array

Write $F=\partial q$ and $F_m=S_m F$. Then
$\|F_m\|_{H^r}\lesssim1$ and $\|F_m\|_\infty\lesssim M^\omega B$
by (P4) and geometric summation.
Differentiating $D\phi=0$ gives
$$
 Dq_\mu=-(\partial_\mu A^{ab})\partial_a q_b .
$$
Each term is a product $H F$ with
$\|H\|_{H^r}\lesssim1$, $Z(H)\lesssim B$ by (P4).
We have $\|S_m(H F)\|_{H^r}\lesssim M^\omega B$.
For both inputs below $m+5$ this follows from (P1)
with their partial-sum supremum bounds. If the highest
index $l$ exceeds $m+5$ the two inputs must be comparable
within a fixed number of indices. Use the $H^r$ cost on
one and $Z$ on the other to bound these outputs by
$$
 C M^r B\sum_{l>m+5}2^{(\omega-r)l}\lesssim M^\omega B .
$$
The calculation holds for the stipulated smooth partial
sums by expanding $S_{m+5}$ and the residual in blocks.
Use (P5) with $y=q_\mu$, $l=r$, to obtain
$$
 \|D q_{<m}\|_{H^r}
 \le\|S_m Dq\|_{H^r}+\|[D,S_m]q\|_{H^r}\lesssim M^\omega B .
$$
The chain rule for $D\nu_m$ adds products $F_m F_m$ times
smooth coefficients of $(q,q_{<m})$, controlled by (P1).
Consequently
$$
 \|D\nu_m\|_{H^r}\lesssim M^\omega B. \tag{N7}
$$
Both time derivatives were taken on the actual equation
before smoothing. In particular the commutator in (N7)
contains at most one time derivative of the slope.

### The two bounds for $\mathscr B_m$

By (P1)–(P2), (N7) controls $\nu\cdot D\nu_m$ in $H^r$.
For the other term of the second line of (N3), factor out
the smooth coefficients and estimate $F F_m$. Its part
with $S_{m+5}F$ uses (P1). For $P_lF$ with $l>m+5$ the
product with $F_m$ is annular at $l$, so take the spatial
square sum there and use $\|F_m\|_\infty$.
This proves the first bound of (N6).

For low output use the **last** line of (N3).
Since $H^r\subset L^4$, (N5) and (N7) give
$$
 \|S_j(f_m\cdot D\nu_m)\|_\infty
 \lesssim 2^{3j/4} M^{\omega-\sigma}B^2
 \lesssim M^{2\omega}B^2 .
$$
Each remaining product can be grouped as $H' F_m$ with
$Z(H')\lesssim B$ by (P4), putting the coefficient from
$d\nu_m$ into $H'$. Only $H'$ below $m+5$ can contribute
since $j\le m$ and $F_m$ has upper support $2M$.
Both partial sums cost at most $C M^\omega B$ in $L^\infty$.
This proves the low-output bound.

### The two bounds for $dc_m$

Use $dc_m=-f_m\cdot df_m$. For $S_m(df_m)$ use
$\|S_m(df_m)\|_\infty\lesssim M^\omega B$ and (P1)
with (N4)–(N5). This part costs $C M^{-\sigma}B$
in $H^r$. For each $l>m$ pair $P_l(df_m)$ first with
$S_{l-5} f_m$. These outputs are annular at $l$.
Square summation in space at the fixed time costs at most
$C M^{-\sigma} B\|df_m\|_{H^r}$. The remaining terms have
a block $P_b f_m$ at $b\ge l-4$. Group by $b$ and bound
the other factor through $b+4$ in $L^\infty$. Their total
$H^r$ cost is at most
$$
 C B\sum_{b\ge m-3} 2^{(r+\omega)b}\|P_b f_m\|_2
      \lesssim M^{-\sigma}B
$$
since $r+\omega-s=-\sigma$. Increase $m_0$ to at least
eight to simplify the index ranges.

For $S_j dc_m$ split $df_m$ through $m+5$. The lower
piece costs at most $C M^{\omega-\sigma} B^2$ in
$L^\infty$ using (N5). For $l>m+5$ only comparable
$f_m$ frequencies can return to this output. By (N5)
the sum costs
$C B^2\sum_{l>m+5}2^{(\omega-\sigma)l}
\lesssim M^{\omega-\sigma}B^2$ since $2\sigma>1$.
This proves (N6), including the spatial ball.
