# L45-01 · Projected chords and the averaged one-form current

26 December 2026 · [Card](L45.md) · [Frozen §§1–5](../review/2026-12-26-publication-03-final/main.tex)

**Verdict.** The simultaneous derivative bound holds for every $j\ge0$, including $a=2^{-j}>|J|$. For $j\ge1$ and $a\le |J|$ the corrected average gives (11) below on both closed halves. The two traces at the midpoint are separate. The kernel estimates needed for the projected one-forms are (7)–(9), (12) and (14). No bound on the mass from initial data enters.

## Setting

Use a smooth exact graph $\phi=c_0+p\cdot X+F(C_pX)$ in the slice-preserving chart $y=(t,x)=C_p X$ of §2, $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$, $q=dF\in C(J,H^\infty(\mathbb R^3))$, $0<|J|\le1$. Take $5/3\le r=1+\gamma\le7/4$, $E=\sup_J\|q\|_{H^r}$ sufficiently small and $\delta_p=(|p|+E)E$. All slopes used in coefficients satisfy $Q(P(v))\ge3Q_p/4$, $-H_v^{00}\ge1/2$. Constants are uniform in the plane, $r$, $J$, both orientations, $j$ and higher norms for fixed plane bounds, cutoff and profiles. A displacement constant $C_0$ enters only where indicated.

Use $m=\operatorname{diag}(-1,1,1,1)$, $\bar m=m+dw^2$, the upward normal $\nu_v$, $a_v=Q(P(v))^{-1/2}$, $\mathbf g_v=\mathcal E_v^T\bar m\mathcal E_v$, $H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$ and $\varrho_v=a_0/a_v$ as in §2. On the graph use $\mathbf g=\mathbf g_q$, $H=H_q$, $\varrho=\varrho_q$, $\Theta=a_q\partial q$,
$$
 T=-nHdt,\quad n=(-H^{00})^{-1/2},\quad
 \partial_t=nT+\beta_{\rm sh},\quad
 dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g,\qquad
 d\mu_g=\sqrt{\det g}\,dx .
$$
The positively oriented frame $e^{(l)}=Y_l C(G_l)$ of §2 has future time column for $\mathbf g_{s_l}$. Use its limit $e$ on the graph, $e_0$ future, and $\vartheta=e^{-1}$. Norms use positive components and $dt,dx$. Coordinate derivatives at faces are taken from inside, including in linear combinations pointing out of the slab.

Write $\mu_l=2^l$, $q_l=P_l q$, $s_l=\mathsf S_l q$, $d_l=\|q_l\|_\infty$, $B^2=\sum_l\mu_l d_l^2$, $\mathcal I(q,I)=\int_I B^2\,dt$. With $a=\mu_j^{-1}$, §2 and Cauchy–Schwarz give
$$
 \begin{gathered}
 \sum_l d_l\lesssim E,\quad \sum_{l>j}d_l\le\sqrt a B,\qquad
 \|\partial_{t,x}s_j\|_\infty\lesssim\Lambda_j
 =\sum_l\min(\mu_l,\mu_j)d_l\lesssim a^{-1/2}B,\\
 \|\mathbf D e\|_\infty+\sup_l\|\mathbf D^{s_l}e^{(l)}\|_\infty\lesssim B^2,
 \qquad |e^{(l)}-I_4|+|e-I_4|+|\varrho-1|\lesssim\delta_p .
 \end{gathered}                                                    \tag{1}
$$
The time slot uses $\partial_t s_j=\mathsf S_j(A^i(q)\partial_iq)$, including high returns. The algebraic time row at $s_j$ would give a different expression.

## The moving projection

Write $y'=(t',x')$, $h=y'-y=(\tau,z)$, $v=s_j(y)$, $A=e^{(j)}(y)$, $\epsilon_F=F(y')-F(y)-v(h)$. For a second slope $w'$ define
$$
 R(v,w')=I_4+U_v\otimes(w'-v),\qquad
 \mathcal C_y=A^{-1}H_v\mathcal E_v^T\bar m=m^{-1}(\mathcal E_v A)^T\bar m .
$$
In fact $\mathcal E_v h=(C_p^{-1}h,(\ell+v)(h))$ and $Z=(0,1)=\mathcal E_v U_v+a_v\nu_v$. Thus
$$
 \mathcal C_y\mathcal E_{w'}=A^{-1}R(v,w'),\qquad
 \mathcal C_y\nu_{w'}=-a_{w'} A^{-1}H_v(w'-v).
$$
The immersion difference is $\mathcal E_v h+Z\epsilon_F$. Its normal coefficient is $a_v\epsilon_F$ and its projected components are
$$
 a\theta_j=\mathcal C_y(\mathcal E_v h+Z\epsilon_F)
     =A^{-1}(h+U_v\epsilon_F),\qquad |a\theta_j-h|\lesssim\delta_p |h| .
                                                               \tag{2}
$$
For this last global bound integrate $q$ on the segment, use $|U_v|\lesssim |p|+E$ and (1).

Let $\mathcal D_c=e_c^y+e_c^{y'}$ with the full columns at both ends, $\dot v=e_c^y s_j(y)$ and $\Omega_c=A^{-1}\mathbf D^{s_j}_{e_c}e^{(j)}(y)$. Direct differentiation gives
$$
 \begin{aligned}
 \mathcal D_c\epsilon_F
   &=(q(y')-v)(e_c(y'))-(q(y)-v)(e_c(y))-\dot v(h),\\
 e_c^y A^{-1}&=-\Omega_c A^{-1}+A^{-1}(U_v\otimes\dot v),\\
 dU_v[\dot v]+\dot v(U_v)U_v&=a_v^2H_v\dot v .
 \end{aligned}
$$
The last line follows from $\mathbf g_v U_v=\ell+v$ and $1-(\ell+v)(U_v)=a_v^2$. The $\dot v(h)$ terms cancel exactly. This leaves
$$
 \begin{aligned}
 a\mathcal D_c\theta_j
 &= -\Omega_c\,a\theta_j + a_v^2 A^{-1}H_v\dot v\,\epsilon_F\\
 &\quad+A^{-1}\big(R(v,q(y'))e_c(y')-R(v,q(y))e_c(y)\big).
 \end{aligned}                                                     \tag{3}
$$
As a sign check, for each coordinate derivative at $y$,
$$
 \partial(\mathcal E_v A)
 =\mathcal E_v\mathbf D^{s_j}_{\partial}e^{(j)}
       +a_v\nu_v\otimes((\partial v)\circ A),\qquad
 \partial\nu_v=-a_v\mathcal E_v H_v\partial v .
$$
These follow from the vertical decomposition and orthogonality. In $\partial\mathcal C_y$ the tangential term in direction $e_c$ gives $-\Omega_c\mathcal C_y$ by $m$-skewness. The normal term pairs with $a_v\epsilon_F$ to give the second term in (3) with a plus sign.

For $|h|\le C_0 a$ put
$$
 S=\sqrt a(B(t)+B(t'))+\mathcal I(q,[t,t']_*)^{1/2}.
$$
Use the interval between the times, with zero mass at equal times. Join $y$ to $(t,x')$ and then to $y'$ with unsigned coordinate length $d\ell_*$. The length is $O_{C_0}(a)$ and $\int B^2\,d\ell_*\lesssim_{C_0}S^2$. Hence (1) gives
$$
 \int|\partial s_j|\,d\ell_*+\sup_{\rm path}|s_j-v|\lesssim_{C_0} S,\qquad
 |\epsilon_F|\le\int (|s_j-v|+\sqrt a B)\,d\ell_*\lesssim_{C_0} a S .
                                                               \tag{4}
$$
This avoids division by $|t'-t|$. The moving terms in (3) cost $O_{C_0}(S^2)$.

For the two endpoints hold $v$ fixed. The identities
$$
 \begin{aligned}
 U_v-R(v,w')U_{w'}&=-a_{w'}^2H_v(w'-v),\\
 R(v,w')R(w',w'')-R(v,w'')&=-a_{w'}^2H_v(w'-v)\otimes(w'-w'')
 \end{aligned}
$$
follow by projecting $Z$ first at $w'$ and then at $v$, and by multiplication. Consequently along the path, for $w'=s_j$,
$$
 \partial\big(R(v,w')e^{(j)}\big)
 =R(v,w')\mathbf D^{s_j}_\partial e^{(j)}
    -a_{w'}^2H_v(w'-v)\otimes((\partial w')\circ e^{(j)}).
$$
Integration costs at most $C\int(B^2+S|\partial s_j|)\,d\ell_*\lesssim_{C_0} S^2$. At either endpoint take $w'=s_l$, $w''=s_{l-1}$ for $l>j$. Since $Y_l=R(w',w'')Y_{l-1}$, the second product identity bounds the increment of $R(v,s_l)Y_l$ by $C|s_l-v|d_l$. The normalization adds $O(d_l^2)$ by the Gram decrement in the proof of §2, eq:frame-control. There $Y_l$ stays bounded, $G_l-G_{l-1}=-a_{s_l}^2(q_l\circ Y_{l-1})^T(q_l\circ Y_{l-1})$ in row notation, and $C(G)$ has bounded differential. Since $|s_l-v|\lesssim_{C_0}S$ and $\sum_{l>j}d_l\le S$ at each endpoint, both tails cost $O_{C_0}(S^2)$. Passing to the smooth limit and dividing (3) by $a$ proves
$$
 |\mathcal D_c\theta_j|\lesssim_{C_0}
 B(t)^2+B(t')^2+a^{-1}\mathcal I(q,[t,t']_*).                    \tag{5}
$$
No restriction relating $a$ to $|J|$ was used. Estimating the endpoint increments before their projection loses the factor $|s_l-v|$.

## Supports, volume and normalization

Now $j\ge1$, $a\le |J|$. Take $\iota=1$ on the earlier closed half $J^+$ and $\iota=-1$ on the later closed half $J^-$. At the midpoint retain both separately. Take smooth nonnegative unit mass profiles $\zeta$ supported compactly in $(1/32,1/16)$ and $g_*$ even supported compactly in $|z|<1/4$. With $\psi=-\Delta g_*$ define
$$
 (K^\iota,K_*^\iota)(\theta)=\zeta(\iota\theta^0)(\psi,g_*)(\theta_{\rm sp}),
 \quad (Z_1,Z_*)=a^{-4}(K^\iota,K_*^\iota)(\theta_j).
$$
Integrate in $y'$ over $J\times\mathbb R^3$ in $dV_{\mathbf g}(y')$. Write
$$
 (\mathcal N,\mathcal N_*)=\int (Z_1,Z_*)\,dV_{\mathbf g},\qquad
 \alpha=\mathcal N/\mathcal N_*,\qquad
 \mathcal K=Z_1-\alpha Z_*,\qquad
 \mathcal T f=\int\mathcal K f\,dV_{\mathbf g}.
$$
By (2) and $|\theta|<\sqrt{17}/16$, for small $E$ both kernels, their first derivatives, the flat profiles at $h/a$ and the frozen profiles at $A_*^{-1}h/a$ for $A_*=I_4+O(\delta_p)$ are supported in
$$
 \mathcal H_a^\iota=\{ |h|<a/3,\quad a/64<\iota\tau<a/8\}.
$$
For the indicated sign $t'$ lies strictly inside $J$, since there is room $|J|/2\ge a/2$ in that direction. This holds at either outer face and at either choice at the midpoint, including $a=|J|$.

The map $y'\mapsto\theta_j$ is one-to-one since the perturbation of $h$ inside $A^{-1}$ in (2) has Lipschitz constant $O(\delta_p)$. For either profile support solve $h=aA\theta-U_v\epsilon_F(y,y+h)$ by contraction on $\overline{\mathcal H_a^\iota}$. This set stays in the slab after adding $y$. The right side differs from $a\theta$ by $O(a\delta_p)$ there, proving coverage by the strict margins.

Put $\xi=q(y')-v$ and $d=1+\xi(U_v)>1/2$. Orientation gives $\det A=\varrho_v^{-1}$. Then
$$
 \begin{aligned}
 a\partial_{y'}\theta_j&=A^{-1}(I_4+U_v\otimes\xi),&
 \det(a\partial_{y'}\theta_j)&=\varrho_v d,\\
 dV_{\mathbf g}(y')&=a^4 J_*\,d\theta_j,&
 J_*=\frac{\varrho_{q(y')}}{\varrho_v d},\qquad
 J_*^2&=1+\frac{a_v^2H_v(\xi,\xi)}{d^2}.
 \end{aligned}                                                    \tag{6}
$$
Indeed $U_v=a_v^2 C_p m^{-1}P(v)$ and $H_v=C_p m^{-1} C_p^T-a_v^{-2}U_v\otimes U_v$ by the physical inverse. Expanding $Q(P(v)+C_p^T\xi)/Q(P(v))$ gives $d^2+a_v^2H_v(\xi,\xi)$. This contraction is signed. The positive root obeys $|J_*-1|\lesssim|\xi|^2$.

Define $M_a(t)=a^{-1}\mathcal I(q,[t,t+\iota a/8]_*)$. Since $\int K^\iota=0$, $\int K_*^\iota=1$ and $|\xi|\lesssim\min(E,S)$ by (1), (4), we get
$$
 \mathcal N_*\ge1/2,\qquad
 |\mathcal N|+|\mathcal N_*-1|+|\alpha|
 \lesssim\min\big(E^2,a(B(t)^2+M_a(t))\big).                    \tag{7}
$$
For the term $aB(t')^2$ in $S^2$, change back to $a^{-4}\,dh$ up to a bounded factor, then use the spatial volume $O(a^3)$. In coordinate measure the kernel $\widetilde{\mathcal K}(y,h)=\varrho(y+h)\mathcal K(y,y+h)$ satisfies
$$
 \begin{aligned}
 &\int\widetilde{\mathcal K}\,dh=\int a^{-4} K^\iota(h/a)\,dh=0,\qquad
 |\mathcal K|\lesssim a^{-4},\\
 &|\widetilde{\mathcal K}-a^{-4}K^\iota(h/a)|\lesssim\delta_p a^{-4}.
 \end{aligned}                                                     \tag{8}
$$
Here (1), (2) and Lipschitz continuity of the profile enter as well as (7). The smaller correction in (7) alone cannot pay for the entire change of coordinates.

## Differentiation and current

At fixed $y$ the adjoint in $dV_{\mathbf g}(y')$ is $e_c^*=-e_c-\operatorname{div}_{\mathbf g}e_c$. Here
$$
 \operatorname{div}_{\mathbf g}e_c
 =\varrho^{-1}\partial_\alpha(\varrho e_c^\alpha)
 =m^{kl}\mathbf g(\mathbf D_{e_k}e_c,e_l)=O(B^2).
$$
The input support avoids both time boundaries. Thus the kernel of $[e_c,\mathcal T]$ in graph volume is $\mathfrak C_c\mathcal K$ with $\mathfrak C_c=\mathcal D_c+(\operatorname{div}_{\mathbf g}e_c)(y')$. Acting on $Z_1,Z_*$ gives the last majorant below by (5). Integrating these commutator kernels gives $e_c\mathcal N,e_c\mathcal N_*$, since the input derivative kills $1$. Spatial integration followed by the $t'$ integral costs $O(M_a(t))$ for the $B(t')^2$ term. Apply the quotient rule and include $-(e_c\alpha)Z_*$ to conclude
$$
 \begin{aligned}
 |\partial_{t,x}\mathcal N|+|\partial_{t,x}\mathcal N_*|
                 +|\partial_{t,x}\alpha|&\lesssim B(t)^2+M_a(t),\\
 \int\mathfrak C_c\mathcal K\,dV_{\mathbf g}(y')&=0,\\
 |\mathfrak C_c\mathcal K|&\lesssim a^{-4}
     (B(t)^2+B(t')^2+M_a(t))\,\mathbf1_{\mathcal H_a^\iota}(h).
 \end{aligned}                                                     \tag{9}
$$
The first line uses the bounded inverse frame to recover all coordinate derivatives from all four columns. The second follows from $\mathcal T1=0$. At the midpoint take the derivative of each separate operator up to its own face.

Take any closed interval $I\subseteq J^\iota$ of positive length and let $I^+=I+\iota[0,a/8]\subseteq J$. Put
$$
 b_l(I^+)=\mu_l\sup_{I^+}\|q_l\|_2+\sum_{\beta=0}^3\sup_{I^+}\|\partial_\beta q_l\|_2,\qquad
 D_j(I^+)=\mathfrak d_a(b(I^+))=\sum_l\min(1,a\mu_l)b_l(I^+).
$$
For a fixed $h\in\mathcal H_a^\iota$, $I\subseteq I^+\cap(I^+-\tau)$. The three coefficients in the last line of (9) have $t$ integrals over $I$ bounded respectively by $1,1,1/8$ times $\mathcal I(q,I^+)$, by translation and Fubini. Apply §4, eq:displacements on $I^+$ to $w_{kb}=\Theta(e_k,e_b)$ and the scalar source $\mathcal S_b=(m^{ck}e_c w_{kb},e_c w_{kb}-e_k w_{cb})$, summing $c,k$ in the trace only. Use the choice $\rho_*=1$ here since the measure already contains $\varrho$. At fixed displacement,
$$
 \sup_I\|\delta_h w\|_2\lesssim D_j(I^+),\qquad
 \int_I\|\delta_h\mathcal S\|_2\,dt\lesssim\mathcal I(q,I^+)D_j(I^+).
$$
Subtract the value at $y$ in (8), (9). Take $L^2_x$ and the indicated time norm before integrating in $h$, whose volume cancels $a^{-4}$. This gives the field and flat comparison below and
$$
 \|\mathcal T\mathcal S\|_{L^1_I L^2_x}
   +\sum_c\|[e_c,\mathcal T]w\|_{L^1_I L^2_x}
 \lesssim\mathcal I(q,I^+)D_j(I^+).
$$
The calculation needs no moving supremum of source differences inside $L^1_t$.

Let $V=\mathcal T w$ and $G_*^{(b)}=\vartheta^T V_{\cdot b}$ in coordinates. For one such $G=G_*^{(b)}$ write $\mathfrak L G=(f,\Omega)=(\mathbf D^\alpha G_\alpha,dG)$. Then
$$
 \begin{aligned}
 f&=m^{ck}\big(e_cV_{kb}-G(\mathbf D_{e_c}e_k)\big),\\
 \Omega(e_c,e_k)&=e_cV_{kb}-e_kV_{cb}-G([e_c,e_k]).
 \end{aligned}                                                    \tag{10}
$$
The scalar derivatives give $\mathcal T\mathcal S_b$ plus contracted commutators. Both coframe terms cost $O(B(t)^2D_j(I^+))$ in $L^2_x$ by torsion freeness and (1), including the mixed curls.

For clarity, the multiplier of §3 is $e_0$. For each real column put $S_G=G\otimes G-\mathbf g H(G,G)/2$, $\mathfrak j^\alpha=-S_G^\alpha{}_\beta e_0^\beta$ and $z_k=G(e_k)$. Its coordinate and frame identities are
$$
 \begin{aligned}
 \varrho^{-1}\partial_\alpha(\varrho\mathfrak j^\alpha)
 &=-fG(e_0)-G^\alpha e_0^\beta\Omega_{\alpha\beta}
            -S_G^\alpha{}_\beta\mathbf D_\alpha e_0^\beta\\
 &=-fz_0-\sum_{i=1}^3 z_i\Omega(e_i,e_0)
        -\sum_{k=0}^3 m^{kk} S_G(e_k,\mathbf D_{e_k}e_0),\\
 2\mathfrak j&=|z|^2e_0-2z_0\sum_{i=1}^3 z_i e_i,\qquad
 2\varrho\mathfrak j^0 dx=2S_G(T,e_0)d\mu_g .
 \end{aligned}
$$
The later slice enters with plus sign and the earlier with minus. With $e_0=\eta T+v_1 E_1$, $v_1\ge0$, $\eta^2=1+v_1^2$, $E_i$ slice orthonormal, put $h_0=G(T)$ and $h_i=G(E_i)$. Then
$$
 2S_G(T,e_0)=\tfrac12(\eta+v_1)(h_0+h_1)^2+
 \tfrac12(\eta-v_1)(h_0-h_1)^2+\eta(h_2^2+h_3^2).
$$
All four components are controlled on these spacelike faces. There is no optical weight or eikonal defect cost. The frame formula gives $2\varrho\mathfrak j^0=|z|^2+O(\delta_p)|G|^2$. The averaged forms are locally $C^1$ up to each face by the support margins. Apply §3, eq:unit to the whole array in either direction, using (10). Equivalently integrate the derivative of the regularized square root of the total slice mass before removing the regularization. With $\mathcal T^0$ the flat operator in (8), this proves
$$
 \begin{aligned}
 \sup_I\|V\|_2&\lesssim D_j(I^+),\\
 \sum_b\|\mathfrak L G_*^{(b)}\|_{L^1_I L^2_x}
     &\lesssim \mathcal I(q,I^+)D_j(I^+),\\
 \big|\|V(t)\|_2-\|V(s)\|_2\big|
     &\lesssim(\delta_p+\mathcal I(q,I^+))D_j(I^+)\qquad (s,t\in I),\\
 \sup_I\|V-\mathcal T^0 w\|_2&\lesssim\delta_p D_j(I^+),\\
 \mathcal T^0 w(t)&=\int\zeta(\sigma)\,\psi_a*w(t+\iota a\sigma)\,d\sigma,
 \qquad \psi_a(z)=a^{-3}\psi(z/a).
 \end{aligned}                                                     \tag{11}
$$
The norm comparison keeps coefficient one at either starting face, even at zero mass. Evenness of $\psi$ and the positive measure under the time substitution give the last identity for both signs.

## Additional kernel estimates for the projected one-forms

Reapply the construction with any closed $K\subseteq J$, $|K|\ge a$, as the slab. Each half uses its own sign, including on a new source piece. Thus (11) may use $D_j(K)$ and $\mathcal I(q,K)$ on the whole half. Restricting a previously chosen sign to an arbitrary smaller slab need not give this property.

For a locally $C^1$ complex one-form $G$ through the faces set $E_G(K)=\sup_K\|G\|_2$, $\mathcal F_G(K)=\|\mathfrak L G\|_{L^1_KL^2_x}$ and assume both finite. Define $G_*=\vartheta^T\mathcal T(e^T G)$. For $0<\epsilon<1/4$, $R>4$ let $\mathsf P$ be sharp spatial projection to $\epsilon/a\le|\xi|\le R/a$. Then
$$
 \begin{aligned}
 E_{G_*}(K^\iota)&\lesssim E_G(K),\\
 \mathcal F_{G_*}(K^\iota)&\lesssim\mathcal F_G(K)+\mathcal I(q,K)E_G(K),\\
 \sup_{K^\iota}\|(1-\mathsf P)G_*\|_2
   &\lesssim(\epsilon^2+R^{-2}+\delta_p)E_G(K).
 \end{aligned}                                                      \tag{12}
$$
For the first two lines use the absolute majorants (8), (9) at fixed $h$. Solve (10) for the input scalar trace and curl, apply $\mathcal T$, then use (10) at the output. The two connection costs are bounded by $CB^2|G|$ at input and $CB^2|G_*|$ at output. No control of arbitrary one-form differences or input frequencies is needed. In the third line replace the coordinate matrix kernel
$$
 \widetilde{\mathcal K}_{\rm form}(y,h)=
 \widetilde{\mathcal K}(y,h)\,\vartheta(y)^T e(y+h)^T
$$
by $a^{-4}K^\iota(h/a)I_4$ using (1), (8) at cost $C\delta_p E_G(K)$. At fixed time shift the flat spatial multiplier is $|a\xi|^2\int g_*(z)e^{-\mathrm i a\xi\cdot z}\,dz$, giving the asserted two tails, including zero. The constant is independent of the band. These estimates apply on long enough pieces only.

The local inverse requires a comparison to a frozen plane with a cell-dependent error that is square summable. Write $L_p=|p|+E$. For a closed cell $C$ of length $a$ from a uniform grid meeting $K$ set
$$
 W=(C+[-4a,4a])\cap K,\quad
 \bar s\in\operatorname*{arg\,min}_W\Lambda_j,\quad
 \sigma_C=a\Lambda_j(\bar s),\quad
 \Gamma_x(X')=a^{-3}(1+|X'-x|/a)^{-12},\quad
 \|f\|_{x,a}^2=\int\Gamma_x(X')|f(X')|^2\,dX'.
$$
Here $X'$ is spatial. For each center $x$ freeze $v_*=s_j(\bar s,x)$, $A_*=e^{(j)}(\bar s,x)$. For $s\in W$,
$$
 \begin{aligned}
 \|q(s)-v_*\|_{x,a}+\|s_j(s)-v_*\|_{x,a}&\lesssim\sigma_C,\\
 \|e(s)-A_*\|_{x,a}+\|e^{(j)}(s)-A_*\|_{x,a}&\lesssim L_p\sigma_C .
 \end{aligned}                                                     \tag{13}
$$
At $\bar s$ use the slope tail $\sum_{l>j}d_l\le a\Lambda_j$, the frame tail bounded by $C L_p\sum_{l>j}d_l$ from §5, eq:coefficient-increments, and the spatial Lipschitz bounds $C\Lambda_j$, $CL_p\Lambda_j$ for $s_j,e^{(j)}$ by summing increments. To propagate the first estimate put $z'=q-v_*$, $R_*=\varrho_q-\varrho_{v_*}-d\varrho_{v_*}[z']$ and
$$
 \mathfrak h^\alpha=\delta^\alpha_0 R_*-z'_0\partial_{q_\alpha} R_* .
$$
Closedness and $\partial_\alpha(\partial_{q_\alpha}\varrho_q)=0$ give $\partial_\alpha\mathfrak h^\alpha=0$ for fixed $v_*$. Since $d^2\varrho_0=Q_p^{-1}m^{-1}$ by §3, eq:area-density, $\mathfrak h^0=(2Q_p)^{-1}|z'|^2+O(E|z'|^2)$ and $|\mathfrak h^{\rm sp}|\lesssim|z'|^2$. Integrate against $\Gamma_x$ in coordinate measure. Spatial exhaustion is justified by bounded $z'$ and integrable $\Gamma_x$. The bound $|\partial\Gamma_x|\le12\Gamma_x/a$ almost everywhere and $|W|\le9a$ give (13) for $q$ in both directions by Gronwall.

For the frame, let $\Delta$ compare the slices $s,\bar s$. The first estimate for $q$, uniform in centers, gives $\sup_x\|\Delta q\|_{x,a}\lesssim\sigma_C$. Every spatial cutoff is bounded on this supremum by its kernel $L^1$ norm, translating the center with the input. Thus $\sup_l\sup_x\|\Delta s_l\|_{x,a}\lesssim\sigma_C$. Together with the estimate at $\bar s$ this proves (13) for $s_j$. For the products of §2,
$$
 \|\Delta e^{(n)}\|_{x,a}\lesssim L_p
                 \sup_{0\le l\le n}\|\Delta s_l\|_{x,a}.
$$
Indeed expand $\Delta Y_n$ with factors from $s$ on the left, $\bar s$ on the right. The terms with $\Delta U_{s_l}$ cost $C\sum_l d_l(\bar s)\sup_l\|\Delta s_l\|_{x,a}$. The other terms are
$-\sum_{l=0}^n A_l(\Delta s_l-\Delta s_{l-1})$ where
$$
 A_l z''=R_n(s)\cdots R_{l+1}(s)(U_{s_l(s)}\otimes z'')Y_{l-1}(\bar s).
$$
These maps have supremum norm $O(L_p)$. Changing the three factors in turn gives $\|A_{l+1}-A_l\|_\infty\lesssim d_{l+1}(s)+d_l(\bar s)$. Sum by parts and use the bounded derivative of the normalization in $Y$, with its slope derivative $O(L_p)$. This proves (13) for $n=j$ and the limit. On a common $K$, $\sum_{j:\,a\le |K|}\sum_C\sigma_C^2\lesssim\mathcal I(q,K)$, since $|W|\ge a$, the overlap is bounded at each scale and $\sqrt a\,\Lambda_j$ is the convolution of $\sqrt{\mu_l}d_l$ by $2^{-|j-l|/2}$.

For $t\in C\cap K^\iota$, hold $x,v_*,A_*$ fixed in the spatial norm in $X'$, taking $y=(t,X')$. For each fixed $h$ define
$$
 L_{A_*}(h)=a^{-4}K^\iota(A_*^{-1}h/a)/\det A_* .
$$
Extend the kernels by zero outside $\mathcal H_a^\iota$. We claim
$$
 \begin{aligned}
 \|\alpha(t)\|_{x,a}&\lesssim L_p\sigma_C,\\
 \|\widetilde{\mathcal K}(\cdot,h)-L_{A_*}(h)\|_{x,a}
 +\|\widetilde{\mathcal K}_{\rm form}(\cdot,h)-L_{A_*}(h)I_4\|_{x,a}
 &\lesssim a^{-4}L_p\sigma_C\,\mathbf1_{\mathcal H_a^\iota}(h).
 \end{aligned}                                                     \tag{14}
$$
Indeed every intermediate time belongs to $W$ and translations by $O(a)$ preserve the local norm up to a fixed factor. Integrating $q-s_j(y)$ on the segment gives $\|\epsilon_F\|_{x,a}\lesssim a\sigma_C$ by (13), with $s_j(y)$ fixed along each segment. Thus $\|\theta_j-A_*^{-1}h/a\|_{x,a}\lesssim L_p\sigma_C$. The slope derivative of $\varrho$ is $O(L_p)$, and $\varrho_{v_*}=1/\det A_*$. Apply the Lipschitz profile bound first to the uncorrected kernels. Integrating against $dh$ and using $\int L_{A_*}=0$ gives the first line by (7). Insert the correction and the two frame factors by (13), proving the second.

For the low function $w^0=\mathsf S_{j-4}w(t)$ held fixed in time ($0$ if $j<4$), the scalar kernel difference in (14) has zero integral in $h$. The input can therefore be replaced by $w^0(X'+z)-w^0(X')$, whose local norm is $\lesssim a\|\partial_x w^0\|_{x,a}$. This gives the extra $a$ by Cauchy–Schwarz in the weighted spatial integral before integrating over $h$. In the matrix kernel the varying frame factors prevent the same subtraction. The two uses must be kept distinct.

## Checks at the faces

* On any admissible affine plane with $q=0$ the normalized chart has $T=\partial_t$, $n=1$, $u=x\cdot\omega-t$, $b=1$, $L'=L=\partial_t+\omega\cdot\partial_x$. There $e=I_4$, $a\theta_j=h$, $J_*=1$, $(\mathcal N,\mathcal N_*)=(0,1)$ and each commutator vanishes. Even at $|J|=a$ the two flat operators sample opposite time shifts at the midpoint.
* For a null jet take $p=0$, $u=x^1-t$, $F=f(u)$, $\lambda=f'(u)$, $\lambda_j=\mathsf S_j\lambda$. Then $Q=1$, $H=m^{-1}-\lambda^2 L'\otimes L'$ with $L'=\partial_t+\partial_1$, $n=(1+\lambda^2)^{-1/2}$, $b=1/n$, and $\Theta=f''(u)du\otimes du$ has zero trace. The cutoff frame is $I_4-\lambda_j^2L'\otimes du/2$. Indeed all products lie in $I_4+\mathbb R(L'\otimes du)$ by nilpotence, and orthonormality fixes the coefficient. Its covariant derivative vanishes. Here $J_*=1$ and (2) gives
$$
 a\theta_j=h+L'\big(\lambda_j(y)(F(y')-F(y))-\lambda_j(y)^2du(h)/2\big).
$$
Writing $\lambda_j$ at $y$ and a dot for $d/du$, the two contributions in (3) are visible separately,
$$
 a\mathcal D_c\theta_j
 =L'(\partial_c u)\left(\dot\lambda_j\epsilon_F+
     \frac{(\lambda(y)-\lambda_j)^2-(\lambda(y')-\lambda_j)^2}{2}\right).
$$
At either face choose $u(y)=0$, $h=(\iota a s,0)$ with $1/32<s<1/16$. For $\lambda=d\sin(u/(2a))$ the cutoff keeps the wave and the parenthesis equals $d^2(1-\cos(s/2))^2/2$. For $\lambda=d\cos(3u/a)$ the cutoff removes it and only the projected tail $d^2\sin^2(3s)/2$ survives. In the second case the normal difference is of order $d$ for fixed $s$, so its absolute size alone cannot give (5). These are pointwise tests on an exact planar wave with infinite transverse volume.
* To test a nonzero signed correction, take $p=0$, $y=0$ at either outer face and $F=d^{-1}\log(\cosh(dt)/\cos(dx^1))$ near the profile supports, $0<d\ll1$. Locally $F_t=\tanh(dt)$, $F_1=\tan(dx^1)$ and $(1+F_1^2)F_{tt}=(1-F_t^2)F_{11}$, with $F_{t1}=0$ and $Q>0$. Extend this height by a smooth even spatial cutoff equal to one on $|x|\le1$, supported on $|x|<2$. At $t=0$ all truncated slopes at the origin vanish by parity. Hence $A=I_4$, $v=0$, $\theta_j=h/a$ there. On either support
$$
 J_*=1+\tfrac12(da)^2\big((\theta^1)^2-(\theta^0)^2\big)+O((da)^4).
$$
Thus $\alpha=-(da)^2+O((da)^4)$ since $\int(-\Delta g_*)z_1^2\,dz=-2$. This tests (6)–(8) algebraically. The extension solves the equation only on the indicated patch. Neither test claims sharpness on the global Sobolev class.

## Comparison, versions and boundary of this calculation

The coordinate identity (3) and the two projection product formulas reproduce L18 eq:ch-ambient and eq:ch-step. Formula (6) checks eq:ch-jacobian by the physical inverse. Bounds (7)–(11) recover eq:ch-normalize, eq:ch-kernel, eq:ch-main and eq:ch-flat, with $r$ of L18 replaced by $a$ and its chord $\vartheta$ by $\theta_j$. The comparison uses no existence or sharpness assertion from that module.

For L24, (12) gives eq:trf-averageenergy and eq:trf-band for general forms. Equations (13)–(14) check the kernel comparison before eq:trf-average, with $\sigma_C$ equal to its $\omega_{jb}$. After eq:trf-w the low subtraction uses the scalar zero integral in (8), (14). After eq:trf-gain the actual averaged column uses just the first two lines of (11) on $K^\iota$. These uses need the kernel itself and its commutator as well as the bound on the averaged column. The propagation of the frozen equation, its inverse and the observation estimate are separate.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L45.md) | First calculation and item 1 | 802B5C2C9A92 |
| [Master](../review/2026-12-26-publication-03-final/main.tex) | 26 December, edition 03 | 9E059A3D0778 |
| [§1](../review/2026-12-26-publication-03-final/sections/theorem.tex) | eq:graph, eq:blocks | 7BA10FD03844 |
| [§2](../review/2026-12-26-publication-03-final/sections/geometry.tex) | eq:chart through eq:solved, prop:frame and proof, eq:transport | 13622645D624 |
| [§3](../review/2026-12-26-publication-03-final/sections/energy.tex) | lem:energy, eq:unit, eq:divergence, eq:scalar-source, eq:area-density | 64824FCC7B06 |
| [§4](../review/2026-12-26-publication-03-final/sections/sources.tex) | eq:scalar-system, eq:cutoff-sums, lem:displacements, eq:displacement-average | F56409F9D2C0 |
| [§5](../review/2026-12-26-publication-03-final/sections/reconstruction.tex) | eq:coefficient-increments | 49DC7541BDA3 |
| [L18](../tex/chords.tex) and [verdict](L18-04-result.md) | Lemmas 1–2, verdict (1)–(4) | B8FFB05CA7B9, A8EE5E7825EE |
| [L24](../tex/transfer.tex) and [verdict](L24-04-result.md) | eq:trf-local through eq:trf-average, eq:trf-averageenergy, eq:trf-band, eq:trf-w, eq:trf-gain | CD946C94DD26, 6702CFAA3A60 |
| [L19](../tex/propagation.tex) | Next target eq:pr-residual | 38C7D1A39BB5 |

The first formula beyond this calculation, for $\mathcal D z=(\operatorname{div}_x z_{\rm sp},\partial_x z_0)$ on each column, is
$$
 \|\Pi_j(\partial_t-\mathcal D)w(t)\|_2
   \stackrel{?}{\lesssim}\delta_p\mu_jD_j(J),\qquad
 \Pi_j=P_j\ \text{or}\ \psi_a* .
$$
It must also cover the ball and $a>|J|$ for direct short propagation. The midpoint norm identity, the trace sum and the integrated article text are outside this derivation. No endpoint conclusion follows.
