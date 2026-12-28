# L34-03 · Independent audit of the lattice estimates

26 December 2026 · [Card](L34.md) · [Calculation reviewed](L34-01-cells.md)

I derived the sampling, dilation and exponent tests from the card
before reading the calculation. The verdicts concern its frozen
version below.

| Assertion | Verdict |
|---|---|
| (L34.1), (L34.2), (2)–(6) and the localized height | Supported, including compatible differences at a common scale |
| (1), (8) and their sharpness | Supported for every integer $0\le h\le k$ |
| Control of $(Z(E_i))_i$ in $\ell^p$ for $0<p<6$ | False even with zero samples, by (9) |
| Plane family, launch and (7) | Supported with the L31 threshold. The mass of a patched solution also needs the synthesis step below |
| Cap bound and flat test | Supported as spatial estimates. The growing upper bound gives no spacetime counterexample |

## Sampling and the two sums

Use real data in $H^{a+1}\times H^a(\mathbb R^3)$, $a\ge5/3$
finite, $G=(\phi_1,\partial_z\phi_0)$, $r=\min(a,7/4)$,
$\rho=r-3/2$ and $R=2^{-k}\le1/2$. Use $A_r$ and $Z_h$ from
L33 eq:loc-norm, positive component norms with $dz$ or $dy$
and counting measure on $i\in\mathbb Z^3$.
Set $V(y)=G(Ry)$, $H(y)=R^{-1}\phi_0(Ry)$, $p_i=V(i)$.
For the fixed cutoff $\eta$ of (2) write
$$
 H_i(y)=H(i+y)-H(i)-p_{i,\rm sp}\cdot y,\qquad
 E_i=(\eta(V_{\rm vel}(i+y)-p_{i,0}),\partial_y(\eta H_i)),
$$
where $V_{\rm vel}$ means the velocity component. Below use
$V^{[n]}=P_n V$, $H^{[n]}=P_n H$ for input blocks and $P_l$
for output. Thus $\partial_y H^{[n]}=V^{[n]}_{\rm sp}$.
The subtracted spatial linear function is essential to the
smallness estimate. All slope expressions are linear in $G$.

For Fourier support in $|\xi|\le2\mu_n$, $\mu_n=2^n$, one has
$$
 \left\|\left(\sup_{|y|\le8}|f(i+y)|\right)_i\right\|_{\ell^p}
 \lesssim \mu_n^{3/p}\|f\|_{L^p},\qquad 2\le p\le\infty .       \tag{R1}
$$
Indeed reproduce with a Schwartz kernel at scale $\mu_n^{-1}$
and apply Hölder against its absolute value. For finite $p$ the
sum over $i$ of the kernel suprema at each input $z$ is bounded
by $C\mu_n^3\sum_i(1+(|z-i|-8)_+)^{-5}\lesssim\mu_n^3$.
The case $p=\infty$ is immediate.

Take $b=r,a$ and an integer $m>b$, with $m=2$ at $b=r$.
For $n>0$, $\|H^{[n]}\|_2\le 2\mu_n^{-1}\|V^{[n]}\|_2$
by the inner radius. The products before point subtraction
are translates of these two fields times fixed cutoff profiles.
Their $\ell_i^2 L^2_y$ cost through derivative order $v=0,m$
is $C_m\mu_n^v\|V^{[n]}\|_2$ by bounded overlap. Every
subtracted sample multiplies a fixed smooth profile, so (R1)
costs $C_m\mu_n^{3/2}\|V^{[n]}\|_2$ through order $m$.
For $n=0$ integrate the spatial slope on $[i,i+y]$ instead
of inverting the gradient. Apply (R1) also to its derivatives
through order $m$. In particular no $L^2$ norm of $H$ is needed.

With $d_l^b(U)=\mu_l^b\|P_l U\|_2$, projection of this calculation
gives
$$
 \|(d_l^b(E_i^{[n]}))_i\|_2\lesssim_m
 \left(2^{-b(n-l)_+-(m-b)(l-n)_+}
      +2^{-(m-b)l-(b-3/2)n}\right)d_n^b(V).                    \tag{R2}
$$
Use undifferentiated products for $l\le n$, annular inversion
above $n$, and $m$ derivatives for the smooth sample profiles
whenever $l>0$. This implies (3), including the ball $l=0$.
The sample row for $p_i$ costs $2^{-(b-3/2)n}d_n^b(V)$.
The same row bounds the undifferentiated $\eta H_i^{[n]}$,
whose gradient is already in (R2).

Put $w_j=\sqrt{1+j}$. Both the kernel in (3) and its product
with $w_{|l-n|}$ are summable in the index difference.
The sample row is in $\ell^2\cap\ell^{6/5}$. Apply convolution
first with output $\ell_l^2$, then at $r=5/3$ with output
$\ell_l^6$ and $w_{h+l}/w_{h+n}\le w_{|l-n|}$. The exact
dilation sends the ball to $\mathsf S_k G$ with factor $R^{-3/2}$
in $L^2$, and gives $d_n^b(V)=R^{b-3/2}d_{k+n}^b(G)$ for $n>0$.
Consequently, for $D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$,
$$
 \begin{aligned}
 \|(p_i)_i\|_2+\|(\|E_i\|_{H^b}+\|\eta H_i\|_{H^{b+1}})_i\|_2
    &\lesssim_b R^{b-3/2}D_b,\\
 w_h\|(p_i)_i\|_2+T_h
    &\lesssim w_h R^{-3/2}\|G\|_2+R^{1/6}Z(G),\\
 T_h&=\|(w_{h+l}\|(d_l^{5/3}(E_i))_i\|_2)_l\|_6 .
 \end{aligned}                                                   \tag{R3}
$$
The weighted line uses $h\le k$. The Sobolev equivalence uses
bounded overlap and sum one of the blocks. The slope series
converges uniformly by $r>3/2$. The integral formula for the
height difference identifies the limit in every cell. For fixed
$R$ the spatial tails in (R3) vanish by dominated convergence.
The difference bounds make this uniform on a convergent sequence
in the corresponding data norm. They concern the physical traces
before changing planes.

## Centering, low scales and sharpness

For $j\le k$ put $d=k-j$ and let $U_{i,j}$ be the centered
extension of the physical $P_j$ block. For any fixed integer
$m\ge2$, its $H^m$ norm is controlled by the local suprema of
derivatives of orders $1$ through $m$ of $(P_jG)(R\,\cdot)$.
This follows by integrating the centered slope for the height
and taking one difference for the undifferentiated slope.
The support radius in Fourier space is at most $2$ after
dilation. Apply (R1) with $n=0$ and Bernstein in physical space.
For $2\le p\le\infty$ the result is
$$
 \begin{aligned}
 \|(\|U_{i,j}\|_{H^m})_i\|_p
 &\lesssim_m 2^{-d}R^{-3/p}2^{3j(1/2-1/p)}\|P_jG\|_2\\
 &=R^\rho 2^{-(5/2-r-3/p)d}d_j^r(G).
 \end{aligned}                                                  \tag{R4}
$$
This checks (6) directly. The exponents at $\infty,2,6$ are
$1-\rho,1-r,2-r$. The first and third are positive. For the
full physical $\mathsf S_kG$ the same derivative argument at
$p=2$ gives $C_m R^{-1/2}\|\partial_z\mathsf S_kG\|_2$.

At equality $Z_h(U)\lesssim w_h\|U\|_{H^2}$ and
$w_h/w_j\le w_d$. Sum (R4) with $p=6$ by Hölder against
$w_jd_j^r(G)$. At $n>0$ the second line of (R3) needs only
$R^{1/6}Z(G)$ and $\ell_i^2$ controls $\ell_i^6$ in each
frequency. Interchanging the two sixth powers proves (1),
$$
 \left(\sum_i Z_h(E_i)^6\right)^{1/6}\lesssim R^{1/6}Z(G)
 \qquad (r=5/3,\ 0\le h\le k).
$$
Using $p=\infty$ for the low part and the high square sum
gives $\sup_i A_r(E_i)\lesssim R^\rho A_r(G)$, with $Z$ added
only at equality.

For the perturbations in $T_h$ the low part of (R4) with $p=2$
costs at most a constant times
$$
 \sum_{0\le d\le k}
 \min\left(w_h 2^{-d}R^{-3/2}\|G\|_2,\,
 R^{1/6}\frac{w_h}{w_{k-d}}2^{2d/3}w_{k-d}d_{k-d}^{5/3}(G)\right).
$$
Take $d_*=\frac34\log_2((1+k)/(1+h))$. Above or at $d_*$
sum the first entry. Below it, $d_* \le 3k/4$ and
$w_h2^{2d/3}/w_{k-d}\lesssim 2^{-2(d_*-d)/3}$.
Hölder proves (8) including $d_*=0$, namely
$$
 T_h\lesssim w_h 2^{-d_*}R^{-3/2}\|G\|_2+R^{1/6}Z(G).
$$

The following tests use zero height and small real velocities,
so $Q\ge1/2$ and the traces are compatible. Fix the size
$\delta>0$ sufficiently small for a common bound on $A_r(G)$.

* A fixed smooth plateau of value $\delta$ on $B_1$ gives
  $\gtrsim R^{-3}$ samples there. This forces the full low price
  in each line of (R3) with planes, including $w_h$.
* For (8) take $d=\lceil d_*\rceil+D$, $j=k-d$, with $D$ fixed
  large, then take $k$ large. The velocity $A f(2^j z)$ from
  the calculation, $A=\delta 2^{-\rho j}/w_j$, equals an affine
  function on the entire cutoff of each $|i|\le2^{d-1}$.
  Thus $\|P_0 E_i\|_2=A2^{-d}\|P_0(\eta y_1)\|_2>0$ there.
  A compactly supported function has a Fourier Taylor series
  of infinite radius, so vanishing on the ball would force
  $\eta y_1=0$. Hence $T_h\gtrsim w_h A2^{d/2}$, while
  $R^{1/6}Z(G)\lesssim A w_j2^{-d/6}$ by four derivatives
  above $j$ and $L^2$ below. Their ratio, high term over lower
  bound, is $O(2^{-2D/3})$. Choose $D$ after the proposed high
  term constant. This excludes any uniform $o(w_h2^{-d_*})$
  coefficient on the low term. For the unweighted estimate
  use $d=D$. The high to low ratio is $O_a(2^{-(a-1)D})$,
  proving the stated sharpness also without planes.
* In (9), $j_m=2k+m$, the bump at $Ri_m$ has physical
  $d_l^{5/3}$ at most $C\delta(c_m/w_{j_m})2^{-|l-j_m|}$
  by the same derivative split. Here
  $c_m=(1+m)^{-1/6}/\log(2+m)$. The sequences $c_m$ and
  $c_m/w_{j_m}$ lie in $\ell^6$ and $\ell^2$ respectively.
  Convolution gives convergence in both input norms uniformly
  in $k$. All samples vanish and no other bump meets the cutoff
  of $i_m$. At $l=j_m-k$ the local $d_l^{5/3}$ equals
  $c_\psi\delta R^{1/6}c_m/w_{j_m}$ exactly. The multiplier
  $\chi(\xi)-\chi(2\xi)$ equals one at $|\xi|=1$ and the real
  part of $\widehat\psi$ is positive there by the support and
  sign of $\psi$. Thus $c_\psi>0$. Since $w_l/w_{j_m}\ge2^{-1/2}$,
  this attains the power of $R$ in (1) already for one bump.
  For every $0<p<6$, $\sum_m c_m^p=\infty$. Smooth compact
  partial sums suffice to disprove a uniform bound. The infinite
  sum is locally smooth and belongs to the stated endpoint space.

The first false exchange would be to dominate $\sum_i Z(E_i)^2$
by $T_0^2$. The triangle inequality in $\ell_l^3$ goes in the
opposite direction. The examples test data norms only. They do
not assert sharpness of the final spacetime estimate.

## Launch and the conditional mass inference

Assume $Q(G)\ge q_0>0$ and $A_r(G)\le M$. Continuity gives
$|p_i|\lesssim M$, $Q(p_i)\ge q_0$ at every sample. With
$\sigma=\tau/R$ use $(t,x)=(n_{p_i}\sigma,D_{p_i}(y+\beta_{p_i}\sigma))$
in cell $i$. Here $0<c(M,q_0)\le n_{p_i}\le1$.
The normalized height datum is $(\eta H_i)\circ D_{p_i}^{-1}$.
The velocity datum before the spatial pullback is
$n_{p_i}^{-1}(E_{i,0}-\beta_{p_i}\cdot E_{i,\rm sp})$.
This gives $v_i=(C_{p_i}^{-T}E_i)\circ D_{p_i}^{-1}$,
including the spatial gradient. The bounded matrices and inverses,
$dx=\det D_{p_i}\,dy$ and bounded block shifts, also at zero,
control $A_r$, $H^a$ and $Z_h$ uniformly in the cells, with
order dependence allowed in $H^a$. Thus the threshold in
lines 181–187 meets L31 for every smaller dyadic $R$. It
uses $r,M,q_0$ and the profiles only. The margin is at least
$3q_0/4$. For the shifted block supremum L31 eq:lim-envelope
at $b=r=5/3$ with integer order two has a summable kernel
even after multiplication by $1+|l-n|$. Pass the smooth
estimate by L31 §3, take the cell square sum, then $\ell^3$
on the squared weighted blocks. This is precisely the order
available in (5) with $h=k$.

For the mass, direct Hölder on $d\xi=\varpi^2\,d\varpi\,d\omega$
costs $C\lambda^{3/2}\theta$ on a cap, and $C\theta^{-1}$ to
sum a bounded overlap cover by Cauchy–Schwarz. Both signs have
the same cost. In the flat example of lines 44–52 the factors
$\mathrm i\xi_1$ and $-\mathrm i\operatorname{sgn}\xi_1$ give
$|\xi_1|$ on both sectors. The lower bound follows since
$\cos(\tau|\xi|)$ stays positive for $|\tau|\le c/\lambda$.
The crude upper bound loses $\lambda^{4-2r}$ in squared mass
at fixed length. The example tests the spatial factor only.

The first separate inference in lines 201–205 is valid provided
the patched slope agrees on the supports of a fixed smooth
partition in $z/R$ with bounded overlap and uniformly bounded
derivatives. Indeed put $K'=K/R$ for any closed interval
$K\subset[-R/2,R/2]$ of positive length. Write the local
perturbation in $(\sigma,y)$ as $W_i=C_{p_i}^T q^{(i)}\circ C_{p_i}$.
With $P_n$ now acting in $y$, set
$$
 B_n=\mu_n^{1/2}\left(\sum_i
 \|P_n W_i\|_{L^2_{K'}L^\infty_y}^2\right)^{1/2}
     +1_{\{n=0\}}|K'|^{1/2}\|(p_i)_i\|_2 .
$$
Partition and add at input $n$ before projecting the output.
Bounded overlap gives $L^2_{K'}L^\infty$ cost $C\mu_n^{-1/2}B_n$
by $\sup_i\le\ell_i^2$, and a spatial derivative costs an
extra $C\mu_n$. Thus for physical output $j=k+l$, $l>0$, the
mass square root costs at most $C\sum_n 2^{-|l-n|/2}B_n$
by annular inversion for $l>n$ and the bounded kernel otherwise.
The time factor $R^{1/2}$ cancels $2^{k/2}$. For $0\le j\le k$
use $C2^{(j-k)/2}\sum_n\mu_n^{-1/2}B_n$ by the bounded kernel.
Both rows square sum. The same bounds on tails justify summing
the separate cell products even though projection spreads them.
Finite shifts and $dt=n_{p_i}\,d\sigma$ give
$$
 \mathcal I(P,K)\lesssim\sum_n B_n^2\lesssim
 |K'|\sum_i|p_i|^2+
 \sum_i n_{p_i}^{-1}\mathcal I(q^{(i)},n_{p_i}K').
$$
L31 applies to each indicated interval in either direction,
including crossings. Its endpoint sixth power then costs
$C|K|R^{-1}\sum_i Z(E_i)^6\lesssim |K|Z(G)^6$ by (1).
This confirms (7). Overlap agreement and the construction of
the physical graph are separate from this trace audit. No
comparison for moving planes follows from the linear difference
bound on the initial cells.

## Project versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L34.md) | (L34.1)–(L34.2), (L34.4) | 51C8AFA508FC |
| [Calculation](L34-01-cells.md) | (1)–(9), lines 28–54 and 173–205 | 970B880EBF61 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Completion](../tex/completion.tex) | §1, Lemma 1, eq:lim-small, eq:lim-mass, §2.1 eq:lim-envelope, §3 | 7E3A111AEA50 |
| [Local comparison](../tex/local.tex) | eq:loc-norm, eq:loc-chart and following paragraph | 3336B178A42D |
