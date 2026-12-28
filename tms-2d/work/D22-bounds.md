# D22e · Homogeneous bounds in physical coordinates

23 December 2026 · [Cover](D22-scales.md) · [Chart norms](D19-construction.md) · [Geometry](D19-geometry.md)

## 1. The estimate on the common interval

For $\sigma>0$ use homogeneous spatial annuli
$\dot P_j=S_j-S_{j-1}$, $j\in\mathbb Z$, here with $S_j$
the full family of dilates, and put
$$
 \|U\|_{\dot X_\sigma(I)}^2=
   \sum_{j\in\mathbb Z}2^{2j\sigma}
                  \sup_{t\in I}\|\dot P_j U(t)\|_2^2 .
$$
Use $X_\sigma$ for the inhomogeneous version with a ball at
zero. Let $a=s-1\ge4/3$, $V=d\phi$ and
$\mathcal V=(\partial V,\Theta,\mathbf\Gamma,k)$, with positive
component norms and both spatial and time differentiations.
On the interval of D22b, with the smallness of D22d §1,
$$
 \|V\|_{\dot X_a(I_R)}+\|\mathcal V\|_{\dot X_{a-1}(I_R)}
             \lesssim_{s,A,q_*}\|P\|_{\dot H^a}. \tag{1}
$$
In particular D22c (2) gives
$$
 \sup_{I_R}\|V\|_{H^{s-1}}\lesssim_{s,A,q_*}\|P\|_{H^{s-1}}.
$$
For $R\le1$ the same estimate for the ordinary traces with
$\|D\|_{\mathcal H^s}$ on the right follows by integrating
the velocity. There is no factor depending on $M$.

Use D22d at each $l_i$, with $\delta$ small enough for
D22b §1. The local solutions agree with the original
graph on $B(x_i,2l_i)$ for $|t|\le R$ by D21a (2),
since initial agreement holds to radius $4l_i$ and
$l_i\ge R$. For $V-P$ use the perturbation slope
increment on this chart. For $\mathcal V$ use the
actual differentiated fields. In the unit physical
variables each array $U_i$ so obtained satisfies
$$
   \|U_i\|_{X_b([-1,1])}\lesssim_s\|D^{[i]}\|_{\mathcal H^s},
       \qquad b=a-d ,
 \tag{2}
$$
where $d=0$ for the increment and $d=1$ for the
differentiated fields.

## 2. Summation in the physical frequencies

Indeed (2) follows by dropping the fourth norm in D19a
(3) and using D19e §4. Returning through D21b (2)
mixes finitely many neighboring annuli, uniformly over
the plane family, and translates the spatial variables
by a time-dependent vector. Translation at fixed time
preserves each spatial $L^2$ norm. The time supremum
on each output is bounded by the corresponding finite
sum of input suprema. In physical coordinates the fields
are given by
$$
 \Theta=Q^{-1/2}\partial V,\qquad
 \mathbf\Gamma^\alpha_{\mu\nu}
     =Q^{-1}(m^{-1}V)^\alpha\partial_\mu V_\nu,\qquad
 k_{ij}=-n\mathbf\Gamma^0_{ij}.
$$
The linear changes preserve the slices. In the final
dilation of the chart each field carries $l_i^{-d}$.

For a finite family of cells let $u_{ik}=P_k U_i$ in
the unit variables, $k\ge0$ including the ball. Group
terms with $2^n\le 2^k/l_i<2^{n+1}$. Put
$$
\begin{aligned}
 F_n(t,x)&=\sum_{(i,k)\ {\rm in\ group}\ n}
    \lambda_i(x)l_i^{-d}u_{ik}(t/l_i,(x-x_i)/l_i),\\
 A_n^2&=\sum_{(i,k)\ {\rm in\ group}\ n}
              l_i^{2-2d}\sup_\tau\|u_{ik}(\tau)\|_2^2 .
\end{aligned}
$$
There is at most one $k$ per cell in a group. By bounded
overlap, the product rule and Bernstein, for every integer $m\ge0$,
$$
             \sup_{I_R}\|\partial_x^m F_n\|_2\lesssim_m 2^{mn} A_n .
$$
A cutoff derivative costs $C l_i^{-1}\le C2^{n+1}$.
At physical output $j$ take $m=0$ if $j\le n$ and an
integer $m>b$ otherwise. The gains on $2^{bn} A_n$
are $2^{-b(n-j)}$ and $2^{-(m-b)(j-n)}$ respectively.
Since $b>0$, Young's inequality and (2) cost at most
$$
 \sum_n 2^{2bn} A_n^2\lesssim_s
             \sum_i l_i^{2-2a}\|D^{[i]}\|_{\mathcal H^s}^2
$$
in the squared norm. This treats every low output.
For finitely many cells the frequency sums converge
in $L^2$ at fixed time. Exhaust the cells by the
partition on the already constructed $L^2$ fields.
Use Fatou after taking the time supremum at each
output. D22d (1) and addition of the initial slope
prove (1).

## 3. A conserved quantity for the difference from a plane

For $0<h\le R$ there is also a bound at order zero,
$$
 \sup_{|t|\le h}\|d\phi(t)-P\|_2
       \lesssim_{A,q_*}\|\min(1,h|D_x|)P\|_2 . \tag{3}
$$
Here $D_x=-i\partial_x$. We prove a local $L^2$ estimate
which avoids any derivative of the data in this norm.

On a fixed physical plane of slope $p$, set
$L(V)=\sqrt{Q(V)}$, $\mathcal J(V)=DL(V)$ and $r=df$
for the perturbation. Write $T_p=n_p^{-1}(\partial_t-\beta_p)$
for the constant future normal in the graph coordinates
of the plane. Define
$$
\begin{aligned}
 F_p(r)&=L(p+r)-L(p)-\mathcal J(p)^\alpha r_\alpha ,\\
 I^\alpha&=T_p^\alpha F_p(r)
       -r(T_p)(\mathcal J^\alpha(p+r)-\mathcal J^\alpha(p)).
\end{aligned}
$$
For a smooth exact solution $\partial_\alpha I^\alpha=0$.
The differentiated slope terms cancel by
$\partial_\alpha r_\beta=\partial_\beta r_\alpha$, and
the other divergence vanishes by the equation.

Use $D\mathcal J(p)=Q_p^{-1/2}H(p)$ from D21a §2.
Since $H(p)^{0\beta}r_\beta=-r(T_p)/n_p$, the expansion is
$$
       I^0=\frac{r(T_p)^2+g_p^{-1}(r_{\rm sp},r_{\rm sp})}
                        {2n_p\sqrt{Q_p}}+O(|r|^3).
$$
For uniformly small slope perturbations,
$I^0\simeq |r|^2$ and $|I|\lesssim |r|^2$.
Spatial exhaustion as in D22c §2 gives
$$
                    \sup_{|t|\le1}\|r(t)\|_2\lesssim\|r(0)\|_2 . \tag{4}
$$
Decrease the fixed smallness threshold to ensure this
range by D21b (3). The same inequality holds for all
admissible small constructed solutions by smooth
approximation and top convergence.

## 4. Initial oscillation and the slope in order zero

Use the fixed unit lattice at physical scale $h$.
In this paragraph $W=P(h\,\cdot)$ and $p_i$ is the
**ball average** of $W$ on $B(i,6)$. This change is
needed for $L^2$ comparison. It costs at most
$C\epsilon_0$ in the uniform estimate by comparing
the sample with the ball average using Poincaré and
an interior cutoff as in D21e (1). The required norm
of the gradient is on $B(i,6)$. Since $h\le R$,
$\mathcal A_h(P)\le\mathcal A_R(P)$. Writing bars for
averages on this ball, Poincaré gives
$$
 Q(p_i)=\overline{Q(W)}-\overline{|W_{\rm sp}-p_{i,\rm sp}|^2}
      +\overline{|W_0-p_{i,0}|^2}\ge q_*-C\epsilon_0^2 .
$$
Thus the same small solution construction applies with
the slack in D22b §1. D21a identifies the two local solutions
on $B(i,2)$ up to either unit time.

The initial perturbation slope has $L^2$ norm at most
$C\|W-p_i\|_{L^2(B(i,6))}$. For the cutoff derivative
use Poincaré for the height remainder with mean zero
against $\psi$. Apply (4) to this perturbation, subtract
the initial slope and sum the squares over cells. Back
in physical coordinates,
$$
\begin{aligned}
 \sup_{|t|\le h}\|d\phi(t)-P\|_2^2
 &\lesssim \sum_i\int_{B(hi,6h)}|P(x)-p_i|^2\,dx\\
 &\lesssim h^{-2}\int_{|z|\le12h}
                    \|P(\cdot+z)-P\|_2^2\,dz .
\end{aligned}
$$
The second inequality uses the double integral formula
for variance and bounded overlap of the balls. The
Fourier bound $|e^{iz\cdot\xi}-1|\le\min(2,|z||\xi|)$
proves (3). This supplies the factor $h$ on the low
gradient without a factor growing as $R$ decreases.
