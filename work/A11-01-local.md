# A11-01 · Comparison on shrinking balls

21 December 2026 · [Card](A11.md) · [Restart](A11-01-restart.md) · [Momentum](A11-01-momentum.md) · [Result](A11-01.md)

Use the hypotheses and notation of (R1)–(R4). Keep the plane $p$
fixed throughout a single comparison. All balls $B_L$ have the same
arbitrary center unless specified. Use $dx$ and $\mathcal H^0(B_L)$
with its integral norm.

## An estimate for a path of data

Let $0<d\le1$, $d<L$, $\epsilon\in\{1,-1\}$ and let
$E=(E_0,E_1):[0,d]\to\mathcal B_\delta$ be continuous in
$\mathcal H^0(\mathbb R^3)$. For $q_E=p+(E_1,\partial_x E_0)$
put $\mathcal T^p(E)=(E_1,\mathcal A(q_E))$ with (M4).
Suppose $g_0$ is continuous, nonnegative and at every $0\le a<d$
$$
 \limsup_{h\downarrow0}
 \left\|\frac{E(a+h)-E(a)}h-\epsilon\mathcal T^p(E(a))\right\|_
 {\mathcal H^0(B_L)}\le g_0(a). \tag{L1}
$$
Then for $0\le\tau\le d$,
$$
 \boxed{\displaystyle
 \|E(\tau)-\mathcal S_{\epsilon\tau}^p E(0)\|_{\mathcal H^0(B_{L-\tau})}
 \le C\int_0^\tau g_0(a)\,da .} \tag{L2}
$$
The constant is that of (R4). No equation or smallness of the
derivative error outside $B_L$ is required.

Fix $\tau>0$. By (R3) and time continuity the following is a
continuous path in $\mathcal H^0(B_{L-\tau})$,
$$
 G(a)=\left.\mathcal S_{\epsilon(\tau-a)}^p E(a)\right|_{B_{L-\tau}},
      \qquad 0\le a\le\tau .
$$
Fix any $a<\tau$. For all sufficiently small $0<h<\tau-a$,
$\mathcal S_{\epsilon h}^p E(a)\in\mathcal B_\delta$ by strong
time continuity at this **fixed** input and openness. By (R1)
we may compute $G(a)$ by evolving that state for
$\epsilon(\tau-a-h)$. Compare it to $E(a+h)$ evolved for the
same time. The input ball in (R4) is exactly $B_L$, and the
output radius $L-\tau+a+h$ is at least $L-\tau$. Therefore
$$
 \|G(a+h)-G(a)\|_{\mathcal H^0(B_{L-\tau})}
 \le C\|E(a+h)-\mathcal S_{\epsilon h}^p E(a)\|_{\mathcal H^0(B_L)} .
 \tag{L3}
$$
By (M5) for the A10 graph the second state on the right is
$E(a)+h\epsilon\mathcal T^p(E(a))+o_a(h)$ on $B_L$.
Thus the upper right derivative of
$F(a)=\|G(a)-G(0)\|_{\mathcal H^0(B_{L-\tau})}$ is at most
$C g_0(a)$ by (L1) and the triangle inequality.

If $F(\tau)>C\int_0^\tau g_0$, choose $\kappa>0$ so that
$F(a)-C\int_0^a g_0-\kappa a$ still has larger value at $\tau$
than at zero. This continuous function attains a minimum before
$\tau$. Its upper right derivative there must be nonnegative
but is at most $-\kappa$. This proves (L2), using
$\mathcal S_0^p E(\tau)=E(\tau)$. In particular if $g_0=0$
the two states agree. We used no uniform step size and no
differentiation of the map with respect to data.

## Direct application to the continuous class

Let $e(D)<\varepsilon_*$ as in (R2), $\phi=\phi_D+c_0$.
Take $t_0,t_1\in I$, $H=|t_1-t_0|<R$ and, for $H>0$,
$\epsilon=\operatorname{sgn}(t_1-t_0)$, $t(b)=t_0+\epsilon b$.
Let $\psi$ be a pointwise timelike divergence solution in the
[A11 class](A11.md) on the intervening open balls for
$0\le b\le H$, with its stated continuity up to time faces.
Suppose the heights and increasing-time velocities agree at $t_0$
on $B_R$. We claim
$$
 (\psi,\partial_t\psi)(t(b))=(\phi,\partial_t\phi)(t(b))
           \quad\text{on }B_{R-b},\qquad 0\le b\le H . \tag{L4}
$$
For $H=0$ this is the assumption. Fix $H<R'<R$. Consider the
set of $b_*\in[0,H]$ such that agreement holds on $B_{R'-b}$
through every $0\le b\le b_*$. It contains zero and is closed
by local continuity on compact subballs, including at $H$.
Indeed at a limiting time pass to the limit on each strictly
smaller ball and exhaust.

At such $b_*<H$ put $t_*=t(b_*)$, $L=R'-b_*$,
$\eta=(R-R')/3$. Choose a smooth $\chi$ equal to one near
$\overline B_L$ and supported in $B_{L+\eta}$. For
$0\le a\le d\le\min(\eta,1,H-b_*)$, $d<L$, this support lies
strictly inside $B_{R-b_*-a}$. With $D_c$ the local competitor
state from (M5), form
$$
 E(a)=\mathcal S_{t_*}^pD+
             \chi\big(D_c(t_*+\epsilon a)-D_c(t_*)\big) . \tag{L5}
$$
Only the cutoff correction is extended by zero. For each component
a further fixed cutoff inside the common cylinder equal to one
near the support gives a whole-space continuous Sobolev path.
Multiplication by $\chi$ is bounded there by the Fourier estimate
in (M6). In particular the gradient of the correction includes
$(\partial_x\chi)\Delta D_{c,0}$, controlled by the change of the
height in $H^{s+1}$ with a constant allowed to depend on $\chi$.
The correction tends to zero in $\mathcal H^s$ as $a\to0$.
By (R2) we can reduce $d>0$ so every $E(a)\in\mathcal B_\delta$.

On $B_L$, $E(a)=D_c(t_*+\epsilon a)$ by agreement at $t_*$.
All derivatives of the spatial cutoff vanish there. Hence
(M5) and locality give (L1) with $g_0=0$. By (L2) for **each**
$\tau\le d$, agreement extends on $B_{L-\tau}$. Indeed
$E(0)=\mathcal S_{t_*}^pD$ and (R1) gives
$\mathcal S_{\epsilon\tau}^p E(0)=\mathcal S_{t_*+\epsilon\tau}^pD$.
Restoring the same affine height and constant on both sides
gives the equality of full data. The closed set above therefore
has maximum $H$. Let $R'\uparrow R$ to prove (L4).

This treats either time direction even for $1<H\le2$, since only
the short comparison intervals have length at most one. On a
common global interval, exhaust by arbitrary initial radii.
[Local rescaling](A11-01-rescale.md) removes the restriction
$e(D)<\varepsilon_*$ for uniqueness and weakens the required
continuity of the competitor.
