# D09f · A test on the second fundamental form itself

22 December 2026 · [Increment estimate](D09-increments.md) · [Tilted solution](D09-tests.md)

## 1. The question for graph columns

D09e tests a general one-form. In D02 the input has the
additional structure $w_a=\Theta(e_a,e_b)$. We test D09d (2)
with $b=1$, the fixed D02 profile $\psi=-\Delta\beta$,
where $\beta$ is an even nonnegative smooth unit mass bump
supported in $|y|<1/4$, and the disk profiles of D09a.
Use the graphs and scales of D09e §2 with $p=(0,p_1,0)$,
$p_1\ne0$, $u_*=p_1/\sqrt{1+p_1^2}$ and $a_0=Q_p^{-1/2}$.
We will choose $f$ in the same annulus so that
$$
 \|\mathcal R_j(0)\|_2\gtrsim\alpha^2,\qquad
 \mathfrak d_j\lesssim\alpha,\qquad \alpha=c_1\varepsilon r^{1/3}.
 \tag{1}
$$
Use the interval $I=J=[0,L_0r]$ for (1) of D09d. By (2)
of D09e the time average $r\mathcal A_r(B^2)$ costs
$O(\alpha^2)$. Thus (1) would preclude replacing the tilt
term in D09d (2) by $O(d^2)$ even for these graph columns.

Indeed $\mathfrak d_j\lesssim\alpha$ already follows from scaling.
For $\mu=\mu_l$ the contribution before multiplying by
$\min(1,r\mu)$ is
$$
 \mu^{-\sigma}h_l\lesssim
 \alpha(1+\mu r)\min(1,(\mu r)^{-2}) .
$$
Use the unit-scale $H^5$ bounds on $q^\alpha$ and the
$H^4$ bounds on $\partial_s q^\alpha$ in D09e §2, taking
two extra spatial derivatives for $\mu r>1$. Summing below
and above $\mu r=1$ proves the assertion, uniformly in
$\sigma$ and including the unit ball.

## 2. Graphing over the base tangent plane

Use $S=(s,z)=P/r$, $Y=S+U_0 F^\alpha(S)$ from D09e §3.
This preserves the time coordinate. Set $f^\sharp(Y)=F^\alpha(S)$.
In the rescaled ambient coordinates the immersion is exactly
$$
 r^{-1}X(P)=E Y+a_0\nu_0 f^\sharp(Y)
$$
by the decomposition $Z=E U_0+a_0\nu_0$. Thus its metric
in $Y$ at unit scale is $m+a_0^2 df^\sharp\otimes df^\sharp$.
This change of variables is used to evaluate the test.
The output convolution still uses $x$ on the original slices.

All derivatives of fixed positive order needed below are
$O(\alpha)$ on the unit slab by the high regularity construction,
the solved equation and differentiation of the inverse
of $S\mapsto Y$. With the normal continuing $\nu_0$,
minimality gives
$$
 \square_m f^\sharp
   =\frac{a_0^2(f^\sharp)^\mu(f^\sharp)^\nu}
                    {1+a_0^2m^{-1}(df^\sharp,df^\sharp)}
                  \partial_{\mu\nu}f^\sharp=O_{C^1}(\alpha^3),
 \tag{2}
$$
with indices raised by $m$. In unit tangent coordinates the
frame matrix after removing the dilation is
$(I_3+U_0\otimes q)e=I_3+O(\alpha^2)$ by D09e (4).
The second form in an orthonormal frame scales by $r^{-1}$
on returning to the physical graph. Since the graph normal
factor is $(1+a_0^2 m^{-1}(df^\sharp,df^\sharp))^{-1/2}$,
$$
 w_a(P)=\frac{a_0}{r}\,\partial_{Y^a}\partial_{Y^1}f^\sharp(Y(P))
                                       +O(\alpha^3/r). \tag{3}
$$
Only values of the error in (3) are needed.

## 3. The first nonzero difference

Fix $P=(0,rz)$ and write $Y_P=Y(P)$. Here $A=I_3$,
$\pi=\pi_0$ and $\theta=Y(R)-Y_P$ exactly. The density
ratio in D09e (8) differs from one by $O(\alpha^2)$
and the mass correction has the same order. Consequently
$\mathcal T[K_A]w$ is the flat average of the leading
column of (3) in $Y$, up to $O(\alpha^3/r)$.

Apply D09a (6) at scale one in $Y$ to the column
$d_Y\partial_{Y^1} f^\sharp$. Its frozen divergence is
$\partial_{Y^1}\square_m f^\sharp=O(\alpha^3)$ by (2),
and its curl vanishes. Since $K_{I_3}=\Psi_{I_3}$,
this gives, with $W=\partial_{Y^1}^2 f^\sharp$,
$$
 (\mathcal T[K_A]w)_1(P)
 =\frac{a_0}{r}\int\psi(y)W(Y_P+(0,y))\,dy+O(\alpha^3/r).
 \tag{4}
$$
On the other hand, the coordinate convolution of $w_1$
evaluates $W$ at
$$
 Y(0,r(z+y))=Y_P+(0,y)+\alpha U_0(f(z+y)-f(z)).
$$
At time zero $Y_{\rm sp}=z+\alpha(u_* f(z),0)$.
Keeping $z^2$ fixed and differentiating the inverse twice gives
$$
 W(Y_P)=\frac{\alpha\partial_1^2 f(z)}
                   {(1+\alpha u_*\partial_1 f(z))^3}.
$$
In particular $W(0,z')=\alpha\partial_1^2 f(z')+O_{C^1}(\alpha^2)$
uniformly on the plane for the fixed Schwartz data.
Also $\varrho(P)^{-1}=1-\alpha u_*\partial_1 f(z)+O(\alpha^2)$.
Taylor expansion of the argument in (3) and the factor in
front of (4) yields
$$
\begin{aligned}
 (\mathcal R_j)_1(0,rz)
   &=\frac{a_0u_*\alpha^2}{r}\mathcal C_f(z)+O(\alpha^3/r),\\
 \mathcal C_f(z)
   &=\int\psi(y)(f(z+y)-f(z))\,\partial_1^3 f(z+y)\,dy\\
   &\quad+\partial_1 f(z)\int\psi(y)\partial_1^2 f(z+y)\,dy .
\end{aligned} \tag{5}
$$
The last summand comes from the inverse center density.
Omitting it changes the test.

## 4. Choosing finite-energy data

Choose $3<K<\pi$. For the trial function $f_*(z)=\cos(Kz^1)$,
let $M(\omega)=\int\psi(y)\cos(\omega y^1)\,dy$. In (5)
the two terms involving $M(K)$ cancel and we obtain
$$
 \mathcal C_{f_*}(z)=\tfrac12 K^3 M(2K)\sin(2Kz^1).
$$
By integration by parts
$M(2K)=(2K)^2\int\beta(y)\cos(2K y^1)\,dy>0$
since $|2K y^1|<\pi/2$ on the support. To realize this
calculation with admissible data take
$f(z)=\eta(\rho z)\cos(Kz^1)$ with $\eta$ real even
Schwartz, $\eta(0)=1$, $\widehat\eta$ smooth and supported
in the unit ball. For small fixed $\rho>0$ the support of
$\widehat f$ lies in $3<|\xi|<4$ and $f$ is arbitrarily
close to $f_*$ in $C^3$ on the fixed sets used in (5).
Also $P_1^\psi f(0)\ne0$ since $M(K)>0$.
Choose $\rho$ before $c_1$ and $r$. On some fixed unit-scale
disk $|\mathcal C_f|$ is bounded below. The $L^2_x$ norm on
the corresponding disk of radius comparable to $r$ in (5)
is at least $c\alpha^2$ for small $r$. This proves (1).
