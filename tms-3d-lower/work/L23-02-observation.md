# L23-02 · Observation on one interval and the slope logarithm

25 December 2026 · [Card](L23.md) · [Notation](../notes/notation.md)
· Independent derivation for review

**Result.** Under (L23.1), both (L23.2) and (L23.3) hold.
With the stronger angular statement one can let the forcing
budget grow and pay for it additively in the squared endpoint
bound (7). On a plane (10) below gives the sharp dependence
on an arbitrary observation measure, cap and speed. It gives
the logarithm for unrestricted observations, including a
uniform grid of atoms. For small annular data the real slope
of an exact graph has the same worst observation law at full
aperture. Causal paths for the exact metric have a smaller
cost. The unweighted positive sum on general graphs remains open.

## Inputs and first norm test

Use the physical slices in $y=C_p X$, renamed $(t,x)$, with
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$,
$\phi=c_0+p\cdot X+F(C_p X)$, $q=dF\in C(J,H^\infty)$ exact,
$Q(p+C_p^Tq)\ge Q_p/2$. Write
$\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$, $\mathbf g=\mathbf g_q$. Use closed
$I\subseteq J$, $0<d=|I|\le |J|\le1$, positive component norms,
$dt,dx$ and the unitary transform. Use $d\sigma$ only in observations.
The volume $dV_{\mathbf g}=n\,dt\,d\mu_g$ does not enter the
adjoints. Constants allow the plane bounds, $C_0$, fixed cutoffs,
annuli, profiles and indicated exponents. They are independent
of either face, signs, higher norms, frequencies and observation.

Use $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$ and
the spatial blocks $P_l$, $\mu_l=2^l$ of the conventions, including
the ball. Take the hypotheses of [the row lemma](../tex/error.tex),
in particular
$$
 \begin{gathered}
 \lambda=2^j\ge\max(2,M),\quad M=2^k\ge1,\quad
 M(1+Md)\le C_0\lambda,\quad A=\mathsf S_k F,\quad v=dA,\quad h=F-A,\\
 \Lambda=\sum_l\min(M,\mu_l)\|P_l q\|_\infty,\qquad
 \mathcal J(K')=\int_{K'}\Lambda^2/M\,dt,\qquad \mathcal J=\mathcal J(I),\\
 E=\sup_J\|q\|_{H^{1+\gamma}}\ll1,\qquad D=\sqrt{Md\mathcal J}\ll1,
 \qquad \mathfrak f=(\lambda/M)\mathcal J .
 \end{gathered}
$$
Keep one interior anchor $d\Lambda(t_*)^2\le2M\mathcal J$
and the same phases on every restriction. The future optical
function on $\mathbf g_v$ has data $x\cdot\omega$ there,
$V=L'_v=H_vdu=b_v^{-1}(T_v+N_v)$, $b_v^{-1}=-T_vu$,
$c=(\ell+v)(V)$ and $\widetilde u=u+hc$. The coherent aperture
and transverse radius on $I$ are $\min(1,(\lambda d)^{-1/2})$
and $\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$.

Let $\mathcal T$ be one of $T_\epsilon[\vartheta]$,
$\lambda^{-1}\partial_{t,x} T_\epsilon[\vartheta]$,
with the real smooth radial plateau of L22 and a fixed measurable
angular input multiplier $a$ of modulus at most one supported on
area $\le4\pi\alpha^2$, $0<\alpha\le1$. The time derivative
row differs from the time row of $\mathcal B_t$ by $-\mathrm i$.
The row lemma with the other sign zero gives
$\sup_I\|\mathcal T(t)\|_{2\to2}\lesssim_\vartheta1$.
The angular multiplier acts first on the input. No derivatives
of it enter this bound. The fixed-time jets and tail bounds give
$$
 |d\widetilde u|\le |du|+|c\,dh|+|h\,dc|
 \lesssim 1+\Lambda/M+\Lambda(\Lambda+\Lambda(t_*)+M\mathcal J)/M^2
 \lesssim1 .
$$

For mixed Hölder first use Cauchy–Schwarz on the input.
The phase for sign $\epsilon$ is $\epsilon\rho\widetilde u$
at $\xi=\epsilon\rho\omega$. With $r=\rho/\lambda$,
$d\xi=\lambda^3r^2\,dr\,d\omega$, the row factors after
differentiation are $1,\mathrm i\epsilon r\,d\widetilde u$.
Thus the squared norm into the pointwise supremum costs
$C\lambda^3\alpha^2=:C U$. Combined with the $L^2_x$ bound
this gives $C U^{1/p_t}$ into $L^{p_x}_x$ when
$1/p_t+1/p_x=1/2$. For $\sigma(I)=m_T$ the elementary
time bounds cost $(U m_T)^{1/2}$ and $(U m_T)^{1/p_t}$.
They suffice on a single cell of length $r_\alpha=(\lambda\alpha^2)^{-1}$.
Even on a plane, using the long-time $L^{p_t}L^{p_x}$
cost $\lambda^{2/p_t}$, time Hölder and spatial Bernstein
to estimate $L^2 L^\infty$ costs
$\lambda(\lambda d)^{1/2-1/p_t}$. At $p_t=3$, $d=\lambda^{-1/3}$
this loses $\lambda^{1/9}$ relative to $\lambda$. General rows
also lack sharp spatial output support.

## Pairing and angular summation

Write $\tau=|t-s|$, $S_0=\tau+|x-y|$, and
$f(\omega)=\widetilde u(t,x,\omega)-\widetilde u(s,y,\omega)$.
Use (L23.1) for $S_0>0$ at widths $\nu\ge\lambda^{-1}$ as
an explicit input. For two rows of one sign the kernel relative
to $dy$ is
$$
 \frac{\lambda^3}{(2\pi)^3}\int_{\mathbb S^2}a\overline{a'}
 \int_0^\infty e^{\mathrm i\epsilon\lambda r f(\omega)}
 r^2\vartheta(r)^2 B(t,x,r,\omega)
       \overline{B'(s,y,r,\omega)}\,dr\,d\omega ,                 \tag{1}
$$
where $B,B'$ are the factors above. Compact spatial tests justify
Fubini. The radial amplitude is a bounded coefficient times
$r^{2+i+i'}\vartheta^2$ where each derivative indicator $i,i'$
is zero or one. Its first two derivatives and the amplitude
have bounded $L^1(dr)$ norms. The phase is exactly linear in $r$.
Two integrations by parts above $\lambda|f|=1$ and the direct
bound below it give $C_\vartheta(1+\lambda|f|)^{-2}$.
On the intersection of angular supports one obtains
$$
 |K(t,x,s,y)|\lesssim_\vartheta \lambda^3
 \sum_{n\ge0}2^{-2n}\min\{\alpha^2,2^n/(\lambda S_0)\}
 \lesssim_\vartheta\lambda^3
       \min\{\alpha^2,(1+\lambda S_0)^{-1}\}.                    \tag{2}
$$
Use volume at $S_0=0$ or $\lambda S_0\le1$. Exchanging events
and rows conjugates the kernel. One radial integration alone would
leave a logarithm in the full angular sum.

Disjoint angular inputs have zero paired kernel. A partition
with $\sum_\nu|a_\nu|^2=1$ recombines at (1) before absolute
values. One obtains the full estimate by using $\alpha=1$.
Adding the norms of $O(\alpha^{-2})$ individual caps by
Cauchy–Schwarz can cost $\alpha^{-1}$ on the square-summed
inputs. At one flat event all cap phases can be aligned.
No $L^\infty_x$ square function is used. There is no restriction
on spatial outputs, in particular on low returns. Subsequent
smooth $P_l$ cost their uniform $L^1$ kernel norm. This scalar
representation and its time adjoint use no characteristic flux.
Neither exchanges an input with a Codazzi field on a null sheet.

## Observation with atoms

Let $\sigma$ be any nonzero finite positive Borel measure on $I$,
$m_\alpha=\sup_a\sigma(I\cap[a,a+r_\alpha])>0$,
$k(t,s)=(1+|t-s|/r_\alpha)^{-1}$. By (2), $|K|\lesssim U k$.
For any measurable $E'$ and $0<z<1$, the $k(t,s)>z$ condition
cuts out mass at most $\min(\sigma(E'),3m_\alpha/z)$ on $E'$,
by covering with cells of length $r_\alpha$. Integrating the
distribution in $z$, splitting at $m_\alpha/\sigma(E')$ when
below one, gives
$$
 \int_I k\,d\sigma\lesssim m_\alpha\log(1+m_T/m_\alpha),\qquad
 \int_{E'} k^\beta\,d\sigma\lesssim_\beta
 m_\alpha^\beta \sigma(E')^{1-\beta},\quad 0<\beta<1 .           \tag{3}
$$
Both estimates are uniform in the other time.

Sample at a measurable path $X(t)$ in space. The squared adjoint
norm on a time test is the quadratic form of (1) along this path.
The finite measure and bounded frequency support justify Fubini.
Apply the first bound of (3) and $2ab\le a^2+b^2$ to the absolute
values. For each input take the first maximizer on increasing
finite sets of points with dense union. These paths are measurable,
and spatial continuity by Fourier domination and monotone
convergence give
$$
 \|\mathcal T g\|_{L^2(d\sigma)L^\infty_x}^2
 \lesssim_\vartheta U m_\alpha\log(1+m_T/m_\alpha)\|g\|_2^2.     \tag{4}
$$

For $2<p_t<\infty$ put $\beta=2/p_t$, $p_x'=2/(1+\beta)$.
Use the time Lorentz convention
$$
 \|H\|_{L^{p_t,2}(d\sigma)}^2
  =2\int_0^\infty a\,\sigma\{|H|>a\}^{\beta}\,da .
$$
This equals $\beta$ times the squared rearrangement convention
$\int_0^\infty [s^{1/p_t}H^*(s)]^2ds/s$ by layer integration,
also for atoms. It controls the ordinary $L^{p_t}$ norm by
dyadic layering and $\ell^2\subset\ell^{p_t}$.

At fixed times the pairing of $\mathcal T(t)\mathcal T(s)^*$
on two unit $L^{p_x'}$ tests is bounded by $C(Uk)^\beta$.
Indeed the bounds on unit $L^2$ and $L^1$ tests are $C$ and
$C U k$. Use the bilinear pairing on compact simple tests
(replace the second test by its conjugate when needed) and
replace each input $b$ off its zeros by
$(b/|b|)|b|^{p_x'(1+z)/2}$. Divide by $(Uk)^z$.
On $\operatorname{Re}z=0,1$ the tests have unit norms in
$L^2,L^1$ respectively. Apply the maximum principle on
the strip with factor $\exp(\eta(z^2-1))$ and let $\eta\downarrow0$,
then take $z=\beta$. Approximation is valid since each fixed-time
adjoint extends from $L^{p_x'}$ by the first norm test.

For $W(t)=\mathcal T(t)g$, set $H(t)=\|W(t)\|_{p_x}$,
$E_a=\{H>a\}$, $m(a)=\sigma(E_a)$ and
$G_t=|W(t)|^{p_x-2}W(t)/H(t)^{p_x-1}$ when $H>0$, zero otherwise.
These are measurable on all space by joint measurability and
spatial exhaustion. Equivalently approximate $G_t$ in $L^{p_x'}$
by restrictions to balls and bounded simple functions. For
$A_\eta=\{a>0:m(a)>\eta\}$ define
$$
 S_\eta=\int_{A_\eta}a\,m(a)^\beta\,da,\qquad
 Z_\eta(t)=\int_{A_\eta} m(a)^{\beta-1}\mathbf1_{E_a}(t)\,da .
$$
Both are bounded for fixed $\eta>0$ by the first norm test.
The pairing against $Z_\eta(t)G_t$ dominates $S_\eta$.
This test belongs to $L^1(d\sigma)L^{p_x'}_x$, where the
adjoint identity follows by simple approximation from the
fixed-time bound. Square and apply the pairing estimate.
Ordering the two levels $a\ge b$ and applying (3) to $E_b$
gives
$$
 \begin{aligned}
 S_\eta^2 &\lesssim_\beta
 \|g\|_2^2 (U m_\alpha)^\beta
 \iint_{a,b\in A_\eta,\ b\le a}
 m(a)^{\beta-1} m(b)^{\beta-1}
            m(a)m(b)^{1-\beta}\,db\,da\\
 &\le C_\beta\|g\|_2^2 (U m_\alpha)^\beta S_\eta .
 \end{aligned}
$$
Divide when positive and let $\eta\downarrow0$. Thus
$$
 \|\mathcal T g\|_{L^{p_t,2}(d\sigma)L^{p_x}_x}
 \lesssim_{\vartheta,p_t}(U m_\alpha)^{1/p_t}\|g\|_2 .          \tag{5}
$$

On any measurable $I'\subseteq I$ of measure $d'>0$ use
$d\sigma=\mathbf1_{I'}dt$, $m_\alpha\le\min(r_\alpha,d')$.
Since $m\log(1+d'/m)$ is increasing, (4)–(5) cost
$$
 \lambda\sqrt{\log(1+\lambda\alpha^2 d')},\qquad
 \lambda^{2/p_t}\min(1,(\lambda\alpha^2 d')^{1/p_t}).            \tag{6}
$$
A null set gives zero. For the full five rows of
$(\lambda\psi_f,\partial_{t,x}\psi_f)$ take $\alpha=1$, use the
finite sum (or the union bound on level sets) and
$\sum_\epsilon\|f_\epsilon\|_2\le\sqrt2\|f\|_2$.
At $(p_t,p_x)=(3,6)$ the costs are exactly those in the card,
including $\lambda^{3/2}\sqrt{d'}$ and $\lambda(d')^{1/3}$ for
$\lambda d'\le1$ up to constants.

Sample one point per closed cell of length $r_\alpha$ on a uniform
grid meeting $I$, counting shared faces with multiplicity. There
are $N\le 2+d/r_\alpha$ samples and $m_\alpha\le3$ for their
counting measure. For the sequence of cell suprema of the spatial
norms this gives $\ell^2$ cost $C\sqrt{U\log(1+N)}$ and
$\ell^{p_t,2}$ cost $C_{p_t} U^{1/p_t}$. Choose near-maximizers
independently in each cell before applying the measure bounds.
The same argument works on the $\lambda^{-1}$ grid with
$m_\alpha\le 2+\alpha^{-2}$, or use $\alpha=1$ for all inputs.

## Large forcing budget

Suppose the all-width version on the card holds with
$e_{st}^2\le\mathcal J([s,t]_*)/(M\tau)$ for $\tau>0$, where
$[s,t]_*$ is the interval in either order. In (2) the additional
term under the minimum with $\alpha^2$ is at most
$C\mathbf1_{\{\tau/2\le |x-y|<2\tau\}} e_{st}^2$ in units of
$\lambda^3$. Near the cone $S_0\le3\tau$. Thus bounded
$\mathfrak f$ suffices in (2), and without a bound one may
replace $(1+\lambda S_0)^{-1}$ by
$(1+\mathfrak f)/(1+\lambda S_0)$. In (5) this allows
$m_\alpha$ replaced by the maximal mass of a cell of length
$(1+\mathfrak f)r_\alpha$, at most $(2+\mathfrak f)m_\alpha$.
A stronger version of (4) than this simple broadening is
$$
 \|\mathcal T g\|_{L^2(d\sigma)L^\infty_x}^2
 \lesssim_\vartheta U m_\alpha
 \big[\log(1+m_T/m_\alpha)+\mathfrak f\big]\|g\|_2^2.            \tag{7}
$$
One can always take the minimum with $C U m_T\|g\|_2^2$.

Indeed, absorb $\tau\le r_\alpha$ by the volume bound within
$C U k$. For $\tau>r_\alpha$ the additional kernel is bounded by
$$
 C U\int_I
 \frac{\mathbf1_{\{z\in[s,t]_*\}}}{1+|t-z|/r_\alpha+|s-z|/r_\alpha}
               \frac{\lambda\Lambda(z)^2}{M^2}\,dz .
$$
For each $z$ discard the indicator and use the positive weight
$w_z(s)=(1+|s-z|/r_\alpha)^{-1/2}$. Shells
$1+|s-z|/r_\alpha\simeq2^l$, $l\ge0$, have mass
$\lesssim 2^l m_\alpha$. With $A_t=1+|t-z|/r_\alpha$ the
weighted integral in $s$ is bounded by
$C m_\alpha\sum_{l\ge0}2^{l/2}/(A_t+2^l)\lesssim m_\alpha w_z(t)$.
By symmetry this bounds the $L^2(\sigma)$ operator norm by
$C m_\alpha$ (apply $2ab\le a^2+b^2$ with reciprocal weight
ratios). Integrate in $z$ and repeat the sampling argument.
Hence the additional cost of the integrated defect has no
multiplicative time logarithm.

## Plane, caps and parallel direction

On any admissible plane the phase is
$x\cdot\xi-\epsilon(t-t_*)|\xi|$. At $t-s=\tau>0$ and
$x-y=\tau e$ the area in (L23.1) is
$2\pi\min(2,\nu/\tau)$. For the full scalar row the angular
integral in (1) is elementary in $z=e\cdot\omega$ and gives
$$
 K=\frac{\lambda^2}{4\pi^2\mathrm i\epsilon\tau}
 \int_0^\infty r\vartheta(r)^2
          (1-e^{-2\mathrm i\epsilon\lambda r\tau})\,dr .        \tag{8}
$$
The nonoscillatory term dominates as $\lambda\tau\to\infty$.
For every row pair choose $e=(1,1,1)/\sqrt3$ and restrict
$\omega$ to aperture $c_1\min(\alpha,(\lambda\tau)^{-1/2})$
about $e$, using $c_1\alpha$ at $\tau=0$. All row factors
have a fixed phase and magnitude bounded below on the support
of $\vartheta$ after rotation of each row. The exponential lies
in a small sector for small $c_1$. Its integral attains the order
in (2). For opposite signs at $t+s=2t_*$ and $x=y$ the scalar
kernel is $(2\pi)^{-3}\lambda^3\int\vartheta(\zeta)^2d\zeta$.
With $M=1$ and the two faces of a fixed interval about the anchor
this disproves cross-sign decay in $\tau$. The actual two-sign
input is a direct sum.

For (5) choose a cell of mass at least $m_\alpha/2$ and
$t_0$ in that cell and $I$. Use a constant unit $L^2_\xi$
input on a fixed plateau subannulus and a cap of aperture
$\theta=c_1\alpha$ about $e$ in $\omega$, modulated by
$e^{\mathrm i\epsilon(t_0-t_*)|\xi|}$. At times of this cell,
in a box about $(t-t_0)e$ of lengths $c_2/\lambda$ along $e$
and $c_2/(\lambda\theta)$ in each transverse direction,
the phase has modulus $\le C(\lambda r_\alpha\theta^2+c_2)$.
Small $c_1,c_2$ give size $\gtrsim\lambda^{3/2}\theta$ for
every row after a fixed rotation. The volume is comparable
to $\lambda^{-3}\theta^{-2}$. Thus even the ordinary $L^{p_t}$
norm attains $(U m_\alpha)^{1/p_t}$ up to constants for
**each measure**, allowing the datum to depend on it.
A single coherent cap on all of $I$ has aperture
$c_1\min(\alpha,(\lambda d)^{-1/2})$ and attains the analogous
cost on $dt$. It gives no growing logarithm by itself.

For the local parallel test write $z=x\cdot\omega_0-t$,
$F=F(z)$, $A=A(z)$, $V_0=m^{-1}dz$, $\ell_*=\ell(V_0)$,
$D_a=1+\ell_* A'$. Then $\mathbf g_v V_0=D_a dz$ and
the exact metric has the corresponding identity with $F'$.
Thus the graph equation holds and at label $\omega_0$,
$u=z+t_*$, $V=V_0/D_a$, $c=\ell_*/D_a$. Both signed
phase defects vanish. The same label exhibits quadratic contact.
For endpoints separated by $\tau V_0$ and unit label tangent $e'$,
$$
 \Delta\widetilde u=\partial_{e'}\Delta\widetilde u=0,\qquad
 \partial_{e'e'}^2\Delta\widetilde u
 =-\tau\left(D_a+h\,\ell_*^2 A''/D_a\right).                    \tag{9}
$$
Indeed for the degree-one label extension $\mathcal U$,
the first variation equals $x\cdot e'$ by transport and
$H_v((0,e'),(0,e'))=1$ by raising the covector to
$(0,e')-(A'/D_a)\ell(0,e')V_0$. Hence
$V\mathcal U_{e'e'}=-1$ and
$\mathcal U_{e'e'}=-(t-t_*)D_a$. Apply $U_v=H_v(\ell+v)$
to these variations to get those of $c$, using $U_v z=\ell_*/D_a$.
The radial term of the spherical second derivative has zero
difference. This proves (9) for positive $\tau$ with the later
event first. For small $|A'|+|h A''|$ the coefficient is close
to one. The profile is a local identity test since a nonconstant
slope profile lacks transverse integrability.

## Sharp flat observation for each measure and speed

For $0\le \upsilon\le1$ take paths with Euclidean
$\operatorname{Lip} X\le1+\upsilon$ in the normalized
chart. Write $\mathscr K_w$ for the integral operator in
$L^2(d\sigma)$ with kernel $w/(1+\lambda w|t-s|)$, including
$\mathscr K_0=0$. Let $\mathcal T$ be the flat scalar row with
the indicator of a cap of radius $\alpha$ in radians. Then
$$
 \sup_X\|g\mapsto(\mathcal T g)(t,X(t))\|_{L^2_\xi\to L^2(d\sigma)}^2
 \simeq_\vartheta
 \lambda^3\big(\alpha^2m_\alpha+\|\mathscr K_w\|_{2\to2}\big),
 \qquad w=\min(\upsilon,\alpha^2).                              \tag{10}
$$
For the spatial supremum or unrestricted measurable paths take
$\upsilon=1$ on the right. The upper bounds include every row,
and division by the row factor on a smaller cap gives the lower
bounds for caps about $e=(1,1,1)/\sqrt3$. For time reversal and
either sign the same real kernel calculation applies. A fixed
change of cap radius by a factor in $(0,1]$ changes the right
side by at most fixed factors by covering and kernel comparison.

**Upper bound.** Put $a=\lambda|t-s|$, $R=\lambda|X(t)-X(s)|$
and normalize by $\lambda^3$. For $\upsilon\ge\alpha^2$ or
unrestricted sampling use (2). For the speed refinement,
extend the radial multiplier to $e^{-r/2}$ and the angular
indicator to a smooth function $\chi_\alpha$ equal to one
on the cap, supported within angular radius $2\alpha$ and with
derivatives of order $k$ bounded by $C_k\alpha^{-k}$ through
order four. Divide the original input by the exponential on
its compact support and absorb the bounded plateau and row
factor in it. Thus it suffices to bound this enlarged operator.

The positive part of the real kernel of its Gram operator is
bounded in the normalized units by
$$
 C\alpha^2(1+\alpha^2 a)^{-2}
            +C\,\upsilon/(1+\upsilon a).                       \tag{11}
$$
Use volume when $a\le\alpha^{-2}$. For $a>\alpha^{-2}$,
$R<a/2$, integrate $r^2 e^{-r}$ against the radial exponential
to obtain $O(\alpha^2(1+a)^{-3})$. Otherwise take $z$ the cosine
relative to the displacement oriented from earlier to later,
and $B(z)$ the azimuthal integral of $\chi_\alpha^2$.
Two integrations by parts in $z$ give the real kernel
$$
 \frac{B(1)H(R-a)+B(-1)H(R+a)}{(2\pi)^3 R}
 +O(\alpha^{-2}R^{-2}),\qquad
 H(y)=\int_0^\infty r e^{-r}\sin(ry)\,dr=\frac{2y}{(1+y^2)^2}.
$$
Indeed $|B'(\pm1)|+\int_{-1}^1|B''|\,dz\lesssim\alpha^{-2}$.
Away from both poles where $\sqrt{1-z^2}\ge\alpha/4$ the
integrand of the second derivative is at most $C\alpha^{-4}$
on area $O(\alpha^2)$ by the chain rule. At either pole the
average is an even smooth function of $y=\sqrt{1-z^2}$,
with derivatives through order four costing $C_k\alpha^{-k}$.
Taylor expansion of its derivative at zero gives the bounds
$C\alpha^{-2}$ and $C\alpha^{-4}$ on the first two derivatives
in $y^2$ there. Each polar $z$ interval has length $O(\alpha^2)$.
The two integrations use the factor $r^2$ in the density,
leaving an integrable radial weight even at $r=0$.
Since $R-a\le\upsilon a$, the first term can contribute
positively at most $C\min(\upsilon,a^{-1})$ and the second
is $O(a^{-4})$. This gives (11).

Test the adjoint on nonnegative functions of time. Hermitian
symmetry cancels the imaginary part. Discard negative terms
and bound the first term of (11) in either time integral
by $C\alpha^2m_\alpha$ by summing cells. The second uses
$\|\mathscr K_\upsilon\|$. For a complex time test split
real and imaginary parts into positives and negatives and
apply the triangle inequality to the four adjoint images.
This proves the upper bound. Absolute values of the complex
kernel at the outset would miss the speed improvement.

**Lower bound.** A cap coherent on one mass cell along the
unit speed ray, as above, yields $c\lambda^3\alpha^2m_\alpha$.
Assume $w>0$ and take a nonzero real smooth radial cutoff
$\beta_0$ of modulus at most one inside the plateau. By rotation
use the first coordinate as cap axis. In scaled time $s'$ on
$[0,\lambda d]$ use the observation
$$
 X(t)=\lambda^{-1}(s',Y(s'),0),\quad s'=\lambda(t-\inf I),\qquad
 Y(s')=\eta w^{-1/2}\sum_{k=0}^{L}2^{k/2}
       \cos(2^{-k}w s'+\varphi_k),
$$
where $2^L\ge\max(1,w\lambda d)$ and $\varphi_k$ are independent
uniform choices among $0,\pi/2,\pi,3\pi/2$. With $\eta>0$
small, $|Y'|\lesssim\eta\sqrt w$ gives the speed bound and
$$
 |\Delta Y|\lesssim\eta\min(\sqrt w\,a,\sqrt a),\qquad
 \mathbb E|\Delta Y|^2
  =\frac{\eta^2}{w}\sum_{k=0}^L2^k(1-\cos(2^{-k}w a))
  \gtrsim\eta^2 a\quad (a\ge w^{-1}).
$$
Split the absolute sum at $2^k=w a$ and for the lower bound
keep $1\le2^{-k}w a<2$. This gives a pointwise second-moment
test for any two times, independent of the measure.

For unrestricted angles the normalized real kernel with
$\beta_0$ is
$$
 \frac{H_0(R-a)+H_0(R+a)}{4\pi^2 R},\qquad
 H_0(z)=\int_0^\infty r\beta_0(r)^2\sin(rz)\,dr .
$$
Here $R=\sqrt{a^2+|\Delta Y|^2}$, $0\le R-a\lesssim\eta^2$
and $H_0'(0)>0$. Fix $\eta$ so the first sine integral
is bounded below by $c(R-a)$ and the displacement direction
is within $C\eta\alpha$ of the cap axis. For $a\ge\alpha^{-2}$
the second term costs $C/a^2$. Removing the directions at
angular distance $\theta\ge\alpha$ to the axis costs at most
$$
 C\int_\alpha^\pi\theta(1+a\theta^2)^{-3}\,d\theta
 \lesssim a^{-1}(1+a\alpha^2)^{-2}.
$$
In fact the phase separation before multiplying by $r$ is
at least $R(1-\cos(\theta-C\eta\alpha))-(R-a)\gtrsim a\theta^2$
by $R-a\lesssim\eta^2 w a$. Use three radial integrations.
For $a<\alpha^{-2}$ use only the cap volume estimate.

Consequently the expectation of the real cap kernel, in the same
units, is at least
$$
 c\,\frac{w}{1+wa}
 -C\alpha^2(1+a\alpha^2)^{-2}
 -C w\mathbf1_{\{a<w^{-1}\}} .                                \tag{12}
$$
The last term has either time integral $\lesssim\alpha^2m_\alpha$
by covering a time interval of length $2/(\lambda w)$.
The same bound for the middle term was proved above.
A symmetric nonnegative kernel has operator norm given by the
supremum of its quadratic form on nonnegative unit tests, by
self-adjointness and taking absolute values of the tests.
Use such a test approaching the norm of $\mathscr K_w$.
Some finite phase choice attains at least the expectation in
(12). The operator with $\beta_0$ factors through the plateau
by an input contraction. Together with the coherent lower bound
this proves (10). For derivative rows use a smaller fixed
fraction of the cap and divide by the nonvanishing row factor
on the chosen radial support. No sum of separately maximized
observers has been taken.

For $\sigma=dt$ on an interval of length $d$, integrating the
kernel against a normalized constant test on the middle half
and bounding either row integral show that
$\|\mathscr K_w\|\simeq \lambda^{-1}\log(1+\lambda w d)$.
Thus (10) becomes
$$
 \lambda^2\{\min(1,\lambda d\alpha^2)
                    +\log(1+\lambda d\min(\upsilon,\alpha^2))\}.
                                                                    \tag{13}
$$
At $\upsilon=1$ this is the squared first cost of (6) for
intervals. At $\upsilon=0$ only the coherent size remains.
For a sample in each of $N$ consecutive cells of length
$r_\alpha$, the constant unit test on counting measure
gives $\|\mathscr K_{\alpha^2}\|\gtrsim\alpha^2\log(1+N)$,
since cells $l$ apart have distance at most $(l+1)r_\alpha$.
This also tests (4) sharply on grids. For general measures the
row-sum logarithm in (4) can overestimate (10), for instance
when the atoms are widely spaced.

## M0.B on a family of exact smooth graphs

Here $\gamma=2/3$. Prescribe any real compatible initial slope
at the left face of $J$ supported at $\lambda/2\le|\xi|\le2\lambda$.
Set $d_J=|J|$,
$$
 A_\lambda=\|q(0)\|_2=a_\lambda\lambda^{-5/3},\qquad
 L_J=\sqrt{\log(1+\lambda d_J)},\qquad
 \varepsilon_J=|p|a_\lambda\lambda^{1/3}\sqrt{d_J}\,L_J
              +a_\lambda^2\lambda^{-1/3}L_J^2 .                 \tag{14}
$$
Translate the initial time to zero. Assume $0<a_\lambda\le a_*\ll1$
and $\varepsilon_J$ sufficiently small. From either initial
face the smooth exact graphs constructed below obey
$Q(p+C_p^Tq)\ge Q_p/2$, $E\simeq a_\lambda$.
For each positive length $K'\subseteq J$ use
$$
 \begin{aligned}
 b_l(K')&=\mu_l\sup_{K'}\|P_l q\|_2+
          \sum_{\beta=0}^3\sup_{K'}\|P_l\partial_\beta q\|_2,\\
 H_{2/3}(K')&=\|(\mu_l^{2/3}b_l(K'))_l\|_{\ell^2},\qquad
 c_j(K')=\lambda^{2/3}\sum_l\min(1,\mu_l/\lambda)b_l(K').
 \end{aligned}
$$
Then $H_{2/3}(K')\simeq c_j(K')\simeq a_\lambda$.
For every nonzero $\sigma$ as above, for the actual spatial
projection $P_j$, the supremum over these data of the prescribed
size and the indicated paths on $I$ satisfies
$$
 \begin{aligned}
 \sup_{q(0),\ \operatorname{Lip}X\le1+\upsilon}
 \lambda\|(P_j q)(t,X(t))\|_{L^2(d\sigma)}^2
   &\simeq \lambda^4 A_\lambda^2
                      (m_1+\|\mathscr K_\upsilon\|),\\
 \sup_{q(0),\ X\ {\rm future\ causal\ for}\ \mathbf g_q}
 \lambda\|(P_j q)(t,X(t))\|_{L^2(d\sigma)}^2
   &\simeq \lambda^4 A_\lambda^2 m_1 .
 \end{aligned}                                                   \tag{15}
$$
Here $0\le\upsilon\le1$ and in the first line the same costs
at $\upsilon=1$ hold for $\sup_{q(0)}\lambda
\|P_j q\|_{L^2(d\sigma)L^\infty_x}^2$. The different lower bounds
may use different data. A causal path is absolutely continuous
in graph time and satisfies the causal inequality almost everywhere.
The measure can charge times where a derivative is undefined.

**Linear realization.** Write the solved system of L13 as
$$
 \partial_t q=\mathscr Dq+\mathcal N(q),\qquad
 \mathscr D=A^i(0)\partial_i,\quad
 \mathcal N(q)=(A^i(q)-A^i(0))\partial_i q .
$$
Here the spatial rows are $\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$
and the time row is
$-(2H_q^{0i}\partial_i q_{\rm t}+H_q^{ij}\partial_i q_j^{\rm sp})/H_q^{00}$.
Thus $\mathscr D$ has symmetric constant matrices,
$\mathcal N$ has only a time row and the flat propagator
on longitudinal data uses the two orthogonal columns
$(1,-\epsilon\xi/|\xi|)$ with factors
$e^{-\mathrm i\epsilon t|\xi|}$. A pure time-row source also
belongs to this subspace away from the single point $\xi=0$.
The flat upper bounds follow from (10) with $\alpha=1$ by a
finite cap cover. For spatial supremum and Lebesgue time use (6)
with a smooth radial plateau over the annulus. For the low ball
and $|J|\le1$ the volume bound costs $C\sqrt{d_J}$.

For the converse let
$\pi(\zeta)=\chi(\zeta)-\chi(2\zeta)$ be the spatial symbol
at unit scale. It is real and even, and equals one on the unit
sphere, so $\pi\ge1/2$ on some complete open subannulus.
Use the lower test of (10) in this subannulus, with initial
modulation to account for the observation time origin.
For its positive-sign input $f$ (including the test multiplier)
take the complex flat height with Fourier transform
$$
 e^{-\mathrm i t|\xi|}\frac{\mathrm i f(\xi)}
                               {|\xi|\pi(\xi/\lambda)}
$$
on that support and zero elsewhere. Then the projected time
slope is exactly the tested wave and the complex initial
gradient has size $\sqrt2\|f/\pi\|_2\lesssim1$.
Conjugation reflects spatial frequency and interchanges the
orthogonal columns. Thus both physical real and imaginary
parts have initial gradient norm $1/\sqrt2$ times the complex
norm. Take the part with larger observed norm and normalize
its slope to $A_\lambda$. This realizes the flat lower bound
in the first line of (15) on real gradient data. Frequency
reflection and reversing the elapsed time give the other sign
and the other face.

**Uniform construction and comparison with flat evolution.**
We give the estimates since smallness of the slope itself
does not bound the integrated error. Let $\Pi_R$ be the sharp
spatial ball projection for $R\ge2\lambda$. Solve in this band
$$
 \partial_t z=\mathscr D z+\Pi_R\mathcal N(z),\qquad z(0)=q(0).
$$
For fixed $R$ this is an $L^2$ ODE, locally Lipschitz on the
small coefficient ball by Fourier Cauchy–Schwarz, with extension
as long as the norm stays bounded and values stay uniformly
inside the ball. Define
$$
 \|z\|_{H^r_\lambda}=\|\langle D_x/\lambda\rangle^r z\|_2,\quad
 Y=\|z\|_{H^8_\lambda},\quad
 Z=\sum_{|\beta|\le4}\lambda^{-|\beta|}
                       \|\partial_x^\beta z\|_\infty,\quad
 G=\lambda(|p|Z+Z^2).
$$
Use temporarily $Z\lesssim\lambda^{3/2}Y\ll1$.
With $S(z)=\operatorname{diag}(1,-H_z^{ij}/H_z^{00})$ the
matrices $SA^i$ are symmetric and $S$ is uniformly positive.
The scaled sum of energies $\mathcal E^2=\sum_{|\beta|\le8}
\lambda^{-2|\beta|}\int (\partial_x^\beta z)^T
 S(z)\partial_x^\beta z\,dx$ is equivalent to $Y^2$. We have
$$
 \|\mathcal N(z)\|_{H^7_\lambda}\lesssim GY,\qquad
 |(\mathcal E^2)'|\lesssim G\mathcal E^2.                       \tag{16}
$$
Indeed $|A^i(z)-A^i(0)|\lesssim |z|(|p|+|z|)$,
$|dS|+|dA^i|\lesssim |p|+|z|$ by the graph metric,
with higher coefficient derivatives bounded. Source products
through order seven and commutators through order eight have
at most nine derivatives, at most eight on any one factor.
After placing a highest factor in $L^2$, all others have order
at most four. The scaled weights leave one $\lambda$. The
coefficient difference or a first differential with one
additional factor costs $C(|p|Z+Z^2)$, higher differentials
leave at least two additional factors. In energy testing the
projection on the nonlinear term drops out exactly since the
only affected component is the time row and its test
$\partial_x^\beta z_{\rm t}$ is in the band. Integration by
parts leaves $\partial_i(SA^i)$ and $\partial_t S$.
The latter obeys the same bound since
$\|\Pi_R\mathcal N\|_\infty\lesssim\lambda^{3/2}GY$
by the $H^7_\lambda$ estimate and $L^2$ contraction, hence
$\|\partial_t z\|_\infty\lesssim\lambda Z$.

On $K'=[0,t]\subseteq J$ put
$D_{K'}=A_\lambda+\int_{K'}\|\mathcal N\|_{H^7_\lambda}\,ds$.
Using Duhamel, fix the source time first and restrict the
observation to the remaining times. The two propagating
columns, (6), the ball bound and Minkowski give
$$
 \begin{aligned}
 \|P_l z\|_{L^2_{K'}L^\infty_x}
   &\lesssim \mu_l\sqrt{\log(1+\mu_l d_J)}
                       (1+\mu_l/\lambda)^{-7}D_{K'},\\
 \sum_l(1+\mu_l/\lambda)^4
       \|P_l z\|_{L^2_{K'}L^\infty_x}
   &\lesssim \lambda L_J D_{K'},\qquad
 \sqrt{\mathcal I_z(K')}\lesssim\lambda^{3/2}L_J D_{K'} .
 \end{aligned}                                                   \tag{17}
$$
Here $\mathcal I_z(K')=\sum_l\mu_l\|P_l z\|_{L^2_{K'}L^\infty_x}^2$.
The first sum controls $\|Z\|_{L^2(K')}$ by spatial Bernstein.
For $\mu_l\le\lambda$ sum powers one and $3/2$ downwards.
For $\mu_l>\lambda$ use
$\log(1+\mu_l d_J)\le(\mu_l/\lambda)\log(1+\lambda d_J)$,
leaving powers $-3/2$ and $-5$ respectively in the absolute
sums. The estimates for $z-e^{t\mathscr D}q(0)$ omit $A_\lambda$
from $D_{K'}$.

Bootstrap $\sup_{K'}Y\le C_*A_\lambda$ and
$\|Z\|_{L^2(K')}\le C_*\lambda L_J A_\lambda$. Then
$\lambda^{3/2}Y\le C_*a_\lambda\lambda^{-1/6}$ is small,
and by Hölder
$$
 \int_{K'}G\,dt\lesssim_{C_*}
 |p|\sqrt{d_J}\lambda^2 L_J A_\lambda+\lambda^3L_J^2A_\lambda^2
 =\varepsilon_J
$$
up to the displayed constant. Equations (16)–(17) give
$D_{K'}\le(1+C(C_*)\varepsilon_J)A_\lambda$ and improve both
bounds strictly by taking $C_*$ large first and then $a_*$
and the threshold in (14) sufficiently small. Continuity and
ODE extension give $J$ uniformly in $R$.

For fixed $\lambda$, higher Sobolev bounds follow successively
in the same projected energy. For $m\ge9$ the nonleading
factors through order $m$ cost derivatives of order at most
$\lfloor(m+1)/2\rfloor\le m-3$, controlled in $L^\infty$ by
the preceding $H^{m-1}$ bound. Gronwall gives bounds independent
of $R$ at each order. In the unprojected system the residual
$(\Pi_R-1)\mathcal N(z)$ tends uniformly to zero in $L^2$
by (16) and the factor $(1+R/\lambda)^{-7}$. Subtract two
equations. The $L^2$ energy with the first symmetrizer bounds
the coefficient difference term by the slope difference times
a bounded first derivative of the second solution. Gronwall
gives Cauchy convergence in $C(J,L^2)$, hence in all finite
spatial orders by interpolation. The limit solves the equation
and is smooth by the solved system. The spatial rows recover
$q=dF$ by integrating $q_{\rm t}$ from the initial height.
The uniform supremum bound ensures the timelike margin.
All data are global in space. No finite-domain extension or
rough existence theorem enters.

The estimates pass to the limit, using finite partial sums in
(17). They give
$$
 \begin{aligned}
 \sup_J(\|q\|_{H^8_\lambda}+
     \lambda^{-1}\|\partial_t q\|_{H^7_\lambda})&\lesssim A_\lambda,\\
 \|\mathcal N(q)\|_{L^1_J H^7_\lambda}
  +\sup_J\|q(t)-e^{t\mathscr D}q(0)\|_2
       &\lesssim A_\lambda\varepsilon_J,\\
 \mathcal I_q(J)^{1/2}&\lesssim\lambda^{3/2} L_J A_\lambda .
 \end{aligned}                                                   \tag{18}
$$
In the first line use the equation and pointwise smallness of
$Z$ for the time derivative. Thus
$b_l(J)\lesssim\lambda A_\lambda(1+\mu_l/\lambda)^{-7}$,
so $H_{2/3}(J)\lesssim\lambda^{5/3}A_\lambda$ even with
separate time suprema. The kernel from $\mu_l^{2/3}b_l$
to $c_j$ has factors $2^{-(j-l)/3}$ for $l\le j$ and
$2^{-2(l-j)/3}$ above, giving $\|(c_j)_j\|_{\ell^2}\lesssim H_{2/3}$.
The flat group preserves annular energy. The second bound of
(18) leaves an $L^2$ norm at least $A_\lambda/2$ in this annulus
at every time. Reconstructing on the neighboring blocks gives
the lower bound on $c_j(K')$ on every $K'$, and the annulus
also supplies the lower bound on $E$.

**Observing the exact slope.** With one fixed path of speed
$\le1+\upsilon$, apply (10) at $\alpha=1$ to the projected
temporal source for each source time. The retarded observation
restriction can only reduce the norm, also for atoms. Finite
angular covering and Minkowski give an error in the square root
of the first line of (15) bounded by
$C\lambda^2 A_\lambda\varepsilon_J
(m_1+\|\mathscr K_\upsilon\|)^{1/2}$.
For unrestricted sampling the same argument takes $\upsilon=1$.
This proves the first line by the flat tests and smallness in
(14).

For the second line put $\Delta(t)=|p|Z(t)+Z(t)^2$ for the
limit. Then
$$
 |\mathbf g_q-m|\lesssim\Delta,\quad
 \|\Delta\|_\infty\ll1,\quad
 \lambda\int_J\Delta\,dt\lesssim\varepsilon_J .
$$
A future causal curve satisfies $|\dot X|\le1+C\Delta$ and
every curve with $|\dot X|\le1-C\Delta$ is causal, by testing
$(1,\dot X)$ in $\mathbf g_q$. The time orientation follows
from $\mathbf g_q(T,(1,\dot X))=-n$, $T=-nH_qdt$.
Project $\dot X$ onto the closed Euclidean unit ball and
integrate from the same initial point. The resulting path
$X_0$ has speed at most one and
$\lambda\|X-X_0\|_\infty\lesssim\varepsilon_J$.
In any projected free term expand
$e^{\mathrm i(X-X_0)\cdot\xi}$ in multi-indices. On
$|\xi|\le2\lambda$ the term of order $\beta$ costs at most
$(2\lambda\|X-X_0\|_\infty)^{|\beta|}/\beta!$
times the upper bound (10) in norm along $X_0$ at zero speed
allowance. The resulting exponential is bounded. This works
on each retarded restriction with the same fixed path. The
source again costs a relative $C\varepsilon_J$.

For the reverse bound take the mass cell at $\alpha=1$,
a nonnegative coherent cap datum with projected time row
phased at $t_0$ in this cell, and the real height realization.
On its own exact graph take
$X(t)=e\int_{t_0}^t(1-C\Delta(s))\,ds$.
This is causal and shifts the phase of every annular term
by $O(\varepsilon_J)$ from the unit ray. The real time row
therefore keeps the coherent lower bound on the cell.
Subtract the preceding forcing error. This completes (15).
All comparison energies here are on graph slices. The
restriction to causal trajectories uses no estimate of a
flux through a characteristic hypersurface.

## Logarithm, budgets and first missing implication

Take $J=[0,1]$, $I=[0,\lambda^{-1/3}]$, $\sigma=dt$ on $I$.
Choose $a_\lambda=a_*\lambda^{-1/2}$ on any admissible plane,
or fixed sufficiently small $a_\lambda=a_*$ for $p=0$ if
admissible. Then (14) tends to zero in its error parameter.
Equations (13), (15) and (18) give examples with
$$
 \begin{aligned}
 \lambda^{1/2}\|P_j q\|_{L^2_I L^\infty_x}
 &\simeq\mathcal I_q(I)^{1/2}\simeq\mathcal I_q(J)^{1/2}
 \simeq a_\lambda\lambda^{-1/6}\sqrt{1+j},\\
 H_{2/3}(I)&\simeq H_{2/3}(J)\simeq c_j(J)\simeq a_\lambda .
 \end{aligned}                                                   \tag{19}
$$
Every exact causal sample in (15) is bounded by
$C a_\lambda\lambda^{-1/6}$ in the first norm of (19).
For $M\simeq\lambda^{2/3}$ dyadic with fixed small prefactor,
$M(1+Md)\le C_0\lambda$. By the absolute sum in (17),
$$
 \mathcal J\lesssim M\lambda^2 L_J^2 A_\lambda^2,\qquad
 D^2+(\lambda/M)\mathcal J
       \lesssim a_\lambda^2(1+j)\lambda^{-1/3}=o(1).
$$
The interior anchor exists by continuity and averaging.
If also requiring $\mathcal I_q(I)\lesssim\lambda^{-1/3}$,
take $a_\lambda=a_*/\sqrt{1+j}$ in the horizontal example
or use the first family.

Thus the local bound by $C\lambda^{-1/6}H_{2/3}(J)$ fails,
also with $c_j(J)$ in its place. The examples have
$\mathcal I_q(J)/H_{2/3}(J)^2\simeq(1+j)\lambda^{-1/3}\to0$.
Repeating independent copies on $\lfloor\lambda^{1/3}\rfloor$
consecutive intervals would cost $(1+j)a_\lambda^2$ with the
same separate block suprema. This construction imposes no
matching of the Cauchy traces. For a single compatible flat
evolution one can instead apply (6) on the whole interval,
obtaining
$$
 \mathcal I_{\rm flat}(J)\lesssim
 \sum_l (1+l)\mu_l^{-1/3}
     (\mu_l^{5/3}\|P_l q(0)\|_2)^2\lesssim\|q(0)\|_{H^{5/3}}^2 .
$$
The ball is included using volume.

For the manuscript the next missing step from these scalar
estimates is transfer to the first-order system. In particular
one needs the projected observation with the actual annular
size $D_j$ for the Codazzi columns, controlling leakage,
source terms and low returns. The L22 energy norm alone has
no such implication. For [M0.B](M0.md) a sufficient joint
estimate for the same general smooth graph with $E$ small
at $\gamma=2/3$, $\mathcal I_q(J)\le\eta$, would be
$$
 \sum_{I_i\in\mathcal P_j}\lambda
       \|P_j q\|_{L^2_{I_i}L^\infty_x}^2
     \stackrel{?}{\lesssim} c_j(J)^2,\qquad j\ge1,              \tag{20}
$$
where $\mathcal P_j$ partitions $J$ into finitely many intervals
with disjoint interiors. Its left side is independent of this
partition. The sequence kernel following (18) and the ball
bound would then yield $\mathcal I_q(J)\lesssim H_{2/3}(J)^2$.
Neither (20) nor the general mass bound follows from the
one-interval comparisons. No general existence or stability
conclusion is being drawn.

## Local versions used

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L23.md) | (L23.1) assumed, (L23.2)–(L23.3) tested | D386656A3A27 |
| [Conventions](../notes/notation.md) | Plane chart, signs and blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-metric, eq:frame-solved | B24472725A08 |
| [Propagation](../tex/propagation.tex) | eq:pr-blocks, eq:pr-sizes | 38C7D1A39BB5 |
| [Rays](../tex/rays.tex) | eq:ray-integrals, eq:ray-eik, eq:ray-mixed | 652A7846F055 |
| [Fixed time](../tex/fixedtime.tex) | eq:ft-input, eq:ft-sign, eq:ft-jets | D1B68587F49D |
| [Cauchy rows](../tex/error.tex) | eq:err-phase, eq:err-waves, eq:err-rows, sec:err-next | 8433DCA10741 |
| [L5 comparison](L5-04-result.md) | (5)–(9) and tests | 4EC3D07D5F48 |
| [L5 review](L5-03-audit.md) | (R6)–(R7), sharpness | 9A00E12B78FF |
| [M0](M0.md) | Setting and B | BABAB7C2EDEA |
| [Annular family](M0-01-slope.md) | (B1)–(B8) | B243BBADBE83 |
| [Cap and causal tests](M0-02-audit.md) | (R2)–(R4), (R7)–(R10) | 3EA64DD3DFEB |
| [Observation speed](M0-03-result.md) | (1)–(9) | 10908E1049C2 |

The L5 and M0 calculations are comparisons rechecked here.
The angular hypothesis is separate. The measure versions (7),
(10) and (15) in this derivation await independent review.
