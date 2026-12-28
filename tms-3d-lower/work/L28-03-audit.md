# L28-03 · Independent review of Jacobi forcing and vertical variations

25 December 2026 · [Card](L28.md) · [Manuscript](../tex/jacobi.tex)
· [Products](L28-01-products.md) · [Vertical](L28-02-vertical.md)

I derived the input sum, a coordinate proof of the vertical equation,
a localized finiteness argument and the concentration scaling from
the card and permitted modules before reading the drafts. I find
no unsupported inference in §§1–5 of the revised manuscript under
the hypotheses below. The first estimate still needed along the
comparison route of §6 is (A10).

| Statement | Verdict |
|---|---|
| §1, normalized graph and propagation | Supported on each closed subinterval with its own mass bound, uniformly through both ends of the exponent range. |
| §2, Lemma 1, (L28.1) | Supported including the absolute triple sum, all orderings and the ball. |
| §3, Lemma 2, (L28.2) | Supported for the signed potential, inhomogeneous equation and full derivative with the indicated representative. |
| §4, Lemma 3, (L28.3) and vertical estimate | Supported. The proof also permits the single-slice representatives specified below. |
| §5, sharpness | Supported for the source and absolute work. Both drafts additionally attain the signed integral on every admissible plane. |
| M0.A | Absolute (M0.3) follows under the mass hypothesis. (M0.2) is false by the transverse test below. (M0.1) remains open here. |
| M0.C | The flat cap and trace estimates and the graph current calculation are supported. The graph cap trace in Products (8) and Vertical (14) is a proposed input only. |
| §6 | The differentiated remainder and required source norm are correct. The comparison itself is reserved. |

## Scope, subintervals and inputs

Use $m=\operatorname{diag}(-1,1,1,1)$, $P=d_X\phi$,
$Q=1+m^{-1}(P,P)$, $\phi=c_0+p\cdot X+f$,
$|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$.
Work on the original slices in the constant chart $y=C_pX=(t,x)$
of L27 §1. Here $C_p^Tm C_p=m+p\otimes p$,
$\det C_p=\sqrt{Q_p}$ and $t=n_p\tau$ with $n_p>0$.
Take a smooth exact solution with $Q\ge Q_p/2$,
$F=f\circ C_p^{-1}$, $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$ closed, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ sufficiently small.
Let $K$ be any closed subinterval of length $h>0$ satisfying
$\mathcal I(K)=\int_K\sum_{l\ge0}\mu_l\|q_l(t)\|_\infty^2dt\le1$.
Take $\mu_l=2^l$, $q_l=P_lq$ for the agreed spatial cutoffs,
including $P_0$. Use $dt,dx$ and positive component norms. Allow
only the plane bounds, fixed cutoffs and profiles in estimate
constants and thresholds, uniformly in $\gamma$, higher norms,
truncations, intervals and time direction.

In the original manuscript at line 76 and Products line 25,
“closed” must be read as “closed subinterval” as on the card.
For example let $J=[0,1]$, $K=[0,1/4]\cup[3/4,1]$ on the plane.
Multiply a nonzero free wave with smooth compact Cauchy data of
positive derivative energy by a smooth time cutoff zero near the
first component and one near the second. With $s_0=0$ the right
side of (L28.3) vanishes, yet $A>0$. Face propagation across
a gap would require the missing source there. The revised line 76
makes the restriction explicit. Deleting just “subinterval ” there
reproduces the original SHA-256 prefix 441A7A353706.

L25 defines $b_l$ with $\mu_l\sup_K\|q_l\|_2$ and the **separate**
suprema of all four first derivatives in $L^2$. Its $H_\gamma$
is the $\ell^2$ norm of $\mu_l^\gamma b_l$. Unit weights in
L19 Lemma 3 have margin $\min(1-\gamma,\gamma)\ge1/4$.
Apply that lemma with $J$ replaced by $K$ and use finite overlap
of the spatial blocks on either initial face $s$. This gives
$$
 H_\gamma(K)\lesssim e^{C\mathcal I(K)}
                 \|q(s)\|_{H^{1+\gamma}}\lesssim E .                 \tag{A1}
$$
This is precisely the temporary propagation step at L25 lines
405–426. No weighted trace or summability of the positive
endpoint mass majorant is invoked. A formal interchange of the
sum and supremum would fail already for $M$ unit entries
on disjoint time bumps, giving $\sqrt M$ versus one.

## The mixed product

For a locally $C^2$ scalar through both faces put
$G=dZ$, $A=\sup_K\|G\|_2$ and
$\mathcal E=A+\|\square_{\mathbf g}Z\|_{L^1_K L^2_x}$.
Assume first $\mathcal E<\infty$ and $Z(t)\in L^6_x$.
Use any entries $U$ of the four types in Lemma 1. L25 lines
231–262 and 335–345 apply to the full $U$ and to $G$ since
$(\mathbf D^\alpha G_\alpha,dG)=(\square_{\mathbf g}Z,0)$.
Neither input has a spatial support restriction. Both temporal
signs and the stationary modes are included by L24. The
$p_t>3$ difficulty at L24 lines 767–773 is dealt with there by
subtraction. Its lemma covers every $2<p_t<\infty$ needed here.

For $a=1/p_t$ and $1/p_x=1/2-a$ write $Y_a=L^{p_t}_K L^{p_x}_x$.
At $\sigma=1/2$ in L25, $\alpha=1/3$ and $X=\mathcal I(K)$.
At each $\lambda=\mu_j\ge2$ the count is
$N_j\lesssim1+(\lambda h)^{1/3}$. Sum the ordinary $p_t$
powers on that input's pieces. The cost multiplier is
$$
 \lambda^{2a}\Big(\sum_I\min(1,\lambda |I|)\Big)^a
 \le\lambda^{2a}\min(N_j,\lambda h)^a
 \lesssim h^{a/3}\lambda^{7a/3}\min(1,(\lambda h)^{2a/3}).
$$
Use $D_j=\lambda^{-\gamma}c_j$ as the graph input and
$\mathcal E$ for $G$. On the annulus invert the projected
spatial gradient by $-\mathrm i\xi^T/|\xi|^2$ with a smooth
enlargement. The scaled kernel costs $C/\lambda$ in $L^1$.
Thus for $\Delta=\gamma-2/3$,
$$
 \begin{aligned}
 \|P_jU\|_{Y_a}&\lesssim h^{a/3+\Delta}
             \lambda^{(7a-2)/3}c_j
                 &&(28a\in\{7,8,9\}),\\
 \|P_jZ\|_{Y_a}&\lesssim h^{a/3}
             \lambda^{(7a-3)/3}\mathcal E
                 &&(28a\in\{11,12,13\}).
 \end{aligned}                                                       \tag{A2}
$$
Indeed $\Delta\le1/12<1/6\le2a/3$ on the graph slots, so each
minimum times $\lambda^{-\Delta}$ costs at most $h^\Delta$.

At $j=0$ the graph costs $Ch^a D_0$. For $Z$ the three spatial
exponents are $28/3,14,28$. Convolve from six at unit scale
and use $\|Z(t)\|_6\lesssim\|\partial_xZ(t)\|_2$.
For the latter inequality the three line integrals of
$|\partial_i |Z|^4|$ each have $L^1$ norm at most
$4\|Z\|_6^3\|\partial_i Z\|_2$ for compact smooth $Z$.
Cauchy–Schwarz in the first variable and then the other two
bounds $\|Z\|_6^6$ by the product of their square roots.
After approximation the gradient error at a cutoff of radius
$R$ is bounded in $L^2$ by $C\|Z\|_{L^6(R<|x|<2R)}\to0$.
This proves (A2) at zero without a scalar $L^2$ norm.

For indices $(i,l,j)$ in slot order $(U_1,U_2,Z)$ let $r,s$
be the first and last slots after sorting by index and then
position. Take $28a=(8,8,12)+\mathbf1_r-\mathbf1_s$ with
coordinate unit vectors. The three reciprocals sum to one,
their spatial partners to $1/2$. Applying spatial Hölder and
then time Hölder to (A2) yields
$$
 C h^{2\gamma-1} c_i c_l\mathcal E\,
    2^{-(\max(i,l,j)-\min(i,l,j))/12}.                            \tag{A3}
$$
The three residual powers in increasing order are
$(1/12,0,-1/12)$. Combining at equal indices leaves the
same formula, including factor one at a triple tie. The
unshifted triple at that tie in Vertical gives the same result.
There is no product of interval counts. Without a shift at
unequal indices the absolute majorant loses all decay in $j$.

Put $d=|i-l|$. The $j$ sum costs at most
$2^{-d/12}(1+d+2\sum_{k\ge1}2^{-k/12})$. The two tails of
the kernel from $\mu_l^\gamma b_l$ to $c_i$ have rates
$1-\gamma$ for $l\le i$ and $\gamma$ for $l>i$. Both
convolutions are uniformly summable, so Young and Cauchy–Schwarz
give the absolute triple sum. Rectangular partial sums converge
on each slice in $L^2$ by $L^6$ approximation for each entry.
The fixed graph has bounded $L^6$ entries by the solved time
row, smooth slope and bounded frame. Together with the
representative estimate these bounds also justify dominated
convergence for identification. Bounded coefficients may be
applied after multiplication. Every output is covered, including
a low output from cancelling high inputs. No orthogonality of
the products was used.

## A coordinate check of sign, density and representatives

Take $\ell=C_p^{-T}p$, $a=a_q=Q^{-1/2}$, $a_0=Q_p^{-1/2}$,
$\mathbf g=C_p^{-T}(m+P\otimes P)C_p^{-1}$, $H=\mathbf g^{-1}$,
$U=H(\ell+q)$, $M_{\alpha\beta}=\partial_\alpha q_\beta$.
Then $\Theta=a M$ with the upward normal and $H:M=0$.
The graph connection is $U^\lambda M_{\alpha\beta}$, so
$\square_{\mathbf g}=H^{\alpha\beta}\partial_{\alpha\beta}$ on
scalars. Since $1-(\ell+q)(U)=a^2$, differentiation in a
slope direction $z$ gives
$$
 \begin{aligned}
 d_qH[z]&=-U\otimes Hz-Hz\otimes U,\qquad
 d_qU[z]=a^2 Hz-U\,z(U),\\
 d_q a[z]&=-a\,z(U),\qquad
 d_q^2 a=a(2U\otimes U-a^2 H).
 \end{aligned}
$$
Differentiate the trace in direction $\partial_\sigma$ for any
chart coordinate index $\sigma$ and commute ordinary derivatives.
Then
$$
 \square_{\mathbf g}q_\sigma
    =2U^\nu H^{\alpha\mu} M_{\sigma\mu}M_{\alpha\nu}.
$$
The resulting chain rule for $a$ cancels exactly the two $U$
factors in $d_q^2 a$. What remains is
$$
 \square_{\mathbf g}a
   =-a^3 H^{\alpha\mu}H^{\beta\nu}M_{\alpha\beta}M_{\mu\nu}
   =-a\mathcal V .                                                \tag{A4}
$$
This agrees with the manuscript's normal projection. In that proof
the commutator on the covector index of the immersed tangent
column is tangent, giving Codazzi by normal projection. Differentiating
the normal uses the minus sign in the Weingarten equation.
The same projection onto a constant negative tangent column of
the plane gives $a\partial_i F$ in Products. The decomposition
of the vertical unit vector in Vertical gives
$\mathbf D_\alpha U^\beta=a\Theta_\alpha{}^\beta$ and
$\partial_\alpha a=-\Theta_{\alpha\beta}U^\beta$, also consistent
with (A4).

The strong coordinate flux is
$\mathcal P(q)=C_p a m^{-1}P$ with $d\mathcal P(q)=aH$.
The weak physical integral in the chart acquires the constant
$a_0$ from its Jacobian. Since $\varrho=a_0/a$,
$$
 \begin{aligned}
 (\square_{\mathbf g}+\mathcal V)(av)
   &=a\square_{\mathbf g}v+2H(da,dv)
     =\partial_\alpha(aH^{\alpha\beta}\partial_\beta v),\\
 \varrho^{-1}\partial_\alpha
    (\varrho a^2 H^{\alpha\beta}\partial_\beta v)
   &=a(\square_{\mathbf g}+\mathcal V)(av).
 \end{aligned}                                                     \tag{A5}
$$
In particular a source in the second row must be divided by $a$.

The solved time row gives $|\partial_t q|\lesssim|\partial_xq|$.
Bernstein, Cauchy–Schwarz and $\gamma-1/2\ge1/6$ give
$\|\partial_x q\|_3+\|q\|_\infty\lesssim
\sum_l\mu_l^{3/2}\|q_l\|_2\lesssim E$.
Thus $a\simeq1$ and the $L^\infty$ variation from the plane
of $a^{\pm1}$ and $L^3$ norm of $d(a^{\pm1})$ are bounded by
$C\delta_p$, $\delta_p=(|p|+E)E$. For $Z=a(v-c)$ with $c$
constant, the two product rules give the relative errors in
Vertical (5) by the slice inequality. This proves equivalence
for the full derivative whenever one representative is in
$L^6$ and one full derivative is in $L^2$.

At a single such derivative trace for $v$, invert the curl-free
spatial gradient on $1/R<|\xi|<R$. The gradients of these $H^1$
primitives converge to the given gradient in $L^2$ by Plancherel.
The slice inequality gives an $L^6$ limit. Equality of distributional
gradients identifies the difference with one constant $c$, unique
since no nonzero constant is in $L^6$. Subtract this $c$ once.
The removed $ca$ solves (A4) and may have nonzero derivative.
A time-varying constant changes $dv$, and a constant subtracted
directly from $Z$ changes its source by a multiple of $\mathcal V$.

## From one trace to uniform forced energy

Assume $Z$ locally $C^2$ up to both faces with
$Z(s_0)\in L^6$, $dZ(s_0)\in L^2$ at any $s_0\in K$ and
$f_Z=\|F_Z\|_{L^1_KL^2_x}<\infty$,
$F_Z=(\square_{\mathbf g}+\mathcal V)Z$.
Use the current of L16 for $G=dZ$ and $Y=e_0$ of L13,
summing real and imaginary parts separately. For one real field,
$$
 \begin{aligned}
 S&=G\otimes G-\tfrac12\mathbf g H(G,G),\qquad
 \mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta,\\
 \partial_\alpha(\varrho\mathfrak j^\alpha)
   &=-\varrho\left(Y(Z)(F_Z-\mathcal V Z)
                   +S^\alpha{}_\beta\mathbf D_\alpha Y^\beta\right).
 \end{aligned}                                                      \tag{A6}
$$
Metric compatibility gives the stress derivative with zero curl.
In the orthonormal frame, the contraction of $S$ with
$\mathbf D Y$ uses two diagonal metric factors as in Vertical
(6). Its value is half the contraction against the deformation
tensor. We use the bound for the full $\mathbf D Y$ by $C B^2$.

Here $T=-nHdt$, $n=(-H^{00})^{-1/2}$,
$\partial_t=nT+\beta_{\rm sh}$ with $\beta_{\rm sh}^i=n^2H^{0i}$.
For $D=2\varrho\mathfrak j^0$ and $V=2\varrho\mathfrak j^{\rm sp}$
we have $D\,dx=2S(T,Y)d\mu_g\simeq|G|^2 dx$ and
$|V|\le(|\beta_{\rm sh}|+n\|g^{-1}\|_{\rm op}^{1/2})D\le2D$.
Indeed $2\mathfrak j=|G(e)|^2Y-2G(Y)\sum_i G(e_i)e_i$
is future causal or zero. The density uses $n\mathfrak j^0=S(T,Y)$,
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
The upper face has sign $+$, the lower $-$ in increasing time.

For finiteness only let $C_q=\sup_K(\|\mathcal V\|_3+
\|\mathcal V\|_\infty)$, finite also with $|\Theta|^2$ by
smoothness and the time equation. At $t=s_0+\sigma r$,
$\sigma=\pm1$, take the ball $B_r^*=B(0,R-2r)$, $R>3$.
In the derivative of its integral of $D$ the boundary term
$-2D-\sigma V\cdot\nu_{\rm out}$ is nonpositive. Write
$M(r)=(\zeta^2+\int_{B_r^*}D\,dx)^{1/2}$, $\zeta>0$.
The potential term in the upper bound for $M'$ costs at most
$$
 C\|\mathcal V Z(t)\|_{2,B_r^*}
 \le C C_q\Big(\|Z(s_0)\|_6+C\int_0^r M(r')\,dr'\Big)
$$
by nesting and integration at fixed spatial points. Other terms
cost $C B(t)^2 M+C\|F_Z(t)\|_2$. Gronwall on
$M+\int_0^r M$, then $\zeta\downarrow0$, $R\uparrow\infty$
proves $A<\infty$. Equivalently add $|Z-Z(s_0)|^2$ to $D$
as in the manuscript. Its derivative costs $C(D+|Z-Z(s_0)|^2)$
and the same lateral sign holds. The difference is now in $H^1$
on every slice by time integration and the gradient bounds.
Thus the $L^6$ representative propagates and
$P_Z=\||\Theta|^2 Z\|_{L^1_KL^2_x}<\infty$. Discard $C_q$.

The full-space identity now follows using a fixed cutoff with
flux error $O(hA^2/R)$. L16 Lemma 1 applies since
$|\mathcal V|\lesssim|\Theta|^2$. It gives $dZ\in C(K,L^2)$
and the first bound below. Equations (A2)–(A3) give the second,
with $\kappa=h^{2\gamma-1}H_\gamma(K)^2$,
$$
 A\le C(\|dZ(s_0)\|_2+f_Z+P_Z),\qquad
 P_Z\le C\kappa(A+f_Z+P_Z).                                       \tag{A7}
$$
By (A1) choose $\varepsilon$ first for the inputs, then so the
coefficient of $P_Z$ after substitution is at most $1/2$.
Absorbing also with $A$ retained proves both upper bounds of
Lemma 3. The absolute work costs $CAP_Z\lesssim\kappa A(A+f_Z)$.
For homogeneous fields this proves (M0.3) at $\gamma=2/3$
with absolute integrand. Decay to zero and finite spatial gradient
suffice for a trace representative by applying the slice bound to
$(|Z|-\eta)_+$ and letting $\eta\downarrow0$.

By (A5) one finite derivative trace of $v$ suffices when its
strong divergence source is finite. Choose $c$ at that trace,
apply the preceding argument to $a(v-c)$ and convert back.
This proves the stronger Vertical (10). The manuscript already
assumes representatives on all slices. For a cutoff $\zeta_1$
the new source has both additional terms
$2H(d\zeta_1,dZ)+(\square_{\mathbf g}\zeta_1)Z$.
No uniform localized comparison follows just by dropping them.

## Counterexamples and length powers

On the reference plane $H=m^{-1}$, $a=a_0$, $\mathcal V=0$.
At $q=0$ with a nonzero Hessian a mixed time-space entry
contributes $-2\Theta_{0i}^2$. For the compact data in Vertical
§7 the solved $00$ entry is $A+B+D/2$, giving
$(\Theta_{LL},\Theta_{\underline L\underline L},
\Theta_{L\underline L},\Theta_{22})=a_0(4B,4A,D,D)$ at the
point for $L=\partial_t+\partial_1$. Hence
$\mathcal V=a_0^2(8AB+3D^2/2)$ and
$\mathbf{Ric}_{LL}=4a_0^2BD$. Small coefficients at fixed
cutoff give the claimed jets by L27. Varying $A$ alone
preserves the tangent slots at the point. At $p=0$,
$\partial_{\alpha\beta}a=-m^{-1}(\partial_\alpha q,
\partial_\beta q)$ there, verifying (A4) for either sign.

For $u=x^1-t$, $F=f_\circ(u)$, $D_0=m^{-1}du$,
$c_1=\ell(D_0)$, direct multiplication gives
$\mathbf gD_0=(1+c_1f_\circ')du$ and the rank-two determinant
gives $\varrho=1+c_1 f_\circ'$ for small amplitude.
Thus $H(du,du)=0$, the trace equation holds and $\mathcal V=0$.
The uncut example in §5 is pointwise only. For Vertical's
finite energy version choose $c_1 f_\circ''(0)\ne0$ and cut
the data outside radius two to vanish by radius three.
With a fixed profile of sufficiently small amplitude L27 applies.
The slope difference satisfies the symmetric system of L27
with a bounded matrix multiplying that difference on the cone.
For every unit spatial covector $\omega$, the eigenvalues
of $\omega_i\mathsf A^i$ are $0,0,\pm1$ at zero. Hence the
absolute $\mathsf S$ flux is bounded by twice its energy
density for small slopes. Integration over $|x|<2-2|t|$
and Gronwall in both directions give exact agreement there
for $|t|<1$. This realizes $da\ne0$ even on a finite energy
graph.

Dropping the representative in Lemma 1 fails with $Z=1$,
$U_1=U_2$ nonzero. For Lemma 3 on a fixed graph with
$\mathcal V(0)\not\equiv0$ use Vertical's
$Z=1-t^2\mathcal V(0)/(2H^{00}(0))$. Then $dZ(0)=0$,
$F_Z(0)=0$ and the smooth slope bounds give
$\|F_Z(t)\|_2=O(t)$ by differentiation. On $[0,h]$ the
source costs $O(h^2)$ while $\|\mathcal VZ\|_{L^1L^2}\gtrsim h$.
The missing representative cannot be bypassed by small $h$.

For all three sharp examples, take fixed compact chart profiles
$(f,g_*)$, unscaled data $\delta(f,g_*)$ and use L27 Lemma 3
on a fixed two-sided interval about zero. On this interval the
slope and its fixed derivatives cost $O(\delta)$ in $L^2\cap L^\infty$
by the integer bounds and the solved time equation. L27 Lemma 4
also supplies the longer interval used in Vertical by taking the
weighted hypothesis for the fixed unscaled smooth profiles.
At $s=0$, $\delta^{-1}\partial q^\delta$ has spatial block
$\partial_x^2 f$, mixed block $\partial_xg_*$ and time-time entry
$\Delta_x f+O(\delta)$ in both norms. The normalized entries
vary by $O(|s|)$ there.

Take $R=2^j\to\infty$, $\delta=\eta R^{1/2-\gamma}$,
$F=R^{-1}F^\delta(Rt,Rx)$, $Z=R^{1/2}a\partial_\alpha F/\delta$
with $\alpha=1$ or $0$ and $h=c_*/R$. The chart equation
and margin persist. Differentiate the exact flux in that
coordinate and apply (A5) to get $F_Z=0$. Bernstein from
$L^2,\dot H^4$ gives
$$
 \|P_lq\|_\infty\lesssim
 \delta\min\{(\mu_l/R)^{3/2},(\mu_l/R)^{-5/2}\}.
$$
Thus $\mathcal I\lesssim\delta^2$. The block suprema in this
display sum to $O(\delta)$ so the L13 frame product and Gram
correction give $e-I_4=O(\delta)$, as is $\varrho-1$.
The scaled $H^{1+\gamma}$ slope norm is bounded by
$C\delta R^{\gamma-1/2}$, with matching lower bound from the
initial profile on a fixed nonzero Fourier annulus before scaling.
Hence $H_\gamma\simeq E\simeq\eta$ by (A1) and finite overlap.
Also $A\lesssim1$, $\sup\|Z\|_2\lesssim R^{-1}$ and
$\|\mathcal V\|_\infty\lesssim R^2\delta^2$, so $\mathcal E\lesssim1$.
The scaled graphs use the given-graph hypothesis, with no
uniform weighted trace requirement after scaling.

* Manuscript §5 takes $p=0$ and data with limiting Hessian
  $M_{00}=M_{11}=1$, $M_{01}=M_{10}=1/2$ at zero, all
  other entries zero. Its signed square is $2-2/4=3/2$.
  The normalized spatial derivative and its time derivative
  are one and $1/2$. Their lower bounds persist on a fixed
  small cylinder by the uniform derivative estimates.
  On the scaled cylinder, $|\partial a|\lesssim R\delta^2$
  and $|e_0-\partial_t|\lesssim\eta^2$, so the positive
  lower sizes for $\mathcal V,Z,e_0(Z)$ are
  $R^2\delta^2,R^{1/2},R^{3/2}$ up to constants. The source
  norm has measure factor $R^{-5/2}$ and the absolute work
  $R^{-4}$. Both are bounded below by a multiple of
  $\delta^2\simeq\eta^2h^{2\gamma-1}$. This local sign
  calculation alone bounds the absolute integral from below.
  This plane is available when $q_1\le1$.
* Products (4)–(5) uses $\alpha=1$, $g_*=\zeta_* f$.
  Vertical §7 uses $\alpha=0$, $g_*=\epsilon_*\Delta_x f$.
  These give signed lower bounds on any admissible plane.
  Put $D_f=(\Delta_x f)^2+|\partial_x^2 f|^2-2|\partial_xg_*|^2$.
  At fixed $s=Rt$ change variables to $y=Rx$. The spatial
  integral of $\varrho\mathcal V Z e_0(Z)$ divided by
  $R\delta^2$ is
  $$
   a_0^4\int D_f
        \begin{cases}
          f_1\partial_1g_* & \alpha=1,\\
          g_*\Delta_x f & \alpha=0
        \end{cases}dy
       + O(\delta+|s|),\qquad f_1=\partial_1 f .                    \tag{A8}
  $$
  Indeed, after scaling the derivative of $a$ costs
  $O(\delta)$ in $L^2_y\cap L^\infty_y$, and all factors in
  the integrand after normalization have the preceding bounds.
  In differences use two field factors in $L^2_y$ and the
  others in $L^\infty_y$. This controls the integrated error
  without varying-support assumptions. The two leading
  integrals are positive for small fixed $\zeta_*,\epsilon_*$
  by the prescribed nonzero jet, respectively by
  $\int(\Delta_x f)^4>0$ for nonzero compact $f$.
  Choose $c_*,\eta$ small using the uniform lower bound on
  $a_0$. Integration in increasing time on either half gives
  a positive multiple of $\delta^2$ and $A\simeq1$ follows
  also from the corresponding nonzero initial derivative.

By slice Cauchy–Schwarz and $|\mathcal V|\lesssim|\Theta|^2$,
a uniform increase of the length power in the product, source
or work estimates is impossible. These examples test the
power in the small forcing term, with the initial energy in
(L28.3) left unchanged.

## M0.A and C beyond the manuscript

**Flat cap sum and the transverse test.** Write
$\xi=\epsilon\rho\omega$ with velocity $\omega$, so the Hessian
of the half-wave of amplitude $-\rho^{-2}a(\xi)$ has multiplier
$\ell_\omega^{\otimes2}a$, $\ell_\omega=(-1,\omega)$,
$d\xi=\rho^2d\rho\,d\omega$. The positive norm is $2\|a\|_2$.
The two tensors at opposite signs for fixed $\xi$ are Euclidean
orthogonal. At aperture $\theta$ the cap volume
$O(\lambda^3\theta^2)$ gives the stated square-root volume
bound. On a full cap the normalized constant input attains
it in the time-time entry for
$|t|\lesssim(\lambda\theta^2)^{-1}$ and offsets at most small
multiples of $\lambda^{-1},(\lambda\theta)^{-1}$ along and
across the ray. The phase there is bounded by a small constant
by the longitudinal quadratic angular error.

For both signs in each slot the Lorentzian symbol is
$(1-\omega\cdot\omega')^2=|\omega-\omega'|^4/4$ after the
radial factors are removed. Equivalently for spatial directions
it is $(1-\epsilon\epsilon'\omega_{\rm sp}\cdot\omega'_{\rm sp})^2$.
Use half-open dyadic cubes on velocities, stopping at the first
scale $\theta$ where the two cubes have distance at least
$\theta$. A parent pair failed that test, so the separation
is $O(\theta)$, giving bounded degree per cube per scale.
The diagonal has zero product measure. Expansion about one center
gives a finite sum of separated bounded input multipliers times
$\theta^4$. Cauchy–Schwarz on the two input families and the
geometric sum lose no powers even with transverse pairs.
This justifies the angular argument of Products, also for the
trace calculation in Vertical. A ball output of radius $M_{\rm out}$
costs $C d M_{\rm out}^2$ at unit energies by the slice $L^1$
product and convolution to $L^3$. For $M_{\rm out}\ll\lambda$
the inputs are comparable, and opposite signs require
$\theta\lesssim M_{\rm out}/\lambda$ by the frequency sum.
Equal signs allow antipodal velocities.

At $\mu\le\lambda$, L23 with $q=0$, $M=1$ and $d\le1$ permits
$(4,4)$ at $\lambda$ and $(12/5,12)$ at $\mu$, with input
multipliers absorbed into the amplitudes. The time reciprocals
sum to $2/3$, the spatial reciprocals to $1/3$. This proves
Products (6), $C d^{1/3}\lambda^{1/2}\mu^{5/6}$ at unit
energies, using Bernstein at the input ball. The weighted kernel
is $d^{1/3}(\mu/\lambda)^{1/6}$, summable on one free evolution.
Adding independent equal length costs on the diagonal can instead
pay $d^{-2/3}$ over unit time.

For (M0.2) the claimed $C\lambda$ fails. I checked Products
lines 399–480 as follows.

1. Dilate to frequency one and $R=\lambda^{2/3}$. For the first
   narrow fixed velocity box use the L23 §3.1 walk
   $Y(s)=(s,b'W_{\lfloor s\rfloor})$. For lag $v\gg1$ the
   expectation against the constant time test uses
   $e^{-(b')^2 n|\zeta'|^2/2}\cos(v(\sqrt{z^2+|\zeta'|^2}-z))$
   on a fixed positive $z$ interval, $n\simeq v$. The integral
   without cosine is $\gtrsim((b')^2n)^{-1}$. The error is
   $O(v((b')^2n)^{-2})$ by the transverse second moment.
   Choose $b'$ large. Integrating and dividing by $R$ gives
   $c\log R-O(1)$ for the expected squared adjoint norm.
   For a realizing walk use the normalized adjoint image $a$.
   The absolute time integral of its scalar row on $Y$ is
   $\gtrsim\sqrt{R\log R}$ by pairing with $R^{-1/2}$.
2. Take a positive second profile of unit norm on a fixed
   transverse patch and its Hessian $B$. Divide $a$ by
   $\ell_\omega^{\otimes2}:_m B(0,0)$, bounded away from zero,
   to form the first Hessian $A_*$. Translate copies $B_i$
   to midpoint events on $Y$ on $n_*\lesssim R/\eta_0$
   subcells of length at most $\eta_0$ split at all integer
   jumps. On each such cell the contraction recovers the
   scalar row up to $O(\eta_0)|A_*|$. The error in time is
   $O(\eta_0\sqrt{R\log R})$ by rescaling L23 (eq:disp-set)
   from $d=\lambda^{-1/3}$. Fix $\eta_0$ small.
3. With independent signs and $B_\sigma=n_*^{-1/2}\sum_i
   \sigma_i B_i$, conditioning on $\sigma_i$ gives expected
   absolute contraction at least $n_*^{-1/2}|A_*:_m B_i|$
   on that cell. The expected squared slice supremum of
   $B_\sigma$ is four by single-sign propagation. Unit-ball
   Bernstein on the product controls every sample by its
   spatial $L^3$ norm. Comparing expected numerator to
   expected denominator gives a ratio $\gtrsim\sqrt{\log R}$
   for some choice. Reflection and conjugation cover the
   other signs. Expanding into four real products preserves
   the lower bound up to a fixed factor for one pair.
4. The height dilation $\lambda^{-1/2}f_i(\lambda t,\lambda x)$
   preserves Hessian energies and multiplies the product norm
   by $\lambda$. Polarization then gives a real $f=f_1\pm f_2$
   with the self-contraction of order at least
   $\lambda\sqrt{\log\lambda}$ on $[0,d]$.
   At fixed $\lambda$ take initial slope $a_*df(0)$.
   The L27 small trace costs at most
   $C a_*\lambda^{2/3}\sqrt{1+\log\lambda}$ at equality.
   The solved system's source relative to the constant
   system at zero is $O_\lambda(a_*^2)$ in $C_tH^3_x$
   by the smooth integer estimates. The constant symmetric
   energy with zero initial difference gives
   $q-a_*df=O_\lambda(a_*^2)$ in $C_tH^3_x$ and the equation
   in $C_t^1H^2_x$. Expanding the two Hessians and coefficients
   in $L^1_JL^3_x$ costs $O_\lambda(a_*^3)$ in the potential.
   For each $\lambda$ reduce $a_*$ so this is less than half
   the leading lower bound. Since $H_{2/3}([0,1])\lesssim
   a_*\lambda^{2/3}$, we obtain
   $$
    \|\mathcal V\|_{L^1_{[0,d]}L^3_x}
       \gtrsim d\sqrt{\log\lambda}\,H_{2/3}([0,1])^2 .              \tag{A9}
   $$

This defeats the uniform linear-in-$d$ bound for those intervals.
The ratio on the right of (A9) tends to zero after dividing by the
squared slope norm. Products uses amplitudes chosen separately at
each frequency. The earlier M0-06 quantitative amplitude choices
are unnecessary here. On general graphs applying L25 (eq:cnt-finite)
twice at $(3,6)$, $h=1$, gives the diagonal majorant
$\lambda^{2/9}c_j^2$ at equality, unbounded on single unit sequence
entries as $j\to\infty$. That obstruction to this proof leaves
(M0.1) open. The scalar factor in (A3) accounts for the different
conclusion in (M0.3).

**Characteristic slots and phase error.** For a regular future
optical function $u$, $L'=Hdu$, $b^{-1}=-Tu=|\nabla u|_g$,
$L=bL'=T+N$, $\underline L=T-N$. The affine property follows
by differentiating $H(du,du)=0$. Coarea gives
$dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$. On the boundary
of $u>r$, $-\mathfrak j(u)=b^{-1}S(L,Y)$, so the flux
measure is $n\,dt\,d\mu_\gamma$. In the decomposition
$Y=\tau_*T+yN+\sum z_Ae_A$, put $d_\pm=\tau_*\pm y$.
Then
$$
 2S(L,Y)=d_+G_L^2+2G_L z\cdot G_A+d_-|G_A|^2
        =d_-|G_A+zG_L/d_-|^2+G_L^2/d_- .
$$
Indeed $d_+d_-=1+|z|^2$, $d_\pm\simeq1$ by the graph bounds.
Interchange $L,\underline L$ and $+,-$ for the other flux.
Apply this to real locally $C^1$ forms with the finite norms
in L16. In (A6) the extra curl term in the metric divergence
is $-G^\alpha Y^\beta(dG)_{\alpha\beta}$. For
$G=\Theta(\cdot,e_b)$ both sources are controlled by
$C B^2|\Theta|$ by L16 (eq:cur-codazzi).
The flux gives all $L$ and horizontal first slots. Raising
a null index interchanges $L,\underline L$ with factor $-1/2$.
This gives Vertical's four terms for $\mathcal V$, including
$\Theta_{LL}\Theta_{\underline L\underline L}/2$, whose second
factor is missing, also needed by
$\mathbf R_{L\underline L L\underline L}$.
Gauss and trace give
$\mathbf{Ric}_{LL}=\Theta_{LL}\operatorname{tr}_\gamma\Theta
-\sum_A\Theta_{LA}^2$.

With $\alpha=-T\widetilde u$, $\beta=|\nabla\widetilde u|_g$
positive and bounded above and below, take the proxy
$N=\nabla\widetilde u/\beta$, $d=\alpha+\beta$,
$p_*=\beta^2-\alpha^2$. Then
$H d\widetilde u=(d/2)L-(p_*/(2d))\underline L$ and coarea
has density $n/\beta$. Integrate the divergence of
$W(\widetilde u-r)\mathfrak j$ for Vertical's $0\le W\le1$,
$0\le W'\le C\lambda$. Moving the derivative of $W$ to the
left gives $W'(-\mathfrak j(\widetilde u))$. Retain the
negative part of $p_*$ on that side and estimate the positive
part by $C\lambda\|(p_*)_+\|_{L^1L^\infty}A_G^2$.
This proves Vertical (13) with its stated global regularity.
For exact phases the bound is independent of the width, so
approximate identities and coarea on compact regular charts,
then positive exhaustion, give the bound at each regular level.
For $G=d(x^1-t)$ and $\widetilde u=(1+\eta)x^1-t$ in flat
space the signed density is $-\eta$, verifying both signs
pointwise. A defective phase gives only the averaged result.
L22 (eq:err-signed) agrees term by term after replacing its
$h,A,c$ by Vertical's $w,A_{\rm c},c_{\rm c}$. Its leading
negative square alone does not control the positive part.

For a flat sheet $x=(t+r)\sigma+y$ with $y\perp\sigma$,
$\sigma=\epsilon\omega_{\rm sp}$, the second wave's transformed
time frequency is $\sigma\cdot\xi'-\epsilon'|\xi'|$.
At fixed nonzero transverse frequency the map is strictly
monotone in the longitudinal frequency with absolute derivative
$J'=1-\epsilon'\sigma\cdot\omega'_{\rm sp}$. Evaluating the
tensor on $(L,L)$ multiplies by $(J')^2$. Sheet Plancherel
therefore weights the squared input by $(J')^3$. At gap
$O(\theta)$ this costs $C\theta^3$ in norm. Radial Plancherel
in the first input costs $C\lambda$ from $\rho^2d\rho$, and
integration in one angular cap costs $C\theta$ by Cauchy–Schwarz.
This proves the flat $L^2_{t,x}$ bound with
$C\lambda\theta^4$ per pair of unit energies. Reversing roles
also gives $C\mu\theta^4$. The bounded-degree sum above applies
at every scale. Transverse pairs have no small angular factor.
The flat $L^2$ calculation and (A9) concern different norms.

On a graph the principal pair against $du^{\otimes2}$ selects
$b^{-2}\Theta(L,L)$ and the squared coarea weight is $nb^{-3}$.
The trace with a $\theta^3$ gain in Products (8) and Vertical
(14) still requires a specified cap decomposition and uniform
error bounds. For the principal radial profile a thickened
version suffices by reproducing in its band with a Schwartz
kernel and weighted Cauchy–Schwarz as in Products. A varying
radial amplitude would require additional bounds. Two derivatives
of a modulated amplitude also leave its second derivative, the
two cross terms and the amplitude times the phase Hessian.
The coordinate and covariant expansions in the drafts differ
by the connection term. The varying contraction, cap commutators,
transfer to actual Codazzi fields and corrected phase errors
remain unestimated in this proposed trace argument. Lemma 1
uses only the already summed L24–L25 observations.

## Comparison boundary

Let $z=dv=q^1-q^0$, $q=q^0$ at the same plane and set
$\mathcal R=\mathcal P(q+z)-\mathcal P(q)-aHz$.
Subtracting the two exact coordinate divergences gives
$F_{av}=-\partial_\alpha\mathcal R^\alpha$. In particular
$\pi_v=-aH^{0\beta}\partial_\beta v=(a/n)T(v)$ and
$\partial_t(\pi_v-\mathcal R^0)
=\partial_i(aH^{i\beta}\partial_\beta v+\mathcal R^i)$.
For a homogeneous compactly supported vertical test $w$, the
divergence of $v aHdw-w(aHdv+\mathcal R)$ is
$-\mathcal R^\alpha\partial_\alpha w$ by symmetry. Its time
component is the negative of the integrand on the left of
Vertical's paired identity after (10). This confirms the sign
and the time correction. That weak pairing does not supply the
strong source bound in the manuscript.

For a linear segment of smooth data at one plane satisfying
the same L27 trace hypothesis, convexity and L27 Lemma 4 give
the needed graph assumptions on each closed half after a fixed
threshold reduction. For increments $z=q_{\theta+\delta}-q_\theta$
the first comparison test left by §6 is
$$
 \sup_{0\le\theta\le1-\delta}
 \|\partial_\alpha\mathcal R^\alpha\|_{L^1_{[-1,1]}L^2_x}
      \stackrel{?}{=}o_{\rm pair}(\delta).                        \tag{A10}
$$
Products asks for vanishing of the accumulated costs. Estimate
(A10), also Vertical (11), suffices even for unequal meshes by summing the lengths
times the supremal error ratio below the mesh size. Taylor's
formula in all four directions bounds $|\partial\mathcal R|$
by $C(|z||\partial z|+|z|^2(|\partial q|+|\partial z|))$.
Thus a falsifiable sufficient input is
$\sup_t(\|z\|_{H^2}+\|\partial_t z\|_2)\le C_{\rm pair}\delta^\beta$
with $\beta>1/2$ by $H^2\subset L^\infty$ and the fixed smooth
bounds. The next test is the order-two difference energy using
L27 (eq:sm-symmetric). Pair-dependent constants are harmless
in that vanishing error, while the coefficient of the initial
increment must be uniform. The graph estimates here require
no differentiability of the solution map. No proof of nonlinear
comparison, all positive real $X_a$ orders, localization,
rough limits or unweighted endpoint mass is claimed in L28.

## Versions checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L28.md) | (L28.1)–(L28.3) and intended application | 4BC0D06CDBAF |
| [Conventions](../notes/notation.md) | Chart, signs and blocks | F19C3033D2F3 |
| [Manuscript](../tex/jacobi.tex) | §§1–6, Lemmas 1–3, tests and comparison | 6EC8BB96984C |
| [Products](L28-01-products.md) | (1)–(8), comparison boundary | F75A41FD0CAD |
| [Vertical](L28-02-vertical.md) | (1)–(14), §7 | BEFE629B3EA9 |
| [L13](../tex/frame.tex) | §1.2, eq:frame-vertical, eq:frame-symbols, Lemma 1 | B24472725A08 |
| [L14](../tex/source.tex) | §1.2, lines 124–142 | 002E316EA05A |
| [L16](../tex/current.tex) | §1.1, Lemma 1, eq:cur-div, eq:cur-speed, eq:cur-codazzi | 726E074326D3 |
| [L19](../tex/propagation.tex) | eq:pr-weights, Lemma 3, eq:pr-after | 38C7D1A39BB5 |
| [L22](../tex/error.tex) | eq:err-signed, lines 377–407 | 8433DCA10741 |
| [L23](../tex/dispersion.tex) | §1, Lemma 2, eq:disp-set, §3.1 | DB6E57711D97 |
| [L24](../tex/transfer.tex) | eq:trf-goal, Lemmas 2–3, §5 | CD946C94DD26 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, Lemmas 1–2, eq:cnt-fields, eq:cnt-finite, eq:cnt-prop | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | §§2–3, eq:hi-gauss, eq:hi-segment | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | §1, eq:sm-solved, eq:sm-symmetric, Lemmas 3–4, §7 | CF0679C22C1B |
| [L27 application](L27-04-result.md) | (3) | BB5F7BAC5AE8 |
| [M0](M0.md) | A and C | BABAB7C2EDEA |

Only the reviewed modules and elementary analysis supply proof
inputs. Earlier leads compared after the independent calculations
are [M0-06](M0-06-result.md) (1), (3), (7), 5B80C7E86235,
[M0-07](M0-07-forcing.md) (F3), 08701EE1F897,
[M0-08](M0-08-audit.md) (1)–(4), 90B65BC4559E,
[M0-09](M0-09-result.md) (1)–(4), 7400816B4E6F, and
[L9-02](L9-02-comparison.md) (4)–(6), 1EE5B2996E5D.
