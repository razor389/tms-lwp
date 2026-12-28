# L1-01 · Corrected waves for the affine perturbation

21 December 2026 · [Statement and normalized coordinates](L1-01.md) · [Original scales](S1-01-scales.md)

This verifies the scalar comparison wave used in (6) of the main
argument. All coordinates here are the constant normalized ones.
For $1/2\le\sigma\le2/3$, dyadic $\lambda\ge2$, $I\subset J$ take
$$
 \begin{gathered}
 M=2^{j_*}\simeq\lambda^{1/(1+\sigma)},\quad
 H=M^{1-\sigma}\simeq\lambda^\alpha,\quad
 \alpha=(1-\sigma)/(1+\sigma),\qquad
 d_I=|I|>0,\quad X=X_{\sigma,I},\quad d_I,X\le\delta\lambda^{-\alpha},\\
 a=S_{j_*}F,\qquad h=F-a,\qquad
 A(t)=\min(H B_\sigma(t),eM^{3/4}),\quad
 D=H\sqrt{d_I X},\quad P=1+M d_I .
 \end{gathered} \tag{O1}
$$
Here $A(t)$ is a scale function distinct from the bound on $p$.
Then $D+\lambda M^{-2\sigma}X\lesssim\delta$ and $MP\lesssim\lambda$.
For $\lambda d_I\ge1$ the aperture $(\lambda d_I)^{-1/2}$
corresponds to radius $\sqrt{d_I/\lambda}\lesssim M^{-1}$.
Use the whole sphere for shorter intervals. The proof below sums
frequency pairs and uses angular sublevels without a sum of cap norms.

## Coarse graph and eikonal

The [derivative argument (A3)](S1-01-scales.md) gives
$$
 \|dh\|_\infty+M\|h\|_\infty
 \lesssim\min(M^{-\sigma} B_\sigma,eM^{-1/4}),\qquad
 \|\partial_x^k\partial^r a\|_\infty\lesssim_k M^{k+r-2}A(t),
 \quad r=2,3. \tag{O2}
$$
Indeed the first bound sums inputs above $M$ using one inverse
spatial derivative on the height. The matrices of the solved
$q_t=H^i(q)\partial_iq$ have $H^{7/4}$ remainders of size $Ce$
by [F1](L1-01-frame.md). In $S_{j_*}(A_1(q)\partial_i q)$ the
differentiated inputs of size $m\le16M$ cost $C H B_\sigma$.
At $m>16M$ the coefficient below $m/8$ with the cutoff of (F1)
gives zero. The output bound is then
$CM^{3/2}\sum_{m>16M} e m^{-7/4}m^{1-\sigma}B_\sigma
\lesssim e M^{3/4-\sigma} B_\sigma$.
Independently the $H^{3/4}$ bound costs $Ce M^{3/4}$ after smoothing.

For the last derivative,
$$
 q_{tt}=\partial_i(H^i H^l\partial_l q)+
 dH^i[q_t]\partial_iq-dH^i[\partial_i q]q_t .
$$
The divergence costs $C M A$. Order the two spatially differentiated
inputs in the products after solving for $q_t$, with larger dyadic
frequency $m$. Up to $M$ use $L^\infty$ on both. Above $M$ use
$L^2$ on the larger one before the final kernel. This costs
$$
 Ce B_\sigma\left(\sum_{m\le M}m^{3/4}m^{1-\sigma}
 + M^{3/2}\sum_{m>M}m^{-3/4}m^{1-\sigma}\right)
 \lesssim e B_\sigma M^{7/4-\sigma}.
$$
The powers include output at zero. The alternative $L^4\cdot L^4$
bound is $Ce^2 M^{3/2}$. Each extra spatial derivative costs $CM$.
The assumed smooth Sobolev regularity justifies convolution and
differentiation. The bounds need only three coarse time derivatives.

Take one interior $t_*$ for all directions with $B_\sigma(t_*)^2\le2X/d_I$.
At $X=0$ the perturbation is constant. Set
$$
 K_0=A(t_*)+H^2X,\qquad E(t)=A(t)+K_0.
$$
Then
$$
 \begin{aligned}
 \|A\|_1&\le D,\quad \|A\|_2\le H\sqrt X,\quad
 d_I K_0\lesssim D+D^2,\quad
 \sqrt{d_I}K_0\lesssim (1+D)H\sqrt X,\\
 K_0&\lesssim e M^{3/4}+\delta H,\quad
 E\lesssim M,\qquad \|E\|_2\lesssim H\sqrt X .
 \end{aligned} \tag{O3}
$$
A burst of mass $m_0$ over width $r_0$ could cost
$d_I H\sqrt{m_0/r_0}$ at a prescribed anchor. The averaged choice
pays $O(D)$ even without a small factor on $A(t_*)$.

Write $\mathbf g_a=\mathbf g_{da}$, $U_a=U_{da}$, $a_{Z,a}=a_{da}$
in (3) of the main note. The immersion $Ey+Za$ need not be minimal.
Equation (O2) gives scaled spatial derivatives $(M^{-1}\partial_x)^k$
of $\mathbf\Gamma_a,\mathbf R_a$ bounded by $C_k A,C_k A^2$
respectively by $\mathbf\Gamma_a=U_a\partial^2a$ and Gauss with
$\Theta_a=a_{Z,a}\partial^2a$. In particular
$\mathbf{Ric}_a(V,V)=(\operatorname{tr}_{\mathbf g_a}\Theta_a)
\Theta_a(V,V)-\mathbf g_a^{-1}(\Theta_a(V,\cdot),\Theta_a(V,\cdot))$
is retained.

Solve $\mathbf g_a^{-1}(du,du)=0$ from $u(t_*,x,\omega)=x\cdot\omega$
on the future branch $-T_a(u)>0$. Put $V=L'_a=\mathbf g_a^{-1}du$,
$b_a^{-1}=-T_a(u)$, $L_a=b_a V=T_a+N_a$,
$S=\mathbf D_a^2 u$ and $c=(\ell+da)(V)$.
With $T_a=n_a^{-1}(\partial_t-\beta_a)$ the root for $-\partial_t u$
is $n_a|d_xu|_{g_a^{-1}}-\beta_a\cdot d_xu$. It differs from the
flat one by $O(e)$ on a unit annulus and has spatial derivative $O(A)$.
Thus the Hamiltonian momentum starting at $\omega$ changes by $O(D)$
in either time direction and $V^0\simeq1$. On the initial slice
$S_{ij}=-c\,\partial_{ij}a$, $S(V,\cdot)=0$, so $|S|\lesssim A(t_*)$.
The affine Riccati identity
$\mathbf D_{a,V} S=-S\mathbf g_a^{-1}S-\mathbf R_a(\cdot,V,\cdot,V)$
of [O1-01 (5)](O1-01.md) gives in coordinate components along the rays
$$
 |S|\le C K_0+C\int (|S|^2+A|S|)\,dt ,
$$
integrating on the segment of continuation. By (O3) the bound $2C K_0$
improves to $3C K_0/2$ for small $\delta$.
The spatial gradient of the velocity $w=V^{\rm sp}/V^0$ costs $CE$.
Thus the spatial ray Jacobian differs from identity by at most
$\exp(C(D+d_I K_0))-1<1/2$. The map has a global inverse by contraction
since its displacement is Lipschitz with this constant. This continues
the local solution through $I$ as in [O1-01 (6)](O1-01.md), with bounded
momentum away from zero, bounded speed and $b_a^{-1}\simeq1$.

## Corrected phase and derivatives

The coefficient $c$ and its first angular derivative may be order one.
The relevant Hessian is that of the full ambient height
$\ell(y)+a$ restricted to the coarse graph. By (3),
$$
 \begin{aligned}
 S&=\partial^2u-c\partial^2a,\qquad
 \mathbf D_a^2(\ell(y)+a)=a_{Z,a}^2\partial^2a,\\
 dc&=S(U_a,\cdot)+a_{Z,a}^2\partial^2a(V,\cdot).
 \end{aligned} \tag{O4}
$$
Using just $a$ in the second identity would give coefficient
$1-da(U_a)$, losing the term $-\ell(U_a)$.

To track angular derivatives let $\mathscr U,\mathscr C$ be the
degree-one extensions of $u,c$ to momentum $\eta$ on a fixed unit
annulus and use $S,V$ also for the homogeneous extensions.
Write $\mathcal D^{k,j}$ for $k$ factors of $M^{-1}\partial_x$
and $j$ factors of $P^{-1}\partial_\eta$. The bounds for each fixed
order are
$$
 \begin{aligned}
 |\mathcal D^{k,j} S|&\lesssim K_0,\qquad
 |\mathcal D^{k,j}\mathscr C|\lesssim P^{-\mathbf1_{j>0}},\\
 |\mathcal D^{k,j}(d\mathscr U,V,(1,w))|
 &\lesssim
 \begin{cases}
 1& k=j=0,\\ E/M & k>0,\ j=0,\\ P^{-1}&j>0,
 \end{cases}\\
 |\mathcal D^{k,j}d\mathscr C|&\lesssim E,\qquad
 |\mathcal D^{k,j}\partial^2\mathscr C|\lesssim M E .
 \end{aligned} \tag{O5}
$$
In [the induction (D2)](O1-01-derivatives.md) replace the connection
size by $A$ and the control $K_0+eA$ by $E$. To see the order of the
commutators, recover pure spatial derivatives of $Y=d\mathscr U$ from
$\partial Y=S+\mathbf\Gamma_a Y$ one order lower. For derivatives
containing momentum use $(\partial_t+w\cdot\partial_x)Y
=\mathbf\Gamma_a((1,w),\cdot)Y$.
Each transport commutator has a factor $M$ times a differentiated $w$
and a scaled spatial derivative of a lower-order field. If one factor
has only spatial derivatives it costs $E/M$. If both contain momentum
derivatives each lower-order factor costs $P^{-1}$. The top $Y$ terms
therefore have coefficient $C_{k,j}(E+M/P)$ and source
$C_{k,j}(E+M/P)/P$. With $Y$ controlled, the differentiated Riccati
equation for $S$ has the same coefficient and source
$C_{k,j}((E+M/P)K_0+A^2)$. The initial bounds follow by differentiating
the root and $S_{ij}=-\mathscr C\, a_{ij}$ at the anchor.
Now $\int_I(E+M/P)\lesssim1$ and $\int_I A^2\le K_0$.
Gronwall proves the stated bounds for $Y,V,w,S$. Recover $\partial_t S$
from transport at cost $O(MK_0+AK_0+K_0^2+A^2)\lesssim ME$ also
under scaled derivatives. Apply (O4) and (O2) for the last line of (O5).

For the first **unscaled** momentum derivative, $V(\partial_\eta
\mathscr U)=0$, so $\partial_\eta\mathscr U$ is the spatial foot at
$t_*$. The inverse ray Jacobian and transport give
$$
 \partial_x\partial_\eta\mathscr U=I_3+O(D+D^2),\quad
 \partial_t\partial_\eta\mathscr U=-\eta/|\eta|+O(e+D+D^2),\quad
 \|w-\omega\|_{C^1_\omega}\lesssim e+D+D^2 .
$$
Also $|d\partial_\eta\mathscr C|\lesssim M$. For the time component
differentiate $\partial_t V=-w\cdot\partial_x V-
\mathbf\Gamma_a((1,w),V)$ once in $\eta$ and use
$|\partial_x\partial_\eta V|\lesssim M$ from (O5).
Together with (O2) this yields
$$
 \|d(hc)(t)\|_{L^\infty_x C^1_\omega}
 \lesssim \min(M^{-\sigma}B_\sigma(t),e M^{-1/4}).
 \tag{O6}
$$
Thus $v=u+ch$ has $-T(v),|\nabla v|_g\simeq1$ on the full graph.

The ambient null vector $H_{da}V=H_q V-Z Vh$ has vertical pairing $c$,
normal pairing $-a_Z Vh$ and restriction $du+c\,dh$ to $H_q$.
Removing the normal part and using (4) gives exactly
$$
 \begin{aligned}
 p_{\mathbf g}(dv)&=-a_Z^2(Vh)^2+
  2h\,\mathbf g^{-1}(du+c\,dh,dc)+h^2p_{\mathbf g}(dc),\\
 \square_{\mathbf g}v&=\mathbf g^{\alpha\beta}
 (S_{\alpha\beta}+2c_\alpha h_\beta)+h\square_{\mathbf g}c .
 \end{aligned} \tag{O7}
$$
Indeed the remaining second derivatives of the heights combine to
$c\,\mathbf g^{\alpha\beta}F_{\alpha\beta}=0$.
For $F=0$, $c=\ell(\partial_t+\omega\cdot\partial_x)$ may be nonzero
but $h=S=0$. For the parallel test $z=-t+x\cdot\omega$, $F=F(z)$,
$W=m^{-1}dz$, $\alpha_0=\ell(W)$, one has $u=z+t_*$,
$V=W/(1+\alpha_0 a')$, $c=\alpha_0/(1+\alpha_0 a')$,
$S=-c a''\,dz^{\otimes2}$. Indeed $\mathbf g_a(W,\cdot)
=(1+\alpha_0a')dz$ and the same formula holds on the full graph.
Thus $dz$ is null there and the two errors vanish for this local test,
even with nonzero $S$.

## Full output and projected initialization

Use the [oscillatory integrals (P1)](O1-01-operator.md) with phases
$\Phi_\pm(t,x,\xi)=\pm|\xi|v(t,x,\pm\xi/|\xi|)$, radial input cutoff
$\chi(\xi/\lambda)$ equal to one on a prescribed compact annular band,
and the unitary Fourier convention. Write $T_\pm$ for these operators.
For either sign,
$$
 \begin{aligned}
 \|(T_\pm,\lambda^{-1}\partial T_\pm)f_0\|_{L^\infty_I L^2}
   &\lesssim\|f_0\|_2,\\
 \lambda^{-1}\|\square_{\mathbf g}T_\pm f_0\|_{L^1_I L^2}
   &\lesssim(D+D^2+M^{1-2\sigma}X+\lambda M^{-2\sigma}X)\|f_0\|_2
   \lesssim\delta\|f_0\|_2 .
 \end{aligned} \tag{O8}
$$
We check each use of the optical coefficients in (P2)–(P6).
With $\mathscr U,\mathscr C$ now evaluated at actual frequency $\xi$,
for $j\ge1$,
$$
 |\partial_x^k\partial_\xi^j(\partial_x\mathscr U,\mathscr C)|
 \lesssim_{k,j} M^k(P/\lambda)^{j-1}\lesssim M^{k+1-j}.
$$
In particular $\partial_\xi\mathscr C$ is bounded uniformly.
The mixed derivative of $\mathscr U$ is close to identity as above.
The real tail satisfies
$\||\xi|^{11/4}\widehat h\|_2\lesssim e$ and
$\int (M+|\xi|)|\widehat h|\,d\xi\lesssim e M^{-1/4}$
by Cauchy–Schwarz above $M$.

* On a spatial cube of side $M^{-1}$ use the finite supremum
  $\mathcal B$ of local operator norms over all tails with these
  two bounds for a fixed amplitude with unit (P3) seminorms
  (derivatives $M^{-1}\partial_x,M\partial_\xi$).
  In the paired input operator the neighboring frequency cubes of
  side $M$ cost $O(1)$ by volumes. At dyadic separation $d_1\ge M$
  pair non-neighbors with neighboring parents as in (P5), with bounded
  partners per cube at each scale. Smooth the tail at
  $\kappa=d_1(M/d_1)^{1/20}$ by a real even cutoff in $[0,1]$.
  The spatial phase difference gradient differs from $\xi-\xi'$ by
  $O((D+D^2+eM^{-1/4})d_1)$. Indeed both the differentiated smoothed
  tail times $\partial_\xi\mathscr C$ and the smoothed tail times
  $\partial_x\partial_\xi\mathscr C$ cost $O(eM^{-1/4})$.
  Higher spatial derivatives of order $k\ge1$ cost
  $C_k d_1\kappa^{k-1}$ by integrating the first frequency derivative,
  splitting the segment at zero if needed. Spatial integration by parts
  and Schur cost $C_N(d_1/M)^{3-N/20}$, summable for $N>60$.
  Interpolate linearly back to the actual tail inside the exponential.
  Its derivative in the interpolation parameter contains the **difference**
  of the $\mathscr C$ entries. Subtract a common center value so that
  each difference costs $C d_1$. One factor then has Hilbert–Schmidt
  norm at most $Ce\,d_1^{5/2}\kappa^{-11/4}
  =Ce M^{-1/4}(d_1/M)^{-9/80}$, the other costs $\mathcal B$ since
  the interpolated tail stays in the class. Sum over scales to obtain
  $\mathcal B^2\lesssim1+eM^{-1/4}\mathcal B$.
* For spatial cube pairs distance $R$ apart, temporarily substitute
  independent bounded $z/M,w/M$ for the two tail values. The frequency
  gradient of the phase difference is
  $x-y+O((D+D^2)R)+O_{A,q_*}(M^{-1})$.
  Choose the far threshold $MR$ large enough for the fixed parameter
  ranges. As in (P6) higher frequency derivatives of order $j\ge1$
  cost $C_j R M^{1-j}$ also after scaled local differentiations.
  Integrate by parts five times in frequency, then Fourier expand
  the coefficients on the eight local variables including $z,w$.
  Ten local derivatives give summable Fourier coefficients. Substitution
  gives bounded outside factors and a frequency multiplier between
  the local operators. Thus spatial summation costs
  $\sum_{k\in\mathbb Z^3}(1+|k|)^{-5}$. The same argument with
  two-point amplitudes gives [I1](O1-01-initialization.md) with
  15 scaled derivatives, as needed below.
* After division by $|\xi|$, the smooth factors
  $d\mathscr U,\mathscr C,d\mathscr C,\partial^2\mathscr C,
  \mathbf D_a^2\mathscr U$ obey (P3) at costs $1,1,E,ME,K_0$
  by (O5). Keep $h,dh,a_Z^2,\mathbf g^{-1}$ outside the integral.
  The input cutoff has no spacetime derivative. Use
  $\square_{\mathbf g}e^{i\Phi}
  =(-p_{\mathbf g}(d\Phi)+i\square_{\mathbf g}\Phi)e^{i\Phi}$
  with (O7). Reflection reverses the imaginary term. After division
  by $\lambda$ the costs at each time are bounded by
  $C\lambda(\|dh\|_\infty^2+\|h\|_\infty E+\|h\|_\infty^2E^2)$
  and $C(K_0+\|dh\|_\infty E+M\|h\|_\infty E)$.
  Integrate using (O2)–(O3) to prove (O8) on the entire output,
  including frequency zero. The same bounds apply to
  $\lambda\|n\,p_{\mathbf g}(dv)\|_{L^1_I L^\infty_{x,\omega}}$
  and $\|\square_{\mathbf g}v\|_{L^1_I L^\infty_{x,\omega}}$
  with respective costs $C\lambda M^{-2\sigma}X$ and
  $C(D+D^2+M^{1-2\sigma}X)$. Each angular derivative of the signed
  errors allows an additional $P$ by (O5).

For [arbitrary-time inversion (I2)–(I5)](O1-01-initialization.md)
let $\rho_0=C_0 e M^{-1/4}$ dominate the tail bounds, taking the flat
case directly. At fixed time put $x_s=y+s(x-y)$, $w=Mh(y)/\rho_0$,
$J_c=\int_0^1\partial_x h(x_s)\,ds$. Then
$\Phi_+(x,\xi)-\Phi_+(y,\xi)=(x-y)\cdot(\xi+B_c)$ with
$$
 B_c=\int_0^1\left(\partial_x\mathscr U(x_s,\xi)-\xi+
  (\rho_0 w/M)\partial_x\mathscr C(x_s,\xi)\right)ds+
  J_c\mathscr C(x,\xi).
$$
For $w$ in a fixed enlarged bounded set and $J_c$ independent,
$$
 |\partial_\xi B_c|+|B_c|/|\xi|
 \le C_{A,q_*}(D+D^2+\rho_0+|J_c|).
$$
First choose a fixed **small** box about zero for $J_c$. Then decrease
$e,\delta$ so the actual chords lie inside it and the right side is
below $1/2$. The homogeneous frequency change is globally bi-Lipschitz
by contraction and has positive Jacobian off zero. For a smooth
annular weight $m_0$ put $G=\chi^2m_0$. Comparing the two amplitudes
$G(\xi/\lambda)$ and $G((\xi+B_c)/\lambda)\det(I+\partial_\xi B_c)$
now gives
$$
 T_\pm m_0(\xi/\lambda)T_\pm^* =
 G(D_x/\lambda)+o_{2\to2}(1) . \tag{O9}
$$
Here $o(1)$ is uniform as $e+\delta\to0$ for the fixed band and
profiles. Indeed all scaled derivatives on the enlarged annulus are
bounded by (O5) and $MP\lesssim\lambda$. At $J_c=0$ the difference
is $O(D+D^2+\rho_0)$, so derivatives through order 15 in the remaining
scaled variables are $o(1)$ by interpolation with order 30, as in (I3).
No smallness of a derivative in $J_c$ is used. Expand in $J_c$ through
degree seven. Each chord entry is an integral of separated factors
$e^{isx\cdot\zeta}e^{i(1-s)y\cdot\zeta}$ with coefficient mass
$O(\rho_0)$ by the Fourier bound on $h$. Degree $k\ge1$ therefore
costs $O(\rho_0^k)$ by (I1). For the remainder use only frequency
derivatives, at the actual parameters. Five integrations by parts
give the kernel bound $C\rho_0^8\lambda^3(1+M|x-y|)^{-5}$,
hence Schur cost
$C\rho_0^8(\lambda/M)^3\lesssim e^8 M^{3\sigma-2}\lesssim e^8$.
This includes $\sigma=2/3$. Reflection gives the other sign.

For $\psi_f=\lambda^{-1}\sum_\pm T_\pm f_\pm$ write
$\mathcal A_t f=(\lambda\psi_f,i\partial_t\psi_f)$.
The second row differs by $o(1)$ in operator norm from the sum with
multipliers $\pm|\xi|/\lambda$ on the two inputs. The corresponding
spatial derivative row of $\psi_f$ uses $i\xi_i/\lambda$ for both.
Indeed the normalized coarse errors have size $O(e+D)$ with bounded
scaled derivatives, so interpolate as for (O9). The correction costs
$O(\rho_0)$ by (O2),(O5) and $E\lesssim M$. Consequently
$\mathcal A_t\mathcal A_t^*$ has flat multiplier
$2\chi^2\operatorname{diag}(1,|\xi|^2/\lambda^2)$ modulo $o(1)$
by (O9), with cancellation of the off-diagonal entries.
At any $s\in I$, including endpoints, use the band projection $\Pi$
on both rows. For data $d_0=(\lambda w_0,iw_1)$ with $\Pi d_0=d_0$ take
$$
 f=\mathcal A_s^*\Pi(\Pi\mathcal A_s\mathcal A_s^*\Pi)^{-1}
       (\lambda w_0,iw_1).
$$
The inverse is bounded on the band. By the separate row comparisons,
$$
 \Pi\mathcal A_s f=d_0,\quad \|f\|_2\lesssim\|d_0\|_2,\quad
 \|\mathcal A_s f-d_0\|_2+\|\partial_x(\psi_f(s)-w_0)\|_2
 \le o(1)\|d_0\|_2 .
$$
In the original variables the normalized time row uses
$i n_p^{-1}(\partial_t-\beta_p\cdot\partial_x)$.
The two plane temporal frequencies are
$\beta_p\cdot\xi\mp n_p|D_p^{-T}\xi|$ there. The spatial row
also controls the shift when returning to $\partial_t$.

## Angular sublevels and dispersion

Take $t>s$, $\tau=t-s$, $R=|x-y|$ and
$\Delta v=v(t,x,\omega)-v(s,y,\omega)$. For $R\le2\tau$
integrate (O6) along the straight segment of spatial speed at most two.
For arbitrary $R$ use the uniform bound there. This proves
$$
 \begin{aligned}
 \|\Delta(hc)\|_{C^1_\omega}&\lesssim
 M^{-\sigma}\sqrt{\tau X}\lesssim\sqrt\delta\sqrt{\tau/\lambda}
       &&(R\le2\tau),\\
 \|\Delta(hc)\|_{C^1_\omega}&\lesssim eM^{-1/4}(\tau+R)
       &&(\text{all }R).
 \end{aligned} \tag{O10}
$$
In particular no estimate on $\lambda h$ alone is required.

Let $\varepsilon_1=e+D+D^2$. The coarse backward ray foot $Y(\omega)$
at time $s$ through $(t,x)$ is $x-\tau\omega+
O_{C^1_\omega}(\varepsilon_1\tau)$ by the velocity bound after (O5),
$\int_I\|\partial_x w\|_\infty\lesssim D+D^2$ and the variational
equation. By transport of $\partial_\eta\mathscr U$ its difference at
the two points is $(I+O(\varepsilon_1))(Y-y)$, as in
[the meridian proof (S3)–(S4)](O1-01-dispersion.md).
Pair this vector with $\omega$ and the unit meridian tangent to get
$\Delta u$ and its meridian derivative separately.

For $\lambda\tau\ge1$, $b_0\ge\lambda^{-1}$ consider
$|\Delta v|\le b_0$ with $b_0/\tau$ small. Fix small $c_1>0$
before taking $e,\delta,b_0/\tau$ small. By (O10) the sublevel is
empty at $R\le(1-c_1)\tau$. At $R\ge(1+c_1)\tau$ use polar angle
about $(x-y)/R$. On the sublevel $\sin\theta\gtrsim\sqrt{c_1}$
and $\partial_\theta\Delta v\le-c R\sin\theta$ by the flat gap
and the $C^1$ errors. In the remaining belt center the meridian at a
minimizer $\omega_0$ of $|Y-y|$. Orthogonality to the tangent image
gives $Y(\omega_0)-y=\beta\omega_0+O(\varepsilon_1|\beta|)$ with
$|\beta|\le(c_1+C\varepsilon_1)\tau$. Integrating the angular
derivative of $Y$ from the minimum yields
$$
 \Delta v=\beta\cos\theta-\tau(1-\cos\theta)+O(E_*),\qquad
 \partial_\theta\Delta v=-(\tau+\beta)\sin\theta+O(E_*),\quad
 E_*=\varepsilon_1(|\beta|+\tau\theta)+\sqrt\delta\sqrt{\tau/\lambda}.
$$
The sublevel has $\theta<1$. The cap $\theta\le\sqrt{b_0/\tau}$
costs $O(b_0/\tau)$ in area. Outside it $\sqrt{\tau/\lambda}\le\tau\theta$,
so the value formula gives $|\beta|\lesssim\tau\theta$ on the sublevel.
Then $\partial_\theta\Delta v\le-c\tau\theta$ there. In
$1-\cos\theta$ each value in the band can be crossed at most once,
since the derivative there is strictly negative. Integration in azimuth
gives area $O(b_0/\tau)$, also in the exterior case.

As in [S6](O1-01-dispersion.md), integrate radially three times in
the same-sign $T_\pm(t)T_\pm(s)^*$ kernel and sum dyadic sublevels.
The normalized first derivatives have bounded scaled radial derivatives
by homogeneity and (O6). The bound for all these kernels is
$C\lambda^3/(1+\lambda|t-s|)$, using sphere area for short differences
and adjoint symmetry in reverse time. Treat each sign separately.
Time convolution on any $I'\subset I$ and duality give
$$
 \|(\lambda\psi_f,d\psi_f)\|_{L^2_{I'}L^\infty}
  \lesssim\lambda\sqrt{\log(2+\lambda|I'|)}\,\|f\|_2,\qquad
 \|(\lambda\psi_f,d\psi_f)\|_{L^3_{I'}L^6}
  \lesssim\lambda^{2/3}\|f\|_2 . \tag{O11}
$$
For the second bound interpolate the kernel with the fixed-time
$L^2$ bound of (O8), giving $C\lambda^{4/3}|t-s|^{-2/3}$ from
$L^{6/5}$ to $L^6$. Apply the one-dimensional fractional integral
estimate proved in [S2](O1-01-dispersion.md) from $L^{3/2}$ to $L^3$
and take the square root. This proves the claimed comparison estimates
on the full output for both oscillatory signs.
