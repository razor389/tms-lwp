# L3-01 · Taylor extensions and sums on the lattice

21 December 2026 · [Question](L3.md) · [Application](L3-01.md) · [Conventions](../notes/notation.md)

## Estimates

Set $s=7/4$, $\mathcal H^l=H^{l+1}\times H^l$ on $\mathbb R^3$.
Take $D=(\phi_0,\phi_1)\in\mathcal H^l$, $l\ge s$ real, and
$q[D]=(\phi_1,\partial_x\phi_0)$. Abbreviate $q=q[D]$ in this note.
Use Lebesgue measure and the continuous representatives. Indeed
$H^s\hookrightarrow C_0$ by $\|\widehat w\|_1\lesssim_s\|w\|_{H^s}$
and $\phi_0\in C^1$. No sign condition on $Q$ is needed.

For $0<R\le1$ set
$$
 y=x/R,\quad G(y)=q(Ry),\quad H(y)=\phi_0(Ry)/R,\quad
 \partial_y H=G_{\rm sp}.
$$
For $i\in\mathbb Z^3$ put $x_i=Ri$, $p_i=G(i)$, $h_i=R H(i)$.
Take fixed real $\chi\in C_c^\infty(B_5)$ equal to one near
$\overline B_4$. Define $F_i=(F_{i,0},F_{i,1})$ by
$$
 \begin{aligned}
 A_i(z)&=H(i+z)-H(i)-G_{\rm sp}(i)\cdot z,\\
 F_{i,0}(z)&=\chi(z)A_i(z),\qquad
 F_{i,1}(z)=\chi(z)(G_0(i+z)-G_0(i)).
 \end{aligned}
$$
Write $q_-,q_+$ for the spatial Fourier restrictions to
$|\xi_x|\le R^{-1}$ and its complement. Then
$$
 \boxed{\begin{aligned}
 \sup_i\|F_i\|_{\mathcal H^s_z}
    &\lesssim R^{1/4}\|q\|_{\dot H^s_x},\\
 \|F\|_{\ell^2_i\mathcal H^l_z}
    &\lesssim_l R^{-1/2}\|\partial_x q_-\|_2+
                      R^{l-3/2}\|q_+\|_{\dot H^l_x},\\
 \|p\|_{\ell^2_i}
    &\lesssim R^{-3/2}\|q\|_2+R^{1/4}\|q\|_{\dot H^s_x},\\
 \|h\|_{\ell^2_i}
    &\lesssim R^{-3/2}\|\phi_0\|_2+
                         R^{5/4}\|\partial_x\phi_0\|_{\dot H^s_x}.
 \end{aligned}} \tag{E1}
$$
Constants allow fixed cutoffs and dimension. This gives both lines
of [(L3)](L3.md), with the $L^2$ norm of the height entering only
the last estimate. The maps are linear, so all four bounds hold
on data differences, including differences of the sampled planes.

## Spatial cutoffs at real orders

Use the inhomogeneous spatial blocks $P_0,P_1,\ldots$ of
[L2-01 (R2)](L2-01-endpoint.md), with $P_0$ the ball and
$P_j$ at $|\xi|\simeq2^j$ for $j\ge1$. Finite overlap, the partition
of unity and Plancherel identify $H^a$ with the square sum of
$2^{aj}\|P_j w\|_2$. For fixed $\kappa\in C_c^\infty$ we have
$$
 \left(\sum_i\|\kappa(z)w(i+z)\|_{H^a_z}^2\right)^{1/2}
       \lesssim_{a,\kappa}\|w\|_{H^a_y},\qquad a\ge0 . \tag{E2}
$$
For $a=0$ this is bounded overlap. For $a>0$ take an even integer
$M>a$. On $w_j=P_j^y w$ the $L^2$ bound and the Leibniz rule for
$M$ derivatives give, respectively, costs $C$ and $C_M 2^{Mj}$.
The output $P_k^z$ thus costs
$C_M\min(1,2^{-M(k-j)})$ in $\ell^2_i L^2_z$, using the high derivative
bound only for $k\ge1$. Sum in $j$ at each output. After weighting,
the kernel acting on $2^{aj}\|w_j\|_2$ is bounded by
$$
 K_{a,M}(k-j),\qquad
 K_{a,M}(d)=\min(2^{ad},2^{-(M-a)d})\in\ell^1(\mathbb Z).
$$
Young's inequality gives (E2), first on finite sums then by
completion. This argument includes the low output of a product and
all interactions between spatial supports in the fractional norm.
Taking $\kappa(0)=1$ and embedding for $a=s$ gives
$\|(w(i))_i\|_{\ell^2}\lesssim\|w\|_{H^s}$. Apply this to $G$ and
$RH$, using $s+1$ in the height bound and
$\|w(R\,\cdot)\|_{\dot H^a}=R^{a-3/2}\|w\|_{\dot H^a}$.
This proves the last two lines of (E1).

## Taylor cancellation

Split $G,H$ at $|\xi_y|=1$ into low and high parts, denoted by
$-,+$. Apply the whole definition of $F_i$ to each part, including
the corresponding point samples. On the high side (E2), sampling,
and $\partial_y H_+=G_{{\rm sp},+}$ give
$$
 \|F_+\|_{\ell^2_i\mathcal H^l_z}
 \lesssim_l \|G_+\|_{H^l}+\|H_+\|_{H^{l+1}}
 \lesssim_l \|G_+\|_{\dot H^l}
 =R^{l-3/2}\|q_+\|_{\dot H^l}.
$$
The subtracted samples multiply fixed smooth functions $\chi$ and
$z^a\chi$, $a=1,2,3$. At $l=s$ the square sum also bounds each
individual high part.

For the low part the exact identities are
$$
 \begin{aligned}
 A_{i,-}(z)
  &=\int_0^1(1-\theta) z^a z^b
       \partial_a G_{b,-}(i+\theta z)\,d\theta,\\
 \partial_z F_{i,0,-}
  &=\chi(z)\big(G_{{\rm sp},-}(i+z)-G_{{\rm sp},-}(i)\big)
       +(\partial_z\chi)A_{i,-}(z).
 \end{aligned} \tag{E3}
$$
Sum over spatial indices $a,b$. The first identity controls the
differentiated cutoff without an undifferentiated height cost.
The slope differences use the first order integral remainder.
Taking integer derivatives through $\lceil l\rceil+1$ for the height
and $\lceil l\rceil$ for the velocity on this fixed support gives
$$
 \|F_{i,-}\|_{\mathcal H^l}
 \lesssim_l \sum_{1\le|\alpha|\le\lceil l\rceil}
       \|\partial_y^\alpha G_-\|_{L^\infty(B_5(i))}. \tag{E4}
$$
For the height use (E3) at orders zero and one. At higher orders
differentiate $H$ directly. For each derivative on the right at
$l=s$, Fourier inversion and Cauchy–Schwarz give the uniform cost
$$
 \left(\int_{|\xi|\le1}|\xi|^{2|\alpha|-2s}\,d\xi\right)^{1/2}
   \|G\|_{\dot H^s}
 \lesssim R^{1/4}\|q\|_{\dot H^s}.
$$
At $|\alpha|=1$ the radial integrand is $\rho^{1/2}$.
Bounding the two low values before subtraction by this method
would require $\int_0^1\rho^{-3/2}\,d\rho<\infty$, which fails.

For the square sum in (E4) use $H^2\hookrightarrow L^\infty$ on
a cutoff equal to one on $B_5$ and then (E2) at order two.
Band limitation bounds every resulting derivative norm by
$C_l\|\partial_y G_-\|_2=C_l R^{-1/2}\|\partial_x q_-\|_2$.
Combining the two frequency ranges proves (E1).

## Synthesis with time inside the frequency sum

Here is the converse operation used for the solutions. Take $R=2^{-J}$,
$J\ge0$ integer, and $0\le t\le R$. For a list of functions
$v_i(\tau,z)$ on $[0,1]\times\mathbb R^3$ put
$$
 (\mathcal T_R v)(t,x)=\sum_i\kappa(z_i)v_i(t/R,z_i),
       \qquad z_i=x/R-i .
$$
For $2\le p,b_1\le\infty$, write $Y=L^p_\tau L^{b_1}_z$ and
$Y_R=L^p_t L^{b_1}_x$, with measures $d\tau\,dz$ and $dt\,dx$
in the stated order. For $v_{i,j}=P_j^z v_i$, $j,k\ge0$,
$$
 \|P_k^x\mathcal T_R v_{\cdot,j}\|_{Y_R}
 \lesssim_M R^{1/p+3/b_1}
     \min\{1,2^{-M(k-j-J)}\}
       \big\|(\|v_{i,j}\|_Y)_i\big\|_{\ell^2_i}. \tag{E5}
$$
Indeed bounded overlap before output projection gives the spatial
$\ell^{b_1}$ sum, bounded by $\ell^2$. Minkowski moves this last
sum outside $L^p$. Scaling gives the displayed Jacobian power.
There is the same estimate for $M$ spatial derivatives with extra
cost $(2^j/R)^M$ by Leibniz and Bernstein, including derivatives
on $\kappa$. Here $M$ is a positive even integer. At $k\ge1$
write the annular projection as $2^{-Mk}$ times a uniformly
$L^1$-kernel multiplier on $(-\Delta_x)^{M/2}$, or use the
undifferentiated estimate. At $k=0$ use only the latter.
The kernel bounds follow by dilation of fixed smooth symbols.
In particular no support or disjointness of projected patches
is assumed.

For $0<a<M$, $1\le d\le\infty$, weight by $2^{ak}$ and convolve
with $K_{a,M}(k-j-J)$ to get
$$
 \left\|\big(2^{ak}\|P_k^x\mathcal T_R v\|_{Y_R}\big)_k\right\|_{\ell^d_k}
 \lesssim_{a,M} R^{1/p+3/b_1-a}
 \left\|\left(2^{aj}
        \big\|(\|P_j^zv_i\|_Y)_i\big\|_{\ell^2_i}\right)_j\right\|_{\ell^d_j}.
 \tag{E6}
$$
First take finite sums. For finite $d$, tails with a finite right
side tend to zero by dominated convergence, in frequency and in
the lattice. Even for $d=\infty$ the unprojected series converges
in $Y_R$ by the undifferentiated bound and $\sum_j2^{-aj}<\infty$.
In that case pass at each output and then take the supremum.
The limits agree distributionally with the locally finite expression
by localization and the Littlewood–Paley partition. With $p=\infty$, $b_1=d=2$
and continuous input paths this gives
$$
 \|\mathcal T_R v\|_{X_a([0,R])}\lesssim_a
   R^{3/2-a}\big\|(\|v_i\|_{X_a([0,1])})_i\big\|_{\ell^2_i},
 \quad
 \|w\|_{X_a(I)}^2=\sum_{k\ge0}2^{2ak}\sup_{t\in I}\|P_k w(t)\|_2^2.
 \tag{E7}
$$
For a $C_t H^a$ output alone, applying the static estimate at each
time gives the same bound with both $X_a$ replaced by $C H^a$.
In each case convergence is uniform in time in $H^a$ by finite
overlap in frequency. These estimates concern one time interval.
They use no half-wave separation and apply to a reflected interval
by time reversal.

## Concentration and low frequencies

Take $\phi_1=0$, $\phi_0=R^{5/4}w(x/R)$ with $w$ smooth nonzero
supported in $1<|z|<2$. Then $Q\ge1$, $\|q\|_{H^s}\simeq1$,
$F_{0,0}=R^{1/4}w$. Thus no larger power is uniform in the first
line of (E1). More generally at spatial width $\delta\ll R$ use
$\phi_0=\delta^{l-1/2}w(x/\delta)$. Then
$$
 \|q\|_{\dot H^l}\simeq1,\qquad
 \|F_{0,0}\|_{\dot H^{l+1}}\simeq R^{l-3/2},\qquad
 R^{-1/2}\|\partial_x q\|_2\lesssim
 R^{l-3/2}(\delta/R)^{l-1}.
$$
This separates the high term in the second bound.

Conversely take fixed smooth compact height equal to $(x^1)^2$ on
a cube with $1<x^1<2$ and zero velocity. On a smaller cube there
are $\simeq R^{-3}$ centers with $F_{i,0}=R\chi(z)(z^1)^2$ and
$|p_i|,|h_i|\gtrsim1$ for small $R$. The extension sum therefore
costs at least $cR^{-1/2}$ and the sample sums at least $cR^{-3/2}$.
The high frequency tails of these fixed data decay faster than
any power. These tests explain why the uniform smallness bound
and the summation bound have different powers of $R$.
