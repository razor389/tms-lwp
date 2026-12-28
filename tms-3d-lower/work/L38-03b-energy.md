# L38-03b · Independent audit of vertical variation energy

26 December 2026 · [Card](L38.md) · [Derivation](L38-01-energy.md)
· [Conventions](../notes/notation.md)

**Assessment.** I support (2) and (19) of L38-01 under the reviewed
inputs. I found no blocking step in §§2–7. The first failed extension
at equality is (20) with only the stated count norm. Section 6 below
gives a narrower sufficient trace condition for that step. I checked
the vertical and normal equations and the high frequency cost before
reading the proposed argument, then recomputed the recurrence,
increments, propagation and observation for its specific column.

Use the common slice-preserving chart $y=C_p X_{\rm phys}$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $P=p+C_p^T q$, $q=dF$,
$a=a_q=Q(P)^{-1/2}$ and $Q(P)\ge3Q_p/4$. Keep $T=-nHdt$,
$H=\mathbf g^{-1}$, $\partial_t=nT+n^2 H^{0i}\partial_i$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$, $\varrho=a_0/a$.
All norms below use positive components and $dx,dt$.
Let $I=[-1,1]$ and take either closed half $J$ with initial face zero.
For $r=1+\gamma$, $2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$, set
$\varepsilon_*=\sqrt\Delta$ for $\Delta>0$ and $1$ at equality.
Use the fixed L13 profiles with spatial projections $P_j$,
$\mu_j=2^j$ and the ball at zero. For $U=I,J,\{0\}$ write
$$
 t_j(z,U)=\mu_j^\gamma\sup_U\|P_jz\|_2,\qquad
 |z|_U=\|t(z,U)\|_{\ell^2}
 +1_{\{\Delta=0\}}\|(\sqrt{1+j}\,t_j(z,U))_j\|_{\ell^6}.
$$

For all L27 smooth backgrounds with $A_r(q(0))\le c\varepsilon_*$
as in L37 and all homogeneous vertical waves with smooth compact
traces, $|dv|_I\lesssim|dv|_{\{0\}}$. The same holds for
$z=q^1-q^0$ between any two such backgrounds, including the L31
limits. At equality both comparisons give $X_a(I)$ from $H^a$ for
$0<a<2/3$ with cost $O(a^{-1}+(2/3-a)^{-1})$. Here $c$ is sufficiently
small depending only on the plane bounds and fixed profiles. The
first constant is uniform in $\gamma$, orientation, truncations and
higher norms. At strict orders $|z|_I=\|z\|_{X_\gamma(I)}$ controls the
requested supremum. At equality the additional weight on the
**difference or variation** is essential to the proof as written.

## 1. The signed identity and the auxiliary ambient vector

With $A=aH$, $z=dv$ and $\pi=-A^{0\beta}z_\beta$ the homogeneous
equation gives $\partial_t\pi=\partial_i(A^{i\beta}z_\beta)$.
The momentum of $P_jv$ equals $P_j\pi+[P_j,A^{0\beta}]z_\beta$,
so the commuted forcing is $-\partial_\alpha([P_j,A^{\alpha\beta}]
z_\beta)$, including differentiation of both factors in the time
commutator. The identity $\varrho a=a_0$ gives
$$
 \partial_\alpha(A^{\alpha\beta}z_\beta)
 =a\square_{\mathbf g}v+2H(da,z)
 =(\square_{\mathbf g}+\mathcal V)(av),\qquad
 \mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta},
$$
using L28 for the vertical normal component. Even at unit time the
two equal high factors of $\Theta$ estimated in $L^4_t L^4_x$
and a ball $av$ in $L^\infty_{t,x}$ cost the power
$2(7/12-\gamma)+\gamma=7/6-\gamma>0$ after weighting the high output.
This tests an absolute estimate only.

For any tangent vector $X$ put $Z=av$, $W=dZ+\Theta(\cdot,X)$ and
$R_{\alpha\beta}=\mathbf D_\alpha X_\beta-Z\Theta_{\alpha\beta}$.
Codazzi and vanishing trace give, on the exact graph,
$$
 \begin{aligned}
 \mathbf D^\alpha W_\alpha
 &=-\mathcal VZ+\Theta^{\alpha\beta}
                (R_{\alpha\beta}+Z\Theta_{\alpha\beta})
   =\Theta^{\alpha\beta}R_{\alpha\beta},\\
 (dW)_{\alpha\beta}
 &=\Theta_\beta{}^\sigma R_{\alpha\sigma}
       -\Theta_\alpha{}^\sigma R_{\beta\sigma}.
 \end{aligned}
$$
The two quadratic curl terms agree by symmetry. These identities
use the full $\mathbf D X$. They impose no equation on $X$.

To check the choice in (5), write $E_{\rm v}=(0,1)$ for the ambient
vertical vector. L13 gives $E_{\rm v}=\mathcal E_sU_s+a_s\nu_s$.
Hence the functional $h-(\ell+s)(\xi)$ on $(C_p^{-1}\xi,h)$ equals
$\bar m(Y,\nu_s)/a_s$. Changing $s_{j-1}$ to $s_j$ subtracts
$q_j(\xi_{j-1})$ from its old value. Adding $\eta_j\nu_{s_j}$ then
adds $\eta_j/a_{s_j}$, forcing exactly (5). At the limit
$Y=\mathcal E_q\xi+v E_{\rm v}$ gives $X=\xi+v U_q$ and
$W=a(z+(\partial q)\xi)$ by $da=-a(\partial q)U_q$.
Projection of $\partial_\alpha Y^{[j]}$ onto the new tangent
column kills $\partial_\alpha\eta_j$ and gives
$$
 \Delta_jR_{\alpha\beta}
 =q_{j,\beta}\partial_\alpha h_{j-1}
    -a_{s_j}\eta_j\,\partial_\alpha s_{j,\beta}.
$$
This holds even when $s_j$ fails the graph equation. The trace
and curl of $w_a=W(e_a)$ acquire respectively
$m^{ca}W(\mathbf D_{e_c}e_a)$ and $W([e_c,e_a])$ with plus signs.
In passing from averaged scalars back to a form these terms have
minus signs.

## 2. The two time differentiations in (8)

Use the sequences $b,\mathfrak z,f$, the norms $\mathcal N,M,C$
and the brackets of L38-01 (1), (3), §3. L27 on each half gives
$b_*^2=\int_J B^2\lesssim c^2+c^6$. L25 eq:cnt-prop with
$a_l^0=\mu_l^{1+\gamma}\|P_lq(0)\|_2$ gives
$(\mu_j^\gamma b_j)^2\lesssim\sum_l2^{-|j-l|/4}(a_l^0)^2$.
Multiplication by $1+j$ costs at most $(1+l)(1+|j-l|)$.
Young in $\ell^3$ therefore gives the claimed endpoint part of
$E_*=\mathcal N(b)\lesssim c\varepsilon_*$ after the block suprema.

Differentiating the solved equation gives
$\partial_t z=\mathsf A^i(q)\partial_i z+\mathsf B z$ with
$\mathsf B z=d\mathsf A^i_q[z]\partial_iq$.
For input $z_k$, $k\le j$, the $L^2$ cost is
$O(\mu_k\mathfrak z_k)$ since $\|\mathsf B\|_3\lesssim E_*$.
Above $j$ the divergence of $\mathsf A^i z_k$ costs
$O(\mu_j\mathfrak z_k)$ after projection. Both the coefficient
derivative and $\mathsf B$ give $L^{6/5}\to L^2$ at this same power.
For the supremum bound below $j+6$ the $L^3\to L^\infty$ cost
on the product is $\mu_j$. Above $j+5$ the coefficient below
$\mathsf S_{k-4}$ cannot return. Telescoping in the slope and
applying respectively two and one spatial derivatives gives
$$
 \begin{aligned}
 \|(1-\mathsf S_{k-4})\mathsf A^i\|_2
 &\lesssim\sum_l\min(1,(\mu_l/\mu_k)^2)\mu_l^{-1}b_l
 \lesssim E_*\mu_k^{-1-\gamma},\\
 \|(1-\mathsf S_{k-4})\mathsf B\|_2
 &\lesssim D_k(b)\lesssim E_*\mu_k^{-\gamma}.
 \end{aligned}
$$
Thus the remaining sum divided by $\mu_j^{3/2}$ costs
$O(E_*\sum_k\mu_k^{1/2-\gamma}\mu_k^{-1/2}\|z_k\|_\infty)$,
bounded by $O(E_* C)$ even at the ball. This reproduces (9).

Fix $v$ once in $L^6$ as in L28. The spatial gradient inverse
on annuli and Bernstein give
$\sum_l\|v_l\|_\infty\lesssim M$ since $\gamma>1/2$.
Use $\|v_0\|_\infty\lesssim\|v\|_6$ on the ball.
The highest old derivative in (5) has norm factor $1+O(d_l)$.
The new costs through order two are bounded respectively by
$$
 \|v_l\|_\infty+M d_l,\qquad
 \|z_l\|_\infty+M\Lambda_l,\qquad
 \mu_l^{3/2}C .
$$
Indeed the last cost uses (9) for $\partial z_l$, L14
eq:src-residual for $M\partial^2 s_l$, and
$\Lambda_l\sqrt{\mu_l} C\lesssim\mu_l^{3/2}E_* C$ for a mixed term.
The first derivative estimates follow first by convolution with
$2^{-|l-k|/2}$ for $\Lambda_l/\sqrt{\mu_l}$ and then by the
one-sided half-power kernel for the partial sums. Consequently
$\|\partial Y^{[l]}\|_\infty/\sqrt{\mu_l}$ has $\ell^2$ norm
$O(C)$, and $\|\partial Y^{[l]}\|_\infty\lesssim\mu_l M$ by
Bernstein. The second derivative costs sum geometrically.

In $\Delta_j R$ put $q_j$ or $\eta_j$ in the $L^2$ bracket
at costs $b_j/\mu_j$ and $(\mathfrak z_j+M b_j)/\mu_j$ for
$j\ge1$. The partners cost $\sqrt{\mu_j} C$ and
$\sqrt{\mu_j}B$ in the supremum bracket. For the undifferentiated
sum use Cauchy–Schwarz on $\sqrt{\mu_l}d_l$ against
$\|\partial h_{l-1}\|_\infty/\sqrt{\mu_l}$ and on
$\sqrt{\mu_l}\|\eta_l\|_\infty$ against $\Lambda_l/\sqrt{\mu_l}$.
The differentiated increments cost $O(\mu_l BC)$ each.
This proves both parts of (10) using actual $\partial_t s_l$.
There is no need for $\|\partial_t^2 s_l\|_2$.

The array $\mathsf P^{[j]}$ in $w^{[j]}$ and the outside
$\Theta$ in the source instead use the solved row. L14
eq:src-pair bounds its supremum bracket by $\Lambda_j$ and
its increment in the $L^2$ bracket by $O(b_j)$.
Thus the $w$ increment costs
$O(D_j(\mathfrak z)+M b_j)$ by (9) and (5).
For the source, the two delicate products have bracket costs
$$
 \begin{aligned}
 [\mathsf P^{[j]}\Delta_j R]_{j,2}&\lesssim
 B C b_j+B^2(\mathfrak z_j+M b_j),\\
 [(\Delta_j K) w^{[j-1]}]_{j,2}&\lesssim
 (b_j/\mu_j)(B^2+\sqrt{\mu_j}B)
                   \min(\mu_j M,\sqrt{\mu_j}C)
 \lesssim b_j(B^2 M+BC).
 \end{aligned}
$$
Here $K$ includes normalization and its actual time derivative.
The other two differentiated factors pair $b_j$ with $BC$ or
$f_j$ with $B^2$. An outside coefficient difference costs
$O_G(b_j/\mu_j)$ against $\Lambda_j BC$ or $\mu_j M B^2$.
Take the constant background value of coefficients at $-1$.
At $j=0$ use the $L^2$ bracket on $\mathsf P^{[0]}$ or
$w^{[0]}$, never on $v_0$. This proves (8), also for the density
and the inverse time matrix. Smoothness identifies the limits.

## 3. Recovery and propagation

For the $L^2$ multiplier in §4 a single output derivative gives
$\mu_l/\mu_j$ on $l<j$ by $\|\partial_x D\|_3$ and Bernstein.
For $\mathcal C$ the upper inputs $l>j+5$ require the coefficient
tail. The output kernel from $\mu_l^{-1/2}\|P_ly\|_\infty$ costs
$O(\mu_j\mu_l^{-1/2-\gamma})\le O(2^{j-l})$.
On $l\le j+5$ the kernel $O(2^{(l-j)/2})$ suffices.
For $\xi$ two scaled spatial derivatives on $\Delta_l Y$ cost
$O(\mu_l^{-1}(\mathfrak z_l+M b_l))$ in $L^2$, $l\ge1$.
In fact the old spatial derivatives of order $d\le2$ cost
$O(\mu_l^d M)$ in supremum by the same recurrence with only
spatial Bernstein. On the ball the two positive derivative orders
cost $O(M)$ in $L^2$ by differentiating $a_{s_0}\nu_{s_0}v_0$.
High pass inversion and interpolation of the gradient between
$L^2$ and $L^6$ prove the tail and $L^3$ requirements. Hence
(11) holds in both directions as stated, also for $dZ$ by the
same argument with $v$. The small multiplier error is $O(E_* M)$.

For $r'=\mu_j^{-1}$ put $d_j^*=D_j(f)$,
$H_j=B^2d_j^*+BC D_j(b)$, $h_j^*=\int_J H_j$.
At each fixed displacement within $r'$ the lower increments of
(8) gain $r'\mu_l$ by the straight segment and the upper ones
cost two values. The time integral of the source is taken before
displacement integration. This gives (12) and the pointwise
projection bounds by one spatial derivative or zero kernel mean.
For $\psi_{r'}*$ in (13) the L19 choice $\psi=-\Delta g_*$
provides the needed zero mean.
The ball $P_0$ uses only the value bounds. Solving the trace
and mixed curls gives $\mathcal D$ at the identity frame.
The coefficient error in $L^\infty$ and its spatial derivative
in $L^3$ cost $O(\delta_p)$ by L19. Moving the
spatial derivative outside high inputs as for (9) yields
$O(\delta_p\mu_j D_j(d^*)+H_j)$ in (13).

For the two L18 averages the kernels, the difference from flat
in coordinate measure and the commutator in graph measure all
annihilate constants. The time integral of the commutator
majorant at fixed displacement costs $O((r')^{-4}b_*^2)$.
Thus the source and coframe errors of $G_*=e^{-T}\mathcal T w$
cost $O(h_j^*)$ in $L^1_t L^2_x$, including the six curls.
The time density of the L16 current integrates to
$2\int_{\Sigma_t} S[G_*](T,e_0)d\mu_g$, with positive upper
face. The regularized square root in eq:cur-comparison gives
norm change $O(\delta_p d_j^*+h_j^*)$. Integration of (13)
for $|\tau|\le r'$ costs $O(\delta_p D_j(d^*)+h_j^*)$.
The two L19 test symbols have equal moduli on the two wave
and two stationary modes. Compare their norms once at the
midpoint and recover $P_j$ only afterwards. The initial leakage
kernel after weighting decays with exponents $2-\gamma,2+\gamma$,
allowing also $\sqrt{1+|j-l|}$. On the ball use (13) for unit
time. Since
$$
 \mathcal N(D(d^*))\lesssim M,\qquad
 \mathcal N(h^*)\lesssim b_*^2 M+E_* b_* C_*,
 \qquad C_*=\|C\|_{L^2(J)},
$$
this proves (15)–(16) without moving a supremum outside its block.

## 4. The observed projection

On each L25 piece $K$ of length $d\ge r'$ rebuild the averages
on its closed halves. The first L24 estimate applies to their
forms by (14), with unrestricted inputs and the original optical
anchor for $K$. For recovery fix $t$ and subtract
$w^0=\mathsf S_{j-4}w(t)$, zero below $j=4$. The symbol bounds
and (12) give $\|w(s)-w^0\|_2+r'\|\partial_xw^0\|_2
\lesssim d_j^*$ for $|s-t|\le r'$.
With $g'=w-w^0$, use the matrices $C^\alpha$ of L38-01 §6.
For matrices $C_f^\alpha$ frozen at the L24 pair $(v,A)$,
put $U=P_jg'$, $R^\alpha=P_j((C^\alpha-C_f^\alpha)g')$
and $Z'=U+(C_f^0)^{-1}R^0$. Direct projection yields
$$
 C_f^0\partial_t Z'+C_f^l\partial_l Z'
 =P_j\big(\varrho\mathcal S'+(\partial_\alpha C^\alpha)g'
                      -C^l\partial_lw^0\big)
   +\partial_l\big(C_f^l(Z'-U)-R^l\big).
$$
In particular no time derivative of $R^0$ is estimated.
The first two terms cost $O(H_j)$ in spatial $L^2$ by (8)
and $\partial_\alpha(\varrho e_c^\alpha)=O(B^2)$.
The constant part of the last projected product vanishes.
Its local mean error costs
$O((|p|+E_*)\omega_{jb}\mathcal A_{r'}(\partial_xw^0))$
for duration at most $r'$. Restoring $U$ at the ends uses the
same freezing error times the mean of $g'$. The projected group
and $r'\partial_x$ of it have uniformly integrable kernels for
these shifts. On $w^0$ the difference of average kernels gains
$r'$ by zero integral. The inverse of L24 eq:trf-inverse persists
by closeness to the flat matrices, including both stationary
modes. Finally freeze $e^T$ in $\mathcal T w=e^TG_*$ before the
convolution. The resulting cell error in $L^\infty_x$ is bounded by
$$
 C'\lambda^{3/2}\left((|p|+E_*)\omega_{jb}d_j^*
                     +\int_{W_b}H_j\right),\qquad \lambda=\mu_j .
$$
The square sum of $\omega_{jb}$ and the bounded overlap for
the integrals give $O(\lambda(d_j^*+h_j^*))$ in $L^2_K L^\infty_x$.
For $d<r'$ Bernstein gives (17) since
$\log(1+\lambda d)\simeq\lambda d$.

The cuts use the additive length, defect and mass costs of L25.
For $M_{\rm c}\le\lambda$ they ensure
$M_{\rm c}(1+M_{\rm c}d)\le2\lambda$.
The two signs in L24 refer to the same future coarse branch
$L'=H_{s_k}du$, $bL'=T_{s_k}+N_{s_k}$. The aperture and
transverse radius are $\min(1,(\lambda d)^{-1/2})$ and
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M_{\rm c}^{-1}$.
The original projected fields are summed over pieces. Even for
many concentrated bursts the count is
$N_j\lesssim1+\lambda^{1/3}R'_j$,
$\|R'\|_{3/2}\lesssim b_*^{4/3}$.
After division by $\sqrt\lambda$ the exponents on
$y_j=\mu_j^\gamma(d_j^*+h_j^*)$ are $1/2-\gamma$ and
$1/2+1/6-\gamma=-\Delta$ before the logarithm.
Thus (18) gives $\varepsilon_* C_*\lesssim M+E_* b_* C_*$
using $\ell^3\cdot\ell^6\subset\ell^2$ at equality and the
ball Bernstein bound. Absorb here with $E_*/\varepsilon_*
\lesssim c$, then in (16). Smoothness gives finiteness before
absorption. Neither argument needs the desired variation estimate
as a graph input.

## 5. Smooth and completed comparisons

For fixed smooth endpoints, convexity and L27 give uniform
smooth bounds along the trace segment. Write
$h=q_{\theta+\delta}-q_\theta$. L29 eq:cmp-solved gives
$\|h\|_{C_I H^{m+1}}\lesssim_{m,\rm pair}|\delta|$
at any fixed $m\ge0$ by the differentiated symmetric energy.
In the quotient equation the error equals
$$
 \delta^{-1}\big[(\mathsf A^i(q+h)-\mathsf A^i(q))
       \partial_i h+
  (\mathsf A^i(q+h)-\mathsf A^i(q)-d\mathsf A^i_q[h])
       \partial_iq\big].
$$
Using the same estimates at higher orders gives
$O_{m,\rm pair}(|\delta|)$ in $C_I H^m$.
The common trace cancels between quotients. Energy for their
difference gives convergence and the stated first order error.
Closure and the flux derivative pass to the limit, with the
height chosen once modulo constants. The shrinking ball energy
for the positive L29 symmetrizer identifies arbitrary smooth
compact-trace solutions. This also gives linearity at fixed
background for the compatible projected traces.

At equality an input $P_k z(0)$ costs at most
$C'\sqrt{1+k}\,\mu_k^\gamma\|P_kz(0)\|_2$ by finite overlap.
L28 at order zero and (2) then give the minimum in §7.
After weighting by $2^{a(j-k)}$ use $2^{-a(k-j)}$ below $k$
and $2^{-(\gamma-a)(j-k)}$ above $k$. Each output supremum
is taken before Young's inequality. The order zero limit
identifies the sum. On the trace segment $m=3$ bounds both
path norms of the error. The total mesh error is
$O_{\rm pair}(1/N)$ for $N$ steps. Pass to this limit first,
then approximate the two endpoints by compatible cutoffs
with fixed room under L31. The spare derivative controls even
the weighted path difference. This proves comparison within
one chart. A forced variation estimate, a differential on rough
data and physical localization are outside this argument.

## 6. Concentration tests and a restricted repair

On an affine plane $Y=a_0v\nu_0$, $R=0$, $W=a_0z$.
For the formal parallel plane waves $p=0$,
$F=f(x^1-t)$, $v=g(x^1-t)$, all $\xi_j$ are multiples of
$m^{-1}(dx^1-dt)$. Thus $W=z$, and $R$ and $\Theta$ are
multiples of the same null square. Both contractions vanish.
This is an algebraic test since these waves have infinite
transverse extent.

On a time tilt $\ell_0\ne0$ use the exact L14 eq:src-test trace
at cutoff one and dyadic $\lambda=2^k$ with
$A=\eta\lambda^{-1-\gamma}$, reducing $\eta$ by
$(1+k)^{-1/2}$ at equality. L27 gives the common smooth
solution for small $\eta$. L14 eq:src-obstruction gives
$|(\partial_t^2s_0)_{\rm t}(0,0)|=2|\ell_0|A^2\lambda^2$
while $\Lambda_0\simeq A$. The ratio tends to infinity.
The $B$ term used above survives this test. Replacing it
by the first derivative scale alone would fail.

For unrestricted variation data at $\gamma=2/3$ the operator
in (20) has norm $\sup_j\sqrt{(1+j)R'_j}$ on $\ell^2$.
One nonzero entry at arbitrarily large index defeats a bound
from $\|R'\|_{3/2}$, even if that norm is small and fixed.
The tail in L38-01 §8 has weighted sixth power
$O(k\,k^3 k^{-4})=O(1)$ but unweighted square norm of order
$k^{-1/6}$, so a prefactor $\sqrt k$ still costs $k^{1/3}$.
These are numerical tests. They give no failure on solutions.

**Additional sufficient hypothesis for (20).** Retain the
weighted small background and also impose, for example,
$$
 A^\#=\sup_l (1+l)^{3/4}\mu_l^{5/3}\|P_lq(0)\|_2\le1 .
$$
For a fixed smooth graph and unit half $J$ write
$X_l=\mu_l\|P_l q\|_{L^2_J L^\infty_x}^2$ and
$Y^\#=\sup_l(1+l)^{3/2}X_l<\infty$.
With $c_j=\mu_j^{2/3}D_j(b)$, L25 eq:cnt-prop and the first
line of eq:cnt-shift give
$$
 c_j^2\lesssim (A^\#)^2(1+j)^{-3/2},\qquad
 \mathcal J_k(J)\lesssim Y^\#(1+k)^{-3/2}.
$$
At an interior crossing $R'_j=\mathcal J_k(J)^{2/3}$.
If $k\ge j/2$ then $(1+j)R'_j\lesssim (Y^\#)^{2/3}$.
If $k<j/2$, L25 eq:cnt-cross gives
$\mathcal J_k(J)\le16\,2^{3k-2j}\le16\,2^{-j/2}$.
At the two boundaries $R'_j=0$ suffices.
Substitute this into L25 eq:cnt-block on the same half,
using $\lambda^{-1/3}\log(1+\lambda)\lesssim1$ and the ball bound.
It follows that
$$
 Y^\#\lesssim (A^\#)^2\big(1+(Y^\#)^{2/3}\big),\qquad
 Y^\#\lesssim (A^\#)^2+(A^\#)^6.
$$
Consequently (20) holds with a fixed constant on this subclass.
One can omit the variation weight throughout (1)–(18) there,
retaining the original small graph threshold up to a fixed
reduction. The added hypothesis is convex along the initial
segment and changes by at most a fixed factor under cutoffs.
This gives an unweighted $X_{2/3}$ comparison on that subclass.
The original weighted graph condition allows a spike
$a_k^0\simeq c(1+k)^{-1/2}$ and does not imply this repair.
The remaining question is whether the signed source and curl
work can bypass (20) for the whole L38 family.

## Versions checked

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L38.md) | (L38.1), tests 1–4 | D1300C4EAE11 |
| [Derivation](L38-01-energy.md) | §§1–8, (1)–(20) | 2FD37FB184F7 |
| [Frame](../tex/frame.tex) | Lemma 1, eq:frame-vertical, eq:frame-definition | B24472725A08 |
| [Sources](../tex/source.tex) | Lemmas 1–2, eq:src-solved, eq:src-residual, eq:src-pair, eq:src-Ddiff, eq:src-test, eq:src-obstruction | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-path, eq:tr-output | 1738BD775796 |
| [Current](../tex/current.tex) | Lemma 1, eq:cur-current, eq:cur-comparison | 726E074326D3 |
| [Chords](../tex/chords.tex) | Lemma 2, eq:ch-difference through eq:ch-mass | B8FFB05CA7B9 |
| [Propagation](../tex/propagation.tex) | §§2–4, eq:pr-coeff, eq:pr-test, eq:pr-symbol, eq:pr-leak | 38C7D1A39BB5 |
| [Transfer](../tex/transfer.tex) | Lemmas 1–3, eq:trf-freeze, eq:trf-conservative, eq:trf-inverse, eq:trf-w, eq:trf-gain | CD946C94DD26 |
| [Counting](../tex/counting.tex) | Lemmas 1–3, eq:cnt-cross, eq:cnt-opt, eq:cnt-block, eq:cnt-prop, eq:cnt-shift | 4B6C648D4DDB |
| [Construction](../tex/construction.tex) | Lemma 4, eq:sm-common | CF0679C22C1B |
| [Jacobi](../tex/jacobi.tex) | Lemmas 2–3, eq:jac-vertical, eq:jac-forced | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | §2, eq:cmp-solved, eq:cmp-pre | 55FF8359763C |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-small, eq:lim-regularity | 7E3A111AEA50 |
| [Overview](../tex/overview.tex) | Theorem 1, eq:ov-small | 8081BFC7CF03 |
