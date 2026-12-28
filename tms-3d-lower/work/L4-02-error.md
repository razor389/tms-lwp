# L4-02 · Forcing on the exact graph and data at any trace time

24 December 2026 · [Card B](L4.md) · [Conventions](../notes/notation.md)
· [Coarse derivatives and corrected phases](L3-04-result.md)

**Conclusion conditional on L4.A.** The three bounds (L4.3) hold.
For band data at any $s\in I$, the comparison wave matches both
projected traces and has full energy error (B9) at $s$. The only
operator inputs needed are (L4.1) and the smooth profile comparison
in (L4.2). In the latter, a weaker error $C_G(\Delta+\tau+E^{18})$
would already suffice for B. We check the distinction at the end.

## Setting

Use $y=C_pX$, renamed $(t,x)$, on the original graph slices.
Take $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$ and a smooth
exact graph with perturbation $q=dF\in C(J,H^\infty)$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$. Use closed intervals
$I\subset J$, $0<d_I=|I|\le|J|\le1$, dyadic $\lambda\ge2$,
$1\le M=\mu_k=2^k\le\lambda$. Put
$$
 \begin{gathered}
 a=\mathsf S_k F,\qquad v=da,\qquad h=F-a,\qquad
 A(t)=\sum_{l\ge0}\min(\mu_l,M)\|P_l q(t)\|_\infty,\qquad
 \mathcal J=\int_I A^2/M\,dt,\\
 D=\sqrt{M d_I\mathcal J},\qquad \Delta=D+D^2,\qquad
 P_M=1+Md_I,\qquad m_*=\lambda/P_M,\\
 MP_M\le C_0\lambda,\qquad D\le\eta_0,\qquad
 (\lambda/M)\mathcal J\le\eta_0 .
 \end{gathered}
$$
The packet aperture is $\min(1,(\lambda d_I)^{-1/2})$ and the
transverse radius is $\max(\lambda^{-1},\sqrt{d_I/\lambda})
\lesssim_{C_0}M^{-1}$. We use the whole annulus on one interval.
There is no sum over caps, intervals or restarts here.

Choose one interior $t_*$ with $d_I A(t_*)^2\le2M\mathcal J$ for
both signs and every trace time. Set $K=A(t_*)+M\mathcal J$,
$R(t)=A(t)+K$. By [L3-04, (1), (4)](L3-04-result.md),
$$
 \begin{aligned}
 M\|dh\|_\infty+M^2\|h\|_\infty&\lesssim A\lesssim E M^{1-\delta},
 & R/M&\lesssim E M^{-\delta}+\mathcal J,\\
 \int_I A\,dt&\le D,& d_I K&\le\sqrt2 D+D^2,\qquad
 \int_I AR\,dt\lesssim M\mathcal J .
 \end{aligned}                                                   \tag{B1}
$$
Indeed $d_I K^2\le(4+2D^2)M\mathcal J$ and Cauchy–Schwarz applies.
Use $dt,dx$, positive component norms and unitary spatial Fourier
transform with $D_x=-i\partial_x$ and $d\xi=\rho^2\,d\rho\,d\omega$.
Smallness thresholds and constants can depend on $A_1,q_1,C_0$,
fixed cutoffs, profiles, annuli and indicated derivative orders.
All bounds are uniform for the stated $\gamma$, the ratios of
frequencies, smooth exact approximants obeying these hypotheses,
higher norms, trace times and both time directions. Use inward
derivatives at the faces. No upper bound on $\mathcal I(J)$ enters
(L4.3) or (B9).

## Coefficients and the time row

Use $\mathbf g_s=m+\ell\otimes s+s\otimes\ell+s\otimes s$ at slopes
$s=q,v$, $H_s=\mathbf g_s^{-1}$, $U_s=H_s(\ell+s)$ and
$a_s=Q(p+C_p^Ts)^{-1/2}$. We have $Q(p+C_p^Ts)\ge Q_p/2$ and
$H_s=m^{-1}+O(E)$. The exact scalar operator is
$$
 \square_{\mathbf g} w
 =\varrho_q^{-1}\partial_\alpha(\varrho_q H_q^{\alpha\beta}\partial_\beta w)
 =H_q^{\alpha\beta}\partial_{\alpha\beta}w,\qquad
 \varrho_q=Q_p^{-1/2}/a_q,\qquad
 \varrho_q\,dt\,dx=n\,dt\,d\mu_g .
$$
The full connection is
$\mathbf\Gamma^\rho_{\alpha\beta}=U_q^\rho\partial_{\alpha\beta}F$.
Its contraction vanishes by the exact equation for $F$.
The same contraction on $\mathbf g_v$ may be nonzero. We use
the coarse metric for the eikonal and its covariant Hessian only.
There is no change to a vertical, Jacobi or paraproduct equation.

Here is a check of the largest time term in the smaller coefficient
version of L3. Quantize $\mathsf S_k=\chi(D_x/M)$ by spatial
convolution, $P_l=\mathsf S_l-\mathsf S_{l-1}$, $\mathsf S_{-1}=0$.
The time derivative precedes smoothing. By symmetry of $\partial q$,
$\partial_t q=\mathsf A^i(q)\partial_iq$ with
$\mathsf A^i_{00}=-2H_q^{0i}/H_q^{00}$,
$\mathsf A^i_{0j}=-H_q^{ij}/H_q^{00}$,
$\mathsf A^i_{j0}=\delta_{ij}$, other entries zero.
Write $d_l=\|P_lq(t)\|_\infty$, $f_l^{\,q}=\mu_l^{1+\gamma}\|P_lq(t)\|_2$,
so $\|(f_l^{\,q})\|_{\ell^2}\lesssim E$ and
$d_l+\|\partial_xP_l q\|_3\lesssim\mu_l^{-\delta} f_l^{\,q}$
in three space dimensions. For a smooth coefficient $G(q)$
and $q_l=P_lq$ the commutator is
$$
 [\mathsf S_k,G]\partial_iq_l
 =\partial_i\mathsf S_k(G q_l)-\mathsf S_k((\partial_iG)q_l)
       -G\partial_i\mathsf S_k q_l .
$$
For $l>k$ its cost in $L^\infty_x$ is
$CM(1+\sum_j\mu_j^{-\delta} f_j^{\,q})d_l$ since the middle term
uses the $L^{3/2}$ kernel of size $CM$ and $\partial_iG$ in $L^3$.
For $l\le k$ act on the input at cost $C\mu_l d_l$. Adding the
uncommuted term gives
$\|\mathsf S_k(G\partial_i q)\|_\infty\lesssim A$.

The second derivative of the smoothed slope is
$$
 \partial_t^2 v=\partial_i\mathsf S_k(\mathsf A^i\mathsf A^j\partial_jq)
  +\mathsf S_k\big(
    d\mathsf A^i(q)[\partial_t q]\partial_iq
       -d\mathsf A^i(q)[\partial_iq]\partial_t q\big).
$$
The divergence costs $CMA$. For the other two terms use the solved
time row and split the two differentiated inputs at $k$.
The costs for two low inputs, one high and two high inputs are bounded by
$$
 C\left(
 A^2+M^{3/2} A\sum_{l>k}\mu_l^{-\gamma} f_l^{\,q}
 +M^{5/2}
   \Big(\sum_{l>k}\mu_l^{-\gamma} f_l^{\,q}\Big)
   \Big(\sum_{j>k}\mu_j^{-\delta} f_j^{\,q}\Big)\right)
 \lesssim MA+E^2M^{2-2\delta}.                                 \tag{B2}
$$
For the last term use $L^2,L^3$ inputs and the $L^6$ output
kernel, including all pairs of high indices even at output zero.
Both geometric sums are strict at $\gamma=2/3$. This also bounds
the pure $\partial_t^3a$ with further $M^{-1}\partial_x$
derivatives by output Bernstein. The stronger
$\|\partial_t^3a\|_\infty\lesssim MA$ fails for a time tilt
by [L3-01, (J13)](L3-01-jets.md).

## Comparison waves

Write $\zeta=\xi/\lambda$, $\eta=\epsilon\zeta$ and
$\epsilon\in\{+1,-1\}$. At label $\eta$ set
$$
 Y=d\mathcal U,\qquad V=H_vY,\qquad S=(\mathbf D^v)^2\mathcal U,\qquad
 \mathcal C=(\ell+v)(V),\qquad
 \mathcal F=\mathcal U+h\mathcal C,\qquad
 \Phi_\epsilon=\epsilon\lambda\mathcal F(t,x,\eta).
$$
Here $d=d_{t,x}$ at fixed label. The coarse phase starts at
$x\cdot\eta$ at $t_*$. For $|\eta|=1$ the orientation is
$u=\mathcal U$, $V=L'_v$, $b_v^{-1}=-T_v(u)$, $b_v V=T_v+N_v$.
In particular $Y_0=\beta_v\cdot Y_{\rm sp}
-n_v|Y_{\rm sp}|_{g_v^{-1}}$ with the coarse shift retained.

Let $[\cdot]_{15}$ take supremum norms of mixed derivatives up to
total order 15 in $M^{-1}\partial_x,M\partial_\xi$ on a fixed
enlargement of the input annulus. There
$M\partial_\xi=\epsilon(MP_M/\lambda)P_M^{-1}\partial_\eta$.
The bounds for $A=\Lambda_k$ in [L3-04, (5)–(7), (10)](L3-04-result.md)
give
$$
 \begin{aligned}
 [Y-(-|\eta|,\eta)]_{15}&\lesssim E+\Delta,&
 [V]_{15}+[\mathcal C]_{15}&\lesssim 1,\\
 [S]_{15}&\lesssim K,&
 [d\mathcal C]_{15}&\lesssim R,\\
 [\partial^2\mathcal C]_{15}&\lesssim MR+E^2 M^{2-2\delta}.
 \end{aligned}                                                   \tag{B3}
$$
Indeed $d\mathcal C=S(U_v,\cdot)+a_v^2\partial^2a(V,\cdot)$.
The extra term uses (B2) only in $a_v^2 V^0\partial_t^3a$
of the $00$ slot. The estimate $[\partial_t^2\mathcal C]_{15}
\lesssim MR$ fails by [L3-04, (11)–(12)](L3-04-result.md).
It would drop a returning pair when $\ell_0\ne0$. The factor $h$
in the wave calculation below compensates for its actual size.

Use a smooth real radial profile $\vartheta$ compactly supported
away from zero, one on $\mathcal B=\{b_0\le|\zeta|\le b_1\}$ with
$0<b_0<b_1$. Put $\vartheta_\lambda=\vartheta(\xi/\lambda)$,
$$
 T_\epsilon[\sigma] f_\epsilon(x)
    =(2\pi)^{-3/2}\int e^{i\Phi_\epsilon(t,x,\xi)}
             \sigma(t,x,\xi) f_\epsilon(\xi)\,d\xi,\qquad
 \psi_f=\lambda^{-1}\sum_\epsilon T_\epsilon[\vartheta_\lambda]f_\epsilon ,
 \qquad \|f\|_2^2=\sum_\epsilon\|f_\epsilon\|_{L^2_\xi}^2 .
$$
The local spacetime derivatives through order two follow under
the integral from smoothness and $\vartheta_\lambda f_\epsilon\in L^1$.
All operator estimates below use (L4.1) on products of the factors
in (B3) with a single smooth cutoff. The Leibniz rule multiplies
their bounds, since $M\le\lambda$. Any rough coefficient $r(t,x)$
independent of $\xi$ contributes only its supremum via
$T_\epsilon[r\sigma]=r\,T_\epsilon[\sigma]$.

## The two traces and the full matrix

Let $\mathcal A_t f=(\lambda\psi_f,i\partial_t\psi_f)(t)$,
$\mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f(t))$.
After factoring the exponential and $\vartheta_\lambda$,
the columns and their flat counterparts are
$$
 r_\epsilon=
 \begin{pmatrix}1\\ -\partial_t\Phi_\epsilon/\lambda\\
 i\partial_x\Phi_\epsilon/\lambda\end{pmatrix},\qquad
 r_\epsilon^0=
 \begin{pmatrix}1\\ \epsilon|\zeta|\\ i\zeta\end{pmatrix}.
$$
Write $a_\epsilon^0$ for the first two entries of $r_\epsilon^0$.
In $\mathcal B_t^0,\mathcal A_t^0$ replace the columns alone by
the flat columns, retaining the same $\Phi_\epsilon$. As
$d\Phi_\epsilon/\lambda=\epsilon(Y+\mathcal C\,dh+h\,d\mathcal C)$,
(B1), (B3) and (L4.1) imply
$$
 \|\mathcal B_t^0\|_{2\to2}\lesssim1,\qquad
 \|\mathcal B_t-\mathcal B_t^0\|_{2\to2}
 \lesssim E+\Delta+\|dh\|_\infty+\|h\|_\infty R
 \lesssim E+\Delta .                                            \tag{B4}
$$
Here $A/M\lesssim E$ and $R/M\lesssim1$. This also works at
$t=t_*$, where $\Phi_\epsilon=x\cdot\xi+\epsilon\lambda h\mathcal C$.
The undifferentiated correction $\lambda h\mathcal C$ need not be small.

The cost of replacing both factors in $\mathcal B_t\mathcal A_t^*$
by (B4) is $O(E+\Delta)$. In $\mathcal B_t^0(\mathcal A_t^0)^*$
the orthogonal direct sum in the input space leaves only equal signs.
On compactly supported spatial tests, Fubini gives the paired
kernel of each sign with profile
$G_\epsilon=\vartheta^2 r_\epsilon^0(a_\epsilon^0)^*$ entry by entry.
Both sides extend by density using (L4.1)–(L4.2).
The smooth profiles and [L3-01, (J5)](L3-01-jets.md) give error
$O_\vartheta(\Delta+\tau)$ with
$\tau=(2\pi)^{-3/2}\|(M+|\xi|)\widehat h(t,\xi)\|_1
\lesssim E M^{-\delta}$.
Only after comparison with the flat multipliers do we cancel the
entries odd in $\epsilon$. In particular the spatial rows in the
second column sum to zero. Thus
$$
 \begin{aligned}
 \mathcal M(\zeta)&=\sum_\epsilon G_\epsilon(\zeta)=
      2\vartheta(\zeta)^2\begin{pmatrix}
      1&0\\0&|\zeta|^2\\ i\zeta&0
      \end{pmatrix},\\
 \sup_I\|\mathcal B_t\|_{2\to2}&\lesssim1,\qquad
 \sup_I\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
      \le \kappa,\qquad \kappa=C_\vartheta(E+\Delta).
 \end{aligned}                                                   \tag{B5}
$$
There is no output frequency restriction in (B4)–(B5).

## Forcing in the scalar equation

The ambient null tangent of the coarse graph is $(C_p^{-1}V,\mathcal C)$.
Its pullback as a covector to the exact graph is $Y+\mathcal C\,dh$.
Its pairing with the exact upward unit normal is $-a_q\,Vh$, since the
exact tangent over $V$ has vertical component $\mathcal C+Vh$.
Removing the spacelike normal subtracts the square of this pairing.
Also $\partial^2\mathcal U=S+\mathcal C\partial^2 a$ from the full
coarse connection. Consequently
$$
 \begin{aligned}
 \mathcal P=H_q(d\mathcal F,d\mathcal F)
  &=-a_q^2(Vh)^2+2h H_q(Y+\mathcal C\,dh,d\mathcal C)
                        +h^2H_q(d\mathcal C,d\mathcal C),\\
 \mathcal W=\square_{\mathbf g}\mathcal F
  &=H_q^{\alpha\beta}\big(S_{\alpha\beta}
       +2\partial_\alpha\mathcal C\,\partial_\beta h
       +h\partial_{\alpha\beta}\mathcal C\big),\\
 \lambda^{-1}e^{-i\Phi_\epsilon}\square_{\mathbf g}
               (e^{i\Phi_\epsilon}\vartheta_\lambda)
  &=\vartheta_\lambda(i\epsilon\mathcal W-\lambda\mathcal P).
 \end{aligned}                                                   \tag{B6}
$$
The omitted Hessian trace in the second line is exactly
$\mathcal C H_q^{\alpha\beta}\partial_{\alpha\beta}(a+h)=0$,
including both mixed time rows and the double time row.
In the last line $d\vartheta_\lambda=\square_{\mathbf g}\vartheta_\lambda=0$.
In particular the principal term has the same sign on both branches.

For each component of (B6), put $H_q^{\alpha\beta},a_q,h,dh$ on
the output and apply (L4.1) to the other factors using (B3).
In the displayed order of the terms, the three costs for
$\lambda\mathcal P$, then the three for $\mathcal W$, are bounded by
$$
 \begin{aligned}
 C_\vartheta\lambda\big(&A^2/M^2+
                (1+A/M)AR/M^2+A^2R^2/M^4\big),\\
 C_\vartheta\big(&K+AR/M+(A/M^2)(MR+E^2 M^{2-2\delta})\big).
 \end{aligned}
$$
Here the costs are $L^2_\xi\to L^2_x$ norms with the full phase.
In particular the exceptional time derivative contributes at most
$C_\vartheta E^2 M^{-2\delta}A$.
Using $A\le R$, $R/M\lesssim1$ and Cauchy–Schwarz over the two inputs,
$$
 \begin{aligned}
 \|\square_{\mathbf g}\psi_f(t)\|_2
 &\lesssim_\vartheta
    \left(\lambda AR/M^2+K+AR/M+E^2 M^{-2\delta}A\right)\|f\|_2,\\
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 &\le C_\vartheta\mathfrak e\,\|f\|_2,\qquad
 \mathfrak e=\Delta+\mathcal J+(\lambda/M)\mathcal J .
 \end{aligned}                                                   \tag{B7}
$$
This follows by (B1), since the exceptional term integrates to at
most $C_\vartheta E^2 M^{-2\delta}D$. All signs and frequencies use
the same rate. No $L^1_\xi$ bound was used to estimate the operator.

For measurability take spatial restrictions to balls, continuous
in $L^2$ by local differentiation, then exhaust space using (B7).
For a fixed smooth graph and fixed $\lambda,M$ one also has finite
$L^\infty_I L^2_x$ bounds for each uncontracted second derivative
of $\psi_f$. Indeed before taking the trace in (B6) retain
$\mathcal C\partial^2 F$ with $\partial^2F$ on the output, and
bound the product of the two first derivatives of the phase
using (B3), (L4.1) as in (B4). Here $\|\partial^2 F\|_\infty$
is finite on this fixed graph. Integrating $\partial_t\mathcal B_t f$
on spatial balls and taking the limit proves continuity of the
full traces in $L^2$, even operator norm continuity for these fixed
parameters. This auxiliary bound may depend on higher norms and
frequency. The constants in (B4), (B5), (B7) do not.

## Inversion at an arbitrary time

For $s\in I$ let $\Pi_j^{\mathcal B}$ denote the orthogonal spatial
Fourier restriction to $\xi/\lambda\in\mathcal B$ on $j$ components.
Write $\Pi=\Pi_2^{\mathcal B}$ and define on $\operatorname{ran}\Pi$
$$
 G_s=\Pi\mathcal A_s\mathcal A_s^*\Pi,\qquad
 D_0=\operatorname{diag}(1,|D_x|/\lambda),\qquad
 \alpha_*=\min(1,b_0).
$$
By (B5), $\|G_s-2D_0^2\|\le\kappa$. Reduce $\varepsilon,\eta_0$ so
that $\kappa\le\alpha_*^2$. This covers also annuli with $b_0>1$.
Then $D_0^2\le G_s\le3D_0^2$ as positive forms. The self-adjoint
$G_s$ has closed range and zero kernel, hence range the entire
band space. Since $\|D_0^{-2}G_s-2I\|\le1$,
$\|G_s^{-1}d_0\|_2\le\|D_0^{-2}d_0\|_2$ there.
This left multiplication needs no commutation with $G_s$.

For $d_0=(\lambda w_0,iw_1)=\Pi d_0$ set
$$
 \begin{aligned}
 g_s&=G_s^{-1}d_0,\qquad f_s=\mathcal A_s^*\Pi g_s,\qquad
       \Pi\mathcal A_s f_s=d_0,\\
 \tfrac13\|D_0^{-1}d_0\|_2^2
 &\le\|f_s\|_2^2=\langle d_0,G_s^{-1}d_0\rangle
       \le\|D_0^{-1}d_0\|_2^2 .
 \end{aligned}                                                   \tag{B8}
$$
The inequalities follow by inverting
$I\le D_0^{-1}G_sD_0^{-1}\le3I$. The data norm $\|d_0\|_2$ is
equivalent to $\|(\partial_x w_0,w_1)\|_2$ with constants from
$b_0,b_1$ by Plancherel.

Spatial differentiation commutes with the sharp data projection,
so $\Pi_5^{\mathcal B}\mathcal B_s f_s=(d_0,\partial_x w_0)$.
The multiplier $\mathcal M(D_x/\lambda)\Pi$ has precisely zero
output in the complement. Thus
$$
 \begin{aligned}
 \|\mathcal B_s f_s-(d_0,\partial_xw_0)\|_2
 &=\|(1-\Pi_5^{\mathcal B})
  (\mathcal B_s\mathcal A_s^*-\mathcal M(D_x/\lambda))\Pi g_s\|_2
 \le\kappa\|D_0^{-2}d_0\|_2 ,\\
 \|\square_{\mathbf g}\psi_{f_s}\|_{L^1_I L^2_x}
 &\le C_\vartheta\mathfrak e\|D_0^{-1}d_0\|_2 .
 \end{aligned}                                                   \tag{B9}
$$
In the first line the three spatial derivatives are estimated
directly, without applying $|D_x|/\lambda$ to an error of unrestricted
frequency. The estimate includes the ball down to zero and the
entire high frequency tail. The right sides together cost at most
$(\alpha_*^{-2}\kappa+C_\vartheta\alpha_*^{-1}\mathfrak e)\|d_0\|_2$.
This is arbitrarily small relative to $\|d_0\|_2$ by the two budgets
and small $E$. There is no sharp restriction on $f_s$ to the data
band. It may use all of $\operatorname{supp}\vartheta_\lambda$.

For real $(w_0,w_1)$, exchanging signs, reflecting $\xi$ and taking
the complex conjugate of $f_s$ conjugates the wave, because
$\Phi_{-\epsilon}(t,x,-\xi)=-\Phi_\epsilon(t,x,\xi)$ and
$\vartheta$ is real and even. The projected physical data are
unchanged. The input (B8) is the unique minimum norm one since it
is orthogonal to $\ker(\Pi\mathcal A_s)$. Hence the wave is real.
For $q=0$ even a nonzero physical shift on the affine plane gives
$\Phi_\epsilon=x\cdot\xi-\epsilon(t-t_*)\rho$ in the chart and
$\mathcal P=\mathcal W=0$. Formula (B8) reduces on the data band to
$$
 (f_s)_\epsilon(\xi)=\tfrac12 e^{i\epsilon(s-t_*)\rho}
 \left(\lambda\widehat w_0(\xi)+
                 i\epsilon(\lambda/\rho)\widehat w_1(\xi)\right),
$$
zero elsewhere. Both full errors vanish. For the local parallel
profile $F=f(x\cdot\omega_0-t)$, the label $\eta=r\omega_0$, $r>0$,
gives $V=r\,m^{-1}du_0/(1+\ell(m^{-1}du_0)a')$ with
$u_0=x\cdot\omega_0-t$. The corrected phase depends only on
$u_0$, a null linear function also for $H_q$, so both defects
vanish. This sign test has infinite transverse volume.

## Comparison with an existing scalar wave

As a consequence, let $w$ be smooth with $dw\in C(I,L^2_x)$,
$\square_{\mathbf g}w\in L^1_I L^2_x$ and band data
$(w,\partial_t w)(s)=(w_0,w_1)$. Use real waves first and apply
the result to real and imaginary parts separately. For
$G=d(w-\psi_{f_s})$ one has $dG=0$ and
$\mathbf D^\alpha G_\alpha=\square_{\mathbf g}(w-\psi_{f_s})$.
For the multiplier $e_0$ of L0, the stress
$S_G=G\otimes G-\tfrac12\mathbf g\,H_q(G,G)$ and
$\mathfrak j^\alpha=-S_G{}^\alpha{}_\beta e_0^\beta$ give
$$
 \varrho_q^{-1}\partial_\alpha(\varrho_q\mathfrak j^\alpha)
 =-G(e_0)\mathbf D^\alpha G_\alpha
   -\tfrac12 S_G^{\alpha\beta}\,{}^{(e_0)}\pi_{\alpha\beta}.
$$
This contraction sees only the symmetric part. The full derivative
$\|\mathbf D e(t)\|_\infty\lesssim B(t)^2$ comes separately from
[L0-04, (1), (6)](L0-04-result.md). The face density is
$\varrho_q\mathfrak j^0dx=S_G(T,e_0)d\mu_g$, uniformly equivalent
to $|G|^2dx$ as a positive form. Apply [L1-01, (C1)–(C5)](L1-01-current.md)
on each side of $s$ with (B9) to obtain
$$
 \sup_I\|d(w-\psi_{f_s})\|_2
 \lesssim e^{C\mathcal I(I)}
 \left(\|\square_{\mathbf g}w\|_{L^1_I L^2_x}
   +\kappa\|D_0^{-2}d_0\|_2
   +\mathfrak e\|D_0^{-1}d_0\|_2\right).                        \tag{B10}
$$
This extra estimate retains $\mathcal I(I)=\int_I B^2\,dt$.
The L4 budgets alone have supplied no upper bound on this exponent.
We never commute the sharp projection with $\square_{\mathbf g}$.

## Check on the paired input to (B5)

For clarity, consider the Taylor step in A conditional on its general
paired estimate. At fixed sign write $U=\epsilon\lambda\mathcal U$,
$C=\epsilon\lambda\mathcal C$ at $\eta=\epsilon\xi/\lambda$,
$\Phi=U+hC$ and $\langle\cdot\rangle$ for the average along the
chord from $y$ to $x$. For $|w|\le2$
and a small independent vector $j$, set
$$
 B_c=\langle\partial_x U-\xi\rangle+
       \tau w\langle M^{-1}\partial_x C\rangle+j C(x,\xi),\qquad
 F_G(j)=G(\xi/\lambda)-G((\xi+B_c)/\lambda)\det(I_3+\partial_\xi B_c).
$$
The phase difference equals $(x-y)\cdot(\xi+B_c)$ at $w=Mh(y)/\tau$,
$j=J_h=\langle\partial_xh\rangle$, with $w=0$ if $\tau=0$.
By L3-04, (10), through order 15 with $m_*\partial_\xi$ replacing
$M\partial_\xi$, $\partial_\xi B_c$ costs $O(\Delta+\tau+|j|)$
and one $j$ derivative costs $O(1)$. The middle term requires 16
orders on $\partial_\xi C$. Euler homogeneity gives the same
bounds for $B_c/\lambda$ since $m_*/\lambda\le1$. These estimates
hold before substituting the endpoints and control both the
determinant and the composition in $F_G$ on a fixed enlarged annulus.

In particular the integral Taylor remainder of order $r$ at $j=J_h$
has five $m_*\partial_\xi$ derivatives of size $O_G(\tau^r)$,
since $B_c$ is affine in $j$ and $J_h$ is frequency independent.
For $x\ne y$ use $e=(x-y)/|x-y|$. The derivative of the phase
difference in direction $e$ divided by $|x-y|$ is
$e\cdot(I_3+\partial_\xi B_c)e\ge1/2$ with the same five scaled
derivatives bounded. Integrating five times for $m_*|x-y|\ge1$
and using volume otherwise gives kernel majorant
$C_G\tau^r\lambda^3(1+m_*|x-y|)^{-5}$ and Schur cost
$C_G\tau^r P_M^3$. At $r=18$ this is $O_G(E^{18})$, but the
corresponding estimate after factoring out $\tau$ costs
$C_G E^{17}M^{3-17\delta}$, a positive power at $\delta=1/6$.
One more Taylor term gives
$$
 \tau^{19}P_M^3\lesssim \tau E^{18} M^{3-18\delta}
 \lesssim \tau E^{18}
$$
by $P_M\le2M$, including $M=1$. The added degree 18 coefficient
has the full order 15 seminorm at cost $C_G$ using 33 derivatives
of $G$. Each factor $J_h$ has a separate Fourier integral of mass
at most $\tau$, with modulations $e^{i\theta x\cdot\xi'}
e^{i(1-\theta)y\cdot\xi'}$, $0\le\theta\le1$.
Thus the extra term costs $C_G\tau^{18}$ by the general paired
bound. This check distinguishes a limitation of the proposed
absolute Schur estimate from a counterexample to (L4.2).

The self-check of B leaves (L4.1) and the fixed-time smooth
profile comparison (L4.2) to the separate proof of A. The first
one is already needed in (B4). There is no assertion here about
different-time kernels, products of trace inverses, or M0.

## Inputs and comparisons

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L4.md) | A–B | 26B8928326BA |
| [Conventions](../notes/notation.md) | Plane chart, frames and spatial blocks | F19C3033D2F3 |
| [Frame](L0-04-result.md) | (1)–(3), (6) | D3AA92EC7352 |
| [Current](L1-01-current.md) | (C1)–(C5) | 5E965E162F25 |
| [Coarse derivatives](L3-01-jets.md) | (J3)–(J9), (J13) | 382B28970234 |
| [Rays](L3-02-rays.md) | (R3), (R6), (R14)–(R21) and affine inverse | FE54294C0B8B |
| [Smaller coefficient](L3-04-result.md) | (1), (4)–(12) | 47582C77F0D3 |
| [Parent optics](../../tex/optics.tex) | opt:comparison, opt:inverse, opt:chord, opt:jacobian and proof under Traces and wave error | E42C6EC3A7F5 |
| [Two-dimensional fixed time](../../tms-2d/tex/fixedtime.tex) | eq:map, eq:gradient, eq:taylorbounds | B5D37314BFA5 |
| [Two-dimensional wave error](../../tms-2d/tex/error.tex) | eq:wavebound, eq:signederror, eq:smoothcolumns, eq:instant, eq:actual | 23BAFCF6E995 |
