# L40-02c · The lower factor at one half

26 December 2026 · [Question](L40.md) · [Tensor calculation](L40-01-energy.md)
· [Normal transfer](L40-01c-normal.md) · [Physical transfer](L40-01d-physical.md)

**Additional claim for review.** Use $r=7/4$, $\gamma=3/4$,
$b=A-1>\gamma$ as in L40. Define the inhomogeneous norms
$$
 \|g\|_{\mathcal Y}=\sum_{j\ge0}\mu_j^{1/2}\|P_j g\|_2,\qquad
 \|g\|_{\mathcal Y[K]}=\sum_{j\ge0}\mu_j^{1/2}\sup_K\|P_j g(t)\|_2.
$$
The first is $B^{1/2}_{2,1}$. Under the L40 hypotheses I obtain
$$
 \begin{aligned}
 \|d_X W\|_{\mathcal Y[J]}&\lesssim\|D_*\|_{\mathcal Y},\\
 \|d_X W\|_{X_b(J)}
   &\lesssim_b \|D_*\|_{H^b}+M_A\|D_*\|_{\mathcal Y}.
 \end{aligned}                                                       \tag{1}
$$
Constants allow $M,q_0$ and fixed profiles. Height at $b+1$
costs the same plus the initial height ball. This proof uses
the tensor estimate L40-01 (2) and the lower-threshold proof
L39. It does not use any conjectured endpoint bound for
backgrounds at height order $8/3$.

Work first in the smooth common chart and graph class of
L40-01c, with its notation for $q=dF$, $\mathbf g_q$, $H$,
$D=(H^{00})^{-1}\square_{\mathbf g}$, $a_q$, $L_q$,
$\mathcal P y=a_qv$ and (2) there. Thus $Q\ge3Q_p/4$,
$T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$,
$n\,dt\,d\mu_g=(a_0/a_q)\,dt\,dx$ and $dx,dt$ give positive norms.
Use a closed half $K$ from zero and its prefixes. Set
$$
 \begin{gathered}
 E=\|q\|_{X_{7/4}}+\|\partial q\|_{X_{3/4}},\quad
 Q'=\|q\|_{X_{b+1}}+\|\partial q\|_{X_b}
       \lesssim_b\|q(0)\|_{H^{b+1}},\\
 F_{\mathcal Y}=\|dv(0)\|_{\mathcal Y}+\|L_qv\|_{L^1_K\mathcal Y},
 \qquad F_b=\|dv(0)\|_{H^b}+\|L_qv\|_{L^1_K H^b}.
 \end{gathered}
$$
The desired plane estimates are
$$
 \|dv\|_{\mathcal Y[K]}\lesssim F_{\mathcal Y},\qquad
 \|dv\|_{X_b(K)}\lesssim_b F_b+Q' F_{\mathcal Y}.                    \tag{2}
$$
The threshold on $\|q(0)\|_{H^{7/4}}$ below is independent of $b$.

## 1. The lower inputs and the observation

For an initial velocity, spatial gradient and divergence
source projected at $k$, solve the vertical equation as in
L39 §2. L28 eq:jac-increment and L39 eq:st-plane give
for each output $j$ the cost
$$
 C\min(1,2^{(3/4)(k-j)})
       (\|P_kdv(0)\|_2+\|P_k L_qv\|_{L^1_K L^2})
$$
for $dv$ in $L^\infty_K L^2$ after $P_j$. Weighting by
$\mu_j^{1/2}$ leaves two summable tails of orders $1/2,1/4$
relative to $\mu_k^{1/2}$. This proves the first part of (2)
for the original equation by linearity. It also proves
$\|dy\|_{\mathcal Y[K]}\lesssim F_{\mathcal Y}$.
Indeed for $dy$ the order $3/4$ bound is L40-01c (3).
At order zero $\|d(a_qv)\|_2\lesssim\|dv\|_2$ by
$\|da_q\|_3\lesssim E$ and Sobolev. Moreover
$\|d(\mathcal P-1)y\|_2\lesssim E^2\|dy\|_2$ since
$\sum_j\|f_j\|_\infty\lesssim E$, $\|df_j\|_3\lesssim E$,
$\|P_jy\|_6\lesssim\|dy\|_2$. These are L39 §4 normals
$f_j$, with $dc'_j=-f_j\cdot df_j$. Absorb at a fixed small
threshold. Both maps are linear for the fixed graph, with
the $L^6$ representatives. Use finite input sums first and
pass blockwise by the order zero bounds.

Use now the stronger L25 count with
$$
 \sigma=5/8,\quad \beta=8/13,\quad\alpha=3/13,\quad
 \gamma_\sigma=77/104,\qquad \gamma-\gamma_\sigma=1/104 .
$$
Write
$$
 B=B_\sigma=\|(\mu_j^\sigma\|P_jq\|_\infty)_j\|_2,\qquad
 Z=\|(z_j)_j\|_2,\qquad z_j=\mu_j^{-\sigma}\|P_jdy\|_\infty .
$$
The original $B_{1/2}$ is bounded by this $B$.
By L25 Lemmas 1 and 3, for a fixed small threshold we have
$\|B\|_{L^2_K}\lesssim\|q(0)\|_{H^r}$ and the number of
pieces at $\lambda=\mu_j$ is $O(1+\lambda^\alpha)$.
For the free scalar we have
$$
 \|Z\|_{L^2_K}+\|dy\|_{X_{1/2}(K)}
 \lesssim \|dy(0)\|_{H^{1/2}}+\|Dy\|_{L^1_KH^{1/2}}.               \tag{3}
$$

To see this apply L24 eq:trf-goal on these pieces to $dy$
and the contracted Hessian covectors $G$ of L39 §2.
For homogeneous data at $u$ in band $k$ their energies
including divergence and curl on $K$ cost $C E_k$ and
$C\mu_k E_k$ respectively by L39 eq:st-triple, where
$E_k=\|P_kdy(u)\|_2$. This step still uses $B_{1/2}$.
The recovery of $\partial_xdy$ from $G$ in eq:st-count
costs the same commutator error $C\lambda B_{1/2}\mu_k E_k$
in spatial supremum, with no factor counting intervals.
After inversion on the output annulus the two observation
bounds thus give
$$
 \|P_jdy\|_{L^2_KL^\infty}
 \lesssim \lambda^{1+\alpha/2}\sqrt{1+j}
                 \min(1,\mu_k/\lambda) E_k .
$$
This allows both signs, off-band returns, all curl entries
and arbitrary starting $u$. Use order zero and Bernstein on
the ball. After weighting, the factor
$\sqrt{1+j}\lambda^{1+\alpha/2-\sigma-1/2}=
\sqrt{1+j}\lambda^{-1/104}$ is bounded. Sum the remaining
kernel $2^{-|k-j|/2}$ in the difference index. The energy
part follows from the same two energies. Integrate the free
impulses as in L39 to obtain (3). Using $\sigma=1/2$ and
the corresponding length count here would leave positive
power $1/6$ before the logarithm.

## 2. The normal source with the new weights

Use $M_a=\|dy(t)\|_{H^a}$, $L=M_{1/2}$,
$d=1-\sigma=3/8$ in this section. Put
$B_j=\sum_i2^{-|j-i|/16}\mu_i^\sigma\|P_iq\|_\infty$,
$\widehat B_j=B_j+\mu_j^{-1/8} B$.
Then $\|\widehat B\|_{\ell^2}\lesssim B$. For
$C=C(q,\mathsf S_jq)$ smooth,
$$
 \|P_l(C\partial q,C\mathsf S_j\partial q)\|_\infty
   \lesssim\mu_l^d B_l,\qquad
 \|P_l C\|_\infty\lesssim\mu_l^{-\sigma} B_l\quad(l\ge1).
$$
Indeed in the increment proof of eq:st-coeff sum
$\min(1,\mu_i|x|)\|P_iq\|_\infty$ against the rescaled
kernel. For the first bound the $L^{3/2}$ kernel norm gains
a factor $\mu_l$ before pairing with $\|\partial q\|_3$.
Use the solved time row first on spatial derivatives and then
commute again. Consequently $\|f_j\|_\infty\lesssim
\lambda^{-\sigma} B_j$.

For $a=b$ and $a=1/2$ the commutators with $R=P_j,\mathsf S_j$
satisfy
$$
 \begin{aligned}
 \|[D,R]y\|_{H^b}
    &\lesssim_b\lambda^d BM_b+\lambda^\sigma Q' Z,\\
 \|[D,R]y\|_{H^{1/2}}
    &\lesssim\lambda^d(BL+E Z).
 \end{aligned}                                                       \tag{4}
$$
The coefficient through $j-6$ in $[A^{\alpha\beta},R]\partial_i dy$
uses its gradient bound $C\lambda^d B$, the kernel first
moment and $dy$ at comparable frequency. Here $A=H/H^{00}$
in a coefficient and $A^{00}=1$. For coefficient $l>j+4$
inside the projection sum
$\lambda^a B M_a\sum_{l>j+4}\mu_l^{d-a}$, convergent also
at $a=1/2$. For indices near $j$ and higher ones outside the
projection use $\|\partial_i\mathsf S_{j+C}dy\|_\infty
\lesssim\lambda^{1+\sigma}Z$. The weighted coefficient sum
is bounded by $C_b\lambda^{-1}Q'$ or
$C\lambda^{1/2-7/4}E$ respectively. The latter gives
$1+\sigma+1/2-7/4=d$. Smooth constants commute.
For $y=q_\alpha$ the differentiated lower sum costs instead
$C\lambda^{1+d}B$, giving $C_b\lambda^d B E_a$ for the
commutator in $H^a$, $a=\gamma,b$, with $E_\gamma=E$, $E_b=Q'$.

In L40-01c (8) the two high bounds become
$$
 \|\mathcal B_j\|_{H^a}\lesssim_b E_a\lambda^d\widehat B_j,\qquad
 \|dc'_j\|_{H^a}\lesssim_b E_a\lambda^{-\sigma}\widehat B_j
                 \quad (a=\gamma,b).                               \tag{5}
$$
In fact $\mathsf S_jDq$ uses the same high return kernel
$\lambda^a\sum_{l>j+5}\mu_l^{d-a}$ and the low supremum
$\lambda^dB$. Combine with (4) for the graph and the chain
rule as in L40-01c §3 to bound $D\nu_j$ by $C_b E_a\lambda^d B$.
Use the original L40-01c (4)–(5) with lower $\gamma$ for
$f_j\cdot D\nu_j$, giving the additional $\lambda^{-1/8}$.
The remaining products with one $\mathsf S_j\partial q$
use the low supremum $C\lambda^d B_j$ for both low factors
and annular outputs for a single high factor. For $dc'_j$
the low $df_j$ costs $C\lambda^d B_j$ and $f_j$ costs
$C_b\lambda^{-1} E_a$ in $H^a$. Use its supremum when
$df_j$ is highest and separated. The remaining high sum
costs $C_b E_a\sum_{k\ge j+2}\mu_k^{d-1}B_k$ as in L40-01c.
This proves (5). Retain the second column of L40-01c (8)
with $B_{1/2}\le B$.

Put $s_0=13/8$. The product rule needed at high order is
$$
 \|Cg\|_{H^b}\lesssim_b \|C\|_{H^{s_0}}\|g\|_{H^b}
                   +\|C\|_{H^{b+1}}\|g\|_{H^{1/2}} .               \tag{6}
$$
Count a constant part only in the first term. A lower $g$
through $l$ costs $C\mu_l\|g\|_{H^{1/2}}$ in supremum.
This proves (6) by the two paraproducts with the summable
output kernel of L40-01c (4), also with $X$ norms.
At order $1/2$ the first term alone suffices. On slices
the tame product rule gives
$$
 \|c'_j\|_{H^{s_0}}\lesssim E\lambda^{-\sigma-1/8}B_j,\qquad
 \|c'_j\|_{H^{b+1}}\lesssim_b Q'\lambda^{-\sigma} B_j .
$$
Apply (4),(6) to the commutator sum in L40-01c (2).
The high coefficient on the lower commutator costs the
summable $\lambda^{d-\sigma}$. For the remaining terms
pull the outside matrix $A$ out first. Their low parts
cost $C B^2\|P_jdy\|_2$ on annuli before weighting.
For the high part of $\mathcal B_j$ use (5) times
$\|P_j y\|_\infty\lesssim\lambda^{\sigma-1}z_j$,
and for the high part of $dc'_j$ use (5) times
$\lambda^\sigma z_j$. Sum $\widehat B_j z_j$ by
Cauchy–Schwarz. At the lower output order $1/2$ use (5)
at $\gamma$ on the high parts. For the height ball use
$\|P_0 y\|_\infty\lesssim L$ from Sobolev. Restoring $A$
by (6) thus gives
$$
 \begin{aligned}
 \|\mathcal R\|_{H^{1/2}}&\lesssim
                (B^2+E B)L+E B Z,\\
 \|\mathcal R\|_{H^b}&\lesssim_b
                B^2 M_b+Q'\big((B+B^2)L+ B Z\big).
 \end{aligned}                                                       \tag{7}
$$

At order $1/2$ the inverse of $\mathcal P$ is bounded by
smallness since $\sum_j\|c'_j\|_{H^{s_0}}\lesssim E^2$
by the path bounds of L40-01c. The other smooth multipliers
are bounded. Use the first line of (7) in the source identity,
(3), and the $\mathcal Y[K]$ estimate of §1.
Absorb $CE\|B\|_{L^2_K}\|Z\|_{L^2_K}$ by reducing the
lower threshold once. This proves
$$
 \|Dy\|_{L^1_K H^{1/2}}+\|Z\|_{L^2_K}
                 +\|dy\|_{\mathcal Y[K]}\lesssim F_{\mathcal Y}.     \tag{8}
$$

## 3. The free high estimate with a lower Sobolev norm

Write $J_a=\|dy(u)\|_{H^a}+\|Dy\|_{L^1_K H^a}$ with
$u$ any starting time in $K$. I claim
$$
 \|dy\|_{X_b(K)}\lesssim_b J_b+Q' J_{1/2}.                          \tag{9}
$$
Take $Dy=0$, $z=dy$, $b=m+\delta$, $m=\lfloor b\rfloor$,
$0\le\delta<1$. For $m=0$ use L40-01 (2) directly for
the divergence-free closed gradient. For $m\ge1$ apply the
same estimate with the tensor-valued form
$T_m=\mathbf D^m z$ at order $\delta$. Its source terms
are those of L40-01 (5), with total order $m+1$ and at
least two differentiated graph factors. This includes the
commuted time rows and the Gauss terms.

Use the sum in L40-01 (6) with the new weights.
At highest frequency $\mu_k$ on $z$ leave a derivative
on each of two lower graph factors. Their summed cost is
$C\mu_k^{2d}B_k^2$. Including the top power
$\mu_k^{-1}$ gives $\mu_k^{2d-1}\le1$.
At highest frequency on $q$, leave one derivative on
the second graph factor and keep the undifferentiated $z$.
Their cost is $C\mu_k^{d+\sigma}B_k\widetilde z_k$ with
$\widetilde z_k=\sum_{l\le k}2^{-\sigma(k-l)}z_l$ and
$z_l=\mu_l^{-\sigma}\|P_l z\|_\infty$.
This cancels $\mu_k^{-1}$ exactly. Remaining graph sums
use the uniform $H^r$ bound. The coefficients of $q$ multiply
$X_\delta$ and $H^\delta$ as in L40-01 §3. Thus
$$
 \|\mathscr D T_m(t)\|_{H^\delta}
             \lesssim_b B^2 M_b+Q' B Z,                            \tag{10}
$$
where $\mathscr D$ on this exterior degree is precisely
divergence plus curl with the other slots covariant.

For reconstruction the terms with no differentiated $q$
have the same bounds as in L40-01. In the other products,
of total order $m$, when $z$ is highest the lower derivative
of $q$ costs $O(\mu_k^{3/4}E)$, giving the same summable
$C_b(1+k)^{1/2}2^{-k/8} E\|z\|_{X_{b-1/8}}$.
When $q$ is highest there is no spare power to absorb
$\sqrt{1+k}$ at $\delta=0$. Instead place the lower $z$
sum, after moving derivatives to the highest frequency,
in $L^4$ by Bernstein at cost
$$
 C\sum_{l\le k}\mu_l^{3/4}\sup_K\|P_l z\|_2
 \lesssim \mu_k^{1/4}\|z\|_{X_{1/2}(K)} .
$$
The top $q$ is in $L^2$, the others in supremum.
At output $j\le k+C_m$ use Bernstein from $L^{4/3}$ to
$L^2$, costing $C\mu_j^{3/4}$. Including the weight
$\mu_j^\delta$ leaves the summable kernel
$2^{-(3/4+\delta)(k-j)}$ against
$\mu_k^{b+1}\sup_K\|P_kq\|_2$ times $\|z\|_{X_{1/2}}$.
Remove smooth coefficients before projecting the pure products,
then restore by their $X_\delta$ multiplier bound. This also
proves the initial conversion on a singleton.

Since $b-1/8>1/2$ for $m\ge1$, interpolate the remaining
lower $z$ term as in L40-01 §3. Apply (3) with starting time
$u$ and Gronwall with (10) on each prefix. This proves (9)
for homogeneous waves, absorbing a term $C_bJ_{1/2}$ in
$C_bJ_b$. For arbitrary forcing integrate the homogeneous
waves launched with zero height and velocity $Dy(u')$ from
each source time $u'$ as in L40-01b §4. The same $Q'$ works
on every restriction. This proves (9).

## 4. High inversion, summation and physical comparison

Use the two norms in (6) also for paths. For $c'_j$ the
$X_{s_0}$ norm costs $C E^2\lambda^{-1/4}$ and
$X_{b+1}$ costs $C_b Q'E\lambda^{-1/4}$ by the high tail
in supremum and the tame rule. Thus (6) applied to
$\sum_j c'_jP_jg$ gives the inverse estimate of L40-01c (6)
with $1/2$ in place of $\gamma$, choosing the tail for the
first coefficient small depending on $b$. For the extra
term $\sum_j dc'_j P_j y$, $X_b(dc'_j)\lesssim_b EQ'$
as in L40-01c §2. Above $j$ on the coefficient,
sum against $\|P_jy\|_\infty$ bounded on annuli by
$C\mu_j^{1/2}\|P_jdy\|_2$ with the time supremum.
The sum is now bounded by $\|dy\|_{\mathcal Y[K]}$,
which explains the choice of trace norm.
At or below $j$ on the coefficient use its $H^\gamma$
size $O(E^2)$ and Bernstein, costing
$C_b E^2\mu_j^{-1/4}\|P_jdy\|_{X_b}$ on annuli.
Split high and low indices as in L40-01c (6). The height
ball uses $L^6$ and bounded frequency. For $d(a_q v)$ and
the reciprocal use (6) on the derivative of the height and
the same split for the term with the differentiated coefficient.
Consequently, in either direction between the high norms of
$dy$ and $dv$ we pay an additional
$$
 C_b(1+Q')\big(\|dy\|_{\mathcal Y[K]}+\|dv\|_{\mathcal Y[K]}\big).
$$
This is valid also at the starting time.

By (6)–(8), inversion on $Dy$ and the second line of
L40-01c (2) for the source, on every prefix $K'$ we get
$$
 \|Dy\|_{L^1_{K'}H^b}\lesssim_b
 F_b+(1+Q')F_{\mathcal Y}+\int_{K'}B^2 M_b\,dt .
$$
Apply (9), (8) and Gronwall, then return to $dv$.
Since $F_{\mathcal Y}\lesssim_b F_b$, this proves (2).
For the finite comparison telescope the same small compatible
segment as in L40-01c §5. The quadratic source bound in
$L^1 H^b$ there controls both input norms, and the fixed
higher constants disappear with the mesh. Pass by L31.
This gives the two comparison estimates on one plane.


Apply L40-01d with $1/2$ in the analysis and synthesis
kernels for the lower estimate. The groups are finite in
number with a bound depending only on $M,q_0$ and fixed
profiles. At each group use the single-group kernels and
Young in $\ell^1$ with weight $\mu_l^{1/2}$, then sum over
groups. The spatial chart, translation, inhomogeneous dilation
and both time halves preserve these estimates up to fixed
constants. Use the estimate at $b$ for the other input,
the individual $H^A$ estimates there for $Q'$ and the same
cones before synthesis. In the case of large separation,
$\|D_*\|_{\mathcal Y}$ bounds $\|D_*\|_2$ and is thus
bounded below as in L40-01d. Individual $X_r$ and $X_A$
bounds suffice for the two conclusions respectively. Iterate
the first estimate of (1) at the lower restarts, then the
second with these new lower inputs as in L40-01d. The height
ball is integrated once. This proves (1).

## 5. A threshold for logarithmic Sobolev weights

For the second input in the high estimates (1),(2) use
$$
 \|g\|_{\mathcal H_\rho}=
 \|\langle\xi\rangle^{1/2}(1+\log\langle\xi\rangle)^\rho
                         \widehat g(\xi)\|_2.
$$
Cauchy–Schwarz gives $\mathcal Y$ cost at most
$C(2\rho-1)^{-1/2}\|g\|_{\mathcal H_\rho}$ for
$1/2<\rho\le1$, and monotonicity gives the other larger powers.
The same argument applies inside the time integral for forcing.

Conversely, use L40-02b (6),(8) with the clock correction of
L40-03a throughout ($t=\tau$, $t_*=\tau_*$, no $d_p^{-1}$
on the velocity). The uniform high estimates with
$\mathcal H_\rho$ as the lower input fail for $\rho\le1/2$.
Even for $1/2<\rho\le1$ take
$K=\lceil\exp(1/(2\rho-1))\rceil$ in that test, so
$S_K\asymp(2\rho-1)^{-1}$. Its input has
$\mathcal H_\rho$ norm $O(K^{\rho-1/2})=O(1)$ by its annular
formula. The compact cutoff and fixed linear change have
uniform bounds for this range by the same convolution proof
as there (increase the polynomial exponent to three).
The extra forcing coefficient costs $O_K(d\lambda)$ uniformly
since $H^1$ dominates these weights. Take the smooth quotient
or time cutoff limit first, then $\lambda\to\infty$ at fixed
$K$. With $d=\varepsilon\lambda^{-r}$ the fixed $O_K(1)$
high input is negligible against $d\lambda^A$.
The lower bound for the best uniform constant is therefore
$c(2\rho-1)^{-1/2}$ on a fixed admissible class containing the
test, also for the common-plane homogeneous and forced versions.

In the Besov scale the same test costs at most
$C_p S_K^{-1/2}$ in $B^{1/2}_{2,p}$ for $p>1$ by
$\|(1/k)_{k\ge1}\|_{\ell^p}<\infty$. The linear changes
have finite band overlap, the cutoff has the single multiplier
kernel of L40-01d and the small extra forcing term is controlled
by $H^1$. This rules out these relaxations as well.

## First question at lower background order

For $5/3<r'<7/4$ with fixed $A>7/4$, can (1) hold with
time and constants based on $H^{r'}$ in place of $H^r$?
Using a variable $\sigma$ and the same count in (3) needs
$1+\alpha/2-\sigma<1/2$, $\alpha=(1-\sigma)/(1+\sigma)$,
hence $\sigma>(\sqrt5-1)/2$. The lower coefficient outside
the projection in (4) would require
$1+\sigma+1/2-r'\le1-\sigma$. Together they force
$r'>\sqrt5-1/2$ for this argument. This is a restriction
of the calculation. No failure of (1) at such backgrounds
has been derived.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Question](L40.md) | (L40.1) | 106394EE7625 |
| [Tensor estimate](L40-01-energy.md) | (2), (5)–(6) | 63B6986F62A9 |
| [Tensor audit](L40-03-energy.md) | energy and reconstruction | 5722B26FDFD1 |
| [Free comparison](L40-01b-free.md) | §4 | 8D563F004A15 |
| [Normal reduction](L40-01c-normal.md) | (2)–(8), §5 | 9E1BE6B2BC7A |
| [Physical reduction](L40-01d-physical.md) | (2) and restarts | 6EB3A342C2C1 |
| [Focusing test](L40-02b-focus.md) | (6), (8) | 7EF5E8373493 |
| [Clock correction](L40-03a-sharp.md) | physical launch | 985BBFEB56F1 |
| [Counting](../tex/counting.tex) | eq:cnt-scales, eq:cnt-fixed, eq:cnt-trace | 4B6C648D4DDB |
| [One-form transfer](../tex/transfer.tex) | eq:trf-goal | CD946C94DD26 |
| [Forced estimate](../tex/jacobi.tex) | eq:jac-increment | 6EC8BB96984C |
| [Comparison](../tex/stability.tex) | eq:st-plane, eq:st-count, eq:st-absorb | 8EB95FB7CF9D |
| [Limits](../tex/completion.tex) | smooth approximation | 7E3A111AEA50 |
