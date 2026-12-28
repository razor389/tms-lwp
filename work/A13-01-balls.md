# A13-01 · Comparison on intersecting balls

21 December 2026 · [Card](A13.md) · [Charts](A13-01-charts.md) · [Result](A13-01.md)

Work entirely in the normalized graph variables $(\tau,z)$ of
one cell. We first prove (A13) without assuming any global
patching. Use $s=7/4$, $\mathcal H^l=H^{l+1}\times H^l$,
$r[F]=(F_1,\partial_z F_0)$ and $e(F)=\|r[F]\|_{H^s}$.
The only flow inputs are [A10 (2), (4)](A10-01.md) and
[A11 (1)](A11-01.md).

## One choice of constants

Fix the compact plane bounds $|p|\le A_1$, $Q_p\ge q_1>0$
and let $\delta$ be the A10 open threshold on $e$. Use
$\Phi=c+p_0\tau+p_{\rm sp}\cdot z+f$, $c\in\mathbb R$,
with perturbation data $F$. Write $D_f(a)=(f,\partial_\tau f)(a)$.
There are constants $K,C_s\ge1$ such that for
$\|F\|_{\mathcal H^s}\le\epsilon<\delta$,
$$
 \sup_{|a|\le1}\|D_f(a)\|_{\mathcal H^s}\le K\epsilon,\qquad
 \sup_{|a|\le1}\|df(a)\|_\infty\le C_sK\epsilon .
 \tag{B1}
$$
Use $e(F)\le\|F\|_{\mathcal H^s}$ with the Bessel norms,
the positive slope bound in $X_s$, the height $L^2$ bound
in A10 (2), and spatial embedding for both height and slope. The exterior constant is
never in $D_f$.

For A10 (4) the positive norm on each face, fixed at either
plane $p$, has integrand for the **squared** norm of a covector $H$
in $dz$ given by
$$
 n_p^{-2}|H_0-\beta_p\cdot H_{\rm sp}|^2+
       (I+p_{\rm sp}p_{\rm sp}^{\,t})^{-1}(H_{\rm sp},H_{\rm sp}),
 \quad n_p^2=\frac{Q_p}{1+|p_{\rm sp}|^2},\quad
 \beta_p=\frac{p_0p_{\rm sp}}{1+|p_{\rm sp}|^2}.
$$
This is $|C_p^{-T}H|^2$ by the triangular matrix in
[A9 (1)](A9-01.md). It is uniformly equivalent to the positive
component sum. We use the resulting constant $C_0$ in
$L^2(dz)$, uniformly for all A10 inputs on these plane bounds.

Fix real $\eta\in C_c^\infty(B_3)$ equal to one near
$\overline B_{5/2}$, where $B_j=B(0,j)$ in this chart. Let
$C_\eta\ge1$ be the fixed cutoff constant computed in (B4).
For any prescribed $0<b_*\le1$ take $d_0,\epsilon>0$ so that
$$
 (1+3C_\eta)d_0<\delta/2,\qquad
 K\epsilon\le d_0,\qquad C_sK\epsilon\le\min(b_*,d_0/4).
 \tag{B2}
$$
The constant in (B4) uses only the cutoff and $s$.
No higher Sobolev order enters this choice.

## Local comparison from any chart time

For two such graphs let $\Delta$ denote graph one minus graph
zero, including their exterior constants, and let $a,\tau\in[-1,1]$,
$h=|\tau-a|\le1$. For any Euclidean ball $B$ of radius greater
than $h$ let $B'$ be its concentric shrinkage by $h$. Put
$\Omega=B\cap B_3$, $U=B'\cap B_1$. Then
$$
 \boxed{\displaystyle
 \|d_{\tau,z}\Delta\Phi(\tau)\|_{L^2(U)}
    \le C_{\rm loc}\|d_{\tau,z}\Delta\Phi(a)\|_{L^2(\Omega)}.}
 \tag{B3}
$$
The case $a=0$ is (A13). Ignore empty $U$. Then $U\subset\Omega$
and $\Omega$ is open convex with positive volume. Both perturbation
states at $a$ are in the A10 ball by (B1)–(B2). In elapsed graph
time $b$ the plane has exterior constant $c+p_0 a$. The stored
velocity is the derivative in increasing time. By A11 (1) the
restarted solution agrees with the original up to $b=\tau-a$
for either sign.

If $|\Delta p|\ge d_0$, (B1)–(B2) give
$|\Delta p|/2\le|d\Delta\Phi|\le3|\Delta p|/2$ pointwise
at both times, so (B3) holds with constant three.
This comparison does not require a timelike line segment
between the planes.

Now let $|\Delta p|<d_0$. Write
$H=\Delta\Phi(a)$, $w=\partial_\tau\Delta\Phi(a)$,
$\bar H=|\Omega|^{-1}\int_\Omega H\,dz$, and put
$$
 E=(\eta(H-\bar H),\eta w),\qquad
 \|E\|_{\mathcal H^s}\le C_\eta(|\Delta p|+2K\epsilon).
 \tag{B4}
$$
Indeed $H=\Delta c+a\Delta p_0+\Delta p_{\rm sp}\cdot z+\Delta f(a)$
and $w=\Delta p_0+\partial_\tau\Delta f(a)$. Thus
$|\bar H-\Delta c-a\Delta p_0|\le 3|\Delta p|+2C_sK\epsilon$
by (B1) and the height embedding with the same $C_s$.
The norms of $\eta,z^b\eta$ are fixed. Multiplication by $\eta$
is bounded at orders $s,s+1$ by [A12 (D1)](A12-01-data.md).
This proves (B4) without any inverse volume in the constant.
In particular the auxiliary data satisfy
$$
 e(D_{f^0}(a)+E)\le K\epsilon+C_\eta(d_0+2K\epsilon)<\delta/2 .
$$

The bound in the weak comparison norm uses the exact input
ball. By the variance identity, segment integration and Jensen,
$$
 \begin{aligned}
 \int_\Omega |H-\bar H|^2
 &=\frac1{2|\Omega|}\iint_{\Omega^2}|H(z)-H(z')|^2\,dz\,dz'\\
 &\le \frac{\operatorname{diam}(\Omega)^2}{2|\Omega|}
 \int_0^1\iint_{\Omega^2}|\partial_z H((1-\theta)z+\theta z')|^2
                \,dz\,dz'\,d\theta\\
 &\le \operatorname{diam}(\Omega)^2
       \int_0^{1/2}(1-\theta)^{-3}d\theta
             \|\partial_z H\|_{L^2(\Omega)}^2
 \le54\|\partial_z H\|_{L^2(\Omega)}^2 .
 \end{aligned} \tag{B5}
$$
Indeed $H$ is $C^1$ in space. Exchange endpoints on the second
half, then change $z$ at fixed $z'$. The image lies in $\Omega$
by convexity, and the $z'$ integral cancels the volume.
The remaining integral is $3/2$ and the diameter is at most six.
Consequently
$$
 \begin{aligned}
 r[E]&=(\eta w,\eta\partial_z H+(H-\bar H)\partial_z\eta),\\
 \|r[E]\|_{L^2(B)}
 &\le(\|\eta\|_\infty+\sqrt{54}\|\partial_z\eta\|_\infty)
                 \|(w,\partial_z H)\|_{L^2(\Omega)} .
 \end{aligned} \tag{B6}
$$
The derivative on the cutoff is paid entirely on $\Omega$.

Let $\Phi^e$ be the A10 solution with plane $p^0$, exterior
constant $c^0+p_0^0a$ and the auxiliary data at elapsed time
zero. Use A10 (4) twice.

1. Comparing $\Phi^e$ with the restarted $\Phi^0$ on
   $B\to B'$ costs at most $C_0\|r[E]\|_{L^2(B)}$
   for the full slope difference at elapsed time $\tau-a$.
2. At elapsed time zero $\Phi^e$ has the data of the restarted
   $\Phi^1$ up to the height constant $-\bar H$ on $B_{5/2}$.
   This includes portions outside $B$. On
   $B_{5/2}\to B_{5/2-h}$ the initial slope difference is zero,
   so the final slopes agree throughout $B_1$.

Restrict the first bound to $U$ and use (B6). This proves (B3)
with the maximum of three and $C_0$ times the constant in (B6).
The auxiliary solution may depend on $B$. Its admissibility
and comparison constants are independent of the ball, either
constant height, higher norms and approximation parameters.
