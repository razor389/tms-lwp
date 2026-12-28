# L40-03c · Review of the signed normal reduction and physical comparison

26 December 2026 · [Card](L40.md) · [Normal calculation](L40-01c-normal.md)
· [Physical calculation](L40-01d-physical.md) · [Conventions](../notes/notation.md)

**Referee finding.** I find L40-01c (1), (10) and L40-01d (1)
supported at every finite $b>3/4$, using the reviewed free estimate.
No decrease of the lower threshold depending on $b$ is needed.
I find no unsupported implication in the stated estimates. Two
locators in L40-01c need clarification. At lines 90–91 the time
row bound is L40-01b (2), with the actual row given by
eq:lim-solved. At lines 272–273 the symmetric difference system
is in L29 **§2**, eq:cmp-solved. I record the calculations below,
including a version of (9) without the extra low input.

## 1. Fixed plane and signed identity

Use $r=7/4$, $\gamma=3/4$, $\mu_j=2^j$ and the spatial blocks
of L39, including zero. On a closed interval $K$ of length
at most one in either half of $[-1,1]$ write $t_0$ for the
face called $u$ in L40-01c, allowing either traversal from it.
Use the exact L27 smooth solution $q=dF$ on
$(t,x)=C_p X$ with $|p|\le A_1$, $Q_p\ge q_1>0$ and the small
$H^r$ threshold of L40-01b, including its restart reserve.
For $P=p+C_p^Tq$, $Q=1+m^{-1}(P,P)\ge3Q_p/4$ and $\ell=C_p^{-T}p$,
$$
 \mathbf g_q=m+\ell\otimes q+q\otimes\ell+q\otimes q,\quad
 H=\mathbf g_q^{-1},\quad T=-nHdt,\quad n=(-H^{00})^{-1/2},
 \quad \partial_t=nT+\beta_{\rm sh}.
$$
Thus $n\,dt\,d\mu_g=\sqrt{Q/Q_p}\,dt\,dx$. These densities,
$n,n^{-1}$ and the shift are bounded by the fixed plane bounds
and the small slope size. All estimates use positive component
norms with $dt,dx$. Set $a_q=Q^{-1/2}$, $A=H/H^{00}$ and
$D=A^{\alpha\beta}\partial_{\alpha\beta}$ by harmonicity.
With $L_qv=\partial_\alpha(a_q H^{\alpha\beta}\partial_\beta v)$
let $F_d=\|dv(t_0)\|_{H^d}+\|L_qv\|_{L^1_K H^d}$.

The sole high free input is L40-01b (1), reviewed in L40-03b.
Write $Q_*=\|q(t_0)\|_{H^{b+1}}$,
$Q'=\|q\|_{X_{b+1}}+\|\partial q\|_{X_b}\lesssim_b Q_*$,
$E=\|q\|_{X_r}+\|\partial q\|_{X_\gamma}\le Q'$.
Here $X_a$ is the square sum of $\mu_j^a\sup_K\|P_j\cdot\|_2$.
By L40-01b (2) and eq:st-sizes, $E\ll1$ and
$\|B\|_{L^2_K}\le1$ with $B^2=\sum_j\mu_j\|P_jq\|_\infty^2$.
These smallness requirements involve only $r$.

For the upward normals $\nu=a_q(-m^{-1}P,1)$ and
$\nu_j=\mathfrak n(\mathsf S_jq)$ set
$f_j=\nu-\nu_j$, $c_j'=\nu\cdot\nu_j-1$,
$\mathcal P=1+\sum_j c'_jP_j$.
With the ambient signed pairing $c_j'=-f_j\cdot f_j/2$.
In eq:st-jacobi the potential is
$V=(H^{00})^{-1}\Theta_{\alpha\beta}\Theta^{\alpha\beta}$
with $\Theta=a_q\partial q$. Thus $(D+V)\nu=0$ and
$(D+V)(a_qv)=(H^{00})^{-1}L_qv$. Expanding the pairing and using
$\nu_j\cdot D\nu_j=-A^{\alpha\beta}\partial_\alpha\nu_j
\cdot\partial_\beta\nu_j$ gives
$$
 (D+V)(1+c'_j)=f_j\cdot D\nu_j+
 A^{\alpha\beta}(2\partial_\alpha\nu-\partial_\alpha\nu_j)
       \cdot\partial_\beta\nu_j=:\mathcal B_j .
$$
This uses no graph equation for $\mathsf S_jq$. Use the
$L^6$ representative and the smooth inversion of L39 §4 to set
$\mathcal P y=a_qv$. The sum of the unweighted $[D,P_j]y$
vanishes. Hence L40-01c (2) holds with all three terms and
their stated signs. This accounts for the time derivative
of the momentum $-a_qH^{0\beta}\partial_\beta v$ without
differentiating a projected time commutator.

Write $M_d=\|dy(t)\|_{H^d}$,
$Z_j=\mu_j^{-1/2}\|P_jdy\|_\infty$ and $Z=\|(Z_j)\|_2$.
Here $\Delta=1/12$ in L39. Equations eq:st-free and eq:st-absorb
on each traversal, using the trace conversion at $t_0$, give
$$
 \|dy\|_{X_\gamma}+\|dv\|_{X_\gamma}+\|Z\|_{L^2_K}
       +\|Dy\|_{L^1_KH^\gamma}\lesssim F_\gamma .
$$
Indeed the former allows any starting face and both signs.
The latter uses only integrated coefficient sizes on the
actual subinterval. Absorption is exclusively at this order.

## 2. High coefficients and the inverse

For $|\cdot|_d=H^d$ on slices or $X_d$ on paths, $\sigma=13/8$,
write $C=C_0+\widetilde C$ with $C_0$ constant. I obtain
$$
 |Cg|_b\lesssim_b (|C_0|+|\widetilde C|_\sigma)|g|_b
                      +|\widetilde C|_{b+3/4}|g|_\gamma .       \tag{A}
$$
Indeed at higher index $l$ the lower $g$ costs
$\mu_l^{3/2-\gamma}|g|_\gamma$ in supremum, with geometric
summation. The lower coefficient costs its uniform supremum.
In both orderings output $k\le l+O(1)$ carries the summable
kernel $2^{-b(l-k)}$. This includes comparable returns to zero.
For paths take every block supremum before convolution.
The same argument with either lower factor in supremum gives
the ordinary tame rule. For compositions in $q,\mathsf S_jq$
telescope both cutoffs at $l$. After $N>b+1$ integer spatial
derivatives each increment costs at most
$C_N\mu_l^N\|P_lq\|_2$, with the unweighted estimate at zero
derivatives. Thus the extra kernel above $l$ decays even at
$b+1$. In the time row
$\partial_t q_{\rm t}=-2A^{0i}\partial_i q_{\rm t}
-A^{ij}\partial_i q_j$, $\partial_t q_i=\partial_i q_{\rm t}$,
with spatial indices here. The derivative of a smooth coefficient
costs $O(E)$ at $\gamma$ and $O_b(Q')$ at $b$ by (A).

Set $\lambda=\mu_j$. Factor $f_j$ through $(1-\mathsf S_j)q$
by the averaged differential. Its tail factor costs
$E\lambda^{-1/4}$ in supremum and $E/\lambda$ at $\gamma$.
The tame rule and (A) yield
$$
 |f_j|_\sigma\lesssim E\lambda^{-1/8},\qquad
 |f_j|_{b+3/4}\lesssim_b Q'\lambda^{-1/4},\qquad
 |f_j|_{b+1}+\lambda |f_j|_b\lesssim_b Q' .
$$
For the last term use (A) on the tail at $b$.
Also $|df_j|_\gamma\lesssim E$, $|df_j|_b\lesssim_b Q'$.
In particular $|dc'_j|_\gamma\lesssim E^2$ and
$|dc'_j|_b\lesssim_b E Q'$.

For $\mathcal P-1$ the two coefficient norms in (A) now
cost $CE^2\lambda^{-3/8}$ and $C_b EQ'\lambda^{-1/2}$.
Choose a fixed index $J_b$ so the first term summed over
$j>J_b$ costs at most $|g|_b/4$ using only $E\le1$.
Through $J_b$ replace $|P_j g|_b$ by $C_b|g|_\gamma$.
Since $E^2\le Q'$ this proves
$$
 |g|_b\lesssim_b|\mathcal P g|_b+Q'|g|_\gamma .
$$
In differentiating the inverse, the part of $dc'_j$ through
$j$ costs $CE^2\lambda^{3/4}$ in supremum. Its product with
$P_j y$ costs $C_b E^2\lambda^{-1/4}|P_jdy|_b$ for $j\ge1$.
The upper coefficient costs $C_b EQ'$ at $b$, multiplied by
$\|P_jy\|_\infty\lesssim\lambda^{-1/4}|dy|_\gamma$. This
last product uses the same output kernel as (A), with the
higher index on the coefficient. On the ball
$\|P_0y\|_\infty\lesssim\|y\|_6\lesssim\|dy\|_2$.
The identical split applies to $(da_q)P_jv$ and the reciprocal,
with $E,Q'$ replacing $E^2,EQ'$. Absorb only the summable
tails by increasing $J_b$. Thus both differential directions
of L40-01c (6) hold, even with $Q'$ replacing $1+Q'$.
At no stage does the resulting $J_b$ constrain the data.

## 3. Commutation, concentration tests and summation

On each slice let $B_l=\sum_i 2^{-|i-l|/16}\sqrt{\mu_i}
\|P_iq\|_\infty$, $\widehat B_j=B_j+\mu_j^{-1/8}B$.
Both square norms cost $CB$. I use eq:st-coeff with either
first derivative, also truncated, and $\|P_l C\|_\infty
\lesssim\mu_l^{-1/2} B_l$ for smooth coefficients on annuli.
For $R'=P_j,\mathsf S_j$, $A^{00}=1$ leaves only terms
$[A,R']\partial_i dy$ with $i$ spatial. I tested the following
three regimes separately.

* For coefficient indices through $j-6$ only input near $j$
  survives, since the symbol is constant sufficiently far
  below $j$ and zero far above it. The kernel moment
  $O(\lambda^{-1})$ cancels the spatial derivative, leaving
  $O_b(\sqrt\lambda B M_b)$ after weighting. Using all lower
  inputs with a factor $\lambda^{1-b}$ on the differentiated
  wave here would fail on fixed low inputs for $b>1$.
* For coefficient indices $j-5$ through $j+4$ the input
  lies through $j+9$. The high coefficient has $L^2$ cost
  $C_b\lambda^{-1-b}Q'$ after subtracting the constant.
  Bernstein on each derivative of $dy$ costs at most
  $C\lambda^{3/2} Z$ summed through $j+9$. With output weight
  $C_b\lambda^b$ this gives $C_b\sqrt\lambda Q' Z$.
* For $l>j+4$ the high coefficient outside $R'$ costs
  $C_bQ'\sum_l\mu_l^{-1}$ after weighting. Inside $R'$, two
  opposite large frequencies can return even to the ball.
  The cost is at most
  $C_b\lambda^b BM_b\sum_{l>j+4}\mu_l^{1/2-b}
  \lesssim_b\sqrt\lambda BM_b$. This uses $b>1/2$.

These give (7), including $j=0$. For $y=q_\alpha$, $Z\lesssim B$.
Differentiating $DF=0$ gives $Dq_\alpha=-(\partial_\alpha
A^{\mu\nu})\partial_\mu q_\nu$. After $\mathsf S_j$ the same
return sum handles the inputs above $j+5$, since either
derivative block costs $O(\sqrt{\mu_l} B_l)$ in supremum.
Through $j+5$ place one derivative in supremum at cost
$C\sqrt\lambda B$ and the other in $H^b$. Commute by (7) and
expand $D\nu_j$ by the chain rule. Both additional truncated
derivatives obey those same bounds. Thus
$\|D\nu_j\|_{H^b}\lesssim_b\sqrt\lambda BQ'$, with $E$ replacing
$Q'$ at $\gamma$. Consequently (A) puts $f_j\cdot D\nu_j$
in $H^b$ at cost $C_b\sqrt\lambda\lambda^{-1/8} BQ'$.
Each remaining product is a derivative times a smooth
coefficient paired with $\mathsf S_j\partial q$.
Through $j+5$ both suprema cost $C\sqrt\lambda B_j$.
Above this range only the untruncated factor can remain high.
This proves $\|\mathcal B_j\|_{H^b}\lesssim_b Q'\sqrt\lambda
\widehat B_j$.

For $dc'_j=-f_j\cdot df_j$, the tail gives
$\|f_j\|_\infty\lesssim\lambda^{-1/2} B_j$. Use the tame rule
through $j+5$ on $df_j$, with supremum $C\sqrt\lambda B_j$
and $\|f_j\|_{H^b}\lesssim_b Q'/\lambda$. At higher $df_j$
index $l$ the $f_j$ frequencies through $l-5$ preserve annular
output. For all other pairs group by the $f_j$ index $k$.
The sum costs
$$
 C_b\sum_{k\ge j+2}\mu_k^b\|P_k f_j\|_2\sqrt{\mu_k}B_k
 \lesssim_b Q'\sum_{k\ge j+2}\mu_k^{-1/2} B_k
 \lesssim_b Q'\lambda^{-1/2} B_j .
$$
This proves the other high bound of (8). The low column is
eq:st-split, in particular the high returns to $\mathsf S_jdc'_j$
use $\sum_{k\ge j} B_k^2$.

For $c'_j$ the integrated versions of the two norms in (A)
cost $CE\lambda^{-5/8}B_j$ and $C_b Q'\lambda^{-3/4}B_j$
pointwise, by the improved tail supremum. Hence (7) at the
two orders is summable with at least $\lambda^{-1/8}$ to spare.
For $\mathcal B_j P_jy$ and $dc'_j P_jdy$ the low column of
(8) gives $CB^2\|P_jdy\|_2$ before weighting on annuli.
Use the output kernel of (A). Above $j$ the corresponding wave
suprema cost $C\lambda^{-1/2} Z_j$ and $\sqrt\lambda Z_j$,
respectively. Thus the sum costs $C_bQ'\sum_j\widehat B_j Z_j
\lesssim_b Q' BZ$. The ball height adds $C_b Q' BM_\gamma$.
Restore the exterior $A$ using (A) with the lower sums in
L39 §4. Altogether
$$
 \|\mathcal R\|_{H^b}\lesssim_b
 B^2 M_b+ Q'\big((B+B^2)M_\gamma+BZ\big).
$$
In particular the bound uses a square sum in $j$ on **both**
sides of the high products. A scalar supremum replacing the
$Z$ square norm would lose $\sqrt N$ on $N$ equally populated
entries, a sequence test only.

Apply (A) to $(H^{00})^{-1}$ and the inverse estimate to
$g=Dy$. The lower bound in §1 and Cauchy–Schwarz give on
each prefix $K'$ from $t_0$
$$
 \|Dy\|_{L^1_{K'}H^b}
 \lesssim_b \|L_qv\|_{L^1_KH^b}+Q_*F_\gamma+
                    \int_{K'} B(t)^2 M_b(t)\,dt .
$$
This also checks the proposed bound at the end of L40-03b.
Apply L40-01b (1) on the prefix with §2 at $t_0$.
Gronwall for $M_b$ costs at most $\exp(C_b\int_K B^2)$.
Reapply the free estimate on the full traversal, then §2
on paths. This yields $\|dv\|_{X_b}\lesssim_b F_b+Q_*F_\gamma$
without interchanging a time supremum and the square sum.

## 4. Difference and physical return

For a fixed pair of smooth compatible data interpolate the
initial heights and velocities. L27 bounds every fixed high
norm along this segment with constants allowed to depend on
the pair. For a parameter increment $\eta$, apply eq:cmp-solved
to $h=dv$ through $m+1$ spatial derivatives, $m>b+2$ integral.
The symmetrizer is $\operatorname{diag}(-H^{00},(H^{ij}))$
using the full inverse. Commutators place at least one
derivative on the smooth coefficients, so energy and the
solved row give $\sup_I(\|h\|_{H^{m+1}}+\|\partial_t h\|_{H^m})
\le C_{\rm pair}\eta$. The source eq:cmp-source has two
factors of $h$ before one divergence, hence costs
$C_{\rm pair}\eta^2$ in $L^1 H^b$, including its time term.
After summation the pair-dependent error is bounded by a
pair constant times the mesh. Take the mesh limit first.
The high trace on the segment is bounded by the two high
endpoint norms. Then use compatible cutoff data, L31 and
finite output sets before taking the full square norm.
This verifies (10) in both directions for constructed solutions.

For $A=b+1=s-1$, now the physical order, take any two
L35 solutions with $H^{A+1}\times H^A$ traces and
$G^i=(\phi_1^i,\partial_z\phi_0^i)$ of $H^r$ size at most
$M$, $Q(G^i)\ge q_0>0$. Write $D_*=G^1-G^0$, $W=\phi^1-\phi^0$,
$M_A=\sum_i\|G^i\|_{H^A}$ and $J=[-R/2,R/2]$ at the L39 radius. If $\|D_*\|_\infty$ exceeds
the fixed tolerance, splitting the Fourier integral as in L39
§6 bounds $\|D_*\|_{H^\gamma}$ below in terms of $M$ and the
tolerance. Equation eq:fl-flow on the fixed interval controls
the individual slope paths by $C_{M,q_0,A}M_A$.

Otherwise use $(\sigma,y)=X/R$, $V^i=G^i(R\,\cdot)$ and
$h^i=R^{-1}\phi_0^i(R\,\cdot)$. Use the groups of eq:st-charges
and eq:st-number and their common planes. In eq:st-trace the
subtracted heights are centered on $B_8$ after subtracting
$p'\cdot y$. The difference cancels the entire affine part,
including the velocity. No sample of $D_*$ occurs.

At input index $n$, output $l$, I get the same weighted
kernel as L40-01d for $a=\gamma,b,A$, integer $k>A$,
$$
 2^{-(k-a)(l-n)_+-(1+a)(n-l)_+}.
$$
For analysis before projection sum the squared localized
norms using disjointness within groups and bounded overlap
between them. With zero derivatives on the centered primitive
use Poincaré, and with positive derivatives use its gradient.
Taking $k$ derivatives therefore costs at most $C_k2^{kn}$
in norm. Invert at $l>n$. For $l<n$ the input is annular.
Represent each row as a divergence with symbol
$-i\xi/|\xi|^2$, moving the derivative to the cutoff or
output, at cost $C2^{l-n}$. The primitive itself and the
subtracted local mean have square-summed local cost
$C2^{-n}\|P_nV\|_2$ by annular inversion and overlap.
This covers $l=0$. For synthesis use
$\sum_{D'}|\partial^m\Pi_{D'}|^2\lesssim_k1$ for $m\le k$
and Cauchy–Schwarz before projection, followed by the same
derivative or divergence argument. Bound the time supremum
by the separate suprema at fixed input band. Both tails of
the kernel are summable. This justifies truncation limits
and all noninteger orders.

On nonzero singleton planes the removed individual affine
cost is $C_A|p|$ by centering. Its square sum is bounded by
$C_{A,R}\|G^0\|_{H^r}^2$ by local $H^r$ embedding and the same
analysis estimate for a simple cutoff. Thus the individual
high input is charged to $M_A$ without an additive constant.
For the product in (10) use $\|uv\|_{\ell^2(D')}\le
\|u\|_{\ell^2(D')}\|v\|_{\ell^2(D')}$ after the separate
square summations of L40-01d (2).

The chart $(t,x)=(n_p\sigma,D_p(y+\beta_p\sigma))$ gives
$n_p^{-1}(f_1-\beta_p\cdot\partial_y f_0)$ at $D_p^{-1}x$
on launch and $n_p q_{\rm t}+(D_p\beta_p)\cdot q_{\rm sp}$
on return. Here $dt=n_p d\sigma$, $0<c'\le n_p\le1$,
$dx=(\det D_p)dy$, $\det C_p=\sqrt{Q_p}$. The weak integral
factor is $R^3/\sqrt{Q_p}$ after one test derivative. With
physical slope $(v,w)$ the lapse, shift and density are
$\sqrt{Q/(1+|w|^2)}$, $vw/(1+|w|^2)$ and $\sqrt Q$.
The chart has margin $3Q_p/4$ or better. The spatial frequency
map $D_p^T$ has uniform finite overlap in both directions,
including the ball. Translation is isometric on each slice.
L33 Lemma 7 applies as in L39 §6, since both slopes are
locally $H^r$ with the requisite block bounds by localization.
Equality from $B_{4R}(Ri)$ reaches $B_{4R-|\tau|}(Ri)$,
containing the scaled $B_2$ synthesis supports on both halves.
Fixed dilation costs a shift on annuli and finitely many
low outputs.

If a lower reserve shrinks the local radius, L35 on the original
interval gives a common margin and uniform $H^r$ size depending
only on lower parameters. Restart at a bounded number of faces
with these parameters. Uniqueness identifies the paths.
L39 on the original interval controls the restarted lower
difference and L35 controls each high size by $C_{M,q_0,A}M_A$.
Thus successive $X_b$ bounds propagate with a fixed multiplier
and additive $C_{M,q_0,A}M_A\|D_*\|_{H^\gamma}$ at each step.
The global square path norm is bounded by the sum over pieces.
This gives on the claimed $J$
$
 \|d_XW\|_{X_b(J)}\lesssim_{M,q_0,A}
    \|D_*\|_{H^b}+M_A\|D_*\|_{H^\gamma}.
$ Recover the height by
annular inversion and integrate $P_0\partial_\tau W$ once from
zero. The initial ball is indispensable by the broad bump
test in L39 §6.

## 5. Limits of the finding

At the affine solution $q=0$ the signed error vanishes, and
the inverse is the identity. A time supremum after the square
sum would miss disjoint unit bursts in $N$ weighted output
bands by a factor $\sqrt N$. This sequence test explains
the blockwise ordering in §§2–4.

For the exact test use eq:st-null and the first launch of
eq:st-launch. In the matched model $v(h)^2+(h+cv(h))^2=1$
makes $du_h$ null, so $\Theta$ proportional to $du_h^2$ has
zero trace and $Q=D_h^2>0$. The cutoffs preserve $Q(G)\ge1$.
The matched data agree on $B_3$, giving the model on
$B_{3-|\tau|}$. The mismatch costs
$O(|h|\delta_j\mu_j^{-r})$ in slope $L^2$ by L39 §7.
At fixed small high-wave amplitude $\delta_j=\delta$ the
compact exact example eq:st-power, with $|h|\simeq\mu_j^{-1}$
in a fixed smooth velocity direction, costs at least
$c\delta\mu_j^{b-\gamma}$ after division by $|h|$. This tests
removal of the high factor. The launch has high size of order
$1+\delta_j\mu_j^{b-\gamma}$ up to fixed constants. Reducing
$\delta_j$ to $\delta\mu_j^{-(b-\gamma)}$ keeps that size bounded
and still rules out increasing the output order by any positive
power in the same bound.

A first unsupported strengthening would replace the low input
in the high coefficient term by $H^{5/8}$. Even the free
observation used in this proof would then require
$$
 \|Z\|_{L^2_K}\lesssim\|dy(t_0)\|_{H^{5/8}}\qquad (Dy=0).
$$
The coarse count in eq:st-observe with only a uniform bound
on $R'_j$ allows a loss $\sqrt{1+j}\,\mu_j^{1/24}$ on matched
bands. This is a limitation of this estimate. It gives no
counterexample to the stronger comparison.

| Local input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1) | 106394EE7625 |
| [Normal draft](L40-01c-normal.md) | (1)–(10) | 9E1BE6B2BC7A |
| [Physical draft](L40-01d-physical.md) | (1)–(2), restart | 6EB3A342C2C1 |
| [Free estimate](L40-01b-free.md) | (1)–(3) | 8D563F004A15 |
| [Free review](L40-03b-free.md) | Finding, final question | D78648E3E7DE |
| [Conventions](../notes/notation.md) | Chart and norms | F19C3033D2F3 |
| [Construction](../tex/construction.tex) | Lemma 4 | CF0679C22C1B |
| [Comparison](../tex/comparison.tex) | §2, eq:cmp-solved, eq:cmp-source | 55FF8359763C |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-solved | 7E3A111AEA50 |
| [Cones](../tex/local.tex) | Lemma 7 | 3336B178A42D |
| [Assembly](../tex/assembly.tex) | §4 | A0A8C1491A0F |
| [Flow](../tex/flow.tex) | Lemma 1, eq:fl-flow | 7D2DE3FFE08C |
| [Stability](../tex/stability.tex) | §§2–7, eq:st-observe, eq:st-coeff, eq:st-jacobi, eq:st-split, eq:st-absorb, eq:st-analysis, eq:st-synthesis, eq:st-power | 8EB95FB7CF9D |
