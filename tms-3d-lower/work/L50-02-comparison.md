# L50-02 · Transverse curl and observation on a time subset

27 December 2026 · [Card](L50.md) · [Article, edition 08](../review/2026-12-26-publication-08-final/main.tex)

**Result.** Assuming the local recovery on the card and its scalar
kernel comparison, both ordinary time bounds follow. The sharp
data can be taken from the flat spacetime average at **any** time
of each closed half. Its quadratic spatial zero controls both
the transverse error and the inverse weights in Lemma 23. The
source coefficient is independent of the band, including on
pieces of length exactly one wavelength.

## Scales and observations

Use (2.2)–(2.4), (2.10)–(2.14) on a smooth exact graph in the
slice preserving chart $y=C_pX=(t,x)$, $q=dF$, $|p|\le A_1$,
$Q_p\ge q_1>0$, $0<|J|\le1$, $q\in C(J,H^\infty)$,
$5/3\le r=1+\gamma\le7/4$, $E=\sup_J\|q\|_{H^r}$ small.
In particular $Q(p+C_p^T q)\ge3Q_p/4$. Use $dx,dt$ and positive
component norms, with $dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$
in the averages. Put $L_p=|p|+E$, $\delta_p=L_p E$.
Use $a=\lambda^{-1}$ for the card's cell length, reserving
$\ell=C_p^{-T}p$ for the plane.

On the original optical interval $I\subseteq J$ of length $d>0$
use (7.1), (7.4)–(7.5), (8.1) and (10.1),
$$
 \lambda=2^j\ge\max(2,M),\quad M=2^k,\quad k\ge0,\quad
 M(1+Md)\le C_0\lambda,\quad
 D^2=Md\mathcal J_k(I),\quad \mathcal V=(\lambda/M)\mathcal J_k(I).
$$
Require $E,D,\mathcal V,\mathcal I(q,I)$ small in the order
specified below. Keep $I$ and the common $t_*\in I^\circ$
with $d\Lambda_k(t_*)^2\le2M\mathcal J_k(I)$ at every restriction.
The aperture $\min(1,(\lambda d)^{-1/2})$ corresponds to radius
$\max(a,\sqrt{d/\lambda})\lesssim_{C_0}M^{-1}$.

Write $p_t\in[2,\infty)$, $1/p_x=1/2-1/p_t$, $\theta=3/p_t$.
For a measurable set $S$ use $O_S(Y)=\|Y\|_{L^{p_t}_S L^{p_x}_x}$,
$W(h)=W_{p_t}(h)$ of (10.6),
$$
 W(h)=
 \begin{cases}
 \lambda\sqrt{\log(1+\lambda h)},&p_t=2,\\
 \lambda^{2/p_t}\min(1,(\lambda h)^{1/p_t}),&p_t>2.
 \end{cases}
$$
Fix a smooth output $\Pi=\pi(D_x/\lambda)$ supported at normalized
radii $[1/2,2]$. For a complex one-form $G$ locally $C^1$ up to
the faces of a closed interval $P$, put
$$
 E_P=\sup_P\|G\|_2,\qquad
 F_P=\|\mathfrak L G\|_{L^1_P L^2_x},\qquad
 \mathcal E_P(G)=E_P+F_P<\infty,\qquad
 \mathfrak L G=(\mathbf D^\alpha G_\alpha,dG).
$$
All six curls enter. By Lemma 4 $G$ is continuous into $L^2$.
After $\Pi$ it is continuous into $L^{p_x}$, including the
spatial supremum. For fixed graph, $I,\lambda,\Pi,p_t$ define
$$
 \mathfrak S=\sup_{K,G,S'}
 \frac{O_{S'}(\Pi G)}{W(|S'|)\mathcal E_K(G)}
$$
over all closed subintervals $K\subseteq I$ of positive length, all such $G$
without frequency restriction and measurable $S'\subseteq K$
with positive denominator. It is finite **before** comparison.
Bernstein gives $C\lambda^\theta |S'|^{1/p_t}E_K$ above and
$x/\log(1+x)\le1+x$, so $\mathfrak S\lesssim(1+\lambda d)^{1/p_t}$.
For zero measure, including the empty set, or zero energy the
assertion holds directly.

## From local recovery to an averaged one-form

Take a closed piece $P\subseteq K$ and $S\subseteq P^\iota\cap S'$,
where $\iota=+1$ on the earlier closed half and $-1$ on the later.
If $|P|<a$, Bernstein costs $C W(|S|)E_P$. For $|P|\ge a$ use
the averages of (6.10)–(6.15) with $J=P$ and set
$$
 H_*^\iota=e^{-T}\mathcal T_j^\iota(e^TG),\qquad
 Z^\iota=\mathcal T^0 G .
$$
Suppress $\iota$ within a half. The input time satisfies
$a/64<\iota\tau<a/8$ throughout the support, strictly inside
$P$ even at $|P|=a$. Keep both definitions at the midpoint.

For a cell $C_b$ of a uniform grid of length $a$ meeting $P$ let
$W_b=(C_b+[-4a,4a])\cap P$, $\omega_{jb}=a\min_{W_b}\Lambda_j$.
The intervals $W_b$ have bounded overlap and length between
$a$ and $9a$. Consequently
$\sum_b\omega_{jb}^2\lesssim a\int_P\Lambda_j^2\lesssim\mathcal I(q,P)$
by (7.3). The local inverse in the card is dominated by convolution
with a single scaled integrable kernel, even when evaluated with
parameters depending on $x$. Young's inequality on $|G|^2$ gives
$\|\mathcal A_a G\|_{p_x}\lesssim\lambda^\theta\|G\|_2$.
Thus at $t\in C_b\cap P^\iota$ the error in replacing
$\Pi G$ by the local inverse applied to $\Pi H_*$ costs at most
$$
 C\lambda^\theta\left(
 L_p\omega_{jb}E_P+\int_{W_b}\|\mathfrak L G(s)\|_2\,ds\right)
$$
in $L^{p_x}$. Here $\mathcal H=(-\varrho\mathbf D^\alpha G_\alpha,
(dG)_{0i})$ in the recovery has uniformly bounded coefficients.
The source integrals sum to $O(F_P)$. Use
$\ell^{p_t}$ bounded by $\ell^2$ on the cells and
$\lambda^\theta\min(a,|S|)^{1/p_t}\lesssim W(|S|)$. This gives
$$
 O_S(\Pi G)\lesssim O_S(\Pi H_*)+
 W(|S|)\big(L_p\sqrt{\mathcal I(q,P)}E_P+F_P\big).                 \tag{1}
$$
Only observation is restricted to $S$. Every source integral
includes times between observations.

**Extension of the averaged source calculation.** Lemma 16,
(6.17)–(6.19), is stated for the scalar components of $\Theta$.
For unrestricted $G$ one needs the following replacement,
$$
 \sup_{P^\iota}\|H_*\|_2\lesssim E_P,\qquad
 \sup_{P^\iota}\|H_*-Z\|_2\lesssim\delta_p E_P,\qquad
 \|\mathfrak L H_*\|_{L^1_{P^\iota}L^2_x}
 \lesssim F_P+\mathcal I(q,P)E_P .                                \tag{2}
$$
The first two bounds follow from (6.15), (2.14) and integration
in the displacement $h=(\tau,z)$ of volume $O(a^4)$.
For $g_c=G(e_c)$ the combinations before averaging are
$$
 \begin{aligned}
 m^{cd}e_c g_d&=\mathbf D^\alpha G_\alpha+
                         m^{cd}G(\mathbf D_{e_c}e_d),\\
 e_cg_d-e_dg_c&=dG(e_c,e_d)+G([e_c,e_d]).
 \end{aligned}
$$
Apply $\mathcal T$, commute each $e_c$ using (6.14) including
the input divergence, and subtract the corresponding connection
and bracket terms for $H_*$ by (6.19). The full bound (2.13)
and zero torsion cost $CB^2$ times the undifferentiated form
at each end. In (6.15) the integrals over $P^\iota$ at fixed
$h$ of $B(t)^2$, $B(t+\tau)^2$ on the support, and
$a^{-1}\mathcal I(q,[t,t+\iota a/8]_*)$ cost at most
$\mathcal I(q,P)$ times $1,1,1/8$, respectively. Take the
spatial norm at fixed $h$, integrate in time, then in $h$.
This proves (2) directly. No estimate for translated derivatives
of an arbitrary $G$ has been assumed. The kernels have compact
local input support and a strict time margin, so $H_*$ is locally
$C^1$ through both faces of its half.

## Direct use of spatial curl at both comparison times

At any $s\in P^\iota$, even either face, (6.10) and evenness give
$$
 Z(s)=p_*(aD_x)\int\zeta(\sigma)G(s+\iota a\sigma)\,d\sigma,\qquad
 p_*(\eta)=|\eta|^2\int g_*(z)e^{-\mathrm i z\cdot\eta}\,dz .
$$
This is the flat spacetime average, with actual translated inputs.
Only the spatial factor of (6.26) is used. Put $\rho_0=|\eta|$.
We have $|p_*|\lesssim\min(\rho_0^2,\rho_0^{-2})$,
so $|p_*|/\rho_0$ and $|p_*|/\rho_0^2$ are bounded. For the
orthogonal transverse projection $P_\perp(\xi)$ on spatial
vectors, $|\xi|^2|P_\perp z|^2=\sum_{i<l}|\xi_i z_l-\xi_l z_i|^2$
at $\xi\ne0$. Plancherel and the change of time variable yield
$$
 \|P_\perp Z_{\rm sp}(s)\|_2
 \lesssim a\int\zeta(\sigma)
   \|d_xG_{\rm sp}(s+\iota a\sigma)\|_2\,d\sigma
 \lesssim F_P .                                                    \tag{3}
$$
For each fixed $s$ the bad input times for spatial curl have
null preimage under this affine map. Only the integrated curl
norm is needed. Both transverse directions are included.

Choose $s_+\in P^+$ and $s_-\in P^-$ arbitrarily. They may
coincide at the midpoint, where the two sets of data can differ.
Let $\mathsf P$ be the sharp band at normalized radii
$[b_0,b_1]$, $0<b_0<1/4$, $b_1>4$. For $s=s_\iota$ take
$$
 w_1=\mathsf P Z_0(s),\qquad
 w_0=-\mathrm i |D_x|^{-2}D_x\cdot\mathsf P Z_{\rm sp}(s),\qquad
 d_s=(\lambda w_0,\mathrm i w_1).
$$
Thus $\partial_x w_0=(1-P_\perp)\mathsf P Z_{\rm sp}(s)$.
Writing $D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on this band,
$$
 \begin{aligned}
 \|(1-\mathsf P)Z(s)\|_2&\lesssim (b_0^2+b_1^{-2})E_P,\\
 \sum_{m=0}^2\|D_0^{-m}d_s\|_2&\lesssim E_P,\\
 \|H_*(s)-(w_1,\partial_x w_0)\|_2
 &\lesssim F_P+(\delta_p+b_0^2+b_1^{-2})E_P .
 \end{aligned}                                                     \tag{4}
$$
The spatial gradient inverse with the factor $\lambda$ costs
$|p_*|/\rho_0$ on the first entry. The weighted velocity costs
$|p_*|/\rho_0^m$ on the second. The first line covers the
entire complement, including any part of the ball it contains.
All constants through (4) are independent of the band.

The flat test in [L24, §5](../tex/transfer.tex) explains the
strength of (3). Choose a nonzero divergence-free Schwartz
vector $g$ supported in Fourier space in the observed annulus.
The field $\lambda^{3/2}g(\lambda x)$ with zero time component, cut off
at $a/2$ and unchanged before $a/4$ on $[0,1]$, has transverse
average of order one at the left face and $F_P$ of order one.
It disproves the extra factor $(b_0\lambda |P|)^{-1}$ there
for fixed $b_0$ as $\lambda\to\infty$. Equation (3) needs only
the unscaled $F_P$. The equal source subdivision below supplies
smallness. Without spatial curl in $F_P$, a time independent
version would give zero source and order $\lambda^{3/2}$ in
$L^2_t L^\infty_x$ for a nonzero projected profile.

## The operator and the unrestricted remainder

On $\mathbf g_v$ for $v=dA$, $A=\mathsf S_k F$, take
$u(t_*,x,\omega)=x\cdot\omega$, $L'_v=H_vdu$ future directed,
$b_v^{-1}=-T_vu$, $b_v L'_v=T_v+N_v$. Use $c=(\ell+v)(L'_v)$,
$h=F-A$ and both signs as in (7.19)–(7.22). Fix a real radial
smooth profile $\vartheta$ supported in an annulus away from
zero and equal to one on the entire sharp band. With $\rho=|\xi|$
and $d\xi=\rho^2d\rho\,d\omega$ use
$$
 \psi_f=(2\pi)^{-3/2}\lambda^{-1}\sum_{\epsilon=\pm1}
 \int e^{\mathrm i\epsilon\rho (u+hc)(t,x,\epsilon\xi/\rho)}
       \vartheta(\xi/\lambda)f_\epsilon(\xi)\,d\xi .
$$
Each gradient row has factor
$\mathrm i\epsilon(\rho/\lambda)d(u+hc)$ inside the integral
in place of $\lambda^{-1}$. In particular $h\,dc$ is retained.
On the plane the phases are $x\cdot\xi-\epsilon\rho(t-t_*)$.
The full sphere is already included in Proposition 25, via
the $C^1_\omega$ estimates (7.20), Lemma 20, the same-sign
strip (10.2) and two radial derivatives in (10.8). The scaled
symbol estimates in (8.4)–(8.6), (9.3)–(9.8) use nine
derivatives for the columns and ten for the smooth multiplier
comparison. These operator inputs are essential beyond the
pointwise phase defect.

Use $\mathcal A_s f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(s)$,
$\mathcal B_s f=(\mathcal A_s f,\partial_x\psi_f(s))$.
With $\Pi_l=\mathsf P$ in $l$ components and
$\eta_*=C_\vartheta(E+D)\le b_0^2$, Lemma 23 gives
$$
 \mathcal G_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2
       \ge 2D_0^2-\eta_* I_2\ge D_0^2,\qquad
 f_s=\mathcal A_s^*\Pi_2\mathcal G_s^{-1}d_s .
$$
The direct sum in $L^2_\xi$ pairs only like signs. The inverse
is on the sharp subspace. While the general input estimate
costs $b_0^{-1}$, here
$$
 \|f_s\|_2^2=\langle d_s,\mathcal G_s^{-1}d_s\rangle
       \le\|D_0^{-1}d_s\|_2^2\lesssim E_P^2 .
$$
The last inequality in (9.9) and (4) give leakage at most
$C\eta_* E_P$ in all five rows off the band. On it the data
and spatial gradient match exactly. By (9.2), (10.7),
$$
 \|\square_{\mathbf g}\psi_{f_s}\|_{L^1_I L^2_x}
       \lesssim_\vartheta(D+\mathcal V)E_P,\qquad
 O_S(\Pi d\psi_{f_s})\lesssim_{\vartheta,\pi,p_t}W(|S|)E_P .
$$
Here $\Pi$ has uniformly bounded spatial kernel in $L^1$.
No sharp multiplier acts on the mixed norm. Nor is a projection
made on the forcing.

The gradient is locally $C^1$ up to the faces by compact label
support and smoothness, as in Proposition 22. Hence
$R=H_*-d\psi_{f_s}$ belongs to the class of the supremum on
$P^\iota$, with $\mathfrak L R=\mathfrak L H_*-
(\square_{\mathbf g}\psi_{f_s},0)$. Apply (3.2) from $s$ in
both directions, using the actual shifted slices and
$e^{C\mathcal I(q,I)}\lesssim1$. Equations (2)–(4) give
$$
 \begin{aligned}
 \mathcal E_{P^\iota}(R)&\le C F_P+\beta_* E_P,\\
 \beta_*&=C\big(b_0^2+b_1^{-2}+\delta_p+\mathcal I(q,I)\big)
             +C_\vartheta(E+D+\mathcal V).
 \end{aligned}                                                     \tag{5}
$$
This includes the ball and every high return in $R$. The
coefficient of $F_P$ remains independent of the band.

## Source subdivision and absorption

Fix an integer $N$. Split $K$ into $N$ consecutive positive
length closed pieces with $F_P=F_K/N$, by the continuous
cumulative integral, using equal lengths if $F_K=0$. This
counts any number of separated bursts in exactly the same way
as one concentrated burst. On each half take $S=S'\cap P^\iota$.
Equations (1), (5), monotonicity of $W$ and the short case give
$$
 O_S(\Pi G)\le W(|S'|)
 \left(C_\vartheta\mathcal E_K(G)
       +C\mathfrak S(F_K/N+\beta_* E_K)\right).
$$
On the $2N$ halves the $p_t$ powers add, as common endpoints
have measure zero. Bounding this sequence norm by its square
norm gives
$$
 \mathfrak S\le C_\vartheta\sqrt{2N}
    +C\left(\sqrt{2/N}+\sqrt{2N}\,\beta_*\right)\mathfrak S .       \tag{6}
$$
Choose $N$ first to make the source coefficient less than $1/6$.
Choose $b_0,b_1$ next so the first two terms of $\beta_*$ cost
less than $1/6$ after multiplication. Fix the smooth plateau.
Then diminish the thresholds for $E,D,\mathcal V,\mathcal I(q,I)$
to meet all previous hypotheses including the inverse condition
and make the remaining cost less than $1/6$. The single
supremum now absorbs. Constants may depend on $A_1,q_1,C_0$,
the fixed profiles and $p_t$, uniformly in $\lambda,M$ and
higher norms. This argument never transports comparison data
across cuts. There are at most $2N$ independent lifts in (6).

Compared with [L24, Lemma 2](../tex/transfer.tex) and
[L24-04, step 3](L24-04-result.md), taking data of $Z$ replaces
the selection by averaging the curl of $H_*$. In particular
there is no intermediate regime $1\le\lambda|P|<b_0^{-1}$
requiring a band dependent Bernstein estimate.

## The low scalar column and coordinate entries

Write $D_j=\mathfrak D_j(K)$ as in (6.1), with
$b_l(K)=\mu_l\sup_K\|q_l\|_2+
\sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2$.
Now use (4.4), (4.7), (4.11)–(4.12), (4.17) and (5.3)–(5.5).
The estimates for $\mathcal S$ here use the densitized choice
$\mathcal F=\varrho\mathcal S$. At an observation time $t$
take $w^0=\mathsf S_{j-4}w(t)$ for $j\ge4$ and zero otherwise.
Hold this entire spatial function fixed in time. Then for
$s\in K$, $|s-t|\le9a$,
$$
 \|w(s)-w^0\|_2+a\|\partial_x w^0\|_2\lesssim D_j,\qquad
 \|\Pi(\varrho\mathcal S)(s)\|_2\lesssim B(s)^2D_j .               \tag{7}
$$
The high pass, the scaled low derivative and each time difference
on the $l$th increment of $w$ cost $C\min(1,a\mu_l)b_l(K)$.
For the densitized source use one spatial derivative on increments
below the observation scale and the value above. No support of
the increments is needed.

For $|K|\ge a$ return to the cell construction on $K$. The local
recovery must also be used for the scalar column. One cannot
simply insert $\Theta(\cdot,e_b)$ into the unrestricted estimate
and replace its energy by $D_j$. With $w$ now one column put
$g=w-w^0$ and
$$
 C^\alpha W=\varrho\left(-m^{cd}e_c^\alpha W_d,\,
                 e_0^\alpha W_i-e_i^\alpha W_0\right).
$$
For $\mathcal S'$ the negative trace and the $0i$ curls of (4.4),
$$
 \partial_\alpha(C^\alpha g)
   =\varrho\mathcal S'+(\partial_\alpha C^\alpha)g
                          -C^l\partial_l w^0 .                     \tag{8}
$$
The middle term is bounded in $L^2$ by $CB^2 D_j$, since
$\partial_\alpha(\varrho e_c^\alpha)=\varrho\operatorname{div}_{\mathbf g}e_c$.
This avoids a large coefficient times the full low column.
The first term has the same bound after projection by (7).
At the flat values the frozen matrices are exactly the ones
in the card's four-mode recovery. For a frozen value $C_*^\alpha$
keep the density variable
$\Pi g+(C_*^0)^{-1}\Pi((C^0-C_*^0)g)$ at both ends.
The projection kills $C_*^l\partial_l w^0$ by support.
The variation of $C^l$ costs $C L_p\omega_{jb}$ in the local
square mean by the card's freezing, against
$\mathcal A_a(\partial_x w^0)$. Its integral costs the additional
factor $O(a)$. For the scalar average of $w^0$, both kernels
have zero integral. Their difference thus pairs with
$w^0(y+z)-w^0(y)$ of local square mean at most
$Ca\mathcal A_a(\partial_x w^0)$, by integration on the segment.
The frozen convolution of $w^0$ vanishes after projection.
These are precisely the changes to the scalar use of recovery.
Consequently
$$
 \|\Pi w(t)\|_{p_x}\lesssim\|\Pi\mathcal T w(t)\|_{p_x}
 +\lambda^\theta\big(L_p\omega_{jb}+\mathcal I(q,W_b)\big)D_j .
                                                                     \tag{9}
$$
Lemma 16 applies now with $J=K$ and its local interval equal
to $K^\iota$. The enlargement stays in $K$. Thus
$\widetilde G_{c'}=e^{-T}\mathcal T w_{\cdot c'}$ is locally smooth
through its half and has $\mathcal E_{K^\iota}$ at most
$C(1+\mathcal I(q,K))D_j$. Freeze the factor $e^T$ inside
$\Pi(e^T\widetilde G_{c'})$, paying at most
$C\lambda^\theta L_p\omega_{jb}D_j$ by the local mean bound.
Use (6) on each of these four covectors on each half, with
the same optical parameters. Even $|K|=a$ works since these
new observations can be on halves shorter than $a$. The errors
in (9) sum as in (1), using also
$\sum_b\mathcal I(q,W_b)\lesssim\mathcal I(q,K)$.

**An ordinary time simplification.** For the return to coordinates
one can use the instantaneous $\Lambda_j(t)$ in the low term.
Write $Cw$ for any of $(\Theta(\cdot,e_b))_b,w,\Theta,\partial q$
by (5.3). For $j\ge4$, (5.5) gives
$$
 \|(1-\mathsf S_{j-4})C\|_2
 \lesssim L_p\sum_l\min(1,(a\mu_l)^2)\|q_l(t)\|_2
 \lesssim L_p a D_j .
$$
Indeed the constant part disappears and two spatial derivatives
are available for each coefficient increment. Also
$\|w^0\|_\infty\lesssim\Lambda_j(t)$. To see this write
$w=\mathsf F(q,e)\partial_x q$ and use $\|\partial_x\mathsf F\|_3
\lesssim1$ from (2.14), the proof of Proposition 2 and smooth
composition. For $l\le j$ the cost is $C\mu_l d_l(t)$.
For $l>j$ move the derivative onto the low kernel or onto
$\mathsf F$. The kernel costs $C\lambda$ respectively in
the differentiated $L^1$ norm and undifferentiated $L^{3/2}$
norm, giving $C\lambda d_l(t)$. The product
$(\mathsf S_{j-4} C)w^0$ has frequencies at most $\lambda/4$.
Therefore
$$
 \|\Pi(C w^0)(t)\|_{p_x}\lesssim
             \lambda^\theta L_p a\Lambda_j(t)D_j .                 \tag{10}
$$
Use $\sup_K a\Lambda_j\lesssim E$ by (4.3) and
$\int_K(a\Lambda_j)^2=a\mathcal J_j(K)\lesssim a\mathcal I(q,K)$
by (7.3). Raising to $p_t$ and bounding $p_t-2$ factors by
the supremum, or using the supremum throughout, yields
$$
 \lambda^\theta\|a\Lambda_j\|_{L^{p_t}_{S'}}
 \lesssim\lambda^\theta\min(a,|S'|)^{1/p_t}\lesssim W(|S'|).
$$
This step uses ordinary Lebesgue time. The stronger cell
minimum estimate for $w^0$ in [L24, eq:trf-low](../tex/transfer.tex)
is unnecessary here. On $C(w(t)-w^0)$ freeze $C$ in the
projection, costing the already treated
$C'\lambda^\theta L_p\omega_{jb}D_j$ by (7) and the local
mean bound. Its frozen term uses $\Pi w(t)$.

The same decomposition without freezing gives
$\|\Pi(Cw)(t)\|_2\lesssim D_j$ on every interval by (7)
and (10) with the spatial $L^2$ norm in place of $L^{p_x}$
and $\theta=0$. This covers $|K|<a$ by Bernstein. For $j<4$
the full column already costs $CD_j$ in $L^2$. Recover
$\lambda\Pi q$ from $\Pi\partial_xq$ by the row
$-\mathrm i\zeta^T/|\zeta|^2$ at $\zeta=\xi/\lambda$ on a
smooth annular enlargement. This has uniform $L^1$ kernel.
The unit ball uses direct Bernstein with cost
$C|S'|^{1/p_t}D_0(K)$ including the undifferentiated slope,
or $C|S'|^{1/p_t}E_K$ for an arbitrary one-form.

This proves
$$
 O_{S'}(\Pi G)\lesssim W(|S'|)\mathcal E_K(G),\qquad
 O_{S'}(\Pi V_j)\lesssim W(|S'|)D_j(K)
$$
for the array of the card. In particular division of the last
row by $\lambda$ **before** squaring gives
$$
 \lambda\|P_jq\|_{L^2_K L^\infty_x}^2
 \lesssim\lambda\log(1+\lambda |K|)D_j(K)^2 .                      \tag{11}
$$

## Checks against the subsequent uses

* [Counting](../tex/counting.tex), eq:cnt-times and eq:cnt-finite,
  uses the two ordinary time estimates. On $N_j$ admissible
  optical intervals with total length $h$ the squared factor
  at two is at most $\lambda^2 N_j\log(1+\lambda h/N_j)$ by
  concavity. Above two the $p_t$ powers sum to at most
  $\lambda^2\min(N_j,\lambda h)$. Both use the monotonicity
  of the right norms under restriction. No Lorentz bound is
  being inferred here.
* [Higher energy](../tex/higher.tex), eq:hi-observe and
  eq:hi-others, takes $1/p_t=1/3$ or $28/p_t\in\{8,9,11,12,13\}$
  on the contracted one-forms and $\mu_j q_j$ as indicated
  there. [Construction](../tex/construction.tex) uses counting
  and the higher energy estimates. [Jacobi](../tex/jacobi.tex),
  eq:jac-block and eq:jac-shift, needs $28/p_t\in\{7,8,9\}$ on
  graph entries and $\{11,12,13\}$ for $dZ$, with $Z$ locally
  $C^2$, $Z(t)\in L^6$ and $\mathcal E_K(dZ)<\infty$. It then
  inverts the spatial derivative only on annuli. The $Z$ ball
  there uses $L^6$ and does not require $Z(t)\in L^2$. A single
  threshold handles this finite set. On a low block $\mu_l$
  the naive cost $\mu_l^\theta b_l$ relative to
  $\lambda^\theta(\mu_l/\lambda)b_l$ is
  $(\lambda/\mu_l)^{1-\theta}$, unbounded for $p_t>3$.
  This is why (7)–(9) are needed.

**Scope.** Independent operator calculation with the local
inverse and freezing supplied as hypotheses. The first local
input outstanding in edition 08 is the card's pointwise
recovery, including the scalar kernel comparison used in (9).
[L50-01](L50-01-recovery.md), (2), (5)–(8) and the intervening
scalar kernel comparison, supplies these inputs separately.
Conversely (6) here after absorption gives its (18), so its
alternative constant subtraction in (11)–(17) also suffices.
After that input the first unproved count in the article is
$N_j\lesssim 1+\lambda^{1/3}R_j$ with
$\|R\|_{\ell^{3/2}}\lesssim h^{1/3}\mathcal I(q,K)^{2/3}$
for a common $K$, as in eq:count-outline. No bootstrap
improvement, solution construction or endpoint claim enters
this calculation.

