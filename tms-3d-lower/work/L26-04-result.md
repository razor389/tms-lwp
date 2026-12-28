# L26-04 · Higher covariant energy and the mixed cubic sources

25 December 2026 · [Card](L26.md) · [Manuscript](../tex/higher.tex)
· [Offline copy](../review/2026-12-25-higher.html)
· [Current](L26-01-current.md) · [Products](L26-02-products.md)
· [Independent audit](L26-03-audit.md)

**Verdict.** Accept (L26.1), both estimates in (L26.2) and
Lemmas 1–5. One lower slope threshold works simultaneously
for all integer orders. The sharp power of time concerns the
positive triple product. Continuation uses local existence
at the limiting trace, the next manuscript problem.

## Scope

Use the chart of [§1](../tex/higher.tex) with the original
time slices, $|p|\le A_1$, $Q_p\ge q_1>0$, $Q\ge Q_p/2$.
Assume a smooth exact graph, $q=dF\in C(J,H^\infty)$,
$J$ closed, $0<|J|\le1$, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
Use $B,\mathcal I,H_\gamma$ at optical weight $1/2$ as in L25,
$dx,dt$ and positive component norms. On any closed
$K\subseteq J$ of length $h>0$, from any $s_0\in K$ and for
all integers $m\ge0$,
$$
 \sup_K \|q(t)\|_{\dot H^m}
 \lesssim_m \exp(C_m\mathcal I(K))\|q(s_0)\|_{\dot H^m}.          \tag{1}
$$
This includes order zero in $L^2$ and gives the corresponding
inhomogeneous estimates. Constants may depend on the plane
bounds and fixed cutoffs and profiles. They are uniform in
$\gamma$, truncations, lengths, time direction and higher norms.

Let $V_r=\mathbf D^{r-1}\Theta$ with derivatives outermost first.
For $m\ge2$ put $w_A=V_{m-1}(e_A)$ and
$G_{A,\nu}=(\mathbf D_\nu V_{m-1})(e_A)$ for every list $e_A$
of $m$ columns of the L13 frame. For
$\mathcal LG=(\mathbf D^\nu G_\nu,dG)$ and
$\mathcal E_K=\sup_K\|G\|_2+\|\mathcal LG\|_{L^1_KL^2_x}$,
(1) holds also with $\mathcal E_K$ on the left. If
$\mathcal I(J)\le1$, then
$$
 \||V_{r_1}|\,|V_{r_2}|\,|V_{r_3}|\|_{L^1_KL^2_x}
 \lesssim_m h^{2\gamma-1} H_\gamma(K)^2 \mathcal E_K,
 \quad r_i\ge1,\qquad\sum r_i=m+1 .                              \tag{2}
$$

## Why the estimates close

1. The covariant wave of $\Theta$ is
   $-(\Theta:\Theta)\Theta$ with the signed contraction.
   The commutator on a differentiated tensor acts on the
   derivative slot as well as on the tensor slots. Its
   divergence of curvature survives. The trace and curl after
   contraction have the full cubic sum and an error
   $O_m(B^2|G|)$ from every differentiated frame column.
2. Solve all time rows before taking component norms. For
   ordinary spatial products of total order $m$ the two highest
   homogeneous frequencies $2^k\ge2^l$ give $2^{l-k}$ after
   charging $m$ derivatives in $L^2$ on the highest input.
   For three or more factors of total order $m+1$, keep one
   derivative on each of the next two. This gives the square
   of a one-sided convolution with kernel $2^{-d/2}$ for
   $d\ge0$ on $2^{l/2}\|\dot P_l q\|_\infty$. The slice cost
   is $C_m B^2\|q\|_{\dot H^m}$ even for high inputs with low
   output.
3. For the reverse comparison, absorbing the lower products
   with $C_m E$ would require a new threshold at each order.
   Normalize $\|q\|_{\dot H^m}=1$ by spatial dilation.
   At each point at least half the rays have bounded line
   integral of $|\partial_x q|$ by §3 eq:hi-segment.
   The lower norms $\|V_1\|_3$ and $\|V_r\|_2$ for $2\le r<m$
   stay bounded. Integrate along these rays, average and
   optimize eq:hi-descent. This bounds $\|V_r\|_{2m/r}$ by
   a constant times a positive power of $\|V_m\|_2$.
   Reversing the product rule forces $\|V_m\|_2\ge c_m$.
   Undo the scaling, treating zero directly.
4. Hence $\|\mathcal LG(t)\|_2\lesssim_m B^2\|G(t)\|_2$.
   L16 with $T=-nH_q\,dt$, the full shift, upper face
   $S[G](T,e_0)d\mu_g$ and volume $\varrho\,dt\,dx$ gives
   (1) in both directions. L16 also treats the ball and
   the undifferentiated Codazzi columns.
5. For (2) use L25 on the unlocalized one-forms. Invert
   after projecting the spatial gradient of $w$ and the order
   $m$ spatial rows for $\partial_x^{m-1}q$. The coefficient
   commutator uses $\min(1,B|y|^{1/2})$ increments. For the
   pure product sum $B N^{-1/2}$ over top frequencies
   $N\gtrsim_m\lambda$, also retaining the global product
   bound. See [L26-02 (9)](L26-02-products.md) for the
   independent difference argument.
6. In decreasing order $k\ge l\ge i$ use high energy at $k$,
   lower estimates at $l,i$ and sum all further factors in
   space before time Hölder. Equal $L^3_tL^6_x$ exponents give
   $2^{-(k-l)/9-(k-i)/9}$. The reciprocals $(11,8,9)/28$
   give $2^{-(k-i)/12}$. Both sum absolutely including ties
   and negative indices, with two factors $h^{\gamma-2/3}$
   from the lower slots. This does not supply a uniform
   $L^3_tL^6_x$ estimate for $\Theta$ alone. As a second
   route, (2) and subdivision by $|I|+\mathcal I(I)$ yield
   (1) under the mass bootstrap.

## Tests and boundary

The pointwise truncation to $B^2|G|+|\Theta|^2|V_{m-1}|$
fails at $m=4$. The exact jets of §6.1 with $r=a_0\delta$
give $-22r^3+O(\delta^4)$ in one divergence row against
$O(\delta^4)$. The [referee](L26-03-audit.md) obtained the
same coefficient on the horizontal plane by expanding in
coordinates, $30-18-28-6=-22$. In §6.2 a fixed profile
dilated by $\lambda$ at slope amplitude
$\eta\lambda^{1/2-\gamma}$ attains (2) on length $d_*/\lambda$.
The [low frequency test](L26-02-products.md) excludes replacing
the differentiated slope on the ball by the undifferentiated
one in the homogeneous estimate.

L25 supplies the thresholds from either face for
$2/3<\gamma\le3/4$ with small data depending on the gap,
and with a separate small weighted trace at equality.
At any open end within the normalized length, (1) and the
solved rows give a common smooth limiting trace. To extend
this branch the next manuscript step is [L27](L27.md).
For general compatible $q_*$ inside the coefficient ball,
establish
$$
 \exists\,\tau>0,\qquad q\in C([-\tau,\tau],H^\infty),\qquad
 \partial_t q=A^i(q)\partial_i q,\quad dq=0,\quad q(0)=q_* .
$$
The special data series of L13 only serves for the tests.
The [earlier construction](L9-01-construction.md) is a lead.
Smooth comparison, rough limits, and unrestricted endpoint
mass from the initial trace remain separate.

The offline copy matches all 428 formulas and 45 labels.
Native TeX layout remains unchecked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L26.md) | (L26.1)–(L26.2) | 2AE752F6CB97 |
| [Current](L26-01-current.md) | (1)–(12) | B3373FAC76FD |
| [Products](L26-02-products.md) | (1)–(13) | 1EE92BB4E90C |
| [Audit](L26-03-audit.md) | §§1–7 and independent jets | 59321A523DB9 |
| [Manuscript](../tex/higher.tex) | eq:hi-cubic, eq:hi-descent, eq:hi-slice, eq:hi-geometric, eq:hi-sharp | A0BFF4CCCF0C |
| [L16](../tex/current.tex) | eq:cur-div, eq:cur-slope | 726E074326D3 |
| [L25](../tex/counting.tex) | eq:cnt-finite, eq:cnt-trace | 4B6C648D4DDB |
