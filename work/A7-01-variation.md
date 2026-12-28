# A7-01 · Variation of the ordinary homogeneous norms

21 December 2026 · [Current](A7-01-current.md) · [Graph derivatives](A7-01-jets.md) · [Result](A7-01.md)

Under the hypotheses of [A7-01-current](A7-01-current.md) decrease
the common slope threshold as in [the continuation proof](A7-01.md).
Write $E_0=\|df(0)\|_{H^{7/4}_x}$ and $X_m(\tau)=\|q(\tau)\|_{\dot H^m_z}$.
For every fixed integer $m\ge1$ and any two times $\sigma,\tau\in I$,
$$
 \boxed{\displaystyle
 |X_m(\tau)^2-X_m(\sigma)^2|
 \lesssim_m (|p|E_0+E_0^2)X_m(\sigma)^2 .} \tag{V1}
$$
This concerns the full slope in the normalized chart and ordered
spatial derivative arrays. We do not assert this coefficient in
a differential inequality for $X_m$. The two orders in (V1)
are attained, respectively, on a fixed tilted plane and at $p=0$.

## Comparison at one slice

Put $\epsilon_\tau=(|p|+e_\tau)e_\tau$. From (C1), the coefficient
ball and $\|q\|_\infty\lesssim e_\tau$,
$$
 |\mathbf g-m_{\rm flat}|+|a_Z-\gamma_p|+|H^i(q)-H^i(0)|
   +|\varrho-1|+|T-\partial_\tau|\lesssim\epsilon_\tau ,
$$
where $m_{\rm flat}=\operatorname{diag}(-1,1,1,1)$.
The same bound holds for $|Y-I_4|$. Indeed in the defining product
of [A2-01-frame (R6)](A2-01-frame.md),
$Y^{(j)}-Y^{(j-1)}=-(U_{S_j q}\otimes P_j^z q)Y^{(j-1)}$,
starting at the identity. Uniform cutoff bounds give
$|U_{S_j q}|\lesssim |p|+e_\tau$ and
$\sum_{j\ge0}\|P_j^z q\|_\infty\lesssim e_\tau$ by Bernstein and
Cauchy–Schwarz with the weights $2^{-j/4}$. Use the uniform partial
frame bound or multiply the factors directly. This step uses no
derivatives of the partial frames.

Let $L_m(q)$ be the ordered array with entries formed by replacing
all $H^i(q)$ in the one-factor time substitution of [the jet
calculation](A7-01-jets.md) by $H^i(0)$ and keeping the spatial
derivatives unchanged. By (J3) and the time substitution error there,
$$
 \|V_m-\gamma_p L_m(q)\|_2\lesssim_m \epsilon_\tau X_m .
$$
For $m=1$ this uses only the coefficient differences.
With $j$ time slots the Fourier multiplier in the derivative array
is the product of the $m-j$ spatial frequency entries and the $j$th
power of $H(\xi)=\sum_i H^i(0)\xi_i$, up to the common phase $i^m$.
At $\xi\ne0$ the symbol
$$
 H(\xi)=\begin{pmatrix}0&\xi^T\\ \xi&0_{3\times3}\end{pmatrix}
$$
interchanges the time direction and unit longitudinal direction
with factor $|\xi|$. The spatial slope is a gradient, so
$\widehat q$ lies in this two-dimensional space, on which both
signs have the same norm growth. Thus by Plancherel
$$
 \|L_m(q)\|_2^2
  =\sum_{j=0}^m\binom mj
   \int|\xi|^{2(m-j)}|H(\xi)^j\widehat q(\xi)|^2\,d\xi
  =2^m X_m^2
$$
with unitary Fourier normalization. This uses all four last slots.
The flux in (C7) at the flat coefficients with $Y=I_4$ is one
half the sum of positive squares. Its coefficient matrix in $dz$
differs from that constant by $O_m(\epsilon_\tau)$ by the slice
bounds above. Consequently
$$
 \left|\mathcal E_{m-1}^2-
       2^{m-1}\gamma_p^2 X_m^2\right|
     \lesssim_m \epsilon_\tau X_m^2 . \tag{V2}
$$

By (J9) and [A5 (C5)](A5-01-coordinates.md),
$$
 |\mathcal E_{m-1}(\tau)^2-\mathcal E_{m-1}(\sigma)^2|
 \le (\exp(C_m E_0^2)-1)\mathcal E_{m-1}(\sigma)^2
 \lesssim_m E_0^2\mathcal E_{m-1}(\sigma)^2 . \tag{V3}
$$
In the last step $E_0\le1$ suffices. By (C7) and (J1) this also
gives $X_m(\tau)\lesssim_m X_m(\sigma)$. Thus (V2) at both times,
$\gamma_p$ bounded below and $\sup_I e_\tau\lesssim E_0$ give (V1).
There is no absorption of $C_m\epsilon_\tau$ or division by $X_m$.

## Two lower bounds over a fixed time

Fix $m\ge1$. Use a real nonnegative nonzero Schwartz function $\chi$
with compact Fourier support, and write $\chi_\eta(z)=\chi(\eta z)$.
Take small fixed $\eta>0$ depending on the profile and $m$, then
$0<\kappa\ll1$. The normalized data below pull back by
[A5 (C1)](A5-01-coordinates.md) to original data with
$E_0\simeq_{\eta,p}\kappa$. By [A6 (1)–(2)](A6-01.md) there is a
fixed positive time interval inside $[0,n_p]$ on which the exact
solution has every fixed spatial slope norm $O_{l,\eta,p}(\kappa)$
at integer order $l\ge0$. Thus the a priori smallness hypothesis
holds there without using the common lifespan.

For both examples write
$$
 \partial_\tau q=H^i(0)\partial_i q+\mathcal N(q),\qquad
 \mathcal N(q)=(H^i(q)-H^i(0))\partial_i q .
$$
The constant symmetric part integrates to zero in the derivative
of $X_m^2$. Hence
$(X_m^2)'=2\langle\partial_z^m q,\partial_z^m\mathcal N(q)\rangle$.
On this interval $\|\partial_\tau q\|_{H^l}=O_l(\kappa)$ by
the solved equation, with fixed profiles understood.
Both $\mathcal N$ and $\partial_\tau\mathcal N$ are $O_m(\kappa^2)$
in $H^m$ by the chain rule and the higher spatial bounds.
At $p=0$ they are $O_m(\kappa^3)$ because
$H^i(q)-H^i(0)=O(|q|^2)$. Thus $(X_m^2)''$ has size
$O_m(\kappa^3)$ and $O_m(\kappa^4)$, respectively.

**Tilted example.** Choose $p=(0,P,0,0)$ with $P>0$, so
$\ell=c\,dz^1$, $c=P/\sqrt{1+P^2}$. Set $F(0)=0$,
$F_\tau(0)=\kappa a$, $a=\chi_\eta(\sin z^1+\sin 2z^1)$,
where this denotes pointwise multiplication by $\chi_\eta(z)$.
At $\tau=0$ block inversion gives
$\mathcal N_0=2c\kappa^2 a\partial_1 a$, $\mathcal N_{\rm sp}=0$.
Hence
$$
 (X_m^2)'(0)=4c\kappa^3
      \langle\partial_z^m a,\partial_z^m(a\partial_1 a)\rangle .
$$
As in [A6-01 (T2)](A6-01-tests.md), the pairing multiplied by
$\eta^3$ is $(4^m-1)\int\chi^3/4+O_m(\eta)$. Only derivatives
in direction one contribute at leading order, with multiplicity one
also for ordered arrays. The sign is positive for small fixed $\eta$.

**Zero-plane example.** Take $F(0)=\kappa h$,
$F_\tau(0)=\kappa g_0$, where
$h=-\chi_\eta(z)\cos z^1$ and $g_0=\chi_\eta(z)\cos z^1$.
Write $v=\partial_z h$. The inverse of the rank-one graph metric
gives at $\tau=0$
$$
 \mathcal N_0=
 \kappa^3\frac{2g_0 v\cdot\partial_z g_0-g_0^2\Delta_z h
                       -v^T(\partial_z^2 h)v}{1+\kappa^2|v|^2},
 \qquad \mathcal N_{\rm sp}=0.
$$
Removing the denominator costs $O_{m,\eta}(\kappa^5)$ in $H^m$.
With the envelope held constant the numerator profile after
factoring out $\chi_\eta^3$ is
$-\cos z^1-2\cos z^1\sin^2 z^1
=-\tfrac32\cos z^1+\tfrac12\cos 3z^1$.
Pairing its $m$th derivative with that of $\cos z^1$ gives mean
$-3/4$. After rescaling, every term with a derivative on an
envelope costs $O_m(\eta)$ and each nonconstant harmonic integrates
to zero against $\chi_\eta^4$ for small $\eta$ by Fourier support.
Thus
$$
 \eta^3 (X_m^2)'(0)
 =2\kappa^4\left(-\tfrac34\int\chi^4+O_m(\eta)
                              +O_{m,\eta}(\kappa^2)\right).
$$

In both examples $X_m(0)^2\simeq_{m,\eta}\kappa^2$.
The second derivative bounds preserve at least half the initial
derivative size with the same sign on a sufficiently short fixed
interval $[0,\tau_*]$ independent of $\kappa$. Integrating gives
$$
 \frac{|X_m(\tau_*)^2-X_m(0)^2|}{X_m(0)^2}
 \gtrsim_{m,\eta,p}
 \begin{cases}
   E_0 &\text{on the fixed tilted plane},\\
   E_0^2 &\text{at }p=0 .
 \end{cases} \tag{V4}
$$
These tests concern the ordinary homogeneous norm in $y$.
They impose no lower bound on variation of the covariant energy.

## What changes in the original coordinates

The ordinary positive component norm of $r=df$ in $x$ cannot
replace $X_m$ in (V1). Use the same spatial tilt,
$D_p=\operatorname{diag}(d,1,1)$, $d=\sqrt{1+P^2}$,
$n_p=1$ and $\beta_p=0$. Prescribe $F(0)=0$,
$F_\tau(0)=\kappa a$ with any fixed nonzero real Schwartz $a$.
On the fixed A6 interval above, the flat symmetric evolution with
source $\mathcal N=O_m(\kappa^2)$ in $C H^m$ gives
$$
 q=\kappa q_{\rm lin}+O_m(\kappa^2)\quad\text{in }C H^m,\qquad
 \widehat q_{\rm lin}(t,\xi)=
 \left(\cos(t|\xi|),\ i\xi\frac{\sin(t|\xi|)}{|\xi|}\right)\widehat a(\xi).
$$
Indeed the spatial Fourier propagator of $iH(\xi)$ is unitary,
so the difference costs at most the time integral of the source norm.
Now $r(t,x)=C^Tq(t,D_p x)$, which multiplies the first spatial
component by $d$. With the same unitary Fourier convention,
$$
 \begin{aligned}
 &\|r(t)\|_{\dot H^m_x}^2-\|r(0)\|_{\dot H^m_x}^2\\
 &\qquad=\frac{\kappa^2 P^2}{d}\int_{\mathbb R^3}
 |D_p^T\xi|^{2m}\frac{\xi_1^2}{|\xi|^2}
 \sin^2(t|\xi|)|\widehat a(\xi)|^2\,d\xi+O_{m,p,a}(\kappa^3).
 \end{aligned} \tag{V5}
$$
For fixed positive $t$ in this interval the integral is strictly
positive since the zero set of the weight has measure zero. The
relative change therefore has a positive limit as $\kappa\to0$.
The two-sided comparison in [A7-01 (1)](A7-01.md) allows this.
