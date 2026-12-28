# L40-03b · Independent review of the free scalar estimate

26 December 2026 · [Card](L40.md) · [Calculation](L40-01b-free.md)
at $\mathtt{8D563F004A15}$ · [Conventions](../notes/notation.md)

**Finding.** I find (1) supported for every finite $b>3/4$ on
the stated small smooth exact graphs. The threshold may be chosen
independently of $b$. Constants in the estimate can depend on $b$.
The free scalar here has principal time coefficient one after
normalization. The vertical divergence equation requires a separate
estimate of the signed remainder. I give an exact quadratic identity
for the correction below.

## Statement and imports

Use the slice-preserving L13 chart $(t,x)=C_p X$ with
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$,
$q=dF$, $P_q=p+C_p^Tq$, $Q(P_q)\ge3Q_p/4$. Write
$H_q=\mathbf g_q^{-1}$, $\Theta=Q(P_q)^{-1/2}\partial q$,
$T=-nH_q dt$, $n=(-H_q^{00})^{-1/2}$,
$\partial_t=nT+\beta_{\rm sh}$,
$n\,dt\,d\mu_g=\sqrt{Q(P_q)/Q_p}\,dt\,dx$.
Use positive component norms with $dt,dx$. The shift is bounded
and the densities are comparable to one by the small slope bound.
The wave equation uses
$$
 \Box_q y=\varrho_q^{-1}\partial_\alpha
 (\varrho_q H_q^{\alpha\beta}\partial_\beta y)
 =H_q^{\alpha\beta}\partial_{\alpha\beta}y,\qquad
 \varrho_q=\sqrt{Q(P_q)/Q_p},\qquad D_q=(H_q^{00})^{-1}\Box_q .
$$
The equality of the two wave expressions uses the exact graph
equation in L13. For a compact $K$ of length at most one in a
closed half of $[-1,1]$, $u\in K$, use $D_a^*,Q_a^*$ of
L40-01b §1. The conclusion for smooth Sobolev gradients is
$$
 \|dy\|_{X_b(K)}
 \lesssim_b D_b^*+Q_{b+1}^*D_{3/4}^*,\qquad
 \|V\|_{X_b(K)}=\|(2^{bj}\sup_K\|P_j V\|_2)_{j\ge0}\|_2 .
$$
Take compatible data, including the full time entry. Pass to
limits of these data and $L^1_KH^b$ forcing on the fixed graph
by the same inequality. No varying-graph limit is needed here.

**Equations (2)–(3).** Set $r=7/4$, $\gamma=3/4$,
$\Delta=1/12$. The smallness reductions for L27, L29, L31,
L39 require only a fixed number of lower order constants.
Make room for the bound in eq:sm-common and the multiplier norm
of $\mathsf S_j$ before restarting. L27 smooth uniqueness identifies
the untruncated restart. Use each time side of $u$ separately if
the restarted interval straddles $u$. L29 and L31 give the block
suprema at every required order, including time rows, and the
integrated $B^2$ bound. Apply the free result of L39 §2 at the
restarted origin, also on the new graph with truncated data.
In eq:st-observe the factor $\sqrt{\mu_j}$ converting $Z_j$
back to the row yields exponents $1/4,5/12$ since
$\sup_j R'_j\lesssim1$. The sequence $d$ there is square
summable. This verifies the second bound of (3), and
eq:st-free controls the square sum of $Z_j$ in $L^2_K$.
The lower theorem already includes the observation restrictions,
both signs and arbitrary inputs. It invokes no higher comparison.

## 1. Integer persistence

I checked (4)–(6) for $V=dy$, $\Box_q y=0$. Curl and trace give
$\partial_t V_i=\partial_i V_0$ and
$$
 \partial_t V_0=
 - (2H_q^{0i}\partial_i V_0+H_q^{ij}\partial_i V_j)/H_q^{00}.
$$
The same system holds for $q$. Applying a time derivative
to a product of spatial derivatives therefore increases its
total order by one, preserves one $V$ factor and only introduces
smooth coefficients of $q$. The connection adds
$U_q^\rho\partial_\mu q_\nu$, $U_q=H_q(\ell+q)$.
This proves (6) for all slots with no derivative on the frame.

The commutator on $V$ gives
$\mathbf D^\alpha\mathbf D_\alpha V_\beta=
\mathbf{Ric}_{\beta}{}^\rho V_\rho$, with
$\mathbf{Ric}=-\Theta H_q\Theta$. With
$W=\mathbf D^{N-1}V$, each term of $\Box_{\mathbf g} W$
has the form $\mathbf D^i\mathbf R\cdot\mathbf D^{N-1-i}V$,
$0\le i\le N-1$, by eq:hi-slot. Distribution of $i$
derivatives on the Gauss product gives total order $N+1$
and at least two differentiated slopes. The exterior derivative
of $G_{A,\nu}=(\mathbf D_\nu W)(e_A)$ has
$\mathcal R_{\mu\nu}W$ of the same order. All remaining
terms in eq:hi-columns are bounded by $C_N B^2|G|$,
including $\mathbf D_t e$. L16 uses the face
$2S[G](T,e_0)d\mu_g$, with the two faces oppositely oriented.
Taking the absolute derivative of its regularized square root
allows either traversal in eq:cur-comparison.

For the slice terms below $\partial_x^N V$ in the purely spatial
derivative slots, the two highest-index alternatives give
$$
 C_N\sum_k\left(\mu_k^{N-1/4}\|P_k V\|_2+
                     D_\gamma^*\mu_k^{N+3/4}\|P_k q\|_2\right).
$$
Indeed the sums of the lower $\partial q$ or lower $V$ cost
$\mu_k^{3/4}$ times the corresponding lower norms by Bernstein.
Undifferentiated slope blocks sum absolutely by $r>3/2$.
The first sum costs $C_N\|V\|_{H^{N-1/8}}$ and the second
$C_ND_\gamma^*Q_{N+1}^*$ by Cauchy–Schwarz.
For every $N\ge1$ one has $\gamma<N-1/8<N$. Interpolation
and Young with an arbitrarily small coefficient of $\|V\|_{H^N}$
prove the stated recovery from $G$. The forward estimate of $G$
also uses the linear terms of order $N$ from the time slots,
bounded by $C_N\|V\|_{H^N}$.

For (5), at fixed time use the two lower supremum sums
$$
 \sum_{l\le k}\mu_l\|P_l q\|_\infty
      =\mu_k^{1/2} b_k^*,\qquad
 \sum_{l\le k}\|P_l V\|_\infty=\mu_k^{1/2} Z_k^* .
$$
The derivative allocation and the resulting bounds before
summing the highest index $k$ are
$$
 \begin{array}{c|c}
 V\ \text{highest}&
 \mu_k^{N-1}\|P_kV\|_2\,\mu_k(b_k^*)^2\\
 q\ \text{highest}&
 \mu_k^N\|P_kq\|_2\,\mu_k b_k^* Z_k^*
 \end{array}
$$
up to $C_N$. Every unused derivative power moved to the highest
index has nonnegative exponent. The two convolutions have square
norms bounded by $CB,CZ$. Taking the highest weighted block
in supremum over $k$ and summing the products proves the asserted
bound even when all inputs are comparable or return to the ball.
L16, the two-sided comparison with $G$, $\int_K B^2\le1$
and $\int_K BZ\lesssim D_\gamma^*$ give (4) by Gronwall.
Only the constant grows with $N$. There is no exchange of a
time supremum and an infinite square sum in this argument.

## 2. Exact sign and concentration test

Let $s=dF'$ denote the comparison slope $s'$ in L40-01b at
output $j\ge1$. Put $f=F-F'$, $\delta=df$, $a_s=Q(P_s)^{-1/2}$,
$U=U_s$. For a direct check define $J=I_4+U\otimes\delta$ and
$$
 \mathfrak d=(1+\delta(U))^2+a_s^2 H_s(\delta,\delta).
$$
The small slope ball makes $J$ invertible and $\mathfrak d$
comparable to one. The tangent projection eq:frame-vertical
implies
$$
 \mathbf g_q=J^T\mathbf g_s J+a_s^2\delta\otimes\delta .
$$
This is a matrix factorization on the original slices.
Since $J^{-T}\delta=\delta/(1+\delta(U))$, rank-one inversion
gives $JH_qJ^T=H_s-a_s^2(H_s\delta)^{\otimes2}/\mathfrak d$
and $H_q(\delta,\delta)=H_s(\delta,\delta)/\mathfrak d$.
Consequently the exact coefficient on $\partial^2 z$ from
$\Box_q z+2H_q(df,d(Uz))$, excluding the derivative on $U$,
is
$$
 \begin{aligned}
 H_q-H_s+U\otimes H_q\delta+H_q\delta\otimes U
 &=-\frac{a_s^2(H_s\delta)^{\otimes2}
            +H_s(\delta,\delta)U^{\otimes2}}{\mathfrak d},
 \qquad Uz=U^\rho\partial_\rho z .
 \end{aligned}                                                      \tag{A}
$$
In particular the correction has the plus sign. In the remaining
terms $\Box_q f=-(H_q-H_s):\partial s$ and
$\Box_q(\partial_\rho z)=-(\partial_\rho H_s):\partial^2 z+
(H_q-H_s):\partial^2\partial_\rho z$. The product rule gives
all six terms of (10), including $\delta$ on the third derivative
of $z$. No $\partial\delta$ term survives.

As a test on an exact graph choose $p=(0,c',0,0)$,
$0<c'<1$ in an admissible plane family. Take $u=0$,
$\lambda=2^j$, zero perturbation height and velocity
$\kappa\lambda^{-1/4}\psi(\lambda x)$ where $\psi$ is real
Schwartz with Fourier support in $3<|\xi|<4$ and $\psi(0)=1$.
Its $H^r$ norm is $O(\kappa)$, so fixed sufficiently small
$\kappa$ gives an exact solution with the stated margin by L27.
The truncated graph is the affine plane. Choose a real Schwartz
$\chi_0$ supported in frequency in the open unit ball with
$\chi_0(0)=1$. Give both scalars the data
$$
 \lambda^{-1/4}(\lambda x_1)^2\chi_0(\lambda x)/2,\qquad
 -\lambda^{3/4}(\lambda x_1)\chi_0(\lambda x).
$$
These have $D_\gamma^*=O(1)$ for the homogeneous equations.
At the origin $\partial^2z=\lambda^{7/4}\xi\otimes\xi$,
$\xi=(-1,1,0,0)$, $\delta=\kappa\lambda^{-1/4}dt$,
$U=c'\mathbf e_1/\sqrt{1+(c')^2}$. The uncorrected coefficient
on $\xi\otimes\xi$ has first-order term
$-2c'\delta_0/\sqrt{1+(c')^2}$. Formula (A) gives the corrected
value $-[(1-(c')^2)/(1+(c')^2)]\delta_0^2/\mathfrak d$.
Here $f=0$ on the initial slice and $U$ is constant.
Both powers are present even for such localized data. This
checks the cancellation and the need to account for the quadratic
term. A single slice gives no lower bound contradicting the
integrated estimate.

## 3. Replacement costs and output summation

For (7) the launch difference is supported above $\lambda$.
Both time and spatial entries therefore cost at most
$\lambda^{-1}T_j$ in $\dot H^{-1}$. L29 uses the canonical
vertical momentum $-a_q H_q^{0\beta}\partial_\beta v$
in eq:cmp-momentum. Its result eq:cmp-dual controls the actual
four-row difference, including leakage. Fix $F'$ with the
truncated initial height so $f(u)\in L^2$. Integrating the
velocity difference keeps $f(t)\in L^2$, giving
$\|f(t)\|_2=\|\partial_x f(t)\|_{\dot H^{-1}}$.
For (8) the split at $\lambda^{7/8}$ gives
$\lambda^{21/16-7/4}=\lambda^{-7/16}$ below it and
the same cost from $B$ above it.

For (9), write $a=0,1,2$. Either $\partial_x s$ or
$dz/D_\gamma^*$ has $H^N$ norm $O_N(\lambda^{N-\gamma})$
by (2),(4) for $N\ge1$ when $D_\gamma^*>0$.
The zero case for the wave follows from L16. Thus its
$a$ spatial derivatives above $\lambda^{1+\xi'}$ in the
supremum norm cost at most
$C_N\lambda^{a+3/4-\xi'(N-a-3/2)}$.
For the uniform time bound take $\xi'=0$ and $N>a+3/2$,
using $H^\gamma$ below $\lambda$. For the integrated square
bound one may fix $\varepsilon=1/96$, $\xi'=\varepsilon/10$,
$N=400$. Below the split the graph exponent
$(1+\xi')(a+1/2)$ fits $a+1/2+\varepsilon$ and the wave
exponent $(1+\xi')(a+5/12)$ leaves room for $\sqrt{1+j}$
within $a+\eta$, $\eta=5/12+\varepsilon$. The high tail fits
both. For time derivatives the solved system from §1 puts
one factor in the integrated norm, taking the wave when
present. Each extra differentiated $s$ of order $l$ costs
$\lambda^{l-1/4}$ in supremum, so the products also fit.

The three terms in $d(fUz)$ cost powers $3/4,1/2,3/4$
after extracting $T_jD_\gamma^*$. For the divergence (10)
my largest power is $1+\eta-7/16=1-1/96$, occurring for
both $|\delta|^2|\partial dz|$ and
$|f||\delta||\partial^2dz|$. The terms with one low slope
derivative in $L^2_K L^\infty$ cost at most
$1/2+\varepsilon+\eta=15/16$ after placement of the other
factors. The second slope derivative factor in the squared
product saves a further $1/4$. These estimates use (7) on
one $\delta$ or $f$ without extracting an upper bound for
$T_j$ in that slot. L16 applies to the exact gradient
$d(y-z-fUz)$, curl zero, in each traversal. Its launch
includes $d(fUz)(u)$. Removing that same correction at
observation proves (11).

For $N>b$, (4) on the truncated launch and the estimate
$\lambda^{-N}$ on output $j$ give the low-input kernel
$2^{-(N-b)(j-l)}$ for both data terms. In (11) the
high-input kernels are $2^{-b(l-j)}$ and $2^{-(b+1)(l-j)}$.
These are summable independently of $j$ even if $b$ is an
integer. The zeroth output follows from (3). The estimates
precede square summation and so control the requested
individual time suprema. For $D_q y=g$ launch at $v$
with height zero and velocity $g(v)$, without a density
factor since $D_q$ is normalized. Orientation reverses for
$t<u$. The derivative of the moving endpoint in the first
derivative vanishes. Bound each impulse before restriction
by the estimate on $K$, use (2) at $b+1$ and integrate by
Minkowski. This proves (1) for the stated source.

**Boundary of this review.** No unsupported line was found
in the free estimate. The next implication needed for the
vertical problem is a bound after inversion in eq:st-source,
for example a controllable estimate of the form
$$
 \|D_q y\|_{L^1_KH^b}
 \lesssim_b \|L_qv\|_{L^1_KH^b}
 +Q_{b+1}^*\big(\|dv(u)\|_{H^\gamma}
                  +\|L_qv\|_{L^1_KH^\gamma}\big)
 +\int_K B(t)^2\|dy(t)\|_{H^b}\,dt
$$
for $\mathcal P y=a_qv$ with the corresponding trace and
inverse bounds. That step and the finite physical comparison
are outside this review.

| Local input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1) | 106394EE7625 |
| [Draft](L40-01b-free.md) | (1)–(11) | 8D563F004A15 |
| [Conventions](../notes/notation.md) | Chart and norms | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-vertical, eq:frame-symbols, Lemma 1 | B24472725A08 |
| [Current](../tex/current.tex) | eq:cur-current, eq:cur-energy, eq:cur-comparison | 726E074326D3 |
| [Higher energy](../tex/higher.tex) | eq:hi-gauss, eq:hi-slot, eq:hi-columns, eq:hi-products | A0BFF4CCCF0C |
| [Construction](../tex/construction.tex) | Lemmas 3–4, eq:sm-common | CF0679C22C1B |
| [Comparison](../tex/comparison.tex) | eq:cmp-energy, eq:cmp-dual, eq:cmp-momentum, eq:cmp-orders | 55FF8359763C |
| [Completion](../tex/completion.tex) | eq:lim-regularity, eq:lim-mass | 7E3A111AEA50 |
| [Stability](../tex/stability.tex) | eq:st-free, eq:st-observe, eq:st-source, §§2–4 | 8EB95FB7CF9D |
