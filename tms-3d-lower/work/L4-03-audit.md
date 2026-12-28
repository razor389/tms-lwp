# L4-03 · Independent review of the comparison operators

24 December 2026 · [Card](L4.md) · [Fixed time](L4-01-fixed.md)
· [Wave error](L4-02-error.md) · [Synthesis](L4-04-result.md)

## Verdicts and scope

| Assertion | Verdict under the inputs below |
|---|---|
| (L4.1) and the general paired bound of (L4.2) | Supported, including the extra independent height variable for one column. |
| Smooth comparison in (L4.2) | Supported. The radial argument works at Taylor order 13, hence also at 18. Without the radial gain, order 19 works. |
| $\tau^{18}P_M^3\lesssim\Delta+\tau$ | False even on exact graphs at $\gamma=2/3$. See (R5)–(R8). This is a test of the proposed majorant. |
| Sharp annular profile in that comparison, or the same sharp restriction on both incoming columns in trace inversion | False. The two edges are tested in (R9). The sharp projection on the given data is allowed. |
| All three bounds in (L4.3), (B8)–(B9) and (10) | Supported, with the full spatial gradient on the complement down to zero frequency. |
| (B10) | Supported for an already given smooth scalar wave with the stated energy continuity, forcing and band data. Retain $e^{C\mathcal I(I)}$. |

I derived the local absorption, the order 19 repair, a packet test
and the data and wave identities from the card and L0–L3 before
reading the three L4 proofs. I then checked their radial improvement,
both sharp tests and the extra energy comparison. No estimate from
M0, an external paper or a different graph gauge enters this review.

Use the physical slices and the affine chart $y=C_pX$, renamed
$(t,x)$, with $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$.
On a given smooth exact minimal graph let $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$, $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
For each closed $I\subseteq J$, $d_I=|I|>0$, dyadic
$\lambda\ge2$, $1\le M=2^k\le\lambda$, set $a=\mathsf S_kF$,
$v=da$, $h=F-a$ and
$$
 A=\Lambda_k=\sum_l\min(M,\mu_l)\|P_lq(t)\|_\infty,\quad
 \mathcal J=\int_I A^2/M\,dt,\quad D=\sqrt{Md_I\mathcal J},\quad
 \Delta=D+D^2,\quad P_M=1+Md_I,\quad m_*=\lambda/P_M .
$$
Assume $MP_M\le C_0\lambda$ and $D,(\lambda/M)\mathcal J\le\eta_0$.
Use one interior $t_*$ with $d_I A(t_*)^2\le2M\mathcal J$.
Every trace time and both signs are allowed with this same anchor,
including inward limits at the faces. Constants and smallness
thresholds may depend on the plane bounds, fixed profiles, cutoffs,
annuli, derivative orders and $C_0$. The uniform bounds are
independent of the higher graph norms, truncations, scales, interval
and $\gamma$ in this range. The aperture
$\min(1,(\lambda d_I)^{-1/2})$ gives transverse radius
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim_{C_0}M^{-1}$.
All operators use the full annulus, $dt,dx$, positive component
norms and unitary Fourier normalization with
$d\xi=\rho^2d\rho\,d\omega$. There is no sum over time intervals.

## Fixed time and the order of adjoints

For $\epsilon=\pm1$ write $(U,C)=\epsilon\lambda
(\mathcal U,\mathcal C)(t,x,\epsilon\xi/\lambda)$ and $\Phi=U+hC$.
With $\tau$ from (F1), $M\|h\|_\infty+\|\partial_xh\|_\infty\le\tau
\lesssim EM^{-\delta}$ by (J5). Write $\langle\,\cdot\,\rangle$
for the average at $x_s=y+s(x-y)$. Introduce independent $w,j$
as in (F4) and put
$$
 B_c=\langle\partial_xU-\xi\rangle+
      \tau w\langle M^{-1}\partial_x C\rangle+j C(x,\xi).
$$
At $w=Mh(y)/\tau$ (zero if $\tau=0$) and
$j=J_h=\langle\partial_xh\rangle$, denote the result by $B_h$.
The phase difference is $(x-y)\cdot(\xi+B_h)$, since the two
parts of the correction difference meet at $h(y)C(x,\xi)$.
For the card seminorm with $m_*\partial_\xi$ replacing
$M\partial_\xi$, L3-04 (10) gives
$$
 [\partial_\xi B_c]_{15,*}+[B_c/\lambda]_{15,*}
       \lesssim\Delta+\tau+|j| .                               \tag{R1}
$$
The first frequency derivative gives $\epsilon^2=1$. Further
ones cost $P_M^{-1}\partial_\eta$ at the label. The middle term requires
16 orders on $\partial_\xi C$. The second seminorm follows by
Euler homogeneity. A $j$ derivative costs a bounded symbol and
higher $j$ derivatives vanish. The star bounds include the ordinary
ones by $M/m_*\le C_0$. For pure spatial derivatives of the
degree-zero matrix the bound extends to every $\xi\ne0$.
The displacement vanishes continuously at zero and its frequency
Lipschitz bound is below $1/4$ on the small parameter ball by
integrating on segments, splitting at zero. Contraction gives the
inverse. The determinant is positive by homotopy. Thus (F5) and
L4-04 (4) have the **forward** Jacobian in the difference amplitude.

On a cube of side $M^{-1}$ with $W=(1+|\xi|^2/\lambda^2)^{-2}$,
the restricted operator $S$ with amplitude $\sqrt W$ has squared
Hilbert–Schmidt norm $(\lambda/M)^3/(8\pi)$ since
$4\pi\int_0^\infty r^2(1+r^2)^{-2}dr=\pi^2$. This finite starting
bound is essential. A separated product $f(x)g(y)m(\xi)$ against
$W$ costs at most $\|f\|_\infty\|g\|_\infty\|m\|_\infty\|S\|^2$.
Such costs add over absolutely convergent integrals and multiply
under products of amplitudes. For each averaged coarse matrix
expand at $x_s$ on the enlarged rescaled cube. Four integrations
in a largest Fourier coordinate give $(1+|n|)^{-4}$, summable
in three dimensions uniformly in $\xi\ne0$. Each mode splits at
the endpoints. The $h(y)$ term uses at most five scaled spatial
derivatives of $\partial_\xi C$. The Fourier integral for $J_h$
has the same endpoint splitting with total mass at most $\tau$.
Consequently both $\partial_\xi B_h$ and $B_h/|\xi|$ have cost
$O(\Delta+\tau)$ entrywise.

The determinant minus one and the displacement
$(2\xi\cdot B_h+|B_h|^2)/(\lambda^2+|\xi|^2)$ each have cost
at most $1/10$ for small inputs. In $W(\xi+B_h)/W(\xi)$ the
power series coefficients are $(-1)^l(l+1)$, so cancellation
of constants leaves cost at most
$(11/10)(9/10)^{-2}-1=29/81$. By Plancherel,
$$
 \|S\|^2\le1+(29/81)\|S\|^2 .
$$
Thus (F8) follows, including restriction to any fixed enlarged
annulus by the bounded multiplier $\mathbf1_{\rm ann}/\sqrt W$.

For cubes indexed by $i,l$, the far phase derivative normalized
as in (F9) is $1+O(\Delta+(1+\tau)/|i-l|)$ before substituting
the two height variables. The coarse difference uses the segment
and the endpoint corrections carry the prefactor $\tau/|i-l|$.
Five integrations in $M e\cdot\partial_\xi$ differentiate its
reciprocal at most five times. Ten more derivatives in the eight
box variables fit the total order 15 in (F2), (F9) and the
amplitude. Use no integrations in frequency on nearby cubes.
After substitution each Fourier mode costs at most
$$
 C[A_0]_{15}(1+|i-l|)^{-5}(1+|n|)^{-10},
      \qquad n\in\mathbb Z^8 .                                \tag{R2}
$$
Only the amplitude after integration by parts is expanded.
The local annular operators handle the exponential and its
adjoint. Sum modes absolutely, then use discrete Schur on the
disjoint cube $L^2$ norms. Exhaust outputs for compact input and
extend by density. For a single column first compress the output
to finitely many cubes. Its product with its adjoint uses amplitude
$\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$ of cost
$O([\sigma]_{15}^2)$. Exhaustion proves the global bound without
assuming it to form that product.

## The remainder and the first failed power

For $G$ smooth on a fixed compact annulus expand
$G(\xi/\lambda)-G((\xi+B_c)/\lambda)\det(I_3+\partial_\xi B_c)$
in $j$ through degree $r-1$. The support stays in a fixed
enlargement. The constant has seminorm $O_G(\Delta+\tau)$
by the mean value formula. Positive powers of $J_h$ cost
$O_G(\tau^l)$ at degree $l$ by (F7) in each factor, with
independent modulations at the two endpoints. Norms are taken
on all spatial outputs. The profile derivative counts for
these two steps are 16 and $15+r-1$.

At $R_1=|x-y|>0$, $e=(x-y)/R_1$, $D_*=m_*e\cdot\partial_\xi$,
the normalized phase derivative is
$v_*=e\cdot(I_3+\partial_\xi B_h)e\ge1/2$.
By (R1), $D_*^l$ for $0\le l\le5$ costs $O(1)$ on its reciprocal,
and $O_G(\tau^r)$ on the remainder, including derivatives of the
determinant and of the arguments in $G$. The substituted parameters
are independent of frequency. With the absolute volume estimate
for $m_*R_1\le1$ this yields (F12),
$$
 C_G\tau^r\lambda^3(1+m_*R_1)^{-5}
 \quad\Longrightarrow\quad C_G\tau^r P_M^3 .                    \tag{R3}
$$
The first unsupported inference at order 18 is to bound the last
quantity by $C_G(\Delta+\tau)$. Factoring out $\tau$ leaves
$M^{3-17\delta}$, which grows at the lower endpoint. The older
cost $\tau^8(\lambda/M)^3$ fails already with $M=1$, fixed nonzero
launch tail and $d_I=\lambda^{-2}$ as in L4-04 before (11).
Order 19 in (R3) suffices since $P_M\le2M$ and $18\delta\ge3$.

For the stronger repair in (F13) and L4-04 (6)–(7), let
$\mathscr R=\xi\cdot\partial_\xi$. The operator
$\mathscr L a_0=-D_*(a_0/(\mathrm i v_*))$ satisfies
$\mathscr R\mathscr L^5=\mathscr L^5(\mathscr R-5)$ because
$\mathscr R v_*=0$. On the original remainder $\mathscr R$ replaces
$G$ by its Euler derivative, including under $j$ differentiation.
Thus two radial derivatives after the five integrations cost at
most $r+7$ derivatives of $G$. At $\xi=\lambda\rho_0\omega$,
$s=e\cdot\omega$, the phase is $\lambda\rho_0 R_1 f(\omega)$
with $f=e\cdot(\omega+B_h(\omega))$. We have
$\partial_s f\ge1/2$ on $|s|\le1/2$ and $|f|\ge1/4$ off it.
With $d\omega=ds\,d\varphi$ the integral of
$(1+\lambda R_1|f|)^{-2}$ costs $O((1+\lambda R_1)^{-1})$.
The radial density $\rho_0^2$ and its derivatives are bounded on
the support. Hence the Schur integral in either variable costs
$$
 C_G\tau^r\lambda^2\int_0^\infty R_1(1+m_*R_1)^{-5}dR_1
 \lesssim_G \tau^r P_M^2
 \lesssim_{G,r} \tau E^{r-1}M^{2-(r-1)\delta}.                 \tag{R4}
$$
This includes the diagonal by volume, $M=1$ and $\tau=0$.
The exponent is at most $-5/6$ at $r=18$ and zero at worst
at $r=13$. The total profile orders needed are respectively
32 and 27, or 33 for order 19 in (R3).

## Exact test of the scalar cost in (R3)

The graph hypotheses themselves do not restore the missing power.
Fix any admissible plane, $\gamma=2/3$, $I=J=[0,1]$, $M\to\infty$
dyadic, $\lambda=c_1 M^2$ with fixed dyadic $c_1\ge\max(1,2/C_0)$.
Choose a nonzero real smooth bump $\chi_1$ supported in
$|\zeta-(4,0,0)|<1/8$. With $\varsigma>0$ fixed small and
$R_M=\exp(16M)$ prescribe
$$
 \begin{aligned}
 \mathfrak f_M(\zeta)&=\chi_1(\zeta)\exp(\mathrm i R_M\zeta_1^2),\\
 \widehat F(0,\xi)&=\varsigma M^{-7/2-\gamma}
       \big(\mathfrak f_M(\xi/M)+\overline{\mathfrak f_M(-\xi/M)}\big),\qquad
 \partial_t F(0)=0 .                                           \tag{R5}
 \end{aligned}
$$
These are real Schwartz data. The supports are disjoint and miss $\mathsf S_k$,
so $\|q(0)\|_{H^{1+\gamma}}\simeq\varsigma$,
$\|q(0)\|_2\simeq\varsigma M^{-1-\gamma}$ and
$\tau(0)\simeq\varsigma M^{-\delta}$. Oscillation gives
$\|q(0)\|_\infty\lesssim\varsigma M^{-\delta}R_M^{-1/2}$.
Indeed, after rescaling, split the first frequency coordinate
within $R_M^{-1/2}$ of the stationary point of the quadratic
plus linear phase, then integrate once by parts outside. The
boundary and differentiated reciprocal each cost $O(R_M^{-1/2})$.
The differentiated bump has uniformly bounded integral and the
other two coordinates have bounded support.

Here is the needed extension in time of the degree expansion
in L0-02 (E15). Its short lifespan alone would be insufficient.
Use the solved slope system of L0-04 (2)–(3). The constant
propagator $S_0(t)$ is unitary on $L^2$ by symmetry. At support
$|\xi|\le5Mj$ it has $L^\infty$ norm at most
$C(1+Mj|t|)^4$. To see this, insert a smooth cutoff on twice
that ball and rescale. In the rescaled variable $\zeta$, set
$Z=\mathrm i Mjt\sum_i\mathsf A^i(0)\zeta_i$. The identity
$\partial e^Z=\int_0^1 e^{(1-s)Z}(\partial Z)e^{sZ}ds$
and unitarity bound derivatives of order $l\le4$ by
$C_l(Mj|t|)^l$. Fourier inversion and four integrations
in a largest coordinate give an integrable kernel bound.

Set $r_\infty=\exp(-5M)$, $r_2=C\varsigma M^{-1-\gamma}$.
For all large $M$, the degree-one solution has supremum at most
$r_\infty$ and $L^2$ norm at most $r_2$ on $[0,1]$. Write $q^{(j)}$
for the degree $j$ term obtained by iterating Duhamel with zero
initial value for $j\ge2$. For a fixed large constant $C_*$,
$$
 \operatorname{supp}\widehat q^{(j)}\subset\{|\xi|\le5Mj\},
 \qquad
 \max_{p'\in\{2,\infty\}}\frac{\|q^{(j)}(t)\|_{p'}}{r_{p'}}
 \le j^{-2}(C_*r_\infty e^{Mt})^{j-1}.                         \tag{R6}
$$
Indeed the expansion of the rational coefficients has total
degree-$m$ product cost $C^m$ with one spatial derivative as in
(E15). Frequencies add. In each product with positive degrees
$j_1+\cdots+j_m=j$, $m\ge2$, Bernstein costs $CMj$ for that
derivative. Use all suprema or one $L^2$ factor. After division
by $r_{p'}$ the inductive product has factor
$r_\infty^{m-1}(C_*r_\infty)^{j-m} e^{M(j-m)s}\prod_i j_i^{-2}$.
Uniformly in $m,j$,
$$
 Mj\int_0^t (1+Mj(t-s))^4 e^{M(j-m)s}\,ds
 \le C e^{M(j-1)t}.                                             \tag{R7}
$$
Replace $j-m$ by $j-1$ and use $(j-1)/j\ge1/2$ in the rescaled
integral. The sum of the products of inverse squares is bounded by
$C^{m-1}j^{-2}$ by splitting the two-factor convolution at $j/2$
and iterating. Thus the ratio to (R6) is bounded by
$\sum_{m\ge2}C_2^m C_*^{1-m}\le1$ for large fixed $C_*$.

Since $C_*r_\infty e^M\to0$, the support and (R6) give convergence in
$C([0,1],H^s)$ at every fixed order and $E\lesssim\varsigma$.
Absolute convergence recovers the rational system and then
smoothness in time. The spatial rows recover $q=dF$ by integrating
the time component from (R5). Hence the graph is exact with
$Q(p+C_p^Tq)\ge Q_p/2$. For each degree use the uniform $L^1$
kernels of $P_l$. Below $M$ the weights sum to $O(M)$ and above
$M$ at most $C(1+\log j)$ blocks meet its support. Consequently
$$
 A\lesssim Mr_\infty,\quad D\lesssim Mr_\infty,\quad
 (\lambda/M)\mathcal J\lesssim c_1M^2r_\infty^2,\qquad
 \tau(0)^{18} P_M^3\simeq\varsigma^{18},\qquad
 \Delta+\tau(0)\longrightarrow0 .                              \tag{R8}
$$
An interior anchor exists by averaging, and zero is an allowed trace.
Thus the scalar shortcut fails within the card class. This example
does not give a lower bound on the operator remainder.

## Sharp input at the band edges

Both (F14)–(F15) and L4-04 (11) pass the exact graph test.
In the latter take $p=(0,A_1,0,0)$, possible whenever the plane
family is nonempty. At zero $v_{\rm sp}=(\alpha/2,0,0)$ at the
origin, $\ell_{\rm sp}=(l,0,0)$ with $l=A_1/\sqrt{1+A_1^2}$,
and $\partial_1h(0)=8\alpha$. Thus for either sign the launch
map $\kappa$ has derivative
$$
 D\kappa(0)=\operatorname{diag}(1+\nu,1,1),\qquad
 \nu=\frac{8\alpha(l+\alpha/2)}{1+l\alpha+\alpha^2/4}>0 .
$$
The initial supports lie below 9, so (E15) with fixed support
parameter 8 suffices for exactness and the timelike margin.
The two time budgets hold for $d_I=\lambda^{-2}$, and zero is
an anchor by continuity at fixed $\alpha$. Here $P=\Pi_1$ and
$L_0 w=w\circ\kappa$ give the paired operator $L_0 P L_0^*$.
For a unit bump at spatial scale $\lambda^{-1/2}$ modulated at
$\lambda\zeta_o$ on the positive first axis, write
$\zeta_i=\zeta_o/(1+\nu)$. The output of $L_0^*$ is composition
with $\kappa^{-1}$ times its Jacobian. On its support the phase
gradient divided by $\lambda$ differs from $\zeta_i$ by
$O_\alpha(\lambda^{-1/2})$ and the bump derivative has the
same scaled cost in $L^2$. Hence
$$
 \|(\lambda^{-1}D_x-\zeta_i)L_0^* w_\lambda\|_2+
 \|(\lambda^{-1}D_x-\zeta_o)w_\lambda\|_2
       \lesssim_\alpha\lambda^{-1/2}.                           \tag{R9}
$$
At the inner edge choose $|\zeta_i|<b_0<|\zeta_o|<b_1$.
Plancherel gives $\|P L_0^*P w_\lambda\|_2=o_\alpha(1)$ and
$\|P w_\lambda\|_2\to1$. The compressed paired operator loses
coercivity. The projected adjoint on $(P w_\lambda,0)$ has norm
$\sqrt2\|P L_0^*P w_\lambda\|_2$ with sharp input in both columns.
A uniformly bounded right inverse would bound this from below.
At the outer edge take $b_0<|\zeta_i|<b_1<|\zeta_o|$.
The paired quadratic form on $w_\lambda$ is then at least
$1-O(\alpha)-o_\alpha(1)$ by the near-identity Jacobian, while
the flat projection tends to zero. Send $\lambda$ to infinity
first, then $\alpha$ to zero. In the simultaneous version (F15)
the width $K_0^{3/4}$ is $o(K_0)$ and the quadratic phase cost
$\lambda\beta K_0^{-3/2}=K_0^{-1/2}$ also vanishes.
These failures concern sharp input. A bounded input restriction
after a smooth cutoff still gives bounded single-column norm.

## Signed forcing and initialization

Set $K=A(t_*)+M\mathcal J$, $R=A+K$ and use
$\eta=\epsilon\xi/\lambda$, $Y=d\mathcal U$, $V=H_vY$,
$S=(\mathbf D^v)^2\mathcal U$, $\mathcal C=(\ell+v)(V)$
at this label. At a unit label $V=L'_v$, $b_v^{-1}=-T_v(u)$
and $b_vV=T_v+N_v$. The future root retains $\beta_v$ and $n_v$.
For $\mathcal F=\mathcal U+h\mathcal C$ the exponential contributes
$\mathrm i\epsilon\square_{\mathbf g}\mathcal F
-\lambda H_q(d\mathcal F,d\mathcal F)$ after division by $\lambda$.
Removing the **spacelike** normal component $-a_qVh$ from the
coarse null tangent yields the signed term $-a_q^2(Vh)^2$.
The remaining two terms come from $h\,d\mathcal C$.
In the scalar trace the coarse Hessian correction and
$\mathcal C\partial^2 h$ combine to
$\mathcal C H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$.
The exact density is $\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
Only the exact graph has been used for harmonicity.

For (B2), the two high differentiated inputs cost
$E^2M^{5/2-\gamma-\delta}=E^2M^{2-2\delta}$ by $L^2,L^3$
and the $L^6$ output kernel. The pure second time derivative of
$\mathcal C$ cannot be bounded by $CMR$ in general, by L3-04
(11)–(12). Its extra cost after multiplication by $h$ is
$CE^2M^{-2\delta}A$. Place $H_q,a_q,h,dh$ outside the operators.
The remaining factors have the order 15 bounds (B3) by L3-04
(7), (10). The resulting cost for either sign is
$$
 C_\vartheta\left(\lambda AR/M^2+K+AR/M+E^2M^{-2\delta}A\right).
                                                                    \tag{R10}
$$
Here $A\le R$, $R/M\lesssim1$. Integrate using $\int A\le D$,
$d_I K\le\sqrt2D+D^2$ and $\int AR\lesssim M\mathcal J$.
This proves (B7), including any number of separate peaks of $A$
on the same interval. Restriction to spatial balls followed by
exhaustion gives strong measurability. For fixed smooth parameters
uncontracted second derivatives additionally use $\partial^2 F$
in $L^\infty$, sufficient for trace continuity. This higher norm
does not occur in (R10).

The column of $(\lambda\psi,\mathrm i\partial_t\psi,\partial_x\psi)$
with exponential and cutoff removed is
$(1,-\partial_t\Phi/\lambda,\mathrm i\partial_x\Phi/\lambda)^T$.
The derivative $d\Phi/\lambda=\epsilon(Y+\mathcal C\,dh+h\,d\mathcal C)$
gives replacement cost $C(E+\Delta+A/M+AR/M^2)\lesssim E+\Delta$
by (L4.1), retaining the actual exponential even at launch.
For $\zeta=\xi/\lambda$ the replacement column is
$(1,\epsilon|\zeta|,\mathrm i\zeta)^T$. Equal signs pair by the
input direct sum. Only after smooth comparison do the odd terms
cancel, giving exactly $\mathcal M$ of (8), including the spatial
factor $2\mathrm i\zeta\vartheta^2$ in column one.

At each $s\in I$ on the two-row band space set
$G_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2$ and
$D_0=\operatorname{diag}(1,|D_x|/\lambda)$. With
$\kappa=C_\vartheta(E+\Delta)\le\min(1,b_0)^2$,
$$
 D_0^2\le G_s\le3D_0^2,\qquad \|D_0^{-2}G_s-2I_2\|\le1.
$$
Self-adjoint coercivity gives surjectivity there. The second
bound implies $\|G_s^{-1}d_0\|\le\|D_0^{-2}d_0\|$ without
commutation. For $d_0=(\lambda w_0,\mathrm i w_1)$ in that space
and $f_s=\mathcal A_s^*\Pi_2 G_s^{-1}d_0$, the squared norm is
$\langle d_0,G_s^{-1}d_0\rangle$, between one third and one times
$\|D_0^{-1}d_0\|_2^2$. The datum norm is equivalent to
$\|(\partial_x w_0,w_1)\|_2$ by the band limits.
The projection commutes with $\partial_x$ so all five rows match
on the band. The full error equals
$$
 (1-\Pi_5)(\mathcal B_s\mathcal A_s^*-\mathcal M(D_x/\lambda))
                  \Pi_2 G_s^{-1}d_0 .                            \tag{R11}
$$
This proves the complement estimate including low output,
without differentiating a two-row error of unknown support.
For real physical data the conjugate reflection exchanging signs
fixes the minimum norm inverse, since on the two rows it acts
by $(d_1,d_2)\mapsto(\overline d_1,-\overline d_2)$.

For an affine graph the inverse on the band is
$\tfrac12 e^{\mathrm i\epsilon(s-t_*)|\xi|}
(\lambda\widehat w_0+\mathrm i\epsilon\lambda\widehat w_1/|\xi|)$
and vanishes outside. Both errors vanish. In the parallel model
$F=f(z)$, $z=x\cdot\omega_0-t$, one has
$\mathbf g_{f'dz}(m^{-1}dz,\cdot)=(1+f'\ell(m^{-1}dz))dz$.
The corrected phase in that direction depends only on $z$, so
both signed defects vanish. Its transverse volume is infinite,
and this check supplies no global Sobolev example.

For (B10), $G=d(w-\psi_{f_s})\in C(I,L^2_x)$ is closed with
divergence the forcing difference. Apply (C1)–(C5) to each real
part and imaginary part on either side of $s$. The face integral
is $\int S_G(T,e_0)d\mu_g=\int\varrho_q\mathfrak j^0dx$.
L0 controls the full $\mathbf D e_0$ by $CB^2$ while the contraction
uses its symmetric part. This gives (B10) with the stated
exponential. It supplies no independent estimate of $\mathcal I$.

## Remaining boundary and versions

I found no unsupported step in the smooth assertions as stated.
The middle-strip argument in (R4) uses a common time. For
$t\ne s$ the size of
$\{\omega:|\widetilde u(t,x,\omega)-\widetilde u(s,y,\omega)|\le a_0\}$
at $a_0\ge\lambda^{-1}$ remains a separate question, especially
at tangency. No dispersive, bootstrap or Cauchy assertion was used
or reviewed here.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L4.md) | A–B | 26B8928326BA |
| [Graph conventions](../notes/notation.md) | Plane chart, signs, spatial blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Frames, graph, optical functions | CC6E497A2751 |
| [Slope system](L0-02-energy.md) | (E3), (E15) and its proof | 69B891CCC577 |
| [Frame](L0-04-result.md) | (1)–(3), (6) | D3AA92EC7352 |
| [Current](L1-01-current.md) | (C1)–(C5) | 5E965E162F25 |
| [Cutoff](L3-01-jets.md) | (J3)–(J5), (J13) | 382B28970234 |
| [Orientation](L3-02-rays.md) | (R3), (R10)–(R11), (R14)–(R17) | FE54294C0B8B |
| [Smaller coefficient](L3-04-result.md) | (1), (4)–(12) | 47582C77F0D3 |
| [Fixed time](L4-01-fixed.md) | (F1)–(F15), limits and scope | 31792F0B0479 |
| [Forcing and data](L4-02-error.md) | (B1)–(B10), check on (B5) | 340891FE77CE |
| [Synthesis](L4-04-result.md) | (1)–(11), boundary | 490EEDC2A1A4 |
