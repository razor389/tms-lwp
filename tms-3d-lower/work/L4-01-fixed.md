# L4.01 · The fixed-time operators in three dimensions

24 December 2026 · [Card, A](L4.md) · [Conventions](../notes/notation.md)
· [Coarse rays](L3-04-result.md)

Both (L4.1) and (L4.2) hold. The order 18 remainder with just the
proposed Schur cost gives $O(E^{18})$ at $\gamma=2/3$. To retain
the **slice** factor $\tau$ one can either take order 19 or use
radial integration at order 18. Below we check both. A sharp
annular indicator in the second estimate of (L4.2) fails even
on exact smooth graphs launched over the horizontal plane.

## Inputs and statement

Use the slice-preserving graph chart $y=C_p X$, renamed $(t,x)$,
with $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$.
On a given smooth exact graph let $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$.
For one closed interval $I\subset J$ and dyadic scales take
$$
 \begin{gathered}
 d_I=|I|>0,\qquad \lambda\ge2,\qquad 1\le M=\mu_k\le\lambda,
 \qquad a=\mathsf S_k F,\quad v=da,\quad h=F-a,\\
 A=\sum_l\min(\mu_l,M)\|P_lq(t)\|_\infty,\qquad
 \mathcal J=\int_I A^2/M\,dt,\qquad D=\sqrt{Md_I\mathcal J},
 \qquad \Delta=D+D^2,\\
 P_M=1+Md_I,\quad m_*=\lambda/P_M,\quad MP_M\le C_0\lambda,
 \qquad D,\ (\lambda/M)\mathcal J\le\eta_0 .
 \end{gathered}
$$
The associated aperture is $\min(1,(\lambda d_I)^{-1/2})$ and
the transverse radius is $\max(\lambda^{-1},\sqrt{d_I/\lambda})
\lesssim_{C_0}M^{-1}$. We use the entire sphere at once.
Fix one interior anchor $A(t_*)^2\le 2M\mathcal J/d_I$ for the
whole interval, with no restarts. All estimates hold for each
trace time $t\in I$, including both faces, for each sign.
Constants and smallness thresholds allow the plane bounds, $C_0$,
the fixed cutoffs, annuli and derivative orders. They are uniform
in the stated exponents, scales, intervals and higher graph norms.

Use [L3-04, (4)–(7), (10)](L3-04-result.md) with $A=\Lambda_k$.
The optical phase $\mathcal U$ on $\mathbf g_v$ launches from
$x\cdot\eta$ with $\partial_t\mathcal U=\beta_v\cdot\partial_x
\mathcal U-n_v|\partial_x\mathcal U|_{g_v^{-1}}$.
On the sphere $u=\mathcal U|_{\mathbb S^2}$,
$V=H_vdu=L'_v$ is affine future null and
$L_v=b_vV=T_v+N_v$, $b_v^{-1}=-T_v(u)=1+O(E+D)$.
Write $\mathcal C=(\ell+v)(H_v d\mathcal U)$ for the upward
vertical component of the coarse ambient tangent null vector.
Its covector restricted to the exact graph is
$d\mathcal U+\mathcal C\,dh$. The phase differential also
contains $h\,d\mathcal C$. At fixed $t,\epsilon=\pm1$ put
$$
 U=\epsilon\mathcal U(t,x,\epsilon\xi),\qquad
 C=\epsilon\mathcal C(t,x,\epsilon\xi),\qquad \Phi=U+hC .
$$
Thus $U(t_*)=x\cdot\xi$ for both signs. We retain $hC$ even
at $t_*$. We use no null property of $H_q d\Phi$.

Use unitary Fourier normalization, $dx$ and
$d\xi=\rho^2\,d\rho\,d\omega$, $\rho=|\xi|$. At this time set
$$
 \tau=(2\pi)^{-3/2}\|(M+|\zeta|)\widehat h\|_{L^1_\zeta},
 \quad M\|h\|_\infty+\|\partial_x h\|_\infty\le\tau
 \lesssim E M^{-\delta},\quad z_x=Mh(x)/\tau .
 \tag{F1}
$$
Take $z_x=0$ if $\tau=0$, in which case $h=0$.
Indeed $h$ has support in $|\zeta|\ge M$ in spatial frequency.
There $|\zeta||\widehat h|\lesssim|\widehat q_{\rm sp}|$.
Cauchy–Schwarz costs $(\int_M^\infty r^{-2\gamma}\,dr)^{1/2}
\lesssim M^{-\delta}$, as in [L3 jets, (J5)](L3-01-jets.md).

Let $[\cdot]_l$ take suprema through total order $l$ in
$M^{-1}\partial_x,M^{-1}\partial_y,\partial_z,\partial_w,
M\partial_\xi$, omitting unused variables and keeping
$|z|,|w|\le2$ independent. Write $[\cdot]_{l,*}$ for the
replacement of $M\partial_\xi$ by $m_*\partial_\xi$.
On fixed compact annuli in $\xi/\lambda$ the needed bounds are
$$
 [\partial_\xi\partial_x U-I_3]_{15,*}\lesssim\Delta,\qquad
 [\partial_\xi C]_{16,*}\lesssim 1 .                            \tag{F2}
$$
In fact at $\eta=\epsilon\xi/\lambda$ the first frequency derivative
on either degree-one field uses $\epsilon^2\partial_\eta$ on
the corresponding unit-scale field. Every additional
$m_*\partial_\xi$ uses $\epsilon P_M^{-1}\partial_\eta$.
For $l$ rotations on the unit sphere the two degree-zero quantities
in (F2) thus cost $O_l(P_M^l\Delta)$ and $O_l(P_M^l)$ respectively.
Pure scaled spatial derivatives in (F2) are bounded on the entire
punctured frequency space by homogeneity. Since $M/m_*\le C_0$,
(F2) implies the corresponding ordinary seminorm bounds.

For smooth amplitudes supported on fixed compact annuli in
$\xi/\lambda$, define
$$
 \begin{aligned}
 T[\sigma] f(x)&=(2\pi)^{-3/2}\int e^{i\Phi(x,\xi)}
                      \sigma(x,z_x,\xi) f(\xi)\,d\xi,\\
 \mathcal K[A_0]\!(x,y)&=(2\pi)^{-3}\int
 e^{i(\Phi(x,\xi)-\Phi(y,\xi))}
 A_0(x,y,z_x,z_y,\xi)\,d\xi .
 \end{aligned}
$$
The first amplitude may omit $z$. For fixed smooth annular $G$
write $G_\lambda(\xi)=G(\xi/\lambda)$. We prove
$$
 \begin{aligned}
 \|T[\sigma]\|_{L^2_\xi\to L^2_x}&\lesssim [\sigma]_{15},\\
 \|\mathcal K[A_0]\|_{L^2_y\to L^2_x}&\lesssim [A_0]_{15},\\
 \|\mathcal K[G_\lambda]-G(D_x/\lambda)\|_{2\to2}
    &\lesssim_G \Delta+\tau .
 \end{aligned}                                                 \tag{F3}
$$
All spatial outputs, including the ball, enter these norms.
The last bound needs only the fixed annulus and derivatives of $G$
through order 32 in the order 18 argument below. We start with
bounded spatial sets when forming kernels or taking adjoints.

## A frequency change for each pair of points

For $x_s=y+s(x-y)$ write $\langle f\rangle=\int_0^1 f(x_s)\,ds$
at fixed frequency. Set $J_h=\langle\partial_xh\rangle$.
For $|w|\le2$ and a small independent vector $j\in\mathbb R^3$ set
$$
 \begin{aligned}
 B_c&=\langle\partial_xU-\xi\rangle
     +\tau w\langle M^{-1}\partial_x C\rangle+j C(x,\xi),\\
 \Xi_{w,j}&=\xi+B_c .
 \end{aligned}                                                 \tag{F4}
$$
Write $B_h,\Xi$ for the actual values at $w=z_y,j=J_h$.
Splitting the correction difference at $h(y)C(x,\xi)$ gives
$\Phi(x,\xi)-\Phi(y,\xi)=(x-y)\cdot\Xi$.
For $\xi\ne0$, (F2) gives
$\|\partial_\xi B_c\|_{\rm op}\lesssim\Delta+\tau+|j|$.
Choose the $j$ ball first, then $\varepsilon,\eta_0$ small
so it contains $J_h$ and the derivative norm is at most $1/4$.
Euler's relation $B_c=(\partial_\xi B_c)\xi$ gives continuity
at zero after setting $B_c(0)=0$. Integration along any frequency
segment, splitting there if it meets zero, gives the same Lipschitz
bound globally. Inverting $\Xi_{w,j}$ is a contraction problem
$\xi=\xi'-B_c(\xi)$. The determinant is positive off zero by
the homotopy $I_3+s\partial_\xi B_c$, $0\le s\le1$.
This proves bijectivity and justifies a smooth frequency change
on the punctured space, with $|\Xi_{w,j}|\simeq|\xi|$.

For an integrable multiplier $g_0$ change variables in the flat
kernel at the actual parameters. In kernel notation this gives
$$
 \mathcal K[g_0]-g_0(D_x)
   =\mathcal K\big[g_0(\xi)-g_0(\Xi)
                     \det(I_3+\partial_\xi B_h)\big] .          \tag{F5}
$$
Here and below the amplitude inside the brackets may already
contain endpoint substitutions. Both integrals converge absolutely.
The identity so far makes no assertion on the $L^2$ operator norm.

## Positive weight on one cube

Let $Q_0$ be a cube of side $M^{-1}$. Take
$W(\xi)=(1+|\xi|^2/\lambda^2)^{-2}$ and
$S=\mathbf1_{Q_0}T[W^{1/2}]$. Since
$$
 \int W\,d\xi=4\pi\lambda^3\int_0^\infty
  \frac{r^2\,dr}{(1+r^2)^2}=\pi^2\lambda^3,\qquad
 \|S\|_{\rm HS}^2=(\lambda/M)^3/(8\pi),
$$
$S$ has finite norm before any absorption.
For an amplitude on $Q_0\times Q_0$ consider a representation
$$
 a_0(x,y,\xi)=\int f_\alpha(x)g_\alpha(y)m_\alpha(\xi)\,d\mu(\alpha),
 \qquad \int \|f_\alpha\|_\infty\|g_\alpha\|_\infty
                  \|m_\alpha\|_\infty\,d|\mu|(\alpha)\le H_0 .  \tag{F6}
$$
For products multiply the bounds using product measures, and for
sums add them. All representations used here are measurable sums
and integrals. A term in the compression of $\mathcal K[W a_0]$
is $f_\alpha S m_\alpha S^*g_\alpha$ with multiplication at each
place. Fubini on test functions follows from (F6), finite cube
volume and $W\in L^1$. Hence the compression costs at most
$H_0\|S\|^2$.

Each entry of $\partial_\xi B_h$ has a representation (F6) with
$H_0\lesssim\Delta+\tau$. Indeed, if $a_1(x,\xi)$ and four scaled
spatial derivatives are bounded by $H_1$ for $\xi\ne0$, multiply
in the variable $M(x-x_0)$ by a fixed smooth bump equal to one
on the cube centered at $x_0$, then expand periodically in a larger
box. Integration four times in a largest Fourier coordinate gives
coefficients with individual suprema in $\xi$ bounded by
$C H_1(1+|n|)^{-4}$, summable over $n\in\mathbb Z^3$.
At $x_s$ the exponential factors into modulations of $x$ and $y$
with modulus one. The chord stays in the cube, so averaging in $s$
preserves the bound.

Apply this argument to $\partial_\xi\partial_x U-I_3$ and
$M^{-1}\partial_x\partial_\xi C$ under the two averages in (F4).
The latter uses five spatial derivatives of $\partial_\xi C$ and
has the outside factor $Mh(y)$ of size at most $\tau$.
For the final term expand $\partial_\xi C(x,\xi)$ on the cube and use
$$
 J_h=(2\pi)^{-3/2}\int_0^1\!\int
       i\zeta\widehat h(\zeta)
       e^{is x\cdot\zeta}e^{i(1-s)y\cdot\zeta}\,d\zeta\,ds .    \tag{F7}
$$
The coefficient mass is at most $\tau$. Euler's relation gives
the same representation bound for $B_h/|\xi|$, multiplying only
by components of $\xi/|\xi|$.

Consequently
$$
 s_0=\frac{2\xi\cdot B_h+|B_h|^2}{\lambda^2+|\xi|^2},
 \qquad d_0=\det(I_3+\partial_\xi B_h)-1
$$
have bounds $r_s,r_d\lesssim\Delta+\tau$ in (F6). Use the
bounded multiplier $|\xi|^2/(\lambda^2+|\xi|^2)$ and the cubic
determinant polynomial. Take the two bounds at most $1/10$.
Then
$$
 \frac{W(\Xi)}{W(\xi)}=(1+s_0)^{-2}
  =\sum_{l\ge0}(-1)^l(l+1)s_0^l
$$
converges absolutely in representations (F6). After canceling
the constant, the size of $1-(1+d_0)(1+s_0)^{-2}$ is at most
$(1+r_d)(1-r_s)^{-2}-1<1/2$. Apply (F5) with $g_0=W$ on
$Q_0\times Q_0$. Plancherel for $W(D_x)$ and (F6) give
$$
 \|S\|^2=\|SS^*\|\le 1+\tfrac12\|S\|^2,\qquad
 \|\mathbf1_{Q_0}T[\mathbf1_{\Omega}(\xi/\lambda)]\|
 \le\sqrt2\sup_{\zeta\in\Omega}(1+|\zeta|^2).                   \tag{F8}
$$
The last inequality factors the bounded multiplier
$\mathbf1_{\Omega}(\xi/\lambda)W^{-1/2}$ for any fixed enlarged
annulus $\Omega$. No series in $\lambda h$ has been used.

## Separated cubes and exhaustion

Tile space by disjoint half-open cubes $Q_i$ of side $M^{-1}$,
centers $x_i$, $i\in\mathbb Z^3$. For $Q_i,Q_j$ put
$R_0=M|x_i-x_j|=|i-j|$, now using $j$ as a cube index.
Use the eight independent box variables
$X=(M(x-x_i),M(y-x_j),z,w)$ in a fixed enlargement with
$|z|,|w|\le2$. The phase before substitution is
$$
 \Psi=U(x,\xi)-U(y,\xi)
    +(\tau/M)\big(z C(x,\xi)-w C(y,\xi)\big) .
$$
For $R_0$ above a large fixed constant let
$e=(x_i-x_j)/|x_i-x_j|$, $\mathscr D=M e\cdot\partial_\xi$,
$v_0=\mathscr D\Psi/R_0$. On the enlarged box and annulus,
$$
 v_0=1+O(\Delta+(1+\tau)/R_0)\ge1/2,\qquad
 |\partial_X^\alpha\mathscr D^l v_0|\lesssim1
 \quad (|\alpha|\le10,\ 0\le l\le5).                           \tag{F9}
$$
In the $U$ difference integrate $\partial_x\partial_\xi U$
along the segment. This gains $M|x-y|\lesssim R_0$ after the
first $\mathscr D$. Endpoint derivatives on the segment have
weights $s,1-s$ and can also hit its linear displacement.
The remaining ten box and five scaled frequency derivatives
fit (F2). The corrections use the same orders on $\partial_\xi C$
at either endpoint and carry the factor $\tau/R_0$.

Integrate by parts five times using the amplitude recurrence
$a_0\mapsto-\mathscr D(a_0/(iR_0v_0))$.
There are no boundary terms by smooth annular support.
The resulting amplitude through ten box derivatives is bounded
by $C R_0^{-5}[A_0]_{15}$ by (F9). For bounded $R_0$ keep the
original amplitude. Multiply the amplitude alone by a smooth
box cutoff equal to one on the required ranges, periodize and
expand it in $X$. The coefficients obey
$$
 \sup_\xi|m_n(\xi)|\lesssim[A_0]_{15}
           (1+R_0)^{-5}(1+|n|)^{-10},\qquad n\in\mathbb Z^8 .
$$
This again follows by differentiating in a largest Fourier
coordinate, handling $n=0$ by volume. Now substitute $z_x,z_y$.
Each mode has one factor of modulus one at each endpoint,
with $S_i m_n S_j^*$ between them, where $S_i$ denotes the
annular operator in (F8) on $Q_i$. The sharp input restriction
in this factorization comes after integration by parts.
Absolute summation over $\mathbb Z^8$ gives pair norm
$C[A_0]_{15}(1+|i-j|)^{-5}$. The latter weight sums in
$\mathbb Z^3$ on both rows and columns. Discrete Schur on the
sequence of disjoint spatial $L^2$ norms gives a uniform bound
for all finite unions of input and output cubes.

For compactly supported input, exhaust the output by such unions
and use monotone convergence of squared norms. Extend by density
to prove the paired estimate on the whole space. For $T[\sigma]$
first restrict the output to a finite union. It is then
Hilbert–Schmidt and its product with its adjoint is the compression
with amplitude $\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$,
of seminorm at most $C[\sigma]_{15}^2$. Exhaust again to prove
the first line of (F3). These arguments justify whole space
adjoints and also allow outside bounded multipliers on each side.

## Comparison on the actual chord

Return to the vector parameter $j$ of (F4). Keep $w,j$ independent.
For $\operatorname{supp}G\subset\{b_0\le|\zeta|\le b_1\}$ with
$0<b_0<b_1$, define
$$
 F_G(j)=G_\lambda(\xi)-G(\Xi_{w,j}/\lambda)
                     \det(I_3+\partial_\xi B_c).
$$
Its support and the supports of its derivatives stay in
$b_0/2\le|\xi|/\lambda\le 2b_1$, by the uniform Lipschitz
estimate in (F4). On a fixed enlargement we have
$$
 [\partial_\xi B_c]_{15,*}+[B_c/\lambda]_{15,*}
       \lesssim\Delta+\tau+|j| .                               \tag{F10}
$$
Indeed each scaled endpoint derivative in an average has the
corresponding weight $s$ or $1-s$. The factor of $\tau w$
uses one additional scaled spatial derivative of $\partial_\xi C$,
covered through order 16 in (F2). For the second seminorm use
Euler's formula with the factor $\xi/\lambda$,
$m_*/\lambda=1/P_M\le1$. The vector parameter enters affinely
and its first derivatives in the two symbols have uniformly
bounded corresponding seminorms by (F2).

Take $r=18$ for now. By the mean value formula in $G$ at
$j=0$, the determinant expansion and the product rule,
$$
 \begin{aligned}
 [F_G(0)]_{15}&\lesssim_G\Delta+\tau,\\
 [\partial_j^\alpha F_G(j)]_{15}&\lesssim_G1
                   &&(1\le|\alpha|<r),\\
 |(m_*\partial_\xi)^\beta\partial_j^\alpha F_G(j)|
                   &\lesssim_G1 &&(|\alpha|=r,\ |\beta|\le5).
 \end{aligned}                                                 \tag{F11}
$$
The corresponding derivative counts on $G$ are $16$, $15+r-1$
and $r+5$. The last line uses (F10) at scale $m_*$ throughout,
including the determinant, the affine $j$ coefficients and
the enlarged support. No derivative of $J_h$ enters.

In (F5) with $g_0=G_\lambda$ the actual difference has amplitude
$F_G(J_h)$ at $w=z_y$. Expand at $j=0$ through degree $r-1$.
The constant term costs $C_G(\Delta+\tau)$ by (F11) and
the paired bound. Each degree $l=1,\ldots,r-1$ uses $l$
independent copies of (F7) to place the factors from $J_h$ on
opposite sides of the operator for the Taylor coefficient.
The spatial modulations are isometries on the full $L^2$ spaces
even when frequencies return to the ball. Fubini for bounded
compact test functions is justified by the finite measures
and compact frequency support. Integrating the bounds gives
$C_G\tau^l$ at this degree. The sum is $O_G(\Delta+\tau)$.

For the remainder set
$$
 E_{G,r}=\int_0^1\frac{(1-s)^{r-1}}{(r-1)!}
     D_j^r F_G(sJ_h)[J_h,\ldots,J_h]\,ds
       \quad\text{at }w=z_y .
$$
Its first five scaled frequency derivatives, including order zero,
are $O_G(\tau^r)$ by (F11) since the substituted variables are
frequency independent. For $R=|x-y|>0$, $e=(x-y)/R$, put
$\mathscr D_*=m_*e\cdot\partial_\xi$. The actual phase satisfies
$$
 v_*=\frac{\mathscr D_*(\Phi(x,\xi)-\Phi(y,\xi))}{m_* R}
       =e\cdot(I_3+\partial_\xi B_h)e\ge 1/2,\qquad
 |\mathscr D_*^l v_*|\lesssim1\quad (0\le l\le5)
$$
by (F10). Five integrations by parts as in (F9) for $m_*R\ge1$,
and volume otherwise, give
$$
 |\mathcal K[E_{G,r}]\!(x,y)|
    \lesssim_G\tau^r\lambda^3(1+m_*R)^{-5},\qquad
 \|\mathcal K[E_{G,r}]\|_{2\to2}\lesssim_G\tau^r P_M^3.         \tag{F12}
$$
The Schur cost uses $\lambda^3 m_*^{-3}=P_M^3$ in three
dimensions. At the weaker scale $M$ the corresponding factor
$(\lambda/M)^3$ is unrestricted for fixed $M$, so the estimate
$\tau^8(\lambda/M)^3\lesssim\Delta+\tau$ cannot be used.
For instance one can fix small nonzero launch data at $M=1$
and shorten the interval as $\lambda$ grows, as in the test below.

There is one more power to check at order 18. By (F1) and
$P_M\le 1+M\le2M$, the bound in (F12) after factoring out
$\tau$ costs at most $C_r E^{r-1}M^{3-(r-1)\delta}$.
At $\delta=1/6$ the exponent for $r=18$ is $1/6$. The cruder
absolute bound $C E^{18}$ gives no slice factor. This is a
limitation of that estimate alone. One immediate proof of (F3)
is to repeat (F11)–(F12) with $r=19$, using 33 derivatives of $G$.
Then $3-18\delta\le0$, including equality, and the cost is at
most $C_G E^{18}\tau$.

### Radial estimate at order 18

In fact the same fixed-time remainder satisfies
$$
 \begin{aligned}
 |\mathcal K[E_{G,r}]\!(x,y)|
    &\lesssim_G \tau^r\lambda^3
                (1+m_* R)^{-5}(1+\lambda R)^{-1},\\
 \|\mathcal K[E_{G,r}]\|_{2\to2}&\lesssim_G \tau^r P_M^2 .
 \end{aligned}                                                 \tag{F13}
$$
To check the derivative cost, let $\mathscr R=\xi\cdot\partial_\xi$
and $\mathscr R_0=\zeta\cdot\partial_\zeta$ on profiles.
By homogeneity $\mathscr R F_G=F_{\mathscr R_0 G}$,
since $\Xi_{w,j}$ has degree one and the determinant degree zero.
Consequently $\mathscr R E_{G,r}=E_{\mathscr R_0 G,r}$.
Also $\mathscr R v_*=0$ and
$[\mathscr R,\mathscr D_*]=-\mathscr D_*$.
When $m_*R\ge1$, remove $(m_*R)^{-5}$ and write the resulting
amplitude as $\mathscr L^5 E_{G,r}$ for
$\mathscr L f=-\mathscr D_*(f/(i v_*))$.
Then $\mathscr R\mathscr L^5=\mathscr L^5(\mathscr R-5)$.
Thus the resulting amplitude has two bounded Euler derivatives
at cost $C_G\tau^r$, using (F11) for the three profiles
$\mathscr R_0^a G$, $0\le a\le2$. For $m_*R<1$ use the
original remainder. This uses at most $r+7$ profile derivatives.

Set $\xi=\lambda \rho_0\omega$, $\omega\in\mathbb S^2$,
where $\rho_0$ ranges in a fixed compact subinterval of $(0,\infty)$.
The phase difference is $\lambda \rho_0 R\,f(\omega)$ with
$f(\omega)=e\cdot\Xi(\omega)$.
The two Euler derivatives control two $\rho_0$ derivatives on this
support, including the density $\rho_0^2$. Integrating by parts
twice in $\rho_0$ when $\lambda R|f|\ge1$ gains the bound
$C(1+\lambda R|f|)^{-2}$ relative to the absolute estimate.
For the angular integral use $s=e\cdot\omega$ and longitude
$\theta$, so $d\omega=ds\,d\theta$. The size and first derivative
of $B_h$ on the sphere are $O(\Delta+\tau)$ by (F4).
On $|s|\le1/2$ we have $|\partial_s\omega|\le2/\sqrt3$ and
$\partial_s f\ge1/2$. Outside, $|f|\ge1/4$. Integrating on the
central strip by change of variable and on the complement directly
costs $C(1+\lambda R)^{-1}$, proving the first line of (F13)
for $R>0$. At $R=0$ the volume estimate suffices.
For the second use
$$
 \lambda^3\int_0^\infty
       \frac{R^2\,dR}{(1+m_*R)^5(1+\lambda R)}
   \le \lambda^2 m_*^{-2}\int_0^\infty\frac{s\,ds}{(1+s)^5}
   \lesssim P_M^2 .
$$
In particular $\tau^{18}P_M^2\lesssim
E^{17} M^{2-17\delta}\tau\lesssim E^{17}M^{-5/6}\tau$.
This proves (F3) with the asserted derivative count. The same
argument would suffice with $r=13$, since $2-12\delta\le0$.
At $M=1$ use $P_M\le2$ throughout. At $\tau=0$ the remainder
and all positive degrees vanish identically.

## Sharp input test on exact graphs

Take any admissible spatial plane $p=(0,P,0,0)$, $P\ge0$,
so $\ell=(0,l,0,0)$, $l=P/\sqrt{1+P^2}$. Such a plane exists
in every nonempty card family by taking $P=A_1$. The test
includes $P=0$ when allowed. Set $M=1$ and let $\lambda\to\infty$
dyadically, $\alpha=\lambda^{-1/3}$. Choose a real even Schwartz
function $\varphi$ with $\varphi(0)=1$ and smooth Fourier support
in the ball of radius $1/8$. Write $e=(1,0,0)$ and prescribe
$$
 H_c(x)=2\sin(x^1/2)\varphi(x),\qquad
 H(x)=\tfrac16\sin(6x^1)\varphi(x),\qquad
 F(0)=\alpha(H_c+H),\quad \partial_t F(0)=0 .
$$
Both profiles vanish at zero and have gradient $e$ there.
The spatial cutoff passes $H_c$ and kills $H$ exactly.
The data are compatible and supported at $|\xi|\le8$, with
slope $H^{1+\gamma}$ norm comparable to $\alpha$.
By [L0 energy, (E15) and the paragraph following](L0-02-energy.md)
with its support parameter 4, the degree $j$ solution terms
have support $|\xi|\le8j$ and norm at most
$C\alpha\,2^{1-j}j^{-2}e^{8j|t|}$. These bounds sum in every
spatial order on a fixed sufficiently short symmetric interval.
The solved time system recovers the smooth exact graph,
$E\lesssim\alpha$ and $Q(p+C_p^Tq)\ge Q_p/2$.

Here $A(0)\simeq\alpha$ by finite overlap and reconstruction.
Take $I=J$ symmetric with $0<d_I\le\lambda^{-1}$, shrinking if
needed by continuity to keep $A(t)/A(0)\in[3/4,5/4]$.
Thus zero is a valid common anchor and
$$
 \mathcal J\lesssim d_I\alpha^2,\qquad
 D\lesssim d_I\alpha,\qquad
 \lambda\mathcal J\lesssim\alpha^2,\qquad
 P_M\le2,\qquad \tau(0)\simeq\alpha .
$$
All card hypotheses hold for large $\lambda$.
At the anchor, $v_{\rm t}=\ell_0=0$ and
$v_{\rm sp}=\alpha\partial_x H_c$. The coarse metric has zero mixed
row and slice block
$g_v=I_3+le\otimes v_{\rm sp}+v_{\rm sp}\otimes le+
v_{\rm sp}\otimes v_{\rm sp}$. Hence for both signs
$$
 C(x,\xi)=B_0(x)\cdot\xi,\qquad B_0(x)=g_v^{-1}(le+v_{\rm sp}),
 \qquad \Phi(x,\xi)=\kappa(x)\cdot\xi,\quad
 \kappa(x)=x+\alpha H(x) B_0(x).
$$
The low profile supplies this term even on the horizontal plane.
With $\mathsf A=D\kappa(0)$ we have
$$
 \kappa(0)=0,\qquad \mathsf A=I_3+\beta e\otimes e,\qquad
 \beta=\frac{\alpha(l+\alpha)}{1+2l\alpha+\alpha^2},\qquad
 K_0=\lambda\beta\gtrsim\lambda^{1/3}\to\infty .                 \tag{F14}
$$
Since $\|B_0\|_{C^2}\lesssim l+\alpha$, the derivative of $\kappa$
is $I_3+O(\beta)$ and $|\kappa(x)-\mathsf A x|\lesssim\beta|x|^2$.
All straight interpolants between these maps are global
diffeomorphisms fixing zero, with derivatives $I_3+O(\beta)$,
by contraction. For $P_\kappa w=w\circ\kappa$ change of variables
gives $\|P_\kappa\|\le1+C\beta$ and
$\|P_\kappa^*P_\kappa-I\|\lesssim\beta$.

Take $G=\mathbf1_{\{b_0\le|\zeta|\le b_1\}}$ and write
$\Pi_1=G(D_x/\lambda)$. The actual paired operator is
$P_\kappa\Pi_1P_\kappa^*$ by Fourier inversion, first on compact
test functions. Let $W_0$ be Schwartz with unit $L^2$ norm and
Fourier support in the unit ball. At either $d=b_0$ or $b_1$ put
$$
 r_0=K_0^{-3/4},\qquad
 w(x)=r_0^{-3/2}W_0(x/r_0)e^{id\lambda(1-\beta/2)x^1},
 \qquad w_{\mathsf A}(x)=w(\mathsf A x).
$$
The two frequency centers on the $e$ axis have lengths
$d\lambda(1-\beta/2)$ and
$d\lambda(1+\beta/2-\beta^2/2)$, with radii at most
$2r_0^{-1}=o(\lambda\beta)$. The assertions of band inclusion
or exclusion below therefore hold on the entire supports.
Using the straight interpolants, which preserve distance from
zero up to fixed factors, gives
$$
 \begin{aligned}
 \|P_\kappa w-w_{\mathsf A}\|_2
 &\lesssim\beta\||x|^2\partial_x w\|_2
 \lesssim\beta(\lambda r_0^2+r_0)\lesssim K_0^{-1/2},\\
 \|P_\kappa^*w_{\mathsf A}-w\|_2&\lesssim\beta+K_0^{-1/2},
 \qquad \|w_{\mathsf A}\|_2=(1+\beta)^{-1/2}.
 \end{aligned}                                                 \tag{F15}
$$
At $d=b_1$ we have $\Pi_1 w=w$, $\Pi_1 w_{\mathsf A}=0$.
Thus the difference in (F3) on $w_{\mathsf A}$ is
$w_{\mathsf A}+o_{L^2}(1)$, while $\Delta+\tau\to0$.
The sharp profile even precludes qualitative operator norm
convergence. At $d=b_0$ we have $\Pi_1w=0$ and
$\Pi_1w_{\mathsf A}=w_{\mathsf A}$. If the two comparison
columns used this sharp cutoff, their first-row adjoint on
$w_{\mathsf A}$ would have norm
$\sqrt2\|\Pi_1P_\kappa^*w_{\mathsf A}\|_2=o(1)$.
Testing the projected trace adjoint on $(w_{\mathsf A},0)$
therefore rules out a uniform projected right inverse with this
sharp **input**. A sharp projection on the given data is compatible
with a smooth input plateau.

## Limits and scope

For $q=0$ one has $h=0$ and $\Phi=x\cdot\xi-\epsilon(t-t_*)|\xi|$,
so the multiplier comparison is exact at every time. With a smooth
plateau equal to one on the data band, the flat inverse for rows
$(\lambda\psi,i\partial_t\psi)=(d_0,d_1)$ at $s$ is
$$
 f_\epsilon=\tfrac12 e^{i\epsilon(s-t_*)\rho}
       (\widehat d_0+\epsilon(\lambda/\rho)\widehat d_1)
$$
on the band, extended by zero. For the parallel local test
$F=f(z)$, $a=f_c(z)$, $z=x\cdot\omega_0-t$, put
$V_0=m^{-1}dz$. The identity
$\mathbf g_{v}(V_0,\cdot)=(1+\ell(V_0)f_c')dz$ gives
$u=z+t_*$ in direction $\omega_0$ and
$c=\ell(V_0)/(1+\ell(V_0)f_c')$. Then $u+hc$ is a function
of $z$ with vanishing signed defects. This is a local check of
orientation outside the global Sobolev class.

The conclusion here is (F3) on a single interval with full spatial
outputs. Its proof uses disjoint spatial cubes and an absolutely
summable matrix of pair norms. No angular or dyadic square sum,
time subdivision or accumulation of restart errors is invoked.
The next separate test in [part B](L4.md) is
$\sup_{s\in I}\|\mathcal B_s\mathcal A_s^*-
\mathcal M(D_x/\lambda)\|_{2\to2}\lesssim E+\Delta$
for the actual time and spatial rows. Variable trace inversion,
the forcing estimate and subsequent spacetime control require
their own arguments. This derivation is submitted for independent
review. It uses no M0 estimate.

## Version locators

The L3 inputs are for the smaller coefficient choice in L3-04.
The comparison files supplied methods and tests. All dimension
powers and the two scale estimates for the remainder were
calculated above.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L4](L4.md) | Hypotheses, A, B for the trace convention | 26B8928326BA |
| [Local notation](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [L3 jets](L3-01-jets.md) | (J3)–(J5) | 382B28970234 |
| [L3 rays](L3-02-rays.md) | (R10)–(R11), (R14), (R17)–(R21) | FE54294C0B8B |
| [L3 synthesis](L3-04-result.md) | (1), (4)–(7), (10) and parallel check | 47582C77F0D3 |
| [L0 energy](L0-02-energy.md) | Smooth exact realization, (E15) | 69B891CCC577 |
| [Parent note](../../notes/optics.md) | §§3, 6 | BCDFC94BB001 |
| [Parent optics](../../tex/optics.tex) | opt:comparison, opt:opnorm, opt:flatkernel, opt:separate, opt:chord, opt:jacobian | E42C6EC3A7F5 |
| [Parent operator](../../work/A0-01-operator.md) | (P7)–(P10) | 2343BAC6AF43 |
| [Parent tests](../../work/A0-01-tests.md) | Exact realization and nearly parallel packets at the two edges | 5A6B57B1BA9A |
| [Two-dimensional fixed time](../../tms-2d/tex/fixedtime.tex) | eq:fixed, eq:map, eq:replace, eq:local, eq:sep, eq:gradient, eq:far, eq:modes, eq:remainder | B5D37314BFA5 |
