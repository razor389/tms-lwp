# L42-01 · Full frame in the chart of a timelike plane

26 December 2026 · [Publication card](L42.md) · [Conventions](../notes/notation.md)
· [Earlier module](../tex/frame.tex) · [L13 verdict](L13-04-result.md)

**Verdict on the calculation.** The L42 bound holds for every derivative and every column, with uniform constants. The connection increments are absolutely summable with the mixed tail in L13. Retain the estimate for the unnormalized derivative in (8) as well. This is a derivation for integration, prior to fresh review of the unified manuscript.

## 1. Scope and statement

Write $X=(\tau,z)$, $\phi=c_0+p\cdot X+f$, $m=\operatorname{diag}(-1,1,1,1)$, $Q(P)=1+m^{-1}(P,P)$, $|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$. Use
$$
 D_p^2=I_3+p_{\rm sp}p_{\rm sp}^T,\quad D_p>0,\quad
 \beta_p=p_0D_p^{-2}p_{\rm sp},\quad n_p=\sqrt{Q_p}/\det D_p,\qquad
 y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))=(t,x).
$$
Indeed $D_p^2\beta_p=p_0p_{\rm sp}$ and $n_p^2=1-p_0^2+|D_p\beta_p|^2$. Thus $C_p^TmC_p=m+p\otimes p$, $\det C_p=\sqrt{Q_p}$, and $C_p^{\pm1}$ are uniformly bounded. The chart preserves the physical slices and increasing time. Set $F=f\circ C_p^{-1}$, $q=d_yF$, $\ell=C_p^{-T}p$, $P(v)=p+C_p^Tv$. In particular $d_X\phi=P(q)$.

On a closed interval $0<|J|\le1$ assume a smooth exact graph with $q\in C(J,H^\infty(\mathbb R^3))$ and
$$
 2/3\le\gamma\le3/4,\qquad \delta=\gamma-1/2,\qquad
 E_t=\|q(t)\|_{H^{1+\gamma}},\qquad E=\sup_J E_t\le\varepsilon.
$$
For the strict theorem take $\gamma=\min(s-2,3/4)$, $s>8/3$. This estimate needs no integrated smallness. Derivatives at the two faces use increasing coordinate time from inside $J$. Use positive component norms and $dx$, $dt$.

Use ordinary products and spatial Fourier multipliers only. For a smooth real even $\chi$ equal to one on the unit ball and zero outside radius two, take $\mu_j=2^j$, $\mathsf S_j=\chi(-i\partial_x/\mu_j)$, $\mathsf S_{-1}=0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$, $j\ge0$, including the ball. At one time put
$$
 s_j=\mathsf S_jq,\quad q_j=P_jq,\quad d_j=\|q_j\|_\infty,\quad
 \Lambda_j=\sum_{k\ge0}\min(\mu_k,\mu_j)d_k,\qquad
 B_{>l}^2=\sum_{j>l}\mu_j d_j^2,\qquad B=B_{>-1}.
$$
Put $s_{-1}=0$, $\Lambda_{-1}=0$. Write $q_{\rm t}$ for the time component.

Let $e^{(j)}$ be the orthonormal frame of §3 for slope $s_j$, $K_j=\mathbf D^{s_j}e^{(j)}$ its array of derivatives with the connection of that slope, $e^{(-1)}=I_4$, $K_{-1}=0$. Write $L_p=|p|+E_t$ in the following slice estimates. Uniformly in $j\ge0$ and $l\ge-1$,
$$
 \begin{aligned}
 \|\partial_{t,x}s_j\|_\infty&\lesssim\Lambda_j
      \lesssim\min(\mu_j^{1-\delta}E_t,\sqrt{\mu_j}B),\\
 \|e^{(j)}-I_4\|_\infty+\|(e^{(j)})^{-1}-I_4\|_\infty
      &\lesssim L_p E_t,\qquad
 \|\partial_{t,x}e^{(j)}\|_\infty\lesssim L_p\Lambda_j,\\
 \|\mathbf D e-K_l\|_\infty
 &\le\sum_{j>l}\|K_j-K_{j-1}\|_\infty
 \lesssim\sum_{j>l}d_j\Lambda_j\\
 &\lesssim B_{>l}^2+
       \left(\sum_{k\le l}\mu_k d_k\right)\left(\sum_{j>l}d_j\right)
 \lesssim B B_{>l}.
 \end{aligned} \tag{1}
$$
The limit $e$ is smooth, positively oriented, with future column $e_0$, possibly different from $T$. Taking $l=-1$ gives $\sum_{\alpha,a}\|\mathbf D_\alpha e_a\|_\infty+\sup_j\|K_j\|_\infty\lesssim B^2$. The threshold and constants use only $A_1,q_1,\chi$.

## 2. Geometry and the commutator at low spatial output

For $r_v=\ell+v$ and $\mathfrak m=C_p^{-T}m C_p^{-1}=m-\ell\otimes\ell$ put
$$
 \mathbf g_v=\mathfrak m+r_v\otimes r_v,\quad H_v=\mathbf g_v^{-1},
 \quad U_v=H_v r_v,\quad a_v=Q(P(v))^{-1/2},\quad
 \varrho_v=Q_p^{-1/2}/a_v .
$$
Then $\det\mathbf g_v=-\varrho_v^2$, $U_v=a_v^2\mathfrak m^{-1}r_v$, $1-r_v(U_v)=a_v^2$ by the rank-one formula. On a common ball in $v$, $Q(P(v))\ge Q_p/2$, $-H_v^{00}\ge1/2$, the spatial metric is comparable with $I_3$, and all fixed derivatives of these maps are bounded. Explicitly,
$$
 \begin{aligned}
 d\mathbf g_v[h]&=h\otimes r_v+r_v\otimes h,\qquad
 dH_v[h]=-H_v(d\mathbf g_v[h])H_v,\\
 d\log\varrho_v[h]&=-d\log a_v[h]=h(U_v),\qquad
 dU_v[h]=a_v^2 H_vh-h(U_v)U_v .
 \end{aligned} \tag{2}
$$
At $v=q$ use $\mathbf g,\mathbf D,\Theta$. In the ambient metric $\bar m=m+dw_{\rm ht}^2$, the tangent inclusion, upward normal and vertical vector are
$$
 \mathcal E_v h=(C_p^{-1}h,r_v(h)),\qquad
 \nu_v=a_v(-m^{-1}P(v),1),\qquad
 Z_{\rm ht}=(0,1)=\mathcal E_v U_v+a_v\nu_v .
$$
The normal is unit spacelike. Splitting $\partial_\alpha\mathcal E_v=Z_{\rm ht}\otimes\partial_\alpha v$ gives the metric connection $\mathbf\Gamma^v_\alpha=U_v\otimes\partial_\alpha v$ and the graph form $\Theta^v_{\alpha\beta}=a_v\partial_\alpha v_\beta$ for closed $v$. Closedness gives zero torsion. It holds for $s_j$ since differentiation commutes with $\mathsf S_j$. The lapse is $n=(-H_q^{00})^{-1/2}$, $T=-nH_qdt$, $\partial_t=nT+\beta_{\rm sh}$, $\beta_{\rm sh}^i=n^2H_q^{0i}$. Thus $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$ with $d\mu_g=\sqrt{\det g}\,dx$, $g=(\mathbf g_{ij})$.

The physical divergence equation becomes
$$
 0=\partial_\alpha(a_q\mathfrak m^{\alpha\beta}r_{q,\beta})
   =a_q H_q^{\alpha\beta}\partial_\alpha q_\beta
$$
by (2) and the inverse rank-one formula. The exact chart is harmonic. Solving the trace and mixed equations gives
$$
 \partial_t q_{{\rm sp},i}=\partial_i q_{\rm t},\qquad
 \partial_t q_{\rm t}
 =-\frac{2H_q^{0i}\partial_i q_{\rm t}+H_q^{ih}\partial_i q_{{\rm sp},h}}
           {H_q^{00}},\qquad
 \partial_t q=A^i(q)\partial_iq . \tag{3}
$$
Use $\partial_t s_j=\mathsf S_j(A^i(q)\partial_iq)$. There is no change of evolution, paraproduct or time quantization.

Let $f_k=\mu_k^{1+\gamma}\|q_k\|_2$, $c_k=\sqrt{\mu_k}d_k$. Plancherel and finite overlap give $\|f\|_{\ell^2}\lesssim E_t$. Convolution with a smooth enlarged cutoff gives
$$
 d_k+\|\partial_x q_k\|_3\lesssim\mu_k^{-\delta}f_k,\qquad
 \sum_k d_k+\|\partial_x q\|_3\lesssim E_t. \tag{4}
$$
The $L^2$ to $L^\infty,L^3$ costs in three dimensions are $\mu_k^{3/2},\mu_k^{1/2}$, and a derivative adds $\mu_k$. Thus all slopes used lie in the common ball. Splitting $\Lambda_j$ at $k=j$ proves the first upper bound on it in (1) by a geometric sum. The other uses $\sum_k\min(\mu_k,\mu_j)^2/\mu_k\lesssim\mu_j$.

For a smooth bounded matrix $A$ with bounded first derivative on that ball and $M=\mu_j$,
$$
 \|\mathsf S_j(A(q)\partial_iq)\|_\infty\lesssim_A\Lambda_j. \tag{5}
$$
Indeed $k\le j$ costs $C\mu_kd_k$. For $k>j$ use
$$
 \mathsf S_j(A(q)\partial_iq_k)=
 \partial_i\mathsf S_j(A(q)q_k)-\mathsf S_j(dA_q[\partial_iq]q_k).
$$
The convolution kernel $L_j(z)=M^3 L(Mz)$ satisfies $\|\partial_x L_j\|_1+\|L_j\|_{3/2}\lesssim M$, so this costs $CM(1+E_t)d_k$. Both high input frequencies can be arbitrarily far above the output, including $j=0$. The estimate applies to (3) and to products of the coefficient matrices. This short argument suffices for (1).

For clarity the commutator in the invalid substitution of $s_j$ for $q$ in (3) is
$$
 \partial_t s_j-A^i(s_j)\partial_i s_j
   =[\,\mathsf S_j,A^i(q)\,]\partial_i q
      +(A^i(q)-A^i(s_j))\partial_i s_j .
$$
For input frequency $\xi$ and coefficient frequency $\zeta$ the first term has symbol $i\xi_i(\chi((\xi+\zeta)/M)-\chi(\xi/M))$. Its kernel contains $\Delta_z A(x)=A(q(x-z))-A(q(x))$, bounded by $C\sum_h\min(1,\mu_h|z|)d_h$. For $k\le j$ the absolute kernel integral costs $C\mu_kd_k\Lambda_j/M$. For $k>j$ integrate by parts to get
$$
 \int (\partial_i L_j)(z)\Delta_z A(x) q_k(x-z)\,dz
     -\mathsf S_j(dA_q[\partial_iq]q_k)(x).
$$
The first term costs $C\Lambda_jd_k$, as does the second for derivative inputs $h\le j$. For $h>j$ use $\|L_j\|_2\lesssim M^{3/2}$ and $\|\partial_iq_h\|_2\lesssim\mu_h^{-\gamma}f_h$. Including the coefficient replacement gives
$$
 \|\partial_t s_j-A^i(s_j)\partial_i s_j\|_\infty
 \lesssim \Lambda_j^2/M+
 M^{3/2}\sum_{k>j}d_k\sum_{h>j}\mu_h^{-\gamma} f_h
 \lesssim E_t M^{-\delta}\Lambda_j . \tag{6}
$$
Thus this error contributes at most $CE_t B^2$ when multiplied by $d_j$ and summed as in (10). In (5) it would be too expensive to put the entire differentiated coefficient in $L^2$ without splitting its frequencies.

## 3. Exact finite step and normalization

At step $j$ abbreviate $v=s_j$, $v_-=s_{j-1}$, $w=q_j$, with a minus sign on arrays denoting the preceding step. Use $V\otimes w$ for $h\mapsto Vw(h)$. From $Y_{-1}=I_4$ set
$$
 R_j=I_4-U_v\otimes w,\qquad Y_j=R_jY_-,\qquad
 G_j=Y_j^T\mathbf g_vY_j,\qquad C(G)=(m^{-1}G)^{-1/2},\qquad
 e^{(j)}=Y_j C(G_j).
$$
In the ambient space $\mathcal E_v R_j=\mathcal E_{v_-}+a_v\nu_v\otimes w$. This is the orthogonal projection of $\mathcal E_{v_-}$ to $\nu_v^\perp$ since $\bar m(\nu_v,\mathcal E_{v_-}h)=-a_vw(h)$. Hence
$$
 G_j-G_-=-a_v^2(wY_-)^T(wY_-)
$$
with $wY_-$ a row. Since $|U_v|\lesssim L_p$, consecutive products are bounded by $\exp(CL_p\sum_kd_k)$. Therefore $Y_j-I_4=O(L_pE_t)$, $Y_j-Y_-=O(L_p d_j)$, and $G_j-m=O(\sum_kd_k^2)=O(E_t^2)$.

For $\|m^{-1}G-I_4\|\le1/2$ the ordinary binomial series and all its fixed differentials converge absolutely and uniformly. In fact the $b$th differential of a degree $n$ power costs at most $n^b 2^{b-n}$ times the product of input norms. Self-adjointness of $m^{-1}G$ relative to $m$ passes to the series. Thus $C^Tm=mC$ and $C^TGC=m$. This proves orthonormality without a positivity assumption on the Lorentzian Gram matrix. Proximity to $I_4$ gives $dt(e^{(j)}_0)>0$ and $\det e^{(j)}=\varrho_v^{-1}>0$. Since $U_v=m^{-1}\ell+O(E_t)$, expanding the product and summing all terms of degree at least two in the deviations $R_k-I_4$ yields
$$
 e^{(j)}=I_4-(m^{-1}\ell)\otimes s_j+O(E_t^2),\qquad
 \varrho_v=1+v(m^{-1}\ell)+O(E_t^2).
$$
In particular $\mathbf g_v-m,H_v-m^{-1},n_v-1,\beta_{{\rm sh},v}$ are all $O(L_p E_t)$.

Fix any $\partial=\partial_\alpha$, including $\partial_t$. Define $D_j=\partial Y_j+(U_v\otimes\partial v)Y_j$, $D_{-1}=0$, for this derivative. Direct multiplication gives $\mathbf g_vR_j=\mathbf g_{v_-}+w\otimes r_{v_-}$ as a bilinear form. Evaluating at $U_{v_-}$ shows $U_v-R_j U_{v_-}=a_{v_-}^2H_vw$. Consequently
$$
 \begin{aligned}
 D_j-R_jD_- &=
 \big[\partial R_j+(U_v\otimes\partial v)R_j
                    -R_j(U_{v_-}\otimes\partial v_-)\big]Y_-\\
 &=\big[(U_v-R_jU_{v_-})\otimes\partial v_-
        -(\partial U_v+(\partial v)(U_v)U_v)\otimes w\big]Y_-\\
 &=\big[a_{v_-}^2(H_vw)\otimes\partial v_-
             -a_v^2(H_v\partial v)\otimes w\big]Y_- .
 \end{aligned} \tag{7}
$$
The term $-U_v\otimes\partial w$ in $\partial R_j$ cancels before any contraction. A second sign check comes from differentiating $\mathcal E_vY_j-\mathcal E_{v_-}Y_-=a_v\nu_v\otimes(wY_-)$. Projection to $\nu_v^\perp$ kills the derivative of the scalar row. Differentiated orthogonality gives $\partial\nu_v=-a_v\mathcal E_vH_v\partial v$ and the projection of $\nu_{v_-}$ is $a_{v_-}\mathcal E_vH_vw$. The two resulting terms are exactly (7).

Both terms on the right of (7) retain $w$. Iterating the recurrence and using monotonicity of $\Lambda_j$ gives
$$
 \|D_j\|_\infty\lesssim\sum_{k\le j}d_k\Lambda_k
    \lesssim\min(B^2,E_t\Lambda_j),\qquad
 \|D_j-D_-\|_\infty\lesssim d_j\Lambda_j . \tag{8}
$$
Here the first alternative uses (10) below and the second pays for $(R_j-I_4)D_-$ when subtracting $D_-$. Metric compatibility also follows directly from (2), giving
$$
 \partial G_j=D_j^T\mathbf g_vY_j+Y_j^T\mathbf g_vD_j,\qquad
 (K_j)_\alpha=D_j C(G_j)+Y_j\,dC_{G_j}[\partial G_j]
              =\mathcal L(v,Y_j)D_j. \tag{9}
$$
This is a smooth family of linear maps of the **full** matrix $D_j$. Its coefficient difference costs $O(d_j)$ by the bounded second differential of $C$. Subtract (9) at consecutive steps and use the $E_t\Lambda_j$ bound in (8) to obtain $\|K_j-K_-\|_\infty\lesssim d_j\Lambda_j$. The same identity gives $\|K_j\|_\infty\lesssim E_t\Lambda_j$. Subtracting the Christoffel term now gives $\|\partial e^{(j)}\|_\infty+\|\partial Y_j\|_\infty\lesssim L_p\Lambda_j$. This last estimate concerns partial derivatives at a fixed cutoff.

## 4. Summation, stability of tails and smooth convergence

With negative indices extended by zero,
$$
 d_j\Lambda_j=c_j\sum_{k\ge0}2^{-|j-k|/2}c_k,\qquad
 \sum_{j>l}d_j\Lambda_j\lesssim B_{>l} B . \tag{10}
$$
Indeed Cauchy–Schwarz on each diagonal and summation of the geometric kernel suffice. For $j,k>l$ the same argument costs $CB_{>l}^2$. The entire region $j>l\ge k$ factors as in (1). There is no orthogonality argument for the increments themselves. Convolution support and Plancherel were used on the slope inputs only. All bounds are independent of time direction and use a single slice without any partition in time.

On a fixed smooth graph, (3) gives $\partial_t^a q\in C(J,H^b)$ for all nonnegative integers $a,b$. Induct on $a$, placing one differentiated slope in $L^2$ and all other factors in $L^\infty$ using the higher spatial norms. Time integration identifies the one-sided derivatives at the faces. At any fixed derivative order the blocks then decay faster than every power of $\mu_j$ in supremum uniformly on $J$. In the norm $\sum_{|\eta|\le b}\|\partial_{t,x}^\eta \cdot\|_\infty/\eta!$ with pointwise operator norm, Leibniz gives submultiplicativity. The series of $R_j-I_4$ is absolutely summable in this norm by the chain rule, so the products converge by telescoping. Thus (9) converges through every fixed order to $\mathbf D_\alpha e$, and the orientation and normalization pass to the limit. Higher norms enter this convergence argument only.

For each interval $I\subseteq J$,
$$
 \sum_{j>l}\|K_j-K_{j-1}\|_{L^1_I L^\infty_x}
 \lesssim\|B\|_{L^2(I)}\|B_{>l}\|_{L^2(I)},\qquad
 \|e-e^{(l)}\|_\infty\lesssim L_p\sum_{j>l}d_j
 \lesssim L_p\,2^{-l\delta} E_t . \tag{11}
$$
Use (10) followed by time Cauchy–Schwarz for the first and the product and Gram increments followed by (4) for the second. Uniform smallness of $E$ gives uniform convergence of the frames. For uniform convergence of the connection by (11), a bounded family of masses with uniformly vanishing mass tails suffices. For a fixed plane, convergence of slopes in $C(J,H^{1+\gamma})$ gives convergence at each finite cutoff in (9). Indeed (3) gives convergence of the time rows in $C(J,L^2)$ by uniform convergence of the coefficients and $L^2$ convergence of the spatial derivatives. Every fixed cutoff maps this to $C(J,L^\infty)$. Thus the additional mass tail condition gives convergence of the connections in $L^1_JL^\infty_x$. The frame argument supplies no such uniform tail condition from the lower Sobolev bound alone. It requires no common higher norm on the smooth exact approximants.

The same full bound holds in the original coordinates for the columns $C_p^{-1}e_a(C_p X)$. Their physical time derivative in the connection is $C_p^{-1}(n_p\mathbf D_t+(D_p\beta_p)^i\mathbf D_i)e_a$ at $C_p X$, and the spatial directions use $D_p$ alone. The positive sum on $q$ is comparable to the analogous sum on $d_X\phi-p$ in $z$ at corresponding times. Indeed each transformed annulus meets only a uniformly bounded range $|j-k|\le C(A_1,q_1)$ of physical blocks, with finitely many near the ball, and the kernels have bounded $L^1$ norms. Apply the same argument to the inverse and use $dt=n_p\,d\tau$. No foliation or lapse factor is lost.

## 5. Derivatives needed in subsequent sections

Two distinctions are worth keeping explicit when shortening the integrated proof.

**Coefficients.** For $r=2,\infty$ set
$$
 |V|_{j,r}=\sum_{|\eta|\le2}\frac{\mu_j^{-|\eta|}}{\eta!}\|\partial_x^\eta V\|_r,
 \qquad
 [V]_{j,r}=\|V\|_r+\mu_j^{-1}\sum_{\alpha=0}^3\|\partial_\alpha V\|_r .
$$
By spatial Bernstein and (4), $|s_k|_{j,\infty}\lesssim E_t$ for $k\le j$. The chain rule gives $|U_{s_k}|_{j,\infty}\lesssim L_p$, hence $|R_k-I_4|_{j,\infty}\lesssim L_p d_k$ and $|Y_k-I_4|_{j,\infty}\lesssim L_p E_t$ by the product estimate. For a smooth coefficient $\mathcal A(v,Y)$ with uniformly bounded derivatives through order three on the common neighborhood write $\mathcal A_j=\mathcal A(s_j,Y_j)$. Integration of its differential along the line segment between the two steps, applied to $(h,-(U_v\otimes h)Y_-)$, gives
$$
 \mathcal A_j-\mathcal A_-=\mathcal M_j q_j,\qquad
 |\mathcal M_j|_{j,\infty}+[\mathcal M_j]_{j,\infty}\lesssim 1 .
$$
The second norm uses only $\|\partial s_k\|_\infty+\|\partial Y_k\|_\infty\lesssim\Lambda_j\lesssim M E_t$ for $k\le j$. Thus the difference costs $C\|q_j\|_r$ in the spatial norm and $C[q_j]_{j,r}$ in the full one. For the frame, its inverse, the density and the algebraic maps between $\partial_xq,\Theta$ and $\Theta(e_a,e_b)$ in reconstruction, the right side of the coefficient bound improves to $CL_p$. Indeed the pure $v$ differential at fixed $Y$ carries $r_v$ or $U_v$ by (2), (3), whereas the $Y$ differential comes with $U_v$. Positive scaled derivatives of the arguments cost $O(E_t)$. The smooth formula for $C(G)$ is needed here through all fixed orders used, including the derivatives of $dC$ in (9).

**A derivative of the connection.** This is a separate step from the full frame lemma. The weaker estimate sufficient for the differentiated source follows directly from (3) and (5). Differentiating before projection gives
$$
 \partial_t^2q=\partial_i(A^i A^h\partial_h q)+\mathcal R,\qquad
 \mathcal R=dA^i_q[\partial_tq]\partial_iq-dA^i_q[\partial_iq]\partial_tq .
$$
The divergence and all terms in $\partial_{t,x}^2 s_j$ with a spatial derivative cost $CM\Lambda_j$ by (5) and spatial Bernstein. For the residual substitute (3) and order the two differentiated inputs $n\le k$ in either placement. At $k\le j$ use $\Lambda_j^2\lesssim M^{3/2-\delta}E_t B$. At $k>j$ use the $L^2$ kernel, $\|\partial_x q_k\|_2\lesssim\mu_k^{-\gamma}f_k$ and $\|\partial_x q_n\|_\infty\lesssim\sqrt{\mu_n}c_n$. The bound is
$$
 CM^{3/2}\sum_{k>j}\mu_k^{-\delta}f_k
              \sum_{n\le k}2^{-(k-n)/2}c_n
 \lesssim M^{3/2-\delta}E_t B.
$$
It follows that
$$
 \|\partial_{t,x}^2 s_j\|_\infty\lesssim M\Lambda_j+M^{3/2-\delta}E_t B
 \lesssim M^{3/2} B. \tag{12}
$$
For another derivative $\partial'$ in any slot, (7) therefore gives
$$
 \|\partial'D_j-R_j\partial'D_-\|_\infty
 \lesssim \Lambda_j^2+d_j M^{3/2}B\lesssim M B^2 .
$$
Indeed $\partial'R_j,\partial'w,\partial'Y_-$ cost $O(\Lambda_j)$ and $\partial'R_j$ multiplies $D_-$ of size $O(E_t\Lambda_j)$. Summing $\sum_{k\le j}\mu_k\le2M$ and using (9) gives $[D_j]_{j,\infty}+[K_j]_{j,\infty}\lesssim B^2$. In the later telescoping of the source, the algebraic time row for $\Theta^{[j]}$ is $a_v A^i(v)\partial_i v$, whereas $K_j$ still uses the actual $\partial_t v$. A derivative falling on $w$ in (7) requires $[q_j]_{j,2}$ in the full source estimate. There is no need for $\|\partial_t^2q_j\|_2$.

## 6. Comparison and remaining obligations

For any constant column $b_*$ let $Y=eb_*$, $Z=a_qY$. Formula (2) gives the exact weighted matrix
$$
 a_q\mathbf D_\beta Y^\alpha
   =\partial_\beta Z^\alpha+U_q^\alpha(\partial_\beta q)(Z)
                             +Z^\alpha(\partial_\beta q)(U_q).
$$
Each entry costs $CB^2|b_*|$. Contracting with $2\xi_\alpha H_q^{\gamma\beta}\xi_\gamma$ only tests the symmetric part after raising the second index. Even a flat spatial rotation has zero deformation and nonzero derivative. The curl of $\Theta(\cdot,Y)$ uses $\Theta_{\beta\sigma}\mathbf D_\alpha Y^\sigma-\Theta_{\alpha\sigma}\mathbf D_\beta Y^\sigma$ by Codazzi. This explains the need for (7) before contraction.

For comparison, Ai, Ifrim and Tataru, [arXiv:2110.15296v2, §7.2.2, Lemma 7.4, (7.28)–(7.31), (7.36) and part III](https://arxiv.org/pdf/2110.15296v2#page=56), construct a multiplier, starting with the time translation. Their height is $\phi$ here. Their formal component cancellation (7.29) corresponds to the right side of the weighted identity with $Z$ in place of their vector field. The quadratic symbol of (7.12) and (7.28) alone cannot imply an unsymmetrized estimate. This observation concerns the implication from the symbol, without restricting what their construction might also yield. Their [§5.1 (5.1)–(5.2) and Theorem 7.1](https://arxiv.org/pdf/2110.15296v2#page=52) use small absolute dyadic slope sum and an $L^2_t$ control on the half-derivative size for a smooth background and paradifferential flow. Here the slope is relative to an admissible plane. The proof above uses no paradifferential estimate. The PDF text was checked for this comparison. Rendered index and sign typography in the proof was unavailable for separate verification, so no identity depending on its ambiguous factors is imported.

**Checks against L13.** Equations (7), (8), (9) reproduce the recurrence, preliminary bound and normalization of the earlier module, and (1), (11) reproduce the verdict. At $p=0$ take face data $F_0=A f$, $F_1=\epsilon\psi\cos(\lambda x_1)$ as in its §3.3, with even low $f$, $\partial_{11}f(0)=1$, $\psi(0)=1$ and the high band above the ball. All $j>0$ blocks are temporal, so $R_j$ fixes the preceding spatial columns and the Gram changes only in the time block. Thus the spatial frame columns and their spatial partial derivatives equal the ball ones on the face. At zero $U_{s_0}=0$ and $U_q=-\epsilon(1-\epsilon^2)^{-1}\partial_t$, yielding
$$
 (\mathbf D_1e_1-\mathbf D^{s_0}_1e^{(0)}_1)(0,0)
       =-A\epsilon(1-\epsilon^2)^{-1}\partial_t .
$$
For fixed large $\lambda$, $B_{>0}^2\simeq\lambda\epsilon^2$ cannot pay for this as $\epsilon\to0$. The realization of such tests on smooth exact graphs needs only the short smooth construction of §3.1 there, or the later local existence argument. No existence assertion is used to construct the frame.

**Dependencies and next proof.** The elementary facts worth including explicitly are the three-dimensional kernel scaling in (5), the Lorentzian binomial argument, and the smooth product convergence through both time faces. For the frame proof the small norm provides the absolute sum and bounded $\|\partial_x q\|_3$ in (4). The particular interval length, a time supremum inside a frequency sum, and any higher uniform Sobolev control are unnecessary. No internal theorem on the Cauchy problem enters (1). The first separate estimate still to integrate after this lemma is
$$
 [\Delta_j F_{\rm src}]_{j,2}\lesssim B^2
          \left(\mu_j\|q_j\|_2+\sum_{\alpha=0}^3\|\partial_\alpha q_j\|_2\right)
$$
for the contracted trace and curl, with both densities. Formula (12) supplies a needed input. The sharper tilt-dependent treatment for the rays is separate. Neither the strict Cauchy theorem nor the unweighted endpoint follows from (1) alone.

## Local source versions

| Source | Locator and role | SHA-256 prefix |
|---|---|---|
| [L42](L42.md) | Frame question | EA8E0CB41BBF |
| [Local notation](../notes/notation.md) | Plane chart, indices and blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Graph normal and slice signs | CC6E497A2751 |
| [Energy](../../notes/energy.md) | F0, weighted identity | A666B27E3CDD |
| [Frame module](../tex/frame.tex) | Lemma 1, eq:frame-recurrence through eq:frame-normalization, §§3.1–3.3 | B24472725A08 |
| [L13 verdict](L13-04-result.md) | (1) and mixed tail | AB4A1953D3EB |
| [Time row](L13-02-time.md) | (T3)–(T6) commutator check | EF604CB61F39 |
| [Source](../tex/source.tex) | eq:src-form, eq:src-residual, eq:src-D and eq:src-main | 002E316EA05A |
| [Current](../tex/current.tex) | eq:cur-first | 726E074326D3 |
| [Reconstruction](../tex/reconstruction.tex) | eq:rec-maps and eq:rec-increment | A3C6ECB7473C |
| [Chords](../tex/chords.tex) | eq:ch-input, eq:ch-variation, eq:ch-step | B8FFB05CA7B9 |
| [Transfer](../tex/transfer.tex) | eq:trf-telescope and the frame truncation | CD946C94DD26 |
| [Rays](../tex/rays.tex) | eq:ray-time, exceptional derivative | 652A7846F055 |
| [Source guide](../../sources/reading.md) | First pass, AIT | EA4B7E9891CA |
| [Bibliography](../../sources/refs.bib) | ait, original v2 locator | 4327EE7CE0D3 |
