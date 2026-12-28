# L29-01 · Finite increments on a common plane

25 December 2026 · [Card](L29.md) · [Construction](../tex/construction.tex)
· [Jacobi estimate](../tex/jacobi.tex)

**Result.** (L29.1) holds uniformly and (L29.2) holds with a
constant for the fixed smooth pair. The differentiated remainder
costs at most
$C(M)\delta^2\|q_*^1-q_*^0\|_{H^2}^2$ for
$M=1+\max_i\|q_*^i\|_{H^3}$. A spatial tilt rules out both a
uniform quadratic bound in the $L^2$ trace distance and a
pair-independent $C\delta^2$. The latter failure persists for
pairs converging strongly in the trace class. Only the coefficient
of the first-order increment survives subdivision.

## 1. One threshold for the data path

Use $X=(\tau,x_{\rm ph})$, $m=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m^{-1}(P,P)$, $\phi=c_0+p\cdot X+f$, $|p|\le A_1$,
$Q_p=Q(p)\ge q_1>0$. Use the same plane throughout the comparison
of solutions to
$$
 \partial_{X^\alpha}(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0,\qquad
 P=d_X\phi,\qquad Q(P)>0 .
$$
In the chart of L27 §1,
$$
 \begin{aligned}
 D_p&=(I_3+p_{\rm sp}p_{\rm sp}^T)^{1/2},&
 \beta_p&=p_0D_p^{-2}p_{\rm sp},& n_p&=\sqrt{Q_p}/\det D_p,\\
 y&=C_p X=(n_p\tau,D_p(x_{\rm ph}+\beta_p\tau))=(t,x),&
 F&=f\circ C_p^{-1},& q&=d_y F .
 \end{aligned}
$$
These are the original slices. Use $dx,dt$, positive component
norms, $I=[-1,1]$, and $\partial=\partial_{t,x}$. Set
$P_w=p+C_p^Tw$, $\ell=C_p^{-T}p$, $a_w=Q(P_w)^{-1/2}$ and
$$
 \mathbf g_w=m+\ell\otimes w+w\otimes\ell+w\otimes w,\qquad
 H_w=\mathbf g_w^{-1},\qquad
 \varrho_w=a_0/a_w,\qquad a_0=Q_p^{-1/2}.
$$
Subscripts on $a,H,\varrho,\mathbf g$ specify the slope.
Use $\mu_j=2^j$, $\mathsf S_j=\chi(-i\partial_x/\mu_j)$
for $j\ge0$, $\mathsf S_{-1}=0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$
including the ball, with the real even smooth cutoff of L27 §2.
Frequency multipliers here use only the spatial Fourier variables.
All coefficients in the equations below act by multiplication.

Let $2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$. Take real smooth
height and velocity traces with compatible perturbation slope
$q_*^i=(F_1^i,\partial_x F_0^i)\in H^\infty(\mathbb R^3)$,
$i=0,1$. On each trace require, for a fixed sufficiently small $c$,
$$
 \begin{aligned}
 e&=\|q_*\|_{H^{1+\gamma}},&
 Z_*&=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_j q_*\|_2)_j\|_{\ell^6},\\
 e&\le c\sqrt\Delta\quad(\Delta>0),&
 e+Z_*&\le c\quad(\Delta=0).
 \end{aligned}                                                     \tag{1}
$$
Write $h=q_*^1-q_*^0$. Interpolate the two initial heights and
velocities linearly. The slope trace $q_{*,\theta}=q_*^0+\theta h$
is compatible and obeys (1) by convexity, including the $\ell^6$
term. For $0\le\theta\le1$ let $F_\theta,q_\theta$ be the exact
solutions of L27 Lemma 4. They have $Q(P_{q_\theta})\ge3Q_p/4$
and stay in the ball $|q_\theta|\le r/4$ of that lemma.
The same ball contains pointwise segments between these slopes.
Only their endpoints need to solve the equation.

For $J=[0,1]$ or $[-1,0]$ and any $\theta$, L27 gives
$$
 \begin{aligned}
 E&=\sup_J\|q_\theta\|_{H^{1+\gamma}}\lesssim e,\qquad
 \sup_I\|q_\theta\|_{H^3}\lesssim M,\\
 \mathcal I(J)&=\int_J B^2\,dt
 \lesssim e^2+
 \begin{cases}
   \Delta^{-3} e^6&\Delta>0,\\
   Z_*^6&\Delta=0,
 \end{cases}
 \quad B^2=\sum_{j\ge0}\mu_j\|P_j q_\theta(t)\|_\infty^2 .
 \end{aligned}                                                     \tag{2}
$$
Here $e,Z_*$ refer to this trace. Passing from the block estimate
to $E$ uses Plancherel and bounded overlap. The bound on mass is
$C(c^2+c^6)$ in both cases. Take $c$ once for L27, $E$ below the
L28 threshold and $\mathcal I(J)\le1$ on each half. This uses
neither a gap-dependent constant in L28 nor a uniform estimate
$\mathcal I(J)\lesssim e^2$ under the strict hypothesis in (1).
Constants without arguments allow only $A_1,q_1$ and fixed profiles.

## 2. A preliminary estimate using three slope derivatives

Put $q=q_\theta$, $q^+=q_{\theta+\delta}$,
$z=q^+-q$, $0<\delta\le1-\theta$. The solved equation and
symmetrizer are
$$
 \partial_t q=\mathsf A^i(q)\partial_i q,\qquad
 \mathsf A^i(w)=
 \begin{pmatrix}
 -2H_w^{0i}/H_w^{00}&-H_w^{ij}/H_w^{00}\\
 \delta_l^i&0
 \end{pmatrix},\qquad
 \mathsf S(w)=\operatorname{diag}(-H_w^{00},(H_w^{lj})).
$$
The mixed equations $\partial_t q_l^{\rm sp}=\partial_l q_{\rm t}$
account for the factor two. The spatial block of $\mathsf S$ is
from the spacetime inverse. Thus $\mathsf S\mathsf A^i$ is symmetric
with first row $(2H^{0i},H^{ij})$, and $I_4/2\le\mathsf S\le2I_4$.
Subtract with the upper slope in the principal coefficient. Write
$A^i=\mathsf A^i(q^+)$, $S=\mathsf S(q^+)$, and define
$$
 \partial_t z=A^i\partial_i z+Cz,\qquad
 Cw=\int_0^1 d\mathsf A^i_{q+\sigma z}[w]\,\partial_i q\,d\sigma,
 \qquad z(0)=\delta h.                                           \tag{3}
$$
Here and below $w$ in a matrix differential denotes a covector.
The solved equation for $q^+$ bounds
$|\partial_t S|\lesssim|\partial_x q^+|$.
By (2) and smooth composition,
$$
 \|A^i-\mathsf A^i(0)\|_{H^3}+\|C\|_{H^2}
 +\|\partial_t S\|_\infty+\|\partial_i(SA^i)\|_\infty\le C_1(M).
$$
Indeed, in a chain rule through order three place one highest
derivative in $L^2$ and the others of order at most one in
$L^\infty$ by $H^3$. For $C$ use the $H^2$ product bound
after separating constant coefficient values. This bound follows
by distributing the weight $\langle\xi\rangle^2$ to either
input and using $\|\widehat w\|_1\lesssim\|w\|_{H^2}$.

For $D=\partial_x^\alpha$, $|\alpha|\le2$, $w=Dz$,
$G_D=[D,A^i]\partial_i z+D(Cz)$, the exact energy identity is
$$
 \frac{d}{dt}\int w^T S w\,dx
 =\int\big(w^T(\partial_t S-\partial_i(SA^i))w+2w^T S G_D\big)\,dx .
                                                                    \tag{4}
$$
A cutoff of radius $R$ costs $O(R^{-1}\|w\|_2^2)$ at infinity.
The highest commutator is
$$
 [\partial_l\partial_m,A^i]\partial_i z=
 (\partial_{lm}A^i)\partial_i z+
 (\partial_l A^i)\partial_{mi}z+(\partial_m A^i)\partial_{li}z .
$$
For $A_*=A^i-\mathsf A^i(0)$ the coefficient sum on one slice is
$$
 \sum_{j\ge0}\big(\|\partial_x^2 P_j A_*\|_3+
                         \|\partial_x P_j A_*\|_\infty\big)
 \lesssim\sum_{j\ge0}\mu_j^{-1/2}\mu_j^3\|P_jA_*\|_2
 \lesssim \|A_*\|_{H^3}.                                         \tag{5}
$$
Use Bernstein then Cauchy–Schwarz. In the first product use the
whole $\|\partial_x z\|_6\lesssim\|\partial_x^2 z\|_2$ by L28 §2,
in the others the full second derivative in $L^2$. The $L^2$
cost squares over the input blocks of $z$ by finite overlap
before the slice inequality. This includes high inputs returning
to the ball and all separated inputs without an output restriction.
One derivative on the commutator uses only the $L^\infty$ term.
Thus $\sum_D\|G_D\|_2\lesssim_M\|z\|_{H^2}$, including $D(Cz)$.

Summing (4) gives an absolute energy derivative bounded by $C(M)$
times the energy. Integrate in either direction and use (3)
again, with at most one spatial derivative, to get
$$
 \sup_I\big(\|z\|_{H^2}+\|\partial_t z\|_{H^1}\big)
       \le C(M)\delta\|h\|_{H^2}.                                \tag{6}
$$
This auxiliary bound uses up to four spatial derivatives of the
initial heights and three of the initial velocities in $M$.
It requires no derivative in the data parameter. The factor $C(M)$
in (6) would be an uncontrolled factor in (L29.1).

## 3. Differentiating the exact remainder

Write $H=H_q$, $a=a_q$, $\varrho=\varrho_q$ and
$$
 \mathcal P(w)=C_p a_w m^{-1}P_w,\qquad
 \mathcal A(w)=d\mathcal P_w=a_w C_p
 (m^{-1}-a_w^2(m^{-1}P_w)^{\otimes2})C_p^T=a_w H_w .
$$
The strong physical divergence equals
$\partial_\alpha\mathcal P^\alpha(q)$ by the constant chart.
In a physical weak integral $d\tau\,dx_{\rm ph}=a_0\,dt\,dx$.
The flux then has derivative $a_0\mathcal A(q)=\varrho a^2 H$.
For $dv=z$ set
$$
 \mathcal R=\mathcal P(q^+)-\mathcal P(q)-\mathcal A(q)z,\qquad
 \partial_\alpha(\mathcal A(q)^{\alpha\beta}z_\beta)
             =-\partial_\alpha\mathcal R^\alpha .                \tag{7}
$$
Both nonlinear divergences vanish. With $n=(-H^{00})^{-1/2}$,
$T=-nHdt$ and $\partial_t=nT+\beta_{\rm sh}$,
$\beta_{\rm sh}^i=n^2 H^{0i}$, the temporal row gives
$$
 \begin{aligned}
 \pi_v&=-\mathcal A(q)^{0\beta}z_\beta
  =a n^{-2}(z_{\rm t}-\beta_{\rm sh}^i z_i^{\rm sp})=(a/n)T(v),\\
 \pi_v-\mathcal R^0&=\Pi(q^+)-\Pi(q),\qquad
 \Pi(w)=-\mathcal P^0(w)=n_p a_w(P_w)_0,\\
 \partial_t(\pi_v-\mathcal R^0)&=
       \partial_i\big(\mathcal A(q)^{i\beta}z_\beta+\mathcal R^i\big).
 \end{aligned}                                                    \tag{8}
$$
The time flux in (7) is essential even with ordinary Cauchy data.

For every $\alpha=0,1,2,3$ symmetry of $d^2\mathcal P$ yields
$$
 \partial_\alpha\mathcal R
 =(\mathcal A(q^+)-\mathcal A(q))\partial_\alpha z+
   (\mathcal A(q^+)-\mathcal A(q)-d\mathcal A_q[z])\partial_\alpha q .
$$
All coefficient derivatives are bounded on the segment in §1.
Taylor's formula and (6) imply
$$
 \begin{aligned}
 \|\partial\mathcal R\|_{L^1_I L^2_x}
 &\lesssim\int_I
   (\|z\|_\infty\|\partial z\|_2+
                   \|z\|_\infty^2\|\partial q\|_2)\,dt\\
 &\le C(M)\delta^2\|h\|_{H^2}^2 .                                \tag{9}
 \end{aligned}
$$
Here $\|\partial_t q\|_2\lesssim\|\partial_x q\|_2$ by the solved
rows, and (6) controls $\partial_t z_{\rm t}=\partial_t^2 v$
as well as the mixed derivatives. This proves (L29.2) with the
supremum over $\theta$ outside the indicated norm.

## 4. The uniform first-order term

Take $g_*=\partial_x(F_0^1-F_0^0)$, curl free in $L^2$. The inverse
gradient $-i\xi^T\widehat g_*/|\xi|^2$ on $1/R<|\xi|<R$
gives $H^1$ primitives with gradients tending to $g_*$ in $L^2$.
By the slice Sobolev inequality they converge in $L^6$. Therefore
there is a unique constant $c_*$ with $F_0^1-F_0^0-c_*\in L^6$.
Use the **same** constant along the segment by setting
$$
 v=F_{\theta+\delta}-F_\theta-\delta c_* .
$$
It has $dv=z$ and $v(0)\in L^6$. Integrating $z_{\rm t}\in C(I,H^1)$
at fixed $x$ gives $v(t)\in L^6$ on every slice. Subtraction
depending on time would change (8).

With the upward normal the second form is $\Theta=a\partial q$.
The graph coordinates are harmonic and
$\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$
uses both indices raised by $H$. By L28 Lemma 2,
$(\square_{\mathbf g}+\mathcal V)a=0$. As $\varrho a=a_0$,
the normal field $Z=av$ has
$$
 \begin{aligned}
 \mathcal J Z&=(\square_{\mathbf g}+\mathcal V)Z
   =a\square_{\mathbf g}v+2H(da,dv)
   =\partial_\alpha(\mathcal A(q)^{\alpha\beta}z_\beta)
   =-\partial_\alpha\mathcal R^\alpha,\\
 \varrho^{-1}\partial_\alpha(\varrho a^2 H^{\alpha\beta}z_\beta)
   &=a\mathcal J Z .
 \end{aligned}                                                    \tag{10}
$$
In the first line use $\square_{\mathbf g}v=
\varrho^{-1}\partial_\alpha(\varrho H^{\alpha\beta}\partial_\beta v)$.
This fixes the sign and the density for the **strong** source.
On each slice
$$
 \|\partial q\|_3\lesssim\|\partial_x q\|_3
 \lesssim\sum_j\mu_j^{1/2-\gamma}\mu_j^{1+\gamma}\|P_jq\|_2
 \lesssim E,\qquad
 \|d(a^{\pm1})\|_3\lesssim (|p|+E)E .
$$
This includes time by the solved equation and uses the summable
square with $\gamma-1/2\ge1/6$. Hölder with the $L^6$ representative
and the product rule for $av$ and $a^{-1}Z$ give
$\|dZ\|_2\simeq\|z\|_2$ in all four slots. The constants allow no
dependence on $M$ or on height constants.

To check the multiplier in L28, for $G=dZ$ let
$S_{\alpha\beta}[G]=G_\alpha G_\beta-
\mathbf g_{\alpha\beta}H(G,G)/2$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta[G] e_0^\beta$.
Since $dG=0$, the time face and divergence in L16 Lemma 1 are
$$
 \begin{aligned}
 \varrho\mathfrak j^0 dx&=S[G](T,e_0)d\mu_g\simeq |G|^2dx,\\
 \partial_\alpha(\varrho\mathfrak j^\alpha)
 &=-\varrho\big(e_0(Z)(\mathcal J Z-\mathcal V Z)
                   +S^\alpha{}_\beta[G]\mathbf D_\alpha e_0^\beta\big).
 \end{aligned}
$$
The upper face is positive in increasing time, the lower negative,
and $dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
The stress sees only the symmetric deformation of $e_0$.
L13 Lemma 1 supplies the full $\mathbf D e$ including time for all
columns. Its projection increments cost, with $d_j=\|P_jq(t)\|_\infty$
and $b_j^*=\mu_j^{1/2}d_j$,
$$
 \sum_{j,k\ge0} d_j\min(\mu_j,\mu_k)d_k
    =\sum_{j,k\ge0} b_j^*2^{-|j-k|/2} b_k^*\lesssim B(t)^2 .
$$
The $k>j$ time input here is $\mathsf S_j(\mathsf A^i(q)\partial_i P_kq)$.
It costs $C\mu_j d_k$ by moving the derivative to the cutoff kernel
or to the coefficient, using $\|\partial_x q\|_3\lesssim E$
and the $O(\mu_j)$ kernel norm in $L^{3/2}$. A truncated slope
need not solve the equation. No frame or cutoff acts on (3) or (7).

Apply L28 (eq:jac-increment) with $K=J$, $s_0=0$ on **each** half.
The small mass from (2) bounds the current exponential and permits
the projected estimates for the two graph factors and $Z$ in L28
Lemmas 1 and 3. Their absorption coefficient is controlled by
$|J|^{2\gamma-1}H_\gamma(J)^2\lesssim E^2$ by L28 (eq:jac-prop).
The forced estimate starts with a finite derivative trace, a locally
smooth field up to the faces and the finite full source norm in (9).
No mass on the union of the two halves is assumed. Hence
$$
 \sup_I\|q_{\theta+\delta}-q_\theta\|_2
   \le C\delta\|h\|_2+C(M)\delta^2\|h\|_{H^2}^2 .                 \tag{11}
$$
For a finite partition of $[0,1]$ with positive steps $\delta_i$
and mesh $\omega$, telescope, take the triangle inequality in
$C(I,L^2)$ and sum (11). This gives
$$
 \sup_I\|q^1-q^0\|_2
 \le C\|h\|_2+C(M)\omega\|h\|_{H^2}^2
 \quad\Longrightarrow\quad
 \boxed{\ \sup_I\|q^1-q^0\|_2\le C\|h\|_2\ } .                   \tag{12}
$$
Send $\omega$ to zero for this fixed pair. There is no iteration
of $C$ in time. The last bound is uniform in $\gamma$, smooth
approximants satisfying (1), frequency cutoffs, mesh and choices of
height constants. For truncated initial slopes $\mathsf S_j q_*$,
each trace norm in (1) increases by at most
$\max(1,\|\chi\|_\infty)$ by Plancherel and commutation with $P_l$.
The spatial gradient remains curl free. One fixed reduction of the
initial threshold therefore permits (12) for all exact smooth
solutions from those traces. L27's regularized flows have a mixed
derivative defect and are outside this use of L28.

In physical variables $q_*=C_p^{-T}(f_1,\partial_{x_{\rm ph}}f_0)
\circ D_p^{-1}$, so $F_1=n_p^{-1}(f_1-\beta_p\cdot
\partial_{x_{\rm ph}}f_0)\circ D_p^{-1}$. On each slice
$d_Xf=C_p^T q(C_p X)$, $dx=\det D_p\,dx_{\rm ph}$,
$dt=n_p\,d\tau$. Thus
$$
 \sup_{|\tau|\le1/n_p}\|d_X(\phi^1-\phi^0)(\tau)\|_{L^2_{x_{\rm ph}}}
 \lesssim\|d_X(\phi^1-\phi^0)(0)\|_{L^2_{x_{\rm ph}}} .           \tag{13}
$$
Uniform singular value bounds in $\xi_{\rm ph}=D_p^T\xi_x$ give
finite overlap including the ball, preserving (1) up to fixed
factors in either direction. This also preserves the temporal
components, weighted trace, and the $L^1 L^2$ cost of the strong
source up to fixed factors.

## 5. A concentrated trace on a spatial tilt

Assume the plane family contains $p=(0,p_1,0,0)$ with $p_1\ne0$.
Set $\zeta=\ell_1=p_1/\sqrt{1+p_1^2}$ in the next two tests.
Here $n_p=1$, $\beta_p=0$.
Start with $q=0$, $F_0=0$, $F_1=w=A\psi(x)$ on the second graph,
where $\psi$ is real Schwartz with fixed annular Fourier support
and $\psi\partial_1\psi\not\equiv0$. At zero time its slope $z$
has zero spatial part, $\mathbf g_z$ has mixed entry $\zeta w$
in direction one and spatial block $I_3$. Thus
$H_z^{01}=-H_z^{00}\zeta w$. By the solved equation,
$$
 \partial_t z_{\rm t}=2\zeta w\partial_1 w,\qquad
 \partial_\alpha\mathcal R^\alpha(0,z)
     =-a_0 m^{\alpha\beta}\partial_\alpha z_\beta
     =2a_0\zeta A^2\psi\partial_1\psi                           \tag{14}
$$
on this slice. The source in (10) has the opposite sign.
L27 Lemma 3 gives a common short interval for small $A$ with
$\sup\|z\|_{H^4}=O(A)$. Differentiating the solved equation once
gives $\partial_t z=O_{H^3}(A)$ and $\partial_t^2 z=O_{H^2}(A)$.
As $d_z\mathcal R(0,z)=\mathcal A(z)-\mathcal A(0)$,
the time derivative of the divergence in (14) is $O_{L^2}(A^2)$.
Thus the divergence stays bounded below in $L^2$ by $c_1 A^2$
for $|t|\le c_2$ with $c_1,c_2>0$ independent of $A$.

For $R=2^j\ge2$, dilate the height to $R^{-1}F(Rt,Rx)$.
This preserves the equation and margin. Use the path from zero to
the velocity trace $A_R\psi(Rx)$ where
$$
 A_R=\eta R^{1/2-\gamma}
 \begin{cases}
  \sqrt\Delta &\Delta>0,\\
  (1+j)^{-1/2}&\Delta=0 .
 \end{cases}
$$
Only a bounded number of trace blocks meet this annulus.
The $H^{1+\gamma}$ norm costs $O(A_R R^{\gamma-1/2})$ and the
extra norm at equality costs $O(\sqrt{1+j} A_R R^{1/6})$.
Take $\eta$ small. For the first step $\delta$ of this path
use $A=\delta A_R$ in (14). Smooth uniqueness identifies the
scaled graph with L27's solution for $|t|\le c_2/R$.
With $z_R$ the resulting increment, on either half
$$
 \|\partial_\alpha\mathcal R^\alpha(0,z_R)\|_{L^1_J L^2_x}
   \gtrsim A^2 R^{-3/2},\qquad
 \|z_R(0)\|_2^2=A^2 R^{-3}\|\psi\|_2^2 .                         \tag{15}
$$
One derivative costs $R$, canceled by time length, and the
spatial $L^2$ scaling is $R^{-3/2}$. This rules out the squared
$L^2$ replacement by a factor growing as $R^{3/2}$, even if the
amplitudes are further decreased. At fixed $R$ it also excludes
$o_{\rm pair}(\delta^2)$ in general.

## 6. Uniformity of the step cost

There is a second distinction between (9) and (12). Even
$C\delta^2$ with only the common low norms in $C$ fails.
Fix $\gamma$, take $1+\gamma<\rho<2$, $R\to\infty$ dyadic,
$A=\eta R^{-\rho}$, $\delta=R^{-1}$, $r_1=d_1/R$ with fixed
small $d_1,\eta>0$. For $r=0,r_1$ put
$$
 \begin{gathered}
 c_r=(1+2\zeta r+r^2)^{-1/2},\qquad
 \xi_r=dx^1-c_rdt,\qquad \Phi_r=R(x^1-c_r t),\\
 G_r=r x^1+(A/R)\sin\Phi_r,\qquad
 w_r=A\cos\Phi_r,\qquad dG_r=r\,dx^1+w_r \xi_r .
 \end{gathered}
$$
These are exact perturbation heights on the tilt. Indeed
$H_{r\,dx^1} \xi_r=(c_r,c_r^2,0,0)^T$ is null for the base
metric, and $\mathbf g_{dG_r}$ maps that vector to
$(1+w_r(\zeta+r)c_r^2)\xi_r$. The factor is positive, so the
rank-one Hessian of $G_r$ has zero trace in the new inverse.
All perturbation slopes stay in the small coefficient ball.

Multiply both initial traces of $G_r$ by a common smooth compact
cutoff equal to one on $|x|\le4$, obtaining data $D_r$.
Use endpoints $D_0$ and $D_0+(D_{r_1}-D_0)/\delta$. The step
from $0$ to $\delta$ therefore lands exactly on $D_{r_1}$.
The initial heights differ at the endpoints by $d_1 x^1$ times
the cutoff. The velocity difference is a cutoff cosine with
amplitude $-A(c_{r_1}-1)/\delta=O(A d_1)$. Modulating a fixed
smooth compact profile costs $O(R^\rho)$ in $H^\rho$ by Fourier
translation. Both endpoint slopes cost $O_\rho(d_1+\eta)$ there.
The oscillatory parts tend to zero in every $H^{\rho'}$ with
$1+\gamma<\rho'<\rho$, controlling also $Z_*$ at equality by
the bounded weight $\sqrt{1+j}\,\mu_j^{5/3-\rho'}$.
Thus (1) holds for small fixed $d_1,\eta$, with converging pairs.

The two step solutions equal $G_0,G_{r_1}$ on
$|x|\le4-2|t|$. To check this local identification, subtract
the two smooth solved systems for each comparison on that
compact cone. The zeroth-order coefficient in (3) is bounded
there for fixed $R$. In (4) at order zero the side term in
direction $\sigma=\pm1$ is
$w^T(\sigma S A^i \omega_i-2S)w$ for exterior unit normal
$\omega$. It is nonpositive by continuity from the eigenvalues
$0,\pm1$ of $\mathsf A^i(0)\omega_i$, for small slopes.
Gronwall from zero difference proves slope agreement. Integrating
the time row proves height agreement. This uses no uniform
comparison on balls.

Inside this cone write $r=r_1$, $q=dG_0$, $v=G_r-G_0$.
Direct inversion gives
$H_q \xi_0=m^{-1}\xi_0/(1+\zeta w_0)$ and
$a_q=a_0/(1+\zeta w_0)$. Since
$\xi_r=\xi_0+(1-c_r)dt$ and $1-c_r=\zeta r+O(r^2)$,
$$
 \begin{aligned}
 H_q(\xi_r,\xi_r)&=2\zeta r+O(|r|(A+|r|)),\\
 H_q(da_q,dv)&=
 \frac{a_0\zeta A R\sin\Phi_0}{(1+\zeta w_0)^3}
                (r+(1-c_r)w_r).
 \end{aligned}
$$
Harmonicity and (10) now give the signed expansion
$$
 -\partial_\alpha\mathcal R^\alpha
 =2a_0\zeta ARr(\sin\Phi_0-\sin\Phi_r)
      +O(AR|r|(A+|r|)).                                          \tag{16}
$$
In fact $a_q H_q:\partial^2 v=-a_q AR\sin\Phi_r H_q(\xi_r,\xi_r)$
as $H_q(\xi_0,\xi_0)=0$. Both terms in (10) contribute.
For $1/4\le t\le1/2$ the phase difference is
$\zeta d_1 t+O(d_1^2/R)$. The sine difference has $L^2$
norm at least $c_\zeta d_1$ on $[-1/2,1/2]^3$, since the
cosine of the average phase has squared integral $1/2+O(R^{-1})$.
Consequently for large $R$ the full source norm is at least
$c_\zeta A d_1^2$, and its ratio to $\delta^2$ diverges as
$R^{2-\rho}$ or faster. Taking $\rho$ above any prescribed
$a<2$ also excludes a uniform quadratic bound in the step's
$H^a$ slope distance. This leaves the fixed-pair limit (12)
intact. The examples in §§5–6 use actual smooth graphs, and the
same ratios hold up to fixed constants by the physical change
of variables in §4.

## Scope and checks

The first comparison beyond this calculation is, for two
possibly different physical planes, $s,t\in[-1,1]$ in physical
time, $|t-s|<R$ and concentric balls,
$$
 \|d_X(\phi^1-\phi^0)(t)\|_{L^2(B_{R-|t-s|})}
 \stackrel{?}{\lesssim}
 \|d_X(\phi^1-\phi^0)(s)\|_{L^2(B_R)} .
$$
The cone in §6 proves only local agreement for a special
realization. (L29.3) is a separate summation from (12).
No uniqueness of rough competitors or unrestricted $s=8/3$
mass estimate follows here.

The comparison and concentration calculations were made before
consulting L9. The earlier audit agrees on the sufficiency of
$H^3$ in (6) and the
tilt in (14)–(15). Section 6 tests the additional question of
uniform step costs. Self-check here, fresh review pending.
The only analytic inputs beyond elementary estimates are the
listed manuscript modules. The work notes are cross-checks.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L29.md) | (L29.1)–(L29.2) | 9AED08E0C771 |
| [L13](../tex/frame.tex) | Lemma 1, eq:frame-convolution, eq:frame-recurrence | B24472725A08 |
| [L16](../tex/current.tex) | §1.1, Lemma 1, eq:cur-div | 726E074326D3 |
| [L27](../tex/construction.tex) | §1, eq:sm-solved, eq:sm-symmetric, Lemmas 3–4, §6.1 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | §§1–4, eq:jac-vertical, eq:jac-convert, eq:jac-increment | 6EC8BB96984C |
| [L27 result](L27-04-result.md) | (3) | BB5F7BAC5AE8 |
| [L28 vertical](L28-02-vertical.md) | (10)–(11) | BEFE629B3EA9 |
| [L28 result](L28-04-result.md) | (4) | 608F0808D9B4 |
| [L9 comparison](L9-02-comparison.md) | (1), (4)–(6) | 1EE5B2996E5D |
| [L9 audit](L9-03-audit.md) | (R6)–(R9) | 27CBEF976556 |
| [L9 result](L9-04-result.md) | (3) | D3BEFDE71535 |
