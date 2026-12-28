# D07d · A second proof at small widths

22 December 2026 · [First derivative argument](D07-angle.md) · [Mixed derivatives](D06-flow.md)

## 1. The smaller interval

We retain the hypotheses of D07a, including the precise correction
$c=Y(U_v)$ on the unit circle, $Y=d\mathcal U$, $U_v=H_v(\ell+v)$.
Here we verify D07b (1) directly on the coarse rays, without using
the corrected flow. We show again that
$$
 |\{\theta:|f(\theta)|\le\nu\}|
 \lesssim\min(1,\sqrt{\nu/S_0})\qquad\text{for every }\nu>0. \tag{1}
$$
This refinement is independent of the spacetime proof. The
estimate of the correction alone in D07a (4) leaves a possible
exceptional arc of length $O(\kappa)$ at very small widths.
We will control the second derivative there after a change of
weight. We use scaled mixed estimates of D06b, with no hypothesis
of a uniformly small second angular derivative.

Use $e=\varepsilon+\delta$, $\alpha=\varepsilon M^{-1/3}$,
$\kappa=\alpha\min(1,(MS_0)^{-1})$ and $z=\nu/S_0$ as in D07a.
Only $0<z<\kappa^2$ remains by D07a §4. Thus $\kappa>0$.
Only the interval
$$
 J=\{\theta\in[-\pi/3,\pi/3]: |p_\perp|\le C_* S_0\kappa\}
$$
requires attention, since D07a (6) already controls the two
exterior arcs. Suppose $J$ contains a point $\theta_*$ of
the strip. We have $\tau\simeq S_0$ and $|J|\lesssim\kappa$.

At $\theta_*$ the first row of D07a (3) gives
$|p_\parallel|\lesssim S_0\kappa$, hence $|d_0|\lesssim S_0\kappa$.
Since $|d_0'|\lesssim S_0$, this extends to the entire interval.
The second row of D07a (3) then bounds $|f'|$. Integrate from
$\theta_*$ to get
$$
 \sup_J(|d_0|+|f'|)\lesssim S_0\kappa,\qquad
 \sup_J|f|\lesssim S_0\kappa^2 . \tag{2}
$$
Constants here and below may depend on $C_*$, fixed in D07a
before the final choice of smallness. We will use
$$
 P=1+M|I|\lesssim M^{1/2},\qquad
 P\alpha^2\lesssim\varepsilon^2 M^{-1/6},\qquad
 MS_0\kappa\le\alpha . \tag{3}
$$
These inequalities follow from the frequency relation and the
length bound on the full interval.

## 2. The differentiated label matrix

Write $\mathsf B=B^*=\partial_x Z$ in label-first order,
with $Z=\partial_\eta\mathcal U$ on the unit circle. Primes on
fields denote angular derivatives at fixed spacetime coordinates.
Define
$$
 \mathsf A=\mathsf B'\mathsf B^{-1},\qquad
 \mathcal T=\partial_t+w\cdot\partial_x .
$$
We first establish
$$
 |\mathsf A|\lesssim P\delta,\qquad
 |\partial_x\mathsf A|\lesssim MP\delta,\qquad
 |\mathcal T\mathsf A|\lesssim Me . \tag{4}
$$
The first two inequalities are D06b (1) through one label
and one spatial derivative, since $\mathsf B=I_2+O(\delta)$.
For the transport derivative, write $G=\partial_x w$.
Then $\mathcal T\mathsf B=-\mathsf B G$. Differentiate this
identity in angle, commute through $\mathcal T$ and
differentiate the inverse. The terms containing $\mathsf B' G$
cancel, giving
$$
 \mathcal T\mathsf A=-\mathsf B G'\mathsf B^{-1}
       -\big(w'\cdot\partial_x\mathsf B\big)\mathsf B^{-1}.
$$
Here $|\partial_x\mathsf B|\lesssim M\delta$ and
$|\partial_t\mathsf B|\lesssim M\delta+E_1\lesssim Me$.
The Hamiltonian formula $w=\partial_\zeta\mathcal H(v,Y_{\rm sp})$
in D06b (2) gives
$$
 w'=\partial_{\zeta\zeta}^2\mathcal H(v,Y_{\rm sp})\mathsf B^T\omega',
 \qquad |d w'|\lesssim Me .
$$
Indeed $|dv|+|dY|\lesssim E_1\lesssim Me$ by D06a (2), (7)
and D06b (1), and the momentum stays on a compact annulus.
In particular $|G'|\lesssim Me$. This proves (4) without a
factor $P$ in the transport estimate.

## 3. A cancellation between the endpoints

Let subscripts $t,s,0$ on fields denote evaluation at $(t,x)$,
$(s,y)$ and $(s,X(s))$ respectively, at the current label.
Here $X$ is the coarse ray of D07a, so $X(s)=y+d_0$.
By transport of $Z$, differentiation at the moving foot gives
$$
 (\Delta Z)'-\mathsf A_s\Delta Z
   = \mathsf B_0 d_0' + E_Z,\qquad
 |E_Z|\lesssim MP\delta |d_0|^2 . \tag{5}
$$
Indeed the derivative of the endpoint contributes
$\mathsf B_0 d_0'$. The remaining difference of the two partial
label derivatives at time $s$, less $\mathsf A_s\Delta Z$, is
$$
 \int_0^1 (\mathsf A(s,y+r d_0)-\mathsf A_s)
                  \mathsf B(s,y+r d_0)d_0\,dr .
$$
This proves (5) using the spatial estimate in (4).

Set $W=U_v^{\rm sp}-U_v^0 w$, $H_1=h W$. By D06c (1)
$\widehat Z=\partial_\eta(\mathcal U+h\mathcal C)=Z+\mathsf B H_1$.
Subtracting the same matrix contribution as in (5) gives exactly
$$
 (\Delta(\mathsf B H_1))'-\mathsf A_s\Delta(\mathsf B H_1)
 =(\mathsf A_t-\mathsf A_s)\mathsf B_t(H_1)_t+
                              \Delta(\mathsf B H_1') .
$$
We have $|H_1|\lesssim\alpha/M$ and $H_1'=-h U_v^0 w'$.
The last term on the right is $O(\alpha S_0)$ by integrating
along the straight spacetime segment. In fact $|dh|\lesssim\alpha$
and the other factors and their spacetime derivatives are
bounded by $C$ and $CMe$, respectively. For the first term
compare along the ray and then on the spatial segment at $s$.
By (4),
$$
 |\mathsf A_t-\mathsf A_s|\lesssim Me\tau+MP\delta |d_0|.
$$
Combining with (5) and $d_0'=-\tau\omega'+O(e\tau)$ yields
$$
 (\Delta\widehat Z)'-\mathsf A_s\Delta\widehat Z
       =-\tau\omega'+O(e S_0)\quad\text{on }J . \tag{6}
$$
Indeed the two errors containing $P$, divided by $S_0$, cost
at most $C\delta(MP S_0\kappa^2+P\alpha\kappa)$.
This is bounded by $C\delta P\alpha^2$ by (2)–(3).
The large factor occurs with two small factors.

## 4. Determinant and the sign of the derivative

Let $j_s=\det\mathsf B_s$, positive and comparable to one.
By homogeneity $\omega^T\mathsf B=Y_{\rm sp}^T$ and
$(Y_{\rm sp}^T)'=(\omega')^T\mathsf B$. Hence
$\omega^T\mathsf B'=0$ and $\omega^T\mathsf A=0$.
The two-dimensional trace in the frame $(\omega,\omega')$ gives
$$
 \omega'\cdot\mathsf A_s\omega'
   =\operatorname{tr}\mathsf A_s=j_s'/j_s .
$$
Euler's identity gives $\Delta\widehat Z=f\omega+f'\omega'$.
Consequently (6) yields the scalar identity with error
$$
 j_s\left(\frac{f'}{j_s}\right)'
 =-\tau+O(e S_0)+(\omega'\cdot\mathsf A_s\omega-1)f .
$$
On $J$ the last term has size at most
$C(1+P\delta) S_0\kappa^2\lesssim e^2 S_0$ by (2)–(4).
Since $\tau\simeq S_0$, we have
$(f'/j_s)'\le-c S_0$ throughout $J$.

The part where $|f'/j_s|\le\sqrt{S_0\nu}$ is one interval
of length at most $C\sqrt z$, possibly empty. On either remaining
interval $f'$ has constant sign and size at least
$c\sqrt{S_0\nu}$. Its strip has length at most $C\sqrt z$.
This proves (1). The determinant removed the potentially large
coefficient of $f'$ without a second derivative of the rough tail.
