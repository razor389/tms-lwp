# L9-03 · Independent review of the smooth graph and comparison estimates

24 December 2026 · [Card](L9.md) · [Conventions](../notes/notation.md)

**Verdicts from the card.** I obtain (L9.1) and (L9.2) in the
coefficient ball, including the ball in spatial frequency. Both bounds
in (L9.3) hold. The residual power is sharp, while the difference
admits a stronger bound. I obtain (L9.4) for all indicated integers
with one smallness threshold, under the strict or weighted L7
hypotheses. Smooth comparison and the real-order estimate below
also use [M0-09 (4)](M0-09-result.md). The constants in the preliminary
Taylor estimate must be distinguished from the uniform comparison
constant. An exact concentration test below rules out one uniform
quadratic estimate.

## The coefficient and cutoff tests

Fix $|p|\le A_1$, $Q_p\ge q_1>0$ and use the translated
slice-preserving chart of the card. Denote the time component
by $v_{\rm t}$ and the frequency ball by $P_0$. Use positive
component norms with $dx,dt$. Constants allow the plane bounds
and fixed profiles, and the order for fixed-order estimates.
For $P=p+C_p^Tv$ the physical inverse is
$m^{-1}-Q(P)^{-1}(m^{-1}P)^{\otimes2}$. Conjugating by $C_p$
gives $H_v$ and
$$
 -H_v^{00}=n_p^2(1+|P_{\rm sp}|^2)/Q(P).
$$
At $v=0$ the full inverse is $m^{-1}$. By compactness choose
$0<r<1$ so on $|v|\le r$ we have $Q(P)\ge Q_p/2$,
$I_4/2\le\mathsf S\le2I_4$ and bounded coefficient derivatives.
The spatial block of $\mathsf S$ must be $H_v^{ij}$ in the
displayed diagonal symmetrizer since
$$
 \mathsf S\mathsf A^i=
 \begin{pmatrix}2H_v^{0i}&H_v^{ij}\\ H_v^{li}&0\end{pmatrix}.
$$
Replacing that block by the inverse slice metric loses symmetry
with shift. In physical coordinates the spacetime inverse gives
the eigenvalue $(1-p_0^2)/Q_p$ along $p_{\rm sp}\ne0$.
The exact affine graph $p=(2,2,0,0)$ has $Q_p=1$ and gives $-3$.

Let $v=v_R$, $J=J_R$, $U=\|\partial_xv\|_\infty$ and
$M_3=\|q^{\rm in}\|_{H^3}$, with smooth real compatible data
and $\|q^{\rm in}\|_\infty\le r/2$. For $R\ge1$,
$$
 \|(1-J)q^{\rm in}\|_\infty
 \lesssim \left(\int_R^\infty \rho^{-4}d\rho\right)^{1/2}M_3
 \lesssim R^{-3/2}M_3 .                                          \tag{R1}
$$
Take the bound $\le r/8$. At fixed $R$ the vector field maps
$H^3$ into $H^3$, locally Lipschitz on the open ball in supremum
norm. On $\|v\|_{H^3}\le D$ the Lipschitz constant is at most
$C R^3(1+D)$ by estimating the inside product in $L^2$ and the
outer multiplier from $L^2$ to $H^3$. Time integration contracts
a small closed ball of continuous paths around the initial value
for sufficiently short time. Both the initial value and velocity
have support $|\xi|\le2R$. Thus this produces smooth spatial
traces, and bounded $H^3$ with an interior margin allows restart
by the same argument.

The kernel bounds give $\|\partial_t v\|_\infty\lesssim U$.
For $w=\partial_x^\alpha v$, $k=|\alpha|$, write
$G=[\partial_x^\alpha,\mathsf A^i(v)]\partial_i Jv$.
Moving the outer cutoff to the first slot gives exactly
$$
 \begin{aligned}
 \partial_t\langle w,\mathsf Sw\rangle
 &=\langle w,\partial_t\mathsf S\,w\rangle-
   \langle Jw,\partial_i(\mathsf S\mathsf A^i)Jw\rangle\\
 &\quad+2\langle[J,\mathsf S]w,\mathsf A^i\partial_i Jw\rangle
      +2\langle J(\mathsf Sw),G\rangle .
 \end{aligned}                                                    \tag{R2}
$$
The boundary error at spatial radius $D$ is $O(D^{-1}\|Jw\|_2^2)$.
The first two coefficient derivatives cost $C U$. The first
absolute moment of the kernel gives
$\|[J,\mathsf S]w\|_2\lesssim R^{-1}U\|w\|_2$. The multiplier
bound $\|\partial_iJw\|_2\lesssim R\|w\|_2$ pays exactly the loss,
including $R<|\xi|<2R$. No output cutoff is placed on the product.

For $k\ge1$ use
$$
 \|\partial_x^j f\|_{2k/j}\lesssim_k
 \|f\|_\infty^{1-j/k}\|\partial_x^k f\|_2^{j/k},
 \qquad 0\le j\le k .
$$
This follows by the integration by parts before [L8-04 (8)](L8-04-result.md).
For $k$ derivatives of $\mathsf A(v)$ the positive orders add to $k$,
giving $\|\partial_x^k\mathsf A(v)\|_2\lesssim_k\|\partial_x^k v\|_2$.
When $l\ge1$ derivatives land on the coefficient in $G$, apply
the same inequality at order $k-1$ to $\partial_x\mathsf A(v)$
and $\partial_x Jv$ with fractions $(l-1)/(k-1)$ and $(k-l)/(k-1)$
for $k>1$. Their product costs $C_k U\|\partial_x^k v\|_2$.
At $k=1$ use $L^\infty,L^2$ and at zero $G=0$. Summation proves (L9.2).

If $M_3=0$ the solution is zero. Otherwise bootstrap
$\|v\|_{H^3}\le K M_3$ and $\|v\|_\infty\le7r/8$ in either
direction. On $|t|\le c_*/(1+M_3)$ we have $\int U\lesssim Kc_*$
by Fourier Cauchy–Schwarz. Thus the new bounds are
$C M_3 e^{C Kc_*}$ and $5r/8+C Kc_*$. Take $K>4C$ first
and $c_*$ small for $K M_3/2$ and $3r/4$. The fixed-cutoff
continuation and (R2) at every order give (L9.1) for $v_R$
on this closed interval $I_*$. The proof uses no mass bound.

## Residual, sharpness and limit

The spatial curl remains zero since
$\partial_t(v_R)_i=\partial_i J_R^2(v_R)_{\rm t}$. The mixed
identity fails in general. For the residual
$$
 f_R=(J-I)(\mathsf A^i(v)\partial_i Jv)
              +\mathsf A^i(v)\partial_i(J-I)v
$$
the inner difference costs $C R^{-2}\|\partial_x^3 v\|_2$ in
$L^2$. For the outer difference use two derivatives of the
whole product, with multiplier cost $C R^{-2}$. The positive
factor orders $s_i$ add to three. Hölder with $6/s_i$
and the preceding interpolation on $v,Jv$ leave only
$C\|\partial_x^3v\|_2$, since both undifferentiated suprema
are bounded. This proves the linear dependence on $M_3$ even
when $M_3$ is large.

Choose a nonzero real Schwartz function $g_*$ with Fourier
support in a pair of opposite small balls in $1<|\xi|<2$
where $|\chi(1-\chi^2)|$ is bounded below. Such balls exist
by continuity and evenness. Take $F_0=0$, $F_1=A g_*(Rx)$
with $A>0$ small. At $t=0$ we have
$$
 \begin{aligned}
 M_3&\simeq A R^{3/2},\qquad
 \|(I-J_R)q^{\rm in}\|_\infty\simeq A,\\
 \|(f_R)_{\rm sp}(0)\|_2
 &=\|\partial_x(J_R^2-I)J_RF_1\|_2
 \simeq A R^{-1/2}\simeq R^{-2}M_3 .
 \end{aligned}                                                    \tag{R3}
$$
One can take $A=cR^{-3/2}$ to fix the high norm up to constants.
This rules out the two-dimensional $R^{-2}$ in (R1), a better
uniform residual power, and use of exact graph estimates on the
cutoff system. Taking instead $A=c R^{1/2-\gamma}$ gives
$\|q^{\rm in}\|_{H^{1+\gamma}}\simeq c$ and $M_3\simeq cR^{2-\gamma}$.
At equality divide $A$ also by $\sqrt{1+\log R}$ for weighted data.
The restart norm can therefore grow without bound in the respective
small classes. On the exact initial trace $U(q)\simeq RA$
and $B^2\simeq RA^2$ by finite overlap for dyadic $R$.
Consequently $\int_K U(q)\lesssim\mathcal I(K)$ for every
short $K$ fails by continuity at zero.

For $d=v_R-v_{R'}$ use the uncut principal part
$\mathsf A^i(v_R)\partial_i d$. The difference of coefficients
times $\partial_i v_{R'}$ costs $C U(v_{R'})\|d\|_2$ in $L^2$.
The derivative of $(\langle d,\mathsf S(v_R)d\rangle+\varepsilon^2)^{1/2}$
is bounded in absolute value by
$C(U(v_R)+U(v_{R'}))\|d\|_2+C\|f_R-f_{R'}\|_2$.
Integrate, apply Gronwall and send $\varepsilon$ to zero.
This proves the second bound in (L9.3), including its initial term.

There is a further gain for common data. Put $r'=\min(R,R')$,
$P=\chi(2D_x/r')$, $W=J_Rv_R-J_{R'}v_{R'}$, $z=Pd=PW$.
Then $z(0)=0$ and
$$
 \partial_tz-\mathsf A^i(v_R)\partial_i z
   =[P,\mathsf A^i(v_R)]\partial_i W
     +P((\mathsf A^i(v_R)-\mathsf A^i(v_{R'}))\partial_iJ_{R'}v_{R'}).
$$
Integrate by parts in the kernel of the first term. For kernel
$K_P$ the cost is
$C(\|K_P\|_1+\||x|\partial_x K_P\|_1)U(v_R)\|W\|_2$.
The second term costs $C U(v_{R'})\|d\|_2$. Both $W-z$ and
$d-z$ are bounded in $L^2$ by $C_m(r')^{-m}\|q^{\rm in}\|_{H^m}$
from support above $r'/2$. The same energy for $z$ proves
$$
 \|d\|_{C(I_*,L^2)}\lesssim_m(r')^{-m}\|q^{\rm in}\|_{H^m}
 \qquad (m=1,2,\ldots).                                           \tag{R4}
$$
The full residual in (R3) is consistent with (R4).

Uniform higher bounds and interpolation give a common strong limit
in every $C(I_*,H^k)$ for smooth traces. The integral equation
with residual passes in $L^2$ and implies (G2) of [L0-01](L0-01-geometry.md).
The product rule then gives all time derivatives up to both faces.
Thus $F=F_0+\int_0^t q_{\rm t}\,ds$ satisfies $dF=q$ by the lower
rows. The first row gives $H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$.
Conjugating the inverse back yields the original divergence equation.
The same difference energy with zero residuals gives uniqueness in
$C_t H^\infty$ in the ball. For a competitor initially inside the ball
with equal data, equality up to its first exit precludes exit while
the constructed graph stays strictly inside. The height trace fixes
the additive constant. A local smooth version follows below.

**Check of [L9-01](L9-01-construction.md).** I also get the factor
$|p|+\|v\|_\infty$ in (C6). Each single coefficient derivative has
this gain by differentiating the inverse, and a product of two or
more positive orders leaves at least one factor $\|v\|_\infty$.
In its exact temporal tilt example, set $w=q_{\rm t}$,
$a=q_{\rm sp}$ and $\kappa=\ell_0$. The linear metric corrections
are $H^{00}+1=-2\kappa w+O(|q|^2)$ and
$H^{0i}=\kappa a_i+O(|q|^2)$. For the first derivative energy
the cubic part after integrating the transport divergence is
$$
 4\kappa\int \big(\partial_i w\,\partial_i a_j\,\partial_j w
                    -|\partial_x w|^2\operatorname{div}a\big)\,dx .
$$
The zeroth-order cubic part integrates to zero. On the stated
profiles $\partial_i a_j=\epsilon\delta_{ij}$ near the support
of $w=\epsilon h$, so the coefficient is
$-8\kappa\epsilon^3\|\partial_x h\|_2^2$. This excludes replacing
the growth coefficient by $C B^2$ for that coordinate energy.

## Restart and physical variables

Set $e=\|q^{\rm in}\|_{H^{1+\gamma}}$. Use either $2/3<\gamma\le3/4$
with $e$ small, or $\gamma=2/3$ with both $e$ and
$Z_{\rm in}=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jq^{\rm in}\|_2)_j\|_{\ell^6}$
small. The strict threshold and L7 constants can depend on the gap.
Apply [L7-04 (1), (7)–(8)](L7-04-result.md) on every existing
closed half interval from zero of length at most one, inside the
coefficient margin. For any subinterval $K$ of length $h>0$ this gives
$$
 H_\gamma+W_\gamma\lesssim e,\qquad
 \mathcal I(K)\lesssim h^{2\gamma-1}e^2+h Z_{\rm in}^6 ,
$$
omitting the last term in the strict case. Choose smallness for
$\sup|q|\le r/2$, $Q(P)\ge3Q_p/4$ and the hypotheses of
[L8-04 (2)](L8-04-result.md). Its order-three bound gives
$M_*=C M_3$ as an upper bound for the restart norm. At a purported
endpoint of distance at most one restart strictly within
$c_*/(2(1+M_*))$ of it. Uniqueness glues the two graphs through
an open overlap, extending past that endpoint. This uses a positive
radius for each fixed datum. On the resulting two closed halves,
L8 at each integer order gives (L9.4), with order zero using
the conserved coercive integral in [L1-01 (C10)](L1-01-current.md).
The constants there may be taken independent of
the strict gap after enforcing the thresholds. Higher regularity
uses $\gamma=3/4$ for smallness.

Write physical variables $(t,x)$ and normalized variables $(\tau,z)$.
The exact relations are
$$
 \begin{aligned}
 (\tau,z)&=(n_pt,D_p(x+\beta_p t)),\qquad
 df=C_p^T q(\tau,z),\\
 F_0&= f_0\circ D_p^{-1},\qquad
 F_1=n_p^{-1}(f_1-\beta_p\cdot\partial_x f_0)\circ D_p^{-1},\\
 \partial_t f&=n_p q_{\rm t}(\tau,z)+\beta_p\cdot\partial_x f .
 \end{aligned}                                                    \tag{R5}
$$
Here $dz=\det D_p\,dx$, $d\tau=n_p\,dt$ and $0<c\le n_p\le1$.
The common physical interval is $|t|\le1/n_p$.
On each slice the Fourier variables differ by $D_p^T$ and a
translation contributes a phase of modulus one. The matrices
and inverses are uniformly bounded, so each projected annulus
meets at most a fixed number of neighboring indices, including
the ball at bounded indices. This transfers the Sobolev,
block-supremum and weighted trace norms with uniform constants.
For $F_0\in L^2$, $\|F(\tau)\|_2\le\|F_0\|_2+C|\tau|\|q^{\rm in}\|_2$.
The physical analogue uses $f_0,df(0)$. The ball of the height
requires the initial height information, already for a nonzero
constant.

## A uniform comparison on one plane

Work again in normalized $(t,x)$ on either half from zero. Fix two
smooth compatible traces with the same $p$, both small as above
with thresholds decreased also for M0-09. The straight segment
of traces satisfies the same bounds by convexity. For $\theta$
in $[0,1]$ write $q^\theta=dF^\theta$ for its exact smooth evolution.
All $H^3$ norms are bounded by a constant depending on the pair
by (L9.4). For an increment $\delta$ inside this segment put
$q=q^\theta$, $h=q^{\theta+\delta}-q$, $v=F^{\theta+\delta}-F^\theta$.
Thus $dv=h$. With $a=a_q$ and
$\mathcal P(w)=a_w C_p m^{-1}(p+C_p^Tw)$ put
$$
 \mathcal R(q,h)=\mathcal P(q+h)-\mathcal P(q)-aH_q h .
$$
Indeed $\mathcal P'(q)=a H_q$ by the rank-one inverse formula.
Write $\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$
with both indices raised by $H_q$. The normal component of
vertical translation is $a$. By (G1) and differentiating the
constant vertical vector,
$\partial_\alpha a=-\Theta_{\alpha\beta}U_q^\beta$ and
$\mathbf D_\alpha U_q^\beta=a\Theta_\alpha{}^\beta$.
Codazzi and minimality imply $(\square_{\mathbf g}+\mathcal V)a=0$.
Since $\sqrt{Q_p}\,\varrho_q a=1$, the conjugation has coefficient one,
$$
 \begin{aligned}
 (\square_{\mathbf g}+\mathcal V)(a v)
 &=\frac{1}{a\varrho_q}
     \partial_\alpha(\varrho_q a^2 H_q^{\alpha\beta}\partial_\beta v)\\
 &=\partial_\alpha(aH_q^{\alpha\beta}h_\beta)
 =-\partial_\alpha\mathcal R^\alpha(q,h).
 \end{aligned}                                                    \tag{R6}
$$
The last identity uses both exact divergence equations.

Choose the additive constant of $v$ to have $v(0)\in L^6$.
Indeed Fourier inversion of the gradient by
$-i\xi\cdot\widehat{h_{\rm sp}}/|\xi|^2$ at zero time, truncated
away from zero and infinity, gives a Cauchy sequence in $L^6$
by the slice inequality after [M0-09 (2)](M0-09-result.md).
The gradients converge in $L^2$ by zero curl. The result differs
from the original smooth potential by one constant. Integrating
$h_{\rm t}$ keeps this representative on every slice. Equations
(G2)–(G3) give $\|da\|_3\lesssim E$ for
$E=\sup_t\|q\|_{H^{1+\gamma}}$. Hence
$$
 \|v\,da\|_2\lesssim E\|h_{\rm sp}\|_2,\qquad
 \|d(av)\|_2\simeq\|h\|_2
$$
for small $E$, with both space and time components.

I get [L9-02 (4)](L9-02-comparison.md) using only the pair's
$H^3$ bounds. Subtract (G2) with principal coefficient $\mathsf A^i(q)$.
The source $(\mathsf A^i(q+h)-\mathsf A^i(q))\partial_i(q+h)$
costs $C_{\rm pair}\|h\|_{H^2}$ in $H^2$. Here $H^2$ is an
algebra by $H^2\subset L^\infty$, $\partial_x H^2\subset L^4$,
the latter by $L^2,L^6$ interpolation. For the coefficient
difference use its integral derivative along the short chord,
subtracting the constant coefficient from that derivative when
taking an $H^2$ norm. Two spatial derivatives of $\mathsf A^i(q)$
are bounded in $L^3$ from $H^3$ by the product rule. Thus
the commutator with two derivatives uses $L^3L^6\to L^2$ for
this term and $L^\infty L^2\to L^2$ for one derivative on the
coefficient. The symmetric energy and the solved equation give
$$
 \sup_t(\|h(t)\|_{H^2}+\|\partial_t h(t)\|_2)
 \le C_{\rm pair}|\delta| .
$$
With $\partial=(\partial_t,\partial_x)$ the full Taylor bound is
$|\partial\mathcal R|\lesssim|h||\partial h|+|h|^2|\partial q|$,
so $\|\partial\mathcal R\|_{L^1_tL^2_x}\le C_{\rm pair}\delta^2$.
The constants here are uniform in the segment and mesh for this
pair. The smooth bounds also give $\mathcal V av\in L^1_tL^2_x$
from $\mathcal V\in L^\infty_tL^3_x$ and $v\in L^\infty_tL^6_x$.
Thus all finiteness and mass hypotheses of M0-09 hold.

Apply (4) of that estimate to (R6) on each half. With
$D=\|q^1(0)-q^0(0)\|_2$ this gives
$\sup_t\|h(t)\|_2\le C|\delta|D+C_{\rm pair}\delta^2$.
Sum over equal steps $\delta=1/M$, then send $M\to\infty$ to get
$$
 \sup_{|t|\le1}\|q^1(t)-q^0(t)\|_2\le C D .                      \tag{R7}
$$
Only the first constant survives. The argument requires neither
differentiability of the solution map nor an integrable Lipschitz
bound uniform over the class.

## An exact test of the Taylor cost

Take $p=(0,p_1,0,0)$ with $p_1\ne0$. Compare the plane $q=0$
to the exact solution with trace $h(0)=(A g_*,0)$, $F_0=0$,
now using $g_*\in C_c^\infty$ with $g_*\partial_1g_*\ne0$
somewhere and $A>0$ small. Put $w=A g_*$. On this slice
the spatial metric is $I_3$ and the cross terms are $w\ell_i$
with $\ell_1=p_1/\sqrt{1+p_1^2}$. Thus $H_h^{0i}=-H_h^{00}w\ell_i$
and (G2) gives $\partial_t h_{\rm t}=2w\ell_i\partial_iw$.
With the convention in (R6), $a_0=Q_p^{-1/2}$ and $H_0=m^{-1}$,
$$
 \partial_\alpha\mathcal R^\alpha(0,h)(0)
 =-a_0 m^{\alpha\beta}\partial_\alpha h_\beta(0)
 =2a_0 A^2 g_*\,\ell_i\partial_i g_* .                            \tag{R8}
$$
The Jacobi source is the negative of this divergence.

On a fixed short interval (L9.1) gives $O(A)$ for $h$ in
every fixed spatial Sobolev order. By (G2) the same holds for
the first two time derivatives using two more orders. Hence
$\|\partial_t\partial_\alpha\mathcal R^\alpha\|_2\lesssim A^2$
by the product rule at $q=0$. Equation (R8) retains $L^2$ size
at least $c A^2$ on $[0,c']$ for $c'>0$ independent of $A$.

Dilate to $R^{-1}F(Rt,Rx)$, $h_R=h(Rt,Rx)$, with $R\ge2$
dyadic. The equation and margin are preserved. Choose
$A=\epsilon R^{1/2-\gamma}$ in the strict class, dividing also
by $\sqrt{1+\log R}$ at equality. The small slope trace follows
by Fourier scaling. At equality the weighted square sum is
at most $C A^2 R^{1/3}(1+\log R)$ since
$\log(2+R|\xi|)\le\log R+\log(2+|\xi|)$ on the fixed profile.
The weighted $\ell^6$ norm is bounded by the weighted $\ell^2$
norm. Smooth uniqueness identifies the scaled graph with the common
solution on this piece. One derivative and the two Jacobians give
$$
 \|\partial_\alpha\mathcal R^\alpha(0,h_R)\|_{L^1([0,c'/R],L^2)}
      \gtrsim A^2 R^{-3/2},\qquad
 \|h_R(0)\|_2^2\simeq A^2 R^{-3}.                                 \tag{R9}
$$
A Taylor cost of $C\|h_R(0)\|_2^2$ uniform over the small class
therefore fails. This test concerns quadratic dependence on the
$L^2$ distance. The mesh limit in (R7) uses quadratic dependence
on the step size for each fixed smooth pair.

## Real slope order and frequency summation

The first unsupported shortcut would be to interpolate two integer
bounds on a single solution. A unit low input and high input of
$L^2$ size $2^{-ja}$ at $2^j$, $0<a<m$, have $H^a$ norm of
order one. The geometric mean
$\|q^{\rm in}\|_2^{1-a/m}\|q^{\rm in}\|_{H^m}^{a/m}$ grows
as $2^{ja(1-a/m)}$. The ratio survives any common small factor,
with both inputs supported in the velocity component.

For each $j\ge1$ take the exact solution $q^{[j]}$ from the
trace $\mathsf S_j q^{\rm in}$. Compatibility holds by spatial
convolution, legitimate also for height of at most linear growth.
The multiplier preserves the required smallness after one fixed
reduction of threshold, including the weighted norm. In
$P_j(q-q^{[j]})$ use (R7), and in $P_j q^{[j]}$ use (L9.4)
at an integer $m>a$. Writing $d_l=\mu_l^a\|P_l q^{\rm in}\|_2$,
I get by telescoping on the **input**
$$
 \mu_j^a\sup_{[-1,1]}\|P_j q\|_2\lesssim_m
   \sum_{l>j}2^{-a(l-j)}d_l+
   \sum_{l\le j}2^{-(m-a)(j-l)}d_l .                              \tag{R10}
$$
The ball uses (L9.4) at zero and
$\|q^{\rm in}\|_2\le\sum_l2^{-al}d_l$. Young gives
$\|q\|_{X_a}\lesssim_a\|q^{\rm in}\|_{H^a}$ for every $a>0$
without exchanging supremum and sum. At $a=0$ the high tail
here loses geometric decay. On positive orders the corresponding
height bound is
$\|F\|_{X_{1+a}}\lesssim_a\|P_0F_0\|_2+\|q^{\rm in}\|_{H^a}$
when $F_0\in L^2$, by annular gradient inversion and time
integration on the ball.

## Comparing different planes on shrinking balls

I checked the two radii and both signs of time in
[L9-02 (3)](L9-02-comparison.md). Fix any physical center,
$s,t\in[-1,1]$, $d=|t-s|<R$.
For $W=\phi^1-\phi^0$, the exact equations give
$\square_{\mathbf g_0}W=(\mathbf g_0^{-1}-\mathbf g_1^{-1})
^{\alpha\beta}\partial_{\alpha\beta}\phi^1$ by harmonicity.
The right side costs $C_{\rm cone}|d_XW|$ by the inverse
difference on any compact cone with two $C^2$ timelike graphs.
Use the stress $S$ of $d_XW$ in $\mathbf g_0$ and the multiplier
$T=-n\mathbf g_0^{-1}dt$. In the orthonormal frame of $T$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta T^\beta$ has energy
$((TW)^2+|\nabla W|_g^2)/2$ dominating spatial size
$|TW||\nabla W|_g$. Thus $\mathfrak j$ is causal or zero for
$\mathbf g_0$ and therefore for $m=\mathbf g_0-d\phi^0\otimes d\phi^0$.
At $s\pm\tau$ the moving face energy on $B_{R-\tau}$ is
$\int\sqrt{Q(d\phi^0)}\mathfrak j^0 dx=\int S(T,T)d\mu_g$.
The Euclidean boundary contribution to its derivative is
$$
 -\sqrt{Q(d\phi^0)}
   (\mathfrak j^0\pm\omega\cdot\mathfrak j^{\rm sp})\le0
$$
per unit area for outward $\omega$. The interior divergence
uses [L1-01 (C1)](L1-01-current.md) and costs at most a
cone-dependent multiple of the energy. This proves agreement
of slopes throughout if the slopes match on the base. It gives
smooth uniqueness even for a competitor without decay. A
uniform estimate for unequal slopes needs a further argument.

At time $s$ both physical perturbations still have small trace
norms by (R5) and [L7-04 (8)](L7-04-result.md). At equality the
exponential envelope in the proof of (8) controls the weighted
$\ell^6$ norm by Young, since the ratio of polynomial weights
is at most $\sqrt{1+|j-l|}$. Take the original thresholds small
enough for all such restarts on the enlarged family $Q_p\ge q_1/2$.
If $|p^1-p^0|\ge\delta_*$ for fixed small $\delta_*>0$, choose
the two perturbation suprema below $\delta_*/4$. The difference
of slopes is then comparable to $|p^1-p^0|$ on both slices.
The desired comparison follows by volume. Interpolation without
this split could leave the timelike set, as the midpoint of
$(2,2,0,0)$ and $(2,-2,0,0)$ shows.

For nearer planes, $\delta_*$ can be fixed by uniform continuity
of $Q$ so the full segment stays in the enlarged family.
Interpolate physical traces including the affine terms before
normalizing each graph. Convexity preserves smallness of the
physical perturbations. First take $d\le1$.

For $V=W(s)-\operatorname{avg}_{B_R}W(s)$, $w=\partial_tW(s)$,
extend $V$ by radial reflection $r\mapsto2R-r$ out to $3R/2$
and cut it off there. The reflection has bounded derivative and
inverse Jacobian on this shell. The cutoff derivative costs
$C R^{-1}\|V\|_{L^2(B_R)}\lesssim\|\partial_x V\|_{L^2(B_R)}$.
For the last inequality average the squared difference along
segments in the ball, changing either endpoint to the intermediate
point on its half of the segment with Jacobian at least $1/8$.
Smooth across the boundary using actual data in a thin exterior
collar and blending into the reflection over width $\varepsilon$.
The difference there is $O_{V,R}(\varepsilon)$, offsetting the
cutoff derivative, and the collar volume tends to zero. The
velocity needs only a smooth cutoff equal to one on the ball
and vanishing outside the collar. The resulting smooth compact
extension $(V_*,w_*)$ agrees on the ball and satisfies
$$
 \|(\partial_x V_*,w_*)\|_2
 \lesssim\|d_X W(s)\|_{L^2(B_R)}+o_{\varepsilon\to0}(1).
$$
For each fixed collar choose the mesh sufficiently fine for
$(V_*,w_*)/M$ to fit into the reserved margin at every step.
Compare the exact graph at each mesh point with its perturbation
by this increment on the same plane via (R7). On the initial
ball the new trace equals the next interpolated trace up to a
constant. Local agreement transfers the bound to that next graph
on $B_{R-d}$. Summing the $M$ steps and then sending the collar
width to zero gives
$$
 \|d_X W(t)\|_{L^2(B_{R-d})}
 \lesssim\|d_X W(s)\|_{L^2(B_R)} .                                \tag{R11}
$$
At $1<d\le2$ use two steps shrinking the radius by each elapsed
time. The final ball is contained in all intermediate balls, so
integration also gives the height increment in L9-02 (3). No
bound on an exterior affine difference in global $L^2$ has entered.

## L10 test outside this review

The first missing comparison for an arbitrary rough competitor
is its agreement with the limit of smooth evolutions. Here is an
unaudited test in normalized coordinates. For fixed $0<t\le1$
let $\mathcal U(\tau)$ be the smooth exact slope flow. Take
a path of compatible traces $z\in C^1([0,t],H^\infty)$ uniformly
small with room for restart in the chosen L9 class. Put
$$
 f(s)=\partial_s z-\mathsf A^i(z)\partial_i z,\qquad
 Y(s)=\mathcal U(t-s)z(s).
$$
Try the following estimate using (R7) once on each remaining
interval, always with the same final time,
$$
 \limsup_{\delta\to0}\frac{\|Y(s+\delta)-Y(s)\|_2}{|\delta|}
 \ \stackrel{?}{\le}\ C\limsup_{\delta\to0}
 \frac{\|z(s+\delta)-\mathcal U(\delta)z(s)\|_2}{|\delta|}
 = C\|f(s)\|_2 .
$$
Check both signs and one-sided endpoints by smooth uniqueness.
Test integration with an arbitrarily small strict linear barrier
for $\|Y(s)-Y(0)\|_2-C\int_0^s\|f\|_2$. Iterating a comparison
constant at each small step would cost an exponential in the
number of steps.

For a compatible rough divergence solution $q\in C_tH^{1+\gamma}$
test $z=\mathsf S_j q$ with $j\to\infty$. First recover
$\partial_t q\in C_tL^2$ from the time derivative of the time
flux by divergence and of the spatial components by curl.
The pointwise map $v\mapsto(\mathcal P^0(v),v_{\rm sp})$
has first diagonal entry $a_v H_v^{00}$ bounded away from zero.
Check its inverse on the coefficient ball by difference quotients
in $L^2$ and continuity in $L^\infty$. Then test
$$
 \|\mathsf S_j(\mathsf A^i(q)\partial_i q)
       -\mathsf A^i(\mathsf S_j q)\partial_i\mathsf S_j q\|_{C_tL^2}
 \longrightarrow 0 .
$$
At equality this proposal needs control of the weighted trace
on every comparison slice. Establishing the rough class and
localizing it require separate checks.

## Scope and versions

I derived the cutoff estimates, finite increment mechanism and
ball comparison before reading the L9 drafts. I checked the
independent construction through (C11), including the temporal
tilt example, and the comparison through (8), including the
reflected extension. My verdicts support L9.1–4 and L9-02 (1)–(3)
under their respective hypotheses. At $8/3$ each comparison
using L7 retains the separate weight. The unweighted mass question
and the Cauchy theory for general rough traces remain outside
these smooth estimates.

No external theorem on the Cauchy problem enters. The versions
are SHA-256 prefixes.

| File | Locator | Version |
|---|---|---|
| [Card](L9.md) | Setting, A–C | 85F5DAB69D4A |
| [Conventions](../notes/notation.md) | Plane chart, signs, spatial blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Graph, slice, and curvature | CC6E497A2751 |
| [Frame](L0-01-geometry.md) | (G1)–(G3) | C4F7A45D3F07 |
| [Current](L1-01-current.md) | (C1)–(C4), (C10) | 5E965E162F25 |
| [Mass](L7-04-result.md) | (1), (7)–(8), strict improvement | 8BC8E2A85622 |
| [Higher energies](L8-04-result.md) | (1)–(2), (7)–(8), (17)–(18), conditional continuation | 0100205AC34C |
| [Jacobi forcing](M0-09-result.md) | (1)–(4), conjugation and slice inequality | 7400816B4E6F |
| [Construction](L9-01-construction.md) | (C1)–(C11), tilt test, physical transfer | 97745D9A1C3D |
| [Comparison](L9-02-comparison.md) | (1)–(8), shrinking balls and smooth extension | 1EE5B2996E5D |
| [Parent comparison](../../tex/evolution.tex) | ev:initial, ev:system, ev:regularized, ev:regenergy, ev:regestimate, ev:diffenergy | 8E3D0C10B86B |
| [Two-dimensional comparison](../../tms-2d/tex/smoothgraphs.tex) | eq:sgsystem, eq:sgidentity, eq:sgouter, eq:sglocal, eq:sgconstraint, eq:sgresidual, eq:sgdifference, eq:sgrate, eq:sglimit, eq:sgunique, eq:sgrestart, eq:sgheight | A222C90CA195 |
