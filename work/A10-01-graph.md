# A10-01 · Passing the graph identities to the limit

21 December 2026 · [Card](A10.md) · [Tail](A10-01-tail.md) · [Result](A10-01.md)

Work in the original harmonic graph coordinates on $I=[-1,1]$.
Let $s=7/4$, $l\ge s$ real, $m=\operatorname{diag}(-1,1,1,1)$,
$|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$. Write
$$
 \phi=p\cdot(t,x)+f,\qquad r=df,\quad q=p+r=(v,W),\quad
 q^\sharp=m^{-1}q,\quad D_W=1+|W|^2,\quad Q=D_W-v^2 .
$$
Use spatial inhomogeneous blocks and $X_l$ from [A10](A10.md),
with $dx$ and positive component norms. Here $S_j$ has smooth real
even profile $\rho$, one on the unit ball and zero outside radius two,
$S_{-1}=0$ and $P_j=S_j-S_{j-1}$.

## Smooth identities

[The graph formulas](../notes/notation.md) give
$$
 \begin{gathered}
 \mathbf g=m+q\otimes q,\quad
 \mathbf g^{-1}=m^{-1}-q^\sharp\otimes q^\sharp/Q,\quad
 \nu=Q^{-1/2}(-q^\sharp,1),\quad
 \Theta_{\alpha\beta}=Q^{-1/2}\partial_\alpha r_\beta,\\
 \mathbf\Gamma^\gamma_{\alpha\beta}
   =\frac{q^{\sharp\gamma}}Q\,\partial_\alpha r_\beta,\qquad
 n^2=Q/D_W,\qquad \beta_{\rm sh}=v W/D_W,\qquad
 T=n^{-1}(\partial_t-\beta_{\rm sh}),\\
 g_{ij}=\delta_{ij}+W_iW_j,\quad
 k_{ij}=-n\mathbf\Gamma^0_{ij},\quad
 d\mu_g=\sqrt{D_W}\,dx,\quad dV_{\mathbf g}=\sqrt Q\,dt\,dx .
 \end{gathered} \tag{G1}
$$
In $T$ the shift acts as a spatial vector. With
$F(q)=Q^{-1/2}q^\sharp$ one has $DF=Q^{-1/2}\mathbf g^{-1}$.
Multiply $\partial_\alpha F^\alpha(q)=0$ by $Q^{3/2}$.
The time-time coefficient is $-Q-v^2=-D_W$, and each mixed
coefficient is $vW_i$. Since $\partial_tW_i=\partial_i v$,
$$
 D_W\partial_t v=Q\,\partial_i W_i-W_iW_j\partial_i W_j
                    +2vW_i\partial_i v,\qquad
 \partial_t W_i=\partial_i v . \tag{G2}
$$
Thus $\partial_t r=H^i(p+r)\partial_i r$ for bounded smooth
matrices on the uniform coefficient ball. These formulas are
used on smooth graphs before any limit argument.

## One smallness threshold at all orders

For $d\ge1$ take a product of $d$ scalar factors $h_b$ with at
most one specified spatial derivative on one factor. Let
$\epsilon=0,1$ count that derivative, and denote the resulting
product by $\mathcal P$. Then
$$
 \|\mathcal P\|_{X_{l-\epsilon}}
 \le C_l C_*^d d^{l-\epsilon}
 \sum_{a=1}^d\|h_a\|_{X_l}\prod_{b\ne a}\|h_b\|_{C_I H^s}.
 \tag{G3}
$$
Each $h_b$ belongs to $C_IH^l$ with finite $X_l$ norm.
For the proof telescope the product of the truncations $S_jh_b$
starting at $j=0$. At the $j$th step replace one factor by
$P_jh_a$ and use $S_j$ or $S_{j-1}$ on the others. Place the
increment in $C_I L^2$ and the remaining factors in $C_I L^\infty$
by $H^s\hookrightarrow L^\infty$. Bernstein costs $C2^j$ for
the derivative on **any** factor. The product lies in the spatial
frequency ball of radius $d2^{j+1}$. After projection to $k$ and
weighting, the kernel acting on $2^{lj}\|P_jh_a\|_{C_I L^2}$ is
bounded by $C_*^d$ times
$$
 2^{(l-\epsilon)(k-j)}\mathbf1_{\{k-j\le 2+\lceil\log_2 d\rceil\}} .
$$
Its $\ell^1$ cost is at most $C_l d^{l-\epsilon}$ since $l-1>0$.
This includes all low outputs and the ball. Apply the triangle
inequality before the output square sum. The truncated products
converge in $C_I L^2$ by Sobolev embedding on undifferentiated
factors and convergence in $C_I H^l$. For this last convergence
use finite overlap and the tails of the $X_l$ norms. Passing on
finite output sums proves (G3). The same proof on a single slice
gives the $H^l$ version. The base $C_*$ is independent of $l$.

Let $B$ be any of the undifferentiated coefficients above, including
$F$, $H^i$, $\mathbf g^{\pm1}$, $Q^{\pm1/2}$, the lapse, shift,
$T$, $\nu$ and the coefficients of $\Theta,\mathbf\Gamma,k$
after (G2). In the expansion of $B(p+r)$ in $r$, the sum of
absolute coefficients at degree $d$ is at most $C_0^{d+1}$
uniformly in $p$, with coefficients continuous in $p$. Indeed
write each denominator or square root using $Q_p$ or
$1+|p_{\rm sp}|^2$ times $1+L_p(r)+B_p(r,r)$ with uniformly
bounded linear and bilinear coefficients. Choose a common positive
radius at which the sum of the absolute nonconstant terms with
that weight is below $1/2$, and sum the binomial series there.
Finite products preserve such a bound after enlarging $C_0$.

Take $C_*$ at least the Sobolev embedding constant and $C_0$
at least the inverse analytic radius. Choose
$\sup_I\|r\|_{H^s}$ small enough to have $Q\ge Q_p/2$
and $C_*C_0\sup_I\|r\|_{H^s}\le1/2$, also for all the partial
sums $S_jr$ by allowing the profile norm. The same choices can
be made for the family $Q_p\ge q_1/2$. Apply (G3) degree by degree,
including an extra differentiated factor for the second term below.
Polynomial powers of $d$ are summable against geometric decay for
each real $l$. This proves
$$
 \|B(p+r)-B(p)\|_{X_l}+
 \|B(p+r)\partial_i r\|_{X_{l-1}}\lesssim_l\|r\|_{X_l}.
 \tag{G4}
$$
Both maps are continuous in $(p,r)$ with the indicated output
norms. Indeed on bounded convergent sequences each series tail
is uniformly small, and each polynomial is continuous by (G3).
The threshold is independent of $l$. Keeping the coefficient
at the constant plane separate avoids a spatial $L^2$ norm of
a nonzero constant. The slice version of (G4) requires only
slice smallness and is available for smooth solutions throughout.

## Limit on the common interval

Suppose smooth perturbation data converge in
$\mathcal H^l=H^{l+1}\times H^l$, the planes converge in the
admissible family, and the exact perturbation slopes converge
in $X_l$ under the preceding uniform smallness. This last
hypothesis is verified for the truncations in
[the tail calculation](A10-01-tail.md). Finite overlap and the
partition of unity give convergence in $C_IH^l$. Write $D=(f_0,f_1)$
for the limiting perturbation data and recover
$$
 f(t)=f_0+\int_0^t r_0(s')\,ds',\qquad
 \partial_x f=r_{\rm sp},\qquad
 (f,\partial_t f)(0)=D . \tag{G5}
$$
The integral gives convergence in $C_I L^2$ and the spatial
identity follows in distributions. On output $k\ge1$ use
$\|P_k f\|_2\lesssim 2^{-k}\|P_k r_{\rm sp}\|_2$ by Plancherel,
also for differences. The ball uses $C_I L^2$. This gives strong
$X_{l+1}$ convergence of heights. By [A9 (2)](A9-01.md) against
the plane, $\|f(t)\|_2\le\|f_0\|_2+C|t|\|r[D]\|_2$.

Use (G4) on (G2). The right sides converge in $X_{l-1}$, so by
integration the time derivative of $r$ exists in $C_I H^{l-1}$
with exactly these entries. In particular
$$
 \begin{gathered}
 f\in C_IH^{l+1}\cap C_I^1H^l\cap C_I^2H^{l-1},\qquad
 \|\partial_{t,x}r\|_{X_{l-1}}+
 \|\Theta\|_{X_{l-1}}+\|\mathbf\Gamma\|_{X_{l-1}}
                  +\|k\|_{X_{l-1}}\lesssim_l\|r\|_{X_l},\\
 \partial_\alpha F^\alpha(p+r)=0,\qquad
 \mathbf g^{\alpha\beta}\Theta_{\alpha\beta}=0,\qquad
 \mathbf g^{\alpha\beta}\mathbf\Gamma^\gamma_{\alpha\beta}=0 .
 \end{gathered} \tag{G6}
$$
All displayed norms have strong convergence. The divergence
passes distributionally by subtracting each constant flux.
The two contractions are again expressions of the second kind
in (G4), so both vanish in $X_{l-1}$. This verifies harmonic
graph coordinates at the limit. The uniform timelike margin
passes by uniform convergence from [A7 (1)](A7-01.md).

As a local sign check, $\phi=h(x^1-t)$ has $Q=1$ and
$\Theta=h''(dx^1-dt)^{\otimes2}$. The two sides in the first
equation of (G2) equal $(1+(h')^2)h''$ even when the connection
is nonzero. Here $u=x^1-t$ is optical, $L'=\partial_t+\partial_1$,
$b=\sqrt{1+(h')^2}$ and $L=bL'=T+N$. A constant $h$ recovers
the flat normalization. No spatial decay is claimed in this test.

## Curvature at the limit

The graph passage also gives strong convergence in the sum
$$
 \sum_{k\ge0}2^{(l-s)k}\|P_k\mathbf R\|_{C_I L^2}
 \lesssim_l\|r\|_{X_l}\|r\|_{X_s}. \tag{G7}
$$
For a product $UV$ the corresponding right side is
$C_l(\|U\|_{X_{l-1}}\|V\|_{X_{s-1}}+
\|V\|_{X_{l-1}}\|U\|_{X_{s-1}})$.
Indeed for inputs $i\ge j+4$ only $k=i+O(1)$ occurs. Put
the lower input in $L^\infty$ at cost $2^{3j/2}$. After
weighting, this leaves $2^{-3(i-j)/4}$ on the two sequences
weighted by $2^{(l-1)i}$ and $2^{(s-1)j}$. The sum over pairs
costs the product of their $\ell^2$ norms by translation and
Cauchy–Schwarz. For $|i-j|\le3$ sum the weighted $L^1\to L^2$
projection costs $2^{(l-s+3/2)k}$ over $0\le k\le\max(i,j)+2$.
Since $l-s+3/2=(l-1)+(s-1)>0$, this costs the same product
of norms. Interchange inputs for the other ordering. The series
represents the ordinary product by convergence in $C_I L^1$ of
the truncated products.

Apply this to (G6), also with raised indices using (G4).
Gauss gives (G7) for the covariant and mixed curvature tensors.
The smooth connection formula with one raised index passes in
distributions by differentiating the convergent Christoffel
coefficients and using the product estimate on $\mathbf\Gamma
\mathbf\Gamma$. The same reasoning for $\mathbf\Gamma\Theta$
gives Codazzi and $\mathbf D_\alpha\Theta^\alpha{}_\beta=0$,
raising the index before differentiation. In particular
$\mathbf{Ric}_{\alpha\beta}=-\Theta_\alpha{}^\gamma\Theta_{\gamma\beta}$
in the same weighted sum. No product of a rough coefficient
with an unspecified distributional derivative is required.
