# D17e · Sharpness for the signed equation

22 December 2026 · [Estimate](D17-geometry.md) · [Smooth existence](D14-limit.md) · [Pairing](D17-traces.md)

## 1. A family of exact graphs

Fix any plane of D17a, $1/3\le\sigma\le1/2$, and a
small $e>0$. For each $0<h\le1$ we will exhibit a
smooth exact graph on $[0,h]$ or $[-h,0]$ with
$\varepsilon_\sigma\simeq e$ at $t_*=0$. We take $s_0=0$.
For data of size comparable to one, both trace components
of the difference $w-y$ and both weighted mixed norms in
D17a (1) will have size comparable to $e^2h^{2\sigma}$.
The examples allow either local sign of $\mathcal V$.

First work on the two unit halves in variables $(\tau,z)$,
with spatial position $z$. Take a real
$\chi\in C_c^\infty(\mathbb R^2)$ equal to one on $B_2$.
For $\iota=\pm1$ set
$$
 p_\iota(\tau,z)=
       \tfrac12\big((z_1-\tau)^2+\iota(z_1+\tau)^2\big),
 \qquad \delta=e h^\sigma .
$$
The two summands have distinct null covectors. Prescribe
$(f_\delta,\partial_\tau f_\delta)|_0=\delta\chi(p_\iota,\partial_\tau p_\iota)|_0$
as perturbation data for the exact graph over the chosen
plane. Write $q_\delta=df_\delta$ in these variables. The height
or velocity may vanish identically at zero, but the slope
data are nonzero in both cases.

D14b §4 gives the graph on both unit halves. For every
fixed integer $m\ge1$,
$$
 \sup_{|\tau|\le1}\|q_\delta(\tau)\|_{H^m}\lesssim_m \delta .
$$
Indeed D13a (1)–(2) ensures the hypotheses of D14c (1)
on both halves. Integrating that energy gives the bound
from the fixed profiles. The slope equation then gives
the same bound for any fixed number of time and space
derivatives in $L^\infty$, using higher $m$. In particular
$\Theta_\delta=O(\delta)$ and $\partial\Theta_\delta=O(\delta)$, with uniform
constants in the unit variables.

## 2. The leading signed term

Use the subscript $\delta$ for coefficients in unit variables.
On $B_1$ at $\tau=0$, all mixed and spatial second
derivatives of $f_\delta$ agree with those of $\delta\,p_\iota$.
The remaining entry satisfies
$$
 \partial_{\tau\tau} f_\delta=\delta\,\partial_{\tau\tau}p_\iota+O(\delta^2).
$$
Indeed $H_\delta=m^{-1}+O(\delta)$, $\square_m p_\iota=0$ and
$H_\delta^{00}$ is bounded away from zero. Since
$a_\delta=a_0+O(\delta)$ and $\varrho_\delta=1+O(\delta)$, D17a §4 gives
$$
 B_\delta=\varrho_\delta\mathcal V_\delta,\qquad
 B_\delta(\tau,z)=8\iota a_0^2 \delta^2+O\big(\delta^2(\delta+|\tau|)\big)
                \quad (z\in B_1). \tag{1}
$$
This uses $\|\partial_\tau B_\delta\|_\infty\lesssim \delta^2$.
Globally $\|B_\delta\|_\infty\lesssim \delta^2$. Take $e$ small
and then $0<\tau_0<1$ sufficiently small uniformly in
the plane bounds. The local signed square has size
comparable to $\delta^2$ on $|\tau|\le\tau_0$, $z\in B_1$.

Fix real $b\in C_c^\infty(B_1)$ with $\|b\|_2=1$.
Let $W$ solve $(\square_{\mathbf g_\delta}+\mathcal V_\delta)W=0$
and $Y$ solve $\square_{\mathbf g_\delta}Y=0$, both with
ordinary data $(b,0)$ at zero. Thus their canonical
momenta agree, including the shift. By D17a (1) at
unit length and D16a (7),
$$
 \sup_{|\tau|\le1}\|W\|_2\lesssim1,\qquad
 \|Y(\tau)-b\|_2\lesssim|\tau| .
$$
Put $D=W-Y$. For the one-form $dD$ the source is
$(-\mathcal V_\delta W,0)$ and the initial form vanishes.
By D08c (1) on the intervening interval,
$$
 \|dD(\tau)\|_2+\|\pi_D(\tau)\|_2\lesssim \delta^2|\tau|,
 \qquad \|D(\tau)\|_2\lesssim \delta^2|\tau|^2 . \tag{2}
$$
In particular $\|W(\tau)-b\|_2\lesssim|\tau|$.

## 3. The actual difference from free evolution

From (1)–(2) and Cauchy–Schwarz on the full slice,
$$
 \int B_\delta W Y\,dz=8\iota a_0^2 \delta^2+
                           O\big(\delta^2(\delta+|\tau|)\big) .
$$
Indeed replacing $W,Y$ in turn by $b$ costs at most
$C \delta^2|\tau|$. Thus the cutoff region outside $B_1$
causes no uncontrolled contribution. The oriented pairing
D17b (7) yields
$$
 \Omega(Z_D,Z_Y)(\tau)=-8\iota a_0^2\delta^2\tau+
                      O\big(\delta^2|\tau|(\delta+|\tau|)\big).
$$
By D16a (7) the free momentum is bounded in $L^2$.
The term with $D\pi_Y$ and the error from $Y-b$ in
the other term cost $O(\delta^2|\tau|^2)$ by (2). It follows
that
$$
 \int\pi_D b\,dz=8\iota a_0^2 \delta^2\tau+
                      O\big(\delta^2|\tau|(\delta+|\tau|)\big).
$$
Since $c_\delta=1+O(\delta)$, $\beta_\delta=O(\delta)$ in D16a (4),
replacing $\pi_D$ by $\partial_\tau D$ costs at most
$C \delta^3|\tau|$. Integration gives
$$
 \int D b\,dz=4\iota a_0^2 \delta^2\tau^2+
                         O\big(\delta^2|\tau|^2(\delta+|\tau|)\big). \tag{3}
$$
After decreasing $e,\tau_0$ once more, both pairings
against $b$ have magnitude at least $c \delta^2$ throughout
$\tau_0/2\le|\tau|\le\tau_0$. The second one gives the
same lower bound for every fixed spatial $L^r$ norm of
$D$ there by Hölder. Also $\int B_\delta W b\,dz$ has size
comparable to $\delta^2$ by (1) and the bound on $W-b$.

This calculation compares two evolutions on the same
exact metric. Replacing the free wave by a flat wave
could introduce a larger error on a tilted graph.

## 4. Scaling back to the short interval

On either half interval of length $h$ take
$$
 F_h=h f_\delta(t/h,x/h),\quad
 (w_h,y_h)=h^{-1/2}(W,Y)(t/h,x/h),\quad v_h=w_h/a_h .
$$
The slope is $q_\delta(t/h,x/h)$, so the coefficients are
unchanged in rescaled variables. Thus $\Theta_h=h^{-1}\Theta_\delta$,
$\varrho_h\mathcal V_h=h^{-2}B_\delta$ with the same arguments.
These are exact solutions by scaling and D17a (5).

The inhomogeneous norm at zero satisfies
$\varepsilon_\sigma\simeq \delta h^{-\sigma}=e$. Indeed its
square is $\delta^2 h^{-2\sigma}$ times the squared Fourier
norm of the fixed slope profile with weight
$(h^2+|\eta|^2)^{1+\sigma}$ in the integral. This last
integral is bounded above and below uniformly since the
profile is smooth, compactly supported and nonzero.
In particular $\varepsilon\lesssim e$. The ordinary
normal data $(h^{-1/2}b(x/h),0)$ have size comparable
to one at order one half by the same calculation with
weight $(h^2+|\eta|^2)^{1/2}$. So do the vertical data
by D17b (3).

At $t=h\tau$ in the range of (3), the trace lower
bounds follow by testing against
$h^{-3/2}b(x/h)$ for the height and $h^{-1/2}b(x/h)$
for the momentum. The latter has bounded $H^{1/2}$
norm. The former has bounded $H^{-1/2}$ norm since
$$
 \int(h^2+|\eta|^2)^{-1/2}|\widehat b(\eta)|^2\,d\eta
        \le\int|\eta|^{-1}|\widehat b(\eta)|^2\,d\eta<\infty .
$$
The two pairings are invariant under this scaling
because the momentum scales by $h^{-3/2}$.
The mixed norms scale with $h^{\alpha_R}$ for a height
and $h^{-\alpha_R}$ for a density source measured in
$R'$, for $R=S,S_0$. Together with D17a (1), this gives
$$
\begin{aligned}
 \sup_K\|w_h-y_h\|_{H^{1/2}}
    &\simeq\sup_K\|\pi_{w_h}-\pi_{y_h}\|_{H^{-1/2}}\\
    &\simeq h^{-\alpha_R}\|w_h-y_h\|_R
     \simeq \delta^2=e^2 h^{2\sigma}.
\end{aligned} \tag{4}
$$

## 5. Consequences for the source estimates

On each unit half, $\Theta_\delta$ has size $O(\delta)$ in
$L^\infty_\tau(L^2\cap L^\infty)$ by §1. On the box in
(1) its positive component size is at least $c \delta$.
Also $\|B_\delta\|_{L^\infty_\tau(L^1\cap L^\infty)}\lesssim \delta^2$.
Consequently $B_\delta W$ has size $O(\delta^2)$ in either dual
mixed norm by the uniform $L^2$ height bound. The test
at the end of §3 gives the lower bound. After scaling,
$$
 \|\Theta_h\|_{L^{10}_K L^{10/3}_x}\simeq \delta h^{-3/10},
 \qquad h^{\alpha_R}\|\varrho_h\mathcal V_h w_h\|_{R'}
           \simeq \delta^2 . \tag{5}
$$
At $\sigma=1/3$ these attain D17c (3)–(4). For the sum
norm D17c (8), the lower bound follows from (4) and
D17d (1). Thus the split there retains the sharp power
even when $\sigma>2/5$. At $\sigma=3/8$ the error in
D17a (1) has the exact order $h^{3/4}e^2$.

The time exponent cannot exceed one at higher regularity
in a uniform estimate of this kind for the trace error.
Keep the smooth graph in §2 and $\delta>0$ small fixed. Restrict
the waves to intervals of length $h\to0$ from zero,
without rescaling them. The pairing against $b$ for
$\pi_D$ in §3 has size comparable to $\delta^2 h$ at the
opposite face. Every fixed higher data norm is finite
and independent of $h$.

These tests concern the dependence on interval length
and graph size. They do not rule out propagation at
lower data regularity. In particular (4) tests solutions
whose spatial and temporal scales are comparable.
