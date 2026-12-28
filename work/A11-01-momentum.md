# A11-01 · Local momentum and the state derivative

21 December 2026 · [Card](A11.md) · [Traces](A11-01-traces.md) · [Comparison](A11-01-local.md) · [Result](A11-01.md)

Let $s=7/4$, $m=\operatorname{diag}(-1,1,1,1)$. Work on a compact
subcylinder where $\psi$ solves the timelike minimal graph equation
in distributions and
$$
 q=d\psi=(v,W),\qquad D_W=1+|W|^2,\qquad Q=D_W-v^2\ge c>0 .
$$
In the [A11 class](A11.md) the state $(\psi,v)$ is continuous in
$\mathcal H^s_{\rm loc}=H^{s+1}_{\rm loc}\times H^s_{\rm loc}$
and this margin follows on compact subsets by pointwise
timelikeness. It suffices below to have a locally bounded
$\mathcal H^s$ state continuous in $\mathcal H^r_{\rm loc}$
for each $r<s$ as in [T1–T5](A11-01-traces.md), on the region
where $Q>0$ for its continuous representative. Use the actual
state traces, including at time faces. All arguments may shrink
the spatial ball inside a larger one. Use $dx$ and positive
component norms.

## Recovering the acceleration

By [the graph conventions](../notes/notation.md),
$$
 \begin{gathered}
 \mathbf g=m+q\otimes q,\quad
 \mathbf g^{-1}=m^{-1}-Q^{-1}(m^{-1}q)^{\otimes2},\qquad
 n^2=Q/D_W,\quad \beta_{\rm sh}=vW/D_W,\quad
 T=n^{-1}(\partial_t-\beta_{\rm sh}),\\
 d\mu_g=\sqrt{D_W}\,dx,\qquad
 dV_{\mathbf g}=\sqrt Q\,dt\,dx=n\,dt\,d\mu_g,\qquad
 \sqrt Q\,\mathbf g^{-1}q=(-\pi,F),\quad
 \pi=v/\sqrt Q=\sqrt{D_W}\,T\psi,\quad F=W/\sqrt Q .
 \end{gathered} \tag{M1}
$$
Here $T$ is future directed. For a fixed plane $p$ with
$Q_p=1+m^{-1}(p,p)>0$ we have
$$
 \begin{aligned}
 \partial_t(\pi-p_0/\sqrt{Q_p})&=\partial_i(F_i-p_i/\sqrt{Q_p}),\\
 \partial_t(W-p_{\rm sp})&=\partial_x v .
 \end{aligned} \tag{M2}
$$
The second identity commutes distributional derivatives.
On the whole space with $q-p\in H^s$, bounded slope and a
uniform positive margin, the subtracted quantities are in
$L^2$ by smoothness of the maps on that range. One can smoothly
cut off the coefficients outside a larger compact timelike
range before taking differences. In particular this reasoning
does not require the entire segment to the plane to be timelike.

Choose $3/2<r<s$. Locally $q$ is continuous in $H^1$ and the
uniform norm by the $H^r$ embedding. Mollifying in space on
a larger ball converges in both norms uniformly in time on the
smaller cylinder. The classical chain rules converge in $C_tL^2$
on differentiated factors, since undifferentiated coefficients
converge uniformly and preserve a smaller margin. Hence
$$
 Q^{3/2}\partial_i F_i
  =Q\,\partial_i W_i+v W_i\partial_i v-W_i W_j\partial_i W_j .
$$
The right sides of (M2) are continuous in spatial $L^2$.
Pairing against compact spatial tests and integrating the
distributional equations identifies $U=(\pi,W)$ with the
time primitive of those right sides plus its value at any
one time. Continuity gives the formula also at included faces.
Thus $U\in C^1_t L^2_{\rm loc}$ with one-sided derivatives there.

Invert the momentum by
$$
 v=V(\pi,W)=\pi\frac{\sqrt{D_W}}{\sqrt{1+\pi^2}},\qquad
 V_\pi=\frac{Q^{3/2}}{D_W},\qquad V_{W_i}=\frac{vW_i}{D_W}.
$$
For a time increment $h$ write $\Delta U=U(t+h)-U(t)$. On the
compact range the Taylor remainder divided by $|h|$ costs
$$
 \frac{\|V(U+\Delta U)-V(U)-DV(U)\Delta U\|_2}{|h|}
    \le C\|\Delta U\|_\infty\|\Delta U/h\|_2=o(1). \tag{M3}
$$
The first factor tends to zero by continuity below the endpoint.
A second mixed term comes from $V_W\cdot\partial_xv$. Thus
$$
 \boxed{\displaystyle
 \partial_t v=\mathcal A(q):=
 \frac{Q\,\partial_iW_i-W_iW_j\partial_i W_j+
                              2vW_i\partial_i v}{D_W}.} \tag{M4}
$$
This agrees with [A10 (G2)](A10-01-graph.md). It is a continuous
$L^2_{\rm loc}$ function. The full Hessian is now determined by
the state. In particular $\Theta=Q^{-1/2}\partial q$,
$\mathbf\Gamma^\gamma_{\alpha\beta}=(m^{-1}q)^\gamma
\partial_\alpha q_\beta/Q$ and $k_{ij}=-n\mathbf\Gamma^0_{ij}$
are locally bounded by $C_{c,\|q\|_\infty}|\partial_xq|$
in positive components. Contracting gives
$\operatorname{tr}_{\mathbf g}\Theta=0$ and
$\mathbf g^{\alpha\beta}\mathbf\Gamma^\gamma_{\alpha\beta}=0$.
All these statements are in the original graph coordinates.

Let $D_c(t)=(\psi(t)-p_0t-p_{\rm sp}\cdot x-c_0,v(t)-p_0)$ for
a constant $c_0$. Since $\partial_t\psi=v$ also integrates in
$H^1_{\rm loc}$, the perturbation state has tangent
$$
 \frac{d}{da} D_c(t_*+\epsilon a)=
 \epsilon\big(v-p_0,\mathcal A(q)\big)(t_*+\epsilon a)
 \quad\text{in }\mathcal H^0_{\rm loc},\qquad \epsilon=\pm1.
 \tag{M5}
$$
Only the elapsed parameter is reversed. Both entries of this
tangent on an open ball are determined by the state there, since
spatial derivatives of coincident Sobolev functions agree on
the ball. No time derivative with values in $\mathcal H^s$
has been used.

## Size of the local tangent error

For an inner spatial ball $B$ the following additional bound holds
with constants depending on the local state bounds, compact
cylinder gaps and margin. Put $\mathcal T_c=(v-p_0,\mathcal A(q))$.
For signed increments within the cylinder,
$$
 \|D_c(t+h)-D_c(t)-h\mathcal T_c(t)\|_{\mathcal H^0(B)}
 \le C|h|^{7/4}. \tag{M6}
$$
In the continuous $\mathcal H^s_{\rm loc}$ class the right side
can be improved to $o(|h|^{7/4})$ on each fixed compact cylinder.
The [wave tests](A11-01-tests.md) address uniformity and larger
powers. The comparison below needs only the pointwise derivative.

Here are details at the fractional order. Multiply $q$ by a
spatial cutoff equal to one on a larger ball. A fixed smooth
compact cutoff is bounded on $H^\alpha$ for $\alpha\ge0$ by
Fourier convolution with its Schwartz transform, using
$\langle\xi\rangle^\alpha\lesssim_\alpha
\langle\xi-\eta\rangle^\alpha\langle\eta\rangle^\alpha$.
Use the smooth rational matrices $H^i$ from (M4) and
$\partial_tW_i=\partial_i v$, so $\partial_tq=H^i(q)\partial_i q$.
Their only denominator is $D_W\ge1$, so they can be evaluated
on the cutoff slope. The following estimates are local, with a
further cutoff after forming the right sides.

On $\mathbb R^3$ a coefficient $A$ with
$L_A=\|A\|_\infty+\|\partial_x A\|_{10/3}<\infty$ acts on $L^2$
and $H^1$ with norm at most $CL_A$ by the product rule and
$\|w\|_5\lesssim\|w\|_{H^1}$. It therefore acts on $H^{3/4}$.
Indeed at input $j$ and output $k$ using the spatial blocks of
[A10](A10-01.md), the $L^2$ block bound costs
$CL_A\min(1,2^{j-k})$ times the input $L^2$ norm, including the
ball. Use the first bound for $k\le j$, the derivative bound for
$k>j$. The kernel $2^{3(k-j)/4}\min(1,2^{j-k})$ is summable in
the difference of indices. Apply Young on $\ell^2$ and finite
overlap at each slice. Both spatial embeddings
$H^1\hookrightarrow L^5$ and $H^{3/4}\hookrightarrow L^{10/3}$
follow by Bernstein and Cauchy–Schwarz with strict losses
$3(1/2-1/5)=9/10<1$, $3(1/2-3/10)=3/5<3/4$.

For $A=H^i(q)$ the coefficient norm is uniformly bounded by
the $H^s$ bound and the spatial chain rule. This proves a
uniform local $H^{3/4}$ bound on $\partial_t q$. For strong
$H^s$ continuity, $A$ varies continuously in this multiplier
norm and hence $\partial_t q$ is continuous in $H^{3/4}$,
so $D_c$ is locally $C^1$ in $\mathcal H^{3/4}$.
Even in the bounded case the local change in $q$ in $H^{3/4}$
costs $C|h|$. Integrate after a fixed spatial cutoff and a finite
Fourier truncation of the $L^2$ identity, then pass by Fatou.
Thus locally, using nested cutoffs,
$$
 \|\Delta q\|_{H^1}
 \lesssim \|\Delta q\|_{H^{3/4}}^{3/4}
           \|\Delta q\|_{H^{7/4}}^{1/4}
 \lesssim |h|^{3/4} . \tag{M7}
$$
Local interpolation here is applied to the cutoff change in
the whole space. The last comparison is little-oh on a fixed
strongly continuous path. The change of $\mathcal A$ in $L^2$
is bounded by $C(\|\partial_x\Delta q\|_2+
\|\Delta q\|_5\|\partial_xq\|_{10/3})$ with the preceding bounds.
Together with the $H^1$ change of $v$ this controls
$\Delta\mathcal T_c$ in $\mathcal H^0$. Integrating proves (M6).
For the constructed map on the whole space the same estimates
apply to $q-p$, keeping constants in the coefficients. By A10
(2) the big-oh bound is uniform on the ball. The little-oh
statement here is for each fixed continuous path.
