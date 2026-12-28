# A18-01 · Uniform tails and continuity of the second differential

22 December 2026 · [Estimate](A18-01-estimate.md) · [Tests](A18-01-tests.md) · [Result](A18-01.md)

Use $s=7/4$, $r=3/4$, $\alpha=r-1=-1/4$.
Take smooth backgrounds $D_n\to D$ in the open family
$\mathcal U$ of [A17](A17-01.md) with the $\mathcal H^s$
topology. Consider all smooth directions $H,E$ of norm
at most one in $\mathcal H^{r+\delta}$ for a fixed $\delta>0$.
Constants and convergence are uniform on both input balls.
Retain the signed $I=[-R,R]$, $z=Z_{D_n}[H]$, $w=Z_{D_n}[E]$
and $F=\partial q$ on each graph. For thresholds $K$ use
$T_a(K,\cdot)$ of A17, including its slice version.

## High outputs

Set
$$
 \tau(K)=\sup_{n,H,E} T_r(K,(F,dz,dw)).
$$
This tends to zero by [A13 (2)](A13-01.md) and
[A17 (H1)](A17-01-tail.md).
By [E3–E4](A18-01-estimate.md),
$T_\alpha(K,d\mathcal B)$ tends to zero uniformly. For the
source $J=P(Y-\mathcal B)$ we have
$$
 \int_I T_\alpha(K,J(t))\,dt
       \lesssim \tau(K-C)+2^{-K/84} . \tag{L1}
$$
Indeed the tails of $j=dz-FV_z$ and $l=dw-FV_w$ are bounded
by $C(\tau(K-C)+2^{-K/4})$ from [A17 (H2)](A17-01-tail.md)
and (V1). In (E7) the spatial derivative of $E_z l$ uses
(E6) and similarly for the exchanged term. All other terms
in (I5)–(I6), (E7) and the solved $00$ formula are bounded
before the exterior coefficients in $L^1_I H^{-5/21}$ or
$L^1_I H^{-3/14}$. These gain at least $1/84$ over $\alpha$.
Use (E2) on the coefficients including the final division
by $G^{00}$. Only finitely many fixed shifts of $K$ are needed.

To pass through propagation fix a lower threshold $J_0\ge1$.
Cut the data of $Y-\mathcal B$ and the velocity jumps
$J/G^{00}$ at $S_{J_0}$. For the high remainders use A16 (1)
at $\alpha$ exactly as in (E8). Their total cost is uniformly
small as $J_0\to\infty$ by (L1) and the initial gradient
tail. The low inputs have bounded order-zero gradient cost
$C2^{J_0/4}$ including the $L^1$ jump cost. By A16 (1) at
zero their output tail at $\alpha$ is at most
$C2^{-(K-J_0)/4}$. First choose $J_0$, then $K$. Adding
the correction proves
$$
 \boxed{\displaystyle
 \lim_{K\to\infty}\ \sup_{n,H,E}
                  T_\alpha(K,dY_{D_n}[H,E])=0 .} \tag{L2}
$$
No higher-order continuity of the coefficients of a wave
propagator has been assumed.

## Stronger Fréchet target

Write $\Phi(D)=d\phi[D]$. Use [A17 (D5)](A17-01-flow.md)
at order $-1$ first. On smooth backgrounds its bilinear map
is $dY_D[H,E]$ by the equation, zero data and uniqueness.
At $k\le K$ its difference on two backgrounds has order
$\alpha$ cost bounded by $2^{(1+\alpha)K}$ times the
$X_{-1}$ cost, including the ball. With $\delta=1$ this
tends to zero along the sequence for fixed $K$, in bilinear
operator norm on $\mathcal H^s$ by A17.
Together with (L2), this proves convergence in the stronger
bilinear norm into $X_\alpha$. Interleaving gives independence
of approximation and the inclusion into $X_{-1}$ identifies
the limit with the existing second derivative there.
Approximating each rough background along any convergent
sequence to within $1/n$ in both data and this operator
norm gives continuity everywhere on $\mathcal U$.

In particular, for $H,E\in\mathcal H^s$,
$$
 \|D^2\Phi(D)[H,E]\|_{X_\alpha}
     \lesssim\|q[H]\|_{H^r}\|q[E]\|_{H^r} . \tag{L3}
$$
This follows from (E8) by homogeneity, approximation of both
directions and the preceding convergence. For each $D$ it
extends to $\mathcal H^r$ directions by density. At that
order the output still solves the zero-data mixed equation
by A17 (D5) and the continuous embedding into $X_{-1}$.
The extension is strongly continuous on each fixed pair
of directions by density. It is continuous in bilinear
operator norm on $\mathcal H^{r+\delta}$ for every $\delta>0$.
Indeed for $0<\delta<1$ cut both inputs at $S_j$. The omitted
terms cost $O(2^{-\delta j})$ by (L3), and fixed-cutoff
inputs have uniformly bounded $\mathcal H^s$ norm at fixed $j$.
The same approximation, or passage from smooth backgrounds,
gives (L2) also along rough convergent sequences.

For any segment $D+\theta H$ contained in $\mathcal U$,
A17 gives, as operators on $\mathcal H^s$,
$$
 \mathcal T_{D+H}-\mathcal T_D
   =\int_0^1 D^2\Phi(D+\theta H)[H,\cdot]\,d\theta . \tag{L4}
$$
The identity holds initially in $X_{-1}$. Both sides now
belong to the operator space into $X_\alpha$, with a continuous
integrand in that norm. Injectivity gives (L4) there. Subtract
the integrand at zero and bound the remainder by
$\|H\|_{\mathcal H^s}$ times the maximum change of the
bilinear operator along the segment. This is
$o_D(\|H\|_{\mathcal H^s})$ by continuity. Thus
$\Phi\in C^2(\mathcal U,X_\alpha)$. The height belongs to
$C^2(\mathcal U,X_{\alpha+1})$ by the bounded linear
reconstruction from its initial height and gradient, using
the velocity primitive on the ball and inversion on annuli.

## Quantitative consequences

Let $D,D'\in\mathcal U$ and
$\rho=\|q[D']-q[D]\|_{H^r}$. Sufficiently small $\rho$
keeps the entire segment within the enlarged A13 bounds,
but can lose the strict margin defining $\mathcal U$.
For this step run the preceding proof on the larger open set
obtained by replacing $7q_*/8$ by $13q_*/16$.
All arguments remain valid with the same interval and
adjusted thresholds. In (C1) of A17 and any initial cutoff
one can take each loss in $Q$ smaller than $q_*/32$ by
[A15 (P2)](A15-01-pairs.md) and the uniform cutoff error.
Then for small $\rho$ the whole segment lies in that larger
set by (P2) and convexity of the norm. Apply (L4) and (L3).
For larger $\rho$ use the two individual A17 (R1) bounds.
Interpolating the square sums with order $r$ gives
$$
 \boxed{\displaystyle
 \|(\mathcal T_{D'}-\mathcal T_D)E\|_{X_a}
      \lesssim \min(1,\rho)^{r-a}\|q[E]\|_{H^r},
                \qquad -1/4\le a<3/4 .} \tag{L5}
$$
The estimate extends to $\mathcal H^r$ inputs by density.
On segments in $\mathcal U$ the same integration of the
first differential gives the uniform Taylor bound
$$
 \|\Phi(D')-\Phi(D)-\mathcal T_D(D'-D)\|_{X_a}
      \lesssim \rho^{1+r-a},\qquad -1/4\le a<3/4 . \tag{L6}
$$
For this last application the base of each comparison stays
in $\mathcal U$. Both powers are tested on exact solutions.
