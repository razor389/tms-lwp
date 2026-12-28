# M0-07 · Forcing by the graph potential on one interval

24 December 2026 · Independent trilinear calculation for
[M0.3](M0.md) using [L6](L6-04-result.md)

**Claim.** In the normalized graph chart of [L7](L7.md), take
a smooth exact $q=dF\in C(J,H^\infty)$ with $|p|\le A_1$, $Q_p\ge q_1>0$,
$Q(p+C_p^Tq)\ge Q_p/2$ and $E=\sup_J\|q\|_{H^{1+\gamma}}$
sufficiently small, $2/3\le\gamma\le3/4$. On a closed interval
$K\subseteq J$ of length $0<h\le1$ suppose $\mathcal I(K)\le1$.
Let $Z$ be smooth with the $L^6_x$ representative of $\dot H^1_x$
at each time, $G=dZ$ locally $C^1$ up to the faces, and
$$
 \mathcal E_K(G)=\sup_K\|G\|_2+
 \|(\mathbf D^\alpha G_\alpha,dG)\|_{L^1_K L^2_x}<\infty .
$$
In positive component norms with $dt,dx$ we have
$$
 \big\|\,|\Theta|^2 Z\big\|_{L^1_KL^2_x}
 \lesssim h^{2\gamma-1} H_\gamma(K)^2\,\mathcal E_K(G).        \tag{F1}
$$
The constants and smallness threshold can depend on the plane
bounds, fixed profiles and cutoffs. They are uniform on the
stated range of $\gamma$, for both time directions and all
smooth exact approximants under these assumptions, independently
of higher norms, length and frequency truncations. The bound on
$\mathcal I(K)$ is assumed also at $\gamma=2/3$.

## Time intervals at each spatial output

Use the spatial blocks of [the conventions](../notes/notation.md)
and $b_l,D_j,c_j,H_\gamma$ of [L7-01 (1)](L7-01-count.md), all
on $K$. Thus $\lambda=2^j$,
$c_j=\lambda^\gamma\sum_l\min(1,2^{l-j}) b_l$ and
$\|c\|_{\ell^2}\lesssim H_\gamma(K)$ by the two geometric tails.
This includes both time and spatial derivatives in $b_l$ with
the time supremum inside the sequence.

For $\lambda h\ge1$, $j\ge1$, take $M=2^k$ the dyadic floor
of $\lambda^{2/3}h^{-1/3}$, hence $1\le M\le\lambda$.
By [L0-01 (G5)](L0-01-geometry.md) the kernel $2^{-|k-l|/2}$
on $\sqrt{\mu_l}\|q_l\|_\infty$ gives
$\mathcal J_k(K)=\int_K\Lambda_k^2/M\,dt\lesssim\mathcal I(K)$.
Cut $K$ by equal increments at most a fixed small $\eta_0\le1$ of
$$
 (M^2/\lambda)\,dt+(\lambda/M)(\Lambda_k^2/M)\,dt+B^2\,dt .
$$
Taking the ceiling of the total divided by $\eta_0$ gives at most
$C_{\eta_0}(1+(\lambda h)^{1/3})$ pieces. Indeed the first two
total costs are at most $(\lambda h)^{1/3}$ and
$C(\lambda h)^{1/3}$ respectively. On each piece $I$,
$M(1+M|I|)\le2\lambda$ and
$M|I|\mathcal J_k(I)=(M^2|I|/\lambda)(\lambda\mathcal J_k(I)/M)
\le\eta_0^2$. The other two L6 budgets are directly small.
Use a single interior anchor with
$|I|\Lambda_k(t_*)^2\le2M\mathcal J_k(I)$ on each piece for
both signs and all restrictions. Choose the thresholds for the
finite list of exponents below.

Write $a$ for the **reciprocal** time exponent, $0<a<1/2$,
$1/z=1/2-a$. Define
$$
 W_{r,a}(y)=
 \begin{cases}
 y^{3a-r},&y\le1,\\
 y^{7a/3-r},&y>1 .
 \end{cases}
$$
Then
$$
 \begin{aligned}
 \|P_j\Theta\|_{L^{1/a}_K L^z_x}
  &\lesssim h^{\gamma-2a} W_{\gamma,a}(\lambda h)c_j,\\
 \|P_j Z\|_{L^{1/a}_K L^z_x}
  &\lesssim h^{1-2a}W_{1,a}(\lambda h)\mathcal E_K(G)
      \qquad (a\ge1/3).
 \end{aligned}                                                   \tag{F2}
$$
For $\lambda h\ge1$ use [L6-04 (1)–(2)](L6-04-result.md)
in ordinary time. Each piece costs $C\lambda^{2a}$ times
$D_j(I)\le D_j(K)$ for $\Theta$, or
$\mathcal E_I(G)\le\mathcal E_K(G)$ for $G$.
Adding powers $1/a$ costs $C(\lambda h)^{a/3}$.
On the output annulus recover $P_j Z$ from $P_j\partial_i Z$
with the smooth enlarged multiplier
$\lambda^{-1}(-\mathrm i\zeta_i/|\zeta|^2)$, $\zeta=\xi/\lambda$,
summed over $i=1,2,3$. For $\lambda h<1$, $j\ge1$, use
[L6-04 (18)](L6-04-result.md) for $\Theta$ and the slice energy
for $G$, with $h^a\lambda^{3a}$ by Bernstein. The first line
at $j=0$ follows from $\|\Theta\|_2\lesssim\sum_l b_l(K)$.

For the remaining ball, $z\ge6$ gives
$\|P_0 Z\|_z\lesssim\|Z\|_6\lesssim\|\partial_x Z\|_2$.
For the second inequality on compactly supported functions,
bound $|Z|^4$ along each coordinate by
$4\int |Z|^3|\partial_i Z|\,dx_i$. Multiply all three bounds,
take the square root and integrate. The integral of
$\sqrt{f_1(x_2,x_3)f_2(x_1,x_3)f_3(x_1,x_2)}$ is at most
$\prod_i\|f_i\|_1^{1/2}$ by Cauchy–Schwarz in $x_1$ then in
$(x_2,x_3)$. This gives
$\|Z\|_6^6\lesssim\|Z\|_6^{9/2}\|\partial_x Z\|_2^{3/2}$.
A radius-$R$ cutoff passes to the limit by the $L^6$ tail
on its derivative annulus. Thus (F2) holds through the ball.

## Three inputs and the sum

For $(P_j\Theta,P_l\Theta,P_n Z)$ start at reciprocal time
exponents $(2/7,2/7,3/7)$, respectively. Their sum is one,
and the reciprocal spatial exponents sum to $1/2$. At these
values each $W_{r,a}\le1$ through both endpoints of $\gamma$.
Indeed the high exponents are $2/3-\gamma,2/3-\gamma,0$,
and the low exponents are $6/7-\gamma,6/7-\gamma,2/7$.
To make the sum converge transfer $1/84$ from a largest
frequency to a smallest one, breaking ties by position.
All exponents still meet (F2) and both Hölder equalities.
The total power of $h$ is $2\gamma+1-2=2\gamma-1$.

The logarithm of $W_{r,a}(y)$ to base two is affine in $a$.
As a function of $\log_2 y$, the coefficient
$\partial_a\log_2 W_{r,a}(y)$ has slopes $3$ and $7/3$ below
and above zero respectively and is continuous. Hence the transfer
gives the gain
$$
 2^{-(\max(j,l,n)-\min(j,l,n))/36}.
$$
Using spatial Hölder then time Hölder on **all of $K$**,
the norm of the product of absolute values costs at most
$$
 C h^{2\gamma-1}\mathcal E_K(G)c_j c_l\,
       2^{-(\max(j,l,n)-\min(j,l,n))/36}.                      \tag{F3}
$$
The input estimates already used their own time partitions.
No intersection count remains. Summing first in $n$ leaves a
kernel bounded by $C(1+|j-l|)2^{-|j-l|/36}$, counting the
indices between $j,l$ and two geometric tails. Young and
Cauchy–Schwarz on the other two inputs prove (F1). Every
interaction including high inputs returning to the output ball
is in the absolute sum. No square summation of the $Z$ inputs
or cancellation in a signed contraction is needed.

For identification, the finite sums are spatial cutoffs and
converge slice by slice in $L^6_x$. The triple products converge
in $L^1_KL^2_x$ by Hölder and dominated convergence, using
$\sup_K\|\Theta\|_6<\infty$ on the fixed smooth graph and the
representative estimate for $Z$. These auxiliary bounds serve
only to identify the limit. Equivalently, the absolute sums
dominate the product of the limiting fields.

As a scaling check on the time power, take two fixed flat
free waves $f,g$ with smooth unit-annulus data and nonzero
$|\partial^2 f|^2g$ on a neighborhood inside $[0,1]\times
\mathbb R^3$. For instance use zero initial velocities and
equal initial displacements with nonnegative even Fourier bump.
On $[0,1/\lambda]$ replace $\Theta$ by
$\lambda^{3/2-\gamma}(\partial^2 f)(\lambda t,\lambda x)$ and
$Z$ by $\lambda^{1/2}g(\lambda t,\lambda x)$.
The first field is the Hessian of
$\lambda^{-1/2-\gamma} f(\lambda t,\lambda x)$ and has bounded
slope sequence norm $H_\gamma$ by finite overlap and scaling.
The second has constant gradient energy with vanishing source.
The left side has order $\lambda^{1-2\gamma}$.
This tests the free multilinear scales only.

## Signed pairing and forced estimate

Set $\mathcal V=H_q^{\alpha\mu}H_q^{\beta\nu}
\Theta_{\alpha\beta}\Theta_{\mu\nu}$. Its signs are Lorentzian,
and $|\mathcal V|\lesssim|\Theta|^2$ by the coefficient bounds.
For a given smooth solution of
$(\square_{\mathbf g}+\mathcal V)Z=f$ with the same representative,
finite gradient energy and $f\in L^1_K L^2_x$, we have
$\mathcal L(dZ)=(f-\mathcal V Z,0)$.
Initially $\mathcal V Z\in L^1_KL^2_x$ by the fixed smooth
graph bound and $Z\in L^\infty_KL^6_x$. Thus (F1) applies.
Write $A=\sup_K\|dZ\|_2$, $R=\|\mathcal V Z\|_{L^1_KL^2_x}$,
$F_1=\|f\|_{L^1_KL^2_x}$. Then
$$
 R\le C h^{2\gamma-1}H_\gamma(K)^2(A+F_1+R).
$$
By [L2-04 (1)](L2-04-result.md) from either face and
$\mathcal I(K)\le1$, $H_\gamma(K)\lesssim E$.
Decrease the slope threshold to absorb $R$. For $f=0$
and the bounded L0 column $e_0$, this proves
$$
 \left|\int_{K\times\mathbb R^3}\mathcal V Z\,e_0(Z)\,dV_{\mathbf g}\right|
 \lesssim RA\lesssim h^{2\gamma-1}H_\gamma(K)^2 A^2             \tag{F4}
$$
since $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
In particular (M0.3) holds at $\gamma=2/3$ under the stated
mass assumption. For general forcing [L6-04 (10)](L6-04-result.md)
gives $A\le C(\|dZ(s)\|_2+F_1+R)$ for any $s\in K$.
A further fixed reduction of the threshold absorbs the resulting
multiple of $A$, giving $A\lesssim\|dZ(s)\|_2+F_1$.

The gain uses evolution of the third input. It leaves
$\|\mathcal V\|_{L^1_K L^3_x}$ in (M0.1) open.
No unweighted bound on $\mathcal I$ at $\gamma=2/3$, construction
of the Jacobi field, conversion from vertical forcing, localized
comparison or control of the null flux follows here.

## Versions

Independent derivation with a scaling test. Fresh review is separate.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [M0](M0.md) | A, (M0.1)–(M0.3) | BABAB7C2EDEA |
| [Conventions](../notes/notation.md) | Graph and spatial blocks | F19C3033D2F3 |
| [L7](L7.md) | Setting and budgets | B359D4E548DC |
| [L0](L0-01-geometry.md) | (G3)–(G5) | C4F7A45D3F07 |
| [L2](L2-04-result.md) | (1) | D13B131FD99B |
| [L6](L6-04-result.md) | (1)–(2), (10), (18) | 314073B00788 |
| [Count](L7-01-count.md) | (1), (3), (7), (14) | 217B497A3356 |
