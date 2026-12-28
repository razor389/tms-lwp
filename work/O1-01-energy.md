# O1-01 · A priori graph energy and control norm

21 December 2026 · [Optical lemma](O1-01.md) · [One-form estimate](O1-01-oneform.md) · [Frame](F2-01-frame.md) · [Transfer](F2-01-transfer.md)

## Smooth-branch consequence

On any closed interval $J=[t_0,t_1]\subset[0,1]$ take a smooth scalar
timelike minimal graph in the original graph coordinates. Write
$$
 q=d\phi,\qquad e=\sup_{t\in J}\|q(t)\|_{H^{7/4}_x},\qquad
 B(t)=\|q(t)\|_{B^{1/2}_{\infty,2}},\qquad X_J=\int_J B(t)^2\,dt .
$$
There are fixed constants $e_*>0,C<\infty$ such that if $e\le e_*$
and $X_J<\infty$, then
$$
 \boxed{\displaystyle
 e+\sqrt{X_J}\le C\|q(t_0)\|_{H^{7/4}_x}.} \tag{E1}
$$
Only finiteness of the time integral is assumed. It is automatic for
approximants with $q\in L^\infty_J H^2_x$ by spatial Bernstein.
No quantitative higher norm enters the constants. The assertion is a
bound throughout the smooth lifespan under a smallness bootstrap.
For smooth solutions continuous in $H^{7/4}$ with finite $X$ on compact
subintervals of existence, data of size at most $e_*/(2C)$ strictly
improve this bootstrap on each such interval of length at most one.
Restoring the spatial $L^2$ norm of $\phi$ costs
$\|\phi(t_0)\|_2+\int_J\|q(t)\|_2dt$ when the initial height is in $L^2$.
This argument does not by itself give persistence of arbitrarily high
smoothness, a common smooth lifespan or convergence of approximants.
The preceding F0–F2 and O1 calculations apply with $J$ as the entire
time domain. They use only its slice bounds, one-sided traces and
kernels supported inside the relevant intervals. No extension of the
solution to a longer interval is required.

## Control of the time integral

Take $\delta$ small enough for [the output estimate (W1)](O1-01-oneform.md)
for the fixed spatial profiles used below. Constants with this choice
are allowed to depend on $\delta$. The optical cutoff for frequency
$\lambda=2^j$ is $M\simeq\lambda^{2/3}$. The frame in the following
transfer is truncated at $\lambda$ itself. These are different operations.
Set $s=3/4$, $r=\lambda^{-1}$ and take $j\ge1$.
On any interval $I\subset J$ with $|I|,X_I\le\delta\lambda^{-1/3}$,
we claim
$$
 \|P_j\partial_i q\|_{L^2_I L^\infty_x}
 \lesssim e\,\lambda^{1/4}\sqrt{\log(2+\lambda|I|)},\qquad 1\le i\le3 .
 \tag{E2}
$$
The projection here is the spatial multiplier of (B1). For $|I|<C_* r$
with a fixed large $C_*$ the claim follows by Bernstein from the slice
$H^{3/4}$ bound with factor $\lambda^{3/2-s}\sqrt{|I|}$.

For longer intervals use $f_{ab}=\Theta(Z_a,Z_b)$ and the quantities
of [F2-01-frame (F3)–(F12)](F2-01-frame.md). On $I$ the envelope
$\Omega$ there is bounded in $\ell^2$ by $Ce$ by the absorption in
[F2-01 (6)](F2-01.md), since $X_I$ is small. In particular it is
bounded at every individual index. The transfer of a fixed compact
mean-zero profile $\psi$ at scale $r$ from
[(T4)–(T7)](F2-01-transfer.md) gives on each half $I'$ of $I$
$$
 P_r^\psi f=\mathcal T_j[K_{Z^{(j)}(t,x)}]f+R,\qquad
 \|R\|_{L^2_{I'} L^2_x}\lesssim e\,r^{5/4}. \tag{E3}
$$
The error norm follows from (T5), (T7) before the time trace.
Choose $\psi=-\Delta\kappa$ with $\kappa$ an even nonnegative smooth
bump of unit integral in a sufficiently small fixed ball. Then the
multiplier of this convolution is bounded away from zero on the
unit-scale support of $P_j$. Thus there is a fixed smooth annular output
profile defining $Q_\lambda$ with
$P_j f=Q_\lambda P_r^\psi f$. This inversion only uses a compact
annulus away from zero. Fix $C_*$ large enough for both half kernels.

For every fixed profile $K$ in the parameter series of (T7), form the
four scalar one-forms
$$
 G_{K,b}=(\mathcal T_j[K] f_{ab})\,\zeta^a .
$$
By (F10), (F6) and the envelope bound,
$$
 \sup_{I'}\|G_{K,b}\|_2+
 \|(\operatorname{div}_{\mathbf g},d)G_{K,b}\|_{L^1_{I'}L^2_x}
 \lesssim \|K\|_{C^1}\,e\,r^s .
$$
The estimate (W1) applies to $Q_\lambda G_{K,b}$ on $I'$.
To pass to the reconstructed sum in (E3), the outside coefficients are
products of $Z$ and bounded Fourier factors in the 16 entries of
$Z^{(j)}$. At parameter index $\nu$ they have spatial $C^{1/2}$
seminorm at most $C(1+|\nu|)B$. For $Z$ use (F3). For the partial
frame use its gradient bound at separations below $r$ and the tail
estimate of (F1) above $r$. If $A_\nu$ is such a coefficient, then
$$
 \|[Q_\lambda,A_\nu] G(t)\|_\infty
 \lesssim (1+|\nu|)\lambda B(t)\|G(t)\|_2
$$
by the $L^2$ norm of the kernel times $|x|^{1/2}$. This estimate needs
no Fourier localization of the commutator output. The profile norms
$O((1+|\nu|)^{-20})$ in (T7) are summable with this additional factor
in 16 dimensions. The remainder in (E3) costs
$C\lambda^{3/2} e r^{5/4}=C e\lambda^{1/4}$
after the output multiplier. Combining the bounds on both halves proves
(E2) with $P_j f$ in place of $P_j\partial_i q$.

Finally $\partial_i q=\sqrt Q\,\Theta_{i\cdot}=A(q,Y) f$.
By (F3), $[A]_{C^{1/2}}\lesssim B$ and
$\|f\|_4\lesssim e$. The kernel of $P_j$ times $|x|^{1/2}$ has
$L^{4/3}$ norm at most $C\lambda^{1/4}$. Thus
$\|[P_j,A]f(t)\|_\infty\lesssim\lambda^{1/4} B(t)e$ directly.
This proves (E2) on the original projected inputs.

Invert one spatial derivative on the annulus with an enlarged smooth
cutoff of integrable kernel. We obtain
$$
 \sqrt\lambda\,\|P_j q\|_{L^2_I L^\infty_x}
 \lesssim e\,\lambda^{-1/4}\sqrt{\log(2+\lambda|I|)}.
$$
For each $\lambda$ separately split $J$ by $dt+B^2dt$ into at most
$1+\delta^{-1}\lambda^{1/3}(|J|+X_J)$ slabs.
After summing **squares** over the disjoint time intervals,
$$
 \sqrt\lambda\,\|P_j q\|_{L^2_J L^\infty_x}
 \lesssim_\delta e\,(1+X_J)^{1/2}
               \lambda^{-1/12}\sqrt{\log(2+\lambda)} . \tag{E4}
$$
The unit block costs $Ce$ by Bernstein and $|J|\le1$.
The series $\sum_{j\ge1}2^{-j/6}\log(2+2^j)$ converges.
The norm convention of F0-01 puts the nonnegative sum inside the time
integral, so
$$
 X_J\le C_\delta e^2(1+X_J),\qquad X_J\le2C_\delta e^2
 \quad\text{if } C_\delta e_*^2\le1/2 . \tag{E5}
$$
This is where initial finiteness is used. The argument neither assumes
a bound for $X_J$ independent of the approximation nor counts the total
number of concentration events.

## Returning to the initial energy

We give this step because the time averages in (F11) alone would still
leave the slice supremum on the right. By (E5) make $e_*$ small enough
for [F2-01 (6)](F2-01.md) to apply on $J$ itself. Then in the notation
of (F5) the sequences $e_k,a_k^*,\Omega_k$ all have $\ell^2$ norm
at most $Ce$ on $J$. Here $e_k=2^{sk}\sup_J\|P_k f\|_2$.
We will use a second family of graph averages with a short **time**
support relative to the spatial scale. Its constants are chosen after
the bound (E5).

Fix $0<\eta<1/16$. Let $k$ be a smooth function of integral one in
$(1,2)$ and use the same $\psi$ as above. In the graph averages (F7)
use
$$
 K_\eta^\pm(\theta)=\eta^{-1} k(\pm\theta^0/\eta)\psi(\theta_{\rm sp}).
$$
Use a smooth nonnegative unit-mass normalizing profile in the same
time range with a fixed spatial bump in place of $\psi$.
For $8\eta r\le |J|$, take the positive sign on the first half and
the negative sign on the second. By (F7) the argument is within
$C e^2$ of the flat argument in scaled coordinates on the fixed box.
For $C e_*^2\ll\eta$ the translated times are inside $J$ for each half.
The proof of (F8)–(F10) applies with constants depending on $\eta$.
The normalizing mass stays comparable to one by decreasing $e_*$ if
needed. For $F_j^\pm=\mathcal T_j[K_\eta^\pm]f$ on the corresponding
halves we have
$$
 \left\|\left(2^{sj}\sup_{t\ \mathrm{in\ half}}
     \|F_j^\pm(t)-P_r^\psi f(t)\|_2\right)_{8\eta r\le|J|,\ j\ge1}
       \right\|_{\ell^2}
 \le C\eta^s e+C_\eta e^3 . \tag{E6}
$$
Indeed the raw graph kernel including density differs from the flat
one by $C_\eta e^2 r^{-4}$ on a fixed box by the small slope and the
horizontal deviation of the frame. The flat profile has zero total mass.
After normalization, the difference still has this bound and kills
constants. Subtract $f(t,x)$ and use (F5) to get $C_\eta e^2\Omega_j$
after weighting. This compares with the flat spacetime average.

For the remaining difference from the purely spatial kernel, the time
translation is at most $2\eta r$. By the derivative estimate above (F5),
$$
 2^{sj}\|f(t+\Delta t)-f(t)\|_2
 \lesssim \sum_{l\ge0}
     2^{s(j-l)}\min(1,\eta 2^{l-j})\,a_l^* .
$$
The discrete kernel has $\ell^1$ norm $O(\eta^s)$ by splitting at
$2^{l-j}=\eta^{-1}$. The flat averaging kernel has fixed $L^1$ norm
independent of $\eta$. This proves (E6). The two different one-sided
values at the midpoint are each compared to the **same** spatial average.

For each high index apply the ordinary current to
$(F^\pm_{j,ab}\zeta^a)_b$ on its half. By (F10), the sum in $\ell^2$
of the $2^{sj}$-weighted $L^1_t L^2_x$ divergence and curl norms is at
most $C_\eta e X_J$. The energy bound (W2) with the initial time of
that half thus propagates the array with an absolute multiplier on
the initial norm and $C_\eta e X_J$ total weighted error in $\ell^2$.
In this application (W2) needs only $X_J\le1$, as follows directly
from its proof. Use (E6) throughout both halves, including each one-sided
endpoint at the midpoint. At $t_0$ the sum of the squared
$2^{sj}$-weighted spatial averages is at most $C\|f(t_0)\|_{H^s}^2$
by Plancherel, the quadratic zero of the multiplier at zero and rapid
decay at infinity. Invert $\psi$ on each output annulus as for (E3).
All multipliers on the initial and $C\eta^s e$ terms are independent
of $\eta$.

For $8\eta r>|J|$ compare each $P_j f(t)$ to $P_j f(t_0)$ directly
with its time derivative, costing at most $C\eta a_j^*$ after weighting.
At $j=0$, the unweighted Codazzi current for $\Theta(\cdot,Y_a)$ gives
$\sup_J\|\Theta\|_2\lesssim\|\Theta(t_0)\|_2$ by Gronwall with $X_J\le1$.
Combining all ranges gives
$$
 \|(2^{sj}\sup_J\|P_j f\|_2)_j\|_{\ell^2}
 \le C\|f(t_0)\|_{H^s}+C\eta^s e+C_\eta(e^2+X_J)e . \tag{E7}
$$
Finally $q_t=\sqrt Q\,\Theta_{0\cdot}$ controls the spatial $L^2$
norm of $q$ by integration in time. The other derivatives
$\partial_i q=\sqrt Q\,\Theta_{i\cdot}$ are controlled in $H^s$ by
the $H^{7/4}$ frame multipliers of (F3). At the initial time the solved
graph equation and the same multipliers give
$\|f(t_0)\|_{H^s}\lesssim\|q(t_0)\|_{H^{7/4}}$.
We conclude that
$$
 e\le C\|q(t_0)\|_{H^{7/4}}
           +C\eta^s e+C_\eta(e^2+X_J)e .
$$
Choose $\eta$ to make the second coefficient at most $1/4$ and only
then decrease $e_*$ to make the third at most $1/4$ by (E5).
All earlier fixed threshold requirements remain valid. This proves
(E1), with the singleton case immediate.

On this same solution $q\in C(J;H^{7/4})$. Indeed the individual $P_k f$
are continuous in $L^2$ by (F4) and the square sum of the weighted
suprema makes the tails uniformly small in $H^{3/4}$. Thus
$f\in C(J;H^{3/4})$. For the coefficient fields $q,Z-I_4$,
the bounds in $L^\infty H^{7/4}$ and on their time derivatives
in $L^\infty H^{3/4}$ give continuity in $H^{7/4-\nu}$ for
$0<\nu<1/4$ by interpolation. This space still multiplies $H^{3/4}$.
Apply the identity for $\partial_i q$ above and time continuity in
$L^2$ to obtain the assertion. This is continuity in time for a given
solution. It leaves continuity in the data open.
