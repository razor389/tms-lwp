# A10-01 · Smooth estimates at the input frequency

21 December 2026 · [Graph](A10-01-graph.md) · [Variation](A10-01-variation.md) · [Result](A10-01.md)

Use (G1)–(G2) in the original graph coordinates, $s=7/4$,
$I=[-1,1]$, $E=\|r[D]\|_{H^s}$. Here $D$ is smooth Sobolev
perturbation data and $r=df$ denotes the exact smooth solution's
perturbation slope. We allow $|p|\le A_1$, $Q_p\ge q_1/2$ for
the intermediate graphs. Take $E$ below the common smooth threshold
of [A7 (1)](A7-01.md) and [A9 (1)–(2)](A9-01.md), reduced so
the A7 bound $K E$ for $\sup_I\|r\|_{H^s}$ fits (G4) and the
threshold of [A5 (C5)](A5-01-coordinates.md) on this family.
The further smallness below concerns only the frame at order zero.
All constants allow the plane bounds and the fixed spatial profiles.
All norms below use $dx,dt$ and positive component sums.

## Individual spacetime blocks

For all spatial outputs $k\ge0$ we have
$$
 \|P_k r\|_{L^2_I L^\infty_x}\lesssim E\sqrt{1+k}\,2^{-73k/116},
 \qquad
 \|P_k\Theta\|_{L^3_I L^6_x}\lesssim E 2^{-\tau k},
 \qquad \tau=1/348 . \tag{B1}
$$
Here $\tau$ denotes a decay exponent. To see the uniformity,
work on $[0,1]$ in the constant chart of [A5 (C1)–(C4)](A5-01-coordinates.md).
The normalized half interval has length $n_p\le1$ and the normalized
initial slope size is at most $C E$. In [A5 (S4)–(S6)](A5-01-slabs.md)
the steps $1/2\to4/7\to11/18$ use gaps $1/84,1/396$.
At $\sigma=11/18$ the mass $\int B_\sigma^2$ is $O(E^2)$,
so the count at $2^j$ is at most $C(1+2^{7j/29})$, by partitioning
the normalized interval with density $1+B_\sigma^2$. Both temporal
signs already enter the slab estimates. Summing the squares and
cubes on the respective disjoint interiors gives the two decay
exponents $3/4-7/58=73/116$ and $1/12-7/87=1/348$.
The logarithm in the squared estimate costs $C(1+j)$.
The unit ball uses the slice estimates and Bernstein.

On return, use $C_p(t,x)=(n_pt,D_p(x+\beta_pt))$ and
$d_p=\det D_p$ of A5. At tensor order $b$ the $L_t^uL_x^v$
bound incurs at most $C\|C_p\|^b n_p^{-1/u}d_p^{-1/v}$ with
$(b,u,v)=(1,2,\infty),(2,3,6)$ respectively. Only normalized
blocks with $|j-k|\le 2+\lceil\log_2\sqrt{1+A_1^2}\rceil$ enter
by the spatial stretch, including the ball. Translation preserves
the norms. For negative times reflect $(p_0,f_1)$ to $(-p_0,-f_1)$
and change the sign on each time slot, with the same constants.
Adding the two half-interval powers proves (B1).

## Differentiated background

Now suppose $\operatorname{supp}\widehat{r[D]}\subset
\{|\xi|\le 2\Lambda\}$, $\Lambda\ge1$. This cutoff is on the
**initial data only**. For integers $H\ge2$,
$$
 \|r\|_{C_I H^s}\lesssim E,\qquad
 \|r\|_{C_I H^H}+\|\Theta\|_{C_I H^{H-1}}
                    \lesssim_H E\Lambda^{H-s}. \tag{B2}
$$
Use A7 (1) at $H$ with the input support and the slice version of
(G4) at $l=H$. In particular for each integer $b\ge1$,
$$
 \|\partial^b r\|_{C_I L^\infty}\lesssim_b E\Lambda^b,\qquad
 \|\partial^b r\|_{C_I L^2}+\|\partial^b r\|_{C_I L^3}
                     \lesssim_b E\Lambda^{b-1} . \tag{B3}
$$
Here and below $\partial^b$ allows all mixed derivatives.
For spatial derivatives use the block $L^2$ bounds
$CE2^{-sj}$ up to $2^j\le\Lambda$ and $C_HE\Lambda^{H-s}2^{-Hj}$
above it. Sum after multiplying by $2^{(b+\omega)j}$ with
$\omega=3/2,0,1/2$ respectively and $H>b+2$. For $\omega=3/2$
the resulting power is $b-1/4$. For $\omega=0,1/2$ it is
$\max(0,b+\omega-s)\le b-1$. No borderline exponent occurs.
For mixed derivatives use $\partial_t r=H^i(p+r)\partial_i r$
repeatedly. Each term has bounded coefficient and spatial
derivatives of $r$ of positive orders adding to $b$.
One factor in $L^2$ or $L^3$ suffices, the others use $L^\infty$.
This proof also gives (B3) for positive derivatives of the
coefficients in (G1) and (G2) that depend on $p+r$ alone.

For any fixed integer $M\ge0$ one has
$$
 \boxed{\displaystyle
 \sum_{a=0}^M\Lambda^{-a}
      \|\mathbf D^a\Theta\|_{L^3_I L^6_x}\lesssim_M E .} \tag{B4}
$$
Indeed for $H=100(M+1)$ interpolate the two bounds
$$
 \|P_j\Theta\|_{L^3_I L^6_x}
 \lesssim_H E\min\{2^{-\tau j},\Lambda^{H-s}2^{(2-H)j}\}.
$$
The second uses (B2), Bernstein $L^2\to L^6$ and $|I|=2$.
With weight $\alpha=a/(H-s)$ on the second term, multiplication
by $2^{aj}$ gives the bound
$$
 C_H E\Lambda^a 2^{-\tau(1-88\alpha)j}.
$$
In fact $1+(2-s)/\tau=88$ and $88\alpha<1$.
Summation proves (B4) for ordinary spatial derivatives. For
$\mathbf D^a\Theta$ use $\mathbf\Gamma=U(q)\otimes\partial q$
in the connection matrix convention below and (G2) to write
each term as a bounded coefficient times spatial derivatives
of $r$ of total order $a+1$, all positive. Inside one factor
replace $\partial_i r_\beta$ by $\sqrt Q\,\Theta_{i\beta}$.
Expand by the product rule. The derivative order on $\Theta$
plus those on the remaining coefficients and slopes now totals
$a$. Put that $\Theta$ factor in $L^3_I L^6$ and apply (B3)
in $L^\infty$ to everything else. This proves (B4) with the
original threshold for all $M$. The positive output decay
in (B1) is essential to this particular interpolation.

## A frame directly in the original coordinates

We include the short frame argument needed for the variation
to specify the inputs of the improvement over (A10). It uses
the projection identity of [A2 (R6)](A2-01-frame.md), calculated
here with the stronger integrated Besov norm already available.
Put $\sigma=11/18$ and $B(t)^2=\sum_j2^{2\sigma j}
\|P_jr(t)\|_\infty^2$, so $\int_I B^2\,dt\lesssim E^2$ by A7.
Let $s_{-1}=p$, $s_j=p+S_jr$, $b_j=P_j r$ and
$U(s')=m^{-1}s'/Q(s')$. The matrices of the actual connection
are $U(q)\otimes\partial_\alpha q$ by (G1).
At every time,
$$
 \sum_{j\ge0}\|b_j\|_\infty\lesssim E,\qquad
 \|\partial s_j\|_\infty\lesssim B(t)\,2^{(1-\sigma)j} . \tag{B5}
$$
The first uses $s>3/2$ and the second for spatial derivatives
is a geometric sum. For the time row project (G2) as
$S_j(H^i(q)\partial_i r)$. Sum inputs $b_k$ for $k\le j+4$
using the bounded coefficient and $2^{(1-\sigma)k}B$.
For $k>j+4$ the coefficient $S_{k-3}H^i(q)$ gives zero after
$S_j$ by support. Its complement has $L^2$ norm at most
$CE2^{-sk}$ by the slice version of (G4), with the constant
removed. Bernstein for the outer projection gives a cost
$$
 C E B\, 2^{3j/2}\sum_{k>j+4}2^{(1-\sigma-s)k}
       \lesssim E B\,2^{(3/4-\sigma)j}.
$$
This proves (B5) without imposing an equation on $s_j$.

Start $Y_{-1}$ with columns $T_p=n_p^{-1}(\partial_t-\beta_p)$
and $\partial_1,\partial_2,\partial_3$. Set
$$
 A_j=I_4-U(s_j)\otimes b_j,\quad Y_j=A_jY_{j-1},\qquad
 D_{\alpha,j}=\partial_\alpha Y_j+
             (U(s_j)\otimes\partial_\alpha s_j)Y_j .
$$
By (B5) the products and inverses are uniformly bounded and
$Y_j-Y_{-1}=O(E)$. With $U_j=U(s_j)$, the product rule gives
$$
 \begin{aligned}
 D_{\alpha,j}={}& A_jD_{\alpha,j-1}+
 \big((U_j-A_j U_{j-1})\otimes\partial_\alpha s_{j-1}\\
 &\hspace{18mm}
  -(\partial_\alpha U_j+(\partial_\alpha s_j)(U_j)U_j)
        \otimes b_j\big)Y_{j-1}.
 \end{aligned} \tag{B6}
$$
Here $D_{\alpha,-1}=0$, $|U_j-A_jU_{j-1}|\lesssim |b_j|$.
The additive terms sum at cost $CB^2\sum_j 2^{(1-2\sigma)j}$.
On each fixed smooth solution the series of increments of
$Y_j$ converges in $C^1$ by (B6), (B5), uniform boundedness
of $B$ there and convergence of $s_j$ in $C^1$.
For example, $D_{\alpha,j}-D_{\alpha,j-1}$ adds to the displayed
summable errors just $(A_j-I_4)D_{\alpha,j-1}$.
Consequently the limit columns form a bounded frame with bounded
inverse and uniformly future timelike zeroth column, by the small
slope margin and closeness to the initial basis. In particular
$$
 \sum_{a=0}^3\|\mathbf D Y_a(t)\|_\infty\lesssim B(t)^2 . \tag{B7}
$$
Here $Y_a$ denotes a column of the limit. The bound includes every
time and skew component. Only (B2)–(B4) require band-limited data.
