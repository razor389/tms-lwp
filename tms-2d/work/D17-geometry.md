# D17a · The vertical variation and the Jacobi field

22 December 2026 · [Question](D17.md) · [Scalar evolution](D16-energy.md) · [Original argument](D03-stability.md)

## 1. Statement on a given graph

Use the normalized harmonic chart of the conventions at the
end. Fix $|p|\le A_1$, $Q_p\ge q_1>0$. Take an exact smooth
timelike minimal graph with $q=dF\in C_JH^\infty$ on a closed
interval $0<|J|\le1$. Write
$$
 \varepsilon_\sigma=\|q(t_*)\|_{H^{1+\sigma}},\qquad
 \varepsilon=\varepsilon_{1/3}\le c_*
$$
at either face $t_*$ of $J$. Take $c_*$ sufficiently small.
With $a=a_q$, $H=H_q=\mathbf g^{-1}$,
$\varrho=\sqrt{|\det\mathbf g|}$ and $\Theta=a\partial q$, set
$$
 P_V v=\partial_\alpha(\varrho a^2 H^{\alpha\beta}\partial_\beta v),
 \qquad w=av,\qquad
 \mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}.
$$
The chart and plane are held fixed. Let $K\subset J$ be a
closed subinterval of length $h>0$ and $s_0\in K$. As in
D16 use $Z_z=(z,\pi_z)$ with $\pi_z=-\varrho H^{0\beta}\partial_\beta z$,
$z[t]=(z,\partial_t z)(t)$ and $\mathcal H^b=H^b\times H^{b-1}$.
Write
$$
\begin{aligned}
 S&=L^{20/3}_K L^5_x,\qquad S_0=L^8_K L^{14/3}_x,\\
 \mathcal X_K(z)&=\sup_K\|Z_z\|_{\mathcal H^{1/2}}
       +h^{-1/20}\|z\|_S+h^{-3/56}\|z\|_{S_0}.
\end{aligned}
$$
All norms use $dt,dx$ on $K\times\mathbb R^2$, time outermost.

**Proposition.** For $P_V v=0$, $v[s_0]=D\in\mathcal H^{1/2}$,
there is a unique solution with continuous traces at that order.
Let $y$ solve $\square_{\mathbf g}y=0$ with $Z_y(s_0)=Z_w(s_0)$.
Then
$$
\begin{aligned}
 \sup_{t\in K}\|v[t]\|_{\mathcal H^{1/2}}+\mathcal X_K(w)
   &\lesssim\|D\|_{\mathcal H^{1/2}},\\
 \mathcal X_K(w-y)&\lesssim h^{2\sigma}\varepsilon_\sigma^2
                  \|D\|_{\mathcal H^{1/2}},
                  \qquad 1/3\le\sigma\le1/2 .
\end{aligned} \tag{1}
$$
Only $\varepsilon$ must be small. Constants and thresholds
are uniform in the higher norms, $\sigma$, cutoffs in the
data, intervals and both time directions for fixed plane
bounds and projection symbols. D17b–d prove (1) using D13
and D16. D17e tests sharpness on exact graphs, D17f the
limits of absolute estimates. D17g gives trace bounds for
$1/6<b<5/6$. Differentiability of the nonlinear flow is separate.

## 2. The density in the linearization

Let $Z$ be the upward ambient unit vertical and $\nu$ the
upward spacelike unit normal. With $E_q=X_*$,
$\zeta=\ell+q$ and $U=H\zeta$ the graph identities give
$$
 Z=E_q U+a\nu,\qquad 1-\zeta(U)=a^2,\qquad
 \varrho a=Q_p^{-1/2}.
$$
Write $D_q$ for ordinary differentiation in the slope.
For an arbitrary covector $\eta$ the derivatives of
$\mathbf g=m+\ell\otimes q+q\otimes\ell+q\otimes q$
and its inverse are
$$
 \begin{aligned}
 D_q\mathbf g[\eta]&=\zeta\otimes\eta+\eta\otimes\zeta,\\
 D_q H[\eta]&=-U\otimes H\eta-H\eta\otimes U .
 \end{aligned}
$$
The determinant formula and $U=H\zeta$ now give
$$
\begin{aligned}
 D_q\varrho[\eta]&=\varrho\,\eta(U),
 & D_q a[\eta]&=-a\,\eta(U),\\
 D_q U[\eta]&=a^2H\eta-U\eta(U),
 & D_q(\varrho U)[\eta]&=\varrho a^2H\eta .
\end{aligned} \tag{2}
$$
Thus even before imposing minimality,
$\partial_\alpha(\varrho U^\alpha)=
\varrho a^2 H^{\alpha\beta}\partial_{\alpha\beta}F$.
The graph equation sets this to zero. Its linearization
in the direction $F+\tau v$ is $P_V v$ by (2).

As a check, differentiate the equation
$H^{\alpha\beta}\partial_{\alpha\beta}F=0$ directly.
At an exact graph the result is
$$
 H^{\alpha\beta}\partial_{\alpha\beta}v
 -2(H\,dv)^\alpha U^\beta\partial_\alpha q_\beta
 =\square_{\mathbf g}v+2a^{-1}H(da,dv)
 =(\varrho a^2)^{-1}P_V v . \tag{3}
$$
Indeed $da=-a\,(\partial q)U$ by (2) and the coordinates
are harmonic at the background. The slope Hessian of
$\varrho$ is $\varrho a^2H$. Removing one factor of $a$
inside the divergence changes the first order term even
though $\varrho a$ is constant.

## 3. The signed potential

Write $X_\alpha=\partial_\alpha X$. The normal component of
$\bar{\mathbf D}_\alpha X_\beta$ is $\Theta_{\alpha\beta}\nu$,
so $\bar{\mathbf D}_\alpha\nu=-\Theta_\alpha{}^\beta X_\beta$.
Differentiate $Z=X_\beta U^\beta+a\nu$ in the flat ambient
space. The two components give
$$
 \mathbf D_\alpha U^\beta=a\Theta_\alpha{}^\beta,\qquad
 \partial_\alpha a=-\Theta_{\alpha\beta}U^\beta . \tag{4}
$$
The normal component of commuting ambient derivatives
on $X_\gamma$ gives
$\mathbf D_\alpha\Theta_{\beta\gamma}
 =\mathbf D_\beta\Theta_{\alpha\gamma}$. Its contraction
vanishes by minimality. Thus
$$
 \square_{\mathbf g}a=-(\mathbf D^\alpha\Theta_{\alpha\beta})U^\beta
             -\Theta_{\alpha\beta}\mathbf D^\alpha U^\beta
          =-a\mathcal V .
$$
Use $a^2\,dv=a\,dw-w\,da$. The cross derivatives cancel
and yield the operator identity
$$
 P_Vv=\varrho(a\square_{\mathbf g}w-w\square_{\mathbf g}a)
      =\varrho a(\square_{\mathbf g}+\mathcal V)w . \tag{5}
$$
All coefficients are smooth, hence (5) holds also in
distributions. In a null frame $L=T+N$, $\underline L=T-N$
with one section tangent $e_A$ of unit length, the inverse
metric has mixed null entries $-1/2$. In particular
$$
 \mathcal V=\tfrac12\Theta_{LL}\Theta_{\underline L\underline L}
       +\tfrac12\Theta_{L\underline L}^2
       -2\Theta_{LA}\Theta_{\underline L A}+\Theta_{AA}^2 . \tag{6}
$$
The component inequality $|\mathcal V|\lesssim|\Theta|^2$
in graph coordinates follows from boundedness of $H$.
The equation retains (6). No choice of null foliation
enters the estimate.

## 4. Sign checks

On the tilted plane $q=0$ the normalized coordinates give
$H=m^{-1}$, $\varrho=1$, $a=a_0=Q_p^{-1/2}$ and
$P_V=a_0^2\square_m$. For $u=x^1-t$, $\zeta=du$,
the future generator is $L'=L=m^{-1}\zeta$. Consider
also $F=f(u)$ over this plane. Write
$$
 \kappa=m^{-1}(\ell,\zeta),\qquad d=1+\kappa f'>0 .
$$
The metric formula gives
$\mathbf g(m^{-1}\zeta,\cdot)=d\zeta$, hence
$H\zeta=d^{-1}m^{-1}\zeta$. For $r=f'\zeta$,
$\mathbf g-m=\ell\otimes r+r\otimes(\ell+r)$. The rank
two determinant, with dots denoting $m^{-1}$, is
$$
 \frac{\det\mathbf g}{\det m}=
 \det\begin{pmatrix}
  1+r\cdot\ell&r\cdot r\\
  (\ell+r)\cdot\ell&1+(\ell+r)\cdot r
 \end{pmatrix}=d^2 .
$$
Consequently
$$
 \varrho=d,\qquad a=a_0/d,\qquad
 \Theta=a f''\zeta\otimes\zeta,\qquad \mathcal V=0 .
$$
The graph is exact since $H(\zeta,\zeta)=0$. The normal
factor varies for $\kappa f''\ne0$ even with zero potential.
Indeed $\pi_a=-a'(u)$ and (3) gives $P_V t=2aa'(u)$.
These are local identity tests. The uncut wave need not
have finite slope norm on the entire slice.

Finally set $p=q=0$ at a point, $\zeta_\pm=dx^1\mp dt$.
A trace-free Hessian
$\zeta_+^{\otimes2}+\iota\zeta_-^{\otimes2}$ for
$\iota=\pm1$ gives $\mathcal V=8\iota$ since
$m^{-1}(\zeta_+,\zeta_-)=2$. Differentiating
$a=(1+m^{-1}(q,q))^{-1/2}$ twice at zero slope gives
$\square_{\mathbf g}a=-8\iota$. D17e realizes small
multiples of such jets on smooth exact graphs.
