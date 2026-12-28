# L33-02 · Two rough graphs at a fixed physical target

26 December 2026 · [Card](L33.md) · [Conventions](../notes/notation.md)
· [Smooth balls](../tex/balls.tex) · [Completion](../tex/completion.tex)
· [Signed time row](../tex/uniqueness.tex)

## 1. Claim and hypotheses

Use the original physical coordinates $X=(\tau,z)$, positive
component norms, $dz,d\tau$, $P=d_X\phi$ and
$Q(P)=1+m^{-1}(P,P)$ with $m=\operatorname{diag}(-1,1,1,1)$.
For each of two distributional solutions assume
$$
 \partial_\alpha(Q^{-1/2}m^{\alpha\beta}P_\beta)=0,\qquad
 Q\ge q_*>0,\qquad
 \operatorname*{ess\,sup}_{\tau\in J} A_r(\zeta P(\tau))\le M.
 \tag{1}
$$
The bounds are local on cylinders with compact closure relative
to included time faces, for smooth compact spatial cutoffs $\zeta$.
For a given comparison take a common bound $M\ge1$ and $\zeta=1$
on the larger spatial ball below. Put
$$
 \begin{gathered}
 5/3\le r\le7/4,\quad \gamma=r-1,\quad \rho=r-3/2,\quad
 \Delta=r-5/3,\qquad
 \varepsilon_\gamma=\begin{cases}\sqrt\Delta&\Delta>0,\\1&\Delta=0,\end{cases}\\
 A_r(V)=\|V\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(V),\qquad
 Z(V)=\|(\sqrt{1+j}\,2^{5j/3}\|P_j V\|_2)_{j\ge0}\|_{\ell^6}.
 \end{gathered}
$$
Use the spatial $P_j=\mathsf S_j-\mathsf S_{j-1}$ of the
conventions in the coordinates of the slice, $\mathsf S_j=
\chi(-\mathrm i\partial_z/2^j)$, $\mathsf S_{-1}=0$, including
the ball. Here and below the scalar cutoff $\chi$ is real,
even, smooth, one on the unit ball and zero outside radius two.

Let $W=\phi^1-\phi^0$, $\tau_0,\tau_1\in J$ and
$d=|\tau_1-\tau_0|<R$. Write $B_l=B_l(z_*)$ in physical space.
Require the cylinder between those two slices over $B_{4R}$ in
the region of control. For $R$ satisfying (6) below,
$$
 \begin{aligned}
 \|d_X W(\tau_1)\|_{L^2(B_{R-d})}
    &\le C\|d_X W(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau_1)-W(\tau_0)\|_{L^2(B_{R-d})}
    &\le C d\,\|d_X W(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}                                                     \tag{2}
$$
This gives (L33.2). The comparison factor uses only the uniform
plane family and fixed profiles. The small radius depends also on
$M$ and the data threshold. Neither factor requires higher norms
of smooth approximants. The argument uses one smooth comparison
per difference quotient and no time subdivision for (2).

## 2. Interior traces through both time faces

Put $P=(v,w)$, $D=1+|w|^2$, $\pi=v/\sqrt Q$. The signed
time flux is $-\pi$. Spatial differentiation on an interior ball
and the mixed curls give
$$
 \partial_\tau\pi=\partial_i(w_i/\sqrt Q),\qquad
 \partial_\tau w_i=\partial_i v,\qquad
 v=\pi\sqrt D/\sqrt{1+\pi^2}.                                      \tag{3}
$$
The first two right sides are bounded in local $L^\infty_J L^2$.
Indeed $H^r$ embeds into $L^\infty$ by summing
$2^{-\rho j}2^{rj}\|P_j(\zeta P)\|_2$. Extend the flux smoothly
off the bounded range with margin, then approximate the spatial
argument in $H^1$ and uniformly on a slightly larger ball for the
chain rule. Integrate against interior spatial tests. Subtracting
the primitive leaves a distribution constant in time with an
$L^2$ value. Thus $(\pi,w)$ and by the bounded inverse in (3)
also $P$ admit Lipschitz local $L^2$ representatives through
both faces. These representatives agree on overlaps.

Truncate the Fourier weight of $H^r$ and the list of blocks of
$Z$, pass to each time from good slices, then exhaust both
truncations. This preserves (1), also for the sum of the norms.
Interpolation now gives local $C_J H^{r'}$ for $3/2<r'<r$.
Weak $H^r$ continuity follows by truncating tests. Uniform spatial
convergence gives the continuous representative retaining the
margin and spatial curl. The right sides in (3) are now continuous
in local $L^2$. For the inverse, the difference quotient remainder
is bounded in $L^2$ by
$C\|\delta(\pi,w)\|_\infty\|\delta(\pi,w)/h\|_2=o(1)$ with
time increment $h$. Hence $P\in C^1_J L^2_{\rm loc}$ with one-sided
derivatives. The coefficient of $\partial_\tau v$ in
$\partial_\tau(-\pi)$ is $-D Q^{-3/2}$. Using both mixed terms,
$$
 \partial_\tau P=\mathsf B^i(P)\partial_iP,\qquad
 \mathsf B^i(P)=
 \begin{pmatrix}
 2v w_i/D & (Q\delta_{ij}-w_iw_j)/D\\
 \delta^i_l &0
 \end{pmatrix}.                                                  \tag{4}
$$
Indeed $Q^{3/2}\partial_i(w_i/\sqrt Q)
=Q\partial_iw_i+v w_i\partial_i v-w_iw_j\partial_iw_j$,
and $Q^{3/2}\partial_\tau\pi=D\partial_\tau v-vw_i\partial_i v$.
No equation is imposed on the exterior extensions. The original
height has a $C^1$ representative. On an interior ball integrate
the continuous curl-free slope along segments, justified by smooth
approximation inside the cylinder. The resulting primitive agrees
with the distribution up to one constant. Extend by integrating
$v$ at fixed $z$ to the faces. The spatial derivatives extend as
$w$ by their uniform convergence on compact sets.

For later use, take an interior cutoff and replace the argument
of (4) by $V=\zeta P$ with a larger cutoff one on its support
of interest. The matrix is smooth on bounded sets even for
intermediate states since $D\ge1$. For
$\mathcal F(V)=\mathsf B^i(V)\partial_i V$ telescope from
$\mathsf S_{-1}V=0$. The difference between successive values
of $\mathcal F$ at levels $l,l-1$ has spatial derivatives of
orders $m'=0,2$ bounded in $L^2$ by
$C(M)2^{(1+m')l}\|P_l V\|_2$. Put the one difference block in
$L^2$ and every derivative of a truncation in $L^\infty$ by its
kernel. For output $j$ with weight $2^{(r'-1)j}$ the cost divided
by $C(M)2^{r'l}\|P_l V\|_2$ is bounded by
$2^{-(3-r')(j-l)_+-(r'-1)(l-j)_+}$, including $j=0$.
This is the local form of L32 eq:path-output. A fixed smooth
cutoff preserves these estimates by the same two derivative
test. Summation at $r'=r$ and integration give local Lipschitz
continuity in $H^{r-1}$. For $3/2<r'<r$, uniform input tails in
$H^{r'}$ and $L^2$ continuity give $C^1_J H^{r'-1}_{\rm loc}$.
On smaller fixed compact sets this gives a joint modulus
$C|h|^\rho$ for spatial and temporal increments of size $|h|\le1$.
For time sum $C\sum_j 2^{-\rho j}\min(1,2^j|h|)$ by Bernstein
using the two uniform norms block by block. This conclusion uses
no sum of the time suprema at order $r$.

In particular $p=P(\tau,z_*)$ belongs to the fixed family
$|p|\le A_1=C_{\rm emb} M$, $Q_p\ge q_1=q_*$. In the physical
chart $\mathbf g=m+P\otimes P$,
$n=\sqrt{Q/D}$, $\beta_{\rm sh}=vw/D$ and
$dV_{\mathbf g}=\sqrt Q\,d\tau\,dz=n\,d\tau\,d\mu_g$.
The full connection is
$\mathbf\Gamma^\alpha_{\mu\nu}=Q^{-1}(m^{-1}P)^\alpha\partial_\mu P_\nu$
and $|\mathbf D T|\lesssim|\partial P|$ for
$T=-n\mathbf g^{-1}d\tau$. These bounds give local $L^2$ on
slices. They supply no uniform $L^1_\tau L^\infty_z$ Grönwall
coefficient as in L30 eq:ball-local. The contraction with
$S^{\alpha\beta}$ in eq:ball-div uses only the symmetric part
of $\mathbf D T$. We use L30's smooth comparison itself, including
its physical side sign in eq:ball-side, without commuting a rough
connection or discarding the shift.

## 3. Compatible extensions and uniform thresholds

Here is the precise input from (L33.1) and a check of it.
Use $y=(z-z_*)/R$ and a fixed smooth $\chi_*$ supported in
$B_3(0)$ and one on $B_2(0)$. At each fixed $\tau$ put
$$
 \begin{aligned}
 H(y)&=R^{-1}\big(\phi(\tau,z_*+Ry)-\phi(\tau,z_*)\big)-p'\cdot y,\\
 E_\tau&=\big(\chi_*(v(\tau,z_*+Ry)-p_0),\,\partial_y(\chi_*H)\big),\\
 p+E_\tau&=P(\tau,z_*+R\,\cdot)\quad\text{on }B_2(0),\qquad
 A_r(E_\tau)\le C_{\rm ext}M R^\rho .
 \end{aligned}                                                     \tag{5}
$$
Here $p'$ denotes the spatial part of $p$. We only require
agreement, spatial compatibility, smooth approximability by
convolution and the uniform estimate. The velocity on each face
is independent Cauchy data. In particular we never differentiate
the subtracted plane in time.

For $2^{-k-1}<R\le2^{-k}$ and $V=\zeta P(\tau)$ set
$d_l=2^{rl}\|P_l V\|_2$. With any fixed smooth cutoff supported
in $B_4(0)$ the centered low inputs $l<k$ to
$V(z_*+Ry)-V(z_*)$ cost in $H^2_y$ at most
$C R^\rho 2^{-(1-\rho)(k-l)}d_l$ by the mean value theorem
and Bernstein. The subtracted high constants cost
$C R^\rho 2^{-\rho(l-k)}d_l$. Both sums suffice since
$H^2$ controls $A_r$. For the uncentered $l\ge k$ part put
$m'=l-k$. Its rescaled $L^2$ norm is at most
$C R^\rho 2^{-rm'}d_l$. Two derivatives after cutoff cost
at most $C2^{2m'}$ times that quantity. At output $i$ with
weight $2^{ri}$ this gives the kernel
$$
  C R^\rho 2^{-(2-r)(i-m')_+-r(m'-i)_+}d_l .
$$
Use the undifferentiated bound for $i=0$. At equality
$\sqrt{(1+i)/(1+l)}\le\sqrt{1+|i-m'|}$, so Young in $\ell^2$
and $\ell^6$ proves the scalar bound. The argument with $k=0$,
$R=1$ and no subtraction also proves boundedness of a fixed
cutoff. For the $H^r$ part alone the homogeneous refinement of
L32-03 (A9) follows by splitting the scalar Fourier integral at
$1/R$. The centered low and subtracted high factors by
Cauchy–Schwarz are $R(\int_0^{1/R}s^{4-2r}ds)^{1/2}$ and
$(\int_{1/R}^\infty s^{2-2r}ds)^{1/2}$, both of order $R^\rho$.
The remaining high rescaling has frequencies above one.
For the extra term $H\,\partial_y\chi_*$ use the scalar estimate
on $\partial_y H$ with a larger cutoff, obtaining $H^1$ and
$L^\infty$ control there. Integrate radially from $H(0)=0$.
The extra term then costs $C R^\rho M$ in $H^2$, proving (5).

Set $\sigma=(\tau-\tau_0)/R$ and divide height by $R$, leaving
the slope unchanged in value and multiplying all divergences by
the common factor $R$. At a smooth launch $\sigma_*$ use the
slice-preserving L30 chart with
$D_p=(I+p'p'^T)^{1/2}$, $n_p=\sqrt{Q_p}/\det D_p$,
$\beta_p=p_0D_p^{-2}p'$. Thus
$$
 t=n_p(\sigma-\sigma_*),\qquad
 x=D_p(y+\beta_p(\sigma-\sigma_*)),\qquad
 q=\big(n_p^{-1}(E_0-\beta_p\cdot E'),D_p^{-T}E'\big).
$$
Evaluate $E$ at the corresponding physical point. Uniformly
$\sqrt{q_1/(1+A_1^2)}\le n_p\le1$, so a normalized unit
interval to either side covers the physical rescaled unit
interval. The plane matrices and inverses are bounded. Since
$dx=\det D_p\,dy$ and $\xi_y=D_p^T\xi_x$, only boundedly many
neighboring blocks meet, including the ball. Translation on a
slice preserves all these norms. Let $C_{\rm ch}\ge1$ bound
the change on $A_r$ in both directions, uniformly in $p,r$.

Let $c_{30}$ be the physical small constant of L30 §1 and
$C_0$ the propagation factor in eq:ball-room, $c_{31}$ the
chart constant of L31 eq:lim-small, reduced for eq:lim-balls.
A sufficient choice is
$$
 R\le\min\left\{\tfrac12,\
 \left(\frac{\varepsilon_\gamma}{2 C_{\rm ext}M}
     \min\left\{\frac{c_{30}}{\max(1,C_0)},\frac{c_{31}}{C_{\rm ch}}
         \right\}\right)^{1/\rho}\right\}.                         \tag{6}
$$
The chart and comparison constants can use the larger family
$Q_p\ge q_1/2$ as in L30 §4.1. A physical perturbation no bigger
than (5) now launches a smooth graph for smooth compatible data
with $Q\ge3Q_p/4$. At any time within one unit its actual
perturbation on its original plane is admissible for a new
L30 comparison from that time. In particular at $\Delta=0$
the restart uses the convolution of the squared $5/3$ blocks
against $2^{-|i-l|/4}$ in L30 §4.1. The extra factor $1+i$
costs at most $(1+l)(1+|i-l|)$ before Young in $\ell^3$.
The resulting $Z$ bound holds on every slice. All constants
allow different planes at distinct launches. A finite cover
of a compact set by interior cylinders with larger cutoffs
gives common $M,q_1$, a positive spatial and time clearance
relative to included faces, and a common choice of radius.

## 4. Compact mollification and the residual

Write $\epsilon=\operatorname{sgn}(\tau_1-\tau_0)$ and
$a_*=d/R\in(0,1)$, the zero duration being immediate. Denote
the rescaled physical slope by $P(\sigma,y)$ here. For
$0\le a\le a_*$ take (5) on the slice $\sigma=\epsilon a$.
Let $\kappa\ge0$ be smooth of integral one with support in the
unit ball. Write $K_\eta V=\kappa_\eta*V$,
$\kappa_\eta(h)=\eta^{-3}\kappa(h/\eta)$,
$\eta=2^{-j}<1/2$. The full smoothed launch is
$$
 Z_\eta(a)=p+K_\eta E_{\tau_0+\epsilon R a}.
$$
Its perturbation height is $K_\eta(\chi_*H)$ and its perturbation
velocity is the convolution of the first component in (5).
The velocity always uses increasing physical time. Convolution
commutes with spatial differentiation and contracts every
$L^2$ block and $H^r$. The perturbation belongs to every $H^m$.
On $B_1(0)$ the launch equals $K_\eta P(\epsilon a)$ using only
values on $B_2(0)$. In particular it is $C^1_a L^2$ there
through both endpoints, smooth spatially, regardless of the
time dependence chosen outside the ball of agreement.

On $B_1(0)$ the continuous residual $f_\eta=
\partial_a Z_\eta-\epsilon\mathsf B^i(Z_\eta)\partial_iZ_\eta$
has zero spatial rows. At a fixed slice write $E=E_\tau$,
$e=\|E\|_{H^r}$, $z=K_\eta E$, $A^i(V)=\mathsf B^i(p+V)$.
By (4) the residual there is the restriction of
$$
 \epsilon^{-1} f_\eta
 =K_\eta(A^i(E)\partial_i E)-A^i(z)\partial_i z
 =[K_\eta,A^i(E)]\partial_i E
       +(A^i(E)-A^i(z))\partial_i z .                              \tag{7}
$$
The expression on the right defines a global extension on
this slice. Only spatial operators act in that expression.
A direct Hölder estimate gives $C\eta^\rho e^2$. The sharper
bound for the full expression is
$$
 \|f_\eta\|_{L^2(B_1)}
  \le C(|p|+e)\eta^{2r-5/2}D_j(E)^2,\qquad
 D_j(E)=\sum_{k\ge0}2^{-|k-j|/8}2^{rk}\|P_k E\|_2.                \tag{8}
$$

Indeed for $|h|\le\eta$ put $\delta_h=E(\cdot-h)-z$ and
$\langle\cdot\rangle=\int\kappa_\eta(h)(\cdot)\,dh$. We have
$\langle\delta_h\rangle=0$ and the exact Taylor decomposition
$$
 dA^i_z[\langle\delta_h\otimes\partial_i\delta_h\rangle]
 +\mathcal R,\qquad
 |\mathcal R|\le C\langle|\delta_h|^2|\partial_y E(\cdot-h)|\rangle
$$
for the global right side of (7), contracting the two state
slots. The coefficient has $|dA^i_z|\le C(|p|+e)$ by (4).
With $M_k=\min(1,2^{k-j})$ and $d_k=2^{rk}\|P_k E\|_2$,
each translated difference block costs at most
$C M_k 2^{-\rho k}d_k$ in $L^\infty$ and
$C M_k 2^{-\gamma k}d_k$ in $L^6$ or after one derivative in
$L^2$. These follow by Bernstein and integrating translations
against the unit mass kernel. For $b'=\rho,\gamma$,
$M_k 2^{-b'k}\le 2^{-b'j}2^{-|j-k|/8}$ for all $k$.
Thus the covariance costs at most
$$
 C\sum_{k,l} M_k M_l 2^{-\rho k-\gamma l}d_kd_l
 \le C\eta^{\rho+\gamma} D_j(E)^2 .
$$
For the remainder use $\infty,6,3$ and
$\|\partial_y E\|_3\lesssim\sum_k2^{-\rho k}d_k\lesssim e$.
The estimates include both frequency signs and all low outputs
before taking any time supremum. There is no logarithmic loss
at $r=7/4$. Always $D_j\lesssim e$. At equality also
$D_j\lesssim Z(E)/\sqrt{1+j}$ by the weight ratio. The physical
space kernel need not have a flat Fourier multiplier near zero.
The covariance cancellation here concerns the full expression.
For a mollifier with nonzero first moment one cannot simply
use a high-frequency tail bound on $E-K_\eta E$.

## 5. Comparing at the same target

Let $V^a$ be the full physical slope of the smooth graph launched
from $Z_\eta(a)$ at $\sigma=\epsilon a$. Restrict
$Y_\eta(a)=V^a(\epsilon a_*)|_{B_{1-a_*}(0)}$. For either
sign of $h$ with $a+h\in[0,a_*]$, restart $V^a$ on its own
plane at $\epsilon(a+h)$, using (6) and L30 Lemma 1 on
arbitrary balls for smooth agreement. Compare this graph with
the launch from $a+h$ by L30 eq:ball-target from that common
face. The base radius is $1-a-h$, the duration $a_*-a-h$.
Their difference is $1-a_*>0$. Consequently
$$
 \begin{aligned}
 \|Y_\eta(a+h)-Y_\eta(a)\|_2
 &\le C\|Z_\eta(a+h)-V^a(\epsilon(a+h))\|_{L^2(B_{1-a-h})}\\
 &\le C|h|\|f_\eta(a)\|_{L^2(B_1)}+o_{a,\eta}(|h|).
 \end{aligned}                                                     \tag{9}
$$
Enlarge the base to $B_1(0)$ on the second line. Differentiate
the two traces from their common value there using (4) for the
one fixed smooth graph, with time derivative multiplied by
$\epsilon$. No derivative of the solution map or of the exterior
extension occurs. It suffices that the smooth Taylor remainder
vanish at fixed $a,\eta$. Smooth estimates outside $B_{1-a-h}$
enter only through the uniform launch and restart hypotheses.

Equation (9) gives continuity of the restricted path, including
one-sided limits. For $\delta>0$ the function
$$
 \|Y_\eta(a)-Y_\eta(0)\|_2
      - C\int_0^a\|f_\eta(s)\|_{L^2(B_1)}\,ds-\delta a
$$
has upper right derivative at most $-\delta$ before the last
point. A positive final value would place a minimum before the
last point, a contradiction. Let $\delta$ decrease to zero.
Since $Y_\eta(a_*)$ is the terminal smoothed trace restricted
to the target, this bounds its difference from $Y_\eta(0)$ by
the integral alone. Apply the estimate to each graph. The two
launches at zero cost at most
$C\|Z_\eta^1(0)-Z_\eta^0(0)\|_{L^2(B_1)}$ at the target by L30.
Now (8) makes both integrals vanish, and strong convolution at
the two fixed faces gives the slope estimate. The factor
$R^{3/2}$ is the same on both physical sides. At every
intermediate time the target ball is contained in the current
ball. Integrate the physical velocity difference on the fixed
target ball over the interval of length $d$ to obtain the height
estimate in (2).

The exterior qualification matters. Two extensions of the same
interior trace can differ by a small smooth velocity bump outside
$B_2$ with nonzero integral. A band cutoff $\mathsf S_j$ of that
bump is analytic and nonzero, so cannot vanish on $B_1$. Varying
this addition discontinuously would prevent the differentiation
in (9) with that choice of smoothing.

## 6. Consequences and tests

**Top continuity after comparison.** From one slice use the
unsmoothed data (5) on its fixed plane. They meet L31 Lemma 1
by (6), with compact perturbation height. Their mollifications
converge strongly on that trace by dominated convergence in
$H^r$ and, at equality, on the $\ell^6$ list for $Z$. The
heights converge also on the low ball. L31 identifies the limit
of $V^0$ on this fixed chart. Thus the one-graph consequence
of (9) identifies the rough solution there on the open cone,
choosing the height constant at its base. On any smaller ball
over a shorter interval this gives $C H^r\cap C^1 H^{r-1}$
for localized physical slopes, $C Z$ at equality, and
$C H^{r+1}\cap C^1 H^r$ for the height after smooth localization.
Indeed the finite chart change is bounded, the moving
translation is strongly continuous by truncating frequencies
and its time derivative adds precisely the spatial shear term.
L31's $Z_I$ bound gives uniform $\ell^6$ tails, and finite
blocks are continuous. Fixed dilations preserve these topologies
by finite block overlap with a constant allowed to depend on the
dilation. Apply cutoffs and a finite spatial partition on each
compact subset of a slice. The argument runs to either side,
including at a single available face. This establishes local
regularity of a given solution only.

**Propagation of equality.** Suppose the slopes agree on
$B_L$ on one face of a common physical cone of radii $L-s$
at elapsed time $s$. Fix $0<d<L'<L$ up to an included face.
The smaller closed cone of radii $L'-s$, $0\le s\le d$, has
positive local clearance. Choose a common $R<L'-d$ small enough
for (6) and to fit the larger cylinders for steps $e\le R/2$.
At elapsed time $s$ take every radius $R$ ball with center
in the closed ball of radius $L'-s-R$. The balls at the next
step have radius $R-e$ and their union is the open ball of
radius $L'-s-e$. Equality holds there by (2) and continuity.
A finite subdivision, then $L'\uparrow L$, gives agreement on
the open cone in either time direction. Continuity gives any
included side or vertex. The height difference is a single
constant fixed by its base value. This union argument propagates
zero and supplies no uniform quantitative large-cone factor.

**Sharpness.** In physical coordinates take a spatial tilt
$p=(0,0,c,0)$ and add $\delta\psi(z_1+\epsilon\tau)$ to
$p\cdot X$ with real $\psi\in C_c^\infty((R,R+(1-v_*)d))$
nonzero and $0\le v_*<1$. The added covector is null and
orthogonal to $p$, so $Q=Q_p$ and the equation holds exactly.
The initial perturbation vanishes on $B_R$ at zero. At
$\epsilon d$ both its height and its derivative are nonzero
on subsets of positive measure in $B_{R-v_*d}$. These local
solutions satisfy (1) for both classes. For arbitrarily small
$R$ one can choose $\delta>0$ after choosing the profile to keep
the same compact bounds. The time factor cannot be $o(d)$ even
for a pair of affine graphs differing by a small constant velocity,
by fixing $R$ and letting $d\downarrow0$.

For (8) choose $p_0=0$, $p'\ne0$, and on a rescaled launch
slice use zero perturbation height and velocity
$A\psi(y/\eta)$, where $\psi\in C_c^\infty$ is nonzero, real,
supported away from zero. Take
$A=\delta\eta^\rho$ in the strict case and
$A=\delta\eta^\rho/\sqrt{1+j}$ at equality. For large $j$ the
center remains $p$ and the support lies inside $B_1$. The $H^r$
size is $O(A\eta^{-\rho})$ and the weighted size at equality
is $O(\sqrt{1+j}A\eta^{-\rho})$ by the two derivative kernel in
§3. For small fixed $\delta$ these are smooth exact graph traces
by L30 §4.1. In (7) their only nonzero row is exactly
$$
 \frac{A^2}{\eta(1+|p'|^2)}
 p'\cdot\partial_y\big(\kappa*\psi^2-(\kappa*\psi)^2\big)(y/\eta)
$$
up to time orientation, where the derivative acts on the
profile before evaluation. The variance is compactly supported
and nonzero since $\kappa$ is positive on an open set and
$\psi$ is nonconstant. A compact nonzero smooth function cannot
have zero derivative in a fixed nonzero direction. The $L^2$
size is a fixed positive multiple of $A^2\eta^{1/2}$, giving
the exponent and the weighted factor in (8).

The same pulse test in unscaled coordinates at frequency $2^j$
with $R=2^{-k}$, $j\ge2k$, shows sharpness of $R^\rho$ in (5).
Choose $\psi$ seen by the unit annular multiplier. After scaling,
the block $j-k$ of the velocity has weighted size comparable to
$\delta R^\rho\sqrt{(1+j-k)/(1+j)}$ at equality and unweighted
$H^r$ size comparable to $\delta R^\rho$ in the strict case.
One fixed cutoff supported inside $B_2$ recovers this entire
velocity perturbation from any admissible extension.

**Scope.** For $s>8/3$ take $r=\min(s-1,7/4)$. Continuous
$H^{s-1}_{\rm loc}$ slopes with pointwise timelikeness meet
the needed compact bounds and margin. At equality (2) as
proved uses $Z$ on both competitors. A lone annulus with
$H^{5/3}$ size $(1+j)^{-1/4}$ can have $Z$ size comparable to
$(1+j)^{1/4}$, so (6) cannot be justified by an unweighted
bound alone. This is a trace test. A separate negative-norm
argument would have to localize L32 Lemma 3 and control its
low-index restart hypothesis. The first unsupported quantitative
extension of this result is
$$
 \|d_X W(\tau_1)\|_{L^2(B_{R-d})}
 \stackrel{?}{\lesssim}\|d_X W(\tau_0)\|_{L^2(B_R)}
 \quad\text{for unequal local traces with only }
 C_\tau H^{5/3}_{\rm loc}\text{ on the competitor}.
$$
Even uniqueness at equal traces would not imply this inequality.
No unweighted existence assertion follows here.

## Versions

Independent calculation for the coordinator. L10 served as a
lead. The displayed checks use only elementary estimates and the
reviewed local manuscripts. Fresh referee review is separate.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L33.md) | (L33.1)–(L33.2) | BEB53F0AE701 |
| [Notation](../notes/notation.md) | Physical slopes, spatial blocks | F19C3033D2F3 |
| [Construction](../tex/construction.tex) | Lemmas 3–4 | CF0679C22C1B |
| [Comparison](../tex/comparison.tex) | Lemmas 1, 3, eq:cmp-tail | 55FF8359763C |
| [Physical balls](../tex/balls.tex) | §§1–2, §4.1, eq:ball-target, eq:ball-room | 349BA2C1F077 |
| [Completion](../tex/completion.tex) | Lemmas 1–2, eq:lim-height, eq:lim-balls | 7E3A111AEA50 |
| [Time equation](../tex/uniqueness.tex) | §§1–3, 6–8, eq:path-output, eq:path-covariance | 6963A4D21C4D |
| [Scalar check](L32-03-audit.md) | §7 (A9) | F58002367804 |
| [Earlier calculation](L10-02-local.md) | (1)–(8) | A57325F849BB |
| [Earlier audit](L10-03-audit.md) | Physical cones with rough traces, (R9) | 19CF8F691D66 |
