# A12-01 · Norm of the cutoff Taylor data

21 December 2026 · [Card](A12.md) · [Tests](A12-01-tests.md) · [Result](A12-01.md)

Use $s=7/4$, real $l\ge s$, $\mathcal H^l=H^{l+1}\times H^l$
and $D=(\phi_0,\phi_1)\in\mathcal H^l$ in graph coordinates.
Set $q=q[D]=(\phi_1,\partial_x\phi_0)$. Use positive component
norms in Lebesgue measure. There is no hypothesis on $Q$.
Fix $0<R\le1$, $G(y)=q(Ry)$, $H(y)=\phi_0(Ry)/R$, so
$\partial_y H=G_{\rm sp}$. For $i\in\mathbb Z^3$ take
$p_i=G(i)$, $h_i=RH(i)$ and
$$
 A_i(z)=H(i+z)-H(i)-p_{i,\rm sp}\cdot z,\qquad
 F_i(z)=\big(\chi(z)A_i(z),\chi(z)(G_0(i+z)-p_{i,0})\big)
$$
with real $\chi\in C_c^\infty(B_5)$ equal to one near
$\overline B_4$. Constants allow fixed profiles, dimension and
displayed orders. They are uniform in $R$, centers and data.
All maps to the arrays are linear, including on data differences.

## Two spatial localization operators

For fixed $\eta\in C_c^\infty(\mathbb R^3)$ define
$$
 (U_\eta w)_i(z)=\eta(z)w(i+z),\qquad
 V_\eta v(y)=\sum_i \eta(y-i)v_i(y-i).
$$
For every $a\ge0$,
$$
 \|U_\eta w\|_{\ell^2_i H^a_z}\lesssim_a\|w\|_{H^a_y},
 \qquad \|V_\eta v\|_{H^a_y}\lesssim_a\|v\|_{\ell^2_i H^a_z}.
 \tag{D1}
$$
Indeed each $y$ belongs to at most a fixed number of translated
supports. This gives both $L^2$ estimates and by the product rule
both integer derivative bounds. For $a>0$ choose an even integer
$M>a$. Use [the spatial blocks](A10-01-tail.md)
$P_j=S_j-S_{j-1}$, $S_{-1}=0$, $S_j$ of symbol $\rho(2^{-j}\xi)$ with
$\rho$ smooth real even, one on the unit ball and zero at radius
two and beyond. At input $j$ and output $k$ either operator
costs at most
$$
 C_M\min(1,2^{-M(k-j)})
$$
in the indicated order-zero norms, with the block on each local
component where appropriate. Use bounded overlap **before** the
output projection, the integer estimate with $2^{Mj}$ on the
input, and $2^{-Mk}$ from the annular output for $k\ge1$. At
$k=0$ the first bound suffices. After weighting, the kernel in
$k-j$ is $\min(2^{a(k-j)},2^{-(M-a)(k-j)})\in\ell^1$.
Young on $\ell^2$, Plancherel and finite frequency overlap give
(D1) by completion from finite sums. This includes the nonlocal
parts of every fractional norm.

For $a>3/2$, Fourier inversion gives
$\|\widehat w\|_1\lesssim_a\|w\|_{H^a}$, hence continuous
representatives, also for $\partial_y H$. Use $\eta(0)=1$
in (D1) to get $\|(w(i))_i\|_2\lesssim_a\|w\|_{H^a}$.
Apply this to $G,RH$ at orders $s,s+1$, respectively. Splitting
the norm into $L^2$ and homogeneous parts gives
$$
 \begin{aligned}
 \|p\|_{\ell^2_i}&\lesssim R^{-3/2}\|q\|_2+
                                      R^{1/4}\|q\|_{\dot H^s},\\
 \|h\|_{\ell^2_i}&\lesssim R^{-3/2}\|\phi_0\|_2+
                       R^{5/4}\|\partial_x\phi_0\|_{\dot H^s}.
 \end{aligned} \tag{D2}
$$
Only the second estimate here charges the undifferentiated
physical height.

## Two-sided square sum

Split $G,H$ by Fourier restriction to $|\xi_y|\le1$ and its
complement, writing $-,+$ for the parts. These correspond to
$q_-,q_+$ at threshold $R^{-1}$ in $x$. Use the same decomposition
on the sampled values when forming $F_{i,\pm}$. On the high side,
(D1) and the point evaluation estimate bound all terms, including
the fixed profiles $\chi,z^a\chi$ times the samples, by
$$
 \|F_+\|_{\ell_i^2\mathcal H^l}
 \lesssim_l \|G_+\|_{H^l}+\|H_+\|_{H^{l+1}}
 \lesssim_l\|G_+\|_{\dot H^l}
 =R^{l-3/2}\|q_+\|_{\dot H^l}. \tag{D3}
$$
Here $|\xi_y|>1$ and $\partial_y H_+=G_{\rm sp,+}$.
No spatial $L^p$ multiplier assertion for a sharp ball is used.

On the low side the exact Taylor formulas include the derivative
of the cutoff. With spatial indices summed,
$$
 \begin{aligned}
 A_{i,-}(z)&=\int_0^1(1-\theta)z^a z^b
            \partial_a G_{b,-}(i+\theta z)\,d\theta,\\
 \partial_z F_{i,0,-}
  &=\chi(z)(G_{\rm sp,-}(i+z)-G_{\rm sp,-}(i))
                +(\partial_z\chi) A_{i,-}(z).
 \end{aligned} \tag{D4}
$$
Use first differences of the slopes in both entries. From the
second derivative of the height remainder onwards differentiate
$H_-$ directly. Integer derivatives through $\lceil l\rceil+1$
of the first entry and $\lceil l\rceil$ of the second give
$$
 \|F_{i,-}\|_{\mathcal H^l}
 \lesssim_l\sum_{1\le|\alpha|\le\lceil l\rceil}
             \|\partial_y^\alpha G_-\|_{L^\infty(B_5(i))}.
$$
In particular no constant value of $G_-$ is charged separately.
For every $2\le c\le\infty$ this yields
$$
 \|F_-\|_{\ell_i^c\mathcal H^l}
 \lesssim_l\|\partial_yG_-\|_{L^c_y}
 = R^{1-3/c}\|\partial_x q_-\|_{L^c_x}. \tag{D5}
$$
In fact write each displayed derivative as a derivative of a
smooth Fourier cutoff equal to one on the unit ball, applied to
one component of $\partial_yG_-$. Its kernel is Schwartz, so
the supremum on $B_5(i)$ costs at most
$C_l\int\langle i-y\rangle^{-5}|\partial_yG_-(y)|\,dy$.
Sum over unit cubes by Hölder and discrete Young with the
summable kernel $\langle i\rangle^{-5}$.

For the reverse estimate choose a smooth partition with
$\operatorname{supp}\kappa\subset B_2$, $\sum_i\kappa(y-i)=1$.
Divide a compactly supported bump positive on $\overline B_1$
and nonnegative everywhere by the sum of its translates. Put
$r_i=(F_{i,1},\partial_zF_{i,0})$. Since $r_i=G(i+z)-p_i$
on $B_4$, in distributions
$$
 \partial_y G=V_\kappa\big((\partial_z r_i)_i\big).
$$
The derivative is taken before multiplying by the partition.
Apply (D1) at $a=l-1$. Together with (D3), (D5) for $c=2$
and Plancherel at $|\xi_y|=1$, this proves
$$
 \boxed{\begin{aligned}
 \|F\|_{\ell_i^2\mathcal H^l}
 &\simeq_l\|r\|_{\ell_i^2 H^l}
 \simeq_l\|\partial_y G\|_{H^{l-1}_y}\\
 &\simeq_l R^{-1/2}\|\partial_x q_-\|_2+
                     R^{l-3/2}\|q_+\|_{\dot H^l}.
 \end{aligned}} \tag{D6}
$$
In the first comparison the direct inequality
$\|r\|\lesssim\|F\|$ is immediate. The reverse follows by the
chain through $\partial_yG$, with no height or plane sample loss.

## Uniform smallness with a summable bound

In fact the first line of [L3 (E1)](L3-01-extensions.md) holds
with $\ell^4_i$ in place of the supremum,
$$
 \boxed{\displaystyle
 \|F\|_{\ell_i^4\mathcal H^s}
       \lesssim R^{1/4}\|q\|_{\dot H^s}.} \tag{D7}
$$
Use (D3) and $\ell^2\subset\ell^4$ on the high part. In (D5)
at $c=4$ use
$\|\partial_yG_-\|_4\lesssim\|\partial_yG_-\|_{\dot H^{3/4}}
\le\|G\|_{\dot H^s}=R^{1/4}\|q\|_{\dot H^s}$.
For clarity the homogeneous embedding follows directly by
splitting a scalar $w$ into spatial annuli $w_j$, $j\in\mathbb Z$,
using $\rho(2^{-j}\xi)-\rho(2^{1-j}\xi)$ also at negative indices.
For finite sums Bernstein and Hölder give
$$
 \left\|\sum_j w_j\right\|_4^2
 \le 2\sum_{j\le k}\|w_k\|_2\|w_j\|_\infty
 \lesssim\sum_{j\le k}2^{-3(k-j)/4}a_k a_j,\qquad
 a_j=2^{3j/4}\|w_j\|_2 .
$$
Bound this by $C\|a\|_2^2$ by translation and Cauchy–Schwarz.
Apply also to tails. The $L^4$ limit is the original derivative
by $L^2$ convergence, and finite overlap gives the asserted bound.

For a direct homogeneous check at one center in (D4), the worst
low derivative costs $(\int_0^1 r^{4-2s}dr)^{1/2}$ by Fourier
inversion. The exponent is $1/2$. Without subtraction the
exponent is $2-2s=-3/2$, so the estimate fails at zero.
For each fixed $q$ and $4<c\le\infty$ one has the improvement
$\|F\|_{\ell_i^c\mathcal H^s}=o(R^{1/4})$. For bounded physical
frequency support eventually all data lie in the low part and
(D5) costs $O_q(R^{1-3/c})$. Approximate at a fixed physical
frequency and use (D7) on the tail, then send that frequency
to infinity. The case $c=4$ can already have size $R^{1/4}$
on a fixed smooth profile.

For all $2\le c\le\infty$ interpolate (D6) at $s$ with (D7),
then use $\ell^4\subset\ell^c$ for $c\ge4$. This gives
$$
 \|F\|_{\ell_i^c\mathcal H^s}\lesssim
 R^{\min(1-3/c,\,1/4)}\|q\|_{H^s}. \tag{D8}
$$
The exponent at $c=3$ is zero. [The tests](A12-01-tests.md)
show sharpness of the powers and the role of the low data.
All inequalities are uniform under spatial approximation
with bounded indicated input norms. No time evolution or
sign choice enters.
