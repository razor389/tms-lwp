# L48-01 · Both Cauchy rows at an arbitrary time

26 December 2026 · [Card](L48.md) · [Integrated edition 06](../review/2026-12-26-publication-06.html)

**Verdict.** The fixed-time estimates and the stated lift follow
from §§1–8, including the weighted bound on the whole complement.
This is an independent derivation with the checks below. The
one-form comparison was consulted only after the derivation.

## Inputs and interval

Use the smooth exact graph, plane chart and physical slices of
[§2](../publication/sections/geometry.tex), (2.2)–(2.4), (2.10)–(2.11).
Thus $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$, $5/3\le r=1+\gamma\le7/4$, $E=\sup_J\|q\|_{H^r}$
small. Put $M=2^k\ge1$, $A=\mathsf S_kF$, $v_{\rm c}=dA$, $h=F-A$.
For both slopes $v=q,v_{\rm c}$ we have $Q(p+C_p^Tv)\ge3Q_p/4$.
On a closed $I\subseteq J$ of length $d>0$ use
[§7](../publication/sections/rays.tex), (7.1)–(7.6), and
[§8](../publication/sections/operators.tex), (8.1)–(8.7). In particular
$$
 \lambda=2^j\ge\max(2,M),\quad
 \mathcal J=M^{-1}\int_I\Lambda_k^2\,dt,\quad
 U=M^2d/\lambda,\quad \mathcal V=(\lambda/M)\mathcal J,\quad
 D=\sqrt{U\mathcal V},\quad
 M\mathcal P_M/\lambda=M/\lambda+U\le C_0 .
$$
Require $D$ small. Fix one $t_*\in I^\circ$ with
$d\Lambda_k(t_*)^2\le2M\mathcal J$ and keep the original parameters
on restrictions. Write $\Lambda=\Lambda_k$ and
$R=\Lambda+\Lambda(t_*)+M\mathcal J$. Constants allow $A_1,q_1,C_0$
and fixed cutoffs and annuli. They are uniform in the scales, the
time, the anchor, higher graph norms and the two signs.
Neither $\mathcal V$ nor $\mathcal I(q,I)$ needs to be small here.

The aperture $\min(1,(\lambda d)^{-1/2})$ corresponds to transverse
radius $\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0}M^{-1}$.
The proof uses the entire sphere. The smooth factors have the scaled
label derivatives of (7.10)–(7.11), hence (8.7) with
$m_*\partial_\xi=(\lambda/\mathcal P_M)\partial_\xi$ on fixed annuli.
This controls the nine scaled derivatives in (8.4) since $M/m_*\le C_0$.

## Exact rows and product

Use (7.19), (7.21)–(7.22) with $L'=H_{v_{\rm c}}du$ future,
$b^{-1}=-T_{v_{\rm c}}u$, $bL'=T_{v_{\rm c}}+N_{v_{\rm c}}$
and $c=(\ell+v_{\rm c})(L')$. For $\rho=|\xi|$,
$\zeta=\xi/\lambda$, $\epsilon=\pm1$ take
$$
 (\Psi_\epsilon,C_\epsilon)=\epsilon\rho(u,c)(t,x,\epsilon\xi/\rho),
 \qquad \Phi_\epsilon=\Psi_\epsilon+h C_\epsilon .
$$
The smooth real radial $\vartheta(\zeta)$ has compact annular
support away from zero and equals one on
$\mathcal B=\{b_0\le|\zeta|\le b_1\}$, $0<b_0<b_1$.
Use $\mathcal T^\epsilon=\mathcal T_1^\epsilon$ of (8.5) with
$e^{\mathrm i\Phi_\epsilon}$, factor $(2\pi)^{-3/2}$ and
$d\xi=\rho^2\,d\rho\,d\omega$. For $f\in L^2_\xi\oplus L^2_\xi$
put
$$
 \psi_f=\lambda^{-1}\sum_\epsilon\mathcal T^\epsilon[\vartheta]f_\epsilon,
 \qquad \mathcal A_t f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(t),
 \qquad \mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f(t)).
$$
All rows use $dx$ and positive component norms. With $\alpha=0,1,2,3$
write $\kappa_0=-1$, $\kappa_i=\mathrm i$. Differentiation under the
integral is local by smoothness and $L^1$ on the compact label support.
The contribution of one sign to derivative row $\alpha$ is exactly
$$
 \frac{\kappa_\alpha}{\lambda}
 \left(\mathcal T^\epsilon[\vartheta\partial_\alpha\Psi_\epsilon]
 +(\partial_\alpha h)\mathcal T^\epsilon[\vartheta C_\epsilon]
 +h\mathcal T^\epsilon[\vartheta\partial_\alpha C_\epsilon]\right) f_\epsilon .
$$
The amplitude $\vartheta$ is independent of spacetime. Keep $h,dh$
outside these operators, including at a slice where $h=0$.

Let $\mathcal B_t^0,\mathcal A_t^0$ denote the sums with **the same
corrected phase** and column amplitudes $\vartheta s_\epsilon$,
$\vartheta r_\epsilon$, respectively, where
$$
 r_\epsilon=(1,\epsilon|\zeta|)^T,\qquad
 s_\epsilon=(1,\epsilon|\zeta|,\mathrm i\zeta)^T .
$$
By (8.7), in $|\cdot|_{9,M}$ the differences
$\vartheta(d\Psi_\epsilon-(-\epsilon\rho,\xi))/\lambda$ cost
$O_\vartheta(E+D)$, and $\vartheta C_\epsilon/\lambda$,
$\vartheta dC_\epsilon/\lambda$ cost $O_\vartheta(1)$,
$O_\vartheta(R)$. The profile derivatives cost powers of
$M/\lambda\le1$. Applying the first bound of (8.6) and then
(7.2), (7.6) gives
$$
 \|\mathcal B_t^0\|\lesssim_\vartheta 1,\qquad
 \|\mathcal B_t-\mathcal B_t^0\|
 \lesssim_\vartheta E+D+\Lambda/M+\Lambda R/M^2
 \lesssim_\vartheta E+D .
$$
This bounds $\mathcal B_t$ itself and both truncations to the first
two rows in operator norm, with all spatial outputs.

With the first slot conjugated, the adjoint of a column on compact
tests $g$ is
$$
 (\mathcal T^\epsilon[\sigma]^*g)(\xi)
  =(2\pi)^{-3/2}\int e^{-\mathrm i\Phi_\epsilon(t,y,\xi)}
                   \sigma(t,y,\xi)^*g(y)\,dy .
$$
Here the amplitudes are evaluated on the slice. Exterior multiplication
passes to its conjugate on the test. This is a Lebesgue adjoint with
no graph density. Fubini on compact tests and bounded extension give
$$
 \begin{aligned}
 \mathcal B_t\mathcal A_t^*
 &=\mathcal B_t^0(\mathcal A_t^0)^*+O_{2\to2,\vartheta}(E+D)\\
 &=\sum_\epsilon\mathcal K_1^\epsilon[
       \vartheta^2 s_\epsilon r_\epsilon^*]+O_{2\to2,\vartheta}(E+D).
 \end{aligned}
$$
Only equal signs pair by the direct sum. Apply the last bound of
(8.6) to each smooth profile through order ten and use
$\tau\lesssim E M^{1/2-\gamma}$ from (8.3). The odd terms cancel.
Hence, uniformly on $I$,
$$
 \|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|
 \le\eta_*=C_\vartheta(E+D),\qquad
 \mathcal M(\zeta)=2\vartheta^2
 \begin{pmatrix}1&0\\0&|\zeta|^2\\ \mathrm i\zeta&0\end{pmatrix}.
$$

## Continuity through both faces

For smooth compact label tests write the exponential as
$e^{\mathrm i x\cdot\xi}e^{\mathrm i(\Phi_\epsilon-x\cdot\xi)}$.
At fixed scales all frequency derivatives through order two of
$\Psi_\epsilon-x\cdot\xi$ are bounded uniformly in $x,t$ by
integrating $\partial_t\Psi_\epsilon$ from $t_*$ using (8.7).
The same boundedness holds for $h C_\epsilon$ and for the row
amplitudes by (7.2), (8.7). Integrating by parts with
$1-\Delta_\xi$ gives an $L^2_x$ majorant $C_f(1+|x|^2)^{-1}$
for every row, with a scale-dependent constant only in this
continuity argument. Dominated convergence and density using the
uniform row bound give strong continuity for every $f$. Thus
$\psi_f\in C(I,H^1)\cap C^1(I,L^2)$ by the time derivative identity,
with inward derivatives on the faces. Local smoothness of $d\psi_f$
also follows directly by differentiating the compact integral.
For adjoints first take compact spatial tests, use dominated
convergence on the fixed label support, then use density.

## Inversion at $v\in I$

Let $\Pi_l$ be the sharp spatial projection to $\xi/\lambda\in\mathcal B$
in $l$ components. Put $Y=\operatorname{ran}\Pi_2$,
$\beta=\min(1,b_0)$ and $D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on
$Y$. Assume $\eta_*\le\beta^2$. For any $v$, including either face,
the product bound on the first two rows implies on $Y$
$$
 \mathcal G_v=\Pi_2\mathcal A_v\mathcal A_v^*\Pi_2
 =2D_0^2+\mathcal R_v,\qquad
 \|\mathcal R_v\|\le\eta_*,\qquad \mathcal G_v\ge\beta^2 I_Y .
$$
For $d_v=(\lambda w_0,\mathrm i w_1)\in Y$ the solution is
$$
 z_v=\mathcal G_v^{-1}d_v
   =(2 I_Y+D_0^{-2}\mathcal R_v)^{-1}D_0^{-2}d_v,\qquad
 f_v=\mathcal A_v^*\Pi_2 z_v .
$$
The order follows by factoring $D_0^2$ on the left.
The Neumann series and coercivity give, even at equality,
$$
 \|z_v\|\le(2-\beta^{-2}\eta_*)^{-1}\|D_0^{-2}d_v\|
 \le\|D_0^{-2}d_v\|,\qquad
 \|f_v\|^2=\langle z_v,\mathcal G_v z_v\rangle
 \le\beta^{-2}\|d_v\|^2 .
$$
This lift has minimum norm since it solves
$\Pi_2\mathcal A_v f_v=d_v$ orthogonally to $\ker(\Pi_2\mathcal A_v)$.
The inverse is strongly continuous by the difference of inverses
identity, strong continuity of both factors and the uniform bound.
In particular continuous band data give continuous lifts for this
fixed phase family.

Spatial differentiation commutes with the projection on $H^1$.
Also $(1-\Pi_5)\mathcal M(D_x/\lambda)\Pi_2=0$. It follows that
$$
 \Pi_5\mathcal B_v f_v=(d_v,\partial_x w_0),\qquad
 \|(1-\Pi_5)\mathcal B_v f_v\|\le\eta_*\|D_0^{-2}d_v\|.
$$
This includes the ball and all high returns. The sharp projection
enters only after the smooth product estimate. No projection of
the evolving wave is needed.

For real data use the antiunitary involutions
$(\mathsf J f)_\epsilon(\xi)=\overline{f_{-\epsilon}(-\xi)}$
and $\mathsf J_2(z_0,z_1)=(\bar z_0,-\bar z_1)$ in physical space.
Since $\Phi_{-\epsilon}(t,x,-\xi)=-\Phi_\epsilon(t,x,\xi)$ and
$\vartheta$ is real and even, $\psi_{\mathsf J f}=\overline{\psi_f}$.
Thus $\Pi_2\mathcal A_v\mathsf J=\mathsf J_2\Pi_2\mathcal A_v$.
Real $w_0,w_1$ give $\mathsf J_2d_v=d_v$, so uniqueness of the minimum
norm lift gives $\mathsf J f_v=f_v$ and a real wave.

## Adversarial checks and downstream use

On any plane $q=0$, including tilted $p$, the minimum norm labels on
the band are
$$
 f_{v,\epsilon}(\xi)=\tfrac12 e^{\mathrm i\epsilon(v-t_*)\rho}
       (\lambda\widehat w_0+\epsilon|\zeta|^{-1}\mathrm i\widehat w_1)
$$
and vanish elsewhere. The gradient has the required positive spatial
sign and leakage is zero. One sign alone gives rank one for the two
rows. A velocity datum concentrated near $b_0$ costs order $b_0^{-1}$
as $b_0$ decreases. A profile discontinuous at either band edge lacks
the $C^{10}$ input to (8.6). At a general $t_*$ only $\Psi_\epsilon$
starts at $x\cdot\xi$. Discarding $hC_\epsilon$ in the exponential
would require a smallness that (7.2) does not supply for large
$\lambda/M$. For a local parallel profile as at the end of §7,
$c=0$ along that direction and the row formula leaves the flat
derivatives there.

In [the one-form comparison](../tex/transfer.tex), 25 December 2026,
§3, lines 454–552, take $b_0=a<1/4$, $b_1=b'>4$.
On a half $P^\iota$ with $a\lambda |P|\ge1$ the chosen curl time
$s$ need not be the anchor. Its band data satisfy
$\|d_s\|\lesssim a^{-1}E_G(P)$, so
$$
 \|f_s\|\lesssim a^{-2} E_G(P),\qquad
 \|d\psi_{f_s}(s)-(w_1,\partial_x w_0)\|
 \lesssim a^{-3}\eta_* E_G(P).
$$
These bounds suffice. The transverse error before the lift costs
at most $4\mathcal F_{G_*}(P^\iota)$, preserving the
band-independent source constant. Short pieces use Bernstein.
For the residual, [§3, (3.2)](../publication/sections/energy.tex)
can be applied in either direction since
$\mathfrak L(d\psi)=(\square_{\mathbf g}\psi,0)$.

The first extra estimate outside this derivation is
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \ \lesssim_\vartheta\ (D+\mathcal V)\|f\| .
$$
It requires the separate forcing calculation. Even with it, the
second line of the comparison requires the angular observation
estimate. Conditional on those inputs each long half uses one independent
lift of the actual trace, paying the original $I$ budget. With $N_{\rm cut}$
equal-source pieces, square summation gives $\sqrt{2N_{\rm cut}}$ for a
uniform error and $\sqrt{2/N_{\rm cut}}$ for a source divided by $N_{\rm cut}$.
The source coefficient is independent of the band, so choose $N_{\rm cut}$,
then the band, then the small thresholds including $\eta_*\le a^2$.
There is no iteration of the lift norm. For separate optical intervals
at fixed $M,\lambda$, the cost $U+\mathcal V+\mathcal I$ is additive
and absolutely continuous. Cutting at cost $\alpha>0$ therefore
uses at most $1+(U+\mathcal V+\mathcal I)/\alpha$ pieces, regardless
of concentration. Each such new family needs its own admissible
anchor. This does not prove the optimized frequency count.
