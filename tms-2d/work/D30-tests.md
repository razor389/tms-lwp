# D30 · Concentration at the two ends of an average

23 December 2026 · [Question](D30.md) · [Audit](D30-audit.md) · [Kernels](../review/D30.pdf#page=49)

## What the example distinguishes

Use the notation and equation numbers of the D30 draft, §§11–14.
Here $q=dF$ is the perturbation slope in the normalized chart
about an affine plane of slope $p$. The spatial blocks are $P_l$,
$B^2=\sum_{l\ge0}2^l\|P_l q\|_\infty^2$ and $P=(t,x)$, $R=(t',y)$
are the output and input points. We use $B_P=B(t)$, $B_R=B(t')$
and $D=r^{-1}\int_W B$ on $W=J\cap[t-C_0r,t+C_0r]$.

The average $\mathcal T[K]$ has graph volume kernel
$Z_K=r^{-3}(K(\theta)-\alpha(P)\kappa_0(\theta))$, with projected
chord $\theta$ from §12.4 and $\alpha$ chosen so the average
kills constants. For the full frame $e_b$ the scalar kernel
$\mathcal C_{b,K}$ represents $[e_b,\mathcal T[K]]$. The matrix
$\mathcal E_K$ represents the error of commuting divergence and
curl with this average of the frame components, as in (14.7).

We test these **pointwise kernels in graph volume** on smooth
exact graph solutions with $\sup_I\|q\|_{H^{4/3}}\le\varepsilon$.
Keep $\varepsilon>0$ fixed
and sufficiently small. Fix any allowed base plane, either
time half and any smooth $K,\kappa_0$ as there with
$K\ne(\int K)\kappa_0$. Constants below may depend on these
choices. At selected pairs we will obtain
$$
 |\mathcal C_{b,K}|\simeq r^{-3}B_R^2,\qquad
 |(\mathcal E_K)_{\rm curl}|\simeq r^{-3}B_R^2,\qquad
 |(\mathcal E_K)_{\rm div}|=o(r^{-3}B_R^2).
$$
Each $b$ can be tested with its own data. The smaller candidate
weights $B_P^2$, $D(B_P+B_R)$, $\mathcal A_r(B^2)(t)$ and
$\varepsilon^2r^{-1/3}$ will all be $o(B_R^2)$.
Concentrating at $P$ tests the output square in (14.10).
Here the norm of a matrix is a positive component norm.
No lower bound on an integrated operator follows from evaluation
at one pair.

## Scales and exact solutions

Take
$$
 \mu=2^{4N},\quad r=2^{-3N},\quad H=\mu r=2^N,\quad
 \eta=c_1\varepsilon\mu^{-1/3},\qquad I=J=[-Lr,Lr] .
$$
Fix $L>\max(1/c_*,2C_0,1)$, then $c_1$ small and let $N$
increase. Thus $r\le c_*|J|$ and $H\eta\to0$.
Choose a real odd Schwartz function $f$ with smooth Fourier
support in $3<|\xi|<4$ and $\nabla f(0)=(1,0)$. For instance
differentiate a real radial function with nonnegative nonzero
smooth annular Fourier transform in direction 1 and renormalize.
Use data at zero in the normalized chart as follows.
$$
\begin{array}{c|cc}
 & F(0,x) & \partial_t F(0,x)\\ \hline
 b=1 & 0 & \eta(f+\partial_1 f)(\mu x)\\
 b=0 & \eta\mu^{-1} f(\mu x) & \eta f(\mu x)
\end{array}
$$
For $b=2$ interchange spatial directions and choose the
corresponding $f$. Only simultaneous spatial inversion
symmetry of the multipliers is needed.

In variables $(s,y)=(\mu t,\mu x)$ the rescaled height is
$\mu F(s/\mu,y/\mu)$, with slope $v(s,y)=q(s/\mu,y/\mu)$.
Use only the smooth local construction in
[D02 §9 (16)–(17)](D02-01.md). Its symmetrizer
$\operatorname{diag}(-H_v^{00},(H_v^{ij}))$ is uniformly
positive near zero and symmetrizes the spatial matrices of
(5.4). In the regularized equation the commutator with the
outer cutoff gains the inverse cutoff frequency against the
inner derivative. The resulting $H^5$ energy satisfies
$|\mathcal H_5'|\lesssim\mathcal H_5^{3/2}$ by spatial embedding.
Since $\mathcal H_5(0)\lesssim\eta^2$ and $L H\eta\to0$, the
regularized solutions and smooth limit on $|s|\le LH$ have
$\|v(s)\|_{H^5}\lesssim\eta$ and $Q\ge q_1/2$.
Higher regularities propagate by (17). This uses no lifespan
assertion at rough regularity.

Let $v_{\rm lin}$ be the free slope for the unit profiles
in this table without the factor $\eta$. The matrices at
zero give the flat wave system and the difference of the
right sides at $v$ is
$(\mathsf A^i(v)-\mathsf A^i(0))\partial_i v=O_{H^4}(\eta^2)$.
Flat energy and the zero initial difference give
$$
 \sup_{|s|\le LH}\|v(s)-\eta v_{\rm lin}(s)\|_{H^4}
       \lesssim_L H\eta^2 .
$$

Spatial scaling gives $\|q(t)\|_{H^{4/3}}\lesssim\mu^{1/3}\eta$,
so (11.1) holds. Bounded overlap in Fourier $L^1$ gives
$\sum_l\|P_l q(t)\|_\infty\lesssim\eta$. On the whole slab
we have
$$
 B(t)\lesssim_L\eta\sqrt\mu
    \big((1+|\mu t|)^{-1/2}+H\eta\big),\qquad
 B(0)\simeq\eta\sqrt\mu .
$$
Indeed for $u(\mu x)$ the blocks up to $\mu$ cost at most
$C\sqrt\mu\|u\|_{H^2}$ in the square sum norm by embedding.
Each higher block has supremum at most
$C(2^l/\mu)^{-1}\|u\|_{H^2}$ by spatial Bernstein, giving
the same cost after summation. Apply this to the free wave
error. At zero the initial slope at the origin has length
$\eta$ and only a bounded number of blocks at frequency
comparable to $\mu$ are present.

The free part stays in that annulus. In unit variables two
integrations in the radial variable of each Fourier integral,
with measure $\rho\,d\rho\,d\omega$, bound it for either sign by
$$
 C\int_{\mathbb S^1}(1+|y\cdot\omega\pm s|)^{-2}\,d\omega
   \lesssim (1+|s|)^{-1/2}.
$$
For $|y|\le|s|/2$ this is immediate. Otherwise a strip
$|y\cdot\omega\pm s|\le u$ has length at most
$C\min(1,\sqrt{u/|y|})$ by the cosine law on the circle.
Sum for $u=1,2,4,\ldots$ with weights $u^{-2}$, using the
trivial bound for $|s|\le1$. Spatial projection has bounded
$L^1$ kernel. This proves the asserted control of $B$,
including the two free signs and low output of the error.
In particular, with $W$ and $D$ from §13, on any such window
$$
 \frac{\mathcal A_r(B^2)(t)}{\mu\eta^2}
 \lesssim_L H^{-1}\log(2+H)+(H\eta)^2=o(1),\qquad
 D=o(\sqrt\mu\,\eta).
$$
Here $\mathcal A_r u=r^{-1}\int_W u(l)\,dl$ and
$D^2\le2C_0\mathcal A_r(B^2)(t)$.
Also $\varepsilon^2 r^{-1/3}/(\mu\eta^2)=c_1^{-2}H^{-1/3}$.

## The divergence of the actual frame

Work at $O=(0,0)$. Keep the notation $w_l=P_lq$,
$s_l=\mathsf S_l q$ of §11 for slope blocks in this calculation.
Use $\sharp$ for raising with $m^{-1}$ here. At $t=0$ only a
bounded number of $w_l$ are present, with $|w_l|\lesssim\eta$,
and $|\partial s_l|\lesssim\mu\eta$ for every $l$ by (11.3).
For $A_{cb}^{\,d}$ of §14 the expansion at $O$ is
$$
\begin{aligned}
 A_{cb}^{\,d}=\frac{a_0^2}{2}\sum_l\big(
   w_l^{\sharp d}\partial_c(s_l+s_{l-1})_b
  -\partial_c(s_l+s_{l-1})^{\sharp d}(w_l)_b\big)
  +O(\mu\eta^3).
\end{aligned}
$$
Here $a_0^2=1/Q_p$ and $\partial_c$ is a coordinate derivative.
Indeed (11.7) at the last level, up to $O(\mu\eta^3)$, gives
$$
 D_{c,\infty}=a_0^2\sum_l\big(
 w_l^\sharp\otimes\partial_c s_{l-1}
   -(\partial_c s_l)^\sharp\otimes w_l\big)+O(\mu\eta^3).
$$
All terms of the recurrence carry an undifferentiated block.
In particular a time derivative may have additional frequencies
without extending this sum. The products and inverse metrics in
the coefficients differ from those at zero by $O(\eta)$.
Since $\mathsf G=m+O(\eta^2)$, differentiation of (11.9)
adds $-\tfrac12(D_{c,\infty}+m^{-1}D_{c,\infty}^Tm)$ to
$D_{c,\infty}$ at this order, by the formula for
$\partial_c\mathsf G$ in §11.3. Conversion of both the matrix
and the differentiating vector to the full frame costs another
$O(\eta)$ relative to the $O(\mu\eta^2)$ bound. This proves
the expansion without restricting the tilt.

Let $u_l$ be the gradient at zero of the unit profile $f$
projected by the spatial symbol $P_l(\mu\,\cdot)$, and
$U_l=\sum_{k\le l}u_k$, $U_{-1}=0$. Thus
$\sum_l u_l=(1,0)$. Evenness of the cutoffs preserves
oddness of $f$.

For $b=1$ one has $w_l(O)=\eta u_{l,1}\,dt$ and
$\partial_t(s_l)_1(O)=\mu\eta U_{l,1}$ by gradient
compatibility. In the second formula we used the vanishing
of the second derivative of the projected odd function at zero.
In $A_{c1}^{\,c}$ only the first term of the expansion with
$c=0$ contributes to leading order. Raising the time index
contributes a minus sign.

For $b=0$ the values are $w_l(O)=\eta(0,u_l)$ and
$\partial_i(s_l)_0(O)=\mu\eta U_{l,i}$. Only spatial
$c$ contribute at leading order and the sign is positive.

In each case the sum telescopes by
$u_l\cdot(U_l+U_{l-1})=|U_l|^2-|U_{l-1}|^2$
or its first component version. We obtain, on the respective data,
$$
 \vartheta_1(O)=-\tfrac12 a_0^2\mu\eta^2+O(\mu\eta^3),\qquad
 \vartheta_0(O)= \tfrac12 a_0^2\mu\eta^2+O(\mu\eta^3).
$$
For $b=1$, $e_i=\partial_i$ everywhere on the initial slice.
Indeed the slope blocks there have only a time entry, so (11.5)
fixes both spatial columns and (11.9) leaves them unchanged.
Consequently $C_{12}^{\,d}(O)=0$ and
$S_{12}^{\,2}(O)=\vartheta_1(O)$ in (14.9).

## Exact check at the horizontal plane

For $p=0$ and $b=1$ let $\gamma=(1-\eta^2)^{-1/2}$.
At $O$ the frame is $\operatorname{diag}(\gamma,1,1)$.
The time entry of $\partial_t s_l$ is zero by the solved
equation since $q_{\rm sp}$ and $\partial_x^2F$ vanish on
the slice. Its first spatial entry is $\mu(s_l)_0$.
Variations of the second spatial entry at temporal slopes
make zero contribution to $\partial_t e_1^0$ by reflection
in that coordinate in the matrix formulas (11.5), (11.9).
This reflection is applied after the spatial cutoffs.

It therefore suffices to differentiate the list of covectors
$s_l(O)\exp(\mu t M)$ with $M^0{}_1=M^1{}_0=1$ and other
entries zero. For $p=0$ the frame construction applied to such
a list conjugates its value by
$\exp(-\mu tM)e(O)\exp(\mu tM)$, since the exponential preserves
$m$ and each projection and Gram series is equivariant.
The calculation is pointwise and does not change slices.
It gives $\partial_t e_1^0=\mu(\gamma-1)$. The spatial
divergence of the spatial coordinate entries of $e_1$ is zero,
while $\partial_1\log\varrho=-\mu\eta^2\gamma^2$.
Hence exactly
$$
 \vartheta_1(O)=-\mu\gamma(\gamma-1).
$$

## Testing the two kernels

Choose an interior point $\theta_*$ where
$k_*=K(\theta_*)-\kappa_0(\theta_*)\int K\ne0$.
First take $R=O$, $P=-r\theta_*$. This puts $t$ in the required
half and $t'$ in the interior of $J$. The preceding dispersion
bound gives $B_P=o(B_R)$. The displacement formula (13.11),
the uniform $O(\eta)$ bound on the slope and the frame
increments give $\theta=\theta_*+O(\eta)$. By (13.21)
$\alpha=\int K+o(1)$. Consequently
$$
 r^3 Z_K=k_*+o(1),\qquad
 r^3|D_{c,K}|=O_K(\varepsilon^2 r^{-1/3})=o(B_R^2)
$$
for all $c$. The last bound uses (14.4). Now (14.3) gives
$r^3\mathcal C_{b,K}=k_*\vartheta_b(O)+o(B_R^2)$.
In (14.9) the output brackets have size $o(B_R^2)$.
The input array has norm at least a constant times
$|\vartheta_b(O)|$ by its contraction in §14.2.
For $b=1$ one can use just the $12$ component on the
second spatial column. Formula (14.8) has no such term.
These are the three claims at the start.

Finally take $P=O$, $R=r\theta_*$ using the chosen one-sided
value at the midpoint. Now $B_R=o(B_P)$ and $r^3 D_{c,K}=o(B_P^2)$.
The output coefficient in (14.8) has size comparable to
$B_P^2$ after multiplication by $r^3$. The same holds in
(14.9) since $\sum_a C_{ba}^{\,a}(P)=-\vartheta_b(P)$.
The scalar commutator is $o(r^{-3}B_P^2)$ in this case.
All the tests work separately in either time direction.
For $K$ proportional to $\kappa_0$ the subtracted average
vanishes identically, explaining the exclusion.
