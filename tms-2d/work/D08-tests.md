# D08d · Tests on localized solutions

22 December 2026 · [Frame](D08-frame.md) · [Chord](D08-chord.md) · [Current](D08-current.md)

## 1. A family of smooth graphs

The powers in the uniform chord and mass bounds of D08b–c
are attained on smooth solutions at arbitrarily small scales.
A spatial loop on the same graphs tests the size of the
connection even if we change the frame. We use $p=0$ throughout,
so take a plane family containing the horizontal plane.

In unit variables $(s,z)$ choose a real radial Schwartz function
$f$ with smooth nonnegative Fourier transform supported in
$3<|\xi|<4$ and normalize $f(0)=1$. In particular $D^2 f(0)$
is negative definite. Give the graph $F^\alpha$ data
$$
 F^\alpha(0,z)=0,\qquad \partial_s F^\alpha(0,z)=\alpha f(z).
$$
Here $\alpha>0$ is an amplitude. For any fixed $L_0\ge1$ and
$\alpha L_0$ small enough there is a smooth exact solution on
$[0,L_0]$ with slope $q^\alpha=dF^\alpha$ satisfying
$$
 \sup_s\big(\|q^\alpha\|_{H^5}
             +\|\partial_s q^\alpha\|_{C^2_z}\big)\lesssim_f\alpha,
 \qquad Q(q^\alpha)\ge1/2 . \tag{1}
$$
Only high regularity local existence is needed. In the local
construction in D02 §9, the symmetrizer is uniformly positive
near zero. Its energy in (17) obeys
$|\mathcal H_3'|\lesssim\mathcal H_3^{3/2}$ by Sobolev embedding.
This keeps $\|q^\alpha\|_{H^3}\lesssim_f\alpha$ up to $L_0$
by smooth restart, and (17) propagates $H^5$ and higher norms.
Use the solved equation in $H^4$ and spatial embedding for
the other term of (1). The constants are uniform once
$\alpha L_0$ is small. This uses only the construction through
the limit of D02 (16) and its smooth continuation criterion.

For $r=2^{-j}$ set
$$
 F_r(t,x)=rF^\alpha(t/r,x/r),\qquad
 \alpha=c_1\varepsilon r^{1/3},\qquad
 J=I=[0,L_0r].
$$
The equation is invariant under this dilation. Write $q=dF_r$.
On every slice,
$$
 \|q\|_{H^{4/3}}\lesssim_f\alpha r^{-1/3},\qquad
 \sum_{k\ge0}\|q_k\|_\infty\lesssim_f\alpha,\qquad
 B(t)\lesssim_f\alpha r^{-1/2}. \tag{2}
$$
The first inequality is spatial scaling. For the second use
bounded overlap and $\|\widehat q\|_1=\|\widehat{q^\alpha}\|_1
\lesssim\|q^\alpha\|_{H^5}$. For $\mu_k>r^{-1}$ Bernstein gives
$\|q_k\|_\infty\lesssim\mu_k^{-2}\|\partial_x^3 q\|_2
\lesssim_f\alpha(\mu_k r)^{-2}$. Below that cutoff use $C_f\alpha$
and sum the weighted squares to obtain the third inequality.

In fact $B(rs)\simeq_f\alpha r^{-1/2}$ for all sufficiently
small $s\ge0$, uniformly in $r$. The multiplier
$P_{j+1}+P_{j+2}=S_{j+2}-S_j$ equals one on the initial annulus.
Applied to $q_{\rm t}$ at $(rs,0)$ it gives
$\alpha+O_f(\alpha s)$ by (1) and the uniform kernel bounds.
One of those two blocks must have size at least $\alpha/4$.

Fix the profile boxes below, then $C_0,c_*$ as in D08b,
and $L_0\ge 1/c_*$. Take $c_1>0$ sufficiently small depending
on $f$. For every fixed admissible $\varepsilon,\delta>0$ and
all sufficiently small dyadic $r$ the slab satisfies D06a (1),
since $L_0r$ and $\mathcal I(I)\lesssim_f L_0\alpha^2$ are
both $o(r^{1/3})$. Also $r\le c_*|J|$.

## 2. Freezing at the initial face

Take $P=(0,0)$, $R=(rs,rz)$. For $l\le j$ both $s_l$ and
$\partial s_l$ vanish on the initial face. Indeed $q$ there
is supported above $3/r$ in spatial frequency. The time
derivatives of the spatial entries are spatial derivatives
of the initial velocity. The remaining entry $\partial_t^2 F_r$
is zero since $\partial_x^2 F_r=0$ and $H_q^{0i}=0$ there.
Consequently $\widehat e=I_3$, $\pi$ is horizontal projection,
$\partial\pi(P)=0$, and
$$
 \theta=(s,z),\qquad \mathcal J(P,R)=\sqrt{Q(q(R))}.
$$
The full initial frame is diagonal since every block has only
a time entry. Thus $e_0(P)=(1-\alpha^2)^{-1/2}\mathbf u_0$
by normalization. On the entire slab $e=I_3+O_f(\alpha^2)$
because $|U_v|\lesssim |v|$ at $p=0$, (2) holds and the Gram
increments are quadratic. From
$(e_0^0)^2=1+|(e_0)_{\rm sp}|^2+q(e_0)^2$
with Euclidean spatial length, we get
$e_0^0=1+q_{\rm t}^2/2+O_f(\alpha^4)$.
By (1) we have $q(R)=\alpha(f(z),0,0)+O_f(\alpha s)$.
Hence at bounded $0<s\le1$,
$$
\begin{aligned}
 \mathcal J(P,R)&=1-\tfrac12\alpha^2 f(z)^2
                            +O_f(\alpha^2s+\alpha^4),\\
 e_0^P(r\theta^0)&=-(1-\alpha^2)^{-1/2},\\
 e_0^R(r\theta^0)&=1+\tfrac12\alpha^2 f(z)^2
                            +O_f(\alpha^2s+\alpha^4).
\end{aligned} \tag{3}
$$
The derivative at $P$ is from inside the slab. These formulas
differentiate the original chord before evaluating at $P$.

Choose $z_*$ with $|f(z_*)|<1/20$. Use small spatial neighborhoods
of $0,z_*$ and times $s_0<s<2s_0$ with fixed $s_0>0$
sufficiently small. Both regions lie in one fixed forward
profile box. At the first region the density and each separate
derivative in (3) differ from their flat values by at least
$c_f\alpha^2$. At the second the sum of the two derivatives
has magnitude at least $c_f\alpha^2$. A fixed profile $K_1$
with gradient $\mathbf u_0$ at one interior point of the second
region therefore satisfies there
$$
 |(e_0^P+e_0^R)k_{K_1}|
      \gtrsim_f r^{-4}\alpha^2
      = c_1^2\varepsilon^2 r^{-10/3}. \tag{4}
$$
A disjoint bump can make the profile have integral zero.
The right side matches D08b (10), including the $r^{-3}$
volume factor. By (2) the other upper bound using $D,B_P,B_R$
is also at most $C\alpha^2 r^{-4}$.

## 3. The mass and its derivative

Let $K_1$ now be a difference of two nonnegative smooth unit
bumps, one in each region. Formula (3) gives
$|m_{K_1}(P)|\gtrsim_f\alpha^2$. Thus even zero mean does
not remove the quadratic correction in D08c (4).

For the mass derivative take a coordinate $i$ and a point
$z_1$ where $\partial_i(f^2)(z_1)\ne0$. Use the same two-bump
construction with centers $0,z_1$, taking the spatial supports
small enough that
$\left|\int K_1\partial_i(f^2)\,d\theta\right|\gtrsim_f1$,
since $\nabla f(0)=0$. Choose the time factor to have unit
integral in $(s_0,2s_0)$ and decrease $s_0$ as needed. The
spatial derivative has bounded $L^1$ norm independent of $s_0$.
Include these supports when fixing the box. At $P$ we have
$e_i=\partial_i$ and $\partial\pi=0$, so by (3)
$$
\begin{aligned}
 e_i m_{K_1}(P)
   &=-r^{-1}\int(\partial_i K_1)\mathcal J\,d\theta\\
   &=-\frac{\alpha^2}{2r}\int K_1\partial_i(f^2)\,d\theta
                  +O_f\big((\alpha^2s_0+\alpha^4)/r\big).
\end{aligned} \tag{5}
$$
The spatial bumps are fixed in terms of $f$. We obtain
$|e_i m_{K_1}(P)|\gtrsim_f\alpha^2/r$. For any fixed admissible
$\kappa_0$, $m_{\kappa_0}=1+O(\alpha^2)$ and
$e_i m_{\kappa_0}=O(\alpha^2/r)$ by (2) and D08c (4)–(5).
The quotient has the same lower bound for small $r$, since
$m_{K_1}=O(\alpha^2)$. This realizes the uniform power
$\varepsilon^2 r^{-1/3}$ in the differentiated mass estimate.

## 4. A lower bound independent of the choice of frame

Consider any smooth orthonormal frame $\widetilde e$ whose
coordinate matrix and inverse have norm at most a fixed $M_0$.
For each $s_0<s<2s_0$ we claim
$$
 \|\mathbf D\widetilde e(rs)\|_\infty
        \gtrsim_{f,M_0,s_0}\alpha^2/r . \tag{6}
$$
It suffices to use the spatial derivatives of the frame on
one small disk. Pull the coordinate connection back by
$z\mapsto (rs,rz)$, writing $d_z$ for differentiation on this
disk. Its matrix of one-forms is
$\Gamma=U_{q^\alpha}\otimes d_z q^\alpha$.
With $p=0$, $U^1_{q^\alpha}=q^\alpha_1/Q(q^\alpha)$, where
subscripts $1,2$ here are spatial entries. By (1) and integration
of $\partial_s q^\alpha_i=\partial_i q^\alpha_{\rm t}$,
$$
 q^\alpha_{\rm sp}=\alpha s\,\nabla f+O_{C^1_z}(\alpha s^2),
 \qquad Q(q^\alpha)=1+O_{C^1_z}(\alpha^2).
$$
Thus
$$
 d_z\Gamma^1{}_2
   = d_z U^1_{q^\alpha}\wedge d_z q^\alpha_2
   = \alpha^2s^2\big(\det D^2 f+O_f(s+\alpha^2)\big)
                                  dz^1\wedge dz^2 .
$$
Fix a disk about zero where the determinant is bounded below
by a positive constant. Taking $s_0$ sufficiently small, Stokes
on its positively oriented boundary gives
$|\oint\Gamma|\gtrsim_f\alpha^2s_0^2$. This calculation uses
the coordinate connection itself, with $\|\Gamma\|_\infty
\lesssim_f\alpha^2$, and requires no curvature identity.

Write $Y(z)=\widetilde e(rs,rz)$ and
$D_*=\|d_zY+\Gamma Y\|_\infty$ on the disk. If $D_*\ge\alpha^2$
we are done. Otherwise $\|d_zY\|_\infty\lesssim_{f,M_0}\alpha^2$.
For any fixed boundary value $Y_*$, integrate around the circle,
$$
 \oint(d_zY+\Gamma Y)
   =\left(\oint\Gamma\right)Y_*+O_{f,M_0}(\alpha^4).
$$
The right side has norm at least $c_{f,M_0,s_0}\alpha^2$ for
small $\alpha$ by the inverse bound. The left side is bounded
by the circumference times $D_*$. Dividing by $r$ proves (6).

By (2) this matches the order of D08a (1). It also gives, for
$L_0$ fixed and every such frame,
$$
 \int_I\|\mathbf D\widetilde e(t)\|_\infty\,dt
          \gtrsim_{f,M_0,s_0,L_0}\mathcal I(I)\simeq_{f,L_0}\alpha^2 .
$$
Indeed the lower bound holds on an interval of length $rs_0$.
The kernel and mass tests concern fixed pointwise estimates.
They give no lower bound on the regularity needed for local
well-posedness or on the norm of the final one-form operator.
