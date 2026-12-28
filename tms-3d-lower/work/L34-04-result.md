# L34 · The physical solution and its spacetime bounds

26 December 2026 · [Card](L34.md) · [Manuscript](../tex/assembly.tex)
· [Offline copy](../review/2026-12-26-assembly.html)
· [Cells](L34-01-cells.md) · [Patching](L34-02-patching.md)
· [Trace review](L34-03-audit.md) · [Physical review](L34-03b-patch.md)

**Verdict.** Accept (L34.1)–(L34.4) for positive length closed
intervals $K$ and Lemmas 1–4 of the manuscript. The first
audit covers the two input estimates, sharpness and the
conditional mass transfer. The second checks the physical
construction and the full manuscript including the stronger
logarithmic estimate. The final text uses eq:asm-mass for the
lower strict power to keep its constant uniform in the gap.
The higher order estimate from L31 Lemma 3 has its own
order dependence.

## Physical statement

Take real data $(\phi_0,\phi_1)\in H^s\times H^{s-1}$
on $\mathbb R^3$,
$$
 \begin{gathered}
 X=(\tau,z),\quad a=s-1\ge5/3,\quad r=\min(a,7/4),
 \quad \rho=r-3/2,\quad\Delta=r-5/3,\\
 G=(\phi_1,\partial_z\phi_0),\quad Q(G)=1+m^{-1}(G,G)\ge q_0>0,\\
 Z(G)=\|(\sqrt{1+j}\,2^{5j/3}\|P_jG\|_2)_j\|_6,\qquad
 A_r(G)=\|G\|_{H^r}+1_{\{\Delta=0\}}Z(G)\le M .
 \end{gathered}
$$
Use signature $(-+++)$ and omit the weight completely at positive
gap. There is a dyadic $R_*>0$ depending only on $M,q_0,r$
and the profiles such that for every dyadic $R=2^{-k}\le R_*$
there is a unique distributional solution with these traces on
$J=[-R/2,R/2]$. With $P=d_X\phi$ it satisfies
$$
 \partial_\alpha(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0,\qquad
 Q(P)\ge3q_0/4 .
$$
Uniqueness holds against distributional graphs with locally
essentially bounded $H^{5/3}$ slopes and a positive margin
on compact subcylinders up to the included faces. Use L33
for the traces and propagation of equality. Competitors need
no mass or weight hypothesis.

With $D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$, the block
suprema inside the frequency sums and positive $d\tau,dz$
norms of eq:asm-norms, for $b=r,a$,
$$
 \begin{aligned}
 \phi&\in C H^s\cap C^1 H^a,\qquad
 P\in C H^a\cap C^1 H^{a-1},\\
 \|P\|_{X_b(J)}+\|\partial_X P\|_{X_{b-1}(J)}
      &\lesssim_b D_b,\qquad
 \|\phi\|_{X_s(J)}\lesssim_s\|P_0\phi_0\|_2+D_a,\\
 \mathcal I(P,K)&=\sum_{j\ge0}2^j\|P_jP\|_{L^2_K L^\infty_z}^2
 \lesssim |K|^{2\rho}D_r^2+1_{\{\Delta=0\}}|K|Z(G)^6 .
 \end{aligned}                                                     \tag{1}
$$
At equality the stronger conclusions are
$$
 \begin{aligned}
 Z_J(P)&\lesssim Z(G)+\sqrt{1+k}\,R^{-5/3}\|G\|_2,\\
 \mathcal I(P,K)&\lesssim_{M,q_0}
       |K|^{1/3}Z(G)^2/(1+\log_2(1/|K|)).
 \end{aligned}                                                     \tag{2}
$$
In the strict range use
$C_0 R_*^\rho(M+1)\le c_{31}\Delta^{3/4}$ in (1).
This gives a uniform quadratic constant since
$\Delta^{-3}\|v_i\|_{H^r}^4\lesssim1$ on the chart traces.
The larger threshold $c_{31}\sqrt\Delta$ gives a constant
$O(1+\Delta^{-1})$. Both suffice for fixed $r$.
At equality the threshold is constant. The rates in
(2) for the mass and $|K|^{\min(2b-3,1)}$ with order $b$
input in the strict range are sharp on bounded data balls,
by the exact pulses in §7.2. The proof uses the length
of each interval. It gives no corresponding assertion with
the measure of an arbitrary disconnected time set. The
separated bursts of L34-03b §5 preclude this inference
from the interval bounds alone. They satisfy no imposed
graph equation.

## Summation and its limits

For $V=G(R\,\cdot)$, take the samples $p_i=V(i)$
and the compatible extensions $E_i$ of eq:asm-height.
The upper inputs use $P_n V=(P_{k+n}G)(R\,\cdot)$ for
$n\ge1$. The coefficient in the cell square sum at output
$l$ is bounded by
$C 2^{-(m_0-b)(l-n)_+-(b-3/2)(n-l)_+}$ on the order
$b$ input, for even $m_0>b$. The proof uses sampling and
the annular primitive, or translated sampling of the
gradient on every radius as in L34-01 (3). For $j\le k$
center the physical block before dilation and cutoff.
The resulting $H^2$ costs in $\ell^\infty_i$ and
$\ell^2_i$, after division by $R^\rho d_j^r(G)$, have
respective factors
$$
 2^{-(1-\rho)(k-j)},\qquad 2^{(r-1)(k-j)} .
$$
Interpolation into $\ell^6_i$ gives $2^{-(2-r)(k-j)}$.
With $w_j=\sqrt{1+j}$ and $Z^{[h]}$ denoting the shift by
$h$, at $r=5/3$ and integer $0\le h\le k$ we obtain
$$
 \begin{aligned}
 S_h(E)&=\left\|\left(w_{h+l}2^{5l/3}
           \Big(\sum_i\|P_lE_i\|_2^2\Big)^{1/2}\right)_l\right\|_6,\\
 w_h\|p\|_{\ell^2_i}+S_h(E)
   &\lesssim w_h R^{-3/2}\|G\|_2+R^{1/6}Z(G),\\
 \sum_i Z^{[h]}(E_i)^6&\lesssim R Z(G)^6 .                       \tag{3}
 \end{aligned}
$$
A fixed plateau forces the low price with samples. On
perturbations alone the sharp coefficient of $R^{-3/2}\|G\|_2$
in this form is $w_h((1+h)/(1+k))^{3/4}$. The compatible
disjoint velocities of L34-01 (9) have zero samples and
finite $Z(G)$ while $(Z(E_i))_i$ fails to be in any $\ell^p$
for $0<p<6$. In particular summing the squared weighted
estimate of L31 over cells would lose the conclusion.

For each $p=p_i$ take the chart slope
$v_i=(C_p^{-T}E_i)\circ D_p^{-1}$ in eq:asm-chart,
including $n_p^{-1}(E_{i,\rm t}-\beta_p\cdot E_{i,\rm sp})$
before spatial pullback. Use the same physical time slices.
The chart flux is $C_p\mathcal P(p_i+C_p^Tq^{(i)})$
for $\mathcal P(P)=Q(P)^{-1/2}m^{-1}P$. Changing the weak
integral gives $R^3/\det C_p$. Restoring the height at the
center, L33 gives agreement on all overlaps for both time
directions. The original volume is
$n\,d\tau\,d\mu_g=\sqrt Q\,d\tau\,dz$. Projection in
eq:asm-out follows multiplication and summation at one
input frequency, so bounded spatial overlap applies before
the projection. The tails in eq:asm-tail apply also to
separate products.

Set $H_*=|K|/R$, $h_i=n_{p_i}H_*$. The physical observation
uses $n_{p_i}^{-1}\mathcal I(q^{(i)},n_{p_i}K/R)$ inside
the cell sum. Both signed halves are included. For (2)
use the first sum of L31 eq:lim-tail before applying the
weighted estimate. After dividing by $h_i^{1/3}$, Young
absorbs the term with the two-thirds power of the unknown,
leaving $C h_i^{2/3} Z(v_i)^6$. The first sum has coefficient
$G_*(2^l h_i)$, $G_*(y)=y^{-1/3}\log(1+y)$, localized near
$l=\log_2(1/H_*)$. Sum in the cells first. Use $S_k(E)$
and the shifted weight on the input envelope. This gives
$$
 \mathcal I(P,K)\lesssim
 \frac{H_*^{1/3}}{1+k+\log_2(1/H_*)}
          (S_k(E)+w_k\|p\|_{\ell^2_i})^2
       +H_*\sum_i Z(E_i)^6 .                                     \tag{4}
$$
The estimate also holds for arbitrary cell subsets, with
the corresponding restricted products, inputs and sums.
Use (3) and then $R_*$ by uniqueness. This yields (2)
and vanishing spatial tails even after division by the
time factor for a fixed common radius.

## Next comparison

In [L35](L35.md) for physical perturbations $U$ in unit
coordinates, small compatible $E',E$ and nearby planes,
the first open estimate is
$$
 \sup_{|\sigma|\le1/2}\|U(p',E')-U(p,E)\|_{L^2_y}
 \stackrel{?}{\lesssim}\|E'-E\|_2+|p'-p|\|E\|_{H^1}.
$$
Use it to test the finite lists with moving planes. Data
continuity, uniform quantitative comparison on arbitrary
balls and continuation need their own arguments. The
unweighted endpoint construction remains open.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L34.md) | (L34.1)–(L34.4) | 51C8AFA508FC |
| [Manuscript](../tex/assembly.tex) | §§1–8, Lemmas 1–4 | A0A8C1491A0F |
| [Lattice](L34-01-cells.md) | (1)–(9) | 970B880EBF61 |
| [Patching](L34-02-patching.md) | (1)–(14) | 7A4481A8F5A8 |
| [Cell audit](L34-03-audit.md) | (1), (5)–(9), synthesis | FFD4BF756C2C |
| [Physical audit](L34-03b-patch.md) | §§1–6, (R1)–(R3) | 15934A3E25BD |
| [Completion](../tex/completion.tex) | Lemmas 1–3, eq:lim-mass, eq:lim-tail | 7E3A111AEA50 |
| [Cones](../tex/local.tex) | Lemmas 1, 2, 7 | 3336B178A42D |
