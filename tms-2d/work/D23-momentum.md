# D23g · Uniform stability without rescaling the norm

23 December 2026 · [Physical estimates](D23-stability.md) · [Homogeneous bounds](D22-bounds.md) · [Momentum](D21-traces.md)

## 1. The low frequencies of the velocity

Under D23a with the global bound $R^{1/3}M\le c^{1/3}$
one can remove the scale from the trace estimate.
In this part we also use the single-graph consequence
D22e (1) of the preceding construction, choosing $c$
with room for D22d §1. Let
$1/6<b<5/6$ and $a=1-b$. Then
$$
 \sup_{|t|\le R}\|d\Delta\phi(t)\|_{H^{-a}}
          \lesssim_{A,q_*,b}\|\Delta P\|_{H^{-a}},
                      \qquad R\le1 . \tag{1}
$$
The homogeneous version holds for every such scale
$R>0$ with $\Delta P\in\dot H^{-a}$. In particular
for $R\le1$,
$$
 \sup_{|t|\le R}\|\Delta\phi[t]\|_{\mathcal H^b}
        \lesssim_{A,q_*,b}\|\Delta D\|_{\mathcal H^b} . \tag{2}
$$
There is no loss as $M$ increases. Indeed (2) follows
from (1) by integrating the velocity in $H^{-a}$,
since the height and its spatial gradient in that norm
control the height in $H^b$.

In the unit variables put $V=dU$, $\widetilde V=d\widetilde U$
and $w=V-\widetilde V$. For $0<\nu\le1$ use
$$
 \|z\|_{r,\nu}=\|(\nu^2+|D_y|^2)^{r/2}z\|_2,\qquad
 E(\tau)=\|w(\tau)\|_{-a,\nu}.
$$
We will show $\sup_I E\lesssim E(0)$ uniformly in $\nu$.
A direct comparison of multipliers would lose
$\nu^{-a}$ on low velocities. We first control the
unit norm of the slope difference, then use the
conservation law for the low frequencies. The distinction
between velocity and canonical momentum is essential in
this second step.

## 2. A unit bound using only initial slopes

We have
$$
       \sup_I\|w(\tau)\|_{H^{-a}}\lesssim_b
                         \|w(0)\|_{H^{-a}}\le E(0). \tag{3}
$$
In D23a §2 replace $d_i$ by the local norm of
$\eta(\Delta f(i+\cdot)-\Delta h_i,\Delta v(i+\cdot))$
in $\mathcal H^b$. Its square sum costs at most
$C_b\|w(0)\|_{H^{-a}}^2$. Indeed split the height at
$S_0$. For the high part invert a spatial derivative
and use D22a (5), bounding the mean sequence by its
global $L^2$ norm. For the low part, weighted Poincaré
on each $B(i,6)$ bounds the cutoff of the mean-zero
remainder in $H^1$ by the local $L^2$ norm of the
low gradient. Sum by bounded overlap. On the fixed low
ball $L^2$ costs at most $C\|\cdot\|_{H^{-a}}$.

The slope test of D23a (2) is unchanged by subtracting
a constant. In both cell comparisons omit the constant
offset from $G_i$. Its differential still equals $w$
on $B(i,2)$ after translation, including the constant
velocity of the affine difference on distant cells.
Apply D21b (3) and synthesize the **differentials**
as $\sum_i\lambda_i dG_i(\tau,\cdot-i)$ by D22a (5).
This proves (3). Differentiating an assembled sum of
the centered heights would introduce extra terms.

For the rest of the argument use $Z=(V,\widetilde V)$.
D22b §1 and D22e (1) at slope order $4/3$ give, uniformly,
$$
 \|Z\|_\infty\lesssim 1,\qquad
 \sup_I\big(\|Z\|_{\dot H^{4/3}}+
         \|\partial_\tau Z\|_{\dot H^{1/3}}\big)
                  \lesssim R^{1/3} M\lesssim1 . \tag{4}
$$
Both terms have the same dilation factor because
$\partial_\tau V=R(\partial_t d\phi)(R\tau,Ry)$.
The full $L^2$ norms of the backgrounds may be large.

## 3. Coefficient bounds and two multiplier estimates

Let $D$ here denote a smooth matrix function of $Z$
with bounded derivatives on the required bounded range.
Extend it smoothly beyond the coefficient range when
taking low cutoffs. Then (4) gives
$$
 \|D\|_\infty+\|\partial_y D\|_3+
          \|D\|_{\dot H^{4/3}}\lesssim1,\qquad
 \|\partial_y(D(\tau)-D(0))\|_2+\|D(\tau)-D(0)\|_6\lesssim1 .
 \tag{5}
$$
For the homogeneous composition bound use dilated spatial
cutoffs $S_j$ for all integers and $\dot P_j=S_j-S_{j-1}$.
Telescope $D(S_j Z)$ as in D19e §§1–2. Each increment
is a matrix times $\dot P_j Z$ with matrix derivatives
of orders $m=0,1,2$ bounded by $C2^{mj}$ by convolution.
The $L^2$ cost to output $k$ relative to $\|\dot P_j Z\|_2$
is at most $C\min(1,2^{2(j-k)})$. Weight by $2^{4k/3}$
and sum. At both ends use convergence in $L^2$ after
subtracting the constant value at zero slope. Individual
backgrounds belong to $L^2$.

The embedding $\dot H^{1/3}\subset L^3$ follows by D16b
(1) and Bernstein on finite annular sums, dilating first.
It bounds $\partial_y Z$ and $Z(\tau)-Z(0)$ in $L^3$,
using time integration for the latter. The latter is
also bounded in $L^6$ by interpolation with $L^\infty$.
Its gradient is in $L^2$ by interpolating the homogeneous
orders $1/3,4/3$. Apply the chain rule and spatial
Hölder with factors in $L^6$ and $L^3$ to obtain (5).

For any $0<a<1$ we will use two distinct estimates.
Multiplication by $D$ is bounded on $H^{-a}$ by the
$L^2,H^1$ product bounds, interpolation and duality,
using $\|\partial_y D\|_3$ and $H^1\subset L^6$.
For $B$ bounded, constant plus an $L^2$ function with
gradient in $L^2$, we also have
$$
 \|B z\|_{-a,\nu}\lesssim_a
    (\|B\|_\infty+\|\partial_y B\|_2)\|z\|_{-a,\nu}.
 \tag{6}
$$

## 4. Proof at low frequency and the momentum identity

For (6) use duality. The positive norm is equivalent to
$\nu^a\|z\|_2+\|z\|_{\dot H^a}$. In the homogeneous term
split products into $S_{j-4} B\,\dot P_j z$ and
$\dot P_j B\, S_{j+3} z$, summed over all integers $j$.
The first outputs are annular, controlled by $\|B\|_\infty$.
For the rest
$$
 \|S_{j+3}z\|_\infty
      \lesssim_a 2^{(1-a)j}\|z\|_{\dot H^a}.
$$
At output $k\le j+6$ the weighted cost is bounded by
$C_a 2^{-a(j-k)}2^j\|\dot P_j B\|_2\|z\|_{\dot H^a}$.
Sum by Young and Plancherel. These calculations apply
first with smooth inputs and finite sums. In use $B$
is constant plus an $L^2$ function. Keep the constant
separately and take limits of low and high cutoffs in
distributions with uniform $L^\infty$ bounds.
This proves (6), uniformly in the lowest frequency.

Write $\pi(V)=V_0/\sqrt{Q(V)}$ and
$Y=\Delta(\pi(V),V_{\rm sp})$. The graph current and
compatibility give
$$
 \partial_\tau\pi=\partial_i(V_i/\sqrt Q),\qquad
 \partial_\tau V_j=\partial_j V_0,\qquad
 V_0=\frac{\pi\sqrt{1+|V_{\rm sp}|^2}}{\sqrt{1+\pi^2}} .
$$
Thus for smooth matrix functions $A,B,F^i$ of $Z$,
$$
         Y=A w,\qquad w=B Y,\qquad
                    \partial_\tau Y=\partial_i(F^i w). \tag{7}
$$
Use divided differences of the forward maps, extending
$Q^{-1/2}$ smoothly below $q_*/2$ before interpolating.
Use the displayed inverse on the segment in canonical
variables for $B$. Only the values for the two actual
graphs enter (7). We need no matrix identity $BA=I$
on arbitrary vectors. All coefficients satisfy (5).

## 5. Subtracting the two faces before estimating

Set $L=S_0 B(\tau)$ and $H=B(\tau)-L$. Integrating
(7) with oriented time gives the exact identity
$$
\begin{aligned}
 w(\tau)-w(0)
   &=(B(\tau)-B(0))A(0)w(0)\\
   &\quad+ H\big(A(\tau)w(\tau)-A(0)w(0)\big)\\
   &\quad+ L\,\partial_i\int_0^\tau F^i(s) w(s)\,ds .
\end{aligned} \tag{8}
$$
The argument $0$ here refers to time. We apply $S_0$ to
(8). All terms are identities of distributions by the
continuous top traces and the current equation. They
may equally be obtained by smooth approximation.

For the first line the coefficient is bounded and has
gradient in $L^2$ uniformly by (5), using the $L^6$
increment times the $L^3$ gradient. Thus (6) costs
$C_a E(0)$. Applying (6) to $B$ and $A$ individually
would ask for uniform global $L^2$ bounds of their
gradients, which (4) alone does not supply.

In the second line $H$ has uniformly bounded $H^1$
and $L^\infty$ norms by (5) and its high support. The
two inputs $Aw$ cost $C E(0)$ in $H^{-a}$ by (3), (5).
For a test $z$ one has
$$
 \|S_0 z\|_\infty+\|\partial_y S_0 z\|_2
                     \lesssim_a\|z\|_{a,\nu}.
$$
Indeed the squared Fourier kernel for the first bound
is dominated by $C|\xi|^{-2a}$ on a fixed ball. The
second uses $a<1$. Hence
$\|H^T S_0 z\|_{H^a}\le C\|H^T S_0 z\|_{H^1}
\lesssim_a\|z\|_{a,\nu}$. Duality proves the required
low output bound $C_a E(0)$. Using a differentiated
time integral for this part would lose a derivative
at high input.

## 6. The low coefficient and return to graph time

For the last line of (8) write the integrand as
$$
 \partial_i(L F^i(s)w(s))-
                     (\partial_i L)F^i(s)w(s).
$$
The differentiated product after $S_0$ costs $C E(0)$
in $\|\cdot\|_{-a,\nu}$ by (3) and the first multiplier
bound of §3. Indeed $L$ inherits the $L^\infty$ and
gradient $L^3$ bounds from (5), and on the output ball
$|\xi|(\nu^2+|\xi|^2)^{-a/2}$ is uniformly bounded.

For the second term the coefficient $(\partial_i L)F^i(s)$
is bounded and its gradient is uniformly in $L^2$.
We have
$$
    \|\partial_y^2 L\|_2+\|\partial_y L\|_6+
                    \|\partial_y L\|_\infty\lesssim1
$$
by the low support, the homogeneous $4/3$ estimate and
the gradient $L^3$ bound in (5). Pair the $L^6$ factor
with $\partial_y F^i(s)$ in $L^3$. Thus (6) bounds
the second term by $C_a E(s)$.

The output $1-S_0$ of $w(\tau)$ is already controlled by
(3). Adding the initial low term gives
$$
 E(\tau)\lesssim_a E(0)+\int_0^{|\tau|}
                            E(\operatorname{sgn}(\tau)s)\,ds .
$$
For each fixed $\nu>0$ the norm is finite and continuous
by the top traces. Gronwall gives the uniform bound
for both signs. Now
$$
 E(\tau)=R^{-1-a}
   \|((\nu/R)^2+|D_x|^2)^{-a/2}d\Delta\phi(R\tau)\|_2 .
$$
Take $\nu=R$ for (1) or let $\nu\downarrow0$ by monotone
convergence for the homogeneous bound. This proves (1)–(2).
The global control in (4) is used for this improvement.
D23a under its local smallness condition alone gives
the estimate in the scaled norm.

## 7. Mixed norms in the original scale

In fact the mixed norms have an unscaled estimate already
under the local smallness in D23a. Let $1/6<b<5/6$ and
use $p,q,d,\theta$ of D23c §1 with $d-\theta/6\le b\le d$,
$q<\infty$. For $\kappa=1/p+b-d$ and $R\le1$,
$$
 \|\Delta\phi\|_{L^p_J L^q_x}
 \lesssim |J|^\kappa
       \left(\|\Delta\phi_0\|_{\dot H^b}+
                          \|\Delta\phi_1\|_{H^{b-1}}\right).
 \tag{9}
$$
With $\dot H^{b-1}$ on the velocity this holds for any
allowed $R>0$. Constants may depend on $A,q_*,b,p,q$.

Use the centered cell differences of §2. By D19f (2)
on close cells and D19a (3) on distant cells, the unit
$V_{j,b}$ norms of each centered $G_i$ are square summable
in $j$ at cost $C_b$ times the centered local norm of §2.
For distant planes include the cutoff affine slope as there.
Apply the mixed norm calculation of D23c §§1–2 to each
$G_i$, then sum with $\lambda_i$ by overlap. If $p<2$
use $p=2$ first, then Hölder in time. The result costs
$C h^\kappa\|w(0)\|_{H^{-a}}$.

On the partition supports the missing term is
$\sum_i\lambda_i\Delta h_i$. Its $L^q$ norm is at most
$C\|\Delta f\|_{L^{2/(1-b)}}$ by averaging, bounded overlap
and $\ell^{2/(1-b)}\subset\ell^q$. This is bounded by
$C_b\|\Delta f\|_{\dot H^b}$ by annular summation as in §3.
Its time cost is $h^{1/p}\le h^\kappa$. The two unit data
norms together cost at most $C R^{b-2}$ times the data
norm in (9), by D23a scaling and
$R^a\langle R\xi\rangle^{-a}\le\langle\xi\rangle^{-a}$
for $R\le1$. For arbitrary $R$ use $|\xi|^{-a}$ instead.
Since $1+1/p+2/q+b-2=\kappa$, this proves (9).

In particular on the interval of D23a with the global
bound of §1, (2) and (9) give for $0<|J|\le R$
$$
\begin{aligned}
 &\sup_{I_R}\|\Delta\phi[t]\|_{\mathcal H^{1/2}}
     + |J|^{-1/20}\|\Delta\phi\|_{L^{20/3}_J L^5_x}\\
 &\qquad+ |J|^{-3/56}\|\Delta\phi\|_{L^8_J L^{14/3}_x}
          \lesssim_{A,q_*}\|\Delta D\|_{\mathcal H^{1/2}}.
\end{aligned} \tag{10}
$$

## 8. Why a single momentum conversion loses uniformity

Even at the initial time the estimate
$$
        \|\Delta\pi\|_{-a,\nu}\le C\|\Delta V\|_{-a,\nu}
$$
fails uniformly as $\nu\downarrow0$ for $0<a<1$.
Fix $A>0$ and $0<q_*<1$. In unit variables take $L\to\infty$,
$\lambda=L^{-3/4}$, $\nu=L^{-1}$ and
$e(y)=\eta(y/L)$ with a nonzero smooth compact real bump.
Give both graphs zero height and take the velocities
$$
 v=\epsilon e(\cos(\lambda y^1)+\cos(2\lambda y^1)),
 \qquad \widetilde v=\epsilon e\cos(\lambda y^1).
$$
The slope norms in $\dot H^{4/3}$ are $O(\epsilon)$
by Fourier translation since $L\lambda^{4/3}=1$.
For small fixed $\epsilon$ these give smooth uniformly
timelike data. They can also be realized at $R=\nu$
in D23a with $M=(c/R)^{1/3}-1$ by choosing $\epsilon$
small enough independently of $L$.

Here $\pi=v+v^3/2+O(v^5)$ with uniform remainder.
After dilation the nonconstant modes vanish in the limit
against the fixed smooth cutoffs since $L\lambda\to\infty$.
Only the cubic term with two first harmonics and one
second harmonic contributes at third order. Its trigonometric
mean before the factor $3/2$ is $1/4$. Hence
$$
 L^{-2}\langle\Delta\pi,e\rangle
   =\tfrac38\epsilon^3\int\eta^4
                         +O(\epsilon^5)+o_{L\to\infty}(1).
$$
Now $\|e\|_{a,\nu}\simeq L^{1-a}$ while
$\|\Delta v\|_{-a,\nu}\lesssim\epsilon L\lambda^{-a}$.
For the latter split at distance $\lambda$ from each
translated center and use rapid decay on the complement
to absorb $(L\lambda)^a$. The ratio is at least
$c\epsilon^2 L^{a/4}$. This tests the conversion of
variables. The time subtraction in (8) avoids this loss.
