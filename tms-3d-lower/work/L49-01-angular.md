# L49-01 · Angular area from the coarse ray chord

26 December 2026 · [Card](L49.md) · [Article through §9](../review/2026-12-26-publication-07-final/main.tex)

**Conclusion.** The chord from $y$ to the coarse ray at time $s$
suffices under $\mathcal V\le C_1$. The pole depends on the two
events and the coarse flow. No height displacement of either endpoint
is needed. The argument below uses §§1–9 alone through the kernel
estimate. The comparison with L23 and the failed tests follow separately.

## One interval

Use the smooth exact graph of (2.10) in the slice-preserving chart
$y=C_pX$, $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$.
Here $q=dF\in C(J,H^\infty)$, $0<|J|\le1$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}$. On a closed $I\subseteq J$ of
length $d>0$, take (7.1)–(7.6) and (8.1), in particular
$$
\begin{aligned}
 M&=2^k\ge1,\qquad \lambda=2^j\ge\max(2,M),\qquad
 \mathcal P_M=1+Md,\qquad M\mathcal P_M\le C_0\lambda,\\
 A&=\mathsf S_kF,\qquad v=dA,\qquad h=F-A,\qquad
 \Lambda=\sum_{l\ge0}\min(M,2^l)\|P_lq\|_\infty,\\
 \mathcal J_k(B)&=M^{-1}\int_B\Lambda^2\,dt,\qquad
 \mathcal J=\mathcal J_k(I),\qquad
 U=M^2d/\lambda,\qquad \mathcal V=(\lambda/M)\mathcal J,\qquad
 D^2=U\mathcal V=Md\mathcal J .
\end{aligned}
$$
Use small $E,D$ and any one common interior $t_*$ satisfying
$d\Lambda(t_*)^2\le2M\mathcal J$. Keep $K=\Lambda(t_*)+M\mathcal J$,
$R=\Lambda+K$ and the original family on all restrictions, including
both faces. Constants allow the plane family, fixed profiles and $C_0$,
uniformly in the higher graph norms, scales, times and signs. We use
the entire sphere. The aperture $\min(1,(\lambda d)^{-1/2})$ corresponds
to transverse radius $\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$.
There is no summation over packets.

On $\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$ take
$H_v=\mathbf g_v^{-1}$, $u=\mathcal U|_{\eta=\omega}$,
$u(t_*,x,\omega)=x\cdot\omega$ and
$$
 V=L'_v=H_vdu,\qquad b_v^{-1}=-T_vu,\qquad
 L_v=b_vV=T_v+N_v,\qquad W=V/V^0=n_vL_v=(1,\mathsf w).
$$
Here $T_v=-n_vH_vdt$, $N_v$ points along the spatial gradient,
$n_v=1+O(E)$ and $b_v=1+O(E+D)$. The shift is included in
$\mathsf w$ by (7.12). The timelike margins for $q,v$ are at least
$3Q_p/4$ for small $E$. The coarse volume is
$n_v b_v\,dt\,du\,d\mu_{\gamma_{AB}}$. The measure in the estimate
is ordinary spherical area $d\omega$, independent of this volume.

Use $c=(\ell+v)(V)$, $\widetilde u=u+hc$ as in (7.22).
The null lift of $V$ pairs on the exact graph with $du+c\,dh$,
whose raised vector is $V-(Vh)U_q$ by (7.27). The differential of
the actual phase includes $h\,dc$. We transport the label of the
coarse eikonal only.

## The two fixed events

By exchange take $t\ge s$ and write $\Delta$ for the value at $(t,x)$
minus that at $(s,y)$, $\tau=t-s$, $R_0=|x-y|$, $S_0=R_0+\tau>0$.
Set $\sigma_0=E+D$ and
$$
 e_{st}=\min\left(E M^{-\delta},
        \sqrt{\mathcal J_k([s,t])/(M\tau)}\right)
$$
with just the first term when $s=t$. We prove for **every** $\nu>0$
$$
 \left|\{|\Delta\widetilde u|\le\nu\}\right|
 \lesssim\min\left(1,\frac{\nu}{S_0}
      +\mathbf1_{\{\tau/2\le R_0<2\tau\}}e_{st}^2\right).       \tag{1}
$$
In particular for $\nu\ge\lambda^{-1}$, $\mathcal V\le C_1$, the
bound is $C(1+C_1)\min(1,\nu/S_0)$. Indeed on the indicated range
$0<\tau$ and
$$
 \lambda S_0 e_{st}^2
 \le \frac{S_0}{\tau}\frac{\lambda}{M}\mathcal J_k([s,t])
 \le 3\mathcal V.                                               \tag{2}
$$
This is the only use of the forcing budget in the angular proof.

To distinguish the labels from the ambient vertical vector, write
$\mathfrak z=\partial_\eta\mathcal U$,
$\widetilde{\mathfrak z}=\partial_\eta(\mathcal U+h\mathcal C)$,
evaluated at $\eta=\omega$. Thus $\partial_x\mathfrak z=\mathcal Z$
with the label index first. By (7.2), (7.6), (7.11) and (7.23),
$$
 \big|d(h\partial_\eta\mathcal C)\big|
 \lesssim \frac{\Lambda}{M}
       +\frac{\Lambda}{M^2}(\mathcal P_M K+\Lambda)
 \lesssim\frac{\Lambda}{M}.
$$
In particular the instantaneous $\Lambda$ costs no factor
$\mathcal P_M$ in the mixed derivative. Along the straight spacetime
segment the resulting difference is bounded by
$C S_0\tau^{-1}\int_s^t(\Lambda/M)\,dl$ for $\tau>0$. The supremum and
Cauchy–Schwarz give $C S_0e_{st}$. At equal times integrate on the
spatial segment.

Let $\dot X_l=\mathsf w(l,X_l,\omega)$, $X_t=x$. By (7.17)
the coarse label is constant on this ray, even if $t_*$ is outside
$[s,t]$. Put $Q_0=X_s-y$ and
$\overline{\mathcal Z}=\int_0^1\mathcal Z(s,y+aQ_0,\omega)\,da$.
Then
$$
 \Delta\mathfrak z=\overline{\mathcal Z}Q_0,\qquad
 |\Delta\widetilde{\mathfrak z}-Q_0|
 \lesssim D|Q_0|+S_0e_{st}.                                  \tag{3}
$$
For a unit angular tangent $e$ the variation $J_e=\partial_eX_l$
satisfies $\dot J_e=(\partial_x\mathsf w)J_e+\partial_e\mathsf w$
with $J_e(t)=0$. By (7.6), (7.11) and (7.20),
$\int_I\|\partial_x\mathsf w\|_\infty\lesssim D$ and
$\|\mathsf w-\omega\|_{L^\infty_x C^1_\omega}\lesssim\sigma_0$.
Gronwall gives $|J_e(l)|\lesssim t-l$. Reinserting this bound yields
$|J_e(s)+\tau e|\lesssim\sigma_0\tau$. The undifferentiated integral
gives the value bound in
$$
 X_s=x-\tau\omega+r_0(\omega),\qquad
 \|r_0\|_{C^1_\omega}\lesssim\sigma_0\tau .                     \tag{4}
$$

For any unit speed meridian $\omega(\theta)$, positive homogeneity
and the chain rule at the original fixed events give exactly
$$
 f=\Delta\widetilde u=\omega\cdot\Delta\widetilde{\mathfrak z},
 \qquad
 f'=\omega'\cdot\Delta\widetilde{\mathfrak z}.                  \tag{5}
$$
The second identity differentiates the phase itself. Differentiating
the chord in (3) would introduce additional label derivatives for
which we have used no uniform unscaled bound.

## Pole and meridians

Full area suffices when $\nu/S_0$ exceeds a small fixed constant.
Otherwise (3)–(5) imply
$f=(x-y)\cdot\omega-\tau+O(\sigma_0S_0)$ since $e_{st}\le E$.
For $R_0<\tau/2$ the strip is empty. For $R_0\ge\tau/2$ let
$P(\omega)=x-y+r_0(\omega)$. Its length is at least $R_0/2$
and comparable to $S_0$. Normalization $P/|P|$ has Lipschitz
constant $O(\sigma_0\tau/R_0)$ in chord distance by (4), since
arc length is at most $\pi/2$ times chord distance. Thus it is a
contraction of the complete sphere for small $\sigma_0$. Write
$P(\omega_0)=a_0\omega_0$ at its fixed point, so
$a_0=R_0+O(\sigma_0\tau)\simeq S_0$.

On $\omega=\omega_0\cos\theta+e\sin\theta$, $e\perp\omega_0$ unit,
$0\le\theta\le\pi$, put $\alpha=|\omega-\omega_0|=2\sin(\theta/2)$.
Then $Q_0=a_0\omega_0-\tau\omega+O(\sigma_0S_0\alpha)$.
By (3) and (5) both errors satisfy
$$
 |f-(a_0\cos\theta-\tau)|+|f'+a_0\sin\theta|
 \lesssim\sigma_0(|a_0-\tau|+S_0\alpha)+S_0e_{st}.              \tag{6}
$$
The value excludes $\theta\ge2\pi/3$ on $|f|\le\nu$, since there
$a_0\cos\theta-\tau\le-a_0/2-\tau$. For $R_0\ge2\tau$ it also
excludes $\theta\le\pi/6$, since there
$a_0\cos\theta-\tau\ge(\sqrt3/2-1/2-O(\sigma_0))R_0$.
Hence $-f'\gtrsim S_0\sin\theta$ on this strip, including at equal
times with distinct spatial points.

For $\tau/2\le R_0<2\tau$ use $1-\cos\theta=\alpha^2/2$ in the
first part of (6). Absorbing $O(\sigma_0)|a_0-\tau|$ gives
$$
 |a_0-\tau|\lesssim
 \nu+S_0(\alpha^2+\sigma_0\alpha+e_{st}),
 \qquad
 |f'+a_0\sin\theta|\lesssim
 \sigma_0(\nu+S_0\alpha)+S_0 e_{st}                            \tag{7}
$$
on the **closed** strip. This works on either side of $a_0=\tau$.
Here $\sin\theta\ge\alpha/2$. Exclude
$\alpha<A_0(\nu/S_0+e_{st})$ with $A_0$ fixed sufficiently large.
The area up to chord radius $b'$ is $\pi\min(2,b')^2$, so the
cost is at most $C((\nu/S_0)^2+e_{st}^2)$ even if the cap covers
the sphere. On the retained strip $-f'\gtrsim S_0\sin\theta$
by (7) and small $\sigma_0$.

In both ranges the retained part of each meridian before imposing
the strip is an interval, possibly empty. Clip $f$ there to
$[-\nu,\nu]$. The two boundary levels have zero length because
each such point in the interior away from the poles has strictly
negative derivative and is isolated in its level. The clipped
function is absolutely continuous with derivative
$\mathbf1_{\{|f|<\nu\}} f'$ almost everywhere. Its total decrease
is at most $2\nu$, hence
$$
 \int_{\rm retained}\mathbf1_{\{|f|\le\nu\}}\sin\theta\,d\theta
 \lesssim \nu/S_0.
$$
Azimuthal integration and the discarded area prove (1).
Exchange of events negates $f$, preserving the strip. At coincidence
the phase difference vanishes identically and the area is $4\pi$.

## The row kernel and interval costs

For one sign $\epsilon$ use $\xi=\epsilon\lambda z\omega$, $z>0$,
so $d\xi=\lambda^3 z^2\,dz\,d\omega$ and
$\Phi_\epsilon=\epsilon\lambda z\widetilde u$.
In the unitary Fourier convention the kernel of row $i$ at $t$
times the adjoint of row $j$ at $s$ in (9.1) with this sign is
$$
 \frac{\lambda^3}{(2\pi)^3}
 \int_{\mathbb S^2}\int_0^\infty e^{\mathrm i\epsilon\lambda z f}
 z^2\vartheta(z)^2
 B_{\epsilon,i}(t,x,z,\omega)
 \overline{B_{\epsilon,j}(s,y,z,\omega)}\,dz\,d\omega ,
 \qquad B_\epsilon=(1,-\epsilon z\partial_t\widetilde u,
                    \mathrm i\epsilon z\partial_x\widetilde u).
$$
The antipodal map preserves area. The radial profile is real and
smooth with compact support away from zero and equals one on $[b_0,b_1]$.
By (7.11) and the correction bound the full amplitude has two
bounded radial derivatives, including the two rows and $z^2$.
Use volume at $\lambda|f|\le1$ and integrate twice by parts in
$z$ elsewhere. Under $\mathcal V\le C_1$, (1)–(2) give the
pointwise kernel bound relative to $dy$
$$
 |K_{ij}|\lesssim_{\vartheta,C_1}
 \lambda^3\sum_{l\ge0}2^{-2l}\min(1,2^l/(\lambda S_0))
 \lesssim_{\vartheta,C_1}\lambda^3(1+\lambda S_0)^{-1}.
$$
Use volume directly at coincidence. No spatial output projection
or angular partition has been inserted. This radial calculation is
separate from the fixed-time $L^2_\xi\to L^2_x$ bound (9.2).
It also gives an independent check of the order of the endpoint
time cost. For any measurable path $x(t)$ and $S'\subset I$ of
measure $d'$, the sampled row times its adjoint has Schur bound
$C\lambda^3\int_0^{d'}(1+\lambda r)^{-1}\,dr$ up to a factor two,
by integrating separately to the left and right. Fubini holds by
finite annular volume. Take increasing finite sets with dense union
in $\mathbb R^3$. The first maximizer of the modulus on each finite
set gives a measurable choice. Continuity in space and monotone
convergence give the $L^2_{S'}L^\infty_x$ bound
$C\lambda\sqrt{\log(1+\lambda d')}$ per unit input. Sum the five
rows and two signs after estimation. The finite time exponents are
a separate operator argument.

For sharp band data $d_s=(\lambda w_0,\mathrm i w_1)=\Pi_2d_s$
at any $s\in I$, (9.9) uses both signs in the lift
$f_s=\mathcal A_s^*\Pi_2(\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2)^{-1}d_s$
on the projected range. With $\beta_0=\min(1,b_0)$,
$\eta_*=C_\vartheta(E+D)\le\beta_0^2$, the input norm costs
$\beta_0^{-1}\|d_s\|_2$ and the complement including the ball costs
at most $\eta_*\beta_0^{-2}\|d_s\|_2$. The forcing costs
$C_\vartheta(D+\mathcal V)\|f_s\|_2$ in $L^1_I L^2_x$ by (9.2).
For a small error in this estimate one also takes $\mathcal V$ small.

There are zero restarts for restrictions of this family. For a
fixed $M,\lambda$ on a longer interval $B\subseteq J$, cutting at
accumulated mass $\eta>0$ of $U+\mathcal V+\mathcal I(q,\cdot)$
with $U(B)=M^2|B|/\lambda$, $\mathcal V(B)=(\lambda/M)\mathcal J_k(B)$
costs at most
$1+(U(B)+\mathcal V(B)+\mathcal I(q,B))/\eta$ pieces by additivity
and continuity. Then $D\le\eta/2$ on each piece and
$M\mathcal P_M/\lambda\le 1+\eta$, so one may use $C_0=2$ for
small $\eta$. This applies also to many separated bursts. Each new
piece needs its own launch, lift, complement and forcing estimate.
For $N_j$ pieces with input norms
bounded by $F_0$ and total observation length $d'$, summing the
squared endpoint bounds costs at most
$C F_0^2\lambda^2N_j\log(1+\lambda d'/N_j)$ by concavity. No product
of inverses or propagated data estimate follows from this count.

## Tests and limits of the conclusion

* On a plane $q=0$, $\widetilde u=x\cdot\omega-(t-t_*)$.
  For $x-y=\tau\omega_0$, $\tau>0$, the area is $2\pi\nu/\tau$
  up to $\nu=2\tau$. For opposite signs $t+s=2t_*$ and $x=y$
  make the scalar kernel $(2\pi)^{-3}\lambda^3\int\vartheta^2$,
  even for $\lambda\tau\gg1$. Sign pairing in the kernel is essential.
* For local parallel profiles $A=A(z_0)$, $F=F(z_0)$,
  $z_0=x\cdot\omega_0-t$, write $V_0=m^{-1}dz_0$,
  $\alpha_0=\ell(V_0)$ and $D_a=1+\alpha_0A'$. Direct contraction
  gives $\mathbf g_v(V_0,\cdot)=D_a\,dz_0$, and likewise for
  $q$ with $F'$ in place of $A'$. Thus along the indicated
  anchoring rays $u=z_0+t_*$, $V=V_0/D_a$ and
  $c=\alpha_0/D_a$, which can be nonzero on a tilt. In fact
  $d\widetilde u=(1+\alpha_0h'/D_a-\alpha_0^2hA''/D_a^2)dz_0$
  is null for $H_q$. On a patch carrying these profiles and the
  anchoring rays, $\mathsf w=\omega_0$ at this label. Transport gives
  $\mathfrak z=x-(t-t_*)\omega_0$, so
  $\partial_\eta\mathcal C=U_v^{\rm sp}-U_v^0\omega_0$ depends only
  on $z_0$. Thus for events separated by $\tau V_0$ both terms in
  (5) vanish at the parallel label. This checks the correction in
  [L23-04](L23-04-result.md). A nonconstant global transverse plane
  profile has infinite spatial norm. The test is local.
* A value error alone cannot replace (5). With $z'=1-\cos\theta$,
  replace $-\tau z'$ by $-\tau z'(1-\chi_0(z'/a))$ for a smooth
  cutoff equal to one up to $1$ and zero from $2$ on, $0<a\ll1$.
  The change is $O(\tau a)$ but the strip of width $\tau a^2$ has
  area at least $2\pi a$. This scalar perturbation violates the
  corresponding first angular derivative bound.
* Equation (3) is the first alternative before eq:disp-move in
  [dispersion §1](../tex/dispersion.tex). Its displaced chord also
  permits bounded $E^2M^{-2\delta}\mathcal V$ through a smaller
  excluded cap. Thus the budget here is sufficient. Its necessity
  is not claimed.
* The first unsupported enlargement would discard $e_{st}^2$ in
  (1) at $\nu=1/\lambda$ uniformly for small $E,D$ alone. This
  fails for the [tilted example](L23-01-cone.md) (S1)–(S11) and
  its [rank one specialization](L23-02b-degenerate.md) (1)–(4).
  The reviewed construction takes a spatial tilt $\ell_1>0$,
  $\ell_2\ne0$, $I=[0,1]$, $\gamma=2/3$, common good anchor
  $t_*=1/2$ and fixes a smooth exact graph and large $M$ before
  sending $\lambda$ to infinity. Here $\mathcal V\to\infty$.
  To check the implication, the directional derivative at $(0,0)$
  along $(1,\widetilde w_0)$ has a stationary zero bounded by
  $C_M(b_1^2+|b_2|^3)$ in local angular coordinates.
  At $(s,y)=(0,0)$, $(t,x)=(T_0,T_0\widetilde w_0)$, $T_0=\lambda^{-3/4}$,
  $L_0=\lambda T_0$, Taylor's formula gives
  $\lambda|f|\lesssim_M c'^2+c'^3+\lambda T_0^2$ on
  $|b_1|\le c'L_0^{-1/2}$, $|b_2|\le c'L_0^{-1/3}$.
  Taking $c'$ small and then $\lambda$ large gives area
  $\gtrsim_M L_0^{-5/6}\gg L_0^{-1}$. This uses one allowed
  anchor on the original interval. It makes no assertion for
  every anchor or for the physical Cauchy evolution.

The angular target and the same-sign kernel thus close with the
stated hypotheses. Transfer to a one-form with unrestricted input
frequencies still requires a separate projected recovery estimate.
The single-interval logarithmic examples in [L23-04](L23-04-result.md)
and the endpoint problem are unchanged. This is an independent
derivation for the coordinator. Review of the integrated §10 is
separate. No additional external source is needed.

## Versions used

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L49.md) | First distinct-time estimate | 7426042EF03F |
| [§1](../review/2026-12-26-publication-07-final/sections/introduction.tex) | eq:budget-outline | 5F2C8B601103 |
| [§2](../review/2026-12-26-publication-07-final/sections/geometry.tex) | eq:chart, eq:smooth-class | 13622645D624 |
| [§7](../review/2026-12-26-publication-07-final/sections/rays.tex) | (7.1)–(7.12), (7.17), (7.19)–(7.27) | BCADC91BEE7B |
| [§8](../review/2026-12-26-publication-07-final/sections/operators.tex) | (8.1), eq:op-pair | 399F9EAFDD49 |
| [§9](../review/2026-12-26-publication-07-final/sections/waves.tex) | (9.1)–(9.3), (9.8)–(9.10) | 0C67AF3D07AC |
| [Earlier module](../tex/dispersion.tex) | §1, eq:disp-chord through eq:disp-model, §3 | DB6E57711D97 |
| [Tilted graph](L23-01-cone.md) | (S1)–(S11) | E2A8E866EAA1 |
| [Degenerate direction](L23-02b-degenerate.md) | (1)–(4) | 7EC9B5B36965 |
| [Earlier review](L23-03b-check.md) | Verdicts for the exact graph | 99D07887B9C8 |
| [Earlier disposition](L23-04-result.md) | Moving the pole, failure at unrestricted forcing | 91E7844DABE3 |
