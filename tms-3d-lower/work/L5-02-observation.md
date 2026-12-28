# L5-02 · Comparison waves at the observation times

24 December 2026 · [Card](L5.md) · [Conventions](../notes/notation.md)
· Independent calculation for review

## Conditional result

Assume (L5.1). Then (L5.2) holds for every pair of the five rows
at equal sign, and (L5.3) holds for every Lebesgue measurable
$I'\subseteq I$. Both powers in (L5.3), including the logarithm,
are sharp uniformly over this class, already on intervals on a
plane. Time decay for a cross-sign product fails. We also give a
version for observations distributed over many short intervals.

Use the original graph slices in $y=C_pX$, renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$. On the given
smooth exact minimal graph let $q=dF\in C(J,H^\infty)$,
$2/3\le\gamma\le3/4$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
In particular $Q(p+C_p^Tq)\ge Q_p/2$ for small $\varepsilon$ by
$\|q\|_\infty\lesssim E$. Use closed $I\subseteq J$,
$0<d_I=|I|\le|J|\le1$, dyadic $\lambda\ge2$, $1\le M=\mu_k\le\lambda$,
and the [L4 hypotheses](L4-04-result.md)
$$
 \begin{aligned}
 A&=\Lambda_k=\sum_{l\ge0}\min(M,\mu_l)\|P_lq(t)\|_\infty,\qquad
 \mathcal J=\int_I A^2/M\,dt,\qquad D=\sqrt{Md_I\mathcal J},\\
 P_M&=1+Md_I,\qquad MP_M\le C_0\lambda,\qquad
 D,\ (\lambda/M)\mathcal J\le\eta_0 .
 \end{aligned}                                                    \tag{O1}
$$
The aperture and transverse radius for the interval are
$\min(1,(\lambda d_I)^{-1/2})$ and
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim_{C_0} M^{-1}$.
All constants and smallness thresholds allow dependence on the plane
bounds, $C_0$, fixed cutoffs and annuli, and the constant in (L5.1).
They are uniform over (O1), $\gamma$, both faces, signs, times,
truncations, higher norms, cap sizes and observations. In particular
there is no upper bound on $\lambda/M$ or lower bound on $\lambda d_I$.

Take $a=\mathsf S_k F$, $v=da$, $h=F-a$. On $\mathbf g_v$ use the
future $u$ of [L3-04](L3-04-result.md) from
$u(t_*,x,\omega)=x\cdot\omega$, $V=L'_v=H_vdu$,
$b_v^{-1}=-T_v(u)$, $L_v=b_vV=T_v+N_v$,
$c=(\ell+v)(V)$ and $\widetilde u=u+hc$. Use one interior $t_*$
with $d_I A(t_*)^2\le2M\mathcal J$ throughout $I$, including the
gaps in observations. The norms use positive components and $dt,dx$.
The exact volume is $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
The adjoints below use coordinate Lebesgue measure in space. Neither
the Fourier representation nor its adjoint uses a characteristic
flux, a restriction of a second field to a sheet, or nullness of
$H_q d\widetilde u$.

## Mixed Hölder and a single cap

Use a real smooth radial $\vartheta$ as in [L4.B](L4.md), compactly
supported away from zero and one on $[b_0,b_1]$, $0<b_0<b_1$.
Write $\xi=\epsilon\rho\omega$, $\epsilon=\pm1$, $\rho=\lambda r>0$,
$d\xi=\rho^2d\rho\,d\omega=\lambda^3 r^2dr\,d\omega$ and
$\Phi_\epsilon=\epsilon\lambda r\widetilde u(t,x,\omega)$.
With $K_*=A(t_*)+M\mathcal J$, [L3-04, (1), (4), (7), (10)](L3-04-result.md)
give $|du|+|c|\lesssim1$ and
$$
 |d\widetilde u-du|=|c\,dh+h\,dc|
 \lesssim A/M+A(A+K_*)/M^2\lesssim E .
$$
Here $A/M\lesssim E$ and $(A+K_*)/M\lesssim E+\mathcal J$.
No smallness of $\lambda h$ follows or is needed.

Differentiate first. For $i=0,\ldots,4$ write
$$
 R_{\epsilon,i}(t)f_\epsilon(x)
 =(2\pi)^{-3/2}\int e^{\mathrm i\Phi_\epsilon}
       \vartheta(r) B_{\epsilon,i}(t,x,r,\omega) f_\epsilon(\xi)\,d\xi,
 \qquad B_\epsilon=(1,\mathrm i\epsilon r\,d_{t,x}\widetilde u).
                                                               \tag{O2}
$$
The time row of $R_\epsilon$ has the factor $-\mathrm i$ relative
to the time row of $\mathcal B_t$ in [L4-02, (B4)–(B5)](L4-02-error.md).
Setting the other input to zero and projecting a row in that bound
gives $\|R_{\epsilon,i}(t)\|_{L^2_\xi\to L^2_x}\lesssim1$.
All outputs in (O2) are continuous in $(t,x)$ by compact frequency
support, local smoothness through the faces and domination by an
integrable function of frequency.

For one row $\mathcal T$ allow first a restriction to any input cap
of aperture $0<\theta\le1$ in $\omega$, acting by multiplication on
$f_\epsilon$ before $R_{\epsilon,i}$. Include the whole sphere by
using $\theta=1$ in all upper bounds. The $L^2_x$ bound persists.
The frequency volume is $O(\lambda^3\theta^2)$ since the cap area
is $2\pi(1-\cos\theta)$ and the radial integral costs $O(\lambda^3)$.
For unit input,
$$
 \|\mathcal T(t)f_\epsilon\|_\infty\lesssim\lambda^{3/2}\theta,
 \qquad
 \|\mathcal T(t)f_\epsilon\|_6
 \le\|\mathcal T(t)f_\epsilon\|_2^{1/3}
      \|\mathcal T(t)f_\epsilon\|_\infty^{2/3}
 \lesssim\lambda\theta^{2/3}.
                                                               \tag{O3}
$$
Thus on $I'$ of measure $d$ mixed Hölder costs
$\lambda^{3/2}\theta\sqrt d$ and $\lambda\theta^{2/3}d^{1/3}$.
This suffices for $\lambda d\theta^2\le1$. On the whole sphere
the first unsupported improvement from just these bounds would be
$\sqrt{\lambda d}\lesssim\sqrt{\log(1+\lambda d)}$ for unbounded
$\lambda d$. A triangle inequality on $O(\theta^{-2})$ caps costs
$O(\theta^{-1})$ on their $\ell^2$ input norm and exhausts the
pointwise gain. Input orthogonality alone gives no square function
inequality into the spatial supremum.

## Equal signs and the angular sum

Let $Z=(t,x)$, $Z'=(s,y)$, $S_0=|t-s|+|x-y|$,
$\delta u=\widetilde u(Z,\omega)-\widetilde u(Z',\omega)$.
For two rows $i,k$ the kernel of
$R_{\epsilon,i}(t)R_{\epsilon,k}(s)^*$ relative to $dy$ is
$$
 \frac{\lambda^3}{(2\pi)^3}
 \int_{\mathbb S^2}\int_0^\infty e^{\mathrm i\epsilon\lambda r\delta u}
  \vartheta(r)^2 r^2 B_{\epsilon,i}(Z,r,\omega)
       \overline{B_{\epsilon,k}(Z',r,\omega)}\,dr\,d\omega .
                                                               \tag{O4}
$$
Compactly supported bounded spatial tests justify Fubini. In the
cap variant integrate over just that cap. At fixed angle the radial
amplitude is a bounded coefficient times
$\vartheta(r)^2 r^{2+\mathbf1_{i>0}+\mathbf1_{k>0}}$.
Its first two derivatives have bounded integrals, including the
case of two time rows. Integrating twice in $r$ for
$\lambda|\delta u|\ge1$ and using absolute values otherwise bounds
the inner integral by $C_\vartheta(1+\lambda|\delta u|)^{-2}$.

For $S_0>0$ the angular input from (L5.1) is precisely
$|\{|\delta u|\le2^l/\lambda\}|\lesssim\min(1,2^l/(\lambda S_0))$
for $l\ge0$. Use the first such sublevel and then successive
differences, bounding each by its outer sublevel. The angular sum
is at most
$$
 C\sum_{l\ge0}2^{-2l}
       \min\big(\theta^2,2^l/(\lambda S_0)\big)
 \lesssim \min\big(\theta^2,(1+\lambda S_0)^{-1}\big).
                                                               \tag{O5}
$$
Indeed one may sum separately using either term. For $\lambda S_0\le1$
including the diagonal just use the cap area. One radial integration
alone would leave a logarithm in this absolute shell sum for the
whole sphere. Equations (O4)–(O5) prove (L5.2), with the stronger
minimum for the restricted kernel. Exchanging both points and rows
conjugates the kernel.

For disjoint input caps, the product with the adjoint has only
equal-cap terms. For a partition with $\sum_\kappa|\chi_\kappa|^2=1$
the products with both inputs multiplied by $\chi_\kappa$ sum to
(O4) inside the angular integral. Even on taking absolute values
after radial integration the squared cutoffs sum to one.
Different angular multipliers pair on their overlap, with the
product of the first and the conjugate of the second. There is no
loss in the number of caps in (O5) for the entire sphere. For the
two signs the input Hilbert space is an orthogonal direct sum,
$\|f\|_2^2=\sum_\epsilon\|f_\epsilon\|_{L^2_\xi}^2$. Its row
product with the adjoint also pairs only equal signs.

## Distribution of observations

For this section allow a finite positive Borel measure $\sigma$ on
$I$ **only for observation**, keeping (O1) in $dt$. Set
$$
 d_\sigma=\sigma(I),\qquad
 m_\lambda=\sup_{a_0\in\mathbb R}
       \sigma(I\cap[a_0,a_0+\lambda^{-1}]),\qquad
 k_\lambda(t,s)=(1+\lambda|t-s|)^{-1}.
$$
The case $m_\lambda=0$ is immediate by a finite cover. Otherwise,
with $\mathcal T$ as in (O3), the time norm outermost, we claim
$$
 \begin{aligned}
 \|\mathcal T f_\epsilon\|_{L^2(\sigma)L^\infty_x}
  &\lesssim\lambda^{3/2}
    \big(m_\lambda\log(1+\theta^2d_\sigma/m_\lambda)\big)^{1/2}
       \|f_\epsilon\|_2,\\
 \|\mathcal T f_\epsilon\|_{L^3(\sigma)L^6_x}
  &\lesssim\lambda\min(m_\lambda,\theta^2 d_\sigma)^{1/3}
       \|f_\epsilon\|_2 .
 \end{aligned}                                                     \tag{O6}
$$
For any measurable $E_0\subseteq I$, $0<z<1$, an interval of
length $2/(\lambda z)$ is covered by at most $3/z$ closed intervals
of length $\lambda^{-1}$. Hence
$$
 \sigma\{s\in E_0:k_\lambda(t,s)>z\}
      \le\min\big(\sigma(E_0),3m_\lambda/z\big).
$$
This includes atoms, even at $s=t$. It gives
$$
 \begin{aligned}
 \sup_t\int_I\min(\theta^2,k_\lambda(t,s))\,d\sigma(s)
 &\lesssim m_\lambda\log(1+\theta^2 d_\sigma/m_\lambda),\\
 \sup_t\int_{E_0} k_\lambda(t,s)^{2/3}\,d\sigma(s)
 &\lesssim m_\lambda^{2/3}\sigma(E_0)^{1/3}.
 \end{aligned}                                                     \tag{O7}
$$
Integrate the level bound up to $\theta^2$ for the first estimate,
splitting at $m_\lambda/d_\sigma$ if smaller. For the second integrate
against $\tfrac23 z^{-1/3}dz$ up to one, splitting at
$m_\lambda/\sigma(E_0)$ if smaller, with empty mass immediate.

### Norming the spatial supremum

Take a measurable selection $X(t)$ from finitely many fixed points
in $\mathbb R^3$. For $g_0\in L^2(\sigma)$, (O2), Cauchy–Schwarz
in $\xi$ and expansion of the squared adjoint norm along $X$ give
$$
 \begin{aligned}
 \left|\int_I\mathcal T(t)f_\epsilon(X(t))\overline{g_0(t)}
                   \,d\sigma(t)\right|^2
 &\lesssim\lambda^3\|f_\epsilon\|_2^2
  \iint_{I^2}\min(\theta^2,k_\lambda(t,s))|g_0(s)g_0(t)|
                              \,d\sigma(s)d\sigma(t).
 \end{aligned}
$$
This uses (O4)–(O5) at the two points. The absolute Fubini bound
before kernel decay uses $g_0\in L^1(\sigma)$ and the finite
annulus. Bound the product by the mean of its squares, then use
symmetry and (O7). Testing with the sampled output itself proves
the first estimate of (O6) along $X$. Enumerate the rational points
of $\mathbb R^3$ and choose the least maximizer of the output
modulus among the first $n$ at each time. The choice is measurable
by continuity. These maxima increase to the essential spatial
supremum by spatial continuity. Monotone convergence proves the
claimed order of the norms. No speed bound is imposed on $X$.

### The finite spatial exponent

At every pair of times $\mathcal P=\mathcal T(t)\mathcal T(s)^*$
has $L^2\to L^2$ norm at most $C$ and $L^1\to L^\infty$ norm at
most $C\lambda^3 k_\lambda(t,s)$ by (O4)–(O5). In particular
$$
 \|\mathcal P\|_{L^{6/5}_x\to L^6_x}
       \lesssim\lambda^2 k_\lambda(t,s)^{2/3}.
                                                               \tag{O8}
$$
Here is an elementary interpolation check. Take two simple
finite-support tests $F_1,F_2$ of $L^{6/5}$ norm one. For their
levels $2^j\le|F_1|<2^{j+1}$ and $2^l\le|F_2|<2^{l+1}$ let
$a_j,b_l$ be the respective volumes times $2^{6j/5},2^{6l/5}$.
Both sums are at most one. For $n=j+l$ the contribution of this
pair to $|\langle\mathcal P F_1,F_2\rangle|$ is bounded by
$$
 C\min\big(\lambda^3 k_\lambda(t,s)2^{-n/5}a_j b_l,\,
                    2^{2n/5}(a_j b_l)^{1/2}\big).
$$
At fixed $n$, both $\sum_j a_j b_{n-j}$ and
$\sum_j\sqrt{a_j b_{n-j}}$ are at most one. Summing in $n$ on
either side of $2^{3n/5}=\lambda^3 k_\lambda(t,s)$ costs at most
$C(\lambda^3 k_\lambda(t,s))^{2/3}$ by geometric series. Duality
and density give (O8). This also gives the usual bound
$C\lambda^{4/3}|t-s|^{-2/3}$ off the diagonal.

For simple time tests $G$ with simple bounded compactly supported
spatial values put $g_1(t)=\|G(t)\|_{6/5}$. Fubini and (O8) give
$$
 \left\|\int_I\mathcal T(s)^*G(s)\,d\sigma(s)\right\|_2^2
 \lesssim\lambda^2
   \iint_{I^2} k_\lambda(t,s)^{2/3}g_1(t)g_1(s)\,d\sigma(t)d\sigma(s).
$$
Write $E_j=\{2^j\le g_1<2^{j+1}\}$ and
$a'_j=2^{3j/2}\sigma(E_j)$. By symmetry and (O7) the double integral
is bounded by
$$
 \begin{aligned}
 C m_\lambda^{2/3}\sum_{j\ge l}2^{j+l}\sigma(E_j)\sigma(E_l)^{1/3}
 &=C m_\lambda^{2/3}\sum_{j\ge l}2^{-(j-l)/2}a'_j(a'_l)^{1/3}\\
 &\lesssim m_\lambda^{2/3}\|g_1\|_{L^{3/2}(\sigma)}^2 .
 \end{aligned}
$$
Use $\sup_l a'_l\le\sum_j a'_j$, then sum in $l\le j$.
After a square root and duality the cost is $C\lambda m_\lambda^{1/3}$.
Indeed $H(t,x)=\mathcal T(t)f_\epsilon(x)$ already has finite
$L^3(\sigma)L^6_x$ norm by (O3), with measurability by exhaustion
on bounded boxes. One can approximate the norming test
$H|H|^4/\|H(t)\|_6^3$ in $L^{3/2}(\sigma)L^{6/5}_x$, assigning
zero on zero slices. Pairing gives $\|H\|_{L^3(\sigma)L^6_x}^3$
and the test norm is $\|H\|_{L^3(\sigma)L^6_x}^2$.
Taking the minimum with (O3) proves the second line of (O6).

### Consequences for sets, samples and traces

For $\sigma=\mathbf1_{I'}\,dt$ take $d=|I'|$, so
$m_\lambda\le\min(d,\lambda^{-1})$. The function
$m_0\log(1+c_0/m_0)$ is increasing for $m_0>0$, $c_0\ge0$,
as is seen by integrating $m_0/(m_0+z)$ from $0$ to $c_0$.
Thus the two costs in (O6) are bounded respectively by
$$
 \lambda\sqrt{\log(1+\lambda d\theta^2)},\qquad
 \lambda^{2/3}\min(1,(\lambda d\theta^2)^{1/3})                 \tag{O9}
$$
up to constants. Null sets give zero. Take $\theta=1$ for the entire
sphere and sum the five rows and both signs. Since
$\sum_\epsilon R_\epsilon f_\epsilon=(\lambda\psi_f,d_{t,x}\psi_f)$
and $\sum_\epsilon\|f_\epsilon\|_2\le\sqrt2\|f\|_2$, this proves
both bounds of (L5.3). Input localization imposes no output cutoff.
This includes the ball and arbitrarily high outputs. A smooth spatial
$P_l$ may additionally be applied at bounded cost by its uniform
$L^1$ convolution norm, also at $l=0$.

For closed consecutive cells of length $\lambda^{-1}$, choose one
point per nonempty intersection with $I$. Counting multiplicity,
the sum of unit masses has $m_\lambda\le3$ and
$d_\sigma\le2+\lambda d_I$. Thus the $\ell^2$ norm of the cell
suprema of the spatial $L^\infty$ norm costs at most
$C\lambda^{3/2}\sqrt{\log(2+\lambda d_I)}\|f\|_2$. For the
spatial $L^6$ norm the $\ell^3$ cost is $C\lambda\|f\|_2$.
Choose points approaching each supremum separately for each test.
These are three-dimensional versions of the sampling calculation.

At any $s\in I$ the [L4-02, (B8)–(B9)](L4-02-error.md)
input for band data $d_0=(\lambda w_0,\mathrm i w_1)$ satisfies
$\|f_s\|_2\le\|D_0^{-1}d_0\|_2$ with
$D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on that band.
Consequently (L5.3) applies with this data norm, equivalent to
$\|(\partial_x w_0,w_1)\|_2$ with fixed band constants. This keeps
the profile smooth and the projection on the data. It controls the
comparison wave. The full error estimate for an existing wave in
(B10) retains $e^{C\mathcal I(I)}$ and is an energy estimate.

## Sharp tests on the plane

Take $F=0$ on any admissible plane. Both budgets vanish and
$\Phi_\epsilon=x\cdot\xi-\epsilon(t-t_*)|\xi|$. The flat sublevel
bound holds directly. If $R=|x-y|\ge|t-s|/2$ and $R>0$, integrate
in the cosine relative to $x-y$ at cost $4\pi\nu/R$. Otherwise
the phase difference has size at least $|t-s|/2$. On the cone
$t-s=\tau>0$, $x-y=\tau e$, $|e|=1$, the area is exactly
$2\pi\nu/\tau$ for $0<\nu\le2\tau$. For the scalar pair (O4)
there one gets
$$
 \frac{\lambda^2}{4\pi^2\mathrm i\epsilon\tau}
    \int_0^\infty r\vartheta(r)^2
             (1-e^{-2\mathrm i\epsilon\lambda\tau r})\,dr .
                                                               \tag{O10}
$$
In fact integrate $e^{\mathrm i\epsilon\lambda\tau r(z-1)}$
against $2\pi dz$ for $-1\le z=\omega\cdot e\le1$.
The second term after radial integration is $o(\lambda^2/\tau)$
as $\lambda\tau\to\infty$. For any row pair the circle average
of $B_{\epsilon,i}\overline{B_{\epsilon,k}}$ at fixed $z$ is a
polynomial in $z$ of degree at most two. The averages of $\omega$
and $\omega\otimes\omega$ are $ze$ and
$z^2 e\otimes e+(1-z^2)(I_3-e\otimes e)/2$. Two integrations in
$z$ give (O10) with the endpoint amplitudes inserted at $e,-e$
respectively and error $O(\lambda^3(\lambda\tau)^{-2})$.
For $e=(1,1,1)/\sqrt3$ the leading radial integral is nonzero in
every pair since the factor at $e$ is a nonzero constant times a
power of $r$. At the diagonal the scalar kernel has size
$c_\vartheta\lambda^3$ with $c_\vartheta>0$.

At $x=y$, $t+s=2t_*$ the phase of
$T_+(t)T_-(s)^*$ vanishes identically and this cross-sign kernel is
$$
 \lambda^3(2\pi)^{-3}\int_{\mathbb R^3}\vartheta(|\zeta|)^2\,d\zeta .
$$
The first failed line of a proof requiring (L5.2) for that pairing
would be $1\lesssim(1+\lambda|t-s|)^{-1}$. Use opposite faces of
a fixed interval with midpoint anchor, $M=1$ and large $\lambda$.

### Packets and the logarithm

For $I'=[t_0,t_0+d]$, $d>0$, choose one sign, a subannulus of the
plateau, and the cap in $\omega$ about the preceding $e$ of radius
$\theta_0=c_1\min(\theta,(\lambda d)^{-1/2})$. Take the indicator
of this frequency set divided by the square root of its volume
and modulated by $e^{\mathrm i\epsilon(t_0-t_*)|\xi|}$. At
$$
 x=(t-t_0)e+y,\qquad |y\cdot e|\le c_2/\lambda,\qquad
 |y-(y\cdot e)e|\le c_2/(\lambda\theta_0)
$$
the absolute phase is at most
$C(\lambda d\theta_0^2+c_2)$. Fix $c_1,c_2$ small. The scalar output
has size $\gtrsim\lambda^{3/2}\theta_0$ by taking the real part.
After fixed rotations the time and spatial row amplitudes have
positive real parts bounded below on this support, giving the same
lower bound. Spatial volume at each time is
$\simeq\lambda^{-3}\theta_0^{-2}$. Thus the lower bounds from this
packet are
$$
 \begin{aligned}
 \lambda^{3/2}\theta_0 d^{1/2}
    &\simeq \lambda\min(1,\sqrt{\lambda d}\,\theta),\\
 \lambda\theta_0^{2/3}d^{1/3}
    &\simeq \lambda^{2/3}\min(1,(\lambda d\theta^2)^{1/3})
 \end{aligned}                                                    \tag{O11}
$$
in the order of (O9). This attains the short-time costs and the
entire $L^3 L^6$ estimate, including either sign. From the right
face change $t_0$ in the phase and packet center to that face.

For the remaining $L^2 L^\infty$ lower bound use the reviewed
**flat** [M0-02, (R2)–(R4)](M0-02-audit.md). Its aperture is in
the spatial frequency direction. For either sign, on a fixed open
radial interval about one in $(1/2,2)$, aperture $\alpha\le1$ and
time length $d_1$, the squared operator norm for the unrestricted
supremum is comparable to
$$
 \lambda^2\big(\min(1,\lambda d_1\alpha^2)
             +\log(1+\lambda d_1\alpha^2)\big).
$$
Here the lower bound uses a supremum over inputs and paths of
speed at most two. For speed at most one only the first term
remains. The full angular version of the logarithmic test in
[M0-01, (B4)](M0-01-slope.md) also uses one input on the entire
interval. No assertion about every choice of input is needed.

To transfer (R2), take $r_0$ in the interior of the plateau and
choose the radial interval sufficiently small that its $r_0$ dilation
lies in the plateau. Put $\xi=r_0\xi'$, use aperture
$\alpha=\theta/8$ centered at $\epsilon e$ in $\xi'$ and set
$d_1=\min(1,r_0)d$. Then $d_1\le1$ and $d_1/r_0\le d$.
The input $r_0^{-3/2}f'(\xi/r_0)$ with the preceding time
modulation has unchanged $L^2$ norm. The output scalar row is
$r_0^{3/2}$ times the flat wave at
$(r_0(t-t_0),r_0 x)$, gaining $r_0$ in $L^2_t L^\infty_x$ on the
indicated subinterval. Speeds are unchanged. To obtain any single
derivative row divide the input also by its flat multiplier
$-\mathrm i\epsilon r$ or $\mathrm i\epsilon r\omega_j$ on the cap,
which costs a fixed constant. Since $r_0$ is fixed and
$\alpha\simeq\theta$, (R2) gives the first cost in (O9) as a
lower bound, with a possibly different input per row. In particular
even a fixed narrow cap can require the logarithm as $\lambda d$
increases.

All these inputs lie in the data band. At any trace time the two
columns for $(\lambda\psi_f,\mathrm i\partial_t\psi_f)$ on that
band are
$e^{-\mathrm i\epsilon(t-t_*)|\xi|}(1,\epsilon r)^T$.
The determinant has modulus $2r$ and the adjoint on band data
vanishes off the band. Hence the projected inverse on the plane
recovers these inputs from their traces, with comparable norm.
For real waves take the real or imaginary part with larger output
norm. Conjugation acts on inputs by
$f_\epsilon(\xi)\mapsto\overline{f_{-\epsilon}(-\xi)}$,
an isometric involution preserving the band. This uses the real
profile and the sign convention in (O2). The lower bound for the
two-sign estimate survives by the triangle inequality.

### Parallel profile in the tilted chart

As a local identity check set $z=x\cdot\omega_0-t$, $F=f_0(z)$,
$W_0=m^{-1}dz=(1,\omega_0)$, $\alpha_0=\ell(W_0)$,
$d_a=1+\alpha_0 a'(z)$, with small slope and $a=a(z)$.
Then $\mathbf g_v W_0=d_a\,dz$, and the same formula with $f_0$
in place of $a$ shows $H_q(dz,dz)=0$. Thus $F$ solves the exact
trace equation. At $\omega_0$ one has
$$
 u=z+t_*,\qquad V=W_0/d_a,\qquad c=\alpha_0/d_a,\qquad
 \widetilde u=z+t_*+h(z)\alpha_0/d_a .
$$
The exact phase defect and wave trace vanish in this direction.
Both signs with $\xi=\epsilon\rho\omega_0$ have constant phase
along $W_0$.

For a check of the angular tangency take $Z-Z'=\tau W_0$, $\tau>0$.
Write $\mathcal U,\mathcal C$ for the degree-one extensions of
$u,c$ and differentiate in a unit Euclidean label direction
$e'\perp\omega_0$. The transport of $\mathcal U_{e'}$ by
$W=V/V^0$ from $x\cdot e'$ gives $\mathcal U_{e'}=x\cdot e'$ there.
With $E'=(0,e')$, $V_{e'}=H_v(0,e')=
E'-(a'/d_a)\ell(E')W_0$ by direct multiplication. Hence
$W_{e'}=d_a E'$, $\mathcal C_{e'}=\ell(E')/d_a$.
The phase difference and its first derivative vanish. Differentiating
transport again gives
$W_0\mathcal U_{e'e'}=-d_a$, so
$\mathcal U_{e'e'}=-(t-t_*)d_a$.
Apply $(\ell+v)H_v d$ to this identity and subtract the values
at $Z,Z'$. The term from $d(t-t_*)$ cancels and the term from
$d(d_a)$ gives $-\tau\alpha_0^2 a''/d_a$ for the difference in
$\mathcal C_{e'e'}$. The radial correction for restriction to
the sphere vanishes since $\delta u=0$. Thus
$$
 \nabla_{\mathbb S^2}^2\delta u(\omega_0)
   =-\tau\big(d_a+h\alpha_0^2 a''/d_a\big)g_{\mathbb S^2}.
                                                               \tag{O12}
$$
This is nondegenerate for small $|a'|+|ha''|$. It gives a cap
of area comparable to $\nu/\tau$ locally as $\nu\downarrow0$
for the fixed pair and profile. Nonconstant profiles of this type
have infinite transverse volume. This check supplies no general
angular regularity or bound on the global class in (O1).

## Actual slopes and accumulation

The next tests use the independent graph constructions of M0.B
at $\gamma=2/3$. Here
$b_l(K)=\mu_l\sup_K\|P_lq\|_2+
\sum_{\alpha=0}^3\sup_K\|P_l\partial_\alpha q\|_2$,
$H_{2/3}(K)=\|(\mu_l^{2/3} b_l(K))_l\|_{\ell^2}$,
$c_j(K)=\lambda^{2/3}\sum_l\min(1,\mu_l/\lambda)b_l(K)$,
$\lambda=2^j$. Time suprema stay inside this sequence norm.

* In [M0-03, (1)–(2), (8)–(9)](M0-03-result.md), real compatible
  data on $\lambda/2\le|\xi|\le2\lambda$, $I=[0,d]$, obey
  $h_0=\lambda^{5/3}\|q(0)\|_2\le c_*$ and
  $a_0(1+\lambda d)\le c_*$, $a_0=\lambda^{-1/6}h_0$.
  For fixed such size, the supremum over the data of
  $\lambda^{1/2}\|P_jq\|_{L^2_I L^\infty_x}$ is comparable to
  $a_0\sqrt{\log(1+\lambda d)}$. Sampling on exact future causal
  curves in graph time gives supremum comparable to
  $a_0\sqrt{\min(1,\lambda d)}$ instead. At $d=\lambda^{-1/3}$
  one may take $h_0=c\lambda^{-1/2}$, since $a_0\lambda d=c$.
  The causal estimate does not control the desired spatial supremum.
* The unit-time [M0-01, (B2), (B6)–(B8)](M0-01-slope.md) examples
  have $J=[0,1]$, $I=[0,\lambda^{-1/3}]$, $Q\ge Q_p/2$,
  $E\simeq a_\lambda$ with $a_\lambda=a_*\lambda^{-1/2}$ on
  any admissible plane, or fixed $a_\lambda=a_*$ at $p=0$,
  $0<a_*\ll1$. For $K=I,J$ they give
  $$
   H_{2/3}(K)\simeq c_j(K)\simeq a_\lambda,\qquad
   \lambda^{1/2}\|P_jq\|_{L^2_KL^\infty_x}
     \simeq\sqrt{\mathcal I(K)}
     \simeq a_\lambda\lambda^{-1/6}\sqrt{1+j}.
                                                               \tag{O13}
  $$
  The two terms of the smallness test (B6) are
  $|p|a_\lambda\lambda^{1/3}\sqrt{1+j}$ and
  $a_\lambda^2\lambda^{-1/3}(1+j)$, both $o(1)$ in either case.
  For $M\simeq\lambda^{2/3}$ dyadic choose a small fixed prefactor
  for $MP_M\le C_0\lambda$. Summing (B8) using
  $\min(M,\mu_l)/\sqrt M\le\sqrt M$ costs at most
  $C\sqrt M\,\lambda\sqrt{1+j}\,a_\lambda\lambda^{-5/3}$
  for $\sqrt{\mathcal J}$, since the powers in that sum are
  geometric on both sides of $\lambda$. Hence
  $D^2+(\lambda/M)\mathcal J\lesssim
  a_\lambda^2(1+j)\lambda^{-1/3}\to0$. The mean bound on the
  anchor follows by continuity. The fixed-size horizontal case
  need not satisfy the preceding $a_0(1+\lambda d)$ restriction
  or the older mass cap $O(\lambda^{-1/3})$. The [M0-02 review,
  (R8)–(R9)](M0-02-audit.md) bounds exact causal observations even
  in this larger annular class by $C a_\lambda\lambda^{-1/6}$
  on $I$. Its matching lower test may use different data.

Thus deleting $\sqrt{1+j}$ in (O13) as a uniform one-interval
upper bound fails. For the comparison estimates themselves,
different waves of input sizes $F_i$ on finitely many intervals
with disjoint interiors and observed lengths $d_i$ cost at most
$$
 C\lambda\left(\sum_i\log(1+\lambda d_i)F_i^2\right)^{1/2},
 \qquad
 C\lambda^{2/3}\left(\sum_i\min(1,\lambda d_i)F_i^3\right)^{1/3}
$$
by addition of the time integrals. There is one interval and one
input in (L5.3) even for a disconnected observation set. No count
of intervals, successive inversion or identification of $\psi_f$
with the exact graph height is used.

The first geometric input left conditional here is (L5.1) at
distinct times near $|x-y|=|t-s|$. Even with that bound, a
separate transfer to actual one-forms and control of the positive
sum on a single evolution are needed. For example the sufficient
bound in [M0-02, (R10)](M0-02-audit.md) would be
$$
 \sum_{I_i\in\mathcal P_j}
   \lambda\|P_jq\|_{L^2_{I_i}L^\infty_x}^2
 \stackrel{?}{\lesssim}c_j(J)^2
$$
on the same small smooth graph and the actual partition of $J$.
The old count of order $\lambda^{1/3}$ with the one-interval cost
in (O13) permits a factor $1+j$ after squaring and adding.
Fresh independent inputs could incur that cost. In (O13) the
actual ratio $\mathcal I(J)/H_{2/3}(J)^2$ tends to zero. Neither
a signed Hessian pairing nor a causal sampling bound has been
used to estimate this positive sum. No general spacetime bootstrap
improvement or Cauchy conclusion follows from this calculation.

## Local versions and checks

The references to the other projects are for comparison. Equations
(O5), (O7) and (O8) recompute the angular integral, the time
distribution and the spatial interpolation in three dimensions.
The power check with the parent scales script at $s=8/3$ concerns
arithmetic only. Independent review of this derivation is separate.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Normalized slopes, frames and spatial blocks | F19C3033D2F3 |
| [Card](L5.md) | (L5.1)–(L5.3), C | AF32E02D13A1 |
| [Phase](L3-04-result.md) | (1), (4), (6)–(10), signs | 47582C77F0D3 |
| [Profile](L4.md) | B | 26B8928326BA |
| [Fixed-time result](L4-04-result.md) | (1), (8)–(10) | 490EEDC2A1A4 |
| [Trace](L4-02-error.md) | (B3)–(B5), (B8)–(B10) | 340891FE77CE |
| [Trace audit](L4-03-audit.md) | (R9)–(R11) | 4F01751EE2A4 |
| [M0](M0.md) | Conditional count and B | BABAB7C2EDEA |
| [Exact slopes](M0-01-slope.md) | (B2)–(B8), budgets | B243BBADBE83 |
| [Aperture and audit](M0-02-audit.md) | (R2)–(R4), (R8)–(R10) | 3EA64DD3DFEB |
| [Speed test](M0-03-result.md) | (1)–(5), (8)–(9) | 10908E1049C2 |
| [Parent optics](../../tex/optics.tex) | opt:dispersive, opt:tt, opt:interpolation, opt:mixednorm | E42C6EC3A7F5 |
| [Plane tests](../../work/A1-01-tests.md) | (T1)–(T2), parallel profile | 21068FEAA507 |
| [Two-dimensional dispersion](../../tms-2d/tex/dispersion.tex) | eq:observation, eq:kernel, eq:timelevel, eq:selection, eq:sampling | A19DC47DA15D |
| [Power checks](../../tools/scales.py) | verify, cap and interpolation powers | 3C2D7010F297 |
