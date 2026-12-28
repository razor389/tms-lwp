# A10-01 · Exact differences at a fixed input scale

21 December 2026 · [Variation](A10-01-variation.md) · [Tail](A10-01-tail.md) · [Result](A10-01.md)

Let $D^a=(f^a_0,f^a_1)$, $a=0,1$, be real smooth Sobolev
perturbation data with $\widehat{r[D^a]}$ supported in
$|\xi|\le2\Lambda$, $\Lambda\ge1$, $r[D]=(f_1,\partial_x f_0)$.
Take $|p^a|\le A_1$, $Q(p^a)\ge q_1$, $s=7/4$,
$e_a=\|r[D^a]\|_{H^s}$ below the common threshold of
[the background estimates](A10-01-background.md).
Let $f^a$ be the corresponding exact A7 perturbations on $I=[-1,1]$,
$r^a=df^a$ and write $\Delta$ for final minus initial label.
For $P=\max_a|p^a|$, $e_-=\min_a e_a$, put
$$
 h_0=\|r[\Delta D]\|_2+|\Delta p|(P+e_-)e_- .
$$
We prove for every integer $M\ge0$
$$
 \boxed{\displaystyle
 \sum_{j=0}^M\Lambda^{-j}\|\partial_{t,x}^j\Delta r\|_{C_I L^2}
                      \lesssim_M h_0 .} \tag{D1}
$$
In particular the right side on a fixed plane uses only the
$L^2$ size of the initial slope difference. The cutoff is on
both inputs. There is no support claim on the solutions.

## Two paths

By exchanging labels, take $e_1=e_-$. First join $D^0$ to $D^1$
on $p^0$ along the straight segment. Then change only $p$ at
the common data $D^1$. When $|\Delta p|<\sqrt{2q_1}$ the plane
segment satisfies
$$
 Q(p^\theta)=(1-\theta)Q(p^0)+\theta Q(p^1)
    -\theta(1-\theta)m^{-1}(\Delta p,\Delta p)\ge q_1/2 .
$$
For larger separations avoid this segment altogether. At common
data (B3) and A7 give the left side of (D1) at most $C_M e_-$,
and $|\Delta p|P\ge q_1$. On either allowed segment convexity
controls the input size with no enlargement of the frequency ball.
Use the common thresholds on the enlarged plane family in (B1).

We prove (D1) on each allowed segment. Denote its constant plane
derivative by $b_p$ and its constant data derivative by $D'$.
Thus either $b_p=0$ or $D'=0$. Put
$H_*=\|r[D']\|_2+|b_p|(P+e_-)e_-$, using the second term only
on the plane segment. For $0<h\le1$, $0\le\theta\le1-h$ set
$$
 q=p^\theta+r^\theta,\quad
 v=f^{\theta+h}-f^\theta,\quad \delta r=dv,\qquad
 z=h b_p+\delta r .
$$
Use (G1)–(G2) for $q$ and $q+z$. The graph flux is
$F(q)=Q^{-1/2}m^{-1}q$. Subtract the two exact equations to obtain
$$
 \begin{aligned}
 \mathcal L^{\phi^\theta}v
  &=-h(b_p)_\beta\partial_\alpha(DF(q)^{\alpha\beta})
                   -\partial_\alpha\mathcal R^\alpha,\\
 \mathcal R&=F(q+z)-F(q)-DF(q)z
      =\int_0^1(1-b)\,D^2F(q+bz)[z,z]\,db .
 \end{aligned} \tag{D2}
$$
The intervening covectors have the plane margin above plus
a convex combination of small perturbation slopes. They stay
uniformly timelike. No affine height enters a global Sobolev norm.

## Initial time derivatives and the plane source

At a single solution, any derivative of $r$ of order $j\ge1$
equals a sum of expressions
$$
 B(p+r)\prod_{\nu=1}^d\partial_x^{\alpha_\nu}r,\qquad
 |\alpha_\nu|\ge1,\qquad \sum_\nu|\alpha_\nu|=j . \tag{D3}
$$
Use (G2) to eliminate time derivatives recursively. For $d=1$
the coefficient is even in the full slope because the matrices
in (G2) are even. Indeed differentiating a coefficient creates
another factor. For any such coefficient, first derivatives have
size at most $C_j|p+r|$ on the allowed set. For the solved
equation the denominators are powers of $1+|W|^2$. For coefficients
with $Q$ in the denominator the same derivative bound for even
smooth functions follows near zero from evenness and away from
zero from the uniform margin.

On the data segment the spatial jets of $\delta r(0)=h r[D']$
cost $C_j h\Lambda^j\|r[D']\|_2$ at order $j$ in $L^2$.
Subtract (D3) at the initial slice. Place a differenced jet in
$L^2$, or use $|\delta r(0)|$ in $L^2$ when the coefficient
is differenced. All remaining factors use (B3) in $L^\infty$.
On the plane segment the initial perturbation jets coincide
spatially. Only the coefficients differ. For $d=1$ this costs
$C_j h |b_p|(P+e_-)$ by (D3). For $d\ge2$ use
$C_j h |b_p|$ and at least two factors of $e_-$.
One positive derivative in $L^2$ saves a power of $\Lambda$
by (B3). Thus on both paths, in the notation of (V1),
$$
 A_M(v,0)\lesssim_M hH_* . \tag{D4}
$$
The same count controls the first source in (D2).
Indeed $DF(q)=Q^{-1/2}\mathbf g^{-1}$ is even. In an ordinary
derivative of order $j+1$ on it, the term linear in derivatives
of $r$ has coefficient of size $O(P+e_-)$ on the plane segment.
Every other term contains at least two positive derivatives.
Put one in $L^2$ and the rest in $L^\infty$ by (B3).
Passing to covariant derivatives of the scalar source introduces
connection factors of order one with $\partial^b\mathbf\Gamma$
costing $C_b\Lambda^{b+1}$ in $L^\infty$. Therefore
$$
 \sum_{j=0}^M\Lambda^{-j}
 \|\mathbf D^j((b_p)_\beta\partial_\alpha DF(q)^{\alpha\beta})\|_{L^1_I L^2}
  \lesssim_M |b_p|(P+e_-)e_- . \tag{D5}
$$
On the data path this expression vanishes.

## Eliminating the nonuniform remainder

By [A9 (2)](A9-01.md), $\|\delta r\|_{C_I L^2}\lesssim h H_*$.
At fixed $\Lambda$, use [A7 (1)](A7-01.md) at order $4(M+4)$
on each graph separately. Its bound is uniform in $\theta,h$
but may grow with $\Lambda$. Fourier interpolation gives
$$
 \|\delta r\|_{C_I H^{M+4}}\lesssim_{M,\Lambda} h^{3/4}.
$$
All mixed derivatives through order $M+1$ of $\delta r$ are
$O_{M,\Lambda}(h^{3/4})$ in $C_I(L^2\cap L^\infty)$.
Indeed subtract (D3) and use spatial Sobolev on each factor.
For a plane coefficient difference with no $\delta r$ factor,
use $h|b_p|$ in $L^\infty$ and put a positive spatial derivative
of $r$ in $L^2$. Thus $z$ and its derivatives through that order
have the same small $L^\infty$ bound. Only **positive** derivatives
of $z$ are needed in $L^2$ when $b_p\ne0$.

In differentiating the integral remainder through order $M+1$,
two factors of $z$ or its derivatives always remain. If one is
differentiated use that one in $L^2$. If both are undifferentiated,
the divergence in (D2) forces at least one derivative onto the
coefficient. That derivative supplies an $L^2$ factor from $q$
or $z$. The remaining smooth coefficients and connection factors
are bounded at fixed $\Lambda$. In particular
$$
 \sum_{j=0}^M\Lambda^{-j}
 \|\mathbf D^j(\partial_\alpha\mathcal R^\alpha)\|_{L^1_I L^2}
                 \lesssim_{M,\Lambda} h^{3/2} . \tag{D6}
$$
Each $v$ meets the smoothness requirements of (V1) by A7,
height integration and (G2). Applying [V1](A10-01-variation.md)
with (D2), (D4)–(D6) gives
$$
 \sup_I A_M(v,t)\le C_M h H_*+C_{M,\Lambda}h^{3/2}.
$$
Sum over $1/h$ equal steps, $h$ reciprocal integral, using
the triangle inequality at each time. Let $h\downarrow0$
**at fixed $\Lambda$**. The second constant disappears with
$h^{1/2}$ and the first is independent of $\Lambda$. Taking
separate suprema for the finitely many orders costs at most
$M+1$. Joining the two comparisons proves (D1). This argument
uses neither uniform parameter differentiability nor any
endpoint solution theory.
