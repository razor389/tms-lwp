# L43-01 · Two time derivatives and the increments of the columns

26 December 2026 · [Card](L43.md) · [Conventions](../notes/notation.md)

**Finding.** The estimates in L14 and L15 through one derivative follow from the smooth graph estimates in §§2–3. The same frequency split gives $\|\partial^2 s_j\|_\infty\lesssim M(\Lambda_j+E_t^6)$ without expanding the time tilt. Both estimates hold at $\gamma=2/3$. The time derivative of the input block is essential for the full increments, even if the undifferentiated block vanishes.

## Inputs and scope

SHA-256 prefixes identify the inputs to this independent derivation. The old proofs were consulted after deriving the bounds.

| Input | SHA-256 prefix | Use |
|---|---|---|
| [L43](L43.md) | E8B45FAB0579 | Target and scope |
| [Notation](../notes/notation.md) | F19C3033D2F3 | Coordinates and measures |
| [Article §1](../publication/sections/theorem.tex) | 7BA10FD03844 | eq:blocks only |
| [Article §2](../publication/sections/geometry.tex) | 13622645D624 | eq:chart, eq:coefficients, eq:solved, eq:gauss, eq:smooth-class, frame proposition and its proof through eq:transport and normalization |
| [Article §3](../publication/sections/energy.tex) | 64824FCC7B06 | eq:column-source and eq:scalar-source |
| [L14](../tex/source.tex) | 002E316EA05A | Definitions eq:src-slots, eq:src-form, eq:src-bracket and targets eq:src-residual, eq:src-main |
| [L15](../tex/translations.tex) | 1738BD775796 | Definitions eq:tr-sizes, eq:tr-fields and target eq:tr-increment |

Take $|p|\le A_1$, $Q_p\ge q_1>0$ in the slice preserving chart $y=C_pX=(t,x)$ and $q=dF$ on a given smooth exact graph with $q\in C(J,H^\infty(\mathbb R^3))$, $0<|J|\le1$ closed. Write $r=1+\gamma$, $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$, $E_t=\|q(t)\|_{H^r}$, $\sup_J E_t\le\varepsilon$ as in §2. The slopes stay in the coefficient ball with $Q(p+C_p^Tv)\ge3Q_p/4$, $-H_v^{00}\ge1/2$. Use positive component norms in $dx$, increasing coordinate time with interior limits at both faces and ordinary products. The only Fourier operators here are spatial, $\mathsf S_j=\chi(-i\partial_x/\mu_j)$, $\mu_j=2^j$, $\mathsf S_{-1}=0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$ including $j=0$. Constants depend only on the plane bounds and the fixed cutoff. No smallness of $B$ or of its time integral enters.

## 1. The projected acceleration

Put $s_j=\mathsf S_jq$, $q_j=P_jq$, $M=\mu_j$, $f_k=\mu_k^r\|q_k\|_2$, $d_k=\|q_k\|_\infty$, $B^2=\sum_k\mu_k d_k^2$ and $\Lambda_j=\sum_k\min(M,\mu_k)d_k$. Finite overlap, Bernstein and Cauchy–Schwarz as in §2 give
$$
 \|f\|_{\ell^2}+\sum_k d_k+\|\partial_x q\|_3\lesssim E_t,\qquad
 \|\partial s_j\|_\infty\lesssim\Lambda_j
 \lesssim \min(M E_t,\sqrt M B),\qquad
 \sum_k d_k\Lambda_k\lesssim B^2 .
 \tag{1}
$$
Here $\partial$ includes time. In $\partial_t q=A^i(q)\partial_iq$ use $(A^i\partial_iq)_{\rm t}=-(2H^{0i}\partial_iq_{\rm t}+H^{ih}\partial_iq_h^{\rm sp})/H^{00}$ and $(A^i\partial_iq)^{\rm sp}_h=\partial_hq_{\rm t}$. Differentiate before projection and move $A^i\partial_i\partial_t q$ into divergence form. This gives
$$
 \partial_t^2 q=\partial_i(A^i A^h\partial_h q)+\mathcal R,\qquad
 \mathcal R=dA^i[A^h\partial_hq]\,\partial_iq-
              dA^i[\partial_iq]\,A^h\partial_hq .
 \tag{2}
$$
The spatial rows of $\mathcal R$ vanish. For $G=A^i A^h$ apply the single derivative argument of §2. Blocks $k\le j$ in $\mathsf S_j(G\partial_h q)$ cost $C\mu_kd_k$. For $k>j$ write
$$
 \mathsf S_j(G\partial_hq_k)
 =\partial_h\mathsf S_j(Gq_k)-\mathsf S_j((\partial_hG)q_k).
$$
The kernel derivative in $L^1$ and original kernel in $L^{3/2}$ both cost $CM$. The bound is $CM(1+\|\partial_xq\|_3)d_k$. The exterior derivative costs $CM$ by Bernstein on the output. This controls the divergence by $CM\Lambda_j$ and the same bound holds on $\partial_x\partial s_j$ by (1).

Each term in the residual has two spatial derivatives on separate factors, with an unrestricted bounded coefficient. Order the differentiated inputs $l\le k$ in both placements. The larger factor has $L^2$ cost $C\mu_k^{-\gamma} f_k$. For $k\le j$ use its Bernstein bound, and for $k>j$ use the $L^2$ norm of the output kernel. Thus the sum of absolute costs is bounded by
$$
 C\sum_k\min(M,\mu_k)^{3/2}\mu_k^{-\gamma} f_k
            \sum_{l\le k}\mu_l d_l
 \lesssim B\sum_k\min(M,\mu_k)^{3/2}\mu_k^{-\delta} f_k
 \lesssim M^{3/2-\delta} E_t B .
 \tag{3}
$$
The inner sum is at most $C\sqrt{\mu_k}B$. The two exponents for summing in $k$ are $3/2-\delta$ and $-\delta$. This covers mixed returns, two high inputs returning to the ball, and all frequencies of the coefficient. In particular
$$
 \|\partial^2 s_j\|_\infty\lesssim M\Lambda_j+M^{3/2-\delta} E_t B
 \lesssim M^{3/2} B .
 \tag{4}
$$

**Alternative for the optical argument.** For any real $X\ge M$ split the smaller differentiated input at $X$. The pairs $k\le j$ cost $C\Lambda_j^2\lesssim M\Lambda_j$. For $k>j$ and $\mu_l\le X$, reverse the two sums in (3) before using $B$. The sum over $k\ge l$, $k>j$ of $\mu_k^{-\gamma} f_k$ costs $CE_t\max(M,\mu_l)^{-\gamma}$. Since
$$
 \mu_l\max(M,\mu_l)^{-\gamma}
 \le \min(M,\mu_l)X^{1-\gamma}/M ,
$$
this part costs $CM^{1/2}E_t\Lambda_j X^{1-\gamma}$. When both inputs exceed $X$, the kernel in $L^\infty$ and both derivatives in $L^2$ cost $CM^3(\sum_{\mu_l>X}\mu_l^{-\gamma} f_l)^2\lesssim M^3 E_t^2 X^{-2\gamma}$. Consequently
$$
 M^{-1}\|\partial^2 s_j\|_\infty
 \lesssim \Lambda_j+M^{-1/2} E_t\Lambda_j X^{1/3}+M^2E_t^2 X^{-4/3}.
 \tag{5}
$$
If $E_t>0$, take $X=M^{3/2} E_t^{-3}$. The last two terms are $\Lambda_j$ and $E_t^6$. This proves the requested coarse estimate directly. If $0<\Lambda_j\le1$, taking $X=(M/\Lambda_j)^{3/2}$ also bounds those terms by $E_t\sqrt{\Lambda_j}+E_t^2\Lambda_j^2$. Either zero size forces $q(t)=0$ and the result follows from (2). Additional scaled spatial derivatives on the output of (4)–(5) follow by Bernstein.

## 2. A common increment proof

For the frame of §2 put $D_{\alpha,k}=\partial_\alpha Y_k+(U_{s_k}\otimes\partial_\alpha s_k)Y_k$ and $K_{\alpha,k}=\mathbf D^{s_k}_\alpha e^{(k)}$. Use all four rows. Metric compatibility gives $K_{\alpha,k}=\mathcal C(s_k,Y_k)[D_{\alpha,k}]$, linear in the entire matrix, by differentiating the Gram normalization. A deformation tensor estimate sees only the symmetric derivative. It cannot replace this step in the curl.

For fixed $b$ put $w_{ab}=\Theta(e_a,e_b)$. The scalar derivative in §3 and the symmetry and trace of $\mathbf D\Theta$ give
$$
 \begin{aligned}
 M_{ca,b}&=\Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b),\\
 F_{\rm src}&=\omega(q)(m^{ca}e_c w_{ab},\,e_c w_{ab}-e_a w_{cb})\\
 &=\omega(q)\left(-M_{00,b}+\sum_i M_{ii,b},\,M_{ca,b}-M_{ac,b}\right).
 \end{aligned}
 \tag{6}
$$
In the curl the first differentiated slot gives $\Theta([e_c,e_a],e_b)$. It disappears in the exterior derivative of the one-form $\Theta(\cdot,e_b)$ only after subtracting the bracket. Here $\omega(v)=1$ or $\varrho_v=a_0/a_v$, where $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$. This density multiplies the contracted source before taking increments.

For $v=s_j$ set $\Theta^{[j]}_{i\beta}=a_v\partial_i v_\beta$, $\Theta^{[j]}_{0\beta}=a_v(A^i(v)\partial_i v)_\beta$. Form $w^{[j]}$ by evaluation on $e^{(j)}$ and $F_j$ by the last line of (6) with this form, $\omega(v)$, and $(e_c^{(j)})^\alpha K_{\alpha,j}$ for the differentiated columns. The connection uses $\partial_t v=\mathsf S_j(A^i(q)\partial_iq)$, preserving the actual truncated graph. The algebraic time row can differ from $a_v\partial_t v$. No minimal equation or scalar Codazzi identity is imposed on a truncation. In particular the arrays have the form
$$
 w^{[j]}=C_1(s_j,Y_j)[\partial_x s_j],\qquad
 F_j=C_2(s_j,Y_j)[\partial_xs_j,D_j]
 \tag{7}
$$
with smooth linear and bilinear coefficients. The same structure as the first expression applies to $A^i(s_j)\partial_i s_j$ with another coefficient. Use zero initial arrays at $-1$. Write $\Delta_j$ for consecutive differences, without any assertion on their Fourier support.

At fixed $j$ write $[V]_p=\|V\|_p+M^{-1}\sum_\alpha\|\partial_\alpha V\|_p$. Use spatial exterior derivatives with $r_j=\alpha_j=M\|q_j\|_2$, or all derivatives with $r_j=\beta_j=\alpha_j+\sum_{\alpha=0}^3\|\partial_\alpha q_j\|_2$. Product bounds follow from Leibniz and Hölder. For $k\le j$ define
$$
 c_k^*=d_k+\Lambda_k/M,\qquad
 h_k^*=\Lambda_k+\mu_k^{3/2}B/M.
$$
Then $[q_k]_\infty\lesssim c_k^*$ and $[\partial s_k]_\infty\lesssim h_k^*$ by (1), (4), including $[\partial_t s_k]_\infty$ with a second time derivative. Also $[\partial_x s_k]_\infty\lesssim\Lambda_k$ by spatial Bernstein on the first derivatives. The key sums are
$$
 \begin{aligned}
 \sum_{k\le j}c_k^*&\lesssim E_t,\qquad h_k^*\lesssim\sqrt{\mu_k}B,\\
 \sum_{k\le j}c_k^*h_k^*
 &\lesssim\sum_{k\le j}\left(d_k\Lambda_k+
           M^{-1}d_k\mu_k^{3/2}B+M^{-1}\Lambda_k\sqrt{\mu_k}B\right)
 \lesssim B^2 .
 \end{aligned}
 \tag{8}
$$
Indeed $\Lambda_k\lesssim\mu_k E_t$, $\sqrt{\mu_k}d_k\le B$ and $\sum_{k\le j}\mu_k\le2M$. Thus $[R_k-I_4]_\infty\lesssim c_k^*$, $R_k=I_4-U_{s_k}\otimes q_k$. Ordered products, including $Y_k$, have bounded brackets by submultiplicativity using the operator norm and $\prod_{k\le j}(1+C c_k^*)\le e^{CE_t}$.

For $v=s_k$, $v_-=s_{k-1}$ use eq:transport of §2,
$$
 D_{\alpha,k}=R_kD_{\alpha,k-1}+
 \left[a_{v_-}^2(H_v q_k)\otimes\partial_\alpha v_-
       -a_v^2(H_v\partial_\alpha v)\otimes q_k\right]Y_{k-1}.
 \tag{9}
$$
The derivative of the increment has canceled. The inhomogeneous term in the supremum bracket costs $Cc_k^*h_k^*$. Iteration and both bounds in (8) give
$$
 \sup_{k\le j}[D_k]_\infty\lesssim \min(B^2,E_t\sqrt M B).
 \tag{10}
$$
For the last step $[q_j]_2\lesssim r_j/M$ and $[\partial_xq_j]_2\lesssim r_j$ by spatial Bernstein, also on $\partial_t q_j$. From $\Delta_jY=-(U_{s_j}\otimes q_j)Y_{j-1}$, both $\Delta_jY$ and differences of smooth coefficients of $(s_j,Y_j)$ have $L^2$ bracket at most $C r_j/M$. Integrate the coefficient differential along the short segment between consecutive arguments in the common smooth neighborhood. This includes the density.

Subtract $D_{\alpha,j-1}$ in (9). In $(R_j-I_4)D_{\alpha,j-1}$ and both other terms put $q_j$ in the $L^2$ bracket. By (10),
$$
 [\Delta_j D]_2+[\Delta_j K]_2\lesssim (r_j/M)\sqrt M B .
 \tag{11}
$$
In particular the worst term with $\alpha=0$ and exterior $\partial_t$ costs $CM^{-1}\|q_j\|_2\|\partial_t^2 s_j\|_\infty\lesssim C\sqrt M B\|q_j\|_2$, also at $j-1$. No $L^2$ bound for $\partial_t^2 q_j$ enters. Differencing (7) now gives
$$
 \begin{aligned}
 [\Delta_j w]_2&\lesssim r_j(1+\Lambda_j/M)\lesssim r_j,\\
 [\Delta_j F_{\rm src}]_2
 &\lesssim r_j\big((1+\Lambda_j/M)B^2+\Lambda_j B/\sqrt M\big)
 \lesssim r_j B^2 .
 \end{aligned}
 \tag{12}
$$
This proves both versions, including the ball. The field estimate also applies to increments of the solved time row $A^i(s_j)\partial_i s_j$. On the fixed smooth graph $\sup_J\beta_j$ decreases faster than any power of $\mu_j$ by eq:solved. Thus the increments sum absolutely through one derivative in $C(J,L^2)$, and smooth convergence in §2 and eq:solved identify the limits as $w$, $F_{\rm src}$ and $\partial_tq$. The inequalities are uniform over smooth exact approximants with the stated bounds. Rapid convergence uses the higher norms of each graph individually.

## 3. Tests at a pure time tilt

Assume the permitted plane family contains $\ell=(\kappa,0)$ with $\kappa\ne0$. Take a real even Schwartz function $\rho$ of value one at zero with very small Fourier radius. Write $V=q_{\rm t}$, $W=q_{\rm sp}$. At $W=0$ the solved law gives $\partial_t V=0$ when $\partial_x W=0$. Differentiating its coefficients in (2) on this face gives
$$
 \mathcal R_{\rm t}=4(\kappa+V)|\partial_x V|^2,\qquad
 (\partial_t^2 q)_{\rm t}
 =\operatorname{div}_x((1-2\kappa V-V^2)\partial_x V)+\mathcal R_{\rm t}.
$$
Indeed the derivative of the shift in direction $\partial_t W=\partial_x V$ is $(\kappa+V)\partial_x V$ and $\partial_x(1-2\kappa V-V^2)=-2(\kappa+V)\partial_x V$. Prescribe $F(0)=0$, $V(0)=a\rho(x)\cos(\lambda x_1)$, $a=\eta\lambda^{-1-\gamma}$ with $\eta$ small, $\lambda$ large dyadic. Then $E_0\simeq_\rho\eta$. The ball projection kills the linear and cubic terms and retains the quadratic envelope. At the origin it gives $2\kappa a^2\lambda^2+O_\rho(|\kappa|a^2)$ for the acceleration, while $\Lambda_0\lesssim_\rho a$. Thus $M\Lambda_j$ alone fails. This is compatible with (4) and (5).

**The time input and both frame slots.** For a separate test set $\psi=\rho(1+\cos(2x_1))$ and $V_h=a\psi\cos(\lambda x_1)$. Use data
$$
 V(0)=\zeta x_1\rho+V_h,\qquad F(0)=V_h/\lambda,\qquad \zeta=0\ \text{or}\ a .
$$
Then $q_1=P_1q=0$ on this face. Expanding the inverse metric to first order at zero in eq:solved gives
$$
 \partial_t V=\operatorname{div}W+
 2\kappa(W\cdot\partial_xV-V\operatorname{div}W)+O(|q|^2|\partial_x q|).
$$
The linear and low times high terms miss $P_1$. Put $\sigma(x)=(P_1\partial_t V)(0,x)$. The two high factors yield
$$
 \sigma(0)=2\kappa a^2\lambda (P_1\psi^2)(0)+O_\rho(a^2/\lambda+a^3\lambda),
$$
since $|\partial_x V_h|^2-V_h\Delta V_h=a^2\lambda^2\psi^2+a^2(|\partial_x\psi|^2-\psi\Delta\psi)\cos^2(\lambda x_1)$. With $\rho(x)=\rho_*(\epsilon x)$, $\rho_*$ fixed and band limited, $(P_1\psi^2)(0)\to2$ as $\epsilon\downarrow0$ by Fourier inversion. The symbol of $P_1$ equals one at $\pm2\,dx^1$ and zero at $0,\pm4\,dx^1$. Fix the profile, then take $\lambda$ large. Hence $\partial_t q_1=\sigma(x)\,dt$ with $\sigma(0)\ne0$. For $\zeta=0$, $\partial_t\Delta_1 w_{i0}=a_0\partial_i\sigma$ on the face, nonzero for at least one $i$ by decay.

For $\zeta=a$, evaluate at the origin. Both truncations $s_0,s_1$ vanish there, $Y_0=Y_1=e^{(0)}=e^{(1)}=I_4$ and $D_0=D_1=K_0=K_1=0$ by (9). Their common algebraic form has entries $\Theta^{[1]}_{01}=\Theta^{[1]}_{10}=a_0\zeta$ and all others zero. In (9) only the derivative hitting $q_1$ survives in $\partial_t\Delta_1 D$. For $\alpha=i$ both covectors are proportional to $dt$, so this contribution vanishes. For $\alpha=0$ the $dt$ part of $\partial_t s_0$ cancels, leaving
$$
 \partial_t\Delta_1 K_{0,\cdot}
 =\partial_t\Delta_1 D_{0,\cdot}
 =-a_0^2\sigma(0)\zeta
 (\partial_t\otimes dx^1+\partial_1\otimes dt).
$$
Here $0$ is the derivative row, and the dot denotes the cutoff index. The matrix is $m$-skew, so its Gram differential vanishes. In (6) the trace for $b=0$ has time increment derivative $2a_0^3\sigma(0)\zeta^2$ and the curl for $(c,a,b)=(0,1,1)$ gives its negative. Both differentiated slots contribute equally, and both densities give the same answer since $\varrho_0=1$ and the sources vanish at this point. Continuity gives nonzero $L^2$ norms. Thus replacing $\beta_1$ by $\alpha_1=0$ in the full estimates fails.

**Short smooth realization for these tests.** Here is an elementary justification independent of the construction later in the article. For band limited data of Fourier radius $L$ expand the solution by degree $n\ge1$ in the data. The degree one field is the evolution under $A^i(0)\partial_i$, with symmetric constant matrices and unitary Fourier evolution. Higher degrees have zero data and use Duhamel for this evolution, expanding $A^i(q)-A^i(0)$ by its analytic series at zero. The degree $n$ term $Q_n$ has Fourier radius at most $nL$. With $Z_n=\sup_{|t|\le1/L}e^{-nL|t|}\|\widehat Q_n(t)\|_{L^1\cap L^2}$, Young's inequality gives
$$
 Z_n\le \sum_{d=2}^n C^d\sum_{n_1+\cdots+n_d=n}\prod_{i=1}^d Z_{n_i},
 \qquad n\ge2,\quad n_i\ge1.
$$
The derivative costs at most $nL$ and the exponential time integral pays $1/(nL)$ in either direction. Analyticity bounds the degree coefficients geometrically. Since $\sum_{k=1}^{n-1} k^{-2}(n-k)^{-2}\lesssim n^{-2}$, induction gives $Z_n\le c\,4^{-n}n^{-2}$ for small fixed $c$ and $Z_1\le c/4$. The data meet this condition for large $\lambda$. Fourier support then gives absolute convergence at every Sobolev order, and the equation gives time smoothness. Recover $F$ by integrating $V$, using $\partial_t W=\partial_x V$. Shrinking the interval by continuity keeps the common coefficient and timelike margins. No uniform lifespan is inferred from this test.

## 4. Downstream use and limits

The L14 and L15 proofs agree with (4) and (12). The split (5) dispenses with eq:src-mixed for the strict argument. For the coarse height $\mathsf S_j F$, its pure third time derivative is $(\partial_t^2 s_j)_{\rm t}$. The $E_t^6 M$ remainder suffices for [rays](../tex/rays.tex) (652A7846F055, eq:ray-c and following paragraph), [fixed time](../tex/fixedtime.tex) (D1B68587F49D, eq:ft-jets) and the integrated wave bound after eq:err-cost in [error](../tex/error.tex) (8433DCA10741). The latter is the norm in [transfer](../tex/transfer.tex) (CD946C94DD26, eq:trf-comparison). Even the optional pointwise argument after eq:err-third uses only $M^{-1}\|\partial_t^3\mathsf S_j F\|_\infty\lesssim\Lambda_j+\min(1,\sqrt{\Lambda_j})$, also given by (5). This does not recover sharper tilt dependence for the separate sharpness statements.

No gap remains in (2)–(12) under the named inputs. The next step beyond this calculation is the displacements on $I\cap(I-\tau)$, with the source time integral taken before the supremum in the displacement. Neither a uniform integrated mass bound nor the rough Cauchy theorem follows here. This is a derivation check. Fresh review of the integrated §4 and the project checks are separate.
