# L59-01 · Energy and propagation in §§2–6

27 December 2026. Independent review of publication 17, final frozen copy.

**Verdict.** The article proves the stated one-form energy, separate dyadic time suprema and propagated envelope for a smooth exact graph from either face. I found no unsupported formula in §§2–6. In particular the full range $2/3\le\gamma\le3/4$ works, including the lower endpoint used in §16. The distinction between the two weight conditions is essential. Reconstruction in §5 includes zero gaps. The displacement bound in §4 and propagation in §6 require positive gaps. The actual envelope has gaps at least $1/8$.

These are estimates **on a given graph**. They are uniform in smooth exact approximants satisfying the same hypotheses, with the mass dependence below. They alone give no bound for the mass from unrestricted $H^{5/3}$ slope data. I used the frozen text and standard calculus, Fourier and Sobolev estimates. I checked the later requests for these estimates separately. I have not certified the optical, construction, comparison or global assembly arguments as a whole.

## Scope and conventions

Take $|p|\le A_1$, $Q_p\ge q_1>0$ and $0<|J|\le1$ in the slice-preserving chart of geometry, lines 34–75. The exact perturbation slope is $q=dF\in C(J,H^\infty)$, $E=\sup_J E_t\le\varepsilon$, $E_t=\|q(t)\|_{H^{1+\gamma}}$. Time derivatives at faces are inward traces. Unless a measure is given, use $dx,dt$ and positive component lengths. Set $\delta=\gamma-1/2\in[1/6,1/4]$ and $\delta_p=(|p|+E)E$. Bounds allow the fixed plane bounds and cutoff profiles. I indicate additional parameter dependence below.

With the unitary spatial Fourier transform, $\mathsf S_j=\chi(-\mathrm i\partial_x/2^j)$, $P_j=\mathsf S_j-\mathsf S_{j-1}$, $\mathsf S_{-1}=0$. These act on the normalized spatial slices, with the corresponding physical convention in the theorem. There is no time cutoff. For $j\ge1$ the support lies in $\mu_j/2\le|\xi|\le2\mu_j$, $\mu_j=2^j$. Plancherel, finite overlap and the partition of unity give the square norm equivalence even if the profile is not monotone. The operators in §§2–6 are ordinary multiplication, these spatial multipliers, and an explicitly normalized spacetime integral. In particular the ordered products for the frame do not need a symbolic quantization rule.

Use $q_j=P_jq$, $s_j=\mathsf S_jq$, $d_j=\|q_j\|_\infty$, $B^2=\sum_j\mu_j d_j^2$, $\mathcal I(q,I)=\int_I B^2\,dt$, $\Lambda_j=\sum_k\min(\mu_j,\mu_k)d_k$. Here $s_{-1}=0$. The outputs to check are
$$
\begin{aligned}
b_l(I)&=\mu_l\sup_I\|q_l\|_2+\sum_{\alpha=0}^3\sup_I\|\partial_\alpha q_l\|_2,\\
\mathfrak d_a(v)&=\sum_l\min(1,a\mu_l)v_l,\qquad
\mathfrak D_j(I)=\mathfrak d_{1/\mu_j}(b(I)),\\
H_{\gamma,\omega}(I)&=\|(\omega_l\mu_l^\gamma b_l(I))_l\|_{\ell^2},\qquad
W_{\gamma,\omega}(I)=\|(\omega_l\mu_l^\gamma\sup_I\|P_l w\|_2)_l\|_{\ell^2}.
\end{aligned}
$$
Here $w_{ab}=\Theta(e_a,e_b)$. The derivatives of the frame enter before the frequency sums.

## §2 · Geometry, solved equation, frame and rough traces

**Chart and equations** (geometry 21–152). Completing the square gives $D_p^2\beta_p=p_0p'$ and $-n_p^2+\beta_p^TD_p^2\beta_p=-1+p_0^2$, hence $C_p^TmC_p=m+p\otimes p$, $\det C_p=\sqrt{Q_p}$. The map $t=n_p\tau$, $x=D_p(z+\beta_p\tau)$ preserves the graph slices and their future unit normal. In physical coordinates $n^2=Q/(1+|P'|^2)$ and the shift is $P_0P'/(1+|P'|^2)$. In the normalized chart $T=-nHdt$, $n^{-2}=-H^{00}$, $\beta_{\rm sh}^i=n^2H^{0i}$ and
$$
dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g,\qquad
\varrho=\sqrt{Q(P(q))/Q_p}=a_0/a_q.
$$
The rank-one inverse in the physical chart gives the determinant and the margin by continuity on the compact plane family. For instance the allowed tilt $p=(2,2,0,0)$ when the bounds include it has $Q_p=1$, $n_p=1/\sqrt5$, $\beta_p^1=4/5$, $H_{\rm ph}^{11}=-3$. The normalized inverse at $q=0$ is still $m^{-1}$. Positivity of the physical spatial block of the inverse would have failed here.

For $\ell=C_p^{-T}p$ the tangent map is $\mathcal E_v h=(C_p^{-1}h,(\ell+v)(h))$. Pairing the ambient vertical unit $Z$ with this map and the upward normal $\nu_v=a_v(-m^{-1}P(v),1)$ gives $Z=\mathcal E_vU_v+a_v\nu_v$, $U_v=H_v(\ell+v)$, $1-(\ell+v)(U_v)=a_v^2$. Thus for closed $v$ the connection matrix in slot $\alpha$ is $U_v\otimes\partial_\alpha v$ and $\Theta_v=a_v\partial v$. The graph flux differentiated in its slope is $Q^{-1/2}(m^{-1}-Q^{-1}m^{-1}P\otimes m^{-1}P)$. The exact equation gives $H^{\alpha\beta}\partial_\alpha q_\beta=0$, harmonic coordinates, and
$$
\partial_tq_i=\partial_i q_{\rm t},\qquad
\partial_tq_{\rm t}=-\frac{2H^{0i}\partial_iq_{\rm t}+H^{ij}\partial_iq_j^{\rm sp}}{H^{00}} .
$$
Write this as $\partial_tq=A^i(q)\partial_iq$. In the first equality $q_i$ is a spatial component. Below subscripts on whole slopes denote frequency.

For the curvature order $\mathbf R(X,Y,U,V)=\mathbf g(X,([\mathbf D_U,\mathbf D_V]-\mathbf D_{[U,V]})Y)$, commute the ambient derivatives in $\mathbf D_\alpha\mathcal X_\beta=\Theta_{\alpha\beta}\nu$, using $\partial_\alpha\nu=-\Theta_\alpha{}^\rho\mathcal X_\rho$. Tangential projection gives $\mathbf R_{\alpha\beta\mu\nu}=\Theta_{\alpha\mu}\Theta_{\beta\nu}-\Theta_{\alpha\nu}\Theta_{\beta\mu}$. The normal projection gives Codazzi. Contraction gives $\mathbf{Ric}=-\Theta H\Theta$ and $\mathbf D^\alpha\Theta_{\alpha\beta}=0$. This retains $\mathbf{Ric}_{LL}=-H(\Theta(L,\cdot),\Theta(L,\cdot))$ for $L=bHdu=T+N$, $b^{-1}=-T(u)$, with flat phase $x\cdot\omega-t$.

The height component of $\square_{\mathbf g}\nu=-\Theta_{\alpha\beta}\Theta^{\alpha\beta}\nu$ gives the signed Jacobi identity for $a_q$. Since $\partial_\alpha(\varrho H^{\alpha\beta})=0$ and $\varrho a_q=a_0$,
$$
\partial_\alpha(a_q H^{\alpha\beta}\partial_\beta v)
=a_q\square_{\mathbf g}v+2H(da_q,dv)
=(\square_{\mathbf g}+\Theta_{\alpha\beta}\Theta^{\alpha\beta})(a_qv).
$$
The left side is the conjugated vertical linearization. The scalar wave and the Jacobi equation thus have distinct sources. No step applies the harmonic-coordinate reduction to $s_j$.

**First time derivative** (geometry 219–268). Write $f_k=\mu_k^{1+\gamma}\|q_k\|_2$, $c_k=\sqrt{\mu_k}d_k$. Then $\|f\|_{\ell^2}\lesssim E_t$ and $d_k+\|\partial_xq_k\|_3\lesssim\mu_k^{-\delta}f_k$. Summation gives $\|\partial_{t,x}q\|_3\lesssim E_t$ by the solved row. For a coefficient $A=A^i(q)$ multiplication on $H^1$ costs $C(\|A\|_\infty+\|\partial_x A\|_3)$ by $H^1\subset L^6$. A block from $k$ to $l\ge k$ therefore costs $C2^{k-l}$ on $L^2$ and the adjoint gives $C2^{l-k}$ for $k>l$ with enlarged input multipliers. Multiplying by $2^{\gamma(l-k)}$ leaves decay at least $1/4$ in either direction. This proves $\|\partial_t q\|_{H^\gamma}\lesssim E_t$ and $\sum_k\|\partial_t q_k\|_3\lesssim E_t$.

For $k>j$ the essential identity is
$$
\mathsf S_j(A\partial_iq_k)=\partial_i\mathsf S_j(Aq_k)-\mathsf S_j((\partial_i A)q_k).
$$
The differentiated kernel in $L^1$ and the kernel in $L^{3/2}$ both cost $C\mu_j$, giving $C\mu_j d_k$ including the ball. Below the cutoff the cost is $C\mu_k d_k$. Thus
$$
\|\partial_{t,x}s_j\|_\infty\lesssim\Lambda_j
\lesssim\min(\mu_j^{1-\delta}E_t,\sqrt{\mu_j}B),\qquad
d_j\Lambda_j=c_j\sum_k2^{-|j-k|/2}c_k .
$$
The latter identity gives $\sum_{j>l}d_j\Lambda_j\lesssim B B_{>l}$ including $k\le l<j$, by discrete convolution and Cauchy–Schwarz.

**Full covariant derivative** (geometry 270–354). Put $v=s_j$, $v_-=s_{j-1}$, $z=q_j$ and use $R_j=I-U_v\otimes z$, $Y_j=R_jY_-$ with $Y_{-1}=I$. For arbitrary initial column $h$,
$$
\mathcal E_vY_jh-\mathcal E_{v_-}Y_-h=a_v\nu_v z(Y_-h),\qquad
G_j-G_-=-a_v^2(z^TY_-)^T(z^TY_-).
$$
The removed normal is spacelike. Ordered subproducts are bounded by $\exp(C\delta_p)$, $Y_j=I+O(\delta_p)$, $G_j=m+O(E^2)$. For every derivative $\partial$, let $D_j=\partial Y_j+(U_v\otimes\partial v)Y_j$. Direct differentiation gives
$$
\begin{aligned}
U_v-R_j U_{v_-}&=a_{v_-}^2H_v z,\qquad
\partial U_v+\partial v(U_v)U_v=a_v^2H_v\partial v,\\
\partial R_j+(U_v\otimes\partial v)R_j
 &=U_v\otimes\partial v_- -a_v^2(H_v\partial v)\otimes z,\\
D_j-R_jD_-&=
\big(a_{v_-}^2(H_v z)\otimes\partial v_-
      -a_v^2(H_v\partial v)\otimes z\big)Y_- .
\end{aligned}
$$
The first identity follows by applying $\mathbf g_v R_j=\mathbf g_{v_-}+z\otimes(\ell+v_-)$ to $U_{v_-}$. In the second line $-U_v\otimes\partial z$ cancels. Iteration gives $\|D_j\|_\infty\lesssim\min(B^2,E_t\Lambda_j)$. The latter bound controls $(R_j-I)D_-$, so $\|D_j-D_-\|_\infty\lesssim d_j\Lambda_j$.

The analytic $C_j^{\rm fr}=(m^{-1}G_j)^{-1/2}$ is $m$-self-adjoint and $(C_j^{\rm fr})^TG_j C_j^{\rm fr}=m$. Proximity to $I$ gives the orientations. Metric compatibility makes $\partial G_j=D_j^T\mathbf g_vY_j+Y_j^T\mathbf g_vD_j$. Hence $K_j=\mathbf D^{s_j}e^{(j)}$ is linear in $D_j$ with coefficient changing by $O(d_j)$. The same increment estimate holds for $K_j$ in every slot. It gives $\|\mathbf D e\|_\infty+\sup_j\|K_j\|_\infty\lesssim B^2$ and tail $O(B B_{>l})$. Also $\sum_j\|\partial R_j\|_3\lesssim E_t\sum d_j+(|p|+E_t)\sum_j\|\partial q_j\|_3\lesssim\delta_p$. The product rule and normalization preserve this bound and give $e^{(j)}=I-\ell^\sharp\otimes s_j+O(E^2)$ by retaining the first product term. The metric, lapse, shift and density estimates follow by composition. Higher norms enter smooth convergence only, since repeated solved differentiation gives rapid block decay in each fixed derivative.

An algebraic check at $p=0$ uses $q=\sigma(x^1-t)\xi$ with $\xi=d(x^1-t)$, a local exact null profile. Set $M_\xi=m^{-1}\xi\otimes\xi$, so $M_\xi^2=0$. With $s_j=\sigma_j\xi$ the normalized product is $e^{(j)}=I-\sigma_j^2 M_\xi/2$, since $\sum_{l\le j}\sigma_l\Delta\sigma_l=(\sigma_j^2+\sum_{l\le j}|\Delta\sigma_l|^2)/2$ and the Gram normalization removes the sum of squares. Thus $\partial e^{(j)}+\sigma_j\partial\sigma_j M_\xi e^{(j)}=0$. This checks the sign even when coordinate derivatives are large. The profile is used only to test the algebra since it lacks transverse $L^2$ decay.

**Rough traces** (traces 7–57). On each smaller physical cylinder put $P=(v,w')$, $\pi=-v/\sqrt Q$. Spatial chain rules on the bounded separated range and distributional mixed derivatives give
$$
\partial_\tau(\pi,w')=(-\operatorname{div}_z(w'/\sqrt Q),\partial_z v)\in L^\infty_\tau L^2_z .
$$
The inverse $v=-\pi\sqrt{1+|w'|^2}/\sqrt{1+\pi^2}$ is Lipschitz there. Time integration gives continuous local $L^2$ traces. Compactness in the weak topology of bounded $H^r$ sets and uniqueness of the $L^2$ limit give weak continuity, then interpolation gives strong continuity below $r$ including some order $>3/2$. Therefore the displayed right side is continuous into local $L^2$. The inverse difference quotient has a uniformly convergent averaged differential, yielding $C^1_\tau L^2_z$ locally for $P$. Expansion now gives the physical solved row up to both faces. The height is recovered locally by convergence of mollified gradients and the scalar average fixed by its distribution. This argument uses no small graph hypothesis.

## §3 · Signed energy, curl and the low frequency

**One-form estimate** (energy 12–120). For real $G$ write $(f,\Omega)=(\mathbf D^\alpha G_\alpha,dG)$, $S=G\otimes G-\mathbf g H(G,G)/2$ and $\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$. The exact identity is
$$
\varrho^{-1}\partial_\alpha(\varrho\mathfrak j^\alpha)
=-fG(e_0)-G^\alpha e_0^\beta\Omega_{\alpha\beta}
-S^{\alpha\beta}\mathbf D_\alpha(e_0)_\beta .
$$
Only the last contraction can replace the derivative by half the deformation tensor. The curl below requires the full connection. In an orthonormal slice basis write $e_0=\eta T+vE_1$, $\eta^2-v^2=1$. For $h=G(T)$, $h_i=G(E_i)$,
$$
2S(T,e_0)=\tfrac12(\eta+v)(h+h_1)^2+\tfrac12(\eta-v)(h-h_1)^2+\eta(h_2^2+h_3^2).
$$
Thus $D=2\varrho\mathfrak j^0\simeq |G|^2$ and $D\,dx=2S(T,e_0)d\mu_g$. With $z_a=G(e_a)$ the current $2\mathfrak j=|z|^2e_0-2z_0\sum_i z_i e_i$ is future causal or zero. This yields $|V|\le(|\beta_{\rm sh}|+n\|g^{-1}\|_{\rm op}^{1/2})D\le2D$ for $V=2\varrho\mathfrak j^{\rm sp}$, and $|D-|z|^2|\lesssim\delta_p|G|^2$. All bounds add for real and imaginary parts and arrays, using Cauchy–Schwarz in the entries.

From a single finite trace at $s$, take $t=s\pm\sigma$. The derivative of $\int\vartheta(|x|-R+2\sigma)D\,dx$ has boundary integrand $\vartheta'(2D\pm V\cdot x/|x|)\le0$. The bulk is bounded by the integral against the cutoff of $C(B^2|G|^2+|G||\mathfrak L G|)$. Dividing by twice the regularized square root, integrating, removing the regularizer and exhausting space gives
$$
\sup_J\|G\|_2\lesssim e^{C\mathcal I(q,J)}
(\|G(s)\|_2+\|\mathfrak L G\|_{L^1_J L^2_x}).
$$
This justifies fixed spatial exhaustion with error $O(R^{-1}\int_J\|G\|_2^2dt)$. The global square root then has absolute increments bounded by $C\int_I(B^2\|G\|_2+\|\mathfrak L G\|_2)dt$. Its difference from $\|z\|_2$ is $O(\delta_p\|G\|_2)$ on each face. This gives the unit starting coefficient used in §6. Continuity on balls and of total energy gives locally uniform smallness of the remaining spatial tails at each time, hence strong $L^2$ continuity.

**Columns** (energy 122–169 and sources 123–141). For $G^{(b)}=\Theta(\cdot,e_b)$, symmetry and vanishing trace of $\mathbf D\Theta$ leave
$$
f_b=H^{\alpha\beta}\Theta(\partial_\beta,\mathbf D_\alpha e_b),\qquad
\Omega^b_{\alpha\beta}=\Theta(\partial_\beta,\mathbf D_\alpha e_b)-\Theta(\partial_\alpha,\mathbf D_\beta e_b).
$$
For $e_c w_{ab}$ there are two frame terms $\Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b)$. Both survive in the scalar trace and curl combinations, including $\Theta([e_c,e_a],e_b)$ in the latter. Restoring the covector removes the first frame term by the coframe connection. The scalar and covector sources both cost $CB^2|w|$ in positive components. The solved row gives $|w|\simeq|\partial_xq|$. The summed column energy obeys $|\mathcal E'|\lesssim B^2\mathcal E$.

**Undifferentiated slope** (energy 171–205). With $c=Q_p^{-1}$ and $A=1+m^{-1}(\ell,v)$, the rank-two determinant gives $\varrho_v^2=A^2+c\,m^{-1}(v,v)$ since $m^{-1}(\ell,\ell)=1-c$. For $R=\varrho_v-A$,
$$
dR=\varrho_v^{-1}(c\,m^{-1}v-R\ell^\sharp),\qquad
\partial_\alpha\big(\delta^\alpha_0 R(q)-q_{\rm t}R_{v_\alpha}(q)\big)=0 .
$$
Indeed $\operatorname{div}_{t,x} dR(q)=0$ by the flux equation and $\partial_t q_\alpha=\partial_\alpha q_{\rm t}$. This is a coordinate density. Its time component is $c|q|^2/2+O(\delta_p)|q|^2$, with Euclidean $|q|$ and $c$ bounded below. The flux is $O(|q|^2)$. Exhaustion proves the $1+C\delta_p$ estimate in both directions.

## §4 · Two differentiations and translations

**Acceleration** (sources 21–119). The differentiated equation reads
$$
\partial_t^2 q=\partial_i(A^iA^h\partial_hq)
+dA^i[\partial_tq]\partial_iq-dA^i[\partial_iq]\partial_tq .
$$
At $M=\mu_j$, the output derivative of the divergence costs $CM\Lambda_j$ by the first time estimate with coefficient $A^iA^h$. In the remainder substitute the solved row again, keep the smooth coefficient intact and order the spatially differentiated inputs by $n\le k$. For $k\le j$ the sum is $O(\Lambda_j^2)$. For $k>j$, in both placements, the output $L^2$ kernel and $L^2,L^\infty$ factors cost
$$
CM^{3/2}\sum_{k>j}\mu_k^{-\delta}f_k
\sum_{n\le k}2^{-(k-n)/2}c_n
\lesssim M^{3/2-\delta}E_tB.
$$
The low contribution has the same bound by the two estimates for $\Lambda_j$. Therefore $\|\partial_{t,x}^2s_j\|_\infty\lesssim M^{3/2}B$, the mixed rows following also by spatial Bernstein.

For the estimate independent of $B(t)$ assume $E_t>0$ and set $M_*=M^{3/2}E_t^{-3}$. For $k>j$ and $\mu_n\le\min(\mu_k,M_*)$ sum the low derivative at cost $C\min(\mu_k,M_*)\Lambda_j/M$. With $\gamma\ge2/3$ the remaining sum is
$$
CM^{1/2}\Lambda_j\sum_{k>j}\mu_k^{-2/3}f_k\min(\mu_k,M_*)
\lesssim M^{1/2}\Lambda_j E_tM_*^{1/3}=M\Lambda_j.
$$
For both inputs above $M_*$ use the $L^\infty$ kernel against an $L^1$ product. This costs $CM^3 E_t^2 M_*^{-4/3}=CM E_t^6$. The low part is $\lesssim M\Lambda_j$. Thus $\|\partial_t^2s_j\|_\infty\lesssim M(\Lambda_j+E_t^6)$ even at $M=1$. The zero slope on a slice gives zero by the solved equations.

**Connection and source differences** (sources 143–290). The algebraic row $V^{[j]}=A^i(s_j)\partial_i s_j$ reconstructs $\Theta^{[j]}$. The connection $K_j$ uses $\partial_t s_j=\mathsf S_j\partial_tq$. Their difference is allowed. The scalar trace and curl source multiplied by $\rho_*\in\{1,\varrho\}$ has approximant
$$
(w^{[j]},V^{[j]})=\mathcal A(s_j,Y_j)[\partial_xs_j],\qquad
\mathcal F^{[j]}=\mathcal C(s_j,Y_j)[D_j,\partial_xs_j].
$$
Differentiate the displayed transport identity in §2 once more. In every pair of slots, including time twice, differentiating $R_k$ on the left costs $C\Lambda_k E_t\Lambda_k$. Each second derivative on the right is paired with $q_k$. Other terms cost $C\Lambda_k^2$. Consequently
$$
\|\partial D_k-R_k\partial D_{k-1}\|_\infty
\lesssim \Lambda_k^2+d_k\mu_k^{3/2}B\lesssim\mu_kB^2 .
$$
Bounded ordered products and $\sum_{k\le j}\mu_k\le2M$ give $[D_k]_{j,\infty}\lesssim B^2$ for $k\le j$, where the bracket includes the value and $M^{-1}$ times one derivative.

For spatial brackets put $\zeta_j=\alpha_j=\mu_j\|q_j\|_2$, and for full brackets put $\zeta_j=\beta_j=\alpha_j+\sum_\alpha\|\partial_\alpha q_j\|_2$. Spatial Bernstein gives $M[q_j]_{j,2}+[\partial_x q_j]_{j,2}\lesssim\zeta_j$. For $k=j,j-1$ the brackets of $s_k,Y_k$ are bounded, those of $\partial_xs_k$ cost $C\Lambda_j$, those of $\partial_{t,x}s_k$ at most $C\sqrt M B$. The last increment $\Delta_jY=-(U_{s_j}\otimes q_j)Y_{j-1}$ thus has $L^2$ bracket $O(\zeta_j/M)$, also for both coefficient maps by integrating their differentials. The undifferentiated $q_j$ in every term of $\Delta_jD$ gives
$$
\begin{aligned}
{}[\Delta_jD]_{j,2}&\lesssim(\zeta_j/M)(\sqrt M B+B^2),\\
{}[\Delta_j w]_{j,2}+[\Delta_jV]_{j,2}&\lesssim\zeta_j(1+\Lambda_j/M),\\
{}[\Delta_j\mathcal F]_{j,2}
&\lesssim\zeta_j\left(B^2\Lambda_j/M+(\sqrt M B+B^2)\Lambda_j/M+B^2\right)
\lesssim\zeta_jB^2.
\end{aligned}
$$
The last inequality uses $\Lambda_j/M\lesssim E_t$ and $\Lambda_j/\sqrt M\lesssim B$. No block $L^2$ estimate on $\partial_t^2q_j$ was used. Rapid decay of $\beta_j$ gives absolute convergence through one derivative on each fixed smooth graph.

**Translation and frequency sums** (sources 292–457). For fixed $h=(\tau,z)$, $|h|\le C_0a$, integrate each increment on the straight segment if $a\mu_l\le1$, using the two endpoints otherwise. Since $(I\cap(I-\tau))+s\tau\subset I$ for $0\le s\le1$, either sign gives
$$
\sup_{t\in I_\tau}\|\delta_h w(t)\|_2\lesssim\mathfrak d_a(b(I)),\quad
\int_{I_\tau}\|\delta_h\mathcal F(t)\|_2dt
\lesssim\int_I B^2\mathfrak d_a(\beta(t))dt
\le\mathcal I(q,I)\mathfrak d_a(b(I)).
$$
The displacement supremum is outside the source integral. For an $a^{-4}$ kernel, integrate in $h$ last. In the field estimate, the extra factors $B(t)^2,B(t+\tau)^2$ and $a^{-1}\int_{I\cap[t-a,t+a]}B^2$ have combined integral at most $4\mathcal I(q,I)$ at fixed displacement. An abstract bump of mass one and width $\epsilon\ll a$ in an interior time interval has translated differences with uniformly bounded $L^1$ norms but an $L^1$ norm of their pointwise supremum $\gtrsim a/\epsilon$. The proof avoids that interchange.

For $0<\omega_j\le1$ let $\omega_j/\omega_l\le2^{\nu_+(j-l)_++\nu_-(l-j)_+}$ with $\nu_\pm\ge0$. Write $\eta_+=1-\gamma-\nu_+$, $\eta_-=\gamma-\nu_-$, $\kappa=\min(\eta_+,\eta_-)>0$. In the map $v\mapsto(\mathfrak d_{\theta/\mu_j}(v))_j$ on $\ell^2$ weighted by $\omega_j\mu_j^\gamma$, the bound on diagonal $n=l-j$ is
$$
\theta2^{\eta_+n}\quad(n\le0),\qquad
\min(1,\theta2^n)2^{-\eta_-n}\quad(n>0).
$$
Splitting at $\log_2(1/\theta)$ gives total cost $C(\theta/\eta_++\theta^{\eta_-}/\eta_-)$ since $1-\eta_-\ge1/4$. For an increment at $l$, output $P_j$ costs $\min(1,\mu_l/\mu_j)$ times its spatial bracket, including $j=0$. Apply this to $\Delta_l V$ before estimating $\beta_j$, using $\partial_t q_j=P_j\sum_l\Delta_lV$. Thus $\beta_j+\|P_jw\|_2\lesssim\mathfrak d_{1/\mu_j}(\alpha)$, and the same for $\|P_j\mathcal F\|_2$ with factor $B^2$. This closes the slice bounds without using $\beta$ on both sides. Minkowski gives the last weighted source estimate with $\theta^{\eta_-}$ inside the bound and $B^2$ integrated once.

At $\eta_+=0$ take $\omega_j=\min(1,2^{(1-\gamma)(j-N)})$ and input supported at zero. At $\eta_-=0$ take $\omega_j=2^{-\gamma j}$ and input supported at $N$. With $\theta=1$ all weighted outputs $0\le j\le N$ in each test equal the weighted input amplitude. The norm ratio is at least $\sqrt{N+1}$. This rules out extending the displacement inequality uniformly to these boundaries. It gives no counterexample to the asserted graph estimates.

## §5 · Reconstruction, including the closed weight conditions

**Coefficient regularity** (reconstruction 46–158). For $A=A(q,e)$ let $D_A=|p|+E_t$ for the listed geometric maps and their products and $D_A=1$ in general. In the scaled spatial $C^2$ product norm of lines 99–106,
$$
|Y_l-I|_l\lesssim (|p|+E_t)E_t,\quad |U_{s_l}|_l\lesssim |p|+E_t.
$$
Indeed the scaled norm decreases with $l$ and $\sum_{k\le l}|R_k-I|_l\lesssim (|p|+E_t)\sum_kd_k$. For $\mathcal O(v,Y)=Y(m^{-1}Y^T\mathbf g_vY)^{-1/2}$ integrate the differential of $A(v,\mathcal O(v,Y))$ along the segment of the two successive arguments and apply it to $(h,-(U_{s_l}\otimes h)Y_{l-1})$. This defines $M_l$ with $A_l-A_{l-1}=M_lq_l$. The geometric slope differentials cost $O(|p|+E_t)$ since $d\log a_v[h]=-h(U_v)$ and $d\mathbf g_v$ contains $\ell+v$. The $Y$ differential is paired with $U_{s_l}$. A positive order scaled derivative of a segment argument costs $O(E_t)$. Three bounded derivatives suffice for $|M_l|_l\lesssim D_A$. By Bernstein the increment in $L^2$ or $L^\infty$ with up to two scaled spatial derivatives costs $CD_A\|q_l\|_{p'}$.

Output $P_j$ thus gives the kernels $2^{-(1+\gamma)(l-j)}$ for $l\ge j$ and $2^{-(1-\gamma)(j-l)}$ for $l<j$ in $H^{1+\gamma}$. Spatial differences use $\sum_l\mu_l^{-\delta}\min(1,a\mu_l)\lesssim a^\delta$. This proves $\|A-A_*\|_{H^{1+\gamma}}+[A]_{C^\delta}\lesssim D_AE_t$ also for partial products, before time suprema.

**Spatial commutator** (reconstruction 160–246). Set $K_A=\sup_I D_AE_t$, $v_k=P_kv$. For $|j-k|\le3$ use the $\delta$ moment of the kernel against $A(y)-A(x)$, costing $CK_A\mu_j^{-\delta}\|v_k\|_2$. Otherwise $P_jv_k=0$ and only $3\mu_h/8\le|\xi|\le17\mu_h/8$, $h=\max(j,k)$, contributes from $A$. Its $L^2$ norm is at most $CK_A\mu_h^{-1-\gamma}$. The two far bounds for $\|[P_j,A]v_k\|_2$ are
$$
CK_A\|v_k\|_2
\begin{cases}
\mu_j^{-1-\gamma}\mu_k^{3/2},&k<j-3,\\
\mu_k^{-1-\gamma}\mu_j^{3/2},&k>j+3.
\end{cases}
$$
The first uses Bernstein on $v_k$, the second $L^1$ for the product and the output kernel in $L^2$ down to $j=0$. After multiplying by $\mu_j^{\gamma+\delta}\mu_k^{-\gamma}$ the exponents are $3/2-\gamma$ and $1+2\gamma$. The allowed weight quotient leaves at least $1/2$ and $1+\gamma$, even for $\eta_\pm=0$. Take each time supremum before convolution on $\ell^2$. Adding $(A-A_*)P_jv$ gives the multiplier bound.

The exact maps $w=e^T a_q(\mathsf C_q\partial_xq)e$, $\Theta=e^{-T}we^{-1}$, $\partial q=a_q^{-1}\Theta$ close the two-way comparison by projection onto spatial rows and $w=e^T\Theta e$. For $j\ge1$, $\mu_j\|q_j\|_2\simeq\|\partial_xq_j\|_2$. The ball needs
$$
\sup_I\|P_0q\|_2\le\|P_0q(t_*)\|_2+|I|\sup_I\|P_0\partial_tq\|_2 .
$$
Thus $H_{\gamma,\omega}(I)\simeq\|q\|_{X_{1+\gamma,\omega}(I)}\simeq\omega_0\|P_0q(t_*)\|_2+W_{\gamma,\omega}(I)$ for any $t_*\in I$, including a singleton. Separate row suprema cost a finite dimensional constant.

## §6 · From the chord to propagation

**Simultaneous variation** (propagation 47–175). For $a=\mu_j^{-1}$, $h=y'-y=(\tau,z)$, $v=s_j(y)$, $e_*=e^{(j)}(y)$, let $\mathcal B_j=\mathcal E_{s_j}e^{(j)}$, $\mathcal B=\mathcal E_qe$, $\mathcal P_y=m^{-1}\mathcal B_j(y)^T\bar m$. This signed projection kills $\nu_v$ and $\mathcal P_y\mathcal E_v=e_*^{-1}$. With $\epsilon_F=F(y')-F(y)-v(h)$,
$$
\begin{aligned}
a\theta_j&=\mathcal P_y\Delta\mathcal X=e_*^{-1}(h+U_v\epsilon_F),\\
a(e_c^y+e_c^{y'})\theta_j
&=(e_c\mathcal P)_y\Delta\mathcal X+
\mathcal P_y(\mathcal B(y')-\mathcal B(y))_c .
\end{aligned}
$$
The endpoints differentiate the exact immersion. The correction gives $|a\theta_j-h|\lesssim\delta_p|h|$. For $|h|\lesssim a$ set $S=\sqrt a(B(t)+B(t'))+\sqrt{\mathcal I(q,[t,t']_*)}$. Traverse space at $t$, then time at $x'$. Since $\|\partial s_j\|_\infty\lesssim a^{-1/2}B$ and $\sum_{l>j}d_l\le\sqrt a B$, Cauchy–Schwarz on the time segment gives
$$
\int|\partial s_j|\,ds\lesssim S,\qquad \int B^2ds\lesssim S^2,\qquad
|\epsilon_F|\le\int|q-v|ds\lesssim aS.
$$
In $\partial\mathcal B_j=\mathcal E_{s_j}K_j+a_{s_j}\nu_{s_j}(\partial s_j)^T e^{(j)}$ the moving projection pairs the normal only with $\bar m(\nu_v,\Delta\mathcal X)=a_v\epsilon_F$. Its total cost is $O(B(t)^2|h|+a^{-1/2}B(t)|\epsilon_F|)=O(S^2)$. Holding $\mathcal P_y$ fixed along the path gives $\mathcal P_y\nu_{s_j}=O(S)$ and cost $O(\int B^2 ds+S\int|\partial s_j|ds)$. At either end the projected increment above $j$ costs $O(Sd_l+d_l^2)$ by the normal update and quadratic Gram change of §2. Both tails sum to $O(S^2)$. Division by $a$ proves the stated simultaneous bound, with no supremum at intermediate times or lower bound on $|J|/a$.

**Signed volume and commutator** (propagation 177–304). For $j\ge1$, $a\le|J|$, choose $\iota=+1$ on the earlier half and $-1$ on the later half, using both at the midpoint. The profiles have $|\theta|<\sqrt{17}/16$ and $1/32<\iota\theta^0<1/16$. Closeness of the chord gives $|h|<a/3$, $a/64<\iota\tau<a/8$, strictly inside on the input side. For each profile point the equation $h=ae_*\theta-U_v\epsilon_F(y,y+h)$ contracts the closed region with these weak inequalities into itself, with Lipschitz constant $O(\delta_p)$. The same bound gives injectivity.

Put $\xi=q(y')-v$, $D=I+U_v\otimes\xi$, $d=1+\xi(U_v)>1/2$. Then $a\partial_{y'}\theta_j=e_*^{-1}D$, $\det e_*=\varrho_v^{-1}$ and $\mathcal E_{q(y')}=\mathcal E_vD+a_v\nu_v\otimes\xi$. Taking determinants with $D^{-T}\xi=\xi/d$ gives
$$
dV_{\mathbf g}(y')=a^4J_*d\theta_j,\qquad
J_*=\frac{\varrho(y')}{\varrho_vd},\qquad
J_*^2=1+a_v^2 H_v(\xi,\xi)/d^2 .
$$
For $p=v=0$ pure time $\xi$ decreases $J_*^2$, pure space increases it. Both give $|J_*-1|\lesssim|\xi|^2$. This is the cancellation of the linear term in graph volume.

Use the two profiles $Z_i$ of lines 186–195 and $\mathcal K=Z_1-\alpha Z_0$, $\alpha=\int Z_1dV'/\int Z_0dV'$. Their flat integrals are zero and one. The preceding determinant and $|\xi|\lesssim\min(E,S)$ give $\mathcal N_0\ge1/2$ and
$$
|\mathcal N_0-1|+|\mathcal N_1|+|\alpha|
\lesssim \min(E^2,a(B(t)^2+A_a(t))),\qquad
A_a(t)=a^{-1}\mathcal I(q,[t,t+\iota a/8]_*).
$$
Here $a^{-4}\int_{|h|<a/3,\,0<\iota\tau<a/8}B(t')^2dh\lesssim A_a(t)$. The flat comparison of the coordinate kernels costs $C\delta_p a^{-4}$ by the first chord estimate. Integration by parts in $y'$ gives the exact commutator kernel in graph volume
$$
\mathfrak C_c\mathcal K=(e_c^y+e_c^{y'})\mathcal K+
(\operatorname{div}_{\mathbf g}e_c)(y')\mathcal K .
$$
For $Z_i$ the simultaneous bound and full connection give $Ca^{-4}(B(t)^2+B(t')^2+A_a(t))$. Integrating gives $|e_c\mathcal N_i|\lesssim B(t)^2+A_a(t)$, also for $e_c\alpha$ by division. Thus the same kernel bound includes $-(e_c\alpha)Z_0$. Both $\mathcal T$ and $[e_c,\mathcal T]$ annihilate constants. Differentiating the density as part of a bare coordinate adjoint would require retaining exactly the divergence term above.

**Averaged current** (propagation 306–380). On $I\subset J^\iota$ put $I'=I+\iota[0,a/8]$, $D_j'=\mathfrak D_j(I')$, $V=\mathcal T w$ and $\widetilde G_b(e_c)=V_{cb}$. For fixed displacement the three coefficients in the commutator integrate on $I$ to at most $1,1,1/8$ times $\mathcal I(q,I')$ respectively. Subtract the value at $y$ in the zero-mean kernels. The field translation estimate gives $\sup_I\|V\|_2\lesssim D_j'$ and $\sup_I\|V-\mathcal T^0w\|_2\lesssim\delta_p D_j'$. Use the scalar source $\mathcal S$ without extra density in $\mathcal T$. By the source translation estimate and then integration in $h$,
$$
\|\mathcal T\mathcal S\|_{L^1_I L^2_x}
+\sum_c\|[e_c,\mathcal T]w\|_{L^1_I L^2_x}
\lesssim\mathcal I(q,I')D_j'.
$$
The volume $O(a^4)$ cancels $a^{-4}$. The covector trace is $m^{cd}(e_cV_{db}-\widetilde G_b(\mathbf D_{e_c}e_d))$. The curl is $e_cV_{db}-e_dV_{cb}-\widetilde G_b([e_c,e_d])$. The restored terms cost $CB^2D_j'$ on each slice, including mixed time components. This proves the local $L^1_I L^2_x$ bound for $\mathfrak L\widetilde G$. Applying the unit increment inequality of §3 in both orders gives oscillation of $\|V\|_2$ at most $C(\delta_p+\mathcal I(q,I'))D_j'$.

**Flat comparison and worst return** (propagation 382–482). Write $\mathsf D(z_0,z_{\rm sp})=(\operatorname{div}z_{\rm sp},\partial_x z_0)$. Replace only the $00$ entry of $\partial q$ by $\operatorname{div}q_{\rm sp}$ to obtain $W^0$. For $\rho=\partial_t q_{\rm t}-\operatorname{div}q_{\rm sp}$ direct use of both mixed and spatial closedness gives
$$
(\partial_t-\mathsf D)W^0=
\begin{pmatrix}0&(\partial_x\rho)^T\\ \partial_x\rho&0\end{pmatrix}.
$$
Both $w-a_0W^0$ and $\rho$ are sums $C\partial_i q$ with $\|C\|_\infty+\|\partial_{t,x}C\|_3\lesssim\delta_p$ by §2, including the shift coefficient. For $\Pi_j=P_j$ or convolution by $\psi_a$, $\psi=-\Delta g_*$, the problematic term for $l>j$ is exactly
$$
\Pi_j\partial_t(C\partial_i q_l)=
\partial_i\Pi_j(C\partial_tq_l)+
\Pi_j\big((\partial_t C)\partial_iq_l-(\partial_i C)\partial_tq_l\big).
$$
The first kernel has $L^1$ norm $O(\mu_j)$. The other products lie in $L^{6/5}$ at cost $C\delta_pb_l(J)$, with kernel $L^{3/2}$ norm $O(\mu_j)$. The same identity works for spatial differentiation. For $l\le j$ direct differentiation costs $C\delta_p\mu_l b_l$ by $\|\partial_iq_l\|_6+\|\partial_i\partial_\alpha q_l\|_2\lesssim\mu_l b_l$. Thus the sum is
$$
\|\Pi_j(\partial_t-\mathsf D)w\|_2
\lesssim\delta_p\left(\sum_{l\le j}\mu_l b_l+\mu_j\sum_{l>j} b_l\right)
=\delta_p\mu_j\mathfrak D_j(J).
$$
The crude high-frequency estimate $\sum_{l>j}\mu_l b_l$ would lose $2^{l-j}$ on a single high input. The identity above avoids this loss even for $j=0$. Since $\mathsf D$ has skew-Hermitian Fourier symbol, Duhamel in either order gives the additional $|t-s|$ in the comparison. This is a short flat test of the exact solution, with no change to its equation.

**Two halves and leakage** (propagation 484–588). The flat average is within $C\delta_p\mathfrak D_j(J)$ of $\mathsf A_j^\iota w(t)$ by the short test at shifts $\iota as$ with $0<s<1/16$. At $b_*=a|\xi|$ the symbol on the two longitudinal unit vectors $2^{-1/2}(1,\pm\xi/|\xi|)$ is $p_*(a\xi)Z_*(\pm\iota b_*)$, and on the two transverse modes it is $p_*(a\xi)$. Here $p_*$ and $Z_*$ are the unnormalized transforms in lines 509–512, as required for convolution with the unitary Fourier convention. Real $\zeta$ conjugates the temporal factors under reversal. Orthogonality gives identical norms on every complex input. On the observed annulus $p_*\ge b_*^2\cos(1/2)$ and $\operatorname{Re} Z_*\ge\cos(1/8)$. Thus $\|P_j w\|_2\lesssim\|\mathsf A_j^\iota w\|_2$. At the midpoint the common flat norm permits adding two oscillation bounds without equating the graph averages. For $a>|J|$ or $j=0$ instead use $P_j$ in the short test since $\mu_j|J|\le1$.

In all cases the one-scale bound is
$$
\sup_J\|P_jw\|_2\lesssim\|\mathsf A_jw(t_*)\|_2+
(\delta_p+\mathcal I(q,J))\mathfrak D_j(J).
$$
For $\mathsf A_j^+$, $|p_*(\eta)|\lesssim\min(|\eta|^2,|\eta|^{-2})$ gives weighted leakage from input $l$ with exponents $2-\gamma-\nu_+\ge1$ for $l\le j$ and $2+\gamma-\nu_-\ge2$ for $l>j$. At $l=0$ only the upper radius enters. Hence the initial terms cost $CW_{\gamma,\omega}(\{t_*\})\lesssim C E_{\gamma,\omega}(t_*)$ by §5, where $E_{\gamma,\omega}(t)=\|(\omega_l\mu_l^{1+\gamma}\|q_l(t)\|_2)_l\|_{\ell^2}$. The other terms cost $C(\delta_p+\mathcal I)\kappa^{-1}H_{\gamma,\omega}(J)$ by §4. The sum is after each supremum. Disjoint time bursts of unit size in $N$ weighted components give slice norm one and separate suprema of norm $\sqrt N$. No step equates those quantities.

**Common partition and envelope** (propagation 590–652). Write $A(I)=H_{\gamma,\omega}(I)+W_{\gamma,\omega}(I)$. Reconstruction adds only the ball trace and a fixed multiple of $W$. For each piece starting at $s$,
$$
A(I)\le C_{\rm en} E_{\gamma,\omega}(s)+
C_{\rm en}\kappa^{-1}(\delta_p+\mathcal I(q,I))A(I).
$$
Choose $\delta_p\le\kappa/(4C_{\rm en})$ by the stated restriction on $\varepsilon$. Cut in the direction from either chosen face at mass increments $\kappa/(4C_{\rm en})$ with a possible final smaller piece. The number is at most $1+4C_{\rm en}\mathcal I(q,J)/\kappa$, including a terminal plateau or zero total mass. Use this one partition for all frequencies. The outgoing trace is bounded by $H(I)\le2C_{\rm en}E_{\gamma,\omega}(s)$. Summing $A(I)$ over pieces gives $A(J)\lesssim e^{C\mathcal I(q,J)/\kappa}E_{\gamma,\omega}(t_*)$. Smoothness guarantees finiteness before absorption.

At center $j$ take $\omega_l=2^{-|j-l|/8}$. Then $\eta_+\ge1/8$, $\eta_-\ge13/24$ and
$$
\mu_j^\gamma\left(b_j(J)+\sup_J\|P_jw\|_2+\mathfrak D_j(J)\right)
\lesssim e^{C\mathcal I(q,J)}
\left(\sum_l2^{-|j-l|/4}\mu_l^{2+2\gamma}\|q_l(t_*)\|_2^2\right)^{1/2}.
$$
The last left term uses the weighted displacement sum once more. The right envelope $C_j$ before the exponential has $\ell^2$ norm $\lesssim\|q(t_*)\|_{H^{1+\gamma}}$. For $0<\sigma\le\gamma$ the weight $2^{(\sigma-\gamma)l}$ shifts the order directly. For $\gamma<\sigma<1$ use $2^{(\sigma-\gamma)(\min(l,K)-K)}$ and multiply the estimate by $2^{(\sigma-\gamma)K}$. The effective weights increase to $2^{(\sigma-\gamma)l}$ and the common gap is at least $\min(\sigma,1-\sigma,1/4)$. Monotone convergence proves the claimed change with its allowed $\sigma$ dependence.

## Downstream requests and limits of the review

* **§§7–10.** With $A=\mathsf S_k F$ and $M=2^k$, $\|\partial^2A\|_\infty\lesssim\Lambda_k$ and $\|\partial_t^3 A\|_\infty\lesssim M(\Lambda_k+E^6)$ follow from §§2,4, also with finitely many scaled spatial derivatives by Bernstein. Inverting the spatial gradient on $l>k$ gives $M^2\|F-A\|_\infty+M\|d(F-A)\|_\infty\lesssim\Lambda_k$. In the Fourier tail bound of §8 the integral $\int_M^\infty r^{-2\gamma}dr$ is uniformly $O(M^{-2\delta})$. The graph determinant and connection at $v=s_k$ require only closedness. The wave trace cancellation uses minimality at $q$. Section 9 uses §3 for $d\psi_f$ with zero curl once the full wave error is in $L^1 L^2$. Section 10 takes the ray and corrected-phase bounds as inputs. I have not independently proved those operator or dispersion estimates.
* **§11.** Subtracting the tangent polynomial of $\varrho$ at a fixed slope $v$ gives the same divergence computation as §3 with $q_{\rm t}-v_{\rm t}$ and Hessian $Q_p^{-1}m^{-1}+O(E)$. The frame product and two spatial derivatives of coefficient increments from §5 are available. For an arbitrary form, the commutator estimate of §6 applies to $e^TG$ without differences at cost $\mathcal I(q,P)E_G(P)$, and the covector restoration retains both mixed curls and divergence. The scalar subtraction uses $\rho_*=\varrho$ in §4, giving $\|\Pi(\varrho\mathcal S)\|_2\lesssim B^2\mathfrak D_j(K)$. The coefficient tail uses $\min(1,x^2)\le x\min(1,x)$ at $x=a\mu_l$, giving $C(|p|+E)a\mathfrak D_j(K)$. Taking $K$ as the slab in the averaged current keeps $I'\subset K$ on each half and gives the required local energy and source. No input support on a general form is necessary for the energy.
* **§§12–13.** Under the temporary $E\le\varepsilon$, $\mathcal I(q,J)\le1$, the envelope gives $c_j(K)=\mu_j^\gamma\mathfrak D_j(K)\lesssim C_j$ and $\|c(K)\|_{\ell^2}\lesssim H_{\gamma,1}(K)$ on every restriction. The latter uses the two summable exponents $1-\gamma,\gamma$. Both are uniform at $\gamma=2/3$. The unit weight controls $X_{1+\gamma}(q)$ and $X_\gamma(\partial q)$ with separate suprema. The integer-column argument has the §3 base cases and can apply the full frame bound in every slot, with order-dependent constants. The solved row also gives the symmetric matrix in smooth 274–285. The filtered local evolution in smooth 309–313 is a different equation. The exact graph estimates enter after passage to the exact solution.
* **§16.** The physical time row follows from the trace lemma before spatial smoothing, including one-sided time faces. At $\gamma=2/3$ and under the temporary hypotheses, $d_l^*(q(t))\le c_l(K)$ and $c_l(K)^2\lesssim\sum_n2^{-|l-n|/4}d_n^*(v)^2$ from either launch direction. Only then multiply by the trace weights $\omega_{jl}$ in short 150–155. Their squared quotient costs at most $(1+|l-n|)2^{|l-n|/16}$, leaving $(1+|l-n|)2^{-3|l-n|/16}$. Thus no unbounded weight is fed to §6. The Jacobi conversion in §14 used in §16 has the exact density and $\|d(a_q^{\pm1})\|_3\lesssim\delta_p$ by §2. Its further trilinear and dual estimates are separate dependencies.

**Uniformity and first outstanding dependency.** The constants above are independent of smooth upper frequency cutoffs and higher norms on exact graphs. Smooth convergence of the frame product is justified on each graph separately. The slice norm $E_t$ alone cannot bound $B(t)$. For example compatible launch data $(e\mu_N^{-\delta} f(\mu_Nx),0)$ for the slope, with a fixed nonzero real Schwartz annular $f$, have $H^{1+\gamma}$ size comparable to $e$ and $B^2$ of order $e^2\mu_N^{1-2\delta}$ on that face. The estimate uses the actual integrated mass. No formula within §§2–6 needs a repair in this audit. To bound that mass the next substantive input outside this review is the smooth optical family and its estimates in rays 158–176, followed by the operator and transfer inequalities. At equality the excess-count sum in counting 302–308 still carries $\log(1+\mu_jd)$ without decay in $j$. The work above does not remove it. This is consistent with the strict theorem.

## Input register

Line numbers are one-based in the frozen files. The last column gives the first twelve uppercase hexadecimal digits of SHA-256 on the original bytes. Later files listed for context were checked for uses of the assigned results only.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [main.tex](../review/2026-12-27-publication-17-final/main.tex) | 1–65, order and scope | 3E142EB18A4E |
| [theorem.tex](../review/2026-12-27-publication-17-final/sections/theorem.tex) | 1–99, equation and theorem | 7BA10FD03844 |
| [introduction.tex](../review/2026-12-27-publication-17-final/sections/introduction.tex) | 14–27, 72–221, strategy and envelope | 702644CE278D |
| [geometry.tex](../review/2026-12-27-publication-17-final/sections/geometry.tex) | 1–354, §2 chart through frame | 13622645D624 |
| [traces.tex](../review/2026-12-27-publication-17-final/sections/traces.tex) | 1–57, §2 traces | 651A0D6CA847 |
| [energy.tex](../review/2026-12-27-publication-17-final/sections/energy.tex) | 1–211, §3 current and columns | 64824FCC7B06 |
| [sources.tex](../review/2026-12-27-publication-17-final/sections/sources.tex) | 1–457, §4 acceleration through weighted translations | F56409F9D2C0 |
| [reconstruction.tex](../review/2026-12-27-publication-17-final/sections/reconstruction.tex) | 1–253, §5 coefficients and reconstruction | 49DC7541BDA3 |
| [propagation.tex](../review/2026-12-27-publication-17-final/sections/propagation.tex) | 1–652, §6 chord through order change | 45392886B548 |
| [rays.tex](../review/2026-12-27-publication-17-final/sections/rays.tex) | 12–176, 490–555 | BCADC91BEE7B |
| [operators.tex](../review/2026-12-27-publication-17-final/sections/operators.tex) | 12–54, 109–140 | 399F9EAFDD49 |
| [waves.tex](../review/2026-12-27-publication-17-final/sections/waves.tex) | 122–178 | 5A7BA2934920 |
| [dispersion.tex](../review/2026-12-27-publication-17-final/sections/dispersion.tex) | 1–85 | 6EC186B24448 |
| [transfer.tex](../review/2026-12-27-publication-17-final/sections/transfer.tex) | 12–53, 55–242, 283–305, 331–359, 443–481, 483–650 | 5B2DAD19D718 |
| [counting.tex](../review/2026-12-27-publication-17-final/sections/counting.tex) | 11–104, 212–233, 275–390 | 740662B9B540 |
| [smooth.tex](../review/2026-12-27-publication-17-final/sections/smooth.tex) | 10–118, 132–149, 254–313, 442–511 | 98B7E6FD008C |
| [comparison.tex](../review/2026-12-27-publication-17-final/sections/comparison.tex) | 40–51, 139–233, 288–291 | 19407752ACB0 |
| [completion.tex](../review/2026-12-27-publication-17-final/sections/completion.tex) | 55–74, 247–250, 280 | 61C5D5860187 |
| [short.tex](../review/2026-12-27-publication-17-final/sections/short.tex) | 15–29, 114–124, 126–211, 248–343 | E49073CD95F2 |
| [cones.tex](../review/2026-12-27-publication-17-final/sections/cones.tex) | 148, 308–322, trace weight references | 000FA001E00B |
| [assembly.tex](../review/2026-12-27-publication-17-final/sections/assembly.tex) | 271–272, 308–325, mass references | 93D1647589AA |
| [flow.tex](../review/2026-12-27-publication-17-final/sections/flow.tex) | 26, 74, 111, 236, norm references | A80940747C9A |
| [references.tex](../review/2026-12-27-publication-17-final/references.tex) | 1–41, bibliographic context | 8A60E3F5EC12 |
| [krs.sty](../../tex/krs.sty) | KRS commands and theorem environment | 96D39B73944D |
