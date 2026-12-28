# L19-02 · Matching the two norms and propagating the weights

25 December 2026 · [L19](L19.md) · Independent calculation, pending fresh review

Assume (L19.1) on each closed interval $K\subset J$ of positive
length. I obtain (L19.2)–(L19.4) and the shifted envelopes below.
The comparison has no small mass hypothesis. The positive error
sequence has sharp uniform cost of order $\kappa^{-1}$, including
when evaluated on exact graphs. This tests one majorant in the proof.

## Setup and inputs

Use the exact graph and fixed slices of [the conventions](../notes/notation.md),
$y=C_pX=(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=d_y F\in C(J,H^\infty)$ smooth up to the faces, $0<|J|\le1$.
Take $2/3\le\gamma\le3/4$,
$E=\sup_J\|q\|_{H^{1+\gamma}}$ small, $\delta_p=E(|p|+E)$.
Then $Q(p+C_p^Tq)\ge Q_p/2$ and $-H_q^{00}\ge1/2$.
Use $w_{ab}=\Theta(e_a,e_b)$ in the successive projection frame,
positive component norms and $dx,dt$. Take $P_l$, $q_l=P_lq$,
$\mu_l=2^l$ including $l=0$ as in the conventions. Use
$$
\begin{aligned}
 b_l(K)&=\mu_l\sup_K\|q_l\|_2+
           \sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2,\qquad
 D_j(K)=\sum_l\min(1,\mu_l/\mu_j)b_l(K),\\
 \mathcal I(K)&=\int_K\sum_l\mu_l\|q_l(t)\|_\infty^2\,dt .
\end{aligned}
$$
Constants use only the plane bounds, cutoffs and profiles unless
a margin is indicated. Input versions are SHA-256 prefixes.

| Source | Version | Locators |
|---|---|---|
| [Card](L19.md) | 03FF03B15988 | (L19.1) under separate test, targets (L19.2)–(L19.4) |
| [Chords](../tex/chords.tex) | B8FFB05CA7B9 | Section 3, `eq:ch-profiles`, `eq:ch-average`, `eq:ch-main`, `eq:ch-flat`, `eq:ch-difference`, `eq:ch-mass` |
| [Reconstruction](../tex/reconstruction.tex) | A3C6ECB7473C | Lemma 1, `eq:rec-weights`, `eq:rec-norms`, `eq:rec-main`, including one slice |
| [Frame](../tex/frame.tex) | B24472725A08 | Section 3.1, `eq:frame-series` and its induction, for the tests alone |

## 1. A direct mixed norm test and the flat evolution

Mixed Hölder with $L^\infty_tL^2_x$ on a block and
$\|P_l q\|_\infty\lesssim\mu_l^{3/2}\|P_lq\|_2$ gives
$$
 \mathcal I(K)\lesssim |K|\sum_l\mu_l^{2-2\gamma}
       \left(\mu_l^{1+\gamma}\sup_K\|q_l\|_2\right)^2.       \tag{1}
$$
The surplus power is positive. For propagation the needed
time integral is instead the $L^1_tL^2_x$ norm of a projected
residual over time at most $\mu_j^{-1}$.

Take $\widehat z(\xi)=\int e^{-ix\cdot\xi}z(x)\,dx$ and let
$\mathcal D z=(\operatorname{div}_x z_{\rm sp},\partial_x z_0)$
act on each column. Its symbol is $i A(\xi)$ with
$$
 A(\xi)=\begin{pmatrix}0&\xi^T\\ \xi&0\end{pmatrix}.
$$
The group $e^{h\mathcal D}$ is unitary in $L^2_x$.
Write $r=\mu_j^{-1}$, $\Pi=P_j$ or $\Pi=\psi_r*$, where
$\psi_r(x)=r^{-3}\psi(x/r)$. For $t,t+h\in K$,
$$
\begin{aligned}
 \Pi w(t+h)-e^{h\mathcal D}\Pi w(t)
  &=\int_0^h e^{(h-\tau)\mathcal D}
        \Pi(\partial_t-\mathcal D)w(t+\tau)\,d\tau ,\\
 \|\Pi w(t+h)-e^{h\mathcal D}\Pi w(t)\|_2
  &\lesssim |h|\delta_p\mu_jD_j(K).
\end{aligned}                                                \tag{2}
$$
The integral is oriented. Differentiate
$e^{(h-\tau)\mathcal D}\Pi w(t+\tau)$ in $L^2$ on the smooth
graph and use (L19.1).
The reverse triangle inequality gives (L19.2) for every $j$.
For $j=0$ or $r>|K|$ one has $\mu_j |h|\le1$. Applying
(2) for all $h$ on the remaining blocks would cost $|K|\mu_j$,
which is unbounded.

## 2. The two closed halves

For $j\ge1$, $r\le |K|$, denote by $K^+$ the first closed half
and by $K^-$ the second, with midpoint $t_m$ in both. Use the
chord profiles $\zeta\ge0$ supported in $(1/32,1/16)$,
$g_*\ge0$ even supported in $|z|<1/4$, both smooth of integral
one, $\psi=-\Delta g_*$. The chord kernel $\mathcal K$ acts in
$dV_{\mathbf g}(R)=\varrho_q(R)\,dt'\,dy'=n\,dt'\,d\mu_g$.
Its difference from the flat kernel **in coordinate measure**
is $\varrho_q(R)\mathcal K-r^{-4}K^\iota((R-P)/r)$, as in
`eq:ch-difference`, with $P=(t,x)$, $R=(t',y')$.
The zero integral and difference estimate there give `eq:ch-flat`.
For either sign $\iota$ this yields
$$
 \sup_{t\in K^\iota}
 \left\|V^\iota(t)-\int\zeta(s)(\psi_r*w)(t+\iota rs)\,ds
 \right\|_2\lesssim\delta_p D_j(K).
$$
Here $s=\iota(t'-t)/r$, the absolute Jacobian in time is $r$
and $\psi((y'-x)/r)=\psi((x-y')/r)$. The samples stay in $K$
even for $r=|K|$. Use (2) at $h=\iota rs$, giving
$$
 T_j^\iota z=\int\zeta(s)e^{\iota rs\mathcal D}(\psi_r*z)\,ds,
 \qquad
 \sup_{K^\iota}\|V^\iota(t)-T_j^\iota w(t)\|_2
     \lesssim\delta_p D_j(K).                               \tag{3}
$$

For $\rho=|\xi|>0$ take the orthogonal projections $\Pi_\sigma(\xi)$
onto $(1,\sigma\xi/\rho)/\sqrt2$ for $\sigma=\pm1$ and $\Pi_0$
onto the two stationary directions $(0,\xi^\perp)$. With
$Z(v)=\int\zeta(s)e^{isv}\,ds$ the symbol is
$$
 \widehat{T_j^\iota}(\xi)
 =|r\xi|^2\widehat g_*(r\xi)
       \sum_{\sigma=0,\pm1} Z(\iota\sigma r\rho)\Pi_\sigma(\xi).
                                                                  \tag{4}
$$
At $\xi=0$ the group is the identity and the test vanishes.
Since $Z(-v)=\overline{Z(v)}$, $Z(0)=1$, the squared norm
of the symbol applied to any column is independent of $\iota$.
For $1/2\le r\rho\le2$ the lower bounds
$\widehat g_*(r\xi)\ge\cos(1/2)$ and
$\operatorname{Re}Z(\iota\sigma r\rho)\ge\cos(1/8)$
follow directly from the supports. Plancherel gives
$$
 \|P_j z\|_2\lesssim\|T_j^+z\|_2=\|T_j^-z\|_2,\qquad j\ge1.
                                                                  \tag{5}
$$
There is no analogous lower bound on the whole ball since the
symbol tends to zero. Also $T_j^+\ne T_j^-$. For a column
$(f,0)$ with nonzero real Schwartz $f$ supported in frequency
on this annulus, their difference has Fourier transform
$$
 2i|r\xi|^2\widehat g_*(r\xi)\operatorname{Im}Z(r\rho)\,
         (0,\xi/\rho)\widehat f(\xi).
$$
The sine is strictly positive on the relevant time support.

For every $l\ge0$ the multiplier on the support of $P_l$ costs
at most $C L_{jl}$, where
$$
 L_{jl}=
 \begin{cases}
  (\mu_l/\mu_j)^2,&l\le j,\\
  (\mu_j/\mu_l)^2,&l>j .
 \end{cases}                                                   \tag{6}
$$
Use the order two zero at the origin and smooth profile decay
at infinity, including on stationary modes. On an angular cap
$\Omega$ of aperture $\theta\le1$ write $Q_\Omega$ for restriction
in spatial Fourier space. With $d\xi=\rho^2d\rho\,d\omega$ the
support has volume $O(\mu_l^3\theta^2)$. Fourier inversion and
Cauchy–Schwarz give
$$
 \|T_j^\iota Q_\Omega P_l z\|_\infty
 \lesssim (2\pi)^{-3/2}L_{jl}\mu_l^{3/2}\theta\,
                      \|Q_\Omega P_l z\|_2.
$$
Summing the absolute bounds on a disjoint partition into
$O(\theta^{-2})$ such pieces loses $\theta^{-1}$ by Cauchy–Schwarz.
In the $L^2$ test used here the disjoint pieces add in squares
by Plancherel. No angular loss or characteristic flux is needed.
Both signs use only the fixed slice $L^2$ norm. The graph
comparison uses the time face current in `eq:ch-mass`.

## 3. Match before recovering the annulus

For $j\ge1$, $r\le|K|$ put $M_j(t)=\|T_j^+w(t)\|_2$.
By (3)–(5) either half has
$|M_j(t)-\|V^\iota(t)\|_2|\lesssim\delta_pD_j(K)$.
Use the last line of `eq:ch-main` on that entire half.
Its enlargement by $\iota[0,r/8]$ lies inside $K$, and the
local $D_j$ and mass are bounded by those of $K$. For times
in opposite halves add the bounds through $M_j(t_m)$. The
two traces $V^+(t_m)$ and $V^-(t_m)$ remain independent.
On all other blocks take $M_j(t)=\|P_jw(t)\|_2$ and apply (2).
Thus for all $s,t\in K$,
$$
 |M_j(t)-M_j(s)|\lesssim(\delta_p+\mathcal I(K))D_j(K).       \tag{7}
$$
The starting norm has coefficient one. Only now recover
$P_j$ at the observation time. For either starting face $t_0$,
$$
 \sup_K\|P_jw\|_2\lesssim M_j(t_0)+
                (\delta_p+\mathcal I(K))D_j(K),\qquad
 M_j(t_0)\lesssim\sum_{l\ge0}L_{jl}\|P_l w(t_0)\|_2.          \tag{8}
$$
The latter follows from $w=\sum_l P_lw$ and (6), or the
diagonal term for a direct test. The test for a long interval
need not have annular support. Omitting the lower blocks
including $l=0$ from the sum would discard nonzero inputs.

## 4. The two sequence estimates

Use $0<\omega_j\le1$, $\omega_j/\omega_l\le
2^{\nu_+(j-l)_++\nu_-(l-j)_+}$, $0\le\nu_+\le1-\gamma$,
$0\le\nu_-\le\gamma$. Write
$$
\begin{aligned}
 \tau_j&=\omega_j\mu_j^\gamma,\qquad
 \sigma_j=\mu_j/\tau_j,\qquad
 \kappa_+=1-\gamma-\nu_+,\quad \kappa_-=\gamma-\nu_-,\quad
 \kappa=\min(\kappa_+,\kappa_-),\\
 E_{\gamma,\omega}(t)&=\|(\tau_l\mu_l\|q_l(t)\|_2)_l\|_{\ell^2},\\
 H_{\gamma,\omega}(K)&=\|(\tau_l b_l(K))_l\|_{\ell^2},\qquad
 W_{\gamma,\omega}(K)=
     \|(\tau_l\sup_K\|P_lw\|_2)_l\|_{\ell^2}.
\end{aligned}
$$
Both $\tau,\sigma$ are nondecreasing. In (6),
$(\tau_j/\tau_l)L_{jl}\le 2^{-|j-l|}$. Thus Young on $\ell^2$
and the single slice estimate `eq:rec-main` give, even for
$\kappa=0$,
$$
 \|(\tau_j M_j(t_0))_j\|_{\ell^2}
 \lesssim \|(\tau_l\|P_lw(t_0)\|_2)_l\|_{\ell^2}
 \lesssim E_{\gamma,\omega}(t_0).                             \tag{9}
$$
For the errors write $\tau_j D_j(K)=\sum_l A_{jl}\tau_l b_l(K)$,
where
$$
 A_{jl}=
 \begin{cases}
   \sigma_l/\sigma_j\le 2^{-\kappa_+(j-l)}, &j\ge l,\\
   \tau_j/\tau_l\le 2^{-\kappa_-(l-j)}, &j<l .
 \end{cases}                                                 \tag{10}
$$
If $\kappa>0$, convolution bounds the $\ell^2$ output by
$C\kappa^{-1}H_{\gamma,\omega}(K)$. A single row costs
$C\kappa^{-1/2}H_{\gamma,\omega}(K)$ by Cauchy–Schwarz.
These bounds are uniform for arbitrary input and output
truncations. Smoothness ensures summability of the unweighted
input expansions. We took each supremum before the output sum.
Equations (8)–(10) prove the first line of (L19.4),
$$
 W_{\gamma,\omega}(K)
 \le C E_{\gamma,\omega}(t_0)
   +C\kappa^{-1}(\delta_p+\mathcal I(K)) H_{\gamma,\omega}(K).
                                                                  \tag{11}
$$

## 5. First small mass step and recombination

On $K$ the other part of `eq:rec-main` gives
$$
 H_{\gamma,\omega}(K)\lesssim
        \omega_0\|P_0q(t_0)\|_2+W_{\gamma,\omega}(K).
$$
The trace occurs once and is bounded by $E_{\gamma,\omega}(t_0)$.
At the ball only the upper derivative estimate is available
by Bernstein. Recover the slope by integrating $P_0\partial_tq$
over time at most one, as in that lemma.
Combining with (11) gives
$$
 H_{\gamma,\omega}(K)+W_{\gamma,\omega}(K)
 \le C_0 E_{\gamma,\omega}(t_0)+
 C_1\kappa^{-1}(\delta_p+\mathcal I(K))H_{\gamma,\omega}(K).
$$
Take a fixed $c>0$ so $2C_1c\le1/2$ and the original smallness
threshold so $\delta_p\le c\kappa$. **Here** impose
$\mathcal I(K)\le c\kappa$. Absorption gives
$H_{\gamma,\omega}(K)+W_{\gamma,\omega}(K)
\le C_* E_{\gamma,\omega}(t_0)$ with $C_*\ge2$ independent of
the margin. Higher norms enter no constant.

Start from either face of $J$. If $\mathcal I(J)=0$ use one
piece. Otherwise use $m=\lceil\mathcal I(J)/(c\kappa)\rceil$
consecutive closed pieces $K_i$ of equal mass by continuity
of the integral. This is one partition for every $j$.
Recompute $b_l(K_i),D_j(K_i)$, the tests and their halves
on each piece. The long or short choice can change. Substituting
$D_j(J)$ here would lose local absorption. The next trace is
bounded by $H_{\gamma,\omega}(K_i)$, so
$$
 H_{\gamma,\omega}(K_i)+W_{\gamma,\omega}(K_i)
 \le C_*^i E_{\gamma,\omega}(t_0),\qquad 1\le i\le m.
$$
For each $l$ there are five nonnegative summands in $b_l$.
Each takes the maximum over pieces independently, so
$b_l(J)^2\le5\sum_i b_l(K_i)^2$. For the field the analogous
factor is one. Sum in $l$ and then the geometric series in $i$.
Since $m\le1+\mathcal I(J)/(c\kappa)$, this proves
$$
 H_{\gamma,\omega}(J)+W_{\gamma,\omega}(J)
 \le C\exp(C\mathcal I(J)/\kappa)E_{\gamma,\omega}(t_0).
                                                               \tag{12}
$$
There is no factor depending on the frequency or on $|J|^{-1}$.
In particular, recombination did not commute the time supremum
with a sum in frequency.

## 6. Shifted orders and envelopes

Fix $0<a<1$ and use the same definitions with $a$ in place
of $\gamma$ in the powers, keeping $E$ at the original
$1+\gamma$ order. Allow a weight $\eta_l\in(0,1]$ with the
same ratio condition and exponents $\beta_\pm\ge0$ satisfying
$\kappa_a=\min(1-a-\beta_+,a-\beta_-)>0$.
To apply (11)–(12) take
$$
 \omega_l^{(M)}=\min(1,2^{-M}\mu_l^{a-\gamma}\eta_l),\qquad
 \nu_+=(a-\gamma+\beta_+)_+,\quad
 \nu_-=(\gamma-a+\beta_-)_+ .
$$
Clipping a positive ratio at a common ceiling preserves its
upper bound whenever that bound is at least one. The margin
is $\min(1-\gamma,\gamma,\kappa_a)\ge\min(1/4,\kappa_a)$.
Multiply by $2^M$ and let $M\to\infty$ by monotone convergence.
The same estimates hold at $a$, with constants adjusted by an
absolute factor, for $E$ sufficiently small depending on
$\kappa_a$. In particular $\eta=1$ gives the unweighted shift
for every $0<a<1$. Smallness of the shifted trace is not used.

For a fixed center $j$ choose
$\eta_l=2^{-\beta_+(j-l)_+-\beta_-(l-j)_+}$. Its base two logarithm
has slopes $\beta_+$ to the left, $-\beta_-$ to the right.
Set
$$
 c_{a,j}(t_0)=
 \left(\sum_{l\ge0}2^{-2\beta_+(j-l)_+-2\beta_-(l-j)_+}
       \mu_l^{2+2a}\|q_l(t_0)\|_2^2\right)^{1/2}.
$$
The $j$th terms of (12) and the single row of (10) give
$$
 \mu_j^a\left(b_j(J)+\sup_J\|P_jw\|_2+
                    \sqrt{\kappa_a}\,D_j(J)\right)
 \le C e^{C\mathcal I(J)/\kappa_a} c_{a,j}(t_0).             \tag{13}
$$
Taking $a=\gamma$ and $\beta_+=\beta_-=\beta\in
(0,\min(\gamma,1-\gamma))$ gives a symmetric exponential
envelope. For $\beta_\pm>0$, summing $c_{a,j}^2$ in $j$ costs
at most $C(\beta_+^{-1}+\beta_-^{-1})E_{a,1}(t_0)^2$
by the geometric sums.

## 7. Which margins does the positive error sequence need?

For one fixed weight under the closed ratio bounds, let $L_*$ be
the least positive integer $d$ such that for all $l\ge0$,
$$
 \tau_{l+d}\ge2\tau_l,\qquad \sigma_{l+d}\ge2\sigma_l.
                                                                  \tag{14}
$$
Set $L_*=\infty$ if there is none. The norm of the matrix (10)
on nonnegative $\ell^2$ inputs is comparable to $L_*$.
Indeed when finite, iteration and monotonicity give
$A_{jl}\le2^{-\lfloor |j-l|/L_*\rfloor}$ and hence the upper
bound. If (14) fails for $d$, on the offending interval of
$d+1$ indices one entire triangle of $A$ has entries at least
$1/2$. Input ones there yield output at least $c(d+1)$ on a
fixed fraction of those rows. Take $d=L_*-1$ or arbitrarily
large $d$, using the diagonal for $L_*=1$. This also gives
row cost at least $c\sqrt{d+1}$ on those rows. Thus naming a
zero margin alone need not imply failure for a particular weight.

* For $\kappa_-=0$, $\omega_l=2^{-\gamma l}$ makes $\tau$
  constant. High inputs add without any decay at lower outputs.
* For $\kappa_+=0$, $\omega_l=2^{-(1-\gamma)(M-l)_+}$ makes
  $\sigma$ constant through $M$. Low inputs add without decay
  at higher outputs in this segment. Let $M$ increase.

For a small positive gap $\epsilon$ replace $\gamma$ in the
first **weight** by $\gamma-\epsilon$, or $1-\gamma$ in the
second by $1-\gamma-\epsilon$. On segments of length
$d\le1/(2\epsilon)$, within $[0,M]$ in the second case,
the same triangular lower bound holds. Hence (10) has sharp
uniform order $\kappa^{-1}$, and its row estimate has sharp
order $\kappa^{-1/2}$. This is independent of the lossless
summation in (9).

### Testing (10) on exact graphs

Fix any admissible plane. The preceding tests survive even
for $b_l(J)$ on a smooth exact graph on $J=[0,1]$. On the
chosen interval of $d+1$ indices take every fourth index,
forming a set $S$ with $|S|\simeq d+1$. Take a real Schwartz
$f$ of unit $L^2$ norm with smooth nonnegative Fourier transform
in a thin annulus around $|\xi|=1$. There $\chi(\xi)$ and
$\chi(\xi)-\chi(2\xi)$ are both at least $1/2$, by continuity.
Use $f_l(x)=\mu_l^{3/2} f(\mu_l x)$ and data
$$
 F(0)=0,\qquad q_{\rm t}(0)=
      \alpha\sum_{l\in S}(\mu_l\tau_l)^{-1} f_l,\qquad \alpha>0 .
                                                                  \tag{15}
$$
They are compatible. No other selected block meets $P_l$ for
$l\in S$. By finite overlap and adjacent ratios between one
and two for $\tau$, we have
$$
 E_{\gamma,\omega}(0)\simeq \alpha\sqrt{|S|},\qquad
 \tau_l b_l(J)\ge\alpha/2\quad(l\in S).
$$

To bound the denominator uniformly, fix $S,\omega$ first
and let $R=2\max_{l\in S}\mu_l$. Choose $\alpha_0$ so the
data at amplitude $e^{2R}\alpha_0$ are sufficiently small
for the induction in `eq:frame-series`. Its homogeneous degree
$n$ terms are finite Duhamel integrals, defined at every
finite time before summation. With $h_0$ the $H^{1+\gamma}$
norm of the data at amplitude $\alpha_0$, homogeneity yields
on $|t|\le1$ at amplitude $\alpha\le\alpha_0$
$$
 \operatorname{supp}\widehat v_n(t)\subset\{|\xi|\le nR\},
 \qquad
 \|v_n(t)\|_{H^{1+\gamma}}
 \le (\alpha/\alpha_0)^n h_0 2^{1-n}n^{-2}e^{(2-n)R}.
$$
Indeed the induction's time factor is $e^{Rn|t|}$ and scaling
back supplies $e^{2R(1-n)}$. The linear term is unitary on
each block. The terms $n\ge2$ sum at every spatial Sobolev
order and contribute $O_{S,\omega}(\alpha^2)$ in
$C(J,H^{2+\gamma})$, hence also in
$\|v\|_{X_{1+\gamma,\omega}}=
\|(\mu_l\tau_l\sup_J\|P_l v\|_2)_l\|_{\ell^2}$
by the extra derivative and $\sum_l 2^{-2l}<\infty$.
Absolute convergence gives the solved equation. The mixed
rows recover $q=dF$ by integration in time. The graph is smooth
and timelike with $E\to0$ and $\mathcal I(J)\to0$, the latter
by (1) and the higher regularity just obtained.

Apply `eq:rec-main` on the closed weight range. Taking $\alpha$
small enough for each test gives
$$
 H_{\gamma,\omega}(J)\lesssim
 E_{\gamma,\omega}(0)+O_{S,\omega}(\alpha^2)
 \lesssim\alpha\sqrt{|S|}.
$$
The triangular sum still has $\gtrsim d+1$ selected inputs
on a fixed fraction of the rows for large $d$. Therefore
$$
 \|(\tau_j D_j(J))_j\|_{\ell^2}
       \gtrsim (d+1) H_{\gamma,\omega}(J).                    \tag{16}
$$
All constants in (16) are uniform. The data amplitude may be
arbitrarily small depending on the test. This proves loss for
the **positive majorant** on exact graphs. Here the true
$H_{\gamma,\omega}(J)$ is already bounded by the trace.
No failure of (L19.4) at a zero margin follows from (16).
Taking just one large $l$ in (15) with unit weight also attains
the Bernstein power in (1) on the initial slice by Fourier
positivity at the spatial origin. This is a slice test only.

## 8. Boundary of the calculation

For this derivation the separate input to verify is (L19.1)
for the two convolutions. Once it is available, the first
spacetime issue beyond (12) is a bound for
$$
 \mathcal I(K)=\sum_{j\ge0}\mu_j
         \|P_j q\|_{L^2(K;L^\infty_x)}^2
 \ \stackrel{?}{\lesssim}_{\gamma}\ H_{\gamma,1}(K)^2
 \quad\text{for }\gamma>2/3,\quad \mathcal I(K)\le\eta_0 .   \tag{17}
$$
Here $\eta_0>0$ is fixed small and the original $E$ hypothesis
is retained. This sufficient form would combine with (12)
to improve the mass bootstrap strictly for small trace.
Indeed use (12) with $\omega=1$ on each interval starting at
the data face, then choose the trace so the upper bound in
(17) is at most $\eta_0/2$. Continuity of the mass excludes
a first crossing. Estimate (1) leaves the surplus power.
No spacetime improvement, construction, stability assertion
or unrestricted $\gamma=2/3$ conclusion is supplied here.
