# A1-01 · Angular sublevels and the two-time kernel

21 December 2026 · [Audit question](A1.md) · [Spacetime estimates](A1-01.md) · [Tests](A1-01-tests.md)

Use the smooth normalized graph, scales, common anchor and cutoff
of [A0-01](A0-01.md) throughout, $1/2\le\sigma\le2/3$. We use
[(D1)–(D8)](A0-01-phase.md) on the original slab $I$.
For $t\ge s$ in $I$ put $\tau=t-s$, $R=|x-y|$, $S_0=R+\tau$,
$\Delta v(\omega)=v(t,x,\omega)-v(s,y,\omega)$, and use the same
difference notation for other fields. For $S_0>0$ we prove
$$
 \boxed{\displaystyle
 |\{\omega\in\mathbb S^2:|\Delta v|\le\nu\}|
 \lesssim \min(1,\nu/S_0),\qquad \nu\ge\lambda^{-1}.} \tag{G1}
$$
Area uses the Euclidean unit sphere in the direction labels.
The spatial decay for $R\gg\tau$ will follow along with the time decay.
We only estimate the increments of the corrected phase.

## Graph quantities used

The future eikonal $u$ on $\mathbf g_a$ has
$V=L'_a=\mathbf g_a^{-1}du$, $b_a^{-1}=-T_a(u)\simeq1$,
$L_a=b_a V=T_a+N_a$. Its spatial velocity in normalized graph time is
$$
 w=V^{\rm sp}/V^0=n_a N_a^{\rm sp}-\beta_a,\qquad
 V^0=(n_a b_a)^{-1},
$$
where $n_a=1+O(e)$ and the shift $\beta_a=O(e)$ by (D2) and the
metric formula. This follows along the **coarse** rays, since only
$u$ solves their eikonal. We write $\mathscr U(t,x,\eta)$ for its
degree-one extension and $Z=\partial_\eta\mathscr U$,
$B_{ij}=\partial_{x^j} Z_i$. At $\eta=\omega$,
[(D3)–(D7)](A0-01-phase.md) give, with
$D=M^{1-\sigma}\sqrt{|I|X_{\sigma,I}}$ and $\mu=e+D+D^2$,
$$
 \begin{aligned}
 (\partial_t+w\cdot\partial_x)Z&=0,\qquad Z(t_*,x,\omega)=x,\\
 \|B-I_3\|_\infty+\int_I\|\partial_x w\|_\infty\,dt&\lesssim D+D^2,\\
 \|w-\omega\|_{L^\infty_{t,x}C^1_\omega}&\lesssim\mu,\qquad
 \|d(hc)(t)\|_{L^\infty_x C^1_\omega}
 \lesssim\min(eM^{-1/4},M^{-\sigma}B_\sigma(t)).
 \end{aligned} \tag{G2}
$$
Indeed $|\partial_x w|\lesssim E$ with $\int_I E\lesssim D+D^2$.
For the unscaled angular velocity derivative use
$\partial_{\eta_i}\partial_{x^j}\mathscr U=B_{ij}$ and the
Hamiltonian root. In $d(hc)=c\,dh+h\,dc$, the bound for
$c=(\ell+da)(V)$ in $C^1_\omega$ is order one. The $C^1_\omega$
cost of $dc$ is at most $CM$ by the mixed derivative argument
following (D7), so the $M\|h\|_\infty$ bound in (D2) suffices.
Here and below the $C^1$ norm controls all unit tangent derivatives.

For $\tau>0$ define
$$
 \gamma=\min\left(eM^{-1/4},
      M^{-\sigma}\sqrt{X_{\sigma,[s,t]}/\tau}\right)
$$
and at $\tau=0$ take just the first entry. Integrate (G2) along the
straight segment from $(s,y)$ to $(t,x)$. Its spatial speed for
$\tau>0$ is $R/\tau$. This gives
$$
 \begin{aligned}
 \|\Delta(hc)\|_{C^1_\omega}&\lesssim S_0\gamma,\\
 \gamma^2&\lesssim\delta/(\lambda\tau)\qquad(\tau>0).
 \end{aligned} \tag{G3}
$$
The second line uses $\lambda M^{-2\sigma}X_{\sigma,I}\lesssim\delta$.
At equal times use the spatial segment alone. For a single time
burst of length $d$ and mass $X_d$ in $[s,t]$, the integrated
$B_\sigma$ costs at most $\sqrt{dX_d}$. For disjoint bursts,
including any remaining time as another piece,
$\sum_i\sqrt{d_i X_i}\le\sqrt{\tau X_{\sigma,[s,t]}}$.
Neither the number of bursts nor their location relative to $t_*$
enters (G3).

## Transport and choice of pole

Let $Y(\omega)$ be the position at time $s$ of the coarse ray
ending at $(t,x)$ with label $\omega$. Write
$$
 Y(\omega)=x-\tau\omega+\mathfrak r(\omega),\qquad
 \|\mathfrak r\|_{C^1_\omega}\lesssim\mu\tau . \tag{G4}
$$
For the value integrate the velocity. At an intermediate time
$l\in[s,t]$ let $J(l)$ be the derivative of the position in a
unit label direction $e_\theta\in T_\omega\mathbb S^2$, keeping
the terminal point fixed. Then
$\dot J=\partial_x w\,J+\partial_{e_\theta}w$, $J(t)=0$.
The integral bound on $\partial_x w$ gives $|J(l)|\lesssim t-l$.
Subtract $(l-t)e_\theta$ and integrate again to obtain (G4).
There is no change of phase or anchor on crossing $t_*$.

Transport, Euler's identity and differentiation along any
unit-speed meridian $\theta\mapsto\omega(\theta)$ give
$$
 \begin{aligned}
 \Delta Z
  &=Z(s,Y,\omega)-Z(s,y,\omega)
   =\left(\int_0^1 B(s,y+l(Y-y),\omega)\,dl\right)(Y-y),\\
 \Delta u&=\omega\cdot\Delta Z,\qquad
 \partial_\theta\Delta u=\omega'(\theta)\cdot\Delta Z .
 \end{aligned} \tag{G5}
$$
In the last identity differentiate the original homogeneous phase
at the two fixed endpoints. This avoids differentiating the averaged
matrix. Its error from $I_3$ is $O(D+D^2)$.

Only $0<\nu\le c_0 S_0$ needs proof, for a small fixed $c_0$.
For $R<\tau/2$, (G3)–(G5) give
$\Delta v\le R-\tau+C(\mu+\gamma)S_0<-\nu$ for small $e,\delta$.
For $R\ge\tau/2$ we give a choice of pole independent of any
uniqueness of closest points. Put $P(\omega)=x-y+\mathfrak r(\omega)$.
Then $|P(\omega)|\simeq R\simeq S_0$.
The map $\omega\mapsto P(\omega)/|P(\omega)|$ is a contraction
in Euclidean chord distance on the sphere. Its Lipschitz constant
is at most $C\mu\tau/R$ by (G4), since great-circle distance is at
most $\pi/2$ times chord distance. Decrease $e,\delta$ so this
constant is below $1/2$. Its fixed point $\omega_0$ satisfies
$$
 P(\omega_0)=r_0\omega_0,\qquad r_0=R+O(\mu\tau),\qquad
 Y(\omega_0)-y=(r_0-\tau)\omega_0 .
$$
The pole can depend on the pair of spacetime points. Hold it fixed
during angular differentiation. Along any meridian from it,
$\mathfrak r(\omega)-\mathfrak r(\omega_0)=O(\mu\tau\theta)$,
and $|Y-y|\lesssim |r_0-\tau|+\tau\theta$. Thus
$$
 \Delta Z=r_0\omega_0-\tau\omega+
                O\big(\mu(|r_0-\tau|+\tau\theta)\big).
$$
Pair separately as in (G5) and use (G3) to obtain
$$
 \begin{aligned}
 \Delta v&=r_0\cos\theta-\tau+O(\mathcal E),\\
 \partial_\theta\Delta v&=-r_0\sin\theta+O(\mathcal E),\\
 \mathcal E&=\mu(|r_0-\tau|+\tau\theta)+S_0\gamma .
 \end{aligned} \tag{G6}
$$

The earlier [closest-foot argument](O1-01-dispersion.md) in
[the affine calculation](L1-01-optics.md) also works in its
narrow belt $|R-\tau|\le c_1\tau$. In fact at any minimizer of
$|Y-y|^2$ the displacement annihilates the image of the label
tangent plane by $\partial_\omega Y$. By (G4) its tangential part
is $O(\mu|Y-y|)$. Its length is at most $(c_1+C\mu)\tau$ by
comparison with $(x-y)/R$. Writing $\beta=(Y-y)\cdot\omega_0$
there gives $Y-y=\beta\omega_0+O(\mu|\beta|)$, also at zero
displacement. This yields (G6) with $r_0=\tau+\beta$ for any such
minimizer. No derivative of a selection of minimizers is used.

## Angular area

Use the contraction pole for the entire range $R\ge\tau/2$.
On the strip $|\Delta v|\le\nu$, (G6) excludes
$\theta\ge2\pi/3$ by $r_0\simeq S_0$ and smallness.
First use the **value** in (G6) and
$r_0-\tau=(r_0\cos\theta-\tau)+r_0(1-\cos\theta)$.
Absorbing the $C\mu|r_0-\tau|$ term gives
$$
 |r_0-\tau|\lesssim\nu+S_0(\theta^2+\mu\theta+\gamma).
$$
Hence throughout the strip
$$
 |\partial_\theta\Delta v+r_0\sin\theta|
 \lesssim S_0\big(\mu\theta+\mu\nu/S_0+\gamma\big). \tag{G7}
$$
The exterior and the near cone use this inequality at different angles.

* For $R\ge2\tau$, $r_0-\tau\gtrsim S_0$ and the strip also
  excludes a fixed cap about $\theta=0$. This follows directly
  from the value in (G6) for small $c_0,\mu,\gamma$.
  Thus $\partial_\theta\Delta v\le-cS_0\sin\theta$ on the strip,
  including for $\tau=0$, $R>0$.
* For $\tau/2\le R<2\tau$, remove the cap of radius
  $C_*(\nu/S_0+\gamma)$ about the pole. Choose $C_*$ sufficiently
  large using the constants in (G7), then $c_0,e,\delta$
  sufficiently small. Since $\sin\theta\gtrsim\theta$ for
  $0\le\theta\le2\pi/3$, the same derivative inequality holds
  on the remaining strip. The removed area is at most
  $C((\nu/S_0)^2+\gamma^2)$.

At fixed azimuth use $z=1-\cos\theta$, so $d\omega=dz\,d\varphi$.
On the remaining strip $\partial_z\Delta v\le-c S_0$.
This controls its length even though we have no such inequality
off the strip. A gap between two strip points on the retained
meridian would have both endpoints on the same boundary value,
since its image lies in one complementary half-line. At one of
these endpoints the derivative could not be strictly negative.
Thus the strip there is an interval, possibly empty or a point,
of length at most $2\nu/(cS_0)$. The excluded poles have zero
area. Integration in azimuth yields, even for $\nu>0$,
$$
 |\{|\Delta v|\le\nu\}|\lesssim
 \min\left(1,\frac{\nu}{S_0}+
        \mathbf1_{\{\tau/2\le R<2\tau\}}\gamma^2\right).
$$
For $\nu\ge\lambda^{-1}$ the extra term on the belt costs at most
$C\delta/(\lambda\tau)\lesssim\delta\nu/S_0$ by (G3). This proves
(G1). There is no summation over angular annuli or use of a second
angular derivative of the correction.

## Same-sign kernel

Write $\xi=\epsilon\lambda r\omega$ with $r>0$,
$d\xi=\lambda^3r^2dr\,d\omega$. Write $\chi(r)$ for the radial
profile. The phases are $\epsilon\lambda r v$, and the rows in
[A1](A1.md) have respective amplitude factors
$$
 A_{\epsilon,0}=1,\qquad
 (A_{\epsilon,1},\ldots,A_{\epsilon,4})
       =i\epsilon r(\partial_t v,\partial_x v).
$$
The time row differs by a constant unit factor from the second
entry of $\mathcal B_t$ in A0. For the kernel of
$R_{\epsilon,j}(t)R_{\epsilon,k}(s)^*$ with coordinate measures,
$$
 K_{\epsilon,jk}(t,x,s,y)=
 \frac{\lambda^3}{(2\pi)^3}\int_{\mathbb S^2}\!\int_0^\infty
  e^{i\epsilon\lambda r\Delta v}\chi(r)^2 r^2
  A_{\epsilon,j}(t,x,r,\omega)\overline{A_{\epsilon,k}(s,y,r,\omega)}
  \,dr\,d\omega .
$$
By (G2) and (D8), $dv$ is bounded. It is independent of $r$.
Two integrations in $r$ where $\lambda|\Delta v|\ge1$ give
the weight $C_\chi(1+\lambda|\Delta v|)^{-2}$, using the volume
bound elsewhere. There are no radial boundary terms. For
$\lambda S_0\ge1$ integrate this weight by the first sublevel
$\nu=1/\lambda$ and successive doublings, using
$$
 \sum_{l\ge0} 2^{-2l}\min(1,2^l/(\lambda S_0))
 \lesssim(\lambda S_0)^{-1}.
$$
For $\lambda S_0<1$ use the whole sphere. Exchanging the endpoints
and the two row indices conjugates the kernel. Thus for all times
$$
 \boxed{\displaystyle
 |K_{\epsilon,jk}(t,x,s,y)|\lesssim_\chi
 \frac{\lambda^3}{1+\lambda(|t-s|+|x-y|)}.} \tag{G8}
$$
This implies (A1) including short times. For an angular input cap
of aperture $\vartheta$ with bounded cutoff independent of $r$,
the additional area bound is $C\lambda^3\vartheta^2$.
For the whole input a square partition $\sum_\kappa|\chi_\kappa|^2=1$
sums inside the angular integral, with no cost for the number of
caps. Both rows of the composition use the same input frequency.
No spatial output restriction was made, even at zero.
