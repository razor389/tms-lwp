# A11-01 · Time powers, hypotheses and the open set

21 December 2026 · [Restart](A11-01-restart.md) · [Momentum](A11-01-momentum.md) · [Result](A11-01.md)

Use $s=7/4$, the inhomogeneous Bessel norm and positive component
squares in $dx$. Write $\Delta_x$ for the flat spatial Laplacian.
For tests at $p=0$ take the A10 plane family with $q_1\le1$.

## A wave with shift

Let $a\in\mathbb R$, $c=(1+a^2)^{-1/2}$, $u=x^1-ct$ and
$\psi=a x^1+F(u)$ with a smooth profile. Put $w=a+F'$ and
assume $1+aw>0$. Then $v=-cF'$, $W=w e_1^{\rm flat}$ and
$$
 \sqrt Q=c(1+aw),\qquad \pi=-F'/(1+aw),\qquad
 \partial_t\pi=\partial_1(w/\sqrt Q)=\frac{F''}{c(1+aw)^2}.
$$
In (M4) the numerator becomes
$(1-c^2(F')^2+2c^2 F'w)F''=c^2(1+w^2)F''$.
Thus $\partial_t v=c^2 F''$. The shift is $vw/(1+w^2)$
in the first spatial direction. The inverse metric gives
$$
 \Theta=\frac{F''}{\sqrt Q}du^{\otimes2},\qquad
 L'=\mathbf g^{-1}du=\frac{c^{-1}\partial_t+\partial_1}{1+aw},
 \qquad b=\sqrt{1+w^2},\qquad L=bL'=T+N . \tag{E1}
$$
Indeed $L'u=0$ and $b^{-1}=-T(u)=nL'(t)$. This checks the
future affine branch and both mixed contributions to (M4).

## Sharp powers on a single small solution

Use $a=0$ in (E1), translate the centers to $y_j=2^{-j}e_1^{\rm flat}$
and set, for $j\ge1$,
$$
 \lambda_j=2^{j+7},\qquad A_j=\kappa j^{-2}\lambda_j^{-1/4},
 \qquad F_j(u)=A_j\lambda_j^{-1}\sin(\lambda_j u).
$$
Take a smooth cutoff $\chi$ equal to one on $B(0,5)$ supported
in $B(0,6)$. Form the global data at the zero plane by summing
$$
 D_j(x)=\chi(\lambda_j(x-y_j))
   \big(F_j(x^1-y_j^1),-F_j'(x^1-y_j^1)\big).
$$
The supports are disjoint inside $B_1$. By scaling the fixed
smooth profiles, $\|D_j\|_{\mathcal H^s}\lesssim
 A_j\lambda_j^{s-3/2}=\kappa j^{-2}$. Choose $\kappa>0$
small. A10 applies to the sum and to each term alone. They
agree initially on $B(y_j,5/\lambda_j)$, so A10 (4) gives
agreement on its shrinking cone. For the single smooth datum,
[A9](A9-01-cones.md) identifies the solution there with the
translated wave. This test of (M6) and (T9) needs no uniqueness
for arbitrary endpoint graphs.

Here $\pi$ denotes the circle constant. At $h_j=\pi/\lambda_j$
on $B(y_j,1/\lambda_j)$ write
$z=\lambda_j(x-y_j)$. Since $1+\pi<5$, the exact increasing-time
velocity $v$ of the sum satisfies
$$
 \begin{aligned}
 v(h_j)-v(0)&=2A_j\cos z^1,\qquad
 \partial_t v(0)=-\lambda_j A_j\sin z^1,\\
 \|v(h_j)-v(0)-h_j\partial_t v(0)\|_{L^2(B_1)}
    &\ge c_0 A_j\lambda_j^{-3/2}
        \simeq \kappa j^{-2} h_j^{7/4},\\
 \|v(h_j)-v(0)\|_{L^\infty(B_1)}
    &\ge 2 A_j \simeq \kappa j^{-2}h_j^{1/4}.
 \end{aligned} \tag{E2}
$$
Here $c_0$ is the positive $L^2$ norm of $2\cos z^1+\pi\sin z^1$
on the unit ball. No larger power holds even with a constant
depending on this trajectory. In particular $\partial_t v(0)$
cannot exist in $H^s$ by the uniform embedding. Taking only one
term at a time and dropping $j^{-2}$ excludes uniform little-oh
improvements on the small ball, even on smooth data.
These same individual inputs attain the scale in
[S4](A11-01-rescale.md) at time zero. With $\rho=\lambda_j^{-1}$
and center $y_j$ the rescaled velocity difference on the unit
ball is $A_j(1-\cos z^1)$, with $A_j=\kappa\rho^{1/4}$ in
this individual test.

In fact the derivative in (M5) can fail at every order above
$\mathcal H^{3/4}$. For $3/4<r<3/2$ take a smooth test $\zeta$
supported in $B_1$ with nonzero pairing against $\sin z^1$.
Then $\zeta(\lambda_j(x-y_j))$ has $H^{-r}$ norm at most
$C_r\lambda_j^{-3/2-r}$ by scaling and local integrability
of $|\xi|^{-2r}$. The absolute pairing with $\partial_t v(0)$
is a positive constant times $A_j\lambda_j^{-2}$. The ratio
grows as $\kappa j^{-2}\lambda_j^{r-3/4}$. All tests lie where
a fixed cutoff inside $B_1$ can be taken equal to one.
Higher orders are excluded by embedding.

## Two state paths testing the method

* In (L1) one cannot replace every time by almost every time.
  On $[0,d]$ let $C$ be the continuous Cantor staircase rescaled
  to that interval, increasing from zero to one. It is constant
  on the complementary intervals of total length $d$. At $p=0$
  put $E=(\kappa C\chi,0)$ with a smooth compact $\chi=1$ near
  $\overline B_L$. This path lies in the ball for small $\kappa$,
  has zero tangent error on $B_L$ a.e. in time, and violates
  (L2) with $g_0=0$ at $\tau=d$. It lacks the distributional
  height-velocity relation.
* Weak continuity at the top order alone does not justify
  smallness of the cutoff correction in (L5). For nonzero real
  smooth $\zeta$ supported compactly where $\chi=1$ set
  $f(t,x)=A t^{13/2}\zeta(x)\cos(x^1/t^2)$ for $t>0$,
  $f(0)=0$, $A>0$. As $t\downarrow0$,
  $$
   \|\partial_x f\|_{H^s}=O(A t),\qquad
   \|\partial_t f\|_{H^s}\longrightarrow
        \sqrt2 A\|x^1\zeta\|_2,\qquad
   \|\partial_t^2 f\|_2\simeq A t^{1/2}. \tag{E3}
  $$
  The leading terms of the time derivatives are
  $2A t^{7/2} x^1\zeta\sin(x^1/t^2)$ and
  $-4A t^{1/2}(x^1)^2\zeta\cos(x^1/t^2)$.
  In the $H^s$ norm the two Fourier translates at $\pm t^{-2}e_1$
  have negligible cross term by rapid decay. Dividing their
  norms by $t^{-2s}$ gives the unmodulated $L^2$ norms by
  dominated convergence. Thus the state is bounded and weakly
  continuous in $\mathcal H^s$ by its strong lower-order limit,
  and $C^1$ in $\mathcal H^0$ up to zero. Its pointwise slope
  tends to zero. For large fixed $A$ the correction relative to
  zero nevertheless exceeds $\delta$ for all small $t>0$.
  This path fails (M4) since $\|\partial_x df\|_2=O(A t^{3/2})$.
  The [rescaling proof](A11-01-rescale.md) avoids assuming
  small strong increments for bounded endpoint solutions.

## The open set need not be invariant

Even for $p=0$, (R1) cannot be invoked at arbitrary evolved
states from the same open slope ball. Take real nonzero
$U\in C_c^\infty(\mathbb R^3)$, $U_R(x)=U(x/R)$ and
$$
 D_a=(aU_R,aU_R),\qquad
 a_R=\delta/\|r[(U_R,U_R)]\|_{H^s}\simeq\delta R^{-3/2},
 \qquad a_R/2\le a<a_R .
$$
For the smooth solution set $E(t)=\|df(t)\|_{H^s}^2$. By spatial
integration by parts and (M4), with $y=x/R$ and $U_i=\partial_i U$,
$$
 \begin{aligned}
 \tfrac12 E'(0)
 &=\langle f_1,\partial_t^2 f(0)-\Delta_x f_0\rangle_{H^s}\\
 &=a^4 R\left\langle (1-R^{-2}\Delta_y)^s U,
  \frac{-U^2\Delta_y U+2U|\partial_y U|^2-R^{-2}U_iU_j U_{ij}}
       {1+a^2 R^{-2}|\partial_y U|^2}\right\rangle_{L^2_y} .
 \end{aligned} \tag{E4}
$$
As $R\to\infty$ the pairing tends uniformly in these $a$ to
$5\int U^2|\partial_y U|^2\,dy>0$. The first factor converges
by rapid Fourier decay and the second by compact support.
The integral is positive since $U^2$ is nonconstant.

Fix $R$ large. Then $E'(0)\ge c_R>0$ uniformly as $a\uparrow a_R$.
Also $\sup_I |E''|\le C_R$ uniformly. Indeed A10 (2) at $s+2$
controls $df$ in $H^{s+2}$ and its time derivative in $H^{s+1}$.
Write $r=df$ and differentiate $\partial_t r=H^i(p+r)\partial_i r$
once in time, with the smooth rational matrices of (M4). For
$B=H^i,DH^i$, two spatial differentiations on the bounded
slope range give
$$
 \|B(p+r)-B(p)\|_{H^2}
 \le C\big(\|r\|_{H^2}+\|\partial_x r\|_\infty\|\partial_x r\|_2\big).
$$
All terms are bounded by A10 (2) at $s+2$ and spatial embedding.
Keep the constants $B(p)$ separate. The two differentiated
products then have $H^s$ bounds. The algebra bound follows by putting the
Fourier weight on either factor and using the $L^1$ Fourier
embedding on the other. This bounds $\partial_t^2df$ in $H^s$.
Choose fixed small $t>0$ so $E(t)\ge E(0)+c_R t/2$, then
$a<a_R$ sufficiently close to $a_R$ to obtain $E(t)>\delta^2$.
At $p=0$ changing the sign of the velocity reflects the example
in time.

For any fixed nonzero admissible $p$ the same data give
$$
 \frac{E'(0)}{2a^2 R}\ \longrightarrow\
 \frac{p_0^2\|\partial_y U\|_2^2+
             \|p_{\rm sp}\cdot\partial_y U\|_2^2}{1+|p_{\rm sp}|^2}>0 .
$$
Indeed freeze the coefficients of $\mathcal A$ at $p$. The
constant mixed term pairs to zero by skew-adjointness of a
spatial derivative. The spatial part after subtracting $\Delta_x$
is $-(p_0^2\Delta_x+(p_{\rm sp}\cdot\partial_x)^2)/(1+|p_{\rm sp}|^2)$.
Coefficient changes are $O_p(a)$ against derivatives of size
$O_U(a/R)$ on the fixed rescaled support. In the normalized
pairing the error is $O_{p,U}(aR)=o(1)$. The same fixed-$R$
argument applies. This tests invariance of the specified domain
of the map. The smooth solutions exist throughout $I$.
