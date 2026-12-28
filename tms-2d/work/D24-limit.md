# D24e · Top convergence and uniqueness

23 December 2026 · [Limit](D19-summation.md) · [Physical chart](D21-chart.md) · [Traces](D21-traces.md) · [Comparison](D21-restart.md)

## 1. Two geometric sums suffice

Use the ordinary trace part of D19a §3 and D19d §§1–4.
On the normalized plane put $q[D]=(D_1,\partial_xD_0)$.
Choose $c_N$ so that $\sup_l\|S_l\|_{H^{4/3}\to H^{4/3}}c_N$
and $c_N$ lie strictly inside all smooth thresholds. This
includes the conversion from the initial norm to the
whole-interval bound in D24c (5) for D24d. Suppose
$\|q[D]\|_{H^{4/3}}<c_N$, $D\in\mathcal H^s$, $s\ge7/3$.

Let $F^l$ solve from $S_lD$, $F^{-1}=0$, $f_l=F^l-F^{l-1}$.
Take integer $m\ge2$ with $d=m+1-s>0$. Put
$c_l=\|P_lD\|_{\mathcal H^s}$, $u_l=\sum_{j\le l}2^{-d(l-j)}c_j$.
For $I=[-1,1]$,
$$
 \sup_I\|P_k f_l[t]\|_{\mathcal H^s}\lesssim_s
 \begin{cases}
  2^{-(s-1/2)(l-k)}c_l,& k\le l,\\
  2^{-d(k-l)}u_l,& k>l .
 \end{cases} \tag{1}
$$
Take $m=\lfloor s\rfloor$ for the indicated constants.
For the first line use D24d (5) on $P_lD$ as the data
difference and change weights at the output. For the
second apply D24c (6) separately to both truncated graphs
and invert a spatial derivative for height. Their initial
slope norms at order $m$ cost at most $C_s2^{dl}u_l$.
Only a single output is taken from the smooth energy.
In particular $d=2/3,5/8$ at $7/3,19/8$.

One can also use D14a (2) at $\sigma=7/8$ for these two
orders, with $d=23/8-s$. This would use D13c (4) for
continuation. The integer argument above uses only
$\sigma=1/3$ in the graph estimates.

## 2. Passing the equation and the top norm

At each output add (1) over $l$ first. Discrete Young gives
a square sum in $k$ of the time suprema. The tail $l>N$
costs at most $C_s(u_N+\|c_{>N}\|_{\ell^2})$, by splitting
$u_l$ at $N$. This tends to zero uniformly on every converging
data sequence. At fixed truncation, D24d controls fixed
outputs, and D24c (6) controls the high tail. This proves
top continuity. For smooth data D24d identifies the limit
with the original solution. The same estimate passes to
the limit for any two data in this ball, including both
mixed norms. Thus arbitrary smooth approximations converge
to the same solution.

For the slope alone replace $c_l$ by
$\|P_l q[D]\|_{H^{s-1}}$. Invert the input derivative
for $l\ge1$. For $l=0$ estimate every slope output of
$F^0$ directly by D24c (6). The result is
$$
 \|q\|_{X_{s-1}(I)}\lesssim_s\|q[D]\|_{H^{s-1}} .
 \tag{2}
$$
The height ball in (1) includes the initial $L^2$ height.
The current passes in distributions by uniform convergence
of the slopes and the margin. Integrating the velocities
identifies $q=dF$ and preserves the ordinary traces.

For acceleration write $\partial_tq=\mathsf A^i(q)\partial_iq$.
Use only the spatial estimates of D19e §§1–4 for
$\gamma=s-2$. A coefficient increment at $j$ has the form
$B_j q_j$ with derivatives of $B_j$ costing $C_a2^{aj}$.
The trace product in D19e (4) has geometric decay
$2^{-(i-j)}$ for output $i>j+4$ and
$2^{-(\gamma+4/3)(j-i)}$ for $j>i+4$.
Thus $A(q)\partial_x q$ is continuous in $X_\gamma$,
bounded by the right side of (2). Time integration gives
$C^2_tH^{s-2}$ and continuous dependence, including at the
faces. No fourth norm of a velocity difference is needed.

## 3. The physical evolution before rough uniqueness

Subtract the affine height with slope $p$. For the physical
perturbation $f$, $C(t,x)=(n_pt,D_p(x+\beta_p t))$ from the
conventions and $F=f\circ C^{-1}$, D21b (1)–(2) give
$$
\begin{aligned}
 q&=C^{-T}df,\qquad
 F_{y^0}=n_p^{-1}(\partial_t-\beta_p\cdot\partial_x)f,\\
 \varrho U_q&=(\det C)^{-1}C\mathcal J(p+df),\qquad
 \mathcal J(V)=Q(V)^{-1/2}m^{-1}V .
\end{aligned} \tag{3}
$$
Use corresponding points throughout. The shift acts on the
whole height, including any cutoff. The trace maps preserve
$\mathcal H^b$ with bounded constants also for $b=1/2$.
Since $0<n_p\le1$, a uniform reduction of $c_N$ gives the
physical flow $\mathcal P_t^p$ of perturbations up to $|t|=1$.
For admissible initial and intermediate data,
$\mathcal P_\tau^p\mathcal P_h^p=\mathcal P_{\tau+h}^p$
when all three times are allowed. D21b (4) passes smooth
uniqueness through top convergence at both starts.

For two smooth full graphs use the stress current of
their difference $z$ against the future normal $T$ of the
first. The source is $(\widetilde H-H):\partial^2\widetilde\phi$,
bounded on compact sets by $C|dz|$. D21a (3)–(6) give
nonnegative side flux in both orientations $\iota=\pm1$
at inward speed one. Indeed for the future current $J$,
$m(J,J)=\mathbf g(J,J)-(d\phi(J))^2\le0$, so
$J^0+\iota\omega_iJ^i\ge0$ for outward unit $\omega$.
Integrate with $\sqrt Q\,dt\,dx$. Smooth coefficients suffice
to propagate equality. Convolve both data with the same
even positive mollifier, allow its support radius at the
initial ball and pass to the limit. This proves speed one
for constructed solutions even on different planes.

## 4. Recovering traces of a competitor

Use exactly the class of D24a §1. Locally write
$d\phi=(v,z)$, $A_z=1+|z|^2$, $s_v=v/\sqrt{A_z}$.
In the interior
$$
 z_t=\partial_xv,\qquad
 \partial_t\frac{s_v}{\sqrt{1-s_v^2}}
             =\operatorname{div}\frac z{\sqrt Q} .
$$
The first identity gives continuity of $z$ in $H^{1/3}$
and hence locally uniformly by interpolation. For the
second use nonnegative unit mass tests in a countable
basis of balls. Each tested momentum has an absolutely
continuous representative. Along common good times
approaching any interior time, spatial compactness gives
subsequential uniform limits of $s_v$ on smaller balls.
Two different limits would separate the tested momenta
on one ball since the derivative of $s/\sqrt{1-s^2}$
is at least one. This proves continuity also at saturation.

On the strict region invert the momentum and differentiate,
using the local primitive as in D20a §3 and D21c §2. Then
$$
 v_t=\mathcal B(v,z)=
 \frac{2v z\cdot\partial_x v+
       (Q\delta^{ij}-z_i z_j)\partial_i z_j}{A_z} .
 \tag{4}
$$
The right side is bounded locally in $L^\infty_tH^{1/3}_x$
independently of the lower margin by the multiplier bound
D20a (4). On almost every time line at fixed $x$,
contact has measure zero in time. Near a contact with
velocity sign $\sigma$, $v-\sigma\sqrt{A_z}$ vanishes on
the closed contact set. Its derivative off that set has an
integrable majorant since $z$ is absolutely continuous there
and across contact. Splitting any crossing interval at the
first and last zeros proves absolute continuity. Thus (4)
holds throughout in distributions. Time primitives and
interpolation give D21c (3) up to the faces, with weak top
and strong lower traces and continuous slopes.

## 5. Comparison at a common terminal time

At a point of agreement subtract the common tangent plane,
dilate by $R_0$ in space, time and height and cut off the
remainder to $B_5$, unchanged on $B_4$. D21e (1)–(4)
give on the available unit interval a slope bound
$E\lesssim R_0^{1/3}M_{\rm loc}+\omega(R_0)$ in $H^{4/3}$.
Here $M_{\rm loc}$ bounds both localized slopes and $\omega$
is their common time modulus in $C_x^0$. Use one small
$R_0$ on a compact comparison cone. Only the first graph
needs to stay strict to make the common planes admissible.

For either extension $G$ take a step from $t$ to $t+h$,
$|h|\le1$. Put $A_h=\mathcal P_h^p(G[t])$, $B_h=G[t+h]$.
Inside $B_4$ their slope paths differ by $O(E|s|)$ in
$H^{1/3}$ at elapsed time $s$, by (4), and by $O(E)$ in
$H^{4/3}$ after an interior cutoff. Interpolation gives
$O(E|s|^{5/6})$ in $H^{1/2}$. The state derivative
$(v,\mathcal B)$ is locally Lipschitz from slopes in
$H^{1/2}$ to $\mathcal H^{1/2}$ on this bounded top ball
by D21d (2). Integrating with $\eta=1$ on $B_2$ supported
in $B_3$ gives
$$
 \|\eta(B_h-A_h)\|_{\mathcal H^{1/2}}\lesssim E|h|^{11/6}.
 \tag{5}
$$
The patched datum $A_h+\eta(B_h-A_h)$ remains admissible
by D21d §2, including the cutoff derivative by time integration
of the velocities.

Compare successive restarts at the same terminal time.
By §3 replace $B_h$ there on the shrinking ball by the
patched evolution. Each cost in (5) pays one stability
constant. The sum is $O(E|t_*|\,{\rm mesh}^{5/6})$.
D21d §3 thus identifies the extension on $B_{2-|t_*|}$.
For a physical step of length $d<R_0/2$, at each target
center use any initial radius strictly between $d$ and
the smaller of $R_0$ and the clearance of prior agreement.
D21e §3 propagates equality with exactly speed one.
