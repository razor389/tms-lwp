# D15d · Optimal dependence on forcing and observation times

22 December 2026 · [Upper estimate](D15-chord.md) · [One-form tests](D10-sharpness.md) · [Counting](D13-measures.md)

## 1. The sharp estimate on each graph

Assume D15a (1), fix $Q_{\rm out}\ne0$, and take any
finite positive Borel measure $\mu$ supported on $I$.
Let $A>0$, $D\ge0$. Consider all smooth scalar waves $z$
in D15a admitting a smooth decomposition (3) there with
$$
 Z_I\le A,\qquad \mathcal F_r(I)\le D.
$$
We may also restrict to scalar sources alone or coordinate
divergences alone. Fix $1\le\kappa\le2$ throughout. Use
half-open cells $C_k^*=[s+kr,s+(k+1)r)$ to assign atoms.
Write $w_1^*\ge w_2^*\ge\cdots$ for the decreasing list of
the masses $\mu(C_k^*)$, padded by zeros. Put
$$
 m_* = 1+\lfloor D/A\rfloor,\qquad
 S_{m_*}=\sum_{l=1}^{m_*} w_l^* .
$$
The supremum of $\mu$ on a union of $m_*$ closed intervals
of length $r$ lies between $S_{m_*}$ and $2S_{m_*}$.
Indeed close the selected cells for the lower bound.
Each interval meets at most two half-open cells for
the upper bound. In particular the choice of grid
origin is immaterial up to a constant.

**Proposition.** Uniformly on every such graph, for any of
these three source classes,
$$
 \sup_z \|Q_\lambda z\|_{L^4(d\mu)L^\infty_x}
       \simeq_Q \lambda A\, S_{m_*}^{1/4}. \tag{1}
$$
With $n_*$ the number of closed cells meeting $I$,
$$
 \sup_z\mathcal N_I(Q_\lambda z)
     \simeq_Q A\min(n_*,m_*)^{1/4}. \tag{2}
$$
Here $\mathcal N_I$ includes the factor $r$. Constants
may depend on the fixed cutoffs and plane bounds. For
the original constraint $\|f\|_{L^1_I L^2_x}\le F_*$,
take $D=r F_*$ and the scalar class with $\kappa=2$.
The bounded density changes $m_*$ by at most a fixed
factor, which changes $S_{m_*}$ by at most a fixed factor.

## 2. Upper bound by partitioning the source

For smooth $z$ with finite $Z_I$, local continuity and
density of compact tests give weak $L^2$ continuity up
to the faces. Thus each projected value at a fixed
$x$ is continuous in time and the spatial supremum is
Borel by taking a countable dense set of $x$.

The time integral in $\mathcal F_r$ has no atoms.
Partition $I$ at successive masses $A$, retaining any
nonempty remainder. This gives at most $m_*$ closed
intervals with disjoint interiors, each of cost at most
$A$. Use one if the cost is zero. They inherit D15a (1)
and we use the same grid throughout. Put
$$
 u_k=(\lambda A)^{-1}
        \sup_{t\in C_k\cap I}\|Q_\lambda z(t)\|_\infty .
$$
The spatial kernel gives $u_k\lesssim_Q1$. The fourth
power of a cell supremum is at most the sum of the
fourth powers over the pieces of that cell. Thus D15a (4)
on each interval gives $\sum_k u_k^4\lesssim_Q m_*$.
Together these estimates prove the upper bound in (2).
On the $m_*$ heaviest cells use the pointwise bound,
and on the rest use
$\mu(C_k^*)\le S_{m_*}/m_*$. It follows that
$$
 \int_I\|Q_\lambda z(t)\|_\infty^4\,d\mu(t)
 \le(\lambda A)^4\sum_k \mu(C_k^*)u_k^4
 \lesssim_Q(\lambda A)^4 S_{m_*}.
$$

## 3. A homogeneous test at an arbitrary slice

We prove the converse when $m_*=1$, including zero forcing.
There is a real Schwartz function $V$ with $\|V\|_2=1$
and $c_V=\|Q_{\rm out}(D_x)V\|_\infty>0$. Take a small
frequency ball where the symbol is nonzero and add its
reflected conjugate on a disjoint ball. Write
$V_\lambda(x)=\lambda V(\lambda x)$. At any $s_0\in I$
choose the homogeneous wave with displacement $V_\lambda$
and zero canonical momentum,
$$
 \pi_z=-\varrho H^{0\beta}\partial_\beta z
            =\sqrt{\det g}\,Tz,\qquad
 \partial_t z(s_0)=-\frac{H^{0i}}{H^{00}}\partial_i V_\lambda .
 \tag{3}
$$
The shift is included. Smooth existence here uses D10d §2
on the given smooth background. Start its symmetric system
with the compatible gradient data from (3), adding $V_\lambda$
when integrating the time entry. Its smoothing argument
works for arbitrary smooth Sobolev gradient data since the
coefficient estimates are independent of that choice.
Qualitative existence can use higher graph norms.

Since $\mathcal L(dz)=0$, D08c (1) gives
$\sup_I\|dz(t)\|_2\lesssim_Q\lambda$. Integrating this
bound alone could cost $O(\lambda|I|)$ in $Z_I$.
For a uniform bound use the bilinear identity
$$
 \int(z\pi_y-\pi_z y)(t)\,dx
  =\int(z\pi_y-\pi_z y)(s_0)\,dx \tag{4}
$$
for smooth homogeneous waves with $z,y,dz,dy\in C_I L^2_x$,
as constructed above. Indeed
$\partial_t\pi_z=\partial_i(\varrho H^{i\beta}\partial_\beta z)$,
and integration by parts cancels all terms by symmetry of
$H$. One may exhaust space with cutoffs, using the finite
Sobolev norms for each smooth solution. At $t$ choose
$y(t)=0$, $\pi_y(t)=g_0$ with real smooth compactly
supported $g_0$. The same construction and D08c (1) give
$\|\pi_y(s_0)\|_2\lesssim\|g_0\|_2$. Hence
$$
 \left|\int z(t)g_0\,dx\right|
 =\left|\int V_\lambda\pi_y(s_0)\,dx\right|
 \lesssim\|g_0\|_2 .
$$
It follows that $Z_I\lesssim1$. This argument proves the
part of the dual energy estimate needed here without using
D03b.

By the gradient estimate,
$\|z(t)-V_\lambda\|_2\lesssim_Q\lambda |t-s_0|$.
As $\|Q_\lambda V_\lambda\|_\infty=c_V\lambda$, the
output kernel gives
$$
 \|Q_\lambda z(t)\|_\infty\ge c_V\lambda/2
       \quad\text{if }t\in I,\quad |t-s_0|\le c r \tag{5}
$$
for fixed small $c>0$. Subdivide the heaviest cell into
a bounded number of intervals of length at most $cr$.
If $\mu\ne0$, choose $s_0$ in the intersection of $I$
with one carrying a fixed fraction of $w_1^*$. Multiplying
the wave by a sufficiently small fixed multiple of $A$
proves the lower bound in (1) for $m_*=1$. Taking any
$s_0\in I$ proves the lower bound in (2) in this case.

## 4. Separated pulses and the source powers

For $m_*\ge2$ take the cells with the $m_*$ largest
positive masses, or all positive ones if fewer. Split
the indices modulo three and keep the class of largest
total mass. It carries at least $S_{m_*}/3$. Let $t_i$
be the centers of the retained cells, possibly outside
$I$. With a smooth cutoff $\chi$ supported in $(-1,1)$,
equal to one on $[-1/2,1/2]$ and $0\le\chi\le1$, put
$$
 z(t,x)=aA\sum_i\chi((t-t_i)/r)V_\lambda(x) . \tag{6}
$$
The time supports are disjoint, so $Z_I\le aA$.
Every selected cell has projected supremum $aA c_V\lambda$
at every time in its intersection with $I$.

For total derivative order $l=1,2$, each single pulse
satisfies
$$
 \|\partial^l z_i\|_{L^1_I L^\kappa_x}
      \lesssim_Q a A r^{2/\kappa-l}. \tag{7}
$$
Indeed the spatial profile has norm
$r^{-1+2/\kappa}\|V\|_\kappa$, each derivative costs
$r^{-1}$ and the time support has length at most $2r$.
There are two choices for D15a (3),
$$
\begin{aligned}
 f_\circ&=\varrho H^{\alpha\beta}\partial_{\alpha\beta}z,
            &J^\alpha&=0,\\
 f_\circ&=0,
            &J^\alpha&=\varrho H^{\alpha\beta}\partial_\beta z .
\end{aligned}
$$
Both represent the same scalar equation by harmonicity.
Either costs at most $C_Q aA$ per cell by (7). Since
$m_* A\le2D$, a fixed small $a>0$ suffices. This proves
(1). For (2) choose any $\min(m_*,n_*)$ closed cells
meeting $I$ and retain a largest class by cardinality.
The cutoff is one even on both edges, so cells meeting
$I$ at a single point still count. The same construction
proves the lower bound.

The powers of $r$ in D15a (3) cannot be replaced by
little-oh multiples in D15a (4). For either pure source
on a flat slab of length $\delta r^{1/3}$, suppose the
factor is reduced by $\epsilon(r)\to0$. Use (6) with
a number $M$ of separated full cells tending to infinity
so slowly that $M\epsilon(r)\le1$. This is possible
since $|I|/r\to\infty$. Then the proposed right hand
side stays bounded with $A=1$ while $\mathcal N_I$
grows at least as $c M^{1/4}$.

## 5. The two time regimes on the plane

For $D=0$ and $d\mu=\mathbf1_{\mathcal D}\,dt$, (1) gives
the optimal factor
$\lambda\sup_s|\mathcal D\cap[s,s+r]|^{1/4}$ on any given
graph. When $\mathcal D$ is an interval of length $d$,
this is exactly $\lambda^{3/4}\min(1,(\lambda d)^{1/4})$.
For general $D$ the factor for that interval becomes
comparable to $\lambda\min(d,m_*r)^{1/4}$ by the union
characterization of $S_{m_*}$.

For a direct check of persistence on the whole interval
$\mathcal D$, take $q=0$ and let $t_0$ be its center.
Write $\xi=\sigma\rho\omega$ with either $\sigma=\pm1$,
$\rho>0$ and $\omega\in\mathbb S^1$. Choose a sector
$\mathcal C$ where $|Q_{\rm out}(r\xi)|$ is bounded below,
of radial width comparable to $\lambda$ and angular radius
$\theta=c\min(1,(\lambda d)^{-1/2})$ about $\omega_0$ in the
variable $\omega$, hence about $\sigma\omega_0$ in frequency.
With $Q=Q_{\rm out}(r\xi)$ take the complex wave
$$
 z(t,x)=\frac{1}{2\pi|\mathcal C|^{1/2}}
 \int_{\mathcal C} e^{i(x\cdot\xi-\sigma(t-t_0)|\xi|)}
                    \frac{\overline Q}{|Q|}\,d\xi .
$$
It has $Z_I=1$ by Plancherel. On $x=(t-t_0)\omega_0$
the phase is bounded by $C_Q\lambda d\theta^2<\pi/3$ for
small $c$. Since $d\xi=\rho\,d\rho\,d\omega$, the projected
value has modulus at least $c_Q\lambda\sqrt\theta$.
Integration in time gives the two powers above. One of the
real and imaginary parts suffices by the triangle inequality.
The flat wave is smooth by bounded Fourier support. This
test concerns one short interval and gives no necessity
of the loss from counting many such intervals.

## 6. Why the pairing needs its own hypothesis

The upper bound in §2 does not require the gradient in
$L^2$. Extending the integral in (4) to that whole class
would be false even on the plane. Choose a real compactly
supported smooth $\chi$ in the unit disk with
$V=\partial_1\chi\ne0$. Write
$$
 \lambda_l=4^l,\quad x_l=(10l,0),\quad
 h_l(x)=\lambda_l h(\lambda_l(x-x_l)),\qquad l\ge1 .
$$
Use this convention for $h=\chi,V$. At an interior time
chosen as zero prescribe
$$
 z=\sum_l 2^{-l} V_l,\qquad z_t=y=0,\qquad
 y_t=\partial_1\sum_l 2^{-l}\chi_l .
$$
Take free waves on a short slab satisfying D15a (1)
for a fixed output scale. Both series give smooth locally
finite solutions. Indeed the flat disk formula of D09a §2
for velocity data and its time derivative for displacement
data keep the individual supports within distance $|t|$ of
the initial disks. Both displacements remain bounded in
$L^2$ by the Fourier multipliers
$\cos(t|D_x|)$ and $\sin(t|D_x|)\partial_1/|D_x|$
on the respective initial sums. At zero, however, the
supports are disjoint and $\partial_1\chi_l=\lambda_l V_l$,
so the first term of (4) there gives
$$
 \int z\pi_y\,dx=\|V\|_2^2\sum_l4^{-l}\lambda_l=\infty .
$$
Only the auxiliary waves of §3 need the finite pairing.
