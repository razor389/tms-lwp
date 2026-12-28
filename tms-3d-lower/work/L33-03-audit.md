# L33-03 · Independent review of local extension and comparison

26 December 2026 · [Card](L33.md) · [Extension](L33-01-extension.md)
· [Target](L33-02-target.md) · [Manuscript](../tex/local.tex)

**Findings.** I reconstructed the time equation, extension and
fixed-target argument from the card and reviewed inputs before
reading the L33 calculations. Both (L33.1) and (L33.2) are
supported, as are Lemmas 1–4 in §§1–5, including both norms of
Lemma 3. The full weighted extension has no extra uniform logarithmic
gain. Its Sobolev part gains $(1+K)^{-1/6}$, sharply. The later
argument for a competitor without the weight has separate review.

## 1. Traces

Use physical $X=(\tau,z)$ and Lebesgue measure. For each of two
distributional graphs take $P=d_X\phi=(v,w)$,
$Q=1+|w|^2-v^2\ge q_*>0$ almost everywhere and
$\partial_\alpha(Q^{-1/2}m^{\alpha\beta}P_\beta)=0$.
On compact subcylinders of positive duration through any included
faces take local $L^\infty_\tau H^r_z$ bounds, $5/3\le r\le7/4$.
For comparison assume also a local essential bound on
$Z=\|(\sqrt{1+l}\,2^{5l/3}\|P_l\cdot\|_2)_l\|_{\ell^6}$
on **both** slopes when $r=5/3$. Use $M\ge1$ bounding
$A_r(\zeta P)$ with $\zeta=1$ on $B_{4R}(z_*)$. No time
supremum moves inside these sums. For $s>8/3$ take
$r=\min(s-1,7/4)$. Continuous local $H^{s-1}$ slopes with
pointwise timelikeness give the bounds and margin by compactness.

Set $D=1+|w|^2$. The signed flux component $\pi=-v/\sqrt Q$ gives
$$
 \partial_\tau(\pi,w)=(-\operatorname{div}_z(w/\sqrt Q),\partial_z v),
 \qquad v=-\pi\sqrt{D/(1+\pi^2)} .
$$
The spatial chain rule holds on almost every slice by approximation
in $H^1$ and uniformly on larger balls, extending coefficients off
the compact range. Integrate the bounded local $L^2$ right side
against interior tests, fixing the constant by a good slice.
The inverse is Lipschitz on bounded sets. This gives Lipschitz
$L^2$ traces through both faces. Truncate the Sobolev integral
and block list, pass from good times and then exhaust to recover
the **sum** of the bounds. Density and interpolation give weak
continuity in $H^r$ and strong continuity in $H^b$, $3/2<b<r$.
The joint representative keeps the margin and curl. Integrating
continuous gradients on convex subcylinders gives the $C^1$ height.

The right side is now continuous in $L^2$. The inverse Taylor
remainder divided by $|h|$ costs
$C\|\delta(\pi,w)\|_\infty\|\delta(\pi,w)/h\|_2=o(1)$.
Thus $P$ has a continuous $L^2$ time derivative, one-sided at
the faces. Multiplying the first equation by $Q^{3/2}$ gives
$$
 -D\partial_\tau v+vw_i\partial_i v
   =-Q\partial_iw_i-vw_i\partial_i v+w_iw_j\partial_iw_j .
$$
Both mixed terms are positive in the solved row
$\partial_\tau P=\mathcal F(P)=\mathsf A^i(P)\partial_iP$.
Indeed $H=(m+P\otimes P)^{-1}$ has $H^{00}=-D/Q$,
$H^{0i}=vw_i/Q$. L33-02 uses $-\pi$ and gives the same equation.

For the additional bounds of the notes, localize the argument of
$\mathcal F$ by a larger cutoff. The coefficients extend to all
real slopes since the denominator is $D$. Differentiating successive
truncation differences zero or two times costs
$C(M)2^{(1+m)l}\|P_l(\zeta P)\|_2$, $m=0,2$, by putting the one
difference block in $L^2$. This gives the L32 kernel
$2^{-(3-b)(i-l)_+-(b-1)(l-i)_+}$ from input order $b$ to output
order $b-1$, including $i=0$. At $b=r$ obtain Lipschitz continuity
in $H^{r-1}$. The temporal modulus follows by summing
$C\sum_l2^{-(r-3/2)l}\min(1,2^l|h|)$ block by block. At equality
the unweighted top tail from $l\ge k$ is at most
$C(1+k)^{-1/6}Z$ by Hölder, giving $H^{5/3}$ continuity there.
Strong local $A_r$ continuity follows in §4 below.

## 2. Spatial extension

Put $\rho=r-3/2$, $0<R\le1/2$, $K=\lfloor\log_2(1/R)\rfloor$,
$V=\zeta P$, $p=P(\tau,z_*)$, $y=(z-z_*)/R$,
$d_l=2^{rl}\|P_l V\|_2$. Then $|p|\le C_{\rm emb}M$, $Q_p\ge q_*$.
On $B_3(0)$ take the centered height
$H_0=R^{-1}(\phi(\tau,z_*+Ry)-\phi(\tau,z_*))-p_{\rm sp}\cdot y$
and $E=(\chi_*(v(\tau,z_*+Ry)-p_0),\partial_y(\chi_*H_0))$.
Here $\chi_*=1$ on $B_2$, supported in $B_3$. The velocity is
prescribed separately in increasing physical time. Both perturbation
data vanish for an affine graph.

For the scalar check (A9), split the Fourier integral with volume
$s^2ds\,d\omega$ at $1/R$. Up to two derivatives of the cutoff
exponential difference cost $CRs$ below. Cauchy–Schwarz against
$\|V\|_{\dot H^r}$ costs $R(\int_0^{1/R}s^{4-2r}ds)^{1/2}$ below,
and $(\int_{1/R}^\infty s^{2-2r}ds)^{1/2}$ for the high constant.
Both are $O(R^\rho)$. The high field rescales above unit frequency
before cutoff, so homogeneous scaling suffices there.

For the weighted calculation the order $r$ output at $i$ costs
at most $C R^\rho d_l$ times the entries below.

| Spatial contribution | Factor |
|---|---|
| Centered $l<K$, including the ball | $2^{-(1-\rho)(K-l)}2^{-(2-r)i}$ |
| High constant, $n=l-K\ge0$ | $2^{-\rho n}2^{-(2-r)i}$ |
| High field after cutoff | $2^{-r(n-i)_+-(2-r)(i-n)_+}$ |
| $H_0\partial_y\chi_*$ by bounds on the primitive | $2^{-\rho|l-K|}2^{-(2-r)i}$ |

The first line uses $R2^l\le1$. The high field has $L^2_y$
cost $R^{-3/2}2^{-rl}d_l$ and two derivatives cost a further
$C2^{2n}$. Use the undifferentiated estimate at $i=0$. For
the last row integrate the centered gradient from zero and
bound one derivative of the high gradient in $L^2(B_3)$ by
$CR^\rho 2^{-(r-1)n}d_l$. This controls the cutoff term in
$H^2$. All rows are dominated by $C2^{-|l-K-i|/6}$. Young
in $\ell^2,\ell^6$ and $(1+K+i)/(1+l)\le1+|l-K-i|$ give
(L33.1) with shifted $Z_K$. Hölder with $(1+K+i)^{-1/2}$
in $\ell^3$ gives the Sobolev gain. Summing
$2^{-i/6}d_i^{5/3}(E)$ gives the supremum gain $(1+K)^{-1/2}$.

**Tests.** For $R=2^{-K}$ take zero height and velocity
$g_l=2^{-\rho l}\psi(2^lz)$ with nonzero nonnegative smooth
bump on $1/4<|z|<1/2$. Its central block has size bounded
below by positivity of the real Fourier part near unit radius.
The $L^1$ bound below $l$ and four derivatives above give
$d_i^r(g_l)\lesssim2^{-2|i-l|}$. Rescaling returns
$R^\rho g_{l-K}$. At positive gap use $l=K$. At equality
divide by $\sqrt{1+K}$ and take $l=2K$ for $Z$ or $l=K$
for the supremum. For the Sobolev gain sum regularly spaced
indices in $[2K,3K]$ with coefficients $(1+K)^{-2/3}$. The
weighted input costs $O(1)$ and output costs at least
$cR^{1/6}(1+K)^{-1/6}$ by taking the spacing large so the
geometric off-diagonal sum is less than half the diagonal.
The fixed interior cutoff recovers the packets from any extension.
The low block test concerns that product or the specified extension.
The full norm lower bounds hold for any extension. A common small
amplitude at fixed $r$ gives exact smooth graphs by L27 with
uniform local bounds by L30. Truncating uniform input tails proves
the compact-family little-oh, and multiplying these packets by an
arbitrarily slowly vanishing sequence excludes a common further rate.

## 3. Compact convolution, including negative output

Write $S=\kappa_\eta*$ with nonnegative smooth unit mass
supported in $B_\eta$, $\eta=2^{-j}$, $j\ge2$. At one slice put
$e=\|E\|_{H^r}$ small, $Z'=p+SE$, $\delta=E(\cdot-h)-SE$
for $|h|\le\eta$. In $S\mathcal F(p+E)-\mathcal F(Z')$ the
spatial rows cancel. Taylor expansion around $Z'$ gives
$$
 d\mathsf A^i_{Z'}[\langle\delta\otimes\partial_i\delta\rangle]+F_*,
 \qquad |F_*|\lesssim\langle|\delta|^2|\partial E(\cdot-h)|\rangle
$$
by the zero average of $\delta$ against the kernel. Here $\partial$
is spatial. With $m_l=\min(1,2^{l-j})$ each difference gains
$Cm_l$ by translation. For $D_j=\sum_l2^{-|j-l|/8}d_l^r(E)$,
$$
 \|\delta\|_\infty\lesssim\eta^\rho D_j,\qquad
 \|\delta\|_6+\|\partial\delta\|_2\lesssim\eta^{r-1}D_j,\qquad
 \|\partial E\|_3\lesssim e .
$$
Indeed $\rho,r-1$ lie strictly between $1/8$ and $7/8$.
The covariance and the $\infty,6,3$ estimate on $F_*$
give $C(|p|+e)\eta^{2r-5/2}D_j^2$ in $L^2$. At equality
$D_j\lesssim Z(E)/\sqrt{1+j}$. In L33-02 §6 the tilted
velocity test gives a directional derivative of the compact
nonzero variance. That derivative is nonzero in any nonzero
direction. Thus amplitude $A$ at scale $\eta$ gives $L^2$
size comparable to $A^2\eta^{1/2}$, confirming both powers.

I checked the negative bound by separating frequencies before
multiplying by the coefficient. Decrease to $r=5/3$. The gradient
of $d\mathsf A^i_{Z'}$ costs $Ce$ in $L^3$, so multiplication
on $\dot H^{-1}$ costs $C(|p|+e)$ by duality and
$\dot H^1\subset L^6$. The remainder costs $C\eta^{11/6}e^3$
in $L^{6/5}$ by $4,4,3$, since
$\sum_k m_k2^{-11k/12}\lesssim\eta^{11/12}$.
For inputs $k\le l-4$ the product is annular at $l$, gaining
$C2^{-l}$ in the negative norm. With the high block in $L^2$
the two derivative placements cost, after dividing by $Ce^2$,
$$
 m_km_l\,2^{-k/6-5l/3},\qquad m_km_l\,2^{5k/6-8l/3}.
$$
The second is no larger. For $l\le j$ summing $k$ gives
$C2^{-2j+l/6}$. For $l>j$ use
$\sum_k m_k2^{-k/6}\lesssim2^{-j/6}$. For $|k-l|\le3$
use $L^3,L^2$ into $L^{6/5}$ to get $Cm_l^2 2^{-11l/6}$
even at arbitrarily low output. Both sums cost $C\eta^{11/6}$.
Equivalently the product rule in eq:loc-return moves the
derivative to the lower block. Dividing that bound by
$\eta^{11/6}$ gives $2^{-(j-l)/6-(l-k)/3}$ for $l\le j$ and
at most $2^{-|k-j|/3-7(l-j)/6}$ otherwise. Both checks include
opposite frequency signs and require no plateau of $\widehat\kappa$.

## 4. One physical target

The chart gives $dx=\det D_p\,dy$, $dt=n_p\,ds$,
$\sqrt{q_* /(1+A_1^2)}\le n_p\le1$ for $A_1=C_{\rm emb}M$.
The velocity perturbation is $n_p^{-1}(E_{\rm t}-\beta_p\cdot
E_{\rm sp})$ in either time direction. For $p=(1,3/4,0,0)$
the coefficient of $E_{{\rm sp},1}$ is $-4/5$. Translation
and finite overlap under $\xi_y=D_p^T\xi_x$ give a common
norm factor $C_1$. Choose $c_{30}$ also small enough for
Lemma 3 and for $2A_1a+a^2\le q_*/4$ with $a=C_{\rm emb}c_{30}$.
Then $Q\ge3Q_p/4$ initially, and L27 gives the smooth margin.
Use eq:loc-size with $C_0\ge1$ from eq:ball-room and
$\varepsilon_r=\sqrt{r-5/3}$ at positive gap or $1$ at equality.
This leaves one restart on each original plane. L30 uses
$Q_p\ge q_*/2$ internally. Its weighted propagation multiplies
the squared kernel $2^{-|i-l|/4}$ by at most $1+|i-l|$ before
Young in $\ell^3$. These constants are uniform in launch times
and smoothing.

For the speed check put $a=d\tau+\epsilon\,d|z-z_*|$,
$\epsilon=\pm1$. On the side $a(T)=(1-\epsilon\beta_{\rm sh}
\cdot\omega)/n>0$ and $-H(a,a)=Q^{-1}|v-\epsilon w\cdot\omega|^2$.
Thus the L30 current $\mathfrak j$ has $a(\mathfrak j)\ge0$
and the moving ball subtracts $\sqrt Q\,a(\mathfrak j)\,dS_z$
in both directions. The face density is
$\sqrt Q\,\mathfrak j^0 dz=S(T,T)d\mu_g$. This check is on
smooth graphs. No rough $L^1_\tau L^\infty_z$ bound on the
deformation tensor enters.

In rescaled time $s=\epsilon a$, $0\le a\le b=d/R<1$, take
$V(a)=p(a)+SE(a)$ and launch $U^a$ there. Smoothing the two
compact data separately preserves the gradient and contracts
the trace norms. On $B_1$, $V=SP_a$ and
$f=\partial_aV-\epsilon\mathcal F(V)$ is exactly the signed
residual of §3, continuous in $L^2$. A discontinuously chosen
velocity bump outside $B_2$ with nonzero integral would leak
into the interior under a Fourier cutoff by analyticity.
Compact support of the kernel eliminates that objection.

At $\epsilon(a+h)$ restart $U^a$ with its actual trace and
compare to $U^{a+h}$ by L30. For either sign of $h$ with
$a+h\in[0,b]$, $(1-a-h)-(b-a-h)=1-b$. Therefore
$Y(a)=U^a(\epsilon b)|_{B_{1-b}}$ satisfies
$$
 \|Y(a+h)-Y(a)\|_2
 \le C\|V(a+h)-U^a(\epsilon(a+h))\|_{L^2(B_1)}
 \le C|h|\|f(a)\|_{L^2(B_1)}+o_{a,j}(|h|).
$$
The Taylor expansion compares the new data to a single smooth
solution. No time derivative of the plane is used. Subtract
$C\int_0^a\|f(c)\|_2dc+\delta a$ from $\|Y(a)-Y(0)\|_2$.
The upper right derivative is negative before $b$, excluding
a positive final value by the minimum test. Let $\delta\downarrow0$.
Use this once per graph and L30 between the zero-time launches.
Strong convolution at the two fixed faces and §3 prove the slope
estimate with the common factor $R^{3/2}$. Integration on the
final ball gives the height increment.

For top continuity fix the launch at zero. L31 applies on its
single plane by eq:loc-size and convergence of the smoothed
trace in $A_r$. Finite-exponent tails justify translation
continuity also in $Z$. Time differentiation adds the fixed
spatial shear in $H^{r-1}$. The one-graph estimate identifies
the solution on every smaller cylinder within that cone.
Cutoffs, fixed dilations and a finite spatial partition give
the local topologies, including height after fixing its constant.

On a smaller compact cone of radii $L'-s$ through $d<L'<L$,
choose a common admissible $R<L'-d$ with clearance for larger
cylinders. At each step $h\le R/2$ use all centers in the
closed ball of radius $L'-s-R$. Their balls of radius $R-h$
fill the next open ball. Thus equality propagates by subdivision
and $L'\uparrow L$. This gives no uniform large-cone Lipschitz
constant. The exact null pulse in manuscript §5 has $Q=1$, slope
of order $R^3$ and bounded localized $H^2$. At $\epsilon R/2$
its support meets the proposed larger target for every tested
speed below one. The affine pair gives the exact time power
up to the ratio of the square roots of the ball volumes.

## 5. First unsupported inference outside these estimates

One cannot deduce $Z(\zeta P)<\infty$ from $C H^{5/3}_{\rm loc}$
even for an exact graph. In L33-01 (6) both differentiated
series converge uniformly, $Q=1$, and the slope is a translated
null profile. After a nonzero cutoff the translated Fourier
balls at $\pm2^l\mathbf e_1$ give central block size comparable
to $l^{-1/4}$ at order $5/3$. Other inputs are exponentially
small there by the gaps. On $l=2^n$ these sizes are square
summable but their weighted supremum diverges. Thus the full
unit-time launch at eq:loc-size is unavailable by this argument.
Likewise a global negative norm can see an arbitrary exterior
velocity bump for identical interior data. A separate local
distance must vanish on such data and control the low blocks
needed by L32. Propagation of equality alone would still leave
(L33.2) for **unequal** traces and a merely unweighted competitor
unsupported by §§1–5.

## Versions

The table gives whole-file SHA-256 prefixes. My manuscript
review covers only §§1–5. The original text through the
affine test, including the preamble and one final LF, had
prefix `7C3550CBE014`. I verified both clarifications in the
final file. Section 3 specifies the extension or interior
cutoff for the low block test. Section 5 reduces the threshold
for Lemma 3 and the timelike margin. Reversing those two edits
recovers the reviewed prefix. L10 and the earlier reviews
were checked as leads only.

| File | Locator | Prefix |
|---|---|---|
| [Card](L33.md) | (L33.1)–(L33.2) | BEB53F0AE701 |
| [Notation](../notes/notation.md) | Physical chart, blocks | F19C3033D2F3 |
| [Extension](L33-01-extension.md) | (1)–(6) | 4867128DF40C |
| [Target](L33-02-target.md) | (1)–(9), §6 | 11F2E23D0273 |
| [Manuscript](../tex/local.tex) | §§1–5, Lemmas 1–4 | 3336B178A42D |
| [Construction](../tex/construction.tex) | Lemma 4, eq:sm-small | CF0679C22C1B |
| [Jacobi](../tex/jacobi.tex) | Lemma 1, Sobolev bound | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | §3, eq:cmp-tail | 55FF8359763C |
| [Physical balls](../tex/balls.tex) | §§1–2, §4, eq:ball-room | 349BA2C1F077 |
| [Completion](../tex/completion.tex) | Lemmas 1–2, eq:lim-height | 7E3A111AEA50 |
| [Time flux](../tex/uniqueness.tex) | §§1–3, 6–8 | 6963A4D21C4D |
| [Scalar check](L32-03-audit.md) | (A9) | F58002367804 |
| [Fixed plane](L32-04-result.md) | (1)–(4) | 396368B885EF |
| [Earlier calculation](L10-02-local.md) | (1)–(8) | A57325F849BB |
| [Earlier review](L10-03-audit.md) | Physical cones with rough traces | 19CF8F691D66 |
