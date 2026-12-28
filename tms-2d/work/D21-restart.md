# D21d · Direct comparison on a ball

23 December 2026 · [Question](D21.md) · [Physical flow](D21-chart.md) · [Traces](D21-traces.md)

## 1. An equation only on the interior

Fix the plane family of D21b. Let $G$ on $J\times\mathbb R^2$,
$J\subset[-1,1]$ a closed interval containing zero,
have ordinary pairs weakly
continuous into $\mathcal H^{7/3}$ and strongly continuous
into every lower space. Write $r=dG$ and assume only
$$
       E=\sup_J\|r(t)\|_{H^{4/3}}\le d_0 .
$$
Here $d_0$ will be chosen uniformly small. Suppose the
affine height of slope $p$ plus $G$ satisfies D21a (1)
only on $J\times B_4$. No bound for the time derivative
of the slope outside this ball is needed. Then
$$
         G[t]=\mathcal P_t^p(G[0])\quad\text{on }B_{2-|t|},
                              \qquad t\in J . \tag{1}
$$
This is an identity for both entries, also for the small
extensions of D21e.

Use $\mathcal B$ from D21c (2) and set
$V_p(r)=(r_0,\mathcal B(p+r))$. The spatial derivatives
in $\mathcal B$ fall on $r$ alone. On a fixed small
$H^{4/3}$ slope ball we have, for $0<b<1$,
$$
\begin{aligned}
 \|V_p(r)\|_{\mathcal H^{4/3}}&\lesssim\|r\|_{H^{4/3}},\\
 \|V_p(r)-V_p(w)\|_{\mathcal H^b}&\lesssim_b\|r-w\|_{H^b}.
\end{aligned} \tag{2}
$$
Indeed D20a (4) applies to the coefficients on $H^{1/3}$
and $H^{b-1}$. For the undifferentiated difference pair
$r-w$ in $L^{2/(1-b)}$, $\partial_x w$ in $L^2$ and
a test in $H^{1-b}\subset L^{2/b}$. The same proof
bounds the difference after multiplication by a fixed
smooth cutoff $\eta$ by $C_\eta\|\psi(r-w)\|_{H^b}$
if $\psi$ equals one near its support. Expand each
coefficient difference by its averaged derivative and
replace the difference in the expansion by $\psi(r-w)$.
All cutoff multipliers used here are smooth, bounded on
the indicated spaces by Fourier convolution.

## 2. The local error of one restart

Choose $\eta\in C^\infty_c(B_3)$ equal to one on $B_2$
and $\psi\in C^\infty_c(B_4)$ equal to one near its
support. For a step from $t$ to $t+h$ in $J$, $|h|\le1$,
let $w(s)$ denote the perturbation slope of
$\mathcal P^p_s(G[t])$, from $s=0$ to $h$ in either
direction. By D21b (3), $\sup_s\|w(s)\|_{H^{4/3}}\le K E$
with $K=K_{7/3}\ge1$. By D21c (1)–(2), inside $B_4$
the two states have derivatives given by $V_p$.
They start together, so (2) and the spatial gradient
of the velocity give
$$
\begin{aligned}
 \|\psi(r(t+s)-w(s))\|_{H^{1/3}}&\lesssim E |s|,\\
 \|\psi(r(t+s)-w(s))\|_{H^{4/3}}&\lesssim E.
\end{aligned}
$$
The identities in time follow by integration on the
smaller ball, with the given lower traces at the faces.
Interpolate to $H^{1/2}$ and integrate the localized
version of (2) for the state difference. Thus for
$$
 A_h=\mathcal P_h^p(G[t]),\qquad B_h=G[t+h],\qquad
 D_*=A_h+\eta(B_h-A_h)
$$
we have
$$
              \|D_*-A_h\|_{\mathcal H^{1/2}}
                        \lesssim E |h|^{11/6}. \tag{3}
$$

All three states are admissible. Indeed the difference
of their two original heights satisfies
$\|(B_h-A_h)_0\|_{H^{4/3}}\le (1+K)E|h|$ by integrating
the velocities on the full plane. These are strongly
measurable by separability and weak continuity.
Thus the cost of the
cutoff derivative in the slope of $D_*$ is also controlled.
With $C_\eta$ bounding multiplication by $\eta$ and
$\partial_x\eta$ on $H^{4/3}$ it suffices to require
$$
          [K+2C_\eta(1+K)]d_0<c_0
$$
and $K d_0$ inside the coefficient ball. No size bound
on the initial $L^2$ height enters.

## 3. Comparison on the terminal ball

Fix $t_*\in J$ and a monotone partition
$0=t_0,\ldots,t_m=t_*$ of mesh $\delta$. Set
$$
              Y_j=\mathcal P^p_{t_*-t_j}(G[t_j]).
$$
For $t=t_j$, $h=t_{j+1}-t_j$ and $\tau=t_*-t_{j+1}$,
D21b (4) and the definition of $Y_j$ give
$$
         Y_j=\mathcal P_\tau^p A_h,\qquad
         Y_{j+1}=\mathcal P_\tau^p B_h .
$$
The second expression agrees with $\mathcal P_\tau^p D_*$
on $B_{2-|\tau|}$ since $B_h=D_*$ on $B_2$. This is
finite speed for two constructed solutions only.
On the common terminal ball $B_{2-|t_*|}$, the restriction
norm of $Y_{j+1}-Y_j$ at order $1/2$ is therefore bounded
by the global norm of $\mathcal P^p_\tau D_*-\mathcal P^p_\tau A_h$.
Apply D21b (3) and then (3) above. Summing yields
$$
 \|G[t_*]-\mathcal P^p_{t_*}(G[0])\|_{\mathcal H^{1/2}(B_{2-|t_*|})}
                      \lesssim E|t_*|\delta^{5/6}.
$$
Send $\delta$ to zero. This proves (1) for either sign,
including weakly continuous top traces. Equality of the
restricted distributions gives equality pointwise for
the two continuous entries. The proof uses a single
stability constant, and no smoothing of $G$.

For two such extensions on the same plane, including
the same affine constant, agreement of their initial
data on $B_\rho$, $0<\rho\le2$, therefore gives agreement
on $B_{\rho-|t|}$ for $|t|<\rho$. This also holds in the
overlap of their time domains. One can instead apply
D21b (6) to each step, taking the infimum over extensions
of the local error. We use this version next.

## 4. A source measured on the shrinking balls

Keep the trace and small slope assumptions of §1. Allow
$\partial_\alpha\mathcal J^\alpha(p+r)=\mathfrak f$
in $J\times B_4$, where
$\mathfrak f\in L^1_J H^{b-1}(B_4)$, $1/6<b<5/6$.
Take $Y\in\mathcal U_{7/3}^p$, $0<\rho\le2$,
$t_*=\iota d\in J$, $0<d<\rho$. Then
$$
\begin{aligned}
 &\|G[t_*]-\mathcal P^p_{t_*}Y\|_{\mathcal H^b(B_{\rho-d})}\\
 &\quad\lesssim_b
    \|G[0]-Y\|_{\mathcal H^b(B_\rho)}
    +\int_0^d\|\mathfrak f(\iota l)\|_{H^{b-1}(B_{\rho-l})}\,dl .
\end{aligned} \tag{4}
$$
The constant is independent of the radii. Values of
the source outside the cone do not enter the bound.

Indeed $P=p+r$ has uniform positive margin here. The
local momentum primitive now has derivative
$\operatorname{div} j-\mathfrak f$ in $L^1_t H^{b-1}$
on smaller balls. The inverse and current chain rules
of D20d §2 apply after localization. More explicitly,
use inner cutoffs on the time primitive and the spatial
gradient. The multipliers of their averaged inverse
derivatives converge by continuity at $H^{7/6}$ and
D20a (4) with $\delta=1/6$. The coefficient functions
can be restricted to a compact neighborhood of the
actual values. This gives the absolutely continuous
local state equation in $\mathcal H^b$ with
$$
        \partial_t(G[t])=V_p(r)+(0,R),\qquad
                  R=-\frac{Q(P)^{3/2}}{1+|P_{\rm sp}|^2}\mathfrak f .
$$
The sign follows from $Q^{-1/2}H^{00}=-A/Q^{3/2}$.
The displayed multiplier extends using the actual full
slope $p+r$ to a bounded multiplier on $H^{b-1}$.
It preserves vanishing on every open ball by testing
against compact interior tests and smoothing their
products with the multiplier in $H^{1-b}$ there. Taking
the infimum over extensions therefore gives the same
bound on every restriction space.

## 5. Summing the local residual

Use the partition of §3 with $l_j=|t_j|$. During step
$j$ the two slopes agree at its start. On the support of
$\psi$ their difference in $H^b$ after cutoff is bounded by
$$
 C_b\big(\omega_b(\delta)+E\delta^{\alpha_b}\big),\qquad
 \alpha_b=\min(1,4/3-b),
$$
where $\omega_b$ is the modulus of $r$ in $H^b$ on $J$.
For the restart use (2), D21c and interpolation as in §2.
For $G$ the modulus tends to zero by hypothesis.
Integrate the state difference with the source on
$B_{\rho-l_{j+1}}$. For the $V_p$ term use (2) with
$\eta$, which is one on this ball. For the source use
restriction from the larger current ball and §4. Thus
$$
\begin{aligned}
 \|B_h-A_h\|_{\mathcal H^b(B_{\rho-l_{j+1}})}
 &\lesssim_b |h|\big(\omega_b(\delta)+E\delta^{\alpha_b}\big)\\
 &\quad+\int_{l_j}^{l_{j+1}}
        \|\mathfrak f(\iota l)\|_{H^{b-1}(B_{\rho-l})}\,dl .
\end{aligned}
$$
The norm in the integral is measurable. For a fixed
distribution on $B_4$ the restriction norm on an open
ball is the supremum over smaller rational radii by
weak compactness of bounded near-minimizing extensions.
Each fixed restriction is continuous on the original
restriction space.

Apply D21b (6) from the ball of radius $\rho-l_{j+1}$
to the one of radius $\rho-d$. Both initial states are
admissible independently of the source. Sum and let
the mesh go to zero. This gives (4) first for $Y=G[0]$.
Apply D21b (6) once more for arbitrary $Y$.
This is a comparison against an unforced solution. No
existence assertion for a forced local equation is used.
