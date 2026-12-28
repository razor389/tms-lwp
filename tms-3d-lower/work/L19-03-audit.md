# L19-03 · Independent audit of the flat system and propagation

25 December 2026 · [Card](L19.md) · [Conventions](../notes/notation.md)

I derived the frozen rows, the coefficient and product bounds,
the flat norm comparison and the weight powers from the allowed
inputs before reading the candidates. I then checked both notes
and the full manuscript. The following are referee findings.

| Statement | Finding |
|---|---|
| (L19.1) and Lemma 1 | Supported. The mixed entries have the same positive sign. The residual has the stated sharp size on the tested temporal planes. |
| (L19.2) | Supported for either time order. The vector comparison holds at all frequencies. |
| (L19.3) and Lemma 2 | Supported. Equality of the operators is false. The annulus and ball tests below separate the assertions. |
| (L19.4) and Lemma 3 | Supported with strict margins. The first bound costs $C/\kappa$ on the error. The second holds with $C\exp(C\mathcal I(J)/\kappa)$ after decreasing the slope threshold. |
| Limiting tests, shifted orders and envelopes | Supported within the stated scope. The lower bounds apply to the positive sum. They give no lower bound on a signed change of norm. |

## Versions and scope

SHA-256 prefixes were checked on the files below. In addition to
the equation and elementary analysis I used only the six earlier
TeX modules as proof inputs.

| File | Prefix | Locators |
|---|---|---|
| [Card](L19.md) | 03FF03B15988 | (L19.1)–(L19.4) |
| [Notation](../notes/notation.md) | F19C3033D2F3 | Plane chart, frame and spatial blocks |
| [Frame](../tex/frame.tex) | B24472725A08 | eq:frame-solved, eq:frame-slope, eq:frame-recurrence, eq:frame-normalization, eq:frame-main, §3.1–3.2 |
| [Sources](../tex/source.tex) | 002E316EA05A | eq:src-slots, eq:src-main |
| [Translations](../tex/translations.tex) | 1738BD775796 | eq:tr-difference, eq:tr-average, eq:tr-weighted |
| [Current](../tex/current.tex) | 726E074326D3 | eq:cur-one |
| [Reconstruction](../tex/reconstruction.tex) | A3C6ECB7473C | Lemma 1, eq:rec-rows, eq:rec-maps, eq:rec-main, eq:rec-realization |
| [Chords](../tex/chords.tex) | B8FFB05CA7B9 | Lemma 2, eq:ch-average, eq:ch-support, eq:ch-difference, eq:ch-flat, eq:ch-main, eq:ch-mass |
| [Energy candidate](L19-01-energy.md) | B250BE906A2D | (1)–(17) |
| [Weight candidate](L19-02-weights.md) | EDBF33D25DE8 | (1)–(17) |
| [Manuscript](../tex/propagation.tex) | 38C7D1A39BB5 | §§1–6 |

The comparison points [L1](L1-02-reconstruction.md) (B9)–(B13),
[L2](L2.md) C, [L2 result](L2-04-result.md) (7)–(10) and
[L17](L17-01-energy.md) (10)–(13) match the card prefixes
3A8E1E07937E, 585378C78709, D13B131FD99B and 4E01B389CC5F.
I retested the spatial residual for the two requested kernels
and the propagation claims. The short commutator fallback is
unnecessary.

Use every smooth exact graph of the card with $|p|\le A_1$,
$Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$, $0<|J|\le1$,
$2/3\le\gamma\le3/4$, $E=\sup_J\|q\|_{H^{1+\gamma}}$ small
and $\delta_p=E(|p|+E)$. In the fixed slices $y=C_p X=(t,x)$,
$\mathbf g=\mathbf g_q$, $H_q=\mathbf g^{-1}$ and
$\Theta=a_q\partial q$ as in eq:pr-metric.
Use $w=e^T\Theta e$ without density, positive component norms
in $dx,dt$ and eq:pr-blocks, eq:pr-weights, eq:pr-sizes on
every closed positive length subinterval. Constants in the
upper estimates use only the compact plane bounds, cutoff and
chosen profiles, with the indicated weight dependence. No
dependence on frequency, truncation, face, higher graph norms
or length is needed.

## Frozen rows and loss of a spatial derivative

Write $R=\partial q$, $d=\partial_t q_{\rm t}-\operatorname{div}_x q_{\rm sp}$.
For each column $b$, closure gives
$(\partial_t-\mathcal D)R_{\cdot b}=(\partial_b d,0)$.
The frozen array $Z=a_0^{-1}\mathsf F(0,I_4)\partial_x q$
equals $R-d\,dt\otimes dt$ in the coordinate basis. Subtraction
cancels the only time derivative of $d$, leaving exactly
$(0,i)$ and $(i,0)$ equal to $\partial_i d$. In particular
the sign in eq:pr-frozen survives a time tilt. By the solved
row,
$$
 d=-\frac{2H_q^{0i}}{H_q^{00}}\partial_iq_{\rm t}
   -\left(\frac{H_q^{ih}}{H_q^{00}}+\delta^{ih}\right)
                                  \partial_i(q_{\rm sp})_h .
$$

Here is a check of all four coordinate derivatives independent
of the product differentiation in the manuscript. Spatial
Bernstein costs $\mu_l^{1/2}$ from $L^2$ to $L^3$. Summing
with $\mu_l^{1/2-\gamma}$ gives
$\sum_l\|q_l\|_\infty+\|\partial_xq\|_3\lesssim E$.
Thus $\|\partial_t q\|_3\lesssim E$ by the exact solved row,
and $\|\partial_\alpha s_l\|_3\lesssim E$ by convolution.
In eq:frame-recurrence each added term in
$\mathbf D^{s_l}_\alpha Y_l$ costs at most
$CE\|q_l\|_\infty$ in $L^3$, with bounded transition products.
Using metric compatibility for the Gram derivative gives
$$
 \|\mathbf D^{s_l}_\alpha e^{(l)}\|_3\lesssim E^2,\qquad
 \|\partial_\alpha e^{(l)}\|_3
 \lesssim E^2+(|p|+E)E .
$$
Smooth convergence gives the same ordinary derivative bound
for $e$. Alternatively, the one-slice eq:rec-main gives
$\sum_l\|\partial_\alpha q_l\|_3\lesssim E$ by the same
Bernstein and square sum. This verifies the manuscript's
direct product argument. The derivatives of $\mathbf g_v$,
$H_v$ and $\log a_v$ in $v$ cost $O(|p|+E)$ on this ball,
and $\|e-I_4\|_\infty\lesssim\delta_p$ by eq:rec-coeff.
All coefficients in $d$ and $w-a_0 Z$ therefore satisfy
eq:pr-coeff. A solved equation for $s_l$ would fail already
at $l=0$ in the face test of frame §3.2.

For input $l\le j$, the product rule costs
$C\delta_p\mu_l b_l$ by $L^3 L^6\subset L^2$ and the spatial
support of $\partial_\alpha q_l$. For $l>j$ a direct
$\mu_l b_l$ bound loses $2^{l-j}$, including for $j=0$.
Use instead
$$
 \partial_\alpha(C\partial_i q_l)
 =\partial_i(C\partial_\alpha q_l)
   +(\partial_\alpha C)\partial_i q_l-(\partial_i C)\partial_\alpha q_l .
$$
The differentiated output kernel has $L^1$ norm $O(\mu_j)$.
The other two products lie in $L^{6/5}$ at cost $C\delta_p b_l$.
The kernel has $L^{3/2}$ norm $O(\mu_j)$ for either convolution.
This gives precisely $\delta_p\sum_l\min(\mu_j,\mu_l)b_l$
up to a fixed factor. The equation and smoothness justify the
input expansion through both faces.

## Matching, signs and recovery

The matrix of $\mathcal D$ is $\mathrm i A(\xi)$ with real
symmetric $A$ as in §2. Thus the difference between
$\Pi_jw(t+h)$ and $e^{h\mathcal D}\Pi_jw(t)$ has norm at most
$C|h|\delta_p\mu_j D_j$ by oriented integration. This covers
the ball and $r>|J|$ directly, since then $\mu_j|h|\le1$.
For a longer interval this absolute argument retains $\mu_j|J|$.

For the other indices $J^\iota+\iota[0,r/8]\subset J$ even
at equality $r=|J|$. In eq:ch-flat the graph kernel has
already been multiplied by $a_0/a_q(R')$ in coordinate measure,
using $dV_{\mathbf g}=n\,dt'\,d\mu_g$. Its difference from
the flat kernel has integral zero. Evenness in the spatial
displacement gives convolution. The absolute time Jacobian is
$r$ with $t'=t+\iota ra$. Now the unitary estimate above
at $h=\iota ra$ costs $C\delta_pD_j$. The input eq:ch-main
uses the full frame terms of eq:src-slots, fixed displacement
in eq:tr-difference and the coefficient one in eq:cur-one.
It assumes no smallness of $\mathcal I$.

For $b_*=r|\xi|>0$, on the two propagating eigenspaces the
flat factors after removing the common spatial multiplier
$p_*(r\xi)$ are $Z_*(\pm\iota b_*)$ in eq:pr-symbol.
The transverse rank-two space has factor one. Time reversal
conjugates these factors. The two positive products
$(T_j^\iota)^*T_j^\iota$ agree on all inputs, and the symbol
vanishes at zero. On $1/2\le b_*\le2$ the smallest singular
value is at least $\cos(1/2)\cos(1/8)/4$ by the two supports.
On a column $(f,0)$ with real nonzero annular $f$, the
difference has transform
$$
 2\mathrm i\,p_*(r\xi)\Im Z_*(b_*)\,(0,\xi/|\xi|)\widehat f(\xi),
$$
which is nonzero by positivity of the sine. Conversely, unit
inputs on $|\xi|<\epsilon$ have $P_0$ norm one and test norm
$O(\epsilon^2)$ at $r=1$. This rules out recovering the ball
by these tests.

Replace each endpoint norm of $V^\iota$ by $M_j$ at additive
cost $C\delta_pD_j$. On crossing the midpoint use the common
$M_j$ there, retaining the two separate graph traces. This
proves eq:pr-across with coefficient one before recovering
$P_j$. The initial test has leakage
$O(2^{-2(j-l)})$ for $l\le j$ including the ball and
$O_M(2^{-M(l-j)})$ for $l>j$ for every fixed $M>0$.
The symbol preserves supports, so finite overlap permits the
square sum of L19-01 (15). Triangle followed by discrete Young
also suffices. On conjugating by $\theta_j=\omega_j\mu_j^\gamma$
the rates with $M=2$ are at least one and two even at equality.
For the optional angular restriction of L19-02 §2 the volume
is $O(\mu_l^3\theta^2)$ at aperture $\theta$. Its square root
gives the stated supremum cost and disjoint pieces are orthogonal
in $L^2$.

## Absorption and weights

The matrix sending $\theta_l b_l$ to $\theta_j D_j$ is
$$
 A_{jl}=
 \begin{cases}
  (\mu_l/\theta_l)/(\mu_j/\theta_j),&j\ge l,\\
  \theta_j/\theta_l,&j<l .
 \end{cases}
$$
Its two decay rates are at least $1-\gamma-\nu_+$ and
$\gamma-\nu_-$. This gives $C/\kappa$ by discrete Young and
$C/\sqrt\kappa$ for any one row. Together with the leakage
and single-slice eq:rec-main this proves eq:pr-before.
The interval reconstruction uses just $\omega_0\|P_0q(t_0)\|_2$
in addition to $W_{\gamma,\omega}$. Prematurely taking a single
supremum over time in the block sum would fail for $m$ scalar
entries of unit size peaking on disjoint time intervals. The
norm of the separate suprema is then $\sqrt m$, a sequence
diagnostic.

Write $A(I)=H_{\gamma,\omega}(I)+W_{\gamma,\omega}(I)$ as
in §4. The first small mass step is absorption of
$C_0\kappa^{-1}(\delta_p+\mathcal I(I))A(I)$. Take
$\delta_p\le\kappa/(4C_0)$ and a common partition from either
face with piece mass at most $\kappa/(4C_0)$. The accumulated
mass is continuous. At most $1+4C_0\mathcal I(J)/\kappa$
positive length pieces suffice, including one for zero mass.
On each piece recompute the tests and $D_j$ with local $b_l$.
The next trace is bounded by the present $H_{\gamma,\omega}$
and each step costs $2C_0$. Recombination by summing $A(I)$
uses a geometric series. Alternatively
$b_l(J)^2\le5\sum_I b_l(I)^2$ by taking five separate maxima
and applying Cauchy–Schwarz. Both give eq:pr-after.

For the shifted envelope of L19-02 §6, clipping
$2^{-M}\mu_l^{a-\gamma}\eta_l$ at one preserves the ratio
bound with exponents $(a-\gamma+\beta_+)_+$ and
$(\gamma-a+\beta_-)_+$. Its margin is
$\min(1-\gamma,\gamma,\kappa_a)\ge\kappa_a/2$. Rescaling
by $2^M$ gives monotone convergence. The central term and
the single row bound prove (13), and summing the envelope
squares costs $O(\beta_+^{-1}+\beta_-^{-1})$ for positive
exponents. The symmetric and unweighted choices recover §6
of the manuscript. The hypothesis on $E$ remains at order
$1+\gamma$ and the threshold may depend on the new margin.

## Attempts to break the bounds

**Affine and null tests.** At $q=0$ every admissible plane has
$e=I_4$ and $w=0$, including nonzero physical shift. Formally
at $p=0$ take $F=f(x^1-t)$ and $\xi_*=d(x^1-t)$.
Then $Q=1$, $H_q(\xi_*,\xi_*)=0$, the equation holds, and
each projection differs from the identity by a multiple of
$(m^{-1}\xi_*)\otimes\xi_*$. This matrix squares to zero.
The Gram correction also preserves the row $\xi_*$, so
$w=f''\xi_*\otimes\xi_*$ and the flat residual vanishes.
This only checks the signs. The transverse constant profile
lies outside the slope space.

**Temporal tilt.** I checked L19-01 (16)–(17) including the
derivative of the spatial frame. On its velocity face write
$D=1-2\kappa W-W^2$ with $\ell=(\kappa,0,0,0)$ here.
The diagonal projections give $e_0=D^{-1/2}\partial_t$,
$e_i=\partial_i$, $a_q=a_0D^{-1/2}$. Since $\partial_t q=(0,\partial_x W)$,
$$
 \frac{\partial_t w_{11}}{a_0}
  =D^{-1/2}(W_{11}+2(\partial_t e_1^0)W_1),\qquad
 \frac{\partial_1w_{01}}{a_0}
  =D^{-1}W_{11}+2(\kappa+W)D^{-2}W_1^2 .
$$
In the note's notation let $d=\eta\lambda^{1/2-\gamma}$,
$r_p=|p|+\eta$. Both the slope and its time derivative
have support in the ball and a bounded number of high blocks.
Differentiating the finite product gives
$|\partial_t e_1^0|\lesssim r_p\sum_l|P_l\partial_x W|$.
The two gradient products therefore cost
$O(r_p(\eta^2+\eta d\lambda^{-1/2}+d^2\lambda^{1/2}))$
in $L^2$. Relative to $r_p\eta d\lambda^{1/2}$ the three
costs are $O(\lambda^{\gamma-1}+\lambda^{-1}+\lambda^{1/2-\gamma})$.
Freezing $D^{-1/2}-D^{-1}$ at $s_*$ costs a relative
$O(\lambda^{-1}+d/\eta)$ by the spatial moment of the high
Hessian. The frozen magnitude is comparable to
$2|\kappa|\eta+\eta^2$ and both symbols retain that Hessian.
On either adjacent interval of length $c/\lambda$, frame §3.1
and eq:rec-realization give $E\simeq\eta$ and
$D_j\simeq\eta\lambda^{-\gamma}$ by the initial block and
the unit weight row bound. This verifies the sharp residual
including the horizontal case whenever admissible.

**Both margins.** For a fixed weight the two sequences
$\theta_l$ and $\mu_l/\theta_l$ are nondecreasing. If both
double in every $L_*$ steps, then
$A_{jl}\le2^{-\lfloor |j-l|/L_*\rfloor}$. Failure at distance
$d$ gives one triangle of entries $\ge1/2$ on $d+1$ indices.
Input ones there yield norm ratio $\gtrsim d+1$ and row
cost $\gtrsim\sqrt{d+1}$ on a fixed fraction of rows. This
verifies L19-02 (14) with the least doubling length, also
when no finite length works.

In manuscript §5 the selected blocks are separated by four
indices and have $\theta_l b_l\gtrsim\omega_0 d$ on the
initial face. For $a=1-\eta$, each $3N\le j\le4N$ sees
$\gtrsim N$ selected $l\le j$. For $a=\eta$ each $1\le j\le N$
sees $\gtrsim N$ selected $l\ge j$. The relevant factors
are at least $2^{-K\eta}\ge 2^{-5}$. For fixed $N$ first
choose small compatible data, then shorten the exact interval.
Smoothness supplies a summable majorant for the squared
suprema for that graph. The uniform one-slice equivalence
therefore gives $H_{\gamma,\omega}\lesssim\omega_0 d\sqrt N$
after shortening. The lower ratio in eq:pr-loss is at least
$c N$ on every admissible plane. At the upper equality the
weight varies with $N$.

The fixed-length variant in L19-02 (15)–(16) also works.
In frame §3.1 the bound for each finite homogeneous term
is valid for all finite times before summing. Fix the selected
set and weight, then take $e^{2R}\alpha_0$ small enough for
that induction on the data of (15). Scaling the degree $n$
term by $(e^{-2R}\alpha/\alpha_0)^n$ leaves the exponential
$e^{(2-n)R}$ on $|t|\le1$. For $n\ge2$ the majorant
in $H^{2+\gamma}$ is at most
$$
 C h_0 (\alpha/\alpha_0)^2 (1+nR)2^{1-n} n^{-2}e^{(2-n)R}.
$$
It sums for fixed test parameters. The linear part preserves
each block norm, and the extra derivative makes the remainder
$O_{S,\omega}(\alpha^2)$ even with separate time suprema.
The mixed rows recover $q=dF$ and smallness gives timelikeness.
Taking $\alpha$ sufficiently small for each test gives the
uniform denominator bound by eq:rec-main. Every fourth input
still fills a fixed fraction of the triangle. Thus the sharp
$1/\kappa$ uniform loss and its row counterpart occur on
actual graphs in the positive sum. They do not imply failure
of propagation at either equality.

## Boundary of this review

I found no unsupported implication in the stated estimates.
The first further inference that would fail by elementary
slice bounds alone is closing the mass from the trace. One
sufficient test, with $E$ still small, is
$$
 \mathcal I(K)=\sum_j\mu_j\|P_jq\|_{L^2_KL^\infty_x}^2
 \stackrel{?}{\lesssim}_{\gamma} H_{\gamma,1}(K)^2
 \quad(\gamma>2/3,\ \mathcal I(K)\le\eta_0).
$$
Bernstein and time integration alone leave the factor
$|K|\mu_j^{2-2\gamma}$ on each squared slope block. One
rescaled bump in (15) attains the spatial factor on the
initial slice. The displayed spacetime estimate would improve
the mass bootstrap for sufficiently small trace by Lemma 3
on intervals from the data face and continuity of the integral.
It is outside the six inputs. No construction, uniqueness
or unweighted endpoint conclusion is used here.

The local check `python -B tools/check.py` passed. I also ran
`manuscript_tex` directly for propagation dated 2026-12-25.
It verified nesting, 26 equations, 32 references, 36 labels
and all 313 source annotations in the [review copy](../review/2026-12-25-propagation.html)
(SHA-256 prefix 655C69F01B89). These are consistency checks.
I did not inspect native TeX layout.
