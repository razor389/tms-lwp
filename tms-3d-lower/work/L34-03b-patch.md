# L34-03b · Independent review of the physical graph

26 December 2026 · [Card](L34.md) · [Calculation](L34-02-patching.md)
· [Manuscript](../tex/assembly.tex)

**Verdict.** I derived the synthesis, two strict thresholds and
interval powers from (L34.1)–(L34.2), L31 and L33 before reading
the proposed calculation. I find (L34.3)–(L34.4) supported for
every positive length closed **interval** $K\subseteq J$.
L34-02 (1)–(14), including its additional connection estimates
and compact set assertion, are supported. The revised manuscript
Lemmas 1–4 and rate tests are supported. The first outstanding
estimate in the manuscript is eq:asm-next in §8. No assertion
on the unweighted $8/3$ construction follows.

## 1. Inputs to the local flow

Let $a=s-1\ge5/3$ be finite, $r=\min(a,7/4)$,
$\Delta=r-5/3$, $\rho=r-3/2$, $\vartheta=2\rho$.
Take real $H^{a+1}\times H^a$ data on $\mathbb R^3$,
$G=(\phi_1,\partial_z\phi_0)$, $A_r(G)\le M$,
$Q(G)=1+m^{-1}(G,G)\ge q_0>0$. Only at $\Delta=0$
does $A_r$ include $Z$. Use $R=2^{-k}\le1/2$,
$J=[-R/2,R/2]$, $D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$.
The data formulas are linear on the fixed lattice before the
change to the separate plane charts.

**Check of manuscript §§2–3 against L34-01.** For
$V=G(R\,\cdot)$ the $n=0$ input is the whole dilated
$\mathsf S_kG$. At $n>0$,
$2^{bn}\|V_n\|_2=R^{b-3/2}d_{k+n}^b(G)$.
The manuscript's stronger local supremum sampling follows by
bounding the absolute reproducing kernel after Cauchy–Schwarz by
$C2^{3n}(1+|x-i|)^{-5}$ on $B_8(i)$, then summing in $i$.
For $n>0$ the annular spatial primitive costs $2^{1-n}\|V_n\|_2$
by the curl. Its sampled constant and the linear height subtraction
times cutoff derivatives cost at most $C_{m_0}2^{3n/2}\|V_n\|_2$
through order $m_0$. For translated fields use bounded overlap
before projection and $m_0$ derivatives when $l>n$. Thus
eq:asm-in implies the same kernel as L34-01 (3). The ball uses
the centered gradient integrated on radii. For $j\le k$ the
interpolation exponents in eq:asm-center give
$$
 -\tfrac23(1-\rho)+\tfrac13(r-1)=-(2-r).
$$
At equality, $w_j=\sqrt{1+j}$, this suffices to sum $w_h$
times the low $H^2$ terms for $0\le h\le k$, since
$w_h/w_j\le w_{k-j}$. Above the ball use
$\sum_i t_i^6\le(\sum_i t_i^2)^3$ for each frequency.
This verifies the input for (11), also on differences.
Independently, for $j<k$ the centered low term in
$\ell_i^6 H_y^2$ costs
$C R^{-1/2}(R2^j)\|P_jG\|_6$ by the reproducing kernel at scale
$2^{-j}\ge R$. Bernstein gives
$C R^{1/6}2^{-(k-j)/3}d_j^{5/3}(G)$. For $j\ge k$ the ball
price on this high part in (L34.2) is harmless by
$w_k R^{-3/2}\sum_{j\ge k}\|P_jG\|_2\lesssim R^{1/6}Z(G)$.

The perturbation price in eq:asm-price balances
$(w_h/w_k)2^{2d_*/3}=1$. In the affine velocity test the
$2^{3d}$ interior cells give size $w_h A2^{d/2}$ from their
balls while $R^{1/6} Z(G)\lesssim A w_j 2^{-d/6}$.
The ratio is $O(2^{-2D/3})$ for $d=\lceil d_*\rceil+D$.
With the planes included a fixed plateau already forces the
larger price. In eq:asm-disjoint one has
$w_{j_m-k}/w_{j_m}\ge1/\sqrt2$, $\sum_m c_m^6<\infty$,
$\sum_m(c_m/w_{j_m})^2<\infty$, $\sum_m c_m^p=\infty$ for
$0<p<6$. The supports separate even after the cutoff on each
chosen cell, the samples vanish and the annular multiplier is
nonzero on an open set. Thus replacing $S_0(E)$ by
$(\sum_i Z(E_i)^2)^{1/2}$ on the left is false. Finite sums
already violate a uniform bound. This rules out summing the
squared weighted bound of L31 Lemma 3 separately.

## 2. Coordinates, time and comparison

All $p_i=G(Ri)$ are bounded by $CM$ since $r\ge5/3$.
For $p=p_i$, $C=C_p$, $D=D_p$ use
$(\sigma,y)=(\tau/R,z/R-i)$, $(t,x)=C(\sigma,y)$.
Block triangular inversion gives
$$
 C^{-T} E=
 \big(n_p^{-1}(E_{\rm t}-\beta_p\cdot E_{\rm sp}),
                              D^{-T}E_{\rm sp}\big),\qquad
 \det C=n_p\det D=\sqrt{Q_p}.
$$
Thus $v_i=(C^{-T}E_i)\circ D^{-1}$ has the claimed velocity.
Spatial blocks in either variable meet boundedly many in the
other by $\xi_y=D^T\xi_x$ and uniform invertibility. This
includes the ball, all shifts $w_{h+l}$ and the translated
slices at positive or negative time. The matrices, inverses and
$n_p^{-1}$ cost only the plane bounds, and $n_p\le1$.

By (L34.1) the chart size is bounded by
$C_0 R^\rho(M+1)$. Choose $R_*$ independently of higher norms,
using the $\Delta^{3/4}$ choice of §4 below at positive gap
and $c_{31}$ at equality. This works at every smaller dyadic
radius. The height at the origin of the cell restores
$\phi_0(Ri)$, and multiplication of the chart height by $R$
cancels the factor $R^{-1}$ in its gradient. L31 gives
$Q\ge3Q_p/4\ge3q_0/4$ for the stated data, or $9q_0/16$
for the enlarged family of L34-02. The transformed weak
test has Jacobian $R^4/\det C$ and gradient
$R^{-1}C^T d\widetilde\psi$. Its integral is the L31 test times
$R^3/\det C$. The physical volume
$n\,d\tau\,d\mu_g=\sqrt Q\,d\tau\,dz$ is separate.

With $P=(v,w)$, $T=-n\mathbf g^{-1}d\tau$,
$n^2=Q/(1+|w|^2)$, $\partial_\tau=nT+vw/(1+|w|^2)$.
These and the inverse metric are bounded by the margin and
the lower slope estimate. On each patch L31 gives local
$H^{5/3}$ and local $Z_\infty$ through both faces. At strict
regularity use $\sup_l w_l2^{-\Delta l}<\infty$, with no
uniform estimate needed here. At equality use L31 $Z_I$.
Fixed dilation and smooth cutoff preserve finiteness, including
the cutoff plane. At a point $z$ in two shrinking balls take a
base radius strictly between $|\tau|$ and
$\min_i(4R-|z-Ri|)$ for this pair. The entire closed cone
lies in the common domain. L33 Lemma 7 gives equality of slopes
and the constant height difference vanishes by the base trace.
The nearest center is at distance at most $\sqrt3 R/2$.
Thus a cover by fixed inner cylinders suffices, and local
agreement gives the equation without a partition error.

The assembled graph supplies the same reference on every compact
cone. L33 Lemmas 1 and 7 give uniqueness in both time directions
against distributional graphs with the same canonical traces,
positive margin and essentially bounded $H^{5/3}$ slopes locally
on compact subcylinders through included faces. Equality of
slopes alone leaves a height constant. For unequal data L33
Lemma 4 demands the two local $A_r$ bounds on larger cylinders
and a sufficiently small base radius.

## 3. Synthesis and geometry

Write $Y=z/R$, $U_i=C^Tq^{(i)}\circ C$, $q^{(i)}=dF_i$.
For $D_0\subseteq\mathbb Z^3$ let
$\mathcal T W=\sum_{i\in D_0}\zeta(Y-i)W_i(\sigma,Y-i)$
with a smooth partition as in §5 of the manuscript. For either
$(v_*,w_*)=(\infty,2),(2,\infty)$ use
$$
 A_l=\Big(\sum_{i\in D_0}
        \|P_l W_i\|_{L^{v_*}_{K/R}L^{w_*}_y}^2\Big)^{1/2}.
$$
Treat constants separately at $l=0$, with cost
$(|K|/R)^{1/v_*}\|(p_i)_{D_0}\|_2$ after the spatial cutoff.
Bounded overlap before projection bounds either spatial norm
of the sum by the square sum at that time. Integration of the
squares commutes with the sum. For $v_*=\infty$ the supremum
of the sum is bounded above by the sum of suprema.
Using the uniform kernel bound or $m_0$ derivatives on the
product at $j>k+l$ gives, for even $m_0>b>0$,
$$
 2^{bj}\|P_j\mathcal T W\|_{L^{v_*}_K L^{w_*}_z}
 \lesssim R^{1/v_*+3/w_*-b}\sum_{l\ge0}
 2^{-(m_0-b)(j-k-l)_+-b(k+l-j)_+}2^{bl}A_l .          \tag{R1}
$$
The same proof bounds the square root of the sum of squared
separate mixed norms. This handles $j=0$ and all returns to low
output. No temporal or spatial orthogonality after projection
is used. The kernel is summable even with the ratio
$w_j/w_{k+l}\le w_{|j-k-l|}$. The input lists in $\ell^2$
or $\ell^6$ also give absolute convergence of the unweighted
block series since $b>0$.

For L34-02 (5) one can further gain $2^{-m_0(l-d_+)}$ before
weighting when $l>d_+$, $d=j-k$. The inverse annular
Laplacian on the transported block at $l>0$ has the same
uniform kernel bound after rescaling. Distributing derivatives
by iterating $\zeta\partial B=\partial(\zeta B)-(\partial\zeta)B$
costs at most $2^{m_0d_+}$ on the output kernel, with overlap
on each differentiated cutoff family. For the commutator
integrate $\min(1,|H|)$ against the absolute kernel at scale
$2^{-d}$. The two shifted support families have bounded
overlap separately. This gains $O(2^{-d_+})$, and outside a
fixed strip in $|d_+-l|$ the projection of the uncut input
vanishes. This verifies the stronger form as well.

For the full lattice, agreement gives
$P=\mathcal T(p+U)$ and
$\partial_XP=R^{-1}\mathcal T(\partial_{\sigma,y}U)$.
For partial lists only the derivative products occur in the
second estimate. In particular
$$
 \partial_\sigma U_i=C^T\big((n_p\partial_t+
               D\beta_p\cdot\partial_x)q^{(i)}\big)\circ C .
$$
Apply (R1) with $b=r,a$ to the slopes, $b-1$ to their
derivatives. Both costs are $R^{3/2-b}$ times the input
square sum norm by L31. This proves (6) including spatial tails
by (L34.1). Finite lists are continuous in $H^a,H^{a-1}$,
and the $X$ bounds imply convergence in those continuous
spaces. The derivative is identified in distributions, hence
also by time integration up to the faces. On the height ball
integrate $P_{\rm t}$ for time at most $R/2$. On every annulus
$2^j\|P_j\phi\|_2\le2\|P_j P_{\rm sp}\|_2$, also on differences
in time. This gives (L34.3) and the asserted strong regularity.

For the extra geometric estimates, the upward graph normal
gives $\Theta=Q^{-1/2}\partial_X P$,
$\mathbf\Gamma^\alpha_{\beta\gamma}=(\mathbf g^{-1}P)^\alpha
\partial_\beta P_\gamma$ and
$k_{ij}=-n\mathbf\Gamma^0_{ij}$ by $T^\flat=-n\,d\tau$.
Every component times $R$ is a sum of $B(q)\partial_jq$
in its chart with $j$ spatial by eq:lim-solved. The
successive cutoff difference has one $P_lq$ in $L^2$,
with truncated coefficients in the common smooth ball.
With $u=0,m_0$ spatial derivatives its $L^\infty_tL^2_x$
cost is $C2^{(1+u)l}\sup_t\|P_lq\|_2$. The telescoping limit
exists in $C L^2$ by $C H^r$ convergence. At chart output $j'$
this gives the kernel
$2^{-(m_0+1-b)(j'-l)_+-(b-1)(l-j')_+}$ at weight $b-1$.
Then (R1) gives $C_bD_b$ for the full arrays. L13's frame
estimate for $\mathbf D e$ is not an input to this step.

## 4. Two sums and two thresholds

At equality pass eq:lim-envelope of L31 with integer order
two by block convergence. The squared decay exponents are
$2/3$ and $16/3$. Weight the squares by $w_{h+l}^2$ before
summing over cells and use bounded chart index changes. This
gives (7) with kernel $(1+|l-m|)2^{-|l-m|/2}$. Apply Young
on $\ell^3_l$ and then (R1) on $\ell^6_j$ with $b=5/3$ and
$h=k$. Writing $B_h=S_h((E_i)_{D_0})+w_h\|(p_i)_{D_0}\|_2$,
the result is $R^{-1/6}B_k$, as in (8).

For $H_*=|K|/R$, $I_i=n_{p_i}K/R$, $h_i=|I_i|$,
apply (R1) at $(2,\infty)$ with $b=1/2$. Dilation costs one.
Changing chart time on each actual interval gives
$$
 \mathcal I(\mathcal T(p+U),K)
 \lesssim H_*\sum_{i\in D_0}|p_i|^2+
    \sum_{i\in D_0}n_{p_i}^{-1}\mathcal I(q^{(i)},I_i).       \tag{R2}
$$
At $\Delta>0$, L31 needs $e_i=\|v_i\|_{H^r}\le c_{31}\sqrt\Delta$.
Relative to $h_i^\vartheta e_i^2$ its excess costs at most
$h_i^{2/3+4\Delta}\Delta^{-3}e_i^4$, with zero contribution
at $e_i=0$. The construction threshold allows a loss
$c_{31}^4/\Delta$. Requiring $e_i\le c_{31}\Delta^{3/4}$
gives a uniform constant. These are sufficient conditions.
At equality the excess costs $C H_* T_6$,
$T_6=\sum_{i\in D_0}Z(E_i)^6\le S_0((E_i)_{D_0})^6$.
By §1, $T_6\lesssim R Z(G)^6$. Since
$H_*^\vartheta R^{2r-3}=|K|^\vartheta$, this proves
(9)–(11) and improves the sixth power part of (L34.4).

For (12)–(14) work first on one half and set
$L_*=\log_2(1/H_*)$. Use L31 eq:lim-tail with all outputs,
$x_i=h_i^{-1/3}\mathcal I(q^{(i)},I_i)$ and
$C_{il}^2=\sum_m2^{-|l-m|/4}d_m^{5/3}(v_i)^2$.
Young on $h_i^{2/9}x_i^{2/3}Z(v_i)^2$ leaves cost
$C h_i^{2/3}Z(v_i)^6$. The remaining coefficient
$(2^l h_i)^{-1/3}\log(1+2^l h_i)$ is bounded by
$C(1+|l-L_*|)2^{-|l-L_*|/3}$ since $h_i\simeq H_*$.
Pass the absorbed inequality on each fixed $I_i$ using
the smooth approximation of L31 §3. As for (7),
$\sup_l w_{k+l}^2\sum_{i\in D_0} C_{il}^2\lesssim B_k^2$.
Summing first in $i$, then $l$, gives
$$
 \mathcal I(\mathcal T(p+U),K)
 \lesssim \frac{H_*^{1/3}}{1+k+L_*} B_k^2+H_* T_6 .           \tag{R3}
$$
Indeed the weight ratio costs at most $1+|l-L_*|$ and
$H_*^{2/3}(1+k+L_*)\lesssim1+k$ covers the planes.
For a crossing interval add both pieces, since both time
factors increase in the length. The denominator equals
$1+\log_2(1/|K|)$. Substitution of (L34.2) gives (13).
Uniqueness allows $R=R_*$ followed by restriction. Now
$\|G\|_{H^{5/3}}\lesssim Z(G)$ by Hölder with
$\sum_j w_j^{-3}<\infty$ and
$\sup_{d\le1}d^{2/3}(1+\log_2(1/d))<\infty$. With $Z(G)\le M$
this proves (14) with constants allowed to depend on $M,q_0$.

The bounds (R2)–(R3) also hold for the sum of separate masses.
For fixed $R$ spatial tails vanish even after dividing by
the corresponding time factor and taking the interval supremum.
Use dominated convergence on the outer sixth powers of $S_h$,
absolute summation for $T_6$ and the squares, and (R1) on
truncations. This is uniform on convergent data sequences
by the linear bounds on differences. It does not compare
two flows on the remaining cells.

## 5. Rate tests and the interval qualification

The first citation of the strict higher rate in manuscript
version 15EED7B5DB94 would by itself lose uniformity at $b=r$.
L31 Lemma 3 contains a factor $1+(b-5/3)^{-1}$. The repair
in A0A8C1491A0F §7.2 uses eq:asm-mass at $b=r$. For $b=a>r$
use (R2), L31 Lemma 3 and (L34.1) at $a$, bounding the
order two input by $H^a$ for $a\ge2$. This gives
$H_*^{\min(2b-3,1)}R^{2b-3}D_b^2$ as claimed.
The revised Lemma 4 now explicitly quantifies the finite
weighted input norm used in (R1).

For $5/3\le a<2$ the compact set improvement of L34-02
follows at fixed $R_*$. Discard the spatial tails as above,
using the $b=a$ bound for the strict range. On the remaining
cells the transformed inputs are compact. Indeed approximate
the compatible rows by spatial truncation then Schwartz
approximation in the full ambient trace space, use uniform
operator bounds under the bounded matrices, and use strong
continuity on Schwartz functions. At equality $H^2$ controls
$Z$ for the approximation at bounded frequency. Apply the
uniform input tails in L31 eq:lim-weight or eq:lim-top.
The former uses (R3)'s weight ratio with $k=0$ and
$h^{2/9}(1+\log_2(1/h))$ bounded in eq:lim-tail.
The latter uses eq:lim-envelope and eq:lim-time. These kernels
are uniform in the plane. A finite list of outputs and the
plane terms cost $O(|K|)$ by Bernstein. Dividing by the sharp
time factor therefore gives a limit of zero on compact sets.

For sharpness use the smooth horizontal solutions of L31
eq:lim-pulse with $5/3\le b<2$, $\lambda=2^j$,
$\delta_j=\delta$ in the strict range and $\delta/w_j$ at
equality. Their initial velocity block at zero has size
$\gtrsim\delta_j\lambda^{3/2-b}$, and the time derivative
costs $C_b\delta_j\lambda^{5/2-b}$ by the $b-1$ bound and
Bernstein. Choose $\delta$ small for a common margin and
lower threshold. L33 identifies the solutions. Integration
up to $d=c_b/\lambda<R_*/2$ gives
$\mathcal I(P,[0,d])\gtrsim_b d^{2b-3}\delta_j^2$, including
the logarithm in (14). The $b=r<a$ example bounds only the
lower input. A fixed nonzero smooth velocity already gives
order $d$ when $b\ge2$.

For the plateau, take centers in $B_{1/2}$ and $R$ small.
The entire support of $\zeta(z/R-i)$ stays in the agreement
cone on $J$. Its physical $j=k$ multiplier is the fixed
nonzero annular projection in scaled space. Each corresponding
cell contributes $\gtrsim\delta^2 R^3 2^{2bk}$ to the squared
$X_b$ sum and $\gtrsim\delta^2$ to the mass. There are
$\gtrsim R^{-3}$ cells. Taking the square sum at $k$ before
the sixth power also forces $w_kR^{-5/3}$ in the separate
weighted norm. For $\phi_0=A^{-3/2}f(z/A)$, $\phi_1=0$,
the slope data cost $O_{R,a}(A^{-1})$ while the ball norm
tends to $\|f\|_2$, confirming the need for that term.

As a tilt and sign check one can use a small affine plane
with $p_{\rm t}p'\ne0$ and also the null wave
$\phi=f(z_1+\tau)$, $f(x)=\delta\lambda^{-a-1}
\sin(\lambda x)/w_j$. The latter has $Q=1$, flux divergence
$-f''+f''=0$, $\Theta_{11}=f''$ and $k_{11}=nf'f''$.
Cut both Cauchy rows of each example by the same fixed smooth
cutoff equal to one on $B_4$. Small slopes preserve a positive
margin, and the fixed cutoff and the two frequency translations
give bounded $H^a$ slope cost and $Z$ at equality. The exact
local formulas hold on $B_{4-|\tau|}$ by L33. The plane has
zero perturbation in interior cells and nonzero shift.

**Norm tests only.** In the final test of L34-02 put
$d=\lambda^{-1+\epsilon}$, $0<\epsilon<1/3$,
$A=\lambda^{-\epsilon(1-\vartheta)/2}$. The spatial rows
of the gradient give mass comparable to
$d\lambda^{1-\vartheta}A^2=d^\vartheta=o(A^2)$ both on the
slab and on a central interval of length comparable to $d$.
The time rows cost no more since $\lambda d\ge1$. The input
norms tend to zero while the normalized interval mass does not.

Even all interval bounds alone do not extend to disconnected
closed sets by replacing length with measure. For fixed $R$
and $a=r$ take $m_j=\lfloor\lambda^\vartheta\rfloor$
equally spaced times $t_\nu$ in $[0,R/4]$, starting at zero.
With an annular Schwartz $\psi$ having a nonzero projected
gradient and a smooth compact time bump $\eta_0$ equal to one
on $[-1,1]$, consider
$$
 F(\tau,z)=\delta_j\lambda^{1/2-r}\psi(\lambda z)
              \sum_{\nu=1}^{m_j}\eta_0(\lambda(\tau-t_\nu)).
$$
The supports are disjoint for large $j$. Its $X_r$ slope and
$X_{r-1}$ derivative cost $O(\delta_j)$. The weight costs
$O(w_j\delta_j)$ at equality. Any interval of length $h$
has mass bounded by
$$
 C_R\delta_j^2\lambda^{1-\vartheta}
  \min\{h,\lambda^{-1}(1+m_j h)\}\lesssim_R\delta_j^2 h^\vartheta.
$$
Split at $h=\lambda^{-1}$. At equality this also implies
the logarithmic estimate with $\delta^2$, retaining the first
bound when $h<\lambda^{-1}$. Yet the closed union
$\bigcup_\nu[t_\nu,t_\nu+\lambda^{-1}]$ has mass
$\gtrsim\delta_j^2$ and measure tending to zero. These are
compatible gradients without an imposed equation. The test
excludes a norm inference only. The manuscript specifies
intervals throughout.

## 6. Boundary of the review

The remaining comparison for varying planes is
$$
 \sup_{|\sigma|\le1/2}\|U^n-U\|_{L^2_y}
 \stackrel{?}{\lesssim}\|E^n-E\|_{L^2_y}
                 +|p^n-p|\,\|E\|_{H^1_y}.
$$
The fixed-plane comparison cannot absorb a nonzero constant
plane difference on $\mathbb R^3$. One test for the next
module is to launch $p^n+U(\sigma)$ on plane $p^n$ toward a
fixed target. The solved equation predicts the error
$[\mathsf A^i(p+U)-\mathsf A^i(p^n+U)]\partial_i U$.
Check the lower-order envelope, uniform admissibility at
each launch and restart, and the resulting bound on the
target variation. This test and the full continuity assertion
at the end of L34-02 remain outside this verdict.

## Versions checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L34.md) | (L34.1)–(L34.4) | 51C8AFA508FC |
| [Conventions](../notes/notation.md) | Chart and spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-symbols, eq:frame-solved, Lemma 1 distinction | B24472725A08 |
| [Physical balls](../tex/balls.tex) | §§1–2, eq:ball-metric | 349BA2C1F077 |
| [Completion](../tex/completion.tex) | Lemmas 1–3, eq:lim-envelope, eq:lim-time, eq:lim-count through eq:lim-tail, §3, eq:lim-top, eq:lim-pulse through eq:lim-array | 7E3A111AEA50 |
| [Physical cones](../tex/local.tex) | §§1–3, Lemmas 1, 2, 4 and 7, §9 | 3336B178A42D |
| [Cell calculation](L34-01-cells.md) | (1)–(9), compatibility with manuscript §§2–3 | 970B880EBF61 |
| [Patching](L34-02-patching.md) | (1)–(14), tails, tests and handoff | 7A4481A8F5A8 |
| [Assembly](../tex/assembly.tex) | Revised §§1–8, Lemmas 1–4 and eq:asm-next | A0A8C1491A0F |
