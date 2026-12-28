# Timelike graphs with two spatial variables

Work in harmonic graph coordinates. Write $m=\operatorname{diag}(-1,1,1)$, $\bar m=m+dz^2$, $X=(t,x,\phi)$,
$Q(p)=1+m^{-1}(p,p)$ and $\mathbf g=m+d\phi\otimes d\phi$. The upward normal is
$\nu=Q(d\phi)^{-1/2}(-m^{-1}d\phi,1)$. Use $\mathbf D,\mathbf R$ on spacetime,
$g,\nabla,k$ on a slice, $T=-n\mathbf g^{-1}dt$, $n^{-2}=-\mathbf g^{00}$.
The second form of the graph is $\Theta=Q(d\phi)^{-1/2}\partial^2\phi$.
Greek indices run from $0$ to $2$, spatial indices from $1$ to $2$.
The orthonormal frame $e_a$ has $a=0,1,2$ and $e_0$ future pointing.
A component norm is positive. The contraction $\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ is signed.

Use $u=x\cdot\omega-t$ in the flat model, $\omega\in\mathbb S^1$.
For a future optical function $L'=\mathbf g^{-1}du$, $b^{-1}=-T(u)$, $L=bL'=T+N$.
A section has dimension one. Its outgoing second form has zero trace-free part,
and the coefficient of $(\operatorname{tr}\chi)^2$ in Raychaudhuri is one.
With $\mathbf R(X,Y,U,V)=\mathbf g(X,([\mathbf D_U,\mathbf D_V]-\mathbf D_{[U,V]})Y)$,
Gauss gives $\mathbf R_{\alpha\beta\mu\nu}=\Theta_{\alpha\mu}\Theta_{\beta\nu}-\Theta_{\alpha\nu}\Theta_{\beta\mu}$.
Keep $\mathbf{Ric}_{LL}=-\mathbf g^{-1}(\Theta(L,\cdot),\Theta(L,\cdot))$ on a minimal graph.
The corrected phase $\widetilde u$ need not be optical.

## Coordinates near a plane

Allow $|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$. Write $\phi=c_0+p\cdot(t,x)+f$.
Define $D_p=(I_2+p_{\rm sp}p_{\rm sp}^T)^{1/2}$, $n_p=\sqrt{Q_p}/\det D_p$ and
$\beta_p=p_0D_p^{-2}p_{\rm sp}$. Set
$$
 y=C(t,x)=(n_pt,D_p(x+\beta_pt)),\quad
 F=f\circ C^{-1},\quad q=d_yF,\qquad \ell=C^{-T}p .
$$
Thus $C^TmC=m+p\otimes p$, $\det C=\sqrt{Q_p}$. This preserves the slices.
Rename $y=(t,x)$. Here $q$ denotes the **perturbation slope**. For $p=0$ it is $d\phi$.
The ambient unit vertical is $Z$. Suppressing a constant translation, set
$$
 X(y)=Ey+ZF(y),\qquad Ey=(C^{-1}y,\ell(y)),\qquad E_v=E+Z\otimes v.
$$
Taking ambient inner products and resolving $Z$ into its tangent and normal components gives
$$
\begin{aligned}
 \mathbf g_v &=m+\ell\otimes v+v\otimes\ell+v\otimes v,\quad H_v=\mathbf g_v^{-1},\\
 U_v &=H_v(\ell+v),\qquad a_v=Q(p+C^Tv)^{-1/2},\\
 Z&=E_vU_v+a_v\nu_v,\qquad 1-(\ell+v)(U_v)=a_v^2 .
\end{aligned}
$$
Here $\nu_v$ is the upward normal at physical slope $p+C^Tv$. Use $\mathbf g=\mathbf g_q$,
$\varrho=\sqrt{|\det\mathbf g|}=Q_p^{-1/2}/a_q$, $dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
Resolving $\partial^2X$ gives $\Theta=a_q\partial q$, $\mathbf\Gamma^\alpha_{\mu\nu}=U_q^\alpha\partial_\mu q_\nu$.
Minimality is $H_q^{\mu\nu}\partial_{\mu\nu}F=0$, hence $\square_{\mathbf g}w=H_q^{\mu\nu}\partial_{\mu\nu}w$
for a scalar. Solving for $\partial_t q_{\rm t}$ and using $\partial_t q_i=\partial_i q_{\rm t}$
gives $\partial_t q=J^i(q)\partial_iq$ with analytic coefficients on a uniform small ball.
No minimality equation is imposed on a smoothed graph.

## Norms

Use $s=2+\gamma$ for **height** regularity. Slope order is $1+\gamma$.
Use smooth inhomogeneous spatial blocks $P_j$, $j\ge0$, with the ball at zero and
$\mu_j=2^j$, $S_j=\sum_{k\le j}P_k$, $q_j=P_jq$. Take $S_j$ from dilates of a smooth
real even cutoff equal to one on the unit ball and zero outside the ball of radius two.
Use $S_{-1}=0$. Spatial Fourier transform is unitary. Unless a geometric measure is
specified use $dt\,dx$ with time norm outermost and the full spatial plane.
$$
 B(t)^2=\sum_{j\ge0}\mu_j\|q_j(t)\|_\infty^2,\qquad
 \mathcal I(J)=\int_J B(t)^2\,dt,\qquad
 \varepsilon=\sup_J\|q(t)\|_{H^{1+\gamma}} .
$$
An upper bound may replace $\varepsilon$. Dependence on the compact plane family,
$\gamma$ and fixed smooth cutoffs is allowed. Bounds in D01 must be independent of
higher smooth norms, dyadic frequencies, the length of the interval and the trace time.
