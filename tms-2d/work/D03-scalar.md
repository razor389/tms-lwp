# D03a · A scalar wave estimate at order zero

22 December 2026 · [Conventions](../notes/notation.md) · [One-forms](D01-forms.md) · [Propagation](D02-01.md)

## 1. The additional estimate

Work in the normalized graph chart of the conventions with a fixed plane in the
compact family $|p|\le A_1$, $Q_p\ge q_1>0$. Let $q=dF\in C_JH^\infty$ solve the
exact minimal graph equation on a closed interval $|J|\le1$ and assume
$$
 E=\sup_J\|q(t)\|_{H^{4/3}}\le e_*,
 \qquad \int_J B^2\,dt\le1,\qquad
 B^2=\sum_{l\ge0}2^l\|P_lq(t)\|_\infty^2.
$$
These assumptions follow on each half of the D02 lifespan for sufficiently small
$\|q(0)\|_{H^{4/3}}$. Write $H=H_q=\mathbf g^{-1}$, $\varrho=\sqrt{|\det\mathbf g|}$,
$dV_{\mathbf g}=\varrho\,dt\,dx$. All mixed norms use $dt,dx$, in that order.

Take $\lambda=2^j\ge2$, $r=\lambda^{-1}$, and a closed interval $I\subset J$ with
$$
 |I|,\ \int_I B^2\,dt\le\delta\lambda^{-1/3}.
$$
Use the order $\gamma=1/3$ throughout D01a–b. For sufficiently small $e_*,\delta$
we claim that every smooth scalar solution of $\square_{\mathbf g}z=0$ satisfies
$$
 \boxed{\quad \|P_jz\|_{L^4_D L^\infty_x}
 \lesssim W_\lambda(|D|)\sup_I\|z(t)\|_2,\qquad
 W_\lambda(d)=\lambda^{3/4}\min(1,(\lambda d)^{1/4}) .\quad} \tag{1}
$$
Here $D$ is any measurable subset of $I$ and the scalar input need not be localized.
The estimate is uniform in the interval, frequency, higher graph norms and the plane
family with the indicated bounds. We assume that the right hand side is finite.

Applying D01b (1) to $dz$ gives a derivative on the right. To remove it we construct
a different one-form. We differentiate the profile in the chord variables, keeping
the scalar undifferentiated. The main divergence term will cancel by harmonicity
of the ambient immersion in the integration variable.

## 2. The two derivatives of a chord

Use the frame $e$ of D01b §2, its coframe $e^a$, the partial frame $\widehat e=e^{(j)}(P)$
and the partial slope $v=S_jq(P)$. For $P=(t,x)$ and $R=(t',x')=P+h$ put
$$
 \pi=m^{-1}(E_v\widehat e)^T\bar m,\qquad
 r\vartheta=\pi(X(R)-X(P)),\qquad
 \epsilon_F=F(R)-F(P)-v(h).
$$
The projection $\pi$ takes ambient vectors to three frame components and
$\pi E_v=\widehat e^{-1}$. We use $\pi$ only in this part. The scalar momentum
in the next part will carry a subscript.

Write $h=(\tau,y)$ and restrict to $|h|\le C_0r$ inside $I$. Set
$$
 \mathcal A_r f(t)=r^{-1}\int_{I\cap\{|l-t|\le C_0r\}}f(l)\,dl,\qquad
 \mathcal B_r(t,t')=B(t)^2+B(t')^2+\mathcal A_r(B^2)(t).
$$
For fixed $R$ the center derivative, and for fixed $P$ the inverse metric in the
integration variable, satisfy
$$
\begin{aligned}
 e_b^P(r\vartheta^a)&=-\delta_b^a+O(r\mathcal B_r(t,t')),\\
 H(R)\big(d_R(r\vartheta^a),d_R(r\vartheta^b)\big)
    &=m^{ab}-n_\pi^a n_\pi^b,\qquad n_\pi=\pi\nu_{q(R)},\\
 |n_\pi|^2&\lesssim r\mathcal B_r(t,t'),\qquad
 \square_{\mathbf g,R}(r\vartheta^a)=0 .
\end{aligned}\tag{2}
$$
These are separate derivatives. A bound for a simultaneous derivative at the two
points alone would not give the first line.

Indeed the path estimates in D01b §3, obtained by moving first in time and then in space, give
$$
 |q(R)-v|+r^{-1}|\epsilon_F|
 \lesssim r^{1/2}(\mathcal A_r B(t)+B(t')).
$$
The ambient chord equals $E_v(h+U_v\epsilon_F)+a_v\nu_v\epsilon_F$.
In $(e_b\pi)(P)(X(R)-X(P))$, the tangential derivative of the partial lift
costs $CB(t)^2$ paired with a vector of size $Cr$. Its normal derivative costs
$Cr^{-1/2}B(t)$ paired with $a_v\epsilon_F$. This gives $O(r\mathcal B_r)$.
The other term is $-\pi E_{q(P)}e_b(P)$. The partial lift at level $j$ projects
to the $b$-th coordinate vector. For $l>j$, the projected increment at $P$ costs
$$
 C |q_l(P)|\big(|S_lq(P)-v|+|q_l(P)|\big).
$$
This follows from the lift increment and quadratic Gram correction of D01b §3,
using $\pi\nu_v=0$. Since $\sum_{l>j}\|q_l(t)\|_\infty\lesssim\sqrt r B(t)$,
the projected tail costs $Cr B(t)^2$. This proves the first line.

For the second line use the orthogonal decomposition
$E_{q(R)}H(R)E_{q(R)}^T=\bar m^{-1}-\nu_{q(R)}\nu_{q(R)}^T$
and $\pi\bar m^{-1}\pi^T=m^{-1}$. Smooth dependence of the normal gives
$|n_\pi|\lesssim |q(R)-v|$. Finally $\square_{\mathbf g}X=0$ since the graph
coordinates and $F$ are harmonic. The projection is fixed when differentiating in $R$.


## 3. A one-form with controlled divergence and curl

Write $Z_I=\sup_I\|z(t)\|_2$. If $|I|\le c_*^{-1}r$ or $|D|\le r$, spatial
Bernstein gives (1) directly, with a constant depending on the fixed $c_*$.
Otherwise use each closed half $I^\iota$ of $I$, with $\iota=1$ on the first
and $-1$ on the last. Take a smooth profile $K(\vartheta)$ supported in
$|\vartheta|\le H_0$, $\iota\vartheta^0\ge c_0>0$. Choose the box once for §4.
The identity $r\widehat e\vartheta=h+U_v\epsilon_F$ and $|q|+|v|\lesssim E$
place the support in $|h|\le C_0r$, $\iota\tau\ge c_0r/2$ for small $E$.
For $t\in I^\iota$ this puts $R$ strictly inside the time interval $I$ for
small $c_*$. Subscripts on $K$ denote ordinary profile derivatives. Form
$$
 g_a^K(P)=\int r^{-3}K_a(\vartheta)z(R)\,dV_{\mathbf g}(R),\qquad
 G^K=g_a^K e^a .
$$
Use the full coframe at $P$. We claim
$$
 \mathcal E_{I^\iota}(G^K)
 =\sup_{I^\iota}\|G^K\|_2+
 \|(\mathbf D^\alpha G^K_\alpha,dG^K)\|_{L^1_{I^\iota}L^2_x}
 \lesssim \|K\|_{C^2}Z_I . \tag{3}
$$

Differentiate at fixed $R$, with $K$ independent of the center. By (2)
$$
\begin{aligned}
 e_b g_a^K &=-\int r^{-4} K_{ab}(\vartheta)z(R)\,dV_{\mathbf g}(R)+R_{ba},\\
 |R_{ba}|&\lesssim\|K\|_{C^2}
 \int_{|h|\le C_0r,\ R\in I\times\mathbb R^2}
 r^{-3}\mathcal B_r(t,t') |z(R)|\,dR .
\end{aligned}
$$
The leading term is symmetric. In its trace use the exact scalar identity
$$
 r^2\square_{\mathbf g,R}K(\vartheta)
   =(m^{ab}-n_\pi^a n_\pi^b)K_{ab}(\vartheta).
$$
The left side pairs to zero with $z$ in $dV_{\mathbf g}$ by self-adjointness
and the support condition. In the integral we can therefore replace $m^{ab}$
by $n_\pi^a n_\pi^b$. Its size in (2) pays for the remaining $r^{-1}$.
The frame terms in divergence and curl cost $CB(t)^2|g^K|$ by D01b §2.

The undifferentiated bound follows by majorizing the kernel by
$C\|K\|_{C^1} r^{-3}\mathbf1_{|h|\le C_0r}$ and using translations.
For the errors, integrate first in $x$ in $L^2$, then in $t$ in $L^1$,
at each constant displacement. The integral of $\mathcal B_r$ where both
times are in $I$ costs $C\int_I B^2$. This proves (3). In particular D01b (1)
now applies on $I^\iota$ for **each fixed profile**.

## 4. Recovering a scalar spatial block

Take a nonnegative even unit mass bump $\eta$ supported in $|y|<1/4$ and
$\psi=-\Delta\eta$. Let $P_r^\psi z=\int\psi(y)z(t,x+ry)\,dy$.
At $P$, freeze $\Lambda=\widehat e m^{-1}\widehat e^T=H_v$. In dimensionless
coordinates $(\sigma,y)$ use the disk test of D01b §4 for $\psi$. Thus
$$
\begin{aligned}
 a_*&=\Lambda^{00},\qquad b_*^i=\Lambda^{0i}/a_*,\qquad
 C_*=(b_*b_*^T-(\Lambda^{ij}/a_*)_{ij})^{1/2},\\
 W^\psi_{\widehat e}
 &=\iota\mathbf1_{\iota\sigma>0}\chi_0(\sigma)
   \frac{\sigma}{2\pi a_*}\int_{|\zeta|<1}
 \frac{\psi(y-\sigma b_*+\sigma C_*\zeta)}{\sqrt{1-|\zeta|^2}}\,d\zeta,\\
 \Lambda^{\alpha\beta}\partial_{\alpha\beta} W^\psi_{\widehat e}
 &=\delta_0(\sigma)\psi-\Psi^\psi_{\widehat e}.
\end{aligned}
$$
Here $\chi_0$ equals one on $[-1,1]$ with support in $(-2,2)$. For either sign
$W$ is continuous with right-minus-left derivative jump $\psi/a_*$.
The smooth profile $\Psi$ is supported in $1\le\iota\sigma\le2$ with bounded
spatial support. These identities also hold with $\eta$ in place of $\psi$,
since the disk solution formula requires no mean condition.

For $t$ in the interior, test the scalar equation against
$r^{-1}W^\psi_{\widehat e}(h/r)$. This is legitimate by distributional
self-adjointness with smooth $z$ and compact support inside $I$, taking $c_*$
small enough. Harmonicity gives
$\square_{\mathbf g,R}=H^{\alpha\beta}(R)\partial_{R^\alpha R^\beta}$.
The jump, including the density relative to $dR$, is
$$
 r^{-2}\delta_0(\tau)\psi(y/r)\varrho(R)H^{00}(R)/H_v^{00}.
$$
On the support $|H(R)-H_v|+|\varrho(R)-\varrho(P)|\lesssim E r^\gamma$
by D01b (5) and the slope tail. Replace the jump coefficient by $\varrho(P)$.
For the regular Hessian the error from freezing costs $CE r^\gamma r^{-3}$
on the box, since all one-sided derivatives of the test up to second order
are bounded before scaling. Finally replace $h/r$ by $\widehat e\vartheta$
in $\Psi$ at cost $O(E r^\gamma)$ in the profile by the chord identity.
Using translations as before gives
$$
 \varrho(P)P_r^\psi z(P)
  =\int r^{-3}\Psi^\psi_{\widehat e}(\widehat e\vartheta) z(R)\,dV_{\mathbf g}(R)
    +\mathcal R(P),\qquad
 \|\mathcal R(t)\|_2\lesssim E r^\gamma Z_I . \tag{4}
$$
One can omit both time faces for the spacetime norm.

The disk test commutes with spatial derivatives. Define three scalar profiles,
indexed by $a$, for a matrix $M$ close to $I_3$,
$$
 K^{a}_{M}(\vartheta)
 =-\sum_{i=1}^2(M^{-1})^a{}_i
             (\partial_i\Psi^\eta_{M})(M\vartheta),\qquad
 \sum_{a=0}^2\partial_{\vartheta^a} K^{a}_{M}
 =\Psi^\psi_M(M\vartheta).
$$
They are smooth in the nine parameters of $M$ on a common support of §3.
Cut off smoothly in a small parameter cube about $I_3$, leaving all partial
frames unchanged, and periodize. The Fourier series reads
$$
 K^a_M=\sum_{\nu\in\mathbb Z^9} z_\nu(M)K^a_\nu,\qquad
 z_\nu(M)=\exp(ic\nu\cdot(M-I_3)),\qquad
 \sum_\nu\langle\nu\rangle\|K^a_\nu\|_{C^2}<\infty .
$$
Here $c$ is fixed by the cube. Twelve parameter derivatives suffice by
integration by parts. Expand (4) before using (3). After division by
$\varrho(P)$ the main term is a sum of coordinate components of $G^{K^a_\nu}$
multiplied by
$A_{a,\nu}^\alpha=\varrho^{-1}z_\nu(\widehat e)e_a^\alpha$ at $P$.
In particular no time derivative of $z_\nu(\widehat e)$ occurs.

On the rescaled support $1/2\le|\xi|\le2$ of $P_j$, the multiplier
$|\xi|^2\int\eta(y)\cos(y\cdot\xi)\,dy$ is bounded below. Divide the annular
symbol by it to obtain a fixed smooth output $Q_\lambda$ with
$P_j=Q_\lambda P_r^\psi$. For any of the coefficients $A$ above, D01b (5)
gives $\|A\|_\infty\lesssim1$ and $[A]_{C^\gamma_x}\lesssim E\langle\nu\rangle$.
The $L^2$ kernel moment of $Q_\lambda$ with weight $|y|^\gamma$ yields
$$
 \|[Q_\lambda,A]G\|_\infty\lesssim
 E\langle\nu\rangle\lambda^{1-\gamma}\|G\|_2.
$$
The remainder in (4) after division and projection costs
$CE\lambda^{1-\gamma}Z_I$ by Bernstein. Both errors fit (1), since
$\lambda^{1-\gamma}d^{1/4}\lesssim W_\lambda(d)$ for $0\le d\le1$
and $\gamma=1/3$. For the terms $A Q_\lambda G^{K^a_\nu}$ apply D01b (1)
and (3) on the indicated half with $D\cap I^\iota$. Sum the series absolutely
and combine the two halves to prove (1).

**Checks.** On the unperturbed plane $n_\pi=0$ and (4) has zero error.
For a local flat-base null graph $F=f(u)$ with $u=x^1-t$, take
$q(R)=s\,du$, $v=s_v\,du$. Then
$n_\pi=(s_v-s)\widehat e^{-1}m^{-1}du$ and the jump ratio of the time entries
is $(1+s^2)/(1+s_v^2)$. This checks the normal projection and illustrates
why the jump coefficient has to be retained. This null profile is a local
algebra check only.
