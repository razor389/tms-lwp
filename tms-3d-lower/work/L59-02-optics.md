# L59-02 · Independent audit of the optical estimates and summation

27 December 2026 · Publication 17 final · §§7–12

**Verdict.** Supported from the stated smooth graph estimates of §§1–6. I find no unsupported inference through (12.2) or in the improvement of (12.3). On a given smooth exact graph, for either face $t_0$ of $J$, $0<|J|\le1$, set $r=1+\gamma=5/3+\Delta$, $0<\Delta\le1/12$, $\rho=2r-3$ and $e_{\rm in}=\|q(t_0)\|_{H^r}$. With $e_{\rm in}\le c\sqrt\Delta$ the same trace controls every closed $K\subseteq J$ of length $d>0$ by
$$
E+H_\gamma(J)+W_\gamma(J)\lesssim e_{\rm in},\qquad
\mathcal I(q,K)\lesssim d^\rho e_{\rm in}^2+
             \Delta^{-3}d^{3\rho}e_{\rm in}^6 .
$$
The margin is $Q(P(q))\ge3Q_p/4$. The closed order $\Delta=0$ retains (12.5)–(12.14) under (12.3), including the inputs to (14.5), (16.12) and (16.13). The first obstruction to using the same proof for arbitrary small unweighted data at equality is the unbounded supremum of $\log(1+\lambda d)$ in the excess term of (12.14). The paper does not claim this extension.

## Grants and coordinates

All proof inputs here are internal. I grant the following outputs, without re-proving the earlier sections.

- Use the original graph with $|p|\le A_1$, $Q_p\ge q_1>0$, in (2.2)–(2.7). The normalization $t=n_p\tau$, $x=D_p(z+\beta_p\tau)$ preserves the time slices, with $dx=(\det D_p)\,dz$ there. $q=dF$, $\mathbf g=\mathbf g_q$, $H_q=\mathbf g^{-1}$ and $dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$. The full graph satisfies $H_q^{\alpha\beta}\partial_{\alpha\beta} F=0$ and $\square_{\mathbf g}$ is the coordinate Hessian contracted with $H_q$ on scalars. Use positive component norms and Lebesgue $dt,dx$ for the estimates.
- Use spatial blocks (1.2), (2.10)–(2.14), the first derivative $L^3$ bounds in geometry.tex lines 220–246, full divergence and curl energy (3.2), the area density (3.9), and (4.2)–(4.4), (4.7), (4.11)–(4.12). In particular $\|\partial_t^2s_k\|_\infty\lesssim M(\Lambda_k+E^6)$ includes arbitrarily high inputs at $k=0$. The approximations of the time row in (4.5) are used only through the increment estimates.
- Use reconstruction (5.2)–(5.6), the chord (6.4), the normalized averaging kernels (6.10)–(6.15), averaged column bound (6.17), coframe identity (6.19) and flat symbol (6.26). With (6.1), (6.3), (6.31) and the envelope (1.7), under $E\le\varepsilon$, $\mathcal I(q,J)\le1$,
$$
\mathfrak D_j(K)=\sum_{l\ge0}\min(1,\mu_l/\mu_j)b_l(K),\qquad
\mu_j^\gamma\mathfrak D_j(K)\lesssim C_j,\qquad
\|C\|_{\ell^2}+H_\gamma(J)+W_\gamma(J)\lesssim e_{\rm in}.
$$
Here $b_l$ includes the separate suprema of the four derivative rows. The gaps of (4.14) are at least $1/8$ with unit or centered weights $2^{-|l-j|/8}$. The energy partition in propagation.tex lines 590–619 uses $O(1+\mathcal I/\kappa)$ pieces common to all frequencies, charging a geometric sum bounded by $C\exp(C\mathcal I/\kappa)$. This is bounded once on $J$. No additional copy of that factor is iterated on the optical pieces.

## Launch, angular regularity and the two defects

Write $I\subseteq K$, $L_I=|I|$, $\lambda=2^j\ge2$, $M=2^k\le\lambda$, $A=\mathsf S_k F$, $v=dA$, $h=F-A$, $\delta=\gamma-1/2$, $\Lambda=\Lambda_k$, $\mathcal J=M^{-1}\int_I\Lambda^2$. The parameters on one optical piece are
$$
U=M^2L_I/\lambda,\quad \mathcal V=\lambda\mathcal J/M,\quad
D^2=U\mathcal V=L_I\int_I\Lambda^2,\quad
\mathcal P_M=1+ML_I,\quad
U+\mathcal V+\mathcal I(q,I)\le\eta_c .
$$
Thus $M\mathcal P_M\le2\lambda$. A packet with angular aperture $\min(1,(\lambda L_I)^{-1/2})$ has transverse resolution $\max(\lambda^{-1},\sqrt{L_I/\lambda})\lesssim M^{-1}$. The argument treats the full sphere. It requires no cap summation.

In §7 write $K_*$ for its quantity $K$ to distinguish the interval. The high pass contains only $l>k$, giving $M^2\|h\|_\infty+M\|dh\|_\infty\lesssim\Lambda$. Direct convolution gives
$$
M^{-1/2}\Lambda_k=\sum_{l\ge0}2^{-|k-l|/2}\sqrt{\mu_l}\,d_l,\qquad
\sum_{k\ge0}\mathcal J_k(I)\simeq\mathcal I(q,I).
$$
Choose the common interior $t_*$ by $L_I\Lambda(t_*)^2\le2M\mathcal J$, set $K_*=\Lambda(t_*)+M\mathcal J$, $R=\Lambda+K_*$. Since $\sup\Lambda/M\lesssim E M^{-\delta}$, one has $\int_I\Lambda\le D$, $\mathcal J\lesssim E M^{-\delta}D$, $L_I K_*\le\sqrt2D+D^2$, $\int_I R^2\lesssim M\mathcal J$ and $\mathcal P_M K_*/M\lesssim E M^{-\delta}+D$. The same $t_*$ and estimates are kept on every restriction, for both signs.

For the smoothed metric $\mathbf g_v$, the future Hamiltonian is $n_v|\zeta|_{g_v^{-1}}-\beta_v\cdot\zeta$. Its spatial derivative costs $O(\Lambda|\zeta|)$ so the momentum from $\eta$ changes by $O(D|\eta|)$. Write $Y=d\mathcal U$, $V=H_vY$, $W=V/V^0=(1,\mathsf w)$, $\mathcal C=(\ell+v)(V)$ and $S=(\mathbf D^v)^2\mathcal U$. On the annulus, $V^0=|Y_{\rm sp}|_{g_v^{-1}}/n_v\simeq1$. The Hessian identities follow by differentiating $S(V,\cdot)=0$ and commuting on $Y$ in the order of (2.8),
$$
\partial Y=S+\mathcal C\,\partial^2 A,\qquad
\mathbf D^v_V S=-S H_v S-\mathbf R_v(\cdot,V,\cdot,V).
$$
Gauss gives $|\mathbf R_v|\lesssim\Lambda^2$. Its trace includes both $(\operatorname{tr}_{\mathbf g_v}\Theta_v)\Theta_v(V,V)$ and $-H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot))$. At launch $S_{ij}=-\mathcal C A_{ij}$ and $S(W,\cdot)=0$ fixes the time entries. In either direction the connection costs $O(\Lambda|S|)$, so $|S|\le C K_*+C\int_I(\Lambda |S|+|S|^2)$ along the ray, with the integral restricted to the traversed segment. A bound $2C K_*$ improves to $3C K_*/2$ since $\int_I\Lambda+L_I K_*=O(D)$. The zero case is flat. Therefore $|\partial_x\mathsf w|\lesssim R$ and the ray Jacobian obeys $\|J_X-I_3\|\le\exp(C\int_I R)-1\le1/4$. This continues the local inverse globally by contraction in initial position. Fixed $M$ smooth ODE estimates are uniform in the initial position. Homogeneity preserves the flow under positive scaling of $\eta$.

The label identity $\partial_\eta\mathcal U(t,\mathsf X,\eta)=x_*$ follows from transport with initial phase $x_*\cdot\eta$. Thus $\mathcal Z=\partial_\eta\partial_x\mathcal U=J_X^{-1}$. For the seminorm (7.10) with derivatives $M^{-1}\partial_x,\mathcal P_M^{-1}\partial_\eta$, the top commutator coefficient is at most $C_l(R+M/\mathcal P_M)$. Indeed removing one derivative of $Y_{\rm sp}$ uses $\partial_x Y=O(R)$ or $\mathcal Z=O(1)$ at the preceding order, and the commutator restores one spatial factor $M$. Its integral is $O_l(1+D)$. Commuting first on $S$ leaves lower terms bounded by $C_l((R+M/\mathcal P_M)K_*+\Lambda^2)$ and launch size $O_l(\Lambda(t_*))$. Next $\partial Y$ and $\partial W$ cost $O_l(R)$ by the Hessian formula. The equation for $\mathcal Z-I_3$ has zero initial data and lower terms $O_l(R+(R+M/\mathcal P_M)D)$. Gronwall gives $[S]_l\lesssim_l K_*$ and $[\mathcal Z-I_3]_l\lesssim_l D$ with no new smallness. The identity $\partial_\eta Y_0=-\mathcal Z\mathsf w$ gives an unscaled label derivative of $Y,V,W,\mathcal C$ in these seminorms. In particular $\|\mathsf w-\omega\|_{C^1_\omega}\lesssim E+D$.

On the sphere, $u=\mathcal U|_{\eta=\omega}$, $c=\mathcal C|_{\eta=\omega}$, $L'_v=V$, $b_v^{-1}=-T_vu=|\nabla u|_{g_v}$, $L_v=b_v L'_v=T_v+N_v$ and $W=n_vL_v$. Here $b_v=1+O(E+D)$, $n_v=1+O(E)$, and $dV_{\mathbf g_v}=n_v b_v\,dt\,du\,d\mu_{\gamma_{AB}}$. Only the coarse phase is used as a null foliation. In ambient coordinates the null lift $\mathcal E_v V=\mathcal E_q V-Z(Vh)$ has normal coefficient $-a_q Vh$ on the full graph and tangent projection $V-(Vh)U_q=H_q(du+c\,dh)$. Also
$$
\partial_\alpha c=S_{\alpha U_v}+a_v^2 A_{\alpha V},
\qquad dc(V)=a_v^2 A_{VV}.
$$
For $\widetilde u=u+hc$ add $h\,dc$ to the projected covector before squaring. The exact harmonic trace cancels $c\partial^2(A+h)$, giving
$$
\begin{aligned}
H_q(d\widetilde u,d\widetilde u)
 &=-a_q^2(Vh)^2+2h a_v^2 A_{VV}-2h(Vh)dc(U_q)+h^2 H_q(dc,dc),\\
\square_{\mathbf g}\widetilde u
 &=H_q^{\alpha\beta}(S_{\alpha\beta}
       +2\partial_\alpha h\,\partial_\beta c+h\partial_{\alpha\beta}c).
\end{aligned}
$$
For (7.23), $[d\mathcal C]_l\lesssim_l R$, $[\partial_\eta d\mathcal C]_l\lesssim_l\mathcal P_M K_*+\Lambda$. Differentiating $S$ in time via transport costs $O_l(MK_*+R^2)$. In $\partial^2\mathcal C$ only the $00$ term $a_v^2 V^0\partial_t^3 A$ lies outside the $O_l(MR)$ estimate. Consequently $\|d(hc)\|_{C^1_\omega}\lesssim\Lambda/M$, the principal defect costs $O(\Lambda^2/M^2)$ and the wave defect $O(K_*+\Lambda R/M+E^6\Lambda/M)$ pointwise. The contraction $dc(V)$ is essential when $\Lambda\ll K_*$. These estimates alone give no spatial operator bound.

## Spatial operators and Cauchy inverse

For $\varrho_\xi=|\xi|$, $\epsilon=\pm1$ put
$$
(\Psi,C)=\epsilon\varrho_\xi (u,c)(t,x,\epsilon\xi/\varrho_\xi),\qquad
\Phi_\epsilon=\Psi+hC .
$$
Both $\Psi$ start at $x\cdot\xi$, with raised time component of sign $\epsilon$. The correction may be nonzero already at $t_*$. At fixed time interpolate from $x\cdot\xi$ to $\Phi_\epsilon$ by $\theta\in[0,1]$. As in (8.5), use $(2\pi)^{-3/2}d\xi$ in $\mathcal T_\theta$, $(2\pi)^{-3}d\xi$ and spatial input $dy$ for its paired kernel $\mathcal K_\theta$.

**The spatial chord.** The quantity $\tau$ in (8.3) bounds $M\|h\|_\infty+\|\partial_x h\|_\infty$. Its Fourier integral is bounded by $CE(\int_M^\infty r^{-2\gamma}dr)^{1/2}\lesssim E M^{-\delta}$ because the high pass vanishes below $M$. For independent heights $z,w$ use $\tau z/M,\tau w/M$, substituting $z_x=Mh(x)/\tau,z_y=Mh(y)/\tau$ only at the end, with zero in the zero case. The actual phase difference is $(x-y)\cdot\Xi_\theta$, $\Xi_\theta=\xi+\theta p_c$,
$$
p_c=\langle\partial_x\Psi-\xi\rangle
       +(\tau w/M)\langle\partial_x C\rangle+a C(x,\xi),\qquad
a=\langle\partial_x h\rangle ,
$$
where the brackets average on the segment from $y$ to $x$. By the label bounds, $\partial_\xi\partial_x\Psi-I_3=O_l(D)$ and $\partial_\xi C=O_l(1)$ on fixed annuli in $\xi/\lambda$, with scaled spatial derivatives and $(\lambda/\mathcal P_M)\partial_\xi$. This controls $M\partial_\xi$ as well. Thus $\partial_\xi p_c$ and $p_c/\lambda$ cost $O_l(D+\tau+|a|)$ at fixed $a$. Homogeneity gives the bound for $\partial_\xi p_c,p_c/|\xi|$ on all $\xi\ne0$ with only scaled spatial and height derivatives. The small Lipschitz perturbation of identity extends across zero and is invertible by contraction.

Let $J_\theta=\det\partial_\xi\Xi_\theta$, $B_\theta=\operatorname{adj}(\partial_\xi\Xi_\theta)p_c$, $e_\theta=\exp(\mathrm i(x-y)\cdot\Xi_\theta)$. The columns of the adjugate are cross products of gradients, so the divergence in each is zero. Then
$$
\partial_\theta(e_\theta J_\theta)=\operatorname{div}_\xi(e_\theta B_\theta),\qquad
\mathcal K_\theta[g]-g(D_x)=
\mathcal K_\theta[g(1-J_\theta)]-\int_0^\theta\mathcal K_\alpha[\partial_\xi g\cdot B_\alpha]\,d\alpha .
$$
Every determinant, including each column replacement defining $B_\theta$, is affine in $a$ since two columns proportional to $a$ vanish together in a determinant. At actual $a$, each linear coefficient costs at most $\tau$ times its operator norm by inserting the two modulations $e^{\mathrm i r x\cdot\zeta}e^{\mathrm i(1-r)y\cdot\zeta}$ and integrating $(2\pi)^{-3/2}|\zeta|\,|\widehat h(\zeta)|\,d\zeta\,dr$ for $0\le r\le1$. The phase stays fixed in this estimate.

**The local bound.** Take $W_\lambda=(1+|\xi|^2/\lambda^2)^{-2}$. Use truncated annuli in the identity, integrating in $\theta$ before taking frequency limits. The two boundary costs are $O(L^3W_\lambda(L))$ at radius $L$, vanishing at either end. Both final amplitudes divided by $W_\lambda$ have constant part $O(D+\tau)$ and linear coefficients $O(1)$ through five box derivatives. This uses $\partial_\xi W_\lambda/W_\lambda=-4\xi/(\lambda^2+|\xi|^2)$.

On cubes $Q_i$ of side $M^{-1}$ let $S_{\theta,i}=\mathbf1_{Q_i}\mathcal T_\theta[\sqrt{W_\lambda}]$, $H_*=\sup_{\theta,i}\|S_{\theta,i}\|^2$. Initially $H_*\le(\lambda/M)^3/(8\pi)$ by polar integration. For a kernel amplitude $W_\lambda B$ with five derivatives bounded by $L_0$ in the two sets of four box variables, cut off and expand $B$ in those variables. Parseval controls $\sum_{n,n'}(1+|n|^2+|n'|^2)^5|b_{nn'}(\xi)|^2$ uniformly by $CL_0^2$. After substituting the actual heights, the two Fourier modes act by unitary multipliers on their cubes. Pointwise Cauchy–Schwarz in the modes then Cauchy–Schwarz in $\xi$ bounds the pairing by
$$
CL_0\left(\sum_{n\in\mathbb Z^4}\langle n\rangle^{-5}\|S_{\theta,i}^*g_n\|_2^2\right)^{1/2}
\left(\sum_{n'\in\mathbb Z^4}\langle n'\rangle^{-5}\|S_{\theta,l}^*f_{n'}\|_2^2\right)^{1/2}
\lesssim L_0 H_*\|g\|_2\|f\|_2 .
$$
Here $g_n,f_{n'}$ are the modulated tests. No summation of frequency suprema is required. Applying this on the same cube to the identity with $g=W_\lambda$, including the separate modulations for $a$, yields $H_*\le1+C(D+\tau)H_*\le2$ after absorption.

**All spatial outputs.** On fixed annuli divide by $W_\lambda$ at bounded cost. For distant boxes with $R_0=|i-l|$, $e=(i-l)/R_0$, retain independent $z,w$ throughout the phase difference $\Omega_\theta$. The normalized derivative $v_\theta=R_0^{-1}M e\cdot\partial_\xi\Omega_\theta$ is $1+O(D+(1+\tau)/R_0)$ on enlarged boxes. The coarse deviation has bounded factor $M(x-y)/R_0$ times a chord average of $\partial_x\partial_\xi\Psi-I_3$. The height contribution costs $O(\tau/R_0)$. These estimates give bounded derivatives through five box and four scaled frequency differentiations. Four integrations by parts cost $C R_0^{-4}|B|_{9,M}$ through the five box derivatives. The two-cube bound and $\sum_{i\in\mathbb Z^3}(1+|i|)^{-4}<\infty$ give the global paired bound. The column bound follows by the product with its own adjoint on finite unions and exhaustion. For $g=G(\xi/\lambda)$ the extra derivative of $G$ pays $\lambda^{-1}$ for $p_c$. Applying the paired bound and the $a$ modulations gives (8.6),
$$
\|\mathcal T_\theta[\sigma]\|_{2\to2}\lesssim|\sigma|_{9,M},\quad
\|\mathcal K_\theta[B]\|_{2\to2}\lesssim|B|_{9,M},\quad
\|\mathcal K_\theta[g]-g(D_x)\|_{2\to2}
\lesssim (D+\tau)\|G\|_{C^{10}} .
$$
These use no smallness of $\lambda\|h\|_\infty$ and include the output ball.

**Wave error.** Use $\psi_f=\lambda^{-1}\sum_\epsilon\mathcal T_1^\epsilon[\vartheta(\xi/\lambda)] f_\epsilon$ with $d\xi=\varrho_\xi^2d\varrho_\xi\,d\omega$ and square norm $\sum_\epsilon\|f_\epsilon\|_2^2$. The cutoff is smooth, real, radial and supported in a fixed compact annulus. It has zero spacetime derivatives. The five rows $(\lambda\psi,\mathrm i\partial_t\psi,\partial_x\psi)$ have amplitude
$$
\vartheta(1,-\partial_t\Phi_\epsilon/\lambda,\mathrm i\partial_x\Phi_\epsilon/\lambda)^T.
$$
In $d\Psi+C\,dh+h\,dC$ put $dh,h$ outside the integral. At fixed exponential replacing the row amplitudes by $\vartheta(1,\epsilon|\xi|/\lambda,\mathrm i\xi/\lambda)^T$ costs $O_\vartheta(E+D+\Lambda/M+\Lambda R/M^2)=O_\vartheta(E+D)$ on $L^2$ by (8.6)–(8.7).

For $\eta=\epsilon\xi/\lambda$ the source amplitude is $\vartheta(-\lambda H_q(d\widetilde{\mathcal U},d\widetilde{\mathcal U})+\mathrm i\epsilon\square_{\mathbf g}\widetilde{\mathcal U})$. Here $\widetilde{\mathcal U}=\mathcal U+h\mathcal C$. In the four principal terms put respectively $a_q^2\partial h\,\partial h$, $h$, $h\partial h\,U_q$, $h^2 H_q$ outside. The smooth columns have nine-derivative costs $O(1),O(\Lambda),O(R),O(R^2)$ before the common factor $\lambda$. In the trace terms put $H_q$, the respective $dh,h$ and the exceptional $\partial_t^3 A$ outside. The four column costs are $O(K_*),O(R),O(MR),O(1)$. This proves the slice operator estimate (9.7) and hence
$$
\|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
\lesssim_\vartheta\int_I
\left(\lambda\Lambda^2/M^2+K_*+\Lambda R/M+E^6\Lambda/M\right)dt\,\|f\|_2
\lesssim_\vartheta(\mathcal V+D)\|f\|_2 .
$$
Indeed $\int_I\Lambda R/M\lesssim\mathcal J\le\mathcal V$. The column estimate gives uniform energy. Compact frequency support gives local smoothness, and (3.2) for $d\psi$ gives its $L^2$ continuity. The undifferentiated row is continuous by integration of the velocity.

**Prescribing data at any $s\in I$.** Denote the first two rows by $\mathcal A_s$ and all five by $\mathcal B_s$. The direct sum over signs pairs only equal signs. The multiplier comparison and row replacement give
$$
\mathcal B_s\mathcal A_s^*
=2\vartheta^2
\begin{pmatrix}1&0\\0&|\zeta|^2\\ \mathrm i\zeta&0\end{pmatrix}(D_x/\lambda)
+O_{2\to2}(\eta_*),\qquad
\zeta=\xi/\lambda,\quad \eta_*=C_\vartheta(E+D).
$$
In this display the whole matrix profile including the cutoff defines the multiplier. Odd sign terms cancel in its sum. For the sharp projection $\Pi_l$ to $b_0\le|\zeta|\le b_1$ in $l$ rows take $\vartheta=1$ on the band, $\beta_0=\min(1,b_0)$, $\eta_*\le\beta_0^2$. On the band $\mathcal G_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2=2D_0^2+R_s\ge\beta_0^2 I$ with $D_0=\operatorname{diag}(1,|D_x|/\lambda)$. For $d_s=(\lambda w_0,\mathrm i w_1)$ in the band set $y=\mathcal G_s^{-1}d_s$, $f_s=\mathcal A_s^*\Pi_2 y$. Then $\|f_s\|_2\le\beta_0^{-1}\|d_s\|_2$ and $\|y\|_2\le\|D_0^{-2}d_s\|_2$ since $\|D_0^{-2}R_s\|\le1$. The projected five rows equal $(d_s,\partial_x w_0)$ by differentiation. The full complementary output costs at most $\eta_*\|D_0^{-2}d_s\|_2$, even at zero spatial frequency. Conjugation interchanges $(\epsilon,\xi)$ and $(-\epsilon,-\xi)$ and negates the conjugated velocity row. The unique minimum norm lift therefore gives a real wave for real data.

## Dispersion and time restriction

Take events $(t,x),(s,y)$ after ordering them so $\tau=t-s\ge0$. Here $\tau$ denotes time separation. Put $r_x=|x-y|$, $S_0=\tau+r_x$, $F_0=\widetilde u(t,x,\omega)-\widetilde u(s,y,\omega)$ and $\sigma=E+D$. Transport backwards in coarse graph time from $x$ with velocity $\mathsf w$. Variation in a unit tangent direction solves the inhomogeneous equation with coefficient $\partial_x\mathsf w$ of integral $O(D)$ and forcing the tangent vector plus $O(\sigma)$. Hence $X_s=x-\tau\omega+r_1(\omega)$, $\|r_1\|_{C^1}\lesssim\sigma\tau$. For $Q_0=X_s-y$, the transported label $\partial_\eta\mathcal U$ changes between events by $(I_3+O(D))Q_0$ using the spatial segment at $s$. For the correction integrate $d(hc)$ on the straight spacetime segment. Its label gradient is the radial value times $\omega$ plus the spherical gradient. Thus, writing $\Delta_{st}$ for the event difference,
$$
\Delta_{st}\partial_\eta\widetilde{\mathcal U}=Q_0+O(D|Q_0|+S_0e_{st}),\qquad
e_{st}=\min\left(E M^{-\delta},\sqrt{\mathcal J_k([s,t])/(M\tau)}\right)
$$
at unit label, with just the first bound at $\tau=0$. This uses Cauchy–Schwarz in time, independently of any peak in $\Lambda$. Dotting with $\omega,\omega'$ gives $F_0,\partial_\theta F_0$ on a unit speed meridian. There is no derivative of the displayed error.

For $S_0>0$, $\nu\ge\lambda^{-1}$ and small $\alpha=\nu/S_0$, the strip $|F_0|\le\nu$ forces $r_x\ge\tau/2$. The unit normalization of $x-y+r_1(\omega)$ has Lipschitz constant $O(\sigma)$ and hence a pole $\omega_0$ fixed by that map. Write $x-y+r_1(\omega_0)=a\omega_0$, $a\simeq S_0$. At angle $\theta$ to this pole,
$$
Q_0=a\omega_0-\tau\omega+O(\sigma S_0\theta),\qquad
|Q_0|\lesssim S_0(\theta+\alpha+e_{st})\quad\text{on the strip}.
$$
For the second bound use $O(S_0\theta)$ for the perpendicular component, bound the parallel one by $\nu+O(D|Q_0|+S_0e_{st})$, and absorb. Consequently
$$
|\partial_\theta F_0+a\sin\theta|
 \lesssim S_0(\sigma\theta+D\alpha+e_{st}).
$$
The value estimate excludes $\theta\ge2\pi/3$, and also $\theta\le\pi/6$ when $r_x\ge2\tau$. In the remaining case $\tau>0$ and $\lambda S_0 e_{st}^2\le3\mathcal V\le3$. Dropping $\theta<C(\alpha+e_{st})$ costs area $O(\alpha^2+e_{st}^2)=O(\alpha)$. On the retained strip $\partial_\theta F_0\le-c S_0\sin\theta$. Clipping the function to $[-\nu,\nu]$ gives a nonincreasing absolutely continuous function on each retained meridian, since the clipped derivative vanishes off the strip. Integration with the spherical Jacobian $\sin\theta$ gives (10.2), including when $\tau=0$ via the large $r_x$ case.

For each sign separately, $\xi=\epsilon\lambda z\omega$ has measure $\lambda^3 z^2 dz\,d\omega$ and the rows have amplitudes $\vartheta(z)(1,-\epsilon z\partial_t\widetilde u,\mathrm i\epsilon z\partial_x\widetilde u)^T$. The product with the conjugated row at the second event times $z^2$ is bounded with two radial derivatives. Two radial integrations by parts and (10.2) bound any paired row kernel by
$$
C\lambda^3\sum_{m\ge0}2^{-2m}\min\{1,2^m/(\lambda S_0)\}
\lesssim\lambda^3/(1+\lambda S_0)
$$
with the volume bound at coincidence. Opposite signs would fail this test at $x=y$, $t+s=2t_*$ on the plane. They are summed after estimating the rows.

On a measurable observation set of length $d'$ use any measurable path $x(t)$ and Schur on the time kernel. The squared norm costs at most $C\lambda^2\log(1+\lambda d')$ by placing the set adjacent to $t$ on each side. Finite dense-set maximizers and monotone convergence give $L^2_tL^\infty_x$. For $p=p_t>2$, $1/p_x=1/2-1/p$, the interpolation parameter is $\beta=2/p=2/p_x'-1$. The spatial bound is $C_p\lambda^{2\beta}|t-s|^{-\beta}$ by the $L^2$ bound and the kernel. In the article's dyadic pairing the crossover is $2^{p_x'(n+l)/2}=A_1/A_2$. For time levels with $D_l=2^{lp'}|\{2^l\le g<2^{l+1}\}|$, integrating the kernel first on the lower level gives $C_p2^{-(p'-1)(n-l)}D_nD_l^{1-\beta}$ for $n\ge l$. This sums since $p'(2-\beta)=2$. Taking the square root gives $\lambda^{2/p}$. For $\lambda d'\le1$ use the row volume bound $\lambda^{3/2}$ and $L^2$ energy to obtain $\lambda^{3/p}(d')^{1/p}$. Together these give exactly $W_p(d')$ in (10.6).

## Transfer to arbitrary one-forms and slope blocks

**Spatial recovery.** Let $a=\lambda^{-1}$, $\Pi=\pi(D_x/\lambda)$ smooth with support $1/2\le|\xi|/\lambda\le2$. On any interval $P\subseteq I$ with $|P|\ge a$ use the cells, enlarged windows $W_C$ and means (11.3)–(11.4). Then $\omega_C=a\min_{W_C}\Lambda_j$, $\sum_C\omega_C^2\lesssim a\int_P\Lambda_j^2\lesssim\mathcal I(q,P)$ by bounded overlap. Write $L_p=|p_{\rm plane}|+E$ using the article's plane covector. Freeze $v=s_j(s_C,x)$ and $A=e^{(j)}(s_C,x)$ at the evaluating $x$. The relative current has zero divergence since $v$ is held constant and $dq=0$. The time density is $|q-v|^2/(2Q_p)+O(E|q-v|^2)$ by (3.9). The initial weighted norm is $O(\omega_C)$ by the high pass and the spatial gradient of $s_j$. Since $|\partial_y\Gamma_x|\le12\Gamma_x/a$, Gronwall for at most $9a$ propagates this size both ways. In the frame product, differences on the $U_{s_l}$ factors sum at cost $O(E)\sup_l\|\Delta s_l\|_{L^2(\Gamma_x)}$. On the other factors sum by parts against $\Delta s_l-\Delta s_{l-1}$. The coefficient variations are bounded by $C(d^{(1)}_{l+1}+d^{(2)}_l)$ with endpoint size $O(L_p)$. Lower scales use $\mathsf S_l\mathsf S_j=\mathsf S_l$ for $l<j$ and the uniform bound on $\Delta s_j$ from the weighted mean. Higher scales use weighted convolution directly. This proves the $O(L_p\omega_C)$ frame error without a factor $j$.

In the chord the integrated slope error costs $O(a\omega_C)$ in $L^2(\Gamma_x\,dy)$ by translation. With $\det A=\varrho_v^{-1}$ the frozen kernels have masses zero and one. Thus the normalization quotient $\alpha$ costs $O(L_p\omega_C)$ in the same weighted norm. The actual and frozen averaging kernels in $dh$ differ by $O(a^{-4}L_p\omega_C)$ there, including the coframe factors. Cauchy–Schwarz in $y$ and integration in the three spatial displacements yield (11.9) with $a^{-1}\int_W\mathcal A_a Z(s)\,ds$ for $W=W_C\cap[t-a,t+a]$.

For either conservative system (11.7), let $M^\alpha$ be its frozen matrices, $U=\Pi Z$, $R^\alpha=\Pi((\mathcal M^\alpha-M^\alpha)Z)$. Then $U'=U+(M^0)^{-1}R^0$ satisfies
$$
M^0\partial_t U'+M^l\partial_l U'
=\Pi\mathcal H+\partial_l(M^l(U'-U)-R^l).
$$
For fixed evaluating point the matrices are constant in the evolution variables. Projected spatial derivatives cost $a^{-1}$, the two endpoint errors cost $[R^0(s)]_x+[R^0(t)]_x$, and no time derivative of a coefficient is needed. The spatial kernels of the enlarged propagator for $|s-t|\le a$ are uniformly Schwartz at scale $a$ by smoothness on the rescaled annulus. For the resulting averaged symbol (11.11), at $(v,A)=(0,I_4)$ the two wave modes and the two transverse zero modes in (6.26) have singular values bounded below by $|\eta|^2\cos(3/4)\cos(3/16)$ on $1/4\le|\eta|\le3$. This persists with a fixed positive lower bound near the plane. Smoothly cutting off its inverse gives a spatial kernel majorized independently of the evaluating $x$. This proves (11.8). The inequality $\|\mathcal A_a f\|_{p_x}\lesssim\lambda^{3/p_t}\|f\|_2$ follows by convolution on $|f|^2$.

**Sources and time ordering.** For a general $G$, write $E_G(P)=\sup_P\|G\|_2$, $\mathcal F_G(P)=\|\mathfrak L G\|_{L^1_P L^2}$, $\mathcal E_P=E_G+\mathcal F_G$. The transfer ratio $\mathfrak S$ in transfer.tex lines 309–317 is finite before absorption by Bernstein at fixed $\lambda,I$. This covers every input frequency. Each half $P^\iota$ uses its inward average $G_*=e^{-T}\mathcal T(e^T G)$. Restoring the covector gives the two connection terms in (6.19). The input contraction of $e_c G(e_b)$ and its antisymmetrization give $f$ and $\Omega$, plus $G(\mathbf D_{e_c}e_b)$ and $G([e_c,e_b])$ with the appropriate contractions. All connection terms cost $O(B^2)$. The integrals of the three commutator coefficients in (6.15) at fixed displacement cost at most $\mathcal I(q,P)$ each. This gives (11.13) including $\mathcal F_{G_*}(P^\iota)\lesssim\mathcal F_G(P)+\mathcal I(q,P)E_G(P)$. The inward support avoids both input faces. Applying (11.8), summing squared observations over cells and using $\lambda^{3/p_t}\min(a,d')^{1/p_t}\lesssim W_{p_t}(d')$ gives (11.14).

For any $s\in P^\iota$, the flat average $H_*=\mathcal T^0G$ has profile $p_*(a\xi)=O(\min(|a\xi|^2,|a\xi|^{-2}))$ on every shifted slice. The longitudinal spatial inverse costs $\lambda/|\xi|$ for $\lambda w_0$, harmless even near zero. Use the band projection of the time row for $w_1$. The exterior tail costs $(b_0^2+b_1^{-2})E_G(P)$ with a band-independent constant. For the transverse trace use $|\xi|\cdot|\mathsf P_\perp\widehat G_{\rm sp}|=|\widehat\Omega_{\rm sp}|$ with the norm on $i<l$. Since $\sup_\xi |p_*(a\xi)|/|\xi|\lesssim a$, the time averaging cost $a^{-1}$ cancels, leaving $C\mathcal F_G(P)$. This step works with only an integrated curl.

For $R=G_*-d\psi_{f_s}$ use (9.10) with its full output and (3.2) on each side of $s$. The forcing integrates over the traversed time segment, bounded by the half's total. Thus
$$
\mathcal E_{P^\iota}(R)\le C\mathcal F_G(P)+\beta_* E_G(P),\qquad
\beta_*=C(b_0^2+b_1^{-2}+\delta_p+\mathcal I(q,I))
 +C_{\rm band}(E+D+\mathcal V).
$$
There is no retarded truncation of a dispersive kernel in this argument. The scalar observation uses (10.7) on the half and the remainder is again eligible for $\mathfrak S$. Divide the parent observation interval into $N$ equal source integrals, or equal lengths for zero total. Each of the $2N$ halves uses the same launch and the cost for the whole observation set. Short pieces use Bernstein. Since $p_t\ge2$, summing squares gives
$$
\mathfrak S\le C_{\rm band}\sqrt{2N}
 +C\big(\sqrt{2/N}+\sqrt{2N}\,\beta_*\big)\mathfrak S.
$$
The source coefficient is uniform in the band. Choose $N$ first, then the band, then the threshold in (11.1), including $\eta_*\le b_0^2$. The final coefficient can be made less than $1/2$. This is a fixed cost, with no additional frequency or time restart loss.

**The slope size.** Now on any $P\subseteq I$ let $D_j=\mathfrak D_j(P)$ and hold $w^0=\mathsf S_{j-4}w(t)$ fixed in time for $j\ge4$, zero otherwise. In (4.7) use one derivative for $l\le j$ and the undifferentiated estimate above $j$. For $|s-t|\le a$ this gives
$$
\|w(s)-w^0\|_2+a\|\partial_xw^0\|_2\lesssim D_j,\qquad
\|\Pi(\varrho\mathcal S)(s)\|_2\lesssim B(s)^2 D_j .
$$
For $j<4$ the minimum weight in $D_j$ is at least $1/8$. For $j\ge4$, (5.5) and $\min(1,x^2)\le x\min(1,x)$ give $\|(1-\mathsf S_{j-4})A'\|_2\lesssim L_p a D_j$ for the coefficients converting $w$ to the rows of $V_j$. The product of two low passes is supported in $|\xi|\le\lambda/4$. For short intervals $\|w^0\|_\infty\lesssim E/a$ suffices for the projected $L^2$ bound and Bernstein.

For longer intervals subtract $w^0$ before writing the conservative equation (11.21). The term $\partial_\alpha C^\alpha=O(B^2)$ multiplies the small difference. The frozen $C^l(v,A)\partial_l w^0$ vanishes after projection. Its coefficient error costs $L_p\omega_C\mathcal A_a(\partial_x w^0)$ in the first mean, integrated over at most $2a$. In the average on $w^0$ subtract the frozen convolution, which vanishes after projection. Both kernels have zero mass. The remaining $w^0(y+z)-w^0(y)$ costs $Ca\mathcal A_a(\partial_x w^0)$ in the weighted $L^2$ norm. This gives (11.22).

To multiply back by $A'$ one needs $\|w^0\|_\infty\lesssim\omega_C/a$. Write $w=\mathsf F(q,e)\partial_x(q-v)$ with $v$ fixed in the convolution. Both $\|\Gamma_x^{-1/2}\partial k_0(x-\cdot)\|_2$ and $\|\Gamma_x^{-1/2}k_0(x-\cdot)\|_6$ scale as $a^{-1}$ for the low kernel $k_0$. Integrating by parts uses (11.5), with $\|\partial_x\mathsf F\|_3\lesssim1$ from (5.6) for the second term. This pays for the high coefficient tail. Freeze $e$ on $\widetilde G_b=e^{-T}\mathcal T w_{\cdot b}$ and $A'$ on $w-w^0$ using (11.5). By (6.17) on each half $\mathcal E_{P^\iota}(\widetilde G_b)\lesssim D_j$ since the enlargement stays inside $P$. The spatial row bound is therefore
$$
\|\Pi V_j(t)\|_{p_x}\lesssim
\sum_b\|\Pi\widetilde G_b(t)\|_{p_x}
 +\lambda^{3/p_t}\big(L_p\omega_C+\mathcal I(q,W_C)\big)D_j .
$$
For $\lambda\Pi q$ invert the projected spatial gradient by a smoothly enlarged annular multiplier, bounded also on $L^\infty$. The first part of (11.2) controls the column term. The cell errors sum by the preceding square bound and $\sum_C\mathcal I(q,W_C)\lesssim\mathcal I(q,P)$. At $j=0$, $\mathfrak D_0(P)=\sum_l b_l(P)$ controls the full first derivative and slope in $L^2$ by (2.7), and the output ball costs $(d')^{1/p_t}$ by Bernstein.

## Optical count, improvement and lower order uses

For each $j\ge1$ form a partition of $K$ at increments $\eta_c$ of the integral of $M^2/\lambda+(\lambda/M^2)\Lambda_k^2+B^2$. Fix the finite profiles and exponents of counting.tex lines 58–68 before the thresholds. On each piece the preceding bounds apply with $C_0=2$, $C_1=1$ also at $M=1,\lambda$. Under (12.3) write $X_l=\mu_l\|q_l\|_{L^2_KL^\infty_x}^2$, $X=\sum_l X_l\le1$. Then
$$
N_{j,k}\le1+\eta_c^{-1}(X+M^2d/\lambda+\lambda\mathcal J_k(K)/M),\qquad
\mathcal J_k(K)\lesssim\sum_l2^{-|k-l|/2}X_l .
$$
The second estimate is weighted Cauchy–Schwarz on the convolution. For $X>0$, $A_k=2^{3k}d/\mathcal J_k(K)$ has successive ratios in $[4,16]$ by $\Lambda_k\le\Lambda_{k+1}\le2\Lambda_k$. The ratio of the two optical charges is $A_k/4^j$. If $A_0>4^j$ or $A_j\le4^j$ the boundary choice makes both charges at most $d/\lambda$ or $\mathcal J_j(K)$ respectively. Use $R_j=0$ there and at $X=0$ with $k=0$ in the zero case. Otherwise $A_k\le4^j<A_{k+1}$ and both charges are comparable to
$$
U(K)^{1/3}\mathcal V(K)^{2/3}=\lambda^{1/3}d^{1/3}\mathcal J_k(K)^{2/3}.
$$
Set $R_j=d^{1/3}\mathcal J_k(K)^{2/3}$. The half-open interval contains at most two powers of four. Hence $N_j\lesssim1+\lambda^{1/3}R_j$ and $\sum_j R_j^{3/2}\lesssim d^{1/2}X$. There is no extra charge for bursts or endpoints.

Each optical piece observes the original fields with size at most $\mathfrak D_j(K)$ or $\mathcal E_K(G)$. No wave is propagated through a change of launch time. For $N$ pieces and total observation length $d'$, concavity after squaring gives the endpoint cost $\lambda\sqrt{N\log(1+\lambda d'/N)}$. For $p_t>2$ sum the $p_t$ powers to get $\lambda^{2/p_t}\min(N,\lambda d')^{1/p_t}$. With $a=1/p_t<1/2$ and $d'=d$, $N_j\lesssim1+(\lambda d)^{1/3}$ gives (12.9),
$$
\mathcal W_j(a,d)=\mu_j^{7a/3}d^{a/3}\min(1,(\mu_j d)^{2a/3}).
$$
The ball gives $d^a$. For $c_j(K)=\mu_j^\gamma\mathfrak D_j(K)$, the two sequence kernels have decay exponents $1-\gamma,\gamma$ on the two tails, so $\|c(K)\|_{\ell^2}\lesssim H_\gamma(K)$ with the suprema taken first. For (12.11) at $7a/3=\gamma$ telescope the spatial $L^{p_x}$ powers. The quadratic remainder contributes $\|P_j Z\|_{p_x}^2$ after division by $\|Z\|_{p_x}^{p_x-2}$. Integration by parts in the linear term costs $\|P_j Z\|_{p_x}\sum_{l<j}2^{l-j}\|P_l Z\|_{p_x}$ after that division. This is summable by convolution, then the time triangle inequality applies in $L^{p_t/2}$. All these finite-exponent bounds use fixed exponents.

The last slope row gives
$$
X_j\lesssim\lambda^{1-2\gamma}c_j(K)^2 N_j\log(1+\lambda d/N_j),\qquad
X_0\lesssim d b_0(K)^2 .
$$
The constant count contributes $O(d^\rho)$ times the squared envelope since $1-2\gamma=-\rho$ and $1/3\le\rho\le1/2$. The excess power is $1/3-\rho=-2\Delta$. For $\Delta>0$, $\sup_\lambda\lambda^{-2\Delta}\log(1+\lambda d)\lesssim\Delta^{-1}d^{2\Delta}$. Pairing $R$ with $C_j^2$ in $\ell^{3/2},\ell^3$ gives for every output set $\mathcal A$
$$
\sum_{j\in\mathcal A}X_j\lesssim d^\rho
 \left(\|C\|_{\ell^2(\mathcal A)}^2+
 \Delta^{-1}X^{2/3}\|C\|_{\ell^6(\mathcal A)}^2\right).
$$
For all outputs Young's inequality absorbs $X/2$, leaving $O(\Delta^{-3}d^{3\rho}e_{\rm in}^6)$ in addition to the quadratic term. On each growing segment from $t_0$ this gives $X\le C(c^2\Delta+c^6)$ and $E\le Cc\sqrt\Delta$. Taking $c$ last makes these at most $1/2$ and $\varepsilon/2$. Continuity at either moving face follows from smoothness, with a uniform Sobolev norm of order greater than two on the given graph sufficient for convergence of the mass density series. No higher norm enters a constant. This excludes first contact. Use the full $J$ envelope to repeat the bound on every $K$, retaining $t_0$. The margin follows from (2.3) and $H^{5/3}\subset L^\infty$. If $e_{\rm in}\le c\Delta^{3/4}$ then $\Delta^{-3}d^{2\rho}e_{\rm in}^4$ is bounded.

For the later uses I checked the following interfaces.

- At $\Delta=0$, (12.9) gives the two graph rows of (14.5) with $\mu_j^{-\gamma}c_j(K)$, and an annular inverse on $dZ$ gives $\mu_j^{-1}\mathcal E_K(dZ)$. The scalar ball uses $Z\in L^6$ and (14.4), since $a_3\ge11/28>1/3$. In the prescribed shifts of $(2,2,3)/7$, the time reciprocals sum to one, the space reciprocals to one half, and shifting $1/28$ creates a gap $1/12$. The minima in the graph factors permit the extra $d^{2\Delta}$ for positive $\Delta$. The decay is bounded by $2^{-(|i-j|+|l-j|)/24}$, enough for square summation in $j$ of the convolution with $c(K)$. This works with $\mathcal I(q,K)\le1$ on $K$ itself.
- With $k_l=\lfloor2l/3\rfloor$ the fixed count gives $X_l\lesssim(1+l)c_l(K)^2(2^{-l/3}+d+\mathcal J_{k_l}(K))$ at equality. Together with the local mass convolution and the envelope this supplies (16.12)–(16.13). For $l\le\sigma_2j$ the gap to $\sigma_0j$ is at least $(\sigma_0-2\sigma_2/3)j>0$, yielding $\mathcal J_{k_l}\lesssim Y/(1+l)+2^{-(\sigma_0-2\sigma_2/3)j/2}X$ with $Y$ of short.tex line 225. The weighted trace controls $Y$ by absorption. For $l>\sigma_2j$ the weight gives $c_l^2\lesssim R_j(v)^2 2^{-(l-j)/16}$. This use requires the short trace hypothesis there. In (12.16) the transfer of the log weight at the full range uses $1/4-2\Delta\ge1/12$.
- For fixed positive gap, restricting (12.15) to $j\ge J_0$ and summing the squared envelope gives the kernel $2^{-\max(J_0-l,0)/4}$ in (14.22) and (15.8). The factor $d^\rho$ is retained. The first line of (13.2) uses (12.2) separately on the two unit halves.

## Stress tests and limits of this verdict

On every admissible plane $q=0$ gives $v=h=0$, $\Phi_\epsilon=x\cdot\xi-\epsilon(t-t_*)|\xi|$ even at nonzero physical shift. At $p=0$, for local profiles $A,h$ of $x\cdot\omega-t$ the flat parallel generator has $c=S=Vh=0$ and the two errors vanish. This is a local identity test only. On the plane choose a unit $L^2_\xi$ constant amplitude on a radial band where $\vartheta=1$ and a cap of aperture $c\theta$, $\theta=\min(1,(\lambda L_I)^{-1/2})$. Near $x=\epsilon(t-t_*)\omega_0$ for a cap centered on input direction $\omega_0$, the phase stays bounded by a small constant for longitudinal width $c/\lambda$ and transverse width $c/(\lambda\theta)$. The first row has size $\gtrsim(\lambda^3\theta^2)^{1/2}$ there. Its mixed norm is at least a constant times $(\lambda^3\theta^2L_I)^{1/p_t}$, testing both powers in (10.6) without claiming logarithmic optimality.

As an arithmetic test let disjoint bursts of the sequence $\sqrt{\mu_l}d_l(t)$ occur at single indices $n_b$ with squared time masses $x_b$. Then $\mathcal J_k=\sum_b2^{-|k-n_b|}x_b$, so $\sum_k\mathcal J_k\le3\sum_b x_b$. One burst realizes both extreme successive ratios $4,16$ on opposite sides of its scale. Simultaneous bursts are covered by the convolution bound. This tests counting independently of realizing a particular sequence by a graph.

I checked §§7–12 from the listed grants and the indicated later interfaces. I did not audit the proofs of the grants as separate claims, the construction, higher energies, full comparison or completion arguments, local uniqueness, assembly, maximal flow, historical references, or the TeX build. No external analytic theorem from the bibliography is used in this audit. The remaining unweighted equality problem is outside the strict claim. Repository checks and adjudication belong to the coordinator.

## Input fingerprints

SHA-256 prefixes use the first twelve uppercase hexadecimal digits. The style is listed separately from the article inputs.

| File | Locator and scope | SHA-256 prefix |
|---|---|---|
| [main.tex](../review/2026-12-27-publication-17-final/main.tex) | Article date and order of inputs | 3E142EB18A4E |
| [theorem.tex](../review/2026-12-27-publication-17-final/sections/theorem.tex) | §1 lines 10–47, definitions | 7BA10FD03844 |
| [introduction.tex](../review/2026-12-27-publication-17-final/sections/introduction.tex) | §1 lines 72–196, including (1.7) | 702644CE278D |
| [geometry.tex](../review/2026-12-27-publication-17-final/sections/geometry.tex) | §2 lines 13–153, 154–246, coefficients and frame grants | 13622645D624 |
| [traces.tex](../review/2026-12-27-publication-17-final/sections/traces.tex) | §2, inventory only | 651A0D6CA847 |
| [energy.tex](../review/2026-12-27-publication-17-final/sections/energy.tex) | §3 lines 12–45, 122–205, energy and density grants | 64824FCC7B06 |
| [sources.tex](../review/2026-12-27-publication-17-final/sections/sources.tex) | §4 lines 21–189, 292–336, 362–393, source and scale grants | F56409F9D2C0 |
| [reconstruction.tex](../review/2026-12-27-publication-17-final/sections/reconstruction.tex) | §5 lines 11–158, maps and coefficient grants | 49DC7541BDA3 |
| [propagation.tex](../review/2026-12-27-publication-17-final/sections/propagation.tex) | §6 lines 12–71, 177–416, 484–530, 546–630, grants | 45392886B548 |
| [rays.tex](../review/2026-12-27-publication-17-final/sections/rays.tex) | §7 lines 1–572, (7.1)–(7.27) | BCADC91BEE7B |
| [operators.tex](../review/2026-12-27-publication-17-final/sections/operators.tex) | §8 lines 1–424, (8.1)–(8.19) | 399F9EAFDD49 |
| [waves.tex](../review/2026-12-27-publication-17-final/sections/waves.tex) | §9 lines 1–281, (9.1)–(9.10) | 5A7BA2934920 |
| [dispersion.tex](../review/2026-12-27-publication-17-final/sections/dispersion.tex) | §10 lines 1–280, (10.1)–(10.10) | 6EC186B24448 |
| [transfer.tex](../review/2026-12-27-publication-17-final/sections/transfer.tex) | §11 lines 1–650, (11.1)–(11.23) | 5B2DAD19D718 |
| [counting.tex](../review/2026-12-27-publication-17-final/sections/counting.tex) | §12 lines 1–390, (12.1)–(12.16) | 740662B9B540 |
| [smooth.tex](../review/2026-12-27-publication-17-final/sections/smooth.tex) | §13 lines 19–37, 481–484, use only | 98B7E6FD008C |
| [comparison.tex](../review/2026-12-27-publication-17-final/sections/comparison.tex) | §14 lines 38–137, 484–504, uses only | 19407752ACB0 |
| [completion.tex](../review/2026-12-27-publication-17-final/sections/completion.tex) | §15 lines 290–305, use only | 61C5D5860187 |
| [short.tex](../review/2026-12-27-publication-17-final/sections/short.tex) | §16 lines 126–264, use only | E49073CD95F2 |
| [cones.tex](../review/2026-12-27-publication-17-final/sections/cones.tex) | §17, inventory only | 000FA001E00B |
| [assembly.tex](../review/2026-12-27-publication-17-final/sections/assembly.tex) | §18, inventory only | 93D1647589AA |
| [flow.tex](../review/2026-12-27-publication-17-final/sections/flow.tex) | §19, inventory only | A80940747C9A |
| [references.tex](../review/2026-12-27-publication-17-final/references.tex) | Bibliography, inventory only | 8A60E3F5EC12 |
| [krs.sty](../../tex/krs.sty) | Shared macros, outside the freeze | 96D39B73944D |
