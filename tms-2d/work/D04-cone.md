# D04b · Local comparison for distributional solutions

22 December 2026 · [Question](D04.md) · [Physical flow](D04-chart.md) · [Global comparison](D03-flow.md)

## 1. An extension that solves the equation only on a ball

We prove D04a (2) from the smooth cone identity and the short physical
flow of D04a (7). In §§1–3 use physical variables on the unit scale,
$B_r=B(0,r)$ and $p$ in the fixed compact plane family. Write
$\mathcal P_t=\mathcal P^p_t$ and use the ordinary perturbation traces.
Let $J$ be a closed interval containing zero in $[-1,1]$. Suppose $G$
is defined on all of $J\times\mathbb R^2$, with
$$
 G[\,\cdot\,]\in C_J\mathcal H^{7/3},\qquad
 G_{tt}\in C_J H^{1/3},\qquad
 E=\sup_{t\in J}\|G[t]\|_{\mathcal H^{7/3}}\le\delta_1 .
$$
Assume $h_0+p\cdot(t,x)+G$ solves D04a (1) only on $J\times B_4$.
No bound by $E$ is imposed on $G_{tt}$ outside that ball. For sufficiently
small $\delta_1$ we claim
$$
 G[t]=\mathcal P_t(G[0])\quad\text{on }B_{2-|t|},
 \qquad t\in J . \tag{1}
$$
The spatial cutoff creating such an extension will be chosen in §5.
Multiplication by each fixed smooth compactly supported spatial cutoff acts
boundedly on every $H^\alpha$ used below. This follows by convolution
against its rapidly decreasing Fourier transform with weight
$C_\alpha\langle\xi\rangle^{|\alpha|}$, including for negative orders.

## 2. Local equation and error after smoothing

Set $r=dG$. With $H=H(p+r)$ as in D04a define
$$
 V_p(r)=\left(r_0,-\frac{2H^{0i}\partial_i r_0+H^{ij}\partial_i r_j}
                                  {H^{00}}\right).
$$
The denominator is $-(1+|p_{\rm sp}+r_{\rm sp}|^2)/Q(p+r)$.
For two slopes in a fixed small $H^{4/3}$ ball,
$$
 \|V_p(r)\|_{\mathcal H^{4/3}}\lesssim\|r\|_{H^{4/3}},\qquad
 \|V_p(r)-V_p(r')\|_{\mathcal H^{1/2}}\lesssim\|r-r'\|_{H^{1/2}} .
 \tag{2}
$$
Indeed the coefficients of $\partial_i r$ have bounded $L^\infty$ norm
and spatial gradient in $L^3$ since $H^{1/3}\subset L^3$. This gives
the $H^1$ multiplier estimate by $H^1\subset L^6$. Interpolation with
$L^2$ and duality give the $H^{1/3}$ and $H^{-1/2}$ bounds as in D03b §7.
For the difference of coefficients use its $L^4$ bound by
$C\|r-r'\|_{H^{1/2}}$, multiply by $\partial_i r'$ in $L^2$ and use
$L^{4/3}\subset H^{-1/2}$. The remaining term uses $\partial_i(r-r')$
in $H^{-1/2}$.

Write $U(t)=\partial_t(G[t])-V_p(r(t))$. Its first component vanishes.
On $B_4$ the second also vanishes by the flux chain rule, justified for
local solutions in §4. Thus $U$ vanishes there at every time by continuity.

Let $M_\epsilon$ be spatial convolution with a smooth nonnegative unit mass
bump dilated to radius $0<\epsilon<1$. Choose $\eta\in C_c^\infty(B_3)$
equal to one on $B_2$. The support separation gives $\eta M_\epsilon U=0$.
For $X_\epsilon(t)=M_\epsilon G[t]$, the exact identity is
$$
\begin{aligned}
 \eta\big(X_\epsilon'-V_p(M_\epsilon r)\big)
 &=\eta(M_\epsilon-1)V_p(r)+\eta\big(V_p(r)-V_p(M_\epsilon r)\big),\\
 \left\|\eta\big(X_\epsilon'-V_p(M_\epsilon r)\big)\right\|_{\mathcal H^{1/2}}
 &\lesssim E\epsilon^{5/6}.
\end{aligned} \tag{3}
$$
Indeed the symbol of $M_\epsilon-1$ costs $C\min(1,\epsilon|\xi|)$,
so it maps $H^\alpha$ to $H^{\alpha-5/6}$ at cost $C\epsilon^{5/6}$,
including the low block. Apply (2) to both terms. A global version of (3)
with just the mollification error would retain $M_\epsilon U$, which need
not tend to zero.

## 3. One comparison on the terminal slice

Put $L_G=E+\sup_J\|\partial_t r\|_{H^{1/3}}<\infty$ for this extension.
For a step from $t$ to $t+h$ in $J$, $|h|\le1$, let
$$
 A=\mathcal P_h X_\epsilon(t),\qquad B=X_\epsilon(t+h),\qquad
 D_*=A+\eta(B-A).
$$
If $\delta_1$ is sufficiently small, (7) of D04a gives
$\|A\|_{\mathcal H^{7/3}}\le K E$, $\|B\|_{\mathcal H^{7/3}}\le E$.
Choose $\delta_1$ so that
$[K+(K+1)\|\eta\|_{\mathcal H^{7/3}\to\mathcal H^{7/3}}]\delta_1$
is strictly within the D04a threshold and the slope ball for (2),
allowing the fixed norm of the spatial gradient map. This covers all states
$A+\alpha\eta(B-A)$ for $0\le\alpha\le1$, including the spatial derivative
of the cutoff height. The slopes of the short smooth restarts from
$X_\epsilon(t)$ stay in the same coefficient ball by (7) of D04a.

The slope of that restart and $M_\epsilon r$ start together. Over a step
of length $|h|$, each changes in $H^{1/2}$ by at most $C L_G |h|^{5/6}$.
Indeed integrate their time derivatives in $H^{1/3}$, then interpolate
with the $H^{4/3}$ bound. For the restart the acceleration is given by (2)
and the other two derivatives are spatial derivatives of the velocity.
Integrating (3) and using (2) for the difference of the two slopes gives
$$
 \|D_*-A\|_{\mathcal H^{1/2}}
   \lesssim |h|\big(E\epsilon^{5/6}+L_G |h|^{5/6}\big). \tag{4}
$$

Fix $t_*\in J$, $h=t_*/m$, $t_l=lh$ for $0\le l\le m$.
Compare the smooth states $Y_l=\mathcal P_{t_*-t_l}X_\epsilon(t_l)$.
For $l<m$ take $t=t_l$ in the preceding construction and write
$\tau=t_*-t_{l+1}$. Smooth uniqueness gives $Y_l=\mathcal P_\tau A$,
while $Y_{l+1}=\mathcal P_\tau B$. Since $B,D_*$ agree on $B_2$,
the smooth comparison D04a (4) identifies $\mathcal P_\tau B$ and
$\mathcal P_\tau D_*$ on $B_{2-|\tau|}$, which contains $B_{2-|t_*|}$.
For any $\zeta\in C_c^\infty(B_{2-|t_*|})$ we may therefore write
$$
 \|\zeta(Y_{l+1}-Y_l)\|_{\mathcal H^{1/2}}
 =\|\zeta(\mathcal P_\tau D_*-\mathcal P_\tau A)\|_{\mathcal H^{1/2}}
 \lesssim_\zeta \|D_*-A\|_{\mathcal H^{1/2}} .
$$
The last step uses (7) of D04a on the whole plane. We have only multiplied
negative order data by smooth cutoffs.

Summing on the same terminal slice costs a single stability constant,
$$
 \left\|\zeta\big(X_\epsilon(t_*)-\mathcal P_{t_*}X_\epsilon(0)\big)
     \right\|_{\mathcal H^{1/2}}
 \lesssim_\zeta |t_*|
       \left(E\epsilon^{5/6}+L_G(|t_*|/m)^{5/6}\right). \tag{5}
$$
First send $m$ to infinity. Then let $\epsilon$ tend to zero, using strong
convergence of the convolution on each fixed trace and D04a (7).
The arbitrariness of $\zeta$ proves (1), with both signs of time.

In particular, take two extensions as in §1 for the same plane whose
initial data agree on $B_\rho$, $0<\rho\le1$. Their mollified initial
traces agree on $B_{\rho-\epsilon}$. Apply smooth comparison to their
smooth evolutions, then let $\epsilon$ tend to zero on compact subsets.
By (1) the two extensions agree on $B_{\rho-|t|}$ for $|t|<\rho$.
This step does not require agreement in the annulus of extension.

## 4. Two facts about local traces

**Time derivatives.** For a local solution put $P=d\phi$ and take any
closed interior cylinder with a slightly larger spatial neighborhood.
On it $P$ is continuous in time into both $H^{4/3}_{\rm loc}$ and
$L^\infty$ by embedding with a cutoff. In distributions,
$$
 \partial_t(-\mathcal J^0(P),P_1,P_2)
    =(\partial_i\mathcal J^i(P),\partial_1 P_0,\partial_2 P_0).
$$
The right side is continuous in $L^2$ locally by the spatial chain rule.
The map on the left before differentiation has a smooth inverse on the
timelike sheet since
$-\partial_{P_0}\mathcal J^0=-Q^{-1/2}H^{00}>0$ and, for fixed spatial
slope, $P_0/\sqrt Q$ increases from $-\infty$ to $+\infty$.
Time difference quotients of this inverse are products of a quotient
converging in $L^2$ and an averaged derivative converging in $L^\infty$
on the compact cylinder. This gives $P\in C^1_t L^2_{\rm loc}$.
The chain rule and commuting mixed derivatives now give
$$
 \partial_t P_0=-\frac{2H^{0i}(P)\partial_i P_0+
                              H^{ij}(P)\partial_i P_j}{H^{00}(P)} .
 \tag{6}
$$
Cutoffs and the multiplier argument for (2) give $C_t H^{1/3}_{\rm loc}$
regularity of the right side. Indeed the coefficients vary continuously
in $L^\infty$ with spatial gradient continuous in $L^3$ on the larger
cylinder. This also justifies (6) up to a time face by continuity.

**Data on a unit ball.** Let $(f,v)$ be height and velocity on $B_6$
of order $s=2+\gamma$, $1/3\le\gamma\le3/8$. Set $W=(v,\partial_x f)$,
$p=W(0)$ and $h_0=f(0)$ or $h_0=\int\psi f$ with $\psi$ a fixed smooth
even nonnegative unit mass bump in $B_1$. Fix $\chi\in C_c^\infty(B_5)$
equal to one on $B_4$. Define
$$
\begin{aligned}
 \mathcal D(f,v)&=\big(\chi(f-h_0-p_{\rm sp}\cdot x),\chi(v-p_0)\big),\\
 K_\gamma(W)^2&=\|\partial_x W\|_{L^2(B_6)}^2+
       \iint_{B_6\times B_6}
       \frac{|\partial_x W(x)-\partial_x W(y)|^2}{|x-y|^{2+2\gamma}}\,dx\,dy .
\end{aligned}
$$
The data extended by zero satisfy
$$
 \|\mathcal D(f,v)\|_{\mathcal H^{2+\gamma}}
       +\|W-W(0)\|_{L^\infty(B_5)}
 \lesssim K_\gamma(W). \tag{7}
$$
Here and below the constants are uniform in the displayed compact range.
On the whole plane the double integral for a function $u$ in place of
$\partial_x W$ equals $c_\gamma\|u\|_{\dot H^\gamma}^2$ by Plancherel
in $x$ at fixed $y-x$ and scaling the displacement. The constant is the
integral of $|e^{iz^1}-1|^2/|z|^{2+2\gamma}$, finite and bounded away
from zero. A smooth cutoff supported inside $B_6$ maps the corresponding
local norm with the $L^2$ term to $H^\gamma$ on the plane. Expand the
difference of the product, bound the cutoff difference by $C\min(|x-y|,1)$
and use the support gap for pairs with one point outside $B_6$.

Subtract the ball mean $\overline W$. Poincaré gives
$\|W-\overline W\|_{L^2(B_6)}\lesssim\|\partial_x W\|_{L^2(B_6)}$.
For any such fixed interior cutoff $\chi_1$, apply the preceding bound to
$\chi_1\partial_x W$. Estimate $(\partial_x\chi_1)(W-\overline W)$ even
in $H^1$ by the product rule. This proves
$\|\chi_1(W-\overline W)\|_{H^{1+\gamma}}\lesssim K_\gamma(W)$.
Taking $\chi_1=1$ on $B_5$ and using $H^{1+\gamma}\subset C^0$ gives
the second term of (7) and bounds the cost of replacing $\overline W$
by $W(0)$. For $w=f-h_0-p_{\rm sp}\cdot x$, the gradient is the spatial
part of $W-W(0)$. It has $H^1(B_6)$ norm bounded by $C K_\gamma(W)$.
The same bound for $\|w\|_{L^2(B_6)}$ follows by Poincaré with the
$\psi$ mean, since $\int\psi x=0$. Changing to $h_0=f(0)$ costs at most
$C K_\gamma(W)$ by integrating the gradient on $B_1$.
In $\partial_x(\chi w)$ the term with $\partial_x\chi$ is therefore
bounded in $H^2$, and the other in $H^{1+\gamma}$. This proves (7).

For $W(z)=P(y+Rz)$ from $P\in H^{1+\gamma}(\mathbb R^2)$, $0<R\le1$, we also have
$$
 K_\gamma(W)\lesssim R^\gamma\|P\|_{\dot H^{1+\gamma}} . \tag{8}
$$
Indeed $\|\partial_z W\|_{\dot H^\gamma}=R^\gamma\|P\|_{\dot H^{1+\gamma}}$.
For its local $L^2$ norm split $\partial_z W$ at frequency one. Use
Plancherel on the high part and Fourier Cauchy–Schwarz on the low part,
since $|\xi|^{-\gamma}$ is square integrable on the unit disk. On an
interior cylinder first cut off the physical slope leaving $B(y,6R)$
unchanged. Apply (8) to that extension.

## 5. The full physical cone

Fix $d<b'<b_0$ in D04a (2) and work near the compact cone through
elapsed time $d$ with initial radius $b'$. A finite cover by cylinders
gives a common positive spatial clearance for small balls about points of
the cone, a bound on the localized $C_t H^{4/3}$ norms of both slopes,
a compact timelike slope family and a common modulus $\omega$ of time
continuity of the slopes in the uniform norm. One may first shrink the
covering cylinders so their closures stay in slightly larger cylinders.
Use time intervals relative to the given domain at the faces.

At any time $a'$ and center $y$ in this cone where the traces agree on a
neighborhood of $y$, let $p=d\phi(a',y)$ and $h_0=\phi(a',y)$ be their common
values. In physical unit variables $\tau=(t-a')/R$, $z=(x-y)/R$, set
$$
 G(\tau,z)=\chi(z)\left(
 \frac{\phi(a'+R\tau,y+Rz)-h_0}{R}-p_0\tau-p_{\rm sp}\cdot z\right)
 \tag{9}
$$
and do the same for the other graph with the same plane. For $|\tau|\le1$
in the time segment under consideration, take $R$ small enough to stay
in the enlarged cylinders. On $B_4$ the scaled slope is unchanged, and
testing (1) of D04a introduces the common factor $R^3 R^{-1}$. Thus the
local equation is retained. The scaled velocity is the original velocity
minus $p_0$ there, and §4 gives $G_{\tau\tau}\in C H^{1/3}$ after cutoff.

Let $M$ bound the localized slope norms. At the current time, (7)–(8)
with $\gamma=1/3$ and the current center value and slope bound the
cutoff remainder by $C R^{1/3}M$. Replacing that slope by $p$ costs
$C\omega(R)$. The additional constant in the height costs at most
$$
 R^{-1}\left|\int_{a'}^{a'+R\tau}
      (\partial_t\phi(t,y)-p_0)\,dt\right|\le\omega(R).
$$
The two extended traces therefore satisfy the assumptions in §1 for a
single $R>0$ over the entire compact cone. Here $R$ may depend on the
two given solutions. It is independent of how close a target lies to
the edge of a ball of agreement.

Divide $d$ into steps of length $h<R/2$ in the chosen time direction.
Suppose equality holds on $B(x_*,b'-l)$ at elapsed time $l$. For any
$y\in B(x_*,b'-l-h)$ choose
$$
 h<\rho R<\min\{R,b'-l-|y-x_*|\}.
$$
The two extensions (9) at this center agree initially on $B_\rho$ in
the unit variables. The conclusion of §3 gives agreement at the next
time on a ball about $y$ of positive physical radius $\rho R-h$.
As $y$ was arbitrary this proves the induction step without any fixed
loss of radius. Let $b'\uparrow b_0$. This proves D04a (2).

**Speed test.** The bound one is optimal in the local trace class.
At $a=0$, $x_*=0$, take $\phi=f(\iota t-x^1)$, $\widetilde\phi=0$.
Here $Q=1$ and (1) of D04a holds since the phase has null differential.
For $0\le c<1$ and $0<d<b_0$, choose $0<\eta_0<(1-c)d$ and a smooth
bump supported in $(b_0,\infty)$ with $f(b_0+\eta_0)\ne0$.
Both data vanish on $B_{b_0}$, but the height at time $\iota d$ and
$x=(-(b_0-d+\eta_0),0)$ is nonzero inside $B_{b_0-cd}$. This is a
statement about propagation speed alone.
