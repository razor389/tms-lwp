# L39-04 · Physical comparison at the lower threshold

26 December 2026 · [Question](L39.md) · [Supplement](../tex/stability.tex)
· [Offline review](../review/2026-12-26-stability.html) · [Next card](L40.md)

**Verdict.** Accept (L39.1) for the L35 solutions. This closes
the hypothesis on the upper bounds in L39-02 (7). The derivative
loss and the limiting logarithmic costs are sharp under the
stated bounds. The strict construction and uniqueness are
independent of this supplement.

[Physical derivation](L39-01-physical.md) · [Independent audit](L39-03-audit.md)
· [Sharpness](L39-02-sharp.md) · [Independent tests](L39-03a-sharp.md)
· [Manuscript audit](L39-03b-source.md)

## Result on the original slices

Let $X=(\tau,z)$, $G^i=(\phi_1^i,\partial_z\phi_0^i)$ for two
real $H^s\times H^{s-1}$ data sets, $W=\phi^1-\phi^0$ and
$D_*=G^1-G^0$. Put $r=\min(s-1,7/4)$, $\gamma=r-1$,
$8/3\le s<\infty$. Include the unit ball in the spatial blocks.
Set
$$
 \begin{aligned}
 d_j^b(f;J)&=2^{bj}\sup_J\|P_jf\|_{L^2(dz)},\qquad
 \varpi_j=\sqrt{1+j},\\
 X_{b,\alpha}(f;J)&=\|((1+j)^\alpha d_j^b(f;J))_j\|_2,\\
 \|f\|_{Y_b[J]}&=X_{b,0}(f;J)+
  \mathbf1_{\{s=8/3\}}\|(\varpi_jd_j^b(f;J))_j\|_6 .
 \end{aligned}
$$
Write $X_b=X_{b,0}$ and suppress $J$ for a single trace.
Assume $Q(G^i)\ge q_0>0$ and $\|G^i\|_{Y_r}\le M$.
Choose one dyadic $R=R(M,q_0,r)$ sufficiently small and
$J=[-R/2,R/2]$. With constants depending only on these
parameters and fixed profiles,
$$
 \begin{aligned}
 \|d_XW\|_{Y_\gamma[J]}&\lesssim\|D_*\|_{Y_\gamma},\\
 \|W\|_{Y_{1+\gamma}[J]}&
 \lesssim\|P_0 W(0)\|_2+\|D_*\|_{Y_\gamma}.
 \end{aligned}                                                       \tag{1}
$$
At equality both estimates hold with $X_a,X_{1+a}$ and
$H^a$ replacing the indicated path and trace norms for each
$0<a<2/3$, allowing $a$ in the constants. There is also
$$
 X_{\gamma,\alpha}(d_XW;J)\lesssim
 (1/6-\alpha)^{-1/3}\|D_*\|_{G_\alpha},\quad
 \|f\|_{G_\alpha}^2=
 \sum_{m\ge0}2^{2(\alpha+1/3)m}
 \|(d_j^\gamma(f))_{2^m\le1+j<2^{m+1}}\|_6^2 .                     \tag{2}
$$
Here $0\le\alpha<1/6$. The same estimate holds for $Y_\gamma$
input. The constant in (2) is uniform in $\alpha$ after
extracting the displayed factor. Height recovery uses annular
inversion and integration of the ball velocity. A broad initial
height of fixed ball norm and arbitrarily small gradient shows
why the ball datum is necessary.

## Why the weighted estimate localizes

1. Use the common-plane normal calculation, including the signed
   cancellation in the forced equation, the observation on
   each half and the finite differences in §§2–5 of the supplement.
   On a smooth segment sum the quadratic flux remainder over
   a partition before taking the mesh to zero. Use L31 on finite
   output lists before passing to the full path norm.
2. If $\|D_*\|_\infty$ exceeds a fixed small tolerance, interpolation
   with the individual $H^r$ bounds gives a fixed positive lower
   bound on $\|D_*\|_2$. L35 then suffices. Otherwise in coordinates
   $(\sigma,y)=X/R$ choose a common plane at each cell using
   $G^0(Ri)$ or zero for a small central value. Subtract
   the average of the affine-corrected height before cutoff.
   The trace difference contains no point evaluation.
3. For the two low slopes truncated at physical frequency
   $1/R$, the scaled $H^2(B_8(i))$ distances to the common plane
   are uniformly small. On zero-plane cells their squared sum
   costs $O(R^{-3}M^2)$ by overlap. Each nonzero plane costs
   a fixed amount of scaled low mass on $B_1(i)$, so there
   are boundedly many. Group the zero-plane cells by residues
   modulo 20 and then by low mass up to a small fixed tolerance.
   The number $N_*$ of groups, counting the other cells singly,
   depends only on the lower parameters. A last group can be
   infinite. The high trace costs $O(R^{r-3/2}M)$ uniformly
   per group by the kernel below and the dyadic shift.
4. Compare on physical cones by L33 before summing. The plane map
   preserves the slices, with its time scaling and tangential
   translation retained. The pullback uses the full transpose
   on covectors, density $\sqrt Q$, lapse $\sqrt{Q/(1+|w|^2)}$
   and shift $vw/(1+|w|^2)$ for slope $(v,w)$.
   The analysis and synthesis kernels at output minus input $e$
   are bounded by $C2^{-(2-b)e_+-(1+b)(-e)_+}$ for $0\le b\le7/4$.
   Use Poincaré and two derivatives for high outputs, an annular
   primitive or divergence for low outputs and finite spatial
   overlap inside each frequency. The suprema on the common
   time interval are taken before the frequency sum.
5. For the weighted input the passage from $\ell_j^6\ell_{D'}^2$
   to $\ell_{D'}^2\ell_j^6$ over groups $D'$ costs at most
   $N_*^{1/3}$. The same step works within the index groups
   in (2), since translations of indices cost only polynomial
   factors. The separate cell sum in L39-03 §5 costs at least
   $c_R N^{1/3}$ relative to the global norm on $N$ separated
   bumps even under the top bound. These are trace tests for a
   failed summation.

## Sharpness and scope

For $M>0$, $0<q_0\le1$ and any fixed nonzero time in $J$,
use the local tilted wave of §7. Its velocity solves
$v(h)^2+(h+cv(h))^2=1$ with $v'(0)=-c/(1+c^2)$.
Cut off the initial data with a larger tilt region and
remove the velocity mismatch using the global $L^2$ comparison.
The trace change is a fixed smooth velocity direction times $h$.
A mode $j$ at $h=2^{-j}$ gives output at least
$c_*2^{-rj}$ at strict order, with the additional factor
$\varpi_j^{-1}$ at equality. No higher order Lipschitz estimate
can be uniform in the given lower bounds. In (2) a family
$j\in[K,K^2]\cap4\mathbb Z$ with amplitudes proportional to
$(1+j)^{-2/3}$ normalized in weighted sixth power, and the exact
opposite characteristic in eq:st-opposite, force the stated
blowup. At $\alpha=1/6$ the comparison fails even on that fixed
smooth input direction.

Write $D=\|D_*\|_{Y_\gamma}\in(0,1/2]$, $L=1+\log_2(1/D)$.
For $\gamma<b<r$ we get $\|d_XW\|_{Y_b[J]}\lesssim D^{r-b}$
by interpolation. At equality for $0\le\alpha<1/6$ we have
$$
 X_{b,\alpha}(d_XW;J)\lesssim_{b,\alpha}
 \begin{cases}
 D^{r-b}L^{\alpha-1/2},&\gamma<b<r,\\
 L^{\alpha-1/6},& b=r .
 \end{cases}                                                        \tag{3}
$$
Use both bounds on either side of $j=L-1$ and the sixth
norm on the top-order tail. The single wave saturates the
first line. For the second use $\asymp K$ modes up to $5K/4$
with coefficients $\epsilon K^{-2/3}$ and phase difference
$(2\pi/3)2^{j-K}$. No power of two vanishes modulo three.
The mismatch $O_*(2^{-(1+r)K})$ is smaller than every retained
mode. These are lower tests on exact solutions with compact data.

**First unresolved estimates.** For $s>11/4$ the comparison in
(1) stops at $3/4$. [L40](L40.md) asks for a tame estimate at
$s-2$. At $s=8/3$ on arbitrary weighted backgrounds the step
$$
 X_{2/3}(d_XW;J)\stackrel{?}{\lesssim}\|D_*\|_{H^{2/3}}
$$
is open already on one plane at [L38-04 (3)](L38-04-result.md).
The transfer above would suffice. General construction without
the additional trace weight and fractional stability on shrinking
physical balls remain separate. No endpoint hypothesis enters
the strict result.

| Input or output | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L39.md) | (L39.1) | BB7328C85D19 |
| [Normal comparison](L38-02b-normal.md) | Free wave, signed source and finite differences | AAE96CADC374 |
| [Normal audit](L38-03-audit.md) | One-plane calculation | 1FF5A6107DF6 |
| [One plane](L38-04-result.md) | (1)–(3) | 4306F178054A |
| [Completion](../tex/completion.tex) | Lemma 1 | 7E3A111AEA50 |
| [Cones](../tex/local.tex) | Lemma 7 | 3336B178A42D |
| [Scaling](../tex/assembly.tex) | §4 | A0A8C1491A0F |
| [Physical theorem](../tex/flow.tex) | Lemma 1 | 7D2DE3FFE08C |
| [Overview](../tex/overview.tex) | Theorem 1 | 8081BFC7CF03 |
| [Physical proof](L39-01-physical.md) | (1)–(8) | 6A88ABE208D0 |
| [Exact tests](L39-02-sharp.md) | (1)–(7) | A1A40C4FF444 |
| [Physical audit](L39-03-audit.md) | §§1–6 | 37D17F24EB07 |
| [Sharpness audit](L39-03a-sharp.md) | §§1–3 | 4CB8A045E57B |
| [Supplement](../tex/stability.tex) | eq:st-main, eq:st-physical-group, eq:st-opposite, eq:st-modulus | 8EB95FB7CF9D |
| [Source audit](L39-03b-source.md) | Full supplement | 73E90AED9FE1 |
