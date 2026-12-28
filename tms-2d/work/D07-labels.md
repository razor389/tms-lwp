# D07b · Transport of the corrected labels

22 December 2026 · [First derivative proof](D07-angle.md) · [Phase identities](D06-correction.md)

## 1. A stronger statement

Under the same assumptions as D07a, the estimate extends to every
positive width,
$$
 |\{\theta:|f(\theta)|\le\nu\}|
 \lesssim\min(1,\sqrt{\nu/S_0}),\qquad \nu>0 . \tag{1}
$$
We use the precise form of $hc$. The operator estimate in D07c
can be read independently using just D07a. A second verification
of the small widths is given in D07d.

Extend the correction homogeneously to
$\widetilde{\mathcal U}=\mathcal U+h\mathcal C$, where
$\mathcal C=Y(U_v)$ and $Y=d\mathcal U$ as in D06b.
By D06c (1), on the unit circle the corrected labels have the form
$$
 \widehat Z=\partial_\eta\widetilde{\mathcal U}
   =Z+h B^* W,\qquad W=U_v^{\rm sp}-U_v^0 w .
 \tag{2}
$$
The columns of $\widehat B=\partial_x\widehat Z$ are spatial
derivatives, as for $B^*=\partial_x Z$. We will show that
$\widehat Z$ is transported by a velocity $\widehat w$ with
$$
 |\widehat B-I_2|\lesssim e,\qquad
 \|\widehat w-\omega\|_{C^1_\theta}\lesssim e,\qquad e=\varepsilon+\delta .
 \tag{3}
$$
The velocity is defined by transport of labels. No null condition
for $(1,\widehat w)$ is asserted.

## 2. The large angular factor

Let $G=\partial_x w$, $\mathcal T=\partial_t+w\cdot\partial_x$,
$P=1+M|I|$, $r_0=eM^{-1/3}$. We have
$$
 |dh|+M|h|+E_1/M\lesssim r_0,\qquad
 P\lesssim M^{1/2},\qquad P r_0^2\lesssim e^2 M^{-1/6} .
 \tag{4}
$$
Use D06a (2), (7), $M\le\lambda^{2/3}$ and
$|I|\le\delta\lambda^{-1/3}$. In particular $Pr_0$ itself
could be large. Here and below $d$ denotes spacetime
differentiation, while a prime denotes the angular derivative
at a fixed spacetime point.

We need only the following coefficient estimates,
$$
\begin{aligned}
 |W|+|W'|+|w'|&\lesssim1,\\
 |dW|+|G|+P^{-1}(|dW'|+|G'|)&\lesssim E_1,\\
 |B^*-I_2|+P^{-1}|(B^*)'|
   +M^{-1}(|\partial_x B^*|+P^{-1}|\partial_x(B^*)'|)
   &\lesssim\delta .
\end{aligned} \tag{5}
$$
For the first line use D06c §1. The second follows by the chain
rule for $W$ and D06b §5, which controls $\partial w$, including
time, with one scaled label derivative. In fact $dU_v$ costs
$O(A)$ and is independent of $\eta$. The third line is D06b (1)
through total order two. Here $P^{-1}\partial_\theta$ is a
bounded combination of scaled label derivatives at the unit circle.

Factor $\widehat B=B^*(I_2+E)$, where the $k$th column of $E$ is
$$
 E_{\cdot k}=W\partial_{x^k}h+
 h\big((B^*)^{-1}(\partial_{x^k} B^*)W+\partial_{x^k}W\big).
$$
Equations (4)–(5) give $|E|\lesssim r_0$, $|E'|\lesssim P r_0$.
This proves the first bound in (3). For the velocity, apply the
coarse transport first. The identity $\mathcal T B^*=-B^*G$ gives
$$
 \mathcal T\widehat Z=B^* R_1,\qquad
 R_1=W\mathcal T h+h(\mathcal T W-GW) .
$$
Here $|R_1|\lesssim r_0$ and
$$
 |R_1'|\lesssim r_0+|h| P E_1\lesssim r_0+P r_0^2 .
$$
Indeed $(\mathcal T h)'=w'\cdot\partial_x h$ and
$(\mathcal T W)'=\mathcal T W'+w'\cdot\partial_x W$.
The exact velocity solving
$(\partial_t+\widehat w\cdot\partial_x)\widehat Z=0$ is
$$
 \widehat w=w-(I_2+E)^{-1}R_1 . \tag{6}
$$
The factor $B^*$ cancels before differentiation. Differentiating
the inverse now costs $C|E'|\,|R_1|\lesssim P r_0^2$.
Thus $\|\widehat w-w\|_{C^1_\theta}\lesssim r_0+P r_0^2$.
Together with D06c §1 this proves (3). This calculation
uses no quantitative bound on second derivatives of $h$.

## 3. The corrected ray and its angular derivative

For each fixed label and time, $\widehat Z$ is a global
diffeomorphism of the spatial plane. Indeed
$\|\widehat B-I_2\|_\infty<1/2$ by (3), so inversion amounts to
solving a contraction on $\mathbb R^2$. The invertible derivative
gives smooth dependence on time and label. Define $p_l$ by
$$
 \widehat Z(l,p_l,\omega)=\widehat Z(t,x,\omega),\qquad s\le l\le t .
$$
Smoothness at each fixed cutoff permits differentiation, including
one-sided differentiation at the faces. The transport equation gives
$\dot p_l=\widehat w(l,p_l,\omega)$, $p_t=x$. To estimate
$p_s'$ without using the spatial gradient of $\widehat w$,
differentiate the transport equation at fixed spacetime points,
$$
 (\partial_t+\widehat w\cdot\partial_x)\partial_\theta\widehat Z
                      =-\widehat B\,\partial_\theta\widehat w .
$$
Integrate along $p_l$ and differentiate the defining label
identity at $s$. This gives exactly
$$
 \widehat B(s,p_s,\omega)p_s'
 =-\int_s^t\widehat B(l,p_l,\omega)
                   \partial_\theta\widehat w(l,p_l,\omega)\,dl .
 \tag{7}
$$
Consequently
$$
 p_s=x-\tau\omega+O(e\tau),\qquad
 p_s'=-\tau\omega'+O(e\tau).
$$
No change of graph foliation is involved. All curves are
parametrized by the same coordinate time.

## 4. The strip at a shifted pole

The homogeneous phase gives
$f=\omega\cdot\Delta\widehat Z$ and
$f'=\omega'\cdot\Delta\widehat Z$. By the defining identity in §3,
$$
 \Delta\widehat Z=
 \left(\int_0^1\widehat B(s,y+l(p_s-y),\omega)\,dl\right)(p_s-y).
$$
This is D07a (3) with $d_0$ replaced by $p_s-y$, the averaged
matrix within $O(e)$ of identity, and **zero** remainder in
both scalar components. Thus D07a §4 applies with $\kappa=0$,
giving (1). To make the estimate at a double zero explicit, let
$R\ge\tau/2$ and suppose the central arc meets the small strip.
There $\widehat p_\perp=\omega'\cdot(p_s-y)$ has derivative
$\le-R/4$ and exactly one zero $\theta_0$. With the new
coefficients in D07a (6) we have
$$
 (\mu f)'=\mu m_*\widehat p_\perp,\qquad
 \mu\simeq1,\quad m_*\simeq1 .
$$
For two strip points on the same side of $\theta_0$ integrate
between them. The integral of $|\theta-\theta_0|$ is at least
half the squared separation, so
$$
 c S_0|\theta_2-\theta_1|^2
 \le|\mu(\theta_2) f(\theta_2)-\mu(\theta_1) f(\theta_1)|
 \le C\nu .
$$
This bounds the diameter on either side at every positive width.

A double zero $f=f'=0$ occurs exactly when $p_s=y$, by
invertibility of the average. At such a point $\tau>0$ since
$S_0>0$. Differentiating the label identity at the coincident
positions and using (7) gives
$$
 f''=\omega'\cdot\widehat B(s,p_s,\omega)p_s'
        =-\tau+O(e\tau).
$$
This identity at a zero is a check on the sign and strength of
the estimate. The proof did not assume a uniform bound on
$f''$ over the whole circle.

## 5. Why the form of the correction matters

**An arbitrary small perturbation.** For the flat phase take
$x-y=\tau(1,0)$, $\tau>0$, and add to $u$ the function
$$
 (t-t_*)(1-\cos\theta)\chi_0(\theta/\gamma_0).
$$
Here $\chi_0$ is smooth, equals one on $[-1,1]$ and vanishes
outside $[-2,2]$, with $0<\gamma_0\ll1$. Extend the angular
function periodically. Its spacetime differential has angular
$C^1$ norm $O(\gamma_0)$, yet the corrected difference vanishes
on $|\theta|\le\gamma_0$. Thus a small first derivative bound
alone leaves room for a flat interval of zeros. This example
tests the size estimate only. It imposes no graph identity such as (2).

**A tilted null wave.** In the normalized chart take
$\ell=(0,0,\ell_2)$, $0<|\ell_2|<1$, and
$F=h=H(-t-x^1)$ with $H(r)=\rho\sin(\mu r)/\mu$,
$\mu>2M$, $|\rho|\ll1$. Then $a=0$ and the profile is
minimal since $dr=d(-t-x^1)$ is null also for $H_q$.
Indeed $\mathbf g_q((1,-1,0),\cdot)=dr$.
Now $c=\ell_2\omega_2$ and, with $e_2=(0,1)$,
$$
\begin{aligned}
 f&=(x-y+\ell_2\Delta h\,e_2)\cdot\omega-\tau,\\
 \widehat Z&=x-(t-t_*)\omega+\ell_2h e_2,\qquad
 \widehat w=\omega+\ell_2(1+\omega_1)H' e_2 .
\end{aligned}
$$
Here $H'$ denotes the ordinary profile derivative. At
$x-y=\tau(1,0)$ and $\omega=(1,0)$ the value is zero but the
angular derivative is $\ell_2\Delta h$. The double zero is shifted
to $x-y=\tau(1,0)-\ell_2\Delta h\,e_2$. The shift is well defined
since $h$ is independent of $x^2$. In this direction D06c (5)
gives defect $-4a_q^2(H')^2$. Thus the corrected transport and
the null geometry of the true graph must be distinguished. In
the parallel direction $\omega=(-1,0)$ the velocity is unchanged
and both defects vanish. This plane wave checks identities only,
since its nonzero slope has infinite transverse spatial norm.
