# D06d · Tilted planes and a sharp pointwise bound

22 December 2026 · [Derivative inputs](D06-graph.md) · [Coarse flow](D06-flow.md) · [Correction](D06-correction.md)

## 1. Affine and parallel tests

On a tilted plane $F=0$, the normalized chart gives
$\mathcal U=x\cdot\eta-(t-t_*)|\eta|$, $S=0$, $B^*=I_2$
and $\mathcal C=\ell_0|\eta|+\ell_{\rm sp}\cdot\eta$.
The vertical pairing can be nonzero. In physical graph coordinates
the velocity is $-\beta_p+n_p D_p^{-1}\eta/|\eta|$, consistent
with D06b (2) after undoing the normalization.

For a parallel wave in normalized coordinates let
$r=x\cdot\omega-t$, $\kappa=dr$, $W=m^{-1}\kappa=(1,\omega)$
and $c_0=\ell(W)$. Write $F=f(r)$, $a=g(r)$, $h=f-g$.
Spatial smoothing preserves this form. Put $D_g=1+c_0 g'$
and define $D_f$ similarly. For small slopes these are positive,
and direct substitution gives
$$
 \mathbf g_{da} W=D_g\kappa,\qquad
 \mathbf g_q W=D_f\kappa .
$$
In particular $H_q(\kappa,\kappa)=0$, so the graph is minimal.
At the label $\eta=\omega$ the solution is $u=r+t_*$ and
$$
 V=W/D_g,\quad n_a b_a=D_g,\quad w=\omega,\quad
 B^*=I_2,\quad c=c_0/D_g,\quad
 S=-c g''\,\kappa\otimes\kappa .
$$
The identity for $B^*$ follows from $G=0$ at this label and
D06b (5). The Gauss tensor vanishes, while $S$ need not vanish.
Both time derivatives enter the identity
$$
 \partial^2 c=\left(-\frac{c_0^2g'''}{D_g^2}
              +\frac{2c_0^3(g'')^2}{D_g^3}\right)
                                      \kappa\otimes\kappa .
$$
The corrected phase is a function of $r$ up to a constant.
Both defects in D06c (5) vanish. For the linear coordinate map
$C$ in the conventions the two physical covectors are
$$
 d_{\rm phys}u=C^T\kappa,\qquad
 d_{\rm phys}\widetilde u=(1+h'c+hc')C^T\kappa .
$$
Here primes denote differentiation in $r$.

**Testing the sign.** In the parallel example either sign of
$hc$ gives zero defects. Instead take $p=(0,p_1,0)$, $p_1\ne0$,
and in the normalized chart use
$$
 F=h=\frac{\rho}{\mu}\sin(\mu(-t-x^1)),\qquad
 \mu>2M,\qquad u=x^1-t+t_*,\qquad c=\ell_1 .
$$
Here $\rho$ is a small real amplitude. This graph is minimal by
the same calculation, $a=0$ and $Vh=-2\rho$ at the origin.
There the plus sign gives $-4a_q^2\rho^2$ for the eikonal defect.
Since $H_q(du,dh)=-2\rho/(1-\ell_1\rho)$, changing the sign
subtracts $4c H_q(du,dh)$, yielding a defect of
$8\ell_1\rho+O(\rho^2)$. This distinguishes the signs at first
order. These plane waves test identities. They do not have
the transverse spatial integrability required by D06a (1).

## 2. How much must be added to the instantaneous control?

The optical argument above uses the original $B+\varepsilon$.
There is a separate sharp estimate at the step that bounds
$\partial_t^3 a$. We prove, under D06a (1),
$$
 \|\partial_t^3 a(t)\|_\infty
 \lesssim\min\big(M^{3/2}B(t)+\varepsilon^6,\,
                       \varepsilon M^{5/3}\big). \tag{1}
$$
For a fixed base plane with purely temporal nonzero slope, even
at $M=1$, there is no estimate of this form with the first branch
replaced by $C(M^{3/2}B(t)+o(\varepsilon^6))$ as
$\varepsilon\downarrow0$, uniformly in the smooth graphs and
allowed intervals. Here the little-oh term is a nonnegative
function of $\varepsilon$ only. This concerns the pointwise
derivative estimate, with no conclusion on the regularity
threshold for well-posedness.

For the divergence in D06a (4) the proof of D06a (3) gives
$C\min(M^{3/2}B,\varepsilon M^{5/3})$ using $B$ directly.
For the quadratic terms $R$ split $\partial_x q$ at any dyadic
$N\ge1$. The lower part has sup norm at most $CN^{1/2}B$ and
the upper part has $L^2$ norm at most $C\varepsilon N^{-1/3}$.
Use $|R|\lesssim|\partial_x q|^2$, the sum of twice the two
squares and the absolute value of the projection kernel. Then
$$
 \|S_{\le M}R\|_\infty
 \lesssim N B^2+ M^2\varepsilon^2 N^{-2/3}.
$$
For $0<B\le M\varepsilon$ take $N$ within a factor two of
$(M\varepsilon/B)^{6/5}$. The cost is
$$
 (M\varepsilon)^{6/5}B^{4/5}
 =(M^{3/2}B)^{4/5}(\varepsilon^6)^{1/5}
 \lesssim M^{3/2}B+\varepsilon^6 .
$$
For $B>M\varepsilon$ use $CM^2\|\partial_xq\|_2^2\lesssim
M^2\varepsilon^2\le M^{3/2}B$. When $B=0$ the slope on that
slice is zero. The other branch follows from D06a (5) and the
divergence estimate. This proves (1).

**Independent frequency check.** One may also place the split at
$R\simeq M^3\varepsilon^{-6}$ for $\varepsilon>0$. Sort the two
differentiated inputs by their smaller dyadic frequency $\mu$.
For $\mu\le R$, use that block in $L^\infty$ and the entire
tail above it in $L^2$, assigning ties once. The coefficient
remains bounded inside the projection. The total cost is
$$
 CM\sum_{\mu\le R}\mu^{1/2} B\,\varepsilon\mu^{-1/3}
 \lesssim M B\varepsilon R^{1/6}\lesssim M^{3/2}B .
$$
When both inputs are above $R$, the cost is
$CM^2\varepsilon^2 R^{-2/3}\lesssim\varepsilon^6$. This identifies
the frequency range of the example below.

## 3. A family of smooth data

Fix $p=(p_0,0,0)$ with $0<p_0<1$, hence
$\ell=(\kappa_0,0,0)$, $\kappa_0=p_0/\sqrt{1-p_0^2}>0$.
Use real Schwartz $f$ on $\mathbb R^2$ with
$\operatorname{supp}\widehat f\subset\{|\xi|\le1/8\}$ and $f(0)=1$.
For $\alpha>0$ small and $\mu\gg M$ take normalized data
$$
 F(0,x)=0,\qquad F_t(0,x)=v(x)
   =\alpha M\mu^{-4/3} f(Mx)\cos(\mu x^1).
$$
Now $v$ denotes the initial velocity. Its two Fourier supports
have radius at most $M/8$ and centers $\pm\mu(1,0)$.
Scaling the spatial $L^2$ norm in dimension two gives
$$
 \|q(0)\|_{H^{4/3}}\simeq\alpha,\qquad
 B(0)\lesssim \alpha M\mu^{-5/6}. \tag{2}
$$
Only a bounded number of neighboring spatial blocks enter.
These data are smooth with small sup norm. Take the local smooth
solution on its data-dependent interval, using just the local
construction and limit in [D02 §9](D02-01.md), equations (16)–(17)
and the convergence argument there. The symmetrizer in that
construction is positive for these slopes. No common lifespan
estimate is involved. By continuity one can shrink about zero
to satisfy both budgets in D06a (1), the timelike margin and
$\varepsilon=C_f\alpha$ with $C_f$ fixed independently of $M,\mu$.
The graphs converge to the plane in the slope norm on these
possibly shrinking intervals.

On the initial slice let $D=1-2\kappa_0 v-v^2>0$. The physical
timelike margin satisfies $Q(p+C^Tq)=Q_pD$. Direct inversion gives
$H_q^{00}=-1/D$, $H_q^{0i}=0$, $H_q^{ij}=\delta^{ij}$
and $F_{tt}=0$. Differentiating the inverse matrix gives
$\partial_t H_q^{0i}=(\kappa_0+v)\partial_i v/D$.
The time derivative of the exact equation on that slice gives
$$
\begin{aligned}
 F_{ttt}
  &=D\Delta v+2(\kappa_0+v)|\partial_x v|^2\\
  &=\Delta(v-\kappa_0 v^2-v^3/3)
                      +4(\kappa_0+v)|\partial_x v|^2 .
\end{aligned} \tag{3}
$$
Here $\Delta$ is the Euclidean spatial Laplacian. The linear and
cubic terms have no output below $2M$ because the sum of an odd
number of the carrier frequencies cannot be zero. In the quadratic
terms the output around zero lies in $|\xi|\le M/4$, where the
cutoff equals one. Writing $d=\alpha M\mu^{-4/3}$ and
$f_M(x)=f(Mx)$ gives exactly
$$
 S_{\le M}(v^2)=\tfrac12 d^2 f_M^2,\qquad
 S_{\le M}(|\partial_x v|^2)=
        \tfrac12 d^2(\mu^2 f_M^2+|\partial_x f_M|^2).
$$
Thus
$$
 \partial_t^3 a(0,0)
   =2\kappa_0\alpha^2 M^2\mu^{-2/3}
              +O_{p,f}(\alpha^2 M^4\mu^{-8/3}). \tag{4}
$$
The nonzero term arises from the interaction of opposite spatial
frequencies of the initial velocity.

Take $\mu=\Lambda_0 M^3\alpha^{-6}$ with a large fixed $\Lambda_0$.
Equations (2) and (4) give, for small $\alpha$,
$$
 M^{3/2}B(0)\lesssim\alpha^6 \Lambda_0^{-5/6},\qquad
 |\partial_t^3 a(0,0)|\gtrsim_{p,f}\alpha^6 \Lambda_0^{-2/3}.
$$
For any proposed uniform constant choose $\Lambda_0$ first so the
$B$ contribution is less than half the lower bound. Then keep
$M=1$ and $\lambda=2$ and decrease $\alpha$. A remainder
$o(\varepsilon^6)$ cannot supply the other half. This proves the
claim in §2 with genuine spatially integrable data. The example
does not rule out improvements involving a time integral or
additional cancellation in the wave equation for the phase.
