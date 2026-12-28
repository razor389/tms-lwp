# A4-01 · Observation times, forcing and sharp powers

21 December 2026 · [One-form estimate](A4-01-oneform.md) · [Graph estimates](A4-01-graph.md) · [Question](A4.md)

The interval in [L1-01 (7)](L1-01.md) is essential if the source
is charged only there. We quantify the [connected time test in L1](L1-01.md)
and verify the graph powers without assuming an endpoint flow.

## A free wave with a prescribed output profile

Take $F=0$ on any admissible plane, so in normalized coordinates
$\mathbf g=m=\operatorname{diag}(-1,1,1,1)$. Throughout the lower
bounds and counterexamples for $Q_\lambda$ assume $Q_{\rm out}\ne0$.
For any nonzero smooth scalar annular symbol $b_{\rm out}$ and
interval $K=[t_0,t_0+d]$, $0<d\le1$, there is a band-supported
input $\|f\|_2=1$ at frequency comparable to $\lambda$ such that
$$
 U(t,x)=(2\pi)^{-3/2}\int
   e^{i(x\cdot\xi-(t-t_0)|\xi|)} f(\xi)\,d\xi,\qquad
 \|b_{\rm out}(D_x/\lambda)U\|_{L^{p_1}_K L^{r_1}_x}
 \gtrsim_{b_{\rm out}} W_{p_1}(d). \tag{T1}
$$
The input can depend on the pair. To see this, choose a radial
interval and a spherical cap whose product lies in
$|b_{\rm out}|\ge c>0$. Use the scalar-row tests of
[A1-01-tests (T1)–(T2)](A1-01-tests.md) in that radial interval,
choosing a smooth plateau containing it. For the short-time test
the cap aperture is a small constant times
$\min(1,(\lambda d)^{-1/2})$. The Fourier volume
$\simeq\lambda^3\vartheta^2$ at aperture $\vartheta$ gives a lower
bound $c'\lambda^{3/2}\vartheta$ on a moving spatial box of
volume comparable to $\lambda^{-3}\vartheta^{-2}$. This yields
$W_3(d)$ and the short-time $W_2(d)$. For large $\lambda d$,
the finite average over transverse walks in (T2) gives the
additional $\sqrt{\log(\lambda d)}$ for the spatial supremum.
The radial bump there can be chosen inside any fixed open positive
radial interval, since the required moment is strictly positive.

For the angular restriction cover the sphere by finitely many
rotations of the chosen cap. Partition the frequency input over
this cover. By the triangle inequality some part retains at least
the inverse cover count times the output lower bound, before
applying $b_{\rm out}$. Rotate that part into the chosen cap,
using invariance of the free phase and spatial norms. Divide its
Fourier input by $b_{\rm out}(\xi/\lambda)$ on the patch, at cost
at most $1/c$ in $L^2$. Renormalization proves (T1).

Taking $G=dw$ with
$\widehat w(t,\xi)=i|\xi|^{-1}e^{-i(t-t_0)|\xi|} f(\xi)$
gives $G_0=U$, $\mathcal LG=0$ and $\|G(t)\|_2=\sqrt2$.
Thus both weights of (W2) are sharp on intervals for every nonzero
output profile. One may take real or imaginary parts of $w$,
retaining at least half the output in one case even for complex
multipliers. A real free gradient has constant energy and can
be normalized to one. Compact spectral support away from zero
ensures smoothness and finite Sobolev norms of all orders.

## Separate intervals and forcing in the gaps

Let $K$ be the union of $m_1$ disjoint positive-length closed
intervals $K_l\subset I$, $d_l=|K_l|$, $d=\sum_l d_l$. Use the
quantity $\mathcal E_K$ with both the supremum and the integral
restricted to the union. On each component (W2) gives a bound
by $C W_{p_1}(d_l)\mathcal E_K$. Since $W_{p_1}(x)^{p_1}$ is
concave in $x\ge0$, one obtains
$$
 \|Q_\lambda G\|_{L^{p_1}_K L^{r_1}}
 \lesssim \left(\sum_l W_{p_1}(d_l)^{p_1}\right)^{1/p_1}\mathcal E_K
 \le m_1^{1/p_1} W_{p_1}(d/m_1)\mathcal E_K . \tag{T2}
$$
Both orders are attained on the plane, the second for equal lengths.
Indeed take unit-energy real free gradients $V_l$ from (T1) with
$b_{\rm out}=Q_{\rm out}$ for the respective intervals. Choose
smooth scalar time cutoffs $\gamma_l=1$ on neighborhoods of $K_l$
with disjoint supports, going monotonically to zero in each adjacent
gap. Set $G=\sum_l\gamma_l V_l$ on the containing interval. Then
$\mathcal E_K=1$ and $\mathcal LG=0$ on $K$. On a transition the
source is
$$
 \mathcal L(\gamma_l V_l)
   =\gamma_l'(-(V_l)_0,\,dt\wedge (V_l)_{\rm sp}).
$$
Counting curl entries once, its $L^2_x$ norm equals $|\gamma_l'|$.
The forcing mass on the hull is $2(m_1-1)$ regardless of how
short the transitions are. The output norms on the union add in
$p_1$-th powers. Taking instead $G=d(\sum_l\gamma_l w_l)$ where
$V_l=dw_l$ gives the same values on $K$ even for a global gradient.

In particular fix $\delta>0$ small, $\sigma=1/2$,
$|I|=\delta\lambda^{-1/3}$, $d_l=c/\lambda$ and
$m_1\simeq \delta\lambda^{2/3}$ with room for gaps.
The plane satisfies both slab budgets. The two lower bounds are
$c'\lambda\sqrt{m_1}$ and $c'\lambda^{2/3}m_1^{1/3}$.
The proposed [A4](A4.md) costs using just $\mathcal E_K$ are at most
$C\lambda\sqrt{\log(2+c m_1)}$ and $C\lambda^{2/3}$.
Thus the arbitrary closed-set reading fails for both pairs.
The current from one time would already fail with two components
if the first gradient were zero and the second nonzero. The earliest
missing term in that argument is the volume source over the gap.
For any compact observation set one can always apply (W2) with
energy on its interval hull, provided the form has finite energy
there. The cost then uses the measure of the observation set.

## Transverse and low-frequency data

Choose a unit $L^2$ divergence-free spatial field $V$ with smooth
Fourier transform supported on a unit annulus. One can project a
constant vector perpendicular to a chosen direction onto $\xi^\perp$
on a patch of nonzero output. Put $G=(0,\lambda^{3/2}V(\lambda x))$
in time and spatial components. On an interval of length $d$,
$$
 \mathcal E_K(G)=1+\lambda d\,\|d_x V\|_2,\qquad
 \|Q_\lambda G\|_{L^{p_1}_K L^{r_1}}
 =\lambda^{3/p_1}d^{1/p_1}\|Q_{\rm out}(D_x)V\|_{r_1}.
$$
It has only spatial curl. This tests the short-time factor and
rules out dropping that source on long slabs. Similarly a stationary
$G=h(x)dt$ has only mixed curl, and a stationary $G=d_x h$ has
only divergence. Scale their nonzero components in $L^2$ in the
same way to get the same obstruction. In (W13) a transverse field
supported where $a_0\lambda\le|\xi|\le(1+\epsilon)a_0\lambda$
satisfies
$$
 \frac{\|G_{\rm sp}\|_2}{\|d_x G_{\rm sp}\|_2}
 \in\big[((1+\epsilon)a_0\lambda)^{-1},(a_0\lambda)^{-1}\big].
$$
This forces the displayed inverse frequency in the curl step.

A unit-energy free gradient on a band $\mu\ll a_0\lambda$ has
full omitted energy before averaging. It cannot be approximated
in $L^2$ by band data at the selected time, even when its
$Q_\lambda$ projection vanishes. On the plane (T8) of
[A3-01-transfer](A3-01-transfer.md) gives exactly $G_*=P_r^\psi G$
for this free input wherever the long-half construction applies.
With an even mean-zero $\psi$ this costs $O_\psi((\mu/\lambda)^2)$
in slice $L^2$. If $\psi$ has a nonzero second moment in a chosen
direction, a narrow band about that direction attains this order
by Taylor expansion. Such a profile is admissible in (W4) by a
small addition of a Laplacian of an even unit bump, leaving slack
in the original approximation. This explains the role of the
fixed spacetime profile before the sharp data projection.

## Sharpness on exact smooth graphs

For each exponent pair separately, fix $\lambda=2^j\ge2$ and
$0<d\le\delta\lambda^{-\alpha}$. Work on $I=[0,d]$ with any
fixed allowed plane $p$. The equation linearized at zero perturbation
in the normalized coordinates is the flat wave equation.
For the input of (T1) set
$$
 \widehat F^1(t,\xi)=
 \lambda^{-7/4}|\xi|^{-1}e^{-it|\xi|} f(\xi).
$$
Then $\sup_I\|dF^1\|_{H^{7/4}}\lesssim1$ uniformly in $\lambda,d$.
Use the annular symbol $p_{\rm ann}$ of (G3)'s spatial projection.
For the time-time component and a mixed component respectively,
$$
 P_j\partial_t^2 F^1=\lambda^{-3/4}b_{\rm out}(D_x/\lambda)U
 \quad\text{with}\quad b_{\rm out}(\eta)=-|\eta|p_{\rm ann}(\eta),
$$
$$
 P_j\partial_i\partial_t F^1=\lambda^{-3/4}b_{\rm out}(D_x/\lambda)U
 \quad\text{with}\quad b_{\rm out}(\eta)=\eta_i p_{\rm ann}(\eta).
$$
For each test choose (T1) for that symbol, nonzero on some open
patch, and pass to a real or imaginary part retaining a fixed
fraction of the lower bound. Thus the corresponding projected
Hessian component has norm at least
$c\lambda^{-3/4}W_{p_1}(d)$ for a real free wave.

Realize the data $\epsilon(F^1,\partial_t F^1)|_{t=0}$ on an
exact smooth graph with perturbation $F^\epsilon$ using the
analytic construction of [A3-01-tests (E1)](A3-01-tests.md).
Here are the checks of its hypotheses. The Fourier data for the
slope are compactly supported in $L^1\cap L^2$, including the
reflected patch for real data. Use time interval $[0,1]$ and radius
$2-t$. The free slope group is unitary at each frequency.
For the integrated weighted Fourier $L^1$ norm of one derivative
the Duhamel bound uses
$\int_l^1 |\xi|e^{-(t-l)|\xi|}dt\le1$.
In the nonlinear part of the solved system
$(H^i(q)-H^i(0))\partial_iq$, put one undifferentiated factor
in uniform weighted Fourier $L^1\cap L^2$ and the derivative in
integrated weighted Fourier $L^1$. The remaining factors are
uniform in weighted Fourier $L^1$. The analytic series gives
quadratic cost and contraction on a sufficiently small ball
as in (E1). For each fixed input one can take $\epsilon$ small
enough. The positive remaining radius, the solved time equation
and integration of the gradient equations give an exact timelike
perturbation with
$$
 dF^\epsilon=\epsilon\, dF^1+O_{\lambda,f}(\epsilon^2),\qquad
 \Theta^\epsilon=\epsilon\,Q_p^{-1/2}\partial^2 F^1+
                                  O_{\lambda,f}(\epsilon^2).
$$
These bounds hold in $C_I H^k_x$ for each fixed integer $k$.
The coefficient of the second formula follows from
$\Theta^\epsilon=a_{dF^\epsilon}\partial^2 F^\epsilon$.
For the fixed input $X_{\sigma,I}=O_{\lambda,f}(\epsilon^2)$, so
(W1) holds for sufficiently small $\epsilon$. Also
$e(\epsilon)/\epsilon\to\sup_I\|dF^1\|_{H^{7/4}}$.
Convergence after projection holds in both mixed norms by Bernstein.

First let $\epsilon\downarrow0$ for the fixed band and interval.
This gives exact smooth examples with
$$
 \|P_j\mathsf U^\epsilon\|_{L^{p_1}_I L^{r_1}_x}
 \gtrsim e(\epsilon)\lambda^{-3/4} W_{p_1}(d),
 \qquad \mathsf U^\epsilon=\Theta^\epsilon
       \ \text{or}\ \partial_i dF^\epsilon . \tag{T3}
$$
The examples may differ for the two tensors and pairs. The lower
constant is uniform, while the amplitude threshold may depend on
the input. Then vary $\lambda,d$. In particular taking
$d=\delta\lambda^{-\alpha}$ with fixed small $\delta>0$ forces
the logarithm in the first line of (G1) on exact graphs. These
examples test estimates linear in the slope size on one slab.
They give no lower bound on the losses from summing many slabs.

## A slice test of the reconstruction commutator

To isolate (G5) take $p_{\rm ann}(\eta_0)\ne0$ and a Schwartz
function $h$ with nonzero nonnegative Fourier transform supported
sufficiently close to zero. For dyadic $\mu\ge1$ set
$$
 h_\mu(x)=h(\mu x)e^{i\mu\eta_0\cdot x},\qquad
 F_\mu=\epsilon\mu^{3/4} h_\mu,\qquad
 A_\mu=\epsilon\mu^{-1/4}\overline{h_\mu}.
$$
Then $\|F_\mu\|_{H^{3/4}}+\|A_\mu\|_{H^{7/4}}\lesssim\epsilon$
and $[A_\mu]_{C^{1/2}}\simeq\epsilon\mu^{1/4}$. When $\mu=\lambda$,
$P_j(A_\mu F_\mu)=0$ by support, while $A_\mu P_jF_\mu$ is supported
near zero in frequency and nonzero by the choice of patch. Its
$L^\infty$ and $L^2$ norms are comparable to
$\epsilon^2\lambda^{1/2}$ and $\epsilon^2\lambda^{-1}$ respectively
by rescaling. Thus both bounds of (G5) have the correct size at
these coefficient norms. If $\mu\gg\lambda$, $P_j F_\mu=0$ and
$\|A_\mu F_\mu\|_1\lesssim\epsilon^2\mu^{-5/2}$. The commutator
now costs at most $C\epsilon^2\lambda^3\mu^{-5/2}$ in $L^\infty$
and $C\epsilon^2\lambda^{3/2}\mu^{-5/2}$ in $L^2$. For $\mu\ll\lambda$
both terms vanish. This is a test of the product estimate for
independent coefficient and field inputs. The graph examples are
the separate construction in (T3).
