# D05a · A weighted proof of the fixed-time estimate

22 December 2026 · [Question](D05.md) · [Graph conventions](../notes/notation.md) · [Phase inputs](D01-waves.md)

## 1. Claim at a single time

Work in the normalized graph chart on $\mathbb R^{1+2}$ and take
$\gamma=1/3$. Write $q=dF$ for the perturbation slope near a fixed
plane in the compact family of the conventions. In D01a the assumptions
on a smooth exact graph over a closed interval $I$ are
$$
 \sup_I\|q\|_{H^{4/3}}\le\varepsilon,\qquad
 |I|,\ \int_I B^2\,dt\le\delta\lambda^{-1/3},\qquad
 \lambda=2^j\ge2,\qquad M=2^{\lfloor 2j/3\rfloor}.
$$
The coarse height is $a=S_{\log_2 M}F$, the tail is $h=F-a$ and the
optical function $u$ is for $\mathbf g_{da}$. The aperture is
$\min(1,(\lambda|I|)^{-1/2})$ and the transverse scale
$\max(\lambda^{-1},\sqrt{|I|/\lambda})$ is at most $C/M$.
We use no spacetime estimate in this part.

Fix any $t\in I$ and either sign $\sigma=\pm1$. Suppress time in
$$
 U=\sigma\mathcal U(t,x,\sigma\xi),\qquad
 C_{\rm ph}=\sigma\mathcal C(t,x,\sigma\xi),\qquad
 \Phi=U+h C_{\rm ph} .
$$
Here $\mathcal U$ extends the future phase $u$ homogeneously,
$\mathcal C=(\ell+da)(H_{da}\,d\mathcal U)$, with the spacetime
differential in the last formula. The flat phase is
$x\cdot\xi-\sigma(t-t_*)|\xi|$. The proof below assumes only the
fixed-time bounds specified in §2. Deriving those bounds from the
coarse eikonal is a separate step.

Put $\rho=C_0\varepsilon M^{-1/3}$, $z_x=Mh(x)/\rho$, taking
$z_x=0$ when $\rho=0$. Write $[A]_k$ for the supremum of derivatives
of total order at most $k$ in
$$
 M^{-1}\partial_x,\quad M^{-1}\partial_y,\quad
 \partial_z,\quad\partial_w,\quad M\partial_\xi
$$
on the prescribed enlarged box of independent $z,w$ and the relevant
frequency annulus. For fewer variables omit the unused derivatives.
Take smooth amplitudes supported in a fixed annulus in $\xi/\lambda$.
For $d\xi=r\,dr\,d\omega$ define the operator by its kernel
$$
 \mathcal K[A] (x,y)=(2\pi)^{-2}\int
 e^{i(\Phi(x,\xi)-\Phi(y,\xi))} A(x,y,z_x,z_y,\xi)\,d\xi .
$$
For sufficiently small $\varepsilon,\delta$ we obtain D01a (9), with
a reduced derivative count,
$$
\begin{aligned}
 \|\mathcal K[A]\|_{L^2_x\to L^2_x}&\lesssim [A]_{10},\\
 \|\mathcal K[G(\xi/\lambda)]-G(D_x/\lambda)\|_{L^2_x\to L^2_x}
   &\lesssim_G\varepsilon+\delta .
\end{aligned} \tag{1}
$$
Here $G$ is a fixed smooth annular function and $D_x=-i\partial_x$.
All output frequencies are included. The constants are uniform in the
time, sign, dyadic frequency and higher smooth graph norms. They may
depend on the annuli, plane bounds and the constants in §2.
This part proves the first line. D05b proves the second and treats the
signed columns. D05c independently checks the original argument with
separated frequency pairs.

## 2. Precise inputs

Set $\eta_0=\varepsilon+\delta$. We take $U,C_{\rm ph}$ real, smooth
away from $\xi=0$ and positively homogeneous of degree one in $\xi$.
On fixed enlarged annuli assume the following portion of D01a (8),
$$
 [\partial_\xi\partial_x U-I_2]_{10}\lesssim\eta_0,\qquad
 [\partial_\xi C_{\rm ph}]_{11}\lesssim1 . \tag{2}
$$
We use the mixed matrix in either transpose convention. For the first
line of (1) order ten in the second bound suffices. Homogeneity extends
the bounds for the matrices themselves and their scaled spatial
derivatives to all $\xi\ne0$ by evaluating on a single sphere. This
does not assert global bounds for higher frequency derivatives.

For real $h$ the tail input is
$$
 M\|h\|_\infty+(2\pi)^{-1}\int |\zeta|\,|\widehat h(\zeta)|\,d\zeta
 \le\rho,\qquad |z_x|\le1 . \tag{3}
$$
Take $C_0$ large enough that the $z_x$ range has fixed room inside
the box. This follows from D01a (2), or directly by using
$\||\zeta|^{7/3}\widehat h\|_2\lesssim\varepsilon$ on $|\zeta|\gtrsim M$.
Cauchy–Schwarz uses
$\int_{|\zeta|\gtrsim M}|\zeta|^{-8/3}d\zeta\lesssim M^{-2/3}$.
In particular $\|\partial_x h\|_\infty\le\rho$.
One cannot discard the correction in the exponential. In the allowed
tail class $h(x)=c\varepsilon M^{-4/3}H(Mx)$ for a real Schwartz
function with Fourier support in $3<|\xi|<4$ and $H(0)\ne0$ has
$\dot H^{7/3}$ norm $O(\varepsilon)$ and $\lambda |h(0)|$ of order
$\varepsilon M^{1/6}$ for fixed nonzero small $c$. This is a test of
the tail bounds. No time evolution is asserted for this example.

## 3. The chord and a change of frequency

Write $\langle f\rangle_{xy}=\int_0^1 f(y+\theta(x-y))\,d\theta$ for a
segment average, keeping $\xi$ fixed when present. Set $J_h=\langle\partial_x h\rangle_{xy}$.
For independent $w$ in the prescribed box and $J\in\mathbb R^2$ near zero put
$$
 B_c=\langle\partial_x U-\xi\rangle_{xy}
    +\frac{\rho w}{M}\langle\partial_x C_{\rm ph}\rangle_{xy}
    +J C_{\rm ph}(x,\xi),\qquad
 \Xi_{w,J}=\xi+B_c . \tag{4}
$$
At $w=z_y,J=J_h$, denote this map by $\Xi$ and the displacement by $B_h$.
Subtract $h(y)C_{\rm ph}(x,\xi)$ in the difference of the two corrections.
The exact identity is
$$
 \Phi(x,\xi)-\Phi(y,\xi)=(x-y)\cdot\Xi .
$$
By (2) and degree zero homogeneity,
$\|\partial_\xi B_c\|\lesssim\eta_0+\rho+|J|<1/2$ everywhere off zero
for small parameters. Euler's identity gives $B_c=(\partial_\xi B_c)\xi$.
Extend by zero at the origin. Integrate the derivative along each
frequency segment, splitting at zero when necessary. Thus $B_c$ is
globally Lipschitz with constant below $1/2$. For any target $\theta'$
the equation $\xi=\theta'-B_c(\xi)$ has a unique solution by contraction.
The determinant of $\partial_\xi\Xi_{w,J}$ is positive by the straight
homotopy from identity. The map is smooth and invertible away from zero
and $|\Xi_{w,J}|\simeq|\xi|$. This suffices for the change of variables
on the punctured plane. Its complement has measure zero.

In particular for any smooth integrable frequency symbol $g$ used below,
the kernel of $\mathcal K[g]-g(D_x)$ is given by the original exponential
and the factor
$$
 g(\xi)-g(\Xi)\det(I_2+\partial_\xi B_h). \tag{5}
$$
Here $\mathcal K[g]$ means the kernel integral with amplitude $g(\xi)$.
We use (5) first on bounded spatial cubes, where the formula follows
directly from absolute integrability. No operator bound is assumed.

## 4. A positive weight on one cube

On a cube $Q$ of side $M^{-1}$ use
$$
 w_\lambda(\xi)=(1+|\xi|^2/\lambda^2)^{-2},\qquad
 T_Q f(x)=\frac{\mathbf1_Q(x)}{2\pi}\int e^{i\Phi(x,\xi)}
                                  w_\lambda(\xi)^{1/2}f(\xi)\,d\xi .
$$
This operator is Hilbert–Schmidt with norm at most $C\lambda/M$
since $\int w_\lambda\,d\xi=\pi\lambda^2$. We claim
$$
 \sup_Q\|T_Q\|_{L^2_\xi\to L^2_x}\le \sqrt 2 . \tag{6}
$$
The weight is positive for every frequency, so its relative change under
(4) can be estimated even beyond the edge of the target annulus.

We use absolutely convergent superpositions of separated factors. Say
that an amplitude $a(x,y,\xi)$ on $Q\times Q$ admits a representation
of size $H$ if
$$
 a(x,y,\xi)=\int f_\alpha(x)g_\alpha(y)m_\alpha(\xi)\,d\mu(\alpha),
 \qquad\int\|f_\alpha\|_\infty\|g_\alpha\|_\infty
                    \|m_\alpha\|_\infty\,d|\mu|(\alpha)\le H .
$$
All factors here are measurable, with counting measure allowed. Sizes
add under sums and multiply under products by using disjoint unions and
product measures. Each such representation gives
$$
 \|\mathbf1_Q\mathcal K[w_\lambda a]\mathbf1_Q\|_{2\to2}
    \le H\|T_Q\|^2 . \tag{7}
$$
Indeed the operator in each mode is $f_\alpha T_Q m_\alpha T_Q^* g_\alpha$
where the factors denoted by functions act by multiplication. Fubini is
justified first on the bounded cube by the integrable weight and size bound.

**Representation of the displacement.** Each entry of
$\partial_\xi B_h$ and $B_h/|\xi|$, for $\xi\ne0$, has a representation
of size $C(\eta_0+\rho)$. To prove this, a smooth factor with $k$
bounded scaled spatial derivatives in the four coordinates
$M(x-x_Q),M(y-x_Q)$ about the center $x_Q$ has an absolutely summable
Fourier expansion on the cube if $k=5$. In fact multiply by a smooth
cutoff equal to one on the cube, periodize on a larger box, and integrate
five times along a largest Fourier coordinate for nonzero modes. A uniform
bound $H$ through these derivatives on the larger box gives coefficients
at most $C H\langle n\rangle^{-5}$ in $L^\infty_\xi$ for $n\in\mathbb Z^4$.
Each exponential separates into factors of $x$ and $y$.

Apply this to the first term of $\partial_\xi B_h$ from (4).
An endpoint derivative of the average carries a factor $\theta$ or
$1-\theta$. The cost is $C\eta_0$. For the second term take out
$Mh(y)$ at cost $\rho$ and apply the expansion to
$\langle M^{-1}\partial_x\partial_\xi C_{\rm ph}\rangle_{xy}$.
Its cost is bounded by (2) through six spatial derivatives of
$\partial_\xi C_{\rm ph}$. For the last term expand
$\partial_\xi C_{\rm ph}(x,\xi)$ and use the exact formula
$$
 (J_h)_i=(2\pi)^{-1}\int_0^1\int i\zeta_i\widehat h(\zeta)
    e^{i\theta x\cdot\zeta}e^{i(1-\theta)y\cdot\zeta}\,d\zeta\,d\theta .
 \tag{8}
$$
This costs at most $\rho$ by (3). Euler's identity gives the bound for
$B_h/|\xi|$ by multiplication by the frequency factors $\xi_i/|\xi|$.
No higher frequency derivatives are used on this unbounded frequency set.

**Absorption.** Put
$$
 s=\frac{2\xi\cdot B_h+|B_h|^2}{\lambda^2+|\xi|^2},
 \qquad d=\det(I_2+\partial_\xi B_h)-1 .
$$
The letter $s$ here denotes a scalar in the weight ratio only.
Both $s$ and $d$ admit representations of size $C(\eta_0+\rho)$ since
$|\xi|^2/(\lambda^2+|\xi|^2)\le1$. For small parameters the size for $s$
is below $1/2$. Now
$$
 \frac{w_\lambda(\Xi)}{w_\lambda(\xi)}
    =(1+s)^{-2}=\sum_{k=0}^\infty(-1)^k(k+1)s^k .
$$
The series converges absolutely in the sense of §4, and its positive
degree terms have total size $O(\eta_0+\rho)$. Thus
$1-(1+s)^{-2}(1+d)$ has a representation of size $C'(\eta_0+\rho)$.
Indeed for representation bounds $r_s,r_d$ on $s,d$ this size is at
most $(1+r_d)(1-r_s)^{-2}-1$.
Apply (5) with $g=w_\lambda$ and then (7). Since the flat multiplier
has norm one,
$$
 \|T_Q\|^2
 \le \|\mathbf1_Q w_\lambda(D_x)\mathbf1_Q\|_{2\to2}
             + C'(\eta_0+\rho)\|T_Q\|^2
 \le 1+\tfrac12\|T_Q\|^2 .
$$
The unweighted cutoff to a compact annulus has zeros where a relative
change need not be small. The choice of $w_\lambda$ removes this division
problem. The starting Hilbert–Schmidt bound makes absorption legitimate,
proving (6). This proof needs no separated frequency estimate and no
quantitative bound on $\lambda/M$.

On any fixed enlarged annulus $\Omega$ in $\xi/\lambda$ the weight is
bounded below. Thus the operator $S_Q$ with
$\mathbf1_\Omega$ in place of $w_\lambda^{1/2}$ satisfies
$\|S_Q\|\lesssim_\Omega1$, by factoring the bounded input multiplier
$\mathbf1_\Omega w_\lambda^{-1/2}$.

**Tilt test.** At the anchor with $da=0$ and a purely spatial plane
tilt, $C_{\rm ph}=\ell_{\rm sp}\cdot\xi$. The phase becomes
$(x+h(x)\ell_{\rm sp})\cdot\xi$. Here one can check (6) directly by
Plancherel and the spatial change of variables, whose determinant is
$1+\ell_{\rm sp}\cdot\partial_x h$. The squared operator norm is at
most $(1-|\ell_{\rm sp}|\rho)^{-1}$. A purely temporal tilt instead
gives $C_{\rm ph}=\sigma\ell_0|\xi|$, which tests the treatment of
the origin in §3. Both are tests of the spatial calculation at one time.

## 5. Two spatial cubes and all outputs

Use disjoint cubes of side $M^{-1}$ indexed by $i\in\mathbb Z^2$, with
centers $x_i$. Between cubes $i,j$ put $R=M|x_i-x_j|=|i-j|$ and keep
six real variables independent,
$$
 X=(M(x-x_i),M(y-x_j),z,w),\qquad
 \Delta=U(x,\xi)-U(y,\xi)+\frac{\rho}{M}
                (z C_{\rm ph}(x,\xi)-w C_{\rm ph}(y,\xi)).
$$
Here $X$ denotes only the box variables. Work on a fixed enlarged box
containing their true ranges and on the support annulus of $A$.
For $R$ larger than a fixed constant choose
$\omega=(x_i-x_j)/|x_i-x_j|$ and put $D=M\omega\cdot\partial_\xi$,
$v=D\Delta/R$. We have
$$
 v\ge1/2,\qquad
 |\partial_X^\alpha D^k v|\lesssim1
 \quad (|\alpha|\le7,\ 0\le k\le3). \tag{9}
$$
Indeed the first frequency derivative of the $U$ difference is
$x-y+O(\eta_0 |x-y|)$ by the spatial segment and (2).
After multiplication by $M$ the correction costs $O(\rho)$.
For the coarse term in the derivative bound use the spatial segment
on $\partial_\xi U$ when no endpoint derivative acts. Its length gives
$M|x-y|\lesssim R$. When an endpoint derivative acts, the first
$M^{-1}\partial_x$ or $M^{-1}\partial_y$ pairs with $M\partial_\xi$,
leaving at most six box and three frequency derivatives on the mixed
matrix. The correction takes at most seven box and three scaled frequency
derivatives of $\partial_\xi C_{\rm ph}$.

Integrate by parts three times using $D/(iR v)$ on the exponential,
where $i$ in this formula is the imaginary unit. The transpose differentiates
the amplitude and reciprocal factors. By (9) the resulting amplitude
has seven bounded box derivatives at cost $C R^{-3}[A]_{10}$.
For bounded $R$ leave the amplitude unchanged. In either case cut off
on the enlarged box and expand the amplitude alone in six variables as
in §4, integrating seven times along a largest mode. The coefficient
suprema in frequency are at most
$$
 C[A]_{10}(1+R)^{-3}\langle n\rangle^{-7},\qquad n\in\mathbb Z^6 .
$$
Substitute the actual $z_x,z_y$ only now. The phase becomes the true
difference. The two spatial factors of each mode have modulus one.
The operator between them has the form $S_{Q_i} m_n S_{Q_j}^*$,
where $m_n$ is the frequency coefficient, so its norm is bounded by
$C_\Omega\|m_n\|_\infty$.

Sum over the six mode indices and apply discrete Schur in $i,j$ using
$\sum_{j\in\mathbb Z^2}(1+|i-j|)^{-3}<\infty$. This proves the first
line of (1), first for finite unions of cubes and then on the plane.
In particular any bounded spatial projection on the output, including
the low ball, preserves the estimate up to its norm. No spatial
derivative has been taken on the substituted values of $z_x,z_y$.

For a one-point amplitude $a_1(x,z_x,\xi)$ on the same annulus,
$$
 T_{a_1}f(x)=\frac{1}{2\pi}\int e^{i\Phi(x,\xi)}a_1(x,z_x,\xi) f(\xi)\,d\xi
 \quad\Longrightarrow\quad
 \|T_{a_1}\|_{2\to2}\lesssim[a_1]_{10} . \tag{10}
$$
On any finite output box the operator times its adjoint is the compression
of $\mathcal K[a_1(x,z,\xi)\overline{a_1(y,w,\xi)}]$. Apply the first
line of (1) and exhaust the plane. The sharp frequency restriction used
to factor the modes has not been differentiated.
