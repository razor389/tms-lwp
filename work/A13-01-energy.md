# A13-01 · Global regularity, spacetime sums and dependence

21 December 2026 · [Charts](A13-01-charts.md) · [Comparison](A13-01-stability.md) · [Moduli](A13-01-moduli.md) · [Result](A13-01.md)

Take the graph of (C8) on $I=[-R,R]$, $R=2^{-J}$, with
$D\in\mathcal H^l$, real $l\ge s=7/4$. Write $q_0^{\rm in}=q[D]$
for the full initial slope, $q=d\phi$ for the full evolving slope,
and $v=\partial_t\phi$. Use the spatial Fourier blocks
$P_j=S_j-S_{j-1}$, $S_{-1}=0$, $S_j$ of smooth real even symbol
$\rho(2^{-j}\xi)$ with $\rho=1$ on the unit ball and zero at
radius two and above, as in [A10](A10-01.md). Use positive
component sums with $dt,dx$ and write
$$
 \|w\|_{X_a(I)}^2=\sum_{j\ge0}2^{2aj}\sup_{t\in I}
                                       \|P_j w(t)\|_2^2.
$$
Chart norms use $d\tau,dz$. Constants allow the compact plane
bounds, fixed cutoffs and displayed orders. We show radius
factors before allowing dependence on the common $R$.

## Exact reconstruction

Take $\kappa\in C_c^\infty(B_2)$ with integer translates summing
to one as in [A12 (D6)](A12-01-data.md). Write
$\mathcal T_R U=\sum_i\kappa(z_i)U_i(t/R,z_i)$, $z_i=x/R-i$.
The chart fields on these supports coincide in physical variables
for every $t\in I$ by (C8). Thus
$$
 \begin{aligned}
 \phi&=\mathcal T_R\big(h_i+R(p_{i,0}\tau+p_{i,\rm sp}\cdot z+f_i)\big),\\
 q&=\mathcal T_R(p_i+r_i)
    =q_0^{\rm in}+\mathcal T_R\big(r_i(\tau)-r_i(0)\big),\\
 (\partial q,\Theta,\mathbf\Gamma,k)
   &=R^{-1}\mathcal T_R\big(\partial r_i,\Theta_i^{\rm loc},
                            \mathbf\Gamma_i^{\rm loc},k_i^{\rm loc}\big).
 \end{aligned} \tag{E1}
$$
In the last line $\partial$ includes time, with the appropriate
variables on each side. These locally finite identities precede
any norm estimate for the series. A spatial derivative of a
partition factor gives $R^{-1}(\partial\kappa)(z_i)$, whose
sum against the common height or slope is zero. The same holds
for two partition derivatives on the height. The time derivative
of every partition factor is zero. Thus no derivative of an
affine piece with a cutoff has been discarded. In the first line
the localized polynomial part has square-summable $H^{l+1}_z$
norms by [A12 (D2)](A12-01-data.md), since its coefficients cost
$|h_i|+C R|p_i|$. For slope estimates the second line cancels
the plane exactly before projecting.

## Time supremum inside the square sum

Let $e_{i,l}=\|r[F_i]\|_{H^l}$ and $e_i=e_{i,s}$.
The chart bounds and continuity of [A10 (2)](A10-01.md) give
$$
 \|r_i\|_{X_l}+\|(\partial r_i,\Theta_i^{\rm loc},
     \mathbf\Gamma_i^{\rm loc},k_i^{\rm loc})\|_{X_{l-1}}
       \lesssim_l e_{i,l}. \tag{E2}
$$
The last two entries use the explicit graph part of that result,
[A10 (G2)–(G6)](A10-01-graph.md). In detail, (C5)–(C7)
express them as smooth rational or square-root coefficients
of $p_i+r_i$ times one spatial derivative of $r_i$. In the
common analytic ball, expansion in $r_i$ followed by (G3)
costs at degree $m$ at most
$C_l(m+1)^l(C\|r_i\|_{C H^s})^m\|r_i\|_{X_l}$.
The smallness choice for A10 bounds the quantity in parentheses
by $1/2$ independently of $l$, also for these coefficients.
If needed reduce $\epsilon$ in (B2) once before (C2).
Polynomial continuity and the uniform series tails give the same
joint continuity in the plane and perturbation data. The first
two differentiated entries are already stated in A10 (2).

Apply [A12 (2)](A12-01.md) with time exponent $\infty$, spatial,
lattice and sequence exponents all two, and $a=l,l-1$ respectively.
The time-independent $r_i(0)$ costs $C_l e_{i,l}$ by finite
frequency overlap. The two scale factors are $R^{3/2-l}$ and
$R^{-1}R^{3/2-(l-1)}$, which coincide. Both weights are positive.
Each half interval uses a single synthesis estimate, with the
negative half obtained by $\tau\mapsto-\tau$ in the norm. On $I$
use the square sum of the two half bounds. With $(q_0^{\rm in})_-$
at $|\xi|\le R^{-1}$ and $(q_0^{\rm in})_+$ above it, A12 (1)
therefore gives
$$
 \boxed{\begin{aligned}
 &\|q-q_0^{\rm in}\|_{X_l}
      +\|(\partial q,\Theta,\mathbf\Gamma,k)\|_{X_{l-1}}\\
 &\quad\lesssim_l R^{3/2-l}\|(e_{i,l})\|_{\ell^2_i}\\
 &\quad\lesssim_l R^{1-l}\|\partial_x(q_0^{\rm in})_-\|_2
                               +\|(q_0^{\rm in})_+\|_{\dot H^l}.
 \end{aligned}} \tag{E3}
$$
Adding the constant path $q_0^{\rm in}$ gives the $X_l$ estimate
for $q$. The $X$ norms control the uniform Sobolev norms by
Plancherel and finite overlap. The tails over cells converge
in these norms by (E2)–(E3) applied to the corresponding lists,
so the limits are continuous in $H^l$ and $H^{l-1}$ respectively.
This uses continuous chart paths and convergence of all cells
at one fixed $R$. Merely having a finite $X$ norm would not
establish continuity of each time trace.

From (S3) and the distributional identity $\partial_t\phi=v$,
$$
 \phi(t)=\phi_0+\int_0^t v(b)\,db,\qquad
 \|\phi\|_{X_{l+1}}\lesssim_l
           \|\phi_0\|_2+R\|q_0^{\rm in}\|_2+\|q\|_{X_l}. \tag{E4}
$$
Indeed the time primitive agrees with the graph locally by its
initial trace. The ball uses (S3), while for $j\ge1$
$2^j\|P_j\phi\|_2\lesssim\|P_j\partial_x\phi\|_2$.
The same primitive and spatial gradient give continuity in
$H^{l+1}$. Integrate the continuous time slot of $\partial q$
in $H^{l-1}$ to get
$\phi\in C_IH^{l+1}\cap C_I^1H^l\cap C_I^2 H^{l-1}$.
All differentiability at the ends is one-sided.

## Spacetime reconstruction

Define
$$
 \mathcal U_\sigma(w)=\sum_{k\ge0}2^{\sigma k}
                \|P_k w\|_{L^2_I L^\infty_x},\qquad
 \mathcal V_\nu(w)=\sum_{k\ge0}2^{\nu k}
                \|P_k w\|_{L^3_I L^6_x}.
$$
For $U_i=r_i$, $V_i=\Theta_i^{\rm loc}$, (E2) and
[A10 (B1)](A10-01-background.md) as passed to the limit
in A10 give exactly [A12 (B2)–(B3)](A12-01-sums.md).
For clarity, the spacetime input at $j$ costs
$\mathbf1_{j=0}|p_i|+C\sqrt{1+j}\,2^{-73j/116}e_i$ for
the full slope and $C2^{-j/348}e_i$ for the second form.
Both wave signs are already included. By (E1) the output fields
are precisely $q$ and $\Theta$. For $0<\sigma<73/116$,
$0\le\nu<1/348$, apply A12 (B4) on both half intervals,
$$
 \begin{aligned}
 \mathcal U_\sigma(q)
     &\lesssim_\sigma R^{1/2-\sigma}
                    \big(\|p\|_{\ell^2}+\|e\|_{\ell^2}\big),\\
 \mathcal V_\nu(\Theta)
     &\lesssim_\nu R^{-1/6-\nu}\|e\|_{\ell^3}.
 \end{aligned} \tag{E5}
$$
The input order is $\ell^1_j\ell^2_i$ for the first estimate,
$\ell^1_j\ell^3_i$ for the second. The latter uses $c=3,b_1=6$
and thus gains $2^{-(J-k)/2}$ below $k=J$, including the ball.
The common input decay is used even at $\nu=0$.
The estimates bound both sums by $C_{R,\sigma,\nu}\|q[D]\|_{H^s}$
by A12 (D2), (D6)–(D8). More precisely [A12 (3)](A12-01.md) yields
$$
 \begin{aligned}
 \mathcal U_{11/18}(q)&\lesssim
      R^{-427/792}(1+J)^{377/792}\|q[D]\|_{H^s},\\
 \mathcal V_0(\Theta)&\lesssim R^{-41/264}\|q[D]\|_{H^s}.
 \end{aligned} \tag{E6}
$$
Here $\|q\|_{L^2_I B^{11/18}_{\infty,2}}\le\mathcal U_{11/18}(q)$
by Tonelli and sequence inclusion. Optimality of (E6) for
solutions does not follow from tests on arrays.

## Dependence on the data

Let $D_n\to D$ in $\mathcal H^l$ with $D$ in (C1).
Use the same enlarged class, radius and cutoffs for the tail of
the sequence. A12 (1), (D2) applied to differences give convergence
of $F^{(n)}$ in $\ell_i^2\mathcal H^l$ and of $p^{(n)},h^{(n)}$
in the respective square sums. The tails in $i$ are uniformly
small on this convergent family. Indeed the limit has small
tails and the differences tend to zero in the full norms,
with any finitely many earlier members treated separately.
Spatial translates of a fixed localized datum show why boundedness
alone would not suffice.

At any finite set of centers A10 gives joint continuity of
(E2), including plane changes. The tails in the energy
synthesis tend uniformly to zero by the individual bounds in
(E2) and the preceding square sums. Thus (E1)–(E3) give convergence
in $X_l$ for slopes and $X_{l-1}$ for all four differentiated
quantities. For heights use (S1) on the ball output and convergence
of the spatial gradient on the annuli as in (E4). This proves
convergence also in $X_{l+1}$ and in all three indicated
time-continuous spaces.

For any fixed physical output the strong $C_I L^2$ convergence
gives convergence in both required spacetime norms by Bernstein.
To make the tails uniform in (E5), apply (E5) separately to each
graph at slightly larger exponents still below their upper limits.
Above output $K$ this gains $2^{-(\sigma'-\sigma)K}$ and
$2^{-(\nu'-\nu)K}$ respectively. The triangle inequality then
gives strong convergence in all of (E5)–(E6), including at
$\nu=0$. This avoids applying a one-graph estimate to a nonlinear
difference.

For data in every Sobolev order these conclusions hold at
every order with the same $R$. Equation (C7) then gives higher
time derivatives inductively by differentiation of its smooth
coefficients and the product rule, using arbitrarily high
spatial embedding at each step. Thus the solutions are smooth
also across zero. Smooth spatial truncations give such approximants,
and every sequence of smooth Sobolev data converging strongly
at the asserted order has this same limit on $I$, for all
sufficiently late members. Any other smooth timelike solution
with those traces agrees on its common cones by (S4).
