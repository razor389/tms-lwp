# L33-01 · Compatible Cauchy extension on physical slices

26 December 2026 · [Card](L33.md) · [Conventions](../notes/notation.md)

**Claim.** (L33.1) holds with a uniform constant for the entire
range $5/3\le r\le7/4$. At equality the stronger weight on the
output in (2) holds. The resulting logarithmic gain for the
Sobolev term is sharp. The full norm $A_r$ admits no uniform
extra decay, even on smooth exact graphs.

## One slice

Use physical $X=(\tau,z)$, $P=(v,w)=d_X\phi$,
$Q=1+|w|^2-v^2\ge q_*>0$ and the local hypotheses of the card.
Norms are positive with $dz$ or $dy$. On a fixed cylinder
write $V=\zeta P(\tau)$, with fixed smooth compact $\zeta=1$
on the working region. Let $M$ bound $A_r(V)$ essentially
uniformly. For $0<R\le1/2$ take $B_{4R}(z_*)$ in this region.
Set $J=\lfloor\log_2(1/R)\rfloor$, $\rho=r-3/2$,
$d_l(U)=2^{rl}\|P_l U\|_2$, $w_l^*=\sqrt{1+l}$, using the
spatial blocks of [L32 §1](../tex/uniqueness.tex), including
the ball. All sums below are for a single time.

Here is the local trace justification. The signed flux and curl give
$$
 \partial_\tau(-v/\sqrt Q,w)
       =(-\partial_i(w_i/\sqrt Q),\partial_z v),\qquad
 v=-\pi\sqrt{1+|w|^2}/\sqrt{1+\pi^2},\qquad \pi=-v/\sqrt Q .
$$
On each smaller ball the right side is essentially bounded in
$L^2_z$ by the spatial chain rule, after extending coefficients
smoothly off the bounded range with margin. Integrating against
interior tests gives Lipschitz $L^2$ traces of $(\pi,w)$ through
both faces, hence of $P$ by the inverse formula. Use a slightly
larger ball for each cutoff. Approach every time by good slices,
truncate the Fourier weight and the list of blocks, then exhaust
to retain the bound on $A_r$ there. Interpolation gives local
$C_\tau H^b_z$ for $3/2<b<r$, joint continuity and the same
pointwise margin. The physical height has a $C^1$ representative
by local line integration of the continuous gradient, first on
mollifications. Thus $p=(p_0,p')=P(\tau,z_*)$ satisfies
$|p|\le A_1=C M$, $Q_p\ge q_*$, with a uniform embedding constant.

For clarity the right side now belongs to $C_\tau L^2_{\rm loc}$.
In the inverse difference quotient the error is bounded by
$C\|\delta(\pi,w)\|_\infty\|\delta(\pi,w)/h\|_2=o(1)$ at a
time increment $h$. This gives the solved equation including
one-sided $C^1_\tau L^2_{\rm loc}$ traces,
$$
 \partial_\tau v=
 \frac{2v w_i\partial_i v+(Q\delta_{ij}-w_iw_j)\partial_i w_j}
      {1+|w|^2},\qquad \partial_\tau w_i=\partial_i v .
$$
The two mixed terms come from the flux and the time derivative
of $Q$. The local $H^{r-1}$ bound on this row follows from L32
eq:path-output applied to the displayed smooth coefficients with
a larger cutoff on $P$, then multiplication by an interior cutoff.
The denominator stays positive on all intermediate real slopes.
The same estimate gives $C^1_\tau H^{b-1}_{\rm loc}$ wherever
$C_\tau H^b_{\rm loc}$ holds for $3/2<b\le r$. The strict case
only needs $b<r$. At equality the uniform $Z$ bound even gives
$C_\tau H^r_{\rm loc}$ by the uniform tail estimate
$\|(d_l)_{l\ge k}\|_2\le C(1+k)^{-1/6} Z$ from Hölder.
This argument uses no continuity in $Z$ or derivative of $p$.

## Frequency estimate and compatibility

Take $y=(z-z_*)/R$, and $\chi_0\in C_c^\infty(B_3)$ equal to one
on $B_2$. For $y\in B_3$ put
$$
 H(y)=R^{-1}[\phi(\tau,z_*+Ry)-\phi(\tau,z_*)]-p'\cdot y ,
 \qquad
 E_\tau=\big(\chi_0(y)[v(\tau,z_*+Ry)-p_0],\
                         \partial_y(\chi_0 H)\big) .
$$
The two compactly supported perturbation data are $\chi_0 H$
and the first entry of $E_\tau$. Prescribe that velocity separately
at launch, using increasing physical time under simultaneous
scaling of time, space and height. The spatial row is curl free and
$p+E_\tau=P(\tau,z_*+R\,\cdot)$ on $B_2$. An affine height,
including any constant, gives zero perturbation. We prove
$$
 d_j(E_\tau)\lesssim R^\rho
   \sum_{l\ge0}2^{-|l-J-j|/6} d_l(V),\qquad j\ge0 .                 \tag{1}
$$
Here $l$ is a physical input and $j$ a rescaled output. Hence
Young in $\ell^2$ gives (L33.1) in $H^r$. At $r=5/3$ use
$w^*_{J+j}/w_l^*\le\sqrt{1+|J+j-l|}$ and Young in $\ell^6$
to get
$$
 \begin{aligned}
 \|(w^*_{J+j} d_j(E_\tau))_{j\ge0}\|_6
       &\lesssim R^\rho Z(V),\\
 \|E_\tau\|_{H^r}
       &\lesssim R^\rho (1+J)^{-1/6} Z(V),\\
 \sup_j d_j(E_\tau)+\|E_\tau\|_\infty
       &\lesssim R^\rho (1+J)^{-1/2} Z(V).
 \end{aligned}                                                     \tag{2}
$$
Indeed $\|(w^*_{J+j})^{-1}\|_{\ell^3_j}\simeq(1+J)^{-1/6}$
and $1/2=1/6+1/3$. For $L^\infty$ sum $2^{-\rho j}d_j$.
In particular the first line controls $Z(E_\tau)$.

For the spatial Bernstein step use unitary inversion with
$d\xi=s^2ds\,d\omega$. On a cap of aperture $\theta\le1$
the volume in a block $l$ is at most $C2^{3l}\theta^2$,
including radial integration from zero on the ball. The
$L^\infty$ bound for a derivative of order $a$ costs
$C2^{(a+3/2)l}\theta$ times the cap $L^2$ norm. For
$O(\theta^{-2})$ pieces of bounded overlap Cauchy–Schwarz
and Plancherel cancel this gain. For $L^2$ estimates take the
whole input block before multiplying by a spatial cutoff.
This is a slice calculation with both directions included.
It uses no wave representation or characteristic flux.

Write $V_l=P_lV$ and $d_l=d_l(V)$. First estimate
$\chi_0(y)[V_l(z_*+Ry)-V_l(z_*)]$.

* For $l<J$ the mean value estimate and up to two derivatives
  give $H^2_y$ cost at most
  $C R2^l 2^{-\rho l}d_l\lesssim R^\rho 2^{-(1-\rho)(J-l)}d_l$.
  This includes $l=0$.
* For $l\ge J$, $k=l-J$, the subtracted constant times the
  cutoff costs $C R^\rho 2^{-\rho k}d_l$ in $H^2_y$.
  Every $H^2_y$ bound contributes an additional factor
  $C2^{-(2-r)j}$ to $d_j$, with factor one up to constants
  for $j=0$.
* The remaining rescaled block has $L^2_y$ norm
  $R^{-3/2}2^{-rl}d_l\lesssim R^\rho 2^{-rk}d_l$.
  After the cutoff, two derivatives cost at most $C2^{2k}$
  times this bound. Use the undifferentiated estimate for
  $j\le k$, including zero, and the derivative estimate for
  $j>k$. The resulting factor on $R^\rho d_l$ is
  $C2^{-r(k-j)_+-(2-r)(j-k)_+}$.

For the missing height term use $H(0)=0$ and
$\partial_y H=w(\tau,z_*+Ry)-p'$. From the same centered
pointwise bounds and integration on segments,
$$
 \|H\|_{L^\infty(B_3)}
  +\|\partial_y H\|_{H^1(B_3)}
 \lesssim R^\rho\sum_l 2^{-\rho|l-J|}d_l .
$$
Indeed the high derivative of the rescaled spatial slope in
$L^2(B_3)$ costs at most $C R^\rho 2^{-(r-1)k}d_l$ and the
low derivative has the first bound above. Thus $H\partial_y\chi_0$
has this $H^2_y$ bound. Since $\rho,2-r,1-\rho\ge1/6$,
the triangle inequality gives (1) for every term. In particular
the derivative of the cutoff does not require the absolute height.
At unit scale the uncentered block argument alone proves boundedness
of multiplication by any fixed smooth compact cutoff in $A_r$.

As a separate check, the scalar centered estimate also holds with
the homogeneous input of [L32 review (A9)](L32-03-audit.md).
For $s=|\xi|\le1/R$ differentiate the cutoff exponential difference
up to twice to bound its $H^r_y$ norm by $C R s$.
Cauchy–Schwarz in Fourier space costs
$C R(\int_0^{1/R}s^{4-2r}ds)^{1/2}\lesssim R^\rho$ on
$\|V\|_{\dot H^r}$. The high constant costs
$C(\int_{1/R}^\infty s^{2-2r}ds)^{1/2}\lesssim R^\rho$.
The remaining high field scales by $R^\rho$ in $\dot H^r$ and
is supported above unit frequency before the cutoff. Both radial
integrals are uniform throughout the stated range.

## One physical restart

At each launch freeze $p$ and set $\sigma=(\tau_{\rm phys}-\tau)/R$.
Use $t=n_p\sigma$, $x=D_p(y+\beta_p\sigma)$,
$D_p=(I_3+p'p'^T)^{1/2}$, $\beta_p=p_0 D_p^{-2}p'$,
$n_p=\sqrt{Q_p}/\det D_p$. Thus
$$
 q(0,x)=
 \left(n_p^{-1}(E_{\tau,0}-\beta_p\cdot E_{\tau,\rm sp}),
                      D_p^{-T}E_{\tau,\rm sp}\right)(D_p^{-1}x).
                                                                    \tag{3}
$$
The physical sign is unchanged on backward launches.
For $p=(1,3/4,0,0)$, $Q_p=9/16$, $n_p=3/5$,
$\beta_p=(12/25,0,0)$, so a purely spatial first component
contributes $-4/5$ times that component to $q_0$.
Here $dx=\det D_p\,dy$ on each slice, $dt=n_p\,d\sigma$,
$\sqrt{q_*/(1+A_1^2)}\le n_p\le1$ and $|\beta_p|<1$.
The time-dependent spatial translation preserves slice norms.
The bounded invertible frequency map $\xi_y=D_p^T\xi_x$
gives uniformly finite block overlap both ways including zero.
This preserves the estimates up to constants, even with the
shifted weight. Physical unit time about the launch fits in
the normalized slab in either direction.

Set $\varepsilon=\sqrt{r-5/3}$ in the strict range and
$\varepsilon=1$ at equality. Let $c_B$ be the physical threshold
coefficient in [L30 §1](../tex/balls.tex), decreased as needed
for §4.1, and $C_0\ge1$ its eq:ball-room constant. These are
uniform for the given family, using $Q_p\ge q_*/2$ for the
auxiliary planes in L30. If $C_E$ bounds (L33.1), it suffices
to require
$$
 R\le \min\left\{\tfrac12,\
     \left(\frac{c_B\varepsilon}{2 C_0 C_E(1+M)}\right)^{1/\rho}
                 \right\}.                                        \tag{4}
$$
Shrink $c_B$ once so $2A_1 a+a^2\le q_*/4$ for
$a=C_{\rm emb}c_B$ using the uniform $H^r$ embedding. This gives
$Q(p+E)\ge3Q_p/4$ for any perturbation of size $c_B\varepsilon$.
Convolution of both compact data with the same nonnegative smooth
unit mass kernel supported in $B_\eta$, $0<\eta<1/2$, preserves
compatibility and contracts $A_r$ block by block. The full slope
on $B_1$ is precisely the mollification of the true rescaled
slope, independent of exterior data. By [L27 Lemma 4](../tex/construction.tex)
and L30 §4.1 the smooth graph keeps $Q\ge3Q_p/4$, and its physical
perturbation stays below $c_B\varepsilon/2$ through $|\sigma|\le1$.
At equality eq:ball-room uses the squared block kernel
$2^{-|j-l|/4}$, multiplied by $(1+j)/(1+l)\le1+|j-l|$
before Young in $\ell^3$. Restart once at any such face with
the graph's own fixed plane. The new family of launches may have
different planes, covered by L30 Lemma 3. In this reduction no
weighted estimate on a sum of time suprema of the competitor enters.

## Sharpness and an obstruction on exact graphs

Choose real nonnegative nonzero $\psi\in C_c^\infty(\{1/4<|z|<1/2\})$,
$g_l(z)=2^{-\rho l}\psi(2^l z)$. Then
$$
 d_l(g_l)\gtrsim1,\qquad d_j(g_l)\lesssim 2^{-2|j-l|}.
                                                                    \tag{5}
$$
For the lower bound the rescaled symbol equals one at unit
radius and $\operatorname{Re}\widehat\psi$ is positive nearby.
At $l=0$ use the value at zero. For $j<l$ use the $L^1$
bound times $C2^{3j/2}$, giving decay exponent $r+3/2$.
For $j>l$ use four derivatives, giving exponent $4-r$.

Take $R=2^{-J}$, $z_*=0$, with a fixed outer cutoff equal
to one on $B_2$. On any fixed admissible plane add zero height
and velocity $\delta\sum_{l\in S} a_l g_l$, $S\subset[J,3J]$,
with equal positive coefficients and a sufficiently large fixed
spacing. At the center the plane is unchanged. The rescaled
velocity perturbation is exactly
$\delta R^\rho\sum_{l\in S} a_l g_{l-J}$, supported in $B_1$.
For any extension multiply by a fixed cutoff equal to one on $B_1$
and supported in $B_2$ to recover this sum. By (5) the other
terms cost less than half the diagonal at each selected block.
For upper bounds use Young on (5) with the weight ratio as in (2).

* In the strict case take $S=\{J\}$ and $a_J=1$. The output ball
  alone for this extension costs $\gtrsim\delta R^\rho$.
* At equality take one block $l=J$ or $2J$ and $a_l=(1+l)^{-1/2}$.
  The first gives the last order in (2), including the output ball.
  The second has $Z(E_\tau)\gtrsim\delta R^\rho$, since the input
  and output weights are comparable.
* At equality take $\simeq J$ spaced indices in $[2J,3J]$ with
  $a_l=J^{-2/3}$. The input $Z$ of the perturbation is
  $O(\delta J^{1/6+1/2-2/3})=O(\delta)$ and the output Sobolev
  norm is $\gtrsim\delta R^\rho J^{1/2-2/3}$.

For each fixed $r$ choose $\delta>0$ small independently of $J$
for (3) and L27 Lemma 4 in the original variables. These smooth
compatible data launch exact graphs for $|\tau|\le1$ with
$Q\ge3Q_p/4$ and bounded local $A_r$ by L30 eq:ball-room and
fixed cutoff multiplication. The horizontal plane suffices.
The test on a tilted plane allows the indicated reduced margin.
The scale dependence concerns (L33.1), without asserting optimality
of the construction threshold.

For a compact family of input traces in $A_r$ the supremum
of each output norm is little-oh of its stated order in $R,J$
as $R\downarrow0$. Indeed
the tails beyond a fixed index are uniformly small in the
sequence norms in (1)–(2), and finite inputs gain exponential
decay in $J$ even after weighting. There is no common additional
rate over compact families. Multiply the perturbations in the
tests by any slowly vanishing positive sequence and include the
limiting plane trace. The same lower bounds acquire precisely
that extra factor.

Finally the local $Z$ premise cannot be inferred from continuous
unweighted $H^{5/3}$ slopes even for one exact graph. Let
$r=5/3$, $\epsilon=\pm1$ and
$$
 \phi=\delta f(z_1+\epsilon\tau),\qquad
 f'(s)=\sum_{l\in\{2^n:n\ge1\}} l^{-1/4}2^{-rl}\cos(2^l s).
                                                                    \tag{6}
$$
The series for $f'$ and its derivative converge absolutely and
uniformly. The graph is $C^2$, $Q=1$ and the divergence is the
flat wave operator on $\phi$, hence zero. For every nonzero
smooth compact spatial cutoff $\eta$, put
$U_l=2^{-rl}\eta(z)\cos(2^l(z_1+\epsilon\tau))$.
The $L^2$ and four derivative estimates give
$d_j(U_l)\lesssim_\eta 2^{-|j-l|}$. Also $d_l(U_l)\gtrsim_\eta1$
for all large $l$ uniformly in the phase. On fixed Fourier balls
translated by $\pm2^l\mathbf e_1$ the symbol tends uniformly to
one, and the opposite translate of $\widehat\eta$ tends to zero
there. Choose the fixed radius to capture positive Fourier mass.
The lacunary coefficient list lies in $\ell^2$, giving convergence
in $C_\tau H^r$ after cutoff. Contributions of other indices at
$l$ are exponentially small in $l$ by the gaps, so the weighted
blocks grow at least like $c_\eta\delta l^{1/4}$. The same test
applies to smooth partial sums at their final indices.

Any weighted extension at any fixed radius would imply a finite
$Z$ after undoing that fixed dilation and cutting off inside the
ball. Indeed the frequency overlap for a fixed dilation is finite
with constants allowed to depend on the radius. The subtracted
constant localizes smoothly. This contradicts (6). For a merely
continuous unweighted competitor the first open comparison here
is still
$$
 P^1(\tau_0)=P^0(\tau_0)\text{ on }B_R
 \quad\Longrightarrow\quad
 \|P^1(\tau)-P^0(\tau)\|_{L^2(B_{R-|\tau-\tau_0|})}
                      \stackrel{?}{=}0
$$
against a weighted reference on the common cone,
$|\tau-\tau_0|<R$. The example defeats the weight implication
alone. The global negative distance in L32 does not vanish
merely from equality on a ball.

## Local versions

The earlier calculations were leads. The estimates above use
elementary slice arguments and reviewed L27, L30 and L32.
Independent review of this derivation is pending.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L33.md) | (L33.1)–(L33.2) | BEB53F0AE701 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Construction](../tex/construction.tex) | eq:sm-chart, Lemma 4 | CF0679C22C1B |
| [Physical comparison](../tex/balls.tex) | §§1, 4.1, eq:ball-room, Lemma 3 | 349BA2C1F077 |
| [Time row](../tex/uniqueness.tex) | §§1–2, eq:path-output, §§6–8 | 6963A4D21C4D |
| [Review](L32-03-audit.md) | (A9) | F58002367804 |
| [Earlier extension](L10-02-local.md) | (2)–(5) | A57325F849BB |
| [Earlier review](L10-03-audit.md) | Physical cones with rough traces | 19CF8F691D66 |
| [Earlier weight](L11-03-audit.md) | (R5)–(R7) | 0703A29D550A |
