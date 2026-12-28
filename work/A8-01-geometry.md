# A8-01 · Vertical and normal variations

21 December 2026 · [Card](A8.md) · [Result](A8-01.md) · [Tests](A8-01-tests.md)

## Chart, area and divergence

Use an exact smooth Sobolev graph from [A7 (1)](A7-01.md) on
$[0,1]$, $\phi=p_0t+p_{\rm sp}\cdot x+f$, $|p|\le A_1$,
$Q_p=1+m^{-1}(p,p)\ge q_1>0$, $m=\operatorname{diag}(-1,1,1,1)$,
$E_0=\|df(0)\|_{H^{7/4}_x}\le\eta_0$. Write
$Q=1+m^{-1}(d\phi,d\phi)$, $\mathbf g_x=m+d\phi\otimes d\phi$.
By [A5 (C1)–(C5)](A5-01-coordinates.md) put
$$
 \begin{gathered}
 D_p=(I+p_{\rm sp}p_{\rm sp}^T)^{1/2},\quad d_p=\det D_p,\quad
 n_p=\sqrt{Q_p}/d_p,\quad \beta_p=p_0D_p^{-2}p_{\rm sp},\\
 y=(\tau,z)=C(t,x)=(n_pt,D_p(x+\beta_p t)),\quad
 \det C=n_pd_p=\gamma_p^{-1},\qquad \gamma_p=Q_p^{-1/2}.
 \end{gathered}
$$
A superscript $c$ means composition with $C^{-1}$ on scalars
or lists of components. Set $F=f^c$, $q=d_y F$, $\ell=C^{-T}p$.
Use the following components in $y$,
$$
 \begin{aligned}
 \mathbf g&=C^{-T}\mathbf g_x^c C^{-1}
     =m+\ell\otimes q+q\otimes\ell+q\otimes q,\\
 a&=(Q^{-1/2})^c,\quad \varrho=\sqrt{|\det\mathbf g|}=\gamma_p/a,\quad
 U=\mathbf g^{-1}(\ell+q),\qquad \Theta=a\partial_y^2 F .
 \end{aligned} \tag{G1}
$$
Here $a,\varrho$ and their reciprocals are uniformly bounded. With
$T=-n\mathbf g^{-1}d\tau$, $n=(-\mathbf g^{00})^{-1/2}$,
$\partial_\tau=nT+\beta_{\rm sh}$, $\beta_{\rm sh}^i=n^2\mathbf g^{0i}$,
we have $n=1+O(E_0)$ and $\beta_{\rm sh}=O(E_0)$. In the original
chart the lapse is $n_p n$ and the shift has spatial components
$\beta_p+n_pD_p^{-1}\beta_{\rm sh}$ at corresponding points.
Indeed $C_*\partial_t=n_p\partial_\tau+(D_p\beta_p)^i\partial_i$.
With $g$ the slice metric,
$$
 dV_{\mathbf g}=\sqrt Q\,dt\,dx=\varrho\,d\tau\,dz
   =n\,d\tau\,d\mu_g,\qquad dz=d_p\,dx\quad\text{on each slice}.
$$
Thus $C$ preserves the foliation, including at nonzero shift.

For a vertical variation $v$ at fixed $p$, differentiation of
$m^{-1}d\phi/\sqrt Q$ gives
$Q^{-1/2}(m^{-1}-Q^{-1}(m^{-1}d\phi)^{\otimes2})dv=A_xdv$.
Define the vertical and scalar wave densities, respectively, by
$$
 \begin{aligned}
 A_x=Q^{-1/2}\mathbf g_x^{-1},&\qquad B_x=\sqrt Q\,\mathbf g_x^{-1},\\
 A_y=\varrho a^2\mathbf g^{-1},&\qquad B_y=\varrho\mathbf g^{-1}.
 \end{aligned}
$$
Both transform by $M_y=\gamma_p C M_x^c C^T$. In particular
$\mathcal L_xv=\partial_\alpha(A_x^{\alpha\beta}\partial_\beta v)$
satisfies
$$
 \mathcal L_y v^c:=\partial_\mu(A_y^{\mu\nu}\partial_\nu v^c)
    =\gamma_p(\mathcal L_xv)^c . \tag{G2}
$$
This holds in distributions by the constant Jacobian, or by
transforming the bilinear form against a compactly supported test.

One can also differentiate the normalized area directly.
For a slope increment $r$, the metric increment is
$(\ell+q)\otimes r+r\otimes(\ell+q)$ and
$1-(\ell+q)(U)=a^2$ by the original rank-one inverse. Thus
$$
 D_q\varrho[r]=\varrho r(U),\qquad
 D_q U[r]=a^2\mathbf g^{-1}r-r(U)U,\qquad
 D_q^2\varrho=A_y .
$$
The area derivative $\partial_\mu(\varrho U^\mu)$ is therefore
$\varrho a^2\mathbf g^{\mu\nu}\partial_\mu q_\nu$. This checks
the normalization of [L1-01 (5)](L1-01.md) before conjugation.

## Sign from the upward normal

Write $Z$ for the constant vertical unit vector in the ambient
space and $X_\mu$ for the immersion derivatives in $y$.
For the upward unit normal $\nu$, $Z=U^\mu X_\mu+a\nu$ by
orthogonal projection. Differentiate in ambient space, using
$\bar{\mathbf D}_\mu\nu=-\Theta_\mu{}^\lambda X_\lambda$ and
$\bar{\mathbf D}_\mu X_\lambda=\mathbf\Gamma^\rho_{\mu\lambda}X_\rho
+\Theta_{\mu\lambda}\nu$. The two projections give
$$
 \mathbf D_\mu U^\lambda=a\Theta_\mu{}^\lambda,\qquad
 \partial_\mu a=-\Theta_{\mu\lambda}U^\lambda .
$$
By Codazzi and minimality $\mathbf D^\mu\Theta_{\mu\lambda}=0$,
hence
$$
 \square_{\mathbf g}a=-a\mathcal V,\qquad
 \mathcal V=\Theta:\Theta
    =\mathbf g^{\alpha\mu}\mathbf g^{\beta\nu}
                       \Theta_{\alpha\beta}\Theta_{\mu\nu}. \tag{G3}
$$
In an orthonormal frame beginning with $T$ this is
$\Theta_{TT}^2-2\sum_i\Theta_{Ti}^2+\sum_{i,j}\Theta_{ij}^2$.
Equivalently with $L=T+N$, $\underline L=T-N$ and $e_A$
orthogonal to $T,N$ in the same frame, it is
$$
 \tfrac12(\Theta_{LL}\Theta_{\underline L\underline L}
                  +\Theta_{L\underline L}^2)
 -2\sum_A\Theta_{LA}\Theta_{\underline L A}+\sum_{A,B}\Theta_{AB}^2 .
$$
This uses $\mathbf g(L,\underline L)=-2$. Put $w=a v^c$. The product rule
$\operatorname{div}_{\mathbf g}(a^2\mathbf g^{-1}d_y v^c)
 =a(\square_{\mathbf g}w-v^c\square_{\mathbf g}a)$ now yields
$$
 \boxed{\mathcal L_y v^c
   =\gamma_p(\mathcal L_xv)^c
   =\gamma_p(\square_{\mathbf g}+\mathcal V)w .} \tag{G4}
$$
All coefficients are smooth on this fixed graph, so the identity
also holds distributionally. For $\mathcal L_xv=h$ the source
in the scalar normal equation is $h^c$, whereas prescribing
$\mathcal L_y v^c=H$ gives $H/\gamma_p$. Equivalently the
normal density equation with original forcing $h$ is
$\partial_\mu(B_y^{\mu\nu}\partial_\nu w)+\varrho\mathcal Vw
=\varrho h^c$. For any closed time
interval $K$ and $I=n_p K$,
$$
 \|h^c\|_{L^1_I L^2_z}=n_p d_p^{1/2}\|h\|_{L^1_K L^2_x}.
$$

## Energy variables and traces

Use positive component norms with $dx$ or $dz$. Define $\dot H^1$
as the completion of compact smooth functions in the spatial
gradient norm, realized in $L^6$. Equivalently an $L^6$ function
with spatial gradient in $L^2$ lies in this space. Cutting it off
at radius $R$ costs at most $C\|v\|_{L^6(R<|x|<2R)}$ in the term
where the gradient hits the cutoff, and then one mollifies.

By [A6 (E1)](A6-01-energy.md), $|\partial q|\lesssim|\partial_z q|$,
including time derivatives. Thus [A7 (2)](A7-01.md),
$H^{3/4}\hookrightarrow L^3$, $|U|\lesssim |p|+|q|$ and (G3)
give for $\epsilon=(|p|+E_0)E_0$
$$
 \sup_\tau\left(\|a^{\pm1}-\gamma_p^{\pm1}\|_\infty+
              \|d_y(a^{\pm1})\|_{L^3_z}\right)\lesssim\epsilon . \tag{G5}
$$
For the undifferentiated term expand $Q(p+C^Tq)-Q_p$.
These coefficient maps are continuous in the indicated norms.
Since $d_y v^c=C^{-T}(dv)^c$ and $dz=d_p\,dx$, the slice
transformations are bounded in both directions. Explicitly
$$
 \begin{aligned}
 \partial_\tau w
 &=a n_p^{-1}(\partial_t v-\beta_p\cdot\partial_x v)^c
                    +(\partial_\tau a)v^c,\\
 \|d_y w-\gamma_p d_y v^c\|_2
 &\lesssim\epsilon\|d_y v^c\|_2,\qquad
 \|d_y w\|_2\simeq\|d_y v^c\|_2\simeq\|dv\|_2 . \tag{G6}
 \end{aligned}
$$
Indeed $\|(d_ya)v^c\|_2\le\|d_ya\|_3\|v^c\|_6$ and spatial
Sobolev controls the last factor. Apply the same argument to
$a^{-1}w$ for the reverse bound. The time-dependent translation
is strongly continuous in $L^2,L^6$ by density. These maps preserve
both continuous and essentially bounded energy states and the
distributional time derivative. Arbitrary constants in the height
would invalidate the comparison on some graphs.

## Momentum and the antisymmetric pairing

Write $w_x=Q^{-1/2}v$. Set
$\pi_v^x=-A_x^{0\beta}\partial_\beta v$,
$\pi_w^x=-B_x^{0\beta}\partial_\beta w_x$ and
$\pi_v^y=-A_y^{0\nu}\partial_\nu v^c$,
$\pi_w^y=-B_y^{0\nu}\partial_\nu w$.
For example $\pi_w^y=(\varrho/n)T(w)$.
Since the first row of $C$ is $(n_p,0,0,0)$ and
$\gamma_p n_p=d_p^{-1}$,
$$
 \pi_\bullet^y=d_p^{-1}(\pi_\bullet^x)^c,\qquad
 \pi_w^y=a^{-1}\pi_v^y+
         \gamma_p v^c\mathbf g^{0\nu}\partial_\nu\log\varrho . \tag{G7}
$$
The second equation uses $-\varrho\,d_y a=\gamma_p\,d_y\log\varrho$.
In either chart $-A^{00}$ and $-B^{00}$ are uniformly positive,
and the mixed rows are bounded. The spatial gradient together
with its corresponding momentum therefore gives an equivalent
energy norm. The extra term cancels in the real antisymmetric
density
$$
 w_1\pi_{w_2}^y-w_2\pi_{w_1}^y
  =v_1^c\pi_{v_2}^y-v_2^c\pi_{v_1}^y
  =d_p^{-1}(v_1\pi_{v_2}^x-v_2\pi_{v_1}^x)^c .
$$
Thus the integral uses the same value in $dz$ and $dx$ when defined.

For $H^1$ heights and $h_i\in L^1_KL^2_x$ the integral
$\Omega(\tau)$ in $dz$ for energy solutions is absolutely continuous,
with
$$
 \Omega'(\tau)=\gamma_p\int_{\mathbb R^3}
           (v_2^c h_1^c-v_1^c h_2^c)\,dz . \tag{G8}
$$
Indeed the divergence of
$v_1^c A_y d_y v_2^c-v_2^c A_y d_y v_1^c$ is
$\gamma_p(v_1^c h_2^c-v_2^c h_1^c)$ by symmetry. Its time row
is minus the displayed antisymmetric density. For smooth solutions
a spatial cutoff at radius $R$ costs
$O(R^{-1}|I|\sup_i\|v_i^c\|_{C H^1}\sup_i\|d_yv_i^c\|_{C L^2})$.
Pass the integrated identity by the [energy approximation](A8-01-energy.md)
with $H^1$ convergence. Since $\gamma_p n_p d_p=1$, the original
time derivative is $\int(v_2h_1-v_1h_2)\,dx$.
For bare homogeneous heights the pointwise identity survives,
but the spatial integral can diverge, as in [the low-frequency
tests](A8-01-tests.md).
