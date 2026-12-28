# L8-03 · Independent review and an exact order-four test

24 December 2026 · [Card](L8.md) · [Commutation](L8-01-commutation.md)
· [Energy](L8-02-energy.md) · [Synthesis](L8-04-result.md)

**Verdicts.** I get (L8.1)–(L8.4) at $m=2,3$.
The pointwise (L8.1) fails already at $m=4$ by (R8) below.
The full mixed sum in L8-04 (5) repairs it. I get the projected
bound, mixed product and both energy estimates of L8-04 (1)–(2)
at all stated orders with one slope threshold. The time power
is attained even at fixed small input size. Both continuation
arguments require the stated local theory.

I derived the commutator, inverse-gradient costs and slice sum
before reading the three drafts. I then checked their homogeneous
inverse, transfer, examples and continuation separately.

## The signed trace

Use the setting of L8 on the unchanged slices of $y=C_p X$,
renamed $(t,x)$. Fix $|p|\le A_1$, $Q_p\ge q_1>0$,
$Q(p+C_p^Tq)\ge Q_p/2$, $q=dF\in C(J,H^\infty)$ on a smooth
exact graph, $0<|J|\le1$, $J$ closed. Assume
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ for
$2/3\le\gamma\le3/4$. Use one-sided derivatives at either face.
For each closed $K\subseteq J$ of length $h>0$ take
$\mathcal I(K)=\int_K B^2dt\le1$ for the dispersive estimates,
$B^2=\sum_{l\ge0}\mu_l\|P_l q\|_\infty^2$. Constants allow the
plane bounds, fixed cutoffs, observation profiles and indicated
fixed orders. Use $dt,dx$ and positive component norms. Write
$H=H_q$, $\Theta=a_q\partial q$, $V_j=\mathbf D^{j-1}\Theta$
with ordered derivatives, $W=V_{m-1}$, and use the full L0
frame in $w,G$ of the card.

For a list $I$ write $I[v\mapsto\rho]$ for replacement of slot $v$.
In the KRS convention $(R_{\mu\nu}Z)_I
=-\sum_v\mathbf R^\rho{}_{i_v\mu\nu}Z_{I[v\mapsto\rho]}$
is the difference of the two derivative orders. By Codazzi
and minimality $\mathbf D\Theta$ is symmetric and trace free. So
$$
 \square_{\mathbf g}\Theta_{\alpha\beta}
   =H^{\rho\nu}(R_{\rho\alpha}\Theta)_{\nu\beta}
   =-(\Theta H\Theta H\Theta)_{\alpha\beta}
       +(\Theta H\Theta H\Theta)_{\alpha\beta}
       -\mathcal V\Theta_{\alpha\beta},
 \qquad \mathcal V=\Theta^{\rho\nu}\Theta_{\rho\nu}.
$$
The first slot gives $\mathbf{Ric}^\sigma{}_\alpha
\Theta_{\sigma\beta}$ and the second gives the last two
terms by the two Gauss products. Commuting first inside the
trace then outside gives
$$
 \begin{aligned}
 (\square_{\mathbf g}\mathbf D Z)_{\alpha I}
  -(\mathbf D_\alpha\square_{\mathbf g}Z)_I
 &=H^{\mu\nu}\big(\mathbf D_\mu(R_{\nu\alpha}Z)_I
                    +(R_{\mu\alpha}\mathbf D Z)_{\nu I}\big)\\
 &=\mathbf{Ric}^\rho{}_\alpha\mathbf D_\rho Z_I
  -\sum_v\left[(\mathbf D^\nu\mathbf R^\rho{}_{i_v\nu\alpha})
                       Z_{I[v\mapsto\rho]}
      +2\mathbf R^\rho{}_{i_v\nu\alpha}
         \mathbf D^\nu Z_{I[v\mapsto\rho]}\right].
 \end{aligned}                                                     \tag{R1}
$$
The first term in the second line acts on the derivative slot.
With $S=\mathbf D\Theta$,
$\mathbf D^\nu\mathbf R^\rho{}_{\beta\nu\alpha}
=\Theta^{\rho\nu}S_{\nu\beta\alpha}
 -\Theta_\beta{}^\nu S_\nu{}^\rho{}_\alpha$.
Exchanging $\mathbf D_\nu\mathbf D_\alpha\Theta_{\beta\delta}$
for $\mathbf D_\alpha\mathbf D_\beta\Theta_{\nu\delta}$
would drop $(R_{\nu\alpha}\Theta)_{\beta\delta}$.

In $\mathcal L G$ the tensor terms are $\square_{\mathbf g}W$
and $R_{\mu\nu}W$ evaluated on the frame. The other terms
replace one column by $\mathbf D_\alpha e_a$ and cost
$C_m B^2|G|$ by (G10), also at $\alpha=0$. Induction in
(R1) produces only contractions of
$\prod_{\iota=1}^3\mathbf D^{i_\iota}\Theta$ with
$\sum i_\iota=m-2$. At $m=2,3$ this proves (L8.1).
For the time tilt in [L8-01 (A12)](L8-01-commutation.md)
the contributions to $(\square_{\mathbf g} S)_{101}$
are $(-2,-1,-4,-4)c^3d$ in order of differentiated
$\square_{\mathbf g}\Theta$, Ricci, differentiated curvature and
twice the undifferentiated curvature. Each slot in the displayed
curl contributes $c^3d$. Dropping the derivative slot changes both.

## Inverting the spatial gradient

For $\partial_i w=G_i+C_i w$ all $m$ slots carry
$e^{-1}\mathbf D_i e$. With $d_l=\|P_l q\|_\infty$,
[L0-01 (G2)–(G3), (G7)–(G10)](L0-01-geometry.md) give
$$
 \|C_\alpha\|_\infty\lesssim_m B^2,\qquad
 \|C_\alpha\|_3\lesssim_m
      \sum_l d_l\sup_k\|\partial_\alpha\mathsf S_k q\|_3
 \lesssim_m E^2.                                                   \tag{R2}
$$
Each forcing term in (G7) carries one $q_l$, the ordered products
are bounded and (G9) is linear in the unnormalized covariant
derivative. For time use $\|\partial_t q\|_3\lesssim\|\partial_x q\|_3$
from the solved equation before projection. The coordinate proof
at [L6-04 (18)](L6-04-result.md) with
$\|\mathbf\Gamma_i\|_3\lesssim (|p|+E)E$ suffices for $O_m(E)$.

The inequality $\|w\|_6\lesssim \|G\|_2+C_m E^2\|w\|_6$
allows direct absorption at $m=2,3$. Here is a separate argument
at every fixed order on one slope ball. For $f=|w|$,
$|\partial_x f|\le |G|+b_* f$ with
$b_*=\sum_i |C_i|$ in an operator norm.
Divide $[0,\infty]$ by quantiles of the image of $b_*^3dx$
under $f$ at multiples of $\delta^3$. Include zero and infinity,
discarding duplicate levels. Each open strip $t_i<f<t_{i+1}$
has mass at most $\delta^3$. There are at most
$1+\delta^{-3}\|b_*\|_3^3$ strips. For
$v_i=(\min(f,t_{i+1})-t_i)_+$ the gradient vanishes off that
open strip almost everywhere, including on level sets. The
truncations are in $H^1$ by smooth finite-energy regularity.
The slice inequality after [M0-09 (2)](M0-09-result.md) gives
$$
 \|v_i\|_6\le C\|G\|_2+C\delta(\|v_i\|_6+\|\min(f,t_i)\|_6).
$$
Fix $C\delta<1/2$, then iterate. Thus $\|w(t)\|_6\lesssim_m
\|G(t)\|_2$ using only (R2) and a fixed slope threshold.

Let $\lambda=\mu_j=2^j$, $Y(a)=L^{1/a}_K L^z_x$,
$1/z=1/2-a$, $L_j(a)=h^{a/3}\min(1,(\lambda h)^{2a/3})
\lambda^{7a/3}$ and $\mathcal E=\mathcal E_K(G)$.
For $a\in\{11/28,12/28,13/28\}$,
[L7-04 (3)–(6)](L7-04-result.md)
gives $\|P_jG\|_{Y(a)}\lesssim_m L_j(a)\mathcal E$.
The count at $\sigma=1/2$ is $O(1+(\lambda h)^{1/3})$
for $j\ge1$. Both signs use the same cuts and only the
observations of the actual one-forms are added in $1/a$ powers.
All curls enter $\mathcal E$.

At $j\ge1$ invert on $P_j\partial_i w$ by the smooth annular
restriction of $-\mathrm i \xi_i/|\xi|^2$, summed in $i$.
The output from $C_i w$ costs at most
$$
 C_m\lambda^{3a-1}
         \min\{h^a,\lambda^{-a}\mathcal I(K)^a\}\mathcal E
 \lesssim_m \lambda^{-1} L_j(a)\mathcal E.                       \tag{R3}
$$
The two starting estimates in $L^z_x$ are
$\lambda^{3a-1}$ in $L^\infty_K$ from $L^2_x$ and
$\lambda^{3a-2}\mathcal I(K)$ in $L^1_K$ from $L^6_x$, per unit
energy. Use the first alone at $\lambda h\le1$ and interpolate
at longer lengths. The first alone then loses
$(\lambda h)^{2a/3}$. The whole product is projected, retaining
arbitrary high inputs. At $j=0$ apply Bernstein from $L^6$
since $z>6$ and $L_0(a)=h^a$. This proves (L8.2).

For spatial inputs $j,l,k$ of $\Theta,\Theta,w$ put
$c_j=\mu_j^\gamma D_j(K)$ as in L7. Use L7 for the first two
factors, (L8.2) for the third. Shifting $1/28$ from a largest
index to a smallest in $(2/7,2/7,3/7)$ gives exactly
$2^{-(\max-\min)/12}$ in the product, fixing ties and
making no shift for three equal indices. The time reciprocals
sum to one and spatial reciprocals to $1/2$. For each of
the first two inputs $a\ge1/4$, hence
$\mu_j^{2/3-\gamma}\min(1,(\mu_j h)^{2a/3})
\le h^{\gamma-2/3}$. Summing in $k$ therefore costs at most
$$
 C_m h^{2\gamma-1}
 (1+|j-l|)2^{-|j-l|/12} c_j c_l\mathcal E.
$$
Young and $\|c\|_{\ell^2}\lesssim H_\gamma(K)$ give (L8.3)
by absolute summation, as in [M0-09 (3)](M0-09-result.md).
Each supremum in the input square sum remains inside it.
Smooth convergence identifies the product, $|W|\lesssim_m|w|$,
with no restriction on its output, including the ball.

## Higher orders and the common threshold

Write $D_m=\|\partial_x^m q\|_2$ with all ordered spatial
derivatives. Apply $\partial_t q=\mathsf A^i(q)\partial_i q$
from (G2), including both $H^{0i}$ terms, before taking norms.
By induction any entry of $V_m$ is a sum of bounded coefficients
times products of spatial slope derivatives of positive orders
$s_i$ summing to $m$. Connections insert one differentiated
factor. With only the last slot allowed to be temporal the
linear term is $a_q\partial_x^m q$. The two-factor remainders
carry $O_m(|p|+|q|)$, from $U_q$ in the connection or in
$\partial\log a_q=-U_q^\rho\partial q_\rho$. As a check,
take a spatial tilt $\ell=\ell_1 dx^1$, $F=f(x^1)$ locally
on the initial slice with $F_t=0$ there and $f'=0$ at the
point. Since $\partial_1 U^1=(a_q^2-\ell_1^2)f''$ there,
$$
 \begin{aligned}
 (V_2)_{111}/a_q&=f'''-3\ell_1(f'')^2,\\
 (V_3)_{1111}/a_q&=f''''-10\ell_1 f''f'''
                          +(15\ell_1^2-3/Q_p)(f'')^3 .
 \end{aligned}
$$
This checks the linear tilt terms of L8-01 (A9) on compatible
jets. The local null check of L8-02 has no $-3/Q_p$ term,
since there $H_q(du,du)=0$.

Hölder with exponents $2m/s_i$ gives the upper bound
$\|V_m\|_2\lesssim_m D_m$ by the integration by parts in
[L8-01 (A11)](L8-01-commutation.md). For $Z_j=\|\partial_x^j q\|_{2m/j}$
the two neighboring reciprocals sum to $j/m$, as required
for $Z_j^2\le C_m Z_{j-1}Z_{j+1}$. The first unsupported
inference in a direct extension of the absorption there would
be $C_m E<1/2$ simultaneously in $m$.

I checked the uniform converse of [L8-02 (E7)–(E9)](L8-02-energy.md)
and [L8-04 (8)–(9)](L8-04-result.md) as follows. Normalize
$D_m=1$ by dilation on the slice when nonzero. The quantities
$\|q\|_\infty$, $\|q\|_{\dot H^{3/2}}$ and
$\sup_x\int |x-y|^{-2}|\partial_y q|\,dy$ are invariant.
The last is bounded on the original slice from $L^{10/3}$
inside radius one and $L^2$ outside. The two kernel powers
are $20/7<3$ and $4>3$. Bernstein costs $8/5$ slope derivatives
for the inside estimate with summation gap at least $1/15$.

For $j<m$, $p_j=2m/j$, $\beta_j=(2m-1/2)/j$,
the Bernstein order $3/2+j(1-3/(2m-1/2))$ is strictly
between $3/2$ and $m$. Thus $\|V_j\|_{\beta_j}\lesssim_m1$
by summing homogeneous annuli on the two sides of one and
applying Hölder. At every center at least half the rays have
bounded integral of $|\partial_x q|$ by polar coordinates.
Integrating $\partial_\omega V_j$ backwards there costs a
bounded exponential from the connection and the integral of
$|V_{j+1}|$. Averaging the far value over radii $[R,2R]$ and
these directions gives kernels bounded by $C_m R^{-3}$ and
$C_m |x|^{-2}$ on the ball of radius $2R$. Young yields
$$
 \|V_j\|_{p_j}\lesssim_m
 R^{-3(1/\beta_j-1/p_j)}
       +R^{1-3/(2m)}\|V_{j+1}\|_{p_{j+1}},\qquad p_m=2.           \tag{R4}
$$
The second kernel uses exponent $2m/(2m-1)<3/2$. If
$\|V_m\|_2\to0$, descend at fixed $R$ taking the upper limit
first and then $R\to\infty$ at each step. All these norms
tend to zero. Differentiating
$\partial_i q=a_q^{-1}(V_1)_{i\,\cdot}$ gives only products
of $V_j$ of total order $m$ since each connection or differentiated
coefficient inserts $V_1$. Hölder forces $1=D_m\to0$.
Hence $D_m\simeq_m\|G\|_2$ on a single slope ball. No
spacetime estimate is applied to the rescaled data.

### A direct slice sum

Use homogeneous differences $\dot P_l$ of $\chi$ for
$l\in\mathbb Z$, $\dot q_l=\dot P_lq$, $d_l=\|\dot q_l\|_\infty$
in this section, and $x_l=\mu_l^{1/2}d_l$. Then
$\sum d_l\lesssim E$, $\sum x_l^2\lesssim B^2$ and
$\sum_l\sup_K d_l\lesssim H_\gamma(K)$. For $l\ge1$ these
follow from (G3) and the definitions. For $l\le0$ the
ordinary blocks $0,1$ suffice. Use $\mu_l^{3/2}$ on $L^2$
for the absolute sum and the $L^1$ kernel on $L^\infty$
for the square sum.

Expand a cubic $\prod_{\iota=1}^3 V_{r_\iota}$ with
$\sum r_\iota=m+1$, all $r_\iota\ge1$. Each pure product
has $d\ge3$ inputs of positive derivative orders $s_i$
summing to $m+1$. Sort the indices $k\ge l\ge n\ge\cdots$
and keep one derivative on each of $l,n$. Moving all other
powers to $k$ bounds the multiplier cost from Bernstein
by $\mu_k^{m-1}\mu_l\mu_n$ even below one.
Put the first input in spatial $L^2$ and sum all inputs
past the third by the absolute slope bound. The $L^2$ cost
on a slice is at most
$$
 C_m D_m\sum_{k\in\mathbb Z}
       \left(\sum_{l\le k}2^{-(k-l)/2}x_l\right)^2
 \lesssim_m D_m B^2 .                                             \tag{R5}
$$
The one-sided kernel is summable. Tied maxima, cancellation
to low output and multiple frequency bursts are included.
This also checks the independent pointwise split in L8-02 (E5).
Its choice $d_*=1/(d-1)$ has $d_*\le1/2$ and total Sobolev
order $m+1-(d-1)d_*=m$.

### Independent transfer of the time power

For an alternative check of L8-04 (12)–(15), start one derivative
higher, from
$\partial_x^m q=A(q,e)G+\sum_s A_s(q)R_s$, using the spatial
rows and bounded frame inversion. Here $R_s$ is a pure product
of at least two differentiated slopes of total order $m$.
From (G6) and smooth normalization every coefficient satisfies
$|\Delta_y A|\lesssim_m\min(1,|y|^{1/2}B)$, where $\Delta_y$
is a spatial difference. Indeed
$\sum_l\min(1,\mu_l|y|)\|P_l q\|_\infty\lesssim |y|^{1/2}B$
over ordinary blocks by Cauchy–Schwarz, and differences of
$U_{\mathsf S_lq}$ carry a summable $\|P_l q\|_\infty$.
For $j\ge1$ kernel Young from $L^2$ in reciprocal exponent
$1-a$ gives
$$
 \|[P_j,A]f\|_z\lesssim_m
    \lambda^{3a}\min(1,\lambda^{-1/2}B)\|f\|_2.                  \tag{R6}
$$
This avoids applying Bernstein to an unlocalized commutator.
Here $\|G\|_2+\|R_s\|_2\lesssim_m D_m$. The same bound in
(R6) with $D_m$ holds for $P_jR_s$. First use Bernstein on
$\|P_j R_s\|_2\lesssim_m D_m$. For the gain, the maximum input
$\mu_k$ must be at least $c_m\lambda$ by support of the pure
product. Place that block in $L^2$ and use one of the others
in $\sum_{l\le k}(\mu_l/\mu_k)d_l\lesssim\mu_k^{-1/2}B$.
Further factors sum by $\sum d_l\lesssim E$, and
$\sum_{\mu_k\ge c_m\lambda}\mu_k^{-1/2}\lesssim_m\lambda^{-1/2}$.

The time norm of $\min(1,\lambda^{-1/2}B)$ in $L^{1/a}_K$
costs at most $\min(h^a,\lambda^{-a}\mathcal I(K)^a)$
since $1/a>2$. The remaining $A P_jG$ uses L7.
Inverting the projected spatial derivatives now gives
$\mu_j^{m-1}\|\dot q_j\|_{Y(a)}
\lesssim_m \mu_j^{-1}L_j(a)\mathcal E$.
At $j\le0$ the same formula follows from Bernstein with
$\|\dot q_j\|_2\lesssim_m\mu_j^{-m} D_m$.
The inhomogeneous ball of $\partial_x^{m-1}q$ uses Sobolev
from $D_m$. Replacing that derivative by the undifferentiated
ball fails on the compatible profiles after L8-02 (E18).

Use this third-input bound on the largest index of (R5).
The next two inputs $\mu_j\dot q_j$ use L7 as for $\Theta$.
At $j\le0$ the cost is $C h^{a_i}\mu_j^{1+3a_i}(b_0+b_1)$,
so extend $c_j$ there by $\mu_j^{1+\gamma}(b_0+b_1)$.
The kernel following (R3) sums unchanged on $\mathbb Z$.
The other inputs cost $\sum_l\sup_K d_l\lesssim H_\gamma(K)
\lesssim E$ by [L2-04 (1)](L2-04-result.md).
This verifies the full second line of L8-04 (1). The bound
for each finite truncation is uniform and differentiated
partial sums converge by smoothness and the geometric low tails.

## Current and the two absorptions

For $Y=e_0$, $T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$,
take $S[G]=G\otimes G-\mathbf g H(G,G)/2$ per one-form and
$\mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta$.
The face density is $\varrho_q\mathfrak j^0 dx
=S[G]\!(T,Y)d\mu_g\simeq |G|^2 dx$ by [L1-01 (C1)–(C5)](L1-01-current.md).
The divergence uses $dV_{\mathbf g}=\varrho_q dt\,dx=n\,dt\,d\mu_g$
and includes $-G^\alpha Y^\beta(dG)_{\alpha\beta}$.
The spatial cutoff error vanishes by the given smooth bounds.
For the sum $\mathcal F$ of the positive face energies, (R5)
and the homogeneous inverse give
$$
 |\mathcal F'|\lesssim_m B^2\mathcal F+
      \sqrt{\mathcal F}\|\mathcal LG\|_2\lesssim_m B^2\mathcal F .
$$
Gronwall from any $s_0\in K$ and integration of the source
give $\mathcal E\lesssim_m e^{C_m\mathcal I(K)}D_m(s_0)$.
The same current on the Codazzi columns gives order one using
(C6) and (G2). Use (C10) for the $L^2$ slope at all orders.
This proves (L8.4) on $J$ with $\mathcal I(J)\le1$ and retains
the exponential for arbitrary finite mass.

Alternatively on a piece $I$ with $|I|+\mathcal I(I)\le\tau_m$
the coefficient multiplying $\|\mathcal LG\|_{L^1_I L^2_x}$
after substituting the current into the mixed source bound
is at most $C_m(\tau_m+\tau_m^{1/3}E^2)$ by L2.
Choose $\tau_m$ for this to be at most $1/2$.
At most $2+(h+\mathcal I(K))/\tau_m$ pieces common to all
frequencies suffice in the two directions. This verifies
absorption without an order-dependent slope threshold.

## Exact concentration and a false strengthening

Here is an independent construction for the tests. Take any
admissible plane, and a real flat wave $f$ with Schwartz Cauchy
data supported in Fourier space in $|\xi|\le R$. Use amplitude
$\alpha$ on both data. In (G2) the constant matrices are
symmetric and the remaining terms of degree $s\ge2$ in slopes
counting the differentiated factor have total coefficient size
at most $C^s$ by expansion of rational functions. Write
$q_\alpha=\sum_{k\ge1}\alpha^k v_k$, $v_1=df$, and solve each
higher coefficient by the constant propagator with zero data
and the degree-$k$ forcing already determined. With
$\|v\|_*=(2\pi)^{-3/2}\|\widehat v\|_1+\|v\|_2$, convolution,
unitarity at each $\xi$ and support addition give
$$
 \operatorname{supp}\widehat v_k\subset\{|\xi|\le kR\},
 \qquad
 \|v_k(t)\|_*\le D A^{k-1}(1+t)^k k^{-2}
                  \quad(0\le t\le1).
$$
Take $D\ge1+\|df(0)\|_*$. The derivative costs $kR$,
$\int_0^t(1+s)^k ds\le2(1+t)^k/(k+1)$, and the $s$-fold
convolution of $(k^{-2})_{k\ge1}$ costs $C_*^{s-1}k^{-2}$
by splitting the two-part sum at half. Thus the induction ratio
is bounded by $2R\sum_{s\ge2} C^s(C_*D/A)^{s-1}<1$
for $A$ large. At sufficiently small $|\alpha|$, support
and geometric convergence give
$q_\alpha=\alpha\,df+O(\alpha^2)$ in every fixed $C_t H^r_x$.
Termwise integration gives (G2), which also gives the differentiated
expansions. The spatial equations preserve exactness on integrating
the time component. These smooth graphs have $Q\ge Q_p/2$.
This verifies the required special construction independently
of a general restart theorem.

### Fixed small size

Use the two opposite frequency patches and zero velocity of
[L8-02, concentrated exact graphs](L8-02-energy.md).
A nonnegative even smooth displacement transform there gives
nonzero even $\partial_1$ derivatives at zero. Each odd derivative
is nonzero sufficiently near zero along that axis by the next
even derivative. The same test works after projection at the
unit annular symbol, positive on both patches. For dyadic
$\lambda=2^j\to\infty$ set
$$
 \alpha=\eta\lambda^{1/2-\gamma},\qquad
 q(t,x)=q_\alpha(\lambda t,\lambda x),\qquad
 K=J=[0,1/\lambda]
$$
with fixed small $\eta>0$. The perturbation height scales by
$\lambda^{-1}$, preserving the equation. Uniformly in time,
$$
 \|P_lq\|_\infty\lesssim\alpha
   \min\{(\mu_l/\lambda)^{3/2},(\mu_l/\lambda)^{-5/2}\}.
$$
Use the unscaled $L^2$ and $H^4$ bounds and Bernstein.
Thus $\mathcal I(K)\lesssim\alpha^2$ and
$e=I_4+O(\alpha)$ by (G6) and normalization. Scaling and L2
give $E\simeq H_\gamma(K)\simeq\eta$. In the variables
$(\lambda t,\lambda x)$, $V_r/(\alpha\lambda^r)$ converges
to $Q_p^{-1/2}\partial^{r+1} f$ in $C_t(L^2_x\cap L^\infty_x)$
at each fixed order. The frame convergence suffices for these
same norms. The lower bounds persist on an open set in the
scaled variables. Using (R5) for the integrated source yields
$$
 \begin{aligned}
 \mathcal E&\simeq_m\alpha\lambda^{m-3/2},\\
 \|P_jw\|_{Y(a)}&\simeq_m\alpha\lambda^{m-5/2+2a},\\
 \Big\|\prod_{i=1}^3 |V_{r_i}|\Big\|_{L^1_K L^2_x}
  &\simeq_m\alpha^3\lambda^{m-3/2}
   \simeq_m h^{2\gamma-1}H_\gamma(K)^2\mathcal E,
 \qquad r_i\ge1,\quad \sum r_i=m+1 .                              \tag{R7}
 \end{aligned}
$$
The profile is fixed here. The product lower bound uses spatial
components with repeated first index on the common open set.
Thus the mixed power is attained, including at $\gamma=2/3$
under the mass hypothesis. This test imposes no weighted trace
smallness at equality. It gives no obstruction to the unweighted
mass estimate on longer intervals.

### A counterexample to (L8.1) at order four

Choose real even bandlimited Schwartz $\psi=1+O(|x|^4)$ at zero.
For instance take $(4\psi_0(x)-\psi_0(2x))/3$ for an even such
profile $\psi_0$ with value one. Now use the unscaled construction
with both displacement and velocity of $f$ equal to
$(x^1)^2\psi(x)/2$. The first four differentiated slope orders
at $t=x=0$ satisfy, with $r=Q_p^{-1/2}\alpha$,
$$
 \Theta_{00}=\Theta_{11}=r+O(\alpha^2),\qquad
 S_{000}=S_{011}=r+O(\alpha^2),\qquad
 V_3,V_4=O(\alpha^2).
$$
All other entries of the first two arrays up to permutation
are $O(\alpha^2)$. Indeed the flat equation replaces pairs of
time derivatives by $\Delta$. Fourth and fifth height derivatives
at zero vanish for this linear wave. The full nonlinear slope is
zero at the point. Take a fixed interval $[0,1]$ and let
$\alpha\downarrow0$, so $E+B(0)\lesssim\alpha$ and
$\mathcal I\lesssim\alpha^2$.

With the leading entries of $\Theta,S$ denoted by $r,z$
respectively, the cubic $(\square_{\mathbf g} S)_{000}$
from (R1) is $(-6-1+0-4)r^2 z$ to leading order.
The differentiated curvature term vanishes at this order since
$\Theta_{\rho0}$ selects $\rho=0$ and
$\mathbf D^\nu\mathbf R^0{}_{0\nu0}=0$ at the point.
When differentiating this cubic in direction zero,
$\mathbf D_0\Theta$ replaces the diagonal pattern $r$ by $z$,
and $\mathbf D_0 S=O(\alpha^2)$. In (R1) with $Z=S$
the terms with $\mathbf D S$ cost $O(\alpha^4)$.
The differentiated curvature again has zero leading contraction
since $S_{\rho00}$ selects $\rho=0$. Thus the term found in
L8-01 at the level of jets persists on exact graphs.
At $m=4$, $W=V_3$, $G$ contracts $V_4$, $e=I_4+O(\alpha)$,
so at the origin
$$
 \mathbf D^\nu G_{(0,0,0,0),\nu}
     =-22r^3+O(\alpha^4),\qquad
 B^2 |G|+|\Theta|^2 |W|=O(\alpha^4).                             \tag{R8}
$$
The frame errors are $O(\alpha^4)$ by (G10). For arbitrarily
small positive $\alpha$ this violates any uniform pointwise
extension with only the extreme orders. Continuity also gives
failure near the point. Retaining the mixed term
$|\Theta||\mathbf D\Theta|^2$ restores the cubic size, and
(R5) integrates it.

## Continuation boundary

For $2/3<\gamma\le3/4$ L7 gives the needed $E$, mass and
$Q\ge3Q_p/4$ on each existing one-sided closed interval through
the data face of length at most one, from small
$\|q(t_0)\|_{H^{1+\gamma}}$ with gap-dependent threshold.
At $\gamma=2/3$ the data implication uses the additional small
$\ell^6$ norm of $\sqrt{1+l}\,\mu_l^{5/3}\|P_lq(t_0)\|_2$.
In either case the $H^3$ estimate permits continuation to
normalized time one in both directions if smooth local theory
gives a restart time uniform for a bounded slope $H^3$ norm and
fixed margin with uniqueness on overlaps. The restart time in
this argument can depend on the individual smooth datum.

Even existence at each smooth compatible trace suffices to
extend any given branch. At a putative end at distance at most
one, every $H^m$ bound holds on the whole open side. By (G2)
$\partial_tq$ is bounded in each $H^r$ using finitely many
higher orders. This yields a common strong smooth slope trace
with vanishing spatial curl. Recover the height by integrating
the time component and glue a solution from the limiting trace,
matching every time derivative by (G2). Smooth uniqueness would
give a canonical branch. These are conditional implications in
the original foliation.

The first missing input for this argument is existence at a
general smooth trace. A falsifiable construction test from
L8-04 is a closed regularized system with
$$
 \sup_{|t-t_0|\le c/(1+\|q(t_0)\|_{H^3})}
     \|v_R(t)\|_{H^3}\lesssim \|q(t_0)\|_{H^3}
$$
uniform in the truncation $R$, followed by passage to the exact
equation. The special Fourier series above uses a data-dependent
band radius. Neither localized comparison, rough uniqueness nor
continuous dependence is inferred.

## Files checked

Versions are SHA-256 prefixes. The calculations use the local
reviewed estimates and graph conventions. No external theorem
on the Cauchy problem is used.

| File | Locator | Version |
|---|---|---|
| [Card](L8.md) | Setting, A–C and extension | 01B82C2B63A6 |
| [Conventions](../notes/notation.md) | Chart, frame, measures, blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Graph, slice, and curvature | CC6E497A2751 |
| [Frame](L0-01-geometry.md) | (G1)–(G10) | C4F7A45D3F07 |
| [Current](L1-01-current.md) | (C1)–(C6), (C8)–(C10) | 5E965E162F25 |
| [Propagation](L2-04-result.md) | (1) | D13B131FD99B |
| [Observation](L6-04-result.md) | (1)–(2), (18) | 314073B00788 |
| [Count](L7-04-result.md) | (1), (3)–(8) | 8BC8E2A85622 |
| [Product](M0-09-result.md) | (2)–(3), slice inequality | 7400816B4E6F |
| [Commutation draft](L8-01-commutation.md) | (A1)–(A12), first mixed cubic | 8179C5EBB63D |
| [Energy draft](L8-02-energy.md) | (E1)–(E18), concentration and restart | 413ECB262857 |
| [Synthesis](L8-04-result.md) | (1)–(18), conditional continuation | 0100205AC34C |
