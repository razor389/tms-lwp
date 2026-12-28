# L15-02b · The constants in the weighted translation estimate

24 December 2026 · [Card](L15.md) · [Manuscript](../tex/translations.tex)
· [Source](../tex/source.tex)

## Claim for separate review

This checks a refinement suggested during the
[multilinear derivation](L15-02-weights.md).
Use the hypotheses, signs, increasing time derivatives, densities,
measures and notation of Sections 1–3 of the manuscript. On the
given smooth exact graph in the fixed plane chart,
$2/3\le\gamma\le3/4$ and $\sup_J E_t$ is small. Constants here
are independent of both weight gaps, of the higher norms, interval
and plane in the stated class. Allow dependence on the fixed cutoff,
plane bounds and, for displacements, $C_0>0$.
Write $g_l=\omega_l\mu_l^\gamma$ and
$$
 \sigma=1-\gamma-\nu_+,\quad r=\gamma-\nu_-,\qquad
 R_m(v)^2=\sum_l\min(1,4^{l-m})v_l^2,\quad m\ge0 .
$$
Then even when $\sigma,r\ge0$ with equality allowed, on every slice
$$
 \begin{aligned}
 \|\beta\|_{\gamma,\omega}
     +\|(\|P_jw\|_2)_j\|_{\gamma,\omega}
        &\lesssim E_{\gamma,\omega},\\
 \|(\|P_jF_{\rm src}\|_2)_j\|_{\gamma,\omega}
        &\lesssim B^2 E_{\gamma,\omega}.                          \tag{1}
 \end{aligned}
$$
For positive gaps, $0<\theta\le1$, the sharp uniform estimate is
$$
 \|(\mathcal D_I(\theta/\mu_j))_j\|_{\gamma,\omega}
 \lesssim
 \left(\frac{\theta}{\sqrt\sigma}+\frac{\theta^r}{\sqrt r}\right)
 \int_I B^2 E_{\gamma,\omega}\,dt .                                \tag{2}
$$
Sharpness here takes the supremum over graphs, positive-length
intervals and weights for each fixed set of parameters. It applies
to the source array, already for the trace in column zero.
No comparison between separate time suprema and a single slice
supremum is needed. In particular the two gap losses of the
positive kernel in the manuscript cannot simply be assigned to
the graph.

## A square sum before projecting

All three approximants $V_m,w^{[m]},F_m$ of the manuscript and
the [source estimate (3.3)](../tex/source.tex) take the form
$U_m=W_m\partial_x s_m$ with fixed contractions understood.
Write $W=C(s,Y)$ for the first two cases and $W=C(s,Y)D$
at a partial cutoff for the last, with $D$ the unnormalized
covariant derivative of the frame construction.
Include the density in $C$ when applicable.
Put $L=1$ for the first two cases and $L=B^2$ for the last.
We use the following sequences $a_l$ and factors $b_l^*$,
where the star distinguishes a coefficient from the interval
norm $b_l(I)$,
$$
 (a_l,b_l^*)=
 \begin{cases}
    (\Lambda_l/\mu_l,1), & W=C,\\
    (\Lambda_l/\sqrt{\mu_l},\sqrt{\mu_l}B), & W=CD .
 \end{cases}
$$
In particular $\|(a_l)_l\|_2\lesssim E_t$ in the first case
and $\|(a_l)_l\|_2\lesssim B$ in the second. Indeed
$\Lambda_l/\mu_l$ is the sum of the blocks
$d_k=\|q_k\|_\infty$ with coefficients $\min(1,2^{k-l})$,
whose $\ell^2_l$ norm costs $C\sqrt{1+k}$ for each $k$.
Use $d_k\lesssim\mu_k^{1/2-\gamma}\mu_k^{1+\gamma}\|q_k\|_2$.
In the second case the multiplier on $\sqrt{\mu_k}d_k$ is
$2^{-|l-k|/2}$.

With $\partial$ any coordinate derivative and $v_l=\beta_l$,
or $\partial$ spatial and $v_l=\alpha_l$, one has
$$
 \begin{aligned}
 \|W_l\|_\infty&\lesssim L,&
 \|\partial W_l\|_\infty&\lesssim b_l^*\Lambda_l,\\
 \|\Delta_l W\|_2&\lesssim b_l^*\alpha_l/\mu_l,&
 \|\partial\Delta_l W\|_2&\lesssim b_l^* v_l.                      \tag{3}
 \end{aligned}
$$
For $C$ use the frame transition and the scaled product argument
of Lemma 1 of the manuscript. In particular
$\|\partial C_l\|_\infty\lesssim\Lambda_l$ from
$\partial Y_l=D_{\partial,l}-(U_{s_l}\otimes\partial s_l)Y_l$.
The coefficient at $-1$ is its constant initial value.

For $CD$ here are details that allow arbitrarily large $B$.
By the [source estimate (1.5), (2.1), (2.4), (3.4)](../tex/source.tex),
$\|D_l\|_\infty\lesssim\min(B^2,E_t\Lambda_l)$ and
$$
 \|\partial D_k-R_k\partial D_{k-1}\|_\infty
 \lesssim\Lambda_k^2+d_k\mu_k^{3/2} B
 \lesssim\sqrt{\mu_k} B\Lambda_k .
$$
Both terms use $\Lambda_k\lesssim\sqrt{\mu_k}B$ and
$\mu_k d_k\le\Lambda_k$. Sum the recurrence by bounded
transition products and monotonicity of $\Lambda_k$ to get
$\|\partial D_l\|_\infty\lesssim\sqrt{\mu_l}B\Lambda_l$.
Thus for $k=l,l-1$ the scaled bracket
$[D_k]_{l,\infty}\lesssim\sqrt{\mu_l}B$ using
$\Lambda_l\lesssim E_t\mu_l$. Apply the last-step proof of
(3.7) of the source estimate with this bracket in
$(R_l-I_4)D_{l-1}$. In each other term $\partial_\alpha s_k$
has bracket $\lesssim\sqrt{\mu_l}B$ by (3.6) there.
Consequently $[\Delta_l D]_{l,2}\lesssim\sqrt{\mu_l}B v_l/\mu_l$,
using spatial brackets in the spatial case. Multiplying by $C$
and differencing gives (3), with the value taken from the
spatial version even in the full estimate.

Write $U$ for the exact limit. The tail splits as
$W_\infty\partial_x(q-s_m)+(W_\infty-W_m)\partial_x s_m$.
For the first term use finite overlap in the slope tail.
For the other term use $\Lambda_m\sum_{l>m}b_l^*\alpha_l/\mu_l$
by (3). This costs $CL(\sum_{l>m}\alpha_l^2)^{1/2}$ by the
geometric tail and $\Lambda_m\lesssim\min(E_t\mu_m,\sqrt{\mu_m}B)$.
We claim
$$
 \begin{aligned}
 \|U-U_m\|_2&\lesssim L\left(\sum_{l>m}\alpha_l^2\right)^{1/2},\\
 \|\partial U_m\|_2&\lesssim
          L\left(\sum_{l\le m}\mu_l^2 v_l^2\right)^{1/2}.          \tag{4}
 \end{aligned}
$$
For the second line the derivative on the last spatial row
uses $L$ and finite overlap of $\partial\partial_x q_l$.
For the derivative on the coefficient use the identity
$$
 (\partial W_m)\partial_x s_m
   =\sum_{l\le m}
      \left((\partial\Delta_l W)\partial_x s_l+
            (\partial W_{l-1})\partial_x q_l\right).
$$
Each summand costs $C b_l^*\Lambda_l v_l$ by (3). Cauchy–Schwarz
now proves (4), since $\|(b_l^*\Lambda_l/\mu_l)_l\|_2\lesssim L$
by the two estimates for $a_l$. This argument uses no support
assumption on $W_l$.

## Uniformity for slice projections

For $v(U)=(\|P_j U\|_2)_j$, (4) in space implies
$$
 R_m(v(U))\lesssim L R_m(\alpha).
 \tag{5}
$$
For the tail use bounded overlap of the output projections on
$U-U_m$ and the first line of (4). For $U_m$ sum squares of
$\mu_j\|P_jU_m\|_2$ before dividing by $\mu_m$. Spatial
Plancherel and the second line of (4) suffice on the annuli.
The ball needs $\|U_m\|_2\lesssim L(\sum_{l\le m}\alpha_l^2)^{1/2}$
directly by the product and overlap.

For nonnegative gaps $g_l$ is nondecreasing and
$g_l^2/4^l$ is nonincreasing. On $x>0$ define
$$
 H(x)=\inf_{k\ge0}g_k^2(1+x/4^k),\qquad
 g_j^2\le H(4^j)\le2g_j^2 .
$$
The two monotonicities give the lower bound on either side of
$j$. This increasing concave function has $H(x)/x\to0$ at
infinity since $\omega_j\le1$, $\gamma<1$.
Set $t_{-1}=0$, $H(0)=0$ at the extra point,
$t_j=4^j$ and $p_j=(H(t_j)-H(t_{j-1}))/(t_j-t_{j-1})$.
Decreasing the value at the extra point preserves concavity.
Then $p_j\downarrow0$ and
$$
 H(4^j)=\sum_{m\ge0}4^m(p_m-p_{m+1})\min(1,4^{j-m})
$$
by comparing the slopes and the value at zero. Apply these
nonnegative coefficients to the squares in (5), and interchange
the sums. This proves (1), since $\partial_t q=\lim_m V_m$
and spatial Bernstein controls the rest of $\beta$.

## Uniform upper bound for the differences

Fix $a\in(0,1]$ and take $m=\lfloor\log_2(1/a)\rfloor$.
Apply the fixed segment formula of Lemma 1 to $U_m$ and take
both values of $U-U_m$. Use (4) in spacetime for $U=F_{\rm src}$
and change variables before taking the supremum. This gives
$$
 \mathcal D_I(a)\lesssim_{C_0}\int_I B^2
       \left(\sum_l\min(1,a\mu_l)^2\beta_l^2\right)^{1/2}dt .
 \tag{6}
$$
Minkowski in $j$ and summation of squares give (2) by (1).
Indeed each fixed column $l$ has squared sum
$$
 \sum_j (g_j/g_l)^2\min(1,\theta 2^{l-j})^2
 \lesssim \theta^2/\sigma+\theta^{2r}/r
$$
by squaring the two branches in (3.4) of the manuscript.
The constants in (1) are uniform even as the gaps vanish.

## Lower bounds on exact graphs

The [manuscript, Section 4](../tex/translations.tex) supplies
the exact two-block data for each admissible plane. Fix the
velocity profile and amplitude parameter there uniformly in
$\gamma$. For $M=2^N$, (4.4) there gives a lower bound
$cA^3M^{1/2}$ for a spatial displacement $\zeta/M$ with
$0<|\zeta|\le C_0$ fixed, and an upper bound
$C A^3M^{1/2}g_N$ on $B^2 E_{\gamma,\omega}$ at the face.
These constants are uniform in the gaps. Test finitely many
such displacements by dividing through by $|I|$ and taking
the face limit before increasing the number of tests.

* Use $\omega_j=2^{-\nu_-j}$ and $D=\lceil\log_2(1/\theta)\rceil$.
  Each $j\le N-D$ permits this shift. Sum the squared lower
  bounds $c2^{-2r(N-j)}$ for the ratios and let $N$ increase.
  The limit is at least $c'\theta^{2r}/r$.
* For the other side keep $N$ fixed, choose a single small
  amplitude $A$ compatible with all $\gamma$, and use the
  same exact solution throughout. The face source has a nonzero
  spatial derivative since it differs from a translate.
  Thus shifts $c\theta 2^{-j}\mathbf e_i$ in some fixed direction
  cost at least $c'\theta 2^{-j}$ for $j\ge j_0>N$ with
  $j_0$ independent of $\theta$. For the weight
  $\omega_j=2^{-\nu_+(K-j)_+}$ on $j_0\le j\le K$ we have
  $g_j/g_N=2^{(1-\sigma)(j-N)}$. Summing the squares of these
  ratios times the squared translation lower bound and sending
  $K$ to infinity gives at least $c''\theta^2/\sigma$ relative
  to the squared face budget.

Taking the larger lower bound controls the sum in (2) up to
a constant. At zero gaps the respective sums diverge. The
stronger slice estimates (1) are consistent with this failure.
They do not propagate individual block suprema or estimate
the unweighted endpoint mass.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Frame](../tex/frame.tex) | eq:frame-recurrence, eq:frame-normalization | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-input, eq:src-product, eq:src-pair, eq:src-Ddiff | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-path, eq:tr-diagonals, eq:tr-ratio | 1738BD775796 |
| [Other calculation](L15-02-weights.md) | (9)–(13) and supplement | DF9151E8A2C3 |
