# D22f · The size of the physical slope increment

23 December 2026 · [Tame bounds](D22-bounds.md) · [Stability on one plane](D21-chart.md)

## 1. The estimate and the truncations

Let $a=s-1\ge4/3$ and $0<h\le R$. Under D22a (1),
decreasing the constant in the lowest smallness condition
once, we have
$$
 \sup_{|t|\le h}\|d\phi(t)-P\|_{H^a}
     \lesssim_{s,A,q_*}\|\min(1,h|D_x|)P\|_{H^a} .
 \tag{1}
$$
In particular for $h\le1$ the right side costs at most
$C_s(h\|\partial_x P\|_2+\|P\|_{\dot H^a})$. The gain
at low frequency concerns the actual increment. It
was absent from the estimate by summation at one fixed
scale in D22b (5).

Use the rescaling of D22a §2 with $h$ in place of $R$.
Let $U$ be the rescaled height, $V=dU$, $W=P(h\,\cdot)$.
For $k\ge0$ write $U^k$ for the solution in these variables
from $S_k(f,v)$ and $V^k=dU^k$. We will compare $U$
and $U^k$ using the same planes and constants $p_i,h_i$
of the original rescaled data.

For the global lifespan of D22a or D22c (1) the following
bounds suffice, uniformly in $k$,
$$
\begin{aligned}
 \|(1-S_k)(f,v)\|_{\mathcal H^{7/3}}+
         \|W-S_k W\|_\infty &\lesssim\|W\|_{\dot H^{4/3}},\\
 \|S_k W\|_{\dot H^{4/3}}&\lesssim\|W\|_{\dot H^{4/3}}
                              =h^{1/3}\|P\|_{\dot H^{4/3}} .
\end{aligned}
$$
The first bound uses the high support, inversion of the
spatial derivative on the height and embedding. Thus
every truncation has a uniform margin and satisfies
the hypotheses of D22d–e at unit scale. The same planes
remain admissible for the local comparison in D21b.
Allow an enlarged compact family and choose the initial
slack for it once, independently of $a$.

## 2. The comparison at one output

The argument also permits small $\mathcal A_R(P)$ alone.
Here are details to guarantee that the truncations remain
admissible in this case. Put $\epsilon_*=\mathcal A_h(P)$.
Minkowski applied to each of the two local integrals
gives $\mathcal A_1(S_k W)\lesssim\epsilon_*$ uniformly.
In the unit variables D21e (1) gives oscillation
$C\epsilon_*$ on every ball of radius five. Joining
centers by unit steps gives
$$
            |W(y-z)-W(y)|\lesssim\epsilon_*(1+|z|).
$$
Integrating against the absolute cutoff kernel controls
$\|S_kW-W\|_\infty$ by $C\epsilon_*$. For the fixed
cell $i$, subtract the original affine function before
convolution, which preserves affine functions by evenness.
For displacement $z$, D21e (1) at center $i-z$ bounds
the cutoff data using their own slope and mean by
$C\epsilon_*$. Replacing the slope costs $C\epsilon_*(1+|z|)$.
For the change of the affine constant use
$$
 |h_{i-z}-h_i+p_{i,{\rm sp}}\cdot z|
                    \lesssim\epsilon_*|z|(1+|z|),
$$
where the weighted means are defined at all centers.
Integrate the gradient of $f$ on the intervening segments
and average against $\psi$. The kernels have uniformly
bounded second absolute moments for $k\ge0$. Hence the
same fixed-plane comparison applies.

The difference of the two inputs on each chart is
exactly the cutoff of $(1-S_k)(f,v)$ there. Apply D21b
(3) at $b=1/2$, take the spatial gradient of the height
and synthesize with D22a (5) at order $-1/2$. The affine
parts cancel. This gives
$$
 \sup_{|\tau|\le1}\|V(\tau)-V^k(\tau)\|_{H^{-1/2}}
  \lesssim \|(1-S_k)(f,v)\|_{\mathcal H^{1/2}}
  \lesssim \|(1-S_k)W\|_{H^{-1/2}} . \tag{2}
$$
Here the spatial cutoff is fixed on each ball and the
last step uses the support $|\xi|\ge2^k$. This comparison
requires only the specific pairs of data just verified.

## 3. High outputs

For each output $\dot P_k$ with $k\ge0$ split
$$
          V-W=(V-V^k)+(V^k-S_kW)+(S_kW-W).
$$
Write $\mu_k=2^k$. For the first and third terms the
weighted $L^2$ norm on this output, uniformly in time,
is bounded by (2) and spatial Plancherel by
$$
 C_a\mu_k^{a+1/2}\left(
       \int_{|\xi|\ge\mu_k}|\xi|^{-1}|\widehat W(\xi)|^2\,d\xi
                         \right)^{1/2} . \tag{3}
$$
The weight on the output is $\mu_k^a$. Summing the squares
of (3) over $k\ge0$ costs at most a constant times
$\int_{|\xi|\ge1}|\xi|^{2a}|\widehat W|^2\,d\xi$
by the geometric sum with exponent $2a+1$.

For the middle term apply D22e (1) to the smooth graph
$U^k$ with slope order $a+1$. The same weighted norm
is bounded by
$$
 C_a\mu_k^{-1}\left(\int_{|\xi|\le2\mu_k}
                  |\xi|^{2a+2}|\widehat W(\xi)|^2\,d\xi
                \right)^{1/2} . \tag{4}
$$
All higher orders are available at the same threshold.
For fixed input $\xi$, the sum of $\mu_k^{-2}$ over
$k\ge0$ with $2\mu_k\ge|\xi|$ is at most
$C\min(1,|\xi|^{-2})$. Thus (3)–(4) yield
$$
  \sum_{k\ge0}\mu_k^{2a}\sup_\tau
      \|\dot P_k(V-W)\|_2^2
      \lesssim_s\int \min(1,|\xi|^2)|\xi|^{2a}
                                 |\widehat W(\xi)|^2\,d\xi . \tag{5}
$$
The time supremum precedes the spatial sum. In particular
the high-frequency behavior of the evolving smooth
truncation is controlled without an upper support condition
on its output.

## 4. Low outputs and return to physical time

Use $V^0$ for all outputs $k<0$. On these annuli (2)
bounds the first term $V-V^0$ by
$C\|(1-S_0)W\|_{H^{-1/2}}$ in $L^2$, since their
frequencies are bounded. The third term $S_0W-W$
has the same bound there. Sum with the square weights
$2^{2ak}$, summable because $a>0$.

For the remaining term the time derivative is one of
the fields controlled by D22e (1) at slope order $a+1$.
Integrating over a segment of length at most one gives
$$
 \|V^0-S_0W\|_{\dot X_a([-1,1])}
       \le\|\partial_\tau V^0\|_{\dot X_a([-1,1])}
       \lesssim_s\|S_0 W\|_{\dot H^{a+1}} .
$$
This costs at most the square root of the right side
of (5) times a constant. Together we obtain
$$
 \sup_{|t|\le h}\|d\phi(t)-P\|_{\dot H^a}
     \lesssim_s\|\min(1,h|D_x|)P\|_{\dot H^a}. \tag{6}
$$
The common norm factor is $h^{1-a}$ on undoing the
dilation. Combine (6) with D22e (3) for the $L^2$ part
to get (1).

One can retain the time supremum within the square sum
in the homogeneous part of (6). A dilation relabels
the output annuli with bounded overlap, by the Fourier
formula and the homogeneous partition. At order zero
we used the separate conserved current. The geometric
series on the negative indices above would fail with
$a=0$.

## 5. The two frequency regimes on exact solutions

Choose a smooth $F$ with $F(r)=r^2/2$ for $|r|\le3$.
The exact height
$$
             \epsilon F(x^1-t)
$$
has $Q=1$ and solves the equation since its phase has
null differential. At zero keep these data on $B_1$,
cut the velocity off with a factor in $[0,1]$ supported
inside $B_2$, and cut the height off outside $B_2$.
Then $Q(P)\ge1$ initially. At small fixed $\epsilon$
the compact smooth data are admissible for D21b at
$p=0$, with smooth solution $U$ for $|t|\le1$.
By D21a (2) it equals the profile on $B_{1-|t|}$.

Dilate to $U_L(t,x)=L U(t/L,x/L)$, with initial slope
$P_L=P(\cdot/L)$. For $0<h\le L/2$ the first spatial
slope changes at time $h$ by $-\epsilon h/L$ throughout
$B_{L/2}$. Thus
$$
 \|dU_L(h)-P_L\|_2\gtrsim\epsilon h,\qquad
 \|\partial_xP_L\|_2\simeq\epsilon,\qquad
 \|P_L\|_{\dot H^a}\simeq_a\epsilon L^{1-a}.
$$
For fixed small $h$ and $L\to\infty$, the homogeneous
term alone cannot bound the inhomogeneous increment.
On the right of (1) the low-frequency power one gives
the correct size. Any strictly larger power there would
give a bound tending to zero by dilation of the fixed
smooth data.

Conversely take $h=\theta L$ with $0<\theta<1/2$
fixed sufficiently small for the common lifespan and
$L\downarrow0$. The nonzero smooth slope increment
then has homogeneous norm $c_{\theta,a} L^{1-a}$.
One may also use smaller spatial scales than $h$ in
a high-frequency test, as detailed below.

## 6. Arbitrarily large frequencies at a fixed observation time

Fix a small $h>0$ within the common interval for a
bounded family $M\le1$, $A\le1$, $q_*=1$. Take
$\lambda\to\infty$ with $\lambda h$ an odd multiple of
$\pi$. Use the same nested cutoffs of §5 on the initial
traces of the exact wave
$$
        \epsilon\lambda^{-7/3}\cos(\lambda(x^1-t)).
$$
The cutoff height has no derivative of the cutoff in
the region of nonzero velocity. Thus the initial $Q$
is at least one. Derivatives on the oscillation cost
$\lambda$ and spatial Fourier translation of a smooth
cutoff gives
$$
       \|P_\lambda\|_{H^b}\lesssim_b
                \epsilon\lambda^{b-4/3},\qquad b\ge0.
$$
Choose $\epsilon$ small independently of $\lambda$.
D21a gives the exact solution on $B_{1/2}$ up to $h$,
taking $h<1/2$. The velocity increment there has size
$2\epsilon\lambda^{-4/3}|\sin(\lambda x^1)|$.

Pair the signed increment with
$\eta(x)\sin(\lambda x^1)$, where $\eta$ is nonnegative,
smooth, compactly supported in $B_{1/2}$ and has positive
integral. The pairing has absolute size at least
$c\epsilon\lambda^{-4/3}$ by integration by parts on
the double frequency. The test has $H^{-a}$ norm at
most $C_a\lambda^{-a}$ by rapid Fourier decay away from
the translated centers. This gives
$$
     \|d\phi_\lambda(h)-P_\lambda\|_{H^a}
                   \gtrsim_a\epsilon\lambda^{a-4/3}.
$$
An additional bounded factor tending to zero as
$h|\xi|\to\infty$ in (1) would fail. Indeed the data
are finite sums of translated Schwartz profiles in
frequency with coefficients $O(\epsilon\lambda^{-4/3})$.
The part outside the two balls of radius $\lambda/2$
about the centers is smaller by any fixed power.
These tests concern the increment estimate. They give
no converse at a prescribed frequency for general data.
