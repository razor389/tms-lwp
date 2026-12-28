# Conventions for a timelike minimal graph

Use the geometric notation of [KRS, §§2–3, 8, 11](https://arxiv.org/pdf/1204.1767) and the half-wave orientation of [Szeftel, Sharp Strichartz, (2.6)–(2.11)](https://arxiv.org/pdf/1301.0112#page=5). Two project choices resolve collisions. The graph height is $\phi$ and the second fundamental form of the **graph** is $\Theta$. Reserve $u$ for an optical function and $k$ for the second fundamental form of a **time slice**.

## Frames and indices

| Object | Metric and derivative | Indices |
|---|---|---|
| Ambient $\mathbb R^{1+4}$ | $\bar m=m+dz^2$, flat $\bar{\mathbf D}$, $m=\operatorname{diag}(-1,1,1,1)$ | Ambient vectors written as pairs |
| Graph $(\mathcal M,\mathbf g)$ | $\mathbf D$, $\mathbf R$, $\mathbf{Ric}$, $\square_{\mathbf g}=\mathbf D^\alpha\mathbf D_\alpha$ | Greek indices $0,\ldots,3$ in coordinates $(t,x)$ or in an explicitly declared frame |
| $\Sigma_t$ | Riemannian $g$, $\nabla$, $\Delta=\nabla^i\nabla_i$, volume $d\mu_g$ | $i,j=1,2,3$ |
| $P_{t,u}=\Sigma_t\cap\mathcal H_u$ | Induced $\gamma$, horizontal derivative $\not\nabla$, area $d\mu_\gamma$ | $A,B=1,2$ |

Use $\mathbf g$ to raise spacetime indices, $g$ on $\Sigma_t$, and $\gamma$ on $P_{t,u}$. Write $m^{-1}$ explicitly when using the flat dual. Distinguish a time derivative $\partial_t$ from the frame derivative $\mathbf D_T$. For tensor norms use the positive metric $\mathbf g+2T^\flat\otimes T^\flat$ or an explicitly equivalent frame norm. The contraction $\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ has Lorentzian signs.

## Graph, slice, and curvature

For $X(t,x)=(t,x,\phi(t,x))$ set $Q=1+m^{-1}(d\phi,d\phi)>0$. The upward unit normal and induced tensors are
$$
\nu=Q^{-1/2}(-m^{-1}d\phi,1),\qquad
\mathbf g=m+d\phi\otimes d\phi,\qquad
\Theta_{\alpha\beta}=\bar m(\bar{\mathbf D}_\alpha X_\beta,\nu)
=Q^{-1/2}\partial_{\alpha\beta}\phi .
$$
Here $X_\beta=\partial_\beta X$. In these coordinates $|\det\mathbf g|=Q$ and
$\mathbf\Gamma^\alpha_{\beta\gamma}=(\mathbf g^{\alpha\delta}\partial_\delta\phi)\partial_{\beta\gamma}\phi$.
On a solution, $\operatorname{tr}_{\mathbf g}\Theta=0$, so $\square_{\mathbf g}x^\alpha=0$ and $\square_{\mathbf g}f=\mathbf g^{\alpha\beta}\partial_{\alpha\beta} f$ for scalars. A smoothed graph need not solve the equation.

Use [KRS, §3.1 just after (3.2)](https://arxiv.org/pdf/1204.1767#page=21) for the slot order
$$
\mathbf R(X,Y,U,V)=
\mathbf g\bigl(X,([\mathbf D_U,\mathbf D_V]-\mathbf D_{[U,V]})Y\bigr).
$$
Thus
$$
\mathbf R_{\alpha\beta\gamma\delta}
=\Theta_{\alpha\gamma}\Theta_{\beta\delta}-\Theta_{\alpha\delta}\Theta_{\beta\gamma},\qquad
\mathbf{Ric}_{\beta\delta}=\mathbf g^{\alpha\gamma}\mathbf R_{\alpha\beta\gamma\delta}
=-\Theta_\beta{}^\gamma\Theta_{\gamma\delta}
$$
where the last equality uses minimality. Codazzi gives $\mathbf D_\alpha\Theta_{\beta\gamma}=\mathbf D_\beta\Theta_{\alpha\gamma}$ and hence $\mathbf D^\alpha\Theta_{\alpha\gamma}=0$ on solutions.

With $T$ the future unit normal to $\Sigma_t$ and $n$ the time lapse, write
$$
T=-n\,\mathbf g^{-1}dt,\quad n^{-2}=-\mathbf g^{00},\quad
\partial_t=nT+\beta_{\rm sh},\quad
k_{ij}=-\mathbf g(\mathbf D_i T,\partial_j)=-\tfrac12(\mathcal L_T\mathbf g)_{ij}.
$$
Here $\beta_{\rm sh}^i=g^{ij}\partial_t\phi\,\partial_j\phi$, $n^2=Q/(1+|\nabla_x\phi|_{\rm flat}^2)$ and $k_{ij}=-n\mathbf\Gamma^0_{ij}$. Neither $\operatorname{tr}_g k=0$ nor vanishing shift follows from graph minimality. For a multiplier $Y$, use $\,{}^{(Y)}\pi_{\alpha\beta}=\mathbf D_\alpha Y_\beta+\mathbf D_\beta Y_\alpha$ as in [KRS (8.1)](https://arxiv.org/pdf/1204.1767#page=57).

## Optical functions

For the future branch, write $\,{}^{\omega}u=u(t,x,\omega)$ and $\mathcal H_r^\omega=\{u=r\}$. Suppress $\omega$ once fixed. The flat model is $u=-t+x\cdot\omega$. On a regular exact optical sheet,
$$
T(u)=-|\nabla u|_g,\quad
L'=\mathbf g^{-1}du,\quad
b^{-1}=-T(u),\quad N=\frac{\nabla u}{|\nabla u|_g},\quad
L=bL'=T+N,\quad \underline L=T-N.
$$
Use $e_4=L$, $e_3=\underline L$, and $e_A$ orthonormal on the sections. Then $\mathbf g(L,\underline L)=-2$, $\mathbf g(L,T)=-1$, and $\mathbf D_{L'}L'=0$. The normalized field obeys $\mathbf D_L L=L(\log b)L$. State which generator defines the affine parameter. In particular $L(t)=n^{-1}$.

**Orientation across papers.** [KRS before (11.2)](https://arxiv.org/pdf/1204.1767#page=73) uses $N$ in the direction of $\nabla u$. [Sharp Strichartz §2.2](https://arxiv.org/pdf/1301.0112#page=5) calls our $L'$ the field $L^0$. [Parametrix III (2.6)–(2.11)](https://arxiv.org/pdf/1204.1770#page=6) uses the opposite phase, $u_{\rm III}=-u$ with corresponding level labels. Its $L'=-\mathbf g^{-1}du_{\rm III}$ gives the same future vector. Change the oscillatory sign too when translating a half-wave.

Let $\theta_{AB}=g(\nabla_A N,e_B)$, $\chi_{AB}=\mathbf g(\mathbf D_A L,e_B)$, $\underline\chi_{AB}=\mathbf g(\mathbf D_A\underline L,e_B)$. Then $\chi=\theta-k|_{P}$, $\underline\chi=-\theta-k|_{P}$ and $\widehat\chi=\chi-\frac12(\operatorname{tr}\chi)\gamma$. For the graph the normalized Raychaudhuri equation is
$$
L(\operatorname{tr}\chi)+\tfrac12(\operatorname{tr}\chi)^2
=L(\log b)\operatorname{tr}\chi-|\widehat\chi|^2-\mathbf{Ric}_{LL},
\qquad
\mathbf{Ric}_{LL}=\Theta_{LL}\operatorname{tr}_\gamma\Theta-\sum_A\Theta_{LA}^2 .
$$
For $L'$ use $\chi'=b^{-1}\chi$ and omit the nonaffinity term. [Parametrix III (2.28)](https://arxiv.org/pdf/1204.1770#page=9) is written in vacuum. In this project $\alpha_{AB}=\mathbf R_{ALBL}$ has trace $\mathbf{Ric}_{LL}$ in general. Specify Weyl projections separately.

## Flux and localization

- Use $dt\,d\mu_\gamma$ for the null $L^p$ norms as in [Parametrix III §2.7](https://arxiv.org/pdf/1204.1770#page=15). Coarea gives $dV_{\mathbf g}=n\,dt\,d\mu_g=nb\,dt\,d\mu_\gamma\,du$. Keep lapse factors in identities. A flux from a divergence theorem with normalized $L$ carries $n\,dt\,d\mu_\gamma$ up to boundary orientation.
- $\mathbf R\cdot L$ in [KRS (5.4)](https://arxiv.org/pdf/1204.1767#page=37) includes every component with an $L$ slot. Controlling $\Theta(L,\cdot)$ and $\Theta(e_A,\cdot)$ gives access to $\mathbf R_{ALBL}$, but $\mathbf R_{L\underline L L\underline L}$ contains $\Theta_{LL}\Theta_{\underline L\underline L}$. Identify the exact slots of each proposed bound.
- Use $\lambda,\mu,M$ for dyadic frequencies and reserve $N$ for the unit normal. Say whether $P_\mu$ is a spatial Fourier projection in the graph coordinates or a geometric projection. Distinguish the sheet label from frequency and the phase $u$ from its corrected approximation $\widetilde u$. Use a separate coefficient for a phase correction since $b$ is the null lapse.
- Write $p_{\mathbf g}(d\widetilde u)=\mathbf g^{-1}(d\widetilde u,d\widetilde u)$ for the defect. If it is nonzero, $\mathbf g^{-1}d\widetilde u$ need not be null or tangent. Specify any null proxy, the measure of the thickened region and the errors of that replacement.

## Crosswalk

| Source | Here |
|---|---|
| [AIT (1.4)–(1.9)](https://arxiv.org/pdf/2110.15296#page=3) | Their $u,g_{\alpha\beta},g,\widehat g^{\alpha\beta}$ become $\phi,\mathbf g_{\alpha\beta},Q,Q^{-1/2}\mathbf g^{\alpha\beta}$. A vertical variation $v$ has normal coefficient $v/\sqrt Q$. |
| [Moschidis–Rodnianski (1.14)–(1.20)](https://arxiv.org/pdf/2504.01244#page=6) | Their $k$ is the graph form $\Theta$ after choosing a unit normal in codimension one. Their slice $h$, lapse $N$ and shift $\beta$ play the roles of $k,n,\beta_{\rm sh}$ in a different foliation. This dictionary provides no norm transfer. |
| Earlier exploratory calculations | The old graph $u$ becomes $\phi$, its graph $k$ becomes $\Theta$, and an affine generator previously called $L$ becomes $L'$. Keep the original symbols when quoting a source and translate immediately. |

## Sanity checks

1. Affine height gives $\Theta=k=\mathbf R=0$ even when the constant shift is nonzero.
2. For the zero graph, $u=x^1-t$ gives $L'=L=\partial_t+\partial_1$, $n=b=1$ and $\chi=0$. For $u=|x|-t$, $\operatorname{tr}\chi=2/|x|$ away from the vertex.
3. A plane wave $\phi=f(t-x^1)$ has $Q=1$ and rank-one $\Theta$. The Gauss tensor vanishes although the connection can be large.
