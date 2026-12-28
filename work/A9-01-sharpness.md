# A9-01 · Size of the stability correction

21 December 2026 · [Positive norm](A9-01-local.md) · [Two planes](A9-01-planes.md) · [Result](A9-01.md)

## The error in (P1) can occur at arbitrarily short times

Fix a bounded $P\ge0$, $p=(0,P,0,0)$ in the plane family.
Write $m=\operatorname{diag}(-1,1,1,1)$. For the positive norm
of (L1) the matrix and the spatial wave symbol on this plane are
$$
 M_p=\operatorname{diag}(1,(1+P^2)^{-1},1,1),\qquad
 \omega_P(\xi)^2=\xi_1^2/(1+P^2)+\xi_2^2+\xi_3^2 .
$$
For $0<\kappa\ll1$ take perturbation data
$D^0=(\kappa x^1\chi,0)$, where $\chi$ is smooth compact and
one near $\overline B_3$. Then $e_0\asymp\kappa$. The A7 graph
agrees with the plane of slope $(0,P+\kappa,0,0)$ on $B_{3-|t|}$
by [C5](A9-01-cones.md). This local model need only be timelike.

Fix real nonzero $g\in C_c^\infty(B_1)$ and write
$g_\lambda(x)=\lambda^{3/2}g(\lambda x)$, $\lambda>4$.
On the base $B_1$ take the vertical variation with data
$(0,g_\lambda)$. In this cone $\mathcal L_x^\phi$ is a constant
multiple of the wave operator on the local plane. The solution
there is
$$
 v_\lambda(t,x)=\lambda^{1/2}V(\lambda t,\lambda x),\qquad
 \widehat V(t,\xi)=\frac{\sin(t\omega_{P+\kappa}(\xi))}
                           {\omega_{P+\kappa}(\xi)}\widehat g(\xi) .
$$
Use the unitary spatial Fourier transform and fill the quotient
at zero by continuity. Agreement with any smooth variation of
these data follows by [C3–C4](A9-01-cones.md) with zero source
and constant $T$. The same energy on exterior cones gives support
in $\overline B_{\lambda^{-1}+|t|}$ for this explicit wave, by
choosing a disjoint base for each exterior point. At
$t_\lambda=1/\lambda$ the support lies inside $B_{1-t_\lambda}$.

The Fourier formula conserves the energy with spatial coefficient
$(1+(P+\kappa)^2)^{-1}$ on the first coordinate. Hence
$$
 \begin{aligned}
 \frac{\|dv_\lambda(t_\lambda)\|_{p,B_{1-t_\lambda}}^2}
      {\|dv_\lambda(0)\|_{p,B_1}^2}-1
 &=\frac{2P\kappa+\kappa^2}{(1+P^2)(1+(P+\kappa)^2)}
                      \frac{\|\partial_1 V(1)\|_2^2}{\|g\|_2^2}\\
 &\gtrsim (P+\kappa)\kappa . \tag{S1}
 \end{aligned}
$$
The last ratio of spatial norms is continuous in $P+\kappa$ by
dominated convergence since $|\xi_1|/\omega_{P+\kappa}$ is bounded.
It is positive because the zero set of the multiplier
$\xi_1\sin(\omega_{P+\kappa})/\omega_{P+\kappa}$ has measure zero.
Compactness gives uniform positivity for bounded $P,\kappa$.

To test the **nonlinear** estimate (P1) take the second perturbation
$D^1=D^0+(0,\alpha g_\lambda)$ at the same reference $p$.
For fixed $\kappa,\lambda$, let $\alpha\downarrow0$ through
admissible data with $e_1\le 2 e_0$. By [D5–D6](A9-01-path.md)
the solution difference divided by $\alpha$ converges in slopes
in $C_t L^2$ to the vertical variation just computed on the cone.
Indeed fix a single admissible positive amplitude and differentiate
its straight segment at zero, dividing by that amplitude.
The initial difference norm is exactly $\alpha\|g\|_2$.
Thus for each $\kappa,\lambda$ sufficiently small positive
$\alpha$ give a ratio of **norms** at least $1+c(P+e)e$
with $e=\max(e_0,e_1)\asymp\kappa$. The squared ratios in (S1)
are bounded so taking the square root preserves this order.
This tests $e^2$ at zero and $Pe$ at nonzero tilt in the same
construction. Neither (L1) nor (P1) admits a further uniform
positive power of time on the entire correction. The time gain
in [the bulk estimate (L6)](A9-01-local.md) is consistent with
this calculation.

If one uses the unweighted Euclidean slope norm instead, set
$\kappa=0$, $P>0$ fixed. The same computation gives the squared
ratio minus one equal to
$$
 \frac{P^2}{1+P^2}\frac{\|\partial_1 V(1)\|_2^2}{\|g\|_2^2}>0
$$
for the variation. With $D^0=0$ let $\alpha$ tend to zero at
fixed $\lambda$. This rules out even a uniform $1+o(1)$ as
$e\to0$ in that norm on such a plane.

## Dependence on the plane in (P7)

For families containing $p^0=(a,0)$ and $p^1=(a+d,0)$ with
$0\le a<a+d\le1/2$, prescribe the same data
$(\varepsilon\psi,\varepsilon\zeta)$ on each for $0<\varepsilon\ll1$.
Take $\psi,\zeta$
smooth compact, $\psi\ne0$ and $\zeta=1$ near its support.
Then $\delta=d$, $P=a+d$, $e_-=e\asymp\varepsilon$ in (P7).
Write $v=\partial_t\phi$ and $W=\partial_x\phi$. The rank-one
inverse gives
$$
 (1+|W|^2)\partial_t v
   = Q\,\partial_i W_i-W_iW_j\partial_i W_j+2v W_i\partial_i v .
$$
At zero the mixed term vanishes, the second spatial term is common
and the difference of the two $Q$ values on the support of
$\Delta_x\psi$ is $-d(2a+d+2\varepsilon)$. Therefore
$$
 H:=\partial_{tt}(f^1-f^0)(0)
 =-\frac{d(2a+d+2\varepsilon)\varepsilon\Delta_x\psi}
             {1+\varepsilon^2|\partial_x\psi|^2},\qquad
 \|H\|_2\asymp\delta(P+e_-)e_- . \tag{S2}
$$
With $(a,d,\varepsilon)$ fixed, smoothness and equality of
perturbation data give limits
$\|H\|_2$ and $\|H\|_2/2$ for $\|r^1-r^0\|_2/|t|$ and
$\|f^1-f^0\|_2/|t|^2$ respectively as $t\to0$ from either side.
Use fixed $a>0$ or $a=0$ and $d\ll\varepsilon$ to test the two
contributions. In this comparison the plane parts are removed.
