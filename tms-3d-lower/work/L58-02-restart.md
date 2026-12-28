# L58-02 · Higher regularity and the maximal physical flow

27 December 2026 · [L58](L58.md) · Independent calculation and self-check

**Conclusion.** Keep $a=s-1>5/3$, $r=\min(a,7/4)$,
$\Delta=r-5/3$ and the radius of §18. Every finite slope order
$b>a$ persists on this slab and on the whole maximal interval
at order $a$. The time-data domain is open and (1.6) is a full
limit at both finite ends. Continuity below uses the one additional
input specified in L58. For convergent data in $H^{a+1}\times H^a$
under common (1.4), on the common §18 slab $J$ assume
$$
 \|[P]\|_{X_a}+\|\partial_X[P]\|_{X_{a-1}}
 +\mathcal I([P],J)^{1/2}+\|[\phi]\|_{X_{a+1}}\longrightarrow0 .
 \tag{A}
$$
Brackets denote differences from the limit. These norms dominate
the corresponding lower ones at $r$ by monotonicity of the weights.
Bounded overlap and $\sum_j P_j=1$ give
$\sup_J\|w\|_{H^\lambda}\lesssim_\lambda\|w\|_{X_\lambda(J)}$.
Thus (A) also controls the strong time norms by
$\partial_\tau\phi=P_{\rm t}$. Existence, persistence,
identification, the algebraic flow law and the continuation argument
do not require (A). Theorem 1 is the target.

## Inputs from the frozen article

Each digest is the first twelve hexadecimal digits of the SHA-256
of the file bytes in edition 16 final.

| Article | Locator | SHA-256 |
|---|---|---|
| [The Cauchy theorem](../review/2026-12-27-publication-16-final/sections/theorem.tex) | §1.1, (1.1)–(1.6) | 7BA10FD03844 |
| [Graph geometry and the choice of frame](../review/2026-12-27-publication-16-final/sections/geometry.tex) | (2.1)–(2.7), (2.10)–(2.15) | 13622645D624 |
| [Time traces before smoothing](../review/2026-12-27-publication-16-final/sections/traces.tex) | §2.4, trace lemma including the faces | 651A0D6CA847 |
| [Energy on the original slices](../review/2026-12-27-publication-16-final/sections/energy.tex) | (3.1), (3.4), (3.7) | 64824FCC7B06 |
| [Smooth solutions on a common interval](../review/2026-12-27-publication-16-final/sections/smooth.tex) | (13.1)–(13.11), §13.4 | 98B7E6FD008C |
| [Normal variations and comparison of smooth solutions](../review/2026-12-27-publication-16-final/sections/comparison.tex) | (14.1), §14.5, (14.18)–(14.21) | 19407752ACB0 |
| [Physical cones and strong limits](../review/2026-12-27-publication-16-final/sections/completion.tex) | §15.2, Proposition 41 and proof, (15.4)–(15.8) | 61C5D5860187 |
| [Uniqueness on physical cones](../review/2026-12-27-publication-16-final/sections/cones.tex) | Proposition at (17.1), both signs | 000FA001E00B |
| [Construction from physical data](../review/2026-12-27-publication-16-final/sections/assembly.tex) | (18.1)–(18.14), last height bounds in §18.4 | 93D1647589AA |

## 1. Preserve the low order on a single plane

Take a plane $|p|\le A_1$, $Q_p\ge q_1>0$, and the compatible
normalized slope $v=(F_1,\partial_x F_0)$ of §15.2 in $H^b$.
Assume just $\|v\|_{H^r}\le c\sqrt\Delta$ with the single $c$
used in the proof of Proposition 41. Use that proposition at $a$.
Use the same smooth compactly supported real even Fourier multipliers
$\eta(\xi/L)$, $0\le\eta\le1$, equal to one near zero, on all
data rows. They preserve compatibility and the threshold and
converge strongly in $H^b$ on the slope. The multipliers in (1.2)
need not be contractions. In the estimates below $P_j$ always acts
in the spatial variables of its chart, with $P_0=\mathsf S_0$.
These are exact smooth evolutions of smoothed data on $I=[-1,1]$,
with no smoothing in the evolution equation.

The distinction between the energy inputs matters here. In (3.4)
the contraction of the symmetric stress with $\mathbf D e_0$
only uses the deformation tensor. The curl in (3.7) uses
$\Theta(\partial_\nu,\mathbf D_\mu e_c)
-\Theta(\partial_\mu,\mathbf D_\nu e_c)$, including $\mu=0$.
The full connection bound (2.13) comes from the increments
$d_j\Lambda_j$ summing to $O(B^2)$ by (2.15). At integer order
$k\ge2$ the wave commutator on $Z$ in (13.7) is
$$
 ([\square_{\mathbf g},\mathbf D]Z)_{\alpha I'}
 =H^{\mu\nu}\left((\mathcal R_{\mu\alpha}\mathbf D Z)_{\nu I'}
       +(\mathbf D_\mu(\mathcal R Z))_{\nu\alpha I'}\right).
$$
The first term includes curvature on $\nu$. The second includes
$\mathbf D\mathbf R$ as well as $\mathbf R\,\mathbf D Z$.
After (13.5), (13.9), a product of $m_*\ge3$ differentiated slopes
has total order $k+1$. On homogeneous inputs $h\ge l\ge l'\ge\cdots$
the derivatives cost at most $2^{(k-1)h+l+l'}$. Putting the top
factor in $L^2$ and writing $\eta_l=2^{l/2}\|\dot P_l q\|_\infty$
gives the sum
$$
 C_k D_k E^{m_*-3}\sum_{h\in\mathbb Z}
 \left(\sum_{l\le h}2^{-(h-l)/2}\eta_l\right)^2
 \lesssim_k D_k B^2 .
$$
Here $D_k=\|q\|_{\dot H^k}$ in §13 only,
$E=\sup\|q\|_{H^r}$ on each half and
$B^2=\sum_{j\ge0}2^j\|P_jq\|_\infty^2$ on the slice.
The energy uses the
positive time density $2S(T,e_0)d\mu_g$ and the divergence density
$\varrho\,dt\,dx$ in the normalized chart. This explains where
the full frame estimate and the single smallness condition in
(13.2) enter (14.18). No higher connection bound on a rough limit
is used.

For a smooth solution write $d_j^\lambda(w)=2^{\lambda j}
\sup_I\|P_jw\|_2$ and $c_l=2^{bl}\|P_lv\|_2$ for its input.
Fix an even integer $k>b$. In (14.18) the real weight is free
of the controlling order $r$. Together with (15.7) this gives
$$
 \begin{aligned}
 (d_j^b(q))^2
 &\lesssim_k\sum_{l\le j}2^{-2(k-b)(j-l)}c_l^2+
             \sum_{l>j}2^{-2(1+b)(l-j)}c_l^2,\\
 d_j^{b-1}(\partial_tq)
 &\lesssim_k\sum_{l<j}2^{-(k+1-b)(j-l)}d_l^b(q)
             +\sum_{l\ge j}2^{-(b-1)(l-j)}d_l^b(q).
 \end{aligned}\tag{1}
$$
Indeed the slope estimate compares with the exact solution from
$\mathsf S_jv$ at each output, using (13.2) below the cutoff and
the negative norm in (14.1) above it. The allowance for
$\|\chi\|_\infty$ was made once in §14.5. For the second line
use $\partial_tq=\mathcal F(q)=A^i(q)\partial_iq$ from (2.7).
Writing $s_l=\mathsf S_lq$ gives
$$
 \mathcal F(s_l)-\mathcal F(s_{l-1})
 =A^i(s_l)\partial_iP_lq+
 \int_0^1 dA^i(s_{l-1}+\theta P_lq)[P_lq]\,d\theta\,
                  \partial_i s_{l-1}.
$$
Up to $k$ spatial derivatives of this expression cost
$C_k2^{(1+u)l}\|P_lq\|_2$ at order $u$, by the truncated
kernel bounds and the fixed coefficient ball in §15.2.
Taking $u=k$ on higher output annuli and zero otherwise gives
the displayed powers, including all returns to the ball.
The spatial rows satisfy $d_j^{b-1}(\partial_xq)\lesssim d_j^b(q)$.
In particular the time derivative estimate does not assume a
solved equation for the truncated slope.

Pass (1) to the solution at order $a$ by Proposition 41 at
that order. Each fixed block converges uniformly in time in
$L^2$. The first right hand side is dominated by the one for
the unsmoothed trace by contractivity. Its bound gives a uniform
$\ell^2$ bound on $d^b$ for the approximants. Thus in the second
line the input tail at fixed $j$ tends to zero uniformly by
Cauchy–Schwarz. Both bounds pass with the same constants. Summing
the first line over $j\ge J_0$ gives (14.21), bounded by
$$
 C_{b,k}\left(\sum_{l\ge J_0}c_l^2+
             \sum_{l<J_0}2^{-2(k-b)(J_0-l)}c_l^2\right).
 \tag{2}
$$
This vanishes uniformly on bounded trace families with uniformly
vanishing $H^b$ tails by splitting at $J_0/2$. The derivative
kernel is in $\ell^1$ since $b>1$. The same split gives vanishing
derivative tails. Finite blocks and these tails prove strong
convergence of the smooth approximants in $X_b$ and of their
full derivatives in $X_{b-1}$, hence in the corresponding continuous
time norms. Integration gives $C^1(I,H^{b-1})$ for $q$ including
inward derivatives. The mass bound stays (15.5) at the original
$r$. Constants in (1)–(2) may grow with $b,k$. Neither the trace
threshold nor the time changes.

## 2. Physical estimates and higher continuity

Take $D=(\phi_0,\phi_1)\in H^{b+1}\times H^b$ satisfying (1.4)
at the original $r$. Use the actual sampled planes and the original
cells of §18. The second line of (18.3) holds also at $b$, including
on differences. Indeed (18.4) holds for every positive order,
point evaluation uses $b>3/2$, and in $H_i\partial_y\chi_*$
the derivatives through $\lceil b\rceil$ use at most
$\lceil b\rceil-1\le b$ derivatives of $V$ away from the
undifferentiated term bounded by $6B_i$. Thus, with $D_b$ now
as in §18,
$$
 A_b(\mathbb Z^3)\lesssim_b R^{b-3/2}D_b,\qquad
 \|v_i\|_{H^b}\lesssim_b\|E_i\|_{H^b},\qquad
 \sup_i\|v_i\|_{H^r}\le c\Delta^{3/4}\le c\sqrt\Delta .
$$
The last bound is precisely (18.7), unchanged. Use (1) on those
same solutions. Under (18.8) the time row is
$$
 \partial_\sigma U_i=C_p^T
 \big((n_p\partial_t+(D_p\beta_p)\cdot\partial_x)q^{(i)}\big)
 \circ C_p,\qquad p=p_i .
$$
Spatial derivatives use $D_p$ and every physical derivative costs
$R^{-1}$ in (18.12). Since $0<n_p\le1$, both faces are covered.
The partition supports remain inside the agreement regions since
$5/4+1/2<2$. The derivative of the partition cancels on the full
sum by equality there. From (18.10)–(18.13) at $b,b-1>0$ we obtain
$$
 \|P\|_{X_b(J)}+\|\partial_XP\|_{X_{b-1}(J)}
 \lesssim_b R^{3/2-b} A_b(\mathbb Z^3)\lesssim_b D_b .
 \tag{3}
$$
For the derivative the scale is $R^{-1}R^{3/2-(b-1)}$.
All constants allow the original parameters of §18. The physical
mass estimate (18.1) still uses $D_r$. For the height use
$$
 \sup_J\|P_0\phi\|_2\le\|P_0\phi_0\|_2+
 (R/2)\sup_J\|P_0P_{\rm t}\|_2,\qquad
 2^j\|P_j\phi\|_2\le 2\|P_jP'\|_2\quad(j\ge1).
 \tag{4}
$$
This proves the $X_{b+1}$ bound with right side
$C_b(\|P_0\phi_0\|_2+D_b)$. Each block is continuous by the
base solution. Finite sums and the tails in (3)–(4) give
$\phi\in C H^{b+1}\cap C^1H^b$, $P\in C H^b\cap C^1H^{b-1}$
on $J$ by the distributional derivative identities.

For higher continuity, take data converging in $H^{b+1}\times H^b$
with common bounds as in (1.4) and fixed $R$. Use (A)
only on physical outputs. Here is a tail argument allowing each
member to keep its own planes. Include the limit in the family
and suppress the sequence index. By (18.3) on differences the
arrays $E$ converge in $\ell_i^2 H^b$ and $p$ in $\ell_i^2$.
The first array has uniformly vanishing weighted block tails.
The relation $\xi_y=D_p^T\xi_x$ has bounded distortion uniformly
in $p$, so for a fixed integer $C$ and all $L$,
$$
 \sum_{l\ge L}2^{2bl}\sum_i\|P_lv_i\|_2^2
 \lesssim_b
 \sum_{m\ge\max(0,L-C)}2^{2bm}\sum_i\|P_mE_i\|_2^2 .
 \tag{5}
$$
Indeed insert the input decomposition, use only $|m-l|\le C$
by support including at the ball, and use the bounded Jacobian.
Sum (2) in $i$ and apply (5). For the derivative take $\ell_i^2$
in the second line of (1) by the triangle inequality before
convolution. Thus both output arrays have uniformly vanishing
tails in $\ell^2_j\ell^2_i$, with the time supremum inside each
entry. The same bounded index overlap and the time-row formula
transfer this to $U,\partial_{\sigma,y}U$. Time dependent spatial
translations preserve the slice norms.

In (18.10) at order $\lambda=b$ or $b-1$ the input
$x_l=2^{\lambda l}B_l$ now has these uniform tails, adding
$\|p\|_{\ell^2}$ at the ball for the slope only. For $R=2^{-k_R}$
and even $d>b$ the output is bounded up to fixed factors by
$(\omega_{\lambda,d}*x)_{j-k_R}$. On $j\ge k_R+2L$ the $\ell^2$
bound is at most
$$
 \|\omega_{\lambda,d}\|_1\|\mathbf1_{l\ge L}x_l\|_2+
 \|\mathbf1_{u\ge L}\omega_{\lambda,d}(u)\|_1\|x\|_2
 \longrightarrow0
$$
uniformly. Consequently (A) on finite blocks and (4) on differences
give (A) with $a$ replaced by $b$ on the very same slab. This
also gives continuity in the stated strong time norms. The mass
convergence is already in (A). The argument uses only uniform
estimates at the varying planes.

## 3. States, overlap and maximality

For any $d>5/3$ put
$$
 \mathcal H_d=H^{d+1}\times H^d,\qquad
 \mathfrak q(D)=\inf_z Q(G(D)(z)),\qquad
 \mathcal U_d=\{D\in\mathcal H_d:\mathfrak q(D)>0\}
$$
on real data, with the product norm topology. The slope map is
continuous into $H^d\subset C_0$, by Fourier Cauchy–Schwarz
and approximation. The change of $\mathfrak q$ in absolute value is bounded by
$(\|G\|_\infty+\|\widetilde G\|_\infty)\|G-\widetilde G\|_\infty$.
Thus $\mathcal U_d$ is open and pointwise timelikeness is equivalent
here since $Q\to1$ at infinity.

Use open intervals containing zero for solutions with the strong
regularity at $a$ on compact subintervals and states
$D(\tau)=(\phi(\tau),\partial_\tau\phi(\tau))\in\mathcal U_a$.
Equation (1.1) is autonomous. At time $h$ the translated height
$\phi(h+\tau,z)$ has data $D(h)$, retaining the velocity sign
even for negative evolution times. If two graphs agree in state
at one common time, apply (17.1) from that time to each target
point with radius strictly larger than the elapsed time. The
reference has local $H^r$ slopes and positive margin on the
compact cone. The other graph needs only the local competitor
hypotheses of Theorem 1. Section 2.4 gives their traces including
one-sided faces. Equality of heights at the base fixes the
constant. This proves agreement throughout the overlap in
either direction, including the end faces.

The union $I_a(D)$ of such intervals is an open interval with
one solution by this agreement and locality of the equation.
It contains every §18 closed slab from $D$, since at each face
one can launch on a two-sided slab from the actual state and
glue on the overlap. The same construction works at interior
times. Open overlaps avoid any jump in the flux
$Q(P)^{-1/2}m^{-1}P$ across a splice. Write
$\mathcal S_hD=D(h)$. Translation of the whole maximal solution
in each direction gives
$$
 \mathcal S_0D=D,\qquad
 I_a(\mathcal S_hD)=I_a(D)-h,\qquad
 \mathcal S_t(\mathcal S_hD)=\mathcal S_{t+h}D
 \quad(h,h+t\in I_a(D)).
 \tag{6}
$$
Indeed the translated interval is contained in the restarted one,
which then contains $-h$. Translation back gives the opposite
inclusion by maximality. The set in (1.4) for a fixed pair
$M,q_0$ need not be invariant. The flow acts on $\mathcal U_a$.

## 4. Common intervals for nearby data and higher orders

Fix $D\in\mathcal U_a$ and a compact interval inside $I_a(D)$.
Enlarge it inside $I_a(D)$ to $K=[-A,B]$ with $A,B>0$ and the
given compact interval in its interior. By continuity choose
$$
 M>\max_K\|P(\tau)\|_{H^r},\qquad
 0<q_0<\min_K \mathfrak q(\mathcal S_\tau D).
$$
Take the one $T_*=R_*/2$ supplied by §18 at these bounds.
Starting at zero, partition each of $[0,B]$ and $[-A,0]$ in
its outward direction with steps shorter than $T_*$. At each
node the reference state has strict slack. For all data in a
neighborhood at the previous node, the solution on its common
slab is continuous by (A) and so is evaluation in $\mathcal H_a$
at the next node. Shrink the initial neighborhood by the inverse
image of the strict bounds at that node. Finite induction and
intersection for both directions give one neighborhood of $D$
whose solutions exist on $K$ and converge there as data tend to
$D$. Indeed the squared $X_\lambda$ norm on a finite cover is
bounded by the sum of the squared norms on the pieces, by taking
the supremum separately for each output, and $\mathcal I$ is
subadditive on the cover. The strong time norms use the maximum.
Agreement on overlaps identifies every restarted piece.

Hence $\Omega_a=\{(h,D):D\in\mathcal U_a,\ h\in I_a(D)\}$ is
open. For $h_n\to h$, $D_n\to D$ the error in the states is at
most the uniform path error on such a $K$ plus
$\|\mathcal S_{h_n}D-\mathcal S_hD\|_{\mathcal H_a}\to0$.
This proves joint continuity. By (6) each time map is a
homeomorphism between the corresponding open domains at $h$
and $-h$.

If $D\in\mathcal U_b$, use the very same mesh from the order
$a$ path. Equations (3)–(4) at each successive state put the
next node in $\mathcal U_b$. This induction needs no bound
on the size at order $b$. The high regularity holds on every
such $K$, so $I_a(D)\subseteq I_b(D)$. The reverse inclusion
is by embedding and uniqueness. Higher continuity on $K$ follows
by the same finite induction in the $\mathcal H_b$ topology
using §2 of this note. All claims concern maximal intervals in
the stated Sobolev classes. No exclusion of a weaker continuation
past a maximal end is needed.

At a finite end $\tau_*$ failure of (1.6) supplies a sequence
$h_j\in I_a(D)$ tending to it from inside with
$$
 \|P(h_j)\|_{H^r}+\mathfrak q(\mathcal S_{h_j}D)^{-1}\le C
$$
for some finite $C\ge1$. The states belong to $\mathcal U_a$
individually. With $M=C$, $q_0=C^{-1}$, §18 and (6) put
$h_j+[-T_*,T_*]$ inside $I_a(D)$ for a single $T_*>0$.
For large $j$ this crosses the end, a contradiction for either
sign. No uniform height ball, higher norm or state convergence
at these times is used.

## 5. Checks on the quantifiers

* If $a<7/4$ then $r'= \min(b,7/4)>a$. At $p=0$ take zero
  initial height and velocity $\delta L^{-a}\psi(x)\cos(Lx_1)$
  with nonzero real $\psi\in C_c^\infty$. The $H^d$ norm for
  any fixed $d\ge0$ is comparable to $\delta L^{d-a}$ for
  large $L$ by the two translated Fourier profiles. Fixed
  sufficiently small $\delta>0$ obeys $Q\ge3/4$ and the original
  threshold while the $H^{r'}$ norm diverges. Applying
  Proposition 41 directly at $b$ would fail. Using $L^{-b}$
  instead shows that mere boundedness in $H^b$ cannot supply
  uniform $H^b$ tails, even with convergence at $a$.
* For $\phi_0=L^{-1/2}\psi(z/L)$, $\phi_1=0$, $L\ge1$, the
  slope is bounded in $H^r$ with $Q\ge1$ and
  $\|P_0\phi_0\|_2\sim L\|\psi\|_2$ by scaling. Dependence on
  a uniform height ball would invalidate the bounded-subsequence
  restart.
* A fixed margin set can fail to be invariant immediately. With
  $\phi_1=0$ choose $\phi_0\in C_c^\infty$ satisfying
  $\partial_z\phi_0(0)=0$ and $\Delta_z\phi_0(0)\ne0$.
  Initially $Q\ge1$. Using persistence at $b>5/2$, the time
  derivative of $P$ is continuous pointwise. The physical rows
  of (2.7) at the origin give
  $\partial_\tau P(0,0)=(\Delta_z\phi_0(0),0)$, whence
  $Q(P(\tau,0))=1-\tau^2|\Delta_z\phi_0(0)|^2+o(\tau^2)<1$
  for small nonzero $\tau$. This tests the domain in (6).
* The remaining input for the continuity conclusion here is (A).
  This calculation uses only the frozen estimates at their stated
  hypotheses and does not audit their full proofs or the integrated
  §19.
