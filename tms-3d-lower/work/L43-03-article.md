# L43-03 · Independent article review of §4

26 December 2026

## Finding and smallest repair

**The estimates hold for a smooth exact graph. The opening hypothesis of §4 should say this explicitly.** In `geometry.tex` 156–168 the clause imposing a smooth exact graph extends through §3. The display `eq:smooth-class` itself specifies only spatial regularity, the range of $r$ and a small norm. In `sources.tex` 11–18 the reference is to that display. The intended hypothesis is clear from `introduction.tex` 74–81 and `sources.tex` 287–288. The first step requiring it is `sources.tex` 51, hence the equality at 33.

Replace the opening sentence of `sources.tex` 11–12 by

> Throughout this section take a smooth exact graph satisfying \eqref{eq:smooth-class} on a closed interval $J$, $0<|J|\le1$, and use \eqref{eq:frame-sizes}.

For a test of the literal display alone, take $p=0$, $J=[0,1]$ and $F=\epsilon t^3\psi(x)/6$ with a nonzero real Schwartz function supported in the unit ball in frequency. This is a smooth timelike graph with $q=dF$ satisfying the displayed smallness for small $\epsilon$. At zero, $q=\partial_tq=0$ while $\partial_t^2 q=(\epsilon\psi,0)$. The divergence and residual at 33–35 vanish and both right sides at 44–45 vanish, even at $j=0$. With $t^2/2$ in place of $t^3/6$, the algebraic increments of $V,w$ vanish at zero while $\partial_t q$ and $\Theta_{00}$ are nonzero. These examples violate the equation. They isolate the scope issue only.

## Verdicts for the intended hypotheses

Locators in this table refer to `publication/sections/sources.tex`.

| Statement | Verdict |
|---|---|
| `lem:acceleration` 28–48, proof 50–118 | Supported on exact graphs, including the $E_t^6$ alternative and the bottom ball. False for the regularity display alone. |
| `eq:scalar-system` 122–140 and `eq:algebraic-row` 142–160 | Supported. The full frame contributes twice. Only the exact graph uses the trace equation and the actual and reconstructed rows can differ at a cutoff. |
| `prop:increments` 162–188, proof 190–289 | Supported for both densities and both brackets. Identification of the limits needs the exact equation. |
| `lem:displacements` 293–339 and averaging 341–359 | Supported for fixed translations within the interval, including the two faces. |
| `eq:weight-gaps` 363–383 and `eq:displacement-sum` 385–392, 409–423 | Supported for all the stated weights. The sequence estimate is independent of the graph. |
| `eq:increment-output` 425–431 and `eq:weighted-translations` 393–407, 432–446 | Supported. The spatial bracket suffices for the projected time derivative. |
| Warning 448–456 | Supported as a statement about the order of operations. No propagation from a trace has been inferred. |

The following checks use only the article and elementary analysis. I use its slice-preserving linear chart, $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF$, $5/3\le r=1+\gamma\le7/4$, $\delta=\gamma-1/2$, and $E=\sup_J E_t\le\varepsilon\le1$. All block and displacement norms use $dx,dt$. The graph density is $\varrho_q=n\sqrt{\det g}=a_0/a_q$ in this chart. Constants can depend on $A_1,q_1$ and the fixed smooth cutoff. No bound on $\mathcal I(q,J)$, propagation from the initial data, or later part of the paper enters.

## Time differentiations and a returning pair

Use `theorem.tex` 28–47 and `geometry.tex` 34–78, 92–115, 170–179, 219–233, 248–268. At a fixed slice put $M=\mu_j$ and $f_k=\mu_k^{1+\gamma}\|q_k\|_2$, $c_k=\sqrt{\mu_k}d_k$. The spatial cutoff kernels have $L^p$ norms bounded by $C_p M^{3(1-1/p)}$. Finite overlap and Cauchy–Schwarz give
$$
 \|f\|_2\lesssim E_t,\quad \|c\|_2=B,\quad
 \sum_k d_k+\|\partial_x q\|_3\lesssim E_t,\quad
 \Lambda_j\lesssim\min(M^{1-\delta}E_t,\sqrt M B).
$$
Here the two sequence norms are on $\ell^2$. For the last bound sum $\min(M,\mu_k)\mu_k^{-\delta}f_k$ or $\min(M,\mu_k)\mu_k^{-1/2}c_k$. Both tails are geometric uniformly for $1/6\le\delta\le1/4$.

Differentiate $\partial_t q=A^i\partial_i q$. The term $A^i\partial_i\partial_t q$ gives $\partial_i(A^i A^h\partial_hq)-dA^i[\partial_iq]\partial_tq$. The other term is $+dA^i[\partial_tq]\partial_iq$. This fixes the order of the matrices and both signs. For bounded smooth $G(q)$ with bounded differential, the $k\le j$ terms of $\mathsf S_j(G\partial_h q_k)$ cost $C\mu_k d_k$. For $k>j$, integrate by parts in space. The differentiated kernel in $L^1$ and the original kernel in $L^{3/2}$ against $(\partial_h G)q_k$ give $CM(1+E_t)d_k$. With $G=A^i A^h$, the outer derivative hence costs $CM\Lambda_j$. Spatial Bernstein also treats every mixed second derivative by taking a spatial derivative last.

Substitute the solved time row in the residual. Its smooth coefficients may remain unprojected inside $\mathsf S_j$. Order the two differentiated blocks by $n\le k$ in either placement. For $k\le j$ use $\Lambda_j^2$. For $k>j$ the sum is bounded by
$$
 C M^{3/2}\sum_{k>j}\mu_k^{-\delta} f_k
       \sum_{n\le k}2^{-(k-n)/2} c_n
 \lesssim M^{3/2-\delta}E_t B.
$$
This uses the $L^2$ kernel and $L^2,L^\infty$ inputs. The two bounds on $\Lambda_j$ give the same estimate for the low part. This proves the first acceleration bound with no restriction on where the product lands.

For the second, assume $E_t>0$ and put $U=M^{3/2}E_t^{-3}\ge M$. For $k>j$ and $L=\min(\mu_k,U)$,
$\sum_{\mu_n\le L}\mu_n d_n\le (L/M)\Lambda_j$.
Thus the part with $\mu_n\le U$ costs at most
$$
 C M^{1/2}\Lambda_j\sum_{k>j}\mu_k^{-2/3}f_k\min(\mu_k,U)
 \lesssim M^{1/2}\Lambda_j E_t U^{1/3}=M\Lambda_j .
$$
The two geometric sums split at $U$ regardless of dyadic alignment. Above $U$ on both inputs use the $L^\infty$ kernel and two $L^2$ inputs. The cost is $CM^3 E_t^2 U^{-4/3}=CM E_t^6$. Below $M$, $\Lambda_j^2\lesssim M\Lambda_j$. At $E_t=0$ the solved equations give zero. The constants stay bounded at $\gamma=2/3$.

**Test with two opposite spatial frequencies.** In a family admitting a pure time tilt $0<|p_0|<1$, $p'=0$, prescribe the slice $F=0$, $q_{\rm t}=v=A\psi(Mx)\cos(Kx_1)$, $K\gg M$, with $\psi$ real Schwartz, $\psi(0)=1$, Fourier support in $|\xi|\le1/16$. Take $A>0$ small. Assign the time derivatives by the solved equation and its derivative. On this slice $\partial_tq=(0,\partial_xv)$. The time component of $dA^i[h]$ as a row is
$2(\ell_0+v)(h_i,-h_0\mathbf e_i^T)$, with $\mathbf e_i$ the spatial coordinate vector. Consequently
$$
 \mathcal R_{\rm t}=4(\ell_0+v)|\partial_x v|^2,\qquad
 \mathsf S_j\mathcal R_{\rm t}
 =2\ell_0 A^2\big(K^2\psi(Mx)^2+M^2|(\partial_x\psi)(Mx)|^2\big).
$$
The cubic term has no output below $2M$. The time component of the divergence is $\Delta_x(v-\ell_0 v^2-v^3/3)$ and its low output costs $O(M^2 A^2)$. Thus the return of order $K^2 A^2$ survives. Here $E_t\simeq A K^{1+\gamma}M^{-3/2}$, $B\simeq\sqrt K A$ and $\Lambda_j\simeq MA$. This matches $M^{3/2}K^{-\delta}E_tB$. At $\gamma=2/3$, $K\simeq M^{3/2}e^{-3}$ and $A=eM^{3/2}K^{-5/3}$ give $E_t\simeq e$, with the return of size $M e^6$ for fixed tilt. This checks the scales on compatible slice data. It makes no assumption about existence or lifespan for those data.

## Frame, coefficients and increments

The inputs are `geometry.tex` 117–133, 186–217, 270–325, 342–353 and `energy.tex` 124–127, 140–160. Symmetry and $\mathbf D^\alpha\Theta_{\alpha\beta}=0$ remove $\mathbf D\Theta$ from the indicated antisymmetrization and signed trace $m^{ca}$. Acting on the scalar entries differentiates both frame arguments. The first pair in the curl is $\Theta([e_c,e_a],e_b)$ by zero torsion. This identity uses the exact graph only.

For $v=s_k$, $v_-=s_{k-1}$ and $h=q_k$, multiplication of $\mathbf g_vR_k$ by $U_{v_-}$ gives
$U_v-R_kU_{v_-}=a_{v_-}^2 H_vh$.
Differentiation of $\mathbf g_vU_v=\ell+v$ gives
$\partial U_v+(\partial v)(U_v)U_v=a_v^2H_v\partial v$.
In $\partial R_k+(U_v\otimes\partial v)R_k$ the derivative of $h$ therefore cancels against the difference of the two slopes. For **each** coordinate slot, including $\partial_t$,
$$
 D_k=R_kD_{k-1}+
 (a_{v_-}^2H_vh\otimes\partial v_-
       -a_v^2H_v\partial v\otimes h)Y_{k-1}.
$$
The norm of every ordered subproduct is bounded by $\exp(C\sum d_k)$. Iteration gives
$\|D_k\|_\infty\lesssim\sum_{l\le k}d_l\Lambda_l\lesssim\min(B^2,E_t\Lambda_k)$,
using the summable kernel $2^{-|k-l|/2}$ on the $c_l$. Thus first derivatives of $Y_k,R_k,h,v$ cost $C\Lambda_k$. In one further coordinate derivative, the terms where both derivatives hit the same slope carry $h$. All other errors, including $(\partial R_k)D_{k-1}$, cost $C\Lambda_k^2$. The bound
$$
 \Lambda_k^2+d_k\mu_k^{3/2}B\lesssim\mu_k B^2
$$
sums up to $CM B^2$ for $k\le j$. This proves `eq:connection-bracket` without a count of the blocks.

Metric compatibility gives $\partial G_k=D_k^T\mathbf g_vY_k+Y_k^T\mathbf g_vD_k$. Writing $C=(m^{-1}G_k)^{-1/2}$ shows $K_k=D_k C+Y_k\,dC[\partial G_k]$ slotwise. It is linear in $D_k$ over smooth functions of $(v,Y_k)$. This uses $\partial_t s_k=\mathsf S_k\partial_t q$ in $K_k$. The reconstructed $\Theta^{[k]}$ uses $A^i(v)\partial_i v$ instead. Hence $(w^{[k]},V^{[k]})$ is linear in $\partial_x v$ and $\mathcal F^{[k]}$ is bilinear in $(D_k,\partial_x v)$ with smooth coefficients. Multiplying the latter coefficients by $\varrho_v$ preserves this statement and all derivative bounds. No wave or trace equation for a truncated graph is needed.

For $k=j,j-1$ the $\infty$ brackets at scale $M$ of $s_k,Y_k$ are bounded since $\Lambda_j/M\lesssim E_t$. The brackets of $\partial_{t,x}s_k$ cost $C\sqrt M B$, those of $\partial_xs_k$ cost $C\Lambda_j$ by taking the spatial derivative last. The $L^2$ brackets of $q_j,\partial_xq_j$ cost $C\zeta_j/M,C\zeta_j$, respectively, also when the exterior derivative is time. The convention at $j=0$ leaves constant $Y_{-1}$ and zero $s_{-1},D_{-1}$. Since $\Delta_jY=-(U_{s_j}\otimes q_j)Y_{j-1}$, each smooth coefficient difference costs $C\zeta_j/M$ by the integral differential and the product rule. All interpolating arguments stay near $(0,I_4)$ by the uniform smallness in the frame proof.

The last difference of $D$ contains $q_j$ even in $(R_j-I)D_{j-1}$. Placing this block in the $L^2$ bracket costs $C(\zeta_j/M)(\sqrt M B+B^2)$ for the whole difference. Taking differences on the coefficient, connection and spatial derivative successively therefore costs
$$
 C\zeta_j\left(B^2\Lambda_j/M+
         (\sqrt M B+B^2)\Lambda_j/M+B^2\right)
 \lesssim B^2\zeta_j .
$$
Use $\Lambda_j/M\lesssim E_t$ on the terms containing $B^2$ and $\Lambda_j/\sqrt M\lesssim B$ on the other. The linear map costs $C\zeta_j(1+\Lambda_j/M)$. The $L^2$ bounds require at most one time derivative of an individual block. On a fixed smooth exact graph, $\sup_J\beta_j$ decays faster than every power by the solved equation and $C(J,H^\infty)$. Hence the increments and one derivative converge absolutely in $C(J,L^2_x)$, identified by smooth frame convergence.

## Translations, projection and sequence tests

For $a\mu_l\le1$ apply the fundamental theorem on the segment $t+s\tau,x+sz$ to the $l$th increment. For either sign, $I_\tau+s\tau\subset I$ includes the limiting faces. The case $a\mu_l>1$ uses the two values. This costs $C_{C_0}\min(1,a\mu_l)b_l(I)$ for $w$ uniformly in the admissible times. At fixed $h$, change time by $s\tau$ before summing the source, obtaining $C_{C_0}\min(1,a\mu_l)\int_I B^2\beta_l\,dt$. Empty intersections cost zero and singleton intersections have zero time integral. The supremum over $h$ follows the source integration. Minkowski in $h$ then cancels $a^{-4}$ against the four-dimensional support volume. The two point weights have integral at most $2\mathcal I(q,I)$ combined and the averaged weight at most $2\mathcal I(q,I)$ by Fubini. This is uniform even for $|I|\ll a$.

Conjugating the sequence matrix by $\omega_j\mu_j^\gamma$, set $n=l-j$. The diagonal bounds are $\theta 2^{\eta_+n}$ for $n\le0$ and $\min(1,\theta 2^n)2^{-\eta_- n}$ for $n>0$. Splitting at $\log_2(1/\theta)$ gives respectively $C\theta/\eta_+$, $C\theta^{\eta_-}$ and $C\theta^{\eta_-}/\eta_-$, since $1-\eta_-\ge1/4$. Zero extension and the triangle inequality for shifts prove the bound, also for infinite nonnegative sequences by truncation. The center weight gives $\kappa\ge1/8$ as stated.

The factor $\theta^{\eta_-}$ is tested by $\omega_j=2^{-\nu_-j}$, $\theta=2^{-L}$, and a single input at $L$ observed at zero. Closing either gap loses uniformity at $\theta=1$. For $\nu_-=\gamma$ this input has $L+1$ equal weighted outputs through $L$. For $\nu_+=1-\gamma$ use $\omega_j=2^{-(1-\gamma)(L-j)_+}$ and input at zero. Again the ratio of output to input norm is at least $\sqrt{L+1}$.

For $j\le l$ use $L^2$ boundedness including $j=0$. For $j>l$ use the output annulus to gain $C\mu_j^{-1}\|\partial_x U_l\|_2$. This supplies the same matrix at $\theta=1$ for the spatial increments of $V,w,\mathcal F$. In particular $\partial_t q_j=P_j\sum_l\Delta_l V$ is estimated by $\alpha$ alone. The diagonal controls $\alpha_j$ and $\|\partial_x q_j\|_2$. Thus the estimate on $\beta$ precedes the full-bracket application in the source displacement bound. Minkowski in $\ell^2$ after integration, followed by the slice estimate inside the integral, costs $C_{\kappa,C_0}\theta^{\eta_-}$ since $\theta\le\theta^{\eta_-}$.

Finally choose $N$ nonnegative smooth unit peaks $\psi_l$ in disjoint time intervals and $v_l(t)=\psi_l(t)/(\omega_l\mu_l^\gamma)$ on those indices. The maximal slice norm is one while the weighted norm of the separate maxima is $\sqrt N$. This tests an exchange of operations only. Section 4 retains $b(I)$ for the field and uses no such exchange for the source. The comparison from a trace remains outside the section.

## Reviewed files

SHA-256 of the article snapshot. Section filenames are relative to `publication/sections/`.

| File | SHA-256 |
|---|---|
| `publication/main.tex` | `EDC3F148B91ED7A66DCA87269D0A0EAC2A41FC0656D65713201D1CE2464CBD73` |
| `theorem.tex` | `7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF` |
| `introduction.tex` | `34558A85E1F413B4675170BB81DA617AFC31743D947B95D28B7B7EA87F5D3884` |
| `geometry.tex` | `13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596` |
| `traces.tex` | `651A0D6CA84714419324AA1BEB1823F8B0DA3C630DC177E7600C29D88F2F89B6` |
| `energy.tex` | `64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A` |
| `sources.tex` | `9E98DD24708F29902EB629890EC19B0F3B20169914B0C639A3EA0945588535A5` |
| `publication/references.tex` | `8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0` |
| `../tex/krs.sty` | `96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0` |
