# A9-01 · The side of a shrinking ball in graph coordinates

21 December 2026 · [Card](A9.md) · [Result](A9-01.md) · [Tests](A9-01-tests.md)

We recalculate [H1-01-cones (C1)–(C2)](H1-01-cones.md).
A compact cone may carry arbitrary $C^2$ timelike minimal graphs,
with no global Sobolev bound. Write $s=\epsilon(t-t_0)$ for
$\epsilon=\pm1$, $0\le s\le s_1<R$, $B_\rho=B(x_*,\rho)$.
All geometric components refer to the original coordinates
$(t,x)$ of one graph $\phi$. Keep $T$ future directed for either
choice of $\epsilon$.

## Conormal and measures

Write $P=d\phi$, $Q=1-P_0^2+|P_{\rm sp}|^2>0$,
$\mathbf g=m+P\otimes P$, $m=\operatorname{diag}(-1,1,1,1)$.
Use [the graph conventions](../notes/notation.md),
$$
 \begin{gathered}
 \mathbf g^{-1}=m^{-1}-Q^{-1}(m^{-1}P)^{\otimes2},\quad
 g^{-1}=I-P_{\rm sp}\otimes P_{\rm sp}/(1+|P_{\rm sp}|^2),\\
 n^2=Q/(1+|P_{\rm sp}|^2),\quad
 \beta_{\rm sh}=P_0 P_{\rm sp}/(1+|P_{\rm sp}|^2),\quad
 T=n^{-1}(\partial_t-\beta_{\rm sh}).
 \end{gathered}
$$
The spatial inverse $g^{-1}$ here is the inverse of the induced
metric on $\Sigma_t$. Since $|P_0|<\sqrt{1+|P_{\rm sp}|^2}$,
$|\beta_{\rm sh}|<1$ in Euclidean components. Near the side put
$v=R-s-|x-x_*|$, $\omega=(x-x_*)/|x-x_*|$, $r=|\nabla v|_g$,
$N=\nabla v/r$ inward. Then
$$
 \begin{aligned}
 r^2&=1-\frac{(P_{\rm sp}\cdot\omega)^2}{1+|P_{\rm sp}|^2}>0,\qquad
 \sigma=-\epsilon T(v)=\frac{1-\epsilon\beta_{\rm sh}\cdot\omega}{n}>0,\\
 p_v&=\mathbf g^{-1}(dv,dv)=r^2-\sigma^2
    =-\frac{(\epsilon P_0-P_{\rm sp}\cdot\omega)^2}{Q}\le0,\\
 K&=\epsilon\mathbf g^{-1}dv=\sigma T+\epsilon rN
  =\frac{\sigma+r}{2}L_\epsilon-
        \frac{p_v}{2(\sigma+r)}\underline L_\epsilon,\qquad
 L_\epsilon=T+\epsilon N,\quad\underline L_\epsilon=T-\epsilon N .
 \end{aligned} \tag{C1}
$$
The factor $\epsilon$ makes $K$ future causal. At null points
$K=rL_\epsilon$. On a region where $\epsilon v$ is optical the
null lapse for this normalization is $1/r$, with affine gradient
$L'=K$. There is no affine-generator assertion at a mere null
point of a mixed-type side. At the zero graph $u=x^1-t$ gives
$L'=L=\partial_t+\partial_1$.

Use positive measures and let $dA$ be Euclidean surface area.
Slice coarea applied to $v$ and $|\partial_x v|=1$ gives
$$
 dV_{\mathbf g}=\sqrt Q\,ds\,dx=n\,ds\,d\mu_g,\qquad
 d\mu_g=\sqrt{1+|P_{\rm sp}|^2}\,dx,\qquad
 (n/r)d\mu_\gamma=\sqrt Q\,dA . \tag{C2}
$$

## Oriented stress current

For a real $C^2$ scalar $z$ and a future timelike $C^1$ field $Y$
write $S=dz\otimes dz-\frac12\mathbf g\,\mathbf g^{-1}(dz,dz)$
and $J^\alpha=-\epsilon S^\alpha{}_\beta Y^\beta$. By symmetry
of the scalar Hessian, $\mathbf D^\alpha S_{\alpha\beta}
=(\square_{\mathbf g}z)\partial_\beta z$. Thus
$$
 \mathbf D_\alpha J^\alpha
 =\epsilon\left(-(\square_{\mathbf g}z)Yz
            -\tfrac12 S^{\alpha\beta}{}^{(Y)}\pi_{\alpha\beta}\right).
$$
Since $T^\flat=-n\,dt$, $\epsilon nJ^0=S(T,Y)$.
The outward conormal at the side is $-dv$, so
$\epsilon J^0+\omega_iJ^i=-J(v)=S(K,Y)$.
Indeed differentiating $\int_{B_{R-s}}\epsilon\sqrt Q J^0\,dx$
in $s$ produces exactly the moving-boundary term
$-\int_{\partial B_{R-s}}\epsilon\sqrt Q J^0\,dA$.
Integrating the coordinate divergence gives, for
$E_Y(s)=\int_{B_{R-s}} S(T,Y)\,d\mu_g$ at $t=t_0+\epsilon s$,
$$
 E_Y(s)+\int_0^s\int_{\partial B_{R-\rho}}S(K,Y)\frac n r
                    \,d\mu_\gamma\,d\rho
 =E_Y(0)+\int_{\mathcal C_s}\mathbf D_\alpha J^\alpha\,dV_{\mathbf g}.
 \tag{C3}
$$
Here $\mathcal C_s$ includes the intervening slices of the shrinking
ball. This identity also applies to any $C^1$ multiplier with
timelike bounds as in the [localized variation](A9-01-local.md).

Let $e_1,e_2$ be orthonormal section directions. Write
$|\not\nabla z|^2=\sum_A(e_A z)^2$. For either $M=T+e$, $e=\pm N$,
the values of $S(M,\cdot)$ on $T,e,e_A$ are
$$
 \tfrac12((Mz)^2+|\not\nabla z|^2),\qquad
 \tfrac12((Mz)^2-|\not\nabla z|^2),\qquad (Mz)e_A z .
$$
The spatial length of this row equals its value on $T$.
Consequently for $Y=y_0 T+Y_{\rm sp}$ with $y_0>|Y_{\rm sp}|_g$,
$$
 \begin{aligned}
 S(K,Y)&\ge(y_0-|Y_{\rm sp}|_g)S(K,T)\ge0,\\
 S(K,T)&=\frac{\sigma+r}{4}(L_\epsilon z)^2+
 \frac{\sigma}{2}|\not\nabla z|^2-
 \frac{p_v}{4(\sigma+r)}(\underline L_\epsilon z)^2 . \tag{C4}
 \end{aligned}
$$
The last square disappears at null points, where the side density
is $n S(L_\epsilon,Y)$. On a slice $S(T,Y)$ lies between
$(y_0\pm|Y_{\rm sp}|_g)S(T,T)$ by
$|Tz||\nabla z|_g\le S(T,T)=((Tz)^2+|\nabla z|_g^2)/2$.

## Exact agreement without a uniform high norm

Take $Y=T$ and $z=\psi-\phi$ for two $C^2$ timelike minimal graphs
on a closed compact cone. Harmonicity of both graphs and the inverse
difference identity give
$$
 \square_{\mathbf g_\phi}z
  =(\mathbf g_\phi^{-1}-\mathbf g_\psi^{-1})^{\alpha\beta}
                  \partial_{\alpha\beta}\psi,\qquad
 \mathbf g_\phi^{-1}-\mathbf g_\psi^{-1}
   =\mathbf g_\phi^{-1}(dz\otimes d\psi+d\phi\otimes dz)
                               \mathbf g_\psi^{-1} . \tag{C5}
$$
No interpolation of inverse metrics is needed. On this cone
$|\square_{\mathbf g_\phi}z|\le C_{\mathcal C}|dz|$.
Furthermore $\mathbf D_TT=\nabla\log n$ by differentiating
$T^\flat=-n\,dt$, and
$k_{ij}=-n\mathbf\Gamma^0_{ij}=nP_0\partial_{ij}\phi/Q$.
The graph formulas give
$|\mathbf D T|\lesssim_{|P|,Q^{-1}}|\partial P|$ in positive norms.
In the frame beginning with $T$,
$$
 -\tfrac12 S^{\alpha\beta}{}^{(T)}\pi_{\alpha\beta}
 =(Tz)\langle\nabla\log n,\nabla z\rangle_g
   +k(\nabla z,\nabla z)
   +\tfrac12\operatorname{tr}_g k\big((Tz)^2-|\nabla z|_g^2\big).
$$
Thus (C3)–(C4) imply
$E_T(s)\le E_T(0)+C_{\mathcal C}\int_0^s E_T(\rho)\,d\rho$.
The constant can use the actual slope, inverse timelikeness
margin and Hessian bounds of both graphs on this compact cone.
If initial slopes agree on the base then all slopes agree on
the cone. Heights differ by the same constant, by connectedness
at the base and integration at fixed $x$. Exhaust by smaller cones
for open bases and take limits by continuity at any included tip.
This proves uniqueness against arbitrary smooth timelike competitors
on their common domain of dependence. In particular any such global
competitor to [A7](A7-01.md) on the same interval agrees with it
for equal data by choosing a base ball for each observation point.

The compact-cone constant is used only for exact agreement.
For instance the absolute bulk term
$\int|\partial^2\psi|\,|dz|^2\,dt\,dx$ with $\partial^2\psi$
in $L^3_t L^6_x$ by A7 would cost $\|dz\|_{L^3_t L^{12/5}_x}^2$.
An $L^\infty_tL^2_x$ estimate alone does not give that norm,
even on a bounded ball. The uniform difference estimate needs a
separate argument.

## Nonflat sign check

For $\phi=z=F(t-x^1)$ put $a=F'$, $h=F''$, $D=\sqrt{1+a^2}$.
The rank-one null Hessian gives minimality and $Q=1$.
One has $n=D^{-1}$, $\beta_{\rm sh}=-a^2 e_1^{\rm flat}/D^2$.
In the unit slice direction $e=D^{-1}\partial_1$,
$e(\log n)=k(e,e)=ah/D^3$, $Tz=-ez=a/D$. The acceleration and
$k$ terms cancel, with the trace factor multiplying zero.
For forward time at $\omega=-e_1^{\rm flat},e_1^{\rm flat}$
the respective values of $p_v$ are $0,-4a^2$, and those of
$S(K,T)$ are $0,2a^2/D$. This tests both the shift and the
change of side type without requiring Sobolev decay of this
local example.

For a nonzero flux on the null side take
$\phi=\epsilon a t+a x^1+c x^2$, $z=x^2$, $\omega=e_1^{\rm flat}$.
Then $Q=1+c^2$, $K=\partial_t-\epsilon\partial_1$,
$n=r=\sqrt{Q/(1+a^2+c^2)}$, $Kz=0$ and
$\mathbf g^{-1}(dz,dz)=1/Q$. Thus $S(K,T)=r/(2Q)$ and
$$
 nS(L_\epsilon,T)d\mu_\gamma
 =\frac{dA}{2\sqrt{1+a^2+c^2}} .
$$
Both $\phi$ and $\phi+z$ are timelike planes. Here
$d\mu_\gamma=\sqrt Q\,dA$ and $K=rL_\epsilon$ are both needed.

The multiplier matters even for a constant metric. For the plane
$p=(P,P,0,0)$, $P>1$, write $D=\sqrt{1+P^2}$. Then
$n_p=1/D$, $\beta_p^1=P^2/D^2$. A scalar wave
$z=F(z^1_{\rm norm}-\tau)=F(Dx^1+(D-2/D)t)$ in the chart of
[A5 (C1)](A5-01-coordinates.md) has null differential.
At the forward side point $\omega=e_1^{\rm flat}$,
$K=\partial_t-\partial_1$, $Kz=-2F'/D$, $Tz=-F'$.
Thus $S(K,T)=2(F')^2/D$ whereas
$S(K,\partial_t)=-2(D-2/D)(F')^2/D$ is negative for $F'\ne0$.
The second multiplier is spacelike there.
