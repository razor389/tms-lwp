# M0-01 · Slope observation on one interval

24 December 2026 · [Question B](M0.md) · [Conventions](../notes/notation.md)
· Independent derivation for review

## Result and scope

The following log-free estimate **fails on exact smooth minimal graphs**
even with $\mathcal I(J)$ arbitrarily small. Use the original graph
slices in $y=C_p X$, renamed $(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF$, $Q(p+C_p^Tq)\ge Q_p/2$. Throughout use positive component norms
with $dt,dx$. Take $J=[0,1]$, $\lambda=2^j\to\infty$,
$I=[0,\lambda^{-1/3}]$. The failed line is
$$
 \lambda^{1/2}\|P_jq\|_{L^2_I L^\infty_x}
 \stackrel{?}{\lesssim}\lambda^{-1/6}H_{2/3}(I).                  \tag{B1}
$$
In fact for each admissible plane there are smooth solutions with
arbitrarily small $E=\sup_J\|q(t)\|_{H^{5/3}}$ and, for $K=I,J$,
$$
 \begin{aligned}
 E&\simeq H_{2/3}(K)\simeq c_j(K)\simeq a_\lambda,\\
 \lambda^{1/2}\|P_jq\|_{L^2_K L^\infty_x}
 &\simeq\sqrt{\mathcal I(K)}
 \simeq a_\lambda\lambda^{-1/6}\sqrt{1+j}.
 \end{aligned}                                                 \tag{B2}
$$
One may use $a_\lambda=a_*\lambda^{-1/2}$ uniformly in the plane,
or **fixed** $a_\lambda=a_*$ for $p=0$. Here $0<a_*\ll1$.
The constants are uniform in the higher norms, cutoff levels and
time direction. They may depend on the plane bounds and fixed profiles.
For $p=0$ one can also take $a_\lambda=a_*/\sqrt{1+j}$ to ensure
$\mathcal I(I)\lesssim a_*^2\lambda^{-1/3}$. All choices meet the
finer scalar comparison budgets below. The second line of (B2)
gives the sharp orders for this family and for the flat comparison.
An upper bound with those orders for arbitrary graphs is separate.

## First test with mixed norms

Write $b_l(K)=\mu_l\sup_K\|P_lq\|_2+
\sum_{\alpha=0}^3\sup_K\|P_l\partial_\alpha q\|_2$,
$h_l=\mu_l^{2/3}b_l$, $H_{2/3}=\|h\|_{\ell^2}$ and
$c_j=\lambda^{2/3}\sum_l\min(1,\mu_l/\lambda)b_l$.
The kernel from $h_l$ to $c_j$ is $2^{-(j-l)/3}$ for $l\le j$
and $2^{-2(l-j)/3}$ for $l>j$. Thus $h_j\le c_j$ and
$\|c\|_{\ell^2}\lesssim H_{2/3}$, with the ball included.

Suppose the usual one-interval wave cost
$\|P_jq\|_{L^r_I L^s_x}\lesssim_r\lambda^{2/r}\lambda^{-1}b_j$
were available for $2<r\le\infty$, $1/r+1/s=1/2$.
Hölder in time and spatial Bernstein then give
$$
 \lambda^{1/2}\|P_jq\|_{L^2_I L^\infty_x}
 \lesssim_r
 \lambda^{-1/6}(\lambda |I|)^{1/2-1/r} h_j .
$$
Even $(r,s)=(3,6)$ loses $\lambda^{1/9}$ relative to (B1).
The same arithmetic holds with $c_j$ in place of $h_j$.
This is a test of a proposed argument. The counterexample below
uses no assumed spacetime estimate on a variable graph.

## Flat estimate, cap and angular sum

At frequency $\mu$ use the unitary Fourier integral with phase
$x\cdot\xi-\epsilon t|\xi|$, $\epsilon=\pm1$,
$d\xi=\rho^2d\rho\,d\omega$. For any annular $L^2_\xi$ input $f$,
write $W_\epsilon f$ for this integral with amplitude one.
On an interval of length $d$ put $R_0=\mu d$. Then
$$
 \|W_\epsilon f\|_{L^2_t L^\infty_x}
 \lesssim \mu\min\{\sqrt{R_0},\sqrt{\log(2+R_0)}\}\|f\|_2 .      \tag{B3}
$$
For one angular cap of aperture $\vartheta$ the frequency volume is
$O(\mu^3\vartheta^2)$, so Cauchy–Schwarz gives
$C\mu^{3/2}\vartheta\sqrt d\|f\|_2$. This order is attained for
$\vartheta=c\min(1,R_0^{-1/2})$ by taking the normalized indicator
of a subannulus and cap centered at $\omega_0$. With the time
origin at one face, evaluate at $x=\epsilon t\omega_0$.
The phase has magnitude at most $C\mu d\vartheta^2$.
The same lower bound holds in a box of lengths $c'/\mu$ along
$\omega_0$ and $c'/(\mu\vartheta)$ across it. Choose $c,c'$ small.
Summing over $O(\vartheta^{-2})$ disjoint cap inputs by the triangle
inequality and Cauchy–Schwarz costs $\vartheta^{-1}$ on their
$\ell^2$ norm. Spatial $L^2$ orthogonality does not give an
$L^\infty_x$ square function estimate.

For the full angular integral insert a real smooth radial cutoff
$\beta(|\xi|/\mu)$ equal to one on the input annulus and evaluate
along any measurable path $X(t)$ in space. The same-sign composition
with the adjoint has kernel, for $\tau=t-s$ and $R=|X(t)-X(s)|$,
$$
 (2\pi)^{-3}\int_0^\infty e^{-\mathrm i\epsilon\tau\rho}
       \beta(\rho/\mu)^2\rho^2\,4\pi\frac{\sin(\rho R)}{\rho R}\,d\rho .
$$
The spherical factor follows by integrating in the cosine variable.
For $R\ge|\tau|/2$ bound it directly. Otherwise integrate radially
once before taking the spherical integral, using
$|(X(t)-X(s))\cdot\omega-\epsilon\tau|\ge|\tau|/2$.
This gives $C\mu^3/(1+\mu|\tau|)$, including the trivial bound
near zero. Schur integration in $s,t$ and a square root prove (B3).
The spatial supremum follows by measurable selection among a finite
set of rational points, then increasing to a dense set. All outputs
are spatially continuous. Sum the two signs after the estimates.
At $\mu=1$ the ball costs $C\sqrt d$ on $d\le1$ by its volume.
No characteristic flux is needed in this scalar Fourier argument.

## A deterministic moving observation

Here is a different realization of the logarithm in the parent
test (T2). At unit frequency let $\beta$ now be any nonzero real
smooth radial profile supported inside a prescribed open subannulus.
Take $\epsilon=+1$, and $P=2^m$ the largest power of two at most
$R_0\gg1$. Define on $[0,P]$
$$
 Y(t)=\sum_{r=0}^m 2^{r/2}\cos(2\pi t/2^r),\qquad
 X(t)=(t,\kappa Y(t),0).
$$
This samples a spatial supremum. It need not be a causal curve.
For $\tau\ge1$, $U(s,\tau)=Y(s+\tau)-Y(s)$ satisfies
$|U|\lesssim\sqrt{\tau}$ by summing
$C\min(2^{r/2},\tau 2^{-r/2})$ on the two sides of $2^r=\tau$.
On the full period orthogonality gives
$$
 \int_0^P U(s,\tau)^2\,ds
 =P\sum_{r=0}^m 2^r(1-\cos(2\pi\tau/2^r)).
$$
For $1\le\tau\le P/4$ keep $2\tau\le2^r<4\tau$.
Deleting the last interval of length $\tau$ costs at most $C\tau^2$.
Consequently for an absolute small $c_0>0$,
$$
 \int_0^{P-\tau}U(s,\tau)^2\,ds\gtrsim P\tau,\qquad
                             1\le\tau\le c_0P .                 \tag{B4}
$$

For $t=s+\tau$, $\tau\ge1$,
$R=\sqrt{\tau^2+\kappa^2 U^2}\simeq \tau$ and
$z=R-\tau=\kappa^2U^2/(R+\tau)\le C\kappa^2$.
The real part of the preceding composition at $\mu=1$ is
$$
 \frac{H(z)+H(R+\tau)}{4\pi^2R},\qquad
 H(y)=\int_0^\infty r\beta(r)^2\sin(ry)\,dr .
$$
Since $H'(0)>0$, fix $\kappa>0$ so $H(z)\ge c_\beta z$
throughout this range. Integration by parts gives
$|H(R+\tau)|\lesssim_\beta\tau^{-1}$. Thus the first term is
nonnegative for all $\tau\ge1$ and by (B4) contributes at least
$c P\int_1^{c_0P}\tau^{-1}\,d\tau$ after integration.
The other term and the strip $|t-s|\le1$ cost $O(P)$ in absolute value.
The second triangle contributes the same real integral.

Hence the squared $L^2_\xi$ functional norm of
$f\mapsto\int_0^P W_+(\beta f)(t,X(t))\,dt$
is at least $cP\log P$ for large $P$. Fubini uses compact frequency
support and a finite time interval. Take a normalized maximizing
input with positive real functional value. Cauchy–Schwarz in time
gives an $L^2_tL^\infty_x$ lower bound $c\sqrt{\log P}$ even for
the real part. This argument samples many angles of one input.
There is no addition of independent observers inside the time norm.

## Compatible slope and the actual spatial projection

For $j\ge1$, $\pi(\zeta)=\chi(\zeta)-\chi(2\zeta)$ is the symbol of
$P_j$ at $\xi=\lambda\zeta$. It equals one on $|\zeta|=1$.
Even for a nonradial cutoff it is at least $1/2$ on a fixed
neighborhood of that sphere. Place $\beta$ there. Take
$R_0=\lambda |I|$ in (B4), $f_\lambda(\xi)=\lambda^{-3/2}f(\xi/\lambda)$
and form the real flat height
$$
 F^{\rm lin}
 =\operatorname{Re} W_+\!\left(
     \frac{\mathrm i\beta(|\xi|/\lambda)}
          {|\xi|\pi(\xi/\lambda)}f_\lambda(\xi)\right).
$$
The quotient is zero off the chosen neighborhood. Differentiating
before projecting, $P_j\partial_t F^{\rm lin}$ equals
$\lambda^{3/2}\operatorname{Re} W_+(\beta f)(\lambda t,\lambda x)$
by evenness and reality of $\pi$. The input for each spatial
derivative has bounded $L^2$ norm too. The real part combines
the two conjugate half-waves with reflected spatial frequencies.
The initial $L^2$ size of $dF^{\rm lin}$ is positive by the lower
bound and wave energy conservation, and bounded above by a fixed
constant. Normalize this size to one, writing $v=dF^{\rm lin}$
after normalization. Then
$$
 \|P_jv\|_{L^2_I L^\infty_x}\gtrsim\lambda\sqrt{1+j},\quad
 \|P_jv(0)\|_2\ge1/2,\quad
 \|v\|_{L^2_J L^\infty_x}\lesssim\lambda\sqrt{1+j}.             \tag{B5}
$$
The last inequality follows from (B3), applied to the two propagating
modes of $(\partial_t v_{\rm t},\partial_t v_{\rm sp})
=(\operatorname{div}v_{\rm sp},\partial_x v_{\rm t})$.
They are orthogonal in the positive component norm at each nonzero
frequency. The spatial row is longitudinal, so the two static
transverse modes vanish. The point $\xi=0$ is negligible in $L^2$.

## Exact smooth graphs over the whole unit interval

Set $A_\lambda=a_\lambda\lambda^{-5/3}$,
$L_\lambda=\sqrt{1+j}$. Use compatible initial slope $A_\lambda v(0)$
and the corresponding height. The construction below works when
$$
 \nu_\lambda=|p|a_\lambda\lambda^{1/3}L_\lambda+
              a_\lambda^2\lambda^{-1/3}L_\lambda^2=o(1),        \tag{B6}
$$
as for all the choices in (B2). The argument uses the flat linear
group and a smallness condition on this particular family.
There is no lower-regularity existence theorem assumed.

In the solved graph system $q_t=A^i(q)\partial_iq$ use
$q_t=\partial_tq$ and $q_{\rm t}$ for the temporal component.
The latter row is
$-2(H_q^{0i}/H_q^{00})\partial_i q_{\rm t}
 -(H_q^{ij}/H_q^{00})\partial_i q_{{\rm sp},j}$,
and $\partial_t q_{\rm sp}=\partial_x q_{\rm t}$.
These follow from $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$
and compatibility. Put
$$
 S(q)=\operatorname{diag}(1,-H_q^{ij}/H_q^{00}),\quad
 \mathcal D=A^i(0)\partial_i,\qquad
 \mathcal N(q)=(A^i(q)-A^i(0))\partial_iq .
$$
On the small slope ball $S\simeq I_4$ and $SA^i$ is symmetric,
as seen from the two off-diagonal blocks. The only nonzero row of
$\mathcal N$ is temporal. From
$\mathbf g_q=m+\ell\otimes q+q\otimes\ell+q\otimes q$,
$|A^i(q)-A^i(0)|\lesssim (|p|+|q|)|q|$ and
$|dA^i|+|dS|\lesssim |p|+|q|$ there. Higher derivatives are bounded.

Use the sharp spatial Fourier projection $\Pi_R$ onto $|\xi|\le R$,
$R\ge 2\lambda$, and solve
$$
 \partial_t w=\mathcal D w+\Pi_R\mathcal N(w),\qquad
 w(0)=A_\lambda v(0).
$$
This is a locally Lipschitz ODE on the band in $L^2$ by Bernstein
for fixed $R$, with continuation while the norm stays bounded and
the values stay inside the coefficient ball with a strict margin.
The gradient spatial rows remain exact. For integer $m$ write
$\|w\|_{H^m_\lambda}=\|\langle D_x/\lambda\rangle^m w\|_2$ and set
$$
 Y_8(t)=\|w(t)\|_{H^8_\lambda},\quad
 Z(t)=\sum_{|\alpha|\le4}\lambda^{-|\alpha|}
                      \|\partial_x^\alpha w(t)\|_\infty,\quad
 G(t)=\lambda(|p| Z(t)+Z(t)^2).
$$
Use temporarily $\lambda^{3/2}Y_8\ll1$, so that
$Z\lesssim\lambda^{3/2}Y_8\ll1$ by Fourier Cauchy–Schwarz.
Uniformly in $R$ we have
$$
 \|\mathcal N(w)\|_{H^7_\lambda}\lesssim GY_8,\qquad
 |\partial_t\mathscr E_8^2|\lesssim G\mathscr E_8^2,\qquad
 \mathscr E_8^2=\sum_{|\alpha|\le8}\lambda^{-2|\alpha|}
    \int(\partial_x^\alpha w)^T S(w)\partial_x^\alpha w\,dx
 \simeq Y_8^2 .                                                \tag{B7}
$$
Indeed, in the source and in
$[\partial_x^\alpha,A^i(w)]\partial_i w$ for $|\alpha|\le8$,
there are at most nine spatial derivatives, at most eight on
one factor. Put a most differentiated factor in $L^2$ and all
others, each of order at most four, in scaled $L^\infty$.
There is one extra $\lambda$ after applying the weights.
An undifferentiated coefficient difference costs $(|p|+Z)Z$,
a first coefficient differential costs $C(|p|+Z)$ with another
factor in $L^\infty$, and second or higher differentials leave
at least two such factors. In the energy pairing the projection
drops out exactly since only the temporal row is changed, its
symmetrizer entry is one and the test is in the band.
Symmetry leaves $\partial_i(SA^i)$ and $\partial_t S$.
For the latter,
$\|\Pi_R\mathcal N(w)\|_\infty\lesssim\lambda^{3/2}GY_8$
by Fourier Cauchy–Schwarz in $H^7_\lambda$.
Hence $\|\partial_t w\|_\infty\lesssim\lambda Z$ and both matrix
derivatives cost $O(G)$. This proves (B7) without any uniform
$L^\infty$ multiplier estimate for $\Pi_R$.

On each $K=[0,t]\subset J$, (B3) and Duhamel give, with
$D_K=A_\lambda+\|\mathcal N(w)\|_{L^1_K H^7_\lambda}$,
$$
 \begin{aligned}
 \|P_l w\|_{L^2_K L^\infty_x}
   &\lesssim \mu_l\sqrt{1+l}\,(1+\mu_l/\lambda)^{-7}D_K,\\
 \|Z\|_{L^2_K}&\lesssim\lambda L_\lambda D_K,\qquad
 \sqrt{\mathcal I_w(K)}\lesssim\lambda^{3/2} L_\lambda D_K .
 \end{aligned}                                                 \tag{B8}
$$
Here $\mathcal I_w$ replaces the slope by $w$. Each retarded input
has only a time component and thus only propagating modes.
Apply (B3) on the remaining interval before integrating the input
time. The sharp projection is an $L^2$ contraction. For the second
line, sum the first with respective weights $(1+\mu_l/\lambda)^4$
by Bernstein and $\mu_l^{1/2}$ by the triangle inequality.
Both sums are geometric off $l=j$ up to the displayed square root.
The ball uses the bound following (B3). The same estimates for
$w-A_\lambda v$ omit $A_\lambda$ in $D_K$.

Bootstrap $\sup_K Y_8\le C_* A_\lambda$ and
$\|Z\|_{L^2_K}\le C_*\lambda L_\lambda A_\lambda$.
The first bound ensures the temporary smallness since
$\lambda^{3/2} A_\lambda=a_\lambda\lambda^{-1/6}$.
By time Hölder and (B6), $\int_K G\lesssim_{C_*}\nu_\lambda$.
Then (B7) bounds $D_K$ by $(1+C(C_*)\nu_\lambda)A_\lambda$.
Energy integration and (B8) strictly improve both constants by
taking $C_*$ large first and $\lambda$ large afterwards.
Continuity and ODE continuation give these bounds on $J$.

For completeness, at fixed $\lambda$ there are uniform bounds as
$R\to\infty$ in every higher $H^m$. In the differentiated energy
of order $m\ge9$ the commutator has at most $m+1$ derivatives with
at most $m$ on any one factor. All but a highest factor have
order at most $\lfloor(m+1)/2\rfloor\le m-3$ and are bounded
in $L^\infty$ by $H^{m-1}$. Induction and the same projection
identity give the claim by Gronwall. In the unprojected equation
the residual $(\Pi_R-1)\mathcal N(w)$ tends uniformly to zero in
$L^2$ by (B7) at fixed $\lambda$. Subtract two such equations,
use the first solution's symmetrizer in the $L^2$ energy and bound
the difference of coefficients by the slope difference times
$C\|\partial_x w_{\rm second}\|_\infty$ in that energy estimate.
Gronwall gives Cauchy convergence in $C_J L^2$. Interpolation gives
it at every finite order. The limit $q$ satisfies the exact system,
is smooth by the equation, and integrating $q_{\rm t}$ from the
initial height recovers $q=dF$ by the spatial rows.
Smallness ensures $Q\ge Q_p/2$. The argument also works on
$[-1,0]$ from the right face by reversing the integration and
using the time-reflected flat height in (B5).

## Normalization, budgets and the missing global bound

For the exact slope (B7)–(B8) give
$$
 \sup_J\left(\|q\|_{H^8_\lambda}
       +\lambda^{-1}\|\partial_tq\|_{H^7_\lambda}\right)
       \lesssim A_\lambda,\qquad
 \sqrt{\mathcal I_{q-A_\lambda v}(J)}
       \lesssim \lambda^{3/2}L_\lambda A_\lambda\nu_\lambda .
$$
For the time derivative use the equation and $Z\ll1$ pointwise.
In particular $b_l(J)\lesssim\lambda A_\lambda
(1+\mu_l/\lambda)^{-7}$, with the suprema taken separately.
The $\mu_l^{2/3}$ weighted square sum is at most
$C\lambda^{5/3}A_\lambda$. This also controls the full slope
$H^{5/3}$ norm by finite overlap. At $l=j$ the initial term of
$b_j$ is at least $\lambda A_\lambda/2$ by (B5).
This gives the first line of (B2), including the lower bound on
$E$ from the initial annulus. Use (B5) on $I$, the last remainder
bound on $J$ and (B8) on $J$ for the second line.

With $M\simeq\lambda^{2/3}$ dyadic, choose the fixed prefactor
small enough for $M(1+M|I|)\le C_0\lambda$. By (B8) summed with
weights $\min(M,\mu_l)/\sqrt M\le\sqrt M$,
$$
 \mathcal J
 =\int_I\frac{1}{M}
       \left(\sum_l\min(M,\mu_l)\|P_l q(t)\|_\infty\right)^2dt
 \lesssim M\lambda^2 L_\lambda^2 A_\lambda^2
 \lesssim a_\lambda^2\lambda^{-2/3}(1+j).
$$
Thus $D^2=M|I|\mathcal J$ and $(\lambda/M)\mathcal J$ tend to
zero. For the older budget $\mathcal I(I)\lesssim\lambda^{-1/3}$
one must reduce $a_\lambda$ as specified after (B2) in the
horizontal fixed-size example. The failure of (B1) persists.

For a **single flat solution** with compatible slope the whole
interval bound (B3) on each block gives
$$
 \mathcal I_v(J)\lesssim
 \sum_l(1+l)\mu_l^{-1/3}
        \big(\mu_l^{5/3}\|P_l v(0)\|_2\big)^2
 \lesssim\|v(0)\|_{H^{5/3}}^2 .
$$
The exact graphs in (B2) also have
$\mathcal I(J)/H_{2/3}(J)^2\simeq(1+j)\lambda^{-1/3}\to0$.
If one uses independent copies of the example on
$\lfloor\lambda^{1/3}\rfloor$ consecutive intervals with fresh
data each time, the squared observation costs sum to
$\simeq(1+j)a_\lambda^2$. Taking per-block suprema over the
copies still gives $H_{2/3}\simeq a_\lambda$ since they are
identical time translates. Such an array has no matching trace
requirement. It supplies no lower bound of that size on one solution.

Consequently the old conditional count with the single-interval
square root of a logarithm still leaves $\sum_j(1+j)c_j^2$.
No bound by $C\sum_j c_j^2$ holds for that majorant, already by
(B2) and the sequence kernel above. The first unresolved assertion
for the positive mass on **general exact graphs** is
$$
 \mathcal I(J)\stackrel{?}{\lesssim} H_{2/3}(J)^2
 \quad\text{under small }E,\ \mathcal I(J)\le\eta .
$$
A different interval count, a joint estimate across intervals,
or another argument for strict bootstrap improvement remains open
here. No signed potential estimate or Jacobi stability claim enters.

## Local references checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [M0](M0.md) | Setting and conditional count, B | BABAB7C2EDEA |
| [L0](L0.md) | B, definition of $b_l$ | 134432C285CE |
| [L0 result](L0-04-result.md) | Solved system before (2), sequence kernel (8) | D3AA92EC7352 |
| [L4 card](L4.md) | Scale conditions before A | 26B8928326BA |
| [Parent test](../../work/A1-01-tests.md) | (T1), (T2), single annulus | 21068FEAA507 |

The cap and the radial sine formula were recomputed above.
The periodic path replaces the randomized path in the parent test.
The graph construction and full-time estimates here use no imported
comparison, existence or dispersion theorem.
