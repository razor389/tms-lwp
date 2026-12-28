# L37-01 · Centered traces and concentration on the physical cone

26 December 2026 · [Question](L37.md) · Independent calculation for review

The centered cutoff costs at most a constant times the ambient
infimum. There is also a compatible extension from the **entire**
unit ball with the same bound. With L31, L33 and L35 as inputs,
the resulting test gives (L37.1) at a single spatial point.
The ball can even have radius equal to the time left. The proof
of this last assertion uses continuity of the data under dilation.

## 1. Traces

Use physical graph coordinates $X=(\tau,z)$, $P=d_X\phi$,
$m=\operatorname{diag}(-1,1,1,1)$, $Q(P)=1+m^{-1}(P,P)$ and
$\mathbf g=m+P\otimes P$. The equation is
$\partial_\alpha(Q^{-1/2}m^{\alpha\beta}P_\beta)=0$.
Use positive component norms in Lebesgue measure. Take
L35 Lemma 1 data, or their traces at any time of existence.
Write $G=(\phi_1,\partial_z\phi_0)$ on that slice and
$$
 a=s-1,\quad 5/3\le r=\min(a,7/4),\quad \gamma=r-1,\quad
 \rho=r-3/2,\quad \Delta=r-5/3,\quad
 \epsilon=\begin{cases}\sqrt\Delta&\Delta>0,\\1&\Delta=0.\end{cases}
$$
Use the unitary Fourier transform and $P_j$ of L35 eq:fl-norms,
including $j=0$. For $d_j^r(V)=2^{rj}\|P_j V\|_2$ put
$$
 Z(V)=\|(\sqrt{1+j}\,d_j^{5/3}(V))_{j\ge0}\|_{\ell^6},
 \qquad A_r(V)=\|V\|_{H^r}+1_{\{\Delta=0\}}Z(V).
$$
For $B=B_{b_*}(0)$, $b_*=1,8$, and $W(y)=G(x+Ry)$ set
$$
 \begin{aligned}
 \mathcal B_r(W;B)
 &=\inf\{A_r(V):p'\in\mathbb R^4,\ V\in H^r(\mathbb R^3),
                                  \ V=W-p'\text{ on }B\},\\
 \mathcal A_R(G;x)&=\mathcal B_r(W;B_8),\qquad
 \mathcal C_R(G;x)=\mathcal B_r(W;B_1).
 \end{aligned}                                                     \tag{1}
$$
We allow real $R>0$ here. The weight is in $y$ with no shift.
No compatibility or margin is imposed on either competitor
$p',V$. All constants in §§1–3 are uniform in $x,R,r$, in
particular as $\Delta\downarrow0$.

### The differentiated cutoff

Let $p=W(0)$ and
$H(y)=R^{-1}(\phi_0(x+Ry)-\phi_0(x))-p_{\rm sp}\cdot y$.
Use $\eta\in C_c^\infty(B_8)$ equal to one on $B_4$ as in
L36-03 (1). For any competitor $V$ on $B_8$ the centered
cutoff has the representation and estimate
$$
 \begin{aligned}
 E&=(\eta(W_{\rm t}-p_{\rm t}),\partial_y(\eta H))
   =\eta(V-V(0))+(0,H\partial_y\eta),\\
 A_r(E)+\|\eta H\|_{H^{r+1}}+
      \|W-p\|_{L^\infty(B_8)}&\lesssim\mathcal A_R(G;x).
 \end{aligned}                                                     \tag{2}
$$
Here is the estimate before taking the infimum. For a smooth
bounded multiplier $\zeta$ with bounded derivatives through
order two, spatial Hölder at output $l\le j$ and two derivatives
of the product at $l>j$ give
$$
 d_l^r(\zeta P_j V)\lesssim
 \|\zeta\|_{W^{2,\infty}}
 2^{-(2-r)(l-j)_+-r(j-l)_+}d_j^r(V).
$$
Indeed the product costs $C2^{2j}\|P_j V\|_2$ after two
derivatives, also for input zero. There is no division by
frequency on output zero. Young in $\ell^2$ and at equality
in $\ell^6$ applies since the weight ratio is at most
$\sqrt{1+|l-j|}$. Finite overlap and sum one identify the
square norm with $H^r$ up to uniform constants.

For the sample, $d\xi=\lambda^2d\lambda\,d\omega$ gives
Fourier volume $O(2^{3j}\theta^2)$ on an angular cap of
radius $0<\theta\le1$, including the ball. Thus inversion
and Cauchy–Schwarz give $C2^{3j/2}\theta$ times the $L^2$
norm on one sector. Sum over a partition into $O(\theta^{-2})$
sectors by Cauchy–Schwarz and Plancherel. This gives
$$
 \|V\|_\infty\lesssim\sum_{j\ge0}2^{-\rho j}d_j^r(V)
                    \lesssim\|V\|_{H^r}
$$
and continuous representatives. This is a spatial trace
estimate without a wave representation or characteristic flux.
On $B_8$, $\partial_yH=V_{\rm sp}-V_{\rm sp}(0)$, $H(0)=0$.
Integrating on line segments and differentiating once more
gives
$$
 \|H\|_\infty+\|\partial_y H\|_\infty+
 \|\partial_y^2 H\|_{L^2(B_8)}\lesssim\|V\|_{H^r}.
$$
Thus $H\partial_y\eta$ after zero extension costs this much
in $H^2$, which controls $A_r$ by $2-r\ge1/4$.
The height ball costs $\|P_0(\eta H)\|_2\lesssim\|H\|_\infty$,
and its annuli use the gradient. This proves (2) without
integrating an ambient row outside $B_8$.

## 2. Intrinsic differences

For $\Omega=B$ or $\mathbb R^3$ define
$$
 \begin{aligned}
 \delta_j(U;\Omega)^2&=2^{3j}
  \iint_{\substack{y,y'\in\Omega\\ |y-y'|\le2^{-j}}}
                 |U(y)-U(y')|^2\,dy\,dy',\\
 (p_*,w_j)&=\begin{cases}
 (2,1)&\Delta>0,\\
 (6,\sqrt{1+j})&\Delta=0,
 \end{cases}\\
 \mathcal N_r(W;\Omega)&=\|\partial_y W\|_{L^2(\Omega)}
     +\|(w_j 2^{\gamma j}\delta_j(\partial_y W;\Omega))_{j\ge0}
                                                     \|_{\ell^{p_*}} .
 \end{aligned}
$$
For either ball the claim is
$$
 \mathcal B_r(W;B)\simeq \mathcal N_r(W;B).                       \tag{3}
$$
In particular at strict order, for $B'=B_{b_*R}(x)$ this equals
up to constants
$$
 R^{-1/2}\|\partial_zG\|_{L^2(B')}+
 R^\rho\left(\iint_{B'\times B'}
 \frac{|\partial_zG(z)-\partial_zG(z')|^2}
      {|z-z'|^{3+2\gamma}}\,dz\,dz'\right)^{1/2}.                  \tag{4}
$$
Indeed for $0<h\le1$ the sum of $2^{(3+2\gamma)j}$ over
$j\ge0$ with $2^{-j}\ge h$ is comparable to $h^{-3-2\gamma}$.
Pairs farther apart cost the first norm on the fixed ball $B$.
Change variables using $\partial_y W=R(\partial_zG)(x+Ry)$.
At equality use (3) itself. The physical separation in
$\delta_j$ is then $R2^{-j}$, with weight $\sqrt{1+j}$.

**Global computation.** On $\mathbb R^3$,
$$
 A_r(V)\simeq\|(w_j d_j^r(V))_j\|_{\ell^{p_*}}
         \simeq \|V\|_2+\mathcal N_r(V;\mathbb R^3).              \tag{5}
$$
At equality use Hölder with $(1/w_j)_j\in\ell^3$ to recover
the square sum. For the second comparison a translation by at
most $2^{-j}$ on input $k$ costs at most
$C\min(1,2^{k-j})$ in the difference, by Plancherel.
After the derivative and weights the kernel is bounded by
$$
 C\sqrt{1+|j-k|}\,
 2^{-(1-\gamma)(j-k)_+-\gamma(k-j)_+}.
$$
Sum by Young. Conversely $\delta_j(U;\mathbb R^3)^2$ has
Fourier multiplier
$\int_{|h|\le1}|e^{\mathrm i 2^{-j}\xi\cdot h}-1|^2dh$
against $|\widehat U|^2$. It has positive minimum on
$1/2\le2^{-j}|\xi|\le2$ by continuity and positivity there.
Apply this to $U=\partial_y V$ on every output annulus.
The ball uses $\|V\|_2$. This proves (5) and hence
$\mathcal N_r(W;B)\lesssim\mathcal B_r(W;B)$ by restriction.

## 3. Reflection including the spatial primitive

We prove the other direction of (3) and the stronger statement
that for compatible $W$ one can take $p'=W(0)$ in (1) and
find compactly supported compatible data
$$
 \begin{aligned}
 \widetilde f&=(\widetilde v,\partial_y\widetilde H)
                     =W-W(0)\quad\text{on all of }B,\\
 A_r(\widetilde f)+\|\widetilde H\|_{H^{r+1}}
                     &\lesssim\mathcal B_r(W;B).
 \end{aligned}                                                     \tag{6}
$$
Here compatibility means that the spatial part is a gradient
on $B$. No higher-order extension estimate is needed.

Write $y=(b_*+t)\omega$ in the collar $0<t<1/6$. Put
$F_i(y)=(b_*-it)\omega$ for $i=1,2,3$ and
$(c_1,c_2,c_3)=(6,-8,3)$. For any scalar or row $U$
let $\mathsf E U=U$ on $B$, zero beyond the collar and
$$
 \mathsf E U(y)=\chi_0(t)\sum_{i=1}^3 c_i U(F_i(y))
$$
in the collar, with smooth $\chi_0=1$ for $t\le1/24$ and
$\chi_0=0$ for $t\ge1/12$. Apply this in two ways.

* For an arbitrary row $f$ set $\widetilde f=\mathsf E f$.
* For $f=(v,\partial_y H)$ set $\widetilde f=(\mathsf E v,
  \partial_y\mathsf E H)$. In particular $\widetilde H=\mathsf E H$.

Write $\Lambda=\|f\|_{H^1(B)}+\|H\|_{L^2(B)}$, dropping the
height term in the first case. In both cases,
$$
 \begin{aligned}
 \|\widetilde f\|_{H^1(\mathbb R^3)}&\lesssim\Lambda,\\
 \delta_j(\partial_y\widetilde f;\mathbb R^3)
   &\lesssim \delta_{j-3}(\partial_y f;B)+2^{-j}\Lambda
                                              \qquad (j\ge5).
 \end{aligned}                                                     \tag{7}
$$
The height also has $\|\widetilde H\|_2\lesssim\Lambda$.

**Matching and crossed pairs.** Denote the ordinary Jacobian
matrix of $F_i$ by $J_i$. The coefficients satisfy
$\sum c_i \pi(i)=\pi(-1)$ for every polynomial of degree at most
two. Since $F_i$ depends affinely on $i$ and $F_{-1}(y)=y$,
for every constant matrix $M$,
$$
 \sum c_i=1,\qquad
 \sum c_i J_i=I,\qquad
 \sum c_i J_i^T M J_i=M,\qquad
 \sum c_i\partial_y^2 F_i=0.                                     \tag{8}
$$
These identities hold throughout the collar. For smooth data
they match values and first derivatives of the row at the
sphere, including the second derivatives of the height. In
particular no surface measure enters the weak derivatives.
The Jacobian magnitudes $i((b_*-it)/(b_*+t))^2$ are bounded
above and away from zero. Each $F_i$ maps the collar injectively
into $B$, and the chain rule gives the first line of (7).

For $y$ in the collar and $y'$ inside $B$ with
$|y-y'|\le2^{-j}$, $j\ge5$, $\chi_0=1$ near $y$.
The Hessian in the height construction is
$$
 \partial_y^2\mathsf E H(y)=
 \sum_i c_i\left(
 J_i^T (\partial_y^2 H)(F_i y) J_i
 +\sum_{\alpha=1}^3(\partial_\alpha H)(F_i y)
                                  \partial_y^2 F_i^\alpha(y)\right).
$$
Subtract the expression with the data derivatives evaluated
at $y'$ and the coefficients retained at $y$. By (8) this
equals subtracting $\partial_y^2 H(y')$. For the ordinary extension use
the identity for $J_i$. Thus the row derivative difference
costs at most a constant times
$$
 \sum_i\left(
 |\partial_y f(F_i y)-\partial_y f(y')|
                    +|f(F_i y)-f(y')|\right).
$$
Here $|F_i y-y'|\le |y-y'|+4t\le5|y-y'|$.
Changing variables in the integral costs at most a constant
times the squared differences at index $j-3$ in $B$.

**Other pairs.** For two points of the collar
$|F_i y-F_i y'|\le3|y-y'|$, by the identity
$|s\omega-s'\omega'|^2=(s-s')^2+ss'|\omega-\omega'|^2$.
All terms of the differentiated extension are bounded Lipschitz
coefficients times pullbacks of $\partial_y f,f$ or $H$.
Differences of the coefficients cost $C2^{-j}\Lambda$
in $\delta_j$. For differences of the pullbacks change
both variables as above. Two interior points give the
original difference. Pairs meeting the exterior of the
collar and the support of the extension cannot cross the
outer boundary at these distances.

For a scalar or row $U$ on $B$, convexity and the segment
formula give
$$
 \int_{B\cap(B-h)}|U(y+h)-U(y)|^2\,dy
       \le |h|^2\|\partial_y U\|_{L^2(B)}^2 .
$$
Indeed apply Cauchy–Schwarz in the segment parameter, then
translate the integration variable for each parameter.
Thus $\delta_l(U;B)\lesssim2^{-l}\|\partial_y U\|_2$
for $U=f,H$. This gives (7). For nonsmooth data first
contract the argument slightly toward zero and mollify on
the enlarged ball. For a gradient row contract and mollify
the primitive, using $(1-\nu)^{-1}H((1-\nu)y)$ before
mollification. These approximants converge in $H^1(B)$ for
the row and $H^2(B)$ for the primitive by $L^2$ continuity
of dilation and translation on each derivative (extend the
derivatives by zero to check this). The change of variables
in the first line of (7) gives convergence of the extensions.
Pass to each fixed difference integral and then to the sum.

At $j<5$ bound the differences by the first line of (7).
The shift by three has bounded weight ratio, and
$(w_j2^{-(1-\gamma)j})_j$ is summable uniformly.
Equations (5) and (7) now give
$$
 A_r(\widetilde f)\lesssim\Lambda+\mathcal N_r(f;B).
$$
To prove (3) take $f=W-W_B$ with $W_B$ the mean.
Integrate the segment bound for $|h|\le2b_*$ and use
$2|B|\|f\|_2^2=\iint_{B^2}|W(y)-W(y')|^2\,dy\,dy'$
to control $\Lambda$ by $\|\partial_y W\|_2$.
For (6) take $f=W-W(0)$ and $H(0)=0$. As in (2),
every competitor bounds $\Lambda$ by $C\|V\|_{H^r}$.
Use restriction in (5), then the infimum. The height ball
uses the $L^2$ estimate and the remaining height blocks
use the spatial gradient. This proves both assertions.

## 4. One center and the exact radius

Fix a finite maximal end $\tau_*$, a trace time $\tau$ with
$0<d=|\tau_*-\tau|<1/8$, and $x$. Say $x$ is regular at
this end if some fixed open ball about $x$ has, on a final
interval of positive length, a common positive margin and
uniform bounds for $A_r(\zeta P)$ for each compact smooth
cutoff supported there. All these local constants may depend
on the point, the ball and the solution.

Take $p=P(\tau,x)$ with $|p|\le A$, $Q_p=Q(p)\ge q_0>0$.
For a fixed $c=c(A,q_0,\text{profiles})>0$,
$$
 R\ge d,\qquad \mathcal C_R(P(\tau);x)<c\epsilon
      \quad\Longrightarrow\quad x\text{ is regular}.            \tag{9}
$$
No bound on any other point at time $\tau$ enters $c$.

First assume $R>d$. Let $\sigma=(\tau'-\tau)/R$,
$y=(z-x)/R$, and use (6) on $B_1$. In the slice-preserving
plane chart of L31 and L34,
$$
 \begin{aligned}
 D_p&=(I+p_{\rm sp}p_{\rm sp}^T)^{1/2},\quad
 n_p=\sqrt{Q_p}/\det D_p,\quad
 \beta_p=p_{\rm t}D_p^{-2}p_{\rm sp},\\
 (t,\widetilde x)&=C_p(\sigma,y)
        =(n_p\sigma,D_p(y+\beta_p\sigma)),\\
 F_0&=\widetilde H\circ D_p^{-1},\quad
 F_1=n_p^{-1}(\widetilde v-\beta_p\cdot\partial_y\widetilde H)
                                      \circ D_p^{-1},\\
 v_*&=(F_1,\partial_{\widetilde x}F_0)
               =C_p^{-T}\widetilde f\circ D_p^{-1}.
 \end{aligned}
$$
The plane shift is present in the velocity. The original
normal and lapse obey $T=-n\mathbf g^{-1}d\tau'$,
$n^2=Q/(1+|P_{\rm sp}|^2)$ and
$\partial_{\tau'}=nT+P_{\rm t}P_{\rm sp}/(1+|P_{\rm sp}|^2)$.
The graph density is $\sqrt Q$ in physical coordinates and
$\sqrt{Q/Q_p}$ in the plane chart after scaling out $R$.
Here $0<c_1(A,q_0)\le n_p\le1$,
$d\widetilde x=\det D_p\,dy$, $dt=n_p\,d\sigma$.
The bounded matrices and inverses give bounded frequency
overlap under $\xi_y=D_p^T\xi_{\widetilde x}$, including the
ball. The weight ratio on overlapping blocks is bounded.
Thus $A_r(v_*)\lesssim_{A,q_0}\mathcal C_R$.

Use **lower slope order $r$** in L31 Lemma 1, even when the
given $a>r$. Take $c$ small enough for eq:lim-small. On
$|t|\le1$ the chart solution $F$ has $q=dF$ uniformly
bounded in $A_r$ by eq:lim-regularity. The perturbation
height has the ball required by eq:lim-height. The graph
$$
 \phi^{\rm loc}(\tau',z)=\phi(\tau,x)
               +R\big(p\cdot(\sigma,y)+F(C_p(\sigma,y))\big)
$$
exists for $|\tau'-\tau|\le R$ with $Q\ge3Q_p/4$.
Its full initial traces agree with the given ones on $B_R(x)$.
On each fixed physical cutoff its slope $p+C_p^Tq\circ C_p$
has uniformly bounded $A_r$ there in time. Indeed the shift
translates the spatial argument and fixed dilation has
bounded block overlap with a constant allowed to depend on
$R$. For fixed dilation, high annuli move by a bounded index
offset and the ball and finitely many low outputs cost $L^2$.
Use the multiplier estimate of §1 and cut off the constant
plane separately.

For L33 Lemma 7 the local reference requirement is the
supremum of $\sqrt{1+j}\,d_j^{5/3}$. At equality use
$\ell^6\subset\ell^\infty$, and at strict order use
$\sup_j\sqrt{1+j}\,2^{-\Delta j}<\infty$ for this fixed gap.
No gap-uniform bound on this last supremum is needed.
For every elapsed time $0<h<d$, the original graph has the
required local $H^{5/3}$ bound and margin on the compact
comparison cylinder up to $h$ by L35. L33 applies on the
closed cone with base radius $(d+R)/2$, in the direction
of the end. The change in the height is fixed by agreement
at the base. Thus throughout the remaining interval the
two graphs agree on $B_{(R-d)/2}(x)$. This proves (9) for
$R>d$. For the original cutoff argument one may equally
use (2) with $R>2d$, base radius $2R$ and lifetime $R/2$.

For $R=d$ the comparison by itself leaves no positive
terminal radius. For any fixed trace $G$ and $R>0$,
$$
 |\mathcal C_{R'}(G;x)-\mathcal C_R(G;x)|
     \le A_r(G(x+R'\,\cdot)-G(x+R\,\cdot))\longrightarrow0
                \qquad (R'\longrightarrow R).                    \tag{10}
$$
Add the global difference to any competitor. For continuity,
the dilation ratios in $[1/2,2]$ act uniformly by finite
overlap. Truncate the Fourier transform to a ball. The error
goes to zero in $A_r$ by the sequence tail in (5) and
finite overlap. On the truncated data use $L^2$ continuity
of dilation and the finitely many output blocks. Thus
strict smallness at $d$ gives it at some $R'>d$. The
increment can depend on the entire trace. This proves (9).

### Excluding escape and choosing the point

First fix a positive lifetime from L35 Lemma 1 at $M=1$,
margin $1/2$ and the given $r$. Next take a trace time
$\tau_0$ with remaining duration $d_0$ smaller than that
lifetime. Only now choose a large $D\ge1$. On this trace
use the exterior data
$(\zeta_D\phi_0,\zeta_D\phi_1)$, where
$\zeta_D(z)=1-\chi_1(z/D)$ with $\chi_1=1$ on $B_1$
and smooth with support in $B_2$. Their slope
$$
 G_D=\zeta_D G+(0,\phi_0\partial_z\zeta_D)
                     \longrightarrow0\quad\text{in }A_r .
$$
For the first term use uniform multiplier bounds from §1.
Approximate in $A_r$ by data of compact Fourier support.
On each such approximation the product tends to zero in
$H^2$ by the product rule and dominated convergence. The
second term costs $CD^{-1}\|\phi_0\|_{H^2}$ in $H^2$.
Hence $A_r(G_D)\le1$ and $Q(G_D)\ge1/2$ for $D$ sufficiently
large, by the sample bound. Take this exterior solution at
lower order as well. L33 on cones of base radius $2d_0$
centered at any $|z|>2D+2d_0$ identifies it with the
original solution there, up to each elapsed time $h<d_0$.
The exterior has one global comparison graph, with bounded
$A_r$ and positive margin through the end.

If every point were regular, finitely many regular balls
would cover the remaining compact region including a unit
overlap with the exterior. Choose a smooth partition with
compact cutoffs in these balls and a single exterior cutoff
equal to one far out. For instance choose the latter first,
then divide the complementary cutoff among positive bumps
covering its compact support. On the shortest of the finitely
many final intervals, sum the cutoff slopes by the triangle
inequality in $A_r$. The exterior term uses the exterior
graph and §1. The minimum of the margins is positive.
This contradicts L35 eq:fl-restart.

Consequently some $x_*$ is not regular. It is chosen
independently of $A,q_0,\tau,R$. At this point for every
$A<\infty$, $q_0>0$, every time as in (9) satisfying the
center bounds and every $R\ge d$,
$$
 \mathcal A_R(P(\tau);x_*)\ge
 \mathcal C_R(P(\tau);x_*)\ge c(A,q_0)\epsilon .                  \tag{11}
$$
In particular this gives (L37.1). With uniform pointwise
bounds and a common margin near the end, (11) holds at
**each** sufficiently late trace, including $R=d$. Equations
(3) and (4) give the corresponding intrinsic lower bounds on
$B_d(x_*)$. Also $d^\rho A_r(P(\tau))\gtrsim_{A,q_0}\epsilon$.
Indeed take $2d<R_0\le4d$ dyadic and center L34 eq:asm-square
at $x_*$ by translation. Its $E$ in (2) yields the competitor
$E((d/R_0)\,\cdot)$ in $\mathcal C_d$. The dilation ratio
lies in $[1/4,1/2)$, so its cost is at most $C R_0^\rho A_r$.
No convergence rate for a sequence of moving centers enters.

## 5. Tests and limits

**An affine slope.** In dimensionless physical variables
$(\sigma,y)$ write $\kappa=(-1,e_1)$ for a null covector,
$e_i$ the Euclidean coordinate vectors and
$p=\alpha(\kappa+(0,e_2))$. The height
$p\cdot(\sigma,y)+\delta(y_1-\sigma)^2/2$ has slope
$p+\delta(y_1-\sigma)\kappa$. Here $m^{-1}(p,\kappa)=0$,
$Q=1+\alpha^2$, and the divergence equation reduces to the
vanishing contraction $m^{-1}(\kappa,\kappa)$. Cut its
initial height and velocity by a smooth $[0,1]$ cutoff one on
$B_8$ and supported in $B_9$. For $|\alpha|+9|\delta|<1/2$
the velocity ensures $Q\ge3/4$ everywhere. Returning to
physical scale multiplies the height by $R$ and leaves
velocity values unchanged. L35 supplies a solution with
these smooth traces. By L33 it agrees with the explicit
graph on $|z-x|<8R-|\tau'-\tau|$ within the common lifetime.
On the initial ball the slope derivative is constant.
The fractional term in (4) vanishes while the first term
is comparable to $|\delta|$. Dropping $H\partial_y\eta$
in (2) would also leave the spatial part
$\delta\eta y_1 e_1$ with nonzero curl when $\delta\ne0$.
Conversely $\mathcal A_R\lesssim A_r(E)$ fails for a
nonzero small velocity bump in the open part of $B_8$
outside $\operatorname{supp}\eta$, with zero initial height.
Then $E=0$ and (3) gives a positive infimum.

**Several velocity bumps at equality.** Write
$Z_\infty(V)=\sup_j\sqrt{1+j}\,d_j^{5/3}(V)$.
The first attempted weaker input for (6) fails already on
compatible smooth traces,
$$
 \mathcal B_{5/3}(W;B_1)
   \ \not\lesssim\ \|W\|_{H^{5/3}(\mathbb R^3)}+Z_\infty(W).      \tag{12}
$$
Take zero height and velocity $\sum_{m=N}^{2N-1}g_m$ for
$N\ge2$, with
$$
 g_m(y)=a_m 2^{-m/6}\psi(2^m(y-y_m)),\qquad
 a_m=\delta(1+m)^{-1/2},\qquad y_m=e_2/2+2^{-m}e_1,
$$
where $\psi\in C_c^\infty(B_{1/8})$ has nonconstant
gradient. The supporting balls are disjoint in $B_1$.
For fixed small $\delta>0$ the velocity is uniformly small
and $Q\ge1/2$. These are Cauchy traces for L35, without
any uniform time assertion. By the $L^2$ and two-derivative
bounds, including the ball,
$$
 d_j^{5/3}(g_m)\lesssim a_m
   2^{-(j-m)_+/3-5(m-j)_+/3}.
$$
Thus the right side of (12) is $O(\delta)$ by Young in
$\ell^2$ and the weighted $\ell^\infty$ bound. Pairs inside
the $m$th supporting ball alone give
$2^{2m/3}\delta_m(\partial_y W;B_1)\gtrsim a_m$
by scaling and the choice of $\psi$. Equation (3) now gives
the lower bound $c\delta N^{1/6}$. The same kernel in
weighted $\ell^6$ gives the matching upper bound.

Even one fixed nonzero unit bump supported away from the
center in $B_1$ rules out bounding $Z^{[k]}(E)$ of L34 by
$C\mathcal A_R$ at $R=2^{-k}$ with a uniform constant.
Use the corresponding dilated physical traces. The unit
infimum is unchanged and at least one nonzero block of
$E=W$ has weight growing like $\sqrt{k}$.

These tests concern trace estimates. The argument leaves
open whether, at equality, the **unweighted** expression (4)
alone must concentrate at a singular point. Replacing the
weighted launch hypothesis using (12) would fail. No
unweighted endpoint evolution is inferred.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L37.md) | (L37.1), tests 1–3 | 9A25198C5524 |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-chart, eq:lim-small, eq:lim-regularity, eq:lim-height | 7E3A111AEA50 |
| [Cones](../tex/local.tex) | Lemmas 1 and 7, eq:loc-graph, lem:loc-unique | 3336B178A42D |
| [Assembly](../tex/assembly.tex) | Lemma 2, eq:asm-height, eq:asm-square, eq:asm-chart | A0A8C1491A0F |
| [Flow](../tex/flow.tex) | Lemma 1, eq:fl-graph, eq:fl-norms, eq:fl-data, eq:fl-equality, eq:fl-restart | 7D2DE3FFE08C |
| [One scale](L36-03-restart.md) | (1)–(2), Inputs and constants | 0D0AB56EA4CB |
| [Composition](L36-05-result.md) | One-scale consequence (4)–(5) | 896141FDB35D |
