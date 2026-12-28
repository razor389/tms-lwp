# L42-03 · Geometry and time traces

Independent manuscript review, 26 December 2026

## Verdicts and scope

| Text and lines | Verdict |
|---|---|
| [Geometry](../publication/sections/geometry.tex#L13) 13–78, `eq:physical-geometry` through `eq:slices` | Supported, including the shift, orientation, density and uniform plane neighborhood. |
| [Immersion](../publication/sections/geometry.tex#L80) 80–152, `eq:vertical` through `eq:jacobi` | Supported on a closed slope for the connection, on a smooth solution for harmonicity, contracted identities and Jacobi. |
| [Frame](../publication/sections/geometry.tex#L154) 154–354, `prop:frame` | Supported for the entire stated smooth class, including the time slot, both faces, arbitrary high returns, low ball and full connection tail. |
| [Traces](../publication/sections/traces.tex#L7) 7–56, `lem:trace` | Supported with the locally uniform bounds through the included faces. |
| [Cauchy statement](../publication/sections/theorem.tex#L49) 49–92, `thm:flow` | Coherent with these inputs. Proof outside this review. |

I read the two statements and derived the projection and trace laws before reading their proofs. I found no unsupported inference in either proof. The first quantitative issue left for later sections is the uniform bound on
$\mathcal I(q,J)=\int_J B(t)^2\,dt$
needed to exploit the connection estimate along a family of smooth solutions. The assumption on $E$ alone gives no such estimate by spatial summation. The trace lemma gives no strong continuity at the top index. Neither stronger inference is made here.

Only the five manuscript inputs listed below were used for mathematical claims. I used the project instructions and notation for conventions. No earlier proofs, source imports or unpublished estimates enter the review.

## Plane, immersion and signs

In physical coordinates put $d=1+|w'|^2$. The inverse has upper row $(-d,vw'{}^T)/Q$, so $T=n^{-1}(\partial_\tau-vw'\cdot\partial_z/d)$. The spatial determinant is $d$ and $n^2=Q/d$. For a nonzero causal vector $(h^0,h')$, $|h'|^2+P(h)^2\le (h^0)^2$. The speed bound is in the physical coordinates.

At $p$ the mixed column is $D_p^2\beta_p=p_0p'$ and
$-n_p^2+\beta_p^T D_p^2\beta_p=-1+p_0^2$.
The eigenvalues of $D_p$ lie in $[1,\sqrt{1+A_1^2}]$ and $n_p^2\ge q_1/(1+A_1^2)$. These give the uniform inverse and $\det C_p=\sqrt{Q_p}$. For instance $p=(2,2,0,0)$ gives $Q_p=1$, $n_p=1/\sqrt5$, $\beta_p^1=4/5$ even though the normalized plane has zero shift. The time direction of $T$ is unchanged since $dt=n_p\,d\tau$. On the normalized graph $n=n_{\rm physical}/n_p$ and the density relative to $dt\,dx$ is $\sqrt{Q(P)/Q_p}$. Compactness of the plane set and smoothness on $Q>0$ give the common small ball in `eq:coefficients`. On it,
$$
 |\mathbf g_v-m|\lesssim (|p|+|v|)|v|,
 \qquad |U_v|\lesssim |p|+|v|.
$$
The inverse, lapse, shift and density differences from the normalized plane have the first bound by smooth dependence. The chart preserves the time slices throughout.

Write $\mathcal E_v^*=H_v\mathcal E_v^T\bar m$. Then $\mathcal E_v^*\mathcal E_v=I$, $\mathcal E_v^* Z=U_v$ and $\bar m(Z,\nu_v)=a_v$. Resolving $Z$ and reading its height yields both formulas in `eq:vertical`. The derivative of a tangent column is $Z\partial_\alpha v_\beta$. Closedness makes the resulting connection torsion free. The physical flux differential is $a$ times the physical inverse metric. Applying the two constant chart factors gives $a_q H$ with the constant Jacobian canceling in the divergence. This yields $H^{\alpha\beta}\partial_\alpha q_\beta=0$ on an exact graph, so the contraction of the Christoffel symbols vanishes. The two identical mixed entries give the factor two in `eq:solved`.

For the curvature check, the commutator on the intrinsic covector index gives
$$
 -\mathbf R^\lambda{}_{\beta\mu\nu}\mathcal X_\lambda
 =
 (\mathbf D_\mu\Theta_{\nu\beta}-\mathbf D_\nu\Theta_{\mu\beta})\nu
 +(\Theta_{\mu\beta}\Theta_\nu{}^\lambda
 -\Theta_{\nu\beta}\Theta_\mu{}^\lambda)\mathcal X_\lambda .
$$
Lowering the first index and contracting slots one and three recovers `eq:gauss`. Thus $\mathbf{Ric}(L,L)$ retains the signed contraction in the text. The flat phase has $L'=\partial_t+\omega\cdot\partial_x$, $b=1$ for $|\omega|=1$. No vacuum or null flux assertion is used.

Let $V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ with both indices raised by $H$. Differentiating the normal gives
$$
 \square_{\mathbf g}\nu
 =-(\mathbf D^\alpha\Theta_\alpha{}^\beta)\mathcal X_\beta-V\nu .
$$
The height component solves $(\square_{\mathbf g}+V)a_q=0$. Since $\varrho a_q=a_0$, expanding $\partial_\alpha(a_qH^{\alpha\beta}\partial_\beta v)$ gives $a_q\square_{\mathbf g}v+2H(da_q,dv)$, proving the stated conjugation. A pointwise sign test at $p=q=0$ with only $\Theta_{01}=\Theta_{10}=h$ nonzero gives $V=-2h^2$, $\mathbf R_{0101}=-h^2$, $\mathbf{Ric}_{00}=-h^2$ and $\square_{\mathbf g}a_q=2h^2$ directly from the second derivative of $Q^{-1/2}$. This tests a trace-free jet.

## Full frame transport and summation

Take any smooth exact graph on the closed normalized $J$, $0<|J|\le1$, satisfying `eq:smooth-class` for $5/3\le r=1+\gamma\le7/4$. All quantitative frame estimates below are uniform in the interval, truncation and graph for sufficiently small $E$, with constants depending only on $A_1,q_1,\chi$. Derivatives at the faces are one-sided. I use fixed-coordinate components, spatial $dx$ and time $dt$.

An independent derivation of `eq:transport` uses the ambient projection. Put $v=s_j$, $v_-=s_{j-1}$, $w=q_j$ and use a minus subscript for previous matrices. The identity
$$
 \mathcal E_vY_j=\mathcal E_{v_-}Y_-+a_v\nu_v(w^TY_-)
$$
has a plus sign because $\bar m(\nu_v,\mathcal E_{v_-}h)=-a_v w(h)$. The Gram difference is $-a_v^2Y_-^Tww^TY_-$. For each coordinate derivative $\partial$, including $\partial_t$, apply $\mathcal E_v^*$ after differentiation. The needed factors are
$$
 \mathcal E_v^*\mathcal E_{v_-}=R_j,\qquad
 \mathcal E_v^*\nu_{v_-}=a_{v_-}H_vw,\qquad
 \mathcal E_v^*\partial\nu_v=-a_vH_v\partial v .
$$
The normal multiple containing $\partial(w^TY_-)$ drops out. Writing $D_j=\partial Y_j+U_v(\partial v)^TY_j$ gives
$$
 D_j-R_jD_-=
 [a_{v_-}^2(H_vw)(\partial v_-)^T-a_v^2(H_v\partial v)w^T]Y_- .
$$
This determines every column, including the antisymmetric connection entries. It uses only closedness at truncated slopes.

Here is a check of all norms needed for this identity.

1. At a fixed time let $h_k=\mu_k^r\|q_k\|_2$. Finite overlap gives $\|h\|_{\ell^2}\lesssim E$ and Bernstein gives $d_k+\|\partial_xq_k\|_3\lesssim 2^{-(r-3/2)k}h_k$. The gap is at least $1/6$. Each coefficient $A$ in `eq:solved` satisfies $\|A\|_\infty+\|\partial_xA\|_3\lesssim1$ and hence acts on $H^1$ by $H^1\subset L^6$. For output $l\ge k$, $\|P_l A q_k\|_2\lesssim 2^{k-l}\|q_k\|_2$. In the reverse direction apply the upper estimate to a smooth enlarged block at $k$ acting on $A^*P_l f$ in duality. The weighted kernel $2^{-|l-k|+\gamma(l-k)}$ is uniformly summable, including the ball. Thus $\|\partial_t q\|_{H^\gamma}\lesssim E$ and $\sum_k\|\partial_t q_k\|_3\lesssim E$ by Bernstein and Cauchy–Schwarz. No estimate evolves $s_j$ as an exact graph.
2. For $k\le j$ the $L^\infty$ cost of $\mathsf S_j(A\partial_i q_k)$ is $C\mu_kd_k$. For $k>j$ put the derivative on the kernel and on $A$ in turn. The costs are $C\mu_jd_k$ and $C\mu_j\|\partial_iA\|_3d_k$ since $\|\mathsf S_j\|_{L^3\to L^\infty}\lesssim\mu_j$. This proves the $\Lambda_j$ bound even for return to $j=0$. For $c_k=\sqrt{\mu_k}d_k$ the exact weight in $d_j\Lambda_j$ is $c_j2^{-|j-k|/2}c_k$ summed over $k$. Restricting only the first factor to $j>l$ gives $C B_{>l}B$, retaining $k\le l$.
3. The sum of the norms of $R_j-I$ costs $C\delta_p$, giving bounded ordered subproducts. Hence $\|D_j\|_\infty\lesssim\sum_{k\le j}d_k\Lambda_k\lesssim\min(B^2,E\Lambda_j)$. The second bound controls $(R_j-I)D_-$ at cost $C d_j\Lambda_j$. The Gram increments give $G_j=m+O(E^2)$. The series defining $C(G_j)$ is real near $I$, and self-adjointness relative to $m$ gives $C^T G_j C=m$. Proximity to $I$ fixes the orientation and future column. Metric compatibility expresses $\partial G_j$ linearly in $D_j$. The coefficient taking $D_j$ to $(K_j)_\alpha$ changes by $O(d_j)$ by smoothness in $(v,Y_j)$. This proves the full increment and both sums in `eq:frame-control`.
4. The linear part of the product is $-\ell^\sharp s_j^T$ up to $O(E\sum d_k)$ and the higher products cost $O(\delta_p^2)=O(E^2)$. Differentiating $R_j$ costs $C(E d_j+(|p|+E)\|\partial q_j\|_3)$ in $L^3$. The previous sums and $\|\partial\mathbf g_{s_j}\|_3\lesssim (|p|+E)E$ give `eq:frame-first`, also when $p=0$. Repeated use of the solved system on the fixed smooth graph gives rapid block decay for each derivative, so the products converge in each bounded derivative norm. Fatou suffices for the limiting $L^3$ bound. Integrating the tail uses only Cauchy–Schwarz in time.

### Attempts to break the bounds

* For $\phi=h(t-x^1)$ at $p=0$, $\kappa=d(t-x^1)$, one has $Q=1$, Hessian of rank at most one and zero Gauss tensor. Write $s_j=f_j\kappa$, $f_{-1}=0$, $W=\kappa^\sharp\kappa^T$. Since $W^2=0$, $Y_j=I-\tfrac12(f_j^2+\sum_{k\le j}(f_k-f_{k-1})^2)W$ and the normalization gives $e^{(j)}=I-\tfrac12 f_j^2W$. Direct differentiation gives $K_j=0$. This is an exact algebra test with infinite transverse extent, outside the finite Sobolev class.
* At time zero in the chart take $F=\eta\lambda^{1/2-r}\psi(\lambda x)$, $\partial_tF=0$, with nonzero real Schwartz $\psi$ of fixed annular support in Fourier space, $\lambda=2^j\gg1$. The slope has $H^r$ size comparable to $\eta$ and belongs to the common ball for small $\eta$. Its active blocks give $B^2\asymp\eta^2\lambda^{4-2r}$ while a raw spatial connection entry for fixed purely spatial nonzero tilt can reach order $|p|\eta\lambda^{5/2-r}$. Thus $B^2\lesssim\|q(t)\|_{H^r}^2$ fails as a spatial inequality. It is a slice test only.
* For disjoint time bursts with one $h_k=\eta$ active at a time in $K$ distinct bands, $\sup_t\|h(t)\|_{\ell^2}=\eta$ whereas $\|(\sup_t h_k)_k\|_{\ell^2}=\eta\sqrt K$. The proof takes the first order, with all sums at a common time. No interchange is needed. These sequence tests use no wave propagation hypothesis.

## Physical traces and editorial points

For each compact subcylinder with the stated bounds through the faces, $\pi=-v/\sqrt Q$ has the sign of the contravariant time flux. Distributionally
$$
 \partial_\tau(\pi,w')=(-\operatorname{div}_z(w'/\sqrt Q),\partial_z v).
$$
The spatial chain rule follows by cutoff and mollification on a slightly larger spatial set since $r>3/2$, with smooth extension of the coefficient on the compact range. The right side lies in $L^\infty_\tau L^2_z$. Time integration yields local Lipschitz $L^2$ representatives. Their bounded range persists by $L^2$ limits, so the smooth inverse $v=-\pi\sqrt{1+|w'|^2}/\sqrt{1+\pi^2}$ gives $L^2$ traces of $P$. For every spatial cutoff, weak compactness in $H^r$ and uniqueness in $L^2$ give the bound at every time and weak continuity. Interpolation gives continuity for $0<\sigma<r$, with lower orders immediate. Choosing $3/2<\sigma<r$ gives uniform continuity on compact subcylinders and preserves the margin.

The right side now varies continuously in $L^2$ and the averaged inverse differential converges uniformly. Thus $P$ is locally $C^1_\tau L^2_z$ including one-sided derivatives. Expanding after this step yields
$$
 (1+|w'|^2)\partial_\tau v
 =2vw'_i\partial_i v+(Q\delta^{ij}-w'_i w'_j)\partial_i w'_j ,
$$
as required by the physical inverse. Interior mollifications of the height converge after fixing one smooth average on each convex patch. The distribution fixes the same value on overlaps. Bounded gradients and continuous limits extend the height and derivatives to the faces. This uses no temporal chain rule before integration.

The only outside facts needed are elementary matrix and differential calculus, Fourier localization and the usual Sobolev embedding, interpolation, weak compactness and fundamental theorem for a Hilbert-valued primitive. I found no specialist estimate requiring a source transfer. Three optional clarifications would improve precision.

* In [geometry lines 103–107](../publication/sections/geometry.tex#L103) write “on a smooth solution” and declare $\square_{\mathbf g}=\mathbf D^\alpha\mathbf D_\alpha$. A smooth nonsolution need not have harmonic coordinates.
* In [geometry lines 165–168](../publication/sections/geometry.tex#L165) limit the uniform constants sentence to the smooth estimates. Trace bounds also depend on the local slope bound, timelike margin and spatial cutoff. In [lines 195–198](../publication/sections/geometry.tex#L195) name $e^{(j)}$ explicitly as the orthonormal frames. The Gram increment shows why $Y_j$ itself generally fails this property.
* In [traces lines 8–17](../publication/sections/traces.tex#L8) specify that distributions are tested in the interior and data at included faces use the resulting one-sided representatives. This makes the comparison class of `thm:flow` unambiguous. Its index $r$ lies in the frame range and the competing slope index $5/3$ is covered. No proof of existence, comparison, persistence or continuation was assumed.

## Reviewed source bytes

SHA-256 of each working file at review time

| File | SHA-256 |
|---|---|
| [main.tex](../publication/main.tex) | 45a8a82259d9f63c4cea72776d266257487824df6dfb0a4b765a0ca39a762f73 |
| [theorem.tex](../publication/sections/theorem.tex) | 7ba10fd038443a8b655a84c0c338331f445cf6fda581f947d3665a1cfb7576ff |
| [geometry.tex](../publication/sections/geometry.tex) | 880bbb66e601cf1149a33136ff11c1ddbda97e2fa9b0e2a734fb818793d66d83 |
| [traces.tex](../publication/sections/traces.tex) | fbf22c2d7262da2e30e552089718d72c12ae3a8ef0449349561b9b3c64b3ac55 |
| [krs.sty](../../tex/krs.sty) | 96d39b73944df059ca36d66e46d170d6d7564a3b3a6dcbe2f4e1a8b660b305f0 |
