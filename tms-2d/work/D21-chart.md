# D21b · Physical traces of the constructed solutions

23 December 2026 · [Flux](D21-flux.md) · [Construction](D19-construction.md) · [Stability](D19-dependence.md)

## 1. Passage through the normalized chart

Fix $|p|\le A_1$, $Q_p\ge q_1>0$, and subtract a constant
and the affine height of slope $p$. For the remainder $f$
write $r=df$. Use the chart from the conventions,
$$
 y=C(t,x)=(n_pt,D_p(x+\beta_p t)),\qquad
 F=f\circ C^{-1},\qquad q=d_yF=C^{-T}r .
$$
Here $D_p=g_p^{1/2}$ with $g_p$ the slice metric at $p$.
The normalized inverse metric is $C H(p+r)C^T$. Since
$\ell+q=C^{-T}(p+r)$ and $\det C=\sqrt{Q_p}$, we obtain
$$
 \varrho_q U_q=(\det C)^{-1} C\mathcal J(p+r). \tag{1}
$$
Indeed $H(P)P=P^\sharp/Q(P)$ and $\varrho_q=\sqrt{Q(p+r)/Q_p}$.
Testing against a function pulled back by $C$ proves equivalence
of the two distributional equations. In (1) the right side
is evaluated at the corresponding physical point.

For ordinary perturbation traces the rule is
$$
 F[n_pt](y_{\rm sp})=
 \big(f,n_p^{-1}(f_t-\beta_p\cdot\partial_x f)\big)
              (t,D_p^{-1}y_{\rm sp}-\beta_p t). \tag{2}
$$
In reverse $f_t=n_p F_{y^0}+(D_p\beta_p)\cdot\partial_{y_{\rm sp}}F$
at $C(t,x)$. Both trace maps are uniformly bounded on
$\mathcal H^\alpha$ for each fixed real $\alpha$. Indeed the
linear spatial maps have singular values bounded above and
away from zero, translations are isometric and strongly
continuous, and differentiation maps $H^\alpha$ into
$H^{\alpha-1}$. This includes negative orders of the
velocity. The full slopes are related by constant matrices
on corresponding slices.

## 2. A common physical flow

Write $\mathcal P_t^p X=f[t]$ for the solution obtained by
(2) and D19a from perturbation data $X=(X_0,X_1)$ at zero.
For $s\ge7/3$ let
$$
 \mathfrak b_\alpha(X)=\|(X_1,\partial_x X_0)\|_{H^\alpha},
 \qquad
 \mathcal U_s^p=\{X\in\mathcal H^s:\mathfrak b_{4/3}(X)<c_0\}.
$$
Take $c_0$ so small that its product with the slope conversion
bound is strictly inside all D14, D18 and D19 data thresholds.
Then for $|t|\le1$ we have $|n_pt|\le1$. D19a (1), (3) and
D19f (1)–(2) give continuity into $C_t\mathcal H^s$,
$Q(p+df)\ge Q_p/2$ and, for $X,Y\in\mathcal U_s^p$,
$$
\begin{aligned}
 \sup_t\mathfrak b_{s-1}(\mathcal P_t^p X)
      &\le K_s\mathfrak b_{s-1}(X),\\
 \sup_t\|\mathcal P_t^p X\|_{\mathcal H^s}
      &\le K_s\|X\|_{\mathcal H^s},\\
 \sup_t\|\mathcal P_t^p X-\mathcal P_t^p Y\|_{\mathcal H^b}
      &\le K_b\|X-Y\|_{\mathcal H^b},\qquad 1/6<b<5/6 .
\end{aligned} \tag{3}
$$
Here and below the constants are uniform in the plane family.
The last line at $b=1/2$ also bounds the height difference in
$L^{20/3}_tL^5_x$ and $L^8_tL^{14/3}_x$ by the same right
side up to constants. Split at zero and use the factor
$n_p^{-1/u}(\det D_p)^{-1/v}$ in $L^u_tL^v_x$.

Whenever $h,\tau,h+\tau\in[-1,1]$ and $X,\mathcal P^p_h X$
are admissible, we have
$$
              \mathcal P^p_\tau(\mathcal P^p_h X)=\mathcal P^p_{h+\tau}X .
 \tag{4}
$$
For smooth data recenter physical time at $h$. The two
normalized charts differ by a constant translation, so
D14 uniqueness applies on the overlap. Approximate $X$
strongly in $\mathcal H^{7/3}$ and pass to the limit at both
starts by (3) and top continuity. The intermediate states
are eventually admissible since the domain is open.

## 3. Finite speed for constructed solutions

Take two admissible perturbations, allowing different fixed
planes and affine constants. If their full data agree on
$B_r$, their full traces agree on $B_{r-|t|}$ for $|t|<r$,
$|t|\le1$. To see this, convolve the data with the same
smooth nonnegative even unit mass kernel supported in
$B(0,\epsilon)$. It preserves the affine terms and contracts
the perturbation slope norm. Both smooth solutions exist
with the indicated margins. Their data agree on
$B_{r-\epsilon}$. Apply D21a (5)–(6) and pass to the limit
using top continuity on each smaller ball. This uses only
equality from the smooth estimate.

We will also need a directional version. Fix a compact
timelike family of reference slopes $p$ and $0<\delta\le1$.
For elapsed time of sign $\iota$ put
$$
 W_\delta(p)=-\iota\beta_p+
       (1+\delta)n_pD_p^{-1}\overline B(0,1).
$$
If the first constructed solution is based at $p$ with
$\mathfrak b_{4/3}(X)$ sufficiently small depending on
$\delta$, then for $0<h\le1$, agreement of the full data on
$$
             x-h\,\operatorname{int} W_\delta(p) \tag{5}
$$
implies agreement of the heights and full slopes at
$(\iota h,x)$.

Indeed by (3) and embedding, all smoothed first slopes
stay so close to $p$ that their velocity sets D21a (7)
lie in $W_{\delta/2}(p)$. The support values change
continuously in the slope, and the minor radii
$n_p/\|D_p\|$ are bounded below. The compact ellipsoid
$x-hW_{\delta/2}(p)$ lies strictly inside (5). Thus the
smoothed data agree there for all sufficiently small
$\epsilon$. Use the sections $x-(h-l)W_{\delta/2}(p)$
for $0\le l<h$. At outward normal $\omega$ the inward
speed is $\max_{V\in W_{\delta/2}(p)}(-\omega\cdot V)$
by differentiating the supporting plane. This suffices
by D21a (8). First take $l\uparrow h$ by continuity on
the smooth graphs, approaching along the moving centers.
Then send $\epsilon$ to zero. Point evaluation of both
entries and the gradient is continuous at the top order.

## 4. Stability in restriction norms

For a ball $B$ denote by $\mathcal H^b(B)$ the restriction
space with the infimum norm over global extensions of the
pair. Use the analogous norm for a scalar. In particular
negative order is defined by restriction of distributions.
For $X,Y\in\mathcal U_{7/3}^p$ and $1/6<b<5/6$,
$$
 \|\mathcal P^p_tY-\mathcal P^p_tX\|_{\mathcal H^b(B_{r-|t|})}
      \le K_b\|Y-X\|_{\mathcal H^b(B_r)},
        \qquad |t|<r,\quad |t|\le1 . \tag{6}
$$
There is no dependence on $r$ or on the final radius.

Write $D=Y-X$. We may approach the infimum on the right
with extensions $E\in\mathcal H^{7/3}$ of $D|_{B_r}$.
Indeed subtract $D$ from an arbitrary extension in
$\mathcal H^b$. The resulting distribution vanishes on
$B_r$. Dilate it about the center by $1+\rho$ to move
its support outside $B_{(1+\rho)r}$, convolve at radius
less than $\rho r/2$, then add back $D$. Dilation converges
strongly as $\rho\downarrow0$ in both Sobolev orders by
density and uniform bounds near the identity. Convolution
also converges and gives all higher orders for each fixed
smoothing radius.

Fix such an $E$. The segment $X_j=X+jD/m$,
$0\le j\le m$, stays strictly inside the slope threshold
by convexity of the perturbation norm. For large $m$ all
$X_j+E/m$ are admissible too. For $j<m$ these data agree
with $X_{j+1}$ on $B_r$. By §3 their evolutions agree on
the final ball. Therefore the difference of successive
outputs there costs at most $K_b\|E\|_{\mathcal H^b}/m$
by (3). Sum and take the infimum. The required subdivision
may depend on the extension, but its size cancels.
This proof avoids multiplication by a ball indicator
at order $-1/2$.
