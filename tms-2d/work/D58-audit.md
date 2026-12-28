# D58 · Limits of uniform comparison

24 December 2026 · [Question](D58.md) · [Theorem](../review/D58.pdf#page=490) · [Reader](../review/D58.html#sec:limits) · [TeX](../tex/limits.tex)

## Range and quantifiers

[Theorem 42.1](../review/D58.pdf#page=490) answers the necessity
question in [(41.49)](../review/D58.pdf#page=489) for smooth
Sobolev data. Take any fixed normalized chart
[(2.3)](../review/D58.pdf#page=6) and any real $s\ge7/3$.
Work on any nonempty $\mathcal H^s$-open subset of
$\mathcal U_s=\{D:\|q[D]\|_{H^{4/3}}<\varepsilon_0\}$
in $\mathcal H^s=H^s\times H^{s-1}$. In particular we may
impose $\|q[D]\|_{H^{s-1}}<M$ for any $M>0$.

A bound on the ordinary pair, with constant independent of
higher norms, satisfies
$$
 \|\Delta F[t_*]\|_{\mathcal H^b}\lesssim\|D_*\|_{\mathcal H^b}
 \quad\Longrightarrow\quad 2-s\le b\le s-1
$$
for any prescribed $0<|t_*|\le1$. The implication holds also
for the integral of the norm on any fixed positive-length
subinterval of $[-1,1]$. This gives the proposed necessary
range $[-\sigma,1+\sigma]$ at $s=2+\sigma$.

## How the examples enter the chart

The only evolution input is the [smooth theorem](../review/D58.pdf#page=261)
with its [symmetric system](../review/D58.pdf#page=262).
Estimate the slope difference on a shrinking disk using its
own smooth coefficients. The boundary matrix has sign
$\pm\mathsf B^\eta-V\mathsf S\le0$ for a fixed sufficiently
large speed $V$. Dependence of the interior constant on the
frequency is harmless for identical local data. Comparison
with small transverse translates removes the second spatial
variable on the full inner strip. Adding the translated
examples to a common smooth compactly supported pair places
them in every stated open set. See [localization](../review/D58.pdf#page=492)
and [the cutoff test](../review/D58.pdf#page=493), including
the Fourier tail at negative orders.

On rotating to $p_{\rm sp}=(0,p_2)$, the transverse shift
persists. With $r=t/n_p$ the normalized line $x^2=0$ follows
$X^2=-p_0p_2r/d_p^2$ in the original variables. The reduction
[(42.3)](../review/D58.pdf#page=491) gives
$Q=d_p^2(1-P^2+R^2)$ and the ordinary velocity is
$(d_p/n_p)(P-v_p)$. The chart stays fixed as the speed varies.
This covers every allowed plane, including families that
exclude $p=0$.

## Error and the two outputs

Use $\tau=\lambda t/n_p$, $\theta=\lambda x^1$. The
[opposite characteristic](../review/D58.pdf#page=494) transports
$U_\iota=P+\mu_\iota R$, where $\mu_\iota=\iota\sqrt{1-U_\iota^2}$.
In [(42.8)](../review/D58.pdf#page=495) only the trial profile
is differentiated in the error term. The Gronwall factor
is bounded by $\exp(C\lambda a)$ for slope amplitude
$a\le\epsilon\lambda^{1-s}$. The exact solution covers the
whole interval by smooth existence and the slope stays in a
common region of invertibility. Both time directions are used.

- In the [high test](../review/D58.pdf#page=496) prescribe the
  same oscillatory velocity for both graphs. The data difference
  is exactly $(0,\chi d_p(v_\lambda-v)/n_p)$ for fixed
  $v\ne0$ sufficiently close to $v_p$.
  The trial waves have a speed difference $-\eta/\lambda$.
  Their initial mismatch of size $O(a/\lambda)$ stays of that
  size. Testing the spatial derivative gives
  [(42.12)](../review/D58.pdf#page=497) with
  $a=\epsilon\lambda^{1-\max(s,b)}$. The ratio grows at least
  as $\lambda^{\min(1,b+1-s)}$ for $b>s-1$.
- For the [low test](../review/D58.pdf#page=498) set
  $a=\epsilon\lambda^{1-s}$. The common height and opposite
  velocity oscillations yield a nonoscillatory term
  $2v a^2\sin(2c\tau)$ in the difference of $P$, $c=\sqrt{1-v^2}$.
  Omitting the quadratic correction leaves a residual of order
  $a^2$. Even the bound $O(\lambda a^2)$ would swamp the signal.
  With the correction the residual is $O(a^3)$, giving
  $O(\lambda a^3)=o(a^2)$ throughout the interval. A fixed
  spatial test costs only $O_b(1)$. Select real frequencies
  with $2c\lambda |t_*|/n_p=\pi/2$ modulo $2\pi$ or integrate
  the absolute sine. The ratio in [(42.17)](../review/D58.pdf#page=499)
  grows at least as $\epsilon\lambda^{2-s-b}$ for $b<2-s$.

## Independent check from momentum

The same disk comparison with translation by $2\pi/\lambda$
in $x^1$ gives periodicity on the inner strip for large
$\lambda$. Write brackets for the average over one period
there. The current in [(42.4)](../review/D58.pdf#page=491)
conserves $\langle J\rangle$ for $J=P/\sqrt{1-P^2+R^2}$.
The two initial averages agree by reflection. With $U=P-v$,
$$
 c^3 J=vc^2+U+\frac{3v}{2c^2}U^2-\frac v2R^2+O(a^3).
$$
There is an independent way to compute the quadratic terms.
Along the characteristics the invariants stay within $O(a)$
of their background values by the two initial profiles.
The speeds differ from $\pm c$ by $O(a)$. Thus the two feet
in $\theta$ differ from $\theta\pm c\tau$ by $O(a|\tau|)$.
Inverting the invariant map to first order gives
$$
 U_\pm^{\rm vel}=aB_\pm'\sin\theta+O(a^2(1+|\tau|)),\qquad
 R_\pm=a B_\pm\cos\theta+O(a^2(1+|\tau|)),
 \qquad B_\pm=\cos(c\tau)\pm\sin(c\tau),
$$
where $U_\pm^{\rm vel}=P_\pm-v$ refers to the two solutions.
Here the initial invariants are $v+U\pm cR+O(a^2)$, transported
at the opposite speeds. The errors are $o(a)$ uniformly.
Between the two solutions the differences of the averaged
squares are $-c^2a^2\sin(2c\tau)$ and $a^2\sin(2c\tau)$
respectively, up to $o(a^2)$. Equality of the momenta recovers
$\langle P_+-P_-\rangle=2va^2\sin(2c\tau)+o(a^2)$,
including the sign. The manuscript uses the stronger pointwise
expansion [(42.16)](../review/D58.pdf#page=499).

## Review and scope

[Corollaries 42.2 and 42.3](../review/D58.pdf#page=500) give
the two Hölder restrictions, failure of uniform continuity
of the top height on any such open set, and nowhere Fréchet
differentiability of any top height extension. The
[four additions](../review/D58.pdf#page=501) have exactly zero
alternating sum. At $v_p=0$ one uses a velocity change of size
$\lambda^{-1/2}$ to produce a speed change of size $\lambda^{-1}$.

Compared with [D18g](D18-limits.md), the argument includes
every allowed plane, every $s\ge7/3$, a single smooth velocity
difference in the high test and an arbitrary fixed nonzero
observation time in the low test. The earlier short-time
derivative agrees after adjusting the oscillatory velocity
by $c$. The absolute product obstruction in the first two
parts of D18g concerns a different estimate.

Independent derivations treated the two tests. Three fresh AI
referee passes examined the characteristic reduction and cone
argument, the long-time remainder and negative orders, and the
high output and four-data proof. They supported the conclusions
under the smooth theorem. We made the transverse shift and the
inverse map explicit. The [checks](../tools/check.py) test
finite identities, powers and files. Human review is pending.

The examples leave both endpoints of the necessary interval
undecided. At $s=7/3$ the unsettled ranges are $[-1/3,0)$
and $(1,4/3]$. There is no inference of discontinuity at a
datum or sharpness of the well-posedness regularity. The
[next calculation](D59.md) concerns the higher order bounds
needed for a continuous extension.
