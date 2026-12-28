# L15-03b · Independent audit of the stronger translation constants

24 December 2026 · [Card](L15.md) · [Weights](L15-02-weights.md)
· [Second derivation](L15-02b-square.md)

## Findings

* **Supported** for both densities and every column. L15-02 (S1),
  (S3)–(S8) and L15-02b (1), (3)–(6) give uniform projected
  slice bounds through both zero gaps, including simultaneous
  equality. The bound for the translated field after (S8) also holds.
* **Supported** for the actual integrated differences. The sharp
  uniform factor in L15-02 (S2) and L15-02b (2) is
  $\theta/\sqrt{\sigma}+\theta^r/\sqrt r$ for positive gaps.
  At either zero gap there is no uniform constant. The lower
  bounds already hold for the trace in column zero on **each**
  admissible plane. L15-02 (9)–(13) use the horizontal plane.
  The calculation below extends the entire column test to a tilt.
* I find no unsupported step in these additional claims. The first
  false shortcut would be $d_v(a)\lesssim K_a(v)$ with $K_a$
  as in (S1). At $a=1$, $n$ entries equal to one give $n$ versus
  $\sqrt n$. The square sum must be recovered from the products.
  L15-02 (8) remains a separate propagation question. Disjoint
  time supports of unit weighted entries give the same $\sqrt n$
  loss for a formal exchange of supremum and square sum.

Use the hypotheses and conventions of the card and Sections 1–3
of the manuscript. In particular $q=dF$ on the original graph
slices in $(t,x)=C_pX$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$2/3\le\gamma\le3/4$ and $\sup_J E_t$ is small on a smooth exact
graph, $q\in C(J,H^\infty)$, $0<|J|\le1$. Keep $dx,dt$, positive
component norms and either $F_{\rm src}=\mathcal S$ or
$\varrho_q\mathcal S$, $\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
The frame column $e_0$ may differ from $T$. Use the fixed cutoff
including the ball, increasing time derivatives through both faces,
and $C_0>0$. Constants use only the plane bounds, cutoff and,
for translations, $C_0$. No integrated mass, propagation or
optical estimate enters.

There is a characterization for **each fixed weight**. Put
$g_j=\omega_j\mu_j^\gamma$, $\sigma=1-\gamma-\nu_+\ge0$,
$r=\gamma-\nu_-\ge0$ with $0<\omega_j\le1$ and the card's ratio
condition. For $0<\theta\le1$ consider the best constant in
$$
 \|(\mathcal D_I(\theta/\mu_j))_j\|_{\gamma,\omega}
 \le C\int_I B^2 E_{\gamma,\omega}(t)\,dt
$$
over the above graphs and closed $I\subseteq J$ of positive
length. For the source array it is comparable, allowing infinity, to
$$
 \mathcal C_\theta(g)=
 \sup_{k\ge0}\left(\sum_{j\ge0}
   (g_j/g_k)^2\min(1,\theta2^{k-j})^2\right)^{1/2}.
 \tag{R1}
$$
The same holds for the trace in column zero. The comparison is
uniform in the fixed plane. This distinguishes failure over a
weight family from failure for every individual member.

## Independent upper bound by spatial separation

Let $U_l=W_l\partial_x s_l$ be any one of the approximants to
$\partial_t q,w,F_{\rm src}$ with contractions understood.
Then $W_l=C(s_l,Y_l)$ or $W_l=C(s_l,Y_l)D_l$, respectively for
the first two or the last. The latter uses every coordinate entry
of the unnormalized covariant derivative $D_l$, with the actual
$\partial_t s_l$. The form and the approximant to $\partial_t q$
use the solved row. Write
$$
 (\mathfrak c,\rho_l)=
 \begin{cases}
 (1,1)& W=C,\\
 (B^2,\sqrt{\mu_l}B)& W=CD .
 \end{cases}
 \qquad
 \left\|(\rho_l\Lambda_l/\mu_l)_l\right\|_{\ell^2}
 \lesssim\mathfrak c .
 \tag{R2}
$$
Indeed $\Lambda_l/\sqrt{\mu_l}$ is the convolution of
$\sqrt{\mu_i}d_i$ with $2^{-|l-i|/2}$. Also
$d_i\lesssim\mu_i^{-(\gamma-1/2)}\mu_i^{1+\gamma}\|q_i\|_2$
by three-dimensional Bernstein. Summing on either side gives
$\Lambda_l/\mu_l\lesssim E_t\mu_l^{-(\gamma-1/2)}$.

For the spatial bracket take $v_l=\alpha_l$ and for the full
bracket $v_l=\beta_l$. The coefficient bounds needed are
$$
 \|W_l\|_\infty\lesssim\mathfrak c,\qquad
 \|\partial W_l\|_\infty\lesssim \rho_l\Lambda_l,\qquad
 [\Delta_l W]_{l,2}\lesssim \rho_l v_l/\mu_l .
 \tag{R3}
$$
Here $\partial$ is any indicated exterior derivative.
For $C$ use the smooth segment formula with
$\Delta_l Y=-(U_{s_l}\otimes q_l)Y_{l-1}$ and
$\|\partial Y_l\|_\infty\lesssim\Lambda_l$.
For $D$ differentiate the frame recurrence at $i$.
The term with two derivatives of a cutoff slope retains $d_i$
and the source estimate gives
$$
 \|\partial D_i-R_i\partial D_{i-1}\|_\infty
 \lesssim \Lambda_i^2+d_i\mu_i^{3/2}B
 \lesssim \sqrt{\mu_i}B\Lambda_i .
$$
Use $\mu_i d_i\le\Lambda_i$, monotonicity of $\Lambda_i$ and
bounded transition products to sum up to $l$. In the last
difference each term contains $q_l$ times a smooth coefficient
and $D_{l-1}$ or $\partial_\alpha s_i$, $i=l,l-1$. Thus
$$
 \begin{aligned}
 \|\Delta_lD\|_2&\lesssim \Lambda_l\alpha_l/\mu_l,\\
 \|\partial\Delta_lD\|_2&\lesssim
 \Lambda_l v_l+\frac{\alpha_l}{\mu_l}
   \big(\Lambda_l^2+\sqrt{\mu_l}B\Lambda_l+\mu_l^{3/2}B\big)
 \lesssim \sqrt{\mu_l}B v_l .
 \end{aligned}
$$
The last step uses $\Lambda_l\lesssim\min(E_t\mu_l,\sqrt{\mu_l}B)$.
Since $\|D_i\|_\infty\lesssim\min(E_t\Lambda_i,B^2)$, multiplying
by $C$ gives (R3) even for large $B$. This verifies in particular
the powers in (S5) and L15-02b (3).

For $l\ge4$ let $W_l^\circ=\mathsf S_{l-4}W_l$, otherwise set
$W_l^\circ=0$. Split
$$
 \Delta_l U=\mathcal A_l+\mathcal E_l,\qquad
 \mathcal A_l=W_l^\circ\partial_x q_l,\qquad
 \mathcal E_l=(W_l-W_l^\circ)\partial_x q_l+
                   (\Delta_l W)\partial_x s_{l-1}.
$$
The spatial Fourier support of $\mathcal A_l$ and each first derivative is in
$3\mu_l/8\le|\xi|\le17\mu_l/8$ for $l\ge4$ by the spatial input
supports. For the remainder use the first moment of the cutoff
kernel for the value of $W_l-W_l^\circ$ and bounded convolution
on $\partial W_l$ for the exterior derivative. Thus
$[W_l-W_l^\circ]_{l,\infty}\lesssim\rho_l\Lambda_l/\mu_l$
for $l\ge4$. With
$h_l=\mathfrak c\,\mathbf 1_{l<4}+\rho_l\Lambda_l/\mu_l$, (R3)
and the brackets of the source estimate give
$$
 [\mathcal A_l]_{l,2}\lesssim\mathfrak c\, v_l,\qquad
 [\mathcal E_l]_{l,2}\lesssim h_l v_l,\qquad
 \|h\|_{\ell^2}\lesssim\mathfrak c .
 \tag{R4}
$$
This uses $[\partial_x s_{l-1}]_{l,\infty}\lesssim\Lambda_l$ also
in the full bracket. The low indices, including the ball, need
no cancellation.

For any positive nondecreasing $g_j$ with $g_j/\mu_j$
nonincreasing, finite overlap controls the projected sum of the
$\mathcal A_l$. For each remainder, $g_j/g_l\le\max(1,\mu_j/\mu_l)$
and spatial Plancherel give
$$
 \left(\sum_j g_j^2\|P_j\mathcal E_l\|_2^2\right)^{1/2}
 \lesssim g_l[\mathcal E_l]^x_{l,2}.
$$
Triangle in $l$ and Cauchy–Schwarz with (R4) bound the weighted
projected norm of $U$ by $C\mathfrak c\|(g_l\alpha_l)_l\|_2$.
The limit for the first array is $\partial_t q$ by the exact
equation. Spatial Bernstein then controls the remaining rows of
$\beta$. This proves L15-02b (1) directly, as well as the slice
part of (S1) by taking $g_j=\min(1,a\mu_j)$.

The two concavity arguments also work. In L15-02b the infimum
of $g_k^2(1+x/4^k)$ lies between $g_j^2$ and $2g_j^2$ at $4^j$
by the two monotonicities. Lowering the value at zero to zero
preserves concavity. The slopes decrease to zero since
$g_j^2\le4^{\gamma j}$, $\gamma<1$. The sum of coefficients
$4^m(p_m-p_{m+1})\min(1,x/4^m)$ has slope $p_j$ on the $j$-th
interval including the first. In L15-02 the inequalities
$f\le G\le2f$ follow by considering $s\ge t$ and $s<t$ for the
lower bound and $s=t>0$ for the upper. Here $f(t)=h_0 t$ on
$[0,1]$ in that note's notation, so $G(0)=0$. The possible
linear term vanishes by the same sublinear growth.

## Differences

For $m=\lfloor\log_2(1/a)\rfloor$, finite overlap for
$\mathcal A_l$ and Cauchy–Schwarz for $\mathcal E_l$ in (R4)
give
$$
 \|\partial U_m\|_2\lesssim\mathfrak c J_m(v),\qquad
 \|U-U_m\|_2\lesssim\mathfrak c L_m(\alpha)
$$
with $J_m,L_m$ of L15-02. This independently recovers (S7)–(S8).
In the drafts' common cutoff proof the derivative on the coefficient
costs $\sum_{l\le m}\rho_l\Lambda_l v_l$ by telescoping, bounded
by (R2) times $J_m(v)$. The coefficient tail costs
$\Lambda_m\sum_{l>m}\rho_l\alpha_l/\mu_l$. Its geometric factors
are $\Lambda_m/\mu_m$ or $\Lambda_m B/\sqrt{\mu_m}$, respectively.
These yield exactly the same bounds.

Take both values of the tail and use the segment formula on
$U_m$ with a fixed $h=(\tau,z)$, $|h|\le C_0a$.
For either sign, $I_\tau+s\tau\subseteq I$ and translation of
$dt$ has Jacobian one at each $0\le s\le1$. Taking the displacement
supremum after integration costs at most
$$
 C_{C_0}\int_I B^2(aJ_m(\beta)+L_m(\alpha))\,dt
 \lesssim_{C_0}\int_I B^2 K_a(\alpha)\,dt
$$
for either source by the slice part of (S1). For $w$ the analogous
bound is $C_{C_0}\sup_I K_a(\alpha)$ for the two suprema at this
scale. Minkowski in the output index followed by interchanging the
two nonnegative square sums proves the upper bound in (R1).

## Exact test on each plane

Take $\lambda=2^k$, $k\ge0$, $y=\lambda x$ in this calculation.
Use L15-02 (9) with real Schwartz $V$ supported in Fourier space
strictly between radii one and two, $F(0)=0$ and
$\partial_tF(0)=A V(y)$, $A=\epsilon\lambda^{1/2-\gamma}$.
The initial slope has $H^{1+\gamma}$ size $O_V(\epsilon)$.
The frame series with radius $2\lambda$ gives a smooth exact
graph on either half of $|t|\le(\log 2)/(4\lambda)$ with small
$\sup_J E_t$ and $Q\ge Q_p/2$. The argument there uses the
symmetric linearized rows at zero and uniform coefficient series
on the admissible compact plane set.

On the face $g=I_3$, $\beta_{\rm sh}=AV\ell_{\rm sp}$,
$n^2=1-2\ell_0 AV-(1-|\ell_{\rm sp}|^2)A^2V^2$. In particular
$$
 \partial_t q_{\rm sp}=A\lambda\partial_y V,\qquad
 \partial_t q_{\rm t}=2 A^2\lambda V\ell_{\rm sp}\cdot\partial_y V .
$$
The latter may have low output. Only $q_l$ at $l=k,k+1$ can
be nonzero, and every inhomogeneous term of the recurrence
contains $q_l$. Thus no other steps contribute even to the
time row $D_{0,\infty}$. Write $V_{k-1}=0$, $V_k=Z=\chi(D_y)V$,
$V_{k+1}=V$, $v_l=V_l-V_{l-1}$ and $a_0=Q_p^{-1/2}$.

In the limiting $D_{0,\infty}$ the leading mixed entries
$(i,0)$ and $(0,i)$ are respectively
$$
 -a_0^2 A^2\lambda\sum_l v_l\partial_{y_i}V_l,\qquad
 -a_0^2 A^2\lambda\sum_l v_l\partial_{y_i}V_{l-1}.
$$
The first comes from the minus sign in the second term of the
recurrence and the second from $(dt)^\sharp=-\partial_t$.
Normalization takes $(D-m^{-1}D^Tm)/2$ at this order, averaging
the two entries and killing the spatial rows proportional to
$(dt)^\sharp\otimes dt$. The connection errors are
$O(A^3\lambda)$ in $H^1_y\cap L^\infty_y$. Indeed the coefficient
and frame errors of order $A$ multiply fixed quadratic profiles,
and the extra time row above enters with another factor $A$.
The cutoff profiles here use only fixed multipliers in $y$
(or zero at $k-1=-1$). One profile derivative preserves all
these powers by smooth composition. At $p=0$ the extra time
row vanishes, $Y_l-I_4$, $H_{s_l}-m^{-1}$ and $a_{s_l}-1$
are quadratic and the errors improve to $O(A^4\lambda)$.
There $e_0=a_q\partial_t$, $e_i=\partial_i$ on the face and
$\mathbf D_i e_a=0$ by direct cancellation.

The leading signed trace in column zero is
$-2\Theta(\mathbf D_{e_0}e_0,e_0)$. Using
$\Theta_{i0}=a_0 A\lambda\partial_{y_i}V+O(A^2\lambda)$ and
$\varrho_q=1+O(A)$,
both sources have that component equal to
$$
 A^3\lambda^2(a_0^3 H+R_A)(y),\quad
 H=\partial_y V\cdot(V\partial_y V+V\partial_y Z-Z\partial_y V),
 \quad \|R_A\|_{H^1_y}\lesssim A .
 \tag{R5}
$$
The two-step sum is $Z\partial_y Z+(V-Z)\partial_y(V+Z)$.
At $p=0$ the remainder in (R5) improves to $O(A^2)$ as claimed
in (11). For $V=\psi(\eta y)\cos(3y_1/2)$ as in L15-02,
evenness of $\chi$ gives $V,Z\to v,\chi(3\mathbf e_1/2)v$ in
$C^1_{\rm loc}$ as $\eta\downarrow0$, $v=\cos(3y_1/2)$.
Fourier inversion uses the majorant $C|\widehat\psi|$ on its
fixed compact support after centering and rescaling each bump.
Then $H\to v|\partial_yv|^2$ locally. Fix $\eta$ so $H\ne0$.

Since $H$ is Schwartz, $\|\partial_{y_1}H\|_2>0$. Also $a_0$
has a uniform positive lower bound. By the $L^2$ difference
quotient and $\|\delta_{d\mathbf e_1}R_A\|_2\lesssim d A$,
choose $d_*\in(0,C_0]$ and then $\epsilon$ small so every
$0<d\le d_*$ gives a profile difference at least $cd$.
Taking $d=d_*\min(1,a\lambda)$ and the spatial shift
$d\mathbf e_1/\lambda$ gives
$$
 \|\delta_h F_{\rm src}(0)\|_2\gtrsim
    A^3\lambda^{1/2}\min(1,a\lambda),\qquad
 B(0)^2 E_{\gamma,\omega}(0)\lesssim
    A^3\lambda^{1/2}g_k .
$$
Here $dx=\lambda^{-3}dy$, $B^2\lesssim\lambda A^2$,
$\alpha_k+\alpha_{k+1}\lesssim A\lambda^{-1/2}$ and
$g_{k+1}\le2g_k$. Test any finite set of $j$ at $a=\theta/\mu_j$,
divide by $|I|$ and shrink to the face. Smoothness and rapid block
decay give continuity of these finitely many integrands and the
budget. Increasing the set afterwards and taking the supremum in
$k$ proves the lower bound in (R1). The tested intervals may shrink
with the weights and frequencies.

## Simultaneous dependence on the two gaps

At fixed $k$, the terms in (R1) with $j\ge k$ sum in square to
at most $\theta^2\sum_{d\ge0}4^{-\sigma d}$. For $j<k$ split at
$D=\max(1,\lceil\log_2(1/\theta)\rceil)$. For $1\le k-j<D$
the unsquared majorant grows at rate $2^{1-r}$ with $1-r\ge1/4$.
The squared sum on that part costs $C\theta^{2r}$. The tail costs
at most $\sum_{d\ge D}4^{-rd}\lesssim\theta^{2r}/r$ when $r>0$.

One admissible weight tests both losses on one graph. For
$k\ge D$, $K\ge1$ take $c=\max(\nu_- k,\nu_+K)$ and
$$
 \omega_j=2^{-c+\nu_-(k-j)_++\nu_+\min((j-k)_+,K)} .
$$
Its adjacent logarithmic changes lie in $[-\nu_-,\nu_+]$ and
$0<\omega_j\le1$. The squared column in (R1) contains
$$
 \theta^2\sum_{d=0}^{K}4^{-\sigma d}+
                \sum_{d=D}^{k}4^{-rd}.
$$
As $k,K$ increase this is comparable for positive gaps to
$\theta^2/\sigma+\theta^{2r}/r$, with constants uniform even
at $\theta=1$. At zero gap the corresponding finite sums become
unbounded. This verifies both separate ramps of L15-02b and
the loss for every fixed $\theta>0$ over the family. For example,
when $\nu_-=0$ each individual weight is bounded below by
$\omega_0$, so the uniform failure at $\sigma=0$ then requires
varying the weight.

## Versions checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L15.md) | (L15.1)–(L15.2) | 6F7706F66371 |
| [Notation](../notes/notation.md) | Chart, frame signs, spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-solved, Lemma 1, eq:frame-recurrence, eq:frame-normalization, §3.1 | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-slots, eq:src-form, eq:src-residual, eq:src-product, eq:src-step, eq:src-pair | 002E316EA05A |
| [Manuscript](../tex/translations.tex) | eq:tr-path, eq:tr-diagonals, §4.2–4.3 | 1738BD775796 |
| [Weights](L15-02-weights.md) | (9)–(13), supplement (S1)–(S8), closing argument | DF9151E8A2C3 |
| [Second derivation](L15-02b-square.md) | (1)–(6), lower bounds | 344F5F47912A |
