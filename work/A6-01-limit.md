# A6-01 · Uniform interval, comparison of radii and exact recovery

21 December 2026 · [Energy](A6-01-energy.md) · [Tests](A6-01-tests.md) · [Result](A6-01.md)

Use [the coefficient ball and cutoff (E1)–(E9)](A6-01-energy.md).
All spatial norms use $dz$ and positive component sizes. Put
$K_0=\|\check\rho\|_1\ge1$ with the convolution convention in (E5).
For data $f_0,f_1\in H^\infty_x$, set
$$
 \begin{aligned}
 F_0(z)&=f_0(D_p^{-1}z),\\
 q^{\rm in}(z)&=\left(n_p^{-1}(f_1-\beta_p\cdot\partial_x f_0),
                         D_p^{-T}\partial_x f_0\right)(D_p^{-1}z),
 \qquad M_0=\|q^{\rm in}\|_{H^3_z}.
 \end{aligned} \tag{L1}
$$
In particular $q^{\rm in}_{\rm sp}=\partial_z F_0$. Use an interior
margin $0<\delta\le d_*$, $\|q^{\rm in}\|_\infty\le d_*-\delta$.
Consider real radii $R\ge1$ satisfying
$$
 \|J_Rq^{\rm in}\|_\infty\le d_*-3\delta/4 . \tag{L2}
$$
Every sufficiently large radius works, since
$\|(J_R-I)q^{\rm in}\|_\infty\lesssim R^{-3/2}M_0$
by Fourier Cauchy–Schwarz with $|\xi|^{-3}$ on $|\xi|\ge R$.
For $\|q^{\rm in}\|_\infty\le d_*/(4K_0)$ take $\delta=d_*/2$.
Then all radii work and the initial cutoffs have size at most $d_*/4$.

## Uniform interval

For fixed $R$ the vector field $\mathcal V_R(v)=J_R(H^i(v)\partial_iJ_R v)$
is locally Lipschitz on the open set $\|v\|_\infty<d_*$ in $H^3$.
In fact the outer multiplier maps $L^2$ into $H^3$ at cost $C(1+R)^3$.
Split the difference at $v,w$, using the coefficient difference in
$L^\infty$ against $\partial_i J_R w$ in $L^2$, and the other term
with $\partial_i J_R(v-w)$ in $L^2$. Thus
$$
 \|\mathcal V_R(v)-\mathcal V_R(w)\|_{H^3}
 \le C(1+R)^3(1+\|w\|_{H^3})\|v-w\|_{H^3} .
$$
Banach space local ODE existence and uniqueness apply. For
$q_R(0)=J_Rq^{\rm in}$, integration in $H^3$ preserves support
in $|\xi|\le2R$, so $q_R$ is $C^1$ in every $H^m$ at fixed $R$.
At a finite open end with bounded $H^3$ norm and positive distance
from the slope boundary, this estimate with $w=0$ gives bounded
$H^3$ time derivative. There is an $H^3$ limit inside the open set
and the ODE continues there.

Let $M\ge M_0$ and
$$
 I_M=[-T_M,T_M],\qquad T_M=c\delta/(1+M).
$$
In the following bootstrap one can allow initial $H^3$ size
$\le K_0 M$ **before** $J_R$ and size $\le d_*-5\delta/8$
in $L^\infty$ **after** $J_R$. This slack will also cover a
second smoothing of the data. Take $M>0$ and write $C_S$ for
the constant in $\|\partial_z v\|_\infty\le C_S\|v\|_{H^3}$,
which follows by Fourier Cauchy–Schwarz. Choose
$B_0\ge4\sqrt{b_3/a_3}\,K_0^2$ with $a_3,b_3$ from (E9).
As long as $\|q_R\|_{H^3}\le B_0M$ and $\|q_R\|_\infty<d_*$,
(E6), (E9) in either direction give on $I_M$
$$
 \begin{aligned}
 \|q_R(\tau)\|_{H^3}
 &\le\sqrt{b_3/a_3}\,K_0^2M\exp(C_3 C_S B_0 c\delta/2)
       \le B_0 M/2,\\
 \|q_R(\tau)-q_R(0)\|_\infty
 &\le D C_S B_0 c\delta\le\delta/8 .
 \end{aligned} \tag{L3}
$$
Choose $c>0$ so the exponential is at most two for $\delta\le d_*$
and $D C_S B_0 c\le1/8$. This gives a strict improvement to
$\|q_R\|_\infty\le d_*-\delta/2$, and below $d_*/2$ in the
all-radii case with initial cutoff size $\le d_*/4$.
Continuity and the ODE continuation above give the full interval.
For $M_0=0$ the unique solution is zero.
For the original data and every integer $m\ge0$, integrate (E9)
on that same interval to get
$$
 \|q_R\|_{C(I_M;H^m)}
 \le \sqrt{b_m/a_m}\,K_0\exp(C_m C_S B_0 c\delta/2)
       \|q^{\rm in}\|_{H^m} . \tag{L4}
$$
The interval is independent of $m$, $R$ and $\|F_0\|_2$.

## Residual and common frequencies

Write $H_R^i=H^i(q_R)$ and define the unregularized equation error
$$
 \begin{aligned}
 \mathfrak r_R&=\partial_\tau q_R-H_R^i\partial_i q_R\\
  &=(J_R-I)(H_R^i\partial_i J_Rq_R)
                   +H_R^i\partial_i(J_R-I)q_R .
 \end{aligned}
$$
Two spatial derivatives on $H_R^i\partial_iJ_R q_R$ give products
of positive orders $a_j$ summing to three, on $q_R$ or $J_Rq_R$,
times bounded coefficients. Assign $6/a_j$ to each factor in (E2).
The cost in $L^2$ is $C\|\partial_z^3 q_R\|_2$ since the extra
undifferentiated norms are bounded on the coefficient ball.
Using $|1-\rho(\xi/R)|\lesssim R^{-2}|\xi|^2$ on both terms gives
$$
 \|\mathfrak r_R\|_{C(I_M;L^2)}\lesssim M_0 R^{-2}. \tag{L5}
$$
This implies the requested $C(M_0+M_0^2)/R$. The improved power
is [attained on the lower rows](A6-01-tests.md).

For $R,R'$ satisfying (L2), put $r=\min(R,R')$,
$P=\rho(-2i\partial_z/r)$, $V=q_R-q_{R'}$, $w=PV$.
Since $P$ is supported in $|\xi|\le r$, $P J_R=P J_{R'}=P$,
including at the outer edge. In particular $w(0)=0$. For any
Lipschitz matrix $A$ with bounded entries,
$$
 \|[P,A]\partial_i h\|_2\lesssim\|\partial_z A\|_\infty\|h\|_2.
 \tag{L6}
$$
Indeed integrate by parts in the displacement $z'$ in the kernel
$\kappa(z')(A(z-z')-A(z))\partial_i h(z-z')$.
The two bounds use $\||z'|\partial_i\kappa\|_1+\|\kappa\|_1\lesssim1$,
uniformly even for $r=1$.

For $S=R,R'$ write
$e_S=[P,H_S^i]\partial_i(J_S-I)q_S$.
Here $P\mathfrak r_S=e_S$ exactly. Apply $P$ to the difference to get
$$
 \partial_\tau w=H_R^i\partial_i w+[P,H_R^i]\partial_i V+
    P\big((H_R^i-H_{R'}^i)\partial_i q_{R'}\big)+e_R-e_{R'}. \tag{L7}
$$
For any integer $m\ge3$ put $A_m=\|q^{\rm in}\|_{H^m}$.
By the support of $1-P,1-J_S$ and (L4),
$$
 \|(I-P)V\|_2+\|(J_S-I)q_S\|_2\lesssim_m r^{-m}A_m .
$$
Thus (L6) and the pointwise Lipschitz bound on $H^i$ give a total
source after the principal term of size at most
$C_m M_0(\|w\|_2+r^{-m}A_m)$, using (L4) at $3$.
This includes any high input with small product output.

For $w_\tau=H_R^i\partial_i w+G$ the energy derivative is
$$
 \frac d{d\tau}\langle w,\mathsf S(q_R)w\rangle
 =\langle w,(\partial_\tau\mathsf S-\partial_i(\mathsf S H_R^i))w\rangle
       +2\langle w,\mathsf S G\rangle .
$$
Use (E6) and integrate the inequality for the square root after
adding a positive constant under it, then let the constant decrease
to zero. Gronwall, $M_0T_M\lesssim1$ and $w(0)=0$ give
$\|w\|_{C L^2}\lesssim_m r^{-m}A_m$. Add the tail $(I-P)V$
and interpolate with (L4) by Fourier Hölder at each time. Thus
$$
 \boxed{\displaystyle
 \|q_R-q_{R'}\|_{C(I_M;H^a)}\lesssim_m r^{a-m} A_m ,
              \qquad 0\le a\le m,\quad m\ge3\text{ integer}.} \tag{L8}
$$
At $m=3$ the only size on the right is $M_0$. Direct use of
(L5) over a fixed time would lose one power of $r$ in $L^2$.
The additional power in (L8) uses (L6) only on the shared frequencies.

## Recovering a minimal graph

Take $M=M_0$. For each finite $a$ choose an integer $m>\max(2,a)$.
Completeness and (L8) give a single limit $q$ in every $C(I_M;H^a)$.
The limiting estimates (L3)–(L4) hold. By (L5) and strong convergence,
the integrated system passes to the limit in $L^2$,
$$
 q(\tau)=q^{\rm in}+\int_0^\tau H^i(q)\partial_i q\,d\sigma .
$$
The integrand is continuous in all $H^m$ by (E3)–(E4) and the
mean value formula for the coefficients, separating off their constants.
Differentiate this identity repeatedly, using the same products
at successively higher spatial orders. This gives full time smoothness.

Let $q_{R,0}$ denote the time component. For the prescribed height
$F_R=J_RF_0+\int_0^\tau q_{R,0}(\sigma)\,d\sigma$, the lower rows give
$$
 \partial_\tau q_{R,i}=\partial_i J_R^2 q_{R,0},\qquad
 q_{R,i}-\partial_i F_R=\int_0^\tau
      \partial_i(J_R^2-I)q_{R,0}(\sigma)\,d\sigma . \tag{L9}
$$
The initial spatial identity uses (L1). The right side has $L^2$
norm at most $C|\tau|M_0R^{-2}$ by (L4). See [the sharper test](A6-01-tests.md)
for its time dependence. In the limit,
$F=F_0+\int_0^\tau q_0(\sigma)\,d\sigma$ satisfies $d_y F=q$.
The first row now gives exactly
$\mathbf g_q^{\alpha\beta}\partial_{\alpha\beta}F=0$.
For $f(t,x)=F(C(t,x))$, (L1) yields
$f(0)=f_0$ and
$\partial_t f(0)=n_p q_0(0,D_px)+\beta_p\cdot\partial_x f_0=f_1$.
By [A5-01 (C1)–(C3)](A5-01-coordinates.md) this gives
$\phi=p_0t+p_{\rm sp}\cdot x+f$ in the original harmonic graph
coordinates, with $Q(d\phi)\ge Q_p/2$,
$\Theta=Q(d\phi)^{-1/2}\partial^2 f$ and
$$
 \partial_\alpha\left(
 \frac{m^{\alpha\beta}\partial_\beta\phi}{\sqrt{Q(d\phi)}}\right)=0 .
$$
Indeed expanding the divergence yields
$Q^{-1/2}\mathbf g_x^{\alpha\beta}\partial_{\alpha\beta}\phi$.
The interval is $|t|\le T_M/n_p$ and
$\|f(t)\|_2\le\|f_0\|_2+C|t|\|(f_1,\partial_x f_0)\|_2$
by (L4) at order zero. If $M_0=0$ the perturbation is constant,
hence zero for $f_0\in L^2$.

## Uniqueness and continuation

For two exact solutions in this ball in the same chart, replace
$H_R^i$ in the energy identity after (L7) by $H^i(q)$. The source
for $w=q-\widetilde q$ is
$(H^i(q)-H^i(\widetilde q))\partial_i\widetilde q$.
With $I_{\tau_0,\tau}$ the closed interval between the times, this gives
$$
 \|w(\tau)\|_2\lesssim
 \exp\left(C\int_{I_{\tau_0,\tau}}
      (\|\partial_z q\|_\infty+\|\partial_z\widetilde q\|_\infty)\,d\sigma\right)
 \|w(\tau_0)\|_2 . \tag{L10}
$$
Equal heights at $\tau_0$ then give uniqueness for equal slope data.
The dependence on the spatial Lipschitz integral is explicit.

If an exact smooth Sobolev solution has $\|q\|_\infty\le d_*-\delta$
and $\|q\|_{H^3}\le M$ up to a finite open endpoint, start from a
slice less than $T_M/2$ from that endpoint. Use the existing height
on that slice, (L2) for large radii and the same construction with
time origin translated. The interval extends beyond the endpoint
and (L10) identifies the solutions on the overlap. No uniform bound
on higher norms or on the height itself enters the restart time.
