# L32-03b · Review of the dual comparison

26 December 2026 · [Card](L32.md) · [Manuscript](../tex/uniqueness.tex)
· [Comparison calculation](L32-02-comparison.md)

## 1. Claim and scope

The fixed-plane uniqueness claim is supported by the reviewed inputs.
For $|p|\le A_1$, $Q_p\ge q_1>0$ keep the chart $y=C_p X=(t,x)$
and original slices. Let $q,w$ be real distributional slopes on
a nondegenerate compact interval $J$ with $dv=0$ and
$\partial_\alpha\mathcal P^\alpha(v)=0$ for $v=q,w$, where
$$
 P_v=p+C_p^Tv,\qquad a_v=Q(P_v)^{-1/2},\qquad
 \mathcal P(v)=C_p a_v m^{-1}P_v,\qquad
 d\mathcal P_v=a_v H_v,\qquad H_v=\mathbf g_v^{-1}.
$$
Use $dt,dx$ and positive component norms. Suppose they agree at one
time in the continuous $L^2$ representatives and
$$
 \operatorname*{ess\,sup}_{t\in J}
 \left(\|q(t)\|_{H^{5/3}}+\|w(t)\|_{H^{5/3}}+
   \sup_{l\ge0}\sqrt{1+l}\,\mu_l^{5/3}\|P_l q(t)\|_2\right)
 \le \epsilon_* .                                                   \tag{D1}
$$
For $\epsilon_*$ small depending only on the plane bounds and fixed
profiles, $q=w$ throughout $J$. Neither mass nor a sum of time
suprema is assumed. The argument uses the weighted block supremum
of the reference and needs no estimate on its $\ell^6$ norm $Z$.

Here $Q(P_v)\ge3Q_p/4$ by Sobolev smallness. The inverse for
$(\mathcal P^0(v)-\mathcal P^0(0),v_{\rm sp})$ in manuscript §2
retains the term $-\beta_p\cdot D_p^Tv_{\rm sp}$ in $n_pv_{\rm t}$.
Its first input before subtraction is $-n_pP_{v,0}/\sqrt{Q(P_v)}$.
Integrating the spatial divergence and mixed curl gives Lipschitz
$L^2$ traces of this tuple. Inversion on its bounded range gives the
same for $v$. Restriction to bounded Fourier balls and exhaustion
give the top bound at every time. Interpolation gives $C H^b$ for
$3/2<b<5/3$.
Differentiating the tuple by difference quotients now gives
$\partial_t v=\mathcal F(v)=\mathsf A^i(v)\partial_i v\in C L^2$,
including one-sided derivatives. In particular
$$
 \mathcal F(v)=\partial_i(\mathsf A^i(0)v)
       +(\mathsf A^i(v)-\mathsf A^i(0))\partial_i v
       \in C\dot H^{-1}.
$$
The product is in $C(L^1\cap L^2)$, using uniform convergence of the
coefficients. Use integrability of $|\xi|^{-2}$ on the unit ball.
Thus $D(t)=\|w(t)-q(t)\|_{\dot H^{-1}}$ is continuous and finite
from the common trace, even when neither slope belongs to this
space. Each fixed block is continuous, so essential bounds in
(D1) pass to the representatives.

## 2. Low output and an endpoint test

I obtain the stronger exponent of comparison (10) for the whole
range $5/3\le r\le7/4$ by the covariance in manuscript §3. On one
slice take $E=\|v\|_{H^r}$ small, $\lambda=2^j$, $z=\mathsf S_j v$,
$\delta_y=v(\cdot-y)-z$, $L_y=1+\lambda|y|$. Denote convolution
averaging by brackets. The exact difference is
$$
 f=\mathsf S_j\mathcal F(v)-\mathcal F(z)
  =d\mathsf A^i_z[B_i]+R,\qquad
 B_i=\langle\delta_y\otimes\partial_i\delta_y\rangle
    =\mathsf S_j(v\otimes\partial_i v)-z\otimes\partial_i z .
$$
The remainder is bounded by averaging $C|\delta_y|^2
|\partial_xv(\cdot-y)|$ with absolute kernel. Plancherel gives
$\|\delta_y\|_{H^s}\lesssim L_y\lambda^{s-r}E$ for
$s=1,3/4$ since $0\le r-s\le1$. Even at $r=7/4$ there is no
logarithm in the $L^4$ estimate. Indeed
$$
 \|U\|_4^2\lesssim\sum_{m\le n}2^{-3(n-m)/4}
 \big(\mu_m^{3/4}\|P_mU\|_2\big)\big(\mu_n^{3/4}\|P_n U\|_2\big)
 \lesssim\|U\|_{H^{3/4}}^2
$$
by expanding $U^2$ and using Bernstein on the lower index.
Hence $\|R\|_{6/5}\lesssim E^3\lambda^{3/2-2r}$ by $4,4,3$.
For $B_i$ use $\|\delta_y\|_\infty\lesssim L_y\lambda^{3/2-r}E$
from the block sum with $\min(1,\mu_k/\lambda)$, and the $s=1$
bound. This gives $\|B_i\|_2\lesssim E^2\lambda^{5/2-2r}$,
enough above output $\lambda/4$.

Below that output, the symbol of $B_i$ vanishes if either input has
radius $\le\lambda/2$. Both smooth multiplier values and the output
multiplier would equal one. Retain only the two sharp high inputs.
Bernstein on each block after the restriction bounds the first in
$L^3$ by $C E\lambda^{1/2-r}$ and the differentiated second in
$L^2$ by $CE\lambda^{1-r}$. Pass from their $L^{6/5}$ product to
$\dot H^{-1}$ before restricting the output. This handles opposite
signs down to zero and $j=0$. Multiplication by $d\mathsf A^i_z$
costs $C(|p|+E)$ on $\dot H^{-1}$ by the product rule on
$\dot H^1$ and $\|\partial_x z\|_3\lesssim E$. Thus
$$
 \|f\|_{\dot H^{-1}}\lesssim (|p|+E)E^2\lambda^{3/2-2r}.              \tag{D2}
$$
For (D1) this gives the required $11/6$. The use of (D2) after
taking the slice supremum costs no interchange of a sum with it.

To test low outputs take a fixed tilt with $\ell_0\ne0$,
$\ell=C_p^{-T}p$, and a real nonzero Schwartz $G$ supported in
$3<|\xi|<4$ in frequency. At time zero take slope
$v=A(G,\partial_xG)(\lambda x)$, $A=\eta\lambda^{-1/6}$,
with perturbation height $A G(\lambda x)/\lambda$. These data
are timelike for small $\eta$ and L27 Lemma 3 gives an exact smooth
graph at least locally. Here $z=0$. The quadratic time row at unit
scale has integral $4\ell_0\|\partial_xG\|_2^2$, by integrating
eq:path-symbol. Its transform stays nonzero in a ball about zero.
After projection below $\lambda/4$ the leading $\dot H^{-1}$
norm is therefore comparable to $A^2\lambda^{-3/2}$.
The Taylor error costs $O(A^3\lambda^{-3/2})$ by $L^{6/5}$
scaling before restriction. This realizes $\eta^2\lambda^{-11/6}$
on a slice, up to tilt constants. Taking $\eta$ smaller by
$(1+j)^{-1/2}$ gives the weighted example on $[-1,1]$ by L27
Lemma 4 with the same power and the corresponding squared loss.
A generic multiplication by
$\lambda^{-1}$ on low outputs has no justification.

## 3. Smooth comparison on the shorter interval

Set $h_j=1/(1+j)$ and take the exponents of eq:path-gap. For
example $\theta=65/36$, $a=67/100$, $a'=27/40$, $b=501/500$
give $a-2b/3=1/500$ and $\theta-8a'/3=1/180$. Take smooth
compatible traces in the convex ball of
$$
 R_j(v)=\|v\|_{H^{5/3}}+
  \sup_l \max(1,\sqrt{1+l}\,2^{-(l-aj)_+/32},2^{(l-j)_+/32})
       d_l^{5/3}(v),\qquad d_l^{5/3}(v)=\mu_l^{5/3}\|P_lv\|_2 .
$$
I checked the following sequence of uses of the reviewed estimates.

1. Start L27 Lemma 3 on smooth data. On either existing segment
   $K$ from the initial face of length $h\le h_j$ temporarily
   assume small $E_q=\sup_K\|q\|_{H^{5/3}}$ and $X=\sum X_l\le1$,
   $X_l=\mu_l\|P_l q\|_{L^2_K L^\infty_x}^2$. For the envelopes
   $c_l$ of L25 eq:cnt-sizes, L19 with $\omega_n=2^{-|n-l|/8}$
   has margin $5/24$. With the unit weight as well this gives
   L25 eq:cnt-prop under the temporary assumptions. In particular
   $\|c\|_{\ell^2}\lesssim\|v\|_{H^{5/3}}$ and
   $c_l^2\lesssim\sum_n2^{-|l-n|/4}d_n^{5/3}(v)^2$.
   The square of the ratio of the weights in $R_j$ costs at most
   $(1+|l-n|)2^{|l-n|/16}$. The combined kernel is summable.
   Thus $\sup_K R_j(q)\le C R_j(v)$. The weights possibly exceeding
   one enter after L19.
2. At $l\ge1$ put $k=\lfloor 2l/3\rfloor$, $M=2^k$,
   $\lambda=\mu_l$. L25 eq:cnt-fixed gives a count bounded by
   $C(1+\lambda^{1/3}(h+\mathcal J_k))$ at $\sigma=1/2$
   because $M^2/\lambda,\lambda/M\lesssim\lambda^{1/3}$.
   L25 eq:cnt-times applies to this count. The last component
   $\lambda q$ of the projected field gives
   $X_l\lesssim\lambda^{1-4/3}c_l^2 N_{l,k}
   \log(1+\lambda h/N_{l,k})$. This uses both signs and the
   angular sum inside L25, adding squared observations over pieces.
   For $l=0$ use $X_0\lesssim h c_0^2$.
3. Let $Y=\max_{n\le aj}(1+n)X_n$. For $l\le bj$ the convolution
   $\mathcal J_k\lesssim\sum_n2^{-|k-n|/2}X_n$ costs at most
   $C(Y/(1+l)+2^{-(a-2b/3)j/2}X)$, splitting at $aj$.
   Since $(1+l)h\lesssim1$, we get $X_l\lesssim c_l^2(1+Y)$
   there and $Y\lesssim R_j(v)^2(1+Y)$. Absorb, then sum by
   $\|c\|_{\ell^2}$. For $l>bj$ the sum costs at most
   $C R_j(v)^2\sum_{l>bj}(1+l)2^{-(l-j)/16}\lesssim_b R_j(v)^2$.
   Consequently both $E_q$ and $X$ improve strictly on one fixed
   small trace ball. They are continuous in the running endpoint
   by smoothness. L26 eq:hi-goal now supplies the $H^3$ bound
   for L27 restart and the $H^5$ bound for finite increments.
   This yields both closed halves, with a uniform radius for all
   $j$. The original $Z$ hypothesis of L25 Lemma 3 is absent
   from the three steps above.

## 4. Two parameter limits and the target time

Every linear interpolant in this ball has the same small slope,
mass and timelike bounds. For a height increment $V$ over parameter
step $\delta$, let $A_q=a_qH_q$, $L_qV=\partial_\alpha
(A_q^{\alpha\beta}\partial_\beta V)$. L29 eq:cmp-pre uses the
positive symmetrizer and the $H^5$ bound just obtained, giving
$\|dV\|_{C H^2}+\|\partial_t dV\|_{C L^2}\lesssim_{\rm pair}\delta$.
The differentiated Taylor remainder then gives
$\|L_qV\|_{L^1(L^2\cap L^{6/5})}\lesssim_{\rm pair}\delta^2$.
Fix the $L^6$ representative by subtracting a height constant.
L28 eq:jac-increment applies on the smooth background, with
$\Theta=a_q\partial q$ and the full frame derivative from L13.
The factor $a_0/a_q$ in $dV_{\mathbf g}$ already enters the
vertical identity. Summing the increments eliminates the
pair-dependent term and gives uniform $L^2$ comparison.

For the dual step choose a smaller fixed radius so every terminal
background trace has room in that $L^2$ comparison ball. Prescribe
test height $f$ and velocity $-(g_*+A_q^{0i}\partial_i f)/A_q^{00}$
at $s_0$ for compact smooth $f,g_*$. Multiplying the test by
$\eta>0$ fits this ball for each fixed $j,q,f,g_*$. The height
difference quotient $W$ satisfies $\sup\|dW\|_2\lesssim
\|\partial_x f\|_2+\|g_*\|_2$ and $\|L_qW\|_{L^1 L^{6/5}}=O(\eta)$
by using the segment to a fixed admissible perturbation.
With $\pi_q(V)=-A_q^{0\beta}\partial_\beta V$ the current
$W A_qdV-V A_qdW$ has time component $V\pi_q(W)-W\pi_q(V)$.
Its terminal minus initial integral equals
$\int_0^{s_0}\int(W L_qV-V L_qW)\,dx\,dt$ even for $s_0<0$.
Both heights lie in $C H^1$ when the launch difference has
finite $\dot H^{-1}$, by spatial gradient inversion and integration
in time. The multiplier argument of L29 eq:cmp-mult gives
$\|dV\|_{\dot H^{-1}}\simeq\|V\|_2+\|\pi_q(V)\|_{\dot H^{-1}}$.
Take $\eta\to0$ first, the two terminal test suprema next, and
finally sum the slope increments and let $\delta\to0$. The
uniform bound survives for both signs of time. This reproduces
the argument on the new ball without importing L29's original
trace threshold.

Reserve one further fixed factor in the radius. For a smooth
path $z$ in that smaller ball and target $t$, compare
$\mathcal U(t-s-d)z(s+d)$ with
$\mathcal U(t-s-d)\mathcal U(d)z(s)$. All durations fit the
interval, including a step away from $t$. Smooth uniqueness
identifies the second expression with $\mathcal U(t-s)z(s)$.
Integrating $\partial_t z-\mathcal F(z)$ plus the difference
of the two $\mathcal F$ terms gives the bound in eq:path-increment.
Mixed curls of a general path enter its lower residual rows.
The one-sided upper derivative argument in manuscript §6 uses
only pointwise remainders. The partition proof of comparison (8)
also works, since the $H^4$ bounds on all launches of this one
path give a uniform $H^2$ time derivative bound on their short
flows. Both procedures cost one comparison factor per short
interval, with the path limit taken at fixed $j$.

## 5. Closing the comparison and locating its boundary

On $D(t)\le2^{-\theta j}$, the lower range $l\le a'j$ obeys
$$
 \sqrt{1+l}\,d_l^{5/3}(w-q)
 \lesssim \sqrt{1+j}\,2^{(8a'/3-\theta)j}
$$
by projection from $\dot H^{-1}$, including the ball. On the
remaining support $a'j<l\le j+2$ the middle weight in $R_j$
costs at most $C\sqrt{1+j}\,2^{-(a'-a)j/32}$ and the upper
weight is bounded. Thus (D1) admits both cutoffs as paths for
all sufficiently large $j$. For $|t-s|\le h_j$, comparison of
the smooth launches and (D2) give
$$
 D(t)\le C_0 D(s)+ C_0(2^{-8j/3}+|t-s|2^{-11j/6}),\qquad C_0\ge2 .
                                                                    \tag{D3}
$$
The first error is the two final tails. In comparison (20)–(21)
the distance is instead $\|\mathsf S_j(w-q)\|_{\dot H^{-1}}$,
so the first error disappears and the lower projection estimate
is applied directly to the truncated difference.

Choose $0<\tau\le1$ with $\tau\log_2 C_0<11/6-\theta$.
From an agreement point, $m\le1+(1+j)\tau$ steps in either
direction cost at most $4C_0^m2^{-11j/6}$ by (D3). This is
$o(2^{-\theta j})$, excluding a first exit on the closed segment.
Send $j$ to infinity, then start again from actual equality.
For the truncated version pass on each fixed block. The argument
needs the gap $11/6-16/9=1/18$. The $L^2$ defect $2^{-5j/6}$
alone reaches only $l<j/2$. The estimate
$Z(\mathsf S_jw)\lesssim\sqrt{1+j}\,E$ used directly in the
L25 mass bound would suggest a length of order $(1+j)^{-3}$ at
fixed small $E$, whose iterated comparison cost defeats this step.

L31 provides (D1) for the reference after decreasing the launch
threshold, using $Z_I$ at equality and
$\sup_l\sqrt{1+l}\,2^{-\Delta l}\lesssim\Delta^{-1/2}$ at
positive gap. Equality therefore continues against any timelike
$C H^{5/3}$ solution with the same trace by relative openness
and closedness. For $L^\infty H^{5/3}$ with the uniform margin
the argument needs local essential smallness near agreement.
Equality determines heights up to one common additive constant.
L30 compares smooth physical graphs under its own trace hypotheses.
No step above transfers the global negative norm to a physical cone.

I found no unsupported line in this fixed-plane comparison. The
first further estimate for the unweighted construction in comparison
(22) remains
$$
 \mathcal I(K)\stackrel{?}{\lesssim}H_{2/3}(K)^2
 \quad (0<|K|\le1,\ E_q\le\varepsilon,\ \mathcal I(K)\le1)
$$
on smooth exact graphs. A single velocity annulus of $H^{5/3}$
size $(1+l)^{-1/4}$ already precludes inferring (D1)'s reference
weight from unweighted trace smallness. The obstruction is to that
inference alone. In §3 it is the estimate for $Y$ that would need
a replacement without the weight.

## Local versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L32.md) | (L32.1)–(L32.3) | 053DA8156A17 |
| [Conventions](../notes/notation.md) | Plane chart and spatial blocks | F19C3033D2F3 |
| [Manuscript](../tex/uniqueness.tex) | §§1–3, eq:path-symbol, §§5–7, Lemmas 3–5 | 6963A4D21C4D |
| [Comparison](L32-02-comparison.md) | §§4–9, (6)–(22) | 8026692AE7E5 |
| [L13](../tex/frame.tex) | eq:frame-chart, Lemma 1 | B24472725A08 |
| [L19](../tex/propagation.tex) | eq:pr-weights, Lemma 3 eq:pr-after | 38C7D1A39BB5 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-fixed, eq:cnt-convolution, eq:cnt-fields, eq:cnt-times, eq:cnt-prop | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | §1 eq:hi-goal and Lemma 3 | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | eq:sm-local, eq:sm-solved, Lemma 3 and restart in Lemma 4 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | §§1, 3–4, eq:jac-prop, eq:jac-vertical, eq:jac-increment | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | §§2–3, eq:cmp-pre through eq:cmp-dualstep | 55FF8359763C |
| [L30](../tex/balls.tex) | §§1, 4, eq:ball-target, eq:ball-common, scope only | 349BA2C1F077 |
| [L31](../tex/completion.tex) | Lemmas 1–2, eq:lim-regularity, eq:lim-comparison, eq:lim-neg | 7E3A111AEA50 |
