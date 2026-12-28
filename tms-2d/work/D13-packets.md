# D13f · Tests on smooth timelike graphs

22 December 2026 · [Estimate](D13-dispersion.md) · [Count](D13-count.md) · [Smooth series](D11-tests.md)

## 1. A packet of prescribed duration

Take $p=0$. Let $\lambda=2^j\ge2$, $0<h\le1$ and
$1/3\le\sigma\le7/8$. Put
$$
 L=\lambda h,\qquad
 \rho=c_0(1+L)^{-1/2},\qquad a=\epsilon\lambda^{-\sigma},
 \qquad b_0=a\sqrt{\rho}.
$$
Here $\rho$ is an angular width and $b_0$ denotes an amplitude
only in this part. Take $c_0,\epsilon>0$ sufficiently small.
We construct a smooth graph on $[0,h]$ with
$E_{\sigma,0}\simeq\epsilon$ and
$$
 \|P_j q(t)\|_\infty\simeq b_0,\qquad
 \|P_j U(t)\|_\infty\simeq\lambda b_0
 \quad (U=\partial_{11}F,\ \Theta_{11},\ w_{11}). \tag{1}
$$
Each comparison holds at every time, separately for all
three choices of $U$. Constants are independent of $h,\lambda,\sigma$
and $\epsilon$. We use the exact smooth equation to realize
the angular concentration of D07c §5.

Use variables $(s,z)=(\lambda t,\lambda x)$ and write
$F(t,x)=\lambda^{-1}f(s,z)$, $v=df$. The minimal graph
equation in these variables is unchanged. Let $P$ be the
symbol of $P_j$ in the rescaled frequency $\xi$. By the
cutoff convention $P(e_1)=1$, where here $e_1=(1,0)$
is the first coordinate direction in the spatial plane.
Use a smooth nonnegative bump $A_\rho$ supported in
$||\xi|-1|<c_1$ and $|\angle(\xi,e_1)|<\rho$,
with $P(\xi)>1/2$ and $\xi_1>1/2$. Take the product of
fixed nonzero radial and rescaled angular bumps. Thus
$\|A_\rho\|_1\simeq\rho$ and $\|A_\rho\|_2\simeq\sqrt\rho$.
Use the flat wave
$$
 f_{\rm lin}(s,z)=
 a\rho^{-1/2}\operatorname{Re}\left((1-i)
      \int e^{i(z\cdot\xi-s|\xi|)} A_\rho(\xi)\,d\xi\right).
$$
Choose its initial data for $f$. The reflected sector is
included by the real part and $P$ is even. Along $z=se_1$
the phase has absolute value at most $C L\rho^2\le Cc_0^2$.
For small $c_0$ the real parts after one and two spatial
derivatives in direction one have opposite fixed signs,
with magnitudes bounded below on the support after
factoring out the amplitude. Thus both
$P(D)\partial_1 f_{\rm lin}$ and $P(D)\partial_{11}f_{\rm lin}$
have absolute value at least $c b_0$ there. In unit variables
the initial slope has $L^2$ norm comparable to $a$ by
Plancherel. Physical rescaling then gives
$E_{\sigma,0}\simeq\lambda^\sigma a$.

## 2. Existence for the packet

We justify the comparison uniformly even for $L\gg1$.
For the spatial Fourier transform in the unit variables set
$$
 \|u\|_{\mathcal A_\rho}=\|\widehat u\|_1+
                        \sqrt\rho\,\|\widehat u\|_2 .
$$
This is an algebra with a constant independent of $\rho$
by Young's inequalities. Let $M=C_1 b_0$ bound the initial
norm of $v$, with $C_1$ fixed, and choose a fixed support
radius $R\ge2$. The linear part of $\partial_s v=J^i(v)\partial_i v$
has a unitary Fourier flow because the flat matrices are
symmetric. At $p=0$, $H_v=m^{-1}+O(|v|^2)$, so the analytic
nonlinear terms start at degree three, with one derivative.
The sum of coefficients and multiplication costs at degree
$k$ is bounded by $C^k$.

Use the degree expansion $v=\sum_{N\ge1}v_N$ of D11d §1
with $v_1=df_{\rm lin}$, zero data in the other degrees,
and linear Duhamel integration. Spatial support in degree
$N$ lies in $|\xi|\le NR$. For a fixed sufficiently large
$C_2$ the induction gives
$$
 \|v_N(s)\|_{\mathcal A_\rho}
       \le M\,2^{1-N} N^{-2}
                     \exp(C_2 M^2 NR |s|). \tag{2}
$$
Indeed the derivative costs $NR$. Integrating it with the
exponential costs at most $(C_2M^2)^{-1}$ times the final
exponential. For $k$ positive summands $n_i$ of $N$,
the sum of $\prod n_i^{-2}$ is at most $C_3^{k-1}N^{-2}$
by splitting a two-factor convolution at the midpoint
and iterating. After dividing by the proposed bound, the
remaining majorant is
$$
 C_2^{-1}\sum_{k\ge3} C^k(2C_3)^{k-1}M^{k-3}<1
$$
for $C_2$ large and then $M$ small.

Since $L\le\lambda$,
$$
 M^2 L\lesssim \epsilon^2\lambda^{-2\sigma}\sqrt L
                   \lesssim\epsilon^2\lambda^{-1/6}.
$$
Take $\epsilon$ small so that $C_2 M^2 R L<(\log 2)/2$.
Then (2) sums with every fixed number of spatial derivatives
in $\mathcal A_\rho$ by the support bound. The equation
recovers all time derivatives. The lower two rows give
$v=df$ by integrating its time entry from the given initial
height. The graph is real and $Q(v)\ge1/2$ by smallness.
In particular the smooth slope lies in $C_sH^\infty$ for
each packet. Applying the linear evolution integral once
to the nonlinear terms gives, for every fixed $m\ge0$,
$$
 \sup_{0\le s\le L}
 \big\|(1+|D|)^m(v-df_{\rm lin})(s)\big\|_{\mathcal A_\rho}
 \lesssim_m L M^3 . \tag{3}
$$
For example, distribute the weight over the factors using
$(1+|\sum\xi_i|)^m\le k^m\sum_i(1+|\xi_i|)^m$.
The extra polynomial in $k$ is summable for small $M$.
This argument uses no lifespan assertion of D02.

## 3. Returning to physical frequencies

At each time $q(t,x)=v(\lambda t,\lambda x)$. Equations
(2)–(3) give in the unit variables an $O_m(b_0)$ bound
in $W^{m,\infty}$ and $O_m(a)$ in $H^m$. Thus
$E\lesssim\lambda^{1/3}a$. Also
$$
 \sum_l\|P_l q(t)\|_\infty\lesssim b_0,\qquad
 \sum_l\mu_l\|P_l q(t)\|_\infty^2\lesssim\lambda b_0^2 .
$$
For the first use finite overlap inside the Fourier $L^1$
integral. For the second use the same argument with weight
$(1+|\xi|)^{1/2}$ in unit variables and $\ell^1\subset\ell^2$.
Each frame transition in D11a (3) contains
$U_{s_l}=H_{s_l}s_l$ multiplying $q_l$ in its difference
from identity. Thus the frame and $a_q$ differ from their
flat values by $O(b_0^2)$. The solved equation gives
$\|\partial q\|_\infty\lesssim\lambda b_0$. The errors for
$P_j\Theta_{11}$ and $P_j w_{11}$ compared to the projected
linear Hessian are consequently
$O(\lambda b_0^3(1+L))$ by (3) and the $L^1$ output kernel.
They are small compared to $\lambda b_0$ uniformly.
The first derivative comparison uses (3) directly.
This proves (1). In particular
$$
 B(t)^2\simeq\lambda b_0^2,\qquad
 \mathcal I([0,h])\simeq L b_0^2,\qquad
 \Omega_j\simeq\epsilon . \tag{4}
$$
For the last comparison the temporary bounds follow from
the preceding estimates by smallness. Apply D12c (4)
and D13a (5) for the upper bound. For the lower bound
retain $l=j$ in D13a (4) and use
$\|P_jq(0)\|_2\gtrsim\lambda^{-1}a$ on the initial sectors.

## 4. Which powers are tested

When $h\le\delta\lambda^{-1/3}$,
$L b_0^2\lesssim\epsilon^2\sqrt\delta\,\lambda^{-1/3}$.
Fix $\epsilon$ small relative to $\delta^{1/4}$. This is
an admissible slab. For $U_j=(P_j V,\lambda q_j)$ on this
slab, (1) gives
$$
\begin{aligned}
 \mathcal N_{[0,h]}(U_j)&\simeq (1+L)^{1/4} b_0\simeq a,\\
 \|U_j\|_{L^4_{[0,h]}L^\infty_x}
     &\simeq \lambda^{3/4-\sigma}
                  \min(1,L^{1/4})\,\epsilon .
\end{aligned}
$$
The upper comparisons use the same derivative and frame
bounds as in §3. This attains the powers of D13a (6)–(7)
from a single frequency on actual smooth solutions.
Time reflection interchanges the two faces. Indeed with
$R_0=\operatorname{diag}(-1,1,1)$, replacing $F(t,x)$ by
$F(h-t,x)$ replaces $q,e,w$ by $R_0q,R_0e R_0,R_0wR_0$
at the reflected time. This follows from D11a (3) since
$p=0$ and the spatial cutoffs commute with reflection.
The time column remains future pointing.

Take $h=\lambda^{-1}$ and $\lambda$ large. At the lowest
order $\sigma=1/3$, (4) gives
$$
 \|B\|_{L^4([0,h])}\simeq\epsilon h^{1/12},\qquad
 \mathcal I([0,h])\simeq\epsilon^2 h^{2/3}.
$$
At any $\sigma$ the single block attains the $h^{1/12}$
of D13a (1) and $h^{1/4+\sigma-\alpha}$ of D13c (3).
At $\sigma=7/8$, (1) and the bounded output kernel also
give $\|\partial q\|_{L^1_{[0,h]}L^\infty_x}
\gtrsim \epsilon h^{7/8}$. Thus the short time powers
cannot increase uniformly.

For $h=1$ the construction still gives a smooth graph
satisfying D13a (3). It gives a lower bound
$c\lambda^{3/4-\sigma}\epsilon$ on the full interval.
The counting argument gives the upper power $5/6-\sigma$.
This test leaves that gap open.
