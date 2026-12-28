# L44-02 · Independent review of §5, Reconstruction of the slope

26 December 2026

## Verdict

The three statements are supported under the stated inputs. I found no unsupported inference in §5. I used the integrated article and elementary analysis. I read the statements before their proofs and derived the coefficient and commutator estimates independently.

| Statement in reconstruction.tex | Verdict | Decisive check |
| --- | --- | --- |
| Proposition 5.1, lines 30–44 and 221–246 | Supported | Completion of the actual time row and one trace of the ball suffice on any nonempty closed subinterval. |
| Lemma 5.2, lines 80–158 | Supported | Two scaled spatial derivatives of the last increment give a uniform upper tail. The special cost vanishes to first order about the horizontal plane. |
| Lemma 5.3, lines 162–215 | Supported | After both weight losses the commutator retains geometric exponents at least $1/2$ and $1+\gamma$. Its entire spatial output is measured. |

## Hypotheses and dependencies

I use the slice preserving chart in geometry.tex 34–78, $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF$ and positive component norms in $dx$. In particular $t=n_p\tau$, $\partial_t=n_p^{-1}(\partial_\tau-\beta_p\cdot\partial_z)$ and $dx=(\det D_p)\,dz$ on a slice. All coefficients of these constant transformations and their inverses are bounded on the allowed plane family. No foliation change or graph volume factor enters the spatial Fourier estimates.

Take the smooth exact graph of geometry.tex 156–179 and sources.tex 11–19 on $0<|J|\le1$ with $q\in C(J,H^\infty)$, $E=\sup_J E_t\le\varepsilon$, $E_t=\|q(t)\|_{H^r}$, $r=1+\gamma\in[5/3,7/4]$, $\delta=r-3/2$. The smallness threshold keeps the coefficient arguments in the fixed neighborhood in lines 63–66 and 125–126. There is no bound on $\mathcal I(q,J)$ needed here. Let $I\subseteq J$ be closed and nonempty, $t_*\in I$ arbitrary. Use the spatial blocks in theorem.tex 28–47 in $x$ and the weights of reconstruction.tex 15–26 for all $j,k\ge0$. In particular $\nu_+=1-\gamma$ and $\nu_-=\gamma$ may hold together. Constants are uniform in $I,t_*,r,p$, the weights, projection indices and higher norms, with the stated dependence on $A_1,q_1,\chi$ and coefficient bounds.

The other inputs are geometry.tex 82–115, 186–217, 342–353 for $\Theta$, the solved equation, frame and smooth convergence, energy.tex 124–127 for $w$, and sources.tex 143–161, 294–302, 379–384 for the time row distinction and sequence norms. Neither the energy growth bound nor the positive weight gaps of sources.tex 369–376 enter the argument.

## Calculation of the coefficient cost

Work at one time. Put $f_l=\mu_l^r\|q_l\|_2$. By Plancherel and the support of $P_l$, $\|f\|_{\ell^2}\lesssim E_t$ and $d_l\lesssim\mu_l^{-\delta}f_l$, so $\sum_l d_l\lesssim E_t$. With $|\cdot|_l$ the scaled supremum norm through two derivatives in lines 99–103, $|s_i|_l\lesssim E_t$, $|q_i|_l\lesssim d_i$ for $0\le i\le l$. The factors $R_i-I_4$ cost $C(|p|+E_t)d_i$ there. The ordered product differs from $I_4$ by at most $\exp(C(|p|+E_t)\sum_{i\le l}d_i)-1$, uniformly also for all shorter products. This uses the slice value $E_t$ throughout.

For an independent interpolation of the last step write $s_-=s_{l-1}$, $Y_-=Y_{l-1}$ and
$$
 v=s_-+\theta q_l,\qquad
 Y=(I_4-U_v\otimes\theta q_l)Y_-,\qquad 0\le\theta\le1.
$$
For $l=0$ start at $(0,I_4)$. Set $\widetilde A(v,Y)=A(v,Y(m^{-1}Y^T\mathbf g_vY)^{-1/2})$. The endpoints are precisely those in the coefficient difference. One choice of $M_l$ is
$$
 M_l h=\int_0^1 d\widetilde A_{(v,Y)}
 \left[h,-(U_v\otimes h+\theta\, dU_v[h]\otimes q_l)Y_-\right]\,d\theta .
$$
In particular $M_l q_l=A_l-A_{l-1}$. The article's straight segment gives the same difference, replacing the second argument of the differential by $-(U_{s_l}\otimes h)Y_-$. Both paths stay in the smooth neighborhood.

The identities
$$
 d\mathbf g_v[h]=(\ell+v)\otimes h+h\otimes(\ell+v),\quad
 dH_v[h]=-H_v d\mathbf g_v[h]H_v,\quad
 d\log a_v[h]=-\tfrac12\operatorname{tr}(H_v d\mathbf g_v[h])=-h(U_v)
$$
follow directly from $\det\mathbf g_v=-(a_0/a_v)^2$. Thus $|U_v|\lesssim |p|+E_t$ and all special fixed-$Y$ differentials in $v$ have the same cost, including the time coefficients with $-H_v^{00}\ge1/2$. The $Y$ differential has the required factor from the second argument above. Every positive scaled derivative through order two of $v,Y$ costs $O(E_t)$. Differentiating the differential twice therefore requires at most three coefficient derivatives. This proves $|M_l|_l\lesssim D_A(t)$ for both classes and the stated fixed products. Leibniz and Bernstein give both $p'=2,\infty$ bounds. In particular $K_A\le (|p|+E)E$ for the special class. At $p=0$ the coefficient change costs $O(E_t^2)$, whereas a spatial tilt $p=(0,a,0,0)$ gives $d\varrho_0[dx^1]=a/\sqrt{1+a^2}$, testing the linear plane dependence. On an affine graph $q=0$ all increments vanish.

For every observation $j$, the cost in $\mu_j^r L^2$ of one increment is at most
$$
 C D_A(t) f_l
 \begin{cases}
 2^{-r(l-j)}, & j\le l,\\
 2^{-(2-r)(j-l)}, & j>l .
 \end{cases}
$$
The second branch uses two derivatives on an annular projection. The first includes $j=0$. Both kernels are summable since $2-r\ge1/4$. Applying the same estimate to tails gives convergence in $H^r$ after subtraction of $A_*$. Uniform convergence identifies the limit, and truncating the sum gives the same bound for $A_l-A_*$. All estimates up to here precede any time supremum.

## Unrestricted commutator

Let $C=A-A_*$ or $A_l-A_*$ and $M\ge1$. In three dimensions Cauchy–Schwarz gives
$$
 \int \min(1,|\eta|/M)|\widehat C(\eta)|\,d\eta
 \lesssim \|C\|_{H^r}M^{-\delta}.
$$
Indeed splitting the squared weight integral at $1,M$ bounds it by a constant times $M^{-2}+M^{3-2r}((5-2r)^{-1}+(2r-3)^{-1})$. Also $\|\widehat C\|_1\lesssim\|C\|_{H^r}$. These give the claimed Hölder bound at every distance by Fourier inversion. Let $\pi_j$ be the symbol of $P_j$. In the Fourier integral of the commutator the difference $\pi_j(\xi)-\pi_j(\xi-\eta)$ costs $C_\chi\min(1,|\eta|/\mu_j)$. Young's inequality bounds the **full** $L^2_\xi$ norm on $v_k=P_kv$ by $C_\chi K_A\mu_j^{-\delta}\|v_k\|_2$, including $j=0$. Use this for $|j-k|\le3$.

For $|j-k|\ge4$ the term $C P_jv_k$ vanishes. On the support of the other term, $3\mu_h/8\le|\eta|\le17\mu_h/8$ with $h=\max(j,k)$, since the smaller radius is at most $\mu_h/8$. The restricted $\widehat C$ costs $O(K_A\mu_h^{-r})$ in $L^2$. Use the smaller of the input and output volumes to obtain
$$
 \|[P_j,A]v_k\|_2\lesssim
 K_A\mu_h^{-r}\mu_{\min(j,k)}^{3/2}\|v_k\|_2 .
$$
For $k<j$ use $\|\widehat v_k\|_1$. For $k>j$ use the $L^\infty_\xi$ convolution bound on the entire output support, including the ball. Opposite signs of the input frequencies are allowed.

After division by the input weight $\omega_k\mu_k^\gamma$ and multiplication by $\omega_j\mu_j^{\gamma+\delta}$ the decay exponents are
$$
 \begin{aligned}
 j-k\ge4 &\quad 3/2-\gamma-\nu_+\ge1/2,\\
 k-j\ge4 &\quad 1+2\gamma-\nu_-\ge1+\gamma .
 \end{aligned}
$$
On the seven central diagonals the quotient is bounded after using the $\delta$ gain. Take $\sup_I$ for each pair with the common $K_A$ before summing shifts of $(\omega_k\mu_k^\gamma\sup_I\|v_k\|_2)_k$ in $\ell^2$. Smooth convergence in $C(I,L^2)$ suffices to identify the sum. This uses no positive uniform lower bound on the weights. Adding $C P_jv$ gives the multiplier estimate since $\|C\|_\infty\lesssim K_A$ and $\mu_j\ge1$.

## Actual derivatives and trace

For the exact graph $dq=0$ and $H^{\alpha\beta}\partial_\alpha q_\beta=0$ give $\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$ and $\partial_t q_{\rm t}=-(2H^{0i}\partial_i q_{\rm t}+H^{ij}\partial_i q_j^{\rm sp})/H^{00}$. The off-diagonal coefficient retains the shift and the factor two. Consequently $w=e^T(a_q\partial q)e$ can be recovered from $\partial_xq$ by the stated completion. The inverse gives $\Theta=e^{-T}we^{-1}$ and $\partial q=a_q^{-1}\Theta$. The multipliers, including their bounded constant parts, act on the required $X_{\gamma,\omega}$. The reverse comparisons use $w=e^T\Theta e$ and restriction to the spatial rows. Smooth convergence of the frame with bounded derivatives and the solved equation put these input arrays in $C(I,H^\infty)$ on each graph.

In $b_j(I)$ the time derivative is $\partial_tq_j=P_j\partial_tq$, obtained by projecting the full solution. No substitution of $A^i(s_j)\partial_i s_j$ for $\partial_t s_j$ occurs. A sum of four separate row suprema is bounded by four times the supremum of the array norm on each block. Spatial Bernstein together with the first norm comparison gives the upper estimate on $b(I)$, and its first summand gives the lower one. For $j\ge1$ the reverse derivative estimate holds by the support lower bound $\mu_j/2$. For $j=0$ the additional cost beyond $\omega_0\|P_0q(t_*)\|_2$ is at most
$$
 |I|\omega_0 \sup_I\|P_0\partial_tq\|_2
 \lesssim \|w\|_{X_{\gamma,\omega}(I)} .
$$
This follows by integration in normalized graph time in either direction. At a singleton the integral vanishes and the derivatives are those of the graph on $J$, inward at a face. The trace is bounded by the path norm in the other direction.

## Attempts to break the estimates

These are Fourier tests of the analytic steps. They make no existence assertion for a nonlinear graph.

* Fix a nonzero real Schwartz $f$ with $\widehat f\ge0$ supported in a sufficiently small ball of radius at most $1/32$ about zero, so $\chi(\xi)-\chi(2\xi)\ge1/2$ on both translates of that support by $\pm(1,0,0)$. Put $M=2^n\gg1$ and $C=M^{-r} f(x)\cos(Mx^1)$, so $\|C\|_{H^r}\simeq1$. For $v=f$, $\omega_l=\min(1,2^{(1-\gamma)(l-n)})$, the commutator at $n$ has size comparable to $M^{-r}$ since $\pi_n(M,0,0)=1$. Its weighted ratio to the input norm is comparable to $M^{-1/2}$. For $v=f(x)\cos(Mx^1)$, $\omega_l=2^{-\gamma l}$, the commutator at zero is exactly $M^{-r}f^2/2$ and the input norm is comparable to one. Thus the other ratio is comparable to $M^{-(1+\gamma)}$. Both tail powers survive tests attaining the endpoint exponents.
* With $C=M^{-\delta} f(Mx)\cos(4Mx^1)$ and $v=M^{3/2} f(Mx)\cos(Mx^1)$, $P_n(Cv)=0$ but $\|C P_nv\|_2\simeq M^{-\delta}$ by scaling and the separated supports. Here $\|C\|_{H^r}\simeq\|v\|_2\simeq1$. This tests the entire commutator output. Inserting $\partial_1v$ instead costs $M^{1-\delta}$ on that block. The gain alone cannot absorb a full derivative.
* Unit weighted inputs on $m_0$ well separated frequency bands with smooth disjoint time bumps give bounded slice norms and path norm comparable to $\sqrt{m_0}$. The pairwise supremum argument survives this test. On a single slice $q_{\rm t}=\lambda^{3/2}f(\lambda x)$, $q^{\rm sp}=0$, $0<\lambda\ll1$, has fixed ball norm and spatial derivative cost $O(\lambda)$. The extra trace avoids that loss.

## Scope and editorial point

Propagation from one face remains a separate obligation, explicitly identified at lines 248–253. The outstanding target in introduction.tex 95–104 is $\mu_j^r\sup_I\|q_j\|_2\lesssim C_j$ with the stated initial envelope. Under the temporary bound $\mathcal I(q,I)\le1$ a sufficient next estimate would be
$$
 \|w\|_{X_{\gamma,\omega}(I)}\lesssim
 \|q\|_{X_{r,\omega}(\{t_*\})},
 \qquad \omega_l=2^{-|l-j_*|/8}
$$
uniformly in the center $j_*$ for either starting face. Section 5 proves the comparisons needed to use such a bound. It supplies no propagation or extension of the displacement sum in §4 to zero weight gaps.

One optional notation change would remove a collision. The symbol $\mathcal L_q$ already denotes the vertical linearization in geometry.tex 144–149. A distinct symbol such as $\mathsf C_v$ for the algebraic completion in reconstruction.tex 48, 55 and 131 would keep the two uses separate.

## Reviewed files

Paths are relative to tms-3d-lower. Hashes cover the article snapshot and shared style. The mathematical verdict concerns §5 and its use of the indicated inputs.

| File | SHA-256 |
| --- | --- |
| `publication/main.tex` | `9E059A3D07782C2FD8C45BF529A37687100317261FBDAD22280D8853BDB0051A` |
| `publication/references.tex` | `8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0` |
| `publication/sections/energy.tex` | `64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A` |
| `publication/sections/geometry.tex` | `13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596` |
| `publication/sections/introduction.tex` | `9EF0D1E1E8457AC5DFFDA673A6051FC3AC2D3CAE4B32250FCD81E9A283A8458F` |
| `publication/sections/reconstruction.tex` | `1A89303312FE6DC493ABEA76705830938B500273201061B09D6AE225EC0E7689` |
| `publication/sections/sources.tex` | `F56409F9D2C002F9A96A6D311FF1BB7F76259C1EA343E0382B8FD8D294E517E8` |
| `publication/sections/theorem.tex` | `7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF` |
| `publication/sections/traces.tex` | `651A0D6CA84714419324AA1BEB1823F8B0DA3C630DC177E7600C29D88F2F89B6` |
| `../tex/krs.sty` | `96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0` |
