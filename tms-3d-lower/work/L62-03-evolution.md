# L62-03 · Evolution and comparison at equality

28 December 2026 · [L62](L62.md) · [G-16, task 3](M0.G-16-audit.md) through two constructed solutions

The [integrated section](../endpoint/sections/evolution.tex) has raw SHA-256
`75127DA609336D22DD19F0FF31E4AAB2CF582E64C73BD07D077211EDE4B51AF2`.
This is a derivation and author check. Fresh review of the joined article is pending. The only paper used here is the [strict companion](../publication/main.tex), research draft of 27 December 2026, denoted by I. I checked the printed locators against [edition 18](../review/2026-12-27-publication-18.html).

## 1. Claim and boundary

Take the spatial projections, chart and bootstrap of [§2](../endpoint/sections/inputs.tex), $r=5/3$ and a compatible real perturbation trace $v=(F_1,\partial_x F_0)$. The two endpoint inputs on an **existing smooth exact** graph are the propagation of §2 with unit weight and $\omega_l=2^{-|l-j|/4}$, and the following estimate of §7 from the same face, for every closed positive length $K\subseteq J$, $h=|K|$, $0<|J|\le1$,
$$
 X_j(q,K)\lesssim c_j(K)^2(h^{1/3}+x_K)\quad(j\ge1),\qquad
 x_K\lesssim h^{1/3}e_{\rm in}^2.
$$
Here $x_J\le1$, $E=\sup_J\|q\|_{H^r}$ is sufficiently small, $Q\ge Q_p/2$, $|p|\le A_1$, $Q_p\ge q_1$. These are hypotheses on the proof of §8. Their prior analytic proofs are outside this check. I take no consequence of I, Propositions 29, 32, 36, 39, 40 or 41 whose data hypothesis requires a positive gap.

Under these inputs I find no missing implication through `ev:plane`. The uniform conclusions on $[-1,1]$ concern exact smooth solutions and their strong limits. The classical cutoff time, the preliminary increment bound and the Gronwall factor for agreement can depend on high norms. The last two must disappear before taking rough limits. Comparison at arbitrary launch times is for the constructed solutions. Identification with all local competitors requires the next section.

## 2. Local regularization

I, §13.3, Lemma 35, (13.14)–(13.21) is independent of a Sobolev gap. In $(t,x)=C_pX$, with $\partial_t=nT+\beta_{\rm sh}$, the mixed curls and harmonic trace give the solved matrix $A^i$ in §8. Then
$$
 \mathsf M A^i=
 \begin{pmatrix}2H^{0i}&H^{ij}\\H^{li}&0\end{pmatrix},
 \qquad \mathsf M=\operatorname{diag}(-H^{00},(H^{lj})).
$$
The shift stays in the first entry. Since $H_0=m^{-1}$ in the chart there is a uniform ball $|q|\le\eta$ with $\tfrac12 I_4\le\mathsf M\le2I_4$. A physical plane could have $1-p_0^2<0$, so the untransformed spatial inverse block need not be positive.

For $J_\Lambda=\chi(-i\partial_x/\Lambda)$ solve the regularized slope system
$$
 \partial_t V=J_\Lambda(A^i(V)\partial_i J_\Lambda V),
 \qquad V(0)=J_\Lambda v.
$$
The real even symbol is self-adjoint. The range has Fourier support $|\xi|\le2\Lambda$, and subtraction on the closed subspace with that support gives a local $L^2$ Lipschitz constant $C\Lambda(1+\Lambda^{3/2}\|V\|_2)$ on a bounded ball, by Bernstein. With $M_3=\|v\|_{H^3}$ the Fourier tail gives $\|(1-J_\Lambda)v\|_\infty\lesssim\Lambda^{-3/2}M_3$. Take $\Lambda$ large to enter $|V|\le5\eta/8$ for $\|v\|_\infty\le\eta/2$.

Write $w=\partial_x^\alpha V$, $b=|\alpha|$, $U=\|\partial_xV\|_\infty$, $J'=J_\Lambda$. Differentiating $\int w^T\mathsf M w\,dx$ gives the two terms in $\partial_t\mathsf M$ and $-\partial_i(\mathsf M A^i)$ in I (13.18) and
$$
 2\langle[J',\mathsf M]w,A^i\partial_iJ'w\rangle
 +2\bigg\langle J'(\mathsf M w),
 \sum_{0<\beta\le\alpha}{\alpha\choose\beta}
 (\partial^\beta A^i)\partial^{\alpha-\beta}\partial_iJ'V\bigg\rangle .
$$
The first kernel moment gives $C\Lambda^{-1}U$ even through the transition band, cancelling $\Lambda$. For $b>1$ apply I (13.17) to the two gradients with fractions $(|\beta|-1)/(b-1)$ and $(b-|\beta|)/(b-1)$. They sum to one, so the sum costs $C_b U\|\partial^b V\|_2$ in $L^2$ by the coefficient chain rule. For $b=1$ take the coefficient derivative in $L^\infty$. For $b=0$ this sum is empty. Since $\|\partial_t V\|_\infty\lesssim U$, the growth rate is $C_b U$. Use $U\lesssim\|V\|_{H^3}$, first choose a large bound $K M_3$ for the $H^3$ norm, then choose $c$ small in $|t|\le c/(1+M_3)$. This improves both that bound and $|V|\le7\eta/8$ and propagates every fixed higher norm of this datum.

The mixed defect is $(J'^2-1)\partial_i V_{\rm t}$. Directly
$$
 \partial_t V-A^i(V)\partial_i V
  =(J'-1)(A^i(V)\partial_iJ'V)+A^i(V)\partial_i(J'-1)V
$$
costs $C\Lambda^{-1}(1+M_3)M_3$ in $C L^2$ by one extra derivative. Subtraction and the unregularized symmetric energy give the Cauchy property in $C L^2$, since the two Lipschitz integrals are bounded here. Interpolation with the fixed smooth bounds removes both cutoffs in every finite order. The exact solved equation now gives all time derivatives and the mixed identities. Integrate the height from $F_0$. The same difference energy without errors proves smooth uniqueness on overlaps by continuity up to the coefficient boundary. Replacing $U$ by $B^2$ directly in the regularized energy has no justification.

## 3. Connection, integer comparison and continuation

For each coordinate derivative put $v'=s_j=\mathsf S_j q$, $v_-=s_{j-1}$, $w=q_j$ and $R_j=I-U_{v'}\otimes w$. With $Y_j=R_jY_{j-1}$ and $K'_j=\partial Y_j+(U_{v'}\otimes\partial v')Y_j$, I (2.16) follows by using $\partial U_{v'}+(\partial v')(U_{v'})U_{v'}=a_{v'}^2 H_{v'}\partial v'$ and $U_{v'}-R_j U_{v_-}=a_{v_-}^2H_{v'}w$. The term with $\partial w$ cancels and
$$
 K'_j-R_j K'_{j-1}
 =\big(a_{v_-}^2H_{v'}w\otimes\partial v_-
       -a_{v'}^2H_{v'}\partial v'\otimes w\big)Y_{j-1}.
$$
For $\partial_t s_j$ use $\mathsf S_j(A^i(q)\partial_i q)$. At $l>j$ move $\partial_i$ to the outer kernel and to the coefficient. Both the differentiated $L^1$ kernel and the undifferentiated $L^{3/2}$ kernel against $\|\partial A^i(q)\|_3$ cost $O(\mu_j)$, including $j=0$. At $l\le j$ use $O(\mu_l)$. Here $\|\partial_x q\|_3+\sum_l d_l\lesssim E$ by the weight $\mu_l^{-1/6}$. Thus $\|\partial s_j\|_\infty\lesssim\Lambda_j$. Products are bounded by $\exp(C\sum d_l)$ and the Gram derivative is linear in $K'_j$ by metric compatibility. With $y_l=\mu_l^{1/2}d_l$, the whole connection costs
$$
 \sum_j d_j\Lambda_j
 =\sum_{j,l}2^{-|j-l|/2}y_jy_l\lesssim B^2 .
$$
The stress of the multiplier $e_0$ contracts only the symmetric part of $\mathbf D e_0$. The curl below needs every $\mathbf D_\mu e_a$, including the skew and time entries.

For I, Proposition 33 and Lemma 34, let $V_h=\mathbf D^{h-1}\Theta$, $W=V_{d-1}$, $G_{A,\nu}=(\mathbf D_\nu W)(e_A)$ for all ordered $d$-tuples. With the KRS slot order define $(\mathcal R_{\mu\alpha}Z)_I=-\sum_b\mathbf R^\rho{}_{i_b\mu\alpha}Z_{I[b\mapsto\rho]}$. Contracting Codazzi gives $\square_{\mathbf g}\Theta=-(\Theta_{\mu\nu}\Theta^{\mu\nu})\Theta$. In the contraction the first slot contributes $-\Theta H\Theta H\Theta$ and the second cancels that cube. The commutator is
$$
 ([\square_{\mathbf g},\mathbf D]Z)_{\alpha I}=
 H^{\mu\nu}\big((\mathcal R_{\mu\alpha}\mathbf D Z)_{\nu I}
                 +(\mathbf D_\mu(\mathcal R Z))_{\nu\alpha I}\big).
$$
The $\nu$ action is $+\mathbf{Ric}^\rho{}_\alpha\mathbf D_\rho Z_I$ with $\mathbf{Ric}=-\Theta H\Theta$. The second term differentiates both curvature and field. The curl has $(\mathcal R_{\mu\nu}W)(e_A)+(\mathbf D_\nu W)(\mathbf D_\mu e_A)-(\mathbf D_\mu W)(\mathbf D_\nu e_A)$, the divergence $(\square_{\mathbf g}W)(e_A)+(\mathbf D^\nu W)(\mathbf D_\nu e_A)$. Gauss leaves $C_d B^2|G|$ and triples $V_i V_l V_k$, $i+l+k=d+1$, each index positive.

Eliminate temporal entries by $\partial_t\partial_x^a q=\partial_x^a(A^i(q)\partial_i q)$. Each product has bounded smooth coefficient and positive spatial derivative orders of the stated total. Write $D_d'=\|q\|_{\dot H^d}$ and use homogeneous annuli, with $\dot q_l=\dot P_l(q_0+q_1)$ at $l\le0$. Thus $\sum_l\|\dot q_l\|_\infty\lesssim E$ and $\sum_l\dot y_l^2\lesssim B^2$, $\dot y_l=2^{l/2}\|\dot q_l\|_\infty$. At the three highest input indices $a\ge b\ge c$, retain $2^{(d-1)a+b+c}$, use $L^2$ at $a$ and $L^\infty$ elsewhere. The total over all outputs, including every low return, is bounded by
$$
 C_d D_d'\sum_{a\in\mathbb Z}
       \left(\sum_{b\le a}2^{-(a-b)/2}\dot y_b\right)^2
 \lesssim_d D_d' B^2 .
$$
For total order $h$ with at least two factors the corresponding cost is $C_h D_h' E$ by retaining $2^{b-a}$ and summing $a\ge b$ first. This gives $\|V_h\|_2\lesssim_h D_h'$. On the rows with the first $d$ indices spatial the linear term is $a_q\partial_x^d q$. Consequently for just $d=3,5$ one can independently reverse the comparison by reducing the threshold for these two fixed orders.

The order-independent argument in I (13.12)–(13.13) also works. Bernstein gives $\|\partial_x q\|_{10/3}\lesssim\sum_{l\ge0}\mu_l^{8/5}\|q_l\|_2\lesssim E$, with $1/15$ to spare. This and $L^2$ bound $\sup_x\int|\partial_xq(y)||x-y|^{-2}dy$ by splitting at one, since $20/7<3$. Normalize $D_d'=1$ by spatial dilation if nonzero, retaining this invariant bound and $\dot H^{3/2}$. The homogeneous upper comparisons scale unchanged. From each point at least half the directions have bounded integrated connection along the ray. Integrating the differential inequality $|\partial_\omega V_h|\lesssim_d |V_{h+1}|+|\partial_x q||V_h|$ backwards and averaging over such directions and lengths in $[R,2R]$ gives kernels $R^{-3}$ and $|x|^{-2}$ on $B_{2R}$. For $p_h=2d/h$, $Y_h=\|V_h\|_{p_h}$ and $z_1=3$, $z_{h\ge2}=2$, the first term uses $\|V_h\|_{z_h}\lesssim_d1$ by interpolation or the solved rows. The second kernel has reciprocal exponent $1-1/(2d)>2/3$. Hence
$$
 Y_h\lesssim_d R^{-3(1/z_h-1/p_h)}+R^{1-3/(2d)}Y_{h+1}
 \qquad(1\le h<d).
$$
Optimizing expresses each $Y_h$ as bounded by a constant times a positive power of $Y_d$. Expanding $\partial_x^d q$ from $\partial_iq_\nu=a_q^{-1}(V_1)_{i\nu}$ gives products of total order $d$, so Hölder forces $Y_d\gtrsim_d1$. Undo dilation. The zero case follows from $q\in L^2$.

For each column $S=G\otimes G-\mathbf g H(G,G)/2$, $\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$, the face is $\varrho\mathfrak j^0dx=S(T,e_0)d\mu_g\simeq|G|^2dx$. The divergence is
$$
 -(\mathbf D^\alpha G_\alpha)G(e_0)
 -G^\alpha e_0^\beta(dG)_{\alpha\beta}
 -S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta .
$$
Spatial exhaustion and the preceding sum give energy growth $C_d B^2$. Apply in both directions. Unit-weight propagation and §7 improve $E\le\varepsilon$ to $\varepsilon/2$ and $x_J\le1$ to $1/4$ on each prefix by the choice in `ev:prefix`. Sobolev gives $\|q\|_\infty\le\eta/4$, $Q\ge3Q_p/4$ throughout the bootstrap. The running quantities are continuous since $H^3$ continuity controls the series for $B^2$. The restored $H^3$ bound now gives a classical time uniform over slices for this datum. Restart nearer the putative maximal end than half this time. Neither the cutoff equation nor a lower bound on that classical time uniform over all smooth approximants is needed on the common slab.

## 4. Forced Jacobi energy

The density is $\varrho=\sqrt{Q/Q_p}$, so $\varrho a_q=Q_p^{-1/2}$. Differentiation of $\mathcal P(q)=C_pa_q m^{-1}P$ gives $a_qH$. Since the upward normal has final component $a_q$ and $\square_{\mathbf g}\nu=-\mathcal V_q\nu$ by Codazzi, with $\mathcal V_q=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ signed, we have
$$
 \mathcal L_q w=\partial_\alpha(a_qH^{\alpha\beta}\partial_\beta w)
 =a_q\square_{\mathbf g}w+2H(da_q,dw)
 =(\square_{\mathbf g}+\mathcal V_q)(a_q(w-c)).
$$
The cross term follows also by differentiating $\varrho H$ in the scalar divergence. There is no volume factor on the forcing in this convention. With $dw(0)\in L^2$, invert $\partial_x w(0)$ on $1/M<|\xi|<M$. The primitives converge in $L^6$ by homogeneous Sobolev, giving $w(0)-c$. For our increments $dw\in C L^2$ already, so $w(t)-w(0)\in H^1$. The same constant works on every slice. The conversion $\|dZ\|_2\simeq\|dw\|_2$, $Z=a_q(w-c)$, follows in both directions since $\|d(a_q^{\pm1})\|_3\lesssim(|p|+E)E$ by the full solved rows. This avoids a preliminary global existence assertion for forced waves. For a fixed smooth pair $\Theta\in L^\infty L^6$, hence the potential times $Z$ is initially known finite in $L^1 L^2$.

I, Lemmas 37–38 require (2.10) and $x_K\le1$. Their finite exponent input is I, Proposition 26 and Lemmas 30–31 on this same graph. Here is a separate count for those exponents. For $\lambda=2^j\ge2$, $h=|K|\le1$, use $M$ dyadic comparable to $\min(\lambda,\lambda^{2/3}h^{-1/3})$, $M\le\lambda$. Let $\mathcal J=M^{-1}\int(\sum_l\min(M,\mu_l)d_l)^2dt\lesssim x$ by Cauchy. Cut at fixed small increments of
$$
 x+M^2|\,\cdot\,|/\lambda+(\lambda/M)\mathcal J .
$$
The last two terms multiply to the squared deformation, and $M(1+M|\,\cdot\,|)/\lambda\le2$ on each piece. Thus (11.1) holds with uniformly small $E$ and the thresholds for the finite list chosen first. There are $O(1+(\lambda h)^{1/3})$ pieces, also for $\lambda h\le1$ by clipping. Proposition 26 estimates both signs together for a spatial **output** projection of the full one-form with both sources, or of the graph array including $\Theta$. For $a=1/p_t<1/2$, $1/p_x=1/2-a$ sum $p_t$ powers over disjoint interiors, keeping the full $K$ cost in each term. The count $N$ gives
$$
 \lambda^{2a}\min(N,\lambda h)^a
 \lesssim W_j(a,h)=\mu_j^{7a/3}h^{a/3}\min(1,(\mu_jh)^{2a/3}).
$$
The remaining factors for $P_j\Theta,P_j Z$ are $\mu_j^{-2/3}c_j(K)$ and $\mu_j^{-1}\mathcal E_K(dZ)$ respectively, $\mathcal E_K(dZ)=\sup_K\|dZ\|_2+\|\square_{\mathbf g}Z\|_{L^1_K L^2}$. For the second invert only the annular spatial gradient, with smooth enlarged support. At $j=0$ use Bernstein on $\Theta$ and $L^6$ Sobolev followed by the ball convolution on $Z$, since $a_Z\ge11/28>1/3$. The time factor is $h^a$.

At the time reciprocals $(8,8,12)/28$ the frequency powers vanish. Moving $1/28$ from largest to smallest produces decay $2^{-(\max-\min)/12}$. Let $k_j=2^{-|j|/24}$. The sum over all three indices is bounded by $h^{1/3}\|k*c(K)\|_{\ell^2}^2\mathcal E_K(dZ)$, including ties and all low outputs. Spatial reciprocals sum to $1/2$, time reciprocals to one. This is an absolute product sum, identified by simultaneous partial sums converging on each slice in $L^6$ for each factor. Bound the $H$ coefficients after multiplication. Writing $A=\sup_K\|dZ\|_2$, $P_Z=\||\Theta|^2 Z\|_{L^1_K L^2}$ and $F_*=\|\mathcal L_qw\|_{L^1_K L^2}$, I (3.2) and the product give
$$
 A\lesssim\|dZ(0)\|_2+F_*+P_Z,\qquad
 P_Z\lesssim h^{1/3} e_{\rm in}^2(A+F_*+P_Z)
$$
on a half interval from zero. Absorb twice. These bounds carry no logarithmic trace and require no standalone estimate on the potential.

## 5. Increments and tails

Only the argument of I §14.3 is transferred. Exact solutions along a segment exist by §8.1. For $\zeta=dw=q_{\theta+\delta}-q_\theta$, the order five bound controls $W^{3,\infty}$ uniformly along that fixed segment. For $|\alpha|\le2$ every term in $[\partial^\alpha,A^i(q)]\partial_i\zeta$ puts at least one derivative on the coefficient. The other term in the equation has the averaged differential of $A^i$ times $\partial_i q_{\theta+\delta}$ as a coefficient on $\zeta$, requiring at most three derivatives. Symmetric energy followed by the equation gives $\|\zeta\|_{C H^2}+\|\partial_t\zeta\|_{C L^2}\le C_{\rm pair}\delta$. For $R(q,\zeta)=\mathcal P(q+\zeta)-\mathcal P(q)-a_qH\zeta$, differentiation in the two arguments costs $O(|\zeta|^2)$ and $O(|\zeta|)$ respectively. In particular $\partial_t R^0$ contains the time derivative of the velocity. Thus $\mathcal L_qw=-\partial_\alpha R^\alpha$ costs $C_{\rm pair}\delta^2$ in $L^1 L^2$. The uniform Jacobi estimate leaves $C_{\rm pair}/M$ after summing $M$ steps of size $1/M$. Pass to the limit at fixed endpoints before any other limit.

The gaps in I (4.14) are $1/3,2/3$ at unit weight and $1/12,5/12$ at $\omega_l=2^{-|l-j|/4}$. Use I (6.3) with the latter exponents directly. Formula (6.31) alone has exponent $1/8$. The $c_j$ convolution after dividing by $\omega_l$ retains exactly those two positive gaps. This proves the input kernel $2^{-|j-l|/2}$ after squaring. For any crossing interval $|K_-|^{1/3}+|K_+|^{1/3}\le2^{2/3}|K|^{1/3}$. This handles separate suprema including arbitrarily short intervals. At fixed output the difference satisfies $|K|^{-1/3}X_j([q],K)\lesssim\mu_j^4|K|^{2/3}\|[v]\|_2^2$. The uniform high tail for an $H^r$-Cauchy family follows by splitting at half the output threshold. The solved velocity gives convergence in $C L^2$ of the time row from $C H^r$ convergence and bounded $\partial_x q$ in $C L^2$. Use the same high tail for $X_{r-1}$. The passage preserves both curls and the subtracted flux. A real even contractive common multiplier respects the closed data ball even if $\chi$ overshoots. Integrate $P_0F$ on the ball and invert $\partial_x$ only on the other blocks.

Uniformity of the tails on an entire bounded ball would fail. At the horizontal plane take zero height and velocity $\epsilon\lambda^{-1/6}\psi(\lambda x)$ with a real Schwartz annular profile having nonzero matching projection at zero. Its $H^r$ norm is comparable to $\epsilon$. Bernstein and the time row give $\|\partial_t P_j q\|_\infty\lesssim\epsilon\lambda^{5/6}$, so the normalized observation at $j$ on a sufficiently short fixed multiple of $\lambda^{-1}$ stays $\gtrsim\epsilon^2$.

## 6. Physical faces and failure tests

In the chart at $\sigma$ the physical derivative is $n_p\partial_t+(D_p\beta_p)\cdot\partial_x$. Since $dx=(\det D_p)dz$ and $\xi_z=D_p^T\xi_x$, the changes of slope in both directions cost $D$ on $L^2,H^r,H^{r-1}$ including the ball. On $Q_p\ge q_1/2$ one has $\sqrt{q_1/(2(1+A_1^2))}\le n_p\le1$. With $c_*=c_G/D$, $C_0=C_{\rm emb}D^2 C_E$, require $C_0c_B\le\min(c_*/2,\sqrt{2q_1}/4)$ using the enlarged family. This puts every comparison face inside the physical reserve.

For two classical graphs $P^i=d_X\phi^i$, $H_i=(m+P^i\otimes P^i)^{-1}$ the inverse difference is $H_0(d_XW\otimes P^1+P^0\otimes d_XW)H_1$. Thus the wave source costs $C|d_X W||\partial_X P^1|$. In the first metric write $P^0=(v,w')$, $n^2=Q/(1+|w'|^2)$, $\beta=vw'/(1+|w'|^2)$, $a=d\tau+\epsilon\,d|z-z_*|$. For $\omega$ outward, $a_T=a(T)=(1-\epsilon\beta\cdot\omega)/n>0$, $D'=|\nabla |z-z_*||_g$ and $N=-\epsilon\nabla |z-z_*|/D'$,
$$
 a_T^2-(D')^2=(v-\epsilon w'\cdot\omega)^2/Q,\qquad
 a(\mathfrak j)=\tfrac{a_T+D'}4 |(T+N)W|^2
     +\tfrac{a_T-D'}4 |(T-N)W|^2+\tfrac{a_T}2\sum_A |e_AW|^2 .
$$
The outgoing density is $\sqrt Q\,a(\mathfrak j)$ in Euclidean surface measure and elapsed time. The face is $S(T,T)d\mu_g$, with $dV_{\mathbf g}=n\,d\tau\,d\mu_g$. At equality the transversal term vanishes. For $W=f(z_1+\epsilon\tau)$ against the horizontal graph at $\omega=\mathbf e_1$ the stress flux vanishes while $(T-N)W$ can be nonzero. Only exact agreement uses the two Hessian suprema.

For $\delta=|p^1-p^0|\ge\sqrt{2q_1}$ compare volumes using $\delta/2\le |d_X W|\le3\delta/2$. Otherwise the affine segment has $Q_{p_\theta}\ge q_1-\delta^2/4$. Unrestricted interpolation fails for $(2,\pm2,0,0)$ with nontimelike midpoint. At the comparison face interpolate full traces relative to this segment and apply I (15.3) to the difference on the base ball. The mean subtraction pays the radial reflection cutoff by Poincaré with factor $R$. Joining to the true data in a thinner collar of width $\rho<R/4$ costs $o(1)$ at fixed smooth pair and ball, since the height discrepancy vanishes at the seam and is $O(\rho)$ there. No uniform high norm of that extension is available. After fixing it choose $M$ with $\|V\|_{H^r}/M\le c_*/2$. Each comparison is on a single plane, after classical agreement, with the inner mesh already sent to infinity. Sum $M$ increments before taking the collar width to zero. Split durations greater than one into at most $\lceil 2/\inf n_p\rceil$ pieces with the original graphs on reduced balls. Contractive approximation on the two independent planes passes the estimate locally in $C L^2$ through both faces. The second line of `ev:balls` follows by integrating on the fixed final ball. No global $L^2$ difference of distinct affine slopes enters.

## Raw input versions

The endpoint inputs in §1 match the statements of the two propositions at the versions below. The earlier notes are leads and tests. The coordinator handles the joined checks.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [L62](L62.md) | Scope, tasks 1–2 | 87C647C0C1A5 |
| [G-16](M0.G-16-audit.md) | Task 3 | 66B4CD70D3DC |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Curvature slots, frame, lapse | CC6E497A2751 |
| [Shared macros](../../tex/krs.sty) | Frame and theorem environments | 96D39B73944D |
| [Companion inputs](../endpoint/sections/inputs.tex) | §2 bootstrap, propagation, frame at time of writing | 0CCCDFEEE2F2 |
| [Companion mass](../endpoint/sections/observation.tex) | §7 final proposition at time of writing | 1032D1E4A57D |
| [G-05](M0.G-05-optics.md) | §1 hypotheses | 2BF796B1A8E4 |
| [G-05b](M0.G-05b-comparison.md) | §§1–4 | C34BF5833B0D |
| [G-05e](M0.G-05e-flow.md) | §§1–4, (3) | 6709BC595371 |
| [G-09](M0.G-09-planes.md) | §§1–5, (1)–(8) | 74EAC976CDEC |
| [G-09e](M0.G-09e-cones.md) | §§1–2, constants | BB191F69AD3D |
| [G-13e](M0.G-13e-physical.md) | §§1–2, assembly requirements | BB3690BC4552 |
| [G-14f](M0.G-14f-chain.md) | §§5–6 and scope | A7B9ED0EF82A |
| [I](../publication/main.tex) | Inclusion order and date | 49AAF1492E3A |
| [I, edition 18](../review/2026-12-27-publication-18.html) | Printed numbering | F2B72932F2A1 |
| [Geometry](../publication/sections/geometry.tex) | I (2.1)–(2.16) | 13622645D624 |
| [Energy](../publication/sections/energy.tex) | I (3.1)–(3.7) | 64824FCC7B06 |
| [Sources](../publication/sections/sources.tex) | I (4.6), (4.11), (4.14)–(4.15) | F56409F9D2C0 |
| [Propagation](../publication/sections/propagation.tex) | I (6.1)–(6.3), (6.31) | 45392886B548 |
| [Transfer](../publication/sections/transfer.tex) | I Proposition 26 and ball | 81FD964BEF0F |
| [Counting](../publication/sections/counting.tex) | I (12.3)–(12.10) | E258BF827390 |
| [Smooth](../publication/sections/smooth.tex) | I Proposition 33 and Lemmas 34–35 | 98B7E6FD008C |
| [Comparison](../publication/sections/comparison.tex) | I Lemmas 37–38 and (14.10)–(14.13) | 19407752ACB0 |
| [Completion](../publication/sections/completion.tex) | I (15.2)–(15.3) and density argument | 61C5D5860187 |
