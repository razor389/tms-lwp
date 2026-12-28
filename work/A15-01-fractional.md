# A15-01 · A uniform positive order for vertical waves

21 December 2026 · [Linear construction](A15-01-linear.md) · [Duality](A15-01-dual.md) · [Output estimates](A15-01-tail.md) · [Result](A15-01.md)

Keep the smooth physical backgrounds of (L1), using also the
full range of $\sigma$ in [A13 (2)](A13-01.md).
For every $0<e<1/44$ and $t_0\in I$ we prove
$$
 \boxed{\displaystyle
  \mathcal L^\phi z=0\quad\Longrightarrow\quad
  \|dz\|_{C_I H^e}\lesssim_e\|dz(t_0)\|_{H^e}.} \tag{F1}
$$
We need this only for smooth Sobolev waves. The bound is
independent of higher norms on the background. It will also
be used on terminal waves. This extra step is independent of
the negative estimate (N8).

## Free scalar equation on the same graph

Use first $\square_{\mathbf g}y=0$. The construction of
[L2–L4](A15-01-linear.md) applies with $a_*$ replaced by
$\sqrt Q$ in the density, since
$\partial_\alpha(\sqrt Q\,\mathbf g^{\alpha\beta}\partial_\beta y)
=\sqrt Q\,\square_{\mathbf g}y$. For any smooth Sobolev data and
any starting slice we claim
$$
 \|dy\|_{C_I H^j}\lesssim\|dy(t_0)\|_{H^j},\qquad j=0,1 .
 \tag{F2}
$$
Order zero follows from the energy identity of (L5) for $w=y$
with the potential omitted. For order one set
$F_\alpha=\partial_\alpha y$, $H_{\alpha\mu}=\mathbf D_\mu F_\alpha$.
Use all the columns $Y_b$ of [A14 (B5)](A14-01-background.md).
Divergence and curl in the $\alpha$ slot **before contraction** give
$$
 \mathbf D^\alpha H_{\alpha\mu}=\mathbf{Ric}^\lambda{}_\mu F_\lambda,
 \qquad
 \mathbf D_\beta H_{\alpha\mu}-\mathbf D_\alpha H_{\beta\mu}
  =[\mathbf D_\beta,\mathbf D_\mu]F_\alpha
       -[\mathbf D_\alpha,\mathbf D_\mu]F_\beta .
$$
Here $\mathbf{Ric}_{\mu\nu}=-\Theta_\mu{}^\lambda\Theta_{\lambda\nu}$.
Both right sides cost $C|\Theta|^2|dy|$ by Gauss. After contracting
$\mu$ with $Y_b$, the additional terms cost $C\mathcal B|H|$
by the full frame bound, also for the skew difference.
The stress calculation of [A14 (V3)](A14-01-variation.md) at
$j=1$ for these four one-forms therefore gives
$$
 E_1\simeq\|H\|_2,\qquad
 |E_1'|\lesssim\mathcal B E_1+\|\Theta\|_6^2\|dy\|_6 .
$$
There is no derivative on the curvature or on a potential.

Uniformly on each slice $\|\mathbf\Gamma\|_4\lesssim1$ by (L1)
and $\dot H^{3/4}\subset L^4$. Thus
$$
 \|\partial_x dy\|_2
 \le C E_1+C\|dy\|_2^{1/4}\|dy\|_6^{3/4}
 \le C E_1+C'\|dy\|_2+\tfrac12\|\partial_xdy\|_2
$$
where in the last step the constants are chosen after Sobolev
so the last coefficient is at most $1/2$. Conversely the only
missing ordinary slot is $\partial_t^2 y$, given by
$$
 \mathbf g^{00}\partial_t^2 y
       =-2\mathbf g^{0i}\partial_i\partial_t y
                       -\mathbf g^{ij}\partial_i\partial_j y
$$
by harmonicity. The same connection product bound then gives
$E_1\lesssim\|dy\|_{H^1}$. Use (L1) and Gronwall for (F2) on
either side of $t_0$.

For $\square_{\mathbf g}y=G$ and $0<e<1$ this implies
$$
 \|dy\|_{C_K H^e}\lesssim_e
       \|dy(t_0)\|_{H^e}+\|G\|_{L^1_K H^e} \tag{F3}
$$
on any closed $K\subset I$ containing $t_0$. Indeed apply (F2)
to each projected data pair at input $j\ge0$. At output $k\ge0$
the gradient costs $C\min(1,2^{j-k})\|P_jdy(t_0)\|_2$ in
$C_K L^2$. The output ball uses order zero. The kernel after
weighting is $2^{e(k-j)}\min(1,2^{j-k})$, summable in $k-j$.
Young and Plancherel give the homogeneous estimate. Smooth
finite sums pass by the order-zero bound and finite output sums.
For the forcing integrate homogeneous solutions from $s'$ with
data $(0,(\mathbf g^{00})^{-1}G(s'))$ from $t_0$ to $t$,
using oriented time. For smooth $G$ this identity follows by
differentiation. The height vanishes at the moving end, and the
second derivative there contributes precisely
$(\mathbf g^{00})^{-1}G(t)$. On a fixed smooth graph the
homogeneous waves depend continuously on $s'$ in every
$C_I H^d$ for the gradient and height by the fixed-graph estimates
of (L4), comparing both waves at the nearby starting time.
Thus the integral and both differentiations are justified.
The velocity multiplier is bounded in $H^e$ as checked below
for the small $e$ needed here. For the full range $0<e<1$
one can project $G$ first, then use (N1) and the $L^2$
multiplier bound on each projected jump to obtain exactly the
same kernel. Integrating the homogeneous estimate gives (F3).
Only smooth forcing is needed.

## The signed potential

Write $s=7/4$. For $0\le b<1/4$ set
$\lambda_b=(1-2b)/3$, $p_b=3/(1+b)$ and $r_b=6/(1-2b)$.
Thus $1/p_b+1/r_b=1/2$. Put
$$
 \kappa_b=s+\sigma-2-\lambda_b(s-\sigma).
$$
As $\sigma\uparrow73/116$, $\kappa_b\to1/174+(65/87)b$.
At $b=e$ this limit exceeds $e$ exactly when $e<1/44$.
Fix $0<b_*<e$ close enough to $e$, then $5/8<\sigma<73/116$
so that $\kappa_0>0$ and $\kappa_{b_*}>e$. Fix
$e<\eta<\min(1/4,\kappa_{b_*})$. By the solved equation
[A14 (B1)](A14-01-background.md), every term of the potential
$\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ is
$C(q)\partial_i q_\mu\partial_j q_\nu$ with $i,j$ spatial.
The coefficient is bounded uniformly in $C_I C^{1/4}_x$.
Indeed the absolute sum for a spatial increment of $q$ over
distance $|h|\le1$ is bounded by
$C\sum_j\min(1,2^j|h|)2^{-j/4}\lesssim |h|^{1/4}$,
using (L1), and the smooth coefficient admits a fixed extension
off the compact timelike range.

Set $D_j=\partial_x P_j q$ and $\delta_h u(x)=u(x+h)-u(x)$.
For higher frequency $j$, lower frequency $\ell\le j$,
$b\in\{0,b_*\}$, put $\eta_0=0$, $\eta_{b_*}=\eta$.
[A13 (2)](A13-01.md) and mixed Hölder give
$$
 \begin{aligned}
 \|D_j\|_{L^{2/\lambda_b}_I L^{p_b}_x}
 &\lesssim 2^j\|P_jq\|_{C_I L^2}^{1-\lambda_b}
                    \|P_jq\|_{L^2_I L^\infty}^{\lambda_b}
 \lesssim_\sigma 2^{(1-s+\lambda_b(s-\sigma))j},\\
 \|D_\ell\|_{L^2_I L^\infty_x}&\lesssim_\sigma 2^{(1-\sigma)\ell},\\
 \sum_{j\ge\ell\ge0}2^{\eta_b j}
    \|D_j\|_{L^{2/\lambda_b}_I L^{p_b}}\|D_\ell\|_{L^2_I L^\infty}
 &\lesssim_\sigma\sum_{j\ge0}2^{(\eta_b-\kappa_b)j}<\infty .
 \end{aligned} \tag{F4}
$$
The same estimate holds with the differentiated slots exchanged.
At each time, translating either factor in its indicated spatial
norm costs at most $C\min(1,2^j|h|)$ for its difference by the
localized kernel. The coefficient increment costs $C|h|^{1/4}$.
Consequently there is a nonnegative $M$ with
$\|M\|_{L^{3/2}_I}\lesssim_e1$ and
$$
 \|\mathcal V(t)\|_3+
\sup_{0<|h|\le1}|h|^{-\eta}\|\delta_h\mathcal V(t)\|_{p_{b_*}}
       \le M(t). \tag{F5}
$$
Take the sums of pointwise products in (F4) with weights
$2^{\eta_b j}$ and a fixed constant factor. The time exponent
$2/(1+\lambda_b)$ is at least $3/2$ for both choices.
This includes high-high contributions even at the output ball.

For $0<e<1$ the $H^e$ norm is equivalent to the $L^2$ norm
plus the square root of
$\int_{|h|\le1}\|\delta_h u\|_2^2|h|^{-3-2e}dh$ by Plancherel.
Indeed integrating the squared exponential difference on all
$h$ gives a finite positive multiple of $|\xi|^{2e}$ by scaling
and rotation, and the omitted range costs $O(\|u\|_2^2)$.
Use $\mathcal V$ in $L^3$ against $w$ and $\delta_h w$
in $L^6$, bounded by their spatial gradient norms in $L^2$.
For the term with $\delta_h\mathcal V$ use the translated $w$
in $L^{r_{b_*}}$. Indeed
$$
 \|w\|_{r_{b_*}}\lesssim_e\|\partial_x w\|_{H^e}
$$
by Bernstein from $L^6$ on the ball, then on $j\ge1$ from
$L^2$ at cost $2^{(1+b_*)j}$, summable by $b_*<e$ after
applying the gradient norm. Thus (F5) and Hölder give
$$
 \|\mathcal V(t)w(t)\|_{H^e}\lesssim_e
                     M(t)\|\partial_x w(t)\|_{H^e}. \tag{F6}
$$
The coefficient-difference term integrates because $\eta>e$.
For any smooth coefficient $c(q)$ on the compact range,
$$
 \|\delta_h c\|_\infty+\|\delta_h dc\|_3\lesssim |h|^{1/4}
 \qquad (|h|\le1),
$$
where $dc$ includes time. For the second use the chain rule,
(L1) and
$\|\delta_h\partial q\|_3\lesssim
\|\delta_h\partial q\|_{\dot H^{1/2}}\lesssim
 |h|^{1/4}\|\partial q\|_{\dot H^{3/4}}$.
The same difference argument gives, for $0\le e<1/4$,
$$
 \|c f\|_{H^e}\lesssim_e\|f\|_{H^e},\qquad
 \|(dc)w\|_{H^e}\lesssim_e\|\partial_x w\|_{H^e},
 \quad
 \|\partial_x(cw)\|_{H^e}\lesssim_e\|\partial_x w\|_{H^e}. \tag{F7}
$$
At zero order use (N1) directly. In particular $w=a_*z$
has $\|dw\|_{H^e}\simeq_e\|dz\|_{H^e}$ by (F7) for $a_*^{\pm1}$.
Its equation is $\square_{\mathbf g}w=-\mathcal Vw$ by
[A14 (V2)](A14-01-variation.md). Apply (F3) on each interval
from $t_0$, then (F6) and Gronwall with
$\|M\|_{L^1_I}\le |I|^{1/3}\|M\|_{L^{3/2}_I}$. This proves (F1).
