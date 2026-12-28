# L53-04 · One-graph forcing and comparison on one plane

27 December 2026 · [Card](L53.md) · [Paper §14](../publication/sections/comparison.tex) · [Offline edition 12](../review/2026-12-27-publication-12.html)
· [Product](L53-01-product.md) · [Path](L53-02-path.md) · [Independent paper review](L53-03-article.md)

**Verdict.** Accept Propositions 36 and 39 and Lemmas 37 and 38 under the stated inputs. The paper-only review found no missing step in §14. Its clarification of §1 has been applied and checked independently in the addendum. For a smooth variation through exact solutions, differentiation gives the homogeneous Jacobi equation. A general deformation need not satisfy it, as $Z=t^2g(x)$ already shows on a horizontal plane. The introduction now explicitly retains the source on finite increments.

## Scope and calculation

Use the original slices $y=(t,x)=C_pX$ with $|p|\le A_1$, $Q_p\ge q_1>0$, $P(q)=p+C_p^Tq$, $q=dF$, $H=\mathbf g^{-1}$ and $a_q=Q(P(q))^{-1/2}$. Norms use $dt,dx$ and positive component lengths. Work first on an exact smooth graph with $q\in C(J,H^\infty)$, $0<|J|\le1$, $5/3\le r=1+\gamma\le7/4$, $E=\sup_J\|q\|_{H^r}$ small. For any closed interval $K\subseteq J$, $h=|K|>0$, $\mathcal I(q,K)\le1$ and any $s_0\in K$, the paper gives
$$
 \sup_K\|dv\|_2\lesssim\|dv(s_0)\|_2+
 \|\partial_\alpha(a_q H^{\alpha\beta}\partial_\beta v)\|_{L^1_K L^2_x}.
$$
Here $v$ is locally $C^2$ through the faces with finite right side. The strong source norm includes the differentiated time component. The only use at $r=5/3$ is on a graph already satisfying the temporary bounds.

For smooth compatible initial data as in (13.1), fix $\Delta=r-5/3>0$ and $\|q_*^i\|_{H^r}\le c\sqrt\Delta$ on the same plane. With $[q]=q^1-q^0$,
$$
 \sup_{[-1,1]}\|[q]\|_Y\lesssim\|[q_*]\|_Y,\qquad
 Y=L^2\ \text{or}\ \dot H^{-1}.
$$
The second estimate assumes only $[q_*]\in\dot H^{-1}$. The single trace block estimate (14.18) holds at every real order $a>-1$, with integer $k>\max(a,0)$. One constant $c$ works for all these orders. For the height keep the initial ball separately. The estimate on the physical slope is for $d_X f$, with the affine slope removed.

## Reconciliation of the derivations

1. Apply §§11–12 on $K$ itself. The gradient of a locally $C^2$ scalar meets the locally $C^1$ requirement with $\mathfrak L(dZ)=(\square_{\mathbf g} Z,0)$. The three time reciprocals all equal to $1/3$ would charge $\mu_i^{7/9-\gamma}$ on a high graph factor. Use instead $(2,2,3)/7$ and transfer $1/28$ from the largest index to the smallest. On a graph factor reserve $(\mu h)^{\gamma-2/3}$ from the short time minimum. The scalar reciprocal stays strictly above $1/3$, so the ball uses $L^6$. The kernel in (14.6) is bounded by $2^{-(|i-j|+|l-j|)/24}$. Use two copies of the same convolution in $j$, with the suprema already inside $c_i(K)$. This agrees with summing first in $j$ in L28. The tied input check in L53-01 §3 has exact graph slope of amplitude $\epsilon_0 h^{\gamma-1/2}$ and a static test of amplitude $h^{-1/2}$, giving cost at least $c'\epsilon_0^2 h^{2\gamma-1}$ for that single triple.
2. In L28 finiteness comes from the normal equation with an augmented density. L53-01 §2 instead starts on the vertical equation, using $\|da_q\|_\infty$ only on the fixed smooth graph in the exhaustion. We use this shorter route with the Fourier representative of L28. With $D\,dx=2S(T,e_0)\,d\mu_g$ and $V$ the spatial current density, $2D\pm V\cdot x/|x|\ge0$ handles either direction. The uniform absorption is on the normal equation for $a_q(v-c_*)$ with a single constant $c_*$. It uses the signed potential, $dV_{\mathbf g}=n\,dt\,d\mu_g=(a_0/a_q)\,dt\,dx$ and $\kappa\lesssim E^2$. No separate bound on the potential alone is needed.
3. For the first increment $z=dv$ on a data segment, (13.20) with the order-two energy gives $\sup_I(\|z\|_{H^2}+\|\partial_t z\|_2)\le C_{\rm pair}\delta$. Only the fixed smooth pair pays for $H^5$. The Taylor remainder after differentiation costs $C_{\rm pair}\delta^2$ in both $L^1_I L^2_x$ and $L^1_I L^{6/5}_x$. The tilt and concentration tests in L29 preclude replacing this by a uniform squared $L^2$ distance. Summing (14.13) first leaves $C_{\rm pair}/N$ at mesh $1/N$. Let $N\to\infty$ at fixed endpoints.
4. L53-02 §§3–4 constructs linear terminal tests and also checks the terminal quotient. We use the latter, since §13 already supplies the nonlinear solution at either face. The momentum $\pi_q(w)=-a_qH^{0\beta}\partial_\beta w$ gives the oriented flux $v\pi_q(w)-w\pi_q(v)$. The approximate test uses a fixed upper step before dividing by the variable step. Its source tends to zero against $v$ before taking any test supremum. This avoids a uniformity assumption on the size of the terminal perturbation. Convert the momentum to the entire slope on each step before summation. The additional linear existence argument of L53-02 is unnecessary.
5. The ratio $\mu_j/\mu_l$ in (14.20) handles all discarded inputs $l>j$, even at $j=0$. Without it the squared upper bound at order zero charges a single high input $l$ times. This is a test of a summation. At order $-1$ the geometric kernel again loses a gap. The separate comparison at that order concerns the supremum outside the norm. The inhomogeneous tails and the mass estimate (14.22) suffice at a fixed positive gap. Preserve $1+\Delta^{-1}$ in the latter.

## First comparison beyond this section

For $W=\phi^1-\phi^0$ on possibly different planes, $d_*=|\tau-\tau_0|<R$, the first missing estimate is
$$
 \|d_X W(\tau)\|_{L^2(B_{R-d_*})}
 \stackrel{?}{\lesssim}\|d_X W(\tau_0)\|_{L^2(B_R)} .
$$
[L54](L54.md) starts with agreement on the physical cone, extension of compatible height data and the quantitative bound. Completion of the smooth map, rough uniqueness, general physical data, global review and native typesetting are outstanding.

## Version record

The project check detected a duplicate subsection label shared by §§4 and 14. The final §14 uses subsec:path-increments in place of subsec:increments. Its mathematical text agrees with the submission. The renderer now rejects a repeated label before writing a preview. The only other change is the wording of the introduction recorded above. [Edition 12](../review/2026-12-27-publication-12.html) has assembled prefix 5EA4A66761F8, 18 TeX files, 3100 formulas, 344 labels and seven references. No external theorem was imported in this section.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Smooth existence](L52-04-result.md) | §13 | 96B5242794EC |
| [Potential](L28-04-result.md) | (1)–(3) | 608F0808D9B4 |
| [Comparison](L29-04-result.md) | (1)–(3), strict case | 731C2C35837B |
| [Product](L53-01-product.md) | (1)–(4) and §3 | 5115DBA935B4 |
| [Path](L53-02-path.md) | (1)–(16) and second increment in §4 | B2ACCB36D5DD |
| [Paper review](L53-03-article.md) | §14 and §1 with both addenda | 3CA4F92B77B7 |
| [Submitted section](../review/2026-12-27-publication-12-submitted/sections/comparison.tex) | (14.1)–(14.22) | 1444B20CD0DA |
| [Final section](../review/2026-12-27-publication-12-final/sections/comparison.tex) | Unique path subsection label | 19407752ACB0 |
| [Final introduction](../review/2026-12-27-publication-12-final/sections/introduction.tex) | Last two paragraphs | 5707F50777AA |
| [Reading copy](../review/2026-12-27-publication-12.html) | Offline MathML | 20434AD93C94 |
