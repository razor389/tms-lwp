# D33 · The density at the center

23 December 2026 · [Projection](D33.md) · [Audit](D33-audit.md) · [Earlier construction](D11-tests.md)

## 1. A one-cell test

Use the normalized graph and the notation of §17. Fix a nonzero
even smooth compactly supported spatial test $\psi$ of integral
zero and a nonzero smooth annular output symbol $Q_{\rm out}$.
The full factor $\varrho^{-1}$ belongs inside the projection.
In (17.5) the outside factor is $\det A_j$, where
$A_j=e^{(j)}$ is the frame at the partial slope. Test the
alternative of taking the full inverse density there as well.
With $F_j(b;P)=G_{K_b}(P)$ set
$$
\begin{aligned}
 \mathcal C_j^{\rm full}(P)
 &=Q_\lambda(\varrho^{-1}G_{K_{A_j}})(P)\\
 &\quad-\varrho(P)^{-1}
     (Q_\lambda F_j(b;\cdot))(P)\big|_{b=A_j(P)} .
\end{aligned}\tag{1}
$$

Fix an admissible temporal tilt
$\ell=(\kappa,0,0)$, $p=(\kappa/\sqrt{1+\kappa^2},0,0)$
with $\kappa>0$. Fix $\varepsilon,\delta$ as in (2.6) and
$L\ge1/c_*$. Choose a single dyadic $r=\lambda^{-1}=2^{-j}$
small enough that $Lr\le\delta r^{1/3}$ and set $I=J=[0,Lr]$.
Already on the first face there is no constant uniform in
smooth exact graphs satisfying (2.6) for
$$
 r\|\mathcal C_j^{\rm full}(0)\|_\infty
 \le C\big(\mathcal I(J)^{1/2} E_G+\mathcal F_G\big).
 \tag{2}
$$
Here $E_G=\sup_J\|G(t)\|_2$ and
$\mathcal F_G=\|\mathcal L G\|_{L^1_J L^2_x}$ use coordinate
components and $dx,dt$. We can keep the form $G$ fixed
and exact. By (16.17) the same failure holds after adding
$Q_\lambda\mathcal R_{G,j}$ to (1), so (17.8) with the
changed outside factor fails. This test concerns the
dependence on $\mathcal I(J)^{1/2}$ in the stronger estimate.
It leaves the fourth power bound (17.3) intact.

## 2. Smooth exact graphs on the fixed interval

Take a real radial Schwartz function $f$ with $f(0)=1$
and Fourier support in $3<|\xi|<4$. For each $N\ge1$ put
$$
 M_l=2^{4l}/r,\qquad
 V_N(x)=\sum_{l=1}^N l^{-1} f(M_l x),\qquad
 (F,\partial_t F)(0)=(0,a V_N).
 \tag{3}
$$
We first let $a$ decrease to zero with $N$ fixed.
Write $q^{\rm lin}$ for the differential of the flat wave
with data $(0,V_N)$. There exist smooth exact graphs with
$$
 q_a=dF=a q^{\rm lin}+O_N(a^2)
               \quad\text{in } C(J,H^4).
 \tag{4}
$$

For completeness, use the sum of the spatial Fourier
$L^1$ and $L^2$ norms, denoted by $\|\cdot\|_{\mathcal A}$.
The solved system of §5 has symmetric constant matrices
at zero, with rows $\partial_t q_0=\partial_i q_i$ and
$\partial_t q_i=\partial_i q_0$. The flat Fourier evolution
is unitary at each frequency. The higher terms in the
analytic system have one spatial derivative in each product.
At degree $m\ge2$ their combined coefficient and algebra
cost is bounded by $C^m$ by analyticity and Young's inequality.

Let $R=4M_N$, $\eta=a\|V_N\|_{\mathcal A}$.
Starting with $v_1=a q^{\rm lin}$, define $v_n$ recursively
by the flat evolution integral with zero data and all
products of total degree $n$ from lower degrees. The Fourier
support is contained in $|\xi|\le nR$. For a fixed large $C_*$
induction gives
$$
 \|v_n(t)\|_{\mathcal A}\le
           \eta^n C_*^{n-1} n^{-2}e^{nR|t|}.
 \tag{5}
$$
Indeed the derivative costs at most $nR$, absorbed by
integrating the exponential. Splitting the convolution of
two sequences $n^{-2}$ at $n/2$ and iterating gives
$\sum_{n_1+\cdots+n_m=n}\prod_i n_i^{-2}\le C_1^{m-1}n^{-2}$
for positive indices. Choose $C_*$ so that
$\sum_{m\ge2} C^m(C_1/C_*)^{m-1}\le1$.

Take $a$ so small that $\eta C_*e^{R|J|}<1/2$ and the
series stays in the analytic ball. The support bound permits
every fixed number of spatial derivatives in the sum.
Absolute convergence gives the integral equation, hence
smoothness in time and (4). The lower rows recover the
differential of $F(t)=\int_0^t(q_a)_0(s)\,ds$.
The graph stays timelike by smallness. Bernstein's inequality
gives $B(q)\lesssim\|q\|_{H^4}$, so (2.6) holds for all
sufficiently small $a$ at fixed $N$. No common existence
estimate in the proposed data space is used.

## 3. The integrated graph norms

The part $q_l^{\rm lin}$ coming from the $l$th summand of
(3) satisfies
$$
 \|q_l^{\rm lin}(t)\|_\infty
       \lesssim l^{-1}(1+M_l|t|)^{-1/2}.
 \tag{6}
$$
After scaling to the unit annulus the phases are
$M_l(x\cdot\xi\pm t|\xi|)$, with fixed smooth amplitudes.
Use absolute integration for $M_l|t|\le1$. For $|x|<|t|/2$
integrate by parts in the radius. Otherwise the two angular
stationary directions have neighborhoods of width
$(M_l|x|)^{-1/2}$, estimated by length. On the complement
at angular distance $d$ from the nearer direction, integration
by parts on each dyadic piece costs at most
$C/(M_l|x|d)$, summable to the same bound.

The annuli are separated and each meets only boundedly many
spatial blocks $P_k$, all with $2^k$ comparable to $M_l$
and bounded convolution norms. Thus
$$
\begin{aligned}
 \int_J B(q^{\rm lin})^2\,dt
   &\lesssim\sum_{l=1}^N l^{-2}\log(1+M_l Lr)
                      \lesssim_L\log(2+N),\\
 \int_J\|q^{\rm lin}(t)\|_\infty\,dt
   &\lesssim\sum_{l=1}^N l^{-1}\sqrt{|J|/M_l}\lesssim_L 1.
\end{aligned}\tag{7}
$$

## 4. A fixed input and the value at the origin

Let $G$ be the differential of a fixed flat wave with data
$(0,g)$, for a real Schwartz function $g$ such that
$c=(Q_\lambda P_r^\psi g)(0)\ne0$. This choice is possible
since the Fourier transform of $\psi$ is analytic and cannot
vanish throughout the open set where the output symbol is
nonzero. Test on that set and take a real or imaginary part
of the input. The energy $E_G$ is fixed and positive.
We have $dG=0$, and graph harmonicity gives
$\mathbf D^\alpha G_\alpha=(H_{q_a}-m^{-1})^{\alpha\beta}
\partial_\alpha G_\beta$. By (4), (7) and the fixed bound
on $\sup_J\|\partial G\|_2$,
$$
 \lim_{a\downarrow0}a^{-1}\mathcal I(J)^{1/2}
       \lesssim\sqrt{\log(2+N)},\qquad
 \limsup_{a\downarrow0}a^{-1}\mathcal F_G\lesssim 1.
 \tag{8}
$$
The constants here may depend on the fixed scale and tests
and are uniform in $N$.

At $t=0$ every partial slope through level $j$ is zero
by the support in (3), so $A_j=I_3$ everywhere on that
slice. By (2.4) and (2.5),
$$
 \varrho^{-1}(0,x)=1+\kappa a V_N(x)+O_N(a^2).
 \tag{9}
$$
Write $W_a=(G_{K_*})_0(0,\cdot)$, the temporal component.
Then $W_a\to W_0=P_r^\psi g$ in $L^2_x$ by (16.17),
(8) and (9). In (1) the terms without a density increment
cancel for every $a$. Consequently
$$
\begin{aligned}
 &\lim_{a\downarrow0}a^{-1}(\mathcal C_j^{\rm full})_0(0,0)\\
 &\qquad=\kappa\sum_{l=1}^N
  \frac{(Q_\lambda(f(M_l\cdot)W_0))(0)-c}{l}.
\end{aligned}\tag{10}
$$
Indeed, at this fixed scale the projected value is continuous
on $L^2_x$ and the expansion (9) is uniform in $x$ for each
$N$. The first term in the numerator is
$O((r M_l)^{-2})$ by the kernel supremum, $\|W_0\|_\infty$
and $\|f(M_l\cdot)\|_1$. Its sum is bounded. The second
term contributes $-\kappa c\sum_{l=1}^N l^{-1}$.

Dividing (2) by $a$ and taking the limit would therefore
bound a quantity growing like $r\kappa |c|\log N$ by
$O(\sqrt{\log(2+N)})$. This is impossible as $N\to\infty$
with $r$ fixed. Integrating the same data backwards on
$[-Lr,0]$ gives the test on the opposite face.

## 5. What the example separates

Return to any graph and form under the hypotheses of
(17.8). Write $D(x)=\varrho^{-1}(t,x)-\det A_j(t,x)$,
suppressing the scale and time in $D$. With the notation
of (17.5) and (17.7),
$$
\begin{aligned}
 T_j(P)&=\mathcal C_j(P)-\mathcal C_j^{\rm full}(P)
       =D(x)(Q_\lambda F_j(b;\cdot))(P)\big|_{b=A_j(P)},\\
 |T_j(P)|^2&\lesssim_{\psi,Q}|D(x)|^2
             \int |k_r(x-z)|M_j(t,z)^2\,dz .
\end{aligned}\tag{11}
$$
This uses the common majorant for all parameters, followed
by Cauchy--Schwarz. Integrate first in $x$ at fixed $z$.
By (17.4) centered at $z$,
$$
 \int |k_r(x-z)|\,|D(x)|^2\,dx
       \lesssim_Q L_p^2\mathfrak m_j(t)^2 .
 \tag{12}
$$
Indeed insert $\det A_j(t,z)$ in the difference and bound
the remaining increment by
$C|x-z|\|\partial_x A_j(t)\|_\infty$. Now integrate in
$z$ and use (17.7). Thus $\|T_j(t)\|_2\lesssim_{\psi,Q}
L_p\mathfrak m_j(t)E_G$. The argument for (17.8) gives
the same joint square sum in $L^2_x$ with either outside
factor.

For the spatial supremum there is still a weaker estimate.
The high frequency tail in §11.1 gives
$\|q-s_j\|_\infty\lesssim\varepsilon r^{1/3}$, hence
$\|D\|_\infty\lesssim L_p\varepsilon r^{1/3}$. Using
$\|k_r\|_\infty\lesssim_Q r^{-2}$ in (11) and counting
cells as in §17.4 gives, under (2.6),
$$
 \mathcal N_{J'}(T_j)\lesssim_{\psi,Q}
                       L_p\varepsilon r^{1/6} E_G .
 \tag{13}
$$
It is the spatial supremum with the integrated graph
cost in (2) that fails on the tilted graphs. The calculation
does not address the horizontal plane or sharpness for
the Cauchy problem.
