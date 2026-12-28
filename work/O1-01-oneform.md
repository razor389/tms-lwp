# O1-01 · A spatial output estimate for one-forms

21 December 2026 · [Graph averages](F2-01-frame.md) · [Frozen wave formula](F2-01-transfer.md) · [Operator](O1-01-operator.md) · [Initialization](O1-01-initialization.md) · [Dispersion](O1-01-dispersion.md)

## Result

Use the smooth minimal graph of [O1-01](O1-01.md) in the original
coordinates on $[0,1]\times\mathbb R^3$, with
$\|q=d\phi\|_{L^\infty_t H^{7/4}_x}\le\epsilon$ and
$B(t)=\|q(t)\|_{B^{1/2}_{\infty,2}}$. Let $\lambda=2^j\ge1$ and
$$
 P_\lambda=p_0(D_x/\lambda),\qquad
 p_0\in C_c^\infty(\mathbb R^3\setminus\{0\}),\qquad
 |I|,\ X_I=\int_I B(t)^2\,dt\le\delta\lambda^{-1/3}.
$$
Here $I\subset[0,1]$ is a closed interval and $j\ge0$ is an integer.
For a real or complex spacetime one-form
$F$ write
$$
 \mathcal L F=(\mathbf D^\alpha F_\alpha,dF),\qquad
 E_J(F)=\sup_{t\in J}\|F(t)\|_2+\|\mathcal L F\|_{L^1_J L^2_x}.
$$
The exterior derivative includes the mixed time components. Use positive
coordinate norms and $dx$ for spatial norms. For sufficiently small
$\epsilon,\delta$, every closed $J\subset I$ and every locally $C^1$
one-form on $J\times\mathbb R^3$ with finite $E_J(F)$ satisfy
$$
 \boxed{\displaystyle
 \|P_\lambda F\|_{L^2_J L^\infty_x}
 \lesssim \lambda\sqrt{\log(2+\lambda |J|)}\, E_J(F).} \tag{W1}
$$
The constant and thresholds are uniform for a fixed bounded set of
smooth profiles with support in a common compact annulus. In particular
one can replace the dyadic frequency by a comparable frequency by
rescaling the profile and adjusting $\delta$ by a fixed factor.
The unit block with support including zero satisfies the same inequality
at $\lambda=1$ by Bernstein. A singleton interval costs zero.

Two ingredients in the proof have different regularity requirements.
The comparison wave uses both oscillatory signs with annular **input**.
The graph average uses only energy and an integrable divergence and
curl of $F$. We keep the original **output** projection $P_\lambda$
throughout the argument. In particular the error field need not have
any prescribed Fourier support.

## Energy and the comparison wave

For any $s\in J$, the current with multiplier $Y_0$ in
[F0-01 (1)](F0-01.md) gives
$$
 \sup_{t\in J}\|F(t)\|_2\lesssim
 \|F(s)\|_2+\|\mathcal L F\|_{L^1_J L^2_x}. \tag{W2}
$$
Indeed [F1-01 (3)–(4)](F1-01.md) with weight one gives an energy
comparable to $\|F(t)\|_2^2$, with slice measure $d\mu_g$ and spacetime
measure $dV_{\mathbf g}=n\,dt\,d\mu_g=\sqrt Q\,dt\,dx$. Its derivative
in absolute value is bounded by
$C(B^2\|F\|_2^2+\|\mathcal L F\|_2\|F\|_2)$ since $n\simeq1$.
Spatial exhaustion is justified by the finite energy supremum. Apply
Gronwall to the regularized square root in both time directions, using
$X_I\le1$. Use real and imaginary parts for complex forms.

Fix temporarily $0<a_0<1<A_0$ and a smooth radial cutoff equal to one
on $a_0\lambda\le|\xi|\le A_0\lambda$, supported in a slightly larger
annulus. For scalar data $(w_0,w_1)$ in this band at any $s\in I$, put
$D_0=\lambda\|w_0\|_2+\|w_1\|_2$. By
[the trace estimate (I5)](O1-01-initialization.md),
[the wave error (P1)](O1-01-operator.md) and
[the dispersive estimate (S1)](O1-01-dispersion.md), there is a scalar
$\psi_{\mathfrak f}=\lambda^{-1}(T_+\mathfrak f_++T_-\mathfrak f_-)$
such that for every subinterval
$J'\subset I$ containing $s$,
$$
 \begin{aligned}
 \|d\psi_{\mathfrak f}(s)-(w_1\,dt+d_x w_0)\|_2+
       \|\square_{\mathbf g}\psi_{\mathfrak f}\|_{L^1_{J'} L^2_x}
   &\le o_{a_0,A_0}(1)D_0,\\
 \|d\psi_{\mathfrak f}\|_{L^2_{J'} L^\infty_x}
   &\le C_{a_0,A_0}\lambda\sqrt{\log(2+\lambda |J'|)}\,D_0 .
 \end{aligned} \tag{W3}
$$
Here $o_{a_0,A_0}(1)\to0$ as $\epsilon+\delta\to0$ for fixed band
and cutoff. In fact (I5) gives
$\|\mathfrak f\|_2\lesssim_{a_0,A_0}D_0$. For the length in (W3)
apply Young's inequality to (S6) restricted to $J'\times J'$.
The input amplitudes are the radial cutoff, with phases
$\pm|\xi|v(t,x,\pm\xi/|\xi|)$ for the corrected future family at
$M\simeq\lambda^{2/3}$. The bound for (P1) on $I$ tends to zero
because $(M|I|X_I)^{1/2}\lesssim\delta$ and
$(\lambda/M)X_I\lesssim\delta$. All of (W3) uses the full spatial
output. The initialization time $s$ can differ from the optical anchor.
For the logarithm with $|J'|$, restrict (S6) in both times to $J'$
before applying Young's inequality. The phase stays fixed on $I$.

## A finite constant and an inner convolution

Let $\mathfrak S$ be the supremum of
$\|P_\lambda F\|_{L^2_J L^\infty_x}/E_J(F)$ over all nondegenerate
closed $J\subset I$ and forms as above with $0<E_J(F)<\infty$.
Bernstein gives $\mathfrak S\lesssim\lambda^{3/2}|I|^{1/2}$ before
any improvement. We will absorb a small multiple of this same constant.

Write $r=\lambda^{-1}$. Choose one spatial profile $\psi$ of compact
support and integral zero so that
$$
 P_r^\psi F(t,x)=\int \psi(z)F(t,x+rz)\,dz,\qquad
 \|P_\lambda F\|_{L^2_J L^\infty_x}
 \le \tfrac43\|P_\lambda P_r^\psi F\|_{L^2_J L^\infty_x}. \tag{W4}
$$
Indeed take the Schwartz kernel in this convention for a smooth
annular multiplier equal to one on $\operatorname{supp}p_0$ at unit
scale. Truncate on a large fixed ball and restore zero mass by
subtracting a smooth bump of the required integral. Make the $L^1$
error at most $1/4$ and commute both convolutions with $P_\lambda$.
The radius of $\psi$ is now fixed. The supports in the graph averages
and the lower bound on the length of an interval used below may depend
on this radius.

## Transfer of an arbitrary one-form

Fix a piece $J\subset I$ with $r\le c_* |J|$, where $c_*>0$ is
sufficiently small for the fixed kernels. Treat each half $J'$ of $J$
separately, with forward averaging on the first and backward averaging
on the second. Use $E=E_J(F)$ and the normalized frame $Z$, coframe
$\zeta$, truncated frame $Z^{(j)}$ and immersion $X$ of
[F2-01-frame (F1), (F7)](F2-01-frame.md). Define
$$
 f_a=F(Z_a),\qquad F=f_a\zeta^a,\qquad
 \mathcal P_Z f=(m^{ca}Z_c f_a,\ Z_c f_a-Z_a f_c).
$$
Then $\mathcal P_Z f=\mathcal S$ with
$|\mathcal S|\lesssim|\mathcal L F|+B^2|F|$, by metric compatibility,
the torsion-free connection and $|\mathbf D Z|\lesssim B^2$.

For each fixed smooth profile $K$ supported in the allowed
spacetime region of (F7), use the mass-subtracted operator
$\mathcal T_j[K]$ there, formed on $J$ with output in $J'$. Put
$$
 G_K=(\mathcal T_j[K]f_a)\,\zeta^a .
$$
For the fixed support and normalizing profile,
$$
 \begin{aligned}
 \sup_{J'}\|G_K(t)\|_2&\lesssim \|K\|_{C^1} E,\\
 \|\mathcal L G_K\|_{L^1_{J'} L^2_x}
 &\lesssim \|K\|_{C^1}
       \big(\|\mathcal L F\|_{L^1_J L^2_x}+X_J E\big).
 \end{aligned} \tag{W5}
$$
For the first line both normalized averages have a majorant
$C r^{-4}\mathbf 1_{|R-P|\le Cr}$ in coordinates $P=(t,x),R=(t',y)$.
For the second, commute $\mathcal P_Z$ through $\mathcal T_j[K]$.
The average of $\mathcal S$ is bounded by its $L^1_J L^2_x$ norm
times $C\|K\|_{C^1}$ by this majorant. In
[the commutator (F8)–(F9)](F2-01-frame.md), bound both terms of
$f(R)-A_j f(P)$ by the spatial energy supremum after applying the box
majorants and Minkowski. This costs
$C\|K\|_{C^1}(B(t)^2+\mathfrak b_j(t))E$ at time $t$, where
$\mathfrak b_j(t)=r^{-1}\int_{J\cap\{|t'-t|\le Cr\}}B(t')^2\,dt'$.
Its time integral costs $C\|K\|_{C^1}X_J E$. Reconstruction adds at
most the same amount by the bound on $\mathbf D\zeta$. This proof
uses no positive Sobolev index of the form.

### Freezing the density together with the components

At $P$ freeze $\mathsf Z=Z^{(j)}(P)$ and let
$\widehat Z_c=\mathsf Z_c^\alpha\partial_{R^\alpha}$. Use
$w_a=\sqrt Q\, f_a$. For each scalar component the exact identity is
$$
 \widehat Z_c w_a
 =\sqrt Q\, Z_c f_a+
 \partial_{R^\alpha}\big((\mathsf Z_c^\alpha-Z_c^\alpha(R))w_a\big)
 +(\operatorname{div}_{\mathbf g} Z_c) w_a . \tag{W6}
$$
This follows from
$\partial_\alpha(\sqrt Q Z_c^\alpha)=\sqrt Q\operatorname{div}_{\mathbf g}Z_c$.
The density is needed here because the bare coordinate divergence
could involve a large derivative of $Q$.

Apply the frozen scalar identity
[F2-01-transfer (T3)–(T4)](F2-01-transfer.md) to $w$, retaining
one column only. It is the constant-coefficient identity
$\widehat\Box w_a=\widehat Z_a\widehat H+
m^{cd}\widehat Z_c\widehat C_{da}$ with $(\widehat H,\widehat C)=
\mathcal P_{\widehat Z} w$. Use its two-sided wave formula with the
chosen sign in time, the profile $\psi$ of (W4), and scale $r$.
Enlarging the fixed support radius in that formula only changes the
kernel constants. Then
$$
 \begin{aligned}
 P_r^\psi w(P)&=\int r^{-4}\Psi_{\mathsf Z}((R-P)/r)\,
                   f(R)\,dV_{\mathbf g}(R)+\mathcal E(P),\\
 \mathcal E(P)&=r\int r^{-4}H_{\mathsf Z}((R-P)/r)
                   \mathcal P_{\widehat Z} w(R)\,dR,\qquad dR=dt'\,dy .
 \end{aligned}
$$
In particular the leading term already contains the volume density.
The kernel $H_{\mathsf Z}$ is piecewise smooth with a possible jump at
$t'=t$. The profiles $\Psi_{\mathsf Z}$ are smooth with zero spatial
integral at every time. For locally $C^1$ forms the identity follows
also by local smooth approximation in the constant-coefficient formula.

We claim
$$
 \|\mathcal E\|_{L^2_{J'} L^2_x}
 \lesssim \sqrt r\,
 \big(\|\mathcal L F\|_{L^1_J L^2_x}+(\sqrt{X_J}+X_J)E\big). \tag{W7}
$$
The terms of (W6) other than the coordinate divergence have contracted
size at most $C(|\mathcal L F|+B^2 |F|)$ in the indicated lists.
After spatial averaging, the outside $r$ times a time average of
width $Cr$ maps $L^1_t$ to $L^2_t$ with norm $O(\sqrt r)$.
For the divergence term integrate by parts in $R$ at fixed $P$.
One derivative on the smooth pieces costs $C/r$, canceling the
outside $r$. The jump gives a spatial kernel bounded by
$C r^{-3}\mathbf1_{|y-x|\le Cr}$ at $t'=t$. For both contributions,
on the kernel support,
$$
 |\mathsf Z-Z(R)|\lesssim\sqrt r\, B_j^\circ(t,t'),\qquad
 B_j^\circ(t,t')=B(t)+B(t')+
 r^{-1}\int_{J\cap\{|\sigma-t|\le Cr\}} B(\sigma)\,d\sigma .
$$
Indeed (F1) controls the tail at $R$ and one integrates the truncated
frame derivative first in time and then spatially at $t'$. The time
average of $B_j^\circ$ and its diagonal value have $L^2_{J'}$ norm at
most $C\sqrt{X_J}$. This proves (W7) without estimating a product
containing $\partial f$.

### Returning to fixed graph averages

Use the profile
$K_{\mathsf Z}(\theta)=\Psi_{\mathsf Z}(\mathsf Z\theta)$ in the
leading term, with the parameter frozen at $P$. There is no determinant
factor because $w\,dR=f\,dV_{\mathbf g}$. The argument comparison
in [F2-01-transfer (T6)](F2-01-transfer.md) gives
$$
 |\mathsf Z\mathfrak e_j(P)(X(R)-X(P))-(R-P)|
 \lesssim r^{3/2} B_j^\circ(t,t').
$$
Thus replacing the leading term by $B_j[K_{\mathsf Z}]f$ of (F7)
costs $C\sqrt{r X_J}\,E$ in $L^2_{J'} L^2_x$. Its mass has
$L^2_{J'} L^\infty_x$ norm at most $C\sqrt{r X_J}$, since one can
replace $\sqrt{Q(R)}$ by $\sqrt{Q_j(P)}$ in the flat argument at cost
$C\sqrt r\,B_j^\circ$ and the remaining integral vanishes. Here
$Q_j=1+m^{-1}(S_j q,S_j q)$. Subtracting the mass times $A_j f$
therefore costs another $C\sqrt{r X_J}\,E$.

The spatial variation of $\zeta^a/\sqrt Q$ is bounded by
$C |y-x|^{1/2} B(t)$ by [F2-01-frame (F3)](F2-01-frame.md).
Consequently one can freeze this coefficient in
$P_r^\psi F=P_r^\psi((\zeta^a/\sqrt Q)w_a)$ at the same cost.
Together with (W7), this proves
$$
 P_r^\psi F(P)= Q(P)^{-1/2}G_{K_{\mathsf Z}}(P)+\mathcal R(P),
 \qquad
 \|\mathcal R\|_{L^2_{J'} L^2_x}
 \lesssim\sqrt r\big(\|\mathcal L F\|_{L^1_J L^2_x}+\sqrt{X_J}E\big).
 \tag{W8}
$$
Here $X_J\le1$. All support and integration arguments use the interior
of each half up to null sets, with the corresponding one-sided
averages at the endpoints.

Write $K_* = K_{I_4}$. On the fixed parameter box the profile difference
$K_{\mathsf Z}-K_*$ is a sum of entries of $\mathsf Z-I_4$ times smooth
profiles by the mean value formula. Extend the latter periodically after
a cutoff on a slightly larger box, as in (T7). Fourier expansion in the
16 entries gives terms $\gamma_\nu(P)G_{K_\nu}(P)$ for each entry, where
$$
 \|K_\nu\|_{C^1}\lesssim (1+|\nu|)^{-22},\qquad
 \|\gamma_\nu\|_\infty\lesssim\epsilon^2,\qquad
 \|\partial_x\gamma_\nu(t)\|_\infty
 \lesssim (1+|\nu|)\sqrt\lambda B(t).
$$
Use (F1) and $\|Z^{(j)}-I_4\|_\infty\lesssim\epsilon^2$. The profiles
retain the fixed sign and support in (F7). This expansion is outside
the formation of the one-forms. In particular no derivative of a Fourier
factor is needed in (W5).

Apply $P_\lambda$ to (W8). The error costs $C\lambda E$ in
$L^2_{J'}L^\infty_x$ by Bernstein. For $A=Q^{-1/2}$, or
$A=Q^{-1/2}\gamma_\nu$, the spatial kernel estimate gives
$$
 \|[P_\lambda,A]G(t)\|_\infty
 \lesssim (1+|\nu|)\lambda B(t)\|G(t)\|_2
$$
with $\nu=0$ for the first case. Indeed use the $L^2$ kernel norm
against $C B(t)(|z|^{1/2}+(1+|\nu|)\sqrt\lambda |z|)$ for displacement
$z$. This direct estimate allows arbitrary output frequencies of the
commutator. Bound the Fourier terms after commutation by
$\mathfrak S E_{J'}(G_{K_\nu})$ and use (W5). The series is absolutely
summable, with result
$$
 \|P_\lambda P_r^\psi F\|_{L^2_{J'} L^\infty_x}
 \le C_\psi\left(\lambda E+\epsilon^2\mathfrak S E+
       \|P_\lambda G_{K_*}\|_{L^2_{J'} L^\infty_x}\right). \tag{W9}
$$

## The main average and its Cauchy data

Let $G=G_{K_*}$. At each time in $J'$ it differs in $L^2_x$ by at most
$C_\psi\epsilon^2 E$ from the ordinary convolution
$$
 \int r^{-4}K_*((R-P)/r) F(R)\,dR . \tag{W10}
$$
Indeed $\mathfrak e_j(P)(X(R)-X(P))=(R-P)+O(\epsilon^2 r)$ on the
support by the small slopes and the $O(\epsilon^2)$ deviation of the
horizontal frame from $I_4$. The density and the two component changes
differ from the identity by $O(\epsilon^2)$. The raw mass is also
$O(\epsilon^2)$ since $K_*=\Psi_{I_4}$ has zero spatial integral
at each time. The resulting box bounds prove the comparison including
the normalized subtraction.

Let $\Pi$ be the sharp spatial Fourier projection onto the band of
(W3). For fixed dimensionless time the spatial multiplier of $K_*$
is bounded by $C_{\psi,N}\min(|\xi|/\lambda,(|\xi|/\lambda)^{-N})$
by cancellation and smoothness. Integrate the time average in (W10)
to obtain
$$
 \sup_{J'}\|(1-\Pi)G(t)\|_2\lesssim_\psi
      (\epsilon^2+a_0+A_0^{-2})E . \tag{W11}
$$
This includes low output through zero. The approximating convolution
was used only for the slice estimate, with no commutation through the
wave equation.

Suppose for now that
$\|\mathcal L F\|_{L^1_J L^2_x}\le \sigma E_{\rm tot}$ with
$0<\sigma<1$, $E\le E_{\rm tot}$, and that
$a_0\lambda |J'|\ge1$. By (W5) there is an interior $s\in J'$ with
$$
 \|d_x G_{\rm sp}(s)\|_2\le
 C_\psi (\sigma+X_J) E_{\rm tot}/|J'|,\qquad
 G_{\rm sp}=(G_i)_{i=1}^3 .
$$
At this time prescribe scalar data
$$
 \widehat w_0(\xi)=-i|\xi|^{-2}\xi^i\widehat{\Pi G_i(s)}(\xi),
 \qquad w_1=\Pi G_0(s).
$$
Set the first formula to zero outside the band. The spatial gradient
is the Euclidean longitudinal projection of $\Pi G_{\rm sp}(s)$.
By Plancherel the transverse part has norm at most
$(a_0\lambda)^{-1}\|d_xG_{\rm sp}(s)\|_2$ using the Euclidean norm of
the independent curl entries. Therefore
$$
 \begin{aligned}
 D_0&\lesssim_{\psi,a_0} E_{\rm tot},\\
 \|G(s)-(w_1\,dt+d_x w_0)\|_2
 &\lesssim_\psi (\epsilon^2+a_0+A_0^{-2}+\sigma+X_J) E_{\rm tot}.
 \end{aligned}
$$
The constant on the second line is uniform in the band.

Apply (W3). For $R_F=G-d\psi_{\mathfrak f}$,
$\mathcal L R_F=\mathcal L G-(\square_{\mathbf g}\psi_{\mathfrak f},0)$, since
exterior derivatives of exact forms vanish. The error is locally $C^1$
by the phase regularity and compact input band. It has finite energy by
(P1), so (W2), (W3), (W5) and the last slice estimate give
$$
 E_{J'}(R_F)\le
 \left[C_\psi(\epsilon^2+a_0+A_0^{-2}+\sigma+X_J)
               +o_{\psi,a_0,A_0}(1)\right] E_{\rm tot}. \tag{W12}
$$
Use the same output projection in the definition of $\mathfrak S$ on
this entire remainder. The projected comparison wave is bounded by (W3)
because $P_\lambda$ has a uniformly integrable kernel.

## Interval count and absorption

Take any test interval $J_0\subset I$ and set $E_{\rm tot}=E_{J_0}(F)>0$.
Split it by the additive measure $\|\mathcal L F(t)\|_2\,dt$ into at most
$1+\sigma^{-1}$ pieces $J$ of mass at most $\sigma E_{\rm tot}$.
For pieces with $\lambda |J|<\max(c_*^{-1},2/a_0)$, Bernstein costs at
most $C_{\psi,a_0}\lambda E_{\rm tot}$ in $L^2_J L^\infty_x$. On all
other pieces both halves used above meet the length requirements.
No derivative passes through a division point. In particular a source
concentrated in a very short time interval does not impose a pointwise
source bound.

Use (W4), (W9), (W12) and the triangle inequality on each half, then
sum squares over at most $2(1+\sigma^{-1})$ intervals. Taking the
supremum for a fixed containing interval $I$ yields
$$
 \begin{aligned}
 \mathfrak S\ \le{}&
 C_{\psi,a_0,A_0,\sigma}\lambda\sqrt{\log(2+\lambda|I|)}\\
 &+C_\psi\sigma^{-1/2}
   \left(\sigma+a_0+A_0^{-2}+\epsilon^2+\delta+
          o_{\psi,a_0,A_0}(1)\right)\mathfrak S .
 \end{aligned}
$$
First choose $\sigma$ with $3 C_\psi\sqrt\sigma<1/4$. Choose the band
with $a_0,A_0^{-2}\le\sigma$, then take $\epsilon,\delta$ sufficiently
small for the entire last coefficient to be below $1/2$. Finiteness
of $\mathfrak S$ justifies absorption. Applying the result with each
$J\subset I$ as the containing interval proves (W1) with its own length.
These constants are independent of $\lambda$, the interval and the form.

In particular, for a scalar solution with $F=dw$ and
$\square_{\mathbf g}w=H$, (W1) and (W2) control the left side with
$E_J(F)$ replaced by $C(\|dw(s)\|_2+\|H\|_{L^1_J L^2_x})$ for any
$s\in J$, including the initial time for a retarded solution.
For a longer interval $J_0$ with finite $X_{J_0}$, the separate split
by $dt+B^2dt$ costs at most
$1+\delta^{-1}\lambda^{1/3}(|J_0|+X_{J_0})$ slabs. Using $E_{J_0}(F)$
on each yields at most the square root of this count in the $L^2_t$
estimate, with the logarithm evaluated at the maximum slab length.
This is an a priori estimate and requires no composition of approximate
propagators across the slab boundaries.

## Finite time exponents

For each fixed $2<p<\infty$ and $1/p+1/\varrho=1/2$, under the same
hypotheses with suitably small constants,
$$
 \boxed{\displaystyle
 \|P_\lambda F\|_{L^p_J L^\varrho_x}
 \lesssim_p \lambda^{2/p} E_J(F).} \tag{W13}
$$
In particular this holds for $(p,\varrho)=(10/3,5)$ and $(5,10/3)$.
For any fixed finite list take the minimum of the smallness thresholds.

To prove (W13) use the corresponding supremum in place of $\mathfrak S$.
It is finite by the Bernstein bound
$C\lambda^{3/p}|I|^{1/p}$, which also suffices on the short pieces.
Equation (W4) still holds by Young's inequality. In (W9) the projected
error $P_\lambda\mathcal R$ and the commutators, summed in absolute
norm, cost $C_\psi E$ in $L^\infty_{J'} L^2_x$ by (W5), (W8) as an
identity, and boundedness of the coefficients and projection.
Interpolate **these errors** with their $C_\psi\lambda E$ bound in
$L^2_{J'}L^\infty_x$ to get $C_\psi\lambda^{2/p}E$. The terms involving
the new supremum are unchanged. Use
[the finite exponent estimate (S2)](O1-01-dispersion.md) for the
comparison wave in (W3), with a cost $C_{p,a_0,A_0}\lambda^{2/p}D_0$.
The forcing division now costs $C\sigma^{-1/p}$, bounded by
$C\sigma^{-1/2}$, so the absorption goes through. Over a longer
interval use the $1/p$ power of the slab count. This argument avoids
passing the logarithm of (W1) to the finite exponents.

## Distributional forms

On any nondegenerate $J\subset I$ it suffices that
$F\in L^\infty_J L^2_x$ and $\mathcal L F\in L^1_J L^2_x$ in the
distributional sense on the interior. Such a form has a representative
in $C(J;L^2_x)$ and satisfies (W1), (W2) and (W13) with its traces.
The following approximation uses only local smoothness of the graph
for the limiting steps.

Take a smooth spatial cutoff $\chi_R$ equal to one on $|x|\le R$,
supported in $|x|\le2R$, with $0\le\chi_R\le1$ and
$|\partial_x\chi_R|\lesssim R^{-1}$. Put $U=\chi_R F$. Then
$\mathcal L U=\chi_R\mathcal L F+O(R^{-1}|F|)$ by boundedness of
$\mathbf g^{-1}$. In particular $\mathcal L U\to\mathcal L F$ in
$L^1_J L^2_x$. For fixed $R$ write $(H,C)=\mathcal L U$. In harmonic
graph coordinates the equations solve for time derivatives as
$$
 \partial_t U_i=\partial_i U_0+C_{0i},\qquad
 \mathbf g^{00}\partial_t U_0
 =H-2\mathbf g^{0i}\partial_i U_0
   -\mathbf g^{ik}\partial_i U_k-\mathbf g^{0i} C_{0i}.
$$
Thus $\partial_t U=A^i\partial_i U+V$ with smooth matrix coefficients
and $V\in L^1_J L^2_x$. The coefficient $\mathbf g^{00}$ is bounded
away from zero. Spatially mollify at scale $\eta<1$ by a smooth compact
unit mass kernel $\rho_\eta$, writing $U_\eta=\rho_\eta*U$. We have
$$
 \partial_t U_\eta-A^i\partial_i U_\eta\longrightarrow V
     \quad\text{in }L^1_J L^2_x .
$$
Indeed the spatial Friedrichs commutator
$\rho_\eta*(A^i\partial_i U)-A^i\partial_i U_\eta$ is the sum of
$$
 \int (\partial_i\rho_\eta)(z)
       (A^i(t,x-z)-A^i(t,x))U(t,x-z)\,dz,\qquad
 -\rho_\eta*((\partial_i A^i)U).
$$
Its $L^1_J L^2_x$ bound is $C_R\|U\|_{L^1_J L^2_x}$ by the first
moment of the kernel derivative and local Lipschitz bounds. It tends
to zero on smooth compactly supported inputs and hence by density for
$U$, with the support enlarged by a fixed amount. The purely spatial
curl commutes with convolution. Reversing the solved equations proves
$\mathcal L U_\eta\to\mathcal L U$ in $L^1_J L^2_x$.

For fixed $\eta$ the spatially smoothed forms have all spatial
derivatives in $W^{1,1}(J;L^2_x)$ by the solved equations, using
$A^i\partial_i U=\partial_i(A^iU)-(\partial_i A^i)U$ before smoothing.
They satisfy the estimates for classical forms by extending constantly
in time at the endpoints and mollifying in time. This gives convergence
in $C(J;L^2_x)$ and of all first derivatives in $L^1_J L^2_x$.
At fixed $\lambda$ convergence in $C(J;L^2_x)$ suffices on every
projected left side by Bernstein.

Fix a sequence $\eta\downarrow0$. Outside a common null set of times
the continuous traces of $U_\eta$ equal the spatial convolutions and
converge to $U(s)$ in $L^2_x$. Choose one such $s\in J$.
Apply (W2) to differences and use convergence of the sources to
obtain a Cauchy sequence in $C(J;L^2_x)$, with limit equal to $U$
almost everywhere. Now let $R\to\infty$ along integers, again using
(W2) on differences at a common such time, since $\chi_R F(s)\to F(s)$
in $L^2_x$. This constructs the claimed representative and passes all
three estimates to it. In particular the constants $C_R$ in the local
commutator limit do not enter any bound on the original form.
