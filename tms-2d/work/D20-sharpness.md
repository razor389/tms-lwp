# D20f · Sharpness on initial traces of smooth solutions

23 December 2026 · [Upper bound](D20-orders.md) · [Smooth lifespan](D14-energy.md)

## 1. A purely spatial tilt contribution

Use $\lambda=2^j$, $\zeta=\ell_{\rm sp}$ and the exact
coefficients of D20e (3)–(4). Take a real Schwartz
function $f$ with smooth radial, nonnegative, nonzero
Fourier transform supported in $3<|\xi|<4$. Let
$\psi$ be real Schwartz with $\psi(0)=1$ and Fourier
support in the ball of radius $1/4$. Write
$$
       r=\kappa\epsilon,\qquad a=r\lambda^{-1/3},
                        \qquad y=\lambda x .
$$
Here $\kappa>0$ is fixed small. All data used below
have smooth Sobolev heights and velocities with
$\|q[D]\|_{H^{4/3}}\le\epsilon$. Indeed a high slope
$a f(y)$ or $a(\partial_i f)(y)$ costs at most
$C a\lambda^{4/3-1}=Cr$, and the low velocity costs
$C r$. Choose $\kappa$ once for this list and then take
$\epsilon$ small for D14a. The graphs are exact solutions
on $[-1,1]$ with $Q\ge Q_p/2$ there. We evaluate the
defect at time zero.

First set $D_0=0$, $D_1=a f(y)$. At $z=0$ the formula
$B(q)=2v\zeta\cdot\partial_x v$ is exact. Since the
high input is killed by $S_j$, the entire error is
$$
      R_j(x)=a^2\lambda
           \big[S_0(\zeta\cdot\partial_y(f^2))\big] (y).
 \tag{1}
$$
On a fixed small annulus inside the unit disk,
$|\widehat{f^2}|$ is bounded below by continuity at
zero. On the sector $|\zeta\cdot\xi|\ge|\zeta||\xi|/2$
the derivative has size comparable to $|\zeta|$ in
these rescaled variables. Plancherel and the factor
$\lambda^{-1}$ in spatial $L^2$ give
$$
             \|R_j\|_{H^{b-1}}\gtrsim
                \epsilon^2|\zeta|\lambda^{b-5/3},
                      \qquad 0\le b\le1 . \tag{2}
$$
For $\zeta=0$ this lower bound is vacuous.

## 2. A nonzero mean for every plane

To test the other term in D20e (2), choose $c=r$ if
$\ell_0\ge0$ and $c=-r$ otherwise. Set $v_0(x)=c\psi(x)$
and prescribe the two data
$$
       D_0^\pm=\frac a\lambda f(y),\qquad
       D_1^\pm=v_0(x)\pm a f(y) .
$$
Both projected slopes are $(v_0,0)$. In particular
their $B(S_jq)$ terms cancel. Take half the difference
of the two defects, denoted by $R^{\rm odd}$.

For the expansion at a constant background $(s_0,0)$
put
$$
 m_0=1-|\zeta|^2,\qquad d(v)=\ell_0+m_0v,\qquad
 K_v=d(v)I_2-v\zeta\otimes\zeta .
$$
Differentiating (3)–(4)
of D20e at $v=s_0$, $z=0$, gives
$$
\begin{aligned}
 \beta(v,0)&=v\zeta,\qquad D_v\beta(v,0)=\zeta,\quad
                       D_z\beta(v,0)=K_v,\\
 D_vP(v,0)&=-2d(v)I_2-2v\zeta\otimes\zeta .
\end{aligned} \tag{3}
$$
Indeed the derivative of $g^{-1}$ on an increment $w$
is $-\zeta\otimes w-w\otimes\zeta$. Multiplication
by $v\zeta$ and addition of $(\ell_0+v)w$ give the
third identity.

Keeping the terms odd under the sign change, the
two terms linear in $a$ before projection are
$$
    2a\lambda v_0\zeta\cdot(\partial_y f)(y)
           +2a f(y)\zeta\cdot\partial_x v_0 .
$$
Their supports miss the output ball of radius $2\lambda$
since $3\lambda-1/4>2\lambda$. The terms with one
high derivative and one high undifferentiated factor
are $a^2\lambda L(v_0(x),y)$, where
$$
 L(v,y)=2K_v(\partial f,\partial f)(y)
                 + f(y)\,D_vP(v,0):\partial^2 f(y).
 \tag{4}
$$
Here $\partial$ in the profile is spatial in $y$.

## 3. Uniformity as the tilt tends to zero

Freeze $v_0$ at $c$ in (4). The expansion of §2 yields
$$
 \frac{R^{\rm odd}(y/\lambda)}{a^2\lambda}
          =S_0\big(L(c,\cdot)+\mathcal E\big)(y),
 \qquad
 \|\mathcal E\|_{L^1_y}\lesssim a+r/\lambda . \tag{5}
$$
Indeed the Taylor remainder after a first derivative
of either coefficient is bounded by
$C a^2(|f|+|\partial f|)^2$. When multiplied by a high
derivative, division by $a^2\lambda$ costs $Ca$ times
a fixed integrable profile. When multiplied by
$\partial_xv_0$ the cost is $Cr/\lambda$. Terms linear
in the high spatial slope times $\partial_xv_0$ are even.
Finally $|v_0(y/\lambda)-c|\lesssim r|y|/\lambda$
and the first moments of all the profiles in (4) are
finite. This proves (5) with no restriction relating
$\epsilon$ to the tilt or to $\lambda$.

By (3) and spatial integration by parts,
$$
 \int L(c,y)\,dy
   =\int (2K_c-D_vP(c,0))(\partial f,\partial f)\,dy
   =4d(c)\int|\partial f|^2\,dy .
$$
The two anisotropic matrices cancel here. Our choice
of sign and the lower bound on $m_0$ give
$|d(c)|\gtrsim|\ell_0|+r$. The first absolute moment
of $L(c,\cdot)$ is at most $C(|\ell_0|+r)$. Thus
$|\widehat{L(c,\cdot)}|$ is bounded below by
$c_1(|\ell_0|+r)$ on a fixed disk $|\xi|\le c_2<1$.
On this disk the cutoff equals one. Increase the fixed
lower threshold for $\lambda$ so that (5) costs less
than half this bound. Rescaling the Fourier transform
gives
$$
 |\widehat{R^{\rm odd}}(\xi)|
       \gtrsim \frac{a^2}{\lambda}(|\ell_0|+r),
                    \qquad |\xi|\le c_2\lambda . \tag{6}
$$
The constants are uniform across the compact family.
In particular the low velocity supplies the lower bound
at $p=0$.

## 4. The frequency sum in the lower bound

Integrate (6) in the inhomogeneous $H^{b-1}$ norm.
For a fixed integer $C_0$ with $2^{-C_0}\le c_2$, use
the ball and the annuli of outer radii $2^k$ through
$k=j-C_0$. The integral of the squared weight on each
such annulus is bounded below by $c\,2^{2bk}$ for
$0\le b\le1$. For $j\ge 2C_0+1$,
$$
 \sum_{k=0}^{j-C_0}2^{2bk}
       \gtrsim_{C_0} \sum_{k=0}^j2^{2bk}
       =\lambda^{2b}\Lambda_b(j)^2 .
$$
Indeed shifting down by $C_0$ loses at most
$2^{2C_0}$ on the later terms, and the ball controls
the finitely many earlier ones. Therefore
$$
 \|R^{\rm odd}\|_{H^{b-1}}
      \gtrsim \epsilon^2 (|\ell_0|+\epsilon)
                    \lambda^{b-5/3}\Lambda_b(j). \tag{7}
$$
At least one of the two data has defect norm at least
the left hand side. Taking the larger bound in (2)
and (7) proves the lower bound in D20e (2).

For instance at $b=1/2$, uniformly over this family,
$$
 \sup_{\|q[D]\|_{H^{4/3}}\le\epsilon}
       \|R_j(q[D])\|_{H^{-1/2}}
              \simeq \epsilon^2(|p|+\epsilon)\,2^{-7j/6}.
$$
The inhomogeneous order zero trace instead measures
an acceleration in $H^{-1}$ and can retain the square
root of the number of low frequency annuli. The spatial
tilt term alone has no such growth.

These lower bounds concern the acceleration of the
projected graph relative to the equation evaluated at
its projected data. Even if a large defect occurs on
a slice, (1) of D20c is one-sided. It gives no lower
bound for the accumulated change in the terminal state.

In fact, once D20c identifies $G$ with $F$, we also have
$$
 \sup_{t\in J}\|S_j G[t]-\Phi_t(S_jD)\|_{\mathcal H^{1/2}}
                    \lesssim E_0\,2^{-11j/6}. \tag{8}
$$
Insert $F[t]$. The term $(S_j-1)F[t]$ is supported
above $\lambda$. Taking a spatial derivative on the
height there, D19a (3) gives the gain $4/3-(-1/2)=11/6$
from the slope. The other term costs at most
$C\|(1-S_j)D\|_{\mathcal H^{1/2}}$ by D19f (1), with
the same gain. This argument would be circular in D20c.

## 5. A purely high input on the horizontal plane

To see the effect of the low velocity, take $p=0$ and
restrict the data to $S_j q=0$. Then $q$ has no frequencies
below $\lambda$. If $\|q\|_{H^{4/3}}\le\epsilon$, the
$L^\infty,L^2$ bounds for $q$ and the $L^2$ bound for
$\partial_x q$ are respectively
$C\epsilon\lambda^{-1/3}$, $C\epsilon\lambda^{-4/3}$
and $C\epsilon\lambda^{-1/3}$, by Bernstein and summation.
The linear term is killed. The other terms in D20e (5)
start at cubic order and give
$$
       \|\widehat R_j\|_\infty
            \lesssim \|q\|_\infty\|q\|_2\|\partial_x q\|_2
            \lesssim \epsilon^3\lambda^{-2}.
$$
The support now has radius at most $2\lambda$, yielding
$\|R_j\|_{H^{-1/2}}\lesssim\epsilon^3\lambda^{-3/2}$.

This rate is attained. Take $D_0=a f(y)/\lambda$,
$D_1=a f(y)$ with $f$ from §1. At $p=0$,
$$
 B(q)=\operatorname{div}z+
 \frac{2v z\cdot\partial_x v-v^2\operatorname{div}z-
                (z\otimes z):\partial_x z}{1+|z|^2} .
$$
Consequently $R_j(y/\lambda)/(a^3\lambda)$ equals
$S_0(C_f/(1+a^2|\partial f|^2))$ with
$$
 C_f=2 f|\partial f|^2-f^2\Delta f-
                \partial^2 f(\partial f,\partial f).
$$
The error from replacing the denominator by one is
$O(a^2)$ in $L^1_y$. Integration by parts gives
$$
          \int C_f=\int(4 f+\tfrac12\Delta f)|\partial f|^2<0 .
$$
Indeed on Fourier triples $\xi+\eta+\theta=0$ in the
shell $3<|\cdot|<4$, $4-|\xi|^2/2<0$ and
$-\eta\cdot\theta=(|\eta|^2+|\theta|^2-|\xi|^2)/2>0$.
The three Fourier factors are nonnegative and positive
on an open set of triples near an equilateral triple.
Thus on a fixed small annulus the rescaled output has
a uniform positive Fourier magnitude. The lower bound
is $c a^3\lambda^{-1/2}$, as claimed.
