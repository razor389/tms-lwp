# D07a · Angular length for the corrected phase

22 December 2026 · [Question](D07.md) · [Coarse eikonal](D06-flow.md) · [Correction](D06-correction.md)

## 1. The estimate on one interval

Use the normalized harmonic graph coordinates in the conventions at
the end. The height perturbation $F$ about an admissible plane has
slope $q=dF\in C_I H^\infty$. Assume a smooth exact solution as in D06a (1) on a
closed interval $I$ of positive length. At height order $7/3$ let
$$
\begin{aligned}
 \sup_I\|q\|_{H^{4/3}(\mathbb R^2)}&\le\varepsilon,\qquad
 \max\big(|I|,\mathcal I(I)\big)\le\delta\lambda^{-1/3},\\
 B^2&=\sum_{l\ge0}2^l\|P_l q\|_\infty^2,\qquad
 \mathcal I(J)=\int_J B^2\,dt,\qquad
 \lambda=2^j,\quad j\ge1,\quad M=2^{\lfloor2j/3\rfloor}.
\end{aligned}
$$
The aperture is $\min(1,(\lambda |I|)^{-1/2})$ and the transverse
radius $\max(\lambda^{-1},\sqrt{|I|/\lambda})$ is at most $C/M$.
Write $a=S_{\log_2 M} F$, $h=F-a$ and $v=da$. For the coarse
metric $\mathbf g_{da}$ take the future phase $\mathcal U$ from
D06b, with $\mathcal U(t_*,x,\eta)=x\cdot\eta$ at the single
anchor of D06a (6). At $\eta=\omega\in\mathbb S^1$ set
$$
 u=\mathcal U|_{\mathbb S^1},\quad
 V=H_vdu=L'_a,\quad c=(\ell+v)(V),\qquad \widetilde u=u+hc .
$$
Thus $V^0=(n_a b_a)^{-1}$ and $V/V^0=(1,w)$ with the shift
of D06b (2). The corrected phase need not be optical.
The projection and both defects are computed in D06c (5).

For two fixed endpoints let $\Delta$ denote the value at $(t,x)$
minus that at $(s,y)$ at the same label. Interchange the endpoints
if necessary so that
$$
 \tau=t-s\ge0,\quad R=|x-y|,\quad S_0=R+\tau>0,\qquad
 f(\theta)=\Delta\widetilde u(\omega(\theta)).
$$
Parametrize the label circle by arc length. Write a prime for an
angular derivative, $\omega''=-\omega$. We prove D01a (10),
$$
 |\{\theta:|f(\theta)|\le\nu\}|
 \lesssim\min(1,\sqrt{\nu/S_0}),\qquad \nu\ge\lambda^{-1}. \tag{1}
$$
Constants are uniform in the endpoints, frequency, interval and
higher smooth norms. Fix the plane family and cutoffs first, then
take $\varepsilon,\delta$ small. Only first angular derivatives
of the ray velocity and the correction are needed here. D07b
addresses finer widths separately.

## 2. Ray displacement and the two phase components

Put $e=\varepsilon+\delta$. D06a (7), D06b (1) and D06c §1 give
$$
 \|w-\omega\|_{C^1_\omega}\lesssim e,\quad
 \int_I\|\partial_x w\|_\infty\,dt\lesssim\delta,\qquad
 \|B^*-I_2\|_\infty\lesssim\delta .
$$
Here $Z=\partial_\eta\mathcal U$ is a column and
$B^*_{ij}=\partial_{x^j}Z_i$. The first norm is uniform in spacetime.
Solve $\dot X(l)=w(l,X(l),\omega)$ backwards from $X(t)=x$.
Differentiating gives
$$
 \frac{d}{dl}X'=(\partial_x w) X'+\partial_\theta w,\qquad X'(t)=0.
$$
Gronwall yields $|X'(l)|\lesssim t-l$. Substitute this in the
integral equation and subtract the constant velocity solution.
Writing $d_0=X(s)-y$, we obtain
$$
 d_0=x-y-\tau\omega+\mathfrak r,\qquad
 \|\mathfrak r\|_{C^1_\theta}\lesssim e\tau . \tag{2}
$$
The bound for $\mathfrak r'$ uses
$\int_s^t\|\partial_xw\|_\infty(t-l)\,dl\lesssim\delta\tau$.
The same flow works across $t_*$.

By D06b (5) the labels $Z$ are constant on the ray. Hence
$$
 \Delta Z=\overline B d_0,\qquad
 \overline B=\int_0^1 B^*(s,y+r d_0,\omega)\,dr=I_2+O(\delta).
$$
Let $O$ be the orthogonal matrix with columns $\omega,\omega'$.
Set $A=O^T\overline B O$, $p_\parallel=\omega\cdot d_0$,
$p_\perp=\omega'\cdot d_0$ and $g_1=\Delta(hc)$.
Euler's identity gives $\Delta u=\omega\cdot\Delta Z$.
Differentiating the phase at the fixed endpoints gives separately
$(\Delta u)'=\omega'\cdot\Delta Z$. Thus
$$
 \binom{f}{f'}=A\binom{p_\parallel}{p_\perp}
                      +\binom{g_1}{g_1'},\qquad A=I_2+O(\delta). \tag{3}
$$
No angular derivative of the averaged matrix occurs.

## 3. Two controls of the correction

Put $\alpha=\varepsilon M^{-1/3}$. D06c (4) on the straight
spacetime segment gives, for $\tau>0$,
$$
 \|g_1\|_{C^1_\theta}\lesssim S_0\kappa_1,\qquad
 \kappa_1=\min\left(\alpha,
             M^{-1/2}\sqrt{\mathcal I([s,t])/\tau}\right).
$$
Indeed the average of $B$ on the segment costs at most the
square root of its mean square. Hence
$\kappa_1^2\le 2\delta/(\lambda\tau)$ by
$\lambda^{2/3}/M\le2$. This permits a burst on an arbitrarily
small part of $[s,t]$ and any number of separated bursts.
As $\tau$ tends to zero the first entry stays bounded. At equal
times take just the first entry on the spatial segment.

There is also a bound independent of the distribution of $B^2$.
D06a (2) and D06c (1) give $\|hc\|_{C^1_\theta}\lesssim\alpha/M$
at either endpoint. Combining this with the segment bound gives
$$
 \|g_1\|_{C^1_\theta}\lesssim S_0\kappa,\qquad
 \kappa=\alpha\min(1,(MS_0)^{-1}),\qquad
 S_0\kappa^2\le\frac{\alpha^2}{M}
 \lesssim\frac{\varepsilon^2}{\lambda}. \tag{4}
$$
Indeed $\lambda\le2M^{3/2}$ and $M\ge1$. This second proof
works also for $\tau=0$. We use (4) below.

## 4. A monotone transverse component

Write $z=\nu/S_0$. We may assume $z\le1/64$, since the full
circle suffices otherwise. By (2)–(4) we have
$$
 \binom{f}{f'}=
 \binom{(x-y)\cdot\omega-\tau}{(x-y)\cdot\omega'}
 +O(e S_0).
$$
Take each error at most $S_0/64$. If $R<\tau/2$ the strip is
empty, including at $x=y$. Otherwise $S_0\le3R$. Measure the
angle $\theta\in[-\pi,\pi]$ from $(x-y)/R$. On the strip
$\cos\theta\ge-1/4$. On each of the two arcs where
$-1/4\le\cos\theta\le1/2$, $f'$ has a fixed sign and
$|f'|\gtrsim S_0$. Each contributes $O(z)$ by the mean value
theorem. If the central arc $|\theta|\le\pi/3$ meets the strip,
then $\tau\ge R/4$, so $\tau,R,S_0$ are comparable there.
In particular equal times require no central arc argument.

On the central arc, (2) gives
$$
 p_\perp=-R\sin\theta+O_{C^1}(e\tau),\qquad
 p_\perp'\le-R/4 . \tag{5}
$$
The term $-\tau\omega$ drops out identically. The unique zero
of $p_\perp$ on this arc differs from zero angle by
$O(e\tau/R)$. It is the pole of D01a §7 since
$x-y+\mathfrak r$ is then a positive multiple of $\omega$.
Keeping $p_\perp$ in (5) accounts for its possible shift.

**Elimination of the longitudinal component.** In (3) set
$$
 \beta=A_{21}/A_{11},\qquad m_*=\det A/A_{11},\qquad
 \mu(\theta)=\exp\left(-\int_0^\theta\beta(l)\,dl\right).
$$
Here $\beta$ is a scalar coefficient. We have $\mu\simeq1$,
$|\beta|\lesssim\delta$, $m_*\ge1/2$, and exactly
$$
 (\mu f)'=\mu\big(m_*p_\perp+g_1'-\beta g_1\big). \tag{6}
$$
Choose a sufficiently large fixed $C_*$ and remove the interval
$$
 |p_\perp|\le C_* S_0\max(\sqrt z,\kappa).
$$
Its length is at most $C\max(\sqrt z,\kappa)$ by (5).
On each remaining arc the derivative in (6) has the sign of
$p_\perp$ and size at least $c S_0\max(\sqrt z,\kappa)$
by (4). Every point of the original strip satisfies
$|\mu f|\le C\nu$. The preimage of this last interval on
each retained arc has length at most
$Cz/\max(\sqrt z,\kappa)\le C\sqrt z$.
This estimates the full strip, including all its components.

We have proved a bound $C(\sqrt z+\kappa)$ for every positive
level in the small range. In particular (1) follows from (4).
For the central arc one can equally use $\kappa_1$ in (6),
since $\tau\simeq S_0$ there gives
$\kappa_1^2\lesssim\delta z$ for $\nu\ge\lambda^{-1}$.
The operator proof in D07c only uses (1).
