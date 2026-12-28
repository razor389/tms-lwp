# M0-06 · Signed products on one interval

24 December 2026 · [Card](M0.md) · [Independent calculation](M0-04-flat.md)
· [Fresh audit](M0-05-audit.md) · [Conventions](../notes/notation.md)

**(M0.2) fails**, even in a fixed pair of transverse velocity caps.
For $\lambda=2^j\to\infty$, $I=[0,d]$, $d=\lambda^{-1/3}$ there
are real flat waves supported in the stated spatial annulus with
$\|\partial^2 f_i\|_{L^\infty_I L^2_x}\le1$ and
$$
 \|\mathcal Q(f_1,f_2)\|_{L^1_I L^3_x}
 \gtrsim\lambda\sqrt{\log\lambda},\qquad
 \mathcal Q(f,g)=m^{\alpha\mu}m^{\beta\nu}
           \partial_{\alpha\beta}f\,\partial_{\mu\nu}g .          \tag{1}
$$
This is a lower bound on the loss. Below we retain the signed
contraction on smooth exact graphs and distinguish the cost of
independent restarts from an estimate for one Cauchy evolution.

## A direct reduction to scalar observation

Rescale to frequency one and duration $R_*=\lambda d$.
For $\xi=\epsilon\rho\omega$, $\epsilon=\pm1$, write
$\ell_\omega=(-1,\omega)$, $d\xi=\rho^2d\rho\,d\omega$.
Use the unitary integral $W_\epsilon a$ with phase
$\epsilon\rho(x\cdot\omega-t)$, amplitude $a(\xi)$ and the
Hessian $\mathcal H_\epsilon[a]$ of $W_\epsilon(-\rho^{-2}a)$.
Its integrand has tensor factor $\ell_\omega\otimes\ell_\omega$
multiplying $a$. Its positive slice norm is $2\|a\|_2$.
The contraction of the two tensor factors for velocities
$\omega,\omega'$ is $(1-\omega\cdot\omega')^2$ for every
choice of the two signs.

Fix two disjoint small velocity caps with separated closures and
an open radial interval about one inside $(1/2,2)$. There is a
path $X$ of speed at most two and a unit input $f$ in the first
cap and interval with
$$
 \int_0^{R_*}|W_\epsilon f(t,X(t))|\,dt
 \gtrsim \sqrt{R_*\log R_*}.                                    \tag{2}
$$
Here we use the constant time test in [M0-02, (R2)–(R4)](M0-02-audit.md).
To recall the argument, take the cap about $e_1$ of fixed
aperture $\theta$ and the path $(t,Y(t),0)$ with independent
slopes $\pm c\theta$ for $Y$ on cells of length $\theta^{-2}$.
For lag $s\ge4\theta^{-2}$ and chord length $R$, the second
and fourth moments of the transverse increment are comparable to
$c^2s$ and bounded by $C c^4s^2$, respectively, by expanding
the sign sums. Thus $\mathbb E(R-s)\simeq c^2$ and
$\mathbb E(R-s)^2\lesssim c^4$, using $s\le R\le2s$.
For a nonzero smooth real radial profile $\beta$ inside the
interval, the real part of the full sphere kernel is
$$
 \frac{H(R-s)+H(R+s)}{4\pi^2R},\qquad
 H(z)=\int r\beta(r)^2\sin(rz)\,dr .
$$
Since $H(z)\ge H'(0)z-Cz^2$ for $z\ge0$ and $H'(0)>0$,
the mean is at least $c'/s-C/s^2$ for fixed small $c$.
Outside the cap the absolute radial phase derivative is
$\gtrsim s\angle(\omega,e_1)^2$. Three integrations in radius
followed by the angular integral cost
$Cs^{-1}(1+s\theta^2)^{-2}$ there. Shorter lags cost
$O(\theta^2)$ in the cap. Hence for some path the squared adjoint
norm on the constant test $1$ is at least $c''R_*\log R_*$.
Normalize the adjoint image and absorb $\beta$ into the input.
Conjugation and reflection give the other sign. This proves
(2), a statement about the time integral before taking a square.

Choose a smooth nonnegative unit profile $g$ in the second cap
and the same radial interval. Put $B=\mathcal H_{\epsilon'}[g]$,
$$
 C(\omega)=(\ell_\omega\otimes\ell_\omega):_m B(0,0)
   =(2\pi)^{-3/2}\int (1-\omega\cdot\omega')^2 g(\xi')\,d\xi'.
$$
Then $C\gtrsim1$ on the first cap. Use $A=\mathcal H_\epsilon[f/C]$.
Divide time into $n_*\simeq R_*/\delta_*$ equal cells of length
at most $\delta_*$, a small fixed positive number. Translate $B$
to each midpoint $(t_i,X(t_i))$, obtaining $B_i$. On its cell,
$$
 |A:_m B_i-W_\epsilon f|(t,X(t))\lesssim\delta_*|A(t,X(t))| .
$$
The error integrated over all the cells is at most
$C\delta_*\sqrt{R_*\log R_*}$ by [M0-01, (B3)](M0-01-slope.md)
on each component of $A$ over the whole duration. Fix $\delta_*$
so that at least half of (2) remains.

Take $B_\sigma=n_*^{-1/2}\sum_i\sigma_i B_i$ with independent
uniform signs. Holding $\sigma_i$ fixed and averaging the others
gives $\mathbb E|A:_m B_\sigma|\ge n_*^{-1/2}|A:_m B_i|$
by convexity on the $i$th cell. The expected square of the
slice norm of $B_\sigma$ is four, also for the time supremum
since there is only one sign of propagation. Thus the supremum
of the ratio of the integrated absolute contraction on the curve
to that norm is at least $c\sqrt{\log R_*}$, by bounding the
expected denominator by two. Products have spatial Fourier
support in a fixed ball. Convolution with a smooth reproducing
cutoff bounds each point value by $C\|\cdot\|_3$.

Scaling each height by $\lambda^{-1/2} f_i(\lambda t,\lambda x)$
preserves the Hessian energy and multiplies the product norm by
$\lambda$. After normalization the complex estimate holds for
each prescribed sign pair. Expanding the product into the four
real and imaginary part products gives (1), including the
reflected frequencies on passing to real data. Smooth compact
Fourier profiles in the open supports suffice by density, using
Bernstein at each fixed $\lambda$. These tests are invariant
under translating the interval and reversing time with both
signs interchanged.

## Output, angles and separated frequencies

At equal input scales any fixed output ratio $r=2^{-n}$,
$n\ge0$ fixed, is possible in (1) with $P_{j-n}$ applied to
the product. Before taking real parts choose unit radii and
$\omega,\omega'$ with $|\epsilon\omega+\epsilon'\omega'|=r$.
Their velocities are distinct for each fixed $r>0$. Narrow the
caps and radial intervals so every sum lies where the scaled
output symbol $\chi(\zeta)-\chi(2\zeta)$ is at least $1/2$,
using its value one at radius one. A smooth compact reciprocal
there has uniformly bounded convolution norm under dilation.
Expand real and imaginary parts **after** this lower bound.
Constants may depend on $r$. For $r$ varying, [M0-04, (6), (11)](M0-04-flat.md)
gives bounds even at the unit output ball. In particular at
$M_{\rm out}\ll\lambda$, the $L^1_x\to L^3_x$ kernel gives
$C M_{\rm out}^2 d$ on unit energies. For opposite input signs
this improves by $(M_{\rm out}/\lambda)^4$.

Indeed partition pairs of velocities into rectangles of aperture
comparable to their dyadic separation $\theta$, with bounded
partner count per scale as in M0-04. On such a rectangle
$(1-\omega\cdot\omega')^2=|\omega-\omega'|^4/4$
expands about a common center into finitely many products of
bounded input multipliers times $\theta^4$. Sum by Cauchy–Schwarz
in the input energies at each scale. For opposite signs and low
output only $\theta\lesssim M_{\rm out}/\lambda$ can contribute.
For unrestricted output the entire angular sum is finite. This
argument preserves the power for mixed Hölder bounds too.

With spatial input scales $\mu\le\lambda$ and both Hessian
energies at most one, use $(4,4)$ on the high input and
$(12/5,12)$ on the low in the flat estimate M0-04 (2). For
$0<d\le1$ this yields
$$
 \|\mathcal Q(f_1,f_2)\|_{L^1_I L^3_x}
 \lesssim d^{1/3}\lambda^{1/2}\mu^{5/6}.                        \tag{3}
$$
This includes the input ball by Bernstein. On one free evolution
over all of $J$ with $|J|\le1$, divide by
$\lambda^{2/3}\mu^{2/3}$ and sum $(\mu/\lambda)^{1/6}$
by discrete convolution on the two weighted energy sequences.
There is no logarithmic loss in that bound.

Here is a check on the [referee's separated test](M0-05-audit.md).
Take a high cap at $e_1$ of aperture $c(\lambda d)^{-1/2}$
and fixed fractional radial width, with $\lambda d\gg1$.
Use a nonnegative unit profile constant on this cap. For
$0\le t\le d$, in the box about $te_1$ of longitudinal radius
$c/\lambda$ and transverse radius $c\sqrt{d/\lambda}$ the
phase is small. Frequency volume is comparable to $\lambda^2/d$.
Suppose $1\ll\mu d$ and $\mu\le\sqrt{\lambda/d}$.
Take $N_*\simeq\mu d$ copies of a smooth nonnegative unit low
profile near velocity $e_2$, centered at $(t_i,t_i e_1)$ at
spacing $h/\mu$ with $h$ fixed and large. Sum with independent
signs and factor $N_*^{-1/2}$. The expected squared slice norm
is four. Throughout the box when $|t-t_i|\le c/\mu$, the $i$th
pulse also has small phase since $\mu\sqrt{d/\lambda}\le1$.
Its contraction with the high input has real part at least
$c'(\lambda/\sqrt d)\mu^{3/2}$ before normalization, for all
sign pairs. The test times are disjoint with total length
comparable to $d$. Applying convexity also to the spatial
$L^3$ norm and using box volume comparable to $d/\lambda^2$
gives the following lower bound for the product operator norm
on unit energies,
$$
 c''d(d/\lambda^2)^{1/3}(\lambda/\sqrt d)
       \mu^{3/2}/\sqrt{\mu d}
 \simeq \lambda^{1/3}\mu d^{1/3}.                               \tag{4}
$$
For a common grid at $d=\lambda^{-1/3}$, repeated inputs
allow multiplication by $1/d$. Weighted as in (3), the costs
from (1) and (4) are then at least $\sqrt{\log\lambda}$ on
the diagonal and $\lambda^{1/9}$ at $\mu=\lambda^{2/3}$,
respectively. With each frequency on its own grid the second
power becomes $\lambda^{1/18}$. Indeed take $\lambda=2^{9m}$
and restart the high beam at the same moving center every $d$.
The train now uses $d_\mu=\mu^{-1/3}$ in its normalization
on each longer interval. This costs exactly a factor
$\sqrt{d/d_\mu}$ in the lower bound. For example choose one
train attaining its averaged lower bound over a whole such
interval, then repeat the configuration. The test windows
can cross beam restart times, since the translated beam has
small phase on the same moving box in each piece. Passing to
real parts works on the whole array. These arrays impose no
matching Cauchy traces. They disprove a uniform summable bound
from independent pieces with only the indicated energy controls.
At the actual input ball $\mu=1$, M0-04 (4) instead gives
$O(\lambda^{1/3} d^{5/6})$ unweighted per interval, summable
in the high index after the same count and weighting.

## The signed potential on exact graphs

Return to $d=\lambda^{-1/3}$, $J=[0,1]$ in the normalized
slice-preserving chart $y=C_pX$, $|p|\le A_1$, $Q_p\ge q_1>0$.
Use $dt,dx$ in these norms. For real heights,
$4\mathcal Q(f,g)=\mathcal Q(f+g,f+g)-\mathcal Q(f-g,f-g)$.
Choose one of these sums or differences using (1). Its initial
slope has positive $L^2$ size at most $C/\lambda$ by annular
support and the spatial rows of the Hessian. Normalize this
size to one, writing the resulting height as $F^{\rm lin}$
and $V=d_{t,x}F^{\rm lin}$. Put
$$
 A_\lambda=a_\lambda\lambda^{-5/3},\qquad
 a_\lambda=a_*\lambda^{-2/3}\ \text{for any plane},
 \qquad a_\lambda=a_*\ \text{also allowed for }p=0,
$$
where $a_*>0$ is fixed sufficiently small. Then
$$
 \|\mathcal Q(A_\lambda F^{\rm lin},A_\lambda F^{\rm lin})\|_{L^1_I L^3_x}
 \gtrsim a_\lambda^2\lambda^{-1/3}\sqrt{\log\lambda}.             \tag{5}
$$

Use [M0-01, (B6)–(B8)](M0-01-slope.md) with compatible initial
slope $A_\lambda V(0)$. The energy and Duhamel argument there
only uses annular support and the initial size. The particular
lower test (B5) is unnecessary. With $L_\lambda=\sqrt{1+j}$,
$$
 \nu_\lambda=|p|a_\lambda\lambda^{1/3}L_\lambda
               +a_\lambda^2\lambda^{-1/3}L_\lambda^2
 \lesssim \lambda^{-1/3}(1+j)=o(1).
$$
Thus on $J$ we have smooth exact $q=dF$ with $Q\ge Q_p/2$,
$\|q\|_\infty\lesssim a_\lambda\lambda^{-1/6}$ and
$$
 \begin{aligned}
 E&\simeq H_{2/3}(J)\simeq H_{2/3}(I)\simeq a_\lambda,\qquad
 \mathcal I(J)\lesssim a_\lambda^2\lambda^{-1/3}(1+j),\\
 \partial_t q&=\mathcal D q+\mathcal N(q),\qquad
 \|\mathcal N(q)\|_{L^1_J H^7_\lambda}\lesssim A_\lambda\nu_\lambda .
 \end{aligned}                                                  \tag{6}
$$
Here $E=\sup_J\|q(t)\|_{H^{5/3}}$.
For the lower comparisons reconstruct the initial annulus from
boundedly many neighboring spatial blocks. The upper comparisons
use $b_l(J)\lesssim\lambda A_\lambda(1+\mu_l/\lambda)^{-7}$
with separate time suprema. The linear system is
$\mathcal D V=(\operatorname{div} V_{\rm sp},\partial_x V_{\rm t})$,
and $H^7_\lambda$ uses $\langle D_x/\lambda\rangle^7$.

For $z=q-A_\lambda V$ the flat retarded integrals have only
temporal forcing and thus no stationary transverse modes. Apply
M0-04 (2) at $(3,6)$ on each remaining interval before integrating
the source time. Bernstein covers the ball. This gives
$$
 \|\partial_x z\|_{L^3_J L^6_x}
 \lesssim A_\lambda\nu_\lambda
          \sum_l\mu_l^{5/3}(1+\mu_l/\lambda)^{-7}
 \lesssim a_\lambda\nu_\lambda,\qquad
 \|A_\lambda\partial V\|_{L^3_J L^6_x}\lesssim a_\lambda .
$$
For $\kappa=|p|a_\lambda\lambda^{-1/6}+a_\lambda^2\lambda^{-1/3}$
the solved temporal row gives $|\mathcal N(q)|\lesssim\kappa
|\partial_x q|$, so $\|\partial_t z\|_{L^3_J L^6_x}\lesssim
a_\lambda(\nu_\lambda+\kappa)$. Also, pointwise,
$$
 a_q^2 H_q\otimes H_q
 =Q_p^{-1}m^{-1}\otimes m^{-1}+O(\kappa)
$$
by expansion of $Q(p+C_p^Tq)$ and $\mathbf g_q$. Thus for
$\Theta=a_q\partial q$ and the signed
$\mathcal V=H_q^{\alpha\mu}H_q^{\beta\nu}
\Theta_{\alpha\beta}\Theta_{\mu\nu}$, Hölder gives
$$
 \begin{aligned}
 \|\mathcal V-Q_p^{-1}\mathcal Q(A_\lambda F^{\rm lin},
            A_\lambda F^{\rm lin})\|_{L^1_I L^3_x}
 &\lesssim d^{1/3}a_\lambda^2(\nu_\lambda+\kappa)\\
 &=o\!\left(a_\lambda^2\lambda^{-1/3}\sqrt{\log\lambda}\right).
 \end{aligned}
$$
Indeed $d^{1/3}=\lambda^{-1/9}$ and the relative error is
$O(\lambda^{-1/9}\sqrt{1+j})$. Uniformly on this family,
$$
 \boxed{\displaystyle
 \lambda^{-1/3}\sqrt{\log\lambda}\,H_{2/3}(J)^2
 \lesssim\|\mathcal V\|_{L^1_I L^3_x}
 \le\|\mathcal V\|_{L^1_J L^3_x}
 \lesssim H_{2/3}(J)^2 .}                                      \tag{7}
$$
The last estimate uses the same two $L^3_J L^6_x$ bounds on
the whole interval. The first estimate also holds with a
spatial $P_j$ on the potential by using $n=0$ in the output
test and polarizing after projection. Here the upper bound is
for the full potential, with a fixed multiplier constant if
needed. Time reversal of the initial flat test and integration
from the other face give the same examples backwards.

At $M\simeq\lambda^{2/3}$ choose the fixed prefactor small
enough for $M(1+Md)\le C_0\lambda$. Summing (B8) with weights
$\min(M,\mu_l)/\sqrt M$ gives
$\mathcal J(I)\lesssim M\lambda^2(1+j)A_\lambda^2
\lesssim a_\lambda^2\lambda^{-2/3}(1+j)$.
Thus $D^2+(\lambda/M)\mathcal J(I)=o(1)$ in [L5](L5.md).
For $p=0$ taking $a_\lambda=a_*/\sqrt{1+j}$ also gives the old
$\mathcal I(I)\lesssim a_*^2\lambda^{-1/3}$ while keeping (7).
For general tilts the smaller specified amplitudes already do so.

## What is still needed on a graph

For a true optical function $u$, $L'=H_qdu$, $L=bL'=T+N$,
the principal tensor $du\otimes du$ selects
$b^{-2}\Theta(L,L)$ from the other field. In the coarea
$dV_{\mathbf g}=n\,dt\,d\mu_g=nb\,dt\,d\mu_\gamma\,du$
the squared slot therefore has weight $nb^{-3}$ on each sheet.
Here $d\mu_\gamma$ is section area. The reversed representation
requires the corresponding slot of the first field. In the
flat model [M0-04, (5)](M0-04-flat.md) the exact flux has
weight $(1-\omega\cdot\omega')^3$ on squared inputs. The
fourth power before change of variables loses one power to
the sheet Jacobian. Taking a square root and integrating a
cap of aperture $\theta$ at separation $O(\theta)$ gives
the $\theta^4$ gain in spacetime $L^2$.

Even for a proposed exact optical decomposition into velocity
caps one would have to justify a trace such as
$$
 \sup_{r}\left(\int_{I}\int_{\Sigma_t\cap\{u=r\}}
 nb^{-3}|\Theta_{\kappa'}(L,L)|^2\,d\mu_\gamma\,dt\right)^{1/2}
 \stackrel{?}{\lesssim}\theta^3\mathcal E_{\kappa'}
$$
for the homogeneous contribution of a partner cap $\kappa'$
with input energy $\mathcal E_{\kappa'}$ and controlled errors.
This is a test for such a proof. The corrected phase
$\widetilde u$ is only approximately optical. Neither a change
of sheets nor a trace estimate follows from integrated principal
and wave errors. Differentiating a scalar representation twice
also introduces derivatives of its amplitude and phase gradient.
The varying contraction, the Codazzi sources and transfer to all
components require estimates of their own. Even a flat flux bound
does not yield (M0.2) by the angular sum.

The first failed line is (M0.2). Formula (7) rules out replacing
the right side on the first interval by
$C\lambda^{-1/3}H_{2/3}(J)^2$ uniformly. The full (M0.1),
the pairing (M0.3), the general positive sum and any strict
bootstrap improvement remain open. Revisit the positive sum at
interval counting and the graph estimates at Jacobi stability.
This calculation is independent of the main proof.

## Local versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [M0](M0.md) | A–C | BABAB7C2EDEA |
| [Conventions](../notes/notation.md) | Chart, measures and projections | F19C3033D2F3 |
| [M0-01](M0-01-slope.md) | (B3), (B6)–(B8) | B243BBADBE83 |
| [M0-02](M0-02-audit.md) | (R2)–(R4), cap truncation | 3EA64DD3DFEB |
| [M0-04](M0-04-flat.md) | (1)–(6), (10)–(11) | 63D619FC11F0 |
| [L5](L5.md) | Interval hypotheses | AF32E02D13A1 |
