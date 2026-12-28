# D39 · Translations of the Codazzi field and source

23 December 2026 · [Question](D39.md) · [Draft, §23](../review/D39.pdf#page=104) · [TeX](../tex/translations.tex) · [Next question](D40.md)

## Result and hypotheses

[Proposition 23.1](../review/D39.pdf#page=104) gives (22.29)
with the local cost $\mathcal I(I)=\int_I B^2\,dt$ for either
sign of the shift, every tilt and both $F_{\rm src}=\mathcal S$
and $F_{\rm src}=\varrho\mathcal S$. The graph is smooth and exact,
in the normalized harmonic chart with the plane bounds of §2.
Assume $0<|J|\le1$, $E=\sup_J\|q\|_{H^{4/3}}\le e_*$ and
$\mathcal I(J)\le1$. Write $w_a=\Theta(e_a,e_b)$ for any column
and $b_l=\mu_l^{-\sigma}h_l$, $1/3\le\sigma\le7/8$. Each time
supremum in [(21.1)](../review/D39.pdf#page=84) uses all of $J$.
Take $dt,dx$ and positive component norms. The geometric density
is $\varrho\,dt\,dx=n\,dt\,d\mu_g$.

For $0<a\le1$, fixed $|h|=|(\tau,z)|\le C_0a$, $I\subset J$
an interval and $I_\tau=I\cap(I-\tau)$, set
$\mathfrak d(a)=\sum_l\min(1,a\mu_l)b_l$. Then
$$
\begin{aligned}
 \sup_{I_\tau}\|\delta_h w(t)\|_2&\lesssim\mathfrak d(a),\\
 \int_{I_\tau}\|\delta_h F_{\rm src}(t)\|_2\,dt
    &\lesssim\mathcal I(I)\mathfrak d(a),\\
 \|\delta_{(0,z)}F_{\rm src}(t)\|_2&\lesssim B(t)^2\mathfrak d(a),\\
 \|(\mu_j^\sigma\mathfrak d(\theta/\mu_j))_j\|_{\ell^2}
    &\lesssim\theta^\sigma H_\sigma,\qquad 0<\theta\le1 .
\end{aligned}
$$
The empty overlap contributes zero. At a low level integrate along
the segment, using $I_\tau+s\tau\subset I$ for each $0\le s\le1$.
At a high level use the two values. This costs the indicated minimum
and uses no frequency dependent subdivision or continuation past a
face. The sequence kernel changes branch at $l-j=\log_2(1/\theta)$.

## The two proofs

1. [The original connection, (23.3)–(23.4)](../review/D39.pdf#page=105).
   The inequality $[\Delta_l F]_{l,2}\lesssim B^2 b_l$ fails
   on temporal tilts by [Proposition 22.2](../review/D39.pdf#page=99).
   Retain $d_l\Lambda_l^x\mathcal T_l$ from
   [(22.14)](../review/D39.pdf#page=97), using $j=l$.
   For any nonnegative nondecreasing weights $\omega_l$ and
   $\alpha_m=\mu_m\|q_m(t)\|_2$, the contribution is bounded by
$$
 \sum_{m>0}\alpha_m^2\sum_{0\le l<m}\omega_l d_l\Lambda_l^x
 \lesssim B^2 E\sum_{m>0}\omega_m\mu_m^{-1/3} b_m .
$$
   This uses $\sum d_l\Lambda_l^x\lesssim B^2$ from §11 and
   $\alpha_m\le b_m$, $\alpha_m\lesssim E\mu_m^{-1/3}$.
   It includes the return of two high inputs to the ball.
   Taking unit weights proves absolute convergence on slices and
   in $L^1_I L^2_x$. The field converges in $C(J,L^2)$ by (22.2).

2. [Lemma 23.2, (23.5)–(23.12)](../review/D39.pdf#page=106).
   At final index $l$ set $V_l=\mathsf A^i(s_l)\partial_i s_l$.
   Replace the two explicit time rows in each transition $k\le l$
   by $\mathsf S_k V_l,\mathsf S_{k-1} V_l$ with zero at $-1$.
   Keep the exact coefficients, both slots, the full differentiated
   Gram factor and the solved form of (22.6). All derivatives still
   use $\partial_t s_k=\mathsf S_k\partial_t q$. In particular
   $\partial_t V_l$ costs just one time derivative of the slope.
   Smooth convergence of $V_l$ to $\partial_t q$, summability of
   $\|q_k\|_\infty$ and bounded transition products identify the
   same source in $C(J,L^2)$. Higher norms enter this identification.

   Use $d_n^*=[q_n]_{l,\infty}$, $\beta_l=\mu_l[q_l]_{l,2}$,
   $R_k=\sum_{n\le l}\min(\mu_k,\mu_n)d_n^*$ and
   $\mathfrak B_l^2=\sum_{n\le l}\mu_n(d_n^*)^2$.
   Integration by parts on the high inputs to a retained row
   gives $C R_k$ even at $k=0$. The changed earlier rows cost
$$
 \frac{\beta_l}{\mu_l}\sum_{k<l}d_k^*(\mu_k+R_l)
 \lesssim \frac{\beta_l}{\mu_l}R_l .
$$
   Keeping only the last transition omits this sum. The form
   contributes $C R_l$, and $R_l^2\lesssim\mu_l\mathfrak B_l^2$.
   Thus $[\Delta_l\widehat F]_{l,2}\lesssim
   \beta_l\mathfrak B_l^2\lesssim b_l B^2$. The altered arrays
   are algebraic and need not be connections of truncated graphs.
   This distinction resolves the apparent conflict with §22.

[On a slice](../review/D39.pdf#page=109) the stronger estimate
gives $\|F_{\rm src}\|_{H^\sigma}\lesssim B^2\|q\|_{H^{1+\sigma}}$
and the $L^2$ error after level $l$ has the additional factor
$\mu_l^{-\sigma}$. For output $j>l$ use one spatial derivative.
For $j\le l$, including the ball, use the value. This avoids
any support assumption on the nonlinear frame. The separate
time suprema in $H_\sigma$ still require propagation.

## The order of time integration

[Equation (23.14)](../review/D39.pdf#page=110) uses (13.2)
at each $n\le l$ to bound $\mathfrak B_l(s)$ by $C B(v)$
when $|s-v|\le C_0/\mu_l$. For $a\mu_l\le1$ either endpoint
can serve as $v$ throughout the segment. The low sum therefore
costs $\min(B(t)^2,B(t+\tau)^2)$ pointwise, the high sum costs
their sum. No time window of prescribed length needs to fit in $J$.

[Equation (23.16)](../review/D39.pdf#page=111) applies to measurable
$s:D\subset I\to I$ with $|s(t)-t|\le C_0a$. With $\rho=s_\#(dt|_D)$
and $m_r=\sup_v\rho([v,v+r])$, the integrated estimate with the
spatial supremum outside $L^2_x$ costs
$$
 \mathcal I(I)\sum_l\min(a\mu_l,1+\mu_l m_{1/\mu_l})b_l .
$$
For the first branch use a time window and Fubini. For the second
use cells of length comparable to $\mu_l^{-1}$, or the whole
interval if shorter. Bounded image density suffices for the
fixed-shift cost. For arbitrary shifts a supremum in time is
permitted with $\sum_l a\mu_l b_l$. The thin kernels of
[(23.26)](../review/D39.pdf#page=116) use the smaller cost by
integrating at fixed $h$ before summing over the displacement box.

## Sharpness and its limits

[Proposition 23.3](../review/D39.pdf#page=112) tests the full
divergence in column zero on every allowed plane. Fix a large
dyadic $\lambda=2^j$ first. The compatible trace $F(0)=0$,
$q_{\rm t}(0)=\delta f(\lambda x)$ uses a real pair of Fourier
bumps near $\pm(3/2,0)$ for $f$. The series in (21.10) with
$R^{1-N}$ for $R>2e^{2\lambda}$ gives an exact graph on $[0,1]$
for $\delta$ sufficiently small depending on $\lambda$.
Both linear wave signs give $(1+\lambda t)^{-1/2}$ decay.
The higher order error can be made smaller at each fixed
frequency. This gives [(23.21)](../review/D39.pdf#page=113)
without assuming the proposed uniform lifespan.

[The leading term on the face](../review/D39.pdf#page=114) has
profile $(f\partial f+f\partial f_0-f_0\partial f)\cdot\partial f$,
where $f_0=\chi_0(D)f$. The Lorentzian skew part averages the two
off-diagonal rows. Both slots of $\Theta$ then contribute equally.
The profile is positive near zero and $\|\mathcal D(0)\|_2
\gtrsim\lambda\delta^3$ for either density. The derivative bound
in (23.24) keeps the source close on $[0,c/\lambda]$.

- For all $0<a\le1$ on the same $I=[0,L/\lambda]$, integrate
  the signed difference at $\tau=\min(a,c/\lambda)$ before
  taking the norm. The two end intervals give the lower bound
  $c'\delta^3\min(1,a\lambda)$. For $\theta\lambda\ge1$ the
  output with $1\le\theta\lambda/\mu_k<2$ retains both data
  blocks with weight one. Their trace proves sharpness of
  $\theta^\sigma$ for the sequence modulus.
- On $J=[0,1]$ require $m_r\le r^{\gamma_0}$, $0\le\gamma_0<1$.
  Use $s(t)=t^{1/\gamma_0}$ for positive $\gamma_0$ and zero
  otherwise. [The lower bound (23.25)](../review/D39.pdf#page=115)
  is $c_{\gamma_0}\lambda^{1-\gamma_0}\delta^3$. For
  $0\le\xi<1-\gamma_0$ the proposed cost
  $\mathcal I(J)\sum_l\mu_l^\xi b_l$ is at most
  $C\lambda^\xi\delta^3\log(2+\lambda)$. Negative exponents
  cost still less. This rules out the time supremum inside the
  integral at the fixed-shift cost and determines the optimal
  polynomial power at $a=1$. A logarithmic gap remains. These
  examples concern the order of integration and the modulus.
  Sharpness of the well-posedness threshold remains open.

## Review and checks

Two independent AI derivations examined summation of the original
increments and replacement of the rows at all cutoffs. Two fresh
AI referee passes checked the upper estimates and the exact-graph
tests separately. Neither reported a blocking inference. The final
text specifies the trace lower bound from the two occupied levels,
distinguishes the carrier radius from the inverse frequencies,
and makes the spatial supremum and Borel kernel conventions explicit.

The [local checks](../tools/check.py) exercise finite ordered sums,
the earlier row costs, both branches of the shifted convolution,
the signed Gram derivative with both slots and the window power.
The [116-page PDF](../review/D39.pdf) was printed from the
[offline reader](../review/D39.html) with two linked contents pages.
The earlier sections begin one page later than in D38. Native
LaTeX compilation remains untested. The checks and AI reviews
leave human verification open.

The first remaining estimate is [(23.27)](../review/D39.pdf#page=116).
[D40](D40.md) addresses the short time window and support at both
faces. Propagation from a face, (1.7) and the nonlinear steps
remain pending in the manuscript.
