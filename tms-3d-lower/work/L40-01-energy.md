# L40-01 · Tame comparison through covariant derivatives of the scalar gradient

26 December 2026 · [Question](L40.md) · [Conventions](../notes/notation.md)
· [Lower comparison](../tex/stability.tex)

**Claim for review.** The forced estimate on a common plane
holds at every finite $b=A-1>3/4$, including integers. I obtain
the separate frequency suprema by embedding covariant divergence
and curl in a system on all form degrees. Its conserved indefinite
pairing gives a bound for the adjoint. The signed normal change
of L39 is made before using the high scalar estimate.

## 1. Setting

Use the chart of L39 eq:st-chart, $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF$, $P=p+C_p^Tq$, $\ell=C_p^{-T}p$,
$Q=1+m^{-1}(P,P)$, $a_q=Q^{-1/2}$, $H=\mathbf g^{-1}$,
$\mathbf g=m+\ell\otimes q+q\otimes\ell+q\otimes q$.
The foliation is unchanged. Use $T=-nHdt$,
$n=(-H^{00})^{-1/2}$, $\partial_t=nT+\beta_{\rm sh}$,
$\beta_{\rm sh}^i=n^2H^{0i}$,
$\varrho\,dt\,dx=n\,dt\,d\mu_g$, $\varrho=a_0/a_q$.
The metric and inverse, shift, lapse, density and reciprocal
lapse and density are bounded on the lower slope ball.
Take $I=[-1,1]$ and a smooth exact graph of L27, with
$\gamma=3/4$, $r=1+\gamma$, $\|q(0)\|_{H^r}\le c\sqrt{1/12}$
as in L39 Lemma 2. Then $Q\ge3Q_p/4$. Smooth gradients here
are continuous into all spatial Sobolev orders, including all
their derivatives. All norms use positive component norms in
$dt,dx$ unless specified otherwise.

Use the spatial $P_j=\mathsf S_j-\mathsf S_{j-1}$,
$\mathsf S_j=\chi(-i\partial_x/\mu_j)$, $\mu_j=2^j$, $j\ge0$,
$\mathsf S_{-1}=0$ of the conventions. Set
$$
 \begin{aligned}
 X_a(z;K)&=\|(\mu_j^a\sup_K\|P_jz\|_2)_j\|_2,\\
 B(t)&=\|(\sqrt{\mu_j}\|P_jq(t)\|_\infty)_j\|_2,\qquad
 Z(z;t)=\|(\mu_j^{-1/2}\|P_jz(t)\|_\infty)_j\|_2,\\
 E_a&=X_{a+1}(q;I)+X_a(\partial q;I)
          \lesssim_a\|q(0)\|_{H^{a+1}}\qquad (a=\gamma,b).
 \end{aligned}
$$
The last line is L31 eq:lim-regularity. Put $E=E_\gamma$.
On every subinterval $K$ of either closed half of $I$,
$h=|K|$, L31 eq:lim-mass gives
$\mathcal I(K)=\int_K B^2\lesssim (c^2+c^6)h^{1/2}\le1$.
For the vertical equation set
$$
 L_qv=\partial_\alpha(a_q H^{\alpha\beta}\partial_\beta v),
 \qquad D_a(v)=\|dv(0)\|_{H^a}+\|L_qv\|_{L^1_I H^a}.
$$
Then
$$
 X_b(dv;I)\lesssim_b D_b(v)+\|q(0)\|_{H^{b+1}}D_\gamma(v).
                                                                    \tag{1}
$$
The constants can depend on the plane bounds and profiles.
The threshold $c$ is independent of $b$, higher norms, smooth
approximants, cutoff levels and time direction.

## 2. A propagation estimate for tensors

Let $\mathcal E$ be the full exterior algebra of spacetime
covectors tensored with $N$ covector slots, for a fixed integer
$N\ge0$, with the induced connection $\mathbf D$. Define
$$
 \mathfrak c(\zeta)=\zeta\wedge+\iota_{H\zeta},\qquad
 \mathscr D=\mathfrak c(dx^\alpha)\mathbf D_\alpha .
$$
Here $\mathfrak c(\zeta)$ acts on the exterior degree. It anticommutes
with $\mathfrak c(\eta)$ up to $2H(\zeta,\eta)$ by the contraction rule.
For $-1<\beta<1$ on $K$ and any $t_0\in K$ I claim
$$
 X_\beta(U;K)\lesssim_{N,\beta}\|U(t_0)\|_{H^\beta}+
                          \|\mathscr D U\|_{L^1_K H^\beta}.          \tag{2}
$$
In particular $\beta=0$ has the supremum inside the sum.
On degree one the two outputs are the covariant divergence
and the antisymmetrized covariant derivative in that slot.
A tensor-valued one-form can use (2) with all its other slots
left covariant, without differentiating frame coefficients on
the source side.

### Homogeneous propagation

Use the full L13 frame $e$ obtained by the ordered left
multiplications $I-H_{s_j}(\ell+s_j)\otimes P_jq$,
$s_j=\mathsf S_jq$, followed by the indicated orthonormalization.
By L13 and L19 eq:pr-coeff and its proof,
$$
 |e-I_4|\lesssim (|p|+E)E,\quad
 \|\mathbf D e\|_\infty\lesssim B^2,\qquad
 \|\partial e\|_3+\|\mathbf D e\|_3\lesssim E .
$$
All slots, including time, occur. Write $w$ for the frame
components of $U$ in this paragraph only. In the orthonormal
coframe the constant matrices $\mathfrak c^a$ represent $\mathfrak c$ on the
basis covectors. For the **positive** Euclidean component
product $\mathfrak c^0$ is skew and $\mathfrak c^i$ symmetric. Thus
$A^a=-\mathfrak c^0\mathfrak c^a$ are symmetric and $A^0=1$. If $\mathscr D U=0$,
$$
 \sum_a A^a e_a w=O_N(B^2 |w|),\qquad
 \left|\partial_\alpha\left(\varrho\sum_a e_a^\alpha
                               w^* A^a w\right)\right|
       \lesssim_N B^2 |w|^2 .
$$
Indeed every connection entry in frame components is
$O(B^2)$ and $\partial_\alpha(\varrho e_a^\alpha)
=\varrho\operatorname{div}_{\mathbf g}e_a$. The time matrix
$\sum e_a^0 A^a$ is uniformly positive by closeness to identity
independently of $N$. The upper time face is positive. Spatial
exhaustion and Gronwall give the two-sided $L^2$ estimate for
the propagator $S(t,t_0)$. On a fixed smooth graph solvability
for arbitrary smooth tensor data follows by conjugating by
the square root of this time matrix. Apply real even spatial
cutoffs on both sides of the symmetric spatial operator as in
L39 §2. The energy through order $k$ of the cutoff solutions
is uniform in cutoff by spatial integration by parts and the
product rule. With the fixed-graph bound through $k+2$ the
defect in $H^k$ is $O(2^{-j})$ at cutoff $2^j$. The energy
on differences gives convergence and uniqueness, also in reverse
time. Only existence uses these higher coefficient bounds.

For the $H^1$ estimate use the compatibility of the connection
with $c$. The square of $\mathscr D$ on $U$ is
$$
 \mathbf D^\alpha\mathbf D_\alpha U+
 \tfrac12 \mathfrak c(dx^\alpha)\mathfrak c(dx^\eta)
                    [\mathbf D_\alpha,\mathbf D_\eta]U .
$$
In this expression the Hessian includes the differentiated
base index. The displayed identity follows in a parallel
frame at one point. All commuted slots contribute curvature,
bounded by $C_N|\Theta|^2$ by Gauss with
$\Theta=a_q\partial q$, $\mathbf{Ric}=-\Theta H\Theta$.
For each list $A$ of frame vectors contracting all slots of
$U$ put $G_{A,\alpha}=(\mathbf D_\alpha U)(e_A)$.
The square identity and the covector commutator give
$$
 |\operatorname{div}_{\mathbf g}G_A|+|dG_A|
  \lesssim_N |\Theta|^2|U|+B^2|\mathbf D U| .                      \tag{3}
$$
In particular differentiating the moving frame in the curl
uses the skew entries as well.

Write $P_G$ for the sum over $A$ of the $L^1_K L^2$ norms of
these divergences and curls, and
$V_*=\sup_K(\|U\|_2+\|\mathbf D U\|_2)+P_G$.
On any slice of a homogeneous solution
$$
 \|U\|_2+\|\mathbf D U\|_2\simeq_N\|U\|_{H^1}.
$$
The forward bound uses the solved time row
$\mathfrak c(dt)^{-1}=\mathfrak c(dt)/H^{00}$ and the coordinate connection
$\mathbf\Gamma^\rho_{\alpha\eta}=(H(\ell+q))^\rho\partial_\alpha q_\eta$.
For the reverse use $\|\mathbf\Gamma\|_{10/3}\lesssim E$
by Bernstein since $3(1/2-3/10)=3/5<\gamma$.
Then $\|\mathbf\Gamma U\|_2\lesssim E\|U\|_5$
and $\|U\|_5\lesssim\|U\|_2^{1/10}\|\partial_xU\|_2^{9/10}$.
Young's inequality absorbs half the gradient without a
rank-dependent threshold.

To sum (3) set $w_A=U(e_A)$ and $Y(a)=L^{1/a}_K L^{1/(1/2-a)}_x$.
The spatial equation
$\partial_i w_A=G_{A,i}+O_N(|\mathbf D e||U|)$ and L25
eq:cnt-finite give for $28a\in\{11,12,13\}$
$$
 \|P_j w_A\|_{Y(a)}
 \lesssim_N h^{a/3}\min(1,(\mu_j h)^{2a/3})\mu_j^{7a/3-1}V_* .
$$
Indeed for $j\ge1$ project and invert the gradient with
$-i\xi_i/|\xi|^2$ on an enlarged smooth annulus. The frame
error costs on a slice at most
$C_N\mu_j^{3a-1}\min(1,\mu_j^{-1}B^2)V_*$ by Bernstein
from $L^2$ or $L^6$, with $\|U\|_6\lesssim_N V_*$.
Use $\|\min(1,\mu_j^{-1}B^2)\|_{L^{1/a}}\le\min(h^a,\mu_j^{-a})$.
The ball follows from the same $L^6$ bound. L25 treats every
$G_A$ on the original slices with both signs, the stationary
modes, all curl entries and arbitrary inputs. No new cap or
time sum is needed.

For the two $\Theta$ inputs use L28 eq:jac-block with the
same mixed norm and bound
$C h^{a/3}\min(1,(\mu_j h)^{2a/3})\mu_j^{7a/3-\gamma}c_j$,
$\|c\|_2\lesssim E$ for this envelope. Start with time
reciprocals $(2,2,3)/7$ on $(\Theta,\Theta,w_A)$ and add
$1/28$ at the lowest index, subtracting it at the highest.
Spatial reciprocals are $1/2-a$. On each graph input extract
$(\mu_jh)^{1/12}$ from the minimum and bound the third
minimum by one. Thus indices $i,l,j$ cost
$C_N h^{1/2}c_i c_l 2^{-(\max(i,l,j)-\min(i,l,j))/12} V_*$
in $L^1_K L^2$. Summing first over $j$ gives a summable
kernel in $i-l$. This proves
$$
 P_G\lesssim_N \left(\mathcal I(K)+h^{1/2}E^2\right)V_*.
$$
L16 Lemma 1 on the $G_A$ and the homogeneous $L^2$ estimate
give $V_*\lesssim_N\|U(t_0)\|_{H^1}+P_G$. Subdivide in either
direction from $t_0$ so the sum of length and mass on each
piece is sufficiently small depending on $N$. The number
needed is bounded in terms of $N$ and the fixed parameters.
Absorption on each piece and iteration give a uniform
$H^1\to H^1$ estimate for $S(t,t_0)$.

### Adjoint and summation

For the **indefinite** pairing $[\ ,\ ]$ induced by $H$ on
all slots, with the determinant pairing on exterior powers,
$\mathfrak c(\zeta)$ is self-adjoint for real $\zeta$. Indeed the adjoint
of wedge multiplication is contraction by $H\zeta$. Consequently
$\partial_\alpha(\varrho[U,\mathfrak c(dx^\alpha)V])=0$ for any two
homogeneous solutions. This follows by the product rule with
both $\mathscr D$ terms zero. The matrix $C_t$ of
$\varrho[U,\mathfrak c(dt)V]$ relative to coordinate $L^2(dx)$ is
invertible by $H^{00}\ne0$. Its entries and those of the
inverse are smooth functions of $q$ with bounded values and
spatial derivative in $L^3$, hence bounded $H^1$ multipliers.
It follows that
$$
 S(t,s)^* = C_s S(s,t) C_t^{-1}.
$$
This pairing is used only for duality. In particular the
coordinate adjoint enjoys the same $H^1$ bound. Spatial
Littlewood–Paley localization at the two ends now gives
$$
 \|P_j S(t,s) P_k f\|_2
       \lesssim_N 2^{-|j-k|}\|P_k f\|_2 .
$$
For $j>k$ use the forward estimate and Bernstein on the input.
For $j<k$ insert a smooth enlarged identity on the input block
and use the adjoint estimate from $j$ to $k$. The same arguments
work with one ball. Take the supremum over $t$ before convolving
with $2^{\beta(j-k)-|j-k|}$. For a source use oriented Duhamel
with injection $\mathfrak c(dt)^{-1}\mathscr D U(s)$ and restrict each
impulse to the appropriate traversal. The injection multiplier
and its adjoint obey the same $H^1$ multiplier test, so preserve
$H^\beta$ by the same convolution. Minkowski yields (2).
Using only the forward $H^1$ and $L^2$ estimates would have
left the kernel one for $j<k$ at $\beta=0$.

## 3. Higher scalar estimate

Set $A^{\alpha\eta}=H^{\alpha\eta}/H^{00}$,
$D=(H^{00})^{-1}\square_{\mathbf g}
=A^{\alpha\eta}\partial_{\alpha\eta}$ by harmonicity. For
any $K$ as above, $t_0\in K$, put
$J_a(y)=\|dy(t_0)\|_{H^a}+\|Dy\|_{L^1_K H^a}$.
I obtain
$$
 X_b(dy;K)\lesssim_b J_b(y)+ E_b J_\gamma(y).                       \tag{4}
$$
Initially take $Dy=0$, $z=dy$ and write $b=m+\beta$ with
$m=\lfloor b\rfloor$, $0\le\beta<1$ (the integer $m$ in
this section only counts derivatives). By L39 eq:st-free
$$
 X_\gamma(z;K)+\|Z(z;\cdot)\|_{L^2_K}\lesssim J_\gamma(y).
$$
One can apply that estimate on the entire closed half to a
homogeneous wave launched at $t_0$. For $m=0$ apply (2) directly
to $z$, whose two sources vanish. For $m\ge1$ put
$T_m=\mathbf D^m z$, viewed as a one-form in its outermost
derivative with $m$ further slots. The curl is curvature
acting on $\mathbf D^{m-1}z$. Its divergence is
$\square_{\mathbf g}(\mathbf D^{m-1}z)$ with the rough
wave operator. Start from $\square_{\mathbf g}z=\mathbf{Ric}\,z$
with the index raised by $H$. Commute one derivative at a time
by L26 eq:hi-slot. Each commutation produces curvature times
a derivative or the derivative of curvature times the field.

To count ordinary derivatives use
$$
 \partial_t q_i^{\rm sp}=\partial_iq_{\rm t},\qquad
 \partial_t q_{\rm t}=-2 A^{0i}\partial_i q_{\rm t}
                         - A^{ij}\partial_i q_j^{\rm sp}
$$
in spatial components, and exactly the same formulas for $z$
with $A$ still evaluated at $q$. Thus time differentiation
uses only spatial products, including when it hits these
coefficients. With $C$ smooth on the slope ball, every term
of $\mathscr D T_m$ is of the form
$$
 C(q)\prod_{a=1}^d\partial_x^{s_a}q\ \partial_x^v z,\qquad
 s_a\ge1,\quad v\ge0,\quad \sum_a s_a+v=m+1,\quad d\ge2 .            \tag{5}
$$
This follows by Gauss for the curvature factors, metric
compatibility and the solved time rows. Products for $T_m$
itself have total order $m$, $d\ge0$. When its derivative
slots are all spatial the only term with $d=0$ is
$\partial_x^m z$ with coefficient one. The remaining slot
may include the time component of $z$.

Write $M_a(t)=\|z(t)\|_{H^a}$ and $Z=Z(z;t)$. The coefficient
$C(q)$ multiplies $H^\beta$ and $X_\beta$ by the input and output
projection argument of §2, using the $L^\infty$ and spatial derivative
$L^3$ bounds for it and its adjoint. For (5) expand the factors
after removing $C$. At maximum input frequency $N'=\mu_k$
all outputs lie below $C_m N'$. Thus pay $(N')^\beta$ for the
slice norm. Put
$$
 x_l=\mu_l^{1/2}\|P_lq\|_\infty,\quad
 u_l=\mu_l^{-1/2}\|P_l z\|_\infty,\qquad
 H_k(f)=\sum_{l\le k}2^{-(k-l)/2}f_l.
$$
Use $L^2$ on the largest input and $L^\infty$ elsewhere.
For $z$ largest leave one derivative on each of two lower
$q$ factors, moving all remaining powers to $k$. For $q$
largest leave one derivative on a second $q$. The $z$ factor
costs $\mu_l^{1/2}u_l$ besides its derivatives. Extra $q$
factors use $\sum_l\|P_lq\|_\infty\lesssim E$. This yields
$$
 \|\mathscr D T_m(t)\|_{H^\beta}
 \lesssim_b \sum_k\left(M_b(t)H_k(x)^2+
                   E_b H_k(x)H_k(u)\right)
 \lesssim_b B^2 M_b(t)+ E_b BZ .                                    \tag{6}
$$
Indeed the top costs before the two half powers are
$(N')^{\beta+m-1-b} M_b$ and $(N')^{\beta+m-(b+1)}E_b$,
respectively. There is no separation restriction on the three
inputs. This charges high products returning to the ball as well.

For the lower terms of $T_m$ the products have $d\ge1$ and
total order $m$. With $z$ largest leave one derivative on $q$,
at cost $\sum_{l\le k}\mu_l\sup_K\|P_lq\|_\infty
\lesssim (N')^{3/4}E$ by Bernstein. With $q$ largest the lower
$z$ sum costs $C(N')^{3/4}X_\gamma(z;K)$. Choose
$\eta=1/8$. For output frequencies through $k+C_m$, conversion
to the path norm costs at most $C_m(1+k)^{1/2}(N')^\beta$
times the $L^\infty_KL^2$ norm of the band-limited product.
The resulting coefficient is summable, being at most
$$
 C_b (1+k)^{1/2}
 \left(2^{-k/8} E X_{b-\eta}(z;K)+
       2^{-k/4} E_b X_\gamma(z;K)\right).
$$
Apply the multiplier last. On a trace use the singleton version.
The leading terms have $C(q)\partial_x^m z$, so
$\|T_m(t_0)\|_{H^\beta}\lesssim_b J_b(y)+E_b J_\gamma(y)$.
Inverting all spatial derivatives on annuli and keeping the
ball via $X_\gamma$ gives
$$
 X_b(z;K)\lesssim_b X_\beta(T_m;K)+
          (1+E_b)X_\gamma(z;K)+ E X_{b-\eta}(z;K).
$$
The last term can be absorbed up to $C_b X_\gamma$ by sequence
interpolation and Young, since $b-\eta>\gamma$. On any prefix
from $t_0$ use (2), (6) and Cauchy–Schwarz on $BZ$.
The remaining integral is bounded by a constant times
$\int B(t)^2 X_b(z;[t_0,t])\,dt$ with the interval ordered
in either direction. Gronwall proves (4) for homogeneous waves.
For forcing integrate homogeneous waves with height zero and
velocity $Dy(s)$ at $s$ as in L39 §2. The identity $A^{00}=1$
and vanishing height at injection give this formula. Use
Minkowski on the restricted paths. This avoids time derivatives
of the forcing when $m\ge1$.

## 4. High products in the normal change

For $L_qv$ the canonical momentum on a slice is
$\pi=-a_q H^{0\alpha}\partial_\alpha v$.
Direct localization gives
$$
 P_j\pi=-a_q H^{0\alpha}P_j\partial_\alpha v-
                        [P_j,a_qH^{0\alpha}]\partial_\alpha v,\qquad
 L_qP_jv=P_jL_qv-\partial_\alpha\big([P_j,a_qH^{\alpha\eta}]
                                           \partial_\eta v\big).
$$
The temporal derivative on the commutator is significant.
Already a low coefficient times a comparable high differentiated
input in the raw first order system costs up to
$\sum_{l<j}\mu_l\|P_l q\|_\infty\lesssim\sqrt{\mu_j} B$
after spending the kernel moment on the derivative. That
majorant cannot be integrated uniformly in $j$ here.
Instead use L39 eq:st-jacobi through eq:st-source. For
$\nu=a_q(-m^{-1}P,1)$, $\nu_j=\mathfrak n(s_j)$ the analogous
upward normal of slope $s_j$, put
$$
 \begin{aligned}
 f_j&=\nu-\nu_j,\qquad c'_j=-f_j\cdot f_j/2,\quad
 \mathcal P g=\sum_j (1+c'_j)P_j g,\qquad \mathcal P y=a_qv,\\
 \mathcal B_j&=f_j\cdot D\nu_j+
  A^{\alpha\eta}(2\partial_\alpha\nu-\partial_\alpha\nu_j)
                                       \cdot\partial_\eta\nu_j,\\
 \mathcal R(y)&=\sum_j\left(c'_j[D,P_j]y+\mathcal B_jP_jy+
           2A^{\alpha\eta}\partial_\alpha c'_j P_j\partial_\eta y\right),\\
 \mathcal P Dy&=(H^{00})^{-1}L_qv-\mathcal R(y).
 \end{aligned}                                                       \tag{7}
$$
The dot uses $m+dz_4^2$ and the two unit squares give
$1+c'_j=\nu\cdot\nu_j$. The identity uses
$(D+(H^{00})^{-1}\Theta_{\alpha\eta}\Theta^{\alpha\eta})\nu=0$
and the corresponding forced identity for $a_qv$.
No trace equation is imposed on $s_j$. Use the $L^6$ height
representative and smooth inversion of $\mathcal P$ in L39 §4.
The forced lower proof there gives, on either half $K$,
$$
 X_\gamma(dy;K)+\|Z(dy;\cdot)\|_{L^2_K}+
                    \|Dy\|_{L^1_K H^\gamma}\lesssim D_\gamma(v).
                                                                    \tag{8}
$$
This follows by eq:st-free and eq:st-absorb before conversion back.

### Multipliers and inversion

Write $\sigma_0=19/12$ and $\rho=r-\sigma_0=1/6$.
For $b\ge\gamma$ the spatial tame rules needed here are
$$
 \begin{aligned}
 \|fg\|_{H^b}&\lesssim_b
    \|f\|_{H^{\sigma_0}}\|g\|_{H^b}+
    \|f\|_{H^{b+3/4}}\|g\|_{H^\gamma},\\
 \|fg\|_{H^b}&\lesssim_b
    \|f\|_\infty\|g\|_{H^b}+\|g\|_\infty\|f\|_{H^b}.
 \end{aligned}                                                       \tag{9}
$$
Both apply on paths with $X$ in place of Sobolev norms and
uniform suprema. Telescope low cutoffs. When $f$ has the
higher frequency $k$, the $g$ sum through $k$ in supremum
costs $C\mu_k^{3/4}\|g\|_{H^\gamma}$ in the first estimate.
For $g$ higher use Sobolev on $f$. For the second rule the
lower cutoff is bounded on $L^\infty$. Sum outputs $l\le k+C$
by $2^{-b(k-l)}$. The first rule allows an additional constant
part for $f$, counted only in the first term. For $f$ a height
with $df$ in the indicated slope spaces, the upper bands
use $X_\gamma(df)$ and $X_b(df)$ respectively. Its ball is
a multiplier at cost $C_b X_\gamma(df)$ by convolution from
$L^6$ and bounded spectral support. Smooth functions of $q,s_j$
minus their constant part cost $C_b E_b$ in $X_{b+1}$
uniformly in $j$. Telescope the simultaneous spatial cutoffs
of their inputs at $k$. Each increment after $L>b+1$ spatial
derivatives costs $C_L\mu_k^L\|P_k q\|_2$ (or a bounded
enlargement), by the chain rule and Bernstein on lower inputs.
Use the additional $2^{-L(l-k)}$ for $l>k$ and the order-zero
increment for $l\le k$. One full derivative of a smooth
coefficient costs $C_b E_b$ in $X_b$ by (9) and §1.

Use $\lambda=\mu_j$ and $K$ also for a singleton in these
product estimates. Factoring $f_j$ as a smooth coefficient
times the tail of $q$ gives
$$
 X_{\sigma_0}(f_j)\lesssim E\lambda^{-\rho},\qquad
 X_b(f_j)\lesssim_b E_b/\lambda,\qquad
 X_{b+3/4}(f_j)\lesssim_b E_b\lambda^{-1/4}.
$$
For $X_b$ use (9) with the smaller tail norm $X_\gamma$
costing $E/\lambda$. For $X_{b+3/4}$ directly bound
$X_{b+1}(f_j)$ and interpolate with $X_b(f_j)$.
For the first bound one can first use $X_\gamma$ and $X_r$
in the same way. Now (9) and $dc'_j=-f_j\cdot df_j$ give
$$
 \begin{aligned}
 X_{\sigma_0}(c'_j)&\lesssim E^2\lambda^{-2\rho},&
 X_{b+3/4}(c'_j)&\lesssim_b E E_b\lambda^{-1/4},\\
 X_\gamma(dc'_j)&\lesssim E^2\lambda^{-\rho},&
 X_b(dc'_j)&\lesssim_b E E_b\lambda^{-\rho}.
 \end{aligned}                                                       \tag{10}
$$
Suppress $K$ in the next estimates. For
$0<\eta<\min(b-\gamma,\rho)$ we have
$$
 \begin{aligned}
 X_b((\mathcal P-1)g)&\lesssim_b E^2 X_{b-\eta}(g)+
                                      E E_b X_\gamma(g),\\
 X_b(d(\mathcal P-1)y)&\lesssim_b E^2 X_{b-\eta}(dy)+
                                      E E_b X_\gamma(dy).
 \end{aligned}                                                       \tag{11}
$$
Fix for example half the displayed upper limit for $\eta$.
The first line follows by (9) with the gain in (10), summing
$\lambda^{\eta-2\rho}$. For the extra differentiated term
use $P_jy$ as $f$ in the first line of (9), at cost
$C X_\gamma(dy)$ in the first factor and
$C\lambda^{-1/4+\eta}X_{b-\eta}(dy)$ in the second for
$j\ge1$. The ball uses the height rule. Interpolation and
Young bound the $X_{b-\eta}$ term by half the $X_b$ norm
plus $C_b X_\gamma$
without a new smallness requirement. L39 already gives the
low inverse and derivative equivalence. Also
$$
 X_b(d(a_q v))\lesssim_b X_b(dv)+E_b X_\gamma(dv)
$$
and the analogous estimate with the reciprocal coefficient,
by (9), including $v\,da_q$. This also applies at time zero
to the actual time derivatives, without assuming that
$\mathcal P$ is time independent.

### The high commutator and differentiated coefficients

Work on a slice with $z=dy$, $M_a=\|z\|_{H^a}$,
$M=M_\gamma$ and $Z=Z(z;t)$. Write
$B_l=\sum_k2^{-|l-k|/16}x_k$ with $x_k$ from §3,
$\widehat B_l=B_l+\mu_l^{-\rho}B$.
Then $\|(\widehat B_l)_l\|_2\lesssim B$.
L39 eq:st-coeff gives $\|P_l(C\partial q,C\mathsf S_j\partial q)
\|_\infty\lesssim\sqrt{\mu_l}B_l$ for smooth coefficients of
$q,s_j$, including the solved time row. Also
$\|f_j\|_\infty\lesssim\lambda^{-1/2}B_j$.
For $R=P_j$ or $\mathsf S_j$,
$$
 \|[D,R]y\|_{H^b}\lesssim_b
               \sqrt\lambda(BM_b+E_b Z).                            \tag{12}
$$
Indeed $A^{00}=1$ leaves only $[A,R]\partial_i z$ with $i$
spatial. Split coefficient and differentiated input at indices
$l,k$. For $l<j-6$ only $|k-j|\le C$ contributes on annuli.
For $\mathsf S_j$ this uses its constant plateau. The kernel
first moment gives $C\lambda^{-1}\|\partial_x\mathsf S_{j-7}A\|_\infty
\lesssim\lambda^{-1/2}B$ times the differentiated input, whose
$L^2$ norm costs $C_b\lambda^{1-b}M_b$. The output is below
$C\lambda$. This localization in $k$ matters for $b>1$.
For $|l-j|\le6$ use $k\le j+C$,
$\|P_l(A-A(0))\|_2\lesssim_b E_b\lambda^{-b-1}$ and
$\|\partial_i\mathsf S_{j+C}z\|_\infty\lesssim\lambda^{3/2} Z$,
also after $R$ on that input. Here $A(0)$ denotes evaluation
at zero perturbation. Constants commute. For $l>j+6$ inside
the projection only comparable inputs return. The cost is
$$
 C_b\lambda^b B M_b\sum_{l>j+6}\mu_l^{1/2-b}
            \lesssim_b\sqrt\lambda B M_b .
$$
Outside it the cost is
$C_b E_b\lambda^{3/2}Z\sum_{l>j+6}\mu_l^{-1}$.
This includes the ball. For $y=q_\alpha$ use $Z(dq_\alpha;t)
\lesssim B$ by eq:st-coeff. The same proof works at $b=\gamma$.

I claim
$$
 \|\mathcal B_j\|_{H^b}\lesssim_b E_b\sqrt\lambda\,\widehat B_j,
 \qquad
 \|dc'_j\|_{H^b}\lesssim_b E_b\lambda^{-1/2}\widehat B_j.             \tag{13}
$$
To check the second time derivative in $\mathcal B_j$,
differentiate $DF=0$ to get
$D q_\alpha=-(\partial_\alpha A^{\mu\nu})\partial_\mu q_\nu$.
The projection $\mathsf S_j Dq_\alpha$ costs
$C_b\sqrt\lambda B E_b$ in $H^b$. For factors through $j+5$
use the second rule of (9) and eq:st-coeff. If one exceeds
$j+5$, only comparable frequencies return, with the sum in
(12) replacing $M_b$ by $E_b$. Commute $D$ past $\mathsf S_j$
by (12). In the chain rule for $D\nu_j$ the remaining terms
contain two factors $\mathsf S_j\partial q$, with the same
cost by (9). Smooth coefficients throughout this argument use
the first line of (9) and the companion estimate at $\gamma$.
Thus $\|D\nu_j\|_{H^b}\lesssim_b\sqrt\lambda B E_b$.
Multiplication by $f_j$ gains $\lambda^{-\rho} E$ on the
high estimate and costs at most $C_b\lambda^{-1/4} E_b$
on the low estimate. Each other term of $\mathcal B_j$
is $H'\mathsf S_j\partial q$ where $H'$ obeys eq:st-coeff
and has $H^b$ norm at most $C_b E_b$. Through $j+5$ both
factors use the improved supremum $C\sqrt\lambda B_j$.
Higher blocks of $H'$ times $\mathsf S_j\partial q$ stay
annular at the higher scale, so use the same low supremum
and square summation. This proves the first assertion of (13).

For $f_j\cdot df_j$ use the same low split on $df_j$ and
$\|f_j\|_{H^b}\lesssim_b E_b/\lambda$. At $l>j+5$ pair
$P_l df_j$ with $\mathsf S_{l-5}f_j$ first. Annular summation
and the supremum of $f_j$ give $C_b E_b\lambda^{-1/2} B_j$.
For the other pairs group by the index $k\ge l-4$ of $f_j$.
Their cost is bounded by
$$
 C_b\sum_{k\ge j+2}\mu_k^b\|P_k f_j\|_2\sqrt{\mu_k} B_k
   \lesssim_b E_b\sum_{k\ge j+2}\mu_k^{-1/2}B_k
   \lesssim_b E_b\lambda^{-1/2} B_j .
$$
This uses $X_{b+1}(f_j)\lesssim_b E_b$ and includes arbitrary
low outputs.

### Source and comparison

For the commutator term of (7) use on each slice
$$
 \|c'_j\|_{H^{\sigma_0}}\lesssim E\lambda^{-1/2-\rho}B_j,\qquad
 \|c'_j\|_{H^{b+3/4}}\lesssim_b E_b\lambda^{-3/4}B_j
$$
by the second rule in (9) applied to the square and the
corresponding $f_j$ estimates. Apply the first rule of (9)
to $c'_j[D,P_j]y$ using (12) at $b,\gamma$. The two sums
have gains $\lambda^{-\rho}$ and $\lambda^{-1/4}$, respectively.
They cost in total at most
$C_b(B^2 M_b+ E_b B^2 M+ E_b B Z)$.

In the remaining terms of (7) split $\mathcal B_j,dc'_j$
at $\mathsf S_j$, keeping the outside $A$ for last.
L39 eq:st-split bounds the low suprema by $C\lambda B^2$
and $CB^2$. Thus for $j\ge1$ the low products cost
$CB^2\|P_j z\|_2$ before the output weight by annular
inversion. Sum by the kernel $2^{-b(j-k)}$ at $k\le j+C$.
For the high coefficients, expand above $j$. Multiplication
by the input supported below $2\lambda$ costs its supremum
on $H^b$ for these coefficients, by the same one-sided kernel.
Use (13) and
$\|P_j y\|_\infty\lesssim\lambda^{-1/2}u_j$ for $j\ge1$,
$\|P_jz\|_\infty=\sqrt\lambda u_j$.
The sum costs $C_b E_b\sum_j\widehat B_j u_j\lesssim_b E_b B Z$.
For $\mathcal B_0P_0y$ use the bounded ball multiplier
at cost $C_b E_b B M$. The ball derivative obeys the same
bounds as on annuli. Multiplication by $A$ uses (9) with
the simultaneous low estimate just obtained at $b=\gamma$.
Consequently
$$
 \|\mathcal R(y)\|_{H^b}
 \lesssim_b B^2 M_b+ E_b\big((B+B^2)M+B Z\big).                      \tag{14}
$$

By (9) for $(H^{00})^{-1}$, (11) for $g=Dy$ on each slice,
(8), (14) and Cauchy–Schwarz, every prefix $K'$ from zero
on either half satisfies
$$
 \|Dy\|_{L^1_{K'}H^b}\lesssim_b D_b(v)+E_b D_\gamma(v)+
             \int_{K'} B(t)^2\|dy(t)\|_{H^b}\,dt .
$$
Here a constant times $D_\gamma$ without $E_b$ is included
in $D_b$. At zero (11) gives
$\|dy(0)\|_{H^b}\lesssim_b D_b(v)+E_b D_\gamma(v)$.
Use (4) with (8) and Gronwall on the prefix norms, then
convert back by (10)–(11) and $a_q^{-1}$. This proves (1)
without absorbing any coefficient $C_b E$.

## 5. Finite differences, checks and boundary

Take compatible data on the same plane, both lower sizes
inside the common threshold. For a fixed pair of smooth
traces the straight segment remains in that ball and its
$H^{b+1}$ size is bounded by the sum of the two sizes.
For consecutive segment parameters at distance $\delta$
let $v$ be the corresponding height increment on the earlier
background. L27 at any fixed sufficiently large integer order
gives a common smooth bound along this segment, allowed to
depend on the pair. As in L39 §5 apply the symmetric system
energy to the slope difference through order
$k=\lceil b\rceil+4$. The coefficients of its first order
principal part are smooth with all required derivatives
bounded by the common higher estimate. The remaining source
is a smooth matrix times $dv$ times a spatial derivative
of the second slope. Product differentiation and Gronwall
give $\|dv\|_{L^\infty H^k}+\|\partial_t dv\|_{L^\infty H^{k-1}}
\lesssim_{\rm pair}\delta$, the time row by the solved
equation. Taylor expansion of the divergence flux leaves
two slope differences and smooth coefficients before the
outer derivative. Thus $\|L_qv\|_{L^1_IH^b}
\lesssim_{\rm pair}\delta^2$, including the time derivative.
Sum (1) and send the mesh to zero. By smooth compatible
approximation with a fixed lower reserve, L31 and passage
on finite block lists, the constructed rough solutions satisfy
$$
 X_b(q^1-q^0;I)\lesssim_b
 \|(q^1-q^0)(0)\|_{H^b}+
 \left(\sum_i\|q^i(0)\|_{H^{b+1}}\right)
                  \|(q^1-q^0)(0)\|_{H^{3/4}}.                      \tag{15}
$$

On the affine graph $q=0$ the curvature, frame sources,
commutators and potential vanish. The gradient propagator
is unitary on every spatial shell for either sign. For an
annular packet of frequency $\lambda$ in a cap of aperture
$\theta$, the unit gradient $L^2$ normalization gives
peak size $O(\lambda^{3/2}\theta)$ by Fourier volume.
In the future phase $x\cdot\omega-t$ one has
$L'=L=\partial_t+\omega\cdot\partial_x$, $b_{\rm null}=1$.
Taking the normalized gradient column $i(-1,\omega)/\sqrt2$
times a nonnegative rescaled bump in $d\xi=\rho'^2d\rho'\,d\omega$
attains this size in the time component on the central ray
for times $|t|\lesssim(\lambda\theta^2)^{-1}$ with small implied
constant, by small phase variation. Thus the separate block
cost $\lambda^b$ in (4) already occurs on the plane. No
additional estimate for a variable optical phase is used.
In (6) a high graph input with both other inputs low has
the two factors $2^{-(k-l)/2}$ and $2^{-(k-i)/2}$. With all
three comparable the full positive weight was paid before
any output projection. These checks include parallel inputs
without assuming angular gain.

The remaining implication here for L40.1 is the physical transfer
of (15) with slope bounds on the local traces, in particular
the product of a high background norm with a lower variation
norm. The two-derivative analysis kernel of L39 alone ceases
to decay at order two. The present calculation is confined
to the common plane. No unweighted $8/3$ assertion follows.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1), steps 1–2 | 106394EE7625 |
| [Conventions](../notes/notation.md) | Plane, signs, blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-definition, eq:frame-main | B24472725A08 |
| [Energy](../tex/current.tex) | Lemma 1, eq:cur-energy | 726E074326D3 |
| [Coefficient derivatives](../tex/propagation.tex) | eq:pr-coeff and proof | 38C7D1A39BB5 |
| [One-form transfer](../tex/transfer.tex) | eq:trf-goal, as used in L25 | CD946C94DD26 |
| [Observations](../tex/counting.tex) | eq:cnt-finite, §3.1 | 4B6C648D4DDB |
| [Higher energy](../tex/higher.tex) | eq:hi-gauss, eq:hi-slot, §§3–5 | A0BFF4CCCF0C |
| [Common interval](../tex/construction.tex) | eq:sm-solved, Lemma 4 | CF0679C22C1B |
| [Jacobi calculation](../tex/jacobi.tex) | eq:jac-block, eq:jac-shift, Lemma 2 | 6EC8BB96984C |
| [Completion](../tex/completion.tex) | eq:lim-regularity, eq:lim-mass | 7E3A111AEA50 |
| [Lower variation](../tex/stability.tex) | §§2–5, eq:st-source, eq:st-split, eq:st-absorb | 8EB95FB7CF9D |
