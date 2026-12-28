# L35-01 · Varying planes and physical continuity

26 December 2026 · Independent derivation for [L35](L35.md) · Fresh review pending

**Claim.** (L35.1) and (L35.2) hold with the thresholds below.
The first estimate extends to the whole bounded family of planes.
The loss of one spatial derivative in its plane term is sharp on
some such families. At weighted equality ordinary data convergence
with a uniform weighted bound suffices for the unweighted Sobolev
and block supremum conclusions. It can fail to give either weighted
slope convergence or (L35.2), even about the zero plane.

## 1. Coordinates and comparison inputs

Use the physical graph equation, with positive component norms
and Lebesgue measure in the indicated coordinates,
$$
 \partial_{X^\alpha}\mathcal P^\alpha(P)=0,\qquad
 \mathcal P(P)=Q(P)^{-1/2}m^{-1}P,\quad
 Q(P)=1+m^{-1}(P,P),\quad P=d_X\phi,\quad m=\operatorname{diag}(-1,1,1,1).
$$
Write $P=(v,w)$, $\mathbf g=m+P\otimes P$, $H=\mathbf g^{-1}$.
Then $n^2=Q/(1+|w|^2)$, $T=-nH\,d\tau$,
$\partial_\tau=nT+vw\cdot\partial_z/(1+|w|^2)$ and
$dV_{\mathbf g}=n\,d\tau\,d\mu_g=\sqrt Q\,d\tau\,dz$.
An affine rescaling $X=(\tau_c+R\sigma,z_i+Ry)$ with height
divided by $R$ preserves the slope values and equation, with
factor $R^3$ in its weak integral.

Use $a=s-1\ge5/3$ finite, $r=\min(a,7/4)$, $\rho=r-3/2$,
$\Delta=r-5/3$. For a time variable $t$ and any of the
spatial variables, let $\mu_j=2^j$, $\mathsf S_j=\chi(-\mathrm i
\partial_x/\mu_j)$, $\mathsf S_{-1}=0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$
with the real even smooth profile of [L34](../tex/assembly.tex),
one on the unit ball, zero outside radius two. Include $j=0$.
Use
$$
 \begin{aligned}
 d_j^b(V;J)&=\mu_j^b\sup_{t\in J}\|P_jV(t)\|_2,\qquad
 \|V\|_{X_b(J)}=\|(d_j^b(V;J))_j\|_2,\quad w_j=\sqrt{1+j},\\
 Z_J(V)&=\|(w_jd_j^{5/3}(V;J))_j\|_6,\qquad
 X_j(V,K)=\mu_j\|P_jV\|_{L^2_KL^\infty_x}^2,\quad
 \mathcal I(V,K)=\sum_{j\ge0} X_j(V,K).
 \end{aligned}
$$
For traces omit time, writing $d_j^b(V),Z(V)$. Set
$A_r(V)=\|V\|_{H^r}+\mathbf1_{\Delta=0}Z(V)$.

Fix $|p|\le A_1$, $Q_p\ge q_1>0$. Let $E=(f_1,\partial_y f_0)$
be a real compatible unit physical perturbation in $H^a$.
The chart at a launch time $\sigma_0$ and its inverse are
$$
 \begin{aligned}
 D_p&=(I_3+p_{\rm sp}p_{\rm sp}^T)^{1/2},\quad
 n_p=\sqrt{Q_p}/\det D_p,\quad \beta_p=p_0 D_p^{-2}p_{\rm sp},\\
 (t,x)&=C_p(\sigma-\sigma_0,y)
   =(n_p(\sigma-\sigma_0),D_p(y+\beta_p(\sigma-\sigma_0))),\\
 (\sigma,y)&=(\sigma_0+t/n_p,D_p^{-1}x-\beta_p t/n_p),\\
 v_p&=(C_p^{-T}E)\circ D_p^{-1}
 =\big(n_p^{-1}(f_1-\beta_p\cdot\partial_y f_0),
                     D_p^{-T}\partial_y f_0\big)\circ D_p^{-1},\\
 S_p(\sigma-\sigma_0)E
 &=U(p,E)(\sigma-\sigma_0,y)=C_p^T q(t,x).
 \end{aligned}                                                     \tag{1}
$$
Here $q=dF$ is [L31](../tex/completion.tex) Lemma 1 from $v_p$
on $[-1,1]$ and $p+U$ is the full physical slope. When changing
the affine time origin from zero to $\sigma_0$ at the same spatial
origin add $p_0\sigma_0$ to the constant. A new primitive may
alternatively be fixed by matching one value. The weak chart
flux is $C_p\mathcal P(p+C_p^Tq)$, with factor $R^3/\det C_p$
in the weak integral, $\det C_p=\sqrt{Q_p}$. The chart volume
before dilation is $\sqrt{Q/Q_p}\,dt\,dx$. The physical foliation
and time orientation are unchanged.

We have $0<c\le n_p\le1$, $dx=\det D_p\,dy$, $dt=n_p\,d\sigma$.
The maps and inverses are bounded. On every slice the translation
in (1) preserves spatial norms, and $\xi_y=D_p^T\xi_x$ gives
$|j-l|\le C$ from input $l$ to output $j$ in either direction,
including the ball. This uses the annular supports for positive
indices and the upper support bound at zero. After decomposition
apply the output multiplier with its uniform $L^1$ kernel.
This transfers the $d_j^b$ and their tails for fixed $b$, including
the shifted weights $w_{k+j}$ since their ratios are bounded on
these index pairs. For the squared observations the factor is
$n_p^{-1}$ from chart to physical and $n_p$ in reverse, with
the corresponding interval lengths in the other variable.
In particular the time derivative is
$$
 \partial_\sigma U=C_p^T
   ((n_p\partial_t+(D_p\beta_p)\cdot\partial_x)q)(t,x).
                                                                    \tag{2}
$$
The inverse time derivative on physical fields uses
$n_p^{-1}(\partial_\sigma-\beta_p\cdot\partial_y)$.

Let $\varepsilon_r=\sqrt\Delta$ at a positive gap and $1$ at
equality. There are $c_*>0$, $C_*\ge1$ depending only on the
plane family and profiles such that for compatible traces with
$A_r(V),A_r(W)\le c_*\varepsilon_r$, L31 Lemmas 1 and 2 give
$$
 \sup_{|t'|\le1}A_r(S_p(t')V)\le C_* A_r(V),\qquad
 \sup_{|t'|\le1}\|S_p(t')V-S_p(t')W\|_2\le C_*\|V-W\|_2 .            \tag{3}
$$
Indeed use (1) on the same plane, reducing $c_*$ for the
chart map. Solutions have $Q\ge3Q_p/4$. Reduce $c_*$ also so
that adding any perturbation of this size to any allowed plane
stays uniformly timelike by Sobolev embedding. For (L35.1) take
$$
 C_*^2\max(A_r(E),A_r(E'))\le c_*\varepsilon_r.                    \tag{4}
$$
The factor $C_*^2$ pays for the original path, a launch from
one of its points and use of that launch as new data. No step
requires smallness at orders above $r$.

**Which energy is used.** The input (3) is the completed graph
comparison, with the original flux and mixed curls. On smooth
normalized graphs the available full frame bound is L13 Lemma 1,
$\|\mathbf D e\|_\infty\lesssim B^2$ where
$B^2=\sum_j\mu_j\|P_jq\|_\infty^2$, including the time derivative.
A multiplier estimate on $\,{}^{(e_0)}\pi=2\operatorname{sym}
\mathbf D(e_0)^\flat$ alone loses the antisymmetric derivative and
other columns. For example L16 eq:cur-codazzi requires
$\Theta(\partial_\beta,\mathbf D_\alpha e_c)-
\Theta(\partial_\alpha,\mathbf D_\beta e_c)$ for every column $c$.
The full bound integrates with cost $C\mathcal I$ on each half.
The proof below uses L31 directly and needs no frame estimate
on a path that fails to solve the graph equation.

## 2. Comparison at one target

For $b=r$ multiply L31 eq:lim-envelope with integer order two
by $\mu_j^{-2(r-1)}$. This gives
$$
 d_j^1(q;[-1,1])^2\lesssim
 \sum_{l\le j}2^{-2(j-l)} d_l^1(v_p)^2+
 \sum_{l>j}2^{-4(l-j)} d_l^1(v_p)^2 .                               \tag{5}
$$
The estimate passes first on each block by smooth completion.
Summing and applying (1) gives $\|U\|_{X_1([-1,1])}\lesssim\|E\|_{H^1}$
in physical unit time. This includes the ball and bounds
$\sup_\sigma\|\partial_y U\|_2$ without using a higher norm.

The solved equation of [L33](../tex/local.tex) Lemma 1 gives
$\partial_\sigma U=\mathcal F_p(U)=\mathsf A^i(p+U)\partial_i U$.
For $P=(v,w)$ in unit physical coordinates,
$$
 \mathsf A^i(P)=
 \begin{pmatrix}
 2v w_i/(1+|w|^2)&(Q(P)\delta_{ij}-w_iw_j)/(1+|w|^2)\\
 \delta^i_l&0
 \end{pmatrix}.
                                                                    \tag{6}
$$
Indeed $d\mathcal P_P=Q^{-1/2}H$,
$H^{00}=-(1+|w|^2)/Q$, $H^{0i}=vw_i/Q$ and
$H^{ij}=\delta_{ij}-w_iw_j/Q$. The two mixed terms coincide
by the three equations $\partial_\sigma w_l=\partial_l v$.
The identity is global in $C_\sigma L^2_y$ by (2) and L31.
The rational coefficients (6) extend smoothly to every bounded
state set with $|d\mathsf A_P|\lesssim|P|$ there. Thus a segment
estimate on those coefficients uses no timelike convexity claim.

Fix $\epsilon=\pm1$, $0\le d\le1/2$. For $0\le x'\le d$ use
$V(x')=S_p(\epsilon x')E$ as perturbation at $p'$.
The path $p'+V$ remains a gradient with the changed affine part.
Its defect in the signed solved equation is
$$
 f(x')=\partial_{x'} V-\epsilon\mathcal F_{p'}(V)
 =\epsilon\big(\mathsf A^i(p+V)-\mathsf A^i(p'+V)\big)\partial_i V,
 \qquad
 \sup_{x'}\|f(x')\|_2\lesssim |p-p'|\|E\|_{H^1}.                   \tag{7}
$$
All lower rows vanish. The first row uses (5) and (6).
Only the path has been changed. Each launch below solves
the original graph equation.

Set $Y(x')=S_{p'}(\epsilon(d-x'))V(x')$. If $x'+h\in[0,d]$,
the launch from $x'$ can be restarted at $x'+h$ by (3)–(4).
The two versions agree from there to $d$ by L33 Lemma 7 on
arbitrary physical cones. Indeed the slopes have local
$H^{5/3}$ bounds and the reference has the required local
weighted block supremum by $Z$ at equality, or by the power
gap otherwise. Compact multiplication follows from L33
eq:loc-product, with the constant part localized separately.
Both time origins use (1), and all differences of times here
are within one unit. This reasoning includes $h<0$.
Consequently (3) gives
$$
 \begin{aligned}
 \|Y(x'+h)-Y(x')\|_2
 &\le C_*\|V(x'+h)-S_{p'}(\epsilon h)V(x')\|_2\\
 &\le C_* |h|\|f(x')\|_2+o_{x'}(|h|).
 \end{aligned}                                                     \tag{8}
$$
Differentiate only the two time paths at the one face, using
their strong $L^2$ derivatives and one-sided limits when needed.
No derivative of the solution map in the initial data enters.
Thus $Y$ is continuous. Subtract
$C_*\int_0^{x'}\|f(y')\|_2\,dy'+\eta x'$ from
$\|Y(x')-Y(0)\|_2$, with $\eta>0$. Its upper right derivative
is strictly negative before $d$, so a positive final value is
impossible by taking a minimum. Let $\eta\downarrow0$.
Comparing the two traces at $p'$ once more by (3) proves
$$
 \|U(p',E')(\epsilon d)-U(p,E)(\epsilon d)\|_2
   \lesssim \|E'-E\|_2+d\,|p'-p|\,\|E\|_{H^1}.                     \tag{9}
$$
The constants are independent of the number of intermediate
times. Interchanging the inputs allows the minimum of the two
$H^1$ norms. A nonzero constant $p'-p$ itself has infinite
global $L^2$ cost. For $E=E'=0$ both sides of (9) vanish.

**Cutoff check.** One can also first smooth $V$ by $\mathsf S_j$
in physical space, reducing (4) by $\max(1,\|\chi\|_\infty)$.
This is ordinary spatial Fourier quantization with pointwise
products, and $\partial_{x'}$ commutes with the cutoff. Relative
to plane $p$, the extra residual apart from the sign is
$$
 [\mathsf S_j,\mathsf A^i(p+V)]\partial_iV+
 (\mathsf A^i(p+V)-\mathsf A^i(p+\mathsf S_j V))
                  \partial_i\mathsf S_j V .
$$
The plane term in (7) then uses $\mathsf S_j V$. For the first
term the difference of coefficients in the integral kernel is
controlled by a translate difference of $V$. For the second
use that the kernel integrates to one. At indices $k,l$ for
the increment and differentiated row, put the lower frequency
in $L^\infty$. With $e_*=\sup_{x'}\|V\|_{H^r}$,
$a_k=d_k^r(V;[0,d])$, the $L^\infty_{x'}L^2_y$ cost of both
terms is at most
$$
 \begin{aligned}
 &C(|p|+e_*)\sum_{k,l\ge0}
 \min(1,2^{k-j})\mu_{\min(k,l)}^{3/2}\mu_l^{1-r}\mu_k^{-r}a_ka_l\\
 &\quad\lesssim (|p|+e_*)2^{-(2r-5/2)j}\|(a_k)_k\|_2^2 .
 \end{aligned}                                                     \tag{10}
$$
The minimum follows by integrating $\min(1,\mu_k|y'|)$
against the absolute rescaled kernel. After removing
$\mu_k^{-(2r-5/2)}$ the frequency factors are
$2^{-(r-1)(l-k)}$ for $k\le l$ and
$2^{-(5/2-r)(k-l)}$ for $k>l$. Both kernels sum and
$5/6\le2r-5/2\le1$. This covers both signs of frequency,
comparable high inputs returning to the ball and separated
inputs. The last square sum is bounded by L31 and (1).
Thus (8) also works with this vanishing error, with constants
uniform for smooth approximants. A smoothed slope cannot simply
be substituted as an exact solution.

## 3. Strong convergence and short intervals on each plane

Let $(p^n,E^n)\to(p,E)$ in plane and $H^a$ trace, also in
$Z$ on perturbation differences at equality. Assume (4) for
the common family. We compare on $I=[-1/2,1/2]$. Inputs to
the charts have uniformly vanishing $H^a$ tails and, when
required, $Z$ tails by (1) and the input convergence.
Indeed a convergent sequence has uniform tails by comparison
with its limit and then truncation of a finite list.
The charts need not be the same.

For $b=r,a$ and an integer $m_0>b$, L31 eq:lim-envelope
and eq:lim-time on $[-1,1]$ give
$$
 \begin{aligned}
 d_j^b(q)^2&\lesssim_{m_0}
 \sum_l 2^{-2(m_0-b)(j-l)_+-2(1+b)(l-j)_+}d_l^b(v_p)^2,\\
 d_j^{b-1}(\partial_t q)&\lesssim_{m_0}
 \sum_l 2^{-(m_0+1-b)(j-l)_+-(b-1)(l-j)_+}d_l^b(q).
 \end{aligned}                                                     \tag{11}
$$
Spatial rows follow by Bernstein. The kernels are summable.
For $j\ge m$ split at $l=m/2$ to bound the first part by
a geometric tail and the other by the norm of the input tail.
At equality, for the first line multiply by $w_j^2$ and use
$w_j^2/w_l^2\le1+|j-l|$ before Young in $\ell^3$.
These arguments survive smooth completion by passage on
blocks, using convergent trace approximations and then the
first estimate for uniform tails in the second.
They also propagate any fixed higher order $b\ge r$ for which
the trace lies in $H^b$ while keeping the lower threshold.
Indeed multiply the first estimate at $r$ by
$\mu_j^{2(b-r)}$ and the second by $\mu_j^{b-r}$ with
$m_0>b$. This gives exactly (11) with the new exponents.

By (1)–(2) these are uniform tails of $U$ and
$\partial_{\sigma,y}U$ in the physical norms. Write brackets
for the difference between the $n$th solution and the limit.
The low physical blocks converge by (9), hence
$\|[U]\|_{X_a(I)}\to0$ and at equality $Z_I([U])\to0$.
Plancherel gives convergence in $C(I,H^a)$ and thus uniformly
in space. From (6),
$$
 \sup_I\|[\partial_\sigma U]\|_2\lesssim
 \sup_I\|\partial_y[U]\|_2+
 (|[p]|+\sup_I\|[U]\|_\infty)\sup_I\|\partial_yU(p,E)\|_2 .
$$
This gives the finite derivative blocks. With (11) it proves
convergence in $X_{b-1}(I)$ of every derivative, including
the time row. The unweighted conclusions so far need only a
uniform bound on $Z$ at equality, together with ordinary
$H^{5/3}$ convergence.

**Observation tails.** For $0<h\le1$ define
$$
 \ell(h)=1+\log_2(1/h),\qquad
 F_b(h)=
 \begin{cases}
 h^{1/3}/\ell(h)&b=5/3,\\
 h^{\theta_b},\quad\theta_b=\min(2b-3,1)&b>5/3 .
 \end{cases}
$$
We verify on the chart that for $b=r,a$
$$
 \lim_{m\to\infty}\ \sup_{n,K}
 \frac{\sum_{j\ge m}X_j(q^n,K)}{F_b(|K|)}=0 .                      \tag{12}
$$
Include the limiting graph in the supremum. Intervals are
closed, positive in length and of length at most one.
First take $K$ in one half, $h=|K|$. The estimates below use
[L31 §2.2 and §5](../tex/completion.tex) for smooth solutions
and pass to each completed graph by finite sums and then
monotone convergence. In each case the majorants involve
only continuous trace envelopes, or the convergent sequences
from (11). No common optical partition is used. Both half-wave
signs are included in L25 eq:cnt-block.

* For the lower strict order write $\theta=2r-3$,
  $C_j^2=\sum_l2^{-|j-l|/4}d_l^r(v_p)^2$,
  $z_j=w_j2^{-\Delta j}C_j$, $e=\|v_p\|_{H^r}$,
  $X=\mathcal I(q,K)$. L31 eq:lim-tail gives
$$
 h^{-\theta}\sum_{j\ge m}X_j(q,K)
 \lesssim \|C_{\ge m}\|_2^2+
 h^{(1-\theta)/3}(h^{-\theta}X)^{2/3}\|z_{\ge m}\|_6^2 .
                                                                    \tag{13}
$$
  Indeed $y^{-\theta}\log(1+y)$ is uniformly bounded.
  Since $\|z_{\ge m}\|_6^2\lesssim\Delta^{-1}\|C_{\ge m}\|_2^2$,
  the L34 size $e\le c\Delta^{3/4}$ gives a uniform constant
  times $\|C_{\ge m}\|_2^2$ in (13). Here L31 eq:lim-mass
  gives $h^{-\theta}X\lesssim e^2$ by $\Delta^{-3}e^4\lesssim1$,
  and $\Delta^{-1}e^{4/3}\lesssim1$. At $e\le c\sqrt\Delta$
  the tail still vanishes for each fixed gap, with constant
  $O(1+\Delta^{-1})$ since $h^{-\theta}X$ stays bounded.

* At $r=5/3$, $z_j=w_jC_j$ has uniformly small $\ell^6$
  tails by (11)'s weighted convolution argument applied to
  $C_j^2$. In the first term of (13) keep
  $\sum_{j\ge m}g(2^j h) C_j^2$ from L31 eq:lim-tail,
  $g(y)=y^{-1/3}\log(1+y)$. With $L_h=\log_2(1/h)$,
$$
 g(2^j h)\lesssim(1+|j-L_h|)2^{-|j-L_h|/3},\qquad
 \ell(h)/w_j^2\le1+|j-L_h|.
$$
  After multiplication by $\ell(h)$ this term is bounded
  by $C\sup_{j\ge m}z_j^2$. The second term has the bounded
  coefficient $\ell(h)h^{2/9}(h^{-1/3}X)^{2/3}$ by L31
  eq:lim-mass. This proves (12) with the logarithm.

* For $r<b=a<2$ put
  $B_l=\mu_l\sup\|P_l q\|_2+\sum_{\alpha=0}^3\sup\|P_l\partial_\alpha q\|_2$
  with suprema on $[-1,1]$ and set
  $C'_j=\mu_j^{b-1}\sum_l\min(1,2^{l-j})B_l$.
  The kernels on $\mu_l^{b-1}B_l$ are $2^{-(2-b)(j-l)}$
  for $l\le j$ and $2^{-(b-1)(l-j)}$ for $l>j$.
  Thus $C'$ has uniform $\ell^2$ tails by (11), and its
  norm costs at most $C(2-b)^{-1}\|v_p\|_{H^b}$.
  The L25 count on this very interval is
  $N_j\lesssim 1+(\mu_jh)^{1/3}$. In L31 eq:lim-block
  the product $\mu_j^{-(2r-3)}c_j(K)^2$ is bounded by
  $\mu_j^{-(2b-3)}(C'_j)^2$. For $j\ge1$, $y=\mu_jh$,
$$
 \frac{X_j(q,K)}{h^{2b-3}}
 \lesssim y^{-(2b-3)}(1+y^{1/3})\log(1+y)(C'_j)^2
 \lesssim (1+(b-5/3)^{-1})(C'_j)^2 .
$$
  For $y\le1$ use $\log(1+y)\le y$, and above one use the
  power $y^{-2(b-5/3)}$. The ball costs $Ch B_0^2$.
  This proof also works with a fixed smaller lower order
  under its own admissible threshold.

* For $b\ge2$, Bernstein gives
  $\sum_{j\ge m}X_j(q,K)\lesssim h\sum_{j\ge m}d_j^2(q)^2$
  where the superscript inside the parentheses denotes order
  two. Use (11) at order two.

For a crossing interval split at the launch face. Both terms
use $F_b(h_\pm)\le F_b(h)$. By (1) the physical tail starting
at $m$ is bounded by the chart tail starting at $m-C$ with
factor $C/n_p$, and $F_b(n_p h)\le F_b(h)$. In reverse,
$F_b(h/n_p)/F_b(h)$ is bounded for $0<h\le n_p$ by the lower
lapse bound. Thus the varying physical and chart intervals
cost uniform constants. For $K\subset I$ and fixed $m$,
Bernstein gives in physical space
$$
 \frac{\sum_{j<m}X_j([U],K)}{F_b(h)}
 \lesssim \frac{h}{F_b(h)}\,2^{4m}\sup_I\|[U]\|_2^2 .               \tag{14}
$$
Here $h/F_b(h)$ is bounded even at equality. The high outputs
of the difference cost at most twice the two tails. First
choose $m$ in (12) and then use (9) in (14). This proves
the unit perturbation version of (L35.2), uniformly for
arbitrarily short intervals, including the two time directions.
For $b<2$ the same finite-block bound on a single graph gives
little-oh relative to $F_b(h)$ as $h\downarrow0$, uniformly
on a convergent sequence.

## 4. Physical topology

Let $(\phi_0,\phi_1)\in H^s\times H^a$ with
$G=(\phi_1,\partial_z\phi_0)$, $A_r(G)\le M$ and $Q(G)\ge q_0>0$.
Use convergence in these two Sobolev spaces and at equality
also $Z([G])\to0$. The timelike condition is open since
$r>3/2$. Fix a neighborhood with bounds $M+1,q_0/2$ and the
corresponding compact plane family. For a common dyadic
$R=2^{-k}\le1/2$ take the L34 construction with strict room
in (4) and L34 eq:asm-small. It suffices to require
$$
 C_0(M+2)R^\rho\le c_0
 \begin{cases}\Delta^{3/4}&\Delta>0,\\1&\Delta=0.\end{cases}       \tag{15}
$$
Here $C_0$ includes L34 Lemma 2 and both slice maps and
$c_0$ is sufficiently small for (4) and L31. It is independent
of $a$ above $r$, the height ball, data cutoffs and cells.
Use $J=\tau_c+[-R/2,R/2]$. All initial data here are at
$\tau_c$. Each solution retains at least three quarters
of its own initial lower margin by L34.

For $z_i=Ri$, $i\in\mathbb Z^3$, let $p_i=G(z_i)$ and
$E_i$ be the compatible perturbation in L34 eq:asm-height.
They are linear in the data. Use $U_i=U(p_i,E_i)$,
$\sigma=(\tau-\tau_c)/R$, $y=z/R-i$ and write
$$
 \mathcal T_R^D W=\sum_{i\in D}\zeta(y)W_i(\sigma,y)
$$
with the partition of L34 §5. For the full lattice, denoted
by no superscript, agreement on the cutoff supports yields
$$
 P=\mathcal T_R(p+U),\qquad
 \partial_XP=R^{-1}\mathcal T_R(\partial_{\sigma,y}U).
                                                                    \tag{16}
$$
Use the second sum for derivative tails. Differentiating a
partial sum introduces uncancelled partition derivatives.

For $D=\{i:|i|>A\}$ set
$$
 \begin{aligned}
 L_b(D)^2&=\sum_{i\in D}(|p_i|^2+\|E_i\|_{H^b}^2),\\
 B_k(D)&=w_k\|(p_i)_{i\in D}\|_2+
  \left\|\left(w_{k+l}
     \Big(\sum_{i\in D}d_l^{5/3}(E_i)^2\Big)^{1/2}\right)_l\right\|_6,\\
 T_6(D)&=\sum_{i\in D} Z(E_i)^6 .
 \end{aligned}
$$
Only at equality use the last two quantities. L34 Lemma 2
implies that all tend to zero uniformly along the convergent
data sequence at fixed $R$. Apply the bounds to differences
for all sufficiently late terms, then to tails of a fixed
finite list by dominated convergence. Keep the cell square
sum inside the sixth power frequency norm. L34 eq:asm-tail,
eq:asm-z, eq:asm-interval and eq:asm-logcell give
$$
 \begin{aligned}
 \|\mathcal T_R^D(p+U)\|_{X_b(J)}
 +R^{-1}\|\mathcal T_R^D(\partial_{\sigma,y} U)\|_{X_{b-1}(J)}
 &\lesssim_b R^{3/2-b} L_b(D),\\
 Z_J(\mathcal T_R^D(p+U))&\lesssim R^{-1/6}B_k(D)
                                      &&(r=5/3),\\
 \sup_{K\subseteq J}\frac{\mathcal I(\mathcal T_R^D(p+U),K)}
                             {F_b(|K|)}
 &\lesssim_b
 \begin{cases}
 R^{-\theta_b} L_b(D)^2&b>5/3,\\
 R^{-1/3}\big(B_k(D)^2+(1+k)T_6(D)\big)&b=5/3 .
 \end{cases}
 \end{aligned}                                                       \tag{17}
$$
For the strict bound use $H_*=|K|/R$, $h_i=n_{p_i}H_*$
in L31 eq:lim-mass at the lower order with (15), or Lemma 3
at the higher order. The factor $n_{p_i}^{-1}$ stays inside
the cell sum. At equality divide L34 eq:asm-logcell by
$(R H_*)^{1/3}/(1+k+\log_2(1/H_*))$ and use
$H_*^{2/3}(1+k+\log_2(1/H_*))\lesssim1+k$.
No smallness of the higher trace is needed.

Now take the finite complement $D'$. Its inputs converge
by L34 Lemma 2 on differences. Apply §3 in each cell.
For energy and weighted sums use L34 eq:asm-out on this
finite list with the corresponding orders, and
$w_{k+l}\le w_k w_l$ at fixed $R$. For observations
the same equation with exponent $1/2$ yields
$$
 \mathcal I(\mathcal T_R^{D'}([p]+[U]),K)
 \lesssim H_*\sum_{i\in D'}|[p_i]|^2+
    \sum_{i\in D'} \mathcal I([U_i],(K-\tau_c)/R).
                                                                    \tag{18}
$$
The quotient $F_b(H_*)/F_b(RH_*)$ is $R^{-\theta_b}$ in
the strict case and at most $R^{-1/3}(1+k)$ at equality.
Thus the normalized (18) tends uniformly to zero. On the
omitted cells use (17) separately on the two members of
the difference. This proves for $b=r,a$
$$
 \begin{aligned}
 &\|[P]\|_{X_b(J)}+\|\partial_X[P]\|_{X_{b-1}(J)}
    +\mathbf1_{\Delta=0} Z_J([P])\longrightarrow0,\\
 &\sup_{K\subseteq J,\ |K|>0}
      \mathcal I([P],K)/F_b(|K|)\longrightarrow0 .
 \end{aligned}                                                       \tag{19}
$$
Only closed intervals enter. At equality the weighted assertion
gives time continuity in $Z$ by block truncation for each single
graph as well. For the height use L34 eq:asm-primitive on
differences,
$$
 \sup_J\|P_0[\phi]\|_2\le \|P_0[\phi_0]\|_2+
                    (R/2)\sup_J\|P_0[P_{\rm t}]\|_2,\qquad
 \mu_j\|P_j[\phi]\|_2\le2\|P_j[P_{\rm sp}]\|_2\quad(j\ge1).
$$
This gives $X_s(J)$ convergence of the height, and convergence
in $C H^s\cap C^1 H^a$ for $\phi$, $C H^a\cap C^1 H^{a-1}$
for $P$. The initial ball is essential. For
$\phi_0(z)=L^{-3/2}\psi(z/L)$ with nonzero compact smooth
$\psi$ and $\phi_1=0$, all fixed slope norms including $Z$
tend to zero as $L\to\infty$, whereas
$\|P_0\phi_0\|_2\to\|\psi\|_2$. At equality, mere ordinary
convergence with bounded $Z(G)$ still gives all these Sobolev
and unweighted $X_b$ conclusions. Indeed the limit has finite
$Z$ by passage on finite sums, (15) can use the common bound,
and the first line of (17) and §3 use only ordinary convergence.

**Moving time centers.** The normalized high output tails
of $P$ vanish uniformly on a convergent family. For (17) the
full estimate already suffices outside a finite list. On that
list at output $j\ge m$ use L34 eq:asm-out with $b=1/2$.
For input $l<(m-k)/2$ the factor
$2^{-(m_0-1/2)(j-k-l)}$ gives a vanishing convolution tail.
For larger $l$ use (12) in physical cell coordinates, then
the full summable kernel. The constant input uses $l=0$.
Thus (14) works with physical blocks after projection of the
sum. This also proves the uniform little-oh assertion there
for $b<2$. If a center time varies, first pull all fields to
relative time as in (1) and (16). Translating a fixed limiting
graph is strongly continuous in the norms of (19) on common
subslabs by these tails and $C L^2$ on the finitely many
blocks, also for derivatives in the first line. Spatial
translations and bounded linear slice maps tending to the
identity act strongly on a compact $L^2$ range, by density
of compact smooth functions and the slice Jacobian bounds.
Together with (1)–(2) and the interval ratios this also
justifies such changes of chart on any common domain of
the time maps. For finitely many successive time slabs use
the sum of the squared block suprema or the sixth powers at
equality. An observation interval splits at the faces with
each $F_b$ bounded by that of the full interval for lengths
at most one. On longer compact intervals one may restrict the
normalized supremum to lengths at most one and sum unnormalized
observations on the finitely many pieces.

## 5. Exact tests

**Endpoint convergence and sharp time factors.** Let
$5/3\le b<2$, $\lambda=2^j$, $j\to\infty$. At $p=0$ use
zero height and
$$
 \phi_1(z)=\delta_j\lambda^{3/2-b}\psi(\lambda z),\qquad
 \delta_j=\delta/w_j\ (b=5/3),\qquad \delta_j=\delta\ (b>5/3).
                                                                    \tag{20}
$$
Choose an even nonnegative smooth Fourier transform supported
near two antipodal unit vectors, nonzero and supported where
$\chi(\xi)-\chi(2\xi)\ge1/2$. Thus $\psi$ is real Schwartz
and $P_j\phi_1(0)\gtrsim\delta_j\lambda^{3/2-b}$. The
$H^b$ size is comparable to $\delta_j$ and at equality
$Z(G)\simeq\delta$. A fixed sufficiently small $\delta>0$
meets the lower threshold for order $b$ and gives $Q\ge1/2$.
Use L31 from this smooth trace. L33 Lemma 7 identifies its
exact solution with L34 on a common physical slab.
By (11) and Bernstein,
$\|P_j\partial_\tau P\|_{L^\infty_{\tau,z}}\lesssim_b
\delta_j\lambda^{5/2-b}$. Take $h=c_b/\lambda$ with $c_b>0$
fixed sufficiently small. The projected velocity at zero
keeps at least half its initial size on $[0,h]$. Thus
$$
 \mathcal I(P,[0,h])\gtrsim_b h\lambda\delta_j^2\lambda^{3-2b}
                     \simeq_b\delta^2 F_b(h).                     \tag{21}
$$
At $b=5/3$ the data converge ordinarily to zero while
$Z_J(P)\gtrsim\delta$ already on the trace and (21) disproves
(L35.2) under that weaker convergence. At a strict $b<2$
these are tests on bounded order $b$ balls. If $b=r<a$
they test just the lower order estimate. At $b\ge2$ a
single nonzero smooth velocity yields mass at least $c h$
for small $h$ by continuity of a nonzero projected value.
Thus no uniform little-oh holds on the corresponding bounded
balls. For a proposed strictly smaller time factor along
$h=c_b2^{-j}$, one can also multiply $\delta_j$ in (20) by
the square root of the ratio of the proposed factor to
$F_b(h)$ whenever this ratio tends to zero. These data
converge in the stated input topology at order $b$ but
still defeat convergence with that smaller divisor.

**A plane term of order one.** Fix $0<c<1/2$ in a family
containing $p_c=(0,c,0,0)$ and $p_{c'}$ for $c'=c+\lambda^{-1}$
and all large $j$. Put
$$
 v_c=(1+c^2)^{-1/2},\qquad
 f_j(\theta)=\delta_j\lambda^{-a-1}\sin(\lambda\theta),\qquad
 \Phi_c(\sigma,y)=cy_1+f_j(y_1-v_c\sigma),
                                                                    \tag{22}
$$
where $\delta_j=\delta$ for $a>5/3$ and $\delta/w_j$ otherwise.
Both graphs in (22) are exact. In fact with
$\xi=(-v_c,1,0,0)$, $\alpha=m^{-1}(\xi,\xi)=c^2/(1+c^2)$
and $h_j=f_j'(\theta)$, the full slope is $P=p_c+h_j\xi$.
Then
$$
 Q(P)=(1+c^2)(1+c h_j/(1+c^2))^2,\qquad
 Q(P)H(\xi,\xi)=Q(P)\alpha-(c+\alpha h_j)^2=0.
$$
The margin is uniform for small $\delta$. The Hessian is
$f_j''\xi\otimes\xi$ so the graph equation holds. These
identities apply also with $c'$.

Let $\eta$ be smooth, compactly supported in $B_3$, equal
to one on $B_2$, $0\le\eta\le1$. Take perturbation data
$$
 E_c=(-v_c\eta f_j'(y_1),\ \partial_y(\eta f_j(y_1)))
$$
and analogously at $c'$. For every fixed $0\le b\le a$,
$$
 \|E_c\|_{H^b}\lesssim_b\delta_j\lambda^{b-a},\qquad
 \|E_{c'}-E_c\|_2\lesssim\delta_j\lambda^{-a-1}.
                                                                    \tag{23}
$$
Indeed the spatial row is independent of $c$. The $L^2$
bound on each component of $E_c$ costs $C\delta_j\lambda^{-a}$,
and $m_0>a$ derivatives add at most $C_{m_0}\lambda^{m_0}$.
On outputs $l\le j$ use the first bound, and above $j$
invert the derivatives on the annulus. For $b>0$ both kernels
are geometric after weighting, including the ratio $w_l/w_j$
at equality. This gives $Z(E_c)\lesssim\delta$ there. The
velocity difference has the additional factor $O(1/\lambda)$
in all these estimates. Choose $\delta$ small to satisfy
(4), with room independent of $j$.

L33 Lemma 7 identifies the constructed solution with (22)
on $B_{2-|\sigma|}$ for $|\sigma|\le1/2$. The wave itself
is locally smooth with the displayed margin and all needed
local bounds for each fixed $j$. Fix $0<d\le1/2$ and either
time sign. On $B_1$ the first spatial row of the perturbation
difference at $\epsilon d$ equals
$$
 \delta_j\lambda^{-a}
 \big(\cos(\lambda(y_1-\epsilon d v_{c'}))
           -\cos(\lambda(y_1-\epsilon d v_c))\big).
                                                                    \tag{24}
$$
The phase difference tends up to sign to
$d\,(-c)(1+c^2)^{-3/2}$, nonzero and of modulus below $\pi$.
The squared sine at frequency $\lambda$ integrates to a
positive constant in the limit on $B_1$, uniformly in its
phase, by integrating in $y_1$ first. The resulting $L^2$
lower bound is $\gtrsim_c d\,\delta_j\lambda^{-a}$ for
large $j$. Consequently (9) fails if $H^1$ is replaced by
$H^b$ for any $b<1$, using also $\|E_c\|_{H^b}\le\|E_c\|_2$
for negative $b$. The same failure holds with identical
perturbation traces on both planes. Indeed at plane $p_{c'}$
replace $E_{c'}$ by $E_c$ using (3) and (23). The change
is negligible at fixed $d$. This test also detects the
linear time factor in the plane term by taking arbitrarily
small fixed $d$ before $j\to\infty$.

**Nonuniform continuity for physical data.** For every fixed
$a\ge5/3$, use on the original slice the compact data
$$
 (\phi_{0,c},\phi_{1,c})=
 \big(\eta(z)(c z_1+f_j(z_1)),\ -v_c\eta(z)f_j'(z_1)\big)
                                                                    \tag{25}
$$
and the analogous pair at $c'$. The full slope has
$Q\ge1-|\phi_{1,c}|^2\ge1/2$. The data are smooth, uniformly
bounded in the stated order $a+1,a$ topology by $C_a(c+\delta)$
for all large $j$, and their distance is $O_a((1+\delta)/\lambda)$
by (23) and the smooth compact affine part. This includes $Z$
on the slopes at equality. Thus one can work in arbitrarily
small balls about zero by choosing $c,\delta>0$ first.

Use the common L34 slab for this bounded family. For each
fixed $0<d\le R/2$, either sign, L33 Lemma 7 again identifies
the solutions on $B_{2-d}$. The first spatial row of the full
difference there is $c'-c$ plus (24). The physical $P_j$
annihilates the constant and is the identity on the two
frequencies $\pm\lambda(1,0,0)$ since
$\chi(\pm(1,0,0))-\chi(\pm(2,0,0))=1$. On $B_1$ replacing
the full difference by this global trigonometric expression
in the projection incurs at most $C_m\lambda^{-m}$ for every
$m$. Indeed the error is supported outside $B_{2-d}$,
bounded uniformly by the L34 solution bounds and (22),
and the projection kernel has Schwartz decay beyond distance
$1-d\ge1/2$. Taking $m>a+1$ gives
$$
 \mu_j^a\|P_j[P](\epsilon d)\|_2\gtrsim_c d\,\delta_j .
                                                                    \tag{26}
$$
At $a>5/3$ this precludes uniform continuity to the physical
state at time $\epsilon d$ in $H^{a+1}\times H^a$ and to
$X_a$ of the slope. At $a=5/3$ multiply (26) by $w_j$ to
exclude uniform continuity to the weighted state and $Z_J$.
These are two sequences with vanishing mutual distance and
a positive separation in the indicated outputs. They do not
contradict continuity at each datum. The equality test (21)
concerns a different, weaker input topology.

## Scope and first unsupported estimate

All comparison and summation constants hold for smooth
approximants with the common thresholds. The truncation
indices for convergence can depend on the convergent sequence.
The same methods cover translations on compact subintervals
once there are finitely many common restarts. The comparison
of unequal data on arbitrary physical balls and the continuation
argument require the other part of L35.

At unweighted equality the first unavailable bound for this
route, on small exact perturbations with a common lifespan, is
$$
 \mathcal I(q,K)\ \stackrel{?}{\lesssim}\
      |K|^{1/3}\|q(0)\|_{H^{5/3}}^2
$$
without any weighted trace hypothesis. In (13) the excess
still costs $\|(w_j C_j)_{j\ge m}\|_6^2$ at equality.
Uniform boundedness of that norm alone does not give small
tails. Test (21) refutes the sharp logarithmic continuity
under ordinary convergence, leaving this unweighted power
question open.

## Inputs and checks

All inputs are local. L10–11 served as leads only. The signed
time step, cutoff sum, moving charts, exact tilted test and
escaping annulus above are internal checks. Independent
review of this calculation is pending.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L35.md) | (L35.1)–(L35.2) | F004FA6B44B4 |
| [Conventions](../notes/notation.md) | Plane chart, frame and spatial blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | eq:frame-symbols, Lemma 1, eq:frame-main | B24472725A08 |
| [L16](../tex/current.tex) | Lemma 2, eq:cur-codazzi | 726E074326D3 |
| [L25](../tex/counting.tex) | Lemmas 1–3, eq:cnt-opt, eq:cnt-block | 4B6C648D4DDB |
| [L29](../tex/comparison.tex) | Lemmas 1 and 3, eq:cmp-energy, eq:cmp-tail as used by L31 | 55FF8359763C |
| [L31](../tex/completion.tex) | Lemmas 1–3, eq:lim-envelope, eq:lim-time, eq:lim-tail, eq:lim-block, eq:lim-top, eq:lim-pulse | 7E3A111AEA50 |
| [L33](../tex/local.tex) | Lemmas 1, 4 and 7, eq:loc-solved, eq:loc-product, eq:loc-step | 3336B178A42D |
| [L34](../tex/assembly.tex) | Lemmas 1–4, eq:asm-height, eq:asm-small, eq:asm-out, eq:asm-tail, eq:asm-primitive, eq:asm-z, eq:asm-interval, eq:asm-logcell | A0A8C1491A0F |
| [Construction verdict](L34-04-result.md) | (1)–(4), next comparison | 36FEE1B06EA5 |
| [Earlier plane test](L10-01-flow.md) | (F6), (F11)–(F14) | 03AA9362976A |
| [Patching](L11-01-patching.md) | (6), (8)–(13), continuity and restart | D675474C02A5 |
| [Alternative](L11-02-comparison.md) | (6)–(10) | 8E6D82704A7C |
| [Audit](L11-03-audit.md) | (R5)–(R9), compact intervals, high input | 0703A29D550A |
