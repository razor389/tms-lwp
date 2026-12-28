# L59-05 · Independent global review of Theorem 1

27 December 2026 · Phase IV · Publication 17 final

**I find Theorem 1 supported for every $s>8/3$.** In particular the smooth spacetime bootstrap closes before the comparison argument, and the extension to rough competitors uses only a local positive margin and their stated slope regularity. I found no blocking inference in this version. The final section records the limits of this review.

I read the statement first. My mathematical inputs are the assembled text below, the common notation package and basic analysis. I used the project workflows for method and the graph conventions for notation. I consulted no prior proof, review or status record. I treated all the citations in §1 as context and tested whether the proof imports anything from them.

## Version and reading order

The assembled SHA-256 prefix is **3C3A05C8C0E3**. I read each TeX file as UTF-8, normalized line endings to LF, substituted the text of each input in place of the corresponding input command in the driver and hashed the UTF-8 result. The table gives prefixes from the raw bytes.

| File | Part | SHA-256 |
|---|---|---|
| [main.tex](../review/2026-12-27-publication-17-final/main.tex) | driver | 3E142EB18A4E |
| [sections/theorem.tex](../review/2026-12-27-publication-17-final/sections/theorem.tex) | §1 | 7BA10FD03844 |
| [sections/introduction.tex](../review/2026-12-27-publication-17-final/sections/introduction.tex) | §1 | 702644CE278D |
| [sections/geometry.tex](../review/2026-12-27-publication-17-final/sections/geometry.tex) | §2 | 13622645D624 |
| [sections/traces.tex](../review/2026-12-27-publication-17-final/sections/traces.tex) | §2 | 651A0D6CA847 |
| [sections/energy.tex](../review/2026-12-27-publication-17-final/sections/energy.tex) | §3 | 64824FCC7B06 |
| [sections/sources.tex](../review/2026-12-27-publication-17-final/sections/sources.tex) | §4 | F56409F9D2C0 |
| [sections/reconstruction.tex](../review/2026-12-27-publication-17-final/sections/reconstruction.tex) | §5 | 49DC7541BDA3 |
| [sections/propagation.tex](../review/2026-12-27-publication-17-final/sections/propagation.tex) | §6 | 45392886B548 |
| [sections/rays.tex](../review/2026-12-27-publication-17-final/sections/rays.tex) | §7 | BCADC91BEE7B |
| [sections/operators.tex](../review/2026-12-27-publication-17-final/sections/operators.tex) | §8 | 399F9EAFDD49 |
| [sections/waves.tex](../review/2026-12-27-publication-17-final/sections/waves.tex) | §9 | 5A7BA2934920 |
| [sections/dispersion.tex](../review/2026-12-27-publication-17-final/sections/dispersion.tex) | §10 | 6EC186B24448 |
| [sections/transfer.tex](../review/2026-12-27-publication-17-final/sections/transfer.tex) | §11 | 5B2DAD19D718 |
| [sections/counting.tex](../review/2026-12-27-publication-17-final/sections/counting.tex) | §12 | 740662B9B540 |
| [sections/smooth.tex](../review/2026-12-27-publication-17-final/sections/smooth.tex) | §13 | 98B7E6FD008C |
| [sections/comparison.tex](../review/2026-12-27-publication-17-final/sections/comparison.tex) | §14 | 19407752ACB0 |
| [sections/completion.tex](../review/2026-12-27-publication-17-final/sections/completion.tex) | §15 | 61C5D5860187 |
| [sections/short.tex](../review/2026-12-27-publication-17-final/sections/short.tex) | §16 | E49073CD95F2 |
| [sections/cones.tex](../review/2026-12-27-publication-17-final/sections/cones.tex) | §17 | 000FA001E00B |
| [sections/assembly.tex](../review/2026-12-27-publication-17-final/sections/assembly.tex) | §18 | 93D1647589AA |
| [sections/flow.tex](../review/2026-12-27-publication-17-final/sections/flow.tex) | §19 | A80940747C9A |
| [references.tex](../review/2026-12-27-publication-17-final/references.tex) | bibliography | 8A60E3F5EC12 |
| [tex/krs.sty](../../tex/krs.sty) | notation | 96D39B73944D |

## Statement tested

In (1.4) the uniform parameters are $M,q_0,r$ with $5/3<r=\min(a,7/4)$ and $a=s-1$, plus the fixed cutoff. The low height norm and all higher norms may be arbitrarily large. I require the same two-sided interval for these data, margin $3q_0/4$, continuity at both endpoints in the stated strong spaces and (1.5) with separate block maxima. I test uniqueness against every competitor with the local closed-threshold bounds up to included faces, even with no information at spatial infinity. For (1.6) a sequence of regular restart slices approaching a finite endpoint must suffice, and higher regularity must use the lower lifespan.

## Section checks

### §1

The scaling exponent is $s-1-3/2$ for both entries. The ball in (1.2) is necessary. At $\xi=0$ slope estimates do not see the initial height. The statement pays for that term separately. An even cutoff need not be monotone. Finite overlap and the partition of unity supply both sides of Plancherel equivalence. For $N$ disjoint smooth time bumps in different bands, the separate weighted maxima can have norm $\sqrt N$ with slice norm one. The argument for (1.7) must therefore precede the use of those maxima in (1.10).

### §2

The cross term of $C_p^T m C_p$ is $D_p^2\beta_p=p_0p'$ and its time entry is $p_0^2-1$. This check allows a simultaneous time and space tilt. The positive time factor leaves the same slices, with $H^{0i}=n^{-2}\beta_{\rm sh}^i$. From (2.5) I get $\partial U_v=a_v^2H_v\partial v-U_v(\partial v)(U_v)$. Expanding $\partial(R_jY_{j-1})$ in the new connection cancels $U_v\otimes\partial q_j$ before estimation. Multiplication by $\mathbf g_v$ gives $U_v-R_j U_{s_{j-1}}=a_{s_{j-1}}^2H_v q_j$, which gives the two signs of (2.16). The increment in $G_j$ is negative because its lost component is spacelike. Normalization is smooth at the identity also for the indefinite metric. For $k>j$ the spatial kernel from $L^3$ to $L^\infty$ costs $\mu_j$ and controls the differentiated coefficient in $\partial_t s_j$. Thus (2.13) bounds all slots and the cross interactions of (2.15) really cost $BB_{>l}$.

For (2.9), $\partial_\alpha(\varrho H^{\alpha\beta})=0$ and $\varrho a_q=a_0$ imply $\partial_\alpha(a_qH^{\alpha\beta})=2H^{\alpha\beta}\partial_\alpha a_q$. The normal equation uses the signed contraction in (2.8). As a local algebra check, $\phi=f(\tau-z_1)$ has $Q=1$, a null rank-one Hessian, vanishing curvature and zero signed potential even for large $f''$. This example is used only for identities. Lemma 3 recovers time traces without a prior time chain rule. The variable $\pi=-v/\sqrt Q$ has derivative $-\operatorname{div}(w'/\sqrt Q)$ and inverts on the whole bounded range by the stated formula. Local $L^2$ continuity and the a.e. $H^{5/3}$ bound first give strong continuity above $3/2$ by interpolation. The differential of the inverse can then multiply difference quotients in $L^2$ up to either face.

### §3

I get $2\mathfrak j=|z|^2e_0-2z_0 z_i e_i$, $n\mathfrak j^0=S(T,e_0)$, and hence the slice density in (3.1) with the $d\mu_g$ factor. The two possible cutoff fluxes are proportional to $\vartheta'(2D\pm V\cdot x/|x|)$, both nonpositive. This justifies using (3.2) before knowing global square integrability. The bracket in the curl of the scalar entries is needed to recover (3.7). The linear terms cancel in $\varrho-A$ by the rank-two determinant, with $\mathfrak h^0=c|q|^2/2+O(\delta_p)|q|^2$. That conserved density has no second factor of $\varrho$.

### §4

I recalculated the return to low output in (4.1). For $k>j$, pairing $\mu_k^{-\gamma} f_k$ with $\mu_n^{1/2} c_n$, $n\le k$, costs $M^{3/2}\mu_k^{-\delta}2^{-(k-n)/2}f_k c_n$. For the alternative in (4.2), the split $\mu_*=M^{3/2}E_t^{-3}$ gives $M^{1/2}E_t\mu_*^{1/3}=M$ and $M^3 E_t^2\mu_*^{-4/3}=ME_t^6$. This avoids substituting a pointwise cap on $B$. In (4.8) the algebraic time row uses the solved equation at the argument, while $D_j$ uses the actual truncated derivative. Differentiating (2.16) charges $d_k\mu_k^{3/2}B\le\mu_k B^2$. In the last difference the undifferentiated $q_j$ can therefore carry the sole $L^2$ bracket, with at most one time derivative. At fixed displacement the time translation in (4.12) maps the overlap into the interval for either sign. This order of integration survives (4.13). Moving weights across (4.15) gives the two tails $\theta 2^{\eta_+ n}$ for $n\le0$ and $\min(1,\theta2^n)2^{-\eta_- n}$ for $n>0$. Strict gaps suffice.

### §5

The telescoping coefficient difference in (5.5) involves one factor $q_l$, with scaled spatial derivatives through order two. At zero tilt the other factor costs $O(E_t)$ since the $Y$ variation is multiplied by $U_{s_l}$. In (5.8) with $k\gg j$ the kernel cost after weights in frequency is $\mu_j^{\gamma+\delta+3/2}\mu_k^{-1-2\gamma}=(\mu_j/\mu_k)^{1+2\gamma}$. For $k\ll j$ it is $(\mu_k/\mu_j)^{3/2-\gamma}$. Both tails retain decay at the closed weight bounds, including output zero. The time integral of the ball row in (5.2) uses $|I|\le1$ and preserves the chosen starting trace.

### §6

For (6.5) put $S=\sqrt a(B(t)+B(t'))+\mathcal I([t,t']_*)^{1/2}$. Along the spatial segment followed by the temporal one the integrated coarse derivative costs $O(S)$. Its normal component pairs either with $\epsilon_F=O(aS)$ or with the projected normal of size $O(S)$. The high frame tail costs $\sum_{l>j}(Sd_l+d_l^2)=O(S^2)$ at each end. This recovers the desired $S^2/a$ with no intermediate-time supremum. In (6.16), $\det e_*=\varrho_v^{-1}$ and $D^{-T}\xi=\xi/d$ give $J_*^2=1+a_v^2 H_v(\xi,\xi)/d^2$. The sign allows both timelike and spacelike differences. The normalization in graph volume is exact. The derivative of the normalizer is controlled via the graph divergence in (6.14). Support with $a/64<\iota\tau<a/8$ avoids both faces also when $a=|J|$. This verifies the subtraction and Fubini step in (6.17).

For the short comparison I get $(\partial_t-\mathsf D)W^0$ with the two identical off-diagonal $\partial_x\rho$ entries. For $l>j$ the spatial product rule in (6.23) leaves two $L^{6/5}$ products, controlled by an output kernel of $L^{3/2}$ norm $O(\mu_j)$. This also works for the time derivative. The zero eigenvalue of $A(\xi)$ is retained by (6.26), and the moduli of the other two multipliers agree under time reversal. Thus matching the halves at a common norm works. For a slab shorter than a wavelength or for the ball the direct comparison costs $\mu_j|J|\le1$. The leakage exponents in (6.30) remain positive uniformly. Partition by actual integrated mass, fixed across bands, then iteration from either face gives (6.31). The small slope assumption here comes from the temporary smooth bound, without needing the later improvement of $\mathcal I$.

### §7

With $M=2^k$ I get $M^{-1/2}\Lambda_k$ by convolution with $2^{-|k-l|/2}$, so (7.3) works also for the ball. At the common interior launch, $dK\le\sqrt2 D+D^2$. For future momentum $Y_0=\beta_v\cdot Y_{\rm sp}-n_v|Y_{\rm sp}|_{g_v^{-1}}$ one has $V^0=|Y_{\rm sp}|_{g_v^{-1}}/n_v$ and $W=n_v L_v$. The flux with normalized generator thus keeps $n_v\,dt\,d\mu_\gamma$. Commuting the Hessian of the eikonal along $V$ gives $-SH_v S-\mathbf R_v(\cdot,V,\cdot,V)$, retaining both Ricci terms in (7.13). The launch value $S_{ij}=-\mathcal C A_{ij}$ and $S(V,\cdot)=0$ control all its slots. Integrating $\Lambda^2$ costs $M\mathcal J$, which is in $K$. This first gives the improved $J_X-I$ bound before extending the inverse. At higher scaled orders the derivative on the velocity in the commutator costs $R+M/\mathcal P_M$, integrable with $dM/\mathcal P_M\le1$. The top label derivative of momentum uses $\mathcal Z$ from the preceding order. The subsequent equation for $\mathcal Z-I$ uses the new estimate of $\partial_x\mathsf w$. Thus there is no derivative loop in (7.11).

In the corrected phase I obtain $H_q(du+c\,dh)=V-(Vh)U_q$. Its signed length is $-a_q^2(Vh)^2$, and $dc(V)=a_v^2 A_{VV}$ since the Hessian contracts to zero. This eliminates a possible $\Lambda K$ in the second principal term. The ordinary second derivatives with factor $c$ trace to zero only after adding those of $h$ to those of $A$. The sole $\partial_t^3 A$ cost after multiplication by $h$ is $O(\Lambda(\Lambda+E^6)/M)$. An affine graph gives $\Phi_\epsilon=x\cdot\xi-\epsilon(t-t_*)|\xi|$ for either sign. The null profile in the direction $\omega$ at zero tilt gives $Vh=c=S=0$. Neither check uses a vacuum hypothesis or claims that the corrected generator is null.

### §8

This is a critical operator estimate. In (8.3), $|\xi|\widehat h$ is controlled off the ball by the Fourier transform of the slope and the remaining integral is $\int_M^\infty r^{-2\gamma}dr$. Even if $\lambda\|h\|_\infty$ is large, a single averaged derivative $a_h$ in (8.9) acts with norm at most $\tau$ on the two sides of a kernel. For $A=\partial_\xi\Xi$ the columns of $\operatorname{adj} A$ have zero divergence by equality of mixed derivatives. Thus
$$
\partial_\theta\left(e^{\mathrm i(x-y)\cdot\Xi}\det A\right)
=\operatorname{div}_\xi\left(e^{\mathrm i(x-y)\cdot\Xi}\operatorname{adj}(A)p_c\right).
$$
In the determinant expansion any two columns involving the vector $a$ are parallel, including the replaced column for $\operatorname{adj}(A)p_c$. This proves affine dependence before substitution. Integrating the identity with $W_\lambda$ costs a boundary term bounded by $L^3W_\lambda(L)$, tending to zero at both ends.

The local norm $H_*$ starts finite because $(2\pi)^{-3}\int W_\lambda=\lambda^3/(8\pi)$. In (8.15) the five derivatives in eight box coordinates suffice. Apply weighted Cauchy–Schwarz at fixed frequency and use
$(1+|n|^2+|n'|^2)^{-5}\le\langle n\rangle^{-5}\langle n'\rangle^{-5}$.
Each resulting series sums in dimension four, so there is no sum of suprema of Fourier coefficients here. Equation (8.12) compressed to a single cube therefore costs $1+C(D+\tau)H_*$, with the same $H_*$ for every interpolation parameter. This is a genuine absorption. On distant cubes the frequency derivative of the phase difference divided by $|i-l|$ in (8.18) stays away from zero even for independent endpoint heights. Four integrations by parts plus five box derivatives use the specified nine derivatives. The decay $|i-l|^{-4}$ sums in three dimensions. For the multiplier comparison the extra derivative on $G$ cancels the factor $\lambda$ of $p_c$. This gives (8.6) on all spatial outputs.

### §9

The five-row column at flat derivative is $(1,\epsilon|\zeta|,\mathrm i\zeta)^T$ times the profile. The actual exponential is retained. The four principal error operators cost at most $\lambda\Lambda^2/M^2$ each since $R/M\lesssim1$. All factors involving rough derivatives of $h$ are output multipliers. Integrating (9.7) uses $\int\Lambda^2=M\mathcal J$ and $dK\lesssim D$, giving (9.2). Smooth-graph finiteness of $\mathcal I$ suffices for continuity of this gradient by §3.

The direct sum adjoint pairs equal signs only. Summing the two flat columns times the adjoint rows leaves $2\vartheta^2(1,|\zeta|^2)$ on the diagonal and $2\vartheta^2\mathrm i\zeta$ in the first column of the spatial rows. For the compressed product $2D_0^2+R_s$, the condition $\|R_s\|\le\beta_0^2$ gives both invertibility and $\|D_0^{-2}R_s\|\le1$. The complement of the smooth multiplier on a band input is zero, so (9.9) estimates the actual entire complement. The lifting works for any $s$ including the faces, without imposing linear phase at that time.

### §10

In (10.4) the error in the coarse label increment is $O(D|X_s-y|)$ from transport of $\partial_\eta\mathcal U$. The correction has angular derivative difference $O(S_0e_{st})$ by integration of $d(hc)$ on the segment. Hence the small-angle error is measured relative to the ray residual. Near $r=\tau$, $\lambda S_0e_{st}^2\le3(\lambda/M)\mathcal J_k([s,t])$ gives the cap area at angular radius $C(\alpha+e_{st})$. On the rest, clipping the function along each retained meridian gives total drop at most $2\nu$, even if one attempts several strip components. At $\tau=0$ and $r>0$ the transverse case applies. At exact coincidence frequency volume suffices. For the plane and $r=\tau>0$, the strip has area $2\pi\nu/\tau$ for $0\le\nu\le2\tau$, verifying the power at the pole.

With $d\xi=\lambda^3 z^2 dz\,d\omega$, two radial integrations give the summable series $2^{-2k'}\min(1,2^{k'}/(\lambda S_0))$. In (10.8) the opposite-sign version would fail already on the plane at $x=y$ and $t+s=2t_*$. The proof uses equal signs. Schur on time restrictions gives $\lambda^2\log(1+\lambda d')$ for the squared norm at two. Taking suprema via finite measurable selections uses continuity in space. At finite spatial exponents I get $\beta=2/p_t$ and $1-p_t'(1-\beta)=p_t'-1>0$, as needed for the temporal level sum (10.10).

### §11

I tested three points in the transfer.

1. The frozen area current has zero divergence because the reference slope $v$ is constant during the comparison. Its time density is $|q-v|^2/(2Q_p)+O(E|q-v|^2)$, positive for small $E$. Growth on the enlarged cell costs at most a fixed factor since its length is at most $9a$. The frame product difference in (11.6) can be summed by parts. Its coefficient increments cost $d_{l+1}^{(1)}+d_l^{(2)}$, summable on the two separate slices. This avoids a loss equal to the number of low blocks. The bound $\sum_C\omega_C^2\lesssim\int_K a\Lambda_j^2$ follows by minimizing on the enlarged cells, including edge cells with $|W_C|\ge a$.
2. In (11.10) adding $(M^0)^{-1}R^0$ to the projected unknown gives exactly the derivative of the conservative time row. Only the spatial divergence then incurs $a^{-1}$. The two endpoint errors remain, with the shifted one integrated against a density $O(a^{-1})$. At $v=0,A=I$ the inverse test on $1/4\le|\eta|\le3$ has minimum singular value at least $|\eta|^2\cos(3/4)\cos(3/16)$ including the transverse modes. The cut-off inverse has a uniform kernel majorant, even on evaluating at the freezing point. In (11.15) the factor $p_*(a\xi)/|\xi|=O(a)$ on all frequencies compensates the average in time of the spatial curl. For the remainder in (11.17), the unrestricted input is essential. Its source coefficient is independent of the band. With $N$ equal source increments the square sum over halves gives $2/N$ on the squared source cost, including when the source concentrates on a very short interval. The ratio $\mathfrak S$ is finite before taking suprema by the fixed-parameter Bernstein bound. The order $N$, band, then $\eta$ indeed closes (11.18).
3. For $w^0=\mathsf S_{j-4}w(t)$ held fixed, the divergence in (11.21) multiplies $w-w^0$. The projected frozen low derivative vanishes. The kernel difference on $w^0$ has zero integral in displacement and gains $a$ from the spatial difference. Outside the average, integrating the low pass of $\mathsf F\partial_x(q-v)$ by parts gives $\|w^0\|_\infty\lesssim a^{-1}\omega_C$ using $1/6+1/3+1/2=1$. Combining with $\|(1-\mathsf S_{j-4})A'\|_2\lesssim L_p a\mathfrak D_j$ recovers the cell factor needed after taking the time norm. The two low supports add to at most $\lambda/4$. The cases $j<4$, $|K|<a$ and the ball use direct bounds. This gives (11.23) at the size of the slope block.

### §12

The time cost is additive, with $D^2=U\mathcal V$ and $M\mathcal P_M/\lambda=M/\lambda+U$. For positive mass, $\mathcal J_{k+1}/\mathcal J_k\in[1/2,2]$ implies $A_{k+1}/A_k\in[4,16]$. Thus at most two powers $4^j$ enter each half-open crossing range, even at the ratio 16. When the crossing lies outside the allowed indices, either $U,\mathcal V\le d/\lambda$ or $U,\mathcal V\le\mathcal J_j\lesssim X$. These imply (12.6), including zero mass separately. Summing the estimates on pieces uses concavity at two and $\sum_I\min(1,\lambda d'_I)\le\min(N,\lambda d')$ above two. At equality in (12.11), the telescoped first variation gives $2^{l-j}$ by integration by parts and the second variation gives the block square. This supports the stated order of square summation.

In (12.12), $\lambda^{1-2\gamma}=\lambda^{-\rho}$. Pairing the excess count with $C_j^2$ costs $d^{1/3}X^{2/3}\Delta^{-1}d^{2\Delta}\|C\|_6^2$. Young then costs $\Delta^{-3}d^{3\rho}e_{\rm in}^6$. Starting with $e_{\rm in}\le c\sqrt{\Delta}$ gives bounds of order $c\sqrt{\Delta}$ and $c^2\Delta+c^6$ respectively, strictly below both temporary thresholds when $c$ is chosen last. The smooth supremum and mass are continuous in the moving endpoint from either side. This closes the smooth estimate without a circular premise. At equality the factor $1+j$ is still present in (12.13) and (12.16). The proof of the strict theorem does not apply an unrestricted endpoint existence result.

### §13

For the Simons identity in (13.6), curvature acting on the first slot after the contracted commutation gives $-\Theta H\Theta H\Theta$. The second contributes $\Theta H\Theta H\Theta-\operatorname{tr}(H\Theta H\Theta)\Theta$. The derivative index in (13.7) contributes the Ricci term. Covariant differentiation of curvature produces one $V_2$ and one $V_1$ by Gauss. This gives total order $d+1$ in the three factors of (13.5). For any product with ordered top three indices $k\ge l\ge m$, moving derivatives up to $k$ while leaving one each at $l,m$ gives
$$
2^{(d-1)k+l+m}\|\dot q_k\|_2\dot d_l\dot d_m
\lesssim_d D_d\,2^{-(k-l)/2-(k-m)/2}\eta_l\eta_m .
$$
All remaining factors have summable undifferentiated sizes. The conversion $\dot q_l=\dot P_l(q_0+q_1)$ at $l\le0$ handles arbitrarily low frequencies. Summing gives $D_dB^2$.

The reverse inequality in (13.8) must work at every integer with the same slope threshold. After the normalization $D_d=1$ the line integral estimate in (13.12) is invariant. Before normalization, Hölder near the origin uses $2(10/7)<3$ and the spatial Bernstein cost for $\partial q$ in $L^{10/3}$ is $\mu_l^{8/5}$. Polar integration gives a set of directions of measure at least half on which the connection integral is bounded. Integration back along these directions leaves a local kernel $|x|^{-2}\mathbf1_{|x|\le2R}$. For $p_h=2d/h$ its Young exponent has reciprocal $1-1/(2d)$ and therefore cost $R^{1-3/(2d)}$. In the first term of (13.13) the exponent $b_1=1-3/(2d)>0$ already at $d=2$, and the others are positive for $h<d$. Descent gives $Y_h\lesssim_d Y_d^{\alpha_h}$ for some $\alpha_h>0$. Recovering the ordered spatial derivatives of $q$ then forces $Y_d\gtrsim_d1$. No $C_d E$ absorption was needed.

The cutoff evolution has positive symmetrizer (13.14) in the normalized chart. For example, the physical plane $p=(2,2,0,0)$ has $Q_p=1$ but inverse spatial eigenvalue $-3$ in the tilt direction. The normalization restores the correct sign. The two cutoffs around the leading term yield $[J_R,\mathsf M]$ of cost $R^{-1}\|\partial_xv\|_\infty$ and the derivative of $J_R$ costs $R$. Thus the local time depends on $H^3$ with no higher-order restriction. The mixed curl defect at finite cutoff is removed in the strong limit before using any exact-graph estimate. On such an exact solution, (12.2) first improves both low controls. Then (13.3) bounds $H^3$ on existing segments and a restart away from a putative last face extends the segment beyond it. This handles both halves without an assumption of smooth existence on the target interval.

### §14

For (14.3) the full list of reciprocal numerators, in the two graph slots and the scalar slot with denominator 28, is
$$
(9,8,11),\ (9,7,12),\ (8,9,11),\
(7,9,12),\ (8,7,13),\ (7,8,13).
$$
In each case the sum of the time reciprocals is one, the spatial sum is $1/2$ and the scalar reciprocal exceeds $1/3$. The spatial ball of the scalar is controlled by its $L^6$ representative. The graph factors can spend $\gamma-2/3\le1/12$ of the small-time exponent since the least $2a/3$ among their choices is $1/6$. In order from smallest to largest frequency the remaining powers are $1/12,0,-1/12$, with ties harmless. This yields (14.6) including $i=l\gg j$ and $i\ll j=l$. The two graph envelopes then sum by an $\ell^2$ convolution, with $h^{2\gamma-1}$ left in front.

For a vertical variation the initial constant must be removed before multiplying by $a_q$. The inverse-gradient primitive gives a unique $L^6$ representative. Local energy and exhaustion with the bounded coefficient on a fixed smooth background give preliminary finiteness. Time integration keeps the same constant. Now $A\lesssim\|dZ(s_0)\|_2+B_F+P_Z$ and $P_Z\lesssim\kappa(A+B_F+P_Z)$ allow strict absorption using $\kappa\lesssim E^2$. This gives a uniform estimate independent of the preliminary smooth bounds.

The path increments have a differentiated flux error $O_{\rm pair}(\delta^2)$ in both $L^1L^2$ and $L^1L^{6/5}$, since (14.10) controls $z$ in $L^\infty\cap L^3$ and $dz$ in $L^2$. Sending the mesh to zero removes the pair constant for the first comparison. The sign of the canonical momentum in (14.14) gives the time current $v\pi_q(w)-w\pi_q(v)$ and divergence $w\mathcal L_qv-v\mathcal L_qw$, with coordinate volume. Terminal tests restart from any $s$ in a half after reducing the initial threshold. They use the already obtained $L^2$ comparison. The quotient source tends to zero for fixed $s$, step and tests before the suprema are taken. Thus the negative comparison follows in both directions. For the discarded trace above output $j$, the negative norm supplies $\mu_j/\mu_l$ down to $j=0$. For the retained trace use order $k$ and the ratio $(\mu_l/\mu_j)^k$, with order zero at the ball. Squaring with the requested output weight gives precisely the two exponents in (14.18), summable for $a>-1$ and $k>a$ without changing the low threshold.

### §15

At the side of a physical cone I obtain $-H_0(d\tau+\epsilon ds_z)=AT+DN$ with $A=(1-\epsilon\beta\cdot\omega)/n$. Timelikeness gives $|\beta|<1$ and $A^2-D^2=Q^{-1}(P^0_{\rm t}-\epsilon(P^0)'\cdot\omega)^2$. The flux (15.2) is nonnegative also when the cone is characteristic, and the sign for the shrinking volume is minus that flux in either time direction. This proof uses the Hessian bound only for equality of smooth solutions from equal local data. For separated planes the pointwise separation dominates the perturbations. In the other case the plane segment has $Q\ge q_1/2$. The spatial gradient of the cutoff of the reflected, centered height costs $R^{-1}$ times the Poincaré gain $R$ in (15.3). Smoothing the seam adds an arbitrarily small $L^2$ error. One may choose the number of increments after fixing this extension, so only its $L^2$ size remains in the resulting comparison. Splitting a time difference larger than one at its midpoint gives the stated two-face version.

Completion uses contractive smooth cutoffs to keep the closed data ball. For (15.7) the unsmoothed time equation telescopes over the truncated **arguments**. The single distinguished slope block carries the $L^2$ norm. At $j>l$ the gain after weights is $2^{-(k+1-b)(j-l)}$, and for $j\le l$ it is $2^{-(b-1)(l-j)}$. Thus both derivative tails are uniform on a Cauchy family. In (15.8), finite low blocks of differences cost $h^{1-\rho}\mu_{J_0}^4$ times the squared data difference in $L^2$, bounded also for shrinking observations. For intervals crossing zero the two summands after splitting are each controlled by the original length to power $\rho$. The slope and flux limits suffice to pass the weak equation. At fixed plane, spatial inversion on annuli and the ball time integral recover the height, including its initial constant when prescribed.

### §16

In (16.3) subtracting the smoothed value centers the first Taylor term. Bernstein on the difference block gives the powers $1/6,11/12,2/3$ in $L^\infty,L^4,L^6$ respectively. The $L^2$ error exponent is $1/6+2/3=5/6$. For the homogeneous negative norm, the derivative of a product uses the two $L^4$ factors, yielding $11/6$. Move a derivative on the upper input to the product and lower input before introducing the coefficient as a multiplier. After dividing (16.5) by $e^2\eta^{11/6}$ the exponents of two for the lower differentiated input are
$$
\begin{cases}
-(j-l)/6-(l-k)/3, & k\le l\le j,\\
-(j-k)/3-7(l-j)/6, & k\le j<l,\\
-2(k-j)/3-7(l-j)/6, & j<k\le l .
\end{cases}
$$
They sum absolutely and include the ball. This gives a gain over $16/9$ for every solution in the comparison class, with no spacetime assumption.

As a concrete check of (16.7), choose
$$
\theta=9/5,\qquad \sigma_0=67/100,\qquad
\sigma_1=84/125,\qquad \sigma_2=501/500 .
$$
Then $11/6-\theta=1/30$, $\theta-8\sigma_1/3=1/125$ and $\sigma_0-2\sigma_2/3=1/500$. The propagated envelope absorbs the weight ratio with residual exponent $1/4-2/32=3/16$ on squares. In (16.13), $h\le(1+j)^{-1}$ controls $(1+l)h$ through $\sigma_2j$. For these $l$ the coarse mass beyond $\sigma_0j$ costs at most $C2^{-j/1000}X$ in the example. The weighted maximum $Y$ satisfies $Y\lesssim R_j(v)^2(1+Y)$, and beyond $\sigma_2j$ the final weight gives a summable tail bounded by $CR_j(v)^2(1+j)2^{-(\sigma_2-1)j/16}$. The resulting strict improvement uses (12.13) under temporary smooth bounds only. The two comparisons can now be repeated since the data paths are convex in $R_j$ and the terminal perturbations are smooth at fixed $j$. The first comparison works at a larger radius than the one needed for terminal tests. Physical durations at most $h_j$ fit since $n_p\le1$.

### §17

Restriction in (17.2) is contractive by the minimizing constant and the inclusion of the test classes. Its scale power is $\rho^{5/2}$, from an extra $\rho$ for the primitive and the three-dimensional $L^2$ factor. The reflection coefficients $(-10,40,-45,16)$ give sums $1,1,1,1$ against $(-i)^k$ for $k=-1,0,1,2$. In particular the reflected test for the velocity has boundary factor $1-10+20-15+4=0$, which is necessary for the local dual bound. The nonnegative moments match the value and first two normal derivatives. The third derivatives of the seam correction cost $O(1)$ on a layer of vanishing volume for fixed smooth data. This suffices for $H^2$ convergence of the extended slope and for compatible smooth launches, with no uniform lower bound on collar width. Extension at order two in (17.6) leaves a gain $2^{-(l-k)/3}$ when $l>k$. The trace weight costs at most $\sqrt{1+|l-k|}2^{|l-k|/32}$, still summable.

The centered spatial cutoff in (17.9) gains $R^{b-3/2}$ after dilation. For frequencies below one, the subtraction pays one power $|\xi|$, with square-integrable factor $|\xi|^{1-b}$ in dimension three. At high frequency the $H^b$ bound controls evaluation since $b>3/2$. This uses only a fixed local cutoff of each slope on compact cylinders and the local continuity from Lemma 3. In particular $R$ can be chosen for the pair, independently of $j$. On the initial segment $D(a)\le2^{-\theta j}$ the middle weight of the extended **difference** is controlled by (17.13), while the two other weights use smoothing and the extension bounds. Thus the competitor itself need have neither a global negative norm nor an endpoint trace weight.

For (17.14), fix the smooth launch at $a$. Its extension agrees on a ball with some outer collar. For signed $h$ sufficiently small that collar also contains the larger ball needed if $h<0$. The derivative there of $A(a+h)-U^a(\epsilon(a+h))$ at zero is $\epsilon f_j(a)$, since both traces and all their spatial derivatives agree there. Its spatial rows vanish. Use the global negative norm only on this derivative, and the local $L^2$ norm for the remainder. Smooth restart and (17.7) estimate the change at the common target, including one-sided changes at the ends. The continuous distance to the starting target minus $(C2^{-11j/6}+\delta)(a-a_-)$ has negative upper right derivative everywhere before the last point. If its final value were positive a minimum would occur earlier, a contradiction. This gives one comparison factor per interval, even with nonuniform collars and remainders. With $a_*\log_2 C_4<11/6-\theta$, the power in (17.16) after division by $2^{-\theta j}$ is strictly negative. A first contact, including at the last face, is impossible for large $j$. Restricting to a fixed smaller ball before passing to the limit recovers equality. Compactness and finitely many time steps then give the full physical cone for either sign. The argument uses the strict order only on the reference graph.

### §18

The two estimates in (18.3) have different uses. The centered subtraction gives $R^{r-3/2}\|G\|_{\dot H^r}$ for every individual perturbation. For square summation (18.4) follows first on each input block by overlap and an even derivative of order $d>b$ before output projection. The kernel on $j-l$ then has decay $d-b$ above and $b$ below. Local Sobolev embedding with $b>3/2$ handles the point samples in $\ell_i^2$. For the height cutoff term $H_i\partial_y\chi_*$, integration from the center handles its value, and the largest positive derivative needed on the slope is $\lceil b\rceil-1\le b$. These bounds also hold on differences since centering is linear on the unnormalized data.

I get $t=n_{p_i}\sigma$ and $F_{i,1}=(f_{i,1}-\beta_{p_i}\cdot\partial_y f_{i,0})\circ D_{p_i}^{-1}/n_{p_i}$. In the weak equation the test gradient contributes $R^{-1}C_{p_i}^T$ and $d\tau\,dz$ contributes $R^4/\det C_{p_i}$. Thus the constant factors in (18.8) are consistent with the flux in §14. Choosing $R_*$ by the first bound in (18.3) gives $e_i\le c\Delta^{3/4}$, independent of all orders above $r$. The shifted spatial maps do not mix times. Agreement on overlaps follows from (17.1) with a ball whose radius strictly exceeds the elapsed time. At $|\tau|=R/2$ the region of agreement has radius $3R/2$ and the partition support has radius at most $5R/4$. This also establishes the margin $3q_0/4$ and allows comparison to arbitrary competitors on compact cones.

In (18.10) the prefactor is $R^{1/p_t+3/p_x-b}$ with shift $k$ for $R=2^{-k}$. The bounded overlap occurs before projection. On the two slope arrays the factors are $R^{3/2-b}$ and $R^{-1}R^{3/2-(b-1)}=R^{3/2-b}$. The time derivative in (18.11) includes the spatial shear. In (18.12) the derivative of the partition disappears only for the full sum by agreement. In the observation with $b=1/2$ the scaling prefactor is one. The planes contribute $(|K|/R)|p_i|^2$, and
$$
n_{p_i}^{-1}\mathcal I(q^{(i)},n_{p_i}K/R)
\lesssim (|K|/R)^\rho e_i^2
$$
by the lower bound on $n_{p_i}$ and $\Delta^{-3}e_i^4\le c^4$. Since $2r-3=\rho$, the resulting power after (18.3) is exactly $|K|^\rho$. The height is recovered globally by time integration in the ball and spatial inversion elsewhere. At $R=R_*$ one has $D_b\lesssim_{M,q_0,r,b}\|G\|_{H^b}$, and $\|G\|_{H^r}\le\|G\|_{H^a}$. This gives (1.5) for both indices and the common time $T_*=R_*/2$ with the stated dependencies.

### §19

Equation (19.2) fixes the planes of the limiting data by adding a compactly supported velocity and the spatial gradient of a cutoff affine height. The added traces converge in $\ell_i^2 H^a$ by (18.3) on differences. The threshold slack is chosen at the lower order. Section 17 identifies the fixed-plane solutions with the original ones on the supports, including the two faces since $15R/8-R/2=11R/8>5R/4$. Convergence at each cell plus uniform small square tails gives (19.3). Synthesis at orders $a,a-1,1/2$ and the initial height ball give (19.1). For strong time norms, the uniform Sobolev norms are dominated by $X$ and the velocity difference is the time derivative of the height difference.

For higher persistence when $a<7/4$, the original order $r$ must remain fixed. In (19.5) the smooth approximants are bounded at $b$ by (14.18) with $k=\lfloor b\rfloor+1$, and (14.21) supplies the high tail. The derivative tail uses the proof of (15.7) with both exponents $k+1-b,b-1$ strictly positive. Lower-order convergence handles every finite set of blocks. This argument applies after fixing each cell, with uniform constants for the higher bound. Equations (18.3) and (18.10) give the global bound and continuity in (19.4). The construction makes no new smallness assumption at order $\min(b,7/4)$.

For the flow, the same ambient time derivative is prescribed when restarting toward either face. Agreement on compact cones gives uniqueness on overlaps by taking the base radius larger than the elapsed time. A finite mesh with strict lower-order and margin slack transfers (19.1) to any compact subinterval of the open maximal interval, and the same mesh propagates (19.4). Sobolev inclusion gives the reverse inclusion of maximal intervals. The identity (19.6) follows by translating and translating back. If (1.6) failed, a sequence of states approaching a finite endpoint would have uniformly bounded slopes in $H^r$ and a fixed positive margin. Every such state still has its own finite full data norm. Applying §18 at these states gives one common positive extension time, contradicting (19.6) at the right or the left endpoint. This proves the limit in (1.6), including the case where a higher norm could have grown along the sequence.

## Additional attempts to break the estimates

- For an annular slope of the size $\epsilon\lambda^{3/2-r}f(\lambda x)$ with fixed unit-scale profile, its homogeneous $H^r$ norm is of order $\epsilon$. If it stays at that size for a duration $\lambda^{-1}$, its contribution to the mass is of order $\epsilon^2\lambda^{3-2r}$. This saturates the length factor $d^\rho$ in (12.2) at $d=\lambda^{-1}$. The calculation tests the scaling of the estimate. It does not presume such a spacetime profile solves the equation.
- For many bursts on disjoint time sets, the source of a general one-form can concentrate in a small fraction of the cell cover. The estimate in (11.18) partitions by its actual integral, and (12.4) does the same for the three positive optical costs. Counting by length alone would miss such concentrations. The two uses of a common observation set in (10.7) and (12.8) keep the separate block suprema intact.
- A primitive with a large nearly constant part gives no smallness in the height ball from centering the slopes. The physical construction never estimates that part by slope energy alone. The constant used for duality in §14 is removed only on a gradient difference with finite homogeneous negative norm.
- The exact plane and null profile computations above test the identities locally. The short existence statement in §16 uses an additional trace norm. The uniqueness conclusion in §17 is the comparison with one strict-order graph, as required in Theorem 1.

## Disposition and scope of checks

**Supported under the stated inputs.** I found no unsupported inference in the chain from (1.4) to (1.5), existence on the common slab, uniqueness in the specified competitor class, continuous dependence, higher persistence and (1.6). I found no sign, measure, summation, face or notation mismatch that changes a conclusion. I would reopen the comparison if (17.14) were used without the outer collar for a negative time increment, or if the $\dot H^{-1}$ estimate were applied directly to the restricted velocity extended by zero. The text explicitly supplies the collar and the vanishing-trace reflection. There is no remaining mathematical repair I can substantiate for this version. This is an independent internal opinion, with no project status change.

I matched the input order and the raw hashes above. A scan of the assembled source found no duplicate label or undefined reference among the explicit reference commands. The seven bibliography keys are cited in the contextual part of §1. I did not check the external publications, historical descriptions, novelty, printed layout, TeX build or repository checks. I did not attempt an unrestricted $s=8/3$ result. My checks are analytic derivations and targeted stress tests, with arithmetic checks of the six Hölder choices, reflection moments and example window gaps. They do not constitute formal verification or external review.
