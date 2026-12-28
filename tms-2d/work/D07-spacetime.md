# D07c · The spacetime bound and its sharp powers

22 December 2026 · [Angular length](D07-angle.md) · [Input normalization](D06-correction.md)

## 1. The scalar comparison

Under the assumptions of D07a, let $\chi$ be a fixed real smooth
radial cutoff supported on a compact annulus. For input
$F_{\rm in}=(f_+,f_-)\in L^2_\xi\oplus L^2_\xi$ use the scalar
wave of D06c §5,
$$
\begin{aligned}
 \Phi_\sigma(t,x,\xi)
   &=\sigma|\xi|\,\widetilde u(t,x,\sigma\xi/|\xi|),\\
 \psi(t,x)&=\frac{1}{2\pi\lambda}
      \sum_{\sigma=\pm1}\int_{\mathbb R^2}
         e^{i\Phi_\sigma(t,x,\xi)}\chi(\xi/\lambda)f_\sigma(\xi)\,d\xi .
\end{aligned}
$$
For every measurable $D\subset I$ we prove
$$
 \|(\lambda\psi,d\psi)\|_{L^4_D L^\infty_x}
    \lesssim_\chi W_\lambda(|D|)\|F_{\rm in}\|_2,\qquad
 W_\lambda(m)=\lambda^{3/4}\min(1,(\lambda m)^{1/4}). \tag{1}
$$
The time norm is outermost, with Lebesgue measure $dt$ on $D$
and $dx$ on $\mathbb R^2$. The cutoff is entirely on the input.
All spatial outputs, including the ball at zero, are included.
The only angular length bound needed here is D07a (1).

For each sign write $\xi=\sigma\lambda r\omega$,
$d\xi=\lambda^2 r\,dr\,d\omega$. The phase is
$\sigma\lambda r\widetilde u$ and the four row amplitudes,
apart from $(2\pi)^{-1}$, are
$$
 \chi(r)(1,i\sigma r\,d\widetilde u).
$$
Indeed $\chi$ is independent of spacetime and D06c §§1–2 give
$|d\widetilde u|\lesssim1$, including the time derivative.
The restricted input is integrable. These rows are continuous
in spacetime by dominated convergence. On an arc of length
$\gamma_0$, input Cauchy–Schwarz gives the pointwise bound
$C_\chi\lambda\sqrt{\gamma_0}$ times the $L^2$ norm of the input
on that sector. Taking the entire circle and adding signs gives
the short time estimate $C_\chi\lambda |D|^{1/4}\|F_{\rm in}\|_2$.
For large $|D|$ we use the following kernel bound.

## 2. Product with the adjoint

Fix one row and call its integral operator $\mathcal W$. Write
$a_\sigma$ for its amplitude above and use endpoints
$P_1=(t,x)$, $P_2=(s,y)$. The paired kernel is
$$
\begin{aligned}
 K(P_1,P_2)
 &=\frac{\lambda^2}{(2\pi)^2}\sum_{\sigma=\pm1}
       \int_{\mathbb S^1}\int_0^\infty
     e^{i\sigma\lambda r\Delta\widetilde u}\\
 &\hspace{22mm}\cdot a_\sigma(P_1,r,\omega)
      \overline{a_\sigma(P_2,r,\omega)}\,r\,dr\,d\omega .
\end{aligned}
$$
There are only equal-sign pairs because the input spaces form
an orthogonal direct sum. The same formula with different rows
holds for off-diagonal entries. For fixed $\omega$ the radial
factor is a smooth annular function with two uniformly bounded
derivatives. The radial integral has absolute value at most
$C_\chi(1+\lambda|\Delta\widetilde u|)^{-2}$, by two integrations
by parts for $\lambda|\Delta\widetilde u|\ge1$ and the volume
bound otherwise.

At $S_0=|t-s|+|x-y|>0$ apply D07a (1) on
$|\Delta\widetilde u|\le1/\lambda$ and then on the strips
$2^{k-1}<\lambda|\Delta\widetilde u|\le2^k$, $k\ge1$. This gives
$$
\begin{aligned}
 |K(P_1,P_2)|
 &\lesssim_\chi\lambda^2
  \sum_{k\ge0}2^{-2k}
    \min\left(1,\frac{2^{k/2}}{\sqrt{\lambda S_0}}\right)\\
 &\lesssim_\chi\lambda^2(1+\lambda S_0)^{-1/2}.
\end{aligned} \tag{2}
$$
For $S_0=0$ use the volume bound directly. In particular the
right side for $t\ne s$ is bounded by
$C_\chi\lambda^{3/2}|t-s|^{-1/2}$, uniformly in both positions.
No angular regularity of the row amplitudes or summation over
overlapping sectors is needed in (2).

## 3. The time integral

For nonnegative $H\in L^{4/3}(\mathbb R)$ we prove directly
$$
 \iint_{\mathbb R^2}\frac{H(t)H(s)}{|t-s|^{1/2}}\,ds\,dt
       \lesssim\|H\|_{4/3}^2 . \tag{3}
$$
For any measurable set $E$ of finite positive length, integration
on $|t-s|\le |E|$ and the complementary region gives
$\sup_t\int_E |t-s|^{-1/2}ds\le5 |E|^{1/2}$.
Put $E_n=\{2^n\le H<2^{n+1}\}$ and $b_n=2^{4n/3}|E_n|$.
By symmetry and nonnegative summation the left side of (3)
is bounded by a constant times
$$
 \sum_{n\ge m}2^{n+m}|E_n||E_m|^{1/2}
 =\sum_{n\ge m}2^{-(n-m)/3}b_n b_m^{1/2}
 \lesssim\left(\sum_n b_n\right)^{3/2}.
$$
Indeed $b_m^{1/2}\le(\sum b_n)^{1/2}$ and the gap sum is
geometric. This proves (3). Applying (3) to the sum of two
normalized nonnegative inputs gives the bilinear version and
hence the time convolution bound from $L^{4/3}$ to $L^4$.
In particular (2) gives a bound $C_\chi\lambda^{3/2}$ on the
paired operator from $L^{4/3}_D L^1_x$ to $L^4_D L^\infty_x$.

## 4. Recovering the spatial supremum

For a measurable map $x(t)$ on $D$ with finitely many values
in $\mathbb Q^2$ put
$\mathcal W_x F_{\rm in}(t)=\mathcal W F_{\rm in}(t,x(t))$.
Against $z\in L^{4/3}(D)$ form the adjoint by integrating
the conjugated kernel of this row in time. This is legitimate
by the finite measure of $D$, bounded amplitudes and finite
input annulus. Fubini on the squared norm and (2)–(3) give
$$
 \|\mathcal W_x^*z\|_2^2
 \le\iint_{D^2}|K((t,x(t)),(s,x(s)))|\,|z(t)z(s)|\,ds\,dt
 \lesssim_\chi\lambda^{3/2}\|z\|_{4/3}^2 .
$$
Use (3) with $|z|$ extended by zero. The time diagonal has
product measure zero. Scalar duality gives the bound
$C_\chi\lambda^{3/4}$ into $L^4(D)$ uniformly in the map.

Enumerate $\mathbb Q^2$. For each $n$ choose the first point
among the first $n$ attaining the largest modulus of the row at
time $t$. This gives a measurable choice with finitely many values.
By spatial continuity the maxima increase to the full spatial
supremum, which equals the essential supremum. Monotone convergence
of the fourth powers gives the required norm order. Combining the
four rows with the estimate in §1 proves (1) for every measurable
$D$. This uses only scalar $L^4$ duality.

For strong measurability one can also use time continuity into
$L^\infty_x$ at fixed graph and frequency. Indeed the coordinate
second derivatives $\partial^2\widetilde u$ are bounded uniformly
in $x$ by smoothness of the slope and D06b–c. A time differentiation
of each row is then bounded after integration over the input annulus.
Such higher bounds enter no constant in (1).

## 5. Sharpness on a single interval

On the flat graph with $R=\tau>0$ the angular phase difference
is $\tau(\cos\theta-1)$. Its strip has exact length
$$
 4\arcsin\sqrt{\min(1,\nu/(2\tau))}
 \sim 4\sqrt{\nu/S_0}\quad\text{as }\nu/\tau\longrightarrow0 .
$$
Thus the exponent $1/2$ in D07a is attained. For example one
may take $\tau$ comparable to $\delta\lambda^{-1/3}$ and
$\nu=\lambda^{-1}$ as $\lambda\to\infty$.

For (1) suppose $\chi$ is nonzero. Fix $0<a_1<a_2$ on which
$\chi$ has constant sign and modulus bounded below. Take a
time interval $D\subset I$ of length $m>0$ centered at $t_0$,
a unit direction $\omega_0$ and one sign $\sigma$.
In coordinates $\xi=\sigma\lambda r\omega$ let $E$ be the sector
$$
 a_1\le r\le a_2,\qquad
 \angle(\omega,\omega_0)\le\gamma_0
    =c_1\min(1,(\lambda m)^{-1/2})
$$
for $c_1$ a small constant depending on the annulus. Take
$$
 f_\sigma(\xi)=|E|^{-1/2}\mathbf1_E(\xi)\,
       \operatorname{sgn}(\chi(r))e^{i\sigma|\xi|(t_0-t_*)},
 \qquad f_{-\sigma}=0 .
$$
The input has norm one. At $x(t)=(t-t_0)\omega_0$ the remaining
phase is $\sigma\lambda r(t-t_0)(\omega\cdot\omega_0-1)$ of
modulus at most $a_2\lambda m\gamma_0^2/4<\pi/3$.
Since $|E|\simeq_\chi\lambda^2\gamma_0$, both $\lambda\psi$
and $i\sigma\partial_t\psi$ have real parts at least
$c_\chi\lambda\sqrt{\gamma_0}$ there. Consequently
$$
 \|(\lambda\psi,d\psi)\|_{L^4_D L^\infty_x}
 \gtrsim_\chi \lambda m^{1/4}\sqrt{\gamma_0}
 \simeq_\chi W_\lambda(m).
$$
This proves sharpness as a uniform function of $\lambda$ and
$|D|$. Intervals alone suffice for the lower bound. There is no
assertion of saturation for every disconnected set.

## 6. Limits on summation

Together with D05–D06, (1) recovers all four bounds in D01a (1)
at $\gamma=1/3$ on a smooth graph under the stated budgets.
On a larger interval $J_0$ with the same slope bound, cut at
successive masses $\delta\lambda^{-1/3}$ of $(1+B^2)dt$.
The number of pieces $I_i$ is at most
$1+\delta^{-1}\lambda^{1/3}(|J_0|+\mathcal I(J_0))$.
This count is valid for arbitrarily many bursts.

For separate waves on these pieces with respective inputs $f_i$,
the sum of the fourth powers on $D\cap I_i$ is bounded by
$$
 C_\chi\lambda^3\sum_i
             \min(1,\lambda|D\cap I_i|)\|f_i\|_2^4 .
$$
A uniform input bound would give at most the fourth root of the
interval count in the norm. No control on a product of trace
inverses follows from this sum. The next independent review
concerns the one-form estimate in D01b.
