# D21e · Localization and the causal domain of one graph

23 December 2026 · [Statement](D21-flux.md) · [Comparison](D21-restart.md) · [Traces](D21-traces.md)

## 1. Subtracting the tangent plane on a ball

For data $(f,v)$ on $B_6=B(0,6)$ put $W=(v,\partial_x f)$,
$p=W(0)$, $h_0=f(0)$ or $h_0=\int\psi f$ for a fixed smooth
even unit mass bump in $B_1$. For $1/3\le\gamma\le3/8$ write
$$
 K_\gamma(W)^2=\|\partial_x W\|_{L^2(B_6)}^2+
 \iint_{B_6^2}\frac{|\partial_x W(x)-\partial_x W(y)|^2}
                         {|x-y|^{2+2\gamma}}\,dx\,dy .
$$
Fix $\chi\in C_c^\infty(B_5)$ equal to one on $B_4$.
The following bound uses only spatial slope variation,
$$
\begin{aligned}
 &\|(\chi(f-h_0-p_{\rm sp}\cdot x),\chi(v-p_0))\|_{\mathcal H^{2+\gamma}}
        +\|W-p\|_{L^\infty(B_5)}\\
 &\hspace{25mm}\lesssim K_\gamma(W). \tag{1}
\end{aligned}
$$
The extensions are by zero. For any interior cutoff the
local fractional norm including $L^2$ bounds the global
$H^\gamma$ norm of the product. Indeed expand the product
difference using the cutoff increment $C\min(|x-y|,1)$,
and use the support gap across the exterior. The global
difference integral equals a constant times the squared
$\dot H^\gamma$ norm by Plancherel and scaling in $x-y$.
The integral of $|e^{ix^1}-1|^2/|x|^{2+2\gamma}$ is
uniformly finite and positive on this range.

Subtract the ball average of $W$. Poincaré and the
preceding estimate on its gradient give an interior
$H^{1+\gamma}$ bound by $C K_\gamma(W)$ after cutoff.
The cutoff derivative times the difference from the mean
is controlled even in $H^1$. Embedding gives the supremum
bound and permits replacement of the average by $p$.
The height remainder has this slope difference as gradient.
Poincaré with the $\psi$ mean gives its local $L^2$ bound,
and changing to the center value costs at most the
gradient supremum on $B_1$. In differentiating the cutoff
height the term with $\partial_x\chi$ is then controlled
in $H^2$ by the local height and gradient bounds. This proves (1).

## 2. A common physical scale

For $W(z)=P(y+Rz)$, $0<R\le1$, and a global Sobolev slope,
$$
           K_\gamma(W)\lesssim R^\gamma\|P\|_{\dot H^{1+\gamma}} .
 \tag{2}
$$
The fractional part follows by global scaling. For
$\partial_z W$ in local $L^2$, use Plancherel above
frequency one and Fourier Cauchy–Schwarz below one
with $|\xi|^{-\gamma}\in L^2(B_1)$. For local slopes
apply (2) to a fixed cutoff equal to one on the physical
balls under consideration.

Work about a compact subset of the common domain, allowing
one-sided time faces. Assume the first graph is strictly
timelike there. Finitely many smaller cylinders inside
larger ones give uniform spatial clearance, a bound $M$
for both cutoff slope norms in $H^{4/3}$ and a common
time modulus $\omega$ of the slopes in supremum norm by
D21c. The first slopes belong to a compact timelike family.
At any point $(a',y)$ where the two heights and full slopes
agree write their common values as $h_0,p$. For each graph use
$$
 G(\tau,z)=\chi(z)\left(\frac{\phi(a'+R\tau,y+Rz)-h_0}{R}
                         -p_0\tau-p_{\rm sp}\cdot z\right). \tag{3}
$$
For $|\tau|\le1$ in the available segment and all small
enough $R$, the extension satisfies
$$
        \sup_\tau\|G[\tau]\|_{\mathcal H^{7/3}}
                    \lesssim R^{1/3}M+\omega(R). \tag{4}
$$
Indeed apply (1)–(2) with the current central height and
slope. Replacing the latter by $p$ costs $C\omega(R)$.
The remaining constant in the height is bounded by
$R^{-1}|\int_{a'}^{a'+R\tau}(v(s,y)-p_0)\,ds|\le\omega(R)$.
This uses the continuous velocity.

On $B_4$ the full scaled slope is the physical slope at
the corresponding point. Testing the divergence equation
gives the common factor $R^3/R$. The traces have the
continuity of D21d by (3) of D21c. Choose one $R$ so
that (4) is sufficiently small for both extensions.
This choice is independent of the radius of prior agreement.
It needs strict timelikeness only for the common planes.

## 3. Exact speed one and local recovery of the top traces

Take $d<r<b_0$ in D21a (2). Use §2 on the compact cone
through elapsed time $d$ with initial radius $r$ and
a small relative neighborhood. Let $R$ suffice for D21d.
Fix a step from $l$ to $l+h\le d$ with $0<h<R/2$.
Suppose the traces agree on $B_{r-l}$ at time $a+\iota l$.

For any $y\in B_{r-l-h}$ choose
$$
              h<\rho R<\min(R,r-l-|y-x_*|).
$$
The slopes at the center agree since equality of the
height on an open ball gives equality of its spatial
gradient. The extensions (3) at this time and center
use identical affine data and agree initially on
$B(0,\rho)$. By D21d (1) and §3 there, their traces
agree after scaled time $\iota h/R$ on the ball of
radius $\rho-h/R$. In physical variables this contains
a neighborhood of $y$. All $y$ are allowed with the
same step. Induct over a finite partition of $[0,d]$,
then let $r\uparrow b_0$. This proves D21a (2), without
losing any extra radius at the steps.

There is a further consequence for one solution. At
each strict point apply §2 to the graph paired with
itself. D21d (1) identifies it on a relative neighborhood
with a D19 solution plus a plane, in physical variables.
Consequently its top traces are strongly continuous
locally on the strict region. To see this for an arbitrary
spatial cutoff supported there on a time slice, use a
finite spatial partition of unity on that slice and the
common, possibly one-sided, time neighborhood. By (2)
of D21c its acceleration is continuous locally into
$H^{1/3}$ there as well.

In particular two competitors with only locally bounded
top pairs agree on the cone if the first is pointwise
timelike and both satisfy the remaining assumptions of
D21a. No continuity in the top norm was used to choose
the scale or to prove the local comparison.

## 4. A directional comparison in one short step

Fix an endpoint $(a+\iota d,x_*)$. Assume the closed
backward Euclidean cone
$$
 \mathcal K=\{(a+\iota l,x):0\le l\le d,\ |x-x_*|\le d-l\}
$$
has a common relative neighborhood as in D21a and the
first graph is strictly timelike on $\mathcal K$. Take
a small compact spatial thickening within which the
first graph stays strict. Write $P=d\phi$ for its slope
and say the graphs differ at a point if their heights
or full slopes differ.

For $0<\delta\le1$ let $W_\delta$ be D21b §3. At a point
$(t,x)$ in the smaller thickening let $p=P(t,x)$.
For all sufficiently small steps $h>0$ going back to
$t-\iota h$ within the time interval we claim
$$
\begin{aligned}
 &\text{difference at }(t,x)\\
 &\quad\Longrightarrow\quad
 \text{difference at }(t-\iota h,y)
       \text{ for some } y\in x-h\,\operatorname{int} W_\delta(p) .
\end{aligned} \tag{5}
$$
The step bound may depend on $\delta$, uniformly over
the smaller thickening.

Suppose instead there is agreement on the whole open
ellipsoid. Its center is $y_0=x+\iota h\beta_p$.
At $(t-\iota h,y_0)$ there is a common slope $p'$.
By uniform continuity of $P$ and the positive lower
bound $m_*>0$ on the minor radii, the support function
of $W_{\delta/2}(p')$ minus that of $W_\delta(p)$ on unit
directions is at most $C|p'-p|-\delta m_*/2$. Thus for
all small enough $h$,
$$
              W_{\delta/2}(p')\subset\operatorname{int} W_\delta(p).
$$
Use (3) at this center with scale $R$ small enough for
D21d and the directional test of D21b for $\delta/2$.
This can be fixed before choosing $h$. Require $h<R/4$.
The prior ellipsoid is within the uncut region, and
the terminal point lies inside the D21d comparison ball
since $|x-y_0|\le h$. The two constructed solutions
then agree there by D21b (5), in the scaled coordinates.
Their gradients agree as well, since the smooth flux
argument gives equality of gradients up to the endpoint
and top convergence preserves point evaluation. D21d
identifies these states locally with both graphs. This
proves (5).

## 5. A causal curve through the closed set of disagreement

If the graphs differ at the endpoint, there is a Lipschitz
path $x(l)$ in $\mathcal K$, $x(d)=x_*$, through the
closure in $\mathcal K$ of their disagreement, with
$$
 \dot x(l)\in\mathcal V_\iota(P(a+\iota l,x(l)))
                       \quad\text{for almost every }l. \tag{6}
$$
Its initial point belongs to the spatial closure of the
disagreement on the initial slice. Thus agreement of the
ordinary initial data on an open neighborhood of all
such causal feet suffices for equality at the endpoint.
Here it suffices to take the feet of all curves satisfying
(6) ending there, without reference to the second graph.

Indeed take $\delta\downarrow0$ and for each $\delta$
an equal partition of $[0,d]$ with mesh tending to zero
and small enough for (5). Starting at the endpoint
choose successive earlier points of disagreement by
(5). Join the nodes by straight segments in elapsed time.
Each segment has velocity in $W_\delta$ evaluated at its
later node. By D21a (7), this set lies within distance
$\delta$ of the closed unit ball, since $n_p\|D_p^{-1}\|\le1$.
Thus the polygon stays within $\delta d$ of $\mathcal K$
on corresponding slices. Taking $\delta$ small keeps
every step in the prescribed neighborhood.

To ensure closure relative to $\mathcal K$ itself, for
$d>0$ start the construction instead at $(a+\iota(d-\epsilon),x_*)$,
still a disagreement for small $\epsilon>0$ by continuity.
Choose $\epsilon\downarrow0$ with $\delta d<\epsilon$.
Then all nodes lie in $\mathcal K$. Extend constantly
on the last $\epsilon$ of elapsed time for compactness
and use the velocity inequalities below on subintervals
strictly short of $d$. The case $d=0$ is immediate.

A subsequence converges uniformly to a path in $\mathcal K$
by compactness and the common Lipschitz bound. The nodes
become dense along this limit, giving both closure assertions.
For each unit covector $\xi$, the polygonal velocities
satisfy almost everywhere
$$
 \xi\cdot\dot x_\delta(l)
 \le\max_{V\in\mathcal V_\iota(P(a+\iota l,x(l)))}\xi\cdot V+o(1)
$$
with uniform error by continuity of the slopes and (7)
of D21a. Integrate on each subinterval and pass to the
limit. Differentiate for a countable dense set of $\xi$,
then use continuity in $\xi$ and convexity of the closed
ellipsoid to obtain (6). This requires neither uniqueness
of null generators nor a differentiable optical function.
On an affine graph the feet form exactly
$x_*-d\mathcal V_\iota(p)$, in accord with D21a §4.
