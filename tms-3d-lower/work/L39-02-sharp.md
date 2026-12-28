# L39-02 · Sharp physical comparison and height recovery

26 December 2026 · [Card](L39.md) · [Physical flow](../tex/flow.tex)
· [One-plane tests](L38-02-sharp.md) · [Their audit](L38-03a-sharp.md)

**Conclusion.** Fix finite $s\ge8/3$, $a=s-1$, $r=\min(a,7/4)$,
$\gamma=r-1$, $M>0$, $0<q_0\le1$. Use L35 eq:fl-data with $Z$
at equality. Fix a common $J=[-R/2,R/2]$ of L35 with $R\le1$
and any $0<|\tau_*|\le R/2$. Uniformly in higher norms there
is no Lipschitz estimate into $H^d$ of the physical slope at
$\tau_*$ for $d>\gamma$, even measuring the initial difference
at any fixed finite Sobolev order. At $r=5/3$ the logarithmic
square sum at $d=\gamma$ fails at exponent $1/6$ and above.
The best constant costs at least $(1/6-\alpha)^{-1/3}$ as
$\alpha\uparrow1/6$. All failures use smooth data with identical
initial heights and one fixed smooth velocity change times a scalar.
The matching upper bounds in §4 are conditional here on (L39.1).

For $q_0>1$ there are no such data since $G\in C_0$.
For $M=0$ both traces vanish by the height $L^2$ requirement.
Lower constants may depend on the fixed nonzero time, radius,
size and tilt. There is no uniformity as $\tau_*\to0$.
Translating all data is harmless.

Use $X=(\tau,z)$, $P=d_X\phi$, $\mathbf g=m+P\otimes P$,
$H=\mathbf g^{-1}$, $Q=1+m^{-1}(P,P)$ and
$dV_{\mathbf g}=\sqrt Q\,d\tau\,dz=n\,d\tau\,d\mu_g$.
Norms use positive $dz,d\tau$. For $\lambda_j=2^j$, $w_j=\sqrt{1+j}$
take $P_j=\chi(D_z/\lambda_j)-\chi(2D_z/\lambda_j)$ at $j\ge1$,
$D_z=-\mathrm i\partial_z$, $P_0=\chi(D_z)$.
Write $x_j^d=\lambda_j^d\sup_J\|P_j U\|_2$,
$X_{d,\alpha}=\|((1+j)^\alpha x_j^d)_j\|_{\ell^2}$ and
$Y_d[J]=X_{d,0}+\mathbf1_{r=5/3}\|(w_j x_j^d)_j\|_{\ell^6}$
as norms. Each path norm dominates its time traces.

## 1. Compact data and comparison

Take small $c>0$, $A=1+c^2$, $|h|\ll c$. Set
$$
 v(h)=\frac{\sqrt{A-h^2}-ch}{A},\quad u_h=z_1-v(h)\tau,\quad
 \Phi_h=c z_1+h\tau+f(u_h),\qquad v'(0)=-c/A .                      \tag{1}
$$
For $\xi=du_h$, $p=(h,c,0,0)$, $D=m^{-1}(p,\xi)=c+hv(h)$,
$(A-h^2)(1-v(h)^2)=D^2$. Thus $Q(d\Phi_h)=(A-h^2)
(1+Df'/(A-h^2))^2$ and $H(\xi,\xi)=0$. The upward
$\Theta=Q^{-1/2}f''\,\xi\otimes\xi$ has zero trace, giving the graph
equation. The full connection is
$\mathbf\Gamma^\alpha_{\mu\nu}=(m^{-1}P)^\alpha f''\xi_\mu\xi_\nu/Q$.
Here $T=-nH d\tau$, $n=(-H^{00})^{-1/2}\simeq1$,
$\partial_\tau=nT+n^2H^{0i}\partial_i$, $L'=H\xi$ is future,
$b^{-1}=nH(d\tau,\xi)\simeq1$, $L=bL'=T+N$. No deformation
estimate is needed.

Use a finite set $\mathcal J$ of positive indices separated by four,
$$
 f(y)=\sum_{j\in\mathcal J}\delta_j\lambda_j^{-1-r}
 \sin(\lambda_j y),\qquad
 \|(\delta_j)\|_2+\mathbf1_{r=5/3}\|(w_j\delta_j)\|_6\le2\delta.
$$
Then $\|f'\|_\infty+\|f''\|_\infty\lesssim\delta 2^{-\gamma\min\mathcal J}$.
Take smooth $0\le\eta,\zeta\le1$ with $\eta=1$ on $B_3$, supported
in $B_4$, $\zeta=1$ on $B_5$, supported in $B_6$. Launch
$$
 \phi_0^h=\widetilde\phi_0^h=c z_1\zeta+\eta f(z_1),\qquad
 \phi_1^h=\eta(h-v(0)f'(z_1)),\qquad
 \widetilde\phi_1^h=\eta(h-v(h)f'(z_1)).                           \tag{2}
$$
On $B_4$ make the wave gradient and velocities smaller than $c/4$
by taking $\delta,|h|$ small enough. Outside, both velocities vanish.
Hence **$Q(G)\ge1$** everywhere. The first traces differ from
their $h=0$ values by $(0,h\eta)$.

Both $A_r$ norms are $O(c+\delta+|h|)$. A smooth cutoff times
either exponential at $\lambda_j e_1$ has projected $L^2$ norm
$O(1)$ for $|l-j|\le3$ and otherwise
$O_N(\lambda_l^{3/2}\max(\lambda_l,\lambda_j)^{-N})$
by Fourier translation, including $l=0$. After weighting these
give summable kernels since $w_l/w_j\le(1+|l-j|)^{1/2}$.
The derivative on $\eta$ costs one less frequency.
Choose $c,\delta,|h|$ small for $M$ and for small slopes on $J$
by L35 eq:fl-flow at fixed $R$ and $H^r\subset L^\infty$,
independently of $\mathcal J$. L35 §7 gives smooth solutions
and bounded smooth norms as $h\to0$ for each **fixed** $\mathcal J$
by higher persistence and continuity on this same compact interval.

Compare a solution with a smooth small-slope field $\Psi$ having
matching data on $B_3$. Their difference $e$ satisfies
$$
 \partial_\alpha(\mathcal A^{\alpha\beta}e_\beta)=F,\qquad
 \mathcal A=\int_0^1 \mathscr A(d_X\Psi+\theta d_Xe)\,d\theta,
 \quad \mathscr A(P)=Q^{-1/2}H ,
$$
where $F$ is minus the graph divergence residual of $\Psi$.
This uses the exact derivative of $Q^{-1/2}m^{-1}P$.
For $\mathcal E=(-\mathcal A^{00}e_0^2+\mathcal A^{ij}e_i e_j)/2$
one gets
$$
 \partial_\tau\mathcal E=\partial_i(\mathcal A^{i\beta}e_\beta e_0)
 +\tfrac12(\partial_\tau\mathcal A^{\alpha\beta})e_\alpha e_\beta-F e_0 .
$$
On $B_{3-2|\tau|}$ the lateral term is nonpositive in either
direction since $|\nu_i\mathcal A^{i\beta}e_\beta e_0|\le2\mathcal E$
by closeness to $m^{-1}$. Grönwall gives equality of
$\widetilde\phi^h$ with (1) on $B_2$ throughout $J$, integrating
for the height. For $F=O_{\mathcal J}(h^2)$ on the cone with
uniform smooth bounds at fixed $\mathcal J$ one similarly gets
$\sup_J\|d_Xe\|_{L^2(B_2)}=O_{\mathcal J}(h^2)$.

For projections on $B_1$, replacing a globally $L^2$ bounded
field outside $B_2$ by a bounded model costs $O_N(\lambda_j^{-N})$
by the $L^1$ and $L^2$ tails of the Schwartz kernel. This also
holds for $d_X(\phi^h-\phi^0)/h$, uniformly as $h\to0$, by
exhausting the balls in L35 eq:fl-balls. On the models $P_j$
kills constants and every other chosen frequency and equals one
on both $\pm\lambda_j e_1$. The $L^2(B_1)$ norm of any translate
of the sine tends uniformly to $(|B_1|/2)^{1/2}$ by integrating
the double frequency.

## 2. Powers

At one frequency $j$ take $\delta_j=\delta$ at strict order and
$\delta/w_j$ at equality. Put $W=\phi^h-\phi^0$.
The matched spatial difference on $B_2$ is
$$
 \partial_1(\widetilde\phi^h-\phi^0)
 =\delta_j\lambda_j^{-r}\big(\cos(\lambda_j u_h)-\cos(\lambda_j u_0)\big).
$$
For $h=2^{-j}$, $\lambda_j(v(h)-v(0))\tau_*\to-c\tau_*/A\ne0$
of magnitude below $\pi$. L35 eq:fl-balls bounds the global
$L^2$ slope cost of removing the velocity mismatch in (2)
by $C|h|\delta_j\lambda_j^{-r}$. Thus
$$
 \|P_j\partial_1 W(\tau_*)\|_2\gtrsim_*\delta_j\lambda_j^{-r},
 \qquad
 \frac{\|d_XW(\tau_*)\|_{H^d}}{|h|^\beta}
 \gtrsim_{*,d}\delta_j\lambda_j^{d-r+\beta}.                       \tag{3}
$$
This excludes $\beta>r-d$ for $\gamma<d\le r$ and Lipschitz
comparison for any $d>\gamma$. At strict order any positive
logarithmic power in $X_{\gamma,\alpha}$ fails for $\beta=1$.
At equality any increase of the exponent $1/2$ in the sixth
norm fails. If $a>r$ the individual $H^a$ slope norms can grow.
On sets bounded also at $a$, repeating with amplitude
$\delta\lambda_j^{-a}$ excludes $\beta>a-d$, in particular
Lipschitz comparison above $a-1$. It gives no upper bound at $a-1$.

## 3. Logarithmic square sum at equality

One global $L^2$ estimate of the mismatch cannot justify the
highest outputs over $K\le j\le K^2$. Derive the vertical
variation at $\Phi_0$. Use $v=v(0)$, $u=u_0$, $S=f'$,
$\kappa=c/A$, $B=1+\kappa S$. For functions of $(\tau,u)$
write $\dot V=(\partial_\tau+v\partial_1)V$ in physical variables.
The physical time derivative is $\dot V-vV_u$. This substitution
has unit Jacobian on each slice. At $d_X\Phi_0$,
$$
 \mathscr A(du,du)=0,\quad C=\mathscr A(d\tau,du)=1/(AB^2),
 \quad D_0=\mathscr A(d\tau,d\tau)
 =-\frac{1+(c+S)^2}{A^{3/2}B^3}.
$$
Thus $\partial_\alpha(\mathscr A^{\alpha\beta}V_\beta)=0$
with data $(0,1)$ reduces for $U=\dot V$ to
$D_0\dot U+2C U_u+C'U=0$, $U(0,u)=1$. Hence $U/B$ is transported
at speed $p_*=2C/D_0$ bounded away from zero. Let $\psi_\sigma$
denote its flow in $u$. Then
$$
 V=B(u) I,\quad I=\int_0^\tau B(\psi_{-\sigma}(u))^{-1}d\sigma,
 \qquad I_u=\frac{B(u)^{-1}-B(\psi_{-\tau}(u))^{-1}}{p_*(u)} .      \tag{4}
$$
Indeed $\partial_u\psi_\sigma=p_*(\psi_\sigma)/p_*(u)$.
Thus $|I|\simeq|\tau|$, and $B,I,I_u$ are uniformly bounded
and Lipschitz in $u$ using only $S,S'$. The full $d_XV$ is bounded.
At fixed $\mathcal J$, $\Psi=\Phi_0+hV$ matches $\phi^h$ in (2)
on $B_3$ initially. Taylor expansion of the divergence including
its time row gives $F=O_{\mathcal J}(h^2)$ by (4).
Section 1 now applies to the quotient.

Project after solving, at $\tau_*$. The worst commutator occurs in
$$
 P_j\partial_1 V
 =\kappa I P_j S'(u)+\kappa[P_j,I]S'(u)+P_j(BI_u).
$$
With physical kernel $K_j$ the commutator integrates
$K_j(y)(I(u-y_1)-I(u))S'(u-y_1)\,dy$. The last two terms cost
$C\lambda_j^{-1}$ in $L^\infty$ by the first absolute kernel
moment and $\int K_j=0$. Their squared weighted cost on $B_1$
is bounded by $C\sum_{j\ge1}(1+j)^{2\alpha}2^{-2(1-\gamma)j}$.
No $S''$ bound enters. Hence simultaneously for $j\in\mathcal J$
$$
 |h|^{-1}\|P_j\partial_1 W(\tau_*)\|_{L^2(B_1)}
 \ge c_* \delta_j 2^{-\gamma j}
       -C2^{-j}-C_N2^{-Nj}-C_{\mathcal J}|h| .                     \tag{5}
$$

Take $\mathcal J=[K,K^2]\cap4\mathbb Z$, $K$ a large integer,
$D_K=\sum_{\mathcal J}(1+j)^{-1}\asymp\log K$ and
$\delta_j=\delta D_K^{-1/6}(1+j)^{-2/3}$. The weighted sixth norm
is $\delta$, the square norm $O(\delta D_K^{-1/6}K^{-1/6})$.
In (5) the exponential errors divided by the main term tend
uniformly to zero. For each fixed family choose $0<|h|$ sufficiently
small last. For $\sigma=1/6-\alpha\ge0$ this gives
$$
 \frac{\|d_XW(\tau_*)\|_{X_{\gamma,\alpha}}}{|h|}
 \gtrsim_* \delta D_K^{-1/6}
    \left(\sum_{\mathcal J}(1+j)^{-1-2\sigma}\right)^{1/2}
 \gtrsim_* \delta D_K^{1/3}(1+K^2)^{-\sigma}.                      \tag{6}
$$
At $\sigma=0$ this diverges, hence also for larger $\alpha$.
For $\sigma\downarrow0$ choose $K=\lceil\exp(1/\sigma)\rceil$.
The cost is at least $c_*\sigma^{-1/3}$, including for the
$G_\alpha$ input of L38-04 since $\eta$ is fixed smooth compact.
No uniform differentiation rate in $\mathcal J$ is required.

## 4. Upper bounds conditional on (L39.1) and additional tests

Set $D=\|G^1-G^0\|_{Y_\gamma}$. At equality Hölder gives
$X_{\gamma,\alpha}\lesssim \sigma^{-1/3}Y_\gamma$ near
$\sigma=0^+$ since $\sum_j(1+j)^{-1-3\sigma}\lesssim\sigma^{-1}$.
For $\gamma<d<r$, interpolation blockwise and then in each
sequence norm gives $Y_d[J]\lesssim D^{r-d}$ on $d_XW$ by
L35 and (L39.1). At equality write $L_D=1+\log_2(1/D)$
for $0<D\le1/2$. The sharper square bounds are
$$
 \|d_XW\|_{X_{d,\alpha}(J)}
 \lesssim_{d,\alpha}
 \begin{cases}
 D^{r-d}L_D^{\alpha-1/2} & \gamma<d<r,\\
 L_D^{\alpha-1/6} & d=r,\quad\alpha<1/6 .
 \end{cases}                                                       \tag{7}
$$
Use $w_jx_j^d\lesssim\min(D2^{(d-\gamma)j},2^{(d-r)j})$
and sum the geometric bounds about $j=\lfloor\log_2(1/D)\rfloor$.
For $d=r$ on the upper tail instead use the full $\ell^6$
bound and $\|((1+j)^{\alpha-1/2})_{1+j\ge L_D}\|_3
\lesssim_\alpha L_D^{\alpha-1/6}$.

The first line and the $Y_d$ power are sharp by (3).
For the second take $\mathcal J=[K,5K/4]\cap4\mathbb Z$,
$\delta_j=\delta K^{-2/3}$ and choose $h$ by
$(v(h)-v(0))\tau_*=(2\pi/3)2^{-K}$. Then $|h|\asymp_*2^{-K}$
and every half phase difference has sine of magnitude
$\sqrt3/2$ by reduction of $2^{j-K}$ modulo three.
The global mismatch costs $O_*(2^{-(1+r)K})$ by L35,
negligible even against $K^{-2/3}2^{-5rK/4}$.
The projection argument of §2 gives the lower bound
$c_*\delta K^{\alpha-1/6}$ by summing $\asymp K$ squares.
These are lower bounds along sequences with $D\to0$.

## 5. Height and scope

For each slope comparison at order $d$ one has
$$
 \|W\|_{Y_{1+d}[J]}\lesssim
 \|P_0W(0)\|_2+(1+R)\|d_XW\|_{Y_d[J]} .
$$
Use $\lambda_j\|P_j W\|_2\simeq\|P_j\partial_z W\|_2$
for $j\ge1$ and integrate $P_0\partial_\tau W$ on the ball.
This works also for $X_{d,\alpha}$ with the order raised by one.
The same annular relation transfers all the lower bounds since
they use a spatial component. The initial ball is necessary.
Against zero take height $\varepsilon^{3/2}g(\varepsilon z)$
with nonzero real Schwartz $g$ supported in the unit Fourier ball
and velocity zero. Then $Q(G)\ge1$, the slope costs $O(\varepsilon)$
and the ball height norm is fixed. The linear time factor in the
height increment is sharp already for (2) with $f=0$, giving
$W=h\tau$ on $B_2$.

The lower tests use only the physical flow and the displayed
local calculation. They leave the unweighted estimate
$\|d_XW\|_{X_{2/3}(J)}\stackrel{?}{\lesssim}
\|G^1-G^0\|_{H^{2/3}}$ on weighted backgrounds undecided.
No shrinking-ball fractional comparison or construction from
unweighted data at $8/3$ follows. Self-check only, fresh review pending.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L39.md) | (L39.1), step 3 | BB7328C85D19 |
| [Conventions](../notes/notation.md) | Physical slopes, signs, spatial blocks | F19C3033D2F3 |
| [L35](../tex/flow.tex) | Lemma 1, eq:fl-graph through eq:fl-balls, §§5, 6.2, 7 | 7D2DE3FFE08C |
| [One-plane test](L38-02-sharp.md) | §§2–5, (4)–(12) | 4EEE747F0B66 |
| [Review](L38-03a-sharp.md) | §§1–3, diagonal norm and limit order | 701697668BEF |
| [Verdict](L38-04-result.md) | (1), additional input norms, (3) | 4306F178054A |
