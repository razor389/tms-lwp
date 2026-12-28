# L34-01 · Compatible slopes at the lattice points

26 December 2026 · [Card](L34.md) · [Conventions](../notes/notation.md)

Both (L34.1) and (L34.2) hold, also on differences. The stated
low frequency prices are sharp with the planes included.
At equality the centered perturbations alone satisfy
$$
 \left(\sum_i Z_h(E_i)^6\right)^{1/6}
      \lesssim R^{1/6}Z(G),\qquad 0\le h\le k .                 \tag{1}
$$
The exponent six on the cells is sharp. This removes the low
frequency term from the sixth power in the mass calculation.

## Norm order

Use physical $X=(\tau,z)$, real data $(\phi_0,\phi_1)\in
H^{a+1}\times H^a(\mathbb R^3)$, $G=(\phi_1,\partial_z\phi_0)$,
$Q(G)=1+|\partial_z\phi_0|^2-\phi_1^2\ge q_0>0$,
$a\ge5/3$, $r=\min(a,7/4)$, $\rho=r-3/2$, $A_r(G)\le M$.
Use L33 eq:loc-norm, including $Z$ only at equality, with
$w_j=\sqrt{1+j}$, $d_j^b(U)=2^{bj}\|P_j U\|_2$ and
$Z_h(U)=\|(w_{h+j}d_j^{5/3}(U))_{j\ge0}\|_6$ for a trace.
All norms use positive components and $dz,d\tau$ or their
specified rescalings. Put $R=2^{-k}\le1/2$ and
$D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$.

First test Hölder on a closed interval $K\subset[-R/2,R/2]$
of positive length. For $\lambda=2^j$, $j\ge1$,
unitary inversion and Cauchy–Schwarz on a cap of aperture
$\theta\le1$ cost
$(2\pi)^{-3/2}(\int_{\rm cap}\int_{\lambda/2}^{2\lambda}
\sigma^2\,d\sigma\,d\omega)^{1/2}\lesssim\lambda^{3/2}\theta$
times the cap $L^2$ norm. A bounded overlap cover has
$O(\theta^{-2})$ caps. Cauchy–Schwarz in the caps costs
$O(\theta^{-1})$, including both signs. Thus for a slope $P$
$$
 \lambda\|P_jP\|_{L^2_KL^\infty_z}^2
 \lesssim |K|\lambda^{4-2r}
       (\lambda^r\sup_K\|P_jP\|_2)^2 .
$$
Use the full ball for $j=0$. The growing power prevents
summation from $X_r$ by this argument. For instance take a flat
linear wave $\cos(\tau|D|)f$ with $\widehat f$ equal to
$-\mathrm i\lambda^{-1-r}\operatorname{sgn}(\xi_1)$ times the
$L^2$-normalized indicator of opposite sectors near
$\pm\lambda\mathbf e_1$, of aperture $\theta\ll1$ and fixed
small relative radial thickness where the symbol of $P_j$ is
at least $1/2$. Its slope has bounded $X_r$ and the projected
first spatial derivative at zero has size
$\gtrsim\lambda^{3/2-r}\theta$ for $|\tau|\le c/\lambda$
by positivity. This tests the spatial bound. The mass input
below is L31 on each actual subinterval. There is no
characteristic flux or wave representation in the trace estimate.

## One lattice estimate

Put $V(y)=G(Ry)$, $H(y)=R^{-1}\phi_0(Ry)$ and take a fixed
smooth cutoff $\eta=1$ on $B_4$ supported in $B_8$. In cell
$i\in\mathbb Z^3$ the local coordinate is $y=z/R-i$. Set
$$
 \begin{aligned}
 p_i&=V(i),\quad H_i(y)=H(i+y)-H(i)-p_{i,\rm sp}\cdot y,\\
 E_i&=\eta(V(i+\cdot)-p_i)+(0,H_i\partial_y\eta).
 \end{aligned}                                                   \tag{2}
$$
Thus $E_{i,\rm sp}=\partial_y(\eta H_i)$, the velocity is the
centered cutoff in increasing time $\tau/R$, and $p_i+E_i$
agrees with $V(i+\cdot)$ on $B_4$. For $b=r,a$ let $m>b$ be
integral, taking $m=2$ for $b=r$. Write $V_n=P_nV$ and
$E_i^{[n]}$ for (2) applied to $V_n,P_nH$. For $l,n\ge0$ we have
$$
 \begin{aligned}
 \|(V_n(i))_i\|_2&\lesssim 2^{3n/2}\|V_n\|_2,\\
 \|(d_l^b(E_i^{[n]}))_i\|_2
 &\lesssim_m 2^{-(m-b)(l-n)_+-(b-3/2)(n-l)_+}d_n^b(V).
 \end{aligned}                                                   \tag{3}
$$
Here and below a norm on the index $i$ uses counting measure.
For every translate $i+y'$ reproduce $V_n$ by convolution
with $2^{3n}\kappa(2^n\cdot)$ for a Schwartz kernel whose
multiplier equals one on $B_2$. Cauchy–Schwarz against the
absolute kernel and summation give the first bound, uniformly
in $y'$, since the lattice sum of the kernel is $O(2^{3n})$.

Before projection the product $\eta V_n(i+\cdot)$ costs
$C_m 2^{mn}\|V_n\|_2$ in $\ell^2_i H^m_y$ by bounded overlap
and the product rule, and $C\|V_n\|_2$ without derivatives.
The sampled constant times $\eta$ costs $C_m2^{3n/2}\|V_n\|_2$
through order $m$. Integrate the centered spatial slope on
$[0,y]$ for the height remainder. The translated sample bound
and Minkowski give the same $2^{3n/2}$ cost in
$\ell^2_i L^2(B_8)$, also for one derivative. Derivatives
of order $v\ge2$ cost $C_v 2^{(v-1)n}\|V_n\|_2$ by overlap.
Consequently for $l>n$ the full product costs
$C_m2^{-m(l-n)}\|V_n\|_2$ by annular inversion.
For $l\le n$ use the undifferentiated local product and
$H^2$ on the sampled and height terms. The cost is
$C(1+2^{-2l+3n/2})\|V_n\|_2$, also at $l=0$.
Since $-2l+3n/2\le3(n-l)/2$, weighting gives (3).

The exact input relations are
$$
 \|V_0\|_2=R^{-3/2}\|\mathsf S_k G\|_2,\qquad
 d_n^b(V)=R^{b-3/2}d_{k+n}^b(G)\quad(n\ge1).                    \tag{4}
$$
Finite overlap and the partition of unity identify the square
sum of $d_l^b$ with $H^b$ up to constants. Apply Young to (3)
and Cauchy–Schwarz with $2^{-(b-3/2)n}$ to the samples. This gives
$$
 \|(p_i)_i\|_2+\|(\|E_i\|_{H^b})_i\|_2
       \lesssim_b R^{b-3/2}D_b .
$$
For $r=5/3$ write
$T_h=\|(w_{h+l}\|(d_l^r(E_i))_i\|_2)_l\|_6$.
Since $w_{h+l}/w_{h+n}\le w_{|l-n|}$, the weighted kernels
are still summable and Hölder with the sample kernel gives
$$
 w_h\|(p_i)_i\|_2+T_h
 \lesssim \|(w_{h+n}d_n^r(V))_n\|_6
 \lesssim w_h R^{-3/2}\|G\|_2+R^{1/6}Z(G),\quad 0\le h\le k .   \tag{5}
$$
This includes the true ball and both requested shifts.
For $\eta H_i$ itself, the same zeroth order height bound
and its gradient give the $\ell^2_i H^{b+1}$ estimate with
right side $C_bR^{b-3/2}D_b$. No height constant is charged.

## Centering and sixth powers

For the high part $n\ge1$, (3)–(4) already give
$CR^\rho\|G\|_{\dot H^r}$ in $\ell^2_i H^r$ and
$CR^\rho Z(G)$ in $T_h$ at equality.
For $V_0$ write $\mathsf S_kG=\sum_{j=0}^k P_jG$.
Let $U_{i,j}$ denote (2) on that physical block after dilation.
For $j\le k$ and $B_{i,j}=\|U_{i,j}\|_{H^2_y}$,
$$
 \begin{aligned}
 \|(B_{i,j})_i\|_\infty
 &\lesssim R^\rho 2^{-(1-\rho)(k-j)}d_j^r(G),\\
 \|(B_{i,j})_i\|_2
 &\lesssim R^{-3/2}2^{j-k}\|P_jG\|_2
   =R^\rho 2^{(r-1)(k-j)}d_j^r(G),\\
 \|(B_{i,j})_i\|_6
 &\lesssim R^\rho 2^{-(2-r)(k-j)}d_j^r(G).
 \end{aligned}                                                   \tag{6}
$$
Indeed the centered difference uses one derivative by the
mean value formula, and the height uses this difference on a
radius. Use Bernstein in the first line, costing
$2^{3j/2}\|P_jG\|_2$ before the derivative. Use the translated
unit ball sampling estimate on the dilated derivative in the
second line. Each derivative on the dilated slope costs
$O(2^{j-k})$ and the cutoff derivatives cost constants. The last
line follows from $\|B\|_6\le\|B\|_\infty^{2/3}\|B\|_2^{1/3}$.
The second line holds through any fixed integer order with
its own constant. Applied directly to the full $V_0$, it
costs $C_m R^{-1/2}\|\partial_z\mathsf S_k G\|_2$.

Summing the first line and using the high bound proves
$\sup_i\|E_i\|_{H^r}\lesssim R^\rho\|G\|_{H^r}$.
At equality $Z_h(U)\lesssim w_h\|U\|_{H^2}$ since $r<2$.
In the last line of (6) sum using $w_h/w_j\le w_{k-j}$
and Hölder in $j$. For the high part use $\ell^2_i\subset
\ell^6_i$ inside $T_h$ and interchange the sixth powers.
This proves (1) and hence $\sup_i A_r(E_i)\lesssim R^\rho A_r(G)$.
All estimates pass from finite sums by the stated kernels,
uniform convergence of the slopes by $r>3/2$ and (2).
They apply unchanged to compatible differences at the same
$R$ by linearity. In particular spatial tails vanish in the
mixed norms by dominated convergence in the frequency index,
uniformly on convergent data sequences by the difference bound.

By embedding $|p_i|\le C M$ and $Q(p_i)\ge q_0$ on this one
plane family. The L31 initial chart map is
$v_i=(C_{p_i}^{-T}E_i)\circ D_{p_i}^{-1}$,
including the velocity
$n_{p_i}^{-1}(E_{i,0}-\beta_{p_i}\cdot E_{i,\rm sp})$
before spatial pullback. Uniform matrix and inverse bounds,
$dx=\det D_{p_i}\,dy$ and bounded index overlap in both
directions give a fixed $A_r$ cost $C_1$ including the ball.
Choose the dyadic threshold by
$C_1 C_{\rm ext} R^\rho M\le c_{31}\varepsilon_r$,
where $c_{31}$ is the constant of L31 eq:lim-small,
$C_{\rm ext}$ is the supremum constant,
$\varepsilon_r=\sqrt{r-5/3}$ in the strict case and $1$
at equality. L31 Lemma 1 then gives $Q\ge3q_0/4$ for each
launch, uniformly in every smaller $R$. No upper order enters.

For (L34.4) the nonlinear term from L31 eq:lim-mass at
equality costs, in the sum of the individual masses,
$$
 \sum_i n_{p_i}^{-1}\frac{n_{p_i}|K|}{R} Z(v_i)^6
 \lesssim \frac{|K|}{R}\sum_i Z(E_i)^6
 \lesssim |K| Z(G)^6 .                                         \tag{7}
$$
Here $dt=n_{p_i}\,d\tau/R$ and the chart observes the
actual subinterval of either sign, including a crossing.
The quadratic terms and cutoff planes use the square sums.
The physical weighted block supremum requires (5) at $h=k$
when applying L31 eq:lim-envelope and dilating back.
The first separate synthesis step here is to justify
$\mathcal I(P,K)\lesssim (|K|/R)\sum_i|p_i|^2+
\sum_i\mathcal I(q^{(i)},n_{p_i}K/R)$ for the patched slope,
where $q^{(i)}$ are the chart perturbations. Equation (7)
computes its nonlinear contribution conditional on this step.

## Low frequencies and the order of the sums

Use zero height and smooth real velocities, with a common
small factor $\delta$ so that $Q\ge1/2$ and the data norms
at order $r$ stay small. Thus these are compatible initial
traces, admissible also for L31 at the horizontal plane for
fixed $r$. A fixed compactly supported plateau of height
$\delta$ on $B_1$ gives $\|(p_i)_i\|_2\gtrsim\delta R^{-3/2}$
while $\|G\|_{\dot H^a}$ and $Z(G)$ stay bounded as $R\to0$.
This forces both low prices, including $w_h$ in (5).
It tests the trace bounds before any spacetime cancellation.

**Perturbations alone.** More precisely, at equality (5)
without the plane term improves to
$$
 T_h\lesssim w_h 2^{-d_*}R^{-3/2}\|G\|_2+R^{1/6} Z(G),\qquad
 d_*=\frac34\log_2\frac{1+k}{1+h}.                            \tag{8}
$$
Use the second line of (6) for $k-j\ge d_*$ with the
geometric sum of $2^{j-k}$. For $0\le k-j<d_*$,
$1+j\gtrsim1+k$ and
$(w_h/w_j)2^{(r-1)(k-j)}\lesssim
2^{-(r-1)(d_*-(k-j))}$.
Sum against $w_j d_j^r(G)$ by Hölder. The high part was
already bounded. The extra factor is $(1+k)^{-3/4}$ for
$h=0$ and one for $h=k$.

To see sharpness take $d=\lceil d_*\rceil+D$, $j=k-d$,
with a fixed large integer $D$ and $k$ sufficiently large.
Use velocity $A f(2^j z)$ where $f$ is smooth and compactly
supported, equal to $1+z_1$ on $B_1$, and
$A=\delta 2^{-\rho j}/w_j$. Its $L^2$ norm is comparable to
$A2^{-3j/2}$ and $Z(G)\lesssim A w_j2^{\rho j}$ by $L^2$
below $j$ and four derivatives above. On $\gtrsim 2^{3d}$
interior cells the velocity perturbation is
$A2^{-d}\eta(y)y_1$. Its ball has $L^2$ norm comparable to
$A2^{-d}$, since a nonzero compactly supported function has
an entire Fourier transform which cannot vanish on the unit
ball. Hence
$$
 T_h\gtrsim w_h2^{-d}R^{-3/2}\|G\|_2,\qquad
 \frac{R^{1/6}Z(G)}{T_h}\lesssim
       \frac{w_j}{w_h}2^{-2d/3}\le 2^{-2D/3}.
$$
Given any fixed high term constant, choose $D$ to absorb
that term in this lower bound. For the square sum without
planes at order $a$, use the same example with $d=D$.
Relative to $2^{-D}R^{-3/2}\|G\|_2$, the high term
$R^{a-3/2}\|G\|_{\dot H^a}$ costs $O_a(2^{-(a-1)D})$.
Thus the unweighted low price persists even without planes.

**Exchanged sum.** The triangle inequality in $\ell^3_l$
gives $T_0^2\le\sum_i Z(E_i)^2$. To test the opposite
direction fix any $k\ge1$ and choose
$i_m=(20m,0,0)$, $j_m=2k+m$ for $m\ge1$. Let $\psi$ be a
nonnegative nonzero smooth bump in $1/4<|z|<1/2$ and take
$$
 \phi_1(z)=\delta\sum_{m\ge1}
    \frac{c_m}{w_{j_m}}2^{-j_m/6}
          \psi(2^{j_m}(z-Ri_m)),\qquad
 c_m=(1+m)^{-1/6}/\log(2+m).                                    \tag{9}
$$
For $r=5/3$ the $d_l^r$ of the translated scaled bump
including $2^{-j_m/6}$ is at most $C2^{-|l-j_m|}$ by $L^2$
and four derivatives, including $l=0$. Convolution and
$w_l/w_{j_m}\le w_{|l-j_m|}$ give
$Z(G)\lesssim\delta\|(c_m)\|_6$ and the Sobolev norm is
bounded by $C\delta\|(c_m/w_{j_m})\|_2$. Both are finite,
uniformly in $k$ and every partial sum. The series converges
in both norms and the supports are disjoint. All samples
vanish. Inside cell $i_m$ there is just the $m$th bump and
the cutoff equals one on its support. At $l=j_m-k\ge1$
its exact projected norm gives
$$
 Z(E_{i_m})\ge w_l d_l^r(E_{i_m})
   =c_\psi\delta R^{1/6}c_m\,\frac{w_l}{w_{j_m}}
   \gtrsim\delta R^{1/6}c_m .
$$
Indeed $c_\psi=\|(\chi(\xi)-\chi(2\xi))\widehat\psi(\xi)\|_2>0$
by the same Fourier observation. This attains the scale in
(1) already on one bump. Since $(c_m)\notin\ell^p$ for every
$0<p<6$, in particular $\sum_i Z(E_i)^2=\infty$.
Finite partial sums defeat any uniform exchanged estimate
even for smooth compactly supported traces. This is a failure
of the proposed norm exchange. It leaves (5) and (7) intact.

## Versions

The calculation uses elementary estimates and reviewed L31
and L33. The L11 leads were checked after the derivation.
Independent review of this note is pending.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L34.md) | (L34.1)–(L34.2), (L34.4) | 51C8AFA508FC |
| [Conventions](../notes/notation.md) | Physical slopes, spatial blocks | F19C3033D2F3 |
| [Completion](../tex/completion.tex) | §1, Lemma 1, eq:lim-mass, eq:lim-envelope | 7E3A111AEA50 |
| [Local cones](../tex/local.tex) | eq:loc-norm, Lemma 2, eq:loc-chart | 3336B178A42D |
| [Point samples](L11-01-patching.md) | (2)–(5) | D675474C02A5 |
| [Mean planes](L11-02-comparison.md) | (1)–(5) | 8E6D82704A7C |
| [Earlier review](L11-03-audit.md) | (R1)–(R3), (R5)–(R8) | 0703A29D550A |
