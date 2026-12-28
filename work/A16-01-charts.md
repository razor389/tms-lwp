# A16-01 · Localizing a physical one-form

22 December 2026 · [Card](A16.md) · [Spacetime bounds](A16-01-slabs.md) · [Result](A16-01.md)

## Family and energies

Use a smooth Sobolev solution of the minimal graph equation
in the physical family of [A15 (L1)](A15-01-linear.md) on
$I=[-R,R]$. Thus the initial data are in the enlarged
[A13 (C1)](A13-01-charts.md) class with inhomogeneous slope
norm at most $A+1$. Write $s=7/4$, $q=d\phi=(v,W)$,
$\mathbf g=m+q\otimes q$ with $m=\operatorname{diag}(-1,1,1,1)$,
$Q=1+|W|^2-v^2$. Uniformly,
$$
 Q\ge q_*/2,\qquad
 \|q\|_{C_I H^s}+\|\partial q\|_{C_I H^{s-1}}
       +\|\Theta\|_{L^3_I L^6}\le C(A,q_*).
 \tag{C1}
$$
Here $\Theta=Q^{-1/2}\partial q$ uses the upward normal.
Use the full graph metric for contractions and positive
component norms in $dt,dx$. Constants allow $A,q_*$ and fixed
profiles. On a closed interval $K\subset I$ let
$$
 \mathcal L_{\mathbf g}G=(\mathbf D^\alpha G_\alpha,dG),\qquad
 \mathcal E_K(G)=\sup_K\|G\|_2+
                   \|\mathcal L_{\mathbf g}G\|_{L^1_K L^2}.
$$
We use locally $C^1$ one-forms with finite energy in this
sense, including one-sided derivatives on the faces.
The exterior derivative includes the time-space components.
The notation $\mathcal L_{\mathbf g}$ here acts on a one-form.
The scalar vertical operator is $\mathcal L^\phi$ of A15.

One can replace the supremum by the norm on any one slice
on the right of our estimates. Indeed (B5) of
[A14](A14-01-background.md) supplies $Y_0$ uniformly
future timelike with $\|\mathbf D Y_0\|_{L^1_I L^\infty}\lesssim1$.
Use $S=G\otimes G-\frac12\mathbf g\,\mathbf g^{-1}(G,G)$
and $\mathcal J^\alpha=-S^\alpha{}_\beta Y_0^\beta$. As in
[A4 (W3)](A4-01-oneform.md),
$$
 \begin{aligned}
 \mathbf D_\alpha\mathcal J^\alpha
 &=-\big((\mathbf D^\alpha G_\alpha)G_\beta+
                  G^\alpha(dG)_{\alpha\beta}\big)Y_0^\beta
      -S^\alpha{}_\beta\mathbf D_\alpha Y_0^\beta,\\
 \int\sqrt Q\,\mathcal J^0dx
 &=\int S(T,Y_0)d\mu_g\simeq\|G\|_2^2 .
 \end{aligned}
$$
Here $T=n^{-1}(\partial_t-\beta_{\rm sh})$,
$n^2=Q/(1+|W|^2)$, $\beta_{\rm sh}=vW/(1+|W|^2)$,
$T^\flat=-n\,dt$ and $n\,d\mu_g=\sqrt Q\,dx$.
Coercivity follows in a $T$-orthonormal frame from the positive
gap between the normal and spatial sizes of $Y_0$.
A spatial cutoff at radius $L$ costs $O(L^{-1}|K|\sup_K\|G\|_2^2)$.
Integrate, remove the cutoff, and apply Gronwall to the
regularized square root in either direction to get
$$
 \mathcal E_K(G)\lesssim \|G(t_0)\|_2+
    \|\mathcal L_{\mathbf g}G\|_{L^1_K L^2},\qquad t_0\in K . \tag{C2}
$$
Real and imaginary parts may be treated separately. The
formula holds on the actual time faces by the cutoff argument.

## Small charts within the given interval

Choose a dyadic $r=2^{-J}\le R$ once using (C1).
Take fixed plane bounds $|p|\le A_1$ from the embedding in
(C1) and $Q_p=1+m^{-1}(p,p)\ge q_1=q_*/2$.
Partition $I$ into $2R/r$ closed pieces of length $r$ with
disjoint interiors, starting from zero in both directions.
For a piece let $c$ be its end nearer zero. Write
$$
 \mathcal D_i(\tau,y)=(c+r\tau,ri+ry),\qquad
       i\in\mathbb Z^3,\quad \tau\in[0,1]\ \text{or}\ [-1,0] .
$$
We keep increasing-time derivatives on both halves.
At $c$ take $p_i=q(c,ri)$ and $h_i=\phi(c,ri)$. Use
[A12 (1)](A12-01.md) for the Taylor extensions
$$
 F_i(y)=\chi(y)\Big(
 \frac{\phi(c,ri+ry)-h_i}{r}-p_{i,\rm sp}\cdot y,\
               v(c,ri+ry)-p_{i,0}\Big).
$$
The cutoff is one near $\overline B_4$, supported in $B_5$.
The norm of $F_i$ in $H^{s+1}\times H^s$ is at most
$C_\chi r^{1/4}\|q(c)\|_{\dot H^s}$. Choose $r$ so this is
below the common A10 threshold and so the resulting
$C H^s$ perturbation bounds, including after the affine
change below, meet the smallness hypotheses of A4 and
[A5 (1)–(2)](A5-01.md). This is possible since the bound
from [A10 (2)](A10-01.md) is linear in this data size.
The only thresholds are on the fixed compact plane family
and fixed profiles.

The smooth graph $\Phi_i=h_i/r+p_i\cdot(\tau,y)+f_i$ of
A10 with perturbation data $F_i$ has
$$
 \phi\circ\mathcal D_i=r\Phi_i
 \quad (|y|<4-|\tau|),\qquad
 \mathcal D_i^*\mathbf g=r^2\mathbf g_i,\qquad
 \mathbf g_i=m+d\Phi_i\otimes d\Phi_i . \tag{C3}
$$
The metric identity is on the same agreement region.
Indeed the physical chart graph is a smooth local competitor
on the cone from $B(ri,4r)$ at $c$ with the same height and
velocity. Apply [A13 (S4)](A13-01-stability.md) from that
slice, including the terminal slice. Thus there is agreement
on $|y|<3$ throughout. This construction covers the original
interval regardless of whether its original charts met the
extra smallness thresholds.

For $p=p_i$ use the constant change of
[A5 (C1)–(C4)](A5-01-coordinates.md),
$$
 \begin{gathered}
 D_p=(\operatorname{Id}+p_{\rm sp}p_{\rm sp}^t)^{1/2},\quad
 d_p=\det D_p=\sqrt{1+|p_{\rm sp}|^2},\quad
 n_p=\sqrt{Q_p}/d_p,\quad \beta_p=p_0D_p^{-2}p_{\rm sp},\\
 (\tau',y')=C_p(\tau,y)=(n_p\tau,D_p(y+\beta_p\tau)),
 \qquad \det C_p=n_p d_p=\sqrt{Q_p}.
 \end{gathered}
$$
This preserves the time slices. The normalized metric is
$\mathbf g'_i=m+\ell\otimes r'_i+r'_i\otimes\ell+r'_i\otimes r'_i$
where $\ell=C_p^{-T}p$ and $r'_i=C_p^{-T}df_i\circ C_p^{-1}$
denotes the perturbation covector in this formula.
Indeed $C_p^tmC_p=m+p\otimes p$. Its volume density is
$\sqrt{Q(p+C_p^tr'_i)/Q_p}$ in $d\tau'\,dy'$.
The local lapse and shift satisfy $n=n_p n'$ and
$\beta_{\rm sh}=\beta_p+n_pD_p^{-1}\beta'_{\rm sh}$.
The dilation contributes $r^4$ in spacetime and $r^3$ on
a slice. In particular the normalized perturbation solves
the harmonic graph equation of A4 by the constant Hessian rule.

Let $K'$ be the normalized time piece and use separate spatial
blocks in $y'$ as in A4. Put
$$
 B_\sigma^2=\sum_{j\ge0}2^{2\sigma j}\|P_j^{y'}r'_i\|_\infty^2,
 \quad X_{\sigma,K'}=\int_{K'}B_\sigma^2\,d\tau',\qquad
 \sigma_*=(1+\sqrt{17})/8 .
$$
For each fixed $1/2\le\sigma<\sigma_*$,
$$
 \sup_{K'}\|r'_i\|_{H^s}\ll1,\qquad
 X_{1/2,K'}\le1,\qquad X_{\sigma,K'}\lesssim_\sigma1 . \tag{C4}
$$
For $\sigma=11/18$ use A10 (2) and the reverse (C4) of A5,
with bounded matrix and Jacobian factors and finite block
overlap. Decrease $r$ once to ensure $X_{1/2,K'}\le1$.
For the larger range apply A5 (2) on the unnormalized
piece, where the slope at its earlier end is small by A10,
then the same block comparison. The weight
$\exp(O(\log^2(3+j)))$ costs less than any fixed positive
power of $2^j$. This extra range is only used for refinements.
No smallness condition on $X_{\sigma,K'}$ for $\sigma>11/18$
enters the choice of $r$.

## Localization including the curl

Take $\kappa\in C_c^\infty(B_2)$ with integer translates
summing to one. Fix $\eta\in C_c^\infty(B_3)$ equal to one
near its support. Restrict a physical piece to any closed
subinterval $K$ and use the corresponding $\tau,\tau'$
ranges below. Use
$$
 U_i=\eta\,r^{-1}\mathcal D_i^*G,\qquad
 V_i=(C_p^{-1})^* U_i,\qquad H=\mathcal L_{\mathbf g}G .
$$
In components $U_i=\eta(G\circ\mathcal D_i)$ and
$V_i=C_p^{-T}U_i\circ C_p^{-1}$. In particular
$(V_i)_{0'}=n_p^{-1}((U_i)_0-\beta_p\cdot(U_i)_{\rm sp})\circ C_p^{-1}$.
Extend by zero where the cutoff vanishes. By (C3),
$$
 \boxed{\displaystyle
 \mathcal L_{\mathbf g_i}U_i=r\eta(H\circ\mathcal D_i)
   +\big(\mathbf g_i^{-1}(d\eta,G\circ\mathcal D_i),
                             d\eta\wedge(G\circ\mathcal D_i)\big).}
 \tag{C5}
$$
The composition on the right denotes component arrays. The
constant metric factor $r^2$ leaves the connection unchanged
under constant rescaling. In components the covariant first
derivative before cutoff costs $r$ in both rows. Under the
affine normalization the first row transforms as a scalar,
the curl as a covariant two-tensor. All of these matrices
and inverse matrices are uniformly bounded.

For $c_0\in K$ common to every cell and $B_i=B(ri,3r)$,
apply (W3) of A4 using (C4) to the entire normalized
subinterval. With $E_i=\mathcal E_{K'}(V_i)$ in the normalized
metric on this restricted interval,
$$
 \begin{aligned}
 E_i\lesssim r^{-3/2}\big(&\|G(c_0)\|_{L^2(B_i)}
    +\|H\|_{L^1_K L^2(B_i)}
    +r^{-1}\|G\|_{L^1_K L^2(B_i)}\big),\\
 \boxed{\displaystyle
 \|(E_i)_i\|_{\ell^2}\lesssim r^{-3/2}\mathcal E_K(G).}
 \end{aligned} \tag{C6}
$$
The first inequality uses $dy'=d_p r^{-3}dx$ and
$d\tau'=n_p r^{-1}dt$. The second uses finite overlap,
$\ell^2_i L^1_t\le L^1_t\ell^2_i$ and $|K|\le r$.
Placing the unrestricted local time suprema directly under
the cell sum would be invalid. A path with disjoint time
pulses in many cells can have bounded supremum of the spatial
square norm while the square sum of the cell suprema grows.
The common time in (W3) and both rows of (C5) prevent that loss.
