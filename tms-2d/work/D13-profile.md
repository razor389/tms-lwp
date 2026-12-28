# D13d · Recovery with one fixed profile

22 December 2026 · [Short intervals](D13-recovery.md) · [Differentiation](D08-current.md) · [Thin averages](D12-averages.md)

## 1. Two inputs to the same estimate

There is another way to recover the spatial output. Keep the
time thickness a fixed small fraction of $r$. The equations
control variation over this time at the **output** frequency.
We give the argument for both the graph columns and general
one-forms. D13e will use the second case to give an independent
proof of the required one-form estimate.

On a smooth graph let $I$ satisfy the hypotheses of D10a (1)
and write $E=\sup_I\|q\|_{H^{4/3}}$ or any sufficiently small
upper bound. Let $Z\subset I$ be a closed interval,
$r=\lambda^{-1}\le c_*|Z|$. Use both halves $Z^\iota$ of
$Z$, with signs as in D13b. Let $Q_\lambda$ be a fixed smooth
annular output at scale $\lambda$. Use $\mathcal N$ of D13a.
We consider two choices of input $U$, a size $D$ and a
nonnegative function $f$ on $Z$.

**Coordinate case.** Take $U=G$ in coordinates, a one-form
locally $C^1$ up to the faces with finite $\mathcal E_Z(G)$
as in D10a. Set $D=\sup_Z\|G(t)\|_2$ and
$f(t)=\|\mathcal LG(t)\|_2$. Write $v=e^T G$.

**Frame case.** Take $U=v=w_{\cdot b}$, a frame column of
the second form under D13a (3). Set $D=\mathfrak d_j$ on
the ambient interval $J$ as in D13a (4), $f(t)=B(t)^2D$.
Here $Z\subset I\subset J$.

In both cases for any bounded ball of radius $C_0r$ or
Schwartz majorant at scale $r$, we have, for $s\in Z$,
$$
 \int r^{-2}(1+|y-x|/r)^{-4}|U(s,y)|\,dy
                   \lesssim\lambda D . \tag{1}
$$
The box version replaces the decaying factor by the indicator
of the ball about $x$. For $G$ use the $L^2$ kernel norm.
For $w$ use the $L^1$ kernel norm on $w^{[j]}$ and the $L^2$
norm on its remainder by D13a (8). The same bound holds after
bounded matrix multiplications and for the full array of $w$.

As in D12b §1 choose a smooth even nonnegative spatial unit
mass $\psi_0$ supported in $|z|<1/4$, with $|z\cdot\zeta|\le1/2$
on its support for the rescaled output annulus. For
$\psi=-\Delta\psi_0$, $P_r^\psi U=\int\psi(z)U(t,x+rz)\,dz$
has symbol $m_\psi(r\xi)$ with
$m_\psi(\zeta)\ge|\zeta|^2\cos(1/2)$ there by D12c §1.
Fix $0<\eta<1/16$. Let $k$ be a nonnegative smooth unit
mass supported in $(1,2)$. Define
$$
 K_\iota(\vartheta)=\eta^{-1}k(\iota\vartheta^0/\eta)
                  \psi(\vartheta_{\rm sp}),\qquad
 G_\iota^*=(\mathcal T[K_\iota]v_a)e^a .
$$
Use D13b §1 with input times in $Z$. The normalizing bump
is the same profile with $\psi_0$ in place of $\psi$.
Fix $\eta$ sufficiently small,
then $E$ sufficiently small depending on $\eta$. We claim
$$
 \mathcal N_Z(Q_\lambda U)
 \lesssim \sum_{\iota=\pm1}\mathcal N_{Z^\iota}(Q_\lambda G_\iota^*)
         + E\lambda^{-1/6}D+\int_Z f . \tag{2}
$$
This estimate uses neither the frozen disk formula nor any
spacetime estimate for $G$.

## 2. Variation of the projected input

Write the equations of $U$ in the form
$$
 \partial_\mu(M^\mu U)=S .
$$
For coordinates let $M^\mu U$ have divergence row
$\varrho H_q^{\mu\beta}U_\beta$ and curl rows
$\delta_\alpha^\mu U_\beta-\delta_\beta^\mu U_\alpha$.
Then $S=(\varrho\mathbf D^\alpha G_\alpha,dG)$.
For frame entries set
$$
 \mathsf P(\zeta)v=(m^{ca}\zeta_c v_a,\zeta_c v_a-\zeta_a v_c),
 \qquad M^\mu=\varrho\mathsf P(e^T dx^\mu).
$$
By the product rule and D11b (1),
$$
 S=\varrho\big(\mathcal S+\mathsf P(d_e)w_{\cdot b}\big),
 \quad (d_e)_c=\operatorname{div}_{\mathbf g}e_c,\qquad
 |S|\lesssim B^2 |w| .
$$
Here the full frame array occurs on the right. Thus in
both cases $\|Q_\lambda S(s)\|_\infty\lesssim_Q\lambda f(s)$
by the spatial kernel bound or (1).
All $M^\mu$ are bounded, with spacetime $C^{1/3}$ seminorm
at most $CE$ by D08a §5. In both systems $M^0$ has a
uniformly bounded left inverse. The divergence and the two
$0i$ curl rows give $\operatorname{diag}(-1,1,1)$ at
zero perturbation.

For $V_\lambda=Q_\lambda U$, $t,t'\in Z$, $|t'-t|\le r$,
put $L=[t,t']_*$ in increasing order. Then
$$
\begin{aligned}
 \|V_\lambda(t')-V_\lambda(t)\|_\infty
 &\lesssim_Q \lambda |L|\sup_L\|V_\lambda\|_\infty\\
 &\quad+\lambda\left(E r^{1/3} D+\int_L f\right).
\end{aligned} \tag{3}
$$
To verify this, convolve the divergence system in space
and integrate from $t$ to $t'$. At each observation point
$P=(t,x)$ freeze the matrices to $M^\mu(P)$. Both endpoint
errors cost $CEr^{1/3}\lambda D$ by (1), since for $s\in L$
$$
 |M^\mu(s,y)-M^\mu(P)|
       \lesssim Er^{1/3}(1+|y-x|/r)^{1/3}.
$$
In the spatial terms the derivative falls on the convolution
kernel. The additional $\lambda$ is paid by $|L|\le r$,
with rapid decay absorbing the displayed spatial weight.
The frozen terms are $M^0(P)(V_\lambda(t',x)-V_\lambda(t,x))$
and $\int_t^{t'} M^i(P)\partial_i V_\lambda(s,x)\,ds$.
Use the left inverse and Bernstein on $V_\lambda$.
This proves (3). The integrated formula follows also by
spatial truncation, since (1) controls the tails against
the Schwartz kernels and the coordinate source is in
$L^1_Z L^2_x$. Local continuity gives the endpoint values.
No derivative of the full coefficient matrices was estimated.

## 3. Commuting the output before undoing the tilt

Fix a sign. At $P=(t,x)$ put $A=\widehat e(P)$ and set
$$
 L_A U(P)=\int r^{-3}K_\iota(A^{-1}h/r)\,U(P+h)\,dh .
$$
Here $A$ varies with the center. For $E$ small compared to
$\eta$, the supports of $L_A$ and the graph kernel have
$|\tau|\le3\eta r$, $|z|\le C_0r$, $t+\tau\in Z$ by
D08b §5 or D12a §4. In the coordinate case let $C(P)=
\varrho(P)^{-1}I_3$. In the frame case let
$C(P)=\varrho(P)^{-1}e(P)^T$. We have
$$
 \|C G_\iota^*(t)-L_A U(t)\|_\infty
       \lesssim_\eta E r^{1/3}\lambda D . \tag{4}
$$
In fact the kernels relative to $dh$ differ by at most
$C_\eta E r^{1/3}\mathcal B_r(h)$.
The chord argument differs from $A^{-1}h/r$ by
$O(E r^{1/3})$ by D08b (5), (7). The ratio
$\varrho(P+h)/\varrho(P)$ and, in coordinates, the conversion
$e(P)^{-T}e(P+h)^T$ have errors of the same size from their
constant values. The subtracted mass costs $C_\eta E^2r^{2/3}$
by D08c (4), since $\int K_\iota=0$. Apply (1) at each
$t+\tau$, then integrate $r^{-1}d\tau$. This gives (4).

Write $\widetilde Q_\lambda=R_\lambda Q_\lambda$ with
$R_\lambda$ the smooth annular inverse of $m_\psi$ on
the output support. For the commutator with $L_A$, the
two profiles at centers $x-z'$ and $x$ differ by at most
$C_\eta E|z'|^{1/3}$ on the common bounding box. Estimate
the input by (1) at the shifted center. The absolute
$1/3$ moment of the outer kernel is $O(r^{1/3})$, giving
$$
 \|[\widetilde Q_\lambda,L_A]U(t)\|_\infty
       \lesssim_\eta E r^{1/3}\lambda D .
$$
Also $\sup_{Z^\iota}\|G_\iota^*\|_2\lesssim_\eta D$
by D08c (9) for the slice bound in coordinates and by
D13b (1) in the frame case. Therefore
$[\widetilde Q_\lambda,C]G_\iota^*$ satisfies the same
bound by the $L^2$ kernel moment of D13a (9).

Now replace $A$ by $I_3$ in $L_A\widetilde Q_\lambda U$.
This change costs only
$$
 C_\eta E\sup_{s\in Z,\ |s-t|\le r}\|V_\lambda(s)\|_\infty
$$
by $|A-I_3|\lesssim E$ and the bounded $L^1$ kernel of
$R_\lambda$. The use of the projected input at this step
is essential. Changing the profile earlier with (1) alone
could cost $C_\eta E\lambda^{1/6}D$ in the grid norm.
The resulting flat expression is precisely
$\int k(s)V_\lambda(t+\iota\eta r s)\,ds$.
By (3), for $L_t=Z\cap[t-r,t+r]$,
$$
\begin{aligned}
 \|V_\lambda(t)\|_\infty
 &\le C\|Q_\lambda G_\iota^*(t)\|_\infty
      +(C\eta+C_\eta E)\sup_{L_t}\|V_\lambda\|_\infty\\
 &\quad+C_\eta E r^{1/3}\lambda D+
                             C\lambda\int_{L_t} f .
\end{aligned} \tag{5}
$$
Here the coefficient of $\eta$ uses only (3) and $\int k=1$.

## 4. Absorption on the input interval

For $t\in C_k$, $L_t$ lies in the union of $C_k$ and its
two neighbors. The fourth power sum of the enlarged suprema
costs at most three times the original sum. The integrals
of $f$ on the enlarged cells have $\ell^4$ norm bounded
by their $\ell^1$ norm, at most $3\int_Z f$. Each $t$ in
$Z$ can use its own half in (5). Sum in the grid and divide
by $\lambda$. The constant error costs
$C_\eta Er^{1/3}(2+\lambda|Z|)^{1/4}D
 \lesssim C_\eta E\lambda^{-1/6}D$.
Take $\eta$ sufficiently small, then $E$ sufficiently small
so $3^{1/4}(C\eta+C_\eta E)<1/2$ on $\mathcal N_Z(V_\lambda)$.
This norm is finite by smoothness or the slice bound.
Absorption proves (2) on $Z$ before any subsequent partition.
