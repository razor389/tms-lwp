# A11-01 · Time traces for locally bounded endpoint states

21 December 2026 · [Momentum](A11-01-momentum.md) · [Local rescaling](A11-01-rescale.md) · [Result](A11-01.md)

The [continuous class in A11](A11.md) already has pointwise
slope traces. Here we establish the traces needed for a stronger
local comparison without assuming strong continuity at the top
order. Use graph coordinates and $s=7/4$ throughout.

## Hypotheses on a cylinder

Let $J$ be a nondegenerate time interval and let $U\subset\mathbb R^3$ be open.
On compact subcylinders assume
$$
 \psi\in L^\infty_t H^{s+1}_{x,\mathrm{loc}},\qquad
 v=\partial_t\psi\in L^\infty_t H^s_{x,\mathrm{loc}},\qquad
 W=\partial_x\psi,\quad D_W=1+|W|^2,\quad Q=D_W-v^2>0
 \quad\text{a.e.} \tag{T1}
$$
Derivatives here are distributional. Assume $(\pi,F)\in L^1_{\rm loc}(J^\circ\times U)$ and the
graph equation in the interior,
$$
 \pi=v/\sqrt Q,\qquad F=W/\sqrt Q,\qquad
 \partial_t\pi=\partial_i F_i . \tag{T2}
$$
Local spatial Sobolev hypotheses mean bounds after multiplication
by any smooth cutoff compactly supported in the spatial domain,
using the extension by zero. At an included time face assume
(T1) up to the face. For the first argument through (T5) only,
to include that face take flux integrability up to it on compact spatial
sets, or prescribed one-sided distributional state traces there.
The latter means convergence of the height and velocity against
spatial tests from the interior off a null set of times. We make
no definition of initial data by arbitrary reassignment on a
time slice. All assertions are local, so different cylinders
can be used at different points. The argument (T6)–(T9) below
removes both auxiliary face alternatives.

Then the state has a unique representative continuous locally
in $H^{r+1}\times H^r$ for every $0\le r<s$, with the same
local endpoint bounds at every time. In particular $d\psi$ is
jointly continuous and $Q\ge0$ everywhere. We infer no strictly
positive margin on an arbitrary closed cylinder from (T1) alone.

## An estimate for normalized velocity

For $w_0\in H^s(\mathbb R^3)$, Fourier inversion and
Cauchy–Schwarz give
$$
 |w_0(x)-w_0(y)|
 \lesssim\|w_0\|_{\dot H^s}\!
 \left(\int_{\mathbb R^3}
  \min(4,|\xi|^2|x-y|^2)|\xi|^{-2s}\,d\xi\right)^{1/2}
 \lesssim \|w_0\|_{\dot H^s}|x-y|^{1/4}. \tag{T3}
$$
The integral converges since $3/2<s<5/2$. Use also
$\|\widehat w_0\|_1\lesssim\|w_0\|_{H^s}$.
Fix concentric balls $B\Subset B'\Subset U$ and localize on a
larger ball. On a common full-measure set of times, $\psi,v,W$
have uniform $C^{0,1/4}$ bounds on $B'$. Put
$$
 z=\frac v{\sqrt{D_W}},\qquad \pi=\frac z{\sqrt{1-z^2}} .
$$
The same spatial bound holds for $z$, with seminorm at most $M$
for some $M\ge1$. The scalar map from $z$ to $\pi$ has derivative
$(1-z^2)^{-3/2}\ge1$ on $(-1,1)$. At each of the selected times
$|z|<1$ a.e. in space. The comparison of momenta below is
understood at such spatial points.

For a smooth real test $\zeta$ supported in $B'$, (T2) gives
for selected times $t_1<t_2$,
$$
 \int(\pi(t_2)-\pi(t_1))\zeta\,dx
       =-\int_{t_1}^{t_2}\!\!\int F\cdot\partial_x\zeta\,dx\,dt .
 \tag{T4}
$$
Indeed the scalar pairing has an absolutely continuous representative
since its distributional derivative is integrable. Use a countable
dense family of compact tests in the $C^1$ norm on a compact
exhaustion, then continuity of both sides for fixed times with
integrable slices. This gives one full-measure set for all tests.
For local integrability only, first exhaust the interior in time.
Use Fubini and a countable exhaustion also for (T1).

At $x\in B$ let $d=|z(t_2,x)-z(t_1,x)|>0$. There is a constant
$c>0$ depending only on $M$ and the gap between the balls such
that on $B(x,\rho)$, $\rho=c d^4$, the difference has constant
sign and magnitude at least $d/2$. Indeed $d\le2$, so choose
$2M c^{1/4}\le1/2$ and $16c<\operatorname{dist}(B,\partial B')$.
By monotonicity the momentum difference there has the same sign
and at least this magnitude a.e. Apply (T4) with a fixed nonzero,
nonnegative bump rescaled to that ball with unchanged amplitude.
Its mass is comparable to $\rho^3$ and the gradient costs
$C/\rho$. This gives
$$
 \boxed{\displaystyle
 \|z(t_2)-z(t_1)\|_{L^\infty(B)}^{17}
 \lesssim_{M,B,B'}\int_{t_1}^{t_2}\!\!\int_{B'}|F|\,dx\,dt .}
 \tag{T5}
$$
The exponent is $1+4(3+1)$ and is only a sufficient power.
This argument uses the spatial flux in Lebesgue measure.
There is no estimate on the reciprocal of the lapse in (T5).

## Representative and endpoint values

Absolute continuity of the flux integral gives a unique
$C_t C^0(\overline B)$ extension of $z$ from the selected times,
including any face with flux integrability up to it.
Also $\partial_tW=\partial_x v$ and $\partial_t\psi=v$
give continuous $L^2$ representatives on smaller balls by
integration after a cutoff. For instance subtract the time
primitive of the right side and test against spatial functions
to see that the difference is constant. Interpolation of these
$L^2$ changes with the uniform bounds of (T1) gives continuity
strictly below the endpoint orders, in particular in spatial
$C^0$ for $W$. Hence $v=z\sqrt{D_W}$ is continuous locally in
$C^0$ as well. Interpolate the resulting $L^2$ continuity of
cutoff velocities with their uniform $H^s$ bounds. All endpoint
Sobolev bounds extend to every time by weak lower semicontinuity
along selected times, since the lower-norm limit is unique.

If only distributional traces are prescribed at a time face,
a compact spatial cutoff of each state component has Fourier
transform converging pointwise by testing against the cutoff
times a plane wave. On bounded frequency sets the transforms
are uniformly bounded by the local $L^2$ bounds and compact
support. Above frequency $L\ge1$ the $H^{r+1}\times H^r$
tail costs $O(L^{r-s})$ by (T1), with the endpoint bound on
the trace following by weak compactness. Thus the same continuity
holds up to this face. The representative is intrinsic on
overlaps by agreement a.e. and continuity.

Where $Q$ of this representative is strictly positive, each
sufficiently small closed subcylinder has a uniform margin
and [the local tangent](A11-01-momentum.md) applies. In the
comparison proof the margin is obtained near **agreement data**
with a pointwise timelike reference. We never divide by $Q$
at a possible exceptional null trace elsewhere.

## Removing the auxiliary face hypotheses

In fact the state traces extend to the time faces using (T1)
up to those faces and (T2) **only in the interior**. Here is
a second step, after (T5) has supplied continuous interior
representatives. Only the positive-margin part of
[M1–M5](A11-01-momentum.md) is used in deriving the equation
below. It needs no face information.

On the full open cylinder $J^\circ\times U$ put
$$
 H=\frac{\mathcal A(q)}{\sqrt{D_W}}
       -\frac{vW_i\partial_i v}{D_W^{3/2}},\qquad
 \mathcal A(q)=
 \frac{Q\,\partial_iW_i-W_iW_j\partial_i W_j+2vW_i\partial_i v}
      {D_W},\qquad q=(v,W). \tag{T6}
$$
Both expressions are bounded by $C|\partial_x q|$ on bounded
slope ranges, since $D_W\ge1$. They belong locally to
$L^\infty_t L^2_x$, with bounds uniform up to time faces
under (T1). On the open subset $|z|<1$ one has $\partial_t z=H$
by (M4), $\partial_tW=\partial_xv$ and the ordinary chain rule
in $C_t L^2$ with continuous bounded arguments as in (M3).
Indeed each point there has a closed neighborhood of positive
margin. No normal or connection coefficient is defined by this
argument on the possible null set.

For $0<\eta<1/4$ choose a smooth $\vartheta_\eta$ between zero
and one, equal to one on $|y|\le1-2\eta$ and zero on
$|y|\ge1-\eta$. Put $Z_\eta(y)=\int_0^y\vartheta_\eta(b)\,db$.
Then on the **whole interior**
$$
 \partial_t Z_\eta(z)=\vartheta_\eta(z)H
       \quad\text{in distributions}. \tag{T7}
$$
On $|z|<1$ this is the same chain rule. On each of the open
sets $z>1-\eta$ and $z<-1+\eta$ the composition is constant
and the right side is zero. These open sets together cover
the cylinder because $z$ is continuous there and $|z|\le1$.
The identities therefore agree as distributions, with no
derivative of a characteristic function.

The left composition converges uniformly to $z$. On the right
$\vartheta_\eta(z)\to1$ almost everywhere by (T1), so domination
by $|H|$ proves $\partial_t z=H$ globally in the interior.
Spatial localization and continuity of $q$ in $H^r$ for
$3/2<r<s$ give $H\in C_t L^2_{\rm loc}$ there. Integration
as in (M2) now gives $z\in C_t^1 L^2_{\rm loc}$. Differentiate
$v=z\sqrt{D_W}$ by (M3) with $(z,W)$ as the arguments.
The two terms involving $\partial_tW$ cancel, giving
$$
 \partial_t v=\mathcal A(q),\qquad \partial_tW=\partial_x v
        \quad\text{on }J^\circ\times U . \tag{T8}
$$
The assertion is for the solved system. It does not identify
singular time traces of $\pi$ or imply positivity of $Q$ on
an arbitrary exceptional slice.

On an inner ball the uniform $L^2$ bounds on the right sides
of (T8) imply a Lipschitz $L^2$ extension of $q$ to every
finite face with bounds (T1) up to it. The height extends by
integrating $v$. Interpolation with (T1) as above gives
continuous $\mathcal H^r_{\rm loc}$ traces for every $0\le r<s$,
and weakly continuous $\mathcal H^s_{\rm loc}$ traces by density
and boundedness. The canonical values agree with any prescribed
distributional state traces. The right sides of (T8) are
continuous in $L^2_{\rm loc}$ up to the faces, so the state
has the derivative (M5) there with the appropriate one-sided
interpretation. The argument for (M6)–(M7) involves only the
solved coefficients, hence holds with (T1) up to these faces.
For example the cutoff $H^{3/4}$ change of $q$ costs $C|h|$
and the $H^s$ change is bounded. For $0<|h|\le1$ split at
spatial frequency $|h|^{-1}$. Bernstein and geometric summation
give locally
$$
 \|\Delta q\|_\infty
  \lesssim |h|\sum_{2^j\le |h|^{-1}}2^{3j/4}
             +\sum_{2^j>|h|^{-1}}2^{-j/4}
  \lesssim |h|^{1/4}. \tag{T9}
$$
The unit ball is in the first sum. This time modulus uses
the solved equation and the spatial endpoint bounds alone.
