# L40 · Sharp higher comparison on the physical interval

26 December 2026 · [Card](L40.md) · [Lower stability](L39-04-result.md)
· [Physical theorem](L35-04-result.md)

**Verdict.** Accept (L40.1) at every finite $s>11/4$.
The lower factor can be reduced to $B^{1/2}_{2,1}$. In
the logarithmic Sobolev family at order $1/2$ the threshold
is strict and the blowup of the constant is sharp. Use the
clock correction in L40-03a and the two repairs in L40-03d
for the tests, as specified below. These are internally
reviewed estimates for the constructed solutions.
No manuscript version is changed here.

## 1. Bounds

Write $r=7/4$, $\gamma=3/4$, $A=s-1>r$, $b=A-1$.
In physical coordinates $X=(\tau,z)$ take the two L35 solutions
with data in $H^{1+A}\times H^A$, slopes
$G^i=(\phi_1^i,\partial_z\phi_0^i)$, $\|G^i\|_{H^r}\le M$,
$Q(G^i)=1+|G^i_{\rm sp}|^2-(G^i_0)^2\ge q_0>0$.
Set $W=\phi^1-\phi^0$, $D_*=G^1-G^0$,
$M_A=\sum_i\|G^i\|_{H^A}$. For $\mu_j=2^j$ and L39 spatial
blocks including the ball use
$$
 \|g\|_{X_a(J)}=\|(\mu_j^a\sup_J\|P_jg\|_2)_j\|_{\ell^2},
 \qquad
 \|g\|_{\mathcal Y[J]}=\sum_{j\ge0}\mu_j^{1/2}\sup_J\|P_jg\|_2.
$$
On a singleton write $\mathcal Y=B^{1/2}_{2,1}$.
On the full L39 interval $J=[-R/2,R/2]$ with $R$ depending
only on $M,q_0,r$ and fixed conventions, put
$\mathcal D=\|D_*\|_{H^b}+M_A\|D_*\|_{\mathcal Y}$.
Then
$$
 \begin{aligned}
 \|d_XW\|_{\mathcal Y[J]}&\lesssim_{M,q_0}\|D_*\|_{\mathcal Y},\\
 \|d_XW\|_{X_b(J)}&\lesssim_{M,q_0,A}\mathcal D,\\
 \|W\|_{X_A(J)}&\lesssim_{M,q_0,A}\|P_0W(0)\|_2+\mathcal D .
 \end{aligned}                                                       \tag{1}
$$
In particular $H^a\subset\mathcal Y$ for each $a>1/2$ by
Cauchy–Schwarz, including the requested $a=\gamma$.

For the plane version use $(t,x)=C_pX$, $\ell=C_p^{-T}p$, $|p|\le A_1$,
$Q_p\ge q_1>0$, smooth exact L27 perturbation $q=dF$ on
$[-1,1]$, $\|q(0)\|_{H^r}$ sufficiently small independently
of $A$. Write $P=p+C_p^Tq$, $a_q=Q(P)^{-1/2}$, $H=\mathbf g_q^{-1}$,
$L_qv=\partial_\alpha(a_q H^{\alpha\beta}\partial_\beta v)$.
Use the $L^6$ representative and smooth Sobolev gradients.
For $K$ from zero on either half set
$F_U=\|dv(0)\|_U+\|L_qv\|_{L^1_K U}$. Then
$$
 \|dv\|_{\mathcal Y[K]}\lesssim F_{\mathcal Y},\qquad
 \|dv\|_{X_b(K)}\lesssim_b
       F_{H^b}+\|q(0)\|_{H^A}F_{\mathcal Y}.                        \tag{2}
$$
Constants allow plane bounds and profiles. For $H^\gamma$
as lower input the reviewed estimate also allows arbitrary
starting faces as in L40-01c. The chart retains
$T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$,
$n\,dt\,d\mu_g=\sqrt{Q(P)/Q_p}\,dt\,dx$ with $Q(P)\ge3Q_p/4$.
Use positive norms in $dt,dx$ or $d\tau,dz$.

## 2. How the estimates close

* [L40-01](L40-01-energy.md) and [its review](L40-03-energy.md)
  give tensor propagation at $-1<\delta<1$. For the exterior
  operator with covariant extra slots, the L13 frame gives
  positive energy. Squaring yields curvature on every slot,
  controlled by Gauss, with $\mathbf{Ric}=-\Theta H\Theta$,
  $\Theta=a_q\partial q$. L39's trilinear argument gives
  the first derivative energy. A separate conserved indefinite
  pairing transfers that bound to the adjoint. This gives
  $2^{-|j-k|}$ from input $k$ to output $j$ before time
  suprema. A forward bound alone loses the downward sum at
  integer orders.
* The [independent scalar proof](L40-01b-free.md) and
  [review](L40-03b-free.md) at lower input $\gamma$ use
  exact graphs with truncated launches. If $f=F-F'$ and $z$
  is the free wave on the second graph, adding
  $f(H_{q'}(\ell+q'))^\rho\partial_\rho z$ cancels the
  unsummable term linear in $df$ times $\partial^2 z$.
  The margin $7/16-5/12=1/48$ permits higher integer
  energies and summation for all real $b$. This gives a
  second route to the order in the card.
* In the [normal calculation](L40-01c-normal.md) put
  $D=(H^{00})^{-1}\square_{\mathbf g}$ and
  $\mathcal P y=a_qv$. The signed normal difference $f_j$
  gives $c'_j=-f_j\cdot f_j/2$ in $\mathcal P-1=\sum c'_jP_j$.
  Its equation cancels the untruncated potential before
  estimating $\mathcal P Dy$. Since $A^{00}=1$ for the
  normalized matrix $A^{\alpha\beta}=H^{\alpha\beta}/H^{00}$,
  each commutator has a spatial derivative available.
  Use the time row of L31 eq:lim-solved and the symmetric
  system of L29 §2 eq:cmp-solved at the two locators
  corrected in [L40-03c](L40-03c-normal.md).
* The [critical calculation](L40-02c-critical.md),
  [independent summation](L40-02d-half.md) and
  [fresh review](L40-03d-critical.md) use $\sigma=5/8$,
  $\alpha=3/13$, $\beta=8/13$. L25 has room
  $\gamma-\sigma-\alpha/2=1/104$. For the free observation
  at order $1/2$ the matching factor is
  $\sqrt{1+j}\mu_j^{-1/104}$, versus
  $\sqrt{1+j}\mu_j^{1/6}$ at $\sigma=1/2$.
  The two energies of $dy$ and its contracted Hessian
  give the remaining $2^{-|j-k|/2}$, with both signs and
  stationary modes. The low variation follows first by
  summing the two L28 and L39 input estimates with kernel
  $2^{-(k-j)_+/2-(j-k)_+/4}$ in $\ell^1$.
  This controls both $dv$ and $dy$.
* Write $B=B_{5/8}$, $Z=\|(\mu_j^{-5/8}\|P_jdy\|_\infty)_j\|_2$,
  $Q'=\|q\|_{X_A}+\|\partial q\|_{X_b}$. At order $1/2$
  the coefficient outside the projection in the commutator
  costs $\mu_j^{1+5/8+1/2-r}=\mu_j^{3/8}$ times the lower sizes. At $b$ it costs
  $\mu_j^{5/8}Q' Z$. The signed square gains at least
  $\mu_j^{-1/8}$ after the product rule. The two remaining
  high coefficients have powers $3/8,-5/8$, meeting the
  powers $-3/8,5/8$ from $y,dy$ respectively. The lower
  observation therefore closes by fixed smallness. At the
  high order the source leaves only
  $\int B^2\|dy(t)\|_{H^b}\,dt$ for Gronwall in addition
  to controlled inputs. For inversion on derivatives the
  high coefficient costs $\sum_j\|P_j y\|_\infty$, bounded
  by $\|dy\|_{\mathcal Y[K]}$ including the ball by Sobolev.
  Split the high tail depending on $b$ before absorption.
* For $m=\lfloor b\rfloor\ge1$, $\delta=b-m$, the free
  higher source for $\mathbf D^m dy$ has $m+1$ derivatives
  with two differentiated slopes. At highest wave frequency
  the residual power is $2(3/8)-1<0$ and at highest graph
  frequency $3/8+5/8-1=0$, leaving $Q' BZ$. For reconstruction
  at highest graph band $k$, put the lower wave in $L^4$
  at cost $C\mu_k^{1/4}\|dy\|_{X_{1/2}}$ and the graph in $L^2$.
  Bernstein from $L^{4/3}$ at output $j$ gives the kernel
  $2^{-(3/4+\delta)(k-j)}$ for $j\le k+O_m(1)$, including
  $\delta=0$. The calculation at $m=0$ uses tensor
  propagation directly. Integrate free impulses launched
  with velocity $Dy$ without differentiating the forcing.
* On a compatible smooth segment the divergence remainder
  is $O_{\rm pair}(\eta^2)$ in $L^1H^b$ per step $\eta$.
  Sum before taking rough limits. For
  [physical transfer](L40-01d-physical.md) use $k>A$
  derivatives on profiles for the analysis and synthesis
  tails $k-a,1+a$ at order $a$, including $1/2$ in $\ell^1$.
  The number of L39 groups is bounded by lower parameters.
  Control singleton plane subtractions by the individual
  sizes and the high products by separate square sums.
  Retain the affine time row on return and identify on cones
  before synthesis. Large separation in supremum forces a
  positive lower bound on $\|D_*\|_2$. Iterate the lower
  comparison first on the finite restarts needed for the
  stronger count. L35 controls all restarted individual
  sizes. These steps prove (1) without changing $J$.

## 3. Sharpness and corrections

Take $M>0$, $0<q_0\le1$, any fixed nonzero observation
time in $J$ and a class containing the small tilted examples.
The [fixed variation](L40-02-sharp.md) and
[review](L40-03a-sharp.md) give compact smooth traces
differing by a fixed velocity profile times $h=\lambda^{-1}$.
For carrier slope amplitude
$\varepsilon\lambda^{-A}\le d\le\varepsilon\lambda^{-r}$,
$M_A\asymp d\lambda^A$ and the order $a$ slope quotient
is at least $c d\lambda^{a+1}$. The lower end rules out
any higher output order or growing logarithmic gain at $b$
even for bounded high data. The upper end rules out replacing
the linear high size by $o(M_A)$ in this two-input bound.
Separate launch tests require the first input order and the
low height term.

For
$$
 \|g\|_{\mathcal H_\rho}
   =\|\langle\xi\rangle^{1/2}
     (1+\log\langle\xi\rangle)^\rho\widehat g(\xi)\|_2
$$
replace only the lower factor in the high estimates (1),(2),
keeping $H^b$ fixed. The estimates hold exactly for
$\rho>1/2$, with optimal uniform constant
$\asymp(2\rho-1)^{-1/2}$ as $\rho\downarrow1/2$.
In the scale $B^{1/2}_{2,p}$, $1\le p\le\infty$, only
$p=1$ works. These statements concern uniform classes allowing
unbounded high sizes. For the lower bounds for (2) use
a class allowing a nonzero spatial tilt. The tests work both
for homogeneous data and for forcing with zero data.

Indeed the upper bound follows by Cauchy–Schwarz on the
shell weights. In the [focused test](L40-02b-focus.md) keep
the following corrections.

1. For $p=(0,c,0,0)$, $d_p=\sqrt{1+c^2}$ the chart is
   $(t,x)=(\tau,D_pz)$ since $n_p=\sqrt{Q_p}/\det D_p=1$.
   Take $t_*=\tau_*$, remove $d_p^{-1}$ from the velocity
   in (7) and keep $\lambda=2^j/d_p$. The earlier chart
   fails already on the affine solution. L40-03a §§1,4
   check the corrected two signs and cone identification.
2. For $1/2<\rho\le1$ take
   $K=\lceil k_0\exp(1/(2\rho-1))\rceil$ in that test.
   Without $k_0$ the last shell could precede the first.
   The velocity $g_K$ has bounded $\mathcal H_\rho$ norm
   and free height at least $c_*\sqrt{S_K}$ at the event,
   $S_K=\sum_{k=k_0}^K1/k\asymp(2\rho-1)^{-1}$.
   For $\rho\le1/2$ take $K\to\infty$ with the same
   upper bound by $\mathcal H_{1/2}$. For $p>1$ its Besov
   norm is $O_p(S_K^{-1/2})$.
3. Fix $K,j$ before taking the smooth quotient or transition
   limit. Use the corrected leading profile
   $(1+(c/d_p)q_1)V_0$ for the variation, with $V_0$
   the free height. Its residual is $o_K(d\lambda)$
   in $L^1L^2$ by $L_q q_1=0$ and L40-03a §4.
   The order $b$ output is at least $c_*d\lambda^A\sqrt{S_K}$.
   For forcing the high input can grow. Its cost divided
   by $d\lambda^A$, $d=\varepsilon\lambda^{-r}$, is
   $O_{K,A,\varepsilon}(\lambda^{r-A}+\lambda^{-1})$
   by L40-03d §5. Its extra low cost is $O_K(d\lambda)$.
   Send $j\to\infty$ first at fixed $K$. This gives the
   claimed lower bounds on exact graphs.

## 4. First unresolved formula

At fixed $A>7/4$, for $5/3<r'<7/4$ take $M'$ controlling
only the two $H^{r'}$ slope norms. On the corresponding L35
lower interval, using uniqueness at restarts, is
$$
 \|d_XW\|_{X_b(J_{r'})}\stackrel{?}{\lesssim}_{M',q_0,r',A}
             \|D_*\|_{H^b}+M_A\|D_*\|_{\mathcal Y}                 \tag{3}
$$
valid? L40-03d §5 gives the constraints
$\sigma>(\sqrt5-1)/2$ and $r'\ge1/2+2\sigma$ for the two
displayed majorants. They leave room for $r'>\sqrt5-1/2$.
The full proof at a lower background order has yet to be
checked. These restrictions give no counterexample to (3).
The L35 theorem for $s>8/3$ is independent of this result.
Unweighted $s=8/3$ remains open.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1) | 106394EE7625 |
| [Covariant calculation](L40-01-energy.md) | (1)–(6), (15) | 63B6986F62A9 |
| [Free scalar](L40-01b-free.md) | (1), (7)–(11) | 8D563F004A15 |
| [Normal change](L40-01c-normal.md) | (1)–(10) | 9E1BE6B2BC7A |
| [Localization](L40-01d-physical.md) | (1)–(2) | 6EB3A342C2C1 |
| [Compact test](L40-02-sharp.md) | (1)–(4) | D6C1C29C8254 |
| [Focused test](L40-02b-focus.md) | (6)–(8) with clock repair | 7EF5E8373493 |
| [Lower factor](L40-02c-critical.md) | (1)–(10), §5 with repairs | E3461F8701C6 |
| [Independent summation](L40-02d-half.md) | §§1–5 | 277E3BF0E328 |
| [Tensor review](L40-03-energy.md) | §§1–4 | 5722B26FDFD1 |
| [Sharpness review](L40-03a-sharp.md) | §§1–5 | 985BBFEB56F1 |
| [Free review](L40-03b-free.md) | scalar correction and tails | D78648E3E7DE |
| [Conversion review](L40-03c-normal.md) | §§1–5 | BC4BEDD100F4 |
| [Critical review](L40-03d-critical.md) | §§1–5 | 103C221CAB9A |
| [Lower comparison](../tex/stability.tex) | §§2–7 | 8EB95FB7CF9D |
| [Physical solution](../tex/flow.tex) | eq:fl-flow | 7D2DE3FFE08C |
