# L40-03a · Fresh audit of higher comparison sharpness

26 December 2026 · [Question](L40.md) · [Fixed variation](L40-02-sharp.md)
· [Focused variation](L40-02b-focus.md)

**Verdicts.** L40-02 (1)–(4), the source test and both trace
requirements are supported. L40-02b has an incorrect time row
in its first chart and hence an incorrect physical velocity
in (7). With the explicit correction below, the focusing
obstruction (6), its compact realization (8) and its zero-data
source version are supported. These are tests on actual smooth
graphs. They leave (L40.1) undecided.

Fix finite $A>r=7/4$, $M>0$, $0<q_0\le1$, the common physical
interval $J$ of L40 and any one $0<|\tau_*|\le R/2$, $R\le1$.
All lower constants may depend on these fixed parameters and
on the small fixed tilt and amplitude. A positive margin above
one is impossible for decaying slopes. At $M=0$ there is no
slope variation. Sobolev norms use positive components and
Lebesgue measure on the original slices. Each lower bound
uses a single spatial block at a single time and therefore
also applies with separate block suprema in $X_b$.

## 1. First failed identity and repair

For $p=(0,c,0,0)$, $d_p=\sqrt{1+c^2}$,
$D_p=\operatorname{diag}(d_p,1,1)$, the chart in L40-02b §1
would give $(C_p^Tm C_p)_{00}=-d_p^{-2}$, whereas
$(m+p\otimes p)_{00}=-1$. Already on the plane the metric
in those coordinates has time entry $-d_p^2$. The unit-speed
sine evolution would have a nonzero residual independent of
the carrier amplitude. This breaks the approximation in (4)
and the interpretation of (7) as data for its physical graph.

By L29 eq:cmp-chart use $n_p=\sqrt{Q_p}/\det D_p=1$ and
$\beta_p=0$. The complete substitutions are
$$
 (t,x)=(\tau,D_pz),\qquad t_*=\tau_*,\qquad
 \phi_1^h(z)=\eta(z)\big(q_{\rm t}(0,D_pz)+h g_K(D_pz)\big).
$$
Use this $t_*$ in the Fourier velocity and in (2). Keep
$\ell=(0,c/d_p,0,0)$, $\lambda=2^j/d_p$ and the full
height in (7). Then $dx=d_p\,dz$,
$\partial_{z_1}=d_p\partial_1$, $P=p+C_p^Tq$,
$\mathbf g=m+\ell\otimes q+q\otimes\ell+q\otimes q$ and
$dV_{\mathbf g}=(a_0/a_q)\,dt\,dx=\sqrt Q\,d\tau\,dz$.
For $H=\mathbf g^{-1}$ the exact graph still has
$T=-nHdt$, $n=(-H^{00})^{-1/2}$ and shift $n^2H^{0i}$.
All coefficients, density and inverse lapse are uniformly
bounded on the L27 small ball by inversion. No small shift
is deleted from the equation.

## 2. Fixed velocity direction

For L40-02 the physical tangent $\partial_\tau+v\partial_{z_1}$
to $u_h=z_1-v\tau$ has squared length $v^2+(h+cv)^2-1$.
The positive root has $v'(0)=-c/(1+c^2)$. With $S=f'(u_h)$,
$D=v+(h+cv)(c+S)>0$, $E=1+(c+S)^2$, the longitudinal metric
in $(\tau,u_h)$ has entries $(0,D,D,E)$ in row order.
Consequently $Q=D^2$, $n=D/\sqrt E$, the physical shift is
$(h-vS)(c+S)\mathbf e_1/E$ and $dV_{\mathbf g}=D\,d\tau\,dz$.
The future $L'=Hdu_h$ has time component $1/D$ and
$b^{-1}=-T(u_h)=n/D$. Thus $L=bL'=T+N$ and
$\Theta=D^{-1}f''du_h\otimes du_h$ has zero trace.

Use the two launches of L40-02 (1). The gradient on the
velocity support has length at least $3c/4$, both velocities
are at most $c/4$ there, and both vanish where the tilt is
cut off. Hence $Q(G)\ge1$. Fourier translation bounds each
slope at order $b\ge0$ by $C_b(c+|h|+d\lambda^b)$.
Take $\epsilon\lambda^{-A}\le d\le\epsilon\lambda^{-r}$,
$\lambda=2^j$. Fix $c,\epsilon$ small for the prescribed
lower bound on the timelike margin and upper bounds in L27,
L29 at plane zero and L35. In the bounded higher example
they can meet any positive higher cap.

L27 gives smooth solutions identified on $J$ by L35 uniqueness.
L30 Lemma 1 applies to the smooth matched solution and model
from $B_3$ through $B_2$ in either direction. Outside $B_2$
the projection error on $B_1$ is $O_m(\lambda^{-m})$ for
every $m$ by the $L^1,L^2$ tails beyond distance one of the
rescaled Schwartz kernel, using the bounded model slopes and
global $L^2$ bounds. The symbol is one at both carrier signs
and zero at zero. Averaging the squared cosine also yields
$\|G\|_{H^A}\gtrsim d\lambda^A$ at launch.

Put $h=\lambda^{-1}$. The absolute phase displacement tends
to $c|\tau_*|/(1+c^2)\in(0,\pi)$, so the matched slope
difference in the projected spatial component costs at least
$c_*d$ by averaging. L29 eq:cmp-energy charges only
$O(|h|d)$ for the unmatched velocity. Consequently
$$
 D_*=(h\eta,0),\qquad M_A\asymp d\lambda^A,\qquad
 |h|^{-\beta}\|P_j\partial_{z_1}W(\tau_*)\|_2\,\lambda^b
       \gtrsim d\lambda^{b+\beta}.
$$
At $\beta=1,b=A-1$ this excludes every $o(M_A)$ replacement
at infinity, and the linear size at any fixed lower order
$A'<A$, taking $d=\epsilon\lambda^{-r}$. At
$d=\epsilon\lambda^{-A}$ it excludes every $b>A-1$ and
every positive logarithmic gain at $A-1$ even with bounded
higher data. The same spatial derivative implies the height
lower bounds one order higher by the annular upper bound
on differentiation.

At zero the isolated velocity perturbation of L40-02 §3
costs $\asymp\epsilon\lambda^{-1}$ in $H^{A-1}$ while the
second term is $O(\epsilon\lambda^{3/4-A})$. The common
cutoff tilt covers the velocity at $q_0=1$. This proves the
first input order necessary. Separately, the stationary
initial trace test with height $\rho^{3/2}g(\rho z)$,
$0\ne g\in C_c^\infty$, velocity zero and comparison to
zero, has slope $O(\rho)$ at every fixed nonnegative order
as $\rho\downarrow0$. Its initial height ball tends in norm
to $\|g\|_2$. Thus a low height term is needed.

## 3. Smooth linearization and actual increments

Fix every profile and frequency before sending $h\to0$.
For the slope increment $w_h$ in either chart L29
eq:cmp-solved gives, at integer $k\ge0$,
$$
 \left|\frac{d}{dt}\sum_{|\alpha|\le k}
   \int (\partial_x^\alpha w_h)^T\mathsf S(q)
                  \partial_x^\alpha w_h\,dx\right|
 \le C_k\|w_h\|_{H^k}^2 .
$$
Here $C_k$ may depend on the profiles and frequencies.
Indeed L27 controls $H^{k+4}$ uniformly for small $|h|$ at
fixed frequencies. This controls spatial derivatives through
$k$ of the zero order matrix, through $k+1$ of the leading
matrices and $\partial_t\mathsf S$ in supremum. Symmetry
removes the extra spatial derivative. Thus $w_h=O_k(|h|)$
in $C H^k$, also with one time derivative by increasing the
spatial order. The smooth quadratic remainder of L29
eq:cmp-source divided by $h$ costs $O_k(|h|)$ in $L^1H^k$
by the product rule at higher orders. For two quotients the
fixed linearized system has just this source difference
divided by $a_q H^{00}$ in its time row. The forced energy
above with the additional source pairing gives convergence
of their derivatives in every $C H^k$ since the initial
quotients converge. Time integration fixes the zero initial
height. This proves the asserted smooth variation with
$L_q V=0$ without differentiating an estimate on rough data.

For the matched family the spatial derivative of the
variation on $B_2$ is $-v'(0)\tau f''(u_0)$ in component one.
L29 divided by $|h|$ bounds the global slope error by $O(d)$
and both slope quotients by $O(1)$ in $L^2$. The model
derivative is uniformly bounded since $d\lambda\lesssim1$.
The same kernel tails and averaging prove L40-02 (4), with
lower bound $c_*d\lambda$.

## 4. Focused variation and the signed residual

With §1 corrected, take the radial $g_K$ of L40-02b §1.
Its two real wave signs combine to give $\sin^2(t_*\rho)$
in the value of $V_0=\sin(t|D_x|)g_K/|D_x|$ at $(t_*,0)$.
In one shell the cap loss follows from
$\int_{\rm cap}\rho^{-3}\,d\xi\lesssim\theta^2$ for aperture
$\theta$. Summing by Cauchy–Schwarz over $O(\theta^{-2})$
caps spends this gain. On disjoint shells,
$$
 \|g_K\|_{\mathcal B}^2\lesssim S_K^{-1}
             \sum_{k=k_0}^K k^{-2}k=1,\qquad
 V_0(t_*,0)\gtrsim S_K^{-1/2}\sum_{k=k_0}^K k^{-1}
                  =\sqrt{S_K}.
$$
Here $\mathcal B$ is (1) and $S_K=\sum_{k=k_0}^K k^{-1}$.
After rescaling, the oscillatory part of the radial integral
is $O((2^k|t_*|)^{-1})$ by one integration by parts against
$\chi_0(s)/s$. This works at either time sign. Choose the
unit $L^2$ profile $\psi_K$ inside $B_{1/4}$ by continuity
where the lower bound still holds with half the constant.

Take (2) at that face with $d=\epsilon\lambda^{-r}$. For
any fixed finite list of integer derivative orders the leading
profile has norm one and each differentiated profile error
has at least one inverse power of $\lambda$ for fixed $K$.
L27 from $t_*$ and again from zero, with fixed smallness
reserve at $r$, gives (3) by interpolation. In particular
$\|\partial q\|_{L^\infty_t L^2_x}\lesssim d\lambda$ by the
solved equation and $\|q\|_\infty\lesssim d\lambda^{3/2}$
by splitting at $\lambda$ between orders zero and two.
The constants are uniform once the starting $j$ is allowed
to depend on $K$. L27 supplies the mass bound on each half.

For an independent sign check use harmonicity
$\partial_\alpha((a_0/a_q)H^{\alpha\beta})=0$. By translation
of the exact flux $L_q q_i=0$. Hence $B=(c/d_p)q_1$ satisfies
$L_qB=0$. The exact product identity is
$$
 L_q((1+B)V_0)=(1+B)a_q(H-m^{-1}):\partial^2 V_0
                   +2H(d[(1+B)a_q],dV_0).
$$
Indeed $\partial_\alpha(a_q H^{\alpha\beta})
=2H^{\alpha\beta}\partial_\alpha a_q$. Also
$Q(P)/Q_p=1+2B+Q_p^{-1}m^{-1}(C_p^Tq,C_p^Tq)$, so
$d[(1+B)a_q]=O(|q||\partial q|)$. This checks the plus
sign in the approximation and avoids a second derivative
of $q$. The strong $L^1_tL^2_x$ error divided by $d\lambda$
is $O_K(\lambda^{-1}+d\lambda^{3/2})=o_K(1)$, where the
limit is in $j$ at fixed $K$. The initial mismatch costs
$O_K(d)$ and both heights are in $L^6$ by time integration
in $H^1$. Apply L28 eq:jac-increment on each half. This gives
(5) with leading term
$-(c/d_p)d\lambda V_0(t_*)\psi_K\sin(\lambda x_1)$ in
$\partial_1(V-V_0)$ up to $o_{K,L^2}(d\lambda)$.

For fixed $K$ the free term vanishes on the selected block
for large $j$. Fourier translation and dominated convergence
on the modulated profile give multiplier values
$\chi(\mathbf e_1/d_p)-\chi(2\mathbf e_1/d_p)$ in the chart
and one in physical coordinates, at both signs. Choose $c$
so the first has modulus at least $1/2$. The profile is
supported inside the observation ball in either coordinate
system. Averaging the squared sine gives a projected lower
bound $c_*d\lambda\sqrt{S_K}$ in $L^2$ there, proving (6).

For the compact realization use the corrected (7).
Time integration from (2) gives $\|F(0)\|_2\lesssim d$
and the spatial gradient gives $\|F(0)\|_{H^2}\lesssim d\lambda$.
Thus for fixed $c$ the gradient perturbation and velocity
are at most $c/4$ on $B_4$ for large $j$ and small $|h|$.
Outside this ball velocity is zero. The margin is again
at least one. The lower data cost $O(c+\epsilon)+O_K(|h|)$,
the higher $O_A(c+d\lambda^A)+O_K(|h|)$. Multiplication by
$\eta$ preserves $\mathcal B$ by convolution since the
weight ratio is bounded by $C\langle\xi-\xi'\rangle^2$,
and the fixed spatial change preserves it up to constants.

L30 now identifies both physical solutions with their
affine counterparts on $B_2$. The two quotients, each formed
within a single plane, have uniform global $L^2$ slope
bounds by L29 since $\|g_K\|_2\lesssim1$. Projecting their
difference inside $B_1$ therefore costs $O_m(2^{-mj})$ for
all $m$. Pass to $h\to0$ at fixed $K,j$ by §3 to obtain (8).
Dividing the proposed modified right side by $|h|$ gives
at most $O_K(1)+O_A(d\lambda^A)$ in this limit. Divide by
$d\lambda^A$ and let $j$ grow first, then $K$. The left side
grows at least as $\sqrt{S_K}$. Equivalently choose $K$, then
$j$, then nonzero $|h|$ small enough for the strict violation.
This excludes (1) and every weaker lower variation norm,
including $H^{1/2}$, with the first order $A-1$ unchanged.

## 5. Zero-data sources and remaining question

Write $\mathscr A=a_qH$, $\sigma=\operatorname{sgn}(t_*)$,
$y=\sigma t/\delta$ and cut off either homogeneous variation
by $\chi_*(y)$ as in L40-02. For velocity $g$ and zero height,
$$
 \begin{aligned}
 L_q(\chi_* V)
 &=\sigma\delta^{-1}\chi_*'
  \big(2\mathscr A^{0\beta}\partial_\beta V+
              (\partial_\alpha\mathscr A^{\alpha0})V\big)
      +\delta^{-2}\chi_*''\mathscr A^{00}V\\
 &=\sigma\delta^{-1}(2\chi_*'+y\chi_*'')
                 \mathscr A^{00}(0)g+O_{\rm fixed}(1).
 \end{aligned}
$$
The last bound holds on the transition in every fixed
spatial Sobolev order by $V=tg+O_{\rm fixed}(t^2)$. The
source vanishes elsewhere. The leading scalar profile
integrates absolutely with uniform cost and the remainder
costs $O_{\rm fixed}(\delta)$ in $L^1_t$. Take $\delta$
small after fixing all frequencies.

In the fixed-direction test subtract the tilt coefficient
on the support of $\eta$. The product left over costs
$O(d)$ at zero and $O_k(d\lambda^k)$ at integer $k$ by
differentiating the cutoff wave. In the focus test subtract
the plane coefficient. The same bounds with constants
depending on $K$ hold for the remainder times $g_K$, using
one slope in $L^2$ and $\|\partial_x^l q\|_\infty
\lesssim_l d\lambda^{l+3/2}$ on the others, with
$d\lambda^{3/2}=o(1)$. Interpolate the remainder separately.
At $A-1$ the total cost is $O_{\rm profile}(1+d\lambda^{A-1})$,
negligible relative to $d\lambda^A$ for $d=\epsilon\lambda^{-r}$.
The lower source costs $O(1)$ at $3/4$ for the fixed direction
and $O(1)+O_K(d\lambda)$ in $\mathcal B$ for focus by
$H^1\subset\mathcal B$. This proves both forcing obstructions
with zero data and the same output at the selected time.

The first upper inequality left open by these tests is
$$
 \|dv\|_{X_{A-1}}\stackrel{?}{\lesssim}_A
 E_{A-1}+\|q(0)\|_{H^A} E_{3/4},\qquad
 E_b=\|dv(0)\|_{H^b}+\|L_qv\|_{L^1_tH^b}.
$$
The focusing sum alone gives no obstruction at lower order
strictly above $1/2$ or logarithmic exponent above $1/2$ at
that order. No inference about the unweighted $s=8/3$
existence question follows.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1), steps 1 and 4 | 106394EE7625 |
| [Fixed variation](L40-02-sharp.md) | §§1–3, (1)–(4) | D6C1C29C8254 |
| [Focused variation](L40-02b-focus.md) | §§1–5, first chart, (1)–(8) | 7EF5E8373493 |
| [Conventions](../notes/notation.md) | Plane normalization, measures, projections | F19C3033D2F3 |
| [Construction](../tex/construction.tex) | Lemma 4, eq:sm-common | CF0679C22C1B |
| [Jacobi](../tex/jacobi.tex) | eq:jac-sizes, eq:jac-vertical, eq:jac-increment | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | eq:cmp-chart, eq:cmp-flux, eq:cmp-energy, eq:cmp-solved, eq:cmp-source | 55FF8359763C |
| [Cone](../tex/balls.tex) | Lemma 1, eq:ball-chart | 349BA2C1F077 |
| [Flow](../tex/flow.tex) | Lemma 1, uniqueness following eq:fl-flow | 7D2DE3FFE08C |
| [Prior tests](L39-03a-sharp.md) | §§1–3, compact and low-output tests | 4CB8A045E57B |
