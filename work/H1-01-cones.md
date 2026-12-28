# H1-01 · Dependence on a ball and sharpness of continuity

21 December 2026 · [Small-data construction](H1-01.md) · [Currents](F1-01.md) · [Smooth stability](S1-01.md)

## Side of a shrinking Euclidean ball

Let $B_\rho=B(x_*,\rho)$ and $\mathcal C=\{(t,x)\mid 0\le t\le t_1,
\ x\in B_{R-t}\}$, $0<t_1<R$. Work on a smooth timelike graph
$\phi$ with $q=d\phi$ and use its metric throughout the current.
At the side write
$$
 v=R-t-|x-x_*|,\qquad \omega=\frac{x-x_*}{|x-x_*|},\qquad
 \sigma=-T(v)=\frac{1-\beta_{\rm sh}\cdot\omega}{n},\quad
 r=|\nabla v|_g,\quad N=\nabla v/r .
$$
Here $N$ points inward. The shift has Euclidean norm
$|q_0||q_{\rm sp}|/(1+|q_{\rm sp}|^2)<1$ by timelikeness, hence
$\sigma>0$. With $L=T+N$, $\underline L=T-N$ and $K=\mathbf g^{-1}dv$,
$$
 p=\mathbf g^{-1}(dv,dv)=r^2-\sigma^2
   =-\frac{(q_0-q_{\rm sp}\cdot\omega)^2}{Q}\le0,\qquad
 K=\frac{\sigma+r}{2}L-\frac{p}{2(\sigma+r)}\underline L . \tag{C1}
$$
This is a flat-speed boundary in graph coordinates. Its raised
conormal can be timelike. For $\phi=f(t-x^1)$ the directions
$\omega=-e_1,e_1$ of the Euclidean radial vector give respectively
$p=0,-4(f')^2$, including the shift. On the zero graph the plane
$v=x^1-t$ has $K=L=\partial_t+\partial_1$.

For a scalar $z$ and future timelike multiplier $Y$ put
$$
 S=dz\otimes dz-\tfrac12\mathbf g\,\mathbf g^{-1}(dz,dz),\qquad
 J^\alpha=-S^\alpha{}_\beta Y^\beta,\qquad
 E_Y(t)=\int_{B_{R-t}} S(T,Y)\,d\mu_g .
$$
Integrating $\partial_\alpha(\sqrt Q J^\alpha)$ up to time $t$
gives
$$
 \begin{aligned}
 E_Y(t)+\int_0^t\!\int_{\partial B_{R-\tau}}
             S(K,Y)\frac n r\,d\mu_\gamma d\tau
 &=E_Y(0)+\int_{\mathcal C\cap\{\tau\le t\}}\mathbf D_\alpha J^\alpha
           \,dV_{\mathbf g},\\
 \mathbf D_\alpha J^\alpha
 &=-(\square_{\mathbf g}z)Y(z)
     -\tfrac12 S^{\alpha\beta}\,{}^{(Y)}\pi_{\alpha\beta}.
 \end{aligned} \tag{C2}
$$
Indeed $nJ^0=S(T,Y)$, $dV_{\mathbf g}=\sqrt Q\,dt\,dx=n\,dt\,d\mu_g$
and the outward side covector is $-dv$, so
$J^0+\omega_iJ^i=S(K,Y)$. Spatial coarea gives
$(n/r)d\mu_\gamma=\sqrt Q\,dA_{\rm flat}$ with Euclidean area
$dA_{\rm flat}$. The formula needs $v$ only near the side.
By [F1-01 (2)](F1-01.md) both $S(L,Y)$ and $S(\underline L,Y)$
are nonnegative. In particular
$$
 S(K,T)=\frac{\sigma+r}{4}(Lz)^2+\frac{\sigma}{2}
    |\not\nabla z|^2-\frac{p}{4(\sigma+r)}(\underline Lz)^2 .
$$
The null case omits the last square and gives $n\,d\tau\,d\mu_\gamma$
against $S(L,Y)$. Thus no adverse side term occurs, even where the
type changes.

For two smooth timelike **minimal** graphs $\phi,\psi$ on the
closed cone set $z=\psi-\phi$ and $Y=T$. We require smoothness
up to the boundary, one-sided at the base and terminal slice.
By graph harmonicity
$$
 \square_{\mathbf g} z=
 (\mathbf g_\phi^{-1}-\mathbf g_\psi^{-1})^{\alpha\beta}
                       \partial_{\alpha\beta}\psi .
$$
The inverse difference equals
$\mathbf g_\phi^{-1}(\mathbf g_\psi-\mathbf g_\phi)\mathbf g_\psi^{-1}$,
so the right side costs $C|dz|$ on each compact subcone.
No smallness or timelikeness along an interpolating path is required.
The graph formulas for $T,n,\mathbf\Gamma$ give
$|\mathbf D T|\lesssim_{|q|,Q^{-1}}|\partial q|$.
Consequently the bulk in (C2) costs $C\int_0^t E_T(\tau)\,d\tau$,
since $S(T,T)=((Tz)^2+|\nabla z|_g^2)/2$. Equal initial data
give equal graphs by Gronwall and integration of $\partial_t z$.
Exhaustion by smaller cones gives the open version. The tip, if
included in the domain, follows by continuity. This smooth comparison
allows graphs with unrestricted exterior behavior.

## Uniform low-norm comparison on balls

For $t_1\le1$, $t_1<R$, and $\mathcal S$ on the open set
$\mathcal B_\delta$ of [H1-01](H1-01.md), we have
$$
 \boxed{\begin{aligned}
 \sup_{0\le t\le t_1}
 \|q(t)-\widetilde q(t)\|_{L^2(B_{R-t})}
 &\le C\|q[D]-q[\widetilde D]\|_{L^2(B_R)},\\
 \sup_{0\le t\le t_1}
 \|\mathcal S_tD-\mathcal S_t\widetilde D\|_{\mathcal H^0(B_{R-t})}
 &\le C\|D-\widetilde D\|_{\mathcal H^0(B_R)} .
 \end{aligned}} \tag{C3}
$$
The local norm is the ordinary $H^1\times L^2$ norm on the ball.
The constant is independent of the data, center and both radii.
The compact-cone constants from (C2) are used only for exact agreement.

First take smooth Sobolev data and set $W=\widetilde D-D=(f,g_1)$.
We will use a global extension of $(f-c,g_1)$ from $B_R$, where
$c$ is the spatial mean of $f$ there. To see the required bound,
$$
 \|f-c\|_{2,B_R}\lesssim R\|\partial_x f\|_{2,B_R}.
$$
Indeed average $|f(x)-f(y)|^2$ over $y$, bound by the integral
of $4R^2|\partial_x f((1-s)x+sy)|^2$ in $0\le s\le1$ by
Cauchy–Schwarz, and integrate in $x$. At $s\le1/2$ change variables
in $x$ and at $s\ge1/2$ in $y$, with bounded inverse Jacobians.
Extend $f-c$ to the annulus $R<|x-x_*|<3R/2$ by reflecting the
radial variable across $R$ and multiplying by a smooth cutoff equal
to one near $R$ and zero near $3R/2$, with gradient $O(1/R)$.
Extend by zero farther out, and extend $g_1$ by zero off $B_R$.
The reflected annulus has radii comparable to $R$ and the height
traces match at $R$. The resulting pair $E\in\mathcal H^0$ satisfies
$$
 \|q[E]\|_2\lesssim\|\partial_x f\|_{2,B_R}+\|g_1\|_{2,B_R}
 \lesssim\|q[W]\|_{2,B_R} . \tag{C4}
$$
A raw height cutoff would introduce $R^{-1}\|f\|_{2,B_R}$,
which cannot be controlled by the slope for a nonzero constant on the ball.

Fix $0<\epsilon<R-t_1$. Approximate $E$ in $\mathcal H^0$ by compact
smooth pairs $E_j$ equal to $(f-c,g_1)$ on $B_{R-\epsilon}$.
Indeed mollify $E$, then replace the result by the original pair
there using a smooth cutoff supported strictly inside $B_R$. For
fixed $\epsilon$ the cutoff is bounded on $\mathcal H^0$ and its
support lies where $E$ already equals that pair.

For fixed $\epsilon,j$ choose an integer $m$ large enough that the pairs
$$
 D_i=D+(i/m)W\quad(0\le i\le m),\qquad
 D_i+E_j/m\quad(0\le i<m)
$$
all lie in $\mathcal B_\delta$, with $D_m=\widetilde D$.
Indeed the whole segment has margin at least
$\delta-\max(\|q[D]\|_{H^s},\|q[\widetilde D]\|_{H^s})>0$.
Only the number $m$ can depend on the high norm of $E_j$.
On $B_{R-\epsilon}$ the pair $D_i+E_j/m$ equals
$D_{i+1}-(c/m,0)$. A constant vertical translation preserves the
graph equation. By smooth comparison (C2) the solutions from
$D_i+E_j/m$ and $D_{i+1}$ therefore have identical **slopes** on
$B_{R-\epsilon-t}$. The translated graph is used only in this
local comparison and needs no global height integrability.

Apply the first line of [H1-01 (7)](H1-01.md) to the two global
data $D_i$ and $D_i+E_j/m$. The corresponding bound for adjacent
segment slopes on $B_{R-\epsilon-t}$ is $C\|q[E_j]\|_2/m$.
Summing over $i$ cancels $m$. Let $j\to\infty$, use (C4), then
let $\epsilon\downarrow0$ by monotone convergence at each time.
This proves the first line of (C3). For the second, integrate the
difference of the vertical velocities in time on $B_{R-t}$, which
is contained in $B_{R-\tau}$ at every earlier $\tau$. Pass to
general data in $\mathcal B_\delta$ by global continuity.

In particular data agreeing on $B_R$ give equal solutions on
every smaller truncated cone. Alternatively mollify both data sets
with the same compactly supported smooth kernel of radius $\epsilon$
and unit mass. They then agree on $B_{R-\epsilon}$, which suffices
by smooth comparison and strong convergence. The Fourier cutoffs
$S_j$ alone need not preserve agreement on a ball.

## Local competitors

Suppose $D$ satisfies the smaller threshold of H1-01 and
$D_*(t)=\mathcal S_tD$. Let $\psi$ be any timelike solution of (1)
of H1-01 on the open shrinking cone with the same initial data on
$B_R$, in $C_t H^{s+1}_{x,\mathrm{loc}}\cap C_t^1 H^s_{x,\mathrm{loc}}$.
This means the indicated regularity after spatial localization on
every compact subcylinder in its domain, including the data at the
base. Then $\psi$ agrees with the reference there through time one
or the end of the cone, whichever comes first.

Indeed fix $R'<R$ and a terminal time $t_1<R'$ in the common
interval, $t_1\le1$. At a time $t_0<t_1$ of agreement on
$B_A$, $A=R'-t_0$, choose $\chi=1$ near $\overline B_A$ smooth
with compact support in $B_{R-t_0}$. Its support stays inside
the competitor domain for a short time. With
$D_c(t)=(\psi(t),\partial_t\psi(t))$ form the global data curve
$$
 D_e(r)=D_*(t_0)+\chi\big(D_c(t_0+r)-D_c(t_0)\big).
$$
Extend the correction by zero. It is continuous in $\mathcal H^s$,
zero at $r=0$, and $D_e(r)=D_c(t_0+r)$ on $B_A$.
Thus for all $0\le r\le h_0$, with $h_0>0$ small enough and
$t_0+h_0\le t_1$, the extended data lie in $\mathcal B_\delta$ by
the strict margin of $D_*$.

For $0<\tau\le h_0$ consider
$G(r)=\mathcal S_{\tau-r}D_e(r)|_{B_{A-\tau}}$ on $[0,\tau]$.
At fixed $r<\tau$ use restart (8) of H1-01 and (C3) with initial
radius $A$ and elapsed time $\tau-r-h$. The output ball contains
$B_{A-\tau}$, and its radius is at least $R'-t_1>0$. Therefore
$$
 \|G(r+h)-G(r)\|_{\mathcal H^0(B_{A-\tau})}
 \le C
 \|D_e(r+h)-\mathcal S_h D_e(r)\|_{\mathcal H^0(B_A)}
 =o_r(h).
$$
Only the tangent on $B_A$ is needed. There it is exactly (9) of
H1-01, since the state agrees with the local solution and the
right sides are local in space. The extended curve need not solve
the equation outside this ball. The same continuity argument as
in (10) gives $G(\tau)=G(0)$. By restart of the reference at $t_0$
this is agreement on $B_{A-\tau}$. The set of times of agreement
through that time on the inner shrinking cone is closed by continuity
on compact subballs and extends to the right by the preceding step.
It contains zero, hence reaches $t_1$. Exhaust the cone by $R',t_1$.

One can also compare arbitrary **local smooth approximations**.
If smooth timelike minimal graphs on the cone, smooth up to the
base and terminal slice on compact subcones, have initial data $d_j$
converging to $D$ locally on the base in $\mathcal H^s$, choose
global smooth $D_j\to D$ and $\chi=1$ near $\overline B_{R'}$
supported inside $B_R$. Then $D_j+\chi(d_j-D_j)$ converges globally
to $D$. The corresponding global smooth graphs agree with the
given local ones on the inner cone by (C2). Hence these local
approximations converge strongly on compact subcylinders of the
cone, independent of exterior behavior.

## Continuity cannot be uniform on a small ball

Fix any real $r\ge7/4$. On a region without cutoffs set
$$
 \Phi_p=p x^1+F(x^1-c(p)t),\qquad
 c(p)=(1+p^2)^{-1/2},\qquad F(z)=\epsilon\lambda^{-r-1}\sin(\lambda z).
$$
Here $p>0$ is a constant tilt. For $\xi=dx^1-c(p)dt$ the
Hessian is $F''\xi\otimes\xi$, and
$$
 Q=(\sqrt{1+p^2}+p F'/\sqrt{1+p^2})^2,\qquad
 Q\,\mathbf g^{-1}(\xi,\xi)=(1+p^2)(1-c(p)^2)-p^2=0 .
$$
These are exact timelike graphs for small $\epsilon$ and
$\lambda\ge1$. Cut off both initial components by a fixed real
$\chi\in C_c^\infty$ equal to one near $\overline B_4$.
Their global $\mathcal H^r$ norms are at most $C_{r,\chi}(p+\epsilon)$
by Fourier translation. Given any ball about zero inside the
small-data regime, choose $p,\epsilon>0$ fixed sufficiently small.
For a second family take
$$
 p_\lambda=p+\frac{\pi}{|c'(p)|\lambda}.
$$
For sufficiently large $\lambda$ both data sets lie in that ball.
At $t=0$ the oscillatory heights coincide and the oscillatory
velocities differ only by the speed factor. Thus their
$\mathcal H^r$ distance is $O_{p,r,\chi}(\lambda^{-1})$.
By the smooth comparison on cones the exact global solutions
are $\Phi_p,\Phi_{p_\lambda}$ on $B_3$ at time one.

The phase separation $\lambda(c(p_\lambda)-c(p))$ tends to $-\pi$.
Pair the difference of their $\partial_1$ derivatives there with
$\zeta(x)\cos(\lambda(x^1-c(p)))$ for a nonzero nonnegative
$\zeta\in C_c^\infty(B_3)$. The result is
$-\epsilon\lambda^{-r}\int\zeta\,dx+o(\lambda^{-r})$ by the
cosine product identity and integration by parts in the oscillatory
terms, including the constant tilt difference. The test norm in
$H^{-r}$ is $O_{r,\zeta}(\lambda^{-r})$ by Fourier translation
and rapid decay away from the translated centers. Hence the distance
at time one in $\mathcal H^r$ is bounded below by a fixed positive
multiple of $\epsilon$. This disproves uniform continuity on every
sufficiently small ball about zero, including at the endpoint.
Neither input family converges strongly in $\mathcal H^r$ as the
frequency tends to infinity. The [continuity proof](H1-01.md)
uses uniform tails only along a convergent sequence.
