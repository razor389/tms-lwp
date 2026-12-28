# D24c · Closing the smooth estimates

23 December 2026 · [Energy](D12-propagation.md) · [Count](D13-count.md) · [Continuation](D14-limit.md)

## 1. One sequence on the entire interval

On a smooth exact graph with $q=dF\in C_JH^\infty$ let
$t_0$ be either face of $J$,
$0<|J|\le1$. Put $E_0=\|q(t_0)\|_{H^{4/3}}$. Temporarily take
$E=\sup_J\|q\|_{H^{4/3}}\le e_*$ and $m_J=\mathcal I(J)\le m_*\le1$.
Use $\sigma=1/3$, $\mu_l=2^l$, $w_{ab}=\Theta(e_a,e_b)$ and
$$
\begin{aligned}
 \|f\|_{X_s}^2&=\sum_l\mu_l^{2s}\sup_J\|P_lf\|_2^2,\qquad
 W=\|w\|_{X_\sigma},\\
 b_l&=\mu_l\sup_J\|q_l\|_2+
                 \sum_{\alpha=0}^2\sup_J\|\partial_\alpha q_l\|_2,
 \qquad H_*=\|(\mu_l^\sigma b_l)\|_{\ell^2},\\
 \Omega_j(\theta)&=\lambda^\sigma
      \sum_l\min(1,\theta\mu_l/\lambda)b_l,\qquad \lambda=2^j .
\end{aligned} \tag{1}
$$
D11a (2), (6)–(9) give $H_*+\|\Theta\|_{X_\sigma}\lesssim E_0+W$.
Use the current also on $q$ and on the columns of $\Theta$
for the ball. In frame components the divergence and curl
of each column before connection corrections give a source
$\mathcal S$ consisting of $\Theta$ times the frame connection
in both slots by Codazzi and minimality.

For displacements of size at most $C\theta/\lambda$, D11c (1)
bounds the $L^\infty_tL^2_x$ translation of $w$ on the time
overlap by $C\lambda^{-\sigma}\Omega_j(\theta)$. The
$L^1_tL^2_x$ translation of $\mathcal S$ costs this times
$m_I=\mathcal I(I)$ on every subinterval $I$. Fix the displacement
before integrating. For the actual time rows D11b (4), (10)–(11)
requires the upper tail. Its weighted cost in D11c (2) uses
$\sup_l l2^{-l/3}<\infty$. The two geometric tails in (1)
give $\|\Omega(\theta)\|_{\ell^2}\lesssim\theta^\sigma H_*$
for $0<\theta\le1$.

## 2. Propagation and recovery of the columns

Use a separate thickness $\eta$ in D12a–b. When $8\eta r\le|J|$,
$r=\lambda^{-1}$, compare each one-sided chord average with
the spatial test at scale $r$. The mass subtraction makes
the commutator vanish on constants, so the translations in
§1 apply. D12b (3) and D12c (2) use two current estimates,
one from $t_0$, one from the midpoint. Both comparisons at
the midpoint enter. When $|J|<8\eta r$ translate directly
from $t_0$ at cost $C\Omega_j(\eta)$ in weighted norm. Sum
this sequence over all such $j\ge1$. D12c (3) gives
$$
 W\le C E_0+C(\eta^{1/3}+m_J/\eta)H_* .
 \tag{2}
$$
With $C'$ the reconstruction constant, fix $CC'\eta^{1/3}<1/4$,
then $e_*(A_1+e_*)\le c\eta$ for D12a (9), then
$CC'm_*/\eta<1/4$. This yields $H_*+W\lesssim E_0$ prior to
dispersion.

Now on any $I\subset J$ satisfying D24b (1) put
$\Omega_j=\Omega_j(1)$ and $U_j=(P_jw,P_j\Theta,P_j\partial q,\lambda q_j)$.
D13b §1 applies the same cancellations to the fixed profiles
of D13d. Their forms cost $C\lambda^{-\sigma}\Omega_j(1+m_I)$
in $\mathcal E$ on each half. D13e §4 uses D24b (6) for these
forms. For $|I|\lesssim r$ use D13a (8) and Bernstein directly.
In returning to coordinates, the $C_x^{1/3}$ commutator
costs $CE\lambda^{-1/6}$ times $\lambda^{-\sigma}\Omega_j$
in the grid norm by D13a (9). Invert a spatial derivative
on the annulus. Thus
$$
 \|U_j\|_{L^4_I L^\infty_x}
 \lesssim\lambda^{3/4-\sigma}\min(1,\lambda |I|)^{1/4}\Omega_j .
 \tag{3}
$$

## 3. The first strict improvement

For each closed $K\subset J$, $h=|K|>0$, cut at masses
$\delta\lambda^{-1/3}$ of $(1+B^2)dt$. Count at most
$1+\delta^{-1}\lambda^{1/3}(h+m_K)$ pieces. Include the
last positive remainder however small. Adding fourth powers
of (3) with the same $\Omega_j$ throughout gives
$$
\begin{aligned}
 M_j(K)^4&=\min(h\lambda^{2/3},\lambda^{-1/3}+h+m_K),\\
 \lambda^{\sigma-5/6}\|U_j\|_{L^4_K L^\infty_x}
   &\lesssim_\delta M_j(K)\Omega_j .
\end{aligned} \tag{4}
$$
Indeed the sum of the minima is bounded by $\lambda h$
and by the count. The ball costs $Ch^{1/4}E_0$ by Bernstein.
Split at $\lambda=h^{-1}$. The power on $q_j$ is exactly
$1/2$. Taking each time norm before the square sum gives
$$
 \|B\|_{L^4(K)}
 \le\left(\sum_j\mu_j\|q_j\|_{L^4_KL^\infty_x}^2\right)^{1/2}
 \lesssim E_0(h^{1/3}+m_K)^{1/4}.
$$
First $m_K\le h^{1/2}\|B\|_4^2\lesssim h^{1/2}E_0^2$ by
$m_K\le1$. Substitution gives $m_K\le C_2h^{2/3}E_0^2$.

Fix the thresholds of D24b and §2 by taking their minima.
Since $E\le C_1 E_0$ by (2), choose $c_0\le1$ with
$C_1c_0<e_*/2$ and $C_2c_0^2<m_*/2$. Move the opposite face
from $t_0$, recomputing (1) on the full current interval.
Both temporary bounds improve strictly. Continuity follows
from smoothness, with $B^2$ tail bounded by
$C2^{-l}\sup_J\|q\|_{H^2}^2$ above $l$. D13c §§1–3 therefore
give, before any interior restart,
$$
 E+\sup_{K\subset J,\ |K|>0}|K|^{-1/3}m_K^{1/2}
        \lesssim E_0,\qquad E_0\le c_0 .
 \tag{5}
$$

## 4. Existence for smooth data

Take compatible $q^{\rm in}=(F_1,\partial_xF_0)\in H^\infty$,
fix the initial height and assume $E_0\le c_0$. D14a §§2–4
symmetrize $\partial_t q=\mathsf A^i(q)\partial_i q$ using
$\operatorname{diag}(-H_q^{00},(H_q^{ij}))$ near the
normalized plane. For $J_L=\chi_0(D_x/L)$ with a smooth real
even compact cutoff $\chi_0$ equal to one on the unit ball,
the right side for $v$ is $J_L(\mathsf A^i(v)\partial_i J_L v)$.
The symmetrizer commutator costs $O(L^{-1})$ against a
derivative of cost $O(L)$. D14b §§1–2 obtain a local interval
of radius $c_*/(1+\|q^{\rm in}\|_{H^3})$ with cutoff-independent
bounds at each smooth order. The lower rows contain $J_L^2$.
Use the $O(L^{-2})$ residual in $L^2$ and interpolate the
Cauchy estimate before reconstructing $F$ by time integration.
Only the exact limit qualifies for (5).

For continuation use D14c (2), (5)–(10). Commute
$\mathbf D^{m-1}\Theta$ before contracting with the frame.
Gauss and Codazzi leave cubic terms of total slope derivative
order $m+1$. Put the largest frequency in $L^2$ and two
other differentiated factors in $L^\infty$ with half a
derivative each paid by $B$. Their dyadic kernels have
exponents at least $1/2$, so the product costs
$C_mB^2\|q\|_{H^m}$. The reconstruction error for $m\ge2$
costs $C_m E\|q\|_{H^{m-1/6}}$, absorbed by interpolation
with $L^2$. The current gives for each integer $m\ge1$
$$
 \sup_J\|q\|_{H^m}\lesssim_m
 e^{C_m m_J}\|q^{\rm in}\|_{H^m} .
 \tag{6}
$$
Reduce $c_0$ for the coefficient ball using (5). Order three
permits restart past both faces at distance one as in D14b §4.
The restart radius depends on smooth norms. The interval
$[-1,1]$ and the threshold are uniform in $m$.
