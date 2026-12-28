# A3-01 · Sharpness, frequency separation and time boundaries

21 December 2026 · [Chord and commutator](A3-01-chord.md) · [Transfer](A3-01-transfer.md) · [Result](A3-01.md)

## Linear cancellation and time concentration

Write $A=a_0=Q_p^{-1/2}$ at zero perturbation and $U_0=m^{-1}\ell$.
At first order in the perturbation, projection gives
$\mathcal Z^{(j)}=I_4-U_0\otimes s_j$ and
$V_j^*=E+A\nu_0\otimes s_j$. Thus
$r\theta=h+U_0(F(R)-F(P))$ to this order.
The linear part of $J_b h$ is $-U_0(q_b(R)-q_b(P))$,
where $q_b$ here denotes the component on the coordinate vector
$\partial_b$. The height term cancels it at every frequency.
At $q=0$ the joint derivative vanishes identically.

For a test of the time norms alone take $B=\sqrt{X/d}$ on a
subinterval of length $d\ll r$ and zero elsewhere. At points whose
averaging box contains the pulse,
$\mathfrak b_j=X/r$, $\overline B_j^2=(d/r)\mathfrak b_j$.
The pointwise value of $\mathfrak b_j$ can thus be large at times
where $B=0$. Yet $\int\mathfrak b_j\lesssim X$ and
$\|r\mathfrak b_j\|_{L^2}\lesssim\sqrt r X$.
For radius $3\eta r$ and normalization $(\eta r)^{-1}$ replace $r$
by $\eta r$ in these pulse estimates, with $d\ll\eta r$.
This tests the averaging operations, without assuming that such a
pulse is realized by a graph.

## Exact smooth Sobolev tests of (C5)

Fix any allowed plane and a nonzero real radial $f$ with
$\widehat f\ge0$ smooth supported in $3<|\xi|<5$. Set
$\tau_0=\pi/8$, choose a fixed smooth profile supported on the
positive side with gradient a positive multiple of $d\theta^0$
near $(\tau_0,0)$, and take $\|K\|_{C^1}\le1$.
Choose a fixed $T_0>\max(2,c_*^{-1})$. For small $a>0$ let $F^a$
solve the normalized graph equation on $[0,T_0]$ with data $(af,0)$.
In unit variables
$$
 dF^a=a\,d(\cos(t|D|)f)+O_{T_0,f}(a^2). \tag{E1}
$$
For completeness the analytic construction of [A2-01-tests (T1)](A2-01-tests.md)
applies on this fixed interval by taking initial radius $T_0+1$.
The constant slope system is symmetric. With $W_t=e^{(T_0+1-t)|\xi|}$
use the norm
$\sup_t\|W_t\widehat q\|_{L^1\cap L^2}
+\int_0^{T_0}\||\xi|W_t\widehat q\|_1dt$.
The free group is unitary at each frequency, and
$\int_l^{T_0}|\xi|e^{-(t-l)|\xi|}dt\le1$ gives the Duhamel bound by
the time integral of the weighted source norm in $L^1\cap L^2$.
In $(H^i(q)-H^i(0))\partial_i q$ from the solved slope system,
use integrated weighted Fourier $L^1$ for the differentiated input,
uniform $L^1\cap L^2$ for one undifferentiated input, uniform $L^1$
for the others. The power series gives quadratic cost and a Lipschitz
constant of order the ball radius. Compact Fourier support of the
data permits contraction for small $a$, with (E1) in this norm.
The remaining radius at least one and the solved system give uniform
estimates for spatial derivatives and one time derivative in
Fourier $L^1$ and spatial $L^2$. Integrate $q_t^{\rm comp}$ in time
to recover the height, using the mixed derivative equations.
This argument also works with each fixed choice of compactly
supported Fourier data below.

Rescale to $F_r(t,x)=rF^a(t/r,x/r)$, $I=[0,T_0r]$ and take $r=2^{-j}$
small, $a=\epsilon r^{1/4}$. Then
$$
 e\lesssim a r^{-1/4},\qquad \sup_I B^2\lesssim a^2/r,\qquad
 X_I\lesssim T_0 a^2 . \tag{E2}
$$
The first estimate uses spatial scaling of the slope in $H^{7/4}$.
For the second, the sum of block suprema weighted by $2^{k/2}$
is bounded by the Fourier $L^1$ norm with weight $C(1+|\xi|)^{1/2}$
by finite symbol overlap. This also bounds the square sum.
Take $\epsilon$ sufficiently small. On $k\le j$ the linear data
and their free evolution are absent. Hence
$$
 \sum_{k\le j}\big(\|q_k\|_\infty+r\|\partial q_k\|_\infty\big)
 \lesssim a^2,
$$
by the same overlap and (E1), while the sum over all $k$ costs $Ca$.
At $P=(0,0)$ every $q_k(P)=0$ by oddness of the spatial gradient,
even cutoffs and zero velocity. Thus $\mathsf M=I_4$,
$V_j^*(P)=E$ and $\partial_t V_j^*(P)=A\nu_0\otimes\partial_t s_j(P)$
exactly by partial projection. At $R=(\tau_0r,0)$ the chord height
is $O(ra)$, so the first term in (C4) for $b=0$ costs $O(a^3)$.

Put $W_0=V^*_{\infty,0}(R)-E_0$ with $E_0$ the zeroth column of $E$.
Now $W_0=A\nu_0 q_t^{\rm comp}(R)+O(a^2)$ by the factor product,
and $-\bar m(E_0,W_0)=\bar m(W_0,W_0)/2$ by orthonormality.
Consequently (C4) gives
$$
 (J_0(r\theta))^0
 =\tfrac12 A^2 a^2
    \big(\partial_t\cos(t|D|)f|_{t=\tau_0}(0)\big)^2+O(a^3). \tag{E3}
$$
The time derivative is strictly negative by the Fourier support
and the sign of the sine. The argument stays in the prescribed
gradient region. Thus $r^4|J_0 k_K|\simeq a^2/r$ while the time
weights are at most $Ca^2/r$. Letting $\epsilon$ and $r$ decrease
rules out a further positive power of $e$ or $r$ in (C5).

**Truncating a differentiating field.** If $U_0\ne0$ choose instead
a fixed gradient pairing nontrivially with $U_0$. Replacing just
$\mathcal Z_0^R$ in $J_0$ by $(\mathcal Z^{(j)})_0^R$ adds
$U_0q_t^{\rm comp}(R)+O(a^2)$ to the argument derivative before
division by $r$, since $\mathcal Z^{(j)}(R)=I_4+O(a^2)$.
Its size is comparable to $a$. Replacing just the $P$ field fails
with data $(0,af)$ instead. The leading change is
$-U_0a f(0)$ since $\partial_P(r\theta)=-I_4+O(a)$ at these points
by the partial derivative bound. Both variants lose a factor $1/a$.

**Removing the cutoff in the kernel.** Use the initial height
$a f_M$ with $f_M(x)=f(x)+M^{-3/2}f(Mx)$, zero velocity,
$M\gg1$ dyadic. Keep $r$ small and fixed. First take $a\to0$
at fixed $M$. The linear high slope has size $O(a M^{-1/2})$
at unit frequency scale $M$, so
$\sup_I B^2\le (C a^2+O_M(a^3))/r$ with $C$ independent of $M$
by band support. The hypotheses follow by taking $a$ small for
each $M$. At $P$ all slope blocks still vanish. Replace $\mathfrak e_j$
by the full extractor $\mathfrak e_\infty$ in the kernel, keeping
both differentiating fields full. The zeroth component of the
first term in (C4) is now exactly
$$
 -A^2\partial_t q_t^{\rm comp}(P)(F_r(R)-F_r(P)),\qquad
 \partial_t q_t^{\rm comp}(P)=a r^{-1}(1+\sqrt M)\Delta f(0).
$$
The equation at $P$ is flat because $q(P)=0$. The height difference
divided by $ra$ tends to $((\cos(\tau_0|D|)-1)f_M)(0)$.
This is negative and bounded away from zero uniformly by the low
band. The projected velocity term divided by $a^2$ has bounded
limit uniformly in $M$ by the Gram identity in (E3) and the high
slope size. Thus the full extractor loses a factor of order
$\sqrt M$ as $M\to\infty$ for the original time gradient profile.
The separation between the frame cutoff and the full differentiating
fields is essential in this estimate.

## Time boundaries and forcing on a plane

Use $p=q=0$, $I=[0,1]$, $r$ small and $0\ne\psi$ as in (T3).
First allow $K(\theta)=k(\theta^0)\psi(\theta_{\rm sp})$ with
$k$ smooth supported in $(-1,1)$ and nonzero somewhere on $(-1,0)$.
Keep $\kappa$ one-sided. Although $m_K=0$ on the truncated time
domain, (C8) can fail. Take
$G=d(\sin(t|D|)|D|^{-1}h)$ with annular Schwartz data $h$ chosen
so that $P_r^\psi h\ne0$. We have $\mathcal LG=0$ and $X_I=0$.
Integration by parts at $t'=0$ gives, for $0<t<r$,
$$
 \operatorname{div}_m G_K=-r^{-1}k(-t/r)P_r^\psi h.
$$
The lower boundary contributes with a minus sign since the time
component of the covector is contracted with $m^{00}=-1$.
This pinpoints the failing line in (C6) if one drops its support
condition.

For the actual profile $K_{I_4}$ of (T5) take nonzero
$\alpha\in C_c^\infty((0,1/2))$ and
$$
 G_r=\alpha(t/r)r^{-3/2}\overline\psi(x/r)\,dt .
$$
On the first half, $t'\ge t+r$ on support and $m_{K_{I_4}}=0$.
Thus the reproduced form is zero. The forcing norm
$\|\mathcal L G_r\|_{L^1_I L^2_x}$ is comparable to one by scaling,
while
$$
 \|\mathcal R_{G_r}\|_{L^2_{I'} L^2_x}
 =\sqrt r\,\|\alpha\|_2\|P_1^\psi\overline\psi\|_2 .
$$
The spatial factor is nonzero by evaluation at the origin. This
forces the power $1/2$ on the one-form source in (T8), even with
$e=X_I=0$. Reflection gives the past test.

Finally the cancellation in (T2) is at fixed coordinate time.
For a parameter test take $\mathsf M=I_4+\delta E_{0i}$ with $E_{0i}$
the elementary matrix, $\varepsilon=+1$ and
$\int z_i\psi(z)\,dz\ne0$. The derivative at $\delta=0$ of
$\int K_{\mathsf M}(\sigma,z)\,dz$ is
$\partial_\sigma\int z_i\Psi_{I_4}(\sigma,z)\,dz$, since the pure
parameter derivative integrates to zero. For $\sigma>0$ the latter
moment before differentiation equals
$-(2\chi'+\sigma\chi'')\int z_i\psi(z)\,dz$ by (T2).
Its derivative cannot vanish identically for the specified cutoff.
This is a test of the extended parameter family. The spatial
cancellation used in (T8) belongs to $H_{\mathsf M}$ in $h/r$.
