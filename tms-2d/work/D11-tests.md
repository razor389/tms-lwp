# D11d · Sharpness tests on tilted graphs

22 December 2026 · [Commutator](D11-energy.md) · [Source increments](D11-increments.md) · [Earlier tilted test](D06-tests.md)

## 1. Realizing the tests on smooth graphs

Both tests use a purely temporal tilt $p=(p_0,0,0)$,
$0<p_0<1$. In the normalized coordinates
$\ell=(\kappa,0,0)$ with $\kappa=p_0/\sqrt{Q_p}$.
Put $a_*=a_{v=0}=Q_p^{-1/2}$. We construct graphs only
on data-dependent smooth intervals. We include an elementary
construction for the particular frequency supports to keep
the tests independent of the proposed common lifespan.

Suppose the real compatible initial slope
$q^{\rm in}=(V_{\rm in},\partial_x F_{\rm in})$ has Fourier support in
$|\xi|\le R$, $R\ge1$, and
$$
 \|\widehat q^{\rm in}\|_1+\|\widehat q^{\rm in}\|_2
        \le\epsilon
$$
with $\epsilon$ sufficiently small. Denote this sum of
Fourier norms by $\|\cdot\|_{\mathcal A}$ on functions of $x$.
Young's convolution inequalities give an algebra estimate
with a fixed constant. In the solved equation
$\partial_t q=J^i(q)\partial_iq$, the matrices $J^i(0)$
are symmetric. Indeed the flat rows are
$\partial_t q_{\rm t}=\partial_i q_i$ and
$\partial_t q_i=\partial_i q_{\rm t}$. Thus the linear
Fourier flow preserves both norms and the spatial support.

Expand the analytic nonlinearity after the linear part as
a sum of terms of degree $r\ge2$, each multilinear with one
spatial derivative. The total coefficient and multiplication
cost at degree $r$ is at most $C^r$ by convergence in a fixed
ball. Recursively define $v_N$ of degree $N$ in the data.
Take $v_1$ to be the linear solution and use zero data and
the linear evolution integral for $v_N$, $N\ge2$, with the
sum of all products of $v_{n_i}$ of total degree $N$.
Each support lies in $|\xi|\le NR$. Induction gives
$$
 \|v_N(t)\|_{\mathcal A}
 \le \epsilon\,2^{1-N}N^{-2}e^{NR|t|}. \tag{1}
$$
Indeed the derivative costs at most $NR$ and
$\int_0^{|t|}NR e^{NRs}\,ds\le e^{NR|t|}$.
For positive $n_i$ the sum of $\prod_i n_i^{-2}$ over
$n_1+\cdots+n_r=N$ is at most $C_1^{r-1} N^{-2}$.
Split the two-factor sum at $N/2$ and iterate. After division
by the proposed bound, the remaining sum is at most
$\sum_{r\ge2}C^r(2C_1\epsilon)^{r-1}<1$.

For $R|t|\le(\log 2)/2$ the series converges with every
fixed number of spatial derivatives in $\mathcal A$, hence
also in $C_tH^m$ for each fixed $m$. The coefficient series
converges absolutely there for small $\epsilon$. The integral
equation then gives the solved equation, and differentiation
gives smoothness in time. The two lower rows recover
$q=dF$ for $F=F_{\rm in}+\int_0^t q_{\rm t}(s)\,ds$. The solution
is real and timelike by smallness. When the initial
$H^{4/3}$ size is small, continuity allows further shrinking
to meet D11a (1) and D02 (2), with $E$ at most twice the
initial norm. In particular $Q(p+C^Tq)$ stays bounded below
by $Q_p/2$. No uniform lower bound for the interval is used.

## 2. The commutator gain

On the initial face let $F_{\rm in}=0$ and
$V_{\rm in}=\alpha\mu^{-1/3} f(\mu x)$, $\mu=2^j$, $j\ge1$,
for a fixed real Schwartz function with smooth compact
Fourier support and small $\alpha>0$. Then
$\|q^{\rm in}\|_{H^{4/3}}\simeq\alpha$ for nonzero $f$
and the norm in §1 is $O(\alpha)$. All successive
transitions in D11a (3) are diagonal on the face and leave
the spatial columns unchanged, including after Gram
normalization. The coefficient converting $w_{ik}$ to
$\partial_i q_k$ there is
$$
 A=a_q^{-1}=\sqrt{Q_p}-p_0 V_{\rm in}+O(V_{\rm in}^2).
$$
This follows from $Q(p+C^Tq)=Q_p(1-2\kappa V_{\rm in}-V_{\rm in}^2)$.

Let $P$ be the annular multiplier at rescaled frequency one
corresponding to $P_j$. Choose $g$ real Schwartz with Fourier
support in a small ball about zero disjoint from that annulus.
Choose $f,g$ with $P(fg)\ne0$, for instance using nonnegative
smooth Fourier bumps for $g$ near zero and for $f$ near an
interior point of nonvanishing symbol and its reflection.
For $v(x)=\mu^{1-\sigma}g(\mu x)$, $P_jv=0$ and
$\|v\|_{H^\sigma}\simeq1$. Thus
$$
 \|[P_j,A]v\|_2 =
 p_0\alpha\mu^{-\sigma-1/3}\|P(fg)\|_2+
                  O(\alpha^2\mu^{-\sigma-2/3}) . \tag{2}
$$
The error uses the $L^\infty$ Taylor remainder and spatial
$L^2$ boundedness of the projection. Extending $v$ constantly
in time gives $\|v\|_{X_\sigma}\simeq1$. Even one output
therefore rules out an increased gain in D11a (6) for
general inputs and this reconstruction coefficient.
This test does not prescribe $v$ to be the actual column.

## 3. What fails for a single source increment

Consider the original $F_l$ of D11b (3), including the
choice with density. We show that one cannot replace the
second line of D11b (4) uniformly by
$$
 [\Delta_l F]_{l,2}\ \lesssim\
    b_l\big(B^2+\mu_l^{-1}B\,\Phi(E)\big),
 \qquad 0\le\Phi(E)=o(E^6)\quad(E\downarrow0). \tag{3}
$$
In particular $\Phi=0$ fails even for $l=0$. This concerns
a scaled derivative of a particular approximant.
D11c (1) concerns differences of the full source.

Choose a different pair of profiles. Take $f$ real even
Schwartz with $f(0)=1$ and Fourier support in the ball of
radius $1/8$. Put $g(x)=(x^1+(x^1)^2/2)f(x)$.
Use carrier frequency $\nu\gg1$, a small $\alpha>0$, and
$$
\begin{aligned}
 d&=\alpha\nu^{-4/3},\qquad A=\alpha\nu^{-5/6},
       \qquad H=2\kappa\alpha^2\nu^{-2/3},\\
 F_{\rm in}(x)&=A g(x),\qquad V_{\rm in}(x)=v(x)=d f(x)\cos(\nu x^1).
\end{aligned} \tag{4}
$$
Here $\nu$ denotes a scalar frequency only. The Fourier
supports lie in a fixed ball and two translates at
$\pm\nu(1,0)$. The initial $\mathcal A$ norm is $O(A)$,
$\|q^{\rm in}\|_{H^{4/3}}\simeq\alpha$, and $B(0)\lesssim A$
since $\nu^{1/2}d=A$. Use §1 with $R=2\nu$.

On the initial face, $s=s_0=S_0 q$ has
$$
 s=(0,A\partial_x g),\qquad
 \|\partial s\|_\infty+\|\partial s\|_2\lesssim A .
 \tag{5}
$$
The sup bound follows from D11a (4). For the time entry in
$L^2$, the constant part $J^i(0)$ sends the high input out of
the ball, and the rest costs
$C\|q\|_\infty\|\partial_x q\|_2\lesssim A\alpha$.
We may therefore choose the interval by continuity with
$h_0=b_0\lesssim A$ and $E\simeq\alpha$. All estimates below
are at $t=0$. The constants are independent of $\alpha,\nu$.

## 4. A high frequency interaction in the time row

We claim, in the uniform spatial norm,
$$
 \partial_t^2 s=H f^2\,dt+O(A). \tag{6}
$$
To separate the low datum in (4), first use only
$q^h=(v,0,0)$ in the equation for the initial derivatives.
For this computation $D=1-2\kappa v-v^2$,
$H_{q^h}^{00}=-1/D$, $H_{q^h}^{0i}=0$ and
$H_{q^h}^{ij}=\delta^{ij}$. Thus $F_{tt}=0$ and
$\partial_t H_{q^h}^{0i}=(\kappa+v)\partial_i v/D$.
Differentiating the exact graph equation as in D06d (3)
gives
$$
 F_{ttt}=D\Delta_x v+2(\kappa+v)|\partial_x v|^2
  =\Delta_x(v-\kappa v^2-v^3/3)+4(\kappa+v)|\partial_x v|^2 .
$$
Here $\Delta_x$ is the flat spatial Laplacian.
The purely spatial entries of $q_{tt}$ vanish in this
calculation. The linear and cubic terms have zero $S_0$
output. The quadratic terms use
$$
 S_0(v^2)=d^2 f^2/2,\qquad
 S_0(|\partial_x v|^2)=d^2(\nu^2 f^2+|\partial_x f|^2)/2 .
$$
This yields (6) for $q^h$ with error $O(d^2)$.

For the full data (4) compare the expressions D11b (10).
Both divergences after $S_0$ cost $O(A)$ by D11a §2.
In $\mathcal R$ the coefficient difference is $O(A)$ in
$L^\infty$ and both differentiated slopes cost $O(\alpha)$
in $L^2$. Replacing a differentiated slope by the low
difference costs $O(A)$ in $L^2$. The $L^1$ to $L^\infty$
norm of $S_0$ is fixed, so the total change is $O(A)$.
This proves (6) without using an estimate on the full
second spatial derivative of the high input.

## 5. The surviving Lorentz boost

At $l=0$ the previous slope is zero and D11b (2) gives
$D_{\beta,0}=-a_s^2(H_s\partial_\beta s)\otimes s$.
Put $K_\beta=\mathbf D^s_\beta e^{(0)}$ in coordinate
components. By D11b §1 this is smooth in $s$ and linear
in $D_{\beta,0}$. At $s=0$ that linear map is
$$
 M\longmapsto \tfrac12(M-m^{-1}M^T m).
$$
Indeed the derivative of the inverse square root at the
identity subtracts half the $m$-symmetric sum in the Gram
derivative. By (5) the entries of $K_\beta$ are $O(A^2)$.
On differentiating, the derivatives of the coefficients
cost $O(A^3)$ after multiplication by $D_{\beta,0}$ or
$\partial_\beta s\otimes s$. A spatial $\beta$ has
$\partial_t\partial_\beta s=O(A)$ by Bernstein.
For the time row use $m^{-1}dt=-\partial_t$ and write
$\zeta=(0,\partial_x g)$, $\zeta^\sharp=m^{-1}\zeta$.
Then (5)–(6) give
$$
\begin{aligned}
 \partial_t K_0
 &=\tfrac12 a_*^2 A H f^2
        (\partial_t\otimes\zeta+\zeta^\sharp\otimes dt)
                  +O(A^2+A^2 H),\\
 \partial_t K_i&=O(A^2).
\end{aligned} \tag{7}
$$
Here $\partial_t$ inside the tensor is the coordinate vector.
The mixed entries have equal signs because the first coordinate
is timelike. This term survives the Gram normalization.

The frame is $I_3+O(A)$ on the face, with first derivatives
$O(A)$. The solved approximation for $\Theta$ has
$$
 \Theta^{[0]}_{ij}=a_* A\partial_{ij}g+O(A^2),\qquad
 \Theta^{[0]}_{00}=a_* A\Delta_x g+O(A^2),
 \qquad \partial_t\Theta^{[0]}=O(A).
$$
For the last estimate use (5) and spatial Bernstein. In
particular the time derivative of the solved approximation
does not involve (6). Choose column $b=1$ and the divergence
component of the source. In (1) of D11b the leading term
after time differentiation has $c=a=0$, with $m^{00}=-1$.
The time derivative on the first frame slot gives the
spatial Hessian term, and on the second the time entry.
At $l=0$ this is the entire increment. We find
$$
\begin{aligned}
 (\partial_t F_{0})_{{\rm div},1}
    &=-\tfrac12 a_*^3 A^2 H f^2
       \left(\sum_{i=1}^2\partial_i g\,\partial_{i1}g
                     +\partial_1 g\,\Delta_x g\right)\\
    &\quad +O(A^3+A^3 H).
\end{aligned} \tag{8}
$$
Here $F_{0}$ is the source at level zero in D11b (3).
Since $\varrho_s=1+O(A)$ and
$\partial_t\varrho_s=O(A)$, (8) holds for either choice
of source.

At zero the parentheses equal two. They stay bounded away
from zero on a fixed ball where $f^2$ is also bounded below.
Take $\nu=\Lambda\alpha^{-6}$ with $\Lambda$ large and fixed.
Then
$$
 A=\Lambda^{-5/6}\alpha^6,\qquad
 H=2\kappa\Lambda^{-2/3}\alpha^6,\qquad
 H/A=2\kappa\Lambda^{1/6}.
$$
For sufficiently large $\Lambda$ and small $\alpha$,
(8) gives a lower bound $c A^2 H$ in $L^2$ on that ball.
If (3) held, it would imply $H\le C(A+\Phi(E))$ with
constant independent of $\Lambda,\alpha$. Choose $\Lambda$
so $CA<H/2$, then decrease $\alpha$. Since $E\simeq\alpha$,
the remaining term is $o(H)$ at fixed $\Lambda$.
This contradicts (3).

Thus the order $E^6$ in the single-block bound of D11b (4)
cannot be lowered uniformly for these approximants. We have
tested only the additive power at the unit ball. The full
translation estimate, the alternative increments of D11c
and the regularity threshold for well-posedness are separate
questions.
