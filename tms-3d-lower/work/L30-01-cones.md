# L30-01 · Physical cone agreement and the sharp speed

26 December 2026 · [L30, test 1](L30.md) · [Conventions](../notes/notation.md)

**Result.** On a compact physical cone two $C^2$ timelike minimal
graphs with the same base slopes agree up to one height constant.
The speed one is necessary even on a single admissible plane with
arbitrarily small smooth perturbation data. For unequal traces the
current below gives (C7) with a coefficient depending on the
graphs. Section 5 tests that coefficient separately. The uniform
comparison requires another argument.

## 1. Physical geometry and orientation

Use $X=(\tau,z)$ and $m=\operatorname{diag}(-1,1,1,1)$.
Fix $\epsilon\in\{-1,1\}$, $0\le d_*<R<\infty$ and a center $z_*$.
Write $\tau_h=\tau_0+\epsilon h$, $r=|z-z_*|$ and take the closed
cone $0\le h\le d_*$, $r\le R-h$. Assume both graphs solve the
physical equation
$$
 \partial_\alpha\!\left(Q(d_X\phi)^{-1/2}m^{\alpha\beta}
                 \partial_\beta\phi\right)=0
$$
with two continuous derivatives up to its faces.
Write $P^{(i)}=d_X\phi^i$, $Q_i=1+m^{-1}(P^{(i)},P^{(i)})>0$,
$\mathbf g_i=m+P^{(i)}\otimes P^{(i)}$ and
$$
 H_i=\mathbf g_i^{-1}
 =m^{-1}-Q_i^{-1}(m^{-1}P^{(i)})\otimes(m^{-1}P^{(i)}).
$$
Below $M=\max_i\sup|P^{(i)}|$ and $q_{\min}=\min_i\inf Q_i>0$
on the cone. All component norms are positive. Constants in
$\lesssim$ in Sections 1–3 use only $M,q_{\min}$.

Use $\mathbf g=\mathbf g_0$, $\mathbf D$ its connection and
$P^{(0)}=(a,\xi)$, $D=\sqrt{1+|\xi|^2}$, $\rho=\sqrt{Q_0}$.
Multiplication of the inverse and the rank-one determinant give
$$
 \begin{aligned}
 g&=I+\xi\xi^T,\qquad g^{-1}=I-\xi\xi^T/D^2,\qquad
 n=\rho/D,\qquad \beta_{\rm sh}=a\xi/D^2,\\
 T&=-nH_0\,d\tau=n^{-1}(\partial_\tau-\beta_{\rm sh}\cdot\partial_z),
 \qquad T^\flat=-n\,d\tau,\\
 d\mu_g&=D\,dz,\qquad dV_{\mathbf g}=\rho\,d\tau\,dz=n\,d\tau\,d\mu_g .
 \end{aligned}                                                     \tag{C1}
$$
Thus $T$ is future, $0<n\le1$, $|\beta_{\rm sh}|<1$ since
$|a|<D$, and $g,g^{-1},n,n^{-1}$ are bounded. Use the orthonormal
frame $T,e_i$ with $e_i$ spatial. On spheres, $\omega=\partial_z r$
is Euclidean outward, $dS$ is Euclidean area, and
$$
 \kappa=|\nabla r|_g=\sqrt{1-(\xi\cdot\omega)^2/D^2},\qquad
 d\mu_\gamma=D\kappa\,dS.
$$
Indeed restricting $g$ to the tangent plane removes the normal
component of $\xi$ in its determinant. For the outward defining
function $r+\epsilon(\tau-\tau_0)-R$ take
$v=-\epsilon(r+\epsilon(\tau-\tau_0)-R)$ so its raised differential
is future. Use $N=\nabla v/\kappa=-\epsilon\nabla r/\kappa$,
$e_A$ tangent orthonormal, $L=T+N$ and $\underline L=T-N$.
Then
$$
 \begin{aligned}
 \lambda&=-T(v)=(1-\epsilon\beta_{\rm sh}\cdot\omega)/n>0,\qquad
 K=H_0\,dv=\lambda T+\kappa N,\\
 p_{\mathbf g}(dv)&=\kappa^2-\lambda^2
 =-\frac{(a-\epsilon\xi\cdot\omega)^2}{Q_0}.
 \end{aligned}                                                     \tag{C2}
$$
The second equality uses $m^{-1}dv=\partial_\tau-\epsilon
\omega\cdot\partial_z$, flat null. Thus $\lambda\ge\kappa\ge D^{-1}$.
Only on an exact optical region do we use $L'=K$ and
$b^{-1}=\lambda=\kappa$. There $dV_{\mathbf g}=nb\,d\tau\,d\mu_\gamma
\,|dv|$ by spatial coarea and $L=bL'$.

## 2. Difference equation and signed current

Write $W=\phi^1-\phi^0$, $G=d_XW$. Differentiating the current
$Q^{-1/2}m^{-1}P$ in $P$ gives $Q^{-1/2}(m+P\otimes P)^{-1}$.
Thus $H_i^{\alpha\beta}\partial_{\alpha\beta}\phi^i=0$.
The metric derivative gives
$\mathbf\Gamma^\nu_{\alpha\beta}=(H_0P^{(0)})^\nu
\partial_{\alpha\beta}\phi^0$, whose $H_0$ trace vanishes. Hence
$$
 \begin{aligned}
 \mathcal F=\square_{\mathbf g}W
   &=(H_0-H_1)^{\alpha\beta}\partial_{\alpha\beta}\phi^1,\\
 H_0-H_1&=H_0(G\otimes P^{(1)}+P^{(0)}\otimes G)H_1,\\
 |\mathcal F|&\lesssim (|P^{(0)}|+|P^{(1)}|)
                        |\partial_X^2\phi^1|\,|G|.
 \end{aligned}                                                     \tag{C3}
$$
The inverse identity uses only the two endpoints. For instance
$(2,2,0,0)$ and $(2,-2,0,0)$ both have $Q=1$ while their midpoint
has $Q=-3$.

Set $S=G\otimes G-\frac12\mathbf g\,H_0(G,G)$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta T^\beta$ and
$E=S(T,T)=\tfrac12(G_T^2+|\nabla W|_g^2)$ with $G_Y=G(Y)$.
The frame and coordinate expressions are
$$
 \begin{aligned}
 \mathfrak j&=E T-G_T\nabla W,\qquad
 \rho\,\mathfrak j^0=D E\simeq |G|^2,\\
 \rho\,\mathfrak j^i&=-D\beta_{\rm sh}^i E-\rho G_T g^{ij}\partial_jW.
 \end{aligned}                                                     \tag{C4}
$$
Coercivity follows also in reverse using
$\partial_\tau W=nG_T+\beta_{\rm sh}\cdot\partial_z W$.
Since $dG=0$, the differentiated tensor product and trace cancel
to give $\mathbf D^\alpha S_{\alpha\beta}=\mathcal F G_\beta$.
With $k_{ij}=-\mathbf g(\mathbf D_{e_i}T,e_j)$,
$$
 \begin{aligned}
 \mathcal D&=\rho^{-1}\partial_\alpha(\rho\mathfrak j^\alpha)
   =-\mathcal F G_T-S^{\alpha\beta}\mathbf D_\alpha T_\beta,\\
 \mathbf D_\alpha T_\beta&=-(\partial_\alpha n)\delta^0_\beta
                       +n\mathbf\Gamma^0_{\alpha\beta},\\
 \mathcal D&=-\mathcal F G_T
    +G_T g(\nabla W,\nabla\log n)+\sum_{i,j} S(e_i,e_j) k_{ij}.
 \end{aligned}                                                     \tag{C5}
$$
Indeed $\mathbf g(\mathbf D_YT,T)=0$ and
$\mathbf D_T T=\nabla\log n$ by $dT^\flat=-dn\wedge d\tau$.
The stress contracts half the deformation tensor. For the bound
use the full derivative in (C5), with
$\mathbf\Gamma^0_{\alpha\beta}=-a\partial_{\alpha\beta}\phi^0/Q_0$
and $|\partial_X\log n|\lesssim |P^{(0)}|\,|\partial_X^2\phi^0|$
by (C1). Consequently $|\rho\mathcal D|\le A(h)\rho\mathfrak j^0$,
where one can take
$$
 A(h)=C(M,q_{\min})\sup_{r\le R-h}
 \big[ |P^{(0)}|\,|\partial_X^2\phi^0|
       +(|P^{(0)}|+|P^{(1)}|)|\partial_X^2\phi^1| \big](\tau_h,z).
$$

## 3. The lateral face and agreement

Put $\mathcal E(h)=\int_{B_{R-h}}\rho\mathfrak j^0(\tau_h,z)\,dz$.
Differentiation of the moving integral contributes
$-\rho\mathfrak j^0$ per unit $dS$. Substitution of (C5) and
spatial divergence add $-\epsilon\rho\,\omega\cdot\mathfrak j^{\rm sp}$.
In particular
$$
 \begin{aligned}
 \mathcal E'(h)+\int_{\partial B_{R-h}}\Phi_\epsilon\,dS
  &=\epsilon\int_{B_{R-h}}\rho\mathcal D\,dz,\\
 \Phi_\epsilon
  &=\rho(\mathfrak j^0+\epsilon\omega\cdot\mathfrak j^{\rm sp})
    =\rho S(T,K)=\rho(\lambda E+\kappa G_T G_N)\\
  &=\rho\left(
      \frac{\lambda+\kappa}{4}G_L^2+
      \frac{\lambda-\kappa}{4}G_{\underline L}^2+
      \frac{\lambda}{2}\sum_A G_{e_A}^2\right).
 \end{aligned}                                                     \tag{C6}
$$
Equivalently the measure with $S(T,K)$ is
$(n/\kappa)\,dh\,d\mu_\gamma$. The transverse coefficient inside
the parentheses equals $-p_{\mathbf g}(dv)/(4(\lambda+\kappa))$.
There is no adverse defect at speed one. Where
$P^{(0)}(\partial_\tau-\epsilon\omega\cdot\partial_z)=0$,
the flux is exactly
$\tfrac n2(G_L^2+\sum_A G_{e_A}^2)\,dh\,d\mu_\gamma$.
It gives no $G_{\underline L}$ there. Independently,
$|G_T|\,|\nabla W|_g\le E$ makes $\mathfrak j$ future causal
or zero and $m(\mathfrak j,\mathfrak j)=\mathbf g(\mathfrak j,\mathfrak j)
-(P^{(0)}(\mathfrak j))^2\le0$, which checks both signs.

Use the integrating factor $\exp(-\int_0^h A)$ in (C6). For every
$0\le h\le d_*$,
$$
 \begin{aligned}
 \mathcal E(h)+\int_0^h\int_{\partial B_{R-s}}\Phi_\epsilon\,dS\,ds
    &\le e^{\int_0^h A}\mathcal E(0),\\
 \|G(\tau_h)\|_{L^2(B_{R-h})}
    &\lesssim e^{\frac12\int_0^h A}\|G(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau_h)-W(\tau_0)\|_{L^2(B_{R-h})}
    &\lesssim h e^{\frac12\int_0^h A}\|G(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}                                                     \tag{C7}
$$
The last line integrates $\epsilon\partial_\tau W$ at fixed $z$
in the final ball. No decay, global integrability, plane choice
or smallness is required. Agreement of the full slopes a.e. on
the base gives $G=0$ throughout by continuity, including the
faces. Connectedness of the base fixes a single constant for $W$,
preserved along the vertical segments. For unequal traces the
integral of $A$ can depend on both Hessians and the cone.

**Sign and jet tests.** At the zero graph the phase
$u=z_1-\tau$ gives $L'=L=\partial_\tau+\partial_1$ and $n=b=1$,
as in (C2) for $\omega=-\epsilon\mathbf e_1$.
Take $p=(0,B,0,0)$ and $\ell_\epsilon=dz_2+\epsilon d\tau$.
On $\phi^0=p\cdot X+f(z_2+\epsilon\tau)$, $Q_0=1+B^2$,
$H_0\ell_\epsilon=m^{-1}\ell_\epsilon$, so the exact equation
holds even with $f'f''\ne0$ and nonzero shift. At
$\omega=\mathbf e_2$, $\lambda=\kappa=n$ and $K=\partial_\tau-
\epsilon\partial_2$. For a second such profile with the same sign,
$G$ proportional to $\ell_\epsilon$ has $G_L=G_{e_A}=0$ and
can have $G_{\underline L}\ne0$. Its divergence in (C5) vanishes
since $G^\sharp$ annihilates both $n$ and the phase. For the
opposite profile $p\cdot X+g_*(z_2-\epsilon\tau)$, (C3) gives
$\mathcal F=-4(f')^2 g_*''/Q_0$ by direct contraction.

## 4. Sharp speed in the smooth data class

Assume the admissible plane family is nonempty. Take
$p=(0,B,0,0)$ with $B=A_1$, hence $Q_p=1+B^2\ge q_1$.
Fix any $0\le v_*<1$ and either sign $\epsilon$. For a side moving
at speed $v_*$ the coordinate flux would be
$\rho(v_*\mathfrak j^0+\epsilon\omega\cdot\mathfrak j^{\rm sp})$.
Already at the zero graph the defect $1-v_*^2$ gives the negative
coefficient $(v_*-1)/4$ on $G_{\underline L}^2$.

Take $R=1$, $z_*=0$, $\tau_0=0$, $d_*=1/2$,
$f\in C_c^\infty((1,1+(1-v_*)/2))$ with $f(s)f'(s)\ne0$
at some $s$. Against $\phi^0=p\cdot X$ compare the solution
with perturbation data
$$
 (f_0,f_1)=\delta(\chi(z) f(z_2),\epsilon\chi(z) f'(z_2)),
 \qquad \chi\in C_c^\infty,\quad \chi=1\ \text{on }B_2.
$$
For each $\gamma$ in L30 and every positive threshold these
compatible data meet the required condition by taking $\delta>0$
small enough. This holds also in the chart of L27, since
$n_p=1$, $\beta_p=0$, $D_p=\operatorname{diag}(\sqrt{1+B^2},1,1)$
and the transformed pair is still a fixed smooth compact profile
times $\delta$. Both weighted norms are finite by rapid Fourier decay.
L27 Lemma 4 gives the smooth timelike graph on $[-1,1]$.

By (C7) it coincides with $p\cdot X+\delta f(z_2+\epsilon\tau)$
on $B_{2-h}$ at $\tau=\epsilon h$, $0\le h\le1/2$.
Initially the slope and height differences vanish on $B_1$.
At $\tau=\epsilon/2$, $z=(s-1/2)\mathbf e_2$ lies strictly
inside $B_{1-v_*/2}$ and the height increment and the slope
difference are both nonzero there and on a neighborhood.
This defeats both lines of (L30.1) with that slower contraction.

## 5. Separate test of the pointwise coefficient

Even the smallest nonnegative coefficient majorizing
$\epsilon\rho\mathcal D$ pointwise by $\rho\mathfrak j^0$ can
have unbounded time integral at fixed L30 thresholds. Here we
take $A_1>0$ and the same plane $p=(0,B,0,0)$, $B=A_1$, for both
graphs, with $1+B^2\ge q_1$. Fix $\gamma$ and $\epsilon$.
Write $U=1+B^2$, $c_p=U^{-1/2}$,
$\ell=dz_1+\epsilon c_p\,d\tau$. This covector is null for
$H(p)=(m+p\otimes p)^{-1}$. For any timelike $P=p+\zeta\ell$,
$$
 Q(P) H(P)(\ell,\ell)
   =Q(p)m^{-1}(\ell,\ell)-m^{-1}(p,\ell)^2=0 .
$$
Consequently a smooth function of $\ell\cdot X$ with small
derivative can be added to this plane exactly.

Let $m_*\to\infty$ through integers, $\sigma=1/(2m_*)$,
$s_i=(i-1)\sigma$, $Z_i=10i\mathbf e_3$ for $1\le i\le m_*$.
Use the cone $R=12m_*$, $z_*=0$, $\tau_0=0$, $d_*=1/2$.
Choose a smooth cutoff $\psi=1$ on $B_4$ supported in $B_5$,
and $f\in C_c^\infty(\mathbb R)$ with $f'(0)=0$, $f''(0)=1$.
Prescribe a pulse at $\tau_i=\epsilon s_i$ by taking as
perturbation height and velocity
$$
 \left(\delta\sigma\psi(y)f(y_1),\quad
       \delta\epsilon c_p\psi(y)f'(y_1)\right),
 \qquad y=(z-Z_i)/\sigma,
 \qquad
 \delta=\eta
 \begin{cases}
   \sqrt{\Delta}\,\sigma^\gamma & \Delta>0,\\
   \sigma^{2/3}/\sqrt{1+|\log\sigma|} & \Delta=0.
 \end{cases}                                                       \tag{C8}
$$
Here $\eta>0$ is fixed sufficiently small. The individual
perturbation slope has $\dot H^k$ norm
$O_k(\delta\sigma^{3/2-k})$ for $k=0,1,2$, also in the L27
chart by its fixed linear map.

For clarity, bounds $C\Xi\sigma^{3/2-k}$ at these three orders
in either spatial system give
$$
 \|w\|_{H^{1+\gamma}}\lesssim\Xi\sigma^{1/2-\gamma},
 \qquad Z(w)\lesssim\Xi\sigma^{-1/6}\sqrt{1+|\log\sigma|},         \tag{C9}
$$
where $Z$ is L30's weighted $\ell^6$ norm. Interpolate $H^1,H^2$
by Fourier Hölder. For $j\ge1$, the unweighted
$\mu_j^{5/3}\|P_j w\|_2$ is at most a constant times
$\Xi\sigma^{-1/6}\min((\mu_j\sigma)^{2/3},
(\mu_j\sigma)^{-1/3})$ by the two derivative bounds.
The geometric tails about $\log_2(1/\sigma)$ absorb the weight
relative to that center, and the ball uses $k=0$.

Apply (C9) with $\Xi=\delta$ and start each individual graph at
$\tau_i$ by L27 Lemma 4. At time zero its perturbation slope
still has the three integer estimates by (eq:sm-common), and is
supported in $\overline B(Z_i,5\sigma+s_i)$ by (C7) against
the plane. Indeed at each exterior point a base ball of radius
strictly larger than $s_i$ misses the data support.
Sum the individual perturbation traces at zero, using the
sum of perturbation heights for compatibility. The supports of
the slopes are disjoint. Thus the three integer estimates hold
with $\Xi=\sqrt{m_*}\delta$, by adding squared norms in physical
space and by the fixed chart map. By (C9) this gives the L30
and L27 conditions at zero with constants $O(\eta)$ times
$\sqrt\Delta$ in the strict case and $O(\eta)$ at equality.
The initial slope is smooth in every Sobolev order for each
$m_*$. Use L27 again for this one graph $\phi^1$.

At zero its slopes agree with the individual graph on
$B(Z_i,4)$ for every $i$. Therefore they agree at $\epsilon h$
on $B(Z_i,4-h)$ for $0\le h\le1/2$. A second application of
(C7), this time starting at $\tau_i$, identifies the individual
slope when $s_i\le h\le s_i+\sigma$ on
$B(Z_i,4\sigma-(h-s_i))$ with that of
$$
 p\cdot X+\delta\sigma f\!\left(
 \frac{z_1-Z_{i,1}+\epsilon c_p(\tau-\tau_i)}{\sigma}\right).
$$
All the following points lie strictly in both balls and in
the cone. At $\tau=\epsilon h$,
$z=Z_i-c_p(h-s_i)\mathbf e_1$ the resulting slope is $p$ and
the Hessian is $(\delta/\sigma)\ell\otimes\ell$.

For $\phi^0$ take zero perturbation height at time zero and
velocity $\epsilon a_*\sum_i\psi(z-Z_i)$,
$a_*=\eta\sqrt\Delta/m_*$ for $\Delta>0$ and $a_*=\eta/m_*$
at equality. The integer norms through two cost
$O(\sqrt{m_*}a_*)$ by disjoint supports, sufficient by (C9)
at unit scale. L27 and (C7) identify this graph on each
$B(Z_i,4-h)$ with the affine solution of slope
$P^{(0)}=p+\epsilon a_*d\tau$. In particular the deformation
in (C5) vanishes there. At the selected points
$$
 \begin{aligned}
 Q_0&=U-a_*^2,\qquad n^2=Q_0/U,\qquad
 G=-\epsilon a_*d\tau,\qquad G_T=-\epsilon a_*/n,\\
 H_0(\ell,\ell)&=(2 B c_p a_*-a_*^2)/Q_0,\qquad
 \mathcal F=(\delta/\sigma)H_0(\ell,\ell),\\
 \frac{\epsilon\rho\mathcal D}{\rho\mathfrak j^0}
   &=\frac{2(2 B c_p-a_*)}{U}\,\frac{\delta}{\sigma}.
 \end{aligned}                                                     \tag{C10}
$$
Here $E=a_*^2/(2n^2)>0$. Continuity gives the same lower bound
up to a fixed factor for the spatial essential supremum.
All $m_*$ consecutive time pieces contribute. For large $m_*$
the integral of the positive supremum is at least
$c(B)m_*\delta\to\infty$, including the logarithmic reduction
in (C8). This disproves a uniform pointwise Grönwall budget for
(C5) even with the signed divergence. It leaves space integration
and the estimate of the actual solutions in (L30.1) open to
other arguments. When $A_1=0$, the pulse construction with
$B=0$ still gives an unbounded integral of the spatial supremum
of the Hessian. The signed lower bound (C10) uses $B>0$.

## 6. Scope and versions

The first line beyond this calculation for unequal traces is
$$
 \|G(\tau_h)\|_{L^2(B_{R-h})}
 \stackrel{?}{\le} C(A_1,q_1)\|G(\tau_0)\|_{L^2(B_R)}
 \quad\text{under the L30 data hypotheses},
$$
with fixed profiles allowed in the constant. Test 2 of L30
can use exact agreement from (C7) for each smooth increment.
No rough competitor or patching argument is used here. The
cone calculation was derived directly, then compared to L9.
Section 5 was checked here by direct substitution. Independent
review is pending.

| File | Locator and use | SHA-256 prefix |
|---|---|---|
| [L30](L30.md) | Physical statement, test 1 | 810959CC36C1 |
| [Conventions](../notes/notation.md) | Physical slopes, frame, spatial blocks | F19C3033D2F3 |
| [L16](../tex/current.tex) | eq:cur-current, eq:cur-div and eq:cur-speed, sign check only | 726E074326D3 |
| [L27](../tex/construction.tex) | eq:sm-graph, eq:sm-chart, eq:sm-data, Lemma 4, eq:sm-small and eq:sm-common | CF0679C22C1B |
| [L29](../tex/comparison.tex) | eq:cmp-small, eq:cmp-common and eq:cmp-energy, scope of the next step | 55FF8359763C |
| [L9 comparison](L9-02-comparison.md) | Local agreement in the physical chart, cross-check | 1EE5B2996E5D |
| [L9 audit](L9-03-audit.md) | Cone calculation before (R11), cross-check | 27CBEF976556 |
| [L9 verdict](L9-04-result.md) | (4), comparison on balls, cross-check | D3BEFDE71535 |
